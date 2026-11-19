# Entrega v411 à gerência

## Resultado da prévia

Em `staging_integracao/previa/`, o recibo `CONFERENCIA.json` identifica por SHA-256 a ponte, o integrador examinado, a base da home e o plano de cópia. `FILE_URL.json` registra a abertura de `web/filmes.html` via file:// em Chrome headless, a seleção do filme 2 e a presença de quatro idiomas. O ensaio exercitou navegação. A correção da pronúncia de alfa e beta tem verificação de escuta própria.

O integrador histórico exige o nome `delivery_v7`, espera opções HTML para ler os títulos, lê `sources["um.py"]["sha256"]` e procura *theorems* ou *ladder flags* nas legendas inglesas. O replay v411 lê o hash diretamente de `sources["um.py"]`, e as legendas dizem *named declarations*. A ponte preserva os bytes de `PROVENANCE_PUBLIC.json`. Ela compara os quatro arquivos de fonte por SHA e confere os 22 excertos linha a linha no log. Durante a leitura em staging, adapta o nome da pasta e oferece ao integrador a estrutura de campos esperada. As duas legendas inglesas, o log da rodada e o cartão do site concordaram na contagem de 12.308.

A preparação gera `data/hud.json`, `data/film1.json`, `data/film2.json` e `web/filmes.html` na entrega v411. O alias encaminha ao player local. Os capítulos e tempos vêm de `scenes.js`, conferidos com os arquivos da rodada e a relação temporal com a V7. Os títulos editoriais vêm das abas da home.

A proposta de home usa `video/v411/` e conserva o estatuto da seção e as três regiões HTML protegidas. A seleção oferece WebM e MP4 nas duas vozes, os capítulos têm rótulo pt-BR e o hero usa os dois loops dimensionados. A descrição aponta ao replay Python offline. Os sete stills da home e o OG foram extraídos do filme 1 v411 e ficaram só no staging da home. O recibo registra o SHA do filme, os instantes e os hashes das imagens. CSS, bibliotecas e visuais da V7 não foram copiados para o pacote.

## Execução final pelo operador

Após o término do remux e com `MUX_FORMULA_R2.ok` da produção presente, execute no PowerShell:

```powershell
& 'C:/Python314/python.exe' -B -X utf8 'C:/IALD/Central de Patentes/work/filmes_v7_20261024/edicao_v411/auditoria/ponte_v411.py' --final
```

O comando confere o marcador e o horário das variantes narradas, atualiza os metadados, executa a auditoria com decodificação completa, roda o replay com `--nos` e prepara o staging. A auditoria e a conferência registram caminho, tamanho, horário e SHA do marcador. O operador faz a escuta final das narrações corrigidas.

## Três hashes para o handoff

- **Manifesto standalone.** `delivery_v411/PUBLIC_DELIVERY_V7.json` lista os arquivos públicos e exclui a si próprio. O seu SHA aparece em `QA_V411.json` e em `staging_integracao/final/CONFERENCIA.json`.
- **Ponteiro.** `final/entrada/PUBLIC_DELIVERY_V7.json` referencia o manifesto por SHA e prefixa os caminhos com `delivery_v411/`. A subpasta `entrada/delivery_v411` contém apenas os pequenos insumos para o leitor histórico. A origem da mídia é a pasta pública real. O ponteiro fica fora do inventário estrito do replay.
- **Plano do site.** `final/PLANO_INTEGRACAO.json` relaciona origem, destino relativo ao site, tamanho e SHA de cada arquivo necessário. `final/CONFERENCIA.json` registra o SHA desse plano e da base do site.

## Atos da gerência

1. Conferir saída zero, `FINAL_CONFERIDO`, escuta R2 e correspondência dos hashes. A prévia identificada por `PREVIA_PARCIAL` não vale como aceite.
2. Emitir o `RESULTADO.json` do ADENDO_I/v411. O leitor espera `delivery.sha256` (ponteiro), `manifest.sha256` (standalone), `public_files`, `public_bytes`, `anchors`, `source_sha256` e `authorized_counts.proof_ladder_clean`. As contagens e hashes finalizados estão em `final/CONFERENCIA.json`. Para conferir o recibo real antes de aplicar, executar a mesma ponte com `--resultado "<caminho exato do RESULTADO.json>"` em lugar de `--final`.
3. Conferir a base do site contra os hashes do plano. A aplicação, a inspeção da home integrada e a publicação são da gerência. A ponte só prepara os arquivos em staging e os metadados autorizados da entrega local.

**Achado na leitura do staging do adendo.** A cópia de `RESULTADO.json` em `final/com_recibo/ADENDO_I/` observada durante a preparação não trazia `authorized_counts` nem `authorized_kernel_counts`. O integrador devolveu `escada do HUD difere da autorizada`. O HUD medido traz o inteiro `12308` em `extra.proof_ladder_clean`. Cabe à gerência inscrever o valor autorizado no recibo de origem e conferir esse arquivo com `--resultado`. A prévia mede a compatibilidade dos dados e não confere essa autorização humana.

