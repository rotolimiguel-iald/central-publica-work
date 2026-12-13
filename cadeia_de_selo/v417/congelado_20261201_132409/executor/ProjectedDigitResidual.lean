import EchoResidualTM2
import ProjectedDigitBounds

set_option autoImplicit false
namespace GoalPNP.ProjectedDigitResidual

open Turing TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ATetelestaiNaTM2 (satisfazivel_iff_satcru)
open ProjectedDigitBounds

def shift (p : FormulaCrua) : FormulaCrua := p.map (List.map GuardedUnit.shift)
def reduce (p : FormulaCrua) : FormulaCrua := shift (EchoResidualTM2.reduce p)

private theorem shift_sat (p : FormulaCrua) : SATcru (shift p) ↔ SATcru p := by
  constructor
  · rintro ⟨x,h⟩
    refine ⟨fun i => x (i+1), ?_⟩
    intro c hc
    obtain ⟨l,hl,reads⟩ := h _ (List.mem_map.mpr ⟨c,hc,rfl⟩)
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hl
    exact ⟨j,hj,reads⟩
  · rintro ⟨x,h⟩
    refine ⟨fun i => x (i-1), ?_⟩
    intro c hc
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
    obtain ⟨j,hj,r⟩ := h a ha
    exact ⟨_, List.mem_map.mpr ⟨j,hj,rfl⟩, by simpa [GuardedUnit.shift] using r⟩

theorem preserves_bit (p : FormulaCrua) : decideSAT (reduce p) = decideSAT p := by
  refine Eq.trans ?_ (EchoResidualTM2.reduction_spec p).2.2.1
  apply Bool.eq_iff_iff.mpr
  simpa only [reduce, decideSAT, decide_eq_true_eq, satisfazivel_iff_satcru] using
    shift_sat (EchoResidualTM2.reduce p)

private theorem lower_zero (q : FormulaCrua) (nonempty : [] ∉ q) (b : Bool) :
    tally (lowerLit b) (shift q) = 0 := by
  have h : (shift q).countP (fun c => !(c.any (lowerLit b))) = 0 := by
    apply List.countP_eq_zero.mpr
    intro c hc
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
    cases a with
    | nil => exact (nonempty ha).elim
    | cons l ls => simp [List.any_cons,lowerLit,GuardedUnit.shift]
  simp [tally,h]

private theorem upper_positive (q : FormulaCrua) (unit : [(0,false)] ∈ q) (b : Bool) :
    0 < tally (upperLit b) (shift q) := by
  have h : 0 < (shift q).countP (fun c => !(c.any (upperLit b))) := by
    apply List.countP_pos_iff.mpr
    refine ⟨[(1,false)],List.mem_map.mpr ⟨[(0,false)],unit,rfl⟩,?_⟩
    rfl
  unfold tally
  omega

theorem always_defers (p : FormulaCrua) : sample (reduce p) = none := by
  obtain ⟨nonempty,unit,_,_⟩ := EchoResidualTM2.reduction_spec p
  have h₁ := upper_positive _ unit false
  have h₂ := upper_positive _ unit true
  have nz : ¬ min (tally (upperLit false) (reduce p)) (tally (upperLit true) (reduce p)) ≤ 0 := by
    dsimp [reduce]; omega
  simp only [sample,reduce,lower_zero _ nonempty,min_self,certify]
  change (if (4 : Fin 5) = CappedPeakReturn.digit _ then _ else _) = _
  have diff {k : ℕ} (h : ¬ k ≤ 0) : (4 : Fin 5) ≠ CappedPeakReturn.digit k := by
    simp only [CappedPeakReturn.digit,if_neg h]
    split_ifs <;> decide
  split
  · next h => exact (diff nz h).elim
  · rfl

private def extra : Simbolo → Option Simbolo
  | .litT | .litF => some .tick
  | _ => none

open Ordem011.PairRewrite (rewriteWord image)

private theorem ticks (i : ℕ) : rewriteWord id extra (List.replicate i .tick) =
    List.replicate i .tick := by
  induction i with
  | zero => rfl
  | succ i ih => simpa [rewriteWord,image,extra,List.replicate_succ] using congrArg (Simbolo.tick :: ·) ih

private theorem literal (l : ℕ × Bool) : rewriteWord id extra (codificaLiteral l) =
    codificaLiteral (GuardedUnit.shift l) := by
  rcases l with ⟨i,b⟩
  cases b <;> simp [rewriteWord,image,extra,GuardedUnit.shift,codificaLiteral,List.replicate_succ,
    show (List.replicate i Simbolo.tick).flatMap (image id extra) = _ from ticks i]

theorem encoded (p : FormulaCrua) :
    rewriteWord id extra (codificaSoFormula p) = codificaSoFormula (shift p) := by
  have clause (c : List (ℕ × Bool)) : rewriteWord id extra (codificaClausula c) =
      codificaClausula (c.map GuardedUnit.shift) := by
    have lits : (c.flatMap codificaLiteral).flatMap (image id extra) =
        (c.map GuardedUnit.shift).flatMap codificaLiteral := by
      induction c with
      | nil => rfl
      | cons l c ih =>
        simp [List.flatMap_append, show (codificaLiteral l).flatMap (image id extra) =
          codificaLiteral (GuardedUnit.shift l) from literal l, ih]
    simp [rewriteWord,codificaClausula,List.flatMap_append,lits,image,extra]
  have cls : (p.flatMap codificaClausula).flatMap (image id extra) = (shift p).flatMap codificaClausula := by
    induction p with
    | nil => rfl
    | cons c p ih =>
      simp [shift,List.flatMap_append, show (codificaClausula c).flatMap (image id extra) =
        codificaClausula (c.map GuardedUnit.shift) from clause c, shift] at ih ⊢
      exact ih
  simp [rewriteWord,codificaSoFormula,codificaEntrada,codificaBits,codificaFormula,List.flatMap_append,cls,image,extra]

noncomputable def shiftWriter :
    TM2ComputableInPolyTime codificaSoFormula codificaSoFormula shift where
  tm := Ordem011.PairRewrite.machine id extra
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 2
  outputsFun p := by
    change TM2OutputsInTime (Ordem011.PairRewrite.machine id extra) ((codificaSoFormula p).map id)
      (some ((codificaSoFormula (shift p)).map id)) _
    simp
    rw [← encoded]
    exact Ordem011.PairRewrite.outputs id extra _

abbrev Residual := {p : FormulaCrua // sample p = none}
def tape (p : Residual) := codificaSoFormula p.val
noncomputable def bit (p : Residual) := decideSAT p.val
def toResidual (p : FormulaCrua) : Residual := ⟨reduce p,always_defers p⟩

noncomputable def writer : TM2ComputableInPolyTime codificaSoFormula tape toResidual := by
  let w := Classical.choice (TM2Comp.TM2ComputableInPolyTime.comp_scratch EchoResidualTM2.reductionOnTape shiftWriter)
  exact { w with outputsFun := w.outputsFun }

theorem residual_reader_suffices (r : TM2ComputableInPolyTime tape codificaSaida bit) : AFronteira := by
  have bits : bit ∘ toResidual = decideSAT := funext preserves_bit
  unfold AFronteira
  rw [← bits]
  exact TM2Comp.TM2ComputableInPolyTime.comp_scratch writer r

end GoalPNP.ProjectedDigitResidual

#print axioms GoalPNP.ProjectedDigitResidual.preserves_bit
#print axioms GoalPNP.ProjectedDigitResidual.always_defers
#print axioms GoalPNP.ProjectedDigitResidual.encoded
#print axioms GoalPNP.ProjectedDigitResidual.shiftWriter
#print axioms GoalPNP.ProjectedDigitResidual.writer
#print axioms GoalPNP.ProjectedDigitResidual.residual_reader_suffices
