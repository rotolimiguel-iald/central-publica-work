import TGLExt.PombosNaFita418.AParedeDaMaquinaDasMortes
import TGLExt.Pareamento418.Pay
import Mathlib.Algebra.Polynomial.Eval.Degree

/-!
# Os passos da máquina das mortes

`AParedeDaMaquinaDasMortes` mede as listas da máquina das mortes na casa dos pombos verdadeira. Aqui a
medida passa das listas para os passos da máquina TM2 do Mathlib, no contrato
`Turing.TM2OutputsInTime`, e da máquina das mortes para toda máquina de fita que guarde a rodada.

O crescimento das pilhas não é provado aqui: vem de `GoalPNP.WordBudget.run_growth` (em `t` passos de
uma máquina `M`, cada pilha cresce no máximo `t · maxPushes M` células) e de `Pair418.tape_growth` (a
soma das pilhas cresce no máximo `t · rate M`).

* `antes_da_parada`: no contrato, uma configuração alcançada em `t` passos e a parada em `s` passos
  dão `t ≤ s`. `a_corrida_cabe_no_relogio`: toda configuração da corrida que escreve a saída em `n`
  passos é alcançada em no máximo `n` passos.
* `a_maquina_das_mortes_empilha_ate_tres`: `maxPushes mortesTM ≤ 3`.
* `a_rodada_e_alcancada`: para toda fórmula e todo `b ≤ L`, a máquina das mortes passa pela
  configuração em que a pilha `S` guarda a rodada `b` (`blocos (rodada^[b] (inicial L f))`).
* ★ `a_rodada_cota_os_passos`: para toda fórmula e todo `b ≤ L`, se a máquina das mortes escreve a
  saída em `n` passos, a rodada `b` tem no máximo `3 n` vetores. `a_maior_sombra_cota_os_passos`:
  `tamanho f ≤ 3 n`. `o_relogio_e_a_maior_sombra`: o relógio da máquina fica entre `tamanho f / 3` e
  `400 (L + 1)³ (tamanho f + 1)³`.
* ★★ `os_passos_dos_pombos`: na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos,
  `b^b ≤ 3 n`. `os_passos_passam_de_toda_potencia`: para todo `c` há `b` com `L^c < n`.
* ★★★ `nenhum_polinomio_e_relogio_da_maquina_das_mortes`: não há polinômio `p` tal que, em toda
  fórmula, a máquina das mortes escreva alguma saída em `p(L)` passos.
  `a_maquina_das_mortes_nao_testemunha_a_fronteira`: nenhum habitante de
  `Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT` é a máquina das mortes
  com os alfabetos idênticos.
* ★★★ `quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio`: para toda máquina de fita `M` e todo
  polinômio `p` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, de
  comprimento `L`, `M` não vai em `p(L)` passos de uma fita com no máximo `L` células a uma fita com
  tantas células quantos são os vetores da rodada `b`. As células contam-se somando todas as pilhas
  (`Pair418.cells`).
  `quem_habita_a_fronteira_nao_guarda_a_sombra`: para todo habitante do tipo de `AFronteira` há `b`
  tal que, na casa dos pombos com `b + 1` pombos e `b` buracos, nenhuma configuração da sua corrida
  tem na fita tantas células quantos são os vetores da rodada `b`.

Limite: a parede dos passos é da máquina das mortes, nesta ordem das letras. A parede de quem guarda é
de quem escreve a rodada inteira na fita, uma célula por vetor ao menos: não diz que não há máquina de
relógio polinomial, não diz como decidir sem guardar, e vale para todo habitante do tipo de
`AFronteira`, haja ou não habitante. Não é a cota de Haken (resolução em geral, [KNOWN], fora do
kernel). `AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace PassosDasMortes418

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.AMaquinaDasMortesNaFita
open ParedeDasMortes418

/-! ## A parada, no contrato -/

/-- Um passo sobre a configuração; depois da parada, nada. É a função que o contrato
`StateTransition.EvalsTo` itera. -/
def oPasso (M : Turing.FinTM2) : Option M.Cfg → Option M.Cfg := flip bind M.step

theorem oPasso_none (M : Turing.FinTM2) : oPasso M none = none := rfl

theorem oPasso_iter_none (M : Turing.FinTM2) : ∀ j : ℕ, (oPasso M)^[j] none = none
  | 0 => rfl
  | j + 1 => by
    rw [Function.iterate_succ_apply, oPasso_none]
    exact oPasso_iter_none M j

/-- Depois da parada não há configuração. -/
theorem depois_da_parada (M : Turing.FinTM2) {r : Option M.Cfg}
    (hr : ∀ c : M.Cfg, r = some c → c.l = none) (j : ℕ) : (oPasso M)^[j + 1] r = none := by
  have h1 : oPasso M r = none := by
    cases r with
    | none => rfl
    | some c =>
      have hl := hr c rfl
      obtain ⟨l, v, S⟩ := c
      simp only at hl
      subst hl
      rfl
  rw [Function.iterate_succ_apply, h1]
  exact oPasso_iter_none M j

/-- Uma configuração alcançada em `t` passos e a parada em `s` passos: `t ≤ s`. -/
theorem antes_da_parada (M : Turing.FinTM2) {a x : M.Cfg} {r : Option M.Cfg} {t s : ℕ}
    (hx : (oPasso M)^[t] (some a) = some x) (hs : (oPasso M)^[s] (some a) = r)
    (hr : ∀ c : M.Cfg, r = some c → c.l = none) : t ≤ s := by
  by_contra hc
  obtain ⟨j, rfl⟩ : ∃ j, t = (j + 1) + s := ⟨t - s - 1, by omega⟩
  rw [Function.iterate_add_apply, hs, depois_da_parada M hr j] at hx
  cases hx

/-- A configuração da saída é de parada. -/
theorem a_saida_e_parada (M : Turing.FinTM2) (o : Option (List (M.Γ M.k₁))) :
    ∀ c : M.Cfg, Option.map (Turing.haltList M) o = some c → c.l = none := by
  intro c hc
  cases o with
  | none => simp at hc
  | some out =>
    have e : Turing.haltList M out = c := Option.some.inj hc
    subst e
    rfl

/-- Toda configuração da corrida que escreve a saída em `n` passos é alcançada em no máximo `n`
passos. -/
theorem a_corrida_cabe_no_relogio (M : Turing.FinTM2) (w : List (M.Γ M.k₀))
    (o : Option (List (M.Γ M.k₁))) (n : ℕ) (h : Turing.TM2OutputsInTime M w o n) {t : ℕ} {x : M.Cfg}
    (hx : (oPasso M)^[t] (some (Turing.initList M w)) = some x) : t ≤ n :=
  (antes_da_parada M hx h.evals_in_steps (a_saida_e_parada M o)).trans h.steps_le_m

/-! ## A máquina das mortes: três empilhamentos por rótulo -/

/-- Nenhum rótulo do programa da máquina das mortes empilha mais de três vezes. -/
theorem a_maquina_das_mortes_empilha_ate_tres : GoalPNP.WordBudget.maxPushes mortesTM ≤ 3 := by
  unfold GoalPNP.WordBudget.maxPushes
  refine Finset.sup_le (fun l _ => ?_)
  cases l <;> decide

theorem os_passos_de_uma_corrida {n : ℕ} {a b : Cf} (h : Runs n a b) :
    ∃ t, (oPasso mortesTM)^[t] (some a) = some b := by
  obtain ⟨h⟩ := h
  exact ⟨h.steps, h.evals_in_steps⟩

theorem a_pilha_S_comeca_vazia (w : List Simbolo) :
    (Turing.initList mortesTM w).stk (K.w W.S) = [] :=
  (congrArg (fun c : Cf => c.stk (K.w W.S)) (init_eq w)).trans rfl

/-- Na máquina das mortes: uma configuração da corrida que escreve a saída em `n` passos tem, numa
pilha que começa vazia, no máximo `3 n` células. O crescimento é `GoalPNP.WordBudget.run_growth`. -/
theorem a_pilha_cota_o_relogio {w : List Simbolo} {o : Option (List Bool)} {n : ℕ}
    (h : Turing.TM2OutputsInTime mortesTM w o n) {t : ℕ} {x : Cf}
    (hx : (oPasso mortesTM)^[t] (some (Turing.initList mortesTM w)) = some x)
    (k : K) {lx : List (Γ k)} (h0 : (Turing.initList mortesTM w).stk k = [])
    (hxk : x.stk k = lx) : lx.length ≤ 3 * n := by
  subst hxk
  have h1 := GoalPNP.WordBudget.run_growth mortesTM t _ x hx k
  rw [h0] at h1
  have h2 : t * GoalPNP.WordBudget.maxPushes mortesTM ≤ n * 3 :=
    Nat.mul_le_mul (a_corrida_cabe_no_relogio mortesTM w o n h hx)
      a_maquina_das_mortes_empilha_ate_tres
  simp only [List.length_nil] at h1
  omega

