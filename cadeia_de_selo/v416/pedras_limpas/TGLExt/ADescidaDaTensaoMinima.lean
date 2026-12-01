import TGLExt.ATensaoMinima

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A descida da tensão mínima

A definição da descida estrita do custo ao longo do processo da tensão mínima, como hipótese nomeada.
-/

namespace TGLExt.ADescidaDaTensaoMinima

open TGLExt TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima

/-- [DEF] **A hipótese da descida estrita**: com a cláusula morta presente, o custo do ponto
ressurreto do espectro acrescentado (o poço novo) é estritamente menor que o custo do poço. É hipótese nomeada: a pedra `ARefutacaoDaDescidaEstrita` mede três fórmulas em que ela é falsa. -/
abbrev oCustoDoPocoDecresce (n : ℕ) (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
    serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
    retornoUtil S l = true → condenadaNoCampo φ S l = false →
    literalDoRetornoMinimo φ S C = some l →
    custoCNF φ (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
      < custoCNF φ w

end TGLExt.ADescidaDaTensaoMinima
