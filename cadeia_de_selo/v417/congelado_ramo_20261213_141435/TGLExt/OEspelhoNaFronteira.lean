import TGLExt.OEspelhoCondicionalPR
import TGLExt.AFronteiraNaLinguaClassica

/-!
# O espelho na fronteira — o espelho sem resíduo é a testemunha (oficina, 10/12/2026)

`OEspelhoCondicionalPR` (operador) prova a correção do passo de espelho sobre uma
semântica própria (`PRSAT`, atribuição total). Este módulo, escrito pela oficina, faz
duas coisas, sem `sorry`:

**1. Leva o certificado às fórmulas da fronteira.** `PRSAT` e `satisfazivel` (a semântica
de `decideSAT`, lida da fita) são a mesma coisa (`PRSAT_sse_satisfazivel`). Logo uma
cadeia de espelhos fechada força a resposta da fronteira:
`cadeia_de_espelhos_decide_falso : CadeiaEspelhos φ → decideSAT φ = false`.

**2. Diz o que é o espelho largo.** O espelho que satisfaz todas as cláusulas (sem resíduo
de fronteira) existe se e só se a fórmula é verdadeira: `o_espelho_sem_residuo_e_a_testemunha`.
Toda testemunha que satisfaz `C` é espelho de `C` (`a_testemunha_e_espelho`). É a sonda de
largura do operador em forma de teorema: na face verdadeira, achar o espelho largo é achar a
testemunha; na face falsa, espelho sem resíduo não existe, e o espelho só pode viver do
resíduo que a propagação absorve.

Nada aqui habita `AFronteira` nem dá método polinomial para achar a cadeia.
-/

set_option autoImplicit false

namespace TGLExt.OEspelhoNaFronteira

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- O espelho total lido de uma atribuição. -/
def espelhoDe (τ : ℕ → Bool) : PAssign := fun v => some (τ v)

theorem satBy_espelhoDe {τ : ℕ → Bool} {c : PRClause} (h : evalPRClause τ c = true) :
    clauseSatBy (espelhoDe τ) c := by
  rw [evalPRClause, List.any_eq_true] at h
  rcases h with ⟨l, hl, hev⟩
  refine ⟨l, hl, ?_⟩
  have e : τ l.1 = l.2 := by simpa [evalPRLit] using hev
  show some (τ l.1) = some l.2
  rw [e]

/-- Toda testemunha que satisfaz `C` é espelho condicional de `C`. -/
theorem a_testemunha_e_espelho {φ : PRCNF} {C : PRClause} {τ : ℕ → Bool}
    (hφ : evalPRCNF τ φ = true) (hC : evalPRClause τ C = true) :
    EspelhoCondicional φ C (espelhoDe τ) :=
  { inverte_paridade := satBy_espelhoDe hC
    fecha_fronteira := fun c hc => Or.inl (satBy_espelhoDe ((List.all_eq_true.mp hφ) c hc)) }

/-- Um espelho que satisfaz todas as cláusulas entrega uma testemunha. -/
theorem espelho_sem_residuo_da_testemunha {φ : PRCNF} {ω : PAssign}
    (h : ∀ c ∈ φ, clauseSatBy ω c) : PRSAT φ := by
  refine ⟨override (fun _ => false) ω, ?_⟩
  rw [evalPRCNF, List.all_eq_true]
  intro c hc
  exact evalPRClause_override_of_satBy _ ω c (h c hc)

/-- Da fita à atribuição total. -/
theorem satisfazivel_implica_PRSAT (φ : List (List (ℕ × Bool))) (h : satisfazivel φ) :
    PRSAT φ := by
  rcases h with ⟨bs, hb⟩
  refine ⟨fun v => (bs[v]?).getD false, ?_⟩
  unfold verificaNaFita at hb
  rw [evalPRCNF, List.all_eq_true]
  intro C hC
  have hC' : (C.any fun p => (bs[p.1]? == some p.2)) = true := (List.all_eq_true.mp hb) C hC
  rw [List.any_eq_true] at hC'
  rcases hC' with ⟨p, hp, hpe⟩
  rw [evalPRClause, List.any_eq_true]
  refine ⟨p, hp, ?_⟩
  have e : bs[p.1]? = some p.2 := by simpa using hpe
  simp [evalPRLit, e]

private theorem le_foldr_max (l : List ℕ) : ∀ x ∈ l, x ≤ l.foldr max 0 := by
  induction l with
  | nil => intro x hx; cases hx
  | cons a t ih =>
    intro x hx
    rcases List.mem_cons.mp hx with h | h
    · rw [h]; exact le_max_left a (t.foldr max 0)
    · exact le_trans (ih x h) (le_max_right a (t.foldr max 0))

/-- Da atribuição total à fita: basta escrever os bits até a maior variável. -/
theorem PRSAT_implica_satisfazivel (φ : List (List (ℕ × Bool))) (h : PRSAT φ) :
    satisfazivel φ := by
  rcases h with ⟨τ, hτ⟩
  obtain ⟨N, hN⟩ : ∃ N : ℕ, N = (φ.flatten.map Prod.fst).foldr max 0 + 1 := ⟨_, rfl⟩
  refine ⟨(List.range N).map τ, ?_⟩
  unfold verificaNaFita
  rw [List.all_eq_true]
  intro C hC
  have hCs : evalPRClause τ C = true := (List.all_eq_true.mp hτ) C hC
  rw [evalPRClause, List.any_eq_true] at hCs
  rcases hCs with ⟨p, hp, hpe⟩
  show (C.any fun p => (((List.range N).map τ)[p.1]? == some p.2)) = true
  rw [List.any_eq_true]
  refine ⟨p, hp, ?_⟩
  have hlt : p.1 < N := by
    have hm : p.1 ∈ φ.flatten.map Prod.fst :=
      List.mem_map.mpr ⟨p, List.mem_flatten.mpr ⟨C, hC, hp⟩, rfl⟩
    rw [hN]
    exact Nat.lt_succ_of_le (le_foldr_max _ _ hm)
  have hv : τ p.1 = p.2 := by simpa [evalPRLit] using hpe
  have e : ((List.range N).map τ)[p.1]? = some (τ p.1) := by
    simp [hlt]
  rw [e, hv]
  simp

/-- As duas semânticas são a mesma. -/
theorem PRSAT_sse_satisfazivel (φ : List (List (ℕ × Bool))) : PRSAT φ ↔ satisfazivel φ :=
  ⟨PRSAT_implica_satisfazivel φ, satisfazivel_implica_PRSAT φ⟩

/-- ★ O certificado de espelhos força a resposta da fronteira. -/
theorem cadeia_de_espelhos_decide_falso {φ : List (List (ℕ × Bool))}
    (h : CadeiaEspelhos φ) : decideSAT φ = false := by
  classical
  unfold decideSAT
  simp only [decide_eq_false_iff_not]
  exact fun hs => cadeia_espelhos_implica_unsat h (satisfazivel_implica_PRSAT φ hs)

/-- ★ A fórmula é verdadeira se e só se existe espelho sem resíduo: o espelho largo é a testemunha. -/
theorem o_espelho_sem_residuo_e_a_testemunha (φ : List (List (ℕ × Bool))) :
    decideSAT φ = true ↔ ∃ ω : PAssign, ∀ c ∈ φ, clauseSatBy ω c := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  constructor
  · intro hs
    rcases satisfazivel_implica_PRSAT φ hs with ⟨τ, hτ⟩
    exact ⟨espelhoDe τ, fun c hc => satBy_espelhoDe ((List.all_eq_true.mp hτ) c hc)⟩
  · rintro ⟨ω, h⟩
    exact PRSAT_implica_satisfazivel φ (espelho_sem_residuo_da_testemunha h)

/-- Na face falsa não há espelho sem resíduo. -/
theorem na_face_falsa_nao_ha_espelho_sem_residuo {φ : List (List (ℕ × Bool))}
    (h : decideSAT φ = false) : ¬ ∃ ω : PAssign, ∀ c ∈ φ, clauseSatBy ω c := by
  intro hω
  have ht := (o_espelho_sem_residuo_e_a_testemunha φ).mpr hω
  rw [h] at ht
  cases ht

end TGLExt.OEspelhoNaFronteira
