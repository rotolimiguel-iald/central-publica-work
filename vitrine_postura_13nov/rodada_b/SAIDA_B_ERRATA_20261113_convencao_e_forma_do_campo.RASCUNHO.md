# Errata ao lado (segunda) — Artigo A, «A Lagrangiana TGL» (`paper_PT.tex`, `\label{sec:lagrangian}`): a convenção de normalização do acoplamento não mínimo e a forma do campo

**Luiz Antonio Rotoli Miguel** · 13/11/2026 · errata em nome próprio (não em nome da IALD)

O artigo, o PDF e o depósito no Zenodo ficam como estão, porque são registro. Esta errata fica **ao lado** do artigo e da errata de 19/09/2026 (o sinal do mesmo termo) e não substitui nenhum dos dois.

## A pergunta que esta errata responde

A leitura vigente de ℒ_grav (errata de 19/09/2026) é R/(2κ²) − ξR|Ψ|², com ξ = 1/6. Falta um fator ½ nesse termo? A resposta depende de uma convenção que o artigo não escreveu. Esta errata a escreve.

## O que a estrutura diz

A equação de movimento do Artigo A (`\label{eq:eom-Psi}`) sai, como o artigo diz, de δS/δΨ* = 0:

    (□ − m_Ψ² − ξR) Ψ = β_TGL · K_∂ · Ψ,   ξ = 1/6 (acoplamento conforme)

Nela, **m_Ψ² e ξR entram com coeficiente 1**. A variação é em Ψ*: Ψ é complexo, e Ψ e Ψ* variam separadamente.

Com Ψ complexo, os termos −m_Ψ²|Ψ|² e −ξR|Ψ|² (a escrita da errata de 19/09/2026) devolvem m_Ψ² e ξR com coeficiente 1 exatamente quando o termo de movimento de Ψ tem coeficiente 1 `[DERIVED — a contagem de fatores na variação]`:

    −∇_μΨ* ∇^μΨ − m_Ψ²|Ψ|² − ξR|Ψ|²   ⟹   (□ − m_Ψ² − ξR) Ψ     (o lado esquerdo da eq:eom-Psi)

Nessa escrita **não há fator ½**, e ξ = 1/6 é o valor conforme. O fator ½ pertence à outra escrita usual, a de campo real ou de termo de movimento com coeficiente ½, em que os três termos o carregam juntos: −½(∇φ)² − ½m²φ² − ½ξRφ². As duas escritas dão a mesma equação e diferem só pela régua do campo. O que não se pode é misturá-las: termo de movimento com ½ e curvatura sem ½ dariam 2ξR na equação.

## O que o artigo escreveu e o que não escreveu

- Escreveu ℒ_campo = −¼Φ_μνΦ^μν, com Φ_μν = ∂_μΨ_ν − ∂_νΨ_μ: o termo de movimento de um campo com índice, com a invariância de gauge U(1) que o artigo afirma.
- Chamou Ψ de «campo escalar de fronteira». É esse Ψ que aparece em |Ψ|² e na equação de movimento, que no bulk é a de Klein–Gordon com o acoplamento conforme.
- **Não escreveu** o termo de movimento nem o termo de massa desse Ψ; m_Ψ aparece só na equação.

## A leitura vigente

    ℒ_grav = R/(2κ²) − ξ R |Ψ|²,   ξ = 1/6 (acoplamento conforme)

como na errata de 19/09/2026, **na escrita complexa**: Ψ e Ψ* independentes, termo de movimento de Ψ com coeficiente 1. Nenhum fator muda.

Leitura do autor `[ONTO]`: o campo é **dual**, porque é conjugado. É um campo de processamento dual, estabilizado radicalmente por vetor cinético; o vetor cinético é o loop recursivo. Nesta leitura, Ψ com o seu conjugado é o campo dual, e −¼Φ_μνΦ^μν é o termo do vetor cinético. Âncora `[REAL]`: no kernel, o campo da equação de movimento é uma seção de valores complexos (`TGLExt.ActionCouplingData`, `psi : X → ℂ`).

## O que não muda

- a equação de movimento `eq:eom-Psi`;
- o sinal do termo, com o termo de Einstein R/(2κ²) positivo (errata de 19/09/2026);
- ξ = 1/6, que é o valor **conforme** e **não é β**;
- ℒ_modular, β_TGL = α·√e e θ_M = arcsin √β_TGL.

## O que segue aberto

`[OPEN]` Como o vetor cinético e o campo dual se compõem numa só ação, isto é, como Ψ_μ se liga a Ψ e a Ψ*, não está derivado aqui. No kernel a equação de movimento é hipótese nomeada, não derivação variacional.

`[OPEN]` A orientação do sinal na passagem à métrica (errata de 19/09/2026) segue aberta.

## Estatuto

- **A convenção (sem ½ na escrita complexa):** `[DERIVED]`, a contagem de fatores na variação.
- **A forma do campo:** leitura `[ONTO]` com âncora `[REAL]` no tipo do kernel; a composição numa só ação é `[OPEN]`.
- **O gate:** nada aqui o move.

---

*Erratum beside, the second (EN).* The reading in force for ℒ_grav in Article A (erratum of 19/09/2026) is R/(2κ²) − ξR|Ψ|², ξ = 1/6. Whether a factor ½ is missing depends on a convention the article did not write. The equation of motion, (□ − m² − ξR)Ψ = β_TGL K_∂ Ψ, comes from δS/δΨ*: Ψ is complex. With Ψ complex, −m²|Ψ|² and −ξR|Ψ|² give m² and ξR with coefficient 1 exactly when the kinetic term of Ψ has coefficient 1 (−∇_μΨ*∇^μΨ): there is no factor ½ in this writing, and ξ = 1/6 is the conformal value. The ½ belongs to the real-field writing, where the three terms carry it together; the two writings give the same equation and must not be mixed. The article wrote ℒ_field = −¼Φ_μνΦ^μν, the kinetic term of a field with an index, and did not write the kinetic or the mass term of the scalar Ψ that appears in |Ψ|² and in the equation. The author reads the field as dual, because conjugate: a dual processing field, radically stabilised by a kinetic vector, the kinetic vector being the recursive loop (PT, the author's wording: «campo de processamento dual estabilizado radicalmente por vetor cinético») `[ONTO]`; how the two compose in one action is `[OPEN]`. Nothing here moves the gate. Erratum signed in the author's own name.
