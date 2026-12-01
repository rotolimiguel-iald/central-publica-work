import OMapaDosMuros

set_option autoImplicit false

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros

/-- O melhor de uma lista de literais pelo custo do retorno (o primeiro no empate). -/
def oMelhorDe {n : ℕ} (φ : CNF n) (S : Espectro2 n) : List (Literal n) → Option (Literal n) :=
  fun ls => ls.foldl (fun acc l => match acc with
    | none => some l
    | some m => if custoDoRetorno φ S l < custoDoRetorno φ S m then some l else some m) none

/-- As limpas de uma cláusula morta contra o espectro. -/
def limpasDe {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) : List (Literal n) :=
  C.filter (fun l => retornoUtil S l && !condenadaNoCampo φ S l)

/-- **O laço com a poda**: a morte registra a melhor limpa e empilha o ponto de escolha; o detector do
retorno-silêncio dispara a revisão para a próxima porta limpa do ponto mais recente com portas. -/
def lacoComPoda {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x, _ => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x, pilha =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      match primeiraSemPar φ w with
      | none => (none, S)
      | some C =>
        match limpasDe φ S C with
        | [] =>
          match pilha with
          | [] => (none, S)
          | (S', restantes) :: pilha' =>
            match oMelhorDe φ S' restantes with
            | some r =>
              lacoComPoda φ fuel (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])
                (ressurreicaoConstrutiva (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)]))
                ((S', restantes.filter (fun q => !((q.var == r.var) && (q.pos == r.pos)))) :: pilha')
            | none =>
              lacoComPoda φ fuel S' (ressurreicaoConstrutiva S') pilha'
        | limpas =>
          match oMelhorDe φ S limpas with
          | some l =>
            lacoComPoda φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
              (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
              ((S, limpas.filter (fun q => !((q.var == l.var) && (q.pos == l.pos)))) :: pilha)
          | none => (none, S)

/-- O processo com a poda: o campo fala o fecho; o laço com a poda corre da pilha vazia. -/
def processoComPoda {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPoda φ fuel S₀ (ressurreicaoConstrutiva S₀) []

-- os três muros
#eval (processoComPoda phiTrap 10 (fun _ => false : Fin 4 → Bool)).1.isSome
#eval (processoComPoda phiCE 10 (fun _ => false : Fin 3 → Bool)).1.isSome
#eval (processoComPoda phiFofa2 10 (fun _ => false : Fin 3 → Bool)).1.isSome
-- a sanidade
#eval (processoComPoda phiFofa 10 (fun _ => false : Fin 2 → Bool)).1.isSome
#eval (processoComPoda ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 10 (fun _ => false : Fin 1 → Bool)).1.isSome
#eval (processoComPoda phiCadeia 10 (fun _ => false : Fin 3 → Bool)).1.isSome
