import BootstrapUpFrames
import BootstrapReadableState
import BootstrapReachableSpectrumSize
import BootstrapReachableDepth

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Semantic bridge from reachable bootstrap states to the concrete upward TM2
block.  Both framed stacks remain explicit preconditions: this file verifies
their payloads and the return transition, but does not construct the frames or
detect the upward branch.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open TGLExt.AMorteEARessurreicao
open TGLExt.ODentroOuMorto
open TGLExt.BootstrapReadStep
open TGLExt.TraducaoTuring TGLExt.OSolverGF2
open TGLExt.AVerificadoraTM2

/-- Point encoding uses the alphabet already fixed by the SAT verifier. -/
def encodePoint {n : ℕ} (x : Fin n → Bool) : List Simbolo :=
  codificaBits (List.ofFn x)

/-- One GF(2) equation: its `n` coefficients, its right-hand bit, and a row
    delimiter. -/
def encodeEquation {n : ℕ} (e : (Fin n → Bool) × ZMod 2) : List Simbolo :=
  codificaBits (List.ofFn e.1) ++
    [if decide (e.2 = 1) then Simbolo.um else Simbolo.zero, Simbolo.fimC]

/-- Materialized spectrum encoding, row by row. -/
def encodeSpectrum {n : ℕ} (S : Espectro2 n) : List Simbolo :=
  S.flatMap encodeEquation

theorem encodePoint_length {n : ℕ} (x : Fin n → Bool) :
    (encodePoint x).length = n := by
  simp [encodePoint, codificaBits]

theorem encodeEquation_length {n : ℕ} (e : (Fin n → Bool) × ZMod 2) :
    (encodeEquation e).length = n + 2 := by
  simp [encodeEquation, codificaBits]

theorem encodeSpectrum_length {n : ℕ} (S : Espectro2 n) :
    (encodeSpectrum S).length = S.length * (n + 2) := by
  induction S with
  | nil => simp [encodeSpectrum]
  | cons e S ih =>
    change (encodeEquation e ++ encodeSpectrum S).length =
      (e :: S).length * (n + 2)
    rw [List.length_append, encodeEquation_length, ih, List.length_cons, Nat.succ_mul]
    omega

/-- Exact runtime expression for the reachable-state instantiation. -/
def reachableReturnCost {n : ℕ} (c : Config n) (S : Espectro2 n) : ℕ :=
  custoSubidaFrames
    (celulas (encodeSpectrum c.esp)) (celulas (encodeSpectrum S))
    (celulas (encodePoint c.ponto))
    (celulas (encodePoint (pointFromInscription S)))

/-- A real stack head in a reachable state has a tail whose live depth remains
    within the independently proved DFS bound. -/
theorem reachable_return_tail_depth_le_n {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (S : Espectro2 n) (rest : List (Espectro2 n))
    (hreach : readRun φ (initialConfig φ) k = .inl c)
    (hstack : c.pilha = S :: rest) :
    rest.length + 1 ≤ n := by
  have hdepth := reachable_stack_depth_le_n φ c k hreach
  rw [hstack] at hdepth
  simpa using hdepth

/-- The fixed return block on a reachable bootstrap state.

`hbranch` is deliberately explicit: stack shape alone does not prove that the
next `readStep` takes the upward branch.  `hEspectro` and `hPonto` likewise
assert that a prior phase has materialized the two frames.  Under those
contracts, the TM2 restores the actual saved spectrum and the exact
`ressurreicaoConstrutiva` point; book and old frame tails are literal on both
sides. -/
theorem reachable_return_bridge {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (S : Espectro2 n) (rest : List (Espectro2 n))
    (hreach : readRun φ (initialConfig φ) k = .inl c)
    (hstack : c.pilha = S :: rest)
    (hbranch : readStep φ c =
      .inl (⟨S, ressurreicaoConstrutiva S, rest, c.livro⟩ : Config n))
    (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (savedEspectros savedPontos livroTM tailEspectros tailPontos : List CelulaB)
    (hEspectro : FrameEspectro (encodeSpectrum S) tailEspectros savedEspectros)
    (hPonto : FramePonto (encodePoint (pointFromInscription S)) tailPontos savedPontos) :
    readStep φ c = .inl (⟨S, ressurreicaoConstrutiva S, rest, c.livro⟩ : Config n) ∧
    correr maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida
        (celulas (encodeSpectrum c.esp)) (celulas (encodePoint c.ponto))
        savedEspectros savedPontos livroTM)
      (reachableReturnCost c S) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida (celulas (encodeSpectrum S))
        (celulas (encodePoint (ressurreicaoConstrutiva S)))
        tailEspectros tailPontos livroTM) := by
  refine ⟨hbranch, ?_⟩
  have hmem : S ∈ c.pilha := by
    rw [hstack]
    exact List.mem_cons_self
  have hreconstruct := (reachable_reconstruction φ k c hreach).2 S hmem
  rw [hreconstruct]
  exact subidaFrames_fecha v entrada saida
    (celulas (encodeSpectrum c.esp)) (celulas (encodePoint c.ponto))
    savedEspectros savedPontos livroTM (encodeSpectrum S)
    (encodePoint (pointFromInscription S)) tailEspectros tailPontos hEspectro hPonto

/-- Polynomial local bound for the already-materialized return block.  It is
    not the cost of creating the frames, detecting the branch, or executing
    the complete bootstrap. -/
theorem reachableReturnCost_le {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (S : Espectro2 n) (rest : List (Espectro2 n))
    (hreach : readRun φ (initialConfig φ) k = .inl c)
    (hstack : c.pilha = S :: rest) :
    reachableReturnCost c S ≤ 2 * n * (n + 2) + 2 * n + 4 := by
  have hmem : S ∈ c.pilha := by
    rw [hstack]
    exact List.mem_cons_self
  have hc := reachable_spectrum_length_le_n φ c k hreach
  have hS := reachable_stack_frame_length_le_n φ c k hreach S hmem
  have hcMul : c.esp.length * (n + 2) ≤ n * (n + 2) :=
    Nat.mul_le_mul_right (n + 2) hc
  have hSMul : S.length * (n + 2) ≤ n * (n + 2) :=
    Nat.mul_le_mul_right (n + 2) hS
  unfold reachableReturnCost
  rw [custoSubidaFrames_exato]
  simp only [celulas, List.length_map, encodeSpectrum_length, encodePoint_length]
  calc
    c.esp.length * (n + 2) + S.length * (n + 2) + n + n + 4 ≤
        n * (n + 2) + n * (n + 2) + n + n + 4 := by omega
    _ = 2 * n * (n + 2) + 2 * n + 4 := by ring

#print axioms encodePoint_length
#print axioms encodeSpectrum_length
#print axioms reachable_return_tail_depth_le_n
#print axioms reachable_return_bridge
#print axioms reachableReturnCost_le

end TGLExt.BootstrapTM2Realization
