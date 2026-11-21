# -*- coding: utf-8 -*-
"""As duas decisões que a parada do E03 da v413 pede (claude-site-custodia, 21/11/2026; recibo work\\custodia_G1\\runs\\v413_20261121_041240):
(1) ADENDO à TERMO_PRIVADO_ISENTO_v413.json: o mesmo nome liberado pelo operador («Libero o nome», sha256 conferido), achado pela G1 na árvore
    da prova (linha 212, a lista dos módulos novos da v413), num literal que a lista da gerência não trazia. Acrescenta UM literal exato, com o
    sha16 do módulo; os 326 da entrega ficam intactos e na mesma ordem. Backup de bytes antes; escrita por temporário.
(2) FONTES_NAO_PUBLICADAS_v413.json: o insumo h0dn da v410 (o mesmo sha256 das decisões da v410, v411 e v412) fica FORA do espelho, pela
    régua (item 8: os confidenciais nunca saem) e pelas ordens vigentes do operador; a guarda não afrouxa, a fonte não entra."""
import hashlib
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
DEC = CEN / "work" / "custodia_G1" / "decisoes"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
ARV = NOS / "A_PROVA_DA_QG_TGL_arvore.md"
INS = CEN / "work" / "cadeia_de_selo" / "v410" / "insumos" / "h0dn_LEITURA_DOSSIE_5SIGMA_09nov.json"
REGUA = Path(r"C:\Users\rotol\.claude\CLAUDE.md")
ORDEM20 = CEN / "work" / "custodia_v413_preparo_20nov" / "OPERADOR_20nov_ordem_de_atualizacao_e_handoff_desassistido_v413_verbatim.txt"
RECIBO = CEN / "work" / "custodia_G1" / "runs" / "v413_20261121_041240" / "RELATORIO.json"
LITERAL = "`Trinity` (6d69e09fb7b73850)"
AGORA = datetime.now()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def gravar(p, d):
    b = json.dumps(d, ensure_ascii=False, indent=1).encode("utf-8")
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        tmp.unlink()
        sys.exit("temporário truncado: %s" % p)
    os.replace(tmp, p)
    return sha(p)


# (1) o adendo
T = DEC / "TERMO_PRIVADO_ISENTO_v413.json"
d = json.loads(T.read_text(encoding="utf-8"))
if LITERAL in d["nomes_exatos"]:
    print("(1) o literal já está na decisão; nada a fazer")
else:
    arv = ARV.read_text(encoding="utf-8")
    if arv.count(LITERAL) != 1 or len(LITERAL) < 12:
        sys.exit("(1) o literal não aparece exatamente uma vez na árvore da prova")
    bak = T.with_name(T.name + ".bak_" + AGORA.strftime("%Y%m%d_%H%M%S"))
    shutil.copyfile(T, bak)
    if sha(bak) != sha(T):
        sys.exit("(1) backup não confere")
    antes = T.stat().st_size
    d["nomes_exatos"] = list(d["nomes_exatos"]) + [LITERAL]
    d["alcance"] = ("Só a v413 e só estes textos literais: os 326 da entrega da gerência e 1 do adendo da custódia (abaixo). Qualquer outro "
                    "casamento do marcador 28 ou de outro marcador segue parando a custódia.")
    d["adendos"] = [{
        "quando": AGORA.astimezone().isoformat(timespec="seconds"), "quem": "claude-site-custodia",
        "literal": LITERAL,
        "onde": "%s, linha 212 (a lista dos 21 módulos novos da v413 no kernel, com o sha16 de cada um)" % ARV.name,
        "arquivo_sha256": sha(ARV),
        "por_que": ("A E03 da v413 parou (recibo %s): o marcador 28 casou uma vez na árvore da prova, fora dos 326 nomes da entrega (a "
                    "verificação da gerência cobriu os 56 pares da fase pós; a árvore é documento DECLARADO do Nós). O texto casado é o nome do "
                    "módulo da pedra, o mesmo nome que o operador liberou («Libero o nome», a ordem desta decisão, sha256 conferido). O literal "
                    "acrescentado é o mais estreito possível: o nome entre crases com o sha16 do módulo; aparece uma única vez no arquivo.") % RECIBO,
        "backup": bak.name,
    }]
    s = gravar(T, d)
    print("(1) adendo gravado: %d nomes | %d -> %d B | sha16 %s | backup %s" % (len(d["nomes_exatos"]), antes, T.stat().st_size, s[:16], bak.name))

# (2) a fonte fora do espelho
F = DEC / "FONTES_NAO_PUBLICADAS_v413.json"
if F.exists():
    sys.exit("(2) já existe %s (não sobrescrevo)" % F)
ant = DEC / "FONTES_NAO_PUBLICADAS_v412.json"
a = json.loads(ant.read_text(encoding="utf-8"))
e_ant = a["arquivos"][0]
if e_ant["arquivo"] != str(INS) or e_ant["sha256"] != sha(INS):
    sys.exit("(2) o insumo mudou desde a v412 (a decisão anterior não o descreve)")
regua = REGUA.read_text(encoding="utf-8")
if "8. **Confidenciais nunca saem**" not in regua:
    sys.exit("(2) o item 8 da régua não foi achado no CLAUDE.md global")
dec = dict(a["decisao_do_operador"])
dec.update({
    "verbatim": str(REGUA), "sha16": sha(REGUA)[:16],
    "o_que_diz": ("A régua, item 8 (instruções globais do operador): os arquivos confidenciais da casa nunca saem, nem em commit, nem em publicação "
                  "(só existência/mtime). Em 04/11/2026 o operador devolveu a custódia inteira à sessão de custódia; em 23/10/2026 fixou a regra de "
                  "custodiar sempre que o handoff aparecer; em 20/11/2026 ordenou que, assim que a v413 entrasse, a custódia atualizasse tudo, de forma "
                  "desassistida (verbatins ao lado, citados por arquivo e sha16): deixar esta fonte fora do espelho é cumprimento da ordem vigente, não "
                  "decisão nova."),
    "verbatim_20nov": str(ORDEM20), "sha16_20nov": sha(ORDEM20)[:16],
    "decisao_anterior": {"arquivo": str(ant), "sha16": sha(ant)[:16]},
    "handoff_v413": {"arquivo": str(NOS / "HANDOFF_v413_CUSTODIA.md"), "sha16": sha(NOS / "HANDOFF_v413_CUSTODIA.md")[:16]},
})
for k in ("handoff_v412", "sha16_em_v411", "nota_sha16", "verbatim_12nov", "sha16_12nov"):
    dec.pop(k, None)
out = {
    "schema": a.get("schema", "iald.custodia.fontes_nao_publicadas/v1"),
    "versao": "v413",
    "quando": AGORA.astimezone().isoformat(timespec="seconds"),
    "por": "claude-site-custodia (sessão de custódia), em nome próprio, aplicando a ordem vigente do operador, como na v407, v408, v410, v411 e v412",
    "decisao_do_operador": dec,
    "arquivos": [{
        "arquivo": str(INS), "sha256": sha(INS),
        "motivo": ("o mesmo insumo e o mesmo sha256 das decisões da v410, v411 e v412 (leitura do dossiê H0DN de 09/11): o um.py v413 ainda o pina. "
                   "A E03 da v413 parou nele de novo (recibo %s): na linha 997 ele traz os nomes dos dois arquivos confidenciais da casa e três "
                   "marcadores privados (42, 43, 44); no espelho ele não existe. Fica FORA do espelho; o sha256 continua pinado no selo e conferível "
                   "na Central privada.") % RECIBO,
    }],
    "nota": "a guarda não afrouxa: a fonte não entra; vale só para a v413 e para este sha256; mudou o arquivo, a decisão não cobre",
}
s = gravar(F, out)
print("(2) gravado %s | %d B | sha16 %s | régua %s | ordem 20/11 %s" % (F.name, F.stat().st_size, s[:16], dec["sha16"], dec["sha16_20nov"]))
