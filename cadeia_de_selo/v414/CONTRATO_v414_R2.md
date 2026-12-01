# CONTRATO DA v414: R2 (CONGELADO PARA A CONFERÊNCIA; A PÁGINA R3 É PROPOSTA)

Gerência c1, 22/11/2026. Substitui o R1, que fica intacto, depois da revisão REV1 (REPROVADO, 12 achados, 8 altos) e da conferência na fonte.
Base: `um.py` v413 selado (sha16 `c2e67bf2657a063e`). Candidato: `afa2e91bcff739be8cf80dd80dcab49e0665f0a67d6fd03eb762cd26790ae520`. Validade no kernel não é creditação. O gate não se move. Nenhum número novo da natureza entra.

## 1. Escopo

Os sete itens do R1 continuam, com estas emendas:

1. **Arquivo único.** Alheio é listado, não conta no hash e não entra na varredura. A inclusão das fontes da base se prova por caminho (pino do conjunto). A inclusão das declarações, por nome, é a medida do Audit do sandbox.
2. **Dado externo.** 236 entradas pinadas, entre elas as cinco ao lado do programa que o R1 omitia. São conferidas por sha256 antes do cálculo. Diferença ou ausência não para o programa: fica escrita, e `arquivo_unico_v414` não sela. Coma e a forma canônica anterior são entrada e depois saída. A lista não prova consumo.
3. **Releitura.** Exige também versão, `result_hash`, gate, hash formal e autoteste coerentes entre selo, núcleo e programa.
4. **Etapas.** Cada tentativa roda numa cópia do programa, em pasta nova e sem rede, com cache próprio. A saída é promovida em conjunto. Executado ou relido se lê do registro de cada etapa. Com o kernel relido, as sondas Lean também são relidas. A identidade compara os três hashes e todo veredito e `all_verified` do núcleo. **O núcleo pedido sozinho sai como relido:** ele só se executa junto com os ritos.
5. **Selo no fim.** Os objetos fecham em nome provisório e o selo só aparece depois do autoteste e das duas testemunhas. Autoteste pulado não sela. Recusa retira um selo antigo da mesma pasta.
6. **Pedras e custo:** iguais ao R1. Nenhum código Lean mudou nesta revisão.
7. **Página R3 (proposta):** nove frases mudam (`DELTA_R2_R3.md`). Só vale com a palavra do autor na pergunta 8.
8. **Insumo antigo da v410:** o pino sem leitor sai do programa e, com ele, do caminho de publicação. O arquivo da casa não se toca.
9. **Guarda privada** da casa sobre o que é novo, antes da revisão e de novo depois da rodada, sem isenção.

## 2. Fora desta versão

O mesmo do R1: o neutrino, a condensação, o relógio em segundos, os eventos JSONL na rodada inteira, o modo sem rede para o Lake e a publicação, que é da custódia.

## 3. Diferenças esperadas, congeladas antes da rodada

| O quê | Esperado |
|---|---|
| `um_version` | v414 |
| Escada | 18498 → 18742 |
| Hash formal | `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c`, 1949 entradas |
| Cobertura | 45015 declarações, 33617 teoremas, 0 fora do trio |
| Registros novos | `pedras_v414`, `custo_leitura_v414`, `arquivo_unico_v414`, `kh_n1_cobertura_v414` |
| Número dentro de veredito | só nas chaves congeladas no conferidor: a escada e os 1917 → 1926 arquivos varridos |
| `quantum_pillar_reuse_v386`, `quantum_pillar_reproducibility_v385` | podem mudar |
| `quantum_pillar_v384` | COMPUTE, mesmo prefixo de veredito, `all_verified` igual |
| `_V410_FONTES` | um pino a menos, sem leitor |
| Chave nova do núcleo | `external_inputs_before_v414` |
| Todo outro veredito, e presença e valor de todo outro `all_verified` | iguais aos da v413 |
| Artefatos pinados pelo selo | o mesmo conjunto da v413 |
| Gate, canais vivos | iguais |

Diferença fora desta tabela para a cadeia antes do handoff e volta ao autor.

## 4. Cadeia

1. Conferência de terceiro sobre estes bytes.
2. Resposta do autor à pergunta 8. O lançador recusa sem ela e sem a revisão aprovada, as duas pinadas por hash.
3. Uma rodada completa em `C:\t\k414c\rodada`, com o servidor nativo parado e religado.
4. Conferidor pós-rodada, guarda privada e releitura local.
5. **B(n) antes de instalar:** o pré-selo do salto roda com o Nós ainda na v413, pelo molde da v413. Se o salto exigir autorização que o autor ainda não deu, volta a ele antes da instalação.
6. Instalação com backup de bytes. Handoff à custódia por último.

## 5. Partitura da rodada

- **Decide:** se o programa, com esses dados, se completa e sela sem a árvore Lean do Nós, com a identidade formal prevista.
- **Não decide:** se um terceiro consegue baixar tudo, se duas execuções dão o mesmo número, se máquina menor consegue, nem nada da natureza, do gate ou da creditação.
- **Negativo:** hash divergente reprova o candidato. Dado que falta ou rodada que não termina é parede medida. Nenhum dos dois falsifica a TGL.
- **O que o ensaio não exercitou:** o `main` longo, o Lean e o trabalhador da GPU foram dublados. O ensaio a seco passou em 19 casos e leu as entradas de verdade.
