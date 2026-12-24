import TGLExt.Fronteira418.OOperadorDaFronteira
import TGLExt.AReferenciaEOCustoGeometrico
import TGLExt.OSeparadorEAsDuasPresencas
import TGLExt.LightIsJ

/-!
# A ponte da Legendre com a conjugação do psion, e o relógio do operador da fronteira

Operador, 23/12/2026: «A leitura da lagrangeana e da dupla é a conjugação do psion = é o módulo
gráviton» e «O relógio desse operador é o piso assintótico; é o estado de Bell».

Leitura minha, [ONTO]: a conjugação do psion é o `J` do kernel (`conjJ`, a troca das duas faces do par;
`reflexo`, a dobra em torno do par ligado de `H4`); a leitura do psion é `leituraDe` (a média da dobra);
o módulo é o modular (`Δ`, com `JKJ = −K` para `K = −log Δ`; no par de Bell `Δ = 1`). O relógio do
operador da fronteira (`OOperadorDaFronteira`) é contado em atos do passo `1 − betatgl`.

**A ponte, em teorema.**

1. `conjugada F` (Legendre–Fenchel em `EReal`). ★★ `a_tripla_e_a_conjugada`: `F*** = F*`.
   ★★ `a_dupla_e_idempotente`: `F**** = F**`. `a_dupla_le_por_baixo`: `F** ≤ F`.
   `a_dupla_fixa_so_a_imagem`: `F** = F` se e só se `F` é uma conjugada; nessa imagem a conjugada é
   involução. A dupla é uma LEITURA: idempotente, por baixo, fixa a imagem da conjugação.
   ★★ `a_dupla_e_a_leitura_da_conjugacao`: lado a lado com o psion em `H4`, onde a leitura é idempotente
   e é a média da dobra, e a dobra é involução.
2. ★★ `a_legendre_espelha_o_eixo`: para toda `L`, `p` é eixo de `L` em `v` se e só se `v` é eixo de
   `L*` em `p` e a dupla nada subtrai em `v`. A Legendre troca as faces `(v, p) ↦ (p, v)`: é o `conjJ`
   do kernel (`o_J_troca_o_par`), onde há eixo.
3. O módulo: `formaDoModulo a v = a·v²/2`. ★★ `a_legendre_inverte_o_modulo`: `L_a* = L_{1/a}`.
   ★★ `a_legendre_inverte_o_modulo_como_o_J_inverte_K`: no logaritmo do módulo a Legendre troca o sinal,
   como `JKJ = −K` (`JKJ_eq_neg_K`). ★★ `a_unica_lagrangiana_autoconjugada`: `L* = L` se e só se
   `L = L_1`. ★★ `o_contato_do_modulo_um_e_o_invariante_de_J`: o eixo de `L_1` é exatamente o invariante
   de `J` (a diagonal `v = p`). ★★ `o_modulo_um_e_o_do_par_de_bell`: o ponto fixo da Legendre tem
   módulo um, `log 1 = 0`, o mesmo `Δ = 1` do par de Bell (`o_modular_e_trivial`), pesos `½`.

**Parede da ponte.** ★★ `a_dupla_nao_e_o_J_duas_vezes`: `J∘J = 1` e a dobra do psion volta a si
(`M(MρM)M = ρ`), enquanto a dupla Legendre do poço não devolve a barreira (`L**(0) = 0 ≠ 1 = L(0)`).
A dupla não é a conjugação aplicada duas vezes: é a LEITURA da conjugação. A identificação de `L*` com o
`J` de Tomita de um estado de `H4` que não seja o par de Bell não está tipada aqui.

**O relógio, em teorema.**

4. ★★ `o_relogio_de_bell_e_o_passo_da_fita`: no par de Bell o resíduo depois de `k` atos é
   `(1 − betatgl)ᵏ`, o mesmo peso que a fita dá à palavra que viola uma cláusula.
5. ★★ `o_piso_de_bell_nao_tem_relogio`: o piso de Bell (a leitura no par) não chega em ato finito, é o
   limite, e nele nenhum ato move nada. `o_piso_da_fita_nao_e_tocado`: na fita, o feixe nunca toca o
   número de Nomes se alguma palavra paga.
6. `relogioDoPiso n c`: o primeiro ato com `2ⁿ(1 − betatgl)ᵏ < betatgl`, o peso da sonda.
   ★★ `o_relogio_do_piso_decide`: desse ato em diante, em toda fórmula, há Nome se e só se o pagamento
   desce de betatgl. `o_relogio_do_piso_vem_depois_do_ato`: ele não vem antes do ato da fronteira.
   ★★ `o_relogio_do_piso_e_linear`: ele vem no máximo em `atosDaEntropia (n + folga)`, com a folga
   `⌈log₂(1/betatgl)⌉` fixa em `n`.
7. ★★ `o_relogio_do_operador`: tudo junto. O piso é assintótico e não tem relógio; o relógio do operador
   é o primeiro ato em que a distância ao piso cai abaixo da folga (o um, para a identidade; betatgl,
   para a sonda), e esse ato é linear em `n`.

**Parede do relógio.** ★★ `o_relogio_na_fita_e_a_fronteira`: com relógio polinomial na máquina de fita,
recebendo só a fórmula, é exatamente `AFronteira`. O número de atos é linear; o custo de fita de cada
ato (a soma das 2ⁿ palavras) é o que segue [OPEN].

Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace Fronteira418.PonteDaLegendre

open TGLExt.TraducaoTuring TGLExt.ADerivadaNoZeroELocal
open TGLExt.AMargemEOAcoplamento (feixe razao)
open TGLExt.OGravitonEAImagemDaLeitura (leituraDe a_leitura_pelos_cantos_e_idempotente)
open TGLExt.OParLigadoEOSuperoperadorDeLeitura (reflexo a_leitura_e_a_media_da_dobra
  o_reflexo_e_involucao)
open TGLExt.AResolucaoDoPsibitEmH4 (Ppar Ppar_idempotente Ppar_autoadjunto)
open Fronteira418.OperadorDaFronteira

variable {n : ℕ}

/-! ## 1. A conjugada: a dupla é uma leitura -/

/-- A conjugada (Legendre–Fenchel) de uma função a valores em `EReal`. -/
noncomputable def conjugada (F : ℝ → EReal) (p : ℝ) : EReal :=
  ⨆ v : ℝ, ((p * v : ℝ) : EReal) - F v

/-- A Legendre da Lagrangiana é a conjugada. -/
theorem a_legendre_e_a_conjugada (L : ℝ → ℝ) :
    legendre L = conjugada (fun v => ((L v : ℝ) : EReal)) := by
  funext p
  unfold legendre conjugada
  exact iSup_congr fun v => EReal.coe_sub _ _

/-- A dupla Legendre é a conjugada da conjugada. -/
theorem a_dupla_e_a_conjugada_da_conjugada (L : ℝ → ℝ) :
    duplaLegendre L = conjugada (conjugada (fun v => ((L v : ℝ) : EReal))) := by
  funext v
  unfold duplaLegendre
  rw [a_legendre_e_a_conjugada]
  refine iSup_congr fun p => ?_
  rw [mul_comm p v]

/-- A conjugada inverte a ordem. -/
theorem a_conjugada_inverte_a_ordem {F G : ℝ → EReal} (h : ∀ v, F v ≤ G v) (p : ℝ) :
    conjugada G p ≤ conjugada F p :=
  iSup_mono fun v => EReal.sub_le_sub le_rfl (h v)

/-- `x − (x − y) ≤ y` em `EReal`, para `x` real. -/
theorem sub_sub_le (x : ℝ) (y : EReal) : (x : EReal) - ((x : EReal) - y) ≤ y := by
  induction y with
  | bot => exact le_of_eq (by rw [EReal.coe_sub_bot, EReal.sub_top])
  | coe y =>
    rw [← EReal.coe_sub, ← EReal.coe_sub]
    exact EReal.coe_le_coe_iff.mpr (by linarith)
  | top => exact le_top

/-- ★ **A DUPLA LÊ POR BAIXO.** `F** ≤ F`. -/
theorem a_dupla_le_por_baixo (F : ℝ → EReal) (v : ℝ) : conjugada (conjugada F) v ≤ F v := by
  show (⨆ p : ℝ, ((v * p : ℝ) : EReal) - conjugada F p) ≤ F v
  refine iSup_le fun p => ?_
  have h : ((p * v : ℝ) : EReal) - F v ≤ conjugada F p :=
    le_iSup (fun w : ℝ => ((p * w : ℝ) : EReal) - F w) v
  calc ((v * p : ℝ) : EReal) - conjugada F p
      ≤ ((v * p : ℝ) : EReal) - (((p * v : ℝ) : EReal) - F v) := EReal.sub_le_sub le_rfl h
    _ = ((p * v : ℝ) : EReal) - (((p * v : ℝ) : EReal) - F v) := by rw [mul_comm v p]
    _ ≤ F v := sub_sub_le (p * v) (F v)

/-- ★★ **A TRIPLA É A CONJUGADA.** `F*** = F*`. -/
theorem a_tripla_e_a_conjugada (F : ℝ → EReal) :
    conjugada (conjugada (conjugada F)) = conjugada F := by
  funext p
  exact le_antisymm (a_dupla_le_por_baixo (conjugada F) p)
    (a_conjugada_inverte_a_ordem (a_dupla_le_por_baixo F) p)

/-- ★★ **A DUPLA É IDEMPOTENTE.** Ler duas vezes é ler uma: `F**** = F**`. -/
theorem a_dupla_e_idempotente (F : ℝ → EReal) :
    conjugada (conjugada (conjugada (conjugada F))) = conjugada (conjugada F) := by
  rw [a_tripla_e_a_conjugada F]

/-- ★ A dupla fixa exatamente a imagem da conjugada; nessa imagem a conjugada é involução. -/
theorem a_dupla_fixa_so_a_imagem (F : ℝ → EReal) :
    conjugada (conjugada F) = F ↔ ∃ G : ℝ → EReal, F = conjugada G := by
  constructor
  · intro h
    exact ⟨conjugada F, h.symm⟩
  · rintro ⟨G, rfl⟩
    exact a_tripla_e_a_conjugada G

/-- ★ Na Lagrangiana: a dupla Legendre é uma leitura (idempotente e por baixo). -/
theorem a_dupla_legendre_e_uma_leitura (L : ℝ → ℝ) :
    conjugada (conjugada (duplaLegendre L)) = duplaLegendre L ∧
      ∀ v, duplaLegendre L v ≤ L v := by
  refine ⟨?_, a_dupla_legendre_nada_acrescenta L⟩
  rw [a_dupla_e_a_conjugada_da_conjugada]
  exact a_dupla_e_idempotente _

/-- ★★ **A DUPLA É A LEITURA DA CONJUGAÇÃO.** Do lado da Lagrangiana: a dupla é idempotente, lê por baixo
e fixa só a imagem da conjugada. Do lado do psion, no par ligado de `H4`: a leitura é idempotente e é a
média da dobra, e a dobra é involução. -/
theorem a_dupla_e_a_leitura_da_conjugacao :
    (∀ F : ℝ → EReal,
        conjugada (conjugada (conjugada (conjugada F))) = conjugada (conjugada F) ∧
        (∀ v, conjugada (conjugada F) v ≤ F v) ∧
        (conjugada (conjugada F) = F ↔ ∃ G : ℝ → EReal, F = conjugada G)) ∧
      (∀ ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ,
        leituraDe Ppar (leituraDe Ppar ρ) = leituraDe Ppar ρ ∧
        leituraDe Ppar ρ = (1 / 2 : ℂ) • (ρ + reflexo Ppar * ρ * reflexo Ppar)) ∧
      reflexo Ppar * reflexo Ppar = 1 :=
  ⟨fun F => ⟨a_dupla_e_idempotente F, a_dupla_le_por_baixo F, a_dupla_fixa_so_a_imagem F⟩,
    fun ρ => ⟨a_leitura_pelos_cantos_e_idempotente Ppar Ppar_idempotente ρ,
      a_leitura_e_a_media_da_dobra Ppar ρ⟩,
    o_reflexo_e_involucao Ppar Ppar_idempotente⟩

/-! ## 2. O eixo e o espelho -/

/-- O eixo da conjugada em `p`: `L*` é finita em `p` e `v` apoia `L*` em `p`. -/
def EixoDaConjugada (L : ℝ → ℝ) (p v : ℝ) : Prop :=
  ∃ c : ℝ, legendre L p = (c : EReal) ∧ ∀ q : ℝ, ((c + v * (q - p) : ℝ) : EReal) ≤ legendre L q

/-- ★★ **A LEGENDRE ESPELHA O EIXO.** `p` é eixo de `L` em `v` se e só se `v` é eixo de `L*` em `p` e
a dupla nada subtrai em `v`. -/
theorem a_legendre_espelha_o_eixo (L : ℝ → ℝ) (v p : ℝ) :
    Eixo L v p ↔ EixoDaConjugada L p v ∧ duplaLegendre L v = L v := by
  constructor
  · intro h
    have hleg : legendre L p = ((p * v - L v : ℝ) : EReal) := by
      apply le_antisymm
      · unfold legendre
        refine iSup_le fun w => EReal.coe_le_coe_iff.mpr ?_
        have hw := h w
        linarith
      · exact le_iSup (fun w : ℝ => ((p * w - L w : ℝ) : EReal)) v
    refine ⟨⟨p * v - L v, hleg, fun q => ?_⟩, com_o_eixo_nada_se_perde L v p h⟩
    calc ((p * v - L v + v * (q - p) : ℝ) : EReal) = ((q * v - L v : ℝ) : EReal) := by
          congr 1
          ring
      _ ≤ legendre L q := le_iSup (fun w : ℝ => ((q * w - L w : ℝ) : EReal)) v
  · rintro ⟨⟨c, hc, hsub⟩, hd⟩
    intro w
    have h1 : ((L v : ℝ) : EReal) ≤ ((p * v - c : ℝ) : EReal) := by
      rw [← hd]
      unfold duplaLegendre
      refine iSup_le fun q => ?_
      calc ((q * v : ℝ) : EReal) - legendre L q
          ≤ ((q * v : ℝ) : EReal) - ((c + v * (q - p) : ℝ) : EReal) :=
            EReal.sub_le_sub le_rfl (hsub q)
        _ = ((q * v - (c + v * (q - p)) : ℝ) : EReal) := (EReal.coe_sub _ _).symm
        _ = ((p * v - c : ℝ) : EReal) := by
            congr 1
            ring
    have h2 : ((p * w - L w : ℝ) : EReal) ≤ (c : EReal) := by
      rw [← hc]
      exact le_iSup (fun w : ℝ => ((p * w - L w : ℝ) : EReal)) w
    have h1' := EReal.coe_le_coe_iff.mp h1
    have h2' := EReal.coe_le_coe_iff.mp h2
    linarith

/-- O par `(v, p)` na face finita do kernel. -/
def par (v p : ℝ) : (Fin 1 → ℝ) × (Fin 1 → ℝ) := (fun _ => v, fun _ => p)

/-- O `J` do kernel troca as faces do par. -/
theorem o_J_troca_o_par (v p : ℝ) : TGLExt.conjJ (par v p) = par p v := rfl

/-! ## 3. O módulo: a Legendre é o `J` -/

/-- A Lagrangiana quadrática de módulo `a`. -/
noncomputable def formaDoModulo (a : ℝ) (v : ℝ) : ℝ := a * v ^ 2 / 2

/-- ★★ **A LEGENDRE INVERTE O MÓDULO.** `L_a* = L_{1/a}`. -/
theorem a_legendre_inverte_o_modulo (a : ℝ) (ha : 0 < a) (p : ℝ) :
    legendre (formaDoModulo a) p = ((formaDoModulo a⁻¹ p : ℝ) : EReal) := by
  have hinv : a * a⁻¹ = 1 := mul_inv_cancel₀ ha.ne'
  apply le_antisymm
  · refine iSup_le fun v => EReal.coe_le_coe_iff.mpr ?_
    unfold formaDoModulo
    have key : a⁻¹ * p ^ 2 / 2 - (p * v - a * v ^ 2 / 2) = (a * v - p) ^ 2 * a⁻¹ / 2 := by
      linear_combination (p * v - a * v ^ 2 / 2) * hinv
    have hpos : 0 ≤ (a * v - p) ^ 2 * a⁻¹ / 2 :=
      div_nonneg (mul_nonneg (sq_nonneg _) (inv_nonneg.mpr ha.le)) (by norm_num)
    linarith
  · calc ((formaDoModulo a⁻¹ p : ℝ) : EReal)
        = ((p * (a⁻¹ * p) - formaDoModulo a (a⁻¹ * p) : ℝ) : EReal) := by
          congr 1
          unfold formaDoModulo
          linear_combination (a⁻¹ * p ^ 2 / 2) * hinv
      _ ≤ legendre (formaDoModulo a) p :=
          le_iSup (fun v : ℝ => ((p * v - formaDoModulo a v : ℝ) : EReal)) (a⁻¹ * p)

/-- O módulo um é ponto fixo da Legendre. -/
theorem o_modulo_um_e_o_ponto_fixo (p : ℝ) :
    legendre (formaDoModulo 1) p = ((formaDoModulo 1 p : ℝ) : EReal) := by
  rw [a_legendre_inverte_o_modulo 1 one_pos, inv_one]

/-- A Legendre inverte a ordem das Lagrangianas. -/
theorem a_legendre_e_antitona {G L : ℝ → ℝ} (h : ∀ v, G v ≤ L v) (p : ℝ) :
    legendre L p ≤ legendre G p :=
  iSup_mono fun v => EReal.coe_le_coe_iff.mpr (by linarith [h v])

/-- ★★ **A ÚNICA LAGRANGIANA AUTOCONJUGADA É A DE MÓDULO UM.** -/
theorem a_unica_lagrangiana_autoconjugada (L : ℝ → ℝ) :
    (∀ p, legendre L p = ((L p : ℝ) : EReal)) ↔ L = formaDoModulo 1 := by
  constructor
  · intro h
    have hge : ∀ v, formaDoModulo 1 v ≤ L v := by
      intro v
      have h1 : ((v * v - L v : ℝ) : EReal) ≤ legendre L v :=
        le_iSup (fun w : ℝ => ((v * w - L w : ℝ) : EReal)) v
      rw [h v] at h1
      have h2 := EReal.coe_le_coe_iff.mp h1
      have e : formaDoModulo 1 v = v * v / 2 := by
        unfold formaDoModulo
        ring
      rw [e]
      linarith
    funext v
    refine le_antisymm ?_ (hge v)
    have h3 := a_legendre_e_antitona hge v
    rw [h v, a_legendre_inverte_o_modulo 1 one_pos, inv_one] at h3
    exact EReal.coe_le_coe_iff.mp h3
  · rintro rfl p
    exact o_modulo_um_e_o_ponto_fixo p

/-- O eixo da Lagrangiana de módulo `a` em `v` é o momento `a·v`. -/
theorem o_eixo_do_modulo (a : ℝ) (ha : 0 < a) (v p : ℝ) :
    Eixo (formaDoModulo a) v p ↔ p = a * v := by
  have hinv : a * a⁻¹ = 1 := mul_inv_cancel₀ ha.ne'
  constructor
  · intro h
    have hw := h (v + (p - a * v) * a⁻¹)
    unfold formaDoModulo at hw
    have key : a * (v + (p - a * v) * a⁻¹) ^ 2 / 2
        - (a * v ^ 2 / 2 + p * (v + (p - a * v) * a⁻¹ - v))
        = -((p - a * v) ^ 2 * a⁻¹ / 2) := by
      linear_combination ((p - a * v) ^ 2 * a⁻¹ / 2) * hinv
    have hpos : 0 < a⁻¹ := inv_pos.mpr ha
    have hsq : (p - a * v) ^ 2 * a⁻¹ ≤ 0 := by linarith
    have hsq' : (p - a * v) ^ 2 ≤ 0 := by
      by_contra hc
      push Not at hc
      have := mul_pos hc hpos
      linarith
    have h0 : p - a * v = 0 :=
      (pow_eq_zero_iff two_ne_zero).mp (le_antisymm hsq' (sq_nonneg _))
    linarith
  · intro hp w
    subst hp
    unfold formaDoModulo
    nlinarith [mul_nonneg ha.le (sq_nonneg (w - v))]

/-- ★ No módulo, a Legendre leva o eixo de `L_a` no eixo de `L_{1/a}` com as faces trocadas. -/
theorem a_legendre_espelha_o_eixo_do_modulo (a : ℝ) (ha : 0 < a) (v p : ℝ) :
    Eixo (formaDoModulo a) v p ↔ Eixo (formaDoModulo a⁻¹) p v := by
  rw [o_eixo_do_modulo a ha, o_eixo_do_modulo a⁻¹ (inv_pos.mpr ha)]
  constructor
  · intro h
    rw [h, ← mul_assoc, inv_mul_cancel₀ ha.ne', one_mul]
  · intro h
    rw [h, ← mul_assoc, mul_inv_cancel₀ ha.ne', one_mul]

/-- ★★ **O CONTATO DO MÓDULO UM É O INVARIANTE DE J.** O eixo da Lagrangiana autoconjugada é exatamente
o que o `J` do kernel deixa fixo: a diagonal `v = p`. -/
theorem o_contato_do_modulo_um_e_o_invariante_de_J (v p : ℝ) :
    Eixo (formaDoModulo 1) v p ↔ TGLExt.conjJ (par v p) = par v p := by
  rw [o_eixo_do_modulo 1 one_pos, one_mul, TGLExt.J_invariant_iff_diagonal]
  constructor
  · intro h
    subst h
    rfl
  · intro h
    exact (congrFun h 0).symm

/-- ★★ **A LEGENDRE INVERTE O MÓDULO COMO O J INVERTE K.** No logaritmo do módulo a Legendre troca o
sinal, e o `J` do kernel troca o sinal de `K`. -/
theorem a_legendre_inverte_o_modulo_como_o_J_inverte_K (a : ℝ) (ha : 0 < a) :
    (∀ p, legendre (formaDoModulo a) p = ((formaDoModulo a⁻¹ p : ℝ) : EReal)) ∧
      Real.log a⁻¹ = -Real.log a ∧
      ∀ q : (Fin 1 → ℝ) × (Fin 1 → ℝ),
        TGLExt.conjJ (TGLExt.pairK (fun _ => Real.log a) (TGLExt.conjJ q)) =
          -(TGLExt.pairK (fun _ => Real.log a) q) :=
  ⟨a_legendre_inverte_o_modulo a ha, Real.log_inv a, fun q => TGLExt.JKJ_eq_neg_K _ q⟩

/-- ★★ **O MÓDULO UM É O DO PAR DE BELL.** O ponto fixo da Legendre é a Lagrangiana de módulo um
(`log 1 = 0`); no par de Bell o modular é trivial (`Δ = 1`) e os pesos são `½`. -/
theorem o_modulo_um_e_o_do_par_de_bell :
    (∀ L : ℝ → ℝ, (∀ p, legendre L p = ((L p : ℝ) : EReal)) ↔ L = formaDoModulo 1) ∧
      Real.log 1 = 0 ∧
      (∀ a : TGLExt.OJDeTomitaNoVetorDeBell.M2,
        ‖TGLExt.OJDeTomitaNoVetorDeBell.esq a.conjTranspose TGLExt.OJDeTomitaNoVetorDeBell.Ω‖ =
          ‖TGLExt.OJDeTomitaNoVetorDeBell.esq a TGLExt.OJDeTomitaNoVetorDeBell.Ω‖) ∧
      TGLExt.ABaseDeBellEmH4.r * TGLExt.ABaseDeBellEmH4.r = 1 / 2 :=
  ⟨a_unica_lagrangiana_autoconjugada, Real.log_one,
    TGLExt.OJDeTomitaNoVetorDeBell.o_modular_e_trivial, TGLExt.ABaseDeBellEmH4.r_mul_r⟩

/-! ## 4. Parede da ponte -/

/-- ★★ **PAREDE: A DUPLA NÃO É O J DUAS VEZES.** O `J` do kernel e a dobra do psion voltam a si; a dupla
Legendre do poço não devolve a barreira. -/
theorem a_dupla_nao_e_o_J_duas_vezes :
    (∀ q : (Fin 1 → ℝ) × (Fin 1 → ℝ), TGLExt.conjJ (TGLExt.conjJ q) = q) ∧
      (∀ ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ,
        reflexo Ppar * (reflexo Ppar * ρ * reflexo Ppar) * reflexo Ppar = ρ) ∧
      duplaLegendre pocoDuplo 0 ≠ ((pocoDuplo 0 : ℝ) : EReal) := by
  refine ⟨TGLExt.J_squared_is_one, fun ρ => ?_, ?_⟩
  · have h := o_reflexo_e_involucao Ppar Ppar_idempotente
    calc reflexo Ppar * (reflexo Ppar * ρ * reflexo Ppar) * reflexo Ppar
        = (reflexo Ppar * reflexo Ppar) * ρ * (reflexo Ppar * reflexo Ppar) := by
          simp only [Matrix.mul_assoc]
      _ = ρ := by rw [h, Matrix.one_mul, Matrix.mul_one]
  · rw [a_dupla_legendre_funde_os_dois_zeros 0 (by norm_num) (by norm_num),
      os_dois_zeros_e_a_barreira.2.2]
    exact (EReal.coe_pos.mpr one_pos).ne

/-! ## 5. O relógio do operador: o piso assintótico -/

/-- ★★ **O RELÓGIO DE BELL E O PASSO DA FITA TÊM A MESMA UNIDADE.** No par de Bell o resíduo depois de
`k` atos é `(1 − betatgl)ᵏ`; na fita esse é o peso da palavra que viola uma cláusula. -/
theorem o_relogio_de_bell_e_o_passo_da_fita (c : TGLExt.TGLCoupling)
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) (k : ℕ) :
    (TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k] ρ
        = leituraDe Ppar ρ + ((passo c ^ k : ℝ) : ℂ) • (ρ - leituraDe Ppar ρ) ∧
      ∀ (φ : CNF n) (x : Fin n → Bool), custoCNF φ x = 1 →
        TresDobras.peso φ (passo c) k x = passo c ^ k :=
  ⟨TGLExt.OSeparadorEAsDuasPresencas.o_passo_iterado Ppar Ppar_idempotente Ppar_autoadjunto _
      c.beta_pos.le ρ k,
    fun φ x h => by
      unfold TresDobras.peso
      rw [h, mul_one]⟩

/-- ★★ **O PISO DE BELL NÃO TEM RELÓGIO.** A leitura no par não chega em ato finito, é o limite, e nela
nenhum ato move nada. -/
theorem o_piso_de_bell_nao_tem_relogio (c : TGLExt.TGLCoupling)
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) (hρ : leituraDe Ppar ρ ≠ ρ) :
    (∀ k : ℕ, (TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k] ρ ≠
        leituraDe Ppar ρ) ∧
      (∀ p q, Filter.Tendsto
        (fun k : ℕ => ((TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k] ρ) p q)
        Filter.atTop (nhds (leituraDe Ppar ρ p q))) ∧
      (∀ k : ℕ, (TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k]
        (leituraDe Ppar ρ) = leituraDe Ppar ρ) :=
  TGLExt.OSeparadorEAsDuasPresencas.as_duas_presencas_no_par _ c.beta_pos c.beta_lt_one ρ hρ

/-- ★ **O PISO DA FITA NÃO É TOCADO.** Se alguma palavra paga, em nenhum ato o feixe chega ao número de
Nomes. -/
theorem o_piso_da_fita_nao_e_tocado (c : TGLExt.TGLCoupling) (φ : CNF n) (x : Fin n → Bool)
    (hx : custoCNF φ x ≠ 0) (k : ℕ) : (nomes φ : ℝ) < feixe φ (passo c) k := by
  have h0 := passo_positivo c
  unfold feixe nomes
  rw [Nat.cast_sum]
  refine Finset.sum_lt_sum (fun y _ => ?_) ⟨x, Finset.mem_univ x, ?_⟩
  · by_cases h : custoCNF φ y = 0
    · simp [h]
    · rw [if_neg h, Nat.cast_zero]
      exact (pow_pos h0 _).le
  · rw [if_neg hx, Nat.cast_zero]
    exact pow_pos h0 _

section Relogio

open Classical

theorem existe_o_relogio_do_piso (c : TGLExt.TGLCoupling) :
    ∃ k : ℕ, (2 : ℝ) ^ n * passo c ^ k < QWEN.betatgl c := by
  have hb : 0 < QWEN.betatgl c := c.beta_pos
  have h2 : (0 : ℝ) < 2 ^ n := by positivity
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one (div_pos hb h2) (passo_menor_que_um c)
  refine ⟨k, ?_⟩
  rw [lt_div_iff₀ h2] at hk
  linarith

/-- **O relógio do piso**: o primeiro ato em que a cauda do feixe, `2ⁿ(1 − betatgl)ᵏ`, cai abaixo de
betatgl, o peso da sonda. -/
noncomputable def relogioDoPiso (n : ℕ) (c : TGLExt.TGLCoupling) : ℕ :=
  Nat.find (existe_o_relogio_do_piso (n := n) c)

theorem o_relogio_do_piso_paga (c : TGLExt.TGLCoupling) :
    (2 : ℝ) ^ n * passo c ^ relogioDoPiso n c < QWEN.betatgl c :=
  Nat.find_spec (existe_o_relogio_do_piso c)

theorem depois_do_relogio_paga (c : TGLExt.TGLCoupling) {k : ℕ} (hk : relogioDoPiso n c ≤ k) :
    (2 : ℝ) ^ n * passo c ^ k < QWEN.betatgl c :=
  lt_of_le_of_lt (mul_le_mul_of_nonneg_left
    (pow_le_pow_of_le_one (passo_nao_negativo c) (passo_no_maximo_um c) hk) (by positivity))
    (o_relogio_do_piso_paga c)

/-- ★★ **O RELÓGIO DO PISO DECIDE.** Do relógio do piso em diante, em toda fórmula, há Nome se e só se o
pagamento desce de betatgl. -/
theorem o_relogio_do_piso_decide (c : TGLExt.TGLCoupling) {k : ℕ} (hk : relogioDoPiso n c ≤ k)
    (φ : CNF n) : SAT φ ↔ 1 - razao φ (passo c) k < QWEN.betatgl c := by
  have hp : passo c = 1 - QWEN.betatgl c := rfl
  have h2 := depois_do_relogio_paga c hk
  rw [hp] at h2
  rw [hp]
  constructor
  · intro hs
    have h1 := TGLExt.OCustoGeometricoDoZeroAbsoluto.com_nome_o_pagamento_esfria φ hs
      (QWEN.betatgl c) c.beta_pos c.beta_lt_one k
    linarith
  · intro h
    by_contra hs
    have h1 := TGLExt.OCustoGeometricoDoZeroAbsoluto.sem_nome_o_pagamento_sobrevive φ hs
      (QWEN.betatgl c) c.beta_pos c.beta_lt_one k
    linarith

/-- ★ O relógio do piso não vem antes do ato da fronteira. -/
theorem o_relogio_do_piso_vem_depois_do_ato (c : TGLExt.TGLCoupling) :
    atoDaFronteira n c ≤ relogioDoPiso n c :=
  (o_referencial_sse c _).mp
    ((o_referencial_e_exato (passo_nao_negativo c) (passo_no_maximo_um c) _).mpr
      (lt_trans (o_relogio_do_piso_paga c) c.beta_lt_one))

theorem existe_a_folga (c : TGLExt.TGLCoupling) : ∃ m : ℕ, 1 ≤ (2 : ℝ) ^ m * QWEN.betatgl c := by
  have hb : 0 < QWEN.betatgl c := c.beta_pos
  obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt (QWEN.betatgl c)⁻¹ (by norm_num : (1 : ℝ) < 2)
  refine ⟨m, ?_⟩
  have h := mul_lt_mul_of_pos_right hm hb
  rw [inv_mul_cancel₀ hb.ne'] at h
  exact h.le

/-- A folga do piso: as letras que o peso da sonda custa, `⌈log₂ (1/betatgl)⌉`; não depende de `n`. -/
noncomputable def folgaDoPiso (c : TGLExt.TGLCoupling) : ℕ := Nat.find (existe_a_folga c)

theorem a_folga_paga (c : TGLExt.TGLCoupling) : 1 ≤ (2 : ℝ) ^ folgaDoPiso c * QWEN.betatgl c :=
  Nat.find_spec (existe_a_folga c)

/-- ★★ **O RELÓGIO DO PISO É LINEAR.** Ele vem no máximo nos atos da entropia de `n + folga` letras. -/
theorem o_relogio_do_piso_e_linear (c : TGLExt.TGLCoupling) :
    relogioDoPiso n c ≤ atosDaEntropia (n + folgaDoPiso c) c := by
  apply Nat.find_min' (existe_o_relogio_do_piso c)
  have h1 := (o_referencial_e_exato (n := n + folgaDoPiso c) (passo_nao_negativo c)
    (passo_no_maximo_um c) _).mp (o_referencial_nos_atos_da_entropia c)
  have hf := a_folga_paga c
  rw [pow_add] at h1
  have h2 : (0 : ℝ) < 2 ^ folgaDoPiso c := by positivity
  have e : (2 : ℝ) ^ folgaDoPiso c *
      ((2 : ℝ) ^ n * passo c ^ atosDaEntropia (n + folgaDoPiso c) c)
      < (2 : ℝ) ^ folgaDoPiso c * QWEN.betatgl c := by
    linarith
  exact lt_of_mul_lt_mul_left e h2.le

/-- ★★ **O RELÓGIO DO OPERADOR DA FRONTEIRA.** O piso é assintótico: o feixe tende ao número de Nomes e
não o toca se alguma palavra paga. O relógio é lido dele: o referencial vem no ato da fronteira; do
relógio do piso em diante o pagamento decide contra betatgl, que é o peso que a sonda devolve em toda
leitura; e o relógio do piso vem depois do ato e no máximo nos atos da entropia de `n + folga` letras. -/
theorem o_relogio_do_operador (c : TGLExt.TGLCoupling) :
    (∀ φ : CNF n, Filter.Tendsto (fun k => feixe φ (passo c) k) Filter.atTop
        (nhds (nomes φ : ℝ))) ∧
      (∀ (φ : CNF n) (x : Fin n → Bool), custoCNF φ x ≠ 0 → ∀ k : ℕ,
        (nomes φ : ℝ) < feixe φ (passo c) k) ∧
      (∀ k : ℕ, Referencial n (passo c) k ↔ atoDaFronteira n c ≤ k) ∧
      (∀ k : ℕ, relogioDoPiso n c ≤ k → ∀ φ : CNF n,
        (SAT φ ↔ 1 - razao φ (passo c) k < QWEN.betatgl c)) ∧
      (∀ m : ℕ, (TGLExt.OEcoEOPisoDosVazios.ler^[m + 1]
        (TGLExt.rhoOut (TGLExt.thetaMiguel (QWEN.betatgl c)))).trace = ((QWEN.betatgl c : ℝ) : ℂ)) ∧
      atoDaFronteira n c ≤ relogioDoPiso n c ∧
      relogioDoPiso n c ≤ atosDaEntropia (n + folgaDoPiso c) c :=
  ⟨o_atrator_e_o_numero_de_nomes c, fun φ x hx k => o_piso_da_fita_nao_e_tocado c φ x hx k,
    o_referencial_sse c, fun _ hk φ => o_relogio_do_piso_decide c hk φ,
    fun m => TGLExt.OEcoEOPisoDosVazios.a_sonda_lida_muitas_vezes c.beta_pos.le c.beta_lt_one.le m,
    o_relogio_do_piso_vem_depois_do_ato c, o_relogio_do_piso_e_linear c⟩

end Relogio

/-! ## 6. Parede do relógio -/

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira in
/-- ★★ **PAREDE: O RELÓGIO NA FITA É A FRONTEIRA.** O número de atos é linear; ler cada ato na máquina
de fita com relógio polinomial, recebendo só a fórmula, é exatamente `AFronteira`. -/
theorem o_relogio_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  o_operador_da_fronteira_na_fita_e_a_fronteira

end Fronteira418.PonteDaLegendre

#print axioms Fronteira418.PonteDaLegendre.a_tripla_e_a_conjugada
#print axioms Fronteira418.PonteDaLegendre.a_dupla_e_idempotente
#print axioms Fronteira418.PonteDaLegendre.a_dupla_e_a_leitura_da_conjugacao
#print axioms Fronteira418.PonteDaLegendre.a_legendre_espelha_o_eixo
#print axioms Fronteira418.PonteDaLegendre.a_legendre_inverte_o_modulo
#print axioms Fronteira418.PonteDaLegendre.a_unica_lagrangiana_autoconjugada
#print axioms Fronteira418.PonteDaLegendre.o_contato_do_modulo_um_e_o_invariante_de_J
#print axioms Fronteira418.PonteDaLegendre.a_legendre_inverte_o_modulo_como_o_J_inverte_K
#print axioms Fronteira418.PonteDaLegendre.o_modulo_um_e_o_do_par_de_bell
#print axioms Fronteira418.PonteDaLegendre.a_dupla_nao_e_o_J_duas_vezes
#print axioms Fronteira418.PonteDaLegendre.o_relogio_de_bell_e_o_passo_da_fita
#print axioms Fronteira418.PonteDaLegendre.o_piso_de_bell_nao_tem_relogio
#print axioms Fronteira418.PonteDaLegendre.o_relogio_do_piso_decide
#print axioms Fronteira418.PonteDaLegendre.o_relogio_do_piso_e_linear
#print axioms Fronteira418.PonteDaLegendre.o_relogio_do_operador
#print axioms Fronteira418.PonteDaLegendre.o_relogio_na_fita_e_a_fronteira
