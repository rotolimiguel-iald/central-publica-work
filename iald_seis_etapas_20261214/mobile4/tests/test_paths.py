"""Exercício do comando em diretório descartável, sem iniciar processo externo."""
from pathlib import Path
import json
import sys
import tempfile
import types
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"stage/tools"))
import empacotar as e
import android_pilot as d

assert e.M == HERE.parent and e.M.name == "mobile4"
assert e.RELEASE == e.G/"release4/stage/app"
assert not (e.M/"b").exists()
assert all(v not in e.raw(e.TOOLS/"android_pilot.py") for v in (b"GetShortPathName",b"short(",b"ctypes"))
with tempfile.TemporaryDirectory(dir=HERE,prefix="synthetic long path ") as directory:
    root = Path(directory)
    assert root.resolve().parent == HERE
    run = root/"b"
    project = run/"c/android"
    cfg = {"tools":{"java":str(root/"jdk/bin/java.exe")}, "android_sdk":str(root/"sdk"),
           "gradle_user_home":str(root/"old"),"distribution":{"path":str(root/"never-run.bat")}}
    def assemble(*args):
        project.mkdir(parents=True)
        return "fixture"
    def capture(cmd,*,cwd,env,**kwargs):
        assert cwd == project == project.resolve(strict=True)
        assert cmd[0] == cfg["distribution"]["path"]
        assert cmd.count("--project-cache-dir") == 1
        pc = cmd[cmd.index("--project-cache-dir")+1]
        assert pc == str(run/"pc") == str((run/"pc").resolve(strict=True))
        assert all(x in cmd for x in ("--offline","--max-workers=1","--no-daemon","--no-watch-fs",
            "--no-configuration-cache","-Pandroid.builder.sdkDownload=false","-Duser.home="+str(run/"home")))
        assert "--project-cache-dir" in cmd and not any("~" in x for x in cmd)
        for k,tail in {"GRADLE_USER_HOME":"g","TMP":"tmp","TEMP":"tmp","HOME":"home","USERPROFILE":"home",
                "APPDATA":"appdata","LOCALAPPDATA":"local","ANDROID_USER_HOME":"android-home",
                "KOTLIN_DAEMON_RUN_FILES_PATH":"tmp"}.items():
            assert env[k]==str(run/tail)==str((run/tail).resolve(strict=True))
        assert env["GRADLE_RO_DEP_CACHE"] == str(root/"old/caches")
        lock = Path(pc)/"buildOutputCleanup/buildOutputCleanup.lock"
        lock.parent.mkdir()
        with lock.open("xb") as stream:
            stream.write(b"fixture")
        lock.unlink()
        assert not lock.exists()
        raise Intercept
    class Intercept(Exception):
        pass
    fake = types.SimpleNamespace(run=capture, PIPE=-1, DEVNULL=-3, STDOUT=-2)
    with patch.object(d,"subprocess",fake),patch.object(d,"RUN",run),patch.object(d,"PROJECT",project), \
         patch.object(d,"config",return_value=cfg),patch.object(d,"assemble_sources",side_effect=assemble), \
         patch.object(d,"install_cache",return_value="fixture"),patch.object(e,"verified",return_value=None):
        try:
            d.build({"cache":{"bytes":0}}, {}, "fixture")
        except Intercept:
            pass
        else:
            raise AssertionError("Unexpected subprocess")
        try:
            d.build({"cache":{"bytes":0}}, {}, "fixture")
        except ValueError:
            pass
        else:
            raise AssertionError("Attempt reused")
        try:
            d.absolute_path(run/"missing")
        except (FileNotFoundError,ValueError):
            pass
        else:
            raise AssertionError("Missing path accepted")
assert not (e.M/"b").exists()
print(e.report(HERE/"CAMINHOS.json",{"status":"PASS","synthetic":True,"executed_gradle":False,
    "checks":["absolute_project_cache","absolute_cwd_home_tmp","lock_file_roundtrip","reuse_refused","missing_path_refused"],
    "base":e.pin(e.M/"BASE.json"),"test":e.pin(Path(__file__).resolve())}))
