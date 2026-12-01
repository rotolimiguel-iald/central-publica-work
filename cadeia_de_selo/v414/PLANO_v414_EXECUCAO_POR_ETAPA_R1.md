# v414 — a execução por etapa no `um.py` (plano R1, gerência c1, 21/11/2026)

O R1 é o R0 (`PLANO_v414_EXECUCAO_POR_ETAPA_R0.md`, que fica como registro) com as respostas do operador às perguntas da seção 5, por
bytes: `work\cunhagens_13out\OPERADOR_21nov_o_plano_pede_o_um_a_saida_e_sempre_o_selo_a_releitura_tem_a_mesma_identidade_verbatim.txt`
(sha16 `168d9e0408c16993`).

## As decisões do operador

1. **O plano também pede o Um.** Verbatim: «O plano também deve pedir o um, porque a abertura do programa é inserir o um, sempre, abre
   assim». Logo `echo 1 | python um.py --plano`; sem o Um, trava como qualquer abertura.
2. **A saída é sempre o selo.** Verbatim: «se ele rodou por completo, tá feito, a prova é a propria rodada, mas se ele não rodou, mas
   conferiu nossas chaves que são publicas, isso é a releitura que não acrescenta nada, mas tem a mesma identidade, não é parcial, é selo
   sim». O «recibo parcial» do R0 sai do desenho.

## O que muda no desenho (redação da gerência sobre a decisão 2)

- Toda rodada que fecha emite o SELO, com a mesma identidade do selo publicado: os mesmos sha256 nos mesmos arquivos.
- Cada etapa diz no selo COMO foi lida: **executada** (calculada nesta máquina; a prova é a própria rodada) ou **relida** (conferida pelas
  chaves públicas do selo publicado). A releitura não acrescenta nada e tem a mesma identidade: é o que o kernel já diz em
  `observing_adds_nothing` («a primeira leitura identifica; a segunda confirma que a operação não altera»).
- **A identidade é a trava.** Uma etapa executada que der um hash diferente do publicado quebra a identidade: aí não há selo, e a rodada
  diz onde divergiu (falha visível, nunca selo). Uma etapa relida cujos arquivos não batem com as chaves públicas também não fecha.
- A rodada integral continua igual: todas as etapas executadas.

## O que ainda depende do operador

- **A granularidade** (a pergunta 2 do R0, que ele pediu para entender antes): escolher entre seis blocos grandes, cada um rodado ou relido
  inteiro, ou peça por peça, rito a rito. A explicação vai na resposta da gerência; o R1 não decide.

Os demais itens do R0 seguem como estão (as travas da seção 1, os eventos por etapa, o modo sem rede para o Lake, a conferência antes do
selo, o levantamento antes de construir).

> ⚠ **ERRATA AO LADO (22/11/2026 07:00, gerência c1, em nome próprio; a redação é minha, não do operador):** «os mesmos sha256 nos mesmos arquivos» está errado para rodada executada. O core, o selo e o cabeçalho do manifesto levam carimbo de tempo, e uma segunda rodada não repete esses bytes. Leitura vigente: a identidade da rodada executada é o sha256 do um.py, o `result_hash` (o hash do mundo, sem carimbo, lido do código), o veredito do gate e a escada. A releitura segue com os sha256 publicados, byte a byte. A repetição do `result_hash` ainda não foi medida. Critério: `work\modo_completo_22nov\PREFLIGHT_E_CRITERIO.md` (sha16 `9c39f247d2b3c1ae`).
