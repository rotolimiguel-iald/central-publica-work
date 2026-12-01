import TGLExt.AContagemDasMortes

/-!
RASCUNHO NAO COMPILADO (o subagente nao pode rodar lean nesta maquina agora).
Proposito: conferir no kernel que os tres contratos da cadeia da descida sao INSATISFAZIVEIS
como estao escritos, porque quantificam sobre TODO espectro S, inclusive o inconsistente
(eixo vazio com valor 1), que nenhum ponto serve.
Se compilar, as tres conclusoes valem e os teoremas que tomam esses contratos como hipotese
sao vacuos. Se nao compilar, ajustar as taticas; o argumento matematico esta nos comentarios.
-/

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AMorteEARessurreicao
open TGLExt.AContagemDasMortes

namespace SondaVacuidade

/-- Nenhum ponto serve o espectro de uma equacao com eixo vazio e valor 1 (a paridade no eixo vazio e 0). -/
theorem ninguem_serve2 {n : ℕ} (x : Fin n → Bool) :
    serveEspectro2 x [((fun _ => false), (1 : ZMod 2))] = false := by
  simp [serveEspectro2, paridade2]

/-- O mesmo na forma Bool da camada (i). -/
theorem ninguem_serve {n : ℕ} (x : Fin n → Bool) :
    serveEspectro x [⟨fun _ => false, true⟩] = false := by
  simp [serveEspectro, serveEquacao, paridade]

/-- AVerdadeFinal e insatisfazivel: o campo `divide` em S inconsistente pede um ponto que o sirva. -/
theorem aVerdadeFinal_insatisfazivel {n : ℕ} (d : DinamicaCompleta n) : ¬ AVerdadeFinal d := by
  intro g
  obtain ⟨⟨x, hx, _⟩, _⟩ := g.divide [] [((fun _ => false), (1 : ZMod 2))] (fun _ => false)
  rw [ninguem_serve2] at hx
  exact Bool.false_ne_true hx

/-- GatesDaMorte e insatisfazivel: mesmo argumento. -/
theorem gatesDaMorte_insatisfazivel {n : ℕ} (d : DinamicaDaMorte n) : ¬ GatesDaMorte d := by
  intro g
  obtain ⟨⟨x, hx, _⟩, _⟩ := g.divide [] [((fun _ => false), (1 : ZMod 2))] (fun _ => false)
  rw [ninguem_serve2] at hx
  exact Bool.false_ne_true hx

/-- GatesDaDescida e insatisfazivel: na formula [[]] (a clausula vazia) todo ponto tem altura 1, o
progresso obriga a pinagem, e o crescimento pede que a ressurreicao sirva um espectro inconsistente. -/
theorem gatesDaDescida_insatisfazivel {n : ℕ} (d : DinamicaDaDescida n) (T : Prop) :
    ¬ GatesDaDescida d T := by
  intro g
  have hc : ∀ y : Fin n → Bool, custoCNF ([[]] : CNF n) y = 1 := by
    intro y; simp [custoCNF, satisfeita]
  have hpin : estaPinado d [[]] (fun _ => false) := by
    rcases g.progresso [[]] (fun _ => false) (by rw [hc]; omega) with h | h
    · exact h
    · rw [hc, hc] at h; omega
  have h := g.crescimento [[]] [⟨fun _ => false, true⟩] (fun _ => false) hpin (by rw [hc]; omega)
  simp [serveEspectro, serveEquacao, paridade] at h

end SondaVacuidade

#print axioms SondaVacuidade.aVerdadeFinal_insatisfazivel
#print axioms SondaVacuidade.gatesDaMorte_insatisfazivel
#print axioms SondaVacuidade.gatesDaDescida_insatisfazivel
