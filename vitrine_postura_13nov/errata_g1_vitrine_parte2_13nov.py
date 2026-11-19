# -*- coding: utf-8 -*-
"""Errata da G1, parte 2 (13/11/2026, claude-site-custodia; ordem e ratificação do operador de 13/11; de acordo e DUAS TRAVAS da gerência c1):
o estatuto_h0dn.json v2 e as guardas da vitrine.

  1. h0dn_trechos_estatuto.json: a tabela nova (marcadores da vitrine, trocas de chave, superfícies) — os trechos VELHOS foram medidos nas
     saídas de hoje (work\\vitrine_postura_13nov\\sondar_trechos_velhos_13nov.py: cada um aparece uma vez onde se diz);
  2. h0dn.py: README_APOIOS_FECHO entra nos marcadores do README; MARCADORES_VITRINE; o E04 confere os textos novos, resolve as trocas e
     grava o JSON v2; o gancho v2 nos três geradores do espelho (estatuto_tres_apoios.py, gerar_estado_atual.py, gerar_portas.py);
     `vitrine_ratificada` não trava o passado; as guardas `guarda_do_rotulo` (trava 1) e `guarda_do_elo` (trava 2);
  3. nos.py: os textos ratificados entram por cima dos corpos do handoff (uma fonte só para o E04, o E08 e as conferências);
  4. textos.py: os marcadores da vitrine passam a ser exigidos quando o E04 está pendente;
  5. site.py e espelho.py: as duas guardas rodam nas conferências do E15 e do E08.
Backup de bytes de cada arquivo; fim de linha respeitado; cada troca contada (uma vez); idempotente pela marca. Uso: python -X utf8 <este>"""
import hashlib, json, subprocess, sys, time
from pathlib import Path

G = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
MARCA = "AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 2"
TS = time.strftime("%Y%m%d_%H%M%S")
feito = []


def aplicar(nome, pares, apendice=""):
    p = G / nome
    b = p.read_bytes()
    crlf = b.count(b"\r\n") == b.count(b"\n") and b"\r\n" in b
    assert crlf or b"\r\n" not in b, "%s tem fim de linha misto - PARAR" % nome
    s = b.decode("utf-8")
    if MARCA in s:
        print("%-28s já aplicado" % nome)
        return
    nl = "\r\n" if crlf else "\n"
    for velho, novo in pares:
        velho, novo = velho.replace("\n", nl), novo.replace("\n", nl)
        assert s.count(velho) == 1, "%s: âncora %d vez(es): %r" % (nome, s.count(velho), velho[:100])
        s = s.replace(velho, novo)
    if apendice:
        s = s.rstrip("\r\n") + nl + apendice.replace("\n", nl)
    assert MARCA in s, "%s: a marca não entrou" % nome
    n = s.encode("utf-8")
    compile(s, str(p), "exec")
    bak = p.with_name(p.name + ".bak_%s_vitrine_p2" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_vp2")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n and len(n) > len(b)
    tmp.replace(p)
    feito.append(nome)
    print("%-28s %d -> %d B | backup sha16 %s | novo sha16 %s" % (nome, len(b), len(n), hashlib.sha256(b).hexdigest()[:16], hashlib.sha256(n).hexdigest()[:16]))


# ============================================================ 1. a tabela (h0dn_trechos_estatuto.json)
TAB3 = ["tabela_en", "secao_md", "secao_md_readme"]
NOVO_TAB = {
    "vitrine_ao_lado": ("AO LADO (13/11/2026, claude-site-custodia; a vitrine ratificada pelo operador em 13/11/2026; de acordo e travas da gerencia c1): os marcadores "
                        "da vitrine que o E04 confere e grava em tools/estatuto_h0dn.json (v2); as trocas de chave do estatuto_tres_apoios.py que nao tinham "
                        "encaixe; as trocas por superficie gerada. Em `novo`, {ID} e' o texto do marcador ID, {velho} o trecho que sai, e {CAMINHO_EN_MD} / "
                        "{CAMINHO_PT_MD} a linha GERADA do caminho para as sete ressalvas (URL do TUNEL.json). Os trechos velhos foram medidos nas saidas de 13/11."),
    "vitrine": ["VITRINE_ELO_EN_BAIXA", "VITRINE_ELO_PT_BAIXA", "VITRINE_ELO_PT_ASCII", "VITRINE_ELO_PT_ASCII_BAIXA", "VITRINE_REGUA_PONTEIRO_EN",
                "VITRINE_INDEX_MD_ITEM6", "VITRINE_TLDR_NATURE_EN", "VITRINE_ESTADO_TXT_EN", "VITRINE_ESTADO_TITULO", "VITRINE_BRIEF_P2_EN",
                "VITRINE_T_TABELA_V2_EN", "VITRINE_T_TABELA_ATUAL_EN", "VITRINE_T_TABELA_FASE9_V1_EN", "ESTADO_SECAO_DO_TESTE_EN"],
    "multilinha": ["ESTADO_SECAO_DO_TESTE_EN"],
    "trocas": [
        {"chaves": ["linha_pt"], "velho": "o que a natureza decide não se prova: o fator decisivo aberto é β_TGL na natureza a 5σ", "novo": "{VITRINE_ELO_PT_BAIXA}"},
        {"chaves": ["cartao_en"], "velho": "what nature decides is not proved", "novo": "{VITRINE_REGUA_PONTEIRO_EN}"},
        {"chaves": ["regua_curta_en"], "velho": "what nature decides is not proved", "novo": "{VITRINE_REGUA_PONTEIRO_EN}"},
        {"chaves": TAB3, "velho": "**current: the Unique Word Test** (V2)", "novo": "{VITRINE_T_TABELA_V2_EN}"},
        {"chaves": TAB3, "velho": ", not reached (4.44 < 5)", "novo": "{VITRINE_T_TABELA_ATUAL_EN}"},
        {"chaves": TAB3, "velho": "Phase 9’s frozen verdict reads", "novo": "{VITRINE_T_TABELA_FASE9_V1_EN}"},
        {"chaves": ["p2_en", "secao_md"], "velho": " Pinning Phase 9’s readers by sha256 lifts its `INCONCLUSIVE_SYSTEMATICS`, but under its V1 it would still not discriminate (z_disc 4.28 < 5).", "novo": ""},
    ],
    "superficies": {
        "read-brief.md": [
            {"velho": "What nature decides is not proved: P2 — β_TGL in nature at ≥ 5σ — is the decisive open factor. From ESTADO_ATUAL «What is NOT proved»", "novo": "{VITRINE_BRIEF_P2_EN}"},
            {"velho": "o que a natureza decide não se prova — o fator decisivo aberto é β_TGL na natureza a 5σ", "novo": "{VITRINE_ELO_PT_BAIXA}"}],
        "site:llms.txt": [
            {"velho": "a leitura corrente da natureza (z_disc com o p e a linha dos 5 sigma) e a V1\n  historica separada",
             "novo": "a leitura corrente da natureza (o teste H0DN x BG1, com as duas linhas) e o\n  historico separado"},
            {"velho": "O fator decisivo aberto e beta_TGL na natureza a 5 sigma.", "novo": "{VITRINE_ELO_PT_ASCII}"}],
        "site:llms-full.txt": [{"velho": "O elo pendente, dito: beta_TGL na natureza a 5 sigma.", "novo": "{VITRINE_ELO_PT_ASCII}"}],
        "site:index.md": [{"velho": "**O elo pendente, dito:** `β_TGL` na natureza a 5σ. Enquanto não houver, **não se credita** — e `NOT_FALSIFIED` nunca é `CONFIRMED`.",
                           "novo": "{VITRINE_INDEX_MD_ITEM6} — e `NOT_FALSIFIED` nunca é `CONFIRMED`. {CAMINHO_PT_MD}"}],
        "llms.txt": [{"velho": "o fator decisivo aberto e' beta_TGL na natureza a 5 sigma", "novo": "{VITRINE_ELO_PT_ASCII_BAIXA}"}],
        "site:index.html#porta-texto": [{"velho": "what nature decides is not proved", "novo": "{VITRINE_ELO_EN_BAIXA}"}],
        "ESTADO_ATUAL.md": [{"velho": "What is NOT proved · o que NÃO está provado", "novo": "{VITRINE_ESTADO_TITULO}"}],
    },
}
pj = G / "h0dn_trechos_estatuto.json"
bj = pj.read_bytes()
dj = json.loads(bj.decode("utf-8"))
if "vitrine" in dj:
    print("%-28s já aplicado" % pj.name)
else:
    dj.update(NOVO_TAB)
    nj = (json.dumps(dj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    bak = pj.with_name(pj.name + ".bak_%s_vitrine_p2" % TS)
    bak.write_bytes(bj)
    assert bak.read_bytes() == bj
    tmp = pj.with_name(pj.name + ".tmp_vp2")
    tmp.write_bytes(nj)
    assert json.loads(tmp.read_bytes().decode("utf-8")) == dj and len(nj) > len(bj)
    tmp.replace(pj)
    feito.append(pj.name)
    print("%-28s %d -> %d B | novo sha16 %s" % (pj.name, len(bj), len(nj), hashlib.sha256(nj).hexdigest()[:16]))

# ============================================================ 2. h0dn.py
H1a = '                     "README_RITOS")                      # a linha (ou as linhas) da tabela dos ritos no lugar da linha da Fase 9 V2\n'
H1n = ('                     "README_RITOS",                      # a linha (ou as linhas) da tabela dos ritos no lugar da linha da Fase 9 V2\n'
       '                     "README_APOIOS_FECHO")               # (13/11) o fecho do bloco dos três apoios, no lugar de «What nature decides is not proved: the decisive open factor…»\n')
H2a = ('MARCADORES_ESTATUTO = tuple(TRECHOS["marcadores"])          # ESTATUTO_<CHAVE> (nove) + ESTATUTO_P2_EN + ESTATUTO_P2_PT\n'
       'TODOS = (MARCADOR_NOTA,) + MARCADORES_README + MARCADORES_ESTATUTO\n')
H2n = ('MARCADORES_ESTATUTO = tuple(TRECHOS["marcadores"])          # ESTATUTO_<CHAVE> (nove) + ESTATUTO_P2_EN + ESTATUTO_P2_PT\n'
       '# ' + MARCA + '; ordem e ratificação do operador de 13/11; de acordo e travas da gerência c1): os textos da vitrine que o E04\n'
       '# confere e grava em tools/estatuto_h0dn.json v2 (as trocas de chave sem encaixe, as trocas por superfície e os textos lidos por id).\n'
       'MARCADORES_VITRINE = tuple(TRECHOS.get("vitrine") or ())\n'
       'TODOS = (MARCADOR_NOTA,) + MARCADORES_README + MARCADORES_ESTATUTO + MARCADORES_VITRINE\n')
H3a = '    falta = ["INICIO_%s_%s" % (mk, versao) for mk in MARCADORES_ESTATUTO if "%s_%s" % (mk, versao) not in corpos]\n'
H3n = '    falta = ["INICIO_%s_%s" % (mk, versao) for mk in MARCADORES_ESTATUTO + MARCADORES_VITRINE if "%s_%s" % (mk, versao) not in corpos]\n'
H4a = '    if reg is None:   # AO LADO (12/11/2026): a seção do ESTADO_ATUAL sai do registro; sem ele, PARA\n'
H4n = ('    # (13/11/2026) os textos da vitrine: uma linha (salvo os declarados multilinha), sem «{{», números e F67 contra o registro, portão\n'
       '    extras = {}\n'
       '    for mk in MARCADORES_VITRINE:\n'
       '        t = corpos["%s_%s" % (mk, versao)].strip("\\n")\n'
       '        if "\\n" in t and mk not in TRECHOS.get("multilinha", ()):\n'
       '            viol.append("%s: tem de ser uma linha só" % mk)\n'
       '        if "{{" in t:\n'
       '            viol.append("%s: traz «{{»" % mk)\n'
       '        viol += conferir_bloco(t, V, mk, acervo=acervo) + _t.portao(t, conhecidos, rotulo=mk)\n'
       '        extras[mk] = t\n'
       + H4a)
H5a = ('    d = {"schema": "ESTATUTO_H0DN_V1", "versao": versao, "registro": nome_reg,\n'
       '         "gravado_por": "Central de Patentes/tools/custodia_g1/h0dn.py (E04), dos marcadores ESTATUTO_* do handoff da %s, conferidos" % versao,\n'
       '         "regra": "o texto de cada chave substitui SO o trecho listado em H0DN_TRECHOS (estatuto_tres_apoios.py) ou a linha do P2 (gerar_estado_atual.py)",\n'
       '         "textos": txt}\n')
H5n = ('    # (13/11/2026) v2: os textos da vitrine entram por id; as trocas e as superfícies saem RESOLVIDAS (cada `novo` já é o texto final);\n'
       '    # o caminho para as sete ressalvas é GERADO aqui, com a URL do TUNEL.json do espelho (nunca digitada)\n'
       '    try:\n'
       '        url_estado = {x["path"]: x for x in _json.loads((TB / "TUNEL.json").read_text(encoding="utf-8"))["arquivos"]}["ESTADO_ATUAL.md"]["url"]\n'
       '    except (OSError, ValueError, KeyError) as e:\n'
       '        raise Parar("o TUNEL.json do espelho não dá a URL do ESTADO_ATUAL.md (o caminho das sete ressalvas não se digita): %s" % e)\n'
       '    todos = dict(txt, **extras)\n'
       '    todos.update({"CAMINHO_EN_MD": caminho_ressalvas("en", url_estado), "CAMINHO_PT_MD": caminho_ressalvas("pt", url_estado)})\n'
       '    try:\n'
       '        trocas = [{"chaves": list(x["chaves"]), "velho": x["velho"], "novo": _resolver(x["novo"], todos, x["velho"]), "de": x["novo"]} for x in TRECHOS.get("trocas", ())]\n'
       '        sups = {nome: [{"velho": x["velho"], "novo": _resolver(x["novo"], todos, x["velho"]), "vezes": x.get("vezes", 1), "de": x["novo"]} for x in lst]\n'
       '                for nome, lst in (TRECHOS.get("superficies") or {}).items()}\n'
       '    except KeyError as e:\n'
       '        raise Parar("a tabela da vitrine (h0dn_trechos_estatuto.json) cita um texto que não existe: %s" % e)\n'
       '    ruins = ["troca de %s: quebra a linha" % x["chaves"] for x in trocas if "\\n" in x["novo"]]\n'
       '    for nome, lst in sups.items():   # cada texto que entra numa superfície passa, já resolvido, pela F67 (o portão já conferiu cada marcador; a cola é da tabela da G1)\n'
       '        for x in lst:\n'
       '            ruins += ["%s: %s: %s" % (nome, r_, t_[:100]) for r_, t_ in f67(x["novo"])]\n'
       '    if ruins:\n'
       '        raise Parar("as trocas da vitrine não passam", ruins[:12])\n'
       '    d = {"schema": "ESTATUTO_H0DN_V2", "versao": versao, "registro": nome_reg,\n'
       '         "gravado_por": "Central de Patentes/tools/custodia_g1/h0dn.py (E04), dos marcadores ESTATUTO_* e VITRINE_* do handoff da %s (com a vitrine ratificada por cima, se houver), conferidos" % versao,\n'
       '         "regra": ("o texto de cada chave substitui SO o trecho listado em H0DN_TRECHOS (estatuto_tres_apoios.py) ou a linha do P2 (gerar_estado_atual.py); "\n'
       '                   "`trocas` diz as chaves do estatuto em que cada trecho velho sai (uma vez em cada); `superficies`, o trecho que sai de cada superficie gerada"),\n'
       '         "textos": todos, "trocas": trocas, "superficies": sups}\n')
H6a = '    saidas["gerar_estado_atual_p2"] = util.patch_bytes(gea, [(velho_e, novo_e), _hook_secao()], MARCA_HOOK, ts=ts, rot="ESTADO_P2")["estado"]\n'
H6n = (H6a +
       '    # (13/11/2026) o gancho v2: as trocas de chave e as superfícies (estatuto_tres_apoios.py), a seção do teste e o título (gerar_estado_atual.py),\n'
       '    # o llms.txt do espelho (gerar_portas.py); cada um pela marca MARCA_HOOK_V2 (uma vez)\n'
       '    saidas["estatuto_tres_apoios_v2"] = _remendar_lf(est, _pares_est_v2(), MARCA_HOOK_V2, ts)["estado"]\n'
       '    saidas["gerar_estado_atual_v2"] = util.patch_bytes(gea, _pares_gea_v2(), MARCA_HOOK_V2, ts=ts, rot="ESTADO_V2")["estado"]\n'
       '    saidas["gerar_portas_v2"] = util.patch_bytes(TB / "tools" / "gerar_portas.py", _pares_gp_v2(), MARCA_HOOK_V2, ts=ts, rot="PORTAS_V2")["estado"]\n')
H7a = ('        return (d.get("versao") == versao and MARCA_HOOK in (TB / "tools" / "estatuto_tres_apoios.py").read_text(encoding="utf-8")\n'
       '                and MARCA_HOOK in (TB / "tools" / "gerar_estado_atual.py").read_text(encoding="utf-8"))\n')
H7n = ('        est_, gea_ = (TB / "tools" / "estatuto_tres_apoios.py").read_text(encoding="utf-8"), (TB / "tools" / "gerar_estado_atual.py").read_text(encoding="utf-8")\n'
       '        return (d.get("versao") == versao and MARCA_HOOK in est_ and MARCA_HOOK in gea_\n'
       '                and d.get("schema") == "ESTATUTO_H0DN_V2" and MARCA_HOOK_V2 in est_ and MARCA_HOOK_V2 in gea_   # (13/11/2026) o gancho v2\n'
       '                and MARCA_HOOK_V2 in (TB / "tools" / "gerar_portas.py").read_text(encoding="utf-8"))\n')
H8a = ('    outros = [a.name for a in arqs if a.name != "VITRINE_RATIFICADA_%s.json" % versao]\n')
H8n = ('    # (13/11/2026, tarde) arquivo de versão POSTERIOR à pedida não se aplica ao passado nem o trava (reauditar a v410 com o arquivo da v411 em\n'
       '    # disco); arquivo de versão ANTERIOR à pedida PARA: os marcadores do handoff novo mandam, e o arquivo antigo sai por ato dito\n'
       '    _num = lambda s_: int(re.search(r"v(\\d+)", s_).group(1))\n'
       '    arqs = [a for a in arqs if _num(a.name) <= _num(versao)]\n'
       '    if not arqs:\n'
       '        return None\n'
       + H8a)
H_FIM = r'''

# =================================================================== a vitrine, parte 2 (13/11/2026): o estatuto_h0dn.json v2 e as guardas
# AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 2; ordem e ratificação do operador de 13/11; de acordo e travas da gerência c1).
MARCA_HOOK_V2 = "estatuto_h0dn.json v2 (AO LADO 13/11/2026, claude-site-custodia)"
_RX_MODELO = re.compile(r"\{([A-Za-z0-9_]+)\}")


def _resolver(modelo, textos, velho):
    """O texto NOVO de uma troca: o modelo da tabela com {ID} trocado pelo texto do id e {velho} pelo trecho que sai. Id ausente: KeyError."""
    return _RX_MODELO.sub(lambda m: velho if m.group(1) == "velho" else textos[m.group(1)], modelo)


def _pares_est_v2():
    """O que entra no estatuto_tres_apoios.py do espelho (depois do gancho de 12/11): a exigência do JSON v2, as trocas de chave, a troca por
    superfície gerada e a leitura de um texto por id."""
    a1 = "    _exige(not falta, 'tools/estatuto_h0dn.json sem: ' + ', '.join(falta))\n"
    n1 = a1 + ("    # " + MARCA_HOOK_V2 + ": o JSON traz tambem as trocas de chave e as superficies\n"
               "    _exige(isinstance(d.get('trocas'), list) and isinstance(d.get('superficies'), dict),\n"
               "           'tools/estatuto_h0dn.json nao e v2 (sem trocas/superficies): rodar o E04 da custodia')\n")
    a2 = "                v[k2] = v[k2].replace(velho, novo)\n\n\ndef h0dn_secao_estado(nome, r):\n"
    n2 = ("                v[k2] = v[k2].replace(velho, novo)\n"
          "    # " + MARCA_HOOK_V2 + ": as trocas de chave (trechos sem encaixe proprio); cada uma diz as chaves em que entra, uma vez em cada\n"
          "    for t in d['trocas']:\n"
          "        _exige('\\n' not in t['novo'], 'H0DN aberto: a troca de %s quebra a linha' % t['chaves'])\n"
          "        for k in t['chaves']:\n"
          "            _exige(isinstance(v.get(k), str) and v[k].count(t['velho']) == 1, 'H0DN aberto: o trecho %r nao esta uma vez em %s' % (t['velho'][:50], k))\n"
          "            _exige(t['novo'].isascii() or not v[k].isascii(), 'H0DN aberto: a troca em %s perde o ASCII da chave' % k)\n"
          "            v[k] = v[k].replace(t['velho'], t['novo'])\n\n\n"
          "def h0dn_superficie(nome, texto, raiz=RAIZ):\n"
          "    \"\"\"Com o H0DN aberto, troca na superficie gerada `nome` cada trecho listado em tools/estatuto_h0dn.json (superficies[nome]), o numero\n"
          "    de vezes dito; trecho ausente, ou superficie sem lista, FALHA. Sem registro aberto, devolve o texto como veio.\"\"\"\n"
          "    d = ao_lado_h0dn(raiz)\n"
          "    if not d:\n"
          "        return texto\n"
          "    _exige(nome in d['superficies'], 'H0DN aberto: tools/estatuto_h0dn.json nao traz a superficie %s' % nome)\n"
          "    for t in d['superficies'][nome]:\n"
          "        n = texto.count(t['velho'])\n"
          "        _exige(n == t.get('vezes', 1), 'H0DN aberto: em %s o trecho %r aparece %d vez(es), esperado %d' % (nome, t['velho'][:50], n, t.get('vezes', 1)))\n"
          "        _exige(t['novo'].isascii() or not texto.isascii(), 'H0DN aberto: o texto que entra em %s tira o ASCII da superficie' % nome)\n"
          "        texto = texto.replace(t['velho'], t['novo'])\n"
          "    return texto\n\n\n"
          "def h0dn_texto(ident, raiz=RAIZ):\n"
          "    \"\"\"O texto `ident` de tools/estatuto_h0dn.json (None sem registro aberto); texto ausente FALHA.\"\"\"\n"
          "    d = ao_lado_h0dn(raiz)\n"
          "    if not d:\n"
          "        return None\n"
          "    _exige(isinstance(d['textos'].get(ident), str), 'H0DN aberto: tools/estatuto_h0dn.json sem o texto %s' % ident)\n"
          "    return d['textos'][ident]\n\n\n"
          "def h0dn_secao_estado(nome, r):\n")
    return [(a1, n1), (a2, n2)]


def _pares_gea_v2():
    """O que entra no gerar_estado_atual.py: a seção do teste antes da seção das ressalvas, e as trocas de superfície (o título)."""
    a1 = "    if _h0dn_nome:\n        L.extend(_h0dn_secao(_h0dn_nome, mundo_json[\"core\"][_h0dn_nome]))\n"
    n1 = ("    if _h0dn_nome:\n"
          "        # " + MARCA_HOOK_V2 + ": antes das ressalvas, a secao do teste (texto ratificado, de tools/estatuto_h0dn.json)\n"
          "        from estatuto_tres_apoios import h0dn_texto as _h0dn_texto\n"
          "        L.extend(_h0dn_texto(\"ESTADO_SECAO_DO_TESTE_EN\", Path(__file__).resolve().parent.parent).split(\"\\n\"))\n"
          "        L.append(\"\")\n"
          "        L.extend(_h0dn_secao(_h0dn_nome, mundo_json[\"core\"][_h0dn_nome]))\n")
    a2 = "    out = RAIZ / \"ESTADO_ATUAL.md\"\n"
    n2 = ("    # " + MARCA_HOOK_V2 + ": os trechos de superficie do ESTADO_ATUAL (o titulo da secao que abrigava o resultado)\n"
          "    from estatuto_tres_apoios import h0dn_superficie as _h0dn_sup\n"
          "    L = _h0dn_sup(\"ESTADO_ATUAL.md\", \"\\n\".join(L), Path(__file__).resolve().parent.parent).split(\"\\n\")\n" + a2)
    return [(a1, n1), (a2, n2)]


def _pares_gp_v2():
    """O que entra no gerar_portas.py: as trocas de superfície do llms.txt do espelho."""
    a = "    escreve(\"llms.txt\", \"\\n\".join(T))\n"
    n = ("    # " + MARCA_HOOK_V2 + ": os trechos de superficie do llms.txt do espelho\n"
         "    from estatuto_tres_apoios import h0dn_superficie as _h0dn_sup\n"
         "    escreve(\"llms.txt\", _h0dn_sup(\"llms.txt\", \"\\n\".join(T), REPO))\n")
    return [(a, n)]


# ------------------------------------------------------------------- as duas travas da gerência c1 (13/11/2026)
_RX_CABECA_PROSA = re.compile(r"(?:β|beta)(?:<sub>|_)TGL(?:</sub>)?\s+(?:proved\s+in\s+nature|provad[oa]\s+na\s+natureza)", re.I)
_RX_ELO = re.compile(r"one\s+link\s+that\s+was\s+pending|[úu]nico\s+elo\s+que\s+estava\s+pendente", re.I)
_RX_DUAS_LINHAS = (r"6(?:[.,]|\{,\})11", r"0(?:[.,]|\{,\})61", r"4(?:[.,]|\{,\})38", r"0(?:[.,]|\{,\})81")
_RX_CAMINHO = (r"seven\s+reservations|sete\s+ressalvas", r"ESTADO_ATUAL")
ROTULO_DO_CARTAO, TEXTO_DO_CARTAO = "pred.st.h0dn", "pred.s2"


def marcas_do_item(texto):
    """As marcas da F67 que faltam num ITEM lido como UM bloco ligado ao teste (o rótulo de um cartão com o seu texto, por exemplo). A F67 só
    dispara no bloco que nomeia o teste; um rótulo sozinho não nomeia, por isso o item é conferido com o nome do teste à frente."""
    um = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", texto))
    return sorted({m for r, _ in f67("H0DN \u00d7 BG1: " + um) for m in r.split(":", 1)[1].split(",")})


def _dicionarios_i18n(i18n):
    """[(língua, corpo)] dos dicionários do i18n.js («  en:{» … «  },»)."""
    return [(m.group(1), m.group(2)) for m in re.finditer(r"(?ms)^  ([a-z]{2}):\{\n(.*?)^  \},?[ \t]*$", i18n)]


def guarda_do_rotulo(html, i18n):
    """TRAVA 1: a cabeça em prosa («β_TGL proved in nature at 6σ») nunca aparece num item sem as cinco marcas. No index.html o item é a LINHA
    (um cartão é uma linha); no i18n.js é o valor de uma chave, e o rótulo do cartão só vale com o texto do cartão do MESMO dicionário; no
    HTML os dois têm de estar no mesmo cartão. Devolve a lista de violações."""
    out = []
    for n, ln in enumerate(html.split("\n"), 1):
        if _RX_CABECA_PROSA.search(ln):
            f = marcas_do_item(ln)
            if f:
                out.append("index.html, linha %d: a cabeça em prosa sem %s" % (n, ", ".join(f)))
        if ('data-i18n="%s"' % ROTULO_DO_CARTAO) in ln and ('data-i18n="%s"' % TEXTO_DO_CARTAO) not in ln:
            out.append("index.html, linha %d: o rótulo %s fora do cartão do %s" % (n, ROTULO_DO_CARTAO, TEXTO_DO_CARTAO))
    for ling, corpo in _dicionarios_i18n(i18n):
        chaves = dict(re.findall(r"'([a-z0-9_.]+)'\s*:\s*'((?:\\.|[^'\\])*)'", corpo))
        for k, val in chaves.items():
            if not _RX_CABECA_PROSA.search(val):
                continue
            f = marcas_do_item(val if k != ROTULO_DO_CARTAO else val + " " + chaves.get(TEXTO_DO_CARTAO, ""))
            if f:
                out.append("i18n.js [%s] %s: a cabeça em prosa sem %s" % (ling, k, ", ".join(f)))
    return out


def guarda_do_elo(superficies):
    """TRAVA 2: a frase do elo fechado («the one link that was pending … is closed …») só entra numa superfície que traz, nela mesma, um item
    com as duas linhas (o primário e as Cefeidas livres, com os números) e o caminho para as sete ressalvas. `superficies`: {nome: texto}."""
    out = []
    for nome, t in sorted(superficies.items()):
        if not _RX_ELO.search(t):
            continue
        n_f = sum(1 for r in _RX_DUAS_LINHAS if not re.search(r, t))
        if n_f:
            out.append("%s: traz a frase do elo sem as duas linhas (faltam %d dos quatro números)" % (nome, n_f))
        if not all(re.search(r, t, re.I) for r in _RX_CAMINHO):
            out.append("%s: traz a frase do elo sem o caminho para as sete ressalvas" % nome)
    return out


def superficies_de_texto(raiz, prefixo=""):
    """{nome: texto} das superfícies de texto de uma raiz (o espelho ou o disco do site): as páginas de frente, as portas e as seções."""
    raiz, out = _Path(raiz), {}
    nomes = ("README.md", "ESTADO_ATUAL.md", "ABSTRACT.md", "CITATION.cff", "PORTA.md", "read-brief.md", "read-brief.txt", "llms.txt", "llms-full.txt",
             "index.md", "index.html", "i18n.js", "estado.json", "estado.txt")
    for p in [raiz / n for n in nomes] + sorted((raiz / "secoes").glob("*.md")):
        if p.is_file():
            out[prefixo + (p.name if p.parent == raiz else "secoes/" + p.name)] = p.read_bytes().decode("utf-8", "replace")
    return out
'''
aplicar("h0dn.py", [(H1a, H1n), (H2a, H2n), (H3a, H3n), (H4a, H4n), (H5a, H5n), (H6a, H6n), (H7a, H7n), (H8a, H8n)], apendice=H_FIM)

# ============================================================ 3. nos.py
N1a = "            h.fontes_textos[i] = str(sp)\n    return h\n"
N1n = ("            h.fontes_textos[i] = str(sp)\n"
       "    # " + MARCA + "; condições da gerência c1): os textos da vitrine RATIFICADOS pelo operador\n"
       "    # (work\\custodia_G1\\decisoes\\VITRINE_RATIFICADA_vNNN.json) têm precedência sobre os marcadores do handoff, numa fonte só para o E04, o E08 e\n"
       "    # as conferências. Arquivo de versão anterior à pedida, ou fonte pinada que mudou, é problema (PARA; nunca se aplica nem se ignora calado).\n"
       "    from . import h0dn as _h0dn\n"
       "    try:\n"
       "        _rat = _h0dn.vitrine_ratificada(c.CEN, v)\n"
       "    except ValueError as e:\n"
       "        h.problemas.append(\"vitrine ratificada: %s\" % e)\n"
       "        _rat = None\n"
       "    if _rat:\n"
       "        _arq = str(c.CEN / \"work\" / \"custodia_G1\" / \"decisoes\" / (\"VITRINE_RATIFICADA_%s.json\" % v))\n"
       "        for k_, x_ in _rat[\"textos\"].items():\n"
       "            i = \"%s_%s\" % (k_, v)\n"
       "            h.corpos[i] = x_[\"texto\"]\n"
       "            h.marcadores[i] = \"<!-- INICIO_%s -->\\n%s\\n<!-- FIM_%s -->\" % (i, x_[\"texto\"], i)\n"
       "            h.fontes_textos[i] = _arq\n"
       "    return h\n")
aplicar("nos.py", [(N1a, N1n)])

# ============================================================ 4. textos.py
T1a = "            precisa |= set(h0dn.MARCADORES_ESTATUTO)   # AO LADO (12/11/2026, claude-site-custodia; de acordo da gerencia c1): os onze textos do estatuto (E04)\n"
T1n = T1a + "            precisa |= set(h0dn.MARCADORES_VITRINE)    # " + MARCA + "): os textos do estatuto_h0dn.json v2\n"
aplicar("textos.py", [(T1a, T1n)])

# ============================================================ 5. site.py e espelho.py: as duas guardas nas conferências
S1a = ("def _conf_e15(ctx):\n    ctx._cache_t.clear()\n    ctx._cache_j.clear()\n"
       "    return [\"número citado defasado: %s cita %s=%s, real %s\" % (x[\"superficie\"], x[\"arquivo\"], x[\"citado\"], x[\"real\"]) for x in auditar_numeros_citados(ctx, CITADAS_DO_E15)]\n")
S1n = ("def _conf_e15(ctx):\n    ctx._cache_t.clear()\n    ctx._cache_j.clear()\n"
       "    f = [\"número citado defasado: %s cita %s=%s, real %s\" % (x[\"superficie\"], x[\"arquivo\"], x[\"citado\"], x[\"real\"]) for x in auditar_numeros_citados(ctx, CITADAS_DO_E15)]\n"
       "    # " + MARCA + "; as duas travas da gerência c1): o rótulo do cartão nunca sem o texto do cartão; a frase do\n"
       "    # elo fechado só em superfície que traz as duas linhas e o caminho para as sete ressalvas\n"
       "    from . import h0dn as _h0dn\n"
       "    sup = _h0dn.superficies_de_texto(ctx.c.SITE, \"site/\")\n"
       "    f += _h0dn.guarda_do_rotulo(sup.get(\"site/index.html\", \"\"), sup.get(\"site/i18n.js\", \"\")) + _h0dn.guarda_do_elo(sup)\n"
       "    return f\n")
aplicar("site.py", [(S1a, S1n)])
E1a = "    f += _verificar_readme_pinado(ctx)   # [AO LADO, 03/11/2026] o pino do README: editado fora do gerador, pino ou PRIMORDIAL defasados PARAM a custódia\n    return f\n"
E1n = ("    f += _verificar_readme_pinado(ctx)   # [AO LADO, 03/11/2026] o pino do README: editado fora do gerador, pino ou PRIMORDIAL defasados PARAM a custódia\n"
       "    # " + MARCA + "; a trava 2 da gerência c1): a frase do elo fechado só em superfície do espelho que traz as\n"
       "    # duas linhas e o caminho para as sete ressalvas\n"
       "    f += h0dn.guarda_do_elo(h0dn.superficies_de_texto(ctx.c.TB))\n"
       "    return f\n")
aplicar("espelho.py", [(E1a, E1n)])
r = subprocess.run([sys.executable, "-W", "error", "-X", "utf8", "-c",
                    "import sys; sys.path.insert(0, r'C:\\IALD\\Central de Patentes\\tools'); from custodia_g1 import h0dn, nos, textos, site, espelho; "
                    "print('importa: MARCADORES_VITRINE', len(h0dn.MARCADORES_VITRINE), '| README', len(h0dn.MARCADORES_README), '| TODOS', len(h0dn.TODOS))"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
print((r.stdout + r.stderr).strip()[-600:])
print("feito:", feito)
sys.exit(r.returncode)
