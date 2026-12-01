# ORDEM 003 · Entrega do Codex · Interface do Um

[REAL] Entrega local em 21/11/2026. SHA-256 da ordem relido do arquivo e coincidente com o recebido: c1e520299cc2bcc2d78b41264780ba98bd67d300233f468dd575a22ea6eaf8f9. Escopo executado em C:\IALD\um_interface e documentado no TUNEL. Build e testes com arquivos locais, respostas de rede simuladas e servidores em loopback. Nenhum serviço público foi alterado ou implantado.

## B6 · Uma edição web por manifesto oficial

- [REAL] O build deriva a versão, o DOI, o número do registro Zenodo e os três pinos de um único manifesto oficial passado por argumento. A cópia do manifesto para dist-web é integral. A edição fica vinculada aos hashes do motor, do selo e do núcleo. O manifesto provisório permaneceu como insumo de teste.
- [REAL] A compilação recusa marcador provisório, DOI ausente e divergência com selo local encontrado. Pode-se indicar o selo explicitamente com a opção --seal. Quando o selo não está disponível no build, a conferência no navegador exige a cadeia Zenodo → selo → artefatos. A testemunha ACOM publicada depois do selo fica visível e sem crédito de evidência selada quando falta o pino correspondente.
- [REAL] Comando usado: npm run build:web -- "C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v413.json". Origem e cópia verificadas com o mesmo SHA-256: 27947d6e1dde4b464d37f69cdba29bcac7c10fe89218d85a15a758d5163e1621. Saída estática C:\IALD\um_interface\dist-web, 16 arquivos e 131.348 bytes ante o orçamento de 262.144 bytes. A pasta contém a página de download com marcadores e não carrega vídeos ou executáveis.
- [DECLARADO pela custódia] A ordem traz a medição real de CORS e do Zenodo nos artefatos v413. O ensaio desta entrega usou respostas locais. Nos ensaios Node com rede da custódia, aplicar a identificação de navegador que ela verificou. O navegador real fornece a própria identificação.

## C1 · Recibo Ed25519

- [REAL] A Bancada oferece o download do recibo depois da conclusão da conferência ou de uma rodada integral elegível. A assinatura abrange versão, DOI, pinos oficiais, modo, data UTC, estados por artefato/etapa e hashes lidos dos arquivos. Uma rodada integral inclui seus próprios pinos e o hash de resultado. Na conferência web o motor pode ficar como não solicitado. O resumo de capacidade tem somente um SHA-256 de classes largas de CPU e RAM, sem valores brutos, dispositivo, conta ou nome.
- [REAL] A identidade Windows é gerada no primeiro uso, no perfil do usuário, que fica fora do diretório de instalação. No navegador, a chave privada é uma CryptoKey não exportável persistida no IndexedDB da origem. A interface informa a perda dessa chave se os dados do site forem apagados. O formato está em RECIBO.md. Os verificadores são scripts/verify-receipt.mjs e scripts/verify-receipt.py. O Python usa a biblioteca padrão. O JS aceita opcionalmente o manifesto para cruzar também os pinos oficiais.
- [OPEN] O esquema comporta rodada parcial. Na v413 a interface possui ponto de entrada para rodada integral e emite recibo de conferência. Falta à gerência publicar uma interface de execução isolada e um contrato de resultados assináveis por etapa para habilitar emissão parcial e detalhar cada rito de uma execução local. O recibo atual atesta integridade do conteúdo e posse da chave em um desafio. Uma instalação pode fabricar declarações sobre o próprio trabalho. Comprovação remota da execução exigiria evidência independente.

## C2 · Portão da IALD nativa

- [REAL] Inspeção apenas de código no app. Em iald_web_server.py, linhas 203–205, 2274 e 3363, o adaptador chega por loopback ao servidor llama, cuja porta padrão é 8081. O app tem rota de conversa geral /v1 com autenticação do app, memória, roteamento e carteira, conforme linhas 4202 e 9050–9060. Nas rotas e adaptadores inspecionados não foi encontrado um acesso dedicado à nativa autenticado por recibo da Bancada.
- [REAL] O portão de referência usa scripts/reference-gate.mjs e os mesmos controles da ponte Windows. Aceita só recibo de edição oficial, valida a assinatura e os pinos aplicáveis, exige prova nova de posse da chave vinculada à pergunta e rejeita repetição. A janela admite quatro pedidos por chave em dez minutos. O desafio vale 90 segundos, com até dois simultâneos por chave. Recibos com mais de 30 dias são recusados. A capacidade de chaves e desafios é limitada a 512 em cada mapa, com uma inferência concorrente por instância. A ponte nativa exige configuração explícita e manifesto oficial. Aceita Host e Origin correspondentes às rotas de loopback.
- [REAL] O único destino do adaptador de referência é http://127.0.0.1:8081/v1/chat/completions, sem redirecionamento ou rota alternativa. Na edição web publicada como pasta estática a conferência funciona independentemente do portão local. Nenhuma instância persistente foi levantada e nenhuma inferência real foi solicitada.
- [DERIVED · para decisão do operador] Uma eventual abertura deve usar endpoint HTTPS de mesma origem, com lista de manifestos oficiais versionados sob custódia e gateway separado à frente da nativa privada. O concentrador valida recibo e desafio, usa janelas por chave e orçamento global de concorrência e memória, e repassa apenas contexto reconstituído do núcleo oficial verificado. As chaves públicas e os contadores efêmeros bastam para o protótipo. Limitar também no ingresso impede que gerar muitas chaves consuma toda a capacidade. Guardar só contadores/erros agregados, expirar desafios e respostas e manter o llama em loopback. O recibo de conferência pode dar acesso demonstrável à edição, sob política que aceite autoatestação. Caso a regra pública exija distinguir quem efetivamente calculou, é necessário contrato de atestação independente antes de liberar esse privilégio.

## C3 · O que a conversa recebe

- [REAL] O servidor reconstrói o contexto de uma lista de campos dos mesmos resumos selados que alimentam a Bancada. Confronta os três pinos oficiais antes de enviar a pergunta, a língua, o recibo, a estação selecionada e os dados conferidos com vereditos e unidades. Upload, caminhos de arquivos do usuário e ferramentas ficam fora do contrato. A resposta sai com estatuto [DECLARADO].
- [REAL] Régua aplicada conforme NUCLEO_N0.md. [REAL · validade] O fecho formal vale no escopo do Um posto e das hipóteses nomeadas. [OPEN · creditação] A aferição independente de β na natureza a 5σ segue aberta. NOT_FALSIFIED permanece literal. A fonte dos números é a rodada oficial conferida, inclusive quando o usuário apresenta recibo de execução própria.

## D1–D3 · Distribuição Windows

- [REAL · D1] O único arquivo de distribuição leva o aplicativo uma vez dentro do payload ACOM autoextraível. O aplicativo reúne Python, Node, interface e comandos do ACOM para instalação limpa. Na atualização, o instalador verifica o inventário anterior e os arquivos que substituirá. Arquivos pessoais e a identidade no perfil sobrevivem. Uma divergência no arquivo gerenciado recusa a sobreposição. O modo de atualização preserva arquivos legados de runtime necessários a integrações antigas. Eles ficam fora de novas instalações do pacote.
- [REAL · D2] Arquivo C:\IALD\um_interface\release\distribution\interface-do-um-0.4.0-v413\UM-Setup-0.4.0-v413.exe, 292.243.456 bytes. Referência anterior release\UM-Setup.exe de 483.945.984 bytes. Redução de 191.702.528 bytes (39,61%). SHA-256 do novo instalador: 78299bf729a0d1b04589ba534b844a2ee9c84446f2e1bd074c767539b082f0f8. Registro de build em release\BUILD_interface-do-um-0.4.0-v413.json. O executável avulso também está na raiz do projeto para teste do operador. Seu SHA-256 é a0266d8a39fca6b0a2ba0eebb0f4d0a7e7a309f52c166b81bc542c24a63341b6. A tag proposta é interface-do-um-0.4.0-v413. A custódia pode preencher @URL_RELEASE@ e @SHA256_EXE@ com a URL e o hash do instalador que efetivamente publicar.
- [REAL · D3] A compilação registra unsigned_no_certificate_configured ou assina e verifica os binários antes de promover ao diretório de distribuição. Variáveis aceitas: UM_SIGN_CERT_SHA1 pelo repositório Windows, ou UM_SIGN_DLIB e UM_SIGN_DMDF pelo conector do provedor. UM_SIGNTOOL indica o executável e UM_SIGN_TIMESTAMP_URL configura timestamp HTTPS. Esta edição foi gerada sem certificado e sem assinatura Authenticode. O teste local substituiu a ferramenta por simulador e verificou sequência sign/verify e recusa ao falhar. Após assinatura real, medir novamente o hash do EXE que for publicado.

## Commits locais

| Item | Commit |
|---|---|
| B6 · Edição por manifesto | d03b6da |
| C1 · Identidade e recibo | 315948a |
| C2 · Portão em loopback | babc920 |
| C3 · Contexto conferido e estatutos | f24c854 |
| D1 · Pacote único e atualização | 7962716 |
| D2 · Versão e nome da distribuição | 3489275 |
| D3 · Assinatura Authenticode opcional | 3bd5bae |
| Verificadores e memória do build | df8f3c0 |

## Verificações

- [REAL] npm run build:web com o manifesto oficial e as três recusas de B6 passaram. A cópia oficial permaneceu intacta após as recusas. scripts/verify-web-conference.mjs e scripts/verify-phase-a.mjs passaram. scripts/verify-web-browser.mjs passou 23 verificações no Chrome com resolvedor externo bloqueado, incluindo exportação do recibo e leitura da Bancada com a cadeia simulada. Evidência em verification\phase-b-browser-BOGZTA.
- [REAL] scripts/test-receipt.mjs exercitou os verificadores JS e Python, preservação da identidade e recusa de adulteração. scripts/test-native-gate.mjs exercitou recibo, prova de posse, vencimento, repetição, limites, pinos, contexto restrito, veredito e encaminhamento à nativa com provedor simulado. Uma sondagem HTTP local confirmou a página e o status, com recusa de Host errado, Origin ausente e recibo ausente. scripts/verify-session.mjs passou.
- [REAL] Build Windows e scripts/verify-native.mjs passaram com rede desabilitada. scripts/verify.mjs passou 92 verificações, com recibo verification\phase-a-web-results.json. O teste de assinatura passou sem certificado e com ferramenta simulada.
- [REAL] scripts/verify-setup-003.mjs conferiu tamanho, hash e conteúdo do instalador, instalação limpa em pasta de teste, início do ACOM com runtime compartilhado e registro Windows simulado. Conferiu atualização sobre uma extração real do instalador 2.2.1, preservação de arquivos do usuário e da chave, e recusa ao modificar arquivo gerenciado. Recibo em verification\setup-003-m3JUaa\results.txt. O fixture não testa uma instalação registrada em uso, interrupção elétrica ou SmartScreen com certificado real.

## Pendências e perguntas de decisão

- [OPEN] A custódia fica com a publicação do instalador e os marcadores da página. A versão nesta entrega é local. Qual provedor OV usará e qual serviço HTTPS de timestamp deve constar no build de publicação?
- [OPEN] O operador decide se quer piloto da IALD nativa, que modos de recibo dão acesso, por quanto tempo e qual orçamento global acomoda a capacidade local. Se a execução real for condição de acesso, o requisito de atestação precisa ser decidido antes do piloto. O portão entregue usa o recibo de conferência válido como credencial local.
- [OPEN] A gerência decide o contrato por etapa da futura rodada parcial. A execução científica real da v413, a inferência real da nativa e a publicação não fazem parte das verificações desta entrega.
