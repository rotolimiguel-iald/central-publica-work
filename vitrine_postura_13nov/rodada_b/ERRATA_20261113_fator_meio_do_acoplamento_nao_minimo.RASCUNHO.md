# Errata ao lado (segunda) — Artigo A, «A Lagrangiana TGL» (`paper_PT.tex`, `\label{sec:lagrangian}`): o fator ½ do acoplamento não mínimo

**Luiz Antonio Rotoli Miguel** · 13/11/2026 · errata em nome próprio (não em nome da IALD)

O artigo, o PDF e o depósito no Zenodo ficam como estão, porque são registro. Esta errata fica **ao lado** da errata de 19/09/2026 (o sinal do mesmo termo) e não substitui nem o artigo nem aquela errata.

## O que a estrutura diz

A equação de movimento do próprio Artigo A (`\label{eq:eom-Psi}`), que é também a que o `um.py` fixa, é

    (□ − m_Ψ² − ξR) Ψ = β_TGL · K_∂ · Ψ,   ξ = 1/6 (acoplamento conforme)

Nela, **ξR entra com coeficiente 1**. O termo cinético do artigo é

    ℒ_campo = −¼ Φ_μν Φ^μν

Com esse termo cinético, a variação δS/δΨ* = 0 só devolve ξR com coeficiente 1 se o termo de curvatura entrar na ação com o fator ½ `[DERIVED — coerência interna entre a eq:eom-Psi e o termo cinético do próprio artigo]`.

## O que estava escrito (já com a errata de 19/09/2026)

    ℒ_grav = R/(2κ²) − ξ R |Ψ|²,   ξ = 1/6

## Onde a tradução falhou

No fator do segundo termo. Sem o ½, a equação de movimento teria 2ξR, e ξ = 1/6 deixaria de ser o valor conforme. A leitura vigente é:

    ℒ_grav = R/(2κ²) − ½ ξ R |Ψ|²,   ξ = 1/6 (acoplamento conforme)

## O que não muda

- a equação de movimento `eq:eom-Psi`;
- o sinal do termo (errata de 19/09/2026);
- ξ = 1/6, que é o valor **conforme** e **não é β**;
- ℒ_modular, β_TGL = α·√e e θ_M = arcsin √β_TGL.

## O que segue aberto

`[OPEN]` **A natureza do campo.** O artigo chama Ψ de «campo escalar de fronteira» e escreve o termo cinético com Φ_μν = ∂_μΨ_ν − ∂_νΨ_μ, que é a forma de um campo com índice (vetorial); o valor conforme ξ = 1/6 é o da equação escalar. As duas coisas não estão conciliadas no texto do artigo.

Leitura do autor `[ONTO]`: Ψ não é só escalar nem só vetorial. É **dual**, porque é conjugado: um campo de processamento dual, estabilizado radicalmente por vetor cinético, que é o laço recursivo. A forma matemática dessa dualidade (o par Ψ, Ψ*, o papel de Φ_μν e a normalização que ela fixa) **não está derivada aqui**. Por isso o fator ½ desta errata vale **dado o termo cinético como o artigo o escreve**; se a dualidade, uma vez derivada, fixar outra normalização para o termo cinético, o fator do termo de curvatura a acompanha.

`[OPEN]` A orientação do sinal na passagem à métrica (errata de 19/09/2026) segue aberta.

## Estatuto

- **O fator ½:** `[DERIVED]` da coerência entre a equação de movimento e o termo cinético do próprio artigo.
- **A natureza do campo:** a leitura é `[ONTO]`; a conciliação formal é `[OPEN]`.
- **O gate:** nada aqui o move.

---

*Erratum beside, the second (EN).* In Article A, `sec:lagrangian`, the non-minimal term of ℒ_grav reads, after the erratum of 19/09/2026, −ξR|Ψ|² with ξ = 1/6. The article's own equation of motion, (□ − m² − ξR)Ψ = β_TGL K_∂ Ψ, carries ξR with coefficient 1, and the article's kinetic term is ℒ_field = −¼Φ_μνΦ^μν. With that kinetic term, δS/δΨ* = 0 gives ξR with coefficient 1 only if the curvature term enters the action with the factor ½. Current reading: ℒ_grav = R/(2κ²) − ½ξR|Ψ|², ξ = 1/6 conformal, not β. Open: the article calls Ψ a scalar boundary field and writes the kinetic term in the antisymmetric form of a field with an index; the author reads Ψ as dual, because conjugate `[ONTO]`; the mathematical form of that duality, and the normalisation it fixes, is not derived here, so the factor ½ holds given the kinetic term as the article writes it. Erratum signed in the author's own name.
