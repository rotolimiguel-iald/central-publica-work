# A torre sendo lida, a defasagem e o relógio da TM2

15 de dezembro de 2026 · Física / TGL · Candidata local para revisão da v418

[INPUT] “A sonda é a torre sendo lida=verbo”

[INPUT] “a sonda identifica o sistema aberto que defesa e evolui porque é a natureza da torre”

[ONTO] Interpretei “defesa” como “defasa”, pelo contexto de sistema aberto. A leitura verbal é a ação de ler. Identificar a taxa do sistema exige observar também a diferença que essa ação deixa de fora. A comparação entre um relógio físico e a contagem da fita exige uma lei de acoplamento.

**[REAL · Lean local] O critério de decisão está provado para toda CNF, inclusive na codificação de entrada de AFronteira. Os dois registros inteiros da comparação têm uma cota quadrática de bits. A cota de transições tem hipóteses explícitas. [OPEN] A construção de uma máquina que cumpra essas hipóteses continua pendente.**

## 1. O PR e o objeto matemático

[REAL] [PR nº 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) em 43eade2e2cfa811e48969c4a7f96a92d1c627407, 155 commits e 8 grupos verdes na consulta, incluindo [peso e functor](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49641434548/job/152889118644) e [resíduo](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49641434548/job/152889118123). A [fonte que compilei](https://github.com/rotolimiguel-iald/the_boundary/blob/43eade2e2cfa811e48969c4a7f96a92d1c627407/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AIALDComoFunctor.lean#L207-L231) foi salva como FunctorPR.lean, com os mesmos bytes. No estado anterior aa1f1a177094 a compilação falhava nas linhas 222 e 228. Reproduzi as duas falhas localmente. Uma correção minha e a correção posterior observada no GitHub compilaram separadamente. O pacote usa a do GitHub. O [PR nº 5](https://github.com/rotolimiguel-iald/the_boundary/pull/5) trata de uma classe de fórmulas com relógio próprio. Os resultados desse leitor não foram transferidos à CNF geral.

A componente da transformação natural no leitor de Jones entrega \(P\rho P\). Para usar o fluxo de defasagem já construído, apliquei a sonda do PR às duas projeções complementares, somando as duas leituras. Esta extensão é uma escolha desta etapa.

[REAL · Lean local] Em OpenFlow e VerboClock, com \(P^2=P\), \(Q=I-P\),
\[
D(\rho)=P\rho P+Q\rho Q,\qquad
\rho_t=D(\rho_0)+e^{-t(a-b)^2/2}\big(\rho_0-D(\rho_0)\big).
\]
As duas leituras de canto permanecem constantes. A soma preserva o traço. A lei de evolução multiplica a diferença fora dos cantos por um fator decrescente para \(t>0\) e \(a\ne b\). A interpretação usual como defasagem física usa uma projeção ortogonal, uma matriz de densidade e tempo não negativo. Uma compressão isolada pode perder traço. O fluxo de Jones de um único canto e o fluxo de dois cantos têm definições diferentes.

Fixe uma entrada matricial do resíduo e ponha \(g(t)=|(\rho_t-D(\rho_t))_{ij}|\). A partir de \(g(0)>0\) e \(t>0\), o teorema identify_rate dá
\[
 -\frac{\log(g(t)/g(0))}{t}=\frac{(a-b)^2}{2}.
\]
Isso identifica a taxa dentro desta família. A troca \(a\leftrightarrow b\) é invisível. A parte estacionária sozinha não data a parada de uma execução com duração positiva, como mostra fixed_cannot_time. Sem coerência inicial naquele canal a fórmula de identificação não se aplica. Não há dados experimentais nesta bancada.

## 2. O que duas leituras sucessivas dizem sobre o Nome

[REAL · Lean local] Para \(n\) bits, escreva \(c_x\) para a quantidade de cláusulas violadas por \(x\) e \(N=2^n\). A calibração \(\tau (a-b)^2/2=\log 2\) fixa uma meia-vida. O fator \(1/2\) é a redução da amplitude em cada meia-vida. Nenhum valor numérico de β foi atribuído.

Considere a resposta agregada formada com o mesmo canal inicial para todas as palavras, lendo cada termo após \(k c_x\) meias-vidas. A amplitude comum não nula cancela na razão. Se as palavras tiverem amplitudes iniciais diferentes, esta prova não autoriza ignorá-las.
\[
S_k=\sum_{x}2^{-kc_x},\qquad k=n+2,\qquad R=\frac{S_{k+1}}{S_k}.
\]
A média uniforme produz a mesma razão. O quociente de duas somas é diferente da média das razões. A definição das somas continua abrangendo o cubo inteiro.

| Hipótese | Razão \(R\) |
|---|---|
| Nenhuma palavra satisfaz a CNF | \(R\le 1/2\) |
| Pelo menos uma palavra satisfaz a CNF | \(R>9/10\) |

**Prova.** Se \(c_x\ge1\) sempre, cada termo cai pelo menos pela metade. Se existe uma solução, ela contribui \(-1\) para \(9S_k-10S_{k+1}\). Cada uma das demais palavras contribui no máximo \(4\cdot2^{-k}=1/N\). Para \(c=1\) há igualdade nesse limite e para \(c\ge2\) vale \(9\cdot2^{-2k}\le4\cdot2^{-k}\). Logo a diferença é no máximo \(-1/N\). Em particular,
\[
|\widehat R-R|\le 1/5
\quad\Longrightarrow\quad
\big(\mathrm{SAT}\ \Longleftrightarrow\ \widehat R>7/10\big).
\]
O erro é **absoluto sobre a razão**. A igualdade do valor estimado com \(7/10\) cai no lado sem Nome. Ler uma aproximação em oitavos e aceitar a partir de seis oitavos é suficiente sob essa garantia. Referências Lean em Margin e TapeResponse, sobretudo open_discriminant, correct_digit e output_from_response.

[DERIVED] A separação é justa no limite uniforme para esse par de instantes. A cláusula vazia isolada dá \(R=1/2\). A família \(\neg x_1\lor\cdots\lor\neg x_{i-1}\lor x_i\), para \(1\le i\le n\), deixa livre a palavra de uns e cobra cada outra palavra exatamente na primeira letra zero. Daí
\[
R=\frac{9N-1}{10N-2}\longrightarrow \frac9{10}.
\]
Para esse caso de um único Nome, a primeira média é \((1+(N-1)/(4N))/N\), da ordem de \(2^{-n}\). **Uma margem constante na razão não fornece automaticamente essa precisão nas duas amplitudes.** A leitura de duas respostas agregadas não significa duas operações de fita.

## 3. O bit da fita com aritmética inteira

[REAL · Lean local] O comprimento \(L\) é o de codificaSoFormula, com índices unários e testemunha vazia. TapeResponse leva toda lista crua \(f\) a uma CNF tipada com \(L\) posições, mostra que a volta devolve exatamente \(f\) e que SAT equivale a satisfazivel. As letras de preenchimento replicam palavras. A prova usa \(k=L+2\) na tradução para fita.

Para \(m\) ocorrências de cláusulas e \(A_k=2^{km}S_k\), BinaryCost e RawClock provam
\[
 A_k=\sum_x 2^{k(m-c_x)},\qquad
 \mathrm{decideSAT}(f)=\mathrm{true}\quad\Longleftrightarrow\quad
 \underbrace{7\cdot 2^m A_{L+2}}_{\text{esquerda}}
 <
 \underbrace{10 A_{L+3}}_{\text{direita}}.
\]
Como \(m\le L\) e \(A_k\le2^{L+km}\), **cada registro é estritamente menor que \(2^{(L+2)^2}\)**. O teorema register_bits mede o espaço desses inteiros. O teorema exact_target identifica a mesma pergunta formal AFronteira com a implementação em tempo polinomial do comparador, incluindo a produção de suas entradas. Não foi demonstrada uma execução polinomial da soma.

## 4. Qual relógio foi provado

[REAL · Lean local] Ticks é o número de transições do testemunho de execução da TM2 do Mathlib na fórmula crua. Para uma execução de \(T\) passos, tome um código inteiro não negativo \(d\) lido da configuração, uma escala fixa positiva por entrada, \(q>0\) e um expoente \(b\). Grid e VerboClock dão a implicação
\[
 1\le d(0)\le 2^b,\qquad
 2d(k+q)=d(k)\ \ (k+q\le T)
 \quad\Longrightarrow\quad
 \boxed{T<(b+1)q}.
\]
Com efeito, \(2^j d(jq)=d(0)\). Se \(j=b+1\) coubesse na execução, \(d(0)\) seria um múltiplo positivo de \(2^{b+1}\). Um código ímpar já não permite mais um bloco inteiro. O parâmetro \(b\) mede o expoente da faixa de valores, que inclui \(2^b\).

[REAL · Lean local] Meter também dá \(T\le(b+1)q\) sob contração por um fator de pelo menos dois com leitura real limitada inicialmente por \(2^b\) e visível acima de uma unidade antes de cada transição. A lei da grade exata dispensa a hipótese de visibilidade futura. O arredondamento de uma leitura real pode invalidar a igualdade de grade.

**[INPUT necessário]** Coupling exige associar a cada configuração uma matriz de estado e um código na mesma escala, com resíduo inicial positivo, compatibilidade com o fluxo de dois cantos a cada bloco real de \(q\) transições e a cota inicial. O teorema frontier_from_flow recebe um decisor correto com qualquer limite de tempo e, mediante esse acoplamento com \(b=p(L)\) e \(q=q(L)\) polinomiais, conserva a máquina e fornece a cota \((p+1)q\). Os índices \(k=L+2,L+3\) das respostas e a contagem \(T\) da TM2 são variáveis distintas.

[REAL · Lean local] Uma leitura que determina o próximo valor lido e distingue execução de término tem de separar todos os tempos até a parada, por no_fold. A decTM exaustiva da oficina anterior não admite os certificados polinomiais de Meter ou Grid. A conclusão é específica dessa apresentação. Markov, meia-vida e a idempotência da sonda não fixam um custo por transição.

**[OPEN]** O próximo objeto a construir é a produção uniforme do bit do comparador a partir dos símbolos da CNF. Uma rota suficiente é calcular a razão dentro da margem, com prova do relógio. Outra é comparar diretamente os registros sem materializar as somas. Uma solução não precisa construir o acoplamento se trouxer outra prova de tempo. A cota quadrática de registro não autoriza identificar o numerador com o código \(d\) da grade. P=NP permanece aberto nesta entrega.

## 5. Controles e recibo

[REAL] 58 novos teoremas nos nove módulos da bancada, com #print axioms individual e zero avisos nos logs finais. A lista permitida foi Classical.choice, Quot.sound, propext. Lean (version 4.31.0, x86_64-w64-windows-gnu, commit 68218e876d2a38b1985b8590fff244a83c321783, Release). Módulo do PR nº 1 compilado localmente e sete dependências de oficinas anteriores conferidas por hash. Oito referências TGLExt conferidas por fonte e objeto compilado em relação à base local. Dezessete fontes Lean no pacote ao todo.

[REAL · Python] 29744 entradas, 20326 com Nome e 9418 sem Nome. Nenhum desacordo entre verificação direta, limiar da razão, sua aproximação ao oitavo mais próximo e comparação inteira incluindo a dimensão da fita. Conferidos também os extremos permitidos do erro de um quinto e a cota dos dois registros. A saída da repetição coincidiu com a do controle registrado.

| Controle com peso e curvatura iguais a 3/2 | S₅ | S₆ | R | Quantidade de Nomes |
|---|---|---|---|---|
| Três igualdades aos pares | 1027/512 | 4099/2048 | 4099/4108 | 2 |
| Três diferenças aos pares | 3073/16384 | 12289/131072 | 12289/24584 | 0 |

Na família da primeira letra zero, a expressão fechada foi conferida por enumeração nos tamanhos 0, 1, 2, 3, 4, 8, 12. O maior tamanho calculado pela fórmula fechada foi 1024. A separação não é uma medição em aparelho físico.

As entradas foram enumeradas nos controles de pequenas dimensões para obter a verdade de referência. As famílias maiores usam fórmulas fechadas, identificadas no JSON. O conjunto inclui repetições e permutações, casos vazios, tautologias e fórmulas sintéticas. As taxas observadas não são estatísticas de desempenho universal.

A revisão matemática independente conferiu a margem, a família limite e a conta de meias-vidas sem recompilar. O recibo local e a auditoria do GitHub têm escopos separados. A compilação da nova bancada não significa integração no repositório. Nenhum push, alteração do kernel canônico ou mudança de gate.

### Reprodução

O pacote contém os módulos novos, fontes de apoio, log final de cada módulo novo, recibo e código dos controles. Use `python control.py` para os controles. Para recompilar o conjunto, use `lake env python <caminho>/REPRODUZIR.py` no ambiente do kernel TGLExt com as dependências já compiladas e Lean na mesma versão. O script audit.py é para a bancada desta máquina e depende das pastas de trabalho anteriores. O roteiro integral do pacote foi preparado, sem uma segunda compilação de todas as dependências nesta rodada.
