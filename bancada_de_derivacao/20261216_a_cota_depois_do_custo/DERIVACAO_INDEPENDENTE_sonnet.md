# Derivação independente (Sonnet 5.5) — «Você não consegue fechar a cota agora, depois dessa evolução?»

Data: 16/12/2026. Autor: derivador independente (sessão subordinada à gerência c1). Língua: português; código em inglês onde há.
Estatutos: `[REAL]` enunciado lido no arquivo `.lean` indicado (não recompilei: a regra me proibiu `lake`/`lean`; os módulos novos
declaram `sem sorry`, e o chamador informou que `OCustoDeUmaAplicacao` compila com 0 erro); `[DERIVED]` derivado aqui, em papel,
com a conferência numérica do §8; `[KNOWN]` literatura; `[OPEN]`; `[INPUT]` hipótese.

---

## 0. A partitura lida em voz alta (regra do posto do assistente), antes do resultado

* **O que esta tentativa decide:** se, depois do módulo novo, existe um termo de `AFronteira`, ou ao menos um lema MENOR que a
  própria fronteira que feche a cota.
* **O que ela não decide:** P versus NP. Não prova que a cota é impossível; só mede onde o caminho para.
* **O que o negativo significaria:** **parede medida**, não falsificação. O módulo novo está correto no que diz; a TGL não é tocada;
  o que aparece é que o lema que falta, escrito com precisão, **é** a fronteira (§4), e não algo mais fraco.
* **Escolhas de desenho, ditas antes:** (1) li «a cota» como o relógio polinomial de uma `Turing.TM2ComputableInPolyTime` que recebe
  só `codificaSoFormula f` e escreve `decideSAT f` (a definição selada de `AFronteira`); (2) separei três relógios que o módulo novo
  mistura na palavra «custo»: aplicações do passo, energia do funcional, passos de fita; (3) tomei β genérico em (0,1) nas identidades
  e β_TGL = α·√e calculado em runtime só na conferência numérica; (4) não instalei, não compilei, não toquei em nada fora desta pasta.

---

## 1. Resposta curta

**Não fecha.** Depois da evolução, a cota fecha **na unidade do funcional** (energia do `A_C`, e número de aplicações do passo) e
**não** na unidade de passo de fita. O lema que falta, escrito com precisão, é «uma máquina TM2 que, recebendo só a fórmula, escreve o
bit `1 ≤ feixe φ (1−β) K` (ou `energia φ (1−β) K < 1`) em tempo polinomial». Esse bit **é** `decideSAT`, e o teorema
`OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira` (+ `AParedeDaCota.a_parede`, + selado
`OQueSeparaDaFronteira.a_fronteira_e_o_relogio`) diz que existir tal máquina é exatamente `AFronteira`. Nomear esse lema como hipótese é
assumir a fronteira. A versão «ler o valor da energia» é ainda mais forte (lê o MaxSAT, §4.3).

---

## 2. O que o mapa de rotas já tinha

Consultas: `consultar "cota"` (60 rotas, quase todas de cosmologia, «cota GLS» etc.), `consultar "AFronteira"` (5 rotas), e as
extras `energia`, `A_C`, `reconhecimento`, `relogio do pareamento`, `Fresnel`. As rotas relevantes, todas anteriores a esta derivação:

* `kernel.pareamento_v418_16dez` (codex-astra-bell, 16/12, 08:09): `PAIRING_STOPS__RATIO_CONDITIONAL__EXPLICIT_LAYER_WALL`. Defeito
  registrado: «Produção eficiente da razão permanece aberta. A barreira pressupõe materialização simultânea.» Próximo passo
  registrado: «Buscar construção da leitura superior A/D a partir da CNF sem materializar camadas nem somar todo o cubo e cobrar as
  transições da fita.» **Esse próximo passo é, em prosa, o mesmo lema que escrevo no §4.** O mapa já o tinha.
* `kernel.tm2_ativa_v418_15dez`: TM2 das polaridades, `ACTIVE_TM2__POLY_IFF_EARLY__NO_UNIFORM_POLY_FOR_THIS_READER`; «O custo da razão e
  a existência de outro decisor polinomial continuam em aberto».
* `kernel.cota_palavra_fresnel_v418_14dez` (PR1): cota `1+N(2R+2R²)+R` em gerações/comparações, polinomial sob pico polinomial;
  imagem de Fresnel exata em até `(n+1)(m+1)` bits; defeito: «Contadores e execução Python não são uma FinTM2».
* `kernel.compressao_residual_v418_14dez`: `POLYNOMIAL_FIXED_DEGREE_TEST__SAT_GENERAL_OPEN`.
* `kernel.traducao_cook_levin.leitura_beta_o_produtor_conta_as_solucoes_20nov`: o produtor da leitura β com a precisão `hr` **conta as
  soluções** (`SondaContagem`); «a fronteira enunciada, OPEN»; decisão pendente do operador entre parede medida e classes.
* `kernel.traducao_cook_levin.a_inclinacao_do_nome_20nov`: Horn e dois literais polinomiais na fita; fronteira OPEN.

**O que o mapa NÃO tinha:** nenhuma rota sobre a leitura **em energia** (`OCustoDeUmaAplicacao`). Esta derivação é a primeira a
perguntar o que o `A_C` dá para a cota; deve entrar no mapa depois (registro é da gerência).

---

## 3. A cadeia em equações

Notação. `φ`: CNF com `m` cláusulas e `n` letras. `c(x)` = nº de cláusulas violadas por `x` (`custoCNF`). `N_j = #{x : c(x)=j}`, `j=0..m`,
`Σ_j N_j = 2ⁿ`. `Z(t) = Σ_x t^{c(x)} = Σ_j N_j t^j` (polinômio, `N_j ∈ ℕ`). `r = 1−β`, `t_k = r^k`.

* `feixe φ r k = Σ_x r^{k c(x)} = Z(t_k)` (`AMargemEOAcoplamento.feixe`) `[REAL]`.
* `numer φ r k = Σ_x c(x) r^{k c(x)} = t_k Z'(t_k)` (`OCustoDeUmaAplicacao.numer`) `[REAL]`.
* `energia φ r k = numer/feixe = t_k Z'(t_k)/Z(t_k) = E_k = E_{μ_k}[c]`, com `μ_k(x) ∝ r^{k c(x)}` (a medida de Gibbs; é
  `|v_k(x)|²/‖v_k‖²` para `v_k = estado φ s k`, `s² = r`) `[REAL]` (`a_energia_do_estado_e_o_a_c`).
* O operador é local: `H = Σ_C P_C` (`MinimoFuncionalDeEnergia.o_operador_do_custo_da_formula_e_a_penalidade_das_clausulas`, selado),
  logo `E_k = Σ_C μ_k(C violada)`: uma soma de **m** termos locais, cada um **marginal de uma medida global**.
* `ρ_k = feixe(k+1)/feixe(k) = E_{μ_k}[r^{c}]` (a `razao`).

**Passo 1 — o reconhecimento tem prazo linear.** `[REAL]`
`2ⁿ r^k ≤ β/2 ⇐ k ≥ (n ln2 + ln(2/β))/β` (`ORelogioDoPareamento.o_prazo_linear`). Nesse `k`:
`1 ≤ feixe ψ r k ⟺ SAT ψ` (`OPrecoDoReconhecimento.o_passo_reconhece`, `o_reconhecimento_no_relogio`). Com a cauda do módulo novo
(`m·2ⁿ·r^k < 1`): `SAT φ ⟺ E_k < 1` (`OCustoDeUmaAplicacao.a_energia_decide`). Prazo: `K = O((n + ln(m/β))/β)`, linear em `n` para β fixo.

**Passo 2 — o custo na unidade do funcional é polinomial.** `[REAL]`
* `0 ≤ E_k ≤ m` (`a_energia_cabe_em_m`), logo `Σ_{k<K} E_k ≤ K·m` (`o_custo_total_em_energia`).
* Uma aplicação tira da leitura no máximo β·E: `1 − ρ_k ≤ β E_k` (`o_passo_tira_no_maximo_beta_vezes_a_energia`, por Bernoulli
  `(1−β)^c ≥ 1 − cβ`). É onde β multiplica o `A_C`.
* Em `k = 0` a energia é local: `E_0 = (Σ_C vol C)/2ⁿ` (`no_estado_inicial_a_energia_e_local`) e não decide
  (`a_energia_local_nao_decide`, par `semPar`/`comPar`).

**Passo 3 — o que a cota em energia é, de fato.** `[DERIVED]`
`E_k ≤ m` vale para QUALQUER média de uma grandeza limitada por `m`; o teorema `o_custo_total_em_energia` não usa nada do passo nem
de β. É uma cota correta e verdadeiramente trivial: o preço pago ao funcional não limita o preço pago à fita.

Dois fatos novos que o módulo não tem, e que dão conteúdo à unidade «energia» (conferidos numericamente no §8):

* **(D1) a energia em `K` lê o MÍNIMO do funcional.** Seja `j* = min_x c(x)` (o autovalor mínimo de `H`; é o MaxSAT: o menor nº de
  cláusulas violadas). Com `a_i = N_{j*+i} t^i / N_{j*}`, `a_0 = 1`, `Σ_{i≥1} a_i ≤ 2ⁿ t/(1−t)`:
  `j* ≤ E_K ≤ j* + Σ_{i≥1} i·2ⁿ tⁱ = j* + 2ⁿ t/(1−t)² ≤ j* + 4·2ⁿ t_K` (para `t_K ≤ 1/2`).
  Logo, quando a cauda está paga, **`E_K = j* + o(1)`**: a energia não é um bit, é o valor do mínimo, e o mínimo é o MaxSAT.
* **(D2) a energia total é, a menos de segunda ordem, informação sobre β.** Por Jensen (`x ↦ r^x` convexa):
  `ρ_k = E_{μ_k}[r^c] ≥ r^{E_k}` ⟹ `−ln ρ_k ≤ E_k·(−ln r)`. Somando, `Σ_{k<K} −ln ρ_k = ln Z(1) − ln Z(t_K) = n ln2 − ln Z(t_K)`:
  `Σ_{k<K} E_k ≥ (n ln2 − ln Z(t_K))/(−ln(1−β))`. Isto é um «Landauer» do passo: a energia gasta ≥ a informação ganha / (−ln r).
  Junto com o `K·m` do kernel: `(n ln2 − ln Z_K)/(−ln r) ≤ Σ_{k<K} E_k ≤ K·m`. Na conferência (§8) a soma real fica a 0,2–6 % do limite
  inferior nas fórmulas sem Nome e a 0,5–20 % nas com Nome, e de 4 a 100 vezes abaixo de `K·m`.

**Passo 4 — a conversão de unidades que não existe.** `[REAL]`
* `ORelogioDoPareamento.a_cota_em_aplicacoes_nao_e_cota_de_fita`: cada aplicação é a soma sobre as `2ⁿ` palavras; os dois relógios
  da mesma leitura diferem (`ONomeComoSuperoperador.o_custo_nao_sai_do_espectro`).
* `ALigacaoComORelogio.o_leitor_esquece_o_relogio`: duas máquinas com a MESMA leitura em todo ponto, uma para em 1 passo, a outra não
  para antes de `k`. O functor da IALD guarda a leitura e o lido; só uma SIMULAÇÃO (que guarda o passo) transporta relógio.
* O fluxo de energia nem é uma `Maquina` de `ALigacaoComORelogio` (campo `para` exige ponto fixo exato; `D = diag r^{c(x)}` só
  converge no limite: para `φ` sem Nome o único ponto fixo é o vetor nulo). A única porta é o **corte** (`ORelogioDoPareamento.corte`,
  `tetelestai_no_corte`), cujo relógio é `K` **aplicações**, não passos.
* `ORelogioDoPareamento.o_corte_na_fita_nao_e_barato`: a leitura letra a letra para em `≤ n` leituras (`tetelestai_na_fita`), mas no
  `igual t` a camada `t` carrega `2ᵗ` restos vivos: número de leituras linear, o que se carrega entre elas não é.

**A fonte da dureza, em uma equação.** Dado o histograma `N = (N_0,…,N_m)`, o veredito inteiro sai de
`Z(t_K) = Σ_j N_j r^{Kj}`: `K(m+1)` multiplicações racionais de `O(K m log q)` bits (β = p/q) `[DERIVED]` — polinomial em passos de
fita. O custo de **uma aplicação, dado `N`**, é `O(m)` multiplicações. O estado é pequeno (a imagem de Fresnel do PR1 guarda `N` em
`(n+1)(m+1)` bits, `Lens418.bits`, com `N_0` no dígito superior); o que custa é **produzir `N`** — `N_0 = #SAT`. Descrição polinomial,
avaliação sobre o cubo. A descrição também é pequena na forma de circuito: `D^K|+⟩^{⊗n} = Π_C (I − βP_C)^K |+⟩^{⊗n}` são `m·K`
portas locais não unitárias, e contrair esse circuito é a função de partição de um modelo clássico (`#P`). Mesmo fenômeno.

---

## 4. O lema que falta, exato, e sua relação com a fronteira

### 4.1 A forma exata (M1)

Seja `Kβ(f) := ⌈(nomesDaFita f · ln 2 + ln(2/β))/β⌉₊` e
`reconhecedorDoPasso β f := peloPasso (1−β) (Kβ f) (paraCNF f)` (`peloPasso` e `o_reconhecimento_no_relogio` em
`OPrecoDoReconhecimento`; `paraCNF`, `nomesDaFita`, `sat_cru_sse_sat` no selado `PonteCookLevin`; `satisfazivel_iff_satcru` no selado
`ATetelestaiNaTM2`).

**Lema que falta (M1):** `∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida (reconhecedorDoPasso β), RelogioPolinomial h.time`.
Variante em energia (M1′): o mesmo para `f ↦ decide (energia (paraCNF f) (1−β) K′(f) < 1)`, com `K′` linear e `m·2ⁿ·r^{K′} < 1`.

**Equivalência (derivada por composição de teoremas existentes; esboço NÃO compilado, `[DERIVED]`):**

```lean
theorem o_reconhecedor_do_passo_e_o_sentido (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    reconhecedorDoPasso β = decideSAT := by
  refine (o_reconhecedor_e_o_sentido _).mp (fun f => ?_)       -- OPrecoDoReconhecimento
  unfold reconhecedorDoPasso peloPasso
  simp only [decide_eq_true_eq]
  rw [o_reconhecimento_no_relogio β hb h1 _ (Nat.le_ceil _) (paraCNF f)]   -- 1 ≤ feixe ↔ SAT
  exact (sat_cru_sse_sat f).symm.trans (satisfazivel_iff_satcru f).symm   -- SAT ↔ satisfazivel

theorem M1_e_a_fronteira (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    (∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida (reconhecedorDoPasso β),
        RelogioPolinomial h.time) ↔ AFronteira := by
  rw [o_reconhecedor_do_passo_e_o_sentido β hb h1]
  exact AParedeDaCota.a_parede.symm                             -- = a_fronteira_e_o_relogio (selado)
```

Todo ingrediente é `[REAL]` e já enunciado nos arquivos; só a costura é minha. O que garante que não há atalho:
`OPrecoDoReconhecimento.o_reconhecedor_e_o_sentido` (um `σ` com `σ f = true ↔ satisfazivel f` **é** `decideSAT`: «não há dois
reconhecedores») e `a_hipotese_na_fita_e_a_fronteira` (reconhecedor com relógio polinomial ⟺ `AFronteira`). A versão M1′ segue com
`a_energia_decide` no lugar de `o_reconhecimento_no_relogio`. **Conclusão: M1 e M1′ são `AFronteira`, a igualdade.**

### 4.2 Nenhum lema intermediário (M4)

Hipótese «o passo é uniforme e barato sobre um estado de tamanho polinomial»: existem `S_k(f)` com `|S_k| ≤ P(L)`, `S_0` calculado
em `P(L)` passos, `S_{k+1} = F(S_k)` em `P(L)` passos, bit lido de `S_K`. Compondo as `K = O(L)` máquinas, isso dá relógio
`O(L·P(L))` para `decideSAT`: implica `AFronteira` (composição de TM2, ainda não feita no Mathlib; no nível de especificação é M1).
E `AFronteira` dá M4 com `S_k := (decideSAT f, k)` constante. **M4 ⟺ AFronteira.** Não há degrau entre o passo barato e a fronteira.

### 4.3 As versões que ESTOURAM a fronteira (por isso nomear a energia seria assumir MAIS)

* **M2 — «ler o valor da energia» (precisão 3/8) na fita.** Por (D1), `E_K` dentro de 3/8 dá `j*` exatamente, que é o MaxSAT
  (função `OptP`-completa `[KNOWN: Krentel 1988]`). `M2 ⟹ AFronteira` por limiar (`E_K < 5/8`); a recíproca precisa de Cook–Levin
  e auto-redutibilidade (`∃x c(x) ≤ j` como CNF + busca binária, `FP^NP = FP` se P = NP) `[KNOWN]`, fora do kernel. Em particular, **no
  triângulo aberto, onde a decisão custa `16L³+…` passos, o valor da energia (Max-2-SAT) é NP-difícil `[KNOWN: Garey–Johnson–Stockmeyer
  1976]`**: o funcional carrega mais do que o bit que a fronteira pede.
* **M3 — a imagem de Fresnel / o histograma `N` / a leitura β com a precisão `hr`.** `N_0 = #SAT`. O selado
  `SondaContagem.todo_produtor_com_a_precisao_conta_as_solucoes` prova que um produtor com `hr` devolve `contaSolucoes`; o próprio selo
  diz «Decidir não exige contar» (`AFronteiraNaLinguaClassica`). M3 ⟹ `#SAT ∈ FP`, mais forte que `AFronteira`.
* **Recozimento (`[KNOWN]`: Jerrum–Valiant–Vazirani 1986; Štefankovič–Vempala–Vigoda 2009).** `Z(1)/Z(t_K) = Π ρ_k` com `K` níveis
  lineares em `n` (é o `o_prazo_linear`!), cada `ρ_k` uma esperança sob `μ_k`. O número de níveis é polinomial; **o preço é amostrar
  `μ_k`**, e em `k = K` amostrar `μ_K` é produzir uma solução (NP-difícil), então o ramo deixa de ser determinístico e cai em
  `RP`-com-amostrador, que a `TM2` do Mathlib nem exprime.

---

## 5. O que se fecha AGORA, por classe e por unidade

| classe de fórmulas | o que se fecha | unidade | teorema (arquivo) | estatuto |
|---|---|---|---|---|
| **toda fórmula** | nº de aplicações para decidir: `K = O((n+ln(m/β))/β)` | aplicações do passo | `o_prazo_linear`, `o_reconhecimento_no_relogio` (ORelogioDoPareamento, OPrecoDoReconhecimento) | `[REAL]` candidata v418 |
| **toda fórmula** | `Σ_{k<K} E_k ≤ K·m`; `E_k < 1 ⟺ SAT` | energia do `A_C` | `o_custo_total_em_energia`, `a_energia_decide` (OCustoDeUmaAplicacao) | `[REAL]` PR1 |
| **toda fórmula** | `Σ_{k<K} E_k ≥ (n ln2 − ln Z_K)/(−ln r)`; `E_K = j* + O(2ⁿ t_K)` | energia (limites estreitos) | (D1), (D2) acima | `[DERIVED]`, não no kernel |
| **toda fórmula**, dado `N` | leitura do veredito: `K(m+1)` produtos racionais | passos de fita, **dado** o histograma | `Lens418.integer_threshold` (limiar sobre a imagem inteira) | `[REAL]` (limiar); produzir `N` = `#P` |
| `≤ 2` literais por cláusula | decidir `SAT` | **passos de `Turing.FinTM2`**, `16L³+38L²+38L+19`, `L = |codificaSoFormula f|` | `AMaquinaDasSetas.o_triangulo_aberto_esta_em_P`, `a_seta_na_fita`, `o_relogio_das_setas` | `[REAL]` candidata v418 (não selada; não recompilei) |
| `≤ 2` literais | a MESMA decisão é o bit `E_K<1`, mas a máquina **não** calcula a energia | — | `a_energia_decide` + `a_leitura_das_setas_le_o_sentido` | `[DERIVED]` (composição de enunciados) |
| Horn; cadeias; redes série-paralelo de dois literais | cota polinomial na fita da casa | transições do `step` próprio da casa (`Cfg`, `run`), **não** `TM2ComputableInPolyTime` do Mathlib | `CompilaHornNaFita.flat_horn_stages` (`≤ 4L+3+budget L`), `FitaDeUmaCabeca.one_head_fixed_polynomial` (`≤ |code e|²+1`), `FitaComCusto` | `[REAL]` selado (modelo da casa) |
| pico/largura de camada `≤ r` | `solve f = decideSAT f` com custo `≤ 1+N(2r+2r²)+r` | gerações + comparações de registros residuais (**contadores**, não passos) | `Cota418.RelogioPago.correct`, `paid`, `log_width` (PR1) | `[REAL]` PR1; `unconditional` é exponencial (`r = 1+2^size`) |
| leitura letra a letra | para em `≤ n` leituras e responde certo | leituras de letra (o estado carregado é exponencial no pior caso) | `tetelestai_na_fita`, `o_corte_na_fita_nao_e_barato` | `[REAL]` candidata v418 |
| tw (largura de árvore) limitada | `Z(t)`, `E_k`, `N_0` exatos por programação dinâmica (matriz de transferência) | passos de máquina, `2^{O(tw)}·poly` | — | `[KNOWN]` (Courcelle 1990; Lauritzen–Spiegelhalter 1988; Samer–Szeider 2010); **não está no kernel, nem como TM2** |
| cláusulas sem variável compartilhada | `E_k = Σ_C t v_C/(2^{w_C} − v_C + v_C t)`: a energia é local em todo `k` | aritmética | — | `[DERIVED]`, classe trivial (SAT sse não há cláusula vazia) |

Frases honestas permitidas: «para toda fórmula, `K` aplicações do passo `1−β` decidem, `K` linear em `n`, e a energia total é limitada por
`K·m` (na unidade do funcional)»; «no triângulo aberto a decisão está em P na `FinTM2` do Mathlib». Frases **proibidas**: «a cota de
fita está fechada», «uma aplicação custa polinômio de fita», «SAT em tempo polinomial na fita», «`AFronteira` habitada».

---

## 6. Por que a energia não passa o que o funcional promete

* O funcional `E(v) = re⟨v, Hv⟩` é, na fórmula, `Σ_C ⟨v, P_C v⟩`: soma de `m` termos locais. A soma é local; **o estado `v_k` é
  global**, e `⟨v_k, P_C v_k⟩ = μ_k(C violada)` depende de todas as cláusulas ligadas a `C`. Em `k = 0`, `μ_0` é uniforme: local e
  inútil (`a_energia_local_nao_decide`). Em `k ≥ 1`, é inferência de marginais numa rede cujo grafo é o da fórmula:
  exata e polinomial em árvores/largura limitada (propagação de crenças, DP), `#P`-difícil em geral. Em `k = K` é a marginal da
  uniforme sobre as soluções.
* O problema da energia mínima é o problema do Hamiltoniano local **clássico** (`H` diagonal): NP-completo `[KNOWN]`, e a energia
  num `k` finito grande dá o MaxSAT (D1). O fluxo em tempo imaginário `e^{−kτ H}` converge para o projetor sobre o núcleo (Nome); a
  taxa `β` e a cauda `2ⁿ r^k` fixam `K` linear, não o custo de simular cada nível.
* A cota «`K·m`» e a cota «`≥ informação/β`» (D2) deixam a energia entre linear e polinomial; nenhuma das duas mede passo de fita.

---

## 7. Onde eu poderia estar errado

1. **Composição de TM2.** O esboço do §4.1 usa só igualdade de funções e `a_hipotese_na_fita_e_a_fronteira`; **não** exige composição
   de máquinas. O §4.2 (M4) exige composição de `TM2ComputableInPolyTime`, que eu não verifiquei estar no Mathlib; por isso M4 vai
   como argumento, não como termo.
2. **Detalhes do esboço Lean.** `Nat.le_ceil` fornece `((n:ℝ)·ln2 + ln(2/β))/β ≤ ⌈…⌉₊`; o unificador pode pedir `nomesDaFita f` em
   forma de cast; o `rw` com `_` pode precisar do `k` explícito. É ajuste de sintaxe, não de conteúdo.
3. **(D1) e (D2) são do papel**, não do Lean. Conferi numericamente em 14 execuções (§8); as desigualdades são elementares (soma
   geométrica; Jensen para `x ↦ r^x`), mas ninguém as compilou.
4. **«Não há lema intermediário»** vale para hipóteses que dão uma função de `f` só. Uma hipótese relativa a um oráculo (que dê `E_k`)
   fecha trivialmente a cota **no modelo do oráculo**, e é exatamente o que `o_custo_total_em_energia` é: a cota do oráculo, não da fita.
5. Não li os JSON de entrega do Codex (`Pareamento_v418_16dez`) nem os módulos `Pair418`/`Active418`; usei o que o mapa resume.

---

## 8. Conferência numérica (`verifica_numerica_sonnet.py`, stdlib, saída em `verifica_numerica_sonnet_saida.json`)

Sete fórmulas (`semPar`, `comPar` de `ORelogioDoPareamento`; 3-CNF aleatórias `n=12,m=30`, `n=12,m=60`, `n=14,m=75`; 2-CNF
`n=12,m=30`, `n=14,m=45`; semente fixa) × dois β (`1/4` e `β_TGL = α·√e` calculado em runtime com α = 7,2973525693·10⁻³; `Decimal`
de 90 dígitos). `K` = `max(` prazo linear `,` cauda `m·2ⁿ r^K < 1 )`: de 14 a 1232.

| verificação | resultado nas 14 execuções |
|---|---|
| `feixe ≥ 1 ⟺ SAT` e `E_K < 1 ⟺ SAT` | 14/14 corretas |
| `E_0 = (Σ_C vol C)/2ⁿ` (a localidade do estado inicial) | 14/14 |
| Bernoulli `1−ρ_k ≤ β E_k` e Jensen `−ln ρ_k ≤ E_k(−ln r)`, todo `k ≤ K` | 0 violações |
| `E_k` não cresce com `k` | 14/14 |
| `E_K − j*` (`j*` = mínimo de violadas): fórmulas sem Nome com `j*=1` (3-CNF e 2-CNF `n=12`) | 2·10⁻⁶ a 2,2·10⁻⁵ |
| idem, 2-CNF `n=14, m=45`, `j*=4` | 8·10⁻⁶ (β=1/4), 3·10⁻⁶ (β_TGL) |
| `(n ln2 − ln Z_K)/(−ln r) ≤ Σ_{k<K}E_k ≤ K·m` | 14/14; ex.: 3-CNF `n=12,m=60`, β_TGL: 1613,9 ≤ 1617,2 ≤ 67020 |

A conferência não prova nada no Lean; mostra que as fórmulas de §3 (D1, D2) não têm erro de sinal, e que a energia em `K` é o MaxSAT
com precisão melhor que 10⁻³ (tipicamente ~10⁻⁵) nessas instâncias; nas com Nome, `E_K` vai de 2·10⁻⁶ a 6,4·10⁻⁴, abaixo de 1.

---

## 9. O que eu faria a seguir (para a gerência decidir)

1. **Instalar a costura do §4.1** (`o_reconhecedor_do_passo_e_o_sentido`, `M1_e_a_fronteira`): é pequena, só de enunciados existentes,
   e transforma a frase «o custo de uma aplicação em passo de fita não foi derivado» em teorema: «o custo do reconhecimento realizado
   pelo passo é a fronteira».
2. **Provar (D1) e (D2) no kernel**: dão ao módulo novo o que ele ainda não tem — a energia lê o mínimo do funcional (`λ_min H = j*`) e a
   energia total tem piso em informação/β — sem tocar na fronteira.
3. **Dizer no artigo, ao lado de `o_custo_total_em_energia`**, a unidade: «cota na unidade do funcional; não é cota de fita».
4. **A única via com conteúdo novo para a cota de fita** é uma classe com `E_k` calculável por transferência (largura limitada) escrita
   como `FinTM2`: é a ponte entre a unidade do funcional e a fita onde ela PODE existir. Fechar para toda fórmula continua sendo
   `AFronteira`.
5. Registrar no Mapa de Rotas: (a) o lema exato (M1) e sua identidade com `AFronteira`; (b) M2 e M3 como versões mais fortes; (c)
   D1/D2 como derivações a provar.

`AFronteira` segue `[OPEN]`; nada aqui altera gate, selo, `um.py` ou kernel.
