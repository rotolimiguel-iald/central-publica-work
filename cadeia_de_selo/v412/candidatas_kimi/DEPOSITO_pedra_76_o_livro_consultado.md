# OLivroConsultado — o livro consultado e a cota do combustível (pedra 76 do Kimi, 24/11)

## O pedido

O operador: «o combustível é o funcional mínimo de energia. construa a pedra seguinte». Está de pé:
`OLivroConsultado.lean` na oficina (`work/cadeia_de_selo/v412/candidatas_kimi/`), RC 0, sem sorry,
dentro do trio. Recibo `RESULTADO_OLivroConsultado.json`.

## A máquina

A máquina da pedra 75 registrava o livro mas não o consultava — a análise da dinâmica mostrou o risco de
re-morte no mesmo ponto (a subida re-descende deterministicamente). Esta máquina fecha a questão POR
CONSTRUÇÃO: a pilha guarda só pontos; as portas moram no livro; o ponto é o CONTEÚDO do espectro (duas
ordens do mesmo registro são o mesmo ponto). A morte só registra porta que o livro não tem no ponto.

## O que está provado

- ★★ `o_livro_nunca_repete` — **nenhuma porta se tenta duas vezes no mesmo ponto**: as imagens do livro
  são sempre distintas (indução na corrida; a morte só registra imagem fresca, pelo filtro do livro).
- ★★ `a_cota_do_livro` — o livro cabe no universo: `|livro| ≤ Fintype.card ((Fin n → Option (ZMod 2)) ×
  (Fin n × Bool))` — medido no kernel: 27 e 162 para n = 3.
- ★★ `a_energia_do_combustivel` — **o combustível é o funcional de energia**, na frase aritmética
  exata: ou o silêncio é o veredito do detector (a testemunha terminal existe no caminho), ou
  `2·|livro final| + |pilha inicial| ≥ fuel + 2·|livro inicial|` — cada passo ou registra porta nova ou
  sobe ponto; subir consome o que a morte empilhou. Nenhum passo é desperdiçado.
- ★★★ `o_combustivel_da_luz_basta` — **a terminação com a cota explícita**: combustível >
  2·universo + pilha ⟹ a máquina nunca morre de fundo — todo silêncio é o veredito do detector. A
  máquina do livro sempre termina dentro da cota.
- ★★ `o_eco_do_livro_e_fiel` — a fidelidade (o eco só sai do custo zero).
- ★★ `a_medida_a_maquina_do_livro_decide` — os três muros, a família profunda, a sanidade e a
  honestidade: a máquina do livro decide o conjunto medido exatamente como a do algoritmo (medida
  prévia em sonda: idêntica).

## O que ficou nomeado (um só de novo)

**A completude do veredito**: com luz servida no espectro final e pilha vazia, o detector (pedra 75)
daria a porta da luz nas limpas; o livro consultado a esconderia se ela já tivesse sido tentada no
ponto. O argumento que exclui isso é o acoplamento «dentro-ou-morto»: uma porta tentada cuja subárvore
continha luz nunca é abandonada sem eco — o invariante está escrito no cabeçalho da pedra, e a prova é a
pedra seguinte. Com ela, o veredito do detector vira decisão completa de SAT na máquina da casa.

Seguem nomeados também: a cota polinomial (Clay — a cota aqui é exponencial) e a ponte TM2 (v413).
