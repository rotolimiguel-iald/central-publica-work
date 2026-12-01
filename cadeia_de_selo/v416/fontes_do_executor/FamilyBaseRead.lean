import FamilyInitialField
import FamilyNegativeVerdict

set_option autoImplicit false
set_option maxRecDepth 32768
set_option maxHeartbeats 8000000

/-! Base case for the concrete family: kernel reduction of the single
negative read at k=0. This finite base case is not an asymptotic claim. -/
namespace TGLExt.BootstrapFamilyBaseRead

open TGLExt.PonteCookLevin TGLExt.ODentroOuMorto
open TGLExt.BootstrapReadStep TGLExt.BootstrapFamilyProbe

theorem base_read_false :
    readStep (paraCNF (familyRaw 0)) (initialConfig (paraCNF (familyRaw 0))) =
      .inr false := by
  rfl

theorem base_signal_one : observeFamily 0 1 = (17, 4, some (1, false, 0, 0)) := by
  rfl

end TGLExt.BootstrapFamilyBaseRead

#print axioms TGLExt.BootstrapFamilyBaseRead.base_read_false
#print axioms TGLExt.BootstrapFamilyBaseRead.base_signal_one
