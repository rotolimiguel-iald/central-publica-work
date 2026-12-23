# -*- coding: utf-8 -*-
r"""As mudanças do README da v419 (claude-site-custodia, 23/12/2026; a rever pela gerência c1 antes do push). Sem --aplicar: só mostra o diff.

1. A parte nova readme_partes/luz_e_lorentz.md, gerada VERBATIM dos blocos públicos do handoff por gerar_parte_readme_luz_e_lorentz_v419.py
   (o pedido do operador de 20/12/2026, por bytes, sha16 19203b3adc448d9a: a constante da luz e o estatuto da assinatura de Lorentz no README).
2. O template: a parte entra depois do «Start here» e antes do bloco dos três apoios.
3. A parte p_igual_np.md: «The frontier in the classical language, `AlvoFechamentoComputacional`» -> `AFronteira` (EN e PT). No kernel da v419, a fronteira
   na língua clássica é `AFronteira` (TGLExt/AFronteiraNaLinguaClassica.lean); `AlvoFechamentoComputacional` é o alvo que equivale a P = NP de Cook–Levin
   (TGLExt/AAlvoDoFechamentoComputacional.lean); o resumo selado da v419 nomeia `AFronteira`. As duas seguem [OPEN]; a troca é de nome, não de estatuto.
4. O teto do README: 81.920 -> 98.304 bytes (96 KiB), em readme_pinado.TETO e espelho.TETO_README, com a decisão em
   work\custodia_G1\decisoes\TETO_README_v3_23dez.json. Fail-closed: cada troca acha o trecho exatamente uma vez; backup de bytes antes de tocar;
   temporário -> tamanho -> substituir; a decisão não sobrescreve outra diferente."""
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
RP = TB / "tools" / "readme_pinado"
W = CEN / "work" / "custodia_v419_23dez"
STAMP = time.strftime("%Y%m%d_%H%M%S")
APLICAR = "--aplicar" in sys.argv
DEC = CEN / "work" / "custodia_G1" / "decisoes" / "TETO_README_v3_23dez.json"
ORDEM = "work/cunhagens_13out/OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_incorporar_tudo_e_a_constante_da_luz_no_readme_verbatim.txt"
ORDEM_01 = "work/cunhagens_13out/OPERADOR_01dez_nao_tem_problema_aumentarmos_o_readme_o_problema_e_informacao_essencial_nao_visivel_e_nao_indexada_verbatim.txt"
REG_13 = CEN / "work" / "custodia_G1" / "decisoes" / "TETO_README_v2_13dez.json"
FALA_LUZ = "a questão da constante da luz me parece central e deve ir para o readme também"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def parar(msg):
    sys.exit("PARAR: " + msg)


def trocar(txt, velho, novo, rot):
    if txt.count(velho) != 1:
        parar("%s: o trecho a trocar aparece %d vezes (tem de ser 1)" % (rot, txt.count(velho)))
    return txt.replace(velho, novo)


REV_C1 = W / "REVISAO_C1_README_v419_23dez.txt"   # a revisão da gerência c1, byte a byte da transcrição (recebida às 13:16:16 de 23/12/2026)
HORA_RECEBIDA = "13h16"
AO_LADO_RP = (
    "# AO LADO (23/12/2026, claude-site-custodia, custódia v419; decisoes\\TETO_README_v3_23dez.json; revisado pela gerência c1, mensagem de\n"
    "# 23/12/2026 em work\\custodia_v419_23dez\\REVISAO_C1_README_v419_23dez.txt): era TETO = 81920.\n"
    "# O operador pediu em 20/12/2026 (bytes, sha16 19203b3adc448d9a) a constante da luz e o estatuto da assinatura de Lorentz no README; com a fala\n"
    "# de 01/12 (o README pode crescer; o defeito é a informação essencial invisível e sem índice), o teto sobe ao degrau seguinte de 16 KiB, 98.304\n"
    "# bytes (96 KiB), ainda abaixo do corte medido de ~100.000 caracteres por documento (19/09/2026): o README inteiro segue numa leitura só.\n")
L50_VELHA = "TETO = 81920                       # L01 da G1: o teto do README\n"
L50_NOVA = "TETO = 98304                       # L01 da G1: o teto do README (23/12/2026: era 81920; ver o AO LADO acima)\n"
L1029_VELHA = ("TETO_README = 81920   # AO LADO (13/12/2026; ordem do operador por bytes, sha16 ce16443033c56c9c; decisoes\\TETO_README_v2_13dez.json): "
               "era 49152 (01/12), antes 40960\n")
L1029_NOVA = ("TETO_README = 98304   # AO LADO (23/12/2026, claude-site-custodia; pedido do operador de 20/12 por bytes, sha16 19203b3adc448d9a; "
              "decisoes\\TETO_README_v3_23dez.json): era 81920 (13/12), 49152 (01/12), antes 40960\n")
L1007_VELHA = "    # AO LADO (13/12/2026, claude-site-custodia; decisoes\\TETO_README_v2_13dez.json): era 49152; o teto vem de TETO_README (81.920 bytes)\n"
L1007_NOVA = L1007_VELHA + "    # AO LADO (23/12/2026, claude-site-custodia; decisoes\\TETO_README_v3_23dez.json): era 81920; o teto vem de TETO_README (98.304 bytes)\n"
TPL_VELHO = "\n\n{{bloco:apoios}}\n"
TPL_NOVO = "\n\n{{parte:luz_e_lorentz}}{{bloco:apoios}}\n"
PNP = (("The frontier in the classical language, `AlvoFechamentoComputacional`, stays [OPEN].",
        "The frontier in the classical language, `AFronteira`, stays [OPEN]."),
       ("A fronteira na língua clássica, `AlvoFechamentoComputacional`, segue [OPEN].",
        "A fronteira na língua clássica, `AFronteira`, segue [OPEN]."))


def kernel_confere():
    k = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt")
    a = (k / "AFronteiraNaLinguaClassica.lean").read_text(encoding="utf-8")
    b = (k / "AAlvoDoFechamentoComputacional.lean").read_text(encoding="utf-8")
    if "def AFronteira : Prop" not in a or "def AlvoFechamentoComputacional : Prop" not in b:
        parar("as duas definições não estão onde a nota diz")
    n = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto_en.tex").read_text(encoding="utf-8")
    if "AFronteira" not in n:
        parar("o artigo selado da v419 não nomeia AFronteira")


def novos():
    """(caminho, bytes novos) de cada arquivo; nada é gravado aqui."""
    out = []
    p = CEN / "tools" / "custodia_g1" / "readme_pinado.py"
    t = p.read_text(encoding="utf-8")
    out.append((p, trocar(t, L50_VELHA, AO_LADO_RP + L50_NOVA, "readme_pinado.TETO")))
    p = CEN / "tools" / "custodia_g1" / "espelho.py"
    t = p.read_text(encoding="utf-8")
    t = trocar(t, L1029_VELHA, L1029_NOVA, "espelho.TETO_README")
    out.append((p, trocar(t, L1007_VELHA, L1007_NOVA, "espelho, comentário do E08")))
    p = RP / "readme_template.md"
    out.append((p, trocar(p.read_text(encoding="utf-8"), TPL_VELHO, TPL_NOVO, "template")))
    p = RP / "readme_partes" / "p_igual_np.md"
    t = p.read_text(encoding="utf-8")
    for v, n in PNP:
        t = trocar(t, v, n, "p_igual_np")
    out.append((p, t))
    return out


ENSAIO = W / "proposta_readme" / "ensaio_r2"   # o ensaio de 23/12, 13h17 (medir_readme_v419.py; com a nota das remissões da gerência)


def pt(n):
    return format(n, ",").replace(",", ".")


def medida():
    """Os números da decisão, lidos dos arquivos do ensaio (nunca digitados)."""
    sem = (ENSAIO / "README_sem_a_parte.md").read_bytes()
    com = (ENSAIO / "README_com_a_parte.md").read_bytes()
    parte = (ENSAIO / "readme_partes" / "luz_e_lorentz.md").read_bytes()
    if b"Section numbers in the text are those of that file" not in parte:
        parar("o ensaio r2 não traz a nota das remissões")
    return [
        ("ensaio de 23/12 (PRIMORDIAL do espelho de hoje, v418, com o resumo e a dedicatória do artigo selado da v419; work/custodia_v419_23dez/"
         "proposta_readme/ensaio_r2): o README sem a parte nova, %s bytes; com ela, %s bytes e %s caracteres (sha16 %s)"
         % (pt(len(sem)), pt(len(com)), pt(len(com.decode("utf-8"))), sha(com)[:16])),
        ("a parte nova (luz_e_lorentz.md): %s bytes (sha16 %s), verbatim do handoff (seção 2 inteira; da seção 3, a primeira frase e os itens 1, 2, 3 e 6), "
         "com a nota das remissões da gerência" % (pt(len(parte)), sha(parte)[:16])),
        "o corte medido de um leitor real: ~100.000 caracteres por documento (19/09/2026); 98.304 bytes ficam abaixo dele, e o README segue numa leitura só",
    ]


def decisao():
    o = (CEN / ORDEM).read_bytes()
    o1 = (CEN / ORDEM_01).read_bytes()
    if FALA_LUZ not in o.decode("utf-8"):
        parar("a fala citada não está no arquivo da ordem")
    r13 = json.loads(REG_13.read_text(encoding="utf-8"))
    rb = REV_C1.read_bytes()
    rt = rb.decode("utf-8")
    if not rt.startswith("Gerência c1: DE ACORDO com as quatro mudanças de fonte do README da v419"):
        parar("o arquivo da revisão da gerência não é o esperado")
    mr = re.search(r'^"revisor": "(.+?\(recebida pela custódia cerca de )HHhMM\)"$', rt, re.M)
    if not mr:
        parar("a linha do revisor não se lê no arquivo da revisão")
    return {
        "schema": "iald.custodia.teto_readme/v1",
        "versao": "v419",
        "quando": "2026-12-23",
        "quem": "claude-site-custodia",
        "revisor": mr.group(1) + HORA_RECEBIDA + ")",
        "revisao_da_gerencia": rt.split("\n", 1)[0],
        "revisao_da_gerencia_arquivo": {"arquivo": str(REV_C1.relative_to(CEN)), "sha256": sha(rb)},
        "ordem": ORDEM, "ordem_sha256": sha(o),
        "fala": FALA_LUZ,
        "o_pedido_tambem": "no mesmo arquivo, sobre a família de Lorentz e o estatuto da assinatura de Lorentz (o handoff da v419, pendência 5: “o texto do README é da custódia, com ele”)",
        "ordem_anterior": ORDEM_01, "ordem_anterior_sha256": sha(o1),
        "fala_anterior": o1.decode("utf-8").strip(),
        "teto_anterior_bytes": r13["teto_novo_bytes"],
        "teto_novo_bytes": 98304,
        "medida": medida(),
        "errata_ao_lado_do_registro_de_13dez": "o registro TETO_README_v2_13dez.json diz que 81.920 bytes é “o maior degrau de 16 KiB abaixo do corte medido”; o número corrige a frase: o maior é 98.304 (6 × 16.384), e 81.920 é o anterior. O registro de 13/12 fica como está.",
        "o_que": "O README da v419 recebe a seção da constante da luz e da assinatura de Lorentz, que o operador pediu, verbatim dos blocos públicos do handoff. Ela não cabe no teto de 81.920 bytes sem tirar o resumo do artigo selado. O teto passa a 98.304 bytes (96 KiB), o degrau seguinte de 16 KiB, ainda abaixo do corte medido de um leitor real.",
        "margem": ("no ensaio, a margem até o teto é de %s bytes (o README real da v419 só se mede depois do E03); se o README real passar do teto, "
                   "nem o resumo sai nem o teto sobe de novo: a medida vai à gerência, que diz o que sai (revisão de 23/12, item 5); o próximo acréscimo "
                   "pede decidir o que sai do README, porque um teto acima deste já não fica abaixo do corte medido"
                   % pt(98304 - len((ENSAIO / "README_com_a_parte.md").read_bytes()))),
        "onde_mudou": ["tools/custodia_g1/readme_pinado.py (TETO)", "tools/custodia_g1/espelho.py (TETO_README, a conferência do E08 e do E08B)"],
        "alcance": "Vale daqui em diante, até outra decisão dele. A guarda do bloco tirado pelo teto (E08) segue como está.",
    }


def main():
    kernel_confere()
    r = subprocess.run([sys.executable, "-X", "utf8", str(W / "gerar_parte_readme_luz_e_lorentz_v419.py")], capture_output=True, text=True,
                       encoding="utf-8", stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        parar("o gerador da parte recusou: " + (r.stdout + r.stderr)[-400:])
    print(r.stdout.strip())
    trocas = novos()
    D = decisao()
    db = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    diff = []
    for p, t in trocas:
        velho = p.read_text(encoding="utf-8")
        diff += list(difflib.unified_diff(velho.splitlines(True), t.splitlines(True), str(p), str(p) + " (novo)", n=1))
    (W / "DIFF_FONTES_README_v419.diff").write_text("".join(diff), encoding="utf-8")
    print("diff das fontes: %s (%d linhas) | decisão: %d B sha16 %s" % (W / "DIFF_FONTES_README_v419.diff", len(diff), len(db), sha(db)[:16]))
    if not APLICAR:
        print("MODO SECO: nada foi gravado (use --aplicar)")
        return 0
    if DEC.exists() and DEC.read_bytes() != db:
        parar("a decisão já existe e é diferente: %s" % DEC)
    for p, t in trocas:
        b = p.read_bytes()
        bak = p.with_name(p.name + ".bak_%s_readme_v419" % STAMP)
        bak.write_bytes(b)
        if bak.read_bytes() != b:
            parar("o backup não confere: %s" % bak)
        # AO LADO (23/12/2026 13h2x, claude-site-custodia): a primeira aplicação leu com read_text, que desfaz o CRLF, e regravou o espelho.py
        # (todo CRLF) em LF; refeito à parte nos bytes, com as duas trocas conferidas contra o backup (o espelho.py refeito tem sha16 dd36062a9e0625b5). Daqui em diante, o
        # fim de linha do arquivo original volta na gravação.
        nb = (t.replace("\n", "\r\n") if b"\r\n" in b else t).encode("utf-8")
        tmp = p.with_name(p.name + ".tmp")
        tmp.write_bytes(nb)
        if tmp.stat().st_size != len(nb):
            parar("temporário com tamanho errado: %s" % tmp)
        os.replace(tmp, p)
        print("trocado: %s (%d -> %d B; backup %s)" % (p, len(b), len(nb), bak.name))
    if not DEC.exists():
        tmp = DEC.with_name(DEC.name + ".tmp")
        tmp.write_bytes(db)
        os.replace(tmp, DEC)
        print("decisão gravada: %s sha16 %s" % (DEC, sha(db)[:16]))
    r = subprocess.run([sys.executable, "-X", "utf8", str(W / "gerar_parte_readme_luz_e_lorentz_v419.py"), "--saida", str(RP / "readme_partes")],
                       capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    print(r.stdout.strip(), r.stderr.strip()[-300:])
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
