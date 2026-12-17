"""Validação descartável do índice em repositório sintético sem remoto."""
from pathlib import Path
import os
import sys
import tempfile
from unittest.mock import patch

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"stage/tools"))
import empacotar as e
import git_restrito as g

def exercise(repo):
    e.M=HERE.parent
    e.REPO=repo
    def command(*args):
        return g.git_bytes(*args,data=b"").decode().strip()
    def fixture_blob(data):
        return g.git_bytes("hash-object","--no-filters","-w","--stdin",data=data).strip().decode()
    def record():
        command("commit","--quiet","--no-gpg-sign","-m","Fixture")
        return command("rev-parse","HEAD")
    command("init","--quiet","--template=","-b","codex/mobile-release")
    e.check(not command("remote"),"Remoto inesperado")
    before=b"// previous\r\n"
    after=b"// new\r\n"
    rows={n:{"before":e.digest(before) if not n.endswith(".mjs") else None,"after":e.digest(after)}
          for n in [*e.NATIVE,*[r+"/"+n for r in e.ROOTS for n in e.FILES]]}
    names=e.git_paths(rows)
    e.check(len(names)==8,"Escopo Git mudou")
    attrs=b"*.gradle text eol=lf\n"
    (repo/".gitattributes").write_bytes(attrs)
    command("update-index","--add","--cacheinfo","100644,"+fixture_blob(attrs)+",.gitattributes")
    for n in names:
        p=repo/n
        p.parent.mkdir(exist_ok=True,parents=True)
        if rows[n]["before"] is not None:
            p.write_bytes(before)
            command("update-index","--add","--cacheinfo","100644,"+fixture_blob(before)+","+n)
    base=record()
    for n in names:
        (repo/n).write_bytes(after)
    plan={"commit":base,"rows":rows,"git":names}
    try:
        g.index({**plan,"git":names+["www/stray.js"]})
    except ValueError:
        pass
    else:
        raise AssertionError("Unexpected path admitted")
    g.index(plan)
    e.check(g.verify(plan)==base,"Índice divergente")
    head=record()
    e.check(g.verify(plan,True)==head and head!=base,"Commit divergente")
    e.check(not command("remote"),"Remoto criado")
    e.check(e.git_read("cat-file","blob","HEAD:"+e.ANDROID)==after,"Conversão de CRLF")
    return {"status":"PASS","scope":"synthetic_local_git","paths":names,"crlf":True,
            "extra_rejected":True,"remote":False,"git_script":e.pin(e.TOOLS/"git_restrito.py"),
            "test":e.pin(Path(__file__).resolve())}

with tempfile.TemporaryDirectory(dir=HERE) as test_root:
    repo=Path(test_root)
    e.check(repo.resolve().parent==HERE,"Teste fora da pasta permitida")
    minimal={k:v for k,v in os.environ.items() if k.upper() in
             {"PATH","SYSTEMROOT","WINDIR","COMSPEC","PATHEXT","SYSTEMDRIVE"}}
    minimal.update(HOME=str(repo),USERPROFILE=str(repo),TMP=str(repo),TEMP=str(repo),
                   GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT="0",
                   GIT_AUTHOR_NAME="Fixture",GIT_COMMITTER_NAME="Fixture",
                   GIT_AUTHOR_EMAIL="fixture@example.invalid",GIT_COMMITTER_EMAIL="fixture@example.invalid")
    with patch.dict(os.environ,minimal,clear=True):
        result=exercise(repo)
print(e.report(HERE/"GIT_LOCAL.json",result))
