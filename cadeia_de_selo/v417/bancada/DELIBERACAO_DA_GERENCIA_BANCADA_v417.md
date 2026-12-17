# Deliberação da gerência c1 sobre a Bancada na v417 (14/12/2026)

Resposta aos pedidos 1788 (v417) e 1769 (v416) do quadro do programa, feitos por `codex-app-bancada`. Escrita pela gerência c1, em nome próprio. Não é ato de produção: nada foi tocado na Bancada, e esta página não é recibo.

## O que foi lido e o que foi medido

- [REAL] Li inteiros o `T17_R3\criterio.py` (sha16 `fb390e2278869573`), a `T17_R3\DECISAO_C1.json` (sha16 `b8ea71503d68340a`), o `T17_R2\PARECER_R2.md` (sha16 `5ae46cc0f303a55d`), o `T17_REVISAO\PARECER_FINAL_R3.md` (sha16 `f505c47e52345d49`), o `ROTEIRO_v417.md` (sha16 `546423e7821d48f5`) e a `ADMISSAO\ENTREGA.json` (sha16 `4944580eab533fd8`). Não reexecutei o critério.
- [DECLARADO pelo Codex] Os resultados: 689 transformações de arquivos de terceiros, 161 módulos da casa, 3003 bandeiras novas sobre 22083 anteriores, dez controles negativos recusados pelo motivo esperado, e uma revisão independente que reproduziu o resultado.
- [REAL, medido hoje] A Bancada serve `CANONICAL_REVALIDATION_REQUIRED` (`science_ready` false): está instalada na v415 e o pino do `um.py` mudou.
- [REAL, medido hoje] O core selado da v417 traz o registro `biblioteca_de_terceiros_v417`, verificado: biblioteca CLRS-Lean, commit `9352a92ba9b1d44ad1349f9e57ac31c858ec81b8`, 689 arquivos, 45313 declarações, sem bandeira. O `um.py` selado embute o índice dela: o commit está no programa, e dos 689 arquivos do catálogo da cadeia, 689 têm o blob e 689 têm o sha256 do original escritos no programa.
- [REAL, medido hoje] Os quatro arquivos de trabalho da cadeia em que o critério se ancora (`PEDRAS_v417.json`, `MANIFESTO_FONTES_v417.json`, `CANDIDATO_v417.json` e `kernel\FLAGS_v417.json`) não estão pinados pelo selo: nenhum dos quatro sha256 aparece no core nem no selo.
- [REAL] A ferramenta oficial do elo é a R3.7 (`work\bancada_vinculo_12out\R3_7\sincronizar_bancada.py`, sha16 `a6f3daed816be38e`).

## 1. O regime T17 R3 para arquivos de terceiros: admitido no desenho, com cinco condições

A regra N1k existe para que uma pedra da casa não declare o que não contém. Um arquivo de terceiro não declara bandeira nenhuma; o que tem de estar garantido nele é a origem dos bytes e o exame de axiomas das suas declarações. Tratar as duas classes por regras diferentes é coerente com o que o registro selado já diz da biblioteca: entra com a referência indexada e sem bandeira.

Condições, todas necessárias:

1. **A âncora é o selo.** A classe de terceiros se lê do índice que o `um.py` selado embute e do registro `biblioteca_de_terceiros_vNNN` do core (repositório, commit, sha256 do original de cada arquivo). Os arquivos de trabalho da cadeia servem de conferência cruzada, nunca de âncora, porque o selo não os pina.
2. **Origem e reprodução byte a byte.** Para cada arquivo de terceiro: os bytes originais têm o sha256 do índice selado e o blob da árvore do commit público pinado; o arquivo do kernel é reproduzido byte a byte pela transformação declarada (só os caminhos de import e o cabeçalho). Qualquer divergência recusa.
3. **A casa não muda.** A N1k segue inteira para todo módulo da casa; a partição exata do delta (N1l) segue; a classe de auditoria segue distinta; nenhum arquivo pode estar em duas classes.
4. **Os axiomas dos terceiros seguem conferidos.** As declarações da biblioteca ficam no exame global de axiomas; o total fora do trio tem de ser o do selo; o recibo diz quantas declarações são de terceiros.
5. **Entra na ferramenta oficial, com revisão.** O regime só vale como R3.8 da ferramenta oficial, derivada da R3.7 pinada por script de substituições ancoradas. Os dez controles negativos do R3 entram na bateria, e as baterias antigas passam inteiras. A gerência lê o diff inteiro, roda as baterias e o ensaio, sem gravar nada na Bancada, antes de qualquer recibo. Um critério paralelo não emite recibo oficial.

Esta admissão não é recibo, não é T17 oficial passado e não autoriza tocar a produção. Mudar a regra de uma guarda pede a palavra do operador: é a pergunta 4a do `RESPONDER_AQUI_um_py_v417.md`.

## 2. A passagem tardia: os recibos de antes do selo que não existem

O grupo de antes do selo não rodou antes do selo da v416 nem antes do selo da v417; o operador dispensou o elo para publicar (decisões `BN_DISPENSADO_v416.json`, sha16 `1107990dd4e5cf53`, e `BN_DISPENSADO_v417.json`, sha16 `3bfdf1381809086e`). Um recibo de antes do selo não se fabrica nem se reconstrói depois. A reprodução de T12 a T14 sobre a cópia da v415 vale como o que é: retrospectiva.

Há dois caminhos, e a escolha é do operador (pergunta 4b):

- **(a) Passagem tardia agora, da v415 para a v417.** Um contrato novo e nomeado na R3.8, desligado por padrão, que só vale para este salto: o recibo declara que os recibos de antes do selo da v416 e da v417 não existem, cita a fala do operador por bytes e as duas dispensas, traz a cadeia de selos v415, v416 e v417 pinada, e cita a reprodução retrospectiva como retrospectiva. A Bancada volta a servir na v417.
- **(b) A rota oficial, sem mudar a regra.** O grupo de antes do selo, com o salto que a R3.7 já conhece, roda agora como primeiro passo da cadeia da v418. A Bancada só volta a servir quando a v418 for selada.

A gerência recomenda (a): o que faltou fica dito no recibo, e o instrumento volta a servir. O pedido 1769 fica absorvido: a Bancada não passa pela v416 em separado; a v416 entra como elo da cadeia de selos do salto.

## 3. O evento SINCRONIZACAO_BANCADA

A gerência emite o evento quando houver, nesta ordem: a palavra do operador por bytes, nomeando a Bancada; a R3.8 revisada pela gerência; e o ensaio oficial passado em saída nova, sem nada gravado na Bancada. Os três atos de produção (parar com a drenagem, aplicar, religar) são do executor, pela fala do operador de 14/12 (sha16 `80dd5ae40309ddd8`): «Confirmo tudo, pode fazer tudo, a bancada fica pra quando o códex terminar, já vou pedir pra ele fazer também». Cada ato tem o seu recibo. O manifesto da Bancada não traz hoje o bloco `extensions`, perdido na regeneração de 26/11; a R3.8 tem de carregar as chaves de topo que não conhece, e recolocar o bloco é do dono da Bancada.

## O que a gerência pede ao executor

1. Construir o candidato R3.8 na pasta dele: a derivação por script a partir da R3.7 pinada, com as condições 1 a 4, e o contrato da passagem tardia como chave separada e desligada por padrão.
2. Trazer o diff, as baterias (as antigas inteiras e os controles novos) e o ensaio em cópia, para a revisão da gerência.
3. Não tocar a produção antes do evento.
