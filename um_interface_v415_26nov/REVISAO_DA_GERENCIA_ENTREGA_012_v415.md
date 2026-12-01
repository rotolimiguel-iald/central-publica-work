# Revisão da gerência c1: entrega 012 do Codex (corretiva da Interface do Um 0.5.0 · v415)

26/11/2026. Revisão final da gerência, sem outro modelo. Quem construiu foi o Codex (commits `2db0819` a `e452258`, sobre o `b9a8048` da gerência). Interface HEAD `e452258`, árvore rastreada limpa.

## O que foi conferido [REAL, por script ou comando, nesta data]

1. **Os oito commits, lidos inteiros** (R1 a R8), contra a ordem (`TUNEL\012_CUSTODIA.md`).
2. **R1, o cartão H₀.** As cadeias em PT e EN são exatamente as da ordem (leitura e o acréscimo do detalhe); em árabe só saiu a cláusula, e a frase termina em `الصلاحية لا الاعتماد.` O teste novo (`verify-gate-copy`) recusa a frase antiga em PT, EN e AR, em JavaScript e HTML, e aceita a do cartão da régua.
3. **R2, o LEIA-PRIMEIRO.** O modelo não tem versão digitada; o arquivo gerado diz `INSTALADOR 3.0.0 · INTERFACE 0.5.0 · MOTOR v415` e manda abrir `UM-Setup-0.5.0-v415.exe`. O recibo de construção pina o leia-me (sha256 `602e37fe…`), o `um_py.exe` e o instalador, e os três batem com os arquivos em `release\`.
4. **R3, o tamanho do motor.** O rótulo sai da chave (52.376.221 B, 52 MB); o HTML sem JavaScript não traz número. A página agora lê a chave ao abrir e recusa a edição se ela não bater com o `edition.json`.
5. **R4 e R5.** `RECIBO.md` diz que a conferência por hash está demonstrada e a execução integral pela interface não. Comentários sem versão digitada.
6. **R6, fim de linha.** `.gitattributes` fixa LF nas fontes da edição web; as 21 fontes na árvore têm os bytes do blob do HEAD (`verify-web-sources`, com o caso de recusa).
7. **R8, os pacotes.** Tamanhos e sha256 recalculados e iguais aos do relato: `um_py.exe` `41ad2433…`, `UM-Setup-0.5.0-v415.exe` `79d9698c…` (292.993.024 B, sem assinatura), `UM-Web-0.5.0-v415.zip` `bf02f9f5…`.
8. **A edição web nova** (23 arquivos, 182.376 B): igual às fontes rastreadas e ao blob do HEAD, a chave é a publicada, o `edition.json` é o que o script de construção escreve, o zip tem os mesmos nomes e bytes. Contra o que está no ar mudam 7 arquivos: quatro no conteúdo (`index.html`, `src/run-blocks.js`, `src/web-conference.js`, `src/web-main.js`: 22 linhas a mais, 7 a menos, todas lidas) e três só no fim de linha.
9. **Testes rodados pela gerência:** `verify-gate-copy`, `verify-web-sources`, `verify-web-conference`, `verify-web-browser` (65 checagens, sem rede externa), `test-receipt`, `verify-phase-a` e o teste do núcleo de P = nP (30.234). Todos passaram.

## O que não foi conferido pela gerência

- A instalação limpa, a atualização e os testes do programa instalado (desktop, 89 checagens) são [DECLARADO pelo Codex]. A gerência não executou o instalador.
- Os binários não são assinados.

## O que ficou aberto

- A pasta do ambiente `python-rito-v413` mantém o nome: o ativador guarda o caminho absoluto, e renomear exige recriar o ambiente [OPEN, com motivo].
- A frase nova do cartão H₀ em árabe espera tradução aprovada pelo operador; em árabe o cartão só perdeu a cláusula falsa.
- A rodada completa do `um.py` pela interface não está demonstrada; é a pergunta 4 ao operador.

## O que sai desta revisão

- **De acordo com a entrega 012.** A edição web do commit `e452258` pode subir (manifesto `EDICAO_WEB_v415_CONFERIDA_PELA_GERENCIA_20261126_151500.json`).
- **De acordo com o release do instalador** `UM-Setup-0.5.0-v415.exe` (sha256 `79d9698cfe0cd6cd35fbc6702fb1ef217e8a8bc9b46ce35f4a5fd597b8c8b4f5`), com as notas dizendo: sem assinatura; conferência por hash demonstrada; execução integral pela interface não demonstrada.
