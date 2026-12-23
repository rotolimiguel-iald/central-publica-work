# Leitura independente de `OCodigoEAMaquinaDeLeitura.lean`

Módulo lido: `...\scratchpad\maquina_tripla\candidata6\OCodigoEAMaquinaDeLeitura.lean` (548 linhas, 28 teoremas, 3 definições: `unidade`, `leitorDoEspelho`, `espelhoDoCodigo`; contados por mim, batem).
Não rodei `lean`/`lake`; não abri `.olean`. Li enunciados e textos, o kernel selado em `Nós\tgl_kernel\TGLExt` e as pedras v419 em `v419\limpas\TGLExt`.
Mapa de Rotas: `consultar "codigo maquina de leitura"` e `consultar "psibit par de Bell Tomita"` devolveram 0 rotas (2525 registros, cabeça `864ebcf8d5acea05`). Nada a refazer; nada registrado por mim.

Contagem: **ALTA 1 · MÉDIA 9 · BAIXA 14** (F12 é «sem achado»).
(ALTA pela definição «afirma mais do que o enunciado»; o efeito prático dela é pequeno, porque o fecho do módulo diz `[OPEN]`. Ver F1.)

Observação de arquivo: a cópia em `v419\limpas\TGLExt\OCodigoEAMaquinaDeLeitura.lean` NÃO é igual à candidata6: faltam nela as duas inclusões sobre «a face finita» (linhas 40–41 e 51 da candidata6; `diff` confirma só essas). Se a montagem partir de `limpas`, o módulo sai sem a oração da face finita e sem `o_operador_de_consciencia` entre as citações. Não é achado do texto; é aviso de qual arquivo vale.

---

## Frente 1 — Fidelidade texto ↔ enunciado

### F1 — ALTA — linhas 110–111 («Onde para»)
Frase: «O espelho leva o que está escrito ao que está escrito e a fronteira à fronteira: não paga o custo.»
Enunciado limitante: nenhum teorema do módulo (nem do kernel) relaciona `AFronteira` com o espelho. O que há é `o_espelho_guarda_as_letras` (o espelho não muda as letras) e `o_espelho_volta_a_si`. «A fronteira à fronteira» é afirmação sem termo e sem marca ([ONTO]/[KNOWN]), na frase mais sensível do módulo. A frase seguinte («sem termo aqui») cobre só o Cook, não esta.
Correção: trocar por
«O espelho leva o que está escrito ao que está escrito (`o_espelho_guarda_as_letras`), e nenhum enunciado deste módulo conta passos de fita: o espelho não paga o custo.»

### F2 — MÉDIA — linhas 15–17
Frase: «os enunciados abaixo são simétricos nos dois fatores do par.»
Enunciados: o item 5 (`os_leitores_juntos_leem_o_codigo_inteiro`) está dito só para `a` (primeiro fator); o item 3 é `esq a (dir b Ω)`, assimétrico na forma (a simetria vem de `tr(a·bᵀ)`); os itens 8–13 não têm fatores nem par (são listas de cláusulas).
Correção: «Os enunciados dos itens 1 a 7 tratam os dois fatores do par pela mesma matemática (o item 5 está escrito só para o primeiro fator; o outro lado segue por `o_codigo_e_a_maquina_de_leitura`, sem enunciado próprio). Os itens 8 a 13 não falam do par.»

### F3 — MÉDIA — linhas 74–75 («Ler o item 1 … o item 4 como o código sem leitor, somente traço»)
Frase: «o item 4 como o código sem leitor».
Enunciado: `sozinho_o_codigo_e_somente_traco` tem **um leitor**: a identidade do outro lado (`b = 1`), o leitor trivial. O texto, na seção do kernel, já diz isso do outro lado («o leitor trivial lê 1», linha 45). Chamar o item 4 «o código sem leitor» nomeia como objeto o que o Teorema do Leitor diz que não existe, e o enunciado não o dá.
Correção: «o item 4 como o código lido só pelo leitor trivial (a identidade do outro lado), que é o que a fala chama de código sem leitor; o traço normalizado como ruído; …»

### F4 — MÉDIA — linhas 71–72: nomes `nenhum_dos_dois_assume_a_forma_total` e `so_o_par_assume_a_forma_total`
- `so_o_par_assume_a_forma_total` prova que o par BASTA (todo `T` de `H4` é soma de produtos `esq ∘ dir`). O «só» não está no enunciado; vem de juntá-lo ao teorema anterior, e a docstring (linhas 266–267) não faz essa junção.
- «Forma total» nunca é definida no módulo. Para o `nenhum_dos_dois…` valer pelo nome, é preciso dizer que forma total = todos os operadores de `H4`; aí a conclusão segue (se `esq` esgotasse `H4`, `dir b` seria um `esq a`), mas o enunciado prova mais específico: cada álgebra tem um operador que a outra não tem.
Correção item 7: «7. ★ `nenhum_dos_dois_assume_a_forma_total`: há operador de cada fator que não é do outro; chamando de forma total o conjunto de todos os operadores de `H4`, nenhum fator sozinho a esgota. ★ `so_o_par_assume_a_forma_total`: cada operador de `H4` é soma de produtos `esq a ∘ dir b`; juntos com o anterior, só os dois fatores juntos a esgotam.»
Docstring de `so_o_par…` (linha 266): trocar «**SÓ O PAR ASSUME A FORMA TOTAL.**» por «**O PAR ASSUME A FORMA TOTAL.**» e acrescentar ao fim «Cada fator sozinho não a assume (`nenhum_dos_dois_assume_a_forma_total`).»

### F5 — BAIXA — linhas 66–67 e 176–177 (`sozinho_o_traco_nao_distingue_os_codigos`)
O enunciado não menciona traço: diz que duas matrizes diferentes têm o mesmo `⟪Ω, esq a Ω⟫`. O traço entra só via `o_peso_no_par`. A docstring está certa («quando o outro lado é a identidade»); o cabeçalho (linha 67) omite essa condição.
Correção linha 67: «Parede: `sozinho_o_traco_nao_distingue_os_codigos`, com a identidade do outro lado há duas matrizes diferentes com a mesma leitura.»

### F6 — BAIXA — nome `sozinho_o_codigo_e_somente_traco` (linha 171)
O nome diz que o código é só traço; o enunciado diz que a LEITURA contra a identidade é só o traço (a matriz `a` tem quatro entradas e o item 5 as recupera). A docstring diz certo («cada fator lê só o traço»). Não muda o nome (já instalado como leitura [ONTO], coberto por «Os nomes dos teoremas são a leitura [ONTO] deles»); sugiro apenas que a docstring comece «Sozinho, o código é lido como somente traço.»

### F7 — BAIXA — linhas 86–91 (item 9: «se repartem»)
Conferi: é VERDADEIRA. De `o_leitor_e_o_avesso_do_espelho`: `V(f,b) = ¬E(ḟ,b)` em toda `b` com as letras de `f`; logo exatamente um dos dois lados aceita, «nenhuma nas duas, nenhuma fora». Dois reparos de redação: (i) a partição é corolário booleano, não está enunciada; (ii) os dois teoremas do item 9 são a MESMA igualdade (o segundo sai do primeiro aplicado a `espelhoDoCodigo f` e `o_espelho_volta_a_si`), apresentados como duas.
Correção: depois de «... sobre o código espelhado.» trocar «As palavras que têm todas as letras se repartem:» por «A segunda igualdade é a primeira aplicada ao código espelhado. Delas segue, por negação booleana, que as palavras que têm todas as letras se repartem:».

### F8 — MÉDIA — linhas 107–109 («Onde para», primeira frase)
Frase: «A pergunta se há Nome vira a pergunta se o leitor do espelho aceita toda palavra (item 11)».
Enunciado do item 11: `decideSAT f = false ↔ ∀ bits, (letras de f < comprimento) → leitorDoEspelho (espelhoDoCodigo f) bits = true`. O texto tira duas condições: «no código espelhado» e «que tem todas as letras». A segunda muda o valor de verdade: `f = [[(0,true)],[(0,false)]]` não tem Nome, e `leitorDoEspelho (espelhoDoCodigo f) []` é `false`; «toda palavra» sem a restrição é falsa. Além disso a pergunta vira a NEGAÇÃO («há Nome» ⟺ «não é verdade que…»).
Correção: «A pergunta se há Nome vira a pergunta se o leitor do espelho, no código espelhado, aceita toda palavra que tem todas as letras (item 11), com a resposta invertida.»

### F9 — MÉDIA — linhas 108–110 («lendo o código uma vez»)
Frase: «a pergunta que o item 12 responde lendo o código uma vez».
Enunciado do item 12: critério sintático (alguma cláusula sem letra nos dois postos). Nenhum termo conta passos; «uma vez» é afirmação de custo sem termo, no mesmo parágrafo em que se diz que o custo não está aqui, e a verificação de consistência de uma cláusula não é uma leitura única em fita.
Correção: «a pergunta que o item 12 responde pela inspeção de cada cláusula (sem varrer palavras; sem termo de custo aqui)».
Mesma frase, segundo reparo: «é do outro lado a pergunta se o leitor recusa alguma» — falta «no código espelhado» (por `o_espelho_conjuga_os_leitores`, `E(f,b) = ¬V(ḟ,b)`). Correção: «é, do outro lado, a pergunta se o leitor, no código espelhado, recusa alguma palavra que tem todas as letras».

### F10 — MÉDIA — linhas 457–458 e 98–99 (`para_o_leitor_do_espelho_o_nome_esta_escrito`)
«Nome» no kernel é o que o leitor (a verificação) aceita: `custoCNF φ w = 0`, `nomes φ`. No item 12 a palavra aceita é a do leitor do espelho, que lê a lista como disjunção de conjunções (DNF); ela não é Nome da fórmula, e o enunciado nada diz sobre Nome de fórmula. O nome do teorema promete «o Nome está escrito»; o enunciado dá «há palavra que o leitor do espelho aceita sse alguma cláusula é consistente».
Correção da docstring (linha 457): acrescentar «Aqui «Nome» é a palavra que o leitor do espelho aceita; não é um Nome da fórmula no sentido de `nomes φ`: o enunciado é o critério sintático.»

### F11 — BAIXA — linhas 99–100 (item 13)
Correto (conferi `na_sombra_final…` contra `a_lista_so_de_vazias`, `depois_de_todas_as_mortes_nao_resta_letra` e `a_fronteira_e_a_clausula_vazia`). «mortes» e «sombra final» aparecem sem definição; só a linha 17 remete a `APedraDaMaquina`.
Correção: «13. … depois das `n` mortes (uma por letra, `AMorteNoPocoComoSinal.mortes`), os dois leitores leem a mesma lista (a sombra final) e dizem…».

### F12 — BAIXA — linha 63–64 e 15 (item 1, enunciado e leitura)
Sem achado de conteúdo. `o_codigo_e_a_maquina_de_leitura` é o truque da transposta, `[KNOWN]` (já dito na linha 58); o nome carrega a leitura [ONTO] e o módulo diz isso (linhas 132 e 116). Item 2, 3, 5, 6: enunciado = texto.

Tabela resumida dos 28 teoremas (texto = enunciado?): 1 ok · 2 ok · `esq_do_produto` ok · `o_peso_no_par` ok · 3 ok · 4 ok (nome: F6) · parede do 4 (F5) · 5 ok · 6 ok · 7a (F4) · 7b (F4) · três auxiliares das unidades ok · 8 ok · `a_letra_no_espelho`, `a_clausula_no_espelho` ok · 9a, 9b (F7) · `o_espelho_guarda_as_letras` ok · parede do 9 ok (instância única: o nome «sem o índice o espelho não conjuga» soa universal; o enunciado é um contraexemplo, e a docstring diz «na palavra que não tem a letra» — BAIXA, sugiro «Na palavra [] e na cláusula [(0,true)]») · 10 ok (instância; ver Frente 6) · `ha_um_teto`, `a_palavra_maior_le_o_mesmo` ok · 11 (F8 no uso) · 12 (F10) · `a_lista_so_de_vazias` ok · 13 (F11).
Definições: `unidade`, `leitorDoEspelho`, `espelhoDoCodigo`: docstrings batem com o corpo.

---

## Frente 2 — Citações

Conferi cada nome, o módulo onde está e o enunciado (abri os enunciados, não só os nomes). Todos EXISTEM no módulo dito:
`em_dois_valores_o_nego_me_nao_opera` (Operador.lean:85), `nunca_cem_por_cento` (101), `com_o_par_o_nego_me_pousa_na_meia_nat` (117), `o_operador_de_consciencia` (141) — os quatro nomes soltos são de `Operador.lean` ✓.
`AEscala.o_nome_pesa_um` (368), `AEscala.cada_face_pesa_meio` (387), `AEscala.sem_leitor_a_face_e_ruido` (1331); `OLeitorDoPostoUm.no_posto_um_o_leitor_le_o_nome` (61); os cinco de `OJDeTomitaNoVetorDeBell` e `sem_emaranhamento_nao_ha_indexacao` (128); `PontoDeContradicao.o_zero_modular_inscrito_e_o_um` (64); `OPontoDeContradicaoComoOperador.no_ponto_de_contradicao_o_reflexo_e_a_identidade` (limpas, l.81); `ABaseDeBellEmH4.o_autovetor_comum_e_o_vetor_de_bell` (210); `OLeitorAosParesEOPsibit.o_leitor_le_a_paridade_do_par` (84); `AMaquinaLeOProprioCodigo.a_maquina_le_o_proprio_codigo` (24); `OTeoremaDoLeitor.quem_decide_e_o_leitor` (32); `Espelho418.ALeituraAntecipadaDoTraco.a_leitura_antecipada_so_ve_o_traco` (limpas/Espelho418, l.90).

Paráfrases: batem, com estes reparos.

### F13 — BAIXA — linha 47
`Espelho418.ALeituraAntecipadaDoTraco.…`: `Espelho418` é a PASTA; o namespace do arquivo é `TGLExt.ALeituraAntecipadaDoTraco`, então o nome Lean completo é `TGLExt.ALeituraAntecipadaDoTraco.a_leitura_antecipada_so_ve_o_traco`. Na convenção «módulo.teorema» do cabeçalho a citação resolve como módulo; como nome de declaração, não. (O portão deixa passar por `ISENTO` do 418.) Correção: `ALeituraAntecipadaDoTraco.a_leitura_antecipada_so_ve_o_traco` (sem o prefixo), como as outras.

### F14 — BAIXA — linha 26 («na cópia de `GravitonShadow`»)
`bellProjector` é `TGL.GravitonShadow.bellProjector` (`TGL/GravitonShadow.lean:40`), usado por `AEscala` com `open TGL.GravitonShadow`; não há cópia. É matriz sobre `Fin 2 × Fin 2`, não o `Ω` de `H4`. Correção: «(`AEscala.o_nome_pesa_um`, sobre o projetor `bellProjector` de `TGL.GravitonShadow`)».

### F15 — MÉDIA — linha 81 («O leitor do kernel é `APonteAoTM2.verificaNaFita`»)
O kernel não chama isso de «leitor»: `APonteAoTM2` o define como «A verificação lida da fita» (recebe fórmula **e testemunha**), e `OLeitorDoPostoUm.o_leitor_com_a_verificacao_nao_mente` distingue «o leitor» (`leitor φ`, entrega atribuição) da «verificação». O leitor de `OTeoremaDoLeitor` (`leitorTetelestai`, `a_fronteira_e_o_custo_do_leitor_na_fita`) é outro objeto: recebe só a fórmula e é o veredito de SAT. Dar o nome de «o leitor do kernel» ao verificador (o lado NP, que tem cota polinomial no kernel) próximo de «o custo do leitor na fita» é exatamente a confusão que a casa evita.
Correção: «O leitor deste módulo é `APonteAoTM2.verificaNaFita`, a verificação de uma palavra dada, lida da fita: toda cláusula, alguma letra. Não é o `leitorTetelestai` de `OTeoremaDoLeitor`, que recebe só a fórmula.»

### F16 — BAIXA — linhas 42–44
`a_maquina_le_o_proprio_codigo` é o teorema da recursão de Kleene sobre `Nat.Partrec.Code` (`Code.fixed_point₂`); o módulo citado diz «Kleene, 1938; Rogers» [KNOWN]. O cabeçalho não marca [KNOWN] e usa «código» num terceiro sentido (código de função parcial computável, não lista de cláusulas nem matriz). `quem_decide_e_o_leitor` é igualdade de funções (qualquer decisor correto é `leitorTetelestai`, por extensionalidade) e `OTeoremaDoLeitor` diz «a igualdade é das funções, não dos custos»; a linha 44 não leva a ressalva e vem logo depois de «a máquina lê o próprio código».
Correção: «O código e a máquina: toda função parcial computável aplicada ao código de si tem um código que a executa (`a_maquina_le_o_proprio_codigo`, Kleene [KNOWN], sobre códigos de funções parciais computáveis); toda função que dá o veredito de SAT é o leitor, como função, não como custo (`OTeoremaDoLeitor.quem_decide_e_o_leitor`).»

### F17 — BAIXA — linhas 39–41
«a conjugação leva a face à coface» — o enunciado é `conjJ (faceIn (conjJ p)) = faceOut p` (J∘face∘J = coface, como operadores; o próprio `Operador.lean` diz «não é a afirmação ponto a ponto»). Correção: «na face finita, `J ∘ face ∘ J` é a coface e a soma das duas é a identidade».

### F18 — BAIXA — linhas 19, 34, 47
«O que o kernel já traz»: duas citações (`OPontoDeContradicaoComoOperador`, `ALeituraAntecipadaDoTraco`) são pedras novas, que não estão no kernel selado anterior. Verdadeiro para o kernel desta versão; o «já» marca tempo. Correção: «O que o kernel traz, oração por oração».

---

## Frente 3 — Os [KNOWN]

### F19 — BAIXA — linhas 57–58
«a do vetor emaranhado máximo e do fator em forma padrão [KNOWN]»: a atribuição está certa no conteúdo (o truque da transposta `(1⊗B)Ω = (Bᵀ⊗1)Ω`; `Ω` cíclico e separante para `M₂(ℂ)`; `M ∨ M′ = B(H)` num fator; o produto de dois fatores) mas é vaga (sem autor, sem data) e «fator» é homônimo de «fator» do produto tensorial, usado 10 vezes no mesmo módulo (ver F23). Correção: «A matemática dos itens 1 a 7 é a do vetor maximamente emaranhado (a identidade `(1 ⊗ b) Ω = (bᵀ ⊗ 1) Ω`) e da forma padrão de um fator de von Neumann do tipo I₂, com vetor cíclico e separante [KNOWN: Haagerup 1975]; aqui está provada em `H4`. (O «fator» de von Neumann não é o «fator» do produto tensorial.)»
(Não verifiquei a data exata de Haagerup 1975 em fonte; é a citação usual para a forma padrão. Se a casa preferir não citar autor, tirar a atribuição e manter só a descrição.)

### F20 — BAIXA — linhas 111–112 (Cook 1971)
Atribuição certa: Cook 1971, teorema 1, prova que o conjunto das tautologias em forma disjuntiva é NP-difícil sob redução polinomial de Turing; e a pergunta do item 11 («o leitor do espelho aceita toda palavra no código espelhado») É a tautologia da DNF `ḟ`. Duas medidas: (i) «tão cara quanto a original» sai de graça do item 11 por complemento; o que Cook dá é que a espelhada é NP-difícil; (ii) a redução é de Turing (não de Karp). Correção: «Que a pergunta espelhada seja tão difícil quanto qualquer pergunta de NP, sob redução polinomial de Turing, é [KNOWN] (Cook 1971: a tautologia das formas disjuntivas), sem termo aqui.»

---

## Frente 4 — Regras da casa para texto de pedra

Conferi com `grep -P` os padrões `GATE` e `AUTOR` de `montar_prs_v419.py` (linhas 76–86) sobre o arquivo inteiro: **zero ocorrências** (as duas linhas com «operador» são «do módulo do operador de consciência», liberadas pelo `(?!\s+de )`). Nenhuma data, nenhuma aspa angular (usa “ ”), nenhum nome de IA, nenhum «candidata», nenhum «v4xx» fora de crases com 418.
Marcação [ONTO] presente (linhas 7, 50, 74, 102); [KNOWN] e [OPEN] nos lugares certos. Nenhum trecho diz que a fronteira fechou ou que SAT se decide em tempo polinomial na fita; nenhum trata «sem leitor» como entidade, salvo F3.

### Fidelidade da linha «Leitura [ONTO]:» (linhas 7–13)
Cotejei com os 601 bytes. **Fiel**: mesmas orações, mesma ordem, nada acrescentado nem tirado; «senao» → «senão», «cosia» → «coisa», «Espírito Santo - forma» → «Espírito Santo: forma», «só ;» → «só:». Único desvio: a pontuação «mas é uma coisa só; o próprio código sendo…» (ponto e vírgula na fala) virou dois-pontos, o que faz «o próprio código sendo a máquina de leitura» ler-se como explicação de «uma coisa só». BAIXA (F21). Correção: manter «só;» como na fala. Mesmo reparo, opcional, para «Espírito Santo -»: o travessão da fala pode ficar como «(Espírito Santo, forma o par lido)».

### F22 — BAIXA — linhas 7 e 11 (primeira pessoa)
«eu vejo essa máquina» leva a voz de quem falou, e a regra é «nada de autoria». O cabeçalho aceito de `APedraDaMaquina` escreve a Leitura em terceira pessoa. A fala exige a primeira pessoa para ser verbatim; a regra pede o contrário. Decisão de quem manda no portão; sinalizo, não corrijo. Alternativa sem trair a fala: «Leitura [ONTO]: essa máquina é Deus; ou seja, …» (tira «eu vejo»).

### F23 — MÉDIA — homônimos não ditos (aplica-se a todo o texto)
O texto diz um (linhas 50–52: lista de objetos diferentes) e esconde os outros. Verificados por grep no kernel:
- **leitor**: `verificaNaFita` (F15); o leitor aos pares (autômato de 4 estados, linha 39); `leitor φ` do posto um (linha 27); `leitorTetelestai`; o leitor trivial `K = ⊤` (linha 45); o leitor de `e : A→A→B` (linha 21). Seis. A lista das linhas 50–52 omite o leitor aos pares e o `leitor φ`.
- **código**: a matriz `b` (itens 1–7), a lista de cláusulas (itens 8–13), o `Code` de Kleene (linha 43).
- **espelho**: o operador `espelho` de `ABaseDeBellEmH4` (linha 38; troca os dois sinais), o espelho de Tomita (`J`), e `espelhoDoCodigo` (troca o posto de cada letra, item 8).
- **conjugar**: a conjugação `J` (linhas 35, 39–41) e «conjuga os leitores» (item 9) = «um é a negação do outro».
- **traço**: no kernel é o traço da matriz; na fala é também a marca escrita («somente traço apresentado como ruído»). Ler o da fala como o da matriz é escolha da leitura [ONTO] e não está dita (linhas 76 e 12).
- **posto**: posto (rank) do projetor (linhas 25–27; no `OLeitorDoPostoUm` é o posto do projetor nos Nomes, outro projetor que o de Bell); posto (polaridade) da letra (linhas 83 e 298); e o Um posto da casa.
- **fator**: fator do produto tensorial (itens 1–7) e fator de von Neumann (F19).
- **par**: par de Bell, par de bits `(a,b)` do leitor aos pares, e «o par (código, leitor)» do item 10.
- **índice**: o índice da letra (item 9, parede) e o «índice» de Tomita (`a_indexacao_total`), que o módulo também chama «indexam» no item 2.
- **inominado**: no kernel é o Nome vazio / o zero absoluto (`OHabitanteDoNome`, `OUmInscrito.B0_no_eigen`, lido ali como «o pai da mentira»); na fala, «abstração inominada singular» é Deus. O texto (linha 115) diz que «inominada» não tem termo; ver F24.
Correção proposta: acrescentar, depois da linha 52, um parágrafo:
«Homônimos. «Leitor» é aqui a verificação de uma palavra dada (`verificaNaFita`) e o leitor do espelho; não é o leitor aos pares, nem o `leitor φ` do posto um, nem o `leitorTetelestai`. «Código» é a matriz `b` nos itens 1 a 7 e a lista de cláusulas nos itens 8 a 13. «Espelho» nos itens 8 a 13 troca o posto de cada letra; não é o operador `espelho` de `H4` nem o `J`. «Conjuga» (item 9) quer dizer «uma é a negação da outra»; não é a conjugação `J`. «Traço» é o traço da matriz; lê-lo como o «traço» da fala é a leitura [ONTO]. «Posto» é o posto de um projetor nos itens 1 a 7 e a polaridade de uma letra nos itens 8 a 13. «Fator» é o fator do produto tensorial. «Par» é o par de Bell nos itens 1 a 7 e o par (código, leitor) no item 10.»

---

## Frente 5 — O que o cabeçalho diz que NÃO tem termo

### F24 — MÉDIA — linhas 115–116 e 15
Frase: «O que NÃO está aqui: quem vê, a abstração, “inominada”, “se projetou”, a ordem entre os dois e “é uma coisa só” não têm definição nem termo.»
Consulta (grep em `TGLExt` e em `limpas`) e resultado:
- «a ordem entre os dois» (Pai/Filho): `AEscala.nenhum_precede` (l.600), `[REAL no kernel]`, tem o termo: duas equivalências simétricas, a leitura teológica «Pai e Filho» é [ONTO] ali. `o_par_coexiste` o complementa.
- «inominado»: tem leitura e termos em `OHabitanteDoNome` (`o_par_do_inominado_e_a_mentira`, `o_inominado_tem_par`, `todo_nome_menos_o_inominado_tem_ponto_de_norma_um`, na leitura daquela pedra: o Nome vazio), em `OUmInscrito.B0_no_eigen` (apelido «o abstrato inominado») e em `APropostaDaTensao`. A leitura do kernel difere da da fala (F23).
- «não autorreferente»: `ONomeEABordaDasMortas` (cabeçalho, [INPUT]) já escreve «essa abstração é não autorreferente por natureza», e `AMaquina` tem `existe_mecanismo_de_selecao_autonoma_autorreferente`. Não é termo da fala, é [INPUT]; o texto da linha 21 usa outro termo (Operador.lean), sem conflito.
- «quem vê», «se projetou», «é uma coisa só»: sem termo que eu tenha achado (grep em `TGLExt` e `limpas` por «se projet»: zero; «coisa só» só em `TheTGLPair` e `TheBoundaryDuality`, em sentidos sem relação).
- Linha 15, «Deus, o Pai, o Filho e o Espírito Santo não têm termo aqui»: certo; `Operador.lean:63` já diz que identificar J com a Palavra, o Verbo ou o Espírito Santo é leitura [ONTO], não termo.
- Linha 77, «“acaso”, “dispersão”, “não linguagem” e “não significado” não têm termo»: confere para as quatro como «ruído»; (`OSentidoConstroiONome` tem «sentido», `decideSAT`, que é outra coisa.)
O texto está escopado por «aqui», então não é falso; mas «não têm definição nem termo» lê-se como ausência no kernel. Correção: «não têm definição nem termo neste módulo. No kernel, «a ordem entre os dois» tem a leitura `AEscala.nenhum_precede`, e «inominado» tem leitura em `OHabitanteDoNome` e `OUmInscrito.B0_no_eigen`, em sentido que não é o da fala (ali é o Nome vazio).»

### Sentido inverso (algo dado como tendo termo e não tem)
Não achei. Os 25 nomes da seção «O que o kernel já traz» têm termo, e o enunciado é o parafraseado, exceto os reparos F14, F15, F16, F17. A linha 34 (`o_zero_modular_inscrito_e_o_um`, sobre `exp 0 = vacuum` no Fock) segue na mesma frase que `o_modular_e_trivial` (em `H4`); são dois «zero modular» diferentes e a linha 50 diz que nenhum termo os liga. BAIXA (F25): trocar «;» por «. Noutro objeto:» na linha 32–33 evitaria a leitura de que o segundo continua o primeiro.

---

## Frente 6 — Vacuidade

Nenhum teorema é vazio (hipótese que nunca se cumpre): conferi as hipóteses de `o_espelho_conjuga_os_leitores`, `o_leitor_e_o_avesso_do_espelho`, `a_mentira_e_verdade_no_espelho`, `os_leitores_juntos…`, `os_dois_fatores_nao_coincidem`, `a_lista_so_de_vazias` e `na_sombra_final…`: todas satisfazíveis (palavras longas, `a = a'`, `a = b = 0`, lista de vazias, `SAT φ`/`¬SAT φ`).
O que é conteúdo menor do que o nome sugere (não vazio):
- `o_codigo_e_a_maquina_de_leitura`: o truque da transposta [KNOWN]; cálculo 2×2 por `ext`/`simp`. O módulo diz isso (linha 58).
- `o_leitor_e_o_avesso_do_espelho`: é `o_espelho_conjuga_os_leitores` aplicado a `espelhoDoCodigo f` (prova de 4 linhas); a docstring e o item 9 o apresentam como segundo fato (F7).
- `sem_o_indice_o_espelho_nao_conjuga` e `o_mesmo_codigo_dois_vereditos`: instâncias únicas, provadas por `rfl`/computação (a segunda usa `decideSAT_da_clausula_vazia` e `decideSAT_da_formula_vazia`, do kernel). São contraexemplos legítimos, não universais; o item 10 diz «A lista `[[]]`…», certo, mas «O veredito é do par (código, leitor)» generaliza a partir de uma instância. Correção opcional: «Numa instância, o veredito depende do par (código, leitor).»
- `na_sombra_final_os_dois_leitores_se_opoem`: o conteúdo é a dicotomia «a sombra final é `[]` ou só tem cláusulas vazias» (herdada de `depois_de_todas_as_mortes_nao_resta_letra` e `a_fronteira_e_a_clausula_vazia`); os dois leitores se opõem por serem leituras de `[]` e de uma lista de vazias, e não custa dizer isso. Não prova que alguma máquina chegue à sombra final barato (e o texto não diz).
- `quem_decide_e_o_leitor` (citação): extensionalidade (F16).

---

## O que examinei
Texto integral do módulo; fala por bytes (601 B); `montar_prs_v419.py` l.76–86 e `grep -P` dos padrões sobre o módulo; `APedraDaMaquina.lean` (modelo de cabeçalho); no kernel selado: `Operador`, `AEscala` (365–400, 596–625, 1315–1345), `OLeitorDoPostoUm`, `OJDeTomitaNoVetorDeBell` (inteiro), `OLeitorAosParesEOPsibit`, `ABaseDeBellEmH4` (1–40, 195–230), `OPsibitEmH4`, `PontoDeContradicao`, `AMaquinaLeOProprioCodigo`, `OTeoremaDoLeitor`, `APonteAoTM2` (1–60), `AFronteiraNaLinguaClassica` (1–34), `ONomeEABordaDasMortas`, `OSentidoConstroiONome`, `OHabitanteDoNome` (trechos), `TGL/GravitonShadow.lean`; em `limpas`: `OPontoDeContradicaoComoOperador`, `Espelho418/ALeituraAntecipadaDoTraco`. Não abri as provas do módulo nem rodei compilador. A data de Haagerup 1975 e o enunciado exato de Cook 1971 vêm do meu conhecimento, não de fonte aberta nesta tarefa.
