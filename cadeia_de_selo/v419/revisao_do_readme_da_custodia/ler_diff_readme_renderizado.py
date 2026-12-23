# -*- coding: utf-8 -*-
"""So leitura. Le o diff do README renderizado (v418 -> v419) para a revisao da gerencia.

Para cada linha acrescentada diz de onde ela vem:
  PARTE    = igual, byte a byte, a uma linha da parte luz_e_lorentz.md (ja conferida contra o handoff);
  HANDOFF  = esta inteira, verbatim, dentro do handoff da v419;
  OUTRA    = nenhuma das duas (dado gerado do selo, ou texto que pede olho).
Para cada par (linha tirada, linha posta) mostra so o que mudou, palavra a palavra.
Confere a medida contra o teto e varre as linhas acrescentadas por padroes que a casa nao escreve.

Uso: python -I -B -X utf8 ler_diff_readme_renderizado.py <diff> <readme> <parte> <handoff> <teto>
"""
import difflib
import hashlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
p_diff, p_readme, p_parte, p_handoff, teto = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])


def rb(p):
    with open(p, "rb") as f:
        return f.read()


def s16(b):
    return hashlib.sha256(b).hexdigest()[:16]


diff_b, readme_b, parte_b, handoff_b = rb(p_diff), rb(p_readme), rb(p_parte), rb(p_handoff)
print("diff    : %d B, sha16 %s" % (len(diff_b), s16(diff_b)))
print("readme  : %d B, sha16 %s, %d linhas, CR %d" % (len(readme_b), s16(readme_b), readme_b.count(b"\n"), readme_b.count(b"\r")))
print("parte   : %d B, sha16 %s" % (len(parte_b), s16(parte_b)))
print("handoff : %d B, sha16 %s" % (len(handoff_b), s16(handoff_b)))
print("teto    : %d B | margem %d B | %s" % (teto, teto - len(readme_b), "DENTRO" if len(readme_b) <= teto else "PASSOU"))
readme = readme_b.decode("utf-8")
parte = parte_b.decode("utf-8").replace("\r\n", "\n")
handoff = handoff_b.decode("utf-8").replace("\r\n", "\n")
print("a parte inteira esta no readme (bytes, sem a linha final):", parte.strip("\n") in readme)
for titulo in ("## Abstract", "## Dedication"):
    print("titulo %r no readme: %d vez(es)" % (titulo, len(re.findall(r"(?m)^" + re.escape(titulo) + r"\b", readme))))
print()

linhas = diff_b.decode("utf-8").split("\n")
linhas_parte = set(l for l in parte.split("\n") if l.strip())


def classe(txt):
    if not txt.strip():
        return "VAZIA"
    if txt in linhas_parte:
        return "PARTE"
    if txt in handoff:
        return "HANDOFF"
    return "OUTRA"


def mostra_par(a, b):
    ta, tb = a.split(" "), b.split(" ")
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        antes = " ".join(ta[max(0, i1 - 5):i1])
        depois = " ".join(ta[i2:i2 + 5])
        print("      ...%s  [-%s-]  {+%s+}  %s..." % (antes, " ".join(ta[i1:i2]), " ".join(tb[j1:j2]), depois))


blocos = []
atual = None
for n, l in enumerate(linhas, 1):
    if l.startswith("@@"):
        atual = {"cab": l, "n": n, "itens": []}
        blocos.append(atual)
    elif atual is not None and l[:1] in ("+", "-", " "):
        atual["itens"].append((n, l[:1], l[1:]))

tot = {"PARTE": 0, "HANDOFF": 0, "OUTRA": 0, "VAZIA": 0}
mais_todas = []
for b in blocos:
    print("=" * 100)
    print("BLOCO da linha %d do diff: %s" % (b["n"], b["cab"][:60]))
    itens = b["itens"]
    i = 0
    while i < len(itens):
        if itens[i][1] == " ":
            i += 1
            continue
        menos, mais = [], []
        while i < len(itens) and itens[i][1] == "-":
            menos.append(itens[i]); i += 1
        while i < len(itens) and itens[i][1] == "+":
            mais.append(itens[i]); i += 1
        for m in mais:
            mais_todas.append(m)
        usados = set()
        pares = []
        if len(menos) == len(mais):
            pares = list(zip(menos, mais))
            usados = set(range(len(mais)))
            sobram_menos = []
        else:
            sobram_menos = []
            for me in menos:
                melhor, qual = 0.0, None
                for k, ma in enumerate(mais):
                    if k in usados or not ma[2].strip():
                        continue
                    r = difflib.SequenceMatcher(None, me[2].split(" "), ma[2].split(" "), autojunk=False).ratio()
                    if r > melhor:
                        melhor, qual = r, k
                if qual is not None and melhor >= 0.5:
                    usados.add(qual)
                    pares.append((me, mais[qual]))
                else:
                    sobram_menos.append(me)
        for me, ma in pares:
            c = classe(ma[2])
            tot[c] += 1
            print("  PAR  -%d (%d B)  +%d (%d B)  [a nova: %s]" % (me[0], len(me[2].encode("utf-8")), ma[0], len(ma[2].encode("utf-8")), c))
            print("      comeca: %s" % ma[2][:110])
            mostra_par(me[2], ma[2])
        for me in sobram_menos:
            print("  SAIU -%d (%d B): %s" % (me[0], len(me[2].encode("utf-8")), me[2]))
        for k, ma in enumerate(mais):
            if k in usados:
                continue
            c = classe(ma[2])
            tot[c] += 1
            if c == "VAZIA":
                continue
            if c in ("PARTE", "HANDOFF"):
                print("  ENTROU +%d (%d B) [%s]: %s..." % (ma[0], len(ma[2].encode("utf-8")), c, ma[2][:110]))
            else:
                print("  ENTROU +%d (%d B) [OUTRA], inteira:" % (ma[0], len(ma[2].encode("utf-8"))))
                print("      " + ma[2])

print("=" * 100)
print("linhas acrescentadas por classe:", tot, "| total", sum(tot.values()))
print()
print("VARREDURA das linhas acrescentadas (fora da PARTE, que ja foi lida):")
padroes = ["\u00ab", "\u00bb", "\u03b1\u00b2", "\u03b1\u2082", "ALPHA2", "alpha_2", "alpha2", "p\u00f3s-di", "post-di", "postdi",
           "onfirm", "ONFIRM", "n\u00e3o provou", "not prove", "sem leitor", "sem o leitor", "without the reader", "without a reader",
           "sorry", "0.0120", "0,0120", "Clay", "P = NP", "P=NP", "AlvoFechamentoComputacional", "AFronteira"]
for pad in padroes:
    ach = []
    for n, s, txt in mais_todas:
        if classe(txt) == "PARTE":
            continue
        for m in re.finditer(re.escape(pad), txt):
            ach.append((n, txt[max(0, m.start() - 70):m.end() + 70]))
    print("  %-28r %d" % (pad, len(ach)))
    for n, ctx in ach[:12]:
        print("        +%d: ...%s..." % (n, ctx.replace("\n", " ")))
print()
print("o mesmo, no README inteiro (contagem):")
for pad in padroes:
    print("  %-28r %d" % (pad, readme.count(pad)))
