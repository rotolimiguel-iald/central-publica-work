"""Insert only the v417 T17 changes into a pinned R3.7 source. No execution on import."""
import hashlib
import json
import pprint
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_PINS = {
    "references.json": "4166357053d956fd211a88c0d0b1a4c47aca6855501bbbceb99df7dcf2f17e34",
    "upstream.inc": "844857c338897370d66193bd09c6ba3b90332238e56430b634614cea2cab25d1",
    "sealed.inc": "ced1b4743a0c919119be3653586b940d59a85ff0c2e5cc5ec44b174cd5e9684c",
    "flags.inc": "635511acec7399c1e380069d188732f2238d858d1c8665635d17369fb1749b38"
}


def _read(name):
    raw = (_HERE / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != _PINS[name]:
        raise ValueError("T17 input changed: " + name)
    return raw.decode("utf-8").replace("\r\n", "\n")


def transform(text: str) -> str:
    """Return a complete standalone verifier. Leave the late-transition rules to the parent."""
    reference = json.loads(_read("references.json"))
    if hashlib.sha256(text.encode("utf-8")).hexdigest() != reference["base"]:
        raise ValueError("T17 requires the pinned R3.7 text")
    def edit(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise ValueError("T17 anchor missing or repeated: " + repr(old))
        text = text.replace(old, new, 1)

    contracts = "KERNEL_CONTRATOS_ADMITIDOS = (KERNEL_CONTRATO_R3_2, KERNEL_CONTRATO, KERNEL_CONTRATO_R3_6, KERNEL_CONTRATO_R3_7)"
    edit(contracts, 'KERNEL_CONTRATO_R3_8 = "KERNEL_RECIBO_R3_8"\n' + contracts[:-1] + ", KERNEL_CONTRATO_R3_8)")
    function = "def verificar_kernel_recibo(kp, versao, nos_info, sha_esperado=None, recibo_pre_selo=None, sandbox=False, criterios=None):"
    parts = ["# T17 v417. Independent comparison hashes, never a source of file membership.",
             "_T17_REF = " + pprint.pformat(reference, width=115)]
    for path in ("upstream.inc", "sealed.inc", "flags.inc"):
        parts.append(_read(path).strip())
    edit(function, "\n\n".join(parts) + "\n\n\n" + function)
    anchor = '    if k.get("contrato") not in KERNEL_CONTRATOS_ADMITIDOS:'
    edit(anchor, '''    t17_v417 = k.get("contrato") == KERNEL_CONTRATO_R3_8
    if t17_v417 != (versao == "v417") or t17_v417 != ("terceiros" in k):
        return falha("T17_CONTRATO: v417 exige KERNEL_RECIBO_R3_8 com terceiros, exclusivo da v417")
''' + anchor)
    anchor = "    logs, codif = {}, {}"
    edit(anchor, anchor + "\n    t17_captures, t17_raw = {}, {}")
    anchor = "            logs[campo], codif[campo] = normalizar_log(b)"
    edit(anchor, anchor + "\n            if t17_v417:\n                t17_captures[campo] = b")
    anchor = '        if k["contrato"] not in (KERNEL_CONTRATO, KERNEL_CONTRATO_R3_7):'
    edit(anchor, anchor[:-2] + ", KERNEL_CONTRATO_R3_8):")
    anchor = '            fontes[rel] = fb.decode("utf-8-sig")'
    edit(anchor, anchor + "\n            if t17_v417:\n                t17_raw[rel] = fb")
    anchor = "    n_decl = 0\n    for p in pedras:"
    edit(anchor, '''    t17_external = set()
    if t17_v417:
        try:
            t17_external, t17_sources, t17_summary = _t17_verify(
                nos_info, k, ff, t17_raw, t17_captures, vistos, aud_set)
        except (Recusa, OSError, ValueError, TypeError, KeyError, IndexError, SyntaxError,
                AttributeError, OverflowError, RecursionError, subprocess.SubprocessError) as exc:
            return falha("T17_R3_8: %s" % exc)
''' + anchor)
    anchor = '        if p["path"] in aud_set:'
    edit(anchor, '''        if p["path"] in t17_external:
            if dl != []:
                return falha("T17_EXTERNAL_CLAIM: " + p["path"])
            continue
''' + anchor)
    anchor = "        for d in dl:\n            if d not in ar:"
    edit(anchor, '''        for d in dl:
            if t17_v417 and t17_sources.get(d) != p["path"]:
                return falha("T17_HOUSE_SOURCE: " + d)
            if d not in ar:''')
    anchor = "    if residuo_info is not None:"
    edit(anchor, '''    if t17_v417:
        pino["terceiros"] = t17_summary
''' + anchor)
    compile(text, "<T17_R3_8>", "exec")
    return text
