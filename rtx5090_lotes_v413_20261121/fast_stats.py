from pathlib import Path
from frontier_stats import analyze
if __name__=="__main__":
 import sys
 analyze(Path(sys.argv[1]))
