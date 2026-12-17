#!/usr/bin/env bash
# Elaborate one .lean file against the built sandbox C:\t\k418\final, read-only (no lake, no writes there).
# usage: compilar_piso.sh <file.lean> <log>
set -u
SB="C:/t/k418/final"
LEAN="$HOME/.elan/toolchains/leanprover--lean4---v4.31.0/bin/lean.exe"
LP="$SB/.lake/build/lib/lean"
for p in Cli LeanSearchClient Qq aesop batteries importGraph mathlib plausible proofwidgets; do
  LP="$LP;$SB/.lake/packages/$p/.lake/build/lib/lean"
done
export LEAN_PATH="$LP"
export LEAN_NUM_THREADS=4
start=$(date +%s)
"$LEAN" "$1" > "$2" 2>&1
rc=$?
echo "rc=$rc em $(( $(date +%s) - start )) s" >> "$2"
echo "rc=$rc"
