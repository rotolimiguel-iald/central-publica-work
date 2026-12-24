# -*- coding: utf-8 -*-
"""registrar_gerencia_v420.py -- (by hand; mold v419\\registrar_gerencia_v419.py) the manifest of the modules of the manager's channel of
the v420 (gerencia_v420\\TGLExt\\...). The v420 has no channel of frozen pull requests: its three modules come by this channel.
  * two modules of the pull request 15 of the public repository, at one commit, whose bytes are kept beside the channel
    (origem_pr15_23dez, with MANIFESTO_ORIGEM_PR15.json: repository, commit, path, sha256 and size of each file, checked here). The channel
    file is the file of the commit with ONE change, in the header comment only: the paragraph that transcribed dated speech is out (the
    module states the reading in its own words under «Leitura usada aqui [ONTO]:»). This tool re-reads each original and checks that the
    import lines are the same and that the code outside the comments is the same;
  * one module WRITTEN BY THE MANAGER in the derivation bench of 23/12 from the sentence of the author of that day; the channel file is the
    draft of the bench, byte for byte, checked here.
For each module: its sha256 and git blob, its theorems, its imports, its procedencia and the receipt of its compilation against the built
sandbox (gerencia_v420\\compilacao\\<Modulo>_compilar_N.log, by compilar_gerencia_v420.py: rc 0, no error, no warning, no sorry; every
theorem's `#print axioms` inside the trio). MODULOS is in dependency order. Refuses to write when any check fails.
usage: python -I -B -X utf8 registrar_gerencia_v420.py"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "gerencia_v420")
OUT = os.path.join(G, "MANIFESTO_GERENCIA_v420.json")
CUNH = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
# the word of the author of 23/12/2026, by bytes: the pull request 15 is «o final para fecharmos a v420», and the sentence the stone derives
ORDEM = os.path.join(CUNH, "OPERADOR_23dez_ja_esta_no_git_pull_15_o_final_para_fecharmos_a_v420_a_fronteira_custo_existencial_do_feixo_"
                           "referencial_do_nome_verbatim.txt")
ORDEM_SHA256 = "db16e086a637ebd092f51c3c6f0c57c459f29ec3a49641c655d25a322bd4b7ab"
ORIGEM_PR = os.path.join(G, "origem_pr15_23dez")
BANCADA = r"C:\IALD\Central de Patentes\work\bancada_de_derivacao\20261223_a_fronteira_e_o_custo_existencial_do_feixe"
MODULOS = [   # (rel in the channel, original file, kind)
    ("TGLExt/Fronteira418/OOperadorDaFronteira.lean", "OOperadorDaFronteira.lean", "PR15"),
    ("TGLExt/Fronteira418/APonteDaLegendreEORelogioDoPiso.lean", "APonteDaLegendreEORelogioDoPiso.lean", "PR15"),
    ("TGLExt/AFronteiraEOCustoExistencialDoFeixe.lean", "AFronteiraEOCustoExistencialDoFeixe.lean", "BANCADA"),
]
NOTA_PEDRA = ("escrito pela gerencia em 23/12 a partir da frase do autor desse dia sobre a fronteira e o custo existencial do feixe referencial "
              "do Nome; le a frase em tres faces (em atos e nats, na fita, pelo corte) e diz a parede: nada nele habita a fronteira na lingua "
              "classica; entra pela palavra do autor de 23/12 de fechar a v420 com o pull request 15, escrita neste manifesto em ordem_do_operador")
TRIO = {"propext", "Classical.choice", "Quot.sound"}
rd = lambda p: open(p, "rb").read()  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def git_blob(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def sem_comentarios(src):
    """the text of a Lean source outside block comments and line comments, without white space"""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            j, depth = i + 2, 1
            while j < n and depth:
                if src.startswith("/-", j):
                    depth, j = depth + 1, j + 2
                elif src.startswith("-/", j):
                    depth, j = depth - 1, j + 2
                else:
                    j += 1
            assert depth == 0, "a block comment that does not close"
            i = j
            continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        out.append(src[i])
        i += 1
    return re.sub(r"\s+", "", "".join(out))


def main():
    assert sha(rd(ORDEM)) == ORDEM_SHA256, "the word of the author of 23/12 is not the one pinned here"
    no_canal = sorted(os.path.relpath(p, G).replace(os.sep, "/") for p in glob.glob(os.path.join(G, "TGLExt", "**", "*.lean"), recursive=True))
    assert no_canal == sorted(m[0] for m in MODULOS), ("the channel holds other files than MODULOS", no_canal)
    pj = json.loads(rd(os.path.join(ORIGEM_PR, "MANIFESTO_ORIGEM_PR15.json")))
    blobs_p = os.path.join(ORIGEM_PR, "BLOBS_NO_COMMIT.json")   # written by conferir_blob_do_pr15_v420.py (the blob the repository reports at the commit)
    blobs = json.loads(rd(blobs_p)) if os.path.isfile(blobs_p) else None
    mods = []
    for rel, orig_nome, tipo in MODULOS:
        name = rel[7:-5].replace("/", ".")
        b = rd(os.path.join(G, *rel.split("/")))
        assert b"\r" not in b, ("CR in a channel source", rel)
        src = b.decode("utf-8")
        if tipo == "PR15":
            it = [a for a in pj["arquivos"] if a["arquivo"] == orig_nome]
            assert len(it) == 1, ("the original is not in the manifest of the origin exactly once", orig_nome)
            bo = rd(os.path.join(ORIGEM_PR, orig_nome))
            assert sha(bo) == it[0]["sha256"] and len(bo) == it[0]["bytes"], ("the original kept beside the channel changed", orig_nome)
            so = bo.decode("utf-8")
            assert re.findall(r"(?m)^import\s+\S+", so) == re.findall(r"(?m)^import\s+\S+", src), ("the import lines differ from the commit", rel)
            assert sem_comentarios(so) == sem_comentarios(src), ("the code of the channel file is not the code of the commit", rel)
            # the change is in the header comment only: after the first block comment the two files are the same bytes
            fim_o, fim_c = so.index("-/") + 2, src.index("-/") + 2
            assert so[fim_o:] == src[fim_c:], ("the channel file differs from the commit after the header comment", rel)
            procedencia = {"repo": pj["repositorio"], "pull_request": pj["pr"], "commit": pj["commit_de_cabeca"], "caminho": it[0]["caminho_no_repositorio"],
                           "sha256_original": sha(bo), "git_blob_original": git_blob(bo), "bytes_original": len(bo),
                           "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
                           "copia": ("os bytes do commit com uma troca so' no comentario do cabecalho: saiu o paragrafo que transcrevia falas com "
                                     "data; as linhas de import e o codigo fora dos comentarios sao os mesmos, e depois do cabecalho os bytes "
                                     "sao os mesmos, conferido aqui")}
            if blobs is not None:
                bl = [x for x in blobs["arquivos"] if x["arquivo"] == orig_nome]
                assert len(bl) == 1 and blobs["commit"] == pj["commit_de_cabeca"], ("the blob record is not of this commit", orig_nome)
                assert bl[0]["blob_no_repositorio"] == git_blob(bo), ("the blob the repository reports at the commit is not the one of the bytes kept here", orig_nome)
                procedencia["git_blob_conferido_no_repositorio"] = True
        else:
            assert tipo == "BANCADA", tipo
            br = rd(os.path.join(BANCADA, orig_nome))
            assert br == b, ("the channel file is not the draft of the bench, byte for byte", rel)
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
                           "falas_do_operador": [{"arquivo": ORDEM, "sha256": ORDEM_SHA256}],
                           "bancada": BANCADA, "rascunho": orig_nome, "sha256_rascunho": sha(br), "bytes_rascunho": len(br),
                           "copia": "os bytes do rascunho", "nota": NOTA_PEDRA}
        thms = re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+(\S+)", src)   # also «@[simp] theorem …»
        ns = re.search(r"(?m)^namespace\s+(\S+)", src)
        assert ns, ("no namespace", rel)
        imps = re.findall(r"(?m)^import\s+(\S+)", src)
        logs = sorted(glob.glob(os.path.join(G, "compilacao", name.replace(".", "_") + "_compilar_*.log")),
                      key=lambda q: int(re.search(r"_(\d+)\.log$", q).group(1)))
        assert logs, ("no compilation receipt", name)
        lg = rd(logs[-1]).decode("utf-8", "replace")
        last = [ln for ln in lg.splitlines() if ln.strip()][-1]
        assert re.fullmatch(r"rc=0 em \d+ s", last.strip()), ("the compilation did not end with rc 0", name, last)
        corpo_log = "\n".join(lg.splitlines()[1:])   # the head line names the composed file
        assert not re.search(r"(?i)\berror\b|\bwarning\b|declaration uses 'sorry'|sorryAx", corpo_log), (
            "the compilation log has an error, a warning or a sorry", name)
        cab = lg.splitlines()[0]
        m_arq = re.search(r"arquivo composto (\S+) \| sha256 ([0-9a-f]{64})", cab)
        assert m_arq, ("the receipt head does not name the composed file", name)
        comp = os.path.join(G, "compilacao", m_arq.group(1))
        assert sha(rd(comp)) == m_arq.group(2), ("the composed file changed after the receipt", comp)
        comp_t = rd(comp).decode("utf-8")
        assert src.replace("\n", "") and all(ln in comp_t for ln in src.split("\n") if ln.strip() and not ln.startswith("import ")), (
            "the composed file does not carry every line of the module", name)
        ax = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", lg)
        sem_axioma = re.findall(r"'([^']+)' does not depend on any axioms", lg)   # printed in another form; it counts, with the empty set
        printed = {a for a, _ in ax} | set(sem_axioma)
        full = {"%s.%s" % (ns.group(1), t) for t in thms}
        assert full <= printed, ("the receipt does not print the axioms of every theorem", sorted(full - printed))
        fora = sorted({x.strip() for _, lst in ax for x in lst.split(",") if x.strip()} - TRIO)
        assert not fora, ("an axiom outside the trio", name, fora)
        mods.append({"rel": rel, "modulo": name, "sha256": sha(b), "git_blob": git_blob(b), "bytes": len(b), "teoremas": len(thms),
                     "nomes": thms, "imports": imps, "procedencia": procedencia,
                     "compilacao": {"log": logs[-1], "sha256": sha(rd(logs[-1])), "arquivo_composto": comp, "sha256_composto": m_arq.group(2),
                                    "ultima_linha": last.strip(),
                                    "axiomas": sorted(set(x.strip() for _, lst in ax for x in lst.split(",") if x.strip()))}})
    rec = {"contrato": "MANIFESTO_GERENCIA_v420_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"),
           "registrado_por": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
           "sandbox_da_compilacao": r"C:\t\k420\final (lean direto com LEAN_PATH; so' leitura)", "modulos": mods}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(OUT):
        open("%s.bak_%s" % (OUT, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(rd(OUT))
    open(OUT + ".tmp", "wb").write(bts)
    assert rd(OUT + ".tmp") == bts
    os.replace(OUT + ".tmp", OUT)
    for m in mods:
        print("%s | %d teoremas | sha16 %s | %s | %s" % (m["modulo"], m["teoremas"], m["sha256"][:16],
                                                        ("original sha16 " + m["procedencia"]["sha256_original"][:16]) if "sha256_original" in m["procedencia"]
                                                        else "redigido pela gerencia", m["compilacao"]["ultima_linha"]))
    print("MANIFESTO_GERENCIA_v420.json sha16 %s" % sha(bts)[:16])


if __name__ == "__main__":
    main()
