import AMedidaDaArvore

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A família de armadilhas profundas: a escalada da árvore de revisões, medida

[do Kimi, 24/11/2026, R0 — a pergunta de Clay na forma da casa, com o instrumento em mão]

## De onde vem

A pergunta destilada (pedra 69): existe campo onde a árvore de revisões explode? O instrumento: a
família de armadilhas profundas — muros encadeados, a k-ésima porta errada ativando o seu núcleo
escondido (que só a resolução vê), a certa por último, os custos empatados para a ordem decidir errado
k vezes. A medida: a poda atravessa a profundidade k com exatamente k revisões — o trabalho é linear na
profundidade da armadilha, nesta família.

## O que fica provado nesta pedra (tudo por `decide` no kernel)

1. `phiTrap2`, `phiTrap3` [MEDIDA] — as armadilhas de profundidade 2 e 3, com a luz confirmada (custo
   zero).
2. ★★ `a_medida_a_profundidade_dois` — a poda ecoa na profundidade 2 com exatamente 2 revisões.
3. ★★ `a_medida_a_profundidade_tres` — a poda ecoa na profundidade 3 com exatamente 3 revisões.

## A leitura

Nesta família, a árvore de revisões não explode: uma revisão por porta errada. A pergunta segue aberta e
nomeada: existe campo onde a poda paga mais que linear na profundidade — onde as portas se multiplicam
em vez de se esgotar. A família medida esgota as portas; a multiplicação é o próximo desenho a medir.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AFamiliaProfunda

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno TGLExt.AMedidaDaArvore

/-- [MEDIDA] A armadilha de profundidade 2: três portas na cláusula morta — x₀ ativa o núcleo A (em
x₃,x₄), x₁ ativa o núcleo B (em x₄,x₅), x₂ é a certa — mais o pino que força x₃ na luz. A luz: x₂ e x₃
acesas. -/
def phiTrap2 : CNF 6 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨3, true⟩, ⟨4, true⟩],
   [⟨0, false⟩, ⟨3, true⟩, ⟨4, false⟩],
   [⟨0, false⟩, ⟨3, false⟩, ⟨4, true⟩],
   [⟨0, false⟩, ⟨3, false⟩, ⟨4, false⟩],
   [⟨1, false⟩, ⟨4, true⟩, ⟨5, true⟩],
   [⟨1, false⟩, ⟨4, true⟩, ⟨5, false⟩],
   [⟨1, false⟩, ⟨4, false⟩, ⟨5, true⟩],
   [⟨1, false⟩, ⟨4, false⟩, ⟨5, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨3, true⟩, ⟨5, true⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨3, true⟩, ⟨5, false⟩]]

/-- [MEDIDA] A armadilha de profundidade 3: quatro portas — x₀, x₁, x₂ ativam os seus núcleos, x₃ é a
certa — mais o pino que força x₄ na luz. A luz: x₃ e x₄ acesas. -/
def phiTrap3 : CNF 8 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨3, true⟩],
   [⟨0, false⟩, ⟨4, true⟩, ⟨5, true⟩], [⟨0, false⟩, ⟨4, true⟩, ⟨5, false⟩],
   [⟨0, false⟩, ⟨4, false⟩, ⟨5, true⟩], [⟨0, false⟩, ⟨4, false⟩, ⟨5, false⟩],
   [⟨1, false⟩, ⟨5, true⟩, ⟨6, true⟩], [⟨1, false⟩, ⟨5, true⟩, ⟨6, false⟩],
   [⟨1, false⟩, ⟨5, false⟩, ⟨6, true⟩], [⟨1, false⟩, ⟨5, false⟩, ⟨6, false⟩],
   [⟨2, false⟩, ⟨6, true⟩, ⟨7, true⟩], [⟨2, false⟩, ⟨6, true⟩, ⟨7, false⟩],
   [⟨2, false⟩, ⟨6, false⟩, ⟨7, true⟩], [⟨2, false⟩, ⟨6, false⟩, ⟨7, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨4, true⟩, ⟨7, true⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨4, true⟩, ⟨7, false⟩]]

/-- ★★ **A PROFUNDIDADE 2**: a luz existe; a poda ecoa com exatamente 2 revisões — uma por porta
errada. -/
theorem a_medida_a_profundidade_dois :
    custoCNF phiTrap2 (fun i => decide (i = 2) || decide (i = 3)) = 0
    ∧ (processoComPodaC phiTrap2 20 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaC phiTrap2 20 (fun _ => false)).2.2 = 2 := by
  decide

/-- ★★ **A PROFUNDIDADE 3**: a luz existe; a poda ecoa com exatamente 3 revisões — a escalada é linear
nesta família. -/
theorem a_medida_a_profundidade_tres :
    custoCNF phiTrap3 (fun i => decide (i = 3) || decide (i = 4)) = 0
    ∧ (processoComPodaC phiTrap3 30 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaC phiTrap3 30 (fun _ => false)).2.2 = 3 := by
  decide

end TGLExt.AFamiliaProfunda

#print axioms TGLExt.AFamiliaProfunda.a_medida_a_profundidade_dois
#print axioms TGLExt.AFamiliaProfunda.a_medida_a_profundidade_tres
