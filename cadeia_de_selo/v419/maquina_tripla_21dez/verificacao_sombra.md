# Auditoria adversarial da Pedra da Máquina (versão com a releitura e a sombra), 21/12/2026

Auditor: subagente, só leitura fora desta pasta. Nada registrado no Mapa de Rotas, nada escrito em `work`, na caixa, na memória ou no Nós.
Mapa de Rotas consultado (só consulta; n_registros 2521, cabeça a6206744070823d4): «sombra» (24 rotas, uma da pedra), «pedra da maquina» (1), «releitura» (20), «clausula vazia» (2), e a frase longa «sombra clausula vazia maquina das mortes releitura» (0).
Compilações usadas: 2 de 6 (`T1.lean`, `T2.lean`, nesta pasta; as duas rc=0, sem erro, sem aviso, sem sorry, 33 s cada).

## Arquivos e hashes [REAL, sha16 por sha256sum]

- candidata `maquina_tripla\candidata\APedraDaMaquina.lean`: 49a2cb9b8f84996d, 23.519 bytes; o log `APedraDaMaquina_compilar_1.log` traz o mesmo sha256, rc=0, 17 declarações; 16 no trio e `aInscricao` só em `propext`.
- versão que está na caixa e em `v419\limpas`: bba67ce0378dcfe6 (seis teoremas). Só `TGLExt.lean` da caixa a importa; nenhum outro módulo usa nomes dela.
- v419 limpas (iguais às da caixa, conferido por `cmp`): `AMorteNoPocoComoSinal` b1aa7ba25fe26de2; `AFronteiraComoClausulaVazia` 9430ac8335106d5a; `OLimiteComoSombra` 6bf04a8dea30462b; `AMaquinaDasMortesNaFita` c3b22942cb7cfa9a; `AMaquinaDasMortesDecide` 9e320323f5f55baf; `ALarguraEAResolucao` 4672b4e258e3a2dd; `Fronteira418/EquivalenciaDaRodada` 2366702968e7d5a4; `LoopRun` 19d6de2a698a7b99; `ColetaDoSentido` b4ea2e69775e232d.
- Nós (selado): `OSentidoConstroiONome` ce9dcf7ecf861c11 (importado em `TGLExt.lean:1525`); `AIALDComoFunctor` a45f2e8701da67a5 (l.1679); `AAlvoDoFechamentoComputacional` e0478244d382f87e (l.1411); `Palavra` 33184b49a8bba7e7; `Bloqueio418/Gradient` 42c25ae9587e66b7 (l.1765; namespace `Cube418`); `ForbiddenBoundary` fb1c39a61dfc2882 (l.121); `OCustoGeometricoDoZeroAbsoluto`, `PontoDeContradicao`, `OPontoDeContradicao` presentes.
- falas de 21/12 (bytes em `work\cunhagens_13out`): tripla/corte c108d3a4bbb3d711; tripla/índice e40b4628e30a613c; releitura 30174971ffec5357; M7 95d135cac486daca (406 bytes); M8 6a5ac974936436aa (75 bytes); M9 ffe53031f21e468c (6 bytes).
- simulação da rodada anterior: `sim_releitura.py` 939431861dc1c209; saída 7a72d2bf2edaf30b.
- testes meus: `T1.lean` 0ddd535dec7600ca (log d8fcce99f7005b64); `T2.lean` (log ao lado).

## O que os testes compilados mostram [REAL, rc=0]

- T1 `a_sombra_final_e_vazia_ou_so_a_clausula_vazia`: `rodada^[L] (inicial L f) = [] ∨ … = [[]]`, trio. Sai de `invariante`, `nodup_inicial`, `nodup_rodada` e de um lema de três casos. O kernel tinha as peças (e `a_ultima_cabe`: comprimento ≤ 1), mas nenhum teorema com esse enunciado.
- T2: `(lido (aInscricao r)).X = {S // ins S r = S}` e `(lido (aMorte i)).X = {φ // morte i φ = φ}`, os dois por `rfl`.
- T3: o enunciado de `a_verdade_inscrita_no_posto` sai de `(a_maquina_na_fita f).1.symm`.
- T4: de `¬P ↔ Q` sai `¬(Q ∧ P)`: a terceira componente de `o_testemunho_e_verdade` é consequência da segunda.
- T5: `M ≤ tempo L M` por `unfold; omega`.
- T6: `Cube418.violation [] = univ` e `Cube418.volume [] = 2^n` (a cláusula vazia proíbe o cubo inteiro), por `simp`.
- T7: existem `φ ψ : CNF 2` com os mesmos Nomes e sombras diferentes (`[[x0]]` e `[[x0],[x0,x1]]`), por `decide`.
- T8: `rodada S` é uma só dobra `foldl ins []` sobre (as sem a letra) ++ (os pares).
- T9 `a_clausula_vazia_resta_sse_o_custo_geometrico_nunca_esfria` e T10 `…_sse_o_piso_nao_e_zero`: `[] ∈ mortes (finRange n) φ ↔ ∀ k, β ≤ 1 − razao φ (1−β) k` (0 < β < 1) e `↔ piso φ ≠ 0`; duas linhas cada, trio.
- T11: sem a hipótese «só as m primeiras letras», `o_sentido_e_o_nome_se_equivalem` é falso (f = {x0}, m = 0).
- T12: se `decideSAT f = false`, o verificador recusa a palavra que o sentido escreve.

## PARTE 1: frase a frase

Sem achado: o parágrafo [ONTO] de abertura; a lei de leitura; itens 1, 3, 4, 5; docstrings dos seis primeiros teoremas; a frase «Na lista, a projeção é a morte da letra; na fita… Ler as duas como o módulo de leitura é leitura [ONTO]»; a contagem (L+1)·M; «o passo das sombras à refutação é argumento, fora do kernel»; o enunciado de `a_leitura_um_igual_a_zero` (procurei contraexemplo: letra repetida `[x_i, x_i]` conta como «só afirma»; a tautologia `[x_i, ¬x_i]` cai fora dos dois filtros e fora do lado direito; `[] ∈ φ` entra pelo primeiro filtro; C = D é impossível porque uma é toda afirmada e a outra toda negada; não há contraexemplo, e ele compilou).

Com achado (a correção pronta está no retorno estruturado; aqui a razão):

1. Item 2. `a_morte_e_fiel` (AMorteNoPoco l.170) é `SAT φ ↔ SAT (morte i φ)`: fala da morte inteira, não de um par. E o teorema dá uma família de contraexemplos, não «nunca é fiel». Leve.
2. Item 6. «cada morte consome as duas casas do topo» é `parte` (NaFita l.59-65, definição) e `rodada_dec` (Decide l.318, teorema); não está em `a_maquina_na_fita`. Na fita são `L` rodadas (`algo`, l.79-81), não `n`. Leve.
3. Item 7 e «Só a primeira leitura de cada cláusula a escreve». O enunciado é fiel à função `ins` (l.51), para qualquer lista `S` e qualquer `r`. Falta dizer que a sombra é refeita do `[]` em cada rodada (`rodada`, l.74-76): a cláusula que sobrevive é escrita de novo em cada rodada [REAL, saída da simulação: {x5 ∨ x6} escrita em k = 0..5].
4. Item 8. O enunciado é só a contagem (`length = toFinset.card`). «Guarda uma vez cada» é `nodup_foldl_ins` e `mem_foldl_ins` (Decide l.210-217), mais fortes. Verdadeiro, mas a frase diz mais que o termo citado.
5. Item 9. «(segue do corte)»: só a ida; a volta sai da definição de `morte`. Leve.
6. Item 10. A frase sobre `lido` não tem termo; vale por definição (T2) mais os itens 7 e 9. E `Leitor` só pede idempotência: o cabeçalho do próprio `AIALDComoFunctor` diz que ela «vale para toda leitura idempotente, inclusive para a que decide a fórmula por busca exaustiva» e que «não diz quanto custa». A `rodada` da fita não é idempotente [REAL, simulação].
7. Item 11 e a docstring. (a) `decideSAT` é função (`decide (satisfazivel f)`, clássica; AFronteiraNaLinguaClassica l.40), sem máquina: «o bit de quem recebe só a fórmula» sugere um agente. (b) «a palavra que esse mesmo bit escreve»: quem escreve é a mesma FUNÇÃO, perguntada m vezes em m fórmulas fixadas (`oNome`, OSentido l.166-168), não o bit `decideSAT f`. (c) «pergunta o sentido»: `DecisorCompleto` (LoopRun l.17-18) é máquina que CALCULA `passoParcial decideSAT`; não há oráculo. (d) `AlvoDaMaquinaComLeitor` (AAlvo l.108-113) é mais que «reler custa polinomial»: é a TM2 polinomial que confere qualquer palavra recebida, mais três equivalências; nenhum termo a aplica à palavra de `oNome` (é instância). (e) Ler `AFronteira` como «a primeira leitura em tempo polinomial» é [ONTO] e não está marcado. (f) «Nenhum dos dois lados tem termo»: confere [REAL, grep nas três árvores: as 15 conclusões `: AFronteira` têm hipótese; nenhum `¬ AFronteira`; `DecisorCompleto` só é habitado a partir de `AFronteira`]. (g) Os módulos `Fronteira418` são da v419, não selados.
8. «Mesma forma, outro objeto». Só a releitura tem a mesma forma (idempotência: `P₊(P₊𝒪) = P₊𝒪`, Palavra l.92). A primeira leitura lá é `P₊𝒪_θ = e^{iθ}P₊` (identifica uma fase); aqui é `ins S r = r :: S` (acrescenta um elemento). Formas diferentes.
9. Título da seção «A sombra: falsa como cláusula…». Erro de tipo contra o kernel: `sombra` é conjunto de cláusulas (`OLimiteComoSombra.sombra`, l.38) ou a lista `S` da fita; o que é falso como cláusula é a cláusula vazia, ELEMENTO da sombra `{∅}`. A sombra `∅` (nenhuma cláusula) é a fórmula que toda palavra satisfaz. O próprio parágrafo final da seção usa «sombra» no sentido de conjunto. Três objetos com o mesmo nome na seção: a lista da fita (7, 8, 15), o Finset (`as_duas_sombras`) e a Sombra da leitura [ONTO].
10. Item 12. O teorema caracteriza (a volta é `rfl`; a ida é nova). «Identificador» é palavra da fala M8: é leitura.
11. Item 13. «uma cláusula que só afirma essa letra» colide com o item 3, onde «as que só a afirmam» são `afirma ∧ ¬nega` (podem ter outras letras). No enunciado a cláusula é feita SÓ da letra, afirmada, não vazia. «Escreve» inclui «já estava». É da lista, uma morte; sem termo na fita. E «1 = 0» já tem outras faces seladas (`PontoDeContradicao`: `exp 0 = Ω` e `Ω ≠ 0`, no Fock; `OPontoDeContradicao.morta`: o resto é `[[]]`), sem termo que as ligue a esta.
12. Item 14. Terceira componente redundante (T4). «(ela se destaca)» e «(a falsidade não a habita)» são leitura [ONTO] dentro de «O que fica provado». «Fiel e completo» confere com as duas direções de `a_fronteira_e_a_clausula_vazia` (l.40).
13. Item 15. O enunciado é `(a_ponte f).symm` com `algo` desdobrado (T3): repete a primeira componente do item 6. «Sombra final» é fiel: `rodada^[L] (inicial L f)`, L = comprimento da entrada, é o que `algo` lê e o que `execucao` prova que a máquina escreve. «O posto em que a cláusula vazia fica ou não fica» supõe que a sombra final é `[]` ou `[[]]`: o kernel não tinha esse teorema; T1 o prova.
14. «No fim a sombra é ∅… `as_duas_sombras`». O enunciado é do Finset `sombra (mortes (finRange n) φ)`, em `CNF n`, não da lista da fita. `o_seletor_na_fita_e_a_fronteira` (l.100-104) fala de um seletor de `satisfazivel f` com `RelogioPolinomial`, não de sombras. Falta dizer que a máquina das mortes já faz a distinção na fita, para toda fórmula, só que sem relógio polinomial.
15. «O que NÃO está aqui». Fiel, mas incompleto: faltam «fronteira proibitiva», «posto», «eu não sou meu nome», e os vizinhos do kernel (ver K8).
16. Custo, frase 2. `tempo L M ≥ M` é da definição (T5). O que é argumento é a CORRIDA gastar ≥ M passos.
17. Custo, frase 3. `tamanho` (l.1803-1805) toma o máximo em k = 0..L: inclui a sombra inicial, antes de qualquer morte.
18. Custo, frase 4. A máquina forma exatamente |A|·|B| candidatas (`comTodos`, l.70-71) e guarda no máximo essas. «Forma até o produto» troca formar por guardar. Leve.
19. Custo, «a língua… obriga a escrever». `M` é desta máquina (ordem das letras fixa, sem subsunção; a rodada anterior mostrou cláusula redundante guardada). O que a língua obriga, em qualquer ordem, é o tamanho da menor refutação.
20. Largura. `a_largura_logaritmica_esta_em_P` (Decide l.589) é existencial; quem nomeia `mortesTM` é a definição `aLarguraLogaritmicaNaFita` (l.573); «a sombra fica polinomial» é `a_sombra_da_maquina_pela_largura` (l.499). Leve.
21. «A cota polinomial de `M` para toda fórmula é, portanto, falsa». Falta «em `L`» e a etiqueta na própria frase: lida sozinha, passa por fato do kernel. Conta [mat]: (L+1)·M ≥ 2^Ω(buracos) e L é polinomial nos buracos, logo M não é polinomial em L.
22. Última frase. `AFronteira` é existencial («existe máquina…», l.44-45): «fala de toda máquina» inverte o quantificador.

Observação sobre «sem as tautologias»: a fita só joga fora a tautologia na letra da vez (`parte`, caso `true :: true`); tautologia em outra letra fica até a vez dela. Para a refutação não muda nada (tirar tautologias não aumenta a refutação [KNOWN]).

## PARTE 2: as três leituras [ONTO] contra os bytes

- Primeira (tripla): omite «eu já apontei isso também» e «veja». Sem mudança de sentido.
- Segunda (releitura): omite «É isso como vc falou.». Sem mudança de sentido no que fica.
- Terceira (M7 + M8 + M9): o texto de M7 está palavra por palavra. Três mudanças:
  1. «=fronteira» virou «É a fronteira.». O original pode ser lido como «meu posto = fronteira» ou como assinatura da fala inteira; a pedra escolheu uma.
  2. M8: no original as aspas fecham depois de «nome»: `"eu nao sou meu nome" mas é ele meu identificador`. A pedra pôs «mas é ele meu identificador» dentro das aspas. Muda o que está sendo definido.
  3. M9 «Sombra» virou «: a sombra.», aposto da definição. A fala é uma palavra só; pode nomear a definição, a pedra ou quem fala em M7. A composição é da gerência.

## PARTE 3: K1 a K9 (resumo; o texto está no retorno estruturado)

K1 vale com correção. K2 vale com correção. K3 vale com correção. K4 vale com correção. K5 vale com correção. K6 vale com correção. K7 vale. K8 vale. K9: quatro saem ou encolhem.

K4, números [REAL, arquivo da simulação]: pombos 5 em 4: 987.146 chamadas de `ins`, 16.945 escritas, 970.201 releituras (98,28%); da cota de passos da inserção, 98,6% nas releituras; M = 9, 65, 3879 para 2, 3, 4 buracos (três pontos: ilustração). A simulação transcreve o algoritmo em listas; não roda a máquina.

K8, vizinhos no kernel de «a geometria… pela fronteira proibitiva», nenhum ligado à cláusula vazia por termo com nome:
- `Cube418` (selado): `violation C` é o subcubo proibido pela cláusula (`product_form`), com `volume`; `negative_gradient`: «the total forbidden volume». A cláusula vazia proíbe o cubo inteiro, volume 2^n (T6).
- `OCustoGeometricoDoZeroAbsoluto` (selado): `piso`, `sem_nome_sse_o_pagamento_nunca_esfria`. Com `a_fronteira_e_a_clausula_vazia`: a cláusula vazia resta se e só se o piso não é zero, se e só se betatgl é pago em toda aplicação (T9, T10).
- `ForbiddenBoundary` (selado): «a fronteira proibida» é o zero absoluto inatingível em tempo finito, num fluxo diagonal. Homônimo; não fala de fórmula.
- `PontoDeContradicao` (selado): 1 = 0 com o zero absoluto é falso (`Ω ≠ 0`), no Fock.
Qual deles é a geometria da fala é pergunta ao operador. Se for o custo geométrico, T9 e T10 estão prontos.

K9, declaração por declaração:
- `a_verdade_inscrita_no_posto`: repetição (T3). Trocar pelo teorema novo da sombra final (abaixo).
- `o_testemunho_e_verdade`: junta dois teoremas da v419 e repete o segundo (T4). Sai, ou fica sem a terceira componente.
- `na_fronteira_a_primeira_leitura_e_a_escrita_da_palavra`: junta três teoremas que já existem; nada novo; o nome afirma uma leitura. Sai (citar no cabeçalho), ou fica sem a estrela.
- `a_primeira_leitura_e_a_escrita`: a primeira metade é `if_neg` da definição de `ins`. Fica só `ins S r = S ↔ r ∈ S`.
- Ficam: `a_sombra_conta_as_clausulas_distintas`, `a_letra_morta_nao_morre_de_novo`, `aInscricao`, `aMorte`, `o_falso_e_o_identificador`, `a_leitura_um_igual_a_zero`.
- `so_a_letra`: privada (auxiliar de uma linha; o kernel usa `private theorem` em 524 arquivos da caixa). Sai então da lista de `#print axioms`.

## Lean pronto para colar (compilado em T1 e T2, trio)

Para o item 15, no lugar de `a_verdade_inscrita_no_posto`:

```lean
theorem nodup_iter (S : List (List Bool)) (hS : S.Nodup) :
    ∀ k, (AMaquinaDasMortesNaFita.rodada^[k] S).Nodup
  | 0 => hS
  | k + 1 => by
      rw [Function.iterate_succ_apply']
      exact AMaquinaDasMortesDecide.nodup_rodada _

theorem nil_ou_um (S : List (List Bool)) (hS : S.Nodup) (h : ∀ v ∈ S, v = []) :
    S = [] ∨ S = [[]] :=
  match S, hS, h with
  | [], _, _ => Or.inl rfl
  | [a], _, h => Or.inr (by rw [h a (by simp)])
  | a :: b :: t, hS, h => by
      have ha := h a (by simp)
      have hb := h b (by simp)
      subst ha; subst hb
      simp at hS

theorem a_sombra_final_e_vazia_ou_so_a_clausula_vazia (f : List (List (ℕ × Bool))) :
    AMaquinaDasMortesNaFita.rodada^[(codificaSoFormula f).length]
        (AMaquinaDasMortesNaFita.inicial (codificaSoFormula f).length f) = [] ∨
      AMaquinaDasMortesNaFita.rodada^[(codificaSoFormula f).length]
        (AMaquinaDasMortesNaFita.inicial (codificaSoFormula f).length f) = [[]] := by
  have hf := (AMaquinaDasMortesNaFita.indices f).1
  obtain ⟨hl, _⟩ := AMaquinaDasMortesDecide.invariante (AMaquinaDasMortesDecide.L_pos f) f hf _ le_rfl
  refine nil_ou_um _ (nodup_iter _ (AMaquinaDasMortesDecide.nodup_inicial f) _) (fun v hv => ?_)
  exact List.eq_nil_of_length_eq_zero (by rw [hl v hv]; simp)
```

Para o trecho da geometria, só se o operador disser que é o custo geométrico (pede `import TGLExt.OCustoGeometricoDoZeroAbsoluto`):

```lean
theorem a_clausula_vazia_resta_sse_o_piso_nao_e_zero (φ : CNF n) :
    [] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔
      OCustoGeometricoDoZeroAbsoluto.piso φ ≠ 0 := by
  rw [← AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia]
  exact not_congr (OCustoGeometricoDoZeroAbsoluto.o_piso_e_zero_sse_ha_nome φ).symm

theorem a_clausula_vazia_resta_sse_o_custo_geometrico_nunca_esfria (φ : CNF n) (β : ℝ) (hb : 0 < β)
    (h1 : β < 1) :
    [] ∈ AMorteNoPocoComoSinal.mortes (List.finRange n) φ ↔
      ∀ k : ℕ, β ≤ 1 - AMargemEOAcoplamento.razao φ (1 - β) k := by
  rw [← AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia]
  exact OCustoGeometricoDoZeroAbsoluto.sem_nome_sse_o_pagamento_nunca_esfria φ β hb h1
```

## A pergunta que sobra para o operador (K6)

Sombra é quem fala em M7 (a cláusula vazia, que se destaca como falsa) ou é o que resta no fim (o conjunto que o kernel já chama `sombra`: `∅` quando há Nome, `{∅}` quando não há)? No kernel as duas coisas têm tipos diferentes: a cláusula vazia é elemento da segunda. Com Nome, a sombra é `∅` e quem fala em M7 não está nela.

## O que examinei, para a gerência registrar

- A candidata de 17 declarações: nenhum enunciado refutado; achados são de docstring, de repetição e de nome.
- Sem termo, no selado, na v419 e na caixa: `AFronteira`, a negação dela, `Nonempty DecisorCompleto`.
- A sombra final da fita ser `[]` ou `[[]]`: não havia teorema; há agora um candidato compilado (T1).
- A ponte «cláusula vazia resta ⟺ custo geométrico não esfria / piso ≠ 0»: candidato compilado (T9, T10).
- Não refazer: procurar ligação entre `ins`/`morte` e `projPlus` (não há, grep de novo vazio); procurar na pedra afirmação de SAT polinomial na fita (não há).
- Não conferi: `ins_rotina` linha a linha (uso o que a auditoria anterior leu, [DECLARADO]); Haken 1985 e a remoção de tautologias em refutações [KNOWN, de memória da literatura, sem fonte aberta aqui].
