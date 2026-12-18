#!/usr/bin/env python3 -I
"""Validate and zip a Magisk/KernelSU/APatch module directory.

  python3 -I tools/build_module.py <module_dir> <out.zip>

Checks: module.prop strict format (Magisk docs), id regex, integer versionCode, LF line
endings in text files, `sh -n` syntax of every *.sh, update-binary/updater-script present.
"""
import os
import re
import subprocess
import sys
import zipfile

ID_RX = re.compile(r"^[a-zA-Z][a-zA-Z0-9._-]+$")
REQUIRED_PROPS = ["id", "name", "version", "versionCode", "author", "description"]
TEXT_EXT = {".sh", ".prop", ".rule", ".md", ".html", ".js", ".css", ".json", ".txt", ""}


def check(mod: str) -> list[str]:
    errs = []
    prop = os.path.join(mod, "module.prop")
    if not os.path.isfile(prop):
        return ["module.prop missing"]
    kv = {}
    for line in open(prop, encoding="utf-8").read().splitlines():
        if line.strip() and "=" in line:
            k, v = line.split("=", 1)
            kv[k] = v
    for k in REQUIRED_PROPS:
        if k not in kv:
            errs.append(f"module.prop: missing {k}")
    if "id" in kv and not ID_RX.match(kv["id"]):
        errs.append(f"module.prop: id '{kv['id']}' does not match {ID_RX.pattern}")
    if "versionCode" in kv and not kv["versionCode"].isdigit():
        errs.append("module.prop: versionCode must be an integer")
    for sub in ("META-INF/com/google/android/update-binary", "META-INF/com/google/android/updater-script"):
        if not os.path.isfile(os.path.join(mod, sub)):
            errs.append(f"{sub} missing")
    for dp, _, fn in os.walk(mod):
        for f in fn:
            p = os.path.join(dp, f)
            ext = os.path.splitext(f)[1]
            if ext in TEXT_EXT and b"\r" in open(p, "rb").read():
                errs.append(f"{os.path.relpath(p, mod)}: CRLF/CR line endings (must be LF)")
            if ext == ".sh" or f == "update-binary":
                r = subprocess.run(["sh", "-n", p], capture_output=True, text=True)
                if r.returncode:
                    errs.append(f"{os.path.relpath(p, mod)}: sh -n: {r.stderr.strip()}")
    return errs


def build(mod: str, out: str):
    errs = check(mod)
    if errs:
        print("\n".join("ERROR " + e for e in errs))
        sys.exit(1)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for dp, _, fn in os.walk(mod):
            for f in sorted(fn):
                if f == "README.md" or f.startswith("."):
                    continue
                p = os.path.join(dp, f)
                arc = os.path.relpath(p, mod)
                zi = zipfile.ZipInfo.from_file(p, arc)
                zi.external_attr = (0o755 if f.endswith(".sh") or f == "update-binary" else 0o644) << 16
                z.writestr(zi, open(p, "rb").read(), zipfile.ZIP_DEFLATED)
    print(f"OK {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    build(sys.argv[1], sys.argv[2])
