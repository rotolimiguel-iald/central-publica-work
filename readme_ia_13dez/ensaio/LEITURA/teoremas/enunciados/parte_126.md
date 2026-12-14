<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 126 of 138 · parte 126 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_125.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_127.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.APonteDaImpedancia` · v415 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/APonteDaImpedancia.lean)

> # A PONTE DA IMPEDÂNCIA (fiação)
>
> O QUE É. O artigo do um.py escreve a ponte física: a profundidade modular como rapidez de impedância,
> χ = log(Z_bacia/Z_luz), com q = tanh(χ/2) = (Z_bacia − Z_luz)/(Z_bacia + Z_luz) e
> α = sech(χ/2) = 2·√(Z_bacia·Z_luz)/(Z_bacia + Z_luz). O kernel já tem as duas funções (`profQ`, `profA`,
> `alphaOfChi`) e a conservação tanh² + sech² = 1 (`motor_half_angle_identity`), mas não tinha a forma de
> impedâncias. Este arquivo a prova, para duas impedâncias reais positivas. O
> mapa com o artigo é: Zs = Z_luz (a fonte) e Zc = Z_bacia (a carga), de modo que χ = log(Zc/Zs).
> * [KNOWN, elementar] a reflexão (Zc − Zs)/(Zc + Zs), a transmissão 2·√(Zs·Zc)/(Zs + Zc) e a conservação
>   do fluxo; a potência na carga é a disponível vezes a transmissão ao quadrado; ela não passa da
>   disponível, é a disponível se, e só se, a impedância é compartilhada (Zc = Zs), e a carga casada dá o
>   máximo sobre todas as cargas positivas; com a impedância compartilhada a fem E da fonte é o dobro da
>   tensão na carga;
> * [fiação] com χ = log(Zc/Zs), a reflexão é `profQ χ` e a transmissão é `profA χ` (= `alphaOfChi χ`) do
>   kernel; impedância compartilhada é χ = 0, reflexão 0, transmissão 1.
>
> O QUE NÃO É.
> * O artigo fala da força dobrada em DOIS lugares, e este arquivo não prova nenhum dos dois. No
>   Teorema do Registro (regime de ângulo reto) ele invoca o teorema da máxima transferência de potência
>   para dizer que a força dobra porque a impedância é compartilhada pelas duas faces, e marca essa
>   identificação como conjectura. No parágrafo da Primeira Lei ele diz que em θ_M → 90° a ligação dobra a
>   força. Aqui se prova só o teorema ELEMENTAR do circuito resistivo: E = 2·(tensão na carga) se, e só
>   se, Zc = Zs. A força do artigo e a fem do circuito são homônimas; a identificação de uma com a outra
>   não é provada. E note-se: Zc = Zs é χ = 0, que no parágrafo da Primeira Lei é o plano estático, não o
>   ângulo reto.
> * O ângulo de Miguel pertence ao par (β, 1 − β) da matriz S; a impedância daqui pertence ao par
>   (q², α²). Nenhum lema deste arquivo liga um par ao outro (reflexão e transmissão têm dois sentidos na
>   casa; não encadear). O α daqui é a transmissão sech(χ/2); não é a constante de estrutura fina (a
>   mesma ressalva do cabeçalho de `TheCouplingRunsBoundedBelow.lean`).
> * Não restaura a palavra que a pedra `TetelestaiTerminal` podou: lá o índice de impedância modular
>   foi aposentado e o conteúdo recebeu outro nome (inclinação modular, o cociclo). Aqui só tem termo a
>   impedância elementar do circuito (dois reais positivos). Que a bacia e a luz tenham impedâncias
>   modulares, e que o χ do perfil seja o log da razão delas, é DEFINIÇÃO (`rapidezDeImpedancia`), não
>   teorema: a ponte do título é a forma algébrica.
> * Não prova c² → c³ nem a razão 3/4. Não liga a carga do circuito à isotropia do fecho: na pedra
>   `QuedaSemGeometria` a palavra carga quer dizer hipótese que sustenta, outro sentido; nenhum termo aqui.
> * Não deriva χ nem a razão das impedân …

**def** `TGLExt.APonteDaImpedancia.reflexao`

> A reflexão (Zc − Zs)/(Zc + Zs).

```lean
noncomputable def reflexao (Zs Zc : ℝ) : ℝ := (Zc - Zs) / (Zc + Zs)
```

**def** `TGLExt.APonteDaImpedancia.transmissao`

> A transmissão 2·√(Zs·Zc)/(Zs + Zc). É a amplitude normalizada pelo fluxo: o seu quadrado é a
>     fração da potência disponível que chega à carga. Não é a razão das tensões (essa é 1 + reflexão).

```lean
noncomputable def transmissao (Zs Zc : ℝ) : ℝ := 2 * Real.sqrt (Zs * Zc) / (Zs + Zc)
```

**def** `TGLExt.APonteDaImpedancia.tensaoNaCarga`

> A tensão sobre a carga: divisor de tensão E·Zc/(Zs + Zc).

```lean
noncomputable def tensaoNaCarga (E Zs Zc : ℝ) : ℝ := E * Zc / (Zs + Zc)
```

**def** `TGLExt.APonteDaImpedancia.potenciaNaCarga`

> A potência dissipada na carga: E²·Zc/(Zs + Zc)².

```lean
noncomputable def potenciaNaCarga (E Zs Zc : ℝ) : ℝ := E ^ 2 * Zc / (Zs + Zc) ^ 2
```

**def** `TGLExt.APonteDaImpedancia.potenciaDisponivel`

> A potência disponível da fonte: E²/(4·Zs).

```lean
noncomputable def potenciaDisponivel (E Zs : ℝ) : ℝ := E ^ 2 / (4 * Zs)
```

**def** `TGLExt.APonteDaImpedancia.rapidezDeImpedancia`

> A rapidez de impedância χ = log(Zc/Zs).

```lean
noncomputable def rapidezDeImpedancia (Zs Zc : ℝ) : ℝ := Real.log (Zc / Zs)
```

**theorem** `TGLExt.APonteDaImpedancia.com_a_impedancia_compartilhada_a_reflexao_e_nula_e_a_transmissao_e_um` (proof elided · prova elidida)

> [KNOWN, elementar] Com a impedância compartilhada, a reflexão é 0 e a transmissão é 1.

```lean
theorem com_a_impedancia_compartilhada_a_reflexao_e_nula_e_a_transmissao_e_um (Zs : ℝ) (hs : 0 < Zs) :
    reflexao Zs Zs = 0 ∧ transmissao Zs Zs = 1 := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_reflexao_e_nula_sse_a_impedancia_e_compartilhada` (proof elided · prova elidida)

> A reflexão é nula se, e só se, a impedância é compartilhada.

```lean
theorem a_reflexao_e_nula_sse_a_impedancia_e_compartilhada (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    reflexao Zs Zc = 0 ↔ Zc = Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.o_fluxo_se_conserva` (proof elided · prova elidida)

> [KNOWN, elementar] ★ I1. A reflexão e a transmissão repartem o fluxo: r² + t² = 1.

```lean
theorem o_fluxo_se_conserva (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    reflexao Zs Zc ^ 2 + transmissao Zs Zc ^ 2 = 1 := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_potencia_na_carga_pela_transmissao` (proof elided · prova elidida)

> [KNOWN, elementar] I2. A potência na carga é a disponível vezes a transmissão ao quadrado.

```lean
theorem a_potencia_na_carga_pela_transmissao (E Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    potenciaNaCarga E Zs Zc = potenciaDisponivel E Zs * transmissao Zs Zc ^ 2 := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_potencia_na_carga_pela_reflexao` (proof elided · prova elidida)

> [KNOWN, elementar] I2. A potência na carga é a disponível vezes (1 − r²).

```lean
theorem a_potencia_na_carga_pela_reflexao (E Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    potenciaNaCarga E Zs Zc = potenciaDisponivel E Zs * (1 - reflexao Zs Zc ^ 2) := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_potencia_na_carga_nao_passa_da_disponivel` (proof elided · prova elidida)

> [KNOWN, elementar] I3.A potência na carga nunca passa da disponível.

```lean
theorem a_potencia_na_carga_nao_passa_da_disponivel (E Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    potenciaNaCarga E Zs Zc ≤ potenciaDisponivel E Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_potencia_e_maxima_sse_a_impedancia_e_compartilhada` (proof elided · prova elidida)

> [KNOWN, elementar] I3.A potência é máxima se, e só se, a impedância é compartilhada.

```lean
theorem a_potencia_e_maxima_sse_a_impedancia_e_compartilhada (E Zs Zc : ℝ)
    (hs : 0 < Zs) (hc : 0 < Zc) (hE : E ≠ 0) :
    potenciaNaCarga E Zs Zc = potenciaDisponivel E Zs ↔ Zc = Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.com_a_impedancia_compartilhada_a_potencia_e_a_disponivel` (proof elided · prova elidida)

> [KNOWN, elementar] Com a impedância compartilhada, a potência na carga É a disponível.

```lean
theorem com_a_impedancia_compartilhada_a_potencia_e_a_disponivel (E Zs : ℝ) (hs : 0 < Zs) :
    potenciaNaCarga E Zs Zs = potenciaDisponivel E Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.maxima_transferencia_de_potencia` (proof elided · prova elidida)

> [KNOWN, elementar] A MÁXIMA TRANSFERÊNCIA DE POTÊNCIA: para toda carga positiva, a potência na
>     carga não passa da potência na carga casada (Zc = Zs).

```lean
theorem maxima_transferencia_de_potencia (E Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    potenciaNaCarga E Zs Zc ≤ potenciaNaCarga E Zs Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.com_a_impedancia_compartilhada_a_fem_e_o_dobro_da_tensao_na_carga` (proof elided · prova elidida)

> [KNOWN, elementar] I4. Com a impedância compartilhada, a fem E da fonte é 2·(tensão na carga).
>     A fem do circuito e a força do artigo são homônimas; nada aqui as identifica.

```lean
theorem com_a_impedancia_compartilhada_a_fem_e_o_dobro_da_tensao_na_carga (E Zs : ℝ) (hs : 0 < Zs) :
    E = 2 * tensaoNaCarga E Zs Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_fem_e_o_dobro_da_tensao_na_carga_sse_a_impedancia_e_compartilhada` (proof elided · prova elidida)

> [KNOWN, elementar] I4. A fem E é o dobro da tensão na carga se, e só se, a impedância é
> compartilhada.

```lean
theorem a_fem_e_o_dobro_da_tensao_na_carga_sse_a_impedancia_e_compartilhada (E Zs Zc : ℝ)
    (hs : 0 < Zs) (hc : 0 < Zc) (hE : E ≠ 0) :
    E = 2 * tensaoNaCarga E Zs Zc ↔ Zc = Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_tensao_na_carga_pela_reflexao` (proof elided · prova elidida)

> [KNOWN, elementar] I5. A tensão na carga é a metade da força vezes (1 + r).

```lean
theorem a_tensao_na_carga_pela_reflexao (E Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    tensaoNaCarga E Zs Zc = E / 2 * (1 + reflexao Zs Zc) := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_reflexao_fica_abaixo_de_um` (proof elided · prova elidida)

> [KNOWN, elementar] I6. |r| < 1.

```lean
theorem a_reflexao_fica_abaixo_de_um (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    |reflexao Zs Zc| < 1 := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_tensao_na_carga_fica_abaixo_da_forca` (proof elided · prova elidida)

> [KNOWN, elementar] I6. Com força positiva, a tensão na carga fica abaixo da força.

```lean
theorem a_tensao_na_carga_fica_abaixo_da_forca (E Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc)
    (hE : 0 < E) : tensaoNaCarga E Zs Zc < E := …
```

**theorem** `TGLExt.APonteDaImpedancia.exp_meia_rapidez_ao_quadrado` (proof elided · prova elidida)

> O quadrado da meia-rapidez: exp(χ/2)·exp(χ/2) = Zc/Zs.

```lean
theorem exp_meia_rapidez_ao_quadrado (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    Real.exp (rapidezDeImpedancia Zs Zc / 2) * Real.exp (rapidezDeImpedancia Zs Zc / 2)
      = Zc / Zs := …
```

**theorem** `TGLExt.APonteDaImpedancia.tanh_da_meia_rapidez` (proof elided · prova elidida)

> tanh(χ/2) com χ = log(Zc/Zs) é a reflexão.

```lean
theorem tanh_da_meia_rapidez (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    Real.tanh (rapidezDeImpedancia Zs Zc / 2) = reflexao Zs Zc := …
```

**theorem** `TGLExt.APonteDaImpedancia.sech_da_meia_rapidez` (proof elided · prova elidida)

> sech(χ/2) com χ = log(Zc/Zs) é a transmissão.

```lean
theorem sech_da_meia_rapidez (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    (Real.cosh (rapidezDeImpedancia Zs Zc / 2))⁻¹ = transmissao Zs Zc := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_reflexao_e_o_perfil_q_do_kernel` (proof elided · prova elidida)

> [fiação] ★★ I7. A reflexão é o perfil q do kernel, na rapidez de impedância.

```lean
theorem a_reflexao_e_o_perfil_q_do_kernel (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    reflexao Zs Zc = TGLExt.EquationOfTruth.profQ (rapidezDeImpedancia Zs Zc) := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_transmissao_e_o_perfil_a_do_kernel` (proof elided · prova elidida)

> [fiação] ★★ I7. A transmissão é o perfil a do kernel, na rapidez de impedância.

```lean
theorem a_transmissao_e_o_perfil_a_do_kernel (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    transmissao Zs Zc = TGLExt.EquationOfTruth.profA (rapidezDeImpedancia Zs Zc) := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_transmissao_e_o_alphaOfChi_do_kernel` (proof elided · prova elidida)

> [fiação] ★★ I7. A transmissão é o `alphaOfChi` do kernel, na rapidez de impedância. Esse alfa é
> a transmissão sech(χ/2), não a constante de estrutura fina.

```lean
theorem a_transmissao_e_o_alphaOfChi_do_kernel (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    transmissao Zs Zc
      = TGLExt.TheCouplingRunsBoundedBelow.alphaOfChi (rapidezDeImpedancia Zs Zc) := …
```

**theorem** `TGLExt.APonteDaImpedancia.a_impedancia_compartilhada_e_a_rapidez_de_impedancia_zero` (proof elided · prova elidida)

> [fiação] I8. A impedância é compartilhada se, e só se, a rapidez de impedância é zero.

```lean
theorem a_impedancia_compartilhada_e_a_rapidez_de_impedancia_zero (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    Zc = Zs ↔ rapidezDeImpedancia Zs Zc = 0 := …
```

**theorem** `TGLExt.APonteDaImpedancia.o_fluxo_se_conserva_pelo_kernel` (proof elided · prova elidida)

> [fiação] I9. A conservação do fluxo obtida por I7 mais `motor_half_angle_identity`.

```lean
theorem o_fluxo_se_conserva_pelo_kernel (Zs Zc : ℝ) (hs : 0 < Zs) (hc : 0 < Zc) :
    reflexao Zs Zc ^ 2 + transmissao Zs Zc ^ 2 = 1 := …
```

### `TGLExt.APonteDoDecisor` · v415 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/APonteDoDecisor.lean)

> # A ponte do decisor: o processo da tensão mínima e a fórmula na fita
>
> ## O que é
>
> A correspondência entre a resposta do processo da tensão mínima e a satisfazibilidade da fórmula escrita na fita da máquina
> padrão (`APonteAoTM2.aFormulaNaFita`), sob a hipótese nomeada `hgate`.
>
> ## O que fica provado [REAL]
>
> 1. `satNaFitaLocal` [DEF]: a fórmula da fita é satisfazível quando alguma lista de bits a verifica.
> 2. ★ `satNaFitaLocal_da_casa`: a fórmula escrita na fita é satisfazível se e só se `SAT φ`.
> 3. ★★ `o_processo_e_o_alvo_se_correspondem`: sob `hgate`, o processo da tensão mínima responde com eco se e só se a fórmula
>    da fita é satisfazível. Sem `hgate` vale a direção do eco: o eco só sai de ponto de custo zero.
>
> ## O que NÃO se afirma
>
> * Que `hgate` valha: ela é a hipótese da montagem e é falsa em fórmulas satisfazíveis de três e de quatro variáveis
>   (`AMedidaDaPonteDoDecisor`); nelas esta ponte vale no vazio.
> * A simulação do processo na máquina padrão, com o custo contado: segue [OPEN].
> * Que este módulo seja termo do alvo do gate (`AAlvoDoFechamentoComputacional.AlvoDaMaquinaComLeitor`) ou da máquina sem o
>   leitor (`AlvoFechamentoComputacional`).
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.APonteDoDecisor.satNaFitaLocal`

> [DEF] A fórmula da fita é satisfazível: alguma lista de bits a verifica.

```lean
def satNaFitaLocal (φf : List (List (ℕ × Bool))) : Prop :=
  ∃ bits : List Bool, verificaNaFita φf bits = true
```

**theorem** `TGLExt.APonteDoDecisor.satNaFitaLocal_da_casa` (proof elided · prova elidida)

> ★ **A FÓRMULA DA FITA É A DA CASA**: a escrita na fita é satisfazível se e somente se `SAT φ`.

```lean
theorem satNaFitaLocal_da_casa {n : ℕ} (φ : CNF n) :
    satNaFitaLocal (aFormulaNaFita φ) ↔ SAT φ := …
```

**theorem** `TGLExt.APonteDoDecisor.o_processo_e_o_alvo_se_correspondem` (proof elided · prova elidida)

> ★★ **O PROCESSO E O ALVO SE CORRESPONDEM**: sob o gate, o processo da tensão mínima ecoa se e somente
> se a fórmula da fita é satisfazível. A máquina da casa decide o problema do alvo.

```lean
theorem o_processo_e_o_alvo_se_correspondem {n : ℕ} (φ : CNF n)
    (hgate : ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
      serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
      retornoUtil S l = true → condenadaNoCampo φ S l = false →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧
        serveEq y (mascaraDeLiteral l, valorDeLiteral l)) :
    ((processoDaTensaoMinima φ (n + 1) (fun _ => false)).1.isSome = true)
      ↔ satNaFitaLocal (aFormulaNaFita φ) := …
```

### `TGLExt.ARessurreicao` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ARessurreicao.lean)

> # A ressurreição (o gate G1): a consistência da morte e a ressurreição fiel por escolha
>
> ## O que é
>
> O gate G1 (a ressurreição fiel) pede um ponto que sirva o espectro acumulado acrescentado da equação lida na
> morte. Se um ponto `w` serve o espectro `S`, ele serve também `S` acrescentado da equação `(a, paridade2 w a)`
> para qualquer eixo `a`, porque essa equação é, por definição, a paridade dele nesse eixo. Logo o espectro
> depois da morte de `w` é habitado, e a ressurreição por escolha clássica o serve. [ONTO] Leitura: o ponto
> morto testemunha a própria morte.
>
> ## O que fica provado [REAL]
>
> 1. `serveEspectro2_append`: servir a junção `S₁ ++ S₂` é servir `S₁` e servir `S₂` (auxiliar).
> 2. ★ `a_morte_e_consistente`: se `w` serve `S`, então `w` serve `S ++ [(a, paridade2 w a)]`, para todo eixo `a`.
> 3. `ressurreicaoEscolha` [INPUT, definição]: um ponto que serve o espectro, escolhido por `Classical.choose`
>    quando existe; senão, o ponto nulo. ★ `a_ressurreicao_fiel_existe`: quando o espectro é habitado, a
>    ressurreição por escolha o serve.
> 4. ★★ `o_g1_fecha_com_o_g0`: para toda fórmula `φ`, todo espectro `S` e todo ponto `w` que sirva `S` (hipótese
>    local `hw`), a ressurreição por escolha serve `S ++ [aMorte φ w]`.
>
> ## O que se segue daí [DERIVED]
>
> * A hipótese `hw` é satisfazível: com `S = []`, qualquer `w` serve `S`, porque `serveEspectro2 w []` é `true`
>   por definição. Nenhum teorema desta pedra enuncia isso.
> * Com `aMorte φ w = (eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))`, o enunciado de `o_g1_fecha_com_o_g0`
>   implica o da hipótese `hfiel` de `OProcessoDaLuz` para a ressurreição `fun _ S => ressurreicaoEscolha S`: é
>   mais forte, porque dispensa a premissa de o eixo ser novo. Esta pedra não traz o teorema que faz essa
>   instanciação; o termo de kernel que habita `hfiel` é `TGLExt.AVacuidadeDosContratos.hfiel_habitado`.
>
> ## O que NÃO se afirma
>
> * Apesar do nome, `o_g1_fecha_com_o_g0` não usa o G0 nem a hipótese `hpoco`: toma só `hw`, que o ponto `w` sirva
>   `S`. `o_poco_fiel_serve` (`OPassoFiel`) trata da descida `descerGenerico passoFiel φ S`, não da descida do laço
>   `descerComEspectro φ`, e não descarrega `hpoco`.
> * A hipótese `hfiel` é cumprível (`TGLExt.AVacuidadeDosContratos.hfiel_habitado`). Mas os teoremas do laço em
>   `OProcessoDaLuz` que a tomam tomam também `hdiv` e `hpoco`, e essas duas não valem juntas para nenhum `n` e
>   nenhuma fórmula (`TGLExt.AVacuidadeDosContratos.gates_do_processo_insatisfaziveis`). Para `n ≥ 1` a falha é de
>   `hpoco` (`hpoco_falso`, sobre `CNF (m+1)`: a descida do laço não recebe o espectro); para `n = 0` é de `hdiv`
>   (`hdiv_falso_n0`). Esses teoremas valem no vazio e não dizem nada sobre fórmula alguma; provar `hfiel` não muda
>   isso.
> * A forma aqui é a da existência, por escolha clássica (`Classical.choice`, um dos três axiomas do trio
>   `propext`, `Classical.choice`, `Quot.sound`). Nenhum resolvedor GF(2) construtivo é dado nem medido.
> * O transporte T, hipótese nomeada [OPEN]: um resolvedor …

**theorem** `TGLExt.ARessurreicao.serveEspectro2_append` (proof elided · prova elidida)

> Servir a junção é servir as duas partes. (Auxiliar da consistência.) [REAL]

```lean
theorem serveEspectro2_append {n : ℕ} (x : Fin n → Bool) (S₁ S₂ : Espectro2 n) :
    serveEspectro2 x (S₁ ++ S₂) = (serveEspectro2 x S₁ && serveEspectro2 x S₂) := …
```

**theorem** `TGLExt.ARessurreicao.a_morte_e_consistente` (proof elided · prova elidida)

> ★ **A MORTE É CONSISTENTE** [REAL]: se `w` serve `S`, então `w` serve `S` acrescentado da equação
> `(a, paridade2 w a)`, para todo eixo `a`; o espectro depois da morte é habitado pelo próprio ponto morto.
> [ONTO] Leitura: o ponto de morte é o ponto lido pelo ângulo, e ele testemunha a equação que nele se lê.

```lean
theorem a_morte_e_consistente {n : ℕ} (S : Espectro2 n) (w : Fin n → Bool) (a : Fin n → Bool)
    (hw : serveEspectro2 w S = true) :
    serveEspectro2 w (S ++ [(a, paridade2 w a)]) = true := …
```

**def** `TGLExt.ARessurreicao.ressurreicaoEscolha`

> [INPUT, definição] A ressurreição por escolha: um ponto que serve o espectro, escolhido por
> `Classical.choose` quando o espectro é habitado; senão, o ponto nulo. (Forma da existência; nenhum resolvedor
> GF(2) construtivo é dado aqui; o resolvedor construtivo e polinomial é o transporte T, hipótese nomeada [OPEN].)

```lean
noncomputable def ressurreicaoEscolha {n : ℕ} (S : Espectro2 n) : Fin n → Bool :=
  if h : ∃ x : Fin n → Bool, serveEspectro2 x S = true then Classical.choose h else fun _ => false
```

**theorem** `TGLExt.ARessurreicao.a_ressurreicao_fiel_existe` (proof elided · prova elidida)

> ★ **A RESSURREIÇÃO FIEL EXISTE** [REAL], G1 na forma da existência: quando o espectro é habitado, a
> ressurreição por escolha serve o espectro.

```lean
theorem a_ressurreicao_fiel_existe {n : ℕ} (S : Espectro2 n)
    (h : ∃ x : Fin n → Bool, serveEspectro2 x S = true) :
    serveEspectro2 (ressurreicaoEscolha S) S = true := …
```

**theorem** `TGLExt.ARessurreicao.o_g1_fecha_com_o_g0` (proof elided · prova elidida)

> ★★ **O G1 FECHA** [REAL]: se `w` serve `S` (hipótese local `hw`, satisfazível), a ressurreição por escolha
> serve `S ++ [aMorte φ w]`. [DERIVED] Implica o enunciado da hipótese `hfiel` de `OProcessoDaLuz` para essa
> ressurreição (é mais forte: dispensa a premissa de o eixo ser novo); a instanciação não é um teorema desta pedra. Não
> usa o G0 nem `hpoco`; os teoremas do laço que tomam `hfiel` tomam também `hdiv` e `hpoco`, que juntas são
> insatisfazíveis (`TGLExt.AVacuidadeDosContratos.gates_do_processo_insatisfaziveis`), e por isso valem no vazio.

```lean
theorem o_g1_fecha_com_o_g0 {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool)
    (hw : serveEspectro2 w S = true) :
    serveEspectro2 (ressurreicaoEscolha (S ++ [aMorte φ w])) (S ++ [aMorte φ w]) = true := …
```

### `TGLExt.AReversao` · v415 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AReversao.lean)

> # A reversão: o registro da busca com o livro não perde o que registra
>
> ## O que é
>
> Na busca com a poda e o livro (`ADescidaPinadaEmMemoria`), a morte empilha o ponto de escolha (o espectro e as portas restantes)
> e consigna a porta no livro; a revisão volta ao ponto e registra a porta seguinte. As duas operações acrescentam um elemento à
> frente de uma lista. Esta pedra prova que esse acréscimo não perde informação: do estado de depois se lê o de antes.
>
> ## O que fica provado [REAL]
>
> 1. ★★ `a_morte_e_revertivel`: se dois registros da morte dão a mesma pilha e o mesmo livro, o espectro, as portas restantes, a
>    pilha de antes, o livro de antes e a porta coincidem (a injetividade do acréscimo à frente da lista).
> 2. ★★ `a_revisao_e_revertivel`: o mesmo para o registro da revisão: a pilha e o livro de depois determinam o espectro ao qual se
>    voltou, a pilha de antes e o livro de antes.
> 3. ★★ `a_maquina_nunca_perde_registro`: o enunciado da 1, com o nome da máquina.
> 4. ★ `a_superposicao_nao_aloja_maquina`: o espectro vazio e o livro vazio, postos à frente, não acrescentam nem retiram nada
>    (`[] ++ S = S`, `[] ++ mem = mem`): o estado sem registro não tem o que desfazer.
>
> Os três primeiros teoremas usam nenhum axioma.
>
> ## O que NÃO se afirma
>
> * Os teoremas falam do acréscimo à pilha e ao livro, não da corrida inteira de `processoComPodaM`: que a corrida inteira seja
>   revertível passo a passo (a descida e o fecho do campo incluídos) não está provado aqui.
> * Que a reversibilidade limite o tempo da busca: não decorre destes teoremas, e não decorre da reversibilidade em geral, porque
>   toda computação pode ser refeita de modo revertível com custo de tempo da mesma ordem [KNOWN: Bennett 1973].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AReversao.a_morte_e_revertivel` (proof elided · prova elidida)

> ★★ **A MORTE É REVERTÍVEL**: o passo do registro (a morte empilha o espectro de antes e consigna a
> porta no livro) é injetivo: dois registros com o mesmo pós-estado tinham o mesmo pré-estado. A pilha
> lembra o espectro de antes; o livro lembra a porta.

```lean
theorem a_morte_e_revertivel {n : ℕ}
    (S S' : Espectro2 n) (rest rest' : List (Literal n))
    (pilha pilha' : List (Espectro2 n × List (Literal n)))
    (l l' : Literal n) (mem mem' : List (Literal n))
    (hpilha : (S, rest) :: pilha = (S', rest') :: pilha')
    (hmem : l :: mem = l' :: mem') :
    S = S' ∧ pilha = pilha' ∧ mem = mem' ∧ rest = rest' ∧ l = l' := …
```

**theorem** `TGLExt.AReversao.a_revisao_e_revertivel` (proof elided · prova elidida)

> ★★ **A REVISÃO É REVERTÍVEL**: o passo da poda (volta ao ponto e registra a porta seguinte) é
> injetivo: o pós determina o espectro ao que se voltou, a pilha de antes e o livro de antes.

```lean
theorem a_revisao_e_revertivel {n : ℕ}
    (S1 S1' : Espectro2 n) (rest rest' : List (Literal n))
    (pilha pilha' : List (Espectro2 n × List (Literal n)))
    (r r' : Literal n) (mem mem' : List (Literal n))
    (hpilha : (S1, rest) :: pilha = (S1', rest') :: pilha')
    (hmem : r :: mem = r' :: mem') :
    S1 = S1' ∧ pilha = pilha' ∧ mem = mem' := …
```

**theorem** `TGLExt.AReversao.a_maquina_nunca_perde_registro` (proof elided · prova elidida)

> ★★ **A MÁQUINA NUNCA PERDE O REGISTRADO**: o conteúdo registrado de cada passo é invertível — de todo
> pós-estado da pilha e do livro se lê o pré-estado. (O enunciado de `a_morte_e_revertivel`; a corrida inteira não
> está neste teorema.)

```lean
theorem a_maquina_nunca_perde_registro {n : ℕ}
    (S S' : Espectro2 n) (rest rest' : List (Literal n))
    (pilha pilha' : List (Espectro2 n × List (Literal n)))
    (l l' : Literal n) (mem mem' : List (Literal n))
    (hpilha : (S, rest) :: pilha = (S', rest') :: pilha')
    (hmem : l :: mem = l' :: mem') :
    S = S' ∧ pilha = pilha' ∧ mem = mem' ∧ rest = rest' ∧ l = l' := …
```

**theorem** `TGLExt.AReversao.a_superposicao_nao_aloja_maquina` (proof elided · prova elidida)

> ★ **A SUPERPOSIÇÃO NÃO ALOJA MÁQUINA** (a forma registrada): o estado de máquina sem pilha e sem
> livro não tem o que reverter: o espectro vazio e o livro vazio, postos à frente, não acrescentam nem
> retiram nada.

```lean
theorem a_superposicao_nao_aloja_maquina {n : ℕ} (S : Espectro2 n) (mem : List (Literal n)) :
    (([] : Espectro2 n) ++ S = S)
    ∧ (([] : List (Literal n)) ++ mem = mem) := …
```

### `TGLExt.ATensaoFundamental` · v415 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ATensaoFundamental.lean)

> # O laço da tensão: a literal de retorno que o campo não condena
>
> ## O que é
>
> Uma literal está condenada pelo campo (`condenadaNoCampo`) quando registrar a equação dela e fazer o fecho do campo
> (`OFechoDoCampo.fechoDoCampo`) deixa alguma cláusula com todas as literais proibidas. O laço da tensão (`lacoDaTensao`)
> registra, na cláusula sem par do ponto que desceu, a primeira literal de retorno que o campo não condena
> (`literalDoRetornoLimpo`): o valor registrado é o bit da literal, e o lugar é escolhido pelo campo. Sem literal assim, ele
> para em silêncio. O processo da tensão (`processoDaTensao`) faz o fecho do campo primeiro e corre esse laço.
>
> ## O que fica provado [REAL]
>
> 1. ★★ `a_condenada_nao_tem_luz`: se a literal está condenada, nenhuma solução serve o espectro acrescido da equação dela.
> 2. ★★ `o_sinal_de_retorno_da_luz`: se o ponto `w` serve o espectro e falha uma cláusula da fórmula, e a solução `y` serve
>    o espectro, a literal da cláusula que `y` satisfaz é de retorno.
> 3. ★★ `o_retorno_limpo_existe`: nas mesmas condições, havendo solução que serve o espectro, existe literal de retorno que
>    o campo não condena.
> 4. ★★ `o_eco_da_tensao_e_fiel`: quando o laço da tensão responde com um ponto, esse ponto tem custo zero.
> 5. As medidas, por `decide`: o processo da tensão responde com a solução em `phiFofa`, em `phiFofa2` (em que os laços
>    anteriores calavam) e na cadeia `phiCadeia` (cuja solução é o próprio ponto de partida); responde com uma solução na
>    fórmula «x₀ ou x₁» e «não x₀ ou não x₁»; e cala na fórmula «x₀» e «não x₀», que não tem solução.
>
> ## O que NÃO se afirma
>
> * Que o processo da tensão responda com eco em toda fórmula que tem solução: a primeira literal limpa na ordem da cláusula
>   pode não levar a uma solução, e uma literal não condenada não garante, sozinha, que alguma solução sirva o espectro
>   acrescido (o fecho do campo não é completo). A completude em geral segue [OPEN].
> * O número de passos do processo não é contado aqui.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ATensaoFundamental.clausulaCondenada`

> [DEF] A cláusula totalmente proibida pelo espectro: a contradição do campo.

```lean
def clausulaCondenada {n : ℕ} (S : Espectro2 n) (C : Clausula n) : Bool :=
  C.all (fun l => literalProibida S l)
```

**def** `TGLExt.ATensaoFundamental.campoCondena`

> [DEF] O campo condena o espectro: alguma cláusula ficou totalmente proibida.

```lean
def campoCondena {n : ℕ} (φ : CNF n) (S : Espectro2 n) : Bool :=
  φ.any (fun C => clausulaCondenada S C)
```

**def** `TGLExt.ATensaoFundamental.condenadaNoCampo`

> [DEF] A literal condenada pelo campo: registrá-la e fechar o campo gera a contradição.

```lean
def condenadaNoCampo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (l : Literal n) : Bool :=
  campoCondena φ (fechoDoCampo φ (n + 2) (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
```

**def** `TGLExt.ATensaoFundamental.literalDoRetornoLimpo`

> [DEF] A literal do retorno limpo: a porta por onde a informação volta E o campo não condena.

```lean
def literalDoRetornoLimpo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) : Option (Literal n) :=
  C.find? (fun l => retornoUtil S l && !condenadaNoCampo φ S l)
```

**def** `TGLExt.ATensaoFundamental.lacoDaTensao`

> [DEF] O laço da tensão: a morte é sempre a literal do retorno limpo (o valor é o bit da literal; o lugar, o da
> literal limpa). Sem retorno limpo, o silêncio: então nenhuma solução serve o espectro daquele momento (o contrapositivo
> de `o_retorno_limpo_existe`), o que não diz que a fórmula não tenha solução.

```lean
def lacoDaTensao {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      match primeiraSemPar φ w with
      | none => (none, S)
      | some C =>
        match literalDoRetornoLimpo φ S C with
        | none => (none, S)
        | some l =>
          let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
          lacoDaTensao φ fuel S' (ressurreicaoConstrutiva S')
```

**def** `TGLExt.ATensaoFundamental.processoDaTensao`

> [DEF] O processo da tensão: o campo fala o seu fecho primeiro; o laço da tensão corre a partir daí.

```lean
def processoDaTensao {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    (Option (Fin n → Bool)) × Espectro2 n :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoDaTensao φ fuel S₀ (ressurreicaoConstrutiva S₀)
```

**theorem** `TGLExt.ATensaoFundamental.a_condenada_nao_tem_luz` (proof elided · prova elidida)

> ★★ **A CONDENADA NÃO TEM LUZ** (a sanidade do filtro): se registrar a literal e fechar o campo gera
> a contradição (uma cláusula totalmente proibida), nenhuma luz serve o espectro acrescentado. O campo
> nunca condena a luz.

```lean
theorem a_condenada_nao_tem_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (l : Literal n)
    (hcond : condenadaNoCampo φ S l = true) :
    ¬ ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
      serveEspectro2 y (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true := …
```

**theorem** `TGLExt.ATensaoFundamental.o_sinal_de_retorno_da_luz` (proof elided · prova elidida)

> ★★ **O SINAL DE RETORNO DA LUZ** (a forma testemunhada): a literal que a luz satisfaz é retornável —
> consistente (a luz a serve) e nova (o poço a falha).

```lean
theorem o_sinal_de_retorno_da_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool)
    (C : Clausula n) (hCφ : C ∈ φ)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false)
    (y : Fin n → Bool) (hy0 : custoCNF φ y = 0) (hys : serveEspectro2 y S = true) :
    ∃ l : Literal n, l ∈ C ∧ l.vale y = true ∧ retornoUtil S l = true := …
```

**theorem** `TGLExt.ATensaoFundamental.o_retorno_limpo_existe` (proof elided · prova elidida)

> ★★ **O RETORNO LIMPO EXISTE**: havendo luz servida e o poço falhando a cláusula, existe literal
> retornável NÃO condenada pelo campo. O campo nunca fecha todas as portas enquanto há luz.

```lean
theorem o_retorno_limpo_existe {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool)
    (C : Clausula n) (hCφ : C ∈ φ)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    ∃ l : Literal n, l ∈ C ∧ retornoUtil S l = true ∧ condenadaNoCampo φ S l = false := …
```

**theorem** `TGLExt.ATensaoFundamental.o_eco_da_tensao_e_fiel` (proof elided · prova elidida)

> ★★ **O ECO DA TENSÃO É FIEL**: o laço da tensão só responde com ponto de custo zero.

```lean
theorem o_eco_da_tensao_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
      lacoDaTensao φ fuel S x = (some w, S') → custoCNF φ w = 0 := …
```

**theorem** `TGLExt.ATensaoFundamental.a_medida_a_tensao_encontra_a_luz_na_fofa` (proof elided · prova elidida)

> ★★ A medida: a fofa ecoa com a própria luz, pelo laço da tensão.

```lean
theorem a_medida_a_tensao_encontra_a_luz_na_fofa :
    (processoDaTensao phiFofa 5 (fun _ => false)).1 = some (fun _ => true) := …
```

**theorem** `TGLExt.ATensaoFundamental.a_medida_a_tensao_atravessa_a_fofa2` (proof elided · prova elidida)

> ★★ **A MEDIDA DA PAREDE ATRAVESSADA**: a fofa2 — onde toda regra anterior calava ou matava a luz —
> ECOA com a própria luz pelo laço da tensão.

```lean
theorem a_medida_a_tensao_atravessa_a_fofa2 :
    (processoDaTensao phiFofa2 6 (fun _ => false)).1
      = some (fun i => decide (i = 0) || decide (i = 1)) := …
```

**theorem** `TGLExt.ATensaoFundamental.a_medida_a_tensao_resolve_a_cadeia` (proof elided · prova elidida)

> A medida da cadeia: partindo do ponto com as três variáveis falsas, que já é a solução, o processo da tensão
> responde com ele.

```lean
theorem a_medida_a_tensao_resolve_a_cadeia :
    (processoDaTensao phiCadeia 5 (fun _ => false)).1 = some (fun _ => false) := …
```

**theorem** `TGLExt.ATensaoFundamental.a_medida_a_tensao_cala_na_insatisfazível` (proof elided · prova elidida)

> A medida da honestidade: a insatisfazível cala — o laço da tensão nunca inventa luz.

```lean
theorem a_medida_a_tensao_cala_na_insatisfazível :
    (processoDaTensao ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 4 (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.ATensaoFundamental.a_medida_a_tensao_sana_na_phiMedida` (proof elided · prova elidida)

> A medida de sanidade: a phiMedida segue com luz.

```lean
theorem a_medida_a_tensao_sana_na_phiMedida :
    ((processoDaTensao ([[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]] : CNF 2) 5
      (fun _ => false)).1).isSome = true := …
```

### `TGLExt.ATensaoMinima` · v415 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ATensaoMinima.lean)

> # A tensão mínima: a escolha pelo custo do ponto de retorno
>
> ## O que é
>
> A regra da primeira literal limpa responde com silêncio numa fórmula de três variáveis que tem solução (`phiCE`): o filtro do
> campo não condena x₀, mas nenhuma solução tem x₀, e a regra o registra. Esta pedra escreve a regra da tensão mínima: entre as
> literais limpas (de retorno útil e não condenadas pelo campo), a que deixa o ponto ressurreto com o menor custo; no empate, a
> primeira.
>
> ## O que fica provado [REAL]
>
> 1. `custoDoRetorno`, `literalDoRetornoMinimo`, `lacoDaTensaoMinima`, `processoDaTensaoMinima` [DEF]: a regra e o processo.
> 2. ★ `o_minimo_existe_quando_ha_limpa`: havendo literal limpa, a escolha existe.
> 3. ★★ `o_eco_da_tensao_minima_e_fiel`: o laço só responde com ponto de custo zero.
> 4. ★★ `a_medida_a_primeira_limpa_falha_no_contraexemplo`: a regra da primeira limpa responde com silêncio em `phiCE`, que
>    tem solução (por `decide`).
> 5. ★★ `a_medida_o_contraexemplo_ecoa_com_a_tensao_minima`: o processo da tensão mínima responde em `phiCE` com a solução
>    (falso, verdadeiro, falso) (por `decide`).
> 6. As fórmulas pequenas das pedras anteriores, com a regra nova (por `decide`).
>
> ## O que NÃO se afirma
>
> * Que a regra da tensão mínima responda com eco em toda fórmula que tem solução: a fórmula da armadilha do empate
>   (`OMapaDosMuros.phiTrap`) tem solução e nela a regra responde com silêncio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ATensaoMinima.custoDoRetorno`

> [DEF] O custo do retorno por uma literal: o custo do ponto ressurreto após registrá-la. A leitura do
> sinal de retorno, antes da saída do espectro.

```lean
def custoDoRetorno {n : ℕ} (φ : CNF n) (S : Espectro2 n) (l : Literal n) : ℕ :=
  custoCNF φ (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
```

**def** `TGLExt.ATensaoMinima.literalDoRetornoMinimo`

> [DEF] A literal do retorno de tensão mínima: entre as limpas, a de menor custo do ponto ressurreto
> (empate: a primeira).

```lean
def literalDoRetornoMinimo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) : Option (Literal n) :=
  (C.filter (fun l => retornoUtil S l && !condenadaNoCampo φ S l)).foldl
    (fun acc l => match acc with
      | none => some l
      | some m => if custoDoRetorno φ S l < custoDoRetorno φ S m then some l else some m)
    none
```

**def** `TGLExt.ATensaoMinima.lacoDaTensaoMinima`

> [DEF] O laço da tensão mínima: a mesma estrutura do laço da tensão, com a escolha pelo custo do
> ponto de retorno.

```lean
def lacoDaTensaoMinima {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      match primeiraSemPar φ w with
      | none => (none, S)
      | some C =>
        match literalDoRetornoMinimo φ S C with
        | none => (none, S)
        | some l =>
          let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
          lacoDaTensaoMinima φ fuel S' (ressurreicaoConstrutiva S')
```

**def** `TGLExt.ATensaoMinima.processoDaTensaoMinima`

> [DEF] O processo da tensão mínima: o campo fala o fecho primeiro; o laço mínimo corre a partir daí.

```lean
def processoDaTensaoMinima {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    (Option (Fin n → Bool)) × Espectro2 n :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoDaTensaoMinima φ fuel S₀ (ressurreicaoConstrutiva S₀)
```

**theorem** `TGLExt.ATensaoMinima.o_minimo_existe_quando_ha_limpa` (proof elided · prova elidida)

> ★ O mínimo existe quando há limpa: a escolha nunca trava enquanto há porta. (Auxiliar da
> completude.)

```lean
theorem o_minimo_existe_quando_ha_limpa {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n)
    (h : ∃ l ∈ C, retornoUtil S l = true ∧ condenadaNoCampo φ S l = false) :
    (literalDoRetornoMinimo φ S C).isSome = true := …
```

**theorem** `TGLExt.ATensaoMinima.o_eco_da_tensao_minima_e_fiel` (proof elided · prova elidida)

> ★★ **O ECO DA TENSÃO MÍNIMA É FIEL**: o laço novo só responde com ponto de custo zero.

```lean
theorem o_eco_da_tensao_minima_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
      lacoDaTensaoMinima φ fuel S x = (some w, S') → custoCNF φ w = 0 := …
```

**def** `TGLExt.ATensaoMinima.phiCE`

> [MEDIDA] A fórmula de três variáveis: (x₀∨x₁) ∧ (¬x₀∨x₁∨x₂) ∧ (¬x₀∨x₁∨¬x₂) ∧ (¬x₀∨¬x₁∨x₂) ∧
> (¬x₀∨¬x₁∨¬x₂). A luz: (falso, verdadeiro, falso).

```lean
def phiCE : CNF 3 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩]]
```

**theorem** `TGLExt.ATensaoMinima.a_medida_a_primeira_limpa_falha_no_contraexemplo` (proof elided · prova elidida)

> ★★ A regra da primeira limpa (o laço da tensão, `ATensaoFundamental`) responde com silêncio em `phiCE`, que tem
> solução.

```lean
theorem a_medida_a_primeira_limpa_falha_no_contraexemplo :
    (processoDaTensao phiCE 5 (fun _ => false)).1 = none
    ∧ custoCNF phiCE (fun i => decide (i = 1)) = 0 := …
```

**theorem** `TGLExt.ATensaoMinima.a_medida_o_contraexemplo_ecoa_com_a_tensao_minima` (proof elided · prova elidida)

> ★★ O processo da tensão mínima responde em `phiCE` com a solução (falso, verdadeiro, falso).

```lean
theorem a_medida_o_contraexemplo_ecoa_com_a_tensao_minima :
    (processoDaTensaoMinima phiCE 5 (fun _ => false)).1 = some (fun i => decide (i = 1)) := …
```

**theorem** `TGLExt.ATensaoMinima.a_medida_minima_fofa` (proof elided · prova elidida)

> A sanidade com a regra nova: a fofa ecoa com a própria luz.

```lean
theorem a_medida_minima_fofa :
    (processoDaTensaoMinima phiFofa 5 (fun _ => false)).1 = some (fun _ => true) := …
```

**theorem** `TGLExt.ATensaoMinima.a_medida_minima_fofa2` (proof elided · prova elidida)

> A sanidade: a fofa2 ecoa com a própria luz.

```lean
theorem a_medida_minima_fofa2 :
    (processoDaTensaoMinima phiFofa2 6 (fun _ => false)).1
      = some (fun i => decide (i = 0) || decide (i = 1)) := …
```

**theorem** `TGLExt.ATensaoMinima.a_medida_minima_sanidade` (proof elided · prova elidida)

> A sanidade: a cadeia resolve; a insatisfazível cala; a phiMedida segue sã.

```lean
theorem a_medida_minima_sanidade :
    (processoDaTensaoMinima phiCadeia 5 (fun _ => false)).1.isSome = true
    ∧ (processoDaTensaoMinima ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 4 (fun _ => false)).1 = none
    ∧ ((processoDaTensaoMinima ([[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]] : CNF 2) 5
        (fun _ => false)).1).isSome = true := …
```

### `TGLExt.AVacuidadeDosContratos` · v415 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AVacuidadeDosContratos.lean)

> # A vacuidade dos contratos da descida, como estão escritos
>
> ## O que é
>
> Um contrato nomeado é uma hipótese: um teorema que o toma diz algo sobre as dinâmicas que o cumprem. Se nenhuma
> dinâmica o cumpre, o teorema vale no vazio e não diz nada sobre fórmula alguma. Este módulo mede, no kernel, quais
> contratos e hipóteses da cadeia da descida podem ser cumpridos como estão escritos.
>
> ## O que fica provado [REAL]
>
> 1. `aVerdadeFinal_insatisfazivel`, `gatesDaMorte_insatisfazivel`, `gatesDaDescida_insatisfazivel`: nenhuma dinâmica
>    cumpre `AVerdadeFinal`, `GatesDaMorte` ou `GatesDaDescida`. Os três pedem que um espectro contraditório seja
>    servido: uma equação de eixo vazio com valor 1, que nenhum ponto serve (`ninguem_serve2`, `ninguem_serve`); o
>    terceiro, também na fórmula da cláusula vazia, em que todo ponto tem custo 1.
> 2. `gates_do_processo_insatisfaziveis`: as hipóteses `hdiv` e `hpoco` dos dois teoremas do laço de `OProcessoDaLuz`
>    (aqui `HDiv` e `HPoco`, com o mesmo enunciado) não valem juntas para nenhum `n` e nenhuma fórmula. `hpoco_falso`:
>    com `n ≥ 1`, a descida do laço não recebe o espectro, e o mesmo poço teria de servir dois espectros que se
>    contradizem. `hdiv_falso_na_paz`: numa fórmula com um ponto em paz, o eixo da morte desse ponto é nulo e a sua
>    paridade nunca é 1. `hdiv_falso_n0`: com `n = 0`, toda paridade é 0.
> 3. `hfiel_habitado`: a hipótese `hfiel` (a ressurreição fiel) é cumprida por uma ressurreição que devolve um ponto do
>    resíduo quando ele existe (escolha clássica).
>
> ## O que NÃO se afirma
>
> * Nada aqui falsifica a descida, a morte ou a ressurreição: mede a redação dos contratos. Os teoremas das pedras que
>   não tomam esses contratos como hipótese não são afetados.
> * Nada aqui diz que algum processo decida SAT, em tempo algum. Decidir SAT sem testemunha, em tempo polinomial, na
>   máquina de fita segue [OPEN].
> * Nada sobre a natureza. O gate não se move.

**theorem** `TGLExt.AVacuidadeDosContratos.ninguem_serve2` (proof elided · prova elidida)

> Nenhum ponto serve o espectro de uma equação com eixo vazio e valor 1 (a paridade no eixo vazio é 0).

```lean
theorem ninguem_serve2 {n : ℕ} (x : Fin n → Bool) :
    serveEspectro2 x [((fun _ => false), (1 : ZMod 2))] = false := …
```

**theorem** `TGLExt.AVacuidadeDosContratos.ninguem_serve` (proof elided · prova elidida)

> O mesmo na forma booleana da camada (i).

```lean
theorem ninguem_serve {n : ℕ} (x : Fin n → Bool) :
    serveEspectro x [⟨fun _ => false, true⟩] = false := …
```

**theorem** `TGLExt.AVacuidadeDosContratos.aVerdadeFinal_insatisfazivel` (proof elided · prova elidida)

> `AVerdadeFinal` não é cumprido por nenhuma dinâmica: o campo `divide`, num espectro contraditório, pede um ponto
> que o sirva.

```lean
theorem aVerdadeFinal_insatisfazivel {n : ℕ} (d : DinamicaCompleta n) : ¬ AVerdadeFinal d := …
```

**theorem** `TGLExt.AVacuidadeDosContratos.gatesDaMorte_insatisfazivel` (proof elided · prova elidida)

> `GatesDaMorte` não é cumprido por nenhuma dinâmica, pelo mesmo motivo.

```lean
theorem gatesDaMorte_insatisfazivel {n : ℕ} (d : DinamicaDaMorte n) : ¬ GatesDaMorte d := …
```

**theorem** `TGLExt.AVacuidadeDosContratos.gatesDaDescida_insatisfazivel` (proof elided · prova elidida)

> `GatesDaDescida` não é cumprido por nenhuma dinâmica: na fórmula da cláusula vazia todo ponto tem custo 1, o
> progresso obriga a pinagem, e o crescimento pede que a ressurreição sirva um espectro contraditório.

```lean
theorem gatesDaDescida_insatisfazivel {n : ℕ} (d : DinamicaDaDescida n) (T : Prop) :
    ¬ GatesDaDescida d T := …
```

**def** `TGLExt.AVacuidadeDosContratos.HDiv`

> A hipótese `hdiv` de `OProcessoDaLuz`, com o mesmo enunciado.

```lean
def HDiv {n : ℕ} (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
    (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 0)
      ∧ (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 1)
```

**def** `TGLExt.AVacuidadeDosContratos.HPoco`

> A hipótese `hpoco` de `OProcessoDaLuz`, com o mesmo enunciado (a descida do laço não recebe o espectro).

```lean
def HPoco {n : ℕ} (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (x : Fin n → Bool), (∃ y, serveEspectro2 y S = true) →
    serveEspectro2 (descerComEspectro φ φ.length ([], x)).2 S = true
```

**theorem** `TGLExt.AVacuidadeDosContratos.hdiv_falso_na_paz` (proof elided · prova elidida)

> `HDiv` falha em toda fórmula com um ponto em paz: o eixo da morte desse ponto é a máscara vazia, cuja paridade é
> sempre 0, e o espectro vazio o serve.

```lean
theorem hdiv_falso_na_paz {n : ℕ} (φ : CNF n) (w : Fin n → Bool) (hw : primeiraSemPar φ w = none) :
    ¬ HDiv φ := …
```

**theorem** `TGLExt.AVacuidadeDosContratos.hdiv_falso_n0` (proof elided · prova elidida)

> `HDiv` falha em toda fórmula com `n = 0`: a paridade em `Fin 0` é a soma vazia.

```lean
theorem hdiv_falso_n0 (φ : CNF 0) : ¬ HDiv φ := …
```

**theorem** `TGLExt.AVacuidadeDosContratos.hpoco_falso` (proof elided · prova elidida)

> `HPoco` falha em toda fórmula com `n ≥ 1`: os espectros `[(e0, 0)]` e `[(e0, 1)]` são ambos servidos, e o mesmo
> poço, que não depende do espectro, teria de servir os dois.

```lean
theorem hpoco_falso {m : ℕ} (φ : CNF (m + 1)) : ¬ HPoco φ := …
```

**theorem** `TGLExt.AVacuidadeDosContratos.gates_do_processo_insatisfaziveis`

> ★ As hipóteses `hdiv` e `hpoco` do laço não valem juntas para nenhum `n` e nenhuma fórmula.

```lean
theorem gates_do_processo_insatisfaziveis : ∀ (n : ℕ) (φ : CNF n), ¬ (HDiv φ ∧ HPoco φ)
  | 0, φ => fun h => hdiv_falso_n0 φ h.1
  | _ + 1, φ => fun h => hpoco_falso φ h.2
```

**def** `TGLExt.AVacuidadeDosContratos.ressurreicaoPorEscolha`

> A ressurreição que devolve um ponto do resíduo, quando ele existe (escolha clássica).

```lean
noncomputable def ressurreicaoPorEscolha {n : ℕ} (_φ : CNF n) (S : Espectro2 n) : Fin n → Bool := by
  classical
  exact if h : ∃ y, serveEspectro2 y S = true then Classical.choose h else fun _ => false
```

**theorem** `TGLExt.AVacuidadeDosContratos.hfiel_habitado` (proof elided · prova elidida)

> A hipótese `hfiel` (a ressurreição fiel) é cumprida pela ressurreição por escolha.

```lean
theorem hfiel_habitado {n : ℕ} (φ : CNF n) :
    ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      serveEspectro2 (ressurreicaoPorEscolha φ (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]))
        (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]) = true := …
```

### `TGLExt.AVarreduraAmpla1` · v415 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AVarreduraAmpla1.lean)

> # A varredura ampla I: cinco variáveis, sementes da forma i·331 + 17
>
> A medida `confere s` (o processo da tensão mínima responde com eco exatamente quando a fórmula `geraCNF5 s 21` tem solução) e a
> varredura das sementes 17, 348, 679, 1010, 1341, 1672, 2003 e 2334: as oito conferem (por `decide`) [REAL]. As pedras
> `AVarreduraAmpla2` e `AVarreduraAmpla3` fazem o mesmo com mais dezesseis sementes da mesma família.
>
> ## O que NÃO se afirma
>
> * Que a regra da tensão mínima responda com eco em toda fórmula que tem solução: a bateria é uma amostra, e a
>   fórmula da armadilha do empate (`OMapaDosMuros.phiTrap`) tem solução e nela a regra responde com silêncio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AVarreduraAmpla1.confere`

> [MEDIDA] A conferência de uma semente: eco ⟺ luz.

```lean
def confere (s : ℕ) : Bool :=
  (processoDaTensaoMinima (geraCNF5 s 21) 7 (fun _ => false)).1.isSome == temLuz5 (geraCNF5 s 21)
```

**theorem** `TGLExt.AVarreduraAmpla1.a_varredura_I_confere` (proof elided · prova elidida)

> ★★ A varredura I: as sementes 17, 348, 679, 1010, 1341, 1672, 2003, 2334 — todas conferem.

```lean
theorem a_varredura_I_confere :
    confere 17 ∧ confere 348 ∧ confere 679 ∧ confere 1010
      ∧ confere 1341 ∧ confere 1672 ∧ confere 2003 ∧ confere 2334 := …
```

### `TGLExt.AVarreduraAmpla2` · v415 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AVarreduraAmpla2.lean)

**theorem** `TGLExt.AVarreduraAmpla2.a_varredura_II_confere` (proof elided · prova elidida)

> ★★ A varredura II: oito sementes a mais, todas conferem.

```lean
theorem a_varredura_II_confere :
    confere 2665
      ∧ confere 2996
      ∧ confere 3327
      ∧ confere 3658
      ∧ confere 3989
      ∧ confere 4320
      ∧ confere 4651
      ∧ confere 4982 := …
```

### `TGLExt.AVarreduraAmpla3` · v415 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AVarreduraAmpla3.lean)

**theorem** `TGLExt.AVarreduraAmpla3.a_varredura_III_confere` (proof elided · prova elidida)

> ★★ A varredura III: oito sementes a mais, todas conferem.

```lean
theorem a_varredura_III_confere :
    confere 5313
      ∧ confere 5644
      ∧ confere 5975
      ∧ confere 6306
      ∧ confere 6637
      ∧ confere 6968
      ∧ confere 7299
      ∧ confere 7630 := …
```

### `TGLExt.AVerificadoraTM2` · v415 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AVerificadoraTM2.lean)

> # A verificadora TM2: a máquina da casa na língua padrão
>
> ## O que é
>
> `aVerificadora` é uma máquina de Turing de pilhas da Mathlib (`Turing.FinTM2`) com seis pilhas (entrada, saída, fórmula, testemunha,
> contagem, restauração) que recebe na entrada a fórmula e a testemunha (a leitura) codificadas e escreve na saída o veredito: verdadeiro
> se a testemunha satisfaz a fórmula, falso senão. O estado interno é finito (a fase, a falha da cláusula, a polaridade do marcador, o
> último símbolo lido, o bit lido). O programa tem quinze fases: copia a entrada invertendo, colhe a testemunha, percorre a fórmula
> invertida literal a literal (conta os ticks, lê o marcador, procura o bit, restaura a testemunha, compara, salta o resto da cláusula
> satisfeita), escreve o veredito e, antes de parar, drena a fórmula e a testemunha e zera o estado, de modo que a configuração final é a
> que a Mathlib exige (`haltList`). A máquina tem duas guardas: quando a testemunha se esgota antes dos ticks do índice, a fase
> `esgotaContagem` drena os ticks sem deslocar nem fabricar bit; e o casamento de um literal exige o bit presente antes de comparar o
> valor. Um literal cujo índice passa do comprimento da testemunha nunca casa, como em `verificaNaFita`. `correr` itera o passo;
> `oVeredito` lê a saída da configuração parada, com combustível.
>
> ## O que fica provado [REAL]
>
> 1. `PV`, `Fase`, `EstadoV`, `aVerificadora`, `correr`, `oVeredito` [DEF].
> 2. ★★ `aAuxDaVerificadora`: as pilhas de entrada e de saída têm os alfabetos certos (`TM2ComputableAux`).
> 3. ★★ `a_medida_a_verificadora_decide`: por `decide`, em cinco casos, o veredito da máquina bate com a verificação da casa.
>
> ## O que NÃO se afirma
>
> * A correção geral e o tempo da verificadora, para toda fórmula e toda testemunha: estão em `AMaquinaVerificaCompleta`
>   (`a_maquina_verifica`, com combustível de no máximo L² + 20L + 10, sendo L o comprimento da entrada codificada) e em
>   `AMaquinaVerificaHabitante` (`a_verificadora_em_tempo_polinomial`).
> * Esta máquina recebe a leitura, não a procura: não decide SAT sem testemunha.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**inductive** `TGLExt.AVerificadoraTM2.PV`

> As pilhas da verificadora.

```lean
inductive PV where
  | entrada | saida | formula | testemunha | contagem | restaura
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.AVerificadoraTM2.Fase`

> As fases da verificadora.

```lean
inductive Fase where
  | copiaEntrada | colheTestemunha | inicioClausula | leMarcador
  | contaTicks | procuraBit | esgotaContagem | restauraTestemunha | saltaLiterais
  | escreveVerdade | escreveMentira | parada | limpaFormula | limpaTestemunha | paradaFinal
  deriving DecidableEq, Fintype
```

**structure** `TGLExt.AVerificadoraTM2.EstadoV`

> O estado interno: a fase, a falha da cláusula, a polaridade do marcador, o último símbolo lido, o
> bit lido na procura.

```lean
structure EstadoV where
  fase : Fase
  falha : Bool
  marcador : Bool
  lido : Option Simbolo
  bitLido : Option Simbolo
  deriving DecidableEq, Fintype
```

**def** `TGLExt.AVerificadoraTM2.aVerificadora`

> [DEF] **A VERIFICADORA** (TM2): a máquina da casa na língua padrão.

```lean
def aVerificadora : Turing.FinTM2 where …
```

**def** `TGLExt.AVerificadoraTM2.correr`

> [DEF] O corredor: itera o passo até parar, devolvendo a configuração parada.

```lean
def correr (tm : Turing.FinTM2) : tm.Cfg → ℕ → Option tm.Cfg
  | cfg, 0 => some cfg
  | cfg, k + 1 => match Turing.FinTM2.step tm cfg with
    | none => some cfg
    | some c' => correr tm c' k
```

**def** `TGLExt.AVerificadoraTM2.oVeredito`

> [DEF] O veredito da verificadora com combustível: a pilha da saída da configuração parada.

```lean
def oVeredito (entrada : List Simbolo) (fuel : ℕ) : Option (List Bool) :=
  (correr aVerificadora (Turing.initList aVerificadora entrada) fuel).map (fun c => c.stk PV.saida)
```

**def** `TGLExt.AVerificadoraTM2.aAuxDaVerificadora`

> ★★ **O AUXILIAR DE ALFABETOS MONTADO**: as pilhas de entrada e saída têm os alfabetos certos —
> `TM2ComputableAux` da verificadora.

```lean
def aAuxDaVerificadora : Turing.TM2ComputableAux Simbolo Bool where
  tm := aVerificadora
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
```

**theorem** `TGLExt.AVerificadoraTM2.a_medida_a_verificadora_decide` (proof elided · prova elidida)

> ★★ **A MEDIDA: A VERIFICADORA DECIDE** — os cinco casos por `decide` na execução: o veredito da
> máquina bate com a verificação da casa, nos muros e nos triviais. (Os combustíveis cobrem a limpeza
> final das pilhas antes da parada.)

```lean
theorem a_medida_a_verificadora_decide :
    oVeredito (codificaEntrada ([[(0, true)]], [true])) 500 = some [true]
    ∧ oVeredito (codificaEntrada ([[(0, true)]], [false])) 500 = some [false]
    ∧ oVeredito (codificaEntrada ([[(0, true), (1, true)], [(0, false), (1, true)]],
        [true, true])) 500 = some [true]
    ∧ oVeredito (codificaEntrada (aFormulaNaFita phiCE,
        aAtribuicaoNaFita (fun i => decide (i = (1 : Fin 3))))) 500 = some [true]
    ∧ oVeredito (codificaEntrada (aFormulaNaFita phiCE,
        aAtribuicaoNaFita (fun _ => true : Fin 3 → Bool))) 500 = some [false] := …
```

### `TGLExt.AVvem` · v415 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AVvem.lean)

> # A condição por morte, medida
>
> ## O que é
>
> Na descida com espectro, cada morte guarda um lado: a paridade `v` num eixo `a`. A condição por morte (`morteSadia`) é que
> o lado guardado guarde toda solução da fórmula que serve o espectro. Esta pedra define a condição e a mede numa fórmula de
> duas variáveis.
>
> ## O que fica provado [REAL]
>
> 1. `morteSadia` [DEF]: o lado guardado (a paridade `v` no eixo `a`) guarda toda solução que serve o espectro.
> 2. ★ `a_morte_do_lado_do_poco_e_insidia` (por `decide`): na fórmula «x₀ ou x₁» e «não x₀ ou não x₁» (`phiMedida`), cujas
>    soluções são (V, F) e (F, V), guardar no eixo das duas variáveis a paridade 0, a do canto (F, F), não é sadio: as duas
>    soluções têm paridade 1.
> 3. ★ `a_morte_do_lado_oposto_e_sadia_aqui` (por `decide`): na mesma fórmula, guardar a paridade 1 é sadio.
> 4. `o_residuo_final_com_a_luz`: um ponto de custo zero dá SAT. As hipóteses de servir o espectro e de ser o único ponto
>    que satisfaz e serve não entram na prova.
>
> ## O que NÃO se afirma
>
> * A condição por morte em geral, para toda fórmula e todo poço, não está provada; que, havendo solução, o eco venha segue
>   [OPEN].
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AVvem.morteSadia`

> [DEF] **A morte sadia**: o lado guardado (a paridade `v` no eixo `a`) guarda toda solução da fórmula
> que serve o espectro. (A condição por morte do V-vem.)

```lean
def morteSadia {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) : Prop :=
  ∀ x : Fin n → Bool, custoCNF φ x = 0 → serveEspectro2 x S = true → paridade2 x a = v
```

**def** `TGLExt.AVvem.phiMedida`

> A fórmula da medida: `x₀ ∨ x₁` e `¬x₀ ∨ ¬x₁` — as soluções são (V,F) e (F,V), as duas de paridade 1.

```lean
def phiMedida : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]]
```

**def** `TGLExt.AVvem.eixoMedida`

> O eixo da medida: as duas variáveis.

```lean
def eixoMedida : Fin 2 → Bool := fun _ => true
```

**theorem** `TGLExt.AVvem.a_morte_do_lado_do_poco_e_insidia` (proof elided · prova elidida)

> ★ **A MORTE DO LADO DO POÇO É INSIDIA**: na fórmula da medida, guardar a paridade 0 (o lado do canto)
> perde toda solução. (Medido por `decide`.)

```lean
theorem a_morte_do_lado_do_poco_e_insidia :
    ¬ morteSadia phiMedida [] eixoMedida 0 := …
```

**theorem** `TGLExt.AVvem.a_morte_do_lado_oposto_e_sadia_aqui` (proof elided · prova elidida)

> ★ **A MORTE DO LADO OPOSTO É SADIA AQUI**: guardar a paridade 1 (o lado oposto ao canto) guarda toda
> solução. (Medido por `decide`.)

```lean
theorem a_morte_do_lado_oposto_e_sadia_aqui :
    morteSadia phiMedida [] eixoMedida 1 := …
```

**theorem** `TGLExt.AVvem.o_residuo_final_com_a_luz` (proof elided · prova elidida)

> Um ponto de custo zero dá SAT. As hipóteses `hserve` (o ponto serve o espectro) e `hguarda` (ele é o único que
> satisfaz e serve) não entram na prova.

```lean
theorem o_residuo_final_com_a_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hsat : custoCNF φ x = 0) (hserve : serveEspectro2 x S = true)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true → y = x) :
    SAT φ := …
```

