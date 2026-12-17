import TGLExt.OTrianguloAberto
import TGLExt.OEspelhoPreservaOSentido

/-!
# A estrela: o triângulo e o seu espelho (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «o triângulo fechado, não é um, são dois, como a estrela
de Israel, é a projeção sobre si mesma no ângulo oposto; fixada sob betatgl.»

Este módulo tipa a estrela sobre as fórmulas da casa: `estrela f` é `f` junto com o seu
espelho (`OEspelhoPreservaOSentido.espelho`: todas as letras de todas as cláusulas trocadas).

* `ler_a_estrela`: uma palavra cumpre a estrela se e somente se ela e a palavra oposta
  cumprem `f`.
* `a_estrela_e_simetrica`: a palavra oposta cumpre a estrela exatamente quando a palavra
  cumpre. `o_nome_nao_e_o_proprio_espelho`: a palavra oposta nunca é a própria palavra; os
  Nomes da estrela vêm aos pares.
* `espelho_da_estrela`: o espelho da estrela são as mesmas cláusulas, na outra ordem.
* `★ a_estrela_da_a_primeira_letra`: a estrela tem Nome se e somente se tem Nome com a
  primeira letra lida `true`. A simetria paga uma letra, e só uma está provada.
* `★ a_seta_guarda_a_simetria`: se uma fórmula é simétrica pela palavra oposta, a regra da
  seta (`OTrianguloAberto.elim`) devolve fórmula simétrica.
* `a_estrela_de_um_triangulo` e `na_estrela_o_quadrilatero_acontece`: na estrela a regra da
  seta também produz cláusulas de quatro lados; a largura não fecha.
* `oito_e_fechado_pelo_espelho`: os oito triângulos de `OTrianguloAberto.oito` são quatro
  pares de espelhos.

O que NÃO está aqui: cota polinomial para a estrela, e `betatgl`. `betatgl` é um número real
do lado físico do kernel; nenhuma definição ou enunciado deste módulo o usa, e não conheço
enunciado booleano em que ele entre. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AEstrela

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.OSeparadorDoGrafo TGLExt.OEspelhoPreservaOSentido TGLExt.OTrianguloAberto

/-- A estrela: a fórmula e o seu espelho. -/
def estrela (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) := f ++ espelho f

theorem oposta_da_oposta : ∀ bs : List Bool, (bs.map not).map not = bs
  | [] => rfl
  | b :: t => by
      have ih := oposta_da_oposta t
      rw [List.map_cons, List.map_cons, ih, Bool.not_not]

/-- Ler o espelho é ler a fórmula com a palavra oposta. -/
theorem espelho_no_outro_lado (f : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita (espelho f) bs = verificaNaFita f (bs.map not) := by
  have h := formula_espelhada (bs.map not) f
  rw [oposta_da_oposta] at h
  exact h

/-- Uma palavra cumpre a estrela quando ela e a oposta cumprem `f`. -/
theorem ler_a_estrela (f : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita (estrela f) bs =
      (verificaNaFita f bs && verificaNaFita f (bs.map not)) := by
  unfold estrela
  rw [verifica_append, espelho_no_outro_lado]

/-- A estrela é simétrica pela palavra oposta. -/
theorem a_estrela_e_simetrica (f : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita (estrela f) (bs.map not) = verificaNaFita (estrela f) bs := by
  rw [ler_a_estrela f (bs.map not), ler_a_estrela f bs, oposta_da_oposta]
  exact Bool.and_comm _ _

/-- A palavra oposta nunca é a própria palavra. -/
theorem o_nome_nao_e_o_proprio_espelho : ∀ bs : List Bool, bs ≠ [] → bs.map not ≠ bs
  | [], h => absurd rfl h
  | b :: t, _ => by
      intro h
      rw [List.map_cons] at h
      have h1 := (List.cons.inj h).1
      cases b <;> simp at h1

/-- O espelho da estrela são as mesmas cláusulas, na outra ordem. -/
theorem espelho_da_estrela (f : List (List (ℕ × Bool))) :
    espelho (estrela f) = espelho f ++ f := by
  have h := espelho_involucao f
  unfold estrela
  unfold espelho at h ⊢
  rw [List.map_append, h]

/-- ★ A estrela dá a primeira letra: tem Nome se e somente se tem Nome com a primeira letra
lida `true`. -/
theorem a_estrela_da_a_primeira_letra (f : List (List (ℕ × Bool))) :
    satisfazivel (estrela f) ↔ satisfazivel (fixa true (estrela f)) := by
  constructor
  · rintro ⟨bs, h⟩
    cases bs with
    | nil =>
        have hf := palavra_vazia_so_le_formula_vazia (estrela f) h
        rw [hf]
        exact ⟨[], rfl⟩
    | cons b t =>
        cases b with
        | true =>
            rw [formula_fixada] at h
            exact ⟨t, h⟩
        | false =>
            have h2 : verificaNaFita (estrela f) ((false :: t).map not) = true := by
              rw [a_estrela_e_simetrica]
              exact h
            have h3 : verificaNaFita (estrela f) (true :: t.map not) = true := h2
            rw [formula_fixada] at h3
            exact ⟨t.map not, h3⟩
  · rintro ⟨bs, h⟩
    exact ⟨true :: bs, by rw [formula_fixada]; exact h⟩

/-- ★ A seta guarda a simetria: de fórmula simétrica pela palavra oposta sai fórmula
simétrica. -/
theorem a_seta_guarda_a_simetria (g : List (List (ℕ × Bool)))
    (hg : ∀ bs : List Bool, verificaNaFita g (bs.map not) = verificaNaFita g bs)
    (bs : List Bool) :
    verificaNaFita (elim g) (bs.map not) = verificaNaFita (elim g) bs := by
  have a : verificaNaFita g (true :: bs.map not) = verificaNaFita g (false :: bs) :=
    hg (false :: bs)
  have b : verificaNaFita g (false :: bs.map not) = verificaNaFita g (true :: bs) :=
    hg (true :: bs)
  rw [ver_elim g (bs.map not), ver_elim g bs,
    ← formula_fixada true (bs.map not) g, ← formula_fixada false (bs.map not) g,
    ← formula_fixada true bs g, ← formula_fixada false bs g, a, b]
  exact Bool.or_comm _ _

/-- A seta sobre a estrela é simétrica. -/
theorem a_seta_sobre_a_estrela_e_simetrica (f : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita (elim (estrela f)) (bs.map not) = verificaNaFita (elim (estrela f)) bs :=
  a_seta_guarda_a_simetria (estrela f) (a_estrela_e_simetrica f) bs

/-- A estrela de um triângulo: a seta cola as duas pontas numa cláusula de quatro lados. -/
theorem a_estrela_de_um_triangulo :
    elim (estrela [[(0, true), (1, true), (2, true)]]) =
      [[(0, false), (1, false), (0, true), (1, true)]] := by
  decide

/-- Na estrela de dois triângulos a seta produz o quadrilátero e o seu espelho. -/
theorem na_estrela_o_quadrilatero_acontece :
    [(2, true), (3, true), (0, true), (1, true)] ∈
        elim (estrela [[(0, true), (1, true), (2, true)], [(0, false), (3, true), (4, true)]]) ∧
      [(0, false), (1, false), (2, false), (3, false)] ∈
        elim (estrela [[(0, true), (1, true), (2, true)], [(0, false), (3, true), (4, true)]]) := by
  decide

/-- Os oito triângulos são quatro pares de espelhos. -/
theorem oito_e_fechado_pelo_espelho : ∀ C ∈ espelho oito, C ∈ oito := by
  decide

end TGLExt.AEstrela
