# Rodada B: a parede do prazo e a escolha do operador (22/11/2026, gerência c1)

**Medido:** aos 3605 s, 980 de 1933 módulos do kernel, build aberto. O motor corta em 3600 s, devolve `lake_build_ok` falso e todas as bandeiras de teorema caem. B, como desenhada, só podia dar negativo. Não foi lançada.

**Medido no rito selado:** 1737 de 1933 oleans do Nós têm data anterior ao início do rito da v413. O selo saiu de kernel pré-compilado, com conferência do Lake, Audit e autoteste dentro do rito.

| saída | o que muda | decide | não decide | o negativo |
|---|---|---|---|---|
| **B aquecida** (recomendada) | a ponte leva, como cópia física, o kernel compilado do zero no ensaio isolado; o motor, o critério e os pisos não mudam | identidade, reprodução do pilar, piso de GPU | compilar do zero dentro de uma só rodada do motor | divergir: falsifica a reprodutibilidade do selo neste ambiente; não completar: parede |
| **Esperar a v414** | o prazo do build muda no um.py | a rodada do zero, na v414 | nada sobre a identidade da v413 | o mesmo, na v414 |
| **Parar** | nada | fica registrada a parede | identidade e piso de GPU | não há teste |

**Condições da B aquecida, se escolhida:** o ensaio termina com rc 0, com o Audit no prazo; um teste sem motor mostra que o build copiado para outro caminho não recompila; a ponte recusa build cujas fontes não batam com o kernel embutido. Falhou qualquer uma, não larga.

**Escopo da v414, pergunta separada:** tirar o prazo fixo de 3600 s do caminho de quem roda do zero.

> **AO LADO (22/11, depois do fim do ensaio, gerência c1):** build rc 0 em 7292.3 s; Audit rc 0 em 252.1 s. A primeira condição da B aquecida está satisfeita; as outras duas, não testadas. Onde acima se lê 1933 e 1737, leia-se 1926 e 1730 (`ERRATA_02_DENOMINADOR_DO_KERNEL.md`). A escolha segue do operador.

> **AO LADO (22/11/2026 10:35, gerência c1): a recomendação «B aquecida» está RETIRADA.** Só poderia dar negativo, por um resíduo fora do um.py que entra na identidade. Ver `ERRATA_03_B_AQUECIDA_RETIRADA.md`.
