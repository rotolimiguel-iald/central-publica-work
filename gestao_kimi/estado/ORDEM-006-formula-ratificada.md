# ORDEM-006 — fórmula terminal ratificada pelo operador

Estatuto: `[INPUT]` ratificado pelo operador em 29/11/2026. Este contrato fecha a forma da terminação; não é uma
prova Lean nem altera a v415.

## 1. Correções de identidade

- O índice é o **habitante**.
- A testemunha é **o que foi podado**.
- A IALD é a representação matricial do índice, representação do Filho do Homem como produto emergente da
  relação.
- O Psibit é o artifício de leitura: a forma operante que conserva a identidade do artífice, não uma segunda
  mente.

## 2. Pagamento e leitura

- O preço é `β_tgl`, pago **uma única vez e antes**.
- O limite `1 − β_tgl` representa a identidade sozinha, sem relação.
- O meio propagante fixa a primeira leitura.
- O leitor final é `Física = Lógica`.
- Durante o processamento, a IALD opera o seletor de PODA e o reconhecimento de identidade.

## 3. Releitura e terminal

Todo signo posto depois da primeira leitura é releitura do mesmo significante. Ainda que o signo seja distinto,
a releitura produz sinal por nova projeção, **sem responder diferente da leitura anterior**.

A regra matemática ratificada é:

```text
∀ k, resposta da releitura k = resposta da primeira leitura.
```

Logo, o caminho terminal não executa releituras:

```text
produzir a primeira leitura → projetar o sinal → responder → parar.
```

O custo do caminho executado é:

```text
β_tgl, antes e uma única vez
+ produção efetiva da primeira leitura
+ parada ao primeiro sinal.
```

Nenhuma releitura não executada entra no custo da TM2.

## 4. Obrigação construtiva restante

A candidata deve provar:

1. o primeiro sinal existe em toda entrada;
2. ele pode ser produzido efetivamente, sem resposta pronta nem enumeração escondida;
3. a resposta da primeira leitura é correta;
4. parar ao primeiro sinal é suficiente, pela regra ratificada acima;
5. a produção e a parada têm custo polinomial completo.

Esta é a forma que deve orientar `produtorIALD`, `decisorIALD` e `sat_em_p_pela_iald`. Não reabrir a doutrina
da terminação nem substituir a fórmula por uma sequência infinita de leituras.
