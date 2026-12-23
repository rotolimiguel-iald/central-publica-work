# -*- coding: utf-8 -*-
# isencao_oraculo_v419.py -- (gerencia c1, 20/12/2026) the v419 narrowing of rule F43 of the inherited phrase guard, beside the v417 one.
# ONE text, read by the page guard (conferir_guarda_pagina_v419.py) and embedded verbatim by the generator of the candidate
# (gerar_candidato_v419.py: from the line «_V419_NOMES_COM_ORACULO = » to the end), so the two never diverge. It needs, in the same
# namespace, _v417_oraculo_negado and, for _v419_travessia (which the page guard does not call), _v417_travessia, both of the sealed um.py.
# Why: the v419 kernel has one module and three theorems whose names carry the word «oracle» as a mathematical object of the module
# (the word of the pair is read from two given evaluations: a conjunction, no search and no decision of SAT). Their names begin with the
# word, so the v417 rule (a denial, or the tail of a kernel term after an underscore) does not free them. Nothing else is freed.
_V419_NOMES_COM_ORACULO = ("TGLExt.Oficina418.OraculoPalavra", "Palavra418.oracle_pair", "Palavra418.oracle_word",
                           "Palavra418.oracle_independent")


def _v419_oraculo_em_nome(s_):
    """v419 -- True when every mention of an oracle in the unit (or of a Turing reader, or of a reader that returns Z) is freed by the v417
    rule (a denial, or the tail of a kernel term after an underscore) or lies inside one of the kernel names of _V419_NOMES_COM_ORACULO,
    written whole (the full name, the name without its first components, or the last component; never a piece of a longer name), as text or
    in the TeX form of the article (the underscore as \\_\\allowbreak{}). A unit that affirms an oracle still owes the two qualifiers of the
    E28."""
    import re as _re
    rx_ = _re.compile(r"or[aá]culo|oracle|leitor\s+que\s+(?:devolve|retorna)\s+Z|reader\s+that\s+returns\s+Z|leitor\s+de\s+Turing|Turing\s+reader", _re.I)
    s_ = str(s_)
    if not rx_.search(s_):
        return False
    formas_ = set()
    for n_ in _V419_NOMES_COM_ORACULO:
        p_ = n_.split(".")
        for k_ in range(len(p_)):
            formas_.add(".".join(p_[k_:]))
    resto_ = s_
    for f_ in sorted(formas_, key=len, reverse=True):
        for g_ in (f_, f_.replace("_", "\\_\\allowbreak{}")):
            for m_ in list(_re.finditer(r"(?<![\w.\\])" + _re.escape(g_) + r"(?![\w])", resto_)):
                resto_ = resto_[:m_.start()] + "#" * (m_.end() - m_.start()) + resto_[m_.end():]
    if not rx_.search(resto_):
        return True
    return _v417_oraculo_negado(resto_)


def _v419_travessia(superficie_, objeto_, forma_="dados"):
    """v419 -- the crossing of the v417 (_v417_travessia), with rule F43 freed also where every mention of the oracle is freed by
    _v419_oraculo_em_nome (inside one of the kernel names of _V419_NOMES_COM_ORACULO). Every other rule, and the v417 freeing, untouched."""
    import re as _re
    r_ = _v417_travessia(superficie_, objeto_, forma_)
    regra_ = "F43_leitor_de_turing_sem_a_E28"
    rx_ = _re.compile(r"or[aá]culo|oracle|leitor\s+que\s+(?:devolve|retorna)\s+Z|reader\s+that\s+returns\s+Z|leitor\s+de\s+Turing|Turing\s+reader", _re.I)
    livres_ = set()
    for u_ in r_["unidades"]:
        if regra_ in u_["regras"] and _v419_oraculo_em_nome(u_["texto"]):
            m_ = rx_.search(u_["texto"])
            livres_.add((u_["campo"], u_["tipo"], u_["texto"][max(0, m_.start() - 30):m_.end() + 60].replace("\n", " ")))
            u_["regras"] = [x_ for x_ in u_["regras"] if x_ != regra_]
    r_["violacoes"] = [v_ for v_ in r_["violacoes"] if not (v_[2] == regra_ and (v_[0], v_[1], v_[3]) in livres_)]
    r_["oraculo_em_nome_n"] = len(livres_)
    r_["ok"] = bool(r_["unidades"]) and not r_["violacoes"]
    return r_
