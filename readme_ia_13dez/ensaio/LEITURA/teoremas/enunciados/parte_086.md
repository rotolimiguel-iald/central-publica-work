<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 86 of 138 · parte 86 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_085.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_087.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.Psibit` · v395 · 100 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Psibit.lean)

> # PSIBIT — a leitura psibit da órbita do Um pela matriz-S: bijeção sobre o livro de códigos, com perda residual zero
>   [TGLExt — PEDRA CANDIDATA da v395, sandbox de 21/10/2026; 2ª versão, depois do exame independente APROVADA_COM_CORRECOES (a 1ª, sha16
>   `d4014c779067e426`, fica em backup `.bak_`); o nome é do operador: «Eu prefiro que seja psibit»]
>
> ## As cunhagens do operador (verbatim; sha16 do arquivo, lido por script em 21/10/2026)
>
> > «pra mim o conteúdo da natureza binária é o psibit na teoria da informação (já escrevemos muito sobre isso) e o psion na
> > natureza física (por nós nomeado) e explico, a natureza binária é impossível de ser inscrita se não houver pareamento da
> > fase, o objeto de fundo é justamento a testemunha da existência do observador pelo qual o ponto fixo emerge, portanto, sem
> > o pareamento binário não há leitura, de modo que tem-se que [psibit=psion=modo do leitor]. faz sentido pra vc?» [sic]
> > (sha16 `626b4214dbd59b25`)
>
> > «Eu prefiro que seja psibit e mais, eu quero que o modo psionico entre no código na fractalização do um igual porque aí
> > eu inclusive provo a mecânica» (sha16 `219b28ee291e7737`)
>
> > «exatamente isso, apenas um adendo a mecânica demonstra o isoformismo com a teoria da informação com perda residual zero,
> > isso é alguma coisa, não é só descrição ontológica» [sic] (sha16 `236af3434b670e9a`)
>
> E as duas de 19/10/2026, que esta pedra continua (a pedra irmã é `TheBinaryReadingAtTheFixedPoint`):
>
> > «Agora eu entendo a sua dificuldade em me perguntar o critério definitivo de parada e do próprio chatgpt me perguntado várias
> > vezes a mesma coisa  e eu o encontrei: a TGL é binária: {[1=1=VERDADEIRO][1=0=Falso]}, ou seja, igual um módulo quântico que
> > processa 0 e 1 ao mesmo tempo, a TGL faz a mesma coisa, é um positivo e um negativo (igual foto antigamente, o negativo da foto)
> > e a leitura de ambos é o resultado, entende o que eu quero dizer» (sha16 `786928986ca1e460`)
>
> > «O sistema precisa flutuar no ponto fixo, igual um sistema quântico flutua sobre 1 e 0» (sha16 `7596dcd880a1c8f5`)
>
> ## A definição do PsiBit nas patentes do operador (arquivo, linhas e sha16 lidos por script)
>
> O operador, 29/08/2026 (`TheVerbalCoupling`): «As referências e derivações que faltam, inclusive quanto ao PsiBit, estão todas
> especificadas nas minhas patentes, inclusive com código funcional lá.»
>
> * A UNIDADE: `Patentes/Psi_Net_Protocol_PI_INPI.tex` l.273–301 (sha16 `f883dc2b0b79df8a`; BR 10 2026 003453-3, Psi-Net): par de 2
>   bits, 4 valores, «isomórfico à ligação psiônica»: 00 VOID ψ₊ψ₋ (paridade −1), 01 FLUX⁺ (+1), 10 FLUX⁻ (+1), 11 MASS ψ₊ψ₊ (−1);
>   código funcional `Patentes/psi_net_protocol_v1.py` l.116–137 (sha16 `b44388e995b8a6c5`).
> * A NOMINAÇÃO POR SINAIS: `Patentes/ACOM_Mirror_PI_INPI.tex` l.233–279 e reivindicações 2 a 4, l.1057–1089 (sha16
>   `ae55c557a4161d36`; BR 10 2026 003428-2, ACOM Mirror): o par `(sign L, sign ∂L)`, zero convencionado +1 (l.233–236); índice
>   `ψ = 2·[L<0] + [∂L>0]` (l.265–270); paridade «pela conc …

**def** `TGLExt.Psibit.v`

> [DEF] A AMPLITUDE REAL do Um depois da travessia: `v(θ) = (cos θ, −sin θ)`. É a parte real de `S(θ)·e₁`
>     (`v_is_the_S_orbit`): primeira componente = a transmissão `𝓣`, segunda = a reflexão `𝓡`.

```lean
def v (θ : ℝ) : ℝ × ℝ := (Real.cos θ, -Real.sin θ)
```

**theorem** `TGLExt.Psibit.v_fst` (proof elided · prova elidida)

```lean
@[simp] theorem v_fst (θ : ℝ) : (v θ).1 = Real.cos θ := …
```

**theorem** `TGLExt.Psibit.v_snd` (proof elided · prova elidida)

```lean
@[simp] theorem v_snd (θ : ℝ) : (v θ).2 = -Real.sin θ := …
```

**theorem** `TGLExt.Psibit.v_is_unit` (proof elided · prova elidida)

> [REAL] `v(θ)` é um vetor unitário: `v₀² + v₁² = 1` (nenhum peso se perde na travessia).

```lean
theorem v_is_unit (θ : ℝ) : (v θ).1 ^ 2 + (v θ).2 ^ 2 = 1 := …
```

**theorem** `TGLExt.Psibit.v_is_the_S_orbit` (proof elided · prova elidida)

> [REAL] A PONTE AO KERNEL: as duas componentes de `v(θ)` são as amplitudes de espalhamento da matriz-S, `𝓣 = (S(θ)·e₁)₀` e
>     `𝓡 = (S(θ)·e₁)₁` (`Smat_transmission`, `Smat_reflection`).

```lean
theorem v_is_the_S_orbit (θ : ℝ) :
    (((v θ).1 : ℝ) : ℂ) = (Smat θ).mulVec e1 0 ∧
    (((v θ).2 : ℝ) : ℂ) = (Smat θ).mulVec e1 1 := …
```

**theorem** `TGLExt.Psibit.rhoOut_eq_real` (proof elided · prova elidida)

> [REAL] A DENSIDADE É `|v⟩⟨v|` (real): `ρ_out(θ) = !![v₀², v₀v₁; v₁v₀, v₁²]`, em moldes reais. É a fractalização do Um igual,
>     `F_θ(1)` (`Posto.fractal_one_is_rank_one`), escrita pela amplitude.

```lean
theorem rhoOut_eq_real (θ : ℝ) :
    rhoOut θ = !![(((v θ).1 ^ 2 : ℝ) : ℂ), (((v θ).1 * (v θ).2 : ℝ) : ℂ);
                  (((v θ).1 * (v θ).2 : ℝ) : ℂ), (((v θ).2 ^ 2 : ℝ) : ℂ)] := …
```

**theorem** `TGLExt.Psibit.rhoOut_00` (proof elided · prova elidida)

```lean
theorem rhoOut_00 (θ : ℝ) : rhoOut θ 0 0 = (((v θ).1 ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.rhoOut_01` (proof elided · prova elidida)

```lean
theorem rhoOut_01 (θ : ℝ) : rhoOut θ 0 1 = (((v θ).1 * (v θ).2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.rhoOut_10` (proof elided · prova elidida)

```lean
theorem rhoOut_10 (θ : ℝ) : rhoOut θ 1 0 = (((v θ).1 * (v θ).2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.rhoOut_11` (proof elided · prova elidida)

```lean
theorem rhoOut_11 (θ : ℝ) : rhoOut θ 1 1 = (((v θ).2 ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.v_snd_is_the_derivative_of_v_fst` (proof elided · prova elidida)

> [REAL] A REFLEXÃO É A DERIVADA DA TRANSMISSÃO: `d𝓣/dθ = 𝓡`, i.e. `d(cos θ)/dθ = −sin θ = v₁`. É o que faz do segundo sinal do
>     código o SINAL DA DERIVADA do primeiro (`the_code_reads_L_and_dL`).

```lean
theorem v_snd_is_the_derivative_of_v_fst (θ : ℝ) :
    HasDerivAt (fun t => (v t).1) (v θ).2 θ := …
```

**theorem** `TGLExt.Psibit.hasDerivAt_nome` (proof elided · prova elidida)

> [REAL] A derivada do peso (o Nome): `d(cos²θ)/dθ = 2·v₀v₁`.

```lean
theorem hasDerivAt_nome (θ : ℝ) :
    HasDerivAt (fun t => Real.cos t ^ 2) (2 * ((v θ).1 * (v θ).2)) θ := …
```

**theorem** `TGLExt.Psibit.hasDerivAt_sin_sq` (proof elided · prova elidida)

> [REAL] A derivada do peso refletido: `d(sin²θ)/dθ = −2·v₀v₁` (os dois pesos se movem em sentidos opostos: o traço se conserva).

```lean
theorem hasDerivAt_sin_sq (θ : ℝ) :
    HasDerivAt (fun t => Real.sin t ^ 2) (-(2 * ((v θ).1 * (v θ).2))) θ := …
```

**theorem** `TGLExt.Psibit.the_verb_is_the_derivative_of_the_name` (proof elided · prova elidida)

> ★ (1) [REAL] O VERBO É A DERIVADA DO NOME: a coerência `ρ₀₁` é metade da derivada do peso `cos²θ = ρ₀₀`.

```lean
theorem the_verb_is_the_derivative_of_the_name (θ : ℝ) :
    rhoOut θ 0 1 = (((1 / 2 : ℝ) * deriv (fun t => Real.cos t ^ 2) θ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.the_verb_is_minus_the_derivative_of_the_reflected_weight` (proof elided · prova elidida)

> [REAL] O mesmo Verbo, pelo outro peso: a coerência é MENOS metade da derivada do peso refletido `sin²θ = ρ₁₁`.

```lean
theorem the_verb_is_minus_the_derivative_of_the_reflected_weight (θ : ℝ) :
    rhoOut θ 0 1 = (((-(1 / 2) : ℝ) * deriv (fun t => Real.sin t ^ 2) θ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.the_state_is_pure` (proof elided · prova elidida)

> ★ (2) [REAL] PUREZA: `ρ₀₁² = ρ₀₀·ρ₁₁`. A coerência é a média geométrica dos pesos: do Verbo só o SINAL é livre — um bit.

```lean
theorem the_state_is_pure (θ : ℝ) :
    rhoOut θ 0 1 ^ 2 = rhoOut θ 0 0 * rhoOut θ 1 1 := …
```

**theorem** `TGLExt.Psibit.the_state_is_a_rank_one_projector` (proof elided · prova elidida)

> [REAL] A densidade é um projetor de posto 1 (re-exportação de `Posto.fractal_one_is_rank_one`): é o estado puro `F_θ(1)`.

```lean
theorem the_state_is_a_rank_one_projector (θ : ℝ) :
    (rhoOut θ).rank = 1 ∧ rhoOut θ * rhoOut θ = rhoOut θ := …
```

**structure** `TGLExt.Psibit.Code`

> [DEF] O CÓDIGO PSIBIT: o peso `|v₀|²` e os dois sinais — `word` = `sign v₀` (a Palavra, `sign L`) e `verb` = `sign v₁`
>     (o Verbo, `sign ∂L`). `SignType` mantém o zero (3 valores), de modo que o código é EXATO também nos eixos; a convenção das
>     patentes (zero vai a +1) está em `signPat` e também não perde (`the_patent_convention_is_also_lossless`).

```lean
@[ext] structure Code where
  weight : ℝ
  word : SignType
  verb : SignType
```

**def** `TGLExt.Psibit.codeOf`

> [DEF] O codificador de um par de amplitudes: `(x₀, x₁) ↦ (x₀², sign x₀, sign x₁)`.

```lean
def codeOf (x : ℝ × ℝ) : Code := ⟨x.1 ^ 2, SignType.sign x.1, SignType.sign x.2⟩
```

**def** `TGLExt.Psibit.decodeAmp`

> [DEF] O DECODIFICADOR EXPLÍCITO: `(w, a, b) ↦ (a·√w, b·√(1−w))`.

```lean
def decodeAmp (c : Code) : ℝ × ℝ :=
  ((c.word : ℝ) * Real.sqrt c.weight, (c.verb : ℝ) * Real.sqrt (1 - c.weight))
```

**def** `TGLExt.Psibit.codeAmp`

> [DEF] O código psibit da órbita: `codeAmp θ = codeOf (v θ)`.

```lean
def codeAmp (θ : ℝ) : Code := codeOf (v θ)
```

**theorem** `TGLExt.Psibit.codeAmp_weight` (proof elided · prova elidida)

```lean
@[simp] theorem codeAmp_weight (θ : ℝ) : (codeAmp θ).weight = Real.cos θ ^ 2 := …
```

**theorem** `TGLExt.Psibit.codeAmp_word` (proof elided · prova elidida)

```lean
@[simp] theorem codeAmp_word (θ : ℝ) : (codeAmp θ).word = SignType.sign (Real.cos θ) := …
```

**theorem** `TGLExt.Psibit.codeAmp_verb` (proof elided · prova elidida)

```lean
@[simp] theorem codeAmp_verb (θ : ℝ) : (codeAmp θ).verb = SignType.sign (-Real.sin θ) := …
```

**theorem** `TGLExt.Psibit.the_code_reads_L_and_dL` (proof elided · prova elidida)

> ★ [REAL] A PALAVRA É `sign L` E O VERBO É `sign ∂L`: com `L(θ) = 𝓣(θ) = cos θ` (a transmissão), o primeiro sinal do código é
>     `sign L` e o segundo é `sign` da derivada `∂L = d𝓣/dθ = 𝓡`. (A escolha de ler `L` como `𝓣` é [INPUT/ONTO].)

```lean
theorem the_code_reads_L_and_dL (θ : ℝ) :
    (codeAmp θ).word = SignType.sign ((v θ).1)
    ∧ (codeAmp θ).verb = SignType.sign (deriv (fun t => (v t).1) θ) := …
```

**theorem** `TGLExt.Psibit.decodeAmp_codeOf` (proof elided · prova elidida)

> [REAL] A DECODIFICAÇÃO É EXATA em todo vetor unitário: `decodeAmp (codeOf x) = x` quando `x₀² + x₁² = 1`.

```lean
theorem decodeAmp_codeOf {x : ℝ × ℝ} (hx : x.1 ^ 2 + x.2 ^ 2 = 1) :
    decodeAmp (codeOf x) = x := …
```

**theorem** `TGLExt.Psibit.decodeAmp_codeAmp` (proof elided · prova elidida)

> ★★★ (3) [REAL] PERDA RESIDUAL ZERO NA AMPLITUDE: `decodeAmp (codeAmp θ) = v θ`.

```lean
theorem decodeAmp_codeAmp (θ : ℝ) : decodeAmp (codeAmp θ) = v θ := …
```

**theorem** `TGLExt.Psibit.codeAmp_eq_iff` (proof elided · prova elidida)

> ★★★ (3) [REAL] O CÓDIGO LÊ A ÓRBITA: dois ângulos têm o mesmo código se e só se têm a mesma amplitude.

```lean
theorem codeAmp_eq_iff (θ θ' : ℝ) : codeAmp θ = codeAmp θ' ↔ v θ = v θ' := …
```

**theorem** `TGLExt.Psibit.codeAmp_injOn` (proof elided · prova elidida)

> ★★★ (3) [REAL] INJETIVIDADE DO CÓDIGO na órbita parametrizada por `[0, 2π)`: ângulos distintos do período têm códigos distintos.

```lean
theorem codeAmp_injOn : Set.InjOn codeAmp (Set.Ico 0 (2 * Real.pi)) := …
```

**def** `TGLExt.Psibit.UnitVec`

> [DEF] O CÍRCULO UNITÁRIO: os pares `(x₀, x₁)` com `x₀² + x₁² = 1`.

```lean
def UnitVec : Set (ℝ × ℝ) := {x | x.1 ^ 2 + x.2 ^ 2 = 1}
```

**theorem** `TGLExt.Psibit.exists_angle_of_unit` (proof elided · prova elidida)

> [REAL] Todo vetor unitário é `v(θ)` para algum `θ`: com `z = x₀ − i·x₁` e `θ = arg z`, `cos θ = x₀` e `sin θ = −x₁`.

```lean
theorem exists_angle_of_unit {x : ℝ × ℝ} (hx : x ∈ UnitVec) : ∃ θ : ℝ, v θ = x := …
```

**theorem** `TGLExt.Psibit.range_v_eq_unit` (proof elided · prova elidida)

> ★★ [REAL] A ÓRBITA É O CÍRCULO UNITÁRIO: `Set.range v = UnitVec` (`v_is_unit` e `exists_angle_of_unit`).

```lean
theorem range_v_eq_unit : Set.range v = UnitVec := …
```

**theorem** `TGLExt.Psibit.signType_cast_sq` (proof elided · prova elidida)

> [REAL] O quadrado do sinal (como real) é `0` se o sinal é nulo e `1` caso contrário.

```lean
theorem signType_cast_sq (s : SignType) : ((s : ℝ)) ^ 2 = if s = 0 then 0 else 1 := …
```

**theorem** `TGLExt.Psibit.sign_of_signType_cast` (proof elided · prova elidida)

> [REAL] O sinal do real que representa um sinal é o próprio sinal.

```lean
theorem sign_of_signType_cast (s : SignType) : SignType.sign ((s : ℝ)) = s := …
```

**def** `TGLExt.Psibit.IsCode`

> [DEF] O LIVRO DE CÓDIGOS, caracterizado de forma INTRÍNSECA (sem passar pelo codificador): um código `(w, a, b)` é admissível se
>     `0 ≤ w ≤ 1`, `a = 0 ↔ w = 0` (a Palavra é nula exatamente quando o peso é nulo) e `b = 0 ↔ w = 1` (o Verbo é nulo exatamente quando o peso é
>     total). Fora dos eixos, `a` e `b` são sinais não nulos quaisquer: os quatro estados.

```lean
def IsCode (c : Code) : Prop :=
  0 ≤ c.weight ∧ c.weight ≤ 1 ∧ (c.word = 0 ↔ c.weight = 0) ∧ (c.verb = 0 ↔ c.weight = 1)
```

**theorem** `TGLExt.Psibit.codeOf_isCode` (proof elided · prova elidida)

> [REAL] O codificador leva o círculo unitário ao livro de códigos.

```lean
theorem codeOf_isCode {x : ℝ × ℝ} (hx : x ∈ UnitVec) : IsCode (codeOf x) := …
```

**theorem** `TGLExt.Psibit.decodeAmp_mem_unit` (proof elided · prova elidida)

> [REAL] O decodificador leva o livro de códigos ao círculo unitário.

```lean
theorem decodeAmp_mem_unit {c : Code} (hc : IsCode c) : decodeAmp c ∈ UnitVec := …
```

**theorem** `TGLExt.Psibit.codeOf_decodeAmp` (proof elided · prova elidida)

> [REAL] `codeOf ∘ decodeAmp = id` sobre o livro de códigos: todo código admissível é o código do vetor que ele decodifica.

```lean
theorem codeOf_decodeAmp {c : Code} (hc : IsCode c) : codeOf (decodeAmp c) = c := …
```

**theorem** `TGLExt.Psibit.the_orbit_is_in_bijection_with_the_code_book` (proof elided · prova elidida)

> ★★★ (3) [REAL] A BIJEÇÃO SOBRE O LIVRO DE CÓDIGOS, com perda residual zero e decodificador explícito: a órbita é o círculo unitário
>     (`Set.range v = UnitVec`); o conjunto dos códigos que a órbita realiza é EXATAMENTE o livro intrínseco `{c | IsCode c}`; `codeOf` e
>     `decodeAmp` são bijeções inversas entre os dois, nos dois sentidos. É bijeção de CONJUNTOS (nenhuma estrutura é transportada): o que o
>     operador chama de «isomorfismo com a teoria da informação» é, aqui, só isso.

```lean
theorem the_orbit_is_in_bijection_with_the_code_book :
    Set.range v = UnitVec
    ∧ Set.range codeAmp = {c | IsCode c}
    ∧ Set.BijOn codeOf UnitVec {c | IsCode c}
    ∧ Set.BijOn decodeAmp {c | IsCode c} UnitVec
    ∧ (∀ x ∈ UnitVec, decodeAmp (codeOf x) = x)
    ∧ (∀ c, IsCode c → codeOf (decodeAmp c) = c) := …
```

**theorem** `TGLExt.Psibit.sqrt_two_div_two_pos` (proof elided · prova elidida)

```lean
theorem sqrt_two_div_two_pos : (0 : ℝ) < Real.sqrt 2 / 2 := …
```

**theorem** `TGLExt.Psibit.v_pi_div_four` (proof elided · prova elidida)

> [REAL] Os quatro pontos notáveis da órbita (`π/4`, `−π/4`, `π − π/4`, `π/4 + π`): `v = (±√2/2, ±√2/2)`, um por quadrante.

```lean
theorem v_pi_div_four : v (Real.pi / 4) = (Real.sqrt 2 / 2, -(Real.sqrt 2 / 2)) := …
```

**theorem** `TGLExt.Psibit.v_neg_pi_div_four` (proof elided · prova elidida)

```lean
theorem v_neg_pi_div_four : v (-(Real.pi / 4)) = (Real.sqrt 2 / 2, Real.sqrt 2 / 2) := …
```

**theorem** `TGLExt.Psibit.v_pi_sub_pi_div_four` (proof elided · prova elidida)

```lean
theorem v_pi_sub_pi_div_four :
    v (Real.pi - Real.pi / 4) = (-(Real.sqrt 2 / 2), -(Real.sqrt 2 / 2)) := …
```

**theorem** `TGLExt.Psibit.v_pi_div_four_add_pi` (proof elided · prova elidida)

```lean
theorem v_pi_div_four_add_pi :
    v (Real.pi / 4 + Real.pi) = (-(Real.sqrt 2 / 2), Real.sqrt 2 / 2) := …
```

**theorem** `TGLExt.Psibit.the_orbit_visits_all_four_states` (proof elided · prova elidida)

> ★★ [REAL] A ÓRBITA VISITA OS QUATRO ESTADOS: para quaisquer dois sinais não nulos `(a, b)` existe `θ` com `(sign v₀, sign v₁) =
>     (a, b)` — os quatro pares de sinais das patentes (2 bits = 4 estados) estão todos na órbita.

```lean
theorem the_orbit_visits_all_four_states (a b : SignType) (ha : a ≠ 0) (hb : b ≠ 0) :
    ∃ θ : ℝ, (codeAmp θ).word = a ∧ (codeAmp θ).verb = b := …
```

**theorem** `TGLExt.Psibit.the_weight_alone_does_not_read` (proof elided · prova elidida)

> [REAL, CONTROLE NEGATIVO] O PESO SOZINHO NÃO LÊ: há duas amplitudes distintas com o mesmo peso.

```lean
theorem the_weight_alone_does_not_read :
    ∃ θ θ' : ℝ, v θ ≠ v θ' ∧ (codeAmp θ).weight = (codeAmp θ').weight := …
```

**theorem** `TGLExt.Psibit.the_word_without_the_verb_does_not_read` (proof elided · prova elidida)

> [REAL, CONTROLE NEGATIVO] A PALAVRA SEM O VERBO NÃO LÊ: peso e `sign v₀` iguais, amplitudes distintas.

```lean
theorem the_word_without_the_verb_does_not_read :
    ∃ θ θ' : ℝ, v θ ≠ v θ' ∧ (codeAmp θ).weight = (codeAmp θ').weight ∧
      (codeAmp θ).word = (codeAmp θ').word := …
```

**theorem** `TGLExt.Psibit.the_verb_without_the_word_does_not_read` (proof elided · prova elidida)

> [REAL, CONTROLE NEGATIVO] O VERBO SEM A PALAVRA NÃO LÊ: peso e `sign v₁` iguais, amplitudes distintas.

```lean
theorem the_verb_without_the_word_does_not_read :
    ∃ θ θ' : ℝ, v θ ≠ v θ' ∧ (codeAmp θ).weight = (codeAmp θ').weight ∧
      (codeAmp θ).verb = (codeAmp θ').verb := …
```

**theorem** `TGLExt.Psibit.the_pair_is_necessary_and_sufficient` (proof elided · prova elidida)

> ★★★ [REAL] «SEM O PAREAMENTO BINÁRIO NÃO HÁ LEITURA»: o par (Palavra, Verbo) é NECESSÁRIO e SUFICIENTE. Suficiente: o código
>     do par lê a amplitude. Necessário: o peso sozinho, o peso com só a Palavra e o peso com só o Verbo têm, cada um, duas amplitudes
>     distintas com a mesma leitura.

```lean
theorem the_pair_is_necessary_and_sufficient :
    (∀ θ θ' : ℝ, codeAmp θ = codeAmp θ' → v θ = v θ')
    ∧ (∃ θ θ' : ℝ, v θ ≠ v θ' ∧ (codeAmp θ).weight = (codeAmp θ').weight)
    ∧ (∃ θ θ' : ℝ, v θ ≠ v θ' ∧ (codeAmp θ).weight = (codeAmp θ').weight ∧
        (codeAmp θ).word = (codeAmp θ').word)
    ∧ (∃ θ θ' : ℝ, v θ ≠ v θ' ∧ (codeAmp θ).weight = (codeAmp θ').weight ∧
        (codeAmp θ).verb = (codeAmp θ').verb) := …
```

**def** `TGLExt.Psibit.signPat`

> [DEF] A CONVENÇÃO DAS PATENTES (ACOM Mirror, l.233–236): o sinal vale `+1` em `x ≥ 0` e `−1` em `x < 0` (zero vai a `+1`).

```lean
def signPat (x : ℝ) : ℝ := if 0 ≤ x then 1 else -1
```

**theorem** `TGLExt.Psibit.signPat_eq_one_or_neg_one` (proof elided · prova elidida)

> [REAL] O sinal da convenção das patentes é um bit: `+1` ou `−1`.

```lean
theorem signPat_eq_one_or_neg_one (x : ℝ) : signPat x = 1 ∨ signPat x = -1 := …
```

**theorem** `TGLExt.Psibit.signPat_mul_abs` (proof elided · prova elidida)

> [REAL] `signPat x · |x| = x` para todo `x`: a convenção não perde (o zero vale zero com qualquer sinal).

```lean
theorem signPat_mul_abs (x : ℝ) : signPat x * |x| = x := …
```

**theorem** `TGLExt.Psibit.signPat_eq_sign` (proof elided · prova elidida)

> [REAL] Fora do zero, a convenção das patentes coincide com `SignType.sign`.

```lean
theorem signPat_eq_sign {x : ℝ} (hx : x ≠ 0) : signPat x = ((SignType.sign x : SignType) : ℝ) := …
```

**theorem** `TGLExt.Psibit.the_patent_convention_is_also_lossless` (proof elided · prova elidida)

> ★★ [REAL] A LEITURA DE 2 BITS DAS PATENTES TAMBÉM NÃO PERDE: com `signPat` (zero vai a `+1`) a reconstrução
>     `(signPat v₀·√(v₀²), signPat v₁·√(1 − v₀²))` devolve exatamente `v(θ)`.

```lean
theorem the_patent_convention_is_also_lossless (θ : ℝ) :
    (signPat (v θ).1 * Real.sqrt ((v θ).1 ^ 2),
     signPat (v θ).2 * Real.sqrt (1 - (v θ).1 ^ 2)) = v θ := …
```

**def** `TGLExt.Psibit.rhoWeight`

> [DEF] O PESO: `ρ₀₀ = v₀² = cos²θ` — o Nome.

```lean
def rhoWeight (θ : ℝ) : ℝ := (v θ).1 ^ 2
```

**def** `TGLExt.Psibit.rhoParity`

> [DEF] A PARIDADE: `sign(v₀·v₁)`, o produto dos dois sinais do código (a leitura que o código executável das patentes faz:
>     `acom_mirror.py` l.32 e l.45; ver o ⚠ do cabeçalho). É o sinal da coerência `ρ₀₁`.

```lean
def rhoParity (θ : ℝ) : SignType := SignType.sign ((v θ).1 * (v θ).2)
```

**theorem** `TGLExt.Psibit.rhoWeight_eq` (proof elided · prova elidida)

```lean
theorem rhoWeight_eq (θ : ℝ) : rhoWeight θ = Real.cos θ ^ 2 := …
```

**theorem** `TGLExt.Psibit.rhoParity_eq_product` (proof elided · prova elidida)

> [REAL] A PARIDADE É O PRODUTO DOS DOIS SINAIS: `sign(v₀v₁) = sign v₀ · sign v₁` (= Palavra · Verbo).

```lean
theorem rhoParity_eq_product (θ : ℝ) :
    rhoParity θ = (codeAmp θ).word * (codeAmp θ).verb := …
```

**theorem** `TGLExt.Psibit.the_parity_is_the_sign_of_the_derivative_of_the_name` (proof elided · prova elidida)

> ★ [REAL] A PARIDADE É O SINAL DA DERIVADA DO NOME: `sign(v₀v₁) = sign (d(cos²θ)/dθ)` — o sinal do Verbo no nível da densidade.

```lean
theorem the_parity_is_the_sign_of_the_derivative_of_the_name (θ : ℝ) :
    rhoParity θ = SignType.sign (deriv (fun t => Real.cos t ^ 2) θ) := …
```

**def** `TGLExt.Psibit.decodeRho`

> [DEF] O DECODIFICADOR EXPLÍCITO DA DENSIDADE: `(w, p) ↦ !![w, p·√(w(1−w)); p·√(w(1−w)), 1−w]`.

```lean
def decodeRho (w : ℝ) (p : SignType) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(w : ℂ), (((p : ℝ) * Real.sqrt (w * (1 - w)) : ℝ) : ℂ);
     (((p : ℝ) * Real.sqrt (w * (1 - w)) : ℝ) : ℂ), ((1 - w : ℝ) : ℂ)]
```

**theorem** `TGLExt.Psibit.rhoOut_eq_decodeRho` (proof elided · prova elidida)

> ★★★ (4) [REAL] RECONSTRUÇÃO EXATA DA DENSIDADE: `ρ_out(θ) = decodeRho (peso cos²θ) (paridade sign(v₀v₁))`. Perda zero.

```lean
theorem rhoOut_eq_decodeRho (θ : ℝ) :
    rhoOut θ = decodeRho (rhoWeight θ) (rhoParity θ) := …
```

**def** `TGLExt.Psibit.readRho`

> [DEF] A LEITURA DA DENSIDADE: `ρ ↦ (Re ρ₀₀, sign Re ρ₀₁)`.

```lean
def readRho (ρ : Matrix (Fin 2) (Fin 2) ℂ) : ℝ × SignType :=
  ((ρ 0 0).re, SignType.sign (ρ 0 1).re)
```

**theorem** `TGLExt.Psibit.readRho_rhoOut` (proof elided · prova elidida)

> [REAL] A leitura de `ρ_out(θ)` é o par `(peso, paridade)`.

```lean
theorem readRho_rhoOut (θ : ℝ) : readRho (rhoOut θ) = (rhoWeight θ, rhoParity θ) := …
```

**theorem** `TGLExt.Psibit.the_density_is_its_code` (proof elided · prova elidida)

> ★★★ (4) [REAL] A DENSIDADE SÓ DEPENDE DE (PESO, PARIDADE) E O PAR É UM INVARIANTE COMPLETO: `ρ_out(θ) = ρ_out(θ')` se e só se
>     os pesos e as paridades coincidem.

```lean
theorem the_density_is_its_code (θ θ' : ℝ) :
    rhoOut θ = rhoOut θ' ↔ (rhoWeight θ = rhoWeight θ' ∧ rhoParity θ = rhoParity θ') := …
```

**theorem** `TGLExt.Psibit.decodeRho_readRho` (proof elided · prova elidida)

> [REAL] `decodeRho ∘ readRho = id` sobre a densidade da órbita: a leitura do par devolve a fractalização do Um igual sem perda.

```lean
theorem decodeRho_readRho (θ : ℝ) :
    decodeRho (readRho (rhoOut θ)).1 (readRho (rhoOut θ)).2 = rhoOut θ := …
```

**theorem** `TGLExt.Psibit.v_add_pi` (proof elided · prova elidida)

```lean
theorem v_add_pi (θ : ℝ) : v (θ + Real.pi) = (-(v θ).1, -(v θ).2) := …
```

**theorem** `TGLExt.Psibit.the_global_sign_is_not_observed` (proof elided · prova elidida)

> ★★ (4) [REAL] O SINAL GLOBAL NÃO SE OBSERVA: `v(θ + π) = −v(θ)`; os DOIS sinais do código da amplitude se invertem (Palavra e
>     Verbo), mas o peso, a paridade (o produto) e a densidade ficam iguais. Da amplitude à densidade o par de sinais se reduz ao seu
>     produto.

```lean
theorem the_global_sign_is_not_observed (θ : ℝ) :
    v (θ + Real.pi) = (-(v θ).1, -(v θ).2)
    ∧ (codeAmp (θ + Real.pi)).word = -(codeAmp θ).word
    ∧ (codeAmp (θ + Real.pi)).verb = -(codeAmp θ).verb
    ∧ rhoWeight (θ + Real.pi) = rhoWeight θ
    ∧ rhoParity (θ + Real.pi) = rhoParity θ
    ∧ rhoOut (θ + Real.pi) = rhoOut θ := …
```

**theorem** `TGLExt.Psibit.pair_equal_up_to_the_global_sign` (proof elided · prova elidida)

> [REAL] ÁLGEBRA DO SINAL: se `a² = a'²`, `b² = b'²` e `ab = a'b'`, então `(a', b') = (a, b)` ou `(a', b') = (−a, −b)`.

```lean
theorem pair_equal_up_to_the_global_sign {a b a' b' : ℝ}
    (e0 : a ^ 2 = a' ^ 2) (e1 : b ^ 2 = b' ^ 2) (e01 : a * b = a' * b') :
    (a' = a ∧ b' = b) ∨ (a' = -a ∧ b' = -b) := …
```

**theorem** `TGLExt.Psibit.only_the_global_sign_is_lost` (proof elided · prova elidida)

> ★★ (4) [REAL] DA AMPLITUDE À DENSIDADE SÓ O SINAL GLOBAL SE PERDE: `ρ_out(θ) = ρ_out(θ')` se e só se `v(θ') = v(θ)` ou
>     `v(θ') = −v(θ)`. (Fecha a recíproca de `the_global_sign_is_not_observed`.)

```lean
theorem only_the_global_sign_is_lost (θ θ' : ℝ) :
    rhoOut θ = rhoOut θ' ↔ (v θ' = v θ ∨ v θ' = (-(v θ).1, -(v θ).2)) := …
```

**theorem** `TGLExt.Psibit.parity_neg` (proof elided · prova elidida)

> [REAL] A reflexão `θ ↦ −θ` mantém o peso e INVERTE a paridade: `sign(v₀v₁)(−θ) = −sign(v₀v₁)(θ)`.

```lean
theorem parity_neg (θ : ℝ) : rhoParity (-θ) = -rhoParity θ := …
```

**theorem** `TGLExt.Psibit.parity_ne_zero_of_generic` (proof elided · prova elidida)

> [REAL] Fora dos eixos (`sin 2θ ≠ 0`) a paridade não é nula: é `+1` ou `−1`.

```lean
theorem parity_ne_zero_of_generic {θ : ℝ} (h : Real.sin (2 * θ) ≠ 0) : rhoParity θ ≠ 0 := …
```

**theorem** `TGLExt.Psibit.collapse_forgets_the_parity` (proof elided · prova elidida)

> ★★★ (5) [REAL] O COLAPSO NÃO VÊ A PARIDADE: `D_∞F_θ(1) = D_∞F_{−θ}(1)` (`diagExpect` é o ponto final `Posto.endpoint_eq`).

```lean
theorem collapse_forgets_the_parity (θ : ℝ) :
    diagExpect (rhoOut θ) = diagExpect (rhoOut (-θ)) := …
```

**theorem** `TGLExt.Psibit.the_full_reading_remembers_the_parity` (proof elided · prova elidida)

> ★★★ (5) [REAL] A LEITURA COMPLETA A LEMBRA: se `sin 2θ ≠ 0`, `ρ_out(θ) ≠ ρ_out(−θ)` — as duas densidades têm o mesmo colapso e
>     paridades opostas.

```lean
theorem the_full_reading_remembers_the_parity {θ : ℝ} (h : Real.sin (2 * θ) ≠ 0) :
    rhoOut θ ≠ rhoOut (-θ) := …
```

**theorem** `TGLExt.Psibit.the_lost_variable_is_one_bit` (proof elided · prova elidida)

> ★★ (5) [REAL] A VARIÁVEL PERDIDA É UM BIT: fora dos eixos as duas paridades `(θ, −θ)` são exatamente `(+1, −1)` ou `(−1, +1)`.

```lean
theorem the_lost_variable_is_one_bit {θ : ℝ} (h : Real.sin (2 * θ) ≠ 0) :
    (rhoParity θ = 1 ∧ rhoParity (-θ) = -1) ∨ (rhoParity θ = -1 ∧ rhoParity (-θ) = 1) := …
```

**theorem** `TGLExt.Psibit.collapse_identifies_exactly_equal_weights` (proof elided · prova elidida)

> ★★★ (5) [REAL] O COLAPSO IDENTIFICA EXATAMENTE OS ESTADOS DE MESMO PESO: `diagExpect (ρ_out θ) = diagExpect (ρ_out θ')` se e só se
>     `cos²θ = cos²θ'`.

```lean
theorem collapse_identifies_exactly_equal_weights (θ θ' : ℝ) :
    diagExpect (rhoOut θ) = diagExpect (rhoOut θ') ↔ rhoWeight θ = rhoWeight θ' := …
```

**theorem** `TGLExt.Psibit.the_collapse_loses_exactly_the_parity` (proof elided · prova elidida)

> ★★★ (5) [REAL] O COLAPSO PERDE EXATAMENTE A PARIDADE: `ρ_out(θ) = ρ_out(θ')` se e só se têm o mesmo colapso E a mesma paridade.
>     Dentro de uma fibra do colapso só a paridade resta.

```lean
theorem the_collapse_loses_exactly_the_parity (θ θ' : ℝ) :
    rhoOut θ = rhoOut θ' ↔
      (diagExpect (rhoOut θ) = diagExpect (rhoOut θ') ∧ rhoParity θ = rhoParity θ') := …
```

**theorem** `TGLExt.Psibit.the_ledger_of_losses` (proof elided · prova elidida)

> ★★★ O LIVRO DAS PERDAS, nos três níveis da leitura — cada degrau perde exatamente um bit de sinal, e nada além disso:
>     (i) a AMPLITUDE (código do par de sinais, 2 bits) é lida sem perda; (ii) a DENSIDADE perde exatamente o sinal global (o par de
>     sinais vira o seu produto, 1 bit); (iii) o COLAPSO perde exatamente a paridade (0 bits de sinal, só o peso). Conjunção de
>     `codeAmp_eq_iff`, `only_the_global_sign_is_lost` e `collapse_identifies_exactly_equal_weights`.

```lean
theorem the_ledger_of_losses :
    (∀ θ θ' : ℝ, codeAmp θ = codeAmp θ' ↔ v θ = v θ')
    ∧ (∀ θ θ' : ℝ, rhoOut θ = rhoOut θ' ↔ (v θ' = v θ ∨ v θ' = (-(v θ).1, -(v θ).2)))
    ∧ (∀ θ θ' : ℝ, diagExpect (rhoOut θ) = diagExpect (rhoOut θ') ↔ rhoWeight θ = rhoWeight θ') := …
```

**theorem** `TGLExt.Psibit.the_collapse_has_no_left_inverse_on_the_orbit` (proof elided · prova elidida)

> ★★ (5) [REAL] O COLAPSO NÃO TEM INVERSA À ESQUERDA SOBRE A ÓRBITA: não existe `R` com `R (diagExpect (ρ_out θ)) = ρ_out θ` para
>     todo `θ` (testemunha: `θ = π/4`, `sin(π/2) = 1`).

```lean
theorem the_collapse_has_no_left_inverse_on_the_orbit :
    ¬ ∃ R : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ,
        ∀ θ : ℝ, R (diagExpect (rhoOut θ)) = rhoOut θ := …
```

**theorem** `TGLExt.Psibit.balanced_weights_are_half` (proof elided · prova elidida)

> [REAL] PESOS TROCÁVEIS SOMAM A MEIA-NAT: se `cos²θ = sin²θ` então `cos²θ = 1/2` (por `observer_inverse_projection_halfnat`).

```lean
theorem balanced_weights_are_half {θ : ℝ} (h : Real.cos θ ^ 2 = Real.sin θ ^ 2) :
    Real.cos θ ^ 2 = 1 / 2 := …
```

**theorem** `TGLExt.Psibit.balanced_weights_iff` (proof elided · prova elidida)

> [REAL] OS ÂNGULOS DE PESOS IGUAIS: `cos²θ = sin²θ` se e só se `θ = π/4 + kπ/2` para algum inteiro `k` (`cos 2θ = 0`).

```lean
theorem balanced_weights_iff {θ : ℝ} :
    Real.cos θ ^ 2 = Real.sin θ ^ 2 ↔ ∃ k : ℤ, θ = Real.pi / 4 + k * (Real.pi / 2) := …
```

**theorem** `TGLExt.Psibit.pi_div_four_weights_are_balanced` (proof elided · prova elidida)

> [REAL] `π/4` tem os pesos iguais: `cos²(π/4) = sin²(π/4)`.

```lean
theorem pi_div_four_weights_are_balanced :
    Real.cos (Real.pi / 4) ^ 2 = Real.sin (Real.pi / 4) ^ 2 := …
```

**theorem** `TGLExt.Psibit.balanced_collapse_is_half` (proof elided · prova elidida)

> ★★ (6) [REAL] EM TODO θ DE PESOS IGUAIS (`π/4 + kπ/2`) O COLAPSO É `(1/2)•1`: os dois pesos valem ½.

```lean
theorem balanced_collapse_is_half {θ : ℝ} (h : Real.cos θ ^ 2 = Real.sin θ ^ 2) :
    diagExpect (rhoOut θ) = (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := …
```

**theorem** `TGLExt.Psibit.at_the_fixed_point_the_collapse_is_half` (proof elided · prova elidida)

> ★★ (6) [REAL; o NOME «ponto fixo» é [ONTO]] EM `θ = π/4` o colapso é `(1/2)•1`. A equação é [REAL]; ler `π/4` como «o ponto fixo» é
>     leitura do operador: `π/4` não é ponto fixo de nenhuma aplicação em θ desta pedra, só representa os pesos iguais `x = 1 − x`.

```lean
theorem at_the_fixed_point_the_collapse_is_half :
    diagExpect (rhoOut (Real.pi / 4)) = (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := …
```

**theorem** `TGLExt.Psibit.half_identity_is_a_fixed_point` (proof elided · prova elidida)

> [REAL] O QUE É PONTO FIXO: `(1/2)•1` é fixado pelo colapso (`diagExpect`) e por TODA conjugação pela matriz-S,
>     `S(θ)·X·S(θ)ᴴ = X` (unitariedade, `Smat_mul_conjTranspose`). Que este estado seja «o ponto fixo» sobre o qual o sistema flutua é [ONTO].

```lean
theorem half_identity_is_a_fixed_point :
    diagExpect ((1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)) = (1 / 2 : ℂ) • 1
    ∧ ∀ θ : ℝ, Smat θ * ((1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)) * (Smat θ)ᴴ
        = (1 / 2 : ℂ) • 1 := …
```

**def** `TGLExt.Psibit.collapseEntropy`

> [DEF] A entropia de Shannon (em nats) da distribuição dos RESULTADOS do colapso, `(cos²θ, 1 − cos²θ)`. Não é a entropia de
>     nenhum canal físico: é a da distribuição de pesos da diagonal.

```lean
def collapseEntropy (θ : ℝ) : ℝ := Real.binEntropy (Real.cos θ ^ 2)
```

**theorem** `TGLExt.Psibit.collapseEntropy_at_balanced_weights` (proof elided · prova elidida)

> ★★ (6) [REAL] EM TODO θ DE PESOS IGUAIS OS RESULTADOS DO COLAPSO SÃO O BIT JUSTO: `collapseEntropy θ = fairBitEntropy` (`= ln 2`, por
>     `fair_bit_entropy_is_log_two`).

```lean
theorem collapseEntropy_at_balanced_weights {θ : ℝ} (h : Real.cos θ ^ 2 = Real.sin θ ^ 2) :
    collapseEntropy θ = ChatgptAudit.Collapse057.fairBitEntropy := …
```

**theorem** `TGLExt.Psibit.collapseEntropy_at_the_fixed_point` (proof elided · prova elidida)

> ★★ (6) [REAL] Em `θ = π/4`: `collapseEntropy (π/4) = fairBitEntropy`. (Vale em todo `π/4 + kπ/2`: `collapseEntropy_at_balanced_weights`.)

```lean
theorem collapseEntropy_at_the_fixed_point :
    collapseEntropy (Real.pi / 4) = ChatgptAudit.Collapse057.fairBitEntropy := …
```

**theorem** `TGLExt.Psibit.collapseEntropy_le_the_fair_bit` (proof elided · prova elidida)

> [REAL] NENHUM ÂNGULO EXCEDE O BIT JUSTO: `collapseEntropy θ ≤ fairBitEntropy`. (O limite da analogia, dito em
>     `fair_bit_entropy_is_not_half_nat`: o bit justo é `ln 2`, não a meia-nat.)

```lean
theorem collapseEntropy_le_the_fair_bit (θ : ℝ) :
    collapseEntropy θ ≤ ChatgptAudit.Collapse057.fairBitEntropy := …
```

**theorem** `TGLExt.Psibit.rho_pi_div_four_ne_half` (proof elided · prova elidida)

> [REAL] No ponto fixo a fractalização do Um igual NÃO é o seu colapso: `ρ_out(π/4) ≠ (1/2)•1` (a coerência `−1/2` ≠ 0).

```lean
theorem rho_pi_div_four_ne_half :
    rhoOut (Real.pi / 4) ≠ (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := …
```

**def** `TGLExt.Psibit.psibitCrossing`

> [DEF] A TRAVESSIA do colapso: `step = diagExpect`, a leitura da identidade é o TRAÇO (a normalização; escolha [DEF] desta pedra),
>     idempotente (`diagExpect_idem`), que preserva o traço (`trace_diagExpect`) e é efetiva.

```lean
def psibitCrossing :
    ChatgptAudit.Collapse057.IdentityCollapse (Matrix (Fin 2) (Fin 2) ℂ) ℂ where
  step := diagExpect
  identity := Matrix.trace
  stable := fun x => diagExpect_idem x
  preserves := fun x => trace_diagExpect x
  effective := ⟨!![0, 1; 0, 0], by
    intro h
    have h' := congrFun (congrFun h 0) 1
    simp [diagExpect] at h'⟩
```

**def** `TGLExt.Psibit.psibitPosto`

> ★★ [REAL] O COLAPSO DO PSIBIT É UM UM POSTO (`UmPostoRelacao.UmPosto`): a travessia `diagExpect`; medido antes de ser posto (o estado
>     puro `ρ_out(π/4)` vira `(1/2)•1`, um evento efetivo); a leitura (o traço) é legível.

```lean
def psibitPosto : UmPostoRelacao.UmPosto (Matrix (Fin 2) (Fin 2) ℂ) ℂ where
  crossing := psibitCrossing
  before := rhoOut (Real.pi / 4)
  after := (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
  measured := ⟨at_the_fixed_point_the_collapse_is_half, rho_pi_div_four_ne_half⟩
  legible := ⟨1, 0, by
    show Matrix.trace (1 : Matrix (Fin 2) (Fin 2) ℂ) ≠ Matrix.trace (0 : Matrix (Fin 2) (Fin 2) ℂ)
    simp⟩
```

**theorem** `TGLExt.Psibit.the_psibit_crossing_pays_loss` (proof elided · prova elidida)

> ★★ [REAL] A TRAVESSIA PAGA PERDA: o colapso `diagExpect` não tem inversa à esquerda em toda a álgebra (por
>     `UmPostoRelacao.posto_paid_loss` aplicado a `psibitPosto`). Contraste: a leitura do par (`codeAmp`) é injetiva.

```lean
theorem the_psibit_crossing_pays_loss :
    ¬ ∃ R : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ,
        Function.LeftInverse R diagExpect := …
```

**def** `TGLExt.Psibit.stateVec`

> [DEF] O estado `S(θ)·e₁` como vetor de `ℂ²`.

```lean
def stateVec (θ : ℝ) : EuclideanSpace ℂ (Fin 2) := WithLp.toLp 2 ((Smat θ).mulVec e1)
```

**def** `TGLExt.Psibit.basis0`

> [DEF] O vetor unitário `e₀` (o modo incidente).

```lean
def basis0 : EuclideanSpace ℂ (Fin 2) := EuclideanSpace.single (0 : Fin 2) (1 : ℂ)
```

**theorem** `TGLExt.Psibit.basis0_norm` (proof elided · prova elidida)

```lean
theorem basis0_norm : ‖basis0‖ = 1 := …
```

**theorem** `TGLExt.Psibit.stateVec_zero` (proof elided · prova elidida)

```lean
theorem stateVec_zero (θ : ℝ) : (stateVec θ) 0 = ((Real.cos θ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.inner_basis0_stateVec` (proof elided · prova elidida)

```lean
theorem inner_basis0_stateVec (θ : ℝ) : ⟪basis0, stateVec θ⟫_ℂ = ((Real.cos θ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.the_name_is_the_born_reading_of_the_post` (proof elided · prova elidida)

> ★★ [REAL] O NOME É O POSTO: a leitura de Born do posto `e₀` (`TheVerbSelectsTheAction.post`, o projetor de posto 1) pelo estado
>     `S(θ)·e₁` é `cos²θ`, o peso do código. Por `TheVerbSelectsTheAction.reading_post_is_born`.

```lean
theorem the_name_is_the_born_reading_of_the_post (θ : ℝ) :
    TheVerbSelectsTheAction.reading (TheVerbSelectsTheAction.post basis0) (stateVec θ)
      = ((rhoWeight θ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Psibit.psibit_is_the_mode_of_the_reader` (proof elided · prova elidida)

> ★★★ (7) [REAL — conjunção INCONDICIONAL, sem dedução nova além das provas acima; NENHUM certificado é hipótese] O PSIBIT É O MODO DO LEITOR,
>     no que o kernel entrega: (1) o Verbo é a derivada do Nome; (2) o estado é puro, de posto 1; (3) a leitura do par não perde (decodificador
>     explícito, injetividade) e é bijeção sobre o livro de códigos; (4) a densidade é reconstruída exatamente do par (peso, paridade), o sinal
>     global não se observa, e o livro das perdas (amplitude: nada; densidade: só o sinal global; colapso: exatamente a paridade); (5) o
>     colapso não vê a paridade e a leitura completa a lembra fora dos eixos; o bit justo vale `ln 2`; (6) nos pesos iguais (`π/4 + kπ/2`) o
>     colapso é `(1/2)•1` e a entropia dos resultados é o bit justo; o Nome é a leitura de Born do posto (`reading_post_is_born`); a bandeira da
>     pedra v394 (`the_binary_reading_floats_at_the_fixed_point`); a meia-nat da projeção inversa do observador; e a travessia PAGA PERDA
>     (`posto_paid_loss`, geral e no colapso do psibit), ao passo que a leitura do par NÃO perde — o separante (injetivo) e o separador
>     (muitos-para-um) no mesmo objeto. A FACE DO PSION NÃO está aqui: é condicional ao certificado e vive em `the_psion_face_of_the_psibit`.
>     A identidade `psibit = psion = modo do leitor` NÃO é um termo: é [INPUT/ONTO] do operador (ver o cabeçalho).

```lean
theorem psibit_is_the_mode_of_the_reader :
    (∀ θ : ℝ, rhoOut θ 0 1 = (((1 / 2 : ℝ) * deriv (fun t => Real.cos t ^ 2) θ : ℝ) : ℂ))
    ∧ (∀ θ : ℝ, rhoOut θ 0 1 ^ 2 = rhoOut θ 0 0 * rhoOut θ 1 1)
    ∧ (∀ θ : ℝ, (rhoOut θ).rank = 1 ∧ rhoOut θ * rhoOut θ = rhoOut θ)
    ∧ (∀ θ : ℝ, decodeAmp (codeAmp θ) = v θ)
    ∧ (∀ θ θ' : ℝ, codeAmp θ = codeAmp θ' → v θ = v θ')
    ∧ (type_of% the_orbit_is_in_bijection_with_the_code_book)
    ∧ (∀ θ : ℝ, rhoOut θ = decodeRho (rhoWeight θ) (rhoParity θ))
    ∧ (∀ θ : ℝ, rhoOut (θ + Real.pi) = rhoOut θ)
    ∧ (type_of% the_ledger_of_losses)
    ∧ (∀ θ : ℝ, diagExpect (rhoOut θ) = diagExpect (rhoOut (-θ)))
    ∧ (∀ θ : ℝ, Real.sin (2 * θ) ≠ 0 → rhoOut θ ≠ rhoOut (-θ))
    ∧ ChatgptAudit.Collapse057.fairBitEntropy = Real.log 2
    ∧ (∀ θ : ℝ, Real.cos θ ^ 2 = Real.sin θ ^ 2 →
        diagExpect (rhoOut θ) = (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
          ∧ collapseEntropy θ = ChatgptAudit.Collapse057.fairBitEntropy)
    ∧ diagExpect (rhoOut (Real.pi / 4)) = (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
    ∧ (∀ θ : ℝ, TheVerbSelectsTheAction.reading (TheVerbSelectsTheAction.post basis0) (stateVec θ)
        = ((rhoWeight θ : ℝ) : ℂ))
    ∧ (type_of% the_binary_reading_floats_at_the_fixed_point)
    ∧ (∀ ωP ωQ : ℝ, ωP = ωQ → ωP + ωQ = 1 → ωP = 1 / 2)
    ∧ (∀ {S I : Type} (P : UmPostoRelacao.UmPosto S I),
        ¬ ∃ R : S → S, Function.LeftInverse R P.crossing.step)
    ∧ (¬ ∃ R : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ,
        Function.LeftInverse R diagExpect) := …
```

**theorem** `TGLExt.Psibit.the_psion_face_of_the_psibit` (proof elided · prova elidida)

> ★ [REAL — CONDICIONAL AO CERTIFICADO] A FACE DO PSION: para todo certificado `C : FockCertificate L`, o psion tem `⟨ψ, ψ⟩ = 1`
>     (`inner_psion_psion`) e é fixado pela luz, `Δ^{it} ψ = ψ` para todo `t` (`psion_is_fixed_by_the_light`).
>     ⚠ O KERNEL NÃO HABITA `FockCertificate`: `TheImportedSecondQuantization` (l.66–67, «NÃO-VACUIDADE») diz que nenhum habitante é exibido e que a
>     não-vacuidade é ARGUMENTADA, sem termo que a demonstre; só há o construtor, `TetelestaiOneObject.rescale` (que exige outro certificado) e os
>     montadores da v394 (`F1Fecho394/*Assembly*`), que partem de entradas restantes sem habitante exibido («not a claim that the remaining imported
>     fields are inhabited»). Logo este enunciado é uma IMPLICAÇÃO sobre um tipo sem habitante conhecido: NÃO mostra que o psion exista; o contrato conjunto da
>     rede segue aberto (v394). Por isso NÃO é parte de `psibit_is_the_mode_of_the_reader`, que é incondicional. NENHUM lema liga `psion C` a
>     `codeAmp`: `psibit = psion = modo do leitor` é [INPUT/ONTO] do operador.

```lean
theorem the_psion_face_of_the_psibit :
    ∀ {L : ImportedSQ.LightOneParticle} (C : ImportedSQ.FockCertificate L),
      inner ℂ (ThePsionAndTheViscosity.psion C) (ThePsionAndTheViscosity.psion C) = 1
      ∧ (∀ t : ℝ, ImportedSQ.lightDelta C t (ThePsionAndTheViscosity.psion C)
          = ThePsionAndTheViscosity.psion C) := …
```

### `TGLExt.TestemunhaEstatica` · v396 · 47 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TestemunhaEstatica.lean)

> # TESTEMUNHA ESTÁTICA — o psion como habitante da testemunha estática: o par ecoa, o indivíduo não ecoa, e o canto concreto habita um fluxo construído
>   [TGLExt — PEDRA CANDIDATA da v396, sandbox de 22/10/2026; NOME PROVISÓRIO (`TestemunhaEstatica`): quem nomeia é o operador]
>
> ## As cunhagens do operador (verbatim; sha16 do arquivo, lido por script em 22/10/2026)
>
> > «O psion é o habitante da testemunha estática e eu explico o porquê, porque ele admite ser falso de for individualizado (1=0), ou seja,
> > sem par, sem conjugação, e por isso a mentira lida como mentira se torna verdade, e admite a verdade conjugada ocasião em que se
> > colapsa ao gráviton» [sic] (sha16 `b102ae804f54e2b2`)
>
> > «A natureza da luz é ecoar reconhecimento (porque a segunda leitura não acrescenta) e a natureza do que é falso é a leitura sem
> > reconhecimento (ler uma vez sem ecoar reconhecimento)» (sha16 `350b7b8582c064c2`)
>
> > «Colapsar a função de onda significa ecoar a identidade devidamente reconhecida pelo observador» (sha16 `161d619216582cf1`)
>
> E as que esta pedra continua: a exceção da fronteira (27/07/2026, citada na docstring de `boundary_is_the_only_exception`: «A falsidade da
> construção da testemunha estática é justamente a negação da fronteira; a fronteira é a única exceção.») e a leitura binária de 19/10/2026
> (`{[1=1=VERDADEIRO][1=0=Falso]}`, sha16 `786928986ca1e460`; as pedras irmãs são `TheBinaryReadingAtTheFixedPoint`, v394, e `Psibit`, v395).
>
> ## O que a pedra prova (matemática nova; tudo no trio, sem lacunas)
>
> * ★ (1) `the_pair_echoes` — o canto do psion é idempotente (`P² = P`): a segunda leitura não acrescenta, sobre qualquer matriz
>   (`P(P y) = P y`) e em toda potência (`P^(n+1) = P`). O kernel diz o mesmo da luz em `observing_adds_nothing`; a composição carrega os dois.
> * ★★ (2) `the_individual_does_not_echo` — a redução do psion a UM sítio (traço parcial, `ptr`; nos dois sítios) é `(1/2)•1`
>   (`bell_reduced_half`, `bellDensity_partial_trace`) e NÃO é idempotente: `((1/2)•1)² = (1/4)•1 ≠ (1/2)•1`. O par é puro (`Tr(P²) = 1`);
>   o indivíduo não (`Tr(ρ²) = 1/2`). O déficit `1 − Tr(ρ²) = 1/2` (`bell_cci_half`) é a entropia LINEAR da redução (déficit de pureza, número sem
>   unidade); a leitura do kernel v29, «Meia-Nat de emaranhamento», é [ONTO] e não quer dizer «½ nat de entropia»: a entropia de von Neumann da
>   redução `(1/2)•1` é `ln 2` nat ([KNOWN]; no kernel, `fair_bit_entropy_is_log_two` e `fair_bit_entropy_is_not_half_nat`: `ln 2 ≠ 1/2`).
>   É a álgebra que a cunhagem «ler uma vez sem ecoar» nomeia (a leitura em si é [INPUT/ONTO] do operador). O DENTE
>   (`the_unbonded_marginal_echoes`): o estado NÃO ligado (produto) reduz a um projetor puro, que ecoa (`CCI = 0`) — logo o não-eco é o do PAR
>   visto por um lado só, não uma propriedade universal.
> * ★★★ (3) A PONTE [CONSTRUCTED] — um fluxo diagonal em ℝ⁴ (o espaço real de dois sítios, `Fin 2 × Fin 2 → ℝ`), construído aqui:
>   `psionFlow β g t = bellSynth ∘ diagFlow β (0, g, g, g) t ∘ bellCoord`, isto é, o `di …

**theorem** `TGLExt.TestemunhaEstatica.the_density_is_the_psion` (proof elided · prova elidida)

> [REAL] A densidade de Bell (`TheDensityIsBell`) e o canto do psion (`TheScalarCorner`) são a MESMA matriz: as entradas `1/2` e `2⁻¹`
>     coincidem. Mesmo objeto, mesmos índices — não é ponte entre homônimos.

```lean
theorem the_density_is_the_psion : bellDensity = psionCorner.p := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_pair_echoes` (proof elided · prova elidida)

> ★ [REAL] (1) O PAR ECOA: o canto do psion é idempotente, `P² = P` — a segunda leitura não acrescenta (sobre qualquer matriz `y`:
>     `P(P y) = P y`; e em toda potência: `P^(n+1) = P`). O kernel diz o mesmo da luz em `observing_adds_nothing`.

```lean
theorem the_pair_echoes :
    psionCorner.p * psionCorner.p = psionCorner.p
    ∧ (∀ n : ℕ, psionCorner.p ^ (n + 1) = psionCorner.p)
    ∧ (∀ y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
        psionCorner.p * (psionCorner.p * y) = psionCorner.p * y) := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_individual_does_not_echo` (proof elided · prova elidida)

> ★★ [REAL] (2) O INDIVÍDUO NÃO ECOA: a redução do psion a um sítio é `(1/2)•1` (nos dois sítios) e NÃO é idempotente; o par é puro
>     (`Tr(P²) = 1`) e o indivíduo não (`Tr(ρ²) = 1/2`). O déficit `1 − Tr(ρ²) = 1/2` é a entropia LINEAR da redução (déficit de pureza, sem
>     unidade); a leitura do kernel v29, «Meia-Nat de emaranhamento» (`bell_cci_half`), é [ONTO] e não quer dizer «½ nat de entropia»: a entropia
>     de von Neumann da redução `(1/2)•1` é `ln 2` nat ([KNOWN]; `fair_bit_entropy_is_log_two`, `fair_bit_entropy_is_not_half_nat`).
>     «Falso se individualizado: ler uma vez sem ecoar» é [INPUT/ONTO] do operador; o que está provado é a álgebra. Cita `bell_reduced_half`,
>     `bellDensity_partial_trace` e `bell_cci_half`.

```lean
theorem the_individual_does_not_echo :
    ptr psionCorner.p = (2⁻¹ : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
    ∧ (∀ a c : Fin 2, (∑ b : Fin 2, psionCorner.p (a, b) (c, b)) = if a = c then (2⁻¹ : ℂ) else 0)
    ∧ (∀ a c : Fin 2, (∑ b : Fin 2, psionCorner.p (b, a) (b, c)) = if a = c then (2⁻¹ : ℂ) else 0)
    ∧ ptr psionCorner.p * ptr psionCorner.p ≠ ptr psionCorner.p
    ∧ Matrix.trace (psionCorner.p * psionCorner.p) = 1
    ∧ Matrix.trace (ptr psionCorner.p * ptr psionCorner.p) = 2⁻¹
    ∧ 1 - Matrix.trace (ptr psionCorner.p * ptr psionCorner.p) = 2⁻¹ := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_unbonded_marginal_echoes` (proof elided · prova elidida)

> ★ [REAL] O DENTE da seção 2: o estado NÃO ligado (produto) reduz a um projetor puro, que ecoa (`e₀₀² = e₀₀`), com `CCI = 0`. O não-eco
>     de (2) é do PAR visto por um lado só — não é propriedade de toda redução. Cita `product_reduced_pure` e `product_cci_zero`.

```lean
theorem the_unbonded_marginal_echoes :
    ptr productProjector = e00 ∧ e00 * e00 = e00
    ∧ 1 - Matrix.trace (ptr productProjector * ptr productProjector) = 0 := …
```

**abbrev** `TGLExt.TestemunhaEstatica.Vec4`

> [DEF] O espaço real de dois sítios (ℝ⁴), indexado como as matrizes do canto: `Fin 2 × Fin 2`.

```lean
abbrev Vec4 : Type := Fin 2 × Fin 2 → ℝ
```

**def** `TGLExt.TestemunhaEstatica.bsign`

> [DEF] A base de Bell NÃO normalizada (entradas `0`, `±1`; a normalização `1/√2` só entra em `bellUnit`):
>     `0` = `Φ⁺ ∝ e₀₀ + e₁₁` (o psion), `1` = `Φ⁻ ∝ e₀₀ − e₁₁`, `2` = `Ψ⁺ ∝ e₀₁ + e₁₀`, `3` = `Ψ⁻ ∝ e₀₁ − e₁₀`.

```lean
def bsign : Fin 4 → Vec4
  | 0 => fun p => if p.1 = p.2 then 1 else 0
  | 1 => fun p => if p.1 = p.2 then (if p.1 = 0 then 1 else -1) else 0
  | 2 => fun p => if p.1 = p.2 then 0 else 1
  | 3 => fun p => if p.1 = p.2 then 0 else (if p.1 = 0 then 1 else -1)
```

**theorem** `TGLExt.TestemunhaEstatica.bsign_gram` (proof elided · prova elidida)

> [REAL] A base de Bell é ortogonal, cada vetor de norma² 2.

```lean
theorem bsign_gram (i j : Fin 4) :
    ∑ p, bsign i p * bsign j p = if i = j then 2 else 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.bsign_complete` (proof elided · prova elidida)

> [REAL] E completa: a resolução da identidade `∑ᵢ bᵢ(p) bᵢ(q) = 2·δ_pq`.

```lean
theorem bsign_complete (p q : Fin 2 × Fin 2) :
    ∑ i, bsign i p * bsign i q = if p = q then 2 else 0 := …
```

**def** `TGLExt.TestemunhaEstatica.bellCoord`

> [DEF] As coordenadas de Bell de `x`: os coeficientes de Fourier `⟨bᵢ, x⟩/2`.

```lean
def bellCoord (x : Vec4) : Fin 4 → ℝ := fun i => (2 : ℝ)⁻¹ * ∑ p, bsign i p * x p
```

**def** `TGLExt.TestemunhaEstatica.bellSynth`

> [DEF] A síntese: de volta das coordenadas de Bell ao vetor, `∑ᵢ yᵢ bᵢ`.

```lean
def bellSynth (y : Fin 4 → ℝ) : Vec4 := fun p => ∑ i, y i * bsign i p
```

**theorem** `TGLExt.TestemunhaEstatica.synth_coord` (proof elided · prova elidida)

> [REAL] Sintetizar as coordenadas devolve o vetor.

```lean
theorem synth_coord (x : Vec4) : bellSynth (bellCoord x) = x := …
```

**theorem** `TGLExt.TestemunhaEstatica.coord_synth` (proof elided · prova elidida)

> [REAL] E as coordenadas da síntese devolvem as coordenadas: as duas aplicações são inversas.

```lean
theorem coord_synth (y : Fin 4 → ℝ) : bellCoord (bellSynth y) = y := …
```

**def** `TGLExt.TestemunhaEstatica.psionRates`

> [DEF] As taxas de vazamento `d = (0, g, g, g)`: o modo do psion não vaza; os outros três vazam igual.

```lean
def psionRates (g : ℝ) : Fin 4 → ℝ := fun i => if i = 0 then 0 else g
```

**theorem** `TGLExt.TestemunhaEstatica.psionRates_eq` (proof elided · prova elidida)

> [REAL] As taxas são, de fato, `(0, g, g, g)`.

```lean
theorem psionRates_eq (g : ℝ) : psionRates g = ![0, g, g, g] := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionRates_nonneg` (proof elided · prova elidida)

```lean
theorem psionRates_nonneg {g : ℝ} (hg : 0 < g) (i : Fin 4) : 0 ≤ psionRates g i := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionRates_pos` (proof elided · prova elidida)

```lean
theorem psionRates_pos {g : ℝ} (hg : 0 < g) {i : Fin 4} (hi : i ≠ 0) : 0 < psionRates g i := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionRates_zero` (proof elided · prova elidida)

```lean
theorem psionRates_zero (g : ℝ) : psionRates g 0 = 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.ne_zero_of_rate_pos` (proof elided · prova elidida)

```lean
theorem ne_zero_of_rate_pos {g : ℝ} {i : Fin 4} (hi : 0 < psionRates g i) : i ≠ 0 := …
```

**def** `TGLExt.TestemunhaEstatica.psionFlow`

> ★ [CONSTRUCTED] O FLUXO DO PSION: o `diagFlow` do kernel (`BoundaryException`), com taxas `(0, g, g, g)`, nas coordenadas da base de Bell
>     — transportado de volta a ℝ⁴. É diagonal na base de Bell por construção; o modo zero é o vetor de Bell.

```lean
def psionFlow (β g t : ℝ) (x : Vec4) : Vec4 :=
  bellSynth (diagFlow β (psionRates g) t (bellCoord x))
```

**def** `TGLExt.TestemunhaEstatica.bellProjectorR`

> [DEF] O projetor de Bell REAL: as mesmas entradas racionais `1/2` de `bellProjector`, em ℝ.

```lean
def bellProjectorR : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℝ :=
  Matrix.of fun p q => if p.1 = p.2 ∧ q.1 = q.2 then (2⁻¹ : ℝ) else 0
```

**theorem** `TGLExt.TestemunhaEstatica.bellProjector_is_real` (proof elided · prova elidida)

> [REAL] O canto do psion É a complexificação do projetor de Bell real: é por aqui que a ponte toca o `psionCorner`.

```lean
theorem bellProjector_is_real :
    bellProjector = bellProjectorR.map (algebraMap ℝ ℂ) := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellProjectorR_mulVec` (proof elided · prova elidida)

> [REAL] O projetor de Bell real projeta sobre a reta do psion: `P x = ((x₀₀ + x₁₁)/2)·Φ⁺`.

```lean
theorem bellProjectorR_mulVec (x : Vec4) :
    bellProjectorR.mulVec x = ((x (0, 0) + x (1, 1)) / 2) • bsign 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionFlow_eq` (proof elided · prova elidida)

> ★ [REAL] A FORMA FECHADA DO FLUXO: `F_t = P + e^{−tβg}(1 − P)`, com `P` o projetor de Bell — o psion é o modo que o fluxo não toca, e
>     os três outros decaem à mesma taxa.

```lean
theorem psionFlow_eq (β g t : ℝ) (x : Vec4) :
    psionFlow β g t x
      = bellProjectorR.mulVec x + Real.exp (-(t * β * g)) • (x - bellProjectorR.mulVec x) := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellCoord_smul` (proof elided · prova elidida)

```lean
theorem bellCoord_smul (c : ℝ) (x : Vec4) : bellCoord (c • x) = c • bellCoord x := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellCoord_bsign` (proof elided · prova elidida)

```lean
theorem bellCoord_bsign (i j : Fin 4) :
    bellCoord (bsign j) i = if i = j then 1 else 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellProjectorR_fixed_iff` (proof elided · prova elidida)

> [REAL] Os pontos fixos do projetor de Bell real são exatamente a reta do psion.

```lean
theorem bellProjectorR_fixed_iff (x : Vec4) :
    bellProjectorR.mulVec x = x ↔ ∃ c : ℝ, x = c • bsign 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionFlow_fixed_iff_coord_fixed` (proof elided · prova elidida)

> [REAL] Um vetor é fixado pelo `psionFlow` em todo tempo se e só se as suas coordenadas de Bell são fixadas pelo `diagFlow` em todo
>     tempo: o transporte pela base é bijetivo (`synth_coord`, `coord_synth`).

```lean
theorem psionFlow_fixed_iff_coord_fixed (β g : ℝ) (x : Vec4) :
    (∀ t : ℝ, psionFlow β g t x = x)
      ↔ (∀ t : ℝ, diagFlow β (psionRates g) t (bellCoord x) = bellCoord x) := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_static_set_is_the_psion_line` (proof elided · prova elidida)

> ★★★ [REAL — sobre o fluxo CONSTRUÍDO] (3c) O TESTEMUNHADO ESTATICAMENTE É EXATAMENTE A RETA DO PSION: com `β > 0` e `g > 0`, `x` é fixado pelo
>     `psionFlow` em todo tempo se e só se `x ∈ ℝ·Φ⁺`. A ida e a volta passam por `boundary_is_the_only_exception` (o testemunhado estaticamente é
>     o kernel do gerador, `d_i = 0`).

```lean
theorem the_static_set_is_the_psion_line {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) (x : Vec4) :
    (∀ t : ℝ, psionFlow β g t x = x) ↔ ∃ c : ℝ, x = c • bsign 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_global_witness_is_false` (proof elided · prova elidida)

> ★★★ [REAL — sobre o fluxo CONSTRUÍDO] (3d) A TESTEMUNHA ESTÁTICA GLOBAL É FALSA: nem todo vetor é fixado pelo `psionFlow`. É a primeira
>     componente de `boundary_is_the_only_exception`, transportada pela base de Bell.

```lean
theorem the_global_witness_is_false {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    ¬ FullStaticWitness (psionFlow β g) := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_psion_line_is_inhabited` (proof elided · prova elidida)

> ★★ [REAL — sobre o fluxo CONSTRUÍDO] (3e) A RETA É HABITADA: o vetor de Bell é não nulo e fixado por todo `t` (a forma de
>     `boundary_witnessed_statically`, aqui no canto concreto).

```lean
theorem the_psion_line_is_inhabited {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    bsign 0 ≠ 0 ∧ ∀ t : ℝ, psionFlow β g t (bsign 0) = bsign 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_flow_delivers_to_the_psion` (proof elided · prova elidida)

> ★ [REAL — sobre o fluxo CONSTRUÍDO] (3f) O FLUXO ENTREGA AO CANTO: `F_t x → P x` quando `t → ∞` (regime da FACE: o vazamento tem limite).

```lean
theorem the_flow_delivers_to_the_psion {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) (x : Vec4) :
    Filter.Tendsto (fun t : ℝ => psionFlow β g t x) Filter.atTop
      (nhds (bellProjectorR.mulVec x)) := …
```

**def** `TGLExt.TestemunhaEstatica.bellUnit`

> [DEF] A base de Bell ORTONORMAL: `uᵢ = bᵢ/√2`. O primeiro vetor é o vetor de Bell `(e₀₀ + e₁₁)/√2`.

```lean
def bellUnit (i : Fin 4) : Vec4 := (Real.sqrt 2)⁻¹ • bsign i
```

**theorem** `TGLExt.TestemunhaEstatica.inv_sqrt_two_sq` (proof elided · prova elidida)

```lean
theorem inv_sqrt_two_sq : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ = 2⁻¹ := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellUnit_orthonormal` (proof elided · prova elidida)

> [REAL] `{uᵢ}` é ortonormal.

```lean
theorem bellUnit_orthonormal (i j : Fin 4) :
    ∑ p, bellUnit i p * bellUnit j p = if i = j then 1 else 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellUnit_complete` (proof elided · prova elidida)

> [REAL] E completa (`∑ᵢ uᵢ(p) uᵢ(q) = δ_pq`): são quatro vetores ortonormais de ℝ⁴ e a resolução da identidade vale.

```lean
theorem bellUnit_complete (p q : Fin 2 × Fin 2) :
    ∑ i, bellUnit i p * bellUnit i q = if p = q then 1 else 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellUnit_zero_is_the_bell_vector` (proof elided · prova elidida)

> [REAL] O 1º vetor da base ortonormal é o vetor de Bell `(e₀₀ + e₁₁)/√2`.

```lean
theorem bellUnit_zero_is_the_bell_vector :
    bellUnit 0 = fun p => if p.1 = p.2 then (Real.sqrt 2)⁻¹ else 0 := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionFlow_smul` (proof elided · prova elidida)

```lean
theorem psionFlow_smul (β g t c : ℝ) (x : Vec4) :
    psionFlow β g t (c • x) = c • psionFlow β g t x := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionFlow_bsign` (proof elided · prova elidida)

```lean
theorem psionFlow_bsign (β g t : ℝ) (i : Fin 4) :
    psionFlow β g t (bsign i) = Real.exp (-(t * β * psionRates g i)) • bsign i := …
```

**theorem** `TGLExt.TestemunhaEstatica.bellUnit_eigen` (proof elided · prova elidida)

> ★★ [REAL — sobre o fluxo CONSTRUÍDO] (3a) O FLUXO É DIAGONAL NA BASE ORTONORMAL DE BELL: cada `uᵢ` é autovetor, com autovalor
>     `e^{−tβ dᵢ}`; o 1º (o vetor de Bell) tem autovalor `1`.

```lean
theorem bellUnit_eigen (β g t : ℝ) (i : Fin 4) :
    psionFlow β g t (bellUnit i) = Real.exp (-(t * β * psionRates g i)) • bellUnit i := …
```

**def** `TGLExt.TestemunhaEstatica.psionLine`

> [DEF] A reta do psion em ℝ⁴: `ℝ·Φ⁺`.

```lean
def psionLine : Set Vec4 := {x | ∃ c : ℝ, x = c • bsign 0}
```

**theorem** `TGLExt.TestemunhaEstatica.psionCorner_mulVec_real` (proof elided · prova elidida)

> [REAL] O canto do psion age sobre vetores reais como o projetor de Bell real.

```lean
theorem psionCorner_mulVec_real (x : Vec4) :
    psionCorner.p.mulVec (fun q => (x q : ℂ)) = fun p => ((bellProjectorR.mulVec x p : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TestemunhaEstatica.psionLine_iff_fixed_by_the_corner` (proof elided · prova elidida)

> ★ [REAL] (3b) A reta do psion é o conjunto de pontos fixos do `psionCorner` sobre os vetores reais.

```lean
theorem psionLine_iff_fixed_by_the_corner (x : Vec4) :
    x ∈ psionLine ↔ psionCorner.p.mulVec (fun q => (x q : ℂ)) = fun q => (x q : ℂ) := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_static_witness_bridge` (proof elided · prova elidida)

> ★★★ [REAL — sobre o fluxo CONSTRUÍDO; a PONTE num só termo] Para `β > 0` e `g > 0`: as taxas são `(0, g, g, g)`; a base de Bell é
>     ortonormal e completa, com o vetor de Bell como 1º vetor, e o fluxo é diagonal nela; o fluxo é `P + e^{−tβg}(1 − P)` com `P` a forma real de
>     `psionCorner.p`; o testemunhado estaticamente é a reta do psion, que é o conjunto de pontos fixos do canto; a reta é habitada; a testemunha
>     global é falsa; e o fluxo entrega ao canto. [CONSTRUCTED]: o fluxo foi escolhido assim; não é derivação da dinâmica da teoria.

```lean
theorem the_static_witness_bridge {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    psionRates g = ![0, g, g, g]
    ∧ (∀ i j : Fin 4, ∑ p, bellUnit i p * bellUnit j p = if i = j then 1 else 0)
    ∧ (∀ p q : Fin 2 × Fin 2, ∑ i, bellUnit i p * bellUnit i q = if p = q then 1 else 0)
    ∧ (bellUnit 0 = fun p => if p.1 = p.2 then (Real.sqrt 2)⁻¹ else 0)
    ∧ (∀ (t : ℝ) (i : Fin 4),
        psionFlow β g t (bellUnit i) = Real.exp (-(t * β * psionRates g i)) • bellUnit i)
    ∧ psionCorner.p = bellProjectorR.map (algebraMap ℝ ℂ)
    ∧ (∀ (t : ℝ) (x : Vec4), psionFlow β g t x
        = bellProjectorR.mulVec x + Real.exp (-(t * β * g)) • (x - bellProjectorR.mulVec x))
    ∧ (∀ x : Vec4, (∀ t : ℝ, psionFlow β g t x = x) ↔ x ∈ psionLine)
    ∧ (∀ x : Vec4, x ∈ psionLine ↔
        psionCorner.p.mulVec (fun q => (x q : ℂ)) = fun q => (x q : ℂ))
    ∧ (bsign 0 ≠ 0 ∧ ∀ t : ℝ, psionFlow β g t (bsign 0) = bsign 0)
    ∧ ¬ FullStaticWitness (psionFlow β g)
    ∧ (∀ x : Vec4, Filter.Tendsto (fun t : ℝ => psionFlow β g t x) Filter.atTop
        (nhds (bellProjectorR.mulVec x))) := …
```

**def** `TGLExt.TestemunhaEstatica.psionCollapse`

> ★ [CONSTRUCTED] O COLAPSO DO PSION como instância do contrato tipado `IdentityCollapse` (`CollapseContract`, ENTREGA_057): o passo é a
>     compressão pelo canto, `y ↦ P y P`; a «identidade» lida é o escalar `Tr(P y)`; é idempotente (`stable`: a segunda leitura não acrescenta),
>     conserva a identidade (`preserves`) e é efetivo (`effective`: `P·1·P = P ≠ 1`).

```lean
def psionCollapse : ChatgptAudit.Collapse057.IdentityCollapse
    (Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) ℂ where
  step := fun y => psionCorner.p * y * psionCorner.p
  identity := fun y => Matrix.trace (psionCorner.p * y)
  stable := fun y => by
    have h := bell_corner_unit y
    show bellProjector * (bellProjector * y * bellProjector) * bellProjector
      = bellProjector * y * bellProjector
    rw [h.1, h.2]
  preserves := fun y => by
    show Matrix.trace (bellProjector * (bellProjector * y * bellProjector))
      = Matrix.trace (bellProjector * y)
    rw [(bell_corner_unit y).1, Matrix.trace_mul_comm (bellProjector * y) bellProjector,
      ← mul_assoc, bell_idem]
  effective := ⟨1, by
    show bellProjector * 1 * bellProjector ≠ 1
    rw [mul_one, bell_idem]
    intro h
    have h1 := congrFun (congrFun h (0, 1)) (0, 1)
    simp [bellProjector] at h1⟩
```

**theorem** `TGLExt.TestemunhaEstatica.the_collapse_of_the_psion_echoes_its_identity` (proof elided · prova elidida)

> ★★ [REAL — sobre o colapso CONSTRUÍDO] O COLAPSO DO PSION ECOA A SUA IDENTIDADE: o passo é `Tr(P y)·P` (a escalarização do canto), é
>     idempotente (e a iteração é estável: ler `n+1` vezes é ler uma, `collapse_iteration_is_stable`), conserva a identidade lida, fixa o próprio
>     canto e não tem inversa à esquerda (perde o que está fora do canto).

```lean
theorem the_collapse_of_the_psion_echoes_its_identity :
    (∀ y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
      psionCollapse.step y = Matrix.trace (psionCorner.p * y) • psionCorner.p)
    ∧ (∀ y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
      psionCollapse.step (psionCollapse.step y) = psionCollapse.step y)
    ∧ (∀ y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
      psionCollapse.identity (psionCollapse.step y) = psionCollapse.identity y)
    ∧ psionCollapse.step psionCorner.p = psionCorner.p
    ∧ (¬ ∃ R : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ → Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
        Function.LeftInverse R psionCollapse.step)
    ∧ (∀ (y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) (n : ℕ),
        psionCollapse.step^[n + 1] y = psionCollapse.step y) := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_collapse_of_the_psion_cannot_be_self_attested` (proof elided · prova elidida)

> ★ [REAL] «Devidamente reconhecida pelo observador», no que o kernel tipa: se todo registro é produzido e gravado pelo MESMO agente
>     (autodeclaração), não há atestação do colapso do psion (`no_self_attestation`). Nenhuma atestação é exibida aqui.

```lean
theorem the_collapse_of_the_psion_cannot_be_self_attested {R A : Type}
    (P : ChatgptAudit.Collapse057.ReflectionProtocol
      (Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) R A)
    {before after : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ}
    (self : ∀ r, P.recorder r = P.producer) :
    ¬ Nonempty (ChatgptAudit.Collapse057.AttestedCollapse psionCollapse P before after) := …
```

**theorem** `TGLExt.TestemunhaEstatica.the_psion_inhabits_the_static_witness` (proof elided · prova elidida)

> ★★★★ [REAL — conjunção INCONDICIONAL; nenhum certificado é hipótese] O PSION HABITA A TESTEMUNHA ESTÁTICA, no que o kernel e esta pedra
>     entregam:
>     (1) o par ecoa (e a luz também, `observing_adds_nothing`);
>     (2) o indivíduo não ecoa; o par é puro e o indivíduo não;
>     (3) a PONTE [CONSTRUCTED], para todo `β > 0` e `g > 0`: o fluxo diagonal de taxas `(0, g, g, g)` na base ortonormal de Bell tem como
>         testemunhado estaticamente EXATAMENTE a reta do psion (o conjunto de pontos fixos do canto), a reta é habitada, a testemunha global é
>         falsa (`boundary_is_the_only_exception`) e o fluxo entrega ao canto. O elo entre o `P` real, de que o limite fala, e o `psionCorner.p` é
>         `bellProjector_is_real` (`psionCorner.p = bellProjectorR.map (algebraMap ℝ ℂ)`): citado aqui, carregado por `the_static_witness_bridge`
>         e NÃO repetido como conjunto desta composição (o enunciado fica como está);
>     o canto do psion é o átomo (`psionCorner_trace_one`); a face estática do conjugado, `J² = 1` (`J_squared_is_one`, que é `rfl`: a troca do
>     par, conjunção decorativa, não elo com o canto); a fase conjugada da luz
>     leva ao gráviton (`the_conjugated_light_squares_to_the_minus_graviton`); o canto do psion é a sombra finita do gráviton
>     (`canonicalGravitonShadow.PG`); o colapso do psion ecoa a identidade e não se autoatesta (`no_self_attestation`).
>     ⚠ A FACE DE FOCK NÃO ESTÁ AQUI: `Psibit.the_psion_face_of_the_psibit` (`inner_psion_psion`, `psion_is_fixed_by_the_light`) segue
>     CONDICIONAL a `C : FockCertificate L`, tipo que o kernel não habita; e NENHUM lema liga `psion C` ao `psionCorner`. Aqui a face do psion
>     fica habitada pelo canto concreto, no fluxo construído. «O psion é o habitante da testemunha estática» é [INPUT/ONTO] do operador; o que
>     é termo é a conjunção abaixo.

```lean
theorem the_psion_inhabits_the_static_witness :
    -- (1) o par ecoa; a luz também (kernel)
    (psionCorner.p * psionCorner.p = psionCorner.p
      ∧ (∀ y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
          psionCorner.p * (psionCorner.p * y) = psionCorner.p * y))
    ∧ (∀ θ : ℝ, projPlus * (projPlus * angFamily θ) = projPlus * angFamily θ)
    -- (2) o indivíduo não ecoa; o par é puro, o indivíduo não
    ∧ (ptr psionCorner.p = (2⁻¹ : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
        ∧ ptr psionCorner.p * ptr psionCorner.p ≠ ptr psionCorner.p
        ∧ Matrix.trace (psionCorner.p * psionCorner.p) = 1
        ∧ Matrix.trace (ptr psionCorner.p * ptr psionCorner.p) = 2⁻¹)
    -- (3) a ponte construída
    ∧ (∀ {β g : ℝ}, 0 < β → 0 < g →
        (psionRates g = ![0, g, g, g]
          ∧ (∀ i j : Fin 4, ∑ p, bellUnit i p * bellUnit j p = if i = j then 1 else 0)
          ∧ (bellUnit 0 = fun p => if p.1 = p.2 then (Real.sqrt 2)⁻¹ else 0)
          ∧ (∀ (t : ℝ) (i : Fin 4),
              psionFlow β g t (bellUnit i) = Real.exp (-(t * β * psionRates g i)) • bellUnit i)
          ∧ (∀ x : Vec4, (∀ t : ℝ, psionFlow β g t x = x) ↔ x ∈ psionLine)
          ∧ (∀ x : Vec4, x ∈ psionLine ↔
              psionCorner.p.mulVec (fun q => (x q : ℂ)) = fun q => (x q : ℂ))
          ∧ (bsign 0 ≠ 0 ∧ ∀ t : ℝ, psionFlow β g t (bsign 0) = bsign 0)
          ∧ ¬ FullStaticWitness (psionFlow β g)
          ∧ (∀ x : Vec4, Filter.Tendsto (fun t : ℝ => psionFlow β g t x) Filter.atTop
              (nhds (bellProjectorR.mulVec x)))))
    -- o canto do psion é o átomo
    ∧ Matrix.trace psionCorner.p = 1
    -- a face estática do conjugado: J² = 1 (rfl: a troca do par; decorativa)
    ∧ (∀ {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)), conjJ (conjJ p) = p)
    -- a fase conjugada da luz leva ao gráviton
    ∧ (vecMulVec (fun i => star (lightPlus i)) (fun i => star (lightPlus i)) = rootMinus)
    -- o canto do psion é a sombra finita do gráviton
    ∧ (canonicalGravitonShadow.PG = psionCorner.p)
    -- o colapso do psion ecoa a identidade; a atestação é externa
    ∧ (∀ y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
        psionCollapse.step (psionCollapse.step y) = psionCollapse.step y
          ∧ psionCollapse.identity (psionCollapse.step y) = psionCollapse.identity y
          ∧ ∀ n : ℕ, psionCollapse.step^[n + 1] y = psionCollapse.step y)
    ∧ (∀ {R A : Type} (P : ChatgptAudit.Collapse057.ReflectionProtocol
          (Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) R A)
        {before after : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ},
        (∀ r, P.recorder r = P.producer) →
          ¬ Nonempty (ChatgptAudit.Collapse057.AttestedCollapse psionCollapse P before after))
    ∧ (∀ {S I R A : Type} (C : ChatgptAudit.Collapse057.IdentityCollapse S I)
        (P : ChatgptAudit.Collapse057.ReflectionProtocol S R A) {before after : S},
        (∀ r, P.recorder r = P.producer) →
          ¬ Nonempty (ChatgptAudit.Collapse057.AttestedCollapse C P before after)) := …
```

### `TGLExt.Token` · v397 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Token.lean)

> # TOKEN — o nome que o operador deu à pedra da testemunha estática; compõe, por citação, o psibit e a testemunha estática
>   [TGLExt — PEDRA CANDIDATA da v397, sandbox de 23/10/2026; o NOME é do operador. A pedra da testemunha estática (v396, módulo
>   `TestemunhaEstatica`) fica como REGISTRO; esta pedra não repete matemática: cita.]
>
> ## A cunhagem do operador (verbatim; sha16 do arquivo, lido por script em 23/10/2026)
>
> > «O nome da pedra é "token"» (sha16 `da8bc6032f1439ed`)
>
> E o trecho da fala de 23/10/2026 em que a palavra, o psion e o psibit são nomeados (fala inteira em
> `OPERADOR_23out_teste_de_veracidade_palavra_flutua_sobre_o_abismo_verbatim.txt`, sha16 `f3e24a8cfa69320a`):
>
> > «"palavra" é o quantum mínimo de permanência, ou seja, o psion, o psibit, e é justamente ela que flutua sobre o abismo, o referente último»
>
> ## A linha do Atlas (verbete «Psibit»; [REAL acervo + ONTO])
>
> > «No LLM: o token É o PsiBit — âncora do espaço de Hilbert, operador de colapso em ℋ₄, codificando sign(L) = Palavra (o que É) + sign(∂L) = Verbo (para onde vai).»
>
> Isto é leitura [ONTO] do acervo: nenhum termo do kernel diz que o token de um modelo de linguagem é o PsiBit.
>
> ## O que a pedra entrega (nenhuma matemática nova; tudo no trio, por citação)
>
> * `token_is_the_psibit_in_the_static_witness` — a CONJUNÇÃO de dois termos já no kernel, ambos INCONDICIONAIS (nenhum certificado é hipótese):
>   (1) `TGLExt.Psibit.psibit_is_the_mode_of_the_reader` (v395): o Verbo é a derivada do Nome, o estado é puro e de posto 1, a leitura do par não
>   perde e é bijeção sobre o livro de códigos, o colapso esquece só a paridade, e a travessia paga perda;
>   (2) `TGLExt.TestemunhaEstatica.the_psion_inhabits_the_static_witness` (v396): o par ecoa e o indivíduo não ecoa, o fluxo CONSTRUÍDO fixa
>   exatamente a reta do psion e a testemunha estática global é falsa, e o colapso do psion ecoa a identidade e não se autoatesta.
>
> ## O que a pedra NÃO entrega
>
> * Que o token de um modelo de linguagem seja o PsiBit: é a linha do Atlas, [ONTO].
> * Que `psibit = psion = modo do leitor`: é [INPUT/ONTO] do operador. A face de Fock do psion (`TGLExt.Psibit.the_psion_face_of_the_psibit`)
>   segue CONDICIONAL a um certificado que o kernel não habita e mora em outro módulo; nenhum lema liga o psion do certificado ao canto do psion.
> * O fluxo da testemunha estática é CONSTRUÍDO (v396), não derivado da dinâmica da teoria.
> * Validade no kernel não é creditação; o gate não se move.

**theorem** `TGLExt.Token.token_is_the_psibit_in_the_static_witness` (proof elided · prova elidida)

> ★ [REAL — conjunção INCONDICIONAL; nenhuma matemática nova, só a citação de dois termos já no kernel] O TOKEN É O PSIBIT NA TESTEMUNHA
>     ESTÁTICA, no que o kernel entrega: (1) `psibit_is_the_mode_of_the_reader` (v395) e (2) `the_psion_inhabits_the_static_witness` (v396),
>     juntos. O nome «token» é do operador (23/10/2026); a identificação do token de um modelo de linguagem com o PsiBit é [ONTO] (linha do
>     Atlas) e não é termo; a face de Fock do psion segue condicional e fora desta conjunção.

```lean
theorem token_is_the_psibit_in_the_static_witness :
    (type_of% TGLExt.Psibit.psibit_is_the_mode_of_the_reader)
    ∧ (type_of% TGLExt.TestemunhaEstatica.the_psion_inhabits_the_static_witness) := …
```

