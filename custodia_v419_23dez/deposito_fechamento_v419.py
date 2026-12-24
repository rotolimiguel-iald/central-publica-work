# -*- coding: utf-8 -*-
r"""Dois depósitos na fila da memória (claude-site-custodia, 23/12/2026, noite), para a gerência c1 triar:
  A) o fechamento da custódia v419 -> alvo handoff-v419-custodia.md;
  B) a lição 13 (o contrato da Torre nasceu antes do JEV) -> alvo licoes-custodia-v419-23dez.md.
Hashes e números lidos dos arquivos. Sem --depositar: compõe os textos em work\custodia_v419_23dez e mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v419_23dez"
MEMORIA = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\memoria.py")
RUN = CEN / "work" / "custodia_G1" / "runs" / "v419_20261223_222052" / "RELATORIO.json"
RUN_PAROU = CEN / "work" / "custodia_G1" / "runs" / "v419_20261223_221638" / "RELATORIO.json"
QUADRO = CEN / "organismo" / "ESTADO_DO_ORGANISMO.json"
REC_TORRE = W / "RECIBO_TORRE_REGENERADA_v419.json"
QUADRO_PY = CEN / "tools" / "custodia_g1" / "quadro.py"
CHANGES = W / "acom_fechamento_v419_changes.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def lj(p):
    return json.loads(Path(p).read_bytes().decode("utf-8"))


def main():
    run, q, rt = lj(RUN), lj(QUADRO), lj(REC_TORRE)
    if run.get("codigo") != 5:
        raise SystemExit("PARAR: a rodada de fechamento não saiu com código 5")
    res = q["resumo"]
    if res.get("DEFASADO") or res.get("FALHA"):
        raise SystemExit("PARAR: o quadro tem DEFASADO/FALHA")
    h_rt = sha(REC_TORRE)[:16]
    ant, novo = rt["contrato_anterior"], rt["contrato_novo"]
    jev = rt["contrato_do_jev"]
    texto_a = (
        "## 23/12/2026 22:21 — A CUSTÓDIA FECHOU (o organismo medido)\n\n"
        "A release v419 do app chegou: a espera passiva da custódia, só de leitura, saiu PRONTO às 22:15:04 com as cinco pernas do C19 "
        "(o app em v419 com o pino do selo, o `ACTIVE.json` em v419, a entrega `scientific_memory_sync_20261223_v419` da fila científica, "
        "o `jev_control_v419.json` em `%s` e a linha do `MEMORY.md`, da gerência). A rodada `v419_20261223_221638` parou no C19 (código 20) "
        "por dois itens da Torre; o motivo e a correção estão na lição 13 (depósito ao lado). Com a Torre regenerada (recibo "
        "`work\\custodia_v419_23dez\\RECIBO_TORRE_REGENERADA_v419.json`, sha16 `%s`), a rodada `v419_20261223_222052` saiu com código 5: "
        "o C19 e o C17C passaram, e o quadro do organismo de %s não tem DEFASADO nem FALHA (OK %d, INFO %d, %d pendentes do operador e "
        "%d dispensados por ele, o B(n)). Só restam decisões do operador: o depósito da v419 no Zenodo (o quadro lê a v418), a leitura da "
        "página na forma final e os três 404 do iald.ia.br. A memória comum da custódia está na revisão 46, fase `custodia_v419_fechada`.\n"
    ) % (Path(jev["arquivo"]).parent.name, h_rt, q["medido_em"], res.get("OK", 0), res.get("INFO", 0), res.get("PENDENTE_OPERADOR", 0),
         res.get("DISPENSADO_PELO_OPERADOR", 0))
    texto_b = (
        "13. **O contrato da Torre nasceu antes do JEV.** O C19 gera o `TORRE_<vNNN>.json` só quando o arquivo falta "
        "(`tools\\custodia_g1\\quadro.py`, `_ap_c19`). Na rodada das 15:17, o contrato da v419 nasceu às %s, antes do contrato do JEV da "
        "v419 (pasta de 22:08), e ficou com os pinos `jev.contrato.sha256` e `jev.release` em None. Quando o JEV chegou, a Torre passou de "
        "“AUSENTE” para “pino mudou — regenerar a Torre”, e a medida de hora em hora (tarefa `IALD_torre_medir`) não resolveria sozinha. "
        "Correção: ensaio `torre.py medir` (DEFASADO 2, só os dois pinos do JEV), depois `torre.py gerar` (INFO 20 · OK 40), com o backup "
        "de bytes do contrato anterior feito pelo próprio torre.py; nenhum código da Torre foi tocado. Recibo "
        "`work\\custodia_v419_23dez\\RECIBO_TORRE_REGENERADA_v419.json` (sha16 `%s`): contrato anterior sha16 `%s`, contrato novo sha16 "
        "`%s`, JEV fixado sha16 `%s`. Lição: quando o C19 parar no JEV da Torre, ler os pinos do contrato antes de esperar o relógio. "
        "Sugestão à gerência, fora deste push: o C19 regenerar o contrato também quando ele tem os pinos do JEV em None e o contrato do JEV "
        "da versão já existe. Nota: o rótulo `observador` do contrato diz “gerência (sessão f50b1d05)”; a sessão f50b1d05 é a da custódia.\n"
    ) % (ant["gerado_em"], h_rt, ant["sha256"][:16], novo["sha256"][:16], jev["sha256"][:16])
    pa, pb = W / "DEPOSITO_FECHAMENTO_v419_handoff.md", W / "DEPOSITO_LICAO_13_v419.md"
    for p, t in ((pa, texto_a), (pb, texto_b)):
        if p.exists() and p.read_text(encoding="utf-8") != t:
            raise SystemExit("PARAR: %s já existe com outro texto" % p)
        p.write_text(t, encoding="utf-8")
    print(texto_a)
    print(texto_b)
    if "--depositar" not in sys.argv:
        print("MODO SECO: textos compostos em %s e %s; nada depositado (use --depositar)" % (pa.name, pb.name))
        return 0
    deps = [
        (pa, "handoff-v419-custodia.md", "custodia_v419_fechada", [RUN, RUN_PAROU, QUADRO, REC_TORRE, CHANGES]),
        (pb, "licoes-custodia-v419-23dez.md", "licao_13_custodia_v419_torre", [QUADRO_PY, REC_TORRE, Path(novo["arquivo"]), Path(ant["arquivo"])]),
    ]
    for p, alvo, slug, fontes in deps:
        cmd = [PY, "-X", "utf8", str(MEMORIA), "depositar", "--quem", "claude-site", "--tipo", "project", "--estatuto", "REAL",
               "--alvo", alvo, "--texto-arquivo", str(p), "--slug", slug]
        for f in fontes:
            cmd += ["--fonte", str(f)]
        r = subprocess.run(cmd, capture_output=True, timeout=120)
        print("depositar %s -> rc %d: %s %s" % (slug, r.returncode, r.stdout.decode("utf-8", "replace").strip()[-600:],
                                               r.stderr.decode("utf-8", "replace").strip()[-400:]))
        if r.returncode != 0:
            raise SystemExit("PARAR: o depósito %s falhou" % slug)
    return 0


if __name__ == "__main__":
    sys.exit(main())
