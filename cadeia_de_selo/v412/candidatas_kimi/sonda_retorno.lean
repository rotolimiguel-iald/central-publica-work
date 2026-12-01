import ACartografiaDaParede

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede

/-- A máscara de um literal: o eixo de uma variável só. -/
def mascaraDeLiteral {n : ℕ} (l : Literal n) : Fin n → Bool := fun j => decide (j = l.var)

/-- O valor da literal como bit de paridade. -/
def valorDeLiteral {n : ℕ} (l : Literal n) : ZMod 2 := if l.pos then 1 else 0

/-- O sinal de retorno de uma literal: a sua equação é informação nova para o espectro (o eixo reduzido
não se anula). (Se reduzisse a (0,1), a literal seria inconsistente com o espectro; a (0,0), redundante —
e aí o poço a satisfaria, contradição medida no teorema.) -/
def retornoUtil {n : ℕ} (S : Espectro2 n) (l : Literal n) : Bool :=
  (bitPivo (reduzirNova (mascaraDeLiteral l) (valorDeLiteral l) (oEscalonado S)).1).isSome

/-- A literal de retorno da cláusula morta: a primeira que o espectro recebe como nova. -/
def literalDeRetorno {n : ℕ} (S : Espectro2 n) (C : Clausula n) : Option (Literal n) :=
  C.find? (fun l => retornoUtil S l)

/-- O laço com o sinal de retorno: no caso do eixo já inscrito (o span), em vez de calar, lê da cláusula
morta a literal de retorno — a porta por onde a informação volta — registra a equação dela e ressuscita. -/
def lacoComRetorno {n : ℕ} (φ : CNF n) :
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
          match literalDeRetorno S C with
          | none => (none, S)
          | some l =>
            let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
            lacoComRetorno φ fuel S' (ressurreicaoConstrutiva S')
      else
        let S' := S ++ [(a, paridade2 w a + 1)]
        lacoComRetorno φ fuel S' (ressurreicaoConstrutiva S')

-- a fofa: o retorno encontra a luz?
#eval (lacoComRetorno phiFofa 4 [] (fun _ => false : Fin 2 → Bool)).1.isSome
#eval ((lacoComRetorno phiFofa 4 [] (fun _ => false : Fin 2 → Bool)).1.map (fun w => (w 0, w 1)))
-- a fofa2: a parede transversal fica?
#eval (lacoComRetorno phiFofa2 5 [] (fun _ => false : Fin 3 → Bool)).1.isSome
-- phiMedida (a da AVvem): sanidade
#eval (lacoComRetorno [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]] 4 [] (fun _ => false : Fin 2 → Bool)).1.isSome
