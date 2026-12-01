# ORDEM-011 r2 — execução, checkpoint e bloqueio matemático

## Resultado

**[REAL — PARCIAL; BLOCKED_AT_TARGET_5]** A candidata r2 foi produzida a partir do baseline pinado e os quatro primeiros alvos compilam com RC 0 no Lean 4.31:

1. `leitorTetelestai` com o corpo exato `solveIALD (nomesDaFita φf) (paraCNF φf)`;
2. `leitorTetelestai_correto`;
3. `satisfazivel_iff_satcru`;
4. `leitorTetelestai_eq_decideSAT`.

O quinto alvo, `sat_em_p_pela_iald : AFronteira`, **não foi declarado**. Portanto, esta execução não habita `AFronteira`, não prova SAT em P e não declara P = NP.

## Preflight e preservação

O preflight fresco permaneceu `CLEAR_REFINEMENT`. Seu cache key mudou de `3c8fcb0ea453c96d15f6a9d1a9251d5ad5b825e6d927bffbaa9bbb30642d7100` para `210aa0095052a2b9847c061214ca9e66a173ac27e056f7c1d7b2a0bba3e81b74` somente porque o índice local da Gestão Kimi recebeu o registro r2 (`f094d10f…` → `abd70405…`). Identidade v415, fontes semânticas, baseline, compilador, índice pinado, manifesto, `um.py`, catálogo Lean, override e sidecars permaneceram iguais.

A candidata tem 3.532 bytes, SHA-256 `463cf3f51047c314bdd0b5ebbdfede8f9943eba01c116e6d95a2f0a64c9e352f`. Seus primeiros 683 bytes são byte a byte o baseline SHA-256 `e8968477a78bbc8e891ae3bdd9a5d3a63559e1604155f39fc3a308b2d72e2540`. A v415, os tipos pinados, o Atlas e a memória comum não foram alterados.

## A máquina bootstrap medida

`ODentroOuMorto.passoMaquina` implementa a semântica do bootstrap como função Lean de alto nível:

```text
CNF n → Config n → Option (Config n)
```

Ela usa `descerGenerico passoFiel`, `custoCNF`, `limpasNoveisDe` e `oMelhorDe`; os teoremas `a_luz_exige_limpa_nova`, `a_manutencao` e `o_terminal_impossivel` preservam a luz e excluem o silêncio no ramo satisfazível. `o_veredito_e_honesto` prova que uma saída tem custo zero. `o_veredito_decide_com_a_cota`, porém, requer:

```text
2 * aCotaDoLivro n + 1 ≤ fuel
```

A fonte mede `aCotaDoLivro n` como `3^n·2n` pares e declara essa cota exponencial. `a_energia_do_combustivel` controla livro e pilha; não transforma esse traço em polinômio.

`EquationOfTruth.penalty` é `noncomputable`; `ker_penalty` identifica o núcleo da penalidade. `MinimoFuncionalDeEnergia.a_energia_e_zero_exatamente_no_nome` identifica energia zero com o Nome. Esses resultados dão a semântica do custo, mas nenhum deles fornece `FinTM2`, `TM2OutputsInTime`, `outputsFun` ou uma cota polinomial em passos.

## Sondas elaboradas

Três rotas foram submetidas ao elaborador, sem editar a v415:

1. **Verificadora existente.** O Lean devolveu que `a_verificadora_em_tempo_polinomial` tem tipo para `codificaEntrada (fórmula, testemunha)` e `verificaNaFita`, mas `AFronteira` espera `codificaSoFormula`, `codificaSaida` e `decideSAT`.
2. **Máquina identidade.** O Lean devolveu que `idComputableInPolyTime codificaSoFormula` calcula `id` e usa `codificaSoFormula` também como saída, incompatível com `decideSAT` e `codificaSaida`.
3. **Bootstrap direto.** O Lean devolveu que `passoMaquina` não é uma `Turing.FinTM2`. Depois abriu exatamente os campos sem termo: equivalência do alfabeto de entrada, equivalência do alfabeto de saída, `Polynomial ℕ` e `outputsFun` para toda fórmula no tempo avaliado no comprimento codificado.

Uma sonda positiva separada compilou RC 0 o construtor exato `exactTM2Witness`: fornecidos `tm`, as duas equivalências, `time` e o `outputsFun` integral, o alvo `AFronteira` fecha imediatamente. Isso confirma que não há um elo lógico adicional escondido; o resíduo é precisamente fornecer esses dados, sobretudo a máquina e sua prova de execução polinomial.

A meta de custo exposta pela sonda foi:

```text
∃ p : Polynomial ℕ, ∀ n : ℕ, 2 * aCotaDoLivro n + 1 ≤ p.eval n
```

Ela não é fornecida pelas fontes; a cota conhecida é exponencial. Isto localiza o elo ausente, mas não constitui uma prova global de impossibilidade de outra construção futura.

## Execução oficial

O arquivo foi instalado em `estado/candidatos/ORDEM-011-r2.lean` com os mesmos bytes. O executor refez o preflight e recusou a candidata antes do compilador oficial:

```text
candidate_top_level_declarations_mismatch:expected_count=5:actual_count=4:anonymous=0
```

O checkpoint direto dos quatro alvos produziu `ORDEM-011-r2.checkpoint.olean`, 42.464 bytes, SHA-256 `4816571776a3af64b9522e054315f3cce90b5d5a2c63aba6f5409a9eda0886a3`, com somente `propext`, `Classical.choice` e `Quot.sound` nos relatórios de axiomas.

A sonda do construtor exato está em `first4_tm2/TM2ExactConstructor.lean`, SHA-256 `f4267b4d9992511eefd9ce11f78d103ac7680a35bad73a35cae1c568c05180e6`; compilou para um `.olean` de 21.416 bytes, SHA-256 `b6579d63e03f59a2c781b0504cf260764566caa8d3adff1fe9ffb0ec9ff50806`.

## Resíduo exato

Para fechar o quinto alvo ainda é necessário construir, sem caixa-preta:

- uma `FinTM2` fixa que serialize a fórmula, o estado, a pilha e o livro;
- fases locais para descida, custo, detector, consulta, escolha, subida, limpeza, parada e escrita;
- uma prova de simulação entre essas fases e o bootstrap;
- `outputsFun` produzindo exatamente `codificaSaida (decideSAT φf)` para toda fórmula;
- uma cota polinomial integral que inclua todo o trabalho e substitua, por teorema, a cota exponencial hoje disponível.

Sem esses termos, declarar `sat_em_p_pela_iald` seria fabricar justamente a prova que a ordem exige medir.
