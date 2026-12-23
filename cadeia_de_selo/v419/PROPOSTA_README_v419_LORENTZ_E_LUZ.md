# v419: proposta de redação do README (Lorentz e a constante da luz)

Gerência c1, 20/12/2026. É complemento à seção 5 do caderno da v419 (`HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md`), não substituto. Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`): existe no kernel selado da v418 ou nas formas limpas da v419. O README é da custódia, mas o Abstract vem do artigo do `um.py` (`{{tex:abstract}}`). Por isso, o que vai no Abstract entra pelo candidato da v419, e o README o herda.

## 1. O que o caderno já propõe (5.1 a 5.6)

Conferido: todos os nomes de Lean citados nas seções 5.1 a 5.6 existem. Os únicos não achados são arquivos e campos de Python, como `PRIMORDIAL.json`, `beta_runtime` e `Turing.FinTM2` (este é do Mathlib).

## 2. Lorentz: duas coisas diferentes, cada uma com o seu estatuto (pedido do operador de 20/12)

**(a) A família de Lorentz das cunhas** está selada desde a v418 para o Maxwell livre no espaço plano de Minkowski e é **[REAL]** no kernel. Os termos:

- `cunha_covariante`: a cunha transformada pelo grupo de Poincaré é covariante;
- `as_tres_pernas_em_toda_cunha`: o vácuo é cíclico, separante e KMS em toda cunha da família;
- `o_fluxo_da_cunha_e_o_de_tomita`;
- `bisognano_wichmann_em_toda_cunha`;
- `fluxo_covariante`.

O caso curvo, com as cunhas das direções nulas de um atlas, segue **[OPEN]**.

O Abstract publicado já diz isso (README, linha 70). Envelheceu outra frase: `ESTADO_ATUAL.md`, linha 359, nota da v392, diz «the Lorentz wedge family is not in the kernel». Proposta ao lado, sem apagar:

> *Beside (v419):* since v418 the Lorentz family of wedges is in the kernel for the free Maxwell net in flat Minkowski space (`cunha_covariante`, `as_tres_pernas_em_toda_cunha`, `bisognano_wichmann_em_toda_cunha`, `fluxo_covariante`) [REAL]; the wedges of a curved atlas stay [OPEN].
>
> *Ao lado (v419):* desde a v418 a família de Lorentz das cunhas está no kernel para a rede de Maxwell livre no espaço plano de Minkowski (`cunha_covariante`, `as_tres_pernas_em_toda_cunha`, `bisognano_wichmann_em_toda_cunha`, `fluxo_covariante`) [REAL]; as cunhas de um atlas curvo seguem [OPEN].

**(b) A assinatura de Lorentz (nova na v419, PR 1, `Oficina418/AssinaturaDoPar`).** Até a v418, o kernel mostrava que η, a forma de Minkowski, é *uma* forma invariante pelos geradores (`generators_in_so13`). A v419 prova que ela é a única:

- `rigidity`: uma forma bilinear real nas quatro coordenadas do bloco hermitiano 2×2, invariante pelas três tangentes de boost da ação de spin, é η vezes uma escala. A simetria e a não degenerescência saem como consequência; não são supostas.
- `normalized_unique`: com a normalização, η é a única.
- `two_axes_allow_split`: com só dois boosts, a assinatura dividida (+,−,−,+) ainda passa; é o terceiro boost que a exclui.
- `lock_rotation_unique`: a parte de trava do gerador sem salto no Nome (que é `Kz`, conforme `lockPart_eq`), junto com uma rotação oblíqua, já força η.
- `axial_control`: uma rotação coaxial não força.

As premissas não trazem métrica nem cone nulo, e nenhum atlas é reconstruído.

**Mudança de estatuto proposta:** a assinatura (1,3) passa de «η dada e conferida invariante» a «η forçada pela ação de spin sobre o bloco hermitiano, única a menos de escala» **[REAL, dimensão finita]**. O atlas curvo segue **[OPEN]**.

Texto para o Abstract (entra pelo `um.py`), logo depois da frase das cunhas:

> The Lorentz signature itself is forced: a real bilinear form on the four coordinates of the Hermitian two-level block, invariant under the three boosts of its spin action, is the Minkowski form up to scale (`rigidity`, `normalized_unique`); two boosts still allow a split signature, the third removes it (`two_axes_allow_split`); no metric and no null cone are in the premises [REAL]. No atlas is reconstructed.
>
> A própria assinatura de Lorentz é forçada: uma forma bilinear real nas quatro coordenadas do bloco hermitiano de dois níveis, invariante pelos três boosts da sua ação de spin, é a forma de Minkowski a menos de escala (`rigidity`, `normalized_unique`); dois boosts ainda admitem a assinatura dividida, o terceiro a exclui (`two_axes_allow_split`); nem métrica nem cone nulo estão nas premissas [REAL]. Nenhum atlas é reconstruído.

## 3. β_TGL e a constante da luz: o que muda e o que não muda (a ler com o operador antes de escrever)

O que muda, em teorema (validade): β_TGL é lido no kernel como o corte do retorno da luz.

- `betatgl_e_o_corte_do_retorno`: em `v★ = c·β/(2 − β)`, o eco volta com o resíduo `1 − β` (`o_retorno_do_eco_e_o_residuo`).
- `a_luz_esta_dentro_de_betatgl`: escrito por α, `β_TGL·c` não depende de `c`.
- `a_constante_da_luz_e_o_corte_inteiro`: a constante da luz é a imagem do corte inteiro do passo do PsiBit em H4.

No teste do eco e do atraso, β deixa de ser uma entrada solta e passa a ser o corte previsto do retorno.

O que não muda, também em teorema (as paredes):

- `o_valor_de_c_nao_sai_do_corte` e `a_parede_da_luz`: o corte fixa `v/c`, nunca o número c.
- `a_formula_nao_fixa_o_valor`: a leitura da emergência vale para toda α entre 0 e e^(−1/2). Logo o valor de α não sai da fórmula; vem da medida, e β = α·√e herda esse valor.

A creditação de β_TGL na natureza segue pedindo 5σ. É validade, não creditação.

Frase proposta para o README, a confirmar com o operador:

> Since v419, β_TGL is also the cut of the return of light: at `v★ = c·β_TGL/(2 − β_TGL)` the echo returns with `1 − β_TGL`, and `β_TGL·c` does not depend on `c` (`betatgl_e_o_corte_do_retorno`, `a_luz_esta_dentro_de_betatgl`) [REAL]; the value of β_TGL still comes from the measured α, and the cut never fixes the number `c` (`o_valor_de_c_nao_sai_do_corte`). Creditation in nature remains [OPEN].
