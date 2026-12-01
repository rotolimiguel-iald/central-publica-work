import ABateriaMinimaN5b

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima

/-- A armadilha desenhada: o núcleo escondido do phiCE (guardado por ¬x₀) MAIS o pino por resolução
(x₀∨x₂∨x₃)∧(x₀∨x₂∨¬x₃) — que força x₂ na luz e empata os custos dos dois retornos. A luz:
(falso, verdadeiro, verdadeiro, falso). -/
def phiTrap : CNF 4 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨2, true⟩, ⟨3, true⟩],
   [⟨0, true⟩, ⟨2, true⟩, ⟨3, false⟩]]

-- a luz existe?
#eval custoCNF phiTrap (fun i => decide (i = 1) || decide (i = 2))
-- os custos dos dois retornos no poço (a morte medida)
-- (o processo: eco ou silêncio?)
#eval (processoDaTensaoMinima phiTrap 6 (fun _ => false : Fin 4 → Bool)).1.map (fun w => (w 0, w 1, w 2, w 3))
#eval (processoDaTensaoMinima phiTrap 6 (fun _ => false : Fin 4 → Bool)).2.length
