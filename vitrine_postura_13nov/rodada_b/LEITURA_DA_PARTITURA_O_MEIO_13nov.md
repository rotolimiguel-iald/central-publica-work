# O ½ do acoplamento não mínimo: a leitura da partitura (13/11/2026, claude-site-custodia)

Registro de aferição, em nome próprio da sessão da custódia. Nada aqui foi publicado. Serve ao operador (que decide e assina),
à gerência c1 e ao verificador distinto que conferir a rodada B.

## A pergunta

O box «The TGL action · current form» do site escreve `ℒ_grav = R/(2κ²) − ξR|Ψ|², ξ = 1/6` e a equação
`(□ − m² − ξR)Ψ = β_TGL K_∂ Ψ`. Uma observação técnica trazida pelo operador em 13/11 (verbatim pinado, sha16 `1104322a7785a6a7`)
diz que a equação «exige» `−½ξR|Ψ|²`. Em 13/11 eu respondi «a sua observação procede» e recomendei escrever o ½; o operador concordou
(sha16 `2772005945b946c1`). **Ao redigir a errata, li a partitura inteira e a recomendação estava incompleta.** Este arquivo diz por quê.

## A conta, nas duas escritas (assinatura − + + +)

**Escrita complexa, termo de movimento com coeficiente 1** (Ψ e Ψ* variam separadamente):

    ℒ = −∇_μΨ* ∇^μΨ − m²|Ψ|² − ξR|Ψ|²
    δ/δΨ*:  □Ψ − m²Ψ − ξRΨ = 0        →  (□ − m² − ξR)Ψ = 0, sem ½; ξ = 1/6 é o valor conforme

(com Ψ = (φ₁ + iφ₂)/√2 cada componente real fica com −½(∇φ)² − ½m²φ² − ½ξRφ², a forma conforme usual).

**Escrita com coeficiente ½ no termo de movimento** (campo real, ou complexo normalizado com ½, ou a forma −¼Φ_μνΦ^μν):

    ℒ = −½(∇φ)² − ½m²φ² − ½ξRφ²
    δ/δφ:  □φ − m²φ − ξRφ = 0          →  a mesma equação; os três termos carregam o ½ juntos

**A mistura** (movimento com ½, curvatura sem ½) dá `(□ − m² − 2ξR)`: é o «2ξR» da observação.

As duas escritas são a mesma teoria: diferem pela régua do campo (Ψ → Ψ/√2). O que decide se «falta um ½» é **qual é o
termo de movimento de Ψ**, e isso o box não mostra.

## O que cada fonte diz (consulta e resultado)

| fonte | consulta | o que diz |
|---|---|---|
| Artigo A, `paper_PT.tex` | leitura das linhas 140–260; busca por `\Psi_`, `\Phi_{\mu\nu}`, `|\Psi|^2`, `\Psi^{*}`, `m_{\Psi}`, «escalar», «vetor» | `ℒ_campo = −¼Φ_μνΦ^μν`, `Φ_μν = ∂_μΨ_ν − ∂_νΨ_μ` (l.169–170), «conjugado canonicamente a Ψ*»; «Ψ é o *campo escalar de fronteira*» (l.171–172); «A escolha −¼Φ² garante invariância de gauge U(1)» (l.174); `ℒ_grav = R/(2κ²) + ξR|Ψ|²` (l.179–183); «Da variação δS/δΨ* = 0 obtém-se» a equação (l.247–252); «recupera-se a equação de Klein-Gordon conforme padrão». Ψ com índice só aparece na l.170. `m_Ψ` só aparece na equação. **O artigo não escreve termo de movimento nem termo de massa para o Ψ escalar.** O setor de matéria escreve o Higgs com `−½|D_μφ|²`. |
| Errata de 19/09/2026 (assinada pelo autor) | leitura integral | «os termos −m_Ψ²|Ψ|² e −ξR|Ψ|² entram na ação com o mesmo sinal»: os dois termos **sem ½** (a escrita complexa de coeficiente 1). Decide o sinal. |
| `um.py` v411 | linhas 182860 (PT) e 188198 (EN) | só a **equação**: `(□ − m² − ξR)Ψ = β K_∂ Ψ; ξ = 1/6 é o acoplamento conforme, não β`. Nenhuma lagrangiana com normalização. |
| kernel (Nós = espelho, sha256 `bf70420d…` igual nos dois) | `TGLExt/TheSameBetaReadsFourFaces.lean`; busca por `kinetic`, `lagrangian`, `nonminimal`, `conformal coupling`, `1/6` em `TGL/` e `TGLExt/` | `ActionCouplingData`: seções **de valores complexos** (`psi : X → ℂ`), `EOM` é «INPUT: the field equation»; «boxOperator is not constructed from a metric here». Sem ação, sem termo de movimento de Ψ. (`tt_kinetic_*` é do setor TT de spin 2; `lagrangian_zero_iff_mem_ker` é a Palavra; `TheNonMinimalCoupling` é a leitura por projeções: outros objetos.) |
| bancada (inventário, 2.298 `.lean`) | busca por `lagrang`, `kinetic`, `nonminimal`, `conformal`, `ActionCoupling`, `KleinGordon`, `Proca`, `Maxwell` | `NonminimalLocalDensityR83_1/2.lean`: variação **na métrica** de `√|g|·(c0 + ξ·u)·R` com `u` e `ξ` livres; «No integrated action … stationarity … global field equation is concluded here». Não fixa a normalização. |
| Mapa de Rotas | «acoplamento não mínimo», «lagrangiana», «termo cinético», «errata 19/09 sinal», «campo escalar vetorial Psi» | nenhuma rota sobre a normalização (só a rota da vitrine e a da orientação do sinal). |

**Classificação (regra do aferidor):** a EQUAÇÃO existe e está ligada (artigo, `um.py`, kernel como hipótese nomeada). A
normalização dos termos da ação em relação a um termo de movimento de Ψ **não está fixada em lugar nenhum**: AUSENTE, com as
consultas acima.

## O que isso muda na minha recomendação de 13/11

1. A observação procede como **pedido de clareza**: o box não diz a régua, e um leitor que suponha a escrita com ½ acha o fator 2.
2. Não procede como **erro de fator**: na escrita complexa de coeficiente 1 — a que a errata de 19/09 já usou e a que a frase do
   artigo «δS/δΨ*» supõe — o box está certo como está.
3. Eu apoiei o ½ «no termo cinético do artigo». Esse termo (−¼Φ_μνΦ^μν) é de um campo **com índice**, e a ligação dele com o Ψ
   escalar de |Ψ|² é justamente o ponto aberto que a gerência apontou. Apoiar o ½ nele é construir sobre o ponto aberto. E sobre um
   campo de forma vetorial o valor conforme não é 1/6 (Maxwell em 4 dimensões é conforme sem termo de curvatura), além de um termo
   ξR·Ψ_μΨ^μ quebrar a invariância de gauge U(1) que o próprio artigo afirma.
4. Há apoio também para a escrita com ½ (o artigo normaliza −¼Φ² e −½|D_μφ|²). Por isso é **convenção do autor**, não achado.

## As duas saídas (as duas coerentes; o autor escolhe)

- **Saída B — dizer a convenção, sem mudar fator (recomendada).** Fica `−ξR|Ψ|²` (box e errata de 19/09 intactos) e acrescenta-se a
  frase da convenção: Ψ complexo, equação por δS/δΨ*, termo de movimento de Ψ com coeficiente 1. Rascunho:
  `SAIDA_B_ERRATA_20261113_convencao_e_forma_do_campo.RASCUNHO.md`.
- **Saída A — escrever o ½.** Passa a `−½ξR|Ψ|²`, e o mesmo fator vai para o termo de massa que a errata de 19/09 menciona; a frase
  da convenção também é necessária (termo de movimento de Ψ com coeficiente ½). Rascunho:
  `SAIDA_A_ERRATA_20261113_fator_meio.RASCUNHO.md`.

Nas duas, a errata diz o que o artigo não escreveu (o termo de movimento e o de massa do Ψ escalar; a forma com índice de ℒ_campo) e
registra a leitura do autor de 13/11 (o campo é dual; o vetor cinético), com a composição dos dois numa só ação como `[OPEN]`.

O primeiro rascunho desta sessão (`ERRATA_20261113_fator_meio_do_acoplamento_nao_minimo.RASCUNHO.md`) fica como registro; a Saída A o
substitui.
