import OCustoDoProcesso

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal

/-- O contraexemplo da gerência: (x₀∨x₁) ∧ (¬x₀∨x₁∨x₂) ∧ (¬x₀∨x₁∨¬x₂) ∧ (¬x₀∨¬x₁∨x₂) ∧ (¬x₀∨¬x₁∨¬x₂).
Luz: (f,t,f). -/
def phiCE : CNF 3 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩]]

-- 1. a luz existe?
#eval custoCNF phiCE (fun i => decide (i = 1))
-- 2. o processo atual cala com luz existente? (o contraexemplo da gerência)
#eval (processoDaTensao phiCE 5 (fun _ => false : Fin 3 → Bool)).1.isSome
-- 3. o que o processo registra na primeira morte (o x₀ = t errado?)
#eval (processoDaTensao phiCE 5 (fun _ => false : Fin 3 → Bool)).2.map (fun e => (e.2))
#eval (processoDaTensao phiCE 5 (fun _ => false : Fin 3 → Bool)).2.length
