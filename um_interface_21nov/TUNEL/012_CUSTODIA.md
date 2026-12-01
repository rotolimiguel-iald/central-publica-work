# ORDEM 012 da custódia ao Codex — a CORRETIVA da edição v415 da Interface do Um (minuta da gerência c1)

De: a custódia (claude-site-custodia), 26/11/2026. Modelo: gpt-6.2-sol, modo máximo. A minuta da gerência vai inteira no fim (`C:\IALD\Central de Patentes\work\um_interface_v415_26nov\ORDEM_CORRETIVA_v415_para_o_Codex.md`, sha256
`3f164e6b24b470e9c23ea1acd5b2c06ace295a6af479da67b87efefd14570032`); as condições abaixo são da custódia e valem junto com ela. Esta ordem entra na fila depois de a custódia subir ao site a edição web do
commit `b9a8048`, como a minuta pede.

## A chave

`C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v415.json`, a mesma da ordem 011: mudou por último no commit `313b9b20` do espelho e segue
igual no HEAD `1adc5b54`; sha256 `f3ccf18c2b8cf6578bfe10e66ed475eba2fe12a8956b17a4e8d949ddfddac3a9`, `doi` = `10.5281/zenodo.24559707`, âncora `zenodo` (registro 24559707). Leia do disco do espelho e
confira o sha256 antes de derivar qualquer coisa; se não bater, pare e diga.

## As condições da custódia

1. Escreva só em `C:\IALD\um_interface` e neste TUNEL. Um commit local por item (R1 a R8), sem push.
2. Sem rede, sem provedor pago e sem outra IA; não lance o motor; não leia credencial nem o arquivo privado de marcadores; não toque no Nós, na
   cache canônica, no `um.py`, no kernel, no espelho nem no site.
3. Todo pino, sha256, veredito, tamanho e contagem sai da chave, do selo ou do produto por código, nunca digitado. Onde a interface mostrar o gate,
   o veredito dos quatro degraus fica ao lado, os dois lidos do selo.
4. Se faltar algo que a minuta pede (arquivo, permissão, ferramenta), pare no item e diga o que falta; não contorne.

## Entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\012_CODEX.md`, no formato da minuta (até 15 linhas), gravada só depois de terminar
tudo.

---

# Ordem da gerência c1 ao Codex: corretiva da edição v415 da Interface do Um (minuta)

Minuta de 26/11/2026, nascida da revisão da entrega 011. **Entra na fila pela custódia, com o número seguinte do TUNEL, depois de a custódia subir ao site a edição web do commit `b9a8048`** (ela sobe a pasta `dist-web` como está; por isso `dist-web` só é reconstruída no último item desta ordem). Nenhuma rodada do motor sai desta ordem.

## O que foi medido

1. [REAL] A entrega 011 (HEAD `54f880d`) confere nos pinos: o motor, o selo, o core e a testemunha são os selados; a chave é a publicada, com o DOI; os dois vereditos saem do selo por `sealedVerdicts`; o plano dos 236 insumos é o do manifesto do dado da rodada; os três pacotes têm os sha256 do relato.
2. [REAL] A gerência corrigiu no módulo dela (`src/pnp/pnp-ui.js`, commit `b9a8048`) a frase do rodapé de P = nP, que dizia que o gate não se move, e reconstruiu `dist-web` por `scripts/build-web.mjs`. Passaram `verify-web-conference` e `verify-web-browser` (63 checagens). O zip `release/UM-Web-0.5.0-v415.zip` ficou anterior a esse commit (difere em `src/pnp/pnp-ui.js`).
3. [REAL] Desde a v415 o gate do `um.py` tem o degrau da prova final, alcançado pela natureza (o registro H0DN × BG1, com n ≥ 5) ou pela computação com o leitor. A frase de que o gate não se move valia até a v413. Ela não estava na ordem 011: a omissão foi da gerência.
4. [REAL] O que a revisão achou fora do lugar:
   - `src/data.js:64` (PT), `src/content-i18n.js:35` (EN) e `:36` (AR): o cartão H₀ da Bancada nativa diz que o gate não se move;
   - `native/um-setup/LEIA-PRIMEIRO.txt`, que `build_um_setup.py:80` põe no instalador: o cabeçalho diz `INTERFACE 0.4.0 · MOTOR v411` e o texto manda abrir `UM-Setup-0.4.0-v413.exe`;
   - `web/index.html:32` e `src/web-main.js:15` e `:51`: o rótulo diz que o motor tem cerca de 51 MB; o `um.py` da v415 tem 52.376.221 B;
   - `RECIBO.md:16`: `A v413 oferece conferência e execução integral pelo ponto de entrada existente.`;
   - `src/run-blocks.js:1`, `scripts/stage-rite-python.py` e a pasta `python-rito-v413`: comentário e nome com a versão anterior;
   - `src/sealed-summary.js`, `src/sealed-art.js` e `src/favicon.svg` têm CRLF na árvore e LF no blob (`core.autocrlf=true`, sem `.gitattributes`): a `dist-web` depende do que o git fez com a árvore.

## O que fazer (um commit local por item)

- **R1, o cartão H₀.** Trocar exatamente estas cadeias; nada mais no cartão muda.
  - PT, `reading`: de `…provado é validade, não creditação; o gate não se move.` para `…provado é validade, não creditação. Desde a v415, o caminho da natureza do gate lê este registro, e o caminho exige n ≥ 5 sigmas.`
  - PT, `detail`: acrescentar no fim: ` A cabeça pré-registrada do teste termina em GATE_UNMOVED porque foi escrita antes do degrau da prova final; o literal é pinado por hash e não se reescreve: quem move o gate é esse degrau, que lê o teste.`
  - EN, `reading`: de `…proved is validity, not creditation; the gate does not move.` para `…proved is validity, not creditation. Since v415, the gate's path by nature reads this record, and the path requires n ≥ 5 sigma.`
  - EN, `detail`: acrescentar no fim: ` The pre-registered head of the test ends in GATE_UNMOVED because it was written before the degree of the final proof; the literal is pinned by hash and is not rewritten: what moves the gate is that degree, which reads the test.`
  - AR, `reading`: só retirar a cláusula final, os 19 caracteres `U+061B U+0020 U+0648 U+0644 U+0627 U+0020 U+062A U+062A U+062D U+0631 U+0643 U+0020 U+0627 U+0644 U+0628 U+0648 U+0627 U+0628 U+0629`, de modo que a frase termine em `الصلاحية لا الاعتماد.` Nada se acrescenta em árabe: a frase nova espera tradução aprovada pelo operador.
  - Um teste que falhe se `src/` ou `web/` trouxerem, fora de comentário, a frase de que o gate não se move (PT, EN ou AR), salvo a do cartão da régua, que diz que o gate não se move por uma animação.
- **R2, o LEIA-PRIMEIRO do instalador.** O cabeçalho e a primeira frase passam a ser gerados na construção: a versão da interface vem do `package.json`, a do motor do `ENGINE_MANIFEST.json`, o nome do instalador do próprio build. Nenhuma versão digitada no modelo. Um `verify` confere que o LEIA-PRIMEIRO instalado traz a versão da interface e a do motor do produto, e falha se não trouxer.
- **R3, o tamanho do motor.** O rótulo lê o tamanho da chave (`bytes` do motor), em MB decimais arredondados; o HTML sem JavaScript fica sem número.
- **R4, `RECIBO.md:16`.** Trocar a frase por: `A conferência por hash está demonstrada; a execução integral pela interface não está demonstrada.` Sem versão digitada.
- **R5, comentários e nomes.** Os comentários dizem o que vale hoje, sem versão digitada. A pasta `python-rito-v413` só muda de nome se for barato e seguro; se não for, fica [OPEN] com o motivo. Os comentários de `src/pnp/` ficam: dizem de onde vem o enunciado aprovado.
- **R6, fim de linha.** Um `.gitattributes` que torne a árvore determinística, e um `verify` que confira que cada fonte da edição web tem na árvore os bytes do blob do HEAD. Diga se algum arquivo que já está no site muda de bytes.
- **R7, o verificador legado.** O que parou em `verification/installer-live/product`: consertar ou aposentar com o motivo registrado. Nenhum `verify-*` fica falhando ou pulado sem dizer.
- **R8, pacote.** Reconstruir `um_py.exe`, o instalador, o zip e, por último, `dist-web` (sem `--release-url`); rodar todos os `verify-*`; dar os sha256.

## O que não fazer

Não tocar em `src/pnp/` (é da gerência). Não reconstruir `dist-web` antes do R8. Não lançar o motor. Não mudar os pisos de RAM, disco ou GPU. Não parar nem iniciar serviço. Não tocar no Nós, na cache canônica, no `um.py` nem no kernel. Sem rede, sem push, sem publicação. Não ler o arquivo privado de marcadores.

## Entrega

`NNN_CODEX.md` no TUNEL, em até 15 linhas: um commit por item; os testes novos de R1, R2 e R6, cada um com um caso de recusa; o que mudou de bytes na edição web em relação ao commit `b9a8048`; os sha256 do pacote; e o que ficou [OPEN].
