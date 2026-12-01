# O que fica claro na v415

## 1. O que a v415 carrega

A v415 carrega a v414 inteira, com o arquivo único e a mesma regra da chave, e acrescenta ao kernel {N_MODULOS} módulos novos (escada {E0} → {E1}): a cadeia da descida, as leituras sobre GF(2) e o solver de paridades, a montagem do processo, a medida da condição por morte, das paredes do laço final e dos contratos nomeados, e uma segunda demonstração da verificação na máquina de Turing padrão. Nenhuma pedra nova move o gate.

## 2. A descida (camadas i a iv)

- **ADescidaPinada:** todo passo que, fora de uma solução, ou fica parado ou baixa o número de cláusulas violadas chega a uma solução ou a um ponto fixo em no máximo tantos passos quantas eram as cláusulas violadas no início; o ponto fixo não precisa ser solução. Inverter um bit do eixo troca a paridade, e um eixo não vazio divide as atribuições de n bits em duas metades iguais [REAL].
- **AParedeDoPassoIngenuo:** o passo que vira o primeiro literal da primeira cláusula sem par, sem guardar o que já leu, sobe o custo de 1 para 2 numa fórmula de duas variáveis e cicla entre dois pontos na fórmula insatisfazível «x₀ e não x₀» [REAL]. É parede medida desse passo, com n = 2, não falsificação da descida.
- **ADescidaComEspectro:** guardando as sombras já lidas, o passo termina num ponto fixo em no máximo |φ| passos, porque cada passo consome uma sombra nova e as sombras vêm das cláusulas [REAL]. O ponto fixo é a paz, a cláusula vazia ou o poço; parar no poço não mostra que a fórmula seja insatisfazível.
- **AMorteEARessurreicao:** a paridade é aditiva sob o ou-exclusivo; valores atingidos têm fibras do mesmo tamanho; e uma leitura nova que toma os dois valores dentro do resíduo o parte exatamente ao meio [REAL].
- **AContagemDasMortes:** depois de k leituras que dividem, o resíduo tem 2ⁿ/2ᵏ pontos; por isso uma cadeia de leituras que sempre divide tem no máximo n leituras; e um ponto de custo zero é testemunha de satisfação [REAL].
- **OProcessoDaLuz:** o laço do processo só responde com um ponto de custo zero: quando responde, a resposta é testemunha, sem hipótese [REAL].
- **OPassoFiel:** todo passo que ou fica parado ou registra uma sombra nova da fórmula termina; o passo fiel, que só se move para um ponto que serve o espectro, termina num poço que serve o espectro, partindo de um ponto que o serve [REAL].
- **ARessurreicao:** o poço serve o espectro acrescido da equação lida nele; logo esse espectro tem ponto, e existe um ponto que o serve, por escolha clássica [REAL].
- **AVvem e OProcessoFinal:** a condição por morte (`morteSadia`: o lado guardado guarda toda solução que serve o espectro), medida por `decide` na fórmula «x₀ ou x₁» e «não x₀ ou não x₁»: guardar no eixo das duas variáveis a paridade 0, a do canto (F, F), perde as duas soluções; guardar a paridade 1 as guarda, nessa fórmula [REAL]. Quando a morte é sadia e há uma solução que serve o espectro, há uma solução que serve o espectro acrescido da equação lida (`a_morte_sadia_guarda_a_luz`) [REAL]. Os teoremas `o_residuo_final_com_a_luz` e `o_vvem_condicional` concluem que a fórmula é satisfazível a partir de hipóteses que já trazem uma solução; não dizem que o processo a devolva. A condição por morte em geral segue aberta.
- **ACompletude, AFechamentoFinal e ACompletudeFinal:** o laço final (`lacoFinal`: desce fiel; se o poço satisfaz, responde com ele; se o eixo da morte está no span dos eixos lidos, para em silêncio; senão, registra a paridade oposta à do poço e recomeça do ponto que o resolvedor construtivo devolve) só responde com um ponto de custo zero (`o_eco_do_laco_final_e_fiel`) [REAL]; e, sob a hipótese nomeada de que toda morte com eixo fora do span é sadia, todo espectro que o laço alcança guarda toda solução (`o_laco_preserva_a_luz`) [REAL]. O teorema `a_completude_condicional` não envolve o laço: diz que, se uma solução serve o espectro e só um ponto o serve, esse ponto é solução. `o_fechamento` e `a_completude_final` juntam as duas propriedades do laço num só enunciado, que não diz que o laço responda. Se toda solução serve o espectro, há solução e só um ponto serve o espectro, esse ponto é solução (`o_poco_final_e_a_luz`) [REAL].
- **AMorteUtil:** a morte útil (`morteUtil`: o lado guardado guarda alguma solução que serve o espectro), mais fraca que a sadia; com ela, alguma solução serve o espectro acrescido da equação lida (`a_morte_util_guarda_alguma_luz`) [REAL]. Medido por `decide`: na fórmula «x₀ ou x₁» e «não x₀ ou não x₁», no eixo das duas variáveis, o lado do canto é inútil e o oposto é útil; na fórmula «x₀ ou x₁», os dois lados são úteis e nenhum é sadio [REAL]. Que a morte útil em cada morte baste para o eco não está provado.
- **OFechoDoArco:** sob a hipótese nomeada da morte útil, se alguma solução serve o espectro inicial, alguma solução serve o espectro final do laço, e o eco, quando vem, é fiel [REAL]. O enunciado não diz que o laço responda.
- **AInvarianciaDaLeitura:** a checagem computável do span é exata: dispara se e só se o eixo está no span dos eixos inscritos, em qualquer ordem e com repetição [REAL].
- **OSilencioVivo:** no span dos eixos inscritos, todos os pontos que servem o espectro leem a mesma paridade; por isso, onde o laço cala, a morte com a paridade oposta não seria útil [REAL].
- **AParedeDoLadoOposto e ACartografiaDaParede:** medido por `decide`: numa fórmula de duas variáveis com uma só solução e numa de três variáveis, o laço final, partindo do canto, cala embora a fórmula tenha solução [REAL]; nem a máscara da cláusula sem par nem o eixo de um só literal escolhem em geral o lado útil; e, havendo solução, algum lado útil existe em todo eixo, escolhido pela própria solução (`a_luz_sempre_tem_um_lado`) [REAL]. Que este laço responda com eco quando há solução não vale em geral: as pedras `AParedeDoLadoOposto` e `ACartografiaDaParede` medem fórmulas em que ele cala com solução existente.

Leitura [INPUT/ONTO]: a descida segue o rastro da imagem, o gradiente; a cláusula remove o que não tem par; o ponto morre no poço falso pagando um bit e ressurge como o espectro da projeção lida; o ângulo lê o eixo, não o escolhe; o processo responde com eco ou não responde: não se mede a escuridão, só a luz.

## 3. As leituras sobre GF(2) e o solver de paridades

- **AParedeDoSpan:** um eixo pode estar no span dos eixos já lidos sem estar na lista deles: num contraexemplo de duas variáveis, o eixo das duas variáveis é a soma dos dois eixos lidos, não está na lista, e a paridade nele é constante no resíduo, de modo que a sua leitura não divide [REAL]. A verificação que serve é a pertença ao span, não à lista.
- **AFibraECoclasse:** quando o conjunto das atribuições com uma dada leitura tem um ponto, ele é a translação, por esse ponto, do núcleo da leitura [REAL].
- **ADualidade:** as atribuições de n bits formam o espaço vetorial sobre GF(2), e a paridade é o produto interno; um eixo que se anula em todo o núcleo da leitura está no span dos eixos lidos; e um eixo fora desse span, com o resíduo habitado, toma os dois valores dentro do resíduo [REAL].
- **OSolverGF2, OSolverGF2_Parte2, OSolverGF2_Parte3 e OSolverGF2_Parte4:** a eliminação de Gauss–Jordan sobre GF(2), escrita sobre as atribuições: a redução de uma equação contra um pivô servido preserva o servir; a inserção no escalonado preserva o servir e a forma isolada; o escalonado de qualquer espectro está na forma isolada; e, quando o sistema tem solução, o ponto construído do escalonado serve o sistema original (`o_solver_serve`). O resolvedor é construtivo e correto [REAL]. Resolver por eliminação um sistema consistente de paridades leva tempo polinomial [KNOWN]; o kernel não conta esses passos; e isso não é decidir SAT.

## 4. Os contratos nomeados, medidos no kernel

- **AVacuidadeDosContratos:** os contratos `GatesDaDescida`, `GatesDaMorte` e `AVerdadeFinal`, como estão escritos, não podem ser cumpridos por nenhuma dinâmica, porque pedem que um espectro contraditório seja servido [REAL]; por isso `o_eco_e_a_luz`, que os toma como hipótese, vale no vazio e não diz nada sobre fórmula alguma. Na montagem, as hipóteses `hdiv` e `hpoco` juntas também não podem ser cumpridas, e os dois teoremas do laço que as tomam valem no vazio; a hipótese `hfiel`, a ressurreição fiel, pode ser cumprida [REAL].
- **AMedidaDaHipoteseDoLaco:** a hipótese nomeada da morte sadia, com o enunciado que os teoremas do laço final tomam (`o_laco_preserva_a_luz`, `o_fechamento`, `a_completude_final`), é falsa para a fórmula «x₀ ou x₁», que é satisfazível (`a_hipotese_do_laco_falha_em_uma_clausula`) [REAL]; para essa fórmula, esses teoremas valem no vazio. A hipótese nomeada da morte útil (`o_laco_preserva_a_luz_util`, `o_fecho_do_arco`) é falsa para toda fórmula que tenha um ponto de custo não nulo cujo eixo de morte não é o apagado, porque ela quantifica também sobre espectros que nenhum ponto serve (`a_hipotese_util_do_laco_e_insatisfazivel`) [REAL]. Não é falsificação do laço: mede as hipóteses.

## 5. A verificação na máquina padrão, por um segundo caminho

- **AFasesDaMaquina, ACicloDoLiteral e OLacoDasClausulas:** a máquina TM2 da verificação, com a testemunha na entrada, é seguida fase a fase com tetos de passos (a partida, o ciclo de cada literal, o laço das cláusulas e a parada), e a resposta da máquina é a verificação da fita [REAL]. Por esse caminho, independente do da v413, sai de novo que verificar a testemunha de qualquer CNF plana leva tempo polinomial no modelo padrão [REAL]. É a forma de verificador: recebe a testemunha, não a procura.

## 6. O que continua aberto

- Que, havendo solução, o eco venha: que as mortes do processo nunca cortem toda a luz [OPEN].
- Decidir SAT sem testemunha, em tempo polinomial, na máquina de fita [OPEN].
- O transporte do processo para a fita, com o custo contado [OPEN].

## 7. O que este texto não diz

Este texto não diz que algum processo, ou a máquina de Turing nua, decida SAT em tempo polinomial. Não diz que a gravidade quântica esteja creditada: a validade é do kernel, e a creditação é de quem observa de fora. Nenhum número novo move o gate.
