/-!
# Obstrução dinâmica da máquina confinada ao resíduo

A relação de indistinguibilidade é igualdade depois de projetar a configuração
inteira no resíduo. A hipótese de passo é um contrato testável, não uma
propriedade automática de toda TM2. A observação pode incluir a parada.
Não importa Mathlib e não altera a v417.
-/

set_option autoImplicit false

namespace TGL.V417.Residuo

universe u v w

/-- A evolução determinística em exatamente n passos. -/
def evolui {C : Type u} (passo : C → C) : Nat → C → C
  | 0, c => c
  | n + 1, c => passo (evolui passo n c)

/-- Configurações indistinguíveis continuam indistinguíveis após um passo. -/
def Confina {C : Type u} {R : Type v} (residuo : C → R) (passo : C → C) : Prop :=
  ∀ x y, residuo x = residuo y → residuo (passo x) = residuo (passo y)

/-- Uma dinâmica definida no próprio resíduo satisfaz o contrato. -/
theorem confina_de_passo_quotiente {C : Type u} {R : Type v}
    (r : C → R) (T : C → C) (U : R → R)
    (h : ∀ c, r (T c) = U (r c)) : Confina r T := by
  intro x y heq
  rw [h x, h y, heq]

/-- A igualdade do resíduo persiste por qualquer orçamento finito. -/
theorem igualdade_persiste {C : Type u} {R : Type v}
    (r : C → R) (T : C → C) (hT : Confina r T)
    {x y : C} (h : r x = r y) (n : Nat) :
    r (evolui T n x) = r (evolui T n y) := by
  induction n with
  | zero => exact h
  | succ n ih => exact hT _ _ ih

/-- Toda leitura que vê somente o resíduo produz traços iguais. -/
theorem tracos_iguais {C : Type u} {R : Type v} {O : Type w}
    (r : C → R) (T : C → C) (hT : Confina r T) (le : R → O)
    {x y : C} (h : r x = r y) :
    (fun n => le (r (evolui T n x))) = (fun n => le (r (evolui T n y))) := by
  funext n
  exact congrArg le (igualdade_persiste r T hT h n)

/-- Nem o instante de emissão nem o bit se separam nesse modelo.
    'some' é emissão; 'none' é ausência de emissão. -/
theorem nao_emite_bits_opostos {C : Type u} {R : Type v}
    (r : C → R) (T : C → C) (hT : Confina r T)
    (le : R → Option Bool) {x y : C} (h : r x = r y) :
    ¬ ∃ i j : Nat,
      (∀ k : Nat, i ≤ k → le (r (evolui T k x)) = some false) ∧
      (∀ k : Nat, j ≤ k → le (r (evolui T k y)) = some true) := by
  intro hc
  obtain ⟨i, j, hi, hj⟩ := hc
  have htr := congrArg (fun f : Nat → Option Bool => f (max i j))
    (tracos_iguais r T hT le h)
  change le (r (evolui T (max i j) x)) = le (r (evolui T (max i j) y)) at htr
  rw [hi _ (Nat.le_max_left _ _), hj _ (Nat.le_max_right _ _)] at htr
  cases htr

/-- Se dois resíduos inicialmente iguais terminam diferentes, houve uma
    transição que separou a mesma classe. A prova não presume confinamento. -/
theorem transicao_separante {C : Type u} {R : Type v}
    (r : C → R) (T : C → C) {x y : C} (h : r x = r y) (n : Nat)
    (hn : r (evolui T n x) ≠ r (evolui T n y)) :
    ∃ k : Nat, k < n ∧ r (evolui T k x) = r (evolui T k y) ∧
      r (evolui T (k + 1) x) ≠ r (evolui T (k + 1) y) := by
  induction n with
  | zero => exact False.elim (hn h)
  | succ n ih =>
    by_cases hprev : r (evolui T n x) = r (evolui T n y)
    · exact ⟨n, Nat.lt_succ_self n, hprev, hn⟩
    · obtain ⟨k, hk, heq, hne⟩ := ih hprev
      exact ⟨k, Nat.lt_trans hk (Nat.lt_succ_self n), heq, hne⟩

/-- Controle negativo: resumir por fst não confina uma máquina com acesso ao
    segundo bit. A troca projeta o bit escondido no campo que pode ser lido. -/
theorem segunda_componente_pode_separar :
    ¬ Confina (fun p : Bool × Bool => p.1) (fun p => (p.2, p.1)) := by
  intro h
  have e : false = true := h (false, false) (false, true) rfl
  cases e

#print axioms confina_de_passo_quotiente
#print axioms igualdade_persiste
#print axioms tracos_iguais
#print axioms nao_emite_bits_opostos
#print axioms transicao_separante
#print axioms segunda_componente_pode_separar

end TGL.V417.Residuo
