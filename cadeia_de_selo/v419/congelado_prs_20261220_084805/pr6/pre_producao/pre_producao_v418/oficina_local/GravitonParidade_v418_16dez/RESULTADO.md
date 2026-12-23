# A paridade do par e a observação durante a travessia

**Bancada local TGL · v418 · 16/12/2026 · Candidata para revisão**

[INPUT] [A proposição do operador](PEDIDO.txt) e [o separador e as duas presenças](PRESENCAS.txt).

[REAL] Os novos módulos estão no [PR 6](https://github.com/rotolimiguel-iald/the_boundary/pull/6), na revisão 054b4b45e907. O PR 1 conservou a ponta conferida na rodada de pareamento. As três verificações do GitHub para o PR 6 concluíram com sucesso. O código local acrescenta uma condição de compatibilidade com o fluxo modular da torre que pode ser testada por um único observável.

## O par e a álgebra escolhida

[REAL] [O separador e as duas presenças](https://github.com/rotolimiguel-iald/the_boundary/blob/054b4b45e907e652b199e9d8cd85b72019824497/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSeparadorEAsDuasPresencas.lean) prova que, para $\Omega=(|00\rangle+|11\rangle)/\sqrt2$, a ação à esquerda $a\mapsto(a\otimes I)\Omega$ é injetiva e sobrejetiva. Logo, $a\Omega=0$ obriga $a=0$. O outro lado também separa. A afirmação se refere à álgebra de um lado, pois há operadores não nulos da álgebra completa que anulam o vetor. O operador de Tomita envia $a\Omega$ a $a^*\Omega$. Para Bell maximamente emaranhado, a restrição a um lado é tracial e a dinâmica modular correspondente é trivial. A existência do separador, por si só, não assegura um relógio que marque mudança.

[REAL] [A paridade no PR](https://github.com/rotolimiguel-iald/the_boundary/blob/054b4b45e907e652b199e9d8cd85b72019824497/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OGravitonEAParidade.lean) e [GravitonParity.lean](GravitonParity.lean) dão a mesma composição. Se $Q$ lê a igualdade e $S$ inverte os dois bits simultaneamente, o projetor do par é

$$G=Q\frac{I+S}{2}=|\Phi^+\rangle\langle\Phi^+|.$$

A igualdade aceita as duas combinações $|00\rangle\pm |11\rangle$. A inversão simultânea distingue a fase. Na convenção do PR, $Q=(I-\Pi)/2$. O espelho linear $S$ e a conjugação antilinear de Tomita $J$ têm papéis diferentes. A identificação de índices de H4 com o projetor do kernel está em `pr_identification`. Para todo $U$ de dois modos com $UU^*=I$, o transporte $U\otimes\bar U$ preserva o vetor de Bell. O lema `paired_modular_transport` aplica isso a `modPow`. A interpretação do gráviton como conjugação do leitor é [ONTO]. O objeto formal aqui é o projetor de Bell associado a `canonicalGravitonShadow.PG`.

## Quando a leitura governa o fluxo

[REAL] No primeiro nível de dois sítios da torre, escreva $p_i=P.w(i)$ para o peso de 0 no sítio $i$. O peso de 1 naquele sítio é $1-p_i$. Os sítios podem ser diferentes. A inscrição é a de $G$ na álgebra local da torre completada. A esperança para o nível conserva qualquer operador daquele nível e comuta com o fluxo. A leitura específica do par é

$$E_G(X)=GXG+(I-G)X(I-G).$$

[GravitonTower.lean](GravitonTower.lean) e [Commutation.lean](Commutation.lean) distinguem as duas esperanças. A coerência $00,11$ de $G$ adquire a fase

$$\frac12\exp\left(it\log\frac{p_0 p_1}{(1-p_0)(1-p_1)}\right).$$

Para os perfis de produto fiéis do kernel, as condições a seguir são equivalentes.

1. $p_0+p_1=1$.
2. Os registros $00$ e $11$ têm o mesmo peso modular.
3. O fluxo modular fixa o projetor inscrito na torre para todo $t$.
4. A leitura $E_G$ comuta com o fluxo sobre toda a álgebra local dos dois sítios.
5. $E_G$ preserva o estado desse nível para todo $X$.
6. A leitura preserva o valor de $|11\rangle\langle11|$.
7. O vetor $G\Omega_{\rm torre}$, entendido pela representação local, possui limite em norma quando o tempo modular vai a infinito.

[REAL] Por [Traversal.lean](Traversal.lean), um perfil com pesos $r,1-r$, onde $0<r<1$ e $r\ne1/2$, dá um exemplo com movimento genuíno. O projetor de $\Phi^+$ fica fixo e o projetor sobre $(|01\rangle+|10\rangle)/\sqrt2$ se move. A leitura e a conjugação modular comutam também se a observação ocorre durante qualquer número de passos dissipativos. O teorema de comutação usa o passo do PR com acoplamento não negativo. A convergência das duas presenças abaixo usa $0<\beta<1$.

## O observável e a travessia

[REAL] [StateDefect.lean](StateDefect.lean) calcula a diferença, com sinal. Para $T_\beta(X)=E_G(X)+(1-\beta)(X-E_G(X))$ e o estado $\omega_P$ dos dois sítios,

$$
\omega_P(T_\beta^n X)-\omega_P(X)
=\left[1-(1-\beta)^n\right]\frac{p_0+p_1-1}{2}\,(X_{11,11}-X_{00,00}).
$$

[DERIVED] Para $X=|11\rangle\langle11|$, o último fator vale um. Qualquer $n>0$ e $0<\beta<1$ dão um fator temporal estritamente positivo. Assim, o sinal da diferença lê diretamente o lado do desequilíbrio. Em $n=0$ a diferença se anula para todo perfil, sem poder de discriminação. O teste mede compatibilidade interna do modelo. Uma medição física dessa quantidade ainda exigiria um protocolo experimental próprio.

[REAL] [TwoClocks.lean](TwoClocks.lean) prova que, fora da imagem fixa, existe um primeiro passo em que todas as entradas estão a uma distância inferior a qualquer tolerância positiva escolhida. Nesse passo ainda há resíduo e a leitura é a mesma da origem. O limite exato é dissipativo. A órbita modular é isométrica e só admite limite em norma se já estiver fixa. Outro limite, o de aumentar o nível acessível da torre com tempo modular fixo, está em `expectation_limit_after_transport`.

[REAL] [Controles sintéticos](CONTROLES.json) com 33 matrizes por perfil e três perfis. Em $X=|11\rangle\langle11|$, a diferença para a leitura completa vale zero dentro da precisão numérica em $(1/3,2/3)$ e vale $-1/6$ ou $+1/6$ em $(1/3,1/3)$ e $(2/3,2/3)$, respectivamente. A tolerância relativa de 1% foi escolhida como exemplo para o fator do resíduo. O [programa](controls.py) calcula o acoplamento em execução a partir de ALPHA_FINE_CODATA_2018 e da raiz de e. O primeiro índice com fator abaixo de 1% foi 381. O anterior ainda tinha 1,00557% e este conservava 0,99347%. Nenhuma observação da natureza foi usada.

## Verificação e alcance

[REAL] Lean 4.31.0 verificou 43 enunciados novos em Gravity418 e a auditoria de axiomas abrangeu 309 declarações distintas incluindo as dependências examinadas. Nenhum sorryAx nas provas finais. As dependências lógicas ficaram contidas em propext, Classical.choice, Quot.sound. Houve 7 avisos de estilo de tática em GravitonParity. O PR tinha 29 commits e 27 caminhos alterados. Conferi os blobs das 18 fontes Lean do PR. Dezesseis corpos foram incorporados à verificação dos agregados, com imports adaptados. EspelhamentoNoKernel e OEcoEOPisoDosVazios ficaram fora desta recompilação local. Physics e NewPR foram reutilizados com fontes e objetos conferidos pelos recibos anteriores. A revisão conceitual independente examinou a condição de balanceamento. O aceite da candidata é da gerência.

[REAL] O [recibo](RECIBO.json) identifica fontes e compilações. A [consulta ao GitHub](PR6_FINAL.json) registra o CI. Para repetir controles e hashes, rode `C:/Python314/python.exe -X utf8 REPRODUZIR.py --verify-only` na pasta. Este modo foi executado. Sem a opção, o script recompila em diretório novo e requer o cache Lean local da casa. A recompilação conjunta desde Physics não foi repetida. O pacote não inclui o kernel completo.

[OPEN] Esta conta não produz uma TM2 que leia em prazo polinomial a razão de toda CNF. A igualdade modular, a certificação de um limiar e o custo de produzir o dado permanecem problemas distintos. Não houve alteração no PR, no programa canônico, no kernel, no selo ou no gate.
