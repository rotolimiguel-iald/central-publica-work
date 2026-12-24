# -*- coding: utf-8 -*-
r"""Commit «ferramentas(23/12)» da custódia v419 (claude-site-custodia): só tools/custodia_g1/readme_pinado.py e tools/custodia_g1/espelho.py,
o teto do README de 81.920 para 98.304 bytes (decisoes\TETO_README_v3_23dez.json; revisado pela gerência c1, item 4 de
REVISAO_C1_README_v419_23dez.txt).

Sem argumento: confere e mostra a mensagem (nada gravado). Confere, lendo por script:
  - o diff de cada arquivo tem só as linhas do teto (numstat esperado: readme_pinado +6 -1; espelho +2 -1) e cada linha trocada fala do teto;
  - o fim de linha é o do blob do HEAD (espelho.py CRLF, readme_pinado.py LF);
  - nada mais está no índice (o commit é por caminho, --only);
  - os números da mensagem vêm dos arquivos (decisão, revisão, README do espelho no HEAD, recibo dos marcadores).
--mensagem: grava a mensagem proposta em commit_ferramentas_v419.txt (para a gerência ler antes do push; nunca sobrescreve).
--aplicar: exige commit_ferramentas_v419.txt igual à mensagem calculada; faz o commit dos dois caminhos e o push de main; confere HEAD = upstream
e o blob de cada arquivo no HEAD = os bytes do disco; grava RECIBO_COMMIT_FERRAMENTAS_v419.json. Não usa --no-verify nem força nada."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = CEN / "work" / "custodia_v419_23dez"
ARQS = ["tools/custodia_g1/readme_pinado.py", "tools/custodia_g1/espelho.py"]
NUMSTAT = {"tools/custodia_g1/readme_pinado.py": (6, 1), "tools/custodia_g1/espelho.py": (2, 1)}
DEC = CEN / "work" / "custodia_G1" / "decisoes" / "TETO_README_v3_23dez.json"
REV = W / "REVISAO_C1_README_v419_23dez.txt"
# AO LADO (23/12/2026, 17h16): achado da gerência c1 (as aspas angulares do "motivo" do recibo original não marcam fala do operador). O commit
# cita o recibo r2, ao lado do original (que a ACOM cita por sha256), e a mensagem regerada vai em _r2.txt, ao lado da que a c1 leu
# (commit_ferramentas_v419.txt); o de acordo dela vale nos dois casos (mensagem das 17h15).
REC_MARC = W / "RECIBO_MARCADORES_SECOES_v419_r2.json"
MSG_P = W / "commit_ferramentas_v419_r2.txt"
RECIBO = W / "RECIBO_COMMIT_FERRAMENTAS_v419.json"
COAUTOR = "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(repo, *a, binario=False, checar=True):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *a], capture_output=True)
    if checar and r.returncode != 0:
        sys.exit("git %s falhou (rc %d): %s" % (" ".join(a), r.returncode, r.stderr.decode("utf-8", "replace")[-800:]))
    return r.stdout if binario else r.stdout.decode("utf-8", "replace").strip()


def conferir():
    # nada no índice
    staged = [l for l in git(CEN, "diff", "--cached", "--name-only").splitlines() if l.strip()]
    assert not staged, "há arquivos no índice: %s" % staged
    # numstat e linhas trocadas
    for a in ARQS:
        ns = git(CEN, "diff", "--numstat", "--", a).split()
        assert ns and (int(ns[0]), int(ns[1])) == NUMSTAT[a], (a, ns)
        diff = git(CEN, "diff", "-U0", "--", a, binario=True).decode("utf-8")
        trocadas = [l for l in diff.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
        for l in trocadas:
            assert ("TETO" in l or "teto" in l or "98.304" in l or "98304" in l or "81920" in l or "ao degrau" in l
                    or "AO LADO" in l or "bytes (96 KiB)" in l or "O operador pediu" in l or "de 01/12" in l), (a, l)
        # fim de linha igual ao do HEAD
        head_b = git(CEN, "show", "HEAD:" + a, binario=True)
        disco_b = (CEN / a).read_bytes()
        head_crlf = head_b.count(b"\r\n") == head_b.count(b"\n")
        disco_crlf = disco_b.count(b"\r\n") == disco_b.count(b"\n")
        head_lf = b"\r\n" not in head_b
        disco_lf = b"\r\n" not in disco_b
        assert (head_crlf and disco_crlf) or (head_lf and disco_lf), (a, "fim de linha mudou")
        print("%s: numstat %s; %d linhas trocadas, todas do teto; fim de linha %s preservado" % (a, NUMSTAT[a], len(trocadas), "CRLF" if head_crlf else "LF"))


def mensagem():
    dec = json.loads(DEC.read_text(encoding="utf-8"))
    assert dec["teto_anterior_bytes"] == 81920 and dec["teto_novo_bytes"] == 98304
    ordem16 = dec["ordem_sha256"][:16]
    ordemant16 = dec["ordem_anterior_sha256"][:16]
    for p_rel, s in ((dec["ordem"], dec["ordem_sha256"]), (dec["ordem_anterior"], dec["ordem_anterior_sha256"])):
        assert sha((CEN / p_rel).read_bytes()) == s, p_rel
    rev_b = REV.read_bytes()
    assert sha(rev_b) == dec["revisao_da_gerencia_arquivo"]["sha256"]
    assert "4. O teto em 98.304 B: de acordo." in rev_b.decode("utf-8")
    readme_b = git(TB, "show", "HEAD:README.md", binario=True)
    margem = dec["teto_novo_bytes"] - len(readme_b)
    assert margem > 0
    rec16 = sha(REC_MARC.read_bytes())[:16]

    def n(x):
        return format(x, ",").replace(",", ".")

    corpo = [
        "ferramentas(23/12): a custodia da v419 - o teto do README passa a 98.304 bytes",
        "",
        "- tools/custodia_g1/readme_pinado.py: TETO 81920 -> 98304 (96 KiB, o degrau seguinte de 16 KiB). O operador pediu em 20/12 a constante",
        "  da luz e o estatuto da assinatura de Lorentz no README (bytes, sha16 %s); pela fala de 01/12 (sha16 %s), o README pode crescer," % (ordem16, ordemant16),
        "  e o defeito e a informacao essencial invisivel e sem indice. 98.304 bytes ficam abaixo do corte medido de ~100.000 caracteres por",
        "  documento de um leitor real (19/09/2026): o README segue numa leitura so.",
        "- tools/custodia_g1/espelho.py: TETO_README 81920 -> 98304 (a conferencia do E08 e do E08B le o mesmo teto); fim de linha CRLF preservado.",
        "Registro: work/custodia_G1/decisoes/TETO_README_v3_23dez.json. O README da v419 no espelho tem %s bytes (margem de %s)." % (n(len(readme_b)), n(margem)),
        "Revisado pela gerencia c1 antes de aplicar (work/custodia_v419_23dez/REVISAO_C1_README_v419_23dez.txt, sha16 %s, item 4;" % sha(rev_b)[:16],
        "construtor diferente do revisor).",
        "Fora do git, com recibo: dois marcadores literais do tools/secoes_fatias.json da bancada do site acompanham a forma do artigo selado",
        "da v419 (work/custodia_v419_23dez/RECIBO_MARCADORES_SECOES_v419_r2.json, sha16 %s), revisados pela gerencia c1." % rec16,
        "Nenhuma destas mudancas move o gate.",
        "",
        COAUTOR,
        "",
    ]
    return "\n".join(corpo)


def main():
    conferir()
    msg = mensagem()
    print("----- mensagem proposta (%d bytes) -----" % len(msg.encode("utf-8")))
    print(msg)
    if "--mensagem" in sys.argv:
        if MSG_P.exists():
            if MSG_P.read_bytes() == msg.encode("utf-8"):
                print("já existe, igual:", MSG_P)
                return
            sys.exit("já existe e difere, não sobrescrevo: %s" % MSG_P)
        tmp = MSG_P.with_name(MSG_P.name + ".tmp")
        tmp.write_bytes(msg.encode("utf-8"))
        os.replace(tmp, MSG_P)
        print("gravada:", MSG_P, MSG_P.stat().st_size, "B, sha256", sha(MSG_P.read_bytes()))
        return
    if "--aplicar" not in sys.argv:
        print("SECO: nada gravado (use --mensagem, depois --aplicar)")
        return
    assert MSG_P.exists() and MSG_P.read_bytes() == msg.encode("utf-8"), "a mensagem gravada não é a calculada"
    antes = git(CEN, "rev-parse", "HEAD")
    assert antes == git(CEN, "rev-parse", "@{u}"), "a Central não está em dia com o remoto antes do commit"
    git(CEN, "commit", "-F", str(MSG_P), "--", *ARQS)
    novo = git(CEN, "rev-parse", "HEAD")
    assert novo != antes
    assert git(CEN, "log", "-1", "--format=%s").startswith("ferramentas(23/12): a custodia da v419")
    mudados = sorted(l for l in git(CEN, "show", "--name-only", "--format=", novo).splitlines() if l.strip())
    assert mudados == sorted(ARQS), mudados
    push = subprocess.run(["git", "-C", str(CEN), "push", "origin", "main"], capture_output=True)
    print("push rc", push.returncode, push.stderr.decode("utf-8", "replace")[-400:])
    assert push.returncode == 0, "push falhou"
    git(CEN, "fetch", "origin", "main")
    assert git(CEN, "rev-parse", "HEAD") == git(CEN, "rev-parse", "origin/main") == novo
    blobs = {}
    for a in ARQS:
        blob_head = git(CEN, "rev-parse", "%s:%s" % (novo, a))
        blob_disco = git(CEN, "hash-object", "--", a)
        assert blob_head == blob_disco, (a, blob_head, blob_disco)
        blobs[a] = {"blob": blob_head, "sha256_disco": sha((CEN / a).read_bytes())}
    rec = {"schema": "iald.custodia.recibo_commit_ferramentas/v1", "versao": "v419", "quem": "claude-site-custodia",
           "commit_antes": antes, "commit": novo, "upstream_depois": git(CEN, "rev-parse", "origin/main"), "arquivos": blobs,
           "mensagem": str(MSG_P), "mensagem_sha256": sha(MSG_P.read_bytes())}
    t = json.dumps(rec, ensure_ascii=False, indent=1)
    if RECIBO.exists():
        sys.exit("o recibo já existe, não sobrescrevo: %s" % RECIBO)
    tmp = RECIBO.with_name(RECIBO.name + ".tmp")
    tmp.write_bytes(t.encode("utf-8"))
    os.replace(tmp, RECIBO)
    print(t)
    print("gravado:", RECIBO)


if __name__ == "__main__":
    main()
