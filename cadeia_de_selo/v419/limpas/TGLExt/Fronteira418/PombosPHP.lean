import TGLExt.Fronteira418.PombosReconhecimento

/-!
# A família tipada dos pombos, com a diagonal, pelo produto finito

Cada variável de `Fin (p·b)` é o par `(i,j)` por `finProdFinEquiv`: o pombo
`i` ocupa o buraco `j`. A fórmula contém um bloco positivo por pombo e os pares negativos ordenados dentro de cada buraco,
inclusive o par diagonal de cada variável consigo mesma: com a diagonal, a família não é a casa dos
pombos de Haken, que está tipada à parte (`phpVerdadeira`). Com `b < p`, o certificado é
construído, o reconhecedor booleano passa e a máquina do poço executa o bit.

A ordem de ambos os pares negativos está incluída, como pede o certificado.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by
  cases a with
  | mk i s =>
    cases b with
    | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)

/-- A variável do pombo `i` no buraco `j`. -/
def varPHP {p b : ℕ} (i : Fin p) (j : Fin b) : Fin (p * b) :=
  finProdFinEquiv (i, j)

/-- O buraco de uma variável. -/
def compPHP {p b : ℕ} (x : Fin (p * b)) : Fin b :=
  (finProdFinEquiv.symm x).2

/-- O bloco positivo do pombo `i`: algum buraco tem de ser ocupado. -/
def blocoPHP {p b : ℕ} (i : Fin p) : Clausula (p * b) :=
  List.ofFn fun j : Fin b => ⟨varPHP i j, true⟩

/-- O par negativo: duas variáveis não podem ser verdadeiras juntas. -/
def parNegativoPHP {p b : ℕ} (u v : Fin (p * b)) : Clausula (p * b) :=
  [⟨u, false⟩, ⟨v, false⟩]

/-- A família tipada: blocos positivos e todos os pares negativos dentro de cada buraco,
inclusive o par diagonal de cada variável consigo mesma; não é a casa dos pombos de Haken
(`phpVerdadeira`). -/
def phpCNF (p b : ℕ) : CNF (p * b) :=
  (List.ofFn fun i : Fin p => blocoPHP i) ++
    (((List.finRange (p * b)) ×ˢ (List.finRange (p * b))).filterMap fun uv =>
      if compPHP uv.1 = compPHP uv.2 then some (parNegativoPHP uv.1 uv.2) else none)

/-- O certificado da família PHP, construído da própria fórmula. -/
def certificadoPHP (p b : ℕ) (h : b < p) : CertificadoPombo (phpCNF p b) := {
  p := p
  b := b
  bloco := blocoPHP
  comp := compPHP
  mem := by
    intro i
    unfold phpCNF
    rw [List.mem_append]
    exact Or.inl (List.mem_ofFn.mpr ⟨i, rfl⟩)
  positivo := by
    intro i l hl
    obtain ⟨j, rfl⟩ := List.mem_ofFn.mp hl
    rfl
  disj := by
    intro i j l hl l' hl' hvar
    obtain ⟨a, rfl⟩ := List.mem_ofFn.mp hl
    obtain ⟨a', rfl⟩ := List.mem_ofFn.mp hl'
    change finProdFinEquiv (i, a) = finProdFinEquiv (j, a') at hvar
    have hpair : (i, a) = (j, a') := finProdFinEquiv.injective hvar
    exact congrArg Prod.fst hpair
  neg := by
    intro u v _ hcomp
    unfold phpCNF
    rw [List.mem_append]
    refine Or.inr (List.mem_filterMap.mpr ⟨(u, v), ?_, ?_⟩)
    · exact List.mem_product.mpr ⟨List.mem_finRange u, List.mem_finRange v⟩
    · simp [hcomp, parNegativoPHP]
  menor := h
}

/-- O reconhecedor booleano da família PHP passa. -/
theorem validaPHP (p b : ℕ) (h : b < p) :
    validaCertificado (phpCNF p b) p b blocoPHP compPHP = true :=
  valido_de_certificado (phpCNF p b) (certificadoPHP p b h)

/-- A família tipada com menos buracos que pombos não tem Nome. -/
theorem php_sem_nome (p b : ℕ) (h : b < p) : ¬ SAT (phpCNF p b) :=
  pombo_sem_nome (phpCNF p b) (certificadoPHP p b h)

/-- O bit público da família tipada com `b < p` é falso. -/
theorem decideSAT_php (p b : ℕ) (h : b < p) :
    decideSAT (aFormulaNaFita (phpCNF p b)) = false :=
  decideSAT_pombo_false (phpCNF p b) (certificadoPHP p b h)

/-- A máquina real do poço, lendo os `p + b` símbolos do poço (não a fórmula), escreve, com `b < p`, o bit da família tipada em tempo linear no número de símbolos; a ponte com a codificação da fita fica fora do enunciado. -/
theorem php_no_poco_execucao (p b : ℕ) (h : b < p) :
    ∃ k : ℕ, ∃ c : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ,
      HaltsInSteps finTM2_Poco (initCfg finTM2_Poco (tokensPoco p b)) c k ∧
      c.stk PocoK.saida = codificaSaida (decideSAT (aFormulaNaFita (phpCNF p b))) ∧
      1 ≤ k ∧ k ≤ pocoPoly.eval (tokensPoco p b).length :=
  pombo_no_poco_execucao (phpCNF p b) (certificadoPHP p b h)

/-- O tamanho da palavra do poço é `p + b`. -/
theorem tokensPHP_length (p b : ℕ) : (tokensPoco p b).length = p + b := by
  simp [tokensPoco, tokensPombos, tokensBuracos]

/-- O prazo explícito da família PHP: `2·(p+b)+3`. -/
theorem php_prazo_explicito (p b : ℕ) :
    pocoPoly.eval (tokensPoco p b).length = 2 * (p + b) + 3 := by
  simp [pocoPoly, tokensPHP_length]

end Fronteira418

