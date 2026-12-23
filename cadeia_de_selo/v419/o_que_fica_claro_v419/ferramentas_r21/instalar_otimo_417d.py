"""Install in the manager's channel the module OOtimoEOPerfeito as its author fixed it at a later commit of the pull request 11
(the bytes of the commit), in place of the form the manager had composed. Nothing is lost: the composed form that leaves the
channel and its account are kept beside the first reading, under names that say which form they are; the channel file gets a
byte backup beside it; and the registrar is changed by exact replacements (a JSON for trocar.py is written, not applied here).

usage: python -I -B -X utf8 instalar_otimo_417d.py <staging folder of the later commit> <folder of the v419 chain> <out folder>
"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
COMMIT = "417d9cbd8e379ea2497ca0f1607ae3c7854a3454"
NOME = "OOtimoEOPerfeito.lean"
NOVA = "origem_pr11_22dez_2"


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git_blob(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def wr_novo(p, b):
    assert not os.path.exists(p), ("refuses to overwrite", p)
    with open(p + ".tmp", "wb") as f:
        f.write(b)
    assert rd(p + ".tmp") == b
    os.replace(p + ".tmp", p)


def main():
    stg, V, out = sys.argv[1], sys.argv[2], sys.argv[3]
    G = os.path.join(V, "gerencia_v419")
    nova = os.path.join(G, NOVA)
    velha = os.path.join(G, "origem_pr11_22dez")
    canal = os.path.join(G, "TGLExt", "Fronteira418", NOME)
    reg = os.path.join(V, "registrar_gerencia_v419.py")

    pj_b = rd(os.path.join(stg, "PROCEDENCIA.json"))
    pj = json.loads(pj_b)
    assert pj["commit"] == COMMIT, pj["commit"]
    it = [a for a in pj["arquivos"] if a["arquivo"] == NOME]
    assert len(it) == 1
    b = rd(os.path.join(stg, NOME))
    assert sha(b) == it[0]["sha256"] and git_blob(b) == it[0]["blob"] and b"\r" not in b
    for palavra in (b"#eval", b"run_cmd", b"IO.", b"native_decide", b"unsafe ", b"\naxiom "):
        assert palavra not in b, ("a word that asks for a reading before compiling", palavra)

    # the registrar: three exact replacements, checked here to occur exactly once
    src = rd(reg).decode("utf-8")
    v1 = ("    # folds, the bytes of the commit; the optimum and the perfect, composed (one option line: CONTA_OOtimoEOPerfeito.json)\n")
    n1 = ("    # folds, the bytes of the commit; the optimum and the perfect, the bytes of a still later commit (%s), where its\n"
          "    # author made it compile in the box (the two forms the manager had composed before that stay beside the first\n"
          "    # reading, in origem_pr11_22dez, as records: they are not read here)\n" % NOVA)
    v2 = '    ("TGLExt/Fronteira418/OOtimoEOPerfeito.lean", "OOtimoEOPerfeito.lean", "PR_COMPOSTO"),\n'
    n2 = '    ("TGLExt/Fronteira418/OOtimoEOPerfeito.lean", "OOtimoEOPerfeito.lean", "PR"),\n'
    m = re.search(r'ORIGEM_PR_DE = \{n: "origem_pr11_22dez" for n in \("ACasaForaDoBalde\.lean", "AsSetasComOsNomes\.lean", '
                  r'"AsTresDobras\.lean",\n +"OOtimoEOPerfeito\.lean"\)\}\n', src)
    assert m, "the two lines of ORIGEM_PR_DE are not as expected"
    v3 = m.group(0)
    n3 = ('ORIGEM_PR_DE = {n: "origem_pr11_22dez" for n in ("ACasaForaDoBalde.lean", "AsSetasComOsNomes.lean", "AsTresDobras.lean")}\n'
          '# (22/12, 10h) the optimum and the perfect: read once more, at a commit where its author changed the proof of the last theorem\n'
          'ORIGEM_PR_DE["OOtimoEOPerfeito.lean"] = "%s"\n' % NOVA)
    for v in (v1, v2, v3):
        assert src.count(v) == 1, ("old text not exactly once in the registrar", v[:70])
    os.makedirs(out, exist_ok=True)
    tj = os.path.join(out, "troca_registrar_R12c.json")
    wr_novo(tj, (json.dumps([[v1, n1], [v2, n2], [v3, n3]], ensure_ascii=False, indent=1) + "\n").encode("utf-8"))

    # 1. the origin folder of the later reading
    assert not os.path.exists(nova), ("the folder already exists", nova)
    os.makedirs(nova)
    wr_novo(os.path.join(nova, NOME), b)
    wr_novo(os.path.join(nova, "PROCEDENCIA.json"), pj_b)

    # 2. the composed form that leaves the channel and its account stay beside the first reading, as records
    atual = rd(canal)
    conta_p = os.path.join(velha, "CONTA_OOtimoEOPerfeito.json")
    conta_b = rd(conta_p)
    assert json.loads(conta_b)["composto"]["sha256"] == sha(atual), "the channel file is not the composed form of the account"
    wr_novo(os.path.join(velha, "OOtimoEOPerfeito_composto_c2.lean"), atual)
    alvo_conta = os.path.join(velha, "CONTA_OOtimoEOPerfeito_c2.json")
    assert not os.path.exists(alvo_conta)
    os.rename(conta_p, alvo_conta)
    assert rd(alvo_conta) == conta_b and not os.path.exists(conta_p)

    # 3. the channel file: byte backup beside, then the bytes of the commit
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    bak = "%s.bak_%s_%s" % (canal, ts, sha(atual)[:8])
    wr_novo(bak, atual)
    with open(canal + ".tmp", "wb") as f:
        f.write(b)
    assert rd(canal + ".tmp") == b
    os.replace(canal + ".tmp", canal)
    assert rd(canal) == b

    thm = len(re.findall(r"(?m)^(?:theorem|lemma)\s+\S+", b.decode("utf-8")))
    print("canal: %s | %d B | sha16 %s | blob %s | %d teoremas | backup %s" % (NOME, len(b), sha(b)[:16], git_blob(b)[:12], thm,
                                                                              os.path.basename(bak)))
    print("origem nova: %s (commit %s)" % (NOVA, COMMIT[:12]))
    print("registros ao lado da primeira leitura: OOtimoEOPerfeito_composto_c2.lean sha16 %s | CONTA_OOtimoEOPerfeito_c2.json sha16 %s" % (
        sha(atual)[:16], sha(conta_b)[:16]))
    print("trocas do registrador: %s (3 trocas, %d B)" % (os.path.basename(tj), os.path.getsize(tj)))


if __name__ == "__main__":
    main()
