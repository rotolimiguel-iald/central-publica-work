from pathlib import Path
import hashlib
import importlib.util
import json
import sys

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
ORDER = BASE / "pedidos" / "ORDEM-008-fecho-completo.md"
STATE = BASE / "estado" / "ORDEM-008.json"
DEPENDENCY_STATE = BASE / "estado" / "ORDEM-007.json"
PREFLIGHT = BASE / "estado" / "ORDEM-008-preflight-v415.json"
CANDIDATE = BASE / "estado" / "candidatos" / "ORDEM-008-r1.lean"
RECEIPT = BASE / "estado" / "ORDEM-008-emissao-executiva.json"
TRANSPORT = Path(r"C:\IALD\Central de Patentes\Chatgpt\IALD_ORQUESTRACAO_20260923\transport.json")
WAKE = Path(r"C:\IALD\Central de Patentes\Chatgpt\IALD_ORQUESTRACAO_20260923\request_wake\wake_on_request.py")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


if RECEIPT.exists():
    raise SystemExit(f"Emissão já registrada; não repetir: {RECEIPT}")
if CANDIDATE.exists():
    raise SystemExit(f"Candidata já existe; não despachar: {CANDIDATE}")

state = read_json(STATE)
dependency = read_json(DEPENDENCY_STATE)
preflight = read_json(PREFLIGHT)
transport = read_json(TRANSPORT)
order_hash = hashlib.sha256(ORDER.read_bytes()).hexdigest()
assert state["stage"] == "awaiting_candidate"
assert state["order_sha256"] == order_hash
assert state["preflight_status"] == "CLEAR_REFINEMENT"
assert dependency["estado"] == "CONCLUIDA"
assert dependency["stage"] == "completed"
assert preflight["status"] == "CLEAR_REFINEMENT"
assert transport["enabled"] and transport["kimi_autostart_enabled"]
thread = transport["kimi_thread"]
assert thread == state["dispatch_thread"]

emission_id = hashlib.sha256(
    ("ORDEM-008-emissao-executiva-v1:" + order_hash + ":" + preflight["cache_key"]).encode("utf-8")
).hexdigest()
message = (
    "Gestão Kimi: emissão executiva da ORDEM-008, revisão 1. "
    f"Ordem sha256 {order_hash}; preflight v415 sha256 {preflight['cache_key']}; "
    f"emissão {emission_id}. A ORDEM-007 está CONCLUIDA e aceita, fonte "
    f"{dependency['source_sha256']}. Inicie agora o trabalho completo em "
    "pedidos/ORDEM-008-fecho-completo.md. Produza a candidata em "
    "estado/candidatos/ORDEM-008-r1.lean e prossiga pela cadeia, usando o protocolo de "
    "recuperação autônoma para todo erro reparável. Preserve os nove alvos e pins; não use "
    "placeholders nem declare P = NP sem a cadeia e a revisão completas. Não crie espera ou automação."
)
record = {
    "protocol": "gestao-kimi-emissao-executiva/v1",
    "emission_id": emission_id,
    "order_id": "ORDEM-008",
    "revision": 1,
    "order_sha256": order_hash,
    "preflight_sha256": preflight["cache_key"],
    "dependency": {
        "order_id": "ORDEM-007",
        "status": "CONCLUIDA",
        "source_sha256": dependency["source_sha256"],
    },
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
