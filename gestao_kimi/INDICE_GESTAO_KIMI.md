# Índice operacional da gestão Kimi

`REGRA_V415_ANTES_DE_EXECUTAR`

## Guarda obrigatória de anterioridade

Antes de executar qualquer ordem do Kimi:

1. ler este índice operacional;
2. consultar primeiro `INDICE_PEDRAS_KIMI.md`;
3. conferir o manifesto e as fontes Lean efetivas da v415;
4. separar “objeto já tipado” de “lacuna residual de refinamento”.

Vereditos fail-closed:

- declaração exata já presente na v415: `JA_TIPADO_V415`, sem editar nem compilar;
- possível equivalência semântica não cadastrada: `REVISAO_KIMI`, sem escolher nova rota;
- busca negativa: autoriza somente prosseguir no corpus declarado e nunca afirmar inexistência global;
- fonte, hash ou índice ilegível: `PREFLIGHT_V415_FALHOU`.

O preflight é refeito quando muda o hash da ordem, do índice, do manifesto, de qualquer fonte Lean
pinada ou da versão do handler. O catálogo não percorre `.lake`: usa somente os 2.027 caminhos e
hashes declarados no manifesto v415, conferidos arquivo a arquivo.
Cada resultado fica em `estado/<id>-preflight-v415.json`.

## Início desassistido no Codex

`REGRA_KIMI_AUTOSTART_APOS_V415`

Uma ordem nova segue uma de duas rotas fail-closed, sem atalhos:

1. o Kimi deposita `ORDEM-*.md` completa em `pedidos/`, preferencialmente por temporário + rename atômico;
2. o executor valida o frontmatter e o módulo e trata o corpo apenas como dados;
3. se a ação ainda não estiver registrada, grava uma única intenção `HANDLER_REQUIRED` e o observador
   envia apenas ID, revisão, ação, módulo e hashes para esta conversa integrar o handler; nessa rota
   não há preflight presumido, edição ou compilação;
4. depois que a ação estiver registrada, o preflight consulta índice, manifesto e fontes v415;
5. somente `CLEAR_REFINEMENT`, sem candidata presente, cria a intenção normal de trabalho; quando
   o wake `HANDLER_REQUIRED` já chegou à conversa ativa, o handler o reutiliza e não cria um segundo wake;
6. o observador único `request_wake` envia ao `codex queue` apenas ID, revisão e hashes;
7. a chegada da candidata retoma o fluxo existente de validação, novo preflight v415 imediatamente
   antes da edição, backup, instalação e compilação.

O wake `HANDLER_REQUIRED` inicia somente a integração segura da ação inédita; ele não declara
`CLEAR_REFINEMENT` nem autoriza executar o corpo da ordem. Não há segundo heartbeat, fila, daemon
ou automação. `JA_TIPADO_V415`, ordem inválida,
candidata inválida, estado terminal ou despacho incerto produzem zero novo despacho. Uma queda depois
de `dispatching` vira `dispatch_uncertain`: exige conciliação e jamais é repetida automaticamente.
O destino Codex é explícito em `transport.json`; não se escolhe a conversa mais recente. O mecanismo
depende do Windows e do Codex local estarem em execução e não promete trabalho enquanto o computador
estiver desligado.

## Precedente que fixa a regra

A injetividade não deveria ser refeita: `decodifica_codifica` e
`codificaEntrada_injetiva` já estavam em `APonteAoTM2` e constam na v415.

## ORDEM-001

- Já tipado na v415: `OSolverGF2_Parte2.passoReduzir`, especificação semântica dos ramos aceso e apagado.
- Não localizado como declaração v415: `bloco_transforma_pivo_aceso` e
  `bloco_transforma_pivo_apagado`.
- Lacuna residual autorizada: refinamento operacional do ciclo
  `leTransforma → … → leTransforma`, reutilizando `passoReduzir`.
- Proteção contra enfraquecimento: os 201.731 bytes originais da Pedra 91 são prefixo obrigatório;
  os tipos completos dos dois novos teoremas têm SHA256 canônico pinado no handler, e a cadeia de
  blocos e `simboloDeValor_zmod2` é exigida no corpo antes da compilação.
- Proibido: reprovar a semântica GF(2), alterar a v415, enfraquecer enunciado ou avançar à correção de topo.

### Resultado executado

- `[REAL — 28/11/2026]` ORDEM-001 concluída no ciclo 4 do executor registrado.
- Fonte Lean: SHA256 `11e74070c367d007d7cbf71a14180adf3271c0cf57f1df1e4383e54d66bc78b6`.
- Recibo: SHA256 `b09b5a5e9114ae1dccf8510925b8229d800c145cbe4c59d9f17d56bafd504fd6`;
  `rc=0`, `sorry=false`, `axiomas_novos=false`.
- Log do ciclo aceito: SHA256 `371770e4764dc2da84260c0226b39952fb76c6b73cec9f48b7d5ae7222ba0b31`.
- O resultado fecha somente o refinamento operacional pedido; não altera a v415, não avança à
  correção de topo e não move gate.

## ORDEM-002 — handler local

- Ordem: revisão `2`, ação `induzir_ciclo_transforma_pivos`, SHA256
  `03912e9c36a9192815e95f4bff9db311b2e509f05329867c46da1f383dbe7060`.
- Baseline obrigatória: `ACorrecaoDaEscalonadora.lean`, 219.925 bytes, SHA256
  `11e74070c367d007d7cbf71a14180adf3271c0cf57f1df1e4383e54d66bc78b6`.
- Busca index-first medida antes da integração: as declarações exatas `transformaPivo`,
  `custoCicloTransforma`, `estadoDoCicloTransforma` e `ciclo_da_transformacao` não foram
  localizadas no catálogo Lean pinado da v415. Esse negativo vale somente para o corpus do
  manifesto e não afirma inexistência global.
- Semântica parcial já tipada e obrigatoriamente reutilizada:
  `TGLExt.OSolverGF2.inserirEscalonado` e
  `TGLExt.AInvarianciaDaLeitura.xorPonto_com`.
- Blocos locais aceitos e pinados pela ORDEM-001:
  `bloco_transforma_pivo_apagado` e `bloco_transforma_pivo_aceso`; o preflight do handler
  confere a baseline inteira antes de admiti-los como referência.
- Lacuna residual cadastrada: indução sobre a lista de pivôs, preservando o invariante completo,
  o estado/custo exatos e a saída
  `(R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo`.
- Proteção contra enfraquecimento: os quatro tipos canônicos têm SHA256 pinado no `ActionSpec`;
  o validador aceita `def` e `theorem` apenas no namespace canônico, recusa `sorry`, `admit`,
  axioma/opaque/unsafe, confere os corpos das três definições por símbolo e exige os blocos,
  `passo_leTransforma_vazio`, `correrE_comp` e as normalizações de reverse/flatMap.
- O candidato deve emitir `#print axioms` qualificado para os quatro símbolos. O executor recusa
  recibo sem as quatro entradas em `axiomas_por_teorema` ou com axioma fora de
  `propext`, `Classical.choice` e `Quot.sound`; `axiomas_novos=false` vazio não basta.
- Estado desta seção: handler registrado e testado em staging; o recibo executivo do preflight
  v415 ainda não é presumido e só nasce depois da instalação controlada.
- Limite: não avançar para `decidePivo`, correção de topo ou Pedra 92.

## Fontes de navegação

- índice pinado: `C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\INDICE_PEDRAS_KIMI.md`;
- manifesto v415: `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel_proof_manifest.json`;
- fonte da semântica: `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\OSolverGF2_Parte2.lean`;
- transformação do solver: `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\OSolverGF2.lean`;
- ponte de ordem do XOR: `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\AInvarianciaDaLeitura.lean`;
- alvo da oficina: `C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\ACorrecaoDaEscalonadora.lean`.

Este índice orienta recuperação e execução. Ele não prova teoremas, não move gate e não substitui os recibos.


### Errata operacional medida no ciclo 1

- `[REAL — 28/11/2026]` O enunciado transportado na ordem omitia uma fita vazia na configuração
  final: `aConfigE` ficou com 17 das 18 listas e o Lean mediu o tipo residual
  `List SimboloE → aEscalonadora.Cfg` no log SHA256
  `3b202007a29ea6df245eb95d372dab025665c5c499ac3ff6095bc69c47c8fd98`.
- O invariante completo conserva as mesmas 18 fitas da entrada; depois da pilha de saída são
  necessários `[] [] []` antes de `List.replicate i.val SimboloE.tick`. Na assinatura
  `… pi ap c q pq …`, eles são `auxPivots`, `conta` e `Q`; os ticks permanecem em `posQ`.
  A correção não enfraquece nem amplia o teorema.
- Tipo canônico corrigido de `ciclo_da_transformacao`: SHA256
  `2a565e60524474a1c502ad0803d7c25e49403c850b056052c16ee36ca5c56046`.
- Alcance: correção somente no handler e na candidata da bancada local. v415, Atlas, memória
  científica comum, kernel e gate permanecem intocados.

- Recuperação fail-closed: referências semânticas de origem `baseline` conferem somente o prefixo
  registrado de 219.925 bytes, mesmo após uma tentativa append-only; prefixo menor ou hash diferente
  continua bloqueando. O bloqueio conhecido do ciclo 1 é recuperável apenas por seu hash exato, mesma
  ordem/revisão e ciclos já registrados, sem repetir bytes falhos.

### Conclusão executiva da ORDEM-002

- `[REAL — 28/11/2026]` O retrato de staging das linhas anteriores foi sucedido pelo ciclo executivo
  `3`: `ORDEM-002.json` registra `estado=CONCLUIDA`, `stage=completed`, preflight
  `CLEAR_REFINEMENT` refeito antes da candidata e ação `induzir_ciclo_transforma_pivos`.
- A candidata instalada e a fonte ativa têm o mesmo SHA256
  `84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e`; os primeiros
  219.925 bytes continuam com o pin da baseline
  `11e74070c367d007d7cbf71a14180adf3271c0cf57f1df1e4383e54d66bc78b6`.
- A fonte acrescenta `transformaPivo`, `custoCicloTransforma`, `estadoDoCicloTransforma` e
  `ciclo_da_transformacao`; o teorema usa as 18 fitas do invariante corrigido e conserva a saída
  `(R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo ++ pi₀`.
- Recibo executivo SHA256 `865c049a6a405ce69ac58edbbf162909db3a87035e232ebc7a8bb7b536ab4248`:
  `rc=0`, `sorry=false`, `axiomas_novos=false`. Os quatro relatórios exigidos contêm somente
  `propext`, `Classical.choice`, `Quot.sound`; `custoCicloTransforma` não depende de axiomas.
- Log do ciclo 3 SHA256 `7b8fbc641eccd762f91773ebcdd8018401ed266f5d01ed946640c557c232c0c1`;
  log de build SHA256 `8c9d0ffd5b37d73d6bf3e2bd16e9ac6cfe1a9486b4ad8436fb455874b44e8882`.
  A suíte local do executor passou `26/26` testes com retorno `0`.
- Alcance: conclusão somente na bancada Kimi. A v415 selada, o Atlas, a memória científica comum,
  o kernel e o gate não foram alterados. O próximo passo continua sendo aguardar nova ordem do Kimi;
  não avançar para `decidePivo`, correção de topo ou Pedra 92.

## ORDEM-003 — handler local fail-closed

- Ordem: revisão `1`, ação `fechar_ramos_decide_pivo`, SHA256
  `1a25c9a8b9e97c83babbbc7428b4c0f841fe1e790e52840c0dce889edf7278e4`, dispatch
  `36f6b4a17873c59aa93628fb8f07daa2e5a869dd7463dd2abc7f24000b53fcd1`.
- Baseline obrigatória: `ACorrecaoDaEscalonadora.lean`, 225.990 bytes, SHA256
  `84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e`.
- O preflight v415 foi executado antes de qualquer edição: `CLEAR_REFINEMENT` para os alvos locais
  propostos `ramo_decidePivo_some` e `ramo_decidePivo_none`. Recibo pré-edição SHA256
  `31898e815eeb05651600342793dcc51556a694a781e003ce73df4c7568e62bd7`; a busca negativa vale
  somente para o índice, manifesto e fontes v415 pinados, sem afirmar inexistência global.
- Referências obrigatórias localizadas e pinadas: `ciclo_da_transformacao`,
  `bitPivo_da_primeira_posicao_acesa`, `bitPivo_de_nenhuma_posicao_acesa`,
  `bloco_restauraDecide`, `bloco_drenaInsereFinal`, `bloco_descarta` e
  `TGLExt.OSolverGF2.inserirEscalonado`. As seis primeiras vêm do prefixo da baseline; a última,
  da fonte v415 conferida pelo manifesto.
- Lacuna da ordem: ela não fixa nomes canônicos nem os dois tipos Lean literais, combustível,
  configurações inicial/final, orientação de `R` e preservação de pivôs. Em particular,
  `laco_decidePivo_b0` pressupõe um `b1` posterior e não fecha sozinho o ramo `none`.
- Regra do handler: a ação fica em `PENDING_ACTION_SPECS`, com estado
  `AWAITING_EXACT_STATEMENTS`, e não em `ACTION_SPECS`. Assim, candidata presente não é lida,
  fonte Lean não é instalada e compilador não é chamado até uma revisão do Kimi fornecer os
  tipos literais e seus SHA256 canônicos. Hashes vazios, placeholders ou contrato inferido são
  proibidos.
- Executor preparado: SHA256
  `a63640f2599c7024f03b8b7d7cc4fbfb8adb66093e1158474ee8a0d2e7414d1e`; testes SHA256
  `3dd593c5bd798a410332e33b8d4fa7795bd58262eff1ea3ecd369e8cbf7d1db9`. Suíte Python:
  `32/32`, incluindo ordem inválida, migração do estado real `awaiting_handler`, reinício,
  lock exclusivo, alvo já tipado na v415 e candidata ignorada com zero chamadas ao compilador.
- Alcance: somente a bancada Kimi. Nenhuma alteração ou compilação de Lean nesta integração;
  v415, Atlas, ACOM comum, memória científica, kernel e gate permanecem intocados.

### Revisão 2 — contrato literal e promoção para `ACTION_SPECS`

- `[REAL — 28/11/2026]` A revisão `2`, SHA256
  `1c67a9ed702068f6a02f4e00ac6baa29954389317e2a7fa74d9a5d006027abf9`, dispatch
  `b5361412d6351237e4959efca9ade0cdf47bd93ee8856e672614238189ecc694`, sucede a lacuna
  documental da revisão 1 sem apagar seu registro.
- Alvos ratificados: `custoRamoDecideSome`, `custoRamoDecideNone`,
  `ramo_decidePivo_some` e `ramo_decidePivo_none`.
- O novo preflight foi executado antes das edições: `CLEAR_REFINEMENT`, sem declaração exata dos
  quatro alvos e sem menção no índice pinado. Recibo pré-edição SHA256
  `de7759fa2cf33562de97422f5089fe9d6ba3524d32a5e34ee5ba2d952691fbed`.
- Pins canônicos dos tipos, recalculados do texto literal: custos
  `90d94a691da0cde7775d448752fb4c19ec15af01ed1e0d288a553168ce8916c4` e
  `e0adc61b598417b084fdd691ee1e1db137fb2c65742ec212a876dc3d888d90da`; ramos
  `efd65d6fa2201e442be53a5fbfb501a1216deda5528bac099e7af79426be5096` e
  `84247512e3fada5ed94f6ceffc3c3b6f67630aa21eb93e902f33202eb53776d6`.
- Os combustíveis são exatos também no corpo: SHA256 normalizado
  `457711b467c6331f83dd6a16b4c7f5cc8ce5e1e7b083b75baab09170523a02e1` e
  `242393c836a4d08b5744c52ad7084ece330ae3a743b0238c2f11e907e0f11b03`.
  O validador não aceita expressão alterada mesmo que os fragmentos esperados apareçam em código morto.
- A ação sai de `PENDING_ACTION_SPECS` e entra em `ACTION_SPECS`; exige as sete referências
  semânticas já pinadas, a cadeia completa dos ramos `some` e `none`, o auxiliar novo
  `laco_decidePivo_b0_ate_vazio`, fronteiras léxicas dos símbolos e cinco relatórios
  `#print axioms`, limitados ao trio permitido.
- Executor preparado: SHA256
  `beb01a75247719ff2aca06c13f60e8800b69a84eeac76fe8ce55f2da0fa3dedf`; testes SHA256
  `d9dc308ab41c3c606c521c83063e80b82bed3ee48be886c6e06f9b6e2c940336`. Suíte Python:
  `35/35`, com contratos literais, mutações de tipo/pin/custo, revisão 1→2, v415, ordem inválida,
  reinício, idempotência e lock.
- Esta etapa integra somente o handler. Nenhuma candidata foi lida, nenhuma fonte Lean foi editada
  e nenhum compilador foi chamado. A sonda `auxVal` e a prova pertencem à etapa executiva posterior.

### Revisão 4 — contrato paralelo que preserva `auxVal`

- `[REAL — 28/11/2026]` A revisão `4`, SHA256
  `07928c0412d35e3d86a5642e65597442d73a0b6645d994f694bdf9e23913d187`, dispatch
  `70a24dc2ac152f711f22aabb6327b349e60c50519bbbeda1a2aa4bd6dd1f276d`, substitui o
  bloqueio documentado da revisão 3 sem alterar os três teoremas aceitos da ORDEM-002.
- Antes de qualquer edição, um preflight independente e não persistente foi executado com os sete
  alvos da revisão 4: `CLEAR_REFINEMENT`, `cache_reused=false`, chave
  `c12438df7fd498d6c767d715e71c2f3d3ffcf3e870f02277bb10ac38b26198b4`. O recibo automático
  anterior continha somente os quatro alvos da revisão 2 e não foi presumido como suficiente.
  Depois do staging, o contrato completo com as nove referências semânticas foi rechecado:
  `CLEAR_REFINEMENT`, zero declaração exata, chave
  `e99a0a1d8f6e2d83df766d05f6144f36ea53902011e4147cf0e95ab043017c04`.
- O handler exige agora os quatro alvos anteriores e as variantes paralelas
  `bloco_transforma_pivo_apagado_av`, `bloco_transforma_pivo_aceso_av` e
  `ciclo_da_transformacao_av`. Seus tipos canônicos têm SHA256, respectivamente,
  `d11c6934c3e5d61834f7de0199dfc6d805898fe25f751a1db7e7d99931d90474`,
  `207a84ac4dc01fdea1c46deb17abd86c107481f32b893c483744c229460767e2` e
  `18d47492d22fd463bc8bc930e92d78033a632d2b5419a980cbe55dbbd841ef66`.
- A validação lexical ficou local ao corpo: o ciclo novo deve mencionar as duas variantes `_av`,
  e `ramo_decidePivo_some` deve mencionar `ciclo_da_transformacao_av`. Menções em outro teorema,
  em `#check` ou ao ciclo antigo não satisfazem o contrato. São exigidos oito relatórios
  `#print axioms` quando houver candidata.
- Executor preparado: SHA256
  `97ad6a65eb6e27aa68aafb2472efdbd79e62f1363e1a2d52aafcc58597a54922`; testes SHA256
  `4c09da0b6e3853111a4798b8efec7bdc634892467539bdcb2e0b5a0f99059477`. Suíte Python:
  `38/38`, incluindo pins `auxVal`/`valRed`, localidade das dependências, revisão 3→4,
  idempotência, preflight v415 e lock exclusivo.
- Escopo desta etapa: somente integração do handler na bancada Kimi. Nenhuma candidata Lean foi
  criada ou lida, nenhuma fonte Lean foi editada e nenhuma compilação foi iniciada. v415 selada,
  Atlas, ACOM comum, memória científica, kernel e gate permanecem intocados.

## ORDEM-004 — handler local fail-closed

- Ordem: revisão `1`, ação `fechar_correcao_de_topo`, SHA256
  `0c3f0f5475db21d6d859474f2606703723068d98cc48144a3df3c1a99c2b3cc7`, dispatch
  `fb680e1bc5cfcbccff5f556358bf1b3360992f686732811e7a3a013fd81321bf`.
- Baseline obrigatória: `ACorrecaoDaEscalonadora.lean`, 261.366 bytes, SHA256
  `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`.
- Antes de qualquer edição, o preflight v415 conferiu 2.027 pinos do manifesto e 2.023 fontes
  Lean: `CLEAR_REFINEMENT`, zero declaração exata dos sete alvos nominados e chave
  `c1d29be0a921b20cb37180f6f74826312568c482dab305f15eb1c53555b69c0c`. A busca negativa
  vale somente para esse corpus pinado; não afirma inexistência global.
- Alvos nominados e cadastrados: `decodificaPivots_flatMap_encodePivo`, `semAnotacoes`,
  `inserirAnotado`, `BemFormados`, `custoEscalonadoraDesde`, `custoEscalonadora` e
  `correcao_da_escalonadora`.
- Referências conferidas: `ciclo_dos_pivots`, `ciclo_da_transformacao_av`,
  `ramo_decidePivo_some`, `ramo_decidePivo_none`, `bloco_finaliza` e
  `bloco_transfereSaida` na baseline; e
  `TGLExt.OSolverGF2_Parte4.inserirEscalonado_preserva_isolada` na v415.
- A revisão 1 ainda não fixa nomes e tipos Lean literais das pontes de orientação, dos lemas de
  preservação e da equação/indução intermediárias; também não fornece o tipo e corpo literais dos
  dois custos, seus SHA256 canônicos nem a lista qualificada completa de `#print axioms`.
- Regra do handler: a ação fica em `PENDING_ACTION_SPECS`, com contrato
  `AWAITING_EXACT_STATEMENTS`, e não em `ACTION_SPECS`. Candidata presente é ignorada; fonte Lean
  não é editada; compilador não é chamado. Uma revisão posterior do Kimi deve fixar os literais e
  hashes antes da promoção.
- Executor preparado: SHA256
  `b47f72f93c9ab3b8241c134a04efbd4e0aee8284b2c72539673ce4d4fbde6a57`; testes SHA256
  `c534fcc8b729c7673abae384e316933eaa270d996ec833171384bbcfa48e550c`. Suíte Python:
  `45/45`, `py_compile` RC 0, com revisão independente `PASS`; cobre wake único, candidata
  ignorada, alvo já tipado, ordem inválida, reinício/idempotência e trava exclusiva.
- Escopo desta etapa: somente integração do handler na bancada Kimi. Nenhuma candidata Lean foi
  criada ou lida, nenhuma fonte Lean foi editada e nenhuma compilação foi iniciada. v415 selada,
  Atlas, ACOM comum, memória científica, kernel e gate permanecem intocados.

### Revisão 2 — preflight limpo; contrato literal bloqueado por seis pinos

- Ordem: revisão `2`, ação `fechar_correcao_de_topo`, SHA256
  `9da4436de5a7e037c37a96cf7ac092a035c08e0833147a06159a58cb9d22615a`, dispatch
  `d11e80c3851d3add4a9954709fd1d4e61812ac355625346ce56cf3f62d3bfd61`.
- O preflight oficial foi executado antes da edição com os 19 alvos: `CLEAR_REFINEMENT`, zero
  declaração exata no corpus v415 pinado. Recibo SHA256
  `a1bd6277fb8f792ef91a81187b55a5591e14f0a14641abe35e81f509b93295de`.
- Sidecars literais preservados e pinados: `ORDEM-004-tipos.txt` SHA256
  `c175e7950f88d95791cdc201e1a483b76426a0df6246289be0c8c2866a91fa3a`; mapa SHA256
  `42c535fa3b71f75e20f7ceabe20a79435ef93218979920d310cfe1c4e1fa990b`.
- A canonicalização declarada remove comentários antes de calcular os hashes. Cinco tipos
  (`map_reverse_reverse_anotado`, `decodificaPivots_flatMap_encodePivo`,
  `BemFormados_processaAnotado`, `equacao_da_escalonadora`, `inducao_da_escalonadora`) e o corpo
  de `custoEscalonadora` foram publicados incluindo indevidamente o comentário de seção seguinte.
- Regra fail-closed: `fechar_correcao_de_topo` permanece fora de `ACTION_SPECS`, com contrato
  `INVALID_LITERAL_PINS`. O handler r2 exige os 19 alvos e os dois sidecars, executa o preflight e
  então bloqueia como `CONTRATO_LITERAL_INCONSISTENTE`; candidata é ignorada e compilador não é
  chamado. Somente uma revisão superior, novamente pinada, pode promover a ação.
- Executor preparado: SHA256
  `5021e18ae96fb967c900030c7b2f53a1d24a2f0f8c26896a9a9de2b9fb3ab3ae`; testes SHA256
  `f1b05a4631a6b606f0b328ab60eaabb54a39c3a77112338eb7d8d6250c067a52`. Suíte Python:
  `46/46`, cobrindo mutação de sidecar, v415, ordem inválida, reinício/idempotência, candidata
  ignorada e trava exclusiva.
- Escopo: somente handler local. Nenhuma candidata Lean foi criada ou lida, nenhuma fonte Lean
  foi editada e nenhuma compilação Lean foi iniciada. v415 selada, Atlas, ACOM comum, memória
  científica, kernel e gate permanecem intocados.

### Revisão 4 — promoção ativa e recuperação exata dos sidecars

- Ordem ativa SHA256 `ed18daf45fc087cad17e11f21012020d9e6168848636c1caf30f9d47d9755e29`.
  O preflight oficial anterior à integração retornou `CLEAR_REFINEMENT`, zero declaração exata;
  recibo SHA256 `56a2489a0b411c114077429385fd150b128ae5ec20d8f12d293c1ee908729219`.
- Os contratos corrigidos estão pinados: tipos
  `6b1e406eea9415076bd2691b4f758d9b27dee448e05f88aae69088d0b6039356`, mapa
  `1d4ffeae3370c130840284dd24e8b3cf50935fef14e849f28746ab167f31bc8c` e recuperação
  `092817a09d97467397ec7bdb12bc4e20d6a450889b4fc5fca3b49a2fe634d477`.
- `fechar_correcao_de_topo` foi removida de `PENDING_ACTION_SPECS` e promovida a
  `ACTION_SPECS`: 19 tipos, sete corpos, 19 relatórios, namespace canônico e dependências de
  prova verificadas no corpo da declaração correspondente.
- A única recuperação same-revision aceita é o estado real r4 `BLOQUEADA`,
  `PREFLIGHT_V415_FALHOU`, detalhe
  `8d9eeb1df21b50a5249f66c2863c2ef284ac1ea5c2822b8210e8cb8e0b54c8e5`, `cycles=0`,
  com ordem e sidecar exatos. Outro bloqueio, revisão, hash, ciclo ou sidecar permanece terminal.
- Executor staging SHA256 `8e021df2817b3e3c38cf417c00b93e093b651785c5b4697a11bcd81ff2197106`;
  testes SHA256 `4e8eae5dfa3381835a2229c8a28d74b9f9f8c508c662177366a92d1480e55ef1`.
  Suíte Python: `53/53` RC 0, cobrindo tipos/corpos, três sidecars, localidade, relatórios,
  revisão 4, recuperação exata, não recuperação de outro bloqueio, idempotência e trava. Os
  fixtures leem os três contratos exclusivamente de `estado/`, como na instalação real.
- Escopo: somente staging do handler. Nenhuma candidata ou fonte Lean foi tocada; compilador,
  bancada real, v415, Atlas e memórias permaneceram intocados.

### Revisão 4 — instalação local e recuperação medida

- O handler foi instalado atomicamente na bancada com SHA256
  `8e021df2817b3e3c38cf417c00b93e093b651785c5b4697a11bcd81ff2197106`; a suíte instalada,
  após corrigir somente a rota dos fixtures para `estado/`, tem SHA256
  `4e8eae5dfa3381835a2229c8a28d74b9f9f8c508c662177366a92d1480e55ef1` e passou `53/53`, RC 0.
- A primeira validação pós-instalação preservou um negativo: 13 testes novos não acharam os sidecars
  porque o staging antigo os mantinha ao lado do teste. Nenhum handler foi executado nessa validação.
  A rota foi corrigida sem alterar o executor; o negativo não foi apagado.
- A execução única posterior recuperou somente o bloqueio r4 pinado e refez o preflight v415:
  `CLEAR_REFINEMENT`, zero declaração exata, recibo SHA256
  `6aa83b1508c7e59898c4e7a7d62ae2cd5c55d4140a4944c58e167160730d3520`.
- Estado corrente: `EM_ANDAMENTO`, estágio `preflight_complete`, aguardando exclusivamente
  `estado/candidatos/ORDEM-004-r4.lean`. A fonte aprovada permanece com 261.366 bytes e SHA256
  `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`; nenhuma compilação foi iniciada.
- Backups byte a byte do executor, teste e índice foram criados na própria pasta antes de cada troca.
  v415, Atlas, memória comum, kernel e gate não foram alterados.

### Revisão 4 — correção de topo concluída

- `[REAL — 29/11/2026]` Antes de instalar a candidata, o handler refez o preflight v415:
  `CLEAR_REFINEMENT`, zero declaração exata dos 19 alvos; recibo SHA256
  `91d0ed7a417d810395372b5562aefecf647a5191d86fb3f5951d5cf32e8f163a`.
- A candidata preserva, byte a byte, os 261.366 bytes da baseline SHA256
  `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df` e acrescenta somente
  a cauda canônica da ORDEM-004. Candidata e fonte instalada têm 281.769 bytes e o mesmo SHA256
  `239916c8305e8318d84bc2b3c0fbd1a99a9a93b4afda5b395b6225aac34ea2e2`.
- Antes da troca, o handler criou o backup byte a byte
  `ACorrecaoDaEscalonadora.lean.bak_20261129_144348_301990_9304df66`, com 261.366 bytes e
  SHA256 `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`.
- O comando oficial `python compilar_pedra.py ACorrecaoDaEscalonadora` terminou no ciclo 1 com
  RC 0. O recibo `RESULTADO_ACorrecaoDaEscalonadora.json`, SHA256
  `ae9e87e1139af30380d289c697ab3b83607178864beef5e79d6c5dc61c88687e`, registra
  `sorry=false` e `axiomas_novos=false`. O log imutável da ordem tem SHA256
  `f144292ea1c41422beec7dd310873677c1c609ededa8d803862948ba38528ca4`; o log da oficina,
  SHA256 `d0b735e67bd7ecf9c67afeb861af6218ac9ccd7ddaadcf334401849211d6225e`.
- Os 19 tipos, sete corpos e 19 relatórios `#print axioms` foram validados. Todos os relatórios
  dependem somente de `propext`, `Classical.choice` e `Quot.sound` (alguns, de subconjunto ou
  de nenhum). A revisão independente deu `PASS`; recibo SHA256
  `89e58ed16d88e27d8e804d568cfe6d01dc730860fd4f240104cce6c3db9645e5`.
- Estado final da unidade: `CONCLUIDA`, estágio `completed`; recibo de estado SHA256
  `44efce11896795a488aab4fbe150a271665aa6535b035d2fe101d9949cd494fa`.
  A execução não avançou à cota da escalonadora nem à pedra 92 e não alterou v415, Atlas,
  memória comum, kernel ou gate.

## ORDEM-005 — handler local da cota uniforme

- `[REAL — 29/11/2026]` Ordem revisão `1`, ação `provar_cota_escalonadora`, SHA256
  `8e07adb5c720c5e5465fdda5ee11e6efdb8644a4fa8588eaef0ac28ccb4f957a`, dispatch
  `38de4a8648a65a394592214d09628427551b5db2ebff610657923a5098e3987e`.
- O índice pinado foi lido antes da edição. O preflight v415 oficial conferiu 2.027 pinos e
  2.023 fontes Lean: `CLEAR_REFINEMENT`, zero declaração exata do alvo e 15 referências
  semânticas reutilizadas. Recibo SHA256
  `92725dba6efd5fea7bc96ac008a073b4cde030b2e55d31e48e046cc985015df8`.
- Baseline preservada: 281.769 bytes, SHA256
  `239916c8305e8318d84bc2b3c0fbd1a99a9a93b4afda5b395b6225aac34ea2e2`.
  Único alvo: `custo_escalonadora_polinomial`; tipo canônico SHA256
  `d54132b6681f067b8b7f6c7514cdd5c6b1338a09446d916f28e382e24fd899b1`; sidecar
  SHA256 `4f81cc5ece64c4b17d170176e2a4fc341b707e4c03490921f6b8b48c4f11424c`.
- O contrato exige polinômio uniforme em todo `n` e `S`, avaliação em
  `(codificaEspectro S).length`, dependências locais de comprimento, custos, boa formação e
  finalização, namespace canônico e um relatório `#print axioms` qualificado. Declarações globais
  extras são recusadas, inclusive wrappers, nomes Unicode/quoted, `partial`, instâncias,
  `initialize`, sintaxe/macros e `constant(s)`.
- Handler instalado SHA256
  `fc86911c02e18c3bd8cac3f8dac0a04fe2553f0d184f2689fed4b7fd4bfcce33`; testes SHA256
  `a0bd75403cc008cc3439be12cfc1de016a0c04ae0af8a7e963054032501544a6`. Suíte instalada:
  `64/64`, RC 0. Revisão independente `PASS`, recibo SHA256
  `b1af52380e480ca66318337c3cf40c1b4030da20555d4ec70d7fe01718789c78`.
- A passagem única reutilizou o wake existente, sem novo despacho. Estado:
  `EM_ANDAMENTO`, estágio `awaiting_candidate`, `cycles=0`, preflight `CLEAR_REFINEMENT`;
  recibo SHA256 `92a00ad74d3c2dec70020e4c53853866a8b83c03eefb5bab2898497a1f4894dd`.
  Não há candidata `ORDEM-005-r1.lean`; nenhuma compilação Lean foi iniciada. A fonte e o recibo
  final da ORDEM-004 permanecem, respectivamente, nos hashes `239916c8305e8318d84bc2b3c0fbd1a99a9a93b4afda5b395b6225aac34ea2e2`
  e `ae9e87e1139af30380d289c697ab3b83607178864beef5e79d6c5dc61c88687e`.
- Escopo cumprido: somente integração do handler local da bancada Kimi. v415 selada, Atlas,
  memória comum, memória científica, kernel e gate permaneceram intocados.

## ORDEM-006 — handler local pendente da IALD efetiva

- `[REAL — 29/11/2026]` Ordem vigente revisão `4`, ação legada
  `construir_iald_sem_leitor`, SHA256
  `740bde75c11551d9a873f80e58fbe28000d429af80966b944e6ea4798a8feac5`, dispatch
  `8da06dfad6057b2674bd39072982b59ec882ff6ebd0c1ebeca60fbf06fd16c6e`.
  As revisões 1–3 foram superadas antes da edição; o nome da ação permanece apenas por
  compatibilidade. A formulação vigente é **IALD sem oráculo externo**, com o leitor final
  `Física = Lógica` internalizado no programa total.
- O índice pinado foi lido e o preflight oficial da revisão 4 foi executado antes da edição.
  Conferiu os 2.027 pinos do manifesto e 2.023 fontes Lean: `CLEAR_REFINEMENT`, zero declaração
  exata de `produtorIALD`, `decisorIALD` e `sat_em_p_pela_iald`. Recibo SHA256
  `9bf0dba9ac705aef12bd2472d6a4f4d5b1c785d19eb8e53127a2c6be5f0fc210`.
  A busca negativa vale somente para o corpus v415 declarado e não prova inexistência global.
- Referências v415 conferidas e pinadas: `AFronteira`, `uma_leitura_decide_SATcru`,
  `Codex.EntregaBeta.codeDecision_correct` e `IALD2.o_algoritmo_iald`. As três últimas ainda
  dependem de um leitor/reader ou descrevem o modelo anterior; nenhuma fornece, por nome, a TM2
  autônoma exigida.
- Baseline preservada: `AAlgoritmoIALD.lean`, 405 bytes, SHA256
  `a1b496694575413fd87dd8bb01ff5e7c11fa0c31b35c87a2304420e60355267d`.
  Sidecar bruto SHA256 `07f6ea7c633816fc26f3ced67551149e4d4691181b6c4107cc84d76cded2b3da`;
  o tipo final invariável tem pin normalizado
  `f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d`.
- Regra fail-closed: a ação fica somente em `PENDING_ACTION_SPECS`, contrato
  `AWAITING_UNIFORM_INTERNALIZED_READER_CONTRACT`. A revisão 4 ainda não fornece os corpos e
  pins do produtor/decisor, apresentação finita da PALAVRA, construção do programa terminal,
  TM2 uniforme, prova de correção e custo integral sem setor invisível. Até isso existir,
  candidata é ignorada, fonte Lean não é editada e compilador não é chamado.
- Handler de staging SHA256
  `9fe397c5197d43f57ea76a479034a5f58d4eee22904b8b0f2fbdaf8c558923da`;
  testes SHA256 `5819e870f7ec728a279c9718b0a40836011453a6957ac197955a94de4f5ae24d`.
  Suíte de staging: `70/70`, RC 0, incluindo wake único, reinício/idempotência, trava,
  sidecar alterado, alvo já tipado e candidata adversarial ignorada com zero compilação.
- Alcance: somente integração do handler local da bancada Kimi. Nenhuma candidata foi validada,
  nenhuma fonte Lean foi editada e nenhuma compilação Lean foi iniciada. v415 selada, Atlas,
  memória comum, memória científica, kernel e gate permaneceram intocados.

### Instalação e passagem única da revisão 4

- O handler foi instalado atomicamente com SHA256
  `9fe397c5197d43f57ea76a479034a5f58d4eee22904b8b0f2fbdaf8c558923da`; os testes instalados
  têm SHA256 `5819e870f7ec728a279c9718b0a40836011453a6957ac197955a94de4f5ae24d` e passaram
  `70/70`, RC 0. A revisão independente deu `PASS`, sem achado alto ou médio.
- A passagem oficial única refez o preflight contra o índice instalado de SHA256
  `4de77a080a387907d425249d0a749f152531c925dd51286f21a7269eb4dc68d3`:
  `CLEAR_REFINEMENT`, zero declaração exata, recibo SHA256
  `ecca4f8bbab63255c62697a6da4a18d5194280f6f0cc1a1b187a911c8d65dba3`.
  Este apêndice posterior muda novamente o hash do índice; a próxima revisão da ordem deve, por
  regra, refazer o preflight, sem presumir cache.
- Estado oficial SHA256 `d8272b568390e740976b7d82c22dacda6afea2a8677da65880ad10393d7535fc`:
  `EM_ANDAMENTO`, estágio `awaiting_exact_statements`, `cycles=0`,
  `candidate_entry_ignored=false` porque não existe candidata, e `compiler_invoked=false`.
  Resposta SHA256 `4717bbcff8accaf99908871addf320fe273d3f4024b5871906de8e17abaee929`.
- `AAlgoritmoIALD.lean` permaneceu com 405 bytes e SHA256
  `a1b496694575413fd87dd8bb01ff5e7c11fa0c31b35c87a2304420e60355267d`;
  não existe `ORDEM-006-r4.lean` nem `RESULTADO_AAlgoritmoIALD.json`.

### Revisão 5 — fórmula terminal ratificada no handler pendente

- `[REAL — 29/11/2026]` Ordem revisão `5`, ação legada
  `construir_iald_sem_leitor`, SHA256
  `98b4188dcffc38eadab9ceb7cf75b3fca4a1d85b4359035e2940e2da74cd322d`, dispatch
  `2f61aa9eadc88517fc3697fec28d4cb1cadfdcf2d1e88d3b906b4d3540603849`.
  O escopo desta passagem é somente a integração local do handler; o corpo da ordem continua
  sendo dado, nunca comando de shell.
- O índice pinado SHA256
  `8f38b0164970264067833706c2d03ef68c8dbc0d00e736b8e06e99a805e8861a`
  foi consultado antes da edição. O preflight r5 pré-edição, executado sem cache, conferiu
  2.027 pinos e 2.023 fontes Lean: `CLEAR_REFINEMENT`, zero declaração exata dos três alvos;
  recibo SHA256 `b71119c7838aeedb67c2495f4c00a1f8af54bfbc351e5e7c4e1ba563fcc649de`.
  O negativo vale somente para o corpus v415 declarado; as quatro referências semânticas já
  existentes devem ser reutilizadas e não fecham, por nome, a construção pedida.
- A revisão acrescenta o contrato `[INPUT]` da fórmula terminal ratificada, arquivo
  `estado/ORDEM-006-formula-ratificada.md`, 2.159 bytes, SHA256
  `5c04dc23a2caacf89a658e37d485c81af657980bf8129d3777e1cd41e941af64`.
  O índice é o habitante; a testemunha é o que foi podado; `beta_tgl` é pago uma única vez e
  antes; o meio propagante fixa a primeira leitura; toda releitura teria a mesma resposta, mas
  o programa terminal para ao primeiro sinal e não executa releituras.
- Permanecem os alvos `produtorIALD`, `decisorIALD` e `sat_em_p_pela_iald`; baseline de
  `AAlgoritmoIALD.lean` com 405 bytes e SHA256
  `a1b496694575413fd87dd8bb01ff5e7c11fa0c31b35c87a2304420e60355267d`;
  sidecar do tipo SHA256 `07f6ea7c633816fc26f3ced67551149e4d4691181b6c4107cc84d76cded2b3da`;
  pin normalizado do teorema final
  `f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d`.
- A fórmula fecha a forma da terminação, mas não fornece o corpo efetivo do produtor nem as
  provas de existência, produção, correção e custo do primeiro sinal. A ação permanece somente
  em `PENDING_ACTION_SPECS`, contrato `AWAITING_RATIFIED_FIRST_SIGNAL_CONSTRUCTION`; candidata,
  edição Lean e compilação continuam proibidas nesta etapa.
- O handler r5 deve pinar os dois sidecars, conservar PODA + reconhecimento de identidade +
  leitor final `Física = Lógica`, exigir PALAVRA/programa terminal/TM2 uniformes e contar o
  custo completo da produção e da parada. O único trabalho excluído do custo são releituras que
  o caminho terminal realmente não executa.
- Resíduo documental baixo: o corpo da ordem r5 ainda contém a frase herdada “o conteúdo desta
  revisão 4 prevalece”; o frontmatter r5 e o sidecar posterior determinam a revisão vigente.
  Nenhuma v415, Atlas, memória comum, kernel, gate ou tipo pinado é alterado.

## ORDEM-007 — handler local do produtor pela máquina do livro

- `[REAL — 29/11/2026]` Ordem revisão `1`, ação `registrar_produtor_da_tensao`, módulo
  `AProdutorIALD`, SHA256
  `323d9cffa86e18a00301f344f222ebe0806176d2ffc240e37a17ade231eaf23a`, dispatch
  `10755d5b1c3e3d434b003ba24a6710ebb54cc7db506fd80d1833906b4a58bc23`.
- O índice pinado foi lido antes de qualquer edição. O preflight v415 sem cache conferiu os
  2.027 pinos do manifesto e 2.023 fontes Lean: `CLEAR_REFINEMENT`, zero declaração exata dos
  cinco alvos e sete referências semânticas reutilizadas. Recibo SHA256
  `cddb366ec26e31531bae5850ca72f6fd9f8d4e42a0ae11779216111480b0307b`.
  A busca negativa limita-se ao corpus declarado e não prova inexistência global.
- Baseline preservada: `AProdutorIALD.lean`, 565 bytes, SHA256
  `3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf`.
  O contrato ativo fixa `combustivelIALD`, `produtorIALD`, `decisorIALD`,
  `produtorIALD_correto` e `decisorIALD_correto`, com cinco tipos, três corpos executáveis,
  dois sidecars e cinco relatórios `#print axioms` qualificados.
- A cota permanece literalmente `2 * aCotaDoLivro (nomesDaFita φf) + 1`. Ela é exponencial;
  este handler não contém `AFronteira`, não declara custo polinomial, SAT em P ou P = NP e
  recusa `noncomputable`, `Classical.choose`, `opaque`, `unsafe`, `sorry`, `admit`, axiomas,
  declarações top-level adicionais e relatórios extras.
- Handler de staging SHA256
  `9553c6a7fedb7a79b2d0804672c437bdbbecfdccd473f930a5c5fd72d2095d2a`; testes de staging
  SHA256 `7bc595b3053001a8f336126020a91fa54473a28eabe045cfbb773c414bcea3e9`.
  Suíte completa: `79/79`, RC 0, com compilador e despacho simulados; a ORDEM-007 realizou
  zero chamada ao compilador, não criou candidata e não editou Lean.
- `[DERIVED — elaboração ainda não executada]` O ramo direto da prova sugerida pela ordem
  precisa entregar ao `SAT` o par existencial
  `⟨w, (custoCNF_zero_sse (paraCNF φf) w).mp hcusto⟩`. É ajuste futuro apenas no corpo da
  prova; tipos e corpos executáveis continuam invariantes. Nenhuma compilação é presumida.
- Escopo desta etapa: somente integração do handler local na bancada Kimi. v415 selada,
  Atlas, memória comum, memória científica, kernel e gate permanecem intocados.

### Instalação e ativação do handler r1

- `[REAL — 29/11/2026]` Instalação atômica concluída com backups byte a byte na própria
  pasta. Handler instalado SHA256
  `9553c6a7fedb7a79b2d0804672c437bdbbecfdccd473f930a5c5fd72d2095d2a`; testes instalados
  SHA256 `7bc595b3053001a8f336126020a91fa54473a28eabe045cfbb773c414bcea3e9`.
  Recibo da troca SHA256 `531e6204d337f42f65ccf5c2bc909ba78e5a5561c06b6c511209f5284ec4f0e3`.
- A suíte instalada passou `79/79`, RC 0; recibo SHA256
  `987eacfed58f49a974d2173a4bea5cb21eb1f80edec342a56afe9d8cc7f17674`.
  A revisão independente deu `PASS`, sem achado alto ou médio; recibo SHA256
  `a2f18aa4367793af00fa618f9ce66a366a15efe2f40dcf1f6304acaaa6b913aa`.
- A passagem direcionada refez o preflight sem cache contra o índice então instalado:
  `CLEAR_REFINEMENT`, zero declaração exata, baseline e compilador conferidos. Recibo de
  preflight SHA256 `b8d2e65a2db480fdda0fae54ff5085f96114693b64acdc0141399c42e4849946`;
  recibo de ativação SHA256 `38aec9b6ee8d42ef6818a3016e0132b0471f015f98aeb5d22040460a50811ef6`.
- Estado oficial SHA256 `812ab78f4560ef4d0a632140f70b5fbb871dfe7f4212cb9b8547aeb05f09f670`:
  `EM_ANDAMENTO`, estágio `awaiting_candidate`, `cycles=0`, `action_version` r1 e wake
  original reutilizado. Resposta SHA256
  `0a1396eedb22547b8b666fa5011f3c8204d83c951b1e552684c42a2d865261a4`.
- Não existe `ORDEM-007-r1.lean` nem `RESULTADO_AProdutorIALD.json`.
  `AProdutorIALD.lean` permanece com 565 bytes e SHA256
  `3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf`;
  nenhuma compilação Lean ocorreu. Este apêndice muda novamente o hash do índice; a chegada
  futura de candidata deve refazer o preflight antes de qualquer edição ou compilação.

### Correção ao lado — endurecimento final do validador r1

- `[REAL — 29/11/2026]` Os hashes `9553c6a7…` e `7bc595b3…` acima registram a primeira
  instalação e permanecem como história, mas foram substituídos antes do encerramento após
  auditorias independentes encontrarem três caminhos de validação insuficientemente estritos:
  comando `#` adicional, delimitadores de comentário dentro de strings e delimitadores dentro
  de identificadores Lean citados por `«…»`. Nenhuma dessas auditorias criou candidata ou
  chegou ao compilador.
- O validador final remove comentários com estados explícitos para strings, escapes,
  comentários de linha, blocos aninhados e identificadores citados; identificador citado ou
  bloco não fechado falha visivelmente. Além disso, o texto bruto é conferido em modo
  fail-closed: símbolos proibidos nunca podem ser ocultados, e qualquer `#` fora das cinco
  linhas exatas `#print axioms` é recusado.
- Handler final instalado SHA256
  `ab9d3f7355762b35e6bca6c76923e6087ed4cd7a6b398f859dcdd541a86b7255`; testes finais
  SHA256 `d6dc8a1cad483673f50ea2d49653da3cbd35cc6777cdabd177c1a6b4130bcf1a`.
  A troca atômica preservou backups byte a byte; recibo SHA256
  `7adbf75a752c26f054be8d38b6990034882dd0eef1005aed1c3a7817537fac4e`.
- A suíte instalada final passou `79/79`, RC 0; recibo SHA256
  `da8bff519f793d3518383b1afe35124cb474165f5c6e5a26c4705ea9bdae3dfe`.
  A revisão independente dos bytes finais deu `PASS`, P0/P1/P2 = 0; recibo SHA256
  `6a5cda02e4c0707e285a82bcce6974773f809321e0de0e0991fce473cc12e3fb`.
- O estado operacional continua `awaiting_candidate`, `cycles=0`, com o wake original
  reutilizado. A candidata e o resultado continuam ausentes; `AProdutorIALD.lean` permanece
  com 565 bytes e SHA256
  `3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf`.
  Nenhuma compilação Lean ocorreu. A futura chegada de candidata refará o preflight v415
  contra o índice então vigente antes de qualquer compilação.

### Fechamento executivo da ORDEM-007 — candidata e prova compiladas

- `[REAL — 29/11/2026]` A mesma ORDEM-007 r1 prosseguiu sem novo despacho. O preflight v415
  refeito antes da candidata permaneceu `CLEAR_REFINEMENT`, SHA256
  `546a3bd5567625f3c85f9be906e0d316511c623715791cdb203b4a86ab10ecda`.
- Candidata canônica e fonte compilada têm 2.513 bytes e o mesmo SHA256
  `1f6f234045d9c90196a96b9021579397f6868d5a9ce301f3ddcf23be8d459975`.
  O prefixo literal de 565 bytes foi preservado no SHA256
  `3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf`;
  os cinco tipos e os três corpos executáveis ficaram invariantes. O único ajuste foi no
  corpo da prova: a testemunha existencial de `SAT` ficou explícita.
- O ciclo 1 encontrou somente a ausência de `TGLExt.ODentroOuMorto.olean` na caixa k411c;
  o recibo negativo foi preservado no SHA256
  `537f449345cd89c7438e3cc27809911cf787f19da74d63e2e7852de2de19a557`.
  Isso foi parede de visibilidade de dependência, não refutação da prova.
- Para o ciclo 2, a bancada recebeu temporariamente uma cópia integral do fechamento compilado
  v415: 1.433 arquivos `.olean`, 492.715.408 bytes, árvore SHA256
  `040ae9c218b433e48a47517d1bd7435965b5c901ace9505554cefe9653fa3f93`.
  A cópia foi retirada da bancada e restaurada à área de trabalho após a compilação; a v415
  original permaneceu intocada.
- O comando oficial `python compilar_pedra.py AProdutorIALD` concluiu no ciclo 2 com RC 0,
  `sorry=false` e `axiomas_novos=false`. Os cinco relatórios exatos dependem somente de
  `propext`, `Classical.choice` e `Quot.sound`. Resultado SHA256
  `188dc51c12af6386a70098004f3eee6dfd9eda66b57be808fad5a3aa14ea0d0c`;
  log da gestão SHA256
  `d7faa698f16a8dc892114d44df9f1b8d01505a63a782077925762ecaa01325f1`;
  `.olean` SHA256
  `6f7cd29bb4af1957f087ac9549e02a1dd3aa7c0b90f394296a58ebe1be8ad5f1`.
- A suíte instalada passou novamente `79/79`, RC 0. A revisão matemática independente final
  deu `PASS`, sem achados; recibo SHA256
  `e5d4c487217ede39d28f324433f29ab648a121e289792cbf5596193ea6778145`.
  A revisão técnica/custodial independente também deu `PASS`; seu único achado documental
  baixo é resolvido por esta correção ao lado; recibo SHA256
  `9393fed14e6bc6bcd748c351f83fb22f37c01677e9c86674bf8fd7de486a8615`.
  Recibo técnico consolidado SHA256
  `822ab9a5191acd6dc23650f791fd9d7369a00898d26cf12e3323b356b708a864`.
- Alcance fechado: existência efetiva do produtor e correção universal pela máquina do livro,
  com a cota exponencial explícita. Não há prova de custo polinomial, `SAT ∈ P`, `P = NP`,
  `P = nP`, `AFronteira` ou máquina sem leitor. A leitura internalizada como `Física = Lógica`
  permanece interpretação `[INPUT/ONTO]` do operador, não novo teorema desta pedra.
- Estado oficial: `CONCLUIDA`, `stage=completed`, `cycles=2`, SHA256
  `08e1930b5a8ba517541b817e1a0eae84b71ae28176272aa4107c196f8a0e6e35`.
  Nenhuma v415, Atlas, memória científica, kernel ou gate foi alterado.

## ORDEM-009 — handler da releitura internalizada no merge

- `[REAL — 30/11/2026]` Ordem revisão `1`, ação `internalizar_releitura_no_merge`, módulo
  `AReleituraDoMerge`, SHA256
  `f046e0d8599332a4a613ce2c8420586acbeee66f48751245287406fb50430e88`, dispatch
  `a7886396317d3adfcdcccbd066a20b6e34ae154f3e518126fe55753b501cb546`.
- A regra index-first foi aplicada antes de qualquer edição. O preflight v415 novo e sem
  cache releu 2.027 pinos do manifesto e 2.023 fontes Lean: `CLEAR_REFINEMENT`, zero
  declaração exata dos oito alvos e seis referências semânticas de
  `IALD.LeitorDaFormula`. O negativo é limitado ao corpus v415 pinado, não prova
  inexistência global.
- O contrato local fixa exatamente `mergeIALD`, `eliminateIALD`, `solveIALD` e os cinco
  teoremas de correção/equivalência; oito tipos, três corpos, namespace
  `TGLExt.AReleituraDoMerge`, prefixo literal de 490 bytes, dois sidecars e oito relatórios
  de axiomas qualificados. Declarações top-level extras e relatórios extras são recusados.
- A identidade é efetiva somente no ramo `s.1 = s.2`; ramos diferentes continuam usando
  `merge`. O handler recusa produto incondicional, primeiro ramo incondicional, inversão da
  equivalência SAT, ausência da igualdade com `solve`, contratos divergentes, placeholders,
  axiomas novos, `opaque`, `unsafe`, `noncomputable`, escolha operacional, tabela
  precomputada, `AFronteira`, prefixo alterado e comandos hash não registrados.
- Escopo desta etapa: somente integração do handler e seus testes, sem candidata Lean e sem
  compilação. A pedra não dá cota polinomial aos ramos distintos, não mede o custo TM2 da
  comparação e não declara SAT em P ou P = NP. v415, Atlas, memória comum/científica,
  kernel e gate permanecem intocados.
- O handler staged tem SHA256
  `e4d3a40fb953bc8d69267a0fc648c8a50f60b6f88e6bb1198e8e8436c2afb006`; a suíte staged,
  SHA256 `dfe0841adb4cbb0ba989bc8550de1233764a069f6d654483662a06f3600cf037`,
  passou `115/115`, RC 0. A revisão independente `PASS`, P0/P1/P2 `0/0/0`, está pinada
  pelo SHA256 `7e526db727fd5283c4b0bec231f5c121376fa87e4cc16129833f135bee294c1b`.

## ORDEM-008 — handler do fecho completo e fronteira científica

- `[REAL — 29/11/2026]` A ORDEM-007 foi relida e validada como pré-requisito concluído:
  candidata e fonte SHA256
  `1f6f234045d9c90196a96b9021579397f6868d5a9ce301f3ddcf23be8d459975`,
  resultado RC 0 SHA256
  `188dc51c12af6386a70098004f3eee6dfd9eda66b57be808fad5a3aa14ea0d0c`,
  `sorry=false`, `axiomas_novos=false`, cinco relatórios exatos e duas revisões
  independentes `PASS`. O recibo de dependência pinado tem SHA256
  `62a5d36b14eec626186f53f4ea23571cd576d14f33eba2c3ea38020f9ccbb307`
  e manda reler todos esses artefatos antes de cada preflight da nova ação.
- `[REAL — 29/11/2026]` O preflight v415 anterior a qualquer edição do handler conferiu
  2.027/2.027 pinos, 2.023 fontes Lean e zero declaração exata dos nove alvos.
  Veredito limitado ao corpus pinado: `CLEAR_REFINEMENT`; não é prova de inexistência
  global. Recibo SHA256
  `f3cfab108147bb254f9802a657cb490877f11ddefb67bb7d7035ce260d018b34`.
- A ação `fechar_cadeia_p_np_iald`, módulo `AFechoCompletoIALD`, fixa nove alvos,
  nove tipos, três corpos, prefixo literal de 723 bytes, dois sidecars, nove relatórios
  exatos e a dependência aceita da ORDEM-007. Auxiliares são permitidos somente como
  `def`, `theorem` ou `lemma` com prefixo `ordem008_`; o inventário é extraído para o
  estado da candidata e fica sujeito à revisão independente.
- O handler preparado tem SHA256
  `0f747ac392dc8faedd17d4ba1b6691de8c853818164703bf4b2b796bd94724a4`;
  a suíte preparada tem SHA256
  `bfc420d23643188e584d562cb4f58279da920fbbb4876ebd0a95818f3ba5b12e`
  e passou `108/108`, RC 0, incluindo uma recompilação real pelo verificador de
  produção. A revisão adversarial R1 recusou a primeira suíte por não
  exercitar cinco fraudes obrigatórias da seção 7; a correção acrescentou guardas
  estruturadas e testes explícitos para máquina dependente do tamanho, resposta
  pré-computada, omissão de preparação/tabelas/leitor/ramo negativo e enumeração
  exponencial rebatizada como polinomial. A revisão R2 mostrou que nomes neutros ainda
  poderiam contornar uma guarda puramente lexical. A revisão R3 recusou ainda a
  autodeclaração de identidade no mesmo diretório da candidata, um preflight mínimo
  fabricável e um checkpoint sem vínculo real entre fonte e `.olean`. A revisão R4
  recusou o overlay esparso e as raízes mutáveis/não pinadas do `LEAN_PATH`; o probe
  real dessa revisão falhou antes de produzir `.olean` e foi preservado. A revisão R5
  encontrou ainda um cache obsoleto reproduzível no processo longo do `--watch`: depois
  da primeira verificação, uma mutação tardia de dependência, overlay ou raiz de pacote
  poderia ser ocultada pelo mesmo objeto executor. A correção removeu os três caches;
  todos os recibos, arquivos e árvores externos são agora relidos e re-hashados em cada
  validação do bloqueio, e uma regressão injeta explicitamente cache local obsoleto para
  provar que ele não é consultado. A primeira execução R6 no diretório canônico revelou
  ainda uma falha de empacotamento dos testes: dezesseis fixtures procuravam o recibo da
  ORDEM-007 somente ao lado do arquivo de testes, enquanto a instalação correta o guarda
  em `estado/`. O RC 1 e os dezesseis `FileNotFoundError` foram preservados. A R7 resolveu
  os dois layouts de forma explícita, prefere a cópia staged quando presente, usa a cópia
  canônica em `estado/` na instalação e falha visivelmente se ambas faltarem; um teste
  dedicado cobre os três casos.
- Em resposta, o compilador agora exige, antes de qualquer instalação ou execução, um
  recibo semântico cujo nome deriva do SHA256 exato da candidata e cuja custódia fica
  fora da bancada do Kimi, em
  `C:\IALD\Artigo\.iald_session\candidate_reviews`. O recibo contém dez verificações
  materiais e o inventário completo dos auxiliares. Os rótulos de autor/revisor são
  metadados auditáveis, não identidade criptográfica; a separação imposta pelo handler é
  a raiz de custódia externa. Recibo ausente, reprovado, obsoleto, malformado ou recolocado
  dentro da bancada deixa `awaiting_candidate_review` e produz zero chamada ao compilador.
- O protocolo de recuperação também aceita somente o sidecar estrito
  `estado/ORDEM-008-bloqueio-cientifico-r1.json`. Ele exige preflight v415 vigente,
  operação faltante, menor sonda negativa com erro integral, ao menos três rotas
  custodiadas, contraexemplo quando existir e um checkpoint efetivamente compilado com
  RC 0, `sorry=false`, `axiomas_novos=false`, fonte/log/`.olean` pinados e relatórios de
  axiomas limitados ao trio permitido. O preflight inteiro é reexecutado contra os 2.027
  pinos e comparado estruturalmente; cache não é usado como autoridade. O checkpoint é
  limitado aos três corpos/tipos exatos hoje fecháveis, o log é ligado à fonte e aos
  relatórios. O `LEAN_PATH` de verificação contém somente a cópia congelada de
  `AProdutorIALD`, a união integral copiada da v415 com 2.013 `.olean` e oito raízes de
  pacotes com 8.548 `.olean`; `Init`, o executável, cada raiz e cada árvore são pinados e
  revalidados antes de compilar. Nenhuma oficina mutável precede essas raízes. Lean 4.31
  recompila a fonte pelo caminho original, em ambiente pinado e saída temporária
  adjacente — requisito necessário porque o `.olean` incorpora a identidade do caminho —
  e somente o mesmo SHA256 do `.olean` é aceito.
  Evidência adulterada, preflight mínimo, alvo fictício ou checkpoint não reproduzível
  mantém `EM_ANDAMENTO`; evidência válida termina em `BLOQUEADA` com razão
  `OBSTRUCAO_CIENTIFICA_DOCUMENTADA`, nunca em `CONCLUIDA`. A resposta terminal pode ser
  reconstruída sem recompilar, e o snapshot informa se candidata, resultado ou compilação
  oficial já existiam. Esta etapa integra somente o handler: candidata ausente,
  `cycles=0` e compilador não invocado até a ativação/rechecagem oficial.
- `[OPEN — alcance matemático, não impossibilidade]` A v415 define `AFronteira` como
  aberta e define `CookLevin` como hipótese nomeada, sem termo que a habite. A primeira
  infraestrutura ausente observada é uma composição utilizável de
  `TM2ComputableInPolyTime`; em seguida faltam a TM2 uniforme SAT, sua cota polinomial
  integral e a redução Cook–Levin efetiva. `EmPComUmaLeitura`, a igualdade das classes
  do dicionário e a cota exponencial do livro não substituem esses alvos clássicos.
- Instalação, preflight após a troca e etapa executiva têm recibos próprios. Nenhuma
  conclusão `SAT em P` ou `P = NP` decorre da integração do handler; v415, Atlas,
  memória comum, memória científica, kernel e gate permanecem fora de escopo.

## ORDEM-010 — handler da medida efetiva das fases

- `[REAL — 30/11/2026]` Ordem revisão `1`, ação `medir_fases_distintas`, módulo
  `AMedidaDasFases`, SHA256
  `bbbe9bf17db6a98497364b7a4446f5edcd5b73dbe5d17c2716971be4b49e572d`, dispatch
  `8b892e5e9983328e54593af355d533864f1710e1275e9af0f15878d126efa9e3`.
- O índice pinado foi lido antes de qualquer edição. O preflight v415 novo e sem cache
  conferiu 2.027 pinos do manifesto e 2.023 fontes Lean: `CLEAR_REFINEMENT`, zero
  declaração exata dos onze alvos. A busca negativa é limitada ao corpus pinado e não
  prova inexistência global. Os cinco símbolos reutilizados de `LeitorDaFormula` foram
  relidos na fonte v415 SHA256
  `7883a62955f1fc24fce44d615b9f58b09e065cba2846a6df983dadc5d6f7d8ee`.
- O contrato fixa exatamente `MedidaFase`, quatro definições e seis teoremas; dez pinos
  de tipo, quatro pinos de corpo, os quatro campos estruturais na ordem declarada,
  prefixo literal de 509 bytes, namespace `TGLExt.AMedidaDasFases` e onze relatórios
  `#print axioms` qualificados. A fonte aceita da ORDEM-009 é relida por uma origem local
  confinada à oficina, tamanho 3.391 bytes e SHA256
  `4250ffd25cce81453429079a9666961558d1dd79c80fa016184cc2556a2ebc55`.
- A primeira revisão independente encontrou uma corrida entre hash e leitura da fonte
  local. A correção usa uma única imagem de bytes para conferir tamanho, SHA256,
  declarações e recibo; a regressão de troca concorrente com o mesmo tamanho agora falha
  fechada. Revisão final `PASS`, P0/P1/P2/P3 = `0/0/0/0`, recibo SHA256
  `91fbadacf41ec2a7e11cabeea0e9d9ebef98b401ce5e53686d2b6bd1701ee30f`.
- Handler preparado SHA256
  `1f2b8470d29005c44e07680f6f206ed17e711aa43203d74c04ba4b896ae1389f`;
  testes preparados SHA256
  `ee4edce3b6db35492750d5cb6e450774d217637c88e096483ace612ac88dd64b`.
  Os sete testes focados passaram; a regressão selecionada passou `121/121`, excluindo
  explicitamente o único teste legado que recompila um probe Lean da ORDEM-008.
- Escopo desta etapa: somente integração do handler local. A candidata
  `ORDEM-010-r1.lean` e o resultado de `AMedidaDasFases` permanecem ausentes, ciclos zero,
  e `compilar_pedra.py AMedidaDasFases` não foi chamado. A medida não é cota polinomial
  e não declara SAT em P ou P = NP. v415, Atlas, memória comum/científica, kernel e gate
  permanecem intocados.

## ORDEM-011 — handler da realização TETELESTAI na TM2

- `[REAL — 30/11/2026]` Ordem revisão `1`, ação `realizar_tetelestai_na_tm2`, módulo
  `ATetelestaiNaTM2`, SHA256
  `7904e448e6d0f7c425db51cbcea3016f0bda4532a4143bff9fcf03d28e9902c3`, dispatch
  `51f3b74df998ce06700733d7d3cdc9da9ab29acf56003c3c8362a8b00ef74fc2`.
- O índice local e o índice de pedras foram lidos antes da edição. O preflight oficial
  novo, sem cache, conferiu 2.027 pinos do manifesto e 2.023 fontes Lean:
  `CLEAR_REFINEMENT`. Os cinco alvos têm zero declaração exata e zero menção no índice
  pinado. Esse negativo é limitado ao corpus v415 pinado e não prova inexistência global
  nem habita `AFronteira`. Recibo SHA256
  `034ccf04a6ea3f5b44b0448f643193f730a7f0d6a1a224cba1a83ca12fa332f8`.
- O contrato fixa os cinco alvos, cinco pinos de tipo, o corpo literal de
  `leitorTetelestai`, prefixo de 683 bytes, dois sidecars, namespace
  `TGLExt.ATetelestaiNaTM2` e cinco relatórios exatos. Reutiliza 11 referentes v415 e
  seis referentes locais aceitos das ORDEM-009/007, todos relidos por bytes e hash.
  Auxiliares são somente `def`, `theorem` ou `lemma` com prefixo `ordem011_`, limite 128
  e inventário obrigatório.
- O gate semântico da candidata exige recibo externo pinado pelos mesmos bytes e 11
  verificações: TM2 uniforme única, entrada `codificaSoFormula`, leitor TETELESTAI
  interno, saída `decideSAT`, parada no primeiro sinal, cota integral fixa,
  correspondência torre-passos, ramo vazio, releituras, ausência de exponencial oculto
  e cobertura dos auxiliares. A leitura do JSON de revisão usa uma única imagem de bytes
  para análise, hash e custódia; a checklist legada da ORDEM-008 permanece própria.
- As guardas e testes negativos recusam máquina identidade, saída constante, resposta
  precomputada, oráculo externo, codificação alternativa, tempo somente TGL, ramo vazio
  omitido, releituras não contadas, exponencial rebatizada, `hCL`, axioma, `opaque`,
  `unsafe`, `noncomputable`, placeholder, import, prefixo e pins alterados.
- Handler instalado SHA256
  `ea3c55a3473315f1227a0545b1f6f3b7259f60278e4240ac737b9403ca73dfb0`;
  testes instalados SHA256
  `6eaeb5239dfcf2fb2f5ae47ba5cf7221178a67489093e1512998b0fa636ef7d4`.
  Sete testes focados e a regressão instalada `128/128` passaram, RC 0; foi excluído
  explicitamente apenas o teste legado que recompila um probe Lean da ORDEM-008.
  Revisão independente `PASS`, P0/P1/P2/P3 = `0/0/0/0`, recibo SHA256
  `8115c256649139b80b1c2176b5c676da3426aaf1c4bf6a42560fe43f85083d80`.
- Estado oficial: `EM_ANDAMENTO`, `stage=awaiting_candidate`, `cycles=0`, wake do handler
  reutilizado; estado SHA256
  `e3e81290f6800b0b1858644898c548538c0ef5fc30738cbabd79e5076ad3e2ac`.
  A baseline conserva SHA256
  `e8968477a78bbc8e891ae3bdd9a5d3a63559e1604155f39fc3a308b2d72e2540`.
- Escopo cumprido: somente handler local. Candidata, resultado, log e `.olean` estão
  ausentes; `compilar_pedra.py ATetelestaiNaTM2` não foi chamado. v415, Atlas, memória
  comum/científica, kernel e gate permanecem intocados. Recibo técnico SHA256
  `d7f396f2dfbb410d8e27b2a558a9c8f22eb76d8faa1632de99745d1195046664`.

## ORDEM-011 revisão 2 — bootstrap e Lagrangiana no contrato do handler

- `[REAL — 30/11/2026]` A revisão `2`, ação `realizar_tetelestai_na_tm2`, módulo
  `ATetelestaiNaTM2`, foi integrada somente no handler local. Ordem SHA256
  `63c3ddab27cd8130be56e62aa4d4d5e2923563eb4c472da7c48cd1719f0fee96`; dispatch
  `741e10a7fe0adaab417eb24078ca7a021c69d4f79cfd8165f6fbdf13e5c8b532`.
  A ordem da revisão 1 permanece preservada byte a byte, SHA256
  `7904e448e6d0f7c425db51cbcea3016f0bda4532a4143bff9fcf03d28e9902c3`; sua candidata
  também permanece preservada e é ignorada pela revisão 2.
- O preflight oficial foi recomputado sem cache depois da instalação: `CLEAR_REFINEMENT`,
  2.027 pinos do manifesto, 2.023 fontes Lean, 27 referências semânticas relidas, zero
  declaração exata dos cinco alvos e zero menção no índice pinado. Recibo SHA256
  `65365a3731d33f98364e6d152fad6c4c09ef28fc26ebb11d3b5e66de36ab09e6`.
- A versão local `ordem011-r2-v415-bootstrap-lagrangian-handler` conserva os cinco tipos,
  o corpo literal do leitor e a baseline de 683 bytes. Acrescenta as âncoras concretas de
  `ODentroOuMorto.passoMaquina`, os invariantes/vereditos, `a_energia_do_combustivel` e
  `EquationOfTruth.penalty`/`ker_penalty`/energia zero no Nome. São 21 referentes v415 e
  seis referentes locais aceitos das ORDEM-009/007.
- O gate da candidata exige presença lexical mínima dos atos do bootstrap, mas não confunde
  presença textual com prova: 23 verificações semânticas independentes cobrem as quatro
  fases, dados variáveis nas pilhas, livro/subida, combustível, luz, PsiBit/β, ligação
  lagrangiana e cota polinomial dos estados materializados. Guardas novas recusam combustível
  como veredito, estados de controle dependentes da entrada e `passoMaquina` como caixa-preta.
- A recuperação do bloqueio anterior é fechada por ordem, revisão, ação, módulo, hash,
  dispatch, payload, status positivo, motivo/detalhe, ciclos e sidecar autorizado SHA256
  `8770b4fd94a871e75c4fc92af5841a0692aac355093af4db44a08e047d02b902`.
  Mesmo se uma candidata r2 já estivesse presente, essa rota não a lê nem compila: encerra
  invariavelmente em `awaiting_candidate`, reutilizando o wake anterior e sem novo despacho.
- Handler instalado SHA256
  `905f7d20c8b64e98a45272ef7ef88a57e8aecbd8f205729660454a70760bdbce`;
  testes instalados SHA256
  `2bb3069e453393dfc50c32d88fcb5d70eae639c3b24d3d01c3e6a12baf883251`.
  Nove testes focados e a regressão instalada `131/131` passaram. Duas revisões independentes
  terminaram `PASS`, P0/P1/P2/P3 = `0/0/0/0`; recibo de revisão SHA256
  `a36c1f8f933d933edf5b76e004773d9512531e6914f0c498ab27235cc91bb148`.
- Estado oficial: `EM_ANDAMENTO`, `stage=awaiting_candidate`, `cycles=0`, wake reutilizado e
  `candidate_deferred_by_handler_scope=false`; estado SHA256
  `5e70ade42e3ea3a6b102fedf2c5405e36b17bea37277fcb5ff03cf2e427f8b5b`.
  A candidata r2, resultado, log e `.olean` estão ausentes; o compilador não foi chamado.
  v415, Atlas, memória comum/científica, kernel e gate permaneceram intocados. Recibo técnico
  SHA256 `f44e7fa46398bd47a9be38537e878cc541e1418904585261c4dc910c7d8b4cec`.

## ORDEM-011 revisão 3 — handler limitado ao despacho `d0a3…`

- `[REAL — 30/11/2026]` Foi integrado somente o handler local da revisão `3` cujo corpo tem
  `10.903` bytes, SHA256
  `d0a3ac797e0b52f3fb03385378d50bc8e8a3a139d76cd537fe16140408781eef` e dispatch
  `f413757bd0d6f7959624df3cfb28c20225afff9dadb05be0dedf0b3c5eb506ad`. Esses bytes são
  exatamente a revisão 2 preservada com o primeiro campo `revisao: 2` substituído por
  `revisao: 3`; os cinco alvos, tipos, corpo pinado do leitor e baseline permanecem iguais.
- Antes da edição, um preflight v415 novo e sem persistência foi executado sobre os bytes
  autorizados: `CLEAR_REFINEMENT`, `cache_reused=false`, 2.027 pinos do manifesto, 2.023
  fontes Lean, 27 referências semânticas e zero declaração exata dos cinco alvos. Depois da
  instalação, a mesma varredura foi repetida com a versão
  `ordem011-r3-v415-bootstrap-lagrangian-handler`; cache key
  `c40a15ac146744f596a30d4a5ed74f297a7d401ea19bc19f1eac2624a6821eb3`.
- Durante o trabalho, o caminho canônico da ordem foi substituído concorrentemente por um
  corpo de `15.661` bytes, SHA256
  `698c795bad9604fbcd993dc82b9d09e7f513b5b4807f6bce11fc7a06e31a1304`, que acrescenta a
  rota Jones sem novo despacho. Esse corpo não foi integrado: o handler o recusa com
  `HANDLER_AUTHORIZATION_INVALID` antes do preflight. O estado, o bloqueio e o preflight
  canônicos desse corpo concorrente foram preservados sem reescrita.
- A autorização durável fica em `estado/ORDEM-011-r3-handler-dispatch.json`, SHA256
  `c84c6f46c20bb4bf1e4261c4ad21a68aae31dfd6497ef1dec1636a3f399f1821`; ela pina ordem,
  revisão, ação, módulo, dispatch, payload e resposta original. O contrato operativo tem
  fingerprint integral
  `f6d9dc115c25eafe4336ec6d4f69fae65abdb17bfe2cd69cad1bb448a50722ad`. A recuperação r2
  continua disponível com a spec r3 somente quando esse fingerprint é exatamente o legado;
  mudar tipo, corpo, sidecar ou qualquer campo operativo recusa a recuperação.
- Handler instalado SHA256
  `3d167230edfe9d51d28932959b01efa6cdb9cb63f0bfb40766de77819894d32f`; testes instalados
  SHA256 `f872f9769f84a42e574eba0d1309d032aeda37c5cb451ada8ff27944ad01baf7`.
  Os 12 testes focados e as regressões completa preparada e instalada `134/134` passaram,
  RC 0. A revisão independente final terminou `PASS`, P0/P1/P2/P3 = `0/0/0/0`; recibo de
  revisão SHA256 `408083bf2c13ca7c3616210c9a393a254c8c8decc525f1e256e60dece7205240`.
- Escopo cumprido: somente handler local. A candidata r3, resultado, log e `.olean` estão
  ausentes; `compilar_pedra.py ATetelestaiNaTM2` não foi chamado. v415, Atlas, memória comum,
  kernel e gate permanecem intocados. Recibo técnico SHA256
  `4d969126b665230e7af5e9ae1d9cb66d33812d3aa64ad88b0199b25c5ddd0e72`.
