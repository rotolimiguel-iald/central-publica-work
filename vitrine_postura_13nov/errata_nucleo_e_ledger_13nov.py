# -*- coding: utf-8 -*-
"""A parte `nucleo.md` do README e a entrada do LEDGER (13/11/2026, claude-site-custodia; decisão 4 do operador de 13/11; de acordo da c1).

  nucleo.md  a linha 1 da tabela passa de «**[POSTULATE]** (irreducible)» ao texto README_NUCLEO_LINHA1; do parágrafo «What the gate does NOT
             mean» até o fim da parte (o núcleo em português, a régua e as três notas «Beside») entra o texto README_NUCLEO_GATE e uma linha
             que diz onde o texto anterior ficou. Os dois textos são lidos do arquivo ratificado (nunca digitados aqui).
  LEDGER.md  só acréscimo, no fim: a entrada datada desta revisão, com o bloco «The core on one page» INTEIRO como estava publicado (lido do
             README do commit publicado, por git show), dentro de um bloco de código (nada dele é lido como estado corrente).
Uso: python -X utf8 <este> --partes <pasta readme_partes> [--ledger <LEDGER.md>] [--gravar]
Sem --gravar só mostra o que faria. Backup de bytes; idempotente pela marca."""
import argparse, hashlib, json, subprocess, sys, time
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
RAT = CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json"
ap = argparse.ArgumentParser()
ap.add_argument("--partes", required=True)
ap.add_argument("--ledger")
ap.add_argument("--gravar", action="store_true")
a = ap.parse_args()
T = json.loads(RAT.read_text(encoding="utf-8"))["textos"]
GATE, LINHA1 = T["README_NUCLEO_GATE"]["texto"], T["README_NUCLEO_LINHA1"]["texto"]
MARCA_N = "**What the gate means, above all.**"
NOTA = ("*Revised on 13/11/2026 by the author’s decision; the text of this block as it stood until then (with the Portuguese core and the three “Beside” notes) "
        "is kept whole in [`LEDGER.md`]({{url:ledger}}).*")
TS = time.strftime("%Y%m%d_%H%M%S")


def gravar(p, novo, velho, sufixo, cresce=None):
    if not a.gravar:
        print("   (sem --gravar) %s: %d -> %d B" % (p.name, len(velho), len(novo)))
        return
    bak = p.with_name(p.name + ".bak_%s_%s" % (TS, sufixo))
    bak.write_bytes(velho)
    assert bak.read_bytes() == velho
    tmp = p.with_name(p.name + ".tmp_nuc")
    tmp.write_bytes(novo)
    assert tmp.read_bytes() == novo and (cresce is None or (len(novo) > len(velho)) == cresce)
    tmp.replace(p)
    print("   gravado %s: %d -> %d B | antes sha16 %s | depois sha16 %s | backup %s" % (p.name, len(velho), len(novo), hashlib.sha256(velho).hexdigest()[:16], hashlib.sha256(novo).hexdigest()[:16], bak.name))


# ------------------------------------------------------------------ nucleo.md
pn = Path(a.partes) / "nucleo.md"
b = pn.read_bytes()
assert b"\r\n" not in b, "nucleo.md deixou de ser LF - PARAR"
s = b.decode("utf-8")
if MARCA_N in s:
    print("nucleo.md: já revisado")
else:
    L1a = "| **[POSTULATE]** (irreducible) |"
    assert s.count(L1a) == 1, s.count(L1a)
    s2 = s.replace(L1a, "| " + LINHA1 + " |")
    ini = "**What the gate does NOT mean.** It does"
    assert s2.count(ini) == 1
    i = s2.index(ini)
    cauda = s2[i:]
    for deve in ("### Português — o núcleo", "> ⚠ **Beside (07/10/2026, the operator’s ruling):**", "> ⚠ **Beside ({{selo.versao}}):**", "> ⚠ **Beside (v385):**"):
        assert cauda.count(deve) == 1, "a cauda que sai não tem «%s» uma vez - PARAR" % deve
    assert cauda.endswith("(seal: `the_axiom_reading_v385`).\n\n"), "o fim da parte não é o esperado - PARAR"
    assert "|" not in LINHA1.replace("\\|", ""), "o texto da linha 1 tem barra vertical (quebra a tabela) - PARAR"
    s2 = s2[:i] + GATE + "\n\n"   # (13/11/2026, o teto do README): a linha «Revised on…» sai (a seção «The ledger», logo abaixo, e a entrada do LEDGER dizem onde o texto anterior mora)
    n = s2.encode("utf-8")
    print("nucleo.md: %d -> %d B (%+d)" % (len(b), len(n), len(n) - len(b)))
    gravar(pn, n, b, "nucleo_13nov", cresce=False)

# ------------------------------------------------------------------ LEDGER.md (só acréscimo)
if a.ledger:
    pl = Path(a.ledger)
    lb = pl.read_bytes()
    assert b"\r\n" not in lb, "LEDGER.md deixou de ser LF - PARAR"
    lt = lb.decode("utf-8")
    TIT = "### The showcase revised: the statement of the H0DN × BG1 result and the README core (2026-11-13)"
    if TIT in lt:
        print("LEDGER.md: a entrada já está")
    else:
        head = subprocess.run(["git", "-C", str(TB), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        rd = subprocess.run(["git", "-C", str(TB), "show", "HEAD:README.md"], capture_output=True).stdout.decode("utf-8")
        i0, i1 = rd.index("## ✦ The core on one page"), rd.index("## The ledger")
        bloco = rd[i0:i1].rstrip("\n")
        assert "```" not in bloco and "What the gate does NOT mean" in bloco and "### Português — o núcleo" in bloco and bloco.count("Beside (") == 3
        x1, x3, x4 = (json.loads(RAT.read_text(encoding="utf-8"))["oracoes"][k]["texto"] for k in ("X1", "X3", "X4"))
        entrada = (
            "\n" + TIT + "\n\n"
            "Beside the custody of v411 (written on 2026-11-13 by the custody session of the Central, on the author’s order and ratification of that day; "
            "the texts and the table of their origin are pinned by sha256 in the Central): the front pages of this repository and of the site were revised to state "
            "the result of the test in the author’s term and with both lines side by side. " + x1 + ". " + x3 + ". " + x4 + ". "
            "The seven reservations written before the opening and what the test does not decide stay in `ESTADO_ATUAL.md`. No number changed; the seal, the kernel and the gate did not move. "
            "In the README, the block «The core on one page» was revised: the paragraph «What the gate does NOT mean», its Portuguese core and its three «Beside» notes "
            "gave way to one paragraph built from those same notes. The text of that block as it was published until this revision (README of commit `" + head[:8] + "`) is kept "
            "below, whole; it is a record, not the current reading.\n\n"
            "```text\n" + bloco + "\n```\n")
        ln = (lt + entrada).encode("utf-8")
        print("LEDGER.md: %d -> %d B (+%d; o bloco guardado tem %d B, do README do commit %s)" % (len(lb), len(ln), len(ln) - len(lb), len(bloco.encode("utf-8")), head[:8]))
        assert ln.startswith(lb), "o LEDGER só recebe acréscimo - PARAR"
        gravar(pl, ln, lb, "vitrine_13nov", cresce=True)
