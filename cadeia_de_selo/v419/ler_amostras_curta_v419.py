# -*- coding: utf-8 -*-
"""ler_amostras_curta_v419.py -- (gerencia c1, 22/12/2026) READ-ONLY. General form of ler_amostras_curta_r4_v419.py:
crosses the memory samples of a short run (<csv>, local time, written by amostrar_memoria_v419.py) with the interval
of the rite of the bench Lean controls in the run's stdout (C:\\t\\k419\\curta\\rodada_v419_stdout.txt), whose lines
carry their UTC time in RODADA_ENSAIO_v419_tempos_<run id>.jsonl. Prints the interval of the rite (local time), the
samples' minimum of free commit, maximum number of lean.exe and maximum of their private bytes inside it, the same
outside it (for comparison), and the rite's verdict line. A sample whose time of day is earlier than the first
sample's is read as of the next day (a run that crosses midnight).
usage: python -I -B -X utf8 ler_amostras_curta_v419.py <csv name in this folder> <run id>"""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) != 3:
    raise SystemExit("usage: ler_amostras_curta_v419.py <csv name in this folder> <run id>")
CSV = os.path.join(V, os.path.basename(sys.argv[1]))
RID = sys.argv[2]
STDOUT = r"C:\t\k419\curta\rodada_v419_stdout.txt"
TEMPOS = os.path.join(V, "RODADA_ENSAIO_v419_tempos_%s.jsonl" % RID)
for p in (CSV, STDOUT, TEMPOS):
    if not os.path.isfile(p):
        raise SystemExit("not found: %s" % p)

linhas = open(STDOUT, "rb").read().decode("utf-8", "replace").split("\n")
hora = {}
for l in open(TEMPOS, encoding="utf-8"):
    d = json.loads(l)
    if "linha" in d:
        hora[d["linha"]] = datetime.datetime.fromisoformat(d["hora_utc"]).astimezone().replace(tzinfo=None)

marc = [i + 1 for i, l in enumerate(linhas) if "[bancada Lean]" in l]
if not marc:
    raise SystemExit("no line of the bench Lean rite in the stdout")
ini, fim = marc[0], marc[-1]
print("linhas do rito: %d a %d (%d linhas com a marca)" % (ini, fim, len(marc)))
print("primeira:", linhas[ini - 1].strip()[:160])
print("ultima:  ", linhas[fim - 1].strip()[:160])
t_ini, t_fim = hora[ini], hora[fim]
print("intervalo (hora local, da primeira a ultima marca): %s -> %s (%.1f min)"
      % (t_ini.strftime("%d/%m %H:%M:%S"), t_fim.strftime("%d/%m %H:%M:%S"), (t_fim - t_ini).total_seconds() / 60))
for l in linhas:
    if "TGL_BENCH_LEAN_CONTROLS" in l:
        print("veredito:", l.strip()[:260])
        break

# the samples carry only the time of day: the first sample is of the day the run's first timed line is, or the day before
primeira_linha = min(hora.values())
dentro, fora = [], []
dia = None
anterior = None
with open(CSV, encoding="utf-8") as f:
    cab = f.readline().strip().split(";")
    for l in f:
        c = l.strip().split(";")
        if len(c) != len(cab):
            continue
        h = datetime.datetime.strptime(c[0], "%H:%M:%S").time()
        if dia is None:
            dia = primeira_linha.date()
            if datetime.datetime.combine(dia, h) > primeira_linha + datetime.timedelta(hours=12):
                dia -= datetime.timedelta(days=1)       # the sampler started before midnight, the run's first line after
        elif h < anterior:
            dia += datetime.timedelta(days=1)
        anterior = h
        t = datetime.datetime.combine(dia, h)
        reg = (t, float(c[1]), float(c[2]), float(c[3]), int(c[4]), float(c[5]), int(c[6]))
        (dentro if t_ini - datetime.timedelta(seconds=60) <= t <= t_fim + datetime.timedelta(seconds=10) else fora).append(reg)


def resumo(nome, rs):
    if not rs:
        print(nome, "sem amostras")
        return
    m = min(rs, key=lambda r: r[1])
    n = max(rs, key=lambda r: r[4])
    p = max(rs, key=lambda r: r[5])
    print("%s: %d amostras (%s a %s) | commit livre minimo %.2f GiB as %s (limite %.2f) | lean.exe no maximo %d as %s | privado dos lean no maximo %.2f GiB as %s (%d lean) | sem acesso no maximo %d"
          % (nome, len(rs), rs[0][0].strftime("%d/%m %H:%M:%S"), rs[-1][0].strftime("%d/%m %H:%M:%S"), m[1], m[0].strftime("%H:%M:%S"), m[2],
             n[4], n[0].strftime("%H:%M:%S"), p[5], p[0].strftime("%H:%M:%S"), p[4], max(r[6] for r in rs)))
    por_n = {}
    for r in rs:
        if r[4]:
            por_n.setdefault(r[4], []).append(r[5] / r[4])
    if por_n:
        print("   privado medio por lean, pelo numero de lean na amostra (max da media):", ", ".join("%d: %.2f" % (k, max(v)) for k, v in sorted(por_n.items())))


resumo("dentro do rito", dentro)
resumo("fora do rito", fora)
