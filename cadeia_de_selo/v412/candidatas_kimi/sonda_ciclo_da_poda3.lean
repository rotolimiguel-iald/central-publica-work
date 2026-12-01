import APodaFechaOContorno

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# SONDA 3 — o detector do ciclo: o estado (S, pilha) que se repete

[do Kimi, 26/11/2026 — a suspeita medida diretamente no estado]

O ramo `none` do `oMelhorDe` no pop da `lacoComPoda` (entrada com `restantes = []`) devolve o processo
ao espectro S' sem a entrada: o nó reabre e a mesma porta pode ser escolhida de novo — o estado
(espectro corrente, pilha) se repetiria para sempre. Esta sonda corre o laço com uma lista de estados
visitados e dispara se o estado se repetir. A repetição é o ciclo, visível tanto em SAT quanto em
UNSAT (diferente da fome, que só se mede em SAT).
-/

namespace TGLExt.SondaCicloDaPoda3

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno

/-- O conteúdo do espectro na variável (o ponto da doutrina é o conteúdo, não a ordem do registro). -/
def conteudoDe {n : ℕ} (S : Espectro2 n) (j : Fin n) : Option (ZMod 2) :=
  (S.find? (fun e => e.1 j)).map Prod.snd

/-- O mesmo ponto: os dois espectros fixam o mesmo conteúdo. -/
def mesmoPonto {n : ℕ} (S₁ S₂ : Espectro2 n) : Bool :=
  (List.finRange n).all (fun j => decide (conteudoDe S₁ j = conteudoDe S₂ j))

/-- A mesma lista de literais. -/
def mesmasPortas {n : ℕ} : List (Literal n) → List (Literal n) → Bool
  | [], [] => true
  | a :: as, b :: bs => mesmaLiteral a b && mesmasPortas as bs
  | _, _ => false

/-- A mesma pilha (por conteúdo dos espectros e portas). -/
def mesmaPilha {n : ℕ} : List (Espectro2 n × List (Literal n)) →
    List (Espectro2 n × List (Literal n)) → Bool
  | [], [] => true
  | (S₁, D₁) :: p₁, (S₂, D₂) :: p₂ => mesmoPonto S₁ S₂ && mesmasPortas D₁ D₂ && mesmaPilha p₁ p₂
  | _, _ => false

/-- O estado do laço com poda: o espectro corrente e a pilha. -/
def EstadoPoda {n : ℕ} (φ : CNF n) := Espectro2 n × List (Espectro2 n × List (Literal n))

/-- O mesmo estado. -/
def mesmoEstado {n : ℕ} (e₁ e₂ : Espectro2 n × List (Espectro2 n × List (Literal n))) : Bool :=
  mesmoPonto e₁.1 e₂.1 && mesmaPilha e₁.2 e₂.2

/-- ★ O LAÇO COM DETECÇÃO: corre a `lacoComPoda` registrando os estados; devolve `true` no primeiro
componente se um estado se repetir (o ciclo), junto com a resposta do laço até ali. -/
def lacoComDeteccao {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      List (Espectro2 n × List (Espectro2 n × List (Literal n))) →
      Bool × (Option (Fin n → Bool))
  | 0, S, x, _, _ => (false, if custoCNF φ x = 0 then some x else none)
  | fuel + 1, S, x, pilha, vistos =>
    if vistos.any (fun e => mesmoEstado e (S, pilha)) then (true, none)
    else
      let vistos' := (S, pilha) :: vistos
      let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
      if custoCNF φ w = 0 then (false, some w)
      else
        match primeiraSemPar φ w with
        | none => (false, none)
        | some C =>
          match limpasDe φ S C with
          | [] =>
            match pilha with
            | [] => (false, none)
            | (S', restantes) :: pilha' =>
              match oMelhorDe φ S' restantes with
              | some r =>
                lacoComDeteccao φ fuel (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])
                  (ressurreicaoConstrutiva (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)]))
                  ((S', restantes.filter (fun q => !mesmaLiteral q r)) :: pilha') vistos'
              | none =>
                lacoComDeteccao φ fuel S' (ressurreicaoConstrutiva S') pilha' vistos'
          | limpas =>
            match oMelhorDe φ S limpas with
            | some l =>
              lacoComDeteccao φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
                (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
                ((S, limpas.filter (fun q => !mesmaLiteral q l)) :: pilha) vistos'
            | none => (false, none)

/-- O processo com detecção. -/
def processoComDeteccao {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    Bool × (Option (Fin n → Bool)) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComDeteccao φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []

/-- Todos os pontos do cubo. -/
def pontosDe : (n : ℕ) → List (Fin n → Bool)
  | 0 => [fun j => j.elim0]
  | n + 1 => (pontosDe n).flatMap (fun f => [Fin.cons false f, Fin.cons true f])

/-- SAT por força bruta. -/
def satBruto {n : ℕ} (φ : CNF n) : Bool := (pontosDe n).any (fun x => custoCNF φ x = 0)

/-- O poço sobre 3 variáveis. -/
def lits3 : List (Literal 3) := (List.finRange 3).flatMap (fun v => [⟨v, false⟩, ⟨v, true⟩])
def pool3 : List (Clausula 3) :=
  let uns := lits3.map (fun l => [l])
  let duas := lits3.flatMap (fun a => lits3.filterMap (fun b =>
    if a.var == b.var then none else some [a, b]))
  let tres := [false, true].flatMap (fun s0 => [false, true].flatMap (fun s1 =>
    [false, true].map (fun s2 =>
      ([⟨⟨0, by decide⟩, s0⟩, ⟨⟨1, by decide⟩, s1⟩, ⟨⟨2, by decide⟩, s2⟩] : Clausula 3))))
  uns ++ duas ++ tres

/-- O poço sobre 4 variáveis. -/
def subVars : List (List (Fin 4)) :=
  [[⟨0, by decide⟩, ⟨1, by decide⟩], [⟨0, by decide⟩, ⟨2, by decide⟩],
   [⟨0, by decide⟩, ⟨3, by decide⟩], [⟨1, by decide⟩, ⟨2, by decide⟩],
   [⟨1, by decide⟩, ⟨3, by decide⟩], [⟨2, by decide⟩, ⟨3, by decide⟩],
   [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩],
   [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨3, by decide⟩],
   [⟨0, by decide⟩, ⟨2, by decide⟩, ⟨3, by decide⟩],
   [⟨1, by decide⟩, ⟨2, by decide⟩, ⟨3, by decide⟩],
   [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩, ⟨3, by decide⟩]]
def sinais : (vs : List (Fin 4)) → List (Clausula 4)
  | [] => [[]]
  | v :: vs => (sinais vs).flatMap (fun C => [⟨v, false⟩ :: C, ⟨v, true⟩ :: C])
def pool4 : List (Clausula 4) := subVars.flatMap sinais

def formulaDe3 (k c : ℕ) : CNF 3 := (List.range k).map (fun j => pool3[(c / pool3.length ^ j) % pool3.length]!)
def formulaDe4 (k c : ℕ) : CNF 4 := (List.range k).map (fun j => pool4[(c / pool4.length ^ j) % pool4.length]!)

/-- A procura do ciclo (qualquer fórmula, SAT ou não): devolve (índice, é SAT) da primeira que repete
estado. -/
def procuraCiclo3 (k fuel salto amostras : ℕ) : Option (ℕ × Bool) :=
  (List.range amostras).findSome? (fun i =>
    let c := i * salto
    let φ := formulaDe3 k c
    if (processoComDeteccao φ fuel (fun _ => false)).1 then some (c, satBruto φ) else none)

def procuraCiclo4 (k fuel salto amostras : ℕ) : Option (ℕ × Bool) :=
  (List.range amostras).findSome? (fun i =>
    let c := i * salto
    let φ := formulaDe4 k c
    if (processoComDeteccao φ fuel (fun _ => false)).1 then some (c, satBruto φ) else none)

#eval procuraCiclo3 4 200 1 50000
#eval procuraCiclo3 6 200 7 50000
#eval procuraCiclo4 5 200 104729 20000
#eval procuraCiclo4 7 200 104729 20000

end TGLExt.SondaCicloDaPoda3
