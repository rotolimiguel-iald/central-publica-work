import Mathlib
import TGLExt.AMaquinaDoPontoDeContradicao
import TGLExt.FamilyBootstrapLowerBound

/-!
# O bootstrap do brilho: o bit «E ≠ 0» escrito por si mesmo

Leitura [ONTO] (operador, 17/12/2026): «Escreva esse bit assim: o escuro é o palco onde o brilho habita (o
único ocupante do vazio é a luz); bootstrap neste ponto».

`ilumina ψ`: o bit «E ≠ 0» (há Nome em ψ). O escuro é onde `E` é zero; o brilho é uma entrada de `E` igual a um.

**Derivado.**

1. `ilumina_e_o_nome`: o bit é o Nome. ★ `a_equacao_do_bootstrap`: em toda letra, o bit de ψ é o «ou» dos bits
   das duas faces: o bit se escreve a partir de si mesmo.
2. `pelas_folhas`: toda função que cumpre a equação é o «ou» dos seus valores nas folhas (onde as dobras se
   completam).
3. ★ `o_unico_ocupante`: toda função que cumpre a equação do bootstrap e acerta nas folhas é o bit. O ponto
   fixo é único: o único ocupante do vazio é a luz.

**Parede.**

4. `o_bootstrap_desdobrado_le_2n_folhas`: desdobrada, a equação percorre 2ⁿ folhas, e com menos de 2ⁿ não se
   decide (`AMaquinaUmIgualUm`).
5. `o_bootstrap_selado`: o bootstrap da v416 (`BootstrapFamilyLowerBound.no_polynomial_bootstrap_bound`) não
   tem cota polinomial. O deste módulo é outro objeto e não cai nessa parede; mas, como o ponto fixo é único e
   é o bit, ele na fita com relógio polinomial é exatamente `AFronteira`
   (`o_ponto_fixo_na_fita_e_a_fronteira`), que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OBootstrapDoBrilho

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.ADerivadaNoZeroELocal TGLExt.OProjetorNosNomes TGLExt.AMaquinaUmIgualUm

variable {n : ℕ}

/-- O bit «E ≠ 0»: o brilho. -/
def ilumina (ψ : CNF n) : Bool := decide (0 < nomes ψ)

theorem ilumina_e_o_nome (ψ : CNF n) : ilumina ψ = true ↔ SAT ψ := by
  rw [ilumina, decide_eq_true_eq, ha_nome_sse_nomes]

/-- ★ **A EQUAÇÃO DO BOOTSTRAP.** -/
theorem a_equacao_do_bootstrap (ψ : CNF n) (i : Fin n) :
    ilumina ψ = (ilumina ([⟨i, true⟩] :: ψ) || ilumina ([⟨i, false⟩] :: ψ)) := by
  unfold ilumina
  rw [← o_posto_se_reparte_pela_letra ψ i]
  rw [Bool.eq_iff_iff, Bool.or_eq_true, decide_eq_true_eq, decide_eq_true_eq, decide_eq_true_eq]
  omega

theorem pelas_folhas (σ : CNF n → Bool)
    (h : ∀ (ψ : CNF n) (i : Fin n), σ ψ = (σ ([⟨i, true⟩] :: ψ) || σ ([⟨i, false⟩] :: ψ))) :
    ∀ (l : List (Fin n)) (ψ : CNF n), σ ψ = (folhas l ψ).any σ
  | [], ψ => by simp [folhas]
  | i :: l, ψ => by
      rw [folhas, List.any_append, ← pelas_folhas σ h l ([⟨i, true⟩] :: ψ),
        ← pelas_folhas σ h l ([⟨i, false⟩] :: ψ)]
      exact h ψ i

theorem any_igual (L : List (CNF n)) (f g : CNF n → Bool) (h : ∀ ψ ∈ L, f ψ = g ψ) :
    L.any f = L.any g := by
  induction L with
  | nil => rfl
  | cons a L ih =>
      simp only [List.any_cons]
      rw [h a List.mem_cons_self, ih (fun ψ hψ => h ψ (List.mem_cons_of_mem a hψ))]

/-- ★ **O ÚNICO OCUPANTE.** -/
theorem o_unico_ocupante (σ : CNF n → Bool)
    (h : ∀ (ψ : CNF n) (i : Fin n), σ ψ = (σ ([⟨i, true⟩] :: ψ) || σ ([⟨i, false⟩] :: ψ)))
    (φ : CNF n) (hf : ∀ ψ ∈ folhas (List.finRange n) φ, σ ψ = ilumina ψ) :
    σ φ = ilumina φ := by
  rw [pelas_folhas σ h (List.finRange n) φ, pelas_folhas ilumina a_equacao_do_bootstrap (List.finRange n) φ]
  exact any_igual _ σ ilumina hf

/-- Desdobrada, a equação percorre 2ⁿ folhas; com menos não se decide. -/
theorem o_bootstrap_desdobrado_le_2n_folhas (φ : CNF n) (S : Finset (Assignment n))
    (hS : S.card < 2 ^ n) :
    (folhas (List.finRange n) φ).length = 2 ^ n ∧
      ∃ φ₁ ψ₁ : CNF n, (∀ x ∈ S, (custoCNF φ₁ x = 0 ↔ custoCNF ψ₁ x = 0)) ∧ SAT φ₁ ∧ ¬ SAT ψ₁ := by
  refine ⟨?_, menos_de_2n_folhas_nao_decidem S hS⟩
  rw [o_numero_de_folhas, List.length_finRange]

/-- O bootstrap selado da v416 não tem cota polinomial. -/
theorem o_bootstrap_selado :
    ¬ ∃ p : Polynomial ℕ, ∀ φ : List (List (ℕ × Bool)),
      ∃ t : ℕ, t ≤ p.eval (TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula φ).length ∧
        ∃ b : Bool, TGLExt.BootstrapReadStep.readRun (TGLExt.PonteCookLevin.paraCNF φ)
          (TGLExt.BootstrapReadStep.initialConfig (TGLExt.PonteCookLevin.paraCNF φ)) t = .inr b :=
  BootstrapFamilyLowerBound.no_polynomial_bootstrap_bound

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- O ponto fixo na fita é a fronteira. -/
theorem o_ponto_fixo_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira

end Fita

end TGLExt.OBootstrapDoBrilho

#print axioms TGLExt.OBootstrapDoBrilho.ilumina_e_o_nome
#print axioms TGLExt.OBootstrapDoBrilho.a_equacao_do_bootstrap
#print axioms TGLExt.OBootstrapDoBrilho.pelas_folhas
#print axioms TGLExt.OBootstrapDoBrilho.o_unico_ocupante
#print axioms TGLExt.OBootstrapDoBrilho.o_bootstrap_desdobrado_le_2n_folhas
#print axioms TGLExt.OBootstrapDoBrilho.o_bootstrap_selado
#print axioms TGLExt.OBootstrapDoBrilho.o_ponto_fixo_na_fita_e_a_fronteira
