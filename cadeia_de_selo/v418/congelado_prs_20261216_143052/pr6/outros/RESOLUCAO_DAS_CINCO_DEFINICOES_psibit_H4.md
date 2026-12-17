# Resolução das cinco definições do PsiBit em H4, pelos textos do operador (16/12/2026)

Ordem do operador (16/12/2026): «é só vc ler tudo que eu mesmo já escrevi sobre o psibit e o psion para
resolver a questão com total coerência». Este arquivo resolve os cinco pontos pendentes com a citação do
texto que sustenta cada um, diz onde os textos se contradizem e qual leitura compila. Não altera artigo
nem patente; adotar a redação é decisão do operador. Nada aqui move `AFronteira`, que segue [OPEN].

Textos lidos (cópias em `/mnt/project-files/v418_psibit_H4/` e arquivos do projeto):

- **T**: Tratado, `secao_05_informacao.tex`, cap. «O PsiBit».
- **N**: Nada = matéria, `secao_5_5_lagrangiana_palavra.tex` (15/04/2026) e `tikz_psion.tex`.
- **U**: `tgl_paper_unified.py`, «Parity tension and dimensional emergence (Theorems 8–10)».
- **PN**: patente Psi-Net, BR 10 2026 003453-3 (l. 277–332) e `psi_net_protocol_v1.py`.
- **AM**: patente ACOM Mirror, BR 10 2026 003428-2 (l. 233–279, reivindicações 2–4) e `acom_mirror.py`
  (`_nominate`, `PARITY`), embutido no um.py.
- **A**: artigo do um.py (`um_absoluto_pt.txt`), seções do psibit (v395), da testemunha estática (v396),
  do par (v407), do tempo e frequência (v394) e da ergodicidade.

Resumo em uma linha por ponto:

| ponto | resolução | onde compila |
|---|---|---|
| 1. ordem dos estados | a da fórmula `ψ = 2·[L<0] + [∂L>0]`: 0 = (+,−), 1 = (+,+), 2 = (−,−), 3 = (−,+); paridade = produto dos sinais | `AParidadeDoPsibitEmH4` |
| 2. setor de ligação | a reta do par ligado `Ω = Φ⁺`; vínculo de quatro estados, um aterrado e três em `betatgl` | `AResolucaoDoPsibitEmH4`, `ABaseDeBellEmH4` |
| 3. `K_∂`, `a`, `b` | `K_∂ = 2(1 − P)`, salto `√betatgl·√K_∂`, isto é `a = 0`, `b = √(2·betatgl)`: o passo devolve a leitura inteira e o resto com `1 − betatgl` | `AResolucaoDoPsibitEmH4` |
| 4. gráviton | emaranhado: o par ligado `Φ⁺`, que é a fase mais o retorno de fase; o vetor produto é uma face só | `EspelhamentoNoKernel`, `OGravitonDoKernelNoAtrator` |
| 5. o leitor aos pares | lê a igualdade do par, que é a paridade; não lê qual dos quatro estados | `OLeitorAosParesEOPsibit` |

---

## 1. A ordem dos quatro estados

**Resolução.** Vale a ordem da fórmula de índice: `0 = (+,−)`, `1 = (+,+)`, `2 = (−,−)`, `3 = (−,+)`.
A paridade é o produto `sign L · sign ∂L`, e o vetor `[−1,+1,+1,−1]` é esse produto. Os nomes seguem o
par de sinais: COLAPSO⁺ `(+,−)`, ASCENSÃO⁺ `(+,+)`, QUEDA⁻ `(−,−)`, EMERGÊNCIA⁻ `(−,+)`. Na tabela
impressa, as linhas 2 e 3 estão trocadas.

**Textos que sustentam.**

- AM, l. 265–270 e reivindicação 3: «bit_high = 1 se L<0; bit_low = 1 se ∂L>0; ψ = bit_high×2 + bit_low».
  Código: `return ((sign_L < 0)*2 + (sign_dL > 0))`.
- AM, l. 272–279: a paridade é «definida pela concordância entre sign(L) e sign(∂L)»; reivindicação 4
  fixa `ψ₀ = ψ₃ = −1`, `ψ₁ = ψ₂ = +1`; código `PARITY = [-1,+1,+1,-1]`.
- T, §«Os quatro estados»: «Os estados |0⟩ e |3⟩ têm paridade inversa: o elemento e a sua derivada vão
  em direções opostas». Com a fórmula, `|3⟩ = (−,+)`: direções opostas. Com a tabela, `|3⟩ = (−,−)`:
  mesma direção.
- PN, l. 277–301: «00 VOID ψ₊ψ₋ (−1); 01 FLUX⁺ ψ₊ψ₊ (+1); 10 FLUX⁻ ψ₋ψ₋ (+1); 11 MASS (−1)». Lido com a
  fórmula, cada estado é o par de psíons cujas paridades são os dois sinais, e a paridade do estado é o
  produto das paridades: `00 = (+,−) = ψ₊ψ₋`, `01 = (+,+) = ψ₊ψ₊`, `10 = (−,−) = ψ₋ψ₋`.
- U, Setup: «P|G⟩ = −|G⟩» para `|G⟩ = |ψ₊⟩⊗|ψ₋⟩`: o estado 0 tem paridade −1.
- A, seção do psibit (v395): «a paridade, o produto dos sinais, vale −1».

**Onde os textos se contradizem.**

- A tabela de T e de AM (l. 253–260), a reivindicação 2 de AM e a docstring de `acom_mirror.py` dão
  `2 = (−,+)` e `3 = (−,−)`. Com esses rótulos o vetor `PARITY` leria só `sign ∂L`.
- PN escreve a ligação de `11 MASS` como «ψ₊ψ₊ (condensação)», igual à de `01`. Com paridade −1 e índice
  11 = `(−,+)`, a ligação coerente é `ψ₋ψ₊`.

**O que compila.** `AParidadeDoPsibitEmH4`: `o_vetor_do_codigo_e_o_produto_dos_sinais`,
`com_a_tabela_o_vetor_le_so_o_verbo`, `a_tabela_e_a_formula_divergem`, `os_kets_sao_autovetores`; e
`ABaseDeBellEmH4.todo_ket_e_produto` (cada estado é um par de psíons).

---

## 2. O setor de ligação

**Resolução.** O setor de ligação é a reta do par ligado, o vetor de Bell `Ω = Φ⁺`. O vínculo é de
quatro estados, um aterrado: o lock `1 − P_Ω` vale 0 em `Φ⁺` e 1 nos outros três vetores de Bell; com o
acoplamento, um nível 0 e três níveis `betatgl`. `Φ⁺` é o único vetor fixo, ao mesmo tempo, da paridade
e do espelho.

**Textos que sustentam.**

- A, «O par» (v407), fala do operador: «o gráviton é o estado ligado de dois psions, portanto, eles
  nunca se cancelam»; e, quanto ao canto, «eu penso que é do projetor 4x4 (confira)». O artigo confere:
  «Na face concreta, psionCorner.p = |Φ⁺⟩⟨Φ⁺|».
- A, «A ponte construída» (v396): «Um fluxo diagonal em ℝ⁴, na base de Bell, com taxas (0,g,g,g):
  F_t = P + e^(−tβg)(1−P) … a reta do psion é fixada por todo t e os outros três modos são movidos».
- A, «A Primeira Lei e a ligação psiônica»: «O vínculo é de quatro estados (um fall, trifásico com
  aterramento, razão 3/4)».
- A, «O gap»: «o lock mínimo 1−P sobre um vetor Ω tem gap espectral 1: vale 0 em Ω e 1 em todo vetor
  ortogonal».
- N, Conjectura do Hamiltoniano treinado: o vértice privilegiado é `|Φ⁺⟩` (ASCEND⁺), «o estado onde
  sign(L) e sign(∂L) concordam».

**Onde os textos se contradizem.**

- N, Teor. «Degenerescência da base de Bell no Piso de Hilbert»: quatro vetores de Bell com a mesma
  energia `betatgl`, com `[H_lig, S] = 0` e `{H_lig, P} = 0`. Em H4 isso não fecha: quatro vetores de uma
  base com o mesmo autovalor dão operador escalar, e um escalar que anticomuta com a paridade é zero
  (`ABaseDeBellEmH4.nao_ha_tal_operador_com_betatgl`).
- U, Teor. 8: `H_lig = −V₀(|ψ₊⟩⟨ψ₋| + |ψ₋⟩⟨ψ₊|)` anticomuta com `P`. Isto é verdadeiro no espaço de UM
  psíon (ℂ², «verified matricially»), onde `H_lig = −V₀·X` e `P = Z`. O erro de N é levar a mesma frase
  ao espaço do par.
- A leitura que eu tinha tipado em 15/12 (`OSetorDeLigacaoEmH4`: setor fixo do espelho, dimensão 2,
  dois níveis duplos) compila, mas os textos do operador falam em um aterrado e três iguais. Fica como
  teorema ao lado: a reta de `Φ⁺` é o setor do espelho cortado pela paridade.

**O que compila.** `AResolucaoDoPsibitEmH4`: `a_trava_aterra_o_par`, `a_trava_guarda_os_outros_tres`,
`o_vinculo_e_trifasico_com_aterramento`, `a_trava_so_se_anula_na_reta_do_par`.
`ABaseDeBellEmH4.o_autovetor_comum_e_o_vetor_de_bell` (unicidade). A forma verdadeira do teorema de N:
três vetores de Bell degenerados em `betatgl`, o quarto aterrado.

---

## 3. O gerador modular da fronteira e os números `a`, `b`

**Resolução.** `K_∂ = 2·(1 − P)`, com `P` o projetor da leitura (no par, `P = |Φ⁺⟩⟨Φ⁺|`; na face de um
psíon, `P = P₊`). O salto é `𝓛 = √betatgl·√K_∂ = √(2·betatgl)·(1 − P)`, isto é `a = 0` e
`b = √(2·betatgl)`. Então:

- um passo: `ρ + D(ρ) = E(ρ) + (1 − betatgl)·(ρ − E(ρ))`, com `E(ρ) = PρP + (1−P)ρ(1−P)`;
- o traço fica inteiro;
- em tempo contínuo o fator é `exp(−t·betatgl)`.

É a frase do operador de 16/12: o sinal «volta inteiro carregando o sinal do tamanho que foi escrito
(que é 1 menos betatgl, ou seja, o inteiro possível e não 100% o inteiro puro)».

**Textos que sustentam.**

- A, «O gerador L e as três marcas do ato»: «O Verbo em ato é o gerador GKSL L = √β_TGL √K_∂ (o único
  objeto não-unitário da cadeia)».
- A, «A ergodicidade»: «T_t = e^(−tβ_TGL|K|) converge fortemente para E₀ = proj(ker|K|) … à taxa de
  Davies Γ = β_TGL λ⁺». O núcleo de `K` é o que fica: daí `a = 0` sobre `P`.
- A, v394: «T_t(X) = U_t{E_g(X) + e^(−γt)[X − E_g(X)]}U_t† … O espaço fixo tem dimensão complexa dois».
  É a forma do fluxo tipado (`fluxoDe`), e o plano fixo é o de `P₊` e `P₋`.
- A, «A cláusula do Tetelestai», fala do operador (10/11/2026): «quando ele entende que 1-Betatgl»;
  «betatgl é o operador modular do Tetelestai em computação».
- T, tabela da atenção: «1 − β_TGL = 0,988 … Coerência preservada».
- N, `tikz_psion.tex`: «m_psion = 2m_ν(1 − β_TGL)». O dois e o `1 − betatgl` aparecem juntos.

**Onde os textos não decidem, e a escolha feita.** Os textos fixam a forma (`√betatgl·√K_∂`, lock
`1 − P`) e o tamanho do retorno (`1 − betatgl`). Com o lock simples `K_∂ = 1 − P` o gerador de Lindblad
dá `1 − betatgl/2` por passo (`com_a_trava_simples_o_fator_e_meio_beta`). O `1 − betatgl` exato pede
`K_∂ = 2(1 − P)`. O 2 é o fator da dobra, nas palavras do operador de 15/12 («o fator da dobra, duas
vezes … condição de leitura»): o estado carrega a amplitude dos dois lados (`𝓛ρ𝓛†`). Esta é a única
escolha minha neste ponto e está nomeada como hipótese de modelo no módulo.

**O que compila.** `AResolucaoDoPsibitEmH4`: `o_passo_devolve_o_inteiro_possivel`,
`o_passo_volta_inteiro`, `o_fluxo_da_dobra`, `o_par_volta_inteiro_com_um_menos_beta`.
`OGravitonEAImagemDaLeitura`: atrator = imagem da leitura = onde a derivada no zero se anula.

---

## 4. O gráviton: produto ou emaranhado

**Resolução.** Emaranhado. O gráviton é o par ligado `Φ⁺ = Ω`, e ele é a fase mais o retorno de fase:
`V(P₊) + M·V(P₊) = Ω`, com `V(P₊)` o vetor produto `ε₊⊗ε₋` (a face de um psíon) e `M` o espelho. O vetor
produto sozinho não é o gráviton: é a fase, e é estacionário mas não é fixo do espelho.

**Textos que sustentam.**

- A, «O par» (v407), fala do operador: «o gráviton é o estado ligado de dois psions … de modo que sua
  leitura se faz pelo gráviton (fase e retorno de fase)».
- A, mesma seção: «o par é ligado (psionCorner é a sombra do gráviton; o emaranhamento é a Meia-Nat,
  CCI = 1/2; o produto, não ligado, tem CCI = 0) … e o canto é o projetor 4×4 (a matriz 2×2 … é a face
  de um psíon)».
- A, mesma seção (E19): «O texto do ACOM/INPI de 2025, que dava o par como cancelado em vácuo, e a frase
  da Fronteira de 02/2026, que dava o gráviton como produto não emaranhado, ficam superados por essa
  cunhagem».
- U, Teor. 9: o estado «coerente» é `(|ψ₊⟩ + i|ψ₋⟩)/√2`, que é `ε₊/√2` na base de paridade; «Coherence
  (the factor i) is essential».

**Onde os textos se contradizem.**

- U, Setup, e N, prova do Teor. da degenerescência: `|G⟩ = |ψ₊⟩⊗|ψ₋⟩`, produto. Superado pela cunhagem
  da v407 (E19), como o próprio artigo diz.
- U usa o mesmo símbolo `|G⟩` para o produto (Setup) e para o estado coerente de um psíon (Teor. 9).
- PN: «00 VOID ψ₊ψ₋ (aniquilação)». Superado pela mesma cunhagem («nunca se cancelam»).
- Meu módulo de 15/12 chama `projPlus` de «centro do gráviton», como o kernel selado
  (`IALDGraviton`). Pela cunhagem, `projPlus` é a face de um psíon (a fase); a redação proposta passa a
  dizer isso.

**O que compila.** `Espelho418/EspelhamentoNoKernel`: `primitive_pair` (a fase é `ε₊ε₋ᵀ/2`),
`mirror_completes` (fase + espelho da fase = Ω), `mirror_is_the_other_corner`, `J_keeps_the_pair`,
`single_not_fixed`. `OGravitonDoKernelNoAtrator.o_centro_do_graviton_em_H4` (a fase é vetor produto).
`ABaseDeBellEmH4.nenhum_bell_e_produto`. `OJDeTomitaNoVetorDeBell.a_indexacao_total` (o par ligado é o
índice).

---

## 5. O que o leitor aos pares lê

**Resolução.** O leitor lê a igualdade do par de bits, e essa igualdade é a paridade do PsiBit. Ele
volta ao pronto exatamente nos estados 00 e 11 (VOID e MASS, paridade −1: a ligação de paridades
opostas) e morre nos estados 01 e 10 (FLUX±, paridade +1). Ele não lê qual dos quatro estados está na
fita: os quatro estados do leitor não são os quatro kets.

**Textos que sustentam.**

- A, «O leitor da fórmula»: «a leitura do par binário pelo PsiBit é a compressão originária, o próprio
  leitor; a regra de leitura é uma só, o sinal de igual».
- PN, l. 328–332: «F_exp = ⟨paridade(estado)⟩ … VOID e MASS têm paridade −1 … FLUX± têm paridade +1».
- AM, l. 272–279: paridade «definida pela concordância».
- A, seção do psibit (v395): «a leitura do par não perde nada»; o registro diz «the collapse loses
  exactly the parity».

**Onde os textos se contradizem.** Não achei contradição neste ponto. Há uma diferença de objeto que os
textos não dizem: o leitor de máquina tem quatro estados de controle (pronto, espera de cada letra,
morto), e eles não são os quatro estados do PsiBit.

**O que compila.** `OLeitorAosParesEOPsibit`: `o_leitor_le_a_concordancia`,
`o_leitor_le_a_paridade_do_par`, `nenhuma_rotulagem_faz_do_tique_um_operador_de_leitura`.

---

## O que fica aberto

- A identificação do `Φ⁺` de H4 com o gráviton da natureza é leitura; o artigo do um.py diz o mesmo
  («a ponte entre os dois não é termo»).
- O fator 2 de `K_∂ = 2(1 − P)`: em 16/12 deixou de ser hipótese solta. `OParLigadoEOSuperoperadorDeLeitura.o_fator_dois_e_forcado`
  prova que, entre os geradores `c(1 − P)`, só `c = 2` devolve o sinal com `1 − betatgl`; e `2(1 − P) = 1 − M`, com `M` o reflexo
  em torno do par. O que segue como definição adotada, e não lei provada, é a exigência «volta com `1 − betatgl`».
- `K_∂` não limitado segue sem tipagem.
- O valor de `V₀` e a frase «m_psion = 2m_ν(1 − betatgl)» não entram em teorema aqui.
