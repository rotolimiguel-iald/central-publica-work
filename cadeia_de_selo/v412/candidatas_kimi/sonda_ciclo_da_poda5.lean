import sonda_ciclo_da_poda4

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

namespace TGLExt.SondaCicloDaPoda5

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno
open TGLExt.SondaCicloDaPoda4

/-- O conteúdo do espectro na variável. -/
def conteudoDe {n : ℕ} (S : Espectro2 n) (j : Fin n) : Option (ZMod 2) :=
  (S.find? (fun e => e.1 j)).map Prod.snd
def mesmoPonto {n : ℕ} (S₁ S₂ : Espectro2 n) : Bool :=
  (List.finRange n).all (fun j => decide (conteudoDe S₁ j = conteudoDe S₂ j))
def mesmasPortas {n : ℕ} : List (Literal n) → List (Literal n) → Bool
  | [], [] => true
  | a :: as, b :: bs => mesmaLiteral a b && mesmasPortas as bs
  | _, _ => false
def mesmaPilha {n : ℕ} : List (Espectro2 n × List (Literal n)) →
    List (Espectro2 n × List (Literal n)) → Bool
  | [], [] => true
  | (S₁, D₁) :: p₁, (S₂, D₂) :: p₂ => mesmoPonto S₁ S₂ && mesmasPortas D₁ D₂ && mesmaPilha p₁ p₂
  | _, _ => false
def mesmoEstado {n : ℕ} (e₁ e₂ : Espectro2 n × List (Espectro2 n × List (Literal n))) : Bool :=
  mesmoPonto e₁.1 e₂.1 && mesmaPilha e₁.2 e₂.2

/-- O laço velho com detecção (a repetição do estado = o ciclo). -/
def lacoComDeteccao {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      List (Espectro2 n × List (Espectro2 n × List (Literal n))) → Bool
  | 0, _, _, _, _ => false
  | fuel + 1, S, x, pilha, vistos =>
    if vistos.any (fun e => mesmoEstado e (S, pilha)) then true
    else
      let vistos' := (S, pilha) :: vistos
      let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
      if custoCNF φ w = 0 then false
      else
        match primeiraSemPar φ w with
        | none => false
        | some C =>
          match limpasDe φ S C with
          | [] =>
            match pilha with
            | [] => false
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
            | none => false

def detectaCiclo {n : ℕ} (φ : CNF n) (fuel : ℕ) : Bool :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComDeteccao φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []

-- o combustível mínimo do ciclo na testemunha
#eval (detectaCiclo phiCicloDaPoda 8, detectaCiclo phiCicloDaPoda 12, detectaCiclo phiCicloDaPoda 16,
    detectaCiclo phiCicloDaPoda 20, detectaCiclo phiCicloDaPoda 24, detectaCiclo phiCicloDaPoda 30)
-- a cura: o silêncio do laço definitivo, estável
#eval ((processoComPodaDefinitivo phiCicloDaPoda 6 (fun _ => false)).1.isSome,
    (processoComPodaDefinitivo phiCicloDaPoda 12 (fun _ => false)).1.isSome)

end TGLExt.SondaCicloDaPoda5
