# -*- coding: utf-8 -*-
r"""Commit separado da errata da G1 da RODADA A (13/11/2026, claude-site-custodia), no molde de commit_ferramentas_vitrine_13nov.py (315225add):
pathspec explicito (um caminho so; o resto da arvore, alheio, nao entra), mensagem pelo portao de texto, push sem forca. Depois da conferencia
distinta (auditoria\VEREDITO_VERIFICADOR_RODADA_A_13nov.md, primeira linha APROVADO) e do commit do espelho 66a3ae2d.
Sem --aplicar: so mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, textos, util  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "vitrine_postura_13nov"
VER = W / "auditoria" / "VEREDITO_VERIFICADOR_RODADA_A_13nov.md"
RAT = CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json"
RESP = W / "OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site", ordem=str(RESP),
                coautor="Claude <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None,
                ator="claude-site-custodia", trabalho=str(W))
cen = ctx.c.CEN
PATHS = ["tools/custodia_g1/h0dn_trechos_estatuto.json"]
l1 = VER.read_text(encoding="utf-8").strip().splitlines()[0]
assert "APROVADO" in l1.upper() and "REPROVADO" not in l1.upper(), "o verificador distinto NAO aprovou - PARAR: %s" % l1
mod = set(util.git(cen, "diff", "HEAD", "--name-only", "--", *PATHS).splitlines())
assert mod == set(PATHS), ("o caminho nao esta modificado", sorted(set(PATHS) - mod))
# o delta e' so o esperado: duas chaves novas em numeros_ditos
antes = json.loads(subprocess.run(["git", "-C", str(cen), "show", "HEAD:" + PATHS[0]], capture_output=True).stdout.decode("utf-8"))
depois = json.loads((cen / PATHS[0]).read_text(encoding="utf-8"))
dif = sorted(k for k in set(antes) | set(depois) if antes.get(k) != depois.get(k))
assert dif == ["numeros_ditos"], dif
novos = sorted(set(depois["numeros_ditos"]) - set(antes["numeros_ditos"]))
assert novos == ["0.9", "5.8"] and all(depois["numeros_ditos"][k] == v for k, v in antes["numeros_ditos"].items()), novos
staged = util.git(cen, "diff", "--cached", "--name-only").splitlines()
print("ja no indice (ficam como estao, fora deste commit):", len(staged))
s16 = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
msg = ("ferramentas(13/11): a lista dita dos numeros da G1 ganha a conta de bolso a uma casa (rodada A da vitrine)\n\n"
       "Por resposta do operador de 13/11/2026 (pinada por sha256 em work/). Na secao do teste do ESTADO_ATUAL a conta de bolso com os numeros de\n"
       "capa passa a ser dita a uma casa: com os numeros como impressos ela da 5,75 e -0,89, e com os valores sem arredondar, 5,76 e -0,90; a uma\n"
       "casa as duas coincidem. A regra dos numeros (todo decimal de um texto que nomeia o teste vem do registro selado, do acervo ou da lista\n"
       "dita) passa a conhecer os dois valores, cada um com a razao escrita.\n"
       "- h0dn_trechos_estatuto.json: numeros_ditos ganha 5.8 e 0.9. Nenhuma outra chave mudou.\n\n"
       "Arquivo ratificado %s (sexta montagem). Conferencia distinta, so de leitura: VEREDITO_VERIFICADOR_RODADA_A_13nov.md (%s), aprovado.\n"
       "Espelho publicado no commit 66a3ae2d. Teste testar_vitrine_13nov.py %s (99/99).\n\n"
       "Co-Authored-By: %s\n") % (s16(RAT), s16(VER), s16(W / "testar_vitrine_13nov.py"), ctx.coautor)
conh = set(textos.conhecidos_da_rodada(ctx)) | {s16(W / "testar_vitrine_13nov.py"), s16(RAT), s16(VER)}
viol = textos.portao(msg, conh, rotulo="commit")
assert not viol, viol
assert all(ord(ch) < 128 for ch in msg)
print(msg)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
mp = W / "commit_ferramentas_rodada_a_13nov.txt"
util.escrever_atomico(mp, msg.encode("utf-8"), backup=True)
r = subprocess.run(["git", "-C", str(cen), "commit", "-q", "-F", str(mp), "--"] + PATHS, capture_output=True, text=True, encoding="utf-8", errors="replace")
assert r.returncode == 0, (r.stdout + r.stderr)[-600:]
h = util.git(cen, "rev-parse", "--short=9", "HEAD")
toc = util.git(cen, "show", "--name-only", "--format=", "HEAD").splitlines()
assert sorted(toc) == sorted(PATHS), toc
print("commit:", h, "|", len(toc), "caminhos")
p = util.rodar(["git", "-C", str(cen), "push", "origin", "main"], timeout=900)
assert p["rc"] == 0, p["saida"][-300:]
print("push ok:", util.git(cen, "rev-parse", "--short=9", "HEAD"), util.git(cen, "rev-parse", "--short=9", "origin/main"))
