# -*- coding: utf-8 -*-
r"""Commit separado das erratas da G1 feitas para a vitrine (13/11/2026, claude-site-custodia), no molde de ferramentas(13/11) (40c58baf8):
pathspec explicito (so os oito caminhos de tools/custodia_g1; o resto da arvore, alheio, nao entra), mensagem pelo portao de texto, push sem
forca. Depois da conferencia distinta (auditoria\VEREDITO_VERIFICADOR_VITRINE_13nov.md, primeira linha sem REPROVADO) e do de acordo da
gerencia c1 (13/11). work\ fica fora do git da Central: o arquivo ratificado, os testes e os recibos vao citados por sha16.
Sem --aplicar: so mostra."""
import hashlib
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, textos, util  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "vitrine_postura_13nov"
VER = W / "auditoria" / "VEREDITO_VERIFICADOR_VITRINE_13nov.md"
RAT = CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json"
ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site", ordem=str(W / "OPERADOR_13nov_a_vitrine_defende_o_resultado_com_evidencia_verbatim.txt"),
                coautor="Claude <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None,
                ator="claude-site-custodia", trabalho=str(W))
cen = ctx.c.CEN
PATHS = ["tools/custodia_g1/espelho.py", "tools/custodia_g1/h0dn.py", "tools/custodia_g1/h0dn_trechos_estatuto.json", "tools/custodia_g1/nos.py",
         "tools/custodia_g1/primordial.py", "tools/custodia_g1/readme_pinado.py", "tools/custodia_g1/site.py", "tools/custodia_g1/textos.py"]
l1 = VER.read_text(encoding="utf-8").strip().splitlines()[0]
assert "VEREDITO" in l1.upper() and "REPROVADO" not in l1.upper(), "o verificador distinto NAO aprovou - PARAR: %s" % l1
mod = set(util.git(cen, "diff", "HEAD", "--name-only", "--", *PATHS).splitlines())
assert mod == set(PATHS), ("os oito caminhos nao estao todos modificados", sorted(set(PATHS) - mod))
staged = util.git(cen, "diff", "--cached", "--name-only").splitlines()
print("ja no indice (ficam como estao, fora deste commit):", len(staged))
s16 = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
msg = ("ferramentas(13/11): a vitrine ratificada na G1 - os textos do operador por cima dos marcadores, o estatuto_h0dn.json v2 e as duas guardas\n\n"
       "Por ordem e ratificacao do operador de 13/11/2026 (a vitrine diz o resultado no termo do autor, com as duas linhas) e de acordo da gerencia c1.\n"
       "- h0dn.py: a F67 aprende a forma \"N sigma da razao 1\" e o termo do autor (as duas strings da cadeia ficam guardadas para a paridade);\n"
       "  vitrine_ratificada / com_a_vitrine (o arquivo work/custodia_G1/decisoes/VITRINE_RATIFICADA_vNNN.json vale so na versao dele; arquivo de\n"
       "  versao anterior presente PARA; fonte pinada que mudou PARA); MARCADORES_VITRINE e README_APOIOS_FECHO; o E04 confere os textos novos,\n"
       "  resolve as trocas e grava o estatuto_h0dn.json v2; o gancho v2 nos tres geradores do espelho (trocas por chave e por superficie,\n"
       "  fail-closed); guarda_do_rotulo (a cabeca em prosa so no mesmo item do texto com as marcas) e guarda_do_elo (a frase do elo fechado so em\n"
       "  superficie que traz as duas linhas e o caminho das sete ressalvas), as duas travas da gerencia.\n"
       "- h0dn_trechos_estatuto.json: a tabela dos marcadores da vitrine, das trocas de chave e das superficies (trechos velhos medidos nas saidas).\n"
       "- nos.py: os textos ratificados entram por cima dos corpos do handoff (uma fonte so para o E04, o E08 e as conferencias).\n"
       "- primordial.py, readme_pinado.py: o README no desenho ratificado (o painel e a frase da regua no topo; o registro da Fase 9 V2 junto da\n"
       "  tabela dos ritos; o fecho dos tres apoios, que PARA se os numeros nao forem os lidos; o estatuto sem repetir a creditacao; o registro da\n"
       "  Fase 9 V2 fica inteiro e ganha a nota datada ao lado); a fonte do arquivo ratificado e os numeros do painel (a lei em km/s/Mpc, K, o\n"
       "  esperado das Cefeidas livres, o desvio do fundo) entram no PRIMORDIAL.json como itens.\n"
       "- textos.py, site.py, espelho.py: os marcadores da vitrine exigidos com o E04 pendente; as duas guardas nas conferencias do E15 e do E08.\n"
       "- depois do veredito do verificador distinto (nenhum achado alto; os medios tratados): as guardas religadas ao lado (entidades de HTML,\n"
       "  dicionarios do i18n com qualquer indentacao, UM item com os quatro numeros assinados); numeros_fora_do_registro (todo decimal de um\n"
       "  texto que nomeia o teste arredonda de uma folha do registro selado, do acervo ou da lista dita; os limites vao ditos na docstring);\n"
       "  vitrine_ratificada confere o um.py do selo; texto vazio PARA.\n\n"
       "Testes (em work/, fora do git; sha16): testar_vitrine_13nov.py %s (95/95, com os controles que PARAM); testar_g1_termo_e_gatilho_13nov.py %s (77/77);\n"
       "paridade da F67 com a cadeia 59/59. Quatro testes de 12 e 13/11 envelheceram com o desenho novo e ganharam a razao e a data ao lado.\n"
       "Arquivo ratificado %s. Conferencia distinta, so de leitura: VEREDITO_VERIFICADOR_VITRINE_13nov.md (%s), aprovado com ressalvas, e o\n"
       "veredito do delta, aprovado. Espelho publicado no commit 62ec2d75.\n\n"
       "PROVADA = validade; a creditacao nao e' nossa; o gate nao se moveu.\n\n"
       "Co-Authored-By: %s\n") % (s16(W / "testar_vitrine_13nov.py"), s16(W / "testar_g1_termo_e_gatilho_13nov.py"), s16(RAT), s16(VER), ctx.coautor)
conh = set(textos.conhecidos_da_rodada(ctx)) | {s16(W / "testar_vitrine_13nov.py"), s16(W / "testar_g1_termo_e_gatilho_13nov.py"), s16(RAT), s16(VER)}
viol = textos.portao(msg, conh, rotulo="commit")
assert not viol, viol
print(msg)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
mp = W / "commit_ferramentas_vitrine_13nov.txt"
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
