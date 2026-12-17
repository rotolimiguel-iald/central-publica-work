# Piloto ACOM e Ψ-NET no chat durável

[REAL] Candidato em staging em 14/12/2026. F9.APP_SEIS_ETAPAS_20261214 · tarefa **wire** · lease `14258493-620e-4412-9742-d657a0ded5d4`. Projeção compartilhada consultada na revisão 8 pelo CLI de leitura. O integrador conserva o preflight, as transições, o quadro e o aceite. Rota informada `app.release.v417`. Origem de produção `C:\IALD\projetos_pyhton\IALD`. Nenhuma alteração de produção, conta, serviço, acervo privado, API externa, Git ou Bancada.

[INPUT] Piloto ACOM e Ψ-NET com negociação, integridade, seleção por custo total e retomada de anexos autorizados.

## Como integrar

1. Conferir a referência `../SESSION_REFERENCE.json`, o lease em `../CLAIM_wire.json` e a revisão válida no momento da integração. Conferir os pinos em `BASELINE.json`. Há quatro fontes de transporte copiadas byte a byte em `baseline/`. Para as demais dependências de leitura registrei hashes. Arquivo novo requer destino ausente ou comparação explícita, sem sobrepor trabalho concorrente.
2. Integrar os quatro arquivos da tabela de destinos. O único preexistente alterado é `iald_chat_jobs.py`. Se houver concorrência nele, aplicar apenas os pontos de `integration/iald_chat_jobs.diff` em cópia. O módulo registra a oferta, mantém os limites do envelope legado, recompõe o corpo antes da guarda de mídia e privacidade, revalida autorização na admissão e no worker e elimina as referências na exclusão da conversa. Sem a extensão, clientes existentes conservam o codec original.
3. No servidor web, importar o módulo do integrador `iald_pilot` e registrar sua política. Aplicar `integration/web_server.py.fragment`. Após o registro CHAT_JOBS, ligar `iald_pilot_wire.register` à função real `iald_pilot.allowed`, à geração do chat, à política de origem e à verificação local de conversa pública. Incluir o único novo MJS na lista de estáticos e no MIME. Ligar a limpeza das duas rotas de exclusão de conta antes de retirar o registro. Preservar a autenticação da aplicação. O adaptador de privacidade usa a sua própria chave de mapeamento. A geração usada no transporte vem de `_chat_account_generation`.
4. Aplicar `integration/iald.js.diff` ou as três âncoras equivalentes em `integration/iald.js.fragment` sobre a versão composta do cliente. Preservar a gravação durável, `attempted`, o único POST final, validação de escopo e a recuperação por ID. Reaproveitar o resultado atual de GET `/api/iald/pilot` se já obtido no mesmo escopo. A variante fornecida faz essa consulta apenas na sessão com oferta. Se reaproveitar, invalidar a informação na troca de conta. Servir também `app/chat_wire_codec.mjs` e `app/iald_transport.mjs` originais. Manter imports relativos. Levar o MJS novo e o JS composto às superfícies web e móveis. O pack Python é exclusivo do servidor.
5. Antes de habilitar, verificar a integração composta com a autorização real, bloqueio de origem, geração, privacidade e mídia, expiração, exclusão e a troca de sessão. Se mudar o manifesto de prefixos ou o formato do prompt, regenerar em outra área limpa, conferir os novos pinos e rever o empacotamento. Com manifesto divergente a extensão registra aviso e desabilita o dicionário. Para desativar o piloto, retirar a flag `wire`. Um upload já iniciado sem autorização atual fica bloqueado e pode ser cancelado pelo fluxo existente. A remoção do código requer restaurar o conjunto integrado em conjunto, com os backups do integrador.

## Contrato e limites

- [REAL] A oferta de `/api/chat-jobs/session` exige `allowed(user, "wire") is True`. O cliente exige também a feature e os perfis `iald-psi-net/1`, `acom-exact-ref/1` e deflate legado. Credenciais e origem ficam sob o transporte autenticado do app. A identidade efetiva é recalculada pelo servidor. O bloqueio de conversa privada antecede o uso do cache. A guarda pública sobre o pedido completo permanece obrigatória antes da admissão.
- [REAL] O ACOM genuíno gerou antecipadamente dois contêineres exatos com `compress_auto(..., fidelity="exata")` e conferência por `decompress_file`. O servidor só abre o subconjunto BZ2 desses dois contêineres locais pinados, com manifesto, tamanho, saída limitada, fim de fluxo e SHA-256. O navegador compara o prefixo da primeira mensagem de sistema com a oferta e envia a referência da base e o sufixo exato. Nenhum contêiner ACOM é aceito pela rede. O restante usa identidade ou o envelope deflate limitado já existente. Não se importa o motor geral psinet_engine nem se usa seu mecanismo de transferência entre usuários. Ψ-NET aqui designa o perfil de transporte de anexos implementado para o chat.
- [REAL] POST `/api/iald/wire/plan` recebe descritores sem texto, nomes ou conteúdo. O mesmo SHA-256, tamanho e tipo no mesmo escopo permitem reencontrar uma referência aleatória de 192 bits. A resposta informa índices já presentes e vida restante. POST `/api/iald/wire/block` usa comprimento de cabeçalho em quatro bytes big-endian, JSON limitado e bytes crus. Blocos de 512 KiB, último exato, SHA-256 por bloco e anexo, confirmação verificada, duplicata idêntica permitida, conflito recusado. Sem rota para ler anexos por referência. POST `/api/iald/wire/drop` limpa o cache da conversa. O corpo final é validado em tamanho e SHA-256 após recomposição. O cliente preserva os bytes originais no fluxo durável. Se cair a confirmação de bloco, nova preparação usa o plano do mesmo conteúdo. Após o POST final incerto só se consulta o ID.
- [DERIVED] Escolhas de engenharia para este piloto de um processo e titular único. RAM por até 900 s desde a oferta inicial sem renovação automática, varredura por temporizador e verificação em acesso. Limite de 48 MiB reservados para conteúdo e 48 slots. A memória transitória de hash, JSON e recomposição é adicional. Até 12 posições por pedido e 20 MiB após expansão. Referências de anexos valem só na geração e conversa originais. Reinício perde cache e as referências antigas expiram ou são recusadas. Vários processos sem afinidade exigem outro desenho de armazenamento. A autorização é verificada a cada uso.
- [REAL] Suporte a imagens inline tipadas do usuário e aos blocos textuais contíguos de documentos já extraídos pelo cliente, inclusive PDF como texto. O formato do app identifica documentos por delimitadores e não autentica a origem de um arquivo. Rodapé ambíguo fica fora do cache. Conteúdo pequeno, formato estranho, áudio e vídeo não recebem referências novas. As verificações de admissão, tamanho, carteira, consentimento e escolha de provedor permanecem no fluxo de origem. O cache aproveita os anexos efetivamente enviados por este perfil, sem indexar o histórico legado.

## Medição e seleção

[DERIVED] O custo compara o tamanho real preparado pelo legado com os bytes do novo pacote, controles, blocos e confirmações. Soma preparação extra medida, tempo da negociação indicado pelo integrador, custo estimado de restauração e blocos, tempo de viagem e custo dos cabeçalhos. A decisão ocorre antes do primeiro bloco. O cenário inicial usa 125.000 B/s, 80 ms por ida e volta, 900 bytes por par de cabeçalhos, 3 ms para restauração, 4 ms por bloco e margem de 2 ms. O chamador pode fornecer `link`. Após pelo menos duas amostras de blocos completos há estimativa volátil por conta e conversa por cinco minutos. Uma medição local de preparação ou de confirmação inclui trabalho do ambiente. A velocidade futura, o custo dos cabeçalhos e o tempo de restauração continuam estimados. O pedido final e seu retorno comum são compartilhados pelos dois caminhos. Uma consulta de plano pode ter custo mesmo se a decisão final conservar o legado. Rede rápida ou sem vantagem líquida favorece o legado. Não há conclusão sobre tokens ou tempo do modelo.

[REAL] No laboratório sintético reproduzi os três vetores do caderno com o mesmo SHA-256. Medianas de cinco repetições depois de uma de aquecimento. A coluna de 1 Mb/s é um cálculo ideal de transmissão a partir da diferença em bytes. O tempo inclui compressão, envelope e recuperação locais do ACOM experimental. Não subtrai CPU legada.

| Vetor | Legado (B) | ACOM experimental (B) | Ida e volta local (ms) | Economia ideal a 1 Mb/s (ms) |
|---|---:|---:|---:|---:|
| short | 149 | 1.230 | 7,941 | -8,648 |
| text | 10.429 | 7.492 | 70,5098 | 23,496 |
| base64 | 699.422 | 705.145 | 312,5096 | -45,784 |

[REAL] As bases confiáveis do app tinham 26.990 e 26.848 bytes. Os contêineres mediram 12.427 e 12.342 bytes. A mediana de leitura local do par foi 1,8171 ms. Nos exemplos com prefixo, o envio web passou de 18.295 para 776 bytes e o da loja de 18.167 para 776 bytes. O navegador transfere a referência do prefixo, sem reenviar o pacote ACOM.

[REAL] No ensaio misto, o primeiro envio usou 2.207.361 bytes de controle e blocos mais 962 do pedido. A reutilização usou 882 mais 962 bytes, diante de 2.903.257 do legado. São corpos medidos, sem os cabeçalhos HTTP. A estimativa com os cabeçalhos adicionais foi 2.744 bytes. Na perda de confirmação após o bloco 1, só os blocos 2 e 3 foram retomados. A perda da resposta do POST final gerou uma consulta pelo mesmo identificador e um único POST de chat.

## Verificação

[REAL] 19 casos Python e 12 cenários Node passaram no recibo vigente `RESULTS_R2.json` com SHA-256 `2ac7316f2edd986035b1d265adefd6279412819ea9fd7517484bfe3a5e809cf1`. O recibo anterior `RESULTS.json` é histórico. Os scripts usaram Flask test_client, um canal stdin/stdout, corpo sintético de imagem e documento, trechos do cliente durável e armazenamento simulado. O diff de JS foi verificado em memória com Node. Autoridade, proteção de escopo, mídia, armazenamento de jobs, worker e inferência tiveram substitutos locais. Não houve sessão de produção, navegador físico, servidor iniciado, DPAPI de conta, dispositivo móvel ou teste de loja. [OPEN] Revisão distinta e integração final sob o integrador. Nada foi promovido ou ativado.

Para repetir em `G/wire`, sem `--save`, usar `C:\Python314\python.exe -B -X utf8 tests\verify.py` e `C:\Python314\python.exe -B -X utf8 tests\benchmark.py`. A verificação da linha de base é anterior à integração. Os scripts de build e patch geram candidatos, não são rotinas de servidor.

## Destinos em stage e SHA-256

- `stage/iald_pilot_wire.py` · `dcdc9dba59df5f1ff2fc8cb189c4886964ca99a1d4a6135c98934d0041092a6b`
- `stage/iald_wire_bases.py` · `ba4abefd50fc5cdc7fd178cfcb2e9b08b5b17b376300a31c62cb4a61654bd449`
- `stage/iald_chat_jobs.py` · `b30572d4e545a94f5d9281ed4366e78f924199fbd1cc7e1cbb47c12ff0e10a64`
- `stage/app/iald_pilot_wire.mjs` · `441813b1443179e0ce534df5239438e6532b7c7706bda92b31a1d64836b0d43b`

## Referências e SHA-256 medidos

- `app/iald_transport.mjs` · `df4966020061dbf502d93f70e29c05e7932fef8bc5286af5329c1d279dc6defe`
- `app/chat_wire_codec.mjs` · `85a4194ea7486305cbb53ae997fbc674e7eee9a3bbba0f2c2a4eac29d352fc01`
- `chat_wire_codec.py` · `6e5b8e6ed516525df677cb4ed5da2f83fac25f753915ef8b539ef78a1fbe445c`
- `iald_chat_jobs.py` · `eb4d41bec4917dc7da14dbc2115029487ed7feba0ad87c5753b47534efa360a7`
- `iald_web_server.py` · `143fd858e6113536a16e1523147a1e82e28f78b03e5b2474a93e22067b33c9a9`
- `app/iald.js` · `750446d290c4ed8bea57a6e20d168f4c4efe3c04407c5afa52a756c8a5202624`
- `psinet_engine.py` · `6d6ef27128fa83575e3394336ba294de6cce8d93482b4404fc7d10af4887a454`
- `TRUSTED_PREFIXES.json` · `2eb59becadece742bbc6bf6fd513881040f7ef1dcf48fc60d7a7e8431a4e3933`
- `app/kernel_prompt.js` · `99b08a845671cb6acc78117c828e2450e53d886873a91025d2c9af55368b447c`
- `app/kernel_prompt_loja.js` · `5a4c30384b5252cb941501c885b69958d3321a8e51b29ac891a4f9097cdd0580`
- `iald_jev_office_gateway.py` · `de1d8dc9284a5005f02c7e09dde730e785ffd6a05795ad4d7a8f1e9eb5abe6de`
- `C:\IALD\Central de Patentes\work\iald_v417_20261214\EXPERIENCIA\CADERNO.md` · `790f644d7b53b0f35c028812672e4ddd1634212e96199d02d6813415cb807b61`
- `C:\IALD\Central de Patentes\work\iald_v417_20261214\EXPERIENCIA\ENVELOPE.json` · `be8dfb4f6d550354c71429d6442688020974364467576fe2c8b91e472aeaed7d`
- `C:\IALD\Central de Patentes\work\iald_v417_20261214\EXPERIENCIA\codec.mjs` · `19e4cf648a608d807d2e10d4e9dd6e8a7a26e242f8e2cf6577a6279779953452`
- `C:\IALD\Central de Patentes\work\iald_v417_20261214\EXPERIENCIA\envelope.py` · `8b24d492443cc64d331d3de7b8529507f8690b9ada03bc6a081a521bc9c9eb18`
- `C:\IALD\Central de Patentes\patents\BR102025026951-1_ACOM\dispositivo\acom_codec.py` · `1e1c429c655c763053e59d5b8b5053d2d9e0636317e5e90d1cd4ed37b43c732d`
- `C:\IALD\Central de Patentes\patents\BR102025026951-1_ACOM\dispositivo\acom_auto.py` · `8a4ac353a3265b4d51f1041646b1d681e51025623a01427c8a717681dfc0f756`
- `C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214\CLAIM_wire.json` · `e06a6a6744f84ea14ff6542c8345cf5523d87becc468ce520569d24856fdac2f`
- `C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214\SESSION_REFERENCE.json` · `d08f039ccf7cda4211e9aa3a04728fe294cca2a077d5779867dd49bb06032b75`
- `tests/benchmark.py` · `c4eee6497b546749f29da345e97e4886621950357d841ec6556e3ad44618854b`
- `tests/build_acom.py` · `1b1b2eaa90ecd4b1cedb312b39f4b7d4aeeafd53b43fd4a8ce4b0cf997b0a3c8`
- `tests/fixture.py` · `ebffae7e6ad5c2fc9851ca5f8357f4b4959de8213c0c9298c0b075ce3dc70829`
- `tests/patch_jobs.py` · `200de456a26475e7657705de362e26ebc8a18cff0d4c107c142fbcc879c96d8f`
- `tests/test_client.mjs` · `592fc2bb1fcb444827b2b62455d51d699d37503162daf4b4b1fc9114bc93d83a`
- `tests/test_server.py` · `07222d00af9ec2b8fe2e020f20835099996ebf82a323c4eaed7b57f663019b09`
- `tests/verify.py` · `88bf82e941f35aa82699f80d9afbf8f794ac947a55d051608e57463fc3cd9ab2`
- `integration/iald.js.diff` · `15203d055ee20bc308cb9c8c927301508ce33b87378f62e29454d19165d5cbcc`
- `integration/iald.js.fragment` · `c5e41c85112dd174b68c56c48a98da975e80749db1bd3b2f99918eb3c70077de`
- `integration/iald_chat_jobs.diff` · `7be13068dc2216b31586e6c0df6a217198efbc31b857e8008317a7fa306e77af`
- `integration/web_server.py.fragment` · `e7b0a82b49f8bd5299397fb86bd10150604e0e9b0332ab4138081ea25cab2da9`
- `PACKS.json` · `27d9dec7aea00bf3a5c67af1dc1ffb53b504a076d153276f2925c5bd50954d16`
- `BASELINE.json` · `d682445afee425087a5a94543465cac8069acbf9264eb1619198ecc452dadfbf`
- `BENCHMARK.json` · `054d7f587493d8d96c600ccc261ee9e85fa71ef465aaf6e726b0966b1449f383`

