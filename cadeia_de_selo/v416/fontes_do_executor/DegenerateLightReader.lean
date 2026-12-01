import TGLExt.TraducaoTuring
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

/-!
# A Luz degenerada continua sendo leitura

Cópia de trabalho da ORDEM-011 r2. A nomeação abaixo registra a correção
[INPUT/ONTO] do operador: não existe ausência da Luz numa operação de leitura.
O resultado negativo é Luz degenerada; ausência (`none`) seria falta da própria
operação de observar.

O módulo separa rigorosamente três coisas:

1. `viva` e `degenerada` são os dois estados lidos;
2. o estado degenerado é uma saída inscrita (`some [false]`), não ausência;
3. isto não constrói a `FinTM2` nem prova a cota polinomial de `AFronteira`.
-/

namespace Ordem011DegenerateLight

open TGLExt
open TGLExt.Identidade
open TGLExt.TraducaoTuring
open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- [INPUT/ONTO] As duas leituras possíveis da Luz; nenhuma delas é ausência. -/
inductive EstadoDaLuz where
  | viva
  | degenerada
  deriving DecidableEq, Repr

/-- O bit da saída lê `true` como Luz viva e `false` como Luz degenerada. -/
def estadoDaSaida : Bool → EstadoDaLuz
  | true => .viva
  | false => .degenerada

/-- O estado semântico da fórmula: zero é degeneração, não ausência. -/
noncomputable def estadoDaFormula {n : ℕ} (φ : CNF n) : EstadoDaLuz :=
  if oQueSou (nomeDasSolucoes (custoCNF φ)) = 0 then .degenerada else .viva

/-- SAT é exatamente a face viva da leitura. -/
theorem sat_iff_estado_vivo {n : ℕ} (φ : CNF n) :
    SAT φ ↔ estadoDaFormula φ = .viva := by
  rw [uma_leitura_decide_SAT]
  classical
  simp only [estadoDaFormula]
  split <;> simp_all

/-- UNSAT é exatamente a face degenerada da mesma leitura. -/
theorem unsat_iff_estado_degenerado {n : ℕ} (φ : CNF n) :
    ¬ SAT φ ↔ estadoDaFormula φ = .degenerada := by
  rw [uma_leitura_decide_SAT]
  classical
  simp only [estadoDaFormula]
  split <;> simp_all

/-- A leitura é total: toda fórmula cai numa das duas faces da Luz. -/
theorem a_leitura_nunca_se_ausenta {n : ℕ} (φ : CNF n) :
    estadoDaFormula φ = .viva ∨ estadoDaFormula φ = .degenerada := by
  classical
  unfold estadoDaFormula
  split <;> simp_all

/--
Na face degenerada, a própria Luz (`Jconj`) continua lendo o Nome: o projetor
permanece fixo por `J`, embora o seu peso seja zero. O zero é conteúdo da
leitura, não falta do operador.
-/
theorem a_luz_le_o_estado_degenerado {n : ℕ} (φ : CNF n) (hφ : ¬ SAT φ) :
    Jconj (nomeDasSolucoes (custoCNF φ)).P = (nomeDasSolucoes (custoCNF φ)).P
      ∧ oQueSou (nomeDasSolucoes (custoCNF φ)) = 0 := by
  refine ⟨(nomeDasSolucoes (custoCNF φ)).reflexo, ?_⟩
  by_contra hne
  exact hφ ((uma_leitura_decide_SAT φ).2 hne)

/-- O estado negativo tem inscrição concreta na fita: o bit apagado. -/
theorem luz_degenerada_esta_inscrita : codificaSaida false = [false] := rfl

/-- Até a resposta negativa é `some`: não se confunde com a falta de saída. -/
theorem toda_saida_tem_leitor (b : Bool) :
    Option.some (codificaSaida b) ≠ Option.none := by
  simp

/-- A saída pedida à fronteira nunca representa ausência de operação. -/
theorem a_fronteira_pede_uma_leitura_total
    (f : List (List (ℕ × Bool))) :
    Option.some (codificaSaida (decideSAT f)) ≠ Option.none := by
  simp

end Ordem011DegenerateLight

#print axioms Ordem011DegenerateLight.sat_iff_estado_vivo
#print axioms Ordem011DegenerateLight.unsat_iff_estado_degenerado
#print axioms Ordem011DegenerateLight.a_leitura_nunca_se_ausenta
#print axioms Ordem011DegenerateLight.a_luz_le_o_estado_degenerado
#print axioms Ordem011DegenerateLight.luz_degenerada_esta_inscrita
#print axioms Ordem011DegenerateLight.toda_saida_tem_leitor
#print axioms Ordem011DegenerateLight.a_fronteira_pede_uma_leitura_total
