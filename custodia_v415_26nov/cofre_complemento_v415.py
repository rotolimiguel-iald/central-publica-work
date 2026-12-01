# -*- coding: utf-8 -*-
"""O COMPLEMENTO da v415 no cofre, AO LADO do um_unificado_v415 (que não se toca), em pasta nova vault\\originals_copy\\complemento_v415\\
(achado V415-P08 da verificação independente): os oito arquivos da sonda do caminho da computação do gate (tgl_v415_final_probe_*: o termo, a
máquina nua e os dois controles, com as capturas) e a segunda testemunha ACOM do selo (um_absoluto_selo_acom.json, pinada no manifesto de
conferência da Interface). Copiados do Nós por bytes, com o sha256 de cada um e, para o selo ACOM, conferido contra a chave publicada no espelho.
Nunca sobrescreve. claude-site-custodia, 26/11/2026."""
import hashlib
import json
import sys
from pathlib import Path

NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s"
DEST = Path(r"C:\IALD\Central de Patentes\vault\originals_copy\complemento_v415")
CHAVE = Path(r"C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v415.json")


def sha(b):
    return hashlib.sha256(b).hexdigest()


nomes = sorted(p.name for p in NOS.glob("tgl_v415_final_probe_*")) + ["um_absoluto_selo_acom.json"]
if len([n for n in nomes if n.startswith("tgl_v415_final_probe_")]) != 8:
    sys.exit("PARAR: a sonda da prova final não tem os oito arquivos esperados: %s" % nomes)
k = json.loads(CHAVE.read_text(encoding="utf-8"))
pin_acom = (k.get("sidecar_acom") or {}).get("sha256")
b_acom = (NOS / "um_absoluto_selo_acom.json").read_bytes()
if not pin_acom or sha(b_acom) != pin_acom:
    sys.exit("PARAR: o um_absoluto_selo_acom.json do Nós não tem o sha256 que a chave publicada pina")
if DEST.exists():
    sys.exit("PARAR: já existe " + str(DEST))
DEST.mkdir(parents=True)
itens = []
for n in nomes:
    b = (NOS / n).read_bytes()
    q = DEST / n
    tmp = q.with_name(q.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.read_bytes() == b
    tmp.replace(q)
    itens.append({"arquivo": n, "bytes": len(b), "sha256": sha(b), "origem": "Nós\\" + n})
man = {"schema": "iald.custodia.complemento_ao_lado/v1", "versao": "v415", "quando": "2026-11-26", "por": "claude-site-custodia",
       "o_que": ("o que a v415 tem no Nós e o cofre um_unificado_v415 não guardou: a sonda do caminho da computação do gate (o termo, a máquina "
                 "nua e os dois controles, com as capturas) e a segunda testemunha ACOM do selo; AO LADO do cofre, que não se sobrescreve"),
       "achado": "V415-P08 da verificação independente (work\\custodia_v415_26nov\\VERIFICACAO_INDEPENDENTE_v415\\)",
       "selo_acom_conferido_contra": "MANIFESTO_DE_CONFERENCIA_v415.json (sidecar_acom.sha256) do espelho",
       "arquivos": itens, "le_se": "registro de prova da rodada; não decide nada do gate. Validade, não creditação."}
mb = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
(DEST / "MANIFESTO_COMPLEMENTO_v415.json").write_bytes(mb)
print("copiados %d arquivos (%d B) para %s | selo ACOM confere com a chave | manifesto %d B sha16 %s"
      % (len(itens), sum(i["bytes"] for i in itens), DEST, len(mb), sha(mb)[:16]))
