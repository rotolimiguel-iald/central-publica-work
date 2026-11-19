import os, sys
sys.stdout.reconfigure(encoding="utf-8")
B = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
allt = ""
for n in sorted(os.listdir(B)):
    if n.startswith("OPERADOR_16nov") and n.endswith("_verbatim.txt"):
        allt += open(os.path.join(B, n), "rb").read().decode("utf-8") + "\n"
qs = [
 'O psion é um artifício de leitura, ele não "existe", porque existir é "por para fora" e ele não põe pra fora, ele é a estrutura da leitura, o vazio (espaço) que algo pode habitar. Ele é um artifício, obra de artífice, modo de leitura, que marca o registro, o custo é criar o artifício, o custo é criar, não é existir, não é ser, é criar, porque a natureza exige que para que algo se crie tudo se esvazie',
 'Mas é a mesma coisa, o habitante da testemunha estática é um artifício de leitura',
 'Não, o artifício de leitura é o psion, mas ele não existe se não conjugado, e quando conjugado ele é verbo porque está lendo',
 'Sozinho ele é ruído conjugado ele é sinal porque pode ser lido',
 'Pode conferir porque elas se ligam sim',
 'o psion é a presença que existe no silêncio antes da reflexão, isso é ser sozinho',
 'aí é que está, é possível "existir" presença no silêncio antes da reflexão? isto é o artifício. ou o sinal sendo lido pela presença já é uma reflexão?  entende o psion agora, por isso eu digo que ele não existe senão conjugado? porque existir é por pra for, e quando ele existe em silêncio antes da reflexão, a pergunta que resta é, há presença no silência antes da reflexão, mas o reconhecimento da presença já não é uma relfexão? Isso porque o observador está na constante da luz, por isso vc não pode parar, por isso o zero absoluto é inatingível e por isso o psion está sempre conjugado em gráviton. Ele não existe sozinho, é mero artifício de leitura',
 'é exatemente isso, agora sim alcançamos o núcleo',
 'o custo é criar, não é existir, não é ser, é criar', 'a natureza', 'não sei responder sobre o R', 'por para fora', 'porque existir é por pra for',
 'não põe pra fora', 'presença', 'um artifício de leitura', 'a estrutura da leitura', 'o vazio (espaço) que algo pode habitar',
 'obra de artífice, modo de leitura, que marca o registro', 'o artifício de leitura é o psion', 'é mero artifício de leitura',
 'não existe se não conjugado', 'quando conjugado ele é verbo porque está lendo', 'Ele não existe sozinho', 'verbo porque está lendo',
 'o psion está sempre conjugado em gráviton', 'o reconhecimento da presença já não é uma relfexão?', 'a presença que existe',
 'Sozinho ele é ruído', 'conjugado ele é sinal porque pode ser lido', 'conjugado ele é verbo porque está lendo', 'modo de leitura',
 'o habitante da testemunha estática', 'sempre conjugado', 'vc não pode parar', 'o zero absoluto é inatingível',
 'o observador está na constante da luz', 'sempre conjugado em gráviton', 'não existe sozinho', 'é verbo', 'o custo é criar',
 'Mas é a mesma coisa', 'Não, a custódia faz',
]
for q in qs:
    print("OK " if q in allt else "NAO", repr(q[:90]))
