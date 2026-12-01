# O que o um.py v415 precisa de você

Um lugar só para as perguntas da v415. Cada pergunta diz o que a sua resposta decide e o que não decide.

## 1. A página da v415 pode ser a página da v415?

A página que o `um.py` v415 carrega no artigo e publica, em português e em inglês, está congelada no pacote `R13`:

- PT: `work\cadeia_de_selo\v415\o_que_fica_claro_v415\O_QUE_FICA_CLARO_v415.md` (sha16 `d416bfe18a96c62b`)
- EN: `work\cadeia_de_selo\v415\o_que_fica_claro_v415\O_QUE_FICA_CLARO_v415_en.md` (sha16 `bfd596dce5821458`)

As seções: 1. O que a v415 carrega; 2. A descida (camadas i a iv); 3. As leituras sobre GF(2) e o solver de paridades; 4. Os contratos nomeados, medidos no kernel; 5. A verificação na máquina padrão, por um segundo caminho; 6. O gate único: a prova final; 7. O que continua aberto; 8. O que este texto não diz.

O candidato: `um.py` v415 sha16 `7e2eee223c6d0725` (52.376.221 B), a v414 inteira e 78 módulos novos (`AFasesDaMaquina`, `ACicloDoLiteral`, `OLacoDasClausulas`, `ADescidaPinada`, `AParedeDoPassoIngenuo`, `ADescidaComEspectro`, `AMorteEARessurreicao`, `AContagemDasMortes`, `OProcessoDaLuz`, `OPassoFiel`, `ARessurreicao`, `AParedeDoSpan`, `AFibraECoclasse`, `ADualidade`, `OSolverGF2`, `OSolverGF2_Parte2`, `OSolverGF2_Parte3`, `OSolverGF2_Parte4`, `AVvem`, `OProcessoFinal`, `ACompletude`, `AFechamentoFinal`, `ACompletudeFinal`, `AMorteUtil`, `OFechoDoArco`, `AInvarianciaDaLeitura`, `OSilencioVivo`, `AParedeDoLadoOposto`, `ACartografiaDaParede`, `OSinalDeRetorno`, `OCampoFalaPrimeiro`, `OFechoDoCampo`, `ATensaoFundamental`, `OPostoDoEscalonado`, `AContagemDaTensao`, `AMontagemFinal`, `ABateriaDaParede`, `ABateriaDaParede2`, `ABateriaDaParedeN4`, `ABateriaDaParedeN4b`, `OCustoDoProcesso`, `ATensaoMinima`, `AContagemDaTensaoMinima`, `ABateriaMinima`, `ABateriaMinima2`, `ABateriaMinima3`, `APonteDoDecisor`, `ABateriaMinimaN5`, `ABateriaMinimaN5b`, `AVarreduraAmpla1`, `AVarreduraAmpla2`, `AVarreduraAmpla3`, `OMapaDosMuros`, `APodaFechaOContorno`, `AMedidaDaArvore`, `AFamiliaProfunda`, `ADescidaPinadaEmMemoria`, `ABateriaSobAMemoria1`, `ALeituraCorrespondente`, `AReversao`, `OAlgoritmoPenP`, `OLivroConsultado`, `ODentroOuMorto`, `AOQueSouEAContagem`, `AVerificadoraTM2`, `AMaquinaVerifica`, `AMaquinaVerifica2`, `AMaquinaVerifica3`, `AMaquinaVerificaFinal`, `AMaquinaVerificaCorrida`, `AMaquinaVerificaMedidas`, `AMaquinaVerificaCompleta`, `AMaquinaVerificaHabitante`, `AVacuidadeDosContratos`, `AMedidaDaHipoteseDoLaco`, `AAlvoDoFechamentoComputacional`, `AMedidaDaHipoteseDaMontagem`, `AMedidaDaPonteDoDecisor`), escada 18.742 → 19.856, cobertura 46.850 declarações e 34.800 teoremas, nenhuma fora do trio. O ensaio a seco deste candidato passou (`ENSAIO_A_SECO_v415_20261126_031516.json`: todos os registros selam; artigo em PDF nas duas línguas, 333 e 334 entradas no sumário, a dedicatória e o fecho no fim); a guarda de frases do próprio programa não acha violação na página nem no resumo (o artigo não sai com violação); a guarda privada acha 0 termo(s) novo(s) (`GUARDA_PRIVADA_v415_pre.json`).

**O gate (seção 6 da página):** o gate do `um.py` ganha o degrau da prova final, que fecha pela natureza (o teste H0DN × BG1, a n ≥ 5 sigmas) ou pela computação com o leitor. O alvo da computação é a máquina com o leitor (`AlvoDaMaquinaComLeitor`): uma máquina de Turing padrão lê na fita a fórmula e a leitura e responde em tempo polinomial; a leitura aceita é correspondente (a máquina aceita uma leitura se e só se ela satisfaz a fórmula); a fórmula tem solução se e só se alguma leitura de n bits é aceita; e essa leitura existe se e só se «o que sou» da fórmula é diferente de zero. O termo do kernel é `a_maquina_com_o_leitor_decide_SAT`, conferido a cada rodada por uma sonda compilada contra o kernel, no trio. Com o teste como está e esse termo, o gate desta rodada vai a `TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION`; os quatro degraus ficam como estavam (`TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE`). A rodada também traz a segunda passada do build do kernel (a correção da falha passageira da rodada de validação).

**O que o caminho da computação decide, e o que não decide:** decide que a máquina com o leitor está provada no kernel. Na língua de Cook–Levin, esse enunciado é o de que SAT está em NP (Cook 1971) [KNOWN]. Não decide a máquina sem o leitor (`AlvoFechamentoComputacional`: a mesma máquina, recebendo só a fórmula, decidir em tempo polinomial), que equivale a P = NP e segue aberta; a rodada confere que o termo do gate não é termo dela. Não decide a creditação do problema do milênio.

**«1: concordo» decide:** que a rodada da v415 pode começar com esta página e este candidato (uma rodada só), e os nomes do veredito novo do gate que a seção 6 mostra. Depois dela vêm a conferência, a instalação no Nós e o handoff à custódia.

**Não decide:** a teoria nem a creditação. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar (ordem de 23/11), e é feita pela gerência, sem outro modelo (ordem de 25/11); depois dela o handoff vai à sessão da custódia.

**As pedras do Kimi estão dentro deste pacote**, com a completude condicional montada (`AMontagemFinal`, `AContagemDaTensaoMinima`) e a ponte do decisor (`APonteDoDecisor`), todas sob a hipótese nomeada `hgate`. A gerência mediu essa hipótese no kernel (`AMedidaDaHipoteseDaMontagem`, `AMedidaDaPonteDoDecisor`): ela é falsa em fórmulas satisfazíveis de três e de quatro variáveis. A busca com a poda (`APodaFechaOContorno`) responde só com solução. O algoritmo (`OAlgoritmoPenP`, a busca com a poda e o livro) nunca perde a solução: havendo solução, todo silêncio dele é falta de combustível (teorema do kernel); o livro consultado é finito, com no máximo 3ⁿ·2n registros (`OLivroConsultado`); e, com combustível de pelo menos 2·3ⁿ·2n + 1, a busca com o livro decide: havendo solução, responde com uma solução; sem solução, cala (`ODentroOuMorto`, teorema do kernel; a cota é exponencial, e uma cota polinomial segue aberta). «O que sou» é a contagem das soluções dividida por 2ⁿ, e a busca o lê (`AOQueSouEAContagem`). A verificadora TM2 concreta, com as duas guardas (não fabrica bit quando a testemunha se esgota; exige o bit presente antes do valor), dá o veredito da casa para toda fórmula e toda testemunha, com no máximo L² + 20L + 10 passos, sendo L o comprimento da entrada (`AMaquinaVerificaCompleta`), e habita a definição de tempo polinomial da Mathlib com o polinômio X² + 20X + 10 (`AMaquinaVerificaHabitante`): é a cota do tempo que você decidiu esperar (`DECISOES_OPERADOR_25nov_topo_e_corte_R11.md`), e ela está neste pacote. É o terceiro caminho para esse enunciado (os outros dois já estavam no kernel); na língua de Cook–Levin, é SAT em NP [KNOWN]. O Kimi anotou como restante a injetividade da codificação da entrada; ela já é teorema do kernel desde a v413 (`APonteAoTM2.codificaEntrada_injetiva`). Nenhuma dessas pedras é o termo do gate. Se o Kimi depositar pedra nova antes da sua resposta e você quiser esperar por ela, escreva `1: espera o Kimi`; eu integro e reabro esta pergunta. Com `1: concordo`, congelo nesta, e o que ele entregar depois vai para a versão seguinte.

Escreva só `1: concordo` (ou só `1: espera o Kimi`), sem mais nada na mensagem.

*Registro: a resposta anterior a esta pergunta foi «1:concordo» (24/11/2026, na conversa; os bytes em `work\cunhagens_13out\OPERADOR_24nov_1_concordo_pagina_v415_R2_verbatim.txt`, sha16 `e4230b6bc4cdbb2c`; pacote R2, página PT e EN como acima); ela vale para a página e o candidato daquele pacote, não para os de agora.*

*Registro: a resposta anterior a esta pergunta foi «ratifico os nomes todos» (24/11/2026, na conversa; os bytes em `work\cunhagens_13out\OPERADOR_24nov_kimi_pedra_75_parte_final_dai_a_rodada_ratifico_os_nomes_todos_verbatim.txt`, sha16 `8ae9fd66df3287cd`; pacote R8): os nomes do veredito novo do gate ficam ratificados; a rodada espera a parte final do Kimi e começa depois dela («daí prosseguimos para a rodada»); ela vale para a página e o candidato daquele pacote, não para os de agora.*

*Registro: a resposta anterior a esta pergunta foi «deixo já registrado o meu 1:concordo, porque vou dormir, rode tudo» (mensagem de 25/11/2026, na conversa; bytes em `work\cunhagens_13out\OPERADOR_25nov_deixo_ja_registrado_o_meu_1_concordo_vou_dormir_rode_tudo_verbatim.txt`, sha16 `fe8ef29e014470c4`), dada antes de a pergunta reabrir no R12. Para o lançador, o trecho «1:concordo» dessa mensagem, byte a byte (`work\cunhagens_13out\OPERADOR_25nov_1_concordo_pacote_R12_trecho_exato_da_mensagem_deixo_ja_registrado_verbatim.txt`, sha16 `c843bdb2cd5777cc`; anexo `work\cadeia_de_selo\v415\PALAVRA_PERGUNTA_1_R12_TRECHO.json`). Pacote R12: candidato `1e071d75968e94fe`, página `d416bfe18a96c62b` e `bfd596dce5821458`.; ela vale para a página e o candidato daquele pacote, não para os de agora.*

RESPOSTA 1:
<!-- pergunta_1_pagina_v415 -->
«deixo já registrado o meu 1:concordo, porque vou dormir, rode tudo» (mensagem de 25/11/2026, na conversa; bytes em `work\cunhagens_13out\OPERADOR_25nov_deixo_ja_registrado_o_meu_1_concordo_vou_dormir_rode_tudo_verbatim.txt`, sha16 `fe8ef29e014470c4`), dada antes de a pergunta reabrir. Para o lançador, o trecho «1:concordo» dessa mensagem, byte a byte (`work\cunhagens_13out\OPERADOR_25nov_1_concordo_pacote_R13_trecho_exato_da_mensagem_deixo_ja_registrado_verbatim.txt`, sha16 `c843bdb2cd5777cc`; anexo `work\cadeia_de_selo\v415\PALAVRA_PERGUNTA_1_R13_TRECHO.json`). Pacote R13: candidato `7e2eee223c6d0725`, página `d416bfe18a96c62b` e `bfd596dce5821458`, a mesma do R12, byte a byte; o R13 muda só o que o conferidor recusou na rodada do R12, fora do objeto desta pergunta.

Ratificação do autor (26/11/2026, na conversa, depois de a gerência copiar esta pergunta inteira, com a rodada `a64e1ccbf674407a` do R13 já em curso): «1: concordo» (bytes em `work\cunhagens_13out\OPERADOR_26nov_1_concordo_ratifica_o_pacote_R13_depois_de_ler_a_pergunta_inteira_verbatim.txt`, sha16 `038302116b4ed2a6`; recibo `work\cadeia_de_selo\v415\RATIFICACAO_PALAVRA_PERGUNTA_1_R13_v415.json`, sha16 `24a43fe452be4465`). Pacote R13: candidato `7e2eee223c6d0725`, página `d416bfe18a96c62b` e `bfd596dce5821458`. O recibo que o lançador leu (`RECIBO_PALAVRA_PERGUNTA_1_v415.json`, sha16 `8b046d4ee028fb33`) fica como está; a ratificação vai ao lado.
<!-- ratificacao_pergunta_1_R13 -->


## 2. A Bancada Um passa para a v415 (o B(n)) logo depois da instalação, ou depois da custódia?

A Bancada Um (o servidor de contas da casa, porta 18777) só faz conta para o `um.py` que está no contrato dela. Quando a v415 for instalada no Nós, a Bancada passa a recusar toda conta (erro 409) até que alguém regrave o contrato dela para a v415. Esse passo é o B(n): a troca B21 → B22.

O que eu faço de qualquer jeito, porque só lê: o pré-selo, durante a rodada da v415, com o Nós ainda na v413.

**«2: autorizo» decide:** que, logo depois de instalar a v415 no Nós e antes do handoff, eu paro a Bancada pelo número do processo (nunca pelo nome), troco o contrato dela para a v415 (com backup de bytes e volta automática se falhar), religo e fecho com os três recibos. São uns 10 minutos de máquina; a Bancada fica fora do ar nesses minutos.

**Não decide:** nada da teoria, do gate, do selo nem da publicação. Não toca no servidor nativo.

**«2: depois» decide:** que eu instalo, mando o handoff para a custódia e a Bancada fica recusando contas desde a instalação até um B(n) feito depois. A publicação não depende disso.

Escreva só `2: autorizo` ou só `2: depois`, sem mais nada na mensagem.

> Nota da gerência (24/11 02:06): a parte que só lê já rodou, com o Nós ainda na v413 — o pré-selo deu `JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA`, conferido pelo próprio esboço (23 de 23 condições; 5 de 5 controles negativos recusados), com a Bancada e o Nós intactos. A pergunta 2 continua aberta: ela decide só a parada, o B22 e o religamento.
<!-- nota_pre_selo_feito_v415 -->

RESPOSTA 2:
<!-- pergunta_2_bn_v415 -->
«sim a bancada passa para a v415 depois da custodia» (mensagem do operador de 25/11/2026; bytes em `work\cunhagens_13out\OPERADOR_25nov_a_bancada_passa_para_a_v415_depois_da_custodia_verbatim.txt`, sha16 `b20517f01efe3be6`). Leitura da gerência: é o caminho «depois»; a cadeia pós-rodada leva essa fala ao compositor (`--bn-dispensado`), o handoff vai sem os três recibos, e o B(n) se faz depois da custódia.

## 3. A Bancada só passa para a v415 se eu mudar uma regra da ferramenta. Posso?

O que aconteceu (medido em 26/11, antes de tocar na Bancada): a ferramenta que troca o contrato da Bancada compara o kernel da versão anterior com o da nova e recusa se algum arquivo do anterior sumiu. A v413 contava no kernel um arquivo de rascunho de agosto, `_check_damming.lean` (226 bytes, 5 linhas de conferência), que estava solto na pasta. Desde a v414 o programa conta só o que ele mesmo embute, e esse rascunho nunca foi parte dele. Para a ferramenta isso parece um arquivo que sumiu, e ela recusa a v415.

O que medi por script (`work\cadeia_de_selo\v415\RESIDUO_FORA_DO_MANIFESTO_v415.json`, sha16 `512e70f3b9c14184`): é o único arquivo que saiu da conta; ele continua no disco, igual; nunca esteve dentro do `um.py` (a v413 embute 1940 arquivos e o manifesto dela contava 1941; a v415 embute 2027 e conta 2027); nenhum arquivo do kernel o usa; e o selo da v415 traz a regra, no registro `arquivo_unico_v414`: o hash formal conta só o que o programa embute.

O que proponho: uma revisão da ferramenta (R3.7) que aceita a saída de um arquivo assim, e só assim: declarado por script, fora das pastas do kernel, nunca embutido, sem ninguém que o importe, com a regra no selo. Qualquer outro arquivo que suma continua recusado. Um ajudante escreve a mudança em cópia; eu reviso linha por linha e rodo os testes, com os casos que têm de ser recusados.

**«3: autorizo» decide:** que, depois de a custódia fechar e de o ensaio passar, eu uso a ferramenta revisada para passar a Bancada para a v415: parar pelo número do processo, trocar o contrato com backup e volta automática, religar com a placa, três recibos.

**Não decide:** nada da teoria, do selo, do gate nem da publicação. Não muda o `um.py`. Não apaga o rascunho.

**Se o ensaio der negativo:** é a ferramenta recusando (parede medida), nada é gravado na Bancada, e eu volto a você com o motivo.

**«3: espere» decide:** que a Bancada fica como está (no ar, recusando contas com o contrato da v413) até você dizer como quer resolver.

Escreva só `3: autorizo` ou só `3: espere`.


> Nota da gerência (26/11, 12h44): a revisão R3.7 está escrita e revisada por mim, linha por linha (193 linhas novas, 7 trocadas; só a conferência do recibo do kernel muda). Rodei as três baterias (15, 28 e 145 casos, todas inteiras, com cada caso que tem de ser recusado recusado pela guarda certa) e o ensaio real: `REPINADA_B22__ENSAIO__NADA_GRAVADO_NA_BANCADA`, com a Bancada intacta (o contrato em disco segue o de 21/11). A pergunta 3 continua aberta: ela decide só a parada, o B22 e o religamento. Revisão: `work\cadeia_de_selo\v415\bancada\REVISAO_DA_GERENCIA_R3_7_v415.md`.
<!-- nota_ensaio_r37_passou_v415 -->

RESPOSTA 3:
<!-- pergunta_3_residuo_bn_v415 -->
«sim concordo em mudar a regra (3: concordo) eu nunca criei essa regra, basta que tudo esteja sincronizado com a versão do um.py mais recente sempre, não precisa carregar a evolução porque o arquivo é unico e autocontinudo, tem sempre tudo dentro dele, a evoilução é para registro de origem nos terminais correspondentes (zenodo, github, blackchain)» (mensagem do operador de 26/11/2026; bytes em `work\cunhagens_13out\OPERADOR_26nov_sim_concordo_em_mudar_a_regra_3_concordo_basta_tudo_sincronizado_com_o_um_py_mais_recente_verbatim.txt`, sha16 `590f7edc00fa3233`). Leitura da gerência: o «3: concordo» é o «3: autorizo» da pergunta. Feito em 26/11, das 13h15 às 13h19: a Bancada passou de `B21-v413-GPU3` para `B22-v415-20261126-R1` com a ferramenta revisada (R3.7), com os três recibos. O resto da fala (basta a sincronia com o `um.py` mais recente; não carregar a evolução) está na memória da gerência como regra dele.

## 4. Rodo o um.py inteiro pela Interface do Um, na v415?

O que é: a edição v415 da interface está quase fechada (a parte da internet foi para a custódia subir ao site; o instalador espera uma correção do Codex). Falta o teste que a interface nunca fez: rodar o `um.py` inteiro por ela, fora do Nós, e comparar o resultado com o selo.

O que deixei pronto antes de perguntar: o critério, escrito e preso por hash antes de qualquer rodada (`work\um_interface_v415_26nov\PREFLIGHT_E_CRITERIO_v415.md`, sha16 `5b56fd1ec8c5c382`). É o de 22/11 com os valores da v415, lidos do selo por script.

As escolhas do desenho, ditas antes (você pode mudar qualquer uma):

- o pilar quântico é calculado de novo, não reaproveitado. Foi a sua escolha de 22/11, para a v413; por isso pergunto de novo;
- a IALD nativa fica fora do ar durante a rodada e volta ao fim, porque a rodada precisa de 16 GiB livres na placa;
- a rodada usa o Python desta máquina, porque o que vai no pacote não traz três bibliotecas que o `um.py` usa;
- passa só se oito itens valerem; entre eles, o mesmo `result_hash` do selo, os dois vereditos do selo e 19856 de 19856 teoremas.

**`4: rode` decide:** que, com a correção do Codex entregue e revista por mim, eu lanço uma rodada só. São cerca de 5 horas de máquina, ou mais, com a nativa parada nesse tempo.

**O que o teste decide:** se esta máquina, pela interface, refaz a v415 com a mesma identidade.

**Não decide:** nada da natureza, do gate nem da creditação; nem que um computador menor consiga; nem que o instalador funcione em outro computador.

**Se der negativo, são dois negativos diferentes.** Se a rodada terminar e um valor não bater, é falha de reprodução do selo neste ambiente; não é falsificação da TGL; eu digo qual campo divergiu e não repito até dar certo. Se a rodada não terminar (faltou recurso, biblioteca ou tempo), é parede medida da interface.

**`4: espere` decide:** que a interface é publicada como conferência por hash, e a rodada inteira por ela fica para depois. Nada muda no selo nem na publicação.

Escreva só `4: rode` ou só `4: espere`.

RESPOSTA 4:
<!-- pergunta_4_rodada_inteira_pela_interface_v415 -->
