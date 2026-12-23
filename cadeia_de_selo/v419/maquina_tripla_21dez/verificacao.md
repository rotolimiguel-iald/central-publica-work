# Verificação adversarial: a máquina tripla (C1–C7), 21/12/2026

Tudo só leitura. Nada compilado (sem lean/lake), um.py não rodado.
Mapa de Rotas consultado: `rotas.py consultar "morte resolucao Davis-Putnam sombra"` → n=0 (cabeça 7addaca649fc5672). Nada registrado.

**Incidente de procedimento (dito, não escondido):** num comando Bash saiu por engano `python.exe -X utf8 - < /dev/null` (forma proibida "python -"). Leu stdin vazio, não executou código, ficou pendurado e foi parado pelo TaskStop (id busydplsx). Nenhuma escrita fora do scratchpad.

## Arquivos lidos [REAL, sha16 por sha256sum]
- v419 limpas `AMorteNoPocoComoSinal.lean` b1aa7ba25fe26de2
- v419 limpas `AMaquinaDasMortesNaFita.lean` c3b22942cb7cfa9a
- v419 limpas `AMaquinaDasMortesDecide.lean` 9e320323f5f55baf
- v419 limpas `AMaquinaDasMortes.lean` 98c13e5e3342ee55
- Nós `AFronteiraNaLinguaClassica.lean` 0e93ef8e27dc3239
- Nós `APonteAoTM2.lean` a1cc0bb14d7cdae5
- Script: `sim_mortes.py` (transcrição fiel de vetor/ins/inicial/parte/ou/comTodos/rodada e do comprimento de codificaSoFormula); saída em `sim_out.txt`

## C1: holds
- Corte: `morte` (AMorteNoPoco l.48-51) usa `tira` (l.45); `a_morte_apaga_a_letra` (l.187).
- Par: entram as uniões `tira i C ++ tira i D` para C com afirma∧¬nega e D com nega∧¬afirma; `o_tamanho_da_morte` (l.274-279) = #sem a letra + #só afirma · #só nega. Ressalva menor: essa contagem é da LISTA, com repetição; a sombra da máquina é ≤ isso.
- Projeção: `a_morte_e_a_projecao` (l.234).
- Fita: `rodada_dec` (Decide l.318): `dec (k+1) (rodada S) = morteS k (dec k S)`; `invariante` (l.391); `o_tamanho_e_a_sombra` (l.416). A ligação de `morteS` (conjuntos de faces) ao `morte` em CNF é `a_sombra_comuta_com_a_morte` (AMaquinaDasMortes.lean), e convém citá-la, porque `rodada_dec` fala de `morteS`, não de `morte`.

## C2: holds_with_correction
A matemática vale: por indução sobre `a_morte_e_a_projecao`, depois de matar K a CNF `mortes K φ` é satisfeita por x sse existe um valor das letras de K que satisfaz φ. E a sombra da máquina é `sombra (mortes (take k) φ)` (via `as_sombras_comutam` + `invariante`).
Mas a forma iterada NÃO é teorema do kernel: o grep não acha enunciado `mortes … Function.update`. O kernel só tem a projeção de UMA morte e a fidelidade iterada da satisfazibilidade (`as_mortes_sao_fieis`). A sombra pode ainda trazer cláusulas tautológicas (resolventes com j e ¬j de outra letra), que são verdadeiras e só saem na vez de j.
Correção: "…equivalente a ∃K φ (a projeção exata) [mat: indução sobre a_morte_e_a_projecao; o kernel prova só a morte única]".

## C3: holds_with_correction
Conferido no código:
- ordem: `vetor` põe a letra i nas posições 2i/2i+1 (NaFita l.44-48) e `parte` casa a cabeça (l.59-65), logo as letras morrem pela ordem do índice, começando pela 0;
- a tautologia na letra cai (`| _ => ABC` pega true::true);
- sem repetição: `ins` (l.51), `nodup_rodada`;
- `tamanho` é o máximo para k ≤ L (l.1803-1805);
- a codificação é unária (APonteAoTM2 l.191-210), então L = Σ(1+índice) + #cláusulas + 2 = O(n²).

Simulação [REAL, sim_out.txt], cadeia de Tseitin com as y nos índices 0..n−2:

| n | L | sombra depois das y | cláusulas não tautológicas | equivale à paridade? |
|---|---|---|---|---|
| 2 | 32 | 6 | 2 | sim |
| 3 | 77 | 22 | 4 | sim |
| 4 | 142 | 74 | 8 | sim |
| 5 | 227 | 240 | 16 | sim |
| 6 | 332 | 760 | 32 | sim |
| 7 | 457 | 2366 | 64 | sim |
| 8 | 602 | 7278 | 128 | sim |
| 9 | 767 | 22204 | 256 | sim |

As cláusulas não tautológicas são exatamente 2^{n−1}. A cota inferior geral [mat, padrão]: toda cláusula de uma CNF da paridade tem largura n e falsifica um ponto só; há 2^{n−1} pontos pares. A fórmula é satisfazível (força bruta até n=7). Logo tamanho f ≥ 2^{n−1} = 2^{Ω(√L)}: não há polinômio em L que o limite, incondicionalmente.

Correção necessária: o kernel dá só a cota SUPERIOR do relógio (`execucao`: Runs em tempo L (tamanho f)). Para dizer "esta máquina não é testemunha de AFronteira" falta a cota INFERIOR: cada passo TM2 empurra um número limitado de células (o `prog` é finito), e a sombra inteira fica escrita na pilha S (o `cmp` compara com S); logo passos ≥ |sombra|/c. Isso é argumento matemático fora do kernel, e a frase deve dizê-lo.

## C4: holds_with_correction
Haken 1985 [KNOWN]: a resolução geral (DAG) da PHP^{n+1}_n tem tamanho 2^{Ω(n)}.
As sombras formam uma refutação por resolução: cada cláusula da rodada k+1 é da rodada k ou é o resolvente (C−i)∪(D−i); no fim fica [()], a cláusula vazia. As tautológicas descartam-se sem perda, porque um resolvente de tautologia em j≠i segue tautológico, e nenhuma cláusula útil depende delas. Por isso Σ|sombras| ≥ 2^{Ω(n)} e max ≥ 2^{Ω(n)}/(L+1). Com L = O(n^5) na codificação unária, isso não é polinomial em L.
Simulação [REAL]: maior sombra 3, 9, 65, 3879 para n = 1..4.
Correções:
- "a união das sombras NÃO TAUTOLÓGICAS"; Haken entra [KNOWN], fora do kernel.
- A frase geral vale para procedimentos cuja certificação de UNSAT seja derivar a cláusula vazia só por resolução, com tempo ≥ número de cláusulas derivadas. Não cobre algoritmo que use resolução e decida por outro critério, nem sistemas com extensão ou pesos.

## C5: holds_with_correction
- Insatisfazível: ∃K φ é a função constante falsa; a menor CNF é {□}. Correto.
- Satisfazível em ordem fixa: correto (C3).
- Ordem escolhida: a simulação na ordem da cadeia (x1, x2, y1, x3, y2, …) dá maior sombra 5, 9, …, 41 = 4n−3 para n = 2..11, linear.

Correção: a máquina da v419 NÃO escolhe a ordem (é a ordem dos índices). "Com ordem escolhida pela máquina" lê-se "com outra ordem (renomeando as letras)". A largura limitada nessa ordem é afirmação matemática não provada no kernel; a simulação é compatível com ela.

## C6: holds
Cotas inferiores para um algoritmo ou sistema de prova particular não decidem P vs NP. AFronteira (Nós l.43-44) segue [OPEN].

## C7: holds [KNOWN]
- CCT 1987, Discrete Appl. Math. 18:25-38: o sistema de cutting planes é introduzido como sistema de prova, e há um aceleramento exponencial sobre a resolução, pela PHP. A busca confirmou o artigo e o aceleramento; a atribuição explícita da PHP polinomial a CCT veio de citação, não da leitura do texto.
- Pudlák 1997, JSL 62(3):981-998: cota exponencial para cutting planes, confirmada pela busca.
- Cook–Reckhow 1979 (JSL 44): conhecimento padrão, não buscado nesta rodada.

Fontes web: https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/lower-bounds-for-resolution-and-cutting-plane-proofs-and-monotone-computations/3AE7865B0EF6CB26B4CF7AB8C15E0DB4 ; https://researchr.org/publication/CookCT87/bibtex ; https://www.cs.columbia.edu/~toni/Courses/ProofComplexity2025/ScribeNotes/l3-scribe.pdf

## Sobre a fala do operador (máquina tripla)
O kernel tem as três peças com nome: corte (`tira`/`a_morte_apaga_a_letra`), par (o produto em `morte`/`o_tamanho_da_morte`) e projeção (`a_morte_e_a_projecao`).
A leitura "módulo leitor / módulo leitura" é [ONTO] e não foi conferida aqui.
Nada disso muda C3/C4: o custo está no par, que escreve a projeção por pares.
