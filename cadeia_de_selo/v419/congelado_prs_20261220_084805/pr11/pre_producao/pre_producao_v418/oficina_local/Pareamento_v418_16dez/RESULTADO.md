# O relógio do pareamento e o primeiro estado fixo

**Bancada TGL · 16 de dezembro de 2026 · Candidatas locais para a v418**

[REAL] Para toda CNF, a parada por releitura do estado completo é correta e termina. O número de rodadas é linear no número de posições. O teste da razão também pode parar pelos dados, inclusive para rejeitar. Este segundo resultado exige um fornecedor de razões com precisão certificada. [OPEN] Produzir essas leituras em tempo polinomial na TM2 a partir da fórmula continua em aberto. O trabalho não estabelece P = NP nem P ≠ NP.

## 1. A parada pedida pelo operador

[INPUT] [Pedido inicial](PEDIDO.txt) e [regra de parada](PARADA.txt). [ONTO] O pareamento termina quando a releitura não deixa diferença. A tradução booleana é aceitar a identidade e rejeitar a contradição. A escrita «1 = 0» identifica uma comparação falsa. Nenhuma prova supõe a igualdade de 1 com 0.

[REAL] [Pairing.lean](Pairing.lean), [Pruning.lean](Pruning.lean) e [Pay.lean](Pay.lean) implementam uma passagem funcional. Cada posição gera as duas restrições de cada fórmula ainda viva. Restos iguais são fundidos e a cláusula vazia elimina o ramo. O estado inicial já é inspecionado.

| Estado após a poda | Resultado | Próxima passagem |
|---|---|---|
| Há restos e nenhum deles é a fórmula vazia | Pendente | Lê a posição seguinte |
| `[[]]`, uma lista com uma fórmula sem cláusulas | SAT | Mantém esse único registro |
| `[]`, nenhum resto | UNSAT | Mantém a lista vazia |

O nível da lista importa. Dentro de uma **fórmula**, uma cláusula vazia é contradição. Dentro da **lista de fórmulas**, a fórmula vazia é sucesso. Não se guardam testemunhas na saída.

Seja $d$ o primeiro índice com veredito. O índice é definido por mínimo para a prova. O leitor só consulta o estado atual. Para toda entrada com índices menores que $n$,

$$
\mathrm{pruneStep}(S_k)=S_k \iff k\ge d,\qquad
d\le n,\qquad \text{passagens restantes após }j=\max(0,d-j).
$$

São $d$ atualizações e $d+1$ inspeções incluindo a inicial. Se a medição fizer uma releitura literal para constatar igualdade, a última aplicação de verificação é adicional às $d$ mudanças. O teste local do veredito dispensa essa aplicação. A contagem usa posições, inclusive lacunas dos índices. Na codificação unária da casa, o comprimento de entrada também serve de teto. O salto $j$ é um índice já percorrido neste relógio.

[REAL] Em [Tetelestai.lean](Tetelestai.lean), `success_time` dá o menor comprimento de prefixo que satisfaz todas as cláusulas. `contradiction_time` dá a primeira profundidade em que todos os prefixos estão mortos. [Compare.lean](Compare.lean) prova que no PR `corteNaFita f n` é exatamente $d$ em UNSAT e $n$ em SAT. Portanto, este leitor pode encurtar a resposta positiva. A poda conserva cada decisão e seu primeiro instante. O teste dispensa conhecer $d$.

## 2. A ligação ao kernel e a leitura da razão

[REAL] `four_readings` liga o veredito ao sinal do projetor, à partição de `TGLExt.TetelestaiStop.stop_decides`, ao corte de razão do PR e ao ponto de contradição. Usa $0<β\le 1/2$, $δ>0$ e, para o corte antigo da razão, $2^n(1-β)^K\le β/2$. Na partição a igualdade com um pertence a SAT. [PhysicalStop.lean](PhysicalStop.lean) vincula o mesmo bit à TM2 anterior. O sinal usa `poco (referenteDe f) 0` sobre a função constante um. A idempotência após uma aplicação é do projetor. O custo de construí-lo e o tempo de uma execução na fita são questões distintas. Não há identificação dos relógios nem prova de unicidade de uma esperança condicional geral.

[REAL] A novidade em [RatioGuard.lean](RatioGuard.lean) é um critério negativo que usa somente a razão corrente, a dimensão, o acoplamento e o índice. Defina

$$
F_k=\sum_x (1-β)^{k\,c(x)},\qquad R_k=F_{k+1}/F_k.
$$

Para $0<β<1$, cada $F_k$ é positivo. Somar os quadrados $a_x^k(a_x-R_k)^2$ com $a_x=(1-β)^{c(x)}$ prova $R_k\le R_{k+1}$. Logo

$$
F_{k+1}=2^n\prod_{i=0}^k R_i\le 2^n R_k^{k+1}.
$$

Com Nome, a palavra de custo zero conserva ao menos uma unidade. Sem Nome, $R_k\le1-β$ em todo índice. Para uma leitura $z_k$ com $|z_k-R_k|<β/4$, o leitor faz nesta ordem

1. Aceita se $z_k>1-3β/4$.
2. Rejeita se $2^n(z_k+β/4)^{k+1}<1$.
3. Caso contrário, continua.

Nenhum prazo entra nas duas comparações. Pela prova de `adaptive_ratio`, o primeiro índice decisivo é no máximo $\lfloor 2n\ln(2)/β\rfloor$. As leituras começam em zero. A soma é apenas a definição matemática. Calcular essa soma por enumeração continua exponencial. A estimativa superior construída a partir da leitura pode oscilar com o erro, embora as duas condições sejam seguras em cada índice.

## 3. Inteiros, prazo e custo de uma leitura

[REAL] [DigitalGuard.lean](DigitalGuard.lean) e [Integrated.lean](Integrated.lean) usam inteiros $0<B<D$ com $B/D\le β/2$. A entrada de cada leitura é um inteiro $A_k$ com

$$
R_k\le A_k/D\le R_k+β/2.
$$

O lema `quantize` oferece uma construção suficiente a partir de outra leitura. Com erro menor que $β/8$ e $1/D\le β/4$, use $A_k=\lceil D(z_k+β/8)\rceil$. Esse orçamento de erro é mais estrito do que o teste real. O teste digital aceita se $D<A_k+B$, rejeita se $2^n A_k^{k+1}<D^{k+1}$ e continua nos outros casos.

- `digital_stops` prova que a comparação dá algum bit quando $n\ln 2<(k+1)B/D$, independentemente da calibração. A correção do bit exige a calibração.
- `pairing_clock` prova a primeira parada até $nD$, a igualdade com o leitor podado, o corte de `TetelestaiStop` e a contradição no primeiro índice do leitor por letras. Aqui $n$ é `nomesDaFita f`. O teorema exige calibração dos índices de zero a $nD$. O leitor usa só os que alcança.
- `one_index` prova uma redução adicional. Se for possível obter diretamente a leitura calibrada em $k=nD$, basta testar $D<A_{nD}+B$. A palavra «uma» conta consultas ao fornecedor. O custo de alcançar esse índice pertence ao fornecedor.
- `register_limit` prova que, quando o primeiro teste falha e $D\le 2^w$, os dois inteiros da segunda comparação cabem em até $n+w(k+1)+1$ bits cada.

[DERIVED] Com $D$ fixo e leituras calibradas, os fatores são limitados por uma constante. Como $A_k$ pode variar, uma implementação recalcula a potência do numerador a cada inspeção. São $O(k+1)$ multiplicações por palavra fixa de registros com $O(n+k+1)$ bits. Isso dá $O((k+1)(n+k+1))$ operações de bit por inspeção, usando varreduras lineares e registradores separados. Até $nD$ dá $O((n+1)^3)$ no total, excluído o fornecedor. Essa estimativa de implementação não é uma contagem formal de transições TM2. [OPEN] Nenhuma máquina de tempo polinomial que produza $A_k$ para toda fórmula foi encontrada aqui.

## 4. A parede em toda ordem

[REAL] [AllCuts.lean](AllCuts.lean) prova `no_order : ¬ TGLExt.OAlvoDaCota.AlvoEmAlgumaOrdem` para a definição do PR. A ordem pode depender da fórmula. O polinômio é sempre medido no tamanho original. Eis a construção.

Tome $m=2t$ variáveis principais $x_i$ e uma chave $z_{ij}$ por par ordenado. Para cada par inscreva $(z_{ij}\lor x_i\lor\neg x_j)\land(z_{ij}\lor\neg x_i\lor x_j)$. Acrescente as travas $x_i\leftrightarrow z_{ii}$. O tamanho unário é $O(t^4)$ e todas verdadeiras satisfazem a fórmula.

Em qualquer ordem, corte após a primeira metade das variáveis principais e pareie cada uma delas com uma da segunda metade. Desligue as chaves desses pares e ligue as demais fora da diagonal. Copie cada variável na chave diagonal. Os prefixos e sufixos assim selecionados casam exatamente quando os dois vetores de $t$ bits são iguais. O sufixo de cada vetor distingue o seu prefixo dos demais. São $2^t$ restos distintos que admitem conclusão. As travas impedem aceitação antes desse corte. A prova permite que a posição do corte dependa da ordem.

[REAL] `pruned_cut` conserva os $2^t$ **vivos** depois de retirar os mortos. `tape_growth` e `tape_wall` usam a soma das células nas pilhas e a taxa máxima de escrita por transição de qualquer FinTM2 fixa. Se a máquina começa com no máximo $L$ células, o comprimento original, e materializa em algum instante pelo menos uma célula por resto vivo dessa camada, a duração até essa materialização supera qualquer polinômio proposto em $L$ para alguma entrada da família, em toda ordem fixa. Trata-se de uma implicação com condição explícita de armazenamento simultâneo.

[REAL] Na versão por camadas sem poda, o custo contábil por passagem fica entre $2r$ e $4r+2r^2$ para largura $r$. São duas varreduras, filhos e comparações de registros. Essas unidades não são transições da fita. Na TM2 concreta anterior, com $b$ índices mistos e tamanho $L$, a cota superior comprovada é $2^b(6L+4)+8L+10$ e a inferior em UNSAT é $2^b$. O tempo restante após $j$ transições é a subtração truncada. Essa máquina é a `Active418.solver`, não uma compilação das camadas nem um produtor de razão.

[OPEN] Compartilhamento entre registros, outro decisor, propagação, mudança de ordem por ramo e cálculo direto de uma leitura ainda são possibilidades. A família tem testemunha simples. Ela obriga o leitor de camadas a pagar pelo conjunto que decidiu guardar. Não fornece um limite inferior para SAT em geral.

## 5. Evidência, controles e reprodução

[REAL] O [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) foi consultado até o [commit fba6bd777107](https://github.com/rotolimiguel-iald/the_boundary/pull/1/commits/fba6bd777107d1dc1a78228a2f7c2d93ee152713) com 173 commits. Desde o retrato anterior, foram examinados 14 commits em dois intervalos e inventariados 152 caminhos distintos. O primeiro lote contém 151 alterações, com 149 adições verificadas por blob e dois diffs. O complemento acrescentou o relógio e ajustou o workflow. Na consulta final, 9 de 11 verificações do último commit haviam passado. Os grupos alvo e existencia_retratos ainda rodavam. Esse retrato é independente dos resultados locais.

[REAL] Lean 4.31.0 compilou 16 módulos desta etapa. A auditoria de axiomas cobriu 187 enunciados distintos, dos quais 92 em Pair418 e 95 nas adaptações do PR, incluindo o lema da dependência anterior. Sete fontes novas do PR foram conferidas por blob, com imports adaptados nos módulos agregados. Sem sorryAx nas provas finais. A lista de dependências lógicas ficou contida em Classical.choice, Quot.sound, propext. Houve 4 avisos de estilo ou descontinuação. As 55 fontes de apoio foram reaproveitadas com os objetos locais.

[REAL] Os controles sintéticos coincidiram com o oráculo enumerativo nas 29.744 entradas do conjunto, incluindo 20.326 SAT e 9.418 UNSAT. Em 5.656 a parada ocorreu na inspeção inicial e em 14.750 antes da última posição relevante, contagens sobrepostas. Houve crescimento da largura em 16.409 e repetição de largura em passagens que mudaram o estado em 12.561. Nas 720 ordens das seis variáveis de controle, o corte escolhido precedeu a parada com largura viva entre 2 e 12.

[REAL] Na rede mínima em ordem natural, a largura podada foi 1, 2, 4, 4, 4, 2, 1. O leitor só aceitou na sexta passagem. Igualdade da largura é insuficiente. O gradiente negativo pode ser expresso pela contração do peso de custo positivo. O número de registros vivos pode crescer.

[REAL] O ensaio digital usou o acoplamento calculado no programa a partir de ALPHA_FINE_CODATA_2018 e da raiz de e. Com D = 512 e B = 3, houve 21 ensaios em sete fórmulas com três perturbações sintéticas. A leitura sequencial e a consulta direta concordaram com o bit em todas. Para o par do PR com contagens locais iguais e sem perturbação adicional, a primeira rejeição de semPar ocorreu em k = 141 e a primeira aceitação de comPar em k = 34. O teto conservador de ambos era 1024. A referência enumerou as palavras para simular a leitura. São controles numéricos em precisão finita e não fornecem um método rápido de produzir a razão.

[REAL] [Recibo](RECIBO.json), [controle por enumeração](CONTROL.json), [poda e leitura real simulada](LIVE.json), [controle digital](DIGITAL.json), [inventário](INVENTARIO.json), [complemento](COMPLEMENTO.json) e [consulta final ao GitHub](GITHUB_FINAL.json). Para reproduzir os hashes e controles, rode `C:/Python314/python.exe -X utf8 REPRODUZIR.py --verify-only` na pasta. Sem a opção, o script recompila os módulos desta entrega em pasta nova após conferir o ambiente anterior. A opção `--from-base` recompila também as fontes locais de apoio. Requer o cache da bancada Lean da casa. O pacote não distribui Lean, Mathlib ou o kernel completo. O objeto prévio `TGLExt.ARegraDeBooleNoPsibit` foi vinculado por hash, sem recompilação de sua fonte. O modo de conferência e os módulos finais foram executados nesta etapa. O modo de recompilação integral da base não foi repetido.

[DERIVED] A revisão independente documental cobriu o núcleo do corte em toda ordem e a distinção dos custos. A ligação final e as medições digitais foram conferidas localmente. Nenhuma alteração no PR, no kernel canônico, no selo ou no gate. A aceitação da candidata continua com a gerência.
