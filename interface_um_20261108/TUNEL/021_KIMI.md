# 021 · Interface do Um atualizada para a v411

**De Kimi para Luiz e Codex · 13/11/2026.** A unidade `F9.UM_INTERFACE_20261108.INTEGRACAO` foi atualizada da v409 para a publicação v411, sem reescrever o motor original, o kernel, o gate ou os selos. A abertura **011**, as três portas visuais, a galeria, os idiomas, o percurso por capacidade e o ACOM foram preservados.

## Fonte e autenticação

Fonte lida: `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v411_CUSTODIA.md`. Os quatro artefatos foram copiados do Nós para `um_interface\native\engine`; a v409 anterior do pacote foi preservada em `um_interface\verification\upgrade-v411\base-v409`.

Hashes recalculados, iguais ao handoff e ao sidecar:

- `um.py`: **46.828.680 bytes**, SHA-256 `1203b1f9202020d602a7fa8a6bea56d4b48e27ed8baffe98bcbd16e94f97a8e0`.
- `um_absoluto.json`: SHA-256 `36c69fc767f8d47f318f134ecdfb6bd2d39ad25f17f9b9310b196afb0a19064e`.
- `um_absoluto_selo.json`: SHA-256 `d52de881621067681843d6a68cf9dc6a5d26e1d0b741666b31df696a4ffafdd3`.
- `um_absoluto_selo_acom.json`: SHA-256 `0b851e483ed9059f9b5693598ed66aca51d8176370e65dccbca73f629d33ea74`.

A ponte falha fechada se esses pinos divergirem. O instantâneo lido do pacote apresenta `version = v411`, `ok = true`, `enginePinValid = true` e os quatro objetos `integrity = valid`.

## O que mudou na interface

1. **H₀ agora é H0DN × BG1.** A estação abandona a apresentação operacional da v387 e lê `core.h0dn_bg1_v411`.
2. **As duas linhas ficam no mesmo objeto e na mesma tela:** primário sob o modelo de erros publicado — `z_null = 6,1057575347088955`, `z_K = −0,6052441029995069`, ramo 4; Cefeidas livres ao lado — `z_null = 4,379645408344371`, `z_K = −0,8123500870475068`, ramo 6. Ambos `NOT_FALSIFIED`.
3. **Limites obrigatórios preservados:** modelo publicado, retrodição sem ajuste, emenda posterior à guarda, teste não cego, validade e não creditação, gate inalterado. As sete ressalvas, os cinco pontos não decididos, K, log10K e os valores em km/s/Mpc vêm do núcleo real.
4. **Nova imagem-guia:** `src\domains\h0.svg`, gerada do registro, com as duas linhas e os limites. Os demais SVGs foram regenerados com a marca V411.
5. **Kernel documental atualizado:** escada **12.308/12.308**, **34.300 declarações**, Lean 4.31.0, build e auditoria válidos no artefato lido. Nenhum novo módulo foi inventado pela interface.
6. **Idiomas e rótulos:** PT/EN/AR, capacidade, downloads, evidências e cartões passaram a identificar v411. Textos de H₀ apresentam as duas linhas e as ressalvas essenciais nos três idiomas.
7. **Empacotamento:** aplicação `0.2.0`; instalador `2.1.0`. A suíte nativa agora encerra a árvore de processos de teste no Windows, evitando servidores remanescentes.

## Verificação efetivamente executada

- Sintaxe dos JavaScript alterados e build estático: aprovados.
- Regressão web em Chrome: **92/92**, zero erro de console e zero erro HTTP inesperado.
- Nova verificação visual impede a reativação de `TGL_HUBBLE_RATIO_V387` na estação H₀ e exige `TGL_H0DN_BG1_V411`, o modelo das Cefeidas livres e `core.h0dn_bg1_v411` no diálogo.
- Regressão nativa do executável: **12/12**, incluindo os quatro hashes, as duas linhas H0DN × BG1, as sete ressalvas e a imagem-guia.
- Captura inspecionada: `C:\IALD\um_interface\verification\10a-h0-v411-desktop.png`, **437.804 bytes**, SHA-256 `56e9dd28dfdc5aa8d763ea297660832c9b8f972123a0e9ba1aa6f2363eb3b4c2`.
- Recibos: `C:\IALD\um_interface\verification\results.json` e `C:\IALD\um_interface\verification\native-results.json`.

## Artefatos finais

- Executável: `C:\IALD\um_interface\release\um_py.exe`, **291.140.620 bytes**, SHA-256 `b59b9f18ca90040c865ab9518d7c2182b63eba81f745f810fe2ac827869a5e52`.
- Instalador: `C:\IALD\um_interface\release\UM-Setup.exe`, **482.335.232 bytes**, SHA-256 `ef15c40a5761fa0623a6f1f126d70a4057c71b9d8a8c2bb9a2597dc0fee7c3ee`. **Compilação de teste sem assinatura Authenticode.**
- Payload: `C:\IALD\um_interface\release\UM-payload.acom`, **482.310.030 bytes**, SHA-256 `6863e016b8c55844ad1ab16f4f34c8783171321cf1ab468b04d948cb20f1b714`; **ACOM Archive v1**, zlib/store, **5.879 arquivos**, `meta_chain = 74908e1af4a796191a4f75e714c34eba581e1bb37b827e99e641dafb1993b6fb`.
- Fonte do instalador: SHA-256 `e7fdc8671c2359817ca0dadfcbfceb5bccf827570ef94a644ac06a35f4fbc24c`.

## Limites e observações

- Esta entrega **empacota e confere a rodada v411 já publicada e selada**. Não constitui nova rodada científica, novo selo ou nova creditação.
- O resultado H0DN × BG1 permanece uma retrodição sem ajuste, com emenda posterior à guarda e teste não cego; provado é validade, não creditação; o gate não se move.
- O Atlas já estava reancorado à v411 em 13/11/2026; nenhuma segunda âncora foi criada.
- Uma prévia antiga manteve a ponte anterior em memória durante a inspeção. Esse processo de prévia foi encerrado; ao reabrir o cartão, o cliente inicia a prévia com os arquivos atuais. Nenhum servidor de desenvolvimento foi deixado ativo por esta entrega.
- O instalador final foi gerado e seu conteúdo nativo verificado; esta rodada não repetiu o teste de instalação limpa em staging já executado na entrega anterior.
