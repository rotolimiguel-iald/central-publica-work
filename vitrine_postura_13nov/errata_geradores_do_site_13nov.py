# -*- coding: utf-8 -*-
"""Errata dos geradores do SITE (v3.0_bancada\\tools), 13/11/2026, claude-site-custodia; ordem e ratificação do operador de 13/11; de acordo e
travas da gerência c1. Com o H0DN aberto, cada gerador lê os textos ratificados de tools/estatuto_h0dn.json do espelho (v2), pelas funções
`h0dn_texto` e `h0dn_superficie` do estatuto_tres_apoios.py; sem registro aberto, cada um sai como antes.

  gerar_read_brief.py    a linha «> Nature:» do resumo para máquinas; o teto do resumo sobe de 900 para 1300 caracteres (o resultado entra com
  gerar_llms_site.py     as duas linhas e o caminho das sete ressalvas); as trocas de superfície (a mesma mudança nos DOIS, como manda o aviso);
  gerar_llms_full.py     a linha do elo no cabeçalho (lida por id, ANTES de o índice de deslocamentos ser medido);
  gerar_index_md.py      as trocas de superfície (o item 6 da cadeia, com o caminho das sete ressalvas);
  aplicar_selo.py        a região porta-texto do index.html;
  gerar_cartao_estado.py a leitura corrente passa a ser a do teste H0DN × BG1 (números do registro selado; texto ratificado); a Fase 9 V2 vai
                         para o histórico, com os mesmos números;
  secoes_fatias.json     o marcador de início do trecho do ESTADO_ATUAL (o título da seção mudou) e os dois «por quê» que o citavam.
E a tabela da G1 (h0dn_trechos_estatuto.json): sai a superfície site:llms-full.txt (o gerador lê por id).
Backup de bytes; fim de linha respeitado; trocas contadas; idempotente pela marca. Uso: python -X utf8 <este>"""
import hashlib, json, sys, time
from pathlib import Path

S = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools")
G = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
MARCA = "AO LADO (13/11/2026, claude-site-custodia; a vitrine ratificada"
TS = time.strftime("%Y%m%d_%H%M%S")


def aplicar(p, pares, marca=MARCA, encolhe=False):
    b = p.read_bytes()
    crlf = b.count(b"\r\n") == b.count(b"\n") and b"\r\n" in b
    assert crlf or b"\r\n" not in b, "%s com fim de linha misto - PARAR" % p.name
    s = b.decode("utf-8")
    if marca in s:
        print("%-26s já aplicado" % p.name)
        return
    nl = "\r\n" if crlf else "\n"
    for velho, novo in pares:
        velho, novo = velho.replace("\n", nl), novo.replace("\n", nl)
        assert s.count(velho) == 1, "%s: âncora %d vez(es): %r" % (p.name, s.count(velho), velho[:100])
        s = s.replace(velho, novo)
    assert marca in s, p.name
    n = s.encode("utf-8")
    if p.suffix == ".py":
        compile(s, str(p), "exec")
    else:
        json.loads(s)
    bak = p.with_name(p.name + ".bak_%s_vitrine" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_vit")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n and (encolhe or len(n) > len(b))
    tmp.replace(p)
    print("%-26s %d -> %d B | antes sha16 %s | depois sha16 %s" % (p.name, len(b), len(n), hashlib.sha256(b).hexdigest()[:16], hashlib.sha256(n).hexdigest()[:16]))


C = "# " + MARCA + "; de acordo e travas da gerência c1)"
# ------------------------------------------------------------------ o resumo para máquinas (cópia idêntica em rb e ls)
TL1a = "def bloco_tldr(esp, a3, tunel, porta, selo, est, limite=900):\n"
TL1n = ("# " + MARCA + "): o teto do resumo sobe de 900 para 1300 caracteres; com o H0DN aberto a linha «Nature» traz o\n"
        "# resultado com as duas linhas e o caminho das sete ressalvas (texto ratificado, lido de tools/estatuto_h0dn.json do espelho).\n"
        "def bloco_tldr(esp, a3, tunel, porta, selo, est, limite=1300):\n")
TL2a = "    else:\n        nat = '> Nature: sem leitura.'\n"
TL2n = (TL2a +
        "    _nat_h0dn = _h0dn_texto('VITRINE_TLDR_NATURE_EN', esp)   # (13/11/2026) com o H0DN aberto, a leitura corrente da natureza e' a do teste\n"
        "    if _nat_h0dn:\n"
        "        nat = '> Nature: ' + _nat_h0dn\n")
IMP = "from estatuto_tres_apoios import h0dn_texto as _h0dn_texto, h0dn_superficie as _h0dn_sup   # (13/11/2026) os textos ratificados da vitrine\n"

# gerar_read_brief.py
aplicar(S / "gerar_read_brief.py", [
    ("from estatuto_tres_apoios import ler as _ler_estatuto\nE = _ler_estatuto(ESP)\n", "from estatuto_tres_apoios import ler as _ler_estatuto\n" + IMP + "E = _ler_estatuto(ESP)\n"),
    (TL1a, TL1n), (TL2a, TL2n),
    ("texto = '\\n'.join(L)\n", "texto = '\\n'.join(L)\ntexto = _h0dn_sup('read-brief.md', texto, ESP)   # (13/11/2026) as trocas de superfície (tools/estatuto_h0dn.json do espelho)\n"),
])
# gerar_llms_site.py
aplicar(S / "gerar_llms_site.py", [
    ("from estatuto_tres_apoios import ler as _ler_estatuto\n_E = _ler_estatuto(ESP)\n", "from estatuto_tres_apoios import ler as _ler_estatuto\n" + IMP + "_E = _ler_estatuto(ESP)\n"),
    (TL1a, TL1n), (TL2a, TL2n),
    ("for proibido in ['apresente-se', 'apresente a TGL', 'protocolo de colapso', 'colapso da teoria']:\n",
     "txt = _h0dn_sup('site:llms.txt', txt, ESP)   " + C + ": as trocas de superfície\n"
     "for proibido in ['apresente-se', 'apresente a TGL', 'protocolo de colapso', 'colapso da teoria']:\n"),
])
# gerar_llms_full.py: a linha do elo, lida por id ANTES de o cabeçalho ser medido
aplicar(S / "gerar_llms_full.py", [
    ("from estatuto_tres_apoios import ler as _ler_estatuto  # noqa: E402\nE = _ler_estatuto(ESP)\n",
     "from estatuto_tres_apoios import ler as _ler_estatuto  # noqa: E402\n"
     "from estatuto_tres_apoios import h0dn_texto as _h0dn_texto  # noqa: E402\n"
     "E = _ler_estatuto(ESP)\n"
     + C + ": com o H0DN aberto, a linha do elo do cabeçalho é a ratificada (None sem registro aberto)\n"
     "_ELO_H0DN = _h0dn_texto('VITRINE_ELO_PT_ASCII', ESP)\n"),
    ("        '# - O elo pendente, dito: beta_TGL na natureza a 5 sigma.',\n",
     "        '# - ' + (_ELO_H0DN or 'O elo pendente, dito: beta_TGL na natureza a 5 sigma.'),\n"),
])
# gerar_index_md.py
aplicar(S / "gerar_index_md.py", [
    ("from estatuto_tres_apoios import ler as _ler_estatuto  # noqa: E402\nE = _ler_estatuto(ESP)\n",
     "from estatuto_tres_apoios import ler as _ler_estatuto  # noqa: E402\n"
     "from estatuto_tres_apoios import h0dn_superficie as _h0dn_sup  # noqa: E402\n"
     "E = _ler_estatuto(ESP)\n"),
    ("texto = '\\n'.join(L) + '\\n'\nb = texto.encode('utf-8')\n",
     "texto = '\\n'.join(L) + '\\n'\n"
     "texto = _h0dn_sup('site:index.md', texto, ESP)   " + C + ": as trocas de superfície\n"
     "b = texto.encode('utf-8')\n"),
])
# aplicar_selo.py: a região porta-texto
aplicar(S / "aplicar_selo.py", [
    ("PIN_RE = re.compile(r'v(\\d{3}) \\u00b7 ([0-9a-f]{16})')\n",
     "PIN_RE = re.compile(r'v(\\d{3}) \\u00b7 ([0-9a-f]{16})')\n"
     + C + ": a região porta-texto passa pelas trocas de superfície do espelho\n"
     "sys.path.insert(0, os.path.join(ESP, 'tools'))\n"
     "from estatuto_tres_apoios import h0dn_superficie as _h0dn_sup  # noqa: E402\n"),
    ("<!-- CLAUDE:FIM porta-texto -->\n'''\n    s2 = s\n",
     "<!-- CLAUDE:FIM porta-texto -->\n'''\n    porta_nova = _h0dn_sup('site:index.html#porta-texto', porta_nova, ESP)   # (13/11/2026)\n    s2 = s\n"),
])
# gerar_cartao_estado.py
CE1a = "    falha('o registro %s nao confere o degrau de %d sigma' % (reg[-1], lim))\n"
CE1n = (CE1a + "\n" + C + ": com o H0DN aberto, a leitura corrente da natureza e' a do teste\n"
        "# H0DN x BG1 (numeros do registro selado do core; texto ratificado, de tools/estatuto_h0dn.json do espelho); a Fase 9 V2 vai para o historico.\n"
        "from estatuto_tres_apoios import _h0dn_registro_aberto as _h0dn_ab, h0dn_texto as _h0dn_texto  # noqa: E402\n"
        "H0 = _h0dn_ab(core)\n")
CE2a = "js = json.dumps(cartao, ensure_ascii=False, indent=1) + '\\n'\n"
CE2n = ("if H0:   # (13/11/2026) a leitura corrente e' a do teste; a da Fase 9 V2 desce ao historico com os mesmos numeros\n"
        "    _r = core[H0]\n"
        "    _p, _c = _r['values']['primario'], _r['values']['cefeidas_livres']\n"
        "    if not (_r.get('opened_once') is True and _r.get('all_verified') is True and _p['z_null'] >= lim > abs(_p['z_tgl'])):\n"
        "        falha('o registro %s nao esta verificado ou o primario nao esta acima do degrau com a lei dentro: o texto muda (decisao do operador)' % H0)\n"
        "    _v2 = dict(cartao['leitura_corrente'])\n"
        "    _v2['estatuto'] = 'earlier reading (Phase 9 V2); superseded as current reading by H0DN x BG1'\n"
        "    cartao['historico']['fase9_v2'] = _v2\n"
        "    cartao['historico']['fase9_v1']['estatuto'] = 'history (Phase 9 V1)'\n"
        "    cartao['leitura_corrente'] = {\n"
        "        'teste': 'H0DN x BG1 (local/background Hubble ratio) / razao de Hubble local/fundo', 'registro': H0,\n"
        "        'aberto_uma_vez_utc': _r['values']['atos']['inicio_da_abertura_utc'][:19] + 'Z', 'modelo_de_erros': _p['modelo'],\n"
        "        'primario': {'z_null': round(_p['z_null'], 2), 'z_tgl': round(_p['z_tgl'], 2), 'ramo': _p['ramo']},\n"
        "        'cefeidas_livres_ao_lado': {'z_null': round(_c['z_null'], 2), 'z_tgl': round(_c['z_tgl'], 2), 'ramo': _c['ramo']},\n"
        "        'cabeca_do_teste': _r['cabeca_do_teste'], 'outcome': _r['outcome'],\n"
        "        'leitura': _h0dn_texto('VITRINE_TLDR_NATURE_EN', ESP)}\n"
        "    _LEITURA_TX = ['current reading: ' + _h0dn_texto('VITRINE_ESTADO_TXT_EN', ESP),\n"
        "                   'earlier reading (Unique Word Test, Phase 9 V2; not current): z_disc = %.2f (calibrated; one-sided p %.1e), below the %d-sigma step; '\n"
        "                   'z_delta = %.2f; ln B = %.2f (ln B is not a sigma); NOT_FALSIFIED_POWERED'\n"
        "                   % (lido['z_disc_calibrado'], lido['p_disc_unilateral'], lim, lido['z_delta_calibrado'], lido['lnB_lcdm']),\n"
        "                   'history (Phase 9 V1, readers as declared; not current): z_disc = %.2f, below the %d-sigma step' % (float(E['zdisc']), lim)]\n"
        "else:\n"
        "    _LEITURA_TX = [\n"
        "        'current reading (Unique Word Test, Phase 9 V2): z_disc = %.2f (calibrated; one-sided p %.1e), below the %d-sigma step, not reached (%.2f < %d);'\n"
        "        % (lido['z_disc_calibrado'], lido['p_disc_unilateral'], lim, lido['z_disc_calibrado'], lim),\n"
        "        '  z_delta = %.2f; ln B = %.2f (ln B is not a sigma); NOT_FALSIFIED_POWERED' % (lido['z_delta_calibrado'], lido['lnB_lcdm']),\n"
        "        'history (Phase 9 V1, readers as declared; not current): z_disc = %.2f, below the %d-sigma step' % (float(E['zdisc']), lim)]\n"
        + CE2a)
CE3a = ("    'current reading (Unique Word Test, Phase 9 V2): z_disc = %.2f (calibrated; one-sided p %.1e), below the %d-sigma step, not reached (%.2f < %d);'\n"
        "    % (lido['z_disc_calibrado'], lido['p_disc_unilateral'], lim, lido['z_disc_calibrado'], lim),\n"
        "    '  z_delta = %.2f; ln B = %.2f (ln B is not a sigma); NOT_FALSIFIED_POWERED' % (lido['z_delta_calibrado'], lido['lnB_lcdm']),\n"
        "    'history (Phase 9 V1, readers as declared; not current): z_disc = %.2f, below the %d-sigma step' % (float(E['zdisc']), lim),\n"
        "    'reproduce: echo 1 | python um.py',\n")
CE3n = ("    *_LEITURA_TX,\n"
        "    'reproduce: echo 1 | python um.py',\n")
aplicar(S / "gerar_cartao_estado.py", [(CE1a, CE1n), (CE2a, CE2n), (CE3a, CE3n)])

# ------------------------------------------------------------------ secoes_fatias.json (CRLF): o marcador e os dois «por quê»
rat = json.loads((Path(r"C:\IALD\Central de Patentes") / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").read_text(encoding="utf-8"))["textos"]
TIT = rat["VITRINE_ESTADO_TITULO"]["texto"]
assert '"' not in TIT and "\\" not in TIT
p = S / "secoes_fatias.json"
b = p.read_bytes()
s = b.decode("utf-8")
MARCA_SF = "13/11/2026, tarde: o título da seção mudou"
if MARCA_SF in s:
    print("%-26s já aplicado" % p.name)
else:
    pares = [
        ('    "inicio": "## What is NOT proved · o que NÃO está provado",', '    "inicio": "## ' + TIT + '",'),
        ('    "motivo": "O começo da lista canônica do que NÃO está provado: a leitura com a régua e o P2,',
         '    "motivo": "(' + MARCA_SF + '; o marcador de início é o título novo.) O começo da seção: a leitura com a régua e o P2,'),
        ('    "motivo": "A continuação da lista canônica do que NÃO está provado: H1/H2 na natureza,', '    "motivo": "A continuação da seção: H1/H2 na natureza,'),
    ]
    for velho, novo in pares:
        assert s.count(velho) == 1, "%s: âncora %d vez(es): %r" % (p.name, s.count(velho), velho[:80])
        s = s.replace(velho, novo)
    json.loads(s)
    n = s.encode("utf-8")
    bak = p.with_name(p.name + ".bak_%s_vitrine" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_vit")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    tmp.replace(p)
    print("%-26s %d -> %d B | depois sha16 %s" % (p.name, len(b), len(n), hashlib.sha256(n).hexdigest()[:16]))

# ------------------------------------------------------------------ a tabela da G1: a superfície do llms-full sai (o gerador lê por id)
pj = G / "h0dn_trechos_estatuto.json"
bj = pj.read_bytes()
dj = json.loads(bj.decode("utf-8"))
if "site:llms-full.txt" in dj["superficies"]:
    del dj["superficies"]["site:llms-full.txt"]
    dj["vitrine_lidos_por_id"] = {"VITRINE_ELO_PT_ASCII": "gerar_llms_full.py (o cabeçalho) e a superfície site:llms.txt", "VITRINE_TLDR_NATURE_EN": "gerar_read_brief.py e gerar_llms_site.py (a linha «> Nature:»); gerar_cartao_estado.py (estado.json)",
                                  "VITRINE_ESTADO_TXT_EN": "gerar_cartao_estado.py (estado.txt)", "ESTADO_SECAO_DO_TESTE_EN": "gerar_estado_atual.py (a seção do teste, antes das ressalvas)"}
    nj = (json.dumps(dj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    bak = pj.with_name(pj.name + ".bak_%s_vitrine_site" % TS)
    bak.write_bytes(bj)
    tmp = pj.with_name(pj.name + ".tmp_vs")
    tmp.write_bytes(nj)
    assert json.loads(tmp.read_bytes().decode("utf-8")) == dj
    tmp.replace(pj)
    print("%-26s %d -> %d B | depois sha16 %s" % (pj.name, len(bj), len(nj), hashlib.sha256(nj).hexdigest()[:16]))
else:
    print("%-26s já sem a superfície do llms-full" % pj.name)
