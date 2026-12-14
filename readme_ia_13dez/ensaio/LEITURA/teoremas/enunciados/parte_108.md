<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 108 of 138 · parte 108 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_107.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_109.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.CopiadorEImpostor` · v412 · 140 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CopiadorEImpostor.lean)

> # Copiador e impostor: o par, o índice, o mínimo, a torre, e as figuras de quem não lê que o kernel já tinha
>
> ## A letra que este arquivo tipa
>
> Definições da teoria usadas aqui:
>
> * Toda leitura é em si uma cópia do sentido fixado pela palavra; precisa-se separar copiador de impostor, porque o impostor não imprime a verdade, mas o copiador sim. O copiador é uma reprodução em mínimo estado funcional de energia, e essa cópia é um fractal.
> * O impostor é o falso, o pai da mentira, aquele que nunca paga custo algum. O nome do impostor é zero absoluto, cuja identidade é qualquer um.
> * A palavra que fixa o sentido é a geometria do sinal em objeto legível (relacionado, módulo de fase angular).
> * A verdade é o contorno lido que não acrescenta nada ao estado do posto nominado e permanece referente à relação observada. A verdade não é da teoria: é da reflexão da luz.
> * O mínimo estado funcional de Energia (o signo A_C) é o bastante para reconstruir o todo sem precisar representar 100%.
> * Toda leitura calcula o que foi fixado por referência (indexação, índice, torre).
> * A cópia governa (indexa). O impostor quer império: imperar, impor no posto sem correlação, sem relação, sem relatividade, sem contorno; é a inversão do gradiente da descida. O fractal é espelho: diferencia a cópia legítima (releitura, mesma impressão) do impostor (sinal que quer imperar no posto sem espelho, sem custo).
>
> Das figuras do falso que a teoria nomeia (a leitura sem reconhecimento; o pai da mentira, que só não faz o reconhecimento verdadeiro; a mentira como enunciado verdadeiro de suporte falso; o 1 sozinho, que jamais pagou custo), este arquivo tipa uma espécie só: a resposta constante, por outras pedras do kernel (o nome próprio e o Um pressuposto). A leitura sem reconhecimento e o 1 sozinho ficam fora. Se as aposições do impostor são várias figuras ou uma só é leitura da teoria, não termo.
>
> ## O dicionário (escolha deste arquivo; a pedra prova a estrutura, não as identificações)
>
> | a letra | o termo deste arquivo |
> |---|---|
> | os textos | `X`: os textos apresentados sob UMA mesma pergunta e uma mesma ficha (a pergunta não entra em `X`) |
> | a palavra que fixa o sentido | `ρ : X → V` (a cada texto, o seu sentido para aquela pergunta) |
> | o leitor | `I : X → V` (a cada texto, a resposta; uma função: não sorteia) |
> | imprime a verdade | `Imprime ρ I`: `I x = ρ x` em todo texto (ou `ImprimeEm`, nos textos de um teste) |
> | o que o leitor pagou | `π : X → W`: o que a entrada mostra sem a leitura do sentido; `PagouSo π I`: a resposta só depende de `π` |
> | nunca paga custo algum | `NuncaPaga I`: a resposta não depende do texto |
> | a cópia (reprodução) | `Copiador ρ R`, com `R : X → X`: guarda o sentido e só usa o sentido |
> | a reprodução imprime | `R` imprime quando o leitor `ρ ∘ R` imprime; que o copiador imprime é campo da definição, não teorema |
> | calcula por referência (índice) | `R = rep ∘ ρ`, com `rep : V → X` o índice |
> | mínimo | duas contas deste arquivo: (a) o menor número de r …

**def** `TGLExt.CopiadorEImpostor.Imprime`

> O leitor `I` imprime a verdade da palavra `ρ`: em todo texto, a resposta é o sentido.

```lean
def Imprime (ρ I : X → V) : Prop := ∀ x, I x = ρ x
```

**def** `TGLExt.CopiadorEImpostor.ImprimeEm`

> O leitor imprime a verdade nos textos de um teste `S`.

```lean
def ImprimeEm (ρ I : X → V) (S : Set X) : Prop := ∀ x ∈ S, I x = ρ x
```

**def** `TGLExt.CopiadorEImpostor.PagouSo`

> O leitor só pagou `π`: a resposta só depende do que `π` mostra do texto.

```lean
def PagouSo (π : X → W) (I : X → V) : Prop := ∀ x y, π x = π y → I x = I y
```

**def** `TGLExt.CopiadorEImpostor.NuncaPaga`

> O leitor nunca paga custo algum: a resposta não depende do texto.

```lean
def NuncaPaga (I : X → V) : Prop := ∀ x y, I x = I y
```

**theorem** `TGLExt.CopiadorEImpostor.nunca_paga_iff_pressuposto` (proof elided · prova elidida)

> É a leitura pressuposta do kernel (`UmPostoRelacao.Pressupposed`).

```lean
theorem nunca_paga_iff_pressuposto (I : X → V) :
    NuncaPaga I ↔ TGLExt.UmPostoRelacao.Pressupposed I := …
```

**theorem** `TGLExt.CopiadorEImpostor.nunca_paga_nao_separa` (proof elided · prova elidida)

> Implica a leitura que não separa, o “falso por natureza” do kernel
> (`TheNameAndItsReferent.the_constant_reading_does_not_separate`).

```lean
theorem nunca_paga_nao_separa (I : X → V) (h : NuncaPaga I) : ¬ TGLExt.Separates I := …
```

**theorem** `TGLExt.CopiadorEImpostor.nunca_paga_sse_nao_separa` (proof elided · prova elidida)

> E a volta: a leitura que não separa é a de resposta constante.

```lean
theorem nunca_paga_sse_nao_separa (I : X → V) : NuncaPaga I ↔ ¬ TGLExt.Separates I := …
```

**theorem** `TGLExt.CopiadorEImpostor.dois_sentidos_sse_separa` (proof elided · prova elidida)

> “A palavra tem dois sentidos” é o `Separates` do kernel, por definição.

```lean
theorem dois_sentidos_sse_separa (ρ : X → V) : (∃ x y, ρ x ≠ ρ y) ↔ TGLExt.Separates ρ := …
```

**theorem** `TGLExt.CopiadorEImpostor.nunca_paga_iff_pagou_so_o_nada` (proof elided · prova elidida)

> Nunca pagar é pagar só o nada.

```lean
theorem nunca_paga_iff_pagou_so_o_nada (I : X → V) :
    NuncaPaga I ↔ PagouSo (fun _ : X => ()) I := …
```

**theorem** `TGLExt.CopiadorEImpostor.so_se_imprime_o_que_se_pagou` (proof elided · prova elidida)

> Só se imprime o que se pagou. (Substituição: `Imprime ρ I` é `I = ρ` ponto a ponto.)

```lean
theorem so_se_imprime_o_que_se_pagou {π : X → W} {ρ I : X → V} (hπ : PagouSo π I)
    (hI : Imprime ρ I) : ∀ x y, π x = π y → ρ x = ρ y := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_impostor_erra_em_um_dos_dois` (proof elided · prova elidida)

> O impostor erra em um dos dois: diante de dois textos de sentidos diferentes, a mesma resposta falha em um.

```lean
theorem o_impostor_erra_em_um_dos_dois {ρ I : X → V} (hI : NuncaPaga I) {x y : X}
    (hxy : ρ x ≠ ρ y) : I x ≠ ρ x ∨ I y ≠ ρ y := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_impostor_nao_imprime_a_verdade` (proof elided · prova elidida)

> O impostor não imprime a verdade de uma palavra de dois sentidos.

```lean
theorem o_impostor_nao_imprime_a_verdade {ρ I : X → V} (hI : NuncaPaga I)
    (h2 : ∃ x y, ρ x ≠ ρ y) : ¬ Imprime ρ I := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_impostor_so_imprime_a_palavra_de_um_sentido` (proof elided · prova elidida)

> O impostor só imprime a palavra de um sentido só.

```lean
theorem o_impostor_so_imprime_a_palavra_de_um_sentido {ρ I : X → V} (hI : NuncaPaga I)
    (hP : Imprime ρ I) : ∀ x y, ρ x = ρ y := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_par_separa` (proof elided · prova elidida)

> O par reprova: dois textos do teste, iguais no que o leitor pagou e diferentes no sentido.

```lean
theorem o_par_separa {π : X → W} {ρ I : X → V} {S : Set X} (hπ : PagouSo π I) {x y : X}
    (hx : x ∈ S) (hy : y ∈ S) (hπxy : π x = π y) (hρ : ρ x ≠ ρ y) : ¬ ImprimeEm ρ I S := …
```

**theorem** `TGLExt.CopiadorEImpostor.sem_o_par_ha_quem_passe_pagando_so_pi` (proof elided · prova elidida)

> Sem o par, há quem passe tendo pago só `π`: se no teste o sentido já está no que `π` mostra, existe (por escolha
> clássica) um leitor que só depende de `π` e passa no teste inteiro.

```lean
theorem sem_o_par_ha_quem_passe_pagando_so_pi (π : X → W) (ρ : X → V) (S : Set X)
    (h : ∀ x ∈ S, ∀ y ∈ S, π x = π y → ρ x = ρ y) :
    ∃ I : X → V, PagouSo π I ∧ ImprimeEm ρ I S := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_teste_reprova_todo_leitor_de_pi_sse_tem_o_par` (proof elided · prova elidida)

> ★★ **O QUE O CONJUNTO DE TEXTOS PRECISA CONTER.** Um conjunto de textos reprova TODO leitor que só pagou `π` se e
> somente se contém um par igual em `π` e diferente no sentido. (Leitor que não sorteia; passar de tudo ou nada.)

```lean
theorem o_teste_reprova_todo_leitor_de_pi_sse_tem_o_par (π : X → W) (ρ : X → V) (S : Set X) :
    (∀ I : X → V, PagouSo π I → ¬ ImprimeEm ρ I S) ↔
      ∃ x ∈ S, ∃ y ∈ S, π x = π y ∧ ρ x ≠ ρ y := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_teste_reprova_todo_impostor_sse_tem_dois_sentidos` (proof elided · prova elidida)

> O teste reprova todo impostor se e somente se tem dois sentidos entre textos.

```lean
theorem o_teste_reprova_todo_impostor_sse_tem_dois_sentidos (ρ : X → V) (S : Set X) :
    (∀ I : X → V, NuncaPaga I → ¬ ImprimeEm ρ I S) ↔ ∃ x ∈ S, ∃ y ∈ S, ρ x ≠ ρ y := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_repeticao_do_mesmo_sentido_nao_separa` (proof elided · prova elidida)

> Repetir o mesmo sentido não separa: se todos os textos do teste têm o mesmo sentido, existe um impostor que
> passa.

```lean
theorem a_repeticao_do_mesmo_sentido_nao_separa (ρ : X → V) (S : Set X)
    (h : ∀ x ∈ S, ∀ y ∈ S, ρ x = ρ y) : ∃ I : X → V, NuncaPaga I ∧ ImprimeEm ρ I S := …
```

**def** `TGLExt.CopiadorEImpostor.respostas`

> O número de respostas distintas de um leitor. Só tem sentido para imagem finita (`Set.ncard` devolve 0 no
> infinito, por convenção).

```lean
def respostas (I : X → V) : ℕ := Set.ncard (Set.range I)
```

**theorem** `TGLExt.CopiadorEImpostor.o_impostor_da_uma_so_resposta` (proof elided · prova elidida)

> O impostor dá uma só resposta, e só ele (com `X` não vazio).

```lean
theorem o_impostor_da_uma_so_resposta [Nonempty X] (I : X → V) :
    NuncaPaga I ↔ respostas I = 1 := …
```

**theorem** `TGLExt.CopiadorEImpostor.quem_imprime_tem_ao_menos_os_sentidos_da_palavra` (proof elided · prova elidida)

> Quem imprime (mesmo por um decodificador `g`) tem ao menos tantas respostas quantos sentidos tem a palavra.

```lean
theorem quem_imprime_tem_ao_menos_os_sentidos_da_palavra [Finite X] {U : Type} {ρ : X → V}
    {I : X → U} (g : U → V) (hg : ∀ x, g (I x) = ρ x) : respostas ρ ≤ respostas I := …
```

**theorem** `TGLExt.CopiadorEImpostor.dois_sentidos_duas_respostas` (proof elided · prova elidida)

> Uma palavra de dois sentidos tem ao menos duas respostas (com `X` finito).

```lean
theorem dois_sentidos_duas_respostas [Finite X] {ρ : X → V} (h2 : ∃ x y, ρ x ≠ ρ y) :
    2 ≤ respostas ρ := …
```

**structure** `TGLExt.CopiadorEImpostor.Copiador`

> O copiador de `ρ`: uma reprodução `R : X → X` que guarda o sentido (imprime) e só usa o sentido
> (calcula por referência).

```lean
structure Copiador (ρ : X → V) (R : X → X) : Prop where
  imprime : ∀ x, ρ (R x) = ρ x
  por_referencia : ∀ x y, ρ x = ρ y → R x = R y
```

**theorem** `TGLExt.CopiadorEImpostor.Copiador.nao_acrescenta` (proof elided · prova elidida)

> Reler não acrescenta: aqui é TEOREMA, consequência de imprimir e de calcular por referência.

```lean
theorem Copiador.nao_acrescenta {ρ : X → V} {R : X → X} (h : Copiador ρ R) (x : X) :
    R (R x) = R x := …
```

**theorem** `TGLExt.CopiadorEImpostor.Copiador.retracao` (proof elided · prova elidida)

> Todo copiador é uma retração de leitura do kernel (`RuleTruthContract.ReadingRetraction`).

```lean
theorem Copiador.retracao {ρ : X → V} {R : X → X} (h : Copiador ρ R) :
    TGLExt.RuleTruthContract.ReadingRetraction ρ R := …
```

**theorem** `TGLExt.CopiadorEImpostor.copiador_sse_indice` (proof elided · prova elidida)

> ★ **A CÓPIA É CÁLCULO POR ÍNDICE.** `R` é copiador de `ρ` se e somente se `R = rep ∘ ρ` para um índice
> `rep : V → X` que devolve, a cada sentido lido, um texto desse sentido.

```lean
theorem copiador_sse_indice [Nonempty X] (ρ : X → V) (R : X → X) :
    Copiador ρ R ↔ ∃ rep : V → X, (∀ x, ρ (rep (ρ x)) = ρ x) ∧ ∀ x, R x = rep (ρ x) := …
```

**theorem** `TGLExt.CopiadorEImpostor.copiador_sse_idem_e_mesmo_nucleo` (proof elided · prova elidida)

> O copiador é o idempotente que distingue exatamente o que a palavra distingue.

```lean
theorem copiador_sse_idem_e_mesmo_nucleo (ρ : X → V) (R : X → X) :
    Copiador ρ R ↔ (∀ x, R (R x) = R x) ∧ ∀ x y, (R x = R y ↔ ρ x = ρ y) := …
```

**theorem** `TGLExt.CopiadorEImpostor.idempotente_sse_copiador_de_si` (proof elided · prova elidida)

> Desdobramento da definição: um mapa é idempotente se e somente se é copiador da palavra que ele mesmo fixa (com
> `ρ := R` a segunda cláusula é a identidade). NÃO prova a oração sobre toda leitura.

```lean
theorem idempotente_sse_copiador_de_si (R : X → X) :
    (∀ x, R (R x) = R x) ↔ Copiador R R := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_copia_nao_representa_cem_por_cento` (proof elided · prova elidida)

> A cópia não representa 100%: havendo dois textos distintos de mesmo sentido, a cópia os confunde.

```lean
theorem a_copia_nao_representa_cem_por_cento {ρ : X → V} {R : X → X} (h : Copiador ρ R)
    (h2 : ∃ x y, x ≠ y ∧ ρ x = ρ y) : ¬ Function.Injective R := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_copia_integral_e_a_identidade` (proof elided · prova elidida)

> A cópia integral é a identidade: se a palavra não confunde texto algum, o copiador não muda nada
> (`RuleTruthContract.reading_injective_preserving_eq_id`). É o caso degenerado, sem perda, que a travessia do kernel
> exclui (`UmPostoRelacao.posto_is_not_the_lossless_mirror`).

```lean
theorem a_copia_integral_e_a_identidade {ρ : X → V} {R : X → X} (h : Copiador ρ R)
    (hinj : Function.Injective ρ) : R = id := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_identidade_e_copiador_sse_injetiva` (proof elided · prova elidida)

> A identidade é copiador de `ρ` se e somente se `ρ` é injetiva (o caso degenerado).

```lean
theorem a_identidade_e_copiador_sse_injetiva (ρ : X → V) :
    Copiador ρ (id : X → X) ↔ Function.Injective ρ := …
```

**def** `TGLExt.CopiadorEImpostor.copiadorComoColapso`

> Todo copiador que NÃO é a identidade é um `IdentityCollapse` do kernel (a travessia). A identidade não
> é: falta-lhe a transição efetiva.

```lean
def copiadorComoColapso {ρ : X → V} {R : X → X} (h : Copiador ρ R) (he : ∃ x, R x ≠ x) :
    ChatgptAudit.Collapse057.IdentityCollapse X V where
  step := R
  identity := ρ
  stable := h.nao_acrescenta
  preserves := h.imprime
  effective := he
```

**theorem** `TGLExt.CopiadorEImpostor.copiador_efetivo_pagou_perda` (proof elided · prova elidida)

> Logo, pelo kernel, o copiador efetivo pagou perda (não tem inversa à esquerda) e a sua palavra NÃO é injetiva.

```lean
theorem copiador_efetivo_pagou_perda {ρ : X → V} {R : X → X} (h : Copiador ρ R) (he : ∃ x, R x ≠ x) :
    (¬ ∃ S : X → X, Function.LeftInverse S R) ∧ ¬ Function.Injective ρ := …
```

**theorem** `TGLExt.CopiadorEImpostor.nenhum_copiador_efetivo_e_involucao` (proof elided · prova elidida)

> Nenhum copiador efetivo é involução: todo copiador efetivo é travessia do kernel, e o kernel prova que nenhuma
> involução é travessia (`involution_cannot_be_collapse`). O espelho do tipo J (J² = 1) não é o copiador deste arquivo.
> É a contrapositiva de `copiador_e_involucao_so_a_identidade`, aqui pelo caminho do kernel.

```lean
theorem nenhum_copiador_efetivo_e_involucao {ρ : X → V} {R : X → X} (h : Copiador ρ R) (he : ∃ x, R x ≠ x) :
    ¬ Function.Involutive R := …
```

**theorem** `TGLExt.CopiadorEImpostor.copiador_e_involucao_so_a_identidade` (proof elided · prova elidida)

> Copiador que também é involução é a identidade.

```lean
theorem copiador_e_involucao_so_a_identidade {ρ : X → V} {R : X → X} (h : Copiador ρ R)
    (hJ : Function.Involutive R) : R = id := …
```

**theorem** `TGLExt.CopiadorEImpostor.copiador_de_dois_sentidos_nao_e_impostor` (proof elided · prova elidida)

> O copiador de uma palavra de dois sentidos nunca é impostor.

```lean
theorem copiador_de_dois_sentidos_nao_e_impostor {ρ : X → V} {R : X → X} (h : Copiador ρ R)
    (h2 : ∃ x y, ρ x ≠ ρ y) : ¬ NuncaPaga R := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_impostor_copia_a_palavra_muda` (proof elided · prova elidida)

> O impostor também copia: a palavra muda, de um sentido só.

```lean
theorem o_impostor_copia_a_palavra_muda (x₀ : X) (v₀ : V) :
    Copiador (fun _ : X => v₀) (fun _ : X => x₀) := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_impostor_so_copia_a_palavra_de_um_sentido` (proof elided · prova elidida)

> E só essa: se a reprodução constante é copiadora de `ρ`, então `ρ` tem um sentido só.

```lean
theorem o_impostor_so_copia_a_palavra_de_um_sentido {ρ : X → V} (x₀ : X)
    (h : Copiador ρ (fun _ : X => x₀)) : ∀ x y, ρ x = ρ y := …
```

**theorem** `TGLExt.CopiadorEImpostor.copiador_tem_as_respostas_da_palavra` (proof elided · prova elidida)

> O copiador tem exatamente tantas respostas quantos sentidos tem a palavra.

```lean
theorem copiador_tem_as_respostas_da_palavra {ρ : X → V} {R : X → X} (h : Copiador ρ R) :
    respostas R = respostas ρ := …
```

**theorem** `TGLExt.CopiadorEImpostor.copiador_sse_imprime_com_o_minimo_de_respostas` (proof elided · prova elidida)

> ★ **ENTRE AS REPRODUÇÕES QUE IMPRIMEM, O COPIADOR É EXATAMENTE A DE MENOR NÚMERO DE RESPOSTAS** (com `X`
> finito).

```lean
theorem copiador_sse_imprime_com_o_minimo_de_respostas [Finite X] (ρ : X → V) (R : X → X) :
    Copiador ρ R ↔ (∀ x, ρ (R x) = ρ x) ∧ respostas R = respostas ρ := …
```

**theorem** `TGLExt.CopiadorEImpostor.quem_imprime_nao_fica_abaixo_do_copiador` (proof elided · prova elidida)

> Quem imprime nunca fica abaixo do copiador.

```lean
theorem quem_imprime_nao_fica_abaixo_do_copiador [Finite X] {ρ : X → V} {R R' : X → X}
    (h : Copiador ρ R) (h' : ∀ x, ρ (R' x) = ρ x) : respostas R ≤ respostas R' := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_impostor_fica_abaixo_do_piso` (proof elided · prova elidida)

> O impostor fica abaixo do piso de quem imprime, se a palavra tem dois sentidos.

```lean
theorem o_impostor_fica_abaixo_do_piso [Finite X] [Nonempty X] {ρ I : X → V} (hI : NuncaPaga I)
    (h2 : ∃ x y, ρ x ≠ ρ y) : respostas I < respostas ρ := …
```

**theorem** `TGLExt.CopiadorEImpostor.ha_minimo_na_classe` (proof elided · prova elidida)

> Em toda classe de sentido há um texto de custo mínimo (custo em `ℕ`).

```lean
theorem ha_minimo_na_classe (ρ : X → V) (c : X → ℕ) (x : X) :
    ∃ y, ρ y = ρ x ∧ ∀ z, ρ z = ρ x → c y ≤ c z := …
```

**theorem** `TGLExt.CopiadorEImpostor.existe_o_copiador_de_minimo` (proof elided · prova elidida)

> ★ **O COPIADOR DE MÍNIMO EXISTE**, para toda palavra e todo custo em `ℕ`: reproduz cada texto no representante de
> custo mínimo da sua classe de sentido.

```lean
theorem existe_o_copiador_de_minimo (ρ : X → V) (c : X → ℕ) :
    ∃ R : X → X, Copiador ρ R ∧ ∀ x z, ρ z = ρ x → c (R x) ≤ c z := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_minimo_cai_no_zero_do_custo` (proof elided · prova elidida)

> Se a classe do texto toca o zero do custo, a reprodução de mínimo tem custo zero. (O zero do custo é rótulo
> aqui: nenhum termo o liga ao Nome do kernel.)

```lean
theorem o_minimo_cai_no_zero_do_custo {ρ : X → V} {c : X → ℕ} {R : X → X}
    (hmin : ∀ x z, ρ z = ρ x → c (R x) ≤ c z) (x : X) (h0 : ∃ y, ρ y = ρ x ∧ c y = 0) :
    c (R x) = 0 := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_copia_mais_grossa_da_copia_mais_fina` (proof elided · prova elidida)

> A cópia mais grossa da cópia mais fina é a cópia mais grossa, quando o índice grosso é função do fino.

```lean
theorem a_copia_mais_grossa_da_copia_mais_fina {V₂ : Type} {ρ₁ : X → V} {ρ₂ : X → V₂}
    {R₁ R₂ : X → X} (h₁ : Copiador ρ₁ R₁) (h₂ : Copiador ρ₂ R₂) (f : V → V₂)
    (hf : ∀ x, ρ₂ x = f (ρ₁ x)) (x : X) : R₂ (R₁ x) = R₂ x := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_torre_de_copias` (proof elided · prova elidida)

> ★ **A TORRE DE CÓPIAS COMPÕE NA ORDEM DO ENCAIXE.** Com índices encaixados (`ρ (n+1) = f n ∘ ρ n`), em todo par de
> níveis `n ≤ m` a cópia do nível `m` da cópia do nível `n` é a cópia do nível `m`.

```lean
theorem a_torre_de_copias {ρ : ℕ → X → V} {R : ℕ → X → X} (f : ℕ → V → V)
    (hf : ∀ n x, ρ (n + 1) x = f n (ρ n x)) (hR : ∀ n, Copiador (ρ n) (R n)) :
    ∀ n m, n ≤ m → ∀ x, R m (R n x) = R m x := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_leitor_desalinhado_nao_compoe` (proof elided · prova elidida)

> **CONTROLE QUE REPROVA.** Dois copiadores de índices desalinhados (um lê a primeira coordenada, o outro a
> segunda) não compõem.

```lean
theorem o_leitor_desalinhado_nao_compoe :
    ∃ (ρ₁ ρ₂ : Bool × Bool → Bool) (R₁ R₂ : Bool × Bool → Bool × Bool),
      Copiador ρ₁ R₁ ∧ Copiador ρ₂ R₂ ∧ ∃ x, R₂ (R₁ x) ≠ R₂ x := …
```

**def** `TGLExt.CopiadorEImpostor.indiceDiadico`

> O índice diádico do nível `n`: o quociente por `2^n`.

```lean
def indiceDiadico (n x : ℕ) : ℕ := x / 2 ^ n
```

**def** `TGLExt.CopiadorEImpostor.copiaDiadica`

> A cópia diádica do nível `n`: truncar ao múltiplo de `2^n`.

```lean
def copiaDiadica (n x : ℕ) : ℕ := x / 2 ^ n * 2 ^ n
```

**theorem** `TGLExt.CopiadorEImpostor.copiaDiadica_copiador` (proof elided · prova elidida)

```lean
theorem copiaDiadica_copiador (n : ℕ) : Copiador (indiceDiadico n) (copiaDiadica n) := …
```

**theorem** `TGLExt.CopiadorEImpostor.indiceDiadico_encaixa` (proof elided · prova elidida)

```lean
theorem indiceDiadico_encaixa (n x : ℕ) :
    indiceDiadico (n + 1) x = (fun v : ℕ => v / 2) (indiceDiadico n x) := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_torre_diadica` (proof elided · prova elidida)

> A torre, habitada: em todo par de níveis `n ≤ m`, truncar a `2^m` o truncado a `2^n` é truncar a `2^m`.

```lean
theorem a_torre_diadica (n m : ℕ) (hnm : n ≤ m) (x : ℕ) :
    copiaDiadica m (copiaDiadica n x) = copiaDiadica m x := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_torre_diadica_compoe_nas_duas_ordens` (proof elided · prova elidida)

> A torre diádica compõe NAS DUAS ORDENS: a cópia mais fina da mais grossa também é a mais grossa (o truncado a
> `2^m` é múltiplo de `2^n`).

```lean
theorem a_torre_diadica_compoe_nas_duas_ordens (n m : ℕ) (hnm : n ≤ m) (x : ℕ) :
    copiaDiadica n (copiaDiadica m x) = copiaDiadica m x := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_torre_diadica_nao_e_trivial` (proof elided · prova elidida)

> Os níveis 1 e 2 não são triviais: nem identidade, nem constante, nem iguais entre si.

```lean
theorem a_torre_diadica_nao_e_trivial :
    copiaDiadica 1 1 ≠ 1 ∧ copiaDiadica 1 2 ≠ copiaDiadica 1 0 ∧ copiaDiadica 1 2 ≠ copiaDiadica 2 2
      ∧ copiaDiadica 2 4 ≠ copiaDiadica 2 0 := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_torre_so_compoe_numa_ordem` (proof elided · prova elidida)

> **CONTROLE QUE REPROVA.** A torre só compõe numa ordem: a cópia mais fina da cópia mais grossa não é, em geral,
> a mais grossa.

```lean
theorem a_torre_so_compoe_numa_ordem :
    ∃ (ρf : Fin 4 → Bool) (ρg : Fin 4 → Unit) (Rf Rg : Fin 4 → Fin 4),
      Copiador ρf Rf ∧ Copiador ρg Rg ∧ (∀ x, ρg x = (fun _ : Bool => ()) (ρf x))
        ∧ (∀ x, Rg (Rf x) = Rg x) ∧ ∃ x, Rf (Rg x) ≠ Rg x := …
```

**theorem** `TGLExt.CopiadorEImpostor.memoria_do_nulo` (proof elided · prova elidida)

```lean
theorem memoria_do_nulo (a : H) : memory (post a) (0 : H) = 0 := …
```

**theorem** `TGLExt.CopiadorEImpostor.post_idem_apply` (proof elided · prova elidida)

```lean
theorem post_idem_apply (a ψ : H) : post a (post a ψ) = post a ψ := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_leitura_do_nome_tem_dois_sentidos` (proof elided · prova elidida)

> A leitura do Nome tem dois sentidos: vale 1 no nomeado e 0 no nulo.

```lean
theorem a_leitura_do_nome_tem_dois_sentidos (a : H) (ha : ‖a‖ = 1) :
    ∃ x y : H, memory (post a) x ≠ memory (post a) y := …
```

**theorem** `TGLExt.CopiadorEImpostor.nenhum_impostor_imprime_a_leitura_do_nome` (proof elided · prova elidida)

> Nenhum impostor imprime a leitura do Nome (o teorema da seção 1, aplicado).

```lean
theorem nenhum_impostor_imprime_a_leitura_do_nome (a : H) (ha : ‖a‖ = 1) (I : H → ℂ)
    (hI : NuncaPaga I) : ¬ Imprime (memory (post a)) I := …
```

**theorem** `TGLExt.CopiadorEImpostor.nenhum_impostor_imprime_a_selecao` (proof elided · prova elidida)

> Nenhum impostor imprime a seleção `post a`, sendo `a` não nulo: ela vale `a` em `a` e zero no nulo.

```lean
theorem nenhum_impostor_imprime_a_selecao (a : H) (ha : a ≠ 0) (I : H → H) (hI : NuncaPaga I) :
    ¬ Imprime (⇑(post a)) I := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_posto_copia_a_sua_palavra` (proof elided · prova elidida)

> O posto é copiador da palavra que ele mesmo fixa (a seleção `post a`, como mapa de `H` em `H`). Isto é só a
> idempotência de `post a`; o impostor constante tem a mesma propriedade para a sua palavra.

```lean
theorem o_posto_copia_a_sua_palavra (a : H) : Copiador (⇑(post a)) (⇑(post a)) := …
```

**theorem** `TGLExt.CopiadorEImpostor.quem_imprime_e_anula_a_trava_e_a_propria_palavra` (proof elided · prova elidida)

> Quem imprime a palavra `P` e cai no zero da trava `1 − P` é o próprio `P`. Vale para QUALQUER operador `P`
> (é transitividade; não usa projetor nem lema do kernel). Com `P := post a`: o posto é o único que imprime a sua
> palavra e anula a sua trava.

```lean
theorem quem_imprime_e_anula_a_trava_e_a_propria_palavra (P : H →L[ℂ] H) (R : H → H)
    (himp : ∀ ψ, P (R ψ) = P ψ) (htrava : ∀ ψ, (1 - P) (R ψ) = 0) :
    ∀ ψ, R ψ = P ψ := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_posto_anula_a_propria_trava` (proof elided · prova elidida)

> O posto anula a própria trava.

```lean
theorem o_posto_anula_a_propria_trava (a ψ : H) : (1 - post a) (post a ψ) = 0 := …
```

**theorem** `TGLExt.CopiadorEImpostor.ha_copiador_fora_do_nome` (proof elided · prova elidida)

> Havendo um vetor NÃO NULO cego ao Nome (com `a` não nulo, isso pede dimensão pelo menos
> 2), há outro copiador da mesma palavra, diferente do
> posto e fora do Nome: a sua trava vale `b` em todo ponto. A trava é que seleciona o posto.

```lean
theorem ha_copiador_fora_do_nome (a b : H) (hb : post a b = 0) (hb0 : b ≠ 0) :
    Copiador (⇑(post a)) (fun ψ => post a ψ + b)
      ∧ (fun ψ => post a ψ + b) ≠ ⇑(post a)
      ∧ ∀ ψ, (1 - post a) (post a ψ + b) = b := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_projetor_nao_depende_do_multiplo` (proof elided · prova elidida)

> O projetor `post a` é o mesmo para todo múltiplo não nulo do vetor (em particular, toda fase). Que o projetor
> seja a palavra é escolha deste arquivo (seção 8); na pedra PALAVRA ele é a letra.

```lean
theorem o_projetor_nao_depende_do_multiplo (a : H) (c : ℂ) (hc : c ≠ 0) : post (c • a) = post a := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_leitura_escalar_nao_ve_a_fase_global` (proof elided · prova elidida)

> A leitura ESCALAR `memory P ψ = ⟪ψ, P ψ⟫` de qualquer operador não vê a fase global do estado lido. Não é a
> leitura angular da pedra PALAVRA, em que o observador lê a fase.

```lean
theorem a_leitura_escalar_nao_ve_a_fase_global (P : H →L[ℂ] H) (ψ : H) (c : ℂ) (hc : ‖c‖ = 1) :
    memory P (c • ψ) = memory P ψ := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_posto_nao_e_copiador_da_leitura_escalar` (proof elided · prova elidida)

> **CONTROLE QUE REPROVA.** Com a palavra := a leitura escalar do Nome, o posto NÃO é copiador: `a` e `i•a` têm a
> mesma leitura e cópias diferentes (o posto guarda a fase que a leitura não vê).

```lean
theorem o_posto_nao_e_copiador_da_leitura_escalar (a : H) (ha : ‖a‖ = 1) :
    ¬ Copiador (memory (post a)) (⇑(post a)) := …
```

**def** `TGLExt.CopiadorEImpostor.palavraDoFundo`

> A palavra do fundo: a cada instância, o conteúdo lido do Nome das soluções.

```lean
def palavraDoFundo (c : X → ℕ) : ℂ :=
  TGLExt.Identidade.oQueSou (TGLExt.TraducaoTuring.nomeDasSolucoes c)
```

**theorem** `TGLExt.CopiadorEImpostor.a_leitura_sem_ciclo_nao_depende_da_instancia` (proof elided · prova elidida)

> A leitura sem ciclo (`s = 0`) do leitor do fundo não depende da instância: é `NuncaPaga`. (Fiação de
> `LeitorDoFundo.sem_escala_a_leitura_e_um`.)

```lean
theorem a_leitura_sem_ciclo_nao_depende_da_instancia [Nonempty X] (L : TGLExt.AEscala.LeitorDoFundo X) :
    NuncaPaga (fun c : X → ℕ => L.leitura c 0) := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_leitor_do_fundo_imprime` (proof elided · prova elidida)

> No limite do tempo, a leitura final é a palavra do fundo. (Fiação de `LeitorDoFundo.o_limite_e_o_que_sou`.)

```lean
theorem o_leitor_do_fundo_imprime (L : TGLExt.AEscala.LeitorDoFundo X) :
    Imprime (palavraDoFundo (X := X)) L.limite := …
```

**theorem** `TGLExt.CopiadorEImpostor.palavra_do_fundo_resolvida` (proof elided · prova elidida)

> A palavra do fundo vale 1 na instância em que tudo resolve.

```lean
theorem palavra_do_fundo_resolvida [Nonempty X] : palavraDoFundo (fun _ : X => (0 : ℕ)) = 1 := …
```

**theorem** `TGLExt.CopiadorEImpostor.palavra_do_fundo_sem_solucao` (proof elided · prova elidida)

> A palavra do fundo vale 0 na instância sem solução.

```lean
theorem palavra_do_fundo_sem_solucao [Nonempty X] : palavraDoFundo (fun _ : X => (1 : ℕ)) = 0 := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_palavra_do_fundo_tem_dois_sentidos` (proof elided · prova elidida)

> A palavra do fundo tem dois sentidos.

```lean
theorem a_palavra_do_fundo_tem_dois_sentidos [Nonempty X] :
    ∃ c c' : X → ℕ, palavraDoFundo c ≠ palavraDoFundo c' := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_leitura_sem_ciclo_nao_imprime_a_palavra_do_fundo` (proof elided · prova elidida)

> Logo a leitura sem ciclo não imprime a palavra do fundo (o teorema da seção 1, aplicado). Isto NÃO é marca só do
> Pai da Mentira: em tempo finito a leitura também não a imprime (`nenhum_tempo_finito_imprime`).

```lean
theorem a_leitura_sem_ciclo_nao_imprime_a_palavra_do_fundo [Nonempty X]
    (L : TGLExt.AEscala.LeitorDoFundo X) :
    ¬ Imprime (palavraDoFundo (X := X)) (fun c : X → ℕ => L.leitura c 0) := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_leitura_da_instancia_constante` (proof elided · prova elidida)

> A leitura de uma instância de custo constante `k`, com o tempo pago `s`, é `e^{−s·k}`.

```lean
theorem a_leitura_da_instancia_constante [Nonempty X] (L : TGLExt.AEscala.LeitorDoFundo X)
    (k : ℕ) (s : ℝ) :
    L.leitura (fun _ : X => k) s = ((Real.exp (-(s * (k : ℝ))) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_leitura_do_fundo_so_nao_depende_da_instancia_sem_ciclo` (proof elided · prova elidida)

> ★ **NO MODELO DO KERNEL, A LEITURA SÓ DEIXA DE DEPENDER DA INSTÂNCIA SEM CICLO (`s = 0`).** Só a ida é conteúdo
> próprio deste arquivo; a volta é do kernel. Vale dentro do tipo `LeitorDoFundo`: fora dele o decisor sem escala do
> kernel não depende do tempo e não é `NuncaPaga`.

```lean
theorem a_leitura_do_fundo_so_nao_depende_da_instancia_sem_ciclo [Nonempty X]
    (L : TGLExt.AEscala.LeitorDoFundo X) (s : ℝ) :
    NuncaPaga (fun c : X → ℕ => L.leitura c s) ↔ s = 0 := …
```

**theorem** `TGLExt.CopiadorEImpostor.nenhum_tempo_finito_imprime` (proof elided · prova elidida)

> **CONTROLE QUE REPROVA.** Em tempo FINITO nenhuma leitura do leitor do fundo é a palavra do fundo: na instância
> sem solução a leitura vale `e^{−s}`, que não é zero. Só o limite imprime.

```lean
theorem nenhum_tempo_finito_imprime [Nonempty X] (L : TGLExt.AEscala.LeitorDoFundo X) (s : ℝ) :
    ¬ Imprime (palavraDoFundo (X := X)) (fun c : X → ℕ => L.leitura c s) := …
```

**def** `TGLExt.CopiadorEImpostor.decisorSemEscala`

> O decisor sem escala do kernel, no vocabulário deste arquivo: a resposta não depende do tempo.

```lean
def decisorSemEscala (c : X → ℕ) (_s : ℝ) : ℂ := if ∃ x, c x = 0 then 1 else 0
```

**theorem** `TGLExt.CopiadorEImpostor.o_decisor_nao_depende_do_tempo` (proof elided · prova elidida)

> O decisor sem escala não depende do tempo (por definição).

```lean
theorem o_decisor_nao_depende_do_tempo (c : X → ℕ) (s t : ℝ) :
    decisorSemEscala c s = decisorSemEscala c t := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_decisor_nao_e_nunca_paga` (proof elided · prova elidida)

> **A TERCEIRA FIGURA.** O decisor sem escala não depende do tempo e NÃO é `NuncaPaga`: depende da instância. Fora
> da família `LeitorDoFundo`, não depender do tempo não dá a leitura constante.

```lean
theorem o_decisor_nao_e_nunca_paga [Nonempty X] (s : ℝ) :
    ¬ NuncaPaga (fun c : X → ℕ => decisorSemEscala c s) := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_decisor_nao_e_leitura_de_leitor_do_fundo` (proof elided · prova elidida)

> O kernel já diz que ele não é a leitura de leitor do fundo nenhum.

```lean
theorem o_decisor_nao_e_leitura_de_leitor_do_fundo [Nonempty X] (L : TGLExt.AEscala.LeitorDoFundo X) :
    L.leitura ≠ decisorSemEscala := …
```

**theorem** `TGLExt.CopiadorEImpostor.tudo_comuta_com_K_sse_espectro_de_resposta_constante` (proof elided · prova elidida)

> Tudo comuta com `K = diag d` se e somente se `d`, lido como função do índice no nível, é de resposta constante
> (`NuncaPaga`). É `TGLExt.empire_perfection_is_no_contrast`, com a conclusão escrita no vocabulário deste arquivo.

```lean
theorem tudo_comuta_com_K_sse_espectro_de_resposta_constante {n : ℕ} (d : Fin n → ℝ) :
    (∀ A : Matrix (Fin n) (Fin n) ℝ, Matrix.diagonal d * A = A * Matrix.diagonal d) ↔ NuncaPaga d := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_identidade_nunca_paga_sse_um_igual_a_zero` (proof elided · prova elidida)

> O leitor IDENTIDADE é de resposta constante exatamente quando 1 = 0: é `TheAlphaAndTheOmega.the_falsity_is_categorial`
> (v310: 1 = 0 só onde há um nome só) no vocabulário deste arquivo. Liga por TERMO as duas espécies que o cabeçalho
> separa, a identidade e a constante: coincidem exatamente no colapso.

```lean
theorem a_identidade_nunca_paga_sse_um_igual_a_zero {R : Type} [MulZeroOneClass R] :
    NuncaPaga (id : R → R) ↔ (1 : R) = 0 := …
```

**def** `TGLExt.CopiadorEImpostor.Bate`

> A página `x` bate com o registro `r` quando têm o mesmo sentido.

```lean
def Bate (ρ : X → V) (x r : X) : Prop := ρ x = ρ r
```

**theorem** `TGLExt.CopiadorEImpostor.sem_o_registro_ninguem_julga_se_bate` (proof elided · prova elidida)

> **SEM O REGISTRO NINGUÉM JULGA SE BATE.** Se a palavra tem dois sentidos, nenhum juízo feito só sobre a página
> decide, para todo registro, se a página bate com ele.

```lean
theorem sem_o_registro_ninguem_julga_se_bate (ρ : X → V) (h2 : ∃ a b, ρ a ≠ ρ b) :
    ¬ ∃ f : X → Prop, ∀ x r, f x ↔ Bate ρ x r := …
```

**theorem** `TGLExt.CopiadorEImpostor.julga_sem_registro_sse_um_sentido_so` (proof elided · prova elidida)

> E é exato: um juízo só sobre a página existe se e somente se a palavra é de resposta constante (tudo bate com
> tudo).

```lean
theorem julga_sem_registro_sse_um_sentido_so (ρ : X → V) :
    (∃ f : X → Prop, ∀ x r, f x ↔ Bate ρ x r) ↔ NuncaPaga ρ := …
```

**def** `TGLExt.CopiadorEImpostor.primeiro`

> O primeiro leitor: responde pela página.

```lean
def primeiro (ρ : X → V) (p : X × X) : V := ρ p.1
```

**def** `TGLExt.CopiadorEImpostor.segundo`

> O segundo leitor: responde pelo registro.

```lean
def segundo (ρ : X → V) (p : X × X) : V := ρ p.2
```

**def** `TGLExt.CopiadorEImpostor.confere`

> O juízo do terceiro leitor sobre o caso (página, registro): a página bate com o registro.

```lean
def confere (ρ : X → V) (p : X × X) : Prop := Bate ρ p.1 p.2
```

**theorem** `TGLExt.CopiadorEImpostor.o_primeiro_so_ve_a_pagina` (proof elided · prova elidida)

```lean
theorem o_primeiro_so_ve_a_pagina (ρ : X → V) : PagouSo (Prod.fst : X × X → X) (primeiro ρ) := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_segundo_so_ve_o_registro` (proof elided · prova elidida)

```lean
theorem o_segundo_so_ve_o_registro (ρ : X → V) : PagouSo (Prod.snd : X × X → X) (segundo ρ) := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_juizo_e_o_primeiro_contra_o_segundo` (proof elided · prova elidida)

> O juízo do terceiro é a resposta do primeiro posta contra a do segundo. (Por definição.)

```lean
theorem o_juizo_e_o_primeiro_contra_o_segundo (ρ : X → V) (p : X × X) :
    confere ρ p ↔ primeiro ρ p = segundo ρ p := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_juizo_nao_sai_so_da_pagina` (proof elided · prova elidida)

> O juízo não sai só da página.

```lean
theorem o_juizo_nao_sai_so_da_pagina (ρ : X → V) (h2 : ∃ a b, ρ a ≠ ρ b) :
    ¬ PagouSo (Prod.fst : X × X → X) (confere ρ) := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_juizo_nao_sai_so_do_registro` (proof elided · prova elidida)

> O juízo não sai só do registro.

```lean
theorem o_juizo_nao_sai_so_do_registro (ρ : X → V) (h2 : ∃ a b, ρ a ≠ ρ b) :
    ¬ PagouSo (Prod.snd : X × X → X) (confere ρ) := …
```

**def** `TGLExt.CopiadorEImpostor.confereB`

> O juízo do terceiro leitor como resposta de sim ou não.

```lean
def confereB (ρ : X → V) (p : X × X) : Bool := decide (confere ρ p)
```

**theorem** `TGLExt.CopiadorEImpostor.confereB_sim_sse` (proof elided · prova elidida)

```lean
theorem confereB_sim_sse (ρ : X → V) (p : X × X) : confereB ρ p = true ↔ confere ρ p := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_teste_reprova_quem_so_ve_a_pagina_sse` (proof elided · prova elidida)

> **O QUE O TESTE PRECISA CONTER CONTRA QUEM SÓ VÊ A PÁGINA.** Um conjunto de casos reprova TODO juiz cuja
> resposta só depende da página se e somente se traz a mesma página em dois casos de juízos diferentes (um registro com
> que ela bate e outro com que não bate). É o teorema do par da seção 2, com o que se vê := a página.

```lean
theorem o_teste_reprova_quem_so_ve_a_pagina_sse (ρ : X → V) (S : Set (X × X)) :
    (∀ I : X × X → Bool, PagouSo (Prod.fst : X × X → X) I → ¬ ImprimeEm (confereB ρ) I S) ↔
      ∃ p ∈ S, ∃ q ∈ S, p.1 = q.1 ∧ confereB ρ p ≠ confereB ρ q := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_teste_reprova_quem_so_ve_o_registro_sse` (proof elided · prova elidida)

> **O QUE O TESTE PRECISA CONTER CONTRA QUEM SÓ VÊ O REGISTRO.** Um conjunto de casos reprova TODO juiz cuja
> resposta só depende do registro se e somente se traz, contra o mesmo registro, dois casos de juízos diferentes (uma
> página que bate e uma que não bate).

```lean
theorem o_teste_reprova_quem_so_ve_o_registro_sse (ρ : X → V) (S : Set (X × X)) :
    (∀ I : X × X → Bool, PagouSo (Prod.snd : X × X → X) I → ¬ ImprimeEm (confereB ρ) I S) ↔
      ∃ p ∈ S, ∃ q ∈ S, p.2 = q.2 ∧ confereB ρ p ≠ confereB ρ q := …
```

**def** `TGLExt.CopiadorEImpostor.Legitimo`

> O pacote (assinatura inscrita, sinal que a leva) é legítimo quando a releitura do sinal devolve a assinatura.

```lean
def Legitimo (ρ : X → V) (p : V × X) : Prop := ρ p.2 = p.1
```

**def** `TGLExt.CopiadorEImpostor.emitir`

> A emissão: a origem inscreve no pacote a leitura do próprio sinal.

```lean
def emitir (ρ : X → V) (x : X) : V × X := (ρ x, x)
```

**theorem** `TGLExt.CopiadorEImpostor.o_emitido_e_legitimo` (proof elided · prova elidida)

> O pacote emitido é legítimo. (Por definição.)

```lean
theorem o_emitido_e_legitimo (ρ : X → V) (x : X) : Legitimo ρ (emitir ρ x) := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_copia_mantem_o_pacote_legitimo` (proof elided · prova elidida)

> A cópia do sinal por um copiador mantém o pacote legítimo. Só usa que a reprodução guarda o sentido: vale para
> toda reprodução que imprime.

```lean
theorem a_copia_mantem_o_pacote_legitimo {ρ : X → V} {R : X → X} (h : Copiador ρ R) (p : V × X)
    (hp : Legitimo ρ p) : Legitimo ρ (p.1, R p.2) := …
```

**theorem** `TGLExt.CopiadorEImpostor.outra_forma_de_mesmo_sentido_e_legitima` (proof elided · prova elidida)

> Outra forma, mesmo sentido: o pacote continua legítimo. (Por definição: a conclusão é a hipótese.)

```lean
theorem outra_forma_de_mesmo_sentido_e_legitima (ρ : X → V) (x x' : X) (h : ρ x' = ρ x) :
    Legitimo ρ (ρ x, x') := …
```

**theorem** `TGLExt.CopiadorEImpostor.a_imposicao_nao_e_legitima` (proof elided · prova elidida)

> A imposição, como definida aqui (sinal de outro sentido sob a assinatura inscrita), não é legítima: é a
> definição.

```lean
theorem a_imposicao_nao_e_legitima (ρ : X → V) (x x' : X) (h : ρ x' ≠ ρ x) :
    ¬ Legitimo ρ (ρ x, x') := …
```

**theorem** `TGLExt.CopiadorEImpostor.so_pela_assinatura_ninguem_julga` (proof elided · prova elidida)

> **SEM O PAR NÃO HÁ JUÍZO (i).** Se a palavra tem dois sentidos, ninguém julga a legitimidade do pacote só pela
> assinatura. É o fato da seção 11 no vocabulário do pacote.

```lean
theorem so_pela_assinatura_ninguem_julga (ρ : X → V) (h2 : ∃ a b, ρ a ≠ ρ b) :
    ¬ ∃ f : V → Prop, ∀ p : V × X, f p.1 ↔ Legitimo ρ p := …
```

**theorem** `TGLExt.CopiadorEImpostor.so_pelo_sinal_ninguem_julga` (proof elided · prova elidida)

> **SEM O PAR NÃO HÁ JUÍZO (ii).** Se a palavra tem dois sentidos, ninguém julga a legitimidade do pacote só pelo
> sinal. É o fato da seção 11 no vocabulário do pacote.

```lean
theorem so_pelo_sinal_ninguem_julga (ρ : X → V) (h2 : ∃ a b, ρ a ≠ ρ b) :
    ¬ ∃ g : X → Prop, ∀ p : V × X, g p.2 ↔ Legitimo ρ p := …
```

**theorem** `TGLExt.CopiadorEImpostor.bate_sse_legitimo_sob_a_assinatura_do_registro` (proof elided · prova elidida)

> O registro da seção 11 só entra no juízo pela sua assinatura (o sentido lido dele, `ρ r`): a página bate com o
> registro se e somente se o pacote (assinatura do registro, página) é legítimo. Por definição.

```lean
theorem bate_sse_legitimo_sob_a_assinatura_do_registro (ρ : X → V) (x r : X) :
    Bate ρ x r ↔ Legitimo ρ (ρ r, x) := …
```

**theorem** `TGLExt.CopiadorEImpostor.um_resumo_julga_sse_separa_os_sentidos` (proof elided · prova elidida)

> **QUAL RESUMO SERVE.** Um resumo `h` do registro permite julgar se a página bate com ele se e somente se `h`
> separa os sentidos: registros de mesmo resumo têm o mesmo sentido.

```lean
theorem um_resumo_julga_sse_separa_os_sentidos {H : Type} (ρ : X → V) (h : X → H) :
    (∃ J : H → X → Prop, ∀ x r, J (h r) x ↔ Bate ρ x r) ↔ (∀ r r', h r = h r' → ρ r = ρ r') := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_sentido_e_resumo_que_julga` (proof elided · prova elidida)

> O próprio sentido é um resumo que serve.

```lean
theorem o_sentido_e_resumo_que_julga (ρ : X → V) :
    ∃ J : V → X → Prop, ∀ x r, J (ρ r) x ↔ Bate ρ x r := …
```

**theorem** `TGLExt.CopiadorEImpostor.resumo_que_confunde_sentidos_nao_julga` (proof elided · prova elidida)

> Contrapositiva da ida: um resumo que confunde dois registros de sentidos diferentes não serve.

```lean
theorem resumo_que_confunde_sentidos_nao_julga {H : Type} (ρ : X → V) (h : X → H)
    (hc : ∃ r r', h r = h r' ∧ ρ r ≠ ρ r') :
    ¬ ∃ J : H → X → Prop, ∀ x r, J (h r) x ↔ Bate ρ x r := …
```

**def** `TGLExt.CopiadorEImpostor.casosDoGrupo`

> Os quatro casos do grupo: (página, registro).

```lean
def casosDoGrupo (a b : X) : List (X × X) := [(a, a), (a, b), (b, a), (b, b)]
```

**def** `TGLExt.CopiadorEImpostor.acertos`

> Quantos casos da lista o juiz `I` acerta (a resposta certa é `confereB ρ`).

```lean
noncomputable def acertos (ρ : X → V) (I : X × X → Bool) (L : List (X × X)) : ℕ :=
  L.countP (fun p => I p == confereB ρ p)
```

**theorem** `TGLExt.CopiadorEImpostor.confereB_mesmo` (proof elided · prova elidida)

> A página contra o registro dela mesma: bate.

```lean
theorem confereB_mesmo (ρ : X → V) (a : X) : confereB ρ (a, a) = true := …
```

**theorem** `TGLExt.CopiadorEImpostor.confereB_outro` (proof elided · prova elidida)

> A página contra um registro de outro sentido: não bate.

```lean
theorem confereB_outro (ρ : X → V) (a b : X) (hab : ρ a ≠ ρ b) : confereB ρ (a, b) = false := …
```

**theorem** `TGLExt.CopiadorEImpostor.quem_so_ve_a_pagina_acerta_exatamente_a_metade` (proof elided · prova elidida)

> ★ **UM LADO SÓ ACERTA EXATAMENTE A METADE (a página).** No grupo de dois sentidos, todo juiz cuja resposta só depende da
> página acerta exatamente dois dos quatro casos.

```lean
theorem quem_so_ve_a_pagina_acerta_exatamente_a_metade (ρ : X → V) (a b : X) (hab : ρ a ≠ ρ b)
    (I : X × X → Bool) (hI : PagouSo (Prod.fst : X × X → X) I) :
    acertos ρ I (casosDoGrupo a b) = 2 := …
```

**theorem** `TGLExt.CopiadorEImpostor.quem_so_ve_o_registro_acerta_exatamente_a_metade` (proof elided · prova elidida)

> ★ **UM LADO SÓ ACERTA EXATAMENTE A METADE (o registro).** O mesmo para o juiz cuja resposta só depende do registro.

```lean
theorem quem_so_ve_o_registro_acerta_exatamente_a_metade (ρ : X → V) (a b : X) (hab : ρ a ≠ ρ b)
    (I : X × X → Bool) (hI : PagouSo (Prod.snd : X × X → X) I) :
    acertos ρ I (casosDoGrupo a b) = 2 := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_juizo_pelo_par_acerta_os_quatro` (proof elided · prova elidida)

> O juízo pelo par acerta os quatro.

```lean
theorem o_juizo_pelo_par_acerta_os_quatro (ρ : X → V) (a b : X) :
    acertos ρ (confereB ρ) (casosDoGrupo a b) = 4 := …
```

**theorem** `TGLExt.CopiadorEImpostor.quem_acerta_os_quatro_usa_os_dois_lados` (proof elided · prova elidida)

> **QUEM ACERTA OS QUATRO USA OS DOIS LADOS** (corolário das duas contagens da metade). No grupo de dois sentidos, o juiz que acerta os quatro casos não é função
> só da página nem só do registro.

```lean
theorem quem_acerta_os_quatro_usa_os_dois_lados (ρ : X → V) (a b : X) (hab : ρ a ≠ ρ b)
    (I : X × X → Bool) (h4 : acertos ρ I (casosDoGrupo a b) = 4) :
    ¬ PagouSo (Prod.fst : X × X → X) I ∧ ¬ PagouSo (Prod.snd : X × X → X) I := …
```

**theorem** `TGLExt.CopiadorEImpostor.sem_dois_sentidos_o_constante_acerta_os_quatro` (proof elided · prova elidida)

> **CONTROLE QUE REPROVA.** Sem dois sentidos a conta não vale: se a palavra é de resposta constante, o juiz que diz sempre
> “bate” (função de lado nenhum) acerta os quatro.

```lean
theorem sem_dois_sentidos_o_constante_acerta_os_quatro (ρ : X → V) (h : NuncaPaga ρ) (a b : X) :
    acertos ρ (fun _ => true) (casosDoGrupo a b) = 4 := …
```

**theorem** `TGLExt.CopiadorEImpostor.confereB_sim` (proof elided · prova elidida)

```lean
theorem confereB_sim {ρ : X → V} {p : X × X} (h : ρ p.1 = ρ p.2) : confereB ρ p = true := …
```

**theorem** `TGLExt.CopiadorEImpostor.confereB_nao` (proof elided · prova elidida)

```lean
theorem confereB_nao {ρ : X → V} {p : X × X} (h : ρ p.1 ≠ ρ p.2) : confereB ρ p = false := …
```

**def** `TGLExt.CopiadorEImpostor.grupo`

> O grupo 2 × 2: duas páginas e dois assentos, as quatro combinações.

```lean
def grupo (x0 x1 r0 r1 : X) : Set (X × X) :=
  {p | (p.1 = x0 ∨ p.1 = x1) ∧ (p.2 = r0 ∨ p.2 = r1)}
```

**def** `TGLExt.CopiadorEImpostor.tresCasas`

> Três casas só: falta a casa (página mexida, assento mexido).

```lean
def tresCasas (x0 x1 r0 r1 : X) : Set (X × X) :=
  {p | p = (x0, r0) ∨ p = (x0, r1) ∨ p = (x1, r0)}
```

**theorem** `TGLExt.CopiadorEImpostor.mem_grupo` (proof elided · prova elidida)

```lean
theorem mem_grupo {x0 x1 r0 r1 : X} {p : X × X} :
    p ∈ grupo x0 x1 r0 r1 ↔ ((p.1 = x0 ∨ p.1 = x1) ∧ (p.2 = r0 ∨ p.2 = r1)) := …
```

**theorem** `TGLExt.CopiadorEImpostor.mem_tresCasas` (proof elided · prova elidida)

```lean
theorem mem_tresCasas {x0 x1 r0 r1 : X} {p : X × X} :
    p ∈ tresCasas x0 x1 r0 r1 ↔ (p = (x0, r0) ∨ p = (x0, r1) ∨ p = (x1, r0)) := …
```

**theorem** `TGLExt.CopiadorEImpostor.tresCasas_sub_grupo` (proof elided · prova elidida)

```lean
theorem tresCasas_sub_grupo (x0 x1 r0 r1 : X) : tresCasas x0 x1 r0 r1 ⊆ grupo x0 x1 r0 r1 := …
```

**theorem** `TGLExt.CopiadorEImpostor.tres_casas_trazem_o_par_da_pagina` (proof elided · prova elidida)

> O par contra quem só vê a página: a mesma página `x0` diante de `r0` (bate) e de `r1` (não bate).

```lean
theorem tres_casas_trazem_o_par_da_pagina (h0 : ρ x0 = ρ r0) (h1 : ρ x1 = ρ r1) (hne : ρ x0 ≠ ρ x1) :
    ∃ p ∈ tresCasas x0 x1 r0 r1, ∃ q ∈ tresCasas x0 x1 r0 r1,
      p.1 = q.1 ∧ confereB ρ p ≠ confereB ρ q := …
```

**theorem** `TGLExt.CopiadorEImpostor.tres_casas_trazem_o_par_do_registro` (proof elided · prova elidida)

> O par contra quem só vê o registro: o mesmo registro `r0` diante de `x0` (bate) e de `x1` (não bate).

```lean
theorem tres_casas_trazem_o_par_do_registro (h0 : ρ x0 = ρ r0) (hne : ρ x0 ≠ ρ x1) :
    ∃ p ∈ tresCasas x0 x1 r0 r1, ∃ q ∈ tresCasas x0 x1 r0 r1,
      p.2 = q.2 ∧ confereB ρ p ≠ confereB ρ q := …
```

**theorem** `TGLExt.CopiadorEImpostor.nas_tres_casas_quem_acerta_usa_os_dois_lados` (proof elided · prova elidida)

> Já nas três casas, quem acerta tudo não é função só da página nem só do registro.

```lean
theorem nas_tres_casas_quem_acerta_usa_os_dois_lados (h0 : ρ x0 = ρ r0) (h1 : ρ x1 = ρ r1)
    (hne : ρ x0 ≠ ρ x1) (I : X × X → Bool)
    (hI : ImprimeEm (confereB ρ) I (tresCasas x0 x1 r0 r1)) :
    ¬ PagouSo (Prod.fst : X × X → X) I ∧ ¬ PagouSo (Prod.snd : X × X → X) I := …
```

**theorem** `TGLExt.CopiadorEImpostor.no_grupo_quem_acerta_os_quatro_usa_os_dois_lados` (proof elided · prova elidida)

> NO GRUPO 2 × 2, QUEM ACERTA OS QUATRO NÃO É FUNÇÃO SÓ DA PÁGINA NEM SÓ DO REGISTRO. Corolário dos dois
> teoremas da seção 11; juiz que não sorteia; tudo ou nada.

```lean
theorem no_grupo_quem_acerta_os_quatro_usa_os_dois_lados (h0 : ρ x0 = ρ r0) (h1 : ρ x1 = ρ r1)
    (hne : ρ x0 ≠ ρ x1) (I : X × X → Bool)
    (hI : ImprimeEm (confereB ρ) I (grupo x0 x1 r0 r1)) :
    ¬ PagouSo (Prod.fst : X × X → X) I ∧ ¬ PagouSo (Prod.snd : X × X → X) I := …
```

**theorem** `TGLExt.CopiadorEImpostor.nas_tres_casas_passa_quem_confere_cada_lado_com_o_original` (proof elided · prova elidida)

> ★ **AS TRÊS CASAS NÃO BASTAM.** Nelas passa um juiz que não compara os dois lados: confere a página com o
> original (`x0`), confere o assento com o original, e diz que bate quando os dois conferem. Usa os dois lados e não
> julga pelo par.

```lean
theorem nas_tres_casas_passa_quem_confere_cada_lado_com_o_original (h0 : ρ x0 = ρ r0)
    (h1 : ρ x1 = ρ r1) (hne : ρ x0 ≠ ρ x1) :
    ∃ f g : X → Bool,
      ImprimeEm (confereB ρ) (fun p : X × X => f p.1 && g p.2) (tresCasas x0 x1 r0 r1) := …
```

**theorem** `TGLExt.CopiadorEImpostor.no_grupo_nenhum_juiz_de_dois_selos_passa` (proof elided · prova elidida)

> ★ **A QUARTA CASA.** No grupo inteiro nenhum juiz da forma “a página confere E o assento confere” passa,
> sejam quais forem as duas conferências: a casa (página mexida, assento mexido) bate, e esse juiz não a aceita sem
> aceitar também uma casa que não bate.

```lean
theorem no_grupo_nenhum_juiz_de_dois_selos_passa (h0 : ρ x0 = ρ r0) (h1 : ρ x1 = ρ r1)
    (hne : ρ x0 ≠ ρ x1) (f g : X → Bool) :
    ¬ ImprimeEm (confereB ρ) (fun p : X × X => f p.1 && g p.2) (grupo x0 x1 r0 r1) := …
```

**theorem** `TGLExt.CopiadorEImpostor.no_grupo_nenhum_juiz_de_um_selo_ou_outro_passa` (proof elided · prova elidida)

> A mesma coisa para a forma “a página confere OU o assento confere”.

```lean
theorem no_grupo_nenhum_juiz_de_um_selo_ou_outro_passa (h0 : ρ x0 = ρ r0) (h1 : ρ x1 = ρ r1)
    (hne : ρ x0 ≠ ρ x1) (f g : X → Bool) :
    ¬ ImprimeEm (confereB ρ) (fun p : X × X => f p.1 || g p.2) (grupo x0 x1 r0 r1) := …
```

**theorem** `TGLExt.CopiadorEImpostor.no_grupo_passa_quem_casa_uma_marca_da_letra` (proof elided · prova elidida)

> ★ **CASAR LETRA COM LETRA PASSA, SE A LETRA DENUNCIA.** Seja `s` uma marca qualquer da letra (por exemplo, ter
> ou não palavra de negação na afirmação-alvo). Se, dentro do grupo, a marca acompanha o estado nos dois lados
> (`s x0 = s r0`, `s x1 = s r1`, `s x0 ≠ s x1`), o juiz que só compara a marca da página com a marca do assento acerta
> as quatro casas. Ele usa os dois lados e não lê sentido nenhum. Nenhum teorema deste arquivo o reprova: o material
> de um teste tem de medir esse risco pelo corte do teste.

```lean
theorem no_grupo_passa_quem_casa_uma_marca_da_letra (s : X → Bool) (h0 : ρ x0 = ρ r0)
    (h1 : ρ x1 = ρ r1) (hne : ρ x0 ≠ ρ x1) (hs0 : s x0 = s r0) (hs1 : s x1 = s r1)
    (hsne : s x0 ≠ s x1) :
    ImprimeEm (confereB ρ) (fun p : X × X => s p.1 == s p.2) (grupo x0 x1 r0 r1) := …
```

**theorem** `TGLExt.CopiadorEImpostor.com_o_registro_fixo_ha_quem_passe_so_pela_pagina` (proof elided · prova elidida)

> **COM O REGISTRO FIXO HÁ QUEM PASSE SÓ PELA PÁGINA.** Se todos os casos de um conjunto têm o mesmo registro,
> existe juiz que só vê a página e acerta todos. (Instância de `sem_o_par_ha_quem_passe_pagando_so_pi`.) É o limite
> do caso em que o índice fica intacto.

```lean
theorem com_o_registro_fixo_ha_quem_passe_so_pela_pagina (ρ : X → V) (S : Set (X × X)) (r0 : X)
    (hS : ∀ p ∈ S, p.2 = r0) :
    ∃ I : X × X → Bool, PagouSo (Prod.fst : X × X → X) I ∧ ImprimeEm (confereB ρ) I S := …
```

**theorem** `TGLExt.CopiadorEImpostor.nem_com_o_carimbo_se_julga_sem_o_registro` (proof elided · prova elidida)

> **NEM COM O CARIMBO SE JULGA SEM O REGISTRO.** Se a palavra tem dois sentidos, nenhum juízo feito sobre o que a
> página leva (uma assinatura declarada `n` e o corpo `x`) decide, para todo registro, se o corpo bate com ele.
> (Instância de `sem_o_registro_ninguem_julga_se_bate`.)

```lean
theorem nem_com_o_carimbo_se_julga_sem_o_registro (ρ : X → V) (h2 : ∃ a b, ρ a ≠ ρ b) :
    ¬ ∃ J : V → X → Prop, ∀ (n : V) (x r : X), J n x ↔ Bate ρ x r := …
```

**theorem** `TGLExt.CopiadorEImpostor.comparar_resumos_julga_sse_o_resumo_tem_o_nucleo_do_sentido` (proof elided · prova elidida)

> Comparar o resumo da página com o resumo do registro julga se e somente se o resumo separa os sentidos E é
> igual em textos de mesmo sentido (tem exatamente o núcleo do sentido). A primeira metade é a condição do teorema
> `um_resumo_julga_sse_separa_os_sentidos`; a segunda ele não pede.

```lean
theorem comparar_resumos_julga_sse_o_resumo_tem_o_nucleo_do_sentido {H : Type} (ρ : X → V)
    (h : X → H) :
    (∀ x r, (h x = h r ↔ Bate ρ x r)) ↔
      ((∀ a b, h a = h b → ρ a = ρ b) ∧ (∀ a b, ρ a = ρ b → h a = h b)) := …
```

**theorem** `TGLExt.CopiadorEImpostor.o_resumo_injetivo_serve_e_comparar_resumos_erra` (proof elided · prova elidida)

> **CONTROLE.** Um resumo injetivo (por exemplo o texto integral em bytes sob uma codificação injetiva; este termo não
> verifica a injetividade de um hash de tamanho fixo) SERVE no sentido do teorema do resumo da seção 12 (a
> informação basta a um juiz que ainda lê a página inteira) e, no entanto, comparar resumos ERRA em toda cópia de
> outra letra (`x ≠ r` com o mesmo sentido): o erro exige dois textos distintos com o mesmo sentido.

```lean
theorem o_resumo_injetivo_serve_e_comparar_resumos_erra {H : Type} (ρ : X → V) (h : X → H)
    (hinj : Function.Injective h) (x r : X) (hxr : x ≠ r) (hs : ρ x = ρ r) :
    (∃ J : H → X → Prop, ∀ x r, J (h r) x ↔ Bate ρ x r) ∧ ¬ (h x = h r ↔ Bate ρ x r) := …
```

**theorem** `TGLExt.CopiadorEImpostor.um_lado_so_sorteando_fica_em_um_dezesseis_avos` (proof elided · prova elidida)

> Se um juiz só vê a página e sorteia, com probabilidade `p` de dizer “bate” diante de `x0` e `q` diante de `x1`,
> e os quatro sorteios são independentes, a chance de acertar as quatro casas é `p(1−p)·q(1−q)`, que fica entre 0 e
> 1/16. Aqui só a desigualdade; o modelo de sorteio é hipótese de fora do Lean.

```lean
theorem um_lado_so_sorteando_fica_em_um_dezesseis_avos (p q : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    (hq0 : 0 ≤ q) (hq1 : q ≤ 1) :
    0 ≤ p * (1 - p) * (q * (1 - q)) ∧ p * (1 - p) * (q * (1 - q)) ≤ 1 / 16 := …
```

### `TGLExt.CorrelacoesDistintas` · v412 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CorrelacoesDistintas.lean)

**def** `IALD.CorrelacoesDistintas.implication`

> Each bit pair contributes one implication in each direction.

```lean
def implication {n : ℕ} (i : Fin n) (b : Bool) : Clausula (n+n) :=
  [⟨i.castAdd n, !b⟩, ⟨Fin.natAdd n i, b⟩]
```

**def** `IALD.CorrelacoesDistintas.equalCNF`

```lean
def equalCNF (n : ℕ) : CNF (n+n) :=
  List.ofFn (fun i => implication i true) ++ List.ofFn (fun i => implication i false)
```

**theorem** `IALD.CorrelacoesDistintas.syntax_size` (proof elided · prova elidida)

```lean
theorem syntax_size (n : ℕ) :
    (equalCNF n).length = 2*n ∧ ∀ c ∈ equalCNF n, c.length = 2 := …
```

**theorem** `IALD.CorrelacoesDistintas.pair_spec` (proof elided · prova elidida)

```lean
theorem pair_spec {n : ℕ} (u v : Fin n → Bool) (i : Fin n) :
    (satisfeita (implication i true) (Fin.append u v) = true ∧
    satisfeita (implication i false) (Fin.append u v) = true) ↔ u i = v i := …
```

**theorem** `IALD.CorrelacoesDistintas.equalCNF_spec` (proof elided · prova elidida)

```lean
theorem equalCNF_spec {n : ℕ} (u v : Fin n → Bool) :
    passes (equalCNF n) (Fin.append u v) = true ↔ u = v := …
```

**def** `IALD.CorrelacoesDistintas.residual`

> A residual is the function of the unassigned right half.

```lean
def residual {n : ℕ} (u : Fin n → Bool) (v : Fin n → Bool) : Bool :=
  passes (equalCNF n) (Fin.append u v)
```

**theorem** `IALD.CorrelacoesDistintas.residual_injective` (proof elided · prova elidida)

```lean
theorem residual_injective (n : ℕ) :
    Function.Injective (residual (n := n)) := …
```

**theorem** `IALD.CorrelacoesDistintas.fixed_order_width` (proof elided · prova elidida)

> Applies even if states are shared by every prefix with the same residual.

```lean
theorem fixed_order_width {n : ℕ} {S : Type*} [Fintype S]
    (afterLeft : (Fin n → Bool) → S) (finish : S → (Fin n → Bool) → Bool)
    (correct : ∀ u v, finish (afterLeft u) v = residual u v) :
    2 ^ n ≤ Fintype.card S := …
```

**inductive** `IALD.CorrelacoesDistintas.State`

> A left/right pair can instead be presented consecutively on a binary stream.

```lean
inductive State where
  | ready | expectFalse | expectTrue | dead
  deriving DecidableEq, Fintype
```

**def** `IALD.CorrelacoesDistintas.tick`

```lean
def tick : State → Bool → State
  | .ready, false => .expectFalse
  | .ready, true => .expectTrue
  | .expectFalse, false => .ready
  | .expectTrue, true => .ready
  | _, _ => .dead
```

**def** `IALD.CorrelacoesDistintas.pairStream`

```lean
def pairStream {n : ℕ} (u v : Fin n → Bool) (is : List (Fin n)) :=
  is.flatMap fun i => [u i, v i]
```

**theorem** `IALD.CorrelacoesDistintas.pairStream_length` (proof elided · prova elidida)

```lean
theorem pairStream_length {n : ℕ} (u v : Fin n → Bool) (is : List (Fin n)) :
    (pairStream u v is).length = 2 * is.length := …
```

**theorem** `IALD.CorrelacoesDistintas.interleaved_fold` (proof elided · prova elidida)

```lean
theorem interleaved_fold {n : ℕ} (u v : Fin n → Bool) (is : List (Fin n)) (ok : Bool) :
    (pairStream u v is).foldl tick (if ok then .ready else .dead) =
      if ok && is.all (fun i => u i == v i) then .ready else .dead := …
```

**theorem** `IALD.CorrelacoesDistintas.interleaved_reader` (proof elided · prova elidida)

```lean
theorem interleaved_reader {n : ℕ} (u v : Fin n → Bool) :
    ((pairStream u v (List.finRange n)).foldl tick .ready = .ready ↔
        passes (equalCNF n) (Fin.append u v) = true) ∧
    (pairStream u v (List.finRange n)).length = 2*n ∧ Fintype.card State = 4 := …
```

### `TGLExt.CorteDosPares` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CorteDosPares.lean)

**abbrev** `Codex.PairCut.Bits`

```lean
abbrev Bits (n : ℕ) := Fin n → Bool
```

**def** `Codex.PairCut.ExactCover`

> A relação é a avaliação da CNF plana de duas implicações por par cruzado.
> Uma cobertura pode ter sobreposições e várias testemunhas para a mesma entrada.

```lean
def ExactCover {n : ℕ} {K : Type*} (left right : K → Bits n → Prop) : Prop :=
  ∀ u v, passes (equalCNF n) (Fin.append u v) = true ↔ ∃ k, left k u ∧ right k v
```

**theorem** `Codex.PairCut.unique_diagonal` (proof elided · prova elidida)

> Misturar a esquerda de uma diagonal com a direita da outra permanece no
> retângulo. A CNF obriga, por isso, a igualdade das duas diagonais.

```lean
theorem unique_diagonal {n : ℕ} {K : Type*} {left right : K → Bits n → Prop}
    (h : ExactCover left right) {k : K} {u v : Bits n}
    (hu : left k u) (hv : right k v) : u = v := …
```

**theorem** `Codex.PairCut.rectangle_bound` (proof elided · prova elidida)

```lean
theorem rectangle_bound {n : ℕ} {K : Type*} [Fintype K]
    {left right : K → Bits n → Prop} (h : ExactCover left right) :
    2 ^ n ≤ Fintype.card K := …
```

**theorem** `Codex.PairCut.exact_cover_iff` (proof elided · prova elidida)

> Número mínimo exato de retângulos aceitos para esse corte entre os blocos.

```lean
theorem exact_cover_iff (n r : ℕ) :
    (∃ left right : Fin r → Bits n → Prop, ExactCover left right) ↔ 2 ^ n ≤ r := …
```

**def** `Codex.PairCut.truthMatrix`

> Matriz real 0/1 da avaliação da CNF sob uma atribuição dos dois lados.

```lean
def truthMatrix (n : ℕ) : Matrix (Bits n) (Bits n) ℝ :=
  fun u v => if passes (equalCNF n) (Fin.append u v) then 1 else 0
```

**theorem** `Codex.PairCut.truthMatrix_eq_one` (proof elided · prova elidida)

```lean
theorem truthMatrix_eq_one (n : ℕ) : truthMatrix n = 1 := …
```

**theorem** `Codex.PairCut.signed_product_bound` (proof elided · prova elidida)

> Mesmo com cancelamento, uma soma exata de produtos reais separados pelos
> mesmos blocos precisa de tantos termos quanto o posto da matriz identidade.
> O alvo numérico aqui é a função verdade 0/1.

```lean
theorem signed_product_bound {n : ℕ} {K : Type*} [Fintype K]
    (left right : K → Bits n → ℝ)
    (h : ∀ u v, (∑ k, left k u * right k v) = truthMatrix n u v) :
    2 ^ n ≤ Fintype.card K := …
```

### `TGLExt.CorteDosParesCruzados` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CorteDosParesCruzados.lean)

**def** `Codex.CrossedPairCut.transform`

> O primeiro par transmite o controle; cada outro par pode inverter o seu bit.

```lean
def transform {n : ℕ} (u : Bits (n+1)) : Bits (n+1) :=
  Fin.cases (u 0) (fun i => Bool.xor (u 0) (u i.succ))
```

**theorem** `Codex.CrossedPairCut.transform_twice` (proof elided · prova elidida)

```lean
theorem transform_twice {n : ℕ} (u : Bits (n+1)) : transform (transform u) = u := …
```

**def** `Codex.CrossedPairCut.gate`

> Se os dois bits esquerdos são s e d, o bit direito correspondente deve ser s xor d.

```lean
def gate {n : ℕ} (i : Fin n) (s d : Bool) : Clausula ((n+1)+(n+1)) :=
  [⟨(0 : Fin (n+1)).castAdd (n+1), !s⟩, ⟨i.succ.castAdd (n+1), !d⟩,
   ⟨Fin.natAdd (n+1) i.succ, Bool.xor s d⟩]
```

**def** `Codex.CrossedPairCut.quartet`

```lean
def quartet {n : ℕ} (i : Fin n) : CNF ((n+1)+(n+1)) :=
  [gate i false false, gate i false true, gate i true false, gate i true true]
```

**def** `Codex.CrossedPairCut.crossedFormula`

```lean
def crossedFormula (n : ℕ) : CNF ((n+1)+(n+1)) :=
  [implication (0 : Fin (n+1)) true, implication 0 false] ++ (List.finRange n).flatMap quartet
```

**theorem** `Codex.CrossedPairCut.clause_count` (proof elided · prova elidida)

```lean
theorem clause_count (n : ℕ) : (crossedFormula n).length = 2 + 4*n := …
```

**theorem** `Codex.CrossedPairCut.quartet_spec` (proof elided · prova elidida)

```lean
theorem quartet_spec {n : ℕ} (i : Fin n) (u v : Bits (n+1)) :
    passes (quartet i) (Fin.append u v) = true ↔ v i.succ = Bool.xor (u 0) (u i.succ) := …
```

**theorem** `Codex.CrossedPairCut.flat_spec` (proof elided · prova elidida)

```lean
private theorem flat_spec {n : ℕ} {A : Type*} (is : List A) (f : A → CNF n) (x : Bits n) :
    passes (is.flatMap f) x = true ↔ ∀ i ∈ is, passes (f i) x = true := …
```

**theorem** `Codex.CrossedPairCut.crossed_spec` (proof elided · prova elidida)

```lean
theorem crossed_spec {n : ℕ} (u v : Bits (n+1)) :
    passes (crossedFormula n) (Fin.append u v) = true ↔ v = transform u := …
```

**theorem** `Codex.CrossedPairCut.crossed_cover_bound` (proof elided · prova elidida)

```lean
theorem crossed_cover_bound {n : ℕ} {K : Type*} [Fintype K]
    (left right : K → Bits (n+1) → Prop)
    (h : ∀ u v, passes (crossedFormula n) (Fin.append u v) = true ↔
      ∃ k, left k u ∧ right k v) : 2^(n+1) ≤ Fintype.card K := …
```

**theorem** `Codex.CrossedPairCut.crossed_signed_bound` (proof elided · prova elidida)

> A permutação das colunas converte a matriz da CNF cruzada na identidade.

```lean
theorem crossed_signed_bound {n : ℕ} {K : Type*} [Fintype K]
    (left right : K → Bits (n+1) → ℝ)
    (h : ∀ u v, (∑ k, left k u * right k v) =
      if passes (crossedFormula n) (Fin.append u v) then (1 : ℝ) else 0) :
    2^(n+1) ≤ Fintype.card K := …
```

### `TGLExt.CorteDosParesIntercalados` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CorteDosParesIntercalados.lean)

**inductive** `Codex.CrossedPairStream.Mode`

```lean
inductive Mode
  | start
  | anchor (control : Bool)
  | ready (control : Bool)
  | expect (control value : Bool)
  | dead
  deriving DecidableEq, Fintype
```

**def** `Codex.CrossedPairStream.step`

> Um símbolo binário por transição; o controle é guardado durante toda a leitura.

```lean
def step : Mode → Bool → Mode
  | .start, b => .anchor b
  | .anchor s, b => if s == b then .ready s else .dead
  | .ready s, a => .expect s (Bool.xor s a)
  | .expect s e, b => if e == b then .ready s else .dead
  | .dead, _ => .dead
```

**def** `Codex.CrossedPairStream.marked`

```lean
def marked (s ok : Bool) : Mode := if ok then .ready s else .dead
```

**theorem** `Codex.CrossedPairStream.step_pair` (proof elided · prova elidida)

```lean
private theorem step_pair (s ok a b : Bool) :
    step (step (marked s ok) a) b = marked s (ok && (Bool.xor s a == b)) := …
```

**theorem** `Codex.CrossedPairStream.after_pairs` (proof elided · prova elidida)

```lean
private theorem after_pairs {n : ℕ} (u v : Bits n) (is : List (Fin n)) (s ok : Bool) :
    (pairStream u v is).foldl step (marked s ok) =
      marked s (ok && is.all (fun i => Bool.xor s (u i) == v i)) := …
```

**def** `Codex.CrossedPairStream.stream`

```lean
def stream {n : ℕ} (u v : Bits (n+1)) : List Bool :=
  [u 0,v 0] ++ pairStream (fun i : Fin n => u i.succ) (fun i => v i.succ) (List.finRange n)
```

**theorem** `Codex.CrossedPairStream.interleaved_exact` (proof elided · prova elidida)

> Este leitor recebe a atribuição na ordem de pares, com a fórmula da família
> fixada. O comprimento é o número de transições do fold no fluxo apresentado.

```lean
theorem interleaved_exact {n : ℕ} (u v : Bits (n+1)) :
    ((stream u v).foldl step .start = .ready (u 0) ↔
       passes (crossedFormula n) (Fin.append u v) = true) ∧
      (stream u v).length = 2 * (n+1) ∧ Fintype.card Mode = 10 := …
```

**theorem** `Codex.CrossedPairStream.pinned_word` (proof elided · prova elidida)

> As cláusulas unitárias fixam os dois blocos. A avaliação passa então a ser
> a própria Palavra de uma família de CNFs, com os mesmos retângulos de consulta.

```lean
theorem pinned_word {n : ℕ} (u v : Bits (n+1)) :
    TGLExt.OPsiBitDaFormula.palavraDaFormula
      (crossedFormula n ++ IALD.InformacaoDoResumo.isolate (Fin.append u v)) = true ↔
        v = transform u := …
```

