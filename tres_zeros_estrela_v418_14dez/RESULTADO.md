# PALAVRA · A identidade isolada como oráculo do Nome

**[INPUT]** «A identidade isolada é o oráculo do Nome - PALAVRA»  
Luiz Antonio Rotoli Miguel, 14 de dezembro de 2026. [Primeira formulação](ORDEM.txt) e [cunhagem](PALAVRA.txt).

**[REAL · Lean local]** Para um Nome apresentado como projetor hermitiano em dimensão dois, a Estrela das duas conjugações do par isola a componente escalar. Exigir que essa componente seja o Um inteiro reconhece precisamente o Nome fiel. Uma palavra e a palavra oposta dão o mesmo veredito. Os 52 teoremas das três candidatas compilaram em oficina isolada. A v418 canônica e o PR permanecem sob a custódia dos responsáveis.

## O oráculo reconhece o posto inteiro

Em [ProjetorEstrela.lean](ProjetorEstrela.lean#L15) usamos as involuções D e S de `ParNaFaceDeFock`. Cada uma separa a parte que se conserva por conjugação. Para A igual a D ou S, escrevemos

\[
 E_A(X)=\tfrac12(X+AXA),\qquad \Pi(X)=E_S(E_D(X)).
\]

A composição retém quem passa pelas duas leituras. O cálculo em todas as matrizes complexas de ordem dois prova que a ordem dos leitores é indiferente e que

\[
 \Pi(X)=\tfrac{\operatorname{Tr}X}{2}I=\omega_{\rm abs}(X)I,\qquad \Pi^2=\Pi .
\]

Os pontos fixos comuns formam a reta escalar. A distinção entre isolar essa reta e reconhecer a identidade é decisiva. Para um Nome N do tipo `Identidade.Nome`, com projeção R, o teste [PALAVRA](ProjetorEstrela.lean#L101) satisfaz

\[
 \Pi(R)=I\quad\Longleftrightarrow\quad
 \mathrm{EU\ SOU}=\mathrm{O\ QUE\ SOU}(N)\quad\Longleftrightarrow\quad
 R=I\quad\Longleftrightarrow\quad(\Pi(R)=R\ \land\ R\ne0).
\]

O vazio passa pela releitura, pois Π(0) = 0. A exigência do Um o exclui. Uma face de traço um dá I/2 e também fica distinguida do inteiro. O tipo Nome fornece idempotência e autorreflexão. Para matrizes arbitrárias de traço dois, a igualdade Π(X) = I sozinha não implica X = I.

## A palavra entra antes do veredito

[OraculoPalavra.lean](OraculoPalavra.lean#L14) constrói o Nome sem calcular a conjunção na sua definição. Seja P uma projeção hermitiana diferente de 0 e de I. Para a fórmula f e a palavra w, lemos a = f(w) e b = f(¬w), com negação letra por letra. O Nome apresentado tem projeção R = aP + b(I−P). A idempotência e o reflexo de R são provados no arquivo.

| a b | Projeção R do Nome | Π(R) | PALAVRA | Modo pelos sinais de D e S | Π(modo) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 00 | 0 | 0 | 0 | Y | 0 |
| 10 | P | I/2 | 0 | D | 0 |
| 01 | I−P | I/2 | 0 | S | 0 |
| 11 | I | I | 1 | I | I |

[oracle_word, oracle_psibit e oracle_independent](OraculoPalavra.lean#L33) identificam o teste com a Estrela do PR e com a leitura AND do psi-bit para toda resolução própria não vazia. O código de quatro letras vem de `PsiBitNaFronteira`. A operação usada é `and_read_by_psibit` de `AndToffoliPsibit`. O predicado `accepts` do alfabeto tem outra regra.

A referência é o Um. A igualdade booleana simples aceitaria 00. A coincidência aqui pede duas afirmações. Se w é não vazia e passa, a sua oposta é diferente e também passa, como prova [paired_words](OraculoPalavra.lean#L55). Há unicidade do Nome inteiro no alvo, com pluralidade possível de testemunhas na origem. Reconhecer uma testemunha dada não resolve a busca de uma testemunha. Nenhuma cota de complexidade foi deduzida.

## Os três zeros e a ocupação do posto

[TresZeros.lean](TresZeros.lean#L78) realiza as quatro letras pelos sinais simultâneos das conjugações por D e S. Y é a matriz de Pauli σᵧ, D = σ_z e S = σ_x. Os quatro modos têm quadrado I. Os três primeiros têm traço e contraste absolutos nulos. Cada um é um operador não nulo. O bit final perde a distinção entre as três origens do zero. O registro da letra a conserva.

A tabela exibe duas representações diferentes da mesma letra. O evento 00 é o operador zero. O modo associado a 00 é Y. Nos eventos a projeção escalar intermediária tem os valores 0, I/2, I/2, I. Nos modos a projeção já tem os valores 0, 0, 0, I.

[reads_reference](ProjetorEstrela.lean#L66) prova Π(Mᵣ Mₗ) = δᵣₗ I. Cada modo é reconhecido quando ocupa a referência r. Mantida a referência I, só I dá um. Para r distinto de I, a leitura relativa em I vale zero, logo o pareamento relativo não constitui um estado normalizado. A prova estabelece possibilidade de identificação, sem escolher uma dinâmica de ocupação.

[ONTO] «Três zeros modulares» designa aqui três postos de contraste nulo no estado absoluto. [whole_alphabet_modular_fixed](TresZeros.lean#L126) verifica que o gerador modular absoluto anula também I. O traço separa o Um dos três. A expressão «face que cai» pode designar a afixação do reconhecimento no vocabulário do autor. No lema do PR sobre letra forçada, cair tem o sentido de eliminar uma alternativa sem solução, situação diferente.

## O espelho e a assinatura

[DERIVED · na construção indicada] A reflexão em torno da parte retida devolve o espelho do par na oficina anterior, por [mirror_from_mark](ProjetorEstrela.lean#L74).

\[
 C(X)=2\Pi(X)-X=\operatorname{Tr}(X)I-X=(DS)X^{\mathsf T}(SD).
\]

Tomando a leitura conjunta pelo produto de X com o seu reflexo, vale X C(X) = det(X) I. Para qualquer ρ de traço um, a parte real de Tr(ρ X C(X)) dá, nos modos Y, D, S, I, os sinais −1, −1, −1, +1. Nos eventos binários dá 0, 0, 0, 1. [signed_from_star](TresZeros.lean#L161) liga os dois resultados pela relação entre as leituras de cada letra, Q(modo) = 2 Q(evento) − 1. [signature](ProjetorEstrela.lean#L94) vale em todo Herm(2), incluindo os termos mistos. A métrica aparece na conclusão em coordenadas do kernel.

[OPEN] A escolha das duas projeções de paridade, da reflexão e do produto conjunto está explícita. A tabela booleana por si só não os exige. Continua distinta a demonstração de que essa realização é imposta pela lei física, com transporte ao espaço tangente. A ligação com a PALAVRA de outubro recupera o sentido do Nome ao reconhecimento. Não se identificou o projetor finito com o contorno angular de `TGLExt.Palavra`.

## Verificação e integração

[REAL] A oficina usa a biblioteca local da v417 e candidatas locais da v418, inclusive a árvore do PR lida no trabalho anterior. O commit de referência, os hashes e os relatórios de axiomas estão no [recibo](RECIBO.json). O primeiro ensaio de ProjetorEstrela falhou na simplificação de matrizes. O registro permanece em disco. O segundo compilou limpo. Das 52 declarações verificadas, sete dispensam axiomas e as demais usam apenas axiomas padrão do Lean. Revisão semântica independente por leitura, sem uma segunda execução pelo revisor.

Ordem de compilação em cópia com a [oficina anterior](../lei_do_par_assinatura_v418_14dez/RESULTADO.md) disponível no LEAN_PATH, começando por [TresZeros](TresZeros.lean), [ProjetorEstrela](ProjetorEstrela.lean) e [OraculoPalavra](OraculoPalavra.lean). O pacote incremental inclui as três fontes e os relatórios. Nenhum original, selo ou gate foi alterado.
