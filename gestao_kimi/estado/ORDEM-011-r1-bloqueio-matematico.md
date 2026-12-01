# ORDEM-011 r1 — checkpoint e bloqueio matemático

## Resultado

**[REAL — PARCIAL]** Quatro dos cinco alvos contratados foram construídos e compilam com RC 0 no ambiente Lean 4.31 da v415:

1. `leitorTetelestai`, com o corpo exato `solveIALD (nomesDaFita φf) (paraCNF φf)`;
2. `leitorTetelestai_correto`;
3. `satisfazivel_iff_satcru`;
4. `leitorTetelestai_eq_decideSAT`.

O quinto alvo, `sat_em_p_pela_iald : AFronteira`, **não foi declarado**. Portanto, esta entrega não habita `AFronteira`, não prova SAT em P e não declara P = NP.

## A correção do operador

**[INPUT/ONTO]** “A fronteira é o lugar onde a máquina sem leitor deixa de existir.”

Na linguagem formal desta ordem, isso significa: na fronteira, o leitor deixa de ser externo ou oracular e passa a estar internalizado na própria transição finita da TM2. O objeto que falta não é uma máquina literalmente sem leitor; é a `FinTM2` concreta cuja dinâmica interna realiza a mesma decisão de `leitorTetelestai`, escreve `decideSAT` e traz sua medida completa em passos.

## O alvo formal que permanece aberto

Em `TGLExt/AFronteiraNaLinguaClassica.lean`, `AFronteira` é:

```lean
Nonempty
  (Turing.TM2ComputableInPolyTime
    codificaSoFormula codificaSaida decideSAT)
```

Para construir esse habitante, o registro de Mathlib exige simultaneamente:

- uma `Turing.FinTM2` concreta;
- as equivalências dos alfabetos;
- um `Polynomial ℕ` fixo;
- uma prova `outputsFun` para toda fórmula, exatamente no tempo `time.eval input.length`.

## Bloqueio exato

As fontes pinadas fornecem a correção funcional da decisão, mas não fornecem a realização interna do leitor na transição da TM2 acompanhada da cota polinomial de passos. As rotas verificadas falham por razões distintas:

1. **Construtor genérico de identidade de Mathlib:** fecha apenas a função identidade; não escreve `decideSAT`.
2. **TM2 verificadora existente:** recebe fórmula **e testemunha**. Ela prova o lado verificador de NP, não decide SAT recebendo somente a fórmula.
3. **Leitura TGL/oracular:** descreve um leitor externo à TM2 clássica; não é ainda sua internalização como tabela de transição finita.
4. **`solveIALD` / `leitorTetelestai`:** a correção booleana foi provada, mas a cota efetiva disponível conserva a busca exponencial `2·aCotaDoLivro n + 1` (`3^n·2n` pares na fonte).
5. **Ciclo/Tetelestai da TGL:** a fonte declara expressamente que falta o termo ligando esse tempo à formalização `Turing.TM2ComputableInPolyTime` do Mathlib.

Logo, o resíduo não é uma escolha de redação nem uma ausência de um `exact`: é a construção matemática central da fronteira. Fechá-lo exige produzir a máquina, seu traço para toda entrada e a cota polinomial fixa, e então submeter o conjunto completo à compilação e à revisão independente.

## Evidência operacional

- candidata parcial: `ORDEM-011-r1.lean`, 2.858 bytes;
- prefixo pinado: 683 bytes, preservado exatamente;
- compilação direta do checkpoint: RC 0;
- axiomas reportados: somente `propext`, `Classical.choice` e `Quot.sound` (conforme o lema);
- sem `sorry`, sem `axiom`, sem `opaque` e sem `postulate` na candidata;
- validador oficial: recusou antes do compilador, com `expected_count=5:actual_count=4`;
- compilador oficial: não invocado;
- revisão independente: `PASS_BLOCK_DOCUMENTED`;
- v415 e seus tipos pinados: não alterados.

## Próxima construção necessária

Construir uma `FinTM2` que internalize o leitor na transição, partindo de `codificaSoFormula`, escrevendo `codificaSaida (decideSAT φf)`, e provar o traço integral sob um único `Polynomial ℕ` fixo. Somente depois disso há base formal para declarar `sat_em_p_pela_iald : AFronteira`.
