import TGLExt.Psibit

/-!
# XOR lido pelo psibit — prova local da v417

Codificação: `0 ↦ +π/4`, `1 ↦ −π/4`; o bit de controle `b` age por
`θ ↦ −θ` quando `b = 1`. A leitura acontece no código separante, antes do
colapso. Nenhum enunciado deste módulo afirma uma cota polinomial para SAT.
-/

set_option autoImplicit false

namespace TGLExt.XorPsibit

open TGLExt.Psibit

/-- O representante angular de um bit. -/
noncomputable def bitAngle (a : Bool) : ℝ :=
  if a then -(Real.pi / 4) else Real.pi / 4

/-- A reflexão controlada: `b = 1` inverte o ângulo. -/
noncomputable def reflect (b : Bool) (θ : ℝ) : ℝ :=
  if b then -θ else θ

/-- Transporte de `a`, condicionado por `b`. -/
noncomputable def transportedAngle (a b : Bool) : ℝ :=
  reflect b (bitAngle a)

/-- O psibit lê o bit pelo Verbo: nos dois representantes, `0 ↦ −1` e `1 ↦ +1`. -/
def readVerb (c : Code) : Bool := c.verb == 1

/-- A reflexão controlada realiza exatamente XOR nos representantes. -/
theorem transportedAngle_eq (a b : Bool) :
    transportedAngle a b = bitAngle (Bool.xor a b) := by
  cases a <;> cases b <;> simp [transportedAngle, reflect, bitAngle]

/-- A reflexão conserva o peso do código. -/
theorem weight_reflect (b : Bool) (θ : ℝ) :
    (codeAmp (reflect b θ)).weight = (codeAmp θ).weight := by
  cases b <;> simp [reflect, codeAmp_weight, Real.cos_neg]

/-- A identidade aritmética usada pelos dois representantes. -/
theorem sqrt_two_div_two_sq : (Real.sqrt 2 / 2) ^ 2 = (1 / 2 : ℝ) := by
  rw [div_pow, Real.sq_sqrt (by norm_num)]
  norm_num

/-- Os dois bits têm o mesmo peso: meio. -/
theorem weight_bit (a : Bool) :
    (codeAmp (bitAngle a)).weight = 1 / 2 := by
  cases a <;>
    simpa [bitAngle, codeAmp_weight, Real.cos_neg, Real.cos_pi_div_four]
      using sqrt_two_div_two_sq

/-- A norma é conservada: o transporte permanece na órbita unitária. -/
theorem transported_is_unit (a b : Bool) :
    (v (transportedAngle a b)).1 ^ 2 + (v (transportedAngle a b)).2 ^ 2 = 1 :=
  v_is_unit _

/-- O Verbo lê corretamente o representante de cada bit. -/
theorem readVerb_bitAngle (a : Bool) :
    readVerb (codeAmp (bitAngle a)) = a := by
  cases a <;>
    norm_num [readVerb, bitAngle, codeAmp_verb, Real.sin_neg,
      Real.sin_pi_div_four, SignType.sign] <;> positivity

/-- ★ XOR LIDO PELO PSIBIT: preparar, refletir e ler devolve `a XOR b`. -/
theorem xor_read_by_psibit (a b : Bool) :
    readVerb (codeAmp (transportedAngle a b)) = Bool.xor a b := by
  rw [transportedAngle_eq, readVerb_bitAngle]

/-- A decodificação da amplitude é exata depois do transporte. -/
theorem decodeAmp_transported (a b : Bool) :
    decodeAmp (codeAmp (transportedAngle a b)) = v (bitAngle (Bool.xor a b)) := by
  rw [transportedAngle_eq, decodeAmp_codeAmp]

/-- O código separa os dois bits: amplitudes diferentes não têm o mesmo código. -/
theorem codeAmp_bits_distinct :
    codeAmp (bitAngle false) ≠ codeAmp (bitAngle true) := by
  intro h
  have hr := congrArg (fun c => readVerb c) h
  rw [readVerb_bitAngle, readVerb_bitAngle] at hr
  contradiction

/-- Controle de fronteira: depois do colapso, os dois bits ficam indistinguíveis. -/
theorem collapse_bits_collapse_together :
    diagExpect (rhoOut (bitAngle false)) = diagExpect (rhoOut (bitAngle true)) := by
  simpa [bitAngle] using collapse_forgets_the_parity (Real.pi / 4)

#print axioms transportedAngle_eq
#print axioms weight_reflect
#print axioms weight_bit
#print axioms readVerb_bitAngle
#print axioms xor_read_by_psibit
#print axioms decodeAmp_transported
#print axioms codeAmp_bits_distinct
#print axioms collapse_bits_collapse_together

end TGLExt.XorPsibit
