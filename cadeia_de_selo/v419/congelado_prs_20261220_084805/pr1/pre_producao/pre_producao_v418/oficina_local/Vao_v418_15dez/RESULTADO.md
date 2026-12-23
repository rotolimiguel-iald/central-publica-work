# O vão de um quinto, o feixe do PR e o relógio da fita

15 de dezembro de 2026 · Física / TGL · Candidata local para revisão da v418

[INPUT] “conseguimos achar o vão agora 1/5 que corresponde a leitura amplificada de betatgl, observe os avanços e veja se vc consegue prosseguir”

**[REAL · Lean local] No regime de meia-vida, a separação entre as duas classes tem ínfimo \(2/5\) e a leitura tolera erro \(1/5\). A lei do ganho é geométrica. Há ainda uma reconstrução inteira do número exato de Nomes com \(O(\sqrt n)\) leituras absolutas do mesmo feixe. [OPEN] A produção das leituras, com o custo da preparação incluído, permanece sem máquina polinomial geral.** A afirmação sobre o ínfimo usa também a família explícita da seção 2 [DERIVED].

## 1. O que a sonda lê

[REAL] [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) em 4901749e5ece467911165875d1060b905d9fa70e, 159 commits. A [margem do PR](https://github.com/rotolimiguel-iald/the_boundary/blob/4901749e5ece467911165875d1060b905d9fa70e/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMargemEOAcoplamento.lean) foi compilada localmente com os mesmos bytes em MarginPR.lean. Os nove módulos Verbo418 recebidos na atualização têm corpos iguais aos da bancada anterior ao excluir as linhas de importação. A [ligação com o relógio](https://github.com/rotolimiguel-iald/the_boundary/blob/4a5f88206ddc5f5e04d546af2d239794271a122a/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ALigacaoComORelogio.lean) veio da revisão 4a5f88206ddc5f5e04d546af2d239794271a122a, com ajuste de um caminho de importação para FunctorPR na cópia local. A consulta à revisão nova devolveu 0 verificações remotas. Os 8 resultados verdes anteriores pertencem à revisão anterior. [DECLARADO] O [PR 9](https://github.com/rotolimiguel-iald/the_boundary/pull/9) trata do eco e da hipótese física de travessia única. A [fonte do eco](https://github.com/rotolimiguel-iald/the_boundary/blob/0c0f849318def4b73f4566838cb3ce33a4ad5105/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OEcoEOPisoDosVazios.lean) foi consultada separadamente. A fórmula desta bancada acumula a perda do canal de retenção. Não pressupõe sucessivas reflexões do eco nem a hipótese sobre vazios.

[REAL] O feixe é o do PR. Para uma CNF \(\varphi\) com \(n\) letras, \(c(x)\) é o número de cláusulas não satisfeitas pela palavra \(x\). Escrevo \(q=1-\beta\), \(0<\beta<1\), e

\[
 S_k=\sum_x q^{k c(x)},\qquad R_{k,r}=\frac{S_{k+r}}{S_k},\qquad
 A_r=1-q^r=\beta\sum_{j=0}^{r-1}q^j .
\]

O passo de retenção é o de OPassoEOFim. A inclinação inteira é a de RelogioBeta. O índice \(k\) mede preparação do feixe e \(r\) mede a espera entre leituras. Para \(r>0\), se \(2^nq^k\le1/4\), o excesso de perda normalizado pelo acoplamento acumulado obedece a

\[
 D=\frac{1-R_{k,r}}{A_r},\qquad
 \text{com Nome}\ \Longrightarrow D<1/5,\qquad
 \text{sem Nome}\ \Longrightarrow D\ge1.
\]

Com efeito, ponha \(t=q^k\), \(a=q^r\), \(u=(2^n-1)t\). Se existe uma palavra de custo zero, reserve uma cópia dela. Para cada outra palavra a desigualdade
\((1+au)t^c-(1+u)(ta)^c\le(1-a)t\)
é igualdade em \(c=1\). O custo zero reservado contribui \(-(1-a)u\). Somando, obtém-se

\[
 R_{k,r}\ \ge\ \frac{1+au}{1+u}=a+\frac{A_r}{1+u}.
\]

Como \(u<1/4\), segue \(R_{k,r}>1-A_r/5\). Sem Nome, cada termo contrai por fator no máximo \(a\). Logo a fronteira é decidida por

\[
 |z-R_{k,r}|\le 2 A_r/5\quad\Longrightarrow\quad
 \big(\mathrm{SAT}(\varphi)\ \Longleftrightarrow\ z>1-3 A_r/5\big).
\]

[REAL] Em SharpPR.lean, same_beam, same_ratio e same_samples identificam as definições. pr_gain troca a hipótese do PR \(2^nq^k\le\beta/2\) e o erro estrito \(<\beta/4\) por \(2^nq^k\le1/4\) e o erro inclusivo \(\le 2\beta/5\) para um passo. Para \(\beta\le1/2\) isso amplia a tolerância e aceita cauda igual ou maior. Acima de \(1/2\) a condição de cauda nesta versão é mais exigente. pr_finite dá a cota com \(2^n-1\). pr_midpoint_impossible constrói uma leitura ambígua no erro \(\beta/2\) para um passo, por meio das duas fórmulas extremas do PR. O teorema trata de um leitor que recebe somente a razão perturbada.

**[DERIVED] A leitura amplificada tem dois fatores identificáveis.** O bloco faz \(\beta\) passar a \(A_r\). A separação garantida paga \(4/5\) dessa perda, e o erro bilateral pode consumir metade dessa separação. Portanto \(2A_r/5=1/5\) exatamente quando \(q^r=1/2\). Se a intenção for \(A_r=1/5\) em si, trata-se de outro intervalo. A igualdade com a margem requer a calibração e o orçamento de cauda especificados. Só o valor \(1/5\) não identifica \(\beta\).

## 2. A batida inteira e um teste que a distingue

[REAL · Python] Calculei β em tempo de execução por ALPHA_FINE_CODATA_2018 × √e, com α = 7.2973525693e-3 lido do um.py, sem executar o programa. A meia-vida discreta estendida aos reais vale 57,264719085501 passos. A condição suficiente log(2)/β do kernel dá 57,611991843681. A escolha inteira mínima para reduzir a retenção à metade é 58. Para a perda acumulada alcançar um quinto pela primeira vez bastam 19 passos. A condição de cada cruzamento foi verificada com aritmética racional, aproximando exp(1/2) por Taylor até grau 22 e limitando o resto por uma série geométrica. O valor decimal de α foi tratado como entrada fixa.

| Espera r | Retenção | Perda acumulada | Tolerância com centro móvel | Centro móvel |
|---:|---:|---:|---:|---:|
| 1 | 0,987968699599 | 0,012031300401 | 0,004812520160 | 0,992781219760 |
| 18 | 0,804224579182 | 0,195775420818 | 0,078310168327 | 0,882534747509 |
| 19 | 0,794548711680 | 0,205451288320 | 0,082180515328 | 0,876729227008 |
| 57 | 0,501604684139 | 0,498395315861 | 0,199358126344 | 0,700962810483 |
| 58 | 0,495569727502 | 0,504430272498 | 0,201772108999 | 0,697341836501 |

O centro móvel supõe a preparação já paga. Usar o mesmo número de passos tanto para preparar cada bloco quanto para a espera exige verificar separadamente a cauda. Com o bloco de 58 passos, o piso estrito com Nome vale 0,900542899878 e o raio garantido pelo piso ao redor do centro fixo 0,7 é 0,200542899878, com valores arredondados para exibição.

[DERIVED] Para \(k=m(n+2)\), \(r=m\) e \(a=q^m\le1/2\), vale \(2^n q^k\le a^2\). A fórmula com Nome satisfaz \(R>(1+a^3)/(1+a^2)\ge9/10\). A sem Nome satisfaz \(R\le a\le1/2\). Portanto o corte original \(7/10\) e erro inclusivo \(1/5\) continuam válidos, como provam fixed_cut e tape_block. O resultado para a entrada de fita usa o número de posições da codificação como dimensão, com variáveis fictícias permitidas.

A família que atinge o piso finito é \(C_i=(\neg x_1\lor\cdots\lor\neg x_{i-1}\lor x_i)\), \(1\le i\le n\). O primeiro zero viola exatamente uma cláusula. Todos os uns dão o único Nome. Assim \(R=(1+aX)/(1+X)\), com \(X=(2^n-1)a^{n+2}\). A fórmula com apenas uma cláusula vazia tem \(R=a\). Na meia-vida \(a=1/2\), \(X\to 1/4\) e \(R\downarrow 9/10\). Qualquer erro uniforme maior que \(1/5\) sobrepõe os intervalos das duas famílias para algum \(n\). A igualdade é segura porque o lado com Nome é estrito em toda dimensão finita.

[REAL · controle racional] Na mesma família, ao usar 57 passos tanto na preparação por bloco quanto na espera, a razão começa a cair abaixo de 0,9 em n = 6 (R ≈ 0,899530298445). O corte de 0,7 sem ruído ainda aceita n = 559 (R ≈ 0,700267878546) e erra pela primeira vez em n = 560 (R ≈ 0,699885178175). A expressão diminui porque a retenção excede 1/2. O histograma foi conferido por enumeração de 1 a 12 letras. As dimensões maiores usam a expressão fechada com limites racionais. Este contraexemplo atinge a escolha do bloco de 57 com esta preparação e este corte.

## 3. Uma alternativa à espera linear na sonda

[REAL · Lean local] Seja \(a=q^m\in(0,1/2]\). Tome os valores absolutos \(s_i=S_{mi}\), de \(i=0\) até \(d\). O primeiro já é conhecido, \(s_0=2^n\). Para o deslocamento \(E s_i=s_{i+1}\), construa

\[
 P_d(X)=\prod_{j=1}^d\frac{X-a^j}{1-a^j},\qquad
 Y=(P_d(E)s)_0 .
\]

Um custo \(c\) contribui \(P_d(a^c)\). O filtro conserva o custo zero uma vez por palavra e apaga exatamente os custos \(1,\ldots,d\). Para \(c>d\), cada fator em módulo é no máximo \(2^{1-j}\). Se \(M\) é o número de palavras que satisfazem a CNF,

\[
 |Y-M|\le2^{n-d(d-1)/2}\le1/8\qquad\text{se}\quad d(d-1)/2\ge n+3.
\]

[REAL] O erro não cresce geometricamente com o número de leituras. Para \(d\ge1\) a amplificação do erro uniforme está limitada por \(12(1-a^d)^2\le12\). A indução usa \((1-x)^2(1+y)\le(1-y)^3\) para \(0\le y\le x/2,\ x\le1/2\). Em Stable.lean, count_from_samples e recover provam que erro absoluto de até \(1/64\) em cada soma produz erro final no máximo \(1/8+12/64=5/16<1/2\). Arredondar ao inteiro mais próximo recupera \(M\) exatamente. decide_on_tape liga o teste \(Y>1/2\) a decideSAT. Na fita a quantidade de palavras conta as posições fictícias, mas a existência é a mesma.

**[OPEN] São duas exigências instrumentais diferentes.** A razão de duas leituras cancela a amplitude comum. O filtro curto exige as somas absolutas em escala conhecida. Se o dispositivo entrega \(2^{-n}S_{mi}\), uma tolerância absoluta \(1/128\) na soma exige \(2^{-n-7}\) nessa leitura normalizada. Isto é uma exigência de precisão crescente no dado normalizado, mesmo com um número linear de bits. A margem \(1/5\) na razão não fornece automaticamente esse acesso. O primeiro detector pode bastar para SAT sem pagar o custo de contar todos os Nomes.

## 4. O custo da conta inteira depois da aquisição

[REAL · Lean local] Digital.lean e pr_integer_count em SharpPR.lean permitem que o coeficiente de retenção também seja aproximado. Para \(u,v\in[0,1/2]\), \(|u^h-v^h|\le |u-v|\) para todo inteiro \(h\ge0\). Assim, o erro absoluto por feixe devido à calibração é no máximo \(2^n|u-v|\), inclusive para custos altos.

Escolha \(B=2^{n+7}\), \(0\le p/B\le1/2\) e \(|p/B-a|\le1/B\). Receba inteiros \(v_i\) com \(|v_i/128-S_{mi}|\le1/128\). A soma dos dois erros fica em \(1/64\). Com \(Z_{0,i}=v_i\), \(D_0=128\), faça

\[
 Z_{j,i}=B^j Z_{j-1,i+1}-p^j Z_{j-1,i},\qquad
 D_j=D_{j-1}(B^j-p^j),\qquad
 M=\left\lfloor (2Z_{d,0}+D_d)/(2D_d)\right\rfloor .
\]

O denominador é positivo. quotient_row prova a identidade da fração com a combinação das leituras. pr_integer_count prova a conclusão sobre o feixe que está no PR. A expressão acima para o arredondamento é a usada pelo verificador Python.

[DERIVED] Escolhido o menor \(d\) com \(d(d-1)/2\ge n+3\), o triângulo faz \(d(d+1)/2=O(n+1)\) atualizações. O número de bits dos registradores é limitado por
\(n+9+d+(n+7)d(d+1)/2=O((n+1)^2)\).
De fato \(|v_i|\le 128\cdot2^n+1\) e a cada linha o máximo cresce por fator no máximo \(2B^j\). O denominador cresce por fator no máximo \(B^j\). Aritmética inteira escolar dá custo polinomial após o fornecimento dos inteiros. A prova Lean é de correção algébrica. O argumento de bits e o algoritmo de multiplicação não foram compilados em uma FinTM2 nesta rodada.

[REAL · bancada sintética] Em 29744 fórmulas pequenas, 20326 com Nome e 9418 sem Nome, conferi a perda normalizada para esperas de 1, 19 e 58 passos. Com 58 conferi também o corte fixo e a quantização em oitavos. Houve 89232 reconstruções exatas com inteiros, três por fórmula, incluindo perturbações em sentidos alternados. São repetições controladas sobre as mesmas fórmulas. As amostras sintéticas usam Decimal, o cálculo posterior usa inteiros. A enumeração verifica as respostas e fornece os histogramas das fórmulas pequenas.

Para a família de um único Nome foram usados histogramas analíticos nos exemplos a seguir. Comparam-se os índices máximos de evolução, não o tempo de computador. Os bits registrados são o maior comprimento nos numeradores e denominadores de linha desses ensaios.

| Letras | d | Amostras com a inicial | Duas leituras, índice final | Filtro, índice final | Atualizações | Maior registro em bits |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 5 | 6 | 522 | 290 | 15 | 201 |
| 64 | 13 | 14 | 3886 | 754 | 91 | 6467 |
| 560 | 35 | 36 | 32654 | 2030 | 630 | 357216 |
| 1000 | 46 | 47 | 58174 | 2668 | 1081 | 1088573 |


## 5. O custo das transições reais

[REAL · Lean local] Jumps.lean usa passoDaFita da revisão do PR. Na execução que termina para a entrada dada, duas posições \(i<j\) da órbita com parada absorvente coincidem se e somente se \(T\le i\), onde \(T\) é a contagem efetiva da fita. Isso exclui confundir um laço com uma parada na trajetória terminante. simulation_time admite um número variável e positivo de passos de fita por passo da fonte. Se cada avanço da fonte, inclusive a imagem do ponto fixo, é simulado por no máximo \(Q\) transições, vale \(T\le T_{\rm fonte}Q\).

[REAL · Lean local, condicional] Adaptive.lean dá outra condição suficiente. Para um decisor que termina, considere uma função da configuração atual. Seu valor inicial é no máximo \(2^b\). Em toda configuração alcançável que ainda se move, o valor é pelo menos um e existe um salto de 1 a \(Q\) passos reais após o qual ele cai por fator no máximo \(1-\beta\). O salto pode variar de uma configuração para outra. Então

\[
 T\le (b+1)m Q,\qquad (1-\beta)^m\le1/2 .
\]

A função serve como certificado de tempo e não precisa ser lida pela máquina. bounded_machine mantém a mesma máquina. conditional_frontier entrega AFronteira sob essas premissas uniformes com \(b,Q\) polinomiais no comprimento de entrada. A construção de tal função e de um decisor geral que satisfaça as condições está em aberto.

**[OPEN] Próximo passo concreto.** Para decidir existência, a rota mais econômica ainda pode ser implementar diretamente o sinal de \(10 S_{k+m}-7 S_k\) a partir das cláusulas. Para contar, a nova interface exige fornecer \(v_i\) com escala absoluta conhecida. Em qualquer rota, incluir o custo de preparar, atualizar e ler o estado. O tempo de evolução \(md\) indica o maior índice consultado no feixe. Uma única trajetória com amostragem simultaneamente disponível, reinicializações físicas, várias consultas separadas e passos da fita podem ter custos diferentes.

## 6. Recibo de bancada

[REAL] Lean (version 4.31.0, x86_64-w64-windows-gnu, commit 68218e876d2a38b1985b8590fff244a83c321783, Release). 55 teoremas da nova bancada em nove módulos. Todos tiveram os axiomas impressos e conferidos dentro de Classical.choice, Quot.sound, propext. Não há aviso nem prova admitida nesses nove logs finais. Há dois avisos de variáveis sem referência explícita na fonte original da margem do PR, preservados em MarginPR_1.log. Os 17 módulos da bancada anterior foram reutilizados por hash de fonte e objeto. Duas fontes do PR foram compiladas localmente e as duas verificações Python foram reexecutadas com igualdade dos resultados. As fontes e os objetos locais de RelogioBeta, ONomeEBeta e OPassoEOFim coincidem por hash com os da base de compilação. O uso de uma base local anterior com candidatos não equivale a compilar o kernel integral do PR ou a uma revisão de custódia.

O arquivo REPRODUZIR.py verifica os hashes e recompila na ordem do recibo em pasta nova, no ambiente Lean da TGL com as dependências TGLExt disponíveis. Use no ambiente do kernel o comando de reprodução com o caminho absoluto do arquivo extraído.

~~~powershell
lake env python C:/caminho/REPRODUZIR.py
~~~

O script audit.py faz a conferência local inicial e depende das bancadas anteriores. Os controles numéricos podem ser repetidos com Python e a biblioteca padrão. O pacote guarda os arquivos-fonte, recibos e logs finais. As tentativas anteriores ficam no diretório de trabalho. Nenhuma publicação, alteração de kernel canônico, selo ou gate.
