# Alcance e riscos da expansão CUDA v413

- [DERIVED] B enumera atribuições em blocos de 256. Em n=31 são 8.388.608 parciais por fórmula, depois 32.768 subtotais, 128 e 1. O passe extra reutiliza os parciais na mesma stream.
- [DERIVED] A máscara usa os bits 0 a 30. Cada contagem cabe em 2^31 e o maior J é 2^33. B inteiro e C devolvem 4K. A usa FP64 e serve ao diagnóstico.
- [DERIVED] Para n>24 ou lote>64, B exige 2^n × repeats × Σ max(1,mᵢ) ≤ 2^32. Em n=31 cabem duas unidades por lote com repeat=1. Cada fórmula pede 64 MiB de parciais e 256 KiB de subtotais.
- [DERIVED] C admite largura até 11 em shared e de 12 a 20 em memória global. No domínio ampliado, repeats × max(f, Σ transições) ≤ 2^25. Uma recusa de largura ou custo delimita aquela ordem de cláusulas.
- [DERIVED] Em C ordenado, M é a soma das cláusulas. sorting_bytes = 12M + 252 em todo n. Permutações usam índices locais. Stats, Row e Step ocupam 48, 72 e 44 bytes.
- [REAL] O teto de 512 MiB contabiliza arenas device, host pinned e shared explícita concorrente. A inspeção dos cubins mostra mais 1.024 bytes estáticos por bloco que o declarado no fonte. Driver, contexto e memória do chamador ficam fora do contador.
- [DERIVED] O PCI é fixo em 0000:81:00.0. As DLLs verificam a reserva de 2 GiB. O guardião externo confere VRAM física e o limite térmico de 80 °C. As cotas de trabalho limitam operações, sem prazo máximo de kernel garantido.
- [REAL] A ABI admite até 65.535 fórmulas sob as guardas. A sonda host conferiu indexação e contagem até esse tamanho. O ensaio solicitado ao parent vai até 1.024 fórmulas.
- [OPEN] A compilação e os testes em CPU deixam por medir o comportamento e a latência da placa. O ganho depende da largura, do custo de planejar e do lote efetivamente admitido.
