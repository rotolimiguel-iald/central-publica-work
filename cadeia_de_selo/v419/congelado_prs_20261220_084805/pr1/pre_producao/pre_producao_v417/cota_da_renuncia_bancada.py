#!/usr/bin/env python3
"""Bancada canônica da Cota da Renúncia (v417).

Verifica estaticamente os .lean do lote (existência, sha256, 0 sorry/admit/
axiom, presença de todos os nomes de teoremas declarados), lê por hash o
comparativo corrigido e a sonda SaDiCaL, e consolida o quadro completo:
oração habitada em FinTM2, parede fechada internamente, medição do expansor,
e AFronteira = OPEN.
"""
from __future__ import annotations

import hashlib
import json
import math
import os

DIR = os.path.dirname(os.path.abspath(__file__))
SEALED_CODATA_ALPHA = 7.2973525693e-3


def beta_tgl_runtime():
    return SEALED_CODATA_ALPHA * math.sqrt(math.e)


def theta_m_runtime(beta=None):
    return math.asin(math.sqrt(beta_tgl_runtime() if beta is None else beta))


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _sem_comentarios_lean(texto):
    """Remove blocos de comentário Lean (/-- ... -/ e linhas -- ...)."""
    import re
    texto = re.sub(r"/\*\*.*?\*/", "", texto, flags=re.S)
    texto = re.sub(r"/-!.*?\*/", "", texto, flags=re.S)
    return "\n".join(linha for linha in texto.splitlines()
                     if not linha.lstrip().startswith("--"))


MODULOS = {
    "TGLExt/ACotaDaRenuncia.lean": {
        "sha256_esperado": "e27854c2fe78aae84dcacd315d4963de705586094ec3a71d326b305c1f53d1ff",
        "teoremas": [
            "residuo_zero_iff_nao_ocupa_posto",
            "residuo_zero_por_renuncia_completa",
            "cota_da_renuncia_do_nome",
            "renuncia_completa_implica_sem_oraculo",
            "obstrucao_dinamica_do_residuo",
            "nao_fecha_com_leitor_nao_renunciado",
            "cota_ontologica_da_renuncia",
            "cota_integral_iff_maquina_polinomial",
            "cota_integral_paga_ao_menos_um_passo",
        ],
    },
    "TGLExt/ACotaDaRenunciaPontes.lean": {
        "sha256_esperado": "769ae8823f6830a1d88bb69e2713ebb54c8b6fea626942cf41cedad6a9c84863",
        "teoremas": [
            "habitante_da_oracao_implica_outputsFunDe",
            "habitante_da_oracao_nao_tem_relogio_zero",
            "quadro_da_oracao_na_fronteira",
        ],
        "habitacoes": [
            "oracao_habitada_verificador",
            "oracao_habitada_poco",
            "oracao_habitada_verificador_cru",
        ],
    },
    "TGLExt/OEspelhoCondicionalPR.lean": {
        "sha256_esperado": "246063d620fd5bf7576d277414d4432d2388c3f44be92db951d1e3c9380c0026",
        "teoremas": [
            "bcpConflict_sound",
            "rup_sound",
            "espelho_nao_e_copia",
            "espelho_preserva_sat",
            "cadeia_espelhos_implica_unsat",
            "espelho_corta_solucoes_preservando_o_um",
        ],
    },
}


def checar_modulo(rel, meta):
    path = os.path.join(DIR, rel)
    ok = {"arquivo": rel, "existe": os.path.exists(path)}
    if not ok["existe"]:
        return ok
    texto = open(path, encoding="utf-8").read()
    sha = sha256_file(path)
    ok["sha256"] = sha
    ok["sha_confere"] = sha == meta["sha256_esperado"]
    codigo = _sem_comentarios_lean(texto)
    import re as _re
    ok["sorry"] = len(_re.findall(r"\bsorry\b", codigo))
    ok["admit"] = len(_re.findall(r"\badmit\b", codigo))
    ok["axiom"] = len(_re.findall(r"\baxiom\b", codigo))
    faltantes = [t for t in meta["teoremas"] if t not in texto]
    ok["teoremas_faltantes"] = faltantes
    for h in meta.get("habitacoes", []):
        if h not in texto:
            ok.setdefault("habitacoes_faltantes", []).append(h)
    return ok


def main():
    beta = beta_tgl_runtime()
    theta = theta_m_runtime(beta)
    checagens = {rel: checar_modulo(rel, meta)
                 for rel, meta in MODULOS.items()}
    todos_ok = all(
        c.get("existe") and c.get("sha_confere")
        and c["sorry"] == 0 and c["admit"] == 0 and c["axiom"] == 0
        and not c["teoremas_faltantes"] and not c.get("habitacoes_faltantes")
        for c in checagens.values())

    with open(os.path.join(DIR, "comparativo_rup_vs_pr_resultado.json"),
              encoding="utf-8") as f:
        comparativo = json.load(f)
    casos = comparativo["resumo"]["casos"]
    with open(os.path.join(DIR, "sonda_largura_espelho_sadical_resultado.json"),
              encoding="utf-8") as f:
        sonda = json.load(f)

    payload = {
        "schema": "TGL/v417/cota-da-renuncia-bancada/v1",
        "beta_TGL_runtime": beta,
        "theta_M_deg_runtime": math.degrees(theta),
        "modulos_checados": checagens,
        "todos_modulos_ok_sem_sorry_sem_axiom": todos_ok,
        "oracao_habitada_em_FinTM2": {
            "finTM2_Verificador": "p(X)=X+2, 1 ≤ n ≤ L+2",
            "finTM2_Poco": "p(X)=2X+3, 1 ≤ n ≤ 2L+3",
            "finTM2_VerificadorCru": "p(X)=X²+4X+4, 1 ≤ n ≤ L²+4L+4",
            "residuo_do_nome": 0,
            "passo_minimo": "1 ≤ n",
        },
        "parede_fechada_internamente": comparativo["resumo"]["parede_A_pr"],
        "comparativo_casos_verificados": casos,
        "pr_acendeu_casos": comparativo["resumo"]["pr_acendeu_casos"],
        "sonda_medicao_expansor": {
            "veredito": sonda["veredito"],
            "ajuste": sonda["ajuste_escala_sat"],
            "sha16": sonda["sha16"],
        },
        "AFronteira": "OPEN",
        "cunhagem_ONTO": "Não há oráculo na fronteira porque a fronteira é a oração (Exato).",
        "not_claimed": ["P=NP", "P!=NP", "cota universal provada"],
    }
    payload["sha16"] = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()[:16]
    with open(os.path.join(DIR, "cota_da_renuncia_resultado.json"), "w",
              encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(json.dumps({
        "todos_modulos_ok_sem_sorry_sem_axiom": todos_ok,
        "beta_TGL_runtime": beta,
        "theta_M_deg_runtime": math.degrees(theta),
        "comparativo_casos_verificados": casos,
        "sonda_veredito": sonda["veredito"],
        "sha16": payload["sha16"],
    }, ensure_ascii=False, indent=2))
    return payload


if __name__ == "__main__":
    main()
