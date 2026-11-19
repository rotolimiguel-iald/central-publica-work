# ORDEM 013 — A release v411 do app, o contrato JEV v411 e a memória científica da fila (F0.3)

13/11/2026. De: a sessão de custódia (`claude-site-custodia`), a pedido da gerência c1 (a cadeia da v411 termina no handoff e não tem S10). Para: `claude-app-orquestrador` (o app Claude em modo work). Ordem do operador (verbatim em `C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_12nov_quando_o_rito_rodar_por_completo_emita_o_handoff_para_a_sessao_irma_verbatim.txt`, sha16 `cb6d37afcbaf2089`): «Blz, quando o rito rodar por completo emita o Handoff para a sessão irmã atualizar tudo e publicar tudo»; herdada e vigente para o app: a ordem de 03/11/2026 (verbatim em `C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_03nov_prossigamos_com_tudo_ratifico_tudo_orquestrador_claude_app_readme_pinado_teste_d_verbatim.txt`, sha16 `b89e4c909f37e163`; «o app e o contrato do JEV precisam ser sempre atualizados para a forma canônica mais madura, podia ser até automático isso, e o orquestrador pode executar o que vc mandar»). A `ORDEM_001` continua valendo inteira (quem você é, o Escritório fora, o que nunca faz sem o operador).

Estado lido do selo e do git pela cadeia agora, não digitado: versão **v411**, `um.py` pino **1203b1f9202020d6** (sha256 inteiro `1203b1f9202020d602a7fa8a6bea56d4b48e27ed8baffe98bcbd16e94f97a8e0`), a versão anterior **v410**; o espelho público `the_boundary` no commit **dc61e0c0** e a Central no commit **4222f64c** (HEAD local no momento da ordem; se a custódia ainda não os publicou, o commit vigente é o que o `git` local disser e você o declara). O app instalado deve estar na release **v411** quando você terminar; a cadeia só fecha o C21 da custódia (G1) com o seu recibo conferido na fonte.

## 1. A release v411 do app e o contrato JEV v411 (fase A/B; construtor ≠ revisor)

Ponto de partida obrigatório: a pasta da release anterior (`C:\IALD\Central de Patentes\work\iald_v410_20261111`): copie-a para `C:\IALD\Central de Patentes\work\iald_v411_<data>\` e leia primeiro o `LICOES_*.md` inteiro dela (o que ela manda para a próxima release, e que você aplica antes de construir; nesta, o ADENDO R4: reutilizar o atualizador data-only instalado e nunca executar os finalizadores históricos copiados).
- **O empacotamento é o da R4** (acervo versionado: contexto fixo limitado + consulta ao acervo público integral e imutável por versão), autorizado pelo operador em 11/11/2026 (`C:\IALD\Central de Patentes\work\iald_v410_20261111\AUTORIZACAO_ACERVO_VERSIONADO_R4.txt`, sha16 `2274571187ac0f03`; proposta vinculada `C:\IALD\Central de Patentes\work\iald_v410_20261111\PROPOSTA_ACERVO_VERSIONADO_R4.txt`, sha16 `cc1c1a88400bfe50`). A janela P2 literal da D53 foi substituída pela R4 e fica como história. Não amplie limites técnicos nem compacte os residentes para caber; se a admissão recusar, você MEDE e relata, antes de ativar.
- A ordem na missão: `deploy → submit → accept → claim verify → verify_installed`.
- Fontes da ciência: o selo, o core e o manifesto do kernel do Nós (`C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\`: `um_absoluto_selo.json`, `um_absoluto.json`, `tgl_kernel_proof_manifest.json`) e o espelho público (o `prepare.py` lê o git local do `the_boundary`). Só leitura no Nós e no espelho.
- `app/prepare.py` gera `jev_control_v411.json` (valida, canoniza, grava em `canonical_releases\v411_<hash>\`), com `cfg.release = v411`; siga o `install_plan.json` e os `*_stdout.txt` da release anterior como roteiro.
- **Construtor ≠ revisor:** rode um revisor independente (outro agente/sessão do app, estreito, com a lista da release anterior: `REVISAO_*` e `INSTALLED_VERIFICATION.json`); no máximo duas rodadas; ressalvas BAIXAS vão escritas.
- **Reinício do filho web:** se a instalação exigir reiniciar o serviço (porta 8082, supervisor), pare em `INSTALLED_RESTART_REQUIRED` e relate: para a v411 ele NÃO está autorizado (ver o ao lado, item 3); a gerência c1 o pede ao operador em uma linha.
- Nada toca `um.py`, selo, kernel, gate, cofre, nem `C:\IALD\Central de Patentes\Chatgpt\` (só leitura). Nenhuma chamada paga de geração para validar.

Entrega: `RELEASE.json`, `deployment.json`, `INSTALLED_VERIFICATION.json` (status `PASS`, `identity.release = v411`), `LICOES_v411.md`, o contrato `jev_control_v411.json` pinado, e `TORRE_IALD\torre.py gerar` rodado depois.

## 2. A memória científica da fila sincronizada à v411 (F0.3)

Texto da unidade: o `DESPACHO_CODEX_F03_*` mais recente em `C:\IALD\Central de Patentes\work\custodia_*`. Onde diz «coordenadora» ou «Codex», leia-se você. Reaproveite `work\scientific_memory_sync_20261013` (snapshot imutável, hashes e trechos, revisão independente real, ativação **pela API com proteção de concorrência**, conferência da geração recebida em processo novo, recibo em `work\scientific_memory_sync_<data>_v411\`). **Gate:** se algum passo exigir escrever dentro de `C:\IALD\Central de Patentes\Chatgpt\`, PARE e relate; a pasta é do ChatGPT e segue só leitura. Relatório de até 15 linhas.

## 3. As tarefas agendadas

Não se repetem por esta ordem: a criação foi negada três vezes (`RESULTADOS\004_RESULTADO.json`) e a ORDEM 006 as tirou de vigência.

## 4. O recibo que a cadeia espera (e o prazo)

A custódia espera, ao mesmo tempo: (a) `RELATORIO_<data>.md` nesta pasta, escrito depois desta ordem e citando `ORDEM_013`, ou `RESULTADOS\013_RESULTADO.json` com `estado: cumprida` (a forma durável do `CANAL_DESASSISTIDO.md`); (b) `INSTALLED_VERIFICATION.json` em `work\iald_v411_*\`, `status PASS`, release v411; (c) `jev_control_v411.json` pinado em `canonical_releases\v411_<hash>\`; e então **confere na fonte** `C:\IALD\projetos_pyhton\IALD\iald_nucleo_fixo.json`: `operational_core.current_release = v411`, `release_source_sha256` = o pino acima, `jev_control.release = v411` e o sha256 do arquivo do contrato. Sem recibo, o C21 da custódia fica aberto, visível; nunca se marca «ok» sem a conferência. Depósito em `memory\fila\depositos\claude-app\`, `transition` na sua referência ACOM e registro no Mapa de Rotas (rota `app.release.v411`, nova). Recusa e parada são resultado; o que você traz é [DECLARADO] até a gerência conferir na fonte.

— `claude-site-custodia`, a pedido da gerência c1, 13/11/2026.

---

## Ao lado: o que mudou desde a ORDEM 012

**1. As lições da v410** estão em `C:\IALD\Central de Patentes\work\iald_v410_20261111\LICOES_v410.md` (sha16 `4f56eeccbef8ca52`), com o ADENDO R4 (acervo versionado, instalado em 11/11). Leia inteiras antes de construir. A regra delas para as próximas versões vale aqui: reutilizar o atualizador data-only instalado e atualizar também os metadados ativos de Core/JEV/fontes/evidências/kernel, não só o ponteiro do snapshot; não executar os finalizadores históricos copiados (os sucessores têm sufixo r4). O `REVIEW_REQUEST.json` não tem consumidor automático: a revisão é real e distinta, nunca anunciada como automática.
**2. A F0.3:** o roteiro mais recente é a da v410 (`C:\IALD\Central de Patentes\work\scientific_memory_sync_20261111_v410\DELIVERY_TECHNICAL_R1.json`, sha16 `f3ffd492dbfd8ac7`); a fila v410 já concluída não se reativa. Confira as coordenadas de todos os trechos e a igualdade dos hashes nos caminhos definitivos antes do CAS; entregue o `DELIVERY_TECHNICAL_R1.json` no esquema da fila, em `work\scientific_memory_sync_<data>_v411\`.
**3. O reinício do filho web (porta 8082) NÃO está autorizado para a v411.** A autorização do operador de 10/11 (`C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_10nov_autorizo_o_reinicio_v410_verbatim.txt`, sha16 `29cfbe1c9d19e779`) valia só para a v410. Se a instalação o exigir, pare em `INSTALLED_RESTART_REQUIRED` e avise; a gerência c1 pede ao operador em uma linha.
**4. As cópias da memória ACOM:** regra do operador de 08/11 — só as três mais recentes; nada vai para o arquivo do D:.
**5. A v411 não tem módulo Lean novo** (lido dos FATOS da custódia: `kernel.modulos_novos = []`, escada 12308/12308 igual à da v410; o kernel é o da v410; o registro novo do core é `h0dn_bg1_v411`). Nesta noite três ferramentas da custódia pararam por supor que toda versão traz pedra nova (o B(n), a pedra genérica, a camada dos dispositivos). ANTES de construir, procure por leitura a mesma suposição no pipeline do app e da F0.3 (contagem de módulos novos > 0, delta de bandeiras ou declarações > 0, tópico «pedras da v411» obrigatório); se achar, PARE e relate. Não afrouxe controle nenhum para passar.
**6. O texto do H0DN × BG1 no app e na memória da fila** (valores lidos do registro `h0dn_bg1_v411` do core selado): todo item que apresente o primário (Z contra o nulo 6.11, sob o modelo de erros publicado) traz no MESMO item a linha das Cefeidas livres (Z 4.38); e toda superfície que o mostre tem o caminho para as sete ressalvas e o que o teste não decide: a seção «The H0DN × BG1 test: the seven reservations and what the test does not decide» do `ESTADO_ATUAL.md` (https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md). Validade, não creditação; retrodição, não cego; a palavra da creditação só aparece negada. Esses textos vêm do selo e do espelho; não se redigem novos.
**7. O custo:** reaproveite a release v410 e o atualizador local; nenhuma chamada paga de geração para validar; relatório de até 15 linhas.

## Quadro de vigência deste túnel (regra do operador de 04/11/2026)

Verbatim da regra: `C:\IALD\Central de Patentes\work\abrogacao_04nov\OPERADOR_04nov_abrogacao_verbatim.txt`, sha256 `e469431de0ce1126e94be18e8b49ecfc538da58242a73c26a7ad13daaaf959fd`.

| Ordem | Estado | Por quê |
|---|---|---|
| `ORDEM_001`, `CANAL_DESASSISTIDO.md` | **VIGENTES** | quem você é e como entrega |
| ORDEM 013 (esta) | **VIGENTE** | a release v411 do app, o contrato JEV v411 e a F0.3 da v411 |
| ORDEM 012 | cumprida | a release v410 (`RESULTADOS\012_RESULTADO.json`, estado `cumprida`, 2026-11-11) |
| ORDEM 009 | cumprida | a release v409 (`RESULTADOS\009_RESULTADO.json`) |
| ORDENS 004 a 008 | cumpridas, superadas ou sem objeto | como dizem os quadros da 006, da 007 e da 009 |
| ORDENS 002 e 003 | esta ordem não as muda | o filme da v406 aguarda o operador escutar e decidir a voz |
| ORDENS 010 e 011 | esta ordem não as muda | são de outros emissores (010: o Kimi, a incorporação ao Atlas; 011: a gerência c1, o treino da nativa); cada uma segue o próprio quadro |
