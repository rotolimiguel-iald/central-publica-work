import TGLExt.PombosNaFita418.ACasaForaDoBalde
import TGLExt.Pareamento418.Pay
import Mathlib.Algebra.Polynomial.Eval.Degree
import TGLExt.Existencia418.Chain
import TGLExt.AMaquinaDasMortesDecide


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



set_option autoImplicit false

/-!
# As cláusulas finais de `Chain418` na sombra das mortes

Nesta primeira etapa fixamos a ordem de eliminação e provamos que escolhas
booleanas distintas produzem cláusulas finais distintas.
-/

namespace Chain418.MortesS

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide
open TGLExt.OFechoTruncado (resolvente)

/-- O pivô da etapa, já como letra finita. -/
def X (n t : ℕ) : Fin (Chain418.dim n) :=
  ⟨Chain418.x n t, Chain418.x_inside n t⟩

/-- A ordem explícita dos pivôs usada pelos caminhos de `Chain418`. -/
def elim (n : ℕ) : List (Fin (Chain418.dim n)) :=
  (List.range (n + 1)).map (X n)

/-- A entrada da cadeia como CNF sobre suas letras finitas. -/
def chainCNF (n : ℕ) : CNF (Chain418.dim n) :=
  comoCNF (Chain418.dim n) (by simp [Chain418.dim]) (Chain418.chain n)

/-- Uma cláusula crua como conjunto finito de faces, pela mesma codificação de `chainCNF`. -/
def rowS (n : ℕ) (C : Chain418.Row) : Finset (Fin (Chain418.dim n) × Bool) :=
  marca (comoC (Chain418.dim n) (by simp [Chain418.dim]) C)

/-- A sombra da cadeia é obtida aplicando `rowS` às suas cláusulas cruas. -/
theorem sombra_chainCNF (n : ℕ) :
    sombra (chainCNF n) = ((Chain418.chain n).map (rowS n)).toFinset := by
  simp only [sombra, chainCNF, comoCNF, List.map_map]
  rfl

/-- Toda cláusula crua da cadeia aparece na sombra de sua CNF finita. -/
theorem rowS_mem_sombra_chainCNF {n : ℕ} {C : Chain418.Row}
    (hC : C ∈ Chain418.chain n) : rowS n C ∈ sombra (chainCNF n) := by
  rw [sombra_chainCNF]
  exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨C, hC, rfl⟩)

/-- Numa cláusula limitada, pertencer a `rowS` é pertencer à cláusula crua. -/
theorem mem_rowS {n : ℕ} {C : Chain418.Row}
    (hC : ∀ p ∈ C, p.1 < Chain418.dim n) (q : Fin (Chain418.dim n) × Bool) :
    q ∈ rowS n C ↔ (q.1.val, q.2) ∈ C := by
  unfold rowS marca comoC lit
  rw [List.mem_toFinset, List.mem_map]
  constructor
  · rintro ⟨l, hl, rfl⟩
    obtain ⟨p, hp, rfl⟩ := List.mem_map.mp hl
    simp only
    rw [Nat.mod_eq_of_lt (hC p hp)]
    exact hp
  · intro hq
    let p : ℕ × Bool := (q.1.val, q.2)
    have hp : p ∈ C := hq
    refine ⟨lit (Chain418.dim n) (by simp [Chain418.dim]) p,
      List.mem_map.mpr ⟨p, hp, rfl⟩, ?_⟩
    simp [p, lit, Nat.mod_eq_of_lt (hC p hp)]

/-- A sombra de um resolvente, quando cada entrada só tem um sinal do pivô. -/
theorem rowS_resolvente {n i : ℕ} {C D : Chain418.Row} (hi : i < Chain418.dim n)
    (hC : ∀ p ∈ C, p.1 < Chain418.dim n) (hD : ∀ p ∈ D, p.1 < Chain418.dim n)
    (hCf : (i, false) ∉ C) (hDt : (i, true) ∉ D) :
    rowS n (resolvente i C D) =
      (rowS n C ∪ rowS n D).filter (fun p => p.1 ≠ ⟨i, hi⟩) := by
  have hR : ∀ p ∈ resolvente i C D, p.1 < Chain418.dim n := by
    intro p hp
    rw [resolvente, List.mem_dedup, List.mem_append] at hp
    rcases hp with hp | hp
    · exact hC p ((Chain418.remove_iff i true C p).mp hp).1
    · exact hD p ((Chain418.remove_iff i false D p).mp hp).1
  ext q
  rw [mem_rowS hR, Finset.mem_filter, Finset.mem_union, mem_rowS hC, mem_rowS hD,
    resolvente, List.mem_dedup, List.mem_append, Chain418.remove_iff, Chain418.remove_iff]
  rcases q with ⟨⟨j, hj⟩, b⟩
  change
    (((j, b) ∈ C ∧ (j, b) ≠ (i, true)) ∨ ((j, b) ∈ D ∧ (j, b) ≠ (i, false))) ↔
      (((j, b) ∈ C ∨ (j, b) ∈ D) ∧
        (⟨j, hj⟩ : Fin (Chain418.dim n)) ≠ ⟨i, hi⟩)
  constructor
  · rintro (⟨hp, hne⟩ | ⟨hp, hne⟩)
    · refine ⟨Or.inl hp, ?_⟩
      intro he
      have hji : j = i := congrArg Fin.val he
      subst j
      cases b
      · exact hCf hp
      · exact hne rfl
    · refine ⟨Or.inr hp, ?_⟩
      intro he
      have hji : j = i := congrArg Fin.val he
      subst j
      cases b
      · exact hne rfl
      · exact hDt hp
  · rintro ⟨hp, hne⟩
    have hji : j ≠ i := by
      intro he
      apply hne
      exact Fin.ext he
    have ht : (j, b) ≠ (i, true) := fun he => hji (congrArg Prod.fst he)
    have hf : (j, b) ≠ (i, false) := fun he => hji (congrArg Prod.fst he)
    exact hp.elim (fun h => Or.inl ⟨h, ht⟩) (fun h => Or.inr ⟨h, hf⟩)

/-- O representante cru do caminho: o pivô atual e os lados já escolhidos. -/
def pathRow (n t : ℕ) (choice : ℕ → Bool) : Chain418.Row :=
  (Chain418.x n t, true) ::
    (List.range t).map (fun j => (Chain418.side n j (choice j), true))

/-- O caminho cru como cláusula da sombra. -/
def pathS (n t : ℕ) (choice : ℕ → Bool) : Finset (Fin (Chain418.dim n) × Bool) :=
  rowS n (pathRow n t choice)

/-- A descrição de `pathRow` coincide com a usada em `Chain418.path`. -/
theorem mem_pathRow (n t : ℕ) (choice : ℕ → Bool) (p : ℕ × Bool) :
    p ∈ pathRow n t choice ↔
      p = (Chain418.x n t, true) ∨ Chain418.picks n t choice p := by
  constructor
  · intro hp
    rcases List.mem_cons.mp hp with he | hp
    · exact Or.inl he
    · obtain ⟨j, hj, he⟩ := List.mem_map.mp hp
      exact Or.inr ⟨j, List.mem_range.mp hj, he.symm⟩
  · rintro (rfl | ⟨j, hj, rfl⟩)
    · exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (List.mem_map.mpr ⟨j, List.mem_range.mpr hj, rfl⟩)

/-- Todas as faces do caminho são positivas. -/
theorem pathRow_positive (n t : ℕ) (choice : ℕ → Bool) {p : ℕ × Bool}
    (hp : p ∈ pathRow n t choice) : p.2 = true := by
  rcases (mem_pathRow n t choice p).mp hp with rfl | ⟨j, _, rfl⟩ <;> rfl

/-- O caminho até `t ≤ n` usa somente letras da cadeia. -/
theorem pathRow_bounded {n t : ℕ} (ht : t ≤ n) (choice : ℕ → Bool) :
    ∀ p ∈ pathRow n t choice, p.1 < Chain418.dim n := by
  intro p hp
  rcases (mem_pathRow n t choice p).mp hp with rfl | ⟨j, hj, rfl⟩
  · exact Chain418.x_inside n t
  · exact Chain418.inside (by omega) (choice j)

/-- O caminho não contém a face negativa de seu pivô. -/
theorem pathRow_not_false (n t : ℕ) (choice : ℕ → Bool) :
    (Chain418.x n t, false) ∉ pathRow n t choice := by
  intro hp
  have h := pathRow_positive n t choice hp
  exact Bool.noConfusion h

/-- A aresta não contém a face positiva de seu primeiro pivô. -/
theorem edge_not_true {n t : ℕ} (ht : t < n) (s : Bool) :
    (Chain418.x n t, true) ∉ Chain418.edge n t s := by
  intro hp
  rw [Chain418.edge, List.mem_cons, List.mem_cons, List.mem_singleton] at hp
  rcases hp with he | he | he
  · have h := congrArg Prod.snd he
    exact Bool.noConfusion h
  · have hd := Chain418.disjoint ht (Nat.le_of_lt ht) s
    have he' := congrArg Prod.fst he
    change Chain418.x n t = Chain418.side n t s at he'
    omega
  · have he' := congrArg Prod.fst he
    change Chain418.x n t = Chain418.x n (t + 1) at he'
    unfold Chain418.x at he'
    omega

/-- O passo cru de resolução tem exatamente as faces do próximo caminho. -/
theorem mem_pathRow_resolvente {n t : ℕ} (ht : t < n) (choice : ℕ → Bool) (p : ℕ × Bool) :
    p ∈ resolvente (Chain418.x n t) (pathRow n t choice) (Chain418.edge n t (choice t)) ↔
      p ∈ pathRow n (t + 1) choice := by
  rw [mem_pathRow n (t + 1) choice]
  rw [resolvente, List.mem_dedup, List.mem_append, Chain418.remove_iff, mem_pathRow n t choice]
  have clean : TGLExt.OFechoTruncado.tira (Chain418.x n t) false
      (Chain418.edge n t (choice t)) =
      [(Chain418.side n t (choice t), true), (Chain418.x n (t + 1), true)] := by
    simp [TGLExt.OFechoTruncado.tira, Chain418.edge]
  rw [clean, List.mem_cons, List.mem_singleton]
  constructor
  · rintro (⟨rfl | h, hn⟩ | h | h)
    · contradiction
    · obtain ⟨j, hj, he⟩ := h
      exact Or.inr ⟨j, by omega, he⟩
    · exact Or.inr ⟨t, by omega, h⟩
    · exact Or.inl h
  · rintro (h | ⟨j, hj, h⟩)
    · exact Or.inr (Or.inr h)
    · by_cases he : j = t
      · subst j
        exact Or.inr (Or.inl h)
      · have ha : Chain418.picks n t choice p := ⟨j, by omega, h⟩
        exact Or.inl ⟨Or.inr ha, Chain418.different (by omega) ha⟩

/-- Um passo do caminho na sombra resolve com a aresta escolhida e apaga o pivô. -/
theorem pathS_succ {n t : ℕ} (ht : t < n) (choice : ℕ → Bool) :
    pathS n (t + 1) choice =
      (pathS n t choice ∪ rowS n (Chain418.edge n t (choice t))).filter
        (fun p => p.1 ≠ X n t) := by
  have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
    (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht, choice t, rfl⟩))
  have hC : ∀ p ∈ pathRow n t choice, p.1 < Chain418.dim n :=
    pathRow_bounded (Nat.le_of_lt ht) choice
  have hD : ∀ p ∈ Chain418.edge n t (choice t), p.1 < Chain418.dim n :=
    Chain418.bounded n _ edgeIn
  have hres := rowS_resolvente (C := pathRow n t choice) (D := Chain418.edge n t (choice t))
    (Chain418.x_inside n t) hC hD (pathRow_not_false n t choice) (edge_not_true ht (choice t))
  have hR : ∀ p ∈ resolvente (Chain418.x n t) (pathRow n t choice)
      (Chain418.edge n t (choice t)), p.1 < Chain418.dim n := by
    intro p hp
    rw [resolvente, List.mem_dedup, List.mem_append] at hp
    rcases hp with hp | hp
    · exact hC p ((Chain418.remove_iff _ _ _ _).mp hp).1
    · exact hD p ((Chain418.remove_iff _ _ _ _).mp hp).1
  unfold pathS X
  rw [← hres]
  ext q
  rw [mem_rowS (pathRow_bounded (show t + 1 ≤ n by omega) choice), mem_rowS hR]
  exact (mem_pathRow_resolvente ht choice _).symm

/-- Uma cláusula sem as letras eliminadas sobrevive a toda a sucessão de mortes. -/
theorem mem_mortesS_of_semLetra {n : ℕ} {c : Finset (Fin n × Bool)} :
    ∀ (l : List (Fin n)) (S : Finset (Finset (Fin n × Bool))),
      c ∈ S → (∀ i ∈ l, semLetra i c = true) → c ∈ mortesS l S := by
  intro l
  induction l with
  | nil =>
    intro S hc _
    exact hc
  | cons i l ih =>
    intro S hc hsem
    apply ih (morteS i S)
    · unfold morteS
      exact Finset.mem_union.mpr (Or.inl
        (Finset.mem_filter.mpr ⟨hc, hsem i (by simp)⟩))
    · intro j hj
      exact hsem j (by simp [hj])

/-- O passo do caminho é produzido pela morte do pivô na sombra. -/
theorem pathS_succ_mem_morteS {n t : ℕ} (ht : t < n) (choice : ℕ → Bool)
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool)))
    (hpath : pathS n t choice ∈ S) (hedge : rowS n (Chain418.edge n t (choice t)) ∈ S) :
    pathS n (t + 1) choice ∈ morteS (X n t) S := by
  have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
    (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht, choice t, rfl⟩))
  have hC : ∀ p ∈ pathRow n t choice, p.1 < Chain418.dim n :=
    pathRow_bounded (Nat.le_of_lt ht) choice
  have hD : ∀ p ∈ Chain418.edge n t (choice t), p.1 < Chain418.dim n :=
    Chain418.bounded n _ edgeIn
  have hpt : (X n t, true) ∈ pathS n t choice := by
    unfold pathS
    rw [mem_rowS hC]
    exact (mem_pathRow n t choice _).mpr (Or.inl rfl)
  have hpf : (X n t, false) ∉ pathS n t choice := by
    intro hm
    exact pathRow_not_false n t choice ((mem_rowS hC _).mp hm)
  have hef : (X n t, false) ∈ rowS n (Chain418.edge n t (choice t)) := by
    rw [mem_rowS hD]
    exact List.mem_cons_self
  have het : (X n t, true) ∉ rowS n (Chain418.edge n t (choice t)) := by
    intro hm
    exact edge_not_true ht (choice t) ((mem_rowS hD _).mp hm)
  have hpos : soAfirma (X n t) (pathS n t choice) = true := by
    simp [soAfirma, hpt, hpf]
  have hneg : soNega (X n t) (rowS n (Chain418.edge n t (choice t))) = true := by
    simp [soNega, hef, het]
  rw [pathS_succ ht choice]
  unfold morteS
  apply Finset.mem_union.mpr (Or.inr ?_)
  refine Finset.mem_image.mpr
    ⟨(pathS n t choice, rowS n (Chain418.edge n t (choice t))), ?_, rfl⟩
  rw [Finset.mem_product, Finset.mem_filter, Finset.mem_filter]
  exact ⟨⟨hpath, hpos⟩, ⟨hedge, hneg⟩⟩

/-- Uma aresta não contém nenhum pivô de uma etapa anterior. -/
theorem edge_semLetra_of_lt {n j t : ℕ} (hjt : j < t) (ht : t < n) (choice : ℕ → Bool) :
    semLetra (X n j) (rowS n (Chain418.edge n t (choice t))) = true := by
  have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
    (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht, choice t, rfl⟩))
  have hD : ∀ p ∈ Chain418.edge n t (choice t), p.1 < Chain418.dim n :=
    Chain418.bounded n _ edgeIn
  have hx (b : Bool) : (Chain418.x n j, b) ∉ Chain418.edge n t (choice t) := by
    intro hp
    rw [Chain418.edge, List.mem_cons, List.mem_cons, List.mem_singleton] at hp
    rcases hp with he | he | he
    · have he' := congrArg Prod.fst he
      change Chain418.x n j = Chain418.x n t at he'
      unfold Chain418.x at he'
      omega
    · have he' := congrArg Prod.fst he
      change Chain418.x n j = Chain418.side n t (choice t) at he'
      have hd := Chain418.disjoint (n := n) (i := t) (t := j) ht (by omega) (choice t)
      omega
    · have he' := congrArg Prod.fst he
      change Chain418.x n j = Chain418.x n (t + 1) at he'
      unfold Chain418.x at he'
      omega
  have hpos : (X n j, true) ∉ rowS n (Chain418.edge n t (choice t)) := by
    intro hm
    exact hx true ((mem_rowS hD _).mp hm)
  have hneg : (X n j, false) ∉ rowS n (Chain418.edge n t (choice t)) := by
    intro hm
    exact hx false ((mem_rowS hD _).mp hm)
  simp [semLetra, hpos, hneg]

/-- O caminho até `t` pertence à sombra depois das mortes dos `t` primeiros pivôs. -/
theorem pathS_mem_mortesS {n : ℕ} (choice : ℕ → Bool) : ∀ t, t ≤ n →
    pathS n t choice ∈ mortesS ((List.range t).map (X n)) (sombra (chainCNF n)) := by
  intro t
  induction t with
  | zero =>
    intro _
    change rowS n [(Chain418.x n 0, true)] ∈ sombra (chainCNF n)
    exact rowS_mem_sombra_chainCNF (by simp [Chain418.chain])
  | succ t ih =>
    intro ht
    have ht' : t < n := by omega
    have hpath : pathS n t choice ∈
        mortesS ((List.range t).map (X n)) (sombra (chainCNF n)) := ih (by omega)
    have edgeIn : Chain418.edge n t (choice t) ∈ Chain418.chain n :=
      (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨t, ht', choice t, rfl⟩))
    have hedge : rowS n (Chain418.edge n t (choice t)) ∈
        mortesS ((List.range t).map (X n)) (sombra (chainCNF n)) := by
      apply mem_mortesS_of_semLetra ((List.range t).map (X n)) (sombra (chainCNF n))
        (rowS_mem_sombra_chainCNF edgeIn)
      intro i hi
      obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hi
      exact edge_semLetra_of_lt (List.mem_range.mp hj) ht' choice
    rw [List.range_succ, List.map_append, List.map_cons, List.map_nil, mortesS_append]
    exact pathS_succ_mem_morteS ht' choice _ hpath hedge

/-- A cláusula final associada a uma escolha booleana. -/
def finalS (n : ℕ) (choice : Fin n → Bool) : Finset (Fin (Chain418.dim n) × Bool) :=
  Finset.univ.image fun j : Fin n =>
    (⟨Chain418.side n j (Chain418.extend choice j),
      Chain418.inside j.isLt _⟩, true)

/-- A imagem de uma escolha contém sua letra em cada posto. -/
theorem mem_finalS (n : ℕ) (choice : Fin n → Bool) (j : Fin n) :
    (⟨Chain418.side n j (Chain418.extend choice j),
      Chain418.inside j.isLt _⟩, true) ∈ finalS n choice := by
  exact Finset.mem_image.mpr ⟨j, Finset.mem_univ _, rfl⟩

/-- Escolhas diferentes não produzem a mesma cláusula final. -/
theorem finalS_injective (n : ℕ) : Function.Injective (finalS n) := by
  intro u v huv
  funext j
  have hu := mem_finalS n u j
  rw [huv] at hu
  obtain ⟨i, _, he⟩ := Finset.mem_image.mp hu
  have hs : Chain418.side n i (Chain418.extend v i) =
      Chain418.side n j (Chain418.extend u j) := congrArg (fun p => p.1.1) he
  have hij := (Chain418.side_eq i.isLt j.isLt).mp hs
  have hfin : i = j := Fin.ext hij.1
  subst i
  have hv := hij.2
  simpa [Chain418.extend, j.isLt] using hv.symm

/-- A unitária negativa do último pivô é limitada. -/
theorem lastUnit_bounded (n : ℕ) :
    ∀ p ∈ [(Chain418.x n n, false)], p.1 < Chain418.dim n := by
  intro p hp
  rw [List.mem_singleton] at hp
  subst p
  exact Chain418.x_inside n n

/-- A unitária final não contém nenhum pivô anterior. -/
theorem lastUnit_semLetra_of_lt {n j : ℕ} (hj : j < n) :
    semLetra (X n j) (rowS n [(Chain418.x n n, false)]) = true := by
  have hx (b : Bool) : (X n j, b) ∉ rowS n [(Chain418.x n n, false)] := by
    intro hm
    have hp := (mem_rowS (lastUnit_bounded n) _).mp hm
    rw [List.mem_singleton] at hp
    have he := congrArg Prod.fst hp
    change Chain418.x n j = Chain418.x n n at he
    unfold Chain418.x at he
    omega
  simp [semLetra, hx true, hx false]

/-- A última resolução crua retém exatamente os lados escolhidos. -/
theorem mem_pathRow_last_resolvent (n : ℕ) (choice : ℕ → Bool) (p : ℕ × Bool) :
    p ∈ resolvente (Chain418.x n n) (pathRow n n choice) [(Chain418.x n n, false)] ↔
      Chain418.picks n n choice p := by
  rw [resolvente, List.mem_dedup, List.mem_append, Chain418.remove_iff, mem_pathRow n n choice]
  have clean : TGLExt.OFechoTruncado.tira (Chain418.x n n) false
      [(Chain418.x n n, false)] = [] := by
    simp [TGLExt.OFechoTruncado.tira]
  rw [clean]
  constructor
  · rintro (⟨h | h, hn⟩ | hf)
    · contradiction
    · exact h
    · contradiction
  · intro h
    exact Or.inl ⟨Or.inr h, Chain418.different le_rfl h⟩

/-- As faces de `finalS` são exatamente os lados escolhidos até `n`. -/
theorem mem_finalS_iff_picks {n : ℕ} (u : Fin n → Bool)
    (q : Fin (Chain418.dim n) × Bool) :
    q ∈ finalS n u ↔ Chain418.picks n n (Chain418.extend u) (q.1.val, q.2) := by
  constructor
  · intro hq
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hq
    exact ⟨j.val, j.isLt, rfl⟩
  · intro hq
    obtain ⟨j, hj, he⟩ := hq
    refine Finset.mem_image.mpr ⟨⟨j, hj⟩, Finset.mem_univ _, ?_⟩
    apply Prod.ext
    · apply Fin.ext
      exact (congrArg Prod.fst he).symm
    · exact (congrArg Prod.snd he).symm

/-- A sombra da última resolução é a cláusula final indexada pela escolha. -/
theorem rowS_last_resolvent (n : ℕ) (u : Fin n → Bool) :
    rowS n (resolvente (Chain418.x n n) (pathRow n n (Chain418.extend u))
      [(Chain418.x n n, false)]) = finalS n u := by
  have hC : ∀ p ∈ pathRow n n (Chain418.extend u), p.1 < Chain418.dim n :=
    pathRow_bounded le_rfl (Chain418.extend u)
  have hD : ∀ p ∈ [(Chain418.x n n, false)], p.1 < Chain418.dim n := lastUnit_bounded n
  have hR : ∀ p ∈ resolvente (Chain418.x n n) (pathRow n n (Chain418.extend u))
      [(Chain418.x n n, false)], p.1 < Chain418.dim n := by
    intro p hp
    rw [resolvente, List.mem_dedup, List.mem_append] at hp
    rcases hp with hp | hp
    · exact hC p ((Chain418.remove_iff _ _ _ _).mp hp).1
    · exact hD p ((Chain418.remove_iff _ _ _ _).mp hp).1
  ext q
  rw [mem_rowS hR, mem_pathRow_last_resolvent, mem_finalS_iff_picks]

/-- A última morte produz `finalS` a partir do caminho e da unitária negativa. -/
theorem finalS_mem_morteS {n : ℕ} (u : Fin n → Bool)
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool)))
    (hpath : pathS n n (Chain418.extend u) ∈ S)
    (hunit : rowS n [(Chain418.x n n, false)] ∈ S) :
    finalS n u ∈ morteS (X n n) S := by
  have hC : ∀ p ∈ pathRow n n (Chain418.extend u), p.1 < Chain418.dim n :=
    pathRow_bounded le_rfl (Chain418.extend u)
  have hD : ∀ p ∈ [(Chain418.x n n, false)], p.1 < Chain418.dim n := lastUnit_bounded n
  have hpt : (X n n, true) ∈ pathS n n (Chain418.extend u) := by
    unfold pathS
    rw [mem_rowS hC]
    exact (mem_pathRow n n (Chain418.extend u) _).mpr (Or.inl rfl)
  have hpf : (X n n, false) ∉ pathS n n (Chain418.extend u) := by
    intro hm
    exact pathRow_not_false n n (Chain418.extend u) ((mem_rowS hC _).mp hm)
  have hef : (X n n, false) ∈ rowS n [(Chain418.x n n, false)] := by
    rw [mem_rowS hD]
    exact List.mem_cons_self
  have het : (X n n, true) ∉ rowS n [(Chain418.x n n, false)] := by
    rw [mem_rowS hD]
    simp
  have hpos : soAfirma (X n n) (pathS n n (Chain418.extend u)) = true := by
    simp [soAfirma, hpt, hpf]
  have hneg : soNega (X n n) (rowS n [(Chain418.x n n, false)]) = true := by
    simp [soNega, hef, het]
  have hres := rowS_resolvente (C := pathRow n n (Chain418.extend u))
    (D := [(Chain418.x n n, false)]) (Chain418.x_inside n n) hC hD
    (pathRow_not_false n n (Chain418.extend u)) (by simp)
  rw [← rowS_last_resolvent n u, hres]
  unfold morteS
  apply Finset.mem_union.mpr (Or.inr ?_)
  refine Finset.mem_image.mpr
    ⟨(pathS n n (Chain418.extend u), rowS n [(Chain418.x n n, false)]), ?_, rfl⟩
  rw [Finset.mem_product, Finset.mem_filter, Finset.mem_filter]
  exact ⟨⟨hpath, hpos⟩, ⟨hunit, hneg⟩⟩

/-- Toda cláusula final aparece depois de toda a ordem de eliminação. -/
theorem finalS_mem_mortesS_elim (n : ℕ) (u : Fin n → Bool) :
    finalS n u ∈ mortesS (elim n) (sombra (chainCNF n)) := by
  have hpath : pathS n n (Chain418.extend u) ∈
      mortesS ((List.range n).map (X n)) (sombra (chainCNF n)) :=
    pathS_mem_mortesS (Chain418.extend u) n le_rfl
  have unitIn : [(Chain418.x n n, false)] ∈ Chain418.chain n := by
    simp [Chain418.chain]
  have hunit : rowS n [(Chain418.x n n, false)] ∈
      mortesS ((List.range n).map (X n)) (sombra (chainCNF n)) := by
    apply mem_mortesS_of_semLetra ((List.range n).map (X n)) (sombra (chainCNF n))
      (rowS_mem_sombra_chainCNF unitIn)
    intro i hi
    obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hi
    exact lastUnit_semLetra_of_lt (List.mem_range.mp hj)
  have hfinal := finalS_mem_morteS u _ hpath hunit
  unfold elim
  rw [List.range_succ, List.map_append, List.map_cons, List.map_nil, mortesS_append]
  exact hfinal

/-- Há pelo menos `2^n` cláusulas na sombra depois da eliminação. -/
theorem chain_mortesS_lower (n : ℕ) :
    2 ^ n ≤ (mortesS (elim n) (sombra (chainCNF n))).card := by
  let F := mortesS (elim n) (sombra (chainCNF n))
  let key : (Fin n → Bool) → ↥F := fun u =>
    ⟨finalS n u, finalS_mem_mortesS_elim n u⟩
  have inj : Function.Injective key := by
    intro u v huv
    apply finalS_injective n
    exact congrArg Subtype.val huv
  have hh := Fintype.card_le_of_injective key inj
  rw [Fintype.card_coe F, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at hh
  exact hh

/-- A mesma cota para a sombra obtida pelas mortes sobre a CNF finita. -/
theorem chain_sombra_mortes_lower (n : ℕ) :
    2 ^ n ≤ (sombra (mortes (elim n) (chainCNF n))).card := by
  rw [as_sombras_comutam]
  exact chain_mortesS_lower n

end Chain418.MortesS

#print axioms Chain418.MortesS.rowS_mem_sombra_chainCNF
#print axioms Chain418.MortesS.pathS_succ
#print axioms Chain418.MortesS.mem_mortesS_of_semLetra
#print axioms Chain418.MortesS.pathS_succ_mem_morteS
#print axioms Chain418.MortesS.pathS_mem_mortesS
#print axioms Chain418.MortesS.rowS_last_resolvent
#print axioms Chain418.MortesS.finalS_mem_mortesS_elim
#print axioms Chain418.MortesS.chain_mortesS_lower
#print axioms Chain418.MortesS.chain_sombra_mortes_lower
#print axioms Chain418.MortesS.finalS_injective



set_option autoImplicit false

/-!
# A cota da cadeia na ordem canônica da máquina

A involução que reverte as letras envia os pivôs descendentes `X n t` aos
índices canônicos `t`.  Este arquivo transporta a cota já provada para essa
ordem.  O resultado é um residual intermediário sobre a CNF renomeada, não um
teorema terminal sobre a máquina sem renomeação.
-/

namespace Chain418.MortesS.Canonico

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide

/-- A reversão `i ↦ dim n − 1 − i` como função em `Fin`. -/
def rev (n : ℕ) (i : Fin (Chain418.dim n)) : Fin (Chain418.dim n) :=
  ⟨Chain418.dim n - 1 - i.val, by
    have hi := i.isLt
    omega⟩

/-- A reversão é involutiva. -/
theorem rev_involutive (n : ℕ) : Function.Involutive (rev n) := by
  intro i
  apply Fin.ext
  have hi := i.isLt
  change Chain418.dim n - 1 - (Chain418.dim n - 1 - i.val) = i.val
  omega

/-- A equivalência que reverte as letras. -/
def mirror (n : ℕ) : Fin (Chain418.dim n) ≃ Fin (Chain418.dim n) where
  toFun := rev n
  invFun := rev n
  left_inv := rev_involutive n
  right_inv := rev_involutive n

/-- A reversão envia o pivô descendente da etapa `t` ao índice `t`. -/
theorem mirror_X {n t : ℕ} (ht : t ≤ n) :
    mirror n (Chain418.MortesS.X n t) =
      (⟨t, by simp [Chain418.dim]; omega⟩ : Fin (Chain418.dim n)) := by
  apply Fin.ext
  change Chain418.dim n - 1 - Chain418.x n t = t
  unfold Chain418.dim Chain418.x
  omega

/-- A equivalência induzida nas faces, sem alterar o sinal. -/
def faceEquiv (n : ℕ) : (Fin (Chain418.dim n) × Bool) ≃ (Fin (Chain418.dim n) × Bool) :=
  Equiv.prodCongr (mirror n) (Equiv.refl Bool)

/-- Renomeação de uma cláusula da sombra. -/
def rowMap (n : ℕ) (c : Finset (Fin (Chain418.dim n) × Bool)) :
    Finset (Fin (Chain418.dim n) × Bool) := c.map (faceEquiv n).toEmbedding

@[simp] theorem mem_rowMap {n : ℕ} {c : Finset (Fin (Chain418.dim n) × Bool)}
    {q : Fin (Chain418.dim n) × Bool} :
    q ∈ rowMap n c ↔ ∃ p ∈ c, faceEquiv n p = q := by
  unfold rowMap
  exact Finset.mem_map

/-- A renomeação de cláusulas é injetiva. -/
theorem rowMap_injective (n : ℕ) : Function.Injective (rowMap n) := by
  intro c d hcd
  ext q
  have hq := congrArg (fun e : Finset (Fin (Chain418.dim n) × Bool) =>
    faceEquiv n q ∈ e) hcd
  have hm (e : Finset (Fin (Chain418.dim n) × Bool)) :
      faceEquiv n q ∈ rowMap n e ↔ q ∈ e := by
    rw [mem_rowMap]
    constructor
    · rintro ⟨p, hp, he⟩
      have h : p = q := (faceEquiv n).injective he
      rwa [h] at hp
    · intro h
      exact ⟨q, h, rfl⟩
  rw [← hm c, ← hm d]
  exact eq_iff_iff.mp hq

/-- A renomeação de cláusulas como embedding. -/
def rowEmbedding (n : ℕ) : Finset (Fin (Chain418.dim n) × Bool) ↪
    Finset (Fin (Chain418.dim n) × Bool) where
  toFun := rowMap n
  inj' := rowMap_injective n

/-- Renomeação de toda uma sombra. -/
def shadowMap (n : ℕ) (S : Finset (Finset (Fin (Chain418.dim n) × Bool))) :
    Finset (Finset (Fin (Chain418.dim n) × Bool)) := S.map (rowEmbedding n)

@[simp] theorem mem_shadowMap {n : ℕ} {S : Finset (Finset (Fin (Chain418.dim n) × Bool))}
    {c : Finset (Fin (Chain418.dim n) × Bool)} :
    c ∈ shadowMap n S ↔ ∃ d ∈ S, rowMap n d = c := by
  simp [shadowMap, rowEmbedding]

/-- A renomeação preserva o número de cláusulas da sombra. -/
@[simp] theorem card_shadowMap (n : ℕ) (S : Finset (Finset (Fin (Chain418.dim n) × Bool))) :
    (shadowMap n S).card = S.card := by
  simp [shadowMap]

@[simp] theorem mirror_mem_rowMap (n : ℕ) (p c) :
    faceEquiv n p ∈ rowMap n c ↔ p ∈ c := by
  rw [mem_rowMap]
  constructor
  · rintro ⟨q, hq, he⟩
    have hqp : q = p := (faceEquiv n).injective he
    simpa [hqp] using hq
  · intro hp
    exact ⟨p, hp, rfl⟩

@[simp] theorem mem_face_rowMap (n : ℕ) (i : Fin (Chain418.dim n)) (b : Bool)
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    (mirror n i, b) ∈ rowMap n c ↔ (i, b) ∈ c := by
  change faceEquiv n (i, b) ∈ rowMap n c ↔ (i, b) ∈ c
  exact mirror_mem_rowMap n (i, b) c

/-- As três condições usadas por `morteS` são invariantes pela renomeação. -/
theorem semLetra_rowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    semLetra (mirror n i) (rowMap n c) = semLetra i c := by
  simp only [semLetra, mem_face_rowMap]

theorem soAfirma_rowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    soAfirma (mirror n i) (rowMap n c) = soAfirma i c := by
  simp only [soAfirma, mem_face_rowMap]

theorem soNega_rowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    soNega (mirror n i) (rowMap n c) = soNega i c := by
  simp only [soNega, mem_face_rowMap]

/-- A renomeação preserva uniões de cláusulas. -/
theorem rowMap_union (n : ℕ) (c d : Finset (Fin (Chain418.dim n) × Bool)) :
    rowMap n (c ∪ d) = rowMap n c ∪ rowMap n d := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_rowMap.mp hq
    rcases Finset.mem_union.mp hp with hp | hp
    · exact Finset.mem_union.mpr (Or.inl (mem_rowMap.mpr ⟨p, hp, rfl⟩))
    · exact Finset.mem_union.mpr (Or.inr (mem_rowMap.mpr ⟨p, hp, rfl⟩))
  · intro hq
    rcases Finset.mem_union.mp hq with hq | hq
    · obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq
      exact mem_rowMap.mpr ⟨p, Finset.mem_union.mpr (Or.inl hp), hface⟩
    · obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq
      exact mem_rowMap.mpr ⟨p, Finset.mem_union.mpr (Or.inr hp), hface⟩

/-- A renomeação comuta com a retirada do pivô. -/
theorem rowMap_filter_ne (n : ℕ) (i : Fin (Chain418.dim n))
    (c : Finset (Fin (Chain418.dim n) × Bool)) :
    rowMap n (c.filter (fun p => p.1 ≠ i)) =
      (rowMap n c).filter (fun p => p.1 ≠ mirror n i) := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_rowMap.mp hq
    have hp' := Finset.mem_filter.mp hp
    apply Finset.mem_filter.mpr
    refine ⟨(mirror_mem_rowMap n p c).mpr hp'.1, ?_⟩
    change mirror n p.1 ≠ mirror n i
    exact fun he => hp'.2 ((mirror n).injective he)
  · intro hq
    have hq' := Finset.mem_filter.mp hq
    obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq'.1
    subst q
    apply (mirror_mem_rowMap n p _).mpr
    apply Finset.mem_filter.mpr
    refine ⟨hp, ?_⟩
    intro he
    apply hq'.2
    change mirror n p.1 = mirror n i
    exact congrArg (mirror n) he

/-- A renomeação do resolvente usado por `morteS`. -/
theorem rowMap_resolvent (n : ℕ) (i : Fin (Chain418.dim n))
    (c d : Finset (Fin (Chain418.dim n) × Bool)) :
    rowMap n ((c ∪ d).filter (fun p => p.1 ≠ i)) =
      ((rowMap n c ∪ rowMap n d).filter (fun p => p.1 ≠ mirror n i)) := by
  rw [rowMap_filter_ne, rowMap_union]

/-- Renomeação de uma cláusula finita, literal a literal. -/
def canonClause (n : ℕ) (C : Clausula (Chain418.dim n)) : Clausula (Chain418.dim n) :=
  C.map (fun l => ⟨mirror n l.var, l.pos⟩)

/-- A CNF da cadeia depois da reversão das letras. -/
def canonCNF (n : ℕ) : CNF (Chain418.dim n) :=
  (Chain418.MortesS.chainCNF n).map (canonClause n)

/-- `marca` comuta com a renomeação de cada cláusula. -/
theorem marca_canonClause (n : ℕ) (C : Clausula (Chain418.dim n)) :
    marca (canonClause n C) = rowMap n (marca C) := by
  ext q
  have hm : q ∈ marca (canonClause n C) ↔
      ∃ l ∈ C, (mirror n l.var, l.pos) = q := by
    simp only [marca, canonClause, List.mem_toFinset, List.map_map, List.mem_map,
      Function.comp_apply]
  rw [hm]
  constructor
  · rintro ⟨l, hl, he⟩
    refine mem_rowMap.mpr ⟨(l.var, l.pos), ?_, he⟩
    exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, rfl⟩)
  · intro hq
    obtain ⟨p, hp, hface⟩ := mem_rowMap.mp hq
    obtain ⟨l, hl, hpEq⟩ := List.mem_map.mp (List.mem_toFinset.mp hp)
    subst p
    exact ⟨l, hl, hface⟩

/-- A sombra da CNF renomeada é a imagem da sombra original. -/
theorem sombra_canonCNF (n : ℕ) :
    sombra (canonCNF n) = shadowMap n (sombra (Chain418.MortesS.chainCNF n)) := by
  ext q
  constructor
  · intro hq
    obtain ⟨C, hC, hqC⟩ := List.mem_map.mp (List.mem_toFinset.mp hq)
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
    apply mem_shadowMap.mpr
    refine ⟨marca D, ?_, ?_⟩
    · exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨D, hD, rfl⟩)
    · rw [← marca_canonClause]
      exact hqC
  · intro hq
    obtain ⟨d, hd, rfl⟩ := mem_shadowMap.mp hq
    obtain ⟨C, hC, hdc⟩ := List.mem_map.mp (List.mem_toFinset.mp hd)
    subst d
    apply List.mem_toFinset.mpr
    apply List.mem_map.mpr
    refine ⟨canonClause n C, ?_, marca_canonClause n C⟩
    exact List.mem_map.mpr ⟨C, hC, rfl⟩

/-- Uma morte comuta com a renomeação da sombra. -/
theorem morteS_shadowMap (n : ℕ) (i : Fin (Chain418.dim n))
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool))) :
    shadowMap n (morteS i S) = morteS (mirror n i) (shadowMap n S) := by
  ext c
  constructor
  · intro hc
    obtain ⟨d, hd, rfl⟩ := mem_shadowMap.mp hc
    unfold morteS at hd
    rcases Finset.mem_union.mp hd with hd | hd
    · have hd' := Finset.mem_filter.mp hd
      unfold morteS
      apply Finset.mem_union.mpr (Or.inl ?_)
      apply Finset.mem_filter.mpr
      refine ⟨mem_shadowMap.mpr ⟨d, hd'.1, rfl⟩, ?_⟩
      rw [semLetra_rowMap]
      exact hd'.2
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp hd
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(rowMap n a, rowMap n b), ?_, (rowMap_resolvent n i a b).symm⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨mem_shadowMap.mpr ⟨a, ha.1, rfl⟩, ?_⟩
        rw [soAfirma_rowMap]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨mem_shadowMap.mpr ⟨b, hb.1, rfl⟩, ?_⟩
        rw [soNega_rowMap]
        exact hb.2
  · intro hc
    unfold morteS at hc
    rcases Finset.mem_union.mp hc with hc | hc
    · have hc' := Finset.mem_filter.mp hc
      obtain ⟨d, hd, rfl⟩ := mem_shadowMap.mp hc'.1
      have hsem : semLetra i d = true := by
        rw [← semLetra_rowMap n i d]
        exact hc'.2
      apply mem_shadowMap.mpr
      refine ⟨d, ?_, rfl⟩
      unfold morteS
      exact Finset.mem_union.mpr (Or.inl (Finset.mem_filter.mpr ⟨hd, hsem⟩))
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp hc
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      obtain ⟨a₀, ha₀, rfl⟩ := mem_shadowMap.mp ha.1
      obtain ⟨b₀, hb₀, rfl⟩ := mem_shadowMap.mp hb.1
      apply mem_shadowMap.mpr
      refine ⟨(a₀ ∪ b₀).filter (fun p => p.1 ≠ i), ?_, rowMap_resolvent n i a₀ b₀⟩
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(a₀, b₀), ?_, rfl⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨ha₀, ?_⟩
        rw [← soAfirma_rowMap n i a₀]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨hb₀, ?_⟩
        rw [← soNega_rowMap n i b₀]
        exact hb.2

/-- Toda sucessão de mortes comuta com a renomeação. -/
theorem mortesS_shadowMap (n : ℕ) : ∀ (l : List (Fin (Chain418.dim n)))
    (S : Finset (Finset (Fin (Chain418.dim n) × Bool))),
    shadowMap n (mortesS l S) = mortesS (l.map (mirror n)) (shadowMap n S) := by
  intro l
  induction l with
  | nil =>
    intro S
    rfl
  | cons i l ih =>
    intro S
    change shadowMap n (mortesS l (morteS i S)) =
      mortesS (l.map (mirror n)) (morteS (mirror n i) (shadowMap n S))
    rw [ih, morteS_shadowMap]

/-- Os primeiros pivôs renomeados são o prefixo canônico de `finRange`. -/
theorem mirror_range_X (n : ℕ) : ∀ k, k ≤ n + 1 →
    (List.range k).map (fun t => mirror n (Chain418.MortesS.X n t)) =
      (List.finRange (Chain418.dim n)).take k := by
  intro k
  induction k with
  | zero =>
    intro _
    rfl
  | succ k ih =>
    intro hk
    have hkdim : k < Chain418.dim n := by
      simp [Chain418.dim]
      omega
    rw [List.range_succ, List.map_append, List.map_cons, List.map_nil, ih (by omega),
      take_finRange k hkdim, mirror_X (by omega)]

/-- A ordem descendente inteira é renomeada para o prefixo canônico. -/
theorem mirror_elim (n : ℕ) :
    (Chain418.MortesS.elim n).map (mirror n) =
      (List.finRange (Chain418.dim n)).take (n + 1) := by
  unfold Chain418.MortesS.elim
  rw [List.map_map]
  exact mirror_range_X n (n + 1) le_rfl

/-- A sombra final renomeada é a sombra na ordem canônica da CNF renomeada. -/
theorem shadowMap_mortesS_elim (n : ℕ) :
    shadowMap n (mortesS (Chain418.MortesS.elim n)
      (sombra (Chain418.MortesS.chainCNF n))) =
    mortesS ((List.finRange (Chain418.dim n)).take (n + 1)) (sombra (canonCNF n)) := by
  rw [mortesS_shadowMap, mirror_elim, ← sombra_canonCNF]

/-- Cota exponencial intermediária na ordem canônica da máquina. -/
theorem chain_mortesS_canonico_lower (n : ℕ) :
    2 ^ n ≤ (mortesS ((List.finRange (Chain418.dim n)).take (n + 1))
      (sombra (canonCNF n))).card := by
  rw [← shadowMap_mortesS_elim, card_shadowMap]
  exact Chain418.MortesS.chain_mortesS_lower n

/-- A mesma cota residual para a sombra das mortes sobre a CNF renomeada. -/
theorem chain_sombra_mortes_canonico_lower (n : ℕ) :
    2 ^ n ≤ (sombra (mortes ((List.finRange (Chain418.dim n)).take (n + 1))
      (canonCNF n))).card := by
  rw [as_sombras_comutam]
  exact chain_mortesS_canonico_lower n

end Chain418.MortesS.Canonico

#print axioms Chain418.MortesS.Canonico.morteS_shadowMap
#print axioms Chain418.MortesS.Canonico.mortesS_shadowMap
#print axioms Chain418.MortesS.Canonico.mirror_elim
#print axioms Chain418.MortesS.Canonico.shadowMap_mortesS_elim
#print axioms Chain418.MortesS.Canonico.chain_mortesS_canonico_lower
#print axioms Chain418.MortesS.Canonico.chain_sombra_mortes_canonico_lower



set_option autoImplicit false

/-!
# A cota da cadeia na representação crua da máquina

Este módulo identifica a CNF canônica com a conversão de uma fórmula crua e
preenche as letras excedentes da representação na fita.  A cota obtida é um
residual intermediário para as primeiras `n+1` rodadas, não uma afirmação
`P ≠ NP` nem uma cota inferior universal de tempo.
-/

namespace Chain418.MortesS.NaMaquina

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide
open TGLExt.AMaquinaDasMortesNaFita (inicial rodada)
open Chain418.MortesS.Canonico

/-- Uma cláusula crua depois da reversão canônica das letras. -/
def canonRawClause (n : ℕ) (C : Chain418.Row) : Chain418.Row :=
  C.map (fun p =>
    ((mirror n (lit (Chain418.dim n) (by simp [Chain418.dim]) p).var).val, p.2))

/-- A cadeia crua com os índices invertidos. -/
def canonRaw (n : ℕ) : List (List (ℕ × Bool)) :=
  (Chain418.chain n).map (canonRawClause n)

/-- A cláusula canônica é a conversão da cláusula crua invertida. -/
theorem canonClause_comoC (n : ℕ) (C : Chain418.Row) :
    canonClause n (comoC (Chain418.dim n) (by simp [Chain418.dim]) C) =
      comoC (Chain418.dim n) (by simp [Chain418.dim]) (canonRawClause n C) := by
  unfold canonClause canonRawClause comoC
  rw [List.map_map, List.map_map]
  apply List.map_congr_left
  intro p _
  simp only [Function.comp_apply]
  let m : Fin (Chain418.dim n) :=
    mirror n (lit (Chain418.dim n) (by simp [Chain418.dim]) p).var
  change ({ var := m, pos := p.2 } : Literal (Chain418.dim n)) =
    { var := ⟨m.val % Chain418.dim n, Nat.mod_lt _ (by simp [Chain418.dim])⟩, pos := p.2 }
  cases m with
  | mk m hm =>
    simp [Nat.mod_eq_of_lt hm]

/-- A CNF canônica é exatamente `comoCNF` da cadeia crua invertida. -/
theorem canonCNF_eq_comoCNF (n : ℕ) :
    canonCNF n = comoCNF (Chain418.dim n) (by simp [Chain418.dim]) (canonRaw n) := by
  unfold canonCNF Chain418.MortesS.chainCNF comoCNF canonRaw
  rw [List.map_map, List.map_map]
  apply List.map_congr_left
  intro C _
  exact canonClause_comoC n C

/-- Todos os índices da fórmula crua canônica são menores que `dim n`. -/
theorem canonRaw_bounded (n : ℕ) :
    ∀ C ∈ canonRaw n, ∀ q ∈ C, q.1 < Chain418.dim n := by
  intro C hC q hq
  obtain ⟨D, _, rfl⟩ := List.mem_map.mp hC
  obtain ⟨p, _, rfl⟩ := List.mem_map.mp hq
  exact (mirror n (lit (Chain418.dim n) (by simp [Chain418.dim]) p).var).isLt

/-- A cadeia original contém uma face crua de índice zero. -/
theorem chain_has_zero (n : ℕ) : ∃ C ∈ Chain418.chain n, (0, true) ∈ C := by
  cases n with
  | zero =>
    refine ⟨[(Chain418.x 0 0, true)], by simp [Chain418.chain], ?_⟩
    simp [Chain418.x]
  | succ n =>
    refine ⟨Chain418.edge (n + 1) n true,
      (Chain418.rows _ _).mpr (Or.inr (Or.inr ⟨n, Nat.lt_succ_self n, true, rfl⟩)), ?_⟩
    have hs : Chain418.side (n + 1) n true = 0 := by
      unfold Chain418.side
      simp only [Bool.toNat_true]
      omega
    simp [Chain418.edge, hs]

/-- A fórmula crua canônica contém a última letra de `Fin (dim n)`. -/
theorem canonRaw_has_last (n : ℕ) :
    ∃ C ∈ canonRaw n, (Chain418.dim n - 1, true) ∈ C := by
  obtain ⟨C, hC, hzero⟩ := chain_has_zero n
  refine ⟨canonRawClause n C, List.mem_map.mpr ⟨C, hC, rfl⟩, ?_⟩
  apply List.mem_map.mpr
  refine ⟨(0, true), hzero, ?_⟩
  simp [mirror, rev, lit]

/-- O comprimento da representação na fita acomoda todas as letras canônicas. -/
theorem dim_le_tapeL (n : ℕ) :
    Chain418.dim n ≤ (codificaSoFormula (canonRaw n)).length := by
  obtain ⟨C, hC, hq⟩ := canonRaw_has_last n
  have hi := (AMaquinaDasMortesNaFita.indices (canonRaw n)).1 C hC
    (Chain418.dim n - 1, true) hq
  have hd : 0 < Chain418.dim n := by simp [Chain418.dim]
  omega

/-- Inclusão das primeiras `d` letras em `Fin L`. -/
def pad {d L : ℕ} (h : d ≤ L) (i : Fin d) : Fin L := Fin.castLE h i

theorem pad_injective {d L : ℕ} (h : d ≤ L) : Function.Injective (pad h) := by
  intro i j he
  apply Fin.ext
  exact congrArg (fun k : Fin L => k.val) he

/-- Inclusão correspondente nas faces. -/
def padFace {d L : ℕ} (h : d ≤ L) : (Fin d × Bool) ↪ (Fin L × Bool) where
  toFun p := (pad h p.1, p.2)
  inj' := by
    intro p q he
    apply Prod.ext
    · exact pad_injective h (congrArg (fun r : Fin L × Bool => r.1) he)
    · exact congrArg (fun r : Fin L × Bool => r.2) he

/-- Inclusão de uma cláusula pequena nas faces grandes. -/
def padRow {d L : ℕ} (h : d ≤ L) (c : Finset (Fin d × Bool)) : Finset (Fin L × Bool) :=
  c.map (padFace h)

@[simp] theorem mem_padRow {d L : ℕ} {h : d ≤ L} {c : Finset (Fin d × Bool)} {q : Fin L × Bool} :
    q ∈ padRow h c ↔ ∃ p ∈ c, padFace h p = q := by
  unfold padRow
  exact Finset.mem_map

/-- A inclusão de cláusulas é injetiva. -/
theorem padRow_injective {d L : ℕ} (h : d ≤ L) : Function.Injective (padRow h) := by
  intro c d' hcd
  ext q
  have hq := congrArg (fun e : Finset (Fin L × Bool) => padFace h q ∈ e) hcd
  have hm (e : Finset (Fin d × Bool)) : padFace h q ∈ padRow h e ↔ q ∈ e := by
    rw [mem_padRow]
    constructor
    · rintro ⟨p, hp, he⟩
      have he' : p = q := (padFace h).injective he
      rwa [he'] at hp
    · intro he
      exact ⟨q, he, rfl⟩
  rw [← hm c, ← hm d']
  exact eq_iff_iff.mp hq

/-- A inclusão de cláusulas como embedding. -/
def padRowEmbedding {d L : ℕ} (h : d ≤ L) : Finset (Fin d × Bool) ↪ Finset (Fin L × Bool) where
  toFun := padRow h
  inj' := padRow_injective h

/-- Inclusão de uma sombra pequena na sombra grande. -/
def padShadow {d L : ℕ} (h : d ≤ L) (S : Finset (Finset (Fin d × Bool))) :
    Finset (Finset (Fin L × Bool)) := S.map (padRowEmbedding h)

@[simp] theorem mem_padShadow {d L : ℕ} {h : d ≤ L} {S : Finset (Finset (Fin d × Bool))}
    {c : Finset (Fin L × Bool)} :
    c ∈ padShadow h S ↔ ∃ d' ∈ S, padRow h d' = c := by
  simp [padShadow, padRowEmbedding]

/-- O padding preserva a cardinalidade da sombra. -/
@[simp] theorem card_padShadow {d L : ℕ} (h : d ≤ L) (S : Finset (Finset (Fin d × Bool))) :
    (padShadow h S).card = S.card := by
  simp [padShadow]

@[simp] theorem pad_mem_padRow {d L : ℕ} (h : d ≤ L) (p : Fin d × Bool) (c : Finset (Fin d × Bool)) :
    padFace h p ∈ padRow h c ↔ p ∈ c := by
  rw [mem_padRow]
  constructor
  · rintro ⟨q, hq, he⟩
    have hqp : q = p := (padFace h).injective he
    simpa [hqp] using hq
  · intro hp
    exact ⟨p, hp, rfl⟩

@[simp] theorem mem_padFace {d L : ℕ} (h : d ≤ L) (i : Fin d) (b : Bool) (c : Finset (Fin d × Bool)) :
    (pad h i, b) ∈ padRow h c ↔ (i, b) ∈ c := by
  change padFace h (i, b) ∈ padRow h c ↔ (i, b) ∈ c
  exact pad_mem_padRow h (i, b) c

/-- Os predicados da morte são invariantes pelo padding. -/
theorem semLetra_padRow {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    semLetra (pad h i) (padRow h c) = semLetra i c := by
  simp only [semLetra, mem_padFace]

theorem soAfirma_padRow {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    soAfirma (pad h i) (padRow h c) = soAfirma i c := by
  simp only [soAfirma, mem_padFace]

theorem soNega_padRow {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    soNega (pad h i) (padRow h c) = soNega i c := by
  simp only [soNega, mem_padFace]

/-- O padding preserva uniões. -/
theorem padRow_union {d L : ℕ} (h : d ≤ L) (c d' : Finset (Fin d × Bool)) :
    padRow h (c ∪ d') = padRow h c ∪ padRow h d' := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_padRow.mp hq
    rcases Finset.mem_union.mp hp with hp | hp
    · exact Finset.mem_union.mpr (Or.inl (mem_padRow.mpr ⟨p, hp, rfl⟩))
    · exact Finset.mem_union.mpr (Or.inr (mem_padRow.mpr ⟨p, hp, rfl⟩))
  · intro hq
    rcases Finset.mem_union.mp hq with hq | hq
    · obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq
      exact mem_padRow.mpr ⟨p, Finset.mem_union.mpr (Or.inl hp), hface⟩
    · obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq
      exact mem_padRow.mpr ⟨p, Finset.mem_union.mpr (Or.inr hp), hface⟩

/-- O padding comuta com a retirada do pivô. -/
theorem padRow_filter_ne {d L : ℕ} (h : d ≤ L) (i : Fin d) (c : Finset (Fin d × Bool)) :
    padRow h (c.filter (fun p => p.1 ≠ i)) =
      (padRow h c).filter (fun p => p.1 ≠ pad h i) := by
  ext q
  constructor
  · intro hq
    obtain ⟨p, hp, rfl⟩ := mem_padRow.mp hq
    have hp' := Finset.mem_filter.mp hp
    apply Finset.mem_filter.mpr
    refine ⟨(pad_mem_padRow h p c).mpr hp'.1, ?_⟩
    change pad h p.1 ≠ pad h i
    exact fun he => hp'.2 (pad_injective h he)
  · intro hq
    have hq' := Finset.mem_filter.mp hq
    obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq'.1
    subst q
    apply (pad_mem_padRow h p _).mpr
    apply Finset.mem_filter.mpr
    refine ⟨hp, ?_⟩
    intro he
    apply hq'.2
    change pad h p.1 = pad h i
    exact congrArg (pad h) he

/-- O padding do resolvente usado por `morteS`. -/
theorem padRow_resolvent {d L : ℕ} (h : d ≤ L) (i : Fin d) (c d' : Finset (Fin d × Bool)) :
    padRow h ((c ∪ d').filter (fun p => p.1 ≠ i)) =
      ((padRow h c ∪ padRow h d').filter (fun p => p.1 ≠ pad h i)) := by
  rw [padRow_filter_ne, padRow_union]

/-- Uma morte pequena comuta com o padding da sombra. -/
theorem morteS_padShadow {d L : ℕ} (h : d ≤ L) (i : Fin d)
    (S : Finset (Finset (Fin d × Bool))) :
    padShadow h (morteS i S) = morteS (pad h i) (padShadow h S) := by
  ext c
  constructor
  · intro hc
    obtain ⟨e, he, rfl⟩ := mem_padShadow.mp hc
    unfold morteS at he
    rcases Finset.mem_union.mp he with he | he
    · have he' := Finset.mem_filter.mp he
      unfold morteS
      apply Finset.mem_union.mpr (Or.inl ?_)
      apply Finset.mem_filter.mpr
      refine ⟨mem_padShadow.mpr ⟨e, he'.1, rfl⟩, ?_⟩
      rw [semLetra_padRow]
      exact he'.2
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp he
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(padRow h a, padRow h b), ?_, (padRow_resolvent h i a b).symm⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨mem_padShadow.mpr ⟨a, ha.1, rfl⟩, ?_⟩
        rw [soAfirma_padRow]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨mem_padShadow.mpr ⟨b, hb.1, rfl⟩, ?_⟩
        rw [soNega_padRow]
        exact hb.2
  · intro hc
    unfold morteS at hc
    rcases Finset.mem_union.mp hc with hc | hc
    · have hc' := Finset.mem_filter.mp hc
      obtain ⟨e, he, rfl⟩ := mem_padShadow.mp hc'.1
      have hsem : semLetra i e = true := by
        rw [← semLetra_padRow h i e]
        exact hc'.2
      apply mem_padShadow.mpr
      refine ⟨e, ?_, rfl⟩
      unfold morteS
      exact Finset.mem_union.mpr (Or.inl (Finset.mem_filter.mpr ⟨he, hsem⟩))
    · obtain ⟨⟨a, b⟩, hab, rfl⟩ := Finset.mem_image.mp hc
      have ha := Finset.mem_filter.mp (Finset.mem_product.mp hab).1
      have hb := Finset.mem_filter.mp (Finset.mem_product.mp hab).2
      obtain ⟨a₀, ha₀, rfl⟩ := mem_padShadow.mp ha.1
      obtain ⟨b₀, hb₀, rfl⟩ := mem_padShadow.mp hb.1
      apply mem_padShadow.mpr
      refine ⟨(a₀ ∪ b₀).filter (fun p => p.1 ≠ i), ?_, padRow_resolvent h i a₀ b₀⟩
      unfold morteS
      apply Finset.mem_union.mpr (Or.inr ?_)
      apply Finset.mem_image.mpr
      refine ⟨(a₀, b₀), ?_, rfl⟩
      apply Finset.mem_product.mpr
      constructor
      · apply Finset.mem_filter.mpr
        refine ⟨ha₀, ?_⟩
        rw [← soAfirma_padRow h i a₀]
        exact ha.2
      · apply Finset.mem_filter.mpr
        refine ⟨hb₀, ?_⟩
        rw [← soNega_padRow h i b₀]
        exact hb.2

/-- Toda sucessão de mortes pequenas comuta com o padding. -/
theorem mortesS_padShadow {d L : ℕ} (h : d ≤ L) : ∀ (l : List (Fin d))
    (S : Finset (Finset (Fin d × Bool))),
    padShadow h (mortesS l S) = mortesS (l.map (pad h)) (padShadow h S) := by
  intro l
  induction l with
  | nil =>
    intro S
    rfl
  | cons i l ih =>
    intro S
    change padShadow h (mortesS l (morteS i S)) =
      mortesS (l.map (pad h)) (morteS (pad h i) (padShadow h S))
    rw [ih, morteS_padShadow]

/-- O padding preserva prefixos da ordem canônica. -/
theorem pad_take_finRange {d L : ℕ} (h : d ≤ L) : ∀ k, k ≤ d →
    ((List.finRange d).take k).map (pad h) = (List.finRange L).take k := by
  intro k
  induction k with
  | zero =>
    intro _
    rfl
  | succ k ih =>
    intro hk
    have hkd : k < d := by omega
    have hkL : k < L := by omega
    rw [take_finRange k hkd, List.map_append, List.map_cons, List.map_nil, ih (by omega),
      take_finRange k hkL]
    simp [pad]

/-- Padding de um literal finito. -/
def padLiteral {d L : ℕ} (h : d ≤ L) (l : Literal d) : Literal L :=
  ⟨pad h l.var, l.pos⟩

/-- Padding de uma cláusula finita. -/
def padClause {d L : ℕ} (h : d ≤ L) (C : Clausula d) : Clausula L :=
  C.map (padLiteral h)

/-- `marca` comuta com o padding de cláusulas. -/
theorem marca_padClause {d L : ℕ} (h : d ≤ L) (C : Clausula d) :
    marca (padClause h C) = padRow h (marca C) := by
  ext q
  have hm : q ∈ marca (padClause h C) ↔ ∃ l ∈ C, (pad h l.var, l.pos) = q := by
    simp only [marca, padClause, List.mem_toFinset, List.map_map, List.mem_map,
      Function.comp_apply, padLiteral]
  rw [hm]
  constructor
  · rintro ⟨l, hl, he⟩
    refine mem_padRow.mpr ⟨(l.var, l.pos), ?_, he⟩
    exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, rfl⟩)
  · intro hq
    obtain ⟨p, hp, hface⟩ := mem_padRow.mp hq
    obtain ⟨l, hl, hpEq⟩ := List.mem_map.mp (List.mem_toFinset.mp hp)
    subst p
    exact ⟨l, hl, hface⟩

/-- `comoC` comuta com o padding quando todos os índices crus cabem em `d`. -/
theorem comoC_pad {d L : ℕ} (hd : 0 < d) (hL : 0 < L) (h : d ≤ L)
    (C : List (ℕ × Bool)) (hC : ∀ q ∈ C, q.1 < d) :
    padClause h (comoC d hd C) = comoC L hL C := by
  unfold padClause comoC
  rw [List.map_map]
  apply List.map_congr_left
  intro q hq
  have hqd : q.1 < d := hC q hq
  have hqL : q.1 < L := lt_of_lt_of_le hqd h
  simp [padLiteral, pad, lit, Nat.mod_eq_of_lt hqd, Nat.mod_eq_of_lt hqL]

/-- A sombra da conversão crua comuta com o padding. -/
theorem sombra_comoCNF_pad {d L : ℕ} (hd : 0 < d) (hL : 0 < L) (h : d ≤ L)
    (f : List (List (ℕ × Bool))) (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < d) :
    padShadow h (sombra (comoCNF d hd f)) = sombra (comoCNF L hL f) := by
  ext q
  constructor
  · intro hq
    obtain ⟨e, he, rfl⟩ := mem_padShadow.mp hq
    obtain ⟨E, hE, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp he)
    obtain ⟨C, hC, rfl⟩ := List.mem_map.mp hE
    apply List.mem_toFinset.mpr
    apply List.mem_map.mpr
    refine ⟨comoC L hL C, List.mem_map.mpr ⟨C, hC, rfl⟩, ?_⟩
    rw [← comoC_pad hd hL h C (hf C hC), marca_padClause]
  · intro hq
    obtain ⟨E, hE, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp hq)
    obtain ⟨C, hC, rfl⟩ := List.mem_map.mp hE
    apply mem_padShadow.mpr
    refine ⟨marca (comoC d hd C), ?_, ?_⟩
    · exact List.mem_toFinset.mpr
        (List.mem_map.mpr ⟨comoC d hd C, List.mem_map.mpr ⟨C, hC, rfl⟩, rfl⟩)
    · rw [← marca_padClause, comoC_pad hd hL h C (hf C hC)]

/-- A sombra inicial da CNF da fita é o padding da sombra canônica. -/
theorem sombra_cnf_canonRaw (n : ℕ) :
    padShadow (dim_le_tapeL n) (sombra (canonCNF n)) =
      sombra (cnf (canonRaw n)) := by
  rw [canonCNF_eq_comoCNF]
  exact sombra_comoCNF_pad (by simp [Chain418.dim]) (L_pos (canonRaw n)) (dim_le_tapeL n)
    (canonRaw n) (canonRaw_bounded n)

/-- O prefixo canônico pequeno é enviado ao prefixo da fita. -/
theorem pad_prefix_canonRaw (n : ℕ) :
    ((List.finRange (Chain418.dim n)).take (n + 1)).map (pad (dim_le_tapeL n)) =
      (List.finRange (codificaSoFormula (canonRaw n)).length).take (n + 1) := by
  exact pad_take_finRange (dim_le_tapeL n) (n + 1) (by simp [Chain418.dim]; omega)

/-- O residual canônico acolchoado é o residual da CNF da fita. -/
theorem padShadow_mortesS_canonical (n : ℕ) :
    padShadow (dim_le_tapeL n)
      (mortesS ((List.finRange (Chain418.dim n)).take (n + 1)) (sombra (canonCNF n))) =
    mortesS ((List.finRange (codificaSoFormula (canonRaw n)).length).take (n + 1))
      (sombra (cnf (canonRaw n))) := by
  rw [mortesS_padShadow, pad_prefix_canonRaw, sombra_cnf_canonRaw]

/-- Cota exponencial para as primeiras `n+1` mortes da CNF crua na fita. -/
theorem chain_mortesS_naMaquina_lower (n : ℕ) :
    2 ^ n ≤ (mortesS ((List.finRange (codificaSoFormula (canonRaw n)).length).take (n + 1))
      (sombra (cnf (canonRaw n)))).card := by
  rw [← padShadow_mortesS_canonical, card_padShadow]
  exact Chain418.MortesS.Canonico.chain_mortesS_canonico_lower n

/-- A mesma cota conta os vetores presentes depois de `n+1` rodadas. -/
theorem chain_rodada_length_lower (n : ℕ) :
    2 ^ n ≤ (rodada^[n + 1]
      (inicial (codificaSoFormula (canonRaw n)).length (canonRaw n))).length := by
  have hdim := dim_le_tapeL n
  have hk : n + 1 ≤ (codificaSoFormula (canonRaw n)).length := by
    simp [Chain418.dim] at hdim
    omega
  rw [o_tamanho_e_a_sombra (L_pos (canonRaw n)) (canonRaw n)
    (AMaquinaDasMortesNaFita.indices (canonRaw n)).1 (n + 1) hk]
  exact chain_mortesS_naMaquina_lower n

end Chain418.MortesS.NaMaquina

#print axioms Chain418.MortesS.NaMaquina.canonCNF_eq_comoCNF
#print axioms Chain418.MortesS.NaMaquina.dim_le_tapeL
#print axioms Chain418.MortesS.NaMaquina.morteS_padShadow
#print axioms Chain418.MortesS.NaMaquina.mortesS_padShadow
#print axioms Chain418.MortesS.NaMaquina.sombra_cnf_canonRaw
#print axioms Chain418.MortesS.NaMaquina.chain_mortesS_naMaquina_lower
#print axioms Chain418.MortesS.NaMaquina.chain_rodada_length_lower



set_option autoImplicit false

/-!
# O custo e a ordem das mortes

`ChainMortesSNaMaquina` mede, na fita, a sombra da cadeia `Chain418.chain n` com as letras em ordem
invertida: depois das `n + 1` primeiras mortes há pelo menos `2^n` cláusulas
(`chain_mortesS_naMaquina_lower`), e a rodada `n + 1` da máquina tem pelo menos `2^n` vetores
(`chain_rodada_length_lower`). Aqui essa medida passa aos passos da máquina das mortes
(`AMaquinaDasMortesNaFita.mortesTM`) no contrato `Turing.TM2OutputsInTime`, e a mesma fórmula é medida nas
duas ordens das letras.

**Derivado.**

0. `cadeiaEspelhada`: a cadeia com a letra `i` trocada por `dim n − 1 − i`. `a_espelhada_e_a_forma_crua`: é a
   fórmula crua `canonRaw` de `ChainMortesSNaMaquina`. `as_operacoes_dobram`:
   `2^n ≤ operacoes (cnf (cadeiaEspelhada n))`.
1. ★ `os_passos_da_espelhada`: se a máquina escreve a saída em `m` passos, então `2^n ≤ 3 m`.
2. `a_espelhada_tem_solucao`, `a_espelhada_decide_verdadeiro` (para `0 < n`);
   `a_espelhada_tem_ate_tres_lados`; `o_comprimento_da_espelhada`: `L ≤ 20 (n + 1)²`.
3. ★★ `os_passos_passam_de_toda_potencia_na_largura_tres`: para todo expoente `c` há `n` tal que a máquina não
   escreve a saída em `L^c` passos. ★★ `nenhum_polinomio_e_relogio_na_largura_tres`: não há polinômio `p` tal
   que, em toda fórmula satisfazível de cláusulas de até três lados, a máquina das mortes escreva alguma saída
   em `p(L)` passos.
4. `puraNaOrdem`: a menor letra de uma cláusula nunca é, com o sinal oposto, a menor letra de outra.
   `a_sombra_so_encolhe`: nesse caso cada morte só apaga cláusulas.
   ★ `na_ordem_pura_o_relogio_e_polinomial`: a máquina escreve `[decideSAT f]` em `400 (L + 1)⁶` passos.
5. `a_cadeia_e_pura_na_ordem` (para `0 < n`); `espelhar_duas_vezes`: a cadeia espelhada é a cadeia com as
   letras renomeadas por uma involução. ★★★ `a_ordem_e_o_custo`: para todo expoente `c` há `n` tal que a
   cadeia, nas letras originais, sai em `400 (L₀ + 1)⁶` passos, e a mesma cadeia com as letras em ordem
   invertida, que tem solução, não sai em `L₁^c` passos.

**Limite.** A máquina das mortes mata as letras na ordem da fita; a cota é desta máquina. Não é cota para
outra máquina, nem diz que toda fórmula tem uma ordem boa: na casa dos pombos a resolução é exponencial em
toda ordem (Haken, [KNOWN], fora do kernel). `AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

namespace Fronteira418.OCustoEAOrdem

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide TGLExt.AMaquinaDasMortesNaFita
open Chain418.MortesS.NaMaquina

/-! ## 0. A cadeia espelhada -/

/-- Uma cláusula crua com as letras em ordem invertida. -/
def espelhadaC (n : ℕ) (C : List (ℕ × Bool)) : List (ℕ × Bool) :=
  C.map (fun p => (Chain418.dim n - 1 - p.1, p.2))

/-- A cadeia com as letras em ordem invertida, como fórmula crua. -/
def cadeiaEspelhada (n : ℕ) : List (List (ℕ × Bool)) :=
  (Chain418.chain n).map (espelhadaC n)

/-- A cadeia espelhada é a fórmula crua `canonRaw` de `ChainMortesSNaMaquina`. -/
theorem a_espelhada_e_a_forma_crua (n : ℕ) : canonRaw n = cadeiaEspelhada n := by
  unfold canonRaw cadeiaEspelhada
  apply List.map_congr_left
  intro C hC
  unfold canonRawClause espelhadaC
  apply List.map_congr_left
  intro p hp
  have hb := Chain418.bounded n C hC p hp
  apply Prod.ext
  · show Chain418.dim n - 1 - p.1 % Chain418.dim n = Chain418.dim n - 1 - p.1
    rw [Nat.mod_eq_of_lt hb]
  · rfl

/-- Os índices da cadeia espelhada são menores que `dim n`. -/
theorem espelhada_limitada (n : ℕ) :
    ∀ C ∈ cadeiaEspelhada n, ∀ q ∈ C, q.1 < Chain418.dim n := by
  intro C hC q hq
  obtain ⟨D, _, rfl⟩ := List.mem_map.mp hC
  obtain ⟨p, _, rfl⟩ := List.mem_map.mp hq
  show Chain418.dim n - 1 - p.1 < Chain418.dim n
  unfold Chain418.dim
  omega

/-- A cadeia espelhada tem cláusulas de até três lados. -/
theorem a_espelhada_tem_ate_tres_lados (n : ℕ) : ∀ C ∈ cadeiaEspelhada n, C.length ≤ 3 := by
  intro C hC
  obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
  unfold espelhadaC
  rw [List.length_map]
  rcases (Chain418.rows n D).mp hD with rfl | rfl | ⟨i, _, s, rfl⟩
  · simp
  · simp
  · simp [Chain418.edge]

/-- O comprimento da entrada na fita acomoda todas as letras da cadeia espelhada. -/
theorem a_fita_acomoda (n : ℕ) :
    Chain418.dim n ≤ (codificaSoFormula (cadeiaEspelhada n)).length := by
  rw [← a_espelhada_e_a_forma_crua n]
  exact dim_le_tapeL n

/-- A fita tem mais que `n + 1` letras. -/
theorem a_fita_passa_de_n (n : ℕ) : n + 1 < (codificaSoFormula (cadeiaEspelhada n)).length := by
  have h1 := a_fita_acomoda n
  have h2 : Chain418.dim n = 3 * n + 1 := rfl
  have hs := congrArg List.length (AMaquinaDasMortesNaFita.sem_formula (cadeiaEspelhada n))
  rw [List.length_append] at hs
  simp only [List.length_cons, List.length_nil] at hs
  omega

/-- Na CNF que a máquina das mortes lê da fita, depois das `n + 1` primeiras mortes a sombra da cadeia
espelhada tem pelo menos `2^n` cláusulas. -/
theorem a_sombra_dobra_na_fita (n : ℕ) :
    2 ^ n ≤ (sombra (mortes
      ((List.finRange (codificaSoFormula (cadeiaEspelhada n)).length).take (n + 1))
      (cnf (cadeiaEspelhada n)))).card := by
  rw [as_sombras_comutam, ← a_espelhada_e_a_forma_crua n]
  exact chain_mortesS_naMaquina_lower n

theorem parcela_le_soma : ∀ (l : List ℕ) (x : ℕ), x ∈ l → x ≤ l.sum
  | [], _, h => by cases h
  | y :: l, x, h => by
    rw [List.sum_cons]
    rcases List.mem_cons.mp h with rfl | h
    · exact Nat.le_add_right _ _
    · exact (parcela_le_soma l x h).trans (Nat.le_add_left _ _)

/-- As operações da máquina das mortes na cadeia espelhada são pelo menos `2^n`. -/
theorem as_operacoes_dobram (n : ℕ) : 2 ^ n ≤ operacoes (cnf (cadeiaEspelhada n)) := by
  have hterm := parcela_le_soma
    ((List.range (codificaSoFormula (cadeiaEspelhada n)).length).map fun k =>
      (sombra (mortes ((List.finRange _).take k) (cnf (cadeiaEspelhada n)))).card +
        (sombra (mortes ((List.finRange _).take k) (cnf (cadeiaEspelhada n)))).card *
          (sombra (mortes ((List.finRange _).take k) (cnf (cadeiaEspelhada n)))).card)
    _ (List.mem_map.mpr ⟨n + 1, List.mem_range.mpr (a_fita_passa_de_n n), rfl⟩)
  unfold operacoes
  exact (le_trans (a_sombra_dobra_na_fita n) (Nat.le_add_right _ _)).trans hterm

/-! ## 1. A rodada e os passos na cadeia espelhada -/

/-- Na cadeia espelhada, a rodada `n + 1` da máquina das mortes tem pelo menos `2^n` vetores. -/
theorem a_rodada_da_espelhada (n : ℕ) :
    2 ^ n ≤ (rodada^[n + 1] (inicial (codificaSoFormula (cadeiaEspelhada n)).length
      (cadeiaEspelhada n))).length := by
  rw [← a_espelhada_e_a_forma_crua n]
  exact chain_rodada_length_lower n

/-- ★ **OS PASSOS DA CADEIA ESPELHADA.** Se a máquina das mortes escreve a saída em `m` passos na cadeia
espelhada, então `2^n ≤ 3 m`. -/
theorem os_passos_da_espelhada (n : ℕ) (o : Option (List Bool)) (m : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula (cadeiaEspelhada n)) o m) :
    2 ^ n ≤ 3 * m :=
  (a_rodada_da_espelhada n).trans
    (PassosDasMortes418.a_rodada_cota_os_passos (cadeiaEspelhada n) (n + 1)
      (le_of_lt (a_fita_passa_de_n n)) o m h)

/-! ## 2. A cadeia espelhada tem solução -/

/-- Uma solução da cadeia espelhada: a letra `0` e as letras depois de `n` verdadeiras. -/
def aTestemunha (n : ℕ) : List Bool :=
  (List.range (Chain418.dim n)).map fun j => decide (j = 0 ∨ n < j)

theorem o_bit_da_testemunha (n j : ℕ) (hj : j < Chain418.dim n) :
    (aTestemunha n)[j]? = some (decide (j = 0 ∨ n < j)) := by
  unfold aTestemunha
  rw [List.getElem?_map, List.getElem?_range hj]
  rfl

theorem a_testemunha_cumpre (n : ℕ) (q : ℕ × Bool) (hq : q.1 < Chain418.dim n)
    (hb : q.2 = decide (Chain418.dim n - 1 - q.1 = 0 ∨ n < Chain418.dim n - 1 - q.1)) :
    ((aTestemunha n)[Chain418.dim n - 1 - q.1]? == some q.2) = true := by
  rw [o_bit_da_testemunha n _ (by omega), hb]
  exact beq_self_eq_true _

/-- A cadeia espelhada tem solução. -/
theorem a_espelhada_tem_solucao {n : ℕ} (hn : 0 < n) : satisfazivel (cadeiaEspelhada n) := by
  refine ⟨aTestemunha n, ?_⟩
  unfold verificaNaFita
  rw [List.all_eq_true]
  intro C hC
  obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
  rw [List.any_eq_true]
  rcases (Chain418.rows n D).mp hD with rfl | rfl | ⟨i, hi, s, rfl⟩
  · refine ⟨(Chain418.dim n - 1 - Chain418.x n 0, true),
      List.mem_map.mpr ⟨(Chain418.x n 0, true), List.mem_singleton.mpr rfl, rfl⟩, ?_⟩
    exact a_testemunha_cumpre n (Chain418.x n 0, true) (Chain418.x_inside n 0)
      (show true = decide (Chain418.dim n - 1 - Chain418.x n 0 = 0 ∨
          n < Chain418.dim n - 1 - Chain418.x n 0) from
        (decide_eq_true (Or.inl (by unfold Chain418.dim Chain418.x; omega))).symm)
  · refine ⟨(Chain418.dim n - 1 - Chain418.x n n, false),
      List.mem_map.mpr ⟨(Chain418.x n n, false), List.mem_singleton.mpr rfl, rfl⟩, ?_⟩
    exact a_testemunha_cumpre n (Chain418.x n n, false) (Chain418.x_inside n n)
      (show false = decide (Chain418.dim n - 1 - Chain418.x n n = 0 ∨
          n < Chain418.dim n - 1 - Chain418.x n n) from
        (decide_eq_false (by unfold Chain418.dim Chain418.x; omega)).symm)
  · have hs := Bool.toNat_le s
    refine ⟨(Chain418.dim n - 1 - Chain418.side n i s, true),
      List.mem_map.mpr ⟨(Chain418.side n i s, true), by simp [Chain418.edge], rfl⟩, ?_⟩
    exact a_testemunha_cumpre n (Chain418.side n i s, true) (Chain418.inside hi s)
      (show true = decide (Chain418.dim n - 1 - Chain418.side n i s = 0 ∨
          n < Chain418.dim n - 1 - Chain418.side n i s) from
        (decide_eq_true (Or.inr (by unfold Chain418.dim Chain418.side; omega))).symm)

/-- A resposta da cadeia espelhada é “tem solução”. -/
theorem a_espelhada_decide_verdadeiro {n : ℕ} (hn : 0 < n) :
    decideSAT (cadeiaEspelhada n) = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact a_espelhada_tem_solucao hn

/-! ## 3. O comprimento da entrada e toda potência -/

theorem comprimento_dos_pares {α β : Type} (g h : α → β) :
    ∀ l : List α, (l.flatMap fun i => [g i, h i]).length = 2 * l.length
  | [] => rfl
  | a :: l => by
    have ih := comprimento_dos_pares g h l
    simp only [List.flatMap_cons, List.length_append, List.length_cons, List.length_nil]
    omega

theorem quantas_clausulas (n : ℕ) : (cadeiaEspelhada n).length = 2 * n + 2 := by
  have h := comprimento_dos_pares (fun i => Chain418.edge n i false)
    (fun i => Chain418.edge n i true) (List.range n)
  rw [List.length_range] at h
  unfold cadeiaEspelhada Chain418.chain
  simp only [List.length_map, List.length_cons]
  omega

/-- O comprimento da cadeia espelhada na fita é quadrático em `n`: `L ≤ 20 (n + 1)²`. -/
theorem o_comprimento_da_espelhada (n : ℕ) :
    (codificaSoFormula (cadeiaEspelhada n)).length ≤ 20 * (n + 1) ^ 2 := by
  have h := ParedeDasMortes418.comprimento_cota (cadeiaEspelhada n) 3 (Chain418.dim n)
    (a_espelhada_tem_ate_tres_lados n) (espelhada_limitada n)
  rw [quantas_clausulas] at h
  have hd : Chain418.dim n = 3 * n + 1 := rfl
  rw [hd] at h
  have e : 20 * (n + 1) ^ 2 = 20 * n ^ 2 + 40 * n + 20 := by ring
  have e' : (2 * n + 2) * (3 * (3 * n + 1) + 1) + 2 = 18 * n ^ 2 + 26 * n + 10 := by ring
  rw [e'] at h
  rw [e]
  omega

/-- Para todo expoente há `n` em que `2^n` passa de três vezes a potência da cota do comprimento. -/
theorem uma_potencia_de_dois_passa (c : ℕ) :
    ∃ n : ℕ, 0 < n ∧ 3 * (20 * (n + 1) ^ 2) ^ c < 2 ^ n := by
  have h64 : 64 ≤ 2 ^ (6 * c + 6) :=
    calc 64 = 2 ^ 6 := by norm_num
      _ ≤ 2 ^ (6 * c + 6) := Nat.pow_le_pow_right (by norm_num) (by omega)
  refine ⟨2 ^ (6 * c + 6) - 1, by omega, ?_⟩
  have hn1 : 2 ^ (6 * c + 6) - 1 + 1 = 2 ^ (6 * c + 6) := by omega
  rw [hn1]
  have hA : (20 * (2 ^ (6 * c + 6)) ^ 2) ^ c ≤ 2 ^ ((5 + (6 * c + 6) * 2) * c) :=
    calc (20 * (2 ^ (6 * c + 6)) ^ 2) ^ c
        ≤ (2 ^ 5 * (2 ^ (6 * c + 6)) ^ 2) ^ c :=
          Nat.pow_le_pow_left (Nat.mul_le_mul_right _ (by norm_num)) c
      _ = 2 ^ ((5 + (6 * c + 6) * 2) * c) := by
          rw [← pow_mul, ← pow_add, ← pow_mul]
  have e2 : (2 * c + 2) ^ 3 = 8 * c ^ 3 + 24 * c ^ 2 + 24 * c + 8 := by ring
  have h3 : (2 * c + 2) ^ 3 < 2 ^ (6 * c + 6) :=
    calc (2 * c + 2) ^ 3 < (2 ^ (2 * c + 2)) ^ 3 :=
          Nat.pow_lt_pow_left Nat.lt_two_pow_self (by norm_num)
      _ = 2 ^ (6 * c + 6) := by
          rw [← pow_mul]
          congr 1
          omega
  have e1 : (5 + (6 * c + 6) * 2) * c = 12 * c ^ 2 + 17 * c := by ring
  have hE : 2 + (5 + (6 * c + 6) * 2) * c < 2 ^ (6 * c + 6) - 1 := by
    rw [e1]
    omega
  calc 3 * (20 * (2 ^ (6 * c + 6)) ^ 2) ^ c
      ≤ 2 ^ 2 * 2 ^ ((5 + (6 * c + 6) * 2) * c) := Nat.mul_le_mul (by norm_num) hA
    _ = 2 ^ (2 + (5 + (6 * c + 6) * 2) * c) := (pow_add 2 2 _).symm
    _ < 2 ^ (2 ^ (6 * c + 6) - 1) := Nat.pow_lt_pow_right (by norm_num) hE

/-- ★★ **OS PASSOS PASSAM DE TODA POTÊNCIA NA LARGURA TRÊS.** Para todo expoente `c` há `n > 0` tal que, na
cadeia espelhada (satisfazível, cláusulas de até três lados), a máquina das mortes não escreve a saída em
`L^c` passos. -/
theorem os_passos_passam_de_toda_potencia_na_largura_tres (c : ℕ) :
    ∃ n : ℕ, 0 < n ∧ ∀ (o : Option (List Bool)) (m : ℕ),
      Turing.TM2OutputsInTime mortesTM (codificaSoFormula (cadeiaEspelhada n)) o m →
      (codificaSoFormula (cadeiaEspelhada n)).length ^ c < m := by
  obtain ⟨n, hn, hlt⟩ := uma_potencia_de_dois_passa c
  refine ⟨n, hn, fun o m h => ?_⟩
  have h1 := os_passos_da_espelhada n o m h
  have h2 : (codificaSoFormula (cadeiaEspelhada n)).length ^ c ≤ (20 * (n + 1) ^ 2) ^ c :=
    Nat.pow_le_pow_left (o_comprimento_da_espelhada n) c
  omega

/-- ★★ **NENHUM POLINÔMIO É RELÓGIO NA LARGURA TRÊS.** Não há polinômio `p` tal que, em toda fórmula
satisfazível de cláusulas de até três lados, a máquina das mortes escreva alguma saída em `p(L)` passos. -/
theorem nenhum_polinomio_e_relogio_na_largura_tres (p : Polynomial ℕ) :
    ¬ ∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 3) → decideSAT f = true →
      ∃ o : Option (List Bool), Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o
        (p.eval (codificaSoFormula f).length)) := by
  intro hp
  obtain ⟨c, hc⟩ := PassosDasMortes418.o_polinomio_fica_abaixo_de_uma_potencia p
  obtain ⟨n, hn, hb⟩ := os_passos_passam_de_toda_potencia_na_largura_tres c
  obtain ⟨o, ⟨h⟩⟩ := hp (cadeiaEspelhada n) (a_espelhada_tem_ate_tres_lados n)
    (a_espelhada_decide_verdadeiro hn)
  have h1 := hb o _ h
  have h2 := hc (codificaSoFormula (cadeiaEspelhada n)).length
    (by have := a_fita_passa_de_n n; omega)
  exact absurd h1 (Nat.not_lt.mpr h2)

/-! ## 4. A ordem pura: cada morte só apaga -/

/-- A fórmula crua é pura na ordem da fita: a menor letra de uma cláusula nunca é, com o sinal oposto, a
menor letra de outra. -/
def puraNaOrdem (f : List (List (ℕ × Bool))) : Prop :=
  ∀ k : ℕ, ∀ C₁ ∈ f, ∀ C₂ ∈ f, (∀ q ∈ C₁, k ≤ q.1) → (∀ q ∈ C₂, k ≤ q.1) →
    (k, true) ∈ C₁ → (k, false) ∈ C₂ → False

/-- **A SOMBRA SÓ ENCOLHE.** Se a menor letra de uma cláusula nunca é, com o sinal oposto, a menor letra
de outra, então depois de `k` mortes na ordem da fita a sombra é parte da sombra inicial, e as suas letras
são todas de índice `k` ou maior. -/
theorem a_sombra_so_encolhe {L : ℕ} (S₀ : Finset (Finset (Fin L × Bool)))
    (H : ∀ (i : Fin L), ∀ c₁ ∈ S₀, ∀ c₂ ∈ S₀, (∀ p ∈ c₁, i ≤ p.1) → (∀ p ∈ c₂, i ≤ p.1) →
      (i, true) ∈ c₁ → (i, false) ∈ c₂ → False) :
    ∀ k, k ≤ L → mortesS ((List.finRange L).take k) S₀ ⊆ S₀ ∧
      ∀ c ∈ mortesS ((List.finRange L).take k) S₀, ∀ p ∈ c, k ≤ p.1.val := by
  intro k
  induction k with
  | zero =>
    intro _
    exact ⟨fun c hc => hc, fun c _ p _ => Nat.zero_le _⟩
  | succ k ih =>
    intro hk
    have hkL : k < L := by omega
    obtain ⟨hsub, hmin⟩ := ih (by omega)
    rw [take_finRange k hkL, mortesS_append]
    have hfil : ∀ c ∈ morteS (⟨k, hkL⟩ : Fin L) (mortesS ((List.finRange L).take k) S₀),
        c ∈ mortesS ((List.finRange L).take k) S₀ ∧ semLetra (⟨k, hkL⟩ : Fin L) c = true := by
      intro c hc
      unfold morteS at hc
      rcases Finset.mem_union.mp hc with hc | hc
      · exact Finset.mem_filter.mp hc
      · exfalso
        obtain ⟨⟨x, y⟩, hxy, _⟩ := Finset.mem_image.mp hc
        have hx := Finset.mem_filter.mp (Finset.mem_product.mp hxy).1
        have hy := Finset.mem_filter.mp (Finset.mem_product.mp hxy).2
        have hxt : ((⟨k, hkL⟩ : Fin L), true) ∈ x := by
          have h := hx.2
          simp only [soAfirma, Bool.and_eq_true, decide_eq_true_eq] at h
          exact h.1
        have hyf : ((⟨k, hkL⟩ : Fin L), false) ∈ y := by
          have h := hy.2
          simp only [soNega, Bool.and_eq_true, decide_eq_true_eq] at h
          exact h.1
        exact H ⟨k, hkL⟩ x (hsub hx.1) y (hsub hy.1)
          (fun p hp => Fin.le_def.mpr (hmin x hx.1 p hp))
          (fun p hp => Fin.le_def.mpr (hmin y hy.1 p hp)) hxt hyf
    refine ⟨fun c hc => hsub (hfil c hc).1, fun c hc p hp => ?_⟩
    obtain ⟨hcT, hsem⟩ := hfil c hc
    have hk' := hmin c hcT p hp
    have hne : p.1.val ≠ k := by
      intro he
      simp only [semLetra, Bool.and_eq_true, Bool.not_eq_true', decide_eq_false_iff_not] at hsem
      have hpi : p.1 = (⟨k, hkL⟩ : Fin L) := Fin.ext he
      cases hb : p.2 with
      | true =>
        apply hsem.1
        have hpe : p = ((⟨k, hkL⟩ : Fin L), true) := Prod.ext hpi hb
        rw [← hpe]
        exact hp
      | false =>
        apply hsem.2
        have hpe : p = ((⟨k, hkL⟩ : Fin L), false) := Prod.ext hpi hb
        rw [← hpe]
        exact hp
    omega

/-- A pureza da fórmula crua passa à sombra que a máquina lê. -/
theorem a_ordem_pura_na_sombra (f : List (List (ℕ × Bool))) (hp : puraNaOrdem f) {L : ℕ} (hL : 0 < L)
    (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < L) :
    ∀ (i : Fin L), ∀ c₁ ∈ sombra (comoCNF L hL f), ∀ c₂ ∈ sombra (comoCNF L hL f),
      (∀ p ∈ c₁, i ≤ p.1) → (∀ p ∈ c₂, i ≤ p.1) → (i, true) ∈ c₁ → (i, false) ∈ c₂ → False := by
  intro i c₁ h₁ c₂ h₂ hm₁ hm₂ ht hfa
  have key : ∀ (C : List (ℕ × Bool)), C ∈ f →
      ((∀ p ∈ marca (comoC L hL C), i ≤ p.1) → ∀ q ∈ C, i.val ≤ q.1) ∧
      (∀ s : Bool, (i, s) ∈ marca (comoC L hL C) → (i.val, s) ∈ C) := by
    intro C hC
    constructor
    · intro hm q hq
      have hmem : (ParedeDasMortes418.aLetraDaSombra hL q.1, q.2) ∈ marca (comoC L hL C) :=
        (ParedeDasMortes418.mem_marca_da_sombra hL C _).mpr ⟨q, hq, rfl⟩
      have hle := Fin.le_def.mp (hm _ hmem)
      rwa [ParedeDasMortes418.aLetraDaSombra_val hL (hf C hC q hq)] at hle
    · intro s hs
      obtain ⟨q, hq, he⟩ := (ParedeDasMortes418.mem_marca_da_sombra hL C _).mp hs
      have h1 : ParedeDasMortes418.aLetraDaSombra hL q.1 = i := (Prod.ext_iff.mp he).1
      have h2 : q.2 = s := (Prod.ext_iff.mp he).2
      have h3 : q.1 = i.val := by
        rw [← h1, ParedeDasMortes418.aLetraDaSombra_val hL (hf C hC q hq)]
      have hq' : q = (i.val, s) := Prod.ext h3 h2
      rwa [hq'] at hq
  obtain ⟨D₁, hD₁, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp h₁)
  obtain ⟨C₁, hC₁, rfl⟩ := List.mem_map.mp hD₁
  obtain ⟨D₂, hD₂, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp h₂)
  obtain ⟨C₂, hC₂, rfl⟩ := List.mem_map.mp hD₂
  exact hp i.val C₁ hC₁ C₂ hC₂ ((key C₁ hC₁).1 hm₁) ((key C₂ hC₂).1 hm₂)
    ((key C₁ hC₁).2 true ht) ((key C₂ hC₂).2 false hfa)

/-- Numa fórmula pura na ordem da fita, nenhuma rodada da máquina tem mais vetores que as cláusulas da
entrada. -/
theorem na_ordem_pura_as_rodadas_nao_crescem (f : List (List (ℕ × Bool))) (hp : puraNaOrdem f) :
    ∀ k ≤ (codificaSoFormula f).length,
      (rodada^[k] (inicial (codificaSoFormula f).length f)).length ≤ f.length := by
  intro k hk
  have hf := (AMaquinaDasMortesNaFita.indices f).1
  rw [o_tamanho_e_a_sombra (L_pos f) f hf k hk]
  have hsub := (a_sombra_so_encolhe _ (a_ordem_pura_na_sombra f hp (L_pos f) hf) k hk).1
  refine (Finset.card_le_card hsub).trans ?_
  unfold sombra
  refine (List.toFinset_card_le _).trans ?_
  unfold comoCNF
  rw [List.length_map, List.length_map]

/-- ★ **NA ORDEM PURA O RELÓGIO É POLINOMIAL.** Numa fórmula pura na ordem da fita, a máquina das mortes
escreve `[decideSAT f]` em `400 (L + 1)⁶` passos. -/
theorem na_ordem_pura_o_relogio_e_polinomial (f : List (List (ℕ × Bool))) (hp : puraNaOrdem f) :
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f)
      (some (codificaSaida (decideSAT f))) (400 * ((codificaSoFormula f).length + 1) ^ 6)) := by
  have h := a_saida_com f f.length (na_ordem_pura_as_rodadas_nao_crescem f hp)
  rw [a_ponte] at h
  obtain ⟨h⟩ := h
  refine ⟨saida_mono h ?_⟩
  have h1 := tempo_poli (codificaSoFormula f).length f.length
  have h2 : f.length ≤ (codificaSoFormula f).length := (AMaquinaDasMortesNaFita.indices f).2.2
  have h3 : (f.length + 1) ^ 3 ≤ ((codificaSoFormula f).length + 1) ^ 3 :=
    Nat.pow_le_pow_left (by omega) 3
  calc tempo (codificaSoFormula f).length f.length
      ≤ 400 * ((codificaSoFormula f).length + 1) ^ 3 * (f.length + 1) ^ 3 := h1
    _ ≤ 400 * ((codificaSoFormula f).length + 1) ^ 3 * ((codificaSoFormula f).length + 1) ^ 3 :=
        Nat.mul_le_mul_left _ h3
    _ = 400 * ((codificaSoFormula f).length + 1) ^ 6 := by ring

/-! ## 5. A mesma cadeia nas duas ordens -/

/-- A cadeia, nas letras originais, é pura na ordem da fita. -/
theorem a_cadeia_e_pura_na_ordem {n : ℕ} (hn : 0 < n) : puraNaOrdem (Chain418.chain n) := by
  intro k C₁ hC₁ C₂ hC₂ hm₁ hm₂ ht hfa
  rcases (Chain418.rows n C₂).mp hC₂ with rfl | rfl | ⟨i, hi, s, rfl⟩
  · simp at hfa
  · have hk : k = Chain418.x n n := by simpa using hfa
    rcases (Chain418.rows n C₁).mp hC₁ with rfl | rfl | ⟨j, hj, s, rfl⟩
    · have hk0 : k = Chain418.x n 0 := by simpa using ht
      unfold Chain418.x at hk hk0
      omega
    · simp at ht
    · have h1 : k ≤ Chain418.side n j s :=
        hm₁ (Chain418.side n j s, true) (by simp [Chain418.edge])
      have hs := Bool.toNat_le s
      unfold Chain418.x at hk
      unfold Chain418.side at h1
      omega
  · have hk : k = Chain418.x n i := by
      simp [Chain418.edge] at hfa
      exact hfa
    have h1 : k ≤ Chain418.side n i s :=
      hm₂ (Chain418.side n i s, true) (by simp [Chain418.edge])
    have hs := Bool.toNat_le s
    unfold Chain418.x at hk
    unfold Chain418.side at h1
    omega

/-- Nas letras originais, a máquina das mortes escreve a resposta da cadeia em `400 (L + 1)⁶` passos. -/
theorem na_ordem_original_a_cadeia_sai_em_tempo_polinomial {n : ℕ} (hn : 0 < n) :
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula (Chain418.chain n))
      (some (codificaSaida true))
      (400 * ((codificaSoFormula (Chain418.chain n)).length + 1) ^ 6)) := by
  have h := na_ordem_pura_o_relogio_e_polinomial (Chain418.chain n) (a_cadeia_e_pura_na_ordem hn)
  have hs : decideSAT (Chain418.chain n) = true := by
    classical
    unfold decideSAT
    simp only [decide_eq_true_eq]
    exact Chain418.input_sat hn
  rwa [hs] at h

/-- Espelhar duas vezes devolve a cadeia: a cadeia espelhada é a cadeia com as letras renomeadas por uma
involução. -/
theorem espelhar_duas_vezes (n : ℕ) :
    (cadeiaEspelhada n).map (espelhadaC n) = Chain418.chain n := by
  unfold cadeiaEspelhada
  rw [List.map_map]
  calc (Chain418.chain n).map (espelhadaC n ∘ espelhadaC n)
      = (Chain418.chain n).map id := by
        apply List.map_congr_left
        intro C hC
        show espelhadaC n (espelhadaC n C) = C
        unfold espelhadaC
        rw [List.map_map]
        calc C.map ((fun p : ℕ × Bool => (Chain418.dim n - 1 - p.1, p.2)) ∘
                fun p : ℕ × Bool => (Chain418.dim n - 1 - p.1, p.2))
            = C.map id := by
              apply List.map_congr_left
              intro p hp
              have hb := Chain418.bounded n C hC p hp
              apply Prod.ext
              · show Chain418.dim n - 1 - (Chain418.dim n - 1 - p.1) = p.1
                omega
              · rfl
          _ = C := List.map_id C
    _ = Chain418.chain n := List.map_id _

/-- ★★★ **A ORDEM É O CUSTO.** Para todo expoente `c` há `n > 0` tal que: a cadeia, nas letras originais,
sai em `400 (L₀ + 1)⁶` passos da máquina das mortes; e a mesma cadeia com as letras em ordem invertida, que
tem solução, não sai em `L₁^c` passos. -/
theorem a_ordem_e_o_custo (c : ℕ) : ∃ n : ℕ, 0 < n ∧
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula (Chain418.chain n))
      (some (codificaSaida true))
      (400 * ((codificaSoFormula (Chain418.chain n)).length + 1) ^ 6)) ∧
    decideSAT (cadeiaEspelhada n) = true ∧
    ∀ (o : Option (List Bool)) (m : ℕ),
      Turing.TM2OutputsInTime mortesTM (codificaSoFormula (cadeiaEspelhada n)) o m →
      (codificaSoFormula (cadeiaEspelhada n)).length ^ c < m := by
  obtain ⟨n, hn, h⟩ := os_passos_passam_de_toda_potencia_na_largura_tres c
  exact ⟨n, hn, na_ordem_original_a_cadeia_sai_em_tempo_polinomial hn,
    a_espelhada_decide_verdadeiro hn, h⟩

end Fronteira418.OCustoEAOrdem
#print axioms Fronteira418.OCustoEAOrdem.a_espelhada_e_a_forma_crua
#print axioms Fronteira418.OCustoEAOrdem.espelhada_limitada
#print axioms Fronteira418.OCustoEAOrdem.a_espelhada_tem_ate_tres_lados
#print axioms Fronteira418.OCustoEAOrdem.a_fita_acomoda
#print axioms Fronteira418.OCustoEAOrdem.a_fita_passa_de_n
#print axioms Fronteira418.OCustoEAOrdem.a_sombra_dobra_na_fita
#print axioms Fronteira418.OCustoEAOrdem.parcela_le_soma
#print axioms Fronteira418.OCustoEAOrdem.as_operacoes_dobram
#print axioms Fronteira418.OCustoEAOrdem.a_rodada_da_espelhada
#print axioms Fronteira418.OCustoEAOrdem.os_passos_da_espelhada
#print axioms Fronteira418.OCustoEAOrdem.o_bit_da_testemunha
#print axioms Fronteira418.OCustoEAOrdem.a_testemunha_cumpre
#print axioms Fronteira418.OCustoEAOrdem.a_espelhada_tem_solucao
#print axioms Fronteira418.OCustoEAOrdem.a_espelhada_decide_verdadeiro
#print axioms Fronteira418.OCustoEAOrdem.comprimento_dos_pares
#print axioms Fronteira418.OCustoEAOrdem.quantas_clausulas
#print axioms Fronteira418.OCustoEAOrdem.o_comprimento_da_espelhada
#print axioms Fronteira418.OCustoEAOrdem.uma_potencia_de_dois_passa
#print axioms Fronteira418.OCustoEAOrdem.os_passos_passam_de_toda_potencia_na_largura_tres
#print axioms Fronteira418.OCustoEAOrdem.nenhum_polinomio_e_relogio_na_largura_tres
#print axioms Fronteira418.OCustoEAOrdem.a_sombra_so_encolhe
#print axioms Fronteira418.OCustoEAOrdem.a_ordem_pura_na_sombra
#print axioms Fronteira418.OCustoEAOrdem.na_ordem_pura_as_rodadas_nao_crescem
#print axioms Fronteira418.OCustoEAOrdem.na_ordem_pura_o_relogio_e_polinomial
#print axioms Fronteira418.OCustoEAOrdem.a_cadeia_e_pura_na_ordem
#print axioms Fronteira418.OCustoEAOrdem.na_ordem_original_a_cadeia_sai_em_tempo_polinomial
#print axioms Fronteira418.OCustoEAOrdem.espelhar_duas_vezes
#print axioms Fronteira418.OCustoEAOrdem.a_ordem_e_o_custo
