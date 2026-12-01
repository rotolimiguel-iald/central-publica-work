# -*- coding: utf-8 -*-
"""A GUARDA DA SUBIDA DO SITE (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 8(b) da gerência c1, na forma final ratificada).
O passo `subir` da cadeia chama este invólucro no lugar do subir_site.py. Ele confere quatro condições e só então roda o
v3.0_bancada\\tools\\subir_site.py, com os mesmos argumentos e o mesmo cwd. Guarda que falha dá exit 2 e o subir_site.py NÃO é chamado; se a
guarda passa, o exit é o do subir_site.py.
  (i)   os relatórios do conferidor por dentro do um.acom (varredura_conferencia_por_dentro_um.acom_acom.json) e do site
        (varredura_conferencia_por_dentro_site_central.json), nesta pasta, existem, são do modo certo, estão aprovados e têm exit 0;
  (ii)  o alvo_sha256 do relatório do um.acom é o sha256 de central/um.acom no manifesto da subida (o montar copia o um.acom de estágio
        para v3.0\\central\\um.acom, e o gerar_manifesto o lista como central/um.acom; medido em 26/11/2026 nos manifestos de 19 e 21/11);
  (iii) o arvore.resumo_sha256 do relatório do site é igual ao resumo recalculado, por resumo_da_arvore (o mesmo algoritmo do conferidor
        por dentro), das entradas central/ do manifesto da subida, sem o prefixo: igualdade de CONTEÚDO, arquivo a arquivo;
  (iv)  o alvo do relatório do site (alvo_abs), resolvido, é C:\\IALD\\Site\\tgl\\v3.0\\central.
O gerar_manifesto.py lista, com o sha256, todo arquivo da base, salvo as exclusões dele (*.bak_*, *.tmp, LEIA-ME.md, CLAUDE.md, ...): um
arquivo de v3.0\\central que caia nelas fica fora do manifesto e a condição (iii) falha (falha fechado). Medido em 26/11/2026: nenhum dos
1101 arquivos de v3.0\\central cai nelas. Ficou a forma por conteúdo; a forma de reserva (data + número de arquivos) não foi usada.
Só lê. Os sha e os caminhos de central/ são públicos; nenhum valor de dado pessoal passa por aqui.
Uso (os argumentos do subir_site.py): subir_com_guarda.py --manifesto <MANIFESTO_SUBIDA.json> [os demais argumentos do subir_site.py]
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR do verificador E, casos 19 e 20): a guarda conferia o PRIMEIRO
--manifesto do argv e repassava o argv inteiro, mas o argparse do subir_site.py (action store, abreviações aceitas) fica com o ÚLTIMO, também
na forma abreviada (--manif): a guarda passava num manifesto e a subida usava outro, que ninguém conferiu. Agora o argv é interpretado pelo
MESMO ArgumentParser do subir_site.py, reconstruído por AST do próprio arquivo (interpretar_argv, parser_do_site; parse_known_args), e a guarda
confere o valor que ele usaria; mais de uma opção que o argparse mapearia para manifesto (--manifesto, --manifesto=, qualquer prefixo
abreviado) dá exit 2, e o argv que o argparse recusa, que traz argumento que ele não reconhece (o subir_site.py usa parse_args e recusaria),
que pede a ajuda ou que pede --restaurar (devolve ao ar um estado guardado, não sobe manifesto) também. Se o parser não puder ser
reconstruído do arquivo (o subir_site.py mudou de forma), a guarda para (exit 2): falha fechado.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; achado MENOR do verificador E2 do P0c, caso V41): a guarda lê do resultado do argparse
os nomes manifesto e restaurar. Se o subir_site.py declarar --manifesto ou --restaurar com dest=, ou qualquer opção com dest que aponte para esses
dois nomes, o parser_do_site recusa (a guarda não sabe mais de onde vem o valor) e o main sai com exit 2 e o motivo, sem chamar o subir_site.py;
antes, a forma com dest= dava AttributeError fora de qualquer try (exit 1, traceback) ou perdia a recusa do --restaurar em silêncio. O que se lê do
resultado do argparse e a própria chamada do interpretar_argv ficam dentro de try: nenhuma exceção sai da guarda como traceback e exit 1."""
import argparse
import ast
import contextlib
import hashlib
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

W = Path(__file__).resolve().parent
SUBIR_SITE = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\subir_site.py")
# AO LADO (27/11/2026, P0c): o arquivo de onde sai o ArgumentParser. É o mesmo SUBIR_SITE; fica numa constante própria, com o caminho por
# extenso, para que um teste possa trocar o SUBIR_SITE por um stub (que não tem parser) sem que a guarda deixe de ler o argparse verdadeiro.
PARSER_DO_SITE = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\subir_site.py")
CENTRAL = Path(r"C:\IALD\Site\tgl\v3.0\central")
REL_ACOM = "varredura_conferencia_por_dentro_um.acom_acom.json"
REL_SITE = "varredura_conferencia_por_dentro_site_central.json"
PREFIXO = "central/"
CAMINHO_ACOM = PREFIXO + "um.acom"
GUARDA_FALHOU = 2
SHA = re.compile(r"[0-9a-f]{64}")


def resumo_da_arvore(pares):
    """O resumo da árvore (§1.4 do brief do P0b; o mesmo algoritmo do conferidor por dentro e do relatório do site):
    sha256 de "\\n".join(sorted("caminho:sha256")), com o caminho POSIX relativo à raiz e o sha em hexadecimal minúsculo."""
    return hashlib.sha256("\n".join(sorted("%s:%s" % (c, s) for c, s in pares)).encode("utf-8")).hexdigest()


class _FormaDoSite(ValueError):
    """O subir_site.py mudou de forma de um jeito que a guarda reconhece e nomeia (P0d): a mensagem é fixa (sem caminho nem valor) e vai ao motivo."""


def _literal(no):
    """O valor literal de um nó do argparse do site (cadeia, número, booleano, None, lista ou tupla deles); os nomes int, str e float valem como
    os tipos. Qualquer outra coisa (chamada, nome, **kwargs) não se reconstrói por AST: ValueError, e a guarda para."""
    if isinstance(no, ast.Name) and no.id in ("int", "str", "float"):
        return {"int": int, "str": str, "float": float}[no.id]
    return ast.literal_eval(no)


def parser_do_site(caminho=None):
    """O ArgumentParser do subir_site.py, reconstruído do ARQUIVO por AST (sem executá-lo): na função main, a atribuição de argparse.ArgumentParser(...)
    e as chamadas .add_argument(...) que vêm logo depois, com argumentos literais. A opção --manifesto vira action='append' (e só ela, e só quando
    o arquivo a declara sem action), para CONTAR quantas vezes o argparse a mapeia; as abreviações, o prefixo e o resto são os do site.
    Levanta ValueError (ou OSError, SyntaxError) se o arquivo não tem essa forma."""
    caminho = Path(caminho or PARSER_DO_SITE)
    arv = ast.parse(caminho.read_text(encoding="utf-8"), filename=str(caminho))
    mains = [n for n in arv.body if isinstance(n, ast.FunctionDef) and n.name == "main"]
    if len(mains) != 1:
        raise ValueError("main")
    ap, nome, achou = None, None, False
    for st in mains[0].body:
        if ap is None:
            if (isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name) and isinstance(st.value, ast.Call)
                    and isinstance(st.value.func, ast.Attribute) and st.value.func.attr == "ArgumentParser"
                    and isinstance(st.value.func.value, ast.Name) and st.value.func.value.id == "argparse"):
                if any(k.arg is None for k in st.value.keywords):
                    raise ValueError("kwargs")
                ap = argparse.ArgumentParser(*[_literal(x) for x in st.value.args], **{k.arg: _literal(k.value) for k in st.value.keywords})
                nome = st.targets[0].id
            continue
        if not (isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and isinstance(st.value.func, ast.Attribute)
                and st.value.func.attr == "add_argument" and isinstance(st.value.func.value, ast.Name) and st.value.func.value.id == nome):
            break
        if any(k.arg is None for k in st.value.keywords):
            raise ValueError("kwargs")
        args = [_literal(x) for x in st.value.args]
        kw = {k.arg: _literal(k.value) for k in st.value.keywords}
        # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; achado MENOR do verificador E2 do P0c, caso V41): a guarda lê do resultado do
        # argparse os nomes manifesto e restaurar (os dests que o argparse dá a --manifesto e --restaurar quando não há dest=). Se o site passar a
        # declarar uma delas com dest=, ou declarar qualquer opção com dest que aponte para esses dois nomes, a guarda não sabe mais de onde vem
        # o valor: antes, AttributeError fora de qualquer try (exit 1, traceback) ou a recusa do --restaurar perdida em silêncio. Agora é
        # _FormaDoSite (ValueError), que o interpretar_argv devolve como motivo e o main como exit 2.
        if ("--manifesto" in args or "--restaurar" in args) and "dest" in kw:
            raise _FormaDoSite("--manifesto ou --restaurar declarada com dest=")
        if kw.get("dest") in ("manifesto", "restaurar"):
            raise _FormaDoSite("uma opção declarada com dest= que aponta para manifesto ou restaurar")
        if "--manifesto" in args:
            if "action" in kw or kw.get("nargs") is not None or kw.get("default") is not None:
                raise ValueError("--manifesto fora da forma simples")
            kw["action"] = "append"
            achou = True
        act = ap.add_argument(*args, **kw)
        # AO LADO (27/11/2026, claude-site-custodia, P0d2; MENOR do verificador E3 do P0d, ratificado pela gerência c1): o dest IMPLÍCITO
        # também. Com outra opção longa escrita antes (add_argument('--restore', '--restaurar')), o argparse dá o dest do primeiro nome, e a
        # guarda, que lê restaurar e manifesto, perderia a recusa do --restaurar em silêncio. A Action que o add_argument devolve tem de ter
        # o dest que a guarda lê; senão _FormaDoSite (exit 2).
        if "--restaurar" in args and act.dest != "restaurar":
            raise _FormaDoSite("--restaurar declarada com outro dest")
        if "--manifesto" in args and act.dest != "manifesto":
            raise _FormaDoSite("--manifesto declarada com outro dest")
    if ap is None or not achou:
        raise ValueError("parser sem --manifesto")
    return ap


def interpretar_argv(argv, caminho=None):
    """O argv, interpretado pelo MESMO argparse do subir_site.py (parser_do_site; parse_known_args). Devolve (valor, motivo): o --manifesto que o
    subir_site.py usaria e None; ou None e o motivo da recusa (sem --manifesto; mais de uma opção que mapeia para ele; o argparse recusa o argv
    ou pede a ajuda; o parser não se reconstrói do arquivo)."""
    try:
        ap = parser_do_site(caminho)
    except _FormaDoSite as ex:   # AO LADO (27/11/2026, P0d): a forma que a guarda reconhece e nomeia (dest=); mensagem fixa, sem caminho nem valor
        return None, "o subir_site.py mudou de forma (%s): a guarda não sabe o que ele usaria" % ex
    except Exception as ex:  # noqa: BLE001  AO LADO (27/11/2026, P0d): era (OSError, ValueError, SyntaxError, TypeError); o argparse também levanta ArgumentError (opção repetida) e outros
        return None, "o argparse do subir_site.py não se reconstrói do arquivo (%s): a guarda não sabe o que ele usaria" % type(ex).__name__
    try:
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            ns, resto = ap.parse_known_args(list(argv))
    except SystemExit:
        return None, "o argparse do subir_site.py recusa estes argumentos ou pede a ajuda"
    except Exception as ex:  # noqa: BLE001
        return None, "o argparse do subir_site.py falhou ao interpretar os argumentos (%s)" % type(ex).__name__
    # AO LADO (27/11/2026, P0d): o que se lê do resultado do argparse (ns.manifesto, ns.restaurar) fica DENTRO do mesmo try, com motivo e exit 2: antes,
    # um resultado sem o atributo esperado levantava AttributeError aqui, fora de qualquer try (exit 1, traceback).
    try:
        if resto:   # o subir_site.py usa parse_args: sobra de argumento que ele não reconhece = ele recusa (exit 2); a guarda também, sem chamá-lo
            return None, "há %d argumento(s) que o argparse do subir_site.py não reconhece (ele recusaria)" % len(resto)
        if getattr(ns, "restaurar", None):
            return None, "--restaurar devolve ao ar um estado guardado, não sobe um manifesto: ele não passa por esta guarda (rode o subir_site.py direto, por ordem do operador)"
        todos = ns.manifesto
        vals = [v for v in (todos or []) if v]
        if not vals:
            return None, "sem --manifesto, a guarda não confere"
        if len(todos) > 1:
            return None, "há %d opções que o argparse do subir_site.py mapeia para --manifesto (exata, --manifesto= ou abreviada): a guarda confere uma só" % len(
                todos)
        return vals[0], None
    except Exception as ex:  # noqa: BLE001
        return None, "o resultado do argparse do subir_site.py não tem a forma que a guarda lê (%s): a guarda não sabe o que ele usaria" % type(ex).__name__


def manifesto_do_argv(argv):
    """O --manifesto que o subir_site.py usaria com estes argumentos (interpretar_argv), ou None."""
    return interpretar_argv(argv)[0]


def _ler_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def conferir_guardas(manifesto, w=W, central=CENTRAL):
    """As quatro condições. Devolve (falhas, linhas): falhas vazias = a guarda passa. Só lê."""
    falhas, linhas, rels = [], [], {}
    # (i) os dois relatórios
    for chave, nome, modo in (("um.acom", REL_ACOM, "um.acom"), ("site", REL_SITE, "site")):
        try:
            d = _ler_json(w / nome)
        except (OSError, ValueError) as ex:
            falhas.append("(i) o relatório %s está ausente ou não abre (%s)" % (nome, type(ex).__name__))
            continue
        if not isinstance(d, dict):
            falhas.append("(i) o relatório %s não é um objeto JSON" % nome)
            continue
        if d.get("modo") != modo or d.get("aprovado") is not True or type(d.get("exit")) is not int or d.get("exit") != 0:
            falhas.append("(i) o relatório %s não é do modo %s aprovado com exit 0 (modo %r, aprovado %r, exit %r)" % (
                nome, modo, d.get("modo"), d.get("aprovado"), d.get("exit")))
        else:
            linhas.append("(i) ok: %s aprovado, exit 0" % nome)
        rels[chave] = d
    # o manifesto da subida: as entradas central/, sem o prefixo
    try:
        man = _ler_json(manifesto)
        arquivos = man["arquivos"]
        if not isinstance(arquivos, list):
            raise TypeError("arquivos")
    except (OSError, ValueError, KeyError, TypeError) as ex:
        falhas.append("o manifesto da subida não abre ou não traz a lista arquivos (%s)" % type(ex).__name__)
        return falhas, linhas
    cen, ruins, repetidos = {}, 0, 0
    for r in arquivos:
        c = r.get("caminho") if isinstance(r, dict) else None
        s = r.get("sha256") if isinstance(r, dict) else None
        if not isinstance(c, str) or not isinstance(s, str) or not SHA.fullmatch(s):
            ruins += 1
            continue
        if c.startswith(PREFIXO):
            k = c[len(PREFIXO):]
            repetidos += 1 if k in cen else 0
            cen[k] = s
    if ruins or repetidos:
        falhas.append("o manifesto da subida tem %d entrada(s) sem caminho/sha256 válido e %d caminho(s) repetido(s) sob central/" % (
            ruins, repetidos))
    # (ii) o um.acom conferido é o que sobe
    ra = rels.get("um.acom")
    if ra is not None:
        alvo, s_man = ra.get("alvo_sha256"), cen.get(CAMINHO_ACOM[len(PREFIXO):])
        if s_man is None:
            falhas.append("(ii) o manifesto da subida não lista %s" % CAMINHO_ACOM)
        elif alvo != s_man:
            falhas.append("(ii) o alvo_sha256 do relatório do um.acom (%s) não é o sha256 de %s no manifesto (%s)" % (
                str(alvo)[:16], CAMINHO_ACOM, s_man[:16]))
        else:
            linhas.append("(ii) ok: o um.acom conferido é o %s do manifesto (%s)" % (CAMINHO_ACOM, s_man[:16]))
    # (iii) e (iv) o site conferido é o que sobe
    rs = rels.get("site")
    if rs is not None:
        arv = rs.get("arvore") if isinstance(rs.get("arvore"), dict) else {}
        h_rel, h_man = arv.get("resumo_sha256"), resumo_da_arvore(cen.items())
        if h_rel != h_man:
            diag = "manifesto: %d arquivo(s) sob central/; relatório: %r" % (len(cen), arv.get("n_arquivos"))
            lst = arv.get("arquivos")
            if isinstance(lst, list):
                rp = {x.get("caminho"): x.get("sha256") for x in lst if isinstance(x, dict)}
                exc = {e.get("caminho") for e in (man.get("excluidos") or []) if isinstance(e, dict)}
                so_r = set(rp) - set(cen)
                diag += "; só no manifesto %d, só no relatório %d (%d nas exclusões do gerar_manifesto), sha diferente %d" % (
                    len(set(cen) - set(rp)), len(so_r), sum(1 for k in so_r if PREFIXO + str(k) in exc),
                    sum(1 for k in cen if k in rp and rp[k] != cen[k]))
                if len(rp) == arv.get("n_arquivos"):
                    diag += "; a lista do relatório recalculada por este algoritmo %s o resumo dele" % (
                        "dá" if resumo_da_arvore(rp.items()) == h_rel else "NÃO dá (algoritmos divergentes?)")
            falhas.append("(iii) o resumo da árvore do relatório do site (%s) não é o das entradas central/ do manifesto (%s): %s" % (
                str(h_rel)[:16], h_man[:16], diag))
        else:
            linhas.append("(iii) ok: o resumo da árvore do relatório do site é o das %d entradas central/ do manifesto (%s)" % (
                len(cen), h_man[:16]))
        alvo_abs = rs.get("alvo_abs")
        try:
            ok4 = isinstance(alvo_abs, str) and bool(alvo_abs) and \
                os.path.normcase(str(Path(alvo_abs).resolve())) == os.path.normcase(str(Path(central).resolve()))
        except (OSError, ValueError):
            ok4 = False
        if not ok4:
            falhas.append("(iv) o alvo do relatório do site (%r) não é %s" % (alvo_abs, central))
        else:
            linhas.append("(iv) ok: o relatório do site conferiu %s" % central)
    return falhas, linhas


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    # AO LADO (27/11/2026, P0c): era manifesto_do_argv(argv), o 1º --manifesto do argv
    # AO LADO (27/11/2026, P0d): a chamada fica dentro de um try, com motivo (só o tipo) e exit 2: nenhuma exceção sai daqui como traceback e exit 1
    try:
        man, motivo = interpretar_argv(argv)
    except Exception as ex:  # noqa: BLE001
        man, motivo = None, "falha inesperada ao interpretar os argumentos (%s)" % type(ex).__name__
    if not man:
        print("guarda da subida: %s — o subir_site.py NÃO foi chamado (exit 2)" % motivo)
        return GUARDA_FALHOU
    try:
        falhas, linhas = conferir_guardas(Path(man))
    except Exception as ex:  # noqa: BLE001
        print("guarda da subida: falha inesperada (%s) — o subir_site.py NÃO foi chamado (exit 2)" % type(ex).__name__)
        return GUARDA_FALHOU
    for ln in linhas:
        print("  " + ln)
    for f in falhas:
        print("  FALHOU %s" % f)
    if falhas:
        print("guarda da subida: %d condição(ões) não conferem — o subir_site.py NÃO foi chamado (exit 2)" % len(falhas))
        return GUARDA_FALHOU
    print("guarda da subida: as quatro condições conferem — chamando o subir_site.py com os mesmos argumentos e o mesmo cwd")
    sys.stdout.flush()
    try:
        return subprocess.run([sys.executable, "-X", "utf8", str(SUBIR_SITE)] + list(argv), cwd=os.getcwd()).returncode
    except OSError as ex:
        print("guarda da subida: o subir_site.py não rodou (%s)" % type(ex).__name__)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
