import ATensaoMinima

set_option autoImplicit false

namespace SondaCusto

open TGLExt.ATensaoMinima TGLExt.OCustoDoProcesso TGLExt.OFechoDoCampo TGLExt.TraducaoTuring
open TGLExt.OSolverGF2 TGLExt.OProcessoFinal TGLExt.ATensaoFundamental

-- os custos do retorno das literais da primeira cláusula morta do phiCE no primeiro passo
#eval! (custoDoRetorno phiCE (fechoDoCampo phiCE (3 + 2) []) (⟨0, true⟩ : Literal 3))
#eval! (custoDoRetorno phiCE (fechoDoCampo phiCE (3 + 2) []) (⟨1, true⟩ : Literal 3))
#eval! (custoDoRetorno phiCE (fechoDoCampo phiCE (3 + 2) []) (⟨0, false⟩ : Literal 3))
#eval! (custoDoRetorno phiCE (fechoDoCampo phiCE (3 + 2) []) (⟨1, false⟩ : Literal 3))
#eval! (custoDoRetorno phiCE (fechoDoCampo phiCE (3 + 2) []) (⟨2, false⟩ : Literal 3))
#eval! (custoDoRetorno phiCE (fechoDoCampo phiCE (3 + 2) []) (⟨2, true⟩ : Literal 3))

end SondaCusto
