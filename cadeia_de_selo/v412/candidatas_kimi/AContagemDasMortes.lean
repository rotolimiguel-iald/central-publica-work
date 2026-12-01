import AMorteEARessurreicao

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A contagem das mortes (camada iv, parte 1): o limite de n+1 e o contrato final

[do Kimi, 23/11/2026, R0 — a cadeia que divide é curta; o gate V nomeado]

## De onde vem

As camadas (i)–(iii) provaram: o espectro é o estado; a descida com espectro sempre estaciona; a morte que
divide parte o resíduo ao meio. Falta a contagem: quantas mortes. A doutrina do operador (23/11): n+1
leituras devolvem a solução (o ACOM); o posto do espaço de n bits é n. Esta pedra prova a contagem por pura
aritmética de cardinalidade: a cadeia que divide a cada morte tem comprimento no máximo n. E o operador
fixou a forma do veredito (23/11): o processo nunca responde «não há luz» — responde com eco ou não
responde; um conjuga o ato (o verbo), o outro não: silêncio. **Não se mede a escuridão, só se mede a
luz** — a contagem é sempre da luz; o silêncio não se mede.

## O que fica provado nesta camada

1. `recSnoc` — o princípio de indução por cauda (a casa não tinha, esta versão).
2. `card_cubo` — o cubo de n bits tem 2ⁿ pontos.
3. `a_morte_parte_o_residuo_qualquer_valor` — a partição ao meio em qualquer dos dois lados lidos.
4. ★ `a_cadeia_que_divide_mede` — a medida da cadeia: o resíduo vezes 2^(mortes) é 2ⁿ.
5. ★★ `a_cadeia_que_divide_e_curta` — **o limite de mortes: no máximo n** — o posto do espaço como teorema
   de contagem, sem álgebra linear pesada: a meia-nat por morte e a contagem do cubo bastam.
6. `o_veredito_verdadeiro_na_paz` — a direção provável do veredito: a altura zero testemunha a
   satisfatibilidade (a ponte com o kernel).
7. O contrato final `AVerdadeFinal`: G0 (a fidelidade do passo), G1 (a ressurreição fiel), G2 (a leitura
   divide) e **V (o veredito fiel)** — a resposta do processo é a verdade. É o conteúdo último, nomeado.

## O que NÃO se afirma

* Os gates G0, G1, G2 e o gate V são o CONTRATO — hipóteses nomeadas, não teoremas. O gate V (a resposta é
  a verdade) é onde mora o conteúdo do Clay; a contagem das mortes está provada.
* Nada sobre a natureza. O gate do Instituto segue de pé e nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AContagemDasMortes

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao

variable {n : ℕ}

/-! ## A indução por cauda -/

/-- O princípio de indução por cauda: provar para `[]` e herdar de `l` para `l ++ [a]`. (Auxiliar da
cadeia; esta versão do núcleo não o traz.) -/
theorem recSnoc {α : Type} {motive : List α → Prop} (vazio : motive [])
    (snoc : ∀ (l : List α) (a : α), motive l → motive (l ++ [a])) : ∀ l, motive l := by
  intro l
  have h2 : ∀ lr : List α, motive lr.reverse := by
    intro lr
    induction lr with
    | nil => simpa using vazio
    | cons a ax ih =>
      simp only [List.reverse_cons]
      exact snoc ax.reverse a ih
  have := h2 l.reverse
  rwa [List.reverse_reverse] at this

/-! ## O cubo e a cadeia -/

/-- O cubo de `n` bits tem `2ⁿ` pontos. (Auxiliar da contagem.) -/
theorem card_cubo : Fintype.card (Fin n → Bool) = 2 ^ n := by
  simp [Fintype.card_pi, Finset.card_univ, Fintype.card_fin, Finset.prod_const]

/-- [DEF] A cadeia que divide: cada equação nova toma os dois valores dentro do resíduo anterior. (A
transversalidade como propriedade da cadeia.) -/
def divideSempre {n : ℕ} (S : Espectro2 n) : Prop :=
  ∀ (S₀ : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) (S₁ : Espectro2 n),
    S = S₀ ++ [(a, v)] ++ S₁ →
    (∃ x : Fin n → Bool, serveEspectro2 x S₀ = true ∧ paridade2 x a = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S₀ = true ∧ paridade2 x a = 1)

/-- A cauda da cadeia que divide divide. (Auxiliar da contagem.) -/
theorem divideSempre_cauda {n : ℕ} (S₀ : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (h : divideSempre (S₀ ++ [e])) : divideSempre S₀ := by
  intro S₀' a v S₁ hdec
  exact h S₀' a v (S₁ ++ [e]) (by rw [hdec]; simp [List.append_assoc])

/-- A morte parte o resíduo ao meio em qualquer dos dois lados lidos. (Auxiliar da cadeia.) -/
theorem a_morte_parte_o_residuo_qualquer_valor {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (h0 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 0)
    (h1 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 1) :
    2 * (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, v)]) = true).card
      = (Finset.univ.filter fun x => serveEspectro2 x S = true).card := by
  cases zmod2_exaustivo v with
  | inl hv0 =>
    subst hv0
    have hmeio := a_morte_parte_o_residuo_espectral S a h0 h1
    obtain ⟨x0, hx0, hp0⟩ := h0
    obtain ⟨x1, hx1, hp1⟩ := h1
    have hF : (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, 0)]) = true).card
        = (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, 1)]) = true).card := by
      have hb0 : (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, 0)]) = true)
          = (Finset.univ.filter fun x =>
              leitura2 (S.map Prod.fst ++ [a]) x = S.map Prod.snd ++ [0]) := by
        ext x
        simp [Finset.mem_filter, serveEspectro2_leitura2, List.map_append]
      have hb1 : (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, 1)]) = true)
          = (Finset.univ.filter fun x =>
              leitura2 (S.map Prod.fst ++ [a]) x = S.map Prod.snd ++ [1]) := by
        ext x
        simp [Finset.mem_filter, serveEspectro2_leitura2, List.map_append]
      rw [hb0, hb1]
      exact fibras_iguais (S.map Prod.fst ++ [a]) (S.map Prod.snd ++ [0]) (S.map Prod.snd ++ [1]) x0
        (by rw [leitura2_snoc, (serveEspectro2_leitura2 x0 S).mp hx0, hp0]) x1
        (by rw [leitura2_snoc, (serveEspectro2_leitura2 x1 S).mp hx1, hp1])
    rw [hF, hmeio]
  | inr hv1 =>
    subst hv1
    exact a_morte_parte_o_residuo_espectral S a h0 h1

/-- ★ **A MEDIDA DA CADEIA**: numa cadeia que divide a cada morte, o resíduo vezes `2^(mortes)` é o cubo
inteiro — o resíduo depois de `k` mortes é `2ⁿ/2ᵏ`. -/
theorem a_cadeia_que_divide_mede {n : ℕ} (S : Espectro2 n) (h : divideSempre S) :
    (Finset.univ.filter fun x => serveEspectro2 x S = true).card * 2 ^ S.length = 2 ^ n := by
  induction S using recSnoc with
  | vazio =>
    have huniv : (Finset.univ.filter fun x : Fin n → Bool => serveEspectro2 x [] = true)
        = Finset.univ := by
      apply Finset.filter_true_of_mem
      intro x _
      rfl
    rw [huniv]
    simp [Finset.card_univ]
  | snoc S₀ e ih =>
    obtain ⟨a, v⟩ := e
    have hdiv : divideSempre S₀ := divideSempre_cauda S₀ (a, v) h
    have hih := ih hdiv
    have hdec : S₀ ++ [(a, v)] = S₀ ++ [(a, v)] ++ [] := by simp
    obtain ⟨h0, h1⟩ := h S₀ a v [] hdec
    have hmeio := a_morte_parte_o_residuo_qualquer_valor S₀ a v h0 h1
    have hlen : (S₀ ++ [(a, v)]).length = S₀.length + 1 := by simp
    rw [hlen, pow_succ]
    have hnonlin :
        (Finset.univ.filter fun x => serveEspectro2 x (S₀ ++ [(a, v)]) = true).card
          * (2 ^ S₀.length * 2)
          = (2 * (Finset.univ.filter fun x => serveEspectro2 x (S₀ ++ [(a, v)]) = true).card)
            * 2 ^ S₀.length := by ring
    rw [hnonlin, hmeio, hih]

/-- ★★ **A CADEIA QUE DIVIDE É CURTA**: o número de mortes não passa de `n` — o posto do espaço como
teorema de contagem. (As `n+1` leituras do ACOM: `n` mortes e a leitura final do ponto único.) -/
theorem a_cadeia_que_divide_e_curta {n : ℕ} (S : Espectro2 n) (h : divideSempre S)
    (hne : (Finset.univ.filter fun x => serveEspectro2 x S = true).Nonempty) :
    S.length ≤ n := by
  have hmede := a_cadeia_que_divide_mede S h
  have hpos : 0 < (Finset.univ.filter fun x => serveEspectro2 x S = true).card :=
    Finset.card_pos.mpr hne
  have h2 : 2 ^ S.length ≤ 2 ^ n :=
    (Nat.le_mul_of_pos_left (2 ^ S.length) hpos).trans (le_of_eq hmede)
  exact (Nat.pow_le_pow_iff_right (by norm_num)).mp h2

/-! ## O contrato final -/

/-- A direção provável do veredito: a altura zero testemunha a satisfatibilidade. (A ponte com o kernel.) -/
theorem o_veredito_verdadeiro_na_paz {n : ℕ} (φ : CNF n) (x : Fin n → Bool)
    (h : custoCNF φ x = 0) : SAT φ :=
  ⟨x, (custoCNF_zero_sse φ x).mp h⟩

/-- [DEF] A dinâmica completa: o passo (a descida pinada), o eixo da morte (a solução transversal lida do
ponto morto), a ressurreição (o ponto do outro lado) e o eco (a resposta do processo: a testemunha, ou o
silêncio — o processo nunca responde «não há luz»). -/
structure DinamicaCompleta (n : ℕ) where
  passo : CNF n → Espectro2 n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro2 n → (Fin n → Bool)
  eco : CNF n → Option (Fin n → Bool)

/-- ★★ **O CONTRATO FINAL** — os gates que faltam, nomeados.

- **G0 (a fidelidade do passo):** o passo preserva o espectro — quem serve o espectro continua servindo.
- **G1 (a ressurreição fiel):** o ressurgido serve o espectro acumulado e a equação lida na morte.
- **G2 (a leitura divide):** o eixo da morte toma os dois valores dentro do resíduo — a transversalidade
  (com `a_cadeia_que_divide_e_curta`, as mortes ficam limitadas a `n`).
- **V (o veredito fiel):** a resposta do processo é a verdade — é o conteúdo último do Clay, nomeado. -/
structure AVerdadeFinal {n : ℕ} (d : DinamicaCompleta n) : Prop where
  passoFiel : ∀ (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool),
    serveEspectro2 x S = true → serveEspectro2 (d.passo φ S x) S = true
  fiel : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 (d.ressurreicao φ S) (S ++ [(d.eixoDaMorte φ w, paridade2 w (d.eixoDaMorte φ w))])
      = true
  divide : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 1)
  /-- **V-eco (o eco é fiel):** o processo nunca responde «não há luz»; quando responde, responde com a
  testemunha — o eco é conferível. -/
  ecoFiel : ∀ (φ : CNF n) (x : Fin n → Bool), d.eco φ = some x → custoCNF φ x = 0
  /-- **V-vem (a luz conjuga o ato):** quando há luz, o eco vem — o verbo se conjuga; o contrário do eco é
  o silêncio, não a resposta falsa. -/
  ecoVem : ∀ φ : CNF n, SAT φ → ∃ x : Fin n → Bool, d.eco φ = some x

/-- ★★ **O ECO É A LUZ**: com os gates V-eco e V-vem, a semidecisão é fiel — o processo responde com eco
se e somente se há luz. O silêncio nunca é uma resposta falsa; é a ausência do ato conjugado. -/
theorem o_eco_e_a_luz {n : ℕ} (d : DinamicaCompleta n) (g : AVerdadeFinal d) (φ : CNF n) :
    (∃ x : Fin n → Bool, d.eco φ = some x) ↔ SAT φ := by
  constructor
  · intro h
    obtain ⟨x, hx⟩ := h
    exact o_veredito_verdadeiro_na_paz φ x (g.ecoFiel φ x hx)
  · intro h
    exact g.ecoVem φ h

end TGLExt.AContagemDasMortes

#print axioms TGLExt.AContagemDasMortes.a_cadeia_que_divide_mede
#print axioms TGLExt.AContagemDasMortes.a_cadeia_que_divide_e_curta
#print axioms TGLExt.AContagemDasMortes.o_veredito_verdadeiro_na_paz
#print axioms TGLExt.AContagemDasMortes.o_eco_e_a_luz
