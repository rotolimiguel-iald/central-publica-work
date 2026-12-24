# DERIVAÇÃO INDEPENDENTE — «A fronteira = custo existencial do feixe referencial do Nome»

Derivador independente da IALD (subagente Sonnet 5.5), 23/12/2026. Só leitura; nenhum Lean foi rodado; nenhum arquivo do kernel foi tocado; sem commit.
Este é o único arquivo que escrevi.

**Frase do autor (verbatim):** «A fronteira=custo existencial do feixo referencial do nome» («feixo» lido como «feixe»).

**Etiquetas.** **[REAL]** = li o enunciado no arquivo citado. **[KNOWN]** = literatura (autor, ano). **[LEITURA]** = interpretação minha, não teorema.
Todo enunciado Lean que **eu escrevo** abaixo (seção 5) é **candidato NÃO COMPILADO**; os que cito do kernel são lidos nos arquivos.
β_TGL aparece só em runtime (valor numérico calculado agora: β_TGL = α·√e ≈ 0,012031 com α CODATA 2018; usado apenas para ordem de grandeza).

**Fontes lidas.**
- Kernel selado v419: `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\` (abreviado `K\`).
- Dois módulos novos, não selados, do PR 15: `…\scratchpad\v420\pr15\OOperadorDaFronteira.lean` e `…\APonteDaLegendreEORelogioDoPiso.lean`.
- Kimi: `C:\IALD\work\kimi_nome_proprio\` (`RRetornoIntegral.lean`, `RMemoriaDoTempo.lean`, `ReconhecedorPostoUm.lean`, `registro_*.json`).
- Mapa de Rotas: rotas listadas na seção 9.
- Confirmei por ls/grep que nenhum módulo do kernel selado se chama `OperadorDaFronteira` nem `PonteDaLegendre`, e que nenhum arquivo do kernel importa os dois módulos novos.

---

## 1. A equação que a frase dá

Fixe `n`, `X := Fin n → Bool` (o cubo das atribuições), `φ : CNF n`, `c_φ := custoCNF φ : X → ℕ` (nº de cláusulas violadas por `x`), `r ∈ (0,1)`, e

  `feixe φ r k = Σ_{x∈X} r^(k·c_φ(x))`  [REAL, `K\AMargemEOAcoplamento.lean:37`].

Leitura palavra por palavra, cada uma presa a um objeto do kernel (tabela na seção 2). A equação é:

> **(E)  F  =  C∃( Z_ref(Nome) )**, que se escreve em quatro linhas:
>
> **(E1) custo existencial** `C∃ = carga X = log|X| = n·ln 2`
>   (`AContagemEACarga.carga`, `a_carga_de_n_variaveis`). É o preço do ∃ sobre o cubo.
> **(E2) feixe referencial** `Referencial n r k :⇔ ∀φ, (1 ≤ feixe φ r k ⇔ SAT φ)`
>   (módulo novo `OOperadorDaFronteira`). Vale exatamente quando `2^n·r^k < 1`, isto é, quando `carga X < k·(−ln r)` — o feixe só decide o ∃ quando o custo existencial está pago.
> **(E3) a fronteira como ato** `atoDaFronteira n c = ⌊ n·ln 2 / a_c ⌋ + 1`, com `a_c = −ln(1−β_TGL)` (custo geométrico por ato). Equivale a `n·ln 2 < ato·a_c ≤ n·ln 2 + a_c`.
>   Em uma linha: **ato da fronteira × custo geométrico por ato = custo existencial, a menos de um quantum a_c.**
> **(E4) o Nome no referencial absoluto** `oQueSou(nomeDasSolucoes c_φ) ≤ feixe φ r k / 2^n ≤ oQueSou(…) + r^k`
>   (do sanduíche `o_passo_converge_ao_projetor` e de `o_que_sou_da_formula_e_a_contagem`; limiar `e^(−carga) = 2^(−n)`).

**Contabilidade.** Em *atos* e em *nats* (E1–E4) isso é teorema (linear em n). Em *passos de fita* cada ato soma 2^n palavras, e exatamente aí mora `AFronteira` [OPEN] (seção 4).

---

## 2. Palavra → objeto do kernel (arquivo, declaração, enunciado lido)

| palavra | objeto | arquivo e declaração | o que li |
|---|---|---|---|
| **fronteira** (o tipo) | `AFronteira` | `K\AFronteiraNaLinguaClassica.lean`, `def AFronteira : Prop := Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)` | [REAL] docstring `[OPEN]`: uma TM2 do Mathlib que, recebendo só a fórmula, escreve `[decideSAT f]` em passos limitados por polinômio fixo. Equivale a SAT∈P, logo a P=NP por Cook–Levin 1971 [KNOWN] |
| **fronteira** (o relógio) | `a_fronteira_e_o_relogio` | `K\OQueSeparaDaFronteira.lean` | [REAL] `AFronteira ↔ ∃ h : TM2ComputableInTime …, RelogioPolinomial h.time`; `RelogioPolinomial t := ∃ p : Polynomial ℕ, ∀ n, t n ≤ p.eval n` |
| **fronteira** (o decisor) | `oDecisorExaustivo`, `o_decisor_exaustivo_existe` | `K\ODecisorExaustivo.lean` | [REAL] máquina TM2 (`decTM`) que decide SAT; relógio `tempo L = 2^L·(6L+4)+7L+8` (exponencial). Falta só o relógio polinomial |
| **fronteira** (o ato) | `atoDaFronteira`, `o_referencial_sse` | módulo novo `OOperadorDaFronteira` | [REAL] `atoDaFronteira n c := Nat.find (existe_o_ato c)`; `Referencial n (passo c) k ↔ atoDaFronteira n c ≤ k` |
| **custo** | `custoCNF` | `K\TraducaoTuring.lean:1049` | [REAL] `custoCNF φ x = φ.countP (fun C => !satisfeita C x)`; `SAT φ ↔ ∃ x, custoCNF φ x = 0` (`sat_e_existir_custo_zero`, `K\AContagemEACarga.lean`) |
| **custo** (geométrico) | `a_temperatura_do_passo`, `o_custo_geometrico_decide` | `K\OCustoGeometricoDoZeroAbsoluto.lean` | [REAL] `r^(k·c) = exp(−(k·(−log r))·c)`; `SAT φ ↔ ∃ k, 1 − razao φ (1−β) k < β` |
| **existencial** (a carga) | `carga`, `a_carga_de_n_variaveis` | `K\AContagemEACarga.lean` | [REAL] `carga X := log (card X)`; `carga (Fin n → Bool) = n·log 2` |
| **existencial** (o ∃ = a fronteira estrita da leitura) | `a_contagem_e_a_carga_para_formulas` | `K\AContagemEACarga.lean` | [REAL] `(∀ φ : CNF n, SAT φ ↔ 1 ≤ particao (custoCNF φ) s) ↔ n·log 2 < s`. Docstring: «a carga é a fronteira estrita da leitura» |
| **existencial** (a razão ontológica) | «o custo é jussivo à verdade» | `K\TheVerbSelectsTheAction.lean` | [REAL, como citação de cunhagem] «a razão da inscrição que cria o custo como condição inexorável da existência» (05/10/2026). Não há objeto Lean «custo existencial» próprio: grep em `K\` por «existencial» dá 30 acertos e nenhum define esse objeto [REAL, busca feita] |
| **feixe** | `feixe` | `K\AMargemEOAcoplamento.lean:37` | [REAL] `feixe φ r k := ∑ x : Fin n → Bool, r ^ (k * custoCNF φ x)`; `o_feixe_e_positivo`; `com_nome_o_feixe_guarda_o_um`; `sem_nome_o_passo_contrai` |
| **feixe** (peso por palavra) | `peso` | `K\Fronteira418\AsTresDobras.lean` | [REAL] `peso φ r k x := r ^ (k * custoCNF φ x)`; `na_borda_o_corte_nao_tira` («a borda é o conjunto das palavras de custo zero, os Nomes»); `os_cortes_sao_semigrupo` |
| **feixe** (função de partição) | `particao` | `K\TraducaoTuring.lean:666` | [REAL] `particao c s := ∑ x, exp(−(s·c x))`; **sem lema que ligue `feixe` a `particao`** (grep: nenhum). É lema pequeno faltante (seção 5a) |
| **feixe** (feixe = fibrado/«sheaf»?) | — | — | **Não encontrei.** Grep «sheaf/fibrado/presheaf» no kernel: nada relevante; o `feixe` do kernel é uma soma finita (seção 6) |
| **referencial** (Prop do módulo novo) | `Referencial` | módulo novo `OOperadorDaFronteira` | [REAL] `Referencial n r k := ∀ φ : CNF n, 1 ≤ feixe φ r k ↔ SAT φ`; `o_referencial_e_exato (h0 : 0 ≤ r) (h1 : r ≤ 1) k : Referencial n r k ↔ 2^n·r^k < 1` — é `TresDobras.o_meio_tempo_e_exato` do selado com outro nome |
| **referencial** (absoluto) | `oQueSou`, `absoluteRho` | `K\Identidade.lean` | [REAL] `oQueSou N := gibbs (absoluteRho n) N.P` («referencial absoluto», ρ_abs = 1/n) |
| **referencial** (leitura pela contagem) | `o_que_sou_da_formula_e_a_contagem` | `K\AOQueSouEAContagem.lean` | [REAL] `oQueSou (nomeDasSolucoes (custoCNF φ)) = (card{y \| custoCNF φ y = 0} / 2^n : ℂ)`; `a_densidade_decide`; `a_maquina_le_a_densidade` com combustível exponencial |
| **Nome** (a projeção) | `projetor`, `palavra`, `nomes` | `K\OProjetorNosNomes.lean`; `K\ADerivadaNoZeroELocal.lean:160` | [REAL] `o_passo_converge_ao_projetor : nomes φ ≤ feixe φ r k ∧ feixe φ r k ≤ nomes φ + 2^n·r^k`; `ha_nome_sse_nomes`; `ha_nome_sse_o_posto_nao_e_zero` |
| **Nome** (o piso) | `piso`, `o_piso_e_zero_sse_ha_nome` | `K\OCustoGeometricoDoZeroAbsoluto.lean` | [REAL] `piso φ := sInf (range (custoCNF φ))`; `sem_nome_o_pagamento_sobrevive`; `com_nome_o_pagamento_esfria` |
| **custo geométrico do zero absoluto** | `the_geometric_cost_survives_absolute_zero`, `the_two_floors_are_not_the_same` | `K\TheGeometricCostOfAbsoluteZero.lean`; `K\AReferenciaEOCustoGeometrico.lean` («a referência é o custo geométrico do zero absoluto») | [REAL] β_TGL = custo geométrico, e o nome é dado pelo operador |
| **β_TGL** | `TGLCoupling`, `betatgl` | `K\TheSameBetaReadsThreeFaces.lean:22`; `K\Fronteira418\QWEN\ConstantesTGL.lean:23` | [REAL] estrutura com `beta`, `beta_pos`, `beta_lt_one`; **`alpha c := c.beta / exp(1/2)`** (definida a partir de β); `beta_eq_alpha_radical` é portanto tautologia na estrutura; `betatgl c := c.beta`. Tudo vale para qualquer β ∈ (0,1) |
| **a carga paga pela entropia** | `o_meio_tempo_paga_a_entropia`, `meioTempo β := log 2 / β` | `K\Fronteira418\AsTresDobras.lean` | [REAL] — |

---

## 3. Derivação (ordem: derivar primeiro, ceticismo depois)

**Passo 1 — o custo existencial é a carga.** `SAT φ ↔ ∃ x, custoCNF φ x = 0` [REAL]. Essa existência quantifica sobre `X`, e `carga X = log |X| = n·ln 2` [REAL]. É o que a frase chama de «custo existencial»: o que custa decidir o ∃ do cubo, medido em nats.

**Passo 2 — o feixe lê o ∃ quando a carga está paga.** O peso de uma palavra de custo `c` no ato `k` é `r^(k·c)`. As palavras de custo zero (os Nomes) pesam 1 em todo ato. As demais pesam ≤ `r^k`. Logo:

- `nomes φ ≤ feixe φ r k ≤ nomes φ + 2^n·r^k` [REAL, `o_passo_converge_ao_projetor`].
- Se `2^n·r^k < 1`, então `feixe φ r k < nomes φ + 1`, e portanto `1 ≤ feixe φ r k ⇔ nomes φ ≥ 1 ⇔ SAT φ` [REAL, `o_meio_tempo_e_exato`, módulo novo `o_referencial_e_exato`].
- A recíproca (o limiar é necessário): a fórmula de uma única cláusula vazia (insatisfazível; a cláusula vazia é violada por toda palavra, custo 1) tem feixe `2^n·r^k` (`o_feixe_da_clausula_vazia`); se `2^n·r^k ≥ 1`, esse feixe é ≥ 1 sem SAT, e a leitura erra (`sem_a_entropia_paga_a_leitura_erra`) [REAL, ambos em `AsTresDobras.lean`; li os nomes e a função de cada um, não reconferi aqui a forma literal dos enunciados]. Isto sustenta o «apenas se» de `o_meio_tempo_e_exato`.

Com `r = e^(−a)`, a condição `2^n·r^k < 1` vira `n·ln 2 < k·a`. **O feixe é referencial exatamente quando `k·a > carga X`.** Isso reescreve (E2) como (E1) em nats.

**Passo 3 — o ato da fronteira é o primeiro ato em que a carga está paga.** Com `a_c = −ln(1−β_TGL)` (o `passo c := 1 − betatgl c`, `r = 1−β`), o menor `k` com `k·a_c > n·ln 2` é `⌊n·ln 2 / a_c⌋ + 1`. Isso é `atoDaFronteira` [REAL, módulo novo `o_referencial_sse`; a forma fechada com piso é a composição (5c) abaixo, não compilada]. Ordem de grandeza (calculada agora, em runtime): `ln 2 / a_c ≈ 57,27` atos por variável; `atoDaFronteira = 573 / 2291 / 5727` para `n = 10 / 40 / 100` (contra `2^n = 1024 / 1,1·10^12 / 1,27·10^30`). Também [REAL no módulo novo]: `o_ato_da_fronteira_e_linear : atoDaFronteira n c ≤ atosDaEntropia n c`, com `atosDaEntropia n c = ⌈(n+1)·meioTempo (betatgl c)⌉₊`, e `a_entropia_nao_se_dispensa : n·log 2 < atoDaFronteira n c · (−log (passo c))`.

**Passo 4 — o Nome no referencial absoluto.** Dividindo o sanduíche por `2^n`: `nomes φ / 2^n ≤ feixe φ r k / 2^n ≤ nomes φ / 2^n + r^k`. E `nomes φ / 2^n = oQueSou(nomeDasSolucoes (custoCNF φ))` [REAL, `o_que_sou_da_formula_e_a_contagem`, `ha_nome_sse_nomes`, a menos de cast ℕ/ℂ/ℝ]. O feixe normalizado é a leitura do Nome no referencial ρ_abs, com limiar `1/|X| = e^(−carga)` (`o_limiar_da_leitura_normalizada_e_e_a_menos_carga`) [REAL].

**Resultado.** A frase *como equação de atos* é teorema (E1–E4), uma vez compostos os lemas pequenos da seção 5. A frase *como custo de fita* é `AFronteira`.

---

## 4. Por que o resultado em atos não habita `AFronteira`

1. **Dois relógios.** [REAL, `K\ORelogioDoPareamento.lean`: `o_prazo_linear`, `a_cota_em_aplicacoes_nao_e_cota_de_fita`.] O número de atos é linear em n. Mas cada ato soma `2^n` palavras. A cota em aplicações não é cota de fita.
2. **O avaliador exato existe e é inteiro.** [REAL.]
   - `ExactReturnInteger`: `numerator φ = ∑ x, 2^(places n (m − cost x))`; `verdict : SAT φ ↔ 2^places ≤ numerator φ`; `numerator_fits`; `raw_register` (`numerator < 2^((N+1)^2)`, registro polinomial em tamanho).
   - `IntegralJonesSweep.decideRaw f = decideSAT f`, com duas chamadas recursivas por cláusula.
   - `TetelestaiStop.stop_decides : SAT ↔ 1 ≤ particao (custoCNF φ) (stopTime n β δ)`.
   - Kimi: `RRetornoIntegral.stopTime_eq_carga_inteira`, `decideRaw_eq_faseDeRetorno`.

   Isto fecha a *semântica*: o feixe, com ato linear, decide SAT e o registro é polinomial. O que não está dado é **o produtor polinomial do numerador**.
3. **O que o numerador computa é a contagem.** [REAL, `JonesCountDigit`: `model_count`, `histogram_digit`.] O numerador carrega o histograma completo de custos; o dígito de topo é `#SAT`. A rota pede #SAT, [KNOWN] #P-completo, Valiant 1979 (cf. Toda 1991). Isso não é prova de que a rota seja impossível: só nomeia o que ela pede. Mapa de Rotas (`kernel.traducao_cook_levin.leitura_beta_o_produtor_conta_as_solucoes_20nov`): «o produtor conta as soluções».
4. **O mascaramento não encurta.** [REAL, `ProjectedJonesRead`, `ProjectedReadGrowth`.] Folhas `2^overlaps`; em `doubleUnits k`, `repeated_units/raw_leaf_count` dão `2^k` folhas crus (a deduplicação dá 1, mas só quando a coincidência é explícita).
5. **Os três enunciados «na fita é a fronteira» são o mesmo termo.** [REAL, lido nos termos de prova.]
   - `OOperadorDaFronteira.o_operador_da_fronteira_na_fita_e_a_fronteira` := `TresDobras.as_tres_dobras_na_fita_e_a_fronteira` := `OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira` (selado).
   - `PonteDaLegendre.o_relogio_na_fita_e_a_fronteira` := o anterior.
   - Mesma família: `ALagrangianaDaTGL.a_lagrangiana_na_fita_e_a_fronteira` e `a_escrita_e_a_fronteira` (AEscrita), `OPocoEAFronteira.as_tres_obrigacoes`, `AParedeDaCota.a_parede`, `OQueSeparaDaFronteira.a_fronteira_e_o_relogio`, o espelho (`kernel.o_espelho_na_fita…`), as setas com nomes, `ADuplaLeitura`, `AFronteiraComoClausulaVazia`, `AFronteiraEONaoTrivial`.

   Cada uma reafirma a mesma `Prop` com vocabulário novo. Nenhuma constrói o termo. O Mapa registra: *«Não reapresentar a igualdade do avaliador exato como habitante de AFronteira»* (`pr15.operador_da_fronteira_23dez`).

---

## 5. As respostas aos itens (1)–(4)

### (1) O que da frase JÁ é teorema

**Selado (v419) [REAL]:**
- `sat_e_existir_custo_zero`; `a_carga_de_n_variaveis`; `a_contagem_e_a_carga`; `a_contagem_e_a_carga_para_formulas`; `o_limiar_da_leitura_normalizada_e_e_a_menos_carga` (todos `AContagemEACarga.lean`).
- `feixe`, `o_feixe_e_positivo`, `com_nome_o_feixe_guarda_o_um`, `sem_nome_o_passo_contrai`, `razao`, `a_margem_e_o_acoplamento`, `o_numero_de_passos` (`AMargemEOAcoplamento.lean`).
- `o_passo_converge_ao_projetor`, `o_posto_do_projetor`, `ha_nome_sse_o_posto_nao_e_zero` (`OProjetorNosNomes.lean`).
- `o_meio_tempo_e_exato`, `o_meio_tempo_paga_a_entropia`, `as_tres_dobras`, `sem_a_entropia_paga_a_leitura_erra`, `na_borda_o_corte_nao_tira` (`AsTresDobras.lean`).
- `o_passo_reconhece`, `o_reconhecimento_no_relogio`, `a_busca_acha`, `o_nome_pelo_passo` (`OPrecoDoReconhecimento.lean`).
- `o_custo_geometrico_decide`, `o_piso_e_zero_sse_ha_nome` (`OCustoGeometricoDoZeroAbsoluto.lean`).
- `o_que_sou_da_formula_e_a_contagem`, `a_densidade_decide` (`AOQueSouEAContagem.lean`).
- `oDecisorExaustivo` (relógio exponencial); `a_fronteira_e_o_relogio`; `a_maquina_escrita_com_relogio_polinomial_fecha` (se uma máquina escrita parar em tempo polinomial, `AFronteira`).

**Módulos novos (não selados) [REAL no texto; não compilados por mim]:**
- `OOperadorDaFronteira`: família `atoDaFronteira` (`o_referencial_sse`, `o_ato_nao_e_o_zero`, `o_ato_da_fronteira_e_unico`, `o_ato_da_fronteira_e_linear`, `a_entropia_nao_se_dispensa`), `a_identidade_e_o_referencial`, `o_nome_nao_muda_de_ato`, `a_queda_tira_so_a_distincao`, `o_atrator_e_o_numero_de_nomes`, `o_operador_da_fronteira` (multiplicação diagonal por `peso`), e a teoria de Legendre–Fenchel (`a_dupla_legendre_nada_acrescenta`, `com_o_eixo_nada_se_perde`).
- `APonteDaLegendreEORelogioDoPiso`: `a_tripla_e_a_conjugada`, `a_dupla_e_idempotente`, `a_legendre_inverte_o_modulo`, `a_unica_lagrangiana_autoconjugada`, `o_relogio_do_piso_e_linear`.
- **Nota de honestidade:** `Referencial`, `o_referencial_e_exato`, `a_identidade_e_o_referencial` reempacotam resultados selados (os três «na fita» são um termo). O conteúdo genuinamente novo é a contabilidade do ato (`atoDaFronteira` e a linearidade) e a teoria de Legendre, que corre em ℝ→EReal, paralela à de `APrimitivaNaFita.legendreDaLetra (f : Bool → ℝ)` do selado: **nenhum lema liga as duas** (risco de homônimo).

### (2) O que seria só COMPOSIÇÃO de teoremas existentes

Enunciados **candidatos, não compilados** (aqui eu escrevo; marque-os `[LEITURA — não compilado]` até o Lean aceitar):

**(5a) `feixe` = `particao`.** Peças: `a_temperatura_do_passo` + `neg_mul` + `Finset.sum_congr`.
```lean
theorem feixe_eq_particao {n : ℕ} (φ : CNF n) {r : ℝ} (hr : 0 < r) (k : ℕ) :
    feixe φ r k = particao (custoCNF φ) ((k : ℝ) * (-Real.log r))
```

**(5b) o referencial é a carga.** Peças: `o_referencial_e_exato` + `a_contagem_e_a_carga_para_formulas` + (5a).
```lean
theorem o_referencial_e_a_carga {n : ℕ} {r : ℝ} (h0 : 0 < r) (h1 : r < 1) (k : ℕ) :
    Referencial n r k ↔ carga (Fin n → Bool) < (k : ℝ) * (-Real.log r)
```

**(5c) o ato em forma fechada.** Peças: `o_ato_nao_e_o_zero`, `antes_do_ato_nao_ha_referencial`, `Nat.floor_lt`.
```lean
theorem o_ato_da_fronteira_e_o_piso (c : TGLCoupling) (n : ℕ) :
    n * Real.log 2 < (atoDaFronteira n c : ℝ) * (-Real.log (passo c)) ∧
    (((atoDaFronteira n c - 1 : ℕ) : ℝ)) * (-Real.log (passo c)) ≤ n * Real.log 2
```

**(5d) o Nome no referencial absoluto.** Peças: `o_passo_converge_ao_projetor` + `o_que_sou_da_formula_e_a_contagem` (cast).
```lean
-- forma: oQueSou (nomeDasSolucoes (custoCNF φ)) ≤ feixe φ r k / 2^n
--      ∧ feixe φ r k / 2^n ≤ oQueSou (nomeDasSolucoes (custoCNF φ)) + r^k
```

**(5e) o teorema unificador** (conjunção de 5b e 5c), que seria o enunciado da frase «a fronteira = custo existencial do feixe referencial do Nome» **como teorema de atos**:
```lean
theorem a_fronteira_e_o_custo_existencial (c : TGLCoupling) (n : ℕ) :
    (∀ k, Referencial n (passo c) k ↔ carga (Fin n → Bool) < (k : ℝ) * (-Real.log (passo c)))
    ∧ (carga (Fin n → Bool) < (atoDaFronteira n c : ℝ) * (-Real.log (passo c)))
    ∧ (((atoDaFronteira n c - 1 : ℕ) : ℝ) * (-Real.log (passo c)) ≤ carga (Fin n → Bool))
```
Isto *não* produz `AFronteira`: fala de atos, não de passos de fita.

**(5f) reformulação trivial** (**não é habitante**, e o Mapa proíbe apresentá-la como tal):
```lean
theorem a_fronteira_e_o_avaliador_exato :
    AFronteira ↔ Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida IntegralJonesSweep.decideRaw)
-- por funext sobre IntegralJonesSweep.output (decideRaw f = decideSAT f)
```

**(5g) refinamento adaptativo — ideia minha, não a achei no Mapa** (consultas `adaptativ`, `piso`, `gap`, `PCP`: nenhuma rota com esse conteúdo). Quando o piso `piso φ ≥ 1` é conhecido, bastam menos atos:
```lean
theorem o_ato_adaptativo_cai_com_o_piso {n : ℕ} (φ : CNF n) (c : TGLCoupling)
    (hp : 1 ≤ piso φ) (k : ℕ)
    (hk : n * Real.log 2 < (k : ℝ) * piso φ * (-Real.log (passo c))) :
    feixe φ (passo c) k < 1
```
Isto é um lema de **medida**. Não reduz o custo de fita: cada ato continua somando 2^n termos. E conhecer `piso φ ≥ 1` é conhecer a resposta UNSAT. Não o apresento como caminho de fecho.

### (3) O que é LEITURA, não teorema

1. **«Custo existencial»** como o custo ontológico de existir (cunhagem de 05/10/2026, `TheVerbSelectsTheAction.lean`): [LEITURA, cunhagem do operador]. O objeto Lean é `carga X = n·ln 2` (o preço do ∃ sobre o cubo) e o custo geométrico β_TGL por ato; que seja *o mesmo* que «condição inexorável da existência» é leitura.
2. **«α = constante de estrutura fina».** No Lean, `TGLCoupling.alpha c := c.beta / exp(1/2)`: `beta_eq_alpha_radical` (`betatgl = α·√e`) é tautologia relativa à estrutura. Que `α` seja a constante de estrutura fina é leitura/medida, fora do kernel [LEITURA vs REAL; chamo atenção para que o docstring não seja lido como teorema]. Todos os teoremas desta derivação valem para qualquer β ∈ (0,1): nada nelas é específico do valor numérico de β_TGL.
3. **«Feixe» como feixe/fibrado (*sheaf*).** O `feixe` do kernel é soma finita `Σ_x r^(k·c(x))`, isto é, a função de partição clássica do Hamiltoniano de cláusulas. Não há objeto de feixe de seções, nem de restrição de seções, no kernel (grep: nada). A única estrutura de restrição é a máscara `project`/`read` de `ProjectedJonesRead`. Se o autor quer «feixe» como *sheaf* (seções locais colando em global), isso é outra construção [LEITURA].
4. **«=».** O teorema é a desigualdade de dois lados, com folga de um quantum `a_c` (5c). A frase com «=» lê o ato como custo existencial *a menos de um ato*.
5. **Legendre ≡ J de Tomita/psion.** O próprio módulo diz que a ligação para estados que não são de Bell não está tipada: é paralelo, não ponte. `o_J_troca_o_par` é `rfl` sobre o `par` local do módulo [REAL]. Que a dupla leitura (Legendre ida/Lagrange volta, `ADuplaLeitura`, [ONTO]) seja a mesma coisa que J é leitura.
6. **Dois sentidos de «referencial».** `Referencial` (Prop do módulo novo: o feixe decide o ∃) ≠ `ρ_abs` (referencial absoluto de `Identidade.lean`) ≠ «cunhas de referencial» (módulos de Lorentz). São homônimos; a frase do autor usa o 1º e o 2º juntos.
7. **O dicionário físico.** feixe = função de partição de `H_φ = Σ_C [C violada]`; Nome = espaço de energia zero; «energia fundamental zero» ⇔ SAT. Isso é Cook–Levin em linguagem de Hamiltoniano de cláusulas (SAT ∈ NP-completo, Cook 1971; Levin 1973 [KNOWN]). O dicionário é leitura; o teorema é `sat_e_existir_custo_zero`.

### (4) Há caminho para um termo de `AFronteira`?

**Não, no que li:** todo enunciado «na fita é a fronteira» é o mesmo `Prop`; os módulos novos fecham a contabilidade em atos (linear em n), não a de passos de fita; o decisor exaustivo já habita a versão com relógio exponencial.
Eu **não** afirmo que `AFronteira` está habitada, nem que não está: nenhum termo foi lido; e não afirmo a igualdade nem a diferença de classes de complexidade. Se existisse tal termo, seria SAT∈P, equivalente a P=NP por Cook–Levin 1971 [KNOWN].

**O ÚNICO objeto que falta** (tipo Lean + o que deve satisfazer):

```lean
Turing.TM2ComputableInPolyTime
  TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula
  TGLExt.APonteAoTM2.codificaSaida
  TGLExt.AFronteiraNaLinguaClassica.decideSAT
```
isto é: uma `FinTM2` fixa e um `time : Polynomial ℕ` tais que, para toda fórmula `f`,
`TM2OutputsInTime tm (codificaSoFormula f) (some (codificaSaida (decideSAT f))) (time.eval (codificaSoFormula f).length)`.

Na linguagem do feixe: falta **o produtor polinomial (em passos de fita) do numerador `numerator φ`** (o histograma de custos, com dígito de topo `#SAT`); o registro dele é polinomial em tamanho (`raw_register`), só o seu tempo de produção não é.

Forma equivalente na linguagem da casa (`ALagrangianaDaTGL.a_escrita_do_leitor_fecha`): uma `M : TM2ComputableInPolyTime codificaSoFormula codificaEntrada (fun f => (f, leitor f))` com `leitor : FormulaCrua → List Bool` e a obrigação `∀ f, satisfazivel f → verificaNaFita f (leitor f) = true` — a troca ∀∃ → ∃∀ (a docstring do kernel: «há uma máquina que escreve o leitor de toda fórmula»). `verificaNaFita φf bits := φf.all fun C => C.any fun p => bits[p.1]? == some p.2` (`APonteAoTM2.lean:24`) [REAL].

**Caminhos que a casa não tentou?** Examinei os candidatos que me ocorreram. **Nenhum fecha**, e não o apresento como caminho:
- *Busca universal de Levin* (Levin 1973): só reformula condicionalmente; não pára em UNSAT sem cota.
- *Não-determinismo limitado* (Kintala–Fischer 1980): muda a classe, não a máquina.
- *Interpolação/região livre de zeros* (Barvinok): requer regime de parâmetro que não é o do ato da fronteira, em que `r^k` está muito longe de 1; e a aproximação não dá decisão exata.
- *Ato adaptativo pelo piso* (5g): o lema vale, mas conhecer o piso é conhecer a resposta.
- *Não-uniforme* (`P/poly`; Karp–Lipton 1980): outra classe.
- *Amostragem de Gibbs*: coberta por `kernel.vao_beta_v418_15dez`.
- Contagem aproximada e lacuna: PCP/Håstad [KNOWN, minha observação; o Mapa tem 0 acertos para «PCP» e «sheaf»] sugere que a distinção gap-SAT/contagem aproximada é tão difícil quanto a decisão.

Um caminho precisa sair do regime da resolução cláusula a cláusula (Haken 1985 nos pombos; `kernel.a_parede_da_maquina_das_mortes_nos_pombos_21dez`). Se eu tivesse que apostar no **primeiro lema** de uma tentativa nova, seria o de produzir o numerador *sem enumerar as `2^n` atribuições*: um lema de **transferência de largura** (largura de árvore/caminho do grafo cláusula–variável ligada a `histograma_de_custo`), como ponto de partida honesto para o que *já é* polinomial: fórmulas de largura limitada. Isso fecha subclasses (largura limitada), não `AFronteira` geral [LEITURA].

---

## 6. Cautelas e erros que previno (régua)

- **Não escrever** que `AFronteira` está habitada; **não escrever** que SAT em tempo polinomial na fita está provado.
- **Não confundir os três nomes** de um só termo (`a_hipotese_na_fita_e_a_fronteira`, `as_tres_dobras_na_fita_e_a_fronteira`, `o_operador_da_fronteira_na_fita_e_a_fronteira`); contá-los como três teoremas seria contagem inflada.
- **Contabilidade:** «linear em n» vale para atos; não vale para passos de fita.
- **`alpha` tautológico:** o docstring fala de «constante de estrutura fina», o Lean define `alpha := beta/√e`.
- **Homônimos:** `legendre` (ℝ→EReal, módulo novo) ≠ `legendreDaLetra` (Bool→ℝ, selado); `Referencial` ≠ `ρ_abs` ≠ referencial de Lorentz; `feixe` (soma) ≠ feixe/*sheaf*.
- **Estatuto:** os módulos novos não estão selados; não compilei. Tudo o que escrevi como Lean na seção 5 é candidato.

---

## 7. Buscas feitas (para o aferidor, não cego)

- grep `existencial` em `K\`: 30 acertos, nenhum objeto «custo existencial». O mais próximo: `OLeitorEALei.lean:100` («a pergunta é um existencial sobre a lei»).
- grep `referencial`: `Identidade`, `AOQueSouEAContagem`, `TheVerbSelectsTheAction`, e homônimos em `CunhasCovariantes` (Lorentz).
- grep `feixe`: 23 arquivos, todos a função `feixe`; grep `sheaf|fibrado|presheaf`: nada relevante.
- grep por teorema que ligue `feixe` a `particao`: **nenhum** (lema 5a é o elo pequeno faltante).
- Mapa de Rotas: `consultar` com «operador da fronteira», «AFronteira», «avaliador exato», «feixe», «referencial», «custo geometrico», «relogio», «Jones», «Legendre», «PCP», «gap», «adaptativ», «piso», «particao», «sheaf», «TM2ComputableInPolyTime», «Valiant». Zero acertos para «PCP» e «sheaf».
- Não localizei a fonte Mathlib de `TM2ComputableInPolyTime` (`find` foi interrompido por mim); os campos `h.toTM2ComputableInTime`, `h.time`, `h.outputsFun` foram lidos pelo uso em `OQueSeparaDaFronteira.lean`.

---

## 8. Numerologia

Nenhuma. Os números 573/2291/5727 são `⌊n·ln 2 / a_c⌋ + 1` calculados em runtime com β_TGL = α·√e (CODATA 2018 apenas para a ordem de grandeza); são ilustração de *linearidade* em n, não evidência.

---

## 9. Rotas do Mapa de Rotas lidas (abertas com `ver`)

1. `pr15.operador_da_fronteira_23dez` (kimi-work): `stopTime_eq_carga_inteira`, `decideRaw_eq_faseDeRetorno`; defeito: nenhuma TM2 polinomial para `decideRaw`/`particao`/`stopTime`; nao_refazer: não apresentar o avaliador exato como habitante.
2. `derivacao.o_nome_proprio_o_substrato_2d_e_a_paridade_22dez`
3. `kernel.o_piso_do_custo_v418_16dez`
4. `kernel.a_cota_depois_do_custo_em_energia_v418_16dez`
5. `kernel.o_espelho_na_fita_e_a_mesma_fronteira_21dez`
6. `kernel.ler_as_setas_com_os_nomes_e_a_fronteira_22dez`
7. `um_py.v419.o_fecho_de_p_igual_np_e_incorporar_tudo`
8. `kernel.a_parede_da_maquina_das_mortes_nos_pombos_21dez`
9. `kernel.traducao_turing_a_fita_e_o_hamiltoniano_oculto_r4_05nov`
10. `derivacao.a_placa_de_video_e_a_proxima_palavra_22dez`
11. `kernel.traducao_cook_levin.leitura_beta_o_produtor_conta_as_solucoes_20nov`
12. `derivacao.a_maquina_que_da_nomes_e_a_lagrangiana_21dez` (campos completos na listagem de `consultar "AFronteira"`)
13. `kernel.traducao_cook_levin.a_inclinacao_do_nome_20nov` (idem)

Apenas por título/veredito em listagens (não abertas): `kernel.vao_beta_v418_15dez`, `kernel.verbo_relogio_v418_15dez`.
Não registrei nada no Mapa (instrução: só um arquivo de saída).
