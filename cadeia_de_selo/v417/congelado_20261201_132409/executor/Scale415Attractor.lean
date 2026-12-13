import AttractorPeakSAT
import TGLExt.AEscala
import TGLExt.ParPonderado
import TGLExt.LeiDoDiminuto

set_option autoImplicit false

namespace GoalPNP.Scale415Attractor

open TGLExt TGLExt.TraducaoTuring TGLExt.AEscala IALD.ParPonderado
open AttractorPeakSAT

noncomputable section

variable {n m : ℕ} (L : LeitorDoFundo (Fin n → Bool))

/-- Both formulas use the same per-assignment unit-amplitude convention and the same cost. -/
theorem pixel_is_brightness (φ : CNF n) (e : Fin m ≃ (Fin n → Bool)) (β t : ℝ) (i : Fin m) :
    diagFlow β (energy φ e) t (fun _ => 1) i = L.brilho (custoCNF φ (e i)) (t*β) := by
  rw [L.o_brilho_e_a_dissipacao]
  simp [diagFlow,energy]

theorem brightness_half (k : ℕ) : L.brilho k (1/2) = LeiDoDiminuto.meioTom ^ k := by
  rw [L.o_brilho_e_a_dissipacao,LeiDoDiminuto.meioTom,← Real.exp_nat_mul]
  congr 1
  ring

/-- For any Boolean context, decoding the stored scale and direction returns the
two brightnesses of the v415 reader at precisely half a nat. -/
theorem packed_brightness (φ : CNF (n+1)) (x : Fin n → Bool) :
    unpack (pack (pairAt φ LeiDoDiminuto.meioTom x)) =
      (L.brilho (custoCNF φ (Fin.cases false x)) (1/2),
       L.brilho (custoCNF φ (Fin.cases true x)) (1/2)) := by
  have pos : 0 < (pairAt φ LeiDoDiminuto.meioTom x).1 :=
    pow_pos (Real.exp_pos _) _
  rw [round_trip _ pos,brightness_half,brightness_half]
  rfl

/-- The canonical reader averages these same components. The statistic used for the
constant-gap certificate takes their maximum; both operations are named explicitly. -/
theorem average_and_peak (φ : CNF n) (e : Fin m ≃ (Fin n → Bool)) (β t : ℝ) :
    (L.leitura (custoCNF φ) (t*β) =
      (((Fintype.card (Fin n → Bool) : ℝ)⁻¹ *
        ∑ x, L.brilho (custoCNF φ x) (t*β) : ℝ) : ℂ)) ∧
    peak φ e β t = Finset.univ.sup' ⟨e.symm (fun _ => false),Finset.mem_univ _⟩
      (fun i => L.brilho (custoCNF φ (e i)) (t*β)) := by
  refine ⟨rfl,?_⟩
  unfold peak
  congr 1
  funext i
  exact pixel_is_brightness L φ e β t i

end
end GoalPNP.Scale415Attractor

#print axioms GoalPNP.Scale415Attractor.pixel_is_brightness
#print axioms GoalPNP.Scale415Attractor.brightness_half
#print axioms GoalPNP.Scale415Attractor.packed_brightness
#print axioms GoalPNP.Scale415Attractor.average_and_peak
