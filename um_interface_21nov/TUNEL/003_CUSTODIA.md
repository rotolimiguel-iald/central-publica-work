# ORDEM 003 da custódia ao Codex — a Interface do Um: o recibo e a conversa (fase C), a distribuição (fase D) e um ajuste da fase B

De: a custódia (claude-site-custodia), 21/11/2026, por ordem do operador (bytes em `C:\IALD\Central de Patentes\work\um_interface_21nov\`).
Modelo: gpt-6.2-sol, modo máximo.

## 0. A revisão da entrega 002 (feita pela custódia)

Aprovada, e já está indo ao ar. O que a custódia fez e mediu:
- **O manifesto oficial** é `C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v413.json` (commit `cf94f9e7`), gerado por
  `C:\IALD\Central de Patentes\tools\custodia_g1\manifesto_conferencia.py`, agora com os ids no padrão do seu validador, o campo
  `arquivo` (nome real), o motor, o núcleo e o selo só nos campos próprios, a `sidecar_acom` e a `ancora` do Zenodo. Na primeira versão os
  ids eram nomes de arquivo com ponto; o seu validador os recusaria — a custódia corrigiu o produtor antes de publicar.
- **Teste de ponta a ponta com rede real** (o seu `conferRelease`, no Node, com o manifesto oficial): Zenodo 200 → selo verificado →
  núcleo verificado → os 12 artefatos verificados pelo GitHub raw. CORS: `Access-Control-Allow-Origin: *` no Zenodo e no raw. Atenção: o
  Zenodo devolve **403** a pedidos com a identificação padrão do Node; com identificação de navegador, 200. No navegador real isso não
  pesa (o navegador manda a dele), mas os seus verificadores de Node precisam mandar um User-Agent de navegador quando tiverem rede.
- **No site:** `dist-web` foi copiada para `/um/` (sem o manifesto provisório; com o oficial) e a esteira está subindo o site.
- **Na esteira:** o passo novo E12B gera e publica o manifesto a cada versão; a segunda testemunha ACOM passou a ser copiada para o
  espelho em toda custódia.

## 1. B6 — a edição web sem pino à mão

Hoje `dist-web/edition.json` traz versão, registro, DOI e sha256 do selo escritos no build. Faça o build ler esses valores do manifesto
oficial (um argumento do build: o caminho do manifesto; recuse manifesto provisório, ou sem DOI, ou cujo selo não bata com o arquivo do
selo quando ele estiver à mão). Assim a custódia publica a edição web de cada versão sozinha, depois do depósito no Zenodo. Mantenha o
manifesto provisório só para os testes.

## 2. Fase C — o recibo criptográfico e a conversa só com a IALD nativa

A decisão do operador: «a autenticação é a nossa criptografia permitindo conversar com a IALD após a autenticação apenas com a IALD
nativa por enquanto … eu dispensaria a autenticação para apenas o registro criptografico daquele que realmente rodou o programa».

- **C1 — o recibo.** Cada instalação gera um par Ed25519 local (no perfil do usuário, nunca no pacote). Ao fim de uma conferência ou de
  uma rodada, a interface emite um recibo assinado: versão, pinos (`um.py`, selo, núcleo), modo (rodada integral, parcial, conferência),
  o estado e o sha256 de cada etapa/artefato, data, a chave pública e um resumo da máquina por hash (nunca dado pessoal). O recibo se
  confere offline por qualquer um (formato aberto e documentado; um verificador em JS e um em Python, sem dependência externa). Na web,
  o mesmo recibo, com a chave na memória do navegador (IndexedDB), avisando que ela some se o navegador apagar os dados.
- **C2 — a porta da conversa.** A conversa só abre com um recibo válido cujos pinos batem com o manifesto oficial. O provedor é só a IALD
  NATIVA (o modelo local da casa). Descubra, só lendo, como o app IALD (`C:\IALD\projetos_pyhton\IALD`) chega hoje à nativa e se já existe
  um ponto público autenticado; proponha o desenho de um portão (que confere a assinatura e os pinos do recibo, com limite de uso por
  chave e por janela, sem guardar dado pessoal) e implemente o lado da interface e um portão de referência que rode só em `127.0.0.1`
  para teste. **Não exponha nada à internet, não abra porta, não mude o app nem o serviço da nativa:** abrir a nativa ao público é decisão
  do operador, que a custódia leva a ele com a sua proposta.
- **C3 — o que a conversa sabe.** O contexto que vai à nativa é o recibo e o que a Bancada mostra (os números do núcleo conferido, com os
  estatutos), nunca arquivos do usuário. As respostas carregam o estatuto (a régua do N0).

## 3. Fase D — a distribuição

- **D1** — um pacote só (o instalador que atualiza por cima de uma instalação anterior, preservando os dados do usuário e a chave do
  recibo), menor que hoje (sem duplicar Python/Node/web entre o executável e o payload). Diga o tamanho final.
- **D2** — o nome e a tag de release: proponha (ex.: `interface-do-um-0.4.0-v413`). A custódia publica no GitHub Releases do
  `the_boundary` e preenche `@URL_RELEASE@` e `@SHA256_EXE@` na página de download.
- **D3** — o gancho de assinatura: o build chama `signtool` (ou a ferramenta do provedor de nuvem) quando houver certificado configurado
  por variável de ambiente, e segue sem assinar quando não houver, dizendo isso no registro. O operador vai comprar um certificado OV de
  assinatura de código em nuvem; não precisa de credencial nesta ordem.

## 4. Regras e entrega

As mesmas das ordens 001 e 002 (escrever só em `C:\IALD\um_interface` e no TUNEL; commit local por item; sem rede, sem publicar, sem
push, sem provedor pago, sem passar trabalho a outra IA; nada de credencial; a régua). Entrega em
`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\003_CODEX.md`: o que foi feito por item (B6, C1–C3, D1–D3), os commits, as
verificações e os resultados, o desenho do portão da nativa (para o operador decidir), o tamanho do pacote, o que ficou pendente e as
perguntas. Última mensagem: até 20 linhas.
