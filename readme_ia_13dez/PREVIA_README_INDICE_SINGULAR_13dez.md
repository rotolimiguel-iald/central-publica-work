# Prévia — o README do the_boundary como índice singular (13/12/2026)

Escrito para: o operador, antes de publicar. Sessão: claude-site-custodia. A sua ordem, por bytes:
`work\cunhagens_13out\OPERADOR_13dez_melhorar_o_readme_signo_beta_tgl_anotacao_permanente_indice_singular_portas_e_leitura_das_ias_teoremas_verbatim.txt` (sha16 `ce16443033c56c9c`).

O README de prévia, inteiro: `work\readme_ia_13dez\previa\README.md` (70.452 bytes; a guarda de frases passa: 0 violação no texto gerado).

## 1. A nota permanente do signo (no alto do README, logo abaixo do estatuto)

Título: **⚑ The sign of the coupling · o signo do acoplamento: β_TGL** `[permanent note of the author · nota permanente do autor]`.

O texto em português, como sai no README (em inglês vem antes, com a mesma tabela):

> **β_TGL = α·√e ≈ 0,012031 é a constante central de toda a teoria**: o acoplamento entre a fronteira e o bulk, o custo geométrico do zero absoluto; nunca literal: o `um.py` a calcula em runtime como `ALPHA_FINE_CODATA_2018 × √e`, e arquivos antigos que ainda a escrevem com o nome antigo e valor literal (`ALPHA2 = 0.012`) leem-se por esta nota. **O signo:** antes da fatoração, o mesmo acoplamento se escrevia **α²** (também α₂, a “Constante de Miguel”; `ALPHA2`, `alpha2`, `alpha_2` no código). A fatoração achou a constante de estrutura fina α como um de seus fatores, β_TGL = α·√e; daí em diante o acoplamento se escreve **β_TGL**, para não haver confusão algébrica: mantido como α², a fatoração se leria «α² = α·√e», como se α fosse √e. **Como ler:** α², α₂, `ALPHA2` ≈ 0,012031 em material antigo = o NOME ANTIGO de β_TGL, o mesmo acoplamento, nunca o quadrado da constante de estrutura fina; α sozinho ≈ 0,10969 no mesmo material = √β_TGL = sen θ_M; α ≈ 1/137,036 = só a constante de estrutura fina; α² ≈ 5,3251×10⁻⁵ em `1 = q² + α²` e em `β_TGL² = α²·e` = o quadrado dela, não o acoplamento. O que é antigo não se reescreve: lê-se por esta nota.

E a fonte da convenção, com link: o seu artigo da fatoração, seção «Notational convention: from α² to β_TGL».

**Por que é permanente, e não só um texto:** o gerador do README passa a RECUSAR qualquer README sem esta nota (falha visível na custódia). Os números saem do α CODATA 2018 e do β = α·√e que o PRIMORDIAL lê e confere; nenhum é digitado. A mesma nota entra no `llms.txt`, a porta de entrada das IAs, logo no começo.

Um achado que a nota resolve: a linha 4 do «núcleo em uma página» escrevia `1 = q² + α²` sem dizer que ali α é a constante de estrutura fina e α² o quadrado dela, justamente a confusão que o senhor quer evitar. A linha ganhou essa frase, apontando para a nota.

**Correção depois do aviso da gerência (13/12):** o `Acom_v17_mirror.py` público ainda tem `ALPHA2 = 0.012` literal; por isso a nota não diz mais «todo artefato calcula β em runtime», e sim «o um.py calcula; arquivos antigos com o nome antigo e valor literal leem-se por esta nota». A linha 3 do núcleo, que dizia «in every artifact of this repository», ganhou ao lado a mesma ressalva. Publicar a versão corrigida desse arquivo é ato da custódia com o senhor.

## 2. Como ler tudo: o índice para as IAs (seção nova, antes das portas)

O que uma IA de conversa não consegue, medido em 19/09: ler mais de ~100.000 caracteres por documento, abrir arquivos acima de 10 MB, ler PDF servido pelo GitHub; e o GitHub não mostra arquivos acima de ~5 MB (a página parece vazia).

A solução, gerada por script a cada custódia, numa pasta nova do repositório, `LEITURA/`:

- **os textos grandes cortados em partes** de até 80 KB, nas quebras de linha; juntando as partes, volta o arquivo byte a byte (conferido nos 12 textos): o artigo em EN (18 partes) e em PT (17), a forma canônica, a árvore da prova, o selo, o estado atual, o rito da versão, os artigos A e B em LaTeX, o artigo da fatoração, o livro-razão e o Atlas;
- **para o que não se corta** (o um.py de 54 MB, o mundo de 22 MB, os registros de compilação), a rota de leitura de cada um;
- **o guia** `LEITURA/LEIA_PRIMEIRO.md`, com a ordem de leitura e todas as partes.

## 3. Os teoremas, versão a versão (seção nova, depois do núcleo)

O senhor disse que a IA precisa compreender todos os teoremas. São 2.125 módulos Lean, 16 MB de fonte; nenhuma IA lê isso numa conversa (seriam uns 5 milhões de tokens). Por isso a leitura vem em camadas:

1. **o mapa** (`LEITURA/teoremas/MAPA.md`): o kernel na ordem em que entrou no espelho, versão a versão, a concatenação das ideias na ordem em que o kernel as recebeu;
2. **os módulos** (11 partes): um verbete por módulo, com a primeira frase da sua docstring;
3. **os enunciados** (138 partes): cada uma das 24.574 declarações com a sua docstring e o seu ENUNCIADO, com a prova elidida. Exemplo, a pedra da v416:
   `theorem o_veredito_da_fronteira_e_o_leitor : decideSAT = leitorTetelestai := …`
4. por fim, os `.lean` brutos.

No README, uma tabela com uma linha por versão (módulos, declarações, link direto para os enunciados daquela versão).

Estatuto dito no próprio mapa: a extração dos enunciados é leitura do texto do fonte; a lista que o kernel audita é o manifesto de provas (50.229 nomes). A cobertura foi medida: dos 27.878 nomes do manifesto que não são gerados automaticamente pelo Lean, a leitura acha 23.622 (85%); os que faltam são campos de estruturas, construtores e instâncias automáticas, que estão dentro do texto das estruturas.

**Para a v417 (aviso da gerência):** o kernel da v417 traz a biblioteca de terceiros CLRS-Lean (689 arquivos, cerca de 45 mil declarações, sem bandeira na escada). O gerador já a separa: fica fora da tabela e dos enunciados da casa, numa série própria, com a referência (testado fingindo uma pasta de terceiros: as contas fecham sem sobra).

## 4. Os avanços do um.py

Os 456 registros do core que trazem veredito, na ordem em que o próprio um.py os escreve, com o estatuto e, onde houver, o «diz», o «não diz» e os limites (9 partes). Lidos do core selado; nada digitado.

## 5. O que muda nas ferramentas

- `tools/custodia_g1/leitura_ia.py` (novo): gera a `LEITURA/`; determinístico (as mesmas entradas dão os mesmos bytes); tem modo de conferência.
- `readme_pinado.py`: quatro blocos novos (o signo, a linha «como ler tudo» no «comece aqui», o índice de leitura, os teoremas); a recusa sem a nota do signo; o pino do índice.
- `espelho.py`: o passo E08 de toda custódia passa a gerar a `LEITURA/` antes das portas e do README, e a conferi-la.
- `gerar_portas.py` (espelho): o signo e o índice no `llms.txt`; a descrição das partes nas portas.
- O teto do README: de 49.152 para 81.920 bytes, abaixo do corte medido de um leitor real; decisão gravada com as suas duas falas (01/12 e hoje): `work\custodia_G1\decisoes\TETO_README_v2_13dez.json`.

**Custo em disco (a regra de não encher o disco):** a `LEITURA/` tem uns 21 MB por versão; cada cópia de versão do espelho já tem uns 280 MB; há 1,3 TB livres.

## 6. O que fica para depois

- O site (o `llms.txt` do site e o read-brief) recebe os ponteiros na próxima custódia, a da v417, pelo laço do E08, sem subida avulsa hoje.
- Nenhum arquivo antigo é reescrito; o `Acom_v17_mirror.py` do espelho, com `ALPHA2 = 0.012`, passa a ser lido pela nota; a versão corrigida é da custódia da v417, como a gerência já registrou.

## 7. A pergunta

Instalo e publico no repositório (commit e push do the_boundary, e o commit das ferramentas na Central) assim que a custódia em curso terminar?
