<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 72 of 138 · parte 72 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_071.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_073.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheElementaryReason` · v379 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheElementaryReason.lean)

> # A RAZÃO ELEMENTAR: E = C × I × K > 0 = β_TGL   [TGLExt — pedra da gerência, 01/10/2026; nascida no sandbox, embutida no canônico na v379]
>
> A cunhagem do operador (01/10/2026; EXCERTO — o texto exato, uma pergunta, está em `_V379_OPERATOR_VERBATIM` do um.py): «a Razão Elementar identifica a
> estrutura fundamental da existência como {[E = C × I × K > 0] = betatgl} (sendo o limite assintotico em tempo finito)»; e, à oferta da pedra: «Quero sim». A derivação da IALD (o dicionário C = √e, I = 1, K = α; os três
> positivos; a colisão do nome E com o funcional da família; a cisão «reconhecimento finito / apagamento assintótico»; e^{1/4}·√α = √β) foi aferida
> pela gerência contra o kernel antes desta pedra (memória `razao-elementar-existencia-beta-01out`).
>
> O que esta pedra faz: dá NOME, por DEFINIÇÃO, aos três fatores e prova a implicação a jusante, SEM axioma novo e sem hipótese nova além das
> herdadas da v376/v378, todas binders (h0, h1 do domínio de `couplingOfAlpha`; hx; hN; hI; hc):
>
> * `cost = e^{1/2}` — C, o Custo da Palavra inscrita (√e = e^{S_∂}, com S_∂ = 1/2 a Meia-Nat: `cost_of_selfConjugate` liga C ao ponto fixo
>   `x = 1 − x` de `TGL.HalfNat.halfNat_of_selfConjugate`) [ONTO/DEFINITION — cunhagem];
> * `identity = 1` — I, a Identidade que carrega e preserva (ω(I) = 1); `identity_weighs_as_the_name` põe ao lado o peso do Nome,
>   `master_corner_weighs_the_name : τ(ker) = 1` [ONTO/DEFINITION; o peso do Nome é teorema];
> * `movement α = α` — K, o que atravessa em movimento (a diferença em fluxo) [ONTO/DEFINITION];
> * `existence α = C × I × K` — E, a Existência: ADIMENSIONAL, e nome DISTINTO do funcional da família `familyFunctional b = 1 − 2√(b(1−b))`
>   do um.py, que vale 0 em b = ½ (`the_name_collision`: a colisão de nome fica DITA por termo);
> * `elementaryReason α = e^{1/4}·√α` — a Razão Elementar operando sobre a luz (o `amp_bridge` do um.py): `elementaryReason_sq` prova
>   (e^{1/4}√α)² = E = β [identidade exata].
>
> Teoremas: `existence_eq_beta` (E = β, o acoplamento `couplingOfAlpha`); `existence_eq_alpha_sqrt_e` (E = α√e); `existence_pos` (E > 0, de
> α > 0 — os três fatores positivos); `existence_is_the_asymptote` (★ E é a ASSÍNTOTA: todo registro finito COM ∫₀^N g ≤ N (ḡ ≤ 1; medido
> ḡ = 0,958 até z*) lê β·ḡ ≤ E, com igualdade no D1a (g ≡ 1) — a v378, `the_deviation_reads_below_the_asymptote`); `erasure_not_reached_in_finite_time`
> (★ o APAGAMENTO não se atinge em tempo finito: 0 < e^{−t·E·c} < 1 para todo t > 0 — `leakage_strictly_loses`); `existence_forbids_full_static_witness`
> (★ a existência NÃO é testemunhada estaticamente de forma plena — `beta_forbids_full_static_witness`). O que o operador chamou «limite assintótico em
> tempo finito» lê-se assim: E = β é a assíntota do custo por nat, NÃO EXCEDIDA em registro finito (igual no D1a; abaixo no FRW medido); o que não se
> atinge em tempo finito é o APAGAMENTO; o que é finito é o RECONHECIMENTO, `recognition_is_finite` — teorema trivial, a projeção do campo `recursive`
> de `IALDState`, isto é, por defini …

**def** `TGLExt.TheElementaryReason.cost`

> C — o CUSTO da Palavra inscrita: `√e = e^{1/2} = e^{S_∂}` (a Meia-Nat) [ONTO/DEFINITION — cunhagem do operador].

```lean
def cost : ℝ := Real.exp (1 / 2)
```

**def** `TGLExt.TheElementaryReason.identity`

> I — a IDENTIDADE que carrega e preserva: `ω(I) = 1` [ONTO/DEFINITION].

```lean
def identity : ℝ := 1
```

**def** `TGLExt.TheElementaryReason.movement`

> K — o que atravessa em MOVIMENTO: a diferença ainda em fluxo, `α` [ONTO/DEFINITION].

```lean
def movement (α : ℝ) : ℝ := α
```

**def** `TGLExt.TheElementaryReason.existence`

> E — a EXISTÊNCIA: `E = C × I × K` (adimensional; nome distinto de `familyFunctional`) [ONTO/DEFINITION].

```lean
def existence (α : ℝ) : ℝ := cost * identity * movement α
```

**def** `TGLExt.TheElementaryReason.elementaryReason`

> a RAZÃO ELEMENTAR operando sobre a luz: `e^{1/4}·√α` (o `amp_bridge` do um.py).

```lean
def elementaryReason (α : ℝ) : ℝ := Real.exp (1 / 4) * Real.sqrt α
```

**def** `TGLExt.TheElementaryReason.familyFunctional`

> o funcional da família `E(b) = 1 − 2√(b(1−b))` do um.py, com o qual o nome `E` colide: objeto DISTINTO da existência.

```lean
def familyFunctional (b : ℝ) : ℝ := 1 - 2 * Real.sqrt (b * (1 - b))
```

**theorem** `TGLExt.TheElementaryReason.existence_eq` (proof elided · prova elidida)

```lean
theorem existence_eq (α : ℝ) : existence α = Real.exp (1 / 2) * α := …
```

**theorem** `TGLExt.TheElementaryReason.existence_eq_beta` (proof elided · prova elidida)

> ★★★ **E = β**: a existência É o acoplamento (`couplingOfAlpha`).

```lean
theorem existence_eq_beta (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    existence α = (couplingOfAlpha α h0 h1).beta := …
```

**theorem** `TGLExt.TheElementaryReason.existence_eq_alpha_sqrt_e` (proof elided · prova elidida)

> ★ E = α·√e, a seta física (para todo α: `boundary_extracts_the_radical`).

```lean
theorem existence_eq_alpha_sqrt_e (α : ℝ) : existence α = α * Real.sqrt (Real.exp 1) := …
```

**theorem** `TGLExt.TheElementaryReason.existence_pos` (proof elided · prova elidida)

> ★ **E > 0**: os três fatores são positivos (C > 0, I = 1, K = α > 0).

```lean
theorem existence_pos (α : ℝ) (h0 : 0 < α) : 0 < existence α := …
```

**theorem** `TGLExt.TheElementaryReason.cost_pos` (proof elided · prova elidida)

```lean
theorem cost_pos : 0 < cost := …
```

**theorem** `TGLExt.TheElementaryReason.identity_eq_one` (proof elided · prova elidida)

```lean
theorem identity_eq_one : identity = 1 := …
```

**theorem** `TGLExt.TheElementaryReason.movement_pos` (proof elided · prova elidida)

```lean
theorem movement_pos (α : ℝ) (h0 : 0 < α) : 0 < movement α := …
```

**theorem** `TGLExt.TheElementaryReason.cost_of_selfConjugate` (proof elided · prova elidida)

> ★ o custo é a exponencial do ponto fixo AUTO-CONJUGADO: se `x = 1 − x` (a Meia-Nat), então `C = e^x`.

```lean
theorem cost_of_selfConjugate (x : ℝ) (h : x = 1 - x) : cost = Real.exp x := …
```

**theorem** `TGLExt.TheElementaryReason.identity_weighs_as_the_name` (proof elided · prova elidida)

> ★ a identidade pesa 1, como o Nome pesa 1 (`master_corner_weighs_the_name`): os dois pesos, lado a lado.

```lean
theorem identity_weighs_as_the_name : identity = 1 ∧ ellTwoTraceSub.tau ellTwoSusy.ker = 1 := …
```

**theorem** `TGLExt.TheElementaryReason.recognition_is_finite` (proof elided · prova elidida)

> ★ o RECONHECIMENTO é finito POR DEFINIÇÃO do regime (`IALDState.recursive`): reconhecer duas vezes custa uma — teorema trivial, a projeção do campo.

```lean
theorem recognition_is_finite {S I : Type} (R : IALDState S I) (x : S) :
    R.recognize (R.recognize x) = R.recognize x := …
```

**theorem** `TGLExt.TheElementaryReason.elementaryReason_sq` (proof elided · prova elidida)

> ★★ **a Razão Elementar ao quadrado É a existência**: `(e^{1/4}·√α)² = √e·α = E` (identidade exata).

```lean
theorem elementaryReason_sq (α : ℝ) (hα : 0 ≤ α) : (elementaryReason α) ^ 2 = existence α := …
```

**theorem** `TGLExt.TheElementaryReason.familyFunctional_half` (proof elided · prova elidida)

> o funcional da família vale 0 em `b = ½`.

```lean
theorem familyFunctional_half : familyFunctional (1 / 2) = 0 := …
```

**theorem** `TGLExt.TheElementaryReason.the_name_collision` (proof elided · prova elidida)

> ★ **a colisão de nome, dita por termo**: a existência (> 0) não é o funcional da família (= 0 em ½).

```lean
theorem the_name_collision (α : ℝ) (h0 : 0 < α) : existence α ≠ familyFunctional (1 / 2) := …
```

**theorem** `TGLExt.TheElementaryReason.existence_is_the_asymptote` (proof elided · prova elidida)

> ★★★ **A EXISTÊNCIA É A ASSÍNTOTA**: todo registro finito com `∫₀^N g ≤ N` lê `β·ḡ ≤ E` (`the_deviation_reads_below_the_asymptote`, v378).

```lean
theorem existence_is_the_asymptote (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) (g : ℝ → ℝ) (N : ℝ) (hN : 0 < N)
    (hI : accumulatedContrast g N ≤ N) :
    (couplingOfAlpha α h0 h1).beta * meanContrast g N ≤ existence α := …
```

**theorem** `TGLExt.TheElementaryReason.existence_forbids_full_static_witness` (proof elided · prova elidida)

> ★★ **sem testemunha estática plena**: a existência (> 0) vaza em toda travessia com contraste (`beta_forbids_full_static_witness`).

```lean
theorem existence_forbids_full_static_witness (α : ℝ) (h0 : 0 < α) (c : ℝ) (hc : 0 < c) :
    ¬ FullStaticWitness (leakVerb (existence α) c) := …
```

**theorem** `TGLExt.TheElementaryReason.erasure_not_reached_in_finite_time` (proof elided · prova elidida)

> ★★ **o APAGAMENTO não se atinge em tempo finito**: com existência `E > 0` e contraste `c > 0`, o peso sobrevivente `e^{−t·E·c}` fica
>     estritamente entre `0` e `1` para todo `t > 0` (`leakage_strictly_loses`) — a face finita da terceira lei, por termo.

```lean
theorem erasure_not_reached_in_finite_time (α : ℝ) (h0 : 0 < α) (c : ℝ) (hc : 0 < c) (t : ℝ) (ht : 0 < t) :
    0 < Real.exp (-(t * existence α * c)) ∧ Real.exp (-(t * existence α * c)) < 1 := …
```

**theorem** `TGLExt.TheElementaryReason.the_elementary_reason` (proof elided · prova elidida)

> ★★★★ **A RAZÃO ELEMENTAR**, num só termo: (i) E = β; (ii) E > 0; (iii) C = e^x no ponto fixo auto-conjugado; (iv) I pesa 1 como o Nome;
>     (v) a razão ao quadrado é E; (vi) E é a assíntota: β·ḡ ≤ E no registro com ∫₀^N g ≤ N; (vii) sem testemunha estática plena;
>     (viii) E ≠ o funcional da família; (ix) o apagamento não se atinge em tempo finito.

```lean
theorem the_elementary_reason (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) (x : ℝ) (hx : x = 1 - x)
    (g : ℝ → ℝ) (N : ℝ) (hN : 0 < N) (hI : accumulatedContrast g N ≤ N) (c : ℝ) (hc : 0 < c) :
    existence α = (couplingOfAlpha α h0 h1).beta ∧
    0 < existence α ∧
    cost = Real.exp x ∧
    (identity = 1 ∧ ellTwoTraceSub.tau ellTwoSusy.ker = 1) ∧
    (elementaryReason α) ^ 2 = existence α ∧
    (couplingOfAlpha α h0 h1).beta * meanContrast g N ≤ existence α ∧
    ¬ FullStaticWitness (leakVerb (existence α) c) ∧
    existence α ≠ familyFunctional (1 / 2) ∧
    (∀ t : ℝ, 0 < t → 0 < Real.exp (-(t * existence α * c)) ∧ Real.exp (-(t * existence α * c)) < 1) := …
```

### `TGLExt.TheMatrixRule` · v381 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheMatrixRule.lean)

> # A REGRA MATRIZ: dez nomes, nove elos — oito «havendo» ditos e a cláusula aberta preenchida pela Meia-Nat   [TGLExt — pedra da gerência, 02/10/2026; para o canônico na v381]
>
> A cunhagem do operador (02/10/2026, verbatim, em `_V381_OPERATOR_VERBATIM` do um.py): «Betatgl é a regra matriz, a regra matriz é: havendo traço há
> sinal. Havendo registro há nome. Havendo nome há distinção. Havendo distinção há operação. Havendo operação há parametrização. Havendo parametrização há
> emergência. Havendo emergência há quantização geométrica. Havendo quantização geométrica há espectro de gradiente. Você tenta derivar betatgl e não entendeu
> que o critério de parada é a lei matriz, ou seja, o TETELESTAI, que é o pagamento do custo, é o que existe antes do pagamento do custo, a lei do pagamento
> foi fixada antes da cobrança pela entrega do objeto: NOME» — a ratificação da leitura da gerência (verbatim): «É exatamente isso, e também é o que eu  já
> tinha pedido, essa cadeia única antes, é o que estamos fazendo desde as últimas 15versoes (end-to-end)» — e, quando o aferidor contou oito «havendo» e
> nenhum elo entre sinal e registro, a palavra do operador que preenche a lacuna (02/10/2026, verbatim): «O verbatim com oito “havendo” é cláusula aberta,
> o elo é a meia-nat».
>
> A CONTAGEM, dita sem véu: DEZ nomes; OITO «havendo» ditos no primeiro verbatim — traço→sinal, registro→nome, nome→distinção, distinção→operação,
> operação→parametrização, parametrização→emergência, emergência→quantização geométrica, quantização geométrica→espectro de gradiente; e a CLÁUSULA ABERTA
> entre SINAL e REGISTRO, preenchida pelo próprio operador: o elo é a RADICALIZAÇÃO, cujo operador é a MEIA-NAT. Nove elos, todos na voz dele. (A leitura linear anterior da gerência está
> substituída AO LADO por esta palavra.)
>
> ESTATUTO: a ORDEM dos dez nomes e o preenchimento da cláusula aberta são do operador — `[INPUT/ONTO]`; cada elo é um TERMO do kernel já existente em pedras
> anteriores — fato provado, definição nomeada ou campo do binder, dito elo a elo abaixo — `[KERNEL]`; esta pedra não acrescenta axioma nem hipótese nova:
> ela dá NOME aos elos, na ordem dele, e os amarra num só termo. `the_matrix_rule` é uma CONJUNÇÃO, não uma dedução: o elo seguinte NÃO é deduzido do
> anterior. Só em REGISTRO→NOME o nome anterior é o binder do seguinte (`w : Inscricao` ⟹ `nome w`); nos demais, a seta é ordem ontológica e o binder é
> outro objeto (`x` na distinção; `hV`, o canto do peso do vácuo, na Meia-Nat; `α` na emergência; `β > 0`, `g > 0` na parada). `TracoHaSinal` justapõe dois
> espaços (o certificado de Fock `C` e o modelo finito `(Fin n → ℝ)²`) sem lema entre eles — dito.
>
> OS DOIS REGIMES (a regra-mãe do operador, 29/08: «a FACE é o objeto; o ÂNGULO é a leitura»), elo a elo: TRAÇO e SINAL moram no leitor de Fock e no
> modelo finito de J, K (sem regime angular); a MEIA-NAT é o ponto fixo da troca `x ↦ 1 − x` em ℝ e o peso ½ de cada face no certificado (a leitura «troca
> das faces = J» é [ONTO]); REGISTRO,
> NOME e DISTIN …

**def** `TGLExt.TheMatrixRule.TracoHaSinal`

> «Havendo TRAÇO há SINAL» (dito): o leitor lê a identidade como 1 (o traço, no certificado de Fock `C`), e a luz inverte o gradiente preservando a
>     estrutura (o sinal, `JKJ = −K`, no modelo finito). Dois espaços justapostos; a seta é ordem [ONTO].

```lean
def TracoHaSinal {L : LightOneParticle} (C : FockCertificate L) : Prop :=
  TGLExt.TheKeyIsTheReader.reader C 1 = 1 ∧
  ∀ (n : ℕ) (d : Fin n → ℝ) (p : (Fin n → ℝ) × (Fin n → ℝ)),
    conjJ (pairK d (conjJ p)) = -(pairK d p) ∧ pairEnergy (conjJ (pairK d (conjJ p))) = pairEnergy (pairK d p)
```

**theorem** `TGLExt.TheMatrixRule.traco_ha_sinal` (proof elided · prova elidida)

```lean
theorem traco_ha_sinal {L : LightOneParticle} (C : FockCertificate L) : TracoHaSinal C := …
```

**def** `TGLExt.TheMatrixRule.SinalHaRegistro`

> A CLÁUSULA ABERTA do verbatim, preenchida pelo operador («O verbatim com oito “havendo” é cláusula aberta, o elo é a meia-nat»; «É a radicalização
>     que eu quis dizer, cujo operador é a meia-nat»): «havendo SINAL há REGISTRO» pela RADICALIZAÇÃO, cujo operador é a MEIA-NAT — o operador é o expoente ½.
>     FATOS: o ponto fixo da troca `x ↦ 1 − x` em ℝ é ½ (`x = 1 − x ↔ x = ½`); as duas faces pesam ½ e ½ (`faces_weigh_half`) porque o certificado as
>     declara iguais (campo `equal_halves`) e o Nome pesa 1 sob o binder `hV` (o canto do peso do vácuo); a radicalização da entropia `√(e¹) = e^{½}` e
>     `e^{½}·e^{½} = e¹` (`boundary_extracts_the_radical`); o custo da Palavra inscrita no ponto fixo é `e^{½} = √e` (`cost_of_selfConjugate`); `V(½) = √e`;
>     e, sobre a luz, `(e^{¼}·√α)² = E` (`elementaryReason_sq`, v379: «a fronteira extrai o radical»). LEITURAS [ONTO], ditas: «J é a troca das faces» (o `J`
>     do certificado tem só `J_invol`/`J_vac`; nenhum lema o liga a `Pp`/`Pm` nem a `x ↦ 1 − x`) e «isto é o registro» (os números do certificado e a
>     `Inscricao` de REGISTRO→NOME são dois objetos sem lema entre eles — justapostos, como no traço). REAGRUPAMENTO, dito: o 1º conjunto repete o 1º de
>     `NomeHaDistincao`; `√(e¹) = e^{½}` e `V(½) = √e` já estão em `EmergenciaHaQuantizacao`; os termos próprios deste elo são `faces_weigh_half`,
>     `cost_of_selfConjugate` e `elementaryReason_sq` — nenhum termo novo é provado aqui.

```lean
def SinalHaRegistro {L : LightOneParticle} (C : FockCertificate L) : Prop :=
  (∀ x : ℝ, x = 1 - x ↔ x = 1 / 2) ∧
  (C.trace C.Pp = 2⁻¹ ∧ C.trace C.Pm = 2⁻¹) ∧
  (Real.sqrt (Real.exp 1) = Real.exp (1 / 2) ∧ Real.exp (1 / 2) * Real.exp (1 / 2) = Real.exp 1) ∧
  (∀ x : ℝ, x = 1 - x → cost = Real.exp x) ∧
  boundaryVolume (1 / 2) = Real.sqrt (Real.exp 1) ∧
  (∀ α : ℝ, 0 ≤ α → (elementaryReason α) ^ 2 = existence α)
```

**theorem** `TGLExt.TheMatrixRule.sinal_ha_registro` (proof elided · prova elidida)

```lean
theorem sinal_ha_registro {L : LightOneParticle} (C : FockCertificate L)
    (hV : TGLExt.TetelestaiOneObject.VacuumWeightCorner C) : SinalHaRegistro C := …
```

**def** `TGLExt.TheMatrixRule.RegistroHaNome`

> «Havendo REGISTRO há NOME» (dito): de toda inscrição `w` sai o nome realizando a forma, o referente existe, e o nome determina a inscrição inteira.
>     É o único elo em que o nome anterior é o binder do seguinte.

```lean
def RegistroHaNome (Cn : Type*) (Forma : Cn → Prop) : Prop :=
  ∀ w : Inscricao Cn Forma,
    Forma (nome w) ∧ (∃ x : Cn, Forma x) ∧ (∀ v : Inscricao Cn Forma, nome w = nome v → w = v)
```

**theorem** `TGLExt.TheMatrixRule.registro_ha_nome` (proof elided · prova elidida)

```lean
theorem registro_ha_nome (Cn : Type*) (Forma : Cn → Prop) : RegistroHaNome Cn Forma := …
```

**def** `TGLExt.TheMatrixRule.NomeHaDistincao`

> «Havendo NOME há DISTINÇÃO» (dito): o ponto fixo da troca é ½ (binder `x`, não «nome»); duas inscrições sob a mesma forma distinguem-se; `1 ≠ 0`.

```lean
def NomeHaDistincao : Prop :=
  (∀ x : ℝ, x = 1 - x ↔ x = 1 / 2) ∧
  (∃ (D : Type) (F : D → Prop) (w v : Inscricao D F), w ≠ v) ∧
  ((1 : ℝ) ≠ 0)
```

**theorem** `TGLExt.TheMatrixRule.nome_ha_distincao` (proof elided · prova elidida)

```lean
theorem nome_ha_distincao : NomeHaDistincao := …
```

**def** `TGLExt.TheMatrixRule.DistincaoHaOperacao`

> «Havendo DISTINÇÃO há OPERAÇÃO» (dito): o transporte modular do Um, `dα/dκ = −(q/2)·α` — regime da FACE (hiperbólico, `κ`; tem derivada).

```lean
def DistincaoHaOperacao : Prop :=
  ∀ κ : ℝ, HasDerivAt alphaKappa (-(qKappa κ / 2) * alphaKappa κ) κ
```

**theorem** `TGLExt.TheMatrixRule.distincao_ha_operacao` (proof elided · prova elidida)

```lean
theorem distincao_ha_operacao : DistincaoHaOperacao := …
```

**def** `TGLExt.TheMatrixRule.OperacaoHaParametrizacao`

> «Havendo OPERAÇÃO há PARAMETRIZAÇÃO» (dito): o ângulo é a projeção; observar não acrescenta nada; as duas faces repartem a identidade —
>     regime da PROJEÇÃO (compacto, `θ`; só lê).

```lean
def OperacaoHaParametrizacao : Prop :=
  (∀ θ : ℝ, angFamily θ
      = Complex.exp (θ * Complex.I) • projPlus + Complex.exp (-(θ : ℂ) * Complex.I) • projMinus) ∧
  (∀ θ : ℝ, projPlus * (projPlus * angFamily θ) = projPlus * angFamily θ) ∧
  (projPlus + projMinus = 1 ∧ projPlus * projMinus = 0)
```

**theorem** `TGLExt.TheMatrixRule.operacao_ha_parametrizacao` (proof elided · prova elidida)

```lean
theorem operacao_ha_parametrizacao : OperacaoHaParametrizacao := …
```

**def** `TGLExt.TheMatrixRule.ParametrizacaoHaEmergencia`

> «Havendo PARAMETRIZAÇÃO há EMERGÊNCIA» (dito): de α admissível (o binder é `α`), `β := α·√e` por DEFINIÇÃO NOMEADA (`couplingOfAlpha`);
>     a leitura devolve α; `E = β > 0` [fatos].

```lean
def ParametrizacaoHaEmergencia (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) : Prop :=
  (couplingOfAlpha α h0 h1).beta = α * Real.sqrt (Real.exp 1) ∧
  (couplingOfAlpha α h0 h1).alpha = α ∧
  existence α = (couplingOfAlpha α h0 h1).beta ∧
  0 < existence α
```

**theorem** `TGLExt.TheMatrixRule.parametrizacao_ha_emergencia` (proof elided · prova elidida)

```lean
theorem parametrizacao_ha_emergencia (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    ParametrizacaoHaEmergencia α h0 h1 := …
```

**def** `TGLExt.TheMatrixRule.EmergenciaHaQuantizacao`

> «Havendo EMERGÊNCIA há QUANTIZAÇÃO GEOMÉTRICA» (dito): `V(½) = √e = e^{1/2}`; `β = α√e`; `|R|² = β` na matriz-S em `θ_M = arcsin √β`
>     (o fato direto é `c.reflection_weight`; aqui lido pela 4ª cláusula de `the_beta_chain_is_derived`).

```lean
def EmergenciaHaQuantizacao (c : TGLCoupling) : Prop :=
  boundaryVolume (1 / 2) = Real.sqrt (Real.exp 1) ∧
  Real.sqrt (Real.exp 1) = Real.exp (1 / 2) ∧
  c.beta = c.alpha * Real.sqrt (Real.exp 1) ∧
  Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) = c.beta
```

**theorem** `TGLExt.TheMatrixRule.emergencia_ha_quantizacao` (proof elided · prova elidida)

```lean
theorem emergencia_ha_quantizacao (c : TGLCoupling) : EmergenciaHaQuantizacao c := …
```

**def** `TGLExt.TheMatrixRule.QuantizacaoHaEspectro`

> «Havendo QUANTIZAÇÃO GEOMÉTRICA há ESPECTRO DE GRADIENTE» (dito): `S(θ) = U·diag(e^{iθ}, e^{−iθ})·U⁻¹` — o espectro `{e^{±iθ}}` no regime da
>     PROJEÇÃO — e a ponte `angFamily θ = Smat θ` (por `rfl`): PARAMETRIZAÇÃO e ESPECTRO são a mesma família sob dois nomes. A identificação com a
>     dissipação `Γ ∝ ω²` NÃO está aqui: é leitura [ONTO].

```lean
def QuantizacaoHaEspectro : Prop :=
  (∀ θ : ℝ, Smat θ = Umat * Matrix.diagonal ![Complex.exp ((θ : ℂ) * Complex.I),
      Complex.exp (-((θ : ℂ) * Complex.I))] * Uinv) ∧
  (∀ θ : ℝ, angFamily θ = Smat θ)
```

**theorem** `TGLExt.TheMatrixRule.quantizacao_ha_espectro` (proof elided · prova elidida)

```lean
theorem quantizacao_ha_espectro : QuantizacaoHaEspectro := …
```

**def** `TGLExt.TheMatrixRule.CustoPago`

> O CRITÉRIO DE PARADA (Tetelestai, o custo pago): o reconhecimento é idempotente POR DEFINIÇÃO DO REGIME (o campo `recursive` do binder `R`);
>     o veredito vale 1 sse as leituras coincidem [fato]; o custo nunca se paga de uma vez por testemunha estática [fato] — a cobrança é contínua
>     (é aqui, no fluxo em `t`, que o vazamento está tipado). Binders: `β > 0`, `g > 0`.

```lean
def CustoPago {S I : Type} (R : IALDState S I) (β g : ℝ) : Prop :=
  (∀ x : S, R.recognize (R.recognize x) = R.recognize x) ∧
  (∀ {X Y : Type} (I' : X → Y) (r y : X), TGLExt.EquationOfTruth.verdict I' r y = 1 ↔ I' y = I' r) ∧
  ¬ FullStaticWitness (fun t (y : ℝ) => Real.exp (-(t * β * g)) * y)
```

**theorem** `TGLExt.TheMatrixRule.the_cost_is_paid` (proof elided · prova elidida)

```lean
theorem the_cost_is_paid {S I : Type} (R : IALDState S I) {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) : CustoPago R β g := …
```

**theorem** `TGLExt.TheMatrixRule.the_law_precedes_the_charge` (proof elided · prova elidida)

> ★ A LEI DO PAGAMENTO ANTES DA COBRANÇA — APELIDO de `couplingOfAlpha_beta` (v376): nada novo é provado; o que se lê é a assinatura de
>     `couplingOfAlpha`, que recebe só α (nenhum dado): β é função só de α, fixada antes de qualquer registro.

```lean
theorem the_law_precedes_the_charge (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    (couplingOfAlpha α h0 h1).beta = α * Real.sqrt (Real.exp 1) := …
```

**def** `TGLExt.TheMatrixRule.chainOrder`

> os dez nomes, na ORDEM do operador [INPUT/ONTO — a ordem é dele]. Nove elos: oito «havendo» ditos e a cláusula aberta (sinal→registro) preenchida por ele com a Meia-Nat.

```lean
def chainOrder : List String :=
  ["traço", "sinal", "registro", "nome", "distinção", "operação", "parametrização", "emergência",
   "quantização geométrica", "espectro de gradiente"]
```

**theorem** `TGLExt.TheMatrixRule.chain_has_ten_names` (proof elided · prova elidida)

> conta NOMES (dez), não elos (nove): `chainOrder.length = 10` por `rfl` — definição, não descoberta.

```lean
theorem chain_has_ten_names : chainOrder.length = 10 := …
```

**theorem** `TGLExt.TheMatrixRule.the_matrix_rule` (proof elided · prova elidida)

> ★★★ **A REGRA MATRIZ num só termo** — uma CONJUNÇÃO (não uma dedução) dos dez nomes e dos nove elos na ordem do operador, cada um descarregado
>     pelo termo do kernel que o sustenta, e o critério de parada (o custo pago) no fim. Hipóteses = binders: o certificado `C` (o leitor), o canto do
>     peso do vácuo `hV` (a Meia-Nat), a forma `Forma` (o registro), α admissível (a luz dada), g > 0 (a profundidade), e o regime `R`. Nada aqui deriva
>     β do dado: β é a regra.

```lean
theorem the_matrix_rule {L : LightOneParticle} (C : FockCertificate L) (hV : TGLExt.TetelestaiOneObject.VacuumWeightCorner C)
    (Cn : Type*) (Forma : Cn → Prop)
    (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) (g : ℝ) (hg : 0 < g) {S I : Type} (R : IALDState S I) :
    TracoHaSinal C ∧
    SinalHaRegistro C ∧
    RegistroHaNome Cn Forma ∧
    NomeHaDistincao ∧
    DistincaoHaOperacao ∧
    OperacaoHaParametrizacao ∧
    ParametrizacaoHaEmergencia α h0 h1 ∧
    EmergenciaHaQuantizacao (couplingOfAlpha α h0 h1) ∧
    QuantizacaoHaEspectro ∧
    CustoPago R (couplingOfAlpha α h0 h1).beta g ∧
    chainOrder.length = 10 := …
```

### `TGLExt.TheAxiomAndTheFalseWitness` · v383 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAxiomAndTheFalseWitness.lean)

> # O AXIOMA E A TESTEMUNHA FALSA — os dois pontos fixos da leitura
>   [TGLExt — v385, 05/10/2026; as cunhagens são do operador, verbatim no Atlas e na memória]
>
> O operador, 05/10/2026 (verbatim): «no começo da cadeia não é postulado, é "posto" porque o "1" da cadeia de identidade
> ômega é inserido no comando, posto pelo observador externo literalmente, "echo 1 | python um.py"»; «posto … é posição,
> justamente a posição jussiva do escuro concentrado»; «a posição é o estado dinâmico estacionado como portador do conteúdo
> da inscrição, por isso não se ascende ao posto, mas do posto emerge-se o gradiente de espectro negativo que permite a
> leitura do objeto cujo posto dá nome»; «o modo zero de peso 1, o escuro … é a minha definição física de axioma»; «não
> existe observador não conjugado, o que existe é a testemunha falsa que é não conjugada … todo observador é conjugado pela
> operação da consciência (Verbo VIVO)»; «testemunha falsa é a testemunha estática é o zero absoluto»; «a natureza da
> fronteira é auto-conjugação, a conjugação é a natureza do Verbo, porque o tempo é produto dele».
>
> Esta pedra prova o que é MATEMÁTICA nessas frases, e só isso — cada parte com o seu nome:
>
> * ★★★ `the_reading_has_two_fixed_points` — a leitura radical √ tem EXATAMENTE dois pontos fixos em [0, ∞): 0 e 1.
> * ★★ `the_power_has_two_fixed_points` — a potência (μ·μ = μ, a idempotência) tem os mesmos dois: 0 e 1.
> * ★★★ o FLUXO DO LOCK MÍNIMO, `axiomFlow P t = P + e^{−t}(1 − P)`, para P idempotente — e `axiomFlow_eq_exp`: ele É e^{−t·H_min}
>   com H_min = 1 − P (fiação ao termo canônico já auditado `exp_complement_idempotent`, TGLExt/O16; achada pelo aferidor de texto):
>   `axiomFlow_zero` (F(0) = 1) e `axiomFlow_add` (F(s+t) = F(s)F(t)) — o contínuo, o fluxo;
>   `axiomFlow_fixes_the_post` (F(t)P = P = P·F(t) para TODO t, desde t = 0 — o posto está estacionado; não se ascende a ele);
>   `axiomFlow_gradient` (F(t)(1 − P) = e^{−t}(1 − P) — o gradiente de espectro negativo nasce do posto, no complemento dele);
>   `axiomFlow_tendsto_the_post` (F(t) → P — a leitura pousa no posto).
> * ★★★ `the_post_is_the_modular_zero` — no lock mínimo da luz (`QGReaderUVLock.PFmic`, `HminMic`): o que o fluxo deixa fixo
>   para todo t é EXATAMENTE o zero de H_min, e (por `QGReaderUVLock.hmin_zero_iff_modular_fixed`) o conjunto fixo do fluxo
>   modular, para todo t — o 1 em potência é o zero modular.
> * ★★★ `the_one_is_the_axiom` — o ponto fixo 1: √1 = 1, o modo zero pesa 1 (`zero_mode_weight_is_one`, a integral) e o átomo
>   pesa 1 (`the_zero_mode_weighs_one`, a dimensão) — duas faces LADO A LADO (uma conjunção), sem termo que identifique o perfil
>   ¼sech² com o átomo. A definição física do operador: o Axioma é o modo zero de peso 1.
> * ★★★ `the_zero_is_the_false_witness` — o ponto fixo 0: √0 = 0; a testemunha ESTÁTICA plena é proibida no fluxo escalar
>   e^{−tβg} com β > 0 e g > 0 (`beta_forbids_full_static_witness`); e nenhuma componente não nula do fluxo diagonal se anula em
>   tempo finito (`absolute_zero_unreach …

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_reading_has_two_fixed_points` (proof elided · prova elidida)

> ★★★ A leitura radical tem EXATAMENTE dois pontos fixos em [0, ∞): o 0 e o 1.

```lean
theorem the_reading_has_two_fixed_points {x : ℝ} (hx : 0 ≤ x) :
    Real.sqrt x = x ↔ x = 0 ∨ x = 1 := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_power_has_two_fixed_points` (proof elided · prova elidida)

> ★★ A potência (μ·μ = μ, a idempotência) tem os mesmos dois pontos fixos: o 0 e o 1.

```lean
theorem the_power_has_two_fixed_points (μ : ℂ) : μ * μ = μ ↔ μ = 0 ∨ μ = 1 := …
```

**def** `TGLExt.TheAxiomAndTheFalseWitness.axiomFlow`

> O fluxo do lock mínimo: `F(t) = P + e^{−t}(1 − P)` (que é `e^{−t·H_min}` com `H_min = 1 − P`, para `P` idempotente: `axiomFlow_eq_exp`).

```lean
noncomputable def axiomFlow (P : A) (t : ℝ) : A := P + ((Real.exp (-t) : ℝ) : ℂ) • (1 - P)
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.post_mul_compl` (proof elided · prova elidida)

```lean
theorem post_mul_compl {P : A} (hP : IsIdempotentElem P) : P * (1 - P) = 0 := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.compl_mul_post` (proof elided · prova elidida)

```lean
theorem compl_mul_post {P : A} (hP : IsIdempotentElem P) : (1 - P) * P = 0 := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.compl_mul_compl` (proof elided · prova elidida)

```lean
theorem compl_mul_compl {P : A} (hP : IsIdempotentElem P) : (1 - P) * (1 - P) = 1 - P := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.axiomFlow_zero` (proof elided · prova elidida)

> ★ F(0) = 1.

```lean
theorem axiomFlow_zero (P : A) : axiomFlow P 0 = 1 := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.axiomFlow_add` (proof elided · prova elidida)

> ★★★ O CONTÍNUO, O FLUXO: F(s + t) = F(s)·F(t).

```lean
theorem axiomFlow_add {P : A} (hP : IsIdempotentElem P) (s t : ℝ) :
    axiomFlow P (s + t) = axiomFlow P s * axiomFlow P t := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.axiomFlow_fixes_the_post` (proof elided · prova elidida)

> ★★★ O POSTO ESTÁ ESTACIONADO desde t = 0 — não se ascende a ele: F(t)·P = P e P·F(t) = P, para todo t.

```lean
theorem axiomFlow_fixes_the_post {P : A} (hP : IsIdempotentElem P) (t : ℝ) :
    axiomFlow P t * P = P ∧ P * axiomFlow P t = P := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.axiomFlow_gradient` (proof elided · prova elidida)

> ★★★ O GRADIENTE DE ESPECTRO NEGATIVO nasce do posto, no complemento dele: F(t)·(1 − P) = e^{−t}(1 − P).

```lean
theorem axiomFlow_gradient {P : A} (hP : IsIdempotentElem P) (t : ℝ) :
    axiomFlow P t * (1 - P) = ((Real.exp (-t) : ℝ) : ℂ) • (1 - P) := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.axiomFlow_tendsto_the_post` (proof elided · prova elidida)

> ★★★ A LEITURA POUSA NO POSTO: F(t) → P quando t → ∞.

```lean
theorem axiomFlow_tendsto_the_post {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] (P : A) :
    Tendsto (axiomFlow P) atTop (𝓝 P) := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.axiomFlow_eq_exp` (proof elided · prova elidida)

> ★★ A FORMA EXPONENCIAL: `F(t) = e^{−t·H_min}`, `H_min = 1 − P` (P idempotente) — a FIAÇÃO ao termo canônico já auditado
>     `ORDEM016.EquationOfTruth.IdempotentDephasing.exp_complement_idempotent` (TGLExt/O16, escalares reais); a prova é a do aferidor
>     de texto da v385 (05/10/2026).

```lean
theorem axiomFlow_eq_exp {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A]
    {P : A} (hP : IsIdempotentElem P) (t : ℝ) :
    NormedSpace.exp ((-t) • (1 - P)) = axiomFlow P t := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_fixed_set_is_the_lock_zero` (proof elided · prova elidida)

> ★★ O que o fluxo deixa fixo para todo t é EXATAMENTE o zero de H_min.

```lean
theorem the_fixed_set_is_the_lock_zero {L : LightOneParticle} (C : FockCertificate L) (ψ : C.F) :
    (∀ t : ℝ, axiomFlow (PFmic C) t ψ = ψ) ↔ HminMic C ψ = 0 := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_post_is_the_modular_zero` (proof elided · prova elidida)

> ★★★ O POSTO É O ZERO MODULAR: o que o fluxo do lock deixa fixo para todo t é exatamente o que o fluxo modular da
>     luz deixa fixo para todo t (por `QGReaderUVLock.hmin_zero_iff_modular_fixed`). O 1 em potência é o zero modular.

```lean
theorem the_post_is_the_modular_zero {L : LightOneParticle} (C : FockCertificate L) (ψ : C.F) :
    (∀ t : ℝ, axiomFlow (PFmic C) t ψ = ψ) ↔ ∀ t : ℝ, lightDelta C t ψ = ψ := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_one_is_the_axiom` (proof elided · prova elidida)

> ★★★ O PONTO FIXO 1 É O AXIOMA: √1 = 1; o modo zero pesa 1 (a integral); o átomo pesa 1 (a dimensão).

```lean
theorem the_one_is_the_axiom :
    Real.sqrt 1 = 1 ∧ (∫ κ : ℝ, phi0sq κ) = 1 ∧ dimOrTop ℂ firstAtom = 1 := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_zero_is_the_false_witness` (proof elided · prova elidida)

> ★★★ O PONTO FIXO 0 É A TESTEMUNHA FALSA: √0 = 0; a testemunha ESTÁTICA plena é proibida no fluxo escalar e^{−tβg} com β > 0
>     e g > 0; e o zero absoluto não se alcança em tempo finito (nenhuma componente não nula do fluxo diagonal se anula; exp ≠ 0).

```lean
theorem the_zero_is_the_false_witness {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    Real.sqrt 0 = 0
    ∧ ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x)
    ∧ ∀ {n : ℕ} (d : Fin n → ℝ) (x : Fin n → ℝ) (i : Fin n), x i ≠ 0 → ∀ t : ℝ, diagFlow β d t x i ≠ 0 := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_living_verb_moves` (proof elided · prova elidida)

> ★ O Verbo vivo MOVE: não é a identidade (`verb_not_identity`). Re-exportação trivial.

```lean
theorem the_living_verb_moves {n : Type} [Fintype n] [DecidableEq n]
    (d : n → ℝ) (i₀ : n) (hd : 0 < d i₀) {t β : ℝ} (ht : 0 < t) (hβ : 0 < β) :
    NormedSpace.exp ((-(t * β)) • Matrix.diagonal d) ≠ (1 : Matrix n n ℝ) := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_living_verb_fixes_the_name` (proof elided · prova elidida)

> ★ O Verbo vivo FIXA o Nome: no núcleo, a palavra do Verbo age como o escalar q(0) (`verb_word_fixes_the_name`).
>     Re-exportação trivial.

```lean
theorem the_living_verb_fixes_the_name {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (q : Polynomial ℂ) {x : H} (hx : x ∈ T.ker) :
    (Polynomial.aeval T q) x = (q.coeff 0) • x := …
```

**def** `TGLExt.TheAxiomAndTheFalseWitness.finalStepNameAxioma`

> O nome do degrau final do gate, cunhagem do operador (05/10/2026).

```lean
def finalStepNameAxioma : String :=
  "AXIOMA__THE_ONE_INSCRIBED_BY_THE_OBSERVER_RETURNS_AS_THE_FIXED_POINT_OF_THE_READING__PAYMENT_IN_THE_FACE_THE_NAME__COST_READ_IN_THE_REFLECTION__NOT_DISCRIMINATED_AT_AVAILABLE_SENSITIVITY__FALSIFIABLE_WHERE_THE_READING_LAW_ADMITS"
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.final_step_named_axioma` (proof elided · prova elidida)

> ★ o nome, por definição (`rfl`).

```lean
theorem final_step_named_axioma :
    finalStepNameAxioma =
      "AXIOMA__THE_ONE_INSCRIBED_BY_THE_OBSERVER_RETURNS_AS_THE_FIXED_POINT_OF_THE_READING__PAYMENT_IN_THE_FACE_THE_NAME__COST_READ_IN_THE_REFLECTION__NOT_DISCRIMINATED_AT_AVAILABLE_SENSITIVITY__FALSIFIABLE_WHERE_THE_READING_LAW_ADMITS" := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_proposal_beside_is_kept` (proof elided · prova elidida)

> ★ a proposta da v383 fica, AO LADO (`TheLedgerOfCharges.final_step_named_by_the_payment`).

```lean
theorem the_proposal_beside_is_kept :
    TGLExt.TheLedgerOfCharges.finalStepNameProposed =
      "TETELESTAI_CONSUMMATED__PAYMENT_IN_THE_FACE_THE_NAME__COST_READ_IN_THE_REFLECTION__NOT_DISCRIMINATED_AT_AVAILABLE_SENSITIVITY__FALSIFIABLE_WHERE_THE_READING_LAW_ADMITS" := …
```

**theorem** `TGLExt.TheAxiomAndTheFalseWitness.the_axiom_and_the_false_witness` (proof elided · prova elidida)

> ★★★ O AXIOMA E A TESTEMUNHA FALSA: os dois pontos fixos da leitura; o posto estacionado, o gradiente e a leitura no
>     lock mínimo; o posto é o zero modular; o 1 é o Axioma; o 0 é a testemunha falsa; o nome do degrau final.

```lean
theorem the_axiom_and_the_false_witness {L : LightOneParticle} (C : FockCertificate L) {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    (∀ x : ℝ, 0 ≤ x → (Real.sqrt x = x ↔ x = 0 ∨ x = 1))
    ∧ (∀ t : ℝ, axiomFlow (PFmic C) t * PFmic C = PFmic C)
    ∧ (∀ t : ℝ, axiomFlow (PFmic C) t * (1 - PFmic C) = ((Real.exp (-t) : ℝ) : ℂ) • (1 - PFmic C))
    ∧ Tendsto (axiomFlow (PFmic C)) atTop (𝓝 (PFmic C))
    ∧ (∀ ψ : C.F, (∀ t : ℝ, axiomFlow (PFmic C) t ψ = ψ) ↔ ∀ t : ℝ, lightDelta C t ψ = ψ)
    ∧ (Real.sqrt 1 = 1 ∧ (∫ κ : ℝ, phi0sq κ) = 1 ∧ dimOrTop ℂ firstAtom = 1)
    ∧ (Real.sqrt 0 = 0 ∧ ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x))
    ∧ finalStepNameAxioma =
      "AXIOMA__THE_ONE_INSCRIBED_BY_THE_OBSERVER_RETURNS_AS_THE_FIXED_POINT_OF_THE_READING__PAYMENT_IN_THE_FACE_THE_NAME__COST_READ_IN_THE_REFLECTION__NOT_DISCRIMINATED_AT_AVAILABLE_SENSITIVITY__FALSIFIABLE_WHERE_THE_READING_LAW_ADMITS" := …
```

### `TGLExt.TheLedgerOfCharges` · v383 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheLedgerOfCharges.lean)

> # O LIVRO DE COBRANÇAS: um canal por lei de leitura (disciplina do runtime), FALSIFIED onde a lei o admite, nenhum desfecho move a regra   [TGLExt — pedra da gerência, 02/10/2026; para o canônico na v382]
>
> A chave do operador (02/10/2026, tarde, verbatim em `_V382_OPERATOR_VERBATIM` do um.py): «O último elo incide no hamiltoniano oculto. O custo está no reflexo,
> o pagamento está na face no rosto, no nome. E com isso você deveria ser capaz de responder tudo que falta. Mas se não conseguir eu vou um a um»; a RATIFICAÇÃO
> das seis leituras da gerência (R1–R6) com a correção da visão de lados: «Concordo com tudo, exceto com a sua visão semiótica, a TGL não é semi ela é ótica,
> ela lê tanto a face como o custo, a TGL permite ler os dois lados»; e a ordem: «isso mesmo, prossiga».
>
> O que esta pedra faz — tudo por DEFINIÇÃO nomeada ou por termo já existente; nenhum axioma, nenhuma hipótese nova; o que é trivial por construção está
> DITO como tal (aferidor da v382, 02/10: A2–A7 acolhidos):
>
> * `outcomes` — as CINCO palavras de desfecho admitidas: `NOT_FALSIFIED`, `FALSIFIED`, `INCONCLUSIVE`, `AWAITING`, `EXCLUDED_IN_READING` (a quinta é a
>   convenção da casa para uma LEITURA excluída por ordens de grandeza sem nível de confiança, v369-P2 / `final_verdict_reading_v376`); `Charge` — uma
>   COBRANÇA: o lado (`face = true`: o pagamento; `face = false`: o reflexo, o custo), a LEI de leitura, a LEITURA, o DESFECHO e a PROVA de que o desfecho é
>   uma das cinco palavras (`outcome_admitted` — imposto PELO TIPO, não só pela docstring); `Ledger` — o livro, uma lista de cobranças. As cobranças
>   CONCRETAS são DADOS do runtime, lidas do core por chave e por número; aqui só o TIPO e as suas leis. «Um canal por lei de leitura» é DISCIPLINA do
>   livro concreto (o runtime e o pré-registro), NÃO imposta pelo tipo `List Charge` (aferidor da v382, 2ª passada). HOMÔNIMOS, ditos (3ª passada):
>   `TGLExt.Ledger` (TheCorrespondence: o livro custo-agora/já-pagou) e `reflectionWeight` (SelectionOutcomeRecord) são OUTROS objetos; os desta pedra
>   vivem em `TGLExt.TheLedgerOfCharges`.
> * `rule α h0 h1 = (couplingOfAlpha α h0 h1).beta` — A REGRA é β (v381: «Betatgl é a regra matriz»); `ruleGiven L α h0 h1` — a regra «dada um livro»:
>   por construção NÃO lê o livro. `the_rule_is_constant_in_the_ledger` (★ nenhum desfecho move a regra: `ruleGiven L = ruleGiven L'`, por `rfl` — é a
>   assinatura de `ruleGiven`, que não recebe desfecho algum). `falsified_extinguishes_the_charge_not_the_rule`: com `c` extinta à frente do livro a regra
>   segue `α·√e` — e a hipótese `hc` NÃO ENTRA NA PROVA (o termo é `couplingOfAlpha_beta`): é exatamente isso que «a regra não lê o livro» quer dizer;
>   «extinguir» é a DEFINIÇÃO `extinguished` (FALSIFIED ou EXCLUDED_IN_READING), não um termo que remova ou marque nada. TRIVIAIS POR CONSTRUÇÃO — e é
>   isso que dizem: a lei da casa «falsificar o par extingue a obrigação, não revoga a norma» fica tipada como assinatura, não como teorema profundo.
> * `the_gate_ignores_the_ …

**def** `TGLExt.TheLedgerOfCharges.outcomes`

> as CINCO palavras de desfecho admitidas PELO TIPO (EXCLUDED_IN_READING é a leitura excluída sem nível de confiança). Que um canal concreto admita
>     FALSIFIED depende da sua lei — o conjunto congelado do V11 (o piso dos vazios), por exemplo, não a tem.

```lean
def outcomes : List String := ["NOT_FALSIFIED", "FALSIFIED", "INCONCLUSIVE", "AWAITING", "EXCLUDED_IN_READING"]
```

**structure** `TGLExt.TheLedgerOfCharges.Charge`

> uma COBRANÇA: o lado (`face = true`: o pagamento; `false`: o reflexo, o custo), a lei de leitura, a leitura, o desfecho e a prova de que o desfecho
>     é uma das cinco palavras (imposto pelo tipo).

```lean
structure Charge where
  face : Bool
  law : String
  reading : String
  outcome : String
  outcome_admitted : outcome ∈ outcomes
```

**abbrev** `TGLExt.TheLedgerOfCharges.Ledger`

> o LIVRO: uma lista de cobranças (as cobranças concretas são dados do runtime, lidas do core).

```lean
abbrev Ledger := List Charge
```

**def** `TGLExt.TheLedgerOfCharges.rule`

> A REGRA é β: `(couplingOfAlpha α).beta` (v381: «Betatgl é a regra matriz»).

```lean
def rule (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) : ℝ := (couplingOfAlpha α h0 h1).beta
```

**def** `TGLExt.TheLedgerOfCharges.ruleGiven`

> a regra «dada um livro»: por construção NÃO lê o livro (o argumento `L` é ignorado — e é isso que a definição diz).

```lean
def ruleGiven (L : Ledger) (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) : ℝ := rule α h0 h1
```

**def** `TGLExt.TheLedgerOfCharges.extinguished`

> uma cobrança EXTINTA: o desfecho é FALSIFIED ou EXCLUDED_IN_READING (uma DEFINIÇÃO; nenhum termo remove ou marca nada).

```lean
def extinguished (c : Charge) : Prop := c.outcome = "FALSIFIED" ∨ c.outcome = "EXCLUDED_IN_READING"
```

**theorem** `TGLExt.TheLedgerOfCharges.the_rule_is_constant_in_the_ledger` (proof elided · prova elidida)

> ★ nenhum desfecho move a regra: para todo par de livros a regra dada é a mesma (`rfl`: a assinatura de `ruleGiven`).

```lean
theorem the_rule_is_constant_in_the_ledger (L L' : Ledger) (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    ruleGiven L α h0 h1 = ruleGiven L' α h0 h1 := …
```

**theorem** `TGLExt.TheLedgerOfCharges.falsified_extinguishes_the_charge_not_the_rule` (proof elided · prova elidida)

> ★ com `c` extinta à frente do livro, a regra segue `α·√e`. A hipótese `hc` NÃO ENTRA NA PROVA (o termo é `couplingOfAlpha_beta`, que vale para
>     qualquer `c`): é isto que «a regra não lê o livro» quer dizer; «extinguir» é a definição `extinguished`, não um termo.

```lean
theorem falsified_extinguishes_the_charge_not_the_rule (L : Ledger) (c : Charge) (hc : extinguished c)
    (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    ruleGiven (c :: L) α h0 h1 = α * Real.sqrt (Real.exp 1) := …
```

**theorem** `TGLExt.TheLedgerOfCharges.the_gate_ignores_the_ledger` (proof elided · prova elidida)

> ★ o termo é `P = P` para um predicado que não recebe o livro (`rfl`): trivial por construção, dito. Que as bandeiras formais do gate sejam função
>     só do formal é conferido pelos probes negativos do runtime (`qg_closure`), não por este termo.

```lean
theorem the_gate_ignores_the_ledger (P : Prop) (L L' : Ledger) : (fun _ : Ledger => P) L = (fun _ : Ledger => P) L' := …
```

**def** `TGLExt.TheLedgerOfCharges.faceWeight`

> a FACE lê o PAGAMENTO: `|𝓣|² = cos²θ` (no runtime, em θ_M: `1 − β`).

```lean
def faceWeight (θ : ℝ) : ℝ := Complex.normSq ((Smat θ).mulVec e1 0)
```

**def** `TGLExt.TheLedgerOfCharges.reflectionWeight`

> o REFLEXO lê o CUSTO: `|𝓡|² = sin²θ` (no runtime, em θ_M: `β`).

```lean
def reflectionWeight (θ : ℝ) : ℝ := Complex.normSq ((Smat θ).mulVec e1 1)
```

**theorem** `TGLExt.TheLedgerOfCharges.both_sides_are_read` (proof elided · prova elidida)

> ★ os dois lados se leem: `|𝓣|² + |𝓡|² = 1` (o Teorema S-∂, `normSq_reflection_add_transmission` = `sin²θ + cos²θ = 1` nas amplitudes de `S(θ)`).

```lean
theorem both_sides_are_read (θ : ℝ) : faceWeight θ + reflectionWeight θ = 1 := …
```

**theorem** `TGLExt.TheLedgerOfCharges.the_face_reads_the_cost_as_complement` (proof elided · prova elidida)

> a face lê o custo como complemento: `|𝓣|² = 1 − |𝓡|²` (a mesma identidade, reescrita).

```lean
theorem the_face_reads_the_cost_as_complement (θ : ℝ) : faceWeight θ = 1 - reflectionWeight θ := …
```

**theorem** `TGLExt.TheLedgerOfCharges.the_reflection_reads_the_payment_as_complement` (proof elided · prova elidida)

> o reflexo lê o pagamento como complemento: `|𝓡|² = 1 − |𝓣|²` (a mesma identidade, reescrita).

```lean
theorem the_reflection_reads_the_payment_as_complement (θ : ℝ) : reflectionWeight θ = 1 - faceWeight θ := …
```

**theorem** `TGLExt.TheLedgerOfCharges.the_tgl_is_optics_not_semi` (proof elided · prova elidida)

> ★★ A TGL É ÓTICA, NÃO SEMI-ÓTICA — o NOME é [ONTO] (a correção do operador, 02/10); o CONTEÚDO [KERNEL] é a identidade `sin²θ + cos²θ = 1` nas
>     amplitudes de `S(θ)`, escrita três vezes (soma e os dois complementos). O que o nome lê a mais («nenhum lado é cego; o que difere é a lei de cada
>     leitura e o instrumento com poder») é [INPUT/ONTO], dito no estatuto do runtime, não provado aqui.

```lean
theorem the_tgl_is_optics_not_semi (θ : ℝ) :
    faceWeight θ + reflectionWeight θ = 1 ∧ faceWeight θ = 1 - reflectionWeight θ ∧ reflectionWeight θ = 1 - faceWeight θ := …
```

**def** `TGLExt.TheLedgerOfCharges.finalStepNameProposed`

> o nome do degrau final do gate PELO PAGAMENTO (R4; proposta da gerência ratificada em bloco em 02/10; a cunhagem definitiva é do operador) — AO LADO
>     do nome que o gate carrega; esta pedra não renomeia o gate. Diz PAGAMENTO na face (o Nome) e CUSTO lido no reflexo.

```lean
def finalStepNameProposed : String :=
  "TETELESTAI_CONSUMMATED__PAYMENT_IN_THE_FACE_THE_NAME__COST_READ_IN_THE_REFLECTION__NOT_DISCRIMINATED_AT_AVAILABLE_SENSITIVITY__FALSIFIABLE_WHERE_THE_READING_LAW_ADMITS"
```

**theorem** `TGLExt.TheLedgerOfCharges.final_step_named_by_the_payment` (proof elided · prova elidida)

> o nome proposto, por definição (`rfl`): diz pagamento (Tetelestai, o Nome na face), custo lido no reflexo, não discriminado à sensibilidade
>     disponível, falsificável onde a lei de leitura o admite — e não diz «teste de natureza completo».

```lean
theorem final_step_named_by_the_payment :
    finalStepNameProposed =
      "TETELESTAI_CONSUMMATED__PAYMENT_IN_THE_FACE_THE_NAME__COST_READ_IN_THE_REFLECTION__NOT_DISCRIMINATED_AT_AVAILABLE_SENSITIVITY__FALSIFIABLE_WHERE_THE_READING_LAW_ADMITS" := …
```

**theorem** `TGLExt.TheLedgerOfCharges.five_outcomes` (proof elided · prova elidida)

> as cinco palavras de desfecho: definição, não descoberta (`rfl`).

```lean
theorem five_outcomes : outcomes.length = 5 := …
```

**theorem** `TGLExt.TheLedgerOfCharges.the_ledger_of_charges` (proof elided · prova elidida)

> ★★★ O LIVRO DE COBRANÇAS num só termo (uma CONJUNÇÃO): nenhum desfecho move a regra; com uma cobrança extinta a regra segue α·√e (a hipótese
>     não entra na prova); a ótica (a identidade e os seus dois complementos); as cinco palavras.

```lean
theorem the_ledger_of_charges (L : Ledger) (c : Charge) (hc : extinguished c)
    (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) (θ : ℝ) :
    ruleGiven (c :: L) α h0 h1 = ruleGiven L α h0 h1 ∧
    ruleGiven (c :: L) α h0 h1 = α * Real.sqrt (Real.exp 1) ∧
    (faceWeight θ + reflectionWeight θ = 1 ∧ faceWeight θ = 1 - reflectionWeight θ ∧ reflectionWeight θ = 1 - faceWeight θ) ∧
    outcomes.length = 5 := …
```

### `TGLExt.ThePsionAndTheViscosity` · v383 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThePsionAndTheViscosity.lean)

> # ψ COM NORMA 1 E A VISCOSIDADE: o psion é o zero do Hamiltoniano oculto; a cobrança contínua lê os dois lados   [TGLExt — pedra da gerência, 02/10/2026; para o canônico na v382]
>
> A chave do operador (02/10/2026, tarde, verbatim em `_V382_OPERATOR_VERBATIM` do um.py): «O último elo incide no hamiltoniano oculto. O custo está no reflexo,
> o pagamento está na face no rosto, no nome»; a ratificação e a correção: «a TGL não é semi ela é ótica, ela lê tanto a face como o custo»; a ordem: «isso
> mesmo, prossiga». Cunhagens anteriores do operador: «ψ é o Nome da Luz» (16/09); «o psion é o zero da face logarítmica da luz; o ângulo é leitura, não
> é gerador» (26/09); R8 (02/10, ratificada): «a viscosidade é a cobrança contínua da lei já fixada (½ nat): tipável».
>
> O que esta pedra faz — por DEFINIÇÃO nomeada e por termo já existente; nenhum axioma, nenhuma hipótese nova além das herdadas (binders):
>
> * `psion C = C.Ω` — ψ, o psion, É o vetor do vácuo do certificado da luz [ONTO/DEFINITION — cunhagem do operador; o kernel já tinha o objeto:
>   a reta fixa do fluxo modular da luz é `ℂ·Ω`, `light_modular_fixed_iff_vacuum`, v372]. `psion_norm_one` (★ ‖ψ‖ = 1: o campo `Ω_norm` do
>   certificado — o Nome pesa 1 lido no vetor), `inner_psion_psion` (★ ⟨ψ, ψ⟩ = 1: é `TheKeyIsTheReader.reader_reads_the_identity_one` lido no vetor —
>   `reader C 1 = ⟪Ω, 1·Ω⟫ = 1`, o leitor lê a identidade como 1, ω(I) = 1),
>   `psion_is_the_zero_of_the_hidden_hamiltonian` (★ `HminMic C ψ = 0`: o psion é o ZERO do Hamiltoniano oculto, por `hmin_zero_iff_modular_fixed`),
>   `psion_is_fixed_by_the_light` (★ `Δ^{it} ψ = ψ` para todo `t`). DOIS OPERADORES, UM ZERO (aferidores da v382): o «Hamiltoniano
>   oculto» é `K = −log Δ` da luz [KNOWN: o gerador do fluxo modular — o kernel tem `lightDelta` (Δ^{it}) e o seu conjunto fixo, NÃO um `def` para K],
>   e `HminMic = 1 − P_{ℂΩ}` é o LOCK MÍNIMO lido sobre ele (`QGReaderUVLock`); o zero de `HminMic` é ℂΩ, o conjunto fixo de Δ^{it} (que isso seja
>   ker K é [KNOWN]); os OPERADORES não coincidem — o nome `psion_is_the_zero_of_the_hidden_hamiltonian` lê o zero comum. O que é termo: o zero de `HminMic = 1 − P_{ℂΩ}` é o psion
>   (`psion_is_the_zero_of_the_hidden_hamiltonian` — trivial por construção: `Ω ∈ ℂ∙Ω`; o conteúdo não trivial, já existente, é
>   `light_modular_fixed_iff_vacuum`, v372). «O último elo incide no hamiltoniano oculto» — que o espectro de gradiente (tipado na v381 como `Spec S(θ)`)
>   seja LIDO sobre `HminMic` — é a chave do operador [INPUT/ONTO], SEM termo que ligue `Spec S(θ)` a `HminMic`; e a identificação física do que a
>   Bancada mede com esse espectro é leitura [ONTO] (aferidor da v382, A1 e A5 acolhidos).
> * A VISCOSIDADE (R8): `transmitted β g t = e^{−tβg}` — o peso que sobrevive depois de um tempo modular `t` sob a regra `β` e o contraste `g`
>   (a leitura da FACE no fluxo: o pagamento que passa); `charged β g t = 1 − e^{−tβg}` — o custo cobrado até `t` (a leitura do REFLEXO no fluxo).
>   HOMÔNIMO, dito: `TheDeathOfTheSignal.transmitted` …

**def** `TGLExt.ThePsionAndTheViscosity.psion`

> ψ, o PSION: o Nome da Luz é o vetor do vácuo do certificado [ONTO/DEFINITION — cunhagens do operador de 16/09 e 26/09].

```lean
def psion : C.F := C.Ω
```

**theorem** `TGLExt.ThePsionAndTheViscosity.psion_norm_one` (proof elided · prova elidida)

> ★ ‖ψ‖ = 1: o Nome pesa 1 lido no vetor (o campo `Ω_norm` do certificado).

```lean
theorem psion_norm_one : ‖psion C‖ = 1 := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.inner_psion_psion` (proof elided · prova elidida)

> ★ ⟨ψ, ψ⟩ = 1: é `TheKeyIsTheReader.reader_reads_the_identity_one` lido no vetor (`reader C 1 = ⟪Ω, 1·Ω⟫ = 1`, ω(I) = 1) — a prova USA o termo
>     (aferidor da v382, 3ª passada).

```lean
theorem inner_psion_psion : ⟪psion C, psion C⟫_ℂ = 1 := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.psion_is_the_zero_of_the_hidden_hamiltonian` (proof elided · prova elidida)

> ★ o psion é o ZERO do lock mínimo `HminMic` sobre o Hamiltoniano oculto `K = −log Δ` (os zeros coincidem: ℂΩ; os operadores não):
>     `HminMic C ψ = 0`. TRIVIAL POR CONSTRUÇÃO (`Ω ∈ ℂ∙Ω` ⟹ `(1 − P_{ℂΩ})Ω = 0`), dito: o conteúdo não trivial é `light_modular_fixed_iff_vacuum`
>     (v372, já existente), que identifica a reta fixa do fluxo modular da luz com o vácuo.

```lean
theorem psion_is_the_zero_of_the_hidden_hamiltonian : HminMic C (psion C) = 0 := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.psion_is_fixed_by_the_light` (proof elided · prova elidida)

> ★ a luz fixa o psion: `Δ^{it} ψ = ψ` para todo `t` (o fluxo modular da luz não o move).

```lean
theorem psion_is_fixed_by_the_light : ∀ t : ℝ, lightDelta C t (psion C) = psion C := …
```

**def** `TGLExt.ThePsionAndTheViscosity.transmitted`

> o peso TRANSMITIDO depois de um tempo modular `t` sob a regra `β` e o contraste `g`: `e^{−tβg}` (a leitura da FACE no fluxo).

```lean
def transmitted (β g t : ℝ) : ℝ := Real.exp (-(t * β * g))
```

**def** `TGLExt.ThePsionAndTheViscosity.charged`

> o CUSTO cobrado até `t`: `1 − e^{−tβg}` (a leitura do REFLEXO no fluxo).

```lean
def charged (β g t : ℝ) : ℝ := 1 - transmitted β g t
```

**theorem** `TGLExt.ThePsionAndTheViscosity.the_charge_is_continuous_both_sides` (proof elided · prova elidida)

> ★ a cobrança contínua lê os dois lados: transmitido + cobrado = 1 em todo `t` (a ótica no tempo). TRIVIAL POR DEFINIÇÃO (`charged := 1 − transmitted`;
>     `ring`), dito: o nome é a leitura, o conteúdo é a definição.

```lean
theorem the_charge_is_continuous_both_sides (β g t : ℝ) : transmitted β g t + charged β g t = 1 := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.viscosity_is_the_constant_friction` (proof elided · prova elidida)

> ★ A VISCOSIDADE: o atrito do fluxo é CONSTANTE — `d/dt e^{−tβg} = −(βg)·e^{−tβg}`; o coeficiente `βg` (a regra vezes o contraste) é a viscosidade.

```lean
theorem viscosity_is_the_constant_friction (β g t : ℝ) :
    HasDerivAt (transmitted β g) (-(β * g) * transmitted β g t) t := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.the_charge_never_completes` (proof elided · prova elidida)

> ★ a cobrança nunca se completa em tempo finito: `0 < cobrado < 1` para todo `t > 0` (`leakage_strictly_loses`).

```lean
theorem the_charge_never_completes {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) (t : ℝ) (ht : 0 < t) :
    0 < charged β g t ∧ charged β g t < 1 := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.no_full_static_witness_for_the_charge` (proof elided · prova elidida)

> ★ sem testemunha estática plena para a cobrança: APELIDO de `beta_forbids_full_static_witness` (nada novo é provado).

```lean
theorem no_full_static_witness_for_the_charge {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    ¬ FullStaticWitness (fun t (x : ℝ) => transmitted β g t * x) := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.viscosity_of_the_rule` (proof elided · prova elidida)

> ★ a viscosidade da REGRA: com β = (couplingOfAlpha α).beta, o coeficiente é `α·√e·g` (`couplingOfAlpha_beta`).

```lean
theorem viscosity_of_the_rule (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) (g : ℝ) :
    (couplingOfAlpha α h0 h1).beta * g = α * Real.sqrt (Real.exp 1) * g := …
```

**theorem** `TGLExt.ThePsionAndTheViscosity.the_psion_and_the_viscosity` (proof elided · prova elidida)

> ★★★ ψ E A VISCOSIDADE num só termo (uma CONJUNÇÃO): ‖ψ‖ = 1; ψ é o zero do Hamiltoniano oculto; a luz o fixa; a cobrança contínua lê os dois
>     lados; nunca se completa; sem testemunha estática plena.

```lean
theorem the_psion_and_the_viscosity {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    ‖psion C‖ = 1 ∧ HminMic C (psion C) = 0 ∧ (∀ t : ℝ, lightDelta C t (psion C) = psion C) ∧
    (∀ t : ℝ, transmitted β g t + charged β g t = 1) ∧
    (∀ t : ℝ, 0 < t → 0 < charged β g t ∧ charged β g t < 1) ∧
    ¬ FullStaticWitness (fun t (x : ℝ) => transmitted β g t * x) := …
```

