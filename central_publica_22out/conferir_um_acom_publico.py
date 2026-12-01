# -*- coding: utf-8 -*-
"""CONFERÊNCIA do um.acom público (22/10/2026, custódia v396): abre o contêiner com a chave PÚBLICA da casa (o mesmo módulo da Central) e
conta, por membro, identificador de terceiro (lista privada) e dado pessoal sem máscara (os padrões da máscara única). Só contagens e nomes
de membro; nunca o valor achado.
AO LADO (26/11/2026, claude-site-custodia, C18 v415): essa conferência lê só o texto cru de cada membro, e o base64 dos FINAL esconde o
pacote; por isso aprovou os um.acom de 19/11 e de 21/11. Ela fica como está e, depois dela, este portão chama o conferidor POR DENTRO,
independente: conferir_por_dentro.py um.acom <arquivo> --nucleo <preparo do núcleo>, no python do backend, com cwd backend. Ele abre os
pacotes e confere os membros contra a tabela e o índice do núcleo e o par FINAL/manifesto. Exit diferente de 0 se qualquer um reprovar;
quando o conferidor por dentro não aprova, o código dele é repassado (1 reprovado, 2 conferidor cego, 3 falha de leitura), e conferidor
por dentro ausente ou que não roda dá 3 (falha fechado).
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achados I6.1 e I6.2):
  - um.acom que não abre (ausente, que não é tgl.acom, chave que não fecha) é falha de leitura: exit 3, e o conferidor por dentro nem é
    chamado; um.acom que abre com a integridade quebrada (sha256 de membro ou meta-cadeia) reprova no texto cru;
  - o 0 e o 1 do conferidor por dentro só valem quando o relatório dele, gravado NESTA chamada (varredura_conferencia_por_dentro_um.acom_
    <pasta do um.acom>.json, nesta pasta), diz o mesmo exit e traz alvo_sha256 = sha256 deste um.acom; senão (queda por exceção, relatório
    velho, de outro um.acom), é 3;
  - o --nucleo relativo é resolvido aqui, antes de ir ao filho, que roda com cwd backend.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR do verificador E, a mesma classe do I6.1): o 1 é o código do REPROVADO e
só sai do veredito; antes, três caminhos ainda saíam com 1 por queda: o import de mascara_pii, que lê a lista privada de terceiros no import
(traceback com o caminho da lista), o import de app.um_acom e o erro de uso (sys.exit(USO)). Agora: import de mascara_pii que falha porque a
lista privada não abre ou está malformada (OSError, ValueError, KeyError, TypeError, re.error) = exit 2, conferidor CEGO; qualquer outro
import que falhe, o de app.um_acom e o erro de uso = exit 3, falha de leitura; qualquer exceção que escape do corpo = exit 3. Em todos, só o
NOME do tipo da exceção vai à saída (a mensagem e o traceback podem trazer caminho). Sem a lista de terceiros (TERCEIROS None, sem exceção),
o texto cru só avisa que a contagem de terceiros não roda: o conferidor por dentro, que exige a lista, sai com 2 (cego) e o 2 é o veredito.
Uso: <python do backend> conferir_um_acom_publico.py <um.acom> [--nucleo <preparo do núcleo>]"""
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era "Uso: <python do backend> conferir_um_acom_publico.py <um.acom>   (exit 1 se
# achar algo)" (backup .bak_20261126_210903_c18_p0).
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
USO = "uso: <python do backend> conferir_um_acom_publico.py <um.acom> [--nucleo <preparo do núcleo>]"
SAIDA_CEGO, SAIDA_FALHA = 2, 3   # AO LADO (27/11/2026, P0c): o 2 (conferidor cego) e o 3 (falha de leitura); o 1 é só o REPROVADO


def _queda(tipo, valor, tb):
    """AO LADO (27/11/2026, P0c): qualquer exceção que escape do corpo (sem try) é falha de LEITURA, exit 3, nunca o 1 do REPROVADO; só o nome
    do tipo vai à saída (a mensagem e o traceback podem trazer caminho). os._exit porque o excepthook não muda o código de saída do Python."""
    try:
        sys.stdout.flush()
        print("conferência do um.acom: falha inesperada (%s) — exit %d" % (getattr(tipo, "__name__", "?"), SAIDA_FALHA), flush=True)
    finally:
        os._exit(SAIDA_FALHA)


sys.excepthook = _queda
sys.path.insert(0, r"C:\IALD\Central de Patentes\backend")
sys.path.insert(0, str(Path(__file__).resolve().parent))
# AO LADO (27/11/2026, P0c): eram `from app import um_acom as UM` e `from mascara_pii import PII, TERCEIROS, MASK`, sem try; ver o AO LADO do topo.
try:
    from app import um_acom as UM          # noqa: E402
except Exception as _ex:  # noqa: BLE001
    print("conferência do um.acom: falha de leitura (%s) — app.um_acom não importa; exit %d" % (type(_ex).__name__, SAIDA_FALHA))
    sys.exit(SAIDA_FALHA)
try:
    from mascara_pii import PII, TERCEIROS, MASK  # noqa: E402
except (OSError, ValueError, KeyError, TypeError, re.error) as _ex:
    print("conferência do um.acom: a lista privada de terceiros não abre (%s) — conferidor CEGO; exit %d" % (type(_ex).__name__, SAIDA_CEGO))
    sys.exit(SAIDA_CEGO)
except Exception as _ex:  # noqa: BLE001
    print("conferência do um.acom: falha de leitura (%s) — mascara_pii não importa; exit %d" % (type(_ex).__name__, SAIDA_FALHA))
    sys.exit(SAIDA_FALHA)
if TERCEIROS is None:
    print("conferência do um.acom: AVISO: sem a lista privada de terceiros a contagem de terceiros do texto cru não roda; o conferidor por dentro, que a exige, decide (cego = exit 2)")

BACKEND = Path(r"C:\IALD\Central de Patentes\backend")
PYB = BACKEND / ".venv" / "Scripts" / "python.exe"
POR_DENTRO = Path(__file__).resolve().parent / "conferir_por_dentro.py"
NUCLEO = r"C:\IALD\Central_publica\central-publica"

args = sys.argv[1:]
if "--nucleo" in args:
    i = args.index("--nucleo")
    if i + 1 >= len(args):
        print(USO)   # AO LADO (27/11/2026, P0c): era sys.exit(USO), que sai com 1; o erro de uso é falha de leitura: exit 3
        sys.exit(SAIDA_FALHA)
    NUCLEO = str(Path(args[i + 1]).resolve())   # AO LADO (27/11/2026, P0b; achado I6.2): era `NUCLEO = args[i + 1]`
    del args[i:i + 2]
if len(args) != 1:
    print(USO)   # AO LADO (27/11/2026, P0c): era sys.exit(USO) (exit 1)
    sys.exit(SAIDA_FALHA)
ACOM = Path(args[0]).resolve()

# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I6.1): era, sem try,
#   r = UM.open_container(ACOM.read_bytes(), UM.ONCOLOGIA_KEY)
#   fs = r["_files"]
# e um.acom ausente ou que não é tgl.acom saía por traceback com exit 1 (o de REPROVADO). Agora é falha de leitura: exit 3.
try:
    ACOM_BYTES = ACOM.read_bytes()
    r = UM.open_container(ACOM_BYTES, UM.ONCOLOGIA_KEY)
    fs = r["_files"]
except Exception as ex:  # noqa: BLE001
    print("conferência do um.acom: falha de leitura (%s) — o um.acom não abre; exit 3" % type(ex).__name__)
    sys.exit(3)
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era `r = UM.open_container(Path(sys.argv[1]).read_bytes(), UM.ONCOLOGIA_KEY)`.
integro = bool(r.get("all_files_verified")) and bool(r.get("meta_chain_ok"))
terc, pii = [], {}
for nome, b in fs.items():
    t = b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b)
    if TERCEIROS is not None and TERCEIROS.search(t):
        terc.append(nome)
    for k, rx in PII:
        if any(m.group(0) != MASK for m in rx.finditer(t)):
            pii.setdefault(k, []).append(nome)
print("membros: %d | com identificador de terceiro: %d %s | com padrão de dado pessoal: %s" % (
    len(fs), len(terc), terc[:5], {k: len(v) for k, v in pii.items()}))
for k, v in pii.items():
    print("  %s: %s" % (k, v[:6]))
if not integro:
    print("  integridade: algum membro não confere com o sha256 declarado, ou a meta-cadeia não fecha — REPROVA")
rc_cru = 1 if terc or pii or not integro else 0   # AO LADO (27/11/2026, P0b): era `rc_cru = 1 if terc or pii else 0`
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era `sys.exit(1 if terc or pii else 0)`; o veredito agora junta os dois conferidores.

def relatorio_nao_confirma(rc, t0):
    """AO LADO (27/11/2026, P0b; achado I6.1): o 0 e o 1 do filho só valem com o relatório DESTA chamada, que diga o mesmo exit e traga o
    sha256 deste um.acom. Devolve o motivo da recusa (None = confirma). O nome é o do conferidor por dentro: <pasta do um.acom>."""
    nome = re.sub(r"[^A-Za-z0-9._-]", "_", ACOM.parent.name or "alvo")
    p = Path(__file__).resolve().parent / ("varredura_conferencia_por_dentro_um.acom_%s.json" % nome)
    try:
        if p.stat().st_mtime < t0 - 2:
            return "o relatório %s não é desta chamada" % p.name
        d = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return "o relatório %s está ausente ou não abre" % p.name
    if not isinstance(d, dict) or type(d.get("exit")) is not int or d["exit"] != rc or d.get("aprovado") is not (rc == 0):
        return "o relatório %s não diz exit %d" % (p.name, rc)
    if d.get("alvo_sha256") != hashlib.sha256(ACOM_BYTES).hexdigest():
        return "o relatório %s não é deste um.acom (alvo_sha256)" % p.name
    return None


sys.stdout.flush()
if not POR_DENTRO.is_file() or not PYB.is_file():
    print("conferidor por dentro: %s ausente — falha fechado" % (POR_DENTRO.name if not POR_DENTRO.is_file() else "o python do backend"))
    rc_dentro = 3
else:
    t0 = time.time()
    try:
        rc_dentro = subprocess.run([str(PYB), "-X", "utf8", "-B", str(POR_DENTRO), "um.acom", str(ACOM), "--nucleo", NUCLEO],
                                   cwd=str(BACKEND)).returncode
    except OSError:
        rc_dentro = 3
    if rc_dentro not in (0, 1, 2, 3):
        rc_dentro = 3
    if rc_dentro in (0, 1):
        motivo = relatorio_nao_confirma(rc_dentro, t0)
        if motivo:
            sys.stdout.flush()
            print("conferidor por dentro: saiu com %d, mas %s — falha fechado (exit 3)" % (rc_dentro, motivo))
            rc_dentro = 3
rc = rc_dentro if rc_dentro in (2, 3) else (1 if (rc_cru or rc_dentro) else 0)
print("conferência do um.acom: texto cru %s | por dentro rc %d | %s" % (
    "aprovado" if rc_cru == 0 else "REPROVADO", rc_dentro, "APROVADO" if rc == 0 else "REPROVADO (exit %d)" % rc))
sys.exit(rc)
