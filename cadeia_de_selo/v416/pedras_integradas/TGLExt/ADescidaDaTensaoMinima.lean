import TGLExt.ATensaoMinima

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A descida da tensão mínima: a hipótese da queda ao posto, nomeada (a pedra da forma)

[do Kimi, 26/11/2026, R0 — a forma certa da completude, medida e nomeada]

## De onde vem — a descoberta da descida

A pedra 85 (a montagem do laço mínimo) tem a hipótese forte nomeada (`oMinimoPreservaALuz`): a
literal-da-luz tem custo do retorno zero. A medida a refutou na forma forte: no `φ₈` (construído
para testar a força), a literal-da-luz tem custo do retorno **1** — e o processo acha a luz mesmo
assim.

A medida em cinco casos mostrou a estrutura verdadeira: **o custo do poço desce monotonicamente até
o zero modular** — `[2,1,0]`, `[1,0]`, `[3,1,0]`. É o `IdentidadeVerbalNoTetelestai` da v415
operando: a queda do estado uniforme ao posto com a taxa β — a completude vem do transporte, que é
a cauda. A luz não está no mínimo de cada passo isolado; está no fim da queda.

## O que fica nesta pedra

A hipótese da descida, nomeada na forma exata: `oCustoDoPocoDecresce`. A completude por transporte
(a indução no custo do poço, não no fuel) fica para a pedra seguinte — a prova mora no solver GF(2):
o ponto ressurreto do espectro acrescentado serve a cláusula morta (o pivô registrado a satisfaz),
e a preservação das demais pela luz.

Sem sorry, sem axioma novo.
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
ressurreto do espectro acrescentado (o poço novo) é estritamente menor que o custo do poço. A forma
certa do «o mínimo preserva a luz»: a queda ao posto, o transporte com a cauda — a luz está no fim
da queda, não no mínimo de cada passo isolado. -/
abbrev oCustoDoPocoDecresce (n : ℕ) (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
    serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
    retornoUtil S l = true → condenadaNoCampo φ S l = false →
    literalDoRetornoMinimo φ S C = some l →
    custoCNF φ (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
      < custoCNF φ w

end TGLExt.ADescidaDaTensaoMinima
