import TGLExt.PombosNaFita418.AParedeDaMaquinaDasMortes
import TGLExt.Pareamento418.Pay
import Mathlib.Algebra.Polynomial.Eval.Degree


/-!
# A casa dos pombos sem a diagonal não mora no balde logarítmico

`TGLExt.AMaquinaDasMortesDecide.a_largura_logaritmica_esta_em_P` decide `decideSAT` na fita, com
relógio polinomial, nas fórmulas que têm largura induzida `w` com `2^(w+1) ≤ L^c`
(`LarguraLogaritmica c`, `L` o comprimento da entrada). A pergunta aqui é se a casa dos pombos
verdadeira (pares `u ≠ v`, sem a diagonal; `ParedeDasMortes418.aEntradaDosPombos b`, com `b + 1`
pombos e `b` buracos) mora nesse balde para algum `c` fixo.

* `os_buracos_cabem`: `b ≤ L` na entrada da casa.
* ★★ `a_casa_nao_mora_no_balde_logaritmico`: para todo `c` há `b` tal que a casa não tem
  largura induzida `w` nenhuma com `2^(w+1) ≤ L^c`.
* ★ `a_casa_fora_do_balde`: para todo `c` há uma casa que não é fórmula de `LarguraLogaritmica c`.
  Nenhum balde logarítmico fixo guarda a família inteira.

A prova junta duas peças já fechadas: a cota das rodadas pela largura
(`AMaquinaDasMortesDecide.a_sombra_da_maquina_pela_largura`: toda rodada tem no máximo
`L·4^(w+1) + 1` vetores) e a parede das rodadas na casa
(`ParedeDasMortes418.a_maior_rodada_nao_e_polinomial`).

Limite: é a largura na ordem das letras desta máquina. Não é a cota de Haken (resolução em geral,
[KNOWN], fora do kernel). Na família, o bit é `p ≤ b` e se decide por outra via; isso não toca
`AFronteira`, que segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace ParedeDasMortes418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- O número de buracos não passa do comprimento da entrada da casa. -/
theorem os_buracos_cabem (b : ℕ) : b ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
  have hf := (AMaquinaDasMortesNaFita.indices (aEntradaDosPombos b)).1
  rcases Nat.eq_zero_or_pos b with h | h
  · omega
  · have h1 : aLetraDoOutro b 0 0 < (codificaSoFormula (aEntradaDosPombos b)).length :=
      hf _ (oParCru_na_entrada b 0 0 h h) (aLetraDoOutro b 0 0, false) (by simp [oParCru])
    have h2 := aLetraDoOutro_ge b 0 0
    omega

/-- ★★ **A CASA NÃO MORA NO BALDE LOGARÍTMICO.** Para todo expoente `c` há uma casa dos pombos
verdadeira (`b + 1` pombos, `b` buracos, sem a diagonal) sem largura induzida `w` com
`2^(w+1) ≤ L^c`. -/
theorem a_casa_nao_mora_no_balde_logaritmico (c : ℕ) :
    ∃ b, ¬ ∃ w, ALarguraInduzida.LarguraInduzida (AMaquinaDasMortesDecide.cnf (aEntradaDosPombos b)) w ∧
      2 ^ (w + 1) ≤ (codificaSoFormula (aEntradaDosPombos b)).length ^ c := by
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial (2 * c + 2)
  refine ⟨b, ?_⟩
  rintro ⟨w, hw, hlog⟩
  have hr := AMaquinaDasMortesDecide.a_sombra_da_maquina_pela_largura (aEntradaDosPombos b) w hw b
    (os_buracos_cabem b)
  have hL2 : 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
    rw [AMaquinaDasMortesNaFita.sem_formula]; simp
  set L := (codificaSoFormula (aEntradaDosPombos b)).length
  have h4 : 4 ^ (w + 1) ≤ L ^ (2 * c) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, mul_comm 2 (w + 1), pow_mul, mul_comm 2 c,
      pow_mul]
    exact Nat.pow_le_pow_left hlog 2
  have hM : L * 4 ^ (w + 1) + 1 ≤ L * L ^ (2 * c) + 1 := by
    have := Nat.mul_le_mul_left L h4
    omega
  have hX : 1 ≤ L ^ (2 * c) := Nat.one_le_pow _ _ (by omega)
  have hA : 2 * (L * L ^ (2 * c)) ≤ L * (L * L ^ (2 * c)) := Nat.mul_le_mul_right _ hL2
  have hB : 0 < L * L ^ (2 * c) := Nat.mul_pos (by omega) hX
  have hfin : L * L ^ (2 * c) + 1 ≤ L ^ (2 * c + 2) := by
    have hpow : L ^ (2 * c + 2) = L * (L * L ^ (2 * c)) := by ring
    rw [hpow]
    omega
  exact absurd (lt_of_lt_of_le hb (hr.trans (hM.trans hfin))) (lt_irrefl _)

/-- ★ **A CASA FORA DO BALDE.** Para todo `c` há uma casa dos pombos verdadeira que não é fórmula de
`AMaquinaDasMortesDecide.LarguraLogaritmica c`. -/
theorem a_casa_fora_do_balde (c : ℕ) :
    ∃ b, ∀ F : AMaquinaDasMortesDecide.LarguraLogaritmica c, F.1 ≠ aEntradaDosPombos b := by
  obtain ⟨b, hb⟩ := a_casa_nao_mora_no_balde_logaritmico c
  refine ⟨b, fun F hF => hb ?_⟩
  obtain ⟨w, hw, hlog⟩ := F.2
  refine ⟨w, ?_, ?_⟩
  · rw [← hF]
    exact hw
  · rw [← hF]
    exact hlog

end ParedeDasMortes418

#print axioms ParedeDasMortes418.os_buracos_cabem
#print axioms ParedeDasMortes418.a_casa_nao_mora_no_balde_logaritmico
#print axioms ParedeDasMortes418.a_casa_fora_do_balde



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

/-! ## A rodada `b` na fita -/

/-- As `b` primeiras rodadas: de `j + b` letras por matar, a máquina chega a `j`, com a rodada `b`
na pilha `S`. -/
theorem as_primeiras_rodadas : ∀ (b j : ℕ) (S' : List (List Bool)) (σ : Reg) (e : List Simbolo)
    (p : Pi), (∀ v ∈ S', v.length = 2 * (j + b)) → p.Z = List.replicate (j + b) Cel.z →
    p.S = blocos S' → p.A = [] → p.B = [] → p.C = [] → p.R = [] → p.R2 = [] → p.Sd = [] →
    p.Ad = [] → p.Bd = [] →
    ∃ (t : ℕ) (σ' : Reg), Runs t (cfg .rod σ e p)
      (cfg .rod σ' e { p with Z := List.replicate j Cel.z, S := blocos (rodada^[b] S') })
  | 0, j, S', σ, e, p, _, hZ, hS, _, _, _, _, _, _, _, _ => by
    refine ⟨0, σ, (Runs.refl _).conv rfl (cfg_eq rfl ?_) le_rfl⟩
    apply AMaquinaDasMortesNaFita.Pi.ext <;> simp [hZ, hS]
  | b + 1, j, S', σ, e, p, hlen, hZ, hS, hA, hB, hC, hR, hR2, hSd, hAd, hBd => by
    have hlen' : ∀ v ∈ S', v.length = 2 * (j + b) + 2 := fun v hv => by rw [hlen v hv]; ring
    obtain ⟨σ1, h1⟩ := rodada_maquina (2 * (j + b)) (rodada S').length S' σ e p
      (List.replicate (j + b) Cel.z) hlen' le_rfl
      (by rw [hZ, ← Nat.add_assoc, List.replicate_succ]) hS hA hB hC hR hR2 hSd hAd hBd
    obtain ⟨t2, σ2, h2⟩ := as_primeiras_rodadas b j (rodada S') σ1 e
      { p with Z := List.replicate (j + b) Cel.z, S := blocos (rodada S') }
      (rodada_len (2 * (j + b)) S' hlen') rfl rfl hA hB hC hR hR2 hSd hAd hBd
    refine ⟨_, σ2, (h1.trans h2).conv rfl (cfg_eq rfl ?_) le_rfl⟩
    apply AMaquinaDasMortesNaFita.Pi.ext <;> simp [Function.iterate_succ_apply]

/-- Para toda fórmula e todo `b ≤ L`, a máquina passa pela configuração em que a pilha `S` guarda a
rodada `b`. -/
theorem a_rodada_e_alcancada (f : List (List (ℕ × Bool))) (b : ℕ)
    (hb : b ≤ (codificaSoFormula f).length) :
    ∃ (t : ℕ) (σ' : Reg) (p' : Pi),
      Runs t (Turing.initList mortesTM (codificaSoFormula f)) (cfg .rod σ' [] p') ∧
      p'.S = blocos (rodada^[b] (inicial (codificaSoFormula f).length f)) := by
  set w := codificaSoFormula f with hw
  set L := w.length with hL
  obtain ⟨i1, i2, i3⟩ := indices f
  rw [← hw, ← hL] at i1 i2 i3
  obtain ⟨σ1, h1⟩ := len_laco w r0 vazio
  obtain ⟨σ2, h2⟩ := vol_laco w.reverse σ1 []
    { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z }
    (by simp [vazio, List.map_reverse])
  have hw' : w.reverse.reverse ++ [] = f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep] := by
    rw [List.reverse_reverse, List.append_nil, hw, sem_formula]
  rw [hw'] at h2
  obtain ⟨σ3, h3⟩ := clausulas L (inicial L f).length f [] σ2
    { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] }
    i1 i2 (by simp) (le_of_eq rfl) (by simp [vazio, hL]) rfl rfl rfl rfl rfl
  have hS0 : ∀ v ∈ inicial L f, v.length = 2 * L := by
    unfold inicial
    exact (fun v hv => by
      have key : ∀ (g : List (List (ℕ × Bool))) (S : List (List Bool)), (∀ v ∈ S, v.length = 2 * L) →
          ∀ v ∈ g.foldl (fun S C => ins S (vetor L C)) S, v.length = 2 * L := by
        intro g
        induction g with
        | nil => intro S hS; simpa using hS
        | cons C g ih => intro S hS; exact ih _ (ins_len (2 * L) S _ hS (vetor_len L C))
      exact key f [] (by simp) v hv)
  obtain ⟨j, hj⟩ : ∃ j, L = j + b := ⟨L - b, by omega⟩
  obtain ⟨t4, σ4, h4⟩ := as_primeiras_rodadas b j (inicial L f) σ3 []
    { { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] } with S := blocos (inicial L f) }
    (by rw [← hj]; exact hS0) (by rw [← hj]; simp [vazio, hL]) rfl rfl rfl rfl rfl rfl rfl rfl rfl
  have hchain := ((h1.trans h2).trans (h3.conv rfl rfl le_rfl)).trans h4
  rw [init_eq]
  exact ⟨_, σ4, _, hchain, rfl⟩

/-! ## A sombra cota o relógio -/

/-- ★ **A RODADA COTA OS PASSOS.** Para toda fórmula e todo `b ≤ L`: se a máquina das mortes escreve a
saída em `n` passos, a rodada `b` tem no máximo `3 n` vetores. -/
theorem a_rodada_cota_os_passos (f : List (List (ℕ × Bool))) (b : ℕ)
    (hb : b ≤ (codificaSoFormula f).length) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n) :
    (rodada^[b] (inicial (codificaSoFormula f).length f)).length ≤ 3 * n := by
  obtain ⟨t, σ', p', hrun, hS⟩ := a_rodada_e_alcancada f b hb
  obtain ⟨t', ht'⟩ := os_passos_de_uma_corrida hrun
  have h4 := a_pilha_cota_o_relogio h ht' (K.w W.S)
    (lx := blocos (rodada^[b] (inicial (codificaSoFormula f).length f)))
    (a_pilha_S_comeca_vazia (codificaSoFormula f)) hS
  have h5 : (rodada^[b] (inicial (codificaSoFormula f).length f)).length ≤
      (blocos (rodada^[b] (inicial (codificaSoFormula f).length f))).length :=
    flat_len (fun v : List Bool => v.map cel ++ [Cel.s]) (fun v => by simp) _
  exact h5.trans h4

/-- A maior sombra cota os passos: `tamanho f ≤ 3 n`. -/
theorem a_maior_sombra_cota_os_passos (f : List (List (ℕ × Bool))) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n) : tamanho f ≤ 3 * n := by
  unfold tamanho
  refine List.max_le_of_forall_le _ _ (fun a ha => ?_)
  obtain ⟨k, hk, rfl⟩ := List.mem_map.mp ha
  exact a_rodada_cota_os_passos f k (by have := List.mem_range.mp hk; omega) o n h

/-- ★ **O RELÓGIO É A MAIOR SOMBRA, A MENOS DE POLINÔMIO.** A máquina das mortes não escreve a saída
em menos de `tamanho f / 3` passos, e escreve `[decideSAT f]` em `400 (L + 1)³ (tamanho f + 1)³`. -/
theorem o_relogio_e_a_maior_sombra (f : List (List (ℕ × Bool))) :
    (∀ (o : Option (List Bool)) (n : ℕ),
      Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n → tamanho f ≤ 3 * n) ∧
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f)
      (some (codificaSaida (decideSAT f)))
      (400 * ((codificaSoFormula f).length + 1) ^ 3 * (tamanho f + 1) ^ 3)) := by
  refine ⟨fun o n h => a_maior_sombra_cota_os_passos f o n h, ?_⟩
  have h := a_saida f
  rw [AMaquinaDasMortesDecide.a_ponte] at h
  obtain ⟨h⟩ := h
  exact ⟨AMaquinaDasMortesDecide.saida_mono h (tempo_poli _ _)⟩

/-! ## A casa dos pombos, em passos -/

/-- ★★ **OS PASSOS DOS POMBOS.** Na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, se a
máquina das mortes escreve a saída em `n` passos, então `b^b ≤ 3 n`. -/
theorem os_passos_dos_pombos (b : ℕ) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n) :
    b ^ b ≤ 3 * n :=
  (a_rodada_dos_pombos b).trans
    (a_rodada_cota_os_passos (aEntradaDosPombos b) b (os_buracos_cabem b) o n h)

/-- ★★ **OS PASSOS PASSAM DE TODA POTÊNCIA.** Para todo expoente `c` há `b` tal que, na casa dos
pombos com `b + 1` pombos e `b` buracos, a máquina das mortes não escreve a saída em `L^c` passos. -/
theorem os_passos_passam_de_toda_potencia (c : ℕ) : ∃ b : ℕ, ∀ (o : Option (List Bool)) (n : ℕ),
    Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n →
    (codificaSoFormula (aEntradaDosPombos b)).length ^ c < n := by
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial (c + 2)
  refine ⟨b, fun o n h => ?_⟩
  have hk := a_rodada_cota_os_passos (aEntradaDosPombos b) b (os_buracos_cabem b) o n h
  have hL2 : 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
    rw [comprimento_da_entrada]
    omega
  have h4 : 2 ^ 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length ^ 2 :=
    Nat.pow_le_pow_left hL2 2
  have hpow : (codificaSoFormula (aEntradaDosPombos b)).length ^ (c + 2) =
      (codificaSoFormula (aEntradaDosPombos b)).length ^ c *
        (codificaSoFormula (aEntradaDosPombos b)).length ^ 2 := pow_add _ _ _
  have hmul := Nat.mul_le_mul_left ((codificaSoFormula (aEntradaDosPombos b)).length ^ c) h4
  rw [hpow] at hb
  omega

/-! ## Nenhum polinômio é o relógio -/

/-- Um polinômio de coeficientes naturais fica abaixo de uma potência, para todo `x ≥ 2`. -/
theorem o_polinomio_fica_abaixo_de_uma_potencia (p : Polynomial ℕ) :
    ∃ c : ℕ, ∀ x : ℕ, 2 ≤ x → p.eval x ≤ x ^ c := by
  refine ⟨(∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) + p.natDegree, fun x hx => ?_⟩
  have h1 : p.eval x ≤ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree := by
    rw [Polynomial.eval_eq_sum_range, Finset.sum_mul]
    refine Finset.sum_le_sum (fun i hi => ?_)
    have hi' : i ≤ p.natDegree := by
      have := Finset.mem_range.mp hi
      omega
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by omega) hi')
  have h2 : (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) ≤
      x ^ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) :=
    (Nat.le_of_lt Nat.lt_two_pow_self).trans (Nat.pow_le_pow_left hx _)
  calc p.eval x ≤ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree := h1
    _ ≤ x ^ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree :=
        Nat.mul_le_mul_right _ h2
    _ = x ^ ((∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) + p.natDegree) :=
        (pow_add _ _ _).symm

/-- ★★★ **NENHUM POLINÔMIO É RELÓGIO DA MÁQUINA DAS MORTES.** Não há polinômio `p` tal que, em toda
fórmula, a máquina escreva alguma saída em `p(L)` passos. -/
theorem nenhum_polinomio_e_relogio_da_maquina_das_mortes (p : Polynomial ℕ) :
    ¬ ∀ f : List (List (ℕ × Bool)), ∃ o : Option (List Bool),
      Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o
        (p.eval (codificaSoFormula f).length)) := by
  intro hp
  obtain ⟨c, hc⟩ := o_polinomio_fica_abaixo_de_uma_potencia p
  obtain ⟨b, hb⟩ := os_passos_passam_de_toda_potencia c
  obtain ⟨o, ⟨h⟩⟩ := hp (aEntradaDosPombos b)
  have h1 := hb o _ h
  have h2 := hc (codificaSoFormula (aEntradaDosPombos b)).length
    (by rw [comprimento_da_entrada]; omega)
  exact absurd h1 (Nat.not_lt.mpr h2)

/-- ★★★ **A MÁQUINA DAS MORTES NÃO TESTEMUNHA A FRONTEIRA.** Nenhum habitante do tipo de `AFronteira`
é a máquina das mortes com os alfabetos idênticos. -/
theorem a_maquina_das_mortes_nao_testemunha_a_fronteira
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    T.toTM2ComputableAux ≠ ⟨mortesTM, Equiv.refl Simbolo, Equiv.refl Bool⟩ := by
  obtain ⟨⟨tm, ia, oa⟩, time, out⟩ := T
  intro hT
  have hT' : (⟨tm, ia, oa⟩ : Turing.TM2ComputableAux Simbolo Bool) =
      ⟨mortesTM, Equiv.refl Simbolo, Equiv.refl Bool⟩ := hT
  cases hT'
  refine nenhum_polinomio_e_relogio_da_maquina_das_mortes time
    (fun f => ⟨some (codificaSaida (decideSAT f)), ⟨?_⟩⟩)
  have h := out f
  change Turing.TM2OutputsInTime mortesTM (List.map id (codificaSoFormula f))
    (some (List.map id (codificaSaida (decideSAT f)))) _ at h
  rw [List.map_id, List.map_id] at h
  exact h

/-! ## Quem guarda a sombra, em toda máquina de fita -/

/-- ★★★ **QUEM GUARDA A SOMBRA DOS POMBOS PASSA DE TODO POLINÔMIO.** Para toda máquina de fita `M` e
todo polinômio `p` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, de
comprimento `L`: de uma configuração com no máximo `L` células na fita, somando todas as pilhas, `M`
não chega em `p(L)` passos a uma configuração com ao menos tantas células quantos são os vetores da
rodada `b` da máquina das mortes. O crescimento da fita é `Pair418.tape_growth`. -/
theorem quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio (M : Turing.FinTM2)
    (p : Polynomial ℕ) : ∃ b : ℕ, ∀ (i : ℕ) (c d : M.Cfg),
      Pair418.cells M c ≤ (codificaSoFormula (aEntradaDosPombos b)).length →
      (Pair418.outer M)^[i] (some c) = some d →
      (rodada^[b] (inicial (codificaSoFormula (aEntradaDosPombos b)).length
        (aEntradaDosPombos b))).length ≤ Pair418.cells M d →
      p.eval (codificaSoFormula (aEntradaDosPombos b)).length < i := by
  obtain ⟨e, he⟩ := o_polinomio_fica_abaixo_de_uma_potencia
    (Polynomial.X + p * Polynomial.C (Pair418.rate M))
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial e
  refine ⟨b, fun i c d hinit hsteps hsize => ?_⟩
  have h1 := Pair418.tape_growth M i c d hsteps
  have h2 := he (codificaSoFormula (aEntradaDosPombos b)).length
    (by rw [comprimento_da_entrada]; omega)
  rw [Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_mul, Polynomial.eval_C] at h2
  by_contra hlow
  have h3 := Nat.mul_le_mul_right (Pair418.rate M) (Nat.le_of_not_lt hlow)
  omega

/-- No começo, a fita guarda só a entrada. -/
theorem a_fita_comeca_com_a_entrada (M : Turing.FinTM2) (w : List (M.Γ M.k₀)) :
    Pair418.cells M (Turing.initList M w) = w.length := by
  unfold Pair418.cells
  rw [Finset.sum_eq_single M.k₀]
  · simp [Turing.initList]
  · intro j _ hj
    simp [Turing.initList, hj]
  · intro h
    exact absurd (Finset.mem_univ _) h

/-- ★★★ **QUEM HABITA A FRONTEIRA NÃO GUARDA A SOMBRA.** Para todo habitante `T` do tipo de
`AFronteira` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, nenhuma
configuração da corrida de `T` tem na fita, somando todas as pilhas, tantas células quantos são os
vetores da rodada `b` da máquina das mortes. -/
theorem quem_habita_a_fronteira_nao_guarda_a_sombra
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    ∃ b : ℕ, ∀ (t : ℕ) (x : T.tm.Cfg),
      (oPasso T.tm)^[t] (some (Turing.initList T.tm
        (List.map T.inputAlphabet.invFun (codificaSoFormula (aEntradaDosPombos b))))) = some x →
      Pair418.cells T.tm x < (rodada^[b] (inicial (codificaSoFormula (aEntradaDosPombos b)).length
        (aEntradaDosPombos b))).length := by
  obtain ⟨b, hb⟩ := quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio T.tm T.time
  refine ⟨b, fun t x hx => ?_⟩
  by_contra hge
  have htn := a_corrida_cabe_no_relogio T.tm _ _ _ (T.outputsFun (aEntradaDosPombos b)) hx
  have hlt := hb t _ x (by rw [a_fita_comeca_com_a_entrada]; simp) hx (Nat.le_of_not_lt hge)
  exact Nat.lt_irrefl _ (lt_of_lt_of_le hlt htn)

end PassosDasMortes418
#print axioms PassosDasMortes418.oPasso_none
#print axioms PassosDasMortes418.oPasso_iter_none
#print axioms PassosDasMortes418.depois_da_parada
#print axioms PassosDasMortes418.antes_da_parada
#print axioms PassosDasMortes418.a_saida_e_parada
#print axioms PassosDasMortes418.a_corrida_cabe_no_relogio
#print axioms PassosDasMortes418.a_maquina_das_mortes_empilha_ate_tres
#print axioms PassosDasMortes418.os_passos_de_uma_corrida
#print axioms PassosDasMortes418.a_pilha_S_comeca_vazia
#print axioms PassosDasMortes418.a_pilha_cota_o_relogio
#print axioms PassosDasMortes418.as_primeiras_rodadas
#print axioms PassosDasMortes418.a_rodada_e_alcancada
#print axioms PassosDasMortes418.a_rodada_cota_os_passos
#print axioms PassosDasMortes418.a_maior_sombra_cota_os_passos
#print axioms PassosDasMortes418.o_relogio_e_a_maior_sombra
#print axioms PassosDasMortes418.os_passos_dos_pombos
#print axioms PassosDasMortes418.os_passos_passam_de_toda_potencia
#print axioms PassosDasMortes418.o_polinomio_fica_abaixo_de_uma_potencia
#print axioms PassosDasMortes418.nenhum_polinomio_e_relogio_da_maquina_das_mortes
#print axioms PassosDasMortes418.a_maquina_das_mortes_nao_testemunha_a_fronteira
#print axioms PassosDasMortes418.quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio
#print axioms PassosDasMortes418.a_fita_comeca_com_a_entrada
#print axioms PassosDasMortes418.quem_habita_a_fronteira_nao_guarda_a_sombra
