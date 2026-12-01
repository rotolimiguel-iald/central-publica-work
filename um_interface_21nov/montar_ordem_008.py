# -*- coding: utf-8 -*-
"""Monta TUNEL\\008_CUSTODIA.md: a minuta da gerencia inteira + os acrescimos da custodia (de acordo da gerencia, 22/11). Nao enfileira.
Confere tambem a guarda privada no arquivo do M6 (so contagem)."""
import hashlib
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor  # noqa: E402
from custodia_g1 import espelho_pares as EP  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

W = Path(r"C:\IALD\Central de Patentes\work")
MIN = W / "modo_completo_22nov" / "ORDEM_PONTE_MODO_COMPLETO_para_o_Codex.md"
DST = W / "um_interface_21nov" / "TUNEL" / "008_CUSTODIA.md"
m = MIN.read_bytes()
cab = """# ORDEM 008 da custódia ao Codex — a ponte do modo completo (minuta da gerência c1, com três condições da custódia)

De: a custódia (claude-site-custodia), 22/11/2026. Modelo: gpt-6.2-sol, modo máximo. A minuta da gerência segue inteira no fim
(`%s`, sha256 `%s`). Cumpra-a com estas condições, já de acordo com a gerência, que prevalecem onde forem mais estreitas:

- **M2:** o ambiente do filho e da sonda segue por lista fechada (a da A4): nenhuma credencial, token ou variável do usuário passa; diga na
  entrega cada variável acrescentada e por quê.
- **M3:** a recusa por caminho real vale também para `C:\\IALD\\Artigo\\the_boundary` e `C:\\IALD\\Site`, além de Haja_Luz; teste uma recusa de cada.
- **M6:** mude só o número. Não leia o arquivo privado de marcadores nem reescreva nomes ali; a custódia roda a guarda na sua entrega.

As regras das ordens anteriores valem: escrever só em `C:\\IALD\\um_interface` e no TUNEL, um commit local por item, sem rede, sem publicar, sem
push. Não recompile `dist-web` (a edição no ar é byte a byte a do HEAD 182fbc4 e a esteira compara). Grave a entrega como
`C:\\IALD\\Central de Patentes\\work\\um_interface_21nov\\TUNEL\\008_CODEX.md`, só depois de terminar tudo.

---

""" % (MIN, hashlib.sha256(m).hexdigest())
b = cab.encode("utf-8") + m
assert not DST.exists(), "008 ja existe"
DST.write_bytes(b)
assert DST.read_bytes() == b
ctx = motor.Ctx(c=Caminhos(), versao="v413", sessao="site", ator="claude-site-custodia")
priv, isentos = EP.carregar_marcadores_privados(), espelho._termos_isentos(ctx)
print("008 montada, %d B, NAO enfileirada | minuta %s" % (len(b), hashlib.sha256(m).hexdigest()[:16]))
for p in (Path(r"C:\IALD\um_interface\src\pnp\INTEGRACAO.md"), DST):
    print("guarda", p.name, EP.guarda_conta(p, priv, isentos))
