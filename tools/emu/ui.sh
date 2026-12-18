#!/usr/bin/env bash
# tiny helpers for emulator UI checks: ui.sh SERIAL tap-text "Label" | dump
set -u
S=${1:?serial}; [[ $S == emulator-* ]] || { echo "refusing non-emulator"; exit 2; }
cmd=${2:?cmd}
dump() { adb -s "$S" shell uiautomator dump /sdcard/ui.xml >/dev/null </dev/null; adb -s "$S" exec-out cat /sdcard/ui.xml </dev/null; }
case $cmd in
  dump) dump | python3 -c 'import sys,re; print("\n".join(t for t in re.findall(r"text=\"([^\"]+)\"", sys.stdin.read())))' ;;
  tap-text)
    xy=$(dump | python3 -c '
import sys,re
x=sys.stdin.read(); lab=sys.argv[1]
for m in re.finditer(r"<node [^>]*>", x):
    n=m.group(0)
    if f"text=\"{lab}\"" in n:
        a,b,c,d=map(int,re.search(r"bounds=\"\[(\d+),(\d+)\]\[(\d+),(\d+)\]\"",n).groups()); print((a+c)//2,(b+d)//2); break' "$3")
    [[ -n $xy ]] || { echo "not found: $3"; exit 1; }
    adb -s "$S" shell input tap $xy </dev/null; sleep "${4:-2}" ;;
esac
