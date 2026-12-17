"""Anchored changes for the candidate. This module runs only at build time."""
from pathlib import Path
from rehearse import HERE, DECISIONS, HISTORY, read, pin

def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError('Anchor missing or duplicated: ' + old[:90])
    return text.replace(old, new)

def late_checks():
    # Freeze only read and verified inputs. The operator's future decision is deliberately absent.
    decisions = {}
    for version in ('v416','v417'):
        path = DECISIONS / ('BN_DISPENSADO_' + version + '.json')
        doc = read(path)
        if doc['versao'] != version or pin(DECISIONS.parents[2]/doc['ordem'])['sha256'] != doc['ordem_sha256']:
            raise ValueError('Dispensation mismatch: ' + version)
        decisions[version] = pin(path)['sha256']
    return ('DISPENSAS_417 = ' + repr(decisions) + '\n'
            'RETROSPECTIVA_415 = ' + repr(pin(HISTORY)) + '\n'
            'CADEIA_417 = ' + repr(pin(HERE/'CADEIA_V415_V417.json')['sha256']) + '\n'
            + CHECKS)

CHECKS = r'''
# The candidate is locked to rehearsal until reviewed by c1. Never stand in for a pre-seal receipt.
def conferir_recuperacao_417(a, anterior, cadeia, nos_info):
    if not a.sandbox or a.modo != "ensaio":
        raise Recusa("RECUPERACAO_417_SEM_DELIBERACAO: somente ensaio em copia")
    if (a.fase != "pos_selo" or a.versao != "v417" or a.sem_bateria or a.forcar_regeracao
            or a.reparo_de_pino or a.recibo_pre_selo or a.recibo_pre_selo_sha256 or a.evento
            or a.eventos or a.evento_hash or a.selo_anterior or a.kernel_manifesto_anterior):
        raise Recusa("RECUPERACAO_417_COMBINACAO_INVALIDA")
    if not (a.bateria_sha256 and a.kernel_recibo and a.kernel_recibo_sha256 and a.criterios and a.criterios_sha256):
        raise Recusa("RECUPERACAO_417_PINOS_INCOMPLETOS")
    if anterior["deployment_id"] != "B22-v415-20261126-R1" or anterior["version"] != "v415":
        raise Recusa("RECUPERACAO_417_ORIGEM_INVALIDA")
    if not cadeia or cadeia["sha256"] != CADEIA_417 or cadeia["versoes"] != ["v415","v416","v417"]:
        raise Recusa("RECUPERACAO_417_CADEIA_INVALIDA")
    conferir_cadeia_com_a_bancada(cadeia, anterior)
    conferir_cadeia_com_o_fim(cadeia, a.versao, nos_info["um_py"]["sha256"], nos_info["selo"]["sha256"],
                             nos_info["kernel"]["sha256"], "v417 no ensaio tardio")
    dispensas = {}
    for i, (versao, esperado) in enumerate(DISPENSAS_417.items()):
        elo = cadeia["elos"][i]
        _, registro_raw = _arquivo_da_cadeia(elo["instalacao"]["registro"], "instalador")
        registro = json_estrito(registro_raw)
        if (registro.get("pino_recibo_pre_selo", {}).get("ok") is not False
                or registro["base"] != elo["versao"] or registro["versao"] != versao):
            raise Recusa("RECUPERACAO_417_HISTORICO_DIVERGENTE")
        p = WORK / "custodia_G1" / "decisoes" / ("BN_DISPENSADO_" + versao + ".json")
        raw = p.read_bytes()
        if sha256(raw) != esperado:
            raise Recusa("RECUPERACAO_417_DISPENSA_DIVERGENTE: " + versao)
        decisao = json_estrito(raw)
        origem = WORK.parent / decisao["ordem"]
        if decisao["versao"] != versao or sha256(origem.read_bytes()) != decisao["ordem_sha256"]:
            raise Recusa("RECUPERACAO_417_FONTE_DIVERGENTE: " + versao)
        dispensas[versao] = dict(path=str(p), sha256=esperado, ordem_sha256=decisao["ordem_sha256"])
    _, retro_raw = _arquivo_da_cadeia(RETROSPECTIVA_415, "diagnostico retrospectivo")
    retro = json_estrito(retro_raw)
    if (retro["passou"] is not True or retro["recibo_historico_pre_selo"] is not False
            or retro["autorizacao_b23"] is not False or retro["base"]["sha256"] != anterior["um_py_pinado"]
            or retro["grupo"] != "T12_T13_T14_ATRATOR" or retro["codigo_saida"] != 0
            or retro["veredito_driver"] != "PASSA" or len(retro["resultado_comparado"]) != 3
            or not all(t["passa"] and t["n_mismatch"] == 0 for t in retro["resultado_comparado"].values())):
        raise Recusa("RECUPERACAO_417_DIAGNOSTICO_INVALIDO")
    for key in ("resultado_driver", "driver", "log"):
        if sha256(Path(retro[key]["path"]).read_bytes()) != retro[key]["sha256"]:
            raise Recusa("RECUPERACAO_417_DIAGNOSTICO_DIVERGE: " + key)
    base = cadeia["elos"][1]
    kernel_base = kernel_do_selo_anterior(base["selo"]["path"], base["kernel_manifesto"]["path"],
                                        base["selo"]["sha256"], base["versao"])
    recuperacao = dict(contrato="ENSAIO_TARDIO_B22_V417_R3_8", pre_selos_ausentes=["v416", "v417"],
                       autorizacao_operador=None, uso_producao=False, dispensas_publicacao=dispensas,
                       retrospectiva_v415=RETROSPECTIVA_415, base_kernel_v416=kernel_base,
                       cadeia_sha256=cadeia["sha256"])
    return recuperacao


'''

def transform(text):
    text = replace(text,'REVISAO = "R3.7 (26/11/2026)"', 'REVISAO = "R3.8 candidata (14/12/2026)"')
    # Preserve unrecognized top-level entries including any extension owned by the Bench.
    text = replace(text, '    return novo, md, rotulo, n', '''    for key, value in man.items():
        if key not in novo:
            novo[key] = value
    return novo, md, rotulo, n''')
    anchor = 'def main(argv=None):'
    text = replace(text,anchor,late_checks()+anchor)
    anchor = '    a = ap.parse_args(argv)'
    text = replace(text,anchor,'''    ap.add_argument("--ensaio-tardio-v417", action="store_true",
                    help="B22/v415 a v417 apenas em copia. Nao cria recibo pre-selo.")
    a = ap.parse_args(argv)
    if a.ensaio_tardio_v417 and (a.modo != "ensaio" or not a.sandbox or a.producao):
        return recusa_sem_recibo("RECUPERACAO_417_SEM_DELIBERACAO")
    if a.producao:
        return recusa_sem_recibo("R38_CANDIDATA_AGUARDA_REVISAO_C1")''')
    anchor = '        if atrasada:\n'
    text = replace(text,anchor,'''        recuperacao = None
        if a.ensaio_tardio_v417:
            recuperacao = conferir_recuperacao_417(a, anterior, cadeia, nos_info)
            recibo["recuperacao_tardia"] = recuperacao
        elif atrasada:
''')
    anchor='            novo["sincronizacao"]["evento_c1_hash"] = (evento or {}).get("hash")'
    text = replace(text,anchor,'''            if recuperacao:
                novo["sincronizacao"]["recuperacao_tardia"] = recuperacao
                md = md.replace(b"(ausente: so em --sandbox)", b"(ausente na v416 e v417, ensaio retrospectivo em copia)")
                md += ("\\nBase formal v416. Cadeia v415/v416/v417 conferida por SHA256 " +
                       recuperacao["cadeia_sha256"] + ". Autorizacao de producao ausente.\\n").encode("utf-8")
                item, = [r for r in novo["code"] if r["path"] == rotulo]
                item.update(bytes=len(md), sha256=sha256(md))
''' + anchor)
    anchor='            veredito_base = "REPINADA_B%d" % n'
    text=replace(text,anchor,anchor+'''
            if recuperacao:
                veredito_base += "__CANDIDATA_TARDIA_V417"''')
    anchor='            recibo["bateria_resultado"] = rodar_bateria('
    text=replace(text,anchor,'''            if recuperacao:
                ctx["recuperacao_tardia"] = recuperacao
''' + anchor)
    anchor='                det = "nao pertence a fase pos_selo; o resultado vale pelo recibo pre-selo %s" % ((recibo_pre_selo or {}).get("sha256") or "(ausente)")'
    text=replace(text,anchor,anchor+'''
                if ctx.get("recuperacao_tardia"):
                    det = "Nao executado antes do selo. Diagnostico retrospectivo v415 separado."''')
    anchor='                                                               recibo_pre_selo, sandbox, criterios)'
    text=replace(text,anchor,'''                                                               recibo_pre_selo, sandbox, criterios,
                                                               **({"base_tardia": ctx["recuperacao_tardia"]["base_kernel_v416"]}
                                                                  if ctx.get("recuperacao_tardia") else {}))''')
    anchor='def verificar_kernel_recibo(kp, versao, nos_info, sha_esperado=None, recibo_pre_selo=None, sandbox=False, criterios=None):'
    text=replace(text,anchor,anchor[:-2]+', base_tardia=None):')
    anchor='    nota_antes = None\n    if recibo_pre_selo:\n        ka = recibo_pre_selo.get("kernel_anterior") or {}'
    text=replace(text,anchor,'''    nota_antes = None
    if base_tardia is not None:
        if not sandbox or recibo_pre_selo or versao != "v417":
            return falha("base tardia so no ensaio em copia da v417")
        nota_antes = "ANTES verificado no manifesto da v416 pinado pelo selo da cadeia. Pre-selos ausentes."
    if recibo_pre_selo or base_tardia is not None:
        ka = base_tardia if base_tardia is not None else (recibo_pre_selo.get("kernel_anterior") or {})''')
    return text
