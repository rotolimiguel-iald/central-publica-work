# -*- coding: utf-8 -*-
"""conferir_proposta_comentarios_v418.py -- confere PROPOSTA_TROCAS_COMENTARIOS_v418.json contra as formas de limpas\\.
Nao escreve nada: so le limpas\\, integradas\\, trocas_v418.json e a proposta.
Para cada troca [velho, novo(, vezes)] de cada modulo:
  1. o velho (espaco em branco flexivel: re.escape de cada pedaco, separados por \\s+) ocorre EXATAMENTE `vezes` vez(es) (1 se nao dito) no arquivo
     inteiro e o mesmo numero de vezes DENTRO de segmentos de comentario (nenhuma ocorrencia toca codigo nem atravessa segmento);
  2. aplicadas todas as trocas, na ordem, segmento a segmento (como o montador), cada uma aplica o numero esperado de vezes;
  3. o codigo fora dos comentarios fica identico (byte a byte) e a estrutura de segmentos (tipo e numero) nao muda;
  4. o portao do montador (GATE, AUTOR) nao ganha acerto novo nos comentarios;
  5. simulando o montador inteiro sobre integradas\\ (REGRAS + tabela de trocas_v418.json + as da proposta, nessa ordem) sai o mesmo texto de 3.
As duvidas: cada trecho tem de ocorrer na limpa (e, informativo, depois das trocas).
Ao fim lista por contagem o que ainda sobra dos padroes 1 a 3 (atribuicao de fala, conversa, datas e marcas de processo), depois das trocas.
usage: C:\\Python314\\python.exe -I -B -X utf8 conferir_proposta_comentarios_v418.py [--residuo-detalhe]"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN, INT = os.path.join(HERE, "limpas", "TGLExt"), os.path.join(HERE, "integradas", "TGLExt")
PROP = os.path.join(HERE, "PROPOSTA_TROCAS_COMENTARIOS_v418.json")
TAB = os.path.join(HERE, "trocas_v418.json")

# ---- copia fiel do montador (linhas 36-65 e 67-107 de montar_prs_v418.py): so leitura, nada importado dele -------------------------------
QUEM = r"(?:oficina|operador|kimi|claude|chatgpt|bancada|ger[eê]ncia|codex|candidat[oa]s?|m[oó]dulo candidato)"
DATA = r"\d{1,2}/\d{1,2}/\d{4}"
def _fala_vira_leitura(m):
    return "Leitura [ONTO]: " + m.group(1).replace("«", "").replace("»", "")
REGRAS = [
    ("rodape_de_origem_em_linha", re.compile(r"^--\s*(?:Rodada\b.*\boficina local\b.*|só os imports foram trocados pelos módulos verdadeiros do kernel e do PR \d\.)\s*$"), "--"),
    ("colchete_de_origem", re.compile(r"\[TGLExt — candidat[oa] v418;[^\]]*\]\n?", re.S), ""),
    ("paragrafo_com_secao_e_fala", re.compile(r"\((§\d+); fala do operador de %s: «.*?»\)" % DATA, re.S), lambda m: "(%s)" % m.group(1)),
    ("fala_do_operador_vira_leitura", re.compile(r"(?:Fala|Palavras) do operador(?:[ \t]*\(%s\))?(?:,[^:«\n]*)?[ \t]*:\s*((?:«.*?»(?:\s*;\s*)?)+)" % DATA, re.S), _fala_vira_leitura),
    ("definicao_do_operador", re.compile(r"Definição\s+do\s+operador(?:\s*\(%s\))?\s*:" % DATA), "Definição:"),
    ("parentetico_palavras_do_operador", re.compile(r"[ \t]*\(palavras do operador, \d{1,2}/\d{1,2}(?:/\d{4})?\)"), ""),
    ("titulo_candidato_v418", re.compile(r"[ \t]*\(candidat[oa] v418(?:,[^)\n]*)?\)", re.I), ""),
    ("provada_no_pr", re.compile(r"provada no PR \d, "), "provada em "),
    ("virgula_pr_fecha", re.compile(r", PR \d\)"), ")"),
    ("parentetico_de_assinatura_ou_data", re.compile(r"[ \t]*\((?:%s(?:[ \t]+e[ \t]+%s)?,[ \t]*)?%s\)" % (QUEM, QUEM, DATA), re.I), ""),
    ("marca_de_versao_depois_do_titulo", re.compile(r"[ \t]*\(v418\)"), ""),
    ("parentetico_candidato", re.compile(r"[ \t]*\(candidat[oa]\)", re.I), ""),
]
GATE = re.compile(
    r"\bKimi\b|\bGemini\b|\bCodex\b|\bClaude\b|ChatGPT|ger[eê]ncia|\boficina\b|NOTA D[OA]\b|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|\brevisor|revis[aã]o de terceiro|"
    r"\bORDEM[- ]?\d|\bOrdem\d|\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|checkpoint|preflight|\bhandler\b|baseline|\brecibo|\breceipt|"
    r"\bbancada\b|\bbench\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b20\d\d-\d\d-\d\d\b|como enviad|candidat|handoff|pr[eé]-produ[cç][aã]o|pacote do|toolchain|CI verde|"
    r"n[aã]o compil|ainda n[aã]o selad|\bcommit\b|pull request|\bPR \d|\brodada\b|\bthread\b", re.I)
ISENTO = re.compile(r"`(?:TGL\.V41\d|TGLExt)(?:\.[A-Za-z0-9_]+)*`|`[A-Za-z0-9_.]*418[A-Za-z0-9_.]*`")
AUTOR = re.compile(r"\(operador\)|\b(?:do|pelo|ao)\s+operador\b(?!\s+(?:linear|LINEAR|modular|nulo|idempotente|cont[ií]nuo|de |`|n[aã]o limitado|em |que |positivo|auto|limitado|unit[aá]rio|antilinear|antiunit))|"
                   r"\bOperador\b(?! de [Cc]onsci)|\boperador[ \t]*:")


def segmentos(src):
    out, i, n, buf = [], 0, len(src), []
    in_str = False
    while i < n:
        c = src[i]
        if in_str:
            buf.append(c)
            if c == "\\" and i + 1 < n:
                buf.append(src[i + 1]); i += 2; continue
            if c == '"':
                in_str = False
            i += 1; continue
        if src.startswith("/-", i):
            if buf:
                out.append(("code", "".join(buf))); buf = []
            j, depth = i + 2, 1
            while j < n and depth:
                if src.startswith("/-", j):
                    depth += 1; j += 2
                elif src.startswith("-/", j):
                    depth -= 1; j += 2
                else:
                    j += 1
            assert depth == 0, "unbalanced block comment"
            out.append(("block", src[i:j])); i = j; continue
        if src.startswith("--", i):
            if buf:
                out.append(("code", "".join(buf))); buf = []
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(("line", src[i:j])); i = j; continue
        if c == '"':
            in_str = True
        buf.append(c); i += 1
    if buf:
        out.append(("code", "".join(buf)))
    return out


strip = lambda src: "".join(t for k, t in segmentos(src) if k == "code")   # noqa: E731
flex = lambda de: re.compile(r"\s+".join(re.escape(x) for x in de.split()))   # noqa: E731
rd = lambda p: open(p, "rb").read().decode("utf-8")   # noqa: E731


def caminho(raiz, mod):
    return os.path.join(raiz, *mod.split(".")) + ".lean"


def aplicar(src, trocas, com_regras=False):
    """segment by segment, in the order of the table, as the assembler does; returns text and how many times each swap applied"""
    rx = [(flex(t[0]), t[1], (t[2] if len(t) > 2 else 1)) for t in trocas]
    feitas, out = [0] * len(rx), []
    for kind, t in segmentos(src):
        if kind == "code":
            out.append(t); continue
        u = t
        if com_regras:
            for _rn, r, para in REGRAS:
                u = r.sub(para, u)
        for i, (r, para, _v) in enumerate(rx):
            u, c = r.subn(lambda m, para=para: para, u)
            feitas[i] += c
        out.append(u)
    return "".join(out), feitas


SEM_ESPACO_NO_FIM = lambda s: re.sub(r"(?m)[ \t]+$", "", s)   # noqa: E731

# ---- o que se procura (a lista do que resta, depois das trocas) --------------------------------------------------------------------
PADROES = [
    ("1 fala: rotulo de autoria (Palavras/Formulacao/Condicao/... do autor|operador|coordenador)", r"(?:Palavras|Fala|Formulação|Condição|Resposta|Leitura|Definição)\s+(?:do|da)\s+(?:autor|operador|coordenador)"),
    ("1 fala: «o autor», «do autor»", r"\b[Oo]\s+autor\b|\bdo\s+autor\b"),
    ("1 fala: [INPUT] com aspas angulares", r"\[INPUT\][ \t]*«"),
    ("1 fala: operador de processo (mandou/pediu/quer, como o operador, a quer)", r"\b[Oo]\s+operador\s+(?:mandou|pediu|disse|quer|escreveu)|como\s+o\s+operador|\ba\s+quer\b|\(operador\)"),
    ("1 fala: coordenador / dita a ele / minha e do", r"coordenador|dita\s+a\s+ele|\bminha\s+e\b"),
    ("2 conversa: vc, pra, eu peco, Exatamente, voce", r"\bvcs?\b|\bpra\b|\beu\s+pe[cç]o\b|\bExatamente\b|\bvoc[êe]\b"),
    ("2 conversa: nos estamos, nosso compromisso, ja distinguimos/tipamos", r"\bn[óo]s\s+estamos|nosso\s+compromisso|\bj[aá]\s+(?:distinguimos|tipamos)"),
    ("2 conversa: primeira pessoa (eu, meu, minha)", r"\b[Ee]u\b(?!\s*sou)|\bmeu\b|\bminha\b"),
    ("2 conversa: interrogacao", r"\?"),
    ("3 marca: data dd/mm ou dd/mm/aaaa fora de crase (inclui fracao)", r"(?<![`\w/.])\d{1,2}/\d{1,2}(?:/\d{2,4})?(?![\w/`])"),
    ("3 marca: nome de IA", r"\b(?:Claude|Codex|Kimi|ChatGPT|Fable|Opus|Sonnet|Gemini|DeepSeek|MiMo|Qwen|GPT)\b"),
    ("3 marca: gerencia, sessao, rodada, PR, oficina, handoff, candidato, pre-producao", r"ger[eê]ncia|\bsess[aã]o\b|\brodada\b|\bPR\b|\boficina\b|\bhandoff\b|\bcandidat|\bpr[eé][-_ ]produ"),
    ("3 marca: tag de versao vNNN ou pre_producao", r"\bv\d{3}\b|pre_producao"),
    ("3 marca: hoje, agora", r"\b[Hh]oje\b|\b[Aa]gora\b"),
    ("3 marca: aspas angulares (citacao; a maioria nomeia expressao matematica)", r"«"),
]
PADROES = [(n, re.compile(r)) for n, r in PADROES]


def main():
    detalhe = "--residuo-detalhe" in sys.argv
    prop = json.loads(rd(PROP))
    tab = json.loads(rd(TAB)).get("trocas", {})
    assert set(prop) <= {"trocas", "duvidas"}, "chaves inesperadas na proposta"
    falhas, avisos = [], []
    n_mod = n_tr = 0
    resultado = {}
    for mod, trs in prop["trocas"].items():
        n_mod += 1
        p = caminho(CLEAN, mod)
        if not os.path.isfile(p):
            falhas.append("%s: modulo nao existe em limpas" % mod); continue
        src = rd(p)
        assert "\r" not in src, mod
        segs0 = segmentos(src)
        for i, t in enumerate(trs):
            n_tr += 1
            if not (isinstance(t, list) and len(t) in (2, 3) and all(isinstance(x, str) for x in t[:2])):
                falhas.append("%s[%d]: troca mal formada" % (mod, i)); continue
            if t[0] == t[1]:
                falhas.append("%s[%d]: novo igual ao velho" % (mod, i))
            vezes = t[2] if len(t) > 2 else 1
            rx = flex(t[0])
            n_arq = len(rx.findall(src))
            n_com = sum(len(rx.findall(s)) for k, s in segs0 if k != "code")
            if n_arq != vezes or n_com != vezes:
                falhas.append("%s[%d]: velho ocorre %d vez(es) no arquivo e %d em comentario (esperado %d): %r" % (mod, i, n_arq, n_com, vezes, t[0][:70]))
        # 2 a 4: aplicar tudo, em ordem
        novo, feitas = aplicar(src, trs)
        for i, (t, f) in enumerate(zip(trs, feitas)):
            vezes = t[2] if len(t) > 2 else 1
            if f != vezes:
                falhas.append("%s[%d]: aplicou %d vez(es) em sequencia (esperado %d)" % (mod, i, f, vezes))
        segs1 = segmentos(novo)
        if [k for k, _ in segs0] != [k for k, _ in segs1]:
            falhas.append("%s: a estrutura de segmentos mudou (comentario quebrado ou aberto por uma troca)" % mod)
        if strip(novo) != strip(src):
            falhas.append("%s: o codigo fora dos comentarios NAO ficou identico" % mod)
        for k, t in segs1:
            if k == "line" and "\n" in t:
                falhas.append("%s: comentario de linha com quebra de linha depois das trocas" % mod)
        coms0 = [t for k, t in segs0 if k != "code"]
        coms1 = [t for k, t in segs1 if k != "code"]
        g0 = sorted(set(w.group(0) for t in coms0 for w in GATE.finditer(ISENTO.sub("", t))))
        g1 = sorted(set(w.group(0) for t in coms1 for w in GATE.finditer(ISENTO.sub("", t))))
        a0 = sorted(set(w.group(0) for t in coms0 for w in AUTOR.finditer(t)))
        a1 = sorted(set(w.group(0) for t in coms1 for w in AUTOR.finditer(t)))
        if set(g1) - set(g0) or set(a1) - set(a0):
            falhas.append("%s: o portao do montador ganha acerto novo: %s %s" % (mod, sorted(set(g1) - set(g0)), sorted(set(a1) - set(a0))))
        if g1 or a1:
            avisos.append("%s: o portao do montador ja acusa (antes das trocas tambem): %s %s" % (mod, g1, a1))
        # 5: o montador inteiro, sobre integradas
        pi = caminho(INT, mod)
        if os.path.isfile(pi):
            base = rd(pi)
            ja = tab.get(mod, [])
            sim0, f0 = aplicar(base, ja, com_regras=True)
            if SEM_ESPACO_NO_FIM(sim0) != src:
                avisos.append("%s: integradas + REGRAS + tabela atual NAO reproduz a limpa (limpa fora de dia?); a simulacao 5 nao vale para este modulo" % mod)
            else:
                sim1, f1 = aplicar(base, ja + trs, com_regras=True)
                if SEM_ESPACO_NO_FIM(sim1) != SEM_ESPACO_NO_FIM(novo):
                    falhas.append("%s: o montador simulado (integradas + REGRAS + tabela + proposta) da texto diferente do aplicado sobre a limpa" % mod)
                esperado = [(t[2] if len(t) > 2 else 1) for t in ja + trs]
                if f1 != esperado:
                    falhas.append("%s: no montador simulado as contagens por troca saem %s (esperado %s)" % (mod, f1, esperado))
        else:
            avisos.append("%s: sem forma em integradas (simulacao 5 pulada)" % mod)
        resultado[mod] = novo
    # duvidas
    for j, d in enumerate(prop.get("duvidas", [])):
        if not (isinstance(d, dict) and set(d) == {"modulo", "trecho", "porque"} and all(isinstance(v, str) and v for v in d.values())):
            falhas.append("duvida[%d]: forma errada (modulo, trecho, porque)" % j); continue
        p = caminho(CLEAN, d["modulo"])
        if not os.path.isfile(p):
            falhas.append("duvida[%d]: modulo %s nao existe" % (j, d["modulo"])); continue
        src = rd(p)
        n = len(flex(d["trecho"]).findall(src))
        if n < 1:
            falhas.append("duvida[%d] %s: o trecho nao ocorre na limpa" % (j, d["modulo"]))
        depois = resultado.get(d["modulo"], src)
        if len(flex(d["trecho"]).findall(depois)) < 1:
            avisos.append("duvida[%d] %s: o trecho some depois das trocas da proposta" % (j, d["modulo"]))
        if d["modulo"] in prop["trocas"]:
            for t in prop["trocas"][d["modulo"]]:
                if flex(t[0]).search(d["trecho"]):
                    falhas.append("duvida[%d] %s: o trecho da duvida contem um velho de troca" % (j, d["modulo"]))
    # ---- o residuo, depois das trocas, em TODOS os modulos de limpas ----
    todos = []
    for dp, _ds, fs in os.walk(CLEAN):
        for f in sorted(fs):
            if f.endswith(".lean"):
                todos.append(os.path.relpath(os.path.join(dp, f), CLEAN).replace(os.sep, ".")[:-5])
    cont = {n: [] for n, _ in PADROES}
    for mod in todos:
        src = resultado.get(mod) or rd(caminho(CLEAN, mod))
        pos = 0
        for k, t in segmentos(src):
            if k != "code":
                for ln_i, ln in enumerate(t.split("\n")):
                    linha = src.count("\n", 0, pos) + ln_i + 1
                    for n, r in PADROES:
                        if r.search(ISENTO.sub("", ln) if n.startswith("3 marca: gerencia") else ln):
                            cont[n].append((mod, linha, " ".join(ln.split())[:100]))
            pos += len(t)
    print("modulos da proposta: %d | trocas: %d | duvidas: %d | modulos em limpas: %d" % (n_mod, n_tr, len(prop.get("duvidas", [])), len(todos)))
    print("--- o que ainda sobra depois das trocas (linhas de comentario, em limpas inteira) ---")
    for n, _ in PADROES:
        achados = cont[n]
        mods = sorted(set(a[0] for a in achados))
        print("%4d linhas em %3d modulos | %s" % (len(achados), len(mods), n))
        if detalhe or (len(achados) <= 6 and not n.startswith("3 marca: aspas") and not n.startswith("2 conversa: interrog")):
            for m, ln, tx in achados:
                print("        %s:%d  %s" % (m, ln, tx))
    for a in avisos:
        print("AVISO", a)
    for f in falhas:
        print("FALHA", f)
    print("RESULTADO: %s (%d falhas, %d avisos)" % ("PASSOU" if not falhas else "NAO PASSOU", len(falhas), len(avisos)))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
