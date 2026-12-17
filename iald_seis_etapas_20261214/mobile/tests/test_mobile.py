"""Fixtures locais. Nenhuma chave, servidor, rede, assinatura ou Git real."""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
import hashlib
import json
import os
import sys
import tempfile
import unittest
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"stage/tools"))
import empacotar as e
import android_pilot as d


class MobileTests(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        root = Path(stack.enter_context(tempfile.TemporaryDirectory(dir=HERE)))
        self.assertTrue(root.resolve().is_relative_to(HERE))
        self.home = root
        area = root/"area"
        for name,path in {"M":area,"A":root/"sample","REPO":root/"sample/iald-app","BASE":area/"before",
                          "RELEASE":root/"incoming","STAGE":area/"stage"}.items():
            stack.enter_context(patch.object(e,name,path))
        stack.enter_context(patch.object(d,"RUN",area/"run"))
        stack.enter_context(patch.object(d,"M",area))
        self.initial = {e.IOS:b"\tCURRENT_PROJECT_VERSION = 50;\r\n\tMARKETING_VERSION = 5.0;\r\n"*2,
                        e.ANDROID:b'versionCode 45\r\nversionName "5.0"\r\n',
                        "package.json":b'{"version":"5.0.0"}',
                        e.ASSETS+"/capacitor.config.json":b"{}",
                        "android/settings.gradle":b"// fixture"}
        for root in e.ROOTS:
            for n in ("iald.js","iald.css","index.html","vendor/lib.js","iald_transport.mjs"):
                self.initial[root+"/"+n]=b"/* old */\r\n"
        self.inputs = {"iald.js":b"const load=()=>import('./iald_pilot_wire.mjs');\r\n",
                       "iald.css":b".beta {color: gold;}\r\n",
                       "iald_pilot_wire.mjs":b"export const compress = false;\n"}
        self.b = {"files":{n:e.digest(v) for n,v in self.initial.items()}, "native":{"android/settings.gradle":e.digest(b"// fixture")},
                  "commit":"fixture","shim":e.digest(self.initial[e.ANDROID]),"assets":{"public/index.html":"sample"}}
        for n,v in self.initial.items():
            self.put(e.REPO/n,v)
            self.put(e.BASE/n,v)
        for n,v in self.inputs.items():
            self.put(e.RELEASE/n,v)
        for n in e.NATIVE:
            self.put(e.STAGE/n,e.bump(n,self.initial[n]))
        self.put(e.M/"baseline/isolated.gradle",self.initial[e.ANDROID])
        self.put(e.A/"downloads/IALD-5.0-45.apk",b"fake")
        stack.enter_context(patch.object(e,"load_base",return_value=self.b))

    def put(self,p,v):
        self.assertTrue(p.resolve().is_relative_to(self.home))
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f:
            f.write(v)

    def ready(self):
        self.value=e.prepare("synthetic")
        self.plan=e.verified(self.value)[1]
        return self.plan

    def test_eleven_paths_and_git(self):
        plan=self.ready()
        self.assertEqual((len(plan["rows"]),len(plan["git"])),(11,8))
        self.assertFalse(any(n.startswith(e.ASSETS) for n in plan["git"]))
        for root in e.ROOTS:
            for n,data in self.inputs.items():
                self.assertEqual(e.raw(e.STAGE/root/n),data)
        self.assertEqual(e.raw(e.STAGE/e.IOS),self.initial[e.IOS].replace(b"50;",b"51;"))
        self.assertEqual(e.raw(e.STAGE/e.ANDROID),self.initial[e.ANDROID].replace(b"45",b"46"))
        e.clients(e.REPO,self.b,{})

    def test_apply_and_restore(self):
        self.ready()
        e.transaction(self.b,self.plan,self.value)
        e.clients(e.REPO,self.b,self.plan["rows"])
        e.transaction(self.b,self.plan,self.value,undo=True)
        e.clients(e.REPO,self.b,{})
        self.assertEqual(len(list((e.M/"transactions").glob("*/RESULT.json"))),2)

    def test_failed_swap_rolls_back(self):
        self.ready()
        original=e.swap
        calls=0
        def fail_once(*args):
            nonlocal calls
            calls+=1
            if calls==6:
                raise OSError("mock failure")
            original(*args)
        with patch.object(e,"swap",side_effect=fail_once), self.assertRaises(OSError):
            e.transaction(self.b,self.plan,self.value)
        e.clients(e.REPO,self.b,{})
        self.assertEqual(e.read(next((e.M/"transactions").glob("*/FAILURE.json")))["failed_restore"],[])

    def test_stale_release(self):
        self.ready()
        self.replace(e.RELEASE/"iald.css",b"changed")
        with self.assertRaises(ValueError): e.verified(self.value)

    def replace(self,p,data):
        self.assertTrue(p.resolve().is_relative_to(self.home))
        p.unlink()
        self.put(p,data)

    def test_invalid_js(self):
        self.replace(e.RELEASE/"iald_pilot_wire.mjs",b"export const x = ;")
        with self.assertRaisesRegex(ValueError,"sintaxe"): self.ready()

    def test_wire_not_imported(self):
        self.replace(e.RELEASE/"iald.js",b"const x=1;")
        with self.assertRaisesRegex(ValueError,"referencia"): self.ready()

    def test_missing_module(self):
        (e.RELEASE/"iald_pilot_wire.mjs").unlink()
        with self.assertRaises(FileNotFoundError): self.ready()

    def test_forged_plan(self):
        self.ready()
        with self.assertRaises(ValueError):e.verified("bad")
        self.plan["git"].append("www/another.js")
        with self.assertRaises(ValueError):e.verify_stage(self.b,self.plan)

    def test_new_input(self):
        self.put(e.REPO/e.ROOTS[2]/"injected.js",b"bad")
        with self.assertRaises(ValueError):self.ready()

    def test_collision_at_install(self):
        self.ready()
        self.put(e.REPO/e.ROOTS[0]/e.FILES[2],b"other")
        with self.assertRaises(ValueError):e.transaction(self.b,self.plan,self.value)
        self.assertEqual(e.raw(e.REPO/e.IOS),self.initial[e.IOS])

    def test_changed_staging(self):
        self.ready()
        self.replace(e.STAGE/e.ROOTS[1]/"vendor/lib.js",b"changed")
        with self.assertRaises(ValueError):e.verified(self.value)

    def test_occupied_code(self):
        self.put(e.A/"downloads/IALD-4.1-46.apk",b"fake")
        with self.assertRaisesRegex(ValueError,"ocupado"):self.ready()

    def test_wrong_version(self):
        for name in e.NATIVE:
            with self.assertRaises(ValueError):e.bump(name,self.initial[name]*2)
            with self.assertRaises(ValueError):e.bump(name,self.initial[name].replace(b"5.0",b"4.1"))

    def test_paths(self):
        for name in ("../escape","C:/other",".env","android/a.jks","work//file","foo:bar","bad\\name"):
            with self.assertRaises(ValueError):e.relative(name)
        with self.assertRaises(ValueError):e.validate_paths(["Ab","ab"])
        with self.assertRaises(ValueError):e.validate_paths(["a","a"],archive=True)
        e.validate_paths(["res/Bb.xml","res/bb.xml"],archive=True)

    def test_hardlink(self):
        p=e.REPO/e.IOS
        os.link(p,self.home/"linked")
        with self.assertRaises(ValueError):e.current(p)

    def test_project_isolated(self):
        self.ready()
        d.assemble_sources(self.b,self.plan)
        built=d.RUN/"c"
        self.assertIn(b"versionCode 46",e.raw(built/e.ANDROID))
        self.assertEqual(e.raw(built/e.ASSETS/"public/iald_pilot_wire.mjs"),self.inputs[e.FILES[2]])
        self.assertNotIn("www/iald.js",e.inventory(built))
        self.assertEqual(e.raw(e.REPO/e.ANDROID),self.initial[e.ANDROID])

    def archive(self,name,kind,extra=None):
        prefix="" if kind=="apk" else "base/"
        p=self.home/name
        with zipfile.ZipFile(p,"x") as z:
            files={prefix+"assets/public/index.html":b"html",
                   prefix+"res/Bb.xml":b"0",prefix+"res/bb.xml":b"1",
                   ("classes.dex" if kind=="apk" else "base/dex/classes.dex"):b"dex",
                   ("resources.arsc" if kind=="apk" else "base/resources.pb"):b"table"}
            files.update(extra or {})
            for n,v in files.items():
                z.writestr(n,v)
        return p

    def test_apk_aab_inventory(self):
        for k in ("apk","aab"):
            prefix="" if k=="apk" else "base/"
            old=self.archive("old."+k,k)
            new=self.archive("new."+k,k,{prefix+"assets/public/iald_pilot_wire.mjs":b"mod"})
            assets={"public/index.html":e.digest(b"html"),"public/iald_pilot_wire.mjs":e.digest(b"mod")}
            self.assertEqual(d.compare(old,new,k,assets)["assets"],2)
            with self.assertRaises(ValueError):d.compare(old,new,k,{"public/index.html":e.digest(b"html")})
            damaged=self.archive("bad."+k,k,{prefix+"res/Bb.xml":b"bad"})
            with self.assertRaisesRegex(ValueError,"nativo"): d.compare(old,damaged,k,{"public/index.html":e.digest(b"html")})

    def test_mock_signature_reports(self):
        h=hashlib.sha256(b"synthetic").hexdigest()
        logs={"apk_manifest":"package: name='br.ia.IALD' versionCode='46' versionName='5.0'",
              "aab_manifest":"br.ia.IALD 5.0 46","aab_verify":"sm  1024 file\njar verified.",
              "apk_verify":"certificate SHA-256 digest: "+h,"prior_verify":"certificate SHA-256 digest: "+h,
              "aab_signer":"SHA256: "+h}
        d.confirm_signatures(logs,h)
        for key in logs:
            with self.assertRaises(ValueError):d.confirm_signatures({**logs,key:"invalid"},h)
        with self.assertRaises(ValueError):d.confirm_signatures({**logs,"aab_verify":logs["aab_verify"]+" unsigned entries"},h)

    def test_no_audit(self):
        with self.assertRaises(FileNotFoundError): d.valid_audit("fake")


if __name__=="__main__":
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(MobileTests)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if result.wasSuccessful():
        record={"status":"PASS","tests":result.testsRun,"synthetic":True,"signed":False,
                "paths":[n for n in dir(MobileTests) if n.startswith("test_")],
                "tests_sha256":e.pin(Path(__file__).resolve()),"tools":{n:e.pin(e.TOOLS/n) for n in e.TOOL_FILES}}
        print(e.report(HERE/"RESULTADO.json",record))
    sys.exit(0 if result.wasSuccessful() else 1)
