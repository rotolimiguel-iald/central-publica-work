import Mathlib

set_option autoImplicit false

namespace TGLExt

/-!
# O Espelho Condicional (J-PR — Propagation Redundancy)

Formaliza a definição canônica de Espelho (parábola do braço direito):
1. Não é cópia (`espelho_nao_e_copia`): inverte estritamente a paridade em pelo menos
   um literal de `C` (`clauseSatBy ω C`).
2. Fecha o resíduo de fronteira (`fecha_fronteira`): toda cláusula tocada que não
   fica satisfeita em `ω` é absorvida por propagação unitária (BCP) sob `φ ∧ ¬C`.
3. Preserva o invariante do Operador (`espelho_preserva_sat`): `SAT φ ↔ SAT (C :: φ)`,
   mesmo cortando soluções reais de `φ` (`espelho_corta_solucoes_preservando_o_um`).
4. Cadeia fechada (`cadeia_espelhos_implica_unsat`): se uma sequência de passos
   RUP e Espelhos Condicionais deriva `[]`, então `¬ SAT φ`.

Estatuto: `[PROVED]` (correção do espelho no trio padrão; `AFronteira` segue `[OPEN]`).
-/

abbrev PRLit := ℕ × Bool
abbrev PRClause := List PRLit
abbrev PRCNF := List PRClause
abbrev PAssign := ℕ → Option Bool

def PRLit.neg (l : PRLit) : PRLit := (l.1, !l.2)

def evalPRLit (τ : ℕ → Bool) (l : PRLit) : Bool := (τ l.1 == l.2)

def evalPRClause (τ : ℕ → Bool) (c : PRClause) : Bool := c.any (evalPRLit τ)

def evalPRCNF (τ : ℕ → Bool) (φ : PRCNF) : Bool := φ.all (evalPRClause τ)

def PRSAT (φ : PRCNF) : Prop := ∃ τ : ℕ → Bool, evalPRCNF τ φ = true

lemma evalPRLit_neg (τ : ℕ → Bool) (l : PRLit) :
    evalPRLit τ l.neg = !evalPRLit τ l := by
  rcases l with ⟨v, p⟩
  cases h : τ v <;> cases p <;> simp [evalPRLit, PRLit.neg, h]

/-- Projeção espelhada: sobrepõe o espelho parcial `ω` sobre a atribuição `τ`. -/
def override (τ : ℕ → Bool) (ω : PAssign) : ℕ → Bool :=
  fun v => (ω v).getD (τ v)

/-- `ω` satisfaz diretamente a cláusula `c`. -/
def clauseSatBy (ω : PAssign) (c : PRClause) : Prop :=
  ∃ l ∈ c, ω l.1 = some l.2

/-- Literal `l` não falsificado pelo espelho parcial `ω`. -/
def litNotFalsifiedBy (ω : PAssign) (l : PRLit) : Bool :=
  match ω l.1 with
  | some b => b == l.2
  | none   => true

/-- Resíduo de fronteira da cláusula `c` sob o espelho `ω`. -/
def reduceClause (ω : PAssign) (c : PRClause) : PRClause :=
  c.filter (litNotFalsifiedBy ω)

lemma evalPRClause_override_of_satBy (τ : ℕ → Bool) (ω : PAssign) (c : PRClause)
    (h : clauseSatBy ω c) : evalPRClause (override τ ω) c = true := by
  rcases h with ⟨⟨v, p⟩, hmem, hω⟩
  rw [evalPRClause, List.any_eq_true]
  exact ⟨(v, p), hmem, by simp [evalPRLit, override, hω]⟩

lemma evalPRClause_override_of_reduce (τ : ℕ → Bool) (ω : PAssign) (c : PRClause)
    (h : evalPRClause τ (reduceClause ω c) = true) :
    evalPRClause (override τ ω) c = true := by
  rw [evalPRClause, List.any_eq_true] at h ⊢
  rcases h with ⟨⟨v, p⟩, hmem, hev⟩
  rw [reduceClause, List.mem_filter] at hmem
  refine ⟨(v, p), hmem.1, ?_⟩
  cases hω : ω v with
  | none =>
    simpa [evalPRLit, override, hω] using hev
  | some b =>
    have hb : (b == p) = true := by simpa [litNotFalsifiedBy, hω] using hmem.2
    simp [evalPRLit, override, hω, hb]

/-! ### Propagação unitária sintática (BCP) e RUP -/

/-- Derivação sintática de conflito por propagação unitária (BCP) a partir de `ψ` e das suposições `U`. -/
inductive BCPConflict (ψ : PRCNF) : List PRLit → Prop
  | contra {U : List PRLit} {l : PRLit}
      (h1 : l ∈ U) (h2 : l.neg ∈ U) :
      BCPConflict ψ U
  | falsified {U : List PRLit} {c : PRClause}
      (hc : c ∈ ψ) (hf : ∀ l ∈ c, l.neg ∈ U) :
      BCPConflict ψ U
  | unit {U : List PRLit} {c : PRClause} {u : PRLit}
      (hc : c ∈ ψ) (hu : u ∈ c)
      (hrest : ∀ l ∈ c, l = u ∨ l.neg ∈ U)
      (hnext : BCPConflict ψ (u :: U)) :
      BCPConflict ψ U

theorem bcpConflict_sound {ψ : PRCNF} {U : List PRLit} (h : BCPConflict ψ U) :
    ∀ τ : ℕ → Bool, evalPRCNF τ ψ = true → (∀ l ∈ U, evalPRLit τ l = true) → False := by
  induction h with
  | contra h1 h2 =>
    intro τ _ hU
    have e1 := hU _ h1
    have e2 := hU _ h2
    rw [evalPRLit_neg, e1] at e2
    cases e2
  | falsified hc hf =>
    intro τ hψ hU
    have hcSat : evalPRClause τ _ = true := (List.all_eq_true.mp hψ) _ hc
    rw [evalPRClause, List.any_eq_true] at hcSat
    rcases hcSat with ⟨l, hl, hev⟩
    have hneg := hU _ (hf l hl)
    rw [evalPRLit_neg, hev] at hneg
    cases hneg
  | @unit U c u hc _ hrest _ ih =>
    intro τ hψ hU
    have hcSat : evalPRClause τ c = true := (List.all_eq_true.mp hψ) c hc
    rw [evalPRClause, List.any_eq_true] at hcSat
    rcases hcSat with ⟨l, hl, hev⟩
    have hu : evalPRLit τ u = true := by
      rcases hrest l hl with rfl | hnegU
      · exact hev
      · have hneg := hU _ hnegU
        rw [evalPRLit_neg, hev] at hneg
        cases hneg
    refine ih τ hψ ?_
    intro l' hl'
    rcases List.mem_cons.mp hl' with rfl | hmem
    · exact hu
    · exact hU l' hmem

/-- `RUP ψ d`: assumir a negação de todos os literais de `d` gera conflito BCP em `ψ`. -/
def RUP (ψ : PRCNF) (d : PRClause) : Prop :=
  BCPConflict ψ (d.map PRLit.neg)

theorem rup_sound {ψ : PRCNF} {d : PRClause} (h : RUP ψ d) :
    ∀ τ : ℕ → Bool, evalPRCNF τ ψ = true → evalPRClause τ d = true := by
  intro τ hψ
  cases hd : evalPRClause τ d with
  | true => rfl
  | false =>
    exfalso
    refine bcpConflict_sound h τ hψ ?_
    intro l' hl'
    rcases List.mem_map.mp hl' with ⟨l, hl, rfl⟩
    have hlf : evalPRLit τ l = false := by
      cases he : evalPRLit τ l with
      | false => rfl
      | true =>
        have htrue : evalPRClause τ d = true := List.any_eq_true.mpr ⟨l, hl, he⟩
        rw [hd] at htrue
        cases htrue
    rw [evalPRLit_neg, hlf]
    rfl

/-! ### Definição canônica de Espelho Condicional (J-PR) e teoremas principais -/

/-- Condicionante `φ ∧ ¬C` na forma de CNF (nega cada literal de `C` como cláusula unitária). -/
def condBranch (φ : PRCNF) (C : PRClause) : PRCNF :=
  C.map (fun l => [l.neg]) ++ φ

/-- Contrato completo do Espelho Condicional `ω` para a cláusula de poda `C` em `φ`. -/
structure EspelhoCondicional (φ : PRCNF) (C : PRClause) (ω : PAssign) : Prop where
  /-- A imagem no espelho satisfaz `C`, garantindo inversão estrita de paridade frente a `¬C`. -/
  inverte_paridade : clauseSatBy ω C
  /-- Todo resíduo de fronteira não satisfeito por `ω` fecha por BCP sob `φ ∧ ¬C`. -/
  fecha_fronteira :
    ∀ c ∈ φ, clauseSatBy ω c ∨ RUP (condBranch φ C) (reduceClause ω c)

/-- Parábola do braço direito: sobre qualquer estado na face podada (`¬C`),
    o espelho `ω` inverte estritamente ao menos um bit de paridade — jamais é cópia. -/
theorem espelho_nao_e_copia {φ : PRCNF} {C : PRClause} {ω : PAssign}
    (hE : EspelhoCondicional φ C ω) {τ : ℕ → Bool} (hC : evalPRClause τ C = false) :
    override τ ω ≠ τ ∧ ∃ l ∈ C, τ l.1 ≠ override τ ω l.1 := by
  rcases hE.inverte_paridade with ⟨⟨v, p⟩, hmem, hω⟩
  have hfl : evalPRLit τ (v, p) = false := by
    cases he : evalPRLit τ (v, p) with
    | false => rfl
    | true =>
      have ht : evalPRClause τ C = true := List.any_eq_true.mpr ⟨(v, p), hmem, he⟩
      rw [hC] at ht
      cases ht
  have hneq : τ v ≠ override τ ω v := by
    simp only [override, hω, Option.getD_some]
    intro heq
    rw [evalPRLit, heq] at hfl
    simp at hfl
  refine ⟨?_, ⟨(v, p), hmem, hneq⟩⟩
  intro hfun
  exact hneq (congrFun hfun.symm v)

/-- Teorema central da poda por Espelho Condicional:
    acrescentar a cláusula de corte `C` preserva exatamente `PRSAT`. -/
theorem espelho_preserva_sat {φ : PRCNF} {C : PRClause} {ω : PAssign}
    (hE : EspelhoCondicional φ C ω) :
    PRSAT φ ↔ PRSAT (C :: φ) := by
  constructor
  · rintro ⟨τ, hφ⟩
    cases hC : evalPRClause τ C with
    | true =>
      refine ⟨τ, ?_⟩
      show (evalPRClause τ C && evalPRCNF τ φ) = true
      rw [hC, hφ] <;> rfl
    | false =>
      have hcond : evalPRCNF τ (condBranch φ C) = true := by
        rw [evalPRCNF, List.all_eq_true]
        intro c hc
        rcases List.mem_append.mp hc with hunit | horig
        · rcases List.mem_map.mp hunit with ⟨l, hl, rfl⟩
          have hlf : evalPRLit τ l = false := by
            cases he : evalPRLit τ l with
            | false => rfl
            | true =>
              have ht : evalPRClause τ C = true := List.any_eq_true.mpr ⟨l, hl, he⟩
              rw [hC] at ht
              cases ht
          simp [evalPRClause, evalPRLit_neg, hlf]
        · exact (List.all_eq_true.mp hφ) c horig
      refine ⟨override τ ω, ?_⟩
      rw [evalPRCNF, List.all_eq_true]
      intro c hc
      rcases List.mem_cons.mp hc with hcC | hmem
      · rw [hcC]
        exact evalPRClause_override_of_satBy τ ω C hE.inverte_paridade
      · rcases hE.fecha_fronteira c hmem with hsat | hrup
        · exact evalPRClause_override_of_satBy τ ω c hsat
        · exact evalPRClause_override_of_reduce τ ω c (rup_sound hrup τ hcond)
  · rintro ⟨τ, hCφ⟩
    refine ⟨τ, ?_⟩
    have hall := List.all_eq_true.mp hCφ
    rw [evalPRCNF, List.all_eq_true]
    intro c hc
    exact hall c (List.mem_cons_of_mem C hc)

/-- Cadeia certificadora combinando passos RUP (Camada 3) e Espelhos Condicionais (Pista A). -/
inductive CadeiaEspelhos : PRCNF → Prop
  | vazio {φ : PRCNF} (h : [] ∈ φ) : CadeiaEspelhos φ
  | passo_rup {φ : PRCNF} {C : PRClause}
      (hrup : RUP φ C) (hrest : CadeiaEspelhos (C :: φ)) :
      CadeiaEspelhos φ
  | passo_espelho {φ : PRCNF} {C : PRClause} {ω : PAssign}
      (hE : EspelhoCondicional φ C ω) (hrest : CadeiaEspelhos (C :: φ)) :
      CadeiaEspelhos φ

/-- Correção integral do certificado PR/RUP: qualquer cadeia fechada em `[]` prova `¬ PRSAT φ`. -/
theorem cadeia_espelhos_implica_unsat {φ : PRCNF} (h : CadeiaEspelhos φ) :
    ¬ PRSAT φ := by
  induction h with
  | vazio hmem =>
    rintro ⟨τ, hφ⟩
    have hnil : evalPRClause τ [] = true := (List.all_eq_true.mp hφ) [] hmem
    simp [evalPRClause] at hnil
  | passo_rup hrup _ ih =>
    rintro ⟨τ, hφ⟩
    apply ih
    refine ⟨τ, ?_⟩
    have hC := rup_sound hrup τ hφ
    show (evalPRClause τ _ && evalPRCNF τ _) = true
    rw [hC, hφ] <;> rfl
  | passo_espelho hE _ ih =>
    intro hsat
    exact ih ((espelho_preserva_sat hE).mp hsat)

/-- Testemunha explícita de que o Espelho abandona a contagem `#P` (`Z`)
    — podando soluções reais — mas preserva a existência do Um (`PRSAT`). -/
theorem espelho_corta_solucoes_preservando_o_um :
    let φ : PRCNF := []
    let C : PRClause := [(0, true)]
    let ω : PAssign := fun v => if v == 0 then some true else none
    EspelhoCondicional φ C ω ∧
    (∃ τ : ℕ → Bool, evalPRCNF τ φ = true ∧ evalPRCNF τ (C :: φ) = false) ∧
    (PRSAT φ ↔ PRSAT (C :: φ)) := by
  dsimp only
  have hE : EspelhoCondicional [] [(0, true)] (fun v => if v == 0 then some true else none) :=
    { inverte_paridade := ⟨(0, true), by simp, by simp⟩
      fecha_fronteira := by intro c hc; cases hc }
  refine ⟨hE, ?_, espelho_preserva_sat hE⟩
  refine ⟨fun _ => false, rfl, ?_⟩
  simp [evalPRCNF, evalPRClause, evalPRLit]

end TGLExt