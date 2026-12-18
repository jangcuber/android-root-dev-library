#!/usr/bin/env python3 -I
"""ARDL — Android Root Dev Library command line.

Run from anywhere:  python3 -I tools/ardl.py <command> [...]
(-I keeps the interpreter from importing modules out of the current directory;
 the package path below is added explicitly.)
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main(argv=None):
    p = argparse.ArgumentParser(prog="ardl", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("discover", help="find candidate repositories")
    d.add_argument("--sources", default="seeds,awesome,lsposed_repo,fdroid,searches")
    d.add_argument("--related-from", default="", help="comma list of slugs whose README links to follow")
    d.add_argument("--force", action="store_true")

    m = sub.add_parser("meta", help="fetch GitHub metadata for candidates")
    m.add_argument("--max-age-h", type=float, default=24 * 7)

    sub.add_parser("triage", help="score candidates and write data/projects/*.json")

    f = sub.add_parser("fetch", help="shallow-clone or update curated sources")
    f.add_argument("--tier", default="deep", help="deep|curated|all")
    f.add_argument("--only", default="", help="comma list of slugs")
    f.add_argument("--update", action="store_true", help="git fetch existing clones")

    sub.add_parser("index", help="(re)build symbol index + SQLite DB incrementally")
    sub.add_parser("build", help="rebuild SQLite DB from JSON records (no symbol rescan)")

    s = sub.add_parser("search", help="search projects/features/code")
    s.add_argument("query", nargs="+")
    s.add_argument("--type", default="all", choices=["all", "feature", "project", "symbol", "code"])
    s.add_argument("--android", type=int, help="target API level / Android major (e.g. 14 or 34)")
    s.add_argument("--vendor", help="samsung|xiaomi|oneplus|pixel|aosp|...")
    s.add_argument("--root", help="none|adb|shizuku|root|magisk|kernelsu|apatch|xposed")
    s.add_argument("--license", help="permissive|weak-copyleft|copyleft|unknown")
    s.add_argument("--limit", type=int, default=10)
    s.add_argument("--json", action="store_true")
    s.add_argument("--project", help="restrict code/symbol search to a project slug")

    sh = sub.add_parser("show", help="show a feature or project record with code locations")
    sh.add_argument("id")
    sh.add_argument("--code", action="store_true", help="print code excerpts")

    sub.add_parser("validate", help="verify feature records point at real files/symbols")
    u = sub.add_parser("update", help="full incremental update cycle + change report")
    u.add_argument("--no-discover", action="store_true")
    u.add_argument("--no-fetch", action="store_true")
    e = sub.add_parser("eval", help="run retrieval eval (eval/queries.json)")
    e.add_argument("--verbose", action="store_true")
    sub.add_parser("stats", help="print KB statistics")
    sub.add_parser("dedupe", help="report forks/mirrors/duplicates")
    sub.add_parser("docs", help="regenerate SOURCES.md and docs/STATS.md")

    a = p.parse_args(argv)

    if a.cmd == "discover":
        from ardl import discover
        rel = [x for x in a.related_from.split(",") if x]
        discover.run(a.sources.split(","), force=a.force, related_from=rel)
    elif a.cmd == "meta":
        from ardl import meta
        meta.enrich(max_age_h=a.max_age_h)
    elif a.cmd == "triage":
        from ardl import triage
        triage.run()
    elif a.cmd == "fetch":
        from ardl import fetch
        fetch.run(tier=a.tier, only=[x for x in a.only.split(",") if x], update=a.update)
    elif a.cmd == "index":
        from ardl import indexer
        indexer.run(full_scan=True)
    elif a.cmd == "build":
        from ardl import indexer
        indexer.run(full_scan=False)
    elif a.cmd == "search":
        from ardl import search
        search.cli(a)
    elif a.cmd == "show":
        from ardl import search
        search.show(a.id, code=a.code)
    elif a.cmd == "validate":
        from ardl import validate
        sys.exit(validate.run())
    elif a.cmd == "update":
        from ardl import update
        update.run(discover=not a.no_discover, fetch=not a.no_fetch)
    elif a.cmd == "eval":
        from ardl import evaluate
        evaluate.run(verbose=a.verbose)
    elif a.cmd == "stats":
        from ardl import search
        search.stats()
    elif a.cmd == "docs":
        from ardl import docs
        docs.run()
    elif a.cmd == "dedupe":
        from ardl import triage
        triage.dedupe_report()


if __name__ == "__main__":
    main()
