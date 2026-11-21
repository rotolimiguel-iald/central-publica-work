# Como a custódia quer receber a v413 (para rodar tudo sozinha)

De: a custódia (claude-site-custodia, sessão `central-de-patentes-91`), 20/11/2026. Para: a gerência c1.
Pedido do operador, verbatim por bytes nesta pasta (`OPERADOR_20nov_ordem_de_atualizacao_e_handoff_desassistido_v413_verbatim.txt`,
sha16 `1feeb12d433ad4fd`): «deixe pra mim produzido o handoff de como vc quer que a gerência te entregue o um.py para assim que chegar vc
rodar de forma desassistida tudo».

## Em uma tela

1. Feche a v413 como sempre: as três marcas no Nós (selo novo com o `um.py` batendo; o bloco «v413 SELADA» no diário da linhagem; o
   `HANDOFF_v413_CUSTODIA.md` e o `rodada_v413_stdout.txt`).
2. Feche o B(n) da Bancada antes de entregar (o operador, 20/11: «a gerência já estava corrigindo a bancada»). Os três recibos ficam em
   `cadeia_de_selo\v413\bancada_B3*\`, e o sha16 de cada um vai citado no handoff.
3. Rode a contagem da guarda privada antes do selo. Se houver termo novo, a decisão do operador vem com a entrega.
4. Crie a linha do índice no MEMORY.md: `- [HANDOFF v413 — …](handoff-v413-custodia.md) — **DD/MM: SELADA; custódia em curso**`.
5. Por ÚLTIMO, grave `C:\IALD\Central de Patentes\work\cadeia_de_selo\v413\ENTREGA_A_CUSTODIA_v413.json`, pelo modelo desta pasta
   (`ENTREGA_A_CUSTODIA_v413.MODELO.json`), por temporário e troca atômica.
6. Se quiser que eu comece na hora, mande uma linha à `central-de-patentes-91`. Sem a mensagem, o vigia acha a entrega em até 15 minutos.
   Ele começa a olhar às 00:00 de 21/11 e confere de 15 em 15 minutos.

O que não estiver acima vira parada da esteira, com o motivo dito, e não adivinhação.

## 1. A regra de atualização (ordem do operador, 20/11/2026)

«comece atualizando sempre nesta ordem: repositório do the_boundary; depois readme; site; portas e todas as conexões; app; bancada; central
privada, central pública». No mesmo dia ele acrescentou: «se conflita, pode ser bancada antes do app» (sha16 `637463deddcdae8a`) e «a
gerência já estava corrigindo a bancada para quando vc rodar a v413 estar tudo certo» (sha16 `0399571da7da7bea`).

A G1 já segue essa ordem (`tools\custodia_g1\motor.py`, `montar_plano`; decisão presa por sha256 em
`work\custodia_G1\decisoes\ORDEM_DE_ATUALIZACAO_20nov.json`):

| # | o que se atualiza | passos da G1 |
|---|---|---|
| 1 | o repositório do the_boundary | E00 gatilho, E01 backup da v412 fora do repositório, E03 cópia conferida, E04 geradores, E05 ESTADO |
| 2 | o README, com as portas geradas junto | E06, E08 (laço portas ⇄ README ⇄ geradores do site), E08B, E09; E10 commit, E11 push, E12 o raw |
| 3 | o site | E13–E16 a fonte, E17 o ensaio, E18 a subida |
| 4 | as portas e todas as conexões | as portas nascem com o commit (porta não pode apontar arquivo que ainda não está nele); a conferência das conexões vem depois do site: E12 (raw) e E19 (o leitor de IA percorre site → llms.txt → repositório) |
| 5 | o app | A1: o pedido ao dono do app, uma vez (seção 4); a instalação se confere no C21 |
| 6 | a Bancada | B1: só confere (GET `/api/contratos`, o recibo de produção e os três recibos do B(n)); o B(n) é da gerência, antes da entrega |
| 7 | a Central privada | C1, C5, C3–C12 (cofre, runner, 16 dispositivos, FINAL, ledger); C2, C13, C17A, C14 (commit e push), C15 (conferência final), C16, C17B |
| 8 | a Central pública | C18 |
| — | a medida final | C19 (Nós vivo e quadro), C20, C21, C17C |

Até 20/11 a Central local rodava antes do commit do espelho. Agora o espelho e o site vão primeiro. Uma falha no cofre ou nos dispositivos
aparece depois de o espelho estar no ar. O `um.py` publicado é o mesmo arquivo selado, e o backup da v412 (E01) vem antes de tudo.

## 2. O que a entrega precisa trazer

### 2.1 O handoff (`Nós\HANDOFF_v413_CUSTODIA.md`)

Use o compositor R2 (`montar_handoff_e_linhagem_vNNN.py`), que confere o texto pelas funções da própria G1 antes de gravar. O que a G1
cobra numa versão nova (rota `custodia.v412.travas_da_g1_antes_do_handoff`; memória `licoes-custodia-v412-g1-19nov.md`):

- o cabeçalho do bloco SELADA no molde `RE_CAB` e a linha «O que é» no `RE_OQUEE`;
- os parágrafos do elo B(n), com o sha16 dos três recibos, e as «Pendências SÓ do operador»;
- os marcadores do `h0dn.TODOS` mais os da prosa;
- `DIFF_v412_v413.diff` e `DIFF_KERNEL_v413.txt` em `cadeia_de_selo\v413\`;
- o par `_V413_FONTES` / `_V413_VERBATINS2` no `um.py` e o registro `kh_n1_cobertura_v413` no contrato, mesmo vazios;
- no C1, o KH igual às declarações e os registros do artigo iguais aos blocos novos do core.

Um marcador `PARAGRAFO_*_v413` que não couber na vaga do README vira decisão do operador (L01). Não para a esteira, mas não entra no
README.

### 2.2 A Bancada (o B(n) da v413)

O B(n) inteiro fica do lado da gerência, antes da entrega, pelo plano `cadeia_de_selo\v413\bancada\DIAGNOSTICO_E_PLANO_BN_v413.md`. São duas
partes:

- **antes da instalação da v413 no Nós**, o pré-selo do salto v411→v413 (o prazo duro: depois da instalação o salto só vale para a v414);
- **depois do selo**: 10 → 10a → evento → 10b → 10c → 11.

O E03 exige os três recibos (aplicação, parada, religamento) em `cadeia_de_selo\v413\bancada_B3*\` e confere o sha16 deles com o
handoff. Então:

- **A Bancada aplicada e religada:** é o caminho normal. B1 confere ao vivo e segue.
- **O religamento (10c) esperando a escolha do modo da placa:** sem o recibo do religamento, o E03 para. Traga na entrega a escolha do
  operador (fala por bytes) e faça o 10c antes de entregar. Ou traga a decisão dele de publicar sem o religamento, como foi feito na v412
  com `BN_DISPENSADO`.
- **O salto perdido** (a v413 foi instalada antes do pré-selo): a decisão é do operador (publicar sem o B(n) da v413). Ela vem na entrega
  como `BN_DISPENSADO_v413`.

A custódia não liga, não para e não aplica nada na Bancada. A entrega dos recibos ao Codex do app (a pasta `bench` do evento 1687) e o
evento F0.6 também são da gerência.

### 2.3 A guarda privada (lição da v412)

Antes do rito, rode a mesma contagem da G1 (`EP.carregar_marcadores_privados` e `EP.guarda_conta`, sem imprimir padrão) sobre o
candidato, o core e o kernel, contra a v412 do espelho. Com zero termos novos, ponha o caminho do recibo na entrega. Se houver termo
novo, a decisão é do autor: ou ele sai antes do selo, ou a fala dele por bytes, com os nomes exatos, vem na entrega. Com ela eu gravo
`TERMO_PRIVADO_ISENTO_v413.json`, como na v412.

### 2.4 As superfícies que só a gerência escreve

São suas, antes ou depois da entrega; a custódia não as toca:

- o diário e o desenho do Nós (o compositor do handoff já grava);
- o Atlas e o índice vivo (`atlas_indice.py v413`);
- a porta da memória;
- os blocos do core e do CLAUDE.md da Haja_Luz;
- a torre (o N0).

A linha do MEMORY.md (item 4 da tela) precisa existir antes do C13, ou ele para, como parou na v412.

### 2.5 Decisões do operador

Toda decisão que a G1 pediria ao operador e que já estiver tomada vem na lista `decisoes_do_operador` da entrega, cada uma com a fala
por bytes e o sha256. Com isso eu gravo o arquivo de decisão de cada versão em `work\custodia_G1\decisoes\`, preso por sha256 e válido só
para a v413. As que não vierem param no passo delas. As «Pendências SÓ do operador» do handoff não param nada: vão ao relatório final
(código 5).

## 3. O arquivo da entrega

`C:\IALD\Central de Patentes\work\cadeia_de_selo\v413\ENTREGA_A_CUSTODIA_v413.json`, pelo modelo. O vigia só dispara com
`custodia_pode_comecar: true` e com os três sha256 (`um.py`, selo, handoff) iguais aos do disco, medidos por ele na hora. Por isso esse
arquivo é o último a ser gravado.

## 4. O app

O app é atualizado pelo dono dele, o Codex do app, que tem a missão, o construtor, o revisor e a autorização permanente da atualização.
No lugar 5, o A1 manda o pedido uma vez e nunca repete; um envio incerto também não se repete. O canal sai de `app.canal` na entrega:

- `{"tipo": "despachar-codex", "thread": "<a sessão do Codex do app>", "unidade": "<opcional>"}`: o pedido entra na fila dessa sessão
  (`iald.py despachar-codex`). Use se a gerência concordar que a custódia envie essa mensagem.
- `{"tipo": "quadro"}`, o padrão quando a entrega não diz nada: um evento `AVISO_APP_PODE_ATUALIZAR` no quadro do programa, com
  `quem = claude-site-custodia`. O texto do pedido fica pronto para o operador colar no Codex do app.

O pedido leva:

- o pino do `um.py`;
- o commit publicado do the_boundary;
- a subida verificada do site;
- a ordem do operador de 20/11, por sha256.

A conferência é o C21, no fim. Se o app ainda não tiver chegado à v413, a custódia termina com código 5 e o diz.

## 5. O que a custódia faz quando a entrega chega

1. Confere a entrega (o vigia já mediu os três sha256) e grava os arquivos de decisão de `decisoes_do_operador`.
2. Faz a inscrição ACOM própria da custódia v413 (C2 e as transições t1, t2 e t3 pela G1).
3. `custodiar.py planejar --versao v413 --seco`: se der BLOQUEADO ou faltar texto, para e diz onde.
4. `custodiar.py executar --versao v413 --publicar`, na ordem da seção 1, com o trailer de coautoria dos commits. A esteira para na
   primeira falha. Eu conserto a causa (nunca afrouxo guarda) e retomo.
5. Ao fim:
   - a conferência final independente (C15);
   - o quadro do organismo (C19);
   - os depósitos na fila da memória (C13 e C16; a promoção é sua);
   - a rota no Mapa de Rotas;
   - um relatório curto ao operador.

**O que a custódia não faz:**

- o Zenodo;
- nada no Nós, no `um.py` ou no kernel;
- ligar, parar ou aplicar a Bancada;
- construir, instalar ou reiniciar o app;
- force-push ou reescrita de histórico;
- escrever no MEMORY.md (deposita);
- nome de pedra ou [LEGAL].

## 6. Os tempos e o que acontece se algo faltar

- **O vigia** (`vigia_entrega_v413.py`, nesta pasta) dorme até 00:00 de 21/11 e confere de 15 em 15 minutos, sem chamar modelo nenhum.
  O batimento fica em `VIGIA_ENTREGA_v413.json`, nesta pasta. O prazo é 23/11 00:00.
- **As três marcas sem a entrega por 30 minutos:** vale a regra de 23/10 («pode custodiar sempre que o handoff aparecer»). A custódia
  começa com os padrões: a Bancada só conferida e o app só avisado no quadro. O que faltar da seção 2 vira parada no passo dele.
- **A entrega que não confere com o disco** em três conferências seguidas acorda a custódia, que lê e diz o que diverge.
- **Nada disso é teste da natureza.** As paradas da custódia são paredes medidas (falta de insumo, guarda, conferência). Não dizem nada
  sobre a teoria, o selo ou o gate. `NOT_FALSIFIED` segue não sendo `CONFIRMED`.
