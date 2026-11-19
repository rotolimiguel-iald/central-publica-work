# -*- coding: utf-8 -*-
"""gerar_cartao_estado.py (13/11/2026): com a leitura do H0DN o estado.json passou do teto (4357 > 4096 B). O teto fica; a entrada da Fase 9 V2
no histórico guarda só o registro, o z_disc, o p e o veredito (os demais números dela seguem no estado.txt e no REGISTRO_FASE9_V2.md), o nome
do teste fica só em inglês e o campo do modelo de erros sai (a leitura em prosa já o diz). Backup de bytes; trocas contadas."""
import hashlib, time
from pathlib import Path

P = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\gerar_cartao_estado.py")
b = P.read_bytes()
s = b.decode("utf-8")
MARCA = "(13/11/2026, o teto do cartão)"
if MARCA in s:
    print("já aplicado")
else:
    pares = [
        ("    _v2 = dict(cartao['leitura_corrente'])\n"
         "    _v2['estatuto'] = 'earlier reading (Phase 9 V2); superseded as current reading by H0DN x BG1'\n",
         "    # " + MARCA + ": do registro da Fase 9 V2 ficam o z_disc com o p e o veredito; os demais numeros seguem no estado.txt e no REGISTRO_FASE9_V2.md\n"
         "    _v2 = {k: cartao['leitura_corrente'][k] for k in ('registro', 'z_disc_calibrado', 'p_unilateral', 'veredito')}\n"
         "    _v2['estatuto'] = 'earlier reading (Phase 9 V2), below the 5-sigma step; not current'\n"),
        ("        'teste': 'H0DN x BG1 (local/background Hubble ratio) / razao de Hubble local/fundo', 'registro': H0,\n"
         "        'aberto_uma_vez_utc': _r['values']['atos']['inicio_da_abertura_utc'][:19] + 'Z', 'modelo_de_erros': _p['modelo'],\n",
         "        'teste': 'H0DN x BG1 (local/background Hubble ratio)', 'registro': H0,\n"
         "        'aberto_uma_vez_utc': _r['values']['atos']['inicio_da_abertura_utc'][:19] + 'Z',\n"),
    ]
    for velho, novo in pares:
        assert s.count(velho) == 1, (s.count(velho), velho[:70])
        s = s.replace(velho, novo)
    compile(s, str(P), "exec")
    n = s.encode("utf-8")
    bak = P.with_name(P.name + ".bak_%s_teto" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = P.with_name(P.name + ".tmp_teto")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    tmp.replace(P)
    print("gerar_cartao_estado.py %d -> %d B | novo sha16 %s" % (len(b), len(n), hashlib.sha256(n).hexdigest()[:16]))
