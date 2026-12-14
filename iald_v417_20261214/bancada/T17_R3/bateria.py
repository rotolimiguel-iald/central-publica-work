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
    inputs = ROOT / "insumos"
    execution = ROOT / "T17_R3/bateria"
    execution.mkdir(exist_ok=False)
    prev = OLD / "R2/insumos"
    replay_bench = prev / "B22"
    newer = inputs / "v417"
    prior = read(prev / "PINOS_PREPARACAO_v416.json")
    tool_pins = prior["tools"]
    for entry in tool_pins.values():
        verify(Path(entry["path"]).read_bytes(), entry)
    script = Path(tool_pins["esboco_R3_7"]["path"])
    r37 = load_module(script)
    battery = inputs / "BATERIA_VINCULO_v417.json"
    verify(battery.read_bytes(), read(ROOT / "ensaio/RESULTADO.json")["battery"])
    kernel = criteria = None
    evidence = {"oficial":"sem recibo admissivel"}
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

