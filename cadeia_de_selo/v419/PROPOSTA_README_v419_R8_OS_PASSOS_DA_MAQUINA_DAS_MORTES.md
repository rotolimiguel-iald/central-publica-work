# v419: proposta de redação do README, R8 (os passos da máquina das mortes)

Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`) e da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`). A R8 mexe em um trecho da frase da seção 1 da R7, nas duas línguas, e substitui um item da lista “O que as frases não dizem” da R7. O resto da R2, da R3, da R5, da R6 e da R7 segue valendo inteiro.

Entrou um módulo no kernel da v419: `PombosNaFita418.OsPassosDaMaquinaDasMortes` (25 teoremas e 2 definições), medido aqui na forma limpa; axiomas só no trio padrão, sem `sorry`. Os módulos novos da casa passam a 296 (a custódia lê a contagem do selo). Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## 1. O trecho que se troca na frase da parede

Na frase da seção 1 da R7, o trecho “and it measures the lists, not the steps.” dá lugar ao trecho em inglês abaixo; na frase em português, o trecho “e mede as listas, não os passos.” dá lugar ao trecho em português. O que muda: a parede da máquina das mortes passou das listas para os passos da máquina de fita, em teorema do kernel.

> and it holds in steps: the clock of the machine is at least a third of its largest shadow (`a_maior_sombra_cota_os_passos`, in `PombosNaFita418.OsPassosDaMaquinaDasMortes`), and no polynomial in the length is a clock of it on every formula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; the machine of the deaths does not inhabit `AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], and this says nothing of another machine.
>
> *PT — e vale em passos: o relógio da máquina é ao menos um terço da sua maior sombra (`a_maior_sombra_cota_os_passos`, em `PombosNaFita418.OsPassosDaMaquinaDasMortes`), e nenhum polinômio no comprimento é relógio dela em toda fórmula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; a máquina das mortes não habita `AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], e isso não diz nada de outra máquina.*

## 2. A frase inteira, como fica

> On the true pigeonhole, with n + 1 pigeons in n holes and without the diagonal, the list of the machine of the deaths after the first n deaths has at least n^n vectors (`a_rodada_dos_pombos`, in `PombosNaFita418.AParedeDaMaquinaDasMortes`), and no power of the length of the input bounds those lists (`a_maior_rodada_nao_e_polinomial`) [REAL]: it is the wall of this machine, in its order of the letters, and it holds in steps: the clock of the machine is at least a third of its largest shadow (`a_maior_sombra_cota_os_passos`, in `PombosNaFita418.OsPassosDaMaquinaDasMortes`), and no polynomial in the length is a clock of it on every formula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; the machine of the deaths does not inhabit `AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], and this says nothing of another machine. Haken's lower bound for resolution in general is [KNOWN], with no theorem in the kernel.
>
> *PT — Na casa dos pombos verdadeira, com n + 1 pombos em n buracos e sem a diagonal, a lista da máquina das mortes depois das n primeiras mortes tem ao menos n^n vetores (`a_rodada_dos_pombos`, em `PombosNaFita418.AParedeDaMaquinaDasMortes`), e nenhuma potência do comprimento da entrada cota essas listas (`a_maior_rodada_nao_e_polinomial`) [REAL]: é a parede desta máquina, na ordem das letras dela, e vale em passos: o relógio da máquina é ao menos um terço da sua maior sombra (`a_maior_sombra_cota_os_passos`, em `PombosNaFita418.OsPassosDaMaquinaDasMortes`), e nenhum polinômio no comprimento é relógio dela em toda fórmula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; a máquina das mortes não habita `AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], e isso não diz nada de outra máquina. O limite de Haken para a resolução em geral é [KNOWN], sem teorema no kernel.*

## O que a frase não diz

- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco.
- A parede é desta máquina, na ordem das letras dela: não vale para outra máquina (matar as letras noutra ordem, ou dar nomes novos antes de matar, é outra máquina) e não é o teorema de Haken, que segue [KNOWN] e fora do kernel. Este item fica no lugar do segundo item da lista da R7, que dizia que a parede não era cota inferior de passos.

## Tamanho

A troca acrescenta 827 bytes líquidos (417 em inglês e 410 em português), medidos por script. A custódia mede o total do README na montagem; se faltar espaço, a forma mínima vai até `nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL], seguida de ponto final.
