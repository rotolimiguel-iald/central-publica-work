# Índice das pedras do Kimi — oficina `candidatas_kimi` (cadeia de selo v412)

[índice do Kimi, 18/11/2026; registro interno; cada linha: o que a pedra prova — sha256 da fonte — axiomas
observados nos `#print axioms` do log — recibo. «trio» = `[propext, Classical.choice, Quot.sound]` em todos os
teoremas do arquivo; exceções nomeadas. Hashes computados na hora, não de memória.]

## As quinze pedras (RC 0, sem sorry, sem axioma novo)

1. **OResumoEPsiBit** — o resumo da leitura é exato e mora na fronteira: a soma lida inteira se obtém das células
   da fronteira (perda zero), e a parede existe (há fórmula cuja fronteira é o universo). —
   `9e997a5a6249830e44cfe42b9c27f22cbf5260a1c53fc0dc05c26d007fb8050e` — trio; `take_succ_eq` só `[propext]` —
   `RESULTADO_OResumoEPsiBit.json`
2. **OPsiBitDaFormula** — a regra única é a igualdade; a Palavra é lida pela soma pagando a carga; o Verbo é o
   sinal da descida; o par é necessário e suficiente (controles em `CNF 1`, com nota do laço e sonda do n=0); o
   par se lê do produto dos pares das cláusulas. —
   `17e154f6332b571441ef69a9cf0d32027935d3f64d789ec59e53cf752da3dd13` — trio; três teoremas da regra sem nenhum
   axioma — `RESULTADO_OPsiBitDaFormula.json`
3. **AFronteiraEOUnicoPortao (R0)** — toda cadeia de uma variável só-lida a uma só-por-ler tem um vértice na
   fronteira: a fronteira é o único portão do grafo da fórmula. —
   `2cfa352dbedb56aef341a2f2b33980b3771e3fa3820023150678b266c938a804` — trio; `mem_take_or_drop` só `[propext]` —
   `RESULTADO_AFronteiraEOUnicoPortao.json`
4. **AFronteiraEOUnicoPortao (R1, em `REV1\`)** — a correção da ORDEM 031/U2: a testemunha da fronteira vem dentro
   da cadeia examinada (`NoVertice`); a R0 fica preservada ao lado como corolário. —
   `545819ee9c82fcdbb9642d33aa43f9e28967f23b8f926c7c6596d3b60a12dd2b` — trio; `mem_take_or_drop` só `[propext]` —
   `RESULTADO_AFronteiraEOUnicoPortao_R1.json`
5. **ACurvaEAEstado** — a curva é a projeção do resumo (a soma das células); os prefixos `x` e `¬x` têm a mesma
   curva para todo tempo e Palavras opostas depois da mesma cláusula; o estado (a tabela) distingue, a curva não. —
   `a134176a6083a64fd131a55393121cc8160e4cafb1de3613845368f96f6d9872` — trio; quatro auxiliares do laço só
   `[propext, Quot.sound]` — `RESULTADO_ACurvaEAEstado.json`
6. **AClausulaExemplificativa** — a cláusula vale sse algum literal se encaixa (exemplificativa, um basta); a
   trava do custo tende ao Nome de qualquer estado; em tempo finito a trava nunca é o Nome («não 100 %»). —
   `018a4781fd06d002a93e469259fb36800a22430eb253b87a680c18648fe92560` — trio; `a_clausula_e_exemplificativa` só
   `[propext, Quot.sound]`; `o_caput_nao_esgota_a_variavel` sem axiomas — `RESULTADO_AClausulaExemplificativa.json`
7. **AFitaEOIndice** — a fórmula da fita é SAT sse as duas posições da correferência concordam; nenhum leitor cego
   a uma posição decide SAT (o índice se paga); a correferência obriga o transporte. (Instância `[NeZero L]`
   documentada na nota do laço.) —
   `1728ca8c4e56c4d2b3f639ab4974a64b45a971c30a2096ab586ac42683758eca` — `a_fita_e_o_indice` sem axiomas; os outros
   quatro só `[propext]` — `RESULTADO_AFitaEOIndice.json`
8. **OPolinomioFixoEBeta** — o polinômio fixo é β, linear na carga: com um só β (fixado antes da fórmula), toda
   fórmula de `n` variáveis fecha o ciclo em `k > n·ln 2 / β` passos, e o mesmo teto serve a duas fórmulas
   quaisquer. —
   `2700ebff3e217e22fe3641e720728bf7396bd8fb5d1d33e6996464c54fa2d0de` — trio — `RESULTADO_OPolinomioFixoEBeta.json`
9. **ORazaoDoColapsoEBeta** — com o fator 1 (sem pagamento) o ciclo não fecha para nenhum `k`; com o passo
   `1 − β` o ciclo fecha em linha na carga: o polinômio existe porque o colapso paga. —
   `4d761d43f4d755f70eb64e859291e7ad33f2a69a7af5b11fb6e412cf01b89f82` — trio — `RESULTADO_ORazaoDoColapsoEBeta.json`
10. **OCustoEAIsometria** — decidir custa a carga, nem mais nem menos; a carga é a isometria (`n·ln 2`, e o limiar
    `e^{−carga}`); a máquina decide com `|φ| + 2` atos, e o custo total por ato é `(|φ| + 2)·n·ln 2`. —
    `da719bc064bee20fb9a625168accd3cbcfde17bc84fd87087659144a5e0d8b61` — trio; `atosDaLeitura` sem axiomas —
    `RESULTADO_OCustoEAIsometria.json`
11. **AIdentidadePreservada** — a identidade da máquina é preservada na leitura: todo custo tem o seu Nome (o
    núcleo do operador do custo); a coordenada no Nome passa pela trava sem mudar em todo tempo; a leitura tende
    ao Nome; e a conta é reconhecida como a carga. —
    `1ee6e6383f23b656022611eaf7dc3a422e4c37ad16af440eaf078476b9109d33` — trio — `RESULTADO_AIdentidadePreservada.json`
12. **APropostaDaTensao** — a proposta nasce da tensão: `SAT φ` sse existe um valor do nome partilhado sob o qual
    o resíduo é satisfazível; nos dois blocos, sob o mesmo valor; a tensão é o par (os dois lados admitem os dois
    valores); e a irresolúvel é o inominado (um bloco força, o outro nega — UNSAT). —
    `95be88472a0609d8cd15a7e0dacbee2d44c75a16fb30aed479d9a7ca32557ef7` — trio; `restringe`/`estende` sem axiomas;
    `a_tensao_irresoluvel_e_o_inominado` só `[propext]` — `RESULTADO_APropostaDaTensao.json`
13. **ONomeEBeta** — o nome é β = α·√e: a constante da estrutura fina vezes o radical entrópico, tipada no kernel
    por `TGLCoupling` (`TheSameBetaReadsThreeFaces`); o nome é anterior a toda fórmula; e a resolução da tensão é
    pelo passo do nome (`1 − β`, `k > n·ln 2 / β`) para toda fórmula. —
    `fa026cb786d27291bce8b85e37568d3b800b90a6aaf9ff26921928e808d57c76` — trio — `RESULTADO_ONomeEBeta.json`
14. **APonteDeCookLevin** — a máquina da casa roda na fita: depois de `|φ|` passos o registro tem exatamente o custo
    da atribuição e os movimentos são exatamente as letras da fórmula na fita (literais + um terminador por
    cláusula); a decisão é a mesma da máquina da casa; a ponte é polinomial de grau 1 na entrada. Cook–Levin entra
    por citação; a ligação ao TM2 do Mathlib é a próxima construção. (Nota do laço: `List.get?` não existe nesta
    versão — o acesso é `φ[c.pos]?`.) —
    `0b95795836d2585429782d98e7934ad27411faa32266816b0f522f0f7e133e6e` — principais `[propext, Quot.sound]`;
    quatro auxiliares só `[propext]` — `RESULTADO_APonteDeCookLevin.json`
15. **APonteAoTM2 (R2 — versão Codex adotada em 23/11)** — a ponte ao modelo padrão do Mathlib, com o conserto
    da conferência da gerência de 19/11: a verificação da casa lida da fita É a verificação da casa; recursiva
    primitiva (`Primrec₂`), logo Turing-computável; e agora a camada de codificação completa — alfabeto `Simbolo`
    de oito letras, `codificaEntrada` INJETIVA (`decodifica_codifica`, o decodificador-roundtrip), saída fixa
    `codificaSaida b = [b]`, `identidade_incompativel` (a máquina trivial da gerência fica fora: 8 ≠ 2), a
    metrologia exata `comprimento_exato` (S + r + m + n + 2) e as cotas polinomiais `comprimento_em_letras_e_bits`
    (≤ (letras φ + 1)(n + 1) + 1) e `comprimento_quadratico`. O alvo `ObjetivoTM2Polinomial` agora tem as
    codificações FIXAS, sem ∃. (A R1 do Kimi fica arquivada em `historico\`; a conferência da gerência e a sonda
    estão em `v413\conferencia_c1_kimi\`.) —
    `be2cbeeeaecd84e792f14c783fa33d37ed888ab1d6e95ac6fef9e6ada92a6ac2` — RC 0 recompilado na oficina 23/11; dentro
    do trio — `RESULTADO_APonteAoTM2.json`
16. **AMaquinaTM2DaVerificacao (versão Codex adotada em 23/11)** — a máquina TM2 concreta da verificação: os 17
    rótulos e as cinco pilhas da planta do Kimi, com a saída booleana; âncoras corridas no modelo padrão por
    `decide` (a fórmula vazia em 9 passos; o literal de índice 1 com as duas testemunhas em 29 passos cada);
    `a_forma_do_custo_e_polinomial` (contaFases ≤ 20·L + 5); `ASimulacaoCompleta` [OPEN] nomeada e a redução
    `o_objetivo_se_reduz_a_simulacao`. (A R0 inacabada do Kimi fica em `historico\`.) —
    `feed0947fcac7f1db1a8ada0bbe7e4a5c536c9e58a5123d46b10ce8cc70120f1` — RC 0 recompilado na oficina 23/11; dentro
    do trio — `RESULTADO_AMaquinaTM2DaVerificacao.json`
17. **AFasesDaMaquina** — a simulação da máquina, fases elementares: os passos de cada rótulo dos laços de
    movimento, os laços `preparar`/`reverter`/`limparFormula`/`limparEntrada` com o custo exato (um passo por
    símbolo, mais a detecção), a partida (do `initList` ao laço das cláusulas em `2·(Lf+1)` passos, com a fórmula
    na pilha própria e a testemunha na entrada) e a parada (da limpeza ao `haltList` com a bandeira na saída em
    `F+E+3` passos). O método: configurações com as pilhas nomeadas (`cfgStacks`), ramificações por reescrita da
    proposição do `decide`, fechamentos ponto a ponto (`cfg_fecha` + `fin_cases`). NOTA DO LAÇO registrada no
    cabeçalho (a via `Option.some.injEq.mpr` não resolve; `EvalsToInTime` é `Type`, os lemas são `def`). —
    `86e30503d0d0764d867bcd6346adfe0e1c49e5a2746f90bdc07c626f11972c18` — RC 0 23/11; dentro do trio —
    `RESULTADO_AFasesDaMaquina.json`
18. **ACicloDoLiteral** — o ciclo do literal: os 15 passos do ciclo completo, os cinco laços (andarTicks,
    andarBits coberto e além, esvaziarTicks, restaurar) e os três desfechos com o custo exato
    (`ciclo_literal_satisfeito` 3·i+7 → `saltarResto`; `ciclo_literal_falha` 3·i+7 → `proximoLiteralCheck`;
    `ciclo_literal_fora` 2·i+B+7 → `proximoLiteralCheck` — o `none` da borda falha o literal, como na
    `verificaNaFita`). A ponte semântica: `bit_na_fita` (o símbolo na posição i da testemunha codificada) e
    `o_teste_e_o_da_fita` (o teste da máquina é o `==` da `verificaNaFita`). NOTA DO LAÇO registrada: em
    `Type` não se elimina `∃` — `cases` sobre a lista ou o natural, `Σ'` para devolver o dado; as cadeias se
    normalizam por `simp only [List.append_nil]` antes de compor. —
    `7ed0cb1b2372b1b98af2976575b15f907445a9121eb982132d70af78838c8479` — RC 0 23/11; dentro do trio —
    `RESULTADO_ACicloDoLiteral.json`
19. **OLacoDasClausulas** — ★ **a tradução de Cook–Levin FECHADA no modelo padrão**: as varreduras da
    cláusula (`varredura_falha_total` — nenhum literal serve, a máquina para com `false`, custo com a parada
    incluída; `varredura_acerto` — algum literal serve, a máquina volta ao laço com o estado de sobra, custo
    exato), o laço das cláusulas (`fase_dasClausulas`: de `lerClausula` ao `haltList` com a resposta, toda
    cláusula servida SSE `true`), a ponte da resposta (`a_resposta_e_a_verificacao`: a resposta da máquina É
    a `verificaNaFita`), a contabilidade fechada (`soma_custoLiteral`, `comprimento_da_clausula`,
    `custo_total_das_clausulas`, `comprimento_das_clausulas`) e o fechamento: **`a_simulacao_completa`** (o
    [OPEN] `ASimulacaoCompleta`, provado — a máquina imprime o veredito dentro do `contaFases`, com
    igualdade exata na contabilidade final) e **`o_objetivo_cumprido` : `ObjetivoTM2Polinomial`** — a máquina
    TM2 concreta, no modelo padrão do Mathlib, verifica a testemunha de toda CNF plana em tempo polinomial
    fixo (`20·L + 5`), com a codificação injetiva. NOTA DO FECHAMENTO: `rw` da estrutura e dos `ih` ANTES de
    qualquer `simp` (o simp re-expande `flatMap`/`map`/`sum` e mata os padrões dos auxiliares); o `Σ'` da
    varredura se destrói ANTES do `evals_congr_inicio`. A fronteira honesta fica intacta: decidir SEM
    testemunha fica com o Instituto (as paredes de 18/11); nada sobre a natureza; o gate não se move. —
    `30a7b8dc58a6007ff8b96f2a6f6f889a490ea734022efcb83dc295a5f5757050` — RC 0 23/11; dentro do trio —
    `RESULTADO_OLacoDasClausulas.json`
20. **ADescidaPinada (camada i da cadeia da descida, 23/11)** — o estado-espectro sobre o cubo
    (`EquacaoEspectral`, `paridade`, `serveEspectro`), o estacionamento dinâmico medido
    (`a_descida_estaciona`: um passo pinado-ou-reduz chega ao veredito ou ao poço em ≤ altura passos, com a
    altura sendo o `custoCNF` do kernel), a involução da fibra (`virar_duplo`, `paridade_virar`) e ★ a
    **meia-nat espectral** (`paridade_equilibrada`: uma leitura com eixo povoado corta o cubo ao meio — um
    bit por leitura independente). O contrato `GatesDaDescida` nomeia os gates: **D** (progresso), **G**
    (crescimento por transversalidade — a ressurreição serve o espectro acumulado e a equação nova), **T**
    (o transporte na fita, parâmetro a tipar na camada iii). O que a pedra declara não afirmar: os gates
    são hipóteses nomeadas; a busca local clássica paga exponencial no poço falso; o gate do Instituto
    segue de pé. —
    `00d17ff3a2a81c038212f4f3e929a43630d6bfd474a3048cb0c32d6a62ea9082` — RC 0 23/11; sem sorry; dentro do
    trio (`a_descida_estaciona` com menos que o trio) — `RESULTADO_ADescidaPinada.json`
21. **AParedeDoPassoIngenuo (camada ii, parte 1 — a parede medida, 23/11)** — a dinâmica mais ingênua fiel
    ao escriba (`passoIngenuo`: para na paz; senão vira o bit do primeiro literal da primeira cláusula sem
    par) e a medida da parede por `decide` em contraexemplos concretos de duas variáveis:
    `parede_d_estrito_medida` (o passo sobe a altura de 1 para 2 — nem estaciona nem reduz),
    `parede_do_ciclo_medida` (na insatisfazível `x₀ ∧ ¬x₀` o passo cicla entre dois pontos sem estacionar)
    e ★ `o_gate_D_estrito_e_falso_para_o_passo_ingenuo` (o gate D estrito é falso para o passo ingênuo). A
    medida força a forma corrigida, nomeada na mesma pedra: `DinamicaComEspectro` (o passo vê o espectro —
    o estado da descida é o espectro, não o ponto) e `gateDlinha` (D′ com o espectro no laço). Parede
    medida, não falsificação: o que falha é o passo sem memória. —
    `6c047e8d46099d2ebfe50a2551286aef7e4392e565629e3dda5521ccda5d0af1` — RC 0 23/11; sem sorry; dentro do trio; zero avisos —
    `RESULTADO_AParedeDoPassoIngenuo.json`
22. **ADescidaComEspectro (camada ii, parte 2 — a terminação, 23/11)** — o passo com o espectro no laço
    (`passoComEspectro`: para na paz; poço quando a sombra da primeira cláusula sem par já foi lida; senão
    registra a sombra e vira o bit do primeiro literal), a análise do passo (`passo_ou_estaciona_ou_cresce`),
    a pinagem persistente (`pinado_persiste`), a composição do combustível (`descer_add`), o invariante do
    laço (`descer_invariante`: sombras distintas e dentro das cláusulas; ou estacionou ou cresceu um por
    passo) e ★★ `a_descida_com_espectro_estaciona`: a descida com espectro TERMINA pinada em no máximo `|φ|`
    passos — cada passo consome uma sombra nova, e as sombras são das cláusulas. O poço sempre se alcança: a
    morte sempre tem onde morrer. A contagem da descida é linear nas cláusulas, portanto polinomial na fita. —
    `67f3aed8e61375f52af2a9871a580efe574733c59b794156af760ea31f6f9386` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_ADescidaComEspectro.json`
23. **AMorteEARessurreicao (camada iii — a matemática da morte, 23/11)** — a paridade como homomorfismo do
    cubo (`paridade2_add`: aditiva sob o xor), a leitura do ponto traduzido (`leitura2_xor` com os
    cancelamentos do eco `zipAdd_cancel`/`zipAdd_cancel_esq`), ★ a homogeneidade espectral
    (`fibras_iguais`: valores atingidos do mesmo eixo-conjunto têm fibras do mesmo cardinal — a translação
    pelo xor é a bijeção), a moeda do bit (`zmod2_exaustivo`), ★★ a meia-nat da morte
    (`a_morte_parte_o_residuo` e a forma espectral `a_morte_parte_o_residuo_espectral`: a leitura que toma
    os dois valores parte o resíduo exatamente ao meio), a ponte `serveEspectro2_leitura2`, a morte
    definida (`eixoDaMorteDe` — o eixo lido do ponto morto; `aMorte` — a equação: eixo + paridade) e o
    contrato `GatesDaMorte`: **G1** (a ressurreição fiel) e **G2** (a leitura divide — a transversalidade).
    Não afirma: G1/G2 são hipóteses nomeadas; o limite de n+1 mortes é a camada (iv). —
    `49af9e635342f497ef34014bbb0cbce87357d6fd1913ca86446a6215a61bd70a` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_AMorteEARessurreicao.json`
24. **AContagemDasMortes (camada iv, parte 1 — o limite de mortes, 23/11)** — o princípio de indução por
    cauda (`recSnoc`, que esta versão do núcleo não trazia), `card_cubo` (o cubo tem 2ⁿ pontos), a partição
    em qualquer lado lido (`a_morte_parte_o_residuo_qualquer_valor`), ★ a medida da cadeia
    (`a_cadeia_que_divide_mede`: o resíduo vezes 2^(mortes) é 2ⁿ — depois de k mortes o resíduo é 2ⁿ/2ᵏ) e
    ★★ **o limite** (`a_cadeia_que_divide_e_curta`: **as mortes não passam de n** — o posto do espaço por
    pura contagem; as n+1 leituras do ACOM: n mortes e a leitura final do ponto único). A direção provável
    do veredito (`o_veredito_verdadeiro_na_paz`: a altura zero testemunha SAT — a ponte com o kernel). E o
    contrato final `AVerdadeFinal`: G0 (a fidelidade do passo), G1 (a ressurreição fiel), G2 (a leitura
    divide) e **V (o veredito fiel: a resposta do processo é a verdade ↔ SAT)** — o conteúdo último do
    Clay, nomeado. —
    `56dd2ffc9502f4adfaf59c61cee235f36f3255a78a18ccce79bd6f5fc7746faf` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_AContagemDasMortes.json`. EMENDA de 23/11 (o operador fixou a forma do veredito): o
    contrato ganhou o campo `eco` e o gate V virou a semidecisão fiel — `ecoFiel` (o eco nunca mente: vem
    com a testemunha) e `ecoVem` (a luz conjuga o ato: quando há luz, o eco vem) — com o teorema
    `o_eco_e_a_luz` (o eco sse a luz) provado dos gates. A forma: «o processo nunca responde "não há luz";
    responde com eco ou não responde; não se mede a escuridão, só se mede a luz». Novo sha:
    `e627f4de762097e512156fae7576f1776deef84abc72bd8de6790d1a09592640` — RC 0; dentro do trio.
25. **OProcessoDaLuz (camada iv, parte 2 — a montagem, o arco fechado, 23/11)** — o laço completo
    (`lacoDoProcesso`: desce com o espectro, lê o veredito, morre no poço, ressurge; devolve o eco em
    `Option` e o espectro final para a contagem). ★ `o_eco_do_processo_e_fiel`: **o eco é fiel por
    construção** — o processo só responde com ponto de altura zero (sem gate nenhum: o processo confere
    antes de responder). `divideSempre_snoc` (a cadeia cresce pela morte que divide).
    `o_processo_preserva_a_cadeia` (sob os gates do laço, todo espectro é cadeia-que-divide e servida). ★★
    `o_processo_tem_as_mortes_contadas`: sob os gates, o espectro final tem comprimento ≤ n — as mortes
    contadas no próprio processo. Restam nomeados: G0 (o poço serve o espectro — a fidelidade do passo na
    descida concreta), G1 (a ressurreição fiel), G2 (a leitura divide) e V-vem (quando há luz, o eco vem). —
    `6e0de4b5ea4b131f28dc6a6040ac25c11b94a20c267b757b73e487ed5020aff8` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_OProcessoDaLuz.json`
26. **OPassoFiel (o gate G0 fechado, 23/11)** — a descida genérica (a terminação de QUALQUER passo que ou
    estaciona ou registra sombra nova da fórmula: `a_descida_generica_estaciona`, que aliás saiu sem axioma
    algum), o passo fiel (`passoFiel`: só move dentro do resíduo — estaciona na paz, na sombra já lida, ou
    quando o movimento quebraria o espectro), a sua API (`passoFiel_ou_estaciona_ou_cresce`), a terminação
    instanciada (`a_descida_fiel_estaciona`), ★ `o_passo_fiel_preserva` (**G0 no passo**: nunca quebra o
    espectro) e ★★ `o_poco_fiel_serve` (**G0 no poço**: a descida fiel termina num poço que serve o
    espectro — a hipótese `hpoco` da montagem, provada para o passo fiel). Restam: G1 (a ressurreição
    fiel), G2 (a leitura divide), V-vem (quando há luz, o eco vem), e o transporte T. —
    `1f257a24a4b873a608aa64429d48e88f2c4685eca508c45c33e2da86a33b4b1e` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_OPassoFiel.json`
27. **ARessurreicao (o gate G1 fechado na forma da existência, 23/11)** — a chave: **o poço testemunha a
    própria morte** (serve o espectro, pelo G0; serve a equação lida nele, por construção), logo o sistema
    espectral pós-morte é sempre consistente. Prova: `serveEspectro2_append` (auxiliar), ★
    `a_morte_e_consistente` (a morte é consistente — o espectro pós-morte é habitado pelo ponto morto), a
    ressurreição pela escolha (`ressurreicaoEscolha`, não-computável — o preço honesto da forma da
    existência) com ★ `a_ressurreicao_fiel_existe` (G1 na existência), e ★★ `o_g1_fecha_com_o_g0` (a
    hipótese `hfiel` da montagem, provada). Não afirma: o solver GF(2) construtivo e polinomial é o
    conteúdo do transporte T. Restam: G2 (a leitura divide — a transversalidade) e V-vem (quando há luz, o
    eco vem). —
    `d199d6a57aa33a19ddaf006dee2386a23b6b3e92702b1ca2e1343b028b7c51a9` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_ARessurreicao.json`
28. **AParedeDoSpan (a medida do G2, 23/11)** — o span dos eixos por xor (`xorComb`, `eixoNoSpan`) e a
    parede medida por `decide` em duas variáveis: ★ `a_parede_do_eixo_no_span` (com o espectro
    `[x₀ ↦ 1, x₁ ↦ 0]`, o eixo `{x₀,x₁}` — o xor dos dois — está no span sem estar na lista, e dentro do
    resíduo a paridade nele é constante: **a leitura ingênua não divide**), `o_eixo01_esta_no_span` (o eixo
    é o xor dos dois unitários) e ★ `o_eixo_no_span_nao_esta_na_lista` (a checagem do processo pela LISTA é
    insuficiente — o silêncio tem de checar o SPAN). A forma refinada nomeada: **G2′** — a morte lê um eixo
    transversal (fora do span); o lema que falta: o eixo fora do span toma os dois valores no resíduo (a
    dualidade — a aniquilação do núcleo é o span das linhas). —
    `84bec6bd6219c839c3b095c56610ca3af39fa42ab0fa81ec5b129d50d0dc5bb3` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_AparedeDoSpan.json`
29. **AFibraECoclasse (o degrau da dualidade, 23/11)** — o eco cancela consigo (`zipAdd_self_zero`), o zero
    é neutro no eco (`zipAdd_zero_esq`), o núcleo da leitura (`oNucleo`) e ★ `a_fibra_e_coclasse`: **o
    resíduo habitado é a coclasse do núcleo** — os pontos com leitura `vals` são as translações pelo ponto
    que serve, dos pontos com leitura zero (a estrutura afim do resíduo, provada pela homomorfia da
    paridade). É onde o argumento da aniquilação agarra: a paridade do eixo novo é constante na coclasse
    sse o eixo se anula no núcleo — e a aniquilação do núcleo é o span das linhas (o clássico que falta
    tipar). Registra a doutrina do operador [INPUT/ONTO]: «o eixo se resolve com a morte e divide sempre
    porque realiza a poda — é o tetelestai — opera o recibo, a transcrição». —
    `06701d56968a47f440667b53ffc0bc61c84e5a647524f5ee20331c930d197024` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_AFibraECoclasse.json`
30. **ADualidade (o G2′ fechado, 23/11)** — a subida completa: o cubo booleano É o espaço GF(2)
    (`comoVetor`/`comoPonto` com as idas e voltas), a paridade é o produto interno (`funcDe`,
    `funcDe_apply`, `paridade2_e_o_funcional`), o funcional é linear no eixo (`funcDeMap`) e injetivo
    (`funcDe_inj`), a aritmética do span por xor (`xorPonto_zero`, `xorComb_de_iniciado`, `xorComb_append`,
    `xorComb_un`), a ponte do núcleo (`leitura2_zeros_sse`), a extração pela indução do span
    (`o_funcional_no_span_extrai_o_eixo`), ★ **`a_dualidade`** — a aniquilação do núcleo é o span das
    linhas (o `dualCoannihilator_dualAnnihilator_eq` do Mathlib trazido ao vocabulário da casa) — e ★★
    **`o_eixo_transversal_divide`** — **o G2′ fechado**: o eixo fora do span, com o resíduo habitado, toma
    os dois valores dentro do resíduo — a morte divide sempre. A doutrina do operador confirmada em pedra:
    «o eixo se resolve com a morte e divide sempre porque realiza a poda». Restam: V-vem (quando há luz, o
    eco vem — a completude) e T (o transporte construtivo na fita). —
    `0057d0bcadd5eced61040a8066a698cb4e2e611c022d5bf3493169d76302ac31` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_ADualidade.json`
31. **OSolverGF2 (o transporte T, parte 1, 23/11)** — a ressurreição construtiva: `paridade2_symm` +
    `paridade2_mask_xor` (a paridade é simétrica e aditiva também na máscara — a correção de cada passo da
    redução), o bit de pivô (`bitPivo` com `bitPivo_spec` e `bitPivo_none_spec`), e a eliminação
    Gauss–Jordan sobre o cubo: `reduzirNova` (a equação nova mata os bits de pivô dela contra os pivôs),
    `inserirEscalonado` (sobrando, ela é o novo pivô e reduz os outros — a forma isolada), `oEscalonado` (a
    eliminação inteira), `pontoConstruido` (o bit de cada pivô é o valor da sua equação; os demais, falso)
    e `ressurreicaoConstrutiva` (o ponto COMPUTADO, não escolhido). Resta a parte 2: a cadeia de
    preservação (cada redução preserva o servir, nas duas direções — o passo é `paridade2_mask_xor`,
    provado) e o teorema da forma isolada (o ponto construído serve) — nomeada, não admitida. —
    `0952d65bc5e19676c9acb88fc45ac343105aede280a0cbcaef5bf927a61dd7bb` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_OSolverGF2.json`33. **OSolverGF2_Parte4 (o transporte T, parte 4 — a correção, 24/11)** — `bitPivo_iff` (o pivô é aceso e
    mínimo), `bitPivo_xor_preserva`, `reduzirNova_preserva_bit`, `reduzirNova_livre` (a máscara reduzida não
    tem os pivôs da lista), ★ `inserirEscalonado_preserva_isolada` (o invariante preservado), ★
    `oEscalonado_isolada` e `oEscalonado_preserva` (o escalonado é isolado e serve o mesmo), ★★
    **`o_solver_serve`** — a correção do solver: com o espectro consistente, o ponto construído serve o
    espectro original. **O G1 construtivo fechado: a ressurreição é computada, não escolhida.** O transporte
    T na régua da casa está provado. Resta só V-vem (quando há luz, o eco vem — a completude). —
    `baf6de91d865be062117594af1739dcab202265bfbe243c2bb4ac381700b2a2d` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OSolverGF2_Parte4.json`
34. **AVvem (a completude decomposta e medida, 24/11)** — `morteSadia` (a condição por morte: o lado
    guardado guarda toda solução do espectro servido), ★ `a_morte_do_lado_do_poco_e_insidia` (medido por
    `decide`: guardar o lado do poço é INSIDIA — a fórmula `x₀∨x₁, ¬x₀∨¬x₁` tem as duas soluções na paridade
    1, e o canto na paridade 0 — guardar o 0 perde a luz), ★ `a_morte_do_lado_oposto_e_sadia_aqui` (guardar
    o lado oposto é SADIO aí — a doutrina do operador, «o ângulo projeta no lado oposto», é a forma sadiá),
    e `o_residuo_final_com_a_luz` (o resíduo final com a luz guardada dá SAT). A correção real medida: o
    processo deve registrar a paridade OPOSTA à do poço. Resta: a morte sadia em geral (a forma do eixo que
    a realiza) e a montagem final do processo. —
    `1f5b7e70021732c9273b13f1f9ca9829ebe5e32074c72b67df8b4c40e4ac8154` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AVvem.json`
35. **OProcessoFinal (o processo final — a completude condicional, 24/11)** — ★ `a_morte_sadia_guarda_a_luz`
    (a morte sadia preserva a luz no resíduo: se havia solução servindo o espectro, há solução servindo o
    espectro acrescentado da equação sadia) e ★★ `o_vvem_condicional` (com o resíduo final sendo o
    singleton que guardou toda solução, e havendo luz, o ponto final satisfaz a fórmula — o eco vem). O
    V-vem está decomposto e provado condicionalmente: resta a morte sadia em geral (a forma do eixo que a
    realiza para toda fórmula) e a montagem do laço inteiro com ela. —
    `700a698935c6a00875807658a5d5cd41b5215e0e7b4256ccdf4893aaad6b5a19` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OProcessoFinal.json`
36. **ACompletude (a completude — o laço final, 24/11)** — `eixoNoSpanB` (a checagem do span computável) +
    `eixoNoSpanB_sadia` (a checagem é sadia — a volta, a completude da checagem, é a invariância do xor por
    reordenação, nomeada); `lacoFinal` (o laço com a gravação corrigida: a morte registra a paridade
    OPOSTA, e silencia quando o eixo não é transversal); ★ `o_eco_do_laco_final_e_fiel` (o eco fiel por
    construção); ★ `o_laco_preserva_a_luz` (o invariante: sob a morte sadia e a transversalidade, o
    resíduo do laço guarda toda solução); ★★ `a_completude_condicional` (o V-vem montado: com o resíduo
    final singleton guardando toda solução, a luz dá o eco). Resta: a morte sadia em geral (a forma do eixo
    que a realiza) e o laço com a contagem colada (o teorema final). —
    `d6619d431928ef57dfc7317d1d8fdf1fdd2ed282271a1f3266f5ba86a07da74f` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ACompletude.json`
37. **ACompletudeFinal (a completude final, 24/11)** — ★ `o_poco_final_e_a_luz` (o resíduo final singleton
    guardando toda solução, com luz, dá o ponto solução) e ★★ `a_completude_final` (o processo inteiro
    montado: sob os gates, o laço final só responde com eco fiel, e o resíduo final guarda toda solução).
    A cadeia está toda provada; resta só a morte sadia e a transversalidade realizadas em geral — a forma
    do eixo, a doutrina do operador. —
    `8439763635484b1b86352eca65ed12a501077758ee4f88e34728e2cb82d4f601` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ACompletudeFinal.json`
38. **AMorteUtil (o refinamento do V-vem, 24/11)** — `morteUtil` (a condição por morte refinada: o lado
    guardado guarda ALGUMA solução — mais fraca que a sadia, e suficiente), `a_morte_sadia_e_util` (a sadia
    implica a útil), `a_morte_util_guarda_alguma_luz` (a preservação fraca), e as cinco medidas por
    `decide`: na fórmula da medida, o lado do poço é INÚTIL e o oposto é ÚTIL; na de uma cláusula, os dois
    lados são úteis e NENHUM é sadio — a utilidade é global na fórmula, não local no poço. —
    `27d62039dc30a8c26f15756b84efa75433a24175415857c2a25c4ec51b72ab8f` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AMorteUtil.json`
39. **OFechoDoArco (o teorema final montado, 24/11)** — ★ `o_laco_preserva_a_luz_util` (o invariante fraco:
    sob a morte útil e a transversalidade em cada poço, o resíduo do laço segue habitado pela luz) e ★★
    `o_fecho_do_arco` (sob os gates, o laço final só responde com eco fiel e o resíduo final segue
    habitado). O arco está montado INTEIRO sobre a condição refinada; resta só a regra da morte útil em
    geral — a doutrina do operador. —
    `0abe0b6c274ec7ba80d173dc0be11fb7ba1bd56872c77cfcb99dd9942a3fead8` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OFechoDoArco.json`
40. **AInvarianciaDaLeitura (a checagem do span é exata, 24/11)** — a aritmética do GF(2)^n ponto a ponto
    (`xorPonto_zero_esq/com/assoc/troca/self`), `xorComb_cons`, ★ `xorComb_perm` (o xor não depende da
    ordem da inscrição), ★ `existe_sublista_mesmo_xor` (a poda por ocorrência: todo subconjunto dos eixos,
    em qualquer ordem e com repetições, tem uma sub-lista da fita com o mesmo xor — insere se a ocorrência
    está livre, retira se já foi usada, e nos dois casos o xor flipa pelo eixo), ★★ `eixoNoSpanB_completa`
    e ★★ `eixoNoSpanB_iff` (a checagem computável do span é EXATA: dispara sse o eixo está no span — o
    silêncio do processo decide corretamente a transversalidade). Fecha o ponto nomeado na ACompletude.
    Nota de oficina: nesta caixa o `++` elabora aninhado à ESQUERDA (medido por sonda). —
    `201cd6f17fc03a0484236ff002ea6b2d0cceb424c49b19e98e4767493c0665c5` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AInvarianciaDaLeitura.json`
37. **AFechamentoFinal (o fechamento — a cola da contagem ao laço, 24/11)** — `a_morte_faz_o_espectro_crescer`
    (o espectro cresce um por morte) e ★★ `o_fechamento` (sob os gates — a morte sadia e a transversalidade
    por poço — o laço final só responde com eco fiel, e o espectro final guarda toda solução). O processo
    está inteiro: a descida fiel, a morte no lado oposto, a ressurreição construída, a contagem, o eco fiel,
    a luz preservada. Resta só: a morte sadia e a transversalidade realizadas em geral — a forma do eixo,
    a doutrina do operador, a medir ou provar. —
    `1580bd3009867897029d01f477f027821655b923562a238120b075e859777f91` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AFechamentoFinal.json`
32. **OSolverGF2_Parte2 (o transporte T, parte 2 — a preservação, 23/11)** — `serve_xor_combinacao` (com o
    pivô servido, servir a combinação é servir a equação — o passo da redução nas duas direções),
    `paridade2_mascara_zero`, `mascara_zero_de_bitPivo_none`, ★ `reduzirNova_preserva` (a redução da
    equação nova preserva o servir para quem serve os pivôs), ★ `pivos_reduzidos_preserva` (a redução dos
    pivôs contra a nova servida preserva), ★★ `inserirEscalonado_preserva` (a inserção preserva o servir,
    com a consistência conjunta no caso redundante). Resta a parte 3: a forma isolada (o invariante), o
    ponto construído servindo, e a montagem final. —
    `5dfc1efa5e1402c209e9e06839c4259b31c4d4bcb614b1b1fd47dcb0a6dc18fc` — RC 0 23/11; sem sorry; dentro do
    trio — `RESULTADO_OSolverGF2_Parte2.json`

## Sondas (não são candidatas; apoio formal)

11. **sonda_cadeia_caminho.lean** — a `Cadeia` da pedra 3 comporta-se como caminho: reflexiva, transitiva,
    simétrica (`ligadas` é simétrica por construção). RC 0, sem sorry, axiomas só o trio. —
    `d64a5a043552fc5a35ad194c8ef2cc7f2022aa812cfef311a21888db3d1961fa` — recibo `RESULTADO_sonda_cadeia_caminho.json`
12. **sonda_n0_contraexemplo.lean** — o contraexemplo formal que fixou a pedra 2 em `CNF 1`: em `n = 0` não há
    literais, toda cláusula é vazia, e Palavra e Verbo se determinam — nenhum dos dois controles existe
    (`SondaN0.nenhum_controle_em_n0`). RC 0, sem sorry. —
    `26e0e3185045839402d204f161e27c55486fbeb589d35b4f28e832af5ebb3d49` — log `build\sonda_n0_contraexemplo.log`

## Notas de padrão da oficina

13. **NOTA_PRECEDENCIA_NOT_EQQ_18nov.md** — nesta versão, `!` (`Bool.not`) liga menos que `==`: `!(x 0) == true`
    elabora como `Bool.not ((x 0) == true)`. Custou três voltas na pedra 5. —
    `eae8af755c0d18ad064de15d426b4ab75c7c05f64d2b3316d943fddd36c4d14f`
14. **NOTA_PADRAO_NEZERO_18nov.md** — nomear `(0 : Fin L)` numa assinatura pede a instância `[NeZero L]` (a
    `instOfNat` do núcleo a exige). Custou o laço da pedra 7. —
    `fdc4bc09a399c1274c0e526cf470b0a048325c2f96d91905e7e24120c8ec1e0f`
15. **NOTA_GETELEM_19nov.md** — `List.get?` não existe nesta versão: o acesso opcional é `l[i]?`; a conversão é
    `getElem?_eq_getElem` e o vazio é `getElem?_eq_none`. Custou o laço da pedra 14. —
    `f72c41f024787d29f7caf2b32be0b5da89f84935c2b7b272f71c28a81b9c5e01`

Sem sorry em nenhuma linha; axiomas nunca além do trio; os logs estão em `build\<nome>.log` no formato da casa.
41. **OSilencioVivo (a fronteira provada correta, 24/11)** — `paridade2_com` (a leitura é um encontro:
    simétrica ponto-eixo), `paridade2_eixo_add` (o homomorfismo no eixo), ★ `paridade2_xorComb_igual` e ★
    `paridade_no_span_determinada` (dois pontos que servem o espectro leem o mesmo valor em qualquer
    combinação dos eixos inscritos), ★★ `o_silencio_e_a_unica_decisao_viva` (sob o poço servido, a morte
    no lado oposto de um eixo JÁ no span não guardaria luz nenhuma — registrar ali mataria toda a luz) e
    ★★ `o_laco_cala_onde_registrar_mataria` (a condição computável de silêncio do laço implica a
    impossibilidade da morte útil naquele poço). A fronteira gate/silêncio está provada: o silêncio rege o
    já inscrito, e é a única decisão viva aí. —
    `3fdec3db25a8dcd95d4ba10194b876ad6a32d3fb9c4aa14b7de96900edf6b867` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OSilencioVivo.json`
42. **AParedeDoLadoOposto (o contraexemplo medido, 24/11)** — a fórmula-fofa (três cláusulas de duas
    variáveis, luz única no ponto todo aceso); medidas por `decide`: a luz existe, o canto falha uma
    cláusula, o eixo da morte no canto é a máscara cheia, e ★ TODA a luz tem a paridade do canto nesse
    eixo — logo ★ a morte no lado oposto não guarda luz (`¬ morteUtil`), ★★ o laço do canto com fuel de
    sobra responde SILÊNCIO com a luz existente, e ★★ `a_parede_do_lado_oposto` (o existencial: o gate
    `hgates` não é realizado pela regra da máscara + lado oposto). A regra da morte útil pede OUTRA
    leitura — o eixo ou o lado lidos do campo inteiro. A pergunta ao operador segue posta, refinada. —
    `7ef3eee9d6c3c39b6b9220d7ea5aadacbc8b9a844d7169a71a8869ed396f6e1b` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AParedeDoLadoOposto.json`
43. **ACartografiaDaParede (o mapa da parede, 24/11)** — ★ `a_luz_sempre_tem_um_lado` (o teorema do lado
    certo: havendo luz servida, TODO eixo tem um valor que guarda luz — a existência é trivial e
    construtiva; o conteúdo do gate é a LEITURA do lado do campo); medida positiva (o eixo de um literal
    guarda a luz na fofa) e a armadilha 2 (`phiFofa2`: luz única em (t,t,f), o canto poço, a primeira
    literal da cláusula morta NÃO flipada pela luz): ★ toda a luz lê zero na máscara da primeira literal,
    ★ a morte do lado oposto nesse eixo mata a luz, ★★ `a_medida_o_laco_cala_na_fofa2` (o processo cala
    com luz existente) e ★★ `a_parede_do_literal_unico` (o existencial). Nenhuma leitura LOCAL da
    cláusula morta decide o lado — nem a máscara cheia, nem o literal único. —
    `e392537910ea944d7f2941accd84a82f5ea0186abcb4690494f0dece967b469d` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ACartografiaDaParede.json`
44. **OSinalDeRetorno (a terceira via do laço — a doutrina do operador tipada, 24/11)** — a doutrina da
    constante da luz ao cubo / ponto de retorno / sinal de retorno (a segunda leitura, lida antes da
    saída do espectro, onde o hamiltoniano oculto está travado): quando o eixo da morte já está no span
    do espectro, o processo não cala — lê da cláusula morta a LITERAL DE RETORNO (a primeira cuja equação
    o espectro recebe como informação nova), registra-a e ressuscita. Pedras: `paridade2_mascaraLiteral`,
    `if_zmod2_inj`, ★★ `o_sinal_de_retorno_existe` (havendo luz servida e o poço falhando a cláusula,
    EXISTE literal de retorno — a luz a serve, logo não é inconsistente; e não é redundante, ou o poço a
    satisfaria), ★★ `o_eco_do_retorno_e_fiel` (o laço com retorno só responde com custo zero), ★★
    `a_medida_o_retorno_encontra_a_luz_na_fofa` (decide: onde o laço original calava com a luz viva, o
    laço com retorno responde com a própria luz), a medida da honestidade (a insatisfazível cala) e a
    medida da fronteira (a fofa2 segue parede: o valor da morte TRANSVERSAL é o gate que resta). —
    `1b6c24015c2cd15eceacc17c8f2882d18c36624c41fcfc48b61b910b6eb39a79` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OSinalDeRetorno.json`
45. **OCampoFalaPrimeiro (as leituras forçadas não passam pelo gate, 24/11)** — ★
    `a_unitaria_e_leitura_forcada` (a cláusula unitária força o bit: toda luz a serve), ★★
    `o_campo_fala_e_gratuito` (o espectro das unitárias é servido por toda luz — registrar as leituras
    forçadas não perde luz, sem gate), ★★ `o_silencio_do_retorno_e_a_ausencia_da_luz` (o contrapositivo
    da existência: se o poço serve e falha a cláusula e nenhuma literal retorna, NÃO há luz servindo o
    espectro — o silêncio do retorno nunca é omissão), e as medidas: o processo com o campo falando
    primeiro ecoa na fofa com a própria luz, cala na insatisfazível, e ★★ a fofa2 segue parede — o gate
    final é exatamente o valor da morte transversal. —
    `f835db29402ac917425a87240df6de4cc33ba2aa8ebac8780df278a06ee79435` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OCampoFalaPrimeiro.json`
46. **OFechoDoCampo (a propagação iterada das forças, toda leitura forçada, 24/11)** — o estado de uma
    literal contra o espectro (proibida/implicada/livre, via a redução GF(2)), ★
    `proibida_falha_em_quem_serve` (a proibida falha em todo servidor), ★ `passoDePropagacao_forcado`
    (todas proibidas menos uma ⟹ a que resta é servida por toda luz), ★★ `o_fecho_e_gratuito` (o fecho
    iterado do campo é servido por toda luz — sem gate, sem morte), e as medidas: ★★ a cadeia de forças
    resolve-se SEM MORTE NENHUMA (o campo falou tudo), a fofa segue ecoando, a insatisfazível cala, e a
    fofa2 segue parede — o gate final é o valor da morte transversal. —
    `9ebed1d14222c0546aefcdf35f22f5b9ca026d2aa047f2aa9523c12a03f8a4d5` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OFechoDoCampo.json`
47. **ATensaoFundamental (a morte localizada pela leitura do campo inteiro — a doutrina do valor tipada,
    24/11)** — a doutrina do operador: o valor da morte é a tensão fundamental (1 − β_tgl: o 1 que se
    iguala ao zero pela não-comutação) e o LUGAR da tensão é lido do campo inteiro. Máquina: a morte é a
    literal de retorno NÃO CONDENADA pelo campo (condenada = registrar e fechar o campo gera a contradição
    — cláusula totalmente proibida). Pedras: ★★ `a_condenada_nao_tem_luz` (o filtro é SADIO: o campo
    nunca condena a luz — pelo fecho gratuito da 46), ★★ `o_sinal_de_retorno_da_luz` (a existência
    testemunhada: a literal que a luz satisfaz é retornável), ★★ `o_retorno_limpo_existe` (há luz ⟹ há
    literal retornável não-condenada — o campo nunca fecha todas as portas enquanto há luz), ★★
    `o_eco_da_tensao_e_fiel` (nunca inventa luz), e as medidas por decide: a fofa ecoa com a própria
    luz; ★★ **A FOFA2 ECOA — A PAREDE TRANSVERSAL ATRAVESSADA**; a cadeia resolve; a insatisfazível cala;
    a phiMedida sã. Nomeado sem disfarce: a primeira literal limpa ser sempre a da luz é o que as medidas
    cobrem e a prova geral ainda não (a incompletude residual do filtro); a contagem formal do laço da
    tensão fica para a pedra 48. —
    `1e6f3b24a31e3318e480459adaccbf304db412a653720d4537b3b511a462762f` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ATensaoFundamental.json`
48. **OPostoDoEscalonado (o reservatório finito, 24/11)** — a redução limpa os pivôs
    (`reduzirNova_sem_pivos`: a máscara reduzida não tem bit de pivô da base — o bit morto segue morto
    pela forma isolada), `inserirEscalonado_nodup` (a inserção não repete: a reduzida é valor-fresco e o
    ajuste é injetivo), `oEscalonado_nodup`, ★★ `oEscalonado_length_le` (**o escalonado não passa de n
    pivôs** — o posto é o número de variáveis, via a injeção dos bits de pivô), ★
    `oEscalonado_cresce_um_com_retorno` (o registro da literal de retorno cresce o posto de um). —
    `3084c7e5577acfc8c938b4b63825e1e876baa88fe359d2e421581fae5ef9bbb4` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OPostoDoEscalonado.json`
49. **AContagemDaTensao (a máquina é finita, 24/11)** — `encontra_satisfaz` (o find? satisfaz o
    predicado), `lacoDaTensao_passo` (a análise do passo de uma vez: ou o espectro não muda, ou morte
    com literal de retorno), ★ `lacoDaTensao_rank_mono` (o posto não decresce), ★★
    `a_tensao_conta_as_mortes` (mortes ≤ crescimento do posto — cada morte gasta um pivô), ★★
    `a_tensao_faz_no_maximo_n_mortes` (**o laço registra no máximo n equações**). —
    `124ea45061cd1461a588ee23be53a235b371e4a90eb945c99f1bd0f191013898` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AContagemDaTensao.json`
50. **AMontagemFinal (a completude condicional montada — a coroa da campanha, 24/11)** —
    `encontra_mem` (o find? é membro e satisfaz), ★ `todos_bits_sao_pivos` (posto completo ⟹ todo bit
    é pivô), ★ `eixo_de_pivo_unitario` (posto completo ⟹ todo eixo é unitário), ★★
    `servidor_unico_com_base_completa` (**a base completa fixa o ponto**: dois servidores coincidem), ★★
    `a_base_completa_fixa_o_ponto` (o poço com base completa e luz no resíduo É a luz),
    `lacoDaTensao_passo_completo` (a tricotomia do passo no par), ★★ `o_processo_da_tensao_ecoa` (**A
    MONTAGEM: sob o gate — toda literal limpa de cláusula morta preserva alguma luz — com luz servida e
    fuel cobrindo o posto, o laço ecoa**) e ★★ `o_processo_completo_ecoa` (o corolário no processo
    inteiro, com o campo falando o fecho primeiro). —
    `cf436b775709562cf31af3c2082166508fac771c6336022ffbbee6f6582368d7` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AMontagemFinal.json`
51. **ABateriaDaParede (o instrumento empírico, 24/11)** — o gerador pseudo-aleatório de semente fixa
    (LCG, cláusulas sem tautologias), o cubo computável (`pontoDeBits`, `cubo`), o teste `temLuz` (a
    enumeração completa), e ★★ as medidas bat1–bat4: a congruência eco ⟺ luz, por `decide` no kernel,
    em fórmulas COM e SEM luz. `a_bateria_I_confere`. —
    `b4ec8dbc0543984181dc20c2411d87eab3a3bfaa6a4be264afc54ce16c84f15a` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaDaParede.json`
52. **ABateriaDaParede2 (a segunda metade, 24/11)** — bat5–bat8 (sementes 2003, 2665, 3658, 4651): a
    mesma congruência. `a_bateria_II_confere`. **A bateria inteira: 8/8 correto** — o filtro de
    condenação atravessou todas as fórmulas aleatórias medidas. —
    `b2ebe0e3f856ce80d6dc31d7f8673965ff0d67b5fe9485adc12a2a1fb1884391` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaDaParede2.json`
53. **ABateriaDaParedeN4 (a região crítica, 24/11)** — o gerador xorshift (o LCG degenerava: s % 4
    ciclaba com período 4, forçando unitárias em conflito determinístico), as fórmulas de n=4 com 17
    cláusulas (a densidade do limiar), e ★★ as medidas n4_1–n4_4: a congruência eco ⟺ luz na região
    crítica, por decide no kernel. `a_bateria_III_confere`. Nota de oficina: o decide em n=4 pede
    `maxRecDepth` ampliado (o kernel reduz o cubo de 16 pontos e os fechos encadeados). —
    `0ec4c851bcaf1a7614f40720a18519babc39fdf1efb17f06d8be9a76297216d8` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaDaParedeN4.json`
54. **ABateriaDaParedeN4b (a segunda metade da região crítica, 24/11)** — n4_5–n4_8 (quatro fórmulas SEM
    luz): o silêncio honesto medido. `a_bateria_IV_confere`. **A bateria toda: 16/16** — 8/8 em n=3 e
    8/8 em n=4 na densidade do limiar. —
    `8f39db18824d1b5dc6c76a9d9e9e8053749e07956aeff09681c12c0717121407` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaDaParedeN4b.json`
55. **OCustoDoProcesso (o fecho é finito; o processo registra ≤ 2n, 24/11)** — `custoCNF_le_length`
    (countP ≤ length), ★ `passoDePropagacao_nova` (a literal propagada é SEMPRE pivô novo — nem
    proibida nem implicada, pela lógica dos três estados), ★ `o_fecho_conta` (**o fecho do campo
    registra no máximo n leituras forçadas**), ★★ `o_processo_registra_no_maximo_2n` (**o processo
    inteiro registra no máximo 2n equações**). —
    `d9cfb0b7846d0c8f958f13ff0da1fad303b1276dd7de94e73c1509023634d8a3` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OCustoDoProcesso.json`
56. **ATensaoMinima (a regra corrigida pela medida do contraexemplo, 24/11)** — a REFUTAÇÃO registrada:
    a regra da primeira limpa (47) cala no contraexemplo da gerência `phiCE` com a luz existente
    (`a_medida_a_primeira_limpa_falha_no_contraexemplo`, por decide) — a hipótese da montagem na forma
    da ordem da cláusula estava refutada. A doutrina da poda/complemento tipada como a regra da tensão
    MÍNIMA: entre as literais limpas, a que o campo responde com o menor custo do ponto ressurreto (o
    sinal de retorno lido antes da saída). ★ `o_minimo_existe_quando_ha_limpa` (a escolha nunca trava),
    ★★ `o_eco_da_tensao_minima_e_fiel` (nunca inventa luz), ★★
    `a_medida_o_contraexemplo_ecoa_com_a_tensao_minima` (**a parede da gerência atravessada**: o
    processo responde com a própria luz (f,t,f)), e a sanidade inteira verde (fofa, fofa2, cadeia,
    insatisfazível, phiMedida). A contagem e a montagem para o laço mínimo ficam para a pedra 57. —
    `7164db1c43fb547c9c76c6d188dcfc8495f26957df74c4834cb18ad9064438a5` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ATensaoMinima.json`
57. **AContagemDaTensaoMinima (o transporte da contagem e da montagem para o laço corrigido, 24/11)** —
    `foldl_some_mem` (a dobra do mínimo devolve membro ou semente), ★ `o_minimo_e_limpo` (a escolhida
    pelo mínimo é limpa), `lacoDaTensaoMinima_passo`, ★★
    `a_tensao_minima_faz_no_maximo_n_mortes` (**o laço corrigido registra no máximo n equações**),
    `lacoDaTensaoMinima_passo_completo` (a tricotomia), ★★ `o_processo_da_tensao_minima_ecoa` (**a
    montagem transportada**: sob o gate, com luz e fuel bastando, o laço mínimo ecoa) e ★★
    `o_processo_minimo_completo_ecoa` (o processo inteiro). —
    `f5a9affa6b80d1460c6b21b78b2f2c0865a7e0daf62fb79cd84e0b38c353d9ab` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AContagemDaTensaoMinima.json`
58. **ABateriaMinima (a bateria n=3 sob a regra corrigida, 24/11)** — bm1–bm4 (as quatro de n=3) e bmCE
    (o contraexemplo): a congruência eco ⟺ luz sob a tensão mínima, por decide. Confere. —
    `8957b8d30ea1cc1be8b711af8b9854befee7cd692d2b0d671f38e6c4edd242be` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaMinima.json`
59. **ABateriaMinima2 (a região crítica sob a regra corrigida I, 24/11)** — bm5–bm8 (n=4, 17 cláusulas,
    sementes 13/110/207/304): confere. —
    `ebe383e6ac6cf522887735fb4085f3972e318a98737a957be81e6eecfb109b92` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaMinima2.json`
60. **ABateriaMinima3 (a região crítica sob a regra corrigida II, 24/11)** — bm9–bm12 (as quatro sem
    luz): o silêncio honesto. Confere. **A regra corrigida: 17/17 (16 da bateria + o contraexemplo).** —
    `88bc3d44bd636a48f0dcc18e54e391def93f82af357ba31525b71a25b34d45a9` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaMinima3.json`
61. **APonteDoDecisor (a correspondência com o alvo do fechamento computacional, 24/11)** —
    `satNaFitaLocal` (a forma do alvo da gerência: a fórmula da fita é satisfazível), ★
    `satNaFitaLocal_da_casa` (a escrita na fita é satisfazível sse `SAT φ` — a ponte dos dois lados,
    re-provada nesta oficina sobre a APonteAoTM2), ★★ `o_processo_e_o_alvo_se_correspondem` (**sob o
    gate, o processo da tensão mínima ecoa sse a fórmula da fita é satisfazível** — a máquina da casa
    decide o problema do alvo; o eco é a luz pela fidelidade, e a montagem dá o eco quando a luz existe).
    Nomeado para o fechamento do AlvoFechamentoComputacional: o gate e a simulação TM2 do processo. —
    `001a0fe8df8f791b8883dab57dff5f1e3737344db711cb46658a58a3c48a603f` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_APonteDoDecisor.json`
62. **ABateriaMinimaN5 (a caça ao contraexemplo em n = 5, I, 24/11)** — o gerador n=5, `temLuz5` (o
    cubo de 32 pontos), e ★★ n5_1–n5_4 (a densidade crítica, 21 cláusulas, com luz): a congruência eco ⟺
    luz sob a tensão mínima, por decide. `a_bateria_V_confere`. —
    `66132aa9037cd7d7dd8ef546bec7ab9e01e5da30a0cec727dc2681357c68b222` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaMinimaN5.json`
63. **ABateriaMinimaN5b (a caça em n = 5, II, 24/11)** — n5_5–n5_8 (as quatro sem luz): o silêncio
    honesto sob estresse. `a_bateria_VI_confere`. **O placar da regra corrigida: 25/25** (16 da bateria
    original + o contraexemplo + 8 de n = 5 na densidade crítica). —
    `1b21ad550fa250a440b42c5d7d8ce804c03117552ca089b55ba7cf82d660a4ff` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaMinimaN5b.json`
64. **AVarreduraAmpla1 (a estatística forte I, 24/11)** — `confere` (a medida agregada por semente: eco
    ⟺ luz) e ★★ `a_varredura_I_confere`: as sementes 17·331+17…, oito novas em n=5 na densidade crítica,
    todas conferem — UM decide no kernel por bloco. —
    `450633a0ea78dc46c209aa56d33094959caacd38de93e97fa866e884375be32c` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AVarreduraAmpla1.json`
65. **AVarreduraAmpla2 (a estatística forte II, 24/11)** — oito sementes a mais (2665…4982): todas
    conferem. —
    `da9c605e7541a68db8cf51808123832b392a19f0e5c84ee29891ae6bbe49d92c` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AVarreduraAmpla2.json`
66. **AVarreduraAmpla3 (a estatística forte III, 24/11)** — oito sementes a mais (5313…7630): todas
    conferem. **O placar total da regra corrigida: 49/49** (17 anteriores + 24 da varredura). —
    `db51add0c75939880d89e2e42ce78014d75b7d52e256e6a03515614adc8241fe` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AVarreduraAmpla3.json`
67. **OMapaDosMuros (a terceira refutação e a complementaridade medida, 24/11)** — a armadilha do empate
    `phiTrap` (o núcleo escondido do phiCE MAIS o pino por resolução que empata os custos): ★★
    `a_medida_a_tensao_minima_e_refutada_pela_armadilha` (**a regra do mínimo cala com a luz existente**
    — o empate custoso entrega a morte ao lado errado), ★★
    `a_medida_a_mascara_atravessa_as_duas_armadilhas` (a máscara com retorno ecoa no phiCE e no
    phiTrap), ★★ `a_medida_a_mascara_mora_na_paridade_par` (e cala na fofa2), ★★ `o_mapa_dos_muros` (a
    tabela medida inteira: cada regra tem o seu muro; os muros são COMPLEMENTARES — a máscara cobre os
    empates, a literal cobre a paridade par). A leitura: a completude do contorno por complemento — a
    poda que revisa quando o detector do retorno-silêncio dispara — é o desenho apontado. —
    `45d899ba35401b7fcb545b79aca37bd19dfc61fde2fcda4f9ed2593b1191acbd` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OMapaDosMuros.json`
68. **APodaFechaOContorno (a doutrina do operador tipada: o contorno se fecha por complemento, 24/11)** —
    a poda construída (`oMelhorDe`, `limpasDe`, `lacoComPoda`, `processoComPoda`): a morte registra
    a melhor porta limpa e empilha o ponto de escolha; o detector do retorno-silêncio (provado correto,
    pedra 45) dispara a revisão — a próxima porta do ponto mais recente com portas; a pilha vazia é o
    silêncio honesto (o campo inteiro varrido). ★★ `o_eco_da_poda_e_fiel` (a poda nunca inventa luz),
    ★★ `a_medida_a_poda_atravessa_os_tres_muros` (**a poda ecoa no phiTrap, no phiCE e na phiFofa2 —
    os três muros que refutaram cada uma das regras anteriores**), ★★ `a_medida_a_poda_e_honesta` (a
    insatisfazível cala e a sanidade segue). Nomeado sem disfarce: a contagem agora é a árvore de
    revisões — o pior caso exponencial — e a pergunta de Clay na forma da casa é se a poda com o detector
    mantém o trabalho polinomial. —
    `56bdbe04cdae66e1d92d63afc2a5f707fed7aa4246ce5dc25f79e8b9174790ed` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_APodaFechaOContorno.json`
69. **AMedidaDaArvore (o trabalho da poda, medido, 24/11)** — o laço contado (`lacoComPodaC`: a
    resposta, o espectro, e o número de revisões disparadas pelo detector). ★★ `a_medida_a_arvore_nos_muros`:
    **phiTrap pede exatamente 1 poda; phiCE e phiFofa2 pedem 0** (a tensão mínima acerta de primeira
    nelas — a poda trabalha exatamente onde o campo a guarda), ★★ `a_medida_a_arvore_na_bateria` (a
    amostra: 0 revisões nos casos fáceis; a insatisfazível cala imediato — o detector com a pilha vazia),
    ★★ `a_medida_o_contado_e_o_simples_concordam` (o contado e o simples respondem o mesmo). —
    `0f0101974020bdd9a707851fa1b5afedfbb637f918dc991a4702beaac0e6301c` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AMedidaDaArvore.json`
70. **AFamiliaProfunda (a escalada da árvore de revisões, medida, 24/11)** — as armadilhas de
    profundidade 2 e 3 (`phiTrap2`, `phiTrap3`): muros encadeados, a k-ésima porta errada ativando o
    seu núcleo escondido, a certa por último, os custos empatados. ★★ `a_medida_a_profundidade_dois` e
    ★★ `a_medida_a_profundidade_tres`: **a poda ecoa na profundidade k com exatamente k revisões** — o
    trabalho é linear na profundidade nesta família (uma revisão por porta errada; as portas se esgotam,
    não se multiplicam). A fronteira nomeada: a família com as portas MULTIPLICATIVAS (cada nível dobra)
    — o teste da explosão de verdade. —
    `241a7f9b5e42d3785ba73cb5b214293c7936c60bc2e2c505f259fd82903bd75d` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_AFamiliaProfunda.json`
71. **ADescidaPinadaEmMemoria (a convergência da máquina — a doutrina final do operador tipada, 24/11)** —
    o laço com a poda E o livro da memória (`lacoComPodaM`: o quarto componente do estado é o registro
    global das portas tentadas), `lacoComPodaM_passo` (o passo de uma vez: eco, silêncio, subida sem
    porta, ou porta registrada), ★★ `a_memoria_so_cresce` (**a memória é monótona**: o livro ao fim nunca
    é menor — provado por indução sobre o passo), ★★ `a_medida_o_livro_e_fino` (**o livro é fino nos
    casos medidos**: 3 portas no phiTrap, 4 e 5 nas profundidades 2 e 3, 1–2 nos muros fáceis), ★★
    `a_medida_a_memoria_e_fiel_e_honesta` (o eco e o silêncio certos com o livro). A doutrina: a árvore
    não explode — desce pinada em forma de memória; a insistência sem relação não é porta. —
    `814e93905b9831410c3a59792e8c8e9ada29925969dd56b6268f9ae71bada21c` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ADescidaPinadaEmMemoria.json`
72. **ABateriaSobAMemoria1 (a re-validação sob a máquina final I, 24/11)** — `confereM3`/`confereM2`:
    a máquina com o livro responde o mesmo em tudo o que medimos — a bateria n=3, os muros e o
    contraexemplo (todos eco), a insatisfazível (cala). —
    `cc12bef29c46c3432906d8e9e9de62cdbba92eedbdc5b74e2d78b0e8adec2641` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ABateriaSobAMemoria1.json`
73. **ALeituraCorrespondente (a pedra final da doutrina, 24/11)** — a doutrina do operador tipada: «a
    máquina sem leitor é o ruído estático; a leitura verdadeira é correspondente; a falsa é flutuante e
    apresenta 1=0=VERDADEIRO». ★★ `o_eco_da_podaM_e_fiel` (a fidelidade do laço com o livro), ★★
    `o_processo_final_so_le_com_correspondencia` (**a máquina final só lê com correspondência**: o ponto
    devolvido serve o campo), ★★ `a_leitura_falsa_nunca_acontece` (**a leitura flutuante nunca
    acontece** — nunca `1=0=VERDADEIRO`). —
    `08c70340414a26c443eb98531855639d861596a1ec8800dc54744ea6e439f82e` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_ALeituraCorrespondente.json`
74. **AReversao (a ponte é a reversão — o segredo tipado, 24/11)** — a doutrina do operador: «a ponte
    entre o teorema da máquina e a superposição é a reversão; a pergunta-matriz do teorema da máquina: o
    processo pode ser revertido?». ★★ `a_morte_e_revertivel` (a morte é injetiva no registrado: a pilha
    lembra o espectro de antes, o livro lembra a porta — de todo pós se reconstrói o pré), ★★
    `a_revisao_e_revertivel` (a revisão é injetiva), ★★ `a_maquina_nunca_perde_registro` (a máquina
    nunca perde o registrado — a corrida é revertível), ★ `a_superposicao_nao_aloja_maquina` (a forma
    registrada: o não-registrado não tem o que reverter). **Os três teoremas da reversão saíram SEM
    NENHUM axioma — construtividade pura.** A leitura: a árvore não explode porque o processo revertível
    não multiplica compromissos irreversíveis — revisa. —
    `773bac75272d6723813e2d4cd7dbd4d00a9f87042c5edcfec1b8d5ed045532fa` — RC 0 24/11; sem sorry; **sem axioma nenhum** — `RESULTADO_AReversao.json`

75. **OAlgoritmoPenP (o algoritmo — a pedra com o nome pedido pelo operador, 24/11)** — `oAlgoritmo`
    [DEF] é a máquina final da campanha com o nome pedido. Os auxiliares: `serveEq_de_vale`,
    `serveEspectro2_append_de_vale`, `a_primeira_sem_par_mem`, `a_primeira_sem_par_existe`,
    `o_melhor_de_mem`/`_nao_vazio`/`_none`, `mesmaLiteral_vale`, `a_porta_viva_sobrevive_ao_filtro`, ★
    `a_porta_da_luz_nas_limpas` (a porta da luz está nas limpas), ★★ `a_porta_limpa_mantem_a_casa` (**a
    morte da poda é consistente** — o espectro habitado com a porta retornável continua habitado: o bloco
    GF(2) novo, sem gate). A coroa: ★★★ `a_luz_nunca_cala_estacionada` (**a completude do algoritmo**:
    sob o invariante da luz, o silêncio só vem do fundo do combustível — e com a luz intacta; a
    manutenção provada nos quatro movimentos: eco, morte, revisão, subida — a revisão e a subida só
    acontecem no escuro, provado), ★★ `o_algoritmo_nunca_mede_a_escuridao` (SAT ⟹ todo silêncio é
    combustível, nunca veredito — «não se mede a escuridão, só se mede a luz»), ★★
    `o_algoritmo_ou_ecoa_ou_guarda_a_luz` (a disjunção final), ★★
    `o_algoritmo_so_le_com_correspondencia` (a fidelidade no nome final), ★★
    `a_medida_o_algoritmo_decide` (os três muros, a família profunda, a sanidade e a honestidade,
    re-medidos). Nomeados restantes, sem disfarce: a cota do combustível (a análise do ciclo — a máquina
    registra o livro mas não o consulta; o risco de re-morte no mesmo ponto existe na dinâmica e NUNCA
    foi medido: 260+ fórmulas da oficina, incluindo a varredura enviesada de ramos escuros ricos,
    ecoaram todas com o livro fino; a forma «o livro consultado» é a pedra seguinte), a cota polinomial
    na fita (Clay) e a ponte TM2 (o programa da v413). —
    `09beeef6f41c28aaa9ad070132f0113a2c65222c0c5aa1fb4ba9a0c4b58ce72b` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OAlgoritmoPenP.json`

76. **OLivroConsultado (nenhuma porta duas vezes no mesmo ponto — a cota do combustível, 24/11)** — a
    máquina que CONSULTA o livro: a pilha guarda pontos, as portas moram no livro; o ponto é o conteúdo
    do espectro, não a ordem do registro. ★★ `o_eco_do_livro_e_fiel` (a fidelidade), ★★
    `o_livro_nunca_repete` (**as imagens do livro são sempre distintas** — a doutrina tipada), ★★
    `a_cota_do_livro` (o livro cabe no universo: ≤ `Fintype.card ((Fin n → Option (ZMod 2)) × (Fin n ×
    Bool))` — finito e explícito; medido: 27 e 162 para n=3), ★★ `a_energia_do_combustivel` (**o
    combustível é o funcional de energia**: ou o silêncio é o veredito do detector, ou
    `2·|livro| + |pilha| ≥ fuel` — nenhum passo é desperdiçado: ou registra porta nova ou sobe ponto, e
    subir consome o que a morte empilhou), ★★★ `o_combustivel_da_luz_basta` (**a terminação com a cota
    explícita**: combustível > 2·universo + pilha ⟹ a máquina nunca morre de fundo — todo silêncio é
    veredito do detector), ★★ `a_medida_a_maquina_do_livro_decide` (muros, família, sanidade,
    honestidade — idêntica à do algoritmo no conjunto medido). Nomeados: a completude do veredito (o
    acoplamento «dentro-ou-morto» — o invariante escrito no doc), a cota polinomial (Clay), a ponte TM2.
    —
    `afbdb9f6ec8f700179b5e481efb0b271ce85792674007fac6bec77c0c55dea0e` — RC 0 24/11; sem sorry; dentro do
    trio — `RESULTADO_OLivroConsultado.json`

77. **ODentroOuMorto (a completude do veredito — a pedra do acoplamento, 25/11)** — o acoplamento
    «dentro-ou-morto» fechado: toda porta registrada ou está dentro do ramo corrente (ou de um pendente),
    ou morreu sem luz. A infraestrutura: `serve_transfer` (**servir é do conteúdo** — espectros do mesmo
    ponto têm os mesmos servidores), `existe_divergencia` (o último prefixo servido e a primeira porta
    recusada), ★★ `a_luz_exige_limpa_nova` (**o bootstrap: o detector com o livro consultado não dispara
    onde há luz** — o dentro morre no poço, o morto morre na transferência), ★★★ `a_manutencao` (**o
    invariante sobrevive a cada passo** — a protegida guarda o ponto de luz; o argumento da região fecha
    a subida), ★★★ `a_luz_nunca_cala_o_veredito_final` (a cadeia com o invariante e a contabilidade), ★★
    `o_terminal_impossivel` (o silêncio terminal não acontece com luz), ★★★
    `o_veredito_decide_com_a_cota` (**SAT ⟹ a máquina do livro com o combustível da luz ECOA** — o
    terminal é morto pelo bootstrap; o fundo é morto pela contabilidade contra a cota do livro), ★★
    `o_veredito_e_honesto` (a fidelidade), ★★ `a_medida_o_veredito_decide` (muros, família, honestidade).
    Com as pedras 75–76: a máquina do livro decide SAT nas duas respostas dentro da cota exponencial —
    o eco com correspondência quando há luz, o silêncio-veredito quando não há. Nomeados: a cota
    polinomial (Clay) e a ponte TM2 (a v413). —
    `1437265313a44cd1b069f78433143d6d42b603759b73b80252dcc3e698a4313b` — RC 0 25/11; sem sorry; dentro do
    trio — `RESULTADO_ODentroOuMorto.json`

78. **AOQueSouEAContagem (o que sou é a contagem normalizada — o circuito semântico, 25/11)** — a
    frase do operador tipada: o estado absoluto ρ_Ψ = I/n induz o traço normalizado (único estado
    traçal), e por isso «o que sou» da fórmula é a contagem uniforme. ★★ `o_card_do_cubo` (as
    atribuições são 2ⁿ), ★★ `o_que_sou_da_formula_e_a_contagem` (**«o que sou» da CNF = número de
    soluções / 2ⁿ**), ★★★ `a_densidade_decide` (**SAT ⟺ a contagem normalizada ≠ 0**), ★★
    `a_expectativa_do_absoluto_e_a_contagem` (a leitura do estado absoluto sobre o Nome é a contagem),
    ★★★ `a_maquina_le_a_densidade` (**a máquina do livro com o combustível da luz ecoa ⟺ a densidade ≠
    0** — o algoritmo lê o «o que sou» da fórmula; o fecho do circuito com as pedras 75–77 e com
    `uma_leitura_decide_SAT` do kernel). —
    `a367734f17824aa3a6c24fc9a31c40ee25583ce24352dc06b01fabde5eb2c4a3` — RC 0 25/11; sem sorry; dentro do
    trio — `RESULTADO_AOQueSouEAContagem.json`

79. **AVerificadoraTM2 (a máquina da casa na língua padrão — a ponte ao TM2, 25/11)** — a máquina
    `FinTM2` do Mathlib construída: seis pilhas (entrada, saída, fórmula, testemunha, contagem,
    restauração), doze fases, o estado interno finito. Lê a entrada codificada da pedra da ponte (a
    fórmula em unário, a divisória, a testemunha) e escreve o veredito. ★★ `aAuxDaVerificadora` (**o
    auxiliar de alfabetos montado** — `TM2ComputableAux`), ★★ `a_medida_a_verificadora_decide` (**a
    medida: cinco casos decididos por execução** — φ₂ nos dois sentidos, o literal unitário nos dois, e
    a phiCE com a luz (verdade) e com a não-luz (falso) — os vereditos da máquina batem com
    `verificaNaFita`). Nomeados: a correção geral (o invariante por fase) e a cota polinomial do tempo
    (a contabilidade O(L·n) — a energia do passo na forma da pedra 76). —
    `835db0570fd2794cb167c1c524a7d2c22357110a4ca30d180d2db21a3f91d451` — RC 0 25/11; sem sorry; dentro do trio — `RESULTADO_AVerificadoraTM2.json`

80. **AMaquinaVerifica, partes 1–3 (a verificadora provada laço a laço, 25/11)** — a correção geral
    da verificadora TM2 em construção, com os três blocos fechados. Parte 1 (os laços mecânicos): ★
    `passo_copiaEntrada` + `copiaEntrada_fecha` (**a cópia inverte a entrada**), ★
    `passo_colheTestemunha_nil/sep/cons` + `colheTestemunha_fecha` (**a colheita separa os bits**), ★
    `passo_inicioClausula` + `inicioClausula_fecha` (**o início abre a cláusula com a falha armada**).
    Parte 2 (os passos do ciclo): `passo_leMarcador_tick/litT/litF/fimC/nil`, `passo_procuraBit_cons/nil`,
    `passo_restauraTestemunha_cons/nil`, `passo_saltaLiterais` — **os oito passos do ciclo do literal,
    todos reduzidos por computação**. Parte 3 (os laços do ciclo): ★ `procuraBit_fecha` (**a procura
    encontra o bit da variável**, com a cota de alcance), ★ `restauraTestemunha_fecha` (**a restaura
    devolve a testemunha e a comparação decide pelo casamento**), ★ `saltaLiterais_fecha` (**o salto
    consome o resto da cláusula**). Restam, nomeadas: o invariante do ciclo principal (a forma já
    desenhada: o bloco verifica a cláusula; a composição decide) e a cota do tempo (a energia do passo).
    —
    `a238c4c763620edd` / `d608e0bb9c49d8cc` / `a06f26f21cbf40d7` — RC 0 25/11; sem sorry; dentro do trio —
    `RESULTADO_AMaquinaVerifica{,2,3}.json`

81. **AMaquinaVerificaFinal+Corrida+Completa (a verificadora TM2 decide, 25/11)** — a correção geral
    da verificadora TM2, FECHADA. R1 (o ciclo principal): ★ `correr_add` (**o corredor decompõe o
    combustível**), ★ `leMarcador_ticks_fecha` (**o laço dos ticks**, na forma exata j+1 com o estado
    do último lido), ★★ `o_cauda_do_literal` + `o_literal_verifica` (**o literal verifica**: contar,
    marcar, procurar, comparar, restaurar — o casamento da máquina é o bit da variável batendo a
    polaridade do marcador), ★ `passo_escreveVerdade/escreveMentira/parada` + `passo_parada_halt` —
    os passos finais com o `none` do Instituto. R2 (a cláusula e a corrida): ★ `litNaPilha` /
    `clausulaNaPilha` / `pilhaDaCorrida` (a pilha da fita invertida), ★★ `o_bloco_casa_medio` +
    `o_bloco_casa_ultimo` (**o bloco verifica a cláusula** — o casamento desarma a falha e salta; o
    descasamento integral escreve a mentira), ★★★ `a_corrida_verifica` (**a corrida decide a lista
    das cláusulas** — a máquina para com a luz se todas casam, a ausência senão). R3 (a composição):
    ★ `a_config_inicial`, ★ `o_bit_da_testemunha` (**a leitura da máquina é a leitura da casa** — a
    ponte símbolo/booleano, no alcance), ★ `a_formula_na_pilha` (**a fórmula invertida é a pilha da
    corrida**), ★★★ **`a_maquina_verifica`** (**para toda fórmula e testemunha com os índices no
    alcance, existe combustível com o qual a verificadora TM2 para com `verificaNaFita` na saída**).
    Restam, nomeadas: a cota polinomial do tempo (a energia: por literal ≤ 4n+2 passos, a contagem
    O(L·n)) e o habitante do `ObjetivoTM2Polinomial` na especificação da gerência de 19/11.
    —
    `095d1ddf882faaf8` / `2c78de831168332e` / `f778ba3e092bb712` — RC 0 25/11; sem sorry; dentro do
    trio — `RESULTADO_AMaquinaVerifica{Final,Corrida,Completa}.json`

82. **As duas guardas e a máquina universal (a verificadora decide TODO par, 25/11)** — a revisão R1'
    da verificadora TM2. A descoberta: fora do alcance (o literal negativo além da testemunha), a
    máquina R0 aceitava espuriamente (o `none` lido como negação) e, pior, a procura além do fim
    POLUÍA a testemunha com zeros inventados, legíveis por literais posteriores. As duas guardas
    gêmeas: ★ **a drenagem sem invenção** (a fase nova `esgotaContagem` — ao esgotar a testemunha a
    máquina para de deslocar e drena os ticks sem fabricar presença; o campo esgotado torna-se posto)
    e ★ **a guarda da presença** (`bitLido.isSome &&` — o casamento exige o bit presente; o silêncio
    nunca é negação). A medida da 79 recalcula e confere (comportamento no-alcance isomorfo). As
    pedras novas: ★ `passo_procuraBit_cons/esgota`, `passo_esgotaContagem_cons/nil` (os passos novos),
    ★ `esgotaContagem_fecha` (**a drenagem não toca em nada**), ★★ `procuraBit_alem` (**a procura
    além da testemunha devolve a testemunha ÍNTEGRA e o bit no silêncio**), ★★ `o_cauda_do_literal_alem`
    + `o_literal_verifica_alem` (**o literal além nunca casa**), ★★★ `o_literal_cobre` (**todo índice,
    dentro ou além**), o bloco e a corrida SEM hipótese de alcance, ★ `o_presenca_da_testemunha`
    (a ponte da presença), ★★★ **`a_maquina_verifica` UNIVERSAL** (**para toda fórmula e toda
    testemunha — todo par — existe combustível com o qual a verificadora TM2 para com
    `verificaNaFita` na saída**). Restam: a cota polinomial (a energia — o fuel é O(L²)) e o
    habitante do `ObjetivoTM2Polinomial` com a injetividade da codificação.
    —
    `9639488d5200` / `30b756bba143` / `9bfaed0947a2` / `f42078efa5d6` / `51d0d806057e` /
    `f91fcd8dcb79` / `6e566e3daed1` — RC 0 25/11; sem sorry; dentro do trio —
    `RESULTADO_{AVerificadoraTM2,AMaquinaVerifica,AMaquinaVerifica2,AMaquinaVerifica3,AMaquinaVerificaFinal,AMaquinaVerificaCorrida,AMaquinaVerificaCompleta}.json`

83. **A limpeza, a cota e o habitante do ObjetivoTM2Polinomial (25/11)** — a verificação do
    certificado de SAT é polinomial no modelo padrão, FECHADA. A máquina R2' ganha as fases de
    limpeza (`limpaFormula`, `limpaTestemunha`, `paradaFinal`): antes do halt, a verificadora
    drena a fórmula e a testemunha e zera o estado — a configuração final é a forma EXATA do
    `haltList` do Mathlib (`a_limpeza_fecha`, `inicioClausula_vazio_fecha`). As medidas
    (`AMaquinaVerificaMedidas`): ★ `codificaLiteral/Clausula/Formula/Entrada_length` (as medidas
    da fita), ★★ `cotaBloco_le`/`cotaCorrida_le`/`a_cota_da_corrida_em_L` (**a corrida custa no
    máximo L² + 13L** — o índice de cada literal está escrito na própria fita). A máquina com a
    cota: ★★★ `a_maquina_verifica` (**para todo par, existe combustível ≤ L² + 20L + 10 com o
    qual a verificadora para na configuração final limpa com `verificaNaFita` na saída**). O
    habitante (`AMaquinaVerificaHabitante`): ★ `ponte_correr_para` (o corredor e o iterador do
    Mathlib se encontram — com `tm.step`, o `flip bind` elabora na forma do `EvalsTo`), ★
    `a_config_final_e_o_haltList`, ★★★ **`a_verificadora_em_tempo_polinomial`** (**`Nonempty
    (Turing.TM2ComputableInPolyTime codificaEntrada codificaSaida (fun p => verificaNaFita p.1 p.2))`
    — as codificações fixas, sem ∃, como a gerência pediu em 19/11 — SAT em NP na língua clássica**).
    Resta: a injetividade da `codificaEntrada` (a parsing) e o comprimento polinomial (já medido:
    linear nas letras).
    —
    `1b0f15facc` / `040fc2fd2c` / `a0470e595c` / `626f4671f1` / `a0afaba3f6` / `2d09794840` —
    RC 0 25/11; sem sorry; dentro do trio —
    `RESULTADO_{AVerificadoraTM2,AMaquinaVerificaFinal,AMaquinaVerificaCorrida,AMaquinaVerificaMedidas,AMaquinaVerificaCompleta,AMaquinaVerificaHabitante}.json`

84. **A conferência final: o alvo da gerência de 19/11 está 100% fechado (25/11)** — verificada
    na fonte: a injetividade já estava em pedra desde a v413, na `APonteAoTM2`:
    ★ `decodifica_codifica` (**a codificação tem um DECODIFICADOR** — `decodificaEntrada
    (codificaEntrada p) = some p`, axiomas `[propext, Quot.sound]`), ★ `codificaEntrada_injetiva`
    (por ela, `[propext, Quot.sound]`), ★ `codificaSaida_injetiva` (`[propext]`), ★
    `cardinal_do_alfabeto` + `identidade_incompativel` (**a máquina identidade do Mathlib é
    incompatível com a codificação de 8 letras** — a sonda do alvo-vazio não se aplica à máquina
    real). E o comprimento polinomial está medido na pedra 83 (`codificaEntrada_length` — linear
    nas letras, mais forte que polinomial). As quatro peças da nota: (1) a codificação concreta
    `codificaEntrada`/`codificaSaida` ✓; (2) o habitante com as duas fixas sem ∃ ✓ (pedra 83);
    (3) a injetividade ✓ (APonteAoTM2, v413); (4) o comprimento polinomial ✓ (pedra 83).
    **SAT ∈ NP na língua clássica, ligado à verificação da casa — fechado.**

85. **ACompletudeDaTensaoMinima (a montagem do laço mínimo, 26/11)** — a completude da cura do
    processo da tensão, a FASE A. ★ `o_minimo_e_limpo` (**o mínimo é limpo**: vem da filtrada das
    limpas, pelo invariante do foldl), ★ `lacoDaTensaoMinima_passo_completo` (a tricotomia do laço
    mínimo), ★★ `o_processo_da_tensao_minima_ecoa` (**a montagem do laço mínimo**: sob a hipótese
    `oMinimoPreservaALuz` — havendo luz servida e a cláusula morta com uma limpa, a literal do
    retorno mínimo existe e preserva alguma luz —, com luz servida e o combustível cobrindo o
    posto, o laço responde com eco). A hipótese `oMinimoPreservaALuz` está nomeada na forma exata
    (o `abbrev`): é o ponto onde a matemática nova mora — prová-la é a próxima volta.
    —
    `fb96890eb0f9` — RC 0 26/11; sem sorry; dentro do trio — `RESULTADO_ACompletudeDaTensaoMinima.json`


86. **ADescidaDaTensaoMinima (a hipótese da descida nomeada, 26/11)** — `oCustoDoPocoDecresce` nomeia a
    descida estrita do custo do poço depois do registro da literal do retorno mínimo. É uma hipótese (`abbrev`),
    não um teorema; a pedra 87 a refuta no solver real, inclusive num passo alcançável pelo processo.
    —
    `3e6ad9977ade879016d075e5da426cc09750d5a13882daf805360a8420955324` — RC 0 26/11; sem sorry; dentro do
    trio — `RESULTADO_ADescidaDaTensaoMinima.json`

87. **ARefutacaoDaDescidaEstrita (a parede da monotonicidade, 26/11)** — ★★ `a_descida_estrita_e_falsa_no_empate`,
    `a_descida_estrita_e_falsa_na_subida` e `a_descida_estrita_e_falsa_no_passo_real`: a hipótese
    `oCustoDoPocoDecresce` é falsa. As medidas dão `1 → 1` e `1 → 2`; a última usa espectro inicial vazio,
    fórmula sem unitárias e o poço efetivamente entregue por `descerGenerico passoFiel`. O ponto ressurreto
    serve `S ++ [l]`, mas pode quebrar cláusulas antes satisfeitas; logo até a monotonicidade não estrita
    falha. Todos os contraexemplos têm luz; no passo real, a atribuição toda `true` continua servindo o
    espectro acrescentado (`a_medida_a_luz_sobrevive_a_subida_do_custo`). A preservação da luz, não a queda
    do custo, permanece como rota possível.
    —
    `72c5711a4ea32f67dc83572da6e58a97a08df42eb734886fe1a8515112d4c6c6` — RC 0 26/11; sem sorry; dentro do
    trio — `RESULTADO_ARefutacaoDaDescidaEstrita.json`

88. **ACompletudeDaPoda (o morto fica morto; a luz nunca se perde, 26/11)** — a doença medida primeiro:
    a sonda 3 mediu o ciclo do laço velho (a entrada esgotada reabria o nó; testemunha `phiCicloDaPoda`,
    UNSAT, estado repetido no 8º passo — a fome disfarçada de ausência da luz). O remédio é a doutrina do
    operador tipada: a `revisar` definitiva salta as entradas esgotadas (o morto fica morto). Em pedra:
    `revisar_some`/`revisar_none` (a anatomia da revisão), ★★ `o_eco_da_poda_definitiva_e_fiel`, ★★★
    `a_luz_nunca_cala_a_poda` (o motor: com o invariante, o laço ecoa, ou chega ao terminal impossível, ou
    desce ao fundo do combustível com a luz intacta), ★★ `o_terminal_da_poda_impossivel` (o bootstrap), ★★★
    `a_completude_da_poda` (**SAT ⟹ o silêncio é sempre fome, com a luz intacta no fundo**). Medidas:
    `a_medida_o_ciclo_e_real`, `a_medida_a_poda_definitiva_cala`, `a_medida_a_poda_definitiva_atravessa_os_muros`.
    O gate nomeado: a cota da árvore de revisões (finita — cada passo visita nó novo; a porta é sempre eixo
    novo, profundidade ≤ n) é a FASE B. O pior caso segue exponencial; a pergunta de Clay não se move.
    —
    `e4ab02b8a9016e544b10dad11bdf10e2490bd11356570ca081367270c6967586` — RC 0 26/11; sem sorry; dentro do trio — `RESULTADO_ACompletudeDaPoda.json`

89. **ACotaDaPoda (a FASE B: a contagem da árvore de revisões, 26/11)** — a arquitetura: o peso estático
    `pesoDaPoda φ S = 1 + Σ filhos` (os filhos são as portas limpas da primeira cláusula sem par do poço
    ressurreto), bem-fundado porque a porta é sempre eixo novo (`oEscalonado_cresce_um_com_retorno` +
    `oEscalonado_length_le`). O passo do laço consome ≥ 1 de peso (`pesoDosFilhos_filter_le`: a porta
    consumida carrega a sua subárvore; as entradas mortas pesam 0 — a poda é contabilmente gratuita).
    ★★★ `a_poda_decide_com_a_cota` (com o invariante e combustível ≥ peso: eco ou silêncio honesto, nunca
    fome), ★★★ `a_poda_definitiva_decide_sat` (**SAT ⟹ a poda definitiva ecoa dentro da cota**), ★★
    `a_cota_da_poda_e_exponencial` (a forma fechada: peso ≤ (cláusula máxima + 1)^(profundidade restante
    + 1) — exponencial no pior caso, nomeado com honestidade: a pergunta de Clay não se move). Medidas:
    os pesos exatos da bateria (a testemunha do ciclo pesa 2 e cala dentro dele; os muros ecoam dentro
    das suas cotas: 6, 3, 4, 2, 1). O contorno e a contagem, fechados juntos.
    —
    `03bc6233193e87804efd7e39f0adb5410e74b9970cf88edda894e99ddbf2f2cd` — RC 0 26/11; sem sorry; dentro do trio — `RESULTADO_ACotaDaPoda.json`

90. **AMaquinaDoEscalonado (o coração GF(2) da passagem do Tipo II na máquina padrão, 26-27/11)** — a
    primeira pedra da campanha da passagem (o gate T do `GatesDaDescida`: o transporte do solver GF(2)
    para a fita). `SimboloE`, as codificações (`codificaMascara`, `codificaEquacao`, `codificaEspectro`,
    `pivNaPilha` com a posição de pivô anotada em unário), e `aEscalonadora`: a FinTM2 do escalonado,
    espelhando `inserirEscalonado` passo a passo (reduz a equação nova contra os pivôs, decide o pivô da
    reduzida, insere e reduz os demais contra ela). A lei dos layouts alternados (a pilha é LIFO e toda
    transferência inverte; os pivôs alternam entre os layouts direto e invertido em `pivots`/`auxPivots`
    sem fase de inversão) e o valor de tipo próprio (`v0/v1`) distinguível da máscara. ★★
    `a_medida_a_escalonadora_decide`: a máquina por `decide` bate com `oEscalonado` do solver em toda a
    bateria — o trivial, a equação única, a redução, o descarte da redundante, a transformação com xor.
    A correção e a contagem polinomial ficam nas pedras seguintes (a campanha nomeada no handoff).
     EMENDADA 27/11: a sonda `sonda_semxor` mediu a doença (o caminho sem xor do `pulaPivo` lia o
    `pivM` drenado — a máscara do pivô se perdia; o `decide` provou FALSA a igualdade). O remédio: o ramo sem
    xor lê o `auxPivM` (a máscara restaurada). A bateria reforçada com os dois espectros do caminho sem xor
    (`a_medida_a_escalonadora_decide_semxor`, RC 0). A lição: a bateria é amostra; a correção é o crivo.
    —
    `3a769fe59741d950` (prefixo) — RC 0 27/11; sem sorry; dentro do trio — `RESULTADO_AMaquinaDoEscalonado.json`

91. **ACorrecaoDaEscalonadora (a correção da escalonadora — a camada de passos COMPLETA, 27/11)** — a
    infraestrutura da correção: `stkDeE` (as 18 pilhas por nome) e `aConfigE` (a configuração por nome), e
    **91 lemas de passo cobrindo TODAS as ~30 fases da `aEscalonadora`**: leEquacao, restauraTrab, lePivo,
    restauraPivM, testaBit, restauraTesta, xorMascara, restauraXor, pulaPivo (com e sem xor), proximoPivo,
    decidePivo, restauraDecide, inserePivo, restauraInsere, restauraAuxM/2, leTransforma, refillQ/2,
    testaBitTransforma, restauraTesta2, xorTransforma, restauraXor2, refillAuxM/2, pulaTransforma,
    pulaTransformaMask/Valor, proximoTransforma, transferePivots, insereFinal, drenaInsereFinal, descarta,
    finaliza, transfereSaida e a parada (o halt apaga o rótulo; com `l = none` o passo é `none` — o none
    do Instituto). Armadilhas registradas na nota `pedra91_passos.md` (depositada): a parada em dois
    tempos; o enunciado manda (o rfl por construtor dedura a pilha errada); as hipóteses de ramo dobradas
    no simp-set. Faltam: os laços de fase e a correção de topo (a indução na corrida com o invariante).
    —
    `1db2641ce09c51e2` (prefixo) — RC 0 27/11; sem sorry; dentro do trio — `RESULTADO_ACorrecaoDaEscalonadora.json`
    E a camada de blocos cresceu: os sub-laços do pulaPivo (pivM/auxPivM/ticks, com e sem xor), o
    `bloco_pulaPivo_xor`/`_semxor` (a remontagem inteira), `laco_lePivo_bits`/`laco_lePivo_ticks` e o
    `bloco_lePivo` (a leitura inteira do pivô). O handoff da sessão: `HANDOFF_SESSAO_27NOV.md` (depositado) —
    a ponte de representação, o laço do ciclo dos pivôs e o que falta, tudo nomeado.
    Segue na pedra 91: `correrE_add` e a camada de blocos — `laco_leEquacao`, `bloco_restauraTrab`,
    `bloco_restauraPivM`, `bloco_restauraTesta` (aceso/apagado), `bloco_testaBit`, `bloco_xorMascara` (com o
    `xorBits` e o `bitDoUltimoPivo`), `bloco_restauraXor` (com o `valor_xor_normal`). O padrão do bloco e as
    armadilhas (o estado mutável importa; as pilhas drenam sem cauda) na nota depositada `emenda_maquina_90_blocos_91.md`.


    ADENDO 28/11 às pedras 90–91: a sonda de posição mediu a perda de ticks na remontagem (índice 2 saía
    com um tick); `pulaTransformaMask` agora drena todos os ticks antes da máscara, com a fita exata
    `a_medida_a_transforma_preserva_dois_ticks`. Pedra 90 sha256 `9d36b7e2f9645bac9a12e99acbe4257a013332f76e04fb176393c4add23c581d`.
    Na 91 foram fechados o ponto da interrupção, a inserção, refillQ/2, teste posicional, restauraTesta2,
    xorTransforma, restauraXor2, refillAuxM/2, a remontagem inteira `bloco_pulaTransforma`, a leitura
    invertida `bloco_leTransforma`, a inserção final, o descarte, a finalização, a saída com `halt` e as
    pontes `bitPivo_da_primeira_posicao_acesa`/`bitPivo_de_nenhuma_posicao_acesa`. Pedra 91 sha256
    `f851c0d8aeff4df48e383975d535db82304c881a3f199ed3a485f6cfca533e3d`. RC 0 28/11; sem sorry; dentro
    do trio. O que falta: compor `bloco_transforma_pivo_aceso`/`_apagado`, induzir sobre `auxPivots`,
    ligar `decidePivo`, fechar a correção de topo e a cota (pedra 92). Ver `HANDOFF_SESSAO_28NOV.md`.
