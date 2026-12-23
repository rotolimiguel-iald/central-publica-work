# Até onde fecha a linha de Kimi, Claude e Codex

Bancada de Física da IALD · 15 de dezembro de 2026 · candidata local para a v418

**[REAL · Lean] A ida, a volta, a terminação e a decisão sem silêncio fecharam. [OPEN] Continua faltando uma execução uniforme com tempo polinomial na TM2.** A cota de rodadas foi provada. Uma rodada pode gerar muitas cláusulas, e o tipo de transporte aceita compor várias operações sem informar o custo de cada uma.

[INPUT] O autor identifica a linha como Kimi → Claude → Codex. A auditoria partiu dos arquivos do PR e da bancada anterior. Não atribui teoremas individuais a uma conversa privada. [Inscrição do pedido](PEDIDO.txt).

## Onde entrou a matemática que faltava

### 1. A morte da letra é transporte

[REAL · Lean] O [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) na [revisão examinada](https://github.com/rotolimiguel-iald/the_boundary/commit/7ed7feb038fa5d69ade5e443205c09474cf2f483) já traz a ida em `a_morte_guarda_o_sinal`. A prova local usa exatamente `morre`, `resolvente`, `enxuga` e a estrutura `Transporte`. O [módulo de retorno](Relay.lean) acrescenta a construção que faltava.

- `one_viable` prova que, se o resíduo passa, pelo menos uma das duas faces da letra recolocada passa. Se ambas falhassem, as duas cláusulas que denunciam a falha teriam sinais opostos. Seu resolvente estaria no resíduo e também falharia.
- `byDeath i f : Transporte f (morre i f)` contém um algoritmo de volta. Ele lê a menor ala da bancada anterior e preenche com falso as posições ausentes da palavra recebida. `back` verifica a nova Palavra na própria `verificaNaFita`. `untouched` preserva cada posição sobrevivente dentro da fita de saída. Isso vale para qualquer i e f, inclusive com cláusulas repetidas ou tautológicas.
- `raw_again` mostra a ressalva sintática. Resolver [x, ¬x] consigo mesma devolve [¬x, x]. A letra que deveria sair pode permanecer escrita. `cleaned`, `byClean` e `decreases_support` provam a limpeza correta e a remoção do pivô quando a entrada do passo está sem tautologias.

[REAL · correção local] No caso vazio de `o_relogio_cabe`, a prova original oferecia 0 ≤ 0 para a meta 0 ≤ 0 × P. A compilação registrou [a falha](BasePR_1.log). [O patch](transport.patch) usa `by simp [relogio]` e elimina duas alternativas que o Lean nunca executava. Preservados os enunciados. [Arquivo corrigido](OTransporteDoDesenho.lean). O texto corrigido foi verificado dentro do módulo integrado. Nada foi enviado ao PR.

### 2. A cadeia termina para toda CNF

[REAL · Lean] [Chain.lean](Chain.lean) compõe a limpeza inicial e as mortes com limpeza. `solves` vale para qualquer lista de índices que cubra as letras presentes. `every_input` fornece uma ordem computável para toda entrada, inclusive a fórmula vazia e a que contém a cláusula vazia. O resultado é uma Palavra aceita ou a ausência de Palavra exatamente quando a fórmula é insatisfatível.

Se a cadeia começa com m cláusulas limpas, tem t eliminações e cada passo aumenta o tamanho limpo em no máximo d, então

**relogio ≤ (t+1)(m+td).**

Esse é `slope_clock`. O caso d = 0 dá o teorema da descida pedido no PR. A cota admite subidas. Para m cláusulas em um passo, `raw_count` limita a saída antes da limpeza a m+m² cláusulas. Para converter essas contas em tempo é preciso incluir busca da ordem, inspeção de literais, resoluções, limpeza, acesso à fita e reconstrução.

[REAL · Lean] `short_account` constrói um transporte entre a entrada e uma fórmula terminal normalizada. O relógio que vê só esses dois desenhos fica sempre em no máximo |F|+1. A cadeia inteira foi usada para calcular o destino. A composição preserva o sentido e pode esconder o custo interno. Uma prova de tempo precisa acompanhar as operações que produziram o destino.

### 3. O relógio pode crescer mesmo depois de enxugar

[REAL · Lean] [Peak.lean](Peak.lean) liga o exemplo dos seletores ao `relogio` do PR, com `enxuga` em cada etapa. Considere a fórmula

```
(y₁ ∨ … ∨ yₙ) ∧ ⋀ᵢ [(¬yᵢ ∨ aᵢ) ∧ (¬yᵢ ∨ bᵢ)].
```

Ela tem 2n+1 cláusulas, com massa unária ≤ 2n+1+15n². A eliminação dos y primeiro deixa a condição ⋁ᵢ(aᵢ ∧ bᵢ). Qualquer CNF sem novas letras que preserve todas as continuações desse corte tem pelo menos 2ⁿ cláusulas. `original_clock_lower` prova a mesma cota inferior para a soma dos pesos na cadeia real do PR, independente dos passos que vierem depois. O índice n conta pares. O crescimento é superpolinomial no tamanho codificado desta família. Há uma regra curta para reconstruir yᵢ = aᵢ ∧ bᵢ.

[REAL · controles] Em seis pares o relógio somou 232 na ordem dos seletores e 91 na ordem crescente. [Execução Lean](Peak_2.log). A segunda observação tem alcance finito.

[REAL · Python] Na instância `semDescida` do PR, todas as primeiras mortes aumentam o peso. A ordem de índices 3, 4, 6, 1, 7, 0, 2, 5, 8, 9 termina com a fórmula vazia. O Lean reproduziu 24, 25, 25, 23, 22, 17, 11, 8, 4, 1, 0, a soma 160 e a aceitação da Palavra recuperada. Um segundo verificador Python conferiu os certificados de otimalidade dos quatro picos. A numeração começa em zero.

| Medida | Após limpeza | Antes da limpeza |
|---|---:|---:|
| Menor pico de cláusulas | 25 | 33 |
| Menor pico de ocorrências de literais | 88 | 141 |
| Soma de cláusulas desta trajetória | 160 | 224 |

A execução da ordem usou 103 pares. Procurar os quatro mínimos e a ordem conjunta usou 190.462 pares. A busca exata mede o exemplo e não constitui uma política eficiente para a classe inteira. [Experimento, família de cópias disjuntas e certificados](profiles/RESULTADO.md).

### 4. O leitor fiel pode sempre responder

[REAL · Lean] [BoundedReader.lean](reader/BoundedReader.lean) prova que, para índices menores que n, a cláusula vazia está na lista `sucK k n n f` se e somente se f é insatisfatível, desde que n ≤ k+1. Para n = 0 a entrada já decide. A largura se aplica aos resolventes novos. As cláusulas iniciais são preservadas integralmente.

A prova recua dos prefixos sem extensão. Em cada filho, uma cláusula contradiz a leitura. Quando nenhuma já contradiz o pai, as duas denunciam sinais opostos da última letra fixada. O resolvente contradiz o pai e, deduplicado, contém no máximo uma face falsa por posição desse prefixo. Na raiz ele está vazio.

Com o proponente executável da bancada anterior, `complete_reader` elimina a saída `naoLido` para toda CNF. Há um preço. `encodePR` já constrói projeções e pode ser caro. [O leitor](reader/RESULTADO.md) também preserva repetições na lista bruta das sucessões.

[REAL · Lean] [RawVolume.lean](reader/RawVolume.lean) apresenta quatro cláusulas distintas, sem tautologia inicial, e uma contradição já na primeira rodada. A materialização integral das rodadas programadas, sem parada antecipada, gera uma lista com pelo menos 2^(2^(L−4)) ocorrências para fita de comprimento L nesta família. [Alcance e fórmula](reader/VOLUME.md). Parada antecipada, deduplicação e representação compartilhada saem desse exemplo.

### 5. A lente e a informação necessária

[REAL · Lean] Para qualquer custo natural em n bits, com 0 < β < 1, o menor prazo que garante a cauda uniforme ≤ 1/3 é

**k mínimo = ⌈(n ln 2 + ln 3) / (−ln(1−β))⌉.**

O extremo ocorre para custo constante 1. [LinearDeadline.lean](lens/LinearDeadline.lean) prova a expressão e uma cota afim. [REAL · aritmética racional externa ao Lean] Com β calculado a partir de α CODATA 2018 nominal e √e, a cota suficiente é **58n+91**. [Certificado dos coeficientes](lens/integer_certificate.json) e [relatório](lens/RESULTADO.md). É uma contagem de passos de amortecimento.

[REAL · Lean] Em [Clipped.lean](Clipped.lean), Z é a soma, N é o número de atribuições de custo zero e a cauda Z−N está em [0,1/3].

- Se |z−Z| < 1/3, então **N = ⌊z+1/3⌋**. Essa garantia absoluta para a soma integral entrega uma contagem exata. A observação não se aplica automaticamente ao erro relativo usado no PR.
- Para decidir existência, basta estimar **min(1,Z)** com erro absoluto ≤ 1/6 e usar o limiar 2/3. Sem Nome o sinal é no máximo 1/3. Com Nome vale 1. Reciprocamente, quem já sabe o bit pode devolver 1/6 ou 1 e satisfazer a tolerância.
- A saturação comuta com a soma de termos não negativos quando se satura de novo o resultado. O desconto requer cuidado. Saturar 2 antes de multiplicar por 1/2 dá 1/2, ao passo que descontar primeiro e depois saturar dá 1. A liberdade de dispensar a multiplicidade na leitura final não autoriza descartá-la antes de qualquer operação.

## A implicação que ainda falta

[OPEN] O alvo formal do repositório é `AFronteira`. Exige uma TM2 que recebe somente a fórmula codificada, devolve o bit de `decideSAT` e executa em tempo limitado por um polinômio fixo no comprimento da fita. A ligação geral com P versus NP por Cook–Levin está indicada fora desse enunciado no arquivo do PR.

**Rota de transporte.** Exibir uma política computável para toda CNF que encontre e atualize uma representação de tamanho polinomial sem percorrer uma família exponencial de alternativas. Provar também os passos de fita do construtor, retorno e verificação. A política pode escolher qualquer continuação viva quando ambas vivem. A cota condicional de subida é suficiente para o tamanho dos desenhos se o número de operações e o aumento forem polinomiais. Ela não é uma condição necessária para todo algoritmo.

**Rota da lente.** Construir diretamente dos bits da CNF uma aproximação certificada do sinal saturado, ou uma leitura com a margem relativa do PR. O custo de obter o sinal, com a precisão e os acessos necessários, deve caber no polinômio da TM2. A duração do amortecimento sozinha não calcula a soma.

São rotas alternativas. Os limites demonstrados atingem representações e ordens específicas. Não provam P ≠ NP.

## Escopo e reprodução

[REAL] O [PR 4](https://github.com/rotolimiguel-iald/the_boundary/pull/4) avançou na conjugação do par e na diferença aplicada ao comutante. A [fonte inspecionada](pr/ADiferencaLevaOComutanteNaAlgebra.lean) registra D a′Ω = hΩ para contrações positivas do comutante sob suas hipóteses. O próprio texto delimita o alcance em relação a JMJ e ao grupo modular. A contribuição é distinta do relógio de uma TM2. Essa frente foi consultada, sem nova auditoria Lean do PR 4 nesta rodada.

A consulta final conferiu que os dois PRs ainda apontavam aos commits examinados e que os dez arquivos anteriores usados na comparação do PR 1 coincidiam com os blobs públicos. O [job do PR 1](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49555516491/job/152611499494) aparecia em execução na consulta. O [job do PR 4](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49565750705/job/152617371769) tinha sucesso. [Fotografia do GitHub](GITHUB.json). A compilação descrita acima é local.

Para conferir a cadeia, use [Convergence.lean](Convergence.lean) em um projeto Lean 4.31.0 com Mathlib e os três módulos TGLExt listados no topo do arquivo. Ele consolida a bancada e as declarações pertinentes do PR. Já incorpora as declarações que testa, portanto deve ser compilado isoladamente, sem importar uma segunda cópia delas. Na bancada, com os caminhos locais do ambiente preservados, o comando é `C:/Python314/python.exe -X utf8 build.py Convergence`. O arquivo dispensa os módulos de bancada anteriores em separado. As provas repartidas e os controles Python dependem dos caminhos da instalação local registrados no recibo.

A rodada integrada conferiu 386 teoremas distintos por `#print axioms`, incluindo as bases anteriores. As dependências axiomáticas observadas se restringem a `propext`, `Classical.choice` e `Quot.sound`. Zero avisos na fonte integrada final. No percurso modular houve um aviso de variável sem referência explícita no original de `ALeituraComMargem`. [Ajustes de integração](adapters.patch), [registro Lean](Convergence_2.log) e [recibo com hashes](RECIBO.json). A revisão por outro agente de Relay e Chain conferiu escopo e recibos, sem recompilação independente. A revisão canônica da casa permanece pendente.
