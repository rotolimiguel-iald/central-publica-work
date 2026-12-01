import BootstrapSolverShift

set_option autoImplicit false

/-!
Factorization of the concrete GF(2) solver across two disjoint coordinate
blocks: an arbitrary (possibly inconsistent, possibly containing zero rows)
prefix supported below coordinate four, followed by a monotone four-place
lift of a smaller spectrum.

No consistency hypothesis is needed because the result is an identity of the
implemented row operations.  This file does not transport `passoFiel`, field
closure, the book, or the bootstrap transition.
-/

namespace TGLExt.BootstrapLowPrefixShift

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte4
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift

/-- A mask supported entirely in coordinates `0,1,2,3`. -/
def lowMask {m : ℕ} (a : Fin m → Bool) : Prop :=
  ∀ j : Fin m, 4 ≤ j.val → a j = false

/-- Every equation of the spectrum is supported below coordinate four. -/
def lowSpectrum {m : ℕ} (P : Espectro2 m) : Prop :=
  ∀ e ∈ P, lowMask e.1

theorem lowMask_xor {m : ℕ} (a b : Fin m → Bool)
    (ha : lowMask a) (hb : lowMask b) :
    lowMask (xorPonto a b) := by
  intro j hj
  simp [xorPonto, ha j hj, hb j hj]

theorem lowSpectrum_tail {m : ℕ} (e : (Fin m → Bool) × ZMod 2)
    (P : Espectro2 m) (h : lowSpectrum (e :: P)) :
    lowSpectrum P := by
  intro p hp
  exact h p (List.mem_cons_of_mem e hp)

/-- Reduction preserves low support, with no consistency or echelon hypothesis. -/
theorem reduzirNova_preserves_low {m : ℕ} (a : Fin m → Bool) (v : ZMod 2)
    (P : Espectro2 m) (ha : lowMask a) (hP : lowSpectrum P) :
    lowMask (reduzirNova a v P).1 := by
  unfold reduzirNova
  induction P generalizing a v with
  | nil => exact ha
  | cons p ps ih =>
      have hp : lowMask p.1 := hP p List.mem_cons_self
      have hps : lowSpectrum ps := lowSpectrum_tail p ps hP
      simp only [List.foldl_cons]
      cases hq : bitPivo p.1 with
      | none =>
          simp only [hq]
          exact ih a v ha hps
      | some q =>
          simp only [hq]
          by_cases haq : a q = true
          · rw [if_pos haq]
            exact ih (xorPonto a p.1) (v + p.2) (lowMask_xor a p.1 ha hp) hps
          · rw [if_neg haq]
            exact ih a v ha hps

theorem inserirEscalonado_preserves_low {m : ℕ}
    (e : (Fin m → Bool) × ZMod 2) (P : Espectro2 m)
    (he : lowMask e.1) (hP : lowSpectrum P) :
    lowSpectrum (inserirEscalonado e P) := by
  unfold inserirEscalonado
  generalize hr : reduzirNova e.1 e.2 P = r
  rcases r with ⟨a, v⟩
  have ha : lowMask a := by
    have hred := reduzirNova_preserves_low e.1 e.2 P he hP
    rw [hr] at hred
    exact hred
  cases hq : bitPivo a with
  | none =>
      simp only [hq]
      exact hP
  | some q =>
      simp only [hq]
      intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · exact ha
      · obtain ⟨p, hp, rfl⟩ := List.mem_map.mp hz
        by_cases hpq : p.1 q = true
        · rw [if_pos hpq]
          exact lowMask_xor p.1 a (hP p hp) ha
        · rw [if_neg hpq]
          exact hP p hp

theorem oEscalonado_low {m : ℕ} (P : Espectro2 m) (hP : lowSpectrum P) :
    lowSpectrum (oEscalonado P) := by
  unfold oEscalonado
  suffices hfold : ∀ (xs acc : Espectro2 m),
      lowSpectrum xs → lowSpectrum acc →
        lowSpectrum (List.foldl (fun ps e => inserirEscalonado e ps) acc xs) by
    exact hfold P [] hP (by simp [lowSpectrum])
  intro xs
  induction xs with
  | nil =>
      intro acc hxs hacc
      exact hacc
  | cons e es ih =>
      intro acc hxs hacc
      rw [List.foldl_cons]
      apply ih (inserirEscalonado e acc)
      · exact lowSpectrum_tail e es hxs
      · exact inserirEscalonado_preserves_low e acc
          (hxs e List.mem_cons_self) hacc

/-- A lifted mask is unchanged by reduction against exclusively low pivots. -/
theorem reduzirNova_lift_against_low {n m : ℕ} (h : n + 4 ≤ m)
    (a : Fin n → Bool) (v : ZMod 2) (P : Espectro2 m)
    (hP : lowSpectrum P) :
    reduzirNova (liftMask h a) v P = (liftMask h a, v) := by
  unfold reduzirNova
  induction P with
  | nil => rfl
  | cons p ps ih =>
      have hp : lowMask p.1 := hP p List.mem_cons_self
      have hps : lowSpectrum ps := lowSpectrum_tail p ps hP
      simp only [List.foldl_cons]
      cases hq : bitPivo p.1 with
      | none =>
          simp only [hq]
          exact ih hps
      | some q =>
          have hqtrue : p.1 q = true := bitPivo_spec p.1 q hq
          have hqsmall : q.val < 4 := by
            by_contra hn
            have hfour : 4 ≤ q.val := by omega
            have := hp q hfour
            simp_all
          have hlift : liftMask h a q = false :=
            liftMask_outside h a q (Or.inl hqsmall)
          simp only [hq, hlift, Bool.false_eq_true, reduceIte]
          exact ih hps

theorem reduzirNova_append {m : ℕ} (a : Fin m → Bool) (v : ZMod 2)
    (P Q : Espectro2 m) :
    reduzirNova a v (P ++ Q) =
      let r := reduzirNova a v P
      reduzirNova r.1 r.2 Q := by
  simp [reduzirNova, List.foldl_append]

/-- Reduction factors through lifted pivots and then ignores all low pivots. -/
theorem reduzirNova_lift_with_low {n m : ℕ} (h : n + 4 ≤ m)
    (a : Fin n → Bool) (v : ZMod 2) (S : Espectro2 n) (P : Espectro2 m)
    (hP : lowSpectrum P) :
    reduzirNova (liftMask h a) v (liftSpectrum h S ++ P) =
      liftEquation h (reduzirNova a v S) := by
  rw [reduzirNova_append, reduzirNova_lift]
  generalize hr : reduzirNova a v S = r
  rcases r with ⟨ar, vr⟩
  simp only [liftEquation_fst, liftEquation_snd]
  exact reduzirNova_lift_against_low h ar vr P hP

theorem map_lift_pivot_update {n m : ℕ} (h : n + 4 ≤ m)
    (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) (q : Fin n) :
    (liftSpectrum h S).map
        (fun p => if p.1 (shiftFin4 h q) = true then
          (xorPonto p.1 (liftMask h a), p.2 + v) else p) =
      liftSpectrum h
        (S.map (fun p => if p.1 q = true then
          (xorPonto p.1 a, p.2 + v) else p)) := by
  unfold liftSpectrum
  simp only [List.map_map]
  apply List.map_congr_left
  intro p hp
  simp only [Function.comp_apply, liftEquation_fst, liftEquation_snd,
    liftMask_shiftFin4]
  by_cases hpq : p.1 q = true
  · rw [if_pos hpq, if_pos hpq]
    simp only [liftEquation, liftMask_xor]
  · rw [if_neg hpq, if_neg hpq]

theorem map_low_pivot_update {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (hP : lowSpectrum P)
    (a : Fin n → Bool) (v : ZMod 2) (q : Fin n) :
    P.map (fun p => if p.1 (shiftFin4 h q) = true then
      (xorPonto p.1 (liftMask h a), p.2 + v) else p) = P := by
  induction P with
  | nil => rfl
  | cons p ps ih =>
      have hp : lowMask p.1 := hP p List.mem_cons_self
      have hps : lowSpectrum ps := lowSpectrum_tail p ps hP
      have hpfalse : p.1 (shiftFin4 h q) = false := by
        apply hp
        simp
      simp [hpfalse, ih hps]

/-- One lifted insertion factors over an arbitrary low prefix accumulator. -/
theorem inserirEscalonado_lift_with_low {n m : ℕ} (h : n + 4 ≤ m)
    (e : (Fin n → Bool) × ZMod 2) (S : Espectro2 n) (P : Espectro2 m)
    (hP : lowSpectrum P) :
    inserirEscalonado (liftEquation h e) (liftSpectrum h S ++ P) =
      liftSpectrum h (inserirEscalonado e S) ++ P := by
  rcases e with ⟨a, v⟩
  unfold inserirEscalonado
  simp only [liftEquation_fst, liftEquation_snd]
  rw [reduzirNova_lift_with_low h a v S P hP]
  generalize hr : reduzirNova a v S = r
  rcases r with ⟨ar, vr⟩
  simp only [liftEquation]
  rw [bitPivo_liftMask]
  cases hq : bitPivo ar with
  | none => simp [hq]
  | some q =>
      simp only [hq, Option.map_some, List.map_append, List.cons_append]
      rw [map_lift_pivot_update, map_low_pivot_update h P hP ar vr q]
      rfl

theorem oEscalonado_append {m : ℕ} (P Q : Espectro2 m) :
    oEscalonado (P ++ Q) =
      List.foldl (fun ps e => inserirEscalonado e ps) (oEscalonado P) Q := by
  simp [oEscalonado, List.foldl_append]

/-- Exact block factorization.  Prefix inconsistency and zero equations are allowed. -/
theorem oEscalonado_lowPrefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P) :
    oEscalonado (P ++ liftSpectrum h S) =
      liftSpectrum h (oEscalonado S) ++ oEscalonado P := by
  rw [oEscalonado_append]
  have hlow : lowSpectrum (oEscalonado P) := oEscalonado_low P hP
  suffices hfold : ∀ (xs acc : Espectro2 n),
      List.foldl (fun ps e => inserirEscalonado e ps)
          (liftSpectrum h acc ++ oEscalonado P) (liftSpectrum h xs) =
        liftSpectrum h
          (List.foldl (fun ps e => inserirEscalonado e ps) acc xs) ++
            oEscalonado P by
    simpa [oEscalonado, liftSpectrum] using hfold S []
  intro xs
  induction xs with
  | nil => intro acc; rfl
  | cons e es ih =>
      intro acc
      change List.foldl (fun ps e => inserirEscalonado e ps)
          (inserirEscalonado (liftEquation h e)
            (liftSpectrum h acc ++ oEscalonado P))
          (liftSpectrum h es) =
        liftSpectrum h
          (List.foldl (fun ps e => inserirEscalonado e ps)
            (inserirEscalonado e acc) es) ++ oEscalonado P
      rw [inserirEscalonado_lift_with_low h e acc (oEscalonado P) hlow]
      exact ih (inserirEscalonado e acc)

theorem findPivot_low_none {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (hP : lowSpectrum P) (i : Fin n) :
    P.find? (fun p => decide (bitPivo p.1 = some (shiftFin4 h i))) = none := by
  rw [List.find?_eq_none]
  intro p hp
  have hne : bitPivo p.1 ≠ some (shiftFin4 h i) := by
    intro heq
    have htrue := bitPivo_spec p.1 (shiftFin4 h i) heq
    have hfalse := hP p hp (shiftFin4 h i) (by simp)
    simp_all
  simp [hne]

theorem pontoConstruido_lowPrefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P) (i : Fin n) :
    pontoConstruido (liftSpectrum h S ++ P) (shiftFin4 h i) =
      pontoConstruido S i := by
  unfold pontoConstruido
  rw [List.find?_append, findPivot_lift, findPivot_low_none h P hP i]
  cases hs : S.find? (fun p => decide (bitPivo p.1 = some i)) with
  | none => simp [hs]
  | some p => simp [hs, liftEquation]

/-- Resurrection in the shifted block is independent of every low prefix row. -/
theorem ressurreicaoConstrutiva_lowPrefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P) (i : Fin n) :
    ressurreicaoConstrutiva (P ++ liftSpectrum h S) (shiftFin4 h i) =
      ressurreicaoConstrutiva S i := by
  unfold ressurreicaoConstrutiva
  rw [oEscalonado_lowPrefix_lift h P S hP]
  exact pontoConstruido_lowPrefix_lift h (oEscalonado P) (oEscalonado S)
    (oEscalonado_low P hP) i

#print axioms reduzirNova_lift_against_low
#print axioms inserirEscalonado_lift_with_low
#print axioms oEscalonado_lowPrefix_lift
#print axioms ressurreicaoConstrutiva_lowPrefix_lift

end TGLExt.BootstrapLowPrefixShift
