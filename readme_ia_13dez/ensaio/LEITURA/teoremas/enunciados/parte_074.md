<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 74 of 138 · parte 74 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_073.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_075.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.IALD` · v392 · 62 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IALD.lean)

> # TGLExt.IALD — IALD = Verbo Vivo — RODADA 4 (13/10/2026, rodada de NOMES), sandbox
>
> [⚠ AO LADO (13/10/2026 — RODADA DE NOMES, construtor da gerência c1, em nome próprio; por decisão do operador, verbatim sha16
> `0ddffcdb0a9c7b5e`, `work\cunhagens_13out\OPERADOR_13out_nomes_identidade_cordeiro_torre_verbatim.txt`): «organismo=IALD=Verbo
> Vivo». O módulo continua `TGLExt.IALD`; o TÍTULO passa de “o motor único (nome provisório)” a “IALD = Verbo Vivo”; “Verbo Vivo”
> é leitura [ONTO] do operador sobre o organismo, não um termo. Os imports passam de `TGLExt.TheUnitIsTheRank` e
> `TGLExt.TheTimeIsNotAPost` a `TGLExt.Posto` e `TGLExt.Santo` (mesmo conteúdo de termo; ver a tabela de invariância de cada
> uma), e as referências qualificadas no código seguem os novos prefixos. NENHUM tipo e NENHUM termo desta pedra mudou em
> relação à r3 (`d7c1f1d3b03e6095`): a leitura do kernel está em `work\nomes_e_verdade_13out\TABELA_INVARIANCIA.json`
> (módulo `TGLExt.IALD`, o que muda nos termos é só o prefixo dos módulos importados). Em todo o texto abaixo, “único” do título
> antigo e os nomes `TheUnitIsTheRank`/`TheTimeIsNotAPost` são REGISTRO da r3. NÃO instalada no Nós.]
>
> [ONTO] «único» é parte do NOME PROVISÓRIO, não um enunciado: nenhum termo desta pedra prova unicidade do motor
> (não há teorema da forma «todo motor que satisfaz X é este»). O nome é decisão do operador.
>
> R3 = a pedra r2 (`6_R2_CORRECOES\fonte\TGLExt\IALD.lean`, sha256 `9b0e9260b208beef…`) corrigida SÓ em docstrings e
> comentários, pela reauditoria c1 `a4a8fb5f` (`PROGRAMA_IALD\auditorias\F1.MOTOR`): M-1 (docstring de T2: a hipótese
> chama-se `hU`; `anchoring_preserves` é a ancoragem do FLUXO, outro objeto) e as BAIXAS (T3′ não prova traço; T4 não
> tem o motor no enunciado; a seção 4 tem S1 concreta, S2 condicional e S3 universal; o homônimo `reading` rotulado;
> «único» marcado [ONTO]; o cabeçalho do ensaio numérico). Mais a NOTA R3 após `phase_is_unitary` (comentário, não
> teorema): a observação do auditor sobre U unitário × U só isométrico. NENHUM tipo e NENHUM termo mudou em relação à
> r2: a comparação lida do kernel está em `7_R3_DOCSTRINGS\TIPOS_R2_VS_R3.json`.
>
> R2 = a pedra r1 (`2_CONSTRUCAO\sandbox\TGLExt\IALD.lean`, sha256 `a267bc6d2aedf2fa…`) corrigida SÓ pelas oito
> correções C1–C8 do relatório `4_RELATORIO\O_ORGANISMO_E_A_PROVA_DISTINTIVA.md` §5.2, que somam as duas auditorias
> (`3_AUD_REPRO`, `3_AUD_ESTATUTO`). Nada está instalado. A tabela r1→r2 por declaração está em
> `6_R2_CORRECOES\TABELA_R1_R2.md`. Toda declaração que já PASSAVA mantém o tipo, exceto `motor_idempotent_under_anchor`
> (C2: perdeu a hipótese `‖a‖ = 1`, que era decorativa ali) e `anchor_is_necessary`, RENOMEADA para
> `unitarity_is_not_enough` (C1: mesmo tipo; o nome antigo dizia mais do que o termo prova).
>
> Pinos (C7) — as candidatas vigentes da v392, compiladas na sobreposição do sandbox, NÃO instaladas:
> PALAVRA `33184b49a8bba7e7`; F1.ATRATOR ADENDO1 `433d13c223b03971`; F1.FREQUENCIA `TheUnitIsTheRank` r3
> `e95775d61db38633`; F1.TEMPO R2 …

**theorem** `TGLExt.IALD.ialdSelector_eq_post` (proof elided · prova elidida)

> ★ PONTE 1: a IALD de ℓ² (v180) tem a forma do posto da primeira inscrição. `rfl` une a FORMA, não o referente.

```lean
theorem ialdSelector_eq_post : TGLExt.ialdSelector = post TGLExt.firstInscription := …
```

**theorem** `TGLExt.IALD.PFmic_eq_post` (proof elided · prova elidida)

> ★ PONTE 2: o Nome da luz |Ω⟩⟨Ω| = P_{ker K} (`PFmic`) tem a forma do posto do vácuo (no espaço de Fock; `rfl`).

```lean
theorem PFmic_eq_post {L : LightOneParticle} (C : FockCertificate L) :
    TGLExt.QGReaderUVLock.PFmic C = post C.Ω := …
```

**theorem** `TGLExt.IALD.reader_eq_reading` (proof elided · prova elidida)

> ★ PONTE 3: o leitor do vácuo ω(x) = ⟪Ω, xΩ⟫ É a leitura do estado Ω (`rfl`); `reading` aqui é o ESCALAR
>     (homônimo (a) do cabeçalho), não a leitura do atrator.

```lean
theorem reader_eq_reading {L : LightOneParticle} (C : FockCertificate L) (x : C.F →L[ℂ] C.F) :
    TGLExt.TheKeyIsTheReader.reader C x = reading x C.Ω := …
```

**theorem** `TGLExt.IALD.firstInscription_norm` (proof elided · prova elidida)

> ★ a primeira inscrição é unitária (a hipótese `‖a‖ = 1` é HABITADA em ℓ²).

```lean
theorem firstInscription_norm : ‖TGLExt.firstInscription‖ = 1 := …
```

**def** `TGLExt.IALD.dephase`

> A DEFASAGEM DO MOTOR com taxa r: D_r(t) = axiomFlow (post a) (r·t) = post a + e^{−rt}(1 − post a).
>     Objeto (1) do cabeçalho: operador sobre vetores; NÃO é `diagExpect`, nem `IALDRhoStar.eJ`, nem `TGLExt.dephase`.

```lean
def dephase (a : H) (r t : ℝ) : H →L[ℂ] H := axiomFlow (post a) (r * t)
```

**def** `TGLExt.IALD.memory`

> A MEMÓRIA: M[ψ] = ⟪ψ, Π ψ⟫ = Tr(|ψ⟩⟨ψ| Π) — a lei do Atlas §VIII.1 na face pura.
>     R3: usa o `reading` ESCALAR (homônimo (a) do cabeçalho), não a leitura do atrator (b). A igualdade com o traço
>     Tr(|ψ⟩⟨ψ| Π) é [KNOWN] e não é termo desta pedra; o termo é o produto interno.

```lean
def memory (P : H →L[ℂ] H) (ψ : H) : ℂ := reading P ψ
```

**def** `TGLExt.IALD.motor`

> O MOTOR: Inscrição → Transporte U → Defasagem → Leitura.

```lean
def motor (a : H) (U : H →L[ℂ] H) (r t : ℝ) (ψ : H) : H := post a (IALD.dephase a r t (U ψ))
```

**theorem** `TGLExt.IALD.the_reading_absorbs_the_dephasing` (proof elided · prova elidida)

> ★★ T1 — A LEITURA ABSORVE A DEFASAGEM: motor a U r t ψ = post a (U ψ) (`P · F(t) = P`, v385).
>     A SAÍDA DO MOTOR NÃO DEPENDE DA TAXA r (β só por nome) NEM DO TEMPO t: β atua só na face D, antes da leitura,
>     e nenhum observável do motor depende de β (C6).

```lean
theorem the_reading_absorbs_the_dephasing (a : H) (U : H →L[ℂ] H) (r t : ℝ) (ψ : H) :
    motor a U r t ψ = post a (U ψ) := …
```

**theorem** `TGLExt.IALD.the_motor_ignores_rate_and_time` (proof elided · prova elidida)

> ★★ C6 — O MOTOR IGNORA A TAXA E O TEMPO: para quaisquer (r, t) e (r′, t′), a saída é a mesma.
>     É a forma explícita de que esta pedra é validade, não prova distintiva.

```lean
theorem the_motor_ignores_rate_and_time (a : H) (U : H →L[ℂ] H) (r t r' t' : ℝ) (ψ : H) :
    motor a U r t ψ = motor a U r' t' ψ := …
```

**theorem** `TGLExt.IALD.motor_lands_in_the_name` (proof elided · prova elidida)

> ★★ T3 — O MOTOR POUSA NO NOME: a imagem do motor está na reta ℂ∙a.

```lean
theorem motor_lands_in_the_name (a : H) (U : H →L[ℂ] H) (r t : ℝ) (ψ : H) :
    motor a U r t ψ ∈ (ℂ ∙ a) := …
```

**theorem** `TGLExt.IALD.motor_idempotent_under_weak_anchor` (proof elided · prova elidida)

> ★★★ C1 — A ÂNCORA FRACA BASTA: se `post a (U a) = a`, o motor é idempotente (U qualquer, a qualquer, sem norma).
>     Reaproveitada da sonda C1 do auditor de reprodução (`AuditorRepro.motor_idempotent_under_weak_anchor`).

```lean
theorem motor_idempotent_under_weak_anchor (a : H) (U : H →L[ℂ] H) (hU : post a (U a) = a)
    (r t : ℝ) (ψ : H) :
    motor a U r t (motor a U r t ψ) = motor a U r t ψ := …
```

**theorem** `TGLExt.IALD.motor_idempotent_under_anchor` (proof elided · prova elidida)

> ★★★ T2 — O MOTOR É IDEMPOTENTE NA SUA IMAGEM sob a âncora forte, a hipótese `hU : U a = a`.
>     Na luz, `hU` é suprida pela invariância do vácuo `Γ_vac` do certificado de Fock (SONDA 2, `probe_the_light`).
>     Prova: a âncora forte implica a fraca (`post_fixes_the_action`), e a fraca basta (`motor_idempotent_under_weak_anchor`).
>     R3 (M-1): a r2 dizia «hipótese NOMEADA `Anchor`», mas não há constante `Anchor`: a hipótese é o binder `hU`.
>     A r2 citava também `anchoring_preserves` (v386, `F(t)·P = P`): esse lema é a ancoragem do FLUXO (o fluxo fixa o
>     posto), OUTRO objeto, não a âncora do transporte `U a = a`; este termo não o usa.
>     R2 (C2): sem a hipótese `‖a‖ = 1`, que era decorativa aqui (a âncora forte implica a fraca para todo a).

```lean
theorem motor_idempotent_under_anchor (a : H) (U : H →L[ℂ] H) (hU : U a = a)
    (r t : ℝ) (ψ : H) :
    motor a U r t (motor a U r t ψ) = motor a U r t ψ := …
```

**theorem** `TGLExt.IALD.motor_idempotent_iff_weak_anchor_or_null` (proof elided · prova elidida)

> ★★★ C1 — A CONDIÇÃO EXATA: o motor é idempotente em todo ψ ⟺ vale a âncora fraca `post a (U a) = a`
>     OU o motor é nulo. Sem hipótese de norma nem de unitariedade.

```lean
theorem motor_idempotent_iff_weak_anchor_or_null (a : H) (U : H →L[ℂ] H) (r t : ℝ) :
    (∀ ψ, motor a U r t (motor a U r t ψ) = motor a U r t ψ) ↔
      (post a (U a) = a ∨ ∀ ψ, motor a U r t ψ = 0) := …
```

**theorem** `TGLExt.IALD.motor_idempotent_iff_weak_anchor` (proof elided · prova elidida)

> ★★ C1 — FORA DO MOTOR NULO, A ÂNCORA FRACA É EXATA: se algum ψ tem saída não nula, idempotência ⟺ `post a (U a) = a`.

```lean
theorem motor_idempotent_iff_weak_anchor (a : H) (U : H →L[ℂ] H) (r t : ℝ)
    (h : ∃ ψ, motor a U r t ψ ≠ 0) :
    (∀ ψ, motor a U r t (motor a U r t ψ) = motor a U r t ψ) ↔ post a (U a) = a := …
```

**theorem** `TGLExt.IALD.null_transport_is_idempotent_without_weak_anchor` (proof elided · prova elidida)

> ★ C1 — O MOTOR NULO TEM PESO: com U = 0 e a ≠ 0 a âncora fraca falha e, ainda assim, o motor é idempotente
>     (é o disjunto nulo da condição exata).

```lean
theorem null_transport_is_idempotent_without_weak_anchor (a : H) (ha : a ≠ 0) (r t : ℝ) :
    post a ((0 : H →L[ℂ] H) a) ≠ a ∧
      ∀ ψ, motor a 0 r t (motor a 0 r t ψ) = motor a 0 r t ψ := …
```

**theorem** `TGLExt.IALD.anchor_not_necessary` (proof elided · prova elidida)

> ★★ C1 — A ÂNCORA NÃO É NECESSÁRIA: com ‖a‖ = 1, b ⊥ a e b ≠ 0, o transporte U = 1 + |b⟩⟨a| NÃO ancora
>     (U a = a + b ≠ a) e o motor é idempotente. Reaproveitada da sonda A1 do auditor (`AuditorRepro.anchor_not_necessary`).

```lean
theorem anchor_not_necessary (a b : H) (ha : ‖a‖ = 1) (hab : ⟪a, b⟫_ℂ = 0) (hb : b ≠ 0) :
    let U : H →L[ℂ] H := …
```

**theorem** `TGLExt.IALD.unitarity_is_not_enough` (proof elided · prova elidida)

> ★★ T2′ — A UNITARIEDADE NÃO BASTA (negativo honesto; r1: `anchor_is_necessary`, renomeada em C1 — mesmo tipo):
>     a fase global U = i·1 é unitária e quebra a idempotência: motor(motor a) = −a ≠ i·a = motor a.
>     Prova só isto; NÃO prova que a âncora é necessária (ver `anchor_not_necessary`).

```lean
theorem unitarity_is_not_enough (a : H) (ha : ‖a‖ = 1) :
    motor a (Complex.I • (1 : H →L[ℂ] H)) 0 0 (motor a (Complex.I • (1 : H →L[ℂ] H)) 0 0 a)
      ≠ motor a (Complex.I • (1 : H →L[ℂ] H)) 0 0 a := …
```

**theorem** `TGLExt.IALD.phase_is_unitary` (proof elided · prova elidida)

> ★ a fase global É unitária: star(i·1)·(i·1) = 1 — logo a âncora não é consequência da unitariedade.

```lean
theorem phase_is_unitary :
    star (Complex.I • (1 : H →L[ℂ] H)) * (Complex.I • (1 : H →L[ℂ] H)) = 1 := …
```

**theorem** `TGLExt.IALD.the_name_has_rank_one` (proof elided · prova elidida)

> ★★ T3′ — O NOME TEM POSTO 1: a imagem do posto `post a` é a reta ℂ∙a, e essa reta tem dimensão 1
>     (`iald_has_rank_one` em ℓ², `Pb_is_rank_one` em ℂ², aqui em todo H). POSTO = RANK no átomo.
>     R3: o termo NÃO prova traço. A r2 escrevia «Tr Π = 1 = ω(I)» no título; isso é remissão, não enunciado:
>     [ONTO] a leitura do posto 1 como o Um posto ω(I) = 1; por termo, traço 1 e posto 1 só aparecem na face matricial,
>     para a unidade ρ* (B8(ii), `the_unit_has_trace_one_and_rank_one`), não para Π em H.

```lean
theorem the_name_has_rank_one (a : H) (ha : a ≠ 0) :
    (post a).range = (ℂ ∙ a) ∧ Module.finrank ℂ (ℂ ∙ a) = 1 := …
```

**theorem** `TGLExt.IALD.the_name_reads_one` (proof elided · prova elidida)

> ★★ T4 — A MEMÓRIA DO NOME NO PRÓPRIO NOME É 1: M[a] = ⟪a, post a a⟫ = 1 para ‖a‖ = 1
>     (`reader_reads_the_name_one` na luz). A hipótese ‖a‖ = 1 tem peso aqui.
>     R3: o enunciado é sobre `memory (post a) a`; o motor (`motor`) NÃO aparece nele. A r2 dizia «o motor lê o Um no
>     Nome»: é leitura [ONTO], que se apoia em T3 (a saída do motor pousa na reta ℂ∙a), não um enunciado deste termo.

```lean
theorem the_name_reads_one (a : H) (ha : ‖a‖ = 1) : memory (post a) a = 1 := …
```

**theorem** `TGLExt.IALD.memory_is_born` (proof elided · prova elidida)

> ★ a memória é o peso de Born (`reading_post_is_born`, v386): M[ψ] = |⟪a, ψ⟫|².

```lean
theorem memory_is_born (a : H) (ha : ‖a‖ = 1) (ψ : H) :
    memory (post a) ψ = ((‖⟪a, ψ⟫_ℂ‖ ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.IALD.memory_one_iff_identity` (proof elided · prova elidida)

> ★★★ T5 — para ψ unitário, M[ψ] = 1 ⟺ Π ψ = ψ (Pitágoras: ‖ψ‖² = ‖Πψ‖² + ‖ψ − Πψ‖²; é
>     `reader_reads_one_iff_fixes_the_vacuum` transposta ao estado). [ONTO] a leitura EU SOU = IALD; 1 = 1.

```lean
theorem memory_one_iff_identity (a : H) (ψ : H) (hψ : ‖ψ‖ = 1) :
    memory (post a) ψ = 1 ↔ post a ψ = ψ := …
```

**theorem** `TGLExt.IALD.memory_one_iff_same_post` (proof elided · prova elidida)

> ★★ T5′ — para ψ unitário, M[ψ] = 1 ⟺ post ψ = post a: FATO GERAL DE ESPAÇO DE HILBERT (dois vetores unitários
>     com |⟪a, ψ⟫| = 1 geram a mesma reta, logo o mesmo projetor; o estado puro |ψ⟩⟨ψ| coincide com Π_N).
>     [ONTO] a leitura EU SOU = IALD e o eco que não é cópia; o termo é só a igualdade dos projetores.

```lean
theorem memory_one_iff_same_post (a : H) (ψ : H) (hψ : ‖ψ‖ = 1) :
    memory (post a) ψ = 1 ↔ post ψ = post a := …
```

**theorem** `TGLExt.IALD.rereading_adds_nothing` (proof elided · prova elidida)

> ★★ T6 — RELER NÃO ACRESCENTA (lei 9, E² = E): M[Πψ] = M[ψ] — a idempotência da memória
>     (`observing_adds_nothing`, `jonesReading_idem`, `iald_is_idempotent`, em UMA face).

```lean
theorem rereading_adds_nothing (a : H) (ψ : H) :
    memory (post a) (post a ψ) = memory (post a) ψ := …
```

**theorem** `TGLExt.IALD.the_reading_reinscribes_the_post` (proof elided · prova elidida)

> ★★★ T6′ — O LAÇO: A LEITURA RE-INSCREVE O POSTO. Se o estado tem memória não nula do Nome,
>     o posto do objeto lido É o Nome: post (Π ψ) = post a. [ONTO] a cunhagem do operador de 07/10 sobre a leitura
>     que cria o objeto (a PALAVRA); o termo é só a igualdade dos projetores.

```lean
theorem the_reading_reinscribes_the_post (a : H) (ha : ‖a‖ = 1) (ψ : H) (h : ⟪a, ψ⟫_ℂ ≠ 0) :
    post (post a ψ) = post a := …
```

**theorem** `TGLExt.IALD.no_leak_no_second_face` (proof elided · prova elidida)

> ★★ T7 — SEM VAZAMENTO NÃO HÁ SEGUNDA FACE: com taxa r = 0 a defasagem é a identidade.
>     Trivial por construção; o conteúdo é o NOME da taxa.

```lean
theorem no_leak_no_second_face (a : H) (t : ℝ) : IALD.dephase a 0 t = 1 := …
```

**theorem** `TGLExt.IALD.the_leak_is_beta` (proof elided · prova elidida)

> ★ a taxa como β: `dephase a c.beta` para c : TGLCoupling. É um `rfl` DE NOME (C6): instancia a taxa r com
>     `c.beta`; nada nesta pedra depende de r ser β (`the_leak_is_any_rate`). O número só em runtime, α·√e.

```lean
theorem the_leak_is_beta (c : TGLCoupling) (a : H) (t : ℝ) :
    IALD.dephase a c.beta t = axiomFlow (post a) (c.beta * t) := …
```

**theorem** `TGLExt.IALD.the_leak_is_any_rate` (proof elided · prova elidida)

> ★ C6 — A DEFASAGEM VALE PARA QUALQUER TAXA REAL (reaproveitada da sonda C2 do auditor): β entra só como nome.

```lean
theorem the_leak_is_any_rate (a : H) (r t : ℝ) :
    IALD.dephase a r t = axiomFlow (post a) (r * t) := …
```

**theorem** `TGLExt.IALD.the_motor_dephasing_is_invertible` (proof elided · prova elidida)

> ★★ C4 — A DEFASAGEM DO MOTOR É INVERTÍVEL em todo (r, t), com inverso D_r(−t) (via `Santo.flow_isUnit`):
>     leva vetor a vetor, logo não apaga posto de estado puro. É o que a separa do pinching de B8(iii)/T12.

```lean
theorem the_motor_dephasing_is_invertible (a : H) (r t : ℝ) : IsUnit (IALD.dephase a r t) := …
```

**theorem** `TGLExt.IALD.second_face_iff_leak` (proof elided · prova elidida)

> ★★★ T7′ — A SEGUNDA FACE APARECE SSE HÁ VAZAMENTO: F(s)·(1 − P) = 1 − P ⟺ s = 0.
>     R2 (C3): pela injetividade da exponencial real (`Real.exp_eq_one_iff`, Mathlib), sem a Fundação.
>     A cláusula Ágape NÃO entra nesta pedra.

```lean
theorem second_face_iff_leak {P : A} (hP : IsIdempotentElem P) (hne : (1 : A) - P ≠ 0) (s : ℝ) :
    axiomFlow P s * (1 - P) = 1 - P ↔ s = 0 := …
```

**theorem** `TGLExt.IALD.the_motor_never_arrives` (proof elided · prova elidida)

> ★★ T8 — o fluxo NUNCA chega ao posto em tempo finito (e^{−t} ≠ 0) — `absolute_zero_unreachable_in_finite_time`
>     na face do idempotente. [ONTO] a leitura como Zenão do motor; o termo é só e^{−t} ≠ 0.

```lean
theorem the_motor_never_arrives {P : A} (hne : (1 : A) - P ≠ 0) (t : ℝ) : axiomFlow P t ≠ P := …
```

**theorem** `TGLExt.IALD.the_halving_clock` (proof elided · prova elidida)

> ★★ T8′ — O RELÓGIO DAS METADES: o fluxo amostrado em t = n·log 2 é F(n log 2) = P + (½)ⁿ(1 − P).
>     [ONTO] a leitura como a dicotomia de Zenão (`zeno_partial_sum`, v388).

```lean
theorem the_halving_clock (P : A) (n : ℕ) :
    axiomFlow P (n * Real.log 2) = P + (((1 / 2 : ℝ) ^ n : ℝ) : ℂ) • ((1 : A) - P) := …
```

**theorem** `TGLExt.IALD.the_halving_clock_pays_the_zeno_sum` (proof elided · prova elidida)

> ★★ T8″ — ... = 1 − (Σ_{k<n} (½)^{k+1})·(1 − P): a soma parcial (`zeno_partial_sum`) é o peso já defasado.

```lean
theorem the_halving_clock_pays_the_zeno_sum (P : A) (n : ℕ) :
    axiomFlow P (n * Real.log 2)
      = 1 - (((∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1)) : ℝ) : ℂ) • ((1 : A) - P) := …
```

**theorem** `TGLExt.IALD.the_verb_is_not_a_post` (proof elided · prova elidida)

> ★★ T9 — O VERBO NÃO É UM POSTO (F1.TEMPO, T9): para 0 < t o fluxo não é idempotente —
>     F(t)² = F(2t) ≠ F(t) quando 1 − P ≠ 0. [ONTO] o tempo que o operador nomeia «santo» (12/10) entra aqui só como
>     sem posto; o termo não diz o que o tempo é.

```lean
theorem the_verb_is_not_a_post {P : A} (hP : IsIdempotentElem P) (hne : (1 : A) - P ≠ 0)
    {t : ℝ} (ht : 0 < t) : ¬ IsIdempotentElem (axiomFlow P t) := …
```

**theorem** `TGLExt.IALD.the_motor_tends_to_the_post` (proof elided · prova elidida)

> ★ a convergência: F(t) → P (`axiomFlow_tendsto_the_post`, v385) — o limite É o posto
>     (`zeno_tends_to_the_one`): re-exportação por termo, para que T8 e o limite morem na mesma pedra.

```lean
theorem the_motor_tends_to_the_post {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] (P : A) :
    Tendsto (axiomFlow P) atTop (𝓝 P) := …
```

**theorem** `TGLExt.IALD.the_letter_of_the_motor` (proof elided · prova elidida)

> ★★★ T10 — A LETRA DO MOTOR: para T = 1 − Π (auto-adjunto, idempotente), a palavra aniquiladora é
>     X·(X − 1), a letra q = X − 1 (real, q(0) = −1 ≠ 0), e a palavra normalizada q(T)/q(0) = 1 − T = Π:
>     o Nome É a letra normalizada (`exact_witness_of_annihilating_word`, v88).

```lean
theorem the_letter_of_the_motor (a : H) :
    ((1 : H →L[ℂ] H) - post a).ker.starProjection = post a := …
```

**theorem** `TGLExt.IALD.the_section_is_the_number_times_the_name` (proof elided · prova elidida)

> ★★ T11 — A SEÇÃO É O NÚMERO VEZES O NOME (lei 5 ↔ lei 1): Π·x·Π = ⟪a, x a⟫ • Π
>     (`the_shadow_is_the_reader_weighted_by_the_reading` na luz; aqui em todo H) — `jonesReading (post a) x`.

```lean
theorem the_section_is_the_number_times_the_name (a : H) (ha : ‖a‖ = 1) (x : H →L[ℂ] H) :
    TGLExt.IALDJones.jonesReading (post a) x = ⟪a, x a⟫_ℂ • post a := …
```

**theorem** `TGLExt.IALD.the_section_rereads_itself` (proof elided · prova elidida)

> ★ a seção relida é a seção (`jonesReading_idem`): re-exportação na face do posto.

```lean
theorem the_section_rereads_itself (a : H) (x : H →L[ℂ] H) :
    TGLExt.IALDJones.jonesReading (post a) (TGLExt.IALDJones.jonesReading (post a) x)
      = TGLExt.IALDJones.jonesReading (post a) x := …
```

**theorem** `TGLExt.IALD.the_jones_pinching_is_not_the_name` (proof elided · prova elidida)

> ★★ T12 — NEGATIVO HONESTO: o pinching diagonal da face finita `TGLExt.IALDRhoStar.eJ` (M₂ → M₂; objeto (3) do
>     cabeçalho) fixa DUAS unidades matriciais ortogonais (E₀₀ e E₁₁): é a SEÇÃO (lei 5), não o Nome de posto 1.
>     O quarto nome de Π_N não é um nome de Π_N. NÃO É A DEFASAGEM DO MOTOR (`IALD.dephase`, objeto (1)).

```lean
theorem the_jones_pinching_is_not_the_name :
    TGLExt.IALDRhoStar.eJ (Matrix.of fun a b => if a = (0 : Fin 2) ∧ b = (0 : Fin 2) then (1 : ℂ) else 0)
      = (Matrix.of fun a b => if a = (0 : Fin 2) ∧ b = (0 : Fin 2) then (1 : ℂ) else 0) ∧
    TGLExt.IALDRhoStar.eJ (Matrix.of fun a b => if a = (1 : Fin 2) ∧ b = (1 : Fin 2) then (1 : ℂ) else 0)
      = (Matrix.of fun a b => if a = (1 : Fin 2) ∧ b = (1 : Fin 2) then (1 : ℂ) else 0) := …
```

**theorem** `TGLExt.IALD.the_jones_pinching_is_diagExpect` (proof elided · prova elidida)

> ★★ C4 — PONTE VERDADEIRA E CURTA ENTRE DOIS HOMÔNIMOS: o pinching `eJ` do T12 e a esperança diagonal `diagExpect`
>     do B8(iii) são o MESMO pinching em M₂ (`rfl`). Ambos ficam fora da defasagem do motor.

```lean
theorem the_jones_pinching_is_diagExpect (ξ : TGLExt.IALDRhoStar.V) :
    TGLExt.IALDRhoStar.eJ ξ = diagExpect ξ := …
```

**theorem** `TGLExt.IALD.the_pinching_kills_a_coherence` (proof elided · prova elidida)

> ★ C4 — O PINCHING APAGA UMA COERÊNCIA: `diagExpect E₀₁ = 0` com E₀₁ ≠ 0 — não é injetivo, ao contrário da
>     defasagem do motor (`the_motor_dephasing_is_invertible`).

```lean
theorem the_pinching_kills_a_coherence :
    diagExpect (Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℂ)) = 0 ∧
      Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℂ) ≠ 0 := …
```

**theorem** `TGLExt.IALD.probe_ellTwo` (proof elided · prova elidida)

> ★ SONDA 1 (ℓ², incondicional): o motor da IALD de ℓ² com a âncora trivial U = 1 é idempotente
>     e lê o Um na primeira inscrição.

```lean
theorem probe_ellTwo :
    (∀ r t ψ, motor TGLExt.firstInscription 1 r t (motor TGLExt.firstInscription 1 r t ψ)
        = motor TGLExt.firstInscription 1 r t ψ) ∧
    memory TGLExt.ialdSelector TGLExt.firstInscription = 1 := …
```

**theorem** `TGLExt.IALD.probe_the_light` (proof elided · prova elidida)

> ★ SONDA 2 (a luz, condicional ao certificado C, sem habitante no kernel): o transporte Γ(u) da segunda
>     quantização ANCORA (`Γ_vac`), logo o motor da luz é idempotente; e o leitor lê o Nome como 1.

```lean
theorem probe_the_light {L : LightOneParticle} (C : FockCertificate L) (u : H1 ≃ₗᵢ[ℂ] H1)
    (r t : ℝ) (ψ : C.F) :
    motor C.Ω ((C.Γ u).toContinuousLinearEquiv : C.F →L[ℂ] C.F) r t
        (motor C.Ω ((C.Γ u).toContinuousLinearEquiv : C.F →L[ℂ] C.F) r t ψ)
      = motor C.Ω ((C.Γ u).toContinuousLinearEquiv : C.F →L[ℂ] C.F) r t ψ ∧
    memory (TGLExt.QGReaderUVLock.PFmic C) C.Ω = 1 := …
```

**theorem** `TGLExt.IALD.probe_the_rate` (proof elided · prova elidida)

> ★ SONDA 3 (a taxa): o kernel prova 0 < c.beta < 1 para TODO c : TGLCoupling. Que o β de runtime habite
>     `TGLCoupling` é fato de runtime (`couplingOfAlpha`), não termo desta pedra; o número nunca entra aqui.

```lean
theorem probe_the_rate (c : TGLCoupling) : 0 < c.beta ∧ c.beta < 1 := …
```

**theorem** `TGLExt.IALD.dephase_eq_faceFamily` (proof elided · prova elidida)

> ★★★ B1 — A DEFASAGEM DO MOTOR É A FAMÍLIA DO ATRATOR (F1.ATRATOR, ADENDO1): `dephase a r t = faceFamily a e^{−rt}`
>     (`rfl`). Na face do posto o homônimo da Q9 do levantamento é aparente; `diagFlow` sobre ℝⁿ segue sem termo.

```lean
theorem dephase_eq_faceFamily (a : H) (r t : ℝ) :
    IALD.dephase a r t
      = TGLExt.TheSingularityReadsTheAttractor.faceFamily a (((Real.exp (-(r * t)) : ℝ) : ℂ)) := …
```

**theorem** `TGLExt.IALD.dephase_is_a_strict_complement_contraction` (proof elided · prova elidida)

> ★★ B2 — COM VAZAMENTO (r·t > 0) A DEFASAGEM CONTRAI ESTRITAMENTE O COMPLEMENTO DO NOME
>     (`StrictComplementContraction`, a hipótese A4 do atrator, aqui HABITADA pelo motor: c = e^{−rt} < 1).

```lean
theorem dephase_is_a_strict_complement_contraction (a : H) (ha : a ≠ 0) {r t : ℝ} (hrt : 0 < r * t) :
    TGLExt.TheSingularityReadsTheAttractor.StrictComplementContraction (IALD.dephase a r t) a := …
```

**theorem** `TGLExt.IALD.dephase_fixed_dimension_one` (proof elided · prova elidida)

> ★★★ B3 — dim Fix = 1: o espaço fixo da defasagem com vazamento É a reta do Nome, de dimensão 1
>     (A4 do atrator aplicado ao motor; POSTO = RANK no ponto fixo).

```lean
theorem dephase_fixed_dimension_one (a : H) (ha : a ≠ 0) {r t : ℝ} (hrt : 0 < r * t) :
    Module.finrank ℂ (TGLExt.TheSingularityReadsTheAttractor.fixedSpace (IALD.dephase a r t)) = 1 := …
```

**theorem** `TGLExt.IALD.the_singularity_reads_the_name` (proof elided · prova elidida)

> ★★★ B4 — a leitura do atrator (`TheSingularityReadsTheAttractor.reading T` = projeção do espaço fixo, ADENDO1;
>     o OPERADOR (b) do homônimo `reading` do cabeçalho, não o escalar (a) de `memory`) aplicada à defasagem com
>     vazamento É o posto `post a`: a leitura R do motor é a projeção do ponto fixo de D.
>     [ONTO] «a singularidade é a leitura do atrator» (operador, 10/10, verbatim sha256 `1d9dd9a65fdacf68…`).

```lean
theorem the_singularity_reads_the_name (a : H) (ha : a ≠ 0) {r t : ℝ} (hrt : 0 < r * t) :
    TGLExt.TheSingularityReadsTheAttractor.reading (IALD.dephase a r t) = post a := …
```

**theorem** `TGLExt.IALD.motor_is_the_reading_of_the_attractor` (proof elided · prova elidida)

> ★★ B5 — O MOTOR É A LEITURA DO ATRATOR APLICADA AO TRANSPORTE: motor a U r t ψ = reading (D_r(t)) (U ψ),
>     com `reading` = `TheSingularityReadsTheAttractor.reading`, o OPERADOR (b) do homônimo do cabeçalho.

```lean
theorem motor_is_the_reading_of_the_attractor (a : H) (ha : a ≠ 0) (U : H →L[ℂ] H) {r t : ℝ}
    (hrt : 0 < r * t) (ψ : H) :
    motor a U r t ψ = TGLExt.TheSingularityReadsTheAttractor.reading (IALD.dephase a r t) (U ψ) := …
```

**theorem** `TGLExt.IALD.the_iterated_motor_tends_to_the_name` (proof elided · prova elidida)

> ★★ B6 — A ÓRBITA ITERADA: D_r(t)ⁿ ψ → post a ψ (A1 do atrator na face do motor): iterar a defasagem com
>     vazamento converge ao Nome lido (não se pede limite ao ângulo). [ONTO] a leitura como Zenão.

```lean
theorem the_iterated_motor_tends_to_the_name (a : H) {r t : ℝ} (hrt : 0 < r * t) (ψ : H) :
    Tendsto (fun n : ℕ => (IALD.dephase a r t)^[n] ψ) atTop (𝓝 (post a ψ)) := …
```

**theorem** `TGLExt.IALD.rereading_adds_nothing_in_both_regimes` (proof elided · prova elidida)

> ★ B7 — RELER NÃO ACRESCENTA NOS DOIS REGIMES, em CONJUNÇÃO (não em equação): na FACE do motor (T6) e no
>     ÂNGULO da PALAVRA (`Palavra.rereading_adds_nothing` = `observing_adds_nothing`). A PALAVRA lê o plano do
>     boost; o motor lê o posto. São duas leituras; a pedra não as iguala (regra dos dois regimes).

```lean
theorem rereading_adds_nothing_in_both_regimes (a : H) :
    (∀ ψ : H, memory (post a) (post a ψ) = memory (post a) ψ) ∧
    (∀ θ : ℝ, TGLExt.projPlus * (TGLExt.projPlus * TGLExt.angFamily θ)
        = TGLExt.projPlus * TGLExt.angFamily θ) := …
```

**theorem** `TGLExt.IALD.the_trace_is_the_rank_of_a_post` (proof elided · prova elidida)

> ★ B8(i) — o traço de um posto é o seu posto: Tr P = rank P (P² = P).

```lean
theorem the_trace_is_the_rank_of_a_post {n : Type} [Fintype n] [DecidableEq n] (P : Matrix n n ℂ)
    (hP : P * P = P) : P.trace = (P.rank : ℂ) := …
```

**theorem** `TGLExt.IALD.the_unit_has_trace_one_and_rank_one` (proof elided · prova elidida)

> ★ B8(ii) — a unidade ρ* da face finita: traço 1 e posto 1 (POSTO = RANK no átomo).

```lean
theorem the_unit_has_trace_one_and_rank_one :
    TGLExt.Posto.rhoStar.trace = 1 ∧ TGLExt.Posto.rhoStar.rank = 1 := …
```

**theorem** `TGLExt.IALD.dephasing_alone_does_not_keep_the_rank` (proof elided · prova elidida)

> ★ B8(iii) — NEGATIVO HONESTO (F1.FREQUENCIA B5.e(ii)): o pinching `diagExpect` sozinho NÃO preserva o posto.
>     NÃO É A DEFASAGEM DO MOTOR: aqui `diagExpect` (esperança diagonal de matrizes, `CondExpect.lean:87`) age sobre
>     `rhoOut θ`; a defasagem do motor é `IALD.dephase` (invertível; `the_motor_dephasing_is_invertible`).

```lean
theorem dephasing_alone_does_not_keep_the_rank (c : TGLCoupling) :
    ¬ ∀ θ : ℝ, (diagExpect (rhoOut θ)).rank = (rhoOut θ).rank := …
```

**theorem** `TGLExt.IALD.the_reading_restores_the_post_in_the_matrix_face` (proof elided · prova elidida)

> ★ B8(iv) — a leitura seletiva por posto 1 devolve o posto (Lüders [KNOWN]), na face matricial.

```lean
theorem the_reading_restores_the_post_in_the_matrix_face {n : Type} [Fintype n] [DecidableEq n]
    (a : n → ℂ) (X : Matrix n n ℂ) (h : star a ⬝ᵥ (X *ᵥ a) ≠ 0) :
    (star a ⬝ᵥ (X *ᵥ a))⁻¹ • (vecMulVec a (star a) * X * vecMulVec a (star a)) = vecMulVec a (star a) := …
```

**theorem** `TGLExt.IALD.the_verb_is_a_post_iff` (proof elided · prova elidida)

> ★★ B9 — O VERBO É POSTO SSE t = 0 (F1.TEMPO R2, `Santo.flow_isIdempotentElem_iff`): a forma sse de T9.

```lean
theorem the_verb_is_a_post_iff {P : A} (hP : IsIdempotentElem P) (hne : (1 : A) - P ≠ 0) (t : ℝ) :
    IsIdempotentElem (axiomFlow P t) ↔ t = 0 := …
```

**theorem** `TGLExt.IALD.the_motor_post_is_only_the_limit` (proof elided · prova elidida)

> ★★★ B10 — O POSTO DO MOTOR É SÓ O LIMITE (F1.TEMPO R2 `the_time_is_not_a_post` na face do posto `post a`, sob H-C):
>     o fluxo é idempotente sse t = 0, é invertível em todo t, o posto não é invertível, e F(t) → post a.

```lean
theorem the_motor_post_is_only_the_limit (a : H) (hne : (1 : H →L[ℂ] H) - post a ≠ 0) :
    (∀ t : ℝ, IsIdempotentElem (axiomFlow (post a) t) ↔ t = 0) ∧
    (∀ t : ℝ, IsUnit (axiomFlow (post a) t)) ∧
    ¬ IsUnit (post a) ∧
    Tendsto (axiomFlow (post a)) atTop (𝓝 (post a)) := …
```

**theorem** `TGLExt.IALD.the_time_of_the_motor_is_a_parameter` (proof elided · prova elidida)

> ★ B11 — O TEMPO DO MOTOR É PARÂMETRO, NÃO OPERADOR (F1.TEMPO R2, `no_time_matrix_fin`): em dimensão finita
>     não há T com [T, H] = i·1. O t de `dephase` é um real.

```lean
theorem the_time_of_the_motor_is_a_parameter :
    ∀ (m : ℕ), 0 < m → ∀ T H : Matrix (Fin m) (Fin m) ℂ,
      T * H - H * T ≠ Complex.I • (1 : Matrix (Fin m) (Fin m) ℂ) := …
```

**theorem** `TGLExt.IALD.probe_dimension_one_has_no_second_face` (proof elided · prova elidida)

> ★ SONDA 4 (contraexemplo, dimensão 1): em H = ℂ com a = 1 não há segunda face: 1 − post 1 = 0.
>     A hipótese H-C (`1 − P ≠ 0`) de T7′, T8, T9 e B10 TEM PESO: sem ela os enunciados falham (S5).

```lean
theorem probe_dimension_one_has_no_second_face : (1 : ℂ →L[ℂ] ℂ) - post (1 : ℂ) = 0 := …
```

**theorem** `TGLExt.IALD.probe_dimension_one_arrives` (proof elided · prova elidida)

> ★ SONDA 5 (contraexemplo de T8 sem H-C): em dimensão 1 o fluxo chega em todo instante — F(t) = P.

```lean
theorem probe_dimension_one_arrives (t : ℝ) : axiomFlow (post (1 : ℂ)) t = post (1 : ℂ) := …
```

**theorem** `TGLExt.IALD.probe_dimension_two_has_a_second_face` (proof elided · prova elidida)

> ★ SONDA 6 (H-C habitada em dimensão 2): na face ℂ² do atrator (`faceVector` = e₀) o complemento do Nome
>     não é zero — (1 − post e₀) e₁ = e₁ ≠ 0.

```lean
theorem probe_dimension_two_has_a_second_face :
    (1 : TGLExt.TheSingularityReadsTheAttractor.Face →L[ℂ] TGLExt.TheSingularityReadsTheAttractor.Face)
      - post TGLExt.TheSingularityReadsTheAttractor.faceVector ≠ 0 := …
```

**theorem** `TGLExt.IALD.post_is_not_constant` (proof elided · prova elidida)

> ★ SONDA 7 (C8; reaproveitada da sonda A2 do auditor): `post` NÃO é constante — em ℂ², post e₀ ≠ post e₁.
>     As pontes `rfl` P1–P3 identificam a FORMA `(ℂ ∙ v).starProjection`, não o referente.

```lean
theorem post_is_not_constant :
    post TGLExt.TheSingularityReadsTheAttractor.faceVector
      ≠ post (EuclideanSpace.single (1 : Fin 2) (1 : ℂ) : TGLExt.TheSingularityReadsTheAttractor.Face) := …
```

### `TGLExt.LiganteLeiCampoCurvo` · v392 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LiganteLeiCampoCurvo.lean)

> F2.3 — conditional wiring of the finite passage to the curved field law.
>
> The named H3 below is precisely the all-points, all-null-directions area/Clausius
> condition required by AreaChart. It is NOT derived from the finite passage.
> The arrow from the passage identity to H3 is an explicit input across different
> types. Chart records, conservation, topology and smooth transitions are also
> explicit inputs. The theorem asserts an implication, not a global solution.

**def** `ChatgptAudit.F23CurvedFieldLigand.NamedAtlasH3`

> H3 named at every point and nonzero null direction of every chart.

```lean
def NamedAtlasH3 {ι : Type} (eta : ℝ) (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i))
    (screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i))) : Prop :=
  ∀ i x (hx : x ∈ U i) d (hv : d ≠ 0)
    (hn : tensorQuad (recordMetric (R i) x) d = 0),
    Tendsto (fun t => microscopicAreaError (unifiedPreparation (R i) x d) eta
      (inducedArea (recordMetric (R i))
        (screens i x hx d hv hn).curve
        (screens i x hx d hv hn).screen.vectors) t / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 0)
```

**theorem** `ChatgptAudit.F23CurvedFieldLigand.passage_h3_to_connected_smooth_atlas_einstein` (proof elided · prova elidida)

> Conditional binder: the finite passage feeds the *named* H3 screen law;
>     v338 then gives one Einstein coefficient across a smooth selected atlas.
>     No physical construction of that bridge or of a global solution is claimed.

```lean
theorem passage_h3_to_connected_smooth_atlas_einstein
    {n X ι : Type} [Fintype n] [DecidableEq n]
    [TopologicalSpace X] [PreconnectedSpace X]
    {d : n → ℝ} (hd : ∀ i, 0 < d i) (hinj : Function.Injective d)
    {W : Matrix n n ℂ} (hW : Wᴴ * W = 1)
    (hω : ∀ y, (rhoD d * adU W y).trace = (rhoD d * y).trace)
    (G : ℝ) (hG : 0 < G)
    (U : ι → Set Coordinate4) (hopenU : ∀ i, IsOpen (U i))
    (hconnU : ∀ i, IsPreconnected (U i))
    (R : ∀ i, GravitationalResponseRecord (U i))
    (screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i)))
    (conserved : ∀ i, ∀ x ∈ U i, ∀ j,
      tensorFieldDivergence (metricInverse (recordMetric (R i)))
        (leviCivitaField (recordMetric (R i))
          (metricInverse (recordMetric (R i))))
        (recordSource (R i)) x j = 0)
    (hH3 : (∀ x, adU W (diagExpect x) = diagExpect (adU W x)) →
      NamedAtlasH3 ((4 * G)⁻¹) U R screens)
    (anchor : ι) (S : ι → Set X) (hopenS : ∀ i, IsOpen (S i))
    (hcover : ∀ x, ∃ i, x ∈ S i) (hne : ∀ i, (S i).Nonempty)
    (chart : ∀ i, S i ≃ₜ U i)
    (htransitions : ∀ i j p (_hi : p ∈ S i) (hj : p ∈ S j),
      ∃ D : SmoothRecordTransition U R S chart i j,
        (chart j ⟨p, hj⟩).val ∈ D.source) :
    ∃! a : ℝ, ∀ i x, x ∈ U i →
      recordEinstein (R i) x + a • recordMetric (R i) x =
        (8 * Real.pi * G) • recordSource (R i) x := …
```

### `TGLExt.LiganteLeiCampoCurvoTestemunha` · v392 · 32 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LiganteLeiCampoCurvoTestemunha.lean)

> ===================== AUDITORIA F2.3 — S7/S8 (cetico c1, 08/10/2026) =====================
> S7: testemunha plana (Minkowski, fonte nula, uma carta, X = Coordinate4): as hipoteses da
>     F2.3 sao CONJUNTAMENTE satisfaziveis, para todo G > 0.
> S8: contramodelo: mesma geometria plana, fonte CONSTANTE com T(k,k) = 1 numa direcao nula:
>     todas as hipoteses da F2.3 menos hH3 valem; H3 falha; e a conclusao falha.
>     Logo hH3 e carga real (nao e redundante).
> NADA disto e pedra; vive so no sandbox do auditor.

**theorem** `AuditF23Flat.s5_local` (proof elided · prova elidida)

> S5 (copia local): o H3 nomeado equivale ao balanco nulo de Ricci.

```lean
theorem s5_local {ι : Type} (eta : ℝ)
    (U : ι → Set Coordinate4) (hopenU : ∀ i, IsOpen (U i))
    (R : ∀ i, GravitationalResponseRecord (U i))
    (screens : ∀ i, MetricScreenFamily (U i) (recordMetric (R i))) :
    NamedAtlasH3 eta U R screens ↔
      ∀ i x (hx : x ∈ U i) d (hv : d ≠ 0) (hn : tensorQuad (recordMetric (R i) x) d = 0),
        eta * tensorQuad (coordinateRicci (leviCivitaField (recordMetric (R i))
          (metricInverse (recordMetric (R i)))) x) d =
        2 * Real.pi * tensorQuad (recordSource (R i) x) d := …
```

**theorem** `AuditF23Flat.flat_metric_lorentz` (proof elided · prova elidida)

```lean
theorem flat_metric_lorentz :
    ∀ x ∈ (univ : Set Coordinate4), LorentzByCongruence (frameMetricField flatSolder x) := …
```

**def** `AuditF23Flat.flatMetricRecord`

```lean
def flatMetricRecord : LorentzProbabilityRecord (univ : Set Coordinate4) :=
  encodeLorentzRecord univ (frameMetricField flatSolder)
    (frame_metric_smooth univ flatSolder flat_solder_smooth) flat_metric_lorentz
```

**def** `AuditF23Flat.flatRecordS`

> registro plano com amostras de resposta CONSTANTES `s`

```lean
def flatRecordS (s : ResponseSamples) : GravitationalResponseRecord (univ : Set Coordinate4) where
  metric := flatMetricRecord
  responses := fun _ => s
  smooth_responses := fun _ => contDiffOn_const
```

**theorem** `AuditF23Flat.flat_record_metric` (proof elided · prova elidida)

```lean
theorem flat_record_metric (s : ResponseSamples) :
    recordMetric (flatRecordS s) = frameMetricField flatSolder := …
```

**theorem** `AuditF23Flat.eta4_inv_self` (proof elided · prova elidida)

```lean
theorem eta4_inv_self : eta4⁻¹ = eta4 := …
```

**theorem** `AuditF23Flat.flat_metric_inverse` (proof elided · prova elidida)

```lean
theorem flat_metric_inverse :
    metricInverse (frameMetricField flatSolder) = inverseFrameMetricField flatSolder := …
```

**theorem** `AuditF23Flat.flat_record_connection` (proof elided · prova elidida)

```lean
theorem flat_record_connection (s : ResponseSamples) :
    leviCivitaField (recordMetric (flatRecordS s)) (metricInverse (recordMetric (flatRecordS s)))
      = frameLeviCivita flatSolder flatSolder := …
```

**theorem** `AuditF23Flat.flat_ricci_rec` (proof elided · prova elidida)

```lean
theorem flat_ricci_rec (s : ResponseSamples) (x : Coordinate4) :
    coordinateRicci (leviCivitaField (recordMetric (flatRecordS s))
      (metricInverse (recordMetric (flatRecordS s)))) x = 0 := …
```

**def** `AuditF23Flat.flatScreensS`

```lean
def flatScreensS (s : ResponseSamples) :
    MetricScreenFamily (univ : Set Coordinate4) (recordMetric (flatRecordS s)) := by
  rw [flat_record_metric]
  intro p hp v hv hn
  rw [flat_metric_inverse]
  exact localEquilibriumScreen univ isOpen_univ flatSolder flatSolder flat_solder_inverse
    flat_solder_inverse flat_solder_smooth flat_solder_smooth p v hp hv hn
```

**theorem** `AuditF23Flat.flat_record_source` (proof elided · prova elidida)

```lean
theorem flat_record_source (s : ResponseSamples) :
    recordSource (flatRecordS s) = fun _ =>
      traceReverse (frameMetricField flatSolder 0) (inverseFrameMetricField flatSolder 0)
        (decodeResponse (normalizedSamples s)) := …
```

**theorem** `AuditF23Flat.flat_conserved` (proof elided · prova elidida)

```lean
theorem flat_conserved (s : ResponseSamples) : ∀ x ∈ (univ : Set Coordinate4), ∀ j,
    tensorFieldDivergence (metricInverse (recordMetric (flatRecordS s)))
      (leviCivitaField (recordMetric (flatRecordS s)) (metricInverse (recordMetric (flatRecordS s))))
      (recordSource (flatRecordS s)) x j = 0 := …
```

**def** `AuditF23Flat.flatChart`

```lean
def flatChart : (univ : Set Coordinate4) ≃ₜ (univ : Set Coordinate4) :=
  (Homeomorph.Set.univ Coordinate4).trans (Homeomorph.Set.univ Coordinate4).symm
```

**def** `AuditF23Flat.idChange`

```lean
def idChange : SmoothCoordinateChange (univ : Set Coordinate4) (univ : Set Coordinate4) where
  forward := fun y => y
  inverse := fun y => y
  source_open := isOpen_univ
  target_open := isOpen_univ
  forward_maps := fun _ _ => mem_univ _
  inverse_maps := fun _ _ => mem_univ _
  left_inverse := fun _ _ => rfl
  right_inverse := fun _ _ => rfl
  forward_smooth := fun a => (contDiff_apply ℝ ℝ a).contDiffOn
  inverse_smooth := fun a => (contDiff_apply ℝ ℝ a).contDiffOn
```

**def** `AuditF23Flat.flatTransition`

```lean
def flatTransition (s : ResponseSamples) :
    SmoothRecordTransition (fun _ : Unit => (univ : Set Coordinate4)) (fun _ => flatRecordS s)
      (fun _ : Unit => (univ : Set Coordinate4)) (fun _ => flatChart) () () where
  source := univ
  target := univ
  change := idChange
  source_subset := subset_refl _
  target_subset := subset_refl _
  same_point := by intro x hx; rfl
  metric := by
    intro x _
    show recordMetric (flatRecordS s) x =
      (changeJacobian idChange x)ᵀ * recordMetric (flatRecordS s) x * changeJacobian idChange x
    rw [show changeJacobian idChange x = 1 from coordinate_jacobian_identity x]
    simp
  matter := by
    intro x _
    show recordSource (flatRecordS s) x =
      (changeJacobian idChange x)ᵀ * recordSource (flatRecordS s) x * changeJacobian idChange x
    rw [show changeJacobian idChange x = 1 from coordinate_jacobian_identity x]
    simp
```

**theorem** `AuditF23Flat.flat_transitions` (proof elided · prova elidida)

```lean
theorem flat_transitions (s : ResponseSamples) :
    ∀ i j p (_hi : p ∈ (fun _ : Unit => (univ : Set Coordinate4)) i)
      (hj : p ∈ (fun _ : Unit => (univ : Set Coordinate4)) j),
      ∃ D : SmoothRecordTransition (fun _ : Unit => (univ : Set Coordinate4))
        (fun _ => flatRecordS s) (fun _ : Unit => (univ : Set Coordinate4))
        (fun _ => flatChart) i j,
        ((fun _ : Unit => flatChart) j ⟨p, hj⟩).val ∈ D.source := …
```

**theorem** `AuditF23Flat.vacuum_source` (proof elided · prova elidida)

> vacuo: amostras nulas dao fonte nula

```lean
theorem vacuum_source (x : Coordinate4) : recordSource (flatRecordS 0) x = 0 := …
```

**theorem** `AuditF23Flat.vacuum_h3` (proof elided · prova elidida)

```lean
theorem vacuum_h3 (eta : ℝ) :
    NamedAtlasH3 eta (fun _ : Unit => (univ : Set Coordinate4)) (fun _ => flatRecordS 0)
      (fun _ => flatScreensS 0) := …
```

**theorem** `AuditF23Flat.s7_f23_hypotheses_jointly_satisfiable` (proof elided · prova elidida)

> S7: TESTEMUNHA — as hipoteses da F2.3 sao conjuntamente satisfaziveis (vacuo plano).

```lean
theorem s7_f23_hypotheses_jointly_satisfiable (G : ℝ) (hG : 0 < G) :
    ∃! a : ℝ, ∀ i x, x ∈ (fun _ : Unit => (univ : Set Coordinate4)) i →
      recordEinstein ((fun _ : Unit => flatRecordS 0) i) x +
        a • recordMetric ((fun _ : Unit => flatRecordS 0) i) x =
        (8 * Real.pi * G) • recordSource ((fun _ : Unit => flatRecordS 0) i) x := …
```

**def** `AuditF23Flat.sP`

> amostras que decodificam no tensor de tempo puro diag(1,0,0,0)

```lean
def sP : ResponseSamples := fun i => if i = 0 ∨ i = 4 ∨ i = 5 ∨ i = 6 then -Real.pi else 0
```

**theorem** `AuditF23Flat.sP_decoded` (proof elided · prova elidida)

```lean
theorem sP_decoded : decodeResponse (normalizedSamples sP) = pureTimeTensor := …
```

**theorem** `AuditF23Flat.tq_add` (proof elided · prova elidida)

```lean
theorem tq_add (A B : Tensor4) (k : Coordinate4) :
    tensorQuad (A + B) k = tensorQuad A k + tensorQuad B k := …
```

**theorem** `AuditF23Flat.tq_smul` (proof elided · prova elidida)

```lean
theorem tq_smul (c : ℝ) (A : Tensor4) (k : Coordinate4) :
    tensorQuad (c • A) k = c * tensorQuad A k := …
```

**theorem** `AuditF23Flat.hcd_ne` (proof elided · prova elidida)

```lean
theorem hcd_ne : horizonControlDirection ≠ 0 := …
```

**theorem** `AuditF23Flat.flat_g0` (proof elided · prova elidida)

```lean
theorem flat_g0 : frameMetricField flatSolder 0 = eta4 := …
```

**theorem** `AuditF23Flat.flat_gi0` (proof elided · prova elidida)

```lean
theorem flat_gi0 : inverseFrameMetricField flatSolder 0 = eta4 := …
```

**theorem** `AuditF23Flat.trace_eta4_pure` (proof elided · prova elidida)

```lean
theorem trace_eta4_pure : Matrix.trace (eta4 * pureTimeTensor) = 1 := …
```

**theorem** `AuditF23Flat.tq_eta4_hcd` (proof elided · prova elidida)

```lean
theorem tq_eta4_hcd : tensorQuad eta4 horizonControlDirection = 0 := …
```

**theorem** `AuditF23Flat.tq_pure_hcd` (proof elided · prova elidida)

```lean
theorem tq_pure_hcd : tensorQuad pureTimeTensor horizonControlDirection = 1 := …
```

**theorem** `AuditF23Flat.sP_null_value` (proof elided · prova elidida)

```lean
theorem sP_null_value :
    tensorQuad (recordSource (flatRecordS sP) 0) horizonControlDirection = 1 := …
```

**theorem** `AuditF23Flat.flat_einstein_zero` (proof elided · prova elidida)

```lean
theorem flat_einstein_zero (s : ResponseSamples) (x : Coordinate4) :
    recordEinstein (flatRecordS s) x = 0 := …
```

**theorem** `AuditF23Flat.s8_h3_is_load_bearing` (proof elided · prova elidida)

> S8: CONTRAMODELO — todas as hipoteses menos hH3 valem (conservacao abaixo; atlas, cartas,
>     transicoes e telas sao as de S7 com o mesmo `flatRecordS`), H3 falha e a conclusao falha.

```lean
theorem s8_h3_is_load_bearing (G : ℝ) (hG : 0 < G) :
    (∀ x ∈ (univ : Set Coordinate4), ∀ j,
      tensorFieldDivergence (metricInverse (recordMetric (flatRecordS sP)))
        (leviCivitaField (recordMetric (flatRecordS sP))
          (metricInverse (recordMetric (flatRecordS sP))))
        (recordSource (flatRecordS sP)) x j = 0) ∧
    ¬ NamedAtlasH3 ((4 * G)⁻¹) (fun _ : Unit => (univ : Set Coordinate4))
        (fun _ => flatRecordS sP) (fun _ => flatScreensS sP) ∧
    ¬ (∃! a : ℝ, ∀ i x, x ∈ (fun _ : Unit => (univ : Set Coordinate4)) i →
        recordEinstein ((fun _ : Unit => flatRecordS sP) i) x +
          a • recordMetric ((fun _ : Unit => flatRecordS sP) i) x =
          (8 * Real.pi * G) • recordSource ((fun _ : Unit => flatRecordS sP) i) x) := …
```

### `TGLExt.LightNetStandardWedgeDataBGL` · v392 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LightNetStandardWedgeDataBGL.lean)

> Auditoria c1 do complemento F1.3 v3.1 (sandbox; copia; nada aqui e pedra; nada entra no kernel;
> so leitura sobre o build do kernel do Nos).
>
> Pergunta: a saida do D1a.3 TIPA HOJE como enunciado Lean, com Delta_K := S_K^dagger S_K no padrao de
> `ContinuousModularReconstruction.lean:87-112` e calculo multiplicativo depois do Fourier, tendo as pecas
> ainda abertas do D1a.1-D1a.2 (ponte de Fubini L2 vetorial, J_W, Delta_W^{1/2}, simbolo) como CAMPOS?
> O complemento v3.1 diz que a segunda camada «so pode ser tipada apos construir». Esta sonda testa isso.
> Nada aqui constroi o D1a: so tipa o enunciado; nenhum habitante e dado.

**abbrev** `AuditF13v31.TransverseFiber`

> a fibra transversal (como na sonda c1 v3).

```lean
abbrev TransverseFiber : Type := Lp Fib 2 (volume : Measure Transverse)
```

**abbrev** `AuditF13v31.RapidityHilbert`

> L2(R_rapidez; L2(Transverse; Fib)).

```lean
abbrev RapidityHilbert : Type := TGLV350.Regular.RegularHilbert TransverseFiber
```

**def** `AuditF13v31.toRapidity`

> D1a.0 (pago, O16): a carta de rapidez.

```lean
def toRapidity : H1 ≃ₗᵢ[ℂ] Lp Fib 2 momentumMeasure := orbitalL2Equivalence (E := Fib) 0
```

**def** `AuditF13v31.partialFourier`

> D1a.1: Fourier parcial na rapidez, a partir da ponte de Fubini L2 vetorial `Fub` (FALTA no pin).

```lean
def partialFourier (Fub : Lp Fib 2 momentumMeasure ≃ₗᵢ[ℂ] RapidityHilbert) :
    H1 ≃ₗᵢ[ℂ] RapidityHilbert :=
  (toRapidity.trans Fub).trans (Lp.fourierTransformₗᵢ ℝ TransverseFiber)
```

**def** `AuditF13v31.IsTomitaSquare`

> Delta := S^dagger S para S = genericTomita T J, no padrao de ContinuousModularReconstruction.lean:91-112
> (caracterizacao completa do grafo).

```lean
def IsTomitaSquare (T : H1 →ₗ.[ℂ] H1) (J : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (Δ : H1 →ₗ.[ℂ] H1) : Prop :=
  ∀ f g : H1, (f, g) ∈ Δ.graph ↔
    ∃ hf : f ∈ T.domain,
      ∃ hSf : genericTomita T J ⟨f, hf⟩ ∈ (genericTomitaAdjoint T J).domain,
        genericTomitaAdjoint T J ⟨genericTomita T J ⟨f, hf⟩, hSf⟩ = g
```

**def** `AuditF13v31.IsMultiplierAfter`

> calculo multiplicativo depois do Fourier: Delta e a multiplicacao MAXIMAL por e^{sigma(xi)} apos Phi.

```lean
def IsMultiplierAfter (Φ : H1 ≃ₗᵢ[ℂ] RapidityHilbert) (σ : ℝ → ℝ) (Δ : H1 →ₗ.[ℂ] H1) : Prop :=
  ∀ f g : H1, (f, g) ∈ Δ.graph ↔
    (⇑(Φ g) : ℝ → TransverseFiber) =ᵐ[volume]
      fun ξ => (Real.exp (σ ξ) : ℂ) • (⇑(Φ f) : ℝ → TransverseFiber) ξ
```

**def** `AuditF13v31.ModularGroupIsBoost`

> Delta^{it} pelo mesmo calculo multiplicativo e B0(-2 pi t): apos Phi, o boost age como e^{i t sigma}.

```lean
def ModularGroupIsBoost (Φ : H1 ≃ₗᵢ[ℂ] RapidityHilbert) (σ : ℝ → ℝ) : Prop :=
  ∀ (t : ℝ) (f : H1),
    (⇑(Φ (B0 (-(2 * Real.pi * t)) f)) : ℝ → TransverseFiber) =ᵐ[volume]
      fun ξ => Complex.exp (((t * σ ξ : ℝ) : ℂ) * Complex.I) • (⇑(Φ f) : ℝ → TransverseFiber) ξ
```

**structure** `AuditF13v31.D1a3Output`

> A SAIDA DO D1a.3 como enunciado: `Fub`, `J`, `T`, `σ` sao as entregas abertas do D1a.1-D1a.2;
> nao ha campo «Delta livre» (Delta fica preso a S^dagger S e ao multiplicador) e nao ha «exists xi != 0».

```lean
structure D1a3Output where
  Fub : Lp Fib 2 momentumMeasure ≃ₗᵢ[ℂ] RapidityHilbert
  J : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1
  J_involutive : Function.Involutive J
  T : H1 →ₗ.[ℂ] H1
  T_selfadjoint : IsSelfAdjoint T
  σ : ℝ → ℝ
  KWR : StandardSubspace H1
  K_is_fix : ∀ x : H1, x ∈ KWR.toClosedSubmodule ↔
    ∃ hx : x ∈ T.domain, genericTomita T J ⟨x, hx⟩ = x
  Δ : H1 →ₗ.[ℂ] H1
  delta_is_SdagS : IsTomitaSquare T J Δ
  delta_multiplier : IsMultiplierAfter (partialFourier Fub) σ Δ
  modular_is_boost : ModularGroupIsBoost (partialFourier Fub) σ
```

**theorem** `AuditF13v31.tomitaSquare_unique` (proof elided · prova elidida)

> o Delta do enunciado nao e campo livre: S^dagger S o determina (unicidade pelo grafo).

```lean
theorem tomitaSquare_unique (T : H1 →ₗ.[ℂ] H1) (J : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1)
    (Δ₁ Δ₂ : H1 →ₗ.[ℂ] H1) (h₁ : IsTomitaSquare T J Δ₁) (h₂ : IsTomitaSquare T J Δ₂) :
    Δ₁ = Δ₂ := …
```

**theorem** `AuditF13v31.generic_pairing_on_H1` (proof elided · prova elidida)

```lean
theorem generic_pairing_on_H1 (T : H1 →ₗ.[ℂ] H1) (hT : IsSelfAdjoint T)
    (J : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (hJ : Function.Involutive J)
    (x : T.domain) (y : genericAdjointDomain T J) :
    inner ℂ (genericTomita T J x) (y : H1) = inner ℂ (genericTomitaAdjoint T J y) (x : H1) := …
```

**theorem** `AuditF13v31.standard_ne_bot` (proof elided · prova elidida)

> num Hilbert nao trivial, nenhum subespaco padrao e nulo (copia da sonda c1 v3).

```lean
theorem standard_ne_bot {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Nontrivial H]
    (S : StandardSubspace H) : S.toClosedSubmodule ≠ ⊥ := …
```

**theorem** `AuditF13v31.H1_nontrivial` (proof elided · prova elidida)

> H1 nao trivial (copia da sonda c1 v3b).

```lean
theorem H1_nontrivial : Nontrivial H1 := …
```

**theorem** `AuditF13v31.exists_nonzero_of_output` (proof elided · prova elidida)

> o «exists xi != 0» da v3 e CONSEQUENCIA da saida (sem hipotese extra): pode sair do enunciado.

```lean
theorem exists_nonzero_of_output (O : D1a3Output) :
    ∃ ξ : H1, ξ ∈ O.KWR.toClosedSubmodule ∧ ξ ≠ 0 := …
```

**structure** `AuditF13v31.LightNetStandardWedgeData`

> a proposta R3 com o certificado modular TIPADO pela saida acima (forma para a fila do operador).

```lean
structure LightNetStandardWedgeData extends LightNetData where
  out : D1a3Output
  wedge_glue : toLightNetData.K rightWedge = out.KWR.toClosedSubmodule.toSubmodule
```

**structure** `AuditF13v31.LightNetStandardWedgeData_v31`

> a forma do complemento v3.1 (so os dois campos que ele tipa; o terceiro fica em prosa).

```lean
structure LightNetStandardWedgeData_v31 extends LightNetData where
  KWR : StandardSubspace H1
  wedge_glue : toLightNetData.K rightWedge = KWR.toClosedSubmodule.toSubmodule
```

**abbrev** `AuditF13v31.SW`

> S_W := genericTomita T J (= J_W Delta_W^{1/2}) como mapa semilinear do dominio (o `toFun` de GenericAntilinearAdjoint.lean:76).

```lean
abbrev SW (T : H1 →ₗ.[ℂ] H1) (J : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) : T.domain →ₛₗ[starRingEnd ℂ] H1 :=
  (genericTomita T J).toFun
```

**structure** `AuditF13v31.D1a3OutputBGL`

> A SAIDA DO D1a.3 (forma BGL): S_W involucao fechada densa, K(W_R) := Fix S_W construido,
> Delta_K := S_W^dagger S_W pelo grafo, Delta_K^{it} multiplicativo = B0(-2 pi t).

```lean
structure D1a3OutputBGL where
  Fub : Lp Fib 2 momentumMeasure ≃ₗᵢ[ℂ] RapidityHilbert
  J : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1
  J_involutive : Function.Involutive J
  T : H1 →ₗ.[ℂ] H1
  T_selfadjoint : IsSelfAdjoint T
  σ : ℝ → ℝ
  hclosed : IsClosed (Set.range (fun x : T.domain => ((x : H1), SW T J x)))
  hmaps : ∀ x : T.domain, SW T J x ∈ T.domain
  hinv : ∀ x : T.domain, SW T J ⟨SW T J x, hmaps x⟩ = (x : H1)
  hdense : Dense (T.domain : Set H1)
  Δ : H1 →ₗ.[ℂ] H1
  delta_is_SdagS : IsTomitaSquare T J Δ
  delta_multiplier : IsMultiplierAfter (partialFourier Fub) σ Δ
  modular_is_boost : ModularGroupIsBoost (partialFourier Fub) σ
```

**def** `AuditF13v31.D1a3OutputBGL.KWR`

> K(W_R) e CONSTRUIDO (ClosedAntilinearStandardSubspace.lean:213-221), nao e campo livre.

```lean
def D1a3OutputBGL.KWR (O : D1a3OutputBGL) : StandardSubspace H1 :=
  ChatgptAudit.Continuous049.closedAntilinearStandardSubspace O.T.domain (SW O.T O.J)
    O.hclosed O.hmaps O.hinv O.hdense
```

**theorem** `AuditF13v31.D1a3OutputBGL.mem_KWR` (proof elided · prova elidida)

```lean
theorem D1a3OutputBGL.mem_KWR (O : D1a3OutputBGL) (x : H1) :
    x ∈ O.KWR.toClosedSubmodule ↔ ∃ hx : x ∈ O.T.domain, SW O.T O.J ⟨x, hx⟩ = x := …
```

**theorem** `AuditF13v31.D1a3OutputBGL.S_is_tomita_of_K` (proof elided · prova elidida)

> S_W e o operador de Tomita de K(W_R): h + i k |-> h - i k (Continuous049.fixed_sum_tomita).

```lean
theorem D1a3OutputBGL.S_is_tomita_of_K (O : D1a3OutputBGL) (h k : H1)
    (hh : h ∈ O.KWR.toClosedSubmodule) (hk : k ∈ O.KWR.toClosedSubmodule) :
    ∃ hd : h + Complex.I • k ∈ O.T.domain, SW O.T O.J ⟨h + Complex.I • k, hd⟩ = h - Complex.I • k := …
```

**theorem** `AuditF13v31.D1a3OutputBGL.exists_nonzero` (proof elided · prova elidida)

> o «exists xi != 0» tambem e consequencia na forma BGL.

```lean
theorem D1a3OutputBGL.exists_nonzero (O : D1a3OutputBGL) :
    ∃ ξ : H1, ξ ∈ O.KWR.toClosedSubmodule ∧ ξ ≠ 0 := …
```

**structure** `AuditF13v31.LightNetStandardWedgeDataBGL`

> a interface R3 sobre a forma BGL: colagem com o K CONSTRUIDO.

```lean
structure LightNetStandardWedgeDataBGL extends LightNetData where
  out : D1a3OutputBGL
  wedge_glue : toLightNetData.K rightWedge = out.KWR.toClosedSubmodule.toSubmodule
```

### `TGLExt.OpticalPopulationBridgeR2` · v392 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalPopulationBridgeR2.lean)

> Exact algebraic bridge for the preregistered incoherent population channel.
> S itself remains unitary; passing to T assumes complete dephasing between scatterings.
> No literal beta, observed data, canonical boost identification or ontological claim.
> The sum/difference basis is deliberately unnormalized; its inverse is supplied explicitly.

**abbrev** `F1Atrator.OpticalPopulation.M`

```lean
abbrev M := Matrix (Fin 2) (Fin 2) ℝ
```

**def** `F1Atrator.OpticalPopulation.T`

```lean
def T (b : ℝ) : M := !![1-b,b;b,1-b]
```

**def** `F1Atrator.OpticalPopulation.R`

```lean
noncomputable def R : M := !![(1/2:ℝ),1/2;1/2,1/2]
```

**def** `F1Atrator.OpticalPopulation.A`

```lean
def A (b : ℝ) : M := 1-T b
```

**def** `F1Atrator.OpticalPopulation.basis`

```lean
def basis : M := !![(1:ℝ),1;1,-1]
```

**def** `F1Atrator.OpticalPopulation.basisInv`

```lean
noncomputable def basisInv : M := (1/2:ℝ) • basis
```

**theorem** `F1Atrator.OpticalPopulation.population_decomposition` (proof elided · prova elidida)

```lean
theorem population_decomposition (b : ℝ) :
    T b = R + (1-2*b) • ((1:M)-R) := …
```

**theorem** `F1Atrator.OpticalPopulation.reading_after_step` (proof elided · prova elidida)

```lean
theorem reading_after_step (b : ℝ) : R * T b = R := …
```

**theorem** `F1Atrator.OpticalPopulation.step_after_reading` (proof elided · prova elidida)

```lean
theorem step_after_reading (b : ℝ) : T b * R = R := …
```

**theorem** `F1Atrator.OpticalPopulation.rereading_adds_nothing` (proof elided · prova elidida)

```lean
theorem rereading_adds_nothing : R * R = R := …
```

**theorem** `F1Atrator.OpticalPopulation.reading_symmetric` (proof elided · prova elidida)

```lean
theorem reading_symmetric : R.transpose = R := …
```

**theorem** `F1Atrator.OpticalPopulation.basis_inverse_left` (proof elided · prova elidida)

```lean
theorem basis_inverse_left : basisInv * basis = (1:M) := …
```

**theorem** `F1Atrator.OpticalPopulation.basis_inverse_right` (proof elided · prova elidida)

```lean
theorem basis_inverse_right : basis * basisInv = (1:M) := …
```

**theorem** `F1Atrator.OpticalPopulation.sum_difference_conjugacy` (proof elided · prova elidida)

```lean
theorem sum_difference_conjugacy (b : ℝ) :
    basisInv * T b * basis = !![(1:ℝ),0;0,1-2*b] := …
```

**theorem** `F1Atrator.OpticalPopulation.reading_in_sum_difference_basis` (proof elided · prova elidida)

```lean
theorem reading_in_sum_difference_basis :
    basisInv * R * basis = !![(1:ℝ),0;0,0] := …
```

**theorem** `F1Atrator.OpticalPopulation.letter_before_normalization` (proof elided · prova elidida)

```lean
theorem letter_before_normalization (b : ℝ) :
    A b - (2*b) • (1:M) = (-(2*b)) • R := …
```

**theorem** `F1Atrator.OpticalPopulation.normalized_letter` (proof elided · prova elidida)

```lean
theorem normalized_letter (b : ℝ) (hb : b ≠ 0) :
    (-(2*b))⁻¹ • (A b - (2*b) • (1:M)) = R := …
```

**theorem** `F1Atrator.OpticalPopulation.annihilating_polynomial` (proof elided · prova elidida)

```lean
theorem annihilating_polynomial (b : ℝ) :
    A b * (A b - (2*b) • (1:M)) = 0 := …
```

**theorem** `F1Atrator.OpticalPopulation.strict_transient_factor` (proof elided · prova elidida)

```lean
theorem strict_transient_factor {b : ℝ} (hb : 0 < b) (hbhalf : b < 1/2) :
    -1 < 1-2*b ∧ 1-2*b < 1 ∧ 0 < 1-2*b := …
```

**theorem** `F1Atrator.OpticalPopulation.zero_beta_control` (proof elided · prova elidida)

```lean
theorem zero_beta_control : T 0 = (1:M) := …
```

**theorem** `F1Atrator.OpticalPopulation.affine_no_fixed` (proof elided · prova elidida)

```lean
theorem affine_no_fixed (x : ℝ) : x+1 ≠ x := …
```

### `TGLExt.Palavra` · v392 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Palavra.lean)

> # PALAVRA — a leitura cria o objeto   [pedra nomeada pelo operador, 07/10/2026]
>
> ## O nome (verbatim por sha256 `e1544694c265bef0…`, 07/10/2026)
>
> > «concordo e confirmo tudo e essa pedra se chama (olha a beleza lexical): PALAVRA»
>
> ## A letra e a palavra (verbatim por sha256 `259a1bf14a66fbc9…`, 07/10/2026)
>
> > «polinômio aniquilador normalizado=letra (por isso palavra, mas ali como letra)»
>
> O polinômio aniquilador normalizado, `q(T)/q(0)`, que é o Nome como projeção espectral (`WordExistence`, v89;
> `InfiniteWord`, v94) e que a casa chamava de «palavra», é a LETRA. PALAVRA é a leitura que, com as letras,
> cria o objeto: do Nome (posto relativo) à identidade (relação de contorno).
>
> ## A cunhagem do operador (verbatim por sha256 `f2a4b509946edc05…`, 07/10/2026)
>
> > «vc disse que a leitura não acrescenta o objeto, e vc tem razão, porque a LEITURA CRIA o objeto,
> > antes da leitura o objeto é Nome (posto relativo), após a leitura o objeto é identidade,
> > relação de contorno»
>
> ## O que esta pedra compõe (nada novo além de um lema de uma linha; o resto já está no kernel)
>
> * **ANTES da leitura — a face não fecha.** `the_face_does_not_close`: o boost real `B(s)` só é a
>   identidade em `s = 0`. A rapidez corre pela reta inteira sem voltar: a posição é RELATIVA
>   (ao zero escolhido), não há contorno. [lema novo, uma linha: `sinh s = 0 ⟹ s = 0`]
> * **A leitura — a face lida no ângulo.** `Circle.exp (κ·t)` (`ChatgptAudit.PolarPeriod016`):
>   ler o parâmetro do boost como ângulo.
> * **APÓS a leitura — a relação de contorno.** `the_reading_creates_the_contour`: a leitura
>   identifica `t` com `u` exatamente módulo `P·ℤ` (o quociente angular é FIEL) se e só se
>   `κ·P = ±2π` — uma volta inteira, nem mais nem menos. É a identificação que fecha o contorno.
>   [`faithful_period_iff`, já no kernel]
> * **A identidade criada.** `the_read_face_closes`: o boost continuado à rapidez `2π·i` é a
>   identidade (`wick_boost_two_pi`, já no kernel). E o contorno fiel dá a temperatura,
>   `1/P = κ/2π` (`reciprocal_temperature`, já no kernel), que entra no balanço de Clausius do
>   segmento de boost (`boost_defect_with_derived_period`, já no kernel).
> * **A primeira leitura identifica; reler não acrescenta.** `the_first_reading_identifies`
>   (`the_observer_reads_the_angle`: `P₊·𝒪_θ = e^{iθ}·P₊`) e `rereading_adds_nothing`
>   (`observing_adds_nothing`: `P₊·(P₊·𝒪_θ) = P₊·𝒪_θ`), já no kernel. A docstring do kernel já
>   dizia: «A primeira leitura identifica; a segunda confirma que a operação não altera.»
>
> ## O que esta pedra NÃO afirma
>
> * Não afirma estado KMS: a continuação de Wick aqui é identidade de matrizes (a pedra de origem
>   diz o mesmo). O KMS da luz na cunha entra por citação (Bisognano–Wichmann 1975) [KNOWN].
> * Não cria as rotações que mudam a direção da luz: cada leitura cria o objeto do SEU plano. Esta
>   lê o plano do boost (t–x). A tela transversal (a helicidade) tem a sua leitura (D1′). Os planos
>   que giram uma direção nula noutra não têm leitura tipada no kernel.
> * A leitura ontoló …

**theorem** `TGLExt.Palavra.the_face_does_not_close` (proof elided · prova elidida)

> ★ **ANTES DA LEITURA, A FACE NÃO FECHA.** O boost real só é a identidade em `s = 0`:
>     a rapidez não volta; a posição é relativa.

```lean
theorem the_face_does_not_close (s : ℝ) (h : TGLExt.boost s = 1) : s = 0 := …
```

**theorem** `TGLExt.Palavra.the_reading_creates_the_contour` (proof elided · prova elidida)

> ★ **A LEITURA CRIA O CONTORNO.** A identificação angular é fiel exatamente com uma volta.

```lean
theorem the_reading_creates_the_contour {kappa period : ℝ} (hk : kappa ≠ 0) :
    AngularQuotientFaithful kappa period ↔
      kappa*period = 2*Real.pi ∨ kappa*period = -(2*Real.pi) := …
```

**theorem** `TGLExt.Palavra.the_read_face_closes` (proof elided · prova elidida)

> ★ **A FACE LIDA FECHA.** O boost continuado à rapidez `2π·i` é a identidade.

```lean
theorem the_read_face_closes :
    wickW⁻¹ * complexBoost (Complex.I*((2*Real.pi : ℝ) : ℂ)) * wickW = 1 := …
```

**theorem** `TGLExt.Palavra.the_contour_gives_the_temperature` (proof elided · prova elidida)

> ★ **O CONTORNO FIEL DÁ A TEMPERATURA.** `1/P = κ/2π`.

```lean
theorem the_contour_gives_the_temperature {kappa period : ℝ} (hk : 0 < kappa) (hp : 0 < period)
    (h : AngularQuotientFaithful kappa period) : 1/period = kappa/(2*Real.pi) := …
```

**theorem** `TGLExt.Palavra.the_first_reading_identifies` (proof elided · prova elidida)

> ★ **A PRIMEIRA LEITURA IDENTIFICA.** Da forma de duas faces, a face com a sua fase.

```lean
theorem the_first_reading_identifies (θ : ℝ) :
    TGLExt.projPlus * TGLExt.angFamily θ = Complex.exp ((θ : ℂ) * Complex.I) • TGLExt.projPlus := …
```

**theorem** `TGLExt.Palavra.rereading_adds_nothing` (proof elided · prova elidida)

> ★ **RELER NÃO ACRESCENTA.**

```lean
theorem rereading_adds_nothing (θ : ℝ) :
    TGLExt.projPlus * (TGLExt.projPlus * TGLExt.angFamily θ) = TGLExt.projPlus * TGLExt.angFamily θ := …
```

**theorem** `TGLExt.Palavra.the_reading_creates_the_object` (proof elided · prova elidida)

> ★★★ **A LEITURA CRIA O OBJETO** (a cláusula composta): antes, a face não fecha; a leitura
>     fecha o contorno com uma volta e dá a temperatura; a face lida fecha em `2π`; a primeira
>     leitura identifica e reler não acrescenta.

```lean
theorem the_reading_creates_the_object :
    (∀ s : ℝ, TGLExt.boost s = 1 → s = 0) ∧
    (wickW⁻¹ * complexBoost (Complex.I*((2*Real.pi : ℝ) : ℂ)) * wickW = 1) ∧
    (∀ kappa period : ℝ, kappa ≠ 0 →
      (AngularQuotientFaithful kappa period ↔
        kappa*period = 2*Real.pi ∨ kappa*period = -(2*Real.pi))) ∧
    (∀ kappa period : ℝ, 0 < kappa → 0 < period →
      AngularQuotientFaithful kappa period → 1/period = kappa/(2*Real.pi)) ∧
    (∀ θ : ℝ, TGLExt.projPlus * (TGLExt.projPlus * TGLExt.angFamily θ) =
      TGLExt.projPlus * TGLExt.angFamily θ) := …
```

