"""Retrieval evaluation over eval/queries.json.

A query counts as a hit@k when one of the top-k feature results belongs to an expected
project AND (if given) its id contains one of the expected substrings. Results go to
eval/results.json and are summarised in TEST_REPORT.md by the maintainer.
"""
from __future__ import annotations

import json

from .common import ROOT, now_iso, save_json
from .search import search_features


def judge(f: dict, q: dict) -> bool:
    if q.get("expect_ids"):
        return f["id"] in q["expect_ids"]
    proj_ok = f.get("project") in q["expect_projects"]
    subs = q.get("expect_feature_substr") or []
    id_ok = not subs or any(s in f["id"] for s in subs)
    return proj_ok and id_ok


SETS = {"own": "queries.json", "blind": "queries_blind.json"}


def run(verbose: bool = False, k: int = 5):
    out = {}
    for name, fn in SETS.items():
        path = ROOT / "eval" / fn
        if path.exists():
            out[name] = run_set(name, json.load(open(path, encoding="utf-8")), verbose, k)
    save_json(ROOT / "eval" / "results.json", {"summary": out.get("own", {}).get("summary"),
                                               "sets": out})
    print(json.dumps({n: v["summary"] for n, v in out.items()}))
    return out


def run_set(name: str, all_qs: list, verbose: bool, k: int) -> dict:
    qs = [q for q in all_qs if not q.get("probe") and not q.get("gap")]
    rows, h1, hk, rr, proj_k = [], 0, 0, 0.0, 0
    for q in qs:
        res = search_features(q["query"], limit=10, **{x: q.get("filters", {}).get(x) for x in
                                                       ("android", "vendor", "root", "license")})
        rank = next((i + 1 for i, f in enumerate(res) if judge(f, q)), None)
        exp_proj = q.get("expect_projects") or [i.split(":")[0] for i in q.get("expect_ids", [])]
        prank = next((i + 1 for i, f in enumerate(res)
                      if f.get("project") in exp_proj or f["id"].split(":")[0] in exp_proj), None)
        h1 += rank == 1
        hk += bool(rank and rank <= k)
        proj_k += bool(prank and prank <= k)
        rr += 1 / rank if rank else 0
        rows.append({"id": q["id"], "query": q["query"], "rank": rank, "project_rank": prank,
                     "top": [f["id"] for f in res[:k]]})
        if verbose or not rank or rank > k:
            print(f"[{name}] {q['id']} rank={rank} prank={prank} {q['query']}\n    top: {', '.join(f['id'] for f in res[:3])}")
    n = len(qs)
    summary = {"at": now_iso(), "queries": n, "hit@1": round(h1 / n, 3), f"hit@{k}": round(hk / n, 3),
               f"project_hit@{k}": round(proj_k / n, 3), "mrr": round(rr / n, 3),
               "known_gaps": [q["id"] for q in all_qs if q.get("gap")],
               "probes": len([q for q in all_qs if q.get("probe")])}
    return {"summary": summary, "rows": rows}
