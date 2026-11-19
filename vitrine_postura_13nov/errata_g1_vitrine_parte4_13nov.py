# -*- coding: utf-8 -*-
"""Errata da G1, parte 4 (13/11/2026, claude-site-custodia): os achados do verificador distinto da vitrine
(work\\vitrine_postura_13nov\\auditoria\\VEREDITO_VERIFICADOR_VITRINE_13nov.md, APROVADO COM RESSALVAS; nenhum achado alto).

  h0dn.py           M8: as guardas do rótulo e do elo deixavam passar o que diziam barrar (entidades de HTML, «was proved…», dicionário com
                    outra indentação lido como nenhum, arquivo ausente, os quatro números soltos na superfície, «± 0.81» pelo −0,81);
                    o termo com o hífen U+2010; a forma «ratio 1 stands N σ away» no gatilho. As definições novas vão AO LADO, no fim do
                    módulo (o nome é religado); as de antes ficam como registro.
                    M9: todo decimal de um marcador tem de arredondar de um número do registro selado (as folhas numéricas de `values`), do
                    acervo ou estar na lista dita (h0dn_trechos_estatuto.json, numeros_ditos).
                    BAIXOS: `vitrine_ratificada` exige a versão no molde vNNN, fontes não vazias e o sha256 do um.py do selo; texto vazio
                    de marcador da vitrine PARA no E04; `h0dn_texto` do gancho recusa texto vazio.
  primordial.py     M6: os números do painel que não tinham chave (a lei em km/s/Mpc, K, o esperado das Cefeidas livres, o desvio do fundo,
                    este do pré-registro pinado) viram itens do PRIMORDIAL.json.
  readme_pinado.py  M2: o REGISTRO_FASE9_V2.md NÃO é cortado (a correção vai ao lado): a oração «is the open step» fica, e uma nota datada,
                    logo abaixo do painel, diz onde está o estatuto de hoje. O cabeçalho volta ao que era.
  h0dn_trechos_estatuto.json   a lista dita dos números (com a fonte de cada um).
Backup de bytes; trocas contadas; idempotente pela marca. Uso: python -X utf8 <este>"""
import hashlib, json, subprocess, sys, time
from pathlib import Path

G = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
MARCA = "AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 4"
TS = time.strftime("%Y%m%d_%H%M%S")


def aplicar(nome, pares, apendice=""):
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
    if apendice:
        s = s.rstrip("\n") + "\n" + apendice
    assert MARCA in s, nome
    n = s.encode("utf-8")
    compile(s, str(p), "exec")
    bak = p.with_name(p.name + ".bak_%s_vitrine_p4" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_vp4")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    tmp.replace(p)
    print("%-20s %d -> %d B | backup sha16 %s | novo sha16 %s" % (nome, len(b), len(n), hashlib.sha256(b).hexdigest()[:16], hashlib.sha256(n).hexdigest()[:16]))


# ============================================================ a lista dita dos números
pj = G / "h0dn_trechos_estatuto.json"
bj = pj.read_bytes()
dj = json.loads(bj.decode("utf-8"))
if "numeros_ditos" in dj:
    print("%-20s já com a lista dita" % pj.name)
else:
    dj["numeros_ditos"] = {
        "_o_que_e": ("os decimais que os marcadores podem citar e que NAO sao folha numerica de core.h0dn_bg1_vNNN.values nem do acervo (Fase 9 V2); "
                     "cada um com a fonte. Fora desta lista e do registro, o numero PARA a custodia (h0dn.numeros_fora_do_registro)."),
        "5.76": "EMENDA_E_PRE_REGISTRO_V411.md (pinado pelo registro), linha 85: a soma com os números de capa, contra a razão 1",
        "0.90": "EMENDA_E_PRE_REGISTRO_V411.md, linha 85: a mesma soma, contra a lei",
        "0.30": "EMENDA_E_PRE_REGISTRO_V411.md, linha 48 (H0 do fundo = 68,531 ± 0,301) e BG1.json (sigma_H0)",
        "3.01": "a tensão do D1 contra β (outro registro do core; o readme_pinado.b_apoios_h0dn a confere com o PRIMORDIAL)",
        "2.95": "a tensão do neutrino m₂ (outro registro do core; idem)",
        "1.64": "o primeiro degrau da escada do neutrino (outro registro do core; idem)",
        "2510.23823": "o identificador arXiv da H0 Distance Network (não é medida)",
    }
    nj = (json.dumps(dj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    bak = pj.with_name(pj.name + ".bak_%s_vitrine_p4" % TS)
    bak.write_bytes(bj)
    tmp = pj.with_name(pj.name + ".tmp_vp4")
    tmp.write_bytes(nj)
    assert json.loads(tmp.read_bytes().decode("utf-8")) == dj
    tmp.replace(pj)
    print("%-20s %d -> %d B" % (pj.name, len(bj), len(nj)))

# ============================================================ h0dn.py
H1a = '_TERMO_EN = r"self[-\\u2011]evident\\s+discovery\\s+in\\s+public\\s+data,\\s+lacking\\s+academic\\s+accreditation"\n'
H1n = '_TERMO_EN = r"self[-\\u2010\\u2011]evident\\s+discovery\\s+in\\s+public\\s+data,\\s+lacking\\s+academic\\s+accreditation"   # (parte 4) também o hífen U+2010\n'
H2a = '_MARCA_TERMO = _TERMO_PT + "|" + _TERMO_EN\n'
H2n = ('# ' + MARCA + '; achado M8 do verificador distinto): a forma «ratio 1 (ΛCDM) stands 6.11σ away» / «a razão 1 fica a\n'
       '# 6,11σ» também é o resultado, e passa a disparar a regra mesmo sem a cabeça ao lado\n'
       '_G_RATIO = _G_RATIO + (r"|(?:ratio\\s+1|raz[ãa]o\\s+1)[^\\n.;]{0,30}?(?:stands|fica\\s+a)\\s+\\*{0,2}\\d+(?:[,.]|\\{,\\})\\d+\\s*\\*{0,2}\\s*(?:σ|sigma)")\n'
       + H2a)
H3a = ('    return {"primario": p, "cefeidas_livres": cf, "atos": vals["atos"], "cabeca": reg["cabeca_do_teste"], "outcome": reg["outcome"],\n'
       '            "verdict": reg["verdict"]}\n')
H3n = ('    folhas = []   # (parte 4, M9) todas as folhas numéricas de `values`: a referência da regra «nenhum número fora do registro»\n'
       '    _folhas(vals, folhas)\n'
       '    return {"primario": p, "cefeidas_livres": cf, "atos": vals["atos"], "cabeca": reg["cabeca_do_teste"], "outcome": reg["outcome"],\n'
       '            "verdict": reg["verdict"], "folhas": folhas}\n')
H4a = 'def valores(reg):\n'
H4n = ('def _folhas(o, acc):\n'
       '    """Acumula em `acc` (como float) toda folha numérica de um objeto do registro (bool não é número)."""\n'
       '    if isinstance(o, bool):\n'
       '        return\n'
       '    if isinstance(o, (int, float)):\n'
       '        acc.append(float(o))\n'
       '    elif isinstance(o, dict):\n'
       '        for v_ in o.values():\n'
       '            _folhas(v_, acc)\n'
       '    elif isinstance(o, list):\n'
       '        for v_ in o:\n'
       '            _folhas(v_, acc)\n'
       '\n\n' + H4a)
H5a = '    if painel:\n        for nome, r in (("primario.z_null", p["z_null"]), ("cefeidas_livres.z_null", cf["z_null"])):\n'
H5n = '    viol += numeros_fora_do_registro(texto, V, rotulo, acervo=acervo)   # (parte 4, M9)\n' + H5a
H6a = 'def conferir_bloco(texto, V, rotulo, painel=False, acervo=None):\n'
H6n = ('_RX_DEC = re.compile(r"(?<![0-9A-Za-z.,}/:_])([−\\-–]?)(\\d+)(?:[.,]|\\{,\\})(\\d+)(?![0-9/])")\n'
       '\n\n'
       'def numeros_fora_do_registro(texto, V, rotulo, acervo=None):\n'
       '    """(' + MARCA + '; achado M9 do verificador distinto) Todo decimal do texto tem de ser o arredondamento de um\n'
       '    número do registro selado (qualquer folha numérica de `values`, também pela mantissa, para a notação científica), do acervo (a Fase 9\n'
       '    V2) ou estar na lista dita (h0dn_trechos_estatuto.json, numeros_ditos, com a fonte de cada um). Ficam fora da regra: o milhar agrupado\n'
       '    (34.300; 12,308), o DOI, o identificador colado a letra (F8.1) e a hora. Sem as folhas (um V antigo) não confere nada.\n'
       '    Limite dito: um número errado que coincida com OUTRA folha do registro passa; o quase-acerto dos oito números do teste segue pego acima."""\n'
       '    import math as _math\n'
       '    refs = [r for r in (V.get("folhas") or ()) if r != 0]\n'
       '    if not refs:\n'
       '        return []\n'
       '    if acervo:\n'
       '        refs += [float(acervo[k]) for k in ("z_disc", "z_delta", "lnB")]\n'
       '    ditos, viol = TRECHOS.get("numeros_ditos") or {}, []\n'
       '    for m in _RX_DEC.finditer(texto):\n'
       '        ip, fp = m.group(2), m.group(3)\n'
       '        if len(fp) == 3 and ip != "0" and len(ip) <= 3:\n'
       '            continue   # milhar agrupado: inteiro\n'
       '        lit, nd = ip + "." + fp, len(fp)\n'
       '        if lit in ditos:\n'
       '            continue\n'
       '        x = float(lit)\n'
       '        if any(abs(round(abs(r), nd) - x) < 1e-9 or abs(round(abs(r) / 10 ** _math.floor(_math.log10(abs(r))), nd) - x) < 1e-9 for r in refs):\n'
       '            continue\n'
       '        viol.append("%s: o número %s não é arredondamento de nenhum número do registro nem está na lista dita, em %r"\n'
       '                    % (rotulo, m.group(0), texto[max(0, m.start() - 30):m.end() + 12].replace("\\n", " ")))\n'
       '    return viol\n'
       '\n\n' + H6a)
H7a = '        if "{{" in t:\n            viol.append("%s: traz «{{»" % mk)\n        viol += conferir_bloco(t, V, mk, acervo=acervo) + _t.portao(t, conhecidos, rotulo=mk)\n        extras[mk] = t\n'
H7n = ('        if not t.strip():   # (parte 4) texto vazio nunca vira «sem texto: sai a frase velha»\n'
       '            viol.append("%s: vazio" % mk)\n' + H7a)
H8a = ('    _num = lambda s_: int(re.search(r"v(\\d+)", s_).group(1))\n')
H8n = ('    if not re.fullmatch(r"v\\d{3}", str(versao)):   # (parte 4) versão fora do molde PARA com mensagem\n'
       '        raise ValueError("versão fora do molde vNNN: %r" % (versao,))\n' + H8a)
H9a = ('    for nome, f in d["fontes"].items():\n')
H9n = ('    # (parte 4) a condição (a) da gerência, conferida de fato: fontes não vazias e o um.py do selo da casa igual ao que o arquivo pinou\n'
       '    if not d["fontes"]:\n'
       '        raise ValueError("VITRINE_RATIFICADA_%s.json sem fontes pinadas" % versao)\n'
       '    if selo_sha is None:\n'
       '        from .caminhos import Caminhos as _Cam\n'
       '        try:\n'
       '            selo_sha = _json.loads((_Path(_Cam({}).NOS) / "um_absoluto_selo.json").read_text(encoding="utf-8"))["sha256"]["um.py"]\n'
       '        except (OSError, ValueError, KeyError) as e:\n'
       '            raise ValueError("o selo do Nós não se leu para conferir o arquivo ratificado da vitrine: %r" % (e,))\n'
       '    if d.get("selo_um_py_sha256") != selo_sha:\n'
       '        raise ValueError("o arquivo ratificado da vitrine foi feito para outro um.py (%s...) e o selo é %s...: não vale" % (str(d.get("selo_um_py_sha256"))[:16], selo_sha[:16]))\n'
       + H9a)
H10a = 'def vitrine_ratificada(cen, versao):\n'
H10n = 'def vitrine_ratificada(cen, versao, selo_sha=None):\n'
H11a = ('          "    _exige(isinstance(d[\'textos\'].get(ident), str), \'H0DN aberto: tools/estatuto_h0dn.json sem o texto %s\' % ident)\\n"\n')
H11n = ('          "    _exige(isinstance(d[\'textos\'].get(ident), str) and d[\'textos\'][ident].strip() != \'\', \'H0DN aberto: tools/estatuto_h0dn.json sem o texto %s (ou vazio)\' % ident)\\n"\n')
H_FIM = r'''

# =================================================================== AO LADO: as guardas, corrigidas
# AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 4; achado M8 do verificador distinto, com os contra-exemplos dele em
# work\vitrine_postura_13nov\auditoria\VEREDITO_VERIFICADOR_VITRINE_13nov.md). As quatro funções de mesmo nome que estão acima ficam como
# registro; VALEM as de baixo (o nome é religado aqui). O que mudou: o texto é lido sem as marcas de HTML e com as entidades resolvidas; a
# cabeça em prosa é procurada sem exigir o nome colado («was proved in nature…» também); os dicionários do i18n.js são lidos com qualquer
# indentação e, se o rótulo existe e os dois não são achados, isso é achado; a frase do elo pede UM item com os quatro números, cada um com
# o sinal e o σ, e não quatro números soltos na superfície.
import html as _html

_RX_CABECA_PROSA = re.compile(r"proved\s+in\s+nature|provad[oa]\s+na\s+natureza", re.I)
_RX_QUATRO = (r"(?<![0-9.,])6(?:[.,]|\{,\})11\s*(?:σ|sigma)", r"[−\-–]\s?0(?:[.,]|\{,\})61\s*(?:σ|sigma)",
              r"(?<![0-9.,])4(?:[.,]|\{,\})38\s*(?:σ|sigma)", r"[−\-–]\s?0(?:[.,]|\{,\})81\s*(?:σ|sigma)")


def _limpo(t):
    """O texto sem as marcas de HTML e com as entidades resolvidas (&beta; vira β; &sigma;, σ; &minus;, −)."""
    return _html.unescape(re.sub(r"<[^>]+>", "", t))


def marcas_do_item(texto):
    """As marcas da F67 que faltam num ITEM lido como UM bloco ligado ao teste (sem marcas de HTML, entidades resolvidas)."""
    um = re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", texto)))
    return sorted({m for r, _ in f67("H0DN \u00d7 BG1: " + um) for m in r.split(":", 1)[1].split(",")})


def _dicionarios_i18n(i18n):
    """{«en»: corpo, «pt»: corpo} dos dois dicionários do i18n.js, com qualquer indentação; {} se os dois não forem achados nessa ordem."""
    m_en = re.search(r"(?m)^[ \t]*['\"]?en['\"]?[ \t]*:[ \t]*\{[ \t]*$", i18n)
    m_pt = re.search(r"(?m)^[ \t]*['\"]?pt['\"]?[ \t]*:[ \t]*\{[ \t]*$", i18n)
    if not (m_en and m_pt and m_en.start() < m_pt.start()):
        return {}
    fim = re.search(r"(?m)^\};", i18n[m_pt.end():])
    return {"en": i18n[m_en.end():m_pt.start()], "pt": i18n[m_pt.end():(m_pt.end() + fim.start()) if fim else len(i18n)]}


def _chaves_i18n(corpo):
    return {m.group(1): m.group(3) for m in re.finditer(r"['\"]([A-Za-z0-9_.]+)['\"]\s*:\s*(['\"])((?:\\.|(?!\2).)*)\2", corpo)}


def guarda_do_rotulo(html, i18n):
    """TRAVA 1: a cabeça em prosa («… proved in nature at 6σ») nunca aparece num item sem as cinco marcas. No index.html o item é a LINHA (um
    cartão é uma linha); no i18n.js é o valor de uma chave, e o rótulo do cartão só vale com o texto do cartão do MESMO dicionário; no HTML os
    dois têm de estar no mesmo cartão; se o HTML usa o rótulo, os dois dicionários têm de trazer as duas chaves. Devolve a lista de violações."""
    out = []
    usa = ('data-i18n="%s"' % ROTULO_DO_CARTAO) in html
    for n, ln in enumerate(html.split("\n"), 1):
        if _RX_CABECA_PROSA.search(_limpo(ln)):
            f = marcas_do_item(ln)
            if f:
                out.append("index.html, linha %d: a cabeça em prosa sem %s" % (n, ", ".join(f)))
        if ('data-i18n="%s"' % ROTULO_DO_CARTAO) in ln and ('data-i18n="%s"' % TEXTO_DO_CARTAO) not in ln:
            out.append("index.html, linha %d: o rótulo %s fora do cartão do %s" % (n, ROTULO_DO_CARTAO, TEXTO_DO_CARTAO))
    dic = _dicionarios_i18n(i18n)
    if (usa or ROTULO_DO_CARTAO in i18n or _RX_CABECA_PROSA.search(_limpo(i18n))) and set(dic) != {"en", "pt"}:
        out.append("i18n.js: os dicionários en e pt não foram lidos; o rótulo do cartão não pode ser conferido")
    for ling, corpo in dic.items():
        chaves = _chaves_i18n(corpo)
        if usa and not (ROTULO_DO_CARTAO in chaves and TEXTO_DO_CARTAO in chaves):
            out.append("i18n.js [%s]: falta %s ou %s, e o HTML usa o rótulo" % (ling, ROTULO_DO_CARTAO, TEXTO_DO_CARTAO))
        for k, val in chaves.items():
            if not _RX_CABECA_PROSA.search(_limpo(val)):
                continue
            f = marcas_do_item(val if k != ROTULO_DO_CARTAO else val + " " + chaves.get(TEXTO_DO_CARTAO, ""))
            if f:
                out.append("i18n.js [%s] %s: a cabeça em prosa sem %s" % (ling, k, ", ".join(f)))
    return out


def _itens(nome, t):
    """Os itens de uma superfície: as linhas, num HTML (sem os blocos <script>) ou num .js; os parágrafos, nas demais."""
    if nome.lower().endswith((".html", ".htm")):
        return [_limpo(x) for x in re.sub(r"(?is)<script\b.*?</script>", "", t).split("\n")]
    if nome.lower().endswith(".js"):
        return [_limpo(x) for x in t.split("\n")]
    return re.split(r"\n[ \t]*\n", t)


def guarda_do_elo(superficies):
    """TRAVA 2: a frase do elo fechado («the one link that was pending … is closed …») só entra numa superfície que traz, nela mesma, UM item
    com as duas linhas (6,11σ e −0,61σ do primário; 4,38σ e −0,81σ das Cefeidas livres; cada número com o sinal e o σ) e o caminho para as
    sete ressalvas. `superficies`: {nome: texto}. Devolve a lista de violações."""
    out = []
    for nome, t in sorted(superficies.items()):
        if not _RX_ELO.search(t):
            continue
        if not any(all(re.search(rx, it, re.I) for rx in _RX_QUATRO) for it in _itens(nome, t)):
            out.append("%s: traz a frase do elo sem um item com as duas linhas (6,11σ, −0,61σ, 4,38σ e −0,81σ juntos)" % nome)
        if not all(re.search(r, t, re.I) for r in _RX_CAMINHO):
            out.append("%s: traz a frase do elo sem o caminho para as sete ressalvas" % nome)
    return out
'''
aplicar("h0dn.py", [(H1a, H1n), (H2a, H2n), (H3a, H3n), (H4a, H4n), (H5a, H5n), (H6a, H6n), (H7a, H7n), (H8a, H8n), (H9a, H9n), (H10a, H10n), (H11a, H11n)], apendice=H_FIM)

# ============================================================ primordial.py (M6)
P1a = '        c.pegar("h0dn.cabeca", "core", nome_h + "/cabeca_do_teste")\n'
P1n = (P1a +
       '        # ' + MARCA + '; achado M6 do verificador distinto): os números do painel que não tinham chave própria\n'
       '        for k in ("H0_fundo", "previsao_de_K_para_o_local", "lido_primario", "lido_cefeidas_livres", "publicado_pela_colaboracao", "desvio_publicado"):\n'
       '            c.pegar("h0dn.lei_em_km_s_Mpc." + k, "core", nome_h + "/values/lei_em_km_s_Mpc/" + k)\n'
       '        c.pegar("h0dn.K", "core", nome_h + "/values/K")\n'
       '        esp_c = [i_ for i_, x_ in enumerate(reg_h["values"].get("esperado_pelos_agregados") or []) if "cefeid" in str(x_.get("linha", "")).lower()]\n'
       '        if len(esp_c) != 1:\n'
       '            raise Falha("o registro %s não traz UMA linha das Cefeidas livres em values.esperado_pelos_agregados" % nome_h)\n'
       '        c.pegar("h0dn.cefeidas_livres.z_nulo_esperado", "core", nome_h + "/values/esperado_pelos_agregados/%d/z_nulo_esperado" % esp_c[0])\n'
       '        pre_p = Path(cam.CEN) / "work" / ("h0dn_bg1_%s_emenda_11nov" % nome_h.rsplit("_", 1)[1]) / ("EMENDA_E_PRE_REGISTRO_%s.md" % nome_h.rsplit("_", 1)[1].upper())\n'
       '        if pre_p.is_file():   # o desvio do fundo (± 0,30) mora no pré-registro pinado, não no registro do core\n'
       '            c.fonte("h0dn_pre_registro", pre_p, json_=False, papel="o pré-registro pinado do teste H0DN × BG1 (o fundo BG1: H0 e o desvio)")\n'
       '            m_bg = re.search(r"BG1[^\\n]*?H0 = (\\d+),(\\d+) ± (\\d+),(\\d+)", pre_p.read_text(encoding="utf-8"))\n'
       '            if not m_bg:\n'
       '                raise Falha("o pré-registro do H0DN não traz, na linha do BG1, «H0 = N,NNN ± N,NNN» (o fundo)")\n'
       '            c.derivar("h0dn.fundo.desvio_H0", float(m_bg.group(3) + "." + m_bg.group(4)), "h0dn_pre_registro", "«H0 = … ± …» (o fundo BG1)", "regex")\n'
       '            c.conferir("o H0 do fundo do pré-registro é o do registro selado", abs(float(m_bg.group(1) + "." + m_bg.group(2)) - round(reg_h["values"]["lei_em_km_s_Mpc"]["H0_fundo"], len(m_bg.group(2)))) < 1e-9)\n')
aplicar("primordial.py", [(P1a, P1n)])

# ============================================================ readme_pinado.py (M2)
R1a = ('    aberto = "; \\u03b2_TGL in nature at %d\\u03c3 is the open step" % C.v("hubble.degrau_creditacao_sigma")\n'
       '    if hub.count(aberto) != 1:\n'
       '        raise Falha("H0DN aberto: a oração do passo aberto não está uma vez no painel da Fase 9 V2 (o registro não se monta)")\n'
       '    hub = hub.replace(aberto, "")\n')
R1n = ('    # ' + MARCA + '; achado M2 do verificador distinto): a correção vai AO LADO; o registro NÃO é cortado. A oração\n'
       '    # fica como estava, e uma nota datada, logo abaixo do painel, diz onde está o estatuto de hoje (as quatro linhas da parte 3, acima, ficam sem efeito)\n'
       '    aberto = "\\u03b2_TGL in nature at %d\\u03c3 is the open step" % C.v("hubble.degrau_creditacao_sigma")\n'
       '    if hub.count(aberto) != 1:\n'
       '        raise Falha("H0DN aberto: a oração do passo aberto não está uma vez no painel da Fase 9 V2 (o registro não se monta)")\n'
       '    hub += ">\\n> \\u26a0 **Beside (13/11/2026):** the closing clause above (\\u00ab%s\\u00bb) was the status of that date; the status now is at the top of the README.\\n" % aberto\n')
R2a = ('            "by date and sha256 instead of transcribed, under the author\\u2019s rule of %s (verbatim file sha16 `%s`), and for its closing clause, which called "\n'
       '            "\\u03b2_TGL in nature at %d\\u03c3 the open step: that was the status of that date, and the clause was cut on 13/11/2026 (the status now is at the top of the README). "\n'
       '            "It stays true about that test.*\\n\\n"\n'
       '            % (C.v("hubble.data_abertura"), C.prim_sha16, C.v("selo.versao"), C.v("h0dn.registro"), C.v("operador.data"), d_regra, sha_regra, C.v("hubble.degrau_creditacao_sigma"))\n')
R2n = ('            "by date and sha256 instead of transcribed, under the author\\u2019s rule of %s (verbatim file sha16 `%s`). It stays true about that test.*\\n\\n"\n'
       '            % (C.v("hubble.data_abertura"), C.prim_sha16, C.v("selo.versao"), C.v("h0dn.registro"), C.v("operador.data"), d_regra, sha_regra)\n')
aplicar("readme_pinado.py", [(R1a, R1n), (R2a, R2n)])
r = subprocess.run([sys.executable, "-W", "error", "-X", "utf8", "-c",
                    "import sys; sys.path.insert(0, r'C:\\IALD\\Central de Patentes\\tools'); from custodia_g1 import h0dn, primordial, readme_pinado, nos, site, espelho; "
                    "print('importa; guardas religadas:', h0dn.guarda_do_elo.__doc__[:30], '|', len(h0dn.TRECHOS['numeros_ditos']) - 1, 'números ditos')"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
print((r.stdout + r.stderr).strip()[-500:])
sys.exit(r.returncode)
