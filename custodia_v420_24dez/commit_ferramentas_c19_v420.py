# -*- coding: utf-8 -*-
r"""O commit de ferramentas da custódia da v420: o remendo do C19 (Torre/JEV), só tools/custodia_g1/quadro.py, depois da leitura do diff
inteiro pela gerência c1. Confere o blob, o sha, o HEAD e o diff; monta a mensagem com os hashes lidos dos arquivos.
Sem --aplicar: só mostra. Com --aplicar: commit por caminho (só esse arquivo) e push para origin main; nada mais é tocado."""
import hashlib
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
W19 = CEN / "work" / "custodia_v419_23dez"
W = CEN / "work" / "custodia_v420_24dez"
ALVO = "tools/custodia_g1/quadro.py"
BLOB = "8434e97e8"          # o blob que a gerência c1 citou na leitura do diff inteiro (24/12)
SHA16 = "bf8fe40ac9cf1c5f"  # o r3, lido do arquivo em 23/12 (ACOM revisão 49)
HEAD_BASE = "567561988"     # o commit de ferramentas da v419: a base do diff


def git(*a, check=True):
    r = subprocess.run(["git", *a], cwd=str(CEN), capture_output=True)
    if check and r.returncode != 0:
        raise SystemExit("PARAR: git %s falhou (%d): %s" % (" ".join(a), r.returncode, r.stderr.decode("utf-8", "replace")[:500]))
    return r.stdout


def sha(p, n=64):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:n]


def main():
    q = CEN / ALVO
    blob = git("hash-object", ALVO).decode().strip()
    if not blob.startswith(BLOB) or sha(q, 16) != SHA16:
        raise SystemExit("PARAR: o quadro.py não é o do r3 lido pela c1 (blob %s, sha16 %s)" % (blob[:12], sha(q, 16)))
    head = git("rev-parse", "HEAD").decode().strip()
    if not head.startswith(HEAD_BASE) or git("rev-parse", "origin/main").decode().strip() != head:
        raise SystemExit("PARAR: o HEAD (%s) não é a base do diff ou não está em dia com origin/main" % head[:12])
    if git("diff", "--cached", "--name-only").decode().strip():
        print("aviso: há mudanças no índice de outra origem; o commit por caminho não as leva:",
              git("diff", "--cached", "--name-only").decode().split())
    diff_agora = git("diff", "--", ALVO)
    patch = W19 / "DIFF_C19_TORRE_JEV_quadro_py_r3.patch"
    recibo = W19 / "RECIBO_TORRE_REGENERADA_v419.json"
    teste = W19 / "teste_remendo_c19_torre_jev.py"
    for p in (patch, recibo, teste):
        if not p.is_file():
            raise SystemExit("PARAR: falta %s" % p)
    igual = hashlib.sha256(diff_agora).hexdigest() == sha(patch)
    num = git("diff", "--numstat", "--", ALVO).decode().split()
    msg = (
        "ferramentas(24/12): a custodia da v420 - o C19 regenera a Torre quando o contrato da versao foi gerado antes do contrato do JEV\n"
        "\n"
        "- tools/custodia_g1/quadro.py: torre_regenerar_se_so_o_jev, chamada pelo C19 antes do remedir. O caso da v419 (23/12): o C19 da\n"
        "  rodada de publicacao gerou TORRE_v419.json as 17:00, antes de existir o contrato do JEV da versao (22:08); a rodada seguinte\n"
        "  parou com dois DEFASADO da Torre, e a custodia regenerou a Torre a mao (work/custodia_v419_23dez/RECIBO_TORRE_REGENERADA_v419.json,\n"
        "  sha16 %s). Agora, se o contrato da versao nao pina o JEV (os dois pinos em null), o C19 roda o torre.py medir como ensaio e so\n"
        "  regenera (torre.py gerar) quando a medida e deste ensaio (medido_em nao anterior ao inicio dele), sem FALHA, com codigo 0 ou 1,\n"
        "  e os pinos mudados sao exatamente jev.contrato.sha256 e jev.release; depois confere que o contrato novo pina o JEV da versao\n"
        "  pelo sha256 do arquivo, e para se nao pinar. Em qualquer outro caso a Torre fica como esta, e o motivo (com o codigo do medir)\n"
        "  vai para os detalhes da parada; o resultado vai em saida[\"torre_jev\"]. Contrato que ja pina o JEV: nada muda, nenhuma chamada.\n"
        "- Teste: work/custodia_v419_23dez/teste_remendo_c19_torre_jev.py (sha16 %s), 10 casos em Torres sinteticas com um rodar falso,\n"
        "  10 de 10; na Torre real da v419 a funcao devolve None, sem chamada.\n"
        "Diff: work/custodia_v419_23dez/DIFF_C19_TORRE_JEV_quadro_py_r3.patch (sha16 %s; +%s -%s). Lido pela gerencia c1 em tres rodadas,\n"
        "por mensagem entre sessoes: o r1 e o r2 em 23/12, e o diff inteiro do r3 em 24/12 (blob %s), sem achado que bloqueie; construtor\n"
        "diferente do revisor. Fim de linha CRLF preservado.\n"
        "Nenhuma destas mudancas move o gate.\n"
        "\n"
        "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
    ) % (sha(recibo, 16), sha(teste, 16), sha(patch, 16), num[0], num[1], blob[:9])
    print("blob %s | sha16 %s | HEAD %s = origin/main | diff de agora == patch do r3: %s | numstat %s" % (blob[:12], sha(q, 16), head[:9], igual, num[:2]))
    print("-" * 60)
    print(msg)
    if not igual:
        print("aviso: o patch do r3 não é byte a byte o git diff de agora (o conteúdo conferido é o blob acima)")
    if "--aplicar" not in sys.argv:
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    mp = W / "MENSAGEM_COMMIT_FERRAMENTAS_C19_v420.txt"
    if mp.exists():
        raise SystemExit("PARAR: %s já existe" % mp)
    mp.write_bytes(msg.encode("utf-8"))
    git("commit", "-F", str(mp), "--", ALVO)
    st = git("show", "--stat", "--format=%H", "HEAD").decode()
    linhas = [l for l in st.splitlines() if "|" in l]
    if len(linhas) != 1 or ALVO not in linhas[0]:
        raise SystemExit("PARAR: o commit não é só do %s: %s (o push NÃO foi feito)" % (ALVO, linhas))
    novo = st.splitlines()[0].strip()
    print("commit %s: %s" % (novo[:12], linhas[0].strip()))
    r = subprocess.run(["git", "push", "origin", "main"], cwd=str(CEN), capture_output=True)
    print("push rc %d: %s %s" % (r.returncode, r.stdout.decode("utf-8", "replace")[-300:], r.stderr.decode("utf-8", "replace")[-300:]))
    if r.returncode != 0:
        return 1
    remoto = git("ls-remote", "origin", "refs/heads/main").decode().split()[0]
    print("origin/main no remoto: %s (%s)" % (remoto[:12], "igual ao commit" if remoto == novo else "DIFERENTE"))
    return 0 if remoto == novo else 1


if __name__ == "__main__":
    sys.exit(main())
