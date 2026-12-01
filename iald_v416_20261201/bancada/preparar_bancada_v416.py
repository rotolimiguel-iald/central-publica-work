"""Prepare and exercise the published v416 Bench battery on an isolated copy."""
import hashlib
import importlib.util
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

CENTRAL = Path("C:/IALD/Central de Patentes")
WORK = CENTRAL / "work"
BENCH = Path("C:/IALD/Bancada_Um")
VAULT = CENTRAL / "vault/originals_copy/um_unificado_v415"
CHAIN = WORK / "cadeia_de_selo"
REPO = Path("C:/IALD/Artigo/the_boundary")
TUNNEL = CENTRAL / "Chatgpt/TUNEL/DO_CHATGPT/ORDEM_019"
DESTINATION = WORK / "iald_v416_20261201/bancada"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=digest(raw))


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def verify(raw, entry):
    if len(raw) != entry["bytes"] or digest(raw) != entry["sha256"]:
        raise ValueError(f"Pin mismatch: {entry['path']}")


def copy_bytes(raw, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(raw)


def run(args, log, cwd):
    result = subprocess.run(args, cwd=cwd, capture_output=True)
    copy_bytes(result.stdout + b"\n[stderr]\n" + result.stderr, log)
    if result.returncode:
        raise RuntimeError(f"Exit {result.returncode}. See {log}")


def load_module(path):
    spec = importlib.util.spec_from_file_location("bench_r37", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    root = Path(sys.argv[1]).resolve()
    if root not in (DESTINATION.resolve(), (DESTINATION / "R2").resolve()):
        raise ValueError("Unexpected isolated destination")
    root.mkdir(exist_ok=False)
    inputs = root / "insumos"
    execution = root / "ensaio"
    execution.mkdir()
    older = inputs / "v415"
    replay_bench = inputs / "B22"
    newer = inputs / "v416"
    prior = read(CHAIN / "v415/PINOS_BN_v415.json")
    historical = CHAIN / "v416/APLICADO_AO_CANONICO_20261201_094311.json"
    record = read(historical)
    if record["pino_recibo_pre_selo"]["ok"] is not False:
        raise ValueError("Historical record changed")
    tool_pins = {key: prior[key] for key in (
        "esboco_R3_7", "gerador_bateria", "driver_t12_t14", "bateria_base_R2")}
    for entry in tool_pins.values():
        verify(Path(entry["path"]).read_bytes(), entry)
    script = Path(tool_pins["esboco_R3_7"]["path"])
    r37 = load_module(script)

    git = ["git", "-C", str(REPO)]
    commit = subprocess.check_output(git + ["rev-parse", "refs/remotes/origin/main"]).decode().strip()
    tree = {}
    for line in subprocess.check_output(git + ["ls-tree", "-rz", commit]).split(b"\0"):
        if line:
            meta, name = line.split(b"\t", 1)
            tree[name.decode()] = meta.split()[-1].decode()
    prefix = next(name.rsplit("/", 1)[0] for name in tree if name.endswith("/um.py") and name.startswith("Um (absoluto)"))
    def blob(name):
        return subprocess.check_output(git + ["cat-file", "blob", tree[f"{prefix}/{name}"]])

    seal_bytes = blob("um_absoluto_selo.json")
    if digest(seal_bytes) != record["rodada"]["selo_sha256"]:
        raise ValueError("origin/main does not contain the expected v416 seal")
    seal = json.loads(seal_bytes)
    names = ("um.py", "um_absoluto.json", "tgl_kernel_proof_manifest.json")
    copy_bytes(seal_bytes, newer / "um_absoluto_selo.json")
    for name in names:
        raw = blob(f"Lean/{name}" if name.endswith("proof_manifest.json") else name)
        if digest(raw) != seal["sha256"][name]:
            raise ValueError(name)
        copy_bytes(raw, newer / name)
    for name in ("um_absoluto_selo.json", *names):
        copy_bytes((VAULT / name).read_bytes(), older / name)
    r37.ler_nos(older, "v415")
    r37.ler_nos(newer, "v416")

    manifest_file = BENCH / "canonical_contracts.json"
    original_manifest = pin(manifest_file)
    manifest = read(manifest_file)
    if manifest["deployment_id"] != "B22-v415-20261126-R1":
        raise ValueError("Expected production baseline B22")
    for field, name in (("script", "um.py"), ("seal", "um_absoluto_selo.json")):
        verify((older / name).read_bytes(), manifest["canonical"][field])
        manifest["canonical"][field]["path"] = str(older / name)
    allowed_roots = [Path(path).resolve() for path in (
        "C:/IALD/Artigo", "C:/IALD/observaveis_tgl/tgl_data_cache/pantheon",
        "C:/IALD/projetos_pyhton/acom/tgl_data_cache")]
    for entry in manifest["code"] + manifest["sources"]:
        original = Path(entry["path"])
        absolute = original.is_absolute()
        source = (BENCH / original).resolve()
        allowed = allowed_roots if absolute else [BENCH.resolve()]
        if not any(source.is_relative_to(path) for path in allowed):
            raise ValueError(f"Unexpected source: {source.name}")
        raw = source.read_bytes()
        verify(raw, entry)
        relative = Path("externas") / digest(str(source).encode())[:16] / source.name if absolute else original
        target = (replay_bench / relative).resolve()
        if not target.is_relative_to(replay_bench):
            raise ValueError("Copy escaped isolated folder")
        if not target.exists():
            copy_bytes(raw, target)
        else:
            verify(target.read_bytes(), entry)
        if absolute:
            entry["path"] = relative.as_posix()
    write(replay_bench / "canonical_contracts.json", manifest)
    candidate_file = CHAIN / "v416/CANDIDATO_v416.json"
    write(inputs / "PINOS_PREPARACAO_v416.json", dict(
        scope="PREPARATION_ONLY", remote_tracking_commit=commit, historical_install=pin(historical),
        historical_pre_seal=record["pino_recibo_pre_selo"], production_manifest=original_manifest,
        tools=tool_pins, candidate=pin(candidate_file), sources=[pin(newer / name) for name in (*names, "um_absoluto_selo.json")]))

    python = [sys.executable, "-I", "-B", "-X", "utf8"]
    battery = inputs / "BATERIA_VINCULO_v416.json"
    run(python + [tool_pins["gerador_bateria"]["path"], "--base", tool_pins["bateria_base_R2"]["path"],
        "--base-sha256", tool_pins["bateria_base_R2"]["sha256"], "--versao", "v416", "--nos", str(newer),
        "--driver", tool_pins["driver_t12_t14"]["path"], "--sandbox", "--pino-saida",
        str(inputs / "PINO_UM_PY_v416.json"), "--saida", str(battery)], execution / "gerar_bateria.log", execution)

    # The adopted generator derives new T17 inputs from sealed formal bytes and original captures.
    original_round = Path(record["rodada"]["pasta"])
    round_copy = inputs / "rodada"
    for name in (*names, "um_absoluto_selo.json"):
        copy_bytes((newer / name).read_bytes(), round_copy / name)
    build_audit = ("tgl_kernel_build_capture.txt", "tgl_kernel_audit_capture.txt")
    for name in build_audit:
        copy_bytes((original_round / name).read_bytes(), round_copy / name)
    proof = read(newer / "tgl_kernel_proof_manifest.json")
    for name, expected in proof["formal_files_sha256"].items():
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Unexpected kernel path")
        raw = (original_round / "tgl_kernel" / relative).read_bytes()
        if digest(raw) != expected:
            raise ValueError(name)
        copy_bytes(raw, round_copy / "tgl_kernel" / relative)
    generator = CHAIN / "v415/bancada/gerar_kernel_recibo_e_criterios_v415.py"
    write(execution / "T17_FONTES.json", dict(generator=pin(generator), captures=[pin(round_copy / name) for name in build_audit],
        prior_audit=pin(VAULT / build_audit[1]), verified_formal_files=len(proof["formal_files_sha256"])))
    try:
        run(python + [str(generator), "--rodada", str(round_copy), "--versao", "v416", "--anterior-dir",
            str(older), "--audit-anterior", str(VAULT / build_audit[1]), "--candidato-json", str(candidate_file),
            "--saida-dir", str(inputs / "t17")], execution / "gerar_t17.log", execution)
        kernel = inputs / "t17/kernel/KERNEL_RECIBO_v416.json"
        criteria = inputs / "t17/vinculo/CRITERIOS_v416.json"
        evidence = dict(kernel=pin(kernel), criteria=pin(criteria))
    except RuntimeError as exc:
        kernel = criteria = None
        evidence = dict(error=str(exc))

    # The official CLI has a closed output allowlist. Preserve its response and invoke
    # only the preparation and battery functions on copies inside the requested folder.
    cli = subprocess.run(python + [str(script), "--nos", str(newer), "--bancada", str(replay_bench),
        "--versao", "v416", "--modo", "ensaio", "--fase", "pos_selo", "--sandbox",
        "--bateria", str(battery), "--saida", str(execution / "cli")], cwd=execution, capture_output=True)
    copy_bytes(cli.stdout + b"\n[stderr]\n" + cli.stderr, execution / "cli.log")
    if cli.returncode != 2 or b"SAIDA_FORA_DAS_RAIZES_PERMITIDAS" not in cli.stdout:
        raise RuntimeError("Unexpected official CLI response")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    canonical, _ = r37.carregar_canonical(replay_bench)
    before = r37.estado_anterior(replay_bench, canonical)
    info = r37.ler_nos(newer, "v416")
    if before["estado_do_contrato_instalado"] != "OK":
        raise RuntimeError("Invalid B22 copy")
    battery_hash = pin(battery)["sha256"]
    suite, _, _ = r37.carregar_bateria(battery, battery_hash, "ensaio", "pos_selo", True)
    r37.conferir_pinos_da_versao(suite, info, "v416")
    drift = r37.sonda_pos_selo_em_ram(replay_bench, canonical, before, info)
    if not drift["recusou"] or drift["codigo"] != "PIN_CHANGED":
        raise RuntimeError(f"Unexpected stale B22 response: {drift}")
    new, contract, label, generation = r37.regenerar(replay_bench, before, info, "v416", None,
        pin(script)["sha256"], battery_hash, "ensaio", False, stamp, None, False)
    stage = execution / "raiz"
    candidate, _ = r37.montar_staging(replay_bench, new, stage, r37.json_bytes(new), (label, contract))
    identity = r37.conferir_repinagem(canonical, candidate, info, "v416", "ensaio_pos_selo_em_copia")
    copies = r37.copiar_testes(suite, stage)
    context = dict(py=sys.executable, raiz=str(stage), candidate=str(candidate), nos=str(newer),
        versao="v416", recibos=str(execution / "recibos"), tunel=str(TUNNEL), saida=str(execution),
        rotulo="V" + stamp, kernel_recibo=str(kernel) if kernel else "",
        kernel_recibo_sha256=evidence.get("kernel", {}).get("sha256", ""),
        um_py_path=info["um_py"]["path"], um_py_sha256=info["um_py"]["sha256"],
        um_py_bytes=info["um_py"]["bytes"], selo_sha256=info["selo"]["sha256"])
    criteria_value = r37.carregar_criterios(criteria, pin(criteria)["sha256"], "v416") if criteria else None
    result = r37.rodar_bateria(suite, context, execution / "recibos", "ensaio", "pos_selo", True,
        None, info, copies, criteria_value)
    if pin(manifest_file) != original_manifest:
        raise RuntimeError("Production baseline changed concurrently")
    write(execution / "RESULTADO.json", dict(scope="OFFLINE_POST_SEAL_REPLAY; NO_PRODUCTION_ADMISSION",
        generation=generation, official_cli_returncode=cli.returncode, stale_control=drift,
        identity=identity, battery=pin(battery), t17=evidence, result=result,
        historical_pre_seal_absent=True, production_manifest_unchanged=True))
    print([(test["id"], test["resultado"]) for test in result["testes"]])


if __name__ == "__main__":
    main()
