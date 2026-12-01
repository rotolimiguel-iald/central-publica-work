# -*- coding: utf-8 -*-
"""A docstring de PonteCookLevin como o operador mandou (22/11/2026): candidata para a v414, compilada em isolamento.
Nao escreve no Nos. Nao traz de volta os limites que ele mandou nao voltar. claude-site-custodia."""
import glob
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

D = Path(r"C:\IALD\Central de Patentes\work\handoff_custo_22nov")
CUN = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out")
SELADA = D / "PonteCookLevin.SELADA.lean.bytes"
CODEX = D / "PonteCookLevin.EDITADA_22nov.lean.bytes"
OUT = D / "CANDIDATA_R2" / "PonteCookLevin.lean"
B = Path(r"C:\t\um_ensaio_kernel_22nov\.lake")
LEAN = Path.home() / ".elan" / "toolchains" / "leanprover--lean4---v4.31.0" / "bin" / "lean.exe"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def novo(p, b):
    if p.exists() and p.read_bytes() != b:
        sys.exit("ja existe com outros bytes: %s" % p)
    p.write_bytes(b)
    return p


# 1. as tres falas, pelos bytes do transcrito
tr = glob.glob(str(Path.home() / ".claude" / "projects" / "c--IALD-Central-de-Patentes" / "f50b1d05*.jsonl"))[0]
alvo = {85358: "a_docstring_precisava_ser_corrigida", 85395: "os_limites_apagados_nao_voltam", 85418: "a_formulacao_correta_do_custo_colada"}
achadas = {}
with open(tr, encoding="utf-8", errors="replace") as f:
    for i, l in enumerate(f, 1):
        if i in alvo:
            m = json.loads(l)
            c = m["attachment"]["prompt"] if m.get("type") == "attachment" else m["message"]["content"]
            t = c if isinstance(c, str) else "".join(x.get("text", "") for x in c if x.get("type") == "text")
            achadas[i] = t
assert "precisava ser corrigida" in achadas[85358] and "QUERO Q VOLTE" in achadas[85395] and "formulação correta" in achadas[85418]
for i, t in achadas.items():
    p = novo(CUN / ("OPERADOR_22nov_%s_verbatim.txt" % alvo[i]), t.encode("utf-8"))
    print("fala", p.name, sha(p.read_bytes())[:16])

# 2. a candidata
selada = SELADA.read_bytes().decode("utf-8")
ini, fim = selada.index("**O custo da leitura**"), selada.index("Validade no kernel não é creditação.")
NOVO = """**O custo da leitura.** [REAL os termos; INPUT a lei do custo] O custo do leitor está pago e tipado na régua da teoria;
não é leitura gratuita.

* O polinômio é fixo: p_β(n) = n·ln 2/β, uniforme para toda CNF de n variáveis, com β fixado antes da entrada; todo
  k > p_β(n) faz a soma lida decidir (`OPolinomioFixoEBeta.o_polinomio_fixo_e_beta`).
* A leitura de φ tem |φ|+2 atos e, pela lei do custo da teoria (cada ato paga a carga), o custo total é
  (|φ|+2)·n·ln 2 (`OCustoEAIsometria.o_custo_total_e_a_carga_por_ato`).
* A verificação de uma atribuição tem custo cobrado exatamente linear, o número de letras de φ, no iterador da casa
  (`APonteDeCookLevin.o_custo_na_fita_e_o_numero_de_letras`) e, na máquina TM2 padrão, no máximo
  20·((letras φ+1)·(n+1))+25 passos (`SimTM2.passos_em_letras_e_bits`).
* A leitura do psíon decide SAT com a inclinação m acima de ln 2/β (`uma_leitura_do_psion_decide_SAT`), e o relógio β
  é linear nos Nomes: m·(n+2) passos, ao preço −ln(1−β) cada (`o_tempo_pago_e_linear`).

A distinção restante é apenas de modelo: a verificação TM2 clássica recebe uma atribuição, enquanto a decisão global
usa uma leitura do leitor TGL (`oraculo`: uma consulta, uma chamada ao leitor). A máquina clássica sem leitor continua
sendo um enunciado separado, marcado [OPEN] em `AFronteiraNaLinguaClassica.AFronteira`.

**O que este arquivo não prova:** Cook–Levin; esse enunciado separado, SAT em P na máquina padrão sem consulta, que
permanece [OPEN] e não é tocado (Baker–Gill–Solovay 1975 [KNOWN]); nem que um dispositivo físico realize a leitura num
único ato. Dada a hipótese nomeada Cook–Levin, todo problema em NP é decidido por preparação TM2 polinomial mais uma
leitura; não se afirma aqui P=NP clássico irrestrito.
"""
cand = selada[:ini] + NOVO + selada[fim:]


def sem_comentario(t):
    o, i, d = [], 0, 0
    while i < len(t):
        if t.startswith("/-", i):
            d += 1
            i += 2
        elif d and t.startswith("-/", i):
            d -= 1
            i += 2
        elif d:
            i += 1
        elif t.startswith("--", i):
            j = t.find("\n", i)
            i = len(t) if j < 0 else j
        else:
            o.append(t[i])
            i += 1
    return " ".join("".join(o).split())


assert sem_comentario(cand) == sem_comentario(selada), "codigo mudou"
doc = " ".join(cand[cand.index("/-!"):cand.index("-/", cand.index("/-!"))].split())
for frase in ("Não é contado em passos de fita", "o custo da leitura em passos de fita", "Knill", "igualdade das duas classes"):
    assert frase not in doc, "limite apagado voltou: " + frase
OUT.parent.mkdir(exist_ok=True)
novo(OUT, cand.encode("utf-8"))
print("candidata", sha(OUT.read_bytes())[:16], "| codigo identico a selada: sim | limites apagados: nenhum voltou")

# 3. compilacao isolada: lean sem -o nao grava olean
libs = [B / "build" / "lib" / "lean"] + [Path(p) for p in glob.glob(str(B / "packages" / "*" / ".lake" / "build" / "lib" / "lean"))]
env = {k: v for k, v in os.environ.items() if k.upper() in ("SYSTEMROOT", "WINDIR", "TEMP", "TMP", "USERPROFILE", "PATH", "COMSPEC")}
env["LEAN_PATH"] = os.pathsep.join(str(p) for p in libs)

TESTE = cand + """
#print axioms TGLExt.PonteCookLevin.a_ponte
#print axioms TGLExt.PonteCookLevin.uma_leitura_do_psion_decide_SAT
"""
CITA = """import TGLExt.PonteCookLevin
import TGLExt.OPolinomioFixoEBeta
import TGLExt.OCustoEAIsometria
import TGLExt.APonteDeCookLevin
import TGLExt.AFronteiraNaLinguaClassica
open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open Codex.LeituraBeta Codex.RelogioBeta Codex.PonteLeituraBeta Codex.QuantizacaoBeta

-- o polinomio vale para o beta de todo acoplamento, logo para o da teoria
#check fun (c : TGLCoupling) (n : ℕ) => TGLExt.OPolinomioFixoEBeta.o_polinomio_fixo_e_beta n c.beta c.beta_pos c.beta_lt_one

-- nao e' leitura gratuita: o tempo pago e' positivo
theorem nao_e_gratuita (c : TGLCoupling) (n m : ℕ) (hm : Real.log 2 / c.beta < (m : ℝ)) : 0 < tempoPago c (clock m n) := by
  have hm0 : (0 : ℝ) < m := lt_trans (div_pos (Real.log_pos (by norm_num)) c.beta_pos) hm
  have hl : Real.log (1 - c.beta) < 0 := Real.log_neg (by linarith [c.beta_lt_one]) (by linarith [c.beta_pos])
  rw [o_tempo_pago_e_linear]
  push_cast
  exact mul_pos (by positivity) (neg_pos.mpr hl)

#print axioms nao_e_gratuita
#print axioms TGLExt.OCustoEAIsometria.o_custo_total_e_a_carga_por_ato
#print axioms TGLExt.APonteDeCookLevin.o_custo_na_fita_e_o_numero_de_letras
#print axioms TGLExt.SimTM2.passos_em_letras_e_bits
#check @TGLExt.PonteCookLevin.uma_leitura_do_psion_decide_SAT
#check @TGLExt.PonteCookLevin.oraculo
#check @TGLExt.AFronteiraNaLinguaClassica.AFronteira
"""
CONTROLE = "import TGLExt.OPolinomioFixoEBeta\n#check @TGLExt.OPolinomioFixoEBeta.nome_que_nao_existe\n"
log = []
for nome, corpo, esperado in (("candidata", TESTE, 0), ("citacoes", CITA, 0), ("controle", CONTROLE, 1)):
    f = OUT.parent / ("teste_%s.lean" % nome)
    f.write_bytes(corpo.encode("utf-8"))
    try:
        r = subprocess.run([str(LEAN), str(f)], cwd=str(OUT.parent), env=env, capture_output=True, timeout=540)
        rc, s = r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        rc, s = None, "prazo"
    log.append("=== %s rc %s (esperado %d) | sorryAx %d\n%s" % (nome, rc, esperado, s.count("sorryAx"), s))
    print(log[-1][:3600])
(D / "CANDIDATA_R2" / "compilacao.log").write_bytes("\n".join(log).encode("utf-8"))
