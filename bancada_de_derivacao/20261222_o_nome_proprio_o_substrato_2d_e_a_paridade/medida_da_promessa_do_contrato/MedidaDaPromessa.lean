import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.ADerivadaNoZeroELocal
import TGLExt.PonteCookLevin

/-! Medida de rascunho (gerência c1, fora do canal): quantas letras `paraCNF` dá a uma fórmula crua e
quantos Nomes ela conta, em fórmulas pequenas de um só Nome nas letras que usam. Decide se a promessa
`nomes (paraCNF f) ≤ 1` vale para alguma fórmula com Nome. -/

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.PonteCookLevin TGLExt.ADerivadaNoZeroELocal

-- uma cláusula, uma letra afirmada: um só Nome na letra que a fórmula usa
#eval nomesDaFita [[(0, true)]]
#eval nomes (paraCNF [[(0, true)]])
-- duas cláusulas de uma letra: um só Nome nas duas letras que a fórmula usa
#eval nomesDaFita [[(0, true)], [(1, false)]]
#eval nomes (paraCNF [[(0, true)], [(1, false)]])
-- sem Nome: a letra afirmada e negada
#eval nomesDaFita [[(0, true)], [(0, false)]]
#eval nomes (paraCNF [[(0, true)], [(0, false)]])
-- a fórmula vazia
#eval nomesDaFita []
#eval nomes (paraCNF [])
