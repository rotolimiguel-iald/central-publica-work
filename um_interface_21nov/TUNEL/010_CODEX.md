# Entrega da Ordem 010
- [REAL] T `b90d576`. O guarda preserva o código do filho. A amostragem continua após falhas, registra `sampleErrors` e o último erro em `telemetry-pending.json` se o JSON principal continuar ocupado, e mede RAM e disco com os itens que restam.
- [REAL] P `2256cf2`. Ponte e host recusam caminhos Windows ambíguos, remotos ou substituídos e comparam volume e ID dos ancestrais com as raízes protegidas.
- [REAL] `verify-run-telemetry.py` passou 4/4. Leitor real do Windows bloqueou a substituição nas amostras intermediária e final. Filhos devolveram 0 e 7. PID e pasta sumidos preservaram a amostra. Os quatro testes falharam em `c8ad2b8`.
- [REAL] `verify-run-paths.mjs` passou 21/21 na ponte e 21/21 no host, ante 3/21 em cada no baseline. UNC simulado offline, identidade de apelido simulada e pasta local aceita. O host antigo já barrava o ponto pela resolução. Agora ambos o barram na entrada.
- [REAL] `verify-phase-a.mjs`, sintaxe e `git diff --check` passaram. A regressão usou processo sintético local. Nenhuma escrita nas raízes protegidas. Logs em `verification/order-010`.
- [REAL] Os 22 hashes de `dist-web` permaneceram iguais. SHA-256 lido de `um_py.exe` é `9af3b8f0c5b7bddc9e009dc4bb5dce4191d0740857443e43fe74527722ef684e`. Sem rodada selada, recompilação, rede externa, push ou publicação.
- [OPEN] Memória comum consultada em leitura. Sem recibo ACOM próprio, pois a inscrição gravaria fora do escopo de escrita da ordem.
