# -*- coding: utf-8 -*-
"""So leitura. Revisao da gerencia do ajuste de dois marcadores das fatias do site (secoes_fatias.json).

Confere: (1) que entre a copia de antes e o arquivo de agora so mudaram os campos ditos;
(2) que, em cada trecho mudado, o texto recortado do artigo da v419 com os marcadores novos e' o mesmo
paragrafo que o recortado do artigo da v418 com os marcadores velhos (mostra a diferenca palavra a palavra);
(3) que o marcador novo de inicio e' unico no artigo da v419 e o trecho cabe no teto.

Uso: python -I -B -X utf8 conferir_marcadores_secoes.py <json_antes> <json_agora> <artigo_v418> <artigo_v419> <artigo_v419_selado>
"""
import difflib
import hashlib
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
p_antes, p_agora, p_a418, p_a419, p_selado = sys.argv[1:6]
TETO = 4000


def rb(p):
    with open(p, "rb") as f:
        return f.read()


def s16(b):
    return hashlib.sha256(b).hexdigest()[:16]


ba, bg, a418, a419, sel = rb(p_antes), rb(p_agora), rb(p_a418), rb(p_a419), rb(p_selado)
print("json antes : %d B, sha16 %s, CRLF %d de %d" % (len(ba), s16(ba), ba.count(b"\r\n"), ba.count(b"\n")))
print("json agora : %d B, sha16 %s, CRLF %d de %d" % (len(bg), s16(bg), bg.count(b"\r\n"), bg.count(b"\n")))
print("artigo v418: %d B, sha16 %s" % (len(a418), s16(a418)))
print("artigo v419: %d B, sha16 %s | igual ao selado do Nos (bytes): %s (selado sha16 %s)" % (len(a419), s16(a419), a419 == sel, s16(sel)))
antes, agora = json.loads(ba.decode("utf-8")), json.loads(bg.decode("utf-8"))
assert isinstance(antes, list) and len(antes) == len(agora), (type(antes), len(antes), len(agora))
print("fatias: %d | trechos: %d" % (len(agora), sum(len(f["trechos"]) for f in agora)))

dif = []
for fa, fg in zip(antes, agora):
    assert set(fa) == set(fg), (fa.get("slug"), set(fa) ^ set(fg))
    for k in fa:
        if k != "trechos" and fa[k] != fg[k]:
            dif.append((fa["slug"], 0, k, fa[k], fg[k]))
    assert len(fa["trechos"]) == len(fg["trechos"]), fa["slug"]
    for n, (ta, tg) in enumerate(zip(fa["trechos"], fg["trechos"]), 1):
        assert set(ta) == set(tg), (fa["slug"], n)
        for k in ta:
            if ta[k] != tg[k]:
                dif.append((fa["slug"], n, k, ta[k], tg[k]))
print("campos que mudaram: %d" % len(dif))
for d in dif:
    print("   %s / trecho %d / %s: %r -> %r" % d)
print()


def recorta(art, ini, fim):
    bi, bf = ini.encode("utf-8"), fim.encode("utf-8")
    c = art.count(bi)
    if c == 0:
        return c, None
    s0 = art.find(bi)
    e0 = art.find(bf, s0 + len(bi))
    if e0 < 0:
        return c, None
    return c, art[s0:e0 + len(bf)]


for slug, n, k, velho, novo in dif:
    if n == 0:
        continue
    fa = next(f for f in antes if f["slug"] == slug)
    fg = next(f for f in agora if f["slug"] == slug)
    ta, tg = fa["trechos"][n - 1], fg["trechos"][n - 1]
    print("=" * 100)
    print("%s / trecho %d (campo %s)" % (slug, n, k))
    for kk in tg:
        if kk in ("inicio", "fim"):
            print("   %s: antes %r | agora %r" % (kk, ta[kk], tg[kk]))
        else:
            v = tg[kk]
            print("   %s: %s" % (kk, (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))[:700]))
    c418, r418 = recorta(a418, ta["inicio"], ta["fim"])
    c419, r419 = recorta(a419, tg["inicio"], tg["fim"])
    cv419, _ = recorta(a419, ta["inicio"], ta["fim"])
    print("   marcador velho de inicio: %d vez(es) no artigo v418; %d no v419" % (c418, a419.count(ta["inicio"].encode("utf-8"))))
    print("   marcador velho de fim, depois do inicio novo, no v419: %s" % ("presente" if a419.find(ta["fim"].encode("utf-8"), a419.find(tg["inicio"].encode("utf-8"))) >= 0 else "ausente"))
    print("   marcador novo de inicio : %d vez(es) no artigo v419; %d no v418" % (c419, a418.count(tg["inicio"].encode("utf-8"))))
    assert r418 is not None and r419 is not None
    print("   trecho v418: %d B | trecho v419: %d B | teto %d | %s" % (len(r418), len(r419), TETO, "CABE" if len(r419) <= TETO else "PASSA"))
    t418, t419 = r418.decode("utf-8"), r419.decode("utf-8")
    w418, w419 = t418.split(), t419.split()
    sm = difflib.SequenceMatcher(None, w418, w419, autojunk=False)
    print("   semelhanca palavra a palavra: %.4f (%d palavras -> %d)" % (sm.ratio(), len(w418), len(w419)))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            print("      [-%s-] {+%s+}" % (" ".join(w418[i1:i2]), " ".join(w419[j1:j2])))
    print("   --- o trecho da v419, inteiro:")
    print(t419)
    print("   --- o trecho da v418, inteiro:")
    print(t418)
