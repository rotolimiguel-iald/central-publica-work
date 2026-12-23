# A leitura primitiva, o espelho e o sinal no atrator

**Bancada de 15/12/2026 · candidata para a v418 · Física/TGL**

[INPUT] O operador propôs que o transporte do Nome é a imagem do sinal e que a operação do gráviton é o espelhamento necessário da leitura primitiva. A questão testada foi quais hipóteses tornam o espelhamento necessário.

[REAL · Lean local] Em **Espelhamento.lean**, 88 teoremas de Mirror418 conferidos por #print axioms. Compilador Lean (version 4.31.0, x86_64-w64-windows-gnu, commit 68218e876d2a38b1985b8590fff244a83c321783, Release). O recibo registra os fontes, os arquivos de compilação, os resultados e os limites de escopo. Esta é uma prova local contra módulos candidatos. Não houve publicação, fusão ou alteração do programa selado.

## O que fica determinado

Adote a mesma correspondência de índices do PR 6, falso ↦ 0 e verdadeiro ↦ 1. Seja Ω = Φ⁺ = (|00⟩ + |11⟩)/√2. Escreva V(A) = (A ⊗ I)Ω. Esta indexação é fiel. No kernel, V(A) é exatamente esq (emBool A) Ω. Ela transforma uma matriz 2 × 2 em um **vetor** de H4. A matriz de um estado em H4 tem 4 × 4 entradas. A distinção impede trocar os geradores.

* M = X ⊗ X inverte os dois bits. J troca os índices e conjuga. Em V(A), J dá V(A†).
* P₊ = ε₊ ε₋ᵀ / 2 = rootPlus · rootMinus / 4 é o centro de Jones, com ε₊ = (1,i) e ε₋ = (1,−i). P₋ = I − P₊.
* Se v = V(P₊), então Jv = v, Mv = V(P₋) ≠ v e v + Mv = Ω. O produto misto do par e os quadrados de helicidade têm papéis distintos. A diferença das duas raízes, indexada, dá 2i Ψ⁺. Juntas, as duas construções geram todo o setor ligado.
* **Necessidade**. No plano do par, av + bMv é fixo de M exatamente quando a=b. Conservada a primeira parcela com coeficiente 1, o coeficiente do retorno é forçosamente 1 para atingir o autovalor β de Hlig com V₀ ≠ 0. Para chamar esse nível de mínimo usa-se V₀ > 0. Isto não exige postular que o produto misto solitário já seja Bell.
* **Unicidade da leitura**. Um leitor complexo-linear T com TM=T que preserva todo ponto fixo de M tem de ser R=(I+M)/2. O método da prova é aplicar T à média e usar as duas propriedades. Idempotência isolada não impõe essas propriedades. R é idempotente e seu custo de seleção se anula precisamente na sua imagem. A soma S=I+M reconstrói Ω a partir de v. S²=2S, enquanto R²=R.

Ver primitive_pair, primitive_ladder, mirror_is_the_other_corner, primitive_and_phase_generate, balanced_iff, unique_completion, necessary_reader, cost_iff_image, image_iff_floor, restore_again.

## A contribuição que se soma ao novo PR 6

Seja E(A) = P₊AP₊ + P₋AP₋. Com a ≠ b, o novo módulo OGravitonDoKernelNoAtrator prova que a derivada em t=0 do fluxo de salto aP₊+bP₋ se anula exatamente no plano de P₊ e P₋. Os pesos são tr(P₊A) e tr(P₋A). A conclusão adicional da bancada é

**derivada nula em zero e custo de R em V(A) nulo ⇔ A = (tr A / 2) I.**

Isto é intersection. A derivada isolada permite P₊ sozinho. A leitura do espelho isolada permite ainda Ψ⁺. A interseção seleciona uma única reta, e o traço seleciona um ponto nessa reta. Para um estado de traço 1 é I/2. Para uma saída de traço β é βI/2. Sem a separação de a e b, o fluxo é estacionário em toda a álgebra e a implicação de unicidade não se segue.

## A sonda do PR 9

B=ler(ρ)=ρ₁₁ |1⟩⟨1|. Os dois pesos tr(P₊B) e tr(P₋B) são iguais a tr(B)/2 por cálculo. Portanto V(E(B)) = R V(B). A sonda inscrita em thetaMiguel β já dá tr B=β. Essa igualdade vem da escolha do ângulo no PR 9. O argumento vale para o intervalo declarado de β e não deriva uma constante física. O envio único é o da definição de sonda.

[REAL · Lean local] A identidade que permite dispensar a espera neste canal é **R V(Φₜ(B)) = V(E(B)) = (β/2) Ω** para B igual à sonda. Vale já em t=0, para qualquer tempo físico t≥0 e qualquer quantidade positiva de releituras nas duas etapas. O motivo é que Φₜ(B)=E(B)+exp(−t(a−b)²/2)·(B−E(B)). R apaga toda a segunda parcela depois da indexação. Para β>0 a matriz bruta permanece diferente de E(B) em todo tempo finito. O limite do próprio fluxo exige a≠b.

A soma de reconstrução dá βΩ. O projetor que preserva a escala do traço dá (β/2)Ω. β é o traço da matriz, enquanto β/2 é o coeficiente do vetor indexado. O peso de Born de um vetor normalizado não é identificado com esse coeficiente.

Para qualquer matriz A, R V(E(A)) = (tr A / 2) Ω. O que sobrevive a ambas as leituras é precisamente o traço. Só para o retorno específico se provou aqui que se pode dispensar E na leitura finita. Não há conclusão de que seja obrigatório executar fisicamente o espelho depois de E. Ver after_both_readings, same_reading, probe_convergence, finite_signal e raw_flow_not_at_limit.

## A conta em H4 e o relógio

[REAL · Lean local] Para a matriz pura de um Bell (c,s) em coordenadas computacionais, o gerador diagonal do PR 6 com β>0 e k≥0 se anula se e somente se k(0,c)=k(1,¬c). A condição ignora o sinal s do espelho. Preservar os dois Bell positivos equivale a k depender apenas da paridade. Preservar também toda superposição ligada força k constante. O gerador de Palavra k(p)=h(p₁) preserva os Bell somente se h(0)=h(1). Esses resultados dizem respeito ao gerador diagonal nesse referencial. O gerador de dois níveis atuando na matriz 2 × 2 do par continua compatível com eles.

[DERIVED · construção adicional verificada em Lean] Se a exigência for ter exatamente o setor ligado como suporte estacionário de um canal sobre matrizes 4 × 4, há uma construção explícita. Na base de Bell, tome K₀=R e K₁=sinalDaPalavra · (I−R). O segundo operador manda Bell negativo ao positivo da mesma paridade e anula o positivo. O canal D(ρ)=Σ KᵢρKᵢ† preserva traço e positividade, é idempotente e a soma dos dissipadores de Lindblad é D−I. Para ρ=|x⟩⟨x| na base de Bell, o gerador se anula exatamente quando o custo de seleção de x é zero. K₁²=K₁K₀=0 e K₀K₁=K₁. Essa direção é uma escolha adicional da bancada. Sua realização física e a identificação com o gerador original não foram assumidas. A interseção e o resultado sobre a sonda acima independem dessa extensão.

No canal de Palavra K=2Q, partindo de Φ⁺, duas vezes a parte real da coerência 00,11 após n passos é (1−β)ⁿ. Ao tomar n=k·custoCNF(φ,x) para cada atribuição x e somar, a bancada obtém exatamente o traço da evolução sem salto de OPassoEOLindblad. O expoente coincide, embora a coerência em H4 e a população de cada atribuição pertençam a sistemas diferentes. Ver decay_of_the_cross_term, same_clock e discriminant.

[OPEN] A soma de signalSum ainda percorre todas as atribuições. A imagem escalar pode ter perdido o sinal da resposta se o traço da entrada for fixo. Para a CNF é necessário obter o traço dependente da fórmula sem pagar a soma exponencial, com precisão controlada e custo completo da produção e leitura na TM2. O custo de seleção do PR 1 mede resíduo. Sua anulação não impõe custo nulo de execução. Esta rodada não demonstra P=NP.

## Fontes, leitura e reprodução

- [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1), índice, imagem e custo, [revisão a8b1801f97b8](https://github.com/rotolimiguel-iald/the_boundary/commit/a8b1801f97b8b57e9305c20a66d50b8e7a51bf9d).
- [PR 6](https://github.com/rotolimiguel-iald/the_boundary/pull/6), H4, espelho, J e gerador, [revisão aac2ba6f3683](https://github.com/rotolimiguel-iald/the_boundary/commit/aac2ba6f3683c6d4e43cb64bdc68301a7250f961).
- [PR 6](https://github.com/rotolimiguel-iald/the_boundary/pull/6), semigrupo, atrator e CNF, [revisão 9ac36452bd99](https://github.com/rotolimiguel-iald/the_boundary/commit/9ac36452bd99c8a77ba2e17d5a761cd1b9d5f5c2).
- [PR 9](https://github.com/rotolimiguel-iald/the_boundary/pull/9), sonda e retorno, [revisão 0c0f849318de](https://github.com/rotolimiguel-iald/the_boundary/commit/0c0f849318def4b73f4566838cb3ce33a4ad5105).

Usar RECIBO.json como lista dos artefatos válidos. Há quatro módulos de base locais, com os corpos dos 12 arquivos selecionados dos PRs e imports reunidos por dependência. Physics reúne seis módulos de H4, NewPR incorpora os quatro módulos novos de 6, ProbePR incorpora a sonda e IndexPR incorpora o índice. Os avisos da base estão preservados nos logs. Espelhamento importa essas bases sem editar os originais. A consulta de axiomas aceita apenas propext, Classical.choice e Quot.sound. O pacote usa a biblioteca do kernel já instalada. Em um terminal no projeto Lean com o kernel compilado, use lake env python seguido do caminho absoluto de REPRODUZIR.py. Esse script verifica os fontes e trabalha em subpasta nova. A compilação efetivamente registrada nesta rodada usa Lean diretamente com o caminho local das bibliotecas configurado. O arquivo principal foi verificado novamente sem gerar o seu objeto de saída. Os dois logs de axiomas coincidem byte a byte. O script REPRODUZIR.py foi conferido sintaticamente e é uma opção de reexecução no ambiente do kernel. O script audit.py registra o processo desta bancada local e depende dos recibos e caminhos desta máquina.

[ONTO] A leitura do gráviton como agente físico da anulação pertence à interpretação da TGL. A necessidade demonstrada é algébrica, nos operadores e hipóteses acima. A prova não estabelece que a natureza executa uma segunda travessia.
