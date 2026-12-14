from pathlib import Path
import json
import sys

work = Path(__file__).resolve().parent
sys.path.insert(0, str(work.parent / "scientific_memory_sync_20261013"))
from scientific_memory_sync import ScientificMemorySync

plan = json.loads((work / "PROMOTION_PLAN.json").read_bytes())
sync = ScientificMemorySync(work=work / "promotion")
if Path(plan["destination"]) != sync.cm.RELEASES / plan["epoch"]:
    raise ValueError("Destino divergente")
report = sync.verify(plan["epoch"])
if report["generation"] != plan["generation"]:
    raise ValueError("Geração divergente")
print(report["status"], report["generation"], report["documents"], report["chunks"])
