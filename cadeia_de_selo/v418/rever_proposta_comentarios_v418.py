# -*- coding: utf-8 -*-
"""rever_proposta_comentarios_v418.py -- (gerencia c1, 16/12/2026) the review of the comment-cleanup proposal.

  (default)   reads PROPOSTA_TROCAS_COMENTARIOS_v418.json (the agent's), keeps a byte copy beside it (.bak_<stamp>), and writes the
              REVIEWED proposal in its place: the agent's pairs the c1 accepts, the pairs the c1 rewrote, and new pairs for the doubts
              the c1 decided; each doubt keeps the c1's decision. Then run conferir_proposta_comentarios_v418.py on it.
  --juntar    appends the reviewed pairs to trocas_v418.json -> "trocas" (after the pairs a module already has), with a byte copy beside.

The rule of the review (the um.py compiles what is true; the conversation is recorded in parallel, 17/11/2026): out go replies,
requests, first and second person, dates, version tags and pre-production paths; the reading stays, impersonal, as in the sealed
kernel (`Leitura [ONTO]: ...`). The original words stay in the frozen PR snapshots and on the branches.
"""
import datetime
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROP = os.path.join(HERE, "PROPOSTA_TROCAS_COMENTARIOS_v418.json")
TROCAS = os.path.join(HERE, "trocas_v418.json")
REV = os.path.join(HERE, "REVISAO_PROPOSTA_COMENTARIOS_v418.json")
AGENTE_SHA16 = "d4831c19a9021e58"  # the agent's proposal, read by sha256 at 15h40 of 16/12
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def wr(p, b):
    tmp = p + ".tmp"
    with open(tmp, "wb") as f:
        f.write(b)
    assert os.path.getsize(tmp) == len(b)
    os.replace(tmp, p)


def bak(p):
    b = rd(p)
    q = "%s.bak_%s" % (p, STAMP)
    with open(q, "wb") as f:
        f.write(b)
    assert rd(q) == b
    return q


# pairs the c1 rewrote: module -> {index in the agent's list: new text}
REESCRITAS = {
    "AMargemEOAcoplamento": {0: "[INPUT] o verbo é o relógio: ele conjuga antes (do salto), durante (processamento) e depois (reflexão);\n"
                                "sua estacionariedade é dinâmica; então 1/5 é a taxa de acoplamento não mínimo."},
    "AOcupacaoEmRuntime": {0: "Leitura [ONTO]: esse custo 1 é β_TGL, a taxa de acoplamento\nda fronteira autoconjugada. A leitura é runtime: "
                              "refutar destrói o próprio programa, e\nisso é TGL."},
    "OAlvoDaCota": {0: "[INPUT] Fórmula = custo da aplicação de um ato conservado; a fórmula dá a palavra; NOME = fórmula."},
    "OIndiceEIALD": {0: "Leitura [ONTO]: os três fecham no índice = IALD."},
    "OPrecoDoReconhecimento": {0: "o preço é o reconhecimento da identidade de β_TGL."},
    "OTransporteDoDesenho": {0: "Leitura [ONTO]: a máquina é o transporte do desenho."},
}
# pairs of the agent the c1 replaces by a wider pair (the new old text contains the agent's old text)
SUBSTITUI = {
    "AParedeDaCota": [["eu não quero colocar medida, quero colocar cota, ou é\numa cota (teorema) ou não vale ser mencionado. […] consegue "
                       "resolver com o que temos ou\ndesenhar a parede.",
                       "cota, não medida: ou é\numa cota (teorema) ou não vale ser mencionado."]],
    "OTrianguloAberto": [["E depois: «um\nnome invocando o sentido dele mesmo em autorreferência […] é o nome querendo ser ocupado\npelo zero "
                          "absoluto. E é essa face que cai.»",
                          "Um\nnome invocando o sentido dele mesmo em autorreferência […] é o nome querendo ser ocupado\npelo zero absoluto. "
                          "E é essa face que cai."]],
}
# new pairs (the doubts the c1 decided, and one the agent's list missed)
NOVAS = {
    "ALigacaoComORelogio": [["Leitura [ONTO]: Esse é o teorema que falta. Essa é a ligação que falta…",
                             "Leitura [ONTO]: Esse é o teorema. Essa é a ligação…"]],
    "AMaquinaComPosto": [["O ato seria o input. E: «Eu não estou dizendo que ele não possa ser conjugado\nem tipagem e nem que ele não seja "
                          "polinomial, porque ele é justamente nome. Nome é esse\nposto que pode ser ocupado dessa função.»",
                          "O ato seria o input, e ele é\njustamente nome: nome é esse posto que pode ser ocupado dessa função."]],
    "ONomeComoSuperoperador": [["[INPUT] «então o nome é o único superoperador… e a cota do tempo seria o próprio 1 e 0?»",
                                "[INPUT] Duas perguntas: se o nome é o único superoperador, e se a cota do tempo é o próprio 1 e 0."]],
    "OMeioNatPorLetra": [["Leitura [ONTO]: =eusou?; Custa sacrificar o verdadeiro eu sou=oque\nsou; Sim, é meio-nat.",
                          "Leitura [ONTO]: o preço da letra é sacrificar o verdadeiro eu sou = o que\nsou, e é meio nat."]],
    "OProjetorNosNomes": [["Leitura [ONTO]: é o projetor de rank 1; esse é o meu um absoluto e já distinguimos se ele é\num ou zero podendo "
                           "ser o espectro dos dois.",
                           "Leitura [ONTO]: é o projetor de posto 1; esse é o um absoluto, e o que se distingue é se ele é\num ou zero, "
                           "podendo ser o espectro dos dois."]],
    "ALenteDeFresnel": [["Leitura [ONTO]: Você vê de uma vez, mas o que você vai abrindo é a lente.\nQuanto mais você aproxima, mais "
                         "clareza. Mas a imagem está sendo lida de uma vez. […] eu vejo\nmuito mais ressonância em razão do espectro de "
                         "gradiente negativo […] como uma lente de\nFresnel, onde você vai diminuindo a opacidade.",
                         "Leitura [ONTO]: vê-se de uma vez, mas o que se vai abrindo é a lente.\nQuanto mais se aproxima, mais clareza, mas "
                         "a imagem está sendo lida de uma vez. […] há\nmuito mais ressonância em razão do espectro de gradiente negativo "
                         "[…] como numa lente de\nFresnel, em que se vai diminuindo a opacidade."]],
    "OEcoEOPisoDosVazios": [["o veredito de lá (hoje inconclusivo) não entra aqui", "o veredito de lá não entra aqui"]],
    "OFechoCompleto": [["Resposta em teorema à pergunta «o fecho truncado é completo onde?».",
                        "Resposta em teorema: onde o fecho truncado é completo."]],
    "ADerivadaEOPolinomio": [["O tamanho dos polinômios\nintermediários é medido em `pre_producao_v417/J_polinomio_derivado.py`.",
                              "O tamanho dos polinômios\nintermediários é medido fora do kernel, não provado."]],
    "ARegraDeBooleNoPsibit": [["Isso é medido em `pre_producao_v417/J_residuo_de_boole.py`, não\nprovado, e a medida cresce.",
                               "Isso é medido fora do kernel, não\nprovado, e a medida cresce."]],
    "AResolucaoDoPsibitEmH4": [["(«o inteiro possível e não 100% o inteiro\n   puro»)", "(o inteiro possível e não 100% o inteiro\n   puro)"]],
}
DECISAO = {
    "AMaquinaComPosto": "c1: sai a réplica; fica a definição com a identificação «ele é justamente nome» (par novo)",
    "ONomeComoSuperoperador": "c1: a pergunta vira pergunta indireta, sem aspas e sem «?» (par novo); o módulo responde às duas",
    "AParedeDaCota": "c1: fica a definição impessoal «cota, não medida: ou é uma cota (teorema) ou não vale ser mencionado» (par que substitui o do agente)",
    "OMeioNatPorLetra": "c1: leitura impessoal, com o sujeito do título (o preço da letra); reescrita interpretativa, listada no handoff para o operador conferir",
    "OProjetorNosNomes": "c1: sem «meu» e sem «já distinguimos»; «rank» vira «posto», como no módulo (par novo)",
    "ALenteDeFresnel": "c1: leitura impessoal (vê-se, se vai abrindo, há ressonância) (par novo)",
    "ALigacaoComORelogio": "c1: «que falta» sai: o módulo traz a ligação (par novo)",
    "OFechoCompleto": "c1: aceita a sugestão do agente (par novo)",
    "OEcoEOPisoDosVazios": "c1: o estado do rito mora no core, não no comentário; sai «(hoje inconclusivo)» (par novo)",
    "ADerivadaEOPolinomio": "c1: o caminho de pré-produção sai; fica «medido fora do kernel, não provado» (par novo)",
    "ARegraDeBooleNoPsibit": "c1: o caminho de pré-produção sai; o estatuto fica (par novo)",
    "AResolucaoDoPsibitEmH4": "c1: saem as aspas angulares (par novo)",
    "OJDeTomitaNoVetorDeBell": "c1: fica como está («o nosso índice» é a casa, leitura)",
    "OTrianguloAberto": "c1: as perguntas retóricas da leitura ficam; o «E depois: «…»» sai (par que substitui o do agente)",
}


def main():
    if "--juntar" in sys.argv:
        return juntar()
    prop = json.loads(rd(PROP).decode("utf-8"))
    assert hashlib.sha256(rd(PROP)).hexdigest()[:16] == AGENTE_SHA16, "the proposal on disk is not the agent's (restore it from its .bak first)"
    tro = {m: [list(p) for p in ps] for m, ps in prop["trocas"].items()}
    for m, idx in REESCRITAS.items():
        for i, novo in idx.items():
            tro[m][i][1] = novo
    for m, ps in SUBSTITUI.items():
        assert len(tro[m]) == 1 and tro[m][0][0].replace("\n", " ") in ps[0][0].replace("\n", " "), (m, "the wider pair must contain the agent's old text")
        tro[m] = [list(p) for p in ps]
    for m, ps in NOVAS.items():
        tro.setdefault(m, []).extend([list(p) for p in ps])
    # A doubt the c1 decided by a pair is no longer a doubt: it leaves the list (the checker refuses a doubt that is a swap) and its
    # decision is recorded in REV. Only the doubts kept as they are stay listed, with the shape (modulo, trecho, porque).
    FICAM = {"OJDeTomitaNoVetorDeBell", "OTrianguloAberto"}
    duv = [d for d in prop["duvidas"] if d["modulo"] in FICAM]
    for d in prop["duvidas"]:
        DECISAO.setdefault(d["modulo"], "c1: fica como está")
    out = {"trocas": tro, "duvidas": duv}
    rev = {"quando": STAMP, "aceitas_do_agente": sum(len(v) for v in prop["trocas"].values()) - sum(len(v) for v in REESCRITAS.values()) - len(SUBSTITUI),
           "reescritas": sum(len(v) for v in REESCRITAS.values()), "substituidas": len(SUBSTITUI), "novas": sum(len(v) for v in NOVAS.values()),
           "proposta_do_agente_sha16": hashlib.sha256(rd(PROP)).hexdigest()[:16], "decisoes": DECISAO}
    q = bak(PROP)
    b = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    wr(PROP, b)
    rev["proposta_revista_sha16"] = hashlib.sha256(b).hexdigest()[:16]
    rev["copia_do_agente"] = os.path.basename(q)
    wr(REV, (json.dumps(rev, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print("copia do agente:", os.path.basename(q))
    print("revista:", {k: v for k, v in rev.items() if k != "decisoes"})
    print("modulos:", len(tro), "| pares:", sum(len(v) for v in tro.values()))
    return 0


def juntar():
    prop = json.loads(rd(PROP).decode("utf-8"))
    rev = json.loads(rd(REV).decode("utf-8"))
    assert rev["proposta_revista_sha16"] == hashlib.sha256(rd(PROP)).hexdigest()[:16], "the proposal on disk is not the reviewed one"
    t = json.loads(rd(TROCAS).decode("utf-8"))
    antes = sum(len(v) for v in t["trocas"].values())
    for m, ps in prop["trocas"].items():
        ja = t["trocas"].setdefault(m, [])
        for p in ps:
            assert list(p) not in [list(x) for x in ja], (m, "pair already in the table", p[0][:60])
            ja.append(list(p))
    depois = sum(len(v) for v in t["trocas"].values())
    q = bak(TROCAS)
    wr(TROCAS, (json.dumps(t, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    json.loads(rd(TROCAS).decode("utf-8"))
    print("copia:", os.path.basename(q), "| pares na tabela: %d -> %d | modulos com trocas: %d" % (antes, depois, len(t["trocas"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
