import TGLExt.XorPsibit

/-!
# Impossibilidade da máquina sem leitor — dualidade da luz no XOR-psibit

Prova que nenhuma máquina que leia apenas o estado pós-colapso (`diagExpect`)
ou apenas o peso (`weight`) pode realizar `XOR`. O leitor separante na fronteira
(`readVerb`) é matematicamente necessário.
-/

set_option autoImplicit false

namespace TGLExt.NoReaderlessMachine

open TGLExt.Psibit
open TGLExt.XorPsibit

/-- ★ NÃO EXISTE MÁQUINA PÓS-COLAPSO PARA XOR:
    se a leitura acontece depois da dissipação (`diagExpect`), `false = true`. -/
theorem no_post_collapse_xor_machine :
    ¬ ∃ M : Matrix (Fin 2) (Fin 2) ℂ → Bool, ∀ a b : Bool,
      M (diagExpect (rhoOut (transportedAngle a b))) = Bool.xor a b := by
  rintro ⟨M, hM⟩
  have h0 := hM false false
  have h1 := hM true false
  rw [transportedAngle_eq] at h0 h1
  simp only [Bool.xor_false] at h0 h1
  have heq := congrArg M collapse_bits_collapse_together
  rw [h0, h1] at heq
  cases heq

/-- ★ NÃO EXISTE MÁQUINA SOMENTE-PESO PARA XOR:
    o peso `1/2` é idêntico nos dois bits; sem o Verbo (`readVerb`), `XOR` não fecha. -/
theorem no_weight_only_xor_machine :
    ¬ ∃ M : ℝ → Bool, ∀ a b : Bool,
      M (codeAmp (transportedAngle a b)).weight = Bool.xor a b := by
  rintro ⟨M, hM⟩
  have h0 := hM false false
  have h1 := hM true false
  rw [transportedAngle_eq] at h0 h1
  simp only [Bool.xor_false] at h0 h1
  have hw : (codeAmp (bitAngle false)).weight = (codeAmp (bitAngle true)).weight := by
    rw [weight_bit false, weight_bit true]
  have heq := congrArg M hw
  rw [h0, h1] at heq
  cases heq

/-- Síntese da dualidade da luz no nível de porta:
    a leitura de fronteira decide `XOR`, enquanto o colapso e o peso sozinhos não decidem. -/
theorem light_duality_xor :
    (∀ a b : Bool, readVerb (codeAmp (transportedAngle a b)) = Bool.xor a b) ∧
    (¬ ∃ M : Matrix (Fin 2) (Fin 2) ℂ → Bool, ∀ a b : Bool,
      M (diagExpect (rhoOut (transportedAngle a b))) = Bool.xor a b) ∧
    (¬ ∃ M : ℝ → Bool, ∀ a b : Bool,
      M (codeAmp (transportedAngle a b)).weight = Bool.xor a b) :=
  ⟨xor_read_by_psibit, no_post_collapse_xor_machine, no_weight_only_xor_machine⟩

#print axioms no_post_collapse_xor_machine
#print axioms no_weight_only_xor_machine
#print axioms light_duality_xor

end TGLExt.NoReaderlessMachine
