import TGLExt.Verbo418.VerboClock
import TGLExt.Verbo418.Margin
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ODecisorExaustivo
open Basin418

theorem tape_length (f : Formula) : lengthIn f = (f.flatMap codificaClausula).length + 2 := by
  simp [lengthIn,codificaSoFormula,codificaEntrada,codificaFormula,codificaBits]

theorem in_bounds (f : Formula) : ∀ C ∈ f, ∀ l ∈ C, l.1 < lengthIn f := by
  intro C h l hl
  rw [tape_length]
  exact lt_of_lt_of_le (cl_no_comp f C h l hl) (by omega)

def convertLit (f : Formula) (p : ℕ × Bool) : Literal (lengthIn f) :=
  ⟨⟨p.1 % lengthIn f, Nat.mod_lt _ (by rw [tape_length]; omega)⟩,p.2⟩

def typed (f : Formula) : CNF (lengthIn f) := f.map (List.map (convertLit f))

theorem tape_roundtrip (f : Formula) : aFormulaNaFita (typed f) = f := by
  unfold aFormulaNaFita typed
  rw [List.map_map]
  refine (List.map_congr_left (g := id) ?_).trans (List.map_id f)
  intro C hC
  simp only [Function.comp_apply, List.map_map, id_eq]
  refine (List.map_congr_left (g := id) ?_).trans (List.map_id C)
  intro p hp
  simp [convertLit,Nat.mod_eq_of_lt (in_bounds f C hC p hp)]

theorem tape_sat (f : Formula) : satisfazivel f ↔ SAT (typed f) := by
  rw [sat_e_existir_custo_zero]
  constructor
  · intro h
    obtain ⟨w,hw,hv⟩ := completa f (lengthIn f) (in_bounds f) h
    let x : Fin (lengthIn f) → Bool := fun i => w.get ⟨i.val,by rw [hw]; exact i.isLt⟩
    have same : aAtribuicaoNaFita x = w := by
      apply List.ext_getElem
      · simp [aAtribuicaoNaFita,hw]
      · intro i ha hb
        simp [aAtribuicaoNaFita,x]
    refine ⟨x,?_⟩
    have e := a_verificacao_na_fita_e_a_da_casa (typed f) x
    rw [tape_roundtrip,same,hv] at e
    exact of_decide_eq_true e.symm
  · rintro ⟨x,h⟩
    refine ⟨aAtribuicaoNaFita x,?_⟩
    have e := a_verificacao_na_fita_e_a_da_casa (typed f) x
    rw [tape_roundtrip,h] at e
    exact e

def bitOfEighths (d : Formula → ℕ) (f : Formula) := decide (6 ≤ d f)

theorem correct_digit (f : Formula) (d : Formula → ℕ)
    (precision : |(d f:ℝ)/8 - ratio (typed f)| ≤ 1/5) :
    bitOfEighths d f = decideSAT f := by
  have ht := (tape_sat f).trans (constant_margin (typed f) ((d f:ℝ)/8) precision)
  have cut : 7/10 < (d f:ℝ)/8 ↔ 6 ≤ d f := by
    constructor
    · intro h
      by_contra! hn
      have h5 : (d f:ℝ) ≤ 5 := by exact_mod_cast (show d f ≤ 5 by omega)
      linarith
    · intro h
      have h6 : (6:ℝ) ≤ d f := by exact_mod_cast h
      linarith
  apply Bool.eq_iff_iff.mpr
  simp only [bitOfEighths,decideSAT,decide_eq_true_eq]
  exact (ht.trans cut).symm

theorem output_from_response (d : Formula → ℕ)
    (precision : ∀ f, |(d f:ℝ)/8 - ratio (typed f)| ≤ 1/5) :
    bitOfEighths d = decideSAT :=
  funext fun f => correct_digit f d (precision f)

end Verbo418

#print axioms Verbo418.tape_length
#print axioms Verbo418.in_bounds
#print axioms Verbo418.tape_roundtrip
#print axioms Verbo418.tape_sat
#print axioms Verbo418.correct_digit
#print axioms Verbo418.output_from_response
