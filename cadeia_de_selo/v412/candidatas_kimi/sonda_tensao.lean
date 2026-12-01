import OFechoDoCampo

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo

/-- A cláusula totalmente proibida pelo espectro: a contradição do campo. -/
def clausulaCondenada {n : ℕ} (S : Espectro2 n) (C : Clausula n) : Bool :=
  C.all (fun l => literalProibida S l)

/-- O campo condena o espectro: alguma cláusula totalmente proibida. -/
def campoCondena {n : ℕ} (φ : CNF n) (S : Espectro2 n) : Bool :=
  φ.any (fun C => clausulaCondenada S C)

/-- A literal condenada pelo campo: registra-la e fechar o campo gera a contradição. -/
def condenadaNoCampo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (l : Literal n) : Bool :=
  campoCondena φ (fechoDoCampo φ (n + 2) (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))

/-- A literal de retorno não condenada: a porta por onde a informação volta E o campo não condena. -/
def literalDoRetornoLimpo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) : Option (Literal n) :=
  C.find? (fun l => retornoUtil S l && !condenadaNoCampo φ S l)

/-- O laço da tensão: a morte é sempre a literal do retorno limpo — o valor é o da literal (a tensão
fixa o bit; o campo escolhe o lugar). -/
def lacoDaTensao {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      match primeiraSemPar φ w with
      | none => (none, S)
      | some C =>
        match literalDoRetornoLimpo φ S C with
        | none => (none, S)
        | some l =>
          let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
          lacoDaTensao φ fuel S' (ressurreicaoConstrutiva S')

def processoDaTensao {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoDaTensao φ fuel S₀ (ressurreicaoConstrutiva S₀)

-- a fofa
#eval (processoComFecho phiFofa 5 (fun _ => false : Fin 2 → Bool)).1.map (fun w => (w 0, w 1))
-- a fofa2: a parede atravessa?
#eval (processoDaTensao phiFofa2 6 (fun _ => false : Fin 3 → Bool)).1.map (fun w => (w 0, w 1, w 2))
-- a cadeia
#eval (processoDaTensao phiCadeia 5 (fun _ => false : Fin 3 → Bool)).1.isSome
-- a insatisfazível
#eval (processoDaTensao ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 4 (fun _ => false : Fin 1 → Bool)).1.isSome
-- phiMedida (sanidade)
#eval (processoDaTensao [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]] 5 (fun _ => false : Fin 2 → Bool)).1.isSome
