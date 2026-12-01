import APodaFechaOContorno

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# SONDA — o ciclo da poda: o morto que não fica morto

[do Kimi, 26/11/2026 — a suspeita medida antes da pedra]

## A suspeita

No laço com poda (`APodaFechaOContorno.lacoComPoda`), quando o detector dispara e a entrada do topo da
pilha tem `restantes = []`, o ramo `none` do `oMelhorDe` **retorna ao espectro S' sem a entrada** — e o
laço re-explora S' do zero: as portas limpas são recomputadas frescas, a mesma porta é escolhida de novo,
e a mesma subárvore morta é revisitada. Se essa configuração existe, o laço CICLA: gasta combustível sem
progresso, e uma fórmula SATISFAZÍVEL pode não ecoar — a fome de combustível, não a ausência da luz.

## A medida

Procuramos uma testemunha: φ sobre 3 variáveis, SAT na força bruta, mas `(processoComPoda φ 60).1 = none`.
-/

namespace TGLExt.SondaCicloDaPoda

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

/-- As literais sobre 3 variáveis. -/
def lits3 : List (Literal 3) := (List.finRange 3).flatMap (fun v => [⟨v, false⟩, ⟨v, true⟩])

/-- O poço de cláusulas sobre 3 variáveis: unitárias, pares de variáveis distintas, e as 8 triplas. -/
def pool3 : List (Clausula 3) :=
  let uns := lits3.map (fun l => [l])
  let duas := lits3.flatMap (fun a => lits3.filterMap (fun b =>
    if a.var == b.var then none else some [a, b]))
  let tres := [false, true].flatMap (fun s0 => [false, true].flatMap (fun s1 =>
    [false, true].map (fun s2 =>
      ([⟨⟨0, by decide⟩, s0⟩, ⟨⟨1, by decide⟩, s1⟩, ⟨⟨2, by decide⟩, s2⟩] : Clausula 3))))
  uns ++ duas ++ tres

/-- A fórmula de índice c com k cláusulas (dígitos de c na base do poço). -/
def formulaDe (k c : ℕ) : CNF 3 :=
  (List.range k).map (fun j => pool3[(c / pool3.length ^ j) % pool3.length]!)

/-- Impressão da fórmula (a sonda precisa de Repr). -/
def litStr (l : Literal 3) : String := (if l.pos then "+" else "-") ++ toString l.var.val
def clStr (C : Clausula 3) : String := String.intercalate "∨" (C.map litStr)
def frmStr (φ : CNF 3) : String := String.intercalate " ∧ " (φ.map (fun C => "(" ++ clStr C ++ ")"))

/-- A procura: a primeira fórmula de k cláusulas, SAT na força bruta, que NÃO ecoa com o combustível
dado — a testemunha da fome (o ciclo). Devolve o índice e a fórmula impressa. -/
def procuraCiclo (k fuel limite : ℕ) : Option (ℕ × String) :=
  (List.range limite).findSome? (fun c =>
    let φ := formulaDe k c
    if satBruto φ && !(processoComPoda φ fuel (fun _ => false)).1.isSome then some (c, frmStr φ)
    else none)

/-- Controle de sanidade: quantas fórmulas SAT ecoam (a maioria deve ecoar). -/
def contaEcos (k fuel limite : ℕ) : ℕ × ℕ :=
  (List.range limite).foldl (fun (acc : ℕ × ℕ) c =>
    let φ := formulaDe k c
    if satBruto φ then
      if (processoComPoda φ fuel (fun _ => false)).1.isSome then (acc.1 + 1, acc.2) else (acc.1, acc.2 + 1)
    else acc) (0, 0)

#eval pool3.length
#eval procuraCiclo 4 60 4000
#eval contaEcos 4 60 4000

end TGLExt.SondaCicloDaPoda
