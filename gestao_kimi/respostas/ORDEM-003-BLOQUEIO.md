# ORDEM-003 — BLOQUEIO

- ação: `fechar_ramos_decide_pivo`
- módulo: `ACorrecaoDaEscalonadora`
- revisão: `4`
- ordem sha256: `07928c0412d35e3d86a5642e65597442d73a0b6645d994f694bdf9e23913d187`
- motivo: `PINNED_BRANCH_CONFIG_ARITY_MISMATCH`
- estado: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-003.json`

## Medida / erro integral

````text
PREFLIGHT: revisão 4 / CLEAR_REFINEMENT / action_version=ordem003-r4-v415-auxval-contract; recibo=C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-003-preflight-v415.json; sha256=a65578db689655405d68769dbda9fe62d5bddbd30154c8a01766c64114545dfc.
BLOQUEIO MEDIDO: PINNED_BRANCH_CONFIG_ARITY_MISMATCH.
ASSINATURA: aConfigE l v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr; 18 listas depois de l,v.
CONTRATOS PINADOS: ramo_decidePivo_some e ramo_decidePivo_none fornecem 19 listas; a posição 19 é a última lista vazia []. ORDEM-003-tipos.txt linhas 22 e 38.
CONSEQUÊNCIA: remover [] altera os enunciados e invalida os pins efd65d6fa2201e442be53a5fbfb501a1216deda5528bac099e7af79426be5096 e 84247512e3fada5ed94f6ceffc3c3b6f67630aa21eb93e902f33202eb53776d6.
SONDA: C:\IALD\Central de Patentes\work\gestao_kimi\estado\sondas\ORDEM-003-r4-aridade.lean; sha256=45a497d6debf69f4f2c114016d58f0c4e57560feb05738f600c747e262b64626; rc=1; sorry_na_fonte=false; axioma/opaque/unsafe_novo_na_fonte=false.
LOG INTEGRAL: C:\IALD\Central de Patentes\work\gestao_kimi\estado\sondas\ORDEM-003-r4-aridade.log; sha256=b41764ad0f96b8a5c519b8049955143823d91455bd762530ba58a2f92c48f27e.
RECIBO: C:\IALD\Central de Patentes\work\gestao_kimi\estado\sondas\ORDEM-003-r4-aridade.json; sha256=b153bc396c717e782bdc7debbbccaf8b3c1800c66e2601cf32261bf2f0a9cf1e.
REVISÃO INDEPENDENTE: PASS; C:\IALD\Central de Patentes\work\gestao_kimi\estado\sondas\ORDEM-003-r4-aridade-review.json; sha256=8c783136d531b8a9715e89fe00a7444cbcc891c49682f8a55cf6ff7b595ab988.
FONTE ATIVA INTACTA: C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\ACorrecaoDaEscalonadora.lean; sha256=84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e; bytes=225990.
CANDIDATA OFICIAL: não criada (C:\IALD\Central de Patentes\work\gestao_kimi\estado\candidatos\ORDEM-003-r4.lean).
CORREÇÃO NECESSÁRIA: nova revisão do Kimi removendo a lista excedente e repinando os dois tipos.
ERRO INTEGRAL DA SONDA:
TGLExt.ACorrecaoDaEscalonadora.aConfigE (l : Option FaseE) (v : EstadoE)
  (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) : aEscalonadora.Cfg
arity_probe.lean:14:2: error: Function expected at
  aConfigE (some FaseE.decidePivo) { fase := v.fase, achou := a₀, bitT := v.bitT, xored := v.xored } e sa []
    (List.map simboloDeBit (List.ofFn ac)) [simboloDeValor (decide (vc = 1))] [] (List.flatMap encodePivoInv R) [] [] []
    [] [] [] [] [] [] [] []
but this term has type
  aEscalonadora.Cfg

Note: Expected a function because this term is being applied to the argument
  []
arity_probe.lean:23:2: error: Function expected at
  aConfigE (some FaseE.decidePivo) { fase := v.fase, achou := a₀, bitT := v.bitT, xored := v.xored } e sa []
    (List.map simboloDeBit (List.ofFn ac)) [simboloDeValor (decide (vc = 1))] [] (List.flatMap encodePivoInv R) [] [] []
    [] [] [] [] [] [] [] []
but this term has type
  aEscalonadora.Cfg

Note: Expected a function because this term is being applied to the argument
  []
````
