import TGLExt.Existencia418.Tape
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false
namespace Exist418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

theorem on_pr (f : Formula) : answer f = true ↔ satisfazivel f := finite_iff f

theorem bit_on_pr (f : Formula) : answer f = decideSAT f := by
  apply Bool.eq_iff_iff.mpr
  rw [on_pr]
  simp [decideSAT]

theorem encoding_size (f : Formula) :
    (codificaSoFormula f).length = unary f + 2 := by
  have hl (c : Clause) :
      (c.flatMap codificaLiteral).length = (c.map (fun p => p.1+1)).sum := by
    induction c with
    | nil => rfl
    | cons p c ih =>
      rw [List.flatMap_cons,List.length_append,ih,List.map_cons,List.sum_cons]
      simp [codificaLiteral]
  have hm : (f.flatMap codificaClausula).length = unary f := by
    induction f with
    | nil => rfl
    | cons c f ih =>
      rw [List.flatMap_cons,List.length_append,ih,unary_cons]
      simp [codificaClausula,hl,Nat.add_comm]
  simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits, hm]

end Exist418

#print axioms Exist418.on_pr
#print axioms Exist418.bit_on_pr
#print axioms Exist418.encoding_size
