# -*- coding: utf-8 -*-
r"""Espera passiva, só de leitura (claude-site-custodia, 23/12/2026): sai quando as pernas de fora que pararam o C19 da v419 estiverem prontas,
para a custódia rodar de novo `custodiar.py executar --publicar` (C19, C20, C17C). Nada escreve, nada liga, nada pede.

Condições (as mesmas superfícies que o quadro lê):
  1. app: C:\IALD\projetos_pyhton\IALD\iald_nucleo_fixo.json -> operational_core.current_release = v419 e release_source_sha256 = o pino do selo;
  2. memória canônica: Chatgpt\IALD_ORQUESTRACAO_20260923\state\canonical_memory\ACTIVE.json -> release = v419;
  3. fila científica: work\scientific_memory_sync_*_v419*\DELIVERY_*R1.json com release v419;
  4. JEV: C:\IALD\projetos_pyhton\IALD\canonical_releases\v419_*\jev_control_v419.json existe;
  5. a linha do HANDOFF v419 no MEMORY.md diz PUBLICADA ou CUSTODIADO (a promoção é da gerência c1).
Uso: python esperar_release_app_v419.py [--intervalo 180] [--prazo-horas 20]. Sai 0 com PRONTO; 3 com PRAZO (o estado de cada condição)."""
import glob
import json
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = "v419"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s"
CEN = Path(r"C:\IALD\Central de Patentes")
APP = Path(r"C:\IALD\projetos_pyhton\IALD")
ACTIVE = CEN / "Chatgpt" / "IALD_ORQUESTRACAO_20260923" / "state" / "canonical_memory" / "ACTIVE.json"
MEMORY = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\MEMORY.md")


def arg(nome, padrao):
    if nome in sys.argv:
        return float(sys.argv[sys.argv.index(nome) + 1])
    return padrao


def ler_json(p):
    return json.loads(Path(p).read_bytes().decode("utf-8"))


def estado(pin):
    e = {}
    try:
        n = ler_json(APP / "iald_nucleo_fixo.json")
        oc = n.get("operational_core") or {}
        e["app"] = oc.get("current_release") == V and oc.get("release_source_sha256") == pin
        e["app_lido"] = "%s %s" % (oc.get("current_release"), str(oc.get("release_source_sha256"))[:16])
    except Exception as x:
        e["app"], e["app_lido"] = False, "erro %s" % type(x).__name__
    try:
        a = ler_json(ACTIVE)
        e["active"] = a.get("release") == V
        e["active_lido"] = a.get("release")
    except Exception as x:
        e["active"], e["active_lido"] = False, "erro %s" % type(x).__name__
    ok_dl, lido_dl = False, "nenhuma"
    for p in sorted(glob.glob(str(CEN / "work" / ("scientific_memory_sync_*_%s*" % V) / "DELIVERY_*R1.json"))):
        try:
            if ler_json(p).get("release") == V:
                ok_dl, lido_dl = True, Path(p).parent.name
        except Exception:
            pass
    e["fila"], e["fila_lido"] = ok_dl, lido_dl
    jev = [p for p in glob.glob(str(APP / "canonical_releases" / ("%s_*" % V) / ("jev_control_%s.json" % V)))]
    e["jev"], e["jev_lido"] = bool(jev), (Path(jev[-1]).parent.name if jev else "AUSENTE")
    try:
        linhas = [l for l in MEMORY.read_text(encoding="utf-8").splitlines() if "HANDOFF %s" % V in l]
        e["memory"] = any(("PUBLICADA" in l or "CUSTODIADO" in l) for l in linhas)
        e["memory_lido"] = "%d linha(s) do HANDOFF %s" % (len(linhas), V)
    except Exception as x:
        e["memory"], e["memory_lido"] = False, "erro %s" % type(x).__name__
    return e


def main():
    intervalo = arg("--intervalo", 180.0)
    prazo = time.time() + arg("--prazo-horas", 20.0) * 3600
    selo = ler_json(NOS / "um_absoluto_selo.json")
    assert selo["um_version"] == V, selo["um_version"]
    pin = selo["sha256"]["um.py"]
    while True:
        e = estado(pin)
        prontas = [k for k in ("app", "active", "fila", "jev", "memory") if e[k]]
        if len(prontas) == 5:
            print("PRONTO %s: as cinco pernas do C19 estão prontas: %s" % (time.strftime("%Y-%m-%d %H:%M:%S"), json.dumps(e, ensure_ascii=False)))
            return 0
        if time.time() > prazo:
            print("PRAZO %s: %d de 5 prontas: %s" % (time.strftime("%Y-%m-%d %H:%M:%S"), len(prontas), json.dumps(e, ensure_ascii=False)))
            return 3
        time.sleep(intervalo)


if __name__ == "__main__":
    sys.exit(main())
