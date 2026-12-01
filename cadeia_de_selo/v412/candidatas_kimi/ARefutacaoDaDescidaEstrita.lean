import ADescidaDaTensaoMinima

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A refutação da descida estrita: a ressurreição pode criar mortes novas

[do Kimi, 26/11/2026, R0 — a hipótese da pedra 86 medida no solver real]

## A descoberta

O enunciado `oCustoDoPocoDecresce` não vale nas definições atuais. Servir o espectro acrescentado
garante a equação da literal escolhida, mas não preserva as cláusulas satisfeitas pelo poço anterior:
os bits livres do ponto construído podem permanecer em `false` e matar outras cláusulas.

Há duas medidas mínimas, ambas com espectro inicial vazio, poço todo `false`, cláusula morta
`[x₀]` e literal escolhida `x₀ = true`:

* `phiDescidaEmpate`, em duas variáveis: o custo fica `1 → 1`;
* `phiDescidaSobe`, em três variáveis: o custo sobe `1 → 2`.

Nos dois casos a literal é retornável, não é condenada pelo campo e é a única candidata, portanto é
a literal do retorno mínimo. As duas fórmulas têm luz: a atribuição toda `true` tem custo zero.
Assim a refutação não depende de ausência de luz, e acrescentar a hipótese de existência de luz
servida não salva a descida estrita.

O lema de preservação sugerido no handoff é justamente o passo falso: o ponto ressurreto serve
`S ++ [l]`, mas isso não implica que preserve toda cláusula satisfeita pelo ponto anterior.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ARefutacaoDaDescidaEstrita

open TGLExt TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.ADescidaDaTensaoMinima

/-- [MEDIDA] `x₀ ∧ (¬x₀ ∨ x₁)`: no poço `(false,false)`, só a primeira cláusula morre; depois de
registrar `x₀ = true`, o ponto construído `(true,false)` só serve a primeira. -/
def phiDescidaEmpate : CNF 2 :=
  [[⟨0, true⟩], [⟨0, false⟩, ⟨1, true⟩]]

/-- [MEDIDA] `x₀ ∧ (¬x₀ ∨ x₁) ∧ (¬x₀ ∨ x₂)`: registrar `x₀ = true` repara a primeira cláusula, mas
mata as duas cláusulas que o poço todo `false` satisfazia. -/
def phiDescidaSobe : CNF 3 :=
  [[⟨0, true⟩], [⟨0, false⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨2, true⟩]]

/-- ★ Todas as hipóteses da descida valem no caso de empate. -/
theorem a_medida_as_hipoteses_da_descida_valem_no_empate :
    serveEspectro2 (fun _ => false) ([] : Espectro2 2) = true ∧
    satisfeita ([⟨0, true⟩] : Clausula 2) (fun _ => false) = false ∧
    ([⟨0, true⟩] : Clausula 2) ∈ phiDescidaEmpate ∧
    (⟨0, true⟩ : Literal 2) ∈ ([⟨0, true⟩] : Clausula 2) ∧
    retornoUtil ([] : Espectro2 2) ⟨0, true⟩ = true ∧
    condenadaNoCampo phiDescidaEmpate [] ⟨0, true⟩ = false ∧
    literalDoRetornoMinimo phiDescidaEmpate [] [⟨0, true⟩] = some ⟨0, true⟩ := by
  refine ⟨by decide, by decide, by simp [phiDescidaEmpate], by simp, by decide, by decide, ?_⟩
  rfl

/-- ★ A medida do empate: ressurgir depois do mínimo não reduz o custo (`1 → 1`). -/
theorem a_medida_o_custo_do_poco_empata :
    custoCNF phiDescidaEmpate
        (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 2),
          valorDeLiteral (⟨0, true⟩ : Literal 2))])) = 1 ∧
    custoCNF phiDescidaEmpate (fun _ => false) = 1 := by
  decide

/-- ★★ A hipótese da descida estrita é FALSA já no caso de empate. -/
theorem a_descida_estrita_e_falsa_no_empate :
    ¬ oCustoDoPocoDecresce 2 phiDescidaEmpate := by
  intro h
  have hd := h [] (fun _ => false) [⟨0, true⟩] ⟨0, true⟩
    (by decide) (by decide) (by simp [phiDescidaEmpate]) (by simp)
    (by decide) (by decide) (by rfl)
  have hnovo : custoCNF phiDescidaEmpate
      (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 2),
        valorDeLiteral (⟨0, true⟩ : Literal 2))])) = 1 := by decide
  have hvelho : custoCNF phiDescidaEmpate (fun _ => false) = 1 := by decide
  rw [hnovo, hvelho] at hd
  omega

/-- ★ Todas as hipóteses da descida valem no caso em que o custo sobe. -/
theorem a_medida_as_hipoteses_da_descida_valem_na_subida :
    serveEspectro2 (fun _ => false) ([] : Espectro2 3) = true ∧
    satisfeita ([⟨0, true⟩] : Clausula 3) (fun _ => false) = false ∧
    ([⟨0, true⟩] : Clausula 3) ∈ phiDescidaSobe ∧
    (⟨0, true⟩ : Literal 3) ∈ ([⟨0, true⟩] : Clausula 3) ∧
    retornoUtil ([] : Espectro2 3) ⟨0, true⟩ = true ∧
    condenadaNoCampo phiDescidaSobe [] ⟨0, true⟩ = false ∧
    literalDoRetornoMinimo phiDescidaSobe [] [⟨0, true⟩] = some ⟨0, true⟩ := by
  refine ⟨by decide, by decide, by simp [phiDescidaSobe], by simp, by decide, by decide, ?_⟩
  rfl

/-- ★★ A medida da subida: a morte removida não compensa as duas mortes novas (`1 → 2`). Logo até a
monotonicidade não estrita `custo novo ≤ custo velho` é falsa. -/
theorem a_medida_o_custo_do_poco_sobe :
    custoCNF phiDescidaSobe
        (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 3),
          valorDeLiteral (⟨0, true⟩ : Literal 3))])) = 2 ∧
    custoCNF phiDescidaSobe (fun _ => false) = 1 := by
  decide

/-- ★★ A descida estrita também é falsa no caso de subida. -/
theorem a_descida_estrita_e_falsa_na_subida :
    ¬ oCustoDoPocoDecresce 3 phiDescidaSobe := by
  intro h
  have hd := h [] (fun _ => false) [⟨0, true⟩] ⟨0, true⟩
    (by decide) (by decide) (by simp [phiDescidaSobe]) (by simp)
    (by decide) (by decide) (by rfl)
  have hnovo : custoCNF phiDescidaSobe
      (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 3),
        valorDeLiteral (⟨0, true⟩ : Literal 3))])) = 2 := by decide
  have hvelho : custoCNF phiDescidaSobe (fun _ => false) = 1 := by decide
  rw [hnovo, hvelho] at hd
  omega

/-- ★ Os dois contraexemplos têm luz servida no espectro inicial: a atribuição toda `true` satisfaz
as fórmulas. Portanto a descida continua falsa mesmo sob a hipótese adicional de existência de luz. -/
theorem a_medida_os_contraexemplos_tem_luz :
    (∃ y : Fin 2 → Bool, custoCNF phiDescidaEmpate y = 0 ∧
      serveEspectro2 y ([] : Espectro2 2) = true) ∧
    (∃ y : Fin 3 → Bool, custoCNF phiDescidaSobe y = 0 ∧
      serveEspectro2 y ([] : Espectro2 3) = true) := by
  exact ⟨⟨fun _ => true, by decide, by decide⟩, ⟨fun _ => true, by decide, by decide⟩⟩

/-- [MEDIDA] O contraexemplo alcançável pelo processo real, sem cláusulas unitárias:
`(x₀∨x₁) ∧ (¬x₀∨x₂) ∧ (¬x₀∨x₃) ∧ (¬x₁∨x₂) ∧ (¬x₁∨x₃)`. Os dois retornos têm custo 2;
o empate escolhe o primeiro, `x₀`. -/
def phiDescidaProcesso : CNF 4 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨3, true⟩],
   [⟨1, false⟩, ⟨2, true⟩],
   [⟨1, false⟩, ⟨3, true⟩]]

/-- O poço que a primeira descida fiel efetivamente entrega ao laço da tensão mínima. -/
def pocoRealDaDescida : Fin 4 → Bool :=
  (descerGenerico passoFiel phiDescidaProcesso [] phiDescidaProcesso.length
    ([], fun _ => false)).2

/-- ★ Não há leitura forçada inicial: o fecho do campo permanece vazio. Logo o espectro do
contraexemplo é exatamente o espectro inicial de `processoDaTensaoMinima`. -/
theorem a_medida_o_campo_inicial_do_processo_e_vazio :
    fechoDoCampo phiDescidaProcesso (4 + 2) [] = [] := by
  rfl

/-- ★ A primeira descida fiel real termina no ponto todo `false`: ela move `x₀` e volta, parando
quando a sombra da primeira cláusula já foi lida. -/
theorem a_medida_o_poco_real_e_o_ponto_todo_falso :
    pocoRealDaDescida = (fun _ => false) := by
  funext i
  fin_cases i <;> decide

/-- ★ Todas as hipóteses da descida valem no poço entregue pela descida fiel real. -/
theorem a_medida_as_hipoteses_valem_no_poco_real :
    serveEspectro2 pocoRealDaDescida ([] : Espectro2 4) = true ∧
    satisfeita ([⟨0, true⟩, ⟨1, true⟩] : Clausula 4) pocoRealDaDescida = false ∧
    ([⟨0, true⟩, ⟨1, true⟩] : Clausula 4) ∈ phiDescidaProcesso ∧
    (⟨0, true⟩ : Literal 4) ∈ ([⟨0, true⟩, ⟨1, true⟩] : Clausula 4) ∧
    retornoUtil ([] : Espectro2 4) ⟨0, true⟩ = true ∧
    condenadaNoCampo phiDescidaProcesso [] ⟨0, true⟩ = false ∧
    literalDoRetornoMinimo phiDescidaProcesso [] [⟨0, true⟩, ⟨1, true⟩] = some ⟨0, true⟩ := by
  refine ⟨?_, ?_, by simp [phiDescidaProcesso], by simp, by decide, by decide, ?_⟩
  · rw [a_medida_o_poco_real_e_o_ponto_todo_falso]
    decide
  · rw [a_medida_o_poco_real_e_o_ponto_todo_falso]
    decide
  · rfl

/-- ★★ A subida acontece no passo real: o poço fiel tem custo 1; depois de registrar o mínimo, o
ponto ressurreto tem custo 2. -/
theorem a_medida_o_custo_sobe_no_passo_real :
    custoCNF phiDescidaProcesso
        (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 4),
          valorDeLiteral (⟨0, true⟩ : Literal 4))])) = 2 ∧
    custoCNF phiDescidaProcesso pocoRealDaDescida = 1 := by
  constructor
  · decide
  · rw [a_medida_o_poco_real_e_o_ponto_todo_falso]
    decide

/-- ★★ A forma forte da descida é refutada mesmo restringindo `S` ao espectro inicial real e `w`
ao poço entregue pela descida fiel. -/
theorem a_descida_estrita_e_falsa_no_passo_real :
    ¬ oCustoDoPocoDecresce 4 phiDescidaProcesso := by
  intro h
  have hd := h [] pocoRealDaDescida [⟨0, true⟩, ⟨1, true⟩] ⟨0, true⟩
    (by rw [a_medida_o_poco_real_e_o_ponto_todo_falso]; decide)
    (by rw [a_medida_o_poco_real_e_o_ponto_todo_falso]; decide)
    (by simp [phiDescidaProcesso]) (by simp) (by decide) (by decide) (by rfl)
  have hnovo : custoCNF phiDescidaProcesso
      (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 4),
        valorDeLiteral (⟨0, true⟩ : Literal 4))])) = 2 := by decide
  have hvelho : custoCNF phiDescidaProcesso pocoRealDaDescida = 1 := by
    rw [a_medida_o_poco_real_e_o_ponto_todo_falso]
    decide
  rw [hnovo, hvelho] at hd
  omega

/-- ★ A subida do custo não mata toda luz: a atribuição toda `true` é luz antes e depois do registro
de `x₀`. A preservação da luz e a descida do custo são propriedades distintas; a primeira pode valer
nesta instância enquanto a segunda falha. -/
theorem a_medida_a_luz_sobrevive_a_subida_do_custo :
    (∃ y : Fin 4 → Bool, custoCNF phiDescidaProcesso y = 0 ∧
      serveEspectro2 y ([] : Espectro2 4) = true) ∧
    (∃ y : Fin 4 → Bool, custoCNF phiDescidaProcesso y = 0 ∧
      serveEspectro2 y ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 4),
        valorDeLiteral (⟨0, true⟩ : Literal 4))]) = true) := by
  exact ⟨⟨fun _ => true, by decide, by decide⟩, ⟨fun _ => true, by decide, by decide⟩⟩

end TGLExt.ARefutacaoDaDescidaEstrita

#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_as_hipoteses_da_descida_valem_no_empate
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_custo_do_poco_empata
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_descida_estrita_e_falsa_no_empate
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_as_hipoteses_da_descida_valem_na_subida
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_custo_do_poco_sobe
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_descida_estrita_e_falsa_na_subida
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_os_contraexemplos_tem_luz
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_campo_inicial_do_processo_e_vazio
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_poco_real_e_o_ponto_todo_falso
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_as_hipoteses_valem_no_poco_real
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_custo_sobe_no_passo_real
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_descida_estrita_e_falsa_no_passo_real
#print axioms TGLExt.ARefutacaoDaDescidaEstrita.a_medida_a_luz_sobrevive_a_subida_do_custo
