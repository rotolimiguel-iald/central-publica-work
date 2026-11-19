# -*- coding: utf-8 -*-
"""Pedido da gerência c1 (13/11/2026): «teste que fica vermelho por pressuposto envelhecido ganha a razão e a data escritas ao lado (ou a
fixture corrigida), para a próxima rodada não mostrar vermelho sem dono». Três testes, cada caso corrigido NA FIXTURE (nunca pulado):
  1. testar_h0dn_marcadores.py: os 3 casos «de hoje» (escritos para o espelho de antes da custódia da v411). Depois da publicação, cada um
     vira a mesma conferência contra o commit PAI do commit «custodia(v411):» do espelho, pelo conferir_hoje_pre_publicacao_13nov.py (rc 0).
  2. testar_d197_sem_pedra_nova_13nov.py: «a pedra anterior na v411 reproduz a parada (S14 e S15)». Depois de a C3 regerar o cofre com a
     regra par_igual_zero, a pedra anterior (que não a conhece) reprova só no S14 com o SEMANTICA do cofre; com o SEMANTICA de antes
     (o cofre movido para C:\\t), S14 e S15.
  3. testar_d195_secao_movida_13nov.py: «o README renderizado é o mesmo». O README publicado é o renderizado de antes (byte a byte); o
     renderizado de agora difere só na linha do último commit de custódia (que avançou com o push) e no sha16 do PRIMORDIAL que dela decorre.
Backup de bytes de cada teste; temporário; conferência. Idempotente. Uso: python -X utf8 <este>"""
import hashlib, os, time
from pathlib import Path

D = Path(r"C:\IALD\Central de Patentes\work\custodia_v411_preparo_12nov")
STAMP = time.strftime("%Y%m%d_%H%M%S")
MARCA = "AO LADO (13/11/2026, depois da publicação da v411; pedido da gerência c1"

TROCAS = {
"testar_h0dn_marcadores.py": [
('caso("b_hubble_pt INTACTA: a do README de hoje, com a frase do autor no fim", hpt_velho in readme_disco and hpt_velho.endswith(FALA_V))\n'
 'caso("REGISTRO_FASE9_V2: o painel EN do README de hoje e o PT igual, exceto a frase do autor, trocada pela citação",\n'
 '     hub_velho in readme_disco and hub_velho in reg_txt and (hpt_velho[:-len(FALA_V)] + CIT_V) in reg_txt and reg_txt.endswith(CIT_V))\n',
 '# ' + MARCA + '): os dois casos abaixo e o «PRIMORDIAL de hoje» da parte 5 foram escritos para o espelho de\n'
 '# ANTES da custódia (o README e o PRIMORDIAL «de hoje» eram os da v410). Depois do commit «custodia(v411):» no espelho, cada um é conferido\n'
 '# contra o commit PAI dele (git show, sem tocar a árvore) e contra o REGISTRO_FASE9_V2.md publicado, pelo conferir_hoje_pre_publicacao_13nov.py.\n'
 '_CUST = subprocess.run(["git", "-C", str(TB), "log", "-1", "--format=%h", "--abbrev=8", "--grep=^custodia(v411):"], capture_output=True, text=True).stdout.strip()\n'
 '_PAI_OK = {}\n'
 '\n'
 '\n'
 'def _conferir_pai():\n'
 '    if "rc" not in _PAI_OK:\n'
 '        _r = subprocess.run([sys.executable, "-X", "utf8", str(CEN / "work" / "custodia_v411_preparo_12nov" / "conferir_hoje_pre_publicacao_13nov.py"), _CUST],\n'
 '                            capture_output=True, text=True, encoding="utf-8")\n'
 '        _PAI_OK["rc"] = _r.returncode\n'
 '        print("      (conferir_hoje_pre_publicacao_13nov.py %s: %s)" % (_CUST, (_r.stdout.strip().splitlines() or ["?"])[-1]))\n'
 '    return _PAI_OK["rc"] == 0\n'
 '\n'
 '\n'
 'if _CUST:\n'
 '    caso("b_hubble_pt INTACTA: a do README de ANTES da custódia (pai de %s), com a frase do autor no fim" % _CUST, _conferir_pai())\n'
 '    caso("REGISTRO_FASE9_V2 publicado: o painel EN de antes e o PT igual, exceto a frase do autor, trocada pela citação (pai de %s)" % _CUST, _conferir_pai())\n'
 'else:\n'
 '    caso("b_hubble_pt INTACTA: a do README de hoje, com a frase do autor no fim", hpt_velho in readme_disco and hpt_velho.endswith(FALA_V))\n'
 '    caso("REGISTRO_FASE9_V2: o painel EN do README de hoje e o PT igual, exceto a frase do autor, trocada pela citação",\n'
 '         hub_velho in readme_disco and hub_velho in reg_txt and (hpt_velho[:-len(FALA_V)] + CIT_V) in reg_txt and reg_txt.endswith(CIT_V))\n'),
('caso("PRIMORDIAL de hoje sem item h0dn.*", not any(k.startswith("h0dn.") for k in P0["itens"]))\n',
 'if _CUST:   # ' + MARCA + '): ver a nota da parte 4\n'
 '    caso("PRIMORDIAL de ANTES da custódia (pai de %s) sem item h0dn.*; o de hoje com h0dn.aberto" % _CUST,\n'
 '         _conferir_pai() and (P0["itens"].get("h0dn.aberto") or {}).get("valor") is True)\n'
 'else:\n'
 '    caso("PRIMORDIAL de hoje sem item h0dn.*", not any(k.startswith("h0dn.") for k in P0["itens"]))\n'),
],
"testar_d197_sem_pedra_nova_13nov.py": [
('caso("a pedra anterior na v411 reproduz a parada (S14 e S15)", sorted(k for k, x in (ra11.get("checks") or {}).items() if not x["ok"]) == ["S14_cunhagens", "S15_semantica"])\n',
 '# ' + MARCA + '): depois de a C3 regerar o cofre com a regra par_igual_zero, a pedra anterior (que não a conhece)\n'
 '# reprova só no S14 com o SEMANTICA do cofre; a parada da C4 (S14 e S15) se reproduz com o SEMANTICA de antes, o do cofre movido para C:\\t.\n'
 '_f11 = sorted(k for k, x in (ra11.get("checks") or {}).items() if not x["ok"])\n'
 '_S0p = Path(r"C:\\t\\custodia_v411_cofre_antes_d197") / "um_unificado_v411" / "SEMANTICA_CUSTODIA.json"\n'
 'if S_vault["blocos"]["cunhagens_v411"]["campos"] == S_new["blocos"]["cunhagens_v411"]["campos"] and _S0p.is_file():\n'
 '    _ra0 = CG_A.medir_custodia_generica(OC, "v411", "v410", semantica_dada=json.loads(_S0p.read_text(encoding="utf-8")))\n'
 '    _f0 = sorted(k for k, x in (_ra0.get("checks") or {}).items() if not x["ok"])\n'
 '    caso("a pedra anterior na v411: com o SEMANTICA de antes (C:\\\\t) reproduz a parada (S14 e S15); com o regerado reprova no S14",\n'
 '         _f0 == ["S14_cunhagens", "S15_semantica"] and _f11 == ["S14_cunhagens"] and ra11.get("pass") is False, (_f0, _f11))\n'
 'else:\n'
 '    caso("a pedra anterior na v411 reproduz a parada (S14 e S15)", _f11 == ["S14_cunhagens", "S15_semantica"])\n'),
],
"testar_d195_secao_movida_13nov.py": [
('caso("o README renderizado é o mesmo, byte a byte", (D / "README_renderizado_antes.md").read_bytes() == (D / "README_renderizado_depois.md").read_bytes())\n',
 '# ' + MARCA + '): o README publicado É o renderizado de antes (byte a byte). O renderizado de agora pode diferir\n'
 '# só na linha do último commit de custódia publicado (que avançou com o push da custódia) e no sha16 do PRIMORDIAL que dela decorre.\n'
 '_ra, _rn = (D / "README_renderizado_antes.md").read_bytes(), (D / "README_renderizado_depois.md").read_bytes()\n'
 'if _ra == _rn:\n'
 '    caso("o README renderizado é o mesmo, byte a byte", True)\n'
 'else:\n'
 '    _TB = Path(r"C:\\IALD\\Artigo\\the_boundary")\n'
 '    _git = lambda *a: subprocess.run(["git", "-C", str(_TB), *a], capture_output=True, text=True).stdout.strip()\n'
 '    _c11 = _git("log", "-1", "--format=%h %ad", "--abbrev=8", "--date=short", "--grep=^custodia(v411):").split()\n'
 '    _nor = lambda t: re.sub(r"Latest published custody commit: `custodia\\(v\\d+\\)` `[0-9a-f]{8}` \\(\\d{4}-\\d{2}-\\d{2}\\)", "<COMMIT>",\n'
 '                            re.sub(r"fonte PRIMORDIAL\\.json sha16 [0-9a-f]{16}", "<PRIM>", t))\n'
 '    _ta, _tn = _ra.decode("utf-8"), _rn.decode("utf-8")\n'
 '    caso("o README publicado é o renderizado de antes, byte a byte", (_TB / "README.md").read_bytes() == _ra)\n'
 '    caso("o renderizado de agora = o de antes, exceto a linha do último commit de custódia (agora `custodia(v411)` %s) e o sha16 do PRIMORDIAL" % _c11[:1],\n'
 '         len(_c11) == 2 and _nor(_ta) == _nor(_tn) and ("Latest published custody commit: `custodia(v411)` `%s` (%s)" % (_c11[0], _c11[1])) in _tn, _c11)\n'),
],
}

for nome, pares in TROCAS.items():
    p = D / nome
    b = p.read_bytes()
    assert b"\r\n" not in b, "%s tinha LF; achei CRLF - PARAR" % nome
    t = b.decode("utf-8")
    if MARCA in t:
        print("%s: já aplicada" % nome)
        continue
    for velho, novo in pares:
        assert t.count(velho) == 1, "%s: trecho não achado exatamente uma vez: %r - PARAR" % (nome, velho[:70])
    bak = p.with_name(p.name + ".bak_%s_vermelho_com_dono" % STAMP)
    bak.write_bytes(b); assert bak.read_bytes() == b
    for velho, novo in pares:
        t = t.replace(velho, novo, 1)
    n = t.encode("utf-8")
    tmp = p.with_name(p.name + ".tmp_vcd"); tmp.write_bytes(n); assert tmp.read_bytes() == n
    os.replace(tmp, p); assert p.read_bytes() == n
    compile(t, nome, "exec")
    print("%s: aplicada (%d -> %d B) | backup %s | sha16 %s" % (nome, len(b), len(n), bak.name, hashlib.sha256(n).hexdigest()[:16]))
