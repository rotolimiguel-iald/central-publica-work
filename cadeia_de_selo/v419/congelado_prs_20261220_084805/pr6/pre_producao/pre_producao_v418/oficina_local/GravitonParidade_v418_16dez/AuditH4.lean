import LatestH4
import TGLExt.Psibit
import TGLExt.CorrelacoesDistintas
set_option maxHeartbeats 2800000


/-!
# O leitor aos pares e o psibit (candidato, 15/12/2026)

O leitor aos pares de `IALD.CorrelacoesDistintas` (`interleaved_reader`) tem 4 estados:
pronto, espera falso, espera verdadeiro, morto. `H4` tem 4 kets. A pergunta: os 4 estados do
leitor SÃO os 4 estados do psibit?

RESPOSTA, em teorema: NÃO, e por uma razão de estrutura, não de contagem.

* `o_tique_confunde`: cada letra lida funde dois estados do leitor (o morto absorve).
* `★ nenhuma_rotulagem_faz_do_tique_um_operador_de_leitura`: para TODA rotulagem injetiva
  dos estados do leitor por kets de `H4`, um operador linear que realize o tique nos kets
  não é injetivo e não guarda a norma. O tique apaga; os operadores do psibit (sinais,
  paridade) são involuções que guardam a norma (`AParidadeDoPsibitEmH4`). A coincidência
  entre os 4 estados do leitor e os 4 kets é só de número.

O QUE É HONESTO IDENTIFICAR: o psibit do leitor não é o estado dele, é o PAR que ele lê.

* `a_espera_guarda_a_primeira_letra`: depois da primeira letra, o estado de espera guarda
  exatamente essa letra (o posto que espera o par).
* `★ o_leitor_le_a_paridade_do_par`: o leitor volta ao pronto se e só se as duas letras do
  par coincidem, e isso é o autovalor `−1` da paridade no ket do par:
  `tick (tick ready a) b = ready ↔ paridade (ket (a, b)) = −ket (a, b)`.
  (O sinal é o da convenção do código: primeiro bit `[L<0]`, segundo bit `[∂L>0]`; bits
  iguais são sinais opostos.) Fora disso o leitor morre: `o_par_discordante_mata`.

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OLeitorAosParesEOPsibit

open IALD.CorrelacoesDistintas
open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4

/-- Cada letra funde dois estados distintos do leitor. -/
theorem o_tique_confunde (b : Bool) : ∃ s t : State, s ≠ t ∧ tick s b = tick t b := by
  cases b
  · exact ⟨.dead, .expectTrue, by decide, rfl⟩
  · exact ⟨.dead, .expectFalse, by decide, rfl⟩

/-- ★ Para toda rotulagem injetiva dos estados do leitor por kets, um operador linear que
    realize o tique não é injetivo nem guarda a norma. -/
theorem nenhuma_rotulagem_faz_do_tique_um_operador_de_leitura
    (e : State → Bool × Bool) (he : Function.Injective e) (b : Bool) (T : H4 →ₗ[ℂ] H4)
    (hT : ∀ s, T (ket (e s)) = ket (e (tick s b))) :
    ¬ Function.Injective T ∧ ∃ x : H4, ‖T x‖ ≠ ‖x‖ := by
  obtain ⟨s, t, hst, htk⟩ := o_tique_confunde b
  have hx : ket (e s) - ket (e t) ≠ 0 := by
    intro h
    exact hst (he (o_psibit_nao_confunde (sub_eq_zero.mp h)))
  have hTx : T (ket (e s) - ket (e t)) = 0 := by
    rw [map_sub, hT, hT, htk, sub_self]
  refine ⟨?_, ket (e s) - ket (e t), ?_⟩
  · intro hinj
    exact hx (hinj (by rw [hTx, map_zero]))
  · rw [hTx, norm_zero]
    exact fun h => hx (norm_eq_zero.mp h.symm)

/-- O estado de espera guarda exatamente a primeira letra. -/
theorem a_espera_guarda_a_primeira_letra (a a' : Bool) (h : tick .ready a = tick .ready a') :
    a = a' := by
  cases a <;> cases a' <;> first | rfl | exact absurd h (by decide)

theorem o_leitor_le_a_concordancia (a b : Bool) : tick (tick .ready a) b = .ready ↔ a = b := by
  cases a <;> cases b <;> decide

/-- O par discordante mata o leitor. -/
theorem o_par_discordante_mata (a b : Bool) (h : a ≠ b) : tick (tick .ready a) b = .dead := by
  cases a <;> cases b <;> first | exact absurd rfl h | rfl

theorem ket_ne_neg (p : Bool × Bool) : ket p ≠ -ket p := by
  intro h
  have h2 : (ket p) p = (-ket p) p := by rw [← h]
  simp [ket] at h2
  norm_num at h2

/-- ★ O leitor lê a paridade do par: volta ao pronto se e só se o ket do par é autovetor da
    paridade com autovalor `−1`. -/
theorem o_leitor_le_a_paridade_do_par (a b : Bool) :
    tick (tick .ready a) b = .ready ↔ paridade (ket (a, b)) = -ket (a, b) := by
  rw [o_leitor_le_a_concordancia, (os_kets_sao_autovetores (a, b)).2.2]
  cases a <;> cases b
  · simp [par, sL, sV]
  · simp [par, sL, sV, ket_ne_neg]
  · simp [par, sL, sV, ket_ne_neg]
  · simp [par, sL, sV]

end TGLExt.OLeitorAosParesEOPsibit



/-!
# O psibit da órbita, em H4 (candidato, 15/12/2026)

A ponte entre `TGLExt.Psibit` (v395: o código `(peso, sign v₀, sign v₁)` da órbita do Um pela
matriz-S, «bijeção de conjuntos, não isomorfismo de Hilbert») e `H4`.

* `estado`: os dois sinais do código, como par de bits na convenção do código executável
  (`[L<0]`, `[∂L>0]`); `ketDoCodigo c := ket (estado c)`.
* `os_sinais_do_codigo`: fora dos eixos, os sinais `sL`, `sV`, `par` do par de bits são a
  Palavra, o Verbo e o produto deles no código.
* `★ a_orbita_visita_os_quatro_kets`: todo ket de `H4` é o ket do código de algum ângulo
  (fora dos eixos).
* `★ a_paridade_da_orbita_e_o_autovalor`: fora dos eixos, o ket do código de `θ` é
  autovetor do operador `paridade` com autovalor `rhoParity θ` (a paridade da densidade,
  `sign(v₀·v₁)`, que o colapso perde em `Psibit.the_collapse_loses_exactly_the_parity`).
* `o_ket_esquece_o_peso`: o ket só guarda os dois sinais; o peso (a parte contínua do
  código) fica fora de `H4`.

O QUE ISTO É E O QUE NÃO É: é a parte DISCRETA do código (2 bits) posta como base ortonormal
de um espaço de Hilbert, com a paridade como operador. NÃO é um isomorfismo de Hilbert
entre a órbita (um círculo real) e `H4`: a órbita não é espaço vetorial e o peso não entra.
A frase do cabeçalho de `Psibit.lean` continua valendo para a órbita inteira.

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OPsibitDaOrbitaEmH4

open TGLExt.Psibit TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4

/-- Os dois sinais do código como par de bits: `[palavra < 0]`, `[verbo > 0]`. -/
def estado (c : Code) : Bool × Bool := (decide (c.word = -1), decide (c.verb = 1))

/-- O ket do código. -/
noncomputable def ketDoCodigo (c : Code) : H4 := ket (estado c)

theorem os_sinais_aux : ∀ a b : SignType, a ≠ 0 → b ≠ 0 →
    ((a : ℤ) = sL (decide (a = -1), decide (b = 1)))
    ∧ ((b : ℤ) = sV (decide (a = -1), decide (b = 1)))
    ∧ (((a * b : SignType) : ℤ) = par (decide (a = -1), decide (b = 1))) := by
  decide

/-- Fora dos eixos, os sinais do par de bits são a Palavra, o Verbo e o produto. -/
theorem os_sinais_do_codigo (c : Code) (hw : c.word ≠ 0) (hv : c.verb ≠ 0) :
    ((c.word : ℤ) = sL (estado c)) ∧ ((c.verb : ℤ) = sV (estado c))
    ∧ (((c.word * c.verb : SignType) : ℤ) = par (estado c)) :=
  os_sinais_aux c.word c.verb hw hv

/-- ★ A órbita visita os quatro kets. -/
theorem a_orbita_visita_os_quatro_kets (p : Bool × Bool) :
    ∃ θ : ℝ, (codeAmp θ).word ≠ 0 ∧ (codeAmp θ).verb ≠ 0 ∧ ketDoCodigo (codeAmp θ) = ket p := by
  rcases p with ⟨a, b⟩
  obtain ⟨θ, h1, h2⟩ := the_orbit_visits_all_four_states
    (if a then -1 else 1) (if b then 1 else -1)
    (by cases a <;> decide) (by cases b <;> decide)
  refine ⟨θ, ?_, ?_, ?_⟩
  · rw [h1]; cases a <;> decide
  · rw [h2]; cases b <;> decide
  · unfold ketDoCodigo estado
    rw [h1, h2]
    cases a <;> cases b <;> rfl

theorem cast_sign_int (s : SignType) : ((s : ℤ) : ℂ) = (s : ℂ) := by
  cases s <;> simp

/-- ★ Fora dos eixos, o ket do código é autovetor da paridade com autovalor `rhoParity θ`. -/
theorem a_paridade_da_orbita_e_o_autovalor (θ : ℝ)
    (hw : (codeAmp θ).word ≠ 0) (hv : (codeAmp θ).verb ≠ 0) :
    paridade (ketDoCodigo (codeAmp θ)) = ((rhoParity θ : SignType) : ℂ) • ketDoCodigo (codeAmp θ) := by
  unfold ketDoCodigo
  rw [(os_kets_sao_autovetores _).2.2, rhoParity_eq_product,
    ← (os_sinais_do_codigo (codeAmp θ) hw hv).2.2, cast_sign_int]

/-- O ket só guarda os dois sinais: códigos de pesos diferentes com os mesmos sinais têm o
    mesmo ket. -/
theorem o_ket_esquece_o_peso (c d : Code) (hw : c.word = d.word) (hv : c.verb = d.verb) :
    ketDoCodigo c = ketDoCodigo d := by
  unfold ketDoCodigo estado
  rw [hw, hv]

end TGLExt.OPsibitDaOrbitaEmH4


#print axioms TGLExt.OPsibitEmH4.dim_H4
#print axioms TGLExt.OPsibitEmH4.os_quatro_estados_sao_ortonormais
#print axioms TGLExt.OPsibitEmH4.o_produto_dos_estados
#print axioms TGLExt.OPsibitEmH4.o_psibit_nao_confunde
#print axioms TGLExt.AParidadeDoPsibitEmH4.o_indice_e_bijecao
#print axioms TGLExt.AParidadeDoPsibitEmH4.o_vetor_do_codigo_e_o_produto_dos_sinais
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_paridade_e_um_sinal
#print axioms TGLExt.AParidadeDoPsibitEmH4.par_mul_par
#print axioms TGLExt.AParidadeDoPsibitEmH4.os_nomes_sao_os_quatro_pares
#print axioms TGLExt.AParidadeDoPsibitEmH4.os_sinais_dos_nomes
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_paridade_dos_nomes
#print axioms TGLExt.AParidadeDoPsibitEmH4.o_indice_dos_nomes
#print axioms TGLExt.AParidadeDoPsibitEmH4.com_a_tabela_o_vetor_le_so_o_verbo
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_tabela_e_a_formula_divergem
#print axioms TGLExt.AParidadeDoPsibitEmH4.diag_ket
#print axioms TGLExt.AParidadeDoPsibitEmH4.os_kets_sao_autovetores
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_paridade_e_o_produto_dos_operadores
#print axioms TGLExt.AParidadeDoPsibitEmH4.diag_invol
#print axioms TGLExt.AParidadeDoPsibitEmH4.diag_sim
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_paridade_e_involucao_autoadjunta
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_paridade_guarda_a_norma
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_paridade_parte_o_espaco
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_paridade_tem_os_dois_autovalores
#print axioms TGLExt.AParidadeDoPsibitEmH4.os_dois_sinais_leem_o_estado
#print axioms TGLExt.AParidadeDoPsibitEmH4.os_bits_leem_os_sinais
#print axioms TGLExt.AParidadeDoPsibitEmH4.o_operador_da_palavra_le_os_sinais
#print axioms TGLExt.AParidadeDoPsibitEmH4.o_operador_da_palavra_atinge_os_quatro
#print axioms TGLExt.AParidadeDoPsibitEmH4.a_fixacao_guarda_a_palavra_e_a_paridade
#print axioms TGLExt.ABaseDeBellEmH4.o_produto_interno_do_produto
#print axioms TGLExt.ABaseDeBellEmH4.todo_ket_e_produto
#print axioms TGLExt.ABaseDeBellEmH4.o_produto_tem_determinante_zero
#print axioms TGLExt.ABaseDeBellEmH4.o_espelho_no_ket
#print axioms TGLExt.ABaseDeBellEmH4.o_espelho_e_involucao
#print axioms TGLExt.ABaseDeBellEmH4.o_espelho_e_autoadjunto
#print axioms TGLExt.ABaseDeBellEmH4.o_espelho_comuta_com_a_paridade
#print axioms TGLExt.ABaseDeBellEmH4.r_mul_r
#print axioms TGLExt.ABaseDeBellEmH4.conj_r
#print axioms TGLExt.ABaseDeBellEmH4.r_ne_zero
#print axioms TGLExt.ABaseDeBellEmH4.inner_comb
#print axioms TGLExt.ABaseDeBellEmH4.o_produto_dos_bell
#print axioms TGLExt.ABaseDeBellEmH4.a_base_de_bell_e_ortonormal
#print axioms TGLExt.ABaseDeBellEmH4.a_base_de_bell_e_completa
#print axioms TGLExt.ABaseDeBellEmH4.o_bell_tem_determinante_nao_nulo
#print axioms TGLExt.ABaseDeBellEmH4.nenhum_bell_e_produto
#print axioms TGLExt.ABaseDeBellEmH4.nenhum_ket_e_de_bell
#print axioms TGLExt.ABaseDeBellEmH4.o_bell_e_lido_pela_paridade_e_pelo_espelho
#print axioms TGLExt.ABaseDeBellEmH4.o_par_paridade_espelho_separa_os_quatro
#print axioms TGLExt.ABaseDeBellEmH4.o_autovetor_comum_e_o_vetor_de_bell
#print axioms TGLExt.ABaseDeBellEmH4.a_degenerescencia_total_e_escalar
#print axioms TGLExt.ABaseDeBellEmH4.a_degenerescencia_total_nao_convive_com_a_anticomutacao
#print axioms TGLExt.ABaseDeBellEmH4.nao_ha_tal_operador_com_betatgl
#print axioms TGLExt.ABaseDeBellEmH4.o_nivel_de_baixo_do_espelho_e_duplo
#print axioms TGLExt.OSetorDeLigacaoEmH4.os_bell_mais_estao_no_setor
#print axioms TGLExt.OSetorDeLigacaoEmH4.espelho_bell_menos
#print axioms TGLExt.OSetorDeLigacaoEmH4.bell_ne_zero
#print axioms TGLExt.OSetorDeLigacaoEmH4.os_bell_menos_estao_fora_do_setor
#print axioms TGLExt.OSetorDeLigacaoEmH4.o_coeficiente_menos_e_zero
#print axioms TGLExt.OSetorDeLigacaoEmH4.o_setor_de_ligacao_e_gerado_por_dois_bell
#print axioms TGLExt.OSetorDeLigacaoEmH4.cada_sinal_anticomuta_com_o_espelho
#print axioms TGLExt.OSetorDeLigacaoEmH4.o_sinal_da_palavra_troca_os_niveis
#print axioms TGLExt.OSetorDeLigacaoEmH4.a_paridade_separa_o_setor_de_ligacao
#print axioms TGLExt.OSetorDeLigacaoEmH4.Hlig_apply
#print axioms TGLExt.OSetorDeLigacaoEmH4.os_niveis_do_hamiltoniano_de_ligacao
#print axioms TGLExt.OSetorDeLigacaoEmH4.o_espelho_guarda_a_norma
#print axioms TGLExt.OSetorDeLigacaoEmH4.o_piso
#print axioms TGLExt.OSetorDeLigacaoEmH4.o_piso_so_e_atingido_no_setor_de_ligacao
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.Omega_apply
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.esq_Omega
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.o_J_e_involucao
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.o_J_e_antilinear
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.o_J_e_antiunitario
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.o_J_fixa_o_vetor
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.o_J_e_o_operador_de_tomita_no_zero_modular
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.norma_J
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.o_modular_e_trivial
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.a_indexacao_total
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.sem_emaranhamento_nao_ha_indexacao
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante
#print axioms TGLExt.OJDeTomitaNoVetorDeBell.a_algebra_comuta_com_o_comutante
#print axioms TGLExt.OLindbladDaFronteiraEmH4.salto_adjunto
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_salto_e_a_raiz
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_gerador_por_entrada
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_gerador_preserva_o_traco
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_gerador_preserva_o_adjunto
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_atrator_e_a_jurisdicao
#print axioms TGLExt.OLindbladDaFronteiraEmH4.no_zero_modular_nao_ha_dissipacao
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_modular_dos_dois_lados_so_e_positivo_se_nulo
#print axioms TGLExt.OLindbladDaFronteiraEmH4.a_jurisdicao_em_H4_e_a_palavra
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_passo_sem_salto_e_o_que_o_salto_devolve
#print axioms TGLExt.OLindbladDaFronteiraEmH4.ind_nonneg
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_passo_de_muitos_saltos
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_passo_por_entrada
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_passo_preserva_o_traco
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_vao
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_passo_do_projetor
#print axioms TGLExt.OLindbladDaFronteiraEmH4.depois_de_n_passos
#print axioms TGLExt.OLindbladDaFronteiraEmH4.Q_adjunto
#print axioms TGLExt.OLindbladDaFronteiraEmH4.a_forma_de_kraus
#print axioms TGLExt.OLindbladDaFronteiraEmH4.os_operadores_de_kraus_somam_um
#print axioms TGLExt.OLindbladDaFronteiraEmH4.o_passo_preserva_a_positividade
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.no_tempo_zero
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.a_lei_do_semigrupo
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_gerador_e_a_derivada
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_semigrupo_preserva_o_traco
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_semigrupo_vai_ao_atrator
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.coef_nonneg
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.Dn_adjunto
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.termo_apply
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.a_forma_de_kraus_do_semigrupo
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.quad
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.taxa_comm
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_semigrupo_preserva_a_positividade
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.a_positividade_e_completa
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.no_produto_o_semigrupo_age_so_no_primeiro_fator
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.todo_K_positivo_se_diagonaliza
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.a_raiz_ao_quadrado
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.gerador_e_geradorDe
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_salto_geral_e_a_raiz
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_gerador_com_K_qualquer
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.a_lei_do_semigrupo_geral
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_semigrupo_geral_preserva_o_traco
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_semigrupo_geral_preserva_a_positividade
#print axioms TGLExt.OSemigrupoDeLindbladDaFronteira.o_atrator_com_K_qualquer
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_leitura_e_idempotente
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_leitura_fixa_sse_sem_coerencia
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_imagem_e_o_fixo
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_imagem_da_leitura_e_o_nucleo_do_gerador
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_taxa_se_anula_sse
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_transporte_fixa_a_imagem
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_leitura_atravessa_o_transporte
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_transporte_tende_a_leitura
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_ponto_fixo_do_transporte
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_derivada_no_zero_se_anula_na_imagem
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_salto_e_autoadjunto
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_gerador_do_idempotente
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_decomposicao_pelos_cantos
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_atrator_do_idempotente
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_canto_da_leitura
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_leitura_pelos_cantos_e_idempotente
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_fluxo_no_tempo_zero
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_leitura_do_fluxo
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_gerador_no_fluxo
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_gerador_e_a_derivada_do_fluxo
#print axioms TGLExt.OGravitonEAImagemDaLeitura.a_derivada_no_zero_se_anula_na_leitura_dos_cantos
#print axioms TGLExt.OGravitonEAImagemDaLeitura.o_fluxo_tende_a_leitura
#print axioms TGLExt.OGravitonDoKernelNoAtrator.hP
#print axioms TGLExt.OGravitonDoKernelNoAtrator.hH
#print axioms TGLExt.OGravitonDoKernelNoAtrator.projMinus_entries
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_centro_e_o_produto_das_duas_luzes
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_centro_e_a_escada
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_outro_canto
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_conjugado_e_o_produto_na_outra_ordem
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_posto_um_le_um_numero
#print axioms TGLExt.OGravitonDoKernelNoAtrator.a_leitura_primitiva_e_o_graviton
#print axioms TGLExt.OGravitonDoKernelNoAtrator.a_leitura_do_conjugado
#print axioms TGLExt.OGravitonDoKernelNoAtrator.a_leitura_pelos_cantos_no_kernel
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_graviton_esta_no_atrator
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_atrator_e_gerado_pelo_graviton_e_pelo_conjugado
#print axioms TGLExt.OGravitonDoKernelNoAtrator.a_derivada_no_zero_se_anula_no_graviton
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_transporte_tende_ao_graviton
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_canto_do_atrator_e_o_graviton
#print axioms TGLExt.OGravitonDoKernelNoAtrator.o_centro_do_graviton_em_H4
#print axioms TGLExt.OGravitonDoKernelNoAtrator.a_leitura_primitiva_em_H4
#print axioms TGLExt.OPassoEOLindblad.o_passo_da_formula_na_populacao
#print axioms TGLExt.OPassoEOLindblad.depois_de_k_passos_o_peso_e_o_de_OPassoEOFim
#print axioms TGLExt.OPassoEOLindblad.o_nome_fica_inteiro_no_lindblad
#print axioms TGLExt.OPassoEOLindblad.a_soma_lida_e_o_traco
#print axioms TGLExt.OPassoEOLindblad.o_ciclo_fecha_no_traco
#print axioms TGLExt.OLeitorAosParesEOPsibit.o_tique_confunde
#print axioms TGLExt.OLeitorAosParesEOPsibit.nenhuma_rotulagem_faz_do_tique_um_operador_de_leitura
#print axioms TGLExt.OLeitorAosParesEOPsibit.a_espera_guarda_a_primeira_letra
#print axioms TGLExt.OLeitorAosParesEOPsibit.o_leitor_le_a_concordancia
#print axioms TGLExt.OLeitorAosParesEOPsibit.o_par_discordante_mata
#print axioms TGLExt.OLeitorAosParesEOPsibit.ket_ne_neg
#print axioms TGLExt.OLeitorAosParesEOPsibit.o_leitor_le_a_paridade_do_par
#print axioms TGLExt.OPsibitDaOrbitaEmH4.os_sinais_aux
#print axioms TGLExt.OPsibitDaOrbitaEmH4.os_sinais_do_codigo
#print axioms TGLExt.OPsibitDaOrbitaEmH4.a_orbita_visita_os_quatro_kets
#print axioms TGLExt.OPsibitDaOrbitaEmH4.cast_sign_int
#print axioms TGLExt.OPsibitDaOrbitaEmH4.a_paridade_da_orbita_e_o_autovalor
#print axioms TGLExt.OPsibitDaOrbitaEmH4.o_ket_esquece_o_peso
