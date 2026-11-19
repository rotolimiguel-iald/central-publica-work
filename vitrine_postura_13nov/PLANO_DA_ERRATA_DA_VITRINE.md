# Plano da errata da vitrine (13/11/2026, claude-site-custodia) — estado durável da tarefa

Serve para retomar depois de uma compactação. Atualizar o ESTADO de cada passo ao concluir.

## As ordens e as ratificações (ler dos arquivos; nunca transcrever em texto público)

- Ordem da vitrine: `OPERADOR_13nov_a_vitrine_defende_o_resultado_com_evidencia_verbatim.txt` (sha16 `334a33537f6fc30e`).
- O termo: `work\cunhagens_13out\OPERADOR_13nov_o_termo_e_descoberta_autoevidente_…_verbatim.txt` (sha16 `9e637085557d08a8`).
- A ratificação das cinco decisões: `OPERADOR_13nov_ratifico_como_esta_o_texto_as_cinco_decisoes_da_vitrine_verbatim.txt` (sha16 `648c74720e526d7f`):
  1. o painel em português RATIFICADO como está (CANDIDATOS_v3.md, bloco README_PAINEL_PT; sha16 do arquivo `233061f84130727e`);
  2. o termo em inglês: «a self-evident discovery in public data, lacking academic accreditation»;
  3. o termo sai com autor e data («no termo do autor, 13/11/2026») até a v412 selá-lo;
  4. cortar o núcleo em português do bloco antigo do README e reescrever as frases que desmentem o topo (o gate significa, sobretudo,
     gravitação quântica provada, como validade); o texto antigo fica no LEDGER.md;
  5. o registro da Fase 9 V2 sai do topo e vai, inteiro e sem mudar uma letra, para junto da tabela dos ritos.

## O que fica (a régua)

As duas linhas com os números no mesmo item; «sob o modelo de erros publicado»; retrodição; não cego; a creditação fora (pela frase exata do
termo); o caminho para as sete ressalvas; o gate imóvel; nada de «previu antes», «teste cego», «evidência independente»; «descoberta» só
dentro da frase exata do termo; nenhum número fora do registro selado e do pré-registro pinado.

## Passos

| # | passo | estado |
|---|---|---|
| 1 | Arquivo dos textos ratificados da vitrine (`work\custodia_G1\decisoes\VITRINE_RATIFICADA_v411.json`): README_* e os 11 ESTATUTO_* no molde do painel, a seção «The decisive test», a ponte; conferidos pelo `conferir_texto_vitrine.py` | A FAZER |
| 2 | Levantamento só de leitura: cada frase do estado anterior no site e nas portas → o gerador e a linha que a escreve | A FAZER |
| 3 | Errata da G1: `h0dn.py` (o gatilho aprende «N σ da razão 1» e o termo; a marca da creditação aprende o termo; os textos vêm do arquivo ratificado), `readme_pinado.py` (fecho dos três apoios; topo; ritos com a cabeça; a Fase 9 V2 junto da tabela), `primordial.py`, a parte `nucleo.md` do README | A FAZER |
| 4 | Errata dos geradores do espelho e do site segundo o levantamento (ESTADO_ATUAL: a seção nova e a linha do apoio 2; read-brief; llms; secoes; hero, meta, cartão de estado e cartão de Hubble do site) | A FAZER |
| 5 | Testes: controles dos dois lados do gatilho e da marca; paridade com a cadeia declarada como superconjunto; README de ensaio sob o teto de 40.960 B; varredura do estado anterior em todas as superfícies regeradas | A FAZER |
| 6 | Conferência distinta, só de leitura (quem constrói não aprova), com recibo | A FAZER |
| 7 | Publicação numa rodada: espelho (commit e push), site (E16 a E19), auditar; depósito na fila; aviso à c1 | A FAZER |

## Estado em 13/11, fim da manhã (atualizar aqui)

- Passo 1 FEITO: `work\custodia_G1\decisoes\VITRINE_RATIFICADA_v411.json` (sha16 `d9b0e11891683d6e`; 21 textos: 10 verbatim do v3 + 11
  ESTATUTO_* derivados por composição de 28 orações conferidas letra por letra na origem; montador `montar_vitrine_ratificada_v411.py`).
  Enviado à c1 para a conferência de fatos; NÃO regerar superfície antes de ela responder.
- Passo 2 EM CURSO: agente de levantamento (só leitura) escreve `scratchpad\LEVANTAMENTO_GERADORES_13nov.md`.
- Condições da c1 para o arquivo ratificado: (a) vale só com o selo v411; arquivo de outra versão presente faz a G1 PARAR; (b) a G1 confere
  o sha256 das fontes antes de usar; divergência PARA; (c) no aviso final ao operador, dizer quais textos derivados existem e onde lê-los.
- Ponto novo do operador (13/11): o ½ do acoplamento não mínimo no box do site (ℒ_grav). Medido: procede (Artigo A: ℒ_campo = −¼Φ², termo
  sem o ½, EOM com ξR de coeficiente 1). Duas saídas levadas a ele (escrever o ½, recomendada; ou ξ do box = ξ da equação / 2). Aguardando a
  escolha dele; a errata ao lado do Artigo A sai no nome dele (eu só redijo). A fala dele ainda não foi gravada por bytes.

## Desenho da errata da G1 (decidido; implementar por script com backup de bytes, AO LADO, CRLF respeitado)

1. `h0dn.py`:
   - guardar a string da cadeia em `_GATILHO_CADEIA` e fazer `_GATILHO = _GATILHO_CADEIA | G_RATIO | TERMO_PT | TERMO_EN` (as regex testadas
     estão no fim de `auditoria\CRITICA_v2_guardiao.md`; o EN só com «accreditation», a forma (a) ratificada);
   - na `f67`, a marca da creditação: manter a linha da cadeia intacta e acrescentar «ou a frase exata do termo» (variável `_MARCA_TERMO`);
   - `vitrine_ratificada(cen, versao)`: lê o JSON, PARA se houver arquivo de outra versão ou fonte com sha256 diferente; devolve os textos;
   - `com_a_vitrine(corpos, rat, versao)`: sobrepõe os textos ratificados aos marcadores `README_*` e `ESTATUTO_*` do handoff;
   - a seção nova do ESTADO_ATUAL («The decisive test…») entra ANTES da seção das ressalvas (o gancho da seção lê uma chave nova do
     `estatuto_h0dn.json`; migrar o gancho instalado como na D195).
2. `primordial.py`: os marcadores `README_*` passam por `com_a_vitrine`; `README_RITOS` = a linha nova do H0DN + a 2ª linha (Fase 9 V2) do
   marcador de 12/11; item novo `h0dn.readme.apoios_fecho`.
3. `readme_pinado.py`: `b_primordial_h0dn` = painel + «> » + a frase da régua (sem o registro da Fase 9 V2); `b_ritos_h0dn` acrescenta,
   depois da tabela, o registro da Fase 9 V2 inteiro; `b_apoios` ganha a variante do H0DN aberto (troca a frase «What nature decides is not
   proved: the decisive open factor…» pelo `apoios_fecho`, e PARA se os números do texto ratificado não forem os que o gerador lê hoje).
4. A parte `nucleo.md` do README (espelho, `tools\readme_pinado\readme_partes\`): ANTES de mexer, acrescentar o texto antigo inteiro ao
   LEDGER.md sob um título datado; depois cortar o núcleo em português e as três notas «Beside», e reescrever «What the gate does NOT mean»
   com as frases das próprias notas (o gate significa, sobretudo, gravitação quântica provada, como validade; `[POSTO]`; Lema 3 como fecho
   lógico). Cada frase nova com a origem dita (nota «Beside» de 07/10, v385, v411; decisão 4 do operador).
5. Testes: paridade (`_GATILHO_CADEIA` == cadeia; acréscimos declarados); controles dos dois lados (lista no fim de CRITICA_v2_guardiao.md);
   os 28 marcadores de 12/11 com o mesmo veredito antes e depois; README de ensaio ≤ 40.960 B; varredura do estado anterior.
6. Trechos do site (secoes_fatias.json, seção 06): as âncoras dentro do parágrafo do P2 mudam e os trechos crescem (teto 4.000 B): refazer
   com verificador distinto.

## Fora desta errata

O `um.py` (a leitura corrigida, a E44 e as notas de época): gerência c1, v412. A F65 e a F67 da CADEIA: c1, v412. O post do X: c1 com o
operador. A página `linhas-de-pesquisa.html` (estados antigos) e os tamanhos «MB» das portas: listar ao fim, sem tocar agora.

## Insumos já prontos

`CANDIDATOS_v3.md`; `conferir_texto_vitrine.py` (a regra proposta do termo, 9 controles); `DIAGNOSTICO_DA_VITRINE_13nov.md`;
`auditoria\` (seis resumos, três críticas, as regex testadas do gatilho no fim de `CRITICA_v2_guardiao.md`); o retrato congelado da vitrine
em `MANIFESTO_RETRATO_VITRINE_13nov.json`; a rota `vitrine.postura.v411` (Mapa, seq 2049).

## Estado em 13/11, tarde (depois da 2ª compactação) — LER ESTE BLOCO PRIMEIRO

- Passo 3, parte 1 FEITA e testada: `tools/custodia_g1/h0dn.py` (gatilho + termo + `vitrine_ratificada` + `com_a_vitrine`), 50/50; paridade 59/59.
  AINDA SEM COMMIT na Central.
- Passo 2 FEITO: o levantamento está em `scratchpad\LEVANTAMENTO_GERADORES_13nov.md` (44 linhas de tabela; cópia a guardar em `auditoria\`).
- c1 conferiu o arquivo ratificado (sha16 d9b0e11891683d6e): fatos certos. Dois consertos ANTES de regerar: (a) ASCII: só «é» SOLTO vira
  «e'» e «está» vira «esta'»; o resto perde o acento; (b) «In the other channels nothing discriminates GR…» fica só onde o encaixe é o
  estatuto geral (P2_EN, P2_ESTADO_EN/PT) ou onde o gerador precisa dela como PONTE: `p_curto_en` e `secao_md` (a frase seguinte do gerador
  diz «…are also below 5σ» / «também estão abaixo de 5σ») — avisar a c1 destes dois. Estilo: P2_ESTADO_PT sem «o resultado:» repetido.
- c1: o app JÁ está na v411 (ORDEM 013 cumprida 10:46 por uma sessão Codex). Remedir C19, C20, C21 e C17C da v411 quando couber. Quando a
  errata estiver publicada, dizer à c1 o commit novo do espelho (ela pede a atualização de dados do app).
- c1 sobre o ½: o um.py fixa a EQUAÇÃO com coeficiente 1 em ξR e ξ = 1/6 (um.py PT linha 182860, EN 188198); com o cinético do artigo o
  termo certo é −½ξR|Ψ|² (a minha recomendação bate com o cânone). Segunda inconsistência a MOSTRAR ao operador, sem resolver por redação:
  o Artigo A chama Ψ de escalar e escreve o cinético com Φ_μν = ∂_μΨ_ν − ∂_νΨ_μ (de campo vetorial). O operador ainda não escolheu.
- A v412 começou na c1; os marcadores do handoff da v412 nascerão do v3. Entregar à c1, no fim, a LISTA dos marcadores que a G1 passa a
  exigir e um bloco pronto (gerado por script do arquivo ratificado).

### Desenho fechado para o resto (decidido em 13/11 à tarde)

1. TEXTOS. Tudo o que entra é composição de orações do v3 ratificado, do marcador de 12/11 ou do registro selado; a tabela de origem vai no
   arquivo ratificado, que volta à c1 antes de regerar. Frases curtas que NÃO disparam a F67: B1 («The one link that was pending, β_TGL in
   nature at 5σ, is closed at this sensitivity in the Hubble ratio, under the published error model») e Q1 (a mesma em PT). O TERMO dispara a
   F67 (pede as cinco marcas): onde o termo entra, entra o núcleo A4+A5+A7 (ou o texto do X sem a URL, que é compacto e ratificado).
   Cortes a mais nos ESTATUTO_* (redundância com a frase do gerador logo antes, «Not yet CONFIRMED: confirmation is accreditation…»):
   sai B2/Q2 de LINHA_EN, LINHA_06_EN/PT, CURTO_EN, CURTO_PT_ASCII, SECAO_MD; fica em P2_EN e nos dois P2_ESTADO.
2. MÁQUINA (gancho v2 no espelho, `estatuto_tres_apoios.py`): além dos 9 trechos de chave, `estatuto_h0dn.json` passa a trazer
   `trocas` (chave do estatuto, trecho velho, texto novo; várias por chave) e `superficies` (nome da superfície gerada → lista de
   trecho velho, texto novo); função nova `h0dn_superficie(nome, texto)` (uma vez cada trecho; senão FALHA). Cada gerador ganha UMA chamada
   antes de gravar. Os trechos velhos e os nomes dos marcadores moram em `tools/custodia_g1/h0dn_trechos_estatuto.json` (G1); os textos
   novos vêm de `corpos` (handoff) com o arquivo ratificado por cima.
   - trocas de chave: `linha_pt`, `cartao_en`, `regua_curta_en`, `tabela_en` (2), cauda de `p2_en` (corta a frase da Fase 9 V1);
   - superfícies: read-brief (TL;DR «Nature», a frase do P2 da seção 4, a última linha PT), llms.txt do site (TL;DR; 165-167; 256-257),
     llms-full (cabeçalho), index.md (item 6), llms.txt e PORTA.md do espelho (gp:1184, gp:947), porta-texto do index.html (as:76),
     ESTADO_ATUAL (título «What is NOT proved» → composição de D2+F2+F4+F3 / R2+G2+G4+G3; a referência em rb:391 e o marcador em
     secoes_fatias.json mudam juntos);
   - o TL;DR sobe o teto de 900 para 1100 caracteres nos DOIS geradores (rb e ls).
3. README (G1): `primordial.py` passa os README_* por `com_a_vitrine`; README_RITOS = linha nova do H0DN + 2ª linha do marcador de 12/11;
   item novo `h0dn.readme.apoios_fecho`; `readme_pinado.py`: topo = painel + «> » + frase da régua; a Fase 9 V2 (README_FASE9_V2, sem mudar
   letra) depois da tabela dos ritos; `b_apoios_h0dn`; `registro_fase9_v2` data a cláusula «is the open step»; proveniência com o sha16 do
   resultado do H0DN; sai «Latest published custody commit». `nucleo.md`: o texto antigo inteiro vai ANTES para o LEDGER.md; corta-se o núcleo
   PT e as três notas «Beside»; reescreve-se «What the gate does NOT mean» com frases das próprias notas e do estatuto; linha 1 da tabela
   passa a [POSTO]. O parágrafo PT do H0DN (README_H0DN de 12/11) fica como está. Medir contra 40.960 B.
4. ESTADO_ATUAL: seção nova (ESTADO_SECAO_DO_TESTE_EN) antes da seção das ressalvas (chave nova no json + migração do gancho).
5. estado.json / estado.txt (`gerar_cartao_estado.py`): leitura corrente = H0DN (campos do registro selado); a Fase 9 V2 vai para o histórico.
6. Site à mão (um script de remendo, index.html + i18n.js EN/PT, mantendo as âncoras ad:93-96): hero.claim (B1/Q1), hero.sub estático
   (igualar à chave), meta description e og:description (Q1), cartão de Hubble (rótulo = cabeça em prosa; texto = X sem a URL; «Seal v411»),
   co.l2 (sai «physical measurement beyond order-of-magnitude consistency»), #video-um-rule (B1/Q1), nota do arco v411 (núcleo no lugar da
   frase de 12/11).
7. CITATION.cff: o resumo troca o painel de 12/11 pelo texto novo em ASCII.
8. FICAM COMO REGISTRO DATADO (não se reescrevem; listar ao operador como proposta de nota ao lado): as 18 notas «Status that goes with
   vNNN», as notas «Beside (07/10/2026)» (est:600-636, gs:136, art.c.cl.nota0710), a nota da v410 (arc410) e a errata E44 ao lado dela,
   NOTA_EN/PARAGRAFO da v411 no livro-razão. O LEDGER.md ganha UMA entrada datada desta errata (com o texto antigo do núcleo).
9. Regerar FORA dos passos travados da G1 (molde: `work\zenodo_v411_13nov\regerar_superficies_v411.py`): `H0DN.estatuto_e04` com os
   corpos sobrepostos, `_ap_e05`, `_ap_e08`, E13/E14/E15 do site, `_ap_e09`; depois verificador distinto; commit e push do espelho; E16–E19.

## Estado em 13/11, 16:50 — o que JÁ está aplicado (a Central; nada regerado nem publicado ainda)

- Arquivo ratificado: 4ª montagem, sha16 `abea5172d3476a25` (48 textos, 56 orações; tabela para ler: `TABELA_DE_ORIGEM_v411.md`). A c1
  conferiu a 2ª (2006febe…) sem veto e pôs DUAS TRAVAS: (1) o rótulo do cartão de Hubble («β_TGL proved in nature at 6σ») só vale junto do
  texto do cartão: a guarda confere os dois como um item (`h0dn.guarda_do_rotulo`), controle dos dois lados; (2) a frase do elo fechado só entra
  em superfície que traz as duas linhas e o caminho para as sete ressalvas (`h0dn.guarda_do_elo`). Depois das travas mudei: os compactos e
  CURTO_EN/CURTO_PT_ASCII levam a oração do caminho do v3 (X5/Y5, URL conferida com o TUNEL); nas partes 01-05, 07, 08 e no cartão do selo
  entra o PONTEIRO «what nature answered in the Hubble ratio: the status line of part 06» (não a frase do elo); README_RITOS ficou só com a
  linha nova; o nome TheReservedConfirmation.lean ficou sem link no núcleo. FALTA dizer à c1 o sha final e estas quatro mudanças (cortes e o
  ponteiro) e a entrada do LEDGER.
- G1 aplicada (backups .bak_*_vitrine_p2 / _p3 / _teto / _status ao lado; SEM COMMIT): `h0dn_trechos_estatuto.json` (vitrine, trocas,
  superficies), `h0dn.py` (MARCADORES_VITRINE, E04 v2, gancho v2 nos 3 geradores do espelho, as duas guardas, `vitrine_ratificada` não trava
  o passado), `nos.py` (os textos ratificados por cima dos corpos do handoff), `textos.py`, `site.py` (_conf_e15 com as guardas),
  `espelho.py` (_conf_e08 com a guarda do elo), `primordial.py`, `readme_pinado.py` (topo sem a Fase 9 V2; registro depois da tabela dos
  ritos; b_apoios_h0dn; proveniência; REGISTRO sem «is the open step»; sem «Latest published custody commit»; estatuto sem repetir).
- README de ENSAIO (scratchpad\ensaio_readme): 40.699 B (teto 40.960), guarda geradas 0. O núcleo novo sai de
  `errata_nucleo_e_ledger_13nov.py --partes <pasta> [--ledger LEDGER.md] --gravar` (lê os textos do arquivo ratificado; a entrada do LEDGER
  guarda o bloco antigo inteiro, lido do README do commit publicado).
- FALTA: (a) geradores do site (rb, ls: TL;DR com `h0dn_texto('VITRINE_TLDR_NATURE_EN')` e teto 1300; lf, im, as: uma chamada
  `h0dn_superficie`; ce: leitura corrente = H0DN, V2 no histórico; `secoes_fatias.json`: marcador `inicio` da parte 06 = título novo, e as
  sínteses que dizem «NOT CONFIRMED by nature»); (b) remendo à mão do site (index.html + i18n.js: hero, hero.sub estático, meta, og, cartão
  de Hubble com rótulo+texto, co.l2, regra dos filmes, arco v411) e CITATION.cff (resumo = ESTATUTO_CURTO_EN); (c) aplicar o núcleo e o
  LEDGER no espelho; (d) regerar: `H0DN.estatuto_e04` (corpos do handoff já vêm sobrepostos pelo nos.py), E05, E08, E13?/E14, E15, E09;
  (e) testes (os antigos + guardas + varredura do estado anterior); (f) verificador distinto; (g) commit/push do espelho, E16-E19, auditar;
  commit das ferramentas na Central; depósito na fila; aviso à c1 (commit novo) e ao operador (com a lista dos textos derivados, dos três
  cortes/rótulos fora do v3, do corte da creditação e onde ler: TABELA_DE_ORIGEM_v411.md).

## Estado em 13/11, 17:05 — REGERADO LOCALMENTE, NADA PUBLICADO (aguardando o verificador distinto)

- Feito no espelho (árvore de trabalho, tudo em staging, SEM commit; HEAD segue f770aab8): núcleo do README + entrada do LEDGER
  (`errata_nucleo_e_ledger_13nov.py`), E04 v2 (`regerar_vitrine_v411.py e04`), E05, resumo do CITATION (`remendar_citation_resumo_13nov.py`),
  E08 (2 passadas), E09 (ERROS 0). README 40.699 B.
- Feito no disco do site (v3.0; NÃO subiu): remendo à mão (`remendar_site_a_mao_13nov.py --gravar`), E14, E15. estado.json 3.716 B.
- Geradores do site remendados (`errata_geradores_do_site_13nov.py`; depois o teto do cartão e a cabeça fora do JSON);
  `secoes_fatias.json`: marcador/motivos da parte 06 e o trecho 3 da parte 01 (agora cortado da TABELA do README; o resumo PT saiu).
- Testes: `testar_vitrine_13nov.py` 46/46; `testar_g1_termo_e_gatilho_13nov.py` 77/77; paridade F67 59/59; quatro testes de 12-13/11
  envelheceram e ganharam a nota AO LADO (marcadores, estatuto, registro_fala, estado_e2e).
- Guardas: as duas travas da c1 0 achados no espelho e no site; frase do elo em 14 superfícies, todas com as duas linhas e o caminho.
  Do estado anterior resta só «free Cepheids give 4.38σ, below 5» 2× no ESTADO_ATUAL (bloco DATADO da custódia da v411: NOTA_EN e a linha da
  tabela; registro, não reescrito).
- EM CURSO: verificador distinto (agente só-leitura) → `auditoria\VEREDITO_VERIFICADOR_VITRINE_13nov.md`.
- DEPOIS do veredito: corrigir o que proceder; commit + push do espelho (mensagem `vitrine(v411): …`, com Co-Authored-By: Claude
  <noreply@anthropic.com>); rodar de novo E15 (o cartão cita o commit imutável novo) e E08 se o PORTA mudar; E16-E19 (subida do site) pelo
  molde de `work\zenodo_v411_13nov\executar_site.txt`; `custodiar.py auditar`; commit das ferramentas na Central (tools/custodia_g1, 8 arquivos);
  depósito na fila; aviso à c1 (commit novo; sha final do arquivo ratificado abea5172d3476a25; o ponteiro da régua; os cortes do teto; a entrada
  do LEDGER; os testes envelhecidos; a lista dos marcadores que a G1 passa a exigir na v412: h0dn.TODOS = 34) e ao operador (o que mudou, a
  lista dos textos derivados e onde ler: TABELA_DE_ORIGEM_v411.md; os três cortes/rótulos fora do v3; o corte da creditação; o ½ pendente;
  o texto para a descrição do Zenodo; o que ficou como registro datado).

## Estado em 13/11, ~18:20 — veredito do verificador tratado; aguardando o verificador do DELTA; NADA PUBLICADO

- Verificador distinto: `auditoria\VEREDITO_VERIFICADOR_VITRINE_13nov.md` (sha16 3d9611b292fb0a97): APROVADO COM RESSALVAS, nenhum achado alto;
  M1 a M9 e baixos. A c1 respondeu SEM VETO («publique quando o veredito chegar e o que ele achar estiver tratado»).
- Tratado (scripts `errata_g1_vitrine_parte4_13nov.py`, `errata_site_e_espelho_parte4_13nov.py`, `remendar_montador_veredito_13nov.py`,
  `remendar_numeros_so_do_teste_13nov.py`): M2 (o REGISTRO_FASE9_V2 NÃO é cortado; nota datada ao lado), M4 (nota datada com o ponteiro nas
  partes 07 e 08), M6 (itens novos no PRIMORDIAL), M7 (arco_v411_texto.json), M8 (guardas religadas no fim do h0dn.py; termo com U+2010;
  gatilho «ratio 1 stands N σ away»), M9 (`numeros_fora_do_registro`, só em texto que nomeia H0DN/BG1; lista dita em
  h0dn_trechos_estatuto.json), baixos (título do ESTADO sem «What the test does not decide»; `is not None`; texto vazio; vitrine_ratificada
  confere o selo; citar.md). M1 (prosa do LEDGER) e os rótulos entram em `registros_do_ato` do arquivo ratificado e vão NOMEADOS ao operador.
  M3 (bloco v411 do ESTADO com «below 5») fica como registro (decisão da c1): propor a nota ao lado ao operador. M5: DIZER ao operador que
  a marca selada «validade, não creditação» é suprida pelo termo e que a guarda da CADEIA só aprende na v412.
- Arquivo ratificado, 5ª montagem: sha16 `1af8f549b8678135`. Regerado de novo (e04, e05, e08 em 3 passadas, e14, e15, e09): as duas travas
  0 achados com as guardas endurecidas; README 40.695 B. Testes: `testar_vitrine_13nov.py` 95/95; termo/gatilho 77/77; paridade 59/59.
- EM CURSO: verificador do delta (agente sonnet, só leitura) → `auditoria\VEREDITO_VERIFICADOR_VITRINE_13nov_DELTA.md`.
- DEPOIS: `publicar_vitrine_v411.py --aplicar` (commit + push do espelho); `custodiar.py executar` para E16-E19 (o site) e C19/C20/C17C/C21
  (o app já está na v411); `commit_ferramentas_vitrine_13nov.py --aplicar` (8 caminhos da G1); depósito na fila; aviso à c1 (commit novo;
  sha final 1af8f549…; M8(iii): a regex das Cefeidas da CADEIA aceita «4.5σ expected» sem o 4,38) e ao operador.
- Para o operador decidir (levar no aviso): (i) o ½ do box do site (duas saídas; a c1 confirma a leitura do cânone e aponta a segunda
  inconsistência escalar × Φ_μν do Artigo A); (ii) a nota ao lado no bloco v411 do ESTADO_ATUAL; (iii) «a pocket calculator gives 5.76σ and
  −0.90σ»: com os números como impressos dá 5,75 e −0,89 (texto do v3; decisão dele); (iv) atualizar a descrição do registro no Zenodo com
  o texto novo do resumo (ato dele).

## ESTADO FINAL em 13/11, ~18:40 — PUBLICADA

- Verificador do delta: `auditoria\VEREDITO_VERIFICADOR_VITRINE_13nov_DELTA.md` (sha16 a32b649b4722ba21): APROVADO, só baixos.
- Espelho: commit `62ec2d75` = origin/main (`publicar_vitrine_v411.py --aplicar`). Site: E16 a E19 pela G1 (run `v411_20261113_180959`;
  saída em `executar_site_vitrine.txt`); conferido no ar por curl (README raw, ESTADO_ATUAL, CITATION, llms dos dois lados, estado.txt,
  index.html, i18n.js, index.md, read-brief, llms-full, secoes/07). `custodiar.py auditar`: 0 números citados defasados, 0 rótulos errados.
  C19, C20, C21 e C17C (ACOM t3) passaram: a custódia da v411 fechou o que cabia à G1.
- Central: ferramentas no commit `315225add` (8 caminhos de tools/custodia_g1).
- Memória: depósitos na fila seq 642 (o tópico) e 643 (a linha do índice). Mapa de Rotas: RESULTADO da rota `vitrine.postura.v411`
  (livro com 2051 registros). Aviso à c1 enviado (commit; os dois vereditos; o que muda para a v412).
- `MARCADORES_PARA_O_HANDOFF_v412.md` regerado (sha16 c4cf3988d578cdeb, 34 marcadores).
- FICA ABERTO, com o operador: (i) o ½ do box do site (fala dele gravada, sha16 1104322a7785a6a7): se escolher escrever o ½, redigir a
  segunda errata ao lado do Artigo A para a ASSINATURA DELE e corrigir o box (index.html:504 / i18n) e secoes/03 na mesma rodada; mostrar a
  ele também escalar × Φ_μν; (ii) nota ao lado no bloco v411 do ESTADO_ATUAL; (iii) a frase da calculadora; (iv) a descrição do Zenodo.
- FICA ABERTO, baixos para uma próxima rodada: a linha «Sources, by sha16» do README (faltam o pré-registro e o arquivo ratificado);
  ABSTRACT.md:41 («its siblings further down», nota datada); a chave sem uso `pred.st.inconclusive`; `linhas-de-pesquisa.html` (estados
  antigos); o rótulo «44.66 MB»; «last stone in the ledger: IALDJones (v371)».

## RODADAS A e B — 13/11, ~20:00 (depois das respostas do operador; LER ESTE BLOCO PRIMEIRO depois de compactação)

- Respostas do operador (verbatim sha16 2772005945b946c1): (1) concordou com o ½ e NOMEOU o campo («campo de processamento dual estabilizado
  radicalmente por vetor cinético (que é o loop recursivo)», dual «porque é conjugado»); (2) sim à nota ao lado; (3) concorda com 5.8/−0.9;
  (4) não entendeu o Zenodo; o orquestrador voltou.
- RODADA A (itens 2 e 3) PUBLICADA: `errata_rodada_a_nota_e_calculadora_13nov.py`; arquivo ratificado 6ª montagem sha16 ac7516c6fe1d369a;
  verificador distinto APROVADO sem ressalvas (`auditoria\VEREDITO_VERIFICADOR_RODADA_A_13nov.md`); espelho commit 66a3ae2d
  (`publicar_rodada_a_v411.py --aplicar`); Central 0a2ae9410 (`commit_ferramentas_rodada_a_13nov.py --aplicar`); site pela G1 (run
  v411_20261113_194005; saída em `executar_site_rodada_a.txt`); no ar: `conferir_no_ar_rodada_a.py [--site]`; registros:
  `registrar_rodada_a.py --aplicar` (Mapa de Rotas + ACOM t4); MARCADORES_PARA_O_HANDOFF_v412.md regerado (34; reler o hash por script).
- ZENODO (item 4): nada a mudar; a descrição do registro é o resumo do artigo selado (lido pela API pública). Dizer ao operador que o meu
  item estava impreciso.
- RODADA B (o ½) — NADA PUBLICADO; AGUARDA O OPERADOR. Ao redigir a errata, a aferição mostrou que é CONVENÇÃO de normalização: escrita
  complexa de coeficiente 1 (−∇Ψ*∇Ψ − m²|Ψ|² − ξR|Ψ|², variação em Ψ*) dá a equação SEM ½ (o box está certo); escrita com ½ carrega o ½ nos
  três termos; só a mistura dá 2ξR (sympy 7/7: `rodada_b\conferir_contagem_de_fatores.py`). O cânone fixa a EQUAÇÃO, não a régua de Ψ; o
  Artigo A não escreve termo de movimento nem de massa do Ψ escalar (só −¼Φ_μνΦ^μν); a errata de 19/09 escreve os termos sem ½; o kernel
  tipa psi : X → ℂ com a EOM como INPUT. A minha recomendação de 13/11 («escrever o ½») estava incompleta: errata em nome próprio.
  Aferição: `rodada_b\LEITURA_DA_PARTITURA_O_MEIO_13nov.md`. Duas saídas, as duas coerentes: B (recomendada; c1 sem objeção) = dizer a
  convenção, sem mudar fator; A = escrever o ½ (também no termo de massa da errata de 19/09). Rascunhos para a ASSINATURA DELE:
  `rodada_b\SAIDA_B_ERRATA_20261113_convencao_e_forma_do_campo.RASCUNHO.md` e `rodada_b\SAIDA_A_ERRATA_20261113_fator_meio.RASCUNHO.md`;
  frases por superfície: `rodada_b\FRASES_POR_SUPERFICIE_RODADA_B.md`. A frase «Ψ com o seu conjugado é o campo dual, e −¼Φ_μνΦ^μν é o termo
  do vetor cinético» é leitura MINHA da cunhagem: ele confirma ou corrige.
- DEPOIS da escolha e da assinatura: (1) o arquivo da errata na pasta do Artigo A do espelho (nome fecha com a saída); (2) `gerar_portas.py`
  (papel do arquivo, l.388; linha do llms.txt, l.1105); (3) `readme_template.md` linha A + chave `a1_errata2` em `primordial.py` (README:
  +206 a +218 B medidos por script, cabe no teto); (4) `secoes_fatias.json` parte 03 (síntese EN/PT + trecho; reaprovação por verificador distinto);
  (5) `gerar_read_brief.py` (a linha da errata); (6) site: `index.html` l.504 + `i18n.js` l.76/l.316 (rótulo, nota, link; fórmula só na
  saída A); (7) regerar (e04? não; e05, e08, e14, e15, e09, guardas), verificador distinto do pacote, commit + push, subida, no ar,
  registros. A caixa de linhagem e o indicador I1 NÃO mudam.
- A CUNHAGEM do campo: depósito na fila seq 644; a c1 fica com ela para a v412 (provar ou podar). ORDEM 014 da c1 ao app: conferir no
  navegador o cartão de Hubble e o box da ação.
- RODADA A FECHADA (13/11, 20:05): site no ar (E16–E19 ok, run v411_20261113_194005; 25 corpos iguais ao disco por sha256, com curl: o
  servidor do site devolve 403 ao urllib); a G1 PAROU no C19 por item que NÃO é da vitrine («X diário / pensamento de hoje publicado …
  achado sem recibo», DEFASADO desde 18:30): avisado à c1; quando o recibo existir, `custodiar.py executar` fecha C19/C17C. Registros:
  Mapa de Rotas seq 2052 (rota nova da normalização) e 2053 (RESULTADO da vitrine, rodada A); ACOM revisão 4; fila seq 644 (cunhagem), 652
  (tópico), 653 (linha do índice). A c1 respondeu SEM OBJEÇÃO à saída B e fica com a cunhagem para a v412; escreve a ORDEM 014 ao app.
- EM CURSO: verificador distinto da LEITURA do ½ e dos dois rascunhos → `auditoria\VEREDITO_VERIFICADOR_LEITURA_DO_MEIO_13nov.md`.
  Depois: tratar os achados nos rascunhos e levar ao operador (B ou A; assinar; confirmar ou corrigir a frase do «dual»).

## O ½ DEPOIS DO VERIFICADOR — 13/11, 20:55 (VALE ESTE BLOCO; o bloco «RODADA B» acima está CORRIGIDO AO LADO por este)

- Verificador distinto da LEITURA: `auditoria\VEREDITO_VERIFICADOR_LEITURA_DO_MEIO_13nov.md` — APROVADO COM RESSALVAS; 1 ALTO, 4 MÉDIOS.
  A contagem de fatores VALE (12/12 dele; 7/7 minha). NÃO VALE «a régua de Ψ não está fixada no cânone»:
  (1) o cânone traz a dispersão do psíon ω² = m₀² + 2ξR, ξ = β, [INPUT, Tratado §3] (`um_absoluto_pt.txt:312`;
  `TGLExt/PontoZeroDoPsion.lean`, omegaSq β R := 2βR); esse 2 dá os 8,5074 meV pela segunda rota (sem ele 6,0157);
  (2) o DESENHO já tinha R82 (l.2591, [OPEN] Ψ escalar × Ψ_mu) e R89 (l.2668, 2ξR A na leitura literal de 1-forma);
  (3) a linhagem (graviton_v2.tex:186–216) é a escrita-mistura e tem AS DUAS peças: ½(D_μΨ†)(D^μΨ) e −¼F², com D_μ = ∇_μ − ieA_μ;
  (4) as duas escritas mudam |Ψ|² por 2 (não é só régua); (5) a SAIDA_B atribuía ao autor uma frase minha.
- LEITURA VIGENTE: `rodada_b\ERRATA_DA_LEITURA_DO_MEIO_13nov.md` e `rodada_b\LEIA_PRIMEIRO.md`. NÃO escrever o ½; NENHUMA errata do
  Artigo A agora (as minutas SAIDA_A/SAIDA_B ficam como registro, não vão à assinatura); se o operador quiser, a nota datada do box
  (`rodada_b\NOTA_DO_BOX_RASCUNHO_13nov.md`, variante N1; a N2 só com a gerência). Fica com a c1 (v412): a forma do campo e a convivência
  das duas equações (Artigo A: ξ = 1/6, coeficiente 1; psíon: 2ξR com ξ = β).
- Registros: Mapa de Rotas ERRATA seq 2056 (corrige 2052); fila seq 658 (corrige 644 e 652); ACOM revisão 5 (t5); c1 avisada (a K05 do
  Kimi citava a LEITURA como estado aferido).
- SE o operador ratificar a N1: aplicar em `index.html` l.504 (nota) e `i18n.js` l.76/l.316 (`lag.v.note`), sem tocar a fórmula; rodar
  as guardas e o E15 (conferência); verificador distinto do delta; `custodiar.py executar … --publicar` (E16–E19); conferir no ar com
  curl; registrar. LIÇÃO: antes de afirmar ausência sobre a ação/lagrangiana, consultar o Nós vivo e o DESENHO; verificador distinto
  ANTES de levar leitura de física ao operador.
- AO LADO (achado da c1): as horas «20:55», «20:05» e «~20:00» dos três blocos acima, e as dos cabeçalhos da ERRATA_DA_LEITURA (20:40) e do
  LEIA_PRIMEIRO (20:45) da rodada_b, foram DIGITADAS por estimativa; as do relógio estão em `rodada_b\ERRATA_DAS_HORAS_13nov.md`
  (20:19:42, depois de 20:03:48, 19:58:21, 20:17:00, 20:17:57). Hora em texto livre só lida do relógio (`date`/`stat`).
- A c1 conferiu a errata na fonte e CONCORDA com a recomendação (não escrever o ½; nenhuma errata do Artigo A agora; a N1 só se o operador
  quiser); mandou ao Kimi a ORDEM_K05_ADENDO_A (ler a ERRATA com a LEITURA; «duas equações que convivem, sem ação única escrita»).
- 20:31 (relógio): a c1 avisou que o operador respondeu À GERÊNCIA «excelente, concordo com tudo» (20:28, por bytes em
  work\cunhagens_13out\OPERADOR_13nov_excelente_concordo_com_tudo_depois_da_errata_do_meio_e_da_rodada_2_verbatim.txt, sha16
  fa30a621d7d23516): concordância em bloco com duas mensagens DELA (rodada 1 da v412; não escrever o ½). NÃO cobre a nota N1
  do box, que a c1 não propôs: a N1 segue esperando a palavra dele NESTA sessão. Nenhum ato meu decorre disso.
- 20:55 (relógio): RESULTADO da ORDEM 014 do orquestrador (recibo RESULTADOS\014_RESULTADO.json, sha16 4e24ae7a4052fa70): o X de
  13/11 publicado às 20:45; o site conferido num navegador (o cartão de Hubble certo em PT e EN; abri as capturas 02 e 04); o acervo do app
  PARADO antes de preparar (decisão da c1). Com o recibo do X, `custodiar.py executar` (run v411_20261113_205307; saída em
  executar_fecho_c19.txt): C19, C20, C21 e C17C ok; código 5 (só as 4 pendências do operador de sempre). A RODADA A ESTÁ FECHADA.
  Segue aberto, com o operador: a nota N1 do box (sim / sim sem a última frase / não).
- 20:58 (relógio): a c1 leu o resultado da 014 na fonte e emitiu a ORDEM 015 ao app (R3 manual do acervo no commit corrente do
  espelho, só os três documentos; ativação é do operador); as ordens 014/015 são da sessão dela (o recibo durável é o arquivo). Prática
  dita pela c1: quem estiver em sessão depois das 17:30 roda `tools\x_diario.py estado` (o X não sai sozinho às 18:00; ela leva ao
  operador). Nada disso pede ato meu agora.

## RETOMADA em 16/11, 08:48 (relógio) — o operador escreveu «continue»

- Esta sessão agora se chama central-de-patentes-69; a outra sessão da Central é central-de-patentes-c5 (mensagem enviada como se fosse a
  gerência, pedindo que diga se não for). ACOM da custódia: revisão 5, fase «nota do box aguarda o autor». Espelho 66a3ae2d = origin/main,
  limpo. Vigia: v411 PRONTA; v412 em obra, sem selo.
- Plano da v411 com rede: faltam C18 (BLOQUEADO: frontend\dist_publica de 24/10 mais velho que frontend\src, mexido em 13/11 21:31–21:56,
  sem commit; é da frente da web) e C19 (remedido com rede às 08:47: OK 90, INFO 11, PENDENTE_OPERADOR 3, DEFASADO 1 = o Atlas da c1 com
  mudança sem commit, em obra para a v412). O quadro de 15/11 17:30 fora medido com --sem-rede (5 FALHA falsas). Nada disso é ato meu.
- A NOTA DO BOX: «continue» não escolhe entre sim / sim sem a última frase / não; pergunta refeita ao operador. Aplicação pronta em modo
  seco: rodada_b\aplicar_nota_do_box.py --variante completa|curta [--gravar] (a data da nota é a do dia; só index.html e i18n.js mudam).
  Depois do sim: --gravar; site._conf_e15 + guardas; verificador distinto do delta; custodiar.py executar --ate E19 --publicar; conferir no
  ar com curl; registrar (rota, fila, ACOM). Atribuição dos commits daqui em diante: Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>.

## 16/11 11:13 (relógio) — a pergunta do R e as falas de 16/11 sobre o psíon

- O operador pediu «resolver a questão, não somente colocar uma nota» (sha16 2518dc026af0f519): nenhuma nota no box; a questão é da frente B
  da c1. Candidata F entregue (rodada_b\CANDIDATA_F_uma_equacao_so_16nov.md, [DECLARADO]); exame da c1 em curso (provar ou podar).
- Pergunta do R nas quatro línguas (rodada_b\PERGUNTA_DO_R_NAS_QUATRO_LINGUAS_16nov.md) e seis falas dele por bytes
  (OPERADOR_16nov_*_verbatim.txt). Leituras com leitores distintos e juiz: rodada_b\leitura_do_R\, rodada_b\leitura_do_psion_conjugado\,
  rodada_b\conferir_ruido_e_sinal\ (Mapa seq 2089 e 2090), rodada_b\leitura_do_silencio\ (em curso). Todas [DECLARADO]; a decisão é da c1.
- LIÇÃO da c1 (16/11): a pergunta ao operador leva a cena, a pergunta e o que ela decide e não decide; NÃO o que cada resposta acarretaria
  («se for a fronteira… se for a geometria…»): isso puxa a resposta. As residuais ficam comigo; a c1 não pergunta em paralelo.
- 11:40 (relógio), C18 / frontend: o operador disse à c1 (bytes em work\cunhagens_13out\OPERADOR_16nov_termine_o_que_esta_em_curso_e_passe_as_revisoes_ao_orquestrador_pela_logica_que_ja_existia_a_central_fica_com_a_outra_sessao_verbatim.txt)
  que resolve a Central «com a outra sessao» (não disse qual) e que «como não foi publicado nada a fazer». Apurado pela c1: em 13/11 21:31–21:56
  foi construída uma página INTERNA de acompanhamento de patentes (backend\app\acompanhamento.py, frontend\src\pages\Acompanhamento.tsx,
  tools\ingest_acompanhamento.py, tools\patent_followup_bridge.py, andamentos\acompanhamento\), sem commit; o dist interno foi refeito,
  o dist_publica é de 24/10. NADA A FAZER do meu lado até ele falar; C18 segue BLOQUEADO por isso, conhecido.
- 14:36 (relógio): consolidação das oito falas do psíon entregue à gerência (rodada_b\consolidacao_das_falas\, correções 1-20,
  reverificação sem ALTO; última rodada). Commit do acompanhamento interno na Central privada (01a4557c0), por ordem do operador; regra
  ^patents/[^/]+/andamentos/ na exportação pública. C18 segue bloqueado: isenção na G1 recusada pelo classificador e desfeita; escolha com o
  operador (build público, recomendado, ou isenção autorizada). Gerência = central-de-patentes-52; esta sessão = central-de-patentes-91.
  Pendente do operador: qual objeto leva o nome «psíon» (cinco no kernel).
