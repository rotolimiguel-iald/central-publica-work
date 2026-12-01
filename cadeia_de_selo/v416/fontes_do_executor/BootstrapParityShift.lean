import BootstrapSolverShift

set_option autoImplicit false

/-!
Parity and spectrum satisfaction commute with the monotone four-coordinate
zero extension.  The larger assignment is constrained only on the image of
`shiftFin4`; no satisfiability hypothesis is used.
-/

namespace TGLExt.BootstrapParityShift

open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2_Parte2
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift

variable {n m : ℕ}

private def parityTerm {k : ℕ} (x a : Fin k → Bool) (i : Fin k) : ZMod 2 :=
  if a i && x i then 1 else 0

theorem liftMask_eq_false_of_not_mem_image (h : n + 4 ≤ m)
    (a : Fin n → Bool) (j : Fin m)
    (hj : j ∉ Finset.image (shiftFin4 h) Finset.univ) :
    liftMask h a j = false := by
  cases hm : liftMask h a j with
  | false => rfl
  | true =>
      obtain ⟨i, hji, _⟩ := (liftMask_eq_true_iff h a j).mp hm
      exfalso
      apply hj
      rw [Finset.mem_image]
      exact ⟨i, Finset.mem_univ i, hji.symm⟩

theorem paridade2_liftMask (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (a : Fin n → Bool)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    paridade2 y (liftMask h a) = paridade2 x a := by
  unfold paridade2
  change (∑ j : Fin m, parityTerm y (liftMask h a) j) =
    ∑ i : Fin n, parityTerm x a i
  have hsubset : Finset.image (shiftFin4 h) Finset.univ ⊆
      (Finset.univ : Finset (Fin m)) := Finset.subset_univ _
  have hzero : ∀ j ∈ (Finset.univ : Finset (Fin m)),
      j ∉ Finset.image (shiftFin4 h) Finset.univ →
        parityTerm y (liftMask h a) j = 0 := by
    intro j _ hj
    have hm := liftMask_eq_false_of_not_mem_image h a j hj
    simp [parityTerm, hm]
  have hsupport :
      (∑ j ∈ Finset.image (shiftFin4 h) Finset.univ,
          parityTerm y (liftMask h a) j) =
        ∑ j : Fin m, parityTerm y (liftMask h a) j :=
    Finset.sum_subset hsubset hzero
  have himage :
      (∑ j ∈ Finset.image (shiftFin4 h) Finset.univ,
          parityTerm y (liftMask h a) j) =
        ∑ i : Fin n, parityTerm y (liftMask h a) (shiftFin4 h i) := by
    simpa using
      (Finset.sum_image
        (f := fun j : Fin m => parityTerm y (liftMask h a) j)
        (s := (Finset.univ : Finset (Fin n)))
        (g := shiftFin4 h)
        (Set.injOn_of_injective (shiftFin4_injective h)))
  calc
    (∑ j : Fin m, parityTerm y (liftMask h a) j) =
        ∑ j ∈ Finset.image (shiftFin4 h) Finset.univ,
          parityTerm y (liftMask h a) j := hsupport.symm
    _ = ∑ i : Fin n, parityTerm y (liftMask h a) (shiftFin4 h i) := himage
    _ = ∑ i : Fin n, parityTerm x a i := by
      apply Finset.sum_congr rfl
      intro i _
      simp [parityTerm, hxy]

theorem serveEq_liftEquation (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (e : (Fin n → Bool) × ZMod 2)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    serveEq y (liftEquation h e) ↔ serveEq x e := by
  unfold serveEq
  simp only [liftEquation_fst, liftEquation_snd]
  rw [paridade2_liftMask h x y e.1 hxy]

theorem serveEspectro2_liftSpectrum (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (S : Espectro2 n)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    serveEspectro2 y (liftSpectrum h S) = serveEspectro2 x S := by
  unfold liftSpectrum
  induction S with
  | nil => rfl
  | cons e S ih =>
      rcases e with ⟨a, v⟩
      simp only [List.map_cons, serveEspectro2, List.all_cons,
        liftEquation_fst, liftEquation_snd]
      rw [paridade2_liftMask h x y a hxy]
      have ihtail :
          (List.map (liftEquation h) S).all
              (fun e => paridade2 y e.1 == e.2) =
            S.all (fun e => paridade2 x e.1 == e.2) := by
        simpa [serveEspectro2] using ih
      rw [ihtail]

end TGLExt.BootstrapParityShift

#print axioms TGLExt.BootstrapParityShift.liftMask_eq_false_of_not_mem_image
#print axioms TGLExt.BootstrapParityShift.paridade2_liftMask
#print axioms TGLExt.BootstrapParityShift.serveEq_liftEquation
#print axioms TGLExt.BootstrapParityShift.serveEspectro2_liftSpectrum
