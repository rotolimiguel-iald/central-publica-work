# -*- coding: utf-8 -*-
r"""Teste do remendo do C19 (claude-site-custodia, 23/12/2026; lição 13 da custódia v419): quadro.torre_regenerar_se_so_o_jev.
Uso: python teste_remendo_c19_torre_jev.py <pasta que contém custodia_g1>. Trabalha só em pastas temporárias (uma Torre sintética por
caso), com um `rodar` falso: nunca chama a Torre real. Sai 0 se todos os casos passam; 1 se algum falha."""
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, sys.argv[1])
from custodia_g1 import quadro  # noqa: E402
from custodia_g1.util import Parar  # noqa: E402

V = "v999"


def w(p, d):
    with open(p, "w", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False))


def contrato(dirp, sha=None, rel=None, arq=None):
    w(os.path.join(dirp, "TORRE_%s.json" % V),
      {"pinos": {"pinados": {"selo.um_version": V, "jev.contrato.sha256": sha, "jev.release": rel}},
       "jev": {"contrato": ({"arquivo": arq, "sha256": sha, "release": rel} if arq else None)}})


def pino(k):
    return {"superficie": "Pinos", "item": "pino %s igual ao contrato 2026-12-23 17:00:47" % k, "estado": "DEFASADO"}


AUSENTE = {"superficie": "JEV", "item": "contrato jev_control_%s.json para o selo corrente" % V, "estado": "DEFASADO"}
FALHA = {"superficie": "Memória", "item": "biblioteca", "estado": "FALHA"}


class Rodar:
    def __init__(self, dirp, itens, rc_medir=None, gerar_fixa=True, regrava=True):
        self.dirp, self.itens, self.rc_medir, self.gerar_fixa, self.regrava, self.chamadas = dirp, itens, rc_medir, gerar_fixa, regrava, []
        self.jev = os.path.join(dirp, "jev_control_%s.json" % V)
        w(self.jev, {"release": V, "schema": "iald.jev-control.v2"})

    def __call__(self, cmd, cwd=None, timeout=None, **_):
        acao = cmd[-1]
        self.chamadas.append(acao)
        if acao == "medir":
            if self.regrava:
                w(os.path.join(self.dirp, "MEDIDA_ULTIMA.json"), {"medido_em": time.strftime("%Y-%m-%d %H:%M:%S"), "itens": self.itens})
            rc = self.rc_medir if self.rc_medir is not None else (1 if self.itens else 0)
            return {"rc": rc, "saida": ""}
        if acao == "gerar":
            if self.gerar_fixa:
                h = hashlib.sha256(open(self.jev, "rb").read()).hexdigest()
                contrato(self.dirp, h, V, self.jev)
            return {"rc": 0, "saida": ""}
        raise AssertionError("ação inesperada %r" % acao)


def caso(nome, preparar, itens, esperado, chamadas, rc_medir=None, gerar_fixa=True, regrava=True, motivo_contem=None):
    d = tempfile.mkdtemp(prefix="torre_teste_")
    try:
        preparar(d)
        r = Rodar(d, itens, rc_medir, gerar_fixa, regrava)
        motivo = ""
        try:
            out = quadro.torre_regenerar_se_so_o_jev(V, sys.executable, torre_dir=d, rodar=r)
            obtido = "None" if out is None else ("regenerou" if out.get("regenerou") else "nao_regenerou")
            motivo = (out or {}).get("motivo") or ""
        except Parar:
            obtido = "Parar"
        ok = obtido == esperado and r.chamadas == chamadas and (motivo_contem is None or motivo_contem in motivo)
        print("%s  %s: obtido %s, chamadas %s" % ("PASSA" if ok else "FALHA", nome, obtido, r.chamadas))
        return ok
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    nulo = lambda d: contrato(d)
    cheio = lambda d: contrato(d, "a" * 64, V, os.path.join(d, "x.json"))
    J = [pino("jev.contrato.sha256"), pino("jev.release")]

    def velha(d):
        contrato(d)
        w(os.path.join(d, "MEDIDA_ULTIMA.json"), {"medido_em": "2026-01-01 00:00:00", "itens": J})

    def sem_carimbo(d):
        contrato(d)
        w(os.path.join(d, "MEDIDA_ULTIMA.json"), {"itens": J})
    oks = [
        caso("1 pinos do JEV já fixados", cheio, J, "None", []),
        caso("2 o JEV ainda não chegou", nulo, [AUSENTE], "None", ["medir"]),
        caso("3 só os dois pinos do JEV mudaram", nulo, J, "regenerou", ["medir", "gerar"]),
        caso("4a outro pino mudou junto", nulo, J + [pino("memoria.biblioteca.guard")], "nao_regenerou", ["medir"]),
        caso("4b só um dos pinos do JEV", nulo, [pino("jev.release")], "nao_regenerou", ["medir"]),
        caso("5a FALHA na medida", nulo, J + [FALHA], "nao_regenerou", ["medir"]),
        caso("5b medir com código 2", nulo, J, "nao_regenerou", ["medir"], rc_medir=2),
        caso("6 gerar não fixa o JEV", nulo, J, "Parar", ["medir", "gerar"], gerar_fixa=False),
        # 23/12/2026 (leitura da gerência c1): a decisão só se apoia numa medida DESTE ensaio
        caso("7a medida velha (o medir não regravou)", velha, J, "nao_regenerou", ["medir"], regrava=False, motivo_contem="código do medir 1"),
        caso("7b medida sem carimbo", sem_carimbo, J, "nao_regenerou", ["medir"], regrava=False, rc_medir=2, motivo_contem="código do medir 2"),
    ]
    print("%d de %d casos passam" % (sum(oks), len(oks)))
    return 0 if all(oks) else 1


if __name__ == "__main__":
    sys.exit(main())
