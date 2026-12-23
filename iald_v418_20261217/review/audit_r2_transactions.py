"""Offline transaction checks with synthetic destinations under review only."""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from audit_public import WORK, REVIEW, APP, evidence, hash_file, check, read, digest

folder = WORK / "r2"
installer = folder / "install.py"
prior = WORK.parent / "iald_v417_20261214/r2/install.py"
check(sys.dont_write_bytecode and installer.resolve()==installer and hash_file(installer)==hash_file(prior),
      "Revisar novo instalador antes de testar")
env = {"__file__":str(installer),"__name__":"inspected_r2"}
exec(compile(installer.read_bytes(),str(installer),"exec"),env)
api = SimpleNamespace(**env)
plan = read(folder/"PLAN.json")
check(api.coherent(api.check_plan(plan, APP, folder),2), "Baseline")
cases = []
def deny(label, func, expected):
    try:
        func()
    except RuntimeError as exc:
        check(expected in str(exc), label)
        cases.append(label)
    else:
        raise ValueError(label)

with TemporaryDirectory(dir=REVIEW, prefix="isolated_") as tmp:
    base = Path(tmp).resolve()
    check(base.parent == REVIEW, "Escopo")
    srcdir = base/"files"
    srcdir.mkdir()
    rows = []
    def new(path, data):
        check(path.resolve().is_relative_to(base), "Escrita de fixture")
        with path.open("xb") as stream:
            stream.write(data)
    for name in sorted(api.NAMES):
        a, b = base/name, srcdir/name
        for path, num in ((a,1),(b,2)):
            new(path, (("value = %s" if name.endswith(".py") else '{"n": %s}') % num).encode())
        rows.append(dict(path=str(a), source=str(b), before=hash_file(a), after=hash_file(b)))
    def verify(files):
        return api.check_plan({"files":files},base,base)
    targets = verify(rows)
    deny("extra_destination",lambda: verify(rows+rows[:1]),"destination set")
    deny("outside_target",lambda: verify([{**rows[0], "path":str(srcdir/Path(rows[0]["path"]).name)},rows[1]]),"source or destination")
    deny("foreign_sha",lambda: verify([{**rows[0], "after":"0"*64},rows[1]]),"Staged bytes")
    tag = api.stamp()
    backup = api.backups_for(targets, tag)
    noop = lambda: None
    api.apply_frozen(targets,backup,tag,noop)
    check(api.coherent(targets,3) and all(hash_file(backup[a])==old for a,b,old,_ in targets),"Cópias e troca")
    cases.append("byte_backups_and_swap")
    deny("preexisting_change",lambda:api.apply_frozen(targets,backup,tag,noop),"Baseline CAS")
    api.restore(targets,backup,noop)
    check(api.coherent(targets,2),"Reversão")
    cases.append("restore")
    tag = api.stamp()
    backup = api.backups_for(targets,tag)
    def interrupt():
        if hash_file(targets[0][0])==targets[0][3]:
            raise RuntimeError("fixture interrupted")
    deny("interruption_after_first",lambda:api.apply_frozen(targets,backup,tag,interrupt),"fixture interrupted")
    check(hash_file(targets[1][0]) == targets[1][2], "Segundo destino")
    api.restore(targets,backup,noop)
    check(api.coherent(targets,2), "Recuperação parcial")
    cases.append("partial_restore")
    tag = api.stamp()
    backup = api.backups_for(targets,tag)
    api.apply_frozen(targets,backup,tag,noop)
    bad = dict(backup)
    bad[targets[0][0]]=targets[0][1]
    deny("wrong_backup",lambda:api.restore(targets,bad,noop),"Backup unavailable")
    check(api.coherent(targets,3),"Restauração indevida")
    api.restore(targets,backup,noop)
    check(api.coherent(targets,2),"Retorno")
    fake = base/"canonical_releases"/"test"
    fake.mkdir(parents=True)
    f=fake/"release.json"
    identity = {"release":"v418"}
    new(f, json.dumps({"identity":identity}).encode())
    identity["manifest_sha256"] = hash_file(f)
    new(base/"iald_nucleo_fixo.json", json.dumps({"science_snapshot": {"path":str(f),"sha256":hash_file(f)},
        "selected_science_identity":identity,"operational_core":{"current_release":"v418"},"jev_control":{"release":"v418"}}).encode())
    api.check_science({"identity":identity},base)
    cases.append("matching_science")
    deny("stale_science",lambda:api.check_science({"identity":{**identity,"release":"v417"}},base),"Active science")
print(json.dumps({"cases":cases,"installer":evidence(installer),"previous":evidence(prior),
    "plan":evidence(folder/"PLAN.json"),"scope":"Somente fixtures locais e leitura do plano. Sem aplicar, parar serviços ou testar reinício."},ensure_ascii=False))
