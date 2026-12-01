import AFamiliaProfunda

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
open TGLExt.AFamiliaProfunda

/-- O laço com a poda e o livro da memória: o quarto componente do estado é o registro global das portas
tentadas — só cresce. -/
def lacoComPodaM {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) → List (Literal n) →
      (Option (Fin n → Bool)) × Espectro2 n × List (Literal n)
  | 0, S, x, _, mem => (if custoCNF φ x = 0 then some x else none, S, mem)
  | fuel + 1, S, x, pilha, mem =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S, mem)
    else
      match primeiraSemPar φ w with
      | none => (none, S, mem)
      | some C =>
        match limpasDe φ S C with
        | [] =>
          match pilha with
          | [] => (none, S, mem)
          | (S', restantes) :: pilha' =>
            match oMelhorDe φ S' restantes with
            | some r =>
              lacoComPodaM φ fuel (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])
                (ressurreicaoConstrutiva (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)]))
                ((S', restantes.filter (fun q => !mesmaLiteral q r)) :: pilha') (r :: mem)
            | none =>
              lacoComPodaM φ fuel S' (ressurreicaoConstrutiva S') pilha' mem
        | limpas =>
          match oMelhorDe φ S limpas with
          | some l =>
            lacoComPodaM φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
              (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
              ((S, limpas.filter (fun q => !mesmaLiteral q l)) :: pilha) (l :: mem)
          | none => (none, S, mem)

def processoComPodaM {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPodaM φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []

-- o tamanho do livro ao fim, nos muros e na família profunda
#eval (processoComPodaM phiTrap 12 (fun _ => false : Fin 4 → Bool)).2.2.length
#eval (processoComPodaM phiTrap2 20 (fun _ => false : Fin 6 → Bool)).2.2.length
#eval (processoComPodaM phiTrap3 30 (fun _ => false : Fin 8 → Bool)).2.2.length
#eval (processoComPodaM phiCE 12 (fun _ => false : Fin 3 → Bool)).2.2.length
#eval (processoComPodaM phiFofa2 12 (fun _ => false : Fin 3 → Bool)).2.2.length
#eval (processoComPodaM phiFofa 12 (fun _ => false : Fin 2 → Bool)).2.2.length
