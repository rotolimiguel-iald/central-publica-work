import BootstrapEnergyScan

set_option autoImplicit false

/-! Diagnóstico da correspondência LOCAL de relógios, não de TETELESTAI em geral.
Há uma subida alcançável cuja energia de base aumenta. Portanto, identificar
cada transição dessa execução com um fator estrito de decaimento dessa mesma
energia é falso. Nada aqui exclui outra medida nem prova tempo exponencial.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ODentroOuMorto TGLExt.OPassoFiel
open TGLExt.EquationOfTruth TGLExt.MinimoFuncionalDeEnergia TGLExt.OMapaDosMuros
open scoped InnerProductSpace

noncomputable def basisEnergy {n : ℕ} (φ : CNF n) (c : Config n) : ℝ :=
  let w := (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
  RCLike.re ⟪EuclideanSpace.single w (1 : ℂ),
    penalty (fun j : Fin φ.length => opDaInstancia (custoDaOcorrencia φ j))
      (EuclideanSpace.single w (1 : ℂ))⟫_ℂ

theorem basisEnergy_eq_readCost {n : ℕ} (φ : CNF n) (c : Config n) :
    basisEnergy φ c = (readCost φ c : ℝ) := by
  simp only [basisEnergy, penalty_read_on_basis, readCost]
  simp

/-- A interpretação de um passo como decaimento estrito da energia local é
    incompatível com uma transição real do bootstrap, para todo preço positivo. -/
theorem reachable_local_decay_fails (δ β g : ℝ) (hd : 0 < δ) (hb : 0 < β) (hg : 0 < g) :
    basisEnergy phiTrap trapStateTwo ≠
      Real.exp (-(δ * β * g)) * basisEnergy phiTrap trapStateOne := by
  have hinc : basisEnergy phiTrap trapStateOne < basisEnergy phiTrap trapStateTwo := by
    simp only [basisEnergy_eq_readCost]
    exact_mod_cast phiTrap_reachable_penalty_increases.2.2.2
  have hnonneg : 0 ≤ basisEnergy phiTrap trapStateOne := by
    rw [basisEnergy_eq_readCost]
    exact Nat.cast_nonneg _
  have hfactor : Real.exp (-(δ * β * g)) ≤ 1 := by
    apply Real.exp_le_one_iff.mpr
    exact neg_nonpos.mpr (le_of_lt (mul_pos (mul_pos hd hb) hg))
  have hle := mul_le_of_le_one_left hnonneg hfactor
  intro h
  rw [← h] at hle
  exact (not_le_of_gt hinc) hle

/-- Nem a política uniforme dessa mesma identificação local vale nas execuções
    iniciadas pela configuração canônica. -/
theorem no_uniform_local_decay (δ β g : ℝ) (hd : 0 < δ) (hb : 0 < β) (hg : 0 < g) :
    ¬ (∀ k (c next : Config 4),
      readRun phiTrap (initialConfig phiTrap) k = .inl c →
      readStep phiTrap c = .inl next →
      basisEnergy phiTrap next = Real.exp (-(δ * β * g)) * basisEnergy phiTrap c) := by
  intro h
  exact reachable_local_decay_fails δ β g hd hb hg
    (h 1 trapStateOne trapStateTwo phiTrap_reachable_penalty_increases.1
      phiTrap_reachable_penalty_increases.2.2.1)

#print axioms basisEnergy_eq_readCost
#print axioms reachable_local_decay_fails
#print axioms no_uniform_local_decay

end TGLExt.BootstrapReadStep
