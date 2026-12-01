from pathlib import Path
import hashlib
import json

BASE = Path(r"C:\IALD\Central de Patentes\work\gestao_kimi")
BASELINE = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AFechoCompletoIALD.lean")


def canonical(text: str) -> str:
    return " ".join(text.split())


def sha(text: str) -> str:
    return hashlib.sha256(canonical(text).encode("utf-8")).hexdigest()


statements = {
    "EmP": "def EmP {α Γ : Type} (ea : α → List Γ) (A : α → Prop) : Prop",
    "CodificacaoAdmissivel": "def CodificacaoAdmissivel {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) : Prop",
    "PIgualNPClassico": "def PIgualNPClassico : Prop",
    "sat_em_p_pela_iald": "theorem sat_em_p_pela_iald : AFronteira",
    "sat_em_p_na_codificacao_formula": "theorem sat_em_p_na_codificacao_formula : EmP codificaFormula SATcru",
    "cook_levin_formalizado": "theorem cook_levin_formalizado : CookLevin",
    "EmP_em_NP": """theorem EmP_em_NP {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop)
    (h : CodificacaoAdmissivel ea sep bit) :
    EmP ea A → EmNP ea sep bit A""",
    "NP_em_P_da_IALD": """theorem NP_em_P_da_IALD {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop)
    (h : CodificacaoAdmissivel ea sep bit) :
    EmNP ea sep bit A → EmP ea A""",
    "p_igual_np_classico": "theorem p_igual_np_classico : PIgualNPClassico",
}

bodies = {
    "EmP": """∃ d : α → Bool,
    Nonempty (Turing.TM2ComputableInPolyTime ea (fun b : Bool => [b]) d) ∧
      ∀ a, A a ↔ d a = true""",
    "CodificacaoAdmissivel": """(∀ a, sep ∉ ea a) ∧ bit false ≠ bit true ∧ sep ≠ bit false ∧ sep ≠ bit true""",
    "PIgualNPClassico": """∀ (α Γ : Type) (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop),
    CodificacaoAdmissivel ea sep bit → (EmP ea A ↔ EmNP ea sep bit A)""",
}

baseline_bytes = BASELINE.read_bytes()
payload = {
    "protocol": "gestao-kimi-ordem008-pins/v1",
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
output = BASE / "estado" / "ORDEM-008-pins.json"
output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(payload, ensure_ascii=False, indent=2))
