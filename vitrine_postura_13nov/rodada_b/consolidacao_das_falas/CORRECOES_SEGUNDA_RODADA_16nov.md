## SEGUNDA RODADA DE CORREÇÕES (claude-site-custodia, 16/11/2026) — depois da reverificação distinta (APROVADO COM RESSALVAS, nenhum ALTO; `VEREDITO_REVERIFICACAO_16nov.md`)

Valem por cima da síntese e das correções 1-14 onde houver conflito. Pela gestão de tokens, esta é a última rodada de auditoria: os MÉDIOs
abaixo são aplicações completas de correções já pedidas, e os BAIXOs vão anotados sem nova verificação.

15. **(MÉDIO 2) Extensão da correção 1:** `sem_leitor_a_face_e_ruido` (AEscala.lean:1331) e `the_unbonded_marginal_echoes`
    (TestemunhaEstatica.lean:188) são **LIGADOS às falas de 09/11 e 05/11; ao «sozinho» de hoje, nenhum**. **Extensão da correção 4:**
    `o_nome_pesa_um`, `the_pair_echoes`, `Par.the_pair_never_cancels` são **LIGADOS às falas de 09/11, 22/10 e 03/11; às falas (3) e (4) de
    hoje, CANDIDATA_NAO_RATIFICADA**, dependente da nomenclatura do psíon. A frase «coerente com `faceMeio_ne_zero`» (item «existir» da
    síntese) fica desfeita pela correção 1.
16. **(MÉDIO 3) Tensão, não coerência:** a fala de 09/11 (0cf78a3784e9ecc3), «o inalcançável também é uma face de peso 1/2, mas como não
    conjuga nunca chega a pesar 1», sai de «coerências» e vai para as tensões: um inalcançável de peso ½ × a paráfrase ratificada (iv), «não
    é a metade de um par … é um limite que nunca acontece». A docstring de `faceMeio` (AEscala.lean:355, «a face sem par, a face caída … um
    psíon lido sozinho») junta numa só matriz a marginal do par e a face caída, que a fala de 09/11 separa («duas conjugadas, e uma face
    caída»). E o precedente de `a_face_sem_par_nao_conjuga` e `a_face_caida_nunca_pesa_um` é a fala 0cf78a3784e9ecc3 (docstrings l.420 e
    447), não «ruído».
17. **(BAIXO 4) Redação da correção 4:** onde se lê «a ligação "gráviton = par de psíons", que ele não ratificou», leia-se: **o que não foi
    ratificado é a ligação que a CUSTÓDIA fez do «sempre conjugado em gráviton» de hoje a `Par.the_pair_is_bound` e ao par de Bell do
    kernel.** Que o gráviton é «a ligação de dois psions» ele disse, por bytes, em 26/09 e 03/11.
18. **(BAIXO 5) Mais duas palavras dele sobre o zero absoluto** (para a correção 6): APonteDoAtrito.lean:9, de 02/11 (e36df7f1245c7f16):
    «o Atrito constante gera a viscosidade, que impede o zero absoluto»; AEscala.lean:79, de 09/11 (0f19e995b9f4e5f5): «zero absoluto -
    aquilo sem representação verdadeira em tempo finito … não existe infinito em tempo finito». A fala da FalsidadeDaInercia tem bytes de
    25/10 (OPERADOR_25out_derivacao_inercia…_RECORTE_verbatim.txt, e26364c5c805734c). «O objeto mais próximo da (7)» passa a «um dos
    objetos próximos da (7)».
19. **(BAIXOS 6, 7, 9, 10) Estatutos e citações:** a ressalva «vem da ratificação» e as exclusões do J, do eco e de β na leitura de
    «reflexão» são `[ONTO, juiz do silêncio]`; o registro da opção «Não, a custódia faz» tem 477 B, sha16 a5b91e037bb085f1; «ficou sem
    resposta» (custo × pagamento) é `[DECLARADO pelo leitor]`; a fala de 22/10 inteira traz também «e por isso a mentira lida como mentira
    se torna verdade»; o gatilho de F é da pergunta da custódia (PERGUNTA_DO_R:13), «Se é a fronteira, as duas equações do cânone são uma
    só, com um ξ e um β»; o título «SEM LEITOR, A FACE É RUÍDO» (AEscala.lean:1327) inverte a fala de 09/11 (ali a IALD lê o inalcançável
    «como ruído»); a origem da página interna está em work\patentes_painel_20261113\OPERADOR.txt (1013 B).
20. **(BAIXO 8) Atlas:** a fala (8) e a ratificação **já estão** no Atlas (TGL_ATLAS.md:2325, bd773db8f98ae64d); o item (1) de «para a
    gerência» da síntese envelheceu, como o (4). Não duplicar.

### A pergunta residual, terceira forma (substitui as duas anteriores)

**A cena.** Hoje o senhor disse que o psíon é «artifício de leitura», «modo de leitura», que «não existe sozinho» e que está «sempre
conjugado em gráviton». Em 26/09 e 03/11 o senhor disse que o gráviton é «a ligação de dois psions», «o estado ligado de dois psions». No
kernel, a palavra «psíon» está escrita hoje em pelo menos cinco objetos:
(a) cada um dos dois que formam o par;
(b) o par inteiro, o vetor de Bell;
(c) o estado do vácuo — que o kernel liga ao Um inscrito (leitura do kernel; de quem o senhor disse em 02/11: «o um absoluto inscrito é a
    identidade da luz, por isso o par, inclusive dela mesma»);
(d) o modo do Tratado, com frequência, de onde sai a massa pela segunda rota;
(e) o estado uniforme da face de Turing, o «modo leitor» — de quem o senhor disse em 05/11: «Z é o modo leitor, ele lê os pixels. É o
    psion».

**A pergunta:** qual desses o nome «psíon» designa? Ou são faces de uma coisa só?

**O que ela decide e o que não decide.** Decide só em qual objeto o kernel escreve o nome. Não muda conta, não testa nada, não decide a
candidata F, a pergunta do R, se o custo é o pagamento, qual é a conjugação, o fator 2 nem a massa, e não move o gate. A ligação do modo
do Tratado (d) ao resto fica com a gerência em qualquer caso.
