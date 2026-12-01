import OAlgoritmoPenP

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte4
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno TGLExt.AMedidaDaArvore
open TGLExt.AFamiliaProfunda TGLExt.ADescidaPinadaEmMemoria

/-- O conteúdo do espectro na variável: o valor que o espectro fixa nela, se fixa. (O ponto da doutrina
é o conteúdo, não a ordem do registro.) -/
def conteudoDe {n : ℕ} (S : Espectro2 n) (j : Fin n) : Option (ZMod 2) :=
  (S.find? (fun e => e.1 j)).map Prod.snd

/-- O mesmo ponto: os dois espectros fixam o mesmo conteúdo. -/
def mesmoPonto {n : ℕ} (S₁ S₂ : Espectro2 n) : Bool :=
  (List.finRange n).all (fun j => decide (conteudoDe S₁ j = conteudoDe S₂ j))

/-- O livro consultado: a porta foi tentada no ponto. -/
def tentadaNoPonto {n : ℕ} (livro : List (Espectro2 n × Literal n)) (S : Espectro2 n) (l : Literal n) :
    Bool :=
  livro.any (fun p => mesmoPonto p.1 S && mesmaLiteral p.2 l)

/-- As portas novas do ponto: as limpas que o livro não registra no ponto. -/
def limpasNoveisDe {n : ℕ} (φ : CNF n) (livro : List (Espectro2 n × Literal n)) (S : Espectro2 n)
    (C : Clausula n) : List (Literal n) :=
  (limpasDe φ S C).filter (fun l => !tentadaNoPonto livro S l)

/-- [DEF] **O LAÇO COM O LIVRO CONSULTADO**: a pilha é só de pontos; as portas moram no livro. A morte
registra a porta nova do ponto e empilha o ponto; o detector dispara a subida ao ponto mais recente; de
volta ao ponto, as portas tentadas já não aparecem — nenhuma porta se tenta duas vezes no mesmo ponto. -/
def lacoComLivro {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n) → List (Espectro2 n × Literal n) →
      (Option (Fin n → Bool)) × Espectro2 n × List (Espectro2 n × Literal n)
  | 0, S, x, _, livro => (if custoCNF φ x = 0 then some x else none, S, livro)
  | fuel + 1, S, x, pilha, livro =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S, livro)
    else
      match primeiraSemPar φ w with
      | none => (none, S, livro)
      | some C =>
        match limpasNoveisDe φ livro S C with
        | [] =>
          match pilha with
          | [] => (none, S, livro)
          | S' :: pilha' => lacoComLivro φ fuel S' (ressurreicaoConstrutiva S') pilha' livro
        | limpasNovas =>
          match oMelhorDe φ S limpasNovas with
          | some l =>
            lacoComLivro φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
              (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
              (S :: pilha) ((S, l) :: livro)
          | none => (none, S, livro)

/-- [DEF] O processo com o livro consultado. -/
def processoComLivro {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComLivro φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []

-- a medida: os muros, a família, a sanidade, a honestidade — a máquina do livro decide igual?
#eval (processoComLivro phiTrap 12 (fun _ => false)).1.isSome
#eval (processoComLivro phiCE 12 (fun _ => false)).1.isSome
#eval (processoComLivro phiFofa2 12 (fun _ => false)).1.isSome
#eval (processoComLivro phiTrap2 20 (fun _ => false)).1.isSome
#eval (processoComLivro phiTrap3 30 (fun _ => false)).1.isSome
#eval (processoComLivro phiCadeia 12 (fun _ => false)).1.isSome
#eval (processoComLivro phiFofa 12 (fun _ => false)).1.isSome
#eval (processoComLivro ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1

-- a Fintype do universo das imagens existe?
#eval Fintype.card (Fin 3 → Option (ZMod 2))
#eval Fintype.card ((Fin 3 → Option (ZMod 2)) × (Fin 3 × Bool))
