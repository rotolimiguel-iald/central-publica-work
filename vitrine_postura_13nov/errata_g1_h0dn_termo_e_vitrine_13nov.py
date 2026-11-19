# -*- coding: utf-8 -*-
"""Errata da G1, parte 1 (13/11/2026, claude-site-custodia; ordem e ratificação do operador de 13/11, sha16 334a33537f6fc30e e
648c74720e526d7f; o termo, sha16 9e637085557d08a8; de acordo da gerência c1): `tools/custodia_g1/h0dn.py`.

  1. A F67 aprende a forma nova do resultado e o termo, SEM tocar a string da cadeia (que fica em `_GATILHO_CADEIA` / `_LIGADO_CADEIA`,
     para a paridade): o gatilho passa a casar também «N σ from/da razão 1» e a frase exata do termo; o «ligado» passa a casar «ratio 1» /
     «razão 1» e o termo; a marca da creditação passa a ser satisfeita também pela frase exata do termo (PT, com ou sem acento; EN na forma
     (a) que o operador fixou: «…lacking academic accreditation»).
  2. `vitrine_ratificada(cen, versao)` e `com_a_vitrine(corpos, rat, versao)`: os textos ratificados da vitrine
     (work\\custodia_G1\\decisoes\\VITRINE_RATIFICADA_vNNN.json) com precedência sobre os marcadores do handoff. Condições da c1: vale só com
     o selo na versão do arquivo; arquivo de OUTRA versão presente PARA; fonte pinada com sha256 diferente PARA.
Backup de bytes; temporário; conferência; idempotente pela marca. LF preservado. Uso: python -X utf8 <este>"""
import hashlib, os, subprocess, sys, time
from pathlib import Path

ALVO = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\h0dn.py")
MARCA = "AO LADO (13/11/2026, claude-site-custodia; a vitrine ratificada"
b = ALVO.read_bytes()
assert b"\r\n" not in b, "h0dn.py tinha LF; achei CRLF - PARAR"
t = b.decode("utf-8")
if MARCA in t:
    print("já aplicada")
    sys.exit(0)

A1 = '_LIGADO = r"H0DN|BG1|raz[ãa]o\\s+de\\s+Hubble|Hubble\\s+ratio|prim[áa]rio|primary|5\\s*(?:σ|sigma)|SIGMA"\n'
N1 = A1 + (
    '# ' + MARCA + ', ordem do operador de 13/11, sha16 334a33537f6fc30e e 648c74720e526d7f; de acordo da\n'
    '# gerência c1): a F67 aprende a forma nova do resultado («N σ da razão 1») e o TERMO que o operador fixou (sha16 9e637085557d08a8).\n'
    '# As duas strings da cadeia da v411 ficam guardadas, intactas, para a paridade; o gatilho e o «ligado» da G1 são elas MAIS os\n'
    '# acréscimos abaixo (a cadeia os aprende na v412). O EN do termo é a forma (a) ratificada: «…lacking academic accreditation».\n'
    '_GATILHO_CADEIA, _LIGADO_CADEIA = _GATILHO, _LIGADO\n'
    '_TERMO_PT = r"descoberta\\s+autoevidente\\s+em\\s+dados\\s+p[úu]blicos,\\s+carente\\s+de\\s+credita(?:ç|c)(?:ã|a)o\\s+acad[êe]mica"\n'
    '_TERMO_EN = r"self[-\\u2011]evident\\s+discovery\\s+in\\s+public\\s+data,\\s+lacking\\s+academic\\s+accreditation"\n'
    '_G_RATIO = (r"\\d+(?:[,.]|\\{,\\})\\d+\\s*(?:σ|sigma|\\\\sigma\\$?)\\*{0,2}\\s+(?:from|against|da|do|de|contra)\\s+(?:the\\s+|a\\s+)?"\n'
    '            r"(?:ratio\\s+1|raz[ãa]o\\s+1)")\n'
    '_MARCA_TERMO = _TERMO_PT + "|" + _TERMO_EN\n'
    '_GATILHO = _GATILHO_CADEIA + "|" + _G_RATIO + "|" + _MARCA_TERMO\n'
    '_LIGADO = _LIGADO_CADEIA + r"|ratio\\s+1|raz[ãa]o\\s+1|" + _MARCA_TERMO\n')
A2 = ('            if not re.search(r"validade,?\\s+n[ãa]o\\s+credita(?:ç|c)(?:ã|a)o|validity,?\\s+not\\s+creditation|VALIDITY_NOT_CREDITATION", seg, re.I):\n')
N2 = ('            if not re.search(r"validade,?\\s+n[ãa]o\\s+credita(?:ç|c)(?:ã|a)o|validity,?\\s+not\\s+creditation|VALIDITY_NOT_CREDITATION", seg, re.I) \\\n'
      '                    and not re.search(_MARCA_TERMO, seg, re.I):   # (13/11) a frase exata do termo satisfaz a marca da creditação\n')
FIM = (
    '\n\n# =================================================================== a vitrine ratificada (13/11/2026)\n'
    '# ' + MARCA + '): os textos que o operador ratificou para a vitrine (e os derivados deles, com a\n'
    '# tabela de origem) moram em work\\custodia_G1\\decisoes\\VITRINE_RATIFICADA_vNNN.json e têm precedência sobre os marcadores README_* e\n'
    '# ESTATUTO_* do handoff. Condições da gerência c1: vale só com o selo na versão do arquivo; arquivo de OUTRA versão presente PARA\n'
    '# (nunca se aplica em silêncio); fonte pinada com sha256 diferente PARA. Sem arquivo nenhum, tudo sai como antes.\n'
    'def vitrine_ratificada(cen, versao):\n'
    '    """O dicionário do arquivo ratificado da versão, ou None se não houver arquivo. ValueError (PARAR) se houver arquivo de outra\n'
    '    versão, se o arquivo não for desta versão ou se uma fonte pinada tiver mudado."""\n'
    '    import hashlib as _hl\n'
    '    pasta = _Path(cen) / "work" / "custodia_G1" / "decisoes"\n'
    '    arqs = sorted(pasta.glob("VITRINE_RATIFICADA_v*.json"))\n'
    '    if not arqs:\n'
    '        return None\n'
    '    outros = [a.name for a in arqs if a.name != "VITRINE_RATIFICADA_%s.json" % versao]\n'
    '    if outros:\n'
    '        raise ValueError("há texto ratificado da vitrine de outra versão (%s) e o selo é %s: os marcadores do handoff novo mandam; retire o arquivo por ato dito" % (", ".join(outros), versao))\n'
    '    d = _json.loads(arqs[0].read_text(encoding="utf-8"))\n'
    '    if d.get("versao") != versao or not isinstance(d.get("textos"), dict) or not isinstance(d.get("fontes"), dict):\n'
    '        raise ValueError("VITRINE_RATIFICADA_%s.json não é desta versão ou não traz textos/fontes" % versao)\n'
    '    for nome, f in d["fontes"].items():\n'
    '        p = _Path(f["arquivo"])\n'
    '        if not p.is_file() or _hl.sha256(p.read_bytes()).hexdigest() != f["sha256"]:\n'
    '            raise ValueError("a fonte pinada «%s» do texto ratificado da vitrine sumiu ou mudou (%s)" % (nome, p))\n'
    '    return d\n'
    '\n\n'
    'def com_a_vitrine(corpos, rat, versao):\n'
    '    """Os corpos dos marcadores do handoff com os textos ratificados por cima (chave «NOME_vNNN»). `rat` None devolve `corpos` intacto."""\n'
    '    if not rat:\n'
    '        return corpos\n'
    '    novo = dict(corpos)\n'
    '    for k, v in rat["textos"].items():\n'
    '        novo["%s_%s" % (k, versao)] = v["texto"]\n'
    '    return novo\n')
assert t.count(A1) == 1 and t.count(A2) == 1, (t.count(A1), t.count(A2))
n = (t.replace(A1, N1, 1).replace(A2, N2, 1).rstrip("\n") + FIM).encode("utf-8")
bak = ALVO.with_name(ALVO.name + ".bak_%s_vitrine_termo" % time.strftime("%Y%m%d_%H%M%S"))
bak.write_bytes(b); assert bak.read_bytes() == b
tmp = ALVO.with_name(ALVO.name + ".tmp_vt"); tmp.write_bytes(n); assert tmp.read_bytes() == n
os.replace(tmp, ALVO); assert ALVO.read_bytes() == n and len(n) > len(b)
r = subprocess.run([sys.executable, "-W", "error", "-X", "utf8", "-c", "import ast,sys; ast.parse(open(sys.argv[1],encoding='utf-8').read())", str(ALVO)], capture_output=True, text=True)
assert r.returncode == 0, r.stderr[-500:]
print("aplicada: %d -> %d B | backup %s (sha16 %s) | h0dn.py sha16 %s" % (len(b), len(n), bak.name, hashlib.sha256(b).hexdigest()[:16], hashlib.sha256(n).hexdigest()[:16]))
