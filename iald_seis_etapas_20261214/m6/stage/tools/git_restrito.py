"""Índice privado por bytes, sem commit, push ou consulta de rede."""
from pathlib import Path
import argparse
import os
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import empacotar as e
import android_pilot as android


def git_bytes(*args,data):
    result = subprocess.run(["git","-C",str(e.REPO),*args],input=data,capture_output=True,timeout=90)
    e.check(result.returncode == 0, "Git local recusou a gravação")
    return result.stdout


def exact_list(plan):
    names = e.git_paths(plan["rows"])
    e.check(names and names==plan["git"] and len(names)==4,"Lista Git divergente")
    return names


def verify(plan, committed=False):
    names = exact_list(plan)
    head = e.git_read("rev-parse","HEAD").decode().strip()
    e.check(e.git_read("symbolic-ref","HEAD").decode().strip()==e.BRANCH, "Branch divergente")
    if committed:
        e.check(e.git_read("rev-list","--parents","-n","1","HEAD").decode().strip().split()==[head,plan["commit"]],
                "O commit não descende diretamente da base")
        args = [plan["commit"],"HEAD"]
    else:
        e.check(head==plan["commit"],"HEAD mudou")
        args = ["--cached",head]
    changed = e.git_read("diff","--no-ext-diff","--no-textconv","--no-renames","--name-only","-z",*args)
    e.check(sorted(changed.decode().strip("\0").split("\0"))==names,"Delta inesperado")
    for name in names:
        spec = ("HEAD:" if committed else ":")+name
        data = e.git_read("cat-file","blob",spec)
        e.check(e.digest(data)==plan["rows"][name]["after"],"Blob alterado em "+name)
        mode = e.git_read("ls-tree","HEAD","--",name) if committed else e.git_read("ls-files","--stage","--",name)
        e.check(mode.startswith(b"100644 "),"Modo de arquivo divergente")
    return head


def index(plan):
    for k in ("GIT_DIR","GIT_INDEX_FILE","GIT_WORK_TREE","GIT_OBJECT_DIRECTORY","GIT_ALTERNATE_OBJECT_DIRECTORIES"):
        e.check(k not in os.environ, "Redirecionamento do Git recusado")
    names = exact_list(plan)
    e.git_guard(plan)
    entries = []
    for name in names:
        data = e.expect(e.REPO/name,plan["rows"][name]["after"])
        oid = git_bytes("hash-object","--no-filters","-w","--stdin",data=data).strip()
        e.check(re.fullmatch(b"[0-9a-f]{40}",oid),"Objeto Git inválido")
        entries.append(b"100644 "+oid+b"\t"+name.encode()+b"\0")
    e.git_guard(plan)
    git_bytes("update-index","--add","-z","--index-info",data=b"".join(entries))
    verify(plan)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("indexar","indice","commit"))
    parser.add_argument("--plano",required=True)
    args=parser.parse_args()
    b,plan=e.verified(args.plano)
    android.valid_audit(args.plano)
    e.clients(e.REPO,b,plan["rows"])
    if args.action=="indexar":
        index(plan)
    committed=args.action=="commit"
    head=verify(plan,committed)
    result={"plan":args.plano,"head":head,"branch":e.BRANCH,"paths":plan["git"],
            "state":"COMMIT_VERIFIED" if committed else "INDEX_VERIFIED"}
    print(result["state"],head,e.report(e.M/("COMMIT_LOCAL.json" if committed else "INDICE.json"),result))


if __name__=="__main__":
    try:
        main()
    except Exception as ex:
        print("RECUSADO",type(ex).__name__,str(ex) if isinstance(ex,ValueError) else "verifique os recibos",file=sys.stderr)
        sys.exit(1)
