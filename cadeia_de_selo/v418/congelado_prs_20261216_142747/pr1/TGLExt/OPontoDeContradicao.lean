import TGLExt.OTracoDaAOrdem

/-!
# O ponto de contradição (candidato v418, fora do selo)

[INPUT] «a projeção da cauda dentro da bacia tem tempo limitado pela contradição (pelo ponto de contradição)».

`morta f u`: lida a palavra `u`, o resto traz a cláusula vazia. `PontoDeContradicao f d`: toda palavra de `d`
letras está morta.

1. `a_contradicao_e_definitiva`: palavra morta continua morta em todo prolongamento.
2. `depois_do_ponto_resta_um`: depois do ponto de contradição, cada corte tem um único resto (o morto).
3. `a_camada_cabe_na_dobra`: em geral, o corte `k` tem no máximo `2ᵏ` restos.
4. ★ `o_tempo_limitado_pela_contradicao`: com ponto de contradição `d`, o leitor por camadas trabalha no máximo
   `budget (size f) (2ᵈ)`: o prazo depende do ponto de contradição e não do número de letras.
5. `com_ponto_nao_ha_nome`: havendo ponto de contradição, não há Nome.
6. ★ PAREDE `a_contradicao_nao_limita_onde_ha_nome`: fórmula com Nome não tem ponto de contradição, para
   nenhum `d`; e no `igual t` há `2ᵗ` restos vivos no corte `t`.

O que NÃO está aqui: a cota em `2ᵈ` é exponencial no ponto de contradição; não está provado que ela não possa
ser trocada por um polinômio em `d` para as fórmulas sem Nome. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OPontoDeContradicao

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto TGLExt.OResiduoEORelogio
open PaidCut418 Factored418 TGLExt.OAlvoDaCota TGLExt.OTracoDaAOrdem

/-- Lida a palavra, o resto já traz a cláusula vazia. -/
def morta (f : Fm) (u : List Bool) : Prop := norm (res f u) = [[]]

/-- A contradição é definitiva. -/
theorem a_contradicao_e_definitiva (f : Fm) (u v : List Bool) (h : morta f u) :
    morta f (u ++ v) := by
  unfold morta at h ⊢
  rw [res_append, ← PaidCut418.stable, h, res_do_morto, norm_do_morto]

/-- O ponto de contradição: toda palavra de `d` letras está morta. -/
def PontoDeContradicao (f : Fm) (d : ℕ) : Prop := ∀ u : List Bool, u.length = d → morta f u

theorem depois_do_ponto (f : Fm) (d k : ℕ) (h : PontoDeContradicao f d) (hk : d ≤ k) :
    ∀ g ∈ camada f k, g = [[]] := by
  intro g hg
  obtain ⟨u, hu, rfl⟩ := mem_camada f k g hg
  have t := a_contradicao_e_definitiva f (u.take d) (u.drop d)
    (h _ (by rw [List.length_take]; omega))
  rw [List.take_append_drop] at t
  exact t

/-- Depois do ponto de contradição, cada corte tem um único resto. -/
theorem depois_do_ponto_resta_um (f : Fm) (d k : ℕ) (h : PontoDeContradicao f d) (hk : d ≤ k) :
    (camada f k).length ≤ 1 := by
  have sub : ∀ g ∈ camada f k, g ∈ ([[[]]] : List Fm) := by
    intro g hg
    rw [depois_do_ponto f d k h hk g hg]
    exact List.mem_cons_self
  exact ((camada_nodup f k).subperm sub).length_le

theorem dobra (L : List Fm) :
    (L.flatMap fun g => [norm (fixa true g), norm (fixa false g)]).length = 2 * L.length := by
  induction L with
  | nil => rfl
  | cons g L ih =>
    rw [List.flatMap_cons, List.length_append, ih, List.length_cons]
    show 2 + 2 * L.length = 2 * (L.length + 1)
    omega

/-- Em geral, o corte `k` tem no máximo `2ᵏ` restos. -/
theorem a_camada_cabe_na_dobra (f : Fm) : ∀ k : ℕ, (camada f k).length ≤ 2 ^ k
  | 0 => Nat.le_refl 1
  | k + 1 => by
      show (passo (camada f k)).length ≤ 2 ^ (k + 1)
      unfold TGLExt.OTetoDoCorte.passo
      have a := (List.dedup_sublist
        ((camada f k).flatMap fun g => [norm (fixa true g), norm (fixa false g)])).length_le
      rw [dobra] at a
      have b := a_camada_cabe_na_dobra f k
      rw [pow_succ]
      omega

/-- ★ **O TEMPO LIMITADO PELA CONTRADIÇÃO.** -/
theorem o_tempo_limitado_pela_contradicao (f : Fm) (d : ℕ) (h : PontoDeContradicao f d) :
    (PaidCut418.solve f).2 ≤ budget (size f) (2 ^ d) := by
  refine paid f (2 ^ d) (fun k _ => ?_)
  by_cases hk : d ≤ k
  · exact (depois_do_ponto_resta_um f d k h hk).trans Nat.one_le_two_pow
  · exact (a_camada_cabe_na_dobra f k).trans (Nat.pow_le_pow_right (by decide) (by omega))

/-- Havendo ponto de contradição, não há Nome. -/
theorem com_ponto_nao_ha_nome (f : Fm) (d : ℕ) (h : PontoDeContradicao f d) : ¬ satisfazivel f := by
  rintro ⟨w, hw⟩
  have a : res f w = [] := norm_eq_nil _ ((PaidCut418.accepts_iff f w).mp hw)
  have b : res f (w ++ List.replicate d false) = [] := by rw [res_append, a, res_do_vazio]
  have c := a_contradicao_e_definitiva f ((w ++ List.replicate d false).take d)
    ((w ++ List.replicate d false).drop d)
    (h _ (by rw [List.length_take, List.length_append, List.length_replicate]; omega))
  rw [List.take_append_drop] at c
  unfold morta at c
  rw [b, norm_vazio] at c
  exact List.cons_ne_nil _ _ c.symm

theorem o_igual_tem_nome (t : ℕ) : satisfazivel (igual t) :=
  ⟨List.replicate t false ++ List.replicate t false,
    (so_casa_consigo t _ _ (by simp) (by simp)).mpr rfl⟩

/-- ★ **PAREDE.** Onde há Nome não há ponto de contradição; e no `igual t` os restos vivos são `2ᵗ`. -/
theorem a_contradicao_nao_limita_onde_ha_nome (t d : ℕ) :
    ¬ PontoDeContradicao (igual t) d ∧ 2 ^ t ≤ (camada (igual t) t).length :=
  ⟨fun h => com_ponto_nao_ha_nome _ d h (o_igual_tem_nome t), os_restos_do_igual t⟩

end TGLExt.OPontoDeContradicao

#print axioms TGLExt.OPontoDeContradicao.a_contradicao_e_definitiva
#print axioms TGLExt.OPontoDeContradicao.depois_do_ponto_resta_um
#print axioms TGLExt.OPontoDeContradicao.a_camada_cabe_na_dobra
#print axioms TGLExt.OPontoDeContradicao.o_tempo_limitado_pela_contradicao
#print axioms TGLExt.OPontoDeContradicao.com_ponto_nao_ha_nome
#print axioms TGLExt.OPontoDeContradicao.a_contradicao_nao_limita_onde_ha_nome
