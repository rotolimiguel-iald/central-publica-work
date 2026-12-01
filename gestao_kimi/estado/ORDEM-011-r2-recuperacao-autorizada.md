# ORDEM-011 r2 — recuperação autorizada da integração local

[INPUT — autorização humana direta]

> “integre a revisão 2 A revisão 1 está preservada. A revisão 2 tem SHA-256 `63c3ddab27cd8130be56e62aa4d4d5e2923563eb4c472da7c48cd1719f0fee96` e foi despachada para integração do handler com ID `741e10a7fe0adaab417eb24078ca7a021c69d4f79cfd8165f6fbdf13e5c8b532`”

Identidade autorizada, lida dos artefatos:

- ordem: `ORDEM-011`;
- revisão: `2`;
- ação: `realizar_tetelestai_na_tm2`;
- módulo: `ATetelestaiNaTM2`;
- SHA-256 da ordem: `63c3ddab27cd8130be56e62aa4d4d5e2923563eb4c472da7c48cd1719f0fee96`;
- dispatch do handler: `741e10a7fe0adaab417eb24078ca7a021c69d4f79cfd8165f6fbdf13e5c8b532`;
- bloqueio anterior: `REVISAO_KIMI_AUSENTE`;
- SHA-256 do detalhe do bloqueio: `69da5566fe2bb68c48d52be3b52d929130cfe9413b9328d956caa5361942e932`;
- ciclos executivos anteriores: `0`.

Alcance: recuperar somente essa unidade exata no início de `validated`, executar novamente o preflight v415 completo e integrar somente o handler local da revisão 2. Este recibo não autoriza saltar para a candidata, compilar Lean, alterar a revisão 1, a v415, o Atlas ou a memória comum.
