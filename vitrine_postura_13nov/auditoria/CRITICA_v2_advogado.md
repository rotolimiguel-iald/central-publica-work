# Crítica do rascunho v2 — advogado (24 pontos)

RESUMO: O v2 cumpre a ordem no essencial: o termo abre o painel, a lei e os números vêm antes das marcas, «below 5» saiu e o resultado deixou de ser dito três vezes. Os números conferem com o registro. Seis pontos graves: (1) as linhas 10–13 do topo (Fase 9 V2 e a frase antiga do 5σ) não têm candidato e, se ficarem, o topo segue meio cético; (2) a linha das Cefeidas perdeu o «abaixo de 5» mas não diz o que é, e o registro tem a defesa (um parâmetro livre a mais, esperada em 4,51, a 0,54 desvio do primário); (3) o parágrafo da emenda para no «não cego», sem a razão pré-registrada de ela não escolher o resultado; (4) «autoevidente» está sem o número da prova (5,76σ na calculadora); (5) o estatuto afirma o elo fechado sem «sob o modelo de erros publicado»; (6) o vocabulário novo não dispara a F67: o conferidor dá LIMPO a um post sem a linha das Cefeidas. O X tem 483 (EN) e 469 (PT) caracteres, não traz o caminho das ressalvas, e no PT o corte da linha do tempo cai logo depois de 6,11σ. As minhas redações passaram no conferidor e custam 2.203 bytes sobre o v2; o README tem teto de 40.960.

## A01 [AINDA_CETICO/alta] TOPO: README_FASE9_V2 e README_PRIMORDIAL_5SIGMA (linhas 10–13; sem candidato no v2)
  trecho: β_TGL was read in nature above 5σ in one channel, under the published error model: 6.11σ against the null; beside it, free Cepheids give 4.38σ, below 5; validity, not creditation; a retrodiction without fit; the test is not blind.
  fonte: espelho/README.md:10-13; tools/custodia_g1/readme_pinado.py, b_primordial_h0dn (painel + fase9_v2 + primordial_5sigma); auditoria/AUDITORIA_RC.md:135 e AUDITORIA_RP.md:128 (já pediam o corte)
  por quê: O v2 não diz o destino das linhas 10–11 e 13, e o gerador monta o topo com as três peças. Se elas ficarem, entre o painel novo e o estatuto novo continuam «below 5», «below the 5σ step» e a cauda de ressalvas: o topo segue meio cético, com as Cefeidas como teto e o resultado dito duas vezes em tons opostos.
  sugestão: Linha 13: «PROVED = validity in the kernel; CONFIRMED is accreditation, the one refused word, and it belongs to the academy; what nature answered in the Hubble ratio is the result above.» As linhas 10–11 descem inteiras, sem mudar uma letra, para junto da tabela dos ritos: a linha 54 não traz o 4,44, e o número não pode sumir do README.

## A02 [CEFEIDAS_COMO_CONTRAPESO/alta] PAINEL_EN · PAINEL_PT (a linha das Cefeidas livres)
  trecho: Beside it, with free Cepheids: **4.38σ** from ratio 1 and −0.81σ from the law; the law holds in both lines.
  fonte: values.cefeidas_livres.rotulo («LINHA AO LADO, NAO E VEREDITO»); values.esperado_pelos_agregados[1] (4,51 esperado; 23 %); values.coerencia.cefeidas_livres_vs_primario.z_dif (−0,54); codigo/estimator_v411.py:36 (uma coluna a mais no desenho)
  por quê: Tirar o «below 5» foi certo, mas a linha não diz o que é, e nela só o 4.38σ vai em negrito, como par do 6.11σ. O leitor de fora lê «com outro modelo cai para 4,38». O registro tem a defesa e o painel não a usa: linha ao lado e não veredito, esperada em 4,51 antes da abertura, a 0,54 desvio da estimativa do primário.
  sugestão: «Beside it, the free Cepheids line, which adds one free parameter to the published model (4.51σ expected before the opening), reads 4.38σ from ratio 1 and −0.81σ from the law: within 1σ of the law in both lines.» Negrito nos dois números ou em nenhum. PT: «…que acrescenta um parâmetro livre ao modelo publicado (4,51σ esperados antes da abertura)…».

## A03 [AINDA_CETICO/alta] SECAO_DO_TESTE_EN (o parágrafo da emenda)
  trecho: by the old rule the outcome would have been branch 1, inconclusive. Branches 2 to 6 are those of v410. That is why the test is declared not blind.
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:36 («Por que a emenda não escolhe o resultado»; «Nenhum peso, desvio ou limiar é tocado.») e :46 (o vetor montado em 09/11)
  por quê: O parágrafo conta a emenda e para no «not blind»: o método sai como defeito. Falta a razão, publicada antes da abertura, de a emenda não escolher o resultado: a componente que a regra antiga recusava tem peso zero nos pesos da própria colaboração, congelados em 06/11. Não é defesa nova, é o texto do pré-registro.
  sugestão: Abrir com «On 11 Nov one rule was amended, and that is why the test is declared not blind.» e fechar com «No weight, deviation or threshold was touched: the component the old rule refused has zero weight in the collaboration’s own weights, frozen on 6 Nov, before the vector was assembled. Branches 2 to 6 are those of v410.»

## A04 [FALTA/alta] SECAO_DO_TESTE_EN · PAINEL_EN (a prova de «autoevidente»)
  trecho: The two cover numbers are public, and with them any reader can redo the sum on a calculator; no number is new: what is new is that the law, with no parameter, gives them.
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:85 («qualquer leitor faz a conta: 5,76 contra o nulo e −0,90 contra K») e :48 (68,531 ± 0,301); values.esperado_pelos_agregados[0]
  por quê: É a prova da palavra «autoevidente» e falta o número dela. Quem faz a conta com os dois agregados acha 5,76σ, não 6,11σ, e o texto não dá o erro do fundo (± 0,30), sem o qual a conta não fecha. «cover numbers» não é inglês e «gives them» diz que a lei dá os dois números. No topo a prova é só uma promessa.
  sugestão: «The two numbers the sum needs are public: the local one the collaboration publishes (73.50 ± 0.81) and the background one (68.53 ± 0.30). With them a pocket calculator gives 5.76σ from ratio 1. No number is new: what the page puts forward is the law that takes the background number to the local one with no fitted parameter.»

## A05 [EXCEDE/alta] ESTATUTO_TOPO
  trecho: The one link that was pending, β_TGL in nature at 5σ, is closed at this sensitivity by the result above.
  fonte: cabeca_do_teste (…CLOSED_AT_THIS_SENSITIVITY__UNDER_THE_PUBLISHED_MODEL…); p2_ao_lado_da_v387.rotulo (…IN_ONE_CHANNEL_UNDER_THE_PUBLISHED_MODEL…)
  por quê: Na cabeça selada e no rótulo P2, «fechado a esta sensibilidade» vem colado a «sob o modelo publicado» e a «num canal». O candidato corta os dois. Como ponteiro sem número a frase dispensa as outras marcas, mas não pode dizer mais que a cabeça de onde saiu: é a frase mais afirmativa do topo e a única sem esse lastro.
  sugestão: «The one link that was pending, β_TGL in nature at 5σ, is closed at this sensitivity in the Hubble ratio, under the published error model, by the result above, read there with both lines.» PT: «…está fechado a esta sensibilidade na razão de Hubble, sob o modelo de erros publicado, pelo resultado acima, lido ali com as duas linhas».

## A06 [REGRA/alta] o conferidor sobre X_TEXTO_EN · X_TEXTO_PT · SECAO_DO_TESTE_EN · ESTATUTO_TOPO · APOIOS_FECHO
  trecho: 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law, under the published error model; with free Cepheids, 4.38σ and −0.81σ.
  fonte: tools/custodia_g1/h0dn.py:107 (_GATILHO); saída do conferidor: «gatilho F67: 0» em 5 dos 8 candidatos
  por quê: O vocabulário novo («σ from ratio 1», «σ da razão 1», «closed at this sensitivity») não dispara a F67. Controle meu, em pasta temporária: o X sem a linha das Cefeidas, sem o modelo publicado, sem retrodição e sem «not blind» saiu LIMPO. Nesses cinco blocos o LIMPO não confere a régua que fica.
  sugestão: Na regra proposta (G1 e v412), o gatilho passa a casar também o Z do primário arredondado, lido do registro (6.11σ e 6,11σ), «σ from ratio 1», «σ da razão 1», «closed at this sensitivity», «fechado a esta sensibilidade» e «branch 4». Controle negativo novo: o X_TEXTO sem a linha das Cefeidas tem de reprovar.

## M07 [REGRA/media] SECAO_DO_TESTE_EN (o que foi testado)
  trecho: Six pre-registered branches, FALSIFIED among them; the data fell in the branch that reads the 5σ.
  fonte: verdict (…BRANCH_4__BESIDE_FREE_CEPHEIDS_BELOW_5SIGMA__BRANCH_6…); ressalvas_da_gerencia[0]
  por quê: Não foi «the data» que caiu num ramo: o primário caiu no 4 e a linha ao lado no 6, e o veredito selado traz os dois. Dizer só o primeiro é o primário sem a linha das Cefeidas no mesmo item. A seção inteira não cita as Cefeidas livres, e é nela que cabe a defesa que a ordem pede: o que a linha é e por que não refuta.
  sugestão: Fechar o parágrafo com «Six pre-registered branches, FALSIFIED among them; the outcome, with both lines, is the panel at the top.» e abrir um parágrafo próprio, «**The line beside it.**», só com o que o registro diz dela (texto pronto no campo extra, item C).

## M08 [FRAGIL/media] SECAO_DO_TESTE_EN (a regra antiga)
  trecho: On 11 Nov one rule was amended: branch 1 used to refuse a vector outside the support of the published error model, which the collaboration solves by pseudo-inverse
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:20 (a tabela da emenda); values.a_emenda_as_claras.a (so_covariancia_aberta também dá o ramo 1)
  por quê: O ramo (1) antigo tinha duas cláusulas: a covariância física não fechada pelas fontes OU o vetor fora do suporte. O registro mostra que cada uma, sozinha, dava o ramo 1. O candidato conta só a segunda. Quem abrir o pré-registro acha a metade que a página calou, e a omissão vira argumento contra.
  sugestão: «Branch 1 used to return inconclusive when the physical covariance was not closed by the sources or when the vector had a component outside the support of the published covariance. The published vector has one, by construction of what the collaboration published, and the collaboration solves it by pseudo-inverse.»

## M09 [ERRO_DE_FATO/media] SECAO_DO_TESTE_EN (o lado local)
  trecho: Local side: the H0 Distance Network (arXiv:2510.23823), as its authors publish it
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:50 («O publicado, com os 13 calibradores extras fora: 242 linhas, posto 170»); decisoes.D159
  por quê: Os dados e a covariância entram como publicados, mas o desenho primário não é a rede «as its authors publish it»: são 242 das 255 linhas, sem os 13 calibradores extras, e o painel do mesmo README diz isso. A seção desmente o painel onde o físico olha primeiro, e a ordem pediu para tirar o que está contraditório.
  sugestão: «Local side: the H0 Distance Network (arXiv:2510.23823), with its public data, its covariance and the weights of its own solution, the 13 extra calibrators left out by the pre-registered design; background: BG1 (Planck compressed and DESI DR2, no supernovae).»

## M10 [FALTA/media] PAINEL_EN · PAINEL_PT (o nome do problema e a origem do fundo)
  trecho: takes the background Hubble constant (68.53 km/s/Mpc) to **74.27** for the local one
  fonte: limites[1] («o Z contra o nulo mede a tensão de Hubble…; o que é próprio da lei K é o tamanho do desvio sem parâmetro livre»); EMENDA_E_PRE_REGISTRO_V411.md:48
  por quê: O topo não diz o nome do problema público cujo tamanho a lei dá, a tensão de Hubble, nem de onde vem o 68,53. Sem isso o jornalista e a IA não situam o resultado, e a comparação com Mercúrio fica sem a anomalia do outro lado. O registro autoriza dizer o tamanho; o mecanismo segue conjectura.
  sugestão: «…the Hubble constant of the cosmic background (68.53 km/s/Mpc; Planck and DESI DR2)…» e, depois do 73.74: «The gap between background and local is the Hubble tension; the law gives its size, with no fitted parameter.» PT: «A distância entre o fundo e a medida local é a tensão de Hubble; a lei dá o tamanho dela, sem parâmetro ajustado.» O mecanismo fica fora.

## M11 [FRAGIL/media] PAINEL_EN · PAINEL_PT
  trecho: From one number, β = α√e, with no fitted parameter, the law K = E(z*)^(2β/3)
  fonte: lei.parametros_do_fundo_de («frozen_Omega_m, frozen_Omega_r e z_star do BG1 embutido»); scope
  por quê: A fórmula que vem logo depois tem E(z*), que pede z*, Ω_m e Ω_r do fundo congelado. «From one number» diz mais do que a conta, e o físico que vê a fórmula desconta a frase inteira. O que o registro sustenta é uma só constante da teoria e zero parâmetro livre.
  sugestão: «With one constant of its own, β = α√e, and no fitted parameter, the law…» PT: «Com uma só constante própria, β = α√e, e nenhum parâmetro ajustado, a lei…». O X já está certo neste ponto («from β = α√e, with no fitted parameter»).

## M12 [EXCEDE/media] PAINEL_EN · PAINEL_PT
  trecho: the law holds in both lines
  fonte: values.cefeidas_livres.cabeca (NOT_DISCRIMINATED_FROM_LCDM_AT_AVAILABLE_SENSITIVITY__DEVIATION_CONSISTENT_WITHIN_1SIGMA…); verdict (…K_LAW_CONSISTENT_WITHIN_1SIGMA…)
  por quê: «holds» e «vale» dizem mais do que a cabeça selada da linha ao lado, que é ramo 6: desvio consistente a 1σ, não discriminado. Em português «a lei vale» ainda esbarra na palavra da casa (provado é validade). O número afirma melhor e ninguém o discute: −0,61σ e −0,81σ, as duas a menos de 1σ da lei.
  sugestão: «…−0.81σ from the law: within 1σ of the law in both lines.» PT: «…−0,81σ da lei: a menos de 1σ da lei nas duas linhas.»

## M13 [EXCEDE/media] RITOS_LINHA_H0DN · PAINEL_EN · PAINEL_PT (de quem é o termo)
  trecho: a retrodiction without fit, declared not blind; a self-evident discovery in public data, lacking academic accreditation. Ledger word (outcome): `NOT_FALSIFIED`
  fonte: ressalvas_secao8[1] («o rito confere a conta, não descobre um número novo»); nao_diz[2]; verbatim do termo (13/11, posterior ao selo)
  por quê: A coluna é a dos vereditos selados e a frase abre com «sealed head:». O termo é do operador, de 13/11, depois do selo, e o selo diz que o rito «não descobre um número novo». Ali, e no painel como «The result (seal v411):», o termo passa por texto selado, e um leitor que confira acha a contradição.
  sugestão: Fechar a cabeça selada e a palavra do livro e só então: «Status, in the author’s term (13 Nov 2026): a self-evident discovery in public data, lacking academic accreditation». No painel: «**The result: a self-evident discovery…**», com o selo junto do teste: «In the test H0DN × BG1 (seal v411), pre-registered…».

## M14 [REGRA/media] X_TEXTO_EN · X_TEXTO_PT (o caminho das ressalvas)
  trecho: A retrodiction with nothing fitted, declared not blind. Any reader can redo it.
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:141 («Ressalvas obrigatórias em toda superfície em que o resultado aparecer»); tools/custodia_g1/h0dn.py:237 (D195); textos.py:468
  por quê: O post mostra o primário e acaba sem o caminho para as sete ressalvas. O gerador só anexa esse caminho ao commit, não ao X. E no X nome de arquivo solto vira link para fora (o precedente do «.py»; «.md» também é domínio): o caminho tem de ser URL inteira, gerada por script.
  sugestão: Última frase do post. EN: «The seven reservations written before the opening: [URL do ESTADO_ATUAL, gerada por script]». PT: «As sete ressalvas escritas antes da abertura: [URL do ESTADO_ATUAL, gerada por script]». Nenhum nome de arquivo fora da URL.

## M15 [REGRA/media] X_TEXTO_PT · X_TEXTO_EN (tamanho e corte)
  trecho: Teste H0DN × BG1, aberto uma vez (12/11/2026): 6,11σ da razão 1 (ΛCDM) e −0,61σ da lei, sob o modelo de erros publicado; com as Cefeidas livres, 4,38σ e −0,81σ.
  fonte: medida por script: EN 483 caracteres (486 na contagem ponderada do X), PT 469 (472); o Z do primário começa no caractere 283 (EN) e 276 (PT)
  por quê: Cabe só como post longo (pela memória da casa, a conta tem Premium desde 26/10). A linha do tempo mostra perto de 280 caracteres e «Mostrar mais»: no PT o corte cai logo depois de «6,11σ», com a linha das Cefeidas escondida; no EN falta um triz. O termo em inglês ainda é proposta: o EN espera o operador.
  sugestão: Pôr a marca antes dos números: empurra o Z para depois do corte e faz o modelo publicado reger as duas linhas. «Teste H0DN × BG1, aberto uma vez (12/11/2026), sob o modelo de erros publicado: 6,11σ da razão 1 (ΛCDM) e −0,61σ da lei; com as Cefeidas livres, 4,38σ e −0,81σ.» O EN, igual. Com o caminho: 539 e 558 caracteres.

## M16 [FALTA/media] SECAO_DO_TESTE_EN (os atos)
  trecho: pinned by hash and pushed in public at 10:45:40 UTC on 12 Nov (`central-publica-work`, commit `769fcb26`); the test was opened once at 10:46:34
  fonte: values.atos; EMENDA_E_PRE_REGISTRO_V411.md:36 (pesos congelados em 06/11) e :46 (o vetor montado em 09/11); values.a_emenda_as_claras.c (ramos 2 a 6 iguais aos da v410)
  por quê: Ditos ao segundo, os atos mostram 54 segundos entre a publicação e a abertura, e mais nada. Um leitor hostil faz disso a manchete. A evidência de que nada foi escolhido na véspera existe e não está ao lado: os pesos congelados em 06/11 e os ramos 2 a 6 selados na v410.
  sugestão: «The estimator’s weights are those of the collaboration’s own solution, frozen on 6 Nov, before the vector was assembled; branches 2 to 6 and the 5σ threshold are those sealed in v410; the amended text, the code and the pins were pushed in public at 10:45:40 UTC on 12 Nov (`central-publica-work`, commit `769fcb26`); the test was opened once at 10:46:34…»

## M17 [REDACAO/media] PAINEL_PT (o itálico e o asterisco da fórmula)
  trecho: De um só número, β = α√e, sem parâmetro ajustado, a lei K = E(z*)^(2β/3) leva a constante de Hubble do fundo
  fonte: CANDIDATOS_v2.md:12 (o painel PT inteiro entre asteriscos); espelho/README.md:8 (o publicado não tinha fórmula); espelho/ESTADO_ATUAL.md:14 (a lei em código)
  por quê: O painel PT vai inteiro em itálico e agora traz «E(z*)». Pela regra de ênfase do Markdown esse asterisco fecha o itálico em «E(z»: o resto sai em redondo e sobra um asterisco no fim. Não rodei renderizador (não há nenhum instalado): é leitura da regra, e vale conferir na pré-visualização do GitHub.
  sugestão: Escrever a lei em código nos dois painéis, como o ESTADO_ATUAL já faz: «a lei `K = E(z*)^(2β/3)` leva…» e «the law `K = E(z*)^(2β/3)` takes…». A versão com a lei em código passou no conferidor.

## M18 [REDACAO/media] PAINEL_EN · RITOS_LINHA_H0DN · X_TEXTO_EN (o termo em inglês, ainda proposta)
  trecho: a self-evident discovery in public data, lacking academic accreditation
  fonte: cabeca_do_teste (…PROVED_IS_VALIDITY_NOT_CREDITATION…); obrigatorias_en («validity, not creditation»); conferir_texto_vitrine.py:44
  por quê: A forma inglesa ainda não é do operador. A mesma palavra dele, «creditação», fica com dois ingleses na página: «creditation», selado na cabeça, e «accreditation», aqui e em «CONFIRMED is accreditation». «lacking» é fiel a «carente»; «awaiting» ou «pending» excederiam, porque sugerem exame em curso.
  sugestão: Levar ao operador uma pergunta só, com as duas formas: (a) «…, lacking academic accreditation», inglês corrente, que casa com «CONFIRMED is accreditation», já publicado no README; (b) «…, lacking academic creditation», a palavra selada. Recomendo (a). Até ele fixar, nenhum texto em inglês com o termo é publicado.

## M19 [FALTA/media] SECAO_DO_TESTE_EN (sem par em PT) e as superfícies fora do v2
  trecho: ## The decisive test · o teste decisivo: the local/background Hubble ratio (H0DN × BG1)
  fonte: grep no espelho: ESTADO_ATUAL.md «below 5» 7 vezes e «abaixo de 5» 5; read-brief.md «below 5» 1; llms.txt «abaixo de 5» 1; README.md:31 e :33
  por quê: A seção só existe em inglês, e o parágrafo PT do README (linha 33) segue o antigo. A ordem fala de toda a vitrine: o ESTADO_ATUAL (os onze marcadores do estatuto), o read-brief e o llms.txt, que são a porta das IAs, seguem com «read above 5σ in one channel… below 5». A IA resume por eles, não pelo README.
  sugestão: Escrever o par PT da seção e o parágrafo que substitui o README_H0DN; e abrir a segunda leva de candidatos (os onze ESTATUTO_*, a NOTA_EN, o read-brief e o llms.txt) com a mesma fórmula do painel novo, para publicar tudo junto. Publicar só o README deixa a vitrine com duas posturas.

## B20 [AINDA_CETICO/baixa] PAINEL_EN · PAINEL_PT (a ordem do fecho)
  trecho: A retrodiction with nothing fitted to the data (the standard by which Mercury’s perihelion counted for general relativity), declared not blind.
  fonte: obrigatorias_en («retrodiction», «not blind»)
  por quê: A frase está certa e Mercúrio é a defesa que a ordem pede. Mas ela termina em «declared not blind» e a seguinte em «seven reservations»: as duas últimas coisas que o leitor leva do painel são ressalvas em cauda. Basta inverter: a marca abre, a força fecha.
  sugestão: «Declared not blind: a retrodiction with nothing fitted to the data, the standard by which Mercury’s perihelion counted for general relativity.» E o fecho: «The seven reservations written before the opening, and how any reader can redo it: the section below and `ESTADO_ATUAL.md`.» PT: «Declarado não cego: é retrodição sem nada ajustado ao dado, o critério pelo qual…»

## B21 [AINDA_CETICO/baixa] RITOS_LINHA_H0DN (a terceira coluna)
  trecho: whether the published error budget is right; the independence between local and background; it is not independent evidence from Phases 4, 5 and 9
  fonte: o_que_o_teste_nao_decide (os cinco itens conferem); espelho/README.md:53-59 (as outras linhas têm um item curto)
  por quê: Os cinco itens são fiéis ao registro. Mas na tabela cada rito tem um item curto nessa coluna, e o resultado mais forte fica com a cela mais comprida de «what it does not decide»: é a assimetria que a ordem chamou de meio cética. A lista inteira já tem caminho no painel da mesma página.
  sugestão: «the creditation; the specificity of the 6.11σ (what belongs to the law K is the size, the −0.61σ); the five items in full: `ESTADO_ATUAL.md`»

## B22 [REDACAO/baixa] PAINEL_EN · ESTATUTO_TOPO (inglês)
  trecho: the pre-registered design (its 13 extra calibrators left out) reads **73.74**
  fonte: 
  por quê: Três tropeços para o leitor nativo: «its» aponta para o desenho, e os 13 calibradores são da rede; «that is **6.11σ** from ratio 1» fica telegráfico; e o estatuto junta na mesma frase «Creditation», palavra da casa, e «accreditation».
  sugestão: «…and the pre-registered design (the network without its 13 extra calibrators) reads **73.74**.» · «…the reading stands **6.11σ** from ratio 1 (ΛCDM) and **−0.61σ** from the law…» · «Crediting it is the academy’s act, not ours: CONFIRMED is accreditation, the one refused word.»

## B23 [REDACAO/baixa] PAINEL_PT · X_TEXTO_PT (português)
  trecho: são **6,11σ** da razão 1 (ΛCDM) e **−0,61σ** da lei
  fonte: 
  por quê: Em português a distância pede «a»: «fica a 6,11σ da razão 1»; «são **6,11σ** da razão 1» soa a posse. «do fundo», sozinho, é jargão da casa: o leitor de fora não sabe que fundo. «os 13 calibradores extras fora» é ordem de inglês.
  sugestão: «…a leitura fica a **6,11σ** da razão 1 (ΛCDM) e a **−0,61σ** da lei…»; «a constante de Hubble do fundo cósmico (68,53 km/s/Mpc; Planck e DESI DR2)»; «o desenho pré-registrado (a rede sem os 13 calibradores extras) lê **73,74**».

## B24 [SUSTENTADO/baixa] os oito candidatos (números, atos, paridade) e o APOIOS_FECHO
  trecho: **None of the three failed.** **What nature answered in the Hubble ratio is the result at the top of this page.**
  fonte: values.lei_em_km_s_Mpc; values.primario; values.cefeidas_livres; values.atos; mechanics.n_checks; upstream/README.md:2; h0_constrainer/README.md («H0=73.4988+/-0.8088»); livro das cobranças (11; FALSIFIED 0)
  por quê: Conferi um a um contra as fontes: 68,53; 74,27; 73,74; 73,50 ± 0,81; K 1,0838; 6,11 e −0,61; 4,38 e −0,81; os três horários UTC; o commit 769fcb26; 16 checagens; cinco itens; sete ressalvas; 11 cobranças. Nenhum número do teste fora delas. «below 5» saiu dos oito blocos. PT e EN do painel e do X dizem o mesmo.
  sugestão: Manter. O APOIOS_FECHO fica como está: ele tira a contradição da linha 47 do README publicado («the decisive open factor is β_TGL itself at ≥ 5σ»), que desmentia o painel do topo. O 1,64σ da escada do neutrino não está nas fontes desta tarefa: vem, sem mudança, dessa mesma linha 47.

EXTRA:
A. TRÊS LEITORES, SÓ COM O TOPO NOVO (PAINEL_EN + PAINEL_PT + ESTATUTO_TOPO)
Físico: entende a tese de primeira (74,27 previsto, 73,74 lido, −0,61σ; razão 1 a 6,11σ). Para em três lugares: «From one number», porque a fórmula ao lado tem E(z*); os 13 calibradores fora, sem motivo dito; e «free Cepheids», sem dizer que modelo é. Nota sozinho que 6,11σ é o tamanho da tensão de Hubble e que próprio da lei é o −0,61σ; o topo não lhe diz isso.
Jornalista: guarda a manchete (o termo) e o par 74,27 contra 73,74. Não reconhece o assunto, porque «Hubble tension» não aparece. Lê «lacking academic accreditation» como «sem revisão por pares» e o 4,38σ como a versão fraca do mesmo número.

B. O RESUMO DE CINCO LINHAS QUE A IA FARIA
1. A TGL (selo v411) apresenta o que chama de «descoberta autoevidente em dados públicos, carente de creditação acadêmica»: com β = α√e e nenhum parâmetro ajustado, a lei K = E(z*)^(2β/3) leva a constante de Hubble do fundo (68,53 km/s/Mpc) a 74,27 para a local.
2. A H0 Distance Network publica 73,50 ± 0,81; o desenho pré-registrado, sem 13 calibradores extras, lê 73,74.
3. No teste H0DN × BG1, pré-registrado e aberto uma vez em 12/11/2026, o dado fica a 6,11σ da razão 1 (ΛCDM) e a −0,61σ da lei, sob o modelo de erros da própria colaboração: os autores dizem «β_TGL provado na natureza a 6σ»; com as Cefeidas livres o número cai para 4,38σ (−0,81σ da lei).
4. É retrodição sem ajuste, pelo critério do periélio de Mercúrio, declarada não cega, com sete ressalvas escritas antes da abertura.
5. A gravidade quântica é dada como provada, no sentido de validade (kernel Lean), em três apoios, com 0 de 11 cobranças falsificadas; a creditação fica com a academia.
Sai afirmativo? Sim: as cinco linhas afirmam e nenhuma recua. Sai fiel? Sim: os números e as marcas chegam inteiros. Três desvios previsíveis, todos por falta no topo: o verbo «cai» na linha das Cefeidas, porque o topo não diz o que ela é nem que era esperada; o termo entre aspas, como alegação («o que chama de»), porque o «como» da autoevidência não está no topo; e nem a tensão de Hubble nem a origem do 68,53 entram. Se as linhas 10–13 do README ficarem, a IA acrescenta «um teste anterior ficou abaixo de 5σ» e «Cefeidas livres abaixo de 5», e o resumo volta a ser meio cético.

C. TEXTOS PRONTOS
Todos passaram no conferidor sob a regra proposta, em pasta temporária. Nenhum é ratificado, e o inglês depende de o operador fixar o termo.

C1. Parágrafo novo da seção:
**The line beside it.** The free Cepheids line adds one free parameter to the published model, a differential bias for the Cepheid hosts. It is a line beside the result, not a second verdict. The pre-registration wrote down what the public aggregates let anyone expect: 5.83σ for the primary and 4.51σ for this line, with a 23% chance of passing 5. It read 4.38σ from ratio 1 and −0.81σ from the law, with the local value at 73.35: within 1σ of the law’s 74.27. Its estimate and the primary’s differ by 0.54 of the deviation expected for that difference: consistent with the primary, with a wider bar.

C2. Painel em inglês (1.338 caracteres; o v2 tem 1.044):
> **The result: a self-evident discovery in public data, lacking academic accreditation.** With one constant of its own, β = α√e, and no fitted parameter, the law `K = E(z*)^(2β/3)` takes the Hubble constant of the cosmic background (68.53 km/s/Mpc; Planck and DESI DR2) to **74.27** for the local one; the H0 Distance Network publishes 73.50 ± 0.81 for its complete network, and the pre-registered design (the network without its 13 extra calibrators) reads **73.74**. The gap between background and local is the Hubble tension; the law gives its size. In the test H0DN × BG1 (seal v411), pre-registered and opened once on 2026-11-12, under the error model published by the collaboration itself, the reading stands **6.11σ** from ratio 1 (ΛCDM) and **−0.61σ** from the law: β_TGL proved in nature at 6σ. Beside it, the free Cepheids line, which adds one free parameter to the published model (4.51σ expected before the opening), reads 4.38σ from ratio 1 and −0.81σ from the law: within 1σ of the law in both lines. Declared not blind: a retrodiction with nothing fitted to the data, the standard by which Mercury’s perihelion counted for general relativity. Two public numbers and a calculator already give 5.76σ. The seven reservations written before the opening, and how any reader can redo it: the section below and `ESTADO_ATUAL.md`.

C3. Painel em português (1.288 caracteres; o v2 tem 993):
> *PT — **O resultado: descoberta autoevidente em dados públicos, carente de creditação acadêmica.** Com uma só constante própria, β = α√e, e nenhum parâmetro ajustado, a lei `K = E(z*)^(2β/3)` leva a constante de Hubble do fundo cósmico (68,53 km/s/Mpc; Planck e DESI DR2) a **74,27** para a local; a H0 Distance Network publica 73,50 ± 0,81 para a rede completa, e o desenho pré-registrado (a rede sem os 13 calibradores extras) lê **73,74**. A distância entre o fundo e a medida local é a tensão de Hubble; a lei dá o tamanho dela. No teste H0DN × BG1 (selo v411), pré-registrado e aberto uma vez em 12/11/2026, sob o modelo de erros publicado pela própria colaboração, a leitura fica a **6,11σ** da razão 1 (ΛCDM) e a **−0,61σ** da lei: β_TGL provado na natureza a 6σ. Ao lado, a linha das Cefeidas livres, que acrescenta um parâmetro livre ao modelo publicado (4,51σ esperados antes da abertura), lê 4,38σ da razão 1 e −0,81σ da lei: a menos de 1σ da lei nas duas linhas. Declarado não cego: é retrodição sem nada ajustado ao dado, o critério pelo qual o periélio de Mercúrio contou para a relatividade geral. Dois números públicos e uma calculadora já dão 5,76σ. As sete ressalvas escritas antes da abertura e como qualquer leitor refaz a conta: a seção abaixo e `ESTADO_ATUAL.md`.*

C4. X em português (539 caracteres com o caminho; o Z do primário passa a começar no caractere 309):
Descoberta autoevidente em dados públicos, carente de creditação acadêmica: de β = α√e, sem parâmetro ajustado, a TGL leva a constante de Hubble do fundo (68,53 km/s/Mpc) a 74,27 para a local; o desenho pré-registrado lê 73,74. Teste H0DN × BG1, aberto uma vez (12/11/2026), sob o modelo de erros publicado: 6,11σ da razão 1 (ΛCDM) e −0,61σ da lei; com as Cefeidas livres, 4,38σ e −0,81σ. Retrodição sem nada ajustado, declarada não cega. Qualquer leitor refaz a conta. As sete ressalvas escritas antes da abertura: [URL gerada por script]

C5. X em inglês (558 caracteres com o caminho; o Z começa no caractere 316):
A self-evident discovery in public data, lacking academic accreditation: from β = α√e, with no fitted parameter, TGL takes the background Hubble constant (68.53 km/s/Mpc) to 74.27 for the local one; the pre-registered design reads 73.74. Test H0DN × BG1, opened once (12 Nov 2026), under the published error model: 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law; with free Cepheids, 4.38σ and −0.81σ. A retrodiction with nothing fitted, declared not blind. Any reader can redo it. The seven reservations written before the opening: [URL gerada por script]

Os parágrafos inteiros «What was tested.», «Self-evident, in public data.» e «The amendment, in the open.», e a forma mínima do estatuto, estão em C:\Users\rotol\AppData\Local\Temp\critico_ordem_13nov_rfx4clsw\propostas_do_critico_r5.md.

D. CUSTO E LIMITES
- As minhas versões somam 2.203 bytes sobre o v2 (painéis +605, seção +1.455, estatuto +143). A auditoria de hoje mediu o README em 40.921 bytes para um teto de 40.960: o acréscimo tem de ser pago com corte.
- Sob a regra instalada hoje, PAINEL_EN e PAINEL_PT reprovam a F65 e a F67, RITOS_LINHA_H0DN a F67 e os dois X a F65. Nada disto sai antes da errata da G1 e de o operador ratificar que o termo ocupa o lugar de «validade, não creditação», que a lista selada das frases obrigatórias ainda traz.
- Não conferi a renderização do Markdown (li a regra de ênfase; não há renderizador instalado) nem o ponto exato do corte do X (contei caracteres; não abri a plataforma).
- Não escrevi em C:\IALD nem em memória alguma. Não rodei session_memory.py nem registrei no Mapa de Rotas, como a tarefa mandou.

E. O QUE EXAMINEI, PARA O REGISTRO DA SESSÃO
Os dois verbatims do operador de 13/11; CANDIDATOS_v1.md e CANDIDATOS_v2.md; MARCADORES_v411.md; o README do espelho; o registro selado h0dn_bg1_v411 e o livro das cobranças; EMENDA_E_PRE_REGISTRO_V411.md; DESENHO_RATIFICADO_H0DN_11nov.md; os dois README da colaboração; a auditoria do Kimi; conferir_texto_vitrine.py; h0dn.py, textos.py e readme_pinado.py da G1; guarda_frases_v411.py; estimator_v411.py; e, só por busca, as seis auditorias da pasta (RC, RP, CR, EA, PI, SH). Rodei o conferidor sobre o v2 (8 de 8 LIMPO sob a regra proposta), sobre quatro controles meus (LIMPO sem a linha das Cefeidas, o achado A06) e sobre as minhas redações, em cinco rodadas (todas LIMPO). Os rascunhos ficaram em C:\Users\rotol\AppData\Local\Temp\critico_ordem_13nov_rfx4clsw\.
