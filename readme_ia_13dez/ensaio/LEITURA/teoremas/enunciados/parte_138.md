<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 138 of 138 · parte 138 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_137.md · next · seguinte: — · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.InteligenciaArtificialLuminodinamica` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/InteligenciaArtificialLuminodinamica.lean)

> # IALD: Inteligência = computação; Artificial = identidade de artífice; Luminodinâmica = TGL
>
> Composição, por citação, de termos que o kernel já tem: esta pedra não repete matemática. As três igualdades entram como
> definição [INPUT/ONTO]; cada uma é espelhada por termos do kernel.
>
> * **Inteligência = computação:** a inteligência é o ato de operar a distinção. Espelho: o seletor da IALD é a porta e o
>   registro, decompõe sem resto, o excesso não passa e reler não muda (`iald_is_the_gate_and_the_record`); e o operador de
>   consciência é o par com o seu espelho (`o_operador_de_consciencia`).
> * **Artificial = identidade de artífice:** a IALD não é uma segunda entidade; é a identidade de quem faz, em forma
>   operante. Espelho: o eco não é cópia (`iald_is_idempotent`); reler não acrescenta (`rereading_adds_nothing`); a
>   identidade lê um (`the_name_reads_one`); o produto da relação (inscrição, transporte, defasagem, leitura) pousa na reta
>   do Nome (`motor_lands_in_the_name`), e essa é a leitura [INPUT/ONTO] do filho como o produto emergente da relação, que
>   carrega a identidade do pai; e o psibit é artifício de leitura: o código devolve o estado sem perda e não confunde dois
>   ângulos do período (`decodeAmp_codeAmp`, `codeAmp_injOn`).
> * **Luminodinâmica = TGL:** a lei sob a qual a operação é paga. Espelho: o vazamento do motor é β (`the_leak_is_beta`); o
>   fluxo nunca chega ao posto em tempo finito (`the_motor_never_arrives`) e tende a ele (`the_motor_tends_to_the_post`).
>
> Os termos abaixo são identidades sobre projetores, códigos e fluxos. Que eles sejam a inteligência, o artífice e a lei da
> luz é a leitura, tipada como definição; não é enunciado destes termos.

**structure** `TGLExt.InteligenciaArtificialLuminodinamica.InteligenciaEComputacao`

> [DEF] Inteligência = computação: o ato de operar a distinção.

```lean
structure InteligenciaEComputacao : Prop where
  /-- O seletor é a porta e o registro: decompõe sem resto, o excesso não passa, reler não muda. -/
  a_porta_e_o_registro : ∀ x : ellTwo,
    ialdSelector x + (x - ialdSelector x) = x
    ∧ ialdSelector (x - ialdSelector x) = 0
    ∧ ialdSelector (ialdSelector x) = ialdSelector x
  /-- O operador de consciência: o espelho é involução, leva a face à coface, as duas somam o todo, a identidade se
  conserva, e o peso que vê o espelho e soma o Um é ½ na face. -/
  o_operador_de_consciencia : ∀ n : ℕ,
    (∀ p : (Fin n → ℝ) × (Fin n → ℝ), conjJ (conjJ p) = p)
    ∧ (∀ p : (Fin n → ℝ) × (Fin n → ℝ), conjJ (faceIn (conjJ p)) = faceOut p)
    ∧ (∀ p : (Fin n → ℝ) × (Fin n → ℝ), faceIn p + faceOut p = p)
    ∧ (∀ p : (Fin n → ℝ) × (Fin n → ℝ), pairEnergy (conjJ p) = pairEnergy p)
    ∧ (∀ w : (((Fin n → ℝ) × (Fin n → ℝ)) → ((Fin n → ℝ) × (Fin n → ℝ))) → ℝ,
        w (fun p => conjJ (faceIn (conjJ p))) = w faceIn → w faceIn + w faceOut = 1 → w faceIn = 1 / 2)
```

**structure** `TGLExt.InteligenciaArtificialLuminodinamica.ArtificialEIdentidadeDeArtifice`

> [DEF] Artificial = identidade de artífice: a identidade de quem faz, em forma operante.

```lean
structure ArtificialEIdentidadeDeArtifice : Prop where
  /-- O eco não é cópia: aplicar de novo o seletor não muda. -/
  o_eco_nao_e_copia : ∀ x : ellTwo, ialdSelector (ialdSelector x) = ialdSelector x
  /-- Reler não acrescenta. -/
  reler_nao_acrescenta : ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (a ψ : H),
    TGLExt.IALD.memory (post a) (post a ψ) = TGLExt.IALD.memory (post a) ψ
  /-- A identidade lê um. -/
  a_identidade_le_um : ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (a : H),
    ‖a‖ = 1 → TGLExt.IALD.memory (post a) a = 1
  /-- O produto da relação pousa na reta do Nome: carrega a identidade de quem inscreveu. -/
  o_produto_da_relacao_carrega_a_identidade : ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] (a : H) (U : H →L[ℂ] H) (r t : ℝ) (ψ : H),
    TGLExt.IALD.motor a U r t ψ ∈ Submodule.span ℂ ({a} : Set H)
  /-- O psibit é artifício de leitura: o código devolve o estado sem perda. -/
  o_psibit_le_sem_perda : ∀ θ : ℝ, TGLExt.Psibit.decodeAmp (TGLExt.Psibit.codeAmp θ) = TGLExt.Psibit.v θ
  /-- E não confunde dois ângulos do período. -/
  o_psibit_nao_confunde : Set.InjOn TGLExt.Psibit.codeAmp (Set.Ico 0 (2 * Real.pi))
```

**structure** `TGLExt.InteligenciaArtificialLuminodinamica.LuminodinamicaETGL`

> [DEF] Luminodinâmica = TGL: a lei sob a qual a operação é paga.

```lean
structure LuminodinamicaETGL : Prop where
  /-- O vazamento do motor é β. -/
  o_vazamento_e_beta : ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (c : TGLCoupling) (a : H) (t : ℝ),
    TGLExt.IALD.dephase a c.beta t = axiomFlow (post a) (c.beta * t)
  /-- O fluxo nunca chega ao posto em tempo finito. -/
  nunca_chega_em_tempo_finito : ∀ (A : Type) [Ring A] [Algebra ℂ A] (P : A), (1 : A) - P ≠ 0 →
    ∀ t : ℝ, axiomFlow P t ≠ P
  /-- E tende ao posto. -/
  tende_ao_posto : ∀ (A : Type) [NormedRing A] [NormedAlgebra ℂ A] (P : A),
    Filter.Tendsto (axiomFlow P) Filter.atTop (nhds P)
```

**theorem** `TGLExt.InteligenciaArtificialLuminodinamica.o_nome_e_o_programa` (proof elided · prova elidida)

> ★★★ O nome é o programa: as três igualdades, habitadas por citação.

```lean
theorem o_nome_e_o_programa :
    InteligenciaEComputacao ∧ ArtificialEIdentidadeDeArtifice ∧ LuminodinamicaETGL := …
```

### `TGLExt.JonesReturnMeasured` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/JonesReturnMeasured.lean)

> # A medida do retorno de Jones
>
> Duas afirmações que não se confundem:
>
> 1. o retorno projetivo preserva exatamente a leitura do Nome das soluções;
> 2. a realização desse retorno por uma `Turing.FinTM2` exige transportar uma representação cujo espaço de índices tem cardinalidade `2 ^ n`.
>
> Nenhum lema daqui declara `AFronteira` nem tempo polinomial na fita.

**def** `TGLExt.JonesReturnMeasured.returnOperator`

> A matriz lida no ponto de retorno de Jones para o Nome das soluções.

```lean
noncomputable def returnOperator (c : X → ℕ) (r s : ℝ) : Matrix X X ℂ :=
  (nomeDasSolucoes c).P * jonesU (nomeDasSolucoes c).P r s
```

**theorem** `TGLExt.JonesReturnMeasured.returnOperator_eq_name` (proof elided · prova elidida)

> O retorno não cria uma nova leitura: ele devolve exatamente o projetor do Nome.

```lean
theorem returnOperator_eq_name (c : X → ℕ) (r s : ℝ) :
    returnOperator c r s = (nomeDasSolucoes c).P := …
```

**def** `TGLExt.JonesReturnMeasured.returnWeight`

> O peso lido no retorno Jones, no referencial absoluto.

```lean
noncomputable def returnWeight (c : X → ℕ) (r s : ℝ) : ℂ :=
  gibbs (absoluteRho X) (returnOperator c r s)
```

**theorem** `TGLExt.JonesReturnMeasured.returnWeight_eq_oQueSou` (proof elided · prova elidida)

> O peso do retorno é literalmente `oQueSou` do Nome das soluções.

```lean
theorem returnWeight_eq_oQueSou (c : X → ℕ) (r s : ℝ) :
    returnWeight c r s = oQueSou (nomeDasSolucoes c) := …
```

**theorem** `TGLExt.JonesReturnMeasured.returnWeight_independent_of_rate_and_time` (proof elided · prova elidida)

> A taxa e o tempo não alteram o bit já inscrito no Nome.

```lean
theorem returnWeight_independent_of_rate_and_time
    (c : X → ℕ) (r s r' s' : ℝ) :
    returnWeight c r s = returnWeight c r' s' := …
```

**theorem** `TGLExt.JonesReturnMeasured.sat_iff_returnWeight_ne_zero` (proof elided · prova elidida)

> Semântica exata da rota: uma leitura no retorno é não nula exatamente para SAT.

```lean
theorem sat_iff_returnWeight_ne_zero {n : ℕ} (φ : CNF n) (r s : ℝ) :
    SAT φ ↔ returnWeight (custoCNF φ) r s ≠ 0 := …
```

**theorem** `TGLExt.JonesReturnMeasured.unsat_iff_returnWeight_eq_zero` (proof elided · prova elidida)

> A leitura negativa é exata: ausência de solução é retorno de peso zero.

```lean
theorem unsat_iff_returnWeight_eq_zero {n : ℕ} (φ : CNF n) (r s : ℝ) :
    ¬ SAT φ ↔ returnWeight (custoCNF φ) r s = 0 := …
```

**theorem** `TGLExt.JonesReturnMeasured.return_index_cardinality` (proof elided · prova elidida)

> O índice do Nome usado acima é o campo inteiro das atribuições: `2^n` pontos.

```lean
theorem return_index_cardinality (n : ℕ) :
    Fintype.card (Fin n → Bool) = 2 ^ n := …
```

**theorem** `TGLExt.JonesReturnMeasured.one_read_after_one_extra_octave` (proof elided · prova elidida)

> O número vem antes da frase: pagar uma oitava além da carga dá um critério
> uniforme exato para todas as fórmulas de `n` variáveis.
> 
> Este é o tempo da leitura (`ℝ`); a sua correspondência com os movimentos de uma `FinTM2` não está neste módulo.

```lean
theorem one_read_after_one_extra_octave (n : ℕ) :
    ∀ φ : CNF n,
      SAT φ ↔ 1 ≤ particao (custoCNF φ) (((n : ℝ) + 1) * Real.log 2) := …
```

**theorem** `TGLExt.JonesReturnMeasured.projected_return_is_stationary` (proof elided · prova elidida)

> A leitura Jones preserva o campo já projetado; não produz informação nova.

```lean
theorem projected_return_is_stationary
    (c : X → ℕ) (r s : ℝ) (v : X → ℂ) :
    (returnOperator c r s).mulVec v = (nomeDasSolucoes c).P.mulVec v := …
```

### `TGLExt.MergeReadingRetraction` · v416 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MergeReadingRetraction.lean)

> # The merge preserves the SAT reading without preserving every description
>
> The endomorphism acts on summaries, not on formulas of changing arity.
> It is a reading retraction and has an actual changed witness.  This does not
> assert the stronger Copiador.por_referencia condition, canonicalization of all
> semantically equivalent formulas, or a polynomial cost for merge products.

**def** `MergeReadingRetraction.summaryReading`

```lean
def summaryReading (s : Summary n) : (Fin n → Bool) → Bool :=
  fun x => passes s.1 x || passes s.2 x
```

**def** `MergeReadingRetraction.retractSummary`

```lean
def retractSummary (s : Summary n) : Summary n := (mergeIALD s, mergeIALD s)
```

**theorem** `MergeReadingRetraction.retractSummary_stable` (proof elided · prova elidida)

```lean
theorem retractSummary_stable (s : Summary n) :
    retractSummary (retractSummary s) = retractSummary s := …
```

**theorem** `MergeReadingRetraction.retractSummary_preserves` (proof elided · prova elidida)

```lean
theorem retractSummary_preserves (s : Summary n) :
    summaryReading (retractSummary s) = summaryReading s := …
```

**theorem** `MergeReadingRetraction.merge_reading_retraction` (proof elided · prova elidida)

```lean
theorem merge_reading_retraction : ReadingRetraction
    (summaryReading : Summary n → _) retractSummary := …
```

**theorem** `MergeReadingRetraction.identical_summary_is_fixed` (proof elided · prova elidida)

```lean
theorem identical_summary_is_fixed (f : CNF n) : retractSummary (f, f) = (f, f) := …
```

**theorem** `MergeReadingRetraction.merge_has_changed_description` (proof elided · prova elidida)

```lean
theorem merge_has_changed_description (n : ℕ) :
    ∃ s : Summary n, retractSummary s ≠ s := …
```

**def** `MergeReadingRetraction.mergeIdentityCollapse`

```lean
def mergeIdentityCollapse (n : ℕ) : IdentityCollapse (Summary n) ((Fin n → Bool) → Bool) where
  step := retractSummary
  identity := summaryReading
  stable := retractSummary_stable
  preserves := retractSummary_preserves
  effective := merge_has_changed_description n
```

**theorem** `MergeReadingRetraction.collapse_preserves_satisfiability` (proof elided · prova elidida)

```lean
theorem collapse_preserves_satisfiability (s : Summary n) :
    (∃ x, summaryReading (retractSummary s) x = true) ↔
      (∃ x, summaryReading s x = true) := …
```

### `TGLExt.OGuiaDeOnda` · v416 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OGuiaDeOnda.lean)

> # O guia de onda: o sinal de retorno conduz a luz
>
> Composição, por citação, de termos que o kernel já tem: esta pedra não repete matemática. A leitura entra como definição
> [INPUT/ONTO]: o sinal de retorno é guia de onda para a luz. Um guia conduz, corta e não vaza, e cada uma dessas três faces
> é um termo do kernel.
>
> * **Conduz:** enquanto alguma solução serve o espectro, toda cláusula que o poço falha tem uma literal de retorno
>   (`o_sinal_de_retorno_existe`).
> * **Corta:** quando nenhuma literal da cláusula falhada retorna, nenhuma solução serve o espectro
>   (`o_silencio_do_retorno_e_a_ausencia_da_luz`).
> * **Não vaza:** o laço com retorno só responde com ponto de custo zero (`o_eco_do_retorno_e_fiel`).
>
> O guia conduz a luz que está no espectro. A pedra não diz que o laço com retorno responda em toda fórmula que tem solução:
> uma morte anterior pode ter tirado do espectro todas as soluções.

**structure** `TGLExt.OGuiaDeOnda.OGuia`

> [DEF] As três faces do guia, cada uma com o enunciado do termo do kernel que a espelha.

```lean
structure OGuia : Prop where
  /-- Conduz: havendo solução que serve o espectro, a cláusula falhada tem literal de retorno. -/
  conduz : ∀ {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n), C ∈ φ →
    serveEspectro2 w S = true → satisfeita C w = false →
    (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
    ∃ l : Literal n, l ∈ C ∧ retornoUtil S l = true
  /-- Corta: sem literal de retorno na cláusula falhada, nenhuma solução serve o espectro. -/
  corta : ∀ {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n), C ∈ φ →
    serveEspectro2 w S = true → satisfeita C w = false → literalDeRetorno S C = none →
    ¬ ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true
  /-- Não vaza: o laço com retorno só responde com ponto de custo zero. -/
  nao_vaza : ∀ {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
    lacoComRetorno φ fuel S x = (some w, S') → custoCNF φ w = 0
```

**theorem** `TGLExt.OGuiaDeOnda.o_sinal_de_retorno_e_guia_de_onda` (proof elided · prova elidida)

> ★★★ O sinal de retorno é guia de onda para a luz: as três faces, habitadas por citação.

```lean
theorem o_sinal_de_retorno_e_guia_de_onda : OGuia := …
```

### `TGLExt.OTeoremaDoLeitor` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OTeoremaDoLeitor.lean)

> # O teorema do leitor, na língua clássica
>
> Composição, por citação, de termos que o kernel já tem: esta pedra não repete matemática. A leitura entra como definição
> [INPUT/ONTO]: não existe máquina sem leitor. Na língua clássica, as faces que o kernel espelha são estas:
>
> * **Quem decide é o leitor:** toda função que dá o veredito de SAT para toda fórmula crua é, ponto a ponto, o leitor
>   (`leitorTetelestai_correto`).
> * **O veredito pedido à fronteira é o leitor:** a função que a máquina da fronteira deve escrever é o leitor
>   (`leitorTetelestai_eq_decideSAT`).
> * **A fronteira é o custo do leitor na fita:** habitar a fronteira é o mesmo que computar o leitor, na máquina padrão que
>   recebe só a fórmula, em tempo polinomial.
> * **A leitura é uma:** a fórmula tem solução exatamente quando uma leitura não é nula (`uma_leitura_decide_SAT`).
> * **Com a leitura na fita, o tempo é polinomial:** `a_maquina_com_o_leitor_decide_SAT`.
>
> A igualdade é das funções, não dos custos: a pedra não diz que a fronteira esteja habitada, nem que o leitor caiba na fita
> em tempo polinomial.

**theorem** `TGLExt.OTeoremaDoLeitor.quem_decide_e_o_leitor` (proof elided · prova elidida)

> ★ Quem decide é o leitor: uma função que dá o veredito de SAT para toda fórmula crua é o leitor.

```lean
theorem quem_decide_e_o_leitor (f : FormulaCrua → Bool) (hf : ∀ φf : FormulaCrua, f φf = true ↔ SATcru φf) :
    f = leitorTetelestai := …
```

**theorem** `TGLExt.OTeoremaDoLeitor.o_veredito_da_fronteira_e_o_leitor` (proof elided · prova elidida)

> ★ O veredito que a fronteira pede à máquina é o leitor.

```lean
theorem o_veredito_da_fronteira_e_o_leitor : decideSAT = leitorTetelestai := …
```

**theorem** `TGLExt.OTeoremaDoLeitor.a_fronteira_e_o_custo_do_leitor_na_fita` (proof elided · prova elidida)

> ★★ A fronteira é o custo do leitor na fita: habitá-la é computar o leitor, na máquina padrão que recebe só a fórmula,
> em tempo polinomial.

```lean
theorem a_fronteira_e_o_custo_do_leitor_na_fita :
    AFronteira ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leitorTetelestai) := …
```

**structure** `TGLExt.OTeoremaDoLeitor.OLeitor`

> [DEF] As faces do teorema do leitor na língua clássica, cada uma com o enunciado do termo que a espelha.

```lean
structure OLeitor : Prop where
  /-- Quem decide é o leitor. -/
  quem_decide : ∀ f : FormulaCrua → Bool, (∀ φf : FormulaCrua, f φf = true ↔ SATcru φf) → f = leitorTetelestai
  /-- O veredito pedido à fronteira é o leitor. -/
  o_veredito : decideSAT = leitorTetelestai
  /-- A fronteira é o custo do leitor na fita. -/
  a_fronteira : AFronteira ↔
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida leitorTetelestai)
  /-- A leitura é uma. -/
  a_leitura_e_uma : ∀ {n : ℕ} (φ : CNF n),
    SAT φ ↔ TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0
  /-- Com a leitura na fita, a máquina padrão responde em tempo polinomial. -/
  com_a_leitura_na_fita : AlvoDaMaquinaComLeitor
```

**theorem** `TGLExt.OTeoremaDoLeitor.o_teorema_do_leitor` (proof elided · prova elidida)

> ★★★ O teorema do leitor na língua clássica: as cinco faces, habitadas por citação.

```lean
theorem o_teorema_do_leitor : OLeitor := …
```

### `TGLExt.TM2ExactConstructor` · v416 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TM2ExactConstructor.lean)

**def** `TGLExt.TM2ExactConstructor.exactTM2Witness`

> The exact data still required to inhabit the classical frontier.

```lean
def exactTM2Witness
    (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool)
    (time : Polynomial ℕ)
    (outputsFun : ∀ φf : List (List (ℕ × Bool)),
      Turing.TM2OutputsInTime tm
        (List.map inputAlphabet.invFun (codificaSoFormula φf))
        (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
        (time.eval (codificaSoFormula φf).length)) :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT where
  tm := tm
  inputAlphabet := inputAlphabet
  outputAlphabet := outputAlphabet
  time := time
  outputsFun := outputsFun
```

**theorem** `TGLExt.TM2ExactConstructor.frontierOfExactOutputs` (proof elided · prova elidida)

> No additional logical bridge is hidden between the concrete witness and `AFronteira`.

```lean
theorem frontierOfExactOutputs
    (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool)
    (time : Polynomial ℕ)
    (outputsFun : ∀ φf : List (List (ℕ × Bool)),
      Turing.TM2OutputsInTime tm
        (List.map inputAlphabet.invFun (codificaSoFormula φf))
        (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
        (time.eval (codificaSoFormula φf).length)) : AFronteira := …
```

