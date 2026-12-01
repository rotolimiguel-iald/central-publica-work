# ORDEM-004 r4 — recuperação mínima dos sidecars

A ordem ativa é `pedidos/ORDEM-004-correcao-de-topo.md`, revisão 4, SHA-256
`ed18daf45fc087cad17e11f21012020d9e6168848636c1caf30f9d47d9755e29`.

O preflight falhou antes de qualquer candidata porque `PENDING_ACTION_SPECS` pinou os sidecars da revisão 2.
Os contratos corrigidos, já verificados pelo Kimi usando `strip_lean_comments`, são:

- `estado/ORDEM-004-tipos.txt`, SHA-256
  `6b1e406eea9415076bd2691b4f758d9b27dee448e05f88aae69088d0b6039356`;
- `estado/ORDEM-004-tipos-hashes.json`, SHA-256
  `1d4ffeae3370c130840284dd24e8b3cf50935fef14e849f28746ab167f31bc8c`.

A ação `fechar_correcao_de_topo` deve sair de `PENDING_ACTION_SPECS` e entrar em `ACTION_SPECS` com os 19
alvos, todos os pins de tipo, os sete pins de corpo e os 19 relatórios do mapa. Não basta trocar os dois
hashes no contrato pendente: `blocking_reason=CONTRATO_LITERAL_INCONSISTENTE` continuaria bloqueando após o
preflight.

Preservar a baseline Lean `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`, 261366 bytes.
Não editar Lean nesta integração. Rodar os testes do executor, registrar revisão independente e, se o
preflight devolver `CLEAR_REFINEMENT`, prosseguir à candidata e à compilação conforme a ordem ativa.

Se houver divergência, devolver o erro integral sem modificar a fonte aprovada e sem repetir despacho incerto.
