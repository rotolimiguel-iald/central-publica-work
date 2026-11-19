# -*- coding: utf-8 -*-
"""Só leitura: mostra, das superfícies regeradas em 13/11, as linhas que a errata da vitrine mudou (para conferir a olho)."""
import re
from pathlib import Path

TB, V = Path(r"C:\IALD\Artigo\the_boundary"), Path(r"C:\IALD\Site\tgl\v3.0")


def show(tag, t, n=700):
    print("[%s] %s%s\n" % (tag, t[:n], " …(%d)" % len(t) if len(t) > n else ""))


rb = (TB / "read-brief.md").read_text(encoding="utf-8")
i = rb.index("> **TL;DR")
b = rb[i:rb.index("\n\n", i)]
print("TL;DR: %d caracteres" % len(b))
show("rb Nature", [x for x in b.split("\n") if x.startswith("> Nature")][0])
k = rb.index("## 4. What is not yet proved")
show("rb §4", rb[k:k + 1100].split("\n\n")[1], 900)
k = rb.index("**Em português, em cinco linhas.**")
l = rb[k:rb.index("\n", k)]
show("rb PT", l[l.index("e **ainda não confirmada**"):], 520)
print("read-brief.md bytes", len(rb.encode()))
ls = (V / "llms.txt").read_text(encoding="utf-8")
for pat in ("> Nature", "a leitura corrente da natureza", "O unico elo"):
    k = ls.index(pat)
    show("site llms ~" + pat[:14], ls[max(0, k - 140):k + 330].replace("\n", " ⏎ "), 480)
print("site llms.txt ASCII:", ls.isascii(), [c for c in sorted(set(ls)) if ord(c) > 127][:12])
im = (V / "index.md").read_text(encoding="utf-8").split("\n")
for n in (11, 13):
    show("index.md L%d" % (n + 1), im[n], 520)
show("index.md item 6", [x for x in im if x.startswith("6. ")][0], 700)
s1 = (TB / "secoes" / "01-o-um-absoluto.md").read_text(encoding="utf-8").split("\n")
show("secoes/01 L4", s1[3][-330:])
show("selo-cartao", (TB / "secoes" / "selo-cartao.md").read_text(encoding="utf-8")[:520])
ml = (TB / "llms.txt").read_text(encoding="utf-8")
k = ml.index("> ESTATUTO")
l = ml[k:ml.index("\n", k)]
show("espelho llms ESTATUTO (fim)", l[-760:], 760)
k = ml.index("o unico elo")
show("espelho llms elo", ml[k - 200:k + 260], 470)
h = (V / "index.html").read_text(encoding="utf-8")
k = h.index('<header id="porta-texto"')
show("porta-texto", re.sub(r"<[^>]+>", "", h[k:h.index("</header>", k)])[:700], 700)
m = re.search(r'<div class="pred-card"><div class="pred-lbl proved" data-i18n="pred\.st\.h0dn">.*?</div></div>', h)
show("cartão de Hubble (HTML)", m.group(0), 1300)
k = h.index('<script type="application/ld+json">')
ld = h[k:h.index("</script>", k)]
print("JSON-LD: %d B; «seven reservations» %d vez(es); «below 5» %d" % (len(ld.encode()), ld.count("seven reservations"), ld.count("below 5")))
s6 = (TB / "secoes" / "06-o-estatuto-da-gravidade-quantica.md").read_text(encoding="utf-8")
k = s6.index("## In short (EN)")
show("secoes/06 In short", s6[k:k + 1500], 1500)
print("tamanhos: secoes/06 %d B | llms-full %d B | index.md %d B | index.html %d B" % (len(s6.encode()), (V / "llms-full.txt").stat().st_size, (V / "index.md").stat().st_size, (V / "index.html").stat().st_size))
