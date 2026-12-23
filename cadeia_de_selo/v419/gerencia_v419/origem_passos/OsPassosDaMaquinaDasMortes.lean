import TGLExt.PombosNaFita418.AParedeDaMaquinaDasMortes
import Mathlib.Algebra.Polynomial.Eval.Degree

/-!
# Os passos da máquina das mortes

`AParedeDaMaquinaDasMortes` mede as listas da máquina das mortes na casa dos pombos verdadeira. Aqui a
medida passa das listas para os passos da máquina TM2 do Mathlib, no contrato
`Turing.TM2OutputsInTime`.

* `o_comando_empilha`, `o_programa_empilha_ate_tres`, `um_passo_cresce_ate_tres`: num passo da
  máquina, cada pilha cresce no máximo três células.
* `a_rodada_e_alcancada`: para toda fórmula e todo `b ≤ L`, a máquina passa pela configuração em que a
  pilha `S` guarda a rodada `b` (`blocos (rodada^[b] (inicial L f))`).
* ★ `a_rodada_cota_os_passos`: para toda fórmula e todo `b ≤ L`, se a máquina escreve a saída em `n`
  passos, a rodada `b` tem no máximo `3 n` vetores. `a_maior_sombra_cota_os_passos`:
  `tamanho f ≤ 3 n`. `o_relogio_e_a_maior_sombra`: o relógio da máquina fica entre `tamanho f / 3` e
  `400 (L + 1)³ (tamanho f + 1)³`.
* ★★ `os_passos_dos_pombos`: na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos,
  `b^b ≤ 3 n`. `os_passos_passam_de_toda_potencia`: para todo `c` há `b` com `L^c < n`.
* ★★★ `nenhum_polinomio_e_relogio_da_maquina_das_mortes`: não há polinômio `p` tal que, em toda
  fórmula, a máquina escreva alguma saída em `p(L)` passos.
  `a_maquina_das_mortes_nao_testemunha_a_fronteira`: nenhum habitante de
  `Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT` é a máquina das mortes
  com os alfabetos idênticos.

Limite: é a parede desta máquina, nesta ordem das letras. Não é a cota de Haken (resolução em geral,
[KNOWN], fora do kernel) e não diz nada de outra máquina. `AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace PassosDasMortes418

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.AMaquinaDasMortesNaFita
open ParedeDasMortes418

/-! ## Quanto uma pilha cresce num passo -/

/-- O maior número de empilhamentos numa passagem pelo comando. -/
def osEmpilhamentos : St → ℕ
  | Turing.TM2.Stmt.push _ _ q => osEmpilhamentos q + 1
  | Turing.TM2.Stmt.peek _ _ q => osEmpilhamentos q
  | Turing.TM2.Stmt.pop _ _ q => osEmpilhamentos q
  | Turing.TM2.Stmt.load _ q => osEmpilhamentos q
  | Turing.TM2.Stmt.branch _ q₁ q₂ => max (osEmpilhamentos q₁) (osEmpilhamentos q₂)
  | Turing.TM2.Stmt.goto _ => 0
  | Turing.TM2.Stmt.halt => 0

/-- Executar um comando faz cada pilha crescer no máximo o número de empilhamentos dele. -/
theorem o_comando_empilha (k : K) : ∀ (q : St) (v : Reg) (S : ∀ k, List (Γ k)),
    ((Turing.TM2.stepAux q v S).stk k).length ≤ (S k).length + osEmpilhamentos q := by
  intro q
  induction q with
  | push k' f q ih =>
    intro v S
    have h := ih v (Function.update S k' (f v :: S k'))
    have h2 : (Function.update S k' (f v :: S k') k).length ≤ (S k).length + 1 := by
      by_cases e : k = k'
      · subst e
        rw [Function.update_self]
        simp
      · rw [Function.update_of_ne e]
        omega
    simp only [Turing.TM2.stepAux, osEmpilhamentos]
    omega
  | peek k' f q ih =>
    intro v S
    have h := ih (f v (S k').head?) S
    simpa only [Turing.TM2.stepAux, osEmpilhamentos] using h
  | pop k' f q ih =>
    intro v S
    have h := ih (f v (S k').head?) (Function.update S k' (S k').tail)
    have h2 : (Function.update S k' (S k').tail k).length ≤ (S k).length := by
      by_cases e : k = k'
      · subst e
        rw [Function.update_self, List.length_tail]
        omega
      · rw [Function.update_of_ne e]
    simp only [Turing.TM2.stepAux, osEmpilhamentos]
    omega
  | load a q ih =>
    intro v S
    have h := ih (a v) S
    simpa only [Turing.TM2.stepAux, osEmpilhamentos] using h
  | branch f q₁ q₂ ih₁ ih₂ =>
    intro v S
    have h1 := ih₁ v S
    have h2 := ih₂ v S
    simp only [Turing.TM2.stepAux, osEmpilhamentos]
    cases f v
    · exact h2.trans (Nat.add_le_add_left (le_max_right _ _) _)
    · exact h1.trans (Nat.add_le_add_left (le_max_left _ _) _)
  | goto f =>
    intro v S
    simp [Turing.TM2.stepAux, osEmpilhamentos]
  | halt =>
    intro v S
    simp [Turing.TM2.stepAux, osEmpilhamentos]

/-- Nenhum comando do programa da máquina das mortes empilha mais de três vezes. -/
theorem o_programa_empilha_ate_tres (l : Λ) : osEmpilhamentos (prog l) ≤ 3 := by
  cases l <;> decide

/-- Num passo da máquina das mortes, cada pilha cresce no máximo três células. -/
theorem um_passo_cresce_ate_tres {a b : Cf} (h : Turing.TM2.step prog a = some b) (k : K) :
    (b.stk k).length ≤ (a.stk k).length + 3 := by
  obtain ⟨l, v, S⟩ := a
  cases l with
  | none => simp [Turing.TM2.step] at h
  | some l =>
    simp only [Turing.TM2.step, Option.some.injEq] at h
    subst h
    exact (o_comando_empilha k (prog l) v S).trans
      (Nat.add_le_add_left (o_programa_empilha_ate_tres l) _)

/-! ## Os passos contados -/

/-- Um passo sobre a configuração; depois da parada, nada. É a função que o contrato
`StateTransition.EvalsTo` itera. -/
def oPasso : Option Cf → Option Cf := flip bind (Turing.TM2.step prog)

theorem oPasso_none : oPasso none = none := rfl

theorem oPasso_some (a : Cf) : oPasso (some a) = Turing.TM2.step prog a := rfl

theorem oPasso_iter_none : ∀ j : ℕ, oPasso^[j] none = none
  | 0 => rfl
  | j + 1 => by
    rw [Function.iterate_succ_apply, oPasso_none]
    exact oPasso_iter_none j

/-- Em `t` passos, cada pilha cresce no máximo `3 t` células. -/
theorem os_passos_empilham (k : K) : ∀ (t : ℕ) (a b : Cf), oPasso^[t] (some a) = some b →
    (b.stk k).length ≤ (a.stk k).length + 3 * t
  | 0, a, b, h => by
    have e : a = b := by simpa using h
    subst e
    omega
  | t + 1, a, b, h => by
    rw [Function.iterate_succ_apply'] at h
    cases hy : oPasso^[t] (some a) with
    | none =>
      rw [hy, oPasso_none] at h
      cases h
    | some y =>
      rw [hy, oPasso_some] at h
      have h1 := os_passos_empilham k t a y hy
      have h2 := um_passo_cresce_ate_tres h k
      omega

/-- Depois da parada não há configuração. -/
theorem depois_da_parada {r : Option Cf} (hr : ∀ c : Cf, r = some c → c.l = none) (j : ℕ) :
    oPasso^[j + 1] r = none := by
  have h1 : oPasso r = none := by
    cases r with
    | none => rfl
    | some c =>
      have hl := hr c rfl
      obtain ⟨l, v, S⟩ := c
      simp only at hl
      subst hl
      rfl
  rw [Function.iterate_succ_apply, h1]
  exact oPasso_iter_none j

/-- Uma configuração alcançada em `t` passos e a parada em `s` passos: a pilha da primeira cota `s`. -/
theorem a_pilha_cota_o_relogio {a x : Cf} {r : Option Cf} {t s : ℕ} (k : K) {l0 lx : List (Γ k)}
    (h0 : a.stk k = l0) (hxk : x.stk k = lx) (hx : oPasso^[t] (some a) = some x)
    (hs : oPasso^[s] (some a) = r) (hr : ∀ c : Cf, r = some c → c.l = none) :
    lx.length ≤ l0.length + 3 * s := by
  subst h0
  subst hxk
  have hts : t ≤ s := by
    by_contra hc
    obtain ⟨j, rfl⟩ : ∃ j, t = (j + 1) + s := ⟨t - s - 1, by omega⟩
    rw [Function.iterate_add_apply, hs, depois_da_parada hr j] at hx
    cases hx
  have h1 := os_passos_empilham k t a x hx
  have h2 : 3 * t ≤ 3 * s := Nat.mul_le_mul_left 3 hts
  omega

theorem os_passos_de_uma_corrida {n : ℕ} {a b : Cf} (h : Runs n a b) :
    ∃ t, oPasso^[t] (some a) = some b := by
  obtain ⟨h⟩ := h
  exact ⟨h.steps, h.evals_in_steps⟩

theorem os_passos_da_saida {w : List Simbolo} {o : Option (List Bool)} {n : ℕ}
    (h : Turing.TM2OutputsInTime mortesTM w o n) :
    ∃ s, s ≤ n ∧ oPasso^[s] (some (Turing.initList mortesTM w)) =
      Option.map (Turing.haltList mortesTM) o :=
  ⟨h.steps, h.steps_le_m, h.evals_in_steps⟩

theorem a_saida_e_parada (o : Option (List Bool)) :
    ∀ c : Cf, Option.map (Turing.haltList mortesTM) o = some c → c.l = none := by
  intro c hc
  cases o with
  | none => simp at hc
  | some out =>
    have e : Turing.haltList mortesTM out = c := Option.some.inj hc
    subst e
    rfl

theorem a_pilha_S_comeca_vazia (w : List Simbolo) :
    (Turing.initList mortesTM w).stk (K.w W.S) = [] :=
  (congrArg (fun c : Cf => c.stk (K.w W.S)) (init_eq w)).trans rfl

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
  obtain ⟨s, hsn, hs⟩ := os_passos_da_saida h
  have key := a_pilha_cota_o_relogio (K.w W.S) (l0 := [])
    (lx := blocos (rodada^[b] (inicial (codificaSoFormula f).length f)))
    (a_pilha_S_comeca_vazia (codificaSoFormula f)) hS ht' hs (a_saida_e_parada o)
  have h4 : (blocos (rodada^[b] (inicial (codificaSoFormula f).length f))).length ≤ 3 * s := by
    simpa using key
  have h5 : (rodada^[b] (inicial (codificaSoFormula f).length f)).length ≤
      (blocos (rodada^[b] (inicial (codificaSoFormula f).length f))).length :=
    flat_len (fun v : List Bool => v.map cel ++ [Cel.s]) (fun v => by simp) _
  have h6 : 3 * s ≤ 3 * n := Nat.mul_le_mul_left 3 hsn
  omega

theorem foldr_max_le : ∀ (l : List ℕ) (B : ℕ), (∀ a ∈ l, a ≤ B) → l.foldr max 0 ≤ B
  | [], _, _ => Nat.zero_le _
  | a :: l, B, h => by
    rw [List.foldr_cons]
    exact max_le (h a List.mem_cons_self)
      (foldr_max_le l B (fun x hx => h x (List.mem_cons_of_mem _ hx)))

/-- A maior sombra cota os passos: `tamanho f ≤ 3 n`. -/
theorem a_maior_sombra_cota_os_passos (f : List (List (ℕ × Bool))) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n) : tamanho f ≤ 3 * n := by
  unfold tamanho
  refine foldr_max_le _ _ (fun a ha => ?_)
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

theorem o_buraco_cabe_no_comprimento (b : ℕ) :
    b ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
  rcases Nat.eq_zero_or_pos b with h | h
  · omega
  · have hf := (indices (aEntradaDosPombos b)).1
    have h1 : aLetraDoOutro b 0 0 < (codificaSoFormula (aEntradaDosPombos b)).length :=
      hf _ (oParCru_na_entrada b 0 0 h h) (aLetraDoOutro b 0 0, false) (by simp [oParCru])
    have h2 := aLetraDoOutro_ge b 0 0
    omega

/-- ★★ **OS PASSOS DOS POMBOS.** Na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, se a
máquina das mortes escreve a saída em `n` passos, então `b^b ≤ 3 n`. -/
theorem os_passos_dos_pombos (b : ℕ) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n) :
    b ^ b ≤ 3 * n :=
  (a_rodada_dos_pombos b).trans
    (a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h)

/-- ★★ **OS PASSOS PASSAM DE TODA POTÊNCIA.** Para todo expoente `c` há `b` tal que, na casa dos
pombos com `b + 1` pombos e `b` buracos, a máquina das mortes não escreve a saída em `L^c` passos. -/
theorem os_passos_passam_de_toda_potencia (c : ℕ) : ∃ b : ℕ, ∀ (o : Option (List Bool)) (n : ℕ),
    Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n →
    (codificaSoFormula (aEntradaDosPombos b)).length ^ c < n := by
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial (c + 2)
  refine ⟨b, fun o n h => ?_⟩
  have hk := a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h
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

end PassosDasMortes418
