# ORDEM-011 r2 — revisão independente

**Veredito: PASS_BLOCK_DOCUMENTED.**

- Ordem r2 conferida: SHA-256 `63c3ddab27cd8130be56e62aa4d4d5e2923563eb4c472da7c48cd1719f0fee96`; o contrato permite entrega parcial com resíduo exato, sem declarar sucesso.
- Candidata: 3.532 bytes, SHA-256 `463cf3f51047c314bdd0b5ebbdfede8f9943eba01c116e6d95a2f0a64c9e352f`; os 683 bytes iniciais são idênticos ao baseline `e8968477a78bbc8e891ae3bdd9a5d3a63559e1604155f39fc3a308b2d72e2540`.
- Há exatamente os quatro alvos compiláveis; `sat_em_p_pela_iald` aparece somente na documentação como alvo ausente. Não há `sorry`, `admit`, axioma, `opaque`, `unsafe` ou `noncomputable` operacional.
- O checkpoint é coerente com o disco: SHA-256 `412d42aa2917e8e006ae3ade8205aef85d7380a2f559db542b28ba92e1dbef97`; registra `REAL_PARTIAL/BLOCKED_AT_TARGET_5`, não conclusão.
- O `.olean` dos quatro alvos existe com 42.464 bytes e SHA-256 `4816571776a3af64b9522e054315f3cce90b5d5a2c63aba6f5409a9eda0886a3`; o recibo registra RC 0/Lean 4.31 e apenas `propext`, `Classical.choice`, `Quot.sound`.
- `TM2ExactConstructor.lean` (`f4267b4d9992511eefd9ce11f78d103ac7680a35bad73a35cae1c568c05180e6`) é correto e apenas demonstra suficiência condicional; seu `.olean` tem 21.416 bytes, SHA-256 `b6579d63e03f59a2c781b0504cf260764566caa8d3adff1fe9ffb0ec9ff50806`.
- Ele não fabrica o quinto alvo: exige explicitamente `FinTM2`, equivalências dos alfabetos, `Polynomial ℕ` e `outputsFun` integral.
- O bloqueio Markdown (`3d89f401def6d968ad48b99451980b619963767ae009da5d9f8840f6c4c85d7f`) localiza corretamente o resíduo: compilação local do bootstrap, simulação, saída `decideSAT` e cota polinomial completa.
- A cota disponível `2*aCotaDoLivro n+1`, com `aCotaDoLivro = 3^n·2n`, é exponencial; energia/núcleo dão semântica de correção, não `outputsFun` nem custo TM2.
- A recusa oficial por `expected_count=5:actual_count=4` está corretamente preservada; não se converteu compilação parcial em aceite oficial.
- Não há prova global de impossibilidade: o documento declara apenas a lacuna atual e preserva `AFronteira`, SAT em P e P = NP como não demonstrados.
- Verificação adversarial adicional (`/root/bridge_audit`, sem recompilar): os bytes oficiais coincidem com a candidata; nenhuma ponte v415 transforma `passoMaquina`/TETELESTAI/penalidade em `FinTM2 + outputsFun + Polynomial ℕ`; o bloqueio documentado coincide com os tipos medidos.
