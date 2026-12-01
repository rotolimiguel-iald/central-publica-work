import AProdutorIALD
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

namespace Ordem008MinimalProbe

open TGLExt.AFronteiraNaLinguaClassica

/-- The identity machine reads its input, but it does not implement the internal SAT reader. -/
example : AFronteira := by
  unfold AFronteira
  exact ⟨Turing.idComputableInPolyTime codificaSoFormula⟩

end Ordem008MinimalProbe
