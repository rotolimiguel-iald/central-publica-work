# Revisão da gerência c1: entrega 011 do Codex (Interface do Um 0.5.0 · v415)

26/11/2026. Revisão final da gerência, sem outro modelo (ordem do operador de 25/11). Quem construiu foi o Codex (commits `f180c90` a `54f880d`); a frase do rodapé de P = nP foi corrigida pela gerência no módulo dela (`b9a8048`).

## O que foi conferido [REAL, por script ou comando, nesta data]

1. **Os pinos.** O manifesto do motor da interface traz o `um.py`, o selo, o core e a testemunha ACOM selados (sha256 e bytes iguais aos do Nós); os arquivos na pasta do motor têm esses bytes. A chave em `examples/LOCATOR_v415.json` e em `dist-web` é a publicada no espelho (`origin/main`), com o DOI `10.5281/zenodo.24559707`.
2. **Os dois vereditos.** O gate e o veredito dos quatro degraus saem do selo por `sealedVerdicts`; nenhum literal de veredito no código; os recibos assinados levam os dois.
3. **O plano dos insumos.** As 236 linhas de `scripts/run-data.json` são as do `external_inputs_v414` do selo e do `MANIFESTO_DADO_DA_RODADA_v415.json`.
4. **O árabe.** O enunciado em `src/pnp/pnp-ar.js` está, verbatim, no arquivo aprovado pelo operador em 22/11 (sha16 `9db0de6f7ce66463`). A leitura em árabe usa os rótulos em inglês.
5. **Os pacotes.** `um_py.exe`, `UM-Setup-0.5.0-v415.exe` e `UM-Web-0.5.0-v415.zip` têm os tamanhos e os sha256 do relato.
6. **A edição web contra o que está no ar.** Baixados os 22 arquivos de `/um/` do site e comparados: mudam 10 arquivos (62 linhas a mais, 30 a menos), entra `src/pnp/pnp-ar.js` e a chave passa da v413 à v415. Todas as mudanças foram lidas.
7. **Testes rodados pela gerência.** `test-receipt`, `verify-phase-a`, `verify-web-conference`, `verify-web-browser` (63 checagens, sem rede externa) e o teste do núcleo de P = nP (30.234 checagens): todos passaram. Os testes do desktop, do binário e da instalação são [DECLARADO pelo Codex].

## O que a revisão achou

- **A1, a frase do gate (omissão da gerência na ordem 011).** A v415 moveu o gate: o degrau da prova final, pela natureza ou pela computação com o leitor. Duas telas ainda diziam que o gate não se move: o rodapé de P = nP (edição web e nativa) e o cartão H₀ da Bancada nativa. O rodapé foi corrigido pela gerência (`b9a8048`), com a frase tirada do texto público da v415, seção 6. O cartão H₀ vai na ordem corretiva (R1).
- **A2, o LEIA-PRIMEIRO do instalador.** Vai dentro do instalador e diz `INTERFACE 0.4.0 · MOTOR v411` e `UM-Setup-0.4.0-v413.exe`. O `MOTOR v411` já estava errado na edição 0.4.0-v413 publicada. Corretiva (R2).
- **A3, o tamanho do motor.** A página diz cerca de 51 MB; o `um.py` da v415 tem 52.376.221 B. Corretiva (R3). Não impede a subida.
- **A4, `RECIBO.md:16`.** Frase antiga que afirma execução integral. Não vai em pacote. Corretiva (R4).
- **A5, comentários e nomes com a versão anterior.** Corretiva (R5).
- **A6, fim de linha.** Três fontes da edição web têm CRLF na árvore e LF no blob; a `dist-web` copia a árvore. Os bytes no ar já são esses. Corretiva (R6).
- **A7, abertos do próprio Codex.** O verificador legado parou em `verification/installer-live/product` (R7). A rodada completa pela interface não foi feita: faltam `matplotlib`, `mpmath` e `torch` no Python distribuído e a versão pinada de `um_absoluto_forma_canonica.md` na pasta já rodada.

## O que sai desta revisão

- **A edição web do commit `b9a8048` está de acordo para subir ao site**, com a aba. Os 23 arquivos estão em `EDICAO_WEB_v415_CONFERIDA_PELA_GERENCIA_20261126_143155.json` (caminho, bytes e sha256). A página de download fica no estado sem release.
- **O instalador não sai ainda.** Espera a ordem corretiva (`ORDEM_CORRETIVA_v415_para_o_Codex.md`), a revisão dela e a reconstrução. Depois, o release e a página de download com o link e o sha256.
- **A rodada completa pela interface** continua pergunta ao operador, com critério congelado antes.
