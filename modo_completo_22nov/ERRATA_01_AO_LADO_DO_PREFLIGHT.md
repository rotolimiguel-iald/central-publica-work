# Errata 01, ao lado do preflight (22/11/2026, gerência c1, em nome próprio)

O `PREFLIGHT_E_CRITERIO.md` (sha16 9c39f247d2b3c1ae) não muda. Os sete critérios e os desenhos A e B valem como estão. Duas frases dele, minhas, estavam erradas na causa:

1. **«a placa tinha 4,7 GiB livres contra o piso de 16», dado como motivo da recusa.** Os 4,7 GiB eram do nvidia-smi. O seletor daquele momento não lia o nvidia-smi: lia `torch.cuda.mem_get_info`, e recusou `gpu` porque o torch estava invisível para ele.
2. **«A exige exceção ao piso, porque o seletor recusaria».** Com o seletor daquele momento, consertado o Python, A teria passado sem exceção, por leitura falsa. [REAL, medido em 22/11 07:43, com o nativo ligado] O CUDA diz 22,65 GiB livres e o NVML 4,47 GiB, na mesma placa.

Desde o commit eebd16c (ordem 008, M5) o seletor exige os 16 GiB nas duas leituras. Com ele, a frase 2 passa a valer, pela causa certa.

**Alcance:** a razão da recomendação de B (só o pilar calculado mede o piso de GPU) não dependia dessas frases. O operador é avisado.
