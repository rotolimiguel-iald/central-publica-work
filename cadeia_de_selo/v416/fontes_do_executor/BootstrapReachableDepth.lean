import BootstrapCostIsolation

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Reachable-depth invariant for ORDEM-011 r2.

The stack is a single live DFS path. Its depth is bounded by the rank of the
current literal spectrum, hence by the number of variables. This does not
bound the accumulated consulted book: completed sibling subtrees remain there.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.OSinalDeRetorno
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.OAlgoritmoPenP TGLExt.ODentroOuMorto TGLExt.OPostoDoEscalonado

/-- The stack contains the previous ranks, newest first. -/
def rankedStack {n : ℕ} (baseRank : ℕ) : List (Espectro2 n) → Prop
  | [] => True
  | S :: rest => (oEscalonado S).length = baseRank + rest.length ∧
      rankedStack baseRank rest

/-- Rank of the current branch equals base rank plus live DFS depth. -/
def depthShape {n : ℕ} (baseRank : ℕ) (c : Config n) : Prop :=
  (oEscalonado c.esp).length = baseRank + c.pilha.length ∧
    rankedStack baseRank c.pilha

theorem readStep_preserves_depthShape {n : ℕ} (φ : CNF n) (baseRank : ℕ)
    (c next : Config n) (hs : depthShape baseRank c)
    (h : readStep φ c = .inl next) : depthShape baseRank next := by
  rcases c with ⟨S, x, stack, book⟩
  change (oEscalonado S).length = baseRank + stack.length ∧
    rankedStack baseRank stack at hs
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
          have hlmem : l ∈ limpasNoveisDe φ book S C :=
            o_melhor_de_mem φ S _ l hl
          have hret : retornoUtil S l = true := by
            unfold limpasNoveisDe at hlmem
            exact retornoUtil_das_limpas φ S C l (List.mem_filter.mp hlmem).1
          have hgrow := oEscalonado_cresce_um_com_retorno S l hret
          cases h
          constructor
          · simp only [List.length_cons]
            omega
          · exact ⟨hs.1, hs.2⟩
        · cases h

theorem readRun_preserves_depthShape {n : ℕ} (φ : CNF n) (baseRank : ℕ)
    (c next : Config n) (k : ℕ) (hs : depthShape baseRank c)
    (h : readRun φ c k = .inl next) : depthShape baseRank next := by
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
          have hm : depthShape baseRank middle := ih middle hr
          have hstep : readStep φ middle = .inl next := by
            simpa [hr, advanceRead] using h
          exact readStep_preserves_depthShape φ baseRank middle next hm hstep

/-- Every reachable live stack has at most `n` frames. -/
theorem reachable_stack_depth_le_n {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next) : next.pilha.length ≤ n := by
  let baseRank := (oEscalonado (initialConfig φ).esp).length
  have hinit : depthShape baseRank (initialConfig φ) := by
    simp [depthShape, rankedStack, baseRank, initialConfig]
  have hs := readRun_preserves_depthShape φ baseRank (initialConfig φ) next k hinit h
  have hrank := oEscalonado_length_le next.esp
  unfold depthShape at hs
  omega

#print axioms readStep_preserves_depthShape
#print axioms readRun_preserves_depthShape
#print axioms reachable_stack_depth_le_n

end TGLExt.BootstrapReadStep
