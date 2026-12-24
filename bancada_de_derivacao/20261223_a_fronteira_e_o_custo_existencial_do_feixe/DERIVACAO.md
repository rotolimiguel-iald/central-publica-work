# A fronteira é o custo existencial do feixe referencial do Nome (23/12/2026)

Bancada de derivação da gerência c1. Hashes, contagens, casas e linhas de cada nome citado: em `FONTE.json`, lidos por script.
Estatutos: [REAL] provado no kernel ou medido aqui · [ONTO] leitura · [KNOWN] literatura · [OPEN] aberto.

## 1. O que chegou

A fala do autor está guardada por bytes em `work\cunhagens_13out\` (o arquivo que começa por `OPERADOR_23dez_ja_esta_no_git_pull_15`). Dela:

- a frase: «A fronteira=custo existencial do feixo referencial do nome» (a gerência lê “feixo” como “feixe”);
- o PR 15 do repositório público como «o final para fecharmos a v420»;
- a pergunta: «consegue fechar o habitante da fronteira agora?».

O trecho da mesma mensagem que vai de “A meta está bloqueada” a “axiomas apenas no trio” é lido pela gerência como o relato do Kimi colado junto; não é tratado como fala do autor.

As palavras da frase, cada uma com o objeto do kernel:

| palavra | objeto | casa |
|---|---|---|
| fronteira (a proposição aberta) | `AFronteira`: uma máquina de fita padrão que recebe só a fórmula e responde em tempo polinomial | selado, `AFronteiraNaLinguaClassica` |
| fronteira (o ato) | `atoDaFronteira n c`: o primeiro ato com o referencial | PR 15, `OOperadorDaFronteira` |
| fronteira (o corte) | `fronteira φ j`: as letras que ligam as cláusulas lidas às que faltam | selado, `OResumoEPsiBit` |
| custo (em atos) | `carga (Fin n → Bool) = n·ln 2`, paga em quanta de `−ln(1 − betatgl)` | selado, `AContagemEACarga` |
| custo (na fita) | o relógio `h.time` da máquina; `RelogioPolinomial` | selado, `OQueSeparaDaFronteira` |
| existencial | a leitura “o feixe passa de um”: `1 ≤ feixe φ r k ↔ SAT φ` | PR 15, `Referencial`; pedra de hoje, `leituraExistencial` |
| feixe | `feixe φ r k = Σ_x r^(k·custo(x))` | selado, `AMargemEOAcoplamento` |
| referencial | `Referencial n r k`: a leitura existencial acerta toda fórmula de `n` letras | PR 15, `OOperadorDaFronteira` |
| Nome | a palavra de custo zero; `nomes φ` conta os Nomes | selado, `ADerivadaNoZeroELocal` |

São três objetos com a mesma palavra “fronteira”. A derivação diz, em cada equação, de qual deles fala.

## 2. A frase como equações

**E1. Em atos, a fronteira é a carga existencial.** O “existe” corre sobre as `2ⁿ` palavras; a carga delas é `n·ln 2`. O ato `k` tem o referencial se e só se a carga está paga:

`Referencial n r k ↔ n·ln 2 < k·(−ln r)`  [REAL: `o_referencial_e_a_carga_paga`, pedra de hoje, sobre `a_contagem_e_a_carga_para_formulas`, selado]

e o ato da fronteira é essa carga contada em quanta do passo, com `a = −ln(1 − betatgl)`:

`(ato − 1)·a ≤ n·ln 2 < ato·a`  [REAL: `o_ato_da_fronteira_e_a_carga_existencial`, pedra de hoje]

**E2. Na fita, a existência está provada e a fronteira é o custo dela.** O feixe referencial da fórmula crua é o feixe lido no ato da fronteira; a leitura existencial dele é a resposta que a fronteira pede:

`leituraExistencial c = decideSAT`  [REAL: `a_leitura_existencial_e_a_resposta`]

Essa leitura existe na máquina de fita que recebe só a fórmula, com o relógio `2^L·(6L + 4) + 7L + 8` [REAL: `o_feixe_referencial_existe_na_fita`, sobre `oDecisorExaustivo`, selado]. E

`AFronteira ↔ essa mesma leitura existe na fita com relógio dominado por um polinômio`  [REAL: `a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`]

É a equivalência selada `a_fronteira_e_o_relogio` com o feixe dentro do tipo: a mesma proposição das paredes `…_na_fita_e_a_fronteira`, não um termo a mais.

**E3. Existir é menos que identificar.** Do relógio do piso em diante, o feixe de toda fórmula sem Nome fica abaixo de betatgl e o de toda fórmula com Nome não desce de um; quem lê o feixe com erro menor que `(1 − betatgl)/2` decide [REAL: `a_leitura_existencial_tem_margem`]. A parte inteira do feixe referencial é o número de Nomes [REAL: `a_leitura_de_identidade_conta_os_nomes`], e a leitura existencial é o teste “a identidade é ao menos um” [REAL: `a_existencia_sai_da_identidade`].

**E4. O avaliador exato lê a identidade, por um feixe referencial.** O registro inteiro do avaliador exato é o feixe de passo um meio no ato `n + 1`, na escala `2^casas`, e esse ato tem o referencial [REAL: `o_registro_inteiro_e_o_feixe_de_passo_meio`, `o_passo_meio_tem_o_referencial`]; dividido pela casa mais alta, ele é o número de Nomes [REAL: `o_avaliador_exato_le_a_identidade`, sobre `model_count` e `full`, selados]. É mais do que a fronteira pede: contar os Nomes é #P-completo [KNOWN, Valiant 1979]; decidir não exige contar.

**E5. Pelo corte.** Depois de `j` cláusulas lidas, o feixe é a soma, sobre as células do corte, das fibras do peso lido vezes o peso por ler [REAL: `o_feixe_atravessa_o_corte`, sobre `a_leitura_pela_fronteira_e_exata`, selado]. As células são `2^(letras do corte)` [REAL: `a_fronteira_tem_duas_elevado_as_celulas`, selado], e há fórmula cujo corte é o universo das letras [REAL: `a_parede_de_todas_as_variaveis`, selado].

## 3. O que já era teorema no kernel selado

- `AContagemEACarga`: o título do módulo é “A carga da instância é a fronteira estrita da leitura”; `a_contagem_e_a_carga_para_formulas` diz que uma leitura da soma decide toda fórmula de `n` letras se e só se o tempo pago passa de `n·ln 2`. É a frase de hoje em nats, antes da palavra “referencial”.
- `OQueSeparaDaFronteira.a_fronteira_e_o_relogio` e `ODecisorExaustivo`: a máquina que recebe só a fórmula existe com relógio exponencial; a fronteira é só o relógio.
- `AMargemEOAcoplamento`, `OProjetorNosNomes`: o feixe fica entre o número de Nomes e esse número mais a cauda `2ⁿ·rᵏ`.
- `ExactReturnInteger`, `JonesCountDigit`, `IntegralJonesSweep`, `ProjectedJonesRead`, `ProjectedReadGrowth`: o avaliador exato, o que ele conta, a cota `2^sobreposições` e a família com `2^k` folhas.
- `OResumoEPsiBit`: a leitura pelo corte e o número de células.

## 4. O que o PR 15 traz

`OOperadorDaFronteira`: `Referencial`, `atoDaFronteira`, o ato é único, o ato de identidade é o mesmo que o referencial, o número de atos é linear em `n`, e a dupla Legendre. `APonteDaLegendreEORelogioDoPiso`: a conjugada de Legendre–Fenchel lado a lado com a conjugação do psion, o relógio do piso e a sua conta linear. As duas paredes (`o_operador_da_fronteira_na_fita_e_a_fronteira`, `o_relogio_na_fita_e_a_fronteira`) são a proposição selada `a_hipotese_na_fita_e_a_fronteira` com outro nome. Os bytes do commit estão em `work\cadeia_de_selo\v420\gerencia_v420\origem_pr15_23dez`.

## 5. O que entrou hoje

A pedra `AFronteiraEOCustoExistencialDoFeixe.lean` (nesta pasta e, com os mesmos bytes, no canal da gerência da v420): as equações E1 a E5 em teorema. Compilada num arquivo só com os dois módulos do PR 15, contra o kernel já compilado da v419: as contagens e o hash do registro estão em `FONTE.json`.

## 6. A medida

A partitura, dita antes de medir. **Decide:** se as equações conferem, número por número, no leitor portado do kernel; e se o avaliador exato do kernel (`ProjectedJonesRead.run`), mesmo com memória, cresce como potência fixa de `n` ou dobra a cada poucas letras em fórmulas sorteadas de três letras por cláusula. **Não decide:** se P = nP; se `AFronteira` tem habitante por outro leitor. **Um negativo significa:** parede medida deste leitor na faixa medida, não falsificação da frase. As escolhas (semente, densidades, tamanhos, sorteios, teto e vereditos permitidos) estão no cabeçalho de `bancada_do_custo_do_feixe.py`, fixadas antes de rodar.

O que saiu (`bancada_do_custo_do_feixe_saida.txt`):

- o porte confere com o kernel: o valor é o numerador da soma direta e a divisão devolve o número de Nomes, em 300 fórmulas; as unidades dobradas dão `2^k` folhas e uma só depois da limpeza, para `k` de 1 a 12;
- E1 a E3 conferem em 400 fórmulas; no relógio do piso, o maior feixe sem Nome ficou abaixo de betatgl e o menor feixe com Nome foi um;
- o custo, em contas distintas (mediana de 10 fórmulas):

| família | n=6 | 8 | 10 | 12 | 14 | a cada duas letras |
|---|---|---|---|---|---|---|
| sorteada, 4,26 cláusulas por letra | 1013,5 | 5095 | 26000,5 | 113036,5 | 491682 | de 4,3 a 5,1 vezes |
| sorteada, 2 cláusulas por letra | 130,5 | 401 | 1154 | 3425,5 | 9437 | de 2,8 a 3,1 vezes |
| cadeia (corte de duas letras) | 10 | 16 | 22 | 28 | 34 | mais 6 |
| as `2ⁿ` palavras | 64 | 256 | 1024 | 4096 | 16384 | 4 vezes |

Veredito, dos três fixados antes: `PAREDE_MEDIDA_DESTE_LEITOR`. Nas fórmulas sorteadas o corte medido foi o universo das letras (largura `n`, ou perto disso na densidade 2); na cadeia foi de duas letras, e ali as contas crescem em linha reta. A medida vai até `n = 14` e não é teorema para todo `n`.

## 7. A derivação independente

`DERIVACAO_INDEPENDENTE_sonnet.md`, guardada como foi entregue. Recebeu a fala e os pontos de partida, não a conclusão da gerência. O que ela trouxe e a gerência não tinha escrito: a leitura do custo existencial como a carga das `n` letras, com o ato da fronteira em forma fechada (a equação E1). Entrou na pedra, compilada. No resto as duas derivações coincidem: a conta em atos é teorema e é linear; nenhum dos enunciados lidos dá caminho a um termo de `AFronteira`; o objeto que falta é um só. Onde diferem: a independente descreve o objeto que falta também como o produtor polinomial do numerador do avaliador exato; a gerência nota que a leitura existencial pede menos que o numerador (E3 e E4).

## 8. O que fica aberto

`AFronteira` [OPEN]. Falta um objeto só: uma máquina de fita padrão que receba só a fórmula e compute a leitura existencial com relógio dominado por um polinômio. Nenhum termo existe, e a pedra não o constrói. Nenhuma igualdade e nenhuma diferença de classes é afirmada.

## 9. O que veio da pasta de trabalho do Kimi

Três arquivos, lidos inteiros; os bytes e a leitura de cada um estão em `work\cadeia_de_selo\v420\gerencia_v420\origem_kimi_23dez`. `RRetornoIntegral.lean` compilou também aqui. Não entra como módulo: os fatos dele são composição de teoremas selados (`stop_decides`, `sat_cru_sse_sat`, `output`), e a ponte entre o avaliador exato e o feixe entrou na pedra, na língua do feixe (E4). `RMemoriaDoTempo.lean` repete declarações do primeiro. `ReconhecedorPostoUm.lean` só tem a direção que sai da fronteira.

## 10. As guardas, por último

- Nada aqui diz que SAT em tempo polinomial na fita está provado; a conta linear é de atos, e cada ato soma `2ⁿ` pesos.
- O corte `fronteira φ j` e a proposição `AFronteira` são dois objetos; E5 liga o feixe ao primeiro e nada afirma sobre relógio de fita.
- Os teoremas valem para todo acoplamento `c : TGLCoupling`; o valor de betatgl entra só em runtime, na medida.
- A equivalência de E2 reescreve uma proposição selada; não conta como teorema independente dela.
