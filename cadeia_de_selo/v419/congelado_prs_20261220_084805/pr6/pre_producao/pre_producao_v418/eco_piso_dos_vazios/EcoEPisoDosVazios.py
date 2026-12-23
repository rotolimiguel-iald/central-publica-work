# -*- coding: utf-8 -*-
"""EcoEPisoDosVazios.py -- modulo de PRE-PRODUCAO (v418), fora do selo.

Pedido do operador (15/12/2026): «o modulo conjugado ao DESI, porque o calculo e o mesmo».

O que este modulo faz
---------------------
Roda UMA so conta, `ler_razao_contra_betatgl`, para os dois observaveis:

  * ECO    -- a fracao que VOLTA  : |R|^2 = betatgl   (igualdade: o eco SATURA o piso)
  * VAZIO  -- a fracao que FICA   : rho_v / rho_media >= betatgl   (desigualdade: piso)

e confere numericamente o modelo que o kernel tipa em
`TGLExt.OEcoEOPisoDosVazios` (travessia unica; parede do ricochete).

Tres camadas, que NAO se misturam
---------------------------------
  [TEOREMA]     o que esta provado em Lean (citado por nome; aqui so conferido em numeros,
                e conferencia numerica NAO e prova);
  [HIPOTESE]    `HipoteseDaTravessiaUnica`: o que tenta sair do vazio cruza a fronteira UMA
                vez pelo canal da matriz-S em theta_Miguel e o peso refletido volta. Nao e
                derivada no kernel;
  [COMPARACAO]  leitura dos resultados JA SELADOS do um.py (piso dos vazios; ritos do eco)
                contra betatgl. Este modulo NAO emite veredito cientifico novo e NAO altera
                veredito selado: copia o veredito selado ao lado da leitura. Concordancia
                numerica nao e prova; `CONFIRMED` e `PROVED` sao vereditos proibidos.

betatgl e computado em runtime (betatgl = alpha * sqrt(e)); jamais literal.
Nao entra no um.py nem no selo: embutir e ato da maquina do operador.
"""
import json
import math
import os
import sys

# A unica constante de entrada: alpha de estrutura fina (CODATA 2018), a mesma do um.py
# (`ALPHA_FINE_CODATA_2018`). betatgl NUNCA e escrito como numero.
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3

VEREDITOS_PROIBIDOS = ("CONFIRMED", "PROVED", "CONFIRMADO", "PROVADO")


def betatgl():
    """betatgl = alpha * sqrt(e), em runtime."""
    return ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)


# --------------------------------------------------------------------------------------
# 1. O modelo que o kernel tipa (TGLExt.OEcoEOPisoDosVazios) -- as mesmas formulas
# --------------------------------------------------------------------------------------
def theta_miguel(beta):
    """thetaMiguel beta = arcsin(sqrt beta)  (TGLExt.thetaMiguel)."""
    return math.asin(math.sqrt(beta))


def peso_refletido(beta):
    """|R|^2 = sin^2(theta_Miguel)  (pesoRefletido; no kernel: = beta)."""
    return math.sin(theta_miguel(beta)) ** 2


def peso_transmitido(beta):
    """|T|^2 = cos^2(theta_Miguel)  (pesoTransmitido; no kernel: = 1 - beta)."""
    return math.cos(theta_miguel(beta)) ** 2


def resto_com_travessias(beta, n, fica, sai):
    """resto = fica + |R|^(2n) * sai  (restoComTravessias). n = 1 e a travessia unica."""
    return fica + peso_refletido(beta) ** n * sai


def conferir_modelo(beta, tol=1e-12):
    """Conferencia NUMERICA dos enunciados do kernel (nao e prova; a prova e o Lean)."""
    checks = {}
    checks["pesoRefletido_eq"] = abs(peso_refletido(beta) - beta) < tol
    checks["pesoTransmitido_eq"] = abs(peso_transmitido(beta) - (1.0 - beta)) < tol
    checks["refletido_add_transmitido"] = abs(peso_refletido(beta) + peso_transmitido(beta) - 1.0) < tol
    grade = [i / 20.0 for i in range(21)]
    piso_ok, saiu_ok, satura_ok = True, True, True
    for f in grade:                                  # media = 1, fica = f, sai = 1 - f
        r = resto_com_travessias(beta, 1, f, 1.0 - f)
        piso_ok &= (r >= beta - tol)
        saiu_ok &= abs((1.0 - r) - peso_transmitido(beta) * (1.0 - f)) < tol
        satura_ok &= ((abs(r - beta) < tol) == (f == 0.0))
    checks["o_piso_dos_vazios"] = piso_ok
    checks["o_que_saiu_e_o_transmitido"] = saiu_ok
    checks["o_piso_satura_sse_tudo_tentou_sair"] = satura_ok
    checks["a_parede_do_ricochete"] = all(
        resto_com_travessias(beta, n, 0.0, 1.0) < beta for n in range(2, 8))
    checks["o_piso_vale_sse_ha_no_maximo_uma_travessia"] = all(
        (all(resto_com_travessias(beta, n, f, 1.0 - f) >= beta - tol for f in grade)) == (n <= 1)
        for n in range(0, 8))
    duas = math.sin(2.0 * theta_miguel(beta)) ** 2
    checks["duas_travessias_coerentes"] = abs(duas - 4.0 * beta * (1.0 - beta)) < tol
    return {"estatuto": "CONFERENCIA_NUMERICA__NAO_E_PROVA__A_PROVA_E_O_LEAN",
            "modulo_lean": "TGLExt.OEcoEOPisoDosVazios",
            "checks": checks, "todos": all(checks.values())}


# --------------------------------------------------------------------------------------
# 2. A MESMA conta para os dois observaveis
# --------------------------------------------------------------------------------------
def ler_razao_contra_betatgl(nome, observavel, modo, estimativa, inferior, superior, beta,
                             fonte, veredito_selado, nota="", le_materia=True):
    """A conta unica: onde cai o intervalo [inferior, superior] de uma RAZAO em relacao a
    betatgl.

    modo = "PISO"      (vazio: a previsao e razao >= betatgl; so o lado de baixo fere)
    modo = "SATURACAO" (eco:   a previsao e razao  = betatgl; os dois lados ferem)

    le_materia = False marca um TRACADOR (galaxias): ele subestima a materia no nucleo do
    vazio (ressalva selada do um.py), entao um intervalo abaixo de betatgl NAO decide nada.

    Devolve so a POSICAO do intervalo; o veredito cientifico e o SELADO, copiado sem mudanca.
    """
    assert modo in ("PISO", "SATURACAO"), modo
    assert beta > 0.0 and inferior <= superior, (beta, inferior, superior)
    if superior < beta:
        posicao = "INTERVALO_ABAIXO_DE_BETATGL"
    elif inferior >= beta:
        posicao = "INTERVALO_ACIMA_DE_BETATGL"
    else:
        posicao = "INTERVALO_CONTEM_BETATGL"
    if modo == "PISO":
        fere = (posicao == "INTERVALO_ABAIXO_DE_BETATGL")
    else:
        fere = (posicao != "INTERVALO_CONTEM_BETATGL")
    if (not le_materia) and fere:
        fere = None                                   # tracador abaixo do piso: nao decide
    leitura = {
        "nome": nome, "observavel": observavel, "modo": modo,
        "razao_estimada": estimativa, "inferior": inferior, "superior": superior,
        "betatgl": beta, "razao_sobre_betatgl": (estimativa / beta if estimativa is not None else None),
        "posicao": posicao, "le_materia": le_materia, "intervalo_fere_a_previsao": fere,
        "fonte": fonte, "veredito_selado_copiado_sem_mudanca": veredito_selado,
        "estatuto": "COMPARACAO_COM_DADO_MEDIDO__NAO_E_TEOREMA",
    }
    if nota:
        leitura["nota"] = nota
    return leitura


def sob_a_hipotese(razao, beta):
    """[HIPOTESE] Leitura do vazio SOB `HipoteseDaTravessiaUnica` (media = 1):
    resto = fica + beta*sai, fica + sai = 1  =>  sai = (1 - resto)/(1 - beta).
    So faz sentido se beta <= razao <= 1; fora disso a hipotese nao acomoda o numero."""
    if razao is None or not (beta <= razao <= 1.0):
        return {"acomoda": False, "fracao_que_tentou_sair": None, "fracao_que_nunca_saiu": None}
    sai = (1.0 - razao) / (1.0 - beta)
    return {"acomoda": True, "fracao_que_tentou_sair": sai, "fracao_que_nunca_saiu": 1.0 - sai}


# --------------------------------------------------------------------------------------
# 3. Leitura dos resultados selados do um.py (um_absoluto.json)
# --------------------------------------------------------------------------------------
def _beta_confere(valor, beta):
    return (valor is not None) and abs(float(valor) - beta) <= 1e-12 * beta


def ler_vazios(core, beta):
    """Piso dos vazios: as razoes que o um.py ja mediu, cada uma com o seu veredito selado."""
    linhas, betas = [], []
    v11 = core.get("void_floor_v11")
    if v11:
        betas.append(v11.get("beta_floor"))
        for alg, r in sorted(v11.get("per_algorithm", {}).items()):
            linha = ler_razao_contra_betatgl(
                "void_floor_v11/" + alg, "razao de densidade (tracador: galaxias SDSS DR7) no nucleo do vazio",
                "PISO", r["rhat_cal"], r["L5"], r["U5"], beta,
                "um_absoluto.json:/core/void_floor_v11/per_algorithm/" + alg, v11.get("verdict"),
                nota="intervalo de 5 sigma; tracador de galaxias NAO e densidade de materia (ressalva selada)",
                le_materia=False)
            linha["sob_HipoteseDaTravessiaUnica"] = sob_a_hipotese(r["rhat_cal"], beta)
            linhas.append(linha)
    lrg = core.get("void_floor_lrg")
    if lrg and "primary" in lrg:
        betas.append(lrg.get("beta_floor"))
        p = lrg["primary"]
        linha = ler_razao_contra_betatgl(
            "void_floor_lrg/primary", "razao de densidade (tracador: LRG do DESI) no nucleo do vazio",
            "PISO", p["rhat_cal"], p["L5"], p["U5"], beta,
            "um_absoluto.json:/core/void_floor_lrg/primary", lrg.get("verdict"),
            nota="o veredito selado e INCONCLUSIVE_TRACER_SUPPRESSION: o tracador some do nucleo; "
                 "o intervalo abaixo de betatgl NAO e leitura de materia e NAO falsifica",
            le_materia=False)
        linha["sob_HipoteseDaTravessiaUnica"] = sob_a_hipotese(p["rhat_cal"], beta)
        linhas.append(linha)
    fin = core.get("void_floor_final")
    if fin and fin.get("rstar_interval_5sigma"):
        betas.append(fin.get("beta_floor"))
        lo, hi = fin["rstar_interval_5sigma"]
        linhas.append(ler_razao_contra_betatgl(
            "void_floor_final/rstar", "razao de densidade de MATERIA por lenteamento fraco (DESIVAST x cisalhamento)",
            "PISO", fin.get("rstar_mle"), lo, hi, beta,
            "um_absoluto.json:/core/void_floor_final", fin.get("verdict"),
            nota="unica rota que le materia; veredito selado inconclusivo por sistematicas"))
    canal = (core.get("final_verdict_machine", {}).get("channels", {}).get("void_floor_powered"))
    return {"linhas": linhas, "canal_final_selado": canal,
            "betatgl_dos_registros_confere_com_o_runtime": all(_beta_confere(b, beta) for b in betas) if betas else None}


def ler_ecos(core, beta):
    """Eco: os ritos selados medem a AMPLITUDE em unidades de sqrt(betatgl) (1 = previsto).
    A razao de ENERGIA e (a * sqrt(betatgl))^2 = a^2 * betatgl; a mesma conta do vazio le
    essa razao em modo SATURACAO."""
    linhas, betas = [], []
    for chave in ("gw_echo_rite", "gw_echo_kms_rite"):
        rito = core.get(chave)
        if not rito or "stack" not in rito:
            continue
        betas.append(rito.get("beta_runtime"))
        a, s = rito["stack"]["a_over_sqrt_beta"], rito["stack"]["sigma"]
        lo_a, hi_a = a - 5.0 * s, a + 5.0 * s
        lo2 = 0.0 if lo_a <= 0.0 <= hi_a else min(lo_a ** 2, hi_a ** 2)
        hi2 = max(lo_a ** 2, hi_a ** 2)
        linha = ler_razao_contra_betatgl(
            chave + "/stack", "razao de energia eco/onda = (A_eco/A_onda)^2, lei de atraso " + str(rito.get("delay_law")),
            "SATURACAO", a * a * beta, lo2 * beta, hi2 * beta, beta,
            "um_absoluto.json:/core/" + chave + "/stack", rito.get("verdict"),
            nota="intervalo de 5 sigma na amplitude, levado ao quadrado; a identificacao de |R| com "
                 "A_eco/A_onda de um remanescente de Kerr e [ONTO] (errata selada CT-03/GWECO-04); "
                 "a lei de atraso e [INPUT]")
        linha["amplitude_em_unidades_de_sqrt_betatgl"] = {"a": a, "sigma": s, "previsto": 1.0,
                                                          "sinal_previsto": -1.0}
        linhas.append(linha)
    fora = core.get("the_ledger_of_charges_v383", {}).get("echo_routes_outside_the_ledger")
    resumo_fora = None
    if fora:
        resumo_fora = {"n": fora.get("n"), "excluded_by_data": fora.get("excluded_by_data"),
                       "inconclusive": fora.get("inconclusive"),
                       "not_charges_of_the_theory": fora.get("not_charges_of_the_theory"),
                       "leitura": "o eco como COPIA ATRASADA com lei de atraso esta fora da cadeia (selado na v381/v383); "
                                  "no kernel, `a_parede_do_ricochete` diz o mesmo pelo lado do piso: retorno unico, nao ricochete"}
    return {"linhas": linhas, "eco_como_copia_atrasada_selado": resumo_fora,
            "betatgl_dos_registros_confere_com_o_runtime": all(_beta_confere(b, beta) for b in betas) if betas else None}


# --------------------------------------------------------------------------------------
# 4. O relato
# --------------------------------------------------------------------------------------
def rodar(caminho_um_absoluto=None):
    beta = betatgl()
    relato = {
        "modulo": "EcoEPisoDosVazios (pre-producao v418; fora do selo)",
        "betatgl": beta,
        "betatgl_fonte": "ALPHA_FINE_CODATA_2018 * sqrt(e), em runtime; jamais literal",
        "forma_comum": "RazaoComPiso betatgl: betatgl * todo <= parte",
        "TEOREMA": {
            "modulo_lean": "TGLExt.OEcoEOPisoDosVazios",
            "eco": "o_eco_satura: a razao do eco e exatamente betatgl (|R|^2 em thetaMiguel)",
            "vazio_condicional": "HipoteseDaTravessiaUnica.o_piso_dos_vazios: betatgl * media <= resto",
            "conjugacao_condicional": "o_eco_e_o_piso_do_vazio",
            "parede": ["a_reflexao_sozinha_nao_da_piso", "a_parede_do_ricochete",
                       "o_piso_vale_sse_ha_no_maximo_uma_travessia", "duas_travessias_coerentes"],
            "conferencia_numerica": conferir_modelo(beta),
        },
        "HIPOTESE": {
            "nome": "HipoteseDaTravessiaUnica",
            "por_extenso": "o vazio comeca na densidade media; o que tenta sair cruza a fronteira UMA vez pelo canal "
                           "da matriz-S em thetaMiguel(betatgl); o peso refletido volta ao vazio",
            "estatuto": "hipotese fisica, NAO derivada no kernel; o piso e teorema CONDICIONAL a ela",
        },
        "COMPARACAO": None,
        "vereditos_proibidos": list(VEREDITOS_PROIBIDOS),
        "nao_move": ["AFronteira", "gate", "selo", "vereditos selados do um.py"],
    }
    if caminho_um_absoluto is None or not os.path.isfile(caminho_um_absoluto):
        relato["COMPARACAO"] = {"estado": "AGUARDANDO_DADO",
                                "motivo": "um_absoluto.json nao encontrado; nenhuma comparacao feita (fail-closed)"}
        return relato
    with open(caminho_um_absoluto, "r", encoding="utf-8") as fh:
        doc = json.load(fh)
    core = doc.get("core", {})
    vazios, ecos = ler_vazios(core, beta), ler_ecos(core, beta)
    relato["COMPARACAO"] = {
        "estado": "LIDO_DOS_RESULTADOS_SELADOS",
        "fonte": os.path.basename(caminho_um_absoluto), "carimbo_da_fonte": doc.get("timestamp"),
        "vazio": vazios, "eco": ecos,
        "leitura": "mesma conta, dois observaveis. Este modulo so posiciona intervalos em relacao a betatgl e copia "
                   "o veredito selado; nao emite veredito novo. Concordancia numerica nao e prova.",
    }
    return relato


if __name__ == "__main__":
    aqui = os.path.dirname(os.path.abspath(__file__))
    caminho = sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, "..", "..", "um_absoluto.json")
    saida = rodar(caminho)
    destino = os.path.join(aqui, "EcoEPisoDosVazios_resultado.json")
    with open(destino, "w", encoding="utf-8") as fh:
        json.dump(saida, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print("betatgl (runtime) =", saida["betatgl"])
    print("conferencia numerica do modelo:", saida["TEOREMA"]["conferencia_numerica"]["todos"])
    comp = saida["COMPARACAO"]
    print("comparacao:", comp["estado"])
    if comp["estado"] == "LIDO_DOS_RESULTADOS_SELADOS":
        for bloco in ("vazio", "eco"):
            for l in comp[bloco]["linhas"]:
                print("  [%s] %-28s razao/betatgl = %s  %s  | selado: %s" % (
                    bloco, l["nome"], ("%.3f" % l["razao_sobre_betatgl"]) if l["razao_sobre_betatgl"] is not None else "-",
                    l["posicao"], (l["veredito_selado_copiado_sem_mudanca"] or "")[:60]))
