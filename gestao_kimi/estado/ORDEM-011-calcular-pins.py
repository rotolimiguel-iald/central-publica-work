from pathlib import Path
import hashlib
import json

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
BASELINE = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\ATetelestaiNaTM2.lean")


def canonical(text: str) -> str:
    return " ".join(text.split())


def sha(text: str) -> str:
    return hashlib.sha256(canonical(text).encode("utf-8")).hexdigest()


statements = {
    "leitorTetelestai": "def leitorTetelestai (φf : FormulaCrua) : Bool",
    "leitorTetelestai_correto": """theorem leitorTetelestai_correto (φf : FormulaCrua) :
    leitorTetelestai φf = true ↔ SATcru φf""",
    "satisfazivel_iff_satcru": """theorem satisfazivel_iff_satcru (φf : FormulaCrua) :
    satisfazivel φf ↔ SATcru φf""",
    "leitorTetelestai_eq_decideSAT": "theorem leitorTetelestai_eq_decideSAT : leitorTetelestai = decideSAT",
    "sat_em_p_pela_iald": "theorem sat_em_p_pela_iald : AFronteira",
}
bodies = {
    "leitorTetelestai": "solveIALD (nomesDaFita φf) (paraCNF φf)",
}
baseline_bytes = BASELINE.read_bytes()
payload = {
    "protocol": "gestao-kimi-ordem011-pins/v1",
    "statement_type_sha256": {name: sha(text) for name, text in statements.items()},
    "definition_body_sha256": {name: sha(text) for name, text in bodies.items()},
    "canonical_statements": {name: canonical(text) for name, text in statements.items()},
    "canonical_bodies": {name: canonical(text) for name, text in bodies.items()},
    "baseline": {
        "path": str(BASELINE),
        "bytes": len(baseline_bytes),
        "sha256": hashlib.sha256(baseline_bytes).hexdigest(),
    },
}
output = BASE / "estado" / "ORDEM-011-pins.json"
output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(payload, ensure_ascii=False, indent=2))
