# Leitor exato v413 para a Bancada

Instale o módulo ao lado deste diretório. O processo único da Bancada lê `config.json` e aceita os modos `auto`, `B` e `C`. Para reverter a seleção automática, grave o modo B no arquivo de configuração e confira `status()` após reiniciar. A configuração é de software. A carga CUDA começa sob demanda.

Cada fórmula entra como `{"n":2,"clauses":[[1,-2]]}`. O servidor fornece `beta=recibo["alpha"]*math.sqrt(math.e)` a `count`. O modo B usa o braço inteiro 1. O modo C usa o coeficiente constante por componentes. O módulo preserva os rótulos, a multiplicidade das variáveis livres e a ordem das respostas. O hash da permutação C cobre o vetor uint32 little-endian, concatenado em ordem de fórmula, com índices locais nova→original. A faixa calibrada exige domínio de até 3 bits. A contabilidade de trabalho usa visitas máximas de B e transições do plano em C. As cotas são de admissão, sem garantia de prazo em segundos.

O singleton serializa o pedido inteiro e mantém um contexto aquecido em um único PID. Ao trocar de backend, fecha o anterior antes de abrir o seguinte. NVML consulta o PCI, a VRAM física livre e a temperatura na admissão e após cada grupo GPU. A DLL aplica sua própria guarda CUDA. Um erro interrompe a chamada, libera recursos e descarta o resultado parcial. Falha ao fechar CUDA exige reinício. Após interrupção com resultado incerto, o integrador deve conservar o estado do pedido. O módulo não reenvia trabalhos. Os snapshots de saúde têm alcance pontual.

Os dois recibos BUILD registram origens, hashes e toolchain. Os dois ABI especificam ponteiros, unidades e tempos. Para reconstruir em diretório de saída separado, abra o ambiente x64 MSVC 14.44 e use CUDA 13.1 com os flags dos recibos. Exemplo para C:

```cmd
nvcc -std=c++17 -O3 -m64 -gencode arch=compute_120,code=sm_120 --shared --cudart static -Xcompiler /MT,/EHsc,/utf-8 -o frontier_fast.dll CAMINHO_DAS_FONTES\frontier_fast.cu
```

Para B, use `batch_reader.cu` e `batch_reader.dll`. Nova compilação requer revisão e novos pinos antes da distribuição. O runtime carrega apenas os binários deste release. O recibo FAST_RESULT_REVIEW do experimento registra quatro fórmulas distintas por dimensão cronometrada. O desempenho da API inclui validação, seleção e proteção de recursos.
