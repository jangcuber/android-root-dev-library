"""GitHub metadata enrichment via batched GraphQL (40 repos per request).

Results go to data/state/meta.json keyed by lowercase slug. Re-running only
refreshes entries older than `max_age_h` (incremental/resumable).
"""
from __future__ import annotations

import json
from datetime import datetime, timezone

from .common import CANDIDATES, STATE_DIR, gh_graphql, load_json, now_iso, save_json

META = STATE_DIR / "meta.json"
FIELDS = """
nameWithOwner url description stargazerCount forkCount isArchived isFork isMirror isPrivate
isDisabled pushedAt createdAt diskUsage homepageUrl
parent { nameWithOwner }
primaryLanguage { name }
licenseInfo { spdxId name }
latestRelease { tagName publishedAt }
repositoryTopics(first: 15) { nodes { topic { name } } }
defaultBranchRef { name target { oid } }
"""


def _age_h(ts: str) -> float:
    t = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - t).total_seconds() / 3600


def enrich(slugs: list[str] | None = None, max_age_h: float = 24 * 7, batch: int = 40):
    meta = load_json(META, {}) or {}
    if slugs is None:
        cands = load_json(CANDIDATES, {}) or {}
        slugs = [c["slug"] for c in cands.values() if not c.get("external")]
    todo = [s for s in slugs
            if s.lower() not in meta or _age_h(meta[s.lower()].get("fetched_at", "2000-01-01T00:00:00Z")) > max_age_h]
    print(f"[meta] {len(todo)} to fetch ({len(slugs)} total)", flush=True)
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        parts = []
        for j, s in enumerate(chunk):
            owner, name = s.split("/", 1)
            parts.append(f'r{j}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{ {FIELDS} }}')
        q = "query {\n" + "\n".join(parts) + "\n rateLimit { remaining } }"
        try:
            res = gh_graphql(q)
        except Exception as e:
            print(f"[meta] batch {i} failed: {e}")
            continue
        data = res.get("data") or {}
        for j, s in enumerate(chunk):
            node = data.get(f"r{j}")
            entry = {"fetched_at": now_iso()}
            if node is None:
                entry["missing"] = True  # deleted, renamed beyond redirect, or private
            else:
                entry.update({
                    "canonical": node["nameWithOwner"], "url": node["url"],
                    "description": node.get("description"), "stars": node["stargazerCount"],
                    "forks": node["forkCount"], "archived": node["isArchived"],
                    "is_fork": node["isFork"], "is_mirror": node["isMirror"],
                    "parent": (node.get("parent") or {}).get("nameWithOwner"),
                    "language": (node.get("primaryLanguage") or {}).get("name"),
                    "license": (node.get("licenseInfo") or {}).get("spdxId"),
                    "license_name": (node.get("licenseInfo") or {}).get("name"),
                    "pushed_at": node.get("pushedAt"), "created_at": node.get("createdAt"),
                    "disk_kb": node.get("diskUsage"),
                    "latest_release": (node.get("latestRelease") or {}).get("tagName"),
                    "latest_release_at": (node.get("latestRelease") or {}).get("publishedAt"),
                    "topics": [n["topic"]["name"] for n in node["repositoryTopics"]["nodes"]],
                    "default_branch": (node.get("defaultBranchRef") or {}).get("name"),
                    "head": ((node.get("defaultBranchRef") or {}).get("target") or {}).get("oid"),
                    "homepage": node.get("homepageUrl"),
                })
            meta[s.lower()] = entry
        save_json(META, meta)
        print(f"[meta] {min(i + batch, len(todo))}/{len(todo)} (rate remaining "
              f"{(data.get('rateLimit') or {}).get('remaining')})", flush=True)
    return meta
