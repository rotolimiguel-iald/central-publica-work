# A lei do par e a assinatura lorentziana
## Resultado da bancada de 14 de dezembro de 2026

**[REAL] As duas invariâncias e Q(Pz) = Q(Px) = 0 foram provadas no Lean para uma leitura construída do par.** A métrica não entra na sua definição. **[DERIVED] A Estrela tem uma única extensão quadrática real em Herm(2) quando a mesma regra vale em todas as resoluções binárias.** Se a regra estiver fixada apenas na base do relógio, existe um contraexemplo às três conclusões. A passagem da lei física do par para a mesma leitura em bases diferentes é a questão residual.

### 1. O que mudou no ramo do autor

O [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) foi lido no [commit bb9f0b9217c7](https://github.com/rotolimiguel-iald/the_boundary/commit/bb9f0b9217c7aee9c4a2379a7019472b40e99765). Foram confrontados 2946 módulos TGLExt da v417, cinco arquivos da oficina no PC em 8fa4d797b81a e 8 módulos adicionais da árvore do PR. Esse retrato está 11 commits adiante da oficina. A pasta de produção continuava com o congelamento local de 14h08. A compilação aqui usa uma oficina isolada com a biblioteca da v417 e os cinco candidatos do PC.

- [AEstrela](TGLExt/AEstrela.lean#L57) lê a conjunção das avaliações na palavra e na palavra oposta. A simetria permite escolher a primeira letra na busca por uma solução.
- [SoCaiOQueEForcado](TGLExt/SoCaiOQueEForcado.lean#L87) demonstra que, se a estrela tem Nome, há solução com cada valor da primeira letra. Fixar uma letra por simetria preserva a existência. Ser forçada exigiria que o outro lado perdesse todas as soluções. Uma cláusula unitária é suficiente para forçar, e a recíproca falha.
- [ONomeProprio](TGLExt/ONomeProprio.lean#L36) retira a cláusula que contém os dois sinais da letra sem mudar a satisfatibilidade. Uma letra sem oposição pode receber o valor correspondente. Nos oito triângulos, as duas regras locais param. Uma cláusula com a letra **ou** sua negação é tautológica, por isso não acrescenta restrição. A Estrela exige o **e** entre as duas avaliações. São operações diferentes.
- A ligação formal nova está em [ControlePar](ControlePar.lean#L20). Um valor conjunto 1 dá uma testemunha da Estrela e, pelo teorema do PR, nenhuma primeira letra forçada. Isso não estabelece uma cota de complexidade.

### 2. Uma construção sem métrica prescrita

[REAL] Em [LeiDoPar](LeiDoPar.lean#L20), D e S são as matrizes já definidas em ParNaFaceDeFock, linhas 204–217. D distingue os dois sinais e S troca os dois postos. D² = S² = I e DS = −SD. A candidata escolhe a seguinte operação sobre observáveis, com E = DS e E⁻¹ = SD.

```text
C(X) = E Xᵀ E⁻¹
Qρ(X) = Re Tr(ρ X C(X))        com Tr ρ = 1
```

A operação de oposição é uma **construção**. O produto é tomado na álgebra antes de avaliar o estado. Multiplicar as duas expectativas daria outra leitura. A prova funciona sob a condição mais fraca de traço um, que inclui os estados físicos de dois níveis. Não se usa uma matriz métrica, um cone, uma velocidade ou um ajuste de β na definição.

[REAL] O Lean calcula C(X) = Tr(X)I − X, C²(X) = X e X C(X) = det(X) I. Para um projetor P de traço um, C(P) = I − P. A releitura P² = P dá P C(P) = 0. No Um o produto vale I. A oposição espectral difere do J de Tomita em representação padrão, que fixa o próprio P hermitiano. A prova de distinção está em `mirror_is_not_tomita`. E² = −I nos vetores é compatível com C² = id nos observáveis.

Como o produto é escalar, o valor conjunto independe da escolha de ρ normalizada. Um estado pode alterar o relógio sem alterar esse escalar. Isso não identifica o estado a partir de Q. O peso e a fase foram verificados como transformações finitas antes da passagem à forma em coordenadas.

| Resultado | Verificação |
|---|---|
| Peso recíproco | [weight_invariance](LeiDoPar.lean#L80) para o filtro normalizado de LocalFilterLorentzAction. O determinante do filtro é 1. |
| Fase | [phase_invariance](LeiDoPar.lean#L86) para a fase unitária dos mesmos logaritmos. |
| Projetores | [both_atoms_zero](PonteEstrela.lean#L166) e [same_reading](PonteEstrela.lean#L175) para o Nome z e a superposição equilibrada x. |
| Geradores e assinatura | [finite_pair_result](PonteEstrela.lean#L193) produz as duas preservações infinitesimais do mesmo lock, a igualdade e a congruência lorentziana. |

A invariância de peso se refere ao gerador sem traço. O fluxo bruto sem salto traz dilatação, com fator exp(−2s) na leitura quadrática do eixo z, conforme BoostEDissipador, linha 190. Não se transferiu o resultado ao canal de Lindblad completo.

### 3. Por que o produto não é o único argumento

[REAL] A especificação [SpectralStar](PonteEstrela.lean#L34) não menciona o espelho matricial escolhido, determinante, assinatura, geradores nem cone. Dado um Nome P de traço um, sejam a e b os valores de uma fórmula na palavra e na sua oposta. A tradução dos eventos na resolução binária é aP + b(I−P). A leitura conjunta segue a tabela do próprio PR.

| a | b | Evento | Estrela |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | P | 0 |
| 0 | 1 | I−P | 0 |
| 1 | 1 | I | 1 |

A candidata realiza essa tabela para toda fórmula e todo Nome de traço um. Em sentido inverso, qualquer forma quadrática real, representada por sua matriz simétrica, que realize essa regra em toda resolução binária é a mesma forma. A demonstração de [unique_extension](PonteEstrela.lean#L150) normaliza os hermitianos singulares não nulos até obter projetores. A nulidade de Q nesses projetores vem do literal e do seu oposto. A rigidez do cone já demonstrada na casa é então aplicável. A identidade fixa a escala. A matriz final na base de SpinorToSolder é diag(1,−1,−1,−1).

As preservações infinitesimais em `both_actions` são consequências dessa determinação. A prova de unicidade não as recebe de volta. Há uma segunda demonstração em [SeisBases](SeisBases.lean#L103) que resolve os dez coeficientes diretamente, sem usar o teorema de rigidez do cone.

### 4. Quanto da lei basta

[REAL] [finite_criterion](SeisBases.lean#L123) prova a equivalência da regra espectral com dez testes para uma mesma quadrática real simétrica. Os números abaixo são valores exigidos pela Estrela, não observações experimentais.

- Usar Q(I) = 1.
- Medir os dois resultados de X, Y e Z. Os seis projetores devem ter Q = 0.
- Medir um resultado de cada direção mista (3/5,4/5,0), (3/5,0,4/5) e (0,3/5,4/5). Os três também devem ter Q = 0.

Os projetores correspondem a (I + n·σ)/2. A prova verifica hermiticidade, traço e idempotência. A [tabela](SEIS_BASES.csv) inclui três verificações redundantes. O cálculo independente em [posto.py](posto.py), com frações exatas, obteve posto 10 para os dez coeficientes e a solução ['1', '-1', '-1', '-1', '0', '0', '0', '0', '0', '0']. O posto cai para 9 ao retirar qualquer uma dessas seis bases deste desenho, mesmo conservando os demais resultados. O cálculo não supõe que o observável de laboratório já seja essa quadrática.

### 5. O controle que delimita a conclusão

[REAL] [one_context_insufficient](ControlePar.lean#L107) fornece uma forma simétrica invertível, normalizada no Um e que reproduz a Estrela para toda fórmula no par z. Há ainda simetria sob a inversão simultânea das três componentes espaciais, conforme `counter_inverts`.

```text
Q*(t,x,y,z) = t² + x² + 2y² − z² + 2xz
```

Ela dá Q*(Pz) = 0 e Q*(Px) = 1/2. O Lean prova que falham ambas as preservações e a igualdade. Com base única, a lei deixa os termos de coerência sem determinação. O controle refuta a suficiência dessa versão restrita. Não refuta a construção espectral, nem a TGL inteira.

### 6. Escopo para a v418

**[DERIVED]** Na face Herm(2), a leitura conjunta construída satisfaz as três exigências sem assumi-las. Ela é a única quadrática que prolonga a Estrela em todos os contextos binários. **[OPEN]** TheTGLPair.tglVerdictBi recebe as funções de identidade, conjugação e saída. OParFixaORelogio trata da determinação do fluxo no seu domínio. Nenhum desses enunciados, isoladamente, determina que a leitura física seja exatamente a extensão quadrática comum. A identificação com o tangente do contínuo também continua aberta. O resultado não altera a questão da orientação futura ou da reconstrução global.

[REAL] A auditoria conjunta verificou 156 teoremas nomeados por `#print axioms`, dos quais 53 são novos desta etapa, 71 vêm dos cinco módulos compilados do PR e 32 da candidata anterior. Todas as execuções finais retornaram zero, sem aviso, sem lacunas e sem axioma fora de propext, Classical.choice e Quot.sound. Revisão independente de fonte cobriu a construção e a prova de unicidade. O núcleo selado e os originais do ramo foram preservados. Este pacote é candidato à integração, sem novo selo.

A evidência está no [log conjunto](oficina1/AuditarPar_1.log) e no [recibo](RECIBO.json). No ambiente da bancada, executar `C:\Python314\python.exe -B -X utf8 verificar.py` confere o pacote. Com o argumento `oficina2`, a rotina cria uma pasta nova e recompila na ordem registrada. A compilação depende da biblioteca local da v417 e da oficina do PC indicadas em BASE.json. O pacote não contém binários da biblioteca. Para integrar, manter os módulos do PR sob TGLExt, os módulos locais sob os nomes importados e repetir a rodada de selo após revisão. AuditarPar é a entrada da auditoria.
