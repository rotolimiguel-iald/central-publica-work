# ORDEM 001 · Interface do Um · entrega da fase A

21/11/2026 · Codex · edição Windows 0.3.1 com motor v413.

[INPUT] Li a ordem integral e as duas inscrições do operador. O SHA-256 medido da ordem foi `c33004f0d40cde05331a03d57ce707a5a3c7197f30bd63411af060231a35b953`. A origem científica foi o espelho local de `the_boundary`, no commit `a368c63c31c129fc85e1f12ea5a76af199dd6760`. Sem publicação ou chamada a modelo. As escritas ficaram restritas ao projeto e ao túnel da ordem.

## A1 · Motor v413

[REAL] `native/sync_engine.py` recebe uma pasta de custódia por parâmetro, confere o motor e o núcleo contra os pinos do selo e gera `native/engine/ENGINE_MANIFEST.json`. O manifesto é gravado ao final. A ponte confere tamanho, SHA-256, versão e pinos antes de apresentar evidência. A origem pública fica no manifesto, sem diretórios da máquina.

| Arquivo conferido | Bytes | SHA-256 |
|---|---:|---|
| `um.py` | 50.743.778 | `c2e67bf2657a063e1050980b08f5ea87f9cdb21eada5591ea448f7487f70dc73` |
| `um_absoluto_selo.json` | 294.323 | `d6d935e34cdd2ec29ce039833210d9404a0f799a576fe8240a439e284f48a681` |
| `um_absoluto.json` | 20.082.017 | `762208a19a6f4f15e1afa5ea2f8fe4c6b938ee5c210a1811fe7990d9638293b8` |

[REAL] A ponte descobre as chaves numeradas por família. No núcleo v413, o registro de H0DN × BG1 continua em `h0dn_bg1_v411` e o pilar quântico em `quantum_pillar_v384`. O pilar publicado registra `REUSE`. A leitura do relatório de axiomas do núcleo contou 44.676 entradas. São números do artefato publicado. O H0DN mantém `NOT_FALSIFIED`.

[OPEN] O espelho v413 não contém `um_absoluto_selo_acom.json`. O ponto gerador está no próprio `um.py`: `selo_acom_sidecar_v399()`, chamado após a última escrita do selo. A ponte declara a segunda testemunha indisponível e recusa seu download. Se a custódia fornecer o sidecar, a sincronização exige que os três pinos coincidam com a geração e que a lista de recusas esteja vazia.

## A2 · Conferência

[REAL] A tela de capacidade recebe `MANIFESTO_DE_CONFERENCIA_vNNN.json` por seleção local ou por HTTPS quando a ponte permite rede. A edição valida esquema, versão, três âncoras, identificadores, caminhos, domínios e limites de tamanho. A conferência calcula SHA-256 dos bytes de cada arquivo selecionado ou baixado, preservando BOM e quebras de linha. Artefatos adicionais só ganham o estado de evidência da rodada quando o pino também consta do selo verificado. Os demais podem ter a própria integridade conferida com o manifesto fornecido.

[REAL] `C:\IALD\um_interface\examples\MANIFESTO_DE_CONFERENCIA_v413.json` é um exemplo local marcado como tal. Inclui o resultado quântico, o manifesto formal sob `Lean/` e a forma canônica. Os hashes vieram dos arquivos e foram cruzados com o selo. As URLs estão vazias e a data do exemplo serve de metadado de teste. O manifesto oficial e suas URLs serão emitidos pela custódia.

## A3 · Capacidade e plano

[REAL] A ponte mede RAM livre e total, disco, CPUs lógicas, GPU e VRAM por `nvidia-smi`, importação de NumPy/SciPy/HDF5/PyTorch e disponibilidade de CUDA no Python selecionado. Detecta os comandos Lean/Lake, a presença de mathlib no doador configurado, o cache explícito e a permissão de rede da sessão. A presença dos comandos não confirma compilação nem compatibilidade da versão do toolchain.

| Etapa do motor | Requisitos e comportamento da v413 |
|---|---|
| Inscrição, preparação e núcleo | O ponto de entrada aceita apenas `1` via stdin. O núcleo usa CPU e dependências numéricas. Materializa o kernel e lança o trabalhador do pilar no começo da rodada. |
| Catálogos e ritos cosmológicos | CPU e bibliotecas numéricas. CF4, DESIVAST, lentes, catálogos DESI e dados de ondas têm rotas próprias. O motor resolve cache e pinos por fonte. Alguns conjuntos precisam de preparação externa ou download. Coma tem modo e revelação próprios. |
| Partículas | Os ritos de neutrino rodam no encadeamento em CPU e usam entradas registradas. A leitura dos vereditos acompanha o alcance e a disponibilidade de dados de cada rito. |
| Kernel | Lean/Lake, toolchain fixada e mathlib compatível. O motor faz `lake build` e auditoria de axiomas. A v413 publicada informa Lean 4.31.0. |
| Pilar quântico | PyTorch, CUDA, trabalhador GPU e referência CPU. A v413 pode reutilizar cache do pilar quando chave, ambiente, resultado e guardas coincidem. A medição da GPU é anterior ao teste do trabalhador. |
| Consolidação | O motor emite núcleo, selo e textos no diretório da rodada. A ponte só mostra o hash de uma execução local depois de validar o selo e os arquivos produzidos por aquela execução. |

[REAL] Os estados da tela são **Roda aqui**, **Conferida pela rodada publicada**, **Baixando** e **Indisponível**. Neste motor a capacidade local exibida para o pilar é uma indicação de pré-requisitos detectados dentro da rota integral. A v413 não oferece comando de execução isolada de cada rito. `TGL_CACHE_DIR`, `TGL_NO_NETWORK` / `TGL_VOID_NO_NETWORK`, `TGL_LAKE`, `TGL_KERNEL_PREBUILT`, `TGL_FORMAL_MODE` e `TGL_RITE_CHECKPOINT` ajustam a rodada. `TGL_COMA_MODE` e `TGL_COMA_REVEAL` afetam Coma. `TGL_SKIP_SELFTEST=1` serve a diagnóstico de desenvolvimento. A ponte mantém o modo formal estrito e não usa esse atalho.

[OPEN] O motor e ferramentas externas, especialmente Lake, ainda não oferecem um contrato uniforme de isolamento de rede. A ponte só aciona a rodada integral com `UM_ENABLE_RUN=1` e `UM_ALLOW_NETWORK=1`. No modo offline desta entrega, a rota disponível é a conferência. Uma instalação independente com a toolchain Lean e mathlib exigidas ainda precisa de verificação.

## A4 · Ponte e execução

[REAL] A ponte escuta em `127.0.0.1` e valida Host. As operações POST exigem Origin exato e a credencial efêmera emitida no HTML servido pela própria ponte. A credencial não aparece no status e o módulo a retira do DOM após ler. O produto não expõe o antigo objeto global nem emite sessão Ed25519 autoassinada fingindo recibo de rodada. As rotas de conversa aguardam a fase C. A Bancada continua oferecendo explicações editoriais identificadas como demonstração.

[REAL] O executável leva apenas os seis arquivos necessários à ponte. Os caminhos da Central e do computador de desenvolvimento foram removidos das rotas do produto, e o motor selado recebe um diretório de trabalho próprio. A ponte mantém até oito rodadas em memória, uma ativa por ponte e limpeza de diretórios de rodada com log após sete dias. Diretórios alheios e pontos de redirecionamento na raiz são recusados. No Windows, o supervisor usa Job Object com encerramento da árvore. O padrão de prazo é quatro horas, configurável por `UM_RUN_TIMEOUT_SECONDS` entre 1 s e 24 h. O log informa o corte aos 6.000 eventos, conserva o estado terminal separado e avisa quando abrevia uma linha. A ponte distingue falha, cancelamento, prazo esgotado e término com selo verificado.

## Propostas e decisões pendentes

- **Gerência do motor.** Expor um contrato estável de planejamento e execução por etapa, com IDs, dependências, checagens de disponibilidade e resultados tipados. Registrar por etapa os hashes dos insumos, se foi executada ou reutilizada, seus vereditos e o hash de saída. Fazer com que o modo offline seja obedecido também por subprocessos. Preservar a entrada canônica `1` e a semântica atual da rodada integral.
- **Custódia.** Assinar o manifesto ou fixar seu SHA-256 em uma origem independente; publicar algoritmo, identificador da chave, timestamp e commit imutável. Incluir IDs de etapa, caminho canônico usado como chave do selo, estatuto, método de produção e regra de verificação. A v1 aceita pinos por nome de arquivo porque o selo atual os usa. Um artefato sem pino no selo exige uma cadeia de confiança própria.
- **Perguntas.** A custódia quer publicar o sidecar ACOM v413 quando disponível e incluir os resultados por rito no manifesto? A gerência prefere um comando separado de planejamento, ou um protocolo de eventos dentro do ponto de entrada existente? Qual chave pública ou publicação imutável será a âncora da fase B?
- **Próximas fases.** Publicação web e âncora autônoma para conferência no navegador, recibo Ed25519 e conexão com IALD nativa, atualização do instalador/ZIP e distribuição, assinatura de código. Rodada completa e instalação limpa ficam para verificação própria com dependências e dados provisionados.

## Verificações

| Verificação | Resultado observado |
|---|---|
| Espelho local | Os três arquivos científicos coincidiram com seus blobs no HEAD. Os hashes do motor e do núcleo também coincidiram com os pinos internos do selo. |
| `node scripts/verify.mjs` | 92 verificações passaram em Chrome headless local. Incluíram ACOM em demonstração isolada, abertura, capacidade, seleção do manifesto e conferência do selo no navegador, galeria, árabe e visualização móvel. O histórico ficou em `verification/phase-a-web-results.json`. |
| `node scripts/verify-session.mjs` | Passou. Verificou status sem credencial, Host distinto, Origin ausente ou distinto, credencial errada, acesso à rodada desabilitada e bloqueio da conversa até a fase C. |
| `node scripts/verify-phase-a.mjs` | Passou. Verificou descoberta de chaves, âncora e corrupção de bytes, caminhos e URLs recusados, estado por etapa, expiração de diretório antigo sem atingir outro diretório, cancelamento da árvore Windows e ensaio sintético de tempo limite e corte do log. |
| `node scripts/verify-native.mjs` | Passou no executável final em perfil isolado. Verificou pinos, arquivo legado preservado, capacidade, galeria, amostra ACOM e ausência dos objetos globais de diagnóstico no produto. |

A rodada científica integral de `scripts/run-real-once.mjs` e os downloads HTTPS ficaram fora desta verificação offline. O controle de processos foi aferido com um motor sintético. O primeiro build sob sandbox foi bloqueado por permissões de leitura do runtime. A sincronização passou a publicar arquivos com as permissões herdadas da pasta de destino e a compilação local foi feita no contexto do operador. A primeira sondagem nesse contexto encontrou PyTorch no perfil pessoal, mas o ambiente científico exclui esse diretório. A sondagem foi corrigida para usar o mesmo escopo de bibliotecas.

[REAL] Na verificação final, a RTX 5090 informou 32.607 MiB. A ponte mediu 274.325.385.216 bytes de RAM física, 193.985.671.168 bytes livres e 2.130.519.138.304 bytes livres em disco. O runtime isolado carregou NumPy 2.5.4, SciPy 1.18.1 e h5py 3.16.0. PyTorch estava ausente nesse runtime. Os comandos Lean e Lake foram encontrados, sem um doador de mathlib ou cache explícito. Com a rede desabilitada, as cinco etapas ficaram na rota de conferência.

## Entrega e commits locais

O executável com o ícone da TGL está em `C:\IALD\um_interface\um_py.exe`. A cópia da raiz e a cópia em `release\um_py.exe` foram verificadas pelo build. SHA-256 final `44ba5c84ab791475b426ef19b721b25d845d035ec4edd548cbdb390da4528031`. O histórico de compilação foi registrado em `C:\IALD\um_interface\MEMORIA.md`. O instalador e os arquivos ZIP/ACOM de distribuição ficam para a fase D.

| Item | Commit |
|---|---|
| A1 · Sincronização com o selo | `f1741a6` |
| A2 · Consumidor do manifesto | `e4f2ac2` |
| A3 · Medição da máquina | `7575820` |
| A4 · Ponte e ciclo das rodadas | `ce7914a` |
| Correção descoberta na validação do executável · Sondagem no mesmo ambiente da rodada | `ea35cd1` |

A correção ficou em um commit adicional para preservar o histórico já gravado. A árvore de trabalho estava limpa após o último commit.
