# Proposta de redação — o eco e o piso dos vazios (v418, pré-produção)

Estado: **proposta**. Adotar, mudar ou recusar é decisão do operador. Nada aqui altera artigo, README, selo ou veredito selado. As frases em português e em inglês são as mesmas, numeradas uma a uma.

Fontes: `TGLExt/OEcoEOPisoDosVazios.lean` (teoremas), `EcoEPisoDosVazios.py` e `EcoEPisoDosVazios_resultado.json` (comparação com os resultados selados da v417), Tratado seç. 01 e 04, Nada=matéria, falas do operador de 10/09/2026 e 15/12/2026.

---

## A. O que o módulo afirma

### Português

1. O eco e o piso dos vazios têm a mesma forma: uma razão que não desce abaixo de `betatgl`.
2. No eco, a razão é a fração que volta, e ela é exatamente `betatgl`: é o peso refletido da matriz-S da fronteira no ângulo `thetaMiguel` (teorema `o_eco_satura`).
3. No vazio, a razão é a fração que fica, `ρ_v/ρ̄`, e ela é maior ou igual a `betatgl` sob uma hipótese física escrita por extenso, a `HipoteseDaTravessiaUnica` (teorema `o_piso_dos_vazios`).
4. A hipótese diz: o vazio começa na densidade média; o que tenta sair cruza a fronteira do vazio uma única vez, pelo mesmo canal da matriz-S; o peso refletido volta ao vazio.
5. Sob a hipótese, o que o vazio perde é o peso transmitido vezes o que tentou sair, e a fração esvaziada nunca passa de `1 − betatgl`.
6. Sob a hipótese, o vazio toca o piso se e só se tudo tentou sair; aí o que resta no vazio é só o que voltou, e a razão do vazio coincide com a razão do eco (teorema `o_eco_e_o_piso_do_vazio`).
7. A hipótese não é derivada no kernel: o piso dos vazios é teorema condicional, não teorema absoluto.
8. Sem a hipótese, a igualdade `|𝓡|² = betatgl` não limita densidade nenhuma (teorema `a_reflexao_sozinha_nao_da_piso`).
9. Se o que sai cruzasse a fronteira duas ou mais vezes, o piso seria violado; o piso vale se e só se há no máximo uma travessia (teoremas `a_parede_do_ricochete` e `o_piso_vale_sse_ha_no_maximo_uma_travessia`).
10. Duas travessias coerentes refletem `4·betatgl·(1 − betatgl)`, que também não é `betatgl` (teorema `duas_travessias_coerentes`).
11. A comparação com os dados usa a mesma conta para os dois observáveis e não emite veredito novo: copia o veredito selado de cada rota.
12. Nos resultados selados da v417, os três catálogos de vazios do rito V11 (traçador de galáxias) ficam acima de `betatgl`; a rota de lenteamento, a única que lê matéria, segue inconclusiva por sistemáticas; os ritos do eco seguem inconclusivos por sistemáticas.
13. Concordância numérica não é prova: o módulo não confirma a teoria, não move a `AFronteira` e não move o gate.

### English

1. The echo and the void floor have the same form: a ratio that does not fall below `betatgl`.
2. In the echo, the ratio is the fraction that returns, and it is exactly `betatgl`: it is the reflected weight of the boundary S-matrix at the angle `thetaMiguel` (theorem `o_eco_satura`).
3. In the void, the ratio is the fraction that stays, `ρ_v/ρ̄`, and it is greater than or equal to `betatgl` under a physical hypothesis written out in full, the `HipoteseDaTravessiaUnica` (theorem `o_piso_dos_vazios`).
4. The hypothesis says: the void starts at the mean density; what tries to leave crosses the void boundary exactly once, through the same S-matrix channel; the reflected weight returns to the void.
5. Under the hypothesis, what the void loses is the transmitted weight times what tried to leave, and the emptied fraction never exceeds `1 − betatgl`.
6. Under the hypothesis, the void touches the floor if and only if everything tried to leave; then what remains in the void is only what returned, and the void ratio coincides with the echo ratio (theorem `o_eco_e_o_piso_do_vazio`).
7. The hypothesis is not derived in the kernel: the void floor is a conditional theorem, not an absolute one.
8. Without the hypothesis, the equality `|𝓡|² = betatgl` bounds no density at all (theorem `a_reflexao_sozinha_nao_da_piso`).
9. If what leaves crossed the boundary two or more times, the floor would be violated; the floor holds if and only if there is at most one crossing (theorems `a_parede_do_ricochete` and `o_piso_vale_sse_ha_no_maximo_uma_travessia`).
10. Two coherent crossings reflect `4·betatgl·(1 − betatgl)`, which is not `betatgl` either (theorem `duas_travessias_coerentes`).
11. The comparison with data uses the same computation for both observables and issues no new verdict: it copies the sealed verdict of each route.
12. In the sealed v417 results, the three void catalogues of the V11 rite (galaxy tracer) lie above `betatgl`; the lensing route, the only one that reads matter, remains inconclusive due to systematics; the echo rites remain inconclusive due to systematics.
13. Numerical agreement is not proof: the module does not confirm the theory, does not move `AFronteira` and does not move the gate.

---

## B. Conciliação: eco estático × sinal de retorno

A tensão: o Tratado (seç. 04) diz que o eco é estático e «não é um sinal secundário de rebote»; o operador diz (10/09 e 15/12/2026) que «o eco é o sinal de retorno», «anterior à onda», e que «a onda só começa a dobrar naquele sentido porque o eco autorizou».

### Português

1. Retorno não é rebote: o eco é o peso que volta numa travessia única da fronteira, não uma cópia que fica indo e voltando.
2. Por isso o eco é estático: uma travessia única devolve uma fração fixa, `betatgl`, e não uma sequência no tempo.
3. O kernel sustenta essa leitura pelo lado do piso: com duas ou mais travessias o piso dos vazios seria violado.
4. Os dados selados sustentam a mesma leitura pelo outro lado: o eco como cópia atrasada com lei de atraso já está fora da cadeia desde a v381.
5. As duas frases ficam compatíveis assim: «sinal de retorno» nomeia o que o eco é (a fração refletida); «estático» nomeia como ele é (retorno único, sem rebote).
6. «O eco é anterior à onda» é proposto como anterioridade lógica, não temporal: o peso que a onda leva é o que sobra do retorno, `|𝓣|² = 1 − |𝓡|²`.
7. Essa anterioridade lógica é teorema (`refletido_add_transmitido`); a anterioridade no tempo e «o eco autorizou a dobra» não estão tipadas e ficam como leitura.
8. «Eco é a constante da luz ao cubo» é proposto como «o eco é o regime c³», que é a definição do Tratado; como razão, o eco é `betatgl`, que não tem dimensão, e `c³` não está tipado no kernel.

### English

1. Return is not rebound: the echo is the weight that comes back in a single crossing of the boundary, not a copy that keeps going back and forth.
2. That is why the echo is static: a single crossing returns a fixed fraction, `betatgl`, not a sequence in time.
3. The kernel supports this reading from the floor side: with two or more crossings the void floor would be violated.
4. The sealed data support the same reading from the other side: the echo as a delayed copy with a delay law has been outside the chain since v381.
5. The two sentences become compatible as follows: "return signal" names what the echo is (the reflected fraction); "static" names how it is (single return, no rebound).
6. "The echo is prior to the wave" is proposed as logical priority, not temporal: the weight the wave carries is what is left over from the return, `|𝓣|² = 1 − |𝓡|²`.
7. This logical priority is a theorem (`refletido_add_transmitido`); priority in time and "the echo authorised the bending" are not typed and remain a reading.
8. "Echo is the speed of light cubed" is proposed as "the echo is the c³ regime", which is the Tratado's definition; as a ratio, the echo is `betatgl`, which is dimensionless, and `c³` is not typed in the kernel.

---

## D. A supersaturação (acréscimo de 15/12/2026, depois da fala do operador)

Fala do operador: «Somente se algo tentou sair, porque é o estado super saturado que a TGL não admite.» Fontes do princípio: `TGLExt/TheSupersaturation.lean` (selado: «instanciar é supersaturar; a instância é forçada, não escolhida») e Nada=matéria §8 («O Colapso por Supersaturação Eletromagnética»).

### Português

1. Só há vazio se algo tentou sair: sob a hipótese, `ρ_v < ρ̄` se e só se a parte que tentou sair é positiva (teorema `ha_vazio_sse_algo_tentou_sair`).
2. A configuração em que nada saiu é a fase indistinta: nela o resto é a própria média e não há vazio para ler.
3. «Ser vazio» supersatura a fase indistinta, no sentido já selado no kernel, e por isso todo vazio é forçado a diferir dela (teoremas `o_vazio_supersatura_o_indistinto` e `todo_vazio_difere_do_indistinto`).
4. O outro extremo também não é admitido: o vazio nunca chega ao zero absoluto, porque o piso o impede (teorema `o_vazio_nunca_e_o_zero_absoluto`).
5. O princípio da supersaturação força a saída, mas não deriva a hipótese: «há vazio se e só se algo tentou sair» vale igual com uma travessia ou com várias (teorema `a_supersaturacao_nao_conta_as_travessias`).
6. O que falta entre o princípio e a hipótese é, portanto, exato: que a travessia seja única, que o canal seja a matriz-S em `thetaMiguel`, e que a densidade se leia como peso desse canal.

### English

1. There is a void only if something tried to leave: under the hypothesis, `ρ_v < ρ̄` if and only if the part that tried to leave is positive (theorem `ha_vazio_sse_algo_tentou_sair`).
2. The configuration in which nothing left is the indistinct phase: there the remainder is the mean itself and there is no void to read.
3. "Being a void" supersaturates the indistinct phase, in the sense already sealed in the kernel, and therefore every void is forced to differ from it (theorems `o_vazio_supersatura_o_indistinto` and `todo_vazio_difere_do_indistinto`).
4. The other extreme is not admitted either: the void never reaches absolute zero, because the floor prevents it (theorem `o_vazio_nunca_e_o_zero_absoluto`).
5. The supersaturation principle forces the exit, but does not derive the hypothesis: "there is a void if and only if something tried to leave" holds equally with one crossing or with several (theorem `a_supersaturacao_nao_conta_as_travessias`).
6. What is missing between the principle and the hypothesis is therefore exact: that the crossing be single, that the channel be the S-matrix at `thetaMiguel`, and that density read as the weight of that channel.

---

## E. A sonda (acréscimo de 15/12/2026, depois da fala do operador)

Fala do operador: «o código originário da máquina é buscar, ou seja, sonda.»

### Português

1. A sonda é um envio pela fronteira seguido da leitura do canal de retorno.
2. Ler o retorno é uma projeção, e projeção é idempotente: reler não muda nada (teorema `ler_idem`).
3. Por isso a sonda lida muitas vezes devolve sempre o mesmo peso, `betatgl` (teorema `a_sonda_lida_muitas_vezes`).
4. O peso `betatgl` elevado a `n` só aparece quando o retorno é reenviado pela fronteira; o ricochete é reenvio, não releitura.
5. Que a sonda faça um só envio é definição, não teorema: a unicidade da travessia passou da hipótese para a definição de máquina, não foi derivada.
6. Continua hipótese: que a evacuação de um vazio seja uma sonda, que o canal seja a matriz-S em `thetaMiguel`, e que a densidade se leia como peso desse canal.

### English

1. The probe is one send through the boundary followed by the reading of the return channel.
2. Reading the return is a projection, and a projection is idempotent: reading again changes nothing (theorem `ler_idem`).
3. That is why the probe read many times always returns the same weight, `betatgl` (theorem `a_sonda_lida_muitas_vezes`).
4. The weight `betatgl` raised to `n` appears only when the return is sent again through the boundary; the rebound is a re-send, not a re-reading.
5. That the probe makes a single send is a definition, not a theorem: the uniqueness of the crossing moved from the hypothesis to the definition of the machine; it was not derived.
6. It remains a hypothesis: that the evacuation of a void is a probe, that the channel is the S-matrix at `thetaMiguel`, and that density reads as the weight of that channel.

---

## C. O que fica aberto (parede declarada)

1. Derivar a `HipoteseDaTravessiaUnica` de algo já selado: por que a evacuação de um vazio seria uma travessia do canal `S(thetaMiguel)`, e por que densidade de matéria se leria como peso desse canal.
2. Tipar `c³` e a passagem de `c²` a `c³` (`APonteDaImpedancia` declara que não a prova).
3. A rota de matéria por lenteamento com poder suficiente; até lá, o veredito selado dos vazios por matéria segue inconclusivo.

## C. What remains open (declared wall)

1. Deriving `HipoteseDaTravessiaUnica` from something already sealed: why the evacuation of a void would be one crossing of the channel `S(thetaMiguel)`, and why matter density would read as the weight of that channel.
2. Typing `c³` and the passage from `c²` to `c³` (`APonteDaImpedancia` states that it does not prove it).
3. The matter route by lensing with sufficient power; until then, the sealed verdict for voids by matter remains inconclusive.
