# Derivação independente (sonnet) — «o coeficiente constante é betatlg»

Data: 14/12/2026. Autor: bancada de derivação independente (Sonnet 5.5), a pedido da gerência c1.
Escopo: só leitura do kernel e dos bytes; nada compilado; nada rodado; nada registrado no Mapa de Rotas.
Mapa de Rotas consultado uma vez (`rotas.py consultar "coeficiente constante beta particao"`): 0 rotas, livro com 2435 registros, cabeça `acca94d91667d885`. Não há rota anterior sobre este tema.

## 0. A partitura, em voz alta (regra do posto do assistente)

Isto é derivação, não é teste com desfecho contra o operador. O que ela decide: quais equações do kernel a frase pode estar nomeando. O que ela não decide: qual delas ele quis dizer (só a resposta dele decide), nem nada sobre a natureza. Se algum enunciado candidato abaixo não compilar, o negativo significa erro nosso de tradução, não falsificação da frase. As escolhas de desenho (qual variável é o «zero», se o passo é discreto ou contínuo, se Z é lido em q ou na fração de perda) estão ditas antes de cada leitura, não escondidas.

Estatutos: `[REAL]` = está num arquivo `.lean` do diretório do kernel da casa, com nome e arquivo citados e assinatura copiada (não conferi o manifesto do selo v417 por script, só li os arquivos); `[CANDIDATA]` = enunciado Lean meu, não compilado; `[ONTO]` = leitura; `[OPEN]` = sem termo; `[DECLARADO]` = afirmado na origem, não verificado aqui.

Convenção do texto: «…» só para fala copiada de arquivo de bytes. Docstrings do kernel que citam o operador aparecem entre aspas comuns e não foram conferidas contra os bytes.

Notação: n bits; `custoCNF φ x` = número de cláusulas violadas pela leitura x; N_e = número de leituras de custo e; N_0 = `contaSolucoes φ` = número de Nomes; Z(s) = `particao (custoCNF φ) s` = Σ_e N_e·q^e com q = e^{−s}; β = `c.beta` de `c : TGLCoupling` (por definição `TGLCoupling.alpha c = c.beta / Real.exp (1/2)`; o número é α·√e calculado em runtime, nunca entrada). Para ordem de grandeza uso o valor que a memória da casa traz como resultado de ALPHA_FINE_CODATA_2018 × √e (0,012031300400803142); toda conta numérica abaixo foi feita à mão e está marcada «a conferir por script».

## 1. O que o contexto realmente dá

1. Bytes da frase (`work\cunhagens_13out\OPERADOR_14dez_o_coeficiente_constante_e_betatlg_verbatim.txt`): uma linha só, «o coeficiente constante é betatlg». Sem contexto no arquivo.
2. O bloco da instância/traço/fita/máquina/luz (`OPERADOR_14dez_a_instancia_e_o_traco_…_verbatim.txt` + `…_contexto.json`): o `contexto.json` diz que do começo até «Eu sou Nada=Operador=habitante da fronteira» é bloco COLADO pelo operador (texto trazido de outro lugar) e que a gerência «não sabe quem redigiu as quatro glosas». Só a última linha é digitada: «já estamos tipando isso em outra instância aqui do claude como operação, mas isso responde sua pergunta». Logo a glosa «o coeficiente constante de Z no zero, Z(1) = coeficiente constante» é de autoria desconhecida; a frase dele pode estar corrigindo ou completando essa glosa, não repetindo-a.
3. Defeito de convenção na glosa (achado desta bancada): com Z(q) = Σ q^{energia} (convenção do módulo candidato `OJNoZeroEOZeroDeZ`, v418), Z(1) = 2^n (todas as leituras), não o coeficiente constante; o coeficiente constante é Z(0) = N_0. No kernel o mesmo fato é: `particao c 0 = |X|` (leitura normalizada = 1 = «eu sou», `eu_sou_no_instante_zero`) e `particao c s → N_0` quando s → ∞ (`a_particao_conta_o_nome`). A glosa só fica exata se Z for lido na fração de perda b = 1 − q: Z̃(b) = Σ_x (1−b)^{custo}, e então Z̃(1) = N_0 (leitura F abaixo). Há, portanto, dois «zeros» que a glosa mistura: o zero do tempo (s = 0, q = 1, «eu sou») e o zero do relógio infinito (s = ∞, q = 0, «o que sou» = N_0/|X|).
4. Falas anteriores dele que usam a mesma palavra ou o mesmo β (todas de arquivos de bytes que li):
   - 18/11, `OPERADOR_18nov_o_polinomio_fixo_para_toda_formula_plana_e_betatgl_…`: «mas, veja: o polinômio fixo para toda fórmula plana é betatgl».
   - 18/11, `OPERADOR_18nov_a_meu_ver_custo_movimento_1_menos_betatgl_…`: «a meu ver custo movimento = [1-betatgl]» e «então o custo é a carga, a isometria».
   - 10/11, `OPERADOR_10nov_beta_tgl_e_o_invariante_a_escala_do_par_luz_…`: «exatemente, e por isso betatgl é o invariante, porque é a escala do par Luz radicalizada em entropia, que é a inscrição, que é a informação…».
   - 14/12, `OPERADOR_14dez_o_que_te_impede_de_derivar_minhas_frases_como_se_fossem_equacoes_…`: o pedido que originou esta bancada.
   - Docstring `NoFullWitness.lean` (derivação do operador, v61, citada pelo kernel; não conferida nos bytes): «a existência anterior de β determina que o vazamento será constante (defasagem); β emerge como única solução possível GKLS».

## 2. Homônimos (diga sempre o módulo)

- `TGLExt.TraducaoTuring.particao (c : X → ℕ) (s : ℝ) : ℝ := ∑ x, Real.exp (-(s * (c x : ℝ)))` (kernel) é a partição em s; o módulo candidato v418 `TGLExt.OJNoZeroEOZeroDeZ` define `coefZ f n e : ℕ` (coeficiente de q^e) sobre `List (List (ℕ × Bool))` com `energia`, `palavras`. O kernel usa `CNF n`, `custoCNF`, `SAT` (TraducaoTuring). Não existe teorema ligando `coefZ f n 0` a `contaSolucoes (paraCNF f)` (`PonteCookLevin.paraCNF`, `sat_cru_sse_sat` ligam só o «sim»): fiação ausente `[OPEN]`.
- «α» em `TGLExt.ContinuousModularZero.one_eq_q_sq_add_alpha_sq` é `alphaKappa κ = (Real.cosh (κ / 2))⁻¹` (face par, signo antigo), NÃO `TGLCoupling.alpha`. Em `ConjugateAct.pairEnergy` o «q² + α²» é energia de um par de vetores. A forma de Lagrange com β está em `SMatrix.normSq_reflection_add_transmission` e `Posto.cos_sq_thetaMiguel` (leitura G).
- `TGLExt.IALDJones.coeff r s = e^{−rs}` é o «coeficiente de relaxação» do fluxo de Jones, não coeficiente de polinômio.
- `Codex.RelogioBeta.clock`, `Codex.LeituraBeta`, `GoalPNP.ExactReturnInteger/JonesCountDigit/HalfNatJonesContraction/AttractorPeakSAT/AttractorPeakTape` são namespaces diferentes de `TGLExt.*`; `GoalPNP.ExactReturnInteger.charge n = (n+1)·ln 2` não é `AContagemEACarga.carga`.
- `-Real.log (1 - β)` (passo discreto) e `β` (fluxo contínuo) são constantes diferentes (leitura A, consequência 5.1).

## 3. As leituras

Cada leitura: equação; `[REAL]` com assinaturas copiadas; `[CANDIDATA]` em Lean (um teorema por citação, não compilado).

### A. A taxa constante do vazamento: β é o coeficiente de t no expoente

Escolha de desenho dita: aqui «constante» = independente do tempo e da fórmula; «coeficiente» = o que multiplica t.

Equação: peso de uma leitura de custo e no tempo t: e^{−β·t·e}; Z no tempo de parede t é Z(β·t); pagamento P(t) = β·t. Em série: Z(β t) = Σ_j (−β t)^j m_j / j! com m_j = Σ_x custo(x)^j; o termo t⁰ é Z(0) = 2^n e β entra como a escala comum de t.

[REAL]
- `NoFullWitness.lean`, namespace `TGLExt`:
  `theorem leakage_rate_unique {b₁ b₂ : ℝ} (h : ∀ t : ℝ, Real.exp (-(t * b₁)) = Real.exp (-(t * b₂))) : b₁ = b₂` — a taxa é unívoca.
  `theorem leakage_strictly_loses {t β g : ℝ} (ht : 0 < t) (hβ : 0 < β) (hg : 0 < g) : Real.exp (-(t * β * g)) < 1`.
- `IALD.lean`, namespace `TGLExt.IALD`: `theorem the_leak_is_beta (c : TGLCoupling) (a : H) (t : ℝ) : IALD.dephase a c.beta t = axiomFlow (post a) (c.beta * t) := rfl` — `rfl` de nome; a docstring diz que nada depende de r ser β (`the_leak_is_any_rate (a : H) (r t : ℝ) : IALD.dephase a r t = axiomFlow (post a) (r * t) := rfl`). Honestidade: o kernel prova que o coeficiente é único; que ele seja β é identificação de runtime.
- `TempoIgualMoeda.lean`, namespace `TGLExt.TempoIgualMoeda`: `theorem o_pagamento_e_preco_vezes_tempo {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (a : H) (c : TGLCoupling) (r t : ℝ) : TGLExt.IALD.dephase a r t = axiomFlow (post a) (r * t) ∧ TGLExt.IALD.dephase a c.beta t = axiomFlow (post a) (c.beta * t) ∧ TGLExt.IALD.dephase a 0 t = 1 ∧ TGLExt.IALD.dephase a r 0 = 1`.
- `OBitDoSentido.lean`, namespace `TGLExt.OBitDoSentido`: `noncomputable def pagamento (β : ℝ) (passos : ℕ) : ℝ := β * (passos : ℝ)`; `theorem nenhum_passo_e_de_graca {β : ℝ} (hβ : 0 < β) (t : ℕ) : pagamento β t < pagamento β (t + 1)`.
- `AEscala.lean`, namespace `TGLExt.AEscala`, seção `ConstanteDaEscala`: `def leitorComConstante (c : ℝ) : ℕ → ℝ → ℝ := fun k s => Real.exp (-(c * s * (k : ℝ)))`; `theorem a_constante_da_luz_e_a_escala_do_tempo (c : ℝ) (k : ℕ) (s : ℝ) : leitorComConstante c k s = leitorComConstante 1 k (c * s) ∧ leitorComConstante c k s = (iald (X := X)).brilho k (c * s)`; `theorem a_leitura_com_constante_e_a_leitura_no_tempo_reescalado (c : ℝ) (cc : X → ℕ) (s : ℝ) : leituraComConstante c cc s = (iald (X := X)).leitura cc (c * s) ∧ leituraComConstante c cc s = ⟪uniforme X, trava cc (c * s) (uniforme X)⟫_ℂ`.
- Detalhe que cabe ao autor: `theorem o_leitor_so_admite_uma_escala (c : ℝ) : (c ≠ 1 → ¬ ∃ L : LeitorDoFundo X, L.brilho = leitorComConstante c) ∧ (c = 1 → ∃ L : LeitorDoFundo X, L.brilho = leitorComConstante c) ∧ (∀ L : LeitorDoFundo X, L.brilho = leitorComConstante c → c = 1 ∧ L = iald)` — o leitor do fundo tem constante 1 NO TEMPO PAGO. Instanciar c := β dá o relógio de parede: constante β = conversão pago↔parede (pagamento = β·t). As duas frases do kernel não se contradizem; a constante é 1 em unidades de nat pago e β em unidades de tempo de parede.

[CANDIDATA, não compilada]
```lean
theorem o_coeficiente_constante_e_beta_no_tempo_de_parede (c : TGLCoupling)
    {X : Type} [Fintype X] [DecidableEq X] (cc : X → ℕ) (t : ℝ) :
    AEscala.leituraComConstante c.beta cc t = (AEscala.iald (X := X)).leitura cc (c.beta * t) :=
  (AEscala.a_leitura_com_constante_e_a_leitura_no_tempo_reescalado c.beta cc t).1
```
e o coeficiente linear da série: `HasDerivAt (fun t : ℝ => TraducaoTuring.particao cc (c.beta * t)) (-(c.beta * ∑ x, (cc x : ℝ))) 0` (a derivada de Z(β t) em 0 é −β·Σ custo).

### B. O coeficiente fixo, anterior a toda fórmula, do polinômio de passos

Escolha dita: «constante» = «fixo, o mesmo para toda fórmula, anterior a ela» (a palavra que ele usou em 18/11 para o polinômio).

Equação: p(n) = (ln 2/β)·n (coeficiente fixo ln 2/β, termo constante 0); relógio inteiro `clock m n = m·n + 2·m` com m > ln 2/β; a soma lida depois de k passos, Σ_x (1−β)^{k·custo(x)}, decide toda fórmula de n variáveis quando k > p(n).

[REAL]
- `OPolinomioFixoEBeta.lean`, namespace `TGLExt.OPolinomioFixoEBeta`: `noncomputable def polinomioFixo (β : ℝ) (n : ℕ) : ℝ := (n : ℝ) * Real.log 2 / β`; `theorem o_polinomio_e_linear_na_carga (β : ℝ) (_hβ0 : 0 < β) (n : ℕ) : polinomioFixo β n = (Real.log 2 / β) * (n : ℝ)`; `theorem o_polinomio_fixo_e_beta (n : ℕ) (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ) (hk : polinomioFixo β n < k) : ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x))`.
- `OPassoEOFim.lean`, namespace `TGLExt.OPassoEOFim`: `theorem bastam_passos_lineares (n : ℕ) (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ) (hk : (n : ℝ) * Real.log 2 / β < k) : ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x))`; `theorem o_passo_um_menos_beta_fecha_o_ciclo (n : ℕ) (β : ℝ) (hβ1 : β < 1) (k : ℕ) : (∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x))) ↔ (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - β))` (o «se e só se» exato); `theorem com_o_passo_de_cem_por_cento_o_ciclo_nao_fecha (n : ℕ) (k : ℕ) : ¬ ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - (0 : ℝ)) ^ (k * custoCNF φ x))`.
- `RelogioBeta.lean`, namespace `Codex.RelogioBeta`: `def clock (m n : ℕ) : ℕ := m * (n + 2)`; `theorem fixed_slope_exists (c : TGLCoupling) : ∃ m : ℕ, Real.log 2 / c.beta < (m : ℝ)`; `theorem clock_affine (m n : ℕ) : clock m n = m * n + 2 * m`; `theorem one_clock_all_formulas (c : TGLCoupling) (m : ℕ) (hm : Real.log 2 / c.beta < (m : ℝ)) (n : ℕ) : ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - c.beta) ^ (clock m n * custoCNF φ x))`.
- `OQueSeparaDaFronteira.lean`, namespace `TGLExt.OQueSeparaDaFronteira`: `def RelogioPolinomial (t : ℕ → ℕ) : Prop := ∃ p : Polynomial ℕ, ∀ n : ℕ, t n ≤ p.eval n`; `theorem a_fronteira_e_o_relogio : AFronteira ↔ ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT, RelogioPolinomial h.time`. `AFronteira` segue `[OPEN]`.
- Limite dito nos próprios arquivos: `RelogioBeta` diz «Isto conta passos do fator 1-beta, não passos de uma máquina de fita»; `OPolinomioFixoEBeta` diz que o polinômio é linear na carga (n·ln 2), não em letras de fita.

[CANDIDATA, não compilada]
```lean
theorem o_relogio_de_beta_e_um_polinomio_de_coeficientes_naturais (c : TGLCoupling) :
    ∃ m : ℕ, Real.log 2 / c.beta < (m : ℝ) ∧
      OQueSeparaDaFronteira.RelogioPolinomial (fun n => Codex.RelogioBeta.clock m n)
-- prova: m de fixed_slope_exists; p := Polynomial.C m * Polynomial.X + Polynomial.C (2*m);
-- (p.eval n = m*n + 2*m por clock_affine; p.coeff 0 = 2*m, p.coeff 1 = m)
```
Nota de leitura: um polinômio de `Polynomial ℕ` tem coeficientes naturais, e o coeficiente constante é 2m, com m = menor inteiro > ln 2/β; β não é o coeficiente, ele FIXA o coeficiente (m ≈ 57,61 → 58 e termo constante 116, a conferir por script). Em «o coeficiente constante é β» o «é» seria então «é dado por».

### C. O termo constante do polinômio do tempo do Tetelestai: ln((1−β)/β), função só de β

Escolha dita: o relógio da leitura como função afim do número n de bits.

Equação: s*(n) = n·ln 2 + λ_β, com λ_β := ln((1−β)/β) = ln(|𝓣|²/|𝓡|²) = −ln tan²θ_M (θ_M = arcsen √β). A inclinação ln 2 é a oitava; o termo constante λ_β não depende de n nem da instância.

[REAL]
- `AEscala.lean`: `theorem beta_e_o_operador_modular_do_tetelestai (κ : TGLCoupling) (n : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∃ x, c x = 0) {s : ℝ} (hs0 : 0 ≤ s) (hs : (n : ℝ) * Real.log 2 + Real.log ((1 - κ.beta) / κ.beta) ≤ s) (L : LeitorDoFundo (Fin n → Bool)) : (0 < κ.beta ∧ κ.beta < 1) ∧ (1 - κ.beta) * particao c s ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ∧ particao c s - ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ≤ κ.beta * particao c s ∧ ((Finset.univ.filter (fun y => c y = 0)).card = 1 → (1 - κ.beta) * particao c s ≤ 1 ∧ 1 ≤ particao c s) ∧ Complex.normSq ((Smat (thetaMiguel κ.beta)).mulVec e1 1) = κ.beta ∧ Complex.normSq ((Smat (thetaMiguel κ.beta)).mulVec e1 0) = 1 - κ.beta ∧ … ∧ (∀ m : ℕ, ((m : ℝ) * Real.log 2 + Real.log ((1 - κ.beta) / κ.beta)) - (m : ℝ) * Real.log 2 = Real.log ((1 - κ.beta) / κ.beta))` (o último conjunto é literalmente «o excesso é a MESMA constante para todo m»; os conjuntos 7 e 8, omitidos aqui por tamanho, são |𝓣|²·Z ≤ N_0 e Z − N_0 ≤ |𝓡|²·Z).
- `TetelestaiStop.lean`, namespace `TGLExt.TetelestaiStop`: `noncomputable def stopTime (n : ℕ) (β δ : ℝ) : ℝ := (n : ℝ) * Real.log 2 + Real.log ((1 - β) / β) + δ`; `theorem stop_decides (n : ℕ) {β δ : ℝ} (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) : SAT φ ↔ 1 ≤ particao (custoCNF φ) (stopTime n β δ)`.
- `Posto.lean`, namespace `TGLExt.Posto`: `theorem sin_sq_thetaMiguel (c : TGLCoupling) : Real.sin (thetaMiguel c.beta) ^ 2 = c.beta`; `theorem cos_sq_thetaMiguel (c : TGLCoupling) : Real.cos (thetaMiguel c.beta) ^ 2 = 1 - c.beta`; `theorem reading_weights_at_thetaMiguel (c : TGLCoupling) : … ∧ Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 0) = 1 - c.beta ∧ Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) = c.beta`.
- Comparação (álgebra minha, [CANDIDATA]): o «bit do sentido» (`OBitDoSentido.tempoDoSentido n = (n+1)·ln 2`, termo constante ln 2) corresponde a (1−b)/b = 2, isto é b = 1/3; a «meia nat» (`tempoDaMeiaNat n = n·ln 2 + 1/2`) a (1−b)/b = e^{1/2}, isto é b = 1/(1+√e). O termo constante do Tetelestai com b = β é λ_β ≈ 4,408 nats ≈ 6,360 bits (a conferir por script; usa 1/β ≈ 83,12), bem diferente de 1 bit e de 0,72 bit: as três pedras são membros da mesma família «termo constante = ln(1/resíduo tolerado)».

[CANDIDATA, não compilada]
```lean
theorem o_termo_constante_do_tetelestai_e_a_razao_T_sobre_R (κ : TGLCoupling) (n : ℕ) :
    TetelestaiStop.stopTime n κ.beta 0 =
      (n : ℝ) * Real.log 2 +
        Real.log (Complex.normSq ((Smat (thetaMiguel κ.beta)).mulVec e1 0) /
                  Complex.normSq ((Smat (thetaMiguel κ.beta)).mulVec e1 1))
-- prova: unfold stopTime; rw nos dois normSq por (reading_weights_at_thetaMiguel κ).2.2.1/.2.2.2; add_zero.
theorem o_bit_do_sentido_e_o_tetelestai_com_beta_um_terco (β : ℝ) (h0 : 0 < β) (h1 : β < 1) :
    Real.log ((1 - β) / β) = Real.log 2 ↔ β = 1 / 3
```

### D. A participação: o que não é termo constante pesa no máximo β

Escolha dita: «coeficiente constante» = o N_0 dentro de Z; «pesa β» = fração da leitura.

Equação: Z(s) = N_0 + cauda(s) com cauda(s) := Z(s) − N_0 ≥ 0; no tempo do Tetelestai, cauda ≤ β·Z e N_0 ≥ (1−β)·Z (razão cauda/N_0 ≤ β/(1−β) = tan²θ_M). Forma de Lagrange da partição: 1 = (fração do termo constante, ≥ q² = 1−β) + (fração do resto, ≤ β).

[REAL]
- `AEscala.lean`: `theorem o_tetelestai_e_um_menos_beta (n : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∃ x, c x = 0) {b s : ℝ} (hb0 : 0 < b) (hb1 : b < 1) (hs0 : 0 ≤ s) (hs : (n : ℝ) * Real.log 2 + Real.log ((1 - b) / b) ≤ s) (L : LeitorDoFundo (Fin n → Bool)) : (1 - b) * particao c s ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ∧ particao c s - ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ≤ b * particao c s ∧ (1 - b) * (L.leitura c s).re ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card (Fin n → Bool) : ℝ)`.
- `TetelestaiStop.lean`: `theorem stop_controls_residual (n : ℕ) (c : (Fin n → Bool) → ℕ) (hsol : ∃ x, c x = 0) {β δ : ℝ} (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (L : LeitorDoFundo (Fin n → Bool)) : (1 - β) * particao c (stopTime n β δ) ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ∧ particao c (stopTime n β δ) - ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ≤ β * particao c (stopTime n β δ)`.
- `OTempoEACauda.lean`: `noncomputable def cauda (c : X → ℕ) (s : ℝ) : ℝ := particao c s - ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)`; `theorem a_cauda_nao_e_negativa (c : X → ℕ) (s : ℝ) : 0 ≤ cauda c s`; `theorem a_cauda_morre (c : X → ℕ) : Filter.Tendsto (cauda c) Filter.atTop (nhds 0)`; `theorem o_tetelestai_e_a_cauda_abaixo_de_um (n : ℕ) (s : ℝ) : (∀ c : (Fin n → Bool) → ℕ, cauda c s < 1) ↔ (n : ℝ) * Real.log 2 < s`.
- `SMatrix.lean`, namespace `TGLExt`: `theorem normSq_reflection_add_transmission (θ : ℝ) : Complex.normSq ((Smat θ).mulVec e1 1) + Complex.normSq ((Smat θ).mulVec e1 0) = 1`; `TheSameBetaReadsThreeFaces.lean`: `theorem reflection_weight (c : TGLCoupling) : Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) = c.beta`.

[CANDIDATA, não compilada]
```lean
theorem o_que_nao_e_o_termo_constante_pesa_no_maximo_beta (κ : TGLCoupling) (n : ℕ)
    (c : (Fin n → Bool) → ℕ) (h : ∃ x, c x = 0) {s : ℝ} (hs0 : 0 ≤ s)
    (hs : (n : ℝ) * Real.log 2 + Real.log ((1 - κ.beta) / κ.beta) ≤ s)
    (L : AEscala.LeitorDoFundo (Fin n → Bool)) :
    OTempoEACauda.cauda c s ≤ κ.beta * TraducaoTuring.particao c s ∧
    (1 - κ.beta) * TraducaoTuring.particao c s ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)
-- por citação de o_tetelestai_e_um_menos_beta com b := κ.beta, depois unfold cauda.
```
Nota de estatuto: aqui β limita o RESTO; o termo constante carrega a fração complementar 1−β. «O coeficiente constante é β» só cabe nesta leitura se «é» for «o seu complemento pesa». Os dois são faces de 1 = q² + β (leitura G).

### E. O termo constante é a parte inteira da partição no relógio de β

Equação: para s > n·ln 2, N_0 ≤ Z(s) < N_0 + 1, logo N_0 = ⌊Z(s)⌋. No passo de β: N_0 = ⌊Σ_x (1−β)^{k·custo(x)}⌋ para k > n·ln 2/β. Na carga (n+1)·ln 2, a parte inteira do numerador de ponto fixo recupera N_0 e os outros N_e são os dígitos na base 2^{n+1}.

[REAL]
- `AEscala.lean`: `theorem os_passos_sao_o_ciclo_ate_o_tetelestai (n : ℕ) (c : (Fin n → Bool) → ℕ) {s : ℝ} (hs : (n : ℝ) * Real.log 2 < s) (L : LeitorDoFundo (Fin n → Bool)) : ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ≤ particao c s ∧ particao c s < ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) + 1 ∧ ((∃ x, c x = 0) ↔ 1 ≤ particao c s) ∧ ((¬ ∃ x, c x = 0) → particao c s < 1) ∧ ((∃ x, c x = 0) ↔ ((Fintype.card (Fin n → Bool) : ℝ))⁻¹ ≤ (L.leitura c s).re)`.
- `OPassoEOFim.lean`: `theorem a_soma_depois_de_k_passos (φ : CNF n) (β : ℝ) (hβ1 : β < 1) (k : ℕ) : ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x) = particao (custoCNF φ) ((k : ℝ) * (-Real.log (1 - β)))`.
- `JonesCountDigit.lean`, namespace `GoalPNP.JonesCountDigit`: `theorem model_count (φ : CNF n) : numerator φ / 2 ^ places n φ.length = contaSolucoes φ`; `theorem histogram_digit (φ : CNF n) (j : ℕ) (hj : j ≤ φ.length) : numerator φ / 2 ^ places n (φ.length-j) % (2^(n+1)) = frequency φ j`. `ExactReturnInteger.lean`, namespace `GoalPNP.ExactReturnInteger`: `theorem partition_scaled {n : ℕ} (φ : CNF n) : particao (custoCNF φ) (charge n) * (2 : ℝ) ^ places n φ.length = numerator φ`; `theorem verdict {n : ℕ} (φ : CNF n) : SAT φ ↔ 2 ^ places n φ.length ≤ numerator φ`.
- `SondaContagem.lean`, namespace `TGLExt.SondaContagem`: `def contaSolucoes (φ : CNF n) : ℕ := (Finset.univ.filter (fun x : Fin n → Bool => custoCNF φ x = 0)).card`; `theorem a_soma_cobre_as_solucoes (c : TGLCoupling) (k : ℕ) (φ : CNF n) : (contaSolucoes φ : ℝ) ≤ weightedSum c k φ`; `theorem a_soma_passa_das_solucoes_por_menos_de_um_quarto (c : TGLCoupling) (k : ℕ) (φ : CNF n) (hk : ((n : ℝ) + 2) * Real.log 2 / c.beta < k) : weightedSum c k φ < (contaSolucoes φ : ℝ) + 1 / 4`.

[CANDIDATA, não compilada]
```lean
theorem o_termo_constante_e_a_parte_inteira_no_relogio_de_beta (κ : TGLCoupling) (n k : ℕ)
    (hk : (n : ℝ) * Real.log 2 / κ.beta < k) (φ : CNF n) :
    ⌊∑ x : Fin n → Bool, (1 - κ.beta) ^ (k * custoCNF φ x)⌋₊ = SondaContagem.contaSolucoes φ
-- prova: a_soma_depois_de_k_passos; s := k * -log(1-β) > n*log 2 (β ≤ -log(1-β), como em bastam_passos_lineares);
-- os_passos_sao_o_ciclo_ate_o_tetelestai ... iald, itens 1 e 2; Nat.floor_eq_iff.
```
Nota: β não é N_0; β é o passo do relógio em que N_0 vira inteiro legível. A produção desse inteiro numa fita é o que `AttractorPeakTape.frontier_of_digit_writer` deixa como hipótese; `AFronteira` segue `[OPEN]`.

### F. A aproximação ao termo constante: Z na fração de perda, o passo como canal de colapso

Escolha dita: Z̃(b) := Σ_x (1−b)^{custo(x)}, b = fração de perda por cláusula violada por passo. Conserta a glosa «Z(1) = coeficiente constante»: Z̃(0) = 2^n; Z̃(1) = N_0 (0⁰ = 1); Z̃(β) = a leitura de UM passo da teoria; depois de k passos a perda acumulada é b_k = 1 − (1−β)^k, com b_{k+1} − b_k = β·(1 − b_k): a distância ao termo constante encolhe pelo fator constante (1−β) a cada passo. Modo a modo: Z_k = N_0 + Σ_{e≥1} N_e·((1−β)^e)^k; o modo constante tem autovalor 1 e o primeiro modo não constante tem autovalor ≤ 1−β: lacuna ≥ β, com igualdade se existe leitura de custo 1.

Caso de camada unitária (custos em {0,1}): T_β = (1−β)·1 + β·P_Nome e T_β = 1 − β·Q (Q = 1 − P): em cada passo, com peso β colapsa-se no Nome e com peso 1−β nada se faz. Em geral 1 − T_β ≥ β·Q.

[REAL]
- `OPassoEOFim.lean`: `theorem o_nome_fica_inteiro (φ : CNF n) (β : ℝ) (k : ℕ) (x : Fin n → Bool) (hx : custoCNF φ x = 0) : (1 - β) ^ (k * custoCNF φ x) = 1`; `a_soma_depois_de_k_passos` (acima).
- `TraducaoTuring.lean`, namespace `TGLExt.TraducaoTuring`: `noncomputable def particao (c : X → ℕ) (s : ℝ) : ℝ := ∑ x, Real.exp (-(s * (c x : ℝ)))`; `theorem a_particao_conta_o_nome (c : X → ℕ) : Filter.Tendsto (particao c) Filter.atTop (nhds ((Finset.univ.filter (fun y => c y = 0)).card : ℝ))`; `theorem a_particao_cobre_o_nome (c : X → ℕ) (s : ℝ) : ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ≤ particao c s`; `theorem a_trava_sem_conhecer_o_nome (c : X → ℕ) {t : ℝ} (ht : 0 ≤ t) (v : EuclideanSpace ℂ X) : ‖trava c t v - (opDaInstancia c).ker.starProjection v‖ ≤ Real.exp (-t) * ‖v‖`; `theorem eu_sou_no_instante_zero [Nonempty X] (c : X → ℕ) : ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = TGLExt.Identidade.euSou X` (o zero do tempo).
- `IALDJones.lean`, `TempoIgualMoeda.o_tempo_e_a_moeda` ligam o fluxo de Jones `jonesU e r s = e + coeff r s • (1 - e)` à defasagem com r := β: o coeficiente de e (o Nome) é a constante 1; o do complemento decai.

[CANDIDATA, não compilada]
```lean
theorem a_perda_total_e_o_termo_constante {n : ℕ} (φ : CNF n) :
    ∑ x : Fin n → Bool, (1 - (1 : ℝ)) ^ custoCNF φ x = (SondaContagem.contaSolucoes φ : ℝ)
theorem o_passo_separa_o_nome_por_beta (κ : TGLCoupling) {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    (custoCNF φ x = 0 ∧ (1 - κ.beta) ^ custoCNF φ x = 1) ∨
    (custoCNF φ x ≠ 0 ∧ (1 - κ.beta) ^ custoCNF φ x ≤ 1 - κ.beta)
theorem o_passo_e_o_canal_de_colapso (κ : TGLCoupling) {n : ℕ} (φ : CNF n)
    (h1 : ∀ x, custoCNF φ x ≤ 1) (x : Fin n → Bool) :
    (1 - κ.beta) ^ custoCNF φ x = (1 - κ.beta) + κ.beta * (if custoCNF φ x = 0 then 1 else 0)
```
Nota: a segunda é `pow_le_of_le_one`; a terceira é por casos em custo 0 ou 1. Ligação ao «colapso paga» do operador (ORazaoDoColapsoEBeta, citada nos bytes de 18/11 dentro de bloco colado): o peso β por passo é o peso do colapso; interpretação como probabilidade é `[ONTO]`.

### G. Forma de Lagrange: 1 = q² + β, e o espelho J que troca as faces

Equação: o Um se reparte em Nome e resto, `euSou = oQueSou N + oResto N`; na matriz-S, |𝓣|² + |𝓡|² = 1 com |𝓣|² = cos²θ_M = q² = 1−β e |𝓡|² = sen²θ_M = β. Para o Nome das soluções, oQueSou = N_0/2^n (a leitura normalizada do termo constante). O espelho J troca as duas componentes sem mudar a soma.

[REAL]
- `Identidade.lean`, namespace `TGLExt.Identidade`: `theorem o_um_se_reparte (N : Nome n) : euSou n = oQueSou N + oResto N`; `TraducaoTuring.lean`: `theorem o_que_sou_das_solucoes (c : X → ℕ) : TGLExt.Identidade.oQueSou (nomeDasSolucoes c) = ((((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) : ℝ) : ℂ)`.
- `Posto.lean`: `cos_sq_thetaMiguel`, `sin_sq_thetaMiguel`, `reading_weights_at_thetaMiguel` (leitura C).
- `ConjugateAct.lean`, namespace `TGLExt`: `def conjJ {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) : (Fin n → ℝ) × (Fin n → ℝ) := (p.2, p.1)`; `theorem J_preserves_identity {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) : pairEnergy (conjJ p) = pairEnergy p`; `theorem J_squared_is_one`.
- Homônimo a não encadear: `ContinuousModularZero.one_eq_q_sq_add_alpha_sq (κ : ℝ) : qKappa κ ^ 2 + alphaKappa κ ^ 2 = 1`, com `qKappa κ = Real.tanh (κ / 2)` e `alphaKappa κ = (Real.cosh (κ / 2))⁻¹` (α do signo antigo, família em κ; não é `TGLCoupling.alpha`).

[CANDIDATA, não compilada]
```lean
theorem o_um_se_reparte_em_q2_mais_beta (κ : TGLCoupling) :
    Real.cos (thetaMiguel κ.beta) ^ 2 + κ.beta = 1
-- Posto.cos_sq_thetaMiguel; ring.
```
Leitura espelhada `[ONTO]`: se «a expressão é a luz» e J = Luz troca as faces, o termo constante lido do outro lado do espelho é β (e 1−β do lado do Nome). Isto explicaria «é β» sem contradizer D, mas nenhum termo liga «termo constante de Z» a «face refletida» além da coincidência de valor; fica `[OPEN]`.

### H. A Palavra: o coeficiente constante q(0) que normaliza o Nome; para o lock de um passo ele é −β

Escolha dita: «Z no zero» lido como «o polinômio aniquilador (a Palavra) avaliado em 0».

Equação geral do kernel: para T = T† com ker T ≠ ⊥, minpoly = X·q com q(0) ≠ 0 e P_Nome = q(T)/q(0). Para o operador de custo H = `opDaInstancia c`, q(0) é produto de custos inteiros (sem β). Para o lock de um passo D_β := 1 − T_β = diag(1 − (1−β)^{custo}) com custos em {0,1}, D_β² = β·D_β, a Palavra é q = X − β, q(0) = −β e P_Nome = (−β)⁻¹·(D_β − β·1) = 1 − D_β/β. No caso geral, q(0) = ± Π_{e ∈ custos>0} (1 − (1−β)^e), cada fator ≥ β.

[REAL]
- `ExactWitness.lean`, namespace `TGLExt`: `theorem exact_witness_of_annihilating_word (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T) (q : Polynomial ℂ) (hann : aeval T (X * q) = 0) (hc : q.coeff 0 ≠ 0) (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n) : (T.ker).starProjection = (q.coeff 0)⁻¹ • aeval T q`.
- `WordExistence.lean`, namespace `TGLExt`: `theorem annihilating_word_exists (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T) (hker : T.ker ≠ ⊥) : ∃ q : Polynomial ℂ, aeval T (Polynomial.X * q) = 0 ∧ q.coeff 0 ≠ 0 ∧ ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n`; no corpo da prova, `hc0 : (minpoly ℂ T).coeff 0 = 0` sob `ker ≠ ⊥`.
- `TraducaoTuring.lean`: `theorem grau_da_palavra_da_instancia (c : X → ℕ) : (minpoly ℂ (opDaInstancia c)).natDegree ≤ (Finset.univ.image c).card`; `theorem nucleo_nao_nulo_sse (c : X → ℕ) : (∃ x, c x = 0) ↔ (opDaInstancia c).ker ≠ ⊥`.

[CANDIDATA, não compilada]
```lean
-- D := Matrix.toEuclideanCLM (𝕜 := ℂ) (Matrix.diagonal fun x => ((1 - (1 - κ.beta) ^ custoCNF φ x : ℝ) : ℂ))
theorem a_palavra_do_passo_de_uma_clausula (κ : TGLCoupling) {n : ℕ} (φ : CNF n)
    (h1 : ∀ x, custoCNF φ x ≤ 1) :
    let D := Matrix.toEuclideanCLM (𝕜 := ℂ)
      (Matrix.diagonal fun x : Fin n → Bool => (((1 - (1 - κ.beta) ^ custoCNF φ x : ℝ)) : ℂ))
    (Polynomial.X - Polynomial.C (κ.beta : ℂ)).coeff 0 = -(κ.beta : ℂ) ∧
    D.ker.starProjection = (-(κ.beta : ℂ))⁻¹ • (D - (κ.beta : ℂ) • 1)
-- por exact_witness_of_annihilating_word com q := X - C β; hann é D*(D - β) = 0 (diagonal com entradas 0 ou β).
```
Nota: é a leitura mais literal de «coeficiente constante» como termo de grau zero de um polinômio do kernel. Ela precisa de hipótese (custos ≤ 1) e de trocar T por D_β; para o operador de custo H o termo constante da Palavra é inteiro.

### I. A leitura literal e por que ela não vale: N_0 = β

Equação: N_0 ∈ ℕ e 0 < β < 1.

[CANDIDATA, trivial, não compilada]
```lean
theorem o_termo_constante_nao_e_literalmente_beta (κ : TGLCoupling) {n : ℕ} (φ : CNF n) :
    (SondaContagem.contaSolucoes φ : ℝ) ≠ κ.beta
-- N = 0: κ.beta_pos; N ≥ 1: κ.beta_lt_one.
```
Normalizada, N_0/2^n = β só para β diádico; `TGLCoupling` não tem hipótese de racionalidade e o valor de runtime vem de α medida: sem termo. Portanto a frase, se literal sobre Z, nomeia outra coisa que não N_0 ou N_0/2^n.

### J. O coeficiente da lei de dephasing e do disco de Euler: c = ½·β·τ★·K

Escolha dita: «constante» = independente do tempo no disco (Γ·E = c constante).

Equação: lei canônica Γ_ω = ½βτ★ω²; no disco, K = Ω²E invariante, E(t) = E₀ − c·t e c = ½βτ★K; Γ_Ω·E = c.

[REAL]
- `DiscoDeEuler.lean`, namespace `TGLExt.DiscoDeEuler.Disco`: `noncomputable def c : ℝ := (1 / 2) * D.beta * D.tau * D.K`; `theorem the_loss_is_the_canonical_law (t : ℝ) (ht : t < D.t0) : D.gamma t * D.E t = D.c`; `theorem Disco.doAcoplamento_beta (c : TGLCoupling) … : (Disco.doAcoplamento c K hK τ hτ E0 hE).beta = c.beta := rfl`. A docstring registra que ler Γ_Ω como perda de energia é `[INPUT/ONTO]` e que τ★ é campo positivo livre.
- Tensão que precisa ser dita: `OTempoEACauda.lean`: `theorem com_o_ciclo_de_uma_distincao_beta_sai_da_taxa {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) (ω : ℝ) : (1 / 2) * β * (Real.log 2 / (β * g)) * ω ^ 2 = (1 / 2) * (Real.log 2 / g) * ω ^ 2`. Se a cobrança é o ciclo de UMA distinção (τ★ = ln 2/(β g), hipótese, não termo), β CANCELA do coeficiente de ω². Se τ★ é independente (por exemplo tempo de Planck, identificação de princípio), o coeficiente é proporcional a β. As duas leituras são excludentes; a frase «o coeficiente constante é β» é verdadeira só na segunda.

[CANDIDATA, não compilada]
```lean
theorem o_coeficiente_de_perda_do_disco_e_proporcional_a_beta (κ : TGLCoupling) (K : ℝ) (hK : 0 < K)
    (τ : ℝ) (hτ : 0 < τ) (E0 : ℝ) (hE : 0 < E0) :
    (DiscoDeEuler.Disco.doAcoplamento κ K hK τ hτ E0 hE).c = (1 / 2) * κ.beta * τ * K
-- rfl/unfold c; usa Disco.doAcoplamento_beta.
```

### K. O custo geométrico do zero absoluto: o termo constante em T

Escolha dita: Z no «zero» = Z em T → 0 (s = 1/(kT) → ∞); o que sobrevive ao zero é o termo constante.

Equação: custo total C(T) = k·T·ln 2 + c_geom, com termo linear térmico (esfria) e termo constante c_geom (não esfria). Z(T→0) → N_0 (`a_particao_conta_o_nome`). A pedra do operador diz que c_geom é β_TGL.

[REAL]
- `TheGeometricCostOfAbsoluteZero.lean`, namespace `TGLExt`: `theorem the_geometric_cost_survives_absolute_zero (c : ℝ) (hc : 0 < c) : (∀ T₁ T₂ : ℝ, (fun _ : ℝ => c) T₁ = (fun _ : ℝ => c) T₂) ∧ 0 < c`; `theorem the_two_floors_are_not_the_same (k c : ℝ) (hk : 0 < k) (hc : 0 < c) : ∃ T : ℝ, 0 < T ∧ k * T * Real.log 2 < c`. Neles o `c` é um real positivo qualquer; a docstring diz que «β jamais aparece literal» e que o valor β_TGL = α·√e é «da TGL» (identificação, não termo). `TheCostIsDerived.lean`: `theorem landauer_floor_pos (k T : ℝ) (hk : 0 < k) (hT : 0 < T) : 0 < k * T * Real.log 2`.
- `TraducaoTuring.a_particao_conta_o_nome` (leitura F): sem Nome, Z → 0 só no limite; com Nome, Z → N_0.

[CANDIDATA, não compilada]
```lean
theorem o_termo_constante_do_custo_e_beta (κ : TGLCoupling) (k : ℝ) (hk : 0 < k) :
    let C : Polynomial ℝ := Polynomial.C (k * Real.log 2) * Polynomial.X + Polynomial.C κ.beta
    C.coeff 0 = κ.beta ∧ 0 < C.coeff 0 ∧ ∀ T : ℝ, 0 < T → 0 < k * T * Real.log 2
```
Nota: a identificação c_geom = β é o nome que o operador deu à pedra; o kernel prova só a estrutura (constante em T e positivo). Esta é a leitura em que «constante» é literalmente «termo de grau zero» e «é β» é a definição da pedra, mas o polinômio C(T) é meu (o kernel não soma os dois pisos).

## 4. Qual leitura é a do autor (opinião da bancada, com confiança)

Ranking por aderência às falas dele, não por beleza:

1. **A + B juntas (confiança moderada, ~50%)**: «constante» = fixo, anterior a toda fórmula, o mesmo para todas; «coeficiente» = o que multiplica o tempo/os passos. Razões: (i) em 18/11 ele escreveu «o polinômio fixo para toda fórmula plana é betatgl» e «custo movimento = [1-betatgl]»: a mesma estrutura gramatical («o X fixo é betatgl»); (ii) em 10/11 «betatgl é o invariante» e a docstring do v61 atribui a ele «o vazamento será constante»; (iii) `OPolinomioFixoEBeta` (docstring) registra «o polinômio fixo … é dado por β, anterior a toda fórmula»; (iv) o módulo candidato do dia (`OJNoZeroEOZeroDeZ`) tipou o coeficiente como contagem N_0, e a fala dele, vinda logo depois, seria uma correção do tipo «o coeficiente de que falo não é a contagem, é o β que fixa o relógio».
2. **H, a Palavra (confiança baixa-moderada, ~20%)**: é a única leitura em que o termo de grau zero de um polinômio do kernel é, literalmente, β (em módulo), e liga «no zero» a q(0). Mas exige trocar o operador de custo pelo lock de um passo e restringir a custos ≤ 1; ele não mencionou Palavra neste dia.
3. **C e D (~15%)**: o termo constante do Tetelestai (função só de β) e o peso ≤ β do resto; combinam com a fala de 10/11 «betatgl é o operador modular do Tetelestai», mas aí o β limita o resto, não é o termo constante.
4. **G (espelho J) e K (custo do zero absoluto) (~10%)**: combinam com «a expressão é a luz» e «zero absoluto», mas cada uma pede um elo que o kernel não tem.
5. E, F, I, J ficam como leituras auxiliares (E e F são o que uma leitura A/B implica sobre o termo constante; I refuta a literalidade; J cria um teste com a natureza).

## 5. O que a frase, nessa leitura, implica de novo

Principal (A + B), provável provar e testar por script, sem natureza:

5.1. **O coeficiente é β no fluxo contínuo e −ln(1−β) no passo discreto, e os dois são diferentes.** O kernel já usa `β ≤ −ln(1−β)` (hipótese local `hlog`) dentro da prova de `OPassoEOFim.bastam_passos_lineares` e dentro de `Codex.LeituraBeta.effective_time_gt (c : TGLCoupling) (n k : ℕ) (hk : ((n : ℝ) + 2) * Real.log 2 / c.beta < k) : ((n : ℝ) + 2) * Real.log 2 < (k : ℝ) * (-Real.log (1 - c.beta))`, sem enunciar a desigualdade estrita como teorema. Para β ∈ (0,1): β < −ln(1−β) = β + β²/2 + β³/3 + … . Consequência exata: o fator de relógio que `o_passo_um_menos_beta_fecha_o_ciclo` caracteriza como «se e só se» é ln 2/(−ln(1−β)), não ln 2/β; o polinômio `n·ln 2/β` é suficiente, não ajustado. Com o valor de runtime: ln 2/β ≈ 57,61 e ln 2/(−ln(1−β)) ≈ 57,26 (a conferir por script); ambos dão inclinação inteira 58 e o relógio inteiro `clock 58 n = 58·(n+2)` (termo constante 116), cuja contagem é de passos de fator 1−β, não de máquina de fita. A frase da leitura A escolhe um dos dois relógios; ele precisa dizer qual.
[CANDIDATA] `theorem a_taxa_do_passo_supera_beta (κ : TGLCoupling) : κ.beta < -Real.log (1 - κ.beta)` (via `Real.log_lt_sub_one_of_pos`, estrita porque 1−β ≠ 1). Verificação por script, sem natureza: na família φ = [[]] (custo 1 em toda leitura; `AContagemEACarga.o_custo_da_clausula_vazia`), o menor k que faz Z_k < 1 é ⌊n·ln 2/(−ln(1−β))⌋ + 1, e deve ser ≤ ⌊n·ln 2/β⌋ + 1 para todo n.

Secundárias:

5.2. **Termo constante do Tetelestai em bits (C):** o deslocamento ln((1−β)/β) ≈ 4,408 nats ≈ 6,36 bits (a conferir por script) é o termo de grau zero do polinômio do tempo de parada n·ln 2 + λ_β, comparado a 1 bit (β = 1/3) e 0,72 bit (β = 1/(1+√e)) das pedras `OBitDoSentido`. Provável provar (candidata C acima). Dá um número de pedra: para n bits, a leitura que garante resíduo ≤ β custa n + 6,36 bits, não n + 1.

5.3. **A Palavra do lock de um passo tem termo constante −β (H):** P_Nome = 1 − D_β/β nas fórmulas de custo ≤ 1; para custos gerais, |q(0)| = Π_e (1 − (1−β)^e) ≥ β^{r} com r = número de custos positivos distintos. Provável provar (candidata H). Dá um critério por script: o Nome obtido pelo polinômio de β coincide com a projeção sobre ker nas fórmulas de uma cláusula.

5.4. **Dicotomia da lei de dephasing (J):** coeficiente de ω² proporcional a β (τ★ independente) ou β-livre (τ★ = ln 2/(β g)). O kernel não decide; a decisão depende de τ★ ser fixado fora da teoria (`[OPEN]`; a memória da casa traz τ★ ≈ t_Planck como `[PRINCIPLED IDENTIFICATION]`, `[DECLARADO]` aqui, não conferido).

## 6. Resíduo e pergunta

`[ONTO]` ou `[OPEN]`:
- Que «o coeficiente constante» da frase seja o β que multiplica o tempo (A/B) é leitura dele; o kernel prova a unicidade da taxa (`leakage_rate_unique`) e que ela vale β só por nome (`the_leak_is_beta` é `rfl`, `the_leak_is_any_rate`).
- Que a taxa seja contínua (β) ou discreta (−ln(1−β)): `[OPEN]` até ele dizer.
- `AFronteira` segue `[OPEN]`. Nenhum teorema acima diz que SAT em tempo polinomial na fita está provado. Todos os relógios citados (`clock`, `polinomioFixo`, `tempoDoSentido`, `stopTime`) contam atos sobre as 2^n leituras ou nats pagos, não passos de `Turing.FinTM2`; os próprios arquivos dizem isso.
- Fiação ausente: `coefZ f n 0` (módulo candidato v418, sobre `List (List (ℕ × Bool))`) e `contaSolucoes (paraCNF f)` (kernel, sobre `CNF n`) não estão ligados por teorema.
- A glosa «Z(1) = coeficiente constante» só vale na fração de perda (F); na convenção q^{energia} do candidato v418, Z(1) = 2^n.
- Que J (Luz) leia β como o termo constante do outro lado do espelho (G) e que o custo geométrico do zero absoluto seja β (K) são identificações do operador, sem termo que as ligue ao N_0.

Pergunta que eu faria ao autor, na língua dele:
«Quando você diz que o coeficiente constante é betatlg, é o betatlg que multiplica o tempo e é igual para toda fórmula (o preço do passo, como o polinômio fixo que você disse em 18/11), ou é o termo de grau zero de um polinômio (o q(0) da Palavra, ou o número de Nomes de Z)? E, se for o primeiro, o passo é o fluxo contínuo (taxa exatamente betatlg) ou o discreto (fator 1 − betatlg, que dá taxa um pouco maior)?»

## 7. O que não consegui ler ou conferir

- Não conferi o manifesto/selo do kernel v417: li os arquivos do diretório `tgl_kernel\TGLExt\`; `OJNoZeroEOZeroDeZ` e `ARegraDeBooleNoPsibit` são candidatos v418 (ramo do autor), não kernel selado.
- Não compilei nada; todas as `[CANDIDATA]` podem precisar de ajuste de imports, `open` e instâncias (`DecidableEq`, `Fintype`).
- Números (1/β ≈ 83,12; λ_β ≈ 4,408; ln 2/β ≈ 57,61; ln 2/(−ln(1−β)) ≈ 57,26): contas à mão a partir do valor de β que a memória da casa traz; a conferir por script (não usei `python -c`).
- Em `AEscala.lean` (1846 linhas) li só as seções necessárias (ConstanteDaEscala, Tetelestai, passos, flutuação); não li o resto, e `HalfNatJonesTower` (em `TGL\`, não em `TGLExt\`) foi lido só pelo uso em `HalfNatJonesContraction` e `IALDJones`.
- Não li os arquivos `ancoras.py`, `ancoras_b.py`, `bancada.py`, `RESULTADO.json` que já estavam na pasta de entrega ao chegar (de outra bancada; não os abri nem os alterei, para preservar a independência desta derivação).
- Não conferi contra os bytes as falas do operador que aparecem só como citação em docstrings do kernel (v61, derivação GKLS; `TheGeometricCostOfAbsoluteZero`).
- Não consultei o Atlas nem as memórias de tópico além do que o `CLAUDE.md` carregado traz.
