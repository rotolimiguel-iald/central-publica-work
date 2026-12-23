"""
verifica_filho_pai_sonnet.py  (21/12/2026; derivacao independente, modelo Sonnet)

PARTITURA, em portugues, antes do teste.

O QUE ESTE TESTE DECIDE
  Em H4 = C2 (x) C2 com o vetor de Bell W, e em aritmetica EXATA (racionais de Gauss, sem float),
  confere os enunciados matematicos que tipam as duas primeiras analogias da frase do autor
  («o outro lado do espelho»; «a palavra para quem a diz») e a pergunta da analogia 1 com a face e a coface:
    T1  dir b W = esq b^T W                      (o mesmo vetor escrito pelos dois lados; ja' e' teorema selado/v419)
    T2  J (esq a (J x)) = dir (conj a) x         (o espelho de Tomita leva um lado ao outro; ja' e' teorema selado)
    T3  J (esq a W) = esq (a^H) W = dir (conj a) W   (a imagem no espelho da palavra que `a` diz e' a palavra
        que `conj a` diz do outro lado; COMPOSICAO por citacao de T1, T2 e J W = W)
    T4  F esq(a) F = dir(a), J = conj o F, F W = W   (a troca dos dois fatores; o conjunto de enunciados e'
        FECHADO pela troca: nenhum deles distingue qual lado e' o Pai e qual e' o Filho)
    T5  a |-> esq a W e b |-> dir b W sao bijecoes (posto 4)       (ja' e' teorema selado, a_indexacao_total)
    T6  FACE/COFACE em H4: para uma projecao de posto 1 `p` (p = v v^H/|v|^2), a "face" esq p W e a "coface"
        esq (1-p) W somam W e pesam 1/2 cada uma (ja' selado como o_peso_no_par). Pergunta nova: o espelho de
        Tomita J leva a face na coface? E o "outro lado" (dir p W) e' a coface (esq (1-p) W)?
        Resposta medida: J FIXA a face (J esq p W = esq p W), logo J NAO troca face e coface; e
        dir p W = esq (1-p) W  <=>  soma dos v_i^2 = 0 (vetor isotropico: v proporcional a (1, +-i)).

O QUE NAO DECIDE
  Nao decide quem e' o Pai, o Filho, a Palavra, o Verbo ou o Espirito Santo; os enunciados T1-T5 sao simetricos
  nos dois fatores (T4 mede isso). Nao decide a creditacao de nada, nao toca AFronteira, nao conta passos de fita.
  Nao testa as analogias 2 e 3 em sentido semiotico (signo/referente): isso e' leitura sem termo, ou termo de
  outro modulo (ver o documento). Nao e' amostra estatistica: e' conferencia exata de identidades; as
  identidades T1-T5 valem por teorema, o teste so' exclui erro de transcricao do enunciado.

O QUE UM NEGATIVO SIGNIFICARIA
  Em T1-T5: erro do MEU enunciado (convencao de indices, transposta/adjunta trocada, fator de normalizacao),
  nao falsificacao da frase do autor; eu corrigiria o enunciado candidato.
  Em T6: o resultado "J fixa a face" e o "so' para vetor isotropico" SAO os resultados (negativos honestos): dizem que
  a identificacao "face/coface = os dois lados do espelho de Tomita" NAO vale em geral em H4, so' sob a hipotese de
  isotropia (a helicidade circular). Isso e' parede medida do tipo "o espelho J nao e' o espelho face/coface", e nao
  falsifica a frase do autor (a frase nao diz que sao o mesmo espelho); diz que, se ele quiser que sejam, falta um
  teorema com a hipotese de isotropia, ou outro objeto.

Rodar: python -I -B -X utf8 verifica_filho_pai_sonnet.py   (so' biblioteca padrao).
"""
import json
import random
from fractions import Fraction as Fr

random.seed(2112)


class G:
    """Racional de Gauss exato: re + i im."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = Fr(re)
        self.im = Fr(im)

    def __add__(s, o): o = g(o); return G(s.re + o.re, s.im + o.im)
    __radd__ = __add__
    def __sub__(s, o): o = g(o); return G(s.re - o.re, s.im - o.im)
    def __rsub__(s, o): return g(o) - s
    def __mul__(s, o): o = g(o); return G(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)
    __rmul__ = __mul__
    def __neg__(s): return G(-s.re, -s.im)
    def conj(s): return G(s.re, -s.im)
    def inv(s):
        n = s.re * s.re + s.im * s.im
        return G(s.re / n, -s.im / n)
    def __truediv__(s, o): return s * g(o).inv()
    def __eq__(s, o): o = g(o); return s.re == o.re and s.im == o.im
    def __hash__(s): return hash((s.re, s.im))
    def __repr__(s): return f"({s.re}+{s.im}i)"


def g(x):
    return x if isinstance(x, G) else G(x, 0)


ZERO, ONE, I = G(0), G(1), G(0, 1)
IDX = [(0, 0), (0, 1), (1, 0), (1, 1)]


def rnd():
    return G(Fr(random.randint(-5, 5), random.randint(1, 4)), Fr(random.randint(-5, 5), random.randint(1, 4)))


def rmat():
    return [[rnd(), rnd()], [rnd(), rnd()]]


def rvec():
    return {p: rnd() for p in IDX}


def mT(a): return [[a[j][i] for j in range(2)] for i in range(2)]
def mC(a): return [[a[i][j].conj() for j in range(2)] for i in range(2)]
def mH(a): return mT(mC(a))
def mSub(a, b): return [[a[i][j] - b[i][j] for j in range(2)] for i in range(2)]
def mMul(a, b): return [[sum((a[i][k] * b[k][j] for k in range(2)), ZERO) for j in range(2)] for i in range(2)]
ID = [[ONE, ZERO], [ZERO, ONE]]


def esq(a, x):  # (a (x) 1) x : age no primeiro fator
    return {(i, j): sum((a[i][k] * x[(k, j)] for k in range(2)), ZERO) for (i, j) in IDX}


def dir_(b, x):  # (1 (x) b) x : age no segundo fator
    return {(i, j): sum((b[j][k] * x[(i, k)] for k in range(2)), ZERO) for (i, j) in IDX}


def Fswap(x): return {(i, j): x[(j, i)] for (i, j) in IDX}
def Cx(x): return {p: x[p].conj() for p in IDX}
def J(x): return Cx(Fswap(x))  # (J x)(i,j) = conj x(j,i)


W = {(0, 0): ONE, (0, 1): ZERO, (1, 0): ZERO, (1, 1): ONE}  # |00>+|11>  (= sqrt2 * Phi+, nao normalizado)


def inner(x, y):  # linear no 2o argumento
    return sum((x[p].conj() * y[p] for p in IDX), ZERO)


def det4(rows):
    # determinante por eliminacao de Gauss exata
    m = [r[:] for r in rows]
    n = len(m)
    d = ONE
    for c in range(n):
        piv = next((r for r in range(c, n) if not (m[r][c] == ZERO)), None)
        if piv is None:
            return ZERO
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            d = -d
        d = d * m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n):
                m[r][k] = m[r][k] - f * m[c][k]
    return d


res = {}
N = 300

# T1
ok = all(dir_(b, W) == esq(mT(b), W) for b in (rmat() for _ in range(N)))
res["T1_dir_b_W_igual_esq_bT_W"] = ok

# T2
ok = True
for _ in range(N):
    a, x = rmat(), rvec()
    ok &= (J(esq(a, J(x))) == dir_(mC(a), x))
    ok &= (J(dir_(a, J(x))) == esq(mC(a), x))
res["T2_J_leva_um_lado_ao_outro"] = ok

# T3
ok = True
for _ in range(N):
    a = rmat()
    l = J(esq(a, W))
    ok &= (l == esq(mH(a), W)) and (l == dir_(mC(a), W)) and (J(W) == W)
res["T3_imagem_no_espelho_da_palavra"] = ok

# T4
ok = True
for _ in range(N):
    a, x = rmat(), rvec()
    ok &= (Fswap(esq(a, Fswap(x))) == dir_(a, x)) and (Fswap(dir_(a, Fswap(x))) == esq(a, x))
    ok &= (Fswap(W) == W)
    ok &= (esq(a, W) == dir_(mT(a), W))  # a mesma identidade lida do outro lado: o enunciado e' fechado pela troca
res["T4_troca_dos_fatores_fecha_o_conjunto"] = ok

# T5
unid = lambda i, k: [[ONE if (r == i and c == k) else ZERO for c in range(2)] for r in range(2)]
colsE = [[esq(unid(i, k), W)[p] for p in IDX] for (i, k) in IDX]
colsD = [[dir_(unid(i, k), W)[p] for p in IDX] for (i, k) in IDX]
res["T5_posto_4_esq"] = not (det4(colsE) == ZERO)
res["T5_posto_4_dir"] = not (det4(colsD) == ZERO)


def proj(v):
    n = (v[0].conj() * v[0] + v[1].conj() * v[1])
    return [[v[i] * v[j].conj() / n for j in range(2)] for i in range(2)]


def isotropico(v):
    return (v[0] * v[0] + v[1] * v[1]) == ZERO


def teste_face(v):
    p = proj(v)
    q = mSub(ID, p)
    face, coface = esq(p, W), esq(q, W)
    soma = {k: face[k] + coface[k] for k in IDX}
    peso_f = inner(W, face) / 2
    peso_c = inner(W, coface) / 2
    return {
        "p_idempotente": mMul(p, p) == p,
        "soma_igual_W": soma == W,
        "pesos_meio_meio": (peso_f == G(Fr(1, 2)) and peso_c == G(Fr(1, 2))),
        "J_fixa_a_face": J(face) == face,
        "J_leva_face_na_coface": J(face) == coface,
        "dirP_W_igual_coface": dir_(p, W) == coface,
        "isotropico": isotropico(v),
    }


casos = [
    ("v=(1,0) [eixo]", [ONE, ZERO]),
    ("v=(1,1) [real diagonal]", [ONE, ONE]),
    ("v=(1,i) [circular +]", [ONE, I]),
    ("v=(1,-i) [circular -]", [ONE, -I]),
    ("v=(2+i)*(1,i) [isotropico, escala complexa]", [G(2, 1), G(2, 1) * I]),
]
t6 = {}
for nome, v in casos:
    t6[nome] = teste_face(v)

# amostra aleatoria: dirP_W = coface  <=>  isotropico
equiv = True
n_iso = 0
for _ in range(N):
    v = [rnd(), rnd()]
    if (v[0] == ZERO and v[1] == ZERO):
        continue
    r = teste_face(v)
    equiv &= (r["dirP_W_igual_coface"] == r["isotropico"])
    equiv &= r["J_fixa_a_face"] and (not r["J_leva_face_na_coface"])
    equiv &= r["pesos_meio_meio"] and r["soma_igual_W"] and r["p_idempotente"]
    n_iso += r["isotropico"]
for _ in range(N):  # sobreamostra de isotropicos v = (l, +-i l)
    l = rnd()
    if l == ZERO:
        continue
    for s in (I, -I):
        v = [l, l * s]
        r = teste_face(v)
        equiv &= (r["dirP_W_igual_coface"] and r["isotropico"])
        equiv &= r["J_fixa_a_face"] and (not r["J_leva_face_na_coface"])
        n_iso += 1
res["T6_casos"] = t6
res["T6_equivalencia_dirP_coface_sse_isotropico_e_J_fixa_a_face"] = equiv
res["T6_n_isotropicos_testados"] = n_iso

res["N_por_teste"] = N
res["aritmetica"] = "exata (racionais de Gauss, fractions.Fraction); sem float"
res["leitura_dos_resultados"] = (
    "T1-T5 verdadeiros: os enunciados candidatos estao transcritos sem erro de indice. "
    "T6: J nao leva a face na coface (fixa a face); dir p W = esq(1-p) W so' para p isotropico (helicidade circular)."
)
todos = all(v for k, v in res.items() if k.startswith("T") and isinstance(v, bool))
res["TODOS_OS_BOOLEANOS_VERDADEIROS"] = bool(todos)

print(json.dumps(res, ensure_ascii=False, indent=1))
