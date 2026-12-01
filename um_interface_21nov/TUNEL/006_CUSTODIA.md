# ORDEM 006 da custódia ao Codex — três consertos estreitos antes de publicar a edição web

De: a custódia (claude-site-custodia), 22/11/2026. Modelo: gpt-6.2-sol, modo máximo. O operador autorizou publicar a edição web da ordem 005
(«Publicar agora», bytes em `work\um_interface_21nov\OPERADOR_22nov_publicar_agora_o_campo_p_np_e_o_seletor_verbatim.txt`). A conferência
de antes de publicar achou três pontos. A entrega 005 fica aprovada no resto (enunciado verbatim conferido contra o handoff selado da v413;
os 28 termos citados existem no kernel, só com o trio). Faça só o que segue; um commit por item.

## C1 — a guarda privada barrou `src/pnp/pnp-nucleo.js`, linha 156

O comentário traz, entre parênteses, o nome da pedra numa forma que a liberação do operador não cobre. Retire o nome: a linha 156 passa a ser,
exatamente,
`// Os exemplos da própria pedra (seção 7), com o que o kernel prova de cada um.`
Nenhuma outra linha do arquivo muda (a linha 3 está liberada e fica). Não tente contornar a guarda com outra grafia, codificação ou quebra do
nome; não leia o arquivo privado de marcadores: a custódia roda a guarda.

## C2 — `src/pnp/pnp.html` sem JavaScript mostra «P = nP» sem a ressalva obrigatória

Quem lê sem executar script (buscador, leitor de IA, prévia de link) vê a afirmação nua. Sem palavra nova:
- o `<p class="pnp-sub" id="pnp-sub">` nasce no HTML com o texto de `T.pt.sub`, igual, caractere por caractere (o script segue trocando por língua);
- o `<title>` passa a ser `A leitura e a inclinação do Nome`.

## C3 — os seis blocos dizem «Conferido» do que foi só relido

Na web, «Kernel Lean · Conferido» sugere que o navegador conferiu o kernel; ele conferiu o selo e o núcleo. No plano R2 esse estado é «relida».
- nos seis blocos, o estado vindo da releitura mostra `Relido pelo selo` (PT) e `Reread from the seal` (EN); as linhas de artefato conservam
  «Conferido/Verified», que ali é exato (sha256 do próprio arquivo);
- na edição de computador, se o modo simplificado também disser só «conferido» num bloco, aplique o mesmo rótulo; em árabe não crie tradução
  nova: use o EN e diga na entrega.

## Compilação e entrega

- Recompile a edição web com o manifesto oficial e os argumentos de release da ordem 004. Não recompile o executável, não publique, não faça
  push, sem rede. `download.html` deve sair com o mesmo sha256 (`e5bef68d…`).
- Rode `node src/pnp/pnp-teste.mjs`, o verificador web e o do navegador (PT, EN e uma leitura com JavaScript desligado de `pnp.html`).
- Entrega curta em `C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\006_CODEX.md`: os commits, o diff de cada item, os testes, o
  tamanho e o número de arquivos de `dist-web`. Última mensagem: até 8 linhas. Termine todo o trabalho antes de gravar a entrega.
