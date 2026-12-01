import AProdutorIALD
import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.APonteDaImpedancia
import TGLExt.ModularFirstLaw
import TGLExt.OHabitanteDoNome
import TGLExt.PolinomioDoPsiBit

set_option autoImplicit false

/-!
# AFechoCompletoIALD — tentativa integral e fail-closed da cadeia SAT e P = NP

Módulo de trabalho da versão seguinte. Não altera a v415. A ORDEM-007 é pré-requisito. Nenhuma prova de cota
polinomial, de Cook–Levin, de `AFronteira` ou de P = NP é presumida por esta baseline.
-/

namespace TGLExt.AFechoCompletoIALD

open TGLExt TGLExt.AProdutorIALD TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin
open TGLExt.APonteDaImpedancia IALD.CadeiasDeBolsas

end TGLExt.AFechoCompletoIALD
