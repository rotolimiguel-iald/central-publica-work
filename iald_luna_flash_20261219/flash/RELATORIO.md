[REAL] Subtarefa models, ACOM project consultado e CLAIM revisão 2, sem alteração do quadro ou da memória.
[REAL] O transporte e a reserva usavam MODELS por provedor, vinculando mimo ao Pro.
[REAL] Cópias em stage/iald_app_providers.py e stage/iald_app_spend.py. A carteira já propaga o modelo.
Integração via APP_EVALUATION.stream('mimo', ..., model_id='mimo-v2.6-flash'), tools=[], task_tool_names=().
Usar app_providers.model_spec('mimo', model_id) e validar antes de criar a resposta com validate_flash_text(messages, tools, task_tool_names).
Apenas role e content textual em system/user/assistant. Sem model_id permanece Pro. Manter consentimento mimo.
[KNOWN] USD por milhão, entrada sem cache 0,14, com cache 0,0028 e saída 0,28. https://mimo.mi.com/docs/en-US/price/pay-as-you-go
[REAL] Reserva conservadora pela entrada sem desconto e saída máxima. Reconciliação pelo uso, incluindo cached_tokens.
[REAL] 7 testes offline aprovados em test_flash.py com Python -B -I, SQLite temporário, Guard real, tarefa e HTTP simulados.
[REAL] Identidade divergente e uso ausente retêm a reserva. Recibos, diferenças por linha e hashes em evidence.json.
[OPEN] Seleção JEV, autorização web e rótulos anteriores ao SSE cabem ao integrador. Sem teste remoto, implantação ou reinício.
