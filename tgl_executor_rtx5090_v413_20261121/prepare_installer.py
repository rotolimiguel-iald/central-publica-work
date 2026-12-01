"""Prepare a pinned reuse of the existing atomic, quiescent Bancada installer."""
from pathlib import Path
import shutil
from activity import W, m, check

if __name__ == '__main__':
    assert check()['ready']
    source = W.parent / 'bancada_gpu_expand_v413_20261121' / 'release_helpers'
    target = W / 'install'
    target.mkdir(exist_ok=True)
    pins = []
    for name in ('deploy_bancada.py', 'iniciar_persistente.py'):
        original = source / name
        dest = target / name
        raw = original.read_bytes()
        if name == 'deploy_bancada.py':
            before = b'work\\bancada_gpu_expand_v413_20261121'
            after = b'work\\tgl_executor_rtx5090_v413_20261121'
            assert raw.count(before) == 1
            raw = raw.replace(before, after).replace(b'BACKUP_PREFIX = ".bak_gpu2_"', b'BACKUP_PREFIX = ".bak_gpu3_"')
            assert raw.count(b'"B21-v413-GPU1"') == raw.count(b'"B21-v413-GPU2"') == 1
            raw = raw.replace(b'"B21-v413-GPU2"', b'"B21-v413-GPU3"').replace(b'"B21-v413-GPU1"', b'"B21-v413-GPU2"')
        if dest.exists() and dest.read_bytes() != raw:
            backup = dest.with_name(dest.name + '.bak_prepare_R1')
            m.write_new(backup, dest.read_bytes())
            temporary = dest.with_name(dest.name + '.R2.tmp')
            m.write_new(temporary, raw)
            assert temporary.read_bytes() == raw
            temporary.replace(dest)
        else:
            m.write_new(dest, raw)
        pins.append(dict(source=m.evidence(original), destination=m.evidence(dest)))
    m.write_new(target/'REUSE_R2.json', dict(scope='Reuse reviewed GPU2 installer; work root, backup suffix and exact GPU2 to GPU3 identities changed.', files=pins))
    print('Installer prepared; no production mutation.')
