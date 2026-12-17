import TGLExt.OResiduoEORelogio

/-!
# O triângulo aberto (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «a solução é triangular. Mas se a menor expressão
geométrica é triangular, o que acontece se ele perde um traço? Então seria um triângulo
aberto, perdendo um de seus lados, 1/3 […] é o sentido antes da geometria.» E depois: «um
nome invocando o sentido dele mesmo em autorreferência […] é o nome querendo ser ocupado
pelo zero absoluto. E é essa face que cai.»

Este módulo tipa as duas frases sobre as fórmulas da casa.

* `o_triangulo_perde_um_lado`: lida a letra de uma variável que a cláusula toca, a cláusula
  fica com ao menos um lado a menos.
* `a_face_que_cai`: se a leitura `b` da primeira letra não deixa Nome, a face `b` cai e o
  sentido da fórmula é o sentido da outra leitura. `o_zero_absoluto_sao_as_duas_faces_caidas`:
  a fórmula não tem Nome se e somente se as duas faces caem.
* `elim f`: a regra da seta. Cada cláusula que toca a primeira letra perde esse lado; os
  restos da leitura `true` são colados aos restos da leitura `false`.
* `★ a_seta_preserva_o_sentido`: para TODA fórmula, `f` tem Nome se e somente se `elim f` tem.
* `largura_da_seta`: se as cláusulas de `f` têm até `w + 1` lados, as de `elim f` têm até
  `w + 1` ou até `2·w`. `o_triangulo_aberto_se_fecha`: com dois lados, ficam dois.
  `o_triangulo_fechado_vira_quadrilatero`: com três lados, o teorema só garante quatro, e
  `o_quadrilatero_acontece` mostra que quatro acontece.
* `fecha n f`: a regra aplicada letra a letra, sem repetir cláusula; devolve o sentido e o
  relógio (cláusulas lidas mais cláusulas produzidas).
* `★ a_regra_da_seta_le_o_sentido`: para TODA fórmula nas `n` primeiras variáveis, o bit
  devolvido é `decideSAT f`.
* `★ o_relogio_do_triangulo_aberto`: se toda cláusula tem até dois lados, o relógio é no
  máximo `custo |f| + n · custo (cota n)`, com `cota n = 4n² + 2n + 1` e
  `custo m = m + m + m²`: um polinômio.
* `oito`: os oito triângulos fechados sobre três letras. `oito_nao_tem_nome`; lida a primeira
  letra, de um jeito ou de outro, toda cláusula que sobra tem exatamente dois lados
  (`em_oito_nenhuma_face_cai_sozinha`): não aparece cláusula vazia nem cláusula de um lado.

O que NÃO está aqui: cota polinomial para o triângulo fechado. A regra é correta em toda
fórmula, mas a contagem que dá o polinômio usa que a largura não cresce, e isso só está
provado para dois lados. `fecha` é um procedimento contado em cláusulas, não uma
`Turing.FinTM2`. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OTrianguloAberto

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.OSeparadorDoGrafo TGLExt.ARegraDeBooleNoPsibit TGLExt.OResiduoEORelogio

/-! ## O lado que cai -/

/-- A cláusula toca a primeira letra. -/
def tocaC (C : List (ℕ × Bool)) : Bool := C.any fun p => p.1 == 0

theorem fixaC_length : ∀ C : List (ℕ × Bool), (fixaC C).length ≤ C.length
  | [] => by
      have e : fixaC ([] : List (ℕ × Bool)) = [] := rfl
      rw [e]
  | (0, s) :: C => by
      have e : fixaC ((0, s) :: C) = fixaC C := rfl
      have ih := fixaC_length C
      rw [e, List.length_cons]
      omega
  | (k + 1, s) :: C => by
      have e : fixaC ((k + 1, s) :: C) = (k, s) :: fixaC C := rfl
      have ih := fixaC_length C
      rw [e, List.length_cons, List.length_cons]
      omega

/-- O triângulo perde um lado: lida a letra que a cláusula toca, sobra ao menos um lado a
menos. -/
theorem o_triangulo_perde_um_lado :
    ∀ C : List (ℕ × Bool), tocaC C = true → (fixaC C).length + 1 ≤ C.length
  | [], h => by simp [tocaC] at h
  | (0, s) :: C, _ => by
      have e : fixaC ((0, s) :: C) = fixaC C := rfl
      have ih := fixaC_length C
      rw [e, List.length_cons]
      omega
  | (k + 1, s) :: C, h => by
      have h' : tocaC C = true := by simpa [tocaC, List.any_cons] using h
      have e : fixaC ((k + 1, s) :: C) = (k, s) :: fixaC C := rfl
      have ih := o_triangulo_perde_um_lado C h'
      rw [e, List.length_cons, List.length_cons]
      omega

/-- A face que cai: se a leitura `b` não deixa Nome, o sentido é o da outra leitura. -/
theorem a_face_que_cai (b : Bool) (f : List (List (ℕ × Bool)))
    (h : ¬ satisfazivel (fixa b f)) : satisfazivel f ↔ satisfazivel (fixa (!b) f) := by
  have hr := sentido_se_reparte f
  cases b
  · constructor
    · intro hs
      rcases hr.mp hs with h1 | h2
      · exact h1
      · exact absurd h2 h
    · intro h1
      exact hr.mpr (Or.inl h1)
  · constructor
    · intro hs
      rcases hr.mp hs with h1 | h2
      · exact absurd h1 h
      · exact h2
    · intro h2
      exact hr.mpr (Or.inr h2)

/-- O zero absoluto são as duas faces caídas. -/
theorem o_zero_absoluto_sao_as_duas_faces_caidas (f : List (List (ℕ × Bool))) :
    ¬ satisfazivel f ↔ (¬ satisfazivel (fixa true f) ∧ ¬ satisfazivel (fixa false f)) :=
  (not_congr (sentido_se_reparte f)).trans not_or

/-! ## A regra da seta -/

theorem ver_cons (C : List (ℕ × Bool)) (f : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita (C :: f) bs =
      ((C.any fun p => (bs[p.1]? == some p.2)) && verificaNaFita f bs) := rfl

theorem bool_dist (x y z : Bool) : ((x || y) && (x || z)) = (x || (y && z)) := by
  cases x <;> cases y <;> cases z <;> rfl

theorem bool_dist2 (x y z : Bool) : ((x || z) && (y || z)) = ((x && y) || z) := by
  cases x <;> cases y <;> cases z <;> rfl

/-- As cláusulas que não tocam a primeira letra, já descidas um posto. -/
def resto : List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | [] => []
  | C :: f => if tocaC C = true then resto f else fixaC C :: resto f

/-- As cláusulas que tocam a primeira letra. -/
def toca : List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | [] => []
  | C :: f => if tocaC C = true then C :: toca f else toca f

theorem nao_toca_nao_cumpre (b : Bool) :
    ∀ C : List (ℕ × Bool), tocaC C = false →
      (C.any fun p => p.1 == 0 && p.2 == b) = false
  | [], _ => rfl
  | p :: C, h => by
      have h' : (p.1 == 0) = false ∧ tocaC C = false := by
        simpa [tocaC, List.any_cons, Bool.or_eq_false_iff] using h
      have ih := nao_toca_nao_cumpre b C h'.2
      rw [List.any_cons, ih]
      simp [h'.1]

/-- Ler a primeira letra em `f` é ler o resto e ler as cláusulas tocadas. -/
theorem parte (b : Bool) (bs : List Bool) :
    ∀ f : List (List (ℕ × Bool)),
      verificaNaFita (fixa b f) bs =
        (verificaNaFita (resto f) bs && verificaNaFita (fixa b (toca f)) bs)
  | [] => rfl
  | C :: f => by
      have ih := parte b bs f
      by_cases h0 : tocaC C = true
      · have er : resto (C :: f) = resto f := by simp only [resto, if_pos h0]
        have et : toca (C :: f) = C :: toca f := by simp only [toca, if_pos h0]
        by_cases hb : (C.any fun p => p.1 == 0 && p.2 == b) = true
        · have e1 : fixa b (C :: f) = fixa b f := by simp only [fixa, if_pos hb]
          have e2 : fixa b (C :: toca f) = fixa b (toca f) := by simp only [fixa, if_pos hb]
          rw [er, et, e1, e2]
          exact ih
        · have e1 : fixa b (C :: f) = fixaC C :: fixa b f := by simp only [fixa, if_neg hb]
          have e2 : fixa b (C :: toca f) = fixaC C :: fixa b (toca f) := by
            simp only [fixa, if_neg hb]
          rw [er, et, e1, e2, ver_cons, ver_cons, ih, Bool.and_left_comm]
      · have h0' : tocaC C = false := Bool.eq_false_iff.mpr h0
        have hb : ¬ (C.any fun p => p.1 == 0 && p.2 == b) = true := by
          rw [nao_toca_nao_cumpre b C h0']
          simp
        have er : resto (C :: f) = fixaC C :: resto f := by simp only [resto, if_neg h0]
        have et : toca (C :: f) = toca f := by simp only [toca, if_neg h0]
        have e1 : fixa b (C :: f) = fixaC C :: fixa b f := by simp only [fixa, if_neg hb]
        rw [er, et, e1, ver_cons, ver_cons, ih, Bool.and_assoc]

/-- A colagem: cada resto de `A` com cada resto de `B`. -/
def cruz (A B : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  A.flatMap fun a => B.map fun b => a ++ b

theorem ver_cola (a : List (ℕ × Bool)) (bs : List Bool) :
    ∀ B : List (List (ℕ × Bool)),
      verificaNaFita (B.map fun b => a ++ b) bs =
        ((a.any fun p => (bs[p.1]? == some p.2)) || verificaNaFita B bs)
  | [] => by simp [verificaNaFita]
  | b :: B => by
      have ih := ver_cola a bs B
      rw [List.map_cons, ver_cons, ver_cons, ih, List.any_append, bool_dist]

/-- Ler a colagem é ler um lado ou o outro. -/
theorem ver_cruz (B : List (List (ℕ × Bool))) (bs : List Bool) :
    ∀ A : List (List (ℕ × Bool)),
      verificaNaFita (cruz A B) bs = (verificaNaFita A bs || verificaNaFita B bs)
  | [] => by simp [cruz, verificaNaFita]
  | a :: A => by
      have ih := ver_cruz B bs A
      have e : cruz (a :: A) B = (B.map fun b => a ++ b) ++ cruz A B := by
        simp only [cruz, List.flatMap_cons]
      rw [e, verifica_append, ver_cola, ih, ver_cons, bool_dist2]

/-- A regra da seta sobre a primeira letra. -/
def elim (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  resto f ++ cruz (fixa true (toca f)) (fixa false (toca f))

theorem ver_elim (f : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita (elim f) bs =
      (verificaNaFita (fixa true f) bs || verificaNaFita (fixa false f) bs) := by
  unfold elim
  rw [verifica_append, ver_cruz, parte true bs f, parte false bs f, Bool.and_or_distrib_left]

/-- ★ A seta preserva o sentido, em toda fórmula. -/
theorem a_seta_preserva_o_sentido (f : List (List (ℕ × Bool))) :
    satisfazivel f ↔ satisfazivel (elim f) := by
  constructor
  · intro hs
    rcases (sentido_se_reparte f).mp hs with ⟨bs, h⟩ | ⟨bs, h⟩
    · exact ⟨bs, by rw [ver_elim, h, Bool.true_or]⟩
    · exact ⟨bs, by rw [ver_elim, h, Bool.or_true]⟩
  · rintro ⟨bs, h⟩
    rw [ver_elim] at h
    cases h1 : verificaNaFita (fixa true f) bs with
    | true => exact (sentido_se_reparte f).mpr (Or.inl ⟨bs, h1⟩)
    | false =>
        rw [h1, Bool.false_or] at h
        exact (sentido_se_reparte f).mpr (Or.inr ⟨bs, h⟩)

/-! ## A largura -/

theorem mem_toca :
    ∀ (f : List (List (ℕ × Bool))) (C : List (ℕ × Bool)), C ∈ toca f →
      C ∈ f ∧ tocaC C = true
  | [], C, h => by simp [toca] at h
  | D :: f, C, h => by
      by_cases h0 : tocaC D = true
      · have et : toca (D :: f) = D :: toca f := by simp only [toca, if_pos h0]
        rw [et] at h
        rcases List.mem_cons.mp h with h1 | h'
        · rw [h1]
          exact ⟨List.mem_cons_self, h0⟩
        · exact ⟨List.mem_cons_of_mem _ (mem_toca f C h').1, (mem_toca f C h').2⟩
      · have et : toca (D :: f) = toca f := by simp only [toca, if_neg h0]
        rw [et] at h
        exact ⟨List.mem_cons_of_mem _ (mem_toca f C h).1, (mem_toca f C h).2⟩

theorem mem_resto :
    ∀ (f : List (List (ℕ × Bool))) (D : List (ℕ × Bool)), D ∈ resto f →
      ∃ C ∈ f, D = fixaC C
  | [], D, h => by simp [resto] at h
  | E :: f, D, h => by
      by_cases h0 : tocaC E = true
      · have er : resto (E :: f) = resto f := by simp only [resto, if_pos h0]
        rw [er] at h
        obtain ⟨C, hC, hD⟩ := mem_resto f D h
        exact ⟨C, List.mem_cons_of_mem _ hC, hD⟩
      · have er : resto (E :: f) = fixaC E :: resto f := by simp only [resto, if_neg h0]
        rw [er] at h
        rcases List.mem_cons.mp h with h1 | h'
        · exact ⟨E, List.mem_cons_self, h1⟩
        · obtain ⟨C, hC, hD⟩ := mem_resto f D h'
          exact ⟨C, List.mem_cons_of_mem _ hC, hD⟩

theorem mem_fixa (b : Bool) :
    ∀ (f : List (List (ℕ × Bool))) (D : List (ℕ × Bool)), D ∈ fixa b f →
      ∃ C ∈ f, D = fixaC C
  | [], D, h => by simp [fixa] at h
  | E :: f, D, h => by
      by_cases hb : (E.any fun p => p.1 == 0 && p.2 == b) = true
      · have e1 : fixa b (E :: f) = fixa b f := by simp only [fixa, if_pos hb]
        rw [e1] at h
        obtain ⟨C, hC, hD⟩ := mem_fixa b f D h
        exact ⟨C, List.mem_cons_of_mem _ hC, hD⟩
      · have e1 : fixa b (E :: f) = fixaC E :: fixa b f := by simp only [fixa, if_neg hb]
        rw [e1] at h
        rcases List.mem_cons.mp h with h1 | h'
        · exact ⟨E, List.mem_cons_self, h1⟩
        · obtain ⟨C, hC, hD⟩ := mem_fixa b f D h'
          exact ⟨C, List.mem_cons_of_mem _ hC, hD⟩

theorem mem_cruz (A B : List (List (ℕ × Bool))) (D : List (ℕ × Bool)) (h : D ∈ cruz A B) :
    ∃ a ∈ A, ∃ b ∈ B, D = a ++ b := by
  have h' : D ∈ A.flatMap fun a => B.map fun b => a ++ b := h
  obtain ⟨a, ha, h1⟩ := List.mem_flatMap.mp h'
  obtain ⟨b, hb, h2⟩ := List.mem_map.mp h1
  exact ⟨a, ha, b, hb, h2.symm⟩

/-- A largura da seta: de até `w + 1` lados saem até `w + 1` ou até `2·w`. -/
theorem largura_da_seta (w : ℕ) (f : List (List (ℕ × Bool)))
    (h : ∀ C ∈ f, C.length ≤ w + 1) :
    ∀ D ∈ elim f, D.length ≤ w + 1 ∨ D.length ≤ 2 * w := by
  intro D hD
  have hD' : D ∈ resto f ++ cruz (fixa true (toca f)) (fixa false (toca f)) := hD
  rcases List.mem_append.mp hD' with h1 | h2
  · obtain ⟨C, hC, hDC⟩ := mem_resto f D h1
    have l1 := fixaC_length C
    have l2 := h C hC
    rw [hDC]
    left
    omega
  · obtain ⟨a, ha, b, hb, hab⟩ := mem_cruz _ _ D h2
    obtain ⟨Ca, hCa, hae⟩ := mem_fixa true (toca f) a ha
    obtain ⟨Cb, hCb, hbe⟩ := mem_fixa false (toca f) b hb
    have ta := mem_toca f Ca hCa
    have tb := mem_toca f Cb hCb
    have la := o_triangulo_perde_um_lado Ca ta.2
    have lb := o_triangulo_perde_um_lado Cb tb.2
    have ha' := h Ca ta.1
    have hb' := h Cb tb.1
    rw [hab, List.length_append, hae, hbe]
    right
    omega

/-- O triângulo aberto se fecha: de dois lados saem dois. -/
theorem o_triangulo_aberto_se_fecha (f : List (List (ℕ × Bool)))
    (h : ∀ C ∈ f, C.length ≤ 2) : ∀ D ∈ elim f, D.length ≤ 2 := by
  intro D hD
  have h' : ∀ C ∈ f, C.length ≤ 1 + 1 := fun C hC => by
    have := h C hC
    omega
  rcases largura_da_seta 1 f h' D hD with h1 | h1 <;> omega

/-- O triângulo fechado: de três lados o teorema só garante quatro. -/
theorem o_triangulo_fechado_vira_quadrilatero (f : List (List (ℕ × Bool)))
    (h : ∀ C ∈ f, C.length ≤ 3) : ∀ D ∈ elim f, D.length ≤ 4 := by
  intro D hD
  have h' : ∀ C ∈ f, C.length ≤ 2 + 1 := fun C hC => by
    have := h C hC
    omega
  rcases largura_da_seta 2 f h' D hD with h1 | h1 <;> omega

/-- E quatro acontece: dois triângulos que partilham a letra lida. -/
theorem o_quadrilatero_acontece :
    elim [[(0, true), (1, true), (2, true)], [(0, false), (3, true), (4, true)]] =
      [[(2, true), (3, true), (0, true), (1, true)]] := by
  decide

theorem lim_elim (n : ℕ) (f : List (List (ℕ × Bool)))
    (h : ∀ C ∈ f, ∀ p ∈ C, p.1 < n + 1) : ∀ D ∈ elim f, ∀ q ∈ D, q.1 < n := by
  intro D hD q hq
  have hD' : D ∈ resto f ++ cruz (fixa true (toca f)) (fixa false (toca f)) := hD
  have ht : ∀ C ∈ toca f, ∀ p ∈ C, p.1 < n + 1 := fun C hC => h C (mem_toca f C hC).1
  rcases List.mem_append.mp hD' with h1 | h2
  · obtain ⟨C, hC, hDC⟩ := mem_resto f D h1
    rw [hDC] at hq
    exact lim_fixaC n C (h C hC) q hq
  · obtain ⟨a, ha, b, hb, hab⟩ := mem_cruz _ _ D h2
    rw [hab] at hq
    rcases List.mem_append.mp hq with hqa | hqb
    · exact lim_fixa n true (toca f) ht a ha q hqa
    · exact lim_fixa n false (toca f) ht b hb q hqb

/-! ## Quantos triângulos abertos existem -/

/-- Os literais das `n` primeiras variáveis. -/
def lits (n : ℕ) : List (ℕ × Bool) :=
  ((List.range n).map fun i => (i, true)) ++ ((List.range n).map fun i => (i, false))

theorem lits_length (n : ℕ) : (lits n).length = n + n := by simp [lits]

theorem mem_lits (n : ℕ) (p : ℕ × Bool) (h : p.1 < n) : p ∈ lits n := by
  obtain ⟨i, s⟩ := p
  have hi : i < n := h
  cases s
  · exact List.mem_append_right _ (List.mem_map.mpr ⟨i, List.mem_range.mpr hi, rfl⟩)
  · exact List.mem_append_left _ (List.mem_map.mpr ⟨i, List.mem_range.mpr hi, rfl⟩)

/-- Todas as cláusulas de até dois lados sobre `n` variáveis. -/
def todas (n : ℕ) : List (List (ℕ × Bool)) :=
  [] :: (((lits n).map fun p => [p]) ++ ((lits n ×ˢ lits n).map fun pq => [pq.1, pq.2]))

/-- Quantas são: `(n + n) + (n + n)·(n + n) + 1`. -/
def cota (n : ℕ) : ℕ := (n + n) + (n + n) * (n + n) + 1

theorem cota_eq (n : ℕ) : cota n = 4 * n * n + 2 * n + 1 := by
  unfold cota
  ring

theorem todas_length (n : ℕ) : (todas n).length = cota n := by
  simp [todas, cota, List.length_product, lits_length]

theorem cota_mono (n : ℕ) : cota n ≤ cota (n + 1) := by
  have h : n + n ≤ (n + 1) + (n + 1) := by omega
  have h2 := Nat.mul_le_mul h h
  unfold cota
  omega

theorem mem_todas (n : ℕ) :
    ∀ C : List (ℕ × Bool), C.length ≤ 2 → (∀ p ∈ C, p.1 < n) → C ∈ todas n
  | [], _, _ => List.mem_cons_self
  | [p], _, h =>
      List.mem_cons_of_mem _ (List.mem_append_left _
        (List.mem_map.mpr ⟨p, mem_lits n p (h p (by simp)), rfl⟩))
  | [p, q], _, h =>
      List.mem_cons_of_mem _ (List.mem_append_right _
        (List.mem_map.mpr ⟨(p, q),
          List.mem_product.mpr ⟨mem_lits n p (h p (by simp)), mem_lits n q (h q (by simp))⟩,
          rfl⟩))
  | _ :: _ :: _ :: _, hl, _ => by
      simp only [List.length_cons] at hl
      omega

/-- Sem repetição, os triângulos abertos sobre `n` variáveis são no máximo `cota n`. -/
theorem os_triangulos_abertos_sao_poucos (n : ℕ) (f : List (List (ℕ × Bool)))
    (hnd : f.Nodup) (hw : ∀ C ∈ f, C.length ≤ 2) (hv : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    f.length ≤ cota n := by
  rw [← todas_length]
  exact (List.subperm_of_subset hnd
    (fun C hC => mem_todas n C (hw C hC) (hv C hC))).length_le

/-! ## O relógio -/

theorem resto_length : ∀ f : List (List (ℕ × Bool)), (resto f).length ≤ f.length
  | [] => Nat.le_refl _
  | C :: f => by
      have ih := resto_length f
      by_cases h0 : tocaC C = true
      · have er : resto (C :: f) = resto f := by simp only [resto, if_pos h0]
        rw [er, List.length_cons]
        omega
      · have er : resto (C :: f) = fixaC C :: resto f := by simp only [resto, if_neg h0]
        rw [er, List.length_cons, List.length_cons]
        omega

theorem toca_length : ∀ f : List (List (ℕ × Bool)), (toca f).length ≤ f.length
  | [] => Nat.le_refl _
  | C :: f => by
      have ih := toca_length f
      by_cases h0 : tocaC C = true
      · have et : toca (C :: f) = C :: toca f := by simp only [toca, if_pos h0]
        rw [et, List.length_cons, List.length_cons]
        omega
      · have et : toca (C :: f) = toca f := by simp only [toca, if_neg h0]
        rw [et, List.length_cons]
        omega

theorem fixa_length (b : Bool) : ∀ f : List (List (ℕ × Bool)), (fixa b f).length ≤ f.length
  | [] => Nat.le_refl _
  | C :: f => by
      have ih := fixa_length b f
      by_cases hb : (C.any fun p => p.1 == 0 && p.2 == b) = true
      · have e1 : fixa b (C :: f) = fixa b f := by simp only [fixa, if_pos hb]
        rw [e1, List.length_cons]
        omega
      · have e1 : fixa b (C :: f) = fixaC C :: fixa b f := by simp only [fixa, if_neg hb]
        rw [e1, List.length_cons, List.length_cons]
        omega

theorem cruz_length (B : List (List (ℕ × Bool))) :
    ∀ A : List (List (ℕ × Bool)), (cruz A B).length = A.length * B.length
  | [] => by simp [cruz]
  | a :: A => by
      have ih := cruz_length B A
      have e : cruz (a :: A) B = (B.map fun b => a ++ b) ++ cruz A B := by
        simp only [cruz, List.flatMap_cons]
      rw [e, List.length_append, List.length_map, ih, List.length_cons, Nat.succ_mul]
      omega

/-- O que a seta produz numa letra: no máximo `|f| + |f|·|f|` cláusulas. -/
theorem elim_length (f : List (List (ℕ × Bool))) :
    (elim f).length ≤ f.length + f.length * f.length := by
  have h1 := resto_length f
  have h2 := toca_length f
  have h3 := fixa_length true (toca f)
  have h4 := fixa_length false (toca f)
  have h5 := cruz_length (fixa false (toca f)) (fixa true (toca f))
  have h6 : (fixa true (toca f)).length * (fixa false (toca f)).length ≤
      f.length * f.length := Nat.mul_le_mul (by omega) (by omega)
  unfold elim
  rw [List.length_append, h5]
  omega

/-- O custo de uma letra: ler `m` cláusulas e produzir até `m + m·m`. -/
def custo (m : ℕ) : ℕ := m + (m + m * m)

theorem custo_mono (a b : ℕ) (h : a ≤ b) : custo a ≤ custo b := by
  have h2 := Nat.mul_le_mul h h
  unfold custo
  omega

/-- A regra da seta letra a letra, sem repetir cláusula: (sentido, relógio). O relógio soma,
em cada letra, as cláusulas lidas e as cláusulas produzidas. -/
def fecha : ℕ → List (List (ℕ × Bool)) → Bool × ℕ
  | 0, f => (verificaNaFita f [], f.length)
  | n + 1, f =>
      ((fecha n (elim f).dedup).1,
        (fecha n (elim f).dedup).2 + (f.length + (elim f).length))

theorem ver_mem_congr (f g : List (List (ℕ × Bool))) (bs : List Bool)
    (h : ∀ C, C ∈ f ↔ C ∈ g) : verificaNaFita f bs = verificaNaFita g bs := by
  unfold verificaNaFita
  apply Bool.eq_iff_iff.mpr
  rw [List.all_eq_true, List.all_eq_true]
  constructor
  · intro H C hC
    exact H C ((h C).mpr hC)
  · intro H C hC
    exact H C ((h C).mp hC)

theorem sat_dedup (f : List (List (ℕ × Bool))) : satisfazivel f.dedup ↔ satisfazivel f := by
  constructor
  · rintro ⟨bs, h⟩
    exact ⟨bs, by rw [← ver_mem_congr f.dedup f bs (fun C => List.mem_dedup)]; exact h⟩
  · rintro ⟨bs, h⟩
    exact ⟨bs, by rw [ver_mem_congr f.dedup f bs (fun C => List.mem_dedup)]; exact h⟩

/-- ★ A regra da seta lê o sentido, em toda fórmula. -/
theorem a_regra_da_seta_le_o_sentido :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      (fecha n f).1 = decideSAT f
  | 0, f, hlim => by
      have h := folha_le_o_sentido f hlim
      show verificaNaFita f [] = decideSAT f
      exact h
  | n + 1, f, hlim => by
      have hg : ∀ C ∈ (elim f).dedup, ∀ p ∈ C, p.1 < n :=
        fun C hC => lim_elim n f hlim C (List.mem_dedup.mp hC)
      have ih := a_regra_da_seta_le_o_sentido n (elim f).dedup hg
      have hs : satisfazivel (elim f).dedup ↔ satisfazivel f :=
        (sat_dedup (elim f)).trans (a_seta_preserva_o_sentido f).symm
      have hd : decideSAT (elim f).dedup = decideSAT f := by
        unfold decideSAT
        exact decide_eq_decide.mpr hs
      show (fecha n (elim f).dedup).1 = decideSAT f
      rw [ih, hd]

/-- ★ O relógio do triângulo aberto: se toda cláusula tem até dois lados, o relógio da regra
é no máximo `custo |f| + n · custo (cota n)`. -/
theorem o_relogio_do_triangulo_aberto :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, C.length ≤ 2) →
      (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      (fecha n f).2 ≤ custo f.length + n * custo (cota n)
  | 0, f, _, _ => by
      show f.length ≤ custo f.length + 0 * custo (cota 0)
      unfold custo
      omega
  | n + 1, f, hw, hlim => by
      have hg : ∀ C ∈ (elim f).dedup, ∀ p ∈ C, p.1 < n :=
        fun C hC => lim_elim n f hlim C (List.mem_dedup.mp hC)
      have hwg : ∀ C ∈ (elim f).dedup, C.length ≤ 2 :=
        fun C hC => o_triangulo_aberto_se_fecha f hw C (List.mem_dedup.mp hC)
      have ih := o_relogio_do_triangulo_aberto n (elim f).dedup hwg hg
      have hp := os_triangulos_abertos_sao_poucos n (elim f).dedup (List.nodup_dedup _) hwg hg
      have hc := custo_mono _ _ hp
      have hk := custo_mono _ _ (cota_mono n)
      have h1 : (n + 1) * custo (cota n) ≤ (n + 1) * custo (cota (n + 1)) :=
        Nat.mul_le_mul_left _ hk
      have h2 : (n + 1) * custo (cota n) = n * custo (cota n) + custo (cota n) :=
        Nat.succ_mul n (custo (cota n))
      have h3 := elim_length f
      have h4 : f.length + (elim f).length ≤ custo f.length := by
        unfold custo
        omega
      show (fecha n (elim f).dedup).2 + (f.length + (elim f).length) ≤
        custo f.length + (n + 1) * custo (cota (n + 1))
      omega

/-! ## O triângulo fechado -/

/-- Os oito triângulos fechados sobre três letras. -/
def oito : List (List (ℕ × Bool)) :=
  [[(0, true), (1, true), (2, true)], [(0, true), (1, true), (2, false)],
   [(0, true), (1, false), (2, true)], [(0, true), (1, false), (2, false)],
   [(0, false), (1, true), (2, true)], [(0, false), (1, true), (2, false)],
   [(0, false), (1, false), (2, true)], [(0, false), (1, false), (2, false)]]

theorem oito_nas_tres_letras : ∀ C ∈ oito, ∀ p ∈ C, p.1 < 3 := by decide

theorem oito_pela_seta : (fecha 3 oito).1 = false := by decide

/-- Os oito triângulos fechados não têm Nome. -/
theorem oito_nao_tem_nome : decideSAT oito = false := by
  rw [← a_regra_da_seta_le_o_sentido 3 oito oito_nas_tres_letras]
  exact oito_pela_seta

/-- Em `oito`, lida a primeira letra de um jeito ou de outro, toda cláusula que sobra tem
exatamente dois lados: nenhuma vazia, nenhuma de um lado só. -/
theorem em_oito_nenhuma_face_cai_sozinha :
    (∀ D ∈ fixa true oito, D.length = 2) ∧ (∀ D ∈ fixa false oito, D.length = 2) := by
  decide

end TGLExt.OTrianguloAberto
