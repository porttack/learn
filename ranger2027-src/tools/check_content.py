#!/usr/bin/env python3 -I
"""Validate data/content/*.json against data/extracted/ and guard against copied manual text.
Run: python3 -I ranger2027-src/tools/check_content.py [file ...]   (default: every data/content/*.json)
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXT = ROOT / "data" / "extracted"
SRC = {d["id"]: d for d in json.loads((ROOT / "sources.json").read_text())["docs"]}
TAGS = {"frame","wiring-sid","connectors-tether","imaging","rov-sensors","float-em","float-sensors",
        "room-inventory","documentation","safety","scoring"}
VEHICLES = {"rov","float","team"}
OVERLAP_WORDS = 12

def words(s): return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower())

pages = {d: json.loads((EXT / f"{d}.pages.json").read_text()) for d in SRC if (EXT / f"{d}.pages.json").exists()}
by_printed = {d: {p["printed_page"]: p for p in ps if p["printed_page"]} for d, ps in pages.items()}
defined = {d: {r["id"] for r in json.loads((EXT / f"{d}.rules.json").read_text())} for d in pages}
sections = {d: json.loads((EXT / f"{d}.sections.json").read_text()) for d in pages}
def span_ok(doc, sec, pg):
    """True if heading `sec` starts at or before printed page pg and the next heading of the same depth starts at or after pg."""
    hs = [h for h in sections.get(doc, []) if h["printed_page"] is not None]
    depth = re.match(r"(\d+(?:\.\d+)*)\s", sec).group(1).count(".")
    same = [h for h in hs if (m := re.match(r"(\d+(?:\.\d+)*)\s", h["title"])) and m.group(1).count(".") == depth]
    for i, h in enumerate(same):
        if h["title"].lower() == sec.lower():
            nxt = same[i + 1]["printed_page"] if i + 1 < len(same) else 10**6
            return h["printed_page"] <= pg <= nxt
    return None  # heading not found
# n-gram index of manual text for the copy guard
grams = set()
for ps in pages.values():
    for p in ps:
        w = words(p["text"])
        for i in range(len(w) - OVERLAP_WORDS + 1):
            grams.add(" ".join(w[i:i + OVERLAP_WORDS]))

def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("cite",): yield from strings(v)
    elif isinstance(o, list):
        for v in o: yield from strings(v)

def all_cites(o):
    """Every citation dict under any key named 'cite', at any depth."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "cite" and isinstance(v, list):
                for c in v:
                    if isinstance(c, dict): yield c
            else:
                yield from all_cites(v)
    elif isinstance(o, list):
        for v in o: yield from all_cites(v)

errors, warns, seen = [], [], set()
files = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "data" / "content").glob("*.json")) + sorted((ROOT / "data" / "content" / "plans").glob("*.json"))
for f in files:
    data = json.loads(f.read_text())
    for e in data:
        ident = e.get("id", "?")
        if ident in seen: errors.append(f"{f.name} {ident}: duplicate id")
        seen.add(ident)
        for sl in (e.get("slides") or []):  # decks: every slide, and every detail slide under it, must cite a page
            for x in [sl] + (sl.get("down") or []):
                if not x.get("cite"): errors.append(f"{f.name} {ident}: slide {x.get('id')} ({x.get('title')}) has no citation")
        for t in e.get("tags", []):
            if t not in TAGS: errors.append(f"{f.name} {ident}: unknown tag {t!r}")
        if not e.get("tags"): errors.append(f"{f.name} {ident}: no tags")
        if e.get("vehicle") not in VEHICLES: errors.append(f"{f.name} {ident}: bad vehicle {e.get('vehicle')!r}")
        if not e.get("cite") and not e.get("no_cite"): errors.append(f"{f.name} {ident}: no citation")
        for c in all_cites(e):
            doc, pg = c.get("doc"), c.get("printed_page")
            if doc not in SRC: errors.append(f"{f.name} {ident}: unknown doc {doc!r}"); continue
            if not c.get("section"): errors.append(f"{f.name} {ident}: citation without section")
            if not isinstance(pg, int): errors.append(f"{f.name} {ident}: citation without printed page"); continue
            page = by_printed.get(doc, {}).get(pg)
            if not page: errors.append(f"{f.name} {ident}: {doc} has no printed page {pg}"); continue
            sec = c["section"]
            m = re.match(r"(\d+(?:\.\d+)*)\s", sec)
            if m and doc in sections:
                ok = span_ok(doc, sec, pg)
                if ok is None: warns.append(f"{f.name} {ident}: section '{sec}' not found as a heading in {doc}")
                elif not ok: warns.append(f"{f.name} {ident}: section '{sec}' does not span {doc} p{pg}")
            need = c.get("find")
            if need and len(need.split()) > 8: errors.append(f"{f.name} {ident}: find phrase longer than 8 words")
            if need:
                norm = lambda x: re.sub(r"[\s\u00ad]+", " ", x.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')).lower()
                if norm(need) not in norm(page["text"]):
                    errors.append(f"{f.name} {ident}: phrase {need!r} not on {doc} printed page {pg}")
            rule = c.get("rule")
            if rule:
                if rule not in defined[doc]: errors.append(f"{f.name} {ident}: {rule} not defined in {doc}")
                elif rule not in page["text"]: errors.append(f"{f.name} {ident}: {rule} not on {doc} printed page {pg}")
        for s in strings(e):
            if "—" in s or "–" in s: errors.append(f"{f.name} {ident}: em/en dash")
            for m in re.finditer(r"[\"“]([^\"”]+)[\"”]", s):
                if len(m.group(1).split()) >= 25: errors.append(f"{f.name} {ident}: quote of 25+ words")
            w = words(s)
            for i in range(len(w) - OVERLAP_WORDS + 1):
                if " ".join(w[i:i + OVERLAP_WORDS]) in grams:
                    errors.append(f"{f.name} {ident}: {OVERLAP_WORDS} word run copied from a manual: {' '.join(w[i:i+OVERLAP_WORDS])!r}"); break
        if e.get("confidence") == "low": warns.append(f"{f.name} {ident}: low confidence")
# plans: both plans read the same scored items in tasks.json by id
_tasks = {e["id"]: e for e in json.loads((ROOT / "data/content/tasks.json").read_text()) if e.get("kind") == "item"}
for f in files:
    if f.parent.name != "plans": continue
    data = json.loads(f.read_text())
    if not any(e["kind"] == "design" for e in data): continue
    dids = {e["id"] for e in data if e["kind"] == "design"}
    once = set()
    for e in data:
        if e["kind"] != "assignment": continue
        if e["item"] not in _tasks: errors.append(f"{f.name} {e['id']}: unknown task item {e['item']}")
        if e["item"] in once: errors.append(f"{f.name}: item {e['item']} assigned twice")
        once.add(e["item"])
        if e["primary"] not in dids or any(x not in dids for x in e["supporting"]): errors.append(f"{f.name} {e['id']}: unknown design")
        if e["primary"] in e["supporting"]: errors.append(f"{f.name} {e['id']}: primary also listed as supporting")
    for e in data:
        if e["kind"] == "design" and any(x not in dids for x in e.get("depends_on", [])): errors.append(f"{f.name} {e['id']}: unknown dependency")
    # dependency loops
    st = {}
    deps = {e["id"]: e.get("depends_on", []) for e in data if e["kind"] == "design"}
    def visit(n):
        if st.get(n) == 1: errors.append(f"{f.name}: dependency loop at {n}"); return
        if st.get(n): return
        st[n] = 1
        for m in deps.get(n, []): visit(m)
        st[n] = 2
    for n in deps: visit(n)
    counted = [i for i, e in _tasks.items() if e.get("counts", True)]
    print(f"{f.name}: {len(once)} of {len(counted)} scored items have a primary design")
print(f"checked {len(seen)} items in {len(files)} file(s)")
for w in warns: print("WARN", w)
for x in errors: print("ERROR", x)
sys.exit(1 if errors else 0)
