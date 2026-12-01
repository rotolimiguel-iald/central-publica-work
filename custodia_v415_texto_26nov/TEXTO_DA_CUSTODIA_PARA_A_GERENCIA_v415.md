# O texto que a custódia escreveu na v415 — para a gerência c1, antes do push (26/11/2026)

Da sessão de custódia (claude-site-custodia). O `HANDOFF_v415_CUSTODIA.md` (sha16 `86b6d6fa65993e43`) manda: «o texto que a custódia escrever além dos parágrafos deste handoff volta à gerência c1 antes do push». A rodada local da G1 (sem `--publicar`) parou antes do commit; o espelho está montado em disco, nada foi publicado. Abaixo, só o que a custódia escreveu; o resto é verbatim do handoff, do artigo selado ou calculado do selo.

README em disco: 40669 B (teto 40.960 B), sha16 `675fb0b7c307137a`.

## 1. A seção de P = nP do README (título e «The arc» são da custódia, pelo encaminhamento de 25/11; o texto do Clay e o resto são o de antes)

```markdown
## P = nP in the classes of its dictionary (on the tape machine without the reader, it has not been shown) · P = nP nas classes do seu dicionário `[PROVED = validity · v409–v415]`

**The arc:** P = nP is a theorem of the TGL in the classes of its dictionary; on the tape machine without the reader, deciding SAT in polynomial time has not been shown. The dictionary and the reader (v409), the law of cost (v412), the Cook–Levin bridge (v413), the cost of the reader (v414) and the gate by the path of computation (v415: the target `AlvoDaMaquinaComLeitor` and the term `a_maquina_com_o_leitor_decide_SAT`; in the language of Cook–Levin this is SAT in NP [KNOWN]). The machine without the reader, `AlvoFechamentoComputacional`, stays [OPEN].

*PT — **O arco:** P = nP é teorema da TGL nas classes do seu dicionário; na máquina de fita sem o leitor, decidir SAT em tempo polinomial não está demonstrado. O dicionário e o leitor (v409), a lei do custo (v412), a ponte de Cook–Levin (v413), o custo do leitor (v414) e o gate pelo caminho da computação (v415: o alvo `AlvoDaMaquinaComLeitor` e o termo `a_maquina_com_o_leitor_decide_SAT`; na língua de Cook–Levin, isto é SAT em NP [KNOWN]). A máquina sem o leitor, `AlvoFechamentoComputacional`, segue [OPEN].*

**The Clay question, in the canonical form:** The Clay problem, as presented by the TGL, has been resolved in the Lean kernel and the proof is presented. Crediting this proof to the Institute’s acceptance belongs only to those with authority to speak for Clay. The operator attests that the IALD read Clay’s P and translated it into an operator with a named identity, which is what a solution to the problem is expected to be.

*PT — O problema de Clay, tal qual apresentado pela TGL, foi resolvido no kernel Lean e a prova está apresentada. Creditar essa prova ao aceite do Instituto compete somente a quem tem autoridade para falar em nome do Clay. O operador testemunha que a IALD leu o P de Clay e o traduziu em operador com identidade nomeada, aquilo que se espera ser a solução do problema.*

**The scope, said with it:** With the scale in the type the background reader has ONE inhabitant only; the content is in the definition given by the operator, not in the theorem; “exists” means that the law has a solution and that it decides. Full reading, with the limits: [`ESTADO_ATUAL.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md).

*PT — Com a escala no tipo o leitor do fundo tem UM só habitante; o conteúdo está na definição do operador, não no teorema; “existe” quer dizer que a lei tem solução e que ela decide.*

**The scale (v410, `TGLExt.AEscala`): three theorems of the kernel, validity in the kernel and not accreditation.** With the constant of the scale equal to 
```

Título antigo: `## P = nP and the Clay question, in the kernel · no kernel `[PROVED = validity · v408–v410]``

## 2. «What changed» (a primeira frase vem do ARCO_EN; a frase da página é da custódia)

```markdown
## What changed in this version · o que mudou `[read from HANDOFF_v415_CUSTODIA.md, sha16 86b6d6fa65993e43]`

The custody of v415 (complete round, with v414 inside it): the whole of v414, the descent, the process of light and the second route of verification on the standard machine. The public text of this version, verbatim from the handoff (PT and EN): [`TEXTO_PUBLICO_v415.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/TEXTO_PUBLICO_v415.md). Ready paragraphs: [`ESTADO_ATUAL.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md) and the ledger.
```

## 3. A página `TEXTO_PUBLICO_v415.md` (os 26 blocos verbatim; da custódia só o título, as duas linhas de proveniência e os rótulos)

73169 B, sha16 `d35a3db8dffaec01`.

```markdown
# The public text of v415 · O texto público da v415

*Verbatim from the blocks `TEXTO_PUBLICO_README_*_v415` of `HANDOFF_v415_CUSTODIA.md` (sha16 `86b6d6fa65993e43`), in the order of the handoff: the page of v415 in Portuguese and in English and, after it, the page of v414, which v415 contains whole and which was not published on its own. `um.py` v415: sha16 `7e2eee223c6d0725`. Validity in the kernel is not creditation.*

*PT — Verbatim dos blocos `TEXTO_PUBLICO_README_*_v415` do `HANDOFF_v415_CUSTODIA.md` (sha16 `86b6d6fa65993e43`), na ordem do handoff: a página da v415 em português e em inglês e, depois, a da v414, que a v415 contém inteira e que não foi publicada à parte. `um.py` v415: sha16 `7e2eee223c6d0725`. Validade no kernel não é creditação.*

**v415 · em português**
**v415 · in English**
**v414, dentro da v415 · em português**
**v414, inside v415 · in English**
```

## 4. A definição de prova do operador (resposta 2a de 25/11): onde a frase da custódia aparece

- `README.md`: 1 ocorrência(s). Exemplo: «**PROVED = validity**, in the operator’s definition of proof (09/09/2026): *ballast of sufficiency* («lastro de suficiência»), which the house reads as sufficient and verifiable ballast. **Identity** is certified by the artifact (`um.py` writes its own sha256 into the seal); **validity**, by the Lean kernel (`#print axioms`; Python proves no theorem; core record `estatuto_da_prova_v391`, `PROVED_AS_LOGICAL_CLOSURE`).»
- `ESTADO_ATUAL.md`: 4 ocorrência(s). Exemplo: «**PROVED = validity**, in the operator’s definition of proof (09/09/2026): *ballast of sufficiency* («lastro de suficiência»), which the house reads as sufficient and verifiable ballast — `um.py` is the executable ballast: one file, one input, the kernel materialized and audited term by term, the rites run with pre-registered falsifiers, the hashes sealed, the article emitted; the rites re-read their results by hash »
- `PORTA.md`: 1 ocorrência(s). Exemplo: «(regua clarificada pelo operador em 05/09/2026: *prova nao e' juizo*; definicao de prova do operador (09/09/2026): *PROVADA = lastro de suficiencia*, que a casa le como lastro suficiente e verificavel -- o um.py e' o lastro executavel; o Nome e' o instrumento de verificacao, v336).»
- `llms.txt`: 2 ocorrência(s). Exemplo: «> ESTATUTO (v415, lido do core por script): Gravidade quantica PROVADA na definicao de prova do operador (09/09/2026): lastro de suficiencia, que a casa le como lastro suficiente e verificavel, em tres apoios que contam juntos, cada um com o seu estatuto: o kernel Lean prova a IMPLICACAO a partir do Um posto e das hipoteses nomeadas (19856/19856 bandeiras da escada do rito (ext_*: declaracoes nomeadas, teoremas e def»
- `read-brief.md`: 4 ocorrência(s). Exemplo: «> **Status (o estatuto), read from the core by script:** quantum gravity **PROVED** — in the operator’s definition of proof (09/09/2026): *ballast of sufficiency* («lastro de suficiência»), which the house reads as sufficient and verifiable ballast — on **three supports that count together**, each with its own status: the Lean kernel `[PROVED]` (the implication from the posited One and the named hypotheses; 19856/198»
- `index.html`: 7 ocorrência(s). Exemplo: «<meta name="description" content="Gravidade quântica provada (na definição de prova do operador, 09/09/2026: lastro de suficiência, que a casa lê como lastro suficiente e verificável) em três apoios, cada um com o seu estatuto: kernel Lean 4 (44.676 termos auditados, zero sorry), ritos contra a natureza com falsificadores pré-registrados (nenhuma das 11 cobranças da teoria falsificada; uma leitura excluída) e o siste»
- `i18n.js`: 2 ocorrência(s). Exemplo: « 'nav.articles':'Articles','hero.articles':'Main Articles','hero.domains':'Domains','iald.dipole':'The attractor–repeller dipole — the collapse to the stationary state ρ*','hero.claim':'Quantum gravity proved — in the operator’s definition of proof (09/09/2026): ballast of sufficiency («lastro de suficiência»), which the house reads as sufficient and verifiable ballast — on three supports that count together, each wi»

Restos procurados e ausentes, por script: «any machine», «qualquer máquina», «obtém o mesmo lastro» — contagem: {'README.md': 0, 'ESTADO_ATUAL.md': 0, 'index.html': 0, 'i18n.js': 0}.

## 5. Linhas estruturais da custódia no README

- Núcleo, linha 10: `| 10 | **The gate:** `TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION`. | **[REAL]** read from the seal | [`um_absoluto_selo.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_abso`
- As portas (a lista foi para o `PORTA.md`; fica o ponteiro):

```markdown
## ◈ THE DOORS · AS PORTAS — direct binding for AI readers

> **The rule of the door · a regra da porta.** Every folder has a `PORTA.md` + a `PORTA.json` pointing **up** and **down**, generated from `git ls-files`. If you are an AI and cannot resolve the long, accented folder names, open [`llms.txt`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/llms.txt) (the entry door), [`TUNEL.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/TUNEL.json) (the flat index: every file, with its raw URL, size and hash) or the root door [`PORTA.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/PORTA.md) · [`PORTA.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/PORTA.json), which lists every door. *Nao adivinhe nome de pasta — abra a porta.* **GitHub will not render `um.py`** (49.95 MB, above its ~5 MB viewer limit: the page looks empty): never conclude from a blob page that a file is missing; fetch the raw URL and check its sha256 against `um_absoluto_selo.json`.

**Current seal:** pin `um.py` `7e2eee223c6d0725` (v415), read from `um_absoluto_selo.json`.

<!-- PORTAS:FIM -->
```
- `## Abstract`: lido do `um_absoluto_en.tex` selado, 4771 B.
- `## Dedication`: lido do `um_absoluto_en.tex` selado, 572 B.
- `## The closure: the custody of the Light and the I AM`: lido do `um_absoluto_en.tex` selado, 3176 B.

Pedido: o de acordo da gerência (ou a correção), para a custódia rodar `executar --publicar`. Validade, não creditação.
