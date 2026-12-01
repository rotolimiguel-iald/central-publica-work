import io

p = "OLacoDasClausulas.lean"
s = io.open(p, encoding="utf-8").read()

novo = io.open("fechamento_laco.txt", encoding="utf-8").read()

ancora = "end TGLExt.OLacoDasClausulas\n"
assert s.count(ancora) == 1, f"ancora nao unica: {s.count(ancora)}"

bloco = novo + "\nend TGLExt.OLacoDasClausulas\n\n" + """#print axioms TGLExt.OLacoDasClausulas.varredura_falha_total
#print axioms TGLExt.OLacoDasClausulas.varredura_acerto
#print axioms TGLExt.OLacoDasClausulas.fase_dasClausulas
#print axioms TGLExt.OLacoDasClausulas.a_resposta_e_a_verificacao
#print axioms TGLExt.OLacoDasClausulas.a_simulacao_completa
#print axioms TGLExt.OLacoDasClausulas.o_objetivo_cumprido
"""

# o trecho original apos o end era o par de prints antigo; substituir end+prints antigos pelo bloco novo
alvo = ancora + "\n" + """#print axioms TGLExt.OLacoDasClausulas.varredura_falha_total
#print axioms TGLExt.OLacoDasClausulas.varredura_acerto
"""
assert s.count(alvo) == 1, f"alvo nao unico: {s.count(alvo)}"
s = s.replace(alvo, bloco)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("inserido OK; tamanho:", len(s))
