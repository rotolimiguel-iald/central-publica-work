# Verificação adversarial: a releitura (R1–R8) e a auditoria da Pedra da Máquina, 21/12/2026

Só leitura fora do scratchpad. Nenhum `lean`/`lake` rodado; os fontes `.lean` foram lidos como texto. O que digo sobre compilação vem dos logs que a gerência deixou (hash do log conferido contra o arquivo).
Mapa de Rotas consultado (`consultar "releitura"`, `consultar "maquina tripla"`, `ver kernel.maquina_tripla.a_pedra_da_maquina_21dez`; n_registros 2521, cabeça a6206744070823d4). Nada registrado por mim.
Incidente de procedimento: a primeira versão da simulação era lenta (listas) e passou do tempo; parei a tarefa que eu mesmo iniciei (id bu4r1lwzp) e refiz com máscaras de bits, conferindo que dá as mesmas sombras que a transcrição em listas.

## Arquivos lidos [REAL, sha16 por sha256sum]

- candidata `AReleitura.lean` a57c5042ecbc68a1 (o log `AReleitura_compilar_1.log` af2f5353de023235 traz esse mesmo sha256, rc=0, axiomas: `propext` nas quatro de `ins`; trio nas outras três)
- v419 `APedraDaMaquina.lean` bba67ce0378dcfe6 (gerencia_v419 = limpas); log 9351c38c5e1ce6eb, rc=0, trio
- v419 limpas: `AMaquinaDasMortesNaFita` c3b22942cb7cfa9a; `AMorteNoPocoComoSinal` b1aa7ba25fe26de2; `AMaquinaDasMortesDecide` 9e320323f5f55baf; `ALarguraEAResolucao` 4672b4e258e3a2dd; `Fronteira418/LoopRun` 19d6de2a698a7b99; `Fronteira418/ColetaDoSentido` b4ea2e69775e232d; `AFormulaComoFunctor` b331c760780bddad
- v419 gerencia: `Fronteira418/EquivalenciaDaRodada` 9a4402aabe8e93de (difere da de limpas 2366702968e7d5a4 só na grafia “autorredutibilidade” e na linha `#print axioms`); `Fronteira418/NCompleto` 2a39f9ce9b4ebc27; log da equivalência 06ea60742e9b03c3, rc=0, trio
- Nós (v418 selado): `Palavra` 33184b49a8bba7e7; `TheObserverReadsTheAngle` c764e90722306f98; `OPsiBitDaFormula` 2ba7053bdfb04a3a; `OSentidoConstroiONome` ce9dcf7ecf861c11; `AFronteiraNaLinguaClassica` 0e93ef8e27dc3239; `APonteAoTM2` a1cc0bb14d7cdae5; `AAlvoDoFechamentoComputacional` e0478244d382f87e; `AMaquinaVerificaHabitante` 20e5450aff35d8ad; `SimCompleta` 3ab40a3018a0d359; `OParLigadoEOSuperoperadorDeLeitura` 8281a675305b7426; `AFitaEOIndice` d521f2d46df95e65; `IALD` 884b327423888ddc; `IALD2` 4a7b01f5be46c25c; `AIALDComoFunctor` a45f2e8701da67a5; `AReleituraDoMerge` df98ead0c508b9d2
- fala do operador de 21/12 (releitura): 30174971ffec5357, 123 caracteres, conferida: «É isso como vc falou. O módulo de leitura é em si releitura; porque a primeira leitura é sempre a escrita, que é a palavra.»
- simulação: `sim_releitura.py` 939431861dc1c209; saída `sim_releitura_out.txt` 7a72d2bf2edaf30b (nesta pasta)

## R1: vale com correção

O que confere [REAL]:
- Nas listas, a sombra só cresce por `ins` (NaFita l.51): `inicial` (l.55), e na `rodada` (l.74-76) `ABC.2.2.foldl ins []` e `comTodos` (l.70-71). Não há outro ponto.
- Na fita, a pilha `S` só recebe células em `insQ`/`insR` (a escrita) e em `insV` (devolver `Sd` a `S` depois da comparação): `prog` l.207-326. `ins_rotina` (l.798) prova que a rotina deixa `S := blocos (ins S' r)`.
- `parte` empilha em A, B, C sem `ins` (l.59-65; na fita `.sep`, `mvA/mvB/mvC`), mas só MOVE vetores da sombra anterior e joga fora a tautologia: |A|+|B|+|C| ≤ |S_k|. Não entra em M como grandeza própria; entra no relógio como `n = S'.length` em `cRod n M ℓ` (l.1247), e `tempo` usa `cRod M M (2L)` (l.1736).
- `o_custo_e_da_escrita` é o desdobramento da definição de `ins`: certo.

O que a frase diz a mais:
1. `tamanho f` (l.1803-1805) NÃO é uma contagem “por rodada”: é o MÁXIMO, para k = 0..L, do número de vetores da sombra depois de k rodadas. O total de escritas da corrida é a soma das sombras, ≤ (L+1)·M.
2. “Distintos” vem de `nodup_inicial`/`nodup_rodada` (Decide l.277-282), não da definição de `tamanho`. Convém citar.
3. A sombra é refeita do zero em cada rodada (`foldl ins []`): toda cláusula que sobrevive é escrita DE NOVO em cada rodada (como vetor dois bits mais curto). “Primeira leitura” é primeira leitura DENTRO da rodada. Exemplo [REAL, simulação]: a cláusula {x5 ∨ x6} é escrita 6 vezes (k = 0..5).
4. `tamanho` não conta leituras, mas o número de leituras da rodada é |C| + |A|·|B| (conferido por asserção na simulação), limitado por M + M².

Correção: “a sombra só cresce por `ins`: +1 quando o vetor ainda não está na sombra da rodada, 0 quando já está. `tamanho f` é o maior número de vetores distintos guardados ao fim de alguma rodada (k = 0..L); não conta leituras. A sombra é refeita em cada rodada, de modo que a cláusula que sobrevive é escrita de novo a cada rodada.”

## R2: vale com correção

- Enunciado e prova [REAL, lidos; compilação pelo log]: `morte i (morte i φ) = morte i φ` para toda φ, igualdade de listas (ordem e multiplicidade). A prova usa só `a_morte_apaga_a_letra` (AMorteNoPoco l.187): depois da primeira morte nenhuma cláusula tem a letra, o primeiro filtro devolve tudo e o segundo devolve vazio. Teste aleatório, 20000 casos, 0 falhas (ilustração, não prova).
- O nome diz mais do que a prova: o conteúdo é “matar de novo a letra já morta não faz nada”, e sai do CORTE, não da projeção. O fato usado é mais forte e mais simples: se nenhuma cláusula de ψ tem a letra i, `morte i ψ = ψ` (teste: 0 falhas em 20000). Semanticamente é a idempotência da projeção existencial na letra [mat].
- Na FITA não há análogo honesto: `rodada` consome a letra do topo; `rodada (rodada S)` mata a letra seguinte (exemplo na saída: 3 vetores de 32 bits → 2 de 30 → 1 de 28). O kernel também não tem `morteS i (morteS i S) = morteS i S` (grep: nada).
- Na fita o que existe é a inserção: `ins_rotina` realiza `ins` exatamente.

Correção da frase: “nas listas (`morte`) e na inserção (`ins`)”; nome sugerido `matar_de_novo_a_letra_morta_nao_acrescenta`; e o lema geral `morte i ψ = ψ` quando a letra já saiu vale mais do que a forma composta.

## R3: vale com correção (a metade “não espaço” vale; a metade “o custo é da escrita”, no tempo, não)

Conferido [REAL]:
- `cIns m ℓ = 3·m·(ℓ+1) + 2ℓ + 6` (l.777); `cQ` (l.1159); `cRod` (l.1247); `cCla` (l.1600); `tempo` (l.1736); `tempo_poli` (l.1845): `tempo L M ≤ 400(L+1)³(M+1)³`. É cota SUPERIOR; cota inferior do relógio não está no kernel.
- `ins_rotina` dá a MESMA cota `cIns` para os dois ramos (achou / não achou). A comparação (`cmp_todos`, l.741) varre a sombra nova inteira, sem parar no primeiro acerto. Reler custa praticamente o mesmo que escrever (só ~2ℓ passos a menos).
- As leituras da rodada estão dentro do relógio: `n·(ℓ+4+cIns M ℓ)` para as sem a letra e `n·cQ n M ℓ` para os pares (n vetores a × n vetores b), com n ≤ M.
- Espaço: na releitura a pilha `S` volta igual e `R` é limpa (`limR`). Mas a candidata é SEMPRE escrita antes, na pilha `R` (`zip` empilha `orC` em `R`; `ccm` move de `C` para `R`), e só depois comparada. Logo reler não custa espaço QUE FIQUE; custa ℓ células de rascunho.

Simulação [REAL, `sim_releitura_out.txt`], chamadas de `ins` na corrida inteira:

| família | L | M | escritas | releituras | soma de `cIns` nas escritas | nas releituras |
|---|---|---|---|---|---|---|
| pombos 3 em 2 | 74 | 9 | 108 | 2 | 74.690 | 3.110 |
| pombos 4 em 3 | 336 | 65 | 696 | 398 | 16.626.274 | 24.192.545 |
| pombos 5 em 4 | 1097 | 3879 | 16.945 | 970.201 | 1,38×10¹¹ | 9,65×10¹² |
| paridade n=8, auxiliares primeiro | 602 | 7278 | 16.689 | 7.552.071 | 1,35×10¹¹ | 8,47×10¹³ |

Nos pombos 5 em 4, 98,3% das chamadas são releitura e 98,6% da cota de passos da inserção é gasta nelas. Logo, no TEMPO, o custo não “é da escrita”: é quase todo da releitura; o que vale é que ele é LIMITADO por um polinômio no número de cláusulas guardadas.

Correção: “o relógio é limitado por um polinômio em L e em M (a maior sombra): `tempo L M ≤ 400(L+1)³(M+1)³` [cota superior; a inferior é argumento fora do kernel]. Reler não aumenta a sombra; custa uma varredura da sombra nova (até `3·M·(ℓ+1)+2ℓ+6` passos) e ℓ células de rascunho. Há até M + M² leituras por rodada, e a maior parte do relógio é releitura.”

## R4: vale com correção

(i) Nomes exatos [REAL]:
- `TGLExt.AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT : AlvoDaMaquinaComLeitor` (l.130). A máquina dela é `SimTM2.verificacao_tm2_polinomial` (SimCompleta l.137), SEM o polinômio X² + 20X + 10.
- A cota X² + 20X + 10 é de OUTRO teorema e de outra máquina: `TGLExt.AMaquinaVerifica.a_verificadora_em_tempo_polinomial` (AMaquinaVerificaHabitante l.91-99), X = comprimento de `codificaEntrada` (fórmula + divisória + leitura). A docstring dela diz que não é o termo do gate (l.33).
- A outra cota explícita, da máquina do gate: `SimTM2.passos_em_letras_e_bits`, `20·((letras φ + 1)·(n + 1)) + 25` (SimCompleta l.144-147).
- “Relê uma palavra escrita” é leitura [ONTO]; o kernel diz “recebe na fita a fórmula e a leitura”.

(ii) [REAL, lido; rc=0 pelo log]:
- `DecisorCompleto := TM2ComputableInPolyTime codificaEntrada codificaEntrada (passoParcial decideSAT)` (LoopRun l.17-18); `passoParcial σ s = (fixa b s.1, b :: s.2)`, `b = σ (fixa true s.1)` (ColetaDoSentido l.36-38); `a_fronteira_equivale_a_rodada : AFronteira ↔ Nonempty DecisorCompleto` (EquivalenciaDaRodada l.19-27).
- Esses módulos são da v419 em preparação; não estão no kernel selado. “O kernel prova” lê-se “a candidata da v419 prova”.

Onde a leitura da gerência diz a mais:
1. `DecisorCompleto` é a máquina de UMA rodada. A escrita das letras, uma por rodada, é o laço (`loop_run`) e o `produtorNome` (NCompleto l.149), ambos condicionais a `M : DecisorCompleto`.
2. O bit escrito é o SENTIDO (`decideSAT` da fórmula com a primeira letra verdadeira), empilhado em ordem inversa. Só é letra de um Nome quando a fórmula tem Nome (`leitorEstendido_certo` tem a hipótese `satisfazivel f`). Sem Nome, a lista é só `false` e não é Nome [REAL, simulação: {x0},{¬x0∨x1},{¬x1} → [F, F]; pombos 3 em 2 → seis F].
3. O laço roda L+1 rodadas (comprimento da entrada + 1), não n.
4. “Nenhum dos dois lados está provado; `AFronteira` [OPEN]”: fiel.

Correção: “`AFronteira` ⟺ existe máquina padrão polinomial que faz UMA rodada: pergunta o sentido da primeira letra, fixa-a e empilha o bit [v419 em preparação]. Repetida, a rodada escreve um Nome quando a fórmula tem Nome; quando não tem, escreve só zeros. Nenhum dos dois lados tem termo.”

## R5: a conjunção com PALAVRA não deve entrar no kernel; há ponte melhor já pronta

- Confere [REAL]: `Palavra.the_first_reading_identifies` (l.87) e `rereading_adds_nothing` (l.92). Nenhum lema, no selado nem na v419, liga `ins` ou `morte` a `projPlus` (grep: nenhum arquivo cita os dois).
- A conjunção `reler_nao_acrescenta_na_maquina_e_no_observador` é logicamente honesta (três provas independentes) e não é, à letra, o erro nº 2 (nada de um objeto é usado a favor do outro). Mas o NOME afirma um “reler” comum a objetos de regimes diferentes sem termo que os ligue; e ela obriga um módulo combinatório a importar `TGLExt.Palavra` (cadeia O16) sem nenhuma dedução. É gordura.
- “Leitura que não muda ao reler” já é homônimo repetido no selado: `IALD.rereading_adds_nothing`, `IALD2.iald_ao_quadrado` e `reler_o_par_nao_acrescenta`, `PIgualNP.resolver_e_verificar`, `leituraDe P (leituraDe P ρ) = leituraDe P ρ` (OGravitonEAImagemDaLeitura l.247), `a_leitura_e_idempotente` (idem l.67), `AReleituraDoMerge`. Mais uma conjunção não acrescenta.
- A ponte que já existe [REAL]: `TGLExt.AIALDComoFunctor.Leitor` (l.50-53: `X`, `e`, `relido : ∀ x, e (e x) = e x`; docstring “Um leitor: a leitura, relida, não muda”), com `reler_nao_acrescenta : IALD.obj (IALD.obj A) ≅ IALD.obj A` (l.132), a instância `jones e he` para todo idempotente de álgebra (l.141) e, na v419, `AFormulaComoFunctor.fita : Leitor` (l.56).

Recomendação: (a) tirar a conjunção e o `import TGLExt.Palavra`; citar PALAVRA só na docstring, como paralelo de forma [ONTO], dizendo que não há termo ligando; (b) se algo entra, que sejam dois habitantes do tipo `Leitor` do kernel: `⟨List (List Bool), fun S => ins S r, …⟩` e `⟨CNF n, morte i, …⟩` [mat, não compilado]; isso liga a máquina ao leitor da casa por TIPO, sem identificar objetos; (c) trocar as duas implicações de `ins` por uma equivalência com conteúdo: `ins S r = S ↔ r ∈ S` (“a leitura é releitura exatamente quando a palavra já está escrita”; [mat]: se r ∉ S o comprimento muda), e, na morte, `morte i φ = φ ↔ nenhuma cláusula de φ tem a letra i` [mat].
- Colisão de nome: `AReleituraCandidata.reler_nao_acrescenta` × `AIALDComoFunctor.reler_nao_acrescenta` (namespaces diferentes; homônimo no índice do artigo).

## R6: refutada como está (contradição literal entre as três frases)

- (a) pedra: “o custo mora em `M`, isto é, no par”.
- (b) manhã: “a parede está no módulo da leitura, isto é, na língua em que a projeção é escrita”.
- (c) nova: “a parede NÃO está no módulo de leitura, que só relê; está na escrita”.

1. (b) e (c) se contradizem à letra (“está no módulo da leitura” × “não está no módulo de leitura”). E o operador respondeu a (b) com «É isso como vc falou»: ele ratificou (b). (c) nega o que ele acabou de confirmar.
2. (c) opõe leitura e escrita; a fala dele as identifica («a primeira leitura é sempre a escrita»). A oposição certa é primeira leitura (= escrita) × releitura, não leitura × escrita.
3. No tempo, (c) fica ao contrário do medido: o relógio é quase todo releitura (R3).
4. Três lugares para a mesma parede: par (módulo leitor), leitura (projeção), escrita. Conciliam-se assim: o par FORMA a candidata; a inserção a ESCREVE se for nova (primeira leitura) ou a RELÊ; M conta as escritas guardadas.
5. “Palavra” em três sentidos: na pedra é a atribuição (“em toda palavra”, “uma palavra satisfaz”); em R1/R3/R6/R7 é a cláusula guardada; em R4 é o Nome. Na frase ao operador, usar “cláusula” para o que a sombra guarda. Qual deles é «a palavra» da fala dele é pergunta a ele.
6. “Exponencialmente muitas”: dizer em quê (no número de buracos; em L é 2^(L^Ω(1))). Haken é sobre o tamanho de toda refutação por resolução; a passagem a M é argumento fora do kernel.

Redação única proposta:
“A parede está na língua em que a projeção é escrita, como dito de manhã. No módulo de leitura há dois atos: a primeira leitura de uma cláusula, que é a sua escrita na sombra, e a releitura, que não acrescenta cláusula. Quem forma cada candidata é o par. O relógio é limitado por um polinômio em L e no número de cláusulas distintas guardadas (M, a maior sombra): ≤ 400(L+1)³(M+1)³; quase todos os passos são releitura, mas são no máximo M + M² leituras por rodada. A parede é M: quantas cláusulas distintas essa língua obriga a escrever. Com a projeção escrita em cláusulas aos pares (resolução), nos pombos M é exponencial no número de buracos, em qualquer ordem das letras [KNOWN, Haken 1985, para toda refutação por resolução; a passagem das sombras à refutação e a cota inferior do relógio são argumento, fora do kernel]. É parede medida desta máquina; não decide `AFronteira` [OPEN].”
E, na pedra: “o custo mora em `M`: o par forma as candidatas e só a primeira leitura de cada uma a escreve”.

## R7: vale com correção

Exemplo [REAL, simulação]: φ1 = {x0∨x1, ¬x0∨x2}; φ2 = φ1 + {x1∨x2}; φ3 = φ1 + {x1∨x2∨x3}. As três têm a mesma tabela-verdade. Sombras iniciais: 2, 3, 3 vetores (diferentes). Depois da morte da letra 0: φ1 e φ2 → {x1∨x2}; φ3 → {x1∨x2, x1∨x2∨x3}: duas cláusulas para a mesma função projetada. A máquina não faz subsunção; `ins` compara bit a bit (`r ∈ S`; na fita `cmp`).

Precisões:
1. O vetor É canônico para a cláusula: ordem e repetição de letras dentro da cláusula não contam (`vetor [x0,x1] = vetor [x1,x0,x0]`), e duas cláusulas não tautológicas diferentes são funções diferentes [mat]. O que não é canônico é o CONJUNTO de cláusulas para a conjunção. A frase “muitas palavras para o que é uma só função” lê-se: muitas sombras para a mesma projeção; dentro de uma sombra, cláusulas redundantes (subsumidas ou implicadas).
2. Tautologias em outra letra são todas a função constante verdadeira e ficam como vetores distintos até a vez da letra.
3. Canônico não é barato: a paridade pede 2^(n−1) cláusulas em QUALQUER escrita em cláusulas (relatório da manhã, C3); a tabela-verdade tem sempre 2ⁿ linhas; o diagrama ordenado tem as suas famílias exponenciais [KNOWN, Bryant 1986]. A não canonicidade explica redundância, não a parede dos pombos (lá Haken vale para toda refutação por resolução).

## R8: excessos achados

1. Candidata: `o_custo_e_da_escrita` chama de “custo” um comprimento; no relógio a releitura custa (R3). Nome fiel: `a_sombra_so_cresce_na_escrita`.
2. Candidata: `o_modulo_de_leitura_e_releitura` é a idempotência de `ins`. Na pedra, “módulo leitura” é a PROJEÇÃO (`a_morte_e_a_projecao`). Dois objetos com o mesmo nome dentro da mesma versão; e pôr o “módulo de leitura” do operador em `ins` é leitura da gerência [ONTO], sem fala dele que o diga. Na fita, a leitura literal mais próxima é outra: `cmp` relê a sombra contra a candidata recém-escrita em `R`.
3. Candidata: `a_morte_relida_nao_acrescenta` (R2).
4. Candidata: sem cabeçalho (O que fica provado / O que NÃO se afirma), sem docstrings, namespace `AReleituraCandidata`; quatro lemas sobre uma definição de uma linha, dois deles já cobertos por `mem_ins`, `nodup_ins` (Decide l.182, l.190) e `len_ins` (NaFita l.936).
5. Frases: R1 “por rodada” (é o máximo); R4(i) a cota no teorema errado; R4(ii) “o Nome” quando não há Nome; R6(c).
6. Não achei, na candidata, na pedra nem em R1–R7, afirmação de SAT em tempo polinomial na fita sem termo, nem que `AFronteira` foi provada ou refutada, nem “máquina sem leitor” como entidade. O P = nP com o leitor não é tocado.

## Auditoria da Pedra da Máquina (frase por frase)

Sem achado: cabeçalho [ONTO] (paráfrase fiel das duas falas de 21/12, sha16 c108d3a4bbb3d711 e e40b4628e30a613c); a lei de leitura (`regraDeLeitura`, OPsiBitDaFormula l.66; `a_formula_central_e_a_funcao_da_igualdade` l.78); itens 1, 3, 4, 5; as docstrings dos seis teoremas; “(L+1)·M” como contagem; “o passo das sombras à refutação é argumento, fora do kernel”.

Com achado:
1. Item 2, “O par só é fiel quando as duas cláusulas falam da mesma letra”: o teorema prova UM contraexemplo (cláusulas unitárias {x_i}, {¬x_j}), não o “só quando”. O universal é falso: C = {x_i}, D = {¬x_j, x_i}; o par sem conferir o índice é {x_i}, que segue de C [mat]. Correção: “Sem conferir o índice o par não é fiel: aqui dá a cláusula vazia numa fórmula que tem Nome. Na mesma letra o par é fiel (`a_morte_e_fiel`).”
2. Item 6, “Na fita, o índice é a posição: a letra i ocupa as casas 2i (afirma) e 2i+1 (nega)”: vale para o vetor INICIAL (`passoLit` l.45, `vetor` l.47). Depois de k rodadas a letra i está em 2(i−k) e 2(i−k)+1 (`idx` l.43, `dec` l.46, Decide), e a máquina mata a letra que está no TOPO. E a frase está sob “O que fica provado”, mas `a_maquina_na_fita` não diz nada de posições: é fato da definição.
3. “o custo mora em `M`”: o kernel prova só a cota superior do relógio. “Mora” supõe também relógio ≥ M/c, que é argumento fora do kernel (já está no defeito da rota 2521, falta na docstring).
4. “isto é, no par: cada morte multiplica as cláusulas que só afirmam a letra pelas que só a negam”: `o_tamanho_da_morte` é da LISTA `morte`, com repetição. `M` é da sombra, sem repetição e sem a tautologia: lá o produto é teto, não igualdade. Correção: “cada morte forma até o produto …; na lista, exatamente (`o_tamanho_da_morte`)”.
5. “Com largura logarítmica … a máquina está em P (`a_largura_logaritmica_esta_em_P`)”: o teorema diz que, para cada c fixo, EXISTE `TM2ComputableInPolyTime` que calcula `decideSAT` no SUBTIPO das fórmulas com largura induzida w NA ORDEM DAS LETRAS e 2^(w+1) ≤ L^c, L = comprimento da entrada (Decide l.565-567, l.589). Não nomeia a máquina (quem traz `tm := mortesTM` é a definição `aLarguraLogaritmicaNaFita`, l.573), e é problema com promessa: a máquina não confere a largura. Correção: “nas fórmulas de largura induzida, na ordem das letras, com 2^(w+1) ≤ L^c (c fixo), a máquina das mortes decide em tempo polinomial (`aLarguraLogaritmicaNaFita`)”.
6. “as sombras, sem as tautologias, formam uma refutação por resolução”: só quando a fórmula não tem Nome. Falta “numa fórmula sem Nome”.
7. “tamanho exponencial”, “`M` é exponencial nelas”: dizer “no número de buracos”.
8. “A cota polinomial de `M` para toda fórmula não é afirmada: a máquina padrão … (`AFronteira`) segue [OPEN]”: a frase anterior já diz que essa cota é FALSA [KNOWN, Haken + argumento]; “não é afirmada” diz menos, e os dois-pontos sugerem que a cota de M e `AFronteira` são a mesma pergunta. Correção: “A cota polinomial de `M` para toda fórmula é falsa pelo parágrafo acima; isso não decide `AFronteira`, que fala de toda máquina padrão e segue [OPEN].”

## O que examinei, para a gerência registrar

- A candidata `AReleitura.lean`: enunciados certos; nomes e a conjunção com PALAVRA precisam de correção antes de entrar (R2, R5, R8).
- O relógio da máquina das mortes: quem domina o tempo é a releitura; a escrita domina só o espaço que fica (R3, tabela).
- A cota X² + 20X + 10 é de `a_verificadora_em_tempo_polinomial`, não de `a_maquina_com_o_leitor_decide_SAT` (R4).
- O kernel selado já tem o tipo `AIALDComoFunctor.Leitor` (“a leitura, relida, não muda”): é a ponte por tipo para «o módulo de leitura é em si releitura» (R5).
- A frase (c) contradiz a frase (b), que o operador ratificou (R6).
- Não refazer: procurar lema que ligue `ins`/`morte` a `projPlus` (não há); procurar idempotência da `rodada` na fita (não há, nem pode haver).
- Não conferi: a literatura da manhã (Atserias–Kolaitis–Vardi, Buss et al., Krajíček) [DECLARADO]; a compilação das formas que proponho em R5 (são [mat]).
