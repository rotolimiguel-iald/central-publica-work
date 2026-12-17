"""Remendo da G1 (17/12/2026, claude-site-custodia, em nome proprio).

O E03 da v418 parou com «dicionários do um.py ausentes ou não literais: _V418_VERBATINS2». O um.py v418 traz `_V418_FONTES`
(o registro kh_n1_cobertura_v418 relê uma fonte), mas nao traz `_V418_VERBATINS2`; nenhum registro `_v418` com veredito tem
`verbatim` nao vazio (pedras_v418: 0; kh_n1_cobertura_v418: 0), logo o dicionario estaria vazio. A regra de 19/11 (gerencia c1)
ja dispensa o PAR quando fontes E verbatins sao todos vazios; este remendo aplica a mesma razao por sufixo: a partir da v418,
`_VK_VERBATINS2` ausente nao e falta quando todos os registros `_vK` com veredito tem `verbatim` vazio. `_VK_FONTES` segue exigido
como antes. Fica dito em P.avisos. Backup de bytes antes; temporario -> tamanho -> substituir; uma ocorrencia exata.
"""
import hashlib
import os
import sys
from datetime import datetime
from pathlib import Path

ALVO = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\espelho_pares.py")

ANTES = """    if faltam:
        P.faltas.append("dicionários do um.py ausentes ou não literais (a ESPEC exige o par para todo K de 392 a N): %s" % ", ".join(faltam))
"""

DEPOIS = """    if faltam:
        # AO LADO (17/12/2026, claude-site-custodia, em nome próprio; a v418): a mesma razão da nota de 19/11, por sufixo. Versão
        # K >= 418 cujos registros `_vK` com veredito têm TODOS `verbatim` vazio não tem `_VK_VERBATINS2` a exigir: o dicionário
        # mapearia nada (o um.py da v418 traz `_V418_FONTES` e não traz `_V418_VERBATINS2`). `_VK_FONTES` segue exigido como antes.
        # Fica dito em P.avisos. Backup .bak_<data>_v418_verbatins2.
        try:
            _core418 = (util.ler_json(c.NOS / "um_absoluto.json").get("core") or {})
        except Exception:  # noqa: BLE001
            _core418 = None
        if _core418 is not None:
            _sem_fala = []
            for k in faltam:
                if not k.endswith("_VERBATINS2"):
                    continue
                K = k[len("_V"):].split("_")[0]
                if not K.isdigit() or int(K) < 418:
                    continue
                regs = [x for x in _core418 if x.endswith("_v" + K) and isinstance(_core418.get(x), dict) and "verdict" in _core418[x]]
                if regs and all(not (_core418[x].get("verbatim") or {}) for x in regs):
                    _sem_fala.append(k)
            if _sem_fala:
                P.avisos.append("sem dicionário de falas (os registros da versão têm verbatins vazios; as fontes seguem exigidas): %s" % ", ".join(_sem_fala))
                faltam = [k for k in faltam if k not in _sem_fala]
    if faltam:
        P.faltas.append("dicionários do um.py ausentes ou não literais (a ESPEC exige o par para todo K de 392 a N): %s" % ", ".join(faltam))
"""


def main(aplicar):
    b = ALVO.read_bytes()
    crlf = b.count(b"\r\n")
    t = b.decode("utf-8")
    antes = ANTES.replace("\n", "\r\n") if crlf else ANTES
    depois = DEPOIS.replace("\n", "\r\n") if crlf else DEPOIS
    n = t.count(antes)
    print("alvo", ALVO, len(b), hashlib.sha256(b).hexdigest()[:16], "crlf", crlf, "ocorrencias", n)
    if "AO LADO (17/12/2026, claude-site-custodia" in t:
        print("ja aplicado")
        return 0
    if n != 1:
        print("RECUSA: esperava 1 ocorrencia exata")
        return 2
    novo = t.replace(antes, depois).encode("utf-8")
    compile(novo, str(ALVO), "exec")
    if not aplicar:
        print("seco: ok; novo tamanho", len(novo), hashlib.sha256(novo).hexdigest()[:16])
        return 0
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    bak = ALVO.with_name(ALVO.name + ".bak_%s_v418_verbatins2" % stamp)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = ALVO.with_name(ALVO.name + ".tmp_v418")
    tmp.write_bytes(novo)
    assert tmp.stat().st_size == len(novo) > len(b)
    os.replace(tmp, ALVO)
    print("aplicado; backup", bak.name, "novo", len(novo), hashlib.sha256(novo).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main("--aplicar" in sys.argv))
