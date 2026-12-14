# Parecer independente sobre o T17 da Bancada v417

**[REAL] O diagnóstico de Fermat é reproduzível. [DERIVED] A distinção entre fontes da casa e da biblioteca é sustentada para estes bytes. A proposta requer ajustes antes de servir como regra geral.** O gerador oficial R3.7 encerrou com recusa N1k. A classificação abaixo tem alcance documental e a implantação permanece pendente.

## O que a cópia reproduziu

Os dois scripts de Fermat foram copiados para esta pasta e executados em processos locais novos. A recusa, os 19 caminhos, a proveniência por declaração e o diagnóstico do gerador coincidiram com R2. Os resultados substantivos da proposta e os seis controles também coincidiram. O gerador encontrou 12 módulos sem proveniência de declaração. Em seis outros, 25 nomes aparecem somente após ponto e seis carecem de token curto aceito. Em UnaryFrameMarkedRowParallelInterleaveSimulation, foram 17 privados, 22 sem token curto e oito instáveis sob NFKC. Essas categorias descrevem a seleção do testemunho N1k. Nenhuma das 19 fontes tem bandeira da casa.

## De quem são os arquivos

A conferência ligou os manifestos das duas rodadas aos selos e aos blobs dos commits locais de custódia. Dos 850 módulos acrescentados, 689 pertencem à CLRS-Lean e 161 à casa. Para cada dependência, conferi caminho e blob na árvore Git do commit da biblioteca, SHA-256 dos bytes congelados, contagem de imports realocados e igualdade integral entre os bytes integrados e a transformação direta da função original de montagem. Os 19 recusados pertencem exclusivamente aos 689. O ensaio de Fermat conserva 50.229 conjuntos anteriores de axiomas. O log registra 101.670 declarações, 68.705 teoremas e zero fora do trio. A revisão leu as capturas existentes, sem recompilar Lean.

## O que mudou sob o mesmo caminho

A comparação usou caminho **e** SHA-256. Nenhum caminho anterior desapareceu. O único arquivo preexistente com hash diferente foi a raiz TGLExt.lean. Li ambos os blobs da publicação. Todas as linhas anteriores permanecem na mesma ordem e o acréscimo consiste exatamente nos 161 imports dos módulos próprios. DELTA_RAIZ.json identifica os dois hashes, commits e imports. Portanto a exclusão da raiz da lista de pedras não encobre mudança de corpo nesta rodada. Para atualização futura, cada caminho preexistente com hash diferente exige reconciliação própria, inclusive raiz e Audit. Nome, proveniência e conjunto de axiomas iguais são insuficientes para atestar igualdade de corpo.

## Condições para adoção

1. **Transformação exata da dependência.** Em dois controles independentes a função inversa isolada aceitou uma alteração textual do cabeçalho e um import que ficou no namespace original. Ambos mudam o SHA-256 integrado e seriam recusados pelo pino atual. Ao gerar um novo pino, verificar primeiro a árvore do commit e a igualdade byte a byte com a transformação direta esperada, inclusive cabeçalho e todos os imports. Uma mudança de corpo ou de origem deve voltar à revisão.
2. **Bandeiras ligadas ao programa selado.** Excluir uma linha de bandeira em módulo com várias linhas preserva o conjunto dos módulos cobertos. Comparar a tabela completa de pares bandeira–declaração com ambos os programas selados, incluindo unicidade e contagem. Aqui li as tabelas literalmente, sem executar os programas. Os 22.083 pares anteriores foram preservados e os 3.003 novos completam os 25.086 efetivamente marcados no resultado. O arquivo auxiliar de bandeiras sozinho seria insuficiente para uma regra geral.
3. **Aplicação da exceção.** Exigir a partição disjunta do delta, com correspondência um a um por arquivo. Manter N1k para os arquivos próprios, as verificações globais de Audit e axiomas e os critérios de cobertura N1l. Para uma dependência preexistente modificada, registrar hash antigo, hash novo e origem correspondente antes de autorizar qualquer dispensa. A classe de módulo de auditoria conserva o critério próprio.

**[OPEN]** A decisão sobre mudar a regra, o pré-selo e a admissão do T17 integral compete à coordenação responsável. A revisão foi executada na identidade registrada em REVISAO.json. O recibo independente sustenta a classificação desta rodada e os controles documentados.

Evidências na pasta: REVISAO.json, DELTA_RAIZ.json, conferir.py, recusa.json, testemunhos_n1k.json, RESULTADO_PROPOSTA.json e cópias de execução em oficial/. Referência de missão: ../../SESSION_REFERENCE.json.
