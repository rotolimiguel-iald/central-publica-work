"""Rebuild the isolated transport hooks against the exact jobs baseline."""
import difflib
import hashlib
import json
from pathlib import Path
from build_acom import ROOT, save

source = (ROOT / "baseline/iald_chat_jobs.py").read_bytes()
assert hashlib.sha256(source).hexdigest() == json.loads((ROOT / "BASELINE.json").read_bytes())["sources"]["iald_chat_jobs.py"]
data = source


def insert(anchor, code, replace=False):
    global data
    marker = anchor.encode()
    assert data.count(marker) == 1, anchor
    pos = data.index(marker)
    nl = "\r\n" if data[data.index(b"\n", pos)-1:data.index(b"\n", pos)] == b"\r" else "\n"
    data = data[:pos] + code.replace("\n", nl).encode() + data[pos + (len(marker) if replace else 0):]


insert("        return result(lambda:{'account':account_key(session.get('username','')),", """        pilot = app.extensions.get('iald_pilot_wire')
        if pilot is not None:
            def negotiated():
                user = session.get('username','')
                key = account_key(user)
                value = {'account': key, 'transport': chat_wire.capabilities()}
                offer = pilot.offer(user, key)
                if offer is not None:
                    value['wire'] = offer
                return value
            return result(negotiated)
""")
insert("        enveloped = 'iald_transport' in data", "        pilot = None\n")
insert("                _, data = chat_wire.decode_request(raw, principal)", """                packet = data.get('iald_transport')
                if isinstance(packet, dict) and packet.get('protocol') == 'iald-psi-net/1':
                    pilot = app.extensions.get('iald_pilot_wire')
                    if pilot is None:
                        return wire_failure('wire_unavailable', 415)
                    data = pilot.restore(raw, user, principal)
                else:
                    _, data = chat_wire.decode_request(raw, principal)""", True)
insert("                if r2_selected:", """                if pilot is not None:
                    pilot.check(user, principal, data['iald_conv'], internal_worker=True)
""")
insert("            # Client key only selects an idempotent job.", """            if pilot is not None:
                try:
                    pilot.check(user, principal, body['iald_conv'])
                except chat_wire.WireError as exc:
                    raise JobError('Transporte recusado.', exc.status) from exc
""")
insert("            return privacy_response", """            if pilot is not None:
                pilot.blocks.purge(principal, data['iald_conv'])
""")
insert("        return result(lambda:(store().purge(session.get('username',''),conversation) or {'ok':True}))", """        pilot = app.extensions.get('iald_pilot_wire')
        if pilot is not None and pilot.enabled(session.get('username','')):
            def purge_both():
                user = session.get('username', '')
                key = account_key(user)
                store().purge(user, conversation)
                pilot.blocks.purge(key, conversation)
                return {'ok': True}
            return result(purge_both)
""")
compile(data, "iald_chat_jobs.py", "exec")
def rebuild(name, blob):
    import datetime
    path = ROOT / name
    if path.exists() and path.read_bytes() != blob:
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        previous = path.read_bytes()
        save(name + ".bak_" + stamp, previous)
        tmp = path.with_name(path.name + ".rebuild")
        with tmp.open("xb") as stream:
            stream.write(blob)
        assert path.read_bytes() == previous and tmp.read_bytes() == blob
        tmp.replace(path)
    else:
        save(name, blob)


rebuild("stage/iald_chat_jobs.py", data)
diff = difflib.unified_diff(source.decode().splitlines(True), data.decode().splitlines(True),
                            fromfile="a/iald_chat_jobs.py", tofile="b/iald_chat_jobs.py")
rebuild("integration/iald_chat_jobs.diff", "".join(diff).encode())
