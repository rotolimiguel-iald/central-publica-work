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

/-- A armadilha de profundidade 2: a cláusula morta com três portas — x₀ (ativa o núcleo A em x₃,x₄),
x₁ (ativa o núcleo B em x₄,x₅), x₂ (a certa) — mais o pino que força x₃ na luz. A luz:
(falso, falso, verdadeiro, verdadeiro, falso, falso). -/
def phiTrap2 : CNF 6 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨3, true⟩, ⟨4, true⟩],
   [⟨0, false⟩, ⟨3, true⟩, ⟨4, false⟩],
   [⟨0, false⟩, ⟨3, false⟩, ⟨4, true⟩],
   [⟨0, false⟩, ⟨3, false⟩, ⟨4, false⟩],
   [⟨1, false⟩, ⟨4, true⟩, ⟨5, true⟩],
   [⟨1, false⟩, ⟨4, true⟩, ⟨5, false⟩],
   [⟨1, false⟩, ⟨4, false⟩, ⟨5, true⟩],
   [⟨1, false⟩, ⟨4, false⟩, ⟨5, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨3, true⟩, ⟨5, true⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨3, true⟩, ⟨5, false⟩]]

-- a luz existe?
#eval custoCNF phiTrap2 (fun i => decide (i = 2) || decide (i = 3))
-- a poda atravessa? e com quantas revisões?
#eval (processoComPodaC phiTrap2 20 (fun _ => false : Fin 6 → Bool)).1.isSome
#eval (processoComPodaC phiTrap2 20 (fun _ => false : Fin 6 → Bool)).2.2
#eval (processoComPodaC phiTrap2 40 (fun _ => false : Fin 6 → Bool)).1.isSome
#eval (processoComPodaC phiTrap2 40 (fun _ => false : Fin 6 → Bool)).2.2
