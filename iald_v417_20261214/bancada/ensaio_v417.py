from pathlib import Path
import shutil, os
OLD=Path(r"C:/IALD/Central de Patentes/work/iald_v416_20261201/bancada")
ROOT=Path(r"C:/IALD/Central de Patentes/work/iald_v417_20261214/bancada")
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


CHAIN = WORK / "cadeia_de_selo"

TUNNEL = CENTRAL / "Chatgpt/TUNEL/DO_CHATGPT/ORDEM_019"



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
    root = ROOT
    inputs = root / "insumos"
    execution = root / "ensaio"
    execution.mkdir(exist_ok=False)
    prev = OLD / "R2/insumos"
    older = prev / "v416"
    replay_bench = prev / "B22"
    newer = inputs / "v417"
    record = read(CHAIN / "v417/APLICADO_AO_CANONICO_20261214_033959.json")
    original_round = Path(record["rodada"]["pasta"])
    assert original_round.resolve() == Path("C:/t/k417/rodada").resolve()
    prior = read(prev / "PINOS_PREPARACAO_v416.json")
    tool_pins = prior["tools"]
    for entry in tool_pins.values():
        verify(Path(entry["path"]).read_bytes(), entry)
    script = Path(tool_pins["esboco_R3_7"]["path"])
    r37 = load_module(script)
    names = ("um.py","um_absoluto.json","tgl_kernel_proof_manifest.json")
    for name in (*names,"um_absoluto_selo.json"):
        copy_bytes((original_round / name).read_bytes(), newer / name)
    chain = []
    for v, source in [(415,prev/"v415"),(416,older),(417,newer)]:
        r37.ler_nos(source,f"v{v}")
        if v==415:
            continue
        previous = prev/f"v{v-1}"
        a = next((CHAIN/f"v{v}").glob("APLICADO_AO_CANONICO_*.json"))
        rec = read(a)
        cand = Path(rec["candidato"]["caminho"])
        assert rec["base"]==f"v{v-1}" and rec["versao"]==f"v{v}"
        assert read(cand)["base_sha256"]==pin(previous/"um.py")["sha256"]
        assert pin(cand)["sha256"][:16]==rec["candidato"]["sha16_arquivo"]
        for n in ("um.py","um_absoluto_selo.json","tgl_kernel_proof_manifest.json"):
            assert rec["backups"][n]["sha256"]==pin(previous/n)["sha256"], n
        assert rec["rodada"]["selo_sha256"]==pin(source/"um_absoluto_selo.json")["sha256"]
        assert rec["candidato"]["um_py_sha256"]==pin(source/"um.py")["sha256"]
        chain.append(dict(base=rec["base"],version=rec["versao"],install=pin(a),candidate=pin(cand),pre_seal=rec["pino_recibo_pre_selo"],previous=[pin(previous/n) for n in names],seal=pin(source/"um_absoluto_selo.json")))
    write(root/"CADEIA.json", chain)
    candidate_file = CHAIN/"v417/CANDIDATO_v417.json"
    python = [sys.executable, "-I", "-B", "-X", "utf8"]
    battery = inputs / "BATERIA_VINCULO_v417.json"
    run(python + [tool_pins["gerador_bateria"]["path"], "--base", tool_pins["bateria_base_R2"]["path"],
        "--base-sha256", tool_pins["bateria_base_R2"]["sha256"], "--versao", "v417", "--nos", str(newer),
        "--driver", tool_pins["driver_t12_t14"]["path"], "--sandbox", "--pino-saida",
        str(inputs / "PINO_UM_PY_v417.json"), "--saida", str(battery)], execution / "gerar_bateria.log", execution)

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
        prior_audit=pin(prev / "rodada/tgl_kernel/TGL/Audit.lean"), verified_formal_files=len(proof["formal_files_sha256"])))
    try:
        run(python + [str(generator), "--rodada", str(round_copy), "--versao", "v417", "--anterior-dir",
            str(older), "--audit-anterior", str(prev / "rodada/tgl_kernel/TGL/Audit.lean"), "--candidato-json", str(candidate_file),
            "--saida-dir", str(inputs / "t17")], execution / "gerar_t17.log", execution)
        kernel = inputs / "t17/kernel/KERNEL_RECIBO_v417.json"
        criteria = inputs / "t17/vinculo/CRITERIOS_v417.json"
        evidence = dict(kernel=pin(kernel), criteria=pin(criteria))
    except RuntimeError as exc:
        kernel = criteria = None
        evidence = dict(error=str(exc))

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    canonical, _ = r37.carregar_canonical(replay_bench)
    before = r37.estado_anterior(replay_bench, canonical)
    info = r37.ler_nos(newer, "v417")
    if before["estado_do_contrato_instalado"] != "OK":
        raise RuntimeError("Invalid B22 copy")
    battery_hash = pin(battery)["sha256"]
    suite, _, _ = r37.carregar_bateria(battery, battery_hash, "ensaio", "pos_selo", True)
    r37.conferir_pinos_da_versao(suite, info, "v417")
    drift = r37.sonda_pos_selo_em_ram(replay_bench, canonical, before, info)
    if not drift["recusou"] or drift["codigo"] != "PIN_CHANGED":
        raise RuntimeError(f"Unexpected stale B22 response: {drift}")
    new, contract, label, generation = r37.regenerar(replay_bench, before, info, "v417", None,
        pin(script)["sha256"], battery_hash, "ensaio", False, stamp, None, False)
    stage = execution / "raiz"
    candidate, _ = r37.montar_staging(replay_bench, new, stage, r37.json_bytes(new), (label, contract))
    identity = r37.conferir_repinagem(canonical, candidate, info, "v417", "ensaio_pos_selo_em_copia")
    copies = r37.copiar_testes(suite, stage)
    context = dict(py=sys.executable, raiz=str(stage), candidate=str(candidate), nos=str(newer),
        versao="v417", recibos=str(execution / "recibos"), tunel=str(TUNNEL), saida=str(execution),
        rotulo="V" + stamp, kernel_recibo=str(kernel) if kernel else "",
        kernel_recibo_sha256=evidence.get("kernel", {}).get("sha256", ""),
        um_py_path=info["um_py"]["path"], um_py_sha256=info["um_py"]["sha256"],
        um_py_bytes=info["um_py"]["bytes"], selo_sha256=info["selo"]["sha256"])
    criteria_value = r37.carregar_criterios(criteria, pin(criteria)["sha256"], "v417") if criteria else None
    result = r37.rodar_bateria(suite, context, execution / "recibos", "ensaio", "pos_selo", True,
        None, info, copies, criteria_value)
    write(execution/"RESULTADO.json",dict(scope="ENSAIO_OFFLINE_POS_SELO",generation=generation,identity=identity,stale_control=drift,battery=pin(battery),t17=evidence,result=result))
    print([(t["id"],t["resultado"]) for t in result["testes"]])

if __name__=="__main__":
    main()
