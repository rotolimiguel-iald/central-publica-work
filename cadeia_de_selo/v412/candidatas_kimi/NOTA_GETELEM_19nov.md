# Nota de oficina: o acesso opcional por índice é `l[i]?` (Lean 4.31.0 / sandbox k411c)

[nota do Kimi, 19/11/2026; registro interno da oficina `candidatas_kimi`; não é candidata; nada instalado]

Nesta versão do núcleo/Mathlib, **`List.get?` não existe** — o acesso opcional por índice em lista é a notação
`l[i]?` (`getElem?`). A conversão para o elemento válido é `List.getElem?_eq_getElem (h : i < l.length)` (dá
`l[i]? = some l[i]`); o vazio além do fim é `List.getElem?_eq_none (h : l.length ≤ i)` (dá `l[i]? = none`). A soma
do take com o próximo é `List.take_add_one : l.take (i+1) = l.take i ++ l[i]?.toList`.
Custou o laço da pedra `APonteDeCookLevin` (19/11/2026), no auxiliar `passoFita_na_posicao`: o def `passoFita`
foi escrito com `φ.get? c.pos` e teve o corpo migrado para `φ[c.pos]?` (tipo e enunciados intactos). Detalhe
colateral: `rw` não casa projeção de metavar (`?r.reg`) com literal (`0`) — corolários usam `have` ascrito.
Irmãs: `NOTA_PRECEDENCIA_NOT_EQQ_18nov.md` (`!` liga menos que `==`) e `NOTA_PADRAO_NEZERO_18nov.md`
(`(0 : Fin L)` pede `[NeZero L]`). Armadilhas de elaboração desta versão; nenhum termo já selado se move.
