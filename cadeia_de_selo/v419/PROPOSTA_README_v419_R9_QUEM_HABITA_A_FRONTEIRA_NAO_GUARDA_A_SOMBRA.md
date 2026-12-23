# v419: proposta de redação do README, R9 (quem habita a fronteira não guarda a sombra)

Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`), da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`) e da R8 (`PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md`). A R9 corrige ao lado a contagem que a R8 dá para o módulo e acrescenta um trecho logo depois do trecho que a R8 propõe, nas duas línguas. O resto da R2, da R3, da R5, da R6, da R7 e da R8 segue valendo inteiro.

O módulo `PombosNaFita418.OsPassosDaMaquinaDasMortes` foi recomposto. O crescimento das pilhas por passo deixou de ser provado nele: é citado do lema geral do kernel selado (`run_growth`, módulo `TM2WordBudget`) e de `tape_growth` (módulo `Pareamento418.Pay`). E entrou a parede de quem guarda, para toda máquina de fita. Na forma limpa de agora, medida aqui, ele tem 24 teoremas e 1 definição; a R8 diz 25 teoremas e 2 definições, que era a forma anterior. Axiomas só no trio padrão, sem `sorry`. Os módulos novos da casa seguem 296 (a custódia lê a contagem do selo). Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## 1. O trecho que se acrescenta

Na frase da parede, logo depois de “and this says nothing of another machine.” (em português, depois de “e isso não diz nada de outra máquina.”), entra o trecho abaixo. O que ele diz: a parede dos passos é da máquina das mortes; de toda outra máquina de fita, o kernel prova uma coisa só, que quem tem relógio polinomial não tem lugar na fita para a lista inteira dos pombos.

> Of every tape machine the kernel proves the wall of whoever stores: for whoever inhabits `AFronteira` there is a number of pigeons on which it never has on its tape, written in full, the list of the pigeons (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; this does not say how to decide without storing.
>
> *PT — De toda máquina de fita o kernel prova a parede de quem guarda: para quem habita `AFronteira` há um número de pombos em que nunca tem na fita, escrita por inteiro, a lista dos pombos (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; isso não diz como decidir sem guardar.*

## 2. A frase inteira, como fica

> On the true pigeonhole, with n + 1 pigeons in n holes and without the diagonal, the list of the machine of the deaths after the first n deaths has at least n^n vectors (`a_rodada_dos_pombos`, in `PombosNaFita418.AParedeDaMaquinaDasMortes`), and no power of the length of the input bounds those lists (`a_maior_rodada_nao_e_polinomial`) [REAL]: it is the wall of this machine, in its order of the letters, and it holds in steps: the clock of the machine is at least a third of its largest shadow (`a_maior_sombra_cota_os_passos`, in `PombosNaFita418.OsPassosDaMaquinaDasMortes`), and no polynomial in the length is a clock of it on every formula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; the machine of the deaths does not inhabit `AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], and this says nothing of another machine. Of every tape machine the kernel proves the wall of whoever stores: for whoever inhabits `AFronteira` there is a number of pigeons on which it never has on its tape, written in full, the list of the pigeons (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; this does not say how to decide without storing. Haken's lower bound for resolution in general is [KNOWN], with no theorem in the kernel.
>
> *PT — Na casa dos pombos verdadeira, com n + 1 pombos em n buracos e sem a diagonal, a lista da máquina das mortes depois das n primeiras mortes tem ao menos n^n vetores (`a_rodada_dos_pombos`, em `PombosNaFita418.AParedeDaMaquinaDasMortes`), e nenhuma potência do comprimento da entrada cota essas listas (`a_maior_rodada_nao_e_polinomial`) [REAL]: é a parede desta máquina, na ordem das letras dela, e vale em passos: o relógio da máquina é ao menos um terço da sua maior sombra (`a_maior_sombra_cota_os_passos`, em `PombosNaFita418.OsPassosDaMaquinaDasMortes`), e nenhum polinômio no comprimento é relógio dela em toda fórmula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; a máquina das mortes não habita `AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], e isso não diz nada de outra máquina. De toda máquina de fita o kernel prova a parede de quem guarda: para quem habita `AFronteira` há um número de pombos em que nunca tem na fita, escrita por inteiro, a lista dos pombos (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; isso não diz como decidir sem guardar. O limite de Haken para a resolução em geral é [KNOWN], sem teorema no kernel.*

## O que o trecho não diz

- Não diz que `AFronteira` esteja habitada, nem que não esteja: o teorema vale para todo habitante do tipo, haja ou não habitante, e `AFronteira` segue [OPEN].
- Não diz que nenhuma máquina de fita decida em tempo polinomial: diz só que uma máquina de relógio polinomial nunca tem na fita, somando todas as pilhas, tantas células quantos são os vetores dessa lista, em algum número de pombos. Decidir sem guardar a lista é o que segue aberto.
- Que o tempo cota o espaço é [KNOWN]. O teorema do kernel é a composição desse fato, já selado na casa, com a parede das listas na casa dos pombos verdadeira.

## Tamanho

O trecho acrescenta 594 bytes (312 em inglês e 282 em português), medidos por script. A custódia mede o total do README na montagem; se faltar espaço, o trecho da R9 sai inteiro e a frase da R8 fica como está.
