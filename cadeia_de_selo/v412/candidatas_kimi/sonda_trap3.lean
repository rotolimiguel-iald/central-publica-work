import AMedidaDaArvore

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno TGLExt.AMedidaDaArvore

/-- A armadilha de profundidade 3: quatro portas — x₀, x₁, x₂ erradas (três núcleos escondidos), x₃
certa. A luz: x₃ e x₄ acesas, o resto apagado. -/
def phiTrap3 : CNF 8 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨3, true⟩],
   [⟨0, false⟩, ⟨4, true⟩, ⟨5, true⟩], [⟨0, false⟩, ⟨4, true⟩, ⟨5, false⟩],
   [⟨0, false⟩, ⟨4, false⟩, ⟨5, true⟩], [⟨0, false⟩, ⟨4, false⟩, ⟨5, false⟩],
   [⟨1, false⟩, ⟨5, true⟩, ⟨6, true⟩], [⟨1, false⟩, ⟨5, true⟩, ⟨6, false⟩],
   [⟨1, false⟩, ⟨5, false⟩, ⟨6, true⟩], [⟨1, false⟩, ⟨5, false⟩, ⟨6, false⟩],
   [⟨2, false⟩, ⟨6, true⟩, ⟨7, true⟩], [⟨2, false⟩, ⟨6, true⟩, ⟨7, false⟩],
   [⟨2, false⟩, ⟨6, false⟩, ⟨7, true⟩], [⟨2, false⟩, ⟨6, false⟩, ⟨7, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨4, true⟩, ⟨7, true⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨4, true⟩, ⟨7, false⟩]]

-- a luz existe? (x₃ e x₄ acesas)
#eval custoCNF phiTrap3 (fun i => decide (i = 3) || decide (i = 4))
-- a poda atravessa? revisões?
#eval (processoComPodaC phiTrap3 30 (fun _ => false : Fin 8 → Bool)).1.isSome
#eval (processoComPodaC phiTrap3 30 (fun _ => false : Fin 8 → Bool)).2.2
