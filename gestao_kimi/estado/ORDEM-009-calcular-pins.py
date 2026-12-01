from pathlib import Path
import hashlib
import json

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
BASELINE = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AReleituraDoMerge.lean")


def canonical(text: str) -> str:
    return " ".join(text.split())


def sha(text: str) -> str:
    return hashlib.sha256(canonical(text).encode("utf-8")).hexdigest()


statements = {
    "mergeIALD": "def mergeIALD {n : ℕ} (s : Summary n) : CNF n",
    "eliminateIALD": "def eliminateIALD {n : ℕ} (f : CNF (n+1)) : CNF n",
    "solveIALD": "def solveIALD : (n : ℕ) → CNF n → Bool",
    "mergeIALD_spec": """theorem mergeIALD_spec {n : ℕ} (s : Summary n) (x : Fin n → Bool) :
    passes (mergeIALD s) x = Bool.or (passes s.1 x) (passes s.2 x)""",
    "eliminateIALD_spec": """theorem eliminateIALD_spec {n : ℕ} (f : CNF (n+1)) :
    SAT (eliminateIALD f) ↔ SAT f""",
    "solveIALD_spec": """theorem solveIALD_spec (n : ℕ) (f : CNF n) :
    solveIALD n f = true ↔ SAT f""",
    "solveIALD_eq_solve": """theorem solveIALD_eq_solve (n : ℕ) (f : CNF n) :
    solveIALD n f = solve n f""",
    "mergeIALD_identico": """theorem mergeIALD_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → mergeIALD s = s.1""",
}

bodies = {
    "mergeIALD": "if s.1 = s.2 then s.1 else merge s",
    "eliminateIALD": "mergeIALD (summarize f)",
    "solveIALD": """| 0, f => passes f Fin.elim0
  | n+1, f => solveIALD n (eliminateIALD f)""",
}

baseline_bytes = BASELINE.read_bytes()
payload = {
    "protocol": "gestao-kimi-ordem009-pins/v1",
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
output = BASE / "estado" / "ORDEM-009-pins.json"
output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(payload, ensure_ascii=False, indent=2))
