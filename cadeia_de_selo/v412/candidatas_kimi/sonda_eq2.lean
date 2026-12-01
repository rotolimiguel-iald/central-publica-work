import AFamiliaProfunda
open TGLExt.AFamiliaProfunda TGLExt.AMedidaDaArvore TGLExt.APodaFechaOContorno TGLExt.AContagemDaTensaoMinima
open TGLExt.ATensaoMinima TGLExt.OCustoDoProcesso TGLExt.AMontagemFinal TGLExt.AContagemDaTensao
open TGLExt.OFechoDoCampo TGLExt.OCampoFalaPrimeiro TGLExt.OSinalDeRetorno TGLExt.ATensaoFundamental
open TGLExt.TraducaoTuring
-- o lacoComPodaM está definido na sonda_memoria; redefino aqui mínimo para sondar as equações
def lacoComPodaM2 {n : ℕ} (φ : CNF n) :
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
              lacoComPodaM2 φ fuel (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])
                (ressurreicaoConstrutiva (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)]))
                ((S', restantes.filter (fun q => !mesmaLiteral q r)) :: pilha') (r :: mem)
            | none =>
              lacoComPodaM2 φ fuel S' (ressurreicaoConstrutiva S') pilha' mem
        | limpas =>
          match oMelhorDe φ S limpas with
          | some l =>
            lacoComPodaM2 φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
              (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
              ((S, limpas.filter (fun q => !mesmaLiteral q l)) :: pilha) (l :: mem)
          | none => (none, S, mem)
#check @lacoComPodaM2.eq_1
#check @lacoComPodaM2.eq_2
#check @lacoComPodaM2.eq_def
