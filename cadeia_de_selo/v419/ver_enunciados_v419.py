# -*- coding: utf-8 -*-
"""ver_enunciados_v419.py -- (gerencia c1, 20/12/2026, by hand; reads only) prints, for the theorems the page R4 will cite, the doc comment
just above each one and its statement up to the ':=' (at most 14 lines), read from the clean forms (limpas\\TGLExt), so that every sentence of
the page is written against the statement and not against a summary.
usage: python -I -B -X utf8 ver_enunciados_v419.py <out.txt>"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "limpas", "TGLExt")
PEDIDO = {
    "Fronteira418/QWEN/ConstantesTGL.lean": ["β_TGL_pos", "β_TGL_lt_one", "β_TGL_da_emergencia"],
    "Fronteira418/QWEN/ALagrangianaDaTGL.lean": ["termo_nonneg", "lagrangiana_eq_zero_iff", "um_le_lagrangiana", "o_gap_e_um", "teoremaDoGap",
                                                 "kkt_no_nome", "com_nome_ha_kkt_de_residuo_zero", "convergenciaDoDual", "dual_sem_nome",
                                                 "sem_nome_o_dual_nao_tem_otimo", "com_nome_todo_multiplicador_e_otimo", "ponteComDecideSAT",
                                                 "ponteComDecideSAT_enunciado_original_falha", "conjecturaCotaPolinomial_falsa", "eusounada_ida",
                                                 "eusounadaEresiduoZero", "eusounadaEresiduoZero_enunciado_original_falha", "zeroDaLagrangiana_eq_decideSAT",
                                                 "a_lagrangiana_na_fita_e_a_fronteira", "a_escrita_com_o_leitor_e_polinomial", "o_leitor_existe",
                                                 "a_escrita_do_leitor_fecha"],
    "Fronteira418/QWEN/ConexaoKMSGKLS.lean": ["gerador_anula_os_nomes", "gerador_no_complemento", "gapEspectralPolinomial_vale", "o_projetor_le_o_nome",
                                             "a_seletora_anula_so_os_nomes", "passo_iterado", "o_sinal_negativo_apaga_o_que_nao_e_nome", "fluxo_iterado",
                                             "o_fluxo_da_lagrangiana_deixa_so_os_nomes"],
    "Fronteira418/QWEN/ADagonalDosNegativos.lean": ["a_diagonal_e_zero", "hessiana_nao_e_semidefinida"],
    "Fronteira418/QWEN/MapaDeBloqueios.lean": ["contagemBloqueios", "o_mapa_em_teorema"],
    "Fronteira418/ParedeEstrela.lean": ["estrela_nao_preserva_satisfacao"],
    "Fronteira418/PesoEstrela.lean": ["ponderada_nao_tem_zero_universal"],
    "Fronteira418/ParedeEusounada.lean": ["eusounada_universal_e_falso"],
    "Fronteira418/EusounadaCorrigida.lean": ["eusounada_existencial", "decideSAT_de_lagrange_zero", "lagrange_zero_de_decideSAT"],
    "Fronteira418/ComputabilidadeDoSentido.lean": ["fixa_primrec"],
    "Fronteira418/FixaOnTape.lean": ["fixa_run", "fixa_mass_le", "runSteps_le"],
    "Fronteira418/RodadaDoSentido.lean": ["custo_decisor_da_consulta"],
    "Fronteira418/ColetaDoSentido.lean": ["passoParcial_eq_passoSentido"],
    "Fronteira418/FiltrosDaResposta.lean": ["soFormula_resposta", "soBits_resposta"],
    "Fronteira418/GuardaResposta.lean": ["guardaDriver_pass"],
    "Fronteira418/SeletorLista.lean": ["nestedLoopOutput_corpoPacote"],
    "Fronteira418/SelecaoEntreMaquinas.lean": ["nestedLoopOutput_corpoPacoteFrame"],
    "Fronteira418/LoopEmbed.lean": ["loopMap_init", "loopMap_halt"],
    "Fronteira418/LoopMachine.lean": ["starts", "ends"],
    "Fronteira418/LoopBound.lean": ["loopClock_le_bound"],
    "Fronteira418/NomePorIteracao.lean": ["bits_iterate_reverse"],
    "Fronteira418/IteracaoDoSentido.lean": ["nome_da_iteracao", "leitorDoSentido_eq_iteracao"],
    "PombosNaFita418/ADiagonalDosNegativos.lean": ["php_sem_nome_para_todo_b", "um_pombo_num_buraco", "sem_a_diagonal_um_pombo_cabe"],
    "Fronteira418/QWEN/PombosFechamento.lean": ["phpVerdadeira_sem_nome", "phpVerdadeira_tem_nome", "a_diagonal_muda_o_sentido",
                                               "na_casa_dos_pombos_a_lagrangiana_nunca_zera"],
}


def main():
    out = []
    for rel, nomes in PEDIDO.items():
        p = os.path.join(BASE, *rel.split("/"))
        src = open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")
        linhas = src.split("\n")
        out.append("=" * 100)
        out.append(rel)
        for n in nomes:
            k = next((i for i, ln in enumerate(linhas) if re.match(r"\s*(?:private\s+)?(?:theorem|lemma)\s+%s(?![A-Za-z0-9_'])" % re.escape(n), ln)), None)
            if k is None:
                out.append("  !! NAO ACHADO: %s" % n)
                continue
            doc = []
            j = k - 1
            while j >= 0 and linhas[j].strip() and not linhas[j].strip().startswith(("theorem", "lemma", "def ", "end", "namespace")):
                doc.insert(0, linhas[j])
                j -= 1
                if len(doc) > 8:
                    break
            corpo = []
            for ln in linhas[k:k + 14]:
                corpo.append(ln)
                if ":=" in ln or ln.rstrip().endswith(" by"):
                    break
            out.append("-- %s" % n)
            out += ["   | " + x for x in doc if "/-" in "".join(doc)]
            out += ["   " + x for x in corpo]
    open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("ok", sum(len(v) for v in PEDIDO.values()), "teoremas pedidos;", sum(1 for x in out if x.startswith("  !!")), "nao achados")


if __name__ == "__main__":
    main()
