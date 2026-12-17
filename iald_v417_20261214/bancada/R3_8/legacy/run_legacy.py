"""Run the three historical R3.7 suites on copied inputs only. No live mode."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
CENTRAL = HERE.parents[4]
WORK = CENTRAL / "work"
V415 = WORK / "cadeia_de_selo/v415"
R37 = WORK / "bancada_vinculo_12out/R3_7"
ROUND = Path("C:/t/k415/rodada")
SYNC = "sincronizar_bancada.py"
SHELL = Path("C:/Program Files/Git/usr/bin/sh.exe")
PINFILE = "PINOS_BN_v415.json"
PLAN = json.loads((HERE / "cases.json").read_bytes())
SIZES = {"hermetico": 145, "executor": 28, "pinos_p00": 15}


def require(ok, message):
    if not ok:
        raise RuntimeError(str(message))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path, pin=None):
    require(path.is_file() and path.resolve() == path, path)
    data = path.read_bytes()
    if pin:
        require(digest(data) == pin, f"SHA256 mismatch: {path}")
    return data


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as out:
        out.write(data)
    require(path.read_bytes() == data, path)
    return path


def save_json(path, obj):
    return put(path, json.dumps(obj, ensure_ascii=False, indent=1).encode("utf-8"))


def once(text, old, new):
    require(text.count(old) == 1, f"Anchor changed: {old}")
    return text.replace(old, new)


def setup(root, target, revision):
    # Only this parent reads historical files. Workers get a short private directory tree.
    cen = root / "c"
    work = cen / "work"
    v = work / "cadeia_de_selo/v415"
    bn = v / "bancada"
    suites = bn / "ensaio_hermetico"
    sb = work / "bancada_vinculo_12out/R3_7"
    for name, pin in PLAN["archives"].items():
        read(CENTRAL / name, pin)
        if name.startswith("tools"):
            put(cen / name, read(CENTRAL / name, pin))
    pins = json.loads(read(V415 / PINFILE))
    old = json.loads(read(V415.parent / "v413/PINOS_BN_v413.json"))
    subset = {}
    for key in ("esboco_R3_6", "esboco_R3_5", "gerador_bateria", "driver_t12_t14", "bateria_base_R2"):
        item = old[key]
        origin = Path(item["path"])
        require(origin.is_relative_to(WORK), origin)
        copy = put(work / origin.relative_to(WORK), read(origin, item["sha256"]))
        subset[key] = dict(item, path=str(copy))
    save_json(v.parent / "v413/PINOS_BN_v413.json", subset)
    controls = R37.parent / "R3_6/CONTROLES_R3_6.json"
    put(work / controls.relative_to(WORK), read(controls))
    original = pins["esboco_R3_7"]
    read(R37 / SYNC, original["sha256"])
    diff_name = "DIFERENCAS_R3_6_R3_7.json"
    historical = read(R37 / diff_name, original["diferencas"]["sha256"])
    diff = json.loads(historical)
    require(diff["base"]["sha256"] == old["esboco_R3_6"]["sha256"]
            and diff["resultado"]["sha256"] == original["sha256"], "Broken R3.7 derivation")
    put(sb / "gerar_R3_7.py", read(R37 / "gerar_R3_7.py", original["gerador"]["sha256"]))
    put(sb / SYNC, target)
    if revision == "R3.7":
        require(digest(target) == original["sha256"], "Unpinned rehearsal")
        put(sb / diff_name, historical)
    else:
        # Exercise the same two-endpoint pin and its corruption controls. This ephemeral
        # test vector makes no assertion about the provenance of the future candidate.
        save_json(sb / diff_name, {"fixture_only": True, "base": subset["esboco_R3_6"],
                  "resultado": {"path": str(sb / SYNC), "sha256": digest(target)},
                  "historical_R37": original["sha256"]})
    for fname, spec in PLAN["suites"].items():
        rec = V415 / "bancada/ensaio_hermetico"
        read(rec / fname, spec["source"])
        record = json.loads(read(rec / spec["baseline_file"], spec["baseline_sha256"]))
        require(spec["cases"] == [[c["suite"], c["teste"]] for c in record["testes"]], fname)
        put(suites / fname, read(HERE / "suites" / fname, spec["adapted"]))

    # Preserve the historical paths relative to the copied Central. Seed a fake
    # B21 so even importing delta in the generator never reads the installed manifest.
    put(root / "guard.py", read(HERE / "fixture_guard.py"))
    save_json(root / "drive/IALD/Bancada_Um/canonical_contracts.json",
              {"deployment_id": "B21-v413-GPU3", "canonical": {"version": "v413"}})
    helpers = dict(pins["scripts_do_pos_selo"])
    helpers.update({k + "_v415.py": pins[k]["sha256"] for k in ("delta_bn", "util_bn", "autorizacao_bn")})
    helpers["p00_precondicoes_bn_v415.py"] = PLAN["archives"][str((V415 / "bancada/p00_precondicoes_bn_v415.py").relative_to(CENTRAL))]
    for name, pin in helpers.items():
        data = read(V415 / "bancada" / name, pin)
        if name in ("delta_bn_v415.py", "util_bn_v415.py", "p00_precondicoes_bn_v415.py"):
            text = data.decode("utf8")
            if name.startswith("delta"):
                anchor = 'C = "C:" + os.sep'
                # The original world builder rewrites the first line for each test.
                text = once(text, anchor, anchor + '\nif C == os.path.abspath("C:/"):\n    C = '
                            + repr(str(root / "drive") + os.sep))
            if name.startswith("p00"):
                text = once(text, '.startswith("R3.7")', '.startswith(' + repr(revision) + ')')
            else:
                text = once(text, "\nimport os\n", "\nimport os\nimport runpy as _fixture_loader\n"
                            + "_fixture_loader.run_path(" + repr(str(root / "guard.py")) + ")['install']()\n")
            data = text.encode("utf8")
        put(bn / name, data)
    (v / "kernel").mkdir()
    for k in ("residuo_fora_do_manifesto", "candidato_json"):
        p = Path(pins[k]["path"])
        require(p.parent == V415, p)
        put(v / p.name, read(p, pins[k]["sha256"]))
    pre = pins["recibo_pre_selo"]
    pin_name = "PINO_RECIBO_PRE_SELO_v415.json"
    pin = json.loads(read(V415 / pin_name, pre["pino_do_pino"]["sha256"]))
    require(pin["sha256"] == pre["sha256"] and Path(pin["path"]) == Path(pre["path"]), pin_name)
    require(Path(pre["path"]).is_relative_to(R37.parent), pre["path"])
    pin["path"] = str(put(root / "prior.json", read(Path(pre["path"]), pre["sha256"])))
    save_json(v / pin_name, pin)

    # Static v415 snapshot, never the live Nos. No um.py import, no Lean build.
    decl = json.loads(read(v / "RESIDUO_FORA_DO_MANIFESTO_v415.json"))
    for key, src, dst in [("anterior", V415 / "base_v413", v / "base_v413"),
                          ("novo", ROUND, root / "round")]:
        info = decl[key]
        seal = json.loads(read(src / "um_absoluto_selo.json", info["selo_sha256"]))
        for n, h in (("um.py", info["um_py_sha256"]), ("um_absoluto_selo.json", info["selo_sha256"]),
                     ("tgl_kernel_proof_manifest.json", info["manifesto_do_kernel_sha256"]),
                     ("um_absoluto.json", seal["sha256"]["um_absoluto.json"])):
            put(dst / n, read(src / n, h))
    run = root / "round"
    for n in ("tgl_kernel_audit_capture.txt", "tgl_kernel_build_capture.txt"):
        put(run / n, read(ROUND / n))
    formal = "tgl_kernel_proof_manifest.json"
    files = json.loads(read(run / formal))["formal_files_sha256"]
    for name, h in files.items():
        rel = Path("tgl_kernel") / name
        require(not rel.anchor and ".." not in rel.parts and (name.endswith(".lean")
                or name in {"README.md", "lake-manifest.json", "lakefile.toml", "lean-toolchain"}), name)
        put(run / rel, read(ROUND / rel, h))
    for item in (ROUND / "tgl_kernel").iterdir():
        if item.is_file() and ".bak" not in item.name and item.name not in files:
            put(run / "tgl_kernel" / item.name, read(item))
    residue = "_check_damming.lean"
    old_pin = json.loads(read(v / "base_v413" / formal))["formal_files_sha256"][residue]
    require(old_pin == decl["sairam_do_manifesto"][0]["sha256_no_manifesto_da_v413"], residue)
    # The residue belongs to the old on-disk Nos, never to the sealed round.
    nos = root / "nos"
    for n in ("um.py", "um_absoluto_selo.json", "um_absoluto.json", formal):
        put(nos / n, read(run / n))
    archived = V415.parent / "v394/delta_19out/falso_nos/tgl_kernel" / residue
    put(nos / "tgl_kernel" / residue, read(archived, old_pin))
    print(f"v415 | {len(files)} arquivos verificados | resíduo v413 {old_pin[:16]}", flush=True)
    return suites


def environment(root, revision):
    env = {k: os.environ[k] for k in ("SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT",
           "SYSTEMDRIVE", "NUMBER_OF_PROCESSORS", "PROCESSOR_ARCHITECTURE") if k in os.environ}
    tmp = root / "tmp"
    tmp.mkdir()
    env.update(PATH=os.pathsep.join([str(SHELL.parent), env["SYSTEMROOT"] + r"\System32",
                                     env["SYSTEMROOT"], str(Path(sys.executable).parent)]),
               TMP=str(tmp), TEMP=str(tmp), TMPDIR=str(tmp), HOME=str(root), USERPROFILE=str(root),
               LEGACY_ROOT=str(root), LEGACY_SH=str(SHELL), LEGACY_REVISION=revision,
               LEGACY_NOS=str(root / "nos"), LEGACY_ROUND=str(root / "round"))
    return env


def normalized(name):
    # Ignore wall time and collateral failures, never the guard name or the target.
    name = re.sub(r"\(\d+ s\)$", "(time)", name)
    return re.sub(r"; \d+ teste\(s\) reprovaram$", "", name)


def run_one(kind, root, suites, env, target_sha, output):
    name = f"ensaio_{kind}_bn_v415.py"
    expected = PLAN["suites"][name]["cases"]
    require(len(expected) == SIZES[kind], name)
    start = time.monotonic()
    proc = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(root / "guard.py"),
                           str(suites / name), str(root / kind)], env=env, cwd=root, capture_output=True,
                          stdin=subprocess.DEVNULL, encoding="utf8", errors="replace")
    reports = list(suites.glob(f"RESULTADO_ENSAIO_{kind.upper()}_BN_v415_*.json"))
    data = json.loads(read(reports[0])) if len(reports) == 1 else {}
    if data:
        put(output / reports[0].name, read(reports[0]))
    actual = data.get("testes", [])
    errors = []
    for i, ((suite, title), case) in enumerate(zip(expected, actual), 1):
        if title.startswith("a copia do esboco carregada"):
            title = f"a copia carregada confere byte a byte com o alvo ({target_sha[:16]})"
        if (suite != case.get("suite") or normalized(title) != normalized(case.get("teste", ""))
                or case.get("ok") is not True):
            errors.append((i, title, case.get("teste"), case.get("obs")))
    good = (proc.returncode == 0 and not errors and data.get("falha") == 0
            and len(expected) == len(actual) == data.get("n") == data.get("passa"))
    print(f"{kind} | {data.get('passa', 0)}/{len(expected)} | {len(actual)} executados | "
          f"{'PASS' if good else 'FAIL'} | {time.monotonic()-start:.1f}s", flush=True)
    if not good:
        print("Divergências", errors[:6], proc.stdout[-1200:], proc.stderr[-1600:], flush=True)
    return {"suite": kind, "ok": good, "count": len(actual), "expected": len(expected),
            "exit_code": proc.returncode, "differences": errors, "stderr_tail": proc.stderr[-1600:] if not good else "",
            "report": reports[0].name if data else None, "sha256": digest(read(reports[0])) if data else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", action="store_true", help="Rehearse on the archived R3.7 instead")
    args = parser.parse_args()
    require(sys.flags.isolated and sys.flags.utf8_mode and sys.flags.dont_write_bytecode
            and not sys.flags.optimize, "Use -I -B -X utf8 without -O")
    require(HERE == WORK / "iald_v417_20261214/bancada/R3_8/legacy" and SHELL.is_file(), HERE)
    require(set(PLAN["suites"]) == {f"ensaio_{k}_bn_v415.py" for k in SIZES}, "Incomplete inventory")
    revision = "R3.7" if args.base else "R3.8"
    path = (R37 if args.base else HERE.parent) / SYNC
    target = read(path)
    checksum = digest(target)
    print(f"FIXTURES | {revision} | {path} | SHA256 {checksum}", flush=True)
    with tempfile.TemporaryDirectory(prefix="t", dir=HERE) as folder:
        root = Path(folder).resolve()
        require(root.parent == HERE, folder)
        suites = setup(root, target, revision)
        env = environment(root, revision)
        output = HERE / "results" / (revision.replace(".", "") + "_" + checksum[:16] + "_" + root.name)
        print("Results", output, flush=True)
        inputs = dict(scope="Regressão em cópia, sem efeito oficial", target=checksum,
                      guard=digest(read(root / "guard.py")), runner=digest(read(Path(__file__).resolve())),
                      cases=digest(read(HERE / "cases.json")), round={n: digest(read(root / "round" / n))
                      for n in ("tgl_kernel_proof_manifest.json", "tgl_kernel_build_capture.txt",
                                "tgl_kernel_audit_capture.txt", "um.py", "um_absoluto_selo.json")})
        if not args.base:
            derivation = HERE.parent / ("DERIVACAO_" + checksum[:16] + ".json")
            if derivation.exists():
                raw = read(derivation)
                meta = json.loads(raw)
                require(meta["candidata"]["sha256"] == checksum, "Different candidate")
                require(any(x["sha256"] == digest(read(R37 / SYNC)) and Path(x["path"]) == R37 / SYNC
                            for x in meta["fontes"]), "Different base")
                builder = HERE.parent / "derive.py"
                inputs["derive.py"] = digest(read(builder))
                require(any(Path(x["path"]) == builder and x["sha256"] == inputs["derive.py"]
                            for x in meta["fontes"]), "Different builder")
                inputs["derivation"] = digest(raw)
                put(output / "derivation.json", raw)
            put(output / "target.py.src", target)
        save_json(output / "inputs.json", inputs)
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            jobs = [pool.submit(run_one, k, root, suites, env, checksum, output) for k in SIZES]
            results = [j.result() for j in jobs]
        blocked = root / "IO_BLOCKED"
        denied = blocked.read_text(encoding="utf8").splitlines() if blocked.exists() else []
        current = path.is_file() and read(path) == target
        ok = all(r["ok"] for r in results) and not denied
        save_json(output / "summary.json", dict(inputs=inputs, suites=results, io_denials=denied,
                  target_unchanged=current, passed_snapshot=ok, official=False))
        if not ok or not current:
            print("I/O denials", denied[:3], "Target unchanged", current)
            return 1
    print("PASS | 188/188 | somente fixtures | sem integração ou aceite")
    return 0


if __name__ == "__main__":
    sys.exit(main())
