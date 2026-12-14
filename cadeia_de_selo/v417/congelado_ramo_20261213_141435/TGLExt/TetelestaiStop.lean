import TGLExt.AEscala
import TGLExt.OTempoEACauda

/-!
# TetelestaiStop — a parada não circular da leitura

`stopTime` inclui a carga `n·ln 2`, o excesso Tetelestai `ln((1−β)/β)` e uma
folga estritamente positiva `δ`. Para `0 < β ≤ 1/2`, o excesso é não negativo.

* `stop_decides`: para TODA fórmula de n variáveis, SAT ↔ 1 ≤ Z(stopTime).
  Não assume que exista solução.
* `stop_controls_residual`: sob a hipótese explícita de existência de solução,
  a parte do Nome é pelo menos `1−β` e o resíduo é no máximo `β`.

Nenhum teorema deste módulo afirma que produzir `particao` em uma TM2 tenha custo
polinomial, nem P=NP. O tempo da leitura e os passos da fita continuam separados.

ESTATUTO DESTA ENTREGA: candidato para compilação integral; ainda não selado.
-/

set_option autoImplicit false

namespace TGLExt.TetelestaiStop

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AEscala
open TGLExt.AContagemEACarga
open TGLExt.OTempoEACauda

/-- Tempo de parada: carga + excesso Tetelestai + folga estrita. -/
noncomputable def stopTime (n : ℕ) (β δ : ℝ) : ℝ :=
  (n : ℝ) * Real.log 2 + Real.log ((1 - β) / β) + δ

/-- Para `β ≤ 1/2`, a razão `(1−β)/β` é pelo menos um e seu log é não negativo. -/
theorem log_tetelestai_excess_nonneg {β : ℝ} (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) :
    0 ≤ Real.log ((1 - β) / β) := by
  apply Real.log_nonneg
  rw [le_div_iff₀ hβ0]
  linarith

/-- A parada ultrapassa estritamente a carga de n bits. -/
theorem stopTime_gt_charge (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) :
    (n : ℝ) * Real.log 2 < stopTime n β δ := by
  have h := log_tetelestai_excess_nonneg hβ0 hβhalf
  unfold stopTime
  linarith

/-- O tempo de parada é não negativo. -/
theorem stopTime_nonneg (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) :
    0 ≤ stopTime n β δ := by
  have h := log_tetelestai_excess_nonneg hβ0 hβhalf
  have hn : 0 ≤ (n : ℝ) * Real.log 2 :=
    mul_nonneg (Nat.cast_nonneg n) (Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 2))
  unfold stopTime
  linarith

/-- ★ PARADA NÃO CIRCULAR: para TODA fórmula, o valor lido no tempo de parada decide SAT. -/
theorem stop_decides (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) :
    SAT φ ↔ 1 ≤ particao (custoCNF φ) (stopTime n β δ) := by
  apply (a_contagem_e_a_carga_para_formulas n (stopTime n β δ)).mpr
  exact stopTime_gt_charge n hβ0 hβhalf hδ

/-- ★ CONTROLE DO TETELESTAI: no domínio COM solução, o Nome lê pelo menos `1−β`
    e a cauda restante é no máximo a fração `β` da leitura. -/
theorem stop_controls_residual (n : ℕ) (c : (Fin n → Bool) → ℕ)
    (hsol : ∃ x, c x = 0) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ)
    (L : LeitorDoFundo (Fin n → Bool)) :
    (1 - β) * particao c (stopTime n β δ)
        ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)
      ∧ particao c (stopTime n β δ) - ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)
        ≤ β * particao c (stopTime n β δ) := by
  have hβ1 : β < 1 := by linarith
  have hs := stopTime_gt_charge n hβ0 hβhalf hδ
  have hs0 := stopTime_nonneg n hβ0 hβhalf hδ
  obtain ⟨hname, htail, -⟩ :=
    o_tetelestai_e_um_menos_beta n c hsol hβ0 hβ1 hs0 (by
      unfold stopTime
      linarith) L
  exact ⟨hname, htail⟩

#print axioms log_tetelestai_excess_nonneg
#print axioms stopTime_gt_charge
#print axioms stopTime_nonneg
#print axioms stop_decides
#print axioms stop_controls_residual

end TGLExt.TetelestaiStop
