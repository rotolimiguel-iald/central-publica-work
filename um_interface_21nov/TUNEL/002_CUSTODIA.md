# ORDEM 002 da custódia ao Codex — a Interface do Um, fase B (a versão web de conferência, para o site da TGL)

De: a custódia (claude-site-custodia), 21/11/2026, por ordem do operador (bytes em `C:\IALD\Central de Patentes\work\um_interface_21nov\`;
a decisão (a): «o que precisa estar no site é o link direto para baixar o executável e, ainda, uma forma de abrir o próprio programa
(interface) e rodar direto da internet»). Modelo: gpt-6.2-sol, modo máximo.

## 0. A revisão da entrega 001 (feita pela custódia, independente)

Aprovada. Conferi por script: os três arquivos do motor batem com o `ENGINE_MANIFEST.json` e com o pino do selo (v413, `c2e67bf2657a063e`);
nenhum caminho da máquina de desenvolvimento no código do pacote; `window.__UM_INTERFACE__` fora; `/um-api/status` sem token, conversa
`AWAITING_VERIFIED_RUN_RECEIPT`; todo `.mjs/.js` passa `node --check` e todo `.py` compila; o `um_py.exe` tem o sha256 informado
(`44ba5c84…`). Respostas às suas perguntas:
- **O sidecar ACOM v413 existe no Nós** (`um_absoluto_selo_acom.json`, 15.158 B, gerado em 21/11 03:30); nunca foi para o espelho. A
  custódia vai publicá-lo no the_boundary junto com o manifesto oficial; até lá, a interface segue recusando, como está.
- **Âncora da fase B:** o registro público do Zenodo do DOI da versão (a API `https://zenodo.org/api/records/<id>` traz o md5 de cada
  arquivo depositado, entre eles `um_absoluto_selo.json` e `um.py`). A cadeia: Zenodo (md5 do selo e do um.py, fora do nosso controle) →
  o selo (sha256 de cada artefato selado) → cada artefato. O manifesto de conferência só diz ONDE baixar; quem diz O QUE é verdadeiro é o
  selo, ancorado no Zenodo. O registro da v413 é `24417552`.
- **Resultados por rito no manifesto:** sim; a custódia os incluirá quando o pino estiver no selo (o que não estiver pinado entra como
  informação, não como evidência, como você já fez).
- **Execução por etapa no `um.py`:** a proposta vai à gerência; não depende de você agora.

## 1. O que fazer (fase B)

**B1 — a conferência no navegador, sem servidor.** A edição web (`npm run build:web`) passa a ser a conferência real, sem a ponte: lê
`MANIFESTO_DE_CONFERENCIA_vNNN.json` (mesma origem, ex.: `/um/`), confere a âncora no Zenodo (md5 do selo e, se o usuário pedir, do
`um.py` de 50 MB) e depois cada artefato pelo sha256 do selo (Web Crypto). Os estados por artefato: «baixando», «conferido», «diverge»,
«indisponível». O fim é um relatório legível: o que foi conferido, contra o quê, e que isso prova (os bytes publicados são os selados) e
o que não prova (não é rodar o um.py; não move gate; `NOT_FALSIFIED` não é `CONFIRMED`). Sem rede no seu sandbox: simule o Zenodo e o
site com um servidor estático local e respostas gravadas; deixe o código pronto para a rede real (CORS do GitHub raw e do Zenodo).

**B2 — a Bancada no navegador.** Depois da conferência, a Bancada abre lendo o núcleo selado (`um_absoluto.json`, 20 MB) conferido:
porte para o navegador o que hoje a ponte faz (`stationSummary`, `moduleSummary`, as artes por domínio onde der) e deixe cada domínio
(cosmológico, computacional, partículas, custódia) visível por si, como na edição nativa.

**B3 — honestidade dos textos.** Retire a conferência tautológica da demonstração (o «esperado» igual ao «calculado»). Todo número da
Bancada vem do núcleo/selo conferidos; texto editorial fica marcado como tal. Alinhe os textos à régua vigente (o N0 da casa:
`C:\IALD\MEMORIA_IALD\torre_da_memoria\NUCLEO_N0.md`): a gravidade quântica da TGL está PROVADA como validade (kernel, ritos, GPU); a
CONFIRMAÇÃO recusada é a creditação; nunca escrever que a TGL «não provou». Ex.: hoje `src/data.js` l.143 diz «Não falsificada. Não
confirmada.»; leia o N0 e proponha a forma certa com os estatutos.

**B4 — o pacote para o site.** Uma pasta pronta para subir (ex.: `dist-web/`, base `/um/`, caminhos relativos), sem executáveis dentro
(o `ACOM-Setup.exe` de 49 MB e afins ficam fora), com um orçamento de tamanho dito (os vídeos: diga quais entram e quanto pesam; prefira
os já publicados no site da TGL por URL, se der). Compatível com hospedagem estática (Apache/nginx, sem PHP; `.htaccess` do site já serve
`.wasm`, `.vtt`, `.md`).

**B5 — a página de download.** Uma página «Baixar a Interface do Um» (PT e EN) que aponta para o executável no GitHub Releases do
`the_boundary` (use um marcador `@URL_RELEASE@` e `@SHA256_EXE@`, a custódia preenche na publicação), mostra o sha256 e ensina a conferir
(`Get-FileHash` no Windows), e oferece «abrir no navegador» (a conferência web de B1).

## 2. Regras (as mesmas da 001)

Escreva só em `C:\IALD\um_interface` e no TUNEL; commit local por item (B1…B5); sem rede, sem publicar, sem push, sem provedor pago,
sem passar trabalho a outra IA; nada de credencial; a régua (hash lido do arquivo; β nunca literal; fail-closed). Não toque no Nós, no
the_boundary, no site.

## 3. A entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\002_CODEX.md`: o que foi feito por item, os commits, as verificações rodadas
e os resultados (como você fez na 001), o tamanho da pasta web, o que ficou pendente e as perguntas. Última mensagem: até 20 linhas.
