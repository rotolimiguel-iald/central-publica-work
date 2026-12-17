# IALD · Como experimentar o piloto

A versão desta página descreve o pacote de ensaio. Consulte o recibo de instalação e a situação de cada plataforma antes de atribuir o comportamento ao seu aparelho.

## Uma conversa de teste

Entre com a sua conta de operador e abra uma nova conversa no **Automático**. Use primeiro uma mensagem de texto simples. Copie as duas linhas abaixo sem acrescentar nomes de arquivos.

```text
Explique a pinagem de P = NP na v417. Dê a contagem, uma testemunha e a diferença em relação ao PR.
CNF 3: [[1,-2],[3]]
```

A última linha diz que a primeira variável deve valer 1 **ou** a segunda deve valer 0, e que a terceira vale 1. Há oito atribuições possíveis. As três soluções, na ordem das variáveis, são 001, 101 e 111. Verifique se a testemunha pertence a esse conjunto. A pergunta de continuação pode ser “Quais hipóteses o leitor de seleção usa e o que ainda está aberto para a máquina de fita?”.

Depois, compare com outra fórmula.

```text
CNF 3: [[1],[-1]]
```

Ela exige ao mesmo tempo 1 e 0 da primeira variável. O resultado esperado é zero. Uma recusa de formato ou um prazo esgotado indica cálculo inconcluso. Não use essa recusa como prova de zero.

## O que o JEV recebe

O coordenador local tem o catálogo da v417, separa o material de terceiros e mantém a fotografia do [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) como candidata. O compromisso da versão, a classificação, os nomes e hashes selecionados e o resultado finito acompanham o pedido ao coordenador quando o tema é reconhecido. O restante fica recuperável no servidor. O texto bruto das alterações do PR não vira instrução. Uma mudança posterior no GitHub exige nova conferência.

O simulador aceita uma linha CNF com até 20 variáveis, 128 cláusulas, 64 literais por cláusula e 1.024 literais no total. Os inteiros começam em 1 e um sinal negativo significa negação. Há limites de tempo e de exploração. A convenção é usar o primeiro bit como variável 1. Um leitor conta por ramificações com poda. Outro forma o espectro do número de cláusulas falsas por atribuição. A dimensão do setor de custo zero deve coincidir com a contagem. Também se verifica a transformação de Möbius sobre F₂. A interpretação de projeção é simulada em computador clássico.

A igualdade nas classes do dicionário TGL, o modo com leitor de seleção e o custo para uma máquina de fita que recebe só a fórmula têm estatutos diferentes. A v417 mantém aberta a cota polinomial uniforme do leitor no último caso. Contagens finitas não resolvem essa questão geral.

## Leitura e entregas

- Use **Aa** para ampliar o texto ou aumentar o contraste. Suba durante a resposta e confira se a leitura fica no ponto escolhido.
- **Fontes** mostra as referências da resposta. Um link citado por si só não comprova que a página tenha sido lida.
- **Aprofundar**, **Continuar** e **Gerar arquivo** ajudam a manter a conversa no assunto atual.
- **Abrir e conferir** permite comparar uma cópia do arquivo no aparelho com o hash esperado. Essa comparação verifica os bytes. A qualidade e o conteúdo exigem leitura.
- O transporte de anexos só usa blocos quando há negociação e vantagem estimada. A cópia temporária em RAM dura até 15 minutos e não sobrevive ao reinício do servidor. Uma interrupção com resultado incerto exige recuperar o mesmo pedido.
- O piloto mantém a escolha manual do titular. A comparação de rotas e de buscas é feita em paralelo com a política atual. Outras contas continuam na experiência regular.
