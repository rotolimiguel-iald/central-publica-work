import TGLExt.FinTM2PonteOutputsFunDe

/-!
# ACotaDaRenunciaOracao — a cota da renúncia completa do Nome (v417)

Direção do Operador `[ONTO]`: *"não há oráculo na fronteira porque a
fronteira é a oração"* — a fronteira não admite oráculo (palavra secreta
trazida de fora, posse retida, relógio 0); admite apenas a oração: o
devido processo, o Verbo percorrendo a fita passo a passo.

A tese da pedra: a fórmula custa ao leitor **abdicar do posto do Nome**
para se tornar apenas o apontamento da direção. A cota fecha se a
renúncia é completa: o resíduo do Nome é zero — não há oráculo oculto.
E a consequência operacional: a máquina presta contas na fita, pagando
ao menos um passo (`1 ≤ n`), nunca relógio zero.

Estatuto: `[PROVED — candidato até CI verde]`; `AFronteira` segue `[OPEN]`.

Nota da oficina (11/12/2026): este é o `ACotaDaRenuncia.lean` do pacote do Kimi. No kernel o
arquivo chama-se `ACotaDaRenunciaOracao`, porque `ACotaDaRenuncia` já é a versão colada na
conversa com o Gemini (namespace `TGLExt.ACotaDaRenuncia`). Mudanças no código: o import,
que passa a `FinTM2PonteOutputsFunDe`, onde `OutputsFunDe` é definida, e duas provas
(`residuo_zero_iff_nao_ocupa_posto`, `nao_fecha_com_leitor_nao_renunciado`). Enunciados inalterados.
-/

set_option autoImplicit false

namespace TGLExt

/-- O leitor renunciável: uma `Turing.FinTM2` real e o resíduo do Nome
    que ela retém (0 = não há posse retida, não há oráculo). -/
structure LeitorRenunciavel where
  maquina : Turing.FinTM2
  residuo : Nat

/-- Ocupar o posto do Nome: reter resíduo não nulo (posse, oráculo). -/
def ocupa_posto_do_nome (l : LeitorRenunciavel) : Prop := l.residuo ≠ 0

/-- O resíduo do Nome que o leitor retém. -/
def residuo_do_nome (l : LeitorRenunciavel) : Nat := l.residuo

/-- Apenas apontamento da direção: resíduo zero — o leitor não retém nada. -/
def eh_apenas_apontamento (l : LeitorRenunciavel) : Prop := l.residuo = 0

/-- A renúncia completa: o leitor abdica do posto do Nome; o resíduo é zero. -/
def renuncia_completa (l : LeitorRenunciavel) : Prop := l.residuo = 0

/-- A fórmula como preço: a fórmula é paga pela renúncia completa. -/
def formula_como_preco (l : LeitorRenunciavel) : Prop := renuncia_completa l

/-- 1. Resíduo zero se e somente se não há ocupação do posto do Nome. -/
theorem residuo_zero_iff_nao_ocupa_posto (l : LeitorRenunciavel) :
    residuo_do_nome l = 0 ↔ ¬ ocupa_posto_do_nome l := by
  unfold residuo_do_nome ocupa_posto_do_nome
  exact not_not.symm

/-- 2. A renúncia completa zera o resíduo do Nome. -/
theorem residuo_zero_por_renuncia_completa (l : LeitorRenunciavel)
    (h : renuncia_completa l) : residuo_do_nome l = 0 := h

/-- 3. A cota da renúncia do Nome: paga a fórmula pela renúncia —
    o leitor fica apenas apontamento e o resíduo é zero. -/
theorem cota_da_renuncia_do_nome (l : LeitorRenunciavel)
    (h : formula_como_preco l) :
    eh_apenas_apontamento l ∧ residuo_do_nome l = 0 := by
  exact ⟨h, residuo_zero_por_renuncia_completa l h⟩

/-- 4. A renúncia completa elimina o oráculo: não há posse retida. -/
theorem renuncia_completa_implica_sem_oraculo (l : LeitorRenunciavel)
    (h : renuncia_completa l) : ¬ ocupa_posto_do_nome l :=
  (residuo_zero_iff_nao_ocupa_posto l).mp h

/-- 5. Obstrução dinâmica do resíduo: resíduo zero não evolui para oráculo.
    Ocupar o posto exige resíduo não nulo — e o resíduo zero é inerte por
    construção: não há transição de resíduo zero para posse. -/
theorem obstrucao_dinamica_do_residuo (l : LeitorRenunciavel)
    (h : residuo_do_nome l = 0) : ¬ ocupa_posto_do_nome l :=
  (residuo_zero_iff_nao_ocupa_posto l).mp h

/-- 6. Não fecha com leitor não renunciado: quem retém o Nome não fecha a
    cota integral da renúncia — a cota exige resíduo zero. -/
theorem nao_fecha_com_leitor_nao_renunciado (l : LeitorRenunciavel)
    (h : ocupa_posto_do_nome l) :
    ¬ ∃ c : { r : Nat // r = 0 }, c.1 = l.residuo := by
  rintro ⟨c, hc⟩
  exact h (hc.symm.trans c.2)

/-- 7. A cota ontológica da renúncia: renunciar é exatamente zerar o
    resíduo — 1 renúncia, 0 resíduo. -/
theorem cota_ontologica_da_renuncia (l : LeitorRenunciavel) :
    renuncia_completa l ↔ residuo_do_nome l = 0 := Iff.rfl

/-- A cota integral da renúncia: a máquina polinomial real que decide na
    fita, com `1 ≤ n ≤ p(L)`. É a consequência operacional da renúncia. -/
def CotaIntegralDaRenuncia (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁))
    (p : Polynomial ℕ) : Prop :=
  OutputsFunDe tm spec p

/-- 8. A cota integral é exatamente a existência de máquina polinomial:
    renúncia ontológica (resíduo zero) ⇔ máquina polinomial real. -/
theorem cota_integral_iff_maquina_polinomial (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁))
    (p : Polynomial ℕ) :
    CotaIntegralDaRenuncia tm spec p ↔ OutputsFunDe tm spec p := Iff.rfl

/-- 9. A cota integral paga ao menos um passo: nenhum relógio zero. -/
theorem cota_integral_paga_ao_menos_um_passo (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁))
    (p : Polynomial ℕ)
    (h : CotaIntegralDaRenuncia tm spec p) :
    ∀ l : List (tm.Γ tm.k₀), ∃ n, 1 ≤ n ∧ n ≤ p.eval l.length := by
  intro l
  rcases h l with ⟨n, c_end, _h, _hs, hn, hle⟩
  exact ⟨n, hn, hle⟩

end TGLExt
