#!/usr/bin/env python3 -I
"""Create a standalone project from a KB template.

  python3 -I tools/new_project.py <template> <out_dir> --package com.me.tool [--name "My Tool"]
  python3 -I tools/new_project.py --list

Android templates (templates/android/<name>) become a self-contained Gradle project with
the ARDL component modules copied in when used. Module templates (templates/modules/<name>)
are copied with the module id set from --package (dots -> underscores).
"""
import argparse
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANDROID = os.path.join(ROOT, "templates", "android")
MODULES = os.path.join(ROOT, "templates", "modules")
COMPONENTS = os.path.join(ROOT, "components")
IGNORE = shutil.ignore_patterns("build", ".gradle", "local.properties", ".idea", "*.iml", ".kotlin")

DESCRIPTIONS = {
    "app-plain": "General Android app, no AndroidX (Views)",
    "app-compose": "Jetpack Compose app (Material 3, dynamic color, edge-to-edge)",
    "app-root": "Root app: libsu RootShell, env detection, reversible settings, safe mode",
    "app-shizuku": "Shizuku app: permission flow + UserService shell",
    "app-automation": "Per-app system settings automation (UsageStats + WRITE_SECURE_SETTINGS)",
    "app-customizer": "System customization: volume-key gestures (a11y) + QS tile",
    "xposed-legacy": "Legacy Xposed module (XposedBridge API 82) hooking system_server",
    "xposed-modern": "Modern Xposed module (libxposed API 102) + module app service",
    "magisk-module": "Magisk module (also KernelSU/APatch): boot scripts, bootloop guard, action.sh",
    "kernelsu-module": "KernelSU module with WebUI (ksu.exec) and boot-completed.sh",
    "apatch-module": "APatch module (APM)",
}


def rename_package(dest: str, old: str, new: str):
    old_path, new_path = old.replace(".", "/"), new.replace(".", "/")
    for dp, dn, fn in os.walk(dest):
        for f in fn:
            p = os.path.join(dp, f)
            if os.path.splitext(f)[1] in (".kt", ".java", ".kts", ".xml", ".pro", ".list", ".txt") or f == "xposed_init":
                s = open(p, encoding="utf-8").read()
                if old in s:
                    open(p, "w", encoding="utf-8").write(s.replace(old, new))
    for base in ("src/main/kotlin", "src/main/java", "src/test/kotlin"):
        src = os.path.join(dest, base, old_path)
        if os.path.isdir(src):
            tgt = os.path.join(dest, base, new_path)
            os.makedirs(os.path.dirname(tgt), exist_ok=True)
            shutil.move(src, tgt)
            # remove now-empty old parents
            d = os.path.dirname(src)
            while d != os.path.join(dest, base) and os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
                d = os.path.dirname(d)


def android_project(template: str, out: str, package: str, name: str | None):
    src = os.path.join(ANDROID, template)
    os.makedirs(out, exist_ok=False)
    shutil.copytree(src, os.path.join(out, "app"), ignore=IGNORE)
    for f in ("gradlew", "gradlew.bat", "gradle.properties", "build.gradle.kts"):
        shutil.copy2(os.path.join(ANDROID, f), out)
    shutil.copytree(os.path.join(ANDROID, "gradle"), os.path.join(out, "gradle"), ignore=IGNORE)
    build = open(os.path.join(out, "app", "build.gradle.kts")).read()
    uses_ardl = ':ardl-android' in build
    includes = ['":app"']
    if uses_ardl:
        for m in ("ardl-logic", "ardl-android"):
            shutil.copytree(os.path.join(COMPONENTS, m), os.path.join(out, m), ignore=IGNORE)
        includes += ['":ardl-logic"', '":ardl-android"']
    settings = open(os.path.join(ANDROID, "settings.gradle.kts")).read()
    settings = re.sub(r'include\(":app-plain".*?\)\n', "", settings, flags=re.S)
    settings = re.sub(r'include\(":ardl-logic".*', "", settings, flags=re.S)
    settings = settings.replace('rootProject.name = "ardl-templates"',
                                f'rootProject.name = "{(name or package.split(".")[-1]).replace(chr(34), "")}"')
    settings += f"include({', '.join(includes)})\n"
    settings = settings.replace("// All Android templates in one build so a single `./gradlew assembleDebug test` verifies them.\n"
                                "// Generate a standalone project from one template with: python3 -I tools/new_project.py\n",
                                f"// Generated from ARDL template '{template}'.\n")
    open(os.path.join(out, "settings.gradle.kts"), "w").write(settings)
    old_pkg = "dev.ardl.template." + template.replace("app-", "").replace("-", "")
    rename_package(os.path.join(out, "app"), old_pkg, package)
    if name:
        sp = os.path.join(out, "app", "src", "main", "res", "values", "strings.xml")
        s = open(sp).read()
        open(sp, "w").write(re.sub(r'(<string name="app_name">)[^<]*(</string>)', rf"\g<1>{name}\g<2>", s))
    sdk = os.path.expanduser("~/Library/Android/sdk")
    if os.path.isdir(sdk):
        open(os.path.join(out, "local.properties"), "w").write(f"sdk.dir={sdk}\n")
    with open(os.path.join(out, "ARDL_TEMPLATE.md"), "w") as f:
        f.write(f"# Generated from ARDL template `{template}`\n\n{DESCRIPTIONS.get(template, '')}\n\n"
                f"Build: `./gradlew assembleDebug test` (JDK 17+, Android SDK {('37' if template == 'xposed-modern' else '36')}).\n"
                "Components in `ardl-logic`/`ardl-android` are Apache-2.0 original code (see THIRD_PARTY_NOTICES.md of the KB);\n"
                "dependencies: libsu (Apache-2.0), Shizuku-API (MIT), HiddenApiBypass (Apache-2.0), libxposed (Apache-2.0).\n")


def module_project(template: str, out: str, package: str, name: str | None):
    shutil.copytree(os.path.join(MODULES, template), out, ignore=IGNORE)
    mod_id = re.sub(r"[^A-Za-z0-9._-]", "_", package.replace(".", "_"))
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9._-]+$", mod_id):
        sys.exit(f"invalid module id {mod_id}")
    for dp, _, fn in os.walk(out):
        for f in fn:
            p = os.path.join(dp, f)
            if f.endswith((".prop", ".html", ".md", ".sh")):
                s = open(p, encoding="utf-8").read()
                s2 = re.sub(r"ardl_(ksu_|apatch_)?example", mod_id, s)
                if name and f == "module.prop":
                    s2 = re.sub(r"^name=.*$", f"name={name}", s2, flags=re.M)
                if s2 != s:
                    open(p, "w", encoding="utf-8").write(s2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("template", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--package", default="com.example.tool")
    ap.add_argument("--name")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list or not a.template:
        for k, v in DESCRIPTIONS.items():
            print(f"{k:16} {v}")
        return
    if not re.match(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$", a.package):
        sys.exit("package must look like com.example.app")
    if os.path.exists(a.out):
        sys.exit(f"{a.out} exists")
    if os.path.isdir(os.path.join(ANDROID, a.template)):
        android_project(a.template, a.out, a.package, a.name)
    elif os.path.isdir(os.path.join(MODULES, a.template)):
        module_project(a.template, a.out, a.package, a.name)
    else:
        sys.exit(f"unknown template {a.template}; use --list")
    print(f"created {a.out} from {a.template}")


if __name__ == "__main__":
    main()
