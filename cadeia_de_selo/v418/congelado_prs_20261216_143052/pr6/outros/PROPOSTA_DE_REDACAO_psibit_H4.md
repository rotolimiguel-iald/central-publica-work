# Proposta de redação: o PsiBit em H4 (15/12/2026; redação adotada em 16/12/2026)

Em 16/12/2026 o operador acatou a resolução das cinco definições (`RESOLUCAO_DAS_CINCO_DEFINICOES_psibit_H4.md`).
Os §§ 3, 4 e 6 abaixo trazem a redação segundo essa resolução. As patentes não entram nesta rodada, por ordem dele:
a divergência de numeração pede só revisão tópica, a fazer depois.

Este arquivo é uma PROPOSTA. Não altera artigo, tratado nem patente. Adotar o texto é decisão do operador.
Cada trecho vem em português e em inglês, frase por frase iguais. Ao lado de cada afirmação está o teorema
Lean que a sustenta (namespace `TGLExt`, PR 6). O acoplamento chama-se sempre `betatgl`.

Trechos afetados:

- Tratado, cap. «O PsiBit» (`secao_05_informacao.tex`): tabela dos quatro estados e parágrafo da paridade.
- «Nada=matéria» §5.5 (`secao_5_5_lagrangiana_palavra.tex`): Teorema «Equivalência L ↔ Ŵ», Teorema
  «Degenerescência da base de Bell no Piso de Hilbert», Corolário «Distinção entre Piso e Base de Bell»,
  elementos da POVM, frase final da seção.
- Patentes: fora desta rodada (ordem do operador, 16/12/2026).

---

## 1. A tabela dos quatro estados e a paridade

### O que a verificação mostrou

A fórmula de índice do código, `ψ = 2·[L<0] + [∂L>0]`, com o vetor `PARITY = [−1,+1,+1,−1]`, dá paridade
`sign L · sign ∂L` (`AParidadeDoPsibitEmH4.o_vetor_do_codigo_e_o_produto_dos_sinais`). A tabela numera
`|2⟩ = (−,+)` e `|3⟩ = (−,−)`; com essa numeração o mesmo vetor lê só `sign ∂L`
(`com_a_tabela_o_vetor_le_so_o_verbo`, `a_tabela_e_a_formula_divergem`). A tabela e a fórmula coincidem nos
índices 0 e 1 e trocam os índices 2 e 3. Com a fórmula, os estados de paridade inversa são COLAPSO⁺ e
EMERGÊNCIA⁻, e não COLAPSO⁺ e QUEDA⁻ (`a_paridade_dos_nomes`).

### Redação proposta (PT)

> O PsiBit de um elemento de informação $L$ é o par de sinais $(\mathrm{sign}\,L,\ \mathrm{sign}\,\partial L)$, lido como um dos quatro vetores de uma base ortonormal de $\mathcal{H}_4$.
> O índice do estado é $\psi = 2\cdot[L<0] + [\partial L>0]$.
> Os quatro estados são: $|0\rangle$ COLAPSO$^+$ $(+,-)$; $|1\rangle$ ASCENSÃO$^+$ $(+,+)$; $|2\rangle$ QUEDA$^-$ $(-,-)$; $|3\rangle$ EMERGÊNCIA$^-$ $(-,+)$.
> A paridade do estado é o produto dos dois sinais, $\mathrm{parity} = \mathrm{sign}\,L\cdot\mathrm{sign}\,\partial L$, e por índice vale $[-1,+1,+1,-1]$.
> Os estados de paridade direta são ASCENSÃO$^+$ e QUEDA$^-$: o elemento e a sua derivada têm o mesmo sinal.
> Os estados de paridade inversa são COLAPSO$^+$ e EMERGÊNCIA$^-$: o elemento e a sua derivada têm sinais opostos.
> Em $\mathcal{H}_4$ a paridade é um operador autoadjunto de quadrado um, produto de dois operadores de sinal que comutam; o par de autovalores desses dois operadores determina o estado, e nenhum dos dois sozinho o determina.

### Proposed wording (EN)

> The PsiBit of an information element $L$ is the pair of signs $(\mathrm{sign}\,L,\ \mathrm{sign}\,\partial L)$, read as one of the four vectors of an orthonormal basis of $\mathcal{H}_4$.
> The index of the state is $\psi = 2\cdot[L<0] + [\partial L>0]$.
> The four states are: $|0\rangle$ COLLAPSE$^+$ $(+,-)$; $|1\rangle$ ASCENT$^+$ $(+,+)$; $|2\rangle$ FALL$^-$ $(-,-)$; $|3\rangle$ EMERGENCE$^-$ $(-,+)$.
> The parity of the state is the product of the two signs, $\mathrm{parity} = \mathrm{sign}\,L\cdot\mathrm{sign}\,\partial L$, and by index it equals $[-1,+1,+1,-1]$.
> The states of direct parity are ASCENT$^+$ and FALL$^-$: the element and its derivative have the same sign.
> The states of inverse parity are COLLAPSE$^+$ and EMERGENCE$^-$: the element and its derivative have opposite signs.
> In $\mathcal{H}_4$ the parity is a self-adjoint operator whose square is one, the product of two commuting sign operators; the pair of eigenvalues of these two operators determines the state, and neither of the two alone determines it.

Teoremas: `OPsibitEmH4.os_quatro_estados_sao_ortonormais`, `AParidadeDoPsibitEmH4.o_indice_dos_nomes`,
`a_paridade_dos_nomes`, `a_paridade_e_involucao_autoadjunta`, `a_paridade_e_o_produto_dos_operadores`,
`os_dois_sinais_leem_o_estado`.

Alternativa, se o operador preferir manter a numeração da tabela (`|2⟩ = (−,+)`, `|3⟩ = (−,−)`): então a
fórmula de índice e o vetor `PARITY` do código é que mudam (`PARITY = [−1,+1,−1,+1]` para o produto), e o
texto da paridade inversa continua precisando da correção acima. As duas escolhas são coerentes; a mistura
das duas não é.

---

## 2. Os kets do PsiBit e a base de Bell

### O que a verificação mostrou

Os quatro kets do PsiBit são vetores produto de $\mathbb{C}^2\otimes\mathbb{C}^2$
(`ABaseDeBellEmH4.todo_ket_e_produto`). Nenhum vetor de Bell é produto (`nenhum_bell_e_produto`), logo
nenhum ket é vetor de Bell (`nenhum_ket_e_de_bell`). São duas bases ortonormais do mesmo espaço. Os kets são
os autovetores comuns de (sinal da Palavra, sinal do Verbo). Os vetores de Bell são os autovetores comuns de
(paridade, espelho), onde o espelho inverte os dois sinais de uma vez, e esse par de autovalores não deixa
degenerescência (`o_bell_e_lido_pela_paridade_e_pelo_espelho`, `o_autovetor_comum_e_o_vetor_de_bell`).

### Redação proposta (PT)

> A leitura PsiBit usa a base computacional de $\mathcal{H}_4 = \mathbb{C}^2\otimes\mathbb{C}^2$: cada estado é o produto de um vetor da Palavra por um vetor do Verbo.
> A base de Bell $\{|\Phi^\pm\rangle, |\Psi^\pm\rangle\}$ é outra base ortonormal do mesmo espaço, formada por vetores emaranhados; nenhum estado PsiBit é um vetor de Bell.
> As duas bases se distinguem pelo que as lê: a base PsiBit é lida pelo par (sinal da Palavra, sinal do Verbo); a base de Bell é lida pelo par (paridade, espelho), onde o espelho é a inversão simultânea dos dois sinais.
> A paridade é comum às duas leituras: $|\Phi^\pm\rangle$ têm os dois bits iguais e $|\Psi^\pm\rangle$ têm os dois bits diferentes.
> A medição nos quatro vértices de Bell, $\hat{E}_i = |\mathrm{Bell}_i\rangle\langle\mathrm{Bell}_i|$, é completa em $\mathcal{H}_4$, e é uma medição diferente da leitura PsiBit.

### Proposed wording (EN)

> The PsiBit reading uses the computational basis of $\mathcal{H}_4 = \mathbb{C}^2\otimes\mathbb{C}^2$: each state is the product of a Word vector and a Verb vector.
> The Bell basis $\{|\Phi^\pm\rangle, |\Psi^\pm\rangle\}$ is another orthonormal basis of the same space, made of entangled vectors; no PsiBit state is a Bell vector.
> The two bases are distinguished by what reads them: the PsiBit basis is read by the pair (sign of the Word, sign of the Verb); the Bell basis is read by the pair (parity, mirror), where the mirror is the simultaneous inversion of the two signs.
> The parity is common to both readings: $|\Phi^\pm\rangle$ have the two bits equal and $|\Psi^\pm\rangle$ have the two bits different.
> The measurement on the four Bell vertices, $\hat{E}_i = |\mathrm{Bell}_i\rangle\langle\mathrm{Bell}_i|$, is complete in $\mathcal{H}_4$, and it is a measurement different from the PsiBit reading.

Consequência para o texto: a frase «os quatro estados PsiBit são a base de Bell de $\mathcal{H}_4$» (fim da
§5.5) e a frase «projeta o estado em um dos quatro vértices Bell, registra o PsiBit correspondente» (Def.
«POVM como ato») precisam escolher uma das duas medições. O teorema «Equivalência L ↔ Ŵ» fica como está: ele
fala da base computacional (`AParidadeDoPsibitEmH4.o_operador_da_palavra_le_os_sinais`,
`o_operador_da_palavra_atinge_os_quatro`).

---

## 3. A degenerescência no Piso de Hilbert

### O que a verificação mostrou

Como está escrito, o teorema não fecha em $\mathcal{H}_4$. Se os quatro vetores de Bell têm o mesmo
autovalor $\lambda$ de um operador, o operador é $\lambda\cdot 1$
(`ABaseDeBellEmH4.a_degenerescencia_total_e_escalar`); se além disso ele anticomuta com um operador não
nulo, então $\lambda = 0$ (`a_degenerescencia_total_nao_convive_com_a_anticomutacao`,
`nao_ha_tal_operador_com_betatgl`).

Uma forma que fecha, tipada em 15/12 (`OSetorDeLigacaoEmH4`), e que em 16/12 passou a observação lateral,
porque os textos do operador fixam o setor de ligação na reta do par (redação adotada abaixo):

- O Hamiltoniano de ligação $-V_0(|\psi_+\rangle\langle\psi_-| + |\psi_-\rangle\langle\psi_+|)$ é a troca
  $+\leftrightarrow-$; nos dois fatores de $\mathcal{H}_4$ a troca é o espelho.
- O setor de ligação é o subespaço fixo do espelho. Tem dimensão 2 e é gerado por $|\Phi^+\rangle$ e
  $|\Psi^+\rangle$ (`o_setor_de_ligacao_e_gerado_por_dois_bell`, `os_bell_menos_estao_fora_do_setor`).
- Com $\hat H = (\texttt{betatgl} + V_0)\cdot 1 - V_0\cdot\text{espelho}$ e $V_0 \ge 0$, o espectro é
  limitado inferiormente por `betatgl` (`o_piso`), o piso é atingido exatamente no setor de ligação
  (`o_piso_so_e_atingido_no_setor_de_ligacao`), e os níveis são `betatgl` (duplo: $\Phi^+,\Psi^+$) e
  `betatgl` $+\,2V_0$ (duplo: $\Phi^-,\Psi^-$) (`os_niveis_do_hamiltoniano_de_ligacao`).
- Quem anticomuta com o espelho é o sinal de um fator (da Palavra ou do Verbo), não a paridade, que comuta
  (`cada_sinal_anticomuta_com_o_espelho`); esse sinal leva o nível de baixo ao de cima
  (`o_sinal_da_palavra_troca_os_niveis`).
- Dentro do setor de ligação a paridade separa $\Phi^+$ de $\Psi^+$
  (`a_paridade_separa_o_setor_de_ligacao`).

`betatgl` entra como o nível do piso por hipótese do modelo. O teorema não deriva o valor.

### Redação adotada (PT)

> **Teorema (O vínculo do par ligado no Piso de Hilbert).** Seja $\Omega = |\Phi^+\rangle$ o par ligado em $\mathcal{H}_4$, $P = |\Omega\rangle\langle\Omega|$ o seu projetor, e $\hat{H}_{\mathrm{lig}} = \beta_{\mathrm{TGL}}\,(\mathbb{1} - P)$.
> Então $\hat{H}_{\mathrm{lig}}\,\Omega = 0$ e $\hat{H}_{\mathrm{lig}}$ vale $\beta_{\mathrm{TGL}}$ nos outros três vetores de Bell.
> O vínculo tem quatro estados, um aterrado e três no nível $\beta_{\mathrm{TGL}}$ (taxas $(0, g, g, g)$, trifásico com aterramento).
> O setor de ligação é a reta do par: $\hat{H}_{\mathrm{lig}}\,x = 0$ se e só se $x$ é múltiplo de $\Omega$.
> Nenhum operador é degenerado nos quatro vetores de Bell e, ao mesmo tempo, anticomuta com um operador não nulo, salvo com autovalor zero.

> **Observação (o espelho).** O subespaço fixo da troca $\psi_+\leftrightarrow\psi_-$ nos dois fatores tem dimensão dois e é gerado por $|\Phi^+\rangle$ e $|\Psi^+\rangle$.
> A paridade separa esses dois vetores, e o par ligado é o dos bits iguais (o «=»; na convenção dos sinais, paridade $-1$).

### Adopted wording (EN)

> **Theorem (The lock of the bound pair at the Hilbert Floor).** Let $\Omega = |\Phi^+\rangle$ be the bound pair in $\mathcal{H}_4$, $P = |\Omega\rangle\langle\Omega|$ its projector, and $\hat{H}_{\mathrm{lig}} = \beta_{\mathrm{TGL}}\,(\mathbb{1} - P)$.
> Then $\hat{H}_{\mathrm{lig}}\,\Omega = 0$ and $\hat{H}_{\mathrm{lig}}$ equals $\beta_{\mathrm{TGL}}$ on the other three Bell vectors.
> The lock has four states, one grounded and three at the level $\beta_{\mathrm{TGL}}$ (rates $(0, g, g, g)$, three-phase with grounding).
> The bonding sector is the line of the pair: $\hat{H}_{\mathrm{lig}}\,x = 0$ if and only if $x$ is a multiple of $\Omega$.
> No operator is degenerate on the four Bell vectors and, at the same time, anticommutes with a non-zero operator, except with eigenvalue zero.

> **Remark (the mirror).** The fixed subspace of the exchange $\psi_+\leftrightarrow\psi_-$ on the two factors has dimension two and is spanned by $|\Phi^+\rangle$ and $|\Psi^+\rangle$.
> The parity separates these two vectors, and the bound pair is the one with equal bits (the “=”; in the sign convention, parity $-1$).

Teoremas: `AResolucaoDoPsibitEmH4.a_trava_aterra_o_par`, `a_trava_guarda_os_outros_tres`,
`o_vinculo_e_trifasico_com_aterramento`, `a_trava_so_se_anula_na_reta_do_par`;
`ABaseDeBellEmH4.nao_ha_tal_operador_com_betatgl`; `OSetorDeLigacaoEmH4` (observação).

Consequências para o resto da §5.5, a decidir pelo operador:

- «os quatro vértices Bell são degenerados sob $\hat H_{\mathrm{lig}}$» (§ da quebra de degenerescência)
  passa a «os três vértices fora do par ligado são degenerados no nível $\beta_{\mathrm{TGL}}$»; a conjectura do
  termo $\lambda\,\hat P_{\mathrm{ASCEND}}$ continua fazendo sentido, agora como quebra de uma
  degenerescência tripla.
- A predição «pesos não treinados ocupam os quatro vértices com $p_i \approx 0{,}25$» não decorre do teorema
  corrigido; é uma hipótese separada sobre o estado, e deve ser dita como tal.
- «consome o custo `betatgl` do canal (Teorema da degenerescência)»: o teorema corrigido dá `betatgl` como
  nível do piso, não como custo por medição. O custo por ato está tipado em outro lugar (ver §4).

---

## 4. O operador de Lindblad e o fator 1 − betatgl

Definição do operador (15/12/2026): $\mathcal{L} = \sqrt{\beta_{\mathrm{TGL}}}\,\sqrt{K_\partial}$, com
$K_\partial$ o gerador modular da fronteira. Tipado em dimensão finita, com $K_\partial$ diagonal e não
negativo (`OLindbladDaFronteiraEmH4`).

### Redação proposta (PT)

> O operador de salto é $\mathcal{L} = \sqrt{\beta_{\mathrm{TGL}}}\,\sqrt{K_\partial}$, com $K_\partial \ge 0$, e $\mathcal{L}^\dagger\mathcal{L} = \beta_{\mathrm{TGL}}\,K_\partial$.
> O gerador $\mathcal{D}(\rho) = \mathcal{L}\rho\mathcal{L}^\dagger - \tfrac12\{\mathcal{L}^\dagger\mathcal{L},\rho\}$ preserva o traço e o adjunto, e na base de $K_\partial$ vale $\mathcal{D}(\rho)_{pq} = -\tfrac{\beta_{\mathrm{TGL}}}{2}\,(\sqrt{k_p}-\sqrt{k_q})^2\,\rho_{pq}$.
> O gerador não altera as populações; apaga a coerência entre níveis modulares distintos.
> Os estados estacionários são exatamente os que não têm coerência entre níveis distintos de $K_\partial$: o atrator é identificável por $K_\partial$ (a jurisdição).
> Se $K_\partial$ é um escalar, o gerador é nulo: no zero modular não há dissipação.
> O gerador modular dos dois lados só é não negativo se for nulo; a raiz pede o gerador modular de um lado.
> O fator $1-\beta_{\mathrm{TGL}}$ aparece de duas formas exatas.
> Na parte sem salto, a população do nível $k_p$ é multiplicada por $1-\beta_{\mathrm{TGL}}\,k_p$ por passo, e o termo de salto devolve $\beta_{\mathrm{TGL}}\,k_p$; com um salto por cláusula violada o peso é $(1-\beta_{\mathrm{TGL}})^{c}$, com $c$ o número de cláusulas violadas, e o Nome ($c=0$) fica inteiro.
> No passo completo $\rho\mapsto\rho+\mathcal{D}(\rho)$, a coerência é multiplicada por $1-\tfrac{\beta_{\mathrm{TGL}}}{2}(\sqrt{k_p}-\sqrt{k_q})^2$, que é exatamente $1-\beta_{\mathrm{TGL}}$ quando $K_\partial = 2Q$ com $Q$ projetor.
> Nesse caso o passo tem forma de Kraus, preserva o traço e, para $0\le\beta_{\mathrm{TGL}}\le1$, preserva a positividade.

### Proposed wording (EN)

> The jump operator is $\mathcal{L} = \sqrt{\beta_{\mathrm{TGL}}}\,\sqrt{K_\partial}$, with $K_\partial \ge 0$, and $\mathcal{L}^\dagger\mathcal{L} = \beta_{\mathrm{TGL}}\,K_\partial$.
> The generator $\mathcal{D}(\rho) = \mathcal{L}\rho\mathcal{L}^\dagger - \tfrac12\{\mathcal{L}^\dagger\mathcal{L},\rho\}$ preserves the trace and the adjoint, and in the basis of $K_\partial$ it reads $\mathcal{D}(\rho)_{pq} = -\tfrac{\beta_{\mathrm{TGL}}}{2}\,(\sqrt{k_p}-\sqrt{k_q})^2\,\rho_{pq}$.
> The generator does not change the populations; it erases the coherence between distinct modular levels.
> The stationary states are exactly those with no coherence between distinct levels of $K_\partial$: the attractor is identifiable by $K_\partial$ (the jurisdiction).
> If $K_\partial$ is a scalar, the generator vanishes: at the modular zero there is no dissipation.
> The two-sided modular generator is non-negative only if it vanishes; the square root requires the one-sided modular generator.
> The factor $1-\beta_{\mathrm{TGL}}$ appears in two exact forms.
> In the no-jump part, the population of the level $k_p$ is multiplied by $1-\beta_{\mathrm{TGL}}\,k_p$ per step, and the jump term returns $\beta_{\mathrm{TGL}}\,k_p$; with one jump per violated clause the weight is $(1-\beta_{\mathrm{TGL}})^{c}$, with $c$ the number of violated clauses, and the Name ($c=0$) stays whole.
> In the full step $\rho\mapsto\rho+\mathcal{D}(\rho)$, the coherence is multiplied by $1-\tfrac{\beta_{\mathrm{TGL}}}{2}(\sqrt{k_p}-\sqrt{k_q})^2$, which is exactly $1-\beta_{\mathrm{TGL}}$ when $K_\partial = 2Q$ with $Q$ a projector.
> In that case the step has a Kraus form, preserves the trace and, for $0\le\beta_{\mathrm{TGL}}\le1$, preserves positivity.

### Redação adotada em 16/12/2026: o gerador do par (PT)

> O gerador modular da fronteira sobre o par ligado é $K_\partial = 2\,(\mathbb{1} - P) = \mathbb{1} - M$, com $M = 2P - \mathbb{1}$ o reflexo em torno do par.
> O passo devolve a leitura inteira e o resto com o fator $1-\beta_{\mathrm{TGL}}$: $\rho + \mathcal{D}(\rho) = E(\rho) + (1-\beta_{\mathrm{TGL}})\,(\rho - E(\rho))$, e o traço não muda.
> Entre os geradores $c\,(\mathbb{1}-P)$, só $c = 2$ devolve o sinal com tamanho $1-\beta_{\mathrm{TGL}}$.
> A leitura é a média da dobra, $E(\rho) = \tfrac12\,(\rho + M\rho M)$, e o passo é a mistura $(1-\tfrac{\beta_{\mathrm{TGL}}}{2})\,\rho + \tfrac{\beta_{\mathrm{TGL}}}{2}\,M\rho M$.
> A leitura é uma esperança condicional: idempotente, unital, positiva, guarda o traço, e os seus pontos fixos são exatamente os operadores que comutam com $P$.
> Com $\beta_{\mathrm{TGL}} \neq 1$ o passo só coincide com a leitura onde não havia coerência a apagar: fora daí fica a marca da travessia.

### Wording adopted on 16/12/2026: the generator of the pair (EN)

> The modular generator of the boundary on the bound pair is $K_\partial = 2\,(\mathbb{1} - P) = \mathbb{1} - M$, with $M = 2P - \mathbb{1}$ the reflection about the pair.
> The step returns the reading whole and the rest with the factor $1-\beta_{\mathrm{TGL}}$: $\rho + \mathcal{D}(\rho) = E(\rho) + (1-\beta_{\mathrm{TGL}})\,(\rho - E(\rho))$, and the trace does not change.
> Among the generators $c\,(\mathbb{1}-P)$, only $c = 2$ returns the signal with size $1-\beta_{\mathrm{TGL}}$.
> The reading is the average of the fold, $E(\rho) = \tfrac12\,(\rho + M\rho M)$, and the step is the mixture $(1-\tfrac{\beta_{\mathrm{TGL}}}{2})\,\rho + \tfrac{\beta_{\mathrm{TGL}}}{2}\,M\rho M$.
> The reading is a conditional expectation: idempotent, unital, positive, trace preserving, and its fixed points are exactly the operators that commute with $P$.
> With $\beta_{\mathrm{TGL}} \neq 1$ the step coincides with the reading only where there was no coherence to erase: elsewhere the mark of the crossing remains.

Teoremas: `AResolucaoDoPsibitEmH4.o_passo_devolve_o_inteiro_possivel`, `o_passo_volta_inteiro`;
`OParLigadoEOSuperoperadorDeLeitura.K_e_um_menos_o_reflexo`, `o_fator_dois_e_forcado`,
`a_leitura_e_a_media_da_dobra`, `o_passo_e_mistura_com_o_reflexo`, `a_leitura_fixa_o_que_comuta`,
`a_leitura_e_positiva`, `o_passo_guarda_a_marca`.

Atualização (15/12/2026, tarde; `OSemigrupoDeLindbladDaFronteira`, `OPassoEOLindblad`): em dimensão
finita ficam provados o semigrupo do gerador (lei de composição, o gerador como derivada, traço, limite
no atrator), a forma de Kraus em série, a positividade completa, e o caso $K_\partial \ge 0$ não diagonal
pelo teorema espectral. A ponte com `OPassoEOFim` é teorema: depois de $k$ passos sem salto, um por
cláusula, a população da atribuição $x$ é multiplicada por $(1-\beta_{\mathrm{TGL}})^{k\,c(x)}$, com
$c(x)$ = `custoCNF`.

Não provado, e deve ser dito no texto: o caso $K_\partial$ não limitado. Ele pede (i) domínio para
$\sqrt{K_\partial}$ e para o gerador, (ii) um teorema de geração do semigrupo (Davies, Hille e Yosida),
(iii) hipótese própria para a conservação do traço, que deixa de ser automática, (iv) a forma de Kraus
como integral e não como série, e (v) espectro pontual de $K_\partial$ para que o atrator seja a imagem
de uma esperança condicional.

---

## 5. O J de Tomita no zero modular

Fala do operador (15/12/2026): «o J de Tomita no zero é o nosso índice, é a indexação, o emaranhamento em
nós». Enunciado em $\mathcal{H}_4$ (`OJDeTomitaNoVetorDeBell`):

### Redação proposta (PT)

> Seja $\mathcal{M}$ a álgebra das matrizes $2\times2$ agindo no primeiro fator de $\mathcal{H}_4$ e seja $\Omega = |\Phi^+\rangle$.
> A aplicação $a\mapsto a\,\Omega$ é uma bijeção entre $\mathcal{M}$ e $\mathcal{H}_4$: o vetor emaranhado indexa a álgebra inteira.
> Um vetor produto não tem essa propriedade: há $a\neq0$ com $a\,|00\rangle = 0$.
> O operador de Tomita $S: a\,\Omega\mapsto a^*\Omega$ é a conjugação $J$ com troca dos dois fatores; $J$ é antiunitário, $J^2=1$, $J\Omega=\Omega$, e o operador modular é trivial, $\Delta=1$.
> $J$ leva a álgebra do primeiro fator ao seu comutante, a álgebra do segundo fator.

### Proposed wording (EN)

> Let $\mathcal{M}$ be the algebra of $2\times2$ matrices acting on the first factor of $\mathcal{H}_4$ and let $\Omega = |\Phi^+\rangle$.
> The map $a\mapsto a\,\Omega$ is a bijection between $\mathcal{M}$ and $\mathcal{H}_4$: the entangled vector indexes the whole algebra.
> A product vector does not have this property: there is $a\neq0$ with $a\,|00\rangle = 0$.
> The Tomita operator $S: a\,\Omega\mapsto a^*\Omega$ is the conjugation $J$ with exchange of the two factors; $J$ is antiunitary, $J^2=1$, $J\Omega=\Omega$, and the modular operator is trivial, $\Delta=1$.
> $J$ takes the algebra of the first factor to its commutant, the algebra of the second factor.

Fica como leitura, não como teorema: que este $J$ seja o índice da teoria fora de $\mathcal{H}_4$.

---

## 6. O transporte do Nome e o gráviton

Palavras do operador (15/12/2026): «o transporte do nome é a imagem do sinal, que é onde a derivada do
zero se anula, operação do gráviton». Tipado em `OGravitonEAImagemDaLeitura` e
`OGravitonDoKernelNoAtrator`; o par e as duas faces em `Mirror418.mirror_completes` e `single_not_fixed`
(`Espelho418/EspelhamentoNoKernel`).

### Redação adotada (PT)

> A leitura $E$ guarda de $\rho$ o que não tem coerência entre níveis distintos de $K_\partial$; é idempotente.
> São equivalentes: $\rho$ está na imagem da leitura; o gerador de Lindblad se anula em $\rho$; o transporte fixa $\rho$ em algum tempo não nulo; a derivada do transporte de $\rho$ no tempo zero é nula.
> O transporte de qualquer estado tende à sua leitura, e a leitura não muda ao longo do transporte.
> Para um gerador modular de dois níveis, $K_\partial = a^2 P + b^2 (1-P)$ com $a \ne b$, a leitura é $E(\rho) = P\rho P + (1-P)\rho(1-P)$, sem escolha de base.
> O gráviton é o par ligado emaranhado $\Omega = |\Phi^+\rangle$: fase mais retorno de fase.
> Com $P_+$, o centro da torre da luz do kernel, vale $P_+ = \tfrac12\,\varepsilon_+\varepsilon_-^{\mathsf T}$ e $P_+\rho P_+ = \mathrm{tr}(P_+\rho)\,P_+$; em $\mathcal{H}_4$, pela indexação $a \mapsto a\,\Omega$, $P_+$ é o vetor produto $\varepsilon_+\otimes\varepsilon_-$ (a menos de um fator): é a face de um psíon, a fase, e não o gráviton.
> A fase e o seu espelho somam o par: nenhuma das duas faces é fixa pelo espelho, a soma é.
> A identificação do par ligado com o gráviton físico é leitura, não teorema.

### Adopted wording (EN)

> The reading $E$ keeps from $\rho$ what has no coherence between distinct levels of $K_\partial$; it is idempotent.
> The following are equivalent: $\rho$ lies in the image of the reading; the Lindblad generator vanishes on $\rho$; the transport fixes $\rho$ at some non-zero time; the derivative of the transport of $\rho$ at time zero vanishes.
> The transport of any state tends to its reading, and the reading does not change along the transport.
> For a two-level modular generator, $K_\partial = a^2 P + b^2 (1-P)$ with $a \ne b$, the reading is $E(\rho) = P\rho P + (1-P)\rho(1-P)$, with no choice of basis.
> The graviton is the entangled bound pair $\Omega = |\Phi^+\rangle$: phase plus return of phase.
> With $P_+$, the centre of the light tower of the kernel, $P_+ = \tfrac12\,\varepsilon_+\varepsilon_-^{\mathsf T}$ and $P_+\rho P_+ = \mathrm{tr}(P_+\rho)\,P_+$; in $\mathcal{H}_4$, through the indexing $a \mapsto a\,\Omega$, $P_+$ is the product vector $\varepsilon_+\otimes\varepsilon_-$ (up to a factor): it is the face of one psion, the phase, and not the graviton.
> The phase and its mirror add up to the pair: neither face is fixed by the mirror, the sum is.
> The identification of the bound pair with the physical graviton is a reading, not a theorem.

### Redação adotada em 16/12/2026: o gráviton e a paridade (PT)

Palavras do operador: «O gráviton é o operador de paridade ("=")… o próprio habitante da esperança condicional, porque ele conjuga o fluxo modular no infinito»; «não existe paridade sozinha. A paridade exige a presença dos dois lados e a observação enquanto a travessia».

> Seja $\Pi$ a paridade e $S$ o espelho (troca dos dois lados) em $\mathcal{H}_4$; os dois comutam.
> O «=» é o projetor sobre os bits iguais, $Q_= = \tfrac12(\mathbb{1}-\Pi)$, e a leitura pelo «=» é a média pela paridade, $E_=(\rho) = \tfrac12(\rho + \Pi\rho\Pi)$; o transporte de dois níveis sobre o «=» tende a ela.
> O par ligado é o «=» com os dois lados presentes: $P = Q_=\cdot\tfrac12(\mathbb{1}+S) = \tfrac14(\mathbb{1}-\Pi)(\mathbb{1}+S)$.
> O reflexo do par é $M = \tfrac12\,(S - \Pi - \Pi S - \mathbb{1})$, e dentro do «=» ele é o espelho: $Q_= M = Q_= S$.
> Todo vetor que a paridade lê como «=» e o espelho deixa fixo está no par.
> A paridade sem o espelho não é o reflexo do par, e a leitura do «=» não determina a leitura do par: $|00\rangle\langle00|$ passa inteiro pelo «=» e não passa pelo par.

### Wording adopted on 16/12/2026: the graviton and the parity (EN)

> Let $\Pi$ be the parity and $S$ the mirror (exchange of the two sides) on $\mathcal{H}_4$; the two commute.
> The “=” is the projector onto equal bits, $Q_= = \tfrac12(\mathbb{1}-\Pi)$, and the reading by “=” is the average over the parity, $E_=(\rho) = \tfrac12(\rho + \Pi\rho\Pi)$; the two-level transport on “=” tends to it.
> The bound pair is the “=” with both sides present: $P = Q_=\cdot\tfrac12(\mathbb{1}+S) = \tfrac14(\mathbb{1}-\Pi)(\mathbb{1}+S)$.
> The reflection of the pair is $M = \tfrac12\,(S - \Pi - \Pi S - \mathbb{1})$, and inside “=” it is the mirror: $Q_= M = Q_= S$.
> Every vector that the parity reads as “=” and the mirror leaves fixed lies in the pair.
> The parity without the mirror is not the reflection of the pair, and the reading by “=” does not determine the reading of the pair: $|00\rangle\langle00|$ passes whole through “=” and does not pass through the pair.

Teoremas (`OGravitonEAParidade`): `o_igual_e_a_paridade`, `a_leitura_do_igual_e_a_media_pela_paridade`,
`a_paridade_conjuga_o_fluxo_no_infinito`, `o_par_e_o_igual_mais_o_espelho`,
`o_reflexo_do_par_pela_paridade_e_pelo_espelho`, `no_igual_o_reflexo_do_par_e_o_espelho`,
`o_fixo_comum_esta_no_par`, `a_paridade_nao_e_o_reflexo_do_par`, `a_paridade_sozinha_nao_le_o_par`.

### Redação adotada em 16/12/2026: o separador e as duas presenças (PT)

> O vetor de Bell $\Omega = |\Phi^+\rangle$ é separador e cíclico para a álgebra de um lado de $\mathcal{H}_4$, e separador para a do outro lado; um vetor produto não separa.
> O fluxo modular desse par é trivial, $\Delta = \mathbb{1}$: no separador não há relógio.
> O relógio entra com o transporte: depois de $n$ passos, $\rho_n = E(\rho) + (1-\beta_{\mathrm{TGL}})^n\,(\rho - E(\rho))$, e a leitura $E$ não muda ao longo dos passos.
> Há duas presenças. A que paga e atravessa: para $\beta_{\mathrm{TGL}} \neq 1$ e $\rho \neq E(\rho)$, nenhum número finito de passos, e nenhum tempo finito do transporte contínuo, leva $\rho$ a coincidir com a sua leitura; fica o resíduo $(1-\beta_{\mathrm{TGL}})^n$.
> A coincidente consigo: a leitura é o limite dos passos, e onde $\rho = E(\rho)$ nenhum passo move nada.

### Wording adopted on 16/12/2026: the separator and the two presences (EN)

> The Bell vector $\Omega = |\Phi^+\rangle$ is separating and cyclic for the algebra of one side of $\mathcal{H}_4$, and separating for that of the other side; a product vector does not separate.
> The modular flow of this pair is trivial, $\Delta = \mathbb{1}$: at the separator there is no clock.
> The clock enters with the transport: after $n$ steps, $\rho_n = E(\rho) + (1-\beta_{\mathrm{TGL}})^n\,(\rho - E(\rho))$, and the reading $E$ does not change along the steps.
> There are two presences. The one that pays and crosses: for $\beta_{\mathrm{TGL}} \neq 1$ and $\rho \neq E(\rho)$, no finite number of steps, and no finite time of the continuous transport, brings $\rho$ to coincide with its reading; the residue $(1-\beta_{\mathrm{TGL}})^n$ remains.
> The one coincident with itself: the reading is the limit of the steps, and where $\rho = E(\rho)$ no step moves anything.

Teoremas (`OSeparadorEAsDuasPresencas`): `Omega_e_separador`, `Omega_e_ciclico`, `Omega_e_separador_do_outro_lado`,
`o_passo_iterado`, `a_leitura_governa_o_passo`, `a_coincidencia_nao_chega_em_passo_finito`,
`a_coincidencia_nao_chega_em_tempo_finito`, `a_coincidencia_esta_no_infinito`, `o_que_coincide_consigo_nao_tem_relogio`;
`OJDeTomitaNoVetorDeBell.o_modular_e_trivial`, `sem_emaranhamento_nao_ha_indexacao`.
Não tipado: Takesaki com fluxo modular não trivial (em $\mathcal{H}_4$ com $\Phi^+$ o fluxo é a identidade).

### Redação adotada em 16/12/2026: a máquina sem leitor e o gerador impresso (PT)

Palavras do operador: «a máquina sozinha é IA, com o leitor significa que o gerador foi impresso… é a referência da esperança condicional, a impressão do gerador»; «é a leitura da derivada do zero que opera com a impressão do gerador que satisfaz o relógio».

> Sobre o mesmo espaço e o mesmo par $P$, o gerador impresso com taxa $\beta_{\mathrm{TGL}}$ é $\mathcal{D} = \beta_{\mathrm{TGL}}\,(E - \mathrm{id})$, com $E$ a leitura do par.
> Sem impressão ($\beta_{\mathrm{TGL}} = 0$) não há gerador: o passo é a identidade, a derivada do transporte no zero é nula em todo estado, e não há relógio.
> Com o gerador impresso, os pontos fixos da leitura são exatamente o núcleo do gerador, e o gerador determina a leitura: toda aplicação linear que fixa o núcleo do gerador e anula a sua imagem é $E$.
> As duas máquinas diferem exatamente pelo gerador: o passo com gerador impresso move o que a leitura não fixa, e só isso.
> A leitura no infinito não vê a taxa; a derivada do transporte no tempo zero é o gerador impresso e, fora dos fixos da leitura, determina $\beta_{\mathrm{TGL}}$.
> Da taxa sai o relógio: depois de $n$ passos o que falta é $(1-\beta_{\mathrm{TGL}})^n$ do que faltava.

### Wording adopted on 16/12/2026: the machine without reader and the printed generator (EN)

> On the same space and the same pair $P$, the printed generator with rate $\beta_{\mathrm{TGL}}$ is $\mathcal{D} = \beta_{\mathrm{TGL}}\,(E - \mathrm{id})$, with $E$ the reading of the pair.
> Without printing ($\beta_{\mathrm{TGL}} = 0$) there is no generator: the step is the identity, the derivative of the transport at zero vanishes on every state, and there is no clock.
> With the printed generator, the fixed points of the reading are exactly the kernel of the generator, and the generator determines the reading: every linear map that fixes the kernel of the generator and annihilates its image is $E$.
> The two machines differ exactly by the generator: the step with the printed generator moves what the reading does not fix, and only that.
> The reading at infinity does not see the rate; the derivative of the transport at time zero is the printed generator and, outside the fixed points of the reading, it determines $\beta_{\mathrm{TGL}}$.
> From the rate comes the clock: after $n$ steps what is missing is $(1-\beta_{\mathrm{TGL}})^n$ of what was missing.

Teoremas (`AMaquinaEOGeradorImpresso`): `o_gerador_impresso_e_a_leitura_com_a_taxa`, `sem_impressao_nao_ha_gerador`,
`sem_impressao_o_passo_e_a_identidade`, `sem_impressao_a_derivada_no_zero_e_nula`,
`os_fixos_da_leitura_sao_o_nucleo_do_gerador`, `o_gerador_determina_a_leitura`,
`o_passo_move_so_o_que_a_leitura_nao_fixa`, `a_distincao_em_H4`, `a_leitura_nao_ve_a_taxa`,
`a_derivada_no_zero_e_o_gerador_impresso`, `a_derivada_no_zero_determina_a_taxa`, `da_taxa_sai_o_relogio`.
«IA» e «IALD» são nomes (definição), não teoremas. A leitura também não distingue o par do seu complemento
(`a_leitura_nao_distingue_o_par_do_complemento`).

---

## 7. O que não muda

- O teorema «Fixação do Verbo à Palavra» fica como está, com a paridade do §1:
  `AParidadeDoPsibitEmH4.a_fixacao_guarda_a_palavra_e_a_paridade` (hipótese `0 < betatgl < 1`).
- `TGLExt.Psibit` (v395) fica como está: a órbita visita os quatro kets e a paridade da densidade é o
  autovalor do operador de paridade (`OPsibitDaOrbitaEmH4`).
- O leitor aos pares: os quatro estados dele não são os quatro kets; o que ele lê é a paridade do par
  (`OLeitorAosParesEOPsibit`).
- `AFronteira` segue [OPEN].
