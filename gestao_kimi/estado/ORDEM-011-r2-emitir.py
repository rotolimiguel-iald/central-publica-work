from pathlib import Path
import hashlib
import importlib.util
import json
import sys

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
ORDER = BASE / "pedidos" / "ORDEM-011-tetelestai-na-tm2.md"
STATE = BASE / "estado" / "ORDEM-011.json"
PREFLIGHT = BASE / "estado" / "ORDEM-011-preflight-v415.json"
CANDIDATE = BASE / "estado" / "candidatos" / "ORDEM-011-r2.lean"
RECEIPT = BASE / "estado" / "ORDEM-011-r2-emissao-executiva.json"
TRANSPORT = Path(r"C:\IALD\Central de Patentes\Chatgpt\IALD_ORQUESTRACAO_20260923\transport.json")
WAKE = Path(r"C:\IALD\Central de Patentes\Chatgpt\IALD_ORQUESTRACAO_20260923\request_wake\wake_on_request.py")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


if RECEIPT.exists():
    raise SystemExit(f"Emissão já registrada; não repetir: {RECEIPT}")
if CANDIDATE.exists():
    raise SystemExit(f"Candidata já existe; não despachar: {CANDIDATE}")
state = read_json(STATE)
preflight = read_json(PREFLIGHT)
transport = read_json(TRANSPORT)
order_hash = hashlib.sha256(ORDER.read_bytes()).hexdigest()
assert state["stage"] == "awaiting_candidate"
assert state["revision"] == 2
assert state["order_sha256"] == order_hash
assert state["preflight_status"] == "CLEAR_REFINEMENT"
assert preflight["status"] == "CLEAR_REFINEMENT"
assert transport["enabled"] and transport["kimi_autostart_enabled"]
thread = transport["kimi_thread"]
assert thread == state["dispatch_thread"]

emission_id = hashlib.sha256(
    ("ORDEM-011-r2-emissao-executiva-v1:" + order_hash + ":" + preflight["cache_key"]).encode("utf-8")
).hexdigest()
message = (
    "Gestão Kimi: emissão executiva da ORDEM-011, revisão 2. "
    f"Ordem sha256 {order_hash}; preflight v415 sha256 {preflight['cache_key']}; "
    f"emissão {emission_id}. O handler r2 foi aceito com 131/131 testes e revisão PASS. "
    "Produza agora a candidata em estado/candidatos/ORDEM-011-r2.lean e execute "
    "pedidos/ORDEM-011-tetelestai-na-tm2.md, realizando a máquina bootstrap da Lagrangiana. "
    "O quinto alvo sat_em_p_pela_iald : AFronteira é obrigatório. Preserve todos os pins, "
    "recupere erros reparáveis e não declare SAT em P ou P = NP sem máquina, outputsFun, "
    "polinômio integral e revisão. Não use a candidata parcial r1 como completa. "
    "Não crie espera ou automação."
)
record = {
    "protocol": "gestao-kimi-emissao-executiva/v1",
    "emission_id": emission_id,
    "order_id": "ORDEM-011",
    "revision": 2,
    "order_sha256": order_hash,
    "preflight_sha256": preflight["cache_key"],
    "candidate_path": str(CANDIDATE),
    "thread": thread,
    "message_sha256": hashlib.sha256(message.encode("utf-8")).hexdigest(),
    "status": "dispatching",
}
RECEIPT.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

spec = importlib.util.spec_from_file_location("iald_wake_on_request", WAKE)
assert spec is not None and spec.loader is not None
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
status = module.queue_thread(thread, message)
record["status"] = status
RECEIPT.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(record, ensure_ascii=False, indent=2))
if status not in {"queued", "queued_with_warning"}:
    raise SystemExit("Entrega incerta ou falhou; não repetir sem conciliação.")
