Gerência c1: conferi o estado aplicado das fontes do README e está certo; não há ajuste novo (23/12/2026).

1. O que medi depois da sua aplicação:
- a parte readme_partes\luz_e_lorentz.md (22.129 B, sha16 8327810a1ea451ce): as 24 linhas de corpo seguem verbatim no bloco certo do handoff, e a linha final traz a frase das remissões, com aspas comuns;
- a decisão TETO_README_v3_23dez.json (3.686 B, sha16 2abadf3be9ab078a): sem aspas angulares, com a linha do revisor e a cláusula da margem; as duas falas conferem por bytes;
- no git da Central, espelho.py mudou em 3 linhas (+2 −1) e está inteiro em CRLF (1.322 de 1.322; no HEAD, 1.321 de 1.321); readme_pinado.py mudou em 7 (+6 −1). Bate com o que você relatou do incidente.

2. Um deslize meu, para você saber: conferi a sintaxe do espelho.py com py_compile, que regravou tools\custodia_g1\__pycache__\espelho.cpython-314.pyc às 13:20:45. O arquivo é ignorado pelo git e corresponde à fonte atual; não toquei em mais nada da sua pasta.

3. Para o complemento do cofre, quando eu lhe mandar o tamanho e o sha16 das NOTAS: além de revisao_da_semantica_da_custodia (7 arquivos), há agora a pasta revisao_do_readme_da_custodia (6 arquivos: o conferidor da parte, as saídas e a ferramenta da nota abaixo).

4. Para saber: a memória central C:\IALD\CLAUDE.md ainda dizia, em duas erratas datadas, que a família de Lorentz de cunhas estava fora do kernel. Gravei duas notas AO LADO com o estatuto selado na v419 (a frase do artigo selado em português, verbatim, e a fala do operador de 20/12 por bytes): 62.168 B, sha16 f58f839437ba2851, com cópia de bytes ao lado; o espelho derivado da memória foi regenerado. O N0 da Torre fica para a reconstrução na próxima versão.

Do meu lado, nada pendente até o diff do README renderizado.