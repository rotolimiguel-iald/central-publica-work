import OCustoDoProcesso

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso

/-- O custo do retorno por uma literal: o custo do ponto ressurreto após registrá-la. -/
def custoDoRetorno {n : ℕ} (φ : CNF n) (S : Espectro2 n) (l : Literal n) : ℕ :=
  custoCNF φ (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))

/-- A literal do retorno de tensão MÍNIMA: a limpa cujo ponto ressurreto tem o menor custo — o campo
responde à porta pelo custo do ponto de retorno (empate: a primeira). -/
def literalDoRetornoMinimo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) : Option (Literal n) :=
  C.foldl (fun acc l =>
    if retornoUtil S l && !condenadaNoCampo φ S l then
      match acc with
      | none => some l
      | some m => if custoDoRetorno φ S l < custoDoRetorno φ S m then some l else some m
    else acc) none

/-- O laço da tensão mínima. -/
def lacoDaTensaoMinima {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      match primeiraSemPar φ w with
      | none => (none, S)
      | some C =>
        match literalDoRetornoMinimo φ S C with
        | none => (none, S)
        | some l =>
          let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
          lacoDaTensaoMinima φ fuel S' (ressurreicaoConstrutiva S')

def processoDaTensaoMinima {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoDaTensaoMinima φ fuel S₀ (ressurreicaoConstrutiva S₀)

/-- O contraexemplo da gerência. Luz: (f,t,f). -/
def phiCE : CNF 3 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩]]

-- 1. o contraexemplo: eco agora?
#eval (processoDaTensaoMinima phiCE 5 (fun _ => false : Fin 3 → Bool)).1.map (fun w => (w 0, w 1, w 2))
-- e a luz segue lá
#eval custoCNF phiCE (fun i => decide (i = 1))
-- 2. a sanidade: fofa, fofa2, cadeia, insat, phiMedida
#eval (processoDaTensaoMinima phiFofa 5 (fun _ => false : Fin 2 → Bool)).1.isSome
#eval (processoDaTensaoMinima phiFofa2 6 (fun _ => false : Fin 3 → Bool)).1.isSome
#eval (processoDaTensaoMinima phiCadeia 5 (fun _ => false : Fin 3 → Bool)).1.isSome
#eval (processoDaTensaoMinima ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 4 (fun _ => false : Fin 1 → Bool)).1.isSome
#eval (processoDaTensaoMinima [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]] 5 (fun _ => false : Fin 2 → Bool)).1.isSome
