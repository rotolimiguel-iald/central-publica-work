import ADescidaPinada

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A parede do passo ingênuo (camada ii, parte 1): a medida que corrige a dinâmica

[do Kimi, 23/11/2026, R0 — a medida da parede antes da ponte; a forma corrigida nomeada ao fim]

## De onde vem

A camada (i) (`ADescidaPinada`) nomeou os gates D, G, T. Ao atacar o gate D com a dinâmica mais ingênua fiel
ao escriba — parar na paz; senão virar o bit do primeiro literal da primeira cláusula sem par — a casa mede
a parede ANTES de propor a ponte. A regra da casa: a parede se mede, não se esconde.

## O que fica provado nesta camada

1. `parede_d_estrito_medida` — por `decide`, num contraexemplo concreto de duas variáveis: o passo ingênuo
   NÃO tem o gate D na forma estrita — há ponto com altura 1 cujo passo sobe para altura 2 (nem estaciona
   nem reduz: aumenta).
2. `parede_do_ciclo_medida` — por `decide`: na fórmula insatisfazível de duas cláusulas opostas, o passo
   ingênuo cicla entre dois pontos com altura 1, sem nunca estacionar — a descida sem espectro não termina.
3. ★ `o_gate_D_estrito_e_falso_para_o_passo_ingenuo` — a parede como teorema: o gate D estrito é falso para
   o passo ingênuo.
4. A forma corrigida, nomeada: `DinamicaComEspectro` (o passo vê o espectro — a leitura nunca desmente a
   leitura) e `gateDlinha` (D′: o gate D com o espectro no laço).

## O sentido da medida

A parede não falsifica a descida pinada: falsifica o passo que não carrega o que já foi lido. A doutrina do
operador já o dizia — o rastro da imagem é o neutrino, o gradiente — e a medida confirma: sem o espectro no
laço, o escriba cicla ou sobe. É por isso que a morte paga um bit e o espectro cresce: o estado da descida
é o espectro, não o ponto.

## O que NÃO se afirma

* Nada aqui prova os gates D′, G, T — a parede medida é o que força a forma corrigida, cuja prova é a
  camada seguinte.
* Nada sobre a natureza. O gate do Instituto segue de pé e nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AparedeDoPassoIngenuo

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada

variable {n : ℕ}

/-! ## O passo ingênuo -/

/-- [DEF] A primeira cláusula sem par (o escriba lê na ordem). -/
def primeiraSemPar {n : ℕ} (φ : CNF n) (x : Fin n → Bool) : Option (Clausula n) :=
  φ.find? fun C => ! satisfeita C x

/-- [DEF] O passo ingênuo: para na paz (nenhuma cláusula sem par); na cláusula vazia, estaciona (poço
imediato — a cláusula vazia não tem quem a sirva); senão vira o bit do primeiro literal da primeira
cláusula sem par. -/
def passoIngenuo {n : ℕ} (φ : CNF n) (x : Fin n → Bool) : Fin n → Bool :=
  match primeiraSemPar φ x with
  | none => x
  | some [] => x
  | some (l :: _) => virar l.var x

/-! ## Os contraexemplos medidos -/

/-- O ponto de dois bits. -/
def pt (b0 b1 : Bool) : Fin 2 → Bool := fun i => if i = 0 then b0 else b1

/-- A fórmula do contraexemplo do gate estrito: `x₀`; `¬x₀ ∨ x₁`; `¬x₀`. -/
def phiEx : CNF 2 := [[⟨0, true⟩], [⟨0, false⟩, ⟨1, true⟩], [⟨0, false⟩]]

/-- ★ A PAREDE DO GATE ESTRITO, MEDIDA: o ponto `(falso, falso)` tem altura 1; o passo ingênuo o leva à
altura 2 — nem estaciona nem reduz: aumenta. -/
theorem parede_d_estrito_medida :
    custoCNF phiEx (pt false false) = 1
      ∧ custoCNF phiEx (passoIngenuo phiEx (pt false false)) = 2 := by
  decide

/-- A fórmula do ciclo: `x₀` e `¬x₀` — insatisfazível. -/
def phiCiclo : CNF 2 := [[⟨0, true⟩], [⟨0, false⟩]]

/-- ★ A PAREDE DO CICLO, MEDIDA: o passo ingênuo troca `(falso, falso)` com `(verdadeiro, falso)`, os dois
com altura 1 — um ciclo de dois pontos, sem estacionamento: a descida sem espectro não termina. -/
theorem parede_do_ciclo_medida :
    passoIngenuo phiCiclo (pt false false) = pt true false
      ∧ passoIngenuo phiCiclo (pt true false) = pt false false
      ∧ custoCNF phiCiclo (pt false false) = 1
      ∧ custoCNF phiCiclo (pt true false) = 1 := by
  refine ⟨?_, ?_, by decide, by decide⟩ <;> funext i <;> fin_cases i <;> decide

/-- ★★ **O GATE D ESTRITO É FALSO PARA O PASSO INGÊNUO**: há fórmula e ponto, fora do veredito, em que o
passo nem estaciona nem reduz a altura. (A parede medida como teorema.) -/
theorem o_gate_D_estrito_e_falso_para_o_passo_ingenuo :
    ¬ (∀ (φ : CNF 2) (x : Fin 2 → Bool), custoCNF φ x ≠ 0 →
        passoIngenuo φ x = x ∨ custoCNF φ (passoIngenuo φ x) < custoCNF φ x) := by
  intro h
  obtain ⟨h1, h2⟩ := parede_d_estrito_medida
  have hz : custoCNF phiEx (pt false false) ≠ 0 := by omega
  cases h phiEx (pt false false) hz with
  | inl hp => rw [hp] at h2; omega
  | inr hd => omega

/-! ## A forma corrigida, nomeada -/

/-- [DEF] A dinâmica com o espectro no laço: o passo vê o que já foi lido. A parede medida força esta
forma: o estado da descida é o espectro, não o ponto — a leitura nunca desmente a leitura. -/
structure DinamicaComEspectro (n : ℕ) where
  passo : CNF n → Espectro n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro n → (Fin n → Bool)

/-- [DEF] O gate D na forma corrigida (D′): com o espectro no laço, fora do veredito o passo ou está
pinado ou reduz a altura — e como o espectro cresce a cada poço, os poços não se repetem (o crescimento é
o gate G, no contrato da camada (i)). -/
def gateDlinha {n : ℕ} (d : DinamicaComEspectro n) : Prop :=
  ∀ (φ : CNF n) (S : Espectro n) (x : Fin n → Bool),
    custoCNF φ x ≠ 0 → d.passo φ S x = x ∨ custoCNF φ (d.passo φ S x) < custoCNF φ x

end TGLExt.AparedeDoPassoIngenuo

#print axioms TGLExt.AparedeDoPassoIngenuo.parede_d_estrito_medida
#print axioms TGLExt.AparedeDoPassoIngenuo.parede_do_ciclo_medida
#print axioms TGLExt.AparedeDoPassoIngenuo.o_gate_D_estrito_e_falso_para_o_passo_ingenuo
