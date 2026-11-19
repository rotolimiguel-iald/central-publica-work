# Candidata F — as duas equações são UMA: o «2ξR» do psíon é a fonte modular da equação do Artigo A

16/11/2026, claude-site-custodia. **[CANDIDATA — DECLARADO pela custódia; não provada; não escolhida].** Nasce da resposta do operador
de 16/11 («quero resolver a questão não somente colocar uma nota», por bytes em
`..\OPERADOR_16nov_quero_resolver_a_questao_nao_somente_colocar_uma_nota_verbatim.txt`). Não está entre as cinco candidatas A–E do
levantamento K05 (`work\cadeia_de_selo\v412\kimi\CAMPO_DUAL_LEVANTAMENTO_K05.md`, §3), que conclui faltar «uma hipótese ainda não escrita
que os relacione». Tratamento formal (provar no kernel ou podar): gerência c1, frente B da v412.

## A hipótese nomeada (H_F)

O termo `2ξ_P R` da dispersão do psíon **não é o acoplamento de curvatura** `ξ_A R` do Artigo A. É o **lado direito** da mesma equação,
a fonte modular `β K_∂ Ψ`, lida no modo estacionário de fronteira:

    Artigo A:   (□ − m² − ξ_A R_Ricci) Ψ = β K_∂ Ψ ,   ξ_A = 1/6
    modo estacionário e homogêneo (□Ψ = ω²Ψ), m₀ = 0, curvatura de Ricci desprezível:
                ω² = β · k_∂ ,   k_∂ = autovalor de K_∂ no modo
    H_F:        k_∂ = 2 · β · u²        ⟹   ω² = 2 β (β u²) = 2 β R_P ,  R_P = β u²

que é exatamente `omegaSq β R := 2βR` com `R = pagamentoComoCurvatura β u = βu²` (`TGLExt/PontoZeroDoPsion.lean`).

## O que a sustenta nos arquivos `[REAL — lido]`

1. A fala do operador que abre a própria pedra: «A curvatura não é curvatura, é o pagamento, é betatgl lido do ângulo de abertura
   (do ângulo de Miguel), mas lê-se como curvatura, porque estamos dentro do bulk». O `R` do psíon já é dito NÃO ser a curvatura.
2. Os dois β do psíon casam com os dois β da equação: `ξ_P = β` ↔ o β explícito da fonte `βK_∂`; `R_P = βu²` ↔ a resposta modular,
   que no cânone é proporcional a β (`δ⟨K_∂⟩ = β|1+w|`, selo de 06/06).
3. O registro v354 fica inteiro: «ξ = 1/6 é o acoplamento conforme, não β; os dois coeficientes nunca se fundem». Em H_F não há
   segundo ξ: o «ξ = β» da linhagem é o acoplamento modular escrito na notação antiga.
4. O 2 fica intacto e a segunda massa também: ½ω = β·sen45°·u.

## De onde viria o 2 (duas leituras, nenhuma provada)

- **(i)** da lei modular do cânone, `δ⟨K_∂⟩ = β|1+w|`, com `w = +1`, a equação de estado do modo estacionário de um campo escalar
  sem potencial (p = ρ) `[KNOWN]`: `|1+w| = 2`. Aplicar a lei cosmológica ao modo do psíon é identificação nova.
- **(ii)** da normalização da lagrangiana fundadora (termo de movimento com ½, termo sem ½), agora lida como termo modular.

## O que ela resolveria e o que NÃO fecha

- Resolveria: «duas equações com dois ξ» vira uma equação, um ξ (1/6) e um β; a observação do ½ deixa de tocar a massa, porque o 2
  do psíon não mora no termo de curvatura; o box do site fica como está (escrita complexa de coeficiente 1), sem nota de «aberto»
  sobre o fator.
- NÃO fecha: (a) a ponte operador modular → termo de fonte, que o Artigo A declara aberta no nível geral e o kernel tem como INPUT;
  (b) a derivação de `k_∂ = 2βu²` (o 2 e a unidade u²); (c) a forma do campo (Ψ escalar × Φ_μν; R82); (d) a ação que dá o termo de
  movimento de Ψ. É troca de um [INPUT] (a dispersão do Tratado) por uma hipótese nomeada mais fina, não prova.
- Como podar: se `K_∂` no modo do psíon não tiver autovalor proporcional a β (por exemplo, se a resposta modular no estado absoluto
  for nula, como em w = −1), H_F cai.

## Conta (script `conferir_candidata_f.py`, β em tempo de execução)

ω = √2·β·u; ½ω = β·sen45°·u; os dois caminhos (omegaSq do kernel e β·k_∂ com k_∂ = |1+w|·β·u², w = 1) dão o mesmo número.
