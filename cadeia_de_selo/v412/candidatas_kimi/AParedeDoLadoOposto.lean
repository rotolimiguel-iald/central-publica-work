import OSilencioVivo

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A parede do lado oposto: a regra da máscara + lado oposto não é universal (a medida)

[do Kimi, 24/11/2026, R0 — o contraexemplo medido que refina a pergunta]

## De onde vem

O laço final (`ACompletude`) registra, em cada poço, a equação (a máscara da primeira cláusula sem par,
a paridade do poço FLIPADA — o lado oposto). O gate `hgates` do fecho do arco exige que essa morte seja
ÚTIL em cada poço transversal. Esta pedra mede uma fórmula mínima — a fofa — em que a regra falha: a luz
existe e é única; o canto é poço sem par; o eixo da morte é transversal; e o lado oposto NÃO contém luz.
Medida do processo inteiro: o laço registra a equação que mata a luz e depois cala para sempre — com luz
existente.

## O que fica provado nesta pedra (tudo medido por `decide`)

1. `a_luz_existe_na_fofa` — a fórmula-fofa tem solução: o ponto todo aceso.
2. `o_canto_nao_e_luz` — o canto falha exatamente uma cláusula.
3. `o_eixo_da_morte_no_canto` — o eixo lido no canto é a máscara cheia.
4. ★ `a_luz_toda_do_lado_do_canto` — TODA a luz tem a paridade do canto no eixo da morte.
5. ★ `a_morte_oposta_no_canto_mata_a_luz` — a morte no lado oposto não guarda luz nenhuma: `¬ morteUtil`.
6. ★★ `a_medida_o_laco_cala_com_luz` — o processo, do canto, com fuel de sobra, responde silêncio.
7. ★★ `a_parede_do_lado_oposto` — o contraexemplo existencial: o gate `hgates` não é realizado pela regra
   da máscara + lado oposto.

## O que esta parede ensina (a pergunta refinada)

A regra da morte útil NÃO pode ser «a máscara da primeira cláusula sem par, no lado oposto ao poço»: há
poço transversal cuja paridade flipada exclui toda a luz. A doutrina do operador — «o eixo se fixa pelo
ponto morto porque ele surge como solução transversal; o ângulo lê o ponto de morte e o projeta no lado
oposto, reconstruindo fielmente a partir de um único ponto» — precisa de uma forma em que o eixo ou o
lado sejam lidos do CAMPO INTEIRO (o resíduo), não só da cláusula local. A pergunta segue posta, agora
com a parede medida.

## O que NÃO se afirma

* Nada contra a teoria: a parede é da REGRA concreta do laço, não da completude em si. O gate do
  Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AParedeDoLadoOposto

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo

/-- [MEDIDA] A fórmula-fofa: três cláusulas de duas variáveis cuja única solução é o ponto todo aceso.
(A luz existe e é única — qualquer corte transversal que a erre mata TODA a luz.) -/
def phiFofa : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩], [⟨0, true⟩, ⟨1, false⟩], [⟨0, false⟩, ⟨1, true⟩]]

/-- A luz existe: o ponto todo aceso satisfaz a fofa. -/
theorem a_luz_existe_na_fofa : custoCNF phiFofa (fun _ => true) = 0 := by decide

/-- O canto não é luz: falha exatamente uma cláusula. -/
theorem o_canto_nao_e_luz : custoCNF phiFofa (fun _ => false) = 1 := by decide

/-- O eixo lido no canto é a máscara cheia das duas variáveis. -/
theorem o_eixo_da_morte_no_canto :
    eixoDaMorteDe phiFofa (fun _ => false) = (fun _ => true) := by decide

/-- ★ **TODA A LUZ DO LADO DO CANTO**: qualquer solução da fofa tem, no eixo da morte do canto, a mesma
paridade do canto — o lado oposto está vazio de luz. -/
theorem a_luz_toda_do_lado_do_canto :
    ∀ y : Fin 2 → Bool, custoCNF phiFofa y = 0 → paridade2 y (fun _ => true) = 0 := by
  decide

/-- ★ **A MORTE OPOSTA MATA A LUZ**: no canto da fofa, a equação que a regra registra (a máscara cheia,
o lado oposto) não guarda solução nenhuma — a morte útil é impossível naquele lado. -/
theorem a_morte_oposta_no_canto_mata_a_luz :
    ¬ morteUtil phiFofa [] (fun _ => true) (1 : ZMod 2) := by
  intro h
  obtain ⟨y, hy, -, hpar⟩ := h
  have h0 := a_luz_toda_do_lado_do_canto y hy
  rw [h0] at hpar
  exact (by decide : (0 : ZMod 2) ≠ 1) hpar

/-- ★★ **A MEDIDA DO PROCESSO**: na fórmula-fofa, partindo do canto com fuel de sobra, o laço final
responde SILÊNCIO — com a luz existente. A primeira morte mata a luz; a segunda cai no span e o processo
cala para sempre. -/
theorem a_medida_o_laco_cala_com_luz :
    (lacoFinal phiFofa 3 [] (fun _ => false)).1 = none := by
  decide

/-- ★★ **A PAREDE DO LADO OPOSTO**: existe configuração — poço sem par, eixo transversal ao espectro,
luz existente — em que a morte no lado oposto não guarda luz nenhuma. O gate `hgates` do fecho do arco
não é realizado pela regra da máscara + lado oposto: a regra da morte útil pede OUTRA leitura. -/
theorem a_parede_do_lado_oposto :
    ∃ (φ : CNF 2) (w : Fin 2 → Bool),
      custoCNF φ w ≠ 0
      ∧ ¬ eixoNoSpanB (([] : Espectro2 2).map Prod.fst) (eixoDaMorteDe φ w) = true
      ∧ ¬ morteUtil φ [] (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1)
      ∧ (∃ y : Fin 2 → Bool, custoCNF φ y = 0) := by
  refine ⟨phiFofa, (fun _ => false), ?_, ?_, ?_, ?_⟩
  · rw [o_canto_nao_e_luz]; decide
  · rw [o_eixo_da_morte_no_canto]; decide
  · rw [o_eixo_da_morte_no_canto]
    have hpar0 : paridade2 (fun _ => false : Fin 2 → Bool) (fun _ => true) = 0 := by decide
    rw [hpar0]
    exact a_morte_oposta_no_canto_mata_a_luz
  · exact ⟨(fun _ => true), a_luz_existe_na_fofa⟩

end TGLExt.AParedeDoLadoOposto

#print axioms TGLExt.AParedeDoLadoOposto.a_morte_oposta_no_canto_mata_a_luz
#print axioms TGLExt.AParedeDoLadoOposto.a_medida_o_laco_cala_com_luz
#print axioms TGLExt.AParedeDoLadoOposto.a_parede_do_lado_oposto
