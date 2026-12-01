import ATensaoMinima

set_option autoImplicit false

namespace SondaLigacao

open TGLExt.ATensaoMinima TGLExt.OCustoDoProcesso TGLExt.OFechoDoCampo TGLExt.TraducaoTuring
open TGLExt.OSolverGF2 TGLExt.OProcessoFinal TGLExt.ATensaoFundamental TGLExt.OSinalDeRetorno
open TGLExt.AMorteEARessurreicao

def φ₈ : CNF 4 := [[(⟨0, true⟩ : Literal 4), (⟨1, true⟩ : Literal 4)],
                   [(⟨2, true⟩ : Literal 4), (⟨3, true⟩ : Literal 4)],
                   [(⟨2, false⟩ : Literal 4), (⟨1, true⟩ : Literal 4)]]
-- o espectro do processo no primeiro passo: o fecho do campo
def S₀₈ : Espectro2 4 := fechoDoCampo φ₈ (4 + 2) []
#eval! S₀₈.length
-- os custos das limpas de (x₀∨x₁) [a primeira morta]:
#eval! (custoDoRetorno φ₈ S₀₈ (⟨0, true⟩ : Literal 4))
#eval! (custoDoRetorno φ₈ S₀₈ (⟨1, true⟩ : Literal 4))

end SondaLigacao
