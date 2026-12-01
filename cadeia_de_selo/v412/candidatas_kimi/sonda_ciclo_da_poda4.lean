import APodaFechaOContorno

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# SONDA 4 — a testemunha do ciclo e a cura medida antes da pedra

[do Kimi, 26/11/2026]

A sonda 3 mediu o ciclo: a fórmula de índice 51317210 (4 variáveis, 7 cláusulas) repete o estado
(espectro, pilha) — o laço reabre o nó esgotado. Esta sonda imprime a testemunha e mede a cura: o laço
com a poda definitiva (a revisão que salta as entradas esgotadas — o morto fica morto) deve CALAR na
testemunha (ela é UNSAT) e seguir ecoando na bateria.
-/

namespace TGLExt.SondaCicloDaPoda4

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno

/-- O poço sobre 4 variáveis (o mesmo da sonda 2/3). -/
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
def formulaDe4 (k c : ℕ) : CNF 4 := (List.range k).map (fun j => pool4[(c / pool4.length ^ j) % pool4.length]!)

/-- A testemunha do ciclo (índice medido na sonda 3). -/
def phiCicloDaPoda : CNF 4 := formulaDe4 7 51317210

def litStr (l : Literal 4) : String := (if l.pos then "+" else "-") ++ toString l.var.val
def frmStr (φ : CNF 4) : String :=
  String.intercalate " ∧ " (φ.map (fun C => "(" ++ String.intercalate "∨" (C.map litStr) ++ ")"))

/-- Todos os pontos do cubo. -/
def pontosDe : (n : ℕ) → List (Fin n → Bool)
  | 0 => [fun j => j.elim0]
  | n + 1 => (pontosDe n).flatMap (fun f => [Fin.cons false f, Fin.cons true f])
def satBruto {n : ℕ} (φ : CNF n) : Bool := (pontosDe n).any (fun x => custoCNF φ x = 0)

/-- ★ A REVISÃO DEFINITIVA: caminha a pilha saltando as entradas esgotadas (o morto fica morto) até a
primeira com portas; devolve o espectro, a melhor porta e a pilha com a porta consumida. -/
def revisar {n : ℕ} (φ : CNF n) : List (Espectro2 n × List (Literal n)) →
    Option (Espectro2 n × Literal n × List (Espectro2 n × List (Literal n)))
  | [] => none
  | (S', []) :: pilha' => revisar φ pilha'
  | (S', r₀ :: restantes) :: pilha' =>
    match oMelhorDe φ S' (r₀ :: restantes) with
    | some r => some (S', r, (S', (r₀ :: restantes).filter (fun q => !mesmaLiteral q r)) :: pilha')
    | none => revisar φ pilha'

/-- ★ O LAÇO COM A PODA DEFINITIVA. -/
def lacoComPodaDefinitiva {n : ℕ} (φ : CNF n) :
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
          match revisar φ pilha with
          | none => (none, S)
          | some (S', r, pilha') =>
            lacoComPodaDefinitiva φ fuel (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])
              (ressurreicaoConstrutiva (S' ++ [(mascaraDeLiteral r, valorDeLiteral r)])) pilha'
        | limpas =>
          match oMelhorDe φ S limpas with
          | some l =>
            lacoComPodaDefinitiva φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
              (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
              ((S, limpas.filter (fun q => !mesmaLiteral q l)) :: pilha)
          | none => (none, S)

/-- O processo com a poda definitiva. -/
def processoComPodaDefinitivo {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPodaDefinitiva φ fuel S₀ (ressurreicaoConstrutiva S₀) []

-- A testemunha impressa e a sua natureza (UNSAT)
#eval (frmStr phiCicloDaPoda, satBruto phiCicloDaPoda)

-- A doença: o laço velho não ecoa nem cala direito — gasta o combustível (já detectado o ciclo).
-- A cura: o laço definitivo CALA na testemunha (UNSAT) — em combustível modesto.
#eval (processoComPodaDefinitivo phiCicloDaPoda 40 (fun _ => false)).1.isSome

-- A sanidade: os três muros e a bateria seguem ecoando; a insatisfazível pequena cala.
#eval ((processoComPodaDefinitivo phiTrap 12 (fun _ => false)).1.isSome,
    (processoComPodaDefinitivo phiCE 12 (fun _ => false)).1.isSome,
    (processoComPodaDefinitivo phiFofa2 12 (fun _ => false)).1.isSome)
#eval ((processoComPodaDefinitivo phiFofa 12 (fun _ => false)).1.isSome,
    (processoComPodaDefinitivo phiCadeia 12 (fun _ => false)).1.isSome,
    (processoComPodaDefinitivo ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1.isSome)

end TGLExt.SondaCicloDaPoda4
