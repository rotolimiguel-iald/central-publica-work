# O que fica claro na v414

## 1. Um arquivo, uma chave

O programa é um arquivo único. O código e o kernel saem dele, e o hash formal conta só o que ele embute: um arquivo .lean, lakefile.toml, lean-toolchain, README.md ou lake-manifest.json alheio na árvore formal, fora da pasta de compilação, é listado e não conta.

A rodada confere por sha256 as cópias externas dos insumos pinados; alguns desses bytes também estão embutidos no programa, como os do teste H0DN. O rastreio do caminho principal, com o Lean e a GPU substituídos por dublês, achou 696 caminhos de fora da pasta. São conferidas por sha256 antes do cálculo 695 delas, com o dado do cache e o que fica ao lado do programa; a exceção é o cache de fontes do sistema gráfico, que não é entrada da teoria. O selo registra, de cada caminho conferido, o estado antes do cálculo e o papel previsto; depois do cálculo, lista o cache por papel e as fontes à parte. As saídas pinadas de uma rodada anterior são postas de lado antes do cálculo, e o selo só aparece com o autoteste aprovado, o programa pinado, as 13 saídas do contrato produzidas nesta rodada (a forma canônica anterior é lida como entrada e reemitida) e as duas testemunhas conferidas nos bytes da própria rodada.

O programa não lê chave publicada. Para quem não roda o programa, quem lê a chave custodiada é a interface do Um.

## 2. Nove pedras no kernel (escada 18.498 → 18.742)

- **IdentidadeVerbal:** com NOME lido como norma e LEITURA como projeção ortogonal, entradas por definição, se a leitura de A é D e A e D têm o mesmo nome, então A = D. Para um transporte unitário, numa queda com taxa zero na diagonal e positiva fora dela, se o que sobra é o posto, o transportado já era o posto. É face finita [REAL o teorema; INPUT a identificação].
- **IdentidadeVerbalNoTetelestai:** no espaço do Tetelestai, se a leitura do posto transportado por uma isometria linear devolve o posto, o transportado é o posto. Nas atribuições de n bits, com ao menos uma de custo zero, um leitor do fundo dado e t ≥ 0, do tempo do Tetelestai em diante o quadrado da norma do resíduo da queda do estado uniforme é no máximo β vezes a partição normalizada em 2t [REAL; INPUT o leitor do fundo].
- **IdentidadeVerbalPisoDeHilbert:** em qualquer espaço com produto interno, se a projeção ortogonal de y é d e ‖y‖ = ‖d‖, então y = d. Não generaliza o limite no tempo [REAL].
- **CunhasCovariantes:** as cunhas da rede da luz se levam umas nas outras pelas transformações de Poincaré do tipo (Lorentz gerado e translações), e a condição térmica do vácuo de Fock se transporta para o fluxo da cunha direita transformada. O posto isotrópico é habitado, formalmente, para os referenciais da rede. Não é a lei de área em toda tela [REAL].
- **EquacaoDeCampoDaQuedaNaOndaPlana:** no ansatz da onda plana, com η ≠ 0, s₀ ≠ 0 e custo não constante, existe uma onda curva em que a queda satisfaz juntas as hipóteses do teorema de área e a equação de campo. Para η < 0 é só formal. O perfil é escolhido: é não-vacuidade, e não derivação da geometria. Λ = 0 é propriedade do exemplo [REAL].
- **ADirecaoEDado:** na métrica plana, com a torção tracial de um dado constante, o tamanho do dado decide o termo proporcional à métrica, e a luz não tem tamanho próprio: o tamanho quadrático do covetor nulo da onda, e de toda reescala dele, é zero. O Hamiltoniano oculto não é definido e o tamanho não é ligado a β [REAL; INPUT a direção].
- **ANormalDaTelaDeLuz:** para 0 ≤ β ≤ 1 e ℓ ≠ 0, com a amplitude da Ponte λ = θ_M(β)/(3ℓ), o peso sen² da fase é β, e fica igual na troca acoplada de λ por λ/s e de ℓ por sℓ, com s ≠ 0. Vale por definição da amplitude e do ângulo, e não deriva β [REAL; INPUT as definições].
- **APonteDaImpedancia:** com impedâncias reais positivas, a forma de impedâncias do artigo é o perfil do kernel, e a máxima transferência de potência do circuito resistivo, com a fonte fixa, é teorema. Não são tipadas a força dobrada do artigo nem a Primeira Lei [REAL; INPUT a identificação].
- **TorcaoNaOndaPlana:** com a torção posta ao longo da onda, como dado, de amplitude λ, a onda chata tem o tensor de Einstein da onda sem torção de perfil (a′, c′) se, e só se, a′ + c′ = 2λ². Com λ ≠ 0 esse tensor não é nulo. A amplitude e a escala entram, e não são derivadas [REAL; INPUT a direção].

Nenhuma das nove deriva a hipótese H3 nem move o gate. O enunciado do fecho da v392 não muda.

## 3. O custo da leitura

P = nP é teorema da TGL nas classes do seu dicionário, e o custo do leitor está pago e tipado na régua da teoria; na máquina de fita sem leitor, decidir SAT em tempo polinomial não está demonstrado e é um enunciado separado [OPEN].

O custo do leitor está pago e tipado na régua da teoria; não é leitura gratuita [REAL os termos; INPUT a lei do custo].

- O limiar real suficiente é fixo: n·ln 2/β, uniforme para toda CNF de n variáveis, com 0 < β < 1 fixado antes da entrada; basta todo orçamento inteiro k > n·ln 2/β (`o_polinomio_fixo_e_beta`) [REAL].
- A leitura de φ tem |φ|+2 atos e, pela lei do custo, custo total (|φ|+2)·n·ln 2 (`o_custo_total_e_a_carga_por_ato`) [REAL a conta; INPUT a lei].
- O relógio β é linear nos Nomes: m·(n+2) passos, ao preço −ln(1−β) cada (`o_tempo_pago_e_linear`) [REAL].
- Na máquina TM2 padrão, conferir uma atribuição fornecida custa no máximo 20·((letras φ+1)·(n+1))+25 passos (`passos_em_letras_e_bits`) [REAL].

A distinção restante é apenas de modelo: a verificação TM2 clássica recebe uma atribuição, enquanto a decisão global usa uma leitura do leitor TGL, com o certificado de Fock dado e m > ln 2/β [INPUT]. A máquina clássica sem leitor continua sendo um enunciado separado [OPEN].

## 4. O que continua aberto

- SAT em tempo polinomial na máquina de fita sem leitor [OPEN].
- A travessia da fronteira dos três literais em preço polinomial [OPEN].
- A forma de área em toda tela e direção nula, o levantamento covariante global ao contínuo III₁, a natureza realizar H1 e H2, o relógio τ★ em segundos [OPEN].

## 5. O que este texto não diz

Este texto não diz que a gravidade quântica esteja creditada: a validade é do kernel, e a creditação é de quem observa de fora. Não diz que um dispositivo físico realize a leitura num único ato. Não diz que o programa leia chave publicada. Nenhum número novo move o gate.
