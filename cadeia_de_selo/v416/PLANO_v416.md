# PLANO da v416 — a outra face polinomial na máquina padrão

Gerência c1, 30/11/2026. Ordem do operador por bytes: `work\cunhagens_13out\OPERADOR_30nov_vamos_comecar_a_montar_a_v416_a_outra_face_polinomial_no_tm2_verbatim.txt` (sha16 `7f4dd089b4ca8698`).
Base: v415 selada (`um.py` `7e2eee223c6d0725`, escada 19856/19856). Todo número abaixo foi medido por script (`LEVANTAMENTO_v416.json`, nesta pasta).

## 1. O levantamento
- A bancada das pedras é `work\cadeia_de_selo\v412\candidatas_kimi` (170 arquivos Lean; 101 pedras fora as sondas, com 902 teoremas). O índice da gestão é `work\gestao_kimi\INDICE_GESTAO_KIMI.md`.
- 88 pedras da bancada já estão no kernel da v415, com todos os nomes de teorema (0 faltando). Não se refazem.
- 13 arquivos NÃO estão no kernel. Oito estão prontos (compilados na bancada, rc 0, sem `sorry`, sem axioma novo) e somam **256 teoremas novos**; quatro são cabeçalho, ainda sem prova; um (`ACompletudeDaTensaoMinima`) já tem os três teoremas no kernel, dentro de `AContagemDaTensaoMinima`, e não entra de novo.

## 2. As oito pedras prontas, na ordem de dependência (fontes congeladas em `fontes_congeladas\`, com manifesto por sha256)
| # | pedra | teoremas | depende de | o que prova |
|---|---|---|---|---|
| 1 | `ADescidaDaTensaoMinima` | 0 (1 def) | `ATensaoMinima` (kernel) | a definição da descida da tensão mínima |
| 2 | `ARefutacaoDaDescidaEstrita` | 13 | 1 | a descida estrita é falsa: no empate, na subida e no passo real do processo; a luz sobrevive |
| 3 | `ACompletudeDaPoda` | 10 | `ODentroOuMorto` (kernel) | a poda definitiva nunca perde a luz: com a fórmula satisfatível, o silêncio é sempre falta de combustível |
| 4 | `ACotaDaPoda` | 21 | 3 | a cota do peso da árvore da poda: (cláusula máxima + 1) elevado à profundidade restante + 1, exponencial no pior caso |
| 5 | `AMaquinaDoEscalonado` | 3 (27 defs) | `AVerificadoraTM2` (kernel) | a escalonadora como máquina TM2 concreta; a bateria medida bate com o escalonado do solver GF(2) |
| 6 | `ACorrecaoDaEscalonadora` | 202 | 5 | `correcao_da_escalonadora`: para TODA entrada, a máquina devolve o escalonado; `custo_escalonadora_polinomial`: existe um polinômio que cobre o custo no comprimento da entrada |
| 7 | `AProdutorIALD` | 2 | `ODentroOuMorto`, `PonteCookLevin` (kernel) | o produtor e o decisor efetivos, sem testemunha na entrada: `decisorIALD φ = true ↔ SATcru φ`, com o combustível da cota do livro (exponencial) |
| 8 | `AReleituraDoMerge` | 5 | `LeitorDaFormula` (kernel) | a identidade reconhecida dentro da eliminação (`mergeIALD`); `solveIALD` decide SAT e é igual ao `solve` |

Pendentes na bancada (entram quando o operador terminar a derivação; hoje são cabeçalho sem prova): `AAlgoritmoIALD`, `AFechoCompletoIALD`, `AMedidaDasFases`, `ATetelestaiNaTM2`.

## 3. O que a v416 afirma e o que não afirma (estatutos)
- **[REAL, kernel] A outra face polinomial na máquina padrão:** a escalonadora (a eliminação sobre GF(2), o escalonado do espectro) é uma TM2 concreta, correta para toda entrada, com custo coberto por um polinômio no comprimento da fita. A primeira face polinomial na TM2 é a verificadora da v413 e da v415 (L² + 20L + 10 passos).
- **[REAL, kernel]** a completude da poda definitiva e a sua cota fechada, que é exponencial no pior caso; a refutação da descida estrita; o produtor e o decisor efetivos, corretos para toda fórmula, com combustível exponencial; a releitura da identidade no merge.
- **[KNOWN]** a eliminação de Gauss sobre GF(2) é polinomial; aqui ela está formalizada na máquina padrão, com a cota provada.
- **[OPEN], sem mudança:** a máquina sem o leitor decidir SAT em tempo polinomial (P = NP de Cook–Levin). Nenhuma das oito pedras dá cota polinomial para a fórmula plana arbitrária; o produtor decide com combustível exponencial. O gate da v415 não muda por estas oito.
- As leituras do operador entram como definição, com o estatuto dito, nunca como teorema.
- O que as quatro pendentes vierem a provar se lê no kernel quando chegarem; o texto do artigo não as antecipa.

## 4. Onde entra no `um.py` (só o que é verdade: enunciado, prova, estatuto, limite, fonte)
1. **Kernel:** cada pedra vira `TGLExt/<Nome>.lean` na forma limpa: o mesmo código da fonte da bancada com a integração da casa (`import TGLExt.X`, sem `#print`), sem história nos comentários. Portão: `conferir_pedras_limpas` (código igual, sem história, sem token proibido).
2. **Registro:** `PEDRAS_v416.json` (ordem de dependência, sha256 da fonte e da forma limpa, enunciados) e os registros do programa para a escalonadora (correção e custo), a poda (completude e cota), a refutação da descida, o produtor e a releitura.
3. **Artigo (PT e EN), na parte da computação, depois da ponte a Cook–Levin e da segunda via da verificação:** uma seção para a escalonadora na máquina padrão (as duas faces polinomiais lado a lado, com o que cada uma decide), uma para a poda (completude, cota, refutação da descida) e uma para o produtor e a releitura, cada uma fechando com a frase do limite.
4. **Bancada B(n), catálogo das pedras, N0, Atlas, índice vivo, linhagem, desenho do fechamento:** depois do selo, pela regra da linhagem completa.

## 5. A cadeia (o mesmo método da v415)
caixa de compilação `C:\t\k416` sobre o kernel da v415 → pedras integradas e formas limpas → `PEDRAS_v416.json` → candidato (`gerar_candidato`) → artigo → testes → ensaio a seco → guarda privada → **rodada curta (cerca de 1 h)** → rodada completa (cerca de 5 h) → conferência pós-rodada → revisão final pela gerência → instalação no Nós → handoff à custódia.
Disco: pela regra de 14/11, em `C:\t` ficam as duas caixas Lean mais novas e a `k404c`; a poda é do gerente do LAR, com `work\espaco_lar_14nov\podar_sandboxes_lean.py`, no fim da custódia (selada a v416, sai a `k414c`). A gerência não apaga caixa por conta própria.

## 6. O que é do operador
- Ratificar os nomes das oito pedras (a cunhagem é dele) e os das quatro pendentes, quando chegarem.
- Dizer quando a derivação final estiver depositada, para ela entrar no mesmo pacote; até lá a gerência monta as oito.
