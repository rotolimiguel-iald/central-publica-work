from pathlib import Path
import hashlib
import json
import sys

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
sys.path.insert(0, str(BASE))
import executar_pedidos_kimi as executor

path = BASE / "pedidos" / "ORDEM-008-fecho-completo.md"
order = executor.parse_order(
    path,
    base_dir=executor.DEFAULT_BASE,
    workshop=executor.DEFAULT_WORKSHOP,
)
print(json.dumps({
    "status": "VALIDADA_SEM_EXECUTAR",
    "id": order.order_id,
    "acao": order.action,
    "modulo": order.module,
    "revisao": order.revision,
    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    "bytes": path.stat().st_size,
}, ensure_ascii=False, indent=2))
