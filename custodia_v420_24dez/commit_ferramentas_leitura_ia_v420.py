# -*- coding: utf-8 -*-
r"""O commit de ferramentas da custódia da v420: o remendo do leitura_ia.py (a pasta que a geração já não produz sai inteira, com as portas),
só tools/custodia_g1/leitura_ia.py, depois da leitura do diff pela gerência c1 (24/12). Confere a base no HEAD, o sha do arquivo lido pela c1,
o diff (refeito por difflib, como o remendo o gravou) e o teste; monta a mensagem com os números lidos dos arquivos.
Sem --aplicar: só mostra. Com --aplicar: commit por caminho (só esse arquivo) e push para origin main; nada mais é tocado."""
import difflib
import hashlib
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v420_24dez"
ESP = Path(r"C:\IALD\Artigo\the_boundary")
ALVO = "tools/custodia_g1/leitura_ia.py"
BASE16 = "3769bfaa216653f5"   # o leitura_ia.py antes do remendo (no HEAD)
SHA16 = "d87d292b0bd8cbc4"    # o remendado, conferido no disco pela gerência c1 (24/12)
HEAD_BASE = "8b125afc8"       # o commit de ferramentas do C19 (24/12)


def git(*a, cwd=CEN, check=True):
    r = subprocess.run(["git", *a], cwd=str(cwd), capture_output=True)
    if check and r.returncode != 0:
        raise SystemExit("PARAR: git %s falhou (%d): %s" % (" ".join(a), r.returncode, r.stderr.decode("utf-8", "replace")[:500]))
    return r.stdout


def sha(b, n=64):
    return hashlib.sha256(b).hexdigest()[:n]


def shaf(p, n=64):
    return sha(Path(p).read_bytes(), n)


def main():
    novo = (CEN / ALVO).read_bytes()
    base = git("show", "HEAD:" + ALVO)
    if sha(base, 16) != BASE16 or sha(novo, 16) != SHA16:
        raise SystemExit("PARAR: base no HEAD (%s) ou arquivo no disco (%s) não são os lidos pela c1" % (sha(base, 16), sha(novo, 16)))
    head = git("rev-parse", "HEAD").decode().strip()
    if not head.startswith(HEAD_BASE) or git("rev-parse", "origin/main").decode().strip() != head:
        raise SystemExit("PARAR: o HEAD (%s) não é a base ou não está em dia com origin/main" % head[:12])
    if b"\r\n" in novo or b"\r\n" in base:
        raise SystemExit("PARAR: CRLF onde se esperava LF")
    if git("diff", "--cached", "--name-only").decode().strip():
        print("aviso: há mudanças no índice de outra origem; o commit por caminho não as leva:",
              git("diff", "--cached", "--name-only").decode().split())
    patch = W / "DIFF_LEITURA_IA_PASTA_INTEIRA.patch"
    teste = W / "teste_leitura_ia_pasta_inteira.py"
    e09a, e09b = W / "verificar_portas_E09.log", W / "verificar_portas_E09_r2.log"
    for p in (patch, teste, e09a, e09b):
        if not p.is_file():
            raise SystemExit("PARAR: falta %s" % p)
    refeito = "".join(difflib.unified_diff(base.decode("utf-8").splitlines(True), novo.decode("utf-8").splitlines(True),
                                           "a/" + ALVO, "b/" + ALVO, n=3)).encode("utf-8")
    if refeito != patch.read_bytes():
        raise SystemExit("PARAR: o diff refeito do HEAD para o disco não é o patch que a c1 leu")
    num = git("diff", "--numstat", "--", ALVO).decode().split()
    # o teste, de novo, nos dois arquivos (pasta temporária; nada fora dela é tocado)
    tb = W / "_base_leitura_ia_para_teste.py"
    tb.write_bytes(base)
    try:
        r_n = subprocess.run([sys.executable, "-X", "utf8", str(teste), str(CEN / ALVO)], capture_output=True, text=True, encoding="utf-8")
        r_b = subprocess.run([sys.executable, "-X", "utf8", str(teste), str(tb)], capture_output=True, text=True, encoding="utf-8")
    finally:
        tb.unlink()
    placar = lambda s: (re.findall(r"(\d+)\s*(?:de|/)\s*(\d+)", s) or [("?", "?")])[-1]
    pn, pb = placar(r_n.stdout), placar(r_b.stdout)
    if pn[0] != pn[1] or pn[0] == "?":
        raise SystemExit("PARAR: o teste no arquivo remendado não passou inteiro: %s\n%s" % (pn, r_n.stdout[-800:]))
    erros = lambda p: re.search(r"ERROS \.+ (\d+)", p.read_text(encoding="utf-8")).group(1)
    ea, eb = erros(e09a), erros(e09b)
    if eb != "0" or "TODAS AS PORTAS RESOLVEM" not in e09b.read_text(encoding="utf-8"):
        raise SystemExit("PARAR: o E09 da segunda rodada não diz ERROS 0 e TODAS AS PORTAS RESOLVEM")
    t419, t420 = (ESP / "TEXTO_PUBLICO_v419.md").stat().st_size, (ESP / "TEXTO_PUBLICO_v420.md").stat().st_size
    br = lambda x: "{:,}".format(x).replace(",", ".")
    msg = (
        "ferramentas(24/12): a custodia da v420 - o leitura_ia tira inteira, com as portas, a pasta que a geracao ja nao produz\n"
        "\n"
        "- tools/custodia_g1/leitura_ia.py: em escrever(), depois do laco que apaga os arquivos velhos, a pasta que nenhuma saida viva\n"
        "  ocupa e que ficou so com PORTA.md e PORTA.json, ou vazia, sai inteira, da mais funda para a mais rasa. Pasta com arquivo vivo\n"
        "  ou com subpasta nao e tocada. O caso da v420 (24/12): o TEXTO_PUBLICO_v420.md deixou de ser cortado em partes (%s B; o da\n"
        "  v419 tem %s B); o escrever() apagou as partes de LEITURA/textos/texto_publico/ mas deixou as duas portas, que ainda\n"
        "  listavam as partes, e o E09 (verificar_portas) parou com %s erros. Com o remendo, a pasta saiu inteira, e o E09 deu ERROS %s\n"
        "  e TODAS AS PORTAS RESOLVEM (work/custodia_v420_24dez/verificar_portas_E09_r2.log, sha16 %s).\n"
        "- Teste: work/custodia_v420_24dez/teste_leitura_ia_pasta_inteira.py (sha16 %s), casos sinteticos numa pasta temporaria;\n"
        "  o arquivo remendado passa %s de %s, a base %s de %s.\n"
        "Diff: work/custodia_v420_24dez/DIFF_LEITURA_IA_PASTA_INTEIRA.patch (sha16 %s; +%s -%s). Lido pela gerencia c1 em 24/12, por\n"
        "mensagem entre sessoes, sem achado que bloqueie; construtor diferente do revisor. Fim de linha LF preservado.\n"
        "Nenhuma destas mudancas move o gate.\n"
        "\n"
        "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
    ) % (br(t420), br(t419), ea, eb, shaf(e09b, 16), shaf(teste, 16), pn[0], pn[1], pb[0], pb[1], shaf(patch, 16), num[0], num[1])
    print("base %s | disco %s | HEAD %s = origin/main | diff refeito == patch lido pela c1 | numstat %s | teste %s/%s (base %s/%s)" % (
        sha(base, 16), sha(novo, 16), head[:9], num[:2], pn[0], pn[1], pb[0], pb[1]))
    print("-" * 60)
    print(msg)
    if "--aplicar" not in sys.argv:
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    mp = W / "MENSAGEM_COMMIT_FERRAMENTAS_LEITURA_IA_v420.txt"
    if mp.exists():
        raise SystemExit("PARAR: %s já existe" % mp)
    mp.write_bytes(msg.encode("utf-8"))
    git("commit", "-F", str(mp), "--", ALVO)
    st = git("show", "--stat", "--format=%H", "HEAD").decode()
    linhas = [l for l in st.splitlines() if "|" in l]
    if len(linhas) != 1 or ALVO not in linhas[0]:
        raise SystemExit("PARAR: o commit não é só do %s: %s (o push NÃO foi feito)" % (ALVO, linhas))
    novo_c = st.splitlines()[0].strip()
    print("commit %s: %s" % (novo_c[:12], linhas[0].strip()))
    r = subprocess.run(["git", "push", "origin", "main"], cwd=str(CEN), capture_output=True)
    print("push rc %d: %s %s" % (r.returncode, r.stdout.decode("utf-8", "replace")[-300:], r.stderr.decode("utf-8", "replace")[-300:]))
    if r.returncode != 0:
        return 1
    remoto = git("ls-remote", "origin", "refs/heads/main").decode().split()[0]
    print("origin/main no remoto: %s (%s)" % (remoto[:12], "igual ao commit" if remoto == novo_c else "DIFERENTE"))
    return 0 if remoto == novo_c else 1


if __name__ == "__main__":
    sys.exit(main())
