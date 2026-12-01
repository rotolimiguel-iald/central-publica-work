# -*- coding: utf-8 -*-
"""Testes da máscara de dado pessoal (22/10/2026): o que deve ser trocado e o que NÃO pode ser tocado (código, tabelas, equações,
e-mails institucionais). Os números são fictícios."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mascara_pii import mascarar, MASK  # noqa: E402

DEVE = ["ligue [dado pessoal removido] já", "[dado pessoal removido]", "fone [dado pessoal removido]", "CEP: [dado pessoal removido]", "nascido em [dado pessoal removido]",
        "[dado pessoal removido], Setor Bueno, Goiânia", "contato [dado pessoal removido]", "CPF [dado pessoal removido]", "[dado pessoal removido] (celular)",
        "RG [dado pessoal removido]", "Carteira de Identidade nº [dado pessoal removido]", "WhatsApp ([dado pessoal removido]", "Cel: [dado pessoal removido]",
        "TELEFONE\nx/ [dado pessoal removido]", " CEP\n[dado pessoal removido]\nBAIRRO", "* Fulano <[dado pessoal removido]>", "[dado pessoal removido]"]
NAO = ["eq. (23) 20261012 ok", "tabela 34 91234 5678 12", "x = Q@K.T", "wipo pct@wipo.int", "z = (12) 3.14159", "beta = 0.012031300400803142",
       "2026-10-22 11:40:09", "sha256 5dd22afc9b0e7c7e", "a(10) 1234 5678 b", "id 99812-3456",
       'mapeamento EXATO da identidade\\", 0910-2216, 0910-2236', "a identidade 1 = 1 em 2026-10-22", "identidade: 1.0000000 exata",
       "Hotel 12 3456 7890", "célula 16 2026 0301", "Intel 12 3456 7890",
       "5,2e15 M☉ (banda RG ✓**, bate §88.27.14); aglomerado", "a RG 1.000000 é o limite clássico", "RG: limite clássico em 2026-10-22",
       "Phys. Rev. D 51 (1995) 2345-2350", "Commun. Math. Phys. 48 (1976) 1190-1300"]
falhas = 0
for t in DEVE:
    r, c = mascarar(t)
    ok = MASK in r
    falhas += not ok
    print(("ok   " if ok else "FALHA"), "troca:", repr(t), "->", repr(r))
for t in NAO:
    r, c = mascarar(t)
    ok = r == t
    falhas += not ok
    print(("ok   " if ok else "FALHA"), "intacto:", repr(t), "->", repr(r))

# AO LADO (26/11/2026, claude-site-custodia, C18 v415): o convite do TestFlight. Este arquivo vai ao público pela esteira: a URL sintética
# é montada aqui, em tempo de execução (a fonte não traz URL de convite com código), e o código sintético tem 13 caracteres, então não pode
# ser o de verdade. DEVE: a URL inteira vira o marcador, nada do código sobra e a contagem é a esperada; NAO: intacto. Depois: idempotência,
# comutação com as outras regras, a mesma troca em bytes (a do reparo nos preparos), a categoria fora da lista PII e fora do que a guarda
# pública recusa.
import ast  # noqa: E402
import re  # noqa: E402
import mascara_pii as _M  # noqa: E402
from mascara_pii import MASK_CONVITE, PII  # noqa: E402

_COD = "Sint" + "Etico" + "0042"
_DOM = "testflight" + "." + "apple" + "." + "com"
_BS = "\\"
_URL = "https:" + "//" + _DOM + "/join/" + _COD
# (rótulo, texto, trocas esperadas, saída exata ou None, o marcador fica à vista, entra na conferência da comutação)
CONVITE_DEVE = [
    ("prosa, com esquema", "baixe em " + _URL + " hoje", 1, "baixe em " + MASK_CONVITE + " hoje", True, True),
    ("sem esquema, ponto final", "convite: " + _DOM + "/join/" + _COD + ".", 1, "convite: " + MASK_CONVITE + ".", True, True),
    ("http e maiúsculas", "veja HTTP://" + _DOM.upper() + "/JOIN/" + _COD, 1, "veja " + MASK_CONVITE, True, True),
    ("JSON, barra escapada", '{"u": "https:' + _BS + "/" + _BS + "/" + _DOM + _BS + "/join" + _BS + "/" + _COD + '"}', 1,
     '{"u": "' + MASK_CONVITE + '"}', True, True),
    ("JSON dentro de JSON", '"https:' + (_BS * 3 + "/") * 2 + _DOM + _BS * 3 + "/join" + _BS * 3 + "/" + _COD + '"', 1,
     '"' + MASK_CONVITE + '"', True, True),
    ("URL codificada", "next=https%3A%2F%2F" + _DOM + "%2Fjoin%2F" + _COD + "&x=1", 1, "next=" + MASK_CONVITE + "&x=1", True, True),
    ("URL codificada, minúsculas, sem esquema", "u=" + _DOM + "%2fjoin%2f" + _COD, 1, "u=" + MASK_CONVITE, True, True),
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I2.6): a barra codificada DUAS vezes (%252F, e %253A no esquema), que
    # o conferidor do delta já cobria e a máscara não; e as barras invertidas em qualquer número (uma, duas, três) antes da «/»
    ("URL codificada duas vezes (%252F)", "next=https%253A%252F%252F" + _DOM + "%252Fjoin%252F" + _COD + "&x=1", 1, "next=" + MASK_CONVITE + "&x=1", True, True),
    ("codificada duas vezes, minúsculas, sem esquema", "u=" + _DOM + "%252fjoin%252f" + _COD, 1, "u=" + MASK_CONVITE, True, True),
    ("esquema e separadores misturados", "https%3A%2F%2F" + _DOM + "%252Fjoin/" + _COD, 1, MASK_CONVITE, True, True),
    ("JSON, duas barras invertidas", '{"u": "https:' + (_BS * 2 + "/") * 2 + _DOM + _BS * 2 + "/join" + _BS * 2 + "/" + _COD + '"}', 1,
     '{"u": "' + MASK_CONVITE + '"}', True, True),
    ("JSON, três barras invertidas, sem esquema", '"' + _DOM + _BS * 3 + "/join" + _BS * 3 + "/" + _COD + '"', 1, '"' + MASK_CONVITE + '"', True, True),
    ("link markdown", "[app](" + _URL + ")", 1, "[app](" + MASK_CONVITE + ")", True, True),
    ("linha de tabela", "| app | " + _URL + " |", 1, "| app | " + MASK_CONVITE + " |", True, True),
    ("duas na mesma linha", _URL + " e " + _URL, 2, MASK_CONVITE + " e " + MASK_CONVITE, True, True),
    ("CRLF ao redor", "a\r\n" + _URL + "\r\nb", 1, "a\r\n" + MASK_CONVITE + "\r\nb", True, True),
    ("ao lado de um telefone", DEVE[0] + " " + _URL, 1, mascarar(DEVE[0])[0] + " " + MASK_CONVITE, True, True),
    # a regra do endereço leva até 60 caracteres depois do lote: como o convite sai antes, ela leva o marcador junto, e nada do código
    # sobra (na ordem inversa sobraria o fim do código; por isso este caso fica fora da conferência da comutação)
    ("logo depois de um endereço", DEVE[5].split(", Setor")[0] + " casa dos fundos " + _URL, 1, MASK, False, False),
]
CONVITE_NAO = ["veja " + MASK_CONVITE + " hoje",                     # o marcador não casa o padrão
               "o TestFlight do app (grupo de teste), TestFlight 4.1 (33)",
               "https://" + _DOM + "/", "https://" + _DOM + "/join/", "https://" + _DOM + "/join/ fim",   # sem o código
               "https://apple.com/join/" + _COD, _DOM + ".br/join/" + _COD,                              # outro domínio
               "CONVITE = re.compile(r'(?i)testflight" + _BS + ".apple" + _BS + ".com/join/[A-Za-z0-9]')"]  # a regra de um conferidor
for rot, t, n, saida, marcador, _comuta in CONVITE_DEVE:
    r, c = mascarar(t)
    ok = (c.get("convite_testflight") == n and _M.CONVITE_TF.search(r) is None and not any(x in r for x in (_COD, _COD[:4], _COD[-4:]))
          and (saida is None or r == saida) and (MASK_CONVITE in r) == marcador)
    falhas += not ok
    print(("ok   " if ok else "FALHA"), "convite:", rot, "->", repr(r))
for t in CONVITE_NAO:
    r, c = mascarar(t)
    ok = r == t and "convite_testflight" not in c
    falhas += not ok
    print(("ok   " if ok else "FALHA"), "convite intacto:", repr(t), "->", repr(r))
_TODOS = [x[1] for x in CONVITE_DEVE] + CONVITE_NAO
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b): tem_convite (que a guarda pública usa para deixar o binário de fora) concorda
# com a troca, caso a caso
f = sum(_M.tem_convite(x[1]) != (x[2] > 0) for x in CONVITE_DEVE) + sum(_M.tem_convite(x) for x in CONVITE_NAO)
falhas += f
print(("ok   " if not f else "FALHA"), "tem_convite concorda com a troca: %d casos, %d falhas" % (len(_TODOS), f))


def _idempotente(t):
    r1 = mascarar(t)[0]
    r2, c2 = mascarar(r1)
    return r2 == r1 and "convite_testflight" not in c2


f = sum(not _idempotente(t) for t in _TODOS)
falhas += f
print(("ok   " if not f else "FALHA"), "idempotente: %d casos, %d falhas" % (len(_TODOS), f))
_SO_O_CONVITE = _M.mascarar_convites
_M.mascarar_convites = lambda t: (t, 0)          # as outras regras sozinhas, sem o convite
try:
    _RESTOS = [(t,) + mascarar(t) for _r, t, _n, _s, _m, comuta in CONVITE_DEVE if comuta]
finally:
    _M.mascarar_convites = _SO_O_CONVITE
f = 0
for t, resto, c_resto in _RESTOS:
    r, c = mascarar(t)
    depois, n = _SO_O_CONVITE(resto)
    f += not (depois == r and n == c.get("convite_testflight") and c_resto == {k: v for k, v in c.items() if k != "convite_testflight"})
falhas += f
print(("ok   " if not f else "FALHA"), "comuta com as outras regras (o convite antes ou depois): %d casos, %d falhas" % (len(_RESTOS), f))
_RXB = re.compile(_M.CONVITE_TF.pattern.encode("ascii"))
f = sum(_RXB.sub(lambda m: MASK_CONVITE.encode("ascii"), t.encode("utf-8")) != _SO_O_CONVITE(t)[0].encode("utf-8") for t in _TODOS)
falhas += f
print(("ok   " if not f else "FALHA"), "a troca em bytes (a do reparo nos preparos) dá o mesmo texto: %d casos, %d falhas" % (len(_TODOS), f))
_SENS = [ast.literal_eval(x.value) for x in ast.parse((Path(__file__).resolve().parent / "guarda_publica.py").read_text(encoding="utf-8")).body
         if isinstance(x, ast.Assign) and any(getattr(y, "id", "") == "SENS" for y in x.targets)]
ok = "convite_testflight" not in {k for k, _ in PII} and MASK_CONVITE != MASK and len(_SENS) == 1 and "convite_testflight" not in _SENS[0]
falhas += not ok
print(("ok   " if ok else "FALHA"), "convite_testflight fora da lista PII e fora do que a guarda pública recusa (SENS)")
print("FALHAS:", falhas)
