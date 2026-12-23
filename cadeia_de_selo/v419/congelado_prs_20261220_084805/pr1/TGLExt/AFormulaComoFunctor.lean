import TGLExt.ALigacaoComORelogio
import TGLExt.AParedeDaCota

/-!
# A fórmula como functor da máquina

Candidato da v418, fora do selo. Operador (17/12/2026): «Então a fórmula crua é sua própria codificação. Isso
significa que a fórmula é idempotente à máquina; a fórmula é seu functor». Regra dele: derivar antes de supor.

**Derivado.**

1. `ler_o_codigo_devolve_a_formula` e `codificar_e_ler_e_a_identidade`: a codificação da fita
   (`codificaSoFormula`) tem leitura de volta; codificar e ler dá a identidade.
2. `fita`: a leitura da fita como `Leitor` (idempotente): toda fita é levada ao código da fórmula que ela traz.
   `formula`: a fórmula crua como leitor, com leitura identidade (ela já é a sua leitura).
3. ★ `codifica : Transp formula fita`: a codificação guarda a leitura, isto é, é seta da categoria dos leitores
   de `AIALDComoFunctor`. `a_codificacao_e_idempotente`: a leitura da fita não move o código.
4. ★ `o_lido_da_fita_e_a_formula`: o functor `IALD` leva a codificação a uma bijeção entre o lido da fórmula e o
   lido da fita. A fórmula crua é a sua própria codificação, a menos dessa bijeção.

**Parede.** ★ `toda_resposta_e_transporte`: toda função das fórmulas nos bits, computável ou não, rápida ou
lenta, é seta da mesma categoria; a estrutura de functor não escolhe a resposta e não conta passos (como em
`ALigacaoComORelogio.o_leitor_esquece_o_relogio`). `o_relogio_nao_vem_do_functor`: `decideSAT` é seta, e
`AFronteira` é exatamente haver máquina de fita com relógio polinomial para ela.

`AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AFormulaComoFunctor

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- A fórmula crua. -/
abbrev Crua := List (List (ℕ × Bool))

open Classical in
/-- Ler de volta a fita: a fórmula cujo código ela é, se houver. -/
noncomputable def decodifica (s : List Simbolo) : Option Crua :=
  if h : ∃ f, codificaSoFormula f = s then some h.choose else none

theorem ler_o_codigo_devolve_a_formula (f : Crua) : decodifica (codificaSoFormula f) = some f := by
  have h : ∃ g, codificaSoFormula g = codificaSoFormula f := ⟨f, rfl⟩
  unfold decodifica
  rw [dif_pos h]
  exact congrArg some (codificaSoFormula_injetiva h.choose_spec)

/-- A fórmula que a fita traz (a vazia, se não traz nenhuma). -/
noncomputable def projeta (s : List Simbolo) : Crua := (decodifica s).getD []

/-- ★ Codificar e ler de volta é a identidade. -/
theorem codificar_e_ler_e_a_identidade (f : Crua) : projeta (codificaSoFormula f) = f := by
  simp [projeta, ler_o_codigo_devolve_a_formula]

/-- A leitura da fita, como leitor idempotente. -/
noncomputable def fita : AIALDComoFunctor.Leitor :=
  ⟨List Simbolo, fun s => codificaSoFormula (projeta s),
    fun s => by simp only [codificar_e_ler_e_a_identidade]⟩

/-- A fórmula crua, já lida. -/
def formula : AIALDComoFunctor.Leitor := ⟨Crua, fun f => f, fun _ => rfl⟩

/-- Os bits da resposta, já lidos. -/
def bits : AIALDComoFunctor.Leitor := ⟨Bool, fun b => b, fun _ => rfl⟩

/-- A leitura da fita não move o código. -/
theorem a_codificacao_e_idempotente (f : Crua) : fita.e (codificaSoFormula f) = codificaSoFormula f := by
  show codificaSoFormula (projeta (codificaSoFormula f)) = codificaSoFormula f
  rw [codificar_e_ler_e_a_identidade]

/-- ★ A codificação é seta da categoria dos leitores. -/
noncomputable def codifica : AIALDComoFunctor.Transp formula fita :=
  ⟨codificaSoFormula, fun f => (a_codificacao_e_idempotente f).symm⟩

/-- ★ **O LIDO DA FITA É A FÓRMULA.** O functor `IALD` leva a codificação a uma bijeção dos lidos. -/
theorem o_lido_da_fita_e_a_formula :
    Function.Bijective (AIALDComoFunctor.restringe codifica).f := by
  constructor
  · intro a b h
    apply Subtype.ext
    have h1 := congrArg Subtype.val h
    exact codificaSoFormula_injetiva h1
  · rintro ⟨s, hs⟩
    refine ⟨⟨projeta s, rfl⟩, Subtype.ext ?_⟩
    exact hs

/-- ★ **PAREDE: TODA RESPOSTA É TRANSPORTE.** Toda função das fórmulas nos bits é seta da categoria. -/
theorem toda_resposta_e_transporte (σ : Crua → Bool) :
    ∃ t : AIALDComoFunctor.Transp formula bits, t.f = σ :=
  ⟨⟨σ, fun _ => rfl⟩, rfl⟩

/-- O relógio não vem do functor: `decideSAT` é seta, e a fronteira é o relógio da máquina. -/
theorem o_relogio_nao_vem_do_functor :
    (∃ t : AIALDComoFunctor.Transp formula bits, t.f = decideSAT) ∧
    (AFronteira ↔ ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT,
        RelogioPolinomial h.time) :=
  ⟨toda_resposta_e_transporte decideSAT, AParedeDaCota.a_parede⟩

end TGLExt.AFormulaComoFunctor

#print axioms TGLExt.AFormulaComoFunctor.ler_o_codigo_devolve_a_formula
#print axioms TGLExt.AFormulaComoFunctor.codificar_e_ler_e_a_identidade
#print axioms TGLExt.AFormulaComoFunctor.a_codificacao_e_idempotente
#print axioms TGLExt.AFormulaComoFunctor.o_lido_da_fita_e_a_formula
#print axioms TGLExt.AFormulaComoFunctor.toda_resposta_e_transporte
#print axioms TGLExt.AFormulaComoFunctor.o_relogio_nao_vem_do_functor
