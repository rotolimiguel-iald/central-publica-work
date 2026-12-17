import TGLExt.Omega418.Absolute
import TGLExt.Omega418.Tower
set_option autoImplicit false
namespace Omega418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OPassoEOLindblad
open Cube418 Finset
noncomputable section

theorem below_left (a b : ℝ) (ha : a < 1) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ t*a + (1-t)*b < 1 := by
  by_cases hb : b < 1
  · exact ⟨1/2,by norm_num,by norm_num,by linarith⟩
  have hp : 0 < b-a := by linarith
  refine ⟨(b-(1+a)/2)/(b-a),div_pos (by linarith) hp,?_,?_⟩
  · rw [div_lt_iff₀ hp]; linarith
  · have eq : (b-(1+a)/2)/(b-a)*a+(1-(b-(1+a)/2)/(b-a))*b = (1+a)/2 := by
      field_simp
      ring
    rw [eq]; linarith

theorem below_bit (a b : ℝ) (j : Fin 2)
    (h : (if j = 0 then a else b) < 1) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ t*a + (1-t)*b < 1 := by
  split at h
  · exact below_left a b h
  · obtain ⟨t,hp,hq,ht⟩ := below_left b a h
    exact ⟨1-t,by linarith,by linarith,by linarith⟩

theorem profile_below (m : ℕ) (f : chainIdx m → ℝ) :
    (∃ P : SiteProfile, average P m f < 1) ↔ ∃ i, f i < 1 := by
  constructor
  · rintro ⟨P,h⟩
    by_contra! hall
    have le : (∑ i, towerW P m i) ≤ average P m f :=
      sum_le_sum (fun i _ => le_mul_of_one_le_right (towerW_pos P m i).le (hall i))
    rw [towerW_sum] at le
    exact (not_lt.mpr le) h
  · induction m with
    | zero =>
      change (∃ i : Fin 2, f i < 1) → _
      rintro ⟨i,hi⟩
      have h : (if i = 0 then f 0 else f 1) < 1 := by
        fin_cases i <;> simpa using hi
      obtain ⟨t,ha,hb,ht⟩ := below_bit (f 0) (f 1) i h
      refine ⟨⟨fun _ => t,fun _ => ha,fun _ => hb⟩,?_⟩
      change (∑ i : Fin 2, siteW t i * f i) < 1
      simpa [Fin.sum_univ_two,siteW] using ht
    | succ m ih =>
      change (∃ p : chainIdx m × Fin 2, f p < 1) → _
      rintro ⟨⟨i,j⟩,hi⟩
      obtain ⟨P,hp⟩ := ih (fun z => f (z,j)) ⟨i,hi⟩
      let g : Fin 2 → ℝ := fun b => average P m (fun z => f (z,b))
      have h : (if j = 0 then g 0 else g 1) < 1 := by
        change g j < 1 at hp
        fin_cases j <;> simpa using hp
      obtain ⟨t,ha,hb,ht⟩ := below_bit (g 0) (g 1) j h
      refine ⟨tilt P (m+1) t ha hb,?_⟩
      rw [last_split]
      exact ht

theorem name_iff_below {m : ℕ} (e : chainIdx m ≃ Assignment (m+1)) (φ : CNF (m+1)) :
    SAT φ ↔ ∃ P : SiteProfile, (readCost P e φ).re < (omegaState P 1).re := by
  let f : chainIdx m → ℝ := fun i => (custoCNF φ (e i):ℝ)
  have val (P : SiteProfile) : (readCost P e φ).re = average P m f := by
    rw [read_sum]
    simp [Complex.re_sum,Complex.mul_re,average,f]
  simp only [val,omega_of_one,Complex.one_re]
  rw [profile_below,sat_e_existir_custo_zero]
  constructor
  · rintro ⟨x,hx⟩
    exact ⟨e.symm x,by simp [f,hx]⟩
  · rintro ⟨i,hi⟩
    have hc : custoCNF φ (e i) < 1 := by
      change (custoCNF φ (e i):ℝ) < 1 at hi
      exact_mod_cast hi
    exact ⟨e i,by omega⟩

end
end Omega418

#print axioms Omega418.below_left
#print axioms Omega418.below_bit
#print axioms Omega418.profile_below
#print axioms Omega418.name_iff_below
