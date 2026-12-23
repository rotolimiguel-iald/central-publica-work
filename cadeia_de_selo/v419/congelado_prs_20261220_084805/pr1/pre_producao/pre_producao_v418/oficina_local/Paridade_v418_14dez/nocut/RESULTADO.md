# A largura imposta pela hipótese de nenhum corte

**[REAL · Lean local]** O [novo módulo do PR](https://github.com/rotolimiguel-iald/the_boundary/commit/1c2d23d30c696dd42fe82f19c4b2b40f7261a17c) introduz uma hipótese que limita a largura de todos os resolventes em todas as sucessões. A cópia [NoCut.lean](NoCut.lean) preserva o enunciado e a prova do PR, trocando apenas o import do módulo anterior pelo correspondente local `ReadPR`. A prova adicional é independente do uso de paridades.

**[REAL · Lean local]** Em qualquer fórmula que já contenha as n cláusulas unitárias positivas sobre as n letras, `NoCut418.width_lower` prova que essa hipótese implica k ≥ n. O código combina mesmo os pais sem sinais opostos no pivô. Se o segundo pai for a unitária positiva i, a nova cláusula contém essa letra e conserva todas as outras letras positivas do primeiro pai. A iteração desse procedimento gera qualquer suporte positivo não vazio, como registra `realize`.

**[REAL · Lean local]** Em [Supports.lean](Supports.lean), `NoCut418.many_supports` prova que, com n=m+1 unitárias positivas e sob a hipótese de nenhum corte, a própria rodada n já contém pelo menos 2^m cláusulas distintas após remover cópias de linhas. Cada palavra de m bits escolhe quais letras de 1 a m acompanham a letra zero. As posições omitidas recebem zero novamente para manter o mesmo número de rodadas. A injeção distingue os suportes das cláusulas, ainda que sejam reordenados.

**[DERIVED]** Na família apenas de unitárias positivas a hipótese vale com k=n. Todo resolvente conserva apenas literais positivos do alfabeto inicial e elimina repetições. A fórmula tem uma solução imediata, com todas as letras verdadeiras. A codificação unária mede 2 + n + n(n+1)/2. O custo de escrever todos esses suportes excede qualquer polinômio nesse comprimento.

**[OPEN]** O resultado delimita o custo da enumeração explícita com a regra do PR. Uma implementação pode exigir pivôs opostos ou descartar cláusulas já implicadas por uma subcláusula, mas precisaria justificar a preservação da completude com a nova regra. A cota universal de decisão segue em aberto.

## Reprodução local

O ambiente depende do arquivo `ReadPR.olean` da oficina do PR com a alteração de fusão de literais repetidos. O [recibo](verification.json) traz o hash dessa dependência e os nomes dos logs finais. Nesta pasta, no ambiente da bancada, execute

```text
python -B build.py NoCut
python -B build.py Supports
```
