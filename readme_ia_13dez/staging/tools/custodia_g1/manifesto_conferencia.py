# -*- coding: utf-8 -*-
r"""O MANIFESTO DE CONFERÊNCIA da versão selada, para a Interface do Um (claude-site-custodia, 21/11/2026; ordem do operador de 21/11, bytes
em work\um_interface_21nov\: a interface «baixar as hash's que eu rodei que estão na nuvem, ou simplesmente baixar todas as hash e realizar o
ato por conferência»). A custódia PRODUZ o manifesto; a interface só o consome (formato iald.um.conferencia/1, acordado na ORDEM 001).

A cadeia de confiança: o registro público do Zenodo (md5 do selo e do um.py depositados, fora do controle da casa) -> o selo (sha256 de cada
artefato selado) -> cada artefato. O manifesto diz ONDE baixar; quem diz O QUE é verdadeiro é o selo. Nada é digitado: os pinos vêm do selo,
os caminhos do `git ls-files` do espelho, as URLs do commit (imutável) e do ramo main; o DOI só entra depois do depósito (antes: null).
Uso: python -m custodia_g1.manifesto_conferencia --versao v413 [--doi 10.5281/zenodo.N] [--gravar]   (sem --gravar só mostra)
(Não confundir com custodia_g1/conferencia.py, a conferência final independente do C15.)"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.parse
from datetime import datetime
from pathlib import Path

TB = Path(r"C:\IALD\Artigo\the_boundary")
PASTA = "Um (absoluto) — Grande Atrator"
RAW = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/%s/%s"
SIDECAR = "um_absoluto_selo_acom.json"
DOMINIO = {"um_absoluto_pilar_quantico.json": "computacional", "tgl_kernel_proof_manifest.json": "computacional",
           "fig_escada_qg.pdf": "computacional", "fig_banda_beta.pdf": "cosmologico", "fig_piso_vazios.pdf": "cosmologico"}
DESCRICAO = {"um.py": "o programa terminal (motor)", "um_absoluto.json": "o núcleo da rodada (core)", "um_absoluto_manifest.md": "o manifesto da rodada",
             "um_absoluto_forma_canonica.md": "a forma canônica", "um_absoluto_pt.pdf": "o artigo em português", "um_absoluto_en.pdf": "o artigo em inglês",
             "um_absoluto_pt.tex": "a fonte LaTeX do artigo (PT)", "um_absoluto_en.tex": "a fonte LaTeX do artigo (EN)",
             "um_absoluto_pilar_quantico.json": "o pilar quântico (GPU)", "tgl_kernel_proof_manifest.json": "o manifesto formal do kernel Lean",
             "fig_escada_qg.pdf": "figura: a escada da QG", "fig_banda_beta.pdf": "figura: a banda de β", "fig_piso_vazios.pdf": "figura: o piso dos vazios",
             "fig_cadeia_inscricao.pdf": "figura: a cadeia da inscrição"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def git(*a):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("git %s falhou: %s" % (" ".join(a), r.stderr.decode("utf-8", "replace")[-300:]))
    return r.stdout.decode("utf-8")


def urls(commit, caminho):
    q = urllib.parse.quote(caminho)
    return [RAW % (commit, q), RAW % ("main", q)]


def montar(versao, doi=None):
    selo_p = TB / PASTA / "um_absoluto_selo.json"
    selo = json.loads(selo_p.read_text(encoding="utf-8"))
    if selo.get("um_version") != versao:
        raise SystemExit("o selo do espelho diz %s, não %s" % (selo.get("um_version"), versao))
    commit = git("rev-parse", "HEAD").strip()
    ls = [p for p in git("ls-files", "-z").split("\0") if p]
    def achar(nome):
        raiz = PASTA + "/" + nome
        if raiz in ls:                      # o da raiz da pasta do Um vence (há cópias em subpastas, ex.: o selo)
            return raiz
        ach = [p for p in ls if p.startswith(PASTA + "/") and p.split("/")[-1] == nome]
        if len(ach) != 1:
            raise SystemExit("%s: %d caminhos no espelho (esperado 1)" % (nome, len(ach)))
        return ach[0]
    def entrada(nome, pino, pinado):
        cam = achar(nome)
        p = TB / cam
        real = sha(p)
        if pino and real != pino:
            raise SystemExit("%s: o sha256 do espelho (%s) não é o pino do selo (%s)" % (nome, real[:16], pino[:16]))
        # o id segue o consumidor da interface (^[a-z0-9][a-z0-9_-]{0,79}$); o nome real vai em «arquivo»
        return {"id": re.sub(r"[^a-z0-9_-]", "_", nome.lower()), "arquivo": nome, "dominio": DOMINIO.get(nome, "custodia"),
                "descricao": DESCRICAO.get(nome, nome), "caminho": cam, "bytes": p.stat().st_size, "sha256": real, "pinado_no_selo": pinado,
                "urls": urls(commit, cam)}
    mapa = selo["sha256"]
    um = entrada("um.py", mapa["um.py"], True)                      # o motor, o núcleo e o selo têm campo próprio no manifesto:
    core = entrada("um_absoluto.json", mapa["um_absoluto.json"], True)   # a interface os confere por ele, sem repetir na lista
    arts = [entrada(n, h, True) for n, h in mapa.items() if n not in ("um.py", "um_absoluto.json")]
    cam_selo = achar("um_absoluto_selo.json")
    sel = {"sha256": sha(selo_p), "bytes": selo_p.stat().st_size, "caminho": cam_selo, "urls": urls(commit, cam_selo)}
    side = None
    if any(p.split("/")[-1] == SIDECAR for p in ls if p.startswith(PASTA + "/")):
        e = entrada(SIDECAR, None, False)
        side = dict(e, descricao="a segunda testemunha ACOM do selo (gerada pelo um.py após o selo; não está no mapa do selo)")
    rec = doi.rsplit(".", 1)[-1] if doi else None
    return {
        "esquema": "iald.um.conferencia/1", "versao": versao, "doi": doi,
        "ancora": ({"tipo": "zenodo", "registro": rec, "api": "https://zenodo.org/api/records/%s" % rec,
                    "regra": "conferir no registro público o md5 de um_absoluto_selo.json e de um.py; depois cada artefato pelo sha256 do selo"}
                   if doi else {"tipo": "selo", "regra": "sem depósito ainda: a âncora é o commit imutável do espelho e o pino do selo"}),
        "um_py": {k: um[k] for k in ("sha256", "bytes", "caminho", "urls")},
        "selo": sel,
        "core": {k: core[k] for k in ("sha256", "bytes", "caminho", "urls")},
        "sidecar_acom": side,
        "artefatos": arts,
        "commit_the_boundary": commit,
        "gerado_por": "tools/custodia_g1/conferencia.py (a custódia)",
        "publicado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
        "honestidade": ("conferir prova que os bytes publicados são os selados; não é rodar o um.py, não move o gate e NOT_FALSIFIED não é CONFIRMED"),
    }


def gravar(versao, m):
    p = TB / ("MANIFESTO_DE_CONFERENCIA_%s.json" % versao)
    b = (json.dumps(m, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    tmp = p.with_suffix(".json.tmp")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        raise SystemExit("temporário truncado")
    os.replace(tmp, p)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versao", required=True)
    ap.add_argument("--doi")
    ap.add_argument("--gravar", action="store_true")
    a = ap.parse_args()
    m = montar(a.versao, a.doi)
    print("manifesto %s | %d artefatos pinados | sidecar %s | commit %s | âncora %s" % (
        a.versao, len(m["artefatos"]), "sim" if m["sidecar_acom"] else "não", m["commit_the_boundary"][:8], m["ancora"]["tipo"]))
    if a.gravar:
        p = gravar(a.versao, m)
        print("gravado %s (%d B, sha256 %s)" % (p.name, p.stat().st_size, sha(p)[:16]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
