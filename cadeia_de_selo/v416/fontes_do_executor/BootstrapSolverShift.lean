import BootstrapPivotShift

set_option autoImplicit false

/-!
Transport of the concrete GF(2) reduction and resurrection through the
monotone four-coordinate padding used by the bootstrap family.

This file does not add the low-coordinate prefix context and does not claim a
bootstrap recurrence, a lower bound, or a TM2 cost bound.
-/

namespace TGLExt.BootstrapSolverShift

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte4
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift

def liftEquation {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) : (Fin m → Bool) × ZMod 2 :=
  (liftMask h e.1, e.2)

def liftSpectrum {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) : Espectro2 m :=
  S.map (liftEquation h)

@[simp] theorem liftEquation_fst {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) :
    (liftEquation h e).1 = liftMask h e.1 := rfl

@[simp] theorem liftEquation_snd {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) :
    (liftEquation h e).2 = e.2 := rfl

theorem reduzirNova_lift {n m : ℕ} (h : n + 4 ≤ m)
    (a : Fin n → Bool) (v : ZMod 2) (pivots : Espectro2 n) :
    reduzirNova (liftMask h a) v (liftSpectrum h pivots) =
      liftEquation h (reduzirNova a v pivots) := by
  unfold reduzirNova liftSpectrum
  induction pivots generalizing a v with
  | nil => rfl
  | cons p ps ih =>
      simp only [List.map_cons, List.foldl_cons, liftEquation_fst, liftEquation_snd]
      rw [bitPivo_liftMask]
      cases hp : bitPivo p.1 with
      | none =>
          simp only [hp, Option.map_none]
          exact ih a v
      | some i =>
          simp only [hp, Option.map_some, liftEquation_fst, liftEquation_snd,
            liftMask_shiftFin4]
          by_cases hai : a i = true
          · rw [if_pos hai, if_pos hai, ← liftMask_xor]
            exact ih (xorPonto a p.1) (v + p.2)
          · have haif : a i = false := by
              cases hval : a i <;> simp_all
            simp only [haif, Bool.false_eq_true, reduceIte]
            exact ih a v

theorem inserirEscalonado_lift {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) (pivots : Espectro2 n) :
    inserirEscalonado (liftEquation h e) (liftSpectrum h pivots) =
      liftSpectrum h (inserirEscalonado e pivots) := by
  rcases e with ⟨a, v⟩
  unfold inserirEscalonado
  simp only [liftEquation_fst, liftEquation_snd]
  rw [reduzirNova_lift]
  generalize hr : reduzirNova a v pivots = av
  rcases av with ⟨ar, vr⟩
  simp only [liftEquation]
  rw [bitPivo_liftMask]
  cases hp : bitPivo ar with
  | none => simp [hp, liftSpectrum]
  | some q =>
      simp only [hp, Option.map_some]
      unfold liftSpectrum
      simp only [List.map_cons, List.map_map, Function.comp_apply]
      congr 1
      apply List.map_congr_left
      intro p hpiv
      simp only [Function.comp_apply, liftEquation_fst, liftEquation_snd]
      rw [liftMask_shiftFin4]
      by_cases hpq : p.1 q = true
      · rw [if_pos hpq, if_pos hpq]
        simp only [liftEquation, liftMask_xor]
      · have hpqf : p.1 q = false := by
          cases hval : p.1 q <;> simp_all
        simp [hpqf, liftEquation]

theorem oEscalonado_lift {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) :
    oEscalonado (liftSpectrum h S) = liftSpectrum h (oEscalonado S) := by
  unfold oEscalonado
  suffices hfold : ∀ (xs acc : Espectro2 n),
      List.foldl (fun ps e => inserirEscalonado e ps) (liftSpectrum h acc)
          (liftSpectrum h xs) =
        liftSpectrum h (List.foldl (fun ps e => inserirEscalonado e ps) acc xs) by
    simpa [liftSpectrum] using hfold S []
  intro xs
  induction xs with
  | nil => intro acc; rfl
  | cons e es ih =>
      intro acc
      change List.foldl (fun ps e => inserirEscalonado e ps)
          (inserirEscalonado (liftEquation h e) (liftSpectrum h acc))
          (liftSpectrum h es) =
        liftSpectrum h
          (List.foldl (fun ps e => inserirEscalonado e ps)
            (inserirEscalonado e acc) es)
      rw [inserirEscalonado_lift]
      exact ih (inserirEscalonado e acc)

theorem pivotPredicate_liftEquation {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) (i : Fin n) :
    decide (bitPivo (liftEquation h e).1 = some (shiftFin4 h i)) =
      decide (bitPivo e.1 = some i) := by
  rw [liftEquation_fst, bitPivo_liftMask]
  cases hp : bitPivo e.1 with
  | none => simp [hp]
  | some j =>
      simp only [hp, Option.map_some]
      by_cases hji : j = i
      · subst hji
        simp
      · have hne : shiftFin4 h j ≠ shiftFin4 h i :=
          fun heq => hji (shiftFin4_injective h heq)
        simp [hji, hne]

theorem findPivot_lift {n m : ℕ} (h : n + 4 ≤ m)
    (pivots : Espectro2 n) (i : Fin n) :
    (liftSpectrum h pivots).find?
        (fun p => decide (bitPivo p.1 = some (shiftFin4 h i))) =
      Option.map (liftEquation h)
        (pivots.find? (fun p => decide (bitPivo p.1 = some i))) := by
  unfold liftSpectrum
  rw [List.find?_map]
  have hpred :
      (fun p => decide (bitPivo p.1 = some (shiftFin4 h i))) ∘ liftEquation h =
        (fun p => decide (bitPivo p.1 = some i)) := by
    funext e
    exact pivotPredicate_liftEquation h e i
  rw [hpred]

theorem pontoConstruido_lift {n m : ℕ} (h : n + 4 ≤ m)
    (pivots : Espectro2 n) (i : Fin n) :
    pontoConstruido (liftSpectrum h pivots) (shiftFin4 h i) =
      pontoConstruido pivots i := by
  unfold pontoConstruido
  rw [findPivot_lift]
  cases hp : pivots.find? (fun p => decide (bitPivo p.1 = some i)) with
  | none => simp [hp]
  | some p => simp [hp, liftEquation]

/-- Exact restriction of the concrete resurrection to every shifted coordinate. -/
theorem ressurreicaoConstrutiva_lift {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) (i : Fin n) :
    ressurreicaoConstrutiva (liftSpectrum h S) (shiftFin4 h i) =
      ressurreicaoConstrutiva S i := by
  unfold ressurreicaoConstrutiva
  rw [oEscalonado_lift, pontoConstruido_lift]

#print axioms reduzirNova_lift
#print axioms inserirEscalonado_lift
#print axioms oEscalonado_lift
#print axioms ressurreicaoConstrutiva_lift

end TGLExt.BootstrapSolverShift
