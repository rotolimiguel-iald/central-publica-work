import ATensaoMinima

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima

/-- O laço do sinal de retorno da pedra 44 (a morte pela máscara com o lado flipado + o retorno no
span). -/
def lacoMascaraERetorno {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      let a := eixoDaMorteDe φ w
      if eixoNoSpanB (S.map Prod.fst) a then
        match primeiraSemPar φ w with
        | none => (none, S)
        | some C =>
          match literalDoRetornoLimpo φ S C with
          | none => (none, S)
          | some l =>
            let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
            lacoMascaraERetorno φ fuel S' (ressurreicaoConstrutiva S')
      else
        let S' := S ++ [(a, paridade2 w a + 1)]
        lacoMascaraERetorno φ fuel S' (ressurreicaoConstrutiva S')

def processoMascara {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  lacoMascaraERetorno φ fuel (fechoDoCampo φ (n + 2) [])
    (ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) []))

/-- A armadilha do empate (a luz: f,t,t,f). -/
def phiTrap : CNF 4 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨2, true⟩, ⟨3, true⟩],
   [⟨0, true⟩, ⟨2, true⟩, ⟨3, false⟩]]

-- o mapa de complementaridade: phiCE e phiTrap sob a morte pela máscara
#eval (processoMascara phiCE 5 (fun _ => false : Fin 3 → Bool)).1.isSome
#eval (processoMascara phiTrap 6 (fun _ => false : Fin 4 → Bool)).1.isSome
-- e as suas paredes conhecidas: fofa2 (a paridade par)
#eval (processoMascara phiFofa2 6 (fun _ => false : Fin 3 → Bool)).1.isSome
-- e a fofa
#eval (processoMascara phiFofa 5 (fun _ => false : Fin 2 → Bool)).1.isSome
