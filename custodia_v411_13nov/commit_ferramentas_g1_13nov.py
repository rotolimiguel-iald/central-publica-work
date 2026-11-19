# -*- coding: utf-8 -*-
r"""Commit separado das erratas da G1 feitas na custodia v411 (12-13/11/2026, claude-site-custodia), no molde de ferramentas(11/11) (5f4b696e):
pathspec explicito (so os nove caminhos de tools/custodia_g1; o resto da arvore, alheio, nao entra), mensagem pelo portao de texto, push sem forca.
Autorizado pela gerencia c1 (13/11/2026) DEPOIS da conferencia distinta (recibo VEREDITO_VERIFICADOR_FERRAMENTAS_13nov.json, aprovado = true).
work\ fica fora do git da Central (0 arquivos rastreados; o git e vitrine): os testes, a fixture e os recibos ficam em work\ e vao citados por sha16.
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
T = CEN / "work" / "custodia_v411_preparo_12nov"
W = CEN / "work" / "custodia_v411_13nov"
VER = W / "VEREDITO_VERIFICADOR_FERRAMENTAS_13nov.json"
ORD = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_12nov_quando_o_rito_rodar_por_completo_emita_o_handoff_para_a_sessao_irma_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site", ordem=ORD, coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=True,
                publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=str(W))
cen = ctx.c.CEN
MOD = ["tools/custodia_g1/central.py", "tools/custodia_g1/espelho.py", "tools/custodia_g1/generico/camada_generica.py",
       "tools/custodia_g1/generico/custodia_generica.py", "tools/custodia_g1/primordial.py", "tools/custodia_g1/readme_pinado.py",
       "tools/custodia_g1/textos.py"]
NOVOS = ["tools/custodia_g1/h0dn.py", "tools/custodia_g1/h0dn_trechos_estatuto.json"]
PATHS = MOD + NOVOS
v = json.loads(VER.read_text(encoding="utf-8"))
assert v.get("aprovado") is True, "o verificador distinto NAO aprovou - PARAR"
mod = set(util.git(cen, "diff", "HEAD", "--name-only", "--", *MOD).splitlines())
assert mod == set(MOD), ("os sete caminhos nao estao todos modificados", sorted(set(MOD) - mod))
unt = set(util.git(cen, "ls-files", "--others", "--exclude-standard", "--", *NOVOS).splitlines())
assert unt == set(NOVOS), ("os dois novos nao estao ambos nao rastreados", sorted(set(NOVOS) - unt))
staged = util.git(cen, "diff", "--cached", "--name-only").splitlines()
print("ja no indice (ficam como estao, fora deste commit):", len(staged))
s16 = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
msg = ("ferramentas(13/11): erratas da custodia v411 na G1 - o teste H0DN aberto (h0dn.py: F67, estatuto, caminho das sete ressalvas); "
       "o contrato SEM_PEDRA_NOVA (D197); a F67 em paridade com a cadeia; a forma negada no portao (D196)\n\n"
       "- h0dn.py (novo) e h0dn_trechos_estatuto.json: o teste H0DN x BG1 aberto na custodia (12/11, de acordo da gerencia c1). O registro aberto e\n"
       "  os valores sao lidos do core selado (chave ausente PARA); a F67 da cadeia da v411; a conferencia dos blocos do handoff (numeros, cabeca,\n"
       "  sigma inteiro, portao); o hook do estatuto do ESTADO_ATUAL; a secao das sete ressalvas antes de \"## The seal\" e a linha de caminho\n"
       "  gerada (D195, 13/11). Errata pos-auditoria (13/11): o _GATILHO da F67 recopiado da cadeia de hoje (o \\$? do Z), igual caractere a caractere.\n"
       "- primordial.py, readme_pinado.py, espelho.py: com um h0dn_bg1_vNNN aberto no core selado, os blocos que diziam \"o passo aberto\" saem do\n"
       "  handoff (marcadores README_*), conferidos; sem o marcador, PARA; sem registro aberto, tudo sai byte a byte como antes. readme_pinado:\n"
       "  o REGISTRO_FASE9_V2 cita a frase do autor de 02/11 por data e sha256, sem transcreve-la (regra do operador de 12/11).\n"
       "- textos.py: o item da errata, um por bloco (a F67 le por bloco); o caminho das sete ressalvas na mensagem do commit do espelho (D195);\n"
       "  e (D196) a forma negada \" never CONFIRMED\" na FORMULAS, com o espaco antes (a lista e de substrings: sem ele, a palavra recusada\n"
       "  depois de \"whenever\" passaria; dupla negacao e condicional seguem nao cobertas, ressalva baixa do verificador).\n"
       "- generico/custodia_generica.py, generico/camada_generica.py, central.py (D197): versao sem modulo Lean novo e com a escada igual a anterior\n"
       "  (os FATOS cruzados com os cores selados e o manifesto do bundle; divergencia PARA) exige os pares exatamente [0, 0]; fora do contrato,\n"
       "  o caminho antigo nao muda. As copias instaladas (fronteira_tgl/runner, patents/_formula_completa) ja foram no commit da custodia.\n\n"
       "Testes (em work/, fora do git; sha16): F67 59/59 (testar_f67_paridade_13nov.py %s); D196 56/56 (testar_d196_formula_negada_13nov.py %s);\n"
       "marcadores 104/104 (testar_h0dn_marcadores.py %s); D197 67/67; D195 8/8. Os vermelhos de pressuposto envelhecido pela publicacao\n"
       "ganharam a fixture corrigida, com a razao e a data ao lado. Suite --rapido da G1: 25 passam, 12 falham, 5 puladas - as mesmas 12 falhas\n"
       "de 03/11 (licoes 42 e 51). Conferencia distinta, so de leitura: VEREDITO_VERIFICADOR_FERRAMENTAS_13nov.json (%s), aprovado.\n\n"
       "PROVADA = validade; a creditacao segue recusada; o gate nao se moveu.\n\n"
       "Co-Authored-By: %s\n") % (s16(T / "testar_f67_paridade_13nov.py"), s16(T / "testar_d196_formula_negada_13nov.py"),
                                  s16(T / "testar_h0dn_marcadores.py"), s16(VER), ctx.coautor)
conh = set(textos.conhecidos_da_rodada(ctx)) | {s16(T / "testar_f67_paridade_13nov.py"), s16(T / "testar_d196_formula_negada_13nov.py"),
                                                s16(T / "testar_h0dn_marcadores.py"), s16(VER)}
viol = textos.portao(msg, conh, rotulo="commit")
assert not viol, viol
print(msg)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
mp = W / "commit_ferramentas_g1_13nov.txt"
util.escrever_atomico(mp, msg.encode("utf-8"), backup=True)
r = subprocess.run(["git", "-C", str(cen), "add", "--"] + NOVOS, capture_output=True, text=True, encoding="utf-8", errors="replace")
assert r.returncode == 0, (r.stdout + r.stderr)[-600:]
r = subprocess.run(["git", "-C", str(cen), "commit", "-q", "-F", str(mp), "--"] + PATHS, capture_output=True, text=True, encoding="utf-8", errors="replace")
assert r.returncode == 0, (r.stdout + r.stderr)[-600:]
h = util.git(cen, "rev-parse", "--short=9", "HEAD")
toc = util.git(cen, "show", "--name-only", "--format=", "HEAD").splitlines()
assert sorted(toc) == sorted(PATHS), toc
print("commit:", h, "|", len(toc), "caminhos")
p = util.rodar(["git", "-C", str(cen), "push", "origin", "main"], timeout=900)
assert p["rc"] == 0, p["saida"][-300:]
print("push ok:", util.git(cen, "rev-parse", "--short=9", "HEAD"), util.git(cen, "rev-parse", "--short=9", "origin/main"))
