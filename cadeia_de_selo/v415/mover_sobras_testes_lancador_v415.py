# -*- coding: utf-8 -*-
"""mover_sobras_testes_lancador_v415.py -- (manager c1, 26/11/2026) takes the temporary folders of the launcher battery OUT of the seal chain
of v415, without deleting anything: testes_lancador_v415\\ keeps only its first-level files (the battery, its outputs, the sweep, the log,
the console captures, the byte backups), which are the record; the folders the battery itself creates with tempfile.mkdtemp(prefix=..., dir=HERE)
and never removes are moved (same volume, one rename per folder) to work\\sobras_v415\\testes_lancador\\, with a manifest (name, files, bytes of
each) and a note. The prefixes are READ from testes_v415.py and its backups (never typed); a first-level folder that matches no prefix stays
where it is and is listed. Why: the custody's guard of the seal chain (C3) found the chain of v415 carrying these folders to the vault; the
house rule of 14/11 (not filling the disk) says who creates plans the exit; pruning the moved folders is the LAR manager's act, not this script's.
Dry run by default; --executar moves. usage: python -I -B -X utf8 mover_sobras_testes_lancador_v415.py [--executar]"""
import datetime
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(V, "testes_lancador_v415")
DST = os.path.join(os.path.dirname(os.path.dirname(V)), "sobras_v415", "testes_lancador")
EXEC = "--executar" in sys.argv[1:]
assert os.path.isdir(SRC), SRC
assert os.path.splitdrive(SRC)[0].lower() == os.path.splitdrive(DST)[0].lower(), "source and destination must be on the same volume"
assert len(DST) <= len(SRC), "the destination prefix must not be longer than the source one (long paths inside the folders)"

prefixes = set()
for p in glob.glob(os.path.join(SRC, "testes_v415.py*")):
    with open(p, "r", encoding="utf-8", errors="replace") as fh:
        prefixes.update(re.findall(r"mkdtemp\(\s*prefix\s*=\s*[\"']([A-Za-z0-9_]+)[\"']", fh.read()))
assert prefixes, "no mkdtemp prefix found in the battery"
prefixes = sorted(prefixes, key=len, reverse=True)
dirs = sorted(d for d in os.listdir(SRC) if os.path.isdir(os.path.join(SRC, d)))
files = sorted(f for f in os.listdir(SRC) if os.path.isfile(os.path.join(SRC, f)))
mover = [d for d in dirs if any(d.startswith(px) for px in prefixes)]
ficam = [d for d in dirs if d not in set(mover)]
print("prefixos lidos da bateria (%d): %s" % (len(prefixes), ", ".join(prefixes)))
print("primeiro nivel: %d arquivos (ficam, sao o registro) | %d pastas temporarias a mover | %d pastas que ficam: %s" % (len(files), len(mover), len(ficam), ficam))
if not EXEC:
    print("ENSAIO A SECO: nada foi movido (use --executar)")
    raise SystemExit(0)

os.makedirs(DST, exist_ok=True)
clash = [d for d in mover if os.path.exists(os.path.join(DST, d))]
assert not clash, ("already at the destination", clash[:5])
man, tot_f, tot_b = [], 0, 0
for i, d in enumerate(mover):
    a, b = os.path.join(SRC, d), os.path.join(DST, d)
    nf = nb = 0
    for root, _, fs in os.walk(a):
        for f in fs:
            nf += 1
            try:
                nb += os.path.getsize(os.path.join(root, f))
            except OSError:
                pass
    os.rename(a, b)
    assert os.path.isdir(b) and not os.path.exists(a), d
    man.append({"pasta": d, "arquivos": nf, "bytes": nb})
    tot_f += nf
    tot_b += nb
    if (i + 1) % 400 == 0:
        print("   %d de %d pastas movidas" % (i + 1, len(mover)), flush=True)
left = [d for d in os.listdir(SRC) if os.path.isdir(os.path.join(SRC, d)) and any(d.startswith(px) for px in prefixes)]
assert not left, left[:5]
quando = datetime.datetime.now().isoformat(timespec="seconds")
doc = {"esquema": "iald.sobras_de_ensaio/v1", "o_que": "pastas temporarias da bateria do lancador da v415 (testes_v415.py), movidas para fora da cadeia de selo",
       "quem": "gerencia c1 (mover_sobras_testes_lancador_v415.py)", "quando": quando, "de": SRC, "para": DST, "prefixos_lidos_da_bateria": prefixes,
       "pastas": len(man), "arquivos": tot_f, "bytes": tot_b, "ficaram_na_cadeia": {"arquivos_do_primeiro_nivel": files, "pastas": ficam},
       "regeneravel": "sim: rodar testes_v415.py recria pastas equivalentes; nenhum recibo ou pino da cadeia cita estas pastas",
       "poda": "ato do gerente do LAR (regra de 14/11); este script nao apaga nada", "itens": man}
data = json.dumps(doc, ensure_ascii=False, indent=1).encode("utf-8")
mp = os.path.join(DST, "MANIFESTO_SOBRAS_testes_lancador_v415.json")
with open(mp + ".tmp", "wb") as fh:
    fh.write(data)
assert os.path.getsize(mp + ".tmp") == len(data)
os.replace(mp + ".tmp", mp)
note = ("# Sobras de ensaio da v415: as pastas temporárias da bateria do lançador\n\n"
        "Movidas em %s pela gerência c1 de `work\\cadeia_de_selo\\v415\\testes_lancador_v415\\` (%d pastas, %d arquivos, %.1f MB). "
        "São pastas que a bateria `testes_v415.py` cria com `tempfile.mkdtemp` e não apaga. O registro da bateria (o script, as saídas, a "
        "varredura, o log) ficou na cadeia de selo. Nada aqui é citado por recibo ou pino; rodar a bateria recria pastas equivalentes.\n\n"
        "Podar é ato do gerente do LAR (regra de 14/11/2026). A lista está em `MANIFESTO_SOBRAS_testes_lancador_v415.json`.\n"
        % (quando, len(man), tot_f, tot_b / 1048576.0)).encode("utf-8")
with open(os.path.join(DST, "LEIA.md"), "wb") as fh:
    fh.write(note)
print("MOVIDAS %d pastas (%d arquivos, %.1f MB) para %s" % (len(man), tot_f, tot_b / 1048576.0, DST))
print("ficaram em testes_lancador_v415: %d arquivos e as pastas %s" % (len(files), ficam))
