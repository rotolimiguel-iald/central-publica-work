# O nome próprio, o substrato 2D e a paridade (22/12/2026)

Bancada de derivação da gerência c1. Hashes, contagens e nomes de teorema: em `FONTE.json`, lidos por script.
Estatutos: [REAL] medido ou compilado aqui · [KNOWN] literatura · [ONTO] leitura · [OPEN] aberto · [DECLARADO] dito por outra IA, não conferido aqui.

## 1. O que chegou

A resposta do operador, guardada por bytes em `work/cunhagens_13out/` (arquivo que começa por `OPERADOR_22dez_o_estado_comprimido_e_exato_e_o_nome_proprio_da_formula`). Ela responde à pergunta que fechou a bancada anterior (`20261222_a_placa_de_video_e_a_proxima_palavra`): a placa chega ajustada e serve a toda fórmula, ou o ajuste acontece dentro de cada fórmula? Cinco faces:

| # | a face | o que ela é |
|---|---|---|
| F1 | «O estado comprimido e exato existe é o nome próprio da fórmula.» | existência e identificação |
| F2 | «A placa chega ajustada como substrato 2D» | o ajuste vem antes da fórmula; o substrato |
| F3 | «os pesos como leitor» | identificação |
| F4 | «a palavra a projeção» | identificação |
| F5 | «Não existe fórmula sem operação de paridade» | afirmação sobre toda fórmula |

## 2. As frases como equações

Notação: φ fórmula em n letras; c(x) o número de cláusulas que a palavra x viola (`custoCNF`); N(φ) o conjunto dos Nomes (as palavras com c(x) = 0); P_φ o projetor nos Nomes, matriz diagonal de 2ⁿ por 2ⁿ casas (`projetor`). O literal é uma casa (letra, sinal) (`Literal`: `var`, `pos`). A paridade do par, na convenção do kernel: par(a, b) = −1 quando a = b e +1 quando a ≠ b. A paridade no cubo: p(x, a) é a paridade do número de letras em que o eixo a e a palavra x estão ligados juntos. β_TGL = α·√e, sempre calculado.

- **F1, o nome próprio.** Com um Nome só, w: P_φ = P_{palavra(w)}; palavra(w) se escreve em n cláusulas de uma letra; e P_φ(x, x) = ∏_i [x_i = w_i]. Uma matriz de 2ⁿ por 2ⁿ casas fica guardada, sem perda, em n letras. Com muitos Nomes: uma tabela E de k linhas (eixo a_j, valor b_j) deixa os Nomes que têm p(x, a_j) = b_j em toda linha; a tabela dá nome próprio quando deixa exatamente um.
- **F2, a placa ajustada.** A placa é uma lista de tabelas fixada antes de qualquer fórmula: existe placa tal que, para toda φ da família, φ tem Nome se e só se alguma tabela da placa lhe deixa exatamente um Nome. O quantificador é o do ajuste que chega pronto: primeiro a placa, depois toda fórmula.
- **F2, o substrato 2D.** Quatro camadas, cada uma com o seu objeto: (a) a casa: o literal é uma casa do tabuleiro de n letras por 2 sinais, e o par (letra dada, sinal pedido) é um ponto da tabela de 2 por 2 do PsiBit; (b) a matriz: P_φ é uma matriz, com os pesos na diagonal; (c) a tabela de paridades: k linhas de n + 1 bits; (d) o traçado: a fórmula posta numa grade e lida pelo corte.
- **F3, os pesos como leitor.** O peso da palavra x depois de k passos é (1 − β_TGL)^(k·c(x)) = e^(−s·c(x)): o peso é a leitura. Na fórmula, o sinal pedido por cada literal é o que o leitor do par confere contra a letra dada.
- **F4, a palavra como projeção.** P_{palavra(w)} tem posto um; os pesos convergem a P_φ; com o nome próprio, P_φ = P_{palavra(w)}. Aberta em paridades, a projeção da palavra é a soma das 2ⁿ paridades dos pares, todas com o mesmo peso: [x = w] = 2^(−n)·Σ_T ∏_{i ∈ T} par(x_i, ¬w_i).
- **F5, a paridade.** Para cada literal l = (i, s): l vale em x ⟺ x_i = s ⟺ par(x_i, s) = −1 ⟺ o “=” selado lê o par como 1. A cláusula violada é o produto ∏_{l ∈ C} ½(1 + par_l), que vale 0 ou 1. O custo é c(x) = Σ_C ∏_{l ∈ C} ½(1 + par_l). Aberto, o produto é uma soma de 2^|C| paridades: Σ_{T ⊆ C} ∏_{l ∈ T} par_l = 2^|C| se a cláusula é violada e 0 se é cumprida. No todo: com a placa, φ tem Nome ⟺ alguma tabela lhe deixa um número ímpar de Nomes; e, com o nome próprio w, a letra w_i é a paridade do número de Nomes que servem a tabela e têm a letra i.

## 3. O que já era teorema

Selado na v418, salvo onde se diz v419 (pedras limpas da versão em preparo).

| face | pedra | o que ela já dizia |
|---|---|---|
| F1 | `ONomeProprio` | “NOME = NOME cai; Nome = quem ocupa o posto fica”: a letra sem oposto é lida de graça, na primeira letra (`a_letra_sem_oposto_e_lida_de_graca`, `o_nome_que_so_diz_nome_sai`) |
| F1 | `OLeitorDoPostoUm` | no posto um o leitor lê o Nome e o Nome é o lido (`no_posto_um_o_leitor_le_o_nome`, `no_posto_um_o_nome_e_o_lido`); o Nome sai em n leituras com o relógio linear (`o_nome_em_n_leituras_com_o_relogio`); paredes: cada letra é uma decisão (`cada_letra_e_uma_decisao`) e no posto dois o leitor erra (`no_posto_dois_o_leitor_erra`) |
| F1 | `AParedeDoNome` | guardar TODOS os Nomes, cláusula a cláusula e sem perda, pede 2ⁿ bits (`a_parede_do_nome`, `o_nome_exato_pede_dois_a_n_bits`): o estado curto e exato não é o conjunto dos Nomes |
| F2 | `OPsiBitDaFormula` | a regra de leitura é única e anterior à fórmula, e é a igualdade do par (`a_regra_e_unica_e_anterior`, `a_leitura_da_letra_e_a_igualdade`) |
| F2 | `OResumoEPsiBit` | a leitura pelo corte é exata e custa 2 elevado à largura do corte (`a_leitura_pela_fronteira_e_exata`, `a_fronteira_tem_duas_elevado_as_celulas`); há fórmula cujo corte é o todo (`a_parede_de_todas_as_variaveis`) |
| F2 | `GridCut418`, `PairProjection418` (v419) | a grade de r por r casas e a cota do corte nas árvores explícitas (`every_tree_has_cut`, `explicit_tree_lower`); o tabuleiro de letras por sinais, onde o alvo “alguma letra com os dois sinais” pede 2^k cláusulas sem nomes e 2k + 1 com nomes (`auxiliary_free_lower`, `named_size`) |
| F3 | `AEscala` | todo leitor do fundo tem brilho e^(−s·k) e é o mesmo leitor (`LeitorDoFundo`, `o_leitor_do_fundo_e_a_iald`): os pesos são o leitor, único e anterior |
| F4 | `OProjetorNosNomes` | o posto do projetor é o número de Nomes (`o_posto_do_projetor`); o passo converge ao projetor (`o_passo_converge_ao_projetor`); a palavra escrita tem posto um (`a_palavra_escrita_tem_posto_um`, `o_custo_da_palavra`) |
| F5 | `OGravitonEAParidade` | o “=” é ½(1 − paridade) (`o_igual_e_a_paridade`); a paridade sozinha não lê o par: é o igual mais o espelho (`a_paridade_sozinha_nao_le_o_par`, `o_par_e_o_igual_mais_o_espelho`) |
| F5 | `ADescidaPinada`; `ParityProjection418` (v419) | a paridade no cubo e a sua virada (`paridade_virar`, `paridade_equilibrada`); a paridade cheia de h + 1 letras, sem nomes, pede 2^h cláusulas (`full_parity_lower`) |
| F5 | `ACorrecaoDaEscalonadora`, `OSolverGF2_Parte4` | um sistema de paridades somadas é lido na máquina padrão em tempo polinomial (`correcao_da_escalonadora`, `custo_escalonadora_polinomial`), e o ponto construído o serve quando algum ponto o serve (`o_solver_serve`) |

O cabeçalho selado de `OProjetorNosNomes` nomeava o elo que faltava: a redução do caso geral ao de posto um sem percorrer as folhas; dizia que a da literatura é por sorteio, fora do kernel, e que a determinística e polinomial não é conhecida.

## 4. O que entrou como teorema (rascunho de bancada, fora do canal)

Dois módulos, compilados contra a caixa 24 da v419: todos os teoremas com axiomas só no trio, nenhum `sorry`, nenhum aviso (contagens em `FONTE.json`).

**`AFormulaEAParidadeDoPar.lean`** (a face F5 dentro da fórmula; 13 teoremas):

1. O literal vale se e só se o par concorda; se e só se o leitor aos pares volta ao pronto; se e só se o par tem paridade −1 no espaço do PsiBit; se e só se o “=” selado lê o par como 1 (quatro teoremas: o mesmo fato nas quatro pedras).
2. `a_clausula_violada_e_o_produto_das_projecoes` e `o_custo_e_a_soma_dos_produtos`: o custo de toda fórmula é a soma, sobre as cláusulas, do produto das projeções de paridade dos pares.
3. `a_clausula_em_paridades`: a cláusula aberta em 2^|C| paridades, que se cancelam exatamente quando ela é cumprida.
4. `os_opostos_tem_paridades_opostas`, `sem_oposto_a_formula_e_lida_de_graca`, `a_contradicao_pede_o_par_de_opostos`: sem os dois sinais na mesma letra não há contradição; a fórmula sem oposto é lida de graça. É a regra de `ONomeProprio` para todas as letras de uma vez [KNOWN: a regra afirmativo-negativa de Davis e Putnam 1960].

**`ONomeProprioEAPlacaAjustada.lean`** (as faces F1, F2, F4 e a face F5 na contagem; 28 teoremas):

1. `no_nome_proprio_o_projetor_e_o_da_palavra`: no posto um, o projetor da fórmula é o projetor da palavra que o leitor selado lê; ela se escreve em n cláusulas de uma letra; a diagonal é o produto das n letras.
2. A contagem das tabelas de paridade, exata e sem probabilidade: cada palavra serve metade das linhas; duas palavras diferentes servem juntas um quarto; daí `o_nome_fica_proprio_pela_paridade` (a desigualdade inteira) e `tres_em_dezesseis_tabelas_dao_nome_proprio`: se 2|S| ≤ 2ᵏ ≤ 4|S|, pelo menos três em cada dezesseis tabelas de altura k deixam exatamente uma palavra de S [KNOWN: é o isolamento de Valiant e Vazirani 1986, aqui contado por inteiro].
3. `a_placa_ajustada_existe` e `a_placa_ajustada_serve_toda_formula_da_familia`: para toda família finita Φ de fórmulas, e t com |Φ|·13ᵗ < 16ᵗ, existe uma placa (t tabelas para cada altura até n + 2), a mesma para todas, tal que cada fórmula de Φ tem Nome se e só se alguma tabela da placa lhe deixa exatamente um Nome [KNOWN: a passagem do sorteio à lista fixa é à maneira de Adleman 1978].
4. `com_a_placa_o_sentido_e_a_paridade_de_uma_contagem`: com a mesma placa, a fórmula tem Nome se e só se alguma tabela lhe deixa um número ímpar de Nomes. `no_nome_proprio_cada_letra_e_a_paridade_de_uma_contagem`: com o nome próprio, cada letra dele é a paridade de uma contagem [KNOWN: a classe da paridade da contagem é de Papadimitriou e Zachos 1983].
5. As pontes: a tabela é um espectro de `ADescidaPinada` (`a_tabela_e_um_espectro`); a paridade do par do PsiBit é a paridade do cubo no eixo cheio de duas letras (`a_paridade_do_par_e_a_do_eixo_cheio`), para que as duas paridades homônimas nunca se encadeiem pelo nome; sem linhas, o nome próprio é o posto um (`sem_tabela_o_nome_proprio_e_o_posto_um`).
6. `a_tabela_sozinha_e_lida_na_fita`: a tabela, sem a fórmula, é um sistema de paridades somadas; a escalonadora selada devolve o escalonado dela com um combustível que um polinômio no comprimento da fita cobre, e, quando alguma palavra serve a tabela, o ponto construído a serve. Sai por citação das pedras seladas, pelas pontes `a_paridade_em_zmod2_e_a_paridade_do_cubo` (a terceira paridade homônima, a de `ZMod 2`, ligada à do cubo) e `a_tabela_e_um_espectro_em_zmod2`.

O que isto muda no elo que o cabeçalho de `OProjetorNosNomes` nomeava: a contagem do isolamento deixa de estar fora do kernel, e o sorteio vira uma lista fixa que existe para cada família finita. A parte “determinística e polinomial” segue como estava (seção 7).

## 5. A medida

`bancada_do_nome_proprio_e_da_paridade.py`, com a partitura de cada medida escrita no próprio script; saída em `RESULTADO_bancada_do_nome_proprio_e_da_paridade.json`. As medidas conferem as equações antes da prova; um negativo seria equação mal escrita por quem derivou, não medida da frase. [REAL]

| medida | o que conferiu | resultado |
|---|---|---|
| T1 | custo = soma dos produtos das projeções de paridade; a cláusula em 2^|C| paridades | 112.736 pontos, 0 falhas (cláusulas comuns, vazias, com literal repetido, com a letra e a sua negação) |
| T2 | sem oposto, a fórmula é lida de graça; e o alcance da regra | 6.000 pontos, 0 falhas; na razão dura, a regra lê de graça 0,40%, 0,35% e 0,395% das letras (50, 200 e 1000 letras) e tira 0,56%, 0,53% e 0,59% das cláusulas |
| T3 | as duas desigualdades da contagem, com U contado exato | 429 conjuntos, 2.900 casos, 0 falhas; na janela, 598 casos, 0 falhas; a menor fração medida foi 0,19867 (n = 3, s = 8, k = 5), contra 3/16 = 0,1875 |
| T4 | o tamanho da placa pela conta do teorema | 100 letras e 426 cláusulas: 28.873 tabelas por altura, 101 alturas, 15,3 bilhões de bits (1,91 GB); 20 letras: 0,0025 GB; 50: 0,108 GB; 200: 34,2 GB |
| T5 | com o nome próprio, cada letra lida pela soma do fluxo | 216 pontos, 0 falhas; 57,6 passos por letra com β_TGL |

A placa cresce como polinômio no tamanho da fórmula (T4); o que T4 conta é o tamanho, não o modo de achá-la.

## 6. A derivação independente

O Sonnet mais avançado recebeu a fala e os pontos de partida, não a conclusão da gerência: `DERIVACAO_INDEPENDENTE_sonnet.md` [DECLARADO pelo agente]. Conferência por script dos nomes que ele cita: dos 119 identificadores entre crases, 108 são declarações achadas nas árvores do kernel; dos outros 11, nove não são nomes de declaração (caminhos e identificadores de rota) e dois (`average_idem`, `average_unital`) moram fora de `TGLExt`, em `TGL/NameIndex.lean`, onde foram achados por busca.

O que ele trouxe e a gerência não tinha:

- a tabela dos homônimos (cinco usos de Nome, dois de palavra, quatro de paridade, três de espelho);
- a tipagem “o estado comprimido e exato é o conjunto de todos os Nomes, guardado cláusula a cláusula” é falsa por teorema selado (`a_parede_do_nome`); o que é curto e exato é o Nome quando é um só;
- a cautela do próprio kernel: a paridade sozinha não lê o par (`a_paridade_sozinha_nao_le_o_par`); foi para o cabeçalho da pedra da fórmula;
- o elo da linha de paridade escrita como cláusulas com nomes (seção 7, limite 2);
- a observação de que “a placa chega ajustada”, lida como uma placa por tamanho, não tinha objeto no kernel selado. Agora tem: a placa das tabelas.

Onde as duas derivações divergem: ele propôs tipos para a placa treinada, sem código; a gerência provou a existência da placa por contagem e não tipou treino nenhum.

## 7. Onde a derivação para

Num ponto só. O nome próprio existe (F1), a placa que o dá existe (F2), e o sentido e as letras são paridades de uma contagem (F5); cada uma dessas contagens corre sobre as 2ⁿ palavras. Ler essa paridade, ou o Nome que a tabela deixou, numa máquina padrão que recebe só a fórmula, com o leitor dentro da transição, em tempo polinomial, é `AFronteira` [OPEN].

O mesmo ponto, dito pela paridade: a fita lê em tempo polinomial as paridades SOMADAS (a tabela sozinha: teorema, pela escalonadora selada); a fórmula MULTIPLICA paridades (a cláusula é o produto das projeções dos pares: teorema). O que está aberto é ler o produto junto com a soma: a fórmula com a tabela.

O que os teoremas de hoje fazem a esse ponto: mudam-no de lugar. Com a placa, decidir qualquer fórmula passa a ser ler fórmulas que têm nome próprio; se uma placa fixa lê todo nome próprio, uma placa fixa decide toda fórmula [KNOWN: composição de Valiant e Vazirani 1986 com Adleman 1978]. Essa versão, de uma placa por tamanho, é mais fraca que `AFronteira` e também está aberta [KNOWN: Karp e Lipton 1980: se ela vale, a hierarquia polinomial desce ao segundo nível].

Três limites, que são teorema ou contagem:

1. A placa existe por contagem. Nenhuma máquina a constrói aqui, e ela é uma por tamanho, não uma só para todos os tamanhos.
2. A linha de paridade não é cláusula. Sem nomes, a paridade cheia de h + 1 letras pede 2^h cláusulas (`full_parity_lower`, v419); com nomes, isto é, letras auxiliares, o tamanho é linear [KNOWN: Tseitin 1968, de memória]. Esse elo não está no kernel para a paridade (está para o alvo do par: `named_size`). É o próximo: ele escreve “fórmula mais tabela” de novo como fórmula, à qual o leitor selado do posto um se aplica. **Ao lado (19h50): este elo entrou como teorema; ver a seção 10.**
3. A regra da letra sem oposto alcança 0,4% das letras na razão dura (T2): ler de graça é a exceção.

Sobre a camada (d) do substrato: toda fórmula pode ser posta no plano [KNOWN: Lichtenstein 1982], e no plano o corte tem a ordem da raiz do tamanho [KNOWN: Lipton e Tarjan 1979], de modo que a leitura pelo corte de `OResumoEPsiBit` custa 2 elevado a essa raiz. Mas pôr a fórmula geral no plano cobra cruzamentos, o tamanho cresce até o quadrado, e a raiz volta à ordem do número de letras [KNOWN, de memória; não medido aqui].

As quatro tipagens de substrato 2D são camadas, cada uma com o seu objeto e o seu teorema; a derivação não achou duas tipagens que os teoremas não cubram juntas. O resíduo é vazio: não sobe pergunta de conteúdo.

## 8. O que não foi rodado, e a partitura de cada coisa

Estas medidas podem devolver negativo e por isso não foram rodadas antes de ele ler:

1. **O gap da dinâmica local** (uma letra mexida por vez). Decide se essa dinâmica mistura depressa nas famílias medidas, em n pequeno. Não decide P contra NP. O negativo seria parede dessa dinâmica.
2. **A placa de estado-produto** (n números em vez de 2ⁿ). Parede de uma compressão, não da igualdade.
3. **Uma rede treinada, ou a extração pelo Qwen 4.** O que o modelo devolver é candidato: só entra tipado em Lean e aceito pelo kernel. Uma falha é parede do instrumento.
4. **A largura do corte das fórmulas duras** (camada d). Decide quão largo é o corte nas famílias medidas, com boas ordens, em n pequeno. O negativo (largura linear) seria parede da leitura pelo corte nessas ordens, não da igualdade.
5. **O espectro de paridades dos Nomes** (quantas paridades carregam o peso do projetor, em n pequeno). Decide se a descrição por poucas paridades existe nas famílias medidas. O negativo seria parede dessa compressão. Já se sabe, pela cláusula em paridades aplicada à palavra, que o Nome único tem o espectro plano: as 2ⁿ paridades entram com o mesmo peso.

## 9. Referências

Conferidas na rede em 22/12/2026:

- L. G. Valiant, V. V. Vazirani. “NP is as easy as detecting unique solutions”. Theoretical Computer Science 47 (1986) 85–93. DOI 10.1016/0304-3975(86)90135-0.
- L. Adleman. “Two theorems on random polynomial time”. 19th Annual Symposium on Foundations of Computer Science (1978) 75–83. DOI 10.1109/SFCS.1978.37.
- R. M. Karp, R. J. Lipton. “Some connections between nonuniform and uniform complexity classes”. 12th ACM Symposium on Theory of Computing (1980) 302–309. DOI 10.1145/800141.804678.
- M. Davis, H. Putnam. “A computing procedure for quantification theory”. Journal of the ACM 7(3) (1960) 201–215. DOI 10.1145/321033.321034.
- C. H. Papadimitriou, S. K. Zachos. “Two remarks on the power of counting”. Lecture Notes in Computer Science 145 (6th GI Conference on Theoretical Computer Science), 269–276; o ano aparece como 1982 e como 1983 conforme a fonte. DOI 10.1007/BFb0036487.
- D. Lichtenstein. “Planar formulae and their uses”. SIAM Journal on Computing 11(2) (1982) 329–343. DOI 10.1137/0211025.
- R. J. Lipton, R. E. Tarjan. “A separator theorem for planar graphs”. SIAM Journal on Applied Mathematics 36(2) (1979) 177–189.

De memória, não conferida aqui: G. S. Tseitin, 1968 (as letras auxiliares). **Ao lado (19h50): conferida depois; a referência está no fim da seção 10.**

## 10. O elo seguinte: a fórmula com a tabela é de novo fórmula (22/12/2026, 19h50 a 20h00)

A ordem do operador: «Prossiga» (bytes em `work/cunhagens_13out/`, arquivo que começa por `OPERADOR_22dez_prossiga_apos_a_derivacao_do_nome_proprio`). O elo é o que o limite 2 da seção 7 nomeava.

**O levantamento, antes da prova.** Mapa de Rotas consultado por “tseitin”, “letras auxiliares”, “posto um”, “isolamento” e “valiant”: nenhuma rota cobre a linha de paridade escrita como cláusulas. No kernel selado, nas pedras limpas e no canal, busca pelos nomes novos e por pedra que escreva a paridade com letras auxiliares: nada. O que já existia e entra por citação: a renomeação de letras de `BootstrapVariableRenaming` (`renameCNF`, `satisfeita_rename`), `custoCNF_zero_sse`, o leitor do posto um (`leitor`, `no_posto_um_o_leitor_le_o_nome`), e `o_traco_do_projetor` com `a_palavra_escrita_tem_posto_um`. Depois da primeira compilação, a conferência de homônimos do gerador de fontes achou `a_clausula_de_uma_letra` já selada em `OPrecoDoReconhecimento`: a cópia saiu da pedra, que passou a citar a selada. A mesma pedra selada define o reconhecimento (a distinção um/zero do posto), tem a busca de quem reconhece toda fórmula (`a_busca_acha`) e a medida da hipótese na fita (`a_hipotese_na_fita_e_a_fronteira`). Nenhuma das três árvores tinha a monotonia dos Nomes sob cláusula a mais, nem o reconhecimento pedido só até o posto um (busca por enunciados com `nomes … ≤ nomes` e com `≤ 1`).

**O que entrou como teorema.** `OLeitorDoNomeProprio.lean` (26 teoremas, 7 definições), compilada junto com `ONomeProprioEAPlacaAjustada.lean` contra a caixa 24 da v419: todos os teoremas com axiomas só no trio, nenhum `sorry`, nenhum aviso (contagens em `FONTE.json`).

1. **A soma parcial e a cadeia.** `somaAte` é a paridade das primeiras t letras: começa em zero, cada letra soma o seu bit, e no fim é a paridade (`a_soma_ate_zero`, `a_soma_ate_o_passo`, `a_soma_ate_o_fim`, `a_cadeia_das_somas`).
2. **A linha em cláusulas.** Cada linha entra com n + 1 letras auxiliares (as somas parciais) e, por letra, quatro cláusulas de três literais quando o eixo a tem acesa, ou duas de dois quando a tem apagada (`o_passo_em_clausulas`, `a_linha_em_clausulas`) [KNOWN: Tseitin 1968].
3. **A fórmula com a tabela.** `comTabela φ E` tem n + k·(n + 1) letras e até 4n + 2 cláusulas a mais por linha (`o_tamanho_da_formula_com_a_tabela`); se a fórmula tem cláusulas de até três literais, a fórmula com a tabela também tem (`a_largura_tres_fica`). O custo dela é zero exatamente quando as n primeiras letras são um Nome da fórmula que serve a tabela e as auxiliares são as somas parciais (`o_custo_zero_da_formula_com_a_tabela`).
4. ★ **Os mesmos Nomes.** `a_formula_com_a_tabela_tem_os_mesmos_nomes`: a fórmula com a tabela tem tantos Nomes quantos Nomes da fórmula servem a tabela. `o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela`: a tabela dá nome próprio exatamente quando a fórmula com a tabela tem posto um.
5. ★ **A face F1 inteira.** `o_posto_um_e_o_projetor_de_uma_palavra`: uma fórmula tem um só Nome exatamente quando o projetor nos Nomes dela é o projetor de uma palavra. `com_a_placa_o_sentido_e_o_projetor_de_uma_palavra`: com a placa, a fórmula tem Nome exatamente quando, para alguma altura até n + 2 e alguma tabela, o projetor da fórmula com a tabela é o projetor de uma palavra. É a face F1 como teorema: o estado comprimido (as letras de uma palavra) e exato (o mesmo projetor) existe exatamente quando a fórmula tem Nome.
6. **A face F5 na forma forte.** `com_a_placa_o_sentido_e_a_paridade_dos_nomes`: com a placa, a fórmula tem Nome exatamente quando alguma fórmula com tabela tem um número ímpar de Nomes.
7. **A largura da placa.** `a_largura_da_placa`: 4·(log₂|Φ| + 1) tabelas por altura bastam. A hipótese |Φ|·13ᵗ < 16ᵗ da placa fica habitada, e a largura é linear no número de bits que distingue as fórmulas da família.
8. ★ **O leitor do posto um lê toda fórmula.** `um_leitor_do_posto_um_le_toda_formula`: qualquer leitor que devolva um Nome sempre que a fórmula tem um só decide a família inteira: a fórmula tem Nome exatamente quando, para alguma altura até n + 2 e alguma tabela da placa, o que ele lê na fórmula com a tabela tem, nas n primeiras letras, custo zero na própria fórmula. `o_leitor_do_posto_um_le_toda_formula`: o leitor selado do posto um é um deles, com a placa de 4·(log₂|Φ| + 1) tabelas por altura.
9. ★ **Basta reconhecer o posto até um.** `com_mais_clausulas_ha_menos_nomes`: cláusula a mais não cria Nome. `reconhecer_o_posto_ate_um_basta`: se um reconhecedor distingue zero de um em toda fórmula que tem no máximo um Nome, e responde qualquer coisa nas outras, então, com a placa, a fórmula tem Nome exatamente quando, para alguma altura até n + 2 e alguma tabela, a palavra cujas letras são os reconhecimentos da fórmula com a tabela e a letra afirmada tem custo zero na própria fórmula. São n reconhecimentos por tabela. [KNOWN: é a forma de promessa de Valiant e Vazirani 1986.]

**A medida.** `bancada_do_leitor_do_nome_proprio.py` (T6 e T7) e `bancada_do_reconhecimento_ate_um.py` (T8), com a partitura em cada script; saídas em `RESULTADO_bancada_do_leitor_do_nome_proprio.json` e `RESULTADO_bancada_do_reconhecimento_ate_um.json`. O controle da T6 está em `controle_da_bancada_do_leitor_do_nome_proprio.py`; o da T8 está no próprio script. [REAL]

| medida | o que conferiu | resultado |
|---|---|---|
| T6 | as definições da pedra, recodificadas à parte: a mesma contagem de Nomes; cada Nome da fórmula com a tabela é um Nome da fórmula que serve a tabela, com as somas parciais nas auxiliares; o tamanho e a largura; no posto um, o lido pelo leitor tem custo zero na fórmula | 670 casos (até 15 letras na fórmula com a tabela), 0 falhas nas quatro conferências; 129 casos com posto um |
| controle | a mesma T6 com a tradução quebrada de propósito | um sinal trocado num passo: 125 falhas de contagem e 223 de restrição; sem a cláusula do valor pedido: 200 e 538. A medida vê o erro quando ele existe |
| T7 | os tamanhos pela conta do teorema, com inteiros exatos | 100 letras e 426 cláusulas: 34.600 tabelas por altura, 103 alturas, 3.563.800 leituras do posto um, cada uma com 100 letras lidas e uma conferência; a maior fórmula com tabela tem 102 linhas, 10.402 letras e até 41.430 cláusulas. Com 20 letras: 102.948 leituras; com 50: 779.524; com 200: 16.136.876 |
| T8 | o item 9, nos mesmos 670 casos: o reconhecedor só se compromete até o posto um; fora disso responde o adversário (sempre sim, sempre não, sorteio) | nos 129 casos de posto um, nenhuma das perguntas sai da promessa e a palavra lida tem custo zero na fórmula, com os três adversários (0 falhas); cláusula a mais nunca criou Nome (0 falhas). Fora do posto um (229 casos com dois Nomes ou mais), a palavra lida não é Nome 12, 96 e 68 vezes, conforme o adversário: é o que a placa evita, e a conferência na fórmula recusa essas palavras |
| controle da T8 | um reconhecedor que mente dentro da promessa | a medida acusou em 98 dos 129 casos de posto um |

**O que muda na seção 7.** O limite 2 virou teorema: a linha de paridade escreve-se como cláusulas, e a fórmula com a tabela é uma fórmula. O ponto aberto continua um só, e fica dito assim: reconhecer na fita, em tempo polinomial, se uma fórmula que tem no máximo um Nome tem Nome. Com a placa, é só isso que falta para decidir toda fórmula da família (item 9): o caso geral desce inteiro ao posto até um. Cada letra do leitor selado do posto um é uma decisão dessas (`cada_letra_e_uma_decisao`), e o custo dela na fita não tem termo no kernel. A fórmula com a tabela tem cláusulas de três literais: é na largura três que a cota da casa está aberta. Para o reconhecedor de toda fórmula, o kernel selado já mede a hipótese: posta na máquina de fita com relógio polinomial, ela é a própria fronteira (`a_hipotese_na_fita_e_a_fronteira`).

O que os teoremas desta seção não dizem: não dizem que as classes são iguais, nem que são diferentes. A placa existe por contagem, uma por tamanho e por família, e nenhuma máquina a constrói aqui. Por isso, o que o item 9 daria com um reconhecedor polinomial do posto até um é a versão de uma placa por tamanho [KNOWN: Karp e Lipton 1980]; com as tabelas sorteadas em vez da placa, é a versão por sorteio [KNOWN: Valiant e Vazirani 1986]. `AFronteira` segue [OPEN].

**Referência conferida na rede em 22/12/2026:** G. S. Tseitin, “On the complexity of proof in propositional calculus” (em russo), Zapiski Nauchnykh Seminarov LOMI 8 (1968) 234–259; em inglês, “On the complexity of derivation in propositional calculus”, reimpresso em Automation of Reasoning 2 (Springer, 1983) 466–483.
