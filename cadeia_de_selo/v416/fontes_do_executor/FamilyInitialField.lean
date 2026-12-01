import BootstrapFieldStationarity
import FamilyCNFShift

set_option autoImplicit false

/-! Every clause in the examined family is binary. Its initial field closure
therefore records no equation. No transition recurrence or time bound follows
from this fact alone. -/

namespace TGLExt.BootstrapFamilyInitialField

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte4
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.BootstrapFieldStationarity TGLExt.PonteCookLevin
open TGLExt.BootstrapFamilyProbe TGLExt.BootstrapFamilyCNFShift

theorem bitPivo_literal {n : ℕ} (l : Literal n) :
    bitPivo (mascaraDeLiteral l) = some l.var := by
  apply (bitPivo_iff _ _).2
  constructor
  · simp [mascaraDeLiteral]
  · intro j hj
    have hjl : j = l.var := of_decide_eq_true hj
    simp [hjl]

theorem literalImplicada_nil {n : ℕ} (l : Literal n) :
    literalImplicada [] l = false := by
  simp [literalImplicada, reducaoLiteral, oEscalonado, reduzirNova, bitPivo_literal]

theorem literalProibida_nil {n : ℕ} (l : Literal n) :
    literalProibida [] l = false := by
  simp [literalProibida, reducaoLiteral, oEscalonado, reduzirNova, bitPivo_literal]

theorem propagation_nil_binary {n : ℕ} (l r : Literal n) :
    passoDePropagacao [] [l, r] = none := by
  simp [passoDePropagacao, literalImplicada_nil, literalProibida_nil]

theorem propagation_nil_of_clause_length_two {n : ℕ} (C : Clausula n)
    (h : C.length = 2) : passoDePropagacao [] C = none := by
  cases C with
  | nil => simp at h
  | cons l C =>
      cases C with
      | nil => simp at h
      | cons r C =>
          have hc : C = [] := by simpa using h
          subst C
          exact propagation_nil_binary l r

theorem propagationEm_nil_binary {n : ℕ} (φ : CNF n)
    (h : ∀ C ∈ φ, C.length = 2) : passoDePropagacaoEm [] φ = none := by
  induction φ with
  | nil => rfl
  | cons C Cs ih =>
      rw [passoDePropagacaoEm,
        propagation_nil_of_clause_length_two C (h C List.mem_cons_self)]
      exact ih (fun D hD => h D (List.mem_cons_of_mem C hD))

theorem familyRaw_binary (k : ℕ) :
    ∀ C ∈ familyRaw k, C.length = 2 := by
  intro C hC
  rcases List.mem_append.mp hC with hg | hc
  · obtain ⟨i, _, hi⟩ := List.mem_flatMap.mp hg
    simp only [gadget, List.mem_cons, List.not_mem_nil, or_false] at hi
    rcases hi with rfl | rfl | rfl <;> rfl
  · simp only [condemnedCore, List.mem_cons, List.not_mem_nil, or_false] at hc
    rcases hc with rfl | rfl | rfl | rfl <;> rfl

theorem familyCNF_binary (k : ℕ) :
    ∀ C ∈ paraCNF (familyRaw k), C.length = 2 := by
  intro C hC
  rw [paraCNF_eq_rawCNFAt] at hC
  obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
  simpa [rawClauseAt] using familyRaw_binary k D hD

theorem family_initial_field (k fuel : ℕ) :
    fechoDoCampo (paraCNF (familyRaw k)) fuel [] = [] :=
  fecho_of_stopped _ _ (propagationEm_nil_binary _ (familyCNF_binary k)) fuel

end TGLExt.BootstrapFamilyInitialField

#print axioms TGLExt.BootstrapFamilyInitialField.bitPivo_literal
#print axioms TGLExt.BootstrapFamilyInitialField.propagationEm_nil_binary
#print axioms TGLExt.BootstrapFamilyInitialField.familyCNF_binary
#print axioms TGLExt.BootstrapFamilyInitialField.family_initial_field
