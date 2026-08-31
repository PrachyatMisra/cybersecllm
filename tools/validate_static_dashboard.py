#!/usr/bin/env python3
"""Validate the embedded snapshot blocks inside the static dashboard build.

Checks that every ``application/json`` block in ``dashboard.html`` parses,
that the graph snapshot is non-empty, and that every attack-path node id
resolves against the graph. Intended for local checks and CI use:

    python tools/validate_static_dashboard.py
"""
import json
import re
import sys
from pathlib import Path

EXPECTED = {
    "mock-graph-data",
    "mock-graph-stats",
    "mock-attack-paths",
    "mock-rag-responses",
    "mock-ingestion",
    "mock-cypher",
}


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    html = (root / "dashboard.html").read_text(encoding="utf-8")
    blocks = dict(re.findall(
        r'<script type="application/json" id="([^"]+)">(.*?)</script>', html, re.S
    ))

    missing = EXPECTED - set(blocks)
    if missing:
        print(f"FAIL: missing snapshot blocks: {sorted(missing)}")
        return 1

    for block_id in sorted(EXPECTED):
        json.loads(blocks[block_id])
        print(f"  snapshot OK: {block_id}")

    graph = json.loads(blocks["mock-graph-data"])
    ids = {n["id"] for n in graph["nodes"]}
    assert len(graph["nodes"]) > 0 and len(graph["links"]) > 0, "graph snapshot is empty"

    for analysis in json.loads(blocks["mock-attack-paths"]):
        for path in analysis["paths"]:
            unknown = [i for i in path["ids"] if i not in ids]
            if unknown:
                print(f"FAIL: {analysis['id']} references unknown nodes: {unknown}")
                return 1

    print(
        f"Static dashboard verified: {len(graph['nodes'])} nodes, "
        f"{len(graph['links'])} links, all attack paths resolve."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
