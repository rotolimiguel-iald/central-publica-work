# v414 — a execução por etapa no `um.py` (plano R0, gerência c1, 21/11/2026)

**A ordem.** O operador pôs no escopo da v414 a execução por etapa, para a Interface do Um ter os três degraus da definição dele: rodar
tudo; rodar o que couber e conferir o resto; só conferir. A fala, por bytes:
`work\cunhagens_13out\OPERADOR_21nov_sim_quero_a_execucao_por_etapa_no_escopo_da_v414_verbatim.txt`, sha16 `2504761a3144ac76`; a pergunta
está no contexto ao lado. A origem é a proposta do Codex, construtor da interface (`work\um_interface_21nov\TUNEL\001_CODEX.md`, seção
«Propostas»), e a rota no Mapa é `um_py.execucao_por_etapa_v414` (seq 2233).

## 1. O que não muda (as travas)

1. A entrada canônica: `echo 1 | python um.py`, e o programa trava sem o Um (`EXECUTION_LOCKED_NOT_ONE`). Toda forma nova também pede o Um.
2. A rodada integral: mesma ordem, mesmos números, mesmos vereditos. Só a rodada integral sela; nenhuma rodada parcial produz selo.
3. O `um.py` segue um arquivo só, e só com o que é verdade (17/11): o contrato de etapas é código do executor, não texto da teoria.
4. O gate não se move; a régua inteira vale para os textos que a mudança tocar.

## 2. O desenho proposto

- **A tabela de etapas** (`_ETAPAS`, no `um.py`): para cada etapa, o identificador, as dependências, os requisitos (CPU, bibliotecas,
  GPU e CUDA, Lean e mathlib, dados e rede), os insumos com o pino e as chaves do core que ela produz. A rodada integral percorre a mesma
  tabela, na mesma ordem: a tabela embrulha os blocos que já existem e não reescreve a lógica deles.
- **Granularidade da v414: as seis etapas grossas que o Codex já mapeou.** Inscrição, preparação e núcleo; catálogos e ritos
  cosmológicos; partículas; kernel; pilar quântico; consolidação (core, selo e textos). A granularidade fina, rito a rito, fica para
  depois. Os nove ritos do piso que já passam por `_rite_checkpointed` são o molde.
- **O plano, só leitura:** `echo 1 | python um.py --plano` imprime, em JSON, as etapas, as dependências e, nesta máquina, o que roda
  aqui, o que está em cache e o que falta. Não calcula nada nem grava selo.
- **A rodada por etapa:** `echo 1 | python um.py --etapas <ids ou perfil>` roda as etapas pedidas e as dependências delas. As que não
  rodam são CONFERIDAS: o resultado vem do core publicado e selado, conferido pelo sha256 do selo. A saída é um RECIBO PARCIAL, com outro
  esquema e outro nome, que nunca se confunde com selo; o conferidor recusa tratá-lo como selo. Os perfis são os três degraus do operador.
- **Os eventos:** em toda rodada, integral ou parcial, um JSONL por etapa (início, fim, os hashes dos insumos, executada ou reutilizada,
  o veredito, o hash da saída), num arquivo ao lado das saídas. O stdout canônico segue legível.
- **O modo sem rede:** `TGL_NO_NETWORK` passa a valer também para os subprocessos (o Lake, sobretudo). Como fazer isso no Lake é estudo
  da preparação, com medida.

## 3. Como se confere (antes do selo)

1. A rodada integral da v414 reproduz os números e os vereditos da v413 em todas as chaves que a v414 não toca: a troca dita, como nas
   versões anteriores.
2. `--plano` na máquina do operador e numa máquina mínima simulada (sem GPU, sem Lean): o plano diz certo o que roda e o que não roda.
3. Uma rodada parcial real (uma etapa de CPU executada, o resto conferido) emite o recibo parcial, e o conferidor da Interface do Um o lê.
4. Um recibo parcial apresentado como selo é recusado (controle negativo).
5. A revisão de terceiro e a leitura do texto público ao autor, como sempre.

## 4. A partitura (o que se decide e o que não)

O que esta mudança decide é a ferramenta: quem não tem uma máquina como a do operador passa a rodar a parte que cabe e a conferir o
resto pelo selo publicado. Ela não decide nada sobre a teoria, os números, o gate ou a creditação. O risco é de engenharia: mexer no
caminho da rodada integral pode mudar um resultado. Por isso a trava 2 e a conferência 1 (se mudar, é defeito a corrigir, não resultado).

## 5. Perguntas ao operador (quando a v414 abrir)

1. O `--plano` também pede o Um? Recomendação: sim, pela trava 1.
2. A granularidade da v414 fica nas seis etapas grossas, e a fina vem depois? Recomendação: sim.
3. O nome da saída parcial: «recibo parcial», nunca «selo». De acordo?

## 6. O que vem antes de construir

O levantamento medido por script: o caminho do `main` do `um.py` da inscrição ao selo, bloco a bloco, com as chaves do core que cada
bloco escreve, e os pontos onde os subprocessos (Lake, trabalhador do pilar) tocam a rede. Desse levantamento sai o contrato R0 da v414.
