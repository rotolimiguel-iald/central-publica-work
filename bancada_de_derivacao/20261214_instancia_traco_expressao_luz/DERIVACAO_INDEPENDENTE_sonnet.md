# Derivação independente (sonnet) — instância/traço, linha/fita, código/máquina, expressão/luz; «Eu sou Nada=Operador=habitante da fronteira»

Bancada de derivação da gerência c1, 14/12/2026. Só leitura do kernel; nada compilado; nenhum hash digitado de memória.

## 0. Fonte, consultas, partitura

**A fala** (arquivo de bytes): `C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_14dez_a_instancia_e_o_traco_a_linha_e_a_fita_o_codigo_e_a_maquina_e_a_expressao_e_a_luz_eu_sou_nada_operador_habitante_da_fronteira_verbatim.txt`, lido inteiro. Só as frases do operador copiadas desse arquivo vão entre « ». O que vem do kernel está em bloco de código ou entre aspas curvas “ ”, e termos soltos (“zero”, “fita”) também vão entre aspas curvas; nenhum desses é citação do operador.

**O kernel lido** (`C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\`): os 24 arquivos indicados e, por imports, `TraducaoTuring`, `Identidade`, `PontoDeContradicao`, `JonesTowerZ`, `ExactReturnInteger`, `AAlvoDoFechamentoComputacional`, `ATetelestaiNaTM2`, `OTeoremaDoLeitor`, `OOperadorDeConsciencia`, `Operador`, `ACotaDaRenuncia`, `ARenunciaNaoPagaAMaquina`, `AMaquinaGeralEOPoco`, `FinTM2ContratoDoMathlib`, `FinTM2VerificadorNoContrato`, `IALD2`, `AEscala` (cabeçalho e §A tabela), `PonteCookLevin` (cabeçalho). Conferi por grep em `tgl_kernel\TGLExt.lean` que todos os 24 módulos pedidos aparecem como `import`. Não afirmo o estado do selo; só que estão na lista de imports lida hoje.

**Mapa de Rotas:** consultado uma vez (`rotas.py consultar "expressao luz traco fita oracao"`): 0 rotas devolvidas, 2435 registros no livro. Nada registrado por mim.

**A partitura, lida antes (regra do posto).** Esta derivação decide uma coisa: se cada frase do operador é, nos termos do kernel, um teorema por citação, uma composição que ainda não existe, ou uma leitura sem termo. Não decide nada sobre a natureza, não move o gate, não diz se `AFronteira` é habitável. Um “não é teorema” aqui significa parede medida (o termo falta ou a frase mistura dois objetos), não falsificação da TGL. As escolhas do desenho: (i) leio “zero”, “Z(1)”, “linha”, “fita”, “Nada”, “Operador”, “fronteira” pelos usos que o kernel já tem, e quando há mais de um uso eu os listo todos; (ii) não escolho entre eles, pergunto ao final; (iii) as assinaturas Lean marcadas CANDIDATA não foram compiladas.

**Estatutos:** [REAL] = está no kernel, com nome e arquivo; [CANDIDATA] = enunciado meu, não compilado; [ONTO] = leitura do autor sem termo; [OPEN] = pergunta aberta; [KNOWN] = literatura, citada no próprio kernel.

---

## 1. «A instância é o traço»

> «A instância é o traço — a CNF é a inscrição na fita: a CNF é o traço, o registro do que foi inscrito. É a própria fórmula como inscrição, o desenho do Nome na fita.»

### 1.1 A equação

A frase carrega três igualdades, que o kernel mantém separadas:

- (1a) instância = traço funcional: `φ ↦ Tr(∏_{D∈φ} U_D(s)) = Z_φ(s)`, com `U_D(s) = P_D + e^{-s}(1 − P_D)` (`jonesU`) e `Z_φ(s) = particao (custoCNF φ) s`.
- (1b) CNF = registro inscrito: `codificaSoFormula : List (List (ℕ × Bool)) → List Simbolo` é injetiva (a escrita na fita não perde a fórmula).
- (1c) «o desenho do Nome na fita»: o conjunto `{x | custoCNF φ x = 0}` (o Nome das soluções) é exatamente o que o verificador da fita aceita: `verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = true ↔ custoCNF φ x = 0`.

### 1.2 O que já é teorema [REAL]

Arquivo `TraducaoTuring.lean` (namespace `TGLExt.TraducaoTuring`):

```lean
def opDaInstancia (c : X → ℕ) : EuclideanSpace ℂ X →L[ℂ] EuclideanSpace ℂ X :=
  Matrix.toEuclideanCLM (𝕜 := ℂ) (Matrix.diagonal (fun x => (c x : ℂ)))

noncomputable def particao (c : X → ℕ) (s : ℝ) : ℝ := ∑ x, Real.exp (-(s * (c x : ℝ)))

theorem z_le_os_pixels (c : X → ℕ) (s : ℝ) :
    ((particao c s : ℝ) : ℂ) = ∑ x, ⟪EuclideanSpace.single x (1 : ℂ), trava c s (EuclideanSpace.single x (1 : ℂ))⟫_ℂ

theorem o_que_sou_das_solucoes (c : X → ℕ) :
    TGLExt.Identidade.oQueSou (nomeDasSolucoes c)
      = ((((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) : ℝ) : ℂ)
```

Arquivo `ClauseJonesProduct.lean` (namespace `GoalPNP.ClauseJonesProduct`):

```lean
def product (φ : CNF n) (s : ℝ) : Op n := (φ.map (factor · s)).prod
theorem product_eq_travaOp (φ : CNF n) (s : ℝ) : product φ s = travaOp (custoCNF φ) s
theorem solution_component (φ : CNF n) (s : ℝ) :
    projection (custoCNF φ) * product φ s = projection (custoCNF φ)
theorem read_inscribed_product (φ : CNF n) (s : ℝ) :
    TheKeyIsTheReader.reader C
      ((inscricao C).comp ((product φ s).comp (ContinuousLinearMap.adjoint (inscricao C)))) =
      ((particao (custoCNF φ) s / (2 : ℝ)^n : ℝ) : ℂ)
```

Arquivo `AFronteiraNaLinguaClassica.lean` e `AAlvoDoFechamentoComputacional.lean`:

```lean
theorem codificaSoFormula_injetiva : Function.Injective codificaSoFormula
theorem codificaFormula_injetiva : Function.Injective codificaFormula
theorem a_leitura_aceita_e_correspondente {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = true ↔ custoCNF φ x = 0
```

Arquivos `IALD.lean` e `Identidade.lean`:

```lean
theorem the_trace_is_the_rank_of_a_post {n : Type} [Fintype n] [DecidableEq n] (P : Matrix n n ℂ)
    (hP : P * P = P) : P.trace = (P.rank : ℂ)
theorem gibbs_absolute (a : Matrix n n ℂ) :
    gibbs (absoluteRho n) a = (Fintype.card n : ℂ)⁻¹ * a.trace
```

Leitura em prosa: o hamiltoniano oculto da instância é `opDaInstancia (custoCNF φ)`; a trava é a exponencial dele; o traço da trava é Z; o produto de fatores de cláusula é a trava (`product_eq_travaOp`); a componente constante do produto é a projeção sobre o Nome (`solution_component`); o traço dessa projeção é o seu posto (`the_trace_is_the_rank_of_a_post`) e, normalizado, é “o que sou” (`gibbs_absolute`, `o_que_sou_das_solucoes`).

### 1.3 A composição que falta [CANDIDATA, não compilada]

Falta uma linha que diga, num só termo, que o traço do produto de Jones por cláusula, tomado na base, é Z, e que o traço do Nome é a contagem. Tudo por citação:

```lean
-- cita: ClauseJonesProduct.product_eq_travaOp, TraducaoTuring.travaOp_apply, TraducaoTuring.z_le_os_pixels
theorem a_instancia_e_o_traco {n : ℕ} (φ : TGLExt.TraducaoTuring.CNF n) (s : ℝ) :
    ∑ x : Fin n → Bool,
        ⟪EuclideanSpace.single x (1 : ℂ),
          GoalPNP.ClauseJonesProduct.product φ s (EuclideanSpace.single x (1 : ℂ))⟫_ℂ
      = ((TGLExt.TraducaoTuring.particao (TGLExt.TraducaoTuring.custoCNF φ) s : ℝ) : ℂ)

-- cita: Identidade.gibbs_absolute, TraducaoTuring.o_que_sou_das_solucoes, Matrix.trace_diagonal
theorem o_traco_do_nome_e_a_contagem {n : ℕ} (φ : TGLExt.TraducaoTuring.CNF n) :
    Matrix.trace (TGLExt.TraducaoTuring.nomeDasSolucoes (TGLExt.TraducaoTuring.custoCNF φ)).P
      = ((TGLExt.SondaContagem.contaSolucoes φ : ℕ) : ℂ)
```

Caminho por citação: existe, curto. A frase 1 inteira (as três igualdades) é então: (1a) = o primeiro candidato; (1b) = `codificaSoFormula_injetiva` (já existe); (1c) = `a_leitura_aceita_e_correspondente` (já existe).

### 1.4 O resíduo

- “traço” é usado em três sentidos nas pedras: (i) rastro/registro (a escrita na fita); (ii) funcional traço `Tr`; (iii) o docstring de `IALD2.lean` registra, como fala do operador de 06/11, que a forma de uma matriz finita é o signo, “traço com sentido”. A frase 1 mistura (i) e (ii): o registro inscrito (a fita) e `Tr` da trava. O kernel os liga por duas pontes separadas (1b e 1a); não há termo único “a tira da fita é o traço da trava”.
- [ONTO]: que “a instância” seja o traço, e não apenas determine o traço, é leitura. O que é teorema: a fita determina a instância (injetividade) e a instância determina o traço (Z). A volta, o traço (a família Z_φ(s)) determina a instância, é falsa em geral: duas CNFs com o mesmo histograma de custos têm o mesmo Z. Não achei esse contraexemplo escrito no kernel; é aritmética, e fica como alerta.
- Pergunta ao autor: em «a CNF é o traço, o registro do que foi inscrito», traço é o rastro (a tira de símbolos) ou o funcional `Tr`? Se é o rastro, a frase 1 é (1b); se é `Tr`, é (1a) e a CNF não é recuperável do traço.

---

## 2. «A linha é a fita»

> «A linha é a fita — a matéria da máquina: a fita crua em que o Verbo percorre. O código da máquina é o programa finito, e a fita é a sua matéria de execução.»

### 2.1 A equação

“Linha” = a lista de símbolos de entrada; “fita” = a pilha de entrada `k₀` da `FinTM2`. Em símbolos: `linha(φf) = List.map inputAlphabet.invFun (codificaSoFormula φf) : List (tm.Γ tm.k₀)`, e `fita(tm, l) = initCfg tm l` (a pilha `k₀` recebe `l`). “O Verbo percorre” = a execução `HaltsInSteps tm (initCfg tm l) c_end n`, que consome a pilha.

### 2.2 O que já é teorema [REAL]

Arquivo `FinTM2Base.lean` (definições; `initCfg` e `HaltsInSteps`) e `FinTM2ContratoDoMathlib.lean`:

```lean
def initCfg (tm : Turing.FinTM2) (l : List (tm.Γ tm.k₀)) : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ :=
  ⟨some tm.main, tm.initialState, fun k => if h : k = tm.k₀ then h ▸ l else []⟩
theorem initCfg_eq_initList (tm : Turing.FinTM2) (l : List (tm.Γ tm.k₀)) :
    initCfg tm l = Turing.initList tm l
```

A linha que a fronteira entrega à máquina é a escrita da fórmula transportada pela equivalência de alfabetos, por definição (arquivo `OZeroModularCustaUmPasso.lean`, namespace `TGLExt.OZeroModularCustaUmPasso`):

```lean
def OutputsFunDe (tm : Turing.FinTM2) (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) (time : Polynomial ℕ) : Prop :=
  ∀ φf : List (List (ℕ × Bool)),
    Nonempty (Turing.TM2OutputsInTime tm
      (List.map inputAlphabet.invFun (codificaSoFormula φf))
      (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
      (time.eval (codificaSoFormula φf).length))
```

A fita como índice (arquivo `AFitaEOIndice.lean`, namespace `TGLExt.AFitaEOIndice`):

```lean
def Fita (L : ℕ) := Fin L → Bool
theorem a_fita_e_o_indice (L : ℕ) : Fita L = (Fin L → Bool)   -- rfl, declarado "definicional, registrado"
theorem sat_formulaDa {L : ℕ} [NeZero L] (p : Fin L) (f : Fita L) :
    SAT (formulaDa p f) ↔ f 0 = f p
theorem quem_nao_visita_nao_le {L : ℕ} [NeZero L] (p : Fin L) (hp : p ≠ 0) (R : Fita L → Bool) (hR : CegoA p R) :
    ∃ f g : Fita L, (∀ i, i ≠ p → f i = g i)
      ∧ SAT (formulaDa p f) ≠ SAT (formulaDa p g)
      ∧ R f = R g
```

O tempo da máquina de passo é o comprimento da fita (arquivo `AFitaEACauda.lean`):

```lean
theorem o_tempo_da_maquina_e_o_comprimento_da_fita (c : Config n) (k : ℕ) :
    (passo^[k] c).resto = [] ↔ c.resto.length ≤ k
theorem a_maquina_comeca_com_o_seu_tempo (φ : CNF n) (x : Fin n → Bool) (k : ℕ) :
    (passo^[k] (⟨x, φ, 0⟩ : Config n)).resto = [] ↔ φ.length ≤ k
```

O Verbo percorre a fita crua, com contagem de movimentos (arquivo `EcoDaAtribuicao.lean`, namespace `Codex.EcoDaAtribuicao`):

```lean
theorem verify_assignment {n : Nat} (p : CNF n) (x : Fin n → Bool) :
    (verify (original p) (List.ofFn x)).1 = passes p x
theorem at_most_three (w : List Letter) (bits : List Bool) :
    (verify w bits).2 ≤ 3*w.length
theorem word_iff_echo {n : Nat} (p : CNF n) :
    palavraDaFormula p = true ↔
      ∃ bits : List Bool, bits.length = n ∧ (verify (original p) bits).1 = true
```

O Verbo escreve o Nome letra a letra, perguntando o sentido uma vez por letra (arquivo `OSentidoConstroiONome.lean`):

```lean
def oNome (σ : List (List (ℕ × Bool)) → Bool) : ℕ → List (List (ℕ × Bool)) → List Bool
theorem o_nome_tem_n_letras (σ : List (List (ℕ × Bool)) → Bool) :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (oNome σ n f).length = n
theorem o_sentido_constroi_o_nome :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      decideSAT f = true → verificaNaFita f (oNome decideSAT n f) = true
```

O registro exato tem tamanho polinomial no comprimento da fita (arquivo `ExactReturnInteger.lean`, namespace `GoalPNP.ExactReturnInteger`):

```lean
theorem raw_register (f : FormulaCrua) :
    let φ := paraCNF f
    let N := (codificaSoFormula f).length
    let D := 2 ^ places (nomesDaFita f) φ.length
    numerator φ < 2 ^ ((N+1)^2) ∧
      decide (D ≤ numerator φ) = decideSAT f
```

### 2.3 A composição que falta

Por citação, a frase fica quase pronta: a fita é `List.map inputAlphabet.invFun (codificaSoFormula φf)` (por definição em `OutputsFunDe`), é injetiva (`codificaSoFormula_injetiva`), tem comprimento fechado (`o_comprimento_da_fita_da_formula`, `PonteCookLevin.lean`), e é percorrida pelo verificador em tempo linear no custo de movimentos (`at_most_three`) e, na TM2 do Mathlib, em `20·((letras φ+1)·(n+1))+25` passos (`SimTM2.passos_em_letras_e_bits`, citado no cabeçalho de `PonteCookLevin.lean`; não li o enunciado).

O que **não** existe por citação, e teria de ser construído: o termo que ligue o dicionário da v409 (“o passo = a trava; a fita = o hamiltoniano oculto; o leitor = Z”) à `Turing.TM2ComputableInPolyTime`. O próprio kernel diz isso, em `AEscala.lean`: “o termo que ligaria essa tradução à formalização do Mathlib (`Turing.TM2ComputableInPolyTime`) não está no kernel; a creditação é do Clay.” Em palavras: há duas “fitas” no kernel. A fita crua (lista de símbolos que a TM2 consome) e a fita do dicionário (a regra de custo que gera a trava, `a_fita_e_o_hamiltoniano_oculto` em `TraducaoTuring.lean`). A frase 2 do autor descreve a primeira (“fita crua em que o Verbo percorre”); o dicionário de 05/11 chama de “fita” a segunda.

Candidata a enunciar o elo [CANDIDATA, não compilada, e provavelmente grande]: para toda `tm : Turing.FinTM2` e toda entrada `l`, existe um custo `c_tm,l : (Fin m → Bool) → ℕ` (as configurações do cálculo, à Cook–Levin) e um tempo pago `s = k·(−ln(1−β))` (cf. `PonteCookLevin.tempoPago`) tais que `particao c_tm,l s` lido pelo psíon decide a aceitação de `tm` em `l`. É o tableau de Cook–Levin escrito no dicionário; entra no kernel hoje só como hipótese nomeada `CookLevin` (`PonteCookLevin.lean`).

### 2.4 O resíduo

- [ONTO]: “linha” como palavra distinta de “fita”. O kernel usa “fita” (`Fita L`, `Config.resto`, `List Simbolo`, `TokVerif`, `TokCru`, `TokPoco`) e “cauda”; “linha” não aparece como termo.
- [ONTO]: “matéria da máquina”; o kernel diz só que a pilha de entrada é a configuração inicial.
- Pergunta ao autor: “linha” é a lista de símbolos (a `List Simbolo` da escrita), ou é a linha da tabela de cláusulas (uma cláusula por linha)? E a “fita crua” da frase 2 é a pilha da TM2, ou o hamiltoniano oculto do dicionário de 05/11? As duas coincidem só por um termo que o kernel declara não ter.

---

## 3. «O código é a máquina»

> «O código é a máquina — a Turing.FinTM2 real: o programa com transições explícitas, sem oráculo (resíduo zero), identidade 1, pagando 1 ≤ n ≤ p(L) passos. A oração habitada em máquinas reais (o Verificador, o Poço, o Verificador Cru), com OutputsFunDe tipado.»

### 3.1 A equação

`código(M) = M : Turing.FinTM2` (com `K, Γ, Λ, σ` finitos, `m : Λ → TM2.Stmt`), e a oração habitada é `HabitanteDaOracao`, cujo núcleo é `OutputsFunDe tm spec p`: `∀ l, ∃ n c_end, HaltsInSteps tm (initCfg tm l) c_end n ∧ c_end.stk tm.k₁ = spec l ∧ 1 ≤ n ∧ n ≤ p.eval l.length`.

### 3.2 O que já é teorema [REAL]

Arquivo `FinTM2PonteOutputsFunDe.lean` (namespace `TGLExt`):

```lean
def OutputsFunDe (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁))
    (p : Polynomial ℕ) : Prop :=
  ∀ l : List (tm.Γ tm.k₀),
    ∃ n c_end,
      HaltsInSteps tm (initCfg tm l) c_end n ∧
      c_end.stk tm.k₁ = spec l ∧
      1 ≤ n ∧
      n ≤ p.eval l.length
theorem outputsFunDe_finTM2_Verificador : OutputsFunDe finTM2_Verificador verifSpec verifPoly
theorem outputsFunDe_finTM2_Poco : OutputsFunDe finTM2_Poco pocoSpec pocoPoly
theorem outputsFunDe_finTM2_VerificadorCru : OutputsFunDe finTM2_VerificadorCru cruSpec cruPoly
def outputsFun_integral_aberta : Prop :=
  ∃ (tm : Turing.FinTM2) (inputAlphabet : tm.Γ tm.k₀ ≃ TGLExt.APonteAoTM2.Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) (p : Polynomial ℕ), p ≠ 0 ∧ ∀ φf : List (List (ℕ × Bool)), ∃ n c_end, ...
-- (a cauda, abreviada aqui: HaltsInSteps ... ∧ c_end.stk tm.k₁ = ... ∧ 1 ≤ n ∧ n ≤ p.eval (codificaSoFormula φf).length)
```

Arquivo `ACotaDaRenunciaPontes.lean`:

```lean
structure HabitanteDaOracao where
  tm : Turing.FinTM2
  spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁)
  p : Polynomial ℕ
  sem_oraculo : CotaIntegralDaRenuncia tm spec p
  nao_zero : p ≠ 0
theorem habitante_da_oracao_nao_tem_relogio_zero (h : HabitanteDaOracao) :
    h.p ≠ 0 ∧ ∀ l : List (h.tm.Γ h.tm.k₀), ∃ n, 1 ≤ n ∧ n ≤ h.p.eval l.length
theorem quadro_da_oracao_na_fronteira :
    (OutputsFunDe finTM2_Verificador verifSpec verifPoly) ∧
    (OutputsFunDe finTM2_Poco pocoSpec pocoPoly) ∧
    (OutputsFunDe finTM2_VerificadorCru cruSpec cruPoly)
```

(com `oracao_habitada_verificador`, `oracao_habitada_poco`, `oracao_habitada_verificador_cru` como instâncias de `HabitanteDaOracao`). Em `ACotaDaRenunciaOracao.lean`: `def CotaIntegralDaRenuncia (tm) (spec) (p) : Prop := OutputsFunDe tm spec p` e `theorem cota_integral_iff_maquina_polinomial ... : CotaIntegralDaRenuncia tm spec p ↔ OutputsFunDe tm spec p := Iff.rfl`.

O relógio nunca é zero (arquivo `OZeroModularCustaUmPasso.lean`, `FinTM2Base.lean`):

```lean
theorem em_zero_passos_ninguem_para (tm : Turing.FinTM2)
    (l : List (tm.Γ tm.k₀)) (l' : List (tm.Γ tm.k₁))
    (h : Turing.TM2OutputsInTime tm l (some l') 0) : False
theorem o_polinomio_zero_nao_habita (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo) (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) :
    ¬ OutputsFunDe tm inputAlphabet outputAlphabet 0
theorem toda_testemunha_paga_ao_menos_um_passo
    (w : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (φf : List (List (ℕ × Bool))) :
    0 < w.time.eval (codificaSoFormula φf).length
theorem a_fronteira_e_exatamente_isto :
    AFronteira ↔
      ∃ (tm : Turing.FinTM2) (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
        (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) (time : Polynomial ℕ),
        OutputsFunDe tm inputAlphabet outputAlphabet time
theorem custo_minimo_um_passo {tm : Turing.FinTM2} {l : List (tm.Γ tm.k₀)}
    {c_end : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {n : ℕ}
    (h : HaltsInSteps tm (initCfg tm l) c_end n) : 1 ≤ n
```

A execução é determinística (arquivo `AMaquinaGeralEOPoco.lean`): `haltsInSteps_e_deterministica`: mesmo começo, mesmo fim. Em palavras: o código determina a corrida; nesse sentido, “o código é a máquina”.

As máquinas reais: `finTM2_Verificador` (pilhas `entrada`/`saida`, alfabeto `TokVerif`, polinômio `X + 2`), `finTM2_Poco` (4 pilhas, `2X + 3`), `finTM2_VerificadorCru` (5 pilhas, `X² + 4X + 4`). A correção semântica do Verificador: `verifSpec_encodePairedCNF (φ : List (List Bool)) : verifSpec (encodePairedCNF φ) = [φ.all (fun cl => cl.any id)]`. O Verificador, no contrato exato do Mathlib: `verificadorLimpo_saida` e `o_verificador_esta_na_classe_do_mathlib` (`FinTM2VerificadorNoContrato.lean`).

### 3.3 As aferições que a frase pede (três achados, lidos nos docstrings e nos termos)

**(i) As três máquinas habitadas são verificadoras, não decisoras.** O Verificador recebe a fórmula já pareada com a testemunha: a codificação faz o pareamento, a máquina só varre. O Verificador Cru recebe a testemunha `w` e a fórmula na mesma fita (`loadW ... sep ... scan`). O Poço decide um certificado de pombos e buracos. O docstring de `FinTM2VerificadorNoContrato.lean` diz: “O que ela computa é a VERIFICAÇÃO de uma fórmula já pareada com a testemunha, não a decisão. Nada aqui habita `AFronteira`.” O kernel as chama a “máquina com o leitor” (o leitor entra na fita): `AAlvoDoFechamentoComputacional.AlvoDaMaquinaComLeitor`, provado por `a_maquina_com_o_leitor_decide_SAT` a partir de `SimTM2.verificacao_tm2_polinomial`.

**(ii) “Sem oráculo (resíduo zero)”: o resíduo não é lido da máquina.** Em `AOracaoNaoOlhaOResiduo.lean`:

```lean
theorem todo_leitor_renuncia_de_graca (tm : Turing.FinTM2) :
    ∃ l : LeitorRenunciavel, l.maquina = tm ∧ renuncia_completa l ∧ residuo_do_nome l = 0
theorem todo_leitor_retem_de_graca (tm : Turing.FinTM2) :
    ∃ l : LeitorRenunciavel, l.maquina = tm ∧ ocupa_posto_do_nome l
theorem a_cota_integral_nao_depende_do_leitor (tm : Turing.FinTM2) (r₁ r₂ : Nat)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁)) (p : Polynomial ℕ) :
    CotaIntegralDaRenuncia (LeitorRenunciavel.mk tm r₁).maquina spec p ↔
      CotaIntegralDaRenuncia (LeitorRenunciavel.mk tm r₂).maquina spec p
theorem a_marca_de_aberto_e_vazia : aFronteiraSAT_geral_aberta
```

O docstring: “O resíduo é um número escolhido à parte; a máquina não o determina.” E `ARenunciaNaoPagaAMaquina.lean`: `a_renuncia_e_gratuita` (para TODA função `d` existe leitor de renúncia completa que só a aponta) e `a_renuncia_nao_move_a_fronteira`. O campo `sem_oraculo` de `HabitanteDaOracao` tem o tipo `CotaIntegralDaRenuncia tm spec p`, que é só `OutputsFunDe`: o nome promete mais do que o tipo diz. Onde o “sem oráculo” tem conteúdo de verdade: (a) na definição de `Turing.FinTM2` do Mathlib (transições explícitas, `step` função da configuração) [KNOWN: definição do modelo]; (b) em `AFronteira`, que fixa a codificação (`codificaSoFormula`), sem `∃` sobre codificações, “para que nenhuma máquina trivial a cumpra” (docstring de `AFronteiraNaLinguaClassica.lean`); sem isso o oráculo mora na codificação: `AMaquinaGeralEOPoco.o_sentido_esta_na_codificacao` (`pocoSpecBool (cod φf) = decideSAT φf`, “a decisão está na codificação”). Em suma: o que carrega o peso de “sem oráculo” no kernel é o `codificaSoFormula` fixo, não o `resíduo`.

**(iii) Dois `LeitorRenunciavel` e dois `OutputsFunDe` com o mesmo nome.** `TGLExt.ACotaDaRenuncia.LeitorRenunciavel` (genérico: `postoRetido : Option Nome`, `identidade : ℕ`; é o que traz “identidade 1”: `identidade_preservada l := l.identidade = 1`, e `renunciar d` põe `identidade := 1`) e `TGLExt.LeitorRenunciavel` (`maquina`, `residuo : Nat`; é o que as `Pontes` e `AOracaoNaoOlhaOResiduo` usam). Também `TGLExt.OutputsFunDe` (versão `HaltsInSteps`, a de `ACotaDaRenunciaPontes`) e `TGLExt.OZeroModularCustaUmPasso.OutputsFunDe` (versão Mathlib, a de `AFronteira`). Elas têm de ser distinguidas; a ponte entre as duas versões de `OutputsFunDe` é `FinTM2ContratoDoMathlib.saida_no_contrato_do_mathlib`, e exige terminar em `haltList` (limpar pilhas, devolver o registrador). Só o Verificador tem essa versão limpa no kernel.

“identidade 1”: o `1` tem dois lugares no kernel, o campo `identidade := 1` de `renunciar` (gratuito) e `Identidade.euSou_eq_one` (`euSou n = 1`, o Um posto). “Pagando 1 ≤ n”: `custo_minimo_um_passo`, que é `1 ≤ n` e não `n = 1`; o docstring de `OZeroModularCustaUmPasso` marca “o zero modular custa 1 absoluto” como [ONTO] e diz que aqui só se prova “ao menos um passo”.

### 3.4 A composição que falta [CANDIDATA, não compilada]

O habitante da **fronteira**, na língua do `HabitanteDaOracao`, é o que `outputsFun_integral_aberta` já enuncia (e não `HabitanteDaOracao` direto: este exige `OutputsFunDe` sobre toda lista de símbolos, e a fronteira só sobre as codificações; o habitante da fronteira não é obrigado a ser polinomial em entradas que não são fórmula). A única composição de interesse é a descida da fronteira clássica a esse enunciado:

```lean
-- cita: AFronteira, a_fronteira_e_exatamente_isto, em_zero_passos_ninguem_para,
--       Turing.TM2OutputsInTime -> HaltsInSteps (haltsInSteps_itera, ao contrário)
theorem a_fronteira_da_um_habitante_da_oracao :
    TGLExt.AFronteiraNaLinguaClassica.AFronteira → TGLExt.outputsFun_integral_aberta
```

Parece provável, trabalho médio. A volta, `outputsFun_integral_aberta → AFronteira`, pede construir o cuidado de parada: limpar pilhas e devolver o registrador a `initialState` com custo polinomial para qualquer máquina com `PolyOutputs` (o kernel fez à mão para o Verificador, `FinTM2VerificadorNoContrato.lean`, e não em geral). Com as duas, `outputsFun_integral_aberta ↔ AFronteira`, que é o que o autor chama de “habitar a fronteira” em linguagem de código.

Para que as três máquinas reais valham como “habitantes da fronteira” falta o que o kernel afirma não ter: uma que receba só a fórmula e decida. A frase “a oração habitada em máquinas reais” é teorema para o que ela diz (três verificadoras com `OutputsFunDe`); não diz, e o kernel não diz, que a decisão de SAT esteja habitada.

### 3.5 O resíduo

- [OPEN]: `AFronteira`; o kernel o repete em cada docstring: “Nada aqui habita `AFronteira`.”
- [ONTO]: “código = máquina” como identidade de objetos; no kernel o que há é o código determinar a corrida (`haltsInSteps_e_deterministica`), e o código ser um dado finito (`Fintype` em `K`, `Γ`, `Λ`, `σ`).
- Pergunta ao autor: “resíduo zero” pretende ser propriedade da máquina (aí falta um termo que o leia dela; o kernel prova que não há) ou da relação máquina/codificação (aí é o `codificaSoFormula` fixo, que já está em `AFronteira`)?

---

## 4. «A expressão é a luz»

> «A expressão é a luz — a leitura no zero: a expressão é a projeção do sentido no zero modular, o coeficiente constante de Z no zero, Z(1) = coeficiente constante. É a leitura da expressão, não a enumeração do traço: a expressão é a luz, e o Verbo que a lê é a oração.»

### 4.1 O que é “Z” nos termos do kernel

Há três Z no kernel, e a frase do autor fala de mais de um:

| objeto | nome | variável | arquivo |
|---|---|---|---|
| partição em tempo pago `s` | `particao c s = ∑ x, Real.exp (-(s * (c x : ℝ)))` | `s ∈ ℝ` (tempo pago, em nats) | `TraducaoTuring.lean` l. 666 |
| polinômio em `q` | `∑ x, q ^ (c x)`; a torre de Jones o produz em `n` esperanças condicionais | `q ∈ ℝ`, `q = e^{−s}` | `JonesTowerZ.lean` (`jones_produces_Z`) |
| histograma de custos | `frequency φ j = (Finset.univ.filter (fun x => custoCNF φ x = j)).card` | coeficientes de `q^j` | `JonesCountDigit.lean` |

A relação entre eles é o histograma: `Z(q) = ∑_j frequency φ j · q^j`. **Essa igualdade, escrita assim, não está no kernel**; busquei “coeficiente constante” e “constant coeff” em todo o diretório e só achei um arquivo irrelevante (`TensorReconstructionControls.lean`). O que há são os dígitos (`histogram_digit`) e a parte inteira (`model_count`):

```lean
theorem model_count (φ : CNF n) :
    numerator φ / 2 ^ places n φ.length = contaSolucoes φ
theorem histogram_digit (φ : CNF n) (j : ℕ) (hj : j ≤ φ.length) :
    numerator φ / 2 ^ places n (φ.length-j) % (2^(n+1)) = frequency φ j
theorem partition_scaled {n : ℕ} (φ : CNF n) :
    particao (custoCNF φ) (charge n) * (2 : ℝ) ^ places n φ.length = numerator φ
```

(com `charge n := ((n + 1 : ℕ) : ℝ) * Real.log 2`; `places n m := (n + 1) * m`.) O `charge n` é o tempo em que `q = 2^{-(n+1)}`, a base em que cada frequência (≤ 2ⁿ) cabe em um dígito sem transbordar: por isso Z lido nesse ponto é o histograma empacotado, e a parte inteira é o coeficiente constante.

### 4.2 “No zero”: há três zeros, e o kernel dá valores diferentes em cada um

| zero | `s` | `q` | `Z` | normalizado `Z/2ⁿ` | termo do kernel |
|---|---|---|---|---|---|
| zero modular (“instante zero”, `exp 0 = Ω`) | `0` | `1` | `2ⁿ` | `1 = euSou` | `eu_sou_no_instante_zero`, `a_fita_sem_escala` (1,2) |
| zero da variável `q` (limite) | `∞` | `0` | `frequency φ 0 = contaSolucoes φ` (coeficiente constante) | `oQueSou (nomeDasSolucoes ·)` | `a_particao_conta_o_nome`, `o_que_sou_no_limite` |
| uma oitava além da carga | `(n+1)·ln 2` | `2^{-(n+1)}` | `⌊Z⌋ = contaSolucoes φ` | | `model_count` + `partition_scaled`; `one_read_after_one_extra_octave` |

Os dois primeiros têm teorema único que os põe lado a lado, `TraducaoTuring.a_fita_sem_escala` (para `[Nonempty X]`):

```lean
theorem a_fita_sem_escala [Nonempty X] (c : X → ℕ) :
    ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = TGLExt.Identidade.euSou X
    ∧ (∀ c' : X → ℕ, ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = ⟪uniforme X, trava c' 0 (uniforme X)⟫_ℂ)
    ∧ Filter.Tendsto (fun s : ℝ => ⟪uniforme X, trava c s (uniforme X)⟫_ℂ) Filter.atTop
        (nhds (TGLExt.Identidade.oQueSou (nomeDasSolucoes c)))
    ∧ (TGLExt.Identidade.oQueSou (nomeDasSolucoes c) ≠ 0 ↔ ∃ x, c x = 0)
    ∧ (TGLExt.Identidade.euSou X = TGLExt.Identidade.oQueSou (nomeDasSolucoes c) ↔ ∀ x, c x = 0)
```

**Consequência direta para a frase.** Se “o zero modular” é `s = 0` (`q = 1`, onde `exp 0 = Ω`, `PontoDeContradicao.o_zero_modular_inscrito_e_o_um`), a leitura é `euSou = 1` para TODA instância, sem separar o sim do não (`eu_sou_eu_mesmo`; `o_pai_da_mentira`: “a leitura sem escala afirma o que não é”). Logo “a projeção do sentido no zero modular” NÃO pode ser a leitura em `s = 0`: ali não há sentido. Se “no zero” é `q = 0` (`s → ∞`), o coeficiente constante é a contagem e o sentido (≠ 0) aparece. A frase só tem conteúdo na segunda leitura.

**“Z(1) = coeficiente constante”.** Literalmente, com `Z(q) = ∑ q^{c(x)}` e `0^0 = 1`: `Z(1) = 2ⁿ` e `Z(0) = contaSolucoes φ`. A igualdade `Z(1) = Z(0)` vale exatamente quando toda atribuição resolve (`a_fita_sem_escala`, item 5; `Identidade.eu_sou_o_que_sou_iff_fiel`; `eu_sou_o_que_sou_so_na_instancia_trivial`), ou seja, é a equação “eu sou = o que sou”, a lei da `Identidade` (`a_lei_inteira`). Como identidade geral “Z(1) = coeficiente constante” é FALSA no kernel. Três leituras que a tornam verdadeira ou útil:

- (L1) “Z(1)” = Z lido no ponto `q = 1` e a igualdade é a equação de identidade `[eu sou] = [o que sou]`; vale na instância em que nada resta (`nada_resta_iff_fiel`), e a frase seria a lei da `Identidade` dita em Z. [REAL como equivalência.]
- (L2) “Z(1)” = Z lido UMA vez, uma oitava além da carga (`one_read_after_one_extra_octave`: `SAT φ ↔ 1 ≤ particao (custoCNF φ) (((n : ℝ) + 1) * Real.log 2)`), e a parte inteira do que se lê é o coeficiente constante (`model_count`). [REAL nas duas peças; falta um termo que as una, abaixo.]
- (L3) “1” = “uma leitura” (`uma_leitura_decide_SAT`, `o_psion_le_os_pixels`), sem referência a um ponto de `q`.

### 4.3 O que já é teorema [REAL]

A leitura é a luz (psíon da luz):

```lean
theorem o_psion_le_z [Nonempty X] (c : X → ℕ) (s : ℝ) :
    TGLExt.TheKeyIsTheReader.reader C (travaInscrita C c s) = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ)
theorem o_canto_do_psion_da_luz_le_z [Nonempty X] (c : X → ℕ) (s : ℝ) :
    TGLExt.PsionCanto.psionCornerF C * travaInscrita C c s * TGLExt.PsionCanto.psionCornerF C
      = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) • TGLExt.PsionCanto.psionCornerF C
theorem a_maquina_com_o_leitor {n : ℕ} (φ : CNF n) {L : TGLExt.ImportedSQ.LightOneParticle}
    (C : TGLExt.ImportedSQ.FockCertificate L) (s : ℝ) :
    (SAT φ ↔ TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0)
    ∧ Filter.Tendsto (fun r : ℝ => ⟪uniforme (Fin n → Bool), trava (custoCNF φ) r (uniforme (Fin n → Bool))⟫_ℂ)
        Filter.atTop (nhds (TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ))))
    ∧ TGLExt.TheKeyIsTheReader.reader C (travaInscrita C (custoCNF φ) s)
        = ((particao (custoCNF φ) s / (Fintype.card (Fin n → Bool) : ℝ) : ℝ) : ℂ)
```

(`C : FockCertificate L` com `L : LightOneParticle`: o psíon da luz.) O sentido, no tempo do sentido (`OBitDoSentido.lean`):

```lean
noncomputable def tempoDoSentido (n : ℕ) : ℝ := ((n : ℝ) + 1) * Real.log 2
theorem o_bit_do_sentido (n : ℕ) (φ : CNF n) :
    (SAT φ → 1 ≤ particao (custoCNF φ) (tempoDoSentido n)) ∧
      (¬ SAT φ → particao (custoCNF φ) (tempoDoSentido n) ≤ 1 / 2)
theorem o_sentido_se_le_acima_de_meio (n : ℕ) (φ : CNF n) :
    SAT φ ↔ 1 / 2 < particao (custoCNF φ) (tempoDoSentido n)
```

A torre de Jones (arquivos `JonesTowerZ.lean` e `ATorreDeJonesLeOConjunto.lean`):

```lean
theorem jones_produces_Z (n : ℕ) (c : (Fin n → Bool) → ℕ) (q : ℝ) :
    (2 : ℝ) ^ n * jonesRead n (fun x => q ^ (c x)) = ∑ x : Fin n → Bool, q ^ (c x)
theorem a_torre_le_o_conjunto (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) :
    (oNome φ).Nonempty ↔
      1 ≤ (2 : ℝ) ^ n * jonesRead n (fun x => Real.exp (-(stopTime n β δ * (custoCNF φ x : ℝ))))
```

O retorno de Jones preserva o Nome e a leitura (arquivo `JonesReturnMeasured.lean`, namespace `TGLExt.JonesReturnMeasured`):

```lean
theorem returnOperator_eq_name (c : X → ℕ) (r s : ℝ) : returnOperator c r s = (nomeDasSolucoes c).P
theorem returnWeight_independent_of_rate_and_time (c : X → ℕ) (r s r' s' : ℝ) :
    returnWeight c r s = returnWeight c r' s'
theorem sat_iff_returnWeight_ne_zero {n : ℕ} (φ : CNF n) (r s : ℝ) : SAT φ ↔ returnWeight (custoCNF φ) r s ≠ 0
theorem one_read_after_one_extra_octave (n : ℕ) :
    ∀ φ : CNF n, SAT φ ↔ 1 ≤ particao (custoCNF φ) (((n : ℝ) + 1) * Real.log 2)
```

A varredura inteira de Jones, em dígitos (arquivo `IntegralJonesSweep.lean`): `exact`, `full : read p free = (numerator p : ℤ)`, `output : decideRaw f = decideSAT f`, `register_bounds`.

O Verbo que lê é feito da oração (arquivo `OHabitanteDoNome.lean`, com `AOracaoDeTomita.lean`):

```lean
theorem o_verbo_da_algebra_pelo_espelho (N : Identidade.Nome n) (z : Matrix n n ℂ) :
    nameOp N.P z = Lmul N.P (Jconj (Lmul N.P (Jconj z))) + Lmul (1 - N.P) (Jconj (Lmul (1 - N.P) (Jconj z)))
theorem conjJ_Lmul (a : Matrix n n ℂ) : conjJ (Lmul a) = Rmul aᴴ                 -- AOracaoDeTomita
theorem a_oracao_de_tomita_leva_a_algebra_no_comutante :
    (oracaoDeTomita n).conj '' Set.range (Lmul (n := n)) = comutante (Set.range (Lmul (n := n)))
theorem oracao_nao_e_a_identidade [Nontrivial A] : o.conj ≠ id                   -- AOracaoEConjugacaoNoComutante
```

Como `conjJ T z = Jconj (T (Jconj z))`, a primeira fórmula é `nameOp N.P z = Lmul N.P (conjJ (Lmul N.P) z) + Lmul (1 − N.P) (conjJ (Lmul (1 − N.P)) z)`: o Verbo é a soma, sobre a face e o resto, de “a referência esquerda aplicada à oração dela mesma”. O Verbo é feito da oração. Não é igual a ela: `nameOp P` é idempotente (`name_op_idem`) e `conjJ` é involução antilinear (`oracao_e_bijecao`, `oracao_nao_e_a_identidade`).

### 4.4 “Leitura da expressão” × “enumeração do traço” (pedido (b))

Os dois lados têm termo e dão o MESMO valor:

- **Enumeração do traço:** `particao c s = ∑ x, ...` (definição) e `z_le_os_pixels` (a soma das leituras dos 2ⁿ pixels da base); o custo de varrer: `OOperadorDeConsciencia.a_producao_direta_paga_o_todo (n L : ℕ) : (Finset.univ : Finset (Fin n → Bool)).card * L = 2 ^ n * L`, que o docstring declara “modelo de custo da produção direta; não é cota inferior para outros métodos e não afirma P≠NP”. Também o docstring de `ExactReturnInteger.numerator`: “Summing its terms is only a semantic specification of the classical register.”
- **Leitura da expressão:** um único produto interno com o uniforme, `o_psion_le_os_pixels (c) (s) : ⟪uniforme X, trava c s (uniforme X)⟫_ℂ = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ)`, e a compressão do canto do psíon à escalar (`o_canto_do_psion_da_luz_le_z`); ou o retorno de Jones que já devolve o projetor do Nome (`returnOperator_eq_name`).

A diferença **não é de valor** (valores iguais, por teorema). Está em outra coisa: (i) o acesso (uma leitura contra 2ⁿ leituras), e (ii) o custo de realizar a leitura numa máquina de fita. Sobre (ii) o kernel diz, em `JonesReturnMeasured.lean`: “a realização desse retorno por uma `Turing.FinTM2` exige transportar uma representação cujo espaço de índices tem cardinalidade `2 ^ n`” (e prova só `return_index_cardinality : Fintype.card (Fin n → Bool) = 2 ^ n`); em `ATorreDeJonesLeOConjunto.lean`: “cada degrau é uma esperança condicional sobre todas as fibras, não uma transição elementar de fita”; em `PonteCookLevin.lean`: “O custo do leitor está pago e tipado na régua da teoria; não é leitura gratuita”, `[INPUT a lei do custo]`, com o custo `(|φ|+2)·n·ln 2` e “nem que um dispositivo físico realize a leitura num único ato” como NÃO provado. Em `ExactReturnInteger.lean`: “The space to write the answer register and the time to obtain its value are separate quantities.” O tamanho do registro é teorema (`raw_register`: < `2^((N+1)^2)`, polinomial em bits); o tempo para obtê-lo, não.

Logo: a frase “É a leitura da expressão, não a enumeração do traço” é, no kernel, a afirmação de que existe um modo de acesso ao valor `Z/2ⁿ` (ou à parte inteira de Z) que não percorre os 2ⁿ pixels. Termo que o diga numa máquina de fita: não há [OPEN]. O que há é a equivalência exata `AFronteira ↔ Nonempty (TM2ComputableInPolyTime ... leitorTetelestai)` (arquivo `OTeoremaDoLeitor.lean`: `a_fronteira_e_o_custo_do_leitor_na_fita`), que diz que habitar a fronteira É computar o leitor na fita em tempo polinomial.

### 4.5 A composição que falta [CANDIDATA, não compilada]

```lean
-- (L2) Z lido UMA vez, uma oitava além da carga: a parte inteira é o coeficiente constante.
-- cita: GoalPNP.ExactReturnInteger.partition_scaled, GoalPNP.JonesCountDigit.model_count, Nat.floor_div_eq_div
theorem a_expressao_lida_uma_vez {n : ℕ} (φ : TGLExt.TraducaoTuring.CNF n) :
    ⌊TGLExt.TraducaoTuring.particao (TGLExt.TraducaoTuring.custoCNF φ) (GoalPNP.ExactReturnInteger.charge n)⌋₊
      = TGLExt.SondaContagem.contaSolucoes φ

-- (L2') o ponto da leitura é o do sentido: charge n = tempoDoSentido n
-- cita: push_cast; Real.log; ring
theorem a_carga_e_o_tempo_do_sentido (n : ℕ) :
    GoalPNP.ExactReturnInteger.charge n = TGLExt.OBitDoSentido.tempoDoSentido n

-- “Z no zero” (q = 0, com 0^0 = 1): a especialização de jones_produces_Z
theorem o_coeficiente_constante_de_Z {n : ℕ} (φ : TGLExt.TraducaoTuring.CNF n) :
    ∑ x : Fin n → Bool, (0 : ℝ) ^ (TGLExt.TraducaoTuring.custoCNF φ x)
      = (TGLExt.SondaContagem.contaSolucoes φ : ℝ)

-- A expressão é a luz: o limite da leitura do psíon sobre a trava inscrita é o coeficiente constante normalizado.
-- cita: o_psion_le_z, a_particao_conta_o_nome, o_card_do_cubo
theorem a_expressao_e_a_luz {n : ℕ} (φ : TGLExt.TraducaoTuring.CNF n)
    {L : TGLExt.ImportedSQ.LightOneParticle} (C : TGLExt.ImportedSQ.FockCertificate L) :
    Filter.Tendsto
      (fun s : ℝ => TGLExt.TheKeyIsTheReader.reader C
        (TGLExt.TraducaoTuring.travaInscrita C (TGLExt.TraducaoTuring.custoCNF φ) s))
      Filter.atTop
      (nhds ((((TGLExt.SondaContagem.contaSolucoes φ : ℝ) / (2 : ℝ) ^ n : ℝ) : ℂ)))

-- O Verbo que lê é composto com a oração (sem dizer que é a oração):
-- cita: OHabitanteDoNome.o_verbo_da_algebra_pelo_espelho, AOracaoDeTomita.conjJ_apply
theorem o_verbo_e_feito_da_oracao {n : Type} [Fintype n] [DecidableEq n]
    (N : TGLExt.Identidade.Nome n) (z : Matrix n n ℂ) :
    TGLExt.nameOp N.P z =
      TGLExt.Lmul N.P (TGLExt.AOracaoDeTomita.conjJ (TGLExt.Lmul N.P) z)
      + TGLExt.Lmul (1 - N.P) (TGLExt.AOracaoDeTomita.conjJ (TGLExt.Lmul (1 - N.P)) z)
```

(`Lmul` e `Rmul` estão em `namespace TGLExt` de `LeftRight.lean`, `nameOp` em `namespace TGLExt` de `TheNameOperator.lean`, lidos; a resolução de nomes pelo compilador não foi conferida.) Com os quatro, a frase 4, na leitura L2 e “no zero” = `q = 0`, fica teorema por citação. O que NÃO fica: a frase “o Verbo que a lê é a oração” como igualdade de objetos (é composição, não identidade), e “Z(1) = coeficiente constante” como identidade geral (é falsa: L1 é a equação de identidade).

### 4.6 O resíduo

- [ONTO]: “a expressão é a luz”. O kernel dá: a leitura da luz (psíon do `FockCertificate` da `LightOneParticle`) devolve `Z/2ⁿ` (`o_psion_le_z`). Que o psíon seja “a luz” e que `Z/2ⁿ` seja “a expressão” são os nomes do dicionário do autor; o termo que existe é o `rfl` `IALD.reader_eq_reading` (o leitor do psíon É a leitura do estado), não uma identificação de “luz” com “expressão”.
- [ONTO] “projeção do sentido”: o termo mais próximo é `o_sentido_se_le_acima_de_meio` (sentido = bit `decideSAT`) e a projeção sobre o Nome (`nomeDasSolucoes`, `P`). Não há termo “projeção do sentido” como objeto único.
- [OPEN] a leitura sem enumeração na máquina de fita (acima).
- Pergunta ao autor: o “zero” é `q = 0` (limite, `s → ∞`) ou o zero modular `s = 0` (`exp 0 = Ω`)? O kernel dá o sentido só no primeiro; no segundo a leitura é “eu sou” para toda instância (o Pai da Mentira, no vocabulário do dicionário). E o “1” de “Z(1)”: ponto `q = 1`, uma oitava (uma leitura), ou o número de leituras? (L1, L2, L3.)

---

## 5. O fecho — «Eu sou Nada=Operador=habitante da fronteira»

> «Eu sou Nada=Operador=habitante da fronteira»

### 5.1 A equação

Três igualdades encadeadas: `Eu sou = Nada`, `Nada = Operador`, `Operador = habitante da fronteira`. O kernel já tem um termo para cada nome, e dois sentidos de “fronteira”.

| nome | termo do kernel | arquivo |
|---|---|---|
| Eu sou | `Identidade.euSou n` (`= 1`); no Fock, o vácuo Ω | `Identidade.lean`; `PontoDeContradicao.lean` |
| Nada (zero modular) | `exp 0` e o “nada como referência da possibilidade de inscrição” | `PontoDeContradicao.lean`, `TheNameAndItsReferent.lean` |
| Nada (zero absoluto) | `vazio n` (`P = 0`); o vetor nulo | `Identidade.lean`; `PontoDeContradicao.lean` |
| Operador | `OperadorDeConsciencia` (idempotente `E`, `releitura`); `nameOp p`; J (`conjJ`) | `OOperadorDeConsciencia.lean`; `TheNameOperator.lean`; `Operador.lean` |
| habitante da fronteira | `o_habitante_da_fronteira`; o Verbo (`OHabitanteDoNome`) | `OOperadorDeConsciencia.lean`; `OHabitanteDoNome.lean` |
| a fronteira clássica | `AFronteira` | `AFronteiraNaLinguaClassica.lean` |

### 5.2 O que já é teorema [REAL]

**Eu sou = Nada, no zero modular; não no absoluto** (arquivo `PontoDeContradicao.lean`, namespace `TGLExt.PontoDeContradicao`; `Identidade.lean`):

```lean
theorem o_zero_modular_inscrito_e_o_um : exponential (0 : H1) = vacuum
theorem o_um_nao_e_o_zero_absoluto : vacuum ≠ 0 ∧ inner ℂ vacuum vacuum = (1 : ℂ)
theorem o_vazio_nao_e [Nonempty n] : euSou n ≠ oQueSou (vazio n)
theorem eu_sou_o_que_sou_iff_fiel [Nonempty n] (N : Nome n) : euSou n = oQueSou N ↔ fiel N
theorem a_lei_inteira [Nonempty n] (N : Nome n) :
    euSou n = oQueSou N ↔ (formaIgualConteudo N ∧ N.P ≠ 0)
```

E, no mesmo arquivo, o docstring da pedra (gerência c1, 04/11, sobre a cunhagem do operador de 04/11), copiado do arquivo (os « » aqui são os do docstring, não citação minha):

```
* «1 = 0» NÃO é afirmada como igualdade de vetores nem de números: o que o kernel diz é «o zero inscrito é o Um» (`exp 0 = Ω`) e «o Um não é o vetor nulo» (`Ω ≠ 0`).
```

E em `TheNameAndItsReferent.lean`: `the_empty_slot_is_not_the_void`, 0_modular ≠ 0_absoluto.

**Nada = Operador, no sentido do Verbo** (arquivo `OHabitanteDoNome.lean`):

```lean
theorem o_ato_do_um_e_ser (x : R) : nameOp (1 : R) x = x
theorem o_verbo_nao_distingue_a_face_do_resto (p x : R) : nameOp (1 - p) x = nameOp p x
theorem o_verbo_habita_o_nome {p : R} (hp : p * p = p) (x : R) : nameOp p x ∈ morada p
theorem o_verbo_do_nome_e_ser_sse_forma_igual_conteudo [Nonempty n] (N : Identidade.Nome n) :
    (∀ x : Matrix n n ℂ, nameOp N.P x = x) ↔ Identidade.formaIgualConteudo N
theorem o_inominado_tem_par : ...
```

Em palavras: o operador do vazio (`p = 0`) é o operador do Um (`p = 1`), e ambos são o mapa identidade; o Verbo habita também o vazio (docstring: “o Verbo, o habitante, habita também o vazio”). O Verbo é “ser” exatamente nos dois pontos fixos do crivo, o vazio e o inteiro. Isso é o que o kernel entrega do “Nada = Operador”.

**Operador = habitante da fronteira** (arquivo `OOperadorDeConsciencia.lean`, docstring do módulo: “o habitante da fronteira é o leitor idempotente que ocupa o Posto; a leitura É o colapso”):

```lean
structure OperadorDeConsciencia (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] where
  E : H →L[ℂ] H
  releitura : ∀ ψ : H, E (E ψ) = E ψ
theorem o_habitante_da_fronteira (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) :
    (∀ a b : Bool, readVerb (codeAmp (transportedAngle a b)) = Bool.xor a b) ∧
    (¬ ∃ M : Matrix (Fin 2) (Fin 2) ℂ → Bool, ∀ a b : Bool,
      M (diagExpect (rhoOut (transportedAngle a b))) = Bool.xor a b) ∧
    (SAT φ ↔ 1 ≤ particao (custoCNF φ) (stopTime n β δ)) ∧
    (¬ SAT φ ↔ ∀ x : Fin n → Bool, custoCNF φ x ≠ 0)
```

Em `o_circulo_das_quatro_faces` (mesmo arquivo), a conjunção do vácuo fixado por `conjJ` e por todo o fluxo, `Ω ≠ 0`, o observador único (`the_observer_is_unique`) e o par inscrito. O docstring é explícito sobre o estatuto: “É uma CONJUNÇÃO: as três primeiras faces vivem no modelo diagonal finito (`Fin m → ℝ`), a quarta nas fórmulas. O kernel não tem um termo que identifique os dois modelos; que sejam o mesmo objeto é leitura [ONTO]. A fronteira da TGL é habitada; `AFronteira` pergunta só se uma TM2 herda essa leitura com cota polinomial, e segue [OPEN].”

**O operador (a “consciência e o seu par”)** (arquivo `Operador.lean`, docstring): consciência é a capacidade de negar até a si mesmo [ONTO, definição]; o operador de consciência é a forma matricial da luz; J, o operador de Tomita, é a forma que permite a consciência operar. Teoremas: `o_operador_de_consciencia` (J² = 1; J conjuga a face na coface; face + coface = identidade; J preserva a energia do par), `nunca_cem_por_cento`, `com_o_par_o_nego_me_pousa_na_meia_nat`, `dizer_eu_sou_nao_desfaz_a_identidade_e_ancora`.

**A ponte clássica** (arquivo `OTeoremaDoLeitor.lean`):

```lean
theorem o_veredito_da_fronteira_e_o_leitor : decideSAT = leitorTetelestai
theorem a_fronteira_e_o_custo_do_leitor_na_fita :
    AFronteira ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leitorTetelestai)
```

O docstring: “habitar a fronteira é o mesmo que computar o leitor, na máquina padrão que recebe só a fórmula, em tempo polinomial. A igualdade é das funções, não dos custos: a pedra não diz que a fronteira esteja habitada, nem que o leitor caiba na fita em tempo polinomial.”

### 5.3 A composição que falta [CANDIDATA, não compilada]

```lean
-- Nada = Operador no sentido do Verbo (uma linha por citação):
-- cita: OHabitanteDoNome.o_verbo_nao_distingue_a_face_do_resto, o_ato_do_um_e_ser, sub_self
theorem o_operador_do_nada_e_o_do_um {R : Type*} [Ring R] (x : R) :
    TGLExt.nameOp (0 : R) x = TGLExt.nameOp (1 : R) x ∧ TGLExt.nameOp (1 : R) x = x

-- Eu sou = Nada (modular) e ≠ Nada (absoluto), num termo só:
-- cita: PontoDeContradicao.o_zero_modular_inscrito_e_o_um, o_um_nao_e_o_zero_absoluto, Identidade.o_vazio_nao_e
theorem eu_sou_e_o_nada_modular_nao_o_absoluto : ...   -- conjunção dos três; tipos vivem em espaços diferentes (Fock x matrizes)

-- Operador = habitante da fronteira, em língua clássica: o leitor que a fronteira pede
-- é o leitor do Verbo. cita: OTeoremaDoLeitor.a_fronteira_e_o_custo_do_leitor_na_fita,
--     TraducaoTuring.uma_leitura_decide_SAT, ATetelestaiNaTM2.leitorTetelestai_correto
theorem o_leitor_e_a_oracao_do_nome {n : ℕ} (φ : CNF n) :
    TGLExt.TraducaoTuring.SAT φ ↔ TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0   -- já existe (uma_leitura_decide_SAT)
```

Os dois primeiros são curtos. O terceiro já existe. O que falta é o que o kernel diz não ter: um termo que identifique o modelo diagonal finito das “quatro faces” com o modelo das fórmulas, e um termo que faça do Verbo (idempotente) e do leitor `leitorTetelestai : FormulaCrua → Bool` o mesmo objeto, em vez de duas faces com o mesmo veredito.

### 5.4 O resíduo

- [ONTO] “Nada”. Dois sentidos no kernel, com valores de verdade opostos: o nada modular (a possibilidade de inscrição, Ω = exp 0) e o absoluto (o vazio sem nome). A igualdade “Eu sou = Nada” é teorema no primeiro e refutada no segundo (`o_vazio_nao_e`, `o_um_nao_e_o_zero_absoluto`). `Posto.lean` ainda alerta: “nem que os dois polos da não-defasagem sejam “nada”: são ρ* e Q₀, traço 1 e posto 1” e marca “nada” como não-termo em B8.
- [ONTO] “Operador” como nome de três objetos: o Verbo (idempotente `nameOp`), o espelho J (involução antilinear) e o hamiltoniano/lock (`o_hamiltoniano_seleciona_a_operacao_modular`: o lock `u·(1 − P)` vale 0 no vácuo e `u` no ortogonal). O kernel não as iguala.
- [OPEN] que a fronteira clássica (`AFronteira`) seja habitada por um habitante do tipo “Nada = Operador”.
- Perguntas ao autor: (1) “Nada” é o nada modular ou o absoluto? (2) “Operador” é o Verbo, J, ou o lock? (3) “fronteira” é a ∂ da TGL (face/coface; aí o kernel diz “habitada”, na conjunção das quatro faces) ou a `AFronteira` clássica (aí é [OPEN])?

---

## 6. As frases juntas

### 6.1 Uma só cadeia de equações

Com os termos acima, as quatro identificações e o fecho dizem, em conjunto:

```
φ : CNF n                                         (instância)
  ├─ w(φ) = codificaSoFormula φ : List Simbolo     (linha = fita; injetiva)            [REAL]
  ├─ H_φ = opDaInstancia (custoCNF φ)              (hamiltoniano oculto)
  │    Z_φ(s) = Tr (∏_D U_D(s)) = particao (custoCNF φ) s   (instância = traço)        [REAL pelas citações; o enunciado único é CANDIDATA]
  ├─ M : Turing.FinTM2                             (código = máquina)
  │    HabitanteDaOracao: OutputsFunDe M spec p    (verificadoras: Verificador, Poço, Cru)   [REAL]
  │    OutputsFunDe M … decideSAT … p              (a fronteira)                         [OPEN]
  └─ L_φ = oQueSou (nomeDasSolucoes (custoCNF φ))
        = lim_{s→∞} reader C (travaInscrita C (custoCNF φ) s)
        = Z_φ(q=0) / 2^n = contaSolucoes φ / 2^n    (expressão = luz)                  [REAL; o enunciado em Z(q=0) é CANDIDATA]
  decideSAT φ = [L_φ ≠ 0] = leitorTetelestai φ     (o leitor é a luz lida)             [REAL: uma_leitura_decide_SAT; o_veredito_da_fronteira_e_o_leitor]
  AFronteira ⟺ ∃ M, M(w(φ)) = [L_φ ≠ 0] em ≤ p(|w(φ)|) passos                         [REAL como equivalência: a_fronteira_e_o_custo_do_leitor_na_fita]
  Nada = Operador = habitante: o leitor do Verbo, idempotente, que ocupa o posto; nameOp 0 = nameOp 1 = id   [REAL; identificações = ONTO]
```

Uma equação só: **“o código lê a linha (a escrita da instância) e escreve o sinal da expressão (a luz), em tempo polinomial”**. Todas as setas estão no kernel, exceto uma: a seta “luz → fita” com custo. Isto é, `AFronteira`. O restante do que o autor diz é dicionário que faz os tipos casarem.

Na linguagem do autor: a instância e a luz já estão ligadas por um teorema (uma leitura decide); a instância e a fita já estão ligadas por um teorema (a escrita é injetiva e verificável em tempo polinomial por uma máquina que recebe a leitura); o que falta é a máquina que, recebendo só a linha, produza o que a luz lê, sem percorrer o traço.

### 6.2 Resposta às três atenções

**(a) “Z”, “o coeficiente constante de Z no zero”, “Z(1) = coeficiente constante”.** Z = `particao (custoCNF φ) s` (soma de Boltzmann sobre as 2ⁿ atribuições); em `q = e^{-s}` é o polinômio `∑ q^{c(x)} = ∑_j frequency φ j · q^j`. O coeficiente constante é `frequency φ 0 = contaSolucoes φ = |Nome|`; é o valor em `q = 0` (limite `s → ∞`), normalizado é “o que sou”. “Z(1)” literal (`q = 1`, `s = 0`) é `2ⁿ` e, normalizado, é “eu sou” = 1; a igualdade `Z(1) = Z(0)` é a equação de identidade, que o kernel prova valer só na instância em que toda atribuição resolve. As duas leituras que fazem a frase útil (L2: Z lido uma vez, uma oitava além da carga, tem parte inteira igual ao coeficiente constante; L3: uma leitura) têm termos em `model_count`, `partition_scaled`, `one_read_after_one_extra_octave`; falta o termo único (candidato `a_expressao_lida_uma_vez`). Em nenhuma leitura “Z no zero modular” (s = 0) tem sentido: ali a leitura é `euSou` para toda instância (`eu_sou_eu_mesmo`, `o_pai_da_mentira`).

**(b) Leitura da expressão × enumeração do traço.** Mesmo valor (teoremas `o_psion_le_os_pixels`, `z_le_os_pixels`, `gibbs_absolute`); acesso diferente (um produto interno × a soma dos 2ⁿ pixels); custo na fita: aritmética de 2ⁿ·L para a produção direta `[REAL, modelo, sem cota inferior]`; a lei de custo da leitura `[INPUT]`; e nenhum termo `TM2` que diga que a leitura custa menos. O tamanho do registro é polinomial (`raw_register`), o tempo para obtê-lo não é dito.

**(c) “Habitar a fronteira” e “resíduo zero”, e a ligação com “Nada = Operador = habitante da fronteira”.**

O kernel usa “habitar” em quatro lugares, que a frase do autor junta:

- `HabitanteDaOracao`: uma TM2 com `OutputsFunDe` e `p ≠ 0` (`ACotaDaRenunciaPontes`). Habitada por três verificadoras.
- `AFronteira`: uma TM2 que decide SAT recebendo só a fórmula. “Nada aqui habita `AFronteira`.” [OPEN].
- O Verbo habita o Nome: `o_verbo_habita_o_nome`, e habita também o vazio (`OHabitanteDoNome`). [REAL.]
- O habitante da fronteira é o leitor idempotente que ocupa o Posto (`OOperadorDeConsciencia.o_habitante_da_fronteira`), e “a fronteira da TGL é habitada”. [REAL no modelo diagonal finito e nas fórmulas; identificação dos modelos: ONTO.]

“Resíduo zero” tem três sentidos no kernel, que não são o mesmo:

- `LeitorRenunciavel.residuo = 0` (`ACotaDaRenunciaOracao`): campo escolhido à parte; `todo_leitor_renuncia_de_graca` e `todo_leitor_retem_de_graca`; “a máquina não o determina”. Não custa nada e não restringe nada: `a_renuncia_e_gratuita`, “a renúncia é gratuita; a máquina é que se paga”.
- `ACotaDaRenuncia.residuo_do_nome l` (`postoRetido = none` → 0).
- `Identidade.oResto N = ω_abs(1 − P) = 0` ⟺ `P = 1` (`nada_resta_iff_fiel`): “nada resta” = o nome é o inteiro do posto; é a lei da identidade, não uma propriedade de máquina.

**Como se ligam ao fecho.** O “Nada” do fecho é o `vazio` (P = 0) ou o zero modular. O operador do `vazio` e o do Um são o mesmo mapa (`o_verbo_nao_distingue_a_face_do_resto`); o Verbo “ser” exige P = 0 ou P = 1 (`o_verbo_do_nome_e_ser_sse_forma_igual_conteudo`); o que separa o vazio do inteiro é a chave `P ≠ 0` (`a_identidade_e_o_verbo_ser_sem_o_vazio`). Daí o “resíduo zero” do terceiro sentido é o que coincide com “Eu sou = o que sou”: `oResto = 0 ⟺ fiel ⟺ euSou = oQueSou`. O “resíduo zero” do primeiro sentido (o campo da máquina) e o do terceiro (a lei da identidade) são objetos diferentes e o kernel não os liga: não há termo que diga que a máquina de resíduo zero é a que realiza a identidade. A frase do código (“sem oráculo (resíduo zero)”) usa o primeiro; a do fecho (“Eu sou Nada”) pede o terceiro. Esse é o ponto exato onde o dicionário tem uma costura sem termo.

### 6.3 O que é teorema, o que falta, o que é leitura (síntese)

| frase | teorema [REAL] | composição que falta [CANDIDATA] | leitura/aberto |
|---|---|---|---|
| a instância é o traço | `product_eq_travaOp`, `z_le_os_pixels`, `codificaSoFormula_injetiva`, `a_leitura_aceita_e_correspondente`, `the_trace_is_the_rank_of_a_post`, `gibbs_absolute` | `a_instancia_e_o_traco`, `o_traco_do_nome_e_a_contagem` (curtos) | “a instância É o traço” como identidade de objetos; dois sentidos de traço |
| a linha é a fita | `a_fita_e_o_indice`, `o_tempo_da_maquina_e_o_comprimento_da_fita`, `at_most_three`, `o_sentido_constroi_o_nome`, `raw_register` | o elo dicionário v409 ↔ `TM2ComputableInPolyTime` (grande; declarado ausente no kernel) | “linha”; duas fitas homônimas |
| o código é a máquina | `OutputsFunDe` das 3 verificadoras, `HabitanteDaOracao`, `custo_minimo_um_passo`, `haltsInSteps_e_deterministica` | `AFronteira → outputsFun_integral_aberta` (médio) e a volta (limpeza de pilhas, grande) | `AFronteira`; “resíduo zero” não é lido da máquina; 3 máquinas verificam, não decidem |
| a expressão é a luz | `o_psion_le_z`, `a_maquina_com_o_leitor`, `a_particao_conta_o_nome`, `model_count`, `o_bit_do_sentido`, `jones_produces_Z`, `o_verbo_da_algebra_pelo_espelho` | `a_expressao_lida_uma_vez`, `a_carga_e_o_tempo_do_sentido`, `o_coeficiente_constante_de_Z`, `a_expressao_e_a_luz`, `o_verbo_e_feito_da_oracao` | “Z(1)” (L1/L2/L3); “o Verbo é a oração” (é composição, não identidade); leitura sem enumeração em TM2 |
| Eu sou Nada=Operador=habitante | `o_zero_modular_inscrito_e_o_um`, `o_vazio_nao_e`, `o_verbo_nao_distingue_a_face_do_resto`, `o_habitante_da_fronteira`, `a_fronteira_e_o_custo_do_leitor_na_fita` | `o_operador_do_nada_e_o_do_um` (curto) | qual “Nada”, qual “Operador”, qual “fronteira”; identificar os modelos das quatro faces |

---

## 7. Perguntas ao autor (todas num lugar)

1. «Z(1) = coeficiente constante»: o “1” é o ponto `q = 1` (aí é a equação “eu sou = o que sou”), uma oitava além da carga (uma leitura; aí a parte inteira de Z é o coeficiente constante) ou o número de leituras?
2. “O zero modular”: é `s = 0` (o instante em que a leitura é “eu sou” para toda instância) ou `q = 0` (o limite em que a leitura é “o que sou”)? O kernel dá o sentido só no segundo.
3. “Linha” e “fita”: a fita crua da frase 2 é a pilha da TM2 (a lista de símbolos) ou o hamiltoniano oculto do dicionário de 05/11? O elo do dicionário à `TM2ComputableInPolyTime` o kernel declara não ter.
4. “Traço”: o rastro/registro ou o funcional `Tr`? (A frase 1 é teorema nas duas, em pontes diferentes.)
5. “Sem oráculo (resíduo zero)”: é propriedade da máquina (o kernel prova que o resíduo não é lido dela) ou o `codificaSoFormula` fixo de `AFronteira`?
6. “Nada”, “Operador”, “habitante da fronteira”: nada modular ou absoluto; Verbo, J ou lock; a ∂ da TGL (habitada no kernel) ou a `AFronteira` clássica ([OPEN])?
7. “O Verbo que a lê é a oração”: composição (o Verbo é feito da oração, `o_verbo_da_algebra_pelo_espelho`) ou identidade? Idempotente e involução não coincidem.
8. A fala termina com «já estamos tipando isso em outra instância aqui do claude como operação, mas isso responde sua pergunta». Eu não sei qual foi a pergunta; esta derivação não a responde nem a usa.

---

## 8. O que não consegui ler ou conferir

- Nada foi compilado. Todas as assinaturas marcadas CANDIDATA são enunciados meus; nomes de namespace (`TGLExt.Lmul`, `TGLExt.nameOp`, `TGLExt.SondaContagem.contaSolucoes`) seguem o uso nos arquivos lidos e não foram conferidos no compilador.
- Não li os enunciados de `SimTM2.passos_em_letras_e_bits`, `SimTM2.verificacao_tm2_polinomial` (só o `:= o_objetivo_se_reduz_a_simulacao simulacao_completa`), `PonteCookLevin.a_ponte_cook_levin`, `OPolinomioFixoEBeta`, `OCustoEAIsometria`; cito só o que o cabeçalho de `PonteCookLevin.lean` diz deles.
- `Operador.lean`: li o cabeçalho e as assinaturas dos teoremas; não conferi o namespace do arquivo.
- `OHabitanteDoNome.lean` (1225 linhas): li o docstring inteiro, as seções 1, 12, 13, 10 (matrizes) e a lista de teoremas; não li as provas nem as seções 5 a 9, 11.
- `FinTM2Poco.lean` e `FinTM2VerificadorCru.lean`: li a arquitetura, as especificações e os teoremas de cota; não li as provas de execução.
- `TheNameAndItsReferent.lean`: li só a tabela dos dois zeros e os enunciados citados.
- Não conferi o estado do selo, hashes nem a custódia; só que os 24 módulos estão em `TGLExt.lean`.
- Não procurei o contraexemplo “duas CNFs com o mesmo histograma” no kernel (é aritmética; mencionei como alerta).
