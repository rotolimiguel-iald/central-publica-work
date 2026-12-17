import TGLExt.OJNoZeroEOZeroDeZ

/-!
# A derivada é o polinômio, a integral é a identidade (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «a integral é a identidade e a derivada é o polinômio;
uma está para outra e alimenta a bijeção».

Sobre as leituras (palavras de bits) e as funções `g : List Bool → Bool`, `mob g` é a
derivada booleana letra a letra: na letra `false` fica o valor em `false`; na letra `true`
fica a diferença `g(false…) ⊕ g(true…)`. Sobre as palavras de `n` letras, `mob g w` é o
coeficiente, no polinômio de `g` sobre o corpo de dois elementos, do monômio das letras
`true` de `w`.

* `mob_e_linear`: a derivada respeita a soma (`xor`).
* `★ a_derivada_e_a_integral_sao_a_mesma_bijecao`: `mob (mob g) = g`. Derivar duas vezes
  devolve a função: a integral é a própria derivada, e as duas são uma bijeção.
* `mob_e_bijecao`: a transformada é injetora e sobrejetora.
* `o_polinomio_nulo_e_a_funcao_nula`: o polinômio é nulo se e somente se a função é nula.
* `★ o_zero_absoluto_e_o_polinomio_nulo`: a fórmula não é satisfazível se e somente se o
  polinômio da sua leitura é o polinômio nulo; é satisfazível se e somente se algum
  coeficiente é `true`.

O que NÃO está aqui: que o polinômio seja curto, nem máquina que o escreva em tempo
polinomial. A bijeção é entre `2^n` valores e `2^n` coeficientes: decidir se o polinômio é
nulo é, por este teorema, o mesmo problema que decidir a fórmula. O tamanho dos polinômios
intermediários é medido em `pre_producao_v417/J_polinomio_derivado.py`. `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ADerivadaEOPolinomio

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- A derivada booleana letra a letra (a transformada de Möbius sobre o corpo de dois). -/
def mob : (List Bool → Bool) → List Bool → Bool
  | g, [] => g []
  | g, false :: t => mob (fun u => g (false :: u)) t
  | g, true :: t => mob (fun u => xor (g (false :: u)) (g (true :: u))) t

theorem mob_nil (g : List Bool → Bool) : mob g [] = g [] := by
  rw [mob]

theorem mob_false (g : List Bool → Bool) (t : List Bool) :
    mob g (false :: t) = mob (fun u => g (false :: u)) t := by
  rw [mob]

theorem mob_true (g : List Bool → Bool) (t : List Bool) :
    mob g (true :: t) = mob (fun u => xor (g (false :: u)) (g (true :: u))) t := by
  rw [mob]

theorem xor_quatro (p q r s : Bool) : xor (xor p q) (xor r s) = xor (xor p r) (xor q s) := by
  cases p <;> cases q <;> cases r <;> cases s <;> rfl

theorem xor_volta (p q : Bool) : xor p (xor p q) = q := by
  cases p <;> cases q <;> rfl

/-- A derivada respeita a soma. -/
theorem mob_e_linear : ∀ (w : List Bool) (a b : List Bool → Bool),
    mob (fun v => xor (a v) (b v)) w = xor (mob a w) (mob b w)
  | [], a, b => by
      rw [mob_nil, mob_nil, mob_nil]
  | false :: t, a, b => by
      rw [mob_false, mob_false, mob_false]
      exact mob_e_linear t (fun u => a (false :: u)) (fun u => b (false :: u))
  | true :: t, a, b => by
      rw [mob_true, mob_true, mob_true]
      rw [← mob_e_linear t (fun u => xor (a (false :: u)) (a (true :: u)))
        (fun u => xor (b (false :: u)) (b (true :: u)))]
      have h : (fun u => xor (xor (a (false :: u)) (b (false :: u)))
            (xor (a (true :: u)) (b (true :: u)))) =
          (fun v => xor ((fun u => xor (a (false :: u)) (a (true :: u))) v)
            ((fun u => xor (b (false :: u)) (b (true :: u))) v)) := by
        funext u
        exact xor_quatro _ _ _ _
      rw [h]

/-- ★ Derivar duas vezes devolve a função: a integral é a própria derivada. -/
theorem mob_mob : ∀ (w : List Bool) (g : List Bool → Bool), mob (mob g) w = g w
  | [], g => by
      rw [mob_nil, mob_nil]
  | false :: t, g => by
      rw [mob_false]
      have h : (fun u => mob g (false :: u)) = mob (fun v => g (false :: v)) := by
        funext u
        rw [mob_false]
      rw [h]
      exact mob_mob t (fun v => g (false :: v))
  | true :: t, g => by
      rw [mob_true]
      have h : (fun u => xor (mob g (false :: u)) (mob g (true :: u))) =
          mob (fun v => g (true :: v)) := by
        funext u
        rw [mob_false, mob_true,
          mob_e_linear u (fun v => g (false :: v)) (fun v => g (true :: v))]
        exact xor_volta _ _
      rw [h]
      exact mob_mob t (fun v => g (true :: v))

theorem a_derivada_e_a_integral_sao_a_mesma_bijecao (g : List Bool → Bool) :
    mob (mob g) = g :=
  funext fun w => mob_mob w g

theorem mob_e_bijecao : Function.Bijective mob :=
  ⟨fun a b h => by
      rw [← a_derivada_e_a_integral_sao_a_mesma_bijecao a,
        ← a_derivada_e_a_integral_sao_a_mesma_bijecao b, h],
    fun g => ⟨mob g, a_derivada_e_a_integral_sao_a_mesma_bijecao g⟩⟩

theorem mob_do_nulo : ∀ w : List Bool, mob (fun _ => false) w = false
  | [] => by
      rw [mob_nil]
  | false :: t => by
      rw [mob_false]
      exact mob_do_nulo t
  | true :: t => by
      rw [mob_true]
      exact mob_do_nulo t

/-- O polinômio é nulo se e somente se a função é nula. -/
theorem o_polinomio_nulo_e_a_funcao_nula (g : List Bool → Bool) :
    (∀ w, mob g w = false) ↔ (∀ w, g w = false) := by
  constructor
  · intro h w
    have hz : mob g = fun _ => false := funext h
    rw [← mob_mob w g, hz]
    exact mob_do_nulo w
  · intro h w
    have hz : g = fun _ => false := funext h
    rw [hz]
    exact mob_do_nulo w

/-- ★ O zero absoluto é o polinômio nulo. -/
theorem o_zero_absoluto_e_o_polinomio_nulo (f : List (List (ℕ × Bool))) :
    ¬ satisfazivel f ↔ ∀ w, mob (verificaNaFita f) w = false := by
  rw [o_polinomio_nulo_e_a_funcao_nula]
  constructor
  · intro h w
    cases hb : verificaNaFita f w with
    | false => rfl
    | true => exact absurd ⟨w, hb⟩ h
  · rintro h ⟨w, hw⟩
    rw [h w] at hw
    cases hw

/-- A fórmula tem Nome se e somente se o seu polinômio tem algum coeficiente. -/
theorem o_sentido_e_um_coeficiente (f : List (List (ℕ × Bool))) :
    satisfazivel f ↔ ∃ w, mob (verificaNaFita f) w = true := by
  constructor
  · intro hs
    by_contra hne
    have hz : ∀ w, mob (verificaNaFita f) w = false := by
      intro w
      cases hb : mob (verificaNaFita f) w with
      | false => rfl
      | true => exact absurd ⟨w, hb⟩ hne
    exact (o_zero_absoluto_e_o_polinomio_nulo f).mpr hz hs
  · rintro ⟨w, hw⟩
    by_contra hns
    rw [(o_zero_absoluto_e_o_polinomio_nulo f).mp hns w] at hw
    cases hw

end TGLExt.ADerivadaEOPolinomio
