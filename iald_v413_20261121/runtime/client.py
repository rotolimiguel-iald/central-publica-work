"""Compare APK payloads with archive sources and exercise the extracted JavaScript."""
import json
import re
import subprocess
import uuid
import zipfile
from compose import A, D, W, pin, sha

M = W.parent/"app_scroll_20261106/mobile/release"
OPTIONS = ["automatico","nativa","openai","claude-haiku","claude-sonnet","kimi","deepseek","mimo","nativa-r2-pub011"]

def mobile(account, cap, context):
    read = lambda name: json.loads((M/name).read_bytes())
    audit, commit, cloud, groups = map(read,["AUDIT.json","COMMIT.json","IOS_ARCHIVE_FINAL.json","IOS47_DISTRIBUTION.json"])
    apk = A/"downloads"/"IALD-4.1-42.apk"
    assert pin(apk) == audit["apk_sha256"] and cloud["head_sha"] == commit["commit"]
    assert cloud["conclusion"] == "success" and groups["status"] == "BOTH_GROUPS_TESTING"
    repo = A/"iald-app"
    def git_blob(path):
        return subprocess.check_output(["git","-c","safe.directory="+repo.as_posix(),"-C",str(repo),
                                        "show",commit["commit"]+":"+path])
    assert b"npm run sync:ios" in git_blob("ios/App/ci_scripts/ci_post_clone.sh")
    assert "cap sync ios" in json.loads(git_blob("package.json"))["scripts"]["sync:ios"]
    resources = {}
    names = ["iald.js","kernel_prompt_loja.js","iald_transport.mjs","chat_wire_codec.mjs"]
    hashes = {}
    with zipfile.ZipFile(apk) as z:
        for name in names:
            raw = z.read("assets/public/"+name)
            ios = git_blob("ios/App/App/public/"+name)
            www = git_blob("www/"+name)
            assert raw == ios == www, name
            if name == "iald.js":
                assert sha(raw) == audit["resources"][name] == commit["pins"]["www/"+name]
            resources[name] = raw.decode("utf-8").replace("\r\n","\n")
            hashes[name] = sha(raw)
    args = dict(resources=resources,account=account,id=str(uuid.uuid4()),cap=cap,options=OPTIONS,context=context)
    wire = json.loads(subprocess.check_output(["node",str(D/"probe_client.cjs")],
                                              input=json.dumps(args).encode()))
    return wire, dict(android_apk=str(apk),apk_sha256=pin(apk),android_version=audit["versionCode"],
                     ios_build=groups["build"],archive_commit=cloud["head_sha"],groups=groups["status"],
                     ios_evidence="Fontes www e public do commit arquivado e sync:ios no CI. IPA e aparelho não inspecionados.",
                     resource_sha256=hashes)

