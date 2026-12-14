import TGLExt.XorPsibit

/-!
# AND e Toffoli lidos pelo psibit — porta não-linear com leitor de fronteira

A composição angular `andAngle a b = (bitAngle a + bitAngle b) / 2 + π / 8`
realiza `Bool.and` sob o mesmo leitor `readVerb`, mas quebra a simetria de peso
`1/2` e reduz a margem angular de `π/4` para `π/8`. A porta universal `Toffoli`
restaura o peso `1/2` no alvo usando o leitor de fronteira como controle.
Nenhum enunciado deste módulo afirma cota polinomial para SAT.
-/

set_option autoImplicit false

namespace TGLExt.AndToffoliPsibit

open TGLExt.Psibit
open TGLExt.XorPsibit

/-- Composição angular de dois psibits com deslocamento de fronteira `+π/8`. -/
noncomputable def andAngle (a b : Bool) : ℝ :=
  (bitAngle a + bitAngle b) / 2 + Real.pi / 8

lemma andAngle_ff : andAngle false false = 3 * Real.pi / 8 := by
  simp [andAngle, bitAngle]; ring

lemma andAngle_ft : andAngle false true = Real.pi / 8 := by
  simp [andAngle, bitAngle]

lemma andAngle_tf : andAngle true false = Real.pi / 8 := by
  simp [andAngle, bitAngle]

lemma andAngle_tt : andAngle true true = -(Real.pi / 8) := by
  simp [andAngle, bitAngle]; ring

lemma sin_pi_div_eight_pos : 0 < Real.sin (Real.pi / 8) :=
  Real.sin_pos_of_pos_of_lt_pi (by positivity) (by linarith [Real.pi_pos])

lemma sin_three_pi_div_eight_pos : 0 < Real.sin (3 * Real.pi / 8) :=
  Real.sin_pos_of_pos_of_lt_pi (by positivity) (by linarith [Real.pi_pos])

/-- Se o seno é positivo, o Verbo é `-1` e a leitura é `false`. -/
theorem readVerb_of_sin_pos {θ : ℝ} (hs : 0 < Real.sin θ) :
    readVerb (codeAmp θ) = false := by
  have h : SignType.sign (-Real.sin θ) = -1 := _root_.sign_neg (by linarith)
  simp [readVerb, codeAmp_verb, h]

/-- Se o seno é negativo, o Verbo é `+1` e a leitura é `true`. -/
theorem readVerb_of_sin_neg {θ : ℝ} (hs : Real.sin θ < 0) :
    readVerb (codeAmp θ) = true := by
  have h : SignType.sign (-Real.sin θ) = 1 := _root_.sign_pos (by linarith)
  simp [readVerb, codeAmp_verb, h]

/-- ★ AND LIDO PELO PSIBIT: o mesmo leitor `readVerb` separa `a && b` antes do colapso. -/
theorem and_read_by_psibit (a b : Bool) :
    readVerb (codeAmp (andAngle a b)) = Bool.and a b := by
  cases a <;> cases b
  · rw [andAngle_ff]
    exact readVerb_of_sin_pos sin_three_pi_div_eight_pos
  · rw [andAngle_ft]
    exact readVerb_of_sin_pos sin_pi_div_eight_pos
  · rw [andAngle_tf]
    exact readVerb_of_sin_pos sin_pi_div_eight_pos
  · rw [andAngle_tt]
    apply readVerb_of_sin_neg
    rw [Real.sin_neg]
    linarith [sin_pi_div_eight_pos]

/-- Controle negativo: após o colapso, `(0, 1)` e `(1, 1)` ficam indistinguíveis. -/
theorem collapse_and_forgets_distinction :
    diagExpect (rhoOut (andAngle false true)) =
      diagExpect (rhoOut (andAngle true true)) := by
  rw [andAngle_ft, andAngle_tt]
  exact collapse_forgets_the_parity (Real.pi / 8)

/-- ★ NÃO EXISTE MÁQUINA PÓS-COLAPSO PARA AND. -/
theorem no_post_collapse_and_machine :
    ¬ ∃ M : Matrix (Fin 2) (Fin 2) ℂ → Bool, ∀ a b : Bool,
      M (diagExpect (rhoOut (andAngle a b))) = Bool.and a b := by
  rintro ⟨M, hM⟩
  have h0 := hM false true
  have h1 := hM true true
  have heq := congrArg M collapse_and_forgets_distinction
  rw [h0, h1] at heq
  cases heq

/-- ★ TOFFOLI (CCNOT) COM LEITOR DE FRONTEIRA:
    o leitor lê o acoplamento `andAngle a b` e controla a reflexão do alvo `c`. -/
noncomputable def toffoliAngle (a b c : Bool) : ℝ :=
  reflect (readVerb (codeAmp (andAngle a b))) (bitAngle c)

/-- A Toffoli com leitor de fronteira computa exatamente `c XOR (a AND b)`. -/
theorem toffoli_read_by_psibit (a b c : Bool) :
    readVerb (codeAmp (toffoliAngle a b c)) = Bool.xor c (Bool.and a b) := by
  unfold toffoliAngle
  rw [and_read_by_psibit]
  exact xor_read_by_psibit c (Bool.and a b)

/-- A reinscrição pelo leitor restaura o peso `1/2` no psibit alvo. -/
theorem weight_toffoli (a b c : Bool) :
    (codeAmp (toffoliAngle a b c)).weight = 1 / 2 := by
  rw [toffoliAngle, weight_reflect, weight_bit]

/-- A norma unitária é preservada no alvo da Toffoli. -/
theorem toffoli_is_unit (a b c : Bool) :
    (v (toffoliAngle a b c)).1 ^ 2 + (v (toffoliAngle a b c)).2 ^ 2 = 1 :=
  v_is_unit _

#print axioms and_read_by_psibit
#print axioms collapse_and_forgets_distinction
#print axioms no_post_collapse_and_machine
#print axioms toffoli_read_by_psibit
#print axioms weight_toffoli

end TGLExt.AndToffoliPsibit
