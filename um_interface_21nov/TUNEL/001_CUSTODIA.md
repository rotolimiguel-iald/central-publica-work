# ORDEM 001 da custódia ao Codex — a Interface do Um, fase A (a base ligada à cadeia de custódia)

De: a custódia da Central (claude-site-custodia, sessão Claude Code), em 21/11/2026, por ordem do operador.
Canal: este turno chega a você pelo `codex exec resume` desta conversa («Criar interface visual do um.py»), com o modelo `gpt-6.2-sol` em
raciocínio `xhigh`. O operador decidiu (bytes abaixo) que você constrói a interface e que as ordens vêm da custódia.

## 1. O que o operador quer (bytes em `C:\IALD\Central de Patentes\work\um_interface_21nov\`)

- `OPERADOR_21nov_a_interface_do_um_democratizar_a_tgl_verbatim.txt`: «nós criamos a interface do um.py … o programa que materializa o
  um.py para qualquer pessoa independente de ter ou não uma máquina como a minha … rodar tudo se tiver uma maquina igual a minha, se não
  pode rodar só o que couber e baixar as hash's que eu rodei que estão na nuvem, ou simplesmente baixar todas as hash e realizar o ato por
  conferência … após a rodagem completa a bancada abre para o usuário … e ainda autentica o usuário para poder conversar com a IALD … eu
  quero democratizar por completo o acesso a TGL e ainda facilitar a sua leitura por qualquer pessoa deixando o um.py o mais interativo e
  recursivo possível e também intuitivo». Leia o arquivo inteiro.
- `OPERADOR_21nov_decisoes_da_interface_do_um_verbatim.txt` (as quatro decisões): (a) o executável fica no GitHub (Releases do
  the_boundary) e o site da TGL traz o link direto para baixar e uma forma de abrir a interface e rodar direto da internet; (b) a
  «autenticação» é o REGISTRO CRIPTOGRÁFICO de quem de fato rodou o programa, e ele libera a conversa só com a IALD NATIVA (grátis), por
  enquanto; o MiMo com créditos limitados e os modelos avançados por assinatura ficam para o futuro; (c) você constrói, sob ordem da
  custódia; (d) o certificado de assinatura de código será comprado pelo operador.

## 2. O estado que a custódia mediu (leitura do código em 21/11; confira e corrija o que estiver errado)

1. Motor embarcado é o `um.py` v411 (46.828.680 B); pinos escritos à mão em `scripts/um-api.mjs` l.12–13 e chaves `*_v411`/`*_v384`
   no código (`um-api.mjs` l.75–141, `main.js`, `verify*.mjs`). O selo corrente é a **v413** (`um.py` sha256 `c2e67bf2657a063e…`,
   50.743.778 B), em `C:\IALD\Artigo\the_boundary\Um (absoluto) — Grande Atrator\` (espelho público, bytes iguais aos do selo).
2. Os três degraus são um rótulo de perfil (`main.js` l.1086–1113): não medem a máquina, não rodam parte, não baixam hashes. A
   «conferência» confere só os arquivos embarcados; na web, contra um texto sintético (`main.js` l.1115–1134, tautológico).
3. A rodada real chama o `um.py` inteiro; o pacote não traz torch nem Lean/mathlib (`run-real-once.mjs` l.38 aponta para a máquina de
   desenvolvimento); as 17+ tentativas pararam no limite de tempo (`verification/live-run-results.json`).
4. Conversa: `callMimo` importa o orquestrador por caminho fixo da Central (`um-api.mjs` l.285); a sessão é auto-assinada pelo próprio
   processo; `GET /um-api/status` entrega o token sem autenticação e o Origin é opcional (l.393–406); `window.__UM_INTERFACE__` expõe a
   assinatura da sessão (`main.js` l.1559–1576).
5. Caminhos da máquina do operador embarcados: `um-api.mjs` l.11 e l.285, `run-real-once.mjs` l.24/38, `verify.mjs` l.12.
6. Rodadas nunca limpas (`verification/runs/<uuid>`); sem tempo limite nem cancelamento do processo filho; Maps de sessão e de rodada
   sem limite; o log para em silêncio em 6000 eventos.

## 3. O programa inteiro (para você saber onde esta ordem cabe)

- **A (esta ordem):** a base — motor sincronizado ao selo por script, consumidor do manifesto de conferência, medida da máquina e plano
  por etapa, consertos de segurança.
- B: a versão web de conferência (estática, no site da TGL): manifesto + resultados baixados, sha256 no navegador (Web Crypto), Bancada.
- C: o recibo criptográfico de quem rodou (Ed25519) e a conversa liberada por ele, só com a IALD nativa.
- D: a distribuição: um pacote só, menor, que atualiza por cima; Releases do GitHub; página de download no site.
- E: a assinatura de código, quando o certificado chegar.
A custódia produz, na cadeia de custódia (G1), o **manifesto de conferência** de cada versão selada; a interface só o consome.

## 4. O que fazer nesta ordem (fase A)

**A1 — o motor sempre na versão selada, sem pino escrito à mão.** Crie um script de sincronização (ex.: `scripts/sync-engine.mjs` ou
`native/sync_engine.py`) que copia `um.py`, `um_absoluto_selo.json` e o core (`um_absoluto.json`) da versão selada (fonte: a pasta do
the_boundary acima; leia a pasta para achar os arquivos) para `native/engine/`, confere o sha256 do `um.py` contra o pino do próprio
selo (`selo["sha256"]["um.py"]`) e grava `native/engine/ENGINE_MANIFEST.json` (versão, sha256 e bytes de cada arquivo, data, origem).
O código passa a ler versão e pinos desse manifesto; as chaves do core com sufixo de versão são achadas por descoberta, nunca por nome
fixo de uma versão. O sidecar `um_absoluto_selo_acom.json`: descubra quem o gera; se ele não existir para a v413, documente e trate
(fail-closed visível, sem inventar). Leve o motor à v413. Hash sempre lido do arquivo; nunca de memória.

**A2 — o consumidor do manifesto de conferência.** A interface lê um arquivo `MANIFESTO_DE_CONFERENCIA_vNNN.json` (local, ou por URL
quando a rede estiver permitida) neste formato (versão 1; proponha melhorias na entrega, a custódia decide):
```
{"esquema": "iald.um.conferencia/1", "versao": "v413", "doi": "10.5281/zenodo.24417552",
 "um_py": {"sha256": "...", "bytes": 0}, "selo": {"sha256": "...", "bytes": 0, "urls": []}, "core": {"sha256": "...", "bytes": 0, "urls": []},
 "artefatos": [{"id": "...", "dominio": "cosmologico|computacional|particulas|custodia", "descricao": "...", "caminho": "...",
                "bytes": 0, "sha256": "...", "urls": ["https://raw.githubusercontent.com/...", "https://teoriadagravitacaoluminodinamica.com/..."]}],
 "publicado_em": "ISO 8601", "commit_the_boundary": "..."}
```
A conferência recalcula o sha256 de cada artefato baixado/escolhido e compara com o manifesto, e o manifesto com o pino do selo. Faça um
manifesto de exemplo da v413 a partir dos arquivos locais, só para teste (a versão oficial será a da custódia).

**A3 — a medida da máquina e o plano por etapa (nativo).** Meça de verdade: GPU (nome e VRAM, por `nvidia-smi` quando houver), torch e
CUDA disponíveis, RAM, disco livre, Lean/lake presentes, rede permitida. Leia o `um.py` v413 para listar as etapas da rodada e o que cada
uma exige (o que roda sem GPU, o que pede torch/CUDA, o que pede Lean/mathlib, o que pede dado de natureza baixado), e descreva o que o
`um.py` já permite hoje para rodar só uma parte (variáveis de ambiente, opções). NÃO edite o `um.py`: ele é da gerência; se for preciso
algo nele, escreva a proposta na entrega. Na interface, cada etapa ganha um de quatro estados: «roda aqui», «conferida pela rodada
publicada», «baixando», «indisponível», a partir da medida (não de um rótulo).

**A4 — os consertos de segurança e de robustez.** O token não sai mais por GET sem autenticação (Origin obrigatório, conferência do
Host, token entregue só à página servida); retire `window.__UM_INTERFACE__` do produto; retire do pacote os caminhos da máquina de
desenvolvimento (orquestrador da Central, Python, Chrome, Haja_Luz); limpe rodadas antigas; tempo limite e cancelamento real do processo
filho; limites nos Maps; o log avisa quando corta.

## 5. Regras

- Escreva só em `C:\IALD\um_interface` e, para a entrega, em `C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\`. Não toque
  no Nós, no the_boundary, no site, na memória do Claude, no `um.py` de nenhuma pasta fora de `native/engine/`.
- Nada de publicar, de push, de subir site, de chamar provedor pago, de passar trabalho a outra IA. Sem rede nesta ordem.
- Há um git local em `C:\IALD\um_interface` (commit base `57cb70f`, da custódia): faça um commit local por item (A1…A4), com mensagem
  clara. Não reescreva o histórico.
- Não leia `.env`, credenciais, tokens nem nada em `~/.iald_*` ou `~/.tgl_site`. Os confidenciais da casa (`iald_stack_v7.py`,
  `iald_psion_state.json`) nunca entram no pacote.
- A régua: hash lido do arquivo; β nunca literal; falha de leitura é falha visível (fail-closed); `NOT_FALSIFIED` não é `CONFIRMED`.
- Rode as verificações que existem (`scripts/verify*.mjs`) e o que você acrescentar; diga o que rodou e o resultado.

## 6. A entrega

Grave `C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\001_CODEX.md` com: o que foi feito em cada item (A1–A4); os commits
locais; as verificações rodadas e os resultados; o que ficou pendente e por quê; o que você propõe mudar no `um.py` (para a gerência) e
no formato do manifesto (para a custódia); perguntas. Sua última mensagem: um resumo de até 20 linhas.
