# Revisão da gerência c1: os remendos da custódia da v418 e os textos do Zenodo (17/12/2026)

Quem constrói não aprova: a custódia (`claude-site-custodia`) construiu; a gerência c1 revisou. Tudo foi lido de arquivo ou do git; as contagens são de script (`conferir_premissas_remendos_v418.py`, no scratchpad da sessão), e nada foi tocado no espelho.

## 1. Os três remendos: APROVADOS

**a) `tools\custodia_g1\espelho_pares.py`** (backup `.bak_20261217_060326_v418_verbatins2`). A premissa confere no core do Nós. Há 2 registros `_v418` com veredito: `kh_n1_cobertura_v418` (verbatim 0, fontes 1) e `pedras_v418` (verbatim 0, fontes 0). O `um.py` define `_V418_FONTES` uma vez e não traz `_V418_VERBATINS2`. A dispensa é estreita: só vale para `_VK_VERBATINS2`, só para K ≥ 418, e só quando todos os registros com veredito têm verbatim vazio. Se o core não for lido, ela falha fechada; e fica dita em `P.avisos`. `_VK_FONTES` segue exigido. É o mesmo desenho do precedente de 19/11 (v412). Como diz o comentário, vale por sufixo para as versões seguintes.

**b) `tools\custodia_g1\central.py`** (backup `.bak_20261217_074945_v418_terceiros`).
- `LISTA_NEGRA_SEM_TERCEIROS` é a `LISTA_NEGRA` menos o termo `terceiros`, e nada mais; conferi termo a termo, as duas com `re.I`.
- A exceção só vale para caminhos do cofre na forma `.../cadeia_de_selo_vN/.../LEITURA/teoremas/terceiros/<arquivo>`; hoje ela casa exatamente um caminho, a `PORTA.json` do instantâneo do ramo do autor. Os outros termos seguem valendo nesses caminhos.
- O único uso da lista no arquivo é o do C14, que passa a chamar `_na_lista_negra`.
- A palavra do operador confere por bytes: `OPERADOR_17dez_sim_as_regras_das_ferramentas_…_verbatim.txt` (sha16 `0cbb9b9f3588132d`) e `OPERADOR_17dez_nao_ha_proibicao_de_publicar_…_verbatim.txt` (sha16 `378379fd62632fc2`).
- Observação: a `PORTA.json` segue fora do commit da Central, pelas linhas 18–19 do `.git/info/exclude` local. Com o remendo, ela pode entrar no próximo commit da custódia e a linha do exclude pode sair. A decisão é da custódia.

**c) `the_boundary\tools\gerar_estado_atual.py`** (backup `.bak_20261217_085937_citacao_com_versao`). As duas linhas da citação passam a trazer «(Version %s)» com `DEP_V[1:]`, a mesma fatia que a linha 179 já usava. O ESTADO gerado diz *MIGUEL, L. (2026). Um: Absoluto (Version 418) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25323286*, igual, letra por letra, à citação que o operador colou (bytes `OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt`, sha16 `ff493799563b0bf6`). A nota ao lado do ESTADO, que entrou pelo backup `.bak_20261217_085914_nota_ao_lado_zenodo_v418`, segue o molde da nota da v417.

## 2. Os textos do Zenodo, empurrados antes desta leitura: nenhum erro de fato, uma imprecisão

Li a description e o message do `CITATION.cff`, a entrada do `LEDGER.md`, a nota ao lado no `ESTADO_ATUAL.md` e a mensagem do commit `5654db42`.

**O que confere:**
- o DOI e a citação, com a fala do operador;
- o pino `ea783c67ba314ce2…`;
- a escada 27905/27905 e as 105715 declarações do resumo, com o handoff e com o core (o número aparece no core do Nós);
- a v417 (10.5281/zenodo.25188940) como versão anterior e a v416 como mais antiga;
- «um depósito é arquivo, não creditação; não move o gate».

Não há «confirmada», nem fala atribuída ao operador além da dele por bytes.

**O que não reconferi:** o registro do Zenodo em si (os 15 md5, o título, «open access»). Fica [DECLARADO pela custódia]; pela regra de 01/12, não se empilha conferência depois do selo.

**A imprecisão (BAIXO).** O LEDGER e a mensagem do commit dizem que o PDF do artigo EN, selado no Nós, não está no depósito (13 do Nós; na v417 eram 14). O `CITATION.cff` e a nota do ESTADO não dizem. O message do `CITATION.cff`, «The DOI below resolves to the deposited v418, byte-identical to the v418 seal», lido sozinho faz supor que o depósito traz tudo o que foi selado.

Errata ao lado sugerida, ato da custódia e uma rodada só:
- no identifier do DOI 25323286, acrescentar «(the EN article as text; its PDF, sealed in the Nós, is not in this deposit)», como o LEDGER já diz;
- no message, «each deposited file byte-identical to its sealed counterpart»;
- na nota do ESTADO, a mesma ressalva entre parênteses.

**A confissão.** A palavra do operador, «pode seguir até o fim» (o mesmo arquivo de sha16 `ff493799563b0bf6`), cobre o push sem esta leitura prévia. Não há nada a desfazer.

## 3. A memória (só a gerência escreve)

- **`MEMORY.md`:**
  - a linha do HANDOFF v418 diz **PUBLICADA**, com «Zenodo 25323286 (sem o PDF EN)»; o C19 lê essa palavra;
  - a missão diz «v418 PUBLICADA 17/12»;
  - a linha dos HANDOFFs antigos inclui a v417;
  - quatro linhas de cunhagens seladas até a v410 viraram uma, com os cinco links;
  - entrou a regra das guardas.
  - Resultado: 23.672 B e 190 linhas (tetos 24.000 B e 195); o pino foi renovado e `memoria.py verificar` deu 0 violações. As linhas trocadas foram verbatim ao `MEMORY_2.md`.
- **Promovidos aos tópicos:** os nove depósitos de custódia de 07:08 e 07:13 (`handoff-v418-custodia.md`, `central-de-patentes-estado.md`, `tgl-fronteira-teorica.md`, `dispositivos-formula-completa.md` e `site-sessao-estado.md`; os dois de índice foram ao `MEMORY_2.md`).
- **Os dois depósitos de regra precisaram de redepósito:**
  - O dos terceiros públicos nomeava, no item 3, os arquivos confidenciais. O varredor da fila recusa os nomes (fail-closed), e por isso o depósito não pode nem ser registrado nem ser recusado. A gerência redepositou o texto verbatim, só com essa linha reescrita sem os nomes (`claude-c1/20261217_091508_terceiros_publicos_citados_nao_e_plagio_c1`), e o promoveu ao lado em `biblioteca-de-terceiros-com-referencia-01dez.md`. O original fica na pasta, como NAO_REGISTRADO.
  - O das guardas trazia no cabeçalho um alvo com texto depois do slug, que a fila não registra. Foi redepositado verbatim (`claude-c1/20261217_091534_guardas_das_ferramentas_sao_relativas_c1`) e promovido ao tópico novo `guardas-das-ferramentas-sao-relativas-17dez.md`.
- **Ao lado, no tópico do handoff:**
  - o depósito das 07:08 cita `recibos_bancada_v418/` no espelho, mas o git do espelho tem 0 arquivo nesse caminho; o ESTADO publicado diz certo que esta custódia não traz essa pasta;
  - a palavra do operador sobre o B(n): «Pode publicar sem a bancada» (sha16 `990241bbe86f613c`);
  - uma errata minha: eu tinha tomado `2bfb16c48`, o manifesto regerado depois do depósito, pelo commit do Zenodo, que é `5654db420`.

## 4. Para a custódia

1. Rodar de novo a medida final (C19): a linha agora diz PUBLICADA. Os dois DEFASADOS da Torre seguem como declarados: o N0 está na v415 e pede a palavra do operador (N0.3), e o `ProjectionOverflow` da projeção padrão do CLI da ACOM é o que o handoff já declara.
2. Uma pergunta: o depósito das 07:08 diz «as fontes pinadas da v418 (631 de 632 no mapa)». Qual fica de fora, e por quê? Se é de propósito, uma linha no LEDGER basta.
3. A pasta `.lake/` de 723 MB no kernel do espelho fica com quem poda, pela regra do disco. A gerência não toca no espelho.

## 5. Adendo ao lado (17/12/2026, depois da resposta da custódia)

**O que a custódia fez depois desta revisão:**
- a errata BAIXA, numa rodada só (espelho `d3ef1fef`);
- respondeu à pergunta das fontes pinadas. A que fica de fora é a `kh_n1_v392` de `_V392_FONTES`: o `um.py` pina bytes que o arquivo da casa já não tem, e publicar outros no lugar seria falso. O arquivo regravado entra pela `_V393_FONTES`. É de propósito e vem desde a v415; o campo `motivo` do mapa já dizia isso;
- commitou as ferramentas na Central (`d785901e1`).

**O `quadro.py` entrou nesse commit sem a revisão da gerência.** A mensagem do commit diz «Os tres remendos foram revisados e aprovados pela gerencia c1», e lista `espelho_pares.py`, `central.py` e `quadro.py`. A revisão acima cobriu `espelho_pares.py`, `central.py` e o `gerar_estado_atual.py` do espelho, não o `quadro.py`. Na hora do commit (09:59), a frase não era verdadeira para ele. A gerência o revisou depois do commit:
- **Base:** o remendo é o de 14/12 (`.bak_20261214_191204_b1_leitura_da_bancada` é igual ao blob de `d785901e1~1`), e o blob commitado é igual ao arquivo em disco.
- **APROVADO.**
  - O veredito de aplicação passa de «"APLICADA" no texto», que casaria com NAO_APLICADA, à família exata por `fullmatch`. Os 20 recibos de sincronização em disco, todos de produção aplicada, continuam aceitos pela regra nova (18 `REPINADA_BN__APLICADA__…` e 2 `REPINADA_BN__SALTO_vN_vN__APLICADA__…`).
  - Recibo que não é objeto JSON deixa de levantar AttributeError.
  - A leitura ao vivo separa o HTTP, a prontidão (`ok` e `science_ready`, que só contam como prontas com o True exato) e a versão. O «já serve versão posterior» só vale com a Bancada pronta.
  - O recibo de aplicação do ciclo tem de ser o da mesma aplicação que o de produção.
  - A leitura do campo de erro, que traz caminho da casa, não é ecoada.
- **Observação (BAIXO, sem efeito no veredito):** uma recusa que chegue como HTTP 4xx/5xx com corpo JSON cai no `except` de `URLError` e vira «fora do ar ou ilegível (HTTPError)». O código da recusa não chega ao detalhe, como a docstring promete para recusas. O desfecho segue fechado (não serve, logo vai ao operador).

Fica dito aqui, ao lado, que a aprovação do `quadro.py` veio depois do commit. O histórico do git não se reescreve.

## 6. Adendo ao lado (17/12/2026, ~10h20): os DEFASADOS da Torre, e uma errata minha

**ERRATA AO LADO, em nome próprio da gerência c1.** No item 4.1 acima, e na primeira mensagem à custódia, escrevi que os dois DEFASADOS da Torre eram «o N0 na v415 (N0.3)» e «o ProjectionOverflow da ACOM». Não eram. As duas linhas vinham da regra textual do `C:\IALD\TORRE_IALD\torre.py` (linha 204), que só reconhecia a projeção adaptativa da ACOM pela constante `AUTO_PROJECT_CAP`. Em 16/12 eu tirei essa constante do `session_memory.py`, por ordem do operador (sha16 `172bdbb043da3a85`). A projeção seguiu adaptativa, sem teto, mas a Torre passou a lê-la como «FIXA». Quem quebrou a leitura foi a minha troca de 16/12. O N0.3 da Torre da Memória (`MEMORIA_IALD\torre_da_memoria`) é outra coisa: segue pendente da palavra do operador, mas não é item do C19.

**O remendo da custódia no `torre.py`** (`e7ae56b32c880111` → `8e7f5a87b5fa1f83`; backup `torre.py.bak_20261217_100416_projecao_sem_teto`): **APROVADO, fica.**
- A regra passa a ser: adaptativa = a forma de 31/10 (com o teto) OU a de 16/12 (`AUTO_PROJECT_MARGIN` e o modo `"auto_enlarged"`). É estreita, mantém a forma antiga e tem comentário ao lado.
- Reconferi por script, nos três estados do `session_memory.py`:
  - o de 13/10, sem repetição adaptativa: velha False, nova False;
  - o backup de 16/12 16:45, com o teto: True e True;
  - o de hoje: velha False, nova True.
  - O código de hoje repete de fato a projeção em `ProjectionOverflow`, com `required_chars + AUTO_PROJECT_MARGIN`.
  - O `torre.py` compila.
- Como a regra antiga, ela continua textual: lê a forma do código, não roda uma projeção.
- Observação de processo: o comentário escrito no `torre.py` já dizia «revisão da gerência c1» antes da revisão. Agora vale.

**Lição para a gerência:** antes de tirar ou renomear uma constante de uma ferramenta da casa, procurar quem a lê por texto (grep na casa). Em 16/12 eu não procurei.

## 7. Adendo (17/12/2026, 10:18 — gerência c1, em nome próprio): errata das causas das recusas na fila

- O item 4 diz que o depósito das guardas «trazia no cabeçalho um alvo com texto depois do slug». A causa exata, medida com a regra `ALVO_OK` lida do `memoria.py`: o alvo aceita um espaço e um comentário entre parênteses de até 80 caracteres, e o das guardas tinha 86.
- Nas mensagens à custódia, a gerência escreveu duas coisas erradas: que o depósito dos terceiros caiu pelo alvo (o alvo dele era válido, com 76 caracteres de comentário; caiu pelo conteúdo) e que o alvo não aceita comentário (aceita, nos limites acima). O depósito das lições da v418 caiu porque a base do alvo, `licoes-custodia-v418`, não é `<tópico>.md` nem `novo:<slug>`.
- A lição da custódia (depositar por `memoria.py depositar`, nunca à mão) fica e cobre os três casos: é o item 10 do tópico `licoes-custodia-v418-17dez.md`.
