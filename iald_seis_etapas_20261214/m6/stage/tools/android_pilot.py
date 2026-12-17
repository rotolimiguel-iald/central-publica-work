"""Compilação Android do integrador. O Gradle anterior resolve a assinatura."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
import zipfile

import empacotar as e
from empacotar import M, OLD, HIST, ANDROID, OUTPUTS, ASSETS, TOOLS
from empacotar import check, pin, raw, expect, digest, read, report, write_new, safe

RUN = M/"b"
PROJECT = RUN/"c/android"
CACHE = Path("caches/8.14.3/transforms")
ARTIFACTS = {kind: PROJECT / path.relative_to(OLD/"c/android") for kind,path in OUTPUTS.items()}


def absolute_path(p):
    """Keep one canonical spelling for every Gradle working directory."""
    safe(p, True)
    full = p.resolve(strict=True)
    check(full.is_absolute() and full.is_dir() and full.samefile(p)
          and not re.search(r"~[0-9]+(?:[.]|$)", full.name), "Diretório absoluto inválido")
    return full


def cache_entries():
    root = safe(OLD/"g"/CACHE, True)
    items = [p for p in sorted(root.iterdir()) if re.fullmatch("[0-9a-f]{32}",p.name)
             and safe(p, True).is_dir() and (p/"metadata.bin").is_file()]
    ids = {n.split("/")[0] for n in read(OLD/"CACHE.json")}
    items = [p for p in items if p.name in ids]
    check(len(items)==len(ids),"Cache m5 incompleto")
    return [Path("\\\\?\\"+str(p)) for p in items]


def transform_files(items, target=None):
    def fail(error):
        raise error
    for entry in items:
        for folder, dirs, files in os.walk(entry, onerror=fail):
            dst = None
            if target is not None:
                dst = target / entry.name / Path(folder).relative_to(entry)
                dst.mkdir()
            for name in dirs+files:
                path = Path(folder)/name
                e.relative(name)
                st = path.lstat()
                check(not getattr(st,"st_file_attributes",0) & 1024, "Link no cache")
                if name in files:
                    yield path, st.st_size, dst/name if dst else None


def cache_info():
    items = cache_entries()
    size = count = 0
    for _,length,_ in transform_files(items):
        size += length
        count += 1
    return {"complete":len(items), "bytes":size, "files":count,
            "ids":digest("\n".join(p.name for p in items).encode())}


def install_cache(b):
    check(cache_info() == b["cache"], "Cache anterior alterado")
    target = safe(RUN/"g"/CACHE)
    target.mkdir(parents=True)
    files = {}
    for path, length, dest in transform_files(cache_entries(), target):
        data = path.read_bytes()
        check(len(data) == length, "Mudança durante cópia de cache")
        with dest.open("xb") as out:
            out.write(data)
        check(dest.read_bytes() == data, "Cache divergente")
        files[dest.relative_to(target).as_posix()] = digest(data)
    check(len(files)==b["cache"]["files"], "Cache incompleto")
    check(files==read(OLD/"CACHE.json"),"Hashes do cache m5 divergentes")
    return report(RUN/"CACHE.json",files)


def verify_tools(cfg):
    pins = {Path(r["path"]):r["sha256"] for r in [*cfg["tool_pins"],cfg["distribution"]]}
    check(set(map(Path,cfg["tools"].values())) <= set(pins), "Ferramenta sem hash")
    for p,h in pins.items():
        expect(p,h)
    cache = safe(Path(cfg["gradle_user_home"])/"caches/modules-2/files-2.1", True)
    jars = []
    for match in ("com.android.tools.build/aapt2-proto/8.13.0-*/*/aapt2-proto-*.jar",
                  "com.google.protobuf/protobuf-java/3.25.5/*/*.jar"):
        jar, = cache.glob(match)
        jars.append(safe(jar,True))
    return jars


def config(b):
    cfg = read(HIST/"ANDROID_TOOLS.json")
    check(b["jars"] == {str(p):pin(p) for p in verify_tools(cfg)}, "Leitor de manifesto mudou")
    return cfg


def environment(cfg):
    keys = {"SYSTEMROOT","WINDIR","COMSPEC","PATHEXT","PROCESSOR_ARCHITECTURE","NUMBER_OF_PROCESSORS","SYSTEMDRIVE","OS"}
    env = {k:v for k,v in os.environ.items() if k.upper() in keys}
    java = Path(cfg["tools"]["java"]).parent.parent
    for d in ("tmp","home","android-home","g","pc","appdata","local"):
        safe(RUN/d).mkdir(exist_ok=True)
    root = absolute_path(RUN)
    env.update(JAVA_HOME=str(java), ANDROID_HOME=cfg["android_sdk"], ANDROID_SDK_ROOT=cfg["android_sdk"],
               PATH=os.pathsep.join([str(java/"bin"),str(Path(env["SYSTEMROOT"])/"System32"),env["SYSTEMROOT"]]),
               ANDROID_USER_HOME=str(root/"android-home"), GRADLE_USER_HOME=str(root/"g"),
               GRADLE_RO_DEP_CACHE=str(Path(cfg["gradle_user_home"])/"caches"),
               TMP=str(root/"tmp"), TEMP=str(root/"tmp"), KOTLIN_DAEMON_RUN_FILES_PATH=str(root/"tmp"),
               HOME=str(root/"home"), USERPROFILE=str(root/"home"), APPDATA=str(root/"appdata"), LOCALAPPDATA=str(root/"local"))
    return env


def assemble_sources(b, plan):
    files = {}
    def copy(n, data):
        write_new(RUN/"c"/n, data)
        files[n] = digest(data)
    for n,h in b["native"].items():
        copy(n, expect(e.BASE/n,h))
    copy(ANDROID,e.bump(ANDROID,expect(M/"baseline/isolated.gradle",b["shim"])))
    for n,h in e.expected_files(b,plan["rows"]).items():
        if n.startswith(ASSETS+"/"):
            copy(n,expect(e.STAGE/n,h))
    check(e.inventory(RUN/"c")==files, "Projeto isolado divergente")
    return report(RUN/"SOURCES.json",files)


def build(b,plan,value):
    cfg = config(b)
    check(not safe(RUN).exists(), "Já existe uma tentativa. Reconcilie os recibos antes de prosseguir")
    check(shutil.disk_usage(M).free > b["cache"]["bytes"] + 4*(1024**3), "Espaço insuficiente para a cópia e compilação")
    RUN.mkdir()
    report(RUN/"INTENT.json", {"plan":value, "time":time.time(), "offline":True, "workers":1})
    inputs = assemble_sources(b,plan)
    cache = install_cache(b)
    env = environment(cfg)
    cmd = [cfg["distribution"]["path"],"--offline","--max-workers=1","--no-watch-fs","--no-daemon",
           "--console=plain","--no-configuration-cache","--project-cache-dir",str(absolute_path(RUN/"pc")),
           "-Dfile.encoding=UTF-8","-Dsun.stdout.encoding=UTF-8","-Dsun.stderr.encoding=UTF-8",
           "-Duser.home="+str(absolute_path(RUN/"home")),"-Pkotlin.compiler.execution.strategy=in-process",
           "-Pandroid.builder.sdkDownload=false",":app:bundleRelease",":app:assembleRelease"]
    e.verified(value)
    started = time.monotonic()
    # A private signing error must never become a public log.
    result = subprocess.run(cmd,cwd=absolute_path(PROJECT),env=env,stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    tasks = re.findall(rb"(?m)^> Task (:[A-Za-z0-9_:-]+) FAILED\r?$",result.stdout)
    receipt = {"plan":value,"exit_code":result.returncode,"seconds":round(time.monotonic()-started,3),
               "sources":inputs, "cache":cache, "failed_tasks":[n.decode() for n in tasks],
               "output_hash":digest(result.stdout)}
    if result.returncode == 0:
        receipt["outputs"] = {kind:pin(path) for kind,path in ARTIFACTS.items()}
    report(RUN/"BUILD.json", receipt)
    check(not result.returncode, "Gradle falhou. Consulte b/BUILD.json")
    print("COMPILAÇÃO concluída. Auditoria pendente.")


def expected_assets(b, plan):
    expected = dict(b["assets"])
    for n in e.FILES:
        expected["public/"+n] = plan["rows"][e.ROOTS[2]+"/"+n]["after"]
    return expected


def compare(before, after, kind, expected):
    prefix = "" if kind == "apk" else "base/"
    assets = prefix+"assets/"
    table = "resources.arsc" if kind == "apk" else "base/resources.pb"
    def inventory(z, start):
        return {n:digest(z.read(n)) for n in z.namelist() if n.startswith(start) and not n.endswith("/")}
    with zipfile.ZipFile(before) as old, zipfile.ZipFile(after) as z:
        names = z.namelist()
        check(len(names)==len(set(names)) and z.testzip() is None, "ZIP inválido")
        e.validate_paths([n for n in names if not n.endswith("/")], archive=True)
        check(not any(re.search(r"(?i)(?:^|/)(?:local\.properties|key\.properties|\.git|.*\.p8)(?:/|$)",n) for n in names),
              "Entrada não autorizada")
        content = {n[len(assets):]:h for n,h in inventory(z,assets).items() if not n.startswith(assets+"dexopt/")}
        check(content == expected, "Recursos empacotados divergentes")
        counts = {}
        for sub in ("res/", "lib/"):
            current = inventory(z, prefix+sub)
            check(current == inventory(old,prefix+sub), "Recurso nativo divergente")
            counts[sub] = len(current)
        check(z.read(table)==old.read(table), "Tabela de recursos divergente")
        dex = re.compile(r"(?:base/dex/)?classes\d*\.dex")
        classes = [n for n in names if dex.fullmatch(n)]
        check(classes and set(classes)=={n for n in old.namelist() if dex.fullmatch(n)}, "Inventário DEX divergente")
        counts["dex_changed"] = [n for n in classes if old.read(n) != z.read(n)]
        return {"assets":len(content), "native":counts, "table_unchanged":True}

def confirm_signatures(logs, previous):
    check(re.search(r"(?m)^package: name='br\.ia\.IALD' versionCode='47' versionName='5\.0'(?:\s|$)",logs["apk_manifest"])
          and logs["aab_manifest"].strip()=="br.ia.IALD 5.0 47", "Identidade APK ou AAB incorreta")
    jar = logs["aab_verify"].lower()
    check("jar verified." in jar and "unsigned entries" not in jar and "jar is unsigned" not in jar
          and re.search(r"^\s*s[mki? ]*\s+\d+\s+",jar,re.M), "Assinatura AAB incompleta")
    def signer(name):
        match = re.findall(r"certificate SHA-256 digest:\s*([0-9a-fA-F]{64})", logs[name])
        check(len(match)==1, "Número de certificados APK inválido")
        return match[0].lower()
    cert = re.findall(r"SHA256:\s*([0-9a-fA-F:]+)",logs["aab_signer"])
    check(len(cert)==1 and cert[0].replace(":","").lower() == signer("apk_verify")
          == signer("prior_verify") == previous, "Certificado de assinatura divergente")


def signatures(cfg,b):
    env = environment(cfg)
    t = cfg["tools"]
    root = absolute_path(RUN)
    java = [t["java"],"-Djava.io.tmpdir="+str(root/"tmp"),"-Duser.home="+str(root/"home")]
    signer = java+["-jar",t["apksigner_jar"],"verify","--verbose","--print-certs"]
    flags = ["-J-Duser.language=en","-J-Duser.country=US","-J-Duser.home="+str(root/"home")]
    apk,aab = str(ARTIFACTS["apk"]),str(ARTIFACTS["aab"])
    cmds = {
        "apk_manifest":[t["aapt"],"dump","badging",apk],
        "apk_verify":signer+[apk], "prior_verify":signer+[str(OUTPUTS["apk"])],
        "aab_verify":[t["jarsigner"],*flags,"-verify","-verbose",aab],
        "aab_signer":[t["keytool"],*flags,"-printcert","-jarfile",aab],
        "aab_manifest":java+["-cp",os.pathsep.join(b["jars"]),str(TOOLS/"BundleIdentity.java"),aab]}
    logs = {}
    for name,cmd in cmds.items():
        p = subprocess.run(cmd,cwd=RUN,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT,timeout=180)
        check(p.returncode==0,"Ferramenta de auditoria falhou em "+name)
        logs[name] = p.stdout.decode("utf8",errors="replace")
    confirm_signatures(logs,b["history"]["signer_sha256"])
    return {n:digest(text.encode()) for n,text in logs.items()}


def audit(b,plan,value):
    cfg = config(b)
    rec = read(RUN/"BUILD.json")
    check(rec["plan"] == value == read(RUN/"INTENT.json")["plan"] and rec["exit_code"]==0
          and rec["sources"]==pin(RUN/"SOURCES.json") and rec["cache"]==pin(RUN/"CACHE.json"), "Build incompatível")
    info = {}
    for kind,path in ARTIFACTS.items():
        expect(path,rec["outputs"][kind])
        info[kind] = {"path":str(path),"sha256":pin(path),"bytes":path.stat().st_size,
                      "checks":compare(OUTPUTS[kind],path,kind,expected_assets(b,plan))}
    logs = signatures(cfg,b)
    e.verified(value)
    for kind,path in ARTIFACTS.items():
        expect(path,rec["outputs"][kind])
    return report(M/"AUDIT.json", {"status":"PASS","plan":value,"version":e.VERSIONS,
                  "package":"br.ia.IALD","artifacts":info,"signer_sha256":b["history"]["signer_sha256"],
                  "build":pin(RUN/"BUILD.json"),"log_digests":logs})


def valid_audit(value):
    receipt = read(M/"AUDIT.json")
    check(receipt["status"]=="PASS" and receipt["plan"]==value and receipt["version"]==e.VERSIONS
          and receipt["build"]==pin(RUN/"BUILD.json"),"Auditoria ausente ou divergente")
    for kind,path in ARTIFACTS.items():
        expect(path,receipt["artifacts"][kind]["sha256"])
