# Errata ao lado da LEITURA_DA_PARTITURA_O_MEIO_13nov.md (13/11/2026, 20:40, claude-site-custodia, em nome próprio)

A `LEITURA_DA_PARTITURA_O_MEIO_13nov.md` (sha16 `0fb09d5f787f2e57`) fica como está, porque está pinada em depósitos, na rota e no ACOM.
Esta errata corrige o que nela estava errado ou incompleto. Quem achou foi o verificador distinto
(`auditoria\VEREDITO_VERIFICADOR_LEITURA_DO_MEIO_13nov.md`: APROVADO COM RESSALVAS, 1 achado alto, 4 médios); conferi cada achado na fonte.

## O que a LEITURA acertou (o verificador refez por conta própria)

A contagem de fatores (3+1, variação em Ψ e em Ψ*, componentes reais): 12 de 12 no script dele. ξ = 1/6 é o valor conforme em
4 dimensões na escrita complexa de coeficiente 1 (por força bruta: (n−2)/(4(n−1)) para n = 3, 4, 5). Maxwell em 4 dimensões é conforme
sem termo de curvatura; ξR·A_μA^μ quebra a invariância de gauge do potencial. As linhas citadas do Artigo A, da errata de 19/09 e do
kernel conferem.

## O que estava ERRADO

**1. «A normalização não está fixada em lugar nenhum» / «o um.py só traz a equação» — falso para o cânone vigente `[REAL — lido]`.**
O cânone traz uma SEGUNDA equação, com o fator 2:

- `um_absoluto_pt.txt:312` (seção «O Ponto Zero do Psíon», v405): «[INPUT, Tratado §3] A dispersão ω² = 2βR, que entra como definição
  (omegaSq)»;
- kernel, `TGLExt/PontoZeroDoPsion.lean` (cabeçalho e l.85): «O psíon [Tratado §3] … com dispersão ω² = m₀² + 2ξR, ξ = β»;
  `omegaSq β R := 2 * β * R`; «★★★ A MASSA É O PONTO ZERO DO PSÍON … O ½ do ponto zero vezes o √2 da dispersão É a projeção transversal»;
- a linhagem de onde ela vem, `Genesis da Unificação\Artigos_fundadores\graviton_v2.tex:186–216`: a lagrangiana fundadora
  `R/(16πG) + ½ g^{μν}(D_μΨ†)(D_νΨ) − V(Ψ) + ξR|Ψ|² − ¼F_μνF^μν`, com `D_μ = ∇_μ − ieA_μ`; a equação `□Ψ + m_eff²Ψ + 2ξRΨ + V′(Ψ) = 0`;
  o psíon `ω_n² = k_n² + m_eff² + 2ξR`.

**Esse 2 carrega a massa pela segunda rota:** com ele, ½ω = β·sen45°·u = 8,5074 meV; sem ele, 6,0157 meV (a «leitura proporcional» que o
próprio rito imprime). O «2ξR» que a observação técnica aponta como erro é o mesmo 2 da dispersão do psíon.

**2. Não consultei o DESENHO nem o Nós vivo, e o tema já estava examinado na casa.** `DESENHO_DO_FECHAMENTO_QG.md` (no espelho,
pasta do um.py): R82 (l.2591) deixou `[OPEN]` «Resolver na fonte a representação escalar Ψ versus Ψ_mu antes de aplicar a variação»;
R89 (l.2668) derivou o confronto da ação literal: «No Custo, a cinética exibida é de 1-forma, enquanto a EOM é escrita com formato
escalar. Na leitura real de 1-forma … E_A = div(dA) + 2ξR A + E_rest»; «Na leitura escalar independente, a cinética de A não fornece
Box(Psi)». Ou seja: na leitura literal de 1-forma o Artigo A TEM o 2ξR, e a observação procede nessa leitura. A classificação
«AUSENTE» da LEITURA é inválida (achado de ausência sem a consulta devida).

**3. A linhagem é a escrita-mistura, e é a provável origem da observação.** A lagrangiana fundadora e a caixa «Lineage» do site
(`index.html:505–507`, `½∇_μΨ∇^μΨ − V(Ψ) − ξR|Ψ|²`, na mesma página do box vigente) têm cinético com ½ e curvatura sem ½. O
`graviton_v2.tex:200–203` diz que ξ = 1/6 é «forçado» com 2ξR na equação; com 2ξR o valor conforme seria 1/12.

**4. «As duas escritas diferem só pela régua do campo» vale para a EQUAÇÃO, não para tudo.** O valor de |Ψ|² muda por 2 entre
as escritas, e o artigo dá sentido absoluto a |Ψ|² («carga modular», `paper_PT.tex:412`). Com |Ψ|² fixado, o peso do termo na parte
gravitacional difere.

**5. Miúdos:** a errata de 19/09 é «compatível com» a escrita de coeficiente 1, não a «usou»; a âncora do kernel (`psi : X → ℂ`)
só tipa valores complexos (operadores ℝ-lineares, sem Ψ*) e não sustenta «dual» nem normalização; faltava dizer a assinatura (− + + +);
a prática explícita do Artigo A é ½ (−¼Φ²; −½|D_μφ|²), logo recomendar a escrita sem ½ era julgamento, não achado.

## O que um arquivo do próprio autor diz sobre «escalar ou vetorial» `[REAL — lido; não é derivação]`

A lagrangiana fundadora (`graviton_v2.tex`, fev/2026) tem AS DUAS coisas: o campo Ψ com o seu conjugado (Ψ†) e termo de movimento
próprio, ½(D_μΨ†)(D^μΨ), «Ψ dynamics»; e um vetor de gauge A_μ com −¼F_μνF^μν, «gauge sector», ligados por D_μ = ∇_μ − ieA_μ
(simetria U(1) local). O Artigo A ficou só com o termo do vetor (−¼Φ_μνΦ^μν, «conjugado canonicamente a Ψ*», «invariância de gauge
U(1)») e não trouxe o termo de movimento de Ψ. A fala do autor de 13/11 («dual … estabilizado … por vetor cinético») tem a mesma
forma dessa lagrangiana. Isso é fato de arquivo; a identificação é dele e o tratamento formal é da gerência (v412).

## A leitura vigente (substitui as seções «O que isso muda» e «As duas saídas» da LEITURA)

1. **Não escrever o ½ no box.** Escrever «o ½ corrige o 2ξR» poria a vitrine dizendo que o 2 é erro, e a segunda rota da massa
   (ω² = 2βR) usa esse 2. Além disso a régua não é inócua (item 4) e a forma do campo está `[OPEN]` na casa (R82).
2. **Não levar à assinatura nenhuma errata do Artigo A agora.** As duas minutas (`SAIDA_A_…`, `SAIDA_B_…`) afirmam uma escrita para o
   termo de movimento de Ψ antes de a casa tratar a forma do campo; a `SAIDA_B` ainda punha na boca do autor a frase «Ψ com o seu
   conjugado é o campo dual, e −¼Φ_μνΦ^μν é o termo do vetor cinético», que é interpretação da custódia. Ficam como registro, NÃO
   para assinatura.
3. **O que cabe agora, se o autor quiser:** uma nota datada no box do site, verdadeira em qualquer leitura e sem fórmula nova
   (rascunho em `NOTA_DO_BOX_RASCUNHO_13nov.md`), e a resposta pronta à observação técnica.
4. **Com a gerência (v412):** a forma do campo (escalar Ψ × Ψ_μ; a cunhagem «dual … vetor cinético»; a lagrangiana fundadora) e a
   convivência das duas equações no cânone — a do Artigo A (ξ = 1/6 conforme, coeficiente 1) e a dispersão do psíon (2ξR com ξ = β,
   `[INPUT, Tratado §3]`).
