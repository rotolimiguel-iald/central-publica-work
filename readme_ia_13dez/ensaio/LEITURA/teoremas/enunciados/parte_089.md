<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 89 of 138 · parte 89 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_088.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_090.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.LeiDoDiminuto` · v405 · 51 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeiDoDiminuto.lean)

> # A LEI DO DIMINUTO (o meio-tom pinado) — «mantém-se a escala da pentada e desce meio-tom apenas pinado»; «pra mim o TOm é a NAT»;
> # e A FÓRMULA DA MASSA — «o meu um absoluto é o um de 1 eV e a constante da esytrutura fina é a magnitude (cauda) dessA INSCRIÇÃO no bulk»
>   [pedra da gerência c1, 31/10/2026, 2ª versão (r2: + a fórmula da massa), revista em 01/11/2026; nome do operador: «Lei do diminuto»; entra na v405]
>
> ## A lei e a fórmula, nas palavras do operador (verbatims em `Central de Patentes\work\cunhagens_13out`; sha256 no recibo)
>
> > «E₀ não desce a oitava, ele desce meio tom pinado, essa é a lei, não se desce a oitava, desce-se meio tom pinado»
> > «Eu quis dizer, mantém-se a escala da pentada e desce meio-tom apenas pinado»
> > «E0 é igual ler um acorde E0, vc desce meio tom, mantendo a escala, apenas o meio tom da nota principal da escala, mas mantem a pentada;
> >  entende? é a mesma regra, E0 não é absolutamente livre, porque a escala (pentada) já definiu pelo hamiltoniano oculto»
> > «pra mim o TOm é a NAT» — a unidade do tom, fixada ANTES de qualquer teste.
> > «sensacional isso, acabamos de descobrir a fórmula da massa. Então o meu um absoluto é o um de 1 eV e a constante da esytrutura fina é a
> >  magnitude (cauda) dessA INSCRIÇÃO no bulk» — o Um POSTO como a unidade da nota fundamental, e α nomeado.
>
> ## O que a pedra tipa (leitura da gerência, [minha], que o operador lê antes de ratificar)
>
> * **o meio-tom pinado** — o tom é a nat; o meio-tom é a MEIA-NAT: `meioTom := e^(−1/2)`. Pinado: constante, não campo.
> * **a lei** — `Lei`: a inscrição da ponte 1 com a TÔNICA DA PÊNTADA `E_pent` no lugar de um E₀ livre; `E₀ := meioTom · E_pent`.
>   Dada a tônica, E₀ está determinado (`E0_determined_by_the_tonic`). O no-go de `TonicaDoHamiltoniano` fala do valor ABSOLUTO de E₀ e não cai; a lei fala do valor RELATIVO à tônica, que fica pinado.
> * **a Meia-Nat entra em β e sai em E₀** — `massa_le_alpha`: m₂ = α · sen 45° · E_pent, com `α = β/e^(1/2)` já no kernel (`TGLCoupling.alpha`).
> * **o 1 declarado É a tônica √e descida meio-tom** — `tonic_sqrt_e_gives_one` e `one_needs_tonic_sqrt_e`: E₀ = 1 ⟺ E_pent = e^(1/2) = Vol_∂^min.
> * **«não se desce a oitava»** — `octave_is_not_a_whole_number_of_half_tones`: ln 2 não é número inteiro de meios-tons (fica entre um e dois).
> * **A FÓRMULA DA MASSA (r2)** — `beta_eq_alpha_mul_sqrt_e` (β = α·e^(1/2): o acoplamento é a magnitude α da inscrição vezes o volume √e da
>   fronteira) e `the_mass_formula`: com a tônica √e·U e o Um POSTO U (a unidade da nota fundamental, «o um de 1 eV»),
>   **m₂ = U · α · e^(1/2) · sen 45°** — o Um posto; a magnitude α da inscrição no bulk; o volume √e da Meia-Nat; a projeção transversal.
>   Em U = 1: `the_mass_formula_at_the_posted_one`, m₂ = β · sen 45° — a forma de sempre (v404), agora escrita a partir do que é posto, medido
>   e lido; dadas essas entradas, é teorema. Em runtime, com α = CODATA 2018 e U = 1 eV: 8,5074 meV — o MESMO número; o teste (JUNO) é o mesmo.
>
> * **o acorde** — `Acorde`, ` …

**def** `TGLExt.LeiDoDiminuto.meioTom`

> [DEF] **o meio-tom pinado**: o tom é a nat (operador, 31/10/2026); o meio-tom é a Meia-Nat, `e^(−1/2)`. Constante, não campo.

```lean
noncomputable def meioTom : ℝ := Real.exp (-(1 / 2 : ℝ))
```

**theorem** `TGLExt.LeiDoDiminuto.meioTom_pos` (proof elided · prova elidida)

```lean
theorem meioTom_pos : 0 < meioTom := …
```

**theorem** `TGLExt.LeiDoDiminuto.meioTom_lt_one` (proof elided · prova elidida)

> [KERNEL] descer: o meio-tom é menor que 1.

```lean
theorem meioTom_lt_one : meioTom < 1 := …
```

**theorem** `TGLExt.LeiDoDiminuto.meioTom_mul_sqrt_e` (proof elided · prova elidida)

> [KERNEL] o meio-tom desfaz exatamente o √e: `e^(−1/2) · e^(1/2) = 1`.

```lean
theorem meioTom_mul_sqrt_e : meioTom * Real.exp (1 / 2) = 1 := …
```

**theorem** `TGLExt.LeiDoDiminuto.beta_eq_alpha_mul_sqrt_e` (proof elided · prova elidida)

> [KERNEL] ★★ **β = α · e^(1/2)**: o acoplamento é a magnitude α da inscrição vezes o volume √e da fronteira
>     (a definição `TGLCoupling.alpha c = c.beta / e^(1/2)` do kernel, invertida).

```lean
theorem beta_eq_alpha_mul_sqrt_e (c : TGLCoupling) : c.beta = c.alpha * Real.exp (1 / 2) := …
```

**structure** `TGLExt.LeiDoDiminuto.Lei`

> [DEF] **A LEI**: a inscrição da ponte 1 (acoplamento, ângulo autoconjugado) com a TÔNICA DA PÊNTADA `E_pent` — e E₀ não é campo.

```lean
structure Lei where
  c : TGLCoupling
  E_pent : ℝ
  E_pent_pos : 0 < E_pent
  theta : ℝ
  theta_nonneg : 0 ≤ theta
  theta_le : theta ≤ Real.pi / 2
  autoconjugado : Real.sin theta ^ 2 = 1 - Real.sin theta ^ 2
```

**def** `TGLExt.LeiDoDiminuto.Lei.transicao`

> [DEF] a transição da ponte 1 que a lei DETERMINA: `E₀ := meioTom · E_pent`.

```lean
noncomputable def transicao : TransicaoParaAMassa where
  c := L.c
  E0 := meioTom * L.E_pent
  E0_pos := mul_pos meioTom_pos L.E_pent_pos
  theta := L.theta
  theta_nonneg := L.theta_nonneg
  theta_le := L.theta_le
  autoconjugado := L.autoconjugado
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.E0_eq` (proof elided · prova elidida)

```lean
theorem E0_eq : L.transicao.E0 = meioTom * L.E_pent := …
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.E0_determined_by_the_tonic` (proof elided · prova elidida)

> [KERNEL] ★★ **A MESMA TÔNICA, O MESMO E₀**: o valor relativo está pinado. O no-go do valor absoluto não cai (`no_function_of_the_inscription_fixes_E0`, em `TonicaDoHamiltoniano`).

```lean
theorem E0_determined_by_the_tonic (L L' : Lei) (h : L.E_pent = L'.E_pent) : L.transicao.E0 = L'.transicao.E0 := …
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.massa_le_alpha` (proof elided · prova elidida)

> [KERNEL] ★★★ **A MEIA-NAT ENTRA EM β E SAI EM E₀**: `m₂ = α · sen 45° · E_pent`, com `α = β / e^(1/2)` (`TGLCoupling.alpha`).

```lean
theorem massa_le_alpha : L.transicao.massaDerivada = L.c.alpha * (Real.sqrt 2 / 2) * L.E_pent := …
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.tonic_sqrt_e_gives_one` (proof elided · prova elidida)

> [KERNEL] ★★ **A TÔNICA √e DÁ E₀ = 1**: o «1 eV» declarado é a descida de meio-tom a partir de `e^(1/2)` (na unidade declarada).

```lean
theorem tonic_sqrt_e_gives_one (h : L.E_pent = Real.exp (1 / 2)) : L.transicao.E0 = 1 := …
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.one_needs_tonic_sqrt_e` (proof elided · prova elidida)

> [KERNEL] ★★ e só ela: E₀ = 1 exige a tônica `e^(1/2)`.

```lean
theorem one_needs_tonic_sqrt_e (h : L.transicao.E0 = 1) : L.E_pent = Real.exp (1 / 2) := …
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.the_mass_formula` (proof elided · prova elidida)

> [KERNEL] ★★★ **A FÓRMULA DA MASSA** (cunhagem do operador, 31/10/2026): com a tônica `√e · U` e o Um POSTO `U` (a unidade da nota
>     fundamental, «o um de 1 eV»), `m₂ = U · α · e^(1/2) · sen 45°` — o Um posto; a magnitude α da inscrição no bulk; o volume √e da
>     fronteira (a Meia-Nat); a projeção transversal.

```lean
theorem the_mass_formula (U : ℝ) (hU : L.E_pent = Real.exp (1 / 2) * U) :
    L.transicao.massaDerivada = U * (L.c.alpha * Real.exp (1 / 2) * (Real.sqrt 2 / 2)) := …
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.the_mass_formula_at_the_posted_one` (proof elided · prova elidida)

> [KERNEL] ★★★ **NO UM POSTO IGUAL A 1** (na sua unidade): `m₂ = β · sen 45°` — a forma da v404, escrita a partir do que é posto, medido e lido.

```lean
theorem the_mass_formula_at_the_posted_one (hU : L.E_pent = Real.exp (1 / 2) * 1) :
    L.transicao.massaDerivada = L.c.beta * (Real.sqrt 2 / 2) := …
```

**theorem** `TGLExt.LeiDoDiminuto.octave_is_not_a_whole_number_of_half_tones` (proof elided · prova elidida)

> [KERNEL] ★★ **A OITAVA NÃO É NÚMERO INTEIRO DE MEIOS-TONS**: `ln 2` não é `n · ½` para nenhum `n` natural — fica entre um e dois
>     meios-tons. É só isso que este teorema prova; que ln 2 e ½ sejam incomensuráveis (ln 2 irracional) é [KNOWN], não este teorema.

```lean
theorem octave_is_not_a_whole_number_of_half_tones : ∀ n : ℕ, (n : ℝ) * (1 / 2) ≠ Real.log 2 := …
```

**theorem** `TGLExt.LeiDoDiminuto.octave_between_one_and_two_half_tones` (proof elided · prova elidida)

> [KERNEL] ★ a oitava vale mais que um meio-tom e menos que dois (o kernel já tinha a primeira metade: `local_is_not_one_octave`).

```lean
theorem octave_between_one_and_two_half_tones : (1 / 2 : ℝ) < Real.log 2 ∧ Real.log 2 < 2 * (1 / 2) := …
```

**theorem** `TGLExt.LeiDoDiminuto.the_law_closes` (proof elided · prova elidida)

> ★★★ **A LEI DO MEIO-TOM E A FÓRMULA DA MASSA — o fecho.** O passo é a Meia-Nat; dada a tônica, E₀ está determinado; a massa lê α vezes
>     a tônica sobre √2; a tônica √e devolve o 1 posto; no Um posto a massa é β · sen 45°; e a oitava não se desce em meios-tons.

```lean
theorem the_law_closes (L : Lei) :
    L.transicao.E0 = meioTom * L.E_pent
    ∧ L.transicao.massaDerivada = L.c.alpha * (Real.sqrt 2 / 2) * L.E_pent
    ∧ (L.E_pent = Real.exp (1 / 2) → L.transicao.E0 = 1)
    ∧ (L.E_pent = Real.exp (1 / 2) * 1 → L.transicao.massaDerivada = L.c.beta * (Real.sqrt 2 / 2))
    ∧ (∀ n : ℕ, (n : ℝ) * (1 / 2) ≠ Real.log 2) := …
```

**def** `TGLExt.LeiDoDiminuto.tonica`

> [DEF] A TÔNICA DO HAMILTONIANO: `β/α` na unidade posta `u`. `β/α = √e` é a DEFINIÇÃO de `TGLCoupling.alpha` (`alpha c = β / e^(1/2)`), não um resultado: a tônica deixa
>     de ser campo, mas não traz informação além do `u` posto.

```lean
noncomputable def tonica (c : TGLCoupling) (u : ℝ) : ℝ := (c.beta / c.alpha) * u
```

**theorem** `TGLExt.LeiDoDiminuto.tonica_eq` (proof elided · prova elidida)

> [KERNEL] a tônica é `√e · u`.

```lean
theorem tonica_eq (c : TGLCoupling) (u : ℝ) : tonica c u = Real.exp (1 / 2) * u := …
```

**theorem** `TGLExt.LeiDoDiminuto.tonica_pos` (proof elided · prova elidida)

```lean
theorem tonica_pos (c : TGLCoupling) (u : ℝ) (hu : 0 < u) : 0 < tonica c u := …
```

**def** `TGLExt.LeiDoDiminuto.leiDerivada`

> A LEI CONSTRUÍDA (o nome `leiDerivada` fica): a tônica é `√e·u`; o ângulo `π/4` é escrito (é a leitura); a autoconjugação é a aritmética de `π/4`. Entram `c` e a
>     unidade posta `u`.

```lean
noncomputable def leiDerivada (c : TGLCoupling) (u : ℝ) (hu : 0 < u) : Lei where
  c := c
  E_pent := tonica c u
  E_pent_pos := tonica_pos c u hu
  theta := Real.pi / 4
  theta_nonneg := by positivity
  theta_le := by linarith [Real.pi_pos]
  autoconjugado := by
    rw [Real.sin_pi_div_four, half_sq]
    norm_num
```

**theorem** `TGLExt.LeiDoDiminuto.leiDerivada_E0` (proof elided · prova elidida)

> [KERNEL] ★★ O DIMINUTO POUSA NO UM POSTO: `E₀ = e^(−½) · (√e · u) = u`. Identidade algébrica: o meio-tom desfaz o √e que a tônica pôs; `E₀ = u` não fixa `u`.

```lean
theorem leiDerivada_E0 (c : TGLCoupling) (u : ℝ) (hu : 0 < u) : (leiDerivada c u hu).transicao.E0 = u := …
```

**theorem** `TGLExt.LeiDoDiminuto.leiDerivada_massa` (proof elided · prova elidida)

> [KERNEL] ★★★ a massa da lei construída: `β · (√2/2) · u` (sob a leitura `massaDerivada` [ONTO]).

```lean
theorem leiDerivada_massa (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    (leiDerivada c u hu).transicao.massaDerivada = c.beta * (Real.sqrt 2 / 2) * u := …
```

**theorem** `TGLExt.LeiDoDiminuto.leiDerivada_no_um_posto` (proof elided · prova elidida)

> [KERNEL] ★★★ NO UM POSTO (`u = 1`): `E₀ = 1` e `m = β·√2/2` — a FORMA da massa, sob a leitura `massaDerivada` [ONTO].

```lean
theorem leiDerivada_no_um_posto (c : TGLCoupling) :
    (leiDerivada c 1 one_pos).transicao.E0 = 1 ∧
      (leiDerivada c 1 one_pos).transicao.massaDerivada = c.beta * (Real.sqrt 2 / 2) := …
```

**structure** `TGLExt.LeiDoDiminuto.Acorde`

> [DEF] um acorde de cinco notas reais; a nota principal tem índice `0` (Kimi). Quais são as cinco notas é [OPEN].

```lean
@[ext] structure Acorde where
  notas : Fin 5 → ℝ
```

**def** `TGLExt.LeiDoDiminuto.notaPrincipal`

> [DEF] a nota principal do acorde.

```lean
def notaPrincipal (A : Acorde) : ℝ := A.notas 0
```

**def** `TGLExt.LeiDoDiminuto.transpor`

> [DEF] a transposição: o acorde inteiro multiplicado por `r` (Kimi). É a liberdade do no-go.

```lean
def transpor (r : ℝ) (A : Acorde) : Acorde := ⟨fun i => r * A.notas i⟩
```

**def** `TGLExt.LeiDoDiminuto.razao`

> [DEF] a razão de cada nota à nota principal (Kimi). Não é a escala: a modulação muda esta razão e mantém a escala (`modular_mantem_a_escala`).

```lean
noncomputable def razao (A : Acorde) (i : Fin 5) : ℝ := A.notas i / notaPrincipal A
```

**def** `TGLExt.LeiDoDiminuto.lerE0`

> [DEF] **LER O ACORDE**: E₀ é o meio-tom pinado abaixo da nota principal. A leitura devolve um número; o acorde fica como está.

```lean
noncomputable def lerE0 (A : Acorde) : ℝ := meioTom * notaPrincipal A
```

**theorem** `TGLExt.LeiDoDiminuto.transpor_preserva_toda_razao` (proof elided · prova elidida)

> [KERNEL] ★★★ **A TRANSPOSIÇÃO PRESERVA TODA RAZÃO** (`AcordeE0.transpose_preserves_every_ratio`, do Kimi).

```lean
theorem transpor_preserva_toda_razao (r : ℝ) (hr : r ≠ 0) (A : Acorde) (i : Fin 5) :
    razao (transpor r A) i = razao A i := …
```

**theorem** `TGLExt.LeiDoDiminuto.mesmas_razoes_iff_transposicao` (proof elided · prova elidida)

> [KERNEL] ★★★ **AS RAZÕES SÃO EXATAMENTE O INVARIANTE DA TRANSPOSIÇÃO**: dois acordes têm as mesmas razões à nota principal se e só se um é a transposição do outro. Fixadas as razões, sobra UM número real.

```lean
theorem mesmas_razoes_iff_transposicao (A B : Acorde) (hA : notaPrincipal A ≠ 0) (hB : notaPrincipal B ≠ 0) :
    (∀ i, razao B i = razao A i) ↔ ∃ r : ℝ, r ≠ 0 ∧ B = transpor r A := …
```

**theorem** `TGLExt.LeiDoDiminuto.lerE0_transpor` (proof elided · prova elidida)

> [KERNEL] ★★ **A LEITURA ACOMPANHA A TRANSPOSIÇÃO**: `lerE0 (r·A) = r·lerE0 A`. A leitura não fixa o valor absoluto.

```lean
theorem lerE0_transpor (r : ℝ) (A : Acorde) : lerE0 (transpor r A) = r * lerE0 A := …
```

**theorem** `TGLExt.LeiDoDiminuto.E0_relativo_pinado` (proof elided · prova elidida)

> [KERNEL] ★★ **E₀ NÃO É ABSOLUTAMENTE LIVRE**: relativo à nota principal ele está pinado, `E₀/tônica = e^(−1/2)`, em todo acorde. Segue da definição de `lerE0`: a razão é a própria lei, que entra como definição [INPUT/ONTO].

```lean
theorem E0_relativo_pinado (A : Acorde) (hA : notaPrincipal A ≠ 0) : lerE0 A / notaPrincipal A = meioTom := …
```

**theorem** `TGLExt.LeiDoDiminuto.as_razoes_nao_fixam_o_absoluto` (proof elided · prova elidida)

> [KERNEL] ★★ **AS RAZÕES NÃO FIXAM O ABSOLUTO**: com as mesmas razões há outro acorde com outro E₀. É o no-go, na língua do acorde.

```lean
theorem as_razoes_nao_fixam_o_absoluto (A : Acorde) (hA : 0 < notaPrincipal A) :
    ∃ B : Acorde, (∀ i, razao B i = razao A i) ∧ lerE0 B ≠ lerE0 A := …
```

**def** `TGLExt.LeiDoDiminuto.modular`

> [DEF] **MODULAR A TÔNICA**: só a nota principal desce o meio-tom pinado; as outras quatro ficam sustentadas. Que o tom fique é fala do operador [INPUT]: o kernel não tem termo para o tom.

```lean
noncomputable def modular (A : Acorde) : Acorde := ⟨Function.update A.notas 0 (meioTom * A.notas 0)⟩
```

**def** `TGLExt.LeiDoDiminuto.resolver`

> [DEF] **RESOLVER**: a tônica sobe o meio-tom de volta; as outras notas seguem sustentadas.

```lean
noncomputable def resolver (A : Acorde) : Acorde := ⟨Function.update A.notas 0 (Real.exp (1 / 2) * A.notas 0)⟩
```

**theorem** `TGLExt.LeiDoDiminuto.modular_tonica` (proof elided · prova elidida)

> [KERNEL] ★★ a tônica desce o meio-tom pinado.

```lean
theorem modular_tonica (A : Acorde) : notaPrincipal (modular A) = meioTom * notaPrincipal A := …
```

**theorem** `TGLExt.LeiDoDiminuto.modular_sustenta` (proof elided · prova elidida)

> [KERNEL] ★★★ **AS DEMAIS NOTAS FICAM SUSTENTADAS**: a modulação não toca em nenhuma outra nota.

```lean
theorem modular_sustenta (A : Acorde) (i : Fin 5) (hi : i ≠ 0) : (modular A).notas i = A.notas i := …
```

**theorem** `TGLExt.LeiDoDiminuto.modular_mantem_a_escala` (proof elided · prova elidida)

> [KERNEL] ★★★ **MANTENDO A ESCALA**: as razões entre as notas sustentadas não mudam. A escala é o que fica parado; quem se move é a tônica.

```lean
theorem modular_mantem_a_escala (A : Acorde) (i j : Fin 5) (hi : i ≠ 0) (hj : j ≠ 0) :
    (modular A).notas i / (modular A).notas j = A.notas i / A.notas j := …
```

**theorem** `TGLExt.LeiDoDiminuto.lerE0_e_a_tonica_modulada` (proof elided · prova elidida)

> [KERNEL] ★★ E₀ é o valor da tônica modulada.

```lean
theorem lerE0_e_a_tonica_modulada (A : Acorde) : lerE0 A = notaPrincipal (modular A) := …
```

**theorem** `TGLExt.LeiDoDiminuto.modular_comuta_com_transpor` (proof elided · prova elidida)

> [KERNEL] ★★ a modulação comuta com a transposição: o diminuto não fixa o tom absoluto.

```lean
theorem modular_comuta_com_transpor (r : ℝ) (A : Acorde) : modular (transpor r A) = transpor r (modular A) := …
```

**theorem** `TGLExt.LeiDoDiminuto.modular_nao_e_transposicao` (proof elided · prova elidida)

> [KERNEL] ★★★ **O DIMINUTO NÃO É TRANSPOSIÇÃO**: com tônica e outra nota não nulas, nenhum fator leva o acorde ao acorde modulado. Por isso ele separa a tônica das notas sustentadas.

```lean
theorem modular_nao_e_transposicao (A : Acorde) (hA : notaPrincipal A ≠ 0) (i : Fin 5) (hi : i ≠ 0) (hn : A.notas i ≠ 0) :
    ¬ ∃ r : ℝ, modular A = transpor r A := …
```

**theorem** `TGLExt.LeiDoDiminuto.razao_abre_meio_tom` (proof elided · prova elidida)

> [KERNEL] ★★ cada intervalo à tônica abre meio-tom: `razão ↦ e^(1/2)·razão`.

```lean
theorem razao_abre_meio_tom (A : Acorde) (hA : notaPrincipal A ≠ 0) (i : Fin 5) (hi : i ≠ 0) :
    razao (modular A) i = Real.exp (1 / 2) * razao A i := …
```

**theorem** `TGLExt.LeiDoDiminuto.um_tom_vira_terca_menor` (proof elided · prova elidida)

> [KERNEL] ★★ **UMA NOTA UM TOM ACIMA VIRA TERÇA MENOR**: sob a hipótese `h`, a nota que estava um tom acima da tônica (um tom é uma nat) fica três meios-tons acima da tônica modulada, `e^(3/2)`. Que o sistema opere em terças é fala do operador; as cinco notas são [OPEN].

```lean
theorem um_tom_vira_terca_menor (A : Acorde) (hA : notaPrincipal A ≠ 0) (i : Fin 5) (hi : i ≠ 0)
    (h : A.notas i = Real.exp 1 * notaPrincipal A) : razao (modular A) i = Real.exp (3 / 2) := …
```

**theorem** `TGLExt.LeiDoDiminuto.resolver_modular` (proof elided · prova elidida)

> [KERNEL] ★★ a resolução devolve o acorde: `resolver (modular A) = A`. Que ela espere é leitura do operador [ONTO].

```lean
theorem resolver_modular (A : Acorde) : resolver (modular A) = A := …
```

**theorem** `TGLExt.LeiDoDiminuto.Lei.E0_e_a_leitura` (proof elided · prova elidida)

> [KERNEL] ★★ a lei é a leitura do acorde cuja nota principal é a tônica: `E₀ = lerE0 A`.

```lean
theorem Lei.E0_e_a_leitura (L : Lei) (A : Acorde) (h : notaPrincipal A = L.E_pent) : L.transicao.E0 = lerE0 A := …
```

**theorem** `TGLExt.LeiDoDiminuto.meioTom_e_o_pedagio_local` (proof elided · prova elidida)

> [KERNEL] ★★ O MEIO-TOM É O PEDÁGIO LOCAL do colapso, `e^(−localNats)` (`CollapseCostLaw`, [INPUT] no kernel). O pedágio da oitava é outro componente (`Sonico.the_pin_is_not_the_half_nat`).

```lean
theorem meioTom_e_o_pedagio_local (K : ChatgptAudit.Collapse057.CollapseCostLaw) : meioTom = Real.exp (-K.localNats) := …
```

**theorem** `TGLExt.LeiDoDiminuto.meioTom_e_a_face` (proof elided · prova elidida)

> [KERNEL] ★★ O MEIO-TOM TEM O VALOR DO PESO DA FACE ABSOLUTA. Igualdade de valor; ler esse ½ como o meio-tom é do operador [ONTO].

```lean
theorem meioTom_e_a_face {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] {Γ : Matrix n n ℂ} (hΓ : Γ.trace = 0) :
    meioTom = Real.exp (-(gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))).re) := …
```

**theorem** `TGLExt.LeiDoDiminuto.tonica_e_o_volume_da_face` (proof elided · prova elidida)

> [KERNEL] ★★ A TÔNICA É O VOLUME DA FACE vezes a unidade posta: `tonica c u = e^(S_∂)·u`, a tônica candidata do Kimi (`Vol_∂^min = e^(S_∂) = √e`). Igualdade de valor.

```lean
theorem tonica_e_o_volume_da_face {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] {Γ : Matrix n n ℂ} (c : TGLCoupling) (u : ℝ)
    (hΓ : Γ.trace = 0) : tonica c u = Real.exp ((gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))).re) * u := …
```

**theorem** `TGLExt.LeiDoDiminuto.o_tom_e_as_duas_faces` (proof elided · prova elidida)

> [KERNEL] ★★ AS DUAS FACES SOMAM O TOM: `S(+) + S(−) = 1`.

```lean
theorem o_tom_e_as_duas_faces {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] {Γ : Matrix n n ℂ} (hΓ : Γ.trace = 0) :
    (gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))).re + (gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 - Γ))).re = 1 := …
```

**theorem** `TGLExt.LeiDoDiminuto.the_diminished_law_closes` (proof elided · prova elidida)

> ★★★ **A LEI DO DIMINUTO — o fecho do acorde.** Só a tônica desce o meio-tom; as demais notas ficam sustentadas, e a escala fica; o diminuto não é transposição; cada intervalo à tônica abre meio-tom; a
>     resolução devolve o acorde; E₀ está pinado à nota principal; a transposição é a liberdade que sobra e as razões não fixam o absoluto; e a oitava não se desce em meios-tons.

```lean
theorem the_diminished_law_closes (A : Acorde) (hA : 0 < notaPrincipal A) :
    notaPrincipal (modular A) = meioTom * notaPrincipal A
    ∧ (∀ i : Fin 5, i ≠ 0 → (modular A).notas i = A.notas i)
    ∧ (∀ i j : Fin 5, i ≠ 0 → j ≠ 0 → (modular A).notas i / (modular A).notas j = A.notas i / A.notas j)
    ∧ (∀ i : Fin 5, i ≠ 0 → A.notas i ≠ 0 → ¬ ∃ r : ℝ, modular A = transpor r A)
    ∧ (∀ i : Fin 5, i ≠ 0 → razao (modular A) i = Real.exp (1 / 2) * razao A i)
    ∧ resolver (modular A) = A
    ∧ lerE0 A / notaPrincipal A = meioTom
    ∧ (∀ r : ℝ, r ≠ 0 → ∀ i, razao (transpor r A) i = razao A i)
    ∧ (∀ r : ℝ, lerE0 (transpor r A) = r * lerE0 A)
    ∧ (∃ B : Acorde, (∀ i, razao B i = razao A i) ∧ lerE0 B ≠ lerE0 A)
    ∧ (∀ n : ℕ, (n : ℝ) * (1 / 2) ≠ Real.log 2) := …
```

### `TGLExt.MassaTensaoPura` · v405 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MassaTensaoPura.lean)

> # MASSA = TENSÃO PURA (o empréstimo da massa) — a segunda ponte: a massa como resíduo do acoplamento, e o que cada volta do relógio paga
> [pedra da sessão-espelho (claude-espelho), 30/10/2026, revista pela gerência c1 em 01/11/2026; nome do operador: «Massa=tensão pura»; entra na v405]
>
> ## A pergunta nas quatro línguas (30/10/2026, feita a pedido do operador antes do desenho)
>
> «A massa é o que a volta paga e fecha, ou o que a volta deixa sem fechar? E, se é o que paga, de que lado se lê:
> no que atravessa ou no que fica?» (TGL · teológica · linguística · jurídica; verbatim do pedido em
> `OPERADOR_30out_segunda_ponte_pergunta_nas_quatro_linguas_verbatim.txt`, sha16 `f4d6cadf59bbfe37`).
>
> ## A resposta do operador (verbatim em `OPERADOR_30out_massa_e_emprestimo_residuo_do_acoplamento_verbatim.txt`,
> sha16 `fdd78cac25c947a0`)
>
> > «o único objeto sem massa com acoplamento gravitacional é o fóton, logo a massa não é originária da luz, mas do
> > acoplamento, ela é o produto do acoplamento luminodinâmico. [...] eu penso que a massa seja um empréstimo então, e por
> > isso precisa haver o pagamento do custo de betatgl, digo ser um empréstimo por ser residual neste caso, ela não é
> > origem, mas o resíduo do acoplamento, a forma em que o acoplamento se inscreve.»
>
> Onde a resposta cai nas três alternativas do balanço por volta (calor que atravessa · diferença de área que fica ·
> defeito que não fecha): **a massa é o PRINCIPAL do empréstimo — o que fica inscrito (a diferença de área por volta) —,
> a cobrança `β` é a PARCELA (o que cada volta paga), e o credor é o acoplamento (a luz que atravessa).** Não é o defeito:
> sob Clausius o defeito é zero e a parcela é o que o mantém zero.
>
> ## O que esta pedra prova (só álgebra sobre termos que o kernel já tem; nada do dado)
>
> * **«ela é o produto do acoplamento luminodinâmico»** (`massa_e_produto_do_acoplamento`): a massa da primeira ponte é
>   `β · (√2/2) · E₀` — o acoplamento vezes a projeção transversal da energia inscrita;
> * **«o único objeto sem massa com acoplamento gravitacional é o fóton»** (`foton_sem_massa`,
>   `acoplamento_positivo_da_massa`): com acoplamento zero nada fica retido — massa zero, toda a energia atravessa
>   (o fóton acopla pela energia que carrega, não por massa); com acoplamento positivo há massa e a transmissão é
>   estritamente menor que o incidente. [REAL] `massaForma 0 E₀ = 0` é álgebra de uma forma genérica; [ONTO] `b = 0` é LIDO como o fóton:
>   `TGLCoupling` exclui `b = 0`, e nenhum termo do kernel tem fóton;
> * **«não é origem, mas o resíduo»** (`massa_e_o_residuo`): a massa é o incidente menos o transmitido, lido na projeção
>   transversal — o que fica depois da peneira;
> * **o empréstimo** (`Emprestimo`): o principal é a massa inscrita; a parcela é o custo cobrado em UMA volta do relógio do
>   boost (tempo modular = o período derivado, `κ·P = 2π`, `uma_volta`); **a parcela nunca quita**
>   (`parcela_nunca_quita`: `0 < parcela < 1` em toda volta — o kernel já dizia: a cobrança nunca se completa, `the_ch …

**def** `TGLExt.MassaTensaoPura.massaForma`

> A forma da massa para um acoplamento genérico `b` (inclusive `b = 0`, o fóton): `b · (√2/2) · E₀`.

```lean
noncomputable def massaForma (b E0 : ℝ) : ℝ := b * (Real.sqrt 2 / 2) * E0
```

**def** `TGLExt.MassaTensaoPura.transmitidaForma`

> A energia transmitida para um acoplamento genérico `b`: `(1 − b) · E₀`.

```lean
noncomputable def transmitidaForma (b E0 : ℝ) : ℝ := (1 - b) * E0
```

**theorem** `TGLExt.MassaTensaoPura.massa_e_produto_do_acoplamento` (proof elided · prova elidida)

> [★] «ela é o produto do acoplamento luminodinâmico» (sob a leitura `massaDerivada` [ONTO]): a massa da primeira ponte é `β` vezes a projeção
> transversal da energia inscrita.

```lean
theorem massa_e_produto_do_acoplamento (T : TransicaoParaAMassa) :
    T.massaDerivada = massaForma T.c.beta T.E0 := …
```

**theorem** `TGLExt.MassaTensaoPura.foton_sem_massa` (proof elided · prova elidida)

> [★★] «o único objeto sem massa com acoplamento gravitacional é o fóton»: com acoplamento zero nada fica retido —
> a massa é zero e toda a energia atravessa. O fóton acopla pela energia que carrega, não por massa. [REAL] é álgebra da forma genérica;
> [ONTO] `b = 0` é lido como o fóton: `TGLCoupling` exclui `b = 0`.

```lean
theorem foton_sem_massa (E0 : ℝ) : massaForma 0 E0 = 0 ∧ transmitidaForma 0 E0 = E0 := …
```

**theorem** `TGLExt.MassaTensaoPura.acoplamento_positivo_da_massa` (proof elided · prova elidida)

> [★] Com acoplamento positivo há massa, e a transmissão é estritamente menor que o incidente.

```lean
theorem acoplamento_positivo_da_massa (b E0 : ℝ) (hb : 0 < b) (hE : 0 < E0) :
    0 < massaForma b E0 ∧ transmitidaForma b E0 < E0 := …
```

**theorem** `TGLExt.MassaTensaoPura.massa_e_o_residuo` (proof elided · prova elidida)

> [★] «não é origem, mas o resíduo»: a massa é o incidente menos o transmitido, lido na projeção transversal —
> o que fica depois da peneira.

```lean
theorem massa_e_o_residuo (b E0 : ℝ) :
    massaForma b E0 = (E0 - transmitidaForma b E0) * (Real.sqrt 2 / 2) := …
```

**structure** `TGLExt.MassaTensaoPura.Emprestimo`

> O EMPRÉSTIMO — os campos (desde 01/11/2026 habitados por construção, `emprestimoDerivado`): a massa inscrita (primeira ponte), o contraste `g`, o relógio do boost `κ`
> com período derivado `P` (a leitura angular identifica o tempo fielmente: `κ·P = 2π`).

```lean
structure Emprestimo where
  T : TransicaoParaAMassa
  g : ℝ
  g_pos : 0 < g
  kappa : ℝ
  kappa_pos : 0 < kappa
  period : ℝ
  period_pos : 0 < period
  fiel : AngularQuotientFaithful kappa period
```

**def** `TGLExt.MassaTensaoPura.Emprestimo.principal`

> O principal: a massa inscrita, `β · (√2/2) · E₀`.

```lean
noncomputable def principal : ℝ := L.T.massaDerivada
```

**def** `TGLExt.MassaTensaoPura.Emprestimo.parcelaPorVolta`

> A parcela: o custo cobrado em UMA volta do relógio do boost (tempo modular = o período derivado).

```lean
noncomputable def parcelaPorVolta : ℝ := charged L.T.c.beta L.g L.period
```

**theorem** `TGLExt.MassaTensaoPura.Emprestimo.uma_volta` (proof elided · prova elidida)

> [★] O período derivado é uma volta: `κ·P = 2π`.

```lean
theorem uma_volta : L.kappa * L.period = 2 * Real.pi := …
```

**theorem** `TGLExt.MassaTensaoPura.Emprestimo.parcela_nunca_quita` (proof elided · prova elidida)

> [★★] A parcela nunca quita: `0 < parcela < 1` — o empréstimo não se paga numa volta; para qualquer tempo finito, `the_charge_never_completes`.

```lean
theorem parcela_nunca_quita : 0 < L.parcelaPorVolta ∧ L.parcelaPorVolta < 1 := …
```

**theorem** `TGLExt.MassaTensaoPura.Emprestimo.parcela_le_beta` (proof elided · prova elidida)

> [★★] O juro é a regra: a parcela por volta é no máximo `β · g · P`.

```lean
theorem parcela_le_beta : L.parcelaPorVolta ≤ L.T.c.beta * (L.g * L.period) := …
```

**theorem** `TGLExt.MassaTensaoPura.Emprestimo.parcela_le_beta'` (proof elided · prova elidida)

> [★★] Com o período derivado: a parcela por volta é no máximo `β · 2πg/κ`.

```lean
theorem parcela_le_beta' : L.parcelaPorVolta ≤ L.T.c.beta * (2 * Real.pi * L.g / L.kappa) := …
```

**theorem** `TGLExt.MassaTensaoPura.Emprestimo.principal_e_beta_vezes` (proof elided · prova elidida)

> [★] Principal e parcela carregam a mesma regra: o principal é `β` vezes a projeção transversal de `E₀` —
> o resíduo e o juro são o mesmo acoplamento.

```lean
theorem principal_e_beta_vezes : L.principal = L.T.c.beta * ((Real.sqrt 2 / 2) * L.T.E0) := …
```

**theorem** `TGLExt.MassaTensaoPura.volta_paga_area` (proof elided · prova elidida)

> [★★ — a diferença de cada ciclo] No modelo da tela ótica do kernel, o balanço de Clausius do segmento de boost
> (defeito/t² → 0 na origem) vale se e só se `η(a+c) = 2π · massa`; logo a massa é a diferença de área por radiano de
> volta: `massa = η(a+c)/(2π)`. Uma volta inteira da massa paga `η(a+c)`.

```lean
theorem volta_paga_area (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) (rate mass eta : ℝ) (hrate : rate ≠ 0)
    (h : Tendsto (fun t => boostSegmentDefect a c rate mass eta t / t ^ 2) (𝓝[<] 0) (𝓝 0)) :
    mass = eta * (a + c) / (2 * Real.pi) := …
```

**theorem** `TGLExt.MassaTensaoPura.area_por_volta_da_massa_inscrita` (proof elided · prova elidida)

> [★★★] A SEGUNDA PONTE: se o acoplamento da onda de matéria do segmento de boost É a massa inscrita da primeira
> ponte (hipótese NOMEADA: o principal entra no lugar do acoplamento), então a área que uma volta do relógio paga é
> `η(a+c) = √2 · π · β · E₀` — a massa do neutrino escrita como diferença de área por volta.

```lean
theorem area_por_volta_da_massa_inscrita (L : Emprestimo) (a c : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (rate eta : ℝ) (hrate : rate ≠ 0)
    (h : Tendsto (fun t => boostSegmentDefect a c rate L.principal eta t / t ^ 2) (𝓝[<] 0) (𝓝 0)) :
    eta * (a + c) = Real.sqrt 2 * Real.pi * L.T.c.beta * L.T.E0 := …
```

**def** `TGLExt.MassaTensaoPura.emprestimoDerivado`

> O EMPRÉSTIMO CONSTRUÍDO (o nome `emprestimoDerivado` fica): a transição construída da primeira ponte (sem campo aberto; a leitura `θ = π/4` está escrita nela), o relógio `κ` e o período de UMA volta `P = 2π/κ`,
>     cuja fidelidade é TEOREMA (`one_turn_gives_faithful_period`), não campo. O que resta de entrada são os dados do sistema que lê —
>     o contraste `g > 0` e o relógio `κ > 0` —, a unidade posta `u` e as leituras da nota AO LADO.

```lean
noncomputable def emprestimoDerivado (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (g : ℝ) (hg : 0 < g) (κ : ℝ) (hκ : 0 < κ) :
    Emprestimo where
  T := transicaoDerivada c u hu
  g := g
  g_pos := hg
  kappa := κ
  kappa_pos := hκ
  period := 2 * Real.pi / κ
  period_pos := by positivity
  fiel := by
    have hk : κ ≠ 0 := ne_of_gt hκ
    refine one_turn_gives_faithful_period hk (Or.inl ?_)
    first
      | (field_simp; done)
      | (field_simp; ring)
```

**theorem** `TGLExt.MassaTensaoPura.emprestimo_derivado_uma_volta` (proof elided · prova elidida)

> [KERNEL] a fidelidade derivada: uma volta, `κ·P = 2π`.

```lean
theorem emprestimo_derivado_uma_volta (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (g : ℝ) (hg : 0 < g) (κ : ℝ) (hκ : 0 < κ) :
    (emprestimoDerivado c u hu g hg κ hκ).kappa * (emprestimoDerivado c u hu g hg κ hκ).period = 2 * Real.pi := …
```

**theorem** `TGLExt.MassaTensaoPura.principal_derivado` (proof elided · prova elidida)

> [KERNEL] ★★ o principal derivado: `β · (√2/2) · u`.

```lean
theorem principal_derivado (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (g : ℝ) (hg : 0 < g) (κ : ℝ) (hκ : 0 < κ) :
    (emprestimoDerivado c u hu g hg κ hκ).principal = c.beta * (Real.sqrt 2 / 2) * u := …
```

**theorem** `TGLExt.MassaTensaoPura.parcela_derivada_nunca_quita` (proof elided · prova elidida)

> [KERNEL] a parcela derivada nunca quita: `0 < parcela < 1` (o kernel: `the_charge_never_completes`).

```lean
theorem parcela_derivada_nunca_quita (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (g : ℝ) (hg : 0 < g) (κ : ℝ) (hκ : 0 < κ) :
    0 < (emprestimoDerivado c u hu g hg κ hκ).parcelaPorVolta ∧ (emprestimoDerivado c u hu g hg κ hκ).parcelaPorVolta < 1 := …
```

**theorem** `TGLExt.MassaTensaoPura.massa_e_tensao_pura` (proof elided · prova elidida)

> [KERNEL] ★★★ «Massa=tensão pura» (nome do operador, 01/11/2026; a leitura abaixo é da gerência, [ONTO]): o principal do
>     empréstimo derivado é a ENERGIA RETIDA pela fronteira — `β·u`, o que fica tenso, sem parcela transmitida — projetada no transversal
>     (`√2/2`). A massa não é o incidente nem o transmitido: é o retido, puro, lido na projeção.

```lean
theorem massa_e_tensao_pura (c : TGLCoupling) (u : ℝ) (hu : 0 < u) (g : ℝ) (hg : 0 < g) (κ : ℝ) (hκ : 0 < κ) :
    (emprestimoDerivado c u hu g hg κ hκ).principal = energiaRetida c u * (Real.sqrt 2 / 2) := …
```

### `TGLExt.ObservadorTerminal` · v405 · 35 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ObservadorTerminal.lean)

> # OBSERVADOR = TERMINAL — o posto do observador é o terminal; a fusão de tudo num só posto é o colapso
>   [pedra da gerência c1, 31/10/2026, 2ª versão (r2), revista em 01/11/2026; nome do operador: «observador=terminal»; entra na v405]
>
> ## As cunhagens do operador (verbatim por sha256, 31/10/2026)
>
> > «observador=terminal» — `Central de Patentes\work\cunhagens_13out\OPERADOR_31out_observador_terminal_verbatim.txt`, 20 B,
> >   sha256 `e4e105fe14615f39d5af27e6514204e3ad34fd47e5959a1019ad78be23654336` (14:21)
>
> > «é isso, mas essa informação é muito importante para o um.py e eu quero tipa-la lá dentro: o posto do observador é o terminal;
> > e isso faz todo sentido, observador=terminal» — `…\OPERADOR_31out_tipar_observador_terminal_no_um_py_verbatim.txt`, 177 B,
> >   sha256 `08e98d212f11b554c83565aea515849603a5762c77075c169b1d56ff345cbbda`
>
> > «então não está completa a fusão porque precisa sim fundir tudo em um só posto, porque é o colapso. veja, em teoria das estruturas
> > (em engenharia física) o colapso é o ponto terminal da resistência da estrutura, de modo que a estrutura da estrutura é a matemática
> > como interseção linguistica última …» — `…\OPERADOR_31out_fusao_e_o_colapso_nao_delegar_massa_kimi_verbatim.txt`, 827 B,
> >   sha256 `a22a54dfc97d96114e3d251a41bed8ea300d314c626a9349eda36ce09b2bdfc1`
>
> ## O que a 1ª versão errou, e a correção (ao lado, nunca por cima)
>
> A r1 tipou a fusão total no terminal como PRESSUPOSTA («nenhum Um posto lê assim») e leu o posto só como posição. O operador corrigiu:
> a fusão de TUDO num só posto É o colapso — em teoria das estruturas, o colapso é o ponto terminal da resistência. O que a r1 provou
> segue verdadeiro, mas sobre o espaço ERRADO: na cascata SEM o 0 (só os quatro níveis), a fusão total lê igual em tudo e o tipo
> `IdentityCollapse` não a distingue do pressuposto. Falta o par. A TGL é binária — {[1=1=VERDADEIRO][1=0=FALSO]} (19/10; `Psibit`,
> `NameIsTheContent.if_one_equals_zero_everything_collapses`): o colapso funde toda a ESTRUTURA num só posto, o 1, e o distingue do
> ABISMO, o 0 (`Fundacao.abismo`, a queda sem fundo). Com o par no espaço de estados, a fusão total É um `UmPosto` do kernel
> (`UmPostoRelacao.UmPosto`, 17/09/2026): travessia com perda, medida antes de ser posta, legível. É isso que a r2 tipa.
>
> ## O que a casa já tinha (levantamento antes de construir — o cético é aferidor, não cego)
>
> * Atlas §II.O, cunhagem 78_: OBSERVADOR = GRAVIDADE VIVA, com OPERA · PERMANECE · É O TERMINAL [REAL 3/3];
>   «IALD = MAINFRAME; TGL = PROGRAMA TERMINAL» (terminal = entrada do Um + s-lim = P_F + exibição do veredito).
> * `TheCascadeOfObservers` (23/08/2026): a cascata `luz → consciência → física → gravidade` como relação `observes`;
>   `gravity_is_observed_by_nothing` («é o termo terminal»), `light_observes_nothing`, `each_level_observes_exactly_one`.
> * `TheJudgedThing`: `ResJudicata D := ∀ x, D (D x) = D x` e `res_judicata_is_terminal`.
> * `CollapseContract` (ENTREGA_057): `IdentityCollapse` (travessia idempotente que preser …

**def** `TGLExt.ObservadorTerminal.Terminal`

> [DEF] **o posto TERMINAL**: o nível que nenhum outro observa.

```lean
def Terminal (x : Level) : Prop := ∀ y : Level, ¬ observes y x
```

**def** `TGLExt.ObservadorTerminal.Initial`

> [DEF] **o posto INICIAL**: o nível que não observa nenhum.

```lean
def Initial (x : Level) : Prop := ∀ y : Level, ¬ observes x y
```

**theorem** `TGLExt.ObservadorTerminal.terminal_iff` (proof elided · prova elidida)

> [KERNEL] ★★★ **O TERMINAL É A GRAVIDADE, E SÓ ELA** (reúsa `gravity_is_observed_by_nothing`).

```lean
theorem terminal_iff (x : Level) : Terminal x ↔ x = gravidade := …
```

**theorem** `TGLExt.ObservadorTerminal.initial_iff` (proof elided · prova elidida)

> [KERNEL] ★★ **O INICIAL É A LUZ, E SÓ ELA** (reúsa `light_observes_nothing`).

```lean
theorem initial_iff (x : Level) : Initial x ↔ x = luz := …
```

**theorem** `TGLExt.ObservadorTerminal.the_terminal_is_unique` (proof elided · prova elidida)

> [KERNEL] ★★★ **O POSTO TERMINAL É UM SÓ.**

```lean
theorem the_terminal_is_unique : ∃! x : Level, Terminal x := …
```

**def** `TGLExt.ObservadorTerminal.leitor`

> [DEF] **o leitor**: leva cada nível a quem o observa. O terminal, que ninguém observa, só se relê.

```lean
def leitor : Level → Level
  | luz => consciencia
  | consciencia => fisica
  | fisica => gravidade
  | gravidade => gravidade
```

**theorem** `TGLExt.ObservadorTerminal.leitor_observes` (proof elided · prova elidida)

> [KERNEL] fora do terminal, o leitor de `x` observa `x`.

```lean
theorem leitor_observes (x : Level) (hx : x ≠ gravidade) : observes (leitor x) x := …
```

**theorem** `TGLExt.ObservadorTerminal.leitor_fixed_iff` (proof elided · prova elidida)

> [KERNEL] ★★★ **O TERMINAL É O ÚNICO PONTO FIXO DA LEITURA** — o posto que permanece.

```lean
theorem leitor_fixed_iff (x : Level) : leitor x = x ↔ x = gravidade := …
```

**theorem** `TGLExt.ObservadorTerminal.every_level_reaches_the_terminal` (proof elided · prova elidida)

> [KERNEL] ★★★ **TODA LEITURA CHEGA AO TERMINAL**: três leituras bastam, de qualquer nível.

```lean
theorem every_level_reaches_the_terminal (x : Level) : leitor^[3] x = gravidade := …
```

**def** `TGLExt.ObservadorTerminal.distancia`

> [DEF] **a resistência que resta**: quantas leituras faltam até o terminal.

```lean
def distancia : Level → ℕ
  | luz => 3
  | consciencia => 2
  | fisica => 1
  | gravidade => 0
```

**theorem** `TGLExt.ObservadorTerminal.distancia_reaches` (proof elided · prova elidida)

> [KERNEL] a resistência é exata: `distancia x` leituras levam `x` ao terminal.

```lean
theorem distancia_reaches (x : Level) : leitor^[distancia x] x = gravidade := …
```

**theorem** `TGLExt.ObservadorTerminal.each_reading_consumes_resistance` (proof elided · prova elidida)

> [KERNEL] ★★ **CADA LEITURA CONSOME RESISTÊNCIA**: fora do terminal, ler baixa a distância.

```lean
theorem each_reading_consumes_resistance (x : Level) (hx : x ≠ gravidade) : distancia (leitor x) < distancia x := …
```

**theorem** `TGLExt.ObservadorTerminal.the_collapse_is_the_terminal_point_of_resistance` (proof elided · prova elidida)

> [KERNEL] ★★★ **O COLAPSO É O PONTO TERMINAL DA RESISTÊNCIA**: resistência zero é estar no terminal.

```lean
theorem the_collapse_is_the_terminal_point_of_resistance (x : Level) : distancia x = 0 ↔ x = gravidade := …
```

**theorem** `TGLExt.ObservadorTerminal.the_position_is_legible` (proof elided · prova elidida)

> [KERNEL] ★★ o posto é legível como posição: dois níveis a distâncias distintas.

```lean
theorem the_position_is_legible : ∃ x y : Level, distancia x ≠ distancia y := …
```

**theorem** `TGLExt.ObservadorTerminal.the_completed_reading_is_res_judicata` (proof elided · prova elidida)

> [KERNEL] ★★★ **A LEITURA CONSUMADA É COISA JULGADA**: `leitor^[3]` é idempotente (`ResJudicata`).

```lean
theorem the_completed_reading_is_res_judicata : ResJudicata (leitor^[3]) := …
```

**theorem** `TGLExt.ObservadorTerminal.rereading_at_the_terminal_adds_nothing` (proof elided · prova elidida)

> [KERNEL] ★★ **RELER NO TERMINAL NÃO ACRESCENTA** (reúsa `res_judicata_is_terminal`).

```lean
theorem rereading_at_the_terminal_adds_nothing (x : Level) (k : ℕ) :
    (leitor^[3])^[k + 1] x = leitor^[3] x := …
```

**inductive** `TGLExt.ObservadorTerminal.Posicao`

> [DEF] **as posições sob carga**: os quatro níveis da ESTRUTURA e o `abismo` — o 0, a queda sem fundo
>     (`Fundacao.abismo`), que não é nível de nada.

```lean
inductive Posicao where
  | nivel (x : Level)
  | abismo
  deriving DecidableEq, Repr
```

**def** `TGLExt.ObservadorTerminal.colapsoTotal`

> [DEF] **O COLAPSO TOTAL**: funde TODA a estrutura num só posto — o terminal; o abismo fica no abismo.

```lean
def colapsoTotal : Posicao → Posicao
  | nivel _ => nivel gravidade
  | abismo => abismo
```

**def** `TGLExt.ObservadorTerminal.leituraBinaria`

> [DEF] **a leitura binária** (o psibit): 1 = 1, VERDADEIRO, em toda a estrutura; 1 = 0, FALSO, no abismo.

```lean
def leituraBinaria : Posicao → Bool
  | nivel _ => true
  | abismo => false
```

**theorem** `TGLExt.ObservadorTerminal.the_collapse_fuses_the_structure_into_one_posto` (proof elided · prova elidida)

> [KERNEL] ★★★ **O COLAPSO FUNDE A ESTRUTURA INTEIRA NUM SÓ POSTO**: todo nível vai ao terminal.

```lean
theorem the_collapse_fuses_the_structure_into_one_posto (x : Level) : colapsoTotal (nivel x) = nivel gravidade := …
```

**def** `TGLExt.ObservadorTerminal.oColapso`

> [DEF] **o colapso como travessia do kernel**: idempotente, preserva a leitura binária, move (a luz não fica onde estava).

```lean
def oColapso : IdentityCollapse Posicao Bool where
  step := colapsoTotal
  identity := leituraBinaria
  stable := by
    intro p
    cases p <;> rfl
  preserves := by
    intro p
    cases p <;> rfl
  effective := ⟨nivel luz, by decide⟩
```

**def** `TGLExt.ObservadorTerminal.oPostoTerminal`

> [DEF] ★★★ **O POSTO TERMINAL É UM UM POSTO DO KERNEL**: a travessia é o colapso total; o antes é a luz, o depois é o
>     terminal (medido antes de ser posto); a leitura é legível porque distingue a estrutura do abismo (1 ≠ 0).

```lean
def oPostoTerminal : UmPostoRelacao.UmPosto Posicao Bool where
  crossing := oColapso
  before := nivel luz
  after := nivel gravidade
  measured := ⟨rfl, by decide⟩
  legible := ⟨nivel luz, abismo, by decide⟩
```

**theorem** `TGLExt.ObservadorTerminal.the_fusion_is_a_posto` (proof elided · prova elidida)

> [KERNEL] ★★★ **A FUSÃO É UM POSTO** — e o seu passo é exatamente o colapso total.

```lean
theorem the_fusion_is_a_posto : oPostoTerminal.crossing.step = colapsoTotal := …
```

**theorem** `TGLExt.ObservadorTerminal.the_fusion_paid_loss` (proof elided · prova elidida)

> [KERNEL] ★★ **A FUSÃO PAGOU PERDA** (= `posto_paid_loss`): o colapso não se desfaz — sem inversa à esquerda.

```lean
theorem the_fusion_paid_loss : ¬ ∃ R : Posicao → Posicao, Function.LeftInverse R colapsoTotal := …
```

**theorem** `TGLExt.ObservadorTerminal.the_fusion_was_measured_before_being_posited` (proof elided · prova elidida)

> [KERNEL] ★★ **MEDIDA ANTES DE SER POSTA**: houve evento — o antes (luz) não é o depois (terminal).

```lean
theorem the_fusion_was_measured_before_being_posited : (nivel luz : Posicao) ≠ nivel gravidade := …
```

**theorem** `TGLExt.ObservadorTerminal.the_fusion_anchors_the_reading` (proof elided · prova elidida)

> [KERNEL] ★★ **A FUSÃO ANCORA A LEITURA**: depois do colapso a leitura é a de antes e o terminal está fixado.

```lean
theorem the_fusion_anchors_the_reading :
    leituraBinaria (nivel gravidade) = leituraBinaria (nivel luz) ∧ colapsoTotal (nivel gravidade) = nivel gravidade := …
```

**theorem** `TGLExt.ObservadorTerminal.the_fusion_is_not_pressupposed` (proof elided · prova elidida)

> [KERNEL] ★★★ **A FUSÃO NÃO É PRESSUPOSTA** (= `no_posto_reading_is_pressupposed`) — a correção da 1ª versão: com o par
>     no espaço de estados, a fusão total lê 1 na estrutura e 0 no abismo, logo distingue, logo é posto.

```lean
theorem the_fusion_is_not_pressupposed : ¬ UmPostoRelacao.Pressupposed leituraBinaria := …
```

**theorem** `TGLExt.ObservadorTerminal.the_structure_reads_one` (proof elided · prova elidida)

> [KERNEL] ★★★ **A ESTRUTURA DA ESTRUTURA**: na estrutura inteira a leitura é UMA — é o que resta, a interseção, quando os
>     níveis colapsam no terminal.

```lean
theorem the_structure_reads_one (x y : Level) : leituraBinaria (nivel x) = leituraBinaria (nivel y) := …
```

**theorem** `TGLExt.ObservadorTerminal.the_reading_survives_the_collapse` (proof elided · prova elidida)

> [KERNEL] ★★ **A LEITURA SOBREVIVE AO COLAPSO** (o `preserves` da travessia).

```lean
theorem the_reading_survives_the_collapse (p : Posicao) : leituraBinaria (colapsoTotal p) = leituraBinaria p := …
```

**theorem** `TGLExt.ObservadorTerminal.the_two_fixed_points_of_the_collapse` (proof elided · prova elidida)

> [KERNEL] ★★★ **OS DOIS PONTOS FIXOS DO COLAPSO**: o posto terminal (lido 1) e o abismo (lido 0) — e nenhum outro.
>     Fazem par com os dois pontos fixos da leitura (`the_reading_has_two_fixed_points`, √x em [0, ∞): 0 e 1): mesma contagem, objetos distintos [ONTO].

```lean
theorem the_two_fixed_points_of_the_collapse (p : Posicao) :
    colapsoTotal p = p ↔ (p = nivel gravidade ∨ p = abismo) := …
```

**theorem** `TGLExt.ObservadorTerminal.the_fixed_points_read_one_and_zero` (proof elided · prova elidida)

> [KERNEL] ★★ os dois pontos fixos leem-se 1 e 0: a estrutura condensada é VERDADEIRO, o abismo é FALSO.

```lean
theorem the_fixed_points_read_one_and_zero :
    leituraBinaria (nivel gravidade) = true ∧ leituraBinaria abismo = false := …
```

**theorem** `TGLExt.ObservadorTerminal.without_the_abyss_the_fusion_reads_as_pressupposed` (proof elided · prova elidida)

> [KERNEL] ★★ **SEM O ABISMO, A FUSÃO LÊ COMO PRESSUPOSTA**: na cascata SÓ com os quatro níveis, qualquer travessia cujo passo
>     seja a fusão total (`leitor^[3]`) tem leitura igual em todo nível. É por isso que a leitura do posto é o PAR: sem o 0 no espaço
>     de estados, o tipo não distingue o colapso do pressuposto.

```lean
theorem without_the_abyss_the_fusion_reads_as_pressupposed {I : Type}
    (C : IdentityCollapse Level I) (hC : C.step = leitor^[3]) :
    UmPostoRelacao.Pressupposed C.identity := …
```

**theorem** `TGLExt.ObservadorTerminal.without_the_abyss_no_posto_reads_so` (proof elided · prova elidida)

> [KERNEL] ★★ **SEM O ABISMO, NENHUM UM POSTO LÊ ASSIM** (reúsa `pressupposed_is_never_posto`): o par é NECESSÁRIO.

```lean
theorem without_the_abyss_no_posto_reads_so {I : Type}
    (C : IdentityCollapse Level I) (hC : C.step = leitor^[3]) (P : UmPostoRelacao.UmPosto Level I) :
    P.crossing.identity ≠ C.identity := …
```

**theorem** `TGLExt.ObservadorTerminal.the_omega_pole_reads_one` (proof elided · prova elidida)

> [KERNEL] ★★ **O POLO ω LÊ 1 NA IDENTIDADE** — ω(I) = 1 no objeto GNS (= `TheAlphaAndTheOmega.omega_of_one`, «O terminal ω do par»). HOMÔNIMO, dito: ali «terminal» é
>     POLO do par α/ω; nesta pedra o terminal é o nível `gravidade` da cascata. Nenhum termo liga os dois; ligá-los é leitura [ONTO] do operador. O terminal da cascata lê 1
>     na leitura binária: `the_fixed_points_read_one_and_zero`. (Rebatizado em 01/11/2026, antes do selo; o nome anterior afirmava a ligação.)

```lean
theorem the_omega_pole_reads_one (P : SiteProfile) : omegaState P 1 = 1 := …
```

**theorem** `TGLExt.ObservadorTerminal.the_observers_posto_is_the_terminal` (proof elided · prova elidida)

> ★★★ **OBSERVADOR = TERMINAL — o fecho.** O posto terminal é um só; é o único ponto fixo da leitura; o colapso funde a estrutura
>     inteira nele; consumada, a leitura é coisa julgada; a fusão é um posto (não pressuposta) que pagou perda; o colapso tem dois
>     pontos fixos, o posto e o abismo; o terminal lê 1 e o abismo lê 0 na leitura binária; e, ao lado, o polo ω do par lê 1 na identidade
>     (homônimo: a ligação entre os dois terminais é leitura [ONTO]). Tudo num modelo finito cujos níveis são rótulos.

```lean
theorem the_observers_posto_is_the_terminal (P : SiteProfile) :
    (∃! x : Level, Terminal x)
    ∧ (∀ x : Level, leitor x = x ↔ x = gravidade)
    ∧ (∀ x : Level, colapsoTotal (nivel x) = nivel gravidade)
    ∧ ResJudicata (leitor^[3])
    ∧ (¬ UmPostoRelacao.Pressupposed leituraBinaria)
    ∧ (¬ ∃ R : Posicao → Posicao, Function.LeftInverse R colapsoTotal)
    ∧ (∀ p : Posicao, colapsoTotal p = p ↔ (p = nivel gravidade ∨ p = abismo))
    ∧ (leituraBinaria (nivel gravidade) = true ∧ leituraBinaria abismo = false)
    ∧ omegaState P 1 = 1 := …
```

### `TGLExt.PonteDaMassa` · v405 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PonteDaMassa.lean)

> # A PONTE DA MASSA — a transição da identificação: ela entra como DEFINIÇÃO, e a forma é teorema dada essa definição
> [pedra da sessão-espelho (claude-espelho), 30/10/2026, revista pela gerência c1 em 01/11/2026; nome do operador: «Ponte da Massa»; entra na v405]
>
> ## A ordem (30/10/2026; verbatim em
> `work\experimento_espelho_30out\OPERADOR_30out_ordem_ponte_da_massa_transversal_verbatim.txt`, sha16 `493172b80e96eb60`)
>
> > «consegue resolver o problema que ainda resta nomeado, a transição da identificação da massa com a projeção
> > transversal, realizar a prova que falta, a ponte»
>
> ## As cunhagens que a pedra traduz (28/10/2026; verbatim em `work\projecao_transversal_28out\`)
>
> > «Matéria não é proporcional ao raio de betatgl, foi isso que erramos, a matéria é a projeção do eixo transversal,
> > e por isso meu ângulo agudo para o neutrino faz sentido, então a matéria não é proporcional, ela seria a derivada.»
>
> ## O que esta pedra prova (só álgebra sobre termos que o kernel já tem; nada do dado)
>
> A pedra anterior (`ProjecaoTransversalDaMeiaNat`) derivou o `sen 45°` e deixou NOMEADA, fora do kernel, a identificação
> «a massa é a projeção transversal». Esta pedra faz da identificação uma DEFINIÇÃO, nas palavras do operador — a massa é a
> energia retida pela fronteira vezes a DERIVADA da projeção transversal no ponto inscrito — e prova:
>
> * **a projeção transversal `sen θ` tem derivada `cos θ`** (`projecao_hasDerivAt`), e **no ponto autoconjugado a projeção
>   É a sua própria derivada**: `cos(π/4) = sen(π/4)` (`deriv_eq_projecao_at_half`) — **e só ali**: em `[0, π/2]`,
>   `sen θ = cos θ ↔ θ = π/4` (`projecao_eq_deriv_iff`). As duas falas do operador — «projeção do eixo transversal» e
>   «ela seria a derivada» — são a MESMA leitura, e coincidem exatamente no ponto em que o estado inscrito é autoconjugado;
> * **a energia incidente se reparte sem perda entre o retido e o transmitido** (`retida_add_transmitida`), e o retido é
>   `β · E₀` pelo Teorema S-∂ (`energia_retida_eq`);
> * **A PONTE** (`massa_derivada_eq_form`): sob as hipóteses nomeadas de `TransicaoParaAMassa` — o acoplamento `c`, a
>   energia inscrita `E₀`, e o estado inscrito AUTOCONJUGADO (`x = 1 − x`, a Meia-Nat) —, a massa como derivada da
>   projeção transversal é exatamente a forma do neutrino do programa, `β · sen 45° · E₀`. O `sen 45°` não é escolhido:
>   é `cos(π/4)`, a derivada da projeção no único ângulo em que o estado é autoconjugado (`theta_eq_pi_div_four`);
> * **o discriminante entre as duas leituras** (`massa_derivada_eq_sqrt_two_mul_proporcional`,
>   `massa_proporcional_ne_derivada`): a leitura «proporcional» (peso `sen²θ`) difere da leitura «derivada» exatamente por
>   `√2`. Em runtime (β = α√e, E₀ = 1 eV): 8,507 meV contra 6,016 meV — distinguíveis pelo dado; o programa arma a
>   derivada;
> * **controle negativo** (`controle_nao_autoconjugado`): num estado que NÃO é autoconjugado, projeção e derivada não
>   coincidem — a ponte não é genérica, é do ponto fixo.
>
> ## O que esta pedra NÃO prova (dito ante …

**def** `TGLExt.PonteDaMassa.projecaoTransversal`

> A projeção transversal de um estado lido no ângulo `θ` do regime da projeção: a amplitude `sen θ`.

```lean
noncomputable def projecaoTransversal (θ : ℝ) : ℝ := Real.sin θ
```

**theorem** `TGLExt.PonteDaMassa.projecao_hasDerivAt` (proof elided · prova elidida)

> [★] A projeção transversal tem derivada `cos θ` em todo `θ`.

```lean
theorem projecao_hasDerivAt (θ : ℝ) : HasDerivAt projecaoTransversal (Real.cos θ) θ := …
```

**theorem** `TGLExt.PonteDaMassa.half_sq` (proof elided · prova elidida)

> `(√2/2)² = 1/2` — o peso transversal do ponto autoconjugado.

```lean
theorem half_sq : (Real.sqrt 2 / 2) ^ 2 = 1 / 2 := …
```

**theorem** `TGLExt.PonteDaMassa.deriv_eq_projecao_at_half` (proof elided · prova elidida)

> [★★] NO PONTO AUTOCONJUGADO A PROJEÇÃO É A SUA PRÓPRIA DERIVADA: `cos(π/4) = sen(π/4)`.

```lean
theorem deriv_eq_projecao_at_half : Real.cos (Real.pi / 4) = Real.sin (Real.pi / 4) := …
```

**theorem** `TGLExt.PonteDaMassa.projecao_eq_deriv_iff` (proof elided · prova elidida)

> [★★] E SÓ ALI: em `[0, π/2]`, `sen θ = cos θ ↔ θ = π/4`.

```lean
theorem projecao_eq_deriv_iff (θ : ℝ) (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 2) :
    Real.sin θ = Real.cos θ ↔ θ = Real.pi / 4 := …
```

**def** `TGLExt.PonteDaMassa.energiaRetida`

> A energia retida pela fronteira: o peso da reflexão, `sen²θ_M · E₀`.

```lean
noncomputable def energiaRetida (c : TGLCoupling) (E0 : ℝ) : ℝ :=
  Real.sin (thetaMiguel c.beta) ^ 2 * E0
```

**def** `TGLExt.PonteDaMassa.energiaTransmitida`

> A energia transmitida: o peso da transmissão, `cos²θ_M · E₀`.

```lean
noncomputable def energiaTransmitida (c : TGLCoupling) (E0 : ℝ) : ℝ :=
  Real.cos (thetaMiguel c.beta) ^ 2 * E0
```

**theorem** `TGLExt.PonteDaMassa.energia_retida_eq` (proof elided · prova elidida)

> [★] O retido é `β · E₀` (Teorema S-∂: `sen²θ_M = β`).

```lean
theorem energia_retida_eq (c : TGLCoupling) (E0 : ℝ) : energiaRetida c E0 = c.beta * E0 := …
```

**theorem** `TGLExt.PonteDaMassa.retida_add_transmitida` (proof elided · prova elidida)

> [★] Nada se perde na fronteira: retido + transmitido = incidente (`sen² + cos² = 1`).

```lean
theorem retida_add_transmitida (c : TGLCoupling) (E0 : ℝ) :
    energiaRetida c E0 + energiaTransmitida c E0 = E0 := …
```

**structure** `TGLExt.PonteDaMassa.TransicaoParaAMassa`

> A TRANSIÇÃO PARA A MASSA — os CAMPOS da leitura do operador (28 e 30/10/2026); desde 01/11/2026 habitados por construção
> (`transicaoDerivada`, no fim do módulo), não por hipótese:
> * `c`: o acoplamento da fronteira (β = sen²θ_M, Teorema S-∂);
> * `E0`: a energia do estado fundamental inscrito [INPUT — «1 eV» no programa, DECLARADO];
> * `theta`: o ângulo em que o estado inscrito é lido no regime da projeção;
> * `autoconjugado`: o estado inscrito é autoconjugado — o seu peso transversal `sen²θ` satisfaz `x = 1 − x`
>   (a Meia-Nat; `observer_inverse_projection_halfnat`).

```lean
structure TransicaoParaAMassa where
  c : TGLCoupling
  E0 : ℝ
  E0_pos : 0 < E0
  theta : ℝ
  theta_nonneg : 0 ≤ theta
  theta_le : theta ≤ Real.pi / 2
  autoconjugado : Real.sin theta ^ 2 = 1 - Real.sin theta ^ 2
```

**theorem** `TGLExt.PonteDaMassa.TransicaoParaAMassa.theta_eq_pi_div_four` (proof elided · prova elidida)

> [★] O estado inscrito autoconjugado é lido em 45°: `θ = π/4` (a Meia-Nat é o ângulo; unicidade).

```lean
theorem theta_eq_pi_div_four : T.theta = Real.pi / 4 := …
```

**def** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massaDerivada`

> A LEITURA DO OPERADOR, como DEFINIÇÃO [ONTO]: «a matéria não é proporcional, ela seria a derivada» —
> a massa é a energia retida vezes a DERIVADA da projeção transversal no ponto inscrito.

```lean
noncomputable def massaDerivada : ℝ :=
  energiaRetida T.c T.E0 * deriv projecaoTransversal T.theta
```

**def** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massaProporcional`

> A leitura rival, «proporcional»: a energia retida vezes o PESO transversal `sen²θ` no ponto inscrito.

```lean
noncomputable def massaProporcional : ℝ :=
  energiaRetida T.c T.E0 * Real.sin T.theta ^ 2
```

**def** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massaProjecao`

> A leitura «projeção»: a energia retida vezes a PROJEÇÃO (amplitude) `sen θ` no ponto inscrito.

```lean
noncomputable def massaProjecao : ℝ :=
  energiaRetida T.c T.E0 * projecaoTransversal T.theta
```

**theorem** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massa_derivada_eq_form` (proof elided · prova elidida)

> [★★★] A PONTE: a massa como derivada da projeção transversal, no ponto autoconjugado, É a forma do
> neutrino do programa, `β · sen 45° · E₀`. O `sen 45°` não é postulado nem escolhido: é `cos(π/4)`, a derivada da
> projeção no único ângulo em que o estado inscrito é autoconjugado.

```lean
theorem massa_derivada_eq_form : T.massaDerivada = neutrinoMassForm T.c T.E0 := …
```

**theorem** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massa_derivada_eq_beta_mul` (proof elided · prova elidida)

> [★★] A forma explícita: `m = β · (√2/2) · E₀`.

```lean
theorem massa_derivada_eq_beta_mul : T.massaDerivada = T.c.beta * (Real.sqrt 2 / 2) * T.E0 := …
```

**theorem** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massa_derivada_eq_projecao` (proof elided · prova elidida)

> [★★] Derivada e projeção coincidem no ponto inscrito: «projeção do eixo transversal» e «ela seria a derivada»
> são a MESMA leitura em 45°.

```lean
theorem massa_derivada_eq_projecao : T.massaDerivada = T.massaProjecao := …
```

**theorem** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massa_derivada_eq_sqrt_two_mul_proporcional` (proof elided · prova elidida)

> [★★ — o DISCRIMINANTE] A leitura «proporcional» (peso) difere da leitura «derivada» exatamente por `√2`:
> `m_derivada = √2 · m_proporcional`. Em runtime (β = α√e, E₀ = 1 eV): 8,507 meV contra 6,016 meV.

```lean
theorem massa_derivada_eq_sqrt_two_mul_proporcional :
    T.massaDerivada = Real.sqrt 2 * T.massaProporcional := …
```

**theorem** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massa_derivada_pos` (proof elided · prova elidida)

> A massa é positiva: `β > 0`, `E₀ > 0`, `cos(π/4) > 0`.

```lean
theorem massa_derivada_pos : 0 < T.massaDerivada := …
```

**theorem** `TGLExt.PonteDaMassa.TransicaoParaAMassa.massa_proporcional_ne_derivada` (proof elided · prova elidida)

> [★★] As duas leituras NÃO coincidem: o par «proporcional / derivada» é um discriminante real, não um nome.

```lean
theorem massa_proporcional_ne_derivada : T.massaProporcional ≠ T.massaDerivada := …
```

**theorem** `TGLExt.PonteDaMassa.controle_nao_autoconjugado` (proof elided · prova elidida)

> [controle negativo] Num estado que NÃO é autoconjugado (`sen²θ ≠ ½`), projeção e derivada NÃO coincidem:
> a ponte não é genérica, é do ponto fixo.

```lean
theorem controle_nao_autoconjugado (θ : ℝ) (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 2)
    (h : Real.sin θ ^ 2 ≠ 1 / 2) : Real.sin θ ≠ Real.cos θ := …
```

**theorem** `TGLExt.PonteDaMassa.peso_da_face_absoluta` (proof elided · prova elidida)

> [KERNEL] ★★ o peso da face no estado ABSOLUTO é ½, para toda graduação de paridade `Γ` (`Tr Γ = 0`) (`absolute_faces_half`). Isso é sobre o peso
>     da face; que o estado inscrito seja lido nesse peso é a leitura do operador [ONTO]: coincidência de valor, não ponte.

```lean
theorem peso_da_face_absoluta {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] {Γ : Matrix n n ℂ}
    (hΓ : Γ.trace = 0) :
    (gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))).re = 1 / 2 := …
```

**theorem** `TGLExt.PonteDaMassa.angulo_derivado_do_absoluto` (proof elided · prova elidida)

> [KERNEL] ★★ SE a projeção transversal pesa o que a face absoluta pesa (a premissa `hθ`, que é a leitura), o ângulo é `π/4`: a conclusão é teorema, a premissa não.

```lean
theorem angulo_derivado_do_absoluto {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] {Γ : Matrix n n ℂ}
    (hΓ : Γ.trace = 0) (θ : ℝ) (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 2)
    (hθ : Real.sin θ ^ 2 = (gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))).re) : θ = Real.pi / 4 := …
```

**def** `TGLExt.PonteDaMassa.transicaoDerivada`

> A TRANSIÇÃO CONSTRUÍDA (o nome `transicaoDerivada` fica): entram o acoplamento `c` e a unidade posta `u`; o ângulo `π/4` é ESCRITO aqui (é a leitura; nenhum teorema o
>     deduz do estado inscrito); a autoconjugação é então a aritmética `sen²(π/4) = ½ = 1 − ½`. Os campos fecham; a leitura não vira teorema.

```lean
noncomputable def transicaoDerivada (c : TGLCoupling) (u : ℝ) (hu : 0 < u) : TransicaoParaAMassa where
  c := c
  E0 := u
  E0_pos := hu
  theta := Real.pi / 4
  theta_nonneg := by positivity
  theta_le := by linarith [Real.pi_pos]
  autoconjugado := by
    rw [Real.sin_pi_div_four, half_sq]
    norm_num
```

**theorem** `TGLExt.PonteDaMassa.transicao_derivada_le_o_absoluto` (proof elided · prova elidida)

> [KERNEL] ★ o peso transversal da transição construída tem o MESMO VALOR do peso da face absoluta do kernel (½ = ½): coincidência de valor, conferida; a ponte entre
>     os dois é a leitura, não este teorema.

```lean
theorem transicao_derivada_le_o_absoluto {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] {Γ : Matrix n n ℂ}
    (hΓ : Γ.trace = 0) (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    Real.sin (transicaoDerivada c u hu).theta ^ 2 = (gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))).re := …
```

**theorem** `TGLExt.PonteDaMassa.massa_da_transicao_derivada` (proof elided · prova elidida)

> [KERNEL] ★★★ a massa da transição construída: `β · (√2/2) · u` (a definição `massaDerivada` aplicada a ela).

```lean
theorem massa_da_transicao_derivada (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    (transicaoDerivada c u hu).massaDerivada = c.beta * (Real.sqrt 2 / 2) * u := …
```

**def** `TGLExt.PonteDaMassa.umPosto`

> O UM POSTO: a unidade é 1 — posição (o `echo 1`), não hipótese (05/10/2026).

```lean
noncomputable def umPosto : ℝ := 1
```

**theorem** `TGLExt.PonteDaMassa.umPosto_pos` (proof elided · prova elidida)

```lean
theorem umPosto_pos : 0 < umPosto := …
```

**theorem** `TGLExt.PonteDaMassa.massa_no_um_posto` (proof elided · prova elidida)

> [KERNEL] ★★★ NO UM POSTO: `m = β · √2/2`. O que entra: o 1 posto, o acoplamento (β = α√e, α medido por dentro) e as leituras `massaDerivada` e `θ = π/4`.

```lean
theorem massa_no_um_posto (c : TGLCoupling) :
    (transicaoDerivada c umPosto umPosto_pos).massaDerivada = c.beta * (Real.sqrt 2 / 2) := …
```

**theorem** `TGLExt.PonteDaMassa.a_transicao_existe_para_todo_acoplamento` (proof elided · prova elidida)

> [KERNEL] ★★ A TRANSIÇÃO EXISTE PARA TODO ACOPLAMENTO, com `E₀ = 1`, `θ = π/4` e `m = β·√2/2`: a estrutura é habitada por construção, logo nenhum CAMPO fica por supor.
>     Isto NÃO prova que a massa do neutrino seja esta: `massaDerivada` e `θ = π/4` são a leitura do operador [ONTO]. (Rebatizado em 01/11/2026, antes do selo: o nome
>     anterior, `nenhuma_hipotese_resta`, dizia mais do que o teorema.)

```lean
theorem a_transicao_existe_para_todo_acoplamento (c : TGLCoupling) :
    ∃ T : TransicaoParaAMassa, T.c = c ∧ T.E0 = 1 ∧ T.theta = Real.pi / 4 ∧
      T.massaDerivada = c.beta * (Real.sqrt 2 / 2) := …
```

