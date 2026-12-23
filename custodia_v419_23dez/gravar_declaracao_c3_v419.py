"""Grava decisoes\\CADEIA_DE_SELO_FORA_DA_FAIXA_v419.json (a custódia, 23/12/2026), a partir do candidato do C3 e do exame.

Números lidos dos dois JSON (nunca digitados). Não sobrescreve: se o arquivo existe com outros bytes, recusa.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v419_23dez"
CAND = W / "C3_CADEIA_FORA_DA_FAIXA_v419_candidato.json"
EXAME = W / "exame_c3_cadeia_v419.json"
DEC = CEN / "work" / "custodia_G1" / "decisoes" / "CADEIA_DE_SELO_FORA_DA_FAIXA_v419.json"


def sha16(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


def ponto(n):
    return "{:,}".format(n).replace(",", ".")


def main():
    c = json.loads(CAND.read_text(encoding="utf-8"))
    e = json.loads(EXAME.read_text(encoding="utf-8"))
    assert c["versao"] == e["versao"] == "v419"
    assert c["arquivos_no_cofre"] == e["arquivos_no_cofre"] and c["lista_sha256"] == e["lista_sha256"]
    assert not e["faltam_no_disco"]
    pp = e["por_pasta"]
    snaps = sorted(k for k in pp if k.startswith("congelado_prs_"))
    nsnap = sum(pp[k]["arquivos"] for k in snaps)
    comp = e["congelados"]
    k1 = "%s x %s" % (snaps[0], snaps[1])
    k2 = "%s x %s" % (snaps[1], snaps[2])
    exame = [
        "A pergunta da guarda: diretório de ensaio novo entrando calado? Resposta do exame: não. A lista tem %s arquivos (%s bytes; o maior, %s, tem %s bytes), "
        "todos no disco; o candidato do C3 (C3_CADEIA_FORA_DA_FAIXA_v419_candidato.json, sha16 %s) e o exame (exame_c3_cadeia_v419.json, sha16 %s, do "
        "script exame_c3_cadeia_v419.py, na pasta de trabalho da custódia da v419) conferem a contagem e o sha256 da lista."
        % (ponto(e["arquivos_no_cofre"]), ponto(e["bytes"]), e["maior"]["rel"], ponto(e["maior"]["bytes"]), sha16(CAND), sha16(EXAME)),
        "A v419 traz 310 módulos novos no kernel, vindos das PRs do ramo do autor e do canal da gerência (HANDOFF_v419_CUSTODIA.md, sha16 %s, item 7 de «Para a "
        "sessão de custódia»). Os três instantâneos congelados das PRs somam %s arquivos: %s. O handoff cita os três pelo nome (no parágrafo do tamanho da pasta "
        "da cadeia) e diz que os módulos vieram do de 22h25 (MANIFESTO_PRS.json, sha16 %s)."
        % (e["handoff_sha16"], ponto(nsnap), "; ".join("%s (%s arquivos, MANIFESTO_PRS.json sha16 %s)" % (k, ponto(pp[k]["arquivos"]), e["manifesto_prs_sha16"][k]) for k in snaps),
           e["manifesto_prs_sha16"][snaps[2]]),
        "Os três congelados são registros datados da mesma árvore, não sobra: %s: %s comuns, %s idênticos, %s só no segundo, %s só no primeiro; %s: %s comuns, %s "
        "idênticos, %s só no segundo, %s só no primeiro. Ficam os três, como os dois congelados datados da v417."
        % (k1, comp[k1]["comuns"], comp[k1]["comuns_identicos"], comp[k1]["so_no_segundo"], comp[k1]["so_no_primeiro"],
           k2, comp[k2]["comuns"], comp[k2]["comuns_identicos"], comp[k2]["so_no_segundo"], comp[k2]["so_no_primeiro"]),
        "As outras pastas e onde cada uma está citada nos registros da cadeia: gerencia_v419 (%s arquivos; MANIFESTO_GERENCIA_v419.json, citado no handoff, "
        "e PEDRAS_PRS_v419.json); integradas e limpas (%s e %s; os 310 módulos, integrados e limpos, como na v417; NOTAS_DA_MONTAGEM_v419.md, trocas_v419.json); "
        "o_que_fica_claro_v419 (%s; as páginas pinadas pelo candidato); maquina_tripla_21dez (%s; a pedra da máquina, rota de 21/12); bancada_do_conversor_txt "
        "(%s; o conversor do TXT do artigo, citado na REVISAO_FINAL_v419.md); bancada_da_placa_de_video (%s; o procedimento da placa, citado na REVISAO_FINAL_v419.md); "
        "ensaio_handoff (%s; os ensaios do handoff, NOTAS_DA_MONTAGEM_v419.md); revisao (%s; o manifesto da revisão R1, citado em REVISAO_APROVADA_v419.json) e "
        "revisao_gerencia (%s; a revisão da gerência R1 e a aprovação, citadas na REVISAO_FINAL_v419.md); selo_base_v418 (%s; "
        "o selo da v418 usado como base dos ensaios, CADEIA_v419_DIFERENCAS.json); e %s arquivos no primeiro nível (recibos, conferências e ensaios da cadeia)."
        % (ponto(pp["gerencia_v419"]["arquivos"]), pp["integradas"]["arquivos"], pp["limpas"]["arquivos"], pp["o_que_fica_claro_v419"]["arquivos"],
           pp["maquina_tripla_21dez"]["arquivos"], pp["bancada_do_conversor_txt"]["arquivos"], pp["bancada_da_placa_de_video"]["arquivos"],
           pp["ensaio_handoff"]["arquivos"], pp["revisao"]["arquivos"], pp["revisao_gerencia"]["arquivos"], pp["selo_base_v418"]["arquivos"],
           pp["(primeiro nivel)"]["arquivos"]),
        "O que fica fora da cópia segue a regra do C3, sem mudança (a pasta kernel da cadeia; o kernel vai inteiro em tgl_kernel_v419). A guarda não afrouxa: "
        "esta declaração vale só para a v419 e só para esta lista exata; um arquivo a mais ou a menos faz o C3 parar de novo.",
    ]
    d = {
        "versao": "v419",
        "arquivos_no_cofre": c["arquivos_no_cofre"],
        "lista_sha256": c["lista_sha256"],
        "anterior": {"versao": c["anterior"], "arquivos_no_cofre": c["arquivos_no_cofre_anterior"], "razao": c["razao"]},
        "por": "claude-site-custodia (a custódia), 23/12/2026, depois de o C3 parar com a lista exata no candidato (C3_CADEIA_FORA_DA_FAIXA_v419_candidato.json, sha16 %s)" % sha16(CAND),
        "exame": exame,
    }
    b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if DEC.exists():
        if DEC.read_bytes() == b:
            print("ja existe, igual")
            return 0
        raise SystemExit("RECUSA: %s existe com outros bytes" % DEC)
    if "--aplicar" not in sys.argv:
        print(b.decode("utf-8"))
        print("SECO: nada gravado (%d B)" % len(b))
        return 0
    tmp = DEC.with_name(DEC.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, DEC)
    print("gravado:", DEC, len(b), hashlib.sha256(b).hexdigest()[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
