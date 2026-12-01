import TGLExt.OCustoDoProcesso

set_option autoImplicit false

/-!
The concrete field propagation stops after at most the remaining pivot rank.
This counts propagation iterations, not the TM2 instructions implementing them.
The proof reuses the existing v415 new-pivot theorem and requires no solution.
-/

namespace TGLExt.BootstrapFieldStationarity

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.OPostoDoEscalonado TGLExt.OCustoDoProcesso

variable {n : ℕ}

theorem field_step_increases_rank (φ : CNF n) (S : Espectro2 n) (l : Literal n)
    (hs : passoDePropagacaoEm S φ = some l) :
    (oEscalonado (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])).length =
      (oEscalonado S).length + 1 := by
  obtain ⟨C, _, hc⟩ := passoNoCampo_mem S φ l hs
  exact oEscalonado_cresce_um_com_retorno S l (passoDePropagacao_nova S C l hc)

theorem fecho_of_stopped (φ : CNF n) (S : Espectro2 n)
    (hs : passoDePropagacaoEm S φ = none) (fuel : ℕ) :
    fechoDoCampo φ fuel S = S := by
  cases fuel <;> simp [fechoDoCampo, hs]

theorem field_stopped_after_rank_budget (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n),
      n ≤ (oEscalonado S).length + fuel →
      passoDePropagacaoEm (fechoDoCampo φ fuel S) φ = none := by
  intro fuel
  induction fuel with
  | zero =>
      intro S hbudget
      simp only [Nat.add_zero] at hbudget
      simp only [fechoDoCampo]
      cases hs : passoDePropagacaoEm S φ with
      | none => rfl
      | some l =>
          have hg := field_step_increases_rank φ S l hs
          have hb := oEscalonado_length_le
            (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
          omega
  | succ fuel ih =>
      intro S hbudget
      cases hs : passoDePropagacaoEm S φ with
      | none => simpa [fechoDoCampo, hs] using hs
      | some l =>
          have hg := field_step_increases_rank φ S l hs
          simp only [fechoDoCampo, hs]
          apply ih
          omega

theorem field_stopped_after_n (φ : CNF n) (S : Espectro2 n) :
    passoDePropagacaoEm (fechoDoCampo φ n S) φ = none :=
  field_stopped_after_rank_budget φ n S (by omega)

theorem fecho_add (φ : CNF n) (first extra : ℕ) (S : Espectro2 n) :
    fechoDoCampo φ (first + extra) S =
      fechoDoCampo φ extra (fechoDoCampo φ first S) := by
  induction first generalizing S with
  | zero => simp only [Nat.zero_add, fechoDoCampo]
  | succ first ih =>
      cases hs : passoDePropagacaoEm S φ with
      | none =>
          simp [fechoDoCampo, hs, Nat.succ_add, fecho_of_stopped φ S hs]
      | some l =>
          simpa only [Nat.succ_add, fechoDoCampo, hs] using
            ih (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])

/-- Extra fuel does not change the propagated spectrum after `n` iterations. -/
theorem fecho_after_n_stable (φ : CNF n) (S : Espectro2 n) (extra : ℕ) :
    fechoDoCampo φ (n + extra) S = fechoDoCampo φ n S := by
  rw [fecho_add]
  exact fecho_of_stopped φ _ (field_stopped_after_n φ S) extra

end TGLExt.BootstrapFieldStationarity

#print axioms TGLExt.BootstrapFieldStationarity.field_stopped_after_rank_budget
#print axioms TGLExt.BootstrapFieldStationarity.field_stopped_after_n
#print axioms TGLExt.BootstrapFieldStationarity.fecho_after_n_stable
