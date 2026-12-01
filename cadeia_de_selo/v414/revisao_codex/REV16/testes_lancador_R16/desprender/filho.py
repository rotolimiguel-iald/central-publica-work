# -*- coding: utf-8 -*-
"""c1: a child of the detached-relaunch test: writes its PID, waits 40 s, then writes that it survived."""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
name = sys.argv[1]
open(os.path.join(HERE, "pid_%s.txt" % name), "w").write(str(os.getpid()))
time.sleep(40)
open(os.path.join(HERE, "sobreviveu_%s.txt" % name), "w").write("sim")
