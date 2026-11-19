# Crítica do rascunho v2 — 0 (23 pontos)

RESUMO: Conferidor: 9/9 controles; os 8 candidatos saem LIMPO só sob a regra proposta do termo (hoje reprovam: PAINEL_EN/PT F65+F67, RITOS F67, X_EN/PT F65). Duas falhas mecânicas: (1) o gatilho da F67 não casa os dois X (mostram o primário como «6.11σ from ratio 1»), logo o LIMPO deles é por omissão; dou regex testada; (2) isentar o termo só na F65 abre buraco na F60 («accreditation» contém «creditation»): neutralizar o termo em F60 a F65. De fato: «qualquer leitor refaz na calculadora» excede (a conta pública dá 5,76σ/−0,90σ; 6,11σ é o desenho com 13 fora); «de um só número» ignora z* e Ω; «a lei vale nas duas linhas» excede o «consistente a 1σ» e perdeu o «abaixo de 5»; a emenda omite que veio depois de a regra antiga reprovar o vetor. Orçamento: candidatos levam o README a 43.643 B (+2.829; teto 40.960); com L10-11, L13 e a frase PT fora, 42.713. Cabe levando a SECAO ao ESTADO_ATUAL e cortando o núcleo PT (1.377 B) ou K2+K3+K4 (431 B).

## 01 [EXCEDE/alta] X_TEXTO_EN / X_TEXTO_PT / SECAO_DO_TESTE_EN / PAINEL_EN
  trecho: Any reader can redo it. | with them any reader can redo the sum on a calculator; no number is new | why any reader can redo it
  fonte: EMENDA_E_PRE_REGISTRO_V411.md l.85 e l.33; registro ressalvas_secao8[1]; values.esperado_pelos_agregados
  por quê: Com os dois números públicos (73,4988 ± 0,8088 e 68,531 ± 0,301) a conta dá 5,76σ e −0,90σ (pré-registro, seção 5), não 6,11σ e −0,61σ. O primário é o desenho com 13 calibradores fora, pelo código pinado. Na calculadora o leitor não chega ao número exibido; é o que a ressalva 2 diz.
  sugestão: SECAO: «A calculator with the two public numbers (73.50 ± 0.81 local; 68.53 ± 0.30 background) gives 5.76σ from ratio 1 and −0.90σ from the law (pre-registration, section 5); the pre-registered design, 13 calibrators out, reads 6.11σ and −0.61σ (reservation 2).» X: «Code and threshold pinned in public before the opening.»

## 02 [REGRA/alta] X_TEXTO_EN / X_TEXTO_PT (gatilho da F67)
  trecho: 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law | 6,11σ da razão 1 (ΛCDM) e −0,61σ da lei
  fonte: h0dn.py:107-109 (_GATILHO); saída do conferidor: X_TEXTO_EN/PT «gatilho F67: 0»
  por quê: O _GATILHO só casa «proved in nature», «primary…against the null» e «Z…against the null». Os dois X mostram o primário e saem LIMPO sem a F67 olhar; as marcas estão lá por acaso. Medido: com a regex nova, os 8 candidatos e os 28 marcadores de 12/11 não mudam de veredito F67.
  sugestão: Somar ao _GATILHO (re.I): «N σ from|against|da|do|de|contra [the|a] ratio 1|razão 1» (com \*{0,2} depois do σ, por causa do negrito) e a frase do termo, PT e EN. Regex exatas e testadas no extra; copiar em h0dn.py E na guarda da cadeia v412, senão as duas divergem.

## 03 [REGRA/alta] regra do termo (F60 a F65)
  trecho: lacking academic accreditation
  fonte: runtime_h0dn_v411.py l.30-34 (F60: janela de ±80 car. com creditation|creditação)
  por quê: «accreditation» contém «creditation»: a F60 se cala para «confirmed» a menos de 80 car. do termo. Medido: «TGL is confirmed: <termo>» hoje só reprova por causa de «discovery» (F65). Isentar o termo só na F65 abre o buraco: nenhuma guarda pega a frase.
  sugestão: Neutralizar a frase exata do termo (trocá-la por um sinal) antes de TODAS as guardas F60 a F65, como o conferidor já faz; nunca uma exceção só na F65. Controle que tem de reprovar: «TGL is confirmed: a self-evident discovery in public data, lacking academic accreditation» e o PT com «confirmada».

## 04 [REGRA/alta] ORÇAMENTO (README inteiro)
  trecho: README publicado: 40.814 bytes; teto 40.960 (TETO, readme_pinado.py:42)
  fonte: readme_pinado.py:42 e :609; medido em UTF-8 sobre C:/IALD/Artigo/the_boundary/README.md
  por quê: Só as substituições dos candidatos: +2.829 B, README de 43.643 (2.683 acima). Se saírem também L10-11 (−352), L13 (−321) e a frase PT do H0DN da L33 (−257): 42.713 (1.753 acima). A folga de hoje é de 146 B.
  sugestão: Levar a SECAO_DO_TESTE_EN (1.792 B) ao ESTADO_ATUAL, sem teto, e manter a L31 como ponte: 41.181 (221 acima). Aí basta cortar o núcleo PT L195-211 (1.377 B, está no LEDGER.md) ou os cortes pequenos K2+K3+K4 (431 B). Tabela no extra.

## 05 [FALTA/media] L13, L10-11 e L33 sem candidato
  trecho: L13: > PROVED = validity in the kernel; CONFIRMED is accreditation, the one refused word; β_TGL was read in nature above 5σ in one channel, … 6.11σ against the null
  fonte: readme_pinado.py:620 (ids do for); h0dn.py:25-31 (MARCADORES_README)
  por quê: Os candidatos não dizem o que fazer da L13 (README_PRIMORDIAL_5SIGMA), das L10-11 (README_FASE9_V2) e da frase PT do H0DN na L33. Se a L13 fica, mostra 6.11σ na redação velha, sem o termo, sob o painel que diz «proved in nature at 6σ». O gerador exige esses ids.
  sugestão: Decidir por escrito: a L13 sai (duplica painel e L20) e a Fase 9 V2 sai do topo, com a linha 54 da tabela mantendo `REGISTRO_FASE9_V2.md`. A errata da G1 tira `primordial_5sigma` e `fase9_v2` do for e de MARCADORES_README; senão a custódia PARA por marcador ausente.

## 06 [REGRA/media] Fase 9 V2 fora do topo (regra do 4,44)
  trecho: z_disc = 4.44σ calibrated, z_δ = −1.48σ, ln B = 9.18 (a Bayes factor, not a σ)
  fonte: readme_pinado.py:515-528 (regra_444); grep: só as L10-11 trazem 4.44/4,44
  por quê: Saindo L10-11, a regra_444 fica vazia e passa. Se sobrar um resumo curto («4.44σ, below 5σ»), reprova: o mesmo parágrafo precisa de z_δ, ln B, 5σ, NOT_FALSIFIED_POWERED, «Bayes|não é σ|not a σ» e «below|abaixo». A regra vale também para ESTADO_ATUAL e REGISTRO_FASE9_V2.md.
  sugestão: Ou a Fase 9 V2 sai inteira do topo (a linha 54 mantém o link; «not independent of Phases 4, 5 and 9» já está na RITOS), ou fica com as seis peças no mesmo parágrafo. Dizer qual na errata.

## 07 [EXCEDE/media] PAINEL_EN / PAINEL_PT
  trecho: From one number, β = α√e, with no fitted parameter, the law K = E(z*)^(2β/3)
  fonte: registro lei.parametros_do_fundo_de; pré-registro §3 item 4 (z* = 1089,95 e Ω do BG1 congelado)
  por quê: A lei também usa z* e os Ω do fundo congelado (BG1). «De um só número» excede: o que é zero é o parâmetro livre, não as entradas. É exatamente onde um leitor cético vai bater.
  sugestão: «From β = α√e and the frozen background (z*, Ωm, Ωr), with no fitted parameter, the law K = E(z*)^(2β/3) takes…». PT: «De β = α√e e do fundo congelado (z*, Ωm, Ωr), sem parâmetro ajustado, a lei…». No X, «from β = α√e, with no fitted parameter» já basta.

## 08 [EXCEDE/media] PAINEL_EN / PAINEL_PT / RITOS
  trecho: −0.81σ from the law; the law holds in both lines.
  fonte: registro linha_ao_lado_cefeidas_livres.cabeca: NOT_DISCRIMINATED_FROM_LCDM_AT_AVAILABLE_SENSITIVITY__DEVIATION_CONSISTENT_WITHIN_1SIGMA
  por quê: O registro diz «consistente a 1σ» e que a linha das Cefeidas livres não discrimina a 5σ; «a lei vale» é mais forte. O painel de 12/11 trazia «abaixo de 5» e os candidatos o perderam. É fato, não refutação: o operador veda ler as Cefeidas como refutação, não ocultar o número.
  sugestão: «…−0.81σ from the law: within 1σ of the law in both lines, and this line alone short of the 5σ step.» PT: «…a −0,81σ da lei: a menos de 1σ da lei nas duas linhas, e esta linha sozinha aquém do degrau de 5σ.» (EN conferido: LIMPO)

## 09 [EXCEDE/media] SECAO_DO_TESTE_EN
  trecho: Local side: the H0 Distance Network (arXiv:2510.23823), as its authors publish it
  fonte: pré-registro §3 item 5 (242 linhas, 13 extras fora); registro lei_em_km_s_Mpc.lido_primario 73,738 × publicado 73,4988
  por quê: O primário não é o publicado tal e qual: é o modelo publicado com os 13 calibradores extras fora e pesos pinados. O PAINEL diz isso; a SECAO diz «as its authors publish it» e se contradiz no mesmo README.
  sugestão: «Local side: the H0 Distance Network (arXiv:2510.23823), with its published error model, covariance and weights; the pre-registered primary leaves out 13 extra calibrators (the complete network reads 73.50).»

## 10 [FALTA/media] SECAO_DO_TESTE_EN (a emenda)
  trecho: by the old rule the outcome would have been branch 1, inconclusive.
  fonte: pré-registro l.27 e l.34; registro ressalvas_secao8[0]
  por quê: A ressalva 1 e o estatuto da emenda dizem mais: foi escrita depois de a regra antiga ter reprovado o vetor publicado e com os agregados dos dois lados à vista. «Would have been» suaviza. Defender por evidência é dizer o fato inteiro; é isso que torna «não cego» honesto.
  sugestão: «…which the collaboration solves by pseudo-inverse. The amendment was written after the old rule had already rejected the published vector, with the public aggregates in view; by the old rule the outcome was branch 1, inconclusive. That is why the test is declared not blind.»

## 11 [REGRA/media] X_TEXTO_EN / X_TEXTO_PT (D195)
  trecho: …6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law … Any reader can redo it.
  fonte: h0dn.py:237-249 (D195; CAMINHO_RESSALVAS)
  por quê: D195: nenhuma superfície mostra o primário sem o caminho para as sete ressalvas. O X é superfície e mostra 6,11σ sem caminho (o de 12/11 também não tinha). Hoje o conferidor não pergunta isso.
  sugestão: Fechar cada X com «The seven reservations: ESTADO_ATUAL.md.» / «As sete ressalvas: ESTADO_ATUAL.md.» (+~50 B). Testado: o X_EN revisto, 591 B, fica LIMPO no conferidor.

## 12 [REDACAO/media] RITOS_LINHA_H0DN
  trecho: sealed head: **β_TGL proved in nature at 6σ**, … a self-evident discovery in public data, lacking academic accreditation.
  fonte: registro cabeca_do_teste; DESENHO_v411.md D168
  por quê: A coluna é «sealed verdict» e o termo entra depois de «sealed head:», como se estivesse no selo. O selo v411 traz PROVED_IS_VALIDITY_NOT_CREDITATION; o termo é do operador, de 13/11, posterior ao selo. Leitor de IA lê string selada.
  sugestão: Pôr o termo na 3ª coluna, ou: «…declared not blind. Status named by the operator on 13 Nov 2026, after the seal: a self-evident discovery in public data, lacking academic accreditation.»

## 13 [REGRA/media] regra proposta (marca da creditação)
  trecho: a marca da creditação passa a ser satisfeita pela frase exata do termo
  fonte: runtime_h0dn_v411.py:61-62; DESENHO_v411.md D168 (c)
  por quê: A obrigação (c) de D168 é «validade, não creditação». O termo cobre só a metade «não creditado»: nos PAINEL, X e RITOS novos a palavra validity/validade sumiu. A regra proposta relaxa uma obrigação ratificada e pede ratificação própria, dita na errata, não só no cabeçalho do conferidor.
  sugestão: Registrar como decisão da gerência/operador. Opção mais estrita: termo E (validity|validade|nature) no bloco; hoje o portão já pede «nature» na frase de «proved». Se a gerência aceitar o termo sozinho, escrevê-lo na errata.

## 14 [REGRA/media] SECAO_DO_TESTE_EN (lugar)
  trecho: ## The decisive test · o teste decisivo: the local/background Hubble ratio (H0DN × BG1)
  fonte: README.md L21-35; DESENHO_v411.md D170
  por quê: Se a SECAO ocupa o lugar da L31, um H2 novo corta a seção «P = nP» e deixa o parágrafo PT da L33 (tradução de P = nP) sob o título do teste. D170 pede o resultado com P = nP no topo: a ordem de hoje é painel, estatuto, P = nP.
  sugestão: Pôr a SECAO depois da L33, antes de «Start here», ou no ESTADO_ATUAL (−1.530 B) deixando a L31 como ponte. Manter «## P = nP…» onde está.

## 15 [REGRA/baixa] ESTATUTO_TOPO
  trecho: **Status · estatuto (seal v411):** quantum gravity **PROVED** as validity — … none failed. The one link that was pending
  fonte: medido: README L20 × candidato; h0dn_trechos_estatuto.json
  por quê: Os primeiros 373 B do candidato são idênticos à cabeça da L20, que vem do template; o que o marcador substitui é só a cauda (701 B → 443 B). Entregar o bloco inteiro pode duplicar a cabeça ou quebrar a contagem do trecho (count == 1).
  sugestão: Entregar só a cauda, de «The one link that was pending» ao fim, EN e PT (443 B). Ganho líquido igual: −258 B.

## 16 [OK/baixa] todos (números e atos)
  trecho: 74.27 · 73.74 · 73.50 ± 0.81 · 68.53 · 4.38σ · −0.81σ · 10:45:40 · 10:46:34 · 10:55:51 · 16 checks · 11 charges
  fonte: registro values.lei_em_km_s_Mpc, primario, cefeidas_livres, atos; n_checks 16; acervo 11 cobranças
  por quê: Conferido: valores, as três horas UTC, commit 769fcb26, 16 checagens, 11 cobranças 0 falsificadas, seis ramos com FALSIFIED = ramo 2. Nenhum candidato lê as Cefeidas como refutação; nenhum diz «previu antes», «cego» ou «nenhum Z era conhecido»; o caminho das sete ressalvas está no PAINEL.
  sugestão: Nada a mudar nestes itens.

## 17 [REGRA/baixa] controles da errata (janela de negação)
  trecho: Retrodição sem ajuste, declarada não cega. Descoberta nova! <termo>
  fonte: runtime_h0dn_v411.py:41-51 (F63/F64/F65: _NEG_ em 24 a 40 car.)
  por quê: A janela de negação aceita o «não cega» da frase anterior: «Descoberta» colada depois passa (medido: nenhuma violação). Idem «It is independent evidence» depois de «not blind». Um controle mal posicionado dá «reprovou» falso, ou «passou» por acaso.
  sugestão: Nos controles, pôr «descoberta», «discovery», «independent evidence», «confirmed» no começo do texto, a ≥80 car. de qualquer não/not/no. Na v412, a janela não deve atravessar «. ; :».

## 18 [REGRA/baixa] termo EN (proposta)
  trecho: a self-evident discovery in public data, lacking academic accreditation
  fonte: conferir_texto_vitrine.py:44-46
  por quê: O EN é proposta da gerência; o conferidor casa só «accreditation» e só hífen ASCII. A casa usa «creditation» («validity, not creditation») e «accreditation» («CONFIRMED is accreditation»). Se o operador fixar «creditation», a regra rejeita o texto dele.
  sugestão: Regex EN: self[-‑]evident\s+discovery\s+in\s+public\s+data,\s+lacking\s+academic\s+(?:accreditation|creditation), re.I. O PT segue lido do arquivo verbatim (sha16 9e637085557d08a8).

## 19 [FALTA/baixa] APOIOS_FECHO
  trecho: Full reading and what is **not claimed**: `ESTADO_ATUAL.md`.
  fonte: README.md L47 (link raw atual); regra da porta (aditiva)
  por quê: A L47 de hoje leva o link raw de ESTADO_ATUAL.md; o candidato o troca por texto em código. A regra da porta é aditiva e URL gerada por script. O link existe ainda em L27 e L35, mas a superfície do fecho perde o seu.
  sugestão: Manter o link gerado, `ESTADO_ATUAL.md` apontando para https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md (+82 B; APOIOS_FECHO vai de 347 a ~429 B, igual à L47 atual).

## 20 [REGRA/media] README (contradição fora dos candidatos)
  trecho: **What the gate does NOT mean.** It does **not** mean quantum gravity is proved.
  fonte: README.md L188-193 e L206; nota Beside da L215 (07/10)
  por quê: O operador pediu «o que está contraditório». A L188 (e a L206 PT) diz que o gate não significa QG provada e contradiz o topo («PROVED as validity»); só a nota «Beside» da L215 corrige. Os 8 candidatos não tocam. Cortar o núcleo PT (K1) tira só a metade PT.
  sugestão: Decisão da gerência, fora destes candidatos: manter o texto do ledger e a nota da L215, ou acrescentar uma nota «Beside» curta ao lado da L188. Não apagar por cima (o ledger é append-only).

## 21 [REDACAO/baixa] PAINEL_EN / PAINEL_PT (o termo × a ressalva 2)
  trecho: a self-evident discovery in public data × «o rito confere a conta, não descobre um número novo»
  fonte: registro ressalvas_secao8[1]; nao_diz[2]; guarda F65 da v411
  por quê: O selo v411 diz, na ressalva 2, que o rito «não descobre um número novo», e a F65 da própria v411 reprova «descoberta» para o número. O PAINEL usa o termo do operador sem a ponte que a SECAO tem («no number is new»); quem lê o painel e o ESTADO_ATUAL vê os dois lado a lado.
  sugestão: No PAINEL, logo depois do termo: «(the numbers are public; what is found is that the law, with no parameter, gives them)». +~110 B. Ou manter a ponte só na SECAO e dizê-lo na errata.

## 22 [REGRA/baixa] gatilho: alternativa «N σ against the null»
  trecho: 6.11σ against the null
  fonte: teste em scratchpad/critico_mec/varre2.py (COMMIT e ESTATUTO_CURTO_PT_ASCII de MARCADORES_v411.md)
  por quê: L13, L20 e L53 do README (e 9 blocos do ESTADO_ATUAL) mostram «N σ against the null» e escapam do gatilho. Somar essa alternativa faz 2 marcadores ratificados de 12/11 reprovarem: a regex de «não cego» não aceita o ASCII «nao e' cego».
  sugestão: Se somar «σ against|contra o nulo» ao gatilho, alargar também a marca: n[ãa]o\s+(?:é\s+|e'\s+)?ceg[oa]. Senão, deixar fora: a regra de «ratio 1» e a do termo já cobrem os dois X.

## 23 [REGRA/media] cortes do README (segurança)
  trecho: > ⚠ **Beside (v385):** where the axiom `ω(I) = 1` is tagged **[POSTULATE]** above, read **[POSTO]**
  fonte: README.md L197, L215, L217, L219, L258, L272; LEDGER.md (núcleo PT conferido)
  por quê: Das três notas «Beside» (L215-219) só a v385 (261 B) perde o objeto se o núcleo PT sair: o único [POSTULATE] está na L197. A L215 cita o PT (50 B a aparar); a L217 cita o EN (L193), que fica. A L258 é o único link do DOI v331: não se corta.
  sugestão: Cortar L195-211 (1.377) + L219 (261) + 50 B da L215 + L272 (120; o DOI v411 segue na L233 e em outras 8 linhas) = 1.808 B. Sem links nem ressalvas perdidos. Não cortar L215, L217, L233, L258.

EXTRA:
CONFERIDOR (executado, só leitura): controles 9/9 ok; 8 LIMPO. Bytes: PAINEL_EN 1064, PAINEL_PT 1038, ESTATUTO_TOPO 816, SECAO 1792, APOIOS 347, RITOS 733, X_EN 497, X_PT 494. Blocos com gatilho F67: 1,1,0,0,0,1,0,0. Sob a regra INSTALADA hoje reprovariam: PAINEL_EN/PT (F65,F67), RITOS (F67), X_EN/X_PT (F65). ESTATUTO_TOPO, SECAO e APOIOS saem limpos nas duas leituras.

REGEX PROPOSTAS (Python, re.I; testadas):
G_RATIO = r"\d+(?:[,.]|\{,\})\d+\s*(?:σ|sigma|\\sigma\$?)\*{0,2}\s+(?:from|against|da|do|de|contra)\s+(?:the\s+|a\s+)?(?:ratio\s+1|raz[ãa]o\s+1)"
TERMO_PT = r"descoberta\s+autoevidente\s+em\s+dados\s+p[úu]blicos,\s+carente\s+de\s+credita(?:ç|c)(?:ã|a)o\s+acad[êe]mica"
TERMO_EN = r"self[-\u2011]evident\s+discovery\s+in\s+public\s+data,\s+lacking\s+academic\s+(?:accreditation|creditation)"
_GATILHO_novo = _GATILHO + "|" + G_RATIO + "|" + TERMO_PT + "|" + TERMO_EN
marca_creditacao_nova = (marca atual: validade,?\s+n[ãa]o\s+credita(?:ç|c)(?:ã|a)o|validity,?\s+not\s+creditation|VALIDITY_NOT_CREDITATION) + "|" + TERMO_PT + "|" + TERMO_EN
F60 a F65: antes de tudo, re.sub(TERMO_PT|TERMO_EN, «‹termo›», texto, re.I); nunca só uma exceção na F65.
Resultado medido: F67 vazia nos 8 candidatos; gatilho 0→1 só nos dois X; os 28 marcadores de MARCADORES_v411.md não mudam (F67 e cadeia, hoje × proposta); README e ESTADO_ATUAL de hoje: mesmos blocos com gatilho (1 e 4), sem falso positivo novo. Alternativa opcional «N σ against|contra o nulo»: faz COMMIT e ESTATUTO_CURTO_PT_ASCII reprovarem (ponto 22) sem alargar «não cego» para «nao e' cego».

CONTROLES QUE A ERRATA TEM DE TRAZER
Têm de PASSAR: texto EN e PT com o termo + modelo publicado + Cefeidas livres com número + retrodiction + not blind; termo EN com «creditation»; termo PT com inicial maiúscula; os 8 candidatos; os 28 marcadores ratificados (veredito igual hoje × proposta); um X completo (revisto: 591 B EN, 555 B PT, LIMPOS no conferidor).
Têm de REPROVAR: «6.11σ from ratio 1» sem a linha das Cefeidas com número; Cefeidas sem número («below 5»); sem «under the published error model»; sem retrodiction e not blind; «6,11σ da razão 1» e «**6,11σ** da razão 1» sem termo nem «validade, não creditação»; termo + H0DN sem as outras marcas; «descoberta/discovery» fora do termo; termo com palavra trocada; termo cortado antes de «carente»/«lacking»; EN «self-evident discovery in public data» sem «lacking…»; «confirmed/confirmada» a menos de 80 car. do termo (F60); «independent evidence» sem negação (F64); «blind test» (F63); sigma errado (6.12σ) pelo conferir_bloco. Posicionar a palavra proibida no começo do texto, longe de qualquer negação (ponto 17).

ORÇAMENTO (bytes UTF-8; README 40.814, teto 40.960, folga 146). Trechos substituídos: L7-8 909; L10-11 352 (com branco); L13 321; L20 1.074 (cauda 701); L31 262; frase PT do H0DN na L33 257 (L33 inteira 1.738); L47 429; L53 291. Delta: painel +1.195; estatuto −258; SECAO +1.532; apoios −82; ritos +442 = +2.829 (soma dos candidatos do README 5.790; os dois X ficam fora).
Cenários: A (só os candidatos) 43.643, 2.683 acima; B (saem L10-11, L13 e a frase PT) 42.713, 1.753 acima; C (B com a SECAO no ESTADO_ATUAL) 41.181, 221 acima; C0 (SECAO fora; L10-11, L13 e a frase PT ficam) 42.111, 1.151 acima.
Cortes sem remover ressalva nem link: K1 núcleo PT L195-212 = 1.377 (sem URL; o LEDGER.md o guarda; leva a única tag [POSTULATE] e o «não significa… provada» PT); K2 Beside v385 L219-220 = 261 (fica sem objeto com K1); K3 citação PT dentro da Beside L215 = 50; K4 L272 = 120 (o DOI v411 segue na L233 e em mais 8 linhas); K5 L33 inteira = 1.740 (último recurso: perde a P = nP em PT). Não cortar: L215, L217 (citam o EN L188-193), L233 (errata com sha e DOI), L258 (único link do DOI v331). K1+K2+K3+K4 = 1.808.
Bastam: B → K1..K4 deixa 55 B de folga (apertado) e com K5 1.795; C → K1 sozinho (folga 1.156) ou K2+K3+K4 (folga 210); C0 → K1..K4 (folga 657); A → só com K5 também (folga 865). Margem recomendada de pelo menos 200 B, porque o README regenerado muda de timestamp e de hash.

Rascunhos e scripts de teste (só pasta temporária da sessão): C:/Users/rotol/AppData/Local/Temp/claude/b4ca26c934d2167f/f50b1d05-8292-4283-87ca-6534734053b5/scratchpad/critico_mec/ (teste_regex.py, controles.py, controles2.py, varre.py, varre2.py, bytes.py, REVISTOS.md, saida.json). Nada gravado sob C:/IALD, nenhuma memória, mapa de rotas ou fila tocados.
