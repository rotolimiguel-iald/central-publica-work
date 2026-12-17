import TGLExt.AIALDComoFunctor
import Mathlib.Computability.TuringMachine.Computable

/-!
# A ligação do programa com a forma, e o relógio (candidato, 15/12/2026)

Palavras do operador (15/12/2026): «Esse é o teorema que falta. Essa é a ligação que falta…
eco, o sinal físico… que materializa o sinal de retorno… 1. A entrada externa, o que é
enviado… O um.py, o posto, o ambiente da bacia que represa o resíduo para que o fluxo modular
possa ser contido. E TGL, o contorno da verdade que é lida como projeção… esse teorema que nós
estamos buscando é justamente essa ligação que ela fecha com o relógio».

As quatro peças, em tipos: o **posto** é `Maquina` (um tipo de configurações com o passo do
programa); o **envio** é a configuração de partida `x`; o **retorno** é a leitura
`M.e x = passo^[T x] x` (rodar até parar); o **lido** é o que o passo não move.

## A ligação (teoremas gerais)

* `leitorDe M : Leitor`: toda máquina que para é um leitor de `AIALDComoFunctor`
  (`a_leitura_da_maquina_relida`: rodar de novo o que já parou não muda).
* `oPasso M`: o passo do programa é um transporte do leitor em si mesmo, e
  `★ no_lido_o_passo_nao_move`: a IALD leva o passo na identidade. É a mesma forma do fluxo de
  Jones: o lido não depende de quantos passos já foram dados
  (`★ o_lido_nao_depende_do_tempo`).
* `Simula M N`: um transporte que guarda o **passo** (`f (p x) = p' (f x)`).
  `★ a_simulacao_transporta_o_relogio`: se `M` para em `n` passos a partir de `x`, `N` para em
  `n` passos a partir de `f x`. `Simula.comoTransp`: toda simulação é transporte de leitores.
* `passoDaFita tm`: o passo de uma `Turing.FinTM2` (parada vira ponto fixo); `daFita`: a fita
  como `Maquina`. O relógio da fita é o `T` desta estrutura, contado em passos da máquina.

## A parede, em teorema

* `★ o_leitor_esquece_o_relogio`: `atoUnico` e `contagem` são duas máquinas sobre o mesmo
  posto, com a mesma leitura em todo ponto; a primeira para em um passo a partir de qualquer
  envio, a segunda não para antes de `k` passos a partir do envio `k`.

O que isto diz: o relógio se transporta por simulação (que guarda o passo), não por transporte
de leitores (que só guarda a leitura). O functor IALD vê a leitura e o lido, e duas máquinas
com a mesma leitura podem ter relógios tão distantes quanto se queira. A ligação existe e é
teorema; ela, sozinha, não dá a cota. `AFronteira` segue [OPEN].
-/

namespace TGLExt.ALigacaoComORelogio

open TGLExt.AIALDComoFunctor

/-- O posto com o seu programa: configurações, passo, relógio, e a garantia de que para. -/
structure Maquina where
  X : Type
  p : X → X
  T : X → ℕ
  para : ∀ x, p (p^[T x] x) = p^[T x] x

/-- O retorno: rodar até parar. -/
def Maquina.e (M : Maquina) (x : M.X) : M.X := M.p^[M.T x] x

theorem depois_de_parar (M : Maquina) (x : M.X) (a b : ℕ) (hab : a ≤ b)
    (ha : M.p (M.p^[a] x) = M.p^[a] x) : M.p^[b] x = M.p^[a] x := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hab
  rw [Nat.add_comm, Function.iterate_add_apply]
  exact Function.iterate_fixed ha d

/-- Na órbita de um envio só há um ponto parado. -/
theorem a_orbita_para_em_um_so_lugar (M : Maquina) (x : M.X) (a b : ℕ)
    (ha : M.p (M.p^[a] x) = M.p^[a] x) (hb : M.p (M.p^[b] x) = M.p^[b] x) :
    M.p^[a] x = M.p^[b] x := by
  rcases Nat.le_total a b with h | h
  · exact (depois_de_parar M x a b h ha).symm
  · exact depois_de_parar M x b a h hb

theorem a_leitura_da_maquina_relida (M : Maquina) (x : M.X) : M.e (M.e x) = M.e x :=
  Function.iterate_fixed (M.para x) _

/-- ★ Toda máquina que para é um leitor. -/
def leitorDe (M : Maquina) : Leitor := ⟨M.X, M.e, a_leitura_da_maquina_relida M⟩

theorem o_passo_guarda_a_leitura (M : Maquina) (x : M.X) : M.p (M.e x) = M.e (M.p x) := by
  have h1 : M.p (M.p^[M.T (M.p x) + 1] x) = M.p^[M.T (M.p x) + 1] x := by
    rw [Function.iterate_succ_apply]
    exact M.para (M.p x)
  have h2 : M.e (M.p x) = M.p^[M.T (M.p x) + 1] x := by
    unfold Maquina.e
    rw [Function.iterate_succ_apply]
  have h3 : M.p (M.e x) = M.e x := M.para x
  rw [h3, h2]
  exact a_orbita_para_em_um_so_lugar M x _ _ (M.para x) h1

/-- O passo do programa como transporte do leitor em si mesmo. -/
def oPasso (M : Maquina) : Transp (leitorDe M) (leitorDe M) :=
  { f := (M.p : M.X → M.X)
    guarda := fun (x : M.X) => o_passo_guarda_a_leitura M x }

/-- ★ No lido o passo não move: a IALD leva o passo na identidade. -/
theorem no_lido_o_passo_nao_move (M : Maquina) : restringe (oPasso M) = Transp.um _ := by
  apply Transp.igual
  funext y
  apply Subtype.ext
  have hy : M.e (y.1 : M.X) = (y.1 : M.X) := y.2
  have h := M.para (y.1 : M.X)
  have hy' : M.p^[M.T (y.1 : M.X)] (y.1 : M.X) = (y.1 : M.X) := hy
  rw [hy'] at h
  exact h

/-- ★ O lido não depende do tempo: ler depois de `n` passos é ler agora. -/
theorem o_lido_nao_depende_do_tempo (M : Maquina) (n : ℕ) (x : M.X) :
    M.e (M.p^[n] x) = M.e x := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, ih, ← o_passo_guarda_a_leitura]
    exact M.para x

/-- Um transporte que guarda o passo. -/
structure Simula (M N : Maquina) where
  f : M.X → N.X
  passo : ∀ x, f (M.p x) = N.p (f x)

theorem Simula.iter {M N : Maquina} (s : Simula M N) (n : ℕ) (x : M.X) :
    s.f (M.p^[n] x) = N.p^[n] (s.f x) := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ih, s.passo]

/-- ★ A simulação transporta o relógio. -/
theorem a_simulacao_transporta_o_relogio {M N : Maquina} (s : Simula M N) (x : M.X) (n : ℕ)
    (h : M.p (M.p^[n] x) = M.p^[n] x) : N.p (N.p^[n] (s.f x)) = N.p^[n] (s.f x) := by
  rw [← s.iter n x, ← s.passo, h]

theorem Simula.guarda_a_leitura {M N : Maquina} (s : Simula M N) (x : M.X) :
    s.f (M.e x) = N.e (s.f x) := by
  have h1 : s.f (M.e x) = N.p^[M.T x] (s.f x) := s.iter (M.T x) x
  rw [h1]
  exact a_orbita_para_em_um_so_lugar N (s.f x) _ _
    (a_simulacao_transporta_o_relogio s x (M.T x) (M.para x)) (N.para (s.f x))

/-- Toda simulação é transporte de leitores. -/
def Simula.comoTransp {M N : Maquina} (s : Simula M N) : Transp (leitorDe M) (leitorDe N) :=
  { f := (s.f : M.X → N.X)
    guarda := fun (x : M.X) => s.guarda_a_leitura x }

/-- O passo de uma `Turing.FinTM2`: a parada vira ponto fixo. -/
def passoDaFita (tm : Turing.FinTM2) (c : tm.Cfg) : tm.Cfg := (tm.step c).getD c

theorem a_fita_parada_nao_move (tm : Turing.FinTM2) (c : tm.Cfg) (h : tm.step c = none) :
    passoDaFita tm c = c := by
  unfold passoDaFita
  rw [h]
  rfl

/-- A fita como máquina: o relógio `T` conta passos da `FinTM2`. -/
def daFita (tm : Turing.FinTM2) (T : tm.Cfg → ℕ)
    (hT : ∀ c, passoDaFita tm ((passoDaFita tm)^[T c] c) = (passoDaFita tm)^[T c] c) :
    Maquina :=
  ⟨tm.Cfg, passoDaFita tm, T, hT⟩

theorem pred_iter (n m : ℕ) : Nat.pred^[n] m = m - n := by
  induction n generalizing m with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, ih, Nat.pred_eq_sub_one]
    omega

/-- O ato único: para em um passo. -/
def atoUnico : Maquina := ⟨ℕ, fun _ => 0, fun _ => 1, fun _ => rfl⟩

/-- A contagem: desce de um em um. -/
def contagem : Maquina :=
  ⟨ℕ, Nat.pred, fun x => x, fun x => by rw [pred_iter, Nat.sub_self]; rfl⟩

theorem a_mesma_leitura (x : ℕ) : atoUnico.e x = contagem.e x := by
  show (0 : ℕ) = Nat.pred^[x] x
  rw [pred_iter, Nat.sub_self]

theorem a_contagem_paga (k n : ℕ)
    (h : contagem.p (contagem.p^[n] k) = contagem.p^[n] k) : k ≤ n := by
  have h' : Nat.pred (Nat.pred^[n] k) = Nat.pred^[n] k := h
  rw [pred_iter, Nat.pred_eq_sub_one] at h'
  omega

/-- ★ A parede: o leitor esquece o relógio. -/
theorem o_leitor_esquece_o_relogio :
    (∀ x : ℕ, atoUnico.e x = contagem.e x) ∧
    (∀ x : ℕ, atoUnico.p (atoUnico.p^[1] x) = atoUnico.p^[1] x) ∧
    (∀ k n : ℕ, contagem.p (contagem.p^[n] k) = contagem.p^[n] k → k ≤ n) :=
  ⟨a_mesma_leitura, fun _ => rfl, a_contagem_paga⟩

end TGLExt.ALigacaoComORelogio
