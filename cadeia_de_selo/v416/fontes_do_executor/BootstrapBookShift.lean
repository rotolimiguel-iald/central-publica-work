import BootstrapLowPrefixShift
import FamilyContextSeparation

set_option autoImplicit false

/-!
Exact transport of the implemented book key under disjoint coordinate padding.
The prefix is shared on both sides of the comparison. This is not a claim that
different prefixes have the same key or that the book has polynomial size.
-/

namespace TGLExt.BootstrapBookShift

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapPivotShift
open TGLExt.BootstrapSolverShift TGLExt.BootstrapLowPrefixShift

variable {n m : ℕ}

theorem conteudoDe_append (P Q : Espectro2 m) (j : Fin m) :
    conteudoDe (P ++ Q) j = (conteudoDe P j).or (conteudoDe Q j) := by
  simp [conteudoDe, List.find?_append, Option.map_or]

theorem conteudoDe_low_shift (h : n + 4 ≤ m) (P : Espectro2 m)
    (hP : lowSpectrum P) (i : Fin n) :
    conteudoDe P (shiftFin4 h i) = none := by
  apply TGLExt.BootstrapFamilyContext.conteudoDe_none_of_avoids
  intro e he
  exact hP e he _ (by simp)

theorem conteudoDe_lift (h : n + 4 ≤ m) (S : Espectro2 n) (i : Fin n) :
    conteudoDe (liftSpectrum h S) (shiftFin4 h i) = conteudoDe S i := by
  simp [conteudoDe, liftSpectrum, List.find?_map, Function.comp_def]

theorem conteudoDe_lift_outside (h : n + 4 ≤ m) (S : Espectro2 n)
    (j : Fin m) (hj : j.val < 4 ∨ n + 4 ≤ j.val) :
    conteudoDe (liftSpectrum h S) j = none := by
  apply TGLExt.BootstrapFamilyContext.conteudoDe_none_of_avoids
  intro e he
  obtain ⟨p, hp, rfl⟩ := List.mem_map.mp he
  exact liftMask_outside h p.1 j hj

theorem conteudoDe_lowPrefix_lift (h : n + 4 ≤ m) (P : Espectro2 m)
    (S : Espectro2 n) (hP : lowSpectrum P) (i : Fin n) :
    conteudoDe (P ++ liftSpectrum h S) (shiftFin4 h i) = conteudoDe S i := by
  rw [conteudoDe_append, conteudoDe_low_shift h P hP i, conteudoDe_lift]
  rfl

theorem conteudoDe_lowPrefix_outside (h : n + 4 ≤ m) (P : Espectro2 m)
    (S : Espectro2 n) (j : Fin m) (hj : j.val < 4 ∨ n + 4 ≤ j.val) :
    conteudoDe (P ++ liftSpectrum h S) j = conteudoDe P j := by
  rw [conteudoDe_append, conteudoDe_lift_outside h S j hj]
  simp

theorem mesmoPonto_lowPrefix_lift (h : n + 4 ≤ m) (P : Espectro2 m)
    (S T : Espectro2 n) (hP : lowSpectrum P) :
    mesmoPonto (P ++ liftSpectrum h S) (P ++ liftSpectrum h T) =
      mesmoPonto S T := by
  rw [Bool.eq_iff_iff, mesmoPonto_sse, mesmoPonto_sse]
  constructor
  · intro heq i
    have hi := heq (shiftFin4 h i)
    simpa only [conteudoDe_lowPrefix_lift h P _ hP] using hi
  · intro heq j
    by_cases hj : 4 ≤ j.val ∧ j.val < n + 4
    · let i : Fin n := ⟨j.val - 4, by omega⟩
      have hji : j = shiftFin4 h i := by
        apply Fin.ext
        simp only [shiftFin4_val, i]
        omega
      rw [hji, conteudoDe_lowPrefix_lift h P S hP,
        conteudoDe_lowPrefix_lift h P T hP]
      exact heq i
    · have hout : j.val < 4 ∨ n + 4 ≤ j.val := by omega
      rw [conteudoDe_lowPrefix_outside h P S j hout,
        conteudoDe_lowPrefix_outside h P T j hout]

theorem mesmaLiteral_shift (h : n + 4 ≤ m) (l r : Literal n) :
    mesmaLiteral (shiftLiteral4 h l) (shiftLiteral4 h r) = mesmaLiteral l r := by
  have hv : shiftFin4 h l.var = shiftFin4 h r.var ↔ l.var = r.var :=
    (shiftFin4_injective h).eq_iff
  have hvb : (shiftFin4 h l.var == shiftFin4 h r.var) = (l.var == r.var) := by
    rw [Bool.eq_iff_iff]
    simp only [beq_iff_eq, hv]
  simp only [mesmaLiteral, shiftLiteral4, hvb]

def liftRecord (h : n + 4 ≤ m) (P : Espectro2 m)
    (r : Espectro2 n × Literal n) : Espectro2 m × Literal m :=
  (P ++ liftSpectrum h r.1, shiftLiteral4 h r.2)

def liftBook (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 n × Literal n)) : List (Espectro2 m × Literal m) :=
  B.map (liftRecord h P)

theorem tentadaNoPonto_liftBook (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 n × Literal n)) (S : Espectro2 n) (l : Literal n)
    (hP : lowSpectrum P) :
    tentadaNoPonto (liftBook h P B) (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      tentadaNoPonto B S l := by
  simp [tentadaNoPonto, liftBook, liftRecord, List.any_map, Function.comp_def,
    mesmoPonto_lowPrefix_lift h P _ _ hP, mesmaLiteral_shift]

theorem tentadaNoPonto_append_irrelevant (B irrelevant : List (Espectro2 m × Literal m))
    (S : Espectro2 m) (l : Literal m)
    (h : ∀ r ∈ irrelevant, (mesmoPonto r.1 S && mesmaLiteral r.2 l) = false) :
    tentadaNoPonto (B ++ irrelevant) S l = tentadaNoPonto B S l := by
  have hn : irrelevant.any (fun r => mesmoPonto r.1 S && mesmaLiteral r.2 l) = false :=
    List.any_eq_false.mpr (by
      intro r hr
      rw [h r hr]
      simp)
  simp [tentadaNoPonto, List.any_append, hn]

#print axioms conteudoDe_lowPrefix_lift
#print axioms mesmoPonto_lowPrefix_lift
#print axioms tentadaNoPonto_liftBook
#print axioms tentadaNoPonto_append_irrelevant

end TGLExt.BootstrapBookShift
