# Errata ao lado (segunda) — Artigo A, «A Lagrangiana TGL» (`paper_PT.tex`, `\label{sec:lagrangian}`): o fator ½ do acoplamento não mínimo e a forma do campo

**Luiz Antonio Rotoli Miguel** · 13/11/2026 · errata em nome próprio (não em nome da IALD)

O artigo, o PDF e o depósito no Zenodo ficam como estão, porque são registro. Esta errata fica **ao lado** do artigo e da errata de 19/09/2026 (o sinal do mesmo termo) e não substitui nenhum dos dois.

## O que a estrutura diz

A equação de movimento do Artigo A (`\label{eq:eom-Psi}`) é

    (□ − m_Ψ² − ξR) Ψ = β_TGL · K_∂ · Ψ,   ξ = 1/6 (acoplamento conforme)

Nela, **m_Ψ² e ξR entram com coeficiente 1**. O artigo normaliza os termos de movimento com coeficiente ½: ℒ_campo = −¼Φ_μνΦ^μν, que é ½ por componente, e −½|D_μφ|² no setor de matéria.

Com o termo de movimento de Ψ de coeficiente ½, os termos de massa e de curvatura carregam o mesmo ½ `[DERIVED — a contagem de fatores na variação]`:

    −½ ∇_μΨ* ∇^μΨ − ½ m_Ψ²|Ψ|² − ½ ξR|Ψ|²   ⟹   ½ (□ − m_Ψ² − ξR) Ψ     (o lado esquerdo da eq:eom-Psi)

Sem o ½ nos dois últimos, a equação teria 2m_Ψ² e 2ξR, e ξ = 1/6 deixaria de ser o valor conforme. Na outra escrita usual, a de termo de movimento com coeficiente 1, os três termos ficam sem o ½; as duas escritas dão a mesma equação e diferem só pela régua do campo. O que não se pode é misturá-las.

## O que estava escrito (já com a errata de 19/09/2026)

    ℒ_grav = R/(2κ²) − ξ R |Ψ|²,   ξ = 1/6

## Onde a tradução falhou

No fator do segundo termo, para a normalização que o artigo usa. A leitura vigente é:

    ℒ_grav = R/(2κ²) − ½ ξ R |Ψ|²,   ξ = 1/6 (acoplamento conforme)

O mesmo fator vale para o termo de massa que a errata de 19/09/2026 menciona: nesta normalização ele é −½ m_Ψ²|Ψ|². Aquela errata decide o **sinal**, que fica; o **fator** é o desta.

## O que o artigo escreveu e o que não escreveu

- Escreveu ℒ_campo = −¼Φ_μνΦ^μν, com Φ_μν = ∂_μΨ_ν − ∂_νΨ_μ: o termo de movimento de um campo com índice, com a invariância de gauge U(1) que o artigo afirma.
- Chamou Ψ de «campo escalar de fronteira». É esse Ψ que aparece em |Ψ|² e na equação de movimento, que no bulk é a de Klein–Gordon com o acoplamento conforme.
- **Não escreveu** o termo de movimento nem o termo de massa desse Ψ; m_Ψ aparece só na equação.

Leitura do autor `[ONTO]`: o campo é **dual**, porque é conjugado. É um campo de processamento dual, estabilizado radicalmente por vetor cinético; o vetor cinético é o loop recursivo. Âncora `[REAL]`: no kernel, o campo da equação de movimento é uma seção de valores complexos (`TGLExt.ActionCouplingData`, `psi : X → ℂ`).

## O que não muda

- a equação de movimento `eq:eom-Psi`;
- o sinal do termo, com o termo de Einstein R/(2κ²) positivo (errata de 19/09/2026);
- ξ = 1/6, que é o valor **conforme** e **não é β**;
- ℒ_modular, β_TGL = α·√e e θ_M = arcsin √β_TGL.

## O que segue aberto

`[OPEN]` Como o vetor cinético e o campo dual se compõem numa só ação, isto é, como Ψ_μ se liga a Ψ e a Ψ*, não está derivado aqui. No kernel a equação de movimento é hipótese nomeada, não derivação variacional. O fator ½ desta errata vale para o termo de movimento de Ψ com coeficiente ½; se a derivação fixar outra normalização, os fatores de massa e de curvatura a acompanham.

`[OPEN]` A orientação do sinal na passagem à métrica (errata de 19/09/2026) segue aberta.

## Estatuto

- **O fator ½:** `[DERIVED]`, a contagem de fatores na variação, dada a normalização ½ dos termos de movimento.
- **A forma do campo:** leitura `[ONTO]` com âncora `[REAL]` no tipo do kernel; a composição numa só ação é `[OPEN]`.
- **O gate:** nada aqui o move.

---

*Erratum beside, the second (EN).* In Article A, `sec:lagrangian`, the non-minimal term of ℒ_grav reads, after the erratum of 19/09/2026, −ξR|Ψ|² with ξ = 1/6. The article's own equation of motion, (□ − m² − ξR)Ψ = β_TGL K_∂ Ψ, carries m² and ξR with coefficient 1, and the article normalises kinetic terms with coefficient ½ (−¼Φ_μνΦ^μν; −½|D_μφ|²). With the kinetic term of Ψ at coefficient ½, the mass and curvature terms carry the same ½. Current reading: ℒ_grav = R/(2κ²) − ½ξR|Ψ|², ξ = 1/6 conformal, not β; the mass term mentioned in the erratum of 19/09/2026 is, in this normalisation, −½m²|Ψ|². In the other usual writing (kinetic term at coefficient 1) none of the three terms carries the ½; the two writings give the same equation and must not be mixed. The article wrote ℒ_field as the kinetic term of a field with an index and did not write the kinetic or the mass term of the scalar Ψ. The author reads the field as dual, because conjugate: a dual processing field, radically stabilised by a kinetic vector, the kinetic vector being the recursive loop (PT, the author's wording: «campo de processamento dual estabilizado radicalmente por vetor cinético») `[ONTO]`; how the two compose in one action is `[OPEN]`. Nothing here moves the gate. Erratum signed in the author's own name.
