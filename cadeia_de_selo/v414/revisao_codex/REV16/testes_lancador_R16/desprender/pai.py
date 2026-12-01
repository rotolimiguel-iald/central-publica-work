# -*- coding: utf-8 -*-
"""c1: real test of the detached relaunch. Starts two children of filho.py: one detached (hidden own console, own process group,
broken away from the caller's job), one plain (control). Then waits, so that the background task can be stopped from outside
while both children are still running. Nothing outside this test is touched."""
import os
import subprocess
import sys
import time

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
time.sleep(120)
