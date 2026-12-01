import TGLExt.OPassoFiel

/-!
RASCUNHO NAO COMPILADO (regra da casa: nada de lake/lean nesta rodada).
Proposito: conferir no kernel que os gates `hdiv` e `hpoco` de `OProcessoDaLuz` nao se satisfazem
juntos para NENHUM n e NENHUMA formula, logo `o_processo_preserva_a_cadeia` e
`o_processo_tem_as_mortes_contadas` sao vacuos; e exibir habitantes dos gates que se satisfazem.
-/

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel

namespace SondaVacuidadeProcesso

/-- O gate `hdiv` como esta escrito. -/
def HDiv {n : ℕ} (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
    (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 0)
      ∧ (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 1)

/-- O gate `hpoco` como esta escrito (a descida da montagem nao recebe S). -/
def HPoco {n : ℕ} (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (x : Fin n → Bool), (∃ y, serveEspectro2 y S = true) →
    serveEspectro2 (descerComEspectro φ φ.length ([], x)).2 S = true

/-- `hdiv` cai em toda formula com um ponto em paz: o eixo da morte desse ponto e a mascara vazia,
cuja paridade e sempre 0, e o espectro vazio o serve. -/
theorem hdiv_falso_na_paz {n : ℕ} (φ : CNF n) (w : Fin n → Bool) (hw : primeiraSemPar φ w = none) :
    ¬ HDiv φ := by
  intro h
  obtain ⟨-, ⟨y, -, hy⟩⟩ := h [] w (by simp [serveEspectro2]) (by simp)
  simp [eixoDaMorteDe, hw, paridade2] at hy

/-- `hdiv` cai em toda formula com n = 0: a paridade em Fin 0 e a soma vazia. -/
theorem hdiv_falso_n0 (φ : CNF 0) : ¬ HDiv φ := by
  intro h
  obtain ⟨-, ⟨y, -, hy⟩⟩ := h [] (fun i => i.elim0) (by simp [serveEspectro2]) (by simp)
  simp [paridade2] at hy

/-- `hpoco` cai em toda formula com n ≥ 1: os espectros [(e0,0)] e [(e0,1)] sao ambos servidos,
e o mesmo poco (que nao depende de S) teria de servir os dois. -/
theorem hpoco_falso {m : ℕ} (φ : CNF (m + 1)) : ¬ HPoco φ := by
  intro h
  let e0 : Fin (m + 1) → Bool := fun i => decide (i = 0)
  have hp0 : paridade2 (fun _ => false) e0 = 0 := by simp [paridade2]
  have hp1 : paridade2 e0 e0 = 1 := by simp [paridade2, e0, Finset.sum_ite_eq']
  have h0 := h [(e0, 0)] (fun _ => false) ⟨fun _ => false, by simp [serveEspectro2, hp0]⟩
  have h1 := h [(e0, 1)] (fun _ => false) ⟨e0, by simp [serveEspectro2, hp1]⟩
  simp only [serveEspectro2, List.all_cons, List.all_nil, Bool.and_true, beq_iff_eq] at h0 h1
  rw [h0] at h1
  exact absurd h1 (by decide)

/-- ★ Os gates `hdiv` e `hpoco` da montagem nunca valem juntos. -/
theorem gates_do_processo_insatisfaziveis : ∀ (n : ℕ) (φ : CNF n), ¬ (HDiv φ ∧ HPoco φ)
  | 0, φ => fun h => hdiv_falso_n0 φ h.1
  | m + 1, φ => fun h => hpoco_falso φ h.2

/-- O gate `hAPI` e habitado com conteudo: o passo fiel o cumpre (teorema da propria pedra). -/
example {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool) :
    passoFiel φ S (descerGenerico passoFiel φ S φ.length ([], x)).1
        (descerGenerico passoFiel φ S φ.length ([], x)).2
      = descerGenerico passoFiel φ S φ.length ([], x) :=
  a_descida_generica_estaciona passoFiel φ S (passoFiel_ou_estaciona_ou_cresce φ S) x

/-- O gate `hfiel` (G1) e habitado: a ressurreicao que devolve um ponto do residuo, quando existe.
(Escolha classica aqui; a eliminacao gaussiana sobre GF(2) faz o mesmo em tempo polinomial.) -/
noncomputable def ressurreicaoPorEscolha {n : ℕ} (_φ : CNF n) (S : Espectro2 n) : Fin n → Bool := by
  classical
  exact if h : ∃ y, serveEspectro2 y S = true then Classical.choose h else fun _ => false

theorem hfiel_habitado {n : ℕ} (φ : CNF n) :
    ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      serveEspectro2 (ressurreicaoPorEscolha φ (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]))
        (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]) = true := by
  intro S w hw _
  have hex : ∃ y, serveEspectro2 y (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]) = true :=
    ⟨w, by simp [serveEspectro2, List.all_append] at hw ⊢; exact hw⟩
  unfold ressurreicaoPorEscolha
  rw [dif_pos hex]
  exact Classical.choose_spec hex

end SondaVacuidadeProcesso

#print axioms SondaVacuidadeProcesso.gates_do_processo_insatisfaziveis
#print axioms SondaVacuidadeProcesso.hfiel_habitado

#print axioms SondaVacuidadeProcesso.gates_do_processo_insatisfaziveis
#print axioms SondaVacuidadeProcesso.hfiel_habitado
#print axioms SondaVacuidadeProcesso.hpoco_falso
#print axioms SondaVacuidadeProcesso.hdiv_falso_na_paz
