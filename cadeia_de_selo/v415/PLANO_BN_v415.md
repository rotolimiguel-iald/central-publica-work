# Plano do B(n) da v415: a Bancada Um passa da v413 para a v415 (rascunho, 24/11/2026)

Agente da gerência c1. Só leitura: nada foi rodado, ligado, parado ou gravado na Bancada, no Nós, no quadro, na v413 ou na
v414. O único arquivo escrito é este. Base: o B(n) da v413 em `work\cadeia_de_selo\v413\bancada` (ordem `c1927f6101c2cec9`,
diagnóstico `03de9661878e368d`, revisão independente `dc8149fc5d51d3c9`, PRONTO `e2617c6b5a2959d1`, `bn_v413.sh`
`e5aa56f735dfc191`, `delta_bn_v413.py` `4fa75afcb76e4765`, `PINOS_BN_v413.json` `55a498b4299787eb`), os recibos que ele
deixou (20–21/11) e o esboço R3.6 `sincronizar_bancada.py` `bf5ad5c99d05fa57`. Todo sha16 aqui foi lido por script hoje.

Estatutos: [REAL] lido ou medido hoje; [DERIVADO] conclusão da leitura do código, sem executar; [DECLARADO] dito num recibo
ou memória, sem remedir; [OPEN] não se sabe; [PROPOSTA] o que este plano sugere e a gerência decide.

---

## 0. Três fatos novos que mudam o molde (ler antes do resto)

1. **A Bancada já não é a que o B(n) da v413 deixou** [REAL]. O manifesto de produção tem hoje `deployment_id`
   `B21-v413-GPU3` (sha16 `22f36d982c38f009`, gravado em 21/11 22:02), não o `B21-v413-20261121-R1` do APLICAR (sha16
   `bdc4172f2c85d6bc`). Foi o Codex, por ordem do operador de 21/11 (`work\bancada_gpu_selector_v413_20261121\ORIGINAL.txt`:
   «incorpore essa melhoria à Bancada … incorporar permanentemente na configuração da placa de video para rodar
   constantemente com essa configuração»), que instalou o seletor de GPU (`um_bancada.py`, `mcp_um.py`, o manifesto; backups
   `*.bak_gpu1/2/3_*` na própria Bancada). A entrega dele declara as seções `canonical`, `contracts`, `sources` e
   `sincronizacao` do manifesto preservadas por hash [DECLARADO, `DELIVERY.json`]. Consequências:
   - o esboço aceita a geração: `RE_GERACAO = ^B(\d+)-` lê 21 em `B21-v413-GPU3`, então o próximo é **B22** [DERIVADO, l.244, l.1190];
   - **todo script da v413 que importa `delta_bn_v413.py` quebra hoje na importação**: o `_bancada_pina_hoje()` dele exige
     `^B21-v413-[0-9]{8}-R1$` (l.104 e l.107-120, executado na importação). Vale para `bn_v413.sh`, os recibos, o `fechar`, o `religar_pos_reinicio_v413.py`
     (que além disso exige o manifesto do APLICAR). Não se reaproveita nenhum deles sem derivar;
   - a `saude_bancada.py` não importa o delta (cabeçalho, l.25) e serve como está [DERIVADO].
2. **A Bancada está no ar e tem início automático** [REAL]. Processo `pythonw` PID 52908, criado em 22/11 06:44:01, ligado
   pela gerência com `C:\IALD\Bancada_Um\ferramentas\iniciar_persistente.py` (`work\bancada_inicio_22nov\ORDEM_001_GERENCIA.md`,
   item 2); última conferência A: `NO_AR_EM_DIA` (22/11 06:44). Existe a tarefa agendada «IALD Bancada Um», no logon, e o
   lançador corrigido pelo Codex em 22/11 (sha256 `8290aa36…`, [DECLARADO] em `001_CODEX.md`; o logon físico ainda não
   provado). O lançador lê a identidade esperada do manifesto em disco e tira `CUDA_VISIBLE_DEVICES` do ambiente: sobe
   sempre no modo da placa, com o seletor [DERIVADO, l.152-187, l.232]. Logo, na v415 a parada é **pelo PID** (não
   `ja_fora_do_ar`), e o religamento natural é por esse lançador.
3. **A v415 não é um salto para a Bancada** [DERIVADO]. A Bancada pina a v413 e o Nós está na v413 (base selada; a v414
   nunca foi instalada). O caminho do esboço é o comum, sem `--cadeia-de-selos`: pré-selo `JA_SINCRONIZADA` com o Nós na
   v413, pós-selo com o Nós na v415. Precedente que funcionou: a v395, primeiro B(n) depois do salto da v394
   (`JA_SINCRONIZADA__ENSAIO…` e `REPINADA_B5__APLICADA…`, recibo em `Bancada_Um\estado\sincronizacao`). O esboço não exige
   versões consecutivas fora do salto (só usa «versão + 1» no salto, l.1017 e l.2839, e na raiz da saída do pré-selo, item 5.2).
   Passar a cadeia seria recusado: `CADEIA_DE_SELOS_SEM_SALTO` (l.2831-2832 e l.1081-1082).

---

## 1. O que é o B(n), em português simples

A Bancada Um é o servidor de contas da casa (porta 18777). Ela só aceita fazer conta científica para **um** `um.py`: o que
está escrito no contrato dela (`C:\IALD\Bancada_Um\canonical_contracts.json`), pelo caminho do Nós e pelo hash. Quando uma
versão nova entra no Nós, o hash muda e a Bancada passa a recusar toda conta (erro 409, `PIN_CHANGED`) até alguém regravar o
contrato. O B(n) é esse passo: confere que a Bancada, o Nós e o selo novo batem, roda uma bateria de testes contra uma cópia,
e só então troca o contrato (com backup de bytes e volta automática se falhar). O «n» é a geração: hoje B21, a v415 grava a
**B22**.

O B(n) é uma conferência de identidade, não de física. Decide se a Bancada pode passar a servir o programa selado. Não decide
nada sobre a teoria, o selo, o gate ou a creditação. Se der negativo, é a ferramenta recusando (parede medida) e nada é
gravado na Bancada.

Ele tem duas metades:
- **pré-selo**: um ensaio que só lê, rodado com o Nós ainda na versão velha (v413). Deixa um recibo que a metade seguinte exige;
- **pós-selo**: com o Nós já na v415, o ensaio de novo, a parada do servidor, o evento no quadro, o APLICAR (a troca do
  contrato), o religamento e o fechamento com os três recibos.

---

## 2. O que ele precisa

| o quê | detalhe |
|---|---|
| esboço | R3.6, `work\bancada_vinculo_12out\R3_6\sincronizar_bancada.py`, sha16 `bf5ad5c99d05fa57` (pino `esboco_R3_6` de `v413\PINOS_BN_v413.json`) |
| bateria do pré-selo | a da v413, `v413\bateria_pos_selo\BATERIA_VINCULO_v413.json` (sha16 `a1e99bdfbfcfceee`, pino ao lado em `PINOS_BATERIA_v413.json`); a bateria da versão que a Bancada pina, como a v412 usou a da v411 |
| bateria do pós-selo | a da v415, gerada no passo 10 pelo gerador pinado (`R3_5\gerar_bateria_r3_4.py`, `02b1cce70a7b77c2`) com `--versao v415`; exige que o Nós já tenha o `um.py` da v415 |
| selo e kernel anteriores | os da **v413** (não da v414): cópia de bytes de `Nós\um_absoluto_selo.json` (hoje `d6d935e3…`) e `Nós\tgl_kernel_proof_manifest.json`, feita **antes da instalação**, em `v415\base_v413\` [PROPOSTA], conferida contra o selo que o manifesto da Bancada pina |
| recibo do kernel | um `KERNEL_RECIBO_v415.json` no contrato `KERNEL_RECIBO_R3_2` ou `R3_4` (o que o esboço admite, l.269 e l.1773; o `R3_6` é só o da versão sem pedra nova, que não é o caso): build e Audit logs, toolchain em lista, `arvore` (árvore só-fontes que tem de existir nos passos 10 e 10b), raiz e Audit antes/depois, `pedras` com declarações, axiomas, `criterios`, `nos_kernel_impressao`, `formal_files_antes`, `varredura_tokens`. **Não existe** [REAL]: os recibos em `v415\kernel\` (`RECIBO_KERNEL_CANDIDATO_v415_*.json`, cerca de 1 KB) são de outro formato. As `pedras` têm de ser exatamente os arquivos formais novos ou mudados **da v413 para a v415** (as da v414 e as da v415 juntas), e o ANTES é o kernel da v413 (l.1745-1750) |
| critérios | `CRITERIOS_v415.json` (contrato `CRITERIOS_R3_1`, `preenchido: true`), com os ESPERADOS medidos como a v413 fez (`v413\vinculo\CRITERIOS_v413.json`): J1 = totais do KH-N1 da **v415 menos os da v413** |
| pinos | `v415\PINOS_BN_v415.json` final (`pendentes == []`), com: esboço, gerador, driver, base R2, recibo pré-selo e o pino dele, selo e kernel anteriores da v413, recibo do kernel, critérios, candidato (o `um.py` da v415), esperados e pinos do candidato no formato da v415 (o `CANDIDATO_v415.json`, a definir), `delta_bn_v415.py` e `util_bn_v415.py` |
| serviços | **nenhum para o pré-selo e o passo 10** (o esboço só sonda a porta no APLICAR, l.2684-2692). Para o **10b** a Bancada tem de estar **parada**. No **10c** ela volta. No **11** ela tem de estar viva (o PID do recibo do religamento). O servidor nativo (llama, porta 8081) **não** é usado em nenhum passo [DERIVADO: o esboço, o gerador e o driver não citam 8081, llama nem fazem pedido HTTP; os testes da bateria que usam torch forçam CPU, diagnóstico v413 §1.4] |
| autorização do autor | três atos que são dele: parar a Bancada pelo PID (ela está no ar), aplicar B21→B22 e religar. A do ciclo da v413 (eventos 1687 e 1689 e a fala de 20/11) nomeia a v412 e o salto na v413 e não cobre a v415. O contrato da v414 já previa a volta ao autor: `CONTRATO_v414_R29.md` (`ae2dc1678da98323`) §4 item 5, «B(n) antes de instalar, pelo molde da v413. Se faltar autorização do autor, volta a ele.» [PROPOSTA] uma fala por bytes em `work\cunhagens_13out\`, que os recibos conferem por sha256 (o nome do arquivo entra por parâmetro), e um evento da gerência no quadro registrando a decisão (como o 1689 foi para a v413) |
| eventos do quadro (`C:\IALD\PROGRAMA_IALD\eventos.jsonl`) | (a) o evento da decisão do autor (gerência); (b) **o evento que o esboço exige**: tipo `SINCRONIZACAO_BANCADA`, quem `claude-c1`, unidade `F0.6`, dados `{versao: "v415", acao: "sincronizacao", bancada, um_py, selo, unidade}`, emitido **depois** do ensaio do passo 10 e **antes** do APLICAR, posterior ao fim do recibo do ensaio (o esboço confere a cadeia de hash do livro e o `--evento-hash`, l.693-752); (c) o aviso F0.6 no fim, apontando o pino conjunto e os três recibos. Só a `claude-c1` serve como autor do (b) (l.713-714): o Codex não executa o B(n) |
| ferramentas | Python `C:\Python314\python.exe -I -B -X utf8` (sem `-O`: os asserts são guardas); `sh` do Git Bash para o executor; nada de `python -c` (o molde da v412 usava; o da v413 já não) |

---

## 3. Os passos da v415 e os comandos [PROPOSTA]

Os scripts da v415 **ainda não existem**. Derivam-se do molde da v413 numa pasta nova, `v415\bancada\`, e os comandos abaixo
são os que eles teriam. O executor do pós-selo é um híbrido: o corpo do `bn_v413.sh` (portão C, AGUARDA rc 20, passo 11,
logs) **sem** o salto, com os vereditos e argumentos do caminho comum, que vêm do molde da v412 (`v412\pos_rito\bn_v412.sh`).

### 3.0 Derivar e revisar (antes de tudo)

- `delta_bn_v415.py`: `UM_VERSION_BN = "v415"`, `VERSAO_DO_PRE_SELO = "v413"`, `BANCADA_ANTERIOR = "v413"`,
  `UM_PY_ANTERIOR = "v413"`. **A v414 não é anterior de nada**: subir rótulos mecanicamente (415−1 = 414) erra todos os
  campos. O `BANCADA_PINA_HOJE` fixado na B21 lido do manifesto de hoje (`B21-v413-GPU3`, com o sha do manifesto), nunca
  digitado; `_bancada_pina_hoje()` admitindo `{B21 da v413 (esse), B22-v415-<data>-R1}`; `N = 22`; vereditos
  `JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA` (pré), `REPINADA_B22__ENSAIO__NADA_GRAVADO_NA_BANCADA` (10) e
  `REPINADA_B22__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO` (10b). Não importar o `delta_bn_v413.py` (quebra hoje);
  se algum valor dele for preciso, carregar por fonte com a linha `BANCADA_PINA_HOJE = …` trocada, como a v413 fez com o
  delta da v411 (N5). `SANDBOX_CURTO = C:\t\vb25` (não existe hoje [REAL]; conferir de novo antes de rodar).
- Tirar do molde tudo do salto: `--cadeia-de-selos`, o pino `cadeia_de_selos`, `selo_anterior_v412`, os vereditos com
  `__SALTO_`, o `conferir_recibo_pre_selo_salto` (volta o conferir do caminho comum, com `ja_sincronizada` e veredito
  `JA_SINCRONIZADA`, molde `v412\bateria_pre_selo\conferir_recibo_pre_selo_v412.py`, mas com os consertos 1.1–1.3 da v413).
- Os globs que procuram o recibo pré-selo pelo rótulo da versão: o pré-selo grava `RECIBO_SINCRONIZACAO_v413_<stamp>.json`
  (o nome usa `--versao v413`), não `…_v415_…`.
- A parada: modo `pelo_pid`, com `V415_PID_PARADO` e `V415_PID_PARADO_CRIADO` lidos da porta e de `Win32_Process` antes da
  parada; o modo `ja_fora_do_ar` só se a Bancada estiver fora (ex.: depois de um reinício sem logon da tarefa).
- O religamento: decidir se o 10c usa o lançador da casa (`ferramentas\iniciar_persistente.py`, o padrão desde 22/11) e um
  recibo que confere `/api/contratos` (v415, `B22-v415-…`, o manifesto do APLICAR, o `um.py` e o selo do Nós), ou o
  lançamento próprio do `recibo_religamento_v413.py`. O modo `cpu` do molde já não corresponde à ordem de 21/11
  (seletor de GPU permanente); a escolha é da gerência com o autor.
- Testes herméticos (o ensaio a seco da v413 deu 15/15; o hermético 76/76; o controle negativo 13/13) refeitos para o
  caminho comum, e **uma revisão independente única**. Na v413 isso levou cerca de duas horas (ordem 20:35, PRONTO 22:37).

### 3.1 Pré-selo (o Nós ainda na v413; janela fecha na instalação da v415)

O corpo é o `rodar_bn_pre_selo_v413.sh` (`b3a99f0ffd6fddeb`): foto da produção, ensaio, fotos depois e final, conferência
do recibo pelo esboço, pino do recibo e prova de produção intacta, limpeza do sandbox, `diff_e_pinos`, `p00`.

```
sh "C:/IALD/Central de Patentes/work/cadeia_de_selo/v415/bancada/rodar_bn_pre_selo_v415.sh" < /dev/null \
   > ".../v415/bateria_pre_selo/bn_pre_selo_out_v415.txt" 2>&1
```

A chamada do esboço dentro dele:

```
C:\Python314\python.exe -I -B -X utf8 <esboco_R3_6> --bancada C:\IALD\Bancada_Um --producao \
  --nos "C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós" --versao v413 --fase pre_selo --modo ensaio \
  --bateria <v413\bateria_pos_selo\BATERIA_VINCULO_v413.json> --bateria-sha256 <lido do PINOS_BATERIA_v413.json> \
  --saida <raiz admitida, ver 5.2>\ensaio_1
```

Esperado: `JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA`. Antes de rodar: `saude_bancada.py --saida v415\bn_pos_selo\saude`
(só leitura; `GET /api/contratos`, nunca `/api/estado` nem `--check`).

### 3.2 Entre a rodada e a instalação

1. Cópia de bytes do selo, do kernel e do `um.py` da v413 para `v415\base_v413\`, com manifesto por script e conferência
   contra o manifesto da Bancada (`seal_sha_pinado`, `um_py_pinado`) e contra o selo (pino do kernel).
2. `KERNEL_RECIBO_v415.json` e `CRITERIOS_v415.json` (seção 2), gerados por script a partir dos artefatos da rodada em
   `C:\t\k415\rodada` (o `tgl_kernel_proof_manifest.json` dela) e da árvore só-fontes; molde `v413\pos_build_kernel_v413.py`.
3. `diff_e_pinos_bn_v415.py --delta <delta da v415>` grava o `PINOS_BN_v415.json` final; `p00_precondicoes_bn_v415.py`.

### 3.3 Pós-selo (depois da instalação da v415 no Nós e antes do HANDOFF)

Guarda inicial: o selo do Nós diz `v415` e pina o `um.py` do disco; `Nós\rodada_v415_stdout.txt` tem a linha `RITO_RC=`
(a instalação tem de levá-lo; na v414 ele está em `C:\t\k414c\rodada\rodada_v414_stdout.txt`, com a linha [REAL]).

| passo | comando [PROPOSTA] | esperado |
|---|---|---|
| A | `python -I -B -X utf8 v415\bancada\saude_bancada.py --saida v415\bn_pos_selo\saude` (pode ser a cópia da v413, sem mudança) | `NO_AR_CONTRATO_VELHO` (no ar, `PIN_CHANGED` desde a instalação) |
| 10 | `CHAIN_DE=10 CHAIN_ATE=10 sh v415\bancada\bn_v415.sh` → esboço com `--versao v415 --fase pos_selo --modo ensaio --bateria <v415> --recibo-pre-selo (+sha) --selo-anterior v415\base_v413\um_absoluto_selo.json --kernel-manifesto-anterior v415\base_v413\tgl_kernel_proof_manifest.json --kernel-recibo (+sha) --criterios (+sha) --saida v415\bancada_B3_ensaio_<stamp>` | `REPINADA_B22__ENSAIO__NADA_GRAVADO_NA_BANCADA`, bateria `BATERIA_PASSA` |
| parada | o autor (ou a gerência com a ordem dele) para o PID lido da porta, **nunca por nome**; depois `V415_PARADA=pelo_pid V415_PID_PARADO=<pid> V415_PID_PARADO_CRIADO=<data> V415_AUTORIZACAO_OPERADOR="$(cat <AUTORIZACAO_v415.txt>)" python … recibo_parada_v415.py` | recibo `RECIBO_PARADA_v415.json`; porta fechada |
| 10a | `CHAIN_DE=10a CHAIN_ATE=10a sh bn_v415.sh` | confere o recibo e a porta fechada |
| evento | `python … evento_c1_b3_v415.py` (exige o ensaio conferido) | imprime `EVENTO=<seq> EVENTO_HASH=<hash16>` |
| 10b | `B3_AUTORIZADO=sim EVENTO=<seq> EVENTO_HASH=<hash16> CHAIN_DE=10b CHAIN_ATE=10b sh bn_v415.sh` → esboço `--modo aplicar --evento … --evento-hash …`, `--saida v415\bancada_B3` | `REPINADA_B22__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO`; manifesto `B22-v415-<data>-R1` |
| 10c | religar (seção 3.0, a decisão) e gravar `RECIBO_RELIGAMENTO_v415.json`; depois `CHAIN_DE=10c CHAIN_ATE=10c sh bn_v415.sh`. Reconectar os MCP em cada sessão é ato do autor | `/api/contratos`: `ok`, `v415`, `B22-v415-…`, o manifesto do APLICAR |
| 11 | `CHAIN_DE=11 CHAIN_ATE=11 sh bn_v415.sh` (roda `fechar_bn_v415.py`) | `PINO_RECIBOS_B22_v415.json` com os três recibos e o evento, conferido de novo depois de gravado |
| aviso | `python … aviso_f06_v415.py` | evento de aviso F0.6 no quadro |
| A de novo | `saude_bancada.py` | `NO_AR_EM_DIA` |

Saídas do executor: 0 fim; 1 reprovação (para e não restaura nada sozinho); 20 `AGUARDA_OPERADOR` (parou de propósito,
retomar com `CHAIN_DE=<passo>`).

---

## 4. O que ele escreve e onde

| quando | onde | o quê |
|---|---|---|
| pré-selo | `<raiz admitida>\ensaio_1\` (ver 5.2) | `RECIBO_SINCRONIZACAO_v413_<stamp>.json`, a raiz de staging, recibos da bateria (no caminho comum não há manifesto candidato) |
| pré-selo | `v415\bateria_pre_selo\` e `v415\` | stdouts, `conferencia_pelo_esboco_v415.json`, `PINO_RECIBO_PRE_SELO_v415.json`, `PROVA_PRODUCAO_INTACTA_v415_pre_selo.json`, `PINOS_BN_v415.json` (com pendentes), `PRECONDICOES_BN_v415.json`, `LIMPEZA_SANDBOX_vb25.json` |
| pré-selo | `C:\t\vb25` | sandbox curto da bateria; o runner o limpa no fim |
| antes da instalação | `v415\base_v413\`, `v415\kernel\KERNEL_RECIBO_v415.json`, `v415\vinculo\CRITERIOS_v415.json`, `v415\PINOS_BN_v415.json` (final, com backup do anterior) | os insumos do pós-selo |
| 10 | `v415\bateria_pos_selo\` | `BATERIA_VINCULO_v415.json`, `PINO_UM_PY_v415.json`, `PINOS_BATERIA_v415.json` |
| 10 | `v415\bancada_B3_ensaio_<stamp>\` e `v415\bn_pos_selo\` | recibo do ensaio, `MANIFESTO_CANDIDATO_B22.json`, `CONTRATO_CANONICO_B22.md`; `b3_ensaio_out.txt`, `gerar_bateria_v415_out.txt`, `saude\SAUDE_BANCADA_*.json` |
| parada / 10c | `v415\bancada_B3_servico\` | `AUTORIZACAO_v415*.txt`, `RECIBO_PARADA_v415.json`, `RECIBO_RELIGAMENTO_v415.json` |
| evento / aviso | `C:\IALD\PROGRAMA_IALD\eventos.jsonl` | dois eventos da `claude-c1` (a sincronização F0.6 e o aviso), mais o da decisão do autor |
| 10b | **produção** `C:\IALD\Bancada_Um\` | `canonical_contracts.json` trocado (backup de bytes `canonical_contracts.json.bak_B22_<stamp>`, troca atômica, rollback se falhar), `CONTRATO_CANONICO_B22.md`, cópia do recibo em `estado\sincronizacao\RECIBO_SINCRONIZACAO_v415_<stamp>.json`; recibo e backups em `v415\bancada_B3\` |
| 10c | `C:\IALD\Bancada_Um\estado\servidor.log` e `servidor_erros.log` | o religamento anexa os logs (N9 da v413) |
| 11 | `v415\bn_pos_selo\PINO_RECIBOS_B22_v415.json` e a pasta de entrega | cópias conferidas dos três recibos e do pino. Na v413 a entrega foi `work\iald_v412_20261119\bench` (a pasta que o evento 1687 pedia); para a v415 não há pedido do Codex em aberto: a pasta é decisão da gerência |

Nada é escrito no Nós em nenhum passo (o esboço recusa `SAIDA_NO_NOS`, l.2542-2547).

---

## 5. Tempo e janelas

### 5.1 Tempo de máquina [REAL nos recibos da v413]

| passo | v413 | observação |
|---|---|---|
| pré-selo inteiro | 20/11 22:38:26 → 22:40:00, cerca de 1,5 min | a revisão da v413 mediu 2 min 10 s no da v411: passa do limite de 120 s da ferramenta Bash; rodar em segundo plano |
| 10 (com a geração da bateria) | 03:43:54 → 03:45:30, cerca de 1,5 min | |
| parada, 10a, evento | segundos | |
| 10b | 03:46:08 → 03:47:56, cerca de 2 min | |
| 10c | segundos para o recibo; a Bancada fica `pronta` depois de carregar o motor e o lago (cerca de 34 s para 23,7 GiB [DECLARADO, medição de 28/09]) | |
| 11 e aviso | segundos | |

Total de máquina: cerca de 8 a 10 minutos. O que demora é o resto: derivar os scripts e revisar (cerca de 2 h na v413),
gerar o recibo do kernel e os critérios no formato do esboço, e esperar os atos do autor.

### 5.2 A janela e a raiz da saída do pré-selo

- **O pré-selo só roda com o Nós na v413** [DERIVADO]: com `--versao v413`, o esboço lê o selo do Nós; depois da instalação da
  v415 ele recusa (`SELO_NAO_PINA_O_UM_PY_DO_DISCO` ou `SELO_VERSAO_DIFERENTE`, `ler_nos` l.562-566). Pode rodar já hoje, porque
  só depende do Nós v413 e da Bancada B21. Se a janela for perdida, a v415 fica sem recibo pré-selo, e a Bancada só volta por
  um salto v413→v415 que vale para a versão seguinte (a v416): é a armadilha que custou a v412.
- **A raiz admitida para `--saida` do pré-selo é calculada como «versão + 1»** (l.218-230): com `--versao v413`, as raízes são
  `work\cadeia_de_selo\v414`, `work\v414_bateria`, `work\bancada_vinculo_12out` e `C:\t\vb*`. A pasta da v415 **não** é
  admitida no pré-selo. [PROPOSTA] `work\bancada_vinculo_12out\pre_selo_v415\ensaio_1` (não é a pasta do esboço, que é
  `R3_6`, nem pasta de fonte da bateria; conferir com o próprio esboço). Evitar a pasta da v414, que é registro fechado. O
  recibo é pinado em `v415\` pelo `PINO_RECIBO_PRE_SELO_v415.json`. No pós-selo (`--versao v415`) a raiz volta a ser
  `cadeia_de_selo\v415`.

### 5.3 A ordem com a custódia

A custódia começa sozinha quando o Nós tem as três marcas (selo novo com o `um.py`, o bloco «v415 SELADA» na linhagem e o
`HANDOFF_v415_CUSTODIA.md`). O pós-selo precisa da primeira marca e deve **fechar antes da terceira**: instalação →
passos 10 a 11 e aviso → linhagem e HANDOFF. Se o HANDOFF vier antes, a custódia encontra a Bancada pinando a v413 e
recusando conta (`PIN_CHANGED`). Entre a instalação e o APLICAR, a Bancada no ar recusa toda conta científica com 409; como o
app da IALD agora a usa no funcionamento real (ordem de 21/11), essa janela deve ser curta.

---

## 6. Pode rodar desassistido depois da rodada da v415 e antes da instalação?

- **O pré-selo, sim** [DERIVADO]. Só lê a Bancada e o Nós, grava só nas pastas de saída e no sandbox, não para nem liga
  nada, não usa a placa, não precisa do servidor nativo e não precisa da Bancada no ar nem fora dela. A única condição é o
  Nós ainda na v413. Pode rodar até antes da rodada.
- **Os insumos (cópia da base v413, recibo do kernel, critérios, `PINOS_BN` final), sim**, por script, depois da rodada e antes
  da instalação; mas são código novo e passam pela revisão da gerência antes.
- **O pós-selo, não antes da instalação.** O passo 10 exige o selo da v415 no Nós pinando o `um.py` do disco, e o manifesto
  novo pina o `um.py` pelo caminho do Nós; apontar `--nos` para `C:\t\k415\rodada` faria a Bancada pinar uma pasta
  temporária. Depois da instalação, o 10 e o evento rodam sem ninguém. A parada, o APLICAR e o religamento são atos do
  autor: só correm sozinhos se a fala dele, por bytes, autorizar antes os três (parar pelo PID, aplicar B22, religar e em
  que modo). Sem ela, o executor para com `AGUARDA_OPERADOR` (rc 20), de propósito.

**Servidor nativo (llama, 8081):** não é necessário em nenhum passo. **Bancada Um (18777):** não precisa estar no ar para o
pré-selo nem para o passo 10; precisa estar **parada** no 10b; volta no 10c; precisa estar viva no 11 e para a conferência do
Codex por `/api/contratos`.

---

## 7. O que pode dar errado

1. **Perder a janela do pré-selo** (instalar a v415 antes de rodá-lo): a Bancada fica sem caminho até a v416 (5.2).
2. **Reaproveitar os scripts da v413 como estão**: quebram na importação do `delta_bn_v413.py` (o manifesto é `B21-v413-GPU3`,
   seção 0), e carregam o salto, que o esboço recusa (`CADEIA_DE_SELOS_SEM_SALTO`).
3. **Subir rótulos por conta**: a v414 nunca foi anterior de nada; o selo, o kernel e a Bancada anteriores são todos da v413.
   O nome do recibo pré-selo leva `v413`. A raiz da saída do pré-selo é a da «v414» pela aritmética do esboço (5.2).
4. **O recibo do kernel no formato errado**: os recibos atuais da v415 não têm `arvore`, `pedras` com declarações nem
   `formal_files_antes`; o esboço recusa. As pedras têm de ser o conjunto v413→v415 inteiro (as da v414 incluídas); se a
   árvore só-fontes for apagada antes do 10 ou do 10b, o executor para com AGUARDA.
5. **O manifesto da Bancada mudar entre o pré-selo e o 10b**: o recibo pré-selo embute o manifesto anterior; um novo trabalho do
   Codex na Bancada (como o GPU1–GPU3 de 21/11) nesse intervalo invalida o recibo e obriga a refazer o pré-selo (se o Nós
   ainda estiver na v413) ou leva ao caso 1.
6. **A Bancada voltar sozinha durante o APLICAR**: a tarefa «IALD Bancada Um» religa no logon. Se houver logon ou reinício entre
   a parada e o fim do 10b, o esboço recusa (`SERVICO_NO_AR` ou `SERVICO_VOLTOU_ANTES_DE_GRAVAR`) ou, se ela subir no instante
   da troca, cai no rollback com reinício exigido (N3a, l.2696-2713). Não fazer logon nem reiniciar nessa janela.
7. **Reinício da máquina**: derrubou a Bancada em 16/11 e 21/11. A conferência A diz `FORA_DO_AR_APOS_REINICIO`, e a parada
   passa ao modo `ja_fora_do_ar` (sem PID); o início automático ainda não foi provado num logon real [DECLARADO pelo Codex].
8. **Parar por nome**: proibido; só o PID lido da porta, conferido pela linha de comando e pela hora de criação. O PID 52908 não
   tem recibo de religamento do B(n) (foi ligado pela gerência com o lançador da casa, ORDEM 001 de 22/11): o recibo da parada
   tem de ler o PID da porta, não de um recibo antigo.
9. **Placa e memória no religamento**: o lançador da casa sobe com a placa (seletor permanente). O servidor usa contexto CUDA,
   colunas na VRAM até 8 GiB e lotes de MCMC até 50% da VRAM livre, e carrega o lago até 60% da RAM livre (cerca de 24 GiB)
   [DERIVADO e DECLARADO, diagnóstico v413 §1.3-1.4]. Não religar enquanto outra tarefa pesada estiver na placa.
10. **A saúde por `/api/estado` ou `--check`**: criam contexto CUDA no servidor. Só `GET /api/contratos`.
11. **Autorização insuficiente**: os recibos conferem a fala do autor por sha256; sem ela, o religamento e o APLICAR recusam. A
    autorização da v413 não se estende à v415 por leitura.
12. **Evento fora de ordem**: o 10b recusa um evento que não seja da `claude-c1`, não confira na cadeia do livro ou não seja
    posterior ao fim do recibo do ensaio.
13. **Tempo da ferramenta**: o pré-selo e o 10b passam de 120 s; rodar em segundo plano e esperar a notificação, sem sondar.
14. **Custódia antes do fim do B(n)**: ver 5.3.

---

## 8. Partitura para o autor (uma linha, antes de rodar)

«A Bancada é a calculadora da casa e só aceita trabalhar para o programa selado. Quando a v415 entrar no Nós ela para de
aceitar contas até o B22, que confere a identidade e troca o contrato dela. Não decide nada sobre a teoria, o selo ou o gate;
se der negativo, é a ferramenta recusando e nada é gravado nela. Preciso de você para três coisas: parar a Bancada pelo
número do processo, aplicar o B22 e religá-la (e se ela volta com a placa, como você mandou em 21/11). A parte que só lê pode
rodar já, antes da instalação, e precisa rodar antes dela.»
