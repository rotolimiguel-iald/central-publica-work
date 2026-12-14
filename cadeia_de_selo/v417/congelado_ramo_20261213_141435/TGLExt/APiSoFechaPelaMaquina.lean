import TGLExt.PiIndexBoundFinTM2

/-!
# A Π só fecha pela máquina — por que a cota não pode ser dita sem a FinTM2

`TGLExt.PiIndexBoundFinTM2` (operador, 10/12/2026) declara o alvo da v417. Este módulo
registra, com termo, o alcance exato das duas definições dele:

* `a_cota_declarada_e_trivial`: `PiUniformPolyBound`, como está escrita, é verdadeira
  para toda fórmula com as cotas `0` e `0`. Ela pede números abaixo de `L^3` e `L^4`,
  e não liga esses números ao índice nem aos passos da Π. Prová-la não fecha nada.
* `a_cota_sem_maquina_e_gratuita`: o mesmo vale para QUALQUER enunciado de cota que
  fale de um «produtor» dado só pela sua saída e por um contador de passos, sem
  modelo de máquina: o produtor que devolve `decideSAT` e declara zero passos o
  satisfaz. Um contador declarado não é um custo pago.
* `o_alvo_e_a_maquina`: o único enunciado não vazio do fecho, no vocabulário da casa,
  é o que já existe: `AFronteira`, isto é, a `FinTM2` com relógio polinomial
  (`TM2ExactConstructor.exactTM2Witness`).

Nada aqui habita `AFronteira` nem prova que ela é inabitável.
-/

set_option autoImplicit false

namespace TGLExt.APiSoFechaPelaMaquina

open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- A cota declarada em `PiIndexBoundFinTM2` é satisfeita por `0` e `0`: não menciona a Π. -/
theorem a_cota_declarada_e_trivial : TGLExt.PiIndexBoundFinTM2.PiUniformPolyBound := by
  intro φf
  exact ⟨0, 0, Nat.zero_le _, Nat.zero_le _⟩

/-- Um produtor descrito só pela saída e por um contador de passos, sem máquina. -/
structure ProdutorMedido where
  saida : List (List (ℕ × Bool)) → Bool
  passos : List (List (ℕ × Bool)) → ℕ

/-- «Correto e com passos abaixo de um polinômio», dito sem modelo de máquina. -/
def CotaSemMaquina (P : ProdutorMedido) : Prop :=
  (∀ φf, P.saida φf = decideSAT φf) ∧
  ∃ time : Polynomial ℕ, ∀ φf, P.passos φf ≤ time.eval (codificaSoFormula φf).length

/-- Sem máquina, a cota é gratuita: basta declarar zero passos. -/
theorem a_cota_sem_maquina_e_gratuita : ∃ P : ProdutorMedido, CotaSemMaquina P :=
  ⟨⟨decideSAT, fun _ => 0⟩, fun _ => rfl, 0, fun _ => Nat.zero_le _⟩

/-- O alvo não vazio é a própria fronteira: a máquina com relógio polinomial. -/
theorem o_alvo_e_a_maquina :
    AFronteira ↔
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :=
  Iff.rfl

end TGLExt.APiSoFechaPelaMaquina
