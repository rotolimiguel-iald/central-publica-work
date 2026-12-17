import TGLExt.OSeparadorDoGrafo
import TGLExt.AOracaoDeTomita

/-!
# O J no zero e o zero de Z (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «O habitante universal do zero modular, J de Tomita no
zero para toda CNF em polinomial, é o que precisa ser construído agora no módulo».

Este módulo constrói o que dessa frase se constrói hoje, e diz onde ela para.

1. **O J de toda CNF existe e é universal.** A oração de Tomita do kernel
   (`AOracaoDeTomita.oracaoDeTomita`, `z ↦ zᴴ` na forma padrão) não recebe a densidade: o
   estado entra só no fluxo. `jDaCNF n f` é essa oração sobre as `2^n` leituras, e
   `o_J_e_universal` diz que ela é a mesma para toda CNF. Por isso mesmo ela não lê o
   sentido: `o_J_nao_le_o_sentido` dá duas fórmulas de sentidos opostos com o mesmo J.
2. **A leitura no zero é o coeficiente constante de Z.** `energia f x` é o número de
   cláusulas que a leitura `x` não cumpre; `coefZ f n e` é o número de leituras de `n`
   letras com energia `e`, isto é, o coeficiente de `q^e` em `Z(q) = Σ_x q^{energia f x}`.
   `o_zero_de_Z_conta_os_nomes`: o coeficiente constante não é zero se e somente se há Nome
   de `n` letras. `★ o_sentido_e_o_zero_de_Z`: numa fórmula sobre as `n` primeiras
   variáveis, satisfazível equivale a `coefZ f n 0 ≠ 0`, e
   `o_bit_do_sentido_e_o_zero_de_Z` diz o mesmo de `decideSAT`.
3. **O que a leitura por enumeração paga.** `a_enumeracao_paga_tudo`: as leituras de `n`
   letras são `2^n`.

O que NÃO está aqui, e é exatamente o pedido: uma máquina que, recebendo só a fórmula,
devolva o coeficiente constante de Z (ou só se ele é zero) em tempo polinomial. O J é
universal e barato; o que custa é saber se o zero está habitado. Esse habitante é
`AFronteira` (`OQueSeparaDaFronteira.a_fronteira_e_o_relogio`), que segue `[OPEN]`. O
coeficiente constante exato é a contagem dos Nomes, alvo ao menos tão duro quanto decidir.
A universalidade do J aqui é por construção (a forma padrão do kernel); no zero exato
(estado só sobre os Nomes) o estado deixa de ser fiel e o J vive no suporte. Sem sorry, sem
axiom; o gate não se move.
-/

set_option autoImplicit false

namespace TGLExt.OJNoZeroEOZeroDeZ

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSeparadorDoGrafo

/-! ## 1. O J de toda CNF -/

/-- O J de Tomita da CNF `f` sobre as leituras de `n` variáveis: a oração do kernel. A
fórmula não entra. -/
noncomputable def jDaCNF (n : ℕ) (_f : List (List (ℕ × Bool))) :=
  TGLExt.AOracaoDeTomita.oracaoDeTomita (Fin n → Bool)

/-- O J é o mesmo para toda CNF. -/
theorem o_J_e_universal (n : ℕ) (f g : List (List (ℕ × Bool))) : jDaCNF n f = jDaCNF n g :=
  rfl

theorem vazia_sat : decideSAT [] = true := by
  have h : satisfazivel [] := ⟨[], by simp [verificaNaFita]⟩
  simpa [decideSAT] using h

theorem clausula_vazia_unsat : decideSAT [[]] = false := by
  have h : ¬ satisfazivel [[]] := by
    rintro ⟨bs, hb⟩
    simp [verificaNaFita] at hb
  simpa [decideSAT] using h

/-- O J não lê o sentido: duas fórmulas de sentidos opostos têm o mesmo J. -/
theorem o_J_nao_le_o_sentido (n : ℕ) :
    ∃ f g : List (List (ℕ × Bool)),
      jDaCNF n f = jDaCNF n g ∧ decideSAT f = true ∧ decideSAT g = false :=
  ⟨[], [[]], rfl, vazia_sat, clausula_vazia_unsat⟩

/-! ## 2. A leitura no zero -/

/-- O número de cláusulas que a leitura `x` não cumpre. -/
def energia (f : List (List (ℕ × Bool))) (x : List Bool) : ℕ :=
  (f.filter fun C => !(C.any fun p => (x[p.1]? == some p.2))).length

theorem energia_zero (f : List (List (ℕ × Bool))) (x : List Bool) :
    energia f x = 0 ↔ verificaNaFita f x = true := by
  unfold energia verificaNaFita
  rw [List.all_eq_true]
  constructor
  · intro h C hC
    have hnil := List.eq_nil_of_length_eq_zero h
    by_contra hc
    have hmem : C ∈ f.filter fun C => !(C.any fun p => (x[p.1]? == some p.2)) := by
      rw [List.mem_filter]
      refine ⟨hC, ?_⟩
      simpa using hc
    rw [hnil] at hmem
    simp at hmem
  · intro h
    have hnil : (f.filter fun C => !(C.any fun p => (x[p.1]? == some p.2))) = [] := by
      rw [List.filter_eq_nil_iff]
      intro C hC hb
      have hc := h C hC
      rw [hc] at hb
      simp at hb
    rw [hnil]
    rfl

/-- Todas as leituras de `n` letras. -/
def palavras : ℕ → List (List Bool)
  | 0 => [[]]
  | n + 1 => (palavras n).map (List.cons true) ++ (palavras n).map (List.cons false)

/-- A enumeração paga tudo: as leituras de `n` letras são `2^n`. -/
theorem a_enumeracao_paga_tudo : ∀ n : ℕ, (palavras n).length = 2 ^ n
  | 0 => rfl
  | n + 1 => by
      show ((palavras n).map (List.cons true) ++ (palavras n).map (List.cons false)).length =
        2 ^ (n + 1)
      rw [List.length_append, List.length_map, List.length_map, a_enumeracao_paga_tudo n]
      ring

theorem mem_palavras : ∀ (n : ℕ) (x : List Bool), x ∈ palavras n ↔ x.length = n
  | 0, x => by
      show x ∈ [[]] ↔ x.length = 0
      rw [List.mem_singleton]
      constructor
      · intro h
        rw [h]
        rfl
      · intro h
        exact List.eq_nil_of_length_eq_zero h
  | n + 1, x => by
      show x ∈ (palavras n).map (List.cons true) ++ (palavras n).map (List.cons false) ↔
        x.length = n + 1
      rw [List.mem_append, List.mem_map, List.mem_map]
      constructor
      · rintro (⟨y, hy, rfl⟩ | ⟨y, hy, rfl⟩)
        · rw [List.length_cons, (mem_palavras n y).mp hy]
        · rw [List.length_cons, (mem_palavras n y).mp hy]
      · intro h
        cases x with
        | nil => simp at h
        | cons b t =>
            have ht : t.length = n := by simpa using h
            cases b with
            | true => exact Or.inl ⟨t, (mem_palavras n t).mpr ht, rfl⟩
            | false => exact Or.inr ⟨t, (mem_palavras n t).mpr ht, rfl⟩

/-- O coeficiente de `q^e` em `Z(q)`: quantas leituras de `n` letras têm energia `e`. -/
def coefZ (f : List (List (ℕ × Bool))) (n e : ℕ) : ℕ :=
  ((palavras n).filter fun x => energia f x == e).length

/-- O zero de Z conta os Nomes: o coeficiente constante não é zero se e somente se há
leitura de `n` letras que cumpre a fórmula. -/
theorem o_zero_de_Z_conta_os_nomes (f : List (List (ℕ × Bool))) (n : ℕ) :
    coefZ f n 0 ≠ 0 ↔ ∃ x : List Bool, x.length = n ∧ verificaNaFita f x = true := by
  unfold coefZ
  constructor
  · intro h
    have hne : ((palavras n).filter fun x => energia f x == 0) ≠ [] := by
      intro hnil
      rw [hnil] at h
      exact h rfl
    obtain ⟨x, hx⟩ := List.exists_mem_of_ne_nil _ hne
    rw [List.mem_filter] at hx
    exact ⟨x, (mem_palavras n x).mp hx.1, (energia_zero f x).mp (beq_iff_eq.mp hx.2)⟩
  · rintro ⟨x, hl, hv⟩ h
    have hmem : x ∈ (palavras n).filter fun x => energia f x == 0 :=
      List.mem_filter.mpr
        ⟨(mem_palavras n x).mpr hl, beq_iff_eq.mpr ((energia_zero f x).mpr hv)⟩
    rw [List.eq_nil_of_length_eq_zero h] at hmem
    simp at hmem

/-- A leitura ajustada a `n` letras: corta o excesso e completa com `false`. -/
def ajusta (n : ℕ) (bs : List Bool) : List Bool :=
  (List.range n).map fun i => bs.getD i false

theorem ajusta_length (n : ℕ) (bs : List Bool) : (ajusta n bs).length = n := by
  unfold ajusta
  rw [List.length_map, List.length_range]

theorem ajusta_get (n : ℕ) (bs : List Bool) (i : ℕ) (b : Bool) (hi : i < n)
    (h : bs[i]? = some b) : (ajusta n bs)[i]? = some b := by
  unfold ajusta
  rw [List.getElem?_map, List.getElem?_range hi]
  show some (bs.getD i false) = some b
  rw [getD_do_lido bs i b h]

/-- ★ O sentido é o zero de Z: numa fórmula sobre as `n` primeiras variáveis, satisfazível
equivale a coeficiente constante não nulo. -/
theorem o_sentido_e_o_zero_de_Z (f : List (List (ℕ × Bool))) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : satisfazivel f ↔ coefZ f n 0 ≠ 0 := by
  rw [o_zero_de_Z_conta_os_nomes]
  constructor
  · rintro ⟨bs, h⟩
    exact ⟨ajusta n bs, ajusta_length n bs,
      verifica_mono f bs (ajusta n bs)
        (fun C hC p hp hl => ajusta_get n bs p.1 p.2 (hlim C hC p hp) hl) h⟩
  · rintro ⟨x, _, hv⟩
    exact ⟨x, hv⟩

/-- O bit do sentido é o bit «o zero de Z está habitado». -/
theorem o_bit_do_sentido_e_o_zero_de_Z (f : List (List (ℕ × Bool))) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : decideSAT f = !(coefZ f n 0 == 0) := by
  have h := o_sentido_e_o_zero_de_Z f n hlim
  by_cases hs : satisfazivel f
  · have hz : coefZ f n 0 ≠ 0 := h.mp hs
    simp [decideSAT, hs, hz]
  · have hz : coefZ f n 0 = 0 := by
      by_contra hne
      exact hs (h.mpr hne)
    simp [decideSAT, hs, hz]

/-! ## 3. Os dois zeros

Palavras do operador (14/12/2026): «tem um zero que o nome não habita, que é o zero absoluto.
Justamente essa lei dá o gradiente negativo. O zero absoluto não é habitado em tempo finito.»
Aqui: o zero absoluto é o coeficiente constante nulo. Nele toda leitura tem energia positiva,
e toda fórmula está num dos dois zeros e nunca nos dois. O que NÃO está aqui: critério de
parada. Quem procura o Nome para quando o acha; no zero absoluto a procura não acha em tempo
nenhum, e só a enumeração inteira (`2^n`) autoriza dizer «falso». -/

/-- O zero absoluto: nenhuma leitura de `n` letras cumpre a fórmula. -/
def zeroAbsoluto (f : List (List (ℕ × Bool))) (n : ℕ) : Prop := coefZ f n 0 = 0

/-- No zero absoluto toda leitura tem energia positiva: o Nome não o habita. -/
theorem o_zero_absoluto_nao_tem_nome (f : List (List (ℕ × Bool))) (n : ℕ) :
    zeroAbsoluto f n ↔ ∀ x : List Bool, x.length = n → 0 < energia f x := by
  unfold zeroAbsoluto
  constructor
  · intro h x hl
    by_contra hx
    have h0 : energia f x = 0 := Nat.eq_zero_of_not_pos hx
    exact (o_zero_de_Z_conta_os_nomes f n).mpr ⟨x, hl, (energia_zero f x).mp h0⟩ h
  · intro h
    by_contra hne
    obtain ⟨x, hl, hv⟩ := (o_zero_de_Z_conta_os_nomes f n).mp hne
    have hpos := h x hl
    rw [(energia_zero f x).mpr hv] at hpos
    exact Nat.lt_irrefl 0 hpos

/-- Os dois zeros: toda fórmula sobre as `n` primeiras variáveis ou tem Nome (zero modular
habitado) ou está no zero absoluto, e nunca as duas coisas. -/
theorem os_dois_zeros (f : List (List (ℕ × Bool))) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    (satisfazivel f ∧ ¬ zeroAbsoluto f n) ∨ (¬ satisfazivel f ∧ zeroAbsoluto f n) := by
  have h := o_sentido_e_o_zero_de_Z f n hlim
  by_cases hs : satisfazivel f
  · exact Or.inl ⟨hs, h.mp hs⟩
  · refine Or.inr ⟨hs, ?_⟩
    unfold zeroAbsoluto
    by_contra hne
    exact hs (h.mpr hne)

end TGLExt.OJNoZeroEOZeroDeZ
