import OSinalDeRetorno

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O campo fala primeiro: as leituras forçadas não passam pelo gate

[do Kimi, 24/11/2026, R0 — a parte sem escolha da doutrina: o que o campo já diz, lido antes de tudo]

## De onde vem

A doutrina do sinal de retorno (pedra 44) curou o silêncio terminal; a parede que resta é o valor da
morte TRANSVERSAL (medida na fofa2). Esta pedra separa o que no campo não é escolha: as cláusulas
unitárias forçam bits — toda luz as serve — e registrá-las não perde luz nenhuma, sem gate nenhum.
E fecha a honestidade do retorno: quando nenhuma literal retorna, a ausência é de luz, não de leitura —
o silêncio do retorno é exatamente a ausência da luz.

## O que fica provado nesta pedra

1. ★ `a_unitaria_e_leitura_forcada` — a cláusula unitária força o bit: toda luz serve a equação dela.
2. ★★ `o_campo_fala_e_gratuito` — o espectro das unitárias do campo é servido por toda luz: registrar as
   leituras forçadas não perde luz (nenhuma morte, nenhum gate).
3. ★★ `o_silencio_do_retorno_e_a_ausencia_da_luz` — se o poço serve o espectro e falha a cláusula do
   campo, e nenhuma literal da cláusula retorna, então NÃO há luz servindo o espectro. (O contrapositivo
   da existência: o silêncio do retorno nunca é omissão.)
4. As medidas: o processo com o campo falando primeiro ecoa na fofa (a própria luz), cala na
   insatisfazível, e mede que a fofa2 segue parede — o gate final é exatamente o valor da morte
   transversal.

## O que NÃO se afirma

* O valor da morte transversal (o eixo novo) segue nomeado — o gate final.
* A propagação iterada das forças (o fecho unitário) fica para a próxima pedra.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OCampoFalaPrimeiro

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno

/-- [DEF] As cláusulas unitárias do campo: as de uma literal só. -/
def unitariasDoCampo {n : ℕ} (φ : CNF n) : List (Literal n) :=
  φ.filterMap (fun C => match C with | [l] => some l | _ => none)

/-- [DEF] O campo fala primeiro: o espectro das leituras forçadas. -/
def oCampoFala {n : ℕ} (φ : CNF n) : Espectro2 n :=
  (unitariasDoCampo φ).map (fun l => (mascaraDeLiteral l, valorDeLiteral l))

/-- ★ **A UNITÁRIA É LEITURA FORÇADA**: a cláusula de uma literal só força o bit — toda luz serve a
equação dela. Registrar a unitária não é escolha: é o campo falando. -/
theorem a_unitaria_e_leitura_forcada {n : ℕ} (φ : CNF n) (l : Literal n)
    (hl : [l] ∈ φ) (y : Fin n → Bool) (hy : custoCNF φ y = 0) :
    serveEq y (mascaraDeLiteral l, valorDeLiteral l) := by
  have hCy : satisfeita [l] y = true := (custoCNF_zero_sse φ y).mp hy [l] hl
  unfold satisfeita at hCy
  rw [List.any_eq_true] at hCy
  obtain ⟨l', hl', hly⟩ := hCy
  have hll : l' = l := by
    simp at hl'
    exact hl'
  have hserve : serveEq y (mascaraDeLiteral l', valorDeLiteral l') := by
    show paridade2 y (mascaraDeLiteral l') = valorDeLiteral l'
    rw [paridade2_mascaraLiteral]
    unfold valorDeLiteral
    unfold Literal.vale at hly
    rw [beq_iff_eq] at hly
    rw [hly]
  rw [hll] at hserve
  exact hserve

/-- ★★ **O CAMPO FALA DE GRAÇA**: o espectro das unitárias é servido por toda luz — as leituras forçadas
não perdem luz nenhuma. -/
theorem o_campo_fala_e_gratuito {n : ℕ} (φ : CNF n) (y : Fin n → Bool)
    (hy : custoCNF φ y = 0) : serveEspectro2 y (oCampoFala φ) = true := by
  unfold serveEspectro2 oCampoFala
  rw [List.all_eq_true]
  intro e he
  rw [List.mem_map] at he
  obtain ⟨l, hl, hle⟩ := he
  unfold unitariasDoCampo at hl
  rw [List.mem_filterMap] at hl
  obtain ⟨C, hCφ, hCl⟩ := hl
  have hlunit : [l] ∈ φ := by
    cases hC : C with
    | nil => rw [hC] at hCl; simp at hCl
    | cons a Cs =>
      cases Cs with
      | nil =>
        rw [hC] at hCl
        simp at hCl
        rw [← hCl]
        exact hC ▸ hCφ
      | cons b Cs' => rw [hC] at hCl; simp at hCl
  have hserve := a_unitaria_e_leitura_forcada φ l hlunit y hy
  show (paridade2 y e.1 == e.2) = true
  rw [← hle]
  exact beq_iff_eq.mpr hserve

/-- ★★ **O SILÊNCIO DO RETORNO É A AUSÊNCIA DA LUZ**: se o poço serve o espectro e falha a cláusula do
campo, e nenhuma literal da cláusula retorna, então não há luz servindo o espectro. (O contrapositivo da
existência: o retorno só cala quando a luz não existe.) -/
theorem o_silencio_do_retorno_e_a_ausencia_da_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n)
    (w : Fin n → Bool) (C : Clausula n) (hCφ : C ∈ φ)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false)
    (hsem : literalDeRetorno S C = none) :
    ¬ ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true := by
  intro hluz
  obtain ⟨l, hlC, hret⟩ := o_sinal_de_retorno_existe φ S w C hCφ hpoco hfalha hluz
  unfold literalDeRetorno at hsem
  rw [List.find?_eq_none] at hsem
  exact hsem l hlC hret

/-- [DEF] O processo com o campo falando primeiro: as leituras forçadas entram no espectro inicial; o
laço com retorno corre a partir daí. -/
def processoComCampoPrimeiro {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    (Option (Fin n → Bool)) × Espectro2 n :=
  lacoComRetorno φ fuel (oCampoFala φ) (ressurreicaoConstrutiva (oCampoFala φ))

/-- A medida: a leitura forçada da fofa2 (o campo diz x₂ = falso) é servida pela luz. -/
theorem a_medida_o_campo_da_fofa2_e_servido_pela_luz :
    serveEspectro2 luzFofa2 (oCampoFala phiFofa2) = true := by
  decide

/-- A medida: com o campo falando primeiro, a fofa segue ecoando com a própria luz. -/
theorem a_medida_o_campo_primeiro_ecoa_na_fofa :
    (processoComCampoPrimeiro phiFofa 5 (fun _ => false)).1 = some (fun _ => true) := by
  decide

/-- A medida da honestidade: a insatisfazível cala mesmo com o campo falando primeiro. -/
theorem a_medida_o_campo_primeiro_cala_na_insatisfazível :
    (processoComCampoPrimeiro ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 3 (fun _ => false)).1 = none := by
  decide

/-- ★★ A medida do gate final: mesmo com o campo falando primeiro, a fofa2 cala — a morte transversal
com o valor fixo mata a luz. O gate é exatamente o valor da morte transversal. -/
theorem a_medida_o_gate_final_e_o_valor_da_morte_transversal :
    (processoComCampoPrimeiro phiFofa2 6 (fun _ => false)).1 = none := by
  decide

end TGLExt.OCampoFalaPrimeiro

#print axioms TGLExt.OCampoFalaPrimeiro.a_unitaria_e_leitura_forcada
#print axioms TGLExt.OCampoFalaPrimeiro.o_campo_fala_e_gratuito
#print axioms TGLExt.OCampoFalaPrimeiro.o_silencio_do_retorno_e_a_ausencia_da_luz
#print axioms TGLExt.OCampoFalaPrimeiro.a_medida_o_gate_final_e_o_valor_da_morte_transversal
