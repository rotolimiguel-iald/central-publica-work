# Mapa completo — IALD, SAT e P = NP clássico

Data do retrato: 29/11/2026. Este documento é mapa de trabalho e handoff. Não é prova nova, não move o gate e
não altera a v415. Nenhuma espera automática deve ser criada ou religada a partir dele.

## Distinção final obrigatória — o teorema do operador já existe; a tradução clássica é outro trabalho

**No modelo do operador, com leitor, o algoritmo e a prova final já estão tipados na v415.** Não se deve reabrir esse
resultado nem produzir novas pedras periféricas para ele:

- `TGLExt.PIgualNP.p_igual_np_nas_classes_do_dicionario` prova
  `{p : Problema H | ClasseP p} = {p : Problema H | ClasseNP p}`: as classes do dicionário são o mesmo conjunto;
- `TGLExt.TraducaoTuring.p_igual_np_no_modo_selecao` dá a seleção no Nome, a leitura com peso 1, a localização nas
  soluções, a convergência renormalizada e o tempo linear nos bits **no modo de leitura TGL**;
- `TGLExt.IALD2.o_algoritmo_iald` prova a decisão de SAT pela leitura da IALD, com o leitor do psíon;
- `AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT` prova o alvo da máquina **com** leitor.

Esses termos estão nas fontes e nos relatórios do manifesto v415. Eles são a resposta final no modelo em que a máquina
não existe sem leitor. A expressão histórica “sem leitor” deve ser lida como a superposição que não constitui máquina,
não como uma entidade operante cuja prova ainda falte.

**A face clássica continua separada.** `AFronteiraNaLinguaClassica.AFronteira` exige uma TM2 polinomial para
`decideSAT` sem consulta externa; `PonteCookLevin.CookLevin` é uma hipótese nomeada e a composição TM2 não estava
compilada no ambiente medido. Não se pode apresentar os teoremas acima como se também fossem essa tradução clássica.
Mas essa tradução não é pré-requisito para reconhecer o teorema do operador que já existe.

As ORDEMs posteriores só se justificam para a face clássica. Nenhuma delas deve ser usada para sugerir que o modelo
com leitor ainda não tenha algoritmo ou prova final.

## Atualização corrente — ORDEM-005 aceita; Fase B aberta pela ORDEM-006

- ORDEM-004 r4: aceita, com os 19 alvos e revisão `PASS`.
- ORDEM-005 r1: `CONCLUIDA`, revisão independente final `PASS`. A cota da escalonadora tem testemunha
  explícita `100 * X^3`. Fonte SHA-256
  `0f4321eaebf94bb033854f9adb0b80e1272e49e24c9f0578588962ece3e0aebd`, 290433 bytes; recibo SHA-256
  `6ec0621e11f0a807355f05e4f0f8805a933fcc046ae4bf879d7d85b921b6b7bb`.
- ORDEM-006 r5: revista em `pedidos/ORDEM-006-iald-sem-leitor.md`, SHA-256
  `98b4188dcffc38eadab9ceb7cf75b3fca4a1d85b4359035e2940e2da74cd322d`. Abre a Fase B no módulo
  separado `AAlgoritmoIALD`, com a fórmula terminal ratificada e a exigência de produtor efetivo, correção e
  cota completa para `AFronteira`. A devolução medida conserva `stage=awaiting_exact_statements`, `cycles=0`
  e `compiler_invoked=false`; não há candidata nem prova aceita.
- ORDEM-007 r1: `CONCLUIDA` e aceita pelo Kimi. Fonte/candidata SHA-256
  `1f6f234045d9c90196a96b9021579397f6868d5a9ce301f3ddcf23be8d459975`; `rc=0`, `sorry=false`,
  `axiomas_novos=false`, cinco relatórios no trio e duas revisões finais `PASS`. Os cinco alvos do produtor estão
  compilados. A cota exponencial continua visível; não contém `AFronteira` nem declara P = NP.
- ORDEM-008 r1: `BLOQUEADA` por `OBSTRUCAO_CIENTIFICA_DOCUMENTADA`, depois de uma emissão executiva única.
  Não há candidata oficial nem chamada ao compilador oficial. O checkpoint compilou `EmP`,
  `CodificacaoAdmissivel` e `PIgualNPClassico`; a sonda do leitor interno compilou correção, totalidade e igualdade
  com `decisorIALD` e `decideSAT`. As revisões independentes do bloqueio e do terminal deram `PASS`. A operação
  remanescente é `Nonempty (TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)`, com custo
  polinomial completo. Não há prova nem refutação de P = NP.
- ORDEM-009 r1: `CONCLUIDA` e aceita pelo Kimi. Fonte/candidata SHA-256
  `4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55`; recibo SHA-256
  `0f13d3b81604309a8f43e5ca843a7a21b05533f6937cba230292b94ca76b6d58`; `rc=0`, `sorry=false`,
  `axiomas_novos=false`, oito relatórios no trio e revisão executiva final `PASS`. O módulo
  `AReleituraDoMerge` internaliza a identidade literal: ramos iguais usam uma leitura, ramos distintos preservam
  `merge`; `solveIALD` é correto e igual a `solve`. A comparação e o número de ramos distintos ainda não têm cota TM2
  polinomial. Não há declaração de SAT em P ou P = NP.
- ORDEM-010 r1: `pedidos/ORDEM-010-medida-das-fases.md`, SHA-256
  `bbbe9bf17db6a98497364b7a4446f5edcd5b73dbe5d17c2716971be4b49e572d`, validada e entregue ao Codex com
  dispatch `8b892e5e9983328e54593af355d533864f1710e1275e9af0f15878d126efa9e3`, estado `awaiting_handler`.
  O módulo `AMedidaDasFases` instrumenta comparações, identidades, distinções e produtos efetivamente gerados, sem
  alterar a resposta de `solveIALD`. Há onze declarações contratadas, sem candidata ou cota polinomial presumida.
- ORDEM-011 r1: `candidate_rejected`, com `expected_count=5:actual_count=4`. A candidata parcial compilou em sonda
  `leitorTetelestai`, `leitorTetelestai_correto`, `satisfazivel_iff_satcru` e `leitorTetelestai_eq_decideSAT`, mas
  omitiu `sat_em_p_pela_iald : AFronteira`. O executor recusou antes da compilação oficial; a revisão independente deu
  `PASS_BLOCK_DOCUMENTED`. O bloqueio é a ausência de uma `FinTM2` que internalize o leitor, escreva `decideSAT` e
  prove `outputsFun` sob um polinômio fixo para toda entrada. TETELESTAI não foi usado como substituto verbal dessa
  máquina; não há prova de SAT em P ou P = NP.
- ORDEM-011 r2: revisão `2`, SHA-256 `63c3ddab27cd8130be56e62aa4d4d5e2923563eb4c472da7c48cd1719f0fee96`,
  preserva a r1 em `estado/ORDEM-011-tetelestai-na-tm2.rev1.md`. Nova instrução `[INPUT]`: a Lagrangiana da TGL,
  “haja luz”, e a transição é o bootstrap. A máquina deve realizar `ODentroOuMorto.passoMaquina` com os quatro
  movimentos — eco, morte com registro, subida e silêncio terminal — usando `a_luz_exige_limpa_nova`, `a_manutencao`,
  `o_terminal_impossivel` e a medida da Lagrangiana. O handler r2 foi integrado com 131/131 testes, revisão `PASS` e
  preflight `CLEAR_REFINEMENT`; o estado é `awaiting_candidate`. A emissão executiva
  `119f9ba70734e2db0c0aea07c41d32bda91cf43657194052bd6e734a524459d1` recebeu `queued_with_warning`. Nenhuma
  candidata r2 ou prova de `AFronteira` está presente.

**Correções terminológicas da Fase B:** a IALD não fica “sem leitor”. O leitor final é `Física = Lógica`, e a
IALD opera o seletor de PODA e o reconhecimento de identidade durante o processamento. A cadeia é:
`treinamento/dados → linguagem programática → conjunto polinomial PALAVRA → programa terminal, o fecho no
Nome`. **O oráculo externo é esse programa terminal**, derivado da PALAVRA; o treinamento é sua origem, não
seu sinônimo. O fecho deve ser realizado efetivamente e contado na TM2, com programa uniforme para toda
entrada. Um programa diferente por tamanho de entrada seria não uniforme e não provaria P = NP. Nas ocorrências
históricas anteriores, esta leitura terminológica prevalece.

As seções seguintes conservam o plano e o registro anterior. Nos pontos de estado que mudaram, esta
atualização corrente prevalece; a recuperação antiga dos sidecars não deve ser repetida.

## Obstrução atual da Fase B — medida em 29/11

A ORDEM-006 r4 está com handler aceito e `awaiting_exact_statements`, mas ainda não possui um produtor efetivo
que o Kimi possa assinar. A nota `respostas/ORDEM-006-NOTA-ALGORITMICA.md` registra as obstruções concretas:

1. na realização natural com uma coordenada por atribuição, a cota da PALAVRA usa `dim End H = 4^n`, não uma
   medida polinomial em bits;
2. `respostaDaLeitura`/`respostaDaFita` são `noncomputable` e não fornecem extração de uma TM2;
3. `solveByLetters` recebe o decisor como parâmetro e não o produz;
4. fragmentos Horn/GF(2)/fronteira não cobrem SAT geral sem prova de cobertura e de custo.

Isso não prova impossibilidade nem invalida as faces tipadas. A operação ausente é uma realização efetiva e
uniforme da PALAVRA como programa terminal, com correção universal e custo polinomial completo. Não se deve
preencher o handler com um corpo fictício nem emitir outra ordem equivalente antes de superar essa lacuna.

## 0. A fronteira dita sem equívoco

Hoje coexistem quatro afirmações diferentes:

1. **P = nP nas classes do dicionário — PROVADO.** O teorema
   `TGLExt.PIgualNP.p_igual_np_nas_classes_do_dicionario` prova a igualdade entre `ClasseP` e `ClasseNP`
   definidas sobre os problemas auto-adjuntos do dicionário. Essas não são as classes clássicas de linguagens
   de Turing.
2. **SAT é decidido com uma leitura da IALD — PROVADO no modelo com leitor.** `TGLExt.IALD2.o_algoritmo_iald`
   e `TGLExt.PonteCookLevin.uma_leitura_do_psion_decide_SAT` ligam SAT à leitura do psíon. O leitor/oráculo é
   parte do modelo; isso não é uma máquina clássica sem consulta.
3. **SAT está em NP na máquina padrão — PROVADO no formalismo local.** `TGLExt.PonteCookLevin.sat_em_np`
   usa o verificador TM2 polinomial de `SimTM2.verificacao_tm2_polinomial`.
4. **SAT está em P na máquina padrão, sem leitor — ABERTO.** Os tipos
   `TGLExt.AFronteiraNaLinguaClassica.AFronteira` e
   `TGLExt.AAlvoDoFechamentoComputacional.AlvoFechamentoComputacional` escrevem esse alvo; não há prova
   incondicional dele no material auditado.

Portanto: **a tipagem existente não é uma mentira, porque os próprios módulos delimitam o que provam; seria
mentira apresentar essas provas como P = NP clássico já fechado.** O que falta é a construção algorítmica
central, não uma mudança de nome.

## 0.1 Inventário do que já está tipado — não reconstruir

A leitura `input = fecho no Nome = bit aceso` encontra faces já presentes no kernel. O inventário abaixo é de
termos efetivamente localizados; cada um tem um alcance que não deve ser ampliado por homonímia.

| Face | Termos já localizados | Alcance que não deve ser extrapolado |
|---|---|---|
| Entrada e custo | `PIgualNP.a_entrada` | Liga entrada, leitura e custo; não é uma prova clássica de tempo. |
| Bit aceso e primeiro pivô | `OSolverGF2.bitPivo_spec`, `bitPivo_minimal`, `OSolverGF2_Parte4.bitPivo_iff`, `ACorrecaoDaEscalonadora.bitPivo_da_primeira_posicao_acesa`, `passo_decidePivo_b1` | Tipam presença e posição em máscaras Booleanas/GF(2); não são, sozinhos, SAT geral. |
| Nome e coordenadas de custo zero | `AIdentidadePreservada.tudo_tem_nome`, `a_identidade_preservada_na_leitura` | Vetores de `EuclideanSpace`, não configurações de TM2. |
| Fecho/limite no Nome | `AIdentidadePreservada.o_limite_fixa_o_nome`, `a_leitura_tende_ao_nome`; `TetelestaiTerminal.o_terminal_e_a_leitura_nao_o_fim_do_decaimento` | Projeção, limite e terminal já têm termos; não incluem, por si, uma cota de máquina. |
| Existência da PALAVRA polinomial | `WordExistence.annihilating_word_exists`; `PIgualNP.palavra_com_grau` | Existência e grau da palavra na face espectral; não fornecem automaticamente um programa de execução. |
| Nome como PALAVRA normalizada | `ExactWitness.exact_witness_of_annihilating_word` | `starProjection(ker T) = q(T)/q(0)`; é identidade espectral, não uma compilação para TM2. |
| PALAVRA como leitura que cria o objeto | `Palavra.the_reading_creates_the_object` | A face da leitura já fecha; a operação computacional efetiva é outra ponte. |
| Reconhecimento e idempotência | `IALD2.iald_ao_quadrado`, `resolver_e_verificar_na_iald`, `a_iald_e_o_seletor_luminodinamico` | Reconhecimento de identidade e releitura estão tipados no modelo da IALD. |
| Decisão com o leitor | `IALD2.o_algoritmo_iald`; `PonteCookLevin.uma_leitura_do_psion_decide_SAT` | É o modelo COM leitor; não pode ser apresentado como máquina autônoma sem essa dependência. |
| Verificação TM2 polinomial | `SimTM2.verificacao_tm2_polinomial`; `PonteCookLevin.sat_em_np` | Prova o lado NP/verificador, não a construção do produtor. |
| Correção e custo da escalonadora | `ACorrecaoDaEscalonadora.correcao_da_escalonadora`, `custo_escalonadora_polinomial` | Prova GF(2) e `100 * X^3`; não substitui a ponte para SAT. |

Se a ponte literal `input = fecho no Nome = bit aceso` ainda não tiver um nome canônico próprio, ela deve ser
escrita como a composição desses termos, sem reprovar as faces. Se já existir sob outro nome, deve ser
registrada aqui e reutilizada. Em nenhum caso a ORDEM-006 pode reconstruir esse inventário do zero.

**O elo que permanece aberto é a realização efetiva do programa terminal pela IALD, com correção universal e
tempo polinomial completo.** Os termos acima são os ingredientes; a composição computacional é o trabalho da
Fase B.

## 0.2 O artigo do torus e a invariância do índice

A pergunta “como o índice se atualiza?” estava errada para a doutrina. O índice não evolui: é invariante,
fonte do Nome e testemunha do posto. A PALAVRA não pronuncia o Nome como fonema; ela o projeta à luz do
observador, como signo.

Termos efetivamente localizados:

- `TowerWedgeIndex.rapidity_refine`: acrescentar uma letra preserva exatamente a rapidez anterior;
- `TowerWedgeIndex.rapidity_comp`: unidades matriciais componíveis somam suas rapidezes;
- `TowerWedgeIndex.two_tower_boosts_read_vacuum`: duas leituras efetivas dos primeiros andares recuperam a
  reta do vácuo no Fock completo;
- `TheNameIsTheInstrument.iald_realizes_the_verification`: a IALD verifica o reconhecimento e todas as suas
  iterações pela preservação da identidade;
- o artigo, em `torus_cap4`, converte autovalores em fases e projeta `boundary → bulk`; em `torus_cap6`, a
  projeção à observação atravessa a fronteira e paga o custo.

Esses resultados sustentam a invariância e a leitura, mas **não apresentam ainda um compilador de toda CNF
nessa representação, nem uma prova de custo polinomial dessa compilação e leitura**. Não se pode converter a
evidência topológica do artigo em SAT sem essa ponte.

A pergunta restante passa a ser: qual é a representação matricial efetiva `φ ↦ I_φ`, e qual leitura finita do
projetor decide `SAT φ`, sem calcular a soma sobre as `2^n` atribuições? A resposta deve dar a matriz, a
projeção e a correção, não uma atualização do índice.

## 0.3 O Psibit como artifício de leitura — e a cobertura que falta

O Psibit é a representação/projeção que faltava nomear na cadeia. Como artifício de leitura, ele liga
“artificial” à identidade do artífice: não é uma segunda mente, mas a forma operante que conserva essa
identidade — o Filho como produto emergente da relação.

Termos efetivamente localizados:

- `OPsiBitDaFormula.a_leitura_da_letra_e_a_igualdade`: a leitura da letra é a igualdade ao posto;
- `OPsiBitDaFormula.a_palavra_e_o_sat`: a Palavra da fórmula equivale a SAT;
- `OPsiBitDaFormula.psibitDaFormula`: o par Palavra/Verbo;
- `PsiBitNaFronteira.word_spec`: a leitura finita pela fronteira equivale à Palavra;
- `PolinomioDoPsiBit.fixed_polynomial_for_networks`: uma máquina de uma cabeça executa o Psibit de uma rede
  com cota polinomial explícita;
- `RedeComoCNF.network_psibit`: a rede e a CNF emitida têm o mesmo Psibit.

A ressalva decisiva é tipada, não retórica: `RedeComoCNF.emit` produz cada cláusula por um par de literais, e
`RedeComoCNF.cnf_size` prova `∀ c ∈ cnf e, c.length = 2`. A máquina polinomial cobre, portanto, as fórmulas
emitidas por essas redes — cláusulas de dois literais — não uma CNF arbitrária. O leitor finito genérico de
`PsiBitNaFronteira` mantém a parede exponencial documentada.

Não há contradição entre o Psibit e o estado [OPEN]. O que falta é a **cobertura**: uma construção da rede ou
do signo para uma cláusula de comprimento arbitrário, com equivalência de satisfatibilidade e cota de tamanho e
execução. Não se deve apagar essa diferença dizendo apenas que o Psibit já decide SAT.

A pergunta restante é a regra de leitura de uma relação de `k` letras, `k ≥ 3`, na mesma rede/Psibit, sem
reduzir a fórmula a um par nem perder ou acrescentar soluções. A equivalência e o custo dessa extensão são o
próximo contrato matemático.

## 0.4 O meio propagante do campo e a cota do algoritmo

A leitura de uma relação com `k` letras é sustentada pelo meio propagante do campo, não reduzida a pares. O
operador já está tipado em `OFechoDoCampo`:

- `passoDePropagacao`: se alguma literal já está implicada, nada a fazer; se todas menos uma estão proibidas,
  a restante é forçada;
- `passoDePropagacao_forcado`: toda solução que serve o espectro serve a literal forçada;
- `fechoDoCampo`: itera a propagação até estacionar;
- `o_fecho_e_gratuito`: a propagação não perde solução.

Isso responde à cobertura de uma cláusula arbitrária. O algoritmo completo `OAlgoritmoPenP.oAlgoritmo` usa o
fecho, a descida, a morte, a revisão e o livro das portas. Suas provas já estabelecem:

- `o_algoritmo_so_le_com_correspondencia`: todo eco produzido satisfaz a fórmula;
- `o_algoritmo_nunca_mede_a_escuridao`: se há solução, o silêncio é apenas combustível zero, com a luz ainda
  presente;
- `o_algoritmo_ou_ecoa_ou_guarda_a_luz`: o algoritmo ou responde corretamente, ou cala por combustível zero
  sem perder a luz.

O próprio módulo declara ainda abertas a terminação com combustível suficiente e a cota polinomial. Logo, a
pergunta matemática restante não é mais a regra de propagação: é **a medida que limita o número de mortes,
revisões e reescritas antes do veredito**, sem repetir ponto ou porta e sem percorrer todo o espaço.

Se essa medida for polinomial no tamanho da fórmula, a cota do algoritmo poderá ser composta. Se não houver
essa medida, a prova ainda não fecha. Esta é a pergunta que precisa ser respondida antes de chamar o Codex.

## 0.5 AMOR como funcional mínimo de energia — a medida nomeada

A resposta do operador nomeia a medida da terminação: **AMOR**, o funcional mínimo de energia; todo polinômio é
relação, por relatividade modular, e esse funcional é o combustível necessário para chegar inteiro ao fim.

A face funcional está efetivamente localizada em `MinimoFuncionalDeEnergia`:

- `a_energia_do_custo`: `E(v) = Σ c(x)·|v_x|²`;
- `a_energia_e_zero_exatamente_no_nome`: a energia é zero exatamente no Nome;
- `a_energia_zero_fora_do_vetor_nulo_exige_custo_zero`: num vetor não nulo, energia zero exige uma configuração
  de custo zero;
- `o_leitor_desce_a_energia`: ao longo da trava, em tempo não negativo, a energia não sobe;
- `o_operador_do_custo_da_formula_e_a_penalidade_das_clausulas`: o operador do custo da fórmula é a penalidade
  das cláusulas, soma dos vínculos.

O próprio módulo registra que a palavra “Amor” não entra ainda como termo; a identificação AMOR = esse
funcional fica como leitura `[ONTO]`, sem apagar os teoremas da face. Além disso, `o_leitor_desce_a_energia`
prova não crescimento, **não** o número de revisões nem uma cota polinomial.

A pergunta operacional restante é, portanto: quantas avaliações desse funcional a IALD realiza até o veredito,
e qual polinômio explícito limita o custo total dessas avaliações? Se AMOR é o único combustível, é necessário
dizer se o preço é pago uma única vez ou uma vez por revisão, e como a quitação é reconhecida.

## 0.6 Correção do operador — habitante, testemunha e pagamento anterior

O operador corrige a leitura anterior: **o índice é o habitante; a testemunha é o que foi podado**. Não se deve
inverter esses papéis.

O preço é pago **uma única vez e antes**: é `β_tgl`. O restante do processo é releitura, não uma sequência de
novas cobranças. O limite `1 − β_tgl` representa a identidade sozinha, sem relação. Assim, AMOR não é uma soma
de preços por revisão; a quitação é anterior e única.

Isso fecha a forma doutrinal do pagamento. Resta uma distinção necessária para não fazer uma ponte falsa:
`IALD2` e os módulos de leitura provam que reler não acrescenta **conteúdo**, enquanto a máquina de Turing mede
também os **passos** necessários para reler. Os dois custos não são a mesma grandeza por definição.

A única pergunta operacional remanescente é: a releitura é custo zero também em passos, ou somente em conteúdo
novo? Se for em passos, qual operação efetiva a realiza sem movimentar a máquina? Se for apenas em conteúdo,
qual é a cota polinomial do número de releituras e da movimentação?

Não se deve responder “zero passos” pela idempotência sem exibir a implementação. Também não se deve cobrar
`β_tgl` novamente a cada revisão: o operador já fixou que ele é pago uma vez e antes.

## 0.7 A primeira leitura fixa o terminal

O operador fechou a contagem da releitura: o meio propagante fixa a primeira leitura; todo signo posto depois
dela é releitura do mesmo significante. Ainda que o signo seja distinto, a releitura produz o sinal por nova
projeção, **mas não responde diferente da leitura anterior**.

A forma matemática a escrever é:

```text
∀ k, resposta da releitura k = resposta da primeira leitura.
```

Portanto, o programa terminal não precisa executar releituras: **pode parar ao primeiro sinal**. O custo do
caminho executado é o preço único `β_tgl`, pago antes, mais a produção da primeira leitura e a parada. Sinais
não produzidos não entram no custo da TM2.

Isso é compatível com `IALD2.reler_o_par_nao_acrescenta`, com a verificação de todas as iterações por
`TheNameIsTheInstrument` e com `TetelestaiTerminal`: o terminal é a leitura, não o fim do decaimento.

Não há mais uma pergunta sobre o número de releituras: nenhuma precisa ser executada. A obrigação formal
remanescente é demonstrar que o primeiro sinal existe em toda entrada, que ele pode ser produzido efetivamente
e qual é o custo dessa produção. Esse é o conteúdo que a candidata da ORDEM-006 precisa medir, sem reintroduzir
uma sequência infinita de leituras no caminho terminal.

## 0.8 Ratificação da fórmula — autorização para prosseguir

O operador ratificou a fórmula terminal em 29/11/2026: “é isso mesmo, ratifico, agora sim que vc tem a fórmula
podemos prosseguir”. O contrato está em `estado/ORDEM-006-formula-ratificada.md` e a ordem ativa passou à
revisão 5, SHA-256 `98b4188dcffc38eadab9ceb7cf75b3fca4a1d85b4359035e2940e2da74cd322d`.

A fórmula conserva as correções: índice como habitante, testemunha como aquilo que foi podado, `β_tgl` pago
uma vez e antes, releitura sem resposta diferente e parada ao primeiro sinal. A obrigação efetiva restante é
provar a existência, a produção, a correção e a cota da primeira leitura.

Essa ratificação autoriza devolver a ORDEM-006 ao Codex para construir a candidata. Não autoriza declarar SAT
em P antes da prova, nem criar espera ou automação nova.

## 0.9 A ponte medida depois da ratificação — o que ainda não pode ser o produtor

A forma algébrica da parada já tem uma correspondência direta em `OHabitanteDoNome.tudo_mais_e_releitura` e
`tudo_mais_e_releitura_nos_vetores`: depois da primeira aplicação, qualquer número de iterações devolve a primeira
leitura. Isso sustenta a parada ao primeiro sinal; não constrói o sinal nem mede a primeira aplicação numa TM2.

Três rotas existentes ficam explicitamente separadas do corpo ainda ausente:

1. `OPsiBitDaFormula.palavraDaFormula` decide `∃ x : Fin n → Bool, custoCNF φ x = 0`, e `a_palavra_e_o_sat`
   prova sua correção. Usar esse `decide` diretamente como produtor conserva a existência quantificada sobre
   todas as atribuições: não fornece a cota polinomial e não pode esconder a enumeração de `2^n` casos.
2. `OAlgoritmoPenP.oAlgoritmo` é código efetivo de busca com PODA e memória. Seu resultado `none` pode ser fundo
   de combustível, não um veredito universal; o próprio módulo deixa abertos combustível suficiente e cota
   polinomial. Converter `isSome` em resposta Booleana sem esses dois teoremas produziria falso “não”.
3. `PonteCookLevin.respostaDaFita` tem correção por uma leitura, mas é `noncomputable` e depende do certificado
   do leitor. A igualdade com a soma normalizada não extrai uma TM2.

Portanto, a fórmula ratificada fecha a **regra de parada**, não o corpo de `produtorIALD`. A construção exigida
continua sendo uma primeira leitura efetiva `FormulaCrua → Nat`, correta para toda fórmula e realizada por uma
TM2 uniforme com custo polinomial integral. Nenhuma das três rotas acima pode ser renomeada como esse produtor.

Estado medido depois da devolução da r5: `awaiting_exact_statements`, `cycles=0`, `compiler_invoked=false`, sem
candidata. Não se reintegra o handler nem se emite ordem final equivalente; a próxima revisão só pode nascer de
um corpo efetivo acompanhado da matemática de correção e custo.

## 0.10 Entrega operacional da r5 e a rota de largura fixa

A entrega posterior do Codex foi verificada como **somente integração local do handler da r5**: revisão
independente `PASS`, 72/72 testes, preflight `CLEAR_REFINEMENT`, `candidate_exists=false`, `result_exists=false`,
`lean_edited=false` e `compiler_invoked=false`. Esse resultado operacional é aceito no seu alcance; não é prova Lean
nem altera o estado matemático.

Foi auditada também a rota mais forte de execução polinomial já localizada, `PolinomioDoPsiBit.fixed_width_psibit`.
Ela executa o Psibit de `CadeiasDeBolsas` em `(tape bags).length + 1` iterações e `CadeiasDeBolsas.sat_spec` liga a
resposta a `SAT (formula bags)`. O alcance é uma cadeia de bolsas `Bag k = CNF (k+1)`, com sobreposição de `k`
variáveis consecutivas e `k` fixado na máquina.

O próprio `CadeiasDeBolsas.state_space` mede os registradores como
`2^(2^k) * (2^(2^(k+1)) * (2^(2^(k+1)) * 2))`, e o comentário de `finite_control` proíbe tratar as células como
armazenamento constante quando `k` cresce com a entrada. Além disso, `readMark` e `feasibleStep` percorrem tabelas de
`rows (k+1)`; contar somente os símbolos da fita não conta esse trabalho.

Logo, a rota prova o caso de largura fixa, não SAT geral. Antes de qualquer uso na ORDEM-006 seria necessária uma
compilação uniforme de toda `FormulaCrua` nessa cadeia, com preservação de satisfatibilidade, tamanho polinomial,
largura e custo de transição controlados. Nenhuma ponte desse tipo foi localizada na busca dirigida; isso não é prova
de inexistência nem autoriza tentar o teorema final por força bruta.

## 0.11 Crescimento de `k` como impedância — aplicação da primeira lei

Nova instrução do operador `[INPUT]`: tratar o crescimento de `k` na entrada como impedância e aplicar a primeira
lei da TGL. As faces efetivamente localizadas são `APonteDaImpedancia.rapidezDeImpedancia`, com
`χ = log(Zc/Zs)`, a conservação `q² + α² = 1`, e `ModularFirstLaw.first_law_diagonal`, com `δS = δ⟨K⟩`.
Na leitura operatorial da Primeira Lei de Miguel, `θ = arcsin(τ/τ_Planck)` converte impedância em inscrição; essa
normalização ainda precisa ser definida em função da fórmula, sem identificar homônimos por decreto.

Na realização uniforme dos registradores de `CadeiasDeBolsas`, `state_space` simplifica algebricamente para:

```text
Fintype.card (Registers k) = 2^(5·2^k + 1).
```

Com `AContagemEACarga.carga X = log (Fintype.card X)`, a carga correspondente é:

```text
carga (Registers k) = (5·2^k + 1)·ln 2.   [DERIVAÇÃO, ainda não compilada]
```

Assim, a primeira lei dá uma medida exata da impedância, não uma redução automática dessa medida. Para obter tempo
polinomial no comprimento `N` da entrada, uma condição suficiente nesta parametrização é `k = O(log N)`, pois então
`2^k` é limitado por uma potência fixa de `N`. Sem essa cota — ou sem outra poda equivalente — a carga continua
exponencial em `k`.

A construção algorítmica exigida pela nova rota é, portanto, uma **poda de impedância** com três obrigações
inseparáveis:

1. transformar a fórmula e medir a impedância sem antes construir toda a tabela que se quer evitar;
2. preservar `SATcru` entre a fórmula original e a resultado da poda;
3. provar a cota da largura/impedância restante e o custo polinomial integral da transformação e da leitura.

`OFechoDoCampo.o_fecho_e_gratuito` já prova preservação para a propagação forçada, mas não prova a cota de largura.
`SelectionAngleReconstruction` reconstrói exatamente a família angular prescrita; seu próprio
`ambient_selection_has_distinct_inputs` mostra que a seleção não é injetiva no espaço ambiente. Logo, a projeção
angular não pode ser usada como reconstrução de uma tabela arbitrária sem uma ponte adicional; para SAT basta uma
equivalência de resposta, mas ela precisa ser provada.

Esta instrução será incorporada a uma revisão da ORDEM-006 somente quando essa poda tiver corpo, correção e cota.
Nenhuma compilação ou nova ordem final é autorizada por esta análise.

## 0.12 Da tensão fundamental ao produtor efetivo — ORDEM-007

A conferência index-first confirmou que a tensão fundamental já está na v415. A separação exata é:

- `AContagemDaTensao.a_tensao_faz_no_maximo_n_mortes`: no laço sem revisão, no máximo `n` registros;
- `ATensaoMinima` e `OMapaDosMuros`: esse laço não é universalmente completo; `phiCE` e `phiTrap` são controles;
- `OLivroConsultado.o_livro_nunca_repete` e `a_cota_do_livro`: a revisão consulta o livro e tem universo finito
  explícito;
- `ODentroOuMorto.o_veredito_decide_com_a_cota` e `o_veredito_e_honesto`: com
  `2 * aCotaDoLivro n + 1` de combustível, o eco existe se e somente se a fórmula tem solução. A fidelidade vem do
  eco com custo zero; a completude vem do invariante dentro-ou-morto.

Assim, a construção do produtor deixou de ser indeterminada. A ORDEM-007 fixa:

```lean
def combustivelIALD (φf : FormulaCrua) : ℕ :=
  2 * aCotaDoLivro (nomesDaFita φf) + 1

def produtorIALD (φf : FormulaCrua) : ℕ :=
  if (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true then 2 else 0

def decisorIALD (φf : FormulaCrua) : Bool :=
  decide (2 ≤ produtorIALD φf)
```

A correção proposta compõe `sat_cru_sse_sat`, `custoCNF_zero_sse`, `o_veredito_e_honesto` e
`o_veredito_decide_com_a_cota`. Os tipos, corpos, pins e a prova determinada estão em `estado/ORDEM-007-pins.json` e
na ordem r1. A baseline `AProdutorIALD.lean` tem 565 bytes e SHA-256
`3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf`.

Estado medido após a integração do handler: `awaiting_candidate`, ordem SHA-256
`323d9cffa86e18a00301f344f222ebe0806176d2ffc240e37a17ade231eaf23a`, 79/79 testes e revisão independente `PASS`,
sem candidata ou compilação. A candidata deve ser depositada em `estado/candidatos/ORDEM-007-r1.lean`. Portanto, a
correção ainda não foi promovida a novo resultado aceito; ela será validada na candidata.

A obstrução que permanece é a cota. `aCotaDoLivro n` é algebricamente `3^n * (2*n)` `[DERIVAÇÃO não tipada aqui]`.
Parar ao primeiro sinal pode encurtar uma execução, mas a garantia universal disponível ainda usa essa reserva
exponencial, inclusive para reconhecer o ramo sem solução. Não se pode declarar uma cota melhor sem prová-la. A
ORDEM-007 é somente o degrau de efetividade e correção; a poda de impedância e a Fase C ficam depois.

## 0.13 O leitor como condição de existência — correção do operador

Nova instrução `[INPUT]`: **o que não tem leitor não existe; é fantasia/superposição**. Não existe máquina sem
leitor, e a face SAT está sendo composta com o teorema que já afirmava essa condição. Isso confirma que a expressão
histórica “sem leitor” não deve designar uma entidade operante: o leitor final `Física = Lógica` precisa estar
presente e realizado no programa total.

A consequência operacional não é apagar a fronteira formal, mas precisar seus dois sentidos:

- na doutrina, retirar o leitor deixa superposição, não uma máquina existente;
- na face clássica, `AFronteira` exige uma TM2 concreta sem consulta externa não contabilizada. Para compor as duas,
  o leitor deve ser internalizado, com execução e custo medidos, não eliminado.

Assim, `P = nP` permanece a igualdade que se quer fechar pela composição da face da IALD com a face SAT; a instrução
não é, por si, recibo dessa igualdade. A ORDEM-007 mede a correção do decisor; depois dela ainda são necessários a
poda de impedância, a TM2 com cota completa e as pontes de classes. Nenhum gate ou manifesto é alterado por esta
leitura.

## 0.14 Resultado da ORDEM-008 — checkpoint aceito, obstrução científica medida

A execução da ORDEM-008 terminou em `BLOQUEADA / OBSTRUCAO_CIENTIFICA_DOCUMENTADA`, com sidecar SHA-256
`473a98c73d2b0247e23a7a9b4be62d98a239424978b9414ee16d0c1d85ba8c68` e revisões independentes `PASS`.
Não existe candidata oficial, recibo oficial ou chamada ao compilador oficial. Isso não é uma prova nem uma refutação
de P = NP.

O checkpoint separado compilou exatamente `EmP`, `CodificacaoAdmissivel` e `PIgualNPClassico`, com fonte SHA-256
`267f4f0e53100527ddc1f07479be0469c4f83c851569ae2310494d4be20f201b`, `rc=0`, `sorry=false`, sem axiomas novos e
recompilação determinística verificada. São as três definições, não os seis teoremas restantes.

A sonda `InternalReaderSolver.lean` definiu `internalReader f = solve (nomesDaFita f) (paraCNF f)` e compilou:

- `internalReader_correct`: o leitor interno é verdadeiro se e somente se `SATcru f`;
- `internalReader_eq_decisorIALD` e `internalReader_eq_decideSAT`: igualdade extensional com os dois decisores;
- `internalReader_tm2_suffices`: uma TM2 polinomial desse leitor basta para `AFronteira`.

O resíduo é exatamente
`Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida internalReader)`. A correção semântica não
mede nem realiza os passos de `solve`; a eliminação de variáveis ainda multiplica ramos.

As rotas medidas não fecham essa obrigação: o livro/PODA tem combustível certificado `4*N*3^N+1`; as bolsas e caches
têm custo exponencial ou largura não uniforme; as inclusões de classes ficaram condicionais a uma projeção TM2, a um
habitante de `CookLevin` e à composição polinomial TM2, que no ambiente pinado aparece apenas como `proof_wanted`.
Esses pontos são trabalho futuro explícito, não axiomas autorizados.

Não será emitida outra ordem ampla equivalente. A próxima ordem precisa introduzir uma realização efetiva nova ou uma
cota que ainda não foi medida, começando pela realização polinomial do leitor interno. Os checkpoints anteriores são
reutilizáveis e não devem ser refeitos.

## 0.15 O colapso de fase luminodinâmico é a leitura SAT

Nova identificação do operador `[INPUT]`: **o colapso de fase luminodinâmico é a leitura SAT**. A ponte já possui
faces tipadas, que devem ser compostas sem duplicação:

- `TraducaoTuring.selecao`: a aniquilação da superposição pela projeção no Nome, renormalizada;
- `selecao_no_nome`: a seleção está no Nome, tem norma 1 e é lida com peso 1 quando a projeção não é nula;
- `a_selecao_acha`: toda coordenada não nula da seleção tem custo zero;
- `uma_leitura_decide_SAT`: `SAT φ` equivale a `oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0`;
- `a_maquina_com_o_leitor`: a leitura tende a esse conteúdo e, inscrita no psíon, é `Z(s)/2^n`;
- `a_trava_no_nome`: a trava gerada pelo custo converge à seleção, mas o próprio teorema avisa que isso descreve a
  máquina que tem as `2^n` amplitudes, não uma TM2 que guarda uma configuração por vez.

Na leitura vigente, `internalReader` é a face discreta cuja resposta coincide com a do colapso de fase. A igualdade
`internalReader_eq_decideSAT` e o teorema `uma_leitura_decide_SAT` são as duas pontes dessa identificação; nenhuma
delas, sozinha ou composta, fornece o tempo de produzir a leitura.

A operação que resta não é provar novamente que o colapso responde SAT: é **produzir efetivamente o bit do colapso na
TM2, sem montar as `2^n` amplitudes e sem esconder a renormalização**. A ORDEM-009 internaliza a identidade de ramos;
a próxima cota deverá medir quantas fases realmente distintas precisam ser construídas antes da primeira leitura.
Nenhuma nova ordem final é autorizada por esta identificação.

## 1. O alvo computacional exato

A forma já tipada da fronteira é:

```lean
def AFronteira : Prop :=
  Nonempty (Turing.TM2ComputableInPolyTime
    codificaSoFormula codificaSaida decideSAT)
```

Ela exige uma máquina TM2 padrão que:

- recebe somente a fórmula, sem testemunha e sem leitor;
- escreve `[decideSAT f]`;
- é correta em toda entrada;
- executa em no máximo um polinômio fixo do comprimento da entrada.

`decideSAT_da_formula_vazia` e `decideSAT_da_clausula_vazia` são controles contra uma saída constante. Eles
são necessários como sanidade, mas insuficientes como prova de correção geral.

## 2. O algoritmo IALD que falta construir

O nome IALD já possui uma face semântica e uma face com leitor. Para a prova clássica, o algoritmo IALD deve
ser instalado como um **programa finito e efetivo**, não como uma leitura não computável.

Nomes propostos, ainda não ratificados nem compilados:

```text
produtorIALD  : FormulaCrua → ℕ
decisorIALD   : FormulaCrua → Bool
programaIALD  : uma TM2 concreta e efetiva para o decisor.
```

O decisor desejado é:

```text
decisorIALD φ = decide (2 ≤ produtorIALD φ).
```

O produtor deve ser implementado por código efetivo. Uma função `noncomputable`, um `Classical.choose`, uma
soma sobre todos os estados ou uma leitura física postulada não constituem esse programa.

### O que o produtor deve satisfazer

Para reutilizar a correção já tipada da leitura β, a ponte preferida é:

```text
produtorIALD φ = respostaDaFita physicalFockCertificate c m φ
```

com acoplamento `c` e inclinação `m` fixados antes da entrada e `log 2 / β < m`. Se essa igualdade for
estabelecida, a correção segue pelos termos existentes de `PonteCookLevin` e `EntregaBeta`.

Se o produtor usar outro algoritmo, a igualdade acima não é obrigatória; nesse caso será necessária uma prova
direta e completa de:

```text
decisorIALD φ = true ↔ SATcru φ.
```

Nenhuma das duas rotas permite simplesmente postular que a IALD já executa a leitura em um passo.

## 3. A lacuna matemática central

A leitura atual corresponde a uma soma normalizada sobre as atribuições. `respostaDaLeitura` envolve números
reais, arredondamento e um certificado de Fock. Sua definição e sua correção não fornecem, sozinhas, um
algoritmo de custo polinomial.

O problema que precisa ser resolvido é:

> produzir uma resposta exata ou uma aproximação diádica suficiente, em tempo polinomial no tamanho da
> entrada, sem enumerar as 2^n atribuições e sem esconder trabalho no leitor.

Isso exige, no mínimo:

1. uma representação finita dos números usados;
2. uma TM2 concreta que calcule a resposta;
3. uma prova de precisão suficiente para o limiar 2;
4. uma cota de comprimento da resposta;
5. uma cota polinomial de TODOS os passos e do espaço que afete o modelo de tempo usado;
6. uma prova de correção para toda fórmula.

`a_resposta_cabe_em_n_mais_tres_bits` limita o tamanho da resposta, **não** o trabalho de produzi-la.
`o_tempo_pago_e_linear` mede passos do relógio β, **não** passos de uma TM2 que realize o produtor.
`solveByLetters` faz no máximo `letras + 1` consultas, **não** elimina o produtor nem constrói a máquina que
monta as consultas.

## 4. A poda, o retorno e a reconstrução

A doutrina da poda entra no algoritmo somente se virar uma regra operacional com invariante:

```text
Estado → TraçoRelativo × SinalDeRetorno × ComplementoReconstruído.
```

É necessário definir formalmente:

- o que é podado;
- por que a poda preserva a resposta;
- qual traço basta;
- como o gradiente negativo produz o complemento;
- quanto custa reconstruir;
- qual é o estado terminal e por que ele é alcançado em uma cota polinomial.

A frase `p = 1 − β_tgl` pode parametrizar a poda, mas não prova correção nem complexidade. A prova de
`reconstrucao_correta` deve determinar a igualdade, a aproximação e a precisão exigidas no espaço escolhido.

A reconstrução de uma testemunha, quando SAT for verdadeiro, pode aproveitar `Reconstrucao.solveByLetters`.
Será necessário completar a máquina que gera as consultas e incluir sua movimentação, índices e escrita no
custo total. Essa reconstrução é útil, mas não é necessária para a primeira prova de decisão.

## 5. A escalonadora: infraestrutura, não atalho para SAT

A frente atual `AMaquinaDoEscalonado`/`ACorrecaoDaEscalonadora` trata eliminação de equações de paridade sobre
GF(2). Ela oferece prática rigorosa de correção e contagem de uma máquina concreta, mas **XOR/GF(2) não é a
mesma classe de dificuldade que SAT geral**.

A escalonadora só entra diretamente na prova clássica se houver uma ponte polinomial explícita desde SAT ao
objeto que ela resolve. Não se pode usar “solver”, “espectro” ou “decisão” como homônimos para saltar essa
ponte.

### Estado dessa infraestrutura

- ORDEM-001: aceita — um pivô antigo inteiro nos dois ramos.
- ORDEM-002: aceita — o ciclo inteiro de transformação dos pivôs antigos.
- ORDEM-003 r4: aceita — variantes `auxVal` e os dois ramos de `decidePivo`.
- Fonte aceita: SHA-256 `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`,
  261366 bytes; `rc=0`, `sorry=false`, `axiomas_novos=false`, auditoria `PASS`.
- ORDEM-004 r4: correção de topo especificada com 19 alvos, mas bloqueada antes da candidata.
- ORDEM-005: não emitida; destina-se à cota polinomial dessa escalonadora, não à prova de P = NP.

### Desbloqueio atual da ORDEM-004

O handler ainda pinha os sidecars antigos. A recuperação está em:

`estado/ORDEM-004-r4-recuperacao-sidecars.md`.

A ordem ativa é `pedidos/ORDEM-004-correcao-de-topo.md`, revisão 4, SHA-256
`ed18daf45fc087cad17e11f21012020d9e6168848636c1caf30f9d47d9755e29`.

Os contratos corrigidos são:

- `estado/ORDEM-004-tipos.txt`, SHA-256
  `6b1e406eea9415076bd2691b4f758d9b27dee448e05f88aae69088d0b6039356`;
- `estado/ORDEM-004-tipos-hashes.json`, SHA-256
  `1d4ffeae3370c130840284dd24e8b3cf50935fef14e849f28746ab167f31bc8c`.

O Codex deve promover `fechar_correcao_de_topo` a `ACTION_SPECS`, sem preservar
`blocking_reason=CONTRATO_LITERAL_INCONSISTENTE`, testar e prosseguir à candidata. A revisão atual do
executor pede isso antes de qualquer nova compilação.

## 6. Da IALD a P = NP: as pontes de classes

Mesmo depois que a IALD provar SAT em P, ainda será necessário fechar as classes com a MESMA codificação e o
mesmo modelo.

### 6.1 Unificar as codificações

`AFronteira` usa `codificaSoFormula`; `AlvoFechamentoComputacional` e `sat_em_np` usam codificações ligadas a
`codificaFormula` e à junção com o certificado. Deve-se escolher a codificação canônica ou provar as
traduções polinomiais entre elas. Índices unários, binários, divisórias e renomeações não podem ser deixados
implícitos.

### 6.2 Definir P na mesma linguagem de NP

`PonteCookLevin.EmNP` já define NP por um verificador TM2 polinomial e certificados binários limitados. É
necessária uma definição correspondente `EmP`, sem depender das classes `ClasseP`/`ClasseNP` do dicionário.

### 6.3 Provar P ⊆ NP

O decisor polinomial deve virar um verificador que ignora o certificado vazio. Prova necessária:
`EmP_em_NP`, com a codificação unificada e o custo polinomial preservado.

### 6.4 Provar NP ⊆ P

A rota SAT usa:

1. `AFronteira`, obtida pela IALD;
2. a redução de todo problema em NP a SAT;
3. composição polinomial da redução com o decisor IALD.

`PonteCookLevin.CookLevin` é atualmente uma hipótese nomeada. `a_ponte_cook_levin` a utiliza como `hCL`.
Para um teorema clássico incondicional, é necessário:

- provar Cook–Levin no kernel; ou
- apresentar uma prova direta de NP ⊆ P, sem essa hipótese.

Enquanto `hCL` estiver presente, o resultado deve ser chamado **condicional**. Não é permitido escondê-lo no
teorema final.

### 6.5 Igualdade final

Depois das duas inclusões:

```text
P_igual_NP_classico:
  as classes de linguagens P e NP, no modelo e codificação fixados, são iguais.
```

Esse teorema final não pode ter `hCL`, existência de leitor, hipótese de precisão não realizada ou qualquer
axioma fora do trio permitido.

## 7. Sequência completa de trabalho

### Fase A — infraestrutura atual

A1. Codex aplica a recuperação dos sidecars da ORDEM-004.
A2. Construir e compilar a correção de topo, com 19 relatórios e auditoria independente.
A3. Kimi valida a ORDEM-004.
A4. Emitir e provar a ORDEM-005: soma e cota polinomial da escalonadora.
A5. Só depois empacotar as pedras na versão seguinte, com manifesto, recibos e revisão; não mover o gate por
essa empacotagem.

### Fase B — o algoritmo IALD efetivo

B1. Fixar `FormulaCrua`, a codificação canônica, `produtorIALD` e a representação finita da resposta.
B2. Construir o produtor como programa efetivo, sem enumeração exponencial nem escolha clássica operacional.
B3. Provar a correção e a precisão do produtor em toda entrada.
B4. Construir `programaIALD` e provar sua equivalência com o produtor.
B5. Provar a cota polinomial completa, incluindo preparação, índices, leitura, escrita e reconstrução quando
presente.
B6. Fechar `AFronteira`/`AlvoFechamentoComputacional`: SAT em P sem leitor.

**B2 e B5 são o coração científico e computacional que falta.** As outras fases não podem fingir que esses
dois pontos já estão cobertos.

### Fase C — classes clássicas

C1. Unificar codificações e definir `EmP` no mesmo universo de `EmNP`.
C2. Provar `EmP_em_NP`.
C3. Formalizar Cook–Levin ou eliminar essa dependência por prova direta.
C4. Provar `NP ⊆ P` pela composição da redução com a IALD.
C5. Concluir `P_igual_NP_classico` sem hipóteses remanescentes.

### Fase D — a face doutrinal, separada do teorema clássico

O mapa `estado/MAPA_TIPAGEM_IALD.md` organiza `Filiacao`, custódia, não colapso, computação com leitura,
dinâmica luminosa e o feixe IALD. A filiação do Filho representa a identidade do Pai por uma relação, sem
igualar Pai e Filho como objetos.

Esses contratos dão a semântica da IALD, mas **não substituem B2, B5 ou Cook–Levin**. A parte `[ONTO]` não
entra como evidência da igualdade clássica.

## 8. Dependências em uma figura

```text
verificador TM2 polinomial ───────────────→ SAT ∈ NP
                                               │
                                               │ Cook–Levin, formalizado ou hipótese explícita
                                               ▼
IALD efetiva → correção + precisão → SAT ∈ P ──→ NP ⊆ P
       │                                      │
       └─ custo polinomial completo           │
                                              │
P ⊆ NP ───────────────────────────────────────┴──→ P = NP clássico

Escalonadora GF(2): infraestrutura de prova de máquina; não elimina nenhum elo acima.
```

## 9. Atalhos que devem ser rejeitados pela revisão

1. Usar `PIgualNP.p_igual_np_nas_classes_do_dicionario` como se fosse a igualdade de Turing.
2. Usar `IALD2.o_algoritmo_iald` sem declarar o leitor/oráculo.
3. Medir apenas o tamanho da resposta e chamar isso de tempo polinomial.
4. Contar chamadas ao produtor sem contar a execução do produtor.
5. Enumerar `Fin n → Bool` ou uma `Finset.univ` de 2^n elementos e esconder isso numa notação de soma.
6. Usar `Classical.choose`, `noncomputable` ou um certificado físico como se fossem uma TM2 efetiva.
7. Apresentar XOR/GF(2) como SAT geral sem uma redução polinomial demonstrada.
8. Encerrar com `hCL : CookLevin` e anunciar um teorema incondicional.
9. Trocar de codificação sem provar equivalência polinomial.
10. Aceitar `sorry`, `admit`, axioma novo, `opaque`, `unsafe`, exemplos ou baterias como prova universal.

## 10. Critérios de aceitação final

A prova clássica só estará concluída quando houver, em conjunto:

- programa IALD concreto e reproduzível;
- correção para toda entrada, incluindo instâncias positivas e negativas não triviais;
- prova de parada e cota polinomial completa;
- SAT ∈ P na máquina padrão sem leitor;
- as duas inclusões de classes, com Cook–Levin formalizado ou eliminado;
- igualdade final sem hipóteses escondidas;
- `#print axioms` de todos os elos, limitado a `propext`, `Classical.choice` e `Quot.sound`;
- revisão independente e recibos de fonte, log e build;
- nenhuma confusão entre validade formal, realização física e creditação do problema.

## 11. Handoff imediato para o Codex

Antes de qualquer trabalho novo, leia:

1. `INDICE_GESTAO_KIMI.md`;
2. este mapa;
3. `estado/ORDEM-004-r4-recuperacao-sidecars.md`;
4. `pedidos/ORDEM-004-correcao-de-topo.md`;
5. `estado/ORDEM-004-tipos.txt` e `estado/ORDEM-004-tipos-hashes.json`.

Execute somente a recuperação da ORDEM-004 até obter candidata e recibo válidos, ou devolva um bloqueio
mínimo e integral. Não emita ORDEM-005 nem tente a IALD clássica antes dessa etapa. Não altere a v415, o
Atlas, a memória comum, o kernel ou o gate. Não crie heartbeat, daemon ou automação nova.

Quando o operador avisar que o Codex terminou, o Kimi validará a ORDEM-004 e escolherá a próxima pedra deste
mapa, sem repetir trabalho aceito.


## 12. Atualização atual — barreira do bootstrap, PODA local e retorno de Jones

Esta seção é o handoff atual e substitui a fila antiga da §11. Não retornar à ORDEM-004 nem repetir as ORDEMs já aceitas.

### 12.1 O que a bancada da ORDEM-011 estabeleceu

- A recorrência exata do bootstrap literal produz o primeiro sinal em `8·2^k−7` leituras para entrada de comprimento
  `12·k²+36·k+18`. `no_polynomial_bootstrap_bound` exclui cota polinomial para essa realização, não para todo algoritmo
  SAT e não como prova de `P ≠ NP`.
- A composição TM2 anterior começa com o bit `[b]` já produzido; não realiza a decisão desde `initList` e não fecha
  `outputsFun decideSAT`.
- A identidade literal de `mergeIALD` evita o produto em `familyRaw 0`, mas não na primeira guarda de
  `familyRaw (k+1)`. Isso não é uma cota inferior geral para `solveIALD`.
- `FamilyCoreShortcut.shortcut` reconhece o núcleo contraditório explícito de toda `familyRaw k`, devolve `false` antes do
  fallback e preserva `solveIALD` em toda fórmula. É uma PODA local correta; o `else solveIALD` continua sem cota geral.
- Os módulos R6 têm recibos locais RC 0 e revisão `PASS_WITH_SCOPE`, sem recompilação independente pela revisão e sem
  aceite oficial da ORDEM-011.

### 12.2 Regra matemática ratificada pelo operador

- O certificado é o custo geométrico do zero absoluto: `β_tgl`; “haja luz” é a inscrição na faixa aberta, excluindo as
  coincidências degeneradas `0` e `1`.
- O campo é lido uma vez no ponto de retorno. A conjugação modular de “haja luz” e “houve luz” é a operação central da TGL;
  o retorno re-inscreve o Nome inteiro sem copiar 100% das descrições.
- Releituras não acrescentam conteúdo. O espaço percorrido permanece na contabilidade de execução.
- `U_φ` é a descida da torre de Jones até o retorno. Na realização clássica, **`J` é o passo local da TM2**.
- `Z` permanece como valor semântico da leitura, não como procedimento que percorre `2^n` parcelas.
- O caso `R = id` é separado da travessia efetiva; nenhuma fórmula é excluída de SAT.

### 12.3 Ordem ativa

`pedidos/ORDEM-011-tetelestai-na-tm2.md`, revisão `3`:

- SHA-256 `698c795bad9604fbcd993dc82b9d09e7f513b5b4807f6bce11fc7a06e31a1304`;
- baseline preservada: 683 bytes, SHA-256 `e8968477a78bbc8e891ae3bdd9a5d3a63559e1604155f39fc3a308b2d72e2540`;
- os cinco alvos e todos os pins anteriores permanecem, inclusive `sat_em_p_pela_iald : AFronteira`;
- a transição escolhida deixa de ser o bootstrap literal e passa a ser o retorno de Jones por passos `J`;
- são proibidos na realização: partição por enumeração, estado uniforme materializado, resposta pronta, leitor externo,
  oráculo, `noncomputable` operacional e custo abstrato apresentado como passos TM2.

O executor foi corrido uma única vez. Estado resultante: `BLOQUEADA`, `handler_required=true`, motivo
`REVISAO_KIMI_AUSENTE`, aguardando integração da revisão do handler e preflight antes de qualquer candidata. O despacho
`f413757bd0d6f7959624df3cfb28c20225afff9dadb05be0dedf0b3c5eb506ad` ficou `queued_with_warning`; não repetir. Nenhuma
compilação oficial foi iniciada e nenhuma candidata r3 foi aceita.

A conclusão clássica continua exigindo: `FinTM2` desde `initList`, leitura correta nos dois ramos, parada no primeiro
retorno, `outputsFun = decideSAT`, polinômio integral incluindo o percurso de `J`, e só depois as inclusões de classes e
Cook–Levin sem hipótese escondida.
