---
id: ORDEM-001
estado: NOVA
acao: continuar_pedra_91
modulo: ACorrecaoDaEscalonadora
titulo: Compor um pivô antigo inteiro nos dois ramos
---

# ORDEM 001 — `bloco_transforma_pivo_aceso` e `bloco_transforma_pivo_apagado`

Use somente os blocos já provados em `ACorrecaoDaEscalonadora.lean` e componha um pivô antigo inteiro.

Sequência:

`bloco_leTransforma` → `bloco_refillQ` → `bloco_refillQ2` → `bloco_testaBitTransforma_pos` →
`bloco_restauraTesta2_aceso` ou `_apagado` →
[se aceso: `bloco_xorTransforma` + `bloco_restauraXor2` + `bloco_refillAuxM` + `bloco_refillAuxM2`] →
`bloco_pulaTransforma` → `passo_proximoTransforma`.

Invariantes obrigatórios:

- aceso: `(mp, vp, ip)` vira `(xorPonto ac mp, vp + vc, ip)`;
- apagado: `(mp, vp, ip)` permanece `(mp, vp, ip)`;
- todos os ticks e posições sobrevivem;
- máscara reduzida, `maskRed`, `posQ`, `valRed` e `rest` permanecem coerentes;
- o valor é ligado ao `ZMod 2` por `simboloDeValor_zmod2`/`valor_zmod2`.

Compile com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Só aceite encerrar com `rc=0`,
`sorry: false`, `axiomas_novos: false`.

Se o enunciado ou a máquina estiver errado, não o enfraqueça: entregue a sonda mínima e o erro integral
para o Kimi decidir. Não avance para a correção de topo nesta ordem.
