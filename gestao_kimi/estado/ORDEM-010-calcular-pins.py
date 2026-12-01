from pathlib import Path
import hashlib
import json

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
BASELINE = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AMedidaDasFases.lean")


def canonical(text: str) -> str:
    return " ".join(text.split())


def sha(text: str) -> str:
    return hashlib.sha256(canonical(text).encode("utf-8")).hexdigest()


statements = {
    "zeroMedida": "def zeroMedida : MedidaFase",
    "somaMedida": "def somaMedida (a b : MedidaFase) : MedidaFase",
    "mergeMedido": "def mergeMedido {n : ℕ} (s : Summary n) : CNF n × MedidaFase",
    "solveMedido": "def solveMedido : (n : ℕ) → CNF n → Bool × MedidaFase",
    "mergeMedido_primeiro": """theorem mergeMedido_primeiro {n : ℕ} (s : Summary n) :
    (mergeMedido s).1 = mergeIALD s""",
    "mergeMedido_identico": """theorem mergeMedido_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → (mergeMedido s).2 = ⟨1, 1, 0, 0⟩""",
    "mergeMedido_distinto": """theorem mergeMedido_distinto {n : ℕ} (s : Summary n) :
    s.1 ≠ s.2 → (mergeMedido s).2 = ⟨1, 0, 1, s.1.length * s.2.length⟩""",
    "solveMedido_primeiro": """theorem solveMedido_primeiro (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = solveIALD n f""",
    "solveMedido_correto": """theorem solveMedido_correto (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = true ↔ SAT f""",
    "solveMedido_eq_solve": """theorem solveMedido_eq_solve (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = solve n f""",
}

bodies = {
    "zeroMedida": "⟨0, 0, 0, 0⟩",
    "somaMedida": """⟨a.comparacoes + b.comparacoes, a.identidades + b.identidades,
    a.distintas + b.distintas, a.produtos + b.produtos⟩""",
    "mergeMedido": """if s.1 = s.2 then (s.1, ⟨1, 1, 0, 0⟩)
    else (merge s, ⟨1, 0, 1, s.1.length * s.2.length⟩)""",
    "solveMedido": """| 0, f => (passes f Fin.elim0, zeroMedida)
  | n+1, f =>
    let m := mergeMedido (summarize f)
    let r := solveMedido n (eliminateIALD f)
    (r.1, somaMedida m.2 r.2)""",
}

baseline_bytes = BASELINE.read_bytes()
payload = {
    "protocol": "gestao-kimi-ordem010-pins/v1",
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
output = BASE / "estado" / "ORDEM-010-pins.json"
output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(payload, ensure_ascii=False, indent=2))
