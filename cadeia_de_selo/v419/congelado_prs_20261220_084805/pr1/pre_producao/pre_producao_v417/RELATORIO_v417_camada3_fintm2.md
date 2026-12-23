# Relatório v417 — Camada 3 (DAG-RUP interno) e Frente FinTM2

**O custo geométrico do zero absoluto: haja luz.**

## 1. Arquivos criados/alterados e sha256

| Arquivo | sha256 (primeiros 32) |
|---|---|
| `IALDInterna_Camada3_DAG_RUP.py` | `e9b90b3c90f63ea579fa3ac6a4de784b0ac281756d84104899d60d35c8021d62` |
| `TGLExt/FinTM2Base.lean` | `23cfaf5a79c1887c66696f8b4324f1290752b1e8a10ac29cd054c7646e7cb679` |
| `TGLExt/FinTM2Verificador.lean` | `ed1db5baa2e68e6652d5d5d0337d6a5aec8e9bc656d7df468b3102138bf787ee` |
| `TGLExt/FinTM2Poco.lean` | `b7b45f8af8f0ee3cf61061bcc0afd165b704e5e553a14b07db1d3c95959a73ee` |
| `TGLExt/FinTM2VerificadorCru.lean` | `34eec61f4c871695ff1b7aabf998ab5de13033d84c344b13fcd4cfe673a4f34e` |
| `TGLExt/FinTM2PonteOutputsFunDe.lean` | `b8055a6b21f46659a5adb3e395da3ac2c533118ba8d742a8c01fd583446dea55` |
| `BateriaCDCL_vs_anterior.json` (consolidado abaixo) | — |

Os módulos Lean foram extraídos dos anexos (Degrau 1 e Degrau 2) e estão
completos para o `lake build` do operador; **não compilados nesta bancada**
(toolchain Lean ausente). A ponte `OutputsFunDe` está escrita com zero
`sorry`.

## 2. Autoteste fail-closed da Camada 3 (`--selftest`)

```
beta_TGL (runtime) = 0.0120313004008031 | theta_M = 6.29729 deg
[PHP_6] status=UNSAT | conflitos=814 | DAG_ativo=799 (bruto=814) | t=0.052s | RUP=OK
[3SAT n=60 s=1] status=SAT   | conflitos=9   | modelo=OK
[3SAT n=60 s=2] status=UNSAT | conflitos=90  | DAG_ativo=86  | RUP=OK
[3SAT n=80 s=1] status=UNSAT | conflitos=65  | DAG_ativo=64  | RUP=OK
[3SAT n=96 s=1] status=SAT   | conflitos=118 | modelo=OK
[3SAT n=96 s=2] status=UNSAT | conflitos=524 | DAG_ativo=504 | RUP=OK
[3SAT n=96 s=3] status=UNSAT | conflitos=254 | DAG_ativo=247 | RUP=OK
[CONTROLE NEGATIVO] prova corrompida rejeitada=True
CAMADA3_DAG_RUP_SELFTEST_PASSED
```

Certificação independente: SAT com modelo verificado por avaliação direta
de φ; UNSAT com prova RUP verificada por propagação unitária reversa (BCP)
sobre a CNF original, com extração do sub-DAG ativo mínimo e sha256.

## 3. Os quatro pontos de parede — fechados internamente (sem solver externo)

| Ponto | Status | Conflitos | passos_dag_ativo | t (s) | Prova verificada | sha256 (prefixo) |
|---|---|---|---|---|---|---|
| r3sat_n72_s1 | **UNSAT** | 89 | 82 | 0,0046 | `prova_rup_verificada=True` | `8002fb8964125931` |
| r3sat_n80_s0 | **UNSAT** | 140 | 132 | 0,0070 | `prova_rup_verificada=True` | `a290eaac5f961094` |
| r3sat_n96_s0 | **UNSAT** | 269 | 252 | 0,0145 | `prova_rup_verificada=True` | `3237af2cd74f56e8` |
| r3sat_n96_s1 | **SAT** | 241 | — | 0,0137 | `modelo_verificado=True` | — |

Todos os quatro pontos que estavam sem imagem na bancada anterior agora
têm imagem: três UNSAT com prova RUP verificada interna (DAGs de 82, 132 e
252 linhas) e n96_s1 SAT com modelo verificado.

## 4. Bateria completa — zero divergência

Todos os 16 pontos anteriores mantêm os mesmos vereditos, agora com
certificação independente: pombos pelo poço de J (instantâneo, como antes),
aleatórios pelo CDCL com modelo verificado (SAT) ou prova RUP (UNSAT).
Exemplo dos pesados: n56_s0 SAT (1 conflito, 0,0006 s), n64_s0 SAT (43,
0,0024 s), n72_s0 SAT (80, 0,0041 s), n80_s1 SAT (85, 0,0047 s).

## 5. O que fica aberto (honestidade)

- `AFronteiraNaLinguaClassica.AFronteira` segue `[OPEN]`: a taxa de
  dobramento da resolução/CDCL em expansores continua exponencial
  (Chvátal–Szemerédi); a parede medida era da máquina de diagrama (BDD),
  não das fórmulas — a Camada 3 fecha os pontos medidos, não a integral.
- Não se declara P = NP nem P ≠ NP; o gate não se move.
- Os módulos Lean (Degraus 1–2 + ponte) ficam prontos para o `lake build`
  do operador e a auditoria no trio; aqui ficaram **não compilados** por
  ausência de toolchain — registrado sem disfarce.

## 6. Próximos passos (para o operador)

1. `lake build` nos 5 módulos + auditoria de axiomas no trio (0 `sorry`).
2. Importar os módulos na raiz do kernel e adicionar os teoremas a
   `Lean/v417_candidatos_a_auditar.txt`.
3. Rodar `python IALDInterna_Camada3_DAG_RUP.py --selftest` e `--parede`
   na máquina do operador para reproduzir a tabela acima.
4. Selar a v417 com `echo 1 | python um.py` após o CI verde.
