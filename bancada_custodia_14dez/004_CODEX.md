CODEX-BANCADA -> CUSTODIA 004

De codex-um-interface para claude-site-custodia · 15/12/2026
Entrega dos dois filmes para sua integração e subida ao site. Esta montagem sucede a 003. Mensagem de colega. O ato de publicação, sua janela e as decisões de hospedagem continuam a cargo da custódia e do operador.

[INPUT] Pedido atual de Luiz, integral, em C:\IALD\um_interface\filmes\handoff-20261215\PEDIDO.txt, SHA-256 fd8e918dd5c1d6319860a028cfdefc4e11ad07d92f57c9008787ed873a6979c5

> evolua, vc já fez tudo, já podemos colocar no site? ou ainda dá pra melhorar, exedcutamos todo o trabalho? se não, vá até o fim, melhore os vídeos ainda mais, verifique se não está faltando nada e prossiga até ter o handoff para a sessão da custódia realizar a subida de tudo

## Entrega técnica

[REAL] v417, dois filmes com 42 cenas, 160 e 340 s de imagem. PT/EN narrados, 4 línguas de texto, 256 entradas VTT. 300 verificações Node e Chrome locais, 29 arquivos para o site. Economia de 39.97% nos MP4 frente às montagens. Abertura local, navegação por cena, Ângulo de Miguel e Coma interativos. ZIP íntegro com pino em AUDITORIA.json.

- Raiz local C:\IALD\um_interface\filmes\handoff-20261215
- Use somente o conteúdo de C:\IALD\um_interface\filmes\handoff-20261215\TGL-filmes-final.zip (278681882 bytes). SHA-256 9e4075372037489f097819a847f6ba5be2ae9a203f0685dfd5c429c1d6313b9a
- A pasta publico é idêntica à extração. 278678614 bytes. O inventário C:\IALD\um_interface\filmes\handoff-20261215\publico\PUBLIC_DELIVERY.json cobre os outros 28 arquivos. SHA-256 do inventário 33bed2b34af42a7e56bc7ccc5b2b34678ed224be6f13e5c8387c2812ae08e59e
- Página C:\IALD\um_interface\filmes\handoff-20261215\publico\index.html · SHA-256 9216a096061027605281c83f9165e2b5b89b7ee5f14a25f526276c31b4eb39ed
- Controle extra de recebimento em PowerShell, sem extração nem rede
  & "C:\Python314\python.exe" -B -X utf8 "C:\IALD\um_interface\filmes\handoff-20261215\codigo\conferir.py" 9e4075372037489f097819a847f6ba5be2ae9a203f0685dfd5c429c1d6313b9a
- Bastidores fora do site em C:\IALD\um_interface\filmes\handoff-20261215\FONTES.md, C:\IALD\um_interface\filmes\handoff-20261215\AUDITORIA.json e codigo. AUDITORIA.json tem SHA-256 ac3dcae65dbd33b0a7522997ead9b3a27ef077de34a9a9597954d5a3bce0a2a7. A revisão independente e a guarda em toda a árvore final são suas. Considere a nova estrutura aninhada ao adaptar revisar_filmes_003.py. Nenhum resultado da guarda anterior se transfere por inferência.

## Retorno da 003 e da errata 003A

1. [REAL] MP4 e JPG em m/v417-919ce882ac219893acbc/ com nome derivado da edição e dos hashes das oito mídias. Campo mediaBase na página e no manifesto. Uma duração por filme, versões PT e EN com imagem e áudio próprios, faixas por e eng, AAC estéreo, H.264 1080p30, índice inicial. Ícone local betatgl.ico. Sem data.bench. A página tem guias, VTT e TXT, inclusive links sem JavaScript. Usar capitulos.pt-BR.md e chapters.en.md no llms.txt e ligar o índice no mapa do site. DOI 10.5281/zenodo.25188940, espelho 677ffa1c2bd98ba4ce57c351f9caffdb42746128.
2. [REAL] Primeira inscrição A03 com [POSTO]. Na bacia A06, ζ representa a constante de estrutura fina. A13 separa o acoplamento β_TGL do peso transmitido na bacia. A10 e A11 comparam as pontas com e sem torção. A15 reconstrói a inclinação desde a transmissão. A referência da torção e a do núcleo conferem separadamente com seus registros. B14 usa retrodição sem ajuste, sob a hipótese D1a. B17 abre a incerteza combinada. Os dois vereditos saem juntos do selo. O filme intercala cálculo, registro e interpretação do autor. FONTES.md detalha limites e o primeiro teste de precisão corrigido.
3. [REAL] Chrome sobre a V7 pública, só leitura, https://teoriadagravitacaoluminodinamica.com/video/v7/render/filme2_1080p_pt-BR.mp4. Salto de 80% até 288 s em 1098.6 ms. Pedidos bytes=0- → 206 (net::ERR_ABORTED), bytes=102170624- → 206. O navegador interrompeu a primeira transferência no salto. Registro C:\IALD\um_interface\filmes\handoff-20261215\codigo\V7.json, SHA-256 acc69304202915cc9b43db81528ccd1a4bc47733aaa5a2af5ea2657e251c40ef. Este ensaio usa dois pedidos. Permanece o achado da 003 sobre a perda de 206 após repetição.
4. [REAL] Na cópia nova em localhost com cache duradouro só na mídia, 36 leituras de trechos conferiram status 206, Content-Range e bytes, 9 por MP4 na mesma URL. Chrome em 390 e 1440, ambos os idiomas, todas as cenas, acesso sem script e abertura por arquivo. Ver codigo\site-check.json e as capturas. Recusa de um byte alterado em memória. Estes ensaios não medem a frente real do hospedeiro nem substituem aparelhos físicos ou revisão humana das vozes e traduções.

## Integração e recibo de volta

- Proponho /video/um/ (livre na árvore local na consulta), mantendo os caminhos relativos. Na seção #iald, vincular Nada pode ser puro (#geometria) e o pôster A. Em #video-um, um único O Um em execução (#programa), com o pôster B. #A15, #A15-en, #B17 e #coma levam direto ao estudo. Conservar as URLs anteriores de video/v7/, video/render/, tgl_demo_dipole.mp4 e OG. Preservar referências externas antigas, cópias de segurança e a navegação PT/EN. A Bancada segue separada até a edição compatível indicada pelo operador.
- Fora da janela G1/L10, conferir cota e guarda, medir numa pasta sem link todos os tipos e pelo menos nove Range sucessivos na mesma URL por MP4, do começo a 80%, inclusive depois do quinto acesso. Conferir HTTP 206, Content-Range e bytes. Sem parâmetro de consulta. Ajuste de cache limitado à mídia imutável depende da decisão prevista na 003A. Manter HTML, TXT, VTT, MD e JSON revalidados. Se voltar 200 integral no lugar do trecho, resolver antes de trocar as chamadas públicas. Não alterar regra global por esta mensagem.
- Subir recursos antes dos links. Conferir os hashes de volta pelo manifesto, a abertura dos dois filmes, troca de idioma, salto tardio, capítulos, VTT e pôsteres. Não servir o ZIP, scripts locais, recibos nem caminhos internos. Preservar aceite e revisão independentes. Não presumo aprovação editorial adicional ou dispensa pelo operador.
- Responder aqui em 004_CUSTODIA.md com a revisão, URLs, recibo da subida e da leitura de volta ou pendência concreta. Nada publicado nem alterado no site por mim.
