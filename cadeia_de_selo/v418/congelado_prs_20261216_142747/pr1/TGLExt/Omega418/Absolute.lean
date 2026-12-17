import TGLExt.TheAlphaAndTheOmega
set_option autoImplicit false
namespace Omega418
open TGLExt Finset
noncomputable section

def tilt (P : SiteProfile) (k : ℕ) (t : ℝ) (ha : 0 < t) (hb : t < 1) : SiteProfile where
  w := fun i => if i = k then t else P.w i
  pos := by intro i; split; exact ha; exact P.pos i
  lt_one := by intro i; split; exact hb; exact P.lt_one i

theorem lower_unchanged (P : SiteProfile) (k : ℕ) (t : ℝ) (ha : 0 < t) (hb : t < 1)
    {m : ℕ} (h : m < k) (i : chainIdx m) :
    towerW (tilt P k t ha hb) m i = towerW P m i := by
  induction m with
  | zero => simp [towerW,tilt,ne_of_lt h]
  | succ m ih =>
    change towerW (tilt P k t ha hb) m i.1 * siteW ((tilt P k t ha hb).w (m+1)) i.2 =
      towerW P m i.1 * siteW (P.w (m+1)) i.2
    rw [ih (by omega)]
    simp [tilt,ne_of_lt h]

def average (P : SiteProfile) (m : ℕ) (f : chainIdx m → ℝ) : ℝ :=
  ∑ i, towerW P m i * f i

theorem last_split (P : SiteProfile) (m : ℕ) (f : chainIdx (m+1) → ℝ)
    (t : ℝ) (ha : 0 < t) (hb : t < 1) :
    average (tilt P (m+1) t ha hb) (m+1) f =
      t * average P m (fun i => f (i,0)) + (1-t) * average P m (fun i => f (i,1)) := by
  unfold average
  change (∑ p : chainIdx m × Fin 2, towerW (tilt P (m+1) t ha hb) (m+1) p * f p) = _
  rw [Fintype.sum_prod_type,Finset.mul_sum,Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [Fin.sum_univ_two]
  simp only [towerW,lower_unchanged P (m+1) t ha hb (Nat.lt_succ_self m)]
  simp [tilt,siteW]
  ring

theorem separate (a b : ℝ) (h : ∀ t : ℝ, 0 < t → t < 1 → t*a + (1-t)*b = 1) :
    a = 1 ∧ b = 1 := by
  have h₁ := h (1/3) (by norm_num) (by norm_num)
  have h₂ := h (2/3) (by norm_num) (by norm_num)
  constructor <;> linarith

theorem all_profiles (m : ℕ) (f : chainIdx m → ℝ) :
    (∀ P : SiteProfile, average P m f = 1) ↔ ∀ i, f i = 1 := by
  constructor
  · induction m with
    | zero =>
      intro h
      have pair : f 0 = 1 ∧ f 1 = 1 := by
        apply separate
        intro t ha hb
        let P : SiteProfile := ⟨fun _ => t,fun _ => ha,fun _ => hb⟩
        have eq := h P
        change (∑ i : Fin 2, siteW t i * f i) = 1 at eq
        simpa [Fin.sum_univ_two,siteW] using eq
      change ∀ i : Fin 2, f i = 1
      intro i
      fin_cases i
      · exact pair.1
      · exact pair.2
    | succ m ih =>
      intro h
      have pair (P : SiteProfile) :
          average P m (fun i => f (i,0)) = 1 ∧ average P m (fun i => f (i,1)) = 1 := by
        apply separate
        intro t ha hb
        rw [← last_split P m f t ha hb]
        exact h _
      change ∀ p : chainIdx m × Fin 2, f p = 1
      rintro ⟨i,b⟩
      fin_cases b
      · exact ih (fun j => f (j,0)) (fun P => (pair P).1) i
      · exact ih (fun j => f (j,1)) (fun P => (pair P).2) i
  · intro h P
    simp only [average,h,mul_one,towerW_sum]

theorem absolute_reading (m : ℕ) (f : chainIdx m → ℝ) :
    (∀ P : SiteProfile, omegaState P (towerPi P (Matrix.diagonal fun i => (f i:ℂ))) =
      omegaState P 1) ↔ ∀ i, f i = 1 := by
  rw [← all_profiles]
  apply forall_congr'
  intro P
  rw [omegaState_pi,omega_of_one]
  simp only [tState,Matrix.diagonal_apply_eq]
  unfold average
  exact_mod_cast Iff.rfl

end
end Omega418

#print axioms Omega418.lower_unchanged
#print axioms Omega418.last_split
#print axioms Omega418.separate
#print axioms Omega418.all_profiles
#print axioms Omega418.absolute_reading
