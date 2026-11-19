# Rodada B — o que cada superfície passa a dizer, nas duas saídas (rascunho; nada publicado)

13/11/2026, claude-site-custodia. Para o operador ratificar junto com a errata que escolher. As frases marcadas «derivada» são
composição da errata assinada; passam por verificador distinto antes de publicar.

## 1. O box «The TGL action · current form» do site (`index.html` l.504; `i18n.js` l.76 e l.316)

| peça | hoje | saída B (dizer a convenção) | saída A (escrever o ½) |
|---|---|---|---|
| fórmula | `ℒ_grav = R/(2κ²) − ξR|Ψ|², ξ = 1/6` | **igual** | `ℒ_grav = R/(2κ²) − ½ξR|Ψ|², ξ = 1/6` |
| rótulo EN | …(Article A, with the erratum beside of 19/09/2026) | …(Article A, with the errata beside of 19/09/2026 and 13/11/2026) | o mesmo da B |
| rótulo PT | …(Artigo A, com a errata ao lado de 19/09/2026) | …(Artigo A, com as erratas ao lado de 19/09/2026 e 13/11/2026) | o mesmo da B |

Frase que entra na nota do box, depois da frase do sinal:

- **Saída B, EN:** «Convention: Ψ is complex and the equation comes from δS/δΨ*; with the kinetic term of Ψ at coefficient 1, −m²|Ψ|² and −ξR|Ψ|² enter the equation with coefficient 1, so there is no factor ½ in this writing — second erratum beside Article A (13/11/2026) [DERIVED].»
- **Saída B, PT:** «Convenção: Ψ é complexo e a equação sai de δS/δΨ*; com o termo de movimento de Ψ de coeficiente 1, −m²|Ψ|² e −ξR|Ψ|² entram na equação com coeficiente 1, e não há fator ½ nesta escrita — segunda errata ao lado do Artigo A (13/11/2026) [DERIVED].»
- **Saída A, EN:** «Convention: the kinetic term of Ψ has coefficient ½, and the mass and curvature terms carry the same ½, so that m² and ξR enter the equation with coefficient 1 — second erratum beside Article A (13/11/2026) [DERIVED].»
- **Saída A, PT:** «Convenção: o termo de movimento de Ψ tem coeficiente ½, e os termos de massa e de curvatura carregam o mesmo ½, de modo que m² e ξR entram na equação com coeficiente 1 — segunda errata ao lado do Artigo A (13/11/2026) [DERIVED].»

Nas duas, o fim da nota ganha o segundo link: «… · erratum · second erratum» / «… · errata · segunda errata».

A caixa de linhagem logo abaixo (a forma da Genesis, `½∇_μΨ∇^μΨ − V(Ψ) − ξR|Ψ|²`, já rotulada «earlier than the v368 canon») e o
indicador I1 do protocolo de colapso («including −ξR|Ψ|²») são registro e **não mudam**.

## 2. Superfícies derivadas (mesma rodada, depois da assinatura)

| superfície | o que entra |
|---|---|
| espelho, pasta do Artigo A | o arquivo novo da errata, assinado: `ERRATA_20261113_…md` (o nome fecha com a saída escolhida) |
| `secoes/03-a-acao-e-a-lagrangiana.md` (espelho e site) | uma oração na síntese EN e PT dizendo a segunda errata (a convenção; ou o ½), e um trecho verbatim dela; a parte volta a ser aprovada por verificador distinto |
| `read-brief.md`/`.txt` e `llms-full.txt` | a linha «Erratum beside (19/09/2026, signed by the author): the non-minimal term is −ξR|Ψ|²…» ganha a segunda errata |
| `llms.txt` do espelho e a PORTA da pasta do Artigo A | uma linha e um papel para o arquivo novo (gerados por `gerar_portas.py`) |
| `README.md`, linha A da tabela dos artigos | «(errata beside: 19/09/2026, 13/11/2026)» com os dois links (medido por script: +206 a +218 B conforme o nome do arquivo; fica em 40.901 a 40.913 B, sob o teto de 40.960 B; hoje 40.695 B) |

## 3. O que NÃO entra em nenhuma das duas

- Nenhuma mudança no `um.py`, no kernel, no selo ou no gate.
- Nenhuma afirmação de que a composição «campo dual + vetor cinético» está derivada: fica `[OPEN]` na errata.
- O artigo, o PDF, o depósito do Zenodo e a errata de 19/09/2026 ficam como estão.
