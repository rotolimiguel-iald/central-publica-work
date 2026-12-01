import BootstrapLowPrefixShift
import BootstrapParityShift
import BootstrapVariableRenaming

set_option autoImplicit false

/-!
Transport of `passoFiel` and its finite iteration through the monotone
four-coordinate embedding, under explicit local hypotheses:

* every prefix clause uses only coordinates below four;
* the current point satisfies that prefix;
* every prefix spectrum row uses only coordinates below four;
* the current point serves that prefix spectrum.

No global SAT hypothesis, field closure, book transition, recurrence, or cost
bound is introduced here.
-/

namespace TGLExt.BootstrapDescentShift

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada
open TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OPassoFiel TGLExt.ARessurreicao
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift
open TGLExt.BootstrapParityShift TGLExt.BootstrapVariableRenaming

def lowClause {m : ℕ} (C : Clausula m) : Prop :=
  ∀ l ∈ C, l.var.val < 4

def lowCNF {m : ℕ} (Ψ : CNF m) : Prop :=
  ∀ C ∈ Ψ, lowClause C

def prefixSatisfied {m : ℕ} (Ψ : CNF m) (y : Fin m → Bool) : Prop :=
  ∀ C ∈ Ψ, satisfeita C y = true

def liftShadow {n m : ℕ} (h : n + 4 ≤ m) (s : List (Fin n)) : List (Fin m) :=
  s.map (shiftFin4 h)

def liftRead {n m : ℕ} (h : n + 4 ≤ m)
    (leu : List (List (Fin n))) : List (List (Fin m)) :=
  leu.map (liftShadow h)

theorem liftShadow_injective {n m : ℕ} (h : n + 4 ≤ m) :
    Function.Injective (liftShadow h) := by
  exact List.map_injective_iff.mpr (shiftFin4_injective h)

theorem mem_liftRead_iff {n m : ℕ} (h : n + 4 ≤ m)
    (s : List (Fin n)) (leu : List (List (Fin n))) :
    liftShadow h s ∈ liftRead h leu ↔ s ∈ leu := by
  constructor
  · intro hs
    obtain ⟨t, ht, heq⟩ := List.mem_map.mp hs
    exact (liftShadow_injective h heq).symm ▸ ht
  · intro hs
    exact List.mem_map.mpr ⟨s, hs, rfl⟩

theorem sombraDe_renameClause {n m : ℕ} (h : n + 4 ≤ m)
    (C : Clausula n) :
    sombraDe (renameClause (shiftFin4 h) C) = liftShadow h (sombraDe C) := by
  simp [sombraDe, renameClause, renameLiteral, liftShadow, List.map_map,
    Function.comp_def]

theorem virar_shift_compatible {n m : ℕ} (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (i : Fin n)
    (hxy : ∀ j, y (shiftFin4 h j) = x j) :
    ∀ j, virar (shiftFin4 h i) y (shiftFin4 h j) = virar i x j := by
  intro j
  by_cases hji : j = i
  · subst hji
    simp [virar, hxy]
  · have hshift : shiftFin4 h j ≠ shiftFin4 h i :=
      fun heq => hji (shiftFin4_injective h heq)
    simp [virar, Function.update_of_ne hji, Function.update_of_ne hshift, hxy]

theorem literal_vale_virar_shift_of_low {n m : ℕ} (h : n + 4 ≤ m)
    (l : Literal m) (y : Fin m → Bool) (i : Fin n)
    (hl : l.var.val < 4) :
    l.vale (virar (shiftFin4 h i) y) = l.vale y := by
  have hne : l.var ≠ shiftFin4 h i := by
    intro heq
    have hv := congrArg Fin.val heq
    simp only [shiftFin4_val] at hv
    omega
  simp [Literal.vale, virar, Function.update_of_ne hne]

theorem satisfeita_virar_shift_of_low {n m : ℕ} (h : n + 4 ≤ m)
    (C : Clausula m) (y : Fin m → Bool) (i : Fin n) (hC : lowClause C) :
    satisfeita C (virar (shiftFin4 h i) y) = satisfeita C y := by
  unfold satisfeita
  induction C with
  | nil => rfl
  | cons l C ih =>
      simp only [List.any_cons]
      rw [literal_vale_virar_shift_of_low h l y i (hC l (by simp))]
      exact congrArg (fun b => l.vale y || b)
        (ih (fun l' hl' => hC l' (by simp [hl'])))

theorem prefixSatisfied_virar_shift {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (y : Fin m → Bool) (i : Fin n)
    (hLow : lowCNF Ψ) (hSat : prefixSatisfied Ψ y) :
    prefixSatisfied Ψ (virar (shiftFin4 h i) y) := by
  intro C hC
  rw [satisfeita_virar_shift_of_low h C y i (hLow C hC)]
  exact hSat C hC

theorem primeiraSemPar_append_of_prefixSatisfied {m : ℕ}
    (Ψ φ : CNF m) (y : Fin m → Bool) (hSat : prefixSatisfied Ψ y) :
    primeiraSemPar (Ψ ++ φ) y = primeiraSemPar φ y := by
  unfold primeiraSemPar
  rw [List.find?_append]
  have hnone : Ψ.find? (fun C => !satisfeita C y) = none := by
    rw [List.find?_eq_none]
    intro C hC
    simp [hSat C hC]
  rw [hnone]
  rfl

theorem primeiraSemPar_prefix_rename {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (x : Fin n → Bool) (y : Fin m → Bool)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) (hSat : prefixSatisfied Ψ y) :
    primeiraSemPar (Ψ ++ renameCNF (shiftFin4 h) φ) y =
      (primeiraSemPar φ x).map (renameClause (shiftFin4 h)) := by
  rw [primeiraSemPar_append_of_prefixSatisfied Ψ _ y hSat]
  exact primeiraSemPar_rename (shiftFin4 h) φ x y hxy

theorem paridade2_virar_of_mask_false {m : ℕ}
    (y a : Fin m → Bool) (j : Fin m) (hj : a j = false) :
    paridade2 (virar j y) a = paridade2 y a := by
  unfold paridade2
  apply Finset.sum_congr rfl
  intro i hi
  by_cases hij : i = j
  · subst hij
    simp [hj]
  · simp [virar, Function.update_of_ne hij]

theorem serveEspectro2_virar_shift_low {n m : ℕ} (h : n + 4 ≤ m)
    (y : Fin m → Bool) (i : Fin n) (P : Espectro2 m) (hP : lowSpectrum P) :
    serveEspectro2 (virar (shiftFin4 h i) y) P = serveEspectro2 y P := by
  unfold serveEspectro2
  induction P with
  | nil => rfl
  | cons p ps ih =>
      have hpfalse : p.1 (shiftFin4 h i) = false := by
        exact hP p List.mem_cons_self (shiftFin4 h i) (by simp)
      have hps : lowSpectrum ps := lowSpectrum_tail p ps hP
      simp only [List.all_cons]
      rw [paridade2_virar_of_mask_false y p.1 (shiftFin4 h i) hpfalse]
      exact congrArg (fun b => (paridade2 y p.1 == p.2) && b) (ih hps)

theorem serve_flip_prefix_lift {n m : ℕ} (h : n + 4 ≤ m)
    (x : Fin n → Bool) (y : Fin m → Bool) (i : Fin n)
    (S : Espectro2 n) (P : Espectro2 m)
    (hxy : ∀ j, y (shiftFin4 h j) = x j)
    (hP : lowSpectrum P) (hyP : serveEspectro2 y P = true) :
    serveEspectro2 (virar (shiftFin4 h i) y) (P ++ liftSpectrum h S) =
      serveEspectro2 (virar i x) S := by
  rw [serveEspectro2_append, serveEspectro2_virar_shift_low h y i P hP, hyP,
    Bool.true_and]
  exact serveEspectro2_liftSpectrum h (virar i x)
    (virar (shiftFin4 h i) y) S (virar_shift_compatible h x y i hxy)

/-- One exact faithful step transports through the disjoint prefix/suffix split. -/
theorem passoFiel_prefix_shift {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (leu : List (List (Fin n))) (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := passoFiel φ S leu x
    let big := passoFiel (Ψ ++ renameCNF (shiftFin4 h) φ)
      (P ++ liftSpectrum h S) (liftRead h leu) y
    big.1 = liftRead h small.1 ∧
      (∀ i, big.2 (shiftFin4 h i) = small.2 i) ∧
      prefixSatisfied Ψ big.2 ∧ serveEspectro2 big.2 P = true := by
  unfold passoFiel
  rw [primeiraSemPar_prefix_rename h Ψ φ x y hxy hSat]
  cases hs : primeiraSemPar φ x with
  | none =>
      simp [hs, hxy, hSat, hyP]
  | some C =>
      cases C with
      | nil =>
          simp [hs, hxy, hSat, hyP, renameClause]
      | cons l C =>
          simp only [hs, Option.map_some, renameClause, List.map_cons]
          have hshadow :
              sombraDe (renameLiteral (shiftFin4 h) l ::
                  List.map (renameLiteral (shiftFin4 h)) C) =
                liftShadow h (sombraDe (l :: C)) := by
            simpa [renameClause] using sombraDe_renameClause h (l :: C)
          rw [hshadow]
          simp only [mem_liftRead_iff]
          by_cases hread : sombraDe (l :: C) ∈ leu
          · simp [hread, hxy, hSat, hyP]
          · rw [if_neg hread, if_neg hread]
            simp only [renameLiteral]
            rw [serve_flip_prefix_lift h x y l.var S P hxy hLowP hyP]
            by_cases hserve : serveEspectro2 (virar l.var x) S = true
            · rw [if_pos hserve, if_pos hserve]
              refine ⟨?_, virar_shift_compatible h x y l.var hxy,
                prefixSatisfied_virar_shift h Ψ y l.var hLowCNF hSat, ?_⟩
              · simp [liftRead, liftShadow, sombraDe_renameClause]
              · simpa [serveEspectro2_virar_shift_low h y l.var P hLowP] using hyP
            · rw [if_neg hserve, if_neg hserve]
              exact ⟨rfl, hxy, hSat, hyP⟩

/-- Iterating the faithful step for the same fuel preserves the exact read-log map
and the assignment relation, while retaining both low-prefix invariants. -/
theorem descerGenerico_prefix_shift {n m : ℕ} (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (hLowCNF : lowCNF Ψ) (hLowP : lowSpectrum P) :
    ∀ (fuel : ℕ) (leu : List (List (Fin n)))
      (x : Fin n → Bool) (y : Fin m → Bool),
      prefixSatisfied Ψ y → serveEspectro2 y P = true →
      (∀ i, y (shiftFin4 h i) = x i) →
      let small := descerGenerico passoFiel φ S fuel (leu, x)
      let big := descerGenerico passoFiel
        (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
        fuel (liftRead h leu, y)
      big.1 = liftRead h small.1 ∧
        (∀ i, big.2 (shiftFin4 h i) = small.2 i) ∧
        prefixSatisfied Ψ big.2 ∧ serveEspectro2 big.2 P = true := by
  intro fuel
  induction fuel with
  | zero =>
      intro leu x y hSat hyP hxy
      exact ⟨rfl, hxy, hSat, hyP⟩
  | succ fuel ih =>
      intro leu x y hSat hyP hxy
      let smallPrev := descerGenerico passoFiel φ S fuel (leu, x)
      let bigPrev := descerGenerico passoFiel
        (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
        fuel (liftRead h leu, y)
      have hprev := ih leu x y hSat hyP hxy
      have hstep := passoFiel_prefix_shift h Ψ φ P S smallPrev.1
        smallPrev.2 bigPrev.2 hLowCNF hprev.2.2.1 hLowP hprev.2.2.2 hprev.2.1
      change
        (passoFiel (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
          bigPrev.1 bigPrev.2).1 =
            liftRead h (passoFiel φ S smallPrev.1 smallPrev.2).1 ∧
        (∀ i,
          (passoFiel (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
            bigPrev.1 bigPrev.2).2 (shiftFin4 h i) =
              (passoFiel φ S smallPrev.1 smallPrev.2).2 i) ∧
        prefixSatisfied Ψ
          (passoFiel (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
            bigPrev.1 bigPrev.2).2 ∧
        serveEspectro2
          (passoFiel (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
            bigPrev.1 bigPrev.2).2 P = true
      rw [hprev.1]
      exact hstep

#print axioms passoFiel_prefix_shift
#print axioms descerGenerico_prefix_shift

end TGLExt.BootstrapDescentShift
