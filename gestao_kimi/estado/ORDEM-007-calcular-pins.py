from pathlib import Path
import hashlib
import json

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
BASELINE = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AProdutorIALD.lean")


def canonical(text: str) -> str:
    return " ".join(text.split())


def sha(text: str) -> str:
    return hashlib.sha256(canonical(text).encode("utf-8")).hexdigest()


statements = {
    "combustivelIALD": "def combustivelIALD (φf : FormulaCrua) : ℕ",
    "produtorIALD": "def produtorIALD (φf : FormulaCrua) : ℕ",
    "decisorIALD": "def decisorIALD (φf : FormulaCrua) : Bool",
    "produtorIALD_correto": """theorem produtorIALD_correto (φf : FormulaCrua) :
    2 ≤ produtorIALD φf ↔ SATcru φf""",
    "decisorIALD_correto": """theorem decisorIALD_correto (φf : FormulaCrua) :
    decisorIALD φf = true ↔ SATcru φf""",
}

bodies = {
    "combustivelIALD": "2 * aCotaDoLivro (nomesDaFita φf) + 1",
    "produtorIALD": """if (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true then 2 else 0""",
    "decisorIALD": "decide (2 ≤ produtorIALD φf)",
}

baseline_bytes = BASELINE.read_bytes()
payload = {
    "protocol": "gestao-kimi-ordem007-pins/v1",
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
output = BASE / "estado" / "ORDEM-007-pins.json"
output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(payload, ensure_ascii=False, indent=2))
