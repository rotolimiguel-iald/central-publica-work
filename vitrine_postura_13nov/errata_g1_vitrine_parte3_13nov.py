# -*- coding: utf-8 -*-
"""Errata da G1, parte 3 (13/11/2026, claude-site-custodia; ordem e ratificação do operador de 13/11; de acordo da gerência c1): o README.

  primordial.py     os textos ratificados da vitrine por cima dos marcadores README_* do handoff (a fonte entra no PRIMORDIAL.json);
                    item novo h0dn.readme.apoios_fecho (marcador README_APOIOS_FECHO);
  readme_pinado.py  o topo fica com o painel do resultado e a frase da régua; o registro da Fase 9 V2 (README_FASE9_V2, sem mudar letra) vai
                    para junto da tabela dos ritos (decisão 5 do operador); o fecho dos três apoios sai do texto ratificado, e PARA se os
                    números dele não forem os que o gerador lê; REGISTRO_FASE9_V2.md perde a oração «is the open step» (era o estatuto daquela
                    data) e diz isso no cabeçalho; a proveniência chama o hash da Fase 9 V2 pelo nome.
Backup de bytes; cada troca contada (uma vez); idempotente pela marca. Uso: python -X utf8 <este>"""
import hashlib, subprocess, sys, time
from pathlib import Path

G = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
MARCA = "AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 3"
TS = time.strftime("%Y%m%d_%H%M%S")


def aplicar(nome, pares):
    p = G / nome
    b = p.read_bytes()
    assert b"\r\n" not in b, "%s deixou de ser LF - PARAR" % nome
    s = b.decode("utf-8")
    if MARCA in s:
        print("%-20s já aplicado" % nome)
        return
    for velho, novo in pares:
        assert s.count(velho) == 1, "%s: âncora %d vez(es): %r" % (nome, s.count(velho), velho[:110])
        s = s.replace(velho, novo)
    assert MARCA in s
    n = s.encode("utf-8")
    compile(s, str(p), "exec")
    bak = p.with_name(p.name + ".bak_%s_vitrine_p3" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_vp3")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n and len(n) > len(b)
    tmp.replace(p)
    print("%-20s %d -> %d B | backup sha16 %s | novo sha16 %s" % (nome, len(b), len(n), hashlib.sha256(b).hexdigest()[:16], hashlib.sha256(n).hexdigest()[:16]))


# ============================================================ primordial.py
P1a = '    marc = _marcadores(hp.read_text(encoding="utf-8"), versao)\n'
P1n = (P1a +
       '    # ' + MARCA + '; condições da gerência c1): os textos da vitrine RATIFICADOS pelo operador têm precedência\n'
       '    # sobre os marcadores README_* do handoff (a mesma regra do nos.py); arquivo de versão anterior, ou fonte pinada que mudou, PARA\n'
       '    try:\n'
       '        rat_v = H0DN.vitrine_ratificada(cam.CEN, versao)\n'
       '    except ValueError as e:\n'
       '        raise Falha(str(e))\n'
       '    if rat_v:\n'
       '        c.fonte("vitrine_ratificada", Path(cam.CEN) / "work" / "custodia_G1" / "decisoes" / ("VITRINE_RATIFICADA_%s.json" % versao), json_=False,\n'
       '                papel="os textos da vitrine ratificados pelo operador (precedência sobre os marcadores README_* do handoff)")\n'
       '    marc_h = H0DN.com_a_vitrine(marc, rat_v, versao)\n')
P2a = '        faltam_h = ["INICIO_%s_%s" % (mk, versao) for mk in H0DN.MARCADORES_README if "%s_%s" % (mk, versao) not in marc]\n'
P2n = '        faltam_h = ["INICIO_%s_%s" % (mk, versao) for mk in H0DN.MARCADORES_README if "%s_%s" % (mk, versao) not in marc_h]\n'
P3a = '                 "README_STATUS_5SIGMA": "status_5sigma", "README_H0DN": "paragrafo", "README_H0DN_EN": "paragrafo_en", "README_RITOS": "ritos"}\n'
P3n = ('                 "README_STATUS_5SIGMA": "status_5sigma", "README_H0DN": "paragrafo", "README_H0DN_EN": "paragrafo_en", "README_RITOS": "ritos",\n'
       '                 "README_APOIOS_FECHO": "apoios_fecho"}\n')
P4a = '            txt = marc["%s_%s" % (mk, versao)].strip("\\n")\n'
P4n = '            txt = marc_h["%s_%s" % (mk, versao)].strip("\\n")\n'
P5a = '            if mk in ("README_PRIMORDIAL_5SIGMA", "README_H0DN", "README_H0DN_EN") and "\\n" in txt:\n'
P5n = '            if mk in ("README_PRIMORDIAL_5SIGMA", "README_H0DN", "README_H0DN_EN", "README_APOIOS_FECHO") and "\\n" in txt:\n'
P6a = '            c.derivar("h0dn.readme." + ids_h[mk], txt, "handoff", "marcador INICIO_%s_%s" % (mk, versao), "marcador")\n'
P6n = ('            if rat_v and mk in rat_v["textos"]:\n'
       '                c.derivar("h0dn.readme." + ids_h[mk], txt, "vitrine_ratificada", "textos/%s/texto" % mk, "texto ratificado pelo operador")\n'
       '            else:\n'
       '                c.derivar("h0dn.readme." + ids_h[mk], txt, "handoff", "marcador INICIO_%s_%s" % (mk, versao), "marcador")\n')
aplicar("primordial.py", [(P1a, P1n), (P2a, P2n), (P3a, P3n), (P4a, P4n), (P5a, P5n), (P6a, P6n)])

# ============================================================ readme_pinado.py
R1a = '    return s[:i + 2] + "\\n" + C.v("h0dn.readme.painel") + "\\n\\n" + C.v("h0dn.readme.fase9_v2") + "\\n\\n> " + C.v("h0dn.readme.primordial_5sigma") + "\\n"\n'
R1n = ('    # ' + MARCA + '; decisão 5 do operador): o registro da Fase 9 V2 sai do topo e vai, inteiro, para junto da\n'
       '    # tabela dos ritos (b_ritos_h0dn); o topo fica com o painel do resultado e a frase da régua\n'
       '    return s[:i + 2] + "\\n" + C.v("h0dn.readme.painel") + "\\n\\n> " + C.v("h0dn.readme.primordial_5sigma") + "\\n"\n')
R2a = '    return _trocar(s, velho, C.v("h0dn.readme.ritos").strip("\\n") + "\\n", "b_ritos")\n'
R2n = ('    # (13/11/2026) depois da tabela, o registro da Fase 9 V2 (README_FASE9_V2), inteiro e sem mudar uma letra\n'
       '    return _trocar(s, velho, C.v("h0dn.readme.ritos").strip("\\n") + "\\n", "b_ritos") + "\\n" + C.v("h0dn.readme.fase9_v2").strip("\\n") + "\\n"\n')
R3a = 'def b_h0dn_paragrafo(C):\n    return C.v("h0dn.readme.paragrafo")\n'
R3n = ('def b_apoios_h0dn(C):\n'
       '    """(13/11/2026) O fecho do bloco dos três apoios com o H0DN aberto: a frase «What nature decides is not proved: the decisive open factor…»\n'
       '    dá lugar ao texto ratificado (h0dn.readme.apoios_fecho). Os números do texto ratificado têm de ser os que o gerador lê hoje; senão PARA."""\n'
       '    s = b_apoios(C)\n'
       '    if not h0dn_aberto(C):\n'
       '        return s\n'
       '    v = C.v\n'
       '    d = v("hubble.degrau_creditacao_sigma")\n'
       '    esc1, esc2 = v("massa.escada_primeira"), v("massa.escada_ultima")\n'
       '    d1, m2 = "%.2f" % v("d1.tensao_sigma"), "%.2f" % v("massa.tensao_sigma")\n'
       '    escada = "the ladder %sσ (%s) \\u2192 %sσ (%s)" % ("%.2f" % esc1["tensao_sigma"], esc1["data"], "%.2f" % esc2["tensao_sigma"], esc2["data"])\n'
       '    velho = ("**None of the three failed.** **What nature decides is not proved:** the decisive open factor is \\u03b2_TGL itself at \\u2265 %d\\u03c3; the tensions measured against \\u03b2 are below %d\\u03c3 too "\n'
       '             "(D1 %sσ, charge R6 inconclusive; neutrino m\\u2082 %sσ, %s). Full reading and what is **not claimed**: [`ESTADO_ATUAL.md`](%s).\\n" % (d, d, d1, m2, escada, C.u("estado")))\n'
       '    novo = v("h0dn.readme.apoios_fecho").strip("\\n")\n'
       '    falta = [x for x in ("D1 %sσ" % d1, "neutrino m\\u2082 %sσ" % m2, escada, "%d\\u03c3 kill rule" % d) if x not in novo]\n'
       '    if falta:\n'
       '        raise Falha("H0DN aberto: o fecho ratificado dos três apoios não traz os números que o gerador lê hoje: %s" % falta)\n'
       '    if novo.count("`ESTADO_ATUAL.md`") != 1:\n'
       '        raise Falha("H0DN aberto: o fecho ratificado dos três apoios não nomeia `ESTADO_ATUAL.md` uma vez (o link não se monta)")\n'
       '    return _trocar(s, velho, novo.replace("`ESTADO_ATUAL.md`", "[`ESTADO_ATUAL.md`](%s)" % C.u("estado")) + "\\n", "b_apoios")\n'
       '\n\n'
       'def b_proveniencia_h0dn(C):\n'
       '    """(13/11/2026) Com o H0DN aberto, o hash que a linha chamava «Hubble result» é o do resultado da Fase 9 V2: passa a ser chamado pelo nome."""\n'
       '    s = b_proveniencia(C)\n'
       '    return _trocar(s, "Hubble result `", "Phase 9 V2 result `", "b_proveniencia") if h0dn_aberto(C) else s\n'
       '\n\n' + R3a)
R4a = '    hub = "> **Hubble-ratio test**" + s[s.index(_ANCORA_HUBBLE) + len(_ANCORA_HUBBLE):]\n'
R4n = (R4a +
       '    # ' + MARCA + '): a oração «β_TGL in nature at Nσ is the open step» era o estatuto daquela data; no registro\n'
       '    # ela sai (o estatuto de hoje está no topo do README) e o cabeçalho diz que saiu\n'
       '    aberto = "; \\u03b2_TGL in nature at %d\\u03c3 is the open step" % C.v("hubble.degrau_creditacao_sigma")\n'
       '    if hub.count(aberto) != 1:\n'
       '        raise Falha("H0DN aberto: a oração do passo aberto não está uma vez no painel da Fase 9 V2 (o registro não se monta)")\n'
       '    hub = hub.replace(aberto, "")\n')
R5a = ('            "by date and sha256 instead of transcribed, under the author\\u2019s rule of %s (verbatim file sha16 `%s`). It stays true about that test.*\\n\\n"\n'
       '            % (C.v("hubble.data_abertura"), C.prim_sha16, C.v("selo.versao"), C.v("h0dn.registro"), C.v("operador.data"), d_regra, sha_regra)\n')
R5n = ('            "by date and sha256 instead of transcribed, under the author\\u2019s rule of %s (verbatim file sha16 `%s`), and for its closing clause, which called "\n'
       '            "\\u03b2_TGL in nature at %d\\u03c3 the open step: that was the status of that date, and the clause was cut on 13/11/2026 (the status now is at the top of the README). "\n'
       '            "It stays true about that test.*\\n\\n"\n'
       '            % (C.v("hubble.data_abertura"), C.prim_sha16, C.v("selo.versao"), C.v("h0dn.registro"), C.v("operador.data"), d_regra, sha_regra, C.v("hubble.degrau_creditacao_sigma"))\n')
R6a = 'BLOCOS = {"primordial": b_primordial_h0dn, "hubble_pt": b_hubble_pt_h0dn, "status": b_status_h0dn, "apoios": b_apoios, "ritos": b_ritos_h0dn, "selo": b_selo,\n          "proveniencia": b_proveniencia, "mudou": b_mudou,'
R6n = 'BLOCOS = {"primordial": b_primordial_h0dn, "hubble_pt": b_hubble_pt_h0dn, "status": b_status_h0dn, "apoios": b_apoios_h0dn, "ritos": b_ritos_h0dn, "selo": b_selo,\n          "proveniencia": b_proveniencia_h0dn, "mudou": b_mudou,'
aplicar("readme_pinado.py", [(R1a, R1n), (R2a, R2n), (R3a, R3n), (R4a, R4n), (R5a, R5n), (R6a, R6n)])
r = subprocess.run([sys.executable, "-W", "error", "-X", "utf8", "-c",
                    "import sys; sys.path.insert(0, r'C:\\IALD\\Central de Patentes\\tools'); from custodia_g1 import primordial, readme_pinado; print('importa: BLOCOS', sorted(readme_pinado.BLOCOS))"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
print((r.stdout + r.stderr).strip()[-500:])
sys.exit(r.returncode)
