# -*- coding: utf-8 -*-
"""Roda a atualização INCREMENTAL de um preparo público (22/10/2026, custódia v396): preparar (já vistos) -> construtor incremental numa
pasta NOVA (a esteira original; pula o já visto que não mudou desde 22/10/2026 00:00) -> mescla no preparo. Uso: rodar_incremental.py
<nucleo|work|Chatgpt>"""
import json, os, re, subprocess, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def _exige(cond, rotulo):
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert, que some com python -O; agora PARA sempre
    if not cond:
        raise SystemExit("%s — PARAR" % rotulo)

W = Path(__file__).resolve().parent
PY = r"C:\Python314\python.exe"
TIPO = sys.argv[1]
PREP = {"nucleo": "central-publica", "work": "central-publica-work", "Chatgpt": "central-publica-bancada"}[TIPO]
D = Path(r"C:\IALD\Central_publica") / PREP
# (23/10/2026) generalizado: a pasta da rodada leva a hora; o DESDE vem de --desde "AAAA-MM-DD HH:MM:SS" (o padrão é a hora do último
# commit do preparo, lida do git: tudo o que mudou na origem depois da última publicação)
T = Path(r"C:\IALD\Central_publica") / ("_incr_%s_%s" % (time.strftime("%Y%m%d_%H%M%S"), TIPO))
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert not T.exists(), "a pasta da rodada já existe — PARAR (nada se sobrescreve): %s" % T
_exige(not T.exists(), "a pasta da rodada já existe (nada se sobrescreve): %s" % T)
if "--desde" in sys.argv:
    DESDE = time.mktime(time.strptime(sys.argv[sys.argv.index("--desde") + 1], "%Y-%m-%d %H:%M:%S"))
else:
    # AO LADO (12/11/2026, claude-site-custodia): o DESDE é a hora do último commit DA CADEIA, não do último commit. Um commit fora da cadeia
    # (o pré-registro do H0DN × BG1 publicado antes da abertura, 12/11) leva a marca FORA no corpo e não conta: se contasse, a rodada
    # seguinte pularia todo arquivo já publicado que mudou entre a última cadeia e esse commit. Antes: «git log -1 --format=%ct».
    FORA = "[FORA_DA_CADEIA]"
    DESDE = float(subprocess.run(["git", "-C", str(D), "log", "-1", "--format=%ct", "--invert-grep", "--fixed-strings", "--grep=" + FORA],
                                 capture_output=True, text=True).stdout.strip())
print("  DESDE (origem modificada depois de): %s" % time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(DESDE)))


def rodar(args, env=None):
    t0 = time.time()
    r = subprocess.run([PY, "-X", "utf8"] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    linhas = [l for l in (r.stdout or "").splitlines() if l.strip()]
    print("  [%s] rc=%d %.0f s | %s" % (Path(args[0]).name, r.returncode, time.time() - t0, (linhas[-1] if linhas else "")[:400]))
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achados I3.1 e CRITICO.10): as linhas estáveis do construtor do núcleo (o REV e o BASE usados, e de onde vieram) vão ao log da cadeia
    for l in linhas:
        if l.startswith(("REV_USADO ", "BASE_USADA ")):
            print("  [%s] %s" % (Path(args[0]).name, l[:400]))
    if r.returncode != 0:
        print((r.stderr or "")[-2000:])
        raise SystemExit("FALHOU: %s" % args[0])


rodar([str(W / "mesclar_incremento.py"), "preparar", str(D)])
env = dict(os.environ, IALD_PUBLICO_DESDE=str(DESDE), IALD_PUBLICO_JA_VISTOS=str(W / ("ja_vistos_%s.json" % PREP)), PYTHONIOENCODING="utf-8")


def base_da_publicacao(d):
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I3.1): o BASE do MUDOU é o commit que a ÚLTIMA PUBLICAÇÃO leu: o origem_commit do INDICE_PUBLICO.json do
    # preparo, que a mescla grava. A regra da data (o commit do preparo) lia um commit mais novo que o REV publicado (D4) e pulava o que
    # mudou entre os dois; ela fica no construtor só de recurso, quando este valor falta ou não existe no git da Central
    try:
        h = json.loads((d / "INDICE_PUBLICO.json").read_text(encoding="utf-8")).get("origem_commit")
    except (OSError, ValueError, AttributeError):
        return None
    return h if isinstance(h, str) and re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", h) else None


if TIPO == "nucleo":
    if os.environ.get("IALD_PUBLICO_REV_BASE", "").strip():
        env["IALD_PUBLICO_REV_BASE_DE"] = "IALD_PUBLICO_REV_BASE (ambiente do chamador)"
    else:
        _b = base_da_publicacao(D)
        if _b:
            env["IALD_PUBLICO_REV_BASE"] = _b
            env["IALD_PUBLICO_REV_BASE_DE"] = "origem_commit do INDICE_PUBLICO.json do preparo (a última publicação)"
        else:
            print("  BASE: o índice do preparo não traz origem_commit válido; o construtor usa a regra da data")
if TIPO == "nucleo":
    rodar([str(W / "construir_nucleo_incremental.py"), str(T)], env)
else:
    rodar([str(W / "construir_regiao_incremental.py"), TIPO, str(T)], env)
rodar([str(W / "mesclar_incremento.py"), "mesclar", str(D), TIPO, str(T)])
