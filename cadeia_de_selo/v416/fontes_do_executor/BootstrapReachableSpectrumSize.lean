import BootstrapReachableDepth

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Size of materialized spectra on reachable bootstrap states.  This is a space
bound on the current branch and every live frame; it does not bound the number
of historical entries accumulated in the consulted book.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno
open TGLExt.OFechoDoCampo TGLExt.OCustoDoProcesso TGLExt.OPostoDoEscalonado
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado TGLExt.OAlgoritmoPenP
open TGLExt.ODentroOuMorto

/-- Unit propagation from a reduced literal spectrum keeps list length equal
    to row-echelon rank. -/
theorem fecho_rank_eq_length {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n),
      (oEscalonado S).length = S.length →
      (oEscalonado (fechoDoCampo φ fuel S)).length = (fechoDoCampo φ fuel S).length := by
  intro fuel
  induction fuel with
  | zero =>
      intro S h
      simpa [fechoDoCampo] using h
  | succ fuel ih =>
      intro S h
      unfold fechoDoCampo
      split
      · exact h
      · rename_i l hpasso
        obtain ⟨C, _, hC⟩ := passoNoCampo_mem S φ l hpasso
        have hret := passoDePropagacao_nova S C l hC
        apply ih
        have hgrow := oEscalonado_cresce_um_com_retorno S l hret
        rw [hgrow, List.length_append, List.length_singleton, h]

def reducedStack {n : ℕ} : List (Espectro2 n) → Prop
  | [] => True
  | S :: rest => (oEscalonado S).length = S.length ∧ reducedStack rest

def reducedState {n : ℕ} (c : Config n) : Prop :=
  (oEscalonado c.esp).length = c.esp.length ∧ reducedStack c.pilha

theorem readStep_preserves_reducedState {n : ℕ} (φ : CNF n) (c next : Config n)
    (hs : reducedState c) (h : readStep φ c = .inl next) : reducedState next := by
  rcases c with ⟨S, x, stack, book⟩
  change (oEscalonado S).length = S.length ∧ reducedStack stack at hs
  unfold readStep at h
  dsimp only at h
  split at h
  · cases h
  · split at h
    · cases h
    · rename_i C hC
      split at h
      · cases stack with
        | nil => cases h
        | cons top rest =>
            cases h
            exact hs.2
      · split at h
        · rename_i l hl
          have hlmem : l ∈ limpasNoveisDe φ book S C := o_melhor_de_mem φ S _ l hl
          have hret : retornoUtil S l = true := by
            unfold limpasNoveisDe at hlmem
            exact retornoUtil_das_limpas φ S C l (List.mem_filter.mp hlmem).1
          have hgrow := oEscalonado_cresce_um_com_retorno S l hret
          cases h
          constructor
          · rw [hgrow, List.length_append, List.length_singleton, hs.1]
          · exact ⟨hs.1, hs.2⟩
        · cases h

theorem readRun_preserves_reducedState {n : ℕ} (φ : CNF n) (c next : Config n) (k : ℕ)
    (hs : reducedState c) (h : readRun φ c k = .inl next) : reducedState next := by
  induction k generalizing next with
  | zero =>
      simp only [readRun_zero, Sum.inl.injEq] at h
      subst next
      exact hs
  | succ k ih =>
      rw [readRun_succ] at h
      cases hr : readRun φ c k with
      | inr b => simp [hr, advanceRead] at h
      | inl middle =>
          have hm : reducedState middle := ih middle hr
          have hstep : readStep φ middle = .inl next := by
            simpa [hr, advanceRead] using h
          exact readStep_preserves_reducedState φ middle next hm hstep

theorem reducedStack_mem {n : ℕ} (stack : List (Espectro2 n)) (S : Espectro2 n)
    (hs : reducedStack stack) (hS : S ∈ stack) : (oEscalonado S).length = S.length := by
  induction stack with
  | nil => exact (List.not_mem_nil hS).elim
  | cons top rest ih =>
      rcases hs with ⟨htop, hrest⟩
      rcases List.mem_cons.mp hS with hEq | hTail
      · simpa [hEq] using htop
      · exact ih hrest hTail

theorem reachable_spectrum_length_le_n {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next) : next.esp.length ≤ n := by
  have hinit : reducedState (initialConfig φ) := by
    constructor
    · exact fecho_rank_eq_length φ (n + 2) [] rfl
    · trivial
  have hs := readRun_preserves_reducedState φ (initialConfig φ) next k hinit h
  have hrank := oEscalonado_length_le next.esp
  unfold reducedState at hs
  omega

theorem reachable_stack_frame_length_le_n {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next)
    (S : Espectro2 n) (hS : S ∈ next.pilha) : S.length ≤ n := by
  have hinit : reducedState (initialConfig φ) := by
    constructor
    · exact fecho_rank_eq_length φ (n + 2) [] rfl
    · trivial
  have hs := readRun_preserves_reducedState φ (initialConfig φ) next k hinit h
  have heq := reducedStack_mem next.pilha S hs.2 hS
  have hrank := oEscalonado_length_le S
  omega

#print axioms fecho_rank_eq_length
#print axioms readStep_preserves_reducedState
#print axioms readRun_preserves_reducedState
#print axioms reachable_spectrum_length_le_n
#print axioms reachable_stack_frame_length_le_n

end TGLExt.BootstrapReadStep
