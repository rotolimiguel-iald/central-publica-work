# -*- coding: utf-8 -*-
"""c1: the detach test as the launcher will do it: start the children and exit at once (they become orphans)."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FLAGS = 0x08000000 | 0x00000200 | 0x01000000      # CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP | CREATE_BREAKAWAY_FROM_JOB
for name, flags in (("desprendido", FLAGS), ("comum", 0)):
    out = open(os.path.join(HERE, "console_%s.txt" % name), "ab")
    try:
        p = subprocess.Popen([sys.executable, os.path.join(HERE, "filho.py"), name], stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT,
                             cwd=HERE, creationflags=flags, close_fds=True)
        print(name, "pid", p.pid, flush=True)
    except OSError as e:
        print(name, "falhou", repr(e), flush=True)
