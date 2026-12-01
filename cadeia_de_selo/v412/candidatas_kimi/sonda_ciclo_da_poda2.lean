import APodaFechaOContorno

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# SONDA 2 — o ciclo da poda em 4 variáveis (busca larga)

[do Kimi, 26/11/2026 — a busca alargada depois do 0/2136 em 3 variáveis]

A suspeita: o ramo `none` do `oMelhorDe` no pop (entrada esgotada) devolve o processo ao espectro S'
sem a entrada — o nó reabre, a mesma porta é escolhida, a mesma subárvore morta é revisitada: o ciclo.
Em 3 variáveis e 4 cláusulas a configuração não apareceu (0/2136). Agora 4 variáveis, 5–6 cláusulas,
passo largo sobre o espaço de fórmulas.
-/

namespace TGLExt.SondaCicloDaPoda2

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno

/-- Todos os pontos do cubo n-dimensional. -/
def pontosDe : (n : ℕ) → List (Fin n → Bool)
  | 0 => [fun j => j.elim0]
  | n + 1 => (pontosDe n).flatMap (fun f => [Fin.cons false f, Fin.cons true f])

/-- SAT por força bruta. -/
def satBruto {n : ℕ} (φ : CNF n) : Bool := (pontosDe n).any (fun x => custoCNF φ x = 0)

/-- As literais sobre 4 variáveis. -/
def lits4 : List (Literal 4) := (List.finRange 4).flatMap (fun v => [⟨v, false⟩, ⟨v, true⟩])

/-- Subconjuntos de variáveis de tamanho k (como listas de literais-base). -/
def subVars : List (List (Fin 4)) :=
  [[⟨0, by decide⟩, ⟨1, by decide⟩], [⟨0, by decide⟩, ⟨2, by decide⟩],
   [⟨0, by decide⟩, ⟨3, by decide⟩], [⟨1, by decide⟩, ⟨2, by decide⟩],
   [⟨1, by decide⟩, ⟨3, by decide⟩], [⟨2, by decide⟩, ⟨3, by decide⟩],
   [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩],
   [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨3, by decide⟩],
   [⟨0, by decide⟩, ⟨2, by decide⟩, ⟨3, by decide⟩],
   [⟨1, by decide⟩, ⟨2, by decide⟩, ⟨3, by decide⟩],
   [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩, ⟨3, by decide⟩]]

/-- As atribuições de sinal sobre uma lista de variáveis. -/
def sinais : (vs : List (Fin 4)) → List (Clausula 4)
  | [] => [[]]
  | v :: vs => (sinais vs).flatMap (fun C => [⟨v, false⟩ :: C, ⟨v, true⟩ :: C])

/-- O poço de cláusulas sobre 4 variáveis: pares, triplas e quádruplas de variáveis distintas. -/
def pool4 : List (Clausula 4) := subVars.flatMap sinais

/-- A fórmula de índice c com k cláusulas (dígitos de c na base do poço). -/
def formulaDe (k c : ℕ) : CNF 4 :=
  (List.range k).map (fun j => pool4[(c / pool4.length ^ j) % pool4.length]!)

/-- Impressão. -/
def litStr (l : Literal 4) : String := (if l.pos then "+" else "-") ++ toString l.var.val
def frmStr (φ : CNF 4) : String :=
  String.intercalate " ∧ " (φ.map (fun C => "(" ++ String.intercalate "∨" (C.map litStr) ++ ")"))

/-- A procura com passo largo: SAT na força bruta e NÃO ecoa com o combustível dado. -/
def procuraCiclo (k fuel salto amostras : ℕ) : Option (ℕ × String) :=
  (List.range amostras).findSome? (fun i =>
    let c := i * salto
    let φ := formulaDe k c
    if satBruto φ && !(processoComPoda φ fuel (fun _ => false)).1.isSome then some (c, frmStr φ)
    else none)

/-- Controle: (SAT que ecoam, SAT que calam). -/
def contaEcos (k fuel salto amostras : ℕ) : ℕ × ℕ :=
  (List.range amostras).foldl (fun (acc : ℕ × ℕ) i =>
    let φ := formulaDe k (i * salto)
    if satBruto φ then
      if (processoComPoda φ fuel (fun _ => false)).1.isSome then (acc.1 + 1, acc.2) else (acc.1, acc.2 + 1)
    else acc) (0, 0)

#eval pool4.length
#eval procuraCiclo 5 80 104729 30000
#eval contaEcos 5 80 104729 30000

end TGLExt.SondaCicloDaPoda2
