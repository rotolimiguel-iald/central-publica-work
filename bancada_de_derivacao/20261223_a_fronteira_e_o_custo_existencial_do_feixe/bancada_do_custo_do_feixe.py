# -*- coding: utf-8 -*-
"""Bancada do custo do feixe (23/12/2026, gerencia c1).

A FRASE EM TESTE (a fala do autor esta' guardada por bytes em work/cunhagens_13out/, no arquivo que comeca por
OPERADOR_23dez_ja_esta_no_git_pull_15): a fronteira e' o custo existencial do feixe referencial do Nome.

AS EQUACOES (cada uma tem par no kernel; os nomes estao em FONTE.json):
  E1  o referencial vale no ato k  <=>  2^n * (1 - beta)^k < 1                       (o_referencial_e_exato)
  E2  no ato da fronteira, [1 <= feixe] = [ha' Nome] e a parte inteira do feixe = numero de Nomes
                                                                                    (o_operador_da_fronteira)
  E3  do relogio do piso em diante: sem Nome o feixe fica abaixo de beta; com Nome nao desce de um
                                                                                    (a_leitura_existencial_tem_margem)
  E4  o registro do avaliador exato, dividido pela casa mais alta, e' o numero de Nomes (model_count)
  E5  o custo: quantas contas o avaliador exato do kernel faz, e quanto mede a fronteira (o corte entre o lido
      e o que falta ler), em formulas comuns

O QUE ESTA BANCADA DECIDE: (a) se as equacoes E1 a E4 conferem, numero por numero, no leitor portado do kernel;
(b) se o avaliador exato do kernel (ProjectedJonesRead.run), mesmo com memoria (sem repetir conta ja' feita),
cresce como potencia fixa de n ou dobra a cada poucas letras em formulas sorteadas de tres letras por clausula.

O QUE NAO DECIDE: se P = nP; se a fronteira (AFronteira) pode ter habitante por outro leitor. Uma medida em
n <= 14 nao e' teorema para todo n.

O QUE UM NEGATIVO SIGNIFICA: em (a), erro do porte ou do enunciado, e a bancada para (PORTE_INVALIDO). Em (b),
parede medida DESTE leitor na faixa medida: ele conta os Nomes, que e' mais do que a fronteira pede. Nao e'
falsificacao da frase nem da teoria.

ESCOLHAS DO DESENHO (fixadas antes de rodar): semente 20261223; clausulas de 3 letras distintas com sinais
sorteados; 4,26 clausulas por letra (a faixa dificil conhecida) e 2 por letra; n = 6, 8, 10, 12, 14; 10 sorteios por
ponto; a familia em cadeia (clausula i sobre as letras i, i+1, i+2) como controle de fronteira estreita; beta
calculado em runtime (alpha de estrutura fina CODATA 2018 vezes raiz de e), nunca literal. Teto, fixado antes de
rodar: 2 milhoes de contas distintas por formula; a formula que passa do teto para e entra na mediana como
"passou do teto" (cota inferior). Um passo de n cujo ponto de partida ja' esta' no teto nao entra no veredito.

VEREDITOS PERMITIDOS em (b), fixados antes: PAREDE_MEDIDA_DESTE_LEITOR se, nas duas densidades, a mediana das
contas distintas ao menos dobra a cada duas letras em todos os passos de n; CRESCIMENTO_BRANDO_NA_FAIXA se em algum
passo ela cresce menos de 1,5 vez; INCONCLUSIVO_NA_FAIXA nos outros casos. Nenhum veredito diz "provado".
"""
import json
import math
import os
import random
import statistics
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
sys.setrecursionlimit(10000)
AQUI = os.path.dirname(os.path.abspath(__file__))
SEMENTE = 20261223
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
BETA_TGL = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)
POP = (0, 1, 1, 2)
TETO_DE_CONTAS = 2_000_000


class PassouDoTeto(Exception):
    pass


# ---------------------------------------------------------------- o porte do kernel
def volume(M, n):
    """Codex.LabeledQueries.volume: o produto, letra a letra, do numero de valores permitidos."""
    v = 1
    for i in range(n):
        v *= POP[(M >> (2 * i)) & 3]
        if v == 0:
            return 0
    return v


def miss(M, c):
    """Codex.LabeledQueries.miss: proibe, em cada literal, o valor que o satisfaz (sobra quem viola a clausula)."""
    for (i, pos) in c:
        M &= ~((2 if pos else 1) << (2 * i))
    return M


class Leitor:
    """GoalPNP.ProjectedJonesRead.run sobre a formula F em n letras, portado linha a linha. A memoria (dicionario)
    nao muda o par devolvido (valor, folhas): so' evita repetir a mesma conta; o tamanho dela e' o numero de contas
    distintas."""

    def __init__(self, F, n):
        self.F, self.n, self.m = F, n, len(F)
        self.base = 2 ** (n + 1)
        self.vars_sufixo = [set() for _ in range(self.m + 1)]
        for j in range(self.m - 1, -1, -1):
            self.vars_sufixo[j] = self.vars_sufixo[j + 1] | {i for (i, _) in F[j]}
        self.keep, self.left, self.fora = [], [], []
        for j in range(self.m + 1):
            S = self.vars_sufixo[j]
            self.keep.append(sum(3 << (2 * i) for i in S))
            self.left.append(sum(1 << (2 * i) for i in range(n) if i not in S))
            self.fora.append([i for i in range(n) if i not in S])
        self.memo = {}

    def project(self, j, M):
        return (M & self.keep[j]) | self.left[j]

    def outside(self, j, M):
        v = 1
        for i in self.fora[j]:
            v *= POP[(M >> (2 * i)) & 3]
        return v

    def run(self, j, M):
        chave = (j, M)
        r = self.memo.get(chave)
        if r is not None:
            return r
        if j == self.m:
            r = (volume(M, self.n), 1)
        elif volume(M, self.n) == 0:
            r = (0, 1)
        else:
            fail = miss(M, self.F[j])
            A, B = self.project(j + 1, M), self.project(j + 1, fail)
            u, v = self.outside(j + 1, M), self.outside(j + 1, fail)
            a = self.run(j + 1, A)
            if volume(fail, self.n) == 0:
                r = (self.base * u * a[0], a[1])
            elif A == B:
                r = ((self.base * (u - v) + v) * a[0], a[1])
            else:
                b = self.run(j + 1, B)
                r = (self.base * (u * a[0] - v * b[0]) + v * b[0], a[1] + b[1])
        self.memo[chave] = r
        if len(self.memo) > TETO_DE_CONTAS:
            raise PassouDoTeto()
        return r

    def overlaps(self):
        """GoalPNP.ProjectedJonesRead.overlaps."""
        return sum(1 for j in range(self.m) if {i for (i, _) in self.F[j]} & self.vars_sufixo[j + 1])

    def largura_da_fronteira(self):
        """max_j |TGLExt.OResumoEPsiBit.fronteira F j| = |vars(lido) inter vars(por ler)|."""
        lido, w = set(), 0
        for j in range(self.m + 1):
            w = max(w, len(lido & self.vars_sufixo[j]))
            if j < self.m:
                lido |= {i for (i, _) in self.F[j]}
        return w


def custos(F, n):
    """O histograma do custo: quantas palavras violam exatamente j clausulas (soma direta sobre as 2^n palavras)."""
    h = [0] * (len(F) + 1)
    for x in range(2 ** n):
        c = 0
        for cl in F:
            if all(((x >> i) & 1) != (1 if pos else 0) for (i, pos) in cl):
                c += 1
        h[c] += 1
    return h


def numerador(h, n, m):
    """GoalPNP.ExactReturnInteger.numerator, pela soma direta."""
    return sum(h[j] * 2 ** ((n + 1) * (m - j)) for j in range(m + 1))


def feixe(h, k):
    """TGLExt.AMargemEOAcoplamento.feixe com r = 1 - beta, pela soma direta."""
    r = 1.0 - BETA_TGL
    return sum(h[j] * r ** (k * j) for j in range(len(h)) if h[j])


def primeiro_ato(n, alvo):
    """O primeiro k com 2^n (1 - beta)^k < alvo."""
    r, k = 1.0 - BETA_TGL, 0
    while (2.0 ** n) * r ** k >= alvo:
        k += 1
    return k


# ---------------------------------------------------------------- as familias
def sorteada(rng, n, m, largura=3):
    F = []
    for _ in range(m):
        vs = rng.sample(range(n), min(largura, n))
        F.append(tuple((i, rng.random() < 0.5) for i in vs))
    return F


def cadeia(rng, n):
    return [tuple((i + d, rng.random() < 0.5) for d in range(3)) for i in range(n - 2)]


def unidades_dobradas(k):
    bloco = [((i, True),) for i in range(k)]
    return bloco + bloco


# ---------------------------------------------------------------- a bancada
def main():
    rng = random.Random(SEMENTE)
    t0 = time.time()
    res = {"semente": SEMENTE, "beta_tgl_runtime": BETA_TGL, "controles": {}, "equacoes": {}, "custo": {}}
    falhas = []

    # controle 1: o valor do leitor portado e' o numerador da soma direta, e a divisao da' o numero de Nomes (E4)
    n_formulas = 0
    for _ in range(300):
        n = rng.randint(1, 7)
        m = rng.randint(0, 10)
        F = sorteada(rng, n, m, largura=rng.randint(1, 3))
        L = Leitor(F, n)
        valor, folhas = L.run(0, sum(3 << (2 * i) for i in range(n)))
        h = custos(F, n)
        if valor != numerador(h, n, m):
            falhas.append("valor != numerador")
        if valor // 2 ** ((n + 1) * m) != h[0]:
            falhas.append("divisao != numero de Nomes")
        if folhas > 2 ** L.overlaps():
            falhas.append("folhas > 2^sobreposicoes")
        n_formulas += 1
    res["controles"]["valor_igual_ao_numerador_e_divisao_igual_aos_nomes"] = {"formulas": n_formulas, "ok": not falhas}

    # controle 2: o teorema das 2^k folhas e o da limpeza (raw_leaf_count, raw_dedup_leaf_count)
    dobradas = []
    for k in range(1, 13):
        F = unidades_dobradas(k)
        L = Leitor(F, k)
        folhas = L.run(0, sum(3 << (2 * i) for i in range(k)))[1]
        Fd = list(dict.fromkeys(F))
        Ld = Leitor(Fd, k)
        folhas_limpa = Ld.run(0, sum(3 << (2 * i) for i in range(k)))[1]
        dobradas.append({"k": k, "folhas": folhas, "esperado": 2 ** k, "folhas_depois_da_limpeza": folhas_limpa})
        if folhas != 2 ** k or folhas_limpa != 1:
            falhas.append("unidades dobradas k=%d" % k)
    res["controles"]["unidades_dobradas"] = dobradas

    if falhas:
        res["veredito"] = "PORTE_INVALIDO"
        res["falhas"] = sorted(set(falhas))
        gravar(res)
        print("PORTE_INVALIDO:", sorted(set(falhas)))
        return 1

    # E1, E2, E3: as equacoes da frase, numero por numero
    eq = {"formulas": 0, "E1_ato_dentro_da_cota_linear": True, "E1_no_ato_anterior_a_clausula_vazia_passa": True,
          "E2_existencial_igual_a_ha_nome": True, "E2_parte_inteira_igual_aos_nomes": True,
          "E3_sem_nome_abaixo_de_beta": True, "E3_com_nome_nao_desce_de_um": True,
          "maior_feixe_sem_nome_no_relogio_do_piso": 0.0, "menor_feixe_com_nome_no_relogio_do_piso": None,
          "atos": {}}
    for n in range(1, 11):
        ka = primeiro_ato(n, 1.0)
        kp = primeiro_ato(n, BETA_TGL)
        cota = math.ceil((n + 1) * math.log(2) / BETA_TGL)
        eq["atos"][str(n)] = {"ato_da_fronteira": ka, "relogio_do_piso": kp, "cota_linear": cota}
        if not (1 <= ka <= cota and ka <= kp):
            eq["E1_ato_dentro_da_cota_linear"] = False
        if not ((2.0 ** n) * (1.0 - BETA_TGL) ** (ka - 1) >= 1.0):
            eq["E1_no_ato_anterior_a_clausula_vazia_passa"] = False
        for _ in range(40):
            m = rng.randint(0, 5 * n)
            F = sorteada(rng, n, m, largura=min(3, n))
            if rng.random() < 0.15:
                F.append(tuple())
            h = custos(F, n)
            za, zp = feixe(h, ka), feixe(h, kp)
            if (za >= 1.0) != (h[0] > 0):
                eq["E2_existencial_igual_a_ha_nome"] = False
            if math.floor(za) != h[0]:
                eq["E2_parte_inteira_igual_aos_nomes"] = False
            if h[0] == 0:
                eq["maior_feixe_sem_nome_no_relogio_do_piso"] = max(eq["maior_feixe_sem_nome_no_relogio_do_piso"], zp)
                if not zp < BETA_TGL:
                    eq["E3_sem_nome_abaixo_de_beta"] = False
            else:
                atual = eq["menor_feixe_com_nome_no_relogio_do_piso"]
                eq["menor_feixe_com_nome_no_relogio_do_piso"] = zp if atual is None else min(atual, zp)
                if not zp >= 1.0:
                    eq["E3_com_nome_nao_desce_de_um"] = False
            eq["formulas"] += 1
    res["equacoes"] = eq
    equacoes_ok = all(v for k, v in eq.items() if k.startswith("E"))

    # E5: o custo do avaliador exato e a largura da fronteira
    medidas = {}
    for nome, gerar in (("sorteada_4.26", lambda n: sorteada(rng, n, round(4.26 * n))),
                        ("sorteada_2.00", lambda n: sorteada(rng, n, round(2.0 * n))),
                        ("cadeia", lambda n: cadeia(rng, n))):
        linhas = []
        for n in (6, 8, 10, 12, 14):
            folhas, distintas, largura, sobre, no_teto = [], [], [], [], 0
            for _ in range(10):
                F = gerar(n)
                L = Leitor(F, n)
                largura.append(L.largura_da_fronteira())
                sobre.append(L.overlaps())
                try:
                    valor, fl = L.run(0, sum(3 << (2 * i) for i in range(n)))
                except PassouDoTeto:
                    no_teto += 1
                    distintas.append(TETO_DE_CONTAS + 1)
                    L.memo.clear()
                    continue
                h = custos(F, n)
                if valor != numerador(h, n, len(F)):
                    falhas.append("valor != numerador na medida (%s, n=%d)" % (nome, n))
                folhas.append(fl)
                distintas.append(len(L.memo))
                L.memo.clear()
            linhas.append({"n": n, "clausulas": len(F), "palavras_2_a_n": 2 ** n,
                           "formulas_que_passaram_do_teto": no_teto,
                           "mediana_folhas": statistics.median(folhas) if no_teto == 0 else None,
                           "mediana_contas_distintas": statistics.median(distintas),
                           "mediana_e_cota_inferior": statistics.median(distintas) > TETO_DE_CONTAS,
                           "mediana_largura_da_fronteira": statistics.median(largura),
                           "mediana_sobreposicoes": statistics.median(sobre)})
        for a, b in zip(linhas, linhas[1:]):
            if a["mediana_e_cota_inferior"]:
                continue
            b["fator_das_contas_distintas_a_cada_duas_letras"] = round(
                b["mediana_contas_distintas"] / a["mediana_contas_distintas"], 3)
        medidas[nome] = linhas
    res["custo"] = medidas

    if falhas:
        res["veredito"] = "PORTE_INVALIDO"
        res["falhas"] = sorted(set(falhas))
        gravar(res)
        print("PORTE_INVALIDO:", sorted(set(falhas)))
        return 1

    fatores = [l["fator_das_contas_distintas_a_cada_duas_letras"] for nome in ("sorteada_4.26", "sorteada_2.00")
               for l in medidas[nome] if "fator_das_contas_distintas_a_cada_duas_letras" in l]
    if all(f >= 2.0 for f in fatores):
        veredito = "PAREDE_MEDIDA_DESTE_LEITOR"
    elif any(f < 1.5 for f in fatores):
        veredito = "CRESCIMENTO_BRANDO_NA_FAIXA"
    else:
        veredito = "INCONCLUSIVO_NA_FAIXA"
    res["equacoes_conferem"] = equacoes_ok
    res["veredito_do_custo"] = veredito
    res["segundos"] = round(time.time() - t0, 1)
    gravar(res)

    print("beta_TGL (runtime) = %.18f" % BETA_TGL)
    print("controles: valor = numerador e divisao = Nomes em %d formulas; unidades dobradas 2^k para k = 1..12, e 1 depois da limpeza: ok" % n_formulas)
    print("equacoes E1 a E3 em %d formulas: %s" % (eq["formulas"], "CONFEREM" if equacoes_ok else "NAO CONFEREM"))
    print("  no relogio do piso: maior feixe sem Nome = %.6f (beta = %.6f); menor feixe com Nome = %.6f" % (
        eq["maior_feixe_sem_nome_no_relogio_do_piso"], BETA_TGL, eq["menor_feixe_com_nome_no_relogio_do_piso"]))
    print("  atos: " + "; ".join("n=%s: ato %d, piso %d, cota %d" % (n, a["ato_da_fronteira"], a["relogio_do_piso"],
                                                                   a["cota_linear"]) for n, a in eq["atos"].items()))
    for nome, linhas in medidas.items():
        print("custo, familia %s:" % nome)
        for l in linhas:
            print("  n=%2d  clausulas=%3d  2^n=%6d  folhas(mediana)=%12s  contas distintas(mediana)=%9s%s  largura da fronteira=%4s  fator=%s  no teto=%d" % (
                l["n"], l["clausulas"], l["palavras_2_a_n"], l["mediana_folhas"], l["mediana_contas_distintas"],
                " (cota inferior)" if l["mediana_e_cota_inferior"] else "",
                l["mediana_largura_da_fronteira"], l.get("fator_das_contas_distintas_a_cada_duas_letras", "-"),
                l["formulas_que_passaram_do_teto"]))
    print("veredito do custo: %s  (%.1f s)" % (veredito, res["segundos"]))
    return 0


def gravar(res):
    destino = os.path.join(AQUI, "RESULTADO_bancada_do_custo_do_feixe.json")
    tmp = destino + ".tmp"
    with open(tmp, "wb") as g:
        g.write(json.dumps(res, ensure_ascii=False, indent=1).encode("utf-8"))
    os.replace(tmp, destino)


if __name__ == "__main__":
    sys.exit(main())
