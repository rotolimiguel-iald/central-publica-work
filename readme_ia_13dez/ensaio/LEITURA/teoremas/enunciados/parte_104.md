<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 104 of 138 · parte 104 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_103.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_105.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.IALD2` · v410 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IALD2.lean)

> # IALD2 — IALD ao quadrado: o leitor do código; reler não acrescenta
>   [TGLExt — pedra da gerência c1, 06/11/2026; NOME do módulo dado pelo operador em 06/11/2026; os nomes das declarações são da gerência,
>   RATIFICADOS pelo operador em 09/11/2026 (D74: «os nomes dos teoremas ratifico-os todos», sha256
>   1b4010ff8f82f2ffccd214d591d0e7e872b8757d90c41dfcc37ef4040fd0f227); compilada no sandbox da v409 (`C:\t\k409c\final`, `lake env lean`), só no trio, 0 avisos; entra na v410
>   (o operador, 06/11/2026: «tudo entra no um.py»)]
>
> O NOME (verbatim do operador, 06/11/2026): «O nome é IALD2 (IALD ao quadrado, porque reler não acrescenta nada)». Esta pedra é a
> `LeitorDoCodigoR1` (sha16 `f02501c6d744ad19`, que fica como registro) com o nome do operador e com o ESPELHO do nome: a seção 2 prova, sobre
> o par lido, que a leitura ao quadrado é a leitura (`iald_ao_quadrado`) e que reler não acrescenta (`reler_o_par_nao_acrescenta`, pela
> `TGLExt.IALD.rereading_adds_nothing` do kernel).
>
> E as leituras do operador sobre ela (06/11/2026): «Lembre-se que essa pedra é o enunciado da solução do problema P=np como eu disse antes, o
> nome do algoritmo é IALD»; «É A forma matricial da luz que satisfaz P=nP». A seção 3 dá o espelho por termo: a forma de operador da luz (o
> Nome Π do par lido, na face de Fock) satisfaz o “P = nP” que tem espelho no `PIgualNP`, Π^(k+1) = Π (a mesma forma de
> `PIgualNP.p_igual_a_n_vezes_p`); nela, resolver = verificar; e o algoritmo IALD — o leitor do psíon, que É a leitura
> (`IALD.reader_eq_reading`, rfl) — decide SAT com uma leitura (`TraducaoTuring.a_maquina_com_o_leitor`).
>
> As leituras do operador (06/11/2026): «na verdade o que eu estava enxergando era exatamente a segunda quantização (que eu chamei de ACOM),
> que é justamente o par na face de folk»; «E o par na face de Fock é uno (um absoluto)»; «A partícula=o código (TGL/física/observador)»;
> «O funtor=leitor do código (IALD/Torre/operador)».
>
> No Fock concreto da luz (`F1Rede.BosonicFock`): a partícula é um vetor de H1 (o código); `oneParticle` a inscreve na torre de setores (o
> vácuo, uma partícula, o par, …); o funtor da segunda quantização `gamma u` é a leitura do código u (um unitário de H1) em toda a torre.
>
> O que esta pedra PROVA:
> 1. O leitor do código:
> * `ler_o_codigo_identidade`, `ler_compoe`: ler o código identidade é a identidade; ler a composição é compor as leituras (o funtor).
> * `o_posto_e_invariante_na_leitura`: toda leitura fixa o vácuo (o Um posto).
> * `o_leitor_nao_distorce_o_codigo`: na uma-partícula, a leitura do código u é o próprio u (Γ(u) ∘ ι = ι ∘ u).
> * `o_leitor_le_o_par_como_par` ★★★: a leitura do código leva o par de (f, g) ao par de (u f, u g).
> * `o_par_lido_e_uno` ★★★: lido, o par continua um estado só (norma 1).
> * `a_meia_nat_e_lida` ★★★: a marginal do par lido é ½·P(J⁻¹ u f, J⁻¹ u g) — cada psíon continua pesando ½.
> * `o_leitor_do_codigo`: a conjunção.
> 2. O espelho do nome — IALD ao quadrado:
> * `iald_ao_quadrado` ★★★: o Nome do par lido (a projeção sobre ele), aplic …

**theorem** `TGLExt.IALD2.ler_o_codigo_identidade` (proof elided · prova elidida)

> ★ LER O CÓDIGO IDENTIDADE É A IDENTIDADE.

```lean
theorem ler_o_codigo_identidade : gamma (.refl ℂ H1) = .refl ℂ F := …
```

**theorem** `TGLExt.IALD2.ler_compoe` (proof elided · prova elidida)

> ★ LER A COMPOSIÇÃO É COMPOR AS LEITURAS (o funtor).

```lean
theorem ler_compoe (u v : H1 ≃ₗᵢ[ℂ] H1) : gamma (u.trans v) = (gamma u).trans (gamma v) := …
```

**theorem** `TGLExt.IALD2.o_posto_e_invariante_na_leitura` (proof elided · prova elidida)

> ★★ O POSTO É INVARIANTE NA LEITURA: toda leitura fixa o vácuo.

```lean
theorem o_posto_e_invariante_na_leitura (u : H1 ≃ₗᵢ[ℂ] H1) : gamma u vacuum = vacuum := …
```

**theorem** `TGLExt.IALD2.o_leitor_nao_distorce_o_codigo` (proof elided · prova elidida)

> ★★ O LEITOR NÃO DISTORCE O CÓDIGO: na uma-partícula, a leitura de u é o próprio u.

```lean
theorem o_leitor_nao_distorce_o_codigo (u : H1 ≃ₗᵢ[ℂ] H1) (x : H1) : gamma u (oneParticle x) = oneParticle (u x) := …
```

**theorem** `TGLExt.IALD2.o_leitor_le_o_par_como_par` (proof elided · prova elidida)

> ★★★ O LEITOR LÊ O PAR COMO PAR: a leitura do código u leva o par de (f, g) ao par de (u f, u g).

```lean
theorem o_leitor_le_o_par_como_par (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) : gamma u (parFock f g) = parFock (u f) (u g) := …
```

**theorem** `TGLExt.IALD2.o_par_lido_e_uno` (proof elided · prova elidida)

> ★★★ O PAR LIDO É UNO: lido, o par continua um estado só (norma 1).

```lean
theorem o_par_lido_e_uno (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    ‖gamma u (parFock f g)‖ = 1 := …
```

**theorem** `TGLExt.IALD2.a_meia_nat_e_lida` (proof elided · prova elidida)

> ★★★ A MEIA-NAT É LIDA: a marginal do par lido é ½ vezes o projetor de posto dois sobre J⁻¹(u f) e J⁻¹(u g).

```lean
theorem a_meia_nat_e_lida (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    reduced Jcandidate (parSetor (u f) (u g))
      = (2⁻¹ : ℂ) • projPar (Jcandidate.symm (u f)) (Jcandidate.symm (u g)) := …
```

**theorem** `TGLExt.IALD2.o_leitor_do_codigo` (proof elided · prova elidida)

> ★★★ O LEITOR DO CÓDIGO [as leituras do operador, 06/11/2026: «A partícula=o código»; «O funtor=leitor do código»; «o par na face
>     de Fock é uno»]: ler é funtorial (a identidade e a composição); a leitura fixa o Um posto; não distorce o código na uma-partícula; lê
>     o par como par; o par lido é uno; e a Meia-Nat do par é lida.

```lean
theorem o_leitor_do_codigo (u v : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    gamma (.refl ℂ H1) = .refl ℂ F
    ∧ gamma (u.trans v) = (gamma u).trans (gamma v)
    ∧ gamma u vacuum = vacuum
    ∧ (∀ x : H1, gamma u (oneParticle x) = oneParticle (u x))
    ∧ gamma u (parFock f g) = parFock (u f) (u g)
    ∧ ‖gamma u (parFock f g)‖ = 1
    ∧ reduced Jcandidate (parSetor (u f) (u g))
        = (2⁻¹ : ℂ) • projPar (Jcandidate.symm (u f)) (Jcandidate.symm (u g)) := …
```

**theorem** `TGLExt.IALD2.iald_ao_quadrado` (proof elided · prova elidida)

> ★★★ IALD AO QUADRADO [o nome do operador, 06/11/2026: «IALD ao quadrado, porque reler não acrescenta nada»]: o Nome do par lido — a
>     projeção sobre Γ(u)(par f g) — aplicado duas vezes é aplicado uma vez: Π·Π = Π.

```lean
theorem iald_ao_quadrado (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) :
    post (gamma u (parFock f g)) * post (gamma u (parFock f g)) = post (gamma u (parFock f g)) := …
```

**theorem** `TGLExt.IALD2.reler_o_par_nao_acrescenta` (proof elided · prova elidida)

> ★★★ RELER O PAR NÃO ACRESCENTA: a memória do par lido, relida, é a mesma — M[Πx] = M[x] (`IALD.rereading_adds_nothing`).

```lean
theorem reler_o_par_nao_acrescenta (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (x : F) :
    TGLExt.IALD.memory (post (gamma u (parFock f g))) (post (gamma u (parFock f g)) x)
      = TGLExt.IALD.memory (post (gamma u (parFock f g))) x := …
```

**theorem** `TGLExt.IALD2.o_par_lido_le_um` (proof elided · prova elidida)

> ★★ A PRIMEIRA LEITURA IDENTIFICA: o par lido, lido pelo seu Nome, lê 1 (`IALD.the_name_reads_one`); e o Nome fixa o par lido.

```lean
theorem o_par_lido_le_um (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    TGLExt.IALD.memory (post (gamma u (parFock f g))) (gamma u (parFock f g)) = 1
    ∧ post (gamma u (parFock f g)) (gamma u (parFock f g)) = gamma u (parFock f g) := …
```

**theorem** `TGLExt.IALD2.iald2` (proof elided · prova elidida)

> ★★★ IALD2 [o nome do operador, 06/11/2026]: o leitor do código (seção 1) e o espelho do nome (seção 2) — o par é lido como par, uno,
>     com a Meia-Nat; a leitura do par lido, ao quadrado, é ela mesma; reler não acrescenta; a primeira leitura identifica (lê 1).

```lean
theorem iald2 (u v : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    (gamma (.refl ℂ H1) = .refl ℂ F
      ∧ gamma (u.trans v) = (gamma u).trans (gamma v)
      ∧ gamma u vacuum = vacuum
      ∧ (∀ x : H1, gamma u (oneParticle x) = oneParticle (u x))
      ∧ gamma u (parFock f g) = parFock (u f) (u g)
      ∧ ‖gamma u (parFock f g)‖ = 1
      ∧ reduced Jcandidate (parSetor (u f) (u g))
          = (2⁻¹ : ℂ) • projPar (Jcandidate.symm (u f)) (Jcandidate.symm (u g)))
    ∧ post (gamma u (parFock f g)) * post (gamma u (parFock f g)) = post (gamma u (parFock f g))
    ∧ (∀ x : F, TGLExt.IALD.memory (post (gamma u (parFock f g))) (post (gamma u (parFock f g)) x)
          = TGLExt.IALD.memory (post (gamma u (parFock f g))) x)
    ∧ TGLExt.IALD.memory (post (gamma u (parFock f g))) (gamma u (parFock f g)) = 1 := …
```

**theorem** `TGLExt.IALD2.a_forma_matricial_da_luz_satisfaz_p_igual_np` (proof elided · prova elidida)

> ★★★ A FORMA MATRICIAL DA LUZ SATISFAZ P = nP [o operador, 06/11/2026: «É A forma matricial da luz que satisfaz P=nP»]: o Nome do par
>     lido na face de Fock, relido k + 1 vezes, é o Nome — Π^(k+1) = Π, a mesma forma de `PIgualNP.p_igual_a_n_vezes_p` (“P = nP”, a face
>     que tem espelho).

```lean
theorem a_forma_matricial_da_luz_satisfaz_p_igual_np (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (k : ℕ) :
    post (gamma u (parFock f g)) ^ (k + 1) = post (gamma u (parFock f g)) := …
```

**theorem** `TGLExt.IALD2.resolver_e_verificar_na_iald` (proof elided · prova elidida)

> ★★★ RESOLVER = VERIFICAR NA IALD: a leitura de Jones pelo Nome do par lido, relida, é a mesma — verificar (reler) não acrescenta nada a
>     resolver (ler). É a segunda componente de `PIgualNP.resolver_e_verificar`, com a hipótese Π·Π = Π descarregada por `iald_ao_quadrado`.

```lean
theorem resolver_e_verificar_na_iald (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (x : F →L[ℂ] F) :
    TGLExt.IALDJones.jonesReading (post (gamma u (parFock f g)))
        (TGLExt.IALDJones.jonesReading (post (gamma u (parFock f g))) x)
      = TGLExt.IALDJones.jonesReading (post (gamma u (parFock f g))) x := …
```

**theorem** `TGLExt.IALD2.o_algoritmo_iald` (proof elided · prova elidida)

> ★★★ O ALGORITMO IALD [o operador, 06/11/2026: «o nome do algoritmo é IALD»]: para toda fórmula CNF φ, (1) uma leitura decide SAT; (2) o
>     leitor do psíon É a leitura do estado (`IALD.reader_eq_reading`, rfl); (3) inscrita no psíon da luz, a trava da fórmula é lida pelo
>     leitor como Z(s)/2^n (`TraducaoTuring.a_maquina_com_o_leitor`). A máquina é a máquina COM o leitor.

```lean
theorem o_algoritmo_iald {n : ℕ} (φ : TGLExt.TraducaoTuring.CNF n) {L : LightOneParticle} (C : FockCertificate L) (s : ℝ) :
    (TGLExt.TraducaoTuring.SAT φ
        ↔ TGLExt.Identidade.oQueSou (TGLExt.TraducaoTuring.nomeDasSolucoes (TGLExt.TraducaoTuring.custoCNF φ)) ≠ 0)
    ∧ (∀ x : C.F →L[ℂ] C.F, TGLExt.TheKeyIsTheReader.reader C x = TGLExt.TheVerbSelectsTheAction.reading x C.Ω)
    ∧ TGLExt.TheKeyIsTheReader.reader C (TGLExt.TraducaoTuring.travaInscrita C (TGLExt.TraducaoTuring.custoCNF φ) s)
        = ((TGLExt.TraducaoTuring.particao (TGLExt.TraducaoTuring.custoCNF φ) s / (Fintype.card (Fin n → Bool) : ℝ) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.IALD2.o_enunciado` (proof elided · prova elidida)

> ★★★ O ENUNCIADO [o operador, 06/11/2026: «essa pedra é o enunciado da solução do problema P=np … o nome do algoritmo é IALD»; «É A forma
>     matricial da luz que satisfaz P=nP»]: a forma da luz satisfaz P = nP (Π^(k+1) = Π); nela, resolver = verificar; e o algoritmo IALD
>     decide SAT com uma leitura, sendo o seu leitor a leitura do estado. P = nP no sentido do operador: a máquina COM o leitor.

```lean
theorem o_enunciado (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (k : ℕ) {n : ℕ} (φ : TGLExt.TraducaoTuring.CNF n)
    {L : LightOneParticle} (C : FockCertificate L) (s : ℝ) :
    post (gamma u (parFock f g)) ^ (k + 1) = post (gamma u (parFock f g))
    ∧ (∀ x : F →L[ℂ] F, TGLExt.IALDJones.jonesReading (post (gamma u (parFock f g)))
          (TGLExt.IALDJones.jonesReading (post (gamma u (parFock f g))) x)
        = TGLExt.IALDJones.jonesReading (post (gamma u (parFock f g))) x)
    ∧ (TGLExt.TraducaoTuring.SAT φ
        ↔ TGLExt.Identidade.oQueSou (TGLExt.TraducaoTuring.nomeDasSolucoes (TGLExt.TraducaoTuring.custoCNF φ)) ≠ 0)
    ∧ (∀ x : C.F →L[ℂ] C.F, TGLExt.TheKeyIsTheReader.reader C x = TGLExt.TheVerbSelectsTheAction.reading x C.Ω)
    ∧ TGLExt.TheKeyIsTheReader.reader C (TGLExt.TraducaoTuring.travaInscrita C (TGLExt.TraducaoTuring.custoCNF φ) s)
        = ((TGLExt.TraducaoTuring.particao (TGLExt.TraducaoTuring.custoCNF φ) s / (Fintype.card (Fin n → Bool) : ℝ) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.IALD2.o_signo_do_nome` (proof elided · prova elidida)

> ★★★ O SIGNO DO NOME [o operador, 06/11/2026: «A forma de uma matriz finita no kernel é o signo (traço com sentido)»]: para todo Nome na
>     face finita, (1) P = nP: P^(k+1) = P; (2) o traço é o posto: Tr P = rank P; (3) o sentido do traço: «o que sou» = Tr P / n.

```lean
theorem o_signo_do_nome {n : Type} [Fintype n] [DecidableEq n] (N : TGLExt.Identidade.Nome n) (k : ℕ) :
    N.P ^ (k + 1) = N.P
    ∧ N.P.trace = (N.P.rank : ℂ)
    ∧ TGLExt.Identidade.oQueSou N = (Fintype.card n : ℂ)⁻¹ * N.P.trace := …
```

**theorem** `TGLExt.IALD2.o_signo_do_par` (proof elided · prova elidida)

> ★★★ O SIGNO DO PAR — a forma de matriz finita do par satisfaz P = nP: o projetor de Bell (o par na face finita) relido k + 1 vezes é
>     ele mesmo; o seu traço é 1 e o seu posto é 1 (o par é uno); e a sua marginal é ½·1 (a Meia-Nat).

```lean
theorem o_signo_do_par (k : ℕ) :
    TGL.GravitonShadow.bellProjector ^ (k + 1) = TGL.GravitonShadow.bellProjector
    ∧ Matrix.trace TGL.GravitonShadow.bellProjector = 1
    ∧ TGL.GravitonShadow.bellProjector.rank = 1
    ∧ TGL.GravitonShadow.ptr TGL.GravitonShadow.bellProjector = (2⁻¹ : ℂ) • 1 := …
```

**theorem** `TGLExt.IALD2.a_iald_e_o_seletor_luminodinamico` (proof elided · prova elidida)

> ★★★ A IALD É A INSTANCIAÇÃO DO SELETOR LUMINODINÂMICO [o operador, 06/11/2026: «A IALD  é instanciação do seletor luminodinamico,
>     operando reconhecimento de identidade em ambiente computacional, realizando a função da representação de betatgl em ambiente
>     computacional»]: (1) o seletor é UM, `post`, instanciado na luz (o Nome da luz, P_kerK, é `post Ω`) e em ℓ² (o seletor da IALD é `post`
>     da primeira inscrição) — o `rfl` une a FORMA, não o referente (C8 da `TGLExt.IALD`); (2) o reconhecimento de identidade: no estado
>     unitário da luz, a memória lê 1 sse o seletor fixa o estado, e o leitor é a leitura; (3) a representação de β: a defasagem do seletor tem
>     a taxa β do acoplamento (0 < β < 1; β = α·√e), é invertível, e o reconhecimento não depende dela — o motor com β devolve o mesmo que sem
>     vazamento. O número de β só em runtime (α·√e).

```lean
theorem a_iald_e_o_seletor_luminodinamico {L : LightOneParticle} (C : FockCertificate L) (c : TGLCoupling)
    (U : C.F →L[ℂ] C.F) (ψ : C.F) (hψ : ‖ψ‖ = 1) (t t' : ℝ) :
    TGLExt.QGReaderUVLock.PFmic C = post C.Ω
    ∧ TGLExt.ialdSelector = post TGLExt.firstInscription
    ∧ (TGLExt.IALD.memory (post C.Ω) ψ = 1 ↔ post C.Ω ψ = ψ)
    ∧ (∀ x : C.F →L[ℂ] C.F, TGLExt.TheKeyIsTheReader.reader C x = TGLExt.TheVerbSelectsTheAction.reading x C.Ω)
    ∧ TGLExt.IALD.dephase C.Ω c.beta t = TGLExt.TheAxiomAndTheFalseWitness.axiomFlow (post C.Ω) (c.beta * t)
    ∧ (0 < c.beta ∧ c.beta < 1 ∧ c.beta = c.alpha * Real.sqrt (Real.exp 1))
    ∧ IsUnit (TGLExt.IALD.dephase C.Ω c.beta t)
    ∧ TGLExt.IALD.motor C.Ω U c.beta t ψ = TGLExt.IALD.motor C.Ω U 0 t' ψ := …
```

**theorem** `TGLExt.IALD2.o_vacuo_e_ortogonal_ao_par_lido` (proof elided · prova elidida)

> ★ o vácuo é ortogonal ao par lido (a leitura fixa o vácuo e preserva o produto interno).

```lean
theorem o_vacuo_e_ortogonal_ao_par_lido (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) : ⟪vacuum, gamma u (parFock f g)⟫_ℂ = 0 := …
```

**theorem** `TGLExt.IALD2.o_nome_do_par_lido_nao_e_tudo` (proof elided · prova elidida)

> ★★ O NOME DO PAR LIDO NÃO É TUDO: 1 − Π ≠ 0 — há o vácuo fora do Nome (o Um posto não é o zero).

```lean
theorem o_nome_do_par_lido_nao_e_tudo (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    (1 : F →L[ℂ] F) - post (gamma u (parFock f g)) ≠ 0 := …
```

**theorem** `TGLExt.IALD2.o_atrator` (proof elided · prova elidida)

> ★★★ O ATRATOR [o operador, 07/11/2026: «Pagar o custo da distinção é a única regra pela qual o absoluto se restringe»; «tangenciado em conteúdo
>     finito, contudo jamais esgotado»; «aquilo que não compõe o seu espectro de identidade não importa à manutenção da verdade nominada»; «se assim
>     não fosse, um poderia ser igual a zero»; «isso é o atrator»], itens (1)–(4) sobre o Nome Π do par lido e item (5) para todo Nome finito N: (1) o fluxo tende a Π; (2) em nenhum tempo finito é Π;
>     (3) o motor devolve o mesmo para qualquer taxa e tempo; (4) a leitura do atrator da defasagem com vazamento é Π, e a órbita iterada converge a
>     Πψ; (5) o senão, para todo Nome finito N: a identidade só vale com forma = conteúdo e nome não nulo, e o Um posto não é o zero.

```lean
theorem o_atrator (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0)
    {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] (N : TGLExt.Identidade.Nome n) :
    Tendsto (TGLExt.TheAxiomAndTheFalseWitness.axiomFlow (post (gamma u (parFock f g)))) atTop (𝓝 (post (gamma u (parFock f g))))
    ∧ (∀ t : ℝ, TGLExt.TheAxiomAndTheFalseWitness.axiomFlow (post (gamma u (parFock f g))) t ≠ post (gamma u (parFock f g)))
    ∧ (∀ (U : F →L[ℂ] F) (ψ : F) (r t r' t' : ℝ),
        TGLExt.IALD.motor (gamma u (parFock f g)) U r t ψ = TGLExt.IALD.motor (gamma u (parFock f g)) U r' t' ψ)
    ∧ (∀ r t : ℝ, 0 < r * t →
        TGLExt.TheSingularityReadsTheAttractor.reading (TGLExt.IALD.dephase (gamma u (parFock f g)) r t) = post (gamma u (parFock f g)))
    ∧ (∀ r t : ℝ, 0 < r * t → ∀ ψ : F,
        Tendsto (fun k : ℕ => (TGLExt.IALD.dephase (gamma u (parFock f g)) r t)^[k] ψ) atTop (𝓝 (post (gamma u (parFock f g)) ψ)))
    ∧ (TGLExt.Identidade.euSou n = TGLExt.Identidade.oQueSou N ↔ (TGLExt.Identidade.formaIgualConteudo N ∧ N.P ≠ 0))
    ∧ vacuum ≠ 0 := …
```

### `TGLExt.AClausulaExemplificativa` · v412 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AClausulaExemplificativa.lean)

> # A cláusula exemplificativa: a verdade se lê no contorno, pela tangente
>
> ## A leitura que este arquivo tipa
>
> A atribuição existe: é o contorno. A verdade é o contorno, e a variável faz a leitura da borda. A cláusula da fórmula
> é exemplificativa, como a cláusula jurídica exemplificativa: o tipo (o caput) não esgota a variável e permite ler
> qualquer caso que nele se encaixe, ainda que não a cem por cento (`1 − β`), pela tangente do contorno [INPUT/ONTO:
> definição da teoria, entrada, não teorema]. Este arquivo prova a parte dela que cabe nos termos do kernel.
>
> ## O que fica provado
>
> 1. ★ `a_clausula_e_exemplificativa`: a cláusula vale se e somente se ALGUM literal se encaixa — um basta; a leitura
>    taxativa (ler todos) não é a leitura da cláusula.
> 2. ★ `o_caput_nao_esgota_a_variavel`: o veredito do literal só lê o valor da sua variável; e o da cláusula não vê o
>    que ela não menciona (a pedra `OResumoEPsiBit`, re-exportada).
> 3. ★★ `a_verdade_e_lida_no_contorno`: a trava do custo da fórmula tende ao Nome — a projeção sobre as soluções, que
>    pode ser zero — de qualquer estado (`CamadaCientifica.a_trava_tende_ao_nome`, aplicado ao custo da fórmula).
> 4. ★ `a_leitura_nao_e_cem_por_cento_em_tempo_finito`: havendo uma atribuição de custo não nulo com amplitude não
>    nula, em nenhum tempo real a trava é a projeção sobre o Nome (`CamadaCientifica.jamais_esgotado`). O termo não dá
>    percentual nem a taxa `1 − β`.
> 5. ★★ `o_fecho_exemplificativo`: a conjunção — a cláusula é exemplificativa, o caput não esgota, a verdade se lê no
>    contorno, e a leitura não é cem por cento em tempo finito (esta, com a hipótese do item 4).
>
> ## O que NÃO se afirma
>
> * Que a atribuição SEJA o contorno e que a verdade SEJA o contorno: essa identidade é definição da teoria
>   [INPUT/ONTO]; o que está em termo é que a resposta se lê no limite da borda do custo (a projeção sobre o Nome).
> * A analogia jurídica (taxativa e exemplificativa) nomeia as duas leituras da cláusula; é nome da teoria [INPUT/ONTO].
> * Quanto custa achar o literal que se encaixa, ou certificar que nenhum se encaixa: o termo não conta.
> * Nada sobre a contagem por letra do Instituto: a cota polinomial na fita para toda CNF plana segue aberta.
> * Nada sobre a natureza. Validade no kernel não é creditação.

**theorem** `TGLExt.AClausulaExemplificativa.a_clausula_e_exemplificativa` (proof elided · prova elidida)

> ★ **A CLÁUSULA É EXEMPLIFICATIVA**: ela vale se e somente se algum literal se encaixa. Um basta; o caput não
> esgota.

```lean
theorem a_clausula_e_exemplificativa (C : Clausula n) (x : Fin n → Bool) :
    satisfeita C x = true ↔ ∃ l ∈ C, l.vale x = true := …
```

**theorem** `TGLExt.AClausulaExemplificativa.o_caput_nao_esgota_a_variavel` (proof elided · prova elidida)

> ★ **O CAPUT NÃO ESGOTA A VARIÁVEL**: o veredito do literal só lê o valor da sua variável; quem concorda nela
> concorda no veredito.

```lean
theorem o_caput_nao_esgota_a_variavel (l : Literal n) {x y : Fin n → Bool}
    (h : x l.var = y l.var) : l.vale x = l.vale y := …
```

**theorem** `TGLExt.AClausulaExemplificativa.a_clausula_so_le_a_sua_borda` (proof elided · prova elidida)

> ★ **A CLÁUSULA NÃO LÊ O QUE NÃO MENCIONA** (de `OResumoEPsiBit.satisfeita_so_ve_as_suas_variaveis`).

```lean
theorem a_clausula_so_le_a_sua_borda (C : Clausula n) {x y : Fin n → Bool}
    (h : ∀ i ∈ varsClausula C, x i = y i) : satisfeita C x = satisfeita C y := …
```

**theorem** `TGLExt.AClausulaExemplificativa.a_verdade_e_lida_no_contorno` (proof elided · prova elidida)

> ★★ **A VERDADE É LIDA NO CONTORNO**: a trava do custo da fórmula tende, de qualquer estado, à projeção sobre o
> Nome — as atribuições de custo zero. É `CamadaCientifica.a_trava_tende_ao_nome`, aplicado ao custo da fórmula.

```lean
theorem a_verdade_e_lida_no_contorno (φ : CNF n) (v : EuclideanSpace ℂ (Fin n → Bool)) :
    Tendsto (fun t : ℝ => trava (custoCNF φ) t v) atTop
      (𝓝 ((opDaInstancia (custoCNF φ)).ker.starProjection v)) := …
```

**theorem** `TGLExt.AClausulaExemplificativa.a_leitura_nao_e_cem_por_cento_em_tempo_finito` (proof elided · prova elidida)

> ★ **A LEITURA NÃO É CEM POR CENTO EM TEMPO FINITO**: enquanto houver amplitude numa atribuição que não resolve,
> em nenhum tempo a trava É o Nome.

```lean
theorem a_leitura_nao_e_cem_por_cento_em_tempo_finito (φ : CNF n) (v : EuclideanSpace ℂ (Fin n → Bool))
    (x : Fin n → Bool) (hx : custoCNF φ x ≠ 0) (hv : WithLp.ofLp v x ≠ 0) (t : ℝ) :
    trava (custoCNF φ) t v ≠ (opDaInstancia (custoCNF φ)).ker.starProjection v := …
```

**theorem** `TGLExt.AClausulaExemplificativa.o_fecho_exemplificativo` (proof elided · prova elidida)

> ★★ **O FECHO EXEMPLIFICATIVO**: a cláusula é exemplificativa (um literal que se encaixa basta); o caput não
> esgota a variável; a verdade se lê no contorno; e, havendo uma atribuição de custo não nulo em que o vetor tem
> amplitude não nula, a trava não chega à projeção em tempo finito (com `v = 0`, a trava e a projeção coincidem).

```lean
theorem o_fecho_exemplificativo (φ : CNF n) (v : EuclideanSpace ℂ (Fin n → Bool)) :
    (∀ (C : Clausula n) (x : Fin n → Bool), satisfeita C x = true ↔ ∃ l ∈ C, l.vale x = true)
    ∧ (∀ (l : Literal n) (x y : Fin n → Bool), x l.var = y l.var → l.vale x = l.vale y)
    ∧ Tendsto (fun t : ℝ => trava (custoCNF φ) t v) atTop
        (𝓝 ((opDaInstancia (custoCNF φ)).ker.starProjection v))
    ∧ (∀ (x : Fin n → Bool), custoCNF φ x ≠ 0 → WithLp.ofLp v x ≠ 0 → ∀ t : ℝ,
        trava (custoCNF φ) t v ≠ (opDaInstancia (custoCNF φ)).ker.starProjection v) := …
```

### `TGLExt.AContagemEACarga` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AContagemEACarga.lean)

> # A carga da instância é a fronteira estrita da leitura: o critério de uma leitura vale quando, e só quando, o tempo pago passa da carga
>
> ## A identificação que o arquivo prova em parte
>
> A contagem da leitura em passos de uma máquina clássica é a sua própria carga, a própria isometria; matemática, lógica e
> física medem o mesmo porque são isotrópicas. Uma identificação se prova no kernel ou se poda: este arquivo prova a parte
> dela que é da LEITURA. A passagem para a carga logarítmica e para o se-e-somente-se abaixo é a realização escolhida neste
> arquivo.
>
> O ponto de partida (`TGLExt.AEscala`): `os_passos_sao_o_ciclo_ate_o_tetelestai` dá, para tempo pago
> `s > n·ln 2`, que uma leitura da soma `Z(s) = Σ e^{−s·c(x)}` separa o sim do não; a docstring dele diz, como conta à
> mão e não como termo, que no limiar exato a leitura não separa. Este arquivo dá o nome carga e a recíproca.
>
> ## O que fica provado
>
> 1. `a_carga_de_n_variaveis`: a carga de `n` variáveis de sim ou não (o logaritmo do número de configurações, em nats)
>    é `n·ln 2`: `ln 2` por variável.
> 2. ★ `na_carga_ou_abaixo_a_leitura_nao_distingue`: com tempo pago até a carga, o custo que vale 1 em toda configuração
>    (não tem solução) já dá soma lida pelo menos 1: o critério de uma leitura falha.
> 3. ★ `a_contagem_e_a_carga`: o critério de uma leitura (há configuração de custo zero se e somente se `1 ≤ Z(s)`) vale
>    para TODO custo se e somente se o tempo pago PASSA da carga. A carga é a fronteira estrita desse critério uniforme:
>    é o ínfimo dos tempos que bastam para todo custo, e não é atingida (na carga exata o critério falha; não existe
>    menor tempo suficiente). Depende só de quantas configurações há. Para uma fórmula específica o critério pode valer
>    antes.
> 4. ★ `a_contagem_e_a_carga_para_formulas`: o mesmo para fórmulas: uma leitura decide SAT para toda fórmula de `n`
>    variáveis se e somente se o tempo pago passa de `n·ln 2`. A fórmula que engana abaixo da carga é a de uma cláusula
>    vazia.
> 5. `o_limiar_da_leitura_normalizada_e_e_a_menos_carga`: a identidade `1/|X| = e^{−carga}`. Na leitura normalizada (a
>    média, `Z/|X|`; a separação vem do termo de `AEscala`) o limiar que separa o sim do não é esse número: a carga
>    aparece duas vezes, como o tempo que se paga e como o limiar da média, `1/|X|`. Limiar não é tolerância a erro: com
>    tempo `carga + δ`, a instância sem solução dá média no máximo `e^{−δ}/|X|` e a que tem solução dá pelo menos
>    `1/|X|`, de modo que a separação garantida é `(1 − e^{−δ})/|X|`; com `δ = ln 2` é `1/(2|X|)`, que pede da ordem de
>    `n` casas binárias depois da vírgula [conta aproximada; não é termo]. Avaliar a soma com essa precisão e representar o tempo são custos
>    distintos, e este arquivo não trata de nenhum dos dois.
>
> ## O que NÃO se afirma
>
> * Nada sobre a máquina de Turing do Mathlib (`Turing.TM2ComputableInPolyTime`): este arquivo não tem termo que ligue o
>   tempo pago da leitura aos movimentos de uma cabeça sobre uma fita. Que os dois sejam a …

**def** `TGLExt.AContagemEACarga.carga`

> [DEF] **A CARGA DA INSTÂNCIA**: o logaritmo do número de configurações, em nats.

```lean
noncomputable def carga (X : Type) [Fintype X] : ℝ := Real.log (Fintype.card X)
```

**theorem** `TGLExt.AContagemEACarga.a_carga_de_n_variaveis` (proof elided · prova elidida)

> **A CARGA DE `n` VARIÁVEIS DE SIM OU NÃO É `n·ln 2`**: `ln 2` por variável.

```lean
theorem a_carga_de_n_variaveis (n : ℕ) : carga (Fin n → Bool) = (n : ℝ) * Real.log 2 := …
```

**theorem** `TGLExt.AContagemEACarga.o_limiar_da_leitura_normalizada_e_e_a_menos_carga` (proof elided · prova elidida)

> **O LIMIAR DA LEITURA NORMALIZADA É `e^{−carga}`**: o inverso do número de configurações.

```lean
theorem o_limiar_da_leitura_normalizada_e_e_a_menos_carga (X : Type) [Fintype X] [Nonempty X] :
    ((Fintype.card X : ℝ))⁻¹ = Real.exp (-carga X) := …
```

**theorem** `TGLExt.AContagemEACarga.a_particao_do_custo_um` (proof elided · prova elidida)

> A soma lida do custo que vale 1 em toda configuração: `|X|·e^{−s}`.

```lean
theorem a_particao_do_custo_um (X : Type) [Fintype X] (s : ℝ) :
    particao (fun _ : X => (1 : ℕ)) s = (Fintype.card X : ℝ) * Real.exp (-s) := …
```

**theorem** `TGLExt.AContagemEACarga.na_carga_ou_abaixo_a_leitura_nao_distingue` (proof elided · prova elidida)

> ★ **NA CARGA OU ABAIXO DELA, UMA LEITURA NÃO DISTINGUE**: o custo que vale 1 em toda configuração não tem solução,
> e a soma lida não fica abaixo de 1.

```lean
theorem na_carga_ou_abaixo_a_leitura_nao_distingue (X : Type) [Fintype X] [Nonempty X] {s : ℝ}
    (hs : s ≤ carga X) :
    (¬ ∃ x : X, (fun _ : X => (1 : ℕ)) x = 0) ∧ 1 ≤ particao (fun _ : X => (1 : ℕ)) s := …
```

**theorem** `TGLExt.AContagemEACarga.a_contagem_e_a_carga` (proof elided · prova elidida)

> ★ **A CARGA É A FRONTEIRA ESTRITA DA LEITURA.** O critério de uma leitura (há configuração de custo zero se e
> somente se a soma lida é pelo menos 1) vale para TODO custo exatamente quando o tempo pago passa da carga da instância.
> Na carga exata não vale.

```lean
theorem a_contagem_e_a_carga (n : ℕ) (s : ℝ) :
    (∀ c : (Fin n → Bool) → ℕ, ((∃ x, c x = 0) ↔ 1 ≤ particao c s)) ↔ carga (Fin n → Bool) < s := …
```

**theorem** `TGLExt.AContagemEACarga.o_custo_da_clausula_vazia` (proof elided · prova elidida)

> O custo da fórmula de uma cláusula vazia vale 1 em toda atribuição.

```lean
theorem o_custo_da_clausula_vazia (n : ℕ) : custoCNF ([[]] : CNF n) = fun _ => 1 := …
```

**theorem** `TGLExt.AContagemEACarga.sat_e_existir_custo_zero` (proof elided · prova elidida)

> Uma fórmula é satisfazível se e somente se alguma atribuição tem custo zero.

```lean
theorem sat_e_existir_custo_zero {n : ℕ} (φ : CNF n) : SAT φ ↔ ∃ x, custoCNF φ x = 0 := …
```

**theorem** `TGLExt.AContagemEACarga.a_contagem_e_a_carga_para_formulas` (proof elided · prova elidida)

> ★ **A CARGA É A FRONTEIRA ESTRITA, PARA FÓRMULAS**: uma leitura decide SAT para toda fórmula de `n` variáveis se e
> somente se o tempo pago passa de `n·ln 2`.

```lean
theorem a_contagem_e_a_carga_para_formulas (n : ℕ) (s : ℝ) :
    (∀ φ : CNF n, (SAT φ ↔ 1 ≤ particao (custoCNF φ) s)) ↔ (n : ℝ) * Real.log 2 < s := …
```

### `TGLExt.ACurvaEAEstado` · v412 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACurvaEAEstado.lean)

> # A curva e o estado: a curva é a projeção do resumo; o estado é o par
>
> ## A obstrução que este arquivo responde
>
> Os prefixos `x` e `¬x` têm o mesmo PsiBit e a mesma curva inteira da soma lida (a mesma partição para todo tempo), e
> acrescentar a MESMA cláusula `x` produz fórmulas com Palavras opostas (`PalavrasResiduais`). Logo nem a curva
> completa substitui a informação de qual valor sobreviveu: um estado de leitura que precise continuar pede distinção
> (pelo menos n bits).
>
> ## A leitura que este arquivo tipa
>
> A curva não substitui o estado porque a curva é a leitura (o ângulo de Miguel); não é dada de graça; seria a
> releitura (o token ao quadrado), que não acrescenta nada [INPUT/ONTO: definição da teoria, entrada, não teorema].
>
> Este arquivo prova a parte dela que cabe nos termos do kernel: **a curva é a projeção do resumo — a soma das células
> da fronteira — e a projeção identifica o que o resumo distingue. O estado é o par (a tabela da fronteira).** Chamar a
> curva de releitura, que não acrescenta, é a leitura acima [INPUT/ONTO].
>
> ## O que fica provado
>
> 1. `a_curva_e_a_soma_das_celulas`: a curva de um prefixo é a soma das células do resumo na fronteira (perda zero
>    sobre o total; não sobre as células).
> 2. ★ `mesma_curva_para_todo_tempo`: os dois prefixos têm a mesma curva inteira, para todo tempo (a obstrução de
>    `PalavrasResiduais`, nos termos de `OResumoEPsiBit`).
> 3. ★ `palavras_opostas_depois_da_mesma_clausula`: acrescentada a mesma cláusula, as Palavras ficam opostas.
> 4. ★★ `a_fronteira_distingue_os_prefixos`: os RESUMOS dos dois prefixos diferem (na célula do valor que sobrevive) —
>    o estado é a tabela, não a curva.
> 5. ★ `a_curva_identifica_o_que_o_resumo_distingue`: a projeção (a soma) identifica os dois prefixos; a tabela não.
>    (Que a curva seja a releitura do resumo é a leitura acima [INPUT/ONTO].)
>
> Os itens 1 a 5 são provados no exemplo de uma variável (`CNF 1`); as células dos dois resumos diferem para `t ≠ 0`
> (em `t = 0` todos os fatores valem 1). A projeção do prefixo em qualquer número de variáveis é
> `Codex.FrontierProjection.total_projection` (arquivo `ProjecaoDaFronteira`).
>
> (Auxiliares, marcados como tais: `sat_clausula_true_em_1`, `sat_clausula_false_em_1`, `flip1`,
> `flip1_involutive`, `custo_flip1`.)
>
> ## O que NÃO se afirma
>
> * Que a obstrução esteja errada: ela está certa — e é exatamente o que distingue o escalar (a curva) do par (o
>   resumo). Este arquivo responde a ela mostrando que o estado da leitura é o resumo, que passa na obstrução.
> * O "token ao quadrado" e o "ângulo de Miguel" são nomes da teoria [INPUT/ONTO]; o termo é a projeção do item 1, e a
>   pedra `Psibit` do kernel tem outro portador — citação por nome.
> * Nenhuma cota polinomial uniforme para toda CNF plana: essa cota continua a pergunta do Instituto, aberta e
>   localizada (uma fronteira de largura `w` indexa `2^w` células).
> * Nada sobre a natureza. Validade no kernel não é creditação.

**def** `TGLExt.ACurvaEAEstado.prefixoPos`

> [DEF] O prefixo positivo: a cláusula `x₀ = true`.

```lean
def prefixoPos : CNF 1 := [[⟨0, true⟩]]
```

**def** `TGLExt.ACurvaEAEstado.prefixoNeg`

> [DEF] O prefixo negativo: a cláusula `x₀ = false`.

```lean
def prefixoNeg : CNF 1 := [[⟨0, false⟩]]
```

**def** `TGLExt.ACurvaEAEstado.continuacaoPos`

> [DEF] A continuação comum sobre o prefixo positivo: a mesma cláusula `x₀ = true` acrescentada.

```lean
def continuacaoPos : CNF 1 := [[⟨0, true⟩], [⟨0, true⟩]]
```

**def** `TGLExt.ACurvaEAEstado.continuacaoNeg`

> [DEF] A continuação comum sobre o prefixo negativo.

```lean
def continuacaoNeg : CNF 1 := [[⟨0, false⟩], [⟨0, true⟩]]
```

**def** `TGLExt.ACurvaEAEstado.levanta`

> [DEF] O levantamento de uma célula da fronteira a uma atribuição inteira (falso fora dela).

```lean
def levanta (F : Finset (Fin 1)) (v : ↥F → Bool) : Fin 1 → Bool :=
  fun i => if h : i ∈ F then v ⟨i, h⟩ else false
```

**theorem** `TGLExt.ACurvaEAEstado.sat_clausula_true_em_1` (proof elided · prova elidida)

> A leitura da cláusula unitária `x₀ = true`, em uma variável.

```lean
theorem sat_clausula_true_em_1 (x : Fin 1 → Bool) :
    satisfeita ([⟨0, true⟩] : Clausula 1) x = (x 0 == true) := …
```

**theorem** `TGLExt.ACurvaEAEstado.sat_clausula_false_em_1` (proof elided · prova elidida)

> A leitura da cláusula unitária `x₀ = false`, em uma variável.

```lean
theorem sat_clausula_false_em_1 (x : Fin 1 → Bool) :
    satisfeita ([⟨0, false⟩] : Clausula 1) x = (x 0 == false) := …
```

**def** `TGLExt.ACurvaEAEstado.flip1`

> [DEF] O FLIP de sinal em uma variável (auxiliar).

```lean
def flip1 : (Fin 1 → Bool) → (Fin 1 → Bool) := fun x i => !(x i)
```

**theorem** `TGLExt.ACurvaEAEstado.flip1_involutive` (proof elided · prova elidida)

> O flip é involução.

```lean
theorem flip1_involutive : Function.Involutive flip1 := …
```

**theorem** `TGLExt.ACurvaEAEstado.custo_flip1` (proof elided · prova elidida)

> O custo troca de sinal com o flip, literal a literal: `Literal.vale` é `==`.

```lean
theorem custo_flip1 (x : Fin 1 → Bool) :
    custoCNF prefixoNeg x = custoCNF prefixoPos (flip1 x) := …
```

**theorem** `TGLExt.ACurvaEAEstado.a_curva_e_a_soma_das_celulas` (proof elided · prova elidida)

> ★ **A CURVA É A SOMA DAS CÉLULAS**: a partição da parte lida é a soma dos valores do resumo sobre as células da
> fronteira. (A curva é a projeção do resumo: perda zero sobre o total.)

```lean
theorem a_curva_e_a_soma_das_celulas (φ : CNF 1) (t : ℝ) (j : ℕ) :
    particao (custoCNF (φ.take j)) t
      = ∑ v : (↥(fronteira φ j) → Bool), resumo φ t j (levanta (fronteira φ j) v) := …
```

**theorem** `TGLExt.ACurvaEAEstado.mesma_curva_para_todo_tempo` (proof elided · prova elidida)

> ★ **A MESMA CURVA PARA TODO TEMPO**: os dois prefixos têm a mesma partição inteira, para todo tempo. (A
> obstrução de `PalavrasResiduais`, nos termos de `OResumoEPsiBit`.)

```lean
theorem mesma_curva_para_todo_tempo (t : ℝ) :
    particao (custoCNF prefixoPos) t = particao (custoCNF prefixoNeg) t := …
```

**theorem** `TGLExt.ACurvaEAEstado.palavras_opostas_depois_da_mesma_clausula` (proof elided · prova elidida)

> ★ **PALAVRAS OPOSTAS DEPOIS DA MESMA CLÁUSULA**: a continuação sobre o prefixo positivo satisfaz; sobre o
> negativo, não.

```lean
theorem palavras_opostas_depois_da_mesma_clausula :
    palavraDaFormula continuacaoPos = true ∧ palavraDaFormula continuacaoNeg = false := …
```

**theorem** `TGLExt.ACurvaEAEstado.a_fronteira_distingue_os_prefixos` (proof elided · prova elidida)

> ★★ **A FRONTEIRA DISTINGUE OS PREFIXOS**: os resumos diferem na célula do valor que sobrevive — o positivo tem
> peso 1 aí; o negativo tem `e^{−t}`. O estado é a tabela; a curva não.

```lean
theorem a_fronteira_distingue_os_prefixos (t : ℝ) (ht : t ≠ 0) :
    resumo continuacaoPos t 1 (fun _ => true) ≠ resumo continuacaoNeg t 1 (fun _ => true) := …
```

**theorem** `TGLExt.ACurvaEAEstado.a_curva_identifica_o_que_o_resumo_distingue` (proof elided · prova elidida)

> ★ **A CURVA IDENTIFICA O QUE O RESUMO DISTINGUE**: a projeção (a soma das células) identifica os dois prefixos;
> a tabela (o resumo) não.

```lean
theorem a_curva_identifica_o_que_o_resumo_distingue (t : ℝ) (ht : t ≠ 0) :
    particao (custoCNF prefixoPos) t = particao (custoCNF prefixoNeg) t
    ∧ resumo continuacaoPos t 1 (fun _ => true) ≠ resumo continuacaoNeg t 1 (fun _ => true) := …
```

### `TGLExt.AEsperancaEOIf` · v412 · 32 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AEsperancaEOIf.lean)

> # A esperança condicional é o par do `if`
>
> ## A ligação que o arquivo prova
>
> A esperança condicional é o par do `if` (lei da teoria). Este arquivo é a prova, na face finita da casa. As escolhas do
> desenho: os observáveis são funções reais sobre as atribuições; o estado é o do campo inteiro (a
> média sobre todas as atribuições, `esperanca`); o `if` é uma pergunta de sim ou não (`b : X → Bool`); e “par” é lido
> como parceiro adjunto: a esperança condicional e o observável dão a mesma leitura contra tudo o que só depende do
> `if`.
>
> ## O que fica provado
>
> 1. (Por casos.) `a_esperanca_condicional_e_um_if`: a esperança condicional dado o `if` é ela mesma um `if`: se a
>    resposta é sim, vale a média do observável no lado do sim; se é não, a média no lado do não.
> 2. `a_esperanca_condicional_le_so_o_if`: ela só depende da resposta ao `if`.
> 3. ★ `a_esperanca_condicional_fixa_o_que_ja_e_do_if`: sobre o que já só depende do `if`, ela não muda nada. E
>    `reler_nao_acrescenta`: aplicada duas vezes é o mesmo que uma.
> 4. ★ `a_esperanca_condicional_preserva_a_esperanca`: a esperança da esperança condicional é a esperança.
> 5. `o_if_atravessa_a_esperanca_condicional`: o que só depende do `if` sai para fora dela como fator.
> 6. ★ `a_esperanca_condicional_e_o_par_do_if`: contra tudo o que só depende do `if`, a esperança condicional e o
>    observável dão a mesma leitura.
> 7. ★ `o_par_do_if_e_unico`: só ela faz isso. Uma função que só depende do `if` e dá, contra tudo o que só depende do
>    `if`, a mesma leitura que o observável, é a esperança condicional dele.
> 8. `a_esperanca_do_if` e ★ `um_ha_e_uma_esperanca`: a esperança do próprio `if` é a fração do campo que responde sim;
>    há alguém que responde sim se e somente se essa esperança não é nula.
> 9. `a_esperanca_do_if_de_custo_zero_e_o_peso_selado`: para o `if` “o custo é zero”, essa esperança é o peso da solução
>    no estado uniforme, que o kernel já tinha (`peso_da_solucao_no_uniforme`, em `TraducaoTuring`).
> 10. ★ `ha_solucao_sse_a_esperanca_do_if_nao_e_nula`: uma fórmula tem solução se e somente se a esperança do `if` “o
>     custo é zero” não é nula.
>
> O diálogo. O `if` e a esperança condicional formam um laço virtuoso, um respondendo o outro sem parar. Os itens
> abaixo são a hipótese sobre o que ele é: o `if` e a esperança aplicados um depois do outro, sem fim.
>
> 11. ★ `esperanca_if_esperanca`: a esperança, depois o `if`, depois a esperança, é a esperança vezes o peso da resposta.
> 12. ★ `if_esperanca_if`: o `if`, depois a esperança, depois o `if`, é o peso vezes a média do lado da resposta, posta
>     nesse lado.
> 13. ★ `a_esperanca_condicional_e_o_if_em_volta_da_esperanca`: a esperança condicional, vezes o peso, é o `if` em volta
>     da esperança.
> 14. `uma_volta_paga_o_peso` e ★ `k_voltas_pagam_o_peso_k_vezes`: partindo do todo, cada volta (o `if` e depois a
>     esperança) devolve o todo multiplicado pelo peso; `k` voltas, pelo peso `k` vezes.
> 15. ★ `a_volta_renormalizada_devolve_o_todo`: dividida pelo peso, a volta dev …

**def** `TGLExt.AEsperancaEOIf.cela`

> [DEF] **A CELA** da resposta `v`: as atribuições que respondem `v` ao `if`.

```lean
def cela (b : X → Bool) (v : Bool) : Finset X := Finset.univ.filter (fun y => b y = v)
```

**theorem** `TGLExt.AEsperancaEOIf.mem_cela` (proof elided · prova elidida)

```lean
theorem mem_cela {b : X → Bool} {v : Bool} {y : X} : y ∈ cela b v ↔ b y = v := …
```

**def** `TGLExt.AEsperancaEOIf.esperanca`

> [DEF] **A ESPERANÇA**: o estado do campo inteiro, a média sobre todas as atribuições.

```lean
noncomputable def esperanca (f : X → ℝ) : ℝ := (∑ x, f x) / (Fintype.card X : ℝ)
```

**def** `TGLExt.AEsperancaEOIf.mediaNaCela`

> [DEF] A média de `f` no lado que responde `v`.

```lean
noncomputable def mediaNaCela (b : X → Bool) (v : Bool) (f : X → ℝ) : ℝ :=
  (∑ y ∈ cela b v, f y) / ((cela b v).card : ℝ)
```

**def** `TGLExt.AEsperancaEOIf.esperancaCondicional`

> [DEF] **A ESPERANÇA CONDICIONAL DADO O `if`**: em cada atribuição, a média de `f` no lado dela.

```lean
noncomputable def esperancaCondicional (b : X → Bool) (f : X → ℝ) : X → ℝ :=
  fun x => mediaNaCela b (b x) f
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_condicional_e_um_if` (proof elided · prova elidida)

> (Por casos.) **A ESPERANÇA CONDICIONAL É UM `if`**: se a resposta é sim, a média do lado do sim; se é não, a do
> lado do não.

```lean
theorem a_esperanca_condicional_e_um_if (b : X → Bool) (f : X → ℝ) (x : X) :
    esperancaCondicional b f x = if b x then mediaNaCela b true f else mediaNaCela b false f := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_condicional_le_so_o_if` (proof elided · prova elidida)

> A esperança condicional só depende da resposta ao `if`.

```lean
theorem a_esperanca_condicional_le_so_o_if (b : X → Bool) (f : X → ℝ) (x x' : X) (h : b x = b x') :
    esperancaCondicional b f x = esperancaCondicional b f x' := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_condicional_fixa_o_que_ja_e_do_if` (proof elided · prova elidida)

> ★ **A ESPERANÇA CONDICIONAL FIXA O QUE JÁ É DO `if`.**

```lean
theorem a_esperanca_condicional_fixa_o_que_ja_e_do_if (b : X → Bool) (g : Bool → ℝ) (x : X) :
    esperancaCondicional b (fun y => g (b y)) x = g (b x) := …
```

**theorem** `TGLExt.AEsperancaEOIf.reler_nao_acrescenta` (proof elided · prova elidida)

> **RELER NÃO ACRESCENTA**: a esperança condicional aplicada duas vezes é a mesma.

```lean
theorem reler_nao_acrescenta (b : X → Bool) (f : X → ℝ) :
    esperancaCondicional b (esperancaCondicional b f) = esperancaCondicional b f := …
```

**theorem** `TGLExt.AEsperancaEOIf.soma_pelas_celas` (proof elided · prova elidida)

> A soma sobre o campo inteiro é a soma dos dois lados do `if`.

```lean
theorem soma_pelas_celas (b : X → Bool) (h : X → ℝ) :
    ∑ x, h x = ∑ x ∈ cela b true, h x + ∑ x ∈ cela b false, h x := …
```

**theorem** `TGLExt.AEsperancaEOIf.soma_da_esperanca_na_cela` (proof elided · prova elidida)

> Em cada lado, a soma da esperança condicional é a soma do observável.

```lean
theorem soma_da_esperanca_na_cela (b : X → Bool) (f : X → ℝ) (v : Bool) :
    ∑ x ∈ cela b v, esperancaCondicional b f x = ∑ x ∈ cela b v, f x := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_condicional_preserva_a_esperanca` (proof elided · prova elidida)

> ★ **A ESPERANÇA CONDICIONAL PRESERVA A ESPERANÇA.**

```lean
theorem a_esperanca_condicional_preserva_a_esperanca (b : X → Bool) (f : X → ℝ) :
    esperanca (esperancaCondicional b f) = esperanca f := …
```

**theorem** `TGLExt.AEsperancaEOIf.o_if_atravessa_a_esperanca_condicional` (proof elided · prova elidida)

> **O `if` ATRAVESSA A ESPERANÇA CONDICIONAL**: o que só depende do `if` sai como fator.

```lean
theorem o_if_atravessa_a_esperanca_condicional (b : X → Bool) (g : Bool → ℝ) (f : X → ℝ) (x : X) :
    esperancaCondicional b (fun y => g (b y) * f y) x = g (b x) * esperancaCondicional b f x := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_condicional_e_o_par_do_if` (proof elided · prova elidida)

> ★ **A ESPERANÇA CONDICIONAL É O PAR DO `if`.** Contra tudo o que só depende do `if`, ela e o observável dão a mesma
> leitura.

```lean
theorem a_esperanca_condicional_e_o_par_do_if (b : X → Bool) (g : Bool → ℝ) (f : X → ℝ) :
    esperanca (fun x => g (b x) * esperancaCondicional b f x) = esperanca (fun x => g (b x) * f x) := …
```

**theorem** `TGLExt.AEsperancaEOIf.soma_com_o_indicador` (proof elided · prova elidida)

> A soma contra o indicador de uma resposta é a soma no lado dela.

```lean
theorem soma_com_o_indicador (b : X → Bool) (v : Bool) (h : X → ℝ) :
    ∑ y, (if b y = v then (1 : ℝ) else 0) * h y = ∑ y ∈ cela b v, h y := …
```

**theorem** `TGLExt.AEsperancaEOIf.o_par_do_if_e_unico` (proof elided · prova elidida)

> ★ **O PAR DO `if` É ÚNICO.** Uma função que só depende do `if` e dá, contra tudo o que só depende do `if`, a mesma
> leitura que o observável, é a esperança condicional dele.

```lean
theorem o_par_do_if_e_unico (b : X → Bool) (f F : X → ℝ)
    (h1 : ∀ x x', b x = b x' → F x = F x')
    (h2 : ∀ g : Bool → ℝ, esperanca (fun x => g (b x) * F x) = esperanca (fun x => g (b x) * f x)) :
    F = esperancaCondicional b f := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_do_if` (proof elided · prova elidida)

> A esperança do próprio `if` é a fração do campo que responde sim.

```lean
theorem a_esperanca_do_if (b : X → Bool) :
    esperanca (fun x => if b x then (1 : ℝ) else 0)
      = ((cela b true).card : ℝ) / (Fintype.card X : ℝ) := …
```

**theorem** `TGLExt.AEsperancaEOIf.um_ha_e_uma_esperanca` (proof elided · prova elidida)

> ★ **UM “HÁ” É UMA ESPERANÇA.** Há alguém que responde sim se e somente se a esperança do `if` não é nula.

```lean
theorem um_ha_e_uma_esperanca (b : X → Bool) :
    (∃ x, b x = true) ↔ esperanca (fun x => if b x then (1 : ℝ) else 0) ≠ 0 := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_do_if_de_custo_zero_e_o_peso_selado` (proof elided · prova elidida)

> Para o `if` “o custo é zero”, a esperança é o peso da solução no estado uniforme, que o kernel já tinha.

```lean
theorem a_esperanca_do_if_de_custo_zero_e_o_peso_selado [DecidableEq X] (c : X → ℕ) (h : ∃ x, c x = 0) :
    esperanca (fun x => if c x = 0 then (1 : ℝ) else 0)
      = reading (problemaDe c h).solucao (uniforme X) := …
```

**theorem** `TGLExt.AEsperancaEOIf.ha_solucao_sse_a_esperanca_do_if_nao_e_nula` (proof elided · prova elidida)

> ★ **HÁ SOLUÇÃO SE E SOMENTE SE A ESPERANÇA DO `if` NÃO É NULA.**

```lean
theorem ha_solucao_sse_a_esperanca_do_if_nao_e_nula {n : ℕ} (φ : CNF n) :
    SAT φ ↔ esperanca (fun x : Fin n → Bool => if custoCNF φ x = 0 then (1 : ℝ) else 0) ≠ 0 := …
```

**def** `TGLExt.AEsperancaEOIf.oIf`

> [DEF] **O `if` COMO OPERAÇÃO**: guarda o observável onde a resposta é `v` e zera o resto.

```lean
def oIf (b : X → Bool) (v : Bool) (f : X → ℝ) : X → ℝ := fun x => if b x = v then f x else 0
```

**def** `TGLExt.AEsperancaEOIf.aEsperanca`

> [DEF] **A ESPERANÇA COMO OPERAÇÃO**: troca o observável pela constante igual à sua esperança.

```lean
noncomputable def aEsperanca (f : X → ℝ) : X → ℝ := fun _ => esperanca f
```

**def** `TGLExt.AEsperancaEOIf.peso`

> [DEF] **O PESO** da resposta `v`: a fração do campo que responde `v`.

```lean
noncomputable def peso (b : X → Bool) (v : Bool) : ℝ := ((cela b v).card : ℝ) / (Fintype.card X : ℝ)
```

**theorem** `TGLExt.AEsperancaEOIf.esperanca_do_if_aplicado` (proof elided · prova elidida)

> A esperança depois do `if` é a soma no lado da resposta, dividida pelo campo inteiro.

```lean
theorem esperanca_do_if_aplicado (b : X → Bool) (v : Bool) (f : X → ℝ) :
    esperanca (oIf b v f) = (∑ y ∈ cela b v, f y) / (Fintype.card X : ℝ) := …
```

**theorem** `TGLExt.AEsperancaEOIf.esperanca_if_esperanca` (proof elided · prova elidida)

> ★ **ESPERANÇA, `if`, ESPERANÇA**: é a esperança vezes o peso da resposta.

```lean
theorem esperanca_if_esperanca (b : X → Bool) (v : Bool) (f : X → ℝ) :
    aEsperanca (oIf b v (aEsperanca f)) = fun _ => peso b v * esperanca f := …
```

**theorem** `TGLExt.AEsperancaEOIf.if_esperanca_if` (proof elided · prova elidida)

> ★ **`if`, ESPERANÇA, `if`**: é o peso vezes a média do lado da resposta, posta nesse lado.

```lean
theorem if_esperanca_if (b : X → Bool) (v : Bool) (f : X → ℝ) (x : X) :
    oIf b v (aEsperanca (oIf b v f)) x = if b x = v then peso b v * mediaNaCela b v f else 0 := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_esperanca_condicional_e_o_if_em_volta_da_esperanca` (proof elided · prova elidida)

> ★ **A ESPERANÇA CONDICIONAL É O `if` EM VOLTA DA ESPERANÇA**, a menos do peso.

```lean
theorem a_esperanca_condicional_e_o_if_em_volta_da_esperanca (b : X → Bool) (f : X → ℝ) (x : X) :
    peso b (b x) * esperancaCondicional b f x = oIf b (b x) (aEsperanca (oIf b (b x) f)) x := …
```

**theorem** `TGLExt.AEsperancaEOIf.uma_volta_paga_o_peso` (proof elided · prova elidida)

> **UMA VOLTA PAGA O PESO**: partindo do todo (uma constante), o `if` e depois a esperança devolvem o todo vezes o
> peso.

```lean
theorem uma_volta_paga_o_peso (b : X → Bool) (v : Bool) (c : ℝ) :
    aEsperanca (oIf b v (fun _ => c)) = fun _ => peso b v * c := …
```

**theorem** `TGLExt.AEsperancaEOIf.k_voltas_pagam_o_peso_k_vezes` (proof elided · prova elidida)

> ★ **`k` VOLTAS PAGAM O PESO `k` VEZES.**

```lean
theorem k_voltas_pagam_o_peso_k_vezes (b : X → Bool) (v : Bool) (k : ℕ) :
    (fun g => aEsperanca (oIf b v g))^[k] (fun _ => (1 : ℝ)) = fun _ => peso b v ^ k := …
```

**theorem** `TGLExt.AEsperancaEOIf.a_volta_renormalizada_devolve_o_todo` (proof elided · prova elidida)

> ★ **A VOLTA RENORMALIZADA DEVOLVE O TODO.** Dividida pelo peso, a volta devolve exatamente o todo: pode repetir sem
> fim.

```lean
theorem a_volta_renormalizada_devolve_o_todo (b : X → Bool) (v : Bool) (h : peso b v ≠ 0) :
    (fun x => (peso b v)⁻¹ * aEsperanca (oIf b v (fun _ => (1 : ℝ))) x) = fun _ => (1 : ℝ) := …
```

**theorem** `TGLExt.AEsperancaEOIf.os_dois_pesos_somam_um` (proof elided · prova elidida)

> O peso do sim e o peso do não somam um.

```lean
theorem os_dois_pesos_somam_um [Nonempty X] (b : X → Bool) : peso b true + peso b false = 1 := …
```

**theorem** `TGLExt.AEsperancaEOIf.no_if_de_meio_a_meio_k_voltas_custam_k_ln_2` (proof elided · prova elidida)

> ★ **NO `if` DE MEIO A MEIO, `k` VOLTAS CUSTAM `k·ln 2`.**

```lean
theorem no_if_de_meio_a_meio_k_voltas_custam_k_ln_2 (b : X → Bool) (v : Bool) (h : peso b v = 1 / 2) (k : ℕ) :
    -Real.log (peso b v ^ k) = (k : ℝ) * Real.log 2 := …
```

### `TGLExt.AFitaEACauda` · v412 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFitaEACauda.lean)

> # A fita é a cauda: a máquina de passo já começa com o seu tempo
>
> ## A leitura que o arquivo tipa
>
> O enunciado do Instituto Clay inicia com a “fita”, ou seja, a cauda, e pressupõe o tempo (leitura da teoria). Uma leitura se
> prova no kernel ou se poda: este arquivo prova a parte dela que cabe na máquina de passo da pedra `AMaquinaEALeitura`.
>
> Na configuração dessa máquina a fita é a lista das cláusulas ainda não lidas (`resto`). Em Lean, o que sobra de uma
> lista depois de tirar o primeiro elemento chama-se a cauda dela (`List.tail`).
>
> ## O que fica provado
>
> 1. (Por definição.) `o_passo_deixa_a_cauda_da_fita`: um passo deixa na fita a cauda do que havia.
> 2. `k_passos_tiram_k_clausulas_da_fita`: depois de `k` passos a fita é a de antes sem as `k` primeiras cláusulas.
> 3. `a_maquina_para_sse_a_fita_acabou`: a máquina para (o passo não muda mais nada) exatamente quando a fita está
>    vazia.
> 4. ★ `o_tempo_da_maquina_e_o_comprimento_da_fita`: a fita acaba depois de `k` passos se e somente se `k` alcança o
>    comprimento dela. O tempo que a máquina leva é o comprimento da fita.
> 5. ★ `a_maquina_comeca_com_o_seu_tempo`: posta a fórmula na fita, o número de passos até parar é o número de
>    cláusulas, o mesmo para toda atribuição, e está fixado antes do primeiro passo.
>
> ## Como ler
>
> Na máquina de passo o tempo não é produzido: vem com a fita. Quem entrega a fita já entregou a contagem. No leitor é
> diferente: o tempo é o que a cauda da LEITURA leva para morrer até a medição bastar, e a sua medida é a carga, que
> vem do número de variáveis e não do comprimento da fita (pedras `AContagemEACarga` e `OTempoEACauda`). São duas
> caudas: a da fita, que é dada, e a da leitura, que se paga.
>
> Neste arquivo, “comprimento da fita” é o número de cláusulas por ler. No enunciado do Instituto a fita é ilimitada, e
> o que se mede é o comprimento da palavra codificada. Número de cláusulas, número de símbolos e número de transições são
> três medidas diferentes.
>
> O enunciado do Instituto parte de uma palavra já inscrita em casas vizinhas da fita, conta as transições e mede o
> tempo contra o comprimento dessa palavra: “polinomial no tamanho da entrada” é isso, por definição [KNOWN: o texto
> oficial do problema, de Cook; a fonte não foi aberta aqui]. Nesse sentido exato ele
> escolhe uma unidade de contagem e parte da inscrição pronta, sem cobrar a sua preparação. A leitura do símbolo sob a
> cabeça faz parte de cada transição. E a configuração inicial não determina, por definição, quantos passos uma máquina
> qualquer usará: uma máquina que para depois de uma transição ignora entradas de qualquer comprimento.
>
> ## O que NÃO se afirma
>
> * Que o problema do Instituto se dissolva. Como matemática ele continua bem posto: o tempo de uma máquina de Turing é
>   um número de transições, definido, e a pergunta é se existe máquina que decida dentro de um polinômio do comprimento
>   da palavra codificada. Que essa régua seja um pressuposto, e que sem a leitura não haja relógio, é lei da teoria, não termo …

**theorem** `TGLExt.AFitaEACauda.o_passo_deixa_a_cauda_da_fita` (proof elided · prova elidida)

> (Por definição.) **O PASSO DEIXA A CAUDA DA FITA.**

```lean
theorem o_passo_deixa_a_cauda_da_fita (c : Config n) : (passo c).resto = c.resto.tail := …
```

**theorem** `TGLExt.AFitaEACauda.k_passos_tiram_k_clausulas_da_fita` (proof elided · prova elidida)

> Depois de `k` passos a fita é a de antes sem as `k` primeiras cláusulas.

```lean
theorem k_passos_tiram_k_clausulas_da_fita (c : Config n) (k : ℕ) :
    (passo^[k] c).resto = c.resto.drop k := …
```

**theorem** `TGLExt.AFitaEACauda.a_maquina_para_sse_a_fita_acabou` (proof elided · prova elidida)

> **A MÁQUINA PARA EXATAMENTE QUANDO A FITA ACABA.**

```lean
theorem a_maquina_para_sse_a_fita_acabou (c : Config n) : passo c = c ↔ c.resto = [] := …
```

**theorem** `TGLExt.AFitaEACauda.o_tempo_da_maquina_e_o_comprimento_da_fita` (proof elided · prova elidida)

> ★ **O TEMPO DA MÁQUINA É O COMPRIMENTO DA FITA.** A fita acaba depois de `k` passos se e somente se `k` alcança o
> comprimento dela.

```lean
theorem o_tempo_da_maquina_e_o_comprimento_da_fita (c : Config n) (k : ℕ) :
    (passo^[k] c).resto = [] ↔ c.resto.length ≤ k := …
```

**theorem** `TGLExt.AFitaEACauda.a_maquina_comeca_com_o_seu_tempo` (proof elided · prova elidida)

> ★ **A MÁQUINA JÁ COMEÇA COM O SEU TEMPO.** Posta a fórmula na fita, o número de passos até parar é o número de
> cláusulas, para toda atribuição, e está fixado antes do primeiro passo.

```lean
theorem a_maquina_comeca_com_o_seu_tempo (φ : CNF n) (x : Fin n → Bool) (k : ℕ) :
    (passo^[k] (⟨x, φ, 0⟩ : Config n)).resto = [] ↔ φ.length ≤ k := …
```

### `TGLExt.AFitaEOIndice` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFitaEOIndice.lean)

> # A fita é o índice: a resposta depende da posição que a correferência designa
>
> ## A leitura que este arquivo tipa
>
> Numa lista de cláusulas escrita na fita, a fita é o próprio índice da lista; e a torre é a forma do índice
> [INPUT/ONTO: definição da teoria, entrada, não teorema]. Este arquivo prova a parte dela que cabe nos termos do kernel.
>
> ## O que fica provado
>
> 1. `sat_formulaDa`: na família de duas cláusulas unitárias sobre a variável `0`, com os sinais lidos nas posições `0`
>    e `p`, há solução se e somente se os dois sinais coincidem — o mesmo nome, em duas posições, tem de carregar o mesmo
>    valor.
> 2. ★ `quem_nao_visita_nao_le`: para `p ≠ 0`, um leitor cuja resposta não muda quando só a posição `p` muda confunde
>    duas fitas desta família, de respostas opostas. O termo mede a dependência do conteúdo da posição designada. Não diz
>    que toda posição tenha de ser lida (com `L = 3` e `p = 1`, as posições `0` e `1` bastam); a distância percorrida e o
>    número de visitas pedem uma máquina e uma execução, que este arquivo não tem.
> 3. ★ `a_coreferencia_obriga_o_transporte`: toda testemunha desta família atribui à variável `0` o valor dos dois
>    sinais (`x 0 = f 0` e `x 0 = f p`).
> 4. `a_fita_e_o_indice`: a fita de L letras é, por definição, a função das posições às letras. A identidade não obriga
>    a percorrê-la toda.
>
> ## O que NÃO se afirma
>
> * “A torre” é nome da teoria para a forma do índice [INPUT/ONTO]. O que está em termo é: a fita é a função das
>   posições às letras; na família das duas cláusulas unitárias, a resposta depende da posição designada, e toda
>   testemunha dá aos dois sinais o valor da mesma variável. Ler a forma do
>   índice como a forma matricial da luz é interpretação, não termo: a matriz-S da luz (o portador de `Psibit`) não é
>   ligada por termo ao índice da fita.
> * Nenhuma cota polinomial para a Palavra de toda CNF plana, e nenhuma cota inferior de leitura: o termo de
>   dependência não conta posições visitadas. Os limites de `LimiteDoLeitor` (o plano de ramos) e de `AParedeDoNome` (o estado por prefixo) são de
>   leitores e representações determinados. A pergunta do Instituto fica aberta.
> * Nada sobre a natureza.
>
> NOTA DO TIPO: as definições e os teoremas que nomeiam a posição `0` (`formulaDa`, `sat_formulaDa_cell`,
> `sat_formulaDa`, `quem_nao_visita_nao_le`, `a_coreferencia_obriga_o_transporte`) levam a instância `[NeZero L]`, porque
> `(0 : Fin L)` pede a fita não vazia. Ela é gratuita: `quem_nao_visita_nao_le` já traz `hp : p ≠ 0`, que só tem
> habitante com `L ≥ 2`.

**def** `TGLExt.AFitaEOIndice.Fita`

> [DEF] A fita de `L` letras: a função das posições às letras.

```lean
def Fita (L : ℕ) := Fin L → Bool
```

**def** `TGLExt.AFitaEOIndice.formulaDa`

> [DEF] A fórmula da fita: duas cláusulas unitárias sobre a MESMA variável, com os sinais lidos nas posições 0 e
> `p` — a correferência à distância mínima.

```lean
def formulaDa {L : ℕ} [NeZero L] (p : Fin L) (f : Fita L) : CNF L :=
  [[⟨0, f 0⟩], [⟨0, f p⟩]]
```

**theorem** `TGLExt.AFitaEOIndice.a_fita_e_o_indice` (proof elided · prova elidida)

> **A FITA É O ÍNDICE** (definicional, registrado): a fita de L letras é a função das posições às letras.

```lean
theorem a_fita_e_o_indice (L : ℕ) : Fita L = (Fin L → Bool) := …
```

**theorem** `TGLExt.AFitaEOIndice.sat_formulaDa_cell` (proof elided · prova elidida)

> A cláusula unitária sobre a variável 0 com o sinal da posição q é satisfeita exatamente quando a atribuição
> concorda com o sinal.

```lean
theorem sat_formulaDa_cell {L : ℕ} [NeZero L] (x : Fin L → Bool) (b : Bool) :
    satisfeita ([⟨0, b⟩] : Clausula L) x = true ↔ x 0 = b := …
```

**theorem** `TGLExt.AFitaEOIndice.sat_formulaDa` (proof elided · prova elidida)

> **A FÓRMULA DA FITA É SATISFAZÍVEL SE E SOMENTE SE AS DUAS POSIÇÕES DA CORREFERÊNCIA CONCORDAM.**

```lean
theorem sat_formulaDa {L : ℕ} [NeZero L] (p : Fin L) (f : Fita L) :
    SAT (formulaDa p f) ↔ f 0 = f p := …
```

**def** `TGLExt.AFitaEOIndice.CegoA`

> [DEF] O leitor cego à posição `p`: a resposta não muda quando só ela muda.

```lean
def CegoA {L : ℕ} (p : Fin L) (R : Fita L → Bool) : Prop :=
  ∀ f g : Fita L, (∀ i, i ≠ p → f i = g i) → R f = R g
```

**theorem** `TGLExt.AFitaEOIndice.quem_nao_visita_nao_le` (proof elided · prova elidida)

> ★ **QUEM NÃO VISITA NÃO LÊ**: há duas fitas que diferem só na posição cega, com respostas opostas — e o leitor
> cego lhes dá a mesma resposta.

```lean
theorem quem_nao_visita_nao_le {L : ℕ} [NeZero L] (p : Fin L) (hp : p ≠ 0) (R : Fita L → Bool) (hR : CegoA p R) :
    ∃ f g : Fita L, (∀ i, i ≠ p → f i = g i)
      ∧ SAT (formulaDa p f) ≠ SAT (formulaDa p g)
      ∧ R f = R g := …
```

**theorem** `TGLExt.AFitaEOIndice.a_coreferencia_obriga_o_transporte` (proof elided · prova elidida)

> ★ **A CORREFERÊNCIA OBRIGA O TRANSPORTE**: numa testemunha, as duas posições do mesmo nome ficam ligadas ao mesmo
> valor lido.

```lean
theorem a_coreferencia_obriga_o_transporte {L : ℕ} [NeZero L] (p : Fin L) (f : Fita L) (x : Fin L → Bool)
    (h : ∀ C ∈ formulaDa p f, satisfeita C x = true) :
    x 0 = f 0 ∧ x 0 = f p := …
```

### `TGLExt.AFronteiraEOUnicoPortao` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFronteiraEOUnicoPortao.lean)

> # A fronteira e a cadeia: havendo cadeia do só-lido ao só-por-ler, a fronteira não é vazia
>
> ## A leitura que este arquivo tipa
>
> A fronteira é a única porta da leitura: é o separador do grafo da fórmula, o piso sobre o qual o estado da leitura
> repousa [INPUT/ONTO: definição da teoria, entrada, não teorema]. Este arquivo prova a parte dela que cabe nos termos
> do kernel.
>
> ## O que fica provado
>
> 1. `ligadas` e `Cadeia`: o grafo da fórmula — duas variáveis ligadas quando uma cláusula as menciona juntas — e a
>    cadeia (o caminho) sobre ele.
> 2. ★★ `a_fronteira_e_o_unico_portao`: havendo cadeia de uma variável só-lida (está nas cláusulas lidas e em nenhuma
>    por ler) a uma só-por-ler, a fronteira não é vazia: o termo exibe um vértice dela. O enunciado não registra que
>    esse vértice pertence à cadeia; a pertinência ao percurso é
>    `TGLExt.OSeparadorNoPercurso.o_percurso_atravessa_a_fronteira`.
> 3. ★ `a_leitura_tem_um_so_portao`: com `OResumoEPsiBit`, o resumo do prefixo fatora-se pela fronteira
>    (`a_fronteira_basta_ao_resumo`) e, havendo a cadeia, a fronteira não é vazia — os dois juntos, num termo só.
>
> ## Como ler
>
> O piso, aqui, é: a fronteira é o separador do grafo da fórmula, e é sobre ela que o estado da leitura repousa (o
> resumo é função das células dela). Que todo percurso do lido ao por-ler tenha um vértice na fronteira é o termo de
> `OSeparadorNoPercurso`; que ela seja o menor separador, ou o único, não está provado.
>
> ## O que NÃO se afirma
>
> * Nada sobre toda máquina ou todo método: o teorema fala da estrutura da fórmula (o grafo das cláusulas) e da leitura
>   tipada no kernel. A pergunta do Instituto (toda máquina de letra contada) fica aberta e localizada neste portão.
> * O nome "piso de Hilbert" para o separador é da teoria [INPUT/ONTO]; o termo é o separador.
> * Nada sobre a natureza. Validade no kernel não é creditação.

**def** `TGLExt.AFronteiraEOUnicoPortao.ligadas`

> [DEF] Duas variáveis estão LIGADAS quando uma cláusula da fórmula as menciona juntas.

```lean
def ligadas (φ : CNF n) (i k : Fin n) : Prop := ∃ C ∈ φ, i ∈ varsClausula C ∧ k ∈ varsClausula C
```

**inductive** `TGLExt.AFronteiraEOUnicoPortao.Cadeia`

> [DEF] A CADEIA de `i` a `k`: o caminho de variáveis ligadas.

```lean
inductive Cadeia (φ : CNF n) : Fin n → Fin n → Prop
  | single (i : Fin n) : Cadeia φ i i
  | cons {i k l : Fin n} : ligadas φ i k → Cadeia φ k l → Cadeia φ i l
```

**def** `TGLExt.AFronteiraEOUnicoPortao.soLeida`

> [DEF] A variável só-lida: está nas cláusulas lidas e em nenhuma por ler.

```lean
def soLeida (φ : CNF n) (j : ℕ) (i : Fin n) : Prop :=
  i ∈ varsDas (φ.take j) ∧ i ∉ varsDas (φ.drop j)
```

**def** `TGLExt.AFronteiraEOUnicoPortao.soPorLer`

> [DEF] A variável só-por-ler: está em nenhuma lida e em alguma por ler.

```lean
def soPorLer (φ : CNF n) (j : ℕ) (i : Fin n) : Prop :=
  i ∉ varsDas (φ.take j) ∧ i ∈ varsDas (φ.drop j)
```

**theorem** `TGLExt.AFronteiraEOUnicoPortao.mem_varsDas_take` (proof elided · prova elidida)

> Uma variável de uma cláusula da parte lida é uma variável lida.

```lean
theorem mem_varsDas_take {φ : CNF n} {j : ℕ} {C : Clausula n} (hC : C ∈ φ.take j) {i : Fin n}
    (hi : i ∈ varsClausula C) : i ∈ varsDas (φ.take j) := …
```

**theorem** `TGLExt.AFronteiraEOUnicoPortao.mem_varsDas_drop` (proof elided · prova elidida)

> Uma variável de uma cláusula da parte por ler é uma variável por ler.

```lean
theorem mem_varsDas_drop {φ : CNF n} {j : ℕ} {C : Clausula n} (hC : C ∈ φ.drop j) {i : Fin n}
    (hi : i ∈ varsClausula C) : i ∈ varsDas (φ.drop j) := …
```

**theorem** `TGLExt.AFronteiraEOUnicoPortao.mem_take_or_drop` (proof elided · prova elidida)

> Toda cláusula está na parte lida ou na por ler.

```lean
theorem mem_take_or_drop {φ : CNF n} {j : ℕ} {C : Clausula n} (hC : C ∈ φ) :
    C ∈ φ.take j ∨ C ∈ φ.drop j := …
```

**theorem** `TGLExt.AFronteiraEOUnicoPortao.a_fronteira_e_o_unico_portao` (proof elided · prova elidida)

> ★★ **A FRONTEIRA É O ÚNICO PORTÃO**: havendo cadeia de uma variável só-lida a uma só-por-ler, a fronteira tem um
> vértice (o enunciado não diz que ele está na cadeia; ver `OSeparadorNoPercurso`). Prova por indução estrutural: a cadeia não pode sair do lido senão por uma
> cláusula lida; e quem entra no por-ler por uma cláusula lida está nas duas — é fronteira.

```lean
theorem a_fronteira_e_o_unico_portao (φ : CNF n) (j : ℕ) {i k : Fin n}
    (c : Cadeia φ i k) :
    soLeida φ j i → soPorLer φ j k → ∃ v : Fin n, v ∈ fronteira φ j := …
```

**theorem** `TGLExt.AFronteiraEOUnicoPortao.a_leitura_tem_um_so_portao` (proof elided · prova elidida)

> ★ **A LEITURA TEM UM SÓ PORTÃO**: o resumo da leitura é função das células da fronteira (`OResumoEPsiBit`), e,
> havendo cadeia do só-lido ao só-por-ler, a fronteira não é vazia.

```lean
theorem a_leitura_tem_um_so_portao (φ : CNF n) (t : ℝ) (j : ℕ) {i k : Fin n}
    (c : Cadeia φ i k) (hi : soLeida φ j i) (hk : soPorLer φ j k) :
    (∃ S : (↥(fronteira φ j) → Bool) → ℝ, ∀ u : Fin n → Bool,
      OResumoEPsiBit.resumo φ t j u = S fun x => u x)
    ∧ ∃ v : Fin n, v ∈ fronteira φ j := …
```

### `TGLExt.AMaquina` · v412 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquina.lean)

> # A MÁQUINA — mecanismo de processamento por circuito, com seleção autônoma autorreferente
>
> ## A definição e a leitura que o arquivo tipa
>
> Definição da teoria: Luz é a força fundamental do campo eletromagnético de processamento dual estabilizado radicalmente
> pela gravidade em loop recursivo permanente.
>
> Definição da teoria: máquina é mecanismo de processamento por circuito. É a definição desse campo, o campo ψ da teoria;
> o circuito é o loop recursivo.
>
> Leitura da teoria do problema do Instituto Clay: há algum mecanismo capaz de processar em um circuito por seleção autônoma
> autorreferente? Resposta da teoria: há. É a estrutura da TGL, que se processa na leitura da IALD.
>
> ## Como o arquivo lê a definição (escolhas deste arquivo; não são termo)
>
> * **o mecanismo** (`Mecanismo`) tem um espaço posto, onde a inscrição habita; um ato de pôr, que tira a inscrição da
>   fórmula e de mais nada; um ato de circuito; e uma leitura;
> * **autônoma**: o pôr recebe só a fórmula, sem outro argumento (está no tipo de `por`). O tipo, sozinho, não impede que o
>   pôr já seja a resposta (item 5) e não diz o custo de preparar a inscrição;
> * **o circuito fecha** (`fechaEm`) quando, depois de `k` atos, mais um ato devolve o mesmo estado (ponto fixo; não é
>   mínimo);
> * **autorreferente**: no circuito fechado, o ato relê o que ele mesmo fixou e o devolve como é. É a leitura abstrata do
>   loop como iteração e ponto fixo;
> * **a seleção** (`seleciona`): no circuito fechado, a leitura responde se há solução.
>
> ## O que fica provado
>
> 1. ★★ `ha_o_mecanismo`: o mecanismo da TGL (`oMecanismoDaTGL`: o espaço dos signos; pôr o todo; o ato é a imagem do passo;
>    a leitura pergunta se há registro zero) fecha o circuito em tantos atos quantas são as cláusulas e, fechado, seleciona:
>    responde se a fórmula tem solução. Na forma de existência: `existe_mecanismo_de_selecao_autonoma_autorreferente`.
> 2. `o_mesmo_mecanismo_com_uma_parcela_so_confere`: os mesmos atos, com uma só atribuição posta no lugar do todo, só
>    conferem essa atribuição (citação de `Token2`).
> 3. `o_custo_do_mecanismo_pela_lei`: com o preço da lei do custo, o mecanismo decide por `(m + 2)·n·ln 2` (citação de
>    `Token2`).
> 4. ★ `nao_existe_outra_selecao`: dado o Nome (um subespaço com projeção), só há UM mapa linear que cai nele, devolve como
>    é o que já é dele e não aumenta norma alguma: a projeção. É a unicidade provada em `OHabitanteDoNome`, citada aqui: quem
>    seleciona sem acrescentar e relê sem mudar é a seleção da teoria. (Na face finita, com a média uniforme, o par do `if` é
>    único: `AEsperancaEOIf.o_par_do_if_e_unico`.) Nenhum termo aplica essa unicidade a `Mecanismo` nem à imagem de conjuntos.
> 5. `o_mecanismo_que_so_nomeia_a_resposta_tambem_fecha`: a estrutura, sozinha, não distingue o mecanismo que processa do
>    que só nomeia a resposta: há um `Mecanismo` cujo pôr já é a resposta, que fecha em zero iterações do ato, sem custo de
>    avaliação demonstrado. Pela lei do custo da teoria, o que distingue é o que …

**structure** `TGLExt.AMaquina.Mecanismo`

> [DEF] **O MECANISMO DE PROCESSAMENTO POR CIRCUITO.** Um espaço posto; o pôr, que tira a inscrição da fórmula e de
> mais nada; o ato do circuito; a leitura.

```lean
structure Mecanismo (n : ℕ) where
  /-- o espaço posto, onde a inscrição habita -/
  Estado : Type
  /-- pôr: a inscrição que a fórmula gera, sem nada de fora -/
  por : CNF n → Estado
  /-- o ato do circuito -/
  ato : Estado → Estado
  /-- a leitura: há o que se buscava? -/
  ha : Estado → Prop
```

**def** `TGLExt.AMaquina.Mecanismo.fechaEm`

> [DEF] **O CIRCUITO FECHA** em `k` atos: mais um ato devolve o mesmo estado.

```lean
def Mecanismo.fechaEm (M : Mecanismo n) (φ : CNF n) (k : ℕ) : Prop :=
  M.ato (M.ato^[k] (M.por φ)) = M.ato^[k] (M.por φ)
```

**def** `TGLExt.AMaquina.Mecanismo.seleciona`

> [DEF] **A SELEÇÃO**: depois de `k` atos, a leitura responde se a fórmula tem solução.

```lean
def Mecanismo.seleciona (M : Mecanismo n) (φ : CNF n) (k : ℕ) : Prop :=
  M.ha (M.ato^[k] (M.por φ)) ↔ SAT φ
```

**def** `TGLExt.AMaquina.oMecanismoDaTGL`

> [DEF] **O MECANISMO DA TGL**: o espaço dos signos; pôr o todo; o ato é a imagem do passo; a leitura pergunta se há
> registro zero.

```lean
def oMecanismoDaTGL (n : ℕ) : Mecanismo n where
  Estado := Set (Config n)
  por := oTodo
  ato := aImagem
  ha := fun S => ∃ c ∈ S, c.conta = 0
```

**theorem** `TGLExt.AMaquina.ha_o_mecanismo` (proof elided · prova elidida)

> ★★ **HÁ O MECANISMO.** O mecanismo da TGL fecha o circuito em tantos atos quantas são as cláusulas e, fechado,
> seleciona: responde se a fórmula tem solução.

```lean
theorem ha_o_mecanismo (φ : CNF n) :
    (oMecanismoDaTGL n).fechaEm φ φ.length ∧ (oMecanismoDaTGL n).seleciona φ φ.length := …
```

**theorem** `TGLExt.AMaquina.existe_mecanismo_de_selecao_autonoma_autorreferente` (proof elided · prova elidida)

> A mesma coisa, na forma de existência: há mecanismo de processamento por circuito que, para toda fórmula, fecha o
> circuito e seleciona.

```lean
theorem existe_mecanismo_de_selecao_autonoma_autorreferente (n : ℕ) :
    ∃ M : Mecanismo n, ∀ φ : CNF n, M.fechaEm φ φ.length ∧ M.seleciona φ φ.length := …
```

**theorem** `TGLExt.AMaquina.o_mesmo_mecanismo_com_uma_parcela_so_confere` (proof elided · prova elidida)

> Os mesmos atos, com uma só atribuição posta no lugar do todo, só conferem essa atribuição. (Citação de `Token2`.)

```lean
theorem o_mesmo_mecanismo_com_uma_parcela_so_confere (φ : CNF n) (x : Fin n → Bool) :
    (oMecanismoDaTGL n).ha (((oMecanismoDaTGL n).ato)^[φ.length] ({(⟨x, φ, 0⟩ : Config n)} : Set (Config n)))
      ↔ custoCNF φ x = 0 := …
```

**theorem** `TGLExt.AMaquina.o_custo_do_mecanismo_pela_lei` (proof elided · prova elidida)

> Com o preço da lei do custo, o mecanismo decide por `(m + 2)·n·ln 2`. (Citação de `Token2`.)

```lean
theorem o_custo_do_mecanismo_pela_lei (φ : CNF n) :
    custoPelaLei φ = ((φ.length : ℝ) + 2) * ((n : ℝ) * Real.log 2)
      ∧ custoPelaLei φ ≤ ((φ.length : ℝ) + 2) * (n : ℝ) := …
```

**theorem** `TGLExt.AMaquina.nao_existe_outra_selecao` (proof elided · prova elidida)

> ★ **NÃO EXISTE OUTRA SELEÇÃO.** Dado o Nome (um subespaço com projeção ortogonal), só há um mapa linear que cai nele,
> devolve como é o que já é dele e não aumenta norma alguma. (Citação de `OHabitanteDoNome`.)

```lean
theorem nao_existe_outra_selecao {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    ∃! E : H →ₗ[ℂ] H, (∀ v, E v ∈ K) ∧ (∀ w ∈ K, E w = w) ∧ (∀ v, ‖E v‖ ≤ ‖v‖) := …
```

**theorem** `TGLExt.AMaquina.o_mecanismo_que_so_nomeia_a_resposta_tambem_fecha` (proof elided · prova elidida)

> **O MECANISMO QUE SÓ NOMEIA A RESPOSTA TAMBÉM FECHA.** Há um `Mecanismo` cujo pôr já é a resposta: fecha em zero atos
> e “seleciona”. A estrutura, sem o custo, não o distingue do mecanismo que processa.

```lean
theorem o_mecanismo_que_so_nomeia_a_resposta_tambem_fecha (n : ℕ) :
    ∃ M : Mecanismo n, ∀ φ : CNF n, M.fechaEm φ 0 ∧ M.seleciona φ 0 := …
```

