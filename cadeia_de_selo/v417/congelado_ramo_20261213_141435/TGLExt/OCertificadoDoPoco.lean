import TGLExt.AFronteiraNaLinguaClassica

/-!
# O certificado do poço — a contagem que mata a fórmula dos pombos

A bancada `J_certificado_poco` (operador, 10/12/2026) recusa ou certifica uma fórmula pela
forma do seu contorno: `p` blocos positivos disjuntos e `b` componentes negativas em que
dois Nomes da mesma componente nunca valem juntos. Se `b < p`, a fórmula morre.

Este módulo tipa a correção desse certificado:

* `o_poco_mata`: a contagem pura. Cada bloco pede um Nome verdadeiro, os blocos são
  disjuntos, e cada componente admite no máximo um Nome verdadeiro. Com `b < p` não há
  atribuição.
* `o_poco_mata_a_formula`: o mesmo sobre a `CNF` da casa. Se a fórmula contém os `p`
  blocos positivos e, para cada par de Nomes distintos da mesma componente, a cláusula
  binária negativa, então `¬ SAT φ`.

Alcance: é a correção do certificado para as fórmulas que TÊM essa forma (a família dos
pombos, com os Nomes em qualquer ordem). Não diz que toda fórmula insatisfazível tem um
certificado curto, não constrói máquina e não toca `AFronteira`.
-/

namespace TGLExt.OCertificadoDoPoco

open TGLExt.TraducaoTuring

/-- A contagem do poço: `p` blocos disjuntos que pedem um verdadeiro cada, `b` componentes
    que admitem no máximo um verdadeiro cada, e `b < p`: não há atribuição. -/
theorem o_poco_mata {V : Type*} {p b : ℕ} (x : V → Bool) (bloco : Fin p → Set V)
    (comp : V → Fin b)
    (hpos : ∀ i, ∃ v, v ∈ bloco i ∧ x v = true)
    (hdisj : ∀ i j v, v ∈ bloco i → v ∈ bloco j → i = j)
    (hneg : ∀ u v, comp u = comp v → x u = true → x v = true → u = v)
    (h : b < p) : False := by
  choose f hf using hpos
  have hinj : Function.Injective (fun i => comp (f i)) := by
    intro i j hij
    have e : f i = f j := hneg (f i) (f j) hij (hf i).2 (hf j).2
    have hm : f i ∈ bloco j := by rw [e]; exact (hf j).1
    exact hdisj i j (f i) (hf i).1 hm
  have hc := Fintype.card_le_of_injective _ hinj
  simp only [Fintype.card_fin] at hc
  omega

/-- O certificado do poço sobre a `CNF` da casa: blocos positivos disjuntos presentes na
    fórmula, cláusulas binárias negativas entre Nomes distintos da mesma componente, e
    menos componentes do que blocos. A fórmula não é satisfazível. -/
theorem o_poco_mata_a_formula {n p b : ℕ} (φ : CNF n) (bloco : Fin p → Clausula n)
    (comp : Fin n → Fin b)
    (hmem : ∀ i, bloco i ∈ φ)
    (hpositivo : ∀ i, ∀ l ∈ bloco i, l.pos = true)
    (hdisj : ∀ i j, ∀ l ∈ bloco i, ∀ l' ∈ bloco j, l.var = l'.var → i = j)
    (hneg : ∀ u v : Fin n, u ≠ v → comp u = comp v →
        ([⟨u, false⟩, ⟨v, false⟩] : Clausula n) ∈ φ)
    (h : b < p) : ¬ SAT φ := by
  rintro ⟨x, hx⟩
  refine o_poco_mata x (fun i => {v | ∃ l ∈ bloco i, l.var = v}) comp ?_ ?_ ?_ h
  · intro i
    have hs := hx (bloco i) (hmem i)
    unfold satisfeita at hs
    rw [List.any_eq_true] at hs
    obtain ⟨l, hl, hv⟩ := hs
    refine ⟨l.var, ⟨l, hl, rfl⟩, ?_⟩
    have hp := hpositivo i l hl
    unfold Literal.vale at hv
    rw [hp] at hv
    simpa using hv
  · rintro i j v ⟨l, hl, rfl⟩ ⟨l', hl', e⟩
    exact hdisj i j l hl l' hl' e.symm
  · intro u v huv hu hv
    by_contra hne
    have hs := hx _ (hneg u v hne huv)
    simp [satisfeita, Literal.vale, hu, hv] at hs

end TGLExt.OCertificadoDoPoco
