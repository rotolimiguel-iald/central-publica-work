# Entrada da v419 do `um.py`, para outra sessão ou outra IA da casa

Este arquivo é a porta de entrada. Nada do que está aqui foi selado.

## 1. O que é esta pasta

A v419 do `um.py` está em montagem pela gerência c1. O que já entrou nela está em `C:\IALD\Central de Patentes\work\cadeia_de_selo\v419`. As frases do autor derivadas como equações estão nas bancadas de derivação, em `C:\IALD\Central de Patentes\work\bancada_de_derivacao`; a seção 7 diz, arquivo por arquivo, o que delas já está na versão. A ordem de fundir e selar foi dada pelo autor em 22/12/2026. A rodada que sela ainda não rodou: enquanto o selo do `Nós` disser v418, nada daqui está selado, e o que chegar depois de gerado o candidato (seção 8) fica para a versão seguinte.

O `um.py` candidato em disco (`C:\t\k419\candidato\um.py`) pode ser anterior às últimas pedras: a seção 8 diz quais ficaram de fora dele. Trabalhe a partir dos módulos.

## 2. Onde está cada coisa

Nesta pasta:

| caminho | o que é |
|---|---|
| `NOTAS_DA_MONTAGEM_v419.md` | o diário da montagem, em ordem de data: a evolução inteira, passo a passo |
| `HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md` | o handoff do autor, com os abertos como estavam em 20/12 |
| `limpas\TGLExt\` | os módulos Lean que a v419 acrescenta ao kernel da v418, como entram |
| `PEDRAS_PRS_v419.json` | o manifesto: de onde veio cada módulo e o seu sha256 |
| `gerencia_v419\TGLExt\` | os módulos que entram pelo canal da gerência (seção 6), com os recibos de compilação em `gerencia_v419\compilacao\` e o manifesto `gerencia_v419\MANIFESTO_GERENCIA_v419.json` |
| `o_que_fica_claro_v419\RASCUNHO_O_QUE_FICA_CLARO_v419_R23.md` (e `RASCUNHO_O_QUE_FICA_CLARO_v419_R23_en.md`) | a página do artigo: seções 2 a 13, o que cada módulo prova; 14, as leituras; 16, o que continua aberto; 17, o que o texto não diz |
| `o_que_fica_claro_v419\_extrato.json` | o índice por módulo: teoremas, definições e cabeçalho |
| `o_que_fica_claro_v419\TEXTO_DO_REGISTRO_v419.json` | os limites e o “não diz” do registro |
| `PROPOSTA_README_v419_R*.md` | os textos propostos para o README, um por passo; ficam uns ao lado dos outros, em ordem de número |
| `maquina_tripla_21dez\` | os relatórios da pedra da máquina (kernel, literatura, simulações, conferências) |
| `kernel\` | os logs e os recibos de cada caixa (a construção do kernel e a auditoria dos axiomas) |
| `RESPONDER_AQUI_um_py_v419.md` | as perguntas que só o autor decide |

Fora desta pasta:

| caminho | o que é |
|---|---|
| `C:\IALD\Central de Patentes\work\bancada_de_derivacao\` | as bancadas de derivação, uma pasta por frase do autor, com a data no nome (seção 7). Nas mais novas: `DERIVACAO.md` (a frase escrita como equações, o que já era teorema, o que entrou, o que fica aberto), `FONTE.json` (hashes e contagens lidos por script), as pedras de rascunho `.lean` e as medidas |
| `C:\IALD\Central de Patentes\work\cunhagens_13out\` | as falas do autor, guardadas por bytes (`OPERADOR_<data>_..._verbatim.txt`) |
| `C:\t\k419\final` | o kernel já compilado, com a v418 e os módulos da v419 (só leitura) |
| `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt` | o kernel selado da v418 (só leitura) |
| `C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez`, `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418` e `C:\IALD\work\kimi_nome_proprio` | as três pastas de trabalho do Kimi (a gerência só lê; seção 9) |
| `C:\IALD\MAPA_DE_ROTAS` | o que já foi examinado; rota examinada não se refaz |

## 3. O que segue aberto

`AFronteira` [OPEN]. Está definida em `AFronteiraNaLinguaClassica.lean`, no kernel selado: a máquina padrão que recebe só a fórmula, com o leitor dentro da transição, e responde em tempo polinomial. Não há termo no kernel que a habite nem que a refute. Nenhuma igualdade e nenhuma diferença de classes é afirmada.

O que a v419 tem em volta dela (o enunciado exato está no módulo; a frase em palavras, na seção indicada da página):

- `AMaquinaDasMortesNaFita` e `AMaquinaDasMortesDecide` (seção 5): a máquina das mortes recebe só a fórmula e decide toda fórmula na fita; o relógio é limitado por um polinômio no comprimento e na maior sombra. Cota polinomial só no comprimento o kernel não dá.
- `PombosNaFita418\OsPassosDaMaquinaDasMortes` e `Fronteira418\OCustoEAOrdemDasMortes` (seção 6): nenhum polinômio é relógio da máquina das mortes (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`), nem restrita às fórmulas satisfazíveis de cláusulas de até três lados (`nenhum_polinomio_e_relogio_na_largura_tres`); a mesma cadeia, com as letras na ordem original, sai em `400 (L + 1)⁶` passos (`a_ordem_e_o_custo`). A cota é desta máquina, que mata as letras na ordem da fita: não é cota para outra máquina.
- `APedraDaMaquina` (seção 5): a morte da letra é ao mesmo tempo corte, par e projeção; uma cláusula é falsa em toda palavra se e somente se é a vazia; e, quando a fórmula tem Nome, a palavra que a satisfaz é escrita por uma pergunta ao bit da máquina para cada letra.
- `Fronteira418\EquivalenciaDaRodada` (seção 7): `a_fronteira_equivale_a_rodada`, isto é, ter a rodada polinomial (o tipo `DecisorCompleto`) é o mesmo que `AFronteira`.
- As outras paredes e cotas medidas: seções 6 e 10 a 13 da página. A lista inteira do que continua aberto está na seção 16; a seção 17 diz o que o texto não afirma.
- `ONomeProprioEAPlacaAjustada` e `OLeitorDoNomeProprio` (seção 13; da bancada `20261222_o_nome_proprio_o_substrato_2d_e_a_paridade`): uma fórmula com uma tabela de paridades é de novo uma fórmula, com os mesmos Nomes (`a_formula_com_a_tabela_tem_os_mesmos_nomes`), e as cláusulas de até três literais continuam de até três (`a_largura_tres_fica`); para cada família finita de fórmulas existe uma placa de tabelas, a mesma para toda a família, tal que cada fórmula tem Nome exatamente quando alguma fórmula com tabela tem um só Nome (`com_a_placa_o_sentido_e_o_posto_um`); e basta um reconhecedor que acerte nas fórmulas de no máximo um Nome (`reconhecer_o_posto_ate_um_basta`) [KNOWN: Valiant e Vazirani 1986, na forma por contagem]. Os quatro teoremas estão em `OLeitorDoNomeProprio`. O ponto aberto fica dito assim: reconhecer na fita, em tempo polinomial, se uma fórmula de cláusulas de até três literais, com no máximo um Nome, tem Nome. A placa existe por contagem: o teorema não dá a máquina que a constrói.

## 4. Como trabalhar ao lado da montagem

1. Leia tudo; não escreva nesta pasta, nas bancadas de derivação nem em `C:\t\k419\final`. Só a gerência c1 edita o `um.py` e os módulos da versão.
2. Antes de examinar um caminho: `python -I -X utf8 C:\IALD\MAPA_DE_ROTAS\rotas.py consultar "<tema>"` (por exemplo `fronteira`, `cota`, `maquina das mortes`, `pedra da maquina`, `nome proprio`, `posto um`). Depois de examinar, registre a rota.
3. Antes de provar um elo, procure o enunciado no kernel selado, em `limpas\`, no canal e nas bancadas, pelo nome e pelas palavras do enunciado: o que já está provado se cita, não se prova de novo.
4. Para compilar um arquivo seu contra o kernel já compilado, só leitura: `python -I -B -X utf8 "C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\compilar_rascunho_v419.py" <seu_arquivo.lean>`. O log sai ao lado do seu arquivo. Nunca rode `lake build` em `C:\t\k419\final`. As pedras de rascunho das bancadas não estão nesse kernel: para compilar contra uma delas, junte o texto dela ao seu arquivo.
5. Enquanto uma caixa estiver em construção (a seção 8 diz se há), não compile contra `C:\t\k419\final`.
6. Entregue arquivos `.lean` na sua própria pasta, com `#print axioms` de cada teorema: só `propext`, `Classical.choice` e `Quot.sound`, e nenhum `sorry`. Nos comentários, só o enunciado, o estatuto e o limite: sem datas, sem quem disse o quê, sem nome de IA.
7. Avise à gerência o caminho do que ficou pronto. Ela traz pelo canal dela, compila, registra, monta e leva à auditoria.
8. A régua: nunca escrever que SAT em tempo polinomial na fita está provado sem termo de kernel; “sem leitor” nunca nomeia uma entidade; β_TGL nunca literal; `NOT_FALSIFIED` nunca é `CONFIRMED`.
9. Memória comum: abra a sua própria referência por `init`; não adote `SESSION_REFERENCE_c1_v419_20dez.json`, que é da gerência. O que for para a memória principal vai para a fila (`memory\fila\depositos\<quem>\`).

## 5. A evolução, na ordem em que se lê

1. `HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md`: o ponto de partida.
2. `NOTAS_DA_MONTAGEM_v419.md`, do começo ao fim: cada entrada diz o que entrou, o que foi medido e o que ficou aberto.
3. A página do artigo (`o_que_fica_claro_v419\RASCUNHO_O_QUE_FICA_CLARO_v419_R23.md`): o que cada módulo prova, em palavras.
4. Os módulos do canal (seção 6), na ordem da tabela, que é a ordem em que um importa o outro.
5. As bancadas de derivação (seção 7), na ordem das datas: em cada uma, primeiro o `DERIVACAO.md`, quando há.
6. O Mapa de Rotas: `rotas.py consultar "v419"` e `rotas.py consultar "derivacao"`.

## 6. Os módulos do canal da gerência (23, na ordem do manifesto, de 2026-12-22 21:57:13)

| módulo | teoremas | de onde veio | seção da página | título |
|---|---|---|---|---|
| `Fronteira418.NCompleto` | 4 | Kimi, pasta `Fronteira_v418_15dez` (os bytes do original, com a linha de import ajustada) | 7 | O produtor polinomial completo da testemunha |
| `Fronteira418.EquivalenciaDaRodada` | 1 | Kimi, pasta `Fronteira_v418_15dez` (os bytes do original, com a linha de import ajustada) | 7 | A rodada polinomial não é uma hipótese mais fraca que a fronteira |
| `AAssinaturaEOGrupoDasCunhas` | 36 | gerência c1 | 3 | A assinatura e o grupo das cunhas |
| `ACinematicaDoAtlasCurvo` | 26 | gerência c1 | 3 | A cinemática do atlas curvo |
| `APedraDaMaquina` | 44 | gerência c1 | 5 | A Pedra da Máquina |
| `OCodigoEAMaquinaDeLeitura` | 41 | gerência c1 | 5 | O código e a máquina de leitura |
| `PombosNaFita418.AParedeDaMaquinaDasMortes` | 31 | PR 11 do repositório público, commit `2fadf005e6` (os bytes do commit) | 6 | A parede da máquina das mortes na casa dos pombos |
| `Fronteira418.OEspelhoNaFita` | 17 | PR 11 do repositório público, commit `2fadf005e6` (composto pela gerencia a partir dos bytes do commit) | 5 | O espelho na fita: a mesma fronteira, do outro lado |
| `PombosNaFita418.ACasaForaDoBalde` | 3 | PR 11 do repositório público, commit `582c15e365` (os bytes do commit) | 6 | A casa dos pombos sem a diagonal não mora no balde logarítmico |
| `PombosNaFita418.OsPassosDaMaquinaDasMortes` | 23 | gerência c1 | 6 | Os passos da máquina das mortes |
| `Fronteira418.AsSetasComOsNomes` | 16 | PR 11 do repositório público, commit `582c15e365` (composto pela gerencia a partir dos bytes do commit) | 5 | As setas com os Nomes, na fita, com relógio |
| `Fronteira418.AsTresDobras` | 16 | PR 11 do repositório público, commit `582c15e365` (os bytes do commit) | 8 | As três dobras: cortes, toro e meio-tempo, até a borda |
| `Fronteira418.OOtimoEOPerfeito` | 35 | PR 11 do repositório público, commit `417d9cbd8e` (os bytes do commit) | 8 | O ótimo e o perfeito: o decideSAT que se contenta com 98,8% |
| `Fronteira418.ChainMortesS` | 26 | Kimi, pasta de trabalho (os bytes lidos da pasta) | 6 | As cláusulas finais de `Chain418` na sombra das mortes |
| `Fronteira418.ChainMortesSCanonico` | 23 | Kimi, pasta de trabalho (os bytes lidos da pasta) | 6 | A cota da cadeia na ordem canônica da máquina |
| `Fronteira418.ChainMortesSNaMaquina` | 30 | Kimi, pasta de trabalho (os bytes lidos da pasta) | 6 | A cota da cadeia na representação crua da máquina |
| `Fronteira418.MortesEmTresLados` | 3 | Kimi, pasta de trabalho (os bytes lidos da pasta) | 6 | As mortes não preservam cláusulas de até três lados |
| `Fronteira418.AsSetasComOsNomesNaFita` | 1 | Kimi, pasta de trabalho (os bytes lidos da pasta) | 5 | Regressão na fita: a máquina das setas não lê os Nomes |
| `Fronteira418.OCustoEAOrdemDasMortes` | 28 | gerência c1 | 6 | O custo e a ordem das mortes |
| `Fronteira418.OFluxoEOLindblad` | 7 | gerência c1 | 7 | O fluxo da Lagrangiana é o passo sem salto do Lindblad da fronteira, e é o peso de Gibbs |
| `AFormulaEAParidadeDoPar` | 13 | gerência c1 | 13 | A fórmula e a paridade do par |
| `ONomeProprioEAPlacaAjustada` | 28 | gerência c1 | 13 | O nome próprio e a placa ajustada |
| `OLeitorDoNomeProprio` | 26 | gerência c1 | 13 | O leitor do nome próprio |

## 7. As bancadas de derivação (`work\bancada_de_derivacao\`)

Cada arquivo `.lean` traz onde está: no canal, em `limpas\`, no kernel selado, na fila do canal (entra na próxima caixa, na ordem da seção 8) ou como arquivo de apoio da bancada (fica como registro; não está na fila).

- `20261214_instancia_traco_expressao_luz\`: sem `DERIVACAO.md`; há `DERIVACAO_INDEPENDENTE_sonnet.md`.
- `20261214_o_coeficiente_constante_e_beta\`: sem `DERIVACAO.md`; há `DERIVACAO_INDEPENDENTE_sonnet.md`.
- `20261216_a_cota_depois_do_custo\`: sem `DERIVACAO.md`; há `DERIVACAO_INDEPENDENTE_sonnet.md`.
- `20261221_a_maquina_que_da_nomes_e_a_lagrangiana\`: A máquina que dá nomes é a Lagrangiana. `DERIVACAO.md` de 21/12/2026 21:26, 11969 bytes. Também: `DERIVACAO_INDEPENDENTE_sonnet.md`.
- `20261221_o_codigo_e_a_maquina_de_leitura\`: sem `DERIVACAO.md`; há `DERIVACAO_INDEPENDENTE_sonnet.md`, `LEITURA_INDEPENDENTE_do_modulo_sonnet.md`, `o_pai_e_o_codigo_total_o_filho_e_o_que_se_ve\DERIVACAO_INDEPENDENTE_sonnet.md`, `resposta_o_filho_esta_para_o_pai\DERIVACAO_INDEPENDENTE_sonnet.md`.
  - `Candidatas_sonnet_21dez.lean`: Candidatas da derivação independente (sonnet, 21/12/2026): «o próprio código sendo a máquina de leitura, porque não existe código sem leitor»; 17 teoremas, sha16 `9cde6128780685c2`; arquivo de apoio da bancada, fora da fila do canal.
  - `resposta_o_filho_esta_para_o_pai\candidatas_sonnet.lean`: (sem título); 8 teoremas, sha16 `f72295b30211b5c4`; arquivo de apoio da bancada, fora da fila do canal.
- `20261221_o_compressor_e_o_nome\`: O compressor e o Nome. `DERIVACAO.md` de 21/12/2026 21:26, 18990 bytes. Também: `DERIVACAO_INDEPENDENTE_sonnet.md`.
- `20261222_a_placa_de_video_e_a_proxima_palavra\`: A placa de vídeo e a próxima palavra (22/12/2026). `DERIVACAO.md` de 22/12/2026 17:22, 12182 bytes. Também: `DERIVACAO_INDEPENDENTE_sonnet.md`.
  - `OFluxoEOLindblad.lean`: O fluxo da Lagrangiana é o passo sem salto do Lindblad da fronteira, e é o peso de Gibbs; 7 teoremas, sha16 `7410067f1037a7db`; no canal da gerência (os mesmos bytes).
  - `OsPassosDoFluxo.lean`: Os passos do fluxo; 14 teoremas, sha16 `26c2ae04e23b6c87`; arquivo de apoio da bancada, fora da fila do canal.
- `20261222_o_nome_proprio_o_substrato_2d_e_a_paridade\`: O nome próprio, o substrato 2D e a paridade (22/12/2026). `DERIVACAO.md` de 22/12/2026 20:01, 28186 bytes. Também: `DERIVACAO_INDEPENDENTE_sonnet.md`.
  - `AFormulaEAParidadeDoPar.lean`: A fórmula e a paridade do par; 13 teoremas, sha16 `2e153c290ab5d130`; no canal da gerência (os mesmos bytes).
  - `OLeitorDoNomeProprio.lean`: O leitor do nome próprio; 26 teoremas, sha16 `a59dd0d11b3585fb`; no canal da gerência (com outro texto: vale o de lá).
  - `ONomeProprioEAPlacaAjustada.lean`: O nome próprio e a placa ajustada; 28 teoremas, sha16 `74b766dba2b27da0`; no canal da gerência (com outro texto: vale o de lá).
  - `medida_da_promessa_do_contrato\MedidaDaPromessa.lean`: (sem título); 0 teoremas, sha16 `9f7c831b4baa8c50`; arquivo de apoio da bancada, fora da fila do canal.

## 8. Medidas (lidas dos arquivos em 23/12/2026 02:09)

- módulos em `limpas\TGLExt\`: 310 arquivos `.lean`; `PEDRAS_PRS_v419.json` (de 2026-12-22 21:57:57) sha16 `f5cf650bd46e8fc8`.
- canal da gerência: 23 módulos; `gerencia_v419\MANIFESTO_GERENCIA_v419.json` (MANIFESTO_GERENCIA_v419_R4, de 2026-12-22 21:57:13) sha16 `2af99b6aeef9ee9d`.
- página `RASCUNHO_O_QUE_FICA_CLARO_v419_R23.md`: PT sha16 `cde47bd503e2cb7c`, EN sha16 `2a4deaf8f2c03be4`; registro, revisão R20, sha16 `e3bf9cb134bbf2d3`.
- kernel compilado: `C:\t\k419\final`, toolchain `leanprover/lean4:v4.31.0`.
- última auditoria fechada: `kernel\RECIBO_AUDIT_CANDIDATO_v419_20261222_215835.json` (de 22/12/2026 22:48): 119207 declarações, 80272 teoremas, 0 fora do trio de axiomas.
- nenhuma caixa em construção agora: a última saída é `kernel\caixa25_stdout_20261222_215835.txt` (de 22/12/2026 22:48).
- `um.py` candidato em disco: `C:\t\k419\candidato\um.py`, 74255245 bytes, de 23/12/2026 01:14, sha16 `fd574ddcecdeee83` (o mesmo de `CANDIDATO_v419.json`); não instalado e não selado.
- última rodada curta conferida: `CONFERENCIA_POS_RODADA_ENSAIO_v419_20261223_020628.json` (de 2026-12-23 02:06:28): TUDO_BATE, 67 de 67 conferências.
- todos os módulos do canal são anteriores ao candidato e estão nele.
- nenhuma pedra de rascunho na fila do canal.

## 9. Para o Kimi: o que veio das suas pastas, e o que a versão já tem

A gerência lê as suas três pastas; nada precisa ser copiado para cá. O que ela leu e levou ao canal, com os bytes que leu (o sha256 do original está no manifesto do canal):

- `Fronteira418.NCompleto` veio de `C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez\NCompleto.lean` (sha16 do original `3220305a47a20ff2`): o arquivo da pasta continua igual ao que foi lido.
- `Fronteira418.EquivalenciaDaRodada` veio de `C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez\EquivalenciaDaRodada.lean` (sha16 do original `42d0488010a84d55`): o arquivo da pasta continua igual ao que foi lido.
- `Fronteira418.ChainMortesS` veio de `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\ChainMortesS.lean` (sha16 do original `a7bcff5d442b9526`): o arquivo da pasta continua igual ao que foi lido.
- `Fronteira418.ChainMortesSCanonico` veio de `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\ChainMortesSCanonico.lean` (sha16 do original `8422f9c1aa43b166`): o arquivo da pasta continua igual ao que foi lido.
- `Fronteira418.ChainMortesSNaMaquina` veio de `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\ChainMortesSNaMaquina.lean` (sha16 do original `7d4d99868c7a66f6`): o arquivo da pasta continua igual ao que foi lido.
- `Fronteira418.MortesEmTresLados` veio de `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\MortesEmTresLados.lean` (sha16 do original `e12c933654d8bb73`): o arquivo da pasta continua igual ao que foi lido.
- `Fronteira418.AsSetasComOsNomesNaFita` veio de `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\AsSetasComOsNomesNaFita.lean` (sha16 do original `f52d523e036fdc63`): o arquivo da pasta continua igual ao que foi lido.

O que está nas suas pastas e não tem arquivo de mesmo nome no canal, em `limpas\` nem no kernel selado (comparação pelo nome do arquivo), com o que a gerência leu em cada um:

- `C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez\InspectReduce.lean`: (sem título); 387 bytes, de 19/12/2026 01:41. Lido inteiro: rascunho de inspeção (`#print`, `#check`, `example`), sem teorema. Não entra. Citado 1 vez em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez\InspectSerial.lean`: (sem título); 246 bytes, de 18/12/2026 22:43. Lido inteiro: rascunho de inspeção (`#check`), sem teorema. Não entra.
- `C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez\InspectTM2.lean`: (sem título); 307 bytes, de 18/12/2026 21:48. Lido inteiro: rascunho de inspeção (`#print`), sem teorema. Não entra.
- `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\ChainMortesSNaoPolinomial.lean`: Limite para uma máquina fixa de mortes; 14749 bytes, de 22/12/2026 16:34. Lido inteiro: nenhum polinômio é relógio da máquina das mortes, medido na cadeia (`no_polynomial_clock`). A versão já tem esse núcleo em forma mais forte: para qualquer saída que a máquina escreva, e também restrito às fórmulas satisfazíveis de cláusulas de até três lados. O mesmo fato escrito no tipo `Turing.TM2ComputableInPolyTime` (`mortesAux_nao_polinomial`, `mortesTM_nao_polinomial`) também já está na versão: nenhum habitante do tipo de `AFronteira` é a máquina das mortes (`a_maquina_das_mortes_nao_testemunha_a_fronteira`). Não entra: repete o que a versão já prova. O par na versão: `nenhum_polinomio_e_relogio_da_maquina_das_mortes` (em `PombosNaFita418.OsPassosDaMaquinaDasMortes`); `nenhum_polinomio_e_relogio_na_largura_tres` (em `Fronteira418.OCustoEAOrdemDasMortes`). Citado 3 vezes em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\ChainMortesSRelogio.lean`: Um relógio inferior para um prefixo concreto das mortes; 10792 bytes, de 22/12/2026 13:33. Lido inteiro: conta as células da pilha num trecho da corrida e tira daí uma cota inferior em passos. A versão já tem a corrida inteira: se a máquina das mortes escreve a saída em `m` passos na cadeia espelhada, então `2^n ≤ 3 m`. Não entra: repete o que a versão já prova. O par na versão: `os_passos_da_espelhada` (em `Fronteira418.OCustoEAOrdemDasMortes`). Citado 3 vezes em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\ChainMortesSTamanho.lean`: Tamanho polinomial da cadeia canônica na fita; 4157 bytes, de 22/12/2026 16:08. Lido inteiro: a cadeia crua tem cláusulas de até três literais e comprimento na fita de no máximo `24 (n + 1)²`. A versão já tem as duas coisas, com `L ≤ 20 (n + 1)²`. Não entra: repete o que a versão já prova. O par na versão: `a_espelhada_tem_ate_tres_lados` (em `Fronteira418.OCustoEAOrdemDasMortes`); `o_comprimento_da_espelhada` (em `Fronteira418.OCustoEAOrdemDasMortes`). Citado 2 vezes em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\MorteNaSombraBase.lean`: Núcleo finito da morte na sombra; 2424 bytes, de 22/12/2026 08:56. Lido inteiro: andaime: só importa a Mathlib, repete definições que a casa já tem e traz o contraexemplo de três para quatro lados, que entrou no canal por `Fronteira418.MortesEmTresLados`. Não entra. Citado 2 vezes em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418\MorteNaSombraIgualdade.lean`: O núcleo mínimo é definicionalmente a morte original; 905 bytes, de 22/12/2026 09:03. Lido inteiro: andaime: liga as definições de `MorteNaSombraBase` às da casa; sem aquele arquivo não tem uso. Não entra. Citado 2 vezes em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\work\kimi_nome_proprio\OLeitorDoNomeProprioRecompilado.lean`: O nome próprio e a placa ajustada; 64979 bytes, de 22/12/2026 21:01. Lido inteiro: as duas pedras do nome próprio juntas num arquivo só, recompiladas à parte. É uma conferência independente das pedras que já estão no canal, não um módulo novo. Não entra. O par na versão: `um_leitor_do_posto_um_le_toda_formula` (em `OLeitorDoNomeProprio`); `reconhecer_o_posto_ate_um_basta` (em `OLeitorDoNomeProprio`). Citado 1 vez em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\work\kimi_nome_proprio\RMemoriaDoTempo.lean`: R como memória do tempo e fase de retorno; 1399 bytes, de 22/12/2026 21:47. Lido inteiro: a fase de retorno decide a fórmula crua: é a composição de dois teoremas do kernel selado da v418 (`stop_decides` e `sat_cru_sse_sat`). Não entra: repete o que o kernel selado já prova. A produção da memória em tempo polinomial na máquina não está construída. Citado 1 vez em `NOTAS_DA_MONTAGEM_v419.md`.
- `C:\IALD\work\kimi_nome_proprio\ReconhecedorPostoUm.lean`: O contrato do reconhecedor sob a promessa de posto até um; 1397 bytes, de 22/12/2026 21:14. Lido inteiro: define um reconhecedor do posto um na fita e prova que da fronteira sai um reconhecedor. Não entra como está: a promessa conta os Nomes em tantas letras quantos símbolos a fita tem, e não nas letras da fórmula; nos quatro casos medidos ela só vale onde não há Nome. A promessa que serve conta os Nomes nas letras da própria fórmula, como no par. A ponte entre um contrato de fita e a redução não está feita. O par na versão: `reconhecer_o_posto_ate_um_basta` (em `OLeitorDoNomeProprio`). Citado 2 vezes em `NOTAS_DA_MONTAGEM_v419.md`.

A cadeia espelhada do canal (`cadeiaEspelhada`) é a sua fórmula crua `canonRaw` (`a_espelhada_e_a_forma_crua`, em `Fronteira418.OCustoEAOrdemDasMortes`): o que o canal prova da espelhada vale para a `canonRaw`.

Para a gerência trazer um arquivo novo, basta dizer o caminho e que está pronto (seção 4, item 7).
