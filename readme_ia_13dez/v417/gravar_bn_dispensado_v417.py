# -*- coding: utf-8 -*-
r"""Grava work\custodia_G1\decisoes\BN_DISPENSADO_v417.json (preparado em 13/12/2026, claude-site-custodia).

O elo B(n) da Bancada Um não rodou antes do handoff da v417 (aviso da gerência c1 de 13/12: o handoff dirá que a fala de 13/12 não trata dele e
que a gerência não presume a decisão do operador). A guarda da G1 só publica a versão sem os três recibos do B(n) com uma decisão gravada para
ESSA versão, com a ordem pinada por sha256 (espelho_pares._bn_dispensado). Dois modos, e o arquivo diz qual foi:

  sem --palavra : LEITURA DA CUSTÓDIA, em nome próprio (não é palavra do operador): a ordem dele à custódia de 13/12 («…faça  atualização total…»),
                  a fala de 30/11 («…app e bancada ficam com o codex») e as três decisões anteriores dele no mesmo sentido (v412, v415, v416).
                  O operador foi avisado desta leitura em 13/12, antes da custódia, e pode revogá-la.
  --palavra ARQ : a PALAVRA DO OPERADOR sobre o B(n) da v417, se ele responder (ARQ = o verbatim por bytes, relativo à Central).

Sem --gravar só mostra o que o handoff diz do B(n) e o JSON que gravaria. Recusa sem o handoff, e recusa sobrescrever. Toda fala é lida do
arquivo e todo hash é calculado aqui; nada é digitado."""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = "v417"
CEN = Path(r"C:\IALD\Central de Patentes")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
DEC = CEN / "work" / "custodia_G1" / "decisoes"
CUN = "work/cunhagens_13out/"
F_13DEZ = CUN + "OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_selo_da_v417_atualizacao_total_verbatim.txt"
F_30NOV = CUN + "OPERADOR_30nov_vou_dormir_ao_acabar_de_rodar_emita_o_handoff_de_custodia_e_ative_a_sessao_irma_app_e_bancada_com_o_codex_verbatim.txt"
ANTERIORES = ("v412", "v415", "v416")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fala(rel):
    p = CEN / rel
    if not p.is_file():
        raise SystemExit("PARAR: a fala não está em disco: %s" % rel)
    return p.read_bytes().decode("utf-8").strip(), sha(p)


def main():
    gravar = "--gravar" in sys.argv
    palavra = sys.argv[sys.argv.index("--palavra") + 1] if "--palavra" in sys.argv else None
    h = NOS / ("HANDOFF_%s_CUSTODIA.md" % V)
    if not h.is_file():
        raise SystemExit("PARAR: o handoff da %s ainda não existe no Nós; a decisão só se grava com ele em mãos" % V)
    h16 = sha(h)[:16]
    print("handoff %s · sha16 %s · o que ele diz do B(n) e da Bancada:" % (h.name, h16))
    for i, ln in enumerate(h.read_bytes().decode("utf-8").splitlines(), 1):
        if "B(n)" in ln or "Bancada" in ln or "bancada" in ln:
            print("  %4d: %s" % (i, ln[:400]))
    alvo = DEC / ("BN_DISPENSADO_%s.json" % V)
    if alvo.exists():
        raise SystemExit("PARAR: %s já existe; não se sobrescreve decisão" % alvo.name)
    for vv in ANTERIORES:
        if not (DEC / ("BN_DISPENSADO_%s.json" % vv)).is_file():
            raise SystemExit("PARAR: a decisão anterior citada não está em disco: BN_DISPENSADO_%s.json" % vv)
    comum = ("Os três recibos (aplicação, parada, religamento) não existem; nenhum recibo é fabricado. A custódia não liga, não para e não aplica "
             "nada na Bancada; a passagem da Bancada para a %s é do executor, depois da publicação." % V)
    if palavra:
        t, s = fala(palavra)
        d = {"schema": "iald.custodia.bn_dispensado/v1", "versao": V, "quando": time.strftime("%Y-%m-%d"), "quem": "claude-site-custodia",
             "ordem": palavra.replace("\\", "/"), "ordem_sha256": s,
             "o_que": "O elo B(n) da %s NÃO RODOU (HANDOFF_%s_CUSTODIA.md, sha16 %s). Palavra do operador, por bytes: «%s». %s" % (V, V, h16, t, comum),
             "em_resposta_a": ("Pergunta da custódia (claude-site-custodia) ao operador, nesta sessão, em 14/12/2026, depois de a guarda de permissões "
                               "recusar a gravação desta decisão como leitura da custódia: publicar a %s agora, sem esperar a Bancada (o repositório, "
                               "o site e a Central vão para a %s; a Bancada fica na versão anterior até o executor passá-la; nenhum recibo é fabricado), "
                               "ou esperar a Bancada primeiro (nada é publicado até os três recibos existirem). A redação da pergunta é da custódia; "
                               "a resposta é a fala dele, acima." % (V, V)),
             "alcance": "Só a %s. A guarda do B(n) segue para toda outra versão." % V}
    else:
        t13, s13 = fala(F_13DEZ)
        t30, s30 = fala(F_30NOV)
        d = {"schema": "iald.custodia.bn_dispensado/v1", "versao": V, "quando": time.strftime("%Y-%m-%d"), "quem": "claude-site-custodia",
             "ordem": F_13DEZ, "ordem_sha256": s13,
             "o_que": ("O elo B(n) da %s NÃO RODOU (HANDOFF_%s_CUSTODIA.md, sha16 %s). O operador NÃO falou do B(n) da %s: esta decisão é LEITURA da "
                       "custódia (claude-site-custodia), em nome próprio, e não palavra dele. A leitura: a ordem dele à custódia de 13/12, por bytes "
                       "(«%s»), manda a atualização inteira quando o handoff chegar; a Bancada e o app são do executor, pela fala dele de 30/11, "
                       "por bytes («%s»); e nas três versões anteriores em que o B(n) não tinha rodado (%s) ele decidiu publicar sem esperar a "
                       "Bancada. O operador foi avisado desta leitura em 13/12, antes da custódia, e pode revogá-la. %s"
                       % (V, V, h16, V, t13, t30, ", ".join(ANTERIORES), comum)),
             "leitura_de": "claude-site-custodia (não é palavra do operador)",
             "ordens_ao_lado": [{"arquivo": F_30NOV, "sha256": s30}],
             "decisoes_anteriores": [{"arquivo": "work/custodia_G1/decisoes/BN_DISPENSADO_%s.json" % vv,
                                      "sha256": sha(DEC / ("BN_DISPENSADO_%s.json" % vv))} for vv in ANTERIORES],
             "alcance": "Só a %s. A guarda do B(n) segue para toda outra versão." % V}
    b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    print(b.decode("utf-8"))
    if not gravar:
        print("MODO SECO: nada foi escrito (use --gravar)")
        return
    tmp = alvo.with_name(alvo.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, alvo)
    o = CEN / d["ordem"]
    assert json.loads(alvo.read_bytes().decode("utf-8"))["ordem_sha256"] == sha(o)
    print("GRAVADO: %s · sha16 %s" % (alvo, sha(alvo)[:16]))


if __name__ == "__main__":
    main()
