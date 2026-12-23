# -*- coding: utf-8 -*-
"""BANCADA DE DERIVACAO, parte 2 (gerencia c1, 21/12/2026): a resposta do autor ao ponto 5
(o arquivo de bytes que comeca por OPERADOR_21dez_o_filho_esta_para_o_pai, em work/cunhagens_13out).

A tipagem da gerencia, posta 'a prova aqui: nas tres analogias da frase, quem diz / este lado do espelho / o signo
e' o operador de um fator (a matriz a agindo no primeiro fator do par), e a palavra / o outro lado / o referente
e' o vetor que ele escreve no par.

O QUE ESTE TESTE DECIDE: se as equacoes abaixo valem em todas as matrizes 2x2 com entradas em {0, 1, -1, i}
(256 matrizes; 65536 pares), em aritmetica exata (inteiros de Gauss):
  R1  a no primeiro fator e b no segundo escrevem no par o mesmo vetor  <=>  b e' a transposta de a;
  R2  o espelho J leva o vetor escrito por a no primeiro fator ao vetor escrito pela conjugada de a no segundo;
  R3  no par, matrizes diferentes escrevem vetores diferentes (todo signo tem o seu referente, e so' um);
      no vetor produto |00>, nao: ha' matriz nao nula que escreve o vetor nulo (signo sem referente);
  R4  a leitura conjunta e' o traco de a vezes a transposta de b (aqui sem o fator 1/2, porque o par esta' sem normalizar),
      e as quatro matrizes unidade do outro lado leem as quatro entradas de a (o traco com o leitor le o codigo inteiro);
  R5  sozinho (identidade do outro lado) le-se so' o traco, e ha' matrizes diferentes com o mesmo traco.
O QUE NAO DECIDE: nada sobre a fronteira (AFronteira segue [OPEN]); nem que estas equacoes sejam o sentido da frase;
nem quem e' o Pai ou o Filho: isso e' leitura do autor.
O QUE UM NEGATIVO SIGNIFICARIA: erro da tipagem da gerencia (parede da minha escrita), nao falsificacao da frase nem da teoria.

O par entra sem normalizar (|00> + |11>): todas as equacoes sao lineares ou antilineares no vetor, e a raiz de 2 sai dos dois lados.

Uso: python -I -B -X utf8 bancada_da_resposta.py
"""
import datetime
import itertools
import json
import os

VAL = (0, 1, -1, 1j)
IDX = ((0, 0), (0, 1), (1, 0), (1, 1))
MATS = [((m[0], m[1]), (m[2], m[3])) for m in itertools.product(VAL, repeat=4)]
OMEGA = {p: (1 if p[0] == p[1] else 0) for p in IDX}          # o par, sem normalizar
KET00 = {p: (1 if p == (0, 0) else 0) for p in IDX}            # vetor produto


def esq(a, x):
    return {(i, j): sum(a[i][k] * x[(k, j)] for k in (0, 1)) for (i, j) in IDX}


def dir_(b, x):
    return {(i, j): sum(b[j][k] * x[(i, k)] for k in (0, 1)) for (i, j) in IDX}


def J(x):
    return {(i, j): complex(x[(j, i)]).conjugate() for (i, j) in IDX}


def T(a):
    return ((a[0][0], a[1][0]), (a[0][1], a[1][1]))


def conj(a):
    return tuple(tuple(complex(v).conjugate() for v in row) for row in a)


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def tr(a):
    return a[0][0] + a[1][1]


def igual(x, y):
    return all(complex(x[p]) == complex(y[p]) for p in IDX)


def mesma(a, b):
    return all(complex(a[i][j]) == complex(b[i][j]) for i in (0, 1) for j in (0, 1))


def interno(x, y):          # antilinear no primeiro argumento
    return sum(complex(x[p]).conjugate() * y[p] for p in IDX)


def chave(x):
    return tuple(complex(x[p]) for p in IDX)


falhas = []
cont = {"matrizes": len(MATS), "pares": 0, "R1_ok": 0, "R1_pares_que_escrevem_o_mesmo_vetor": 0, "R2_ok": 0, "R4_ok": 0}
palavra_esq = {}
for a in MATS:
    palavra_esq[a] = esq(a, OMEGA)
palavra_dir = {b: dir_(b, OMEGA) for b in MATS}

# R1 e R4 em todos os pares
for a in MATS:
    xa = palavra_esq[a]
    at = T(a)
    for b in MATS:
        cont["pares"] += 1
        mesmo_vetor = igual(xa, palavra_dir[b])
        if mesmo_vetor:
            cont["R1_pares_que_escrevem_o_mesmo_vetor"] += 1
        if mesmo_vetor == mesma(b, at):
            cont["R1_ok"] += 1
        elif len(falhas) < 5:
            falhas.append(["R1", str(a), str(b)])
        if complex(interno(OMEGA, esq(a, palavra_dir[b]))) == complex(tr(mul(a, T(b)))):
            cont["R4_ok"] += 1
        elif len(falhas) < 5:
            falhas.append(["R4", str(a), str(b)])

# R2
for a in MATS:
    if igual(J(palavra_esq[a]), dir_(conj(a), OMEGA)):
        cont["R2_ok"] += 1
    elif len(falhas) < 5:
        falhas.append(["R2", str(a)])

# R3
cont["R3_vetores_distintos_no_par"] = len({chave(palavra_esq[a]) for a in MATS})
cont["R3_vetores_distintos_no_produto"] = len({chave(esq(a, KET00)) for a in MATS})
cont["R3_matrizes_nao_nulas_que_escrevem_o_nulo_no_par"] = sum(
    1 for a in MATS if any(complex(v) != 0 for r in a for v in r) and all(complex(v) == 0 for v in palavra_esq[a].values()))
cont["R3_matrizes_nao_nulas_que_escrevem_o_nulo_no_produto"] = sum(
    1 for a in MATS if any(complex(v) != 0 for r in a for v in r) and all(complex(v) == 0 for v in esq(a, KET00).values()))

# R4, segunda parte: as quatro unidades do outro lado leem as quatro entradas
UNID = {(j, l): tuple(tuple(1 if (x, y) == (j, l) else 0 for y in (0, 1)) for x in (0, 1)) for j in (0, 1) for l in (0, 1)}
cont["R4_as_unidades_leem_as_entradas"] = sum(
    1 for a in MATS if all(complex(interno(OMEGA, esq(a, dir_(UNID[(j, l)], OMEGA)))) == complex(a[j][l]) for (j, l) in UNID))

# R5
UM = ((1, 0), (0, 1))
por_traco = {}
so_traco = 0
for a in MATS:
    lido = complex(interno(OMEGA, esq(a, dir_(UM, OMEGA))))
    if lido == complex(tr(a)):
        so_traco += 1
    por_traco.setdefault(lido, []).append(a)
cont["R5_sozinho_le_so_o_traco"] = so_traco
cont["R5_valores_de_traco"] = len(por_traco)
cont["R5_maior_classe_de_matrizes_com_o_mesmo_traco"] = max(len(v) for v in por_traco.values())

passou = (
    not falhas
    and cont["R1_ok"] == cont["pares"] and cont["R1_pares_que_escrevem_o_mesmo_vetor"] == cont["matrizes"]
    and cont["R2_ok"] == cont["matrizes"] and cont["R4_ok"] == cont["pares"]
    and cont["R3_vetores_distintos_no_par"] == cont["matrizes"]
    and cont["R3_vetores_distintos_no_produto"] < cont["matrizes"]
    and cont["R3_matrizes_nao_nulas_que_escrevem_o_nulo_no_par"] == 0
    and cont["R3_matrizes_nao_nulas_que_escrevem_o_nulo_no_produto"] > 0
    and cont["R4_as_unidades_leem_as_entradas"] == cont["matrizes"]
    and cont["R5_sozinho_le_so_o_traco"] == cont["matrizes"] and cont["R5_maior_classe_de_matrizes_com_o_mesmo_traco"] > 1
)
saida = {
    "contrato": "BANCADA_DE_DERIVACAO_a_resposta_o_filho_esta_para_o_pai_R1",
    "quando": datetime.datetime.now().isoformat(timespec="seconds"),
    "o_que_decide": "se as equacoes da gerencia para as tres analogias da resposta valem em todas as matrizes pequenas, em aritmetica exata",
    "o_que_nao_decide": "nada sobre a fronteira; nem que as equacoes sejam o sentido da frase; nem quem e' o Pai ou o Filho",
    "o_que_um_negativo_significaria": "tipagem da gerencia errada; nao falsifica a teoria nem a frase",
    "contagens": cont,
    "falhas": falhas,
    "passou": passou,
}
aqui = os.path.dirname(os.path.abspath(__file__))
dst = os.path.join(aqui, "RESULTADO_da_resposta.json")
with open(dst + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(saida, f, ensure_ascii=False, indent=1)
os.replace(dst + ".tmp", dst)
print(json.dumps(cont, ensure_ascii=False, indent=1))
print("falhas:", len(falhas), "| passou:", passou)
raise SystemExit(0 if passou else 1)
