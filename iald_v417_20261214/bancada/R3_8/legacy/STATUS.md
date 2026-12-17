# Bancada v417 · regressão em cópias · 2026-12-14T14:49:09-03:00

[REAL] R3.7 a6f3daed816be38e e primeira candidata R3.8 f0bd8ccfbdf4d183 passaram 188/188 cada. Pinos/P00 15, executor 28, hermético 145. Nenhuma regressão nos casos históricos. Saídas zero.
[Comparação e hashes](results/COMPARACAO_f0bd8ccfbdf4d183_tt5psg45v.json) · [Diagnóstico da mutação 02](results/MUTACAO_02.json) · [Comando](README.md)

[REAL] Com a guarda ativa, ambos recusam o segundo removido por RESIDUO_NAO_E_O_REMOVIDO. Só o mutante 02 acessa arq[c] sem a chave _outro_residuo.lean.
O critério histórico verifica que essa recusa desaparece. A verificação adicional de ausência de exceção deu 144/145 nos dois herméticos. Mantive o KeyError registrado separadamente, com a mesma fixture e sem selecionar seed.
[Negativo R3.7](results/R37_a6f3daed816be38e_tzmhv796x/RESULTADO_ENSAIO_HERMETICO_BN_v415_20261214_143425.json) · [Negativo R3.8](results/R38_f0bd8ccfbdf4d183_tpn9kbsn8/RESULTADO_ENSAIO_HERMETICO_BN_v415_20261214_143617.json)

Só regressão histórica em cópias. Sem API, produção, recibo oficial ou aceite. Os controles novos da v417 e a passagem tardia ficam fora deste resultado.
