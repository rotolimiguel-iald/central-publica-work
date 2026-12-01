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

example {n : ℕ} (φ : CNF n) (f : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n)) :
    ((lacoComPodaM φ (f+1) S x pilha mem).2.2).length ≥ mem.length := by
  unfold lacoComPodaM
  dsimp only []
  split
  · simp
  · split
    · simp
    · split
      · split
        · simp
        · split
          · trace_state
            simp
          · trace_state
            simp
      · split
        · trace_state
          simp
        · simp
