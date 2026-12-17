# -*- coding: utf-8 -*-
r"""Remendo da G1 (14/12/2026, claude-site-custodia; custódia v417, rito do Zenodo): o passo E12B (o manifesto de conferência da Interface do
Um) lia «aplicado» quando o manifesto estava commitado com os pinos do selo, mesmo com doi = null e o CITATION.cff do espelho já citando o
depósito DESTA versão. O depósito pode vir depois do commit do manifesto (a v413 e a v417): aí a âncora do manifesto tem de passar do selo
para o registro público do Zenodo, e era o rito do Zenodo que regerava o manifesto à mão.
A mudança, só no _ja_e12b: se o CITATION.cff cita o depósito desta versão, com o pino do selo, e o manifesto não traz DOI, o passo é FALTA.
O _ap_e12b já resolve exatamente esse caso (lê o DOI do CITATION.cff quando o manifesto não o traz, regera, E08, E09, commit e push). Nada
muda para versão histórica (o passo sai antes), para manifesto que já traz DOI, nem quando o depósito citado é de outra versão.
espelho.py é CRLF e continua CRLF. Backup de bytes; temporário, tamanho, os.replace. Sem --aplicar, só mostra. Com --testar, só os três casos."""
import ast, os, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR, TESTAR = "--aplicar" in sys.argv, "--testar" in sys.argv
P = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\espelho.py")
NL = chr(13) + chr(10)
ANTES = NL.join([
    '    if (m.get("selo") or {}).get("sha256") != util.sha256_arquivo(c.NOS / "um_absoluto_selo.json"):',
    '        return falta("o sha256 do selo no manifesto não é o do selo do Nós")',
    '    if not util.git(c.TB, "ls-files", p.name).strip() or util.git(c.TB, "status", "--porcelain", "--", p.name).strip():',
]) + NL
DEPOIS = NL.join([
    '    if (m.get("selo") or {}).get("sha256") != util.sha256_arquivo(c.NOS / "um_absoluto_selo.json"):',
    '        return falta("o sha256 do selo no manifesto não é o do selo do Nós")',
    '    # AO LADO (14/12/2026, claude-site-custodia; custódia v417, rito do Zenodo): o depósito pode vir DEPOIS do commit do manifesto (a v413 e a',
    '    # v417). Se o CITATION.cff do espelho já cita o depósito DESTA versão, com o pino do selo, e o manifesto não traz DOI, a âncora do manifesto',
    '    # ainda é o selo e tem de passar ao registro público: o passo é FALTA, e o _ap_e12b lê o DOI do CITATION.cff (nada digitado). Antes o passo',
    '    # lia «aplicado» e o rito do Zenodo regerava o manifesto à mão.',
    '    try:',
    '        dep = textos.deposito_zenodo(c)',
    '    except Parar:',
    '        dep = None',
    '    if dep and dep.get("versao") == ctx.versao and dep.get("pin16") == ctx.pin16 and not m.get("doi"):',
    '        return falta("o CITATION.cff cita o depósito desta versão (%s) e o manifesto ainda não traz o DOI" % dep.get("doi"))',
    '    if not util.git(c.TB, "ls-files", p.name).strip() or util.git(c.TB, "status", "--porcelain", "--", p.name).strip():',
]) + NL

if not TESTAR:
    raw = P.read_bytes()
    s = raw.decode("utf-8")
    assert s.count(NL) == s.count(chr(10)), "espelho.py não é CRLF puro"
    if DEPOIS in s:
        print("já aplicado")
    else:
        assert s.count(ANTES) == 1, "o trecho antigo aparece %d vez(es)" % s.count(ANTES)
        s2 = s.replace(ANTES, DEPOIS, 1)
        assert s2.count(NL) == s2.count(chr(10))
        ast.parse(s2.replace(NL, chr(10)))
        nb = s2.encode("utf-8")
        print("espelho.py: %d -> %d bytes" % (len(raw), len(nb)))
        if APLICAR:
            bak = P.with_name(P.name + ".bak_%s_e12b_doi_do_deposito" % time.strftime("%Y%m%d_%H%M%S"))
            bak.write_bytes(raw)
            assert bak.read_bytes() == raw
            tmp = P.with_name(P.name + ".tmp")
            tmp.write_bytes(nb)
            assert tmp.stat().st_size == len(nb) > len(raw)
            os.replace(tmp, P)
            print("  gravado | backup", bak.name)
        else:
            print("MODO SECO (use --aplicar)")
            sys.exit(0)

# ---- os três casos, com o disco de hoje (só leitura): o depósito desta versão sem DOI no manifesto; o depósito de outra versão; sem a linha
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402
from custodia_g1.util import Parar  # noqa: E402

ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_"
         r"selo_da_v417_atualizacao_total_verbatim.txt")


def marca():
    ctx = motor.Ctx(c=Caminhos({}), versao="v417", data=None, sessao="site", ordem=ORDEM, coautor="Claude Fable 5.2 <noreply@anthropic.com>", rede=False,
                    publicar=False, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=None)
    m = espelho._ja_e12b(ctx)
    return ("ok" if m.satisfeita else "FALTA"), m.detalhe


real = textos.deposito_zenodo
man = espelho.util.ler_json(Path(r"C:\IALD\Artigo\the_boundary") / "MANIFESTO_DE_CONFERENCIA_v417.json")
dep = real(Caminhos({}))
print("disco: o CITATION cita %s (%s, pino %s); o manifesto traz doi = %s" % (dep["versao"], dep["doi"], dep["pin16"], man.get("doi")))
r1 = marca()
print("caso 1 (o disco de hoje):", r1)
esperado1 = "FALTA" if (dep["versao"] == "v417" and not man.get("doi")) else "ok"
try:
    textos.deposito_zenodo = lambda c: dict(dep, versao="v416", pin16="0" * 16)
    r2 = marca()
    print("caso 2 (o CITATION citando o depósito de outra versão):", r2)

    def _sem(c):
        raise Parar("CITATION.cff sem a linha do depósito Zenodo")
    textos.deposito_zenodo = _sem
    r3 = marca()
    print("caso 3 (CITATION sem a linha do depósito):", r3)
finally:
    textos.deposito_zenodo = real
ok = r1[0] == esperado1 and r2[0] == "ok" and r3[0] == "ok"
print("RESULTADO:", "os três casos como esperado (caso 1 esperado %s)" % esperado1 if ok else "DIVERGE do esperado")
sys.exit(0 if ok else 1)
