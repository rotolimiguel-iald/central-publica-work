# ORDEM 002 · Interface do Um · fase B

21/11/2026 · Codex · edição web v413. A ordem lida coincide com o SHA-256 indicado pela custódia: bcf399bca7207d7e834ed43856129577b5b66cadfd802702f4be374c52a6c0c9. As fontes científicas e as portas públicas foram consultadas por leitura local. A execução ficou restrita ao projeto da interface e a este túnel.

## B1 · Conferência no navegador

[REAL] A edição web funciona sob /um/ em hospedagem estática. Um clique abre a conferência. O navegador obtém na mesma origem o MANIFESTO_DE_CONFERENCIA_v413.json e consulta o registro 24417552 do Zenodo. O DOI e o ID esperados vêm da própria edição. O manifesto fornece localizações. O verificador usa o MD5 do depósito para conferir o selo e o SHA-256 da edição como segunda aferição do mesmo arquivo. O SHA-256 da edição é gerado a partir do manifesto local do motor conferido na fase A.

[REAL] A partir do selo conferido, Web Crypto calcula e compara o SHA-256 do núcleo e de cada artefato com pino. Arquivos sem pino aparecem como indisponíveis para conferência. O download do um.py é opcional. Quando solicitado, os seus 50.743.778 bytes são conferidos pelo MD5 do Zenodo e pelo SHA-256 do selo. A conferência consome os bytes originais. O relatório apresenta origem, pino, cálculo e tamanho, com os estados Baixando, Conferido, Diverge e Indisponível. O limite é de 128 MiB por artefato e 2 MiB por metadado. Links de arquivo passam por uma lista de origens admitidas e pedidos externos usam CORS, sem credenciais.

[REAL] O manifesto incluído no pacote é um localizador provisório. Suas URLs vêm das PORTAs locais e foram ancoradas ao commit imutável já conferido na fase A. Ele pode ser substituído pelo manifesto oficial no mesmo caminho sem mudar os pinos de confiança da edição. As requisições reais ao Zenodo e ao GitHub raw aguardam teste com rede autorizada. As respostas do Zenodo no ensaio foram construídas no formato da API a partir dos bytes locais, com essa origem declarada no próprio teste.

## B2 · Bancada da rodada publicada

[REAL] A Bancada abre depois da conferência do selo e do núcleo. Cosmológico, Computacional, Partículas e Custódia têm seções independentes. Os resumos de estações e módulos são compartilhados com a ponte Windows. As artes disponíveis são geradas no navegador a partir dos valores dos registros conferidos. Os cartões apresentam a origem de cada registro. Um artefato ausente ou divergente fica explícito no relatório. Divergência do núcleo impede a exibição da Bancada. A indisponibilidade de um arquivo adicional é registrada junto da parte que pôde ser conferida.

## B3 · Estatuto e texto

[REAL] A leitura editorial do N0 diz que a gravidade quântica da TGL está provada como fecho lógico no âmbito do Um posto e das hipóteses nomeadas. O kernel, os ritos e a execução em GPU aparecem com seu escopo. A determinação independente de β na natureza a 5σ fica como [OPEN] para creditação. Os vereditos de natureza conservam a grafia do selo, inclusive NOT_FALSIFIED. A conferência verifica os bytes que foram publicados. Ela preserva o gate e informa que a execução do motor cabe ao programa local.

[REAL] O percurso visual do programa local agora termina com “DEMONSTRAÇÃO · SEM SELO”, sem fabricar uma sequência semelhante a um hash. Foi removida a ação pública de simular divergência e o ramo demonstrativo que copiava o esperado como calculado. A simulação adversa da suíte fica no adaptador do próprio teste. Os dados exibidos pela Bancada web vêm do núcleo e do selo conferidos. As artes compartilhadas perderam números e vereditos substitutos.

## B4 · Pacote estático

[REAL] npm run build:web gera C:\IALD\um_interface\dist-web. O conteúdo serve diretamente em /um/ por HTTPS, com caminhos relativos. O orçamento é de 262.144 bytes (256 KiB). A pasta final mediu 110.334 bytes em 13 arquivos. Ela inclui o favicon, CSS, módulos JavaScript, páginas, a configuração da edição e o localizador provisório. O pacote contém 0 bytes de vídeo. A conferência abre diretamente no relatório e na Bancada. A edição web deixa os downloads científicos sob demanda e não leva Python, runtime nativo, executável, instalador ACOM, filme ou dependência de servidor.

## B5 · Download em PT e EN

[REAL] download.html contém @URL_RELEASE@ e @SHA256_EXE@ para a custódia substituir na distribuição. O botão só aparece quando os dois campos estão preenchidos corretamente e o endereço aponta para um .exe no GitHub Releases de rotolimiguel-iald/the_boundary. A página mostra o SHA-256, orienta a conferência com Get-FileHash no PowerShell e oferece abrir a conferência web no idioma escolhido. O build conserva os marcadores. Nenhum release foi publicado.

## Verificações

| Comando | Resultado |
|---|---|
| node scripts/verify-web-conference.mjs | PASS com os bytes reais do selo, núcleo e motor. MD5 cruzado com o Node. Recusas aferidas para MD5, SHA-256, DOI, origem e ausência de pino. As estações web coincidiram com a ponte local. |
| node scripts/verify-web-browser.mjs | PASS, 21 verificações em Chrome headless com servidor estático local sob /um/. Incluiu consulta ao Zenodo simulada, núcleo real, motor opcional, indisponibilidade, divergência, os quatro domínios, largura móvel, PT/EN e o botão de download com e sem marcadores preenchidos. Nenhuma conexão externa. |
| npm run build:web | PASS, 13 arquivos, 110.334 bytes, orçamento de 256 KiB. |
| node scripts/verify.mjs | PASS, 92 verificações da interface existente. O percurso demonstrativo e a Bancada continuam acessíveis. A conferência local preserva seus pinos. |
| node scripts/verify-session.mjs e node scripts/verify-phase-a.mjs | PASS. Controle de Host e Origin, credencial ausente no status, conversa pendente e ciclo da rodada exercitado com processos sintéticos. |
| Compilação Windows e node scripts/verify-native.mjs | PASS. O executável abre em perfil isolado, carrega os módulos compartilhados e reconhece a edição v413 sem executar o motor. |
| node --check | PASS nos JavaScript e módulos do repositório. |

Evidência do navegador: C:\IALD\um_interface\verification\phase-b-browser-JrJSW3, com captura móvel, localizador de teste e fixture do registro Zenodo.

[REAL] C:\IALD\um_interface\um_py.exe e release\um_py.exe foram atualizados juntos e têm o SHA-256 747553e3a2a5a45950b58af89107e7cb3d830a4d62c6eeb1eb1836812fc2573e. A compilação ficou registrada em MEMORIA.md. O instalador e o ZIP permanecem para a distribuição da fase D.

## Commits locais

| Item | Commit |
|---|---|
| B1 · Conferência ancorada no Zenodo | ddd0d72 |
| B2 · Bancada com dados conferidos | a3c1fbc |
| B3 · Estatuto editorial e remoção de substitutos | 675d25e |
| B4 · Compilação estática para o site | 1aaaa9f |
| B5 · Página de download em português e inglês | 9b5a4f6 |

A árvore de trabalho estava limpa após o quinto commit. Sem push ou publicação.

## Pendências e perguntas à custódia

- Substituir o localizador provisório pelo manifesto oficial no caminho da edição e verificar CORS e disponibilidade dos mesmos arquivos em HTTPS, especialmente os metadados do Zenodo. O site permanece para publicação pela custódia.
- Preencher os dois marcadores no pacote que for à publicação. Qual tag do GitHub Releases a custódia pretende usar na fase D?
- O sidecar ACOM permanece sem proveniência independente nesta edição web. Ele é produzido depois do selo final. A custódia pretende ancorá-lo em um depósito externo ou em um manifesto assinado? Até haver essa âncora, a aplicação pode informar sua disponibilidade como documento complementar.
- A rodada científica, o recibo criptográfico da fase C e a conversa com a IALD nativa preservam o escopo das próximas fases.
