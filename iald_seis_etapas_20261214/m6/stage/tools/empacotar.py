"""Empacotamento 5.0 em cópia. Somente aplicar/reverter escrevem nos clientes."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import uuid
import zipfile

TOOLS = Path(__file__).resolve().parent
M = TOOLS.parents[1]
G = M.parent
A = Path(r"C:\IALD\projetos_pyhton\IALD")
PARENT = G.parent / "app_pensar_fixo_20261127"
PREV = G / "m5"
OLD = PREV / "b"
HIST = PARENT / "mobile"
REPO = A / "iald-app"
BASE = M / "baseline/iald-app"
STAGE = M / "stage/iald-app"
RELEASE = G / "beta"
ASSETS = "android/app/src/main/assets"
ROOTS = ("www", "ios/App/App/public", ASSETS + "/public")
IOS = "ios/App/App.xcodeproj/project.pbxproj"
ANDROID = "android/app/build.gradle"
FILES = ("iald.css",)
BRANCH = "refs/heads/codex/mobile-release"
UNIT = "F9.APP_SEIS_ETAPAS_20261214"
NATIVE = (IOS, ANDROID)
VERSIONS = {"ios": 52, "android": 47, "version": "5.0"}
TOOL_FILES = ("empacotar.py", "android_pilot.py", "BundleIdentity.java", "git_restrito.py")
OUTPUTS = {kind: OLD / "c/android/app/build/outputs" / tail for kind, tail in {
    "apk": "apk/release/app-release.apk", "aab": "bundle/release/app-release.aab"}.items()}
EXCLUDED = re.compile(r"(?i)(^|/)(\.env[^/]*|local\.properties|[^/]*(?:\.jks|\.p12|\.pem|\.keystore|\.key|\.pfx)|[^/]*(?:secret|credential|password|keystore)[^/]*)$")
BACKUP = re.compile(r"(?i)\.bak(?:_|$)|~$")


def check(ok, why):
    if not ok:
        raise ValueError(why)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def safe(p, existing=False):
    p = Path(p)
    check(p.is_absolute() and ".." not in p.parts and p.resolve(strict=existing) == p, "Caminho redirecionado ou inválido")
    for part in (p, *p.parents):
        if part.exists() or part.is_symlink():
            info = part.lstat()
            check(not stat.S_ISLNK(info.st_mode) and not (getattr(info, "st_file_attributes", 0) & 1024), "Link ou junção recusado")
    return p


def relative(name):
    p = PurePosixPath(name)
    check(name and p.as_posix() == name and not p.is_absolute() and ".." not in p.parts
          and "\\" not in name and ":" not in name and not EXCLUDED.search(name)
          and all(not x.endswith((" ", ".")) for x in p.parts), "Nome de entrada recusado")
    return name


def raw(p):
    safe(p, True)
    check(p.is_file() and not EXCLUDED.search(p.name), "Arquivo recusado")
    return p.read_bytes()


def pin(p):
    return digest(raw(p))


def read(p):
    return json.loads(raw(p))


def expect(p, expected):
    data = raw(p)
    check(digest(data) == expected, "SHA-256 divergente em " + p.name)
    return data


def write_new(p, data):
    safe(p)
    check(p.is_relative_to(M), "Saída fora da área mobile")
    if p.exists():
        check(raw(p) == data, "Conflito de staging em " + p.name)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(uuid.uuid4().hex + ".tmp")
    with tmp.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    check(raw(tmp) == data and not p.exists(), "Conflito na gravação")
    tmp.rename(p)
    check(raw(p) == data, "Gravação incompleta")


def report(p, obj):
    write_new(p, (json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode())
    return pin(p)


def validate_paths(names, *, archive=False):
    seen = set()
    for name in names:
        key = relative(name) if archive else relative(name).casefold()
        check(key not in seen, "Nomes duplicados")
        seen.add(key)


def inventory(folder):
    found = {}
    def fail(error):
        raise error
    for root, dirs, files in os.walk(safe(folder, True), onerror=fail):
        for d in dirs:
            safe(Path(root) / d, True)
        for name in files:
            p = Path(root) / name
            rel = relative(p.relative_to(folder).as_posix())
            found[rel] = pin(p)
    validate_paths(found)
    return found


def bump(name, data):
    if name == IOS:
        check(re.findall(rb"MARKETING_VERSION\s*=\s*([^;]+);", data) == [b"5.0"]*2, "Versão iOS inesperada")
        key, old, new, count, end = b"CURRENT_PROJECT_VERSION = ", b"51", b"52", 2, b";"
    else:
        check(name == ANDROID and re.findall(rb'versionName\s+"([^"]+)"', data) == [b"5.0"], "Versão Android inesperada")
        key, old, new, count, end = b"versionCode ", b"46", b"47", 1, b""
    check(len(re.findall(rb"(?m)^[ \t]*" + key.split()[0] + rb"\b", data)) == count, "Campos de versão ambíguos")
    pattern = rb"(?m)^([ \t]*" + key + b")" + old + b"(" + end + rb"[ \t]*\r?$)"
    out, n = re.subn(pattern, lambda m: m[1]+new+m[2], data)
    check(n == count, "Número de compilação mudou")
    return out


def signed_assets(path, prefix):
    with zipfile.ZipFile(path) as z:
        validate_paths([n for n in z.namelist() if not n.endswith("/")], archive=True)
        check(z.testzip() is None, "Arquivo anterior inválido")
        return {n[len(prefix):]: digest(z.read(n)) for n in z.namelist()
                if n.startswith(prefix) and not n.endswith("/") and not n.startswith(prefix+"dexopt/")}


def expected_roots(assets):
    result = {}
    for name, value in assets.items():
        if name == "native-bridge.js":
            continue
        if name.startswith("public/"):
            tail = relative(name[7:])
            for root in ROOTS:
                if root == ROOTS[0] and tail in ("cordova.js", "cordova_plugins.js"):
                    continue
                result[root+"/"+tail] = value
        else:
            result[ASSETS+"/"+relative(name)] = value
    return result


def surface(repo):
    result = {}
    for prefix in (*ROOTS[:2], ASSETS):
        result.update({prefix+"/"+n: h for n, h in inventory(repo/prefix).items()})
    return result


def references():
    return [PREV/n for n in ("BASE.json","PLANO.json","AUDIT.json","COMMIT_LOCAL.json","PUSH.json",
            "PUSH_INTENT.json","DOWNLOAD_RELEASE.json","b/BUILD.json","b/SOURCES.json","b/CACHE.json",
            "stage/tools/empacotar.py","stage/tools/android_pilot.py","stage/tools/BundleIdentity.java",
            "stage/tools/git_restrito.py")] + [HIST/"ANDROID_TOOLS.json"]


def snapshot():
    import android_pilot as android
    refs = {str(p):pin(p) for p in references()}
    base = read(PREV/"BASE.json")
    prior = read(PREV/"PLANO.json")
    push = read(PREV/"PUSH.json")
    commit = read(PREV/"COMMIT_LOCAL.json")
    audit = read(PREV/"AUDIT.json")
    build = read(OLD/"BUILD.json")
    history = {"ios":51,"android":46,"version":"5.0"}
    check(prior["base"] == pin(PREV/"BASE.json") and prior["versions"] == audit["version"] == history
          and commit["plan"] == build["plan"] == pin(PREV/"PLANO.json") == audit["plan"]
          and audit["build"] == pin(OLD/"BUILD.json") and audit["status"]=="PASS"
          and audit["package"]=="br.ia.IALD" and build["exit_code"]==0
          and build["sources"]==pin(OLD/"SOURCES.json") and build["cache"]==pin(OLD/"CACHE.json"),
          "Cadeia da m5 inválida")
    cur = push["current"]
    check(push["status"]=="COMMIT_VERIFIED_ON_PRIVATE_BRANCH" and cur["private"] is True
          and cur["branch"]==commit["branch"]==BRANCH and cur["remote"]==cur["local"]==commit["head"]
          and push["request"]["sha256"]==pin(PREV/"PUSH_INTENT.json")
          and read(PREV/"DOWNLOAD_RELEASE.json")["file"]["sha256"]==build["outputs"]["apk"],
          "Entrega anterior divergente")
    for n,h in base["tools"].items():
        expect(PREV/"stage/tools"/n,h)
    expect(HIST/"ANDROID_TOOLS.json",base["references"][str(HIST/"ANDROID_TOOLS.json")])
    for k,p in OUTPUTS.items():
        check(Path(audit["artifacts"][k]["path"])==p and pin(p)==build["outputs"][k]==audit["artifacts"][k]["sha256"],
              "Artefato anterior divergente")
    assets=signed_assets(OUTPUTS["apk"],"assets/")
    check(assets==signed_assets(OUTPUTS["aab"],"base/assets/") and len(assets)==49, "Recursos m5 divergentes")
    files=expected_files(base,prior["rows"])
    actual=read(OLD/"SOURCES.json")
    native={n:h for n,h in actual.items() if n!=ANDROID and not n.startswith(ASSETS+"/")}
    check(native==base["native"] and len(native)==175, "Entradas nativas m5 divergentes")
    check(expected_roots(assets)==surface(REPO), "Clientes divergentes da versão assinada 46")
    validate_paths(files)
    for n,h in actual.items():
        relative(n)
        check(n==ANDROID or files[n]==h,"Entrada m5 inesperada")
        expect(OLD/"c"/n,h)
    for n,h in files.items():
        check(n in native or n in expected_roots(assets) or n in (*NATIVE,"package.json","package-lock.json"),
              "Entrada fora do escopo")
        write_new(BASE/n,expect(REPO/n,h))
    shim=expect(OLD/"c"/ANDROID,actual[ANDROID])
    check([k for k,(a,b) in enumerate(zip(raw(BASE/ANDROID).splitlines(),shim.splitlines(),strict=True),1)
           if a!=b]==[4,46], "Adaptação do Gradle divergiu")
    write_new(M/"baseline/isolated.gradle",shim)
    for n in NATIVE:
        write_new(STAGE/n,bump(n,raw(BASE/n)))
    check(inventory(BASE)==files,"Inventário divergente")
    cfg=read(HIST/"ANDROID_TOOLS.json")
    jars={str(p):pin(p) for p in android.verify_tools(cfg)}
    check(jars==base["jars"],"Leitor de manifesto alterado")
    cache=android.cache_info()
    check(cache["complete"]>0,"Cache vazio")
    check(refs=={str(p):pin(p) for p in references()},"Fonte mudou durante a leitura")
    return report(M/"BASE.json",{"unit":UNIT,"branch":BRANCH,"commit":commit["head"],"references":refs,
           "files":files,"assets":assets,"native":native,"history":audit,"shim":digest(shim),"jars":jars,
           "cache":cache,"tools":{n:pin(TOOLS/n) for n in TOOL_FILES},"legacy_backups":base["legacy_backups"],
           "web":{"iald.css":files["www/iald.css"]}})


def load_base(value):
    b = json.loads(expect(M/"BASE.json", value))
    check(b["unit"] == UNIT and b["branch"] == BRANCH and b["tools"] == {n:pin(TOOLS/n) for n in TOOL_FILES}, "Ferramentas alteradas")
    for name, h in b["references"].items():
        expect(Path(name), h)
    check(inventory(BASE) == b["files"] and pin(M/"baseline/isolated.gradle") == b["shim"], "Baseline alterada")
    for kind,path in OUTPUTS.items():
        expect(path, b["history"]["artifacts"][kind]["sha256"])
    return b


def plan_rows(b, incoming):
    check(set(incoming)=={"iald.css"},"Somente CSS")
    data=incoming["iald.css"]
    check(data.decode("utf-8-sig").strip() and b"\0" not in data and digest(data)!=b["assets"]["public/iald.css"],
          "CSS vazio, inválido ou sem alteração")
    rows={}
    for root in ROOTS:
        name=root+"/iald.css"
        check(b["files"][name]==b["assets"]["public/iald.css"],"CSS de origem divergente")
        rows[name]={"before":b["files"][name],"after":digest(data)}
    for name in NATIVE:
        rows[name]={"before":b["files"][name],"after":digest(bump(name,raw(BASE/name)))}
    return rows


def git_paths(rows):
    return sorted(n for n, r in rows.items() if r["before"] != r["after"] and
                  (n in NATIVE or any(n == root+"/"+f for root in ROOTS[:2] for f in FILES)))


def expected_files(b, rows):
    return {**b["files"], **{n:r["after"] for n,r in rows.items()}}


def clients(repo, b, rows):
    files = expected_files(b, rows)
    check(surface(repo) == {n:h for n,h in files.items() if n.startswith(("www/", ROOTS[1]+"/", ASSETS+"/"))},
          "Inventário de clientes alterado")
    for n,h in files.items():
        if not n.startswith(("www/", ROOTS[1]+"/", ASSETS+"/")):
            expect(repo/n, h)


def prepare(base):
    b = load_base(base)
    clients(REPO, b, {})
    incoming = {n:raw(RELEASE/n) for n in FILES}
    rows = plan_rows(b, incoming)
    for name, h in b["files"].items():
        if name not in b["native"] and name not in rows:
            write_new(STAGE/name, expect(BASE/name, h))
    for root in ROOTS:
        for name in FILES:
            write_new(STAGE/root/name, incoming[name])
    plan = {"base":base, "versions":VERSIONS, "rows":rows, "git":git_paths(rows),
            "web":{n:digest(data) for n,data in incoming.items()}, "branch":BRANCH, "commit":b["commit"]}
    verify_stage(b, plan)
    git_guard(plan)
    value = report(M/"PLANO.json", plan)
    return value


def verify_stage(b, plan):
    rows = plan_rows(b, {n:expect(RELEASE/n, plan["web"][n]) for n in FILES})
    check(plan["versions"] == VERSIONS and plan["rows"] == rows and plan["git"] == git_paths(rows)
          and plan["branch"] == BRANCH and plan["commit"] == b["commit"], "Plano não corresponde às entradas")
    check(inventory(STAGE) == {n:h for n,h in expected_files(b,rows).items() if n not in b["native"]},
          "Recurso alterado no staging")


def verified(value):
    plan = json.loads(expect(M/"PLANO.json", value))
    b = load_base(plan["base"])
    verify_stage(b, plan)
    return b, plan


def git_read(*args):
    r = subprocess.run(["git","--no-optional-locks","-C", str(REPO), *args], capture_output=True, timeout=60)
    check(r.returncode == 0, "Falha na leitura do Git local")
    return r.stdout


def git_guard(plan):
    check(git_read("symbolic-ref", "HEAD").decode().strip() == BRANCH
          and git_read("rev-parse","HEAD").decode().strip() == plan["commit"]
          and not git_read("diff","--cached","--no-ext-diff","--no-textconv","--name-only","-z"), "Branch, HEAD ou índice mudou")
    for n in plan["git"]:
        old = plan["rows"][n]["before"]
        if old is None:
            check(not git_read("ls-tree","--name-only","HEAD","--",n), "Módulo preexistente no Git")
        else:
            check(digest(git_read("cat-file","blob","HEAD:"+n)) == old, "Blob anterior divergente em "+n)


def current(p):
    safe(p)
    if not p.exists():
        return None
    check(p.stat().st_nlink == 1, "Hardlink recusado")
    return pin(p)


def swap(target, data, old, retired):
    check(target.is_relative_to(REPO) and current(target) == old, "Conflito de atualização")
    if data is None:
        safe(retired)
        check(retired.is_relative_to(M) and not retired.exists(), "Conflito ao retirar módulo")
        retired.parent.mkdir(parents=True, exist_ok=True)
        target.rename(retired)
        check(pin(retired) == old, "Retirada divergente")
        return
    tmp = target.with_name(".pilot-"+uuid.uuid4().hex+".tmp")
    try:
        with tmp.open("xb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        check(raw(tmp) == data and current(target) == old, "Conflito antes da troca")
        if old is None:
            tmp.rename(target)
        else:
            tmp.replace(target)
    finally:
        if tmp.exists():
            tmp.unlink()


def transaction(b, plan, value, undo=False):
    # External backups avoid turning a private rollback copy into a served asset.
    rows = {n:r for n,r in plan["rows"].items() if r["before"] != r["after"]}
    clients(REPO, b, plan["rows"] if undo else {})
    tx = M/"transactions"/uuid.uuid4().hex
    start, end = ("after","before") if undo else ("before","after")
    for n,r in rows.items():
        check(current(REPO/n) == r[start], "CAS inicial recusado")
        if r[start] is not None:
            write_new(tx/"before"/n, expect(REPO/n, r[start]))
    report(tx/"INTENT.json", {"plan":value, "undo":undo, "rows":rows})
    ordered = sorted(rows, key=lambda n: (n in NATIVE, not n.endswith(".mjs"), n))
    if undo:
        ordered.reverse()
    done = []
    try:
        for n in ordered:
            r = rows[n]
            data = None if r[end] is None else expect((BASE if undo else STAGE)/n, r[end])
            swap(REPO/n, data, r[start], tx/"retired"/n)
            done.append(n)
            check(current(REPO/n) == r[end], "Conferência após troca falhou")
        clients(REPO, b, {} if undo else plan["rows"])
        return report(tx/"RESULT.json", {"plan":value,"state":"REVERTED" if undo else "APPLIED","checked":done})
    except Exception:
        failures = []
        for n in reversed(done):
            r = rows[n]
            try:
                data = None if r[start] is None else expect(tx/"before"/n, r[start])
                swap(REPO/n, data, r[end], tx/"aborted"/n)
                check(current(REPO/n) == r[start], "Retorno divergente")
            except Exception:
                failures.append(n)
        try:
            clients(REPO, b, plan["rows"] if undo else {})
        except Exception:
            failures.append("INVENTORY")
        report(tx/"FAILURE.json", {"plan":value,"failed_restore":failures})
        check(not failures, "Reversão incompleta. Verifique transactions")
        raise


def main():
    import android_pilot as android
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["inventario","preparar","compilar","auditar","aplicar","conferir","reverter"])
    parser.add_argument("--base")
    parser.add_argument("--plano")
    parser.add_argument("--assinar", action="store_true")
    parser.add_argument("--confirmar", choices=["APLICAR","REVERTER"])
    args = parser.parse_args()
    check(os.name == "nt" and not sys.flags.optimize and G.name == "iald_seis_etapas_20261214" and M.name == "m6"
          and TOOLS == G/"m6/stage/tools", "Ambiente incorreto")
    action = args.action
    if action == "inventario":
        print("BASE", snapshot())
        return
    if action == "preparar":
        print("PLANO", prepare(args.base))
        return
    value = args.plano
    b, plan = verified(value)
    if action == "compilar":
        check(args.assinar, "Use --assinar apenas na execução autorizada")
        clients(REPO,b,{})
        android.build(b,plan,value)
    elif action == "auditar":
        print("AUDITORIA", android.audit(b,plan,value))
    elif action == "conferir":
        clients(REPO,b,plan["rows"])
        android.valid_audit(value)
        print("CLIENTES OK", VERSIONS, "Git permitido", plan["git"])
    else:
        check(args.confirmar == action.upper(), "Confirmação explícita ausente")
        git_guard(plan)
        if action == "aplicar":
            android.valid_audit(value)
        print("TRANSAÇÃO", transaction(b,plan,value,undo=action=="reverter"))


if __name__ == "__main__":
    sys.modules["empacotar"] = sys.modules[__name__]
    sys.path.insert(0, str(TOOLS))
    try:
        main()
    except Exception as exc:
        print("RECUSADO", type(exc).__name__, str(exc) if isinstance(exc, ValueError) else "verifique entradas e recibos", file=sys.stderr)
        sys.exit(1)
