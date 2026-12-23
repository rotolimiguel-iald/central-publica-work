"""Ajusta a cópia v418 do roteiro publicar_zenodo (17/12/2026, claude-site-custodia), em três pontos medidos:
1. o gerador do ESTADO deixa de ser só acréscimo nesta versão: além da nota (+2), a linha da citação do depósito ganha «(Version NNN)»
   (lição 11 da v417; as duas linhas trocadas). A checagem aceita exatamente isso: as linhas removidas são as duas da citação antiga e as
   adicionadas trazem a citação nova; qualquer outra remoção segue recusada.
2. a mensagem do commit diz que o depósito tem o artigo EN em texto e que o PDF EN selado não está no registro (15 arquivos, 13 do Nós).
3. a mensagem do commit diz a troca da citação.
Trocas exatas e contadas; recusa se alguma não tiver exatamente uma ocorrência."""
import sys
from pathlib import Path

P = Path(__file__).resolve().parent / "publicar_zenodo_v418.py"

A1 = '''_ns = subprocess.run(["git", "-C", str(TB), "diff", "--cached", "--numstat", "--", "tools/gerar_estado_atual.py"], capture_output=True, text=True).stdout.split()
assert len(_ns) == 3 and _ns[1] == "0" and int(_ns[0]) > 0, ("o gerador do ESTADO não está no índice como só acréscimo", _ns)
GER_MAIS = int(_ns[0])
'''
D1 = '''_ns = subprocess.run(["git", "-C", str(TB), "diff", "--cached", "--numstat", "--", "tools/gerar_estado_atual.py"], capture_output=True, text=True).stdout.split()
# AO LADO (17/12/2026, v418): além da nota (só acréscimo), a citação do depósito ganha «(Version NNN)» nas duas linhas que a escrevem
# (lição 11 da v417). Aceita-se exatamente isso: as linhas removidas são as duas da citação antiga; as adicionadas, as duas novas e a nota.
_dif = subprocess.run(["git", "-C", str(TB), "diff", "--cached", "-U0", "--", "tools/gerar_estado_atual.py"], capture_output=True, text=True,
                      encoding="utf-8").stdout.splitlines()
_menos = [x[1:] for x in _dif if x.startswith("-") and not x.startswith("---")]
_mais = [x[1:] for x in _dif if x.startswith("+") and not x.startswith("+++")]
assert len(_ns) == 3 and _ns[1] == str(len(_menos)) == "2", ("o gerador do ESTADO mudou além do esperado", _ns)
assert all("Um: Absoluto [Dataset]" in x for x in _menos), ("removida linha que não é a da citação antiga", _menos)
assert sum("Um: Absoluto (Version %s) [Dataset]" in x for x in _mais) == 2, ("as duas linhas da citação nova não estão no índice", _mais)
GER_MAIS = int(_ns[0]) - 2
'''
A2 = "os artigos PT/EN, a forma canonica"
D2 = "os artigos PT/EN (o EN em texto; o PDF EN selado nao esta no registro), a forma canonica"
A3 = "tools/gerar_estado_atual.py, +%d linhas), portas,"
D3 = "tools/gerar_estado_atual.py, +%d linhas; a citacao do deposito no ESTADO passa a trazer (Version NNN), duas linhas trocadas), portas,"


def main():
    b = P.read_bytes()
    t = b.decode("utf-8")
    crlf = "\r\n" in t
    t = t.replace("\r\n", "\n")
    for a, d in ((A1, D1), (A2, D2), (A3, D3)):
        n = t.count(a)
        if n != 1:
            print("RECUSA: %d ocorrências de %r" % (n, a[:60]))
            return 2
        t = t.replace(a, d)
    out = t.replace("\n", "\r\n") if crlf else t
    compile(out, str(P), "exec")
    P.with_name(P.name + ".antes_do_ajuste").write_bytes(b)
    P.write_bytes(out.encode("utf-8"))
    print("ajustado:", P.name, len(b), "->", len(out.encode("utf-8")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
