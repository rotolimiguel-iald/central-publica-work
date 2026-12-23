# Reconstrução por um único lado de cada pivô

**[DERIVED]** Separe as cláusulas em U, independentes de x, e dois grupos (x=b ∨ Aᵢ), (x≠b ∨ Bⱼ). A ida guarda em U os resolventes Aᵢ ∨ Bⱼ. Para voltar basta registrar **o índice de x, o sinal b e as caudas Aᵢ de um único lado**. Se alguma Aᵢ falha, fixe x=b. A projeção garante que todas as Bⱼ passam. Se todas as Aᵢ passam, fixe x≠b. A receita funciona com o outro lado por simetria e com um lado vazio. A volta reconstrói uma testemunha, sem enumerar todos os Nomes possíveis.

## Forma e custo

[forward.py](forward.py) mede o tamanho dos dois registros antes de descartar as cláusulas de x. Emite o menor em bytes, com desempate pelo lado positivo. A entrada usa identificadores não nulos com sinal. O pacote SAT contém o byte 01, o dicionário crescente dos nomes originais e os registros em ordem inversa. Cada lista traz a contagem de elementos. Cada literal, inclusive o pivô, vira 2i+b, com índice denso de base zero e sinal positivo b=1. Os inteiros são ULEB128. Letras não eliminadas iniciam em falso. O byte 00 relata UNSAT e não certifica a refutação. Nesse caso o custo dos registros já construídos permanece no recibo.

**[DERIVED]** Considere n letras, t etapas, pᵢ e qᵢ ocorrências dos dois sinais e P = Σ pᵢqᵢ pares processados. Seja L o tamanho em bytes de 2n. Para c caudas, o pivô ocupa até L bytes, o número de caudas até 1+c, cada cauda de até n−1 literais ocupa até nL incluindo seu comprimento. O registro escolhido fica abaixo ou no tamanho do lado com menos caudas. Por min(p,q) ≤ √(pq) e Cauchy–Schwarz, o volume B dos registros construídos, fora cabeçalho, satisfaz

> B ≤ t(L+1) + (1+nL)√(tP).

A escolha é local entre os dois lados. A cota depende do custo de produzir os pares. A leitura reversa percorre cada registro e literal uma vez. A contagem em bytes separa a transmissão do custo em operações de máquina.

## Conferência

**[REAL · Python]** [decoder.py](decoder.py) recebe somente bytes. O teste executou o mesmo código com espaço global novo, sem fecho, importações ou decisor, limitado a nove funções e tipos básicos. O verificador externo conferiu diretamente a testemunha SAT na entrada. Nos 1.002 controles, 464 SAT e 538 UNSAT concordaram com enumeração completa. Em 2.778 etapas de duas ordens, o teste refez independentemente ambos os registros e verificou a volta para cada uma das 46.128 fibras.

| Cofatores x=0, x=1 | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
| Fibras | 24.171 | 7.560 | 7.908 | 6.489 |

| Ensaio | Bytes de entrada | Pares na ida | Bytes dos pivôs com sinal | Bytes das caudas com contagens | Pacote final em bytes | Literais na volta |
|---|---:|---:|---:|---:|---:|---:|
| Cadeia 16, econômica | 183 | 0 | 19 | 19 | 90 | 0 |
| Cadeia 16, descendente | 183 | 196.606 | 19 | 109 | 180 | 58 |
| Dupla 10, econômica | 230 | 0 | 23 | 23 | 111 | 0 |
| Dupla 10, descendente | 230 | 1.052.668 | 21 | 12.422 | 12.508 | 11.338 |
| Grade 5×5 SAT | 619 | 74.692 | 32 | 7.251 | 7.326 | 6.260 |
| Grade 5×5 UNSAT | 619 | 108.825 | 40 | 9.694 | 1 | 0 |

O tamanho da entrada usa o mesmo alfabeto de inteiros, com dicionário e lista de cláusulas originais. Na cadeia descendente, escolher sempre o positivo custaria 3.145.784 bytes de registros e sempre o negativo 135. O mínimo por etapa ficou em 128, após inspecionar 2.949.186 literais de caudas.

**[OPEN]** Na dupla há duas cadeias de k elos, com guardas opostas no início e sinais opostos do mesmo pivô final. Na ordem descendente, cada lado desse pivô tem 2^k caudas e os 4^k pares finais são tautológicos. Até o lado menor cresce exponencialmente para essa política. A ordem econômica resolveu as instâncias medidas sem gerar pares. A cota universal segue aberta.

Reprodução por `python -B check.py`, com asserções habilitadas. [Recibo](check.json) com exemplos em hexadecimal, 18 pacotes malformados recusados, perfis anteriores, controles de crescimento e hashes.
