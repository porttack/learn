#!/usr/bin/env python3 -I
"""Step 1: extract pages, sections, rules and year callouts from the attic PDFs.

Output goes to data/extracted/ (gitignored: it holds MATE's text, which is never published).
Needs poppler's `pdftotext`. Run: python3 -I ranger2027-src/extract/extract.py
"""
import json, re, subprocess, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = json.loads((ROOT / "sources.json").read_text())
ATTIC = (ROOT / SRC["attic_dir"]).resolve()
OUT = ROOT / "data" / "extracted"
OUT.mkdir(parents=True, exist_ok=True)

PREFIX = r"(?:MECH|ELEC(?:-NRD|-IS)?|DOC|CCC|OPER|FLUID|LASR)"
RULE_ID = re.compile(rf"\b{PREFIX}-\d{{3}}[A-Z]?\b")
RULE_DEF = re.compile(rf"^[\s●•\-–]*({PREFIX}-\d{{3}}[A-Z]?)\s*:\s*(.*)$")
LOOSE = re.compile(r"\b[A-Z]{2,6}(?:-[A-Z]{1,4})?-\d{2,4}[A-Za-z]?\b")
SPLIT_ID = re.compile(rf"\b{PREFIX}-\s*$|\b{PREFIX}\s*-\s+\d{{3}}")
HEADING = re.compile(r"^(PART \d+:.*|\d\.\d+(?:\.\d+)?\s+[A-Z][^.]{2,80}|TASK \d+:.*)$")
CALLOUT = re.compile(r"\b(New|Note) for (202\d)!!!", re.I)
LEADER = re.compile(r"\.{4,}\s*\d+\s*$")


def pages_of(doc):
    pdf = ATTIC / doc["file"]
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    raw = txt.split("\f")
    if raw and not raw[-1].strip():
        raw.pop()
    pages = []
    for i, t in enumerate(raw, 1):
        printed = None
        if doc["footer"]:
            m = re.search(re.escape(doc["footer"]) + r"\s+(\d+)\s*$", t.rstrip())
            if m:
                printed = int(m.group(1))
        pages.append({"pdf_page": i, "printed_page": printed, "text": t})
    return pages


def main():
    problems = collections.defaultdict(list)
    summary = {}
    all_rules = {}
    for doc in SRC["docs"]:
        pdf = ATTIC / doc["file"]
        if not pdf.exists():
            problems[doc["id"]].append(f"MISSING FILE: {doc['file']}")
            continue
        pages = pages_of(doc)
        no_print = [p["pdf_page"] for p in pages if p["printed_page"] is None]
        if doc["footer"] is None:
            problems[doc["id"]].append("no footer pattern configured: printed_page is null for every page (check how this PDF numbers its pages)")
        elif no_print:
            problems[doc["id"]].append(f"pages with no printed number (cover/blank?): pdf pages {no_print}")

        # sections: body headings vs TOC lines
        toc, body = [], []
        for p in pages:
            for line in p["text"].splitlines():
                s = line.strip()
                if LEADER.search(s):
                    toc.append(re.sub(r"\s*\.{4,}\s*\d+\s*$", "", s))
                elif HEADING.match(s):
                    body.append({"title": s, "pdf_page": p["pdf_page"], "printed_page": p["printed_page"]})
        toc_keys = {re.sub(r"\W+", "", t).lower() for t in toc}
        body_keys = {re.sub(r"\W+", "", b["title"]).lower() for b in body}
        for t in toc:
            if not HEADING.match(t):
                continue  # all-caps unnumbered headings are not tracked
            if re.sub(r"\W+", "", t).lower() not in body_keys:
                problems[doc["id"]].append(f"TOC entry never seen as a body heading: {t!r}")
        for b in body:
            if toc and re.sub(r"\W+", "", b["title"]).lower() not in toc_keys:
                problems[doc["id"]].append(f"body heading not in TOC: {b['title']!r} (pdf p{b['pdf_page']})")

        # rules and callouts
        rules, defs_seen, refs = [], collections.defaultdict(list), collections.defaultdict(set)
        callouts = []
        for p in pages:
            lines = p["text"].splitlines()
            for ln, line in enumerate(lines):
                m = RULE_DEF.match(line)
                if m:
                    rid = m.group(1)
                    defs_seen[rid].append(p["pdf_page"])
                    # text runs to next rule definition or heading, across pages
                    rules.append({"id": rid, "pdf_page": p["pdf_page"], "printed_page": p["printed_page"],
                                  "_start": (p["pdf_page"], ln), "first": m.group(2)})
                for rid in RULE_ID.findall(line):
                    refs[rid].add(p["printed_page"] or f"pdf{p['pdf_page']}")
                if SPLIT_ID.search(line):
                    problems[doc["id"]].append(f"possible split/spaced rule ID at pdf p{p['pdf_page']}: {line.strip()[:80]!r}")
                cm = CALLOUT.search(line)
                if cm:
                    para = [line.strip()]
                    for nxt in lines[ln + 1: ln + 8]:
                        if not nxt.strip():
                            break
                        para.append(nxt.strip())
                    callouts.append({"kind": cm.group(1).title(), "year": int(cm.group(2)), "pdf_page": p["pdf_page"],
                                     "printed_page": p["printed_page"], "text": " ".join(para)})
        # assemble rule text
        flat = [(p["pdf_page"], i, l) for p in pages for i, l in enumerate(p["text"].splitlines())]
        index = {(pg, i): k for k, (pg, i, _) in enumerate(flat)}
        starts = sorted(index[r["_start"]] for r in rules)
        for r in rules:
            k = index[r["_start"]]
            nxt = next((s for s in starts if s > k), len(flat))
            out = []
            for pg, i, l in flat[k:nxt]:
                s = l.strip()
                if k < flat.index((pg, i, l)) and HEADING.match(s):
                    break
                if re.search(r"RANGER CLASS\s+\d+\s*$", s) or not s and out and not out[-1]:
                    continue
                out.append(s)
            r["text"] = "\n".join(out).strip()
            del r["_start"], r["first"]
            r["referenced_on"] = sorted(map(str, refs[r["id"]]))
        dupes = {k: v for k, v in defs_seen.items() if len(v) > 1}
        for k, v in dupes.items():
            problems[doc["id"]].append(f"rule defined more than once: {k} on pdf pages {v}")
        defined = set(defs_seen)
        for rid in sorted(set(refs) - defined):
            problems[doc["id"]].append(f"referenced but never defined: {rid} (printed pages {sorted(map(str, refs[rid]))})")
        # near misses: loose pattern hits that are not valid strict IDs
        strict = {m.group(0) for p in pages for m in RULE_ID.finditer(p["text"])}
        near = collections.Counter(m.group(0) for p in pages for m in LOOSE.finditer(p["text"]) if m.group(0) not in strict)
        for k, n in near.items():
            problems[doc["id"]].append(f"near-miss ID (fails strict regex): {k} x{n}")
        # numbering gaps per prefix
        by_pref = collections.defaultdict(list)
        for rid in defined:
            m = re.match(rf"({PREFIX})-(\d{{3}})", rid)
            by_pref[m.group(1)].append(int(m.group(2)))
        for pref, nums in by_pref.items():
            gaps = sorted(set(range(1, max(nums) + 1)) - set(nums))
            if gaps:
                problems[doc["id"]].append(f"numbering gaps in {pref}: {gaps}")

        (OUT / f"{doc['id']}.pages.json").write_text(json.dumps(pages, indent=1))
        (OUT / f"{doc['id']}.sections.json").write_text(json.dumps(body, indent=1))
        (OUT / f"{doc['id']}.rules.json").write_text(json.dumps(rules, indent=1))
        (OUT / f"{doc['id']}.callouts.json").write_text(json.dumps(callouts, indent=1))
        per = collections.Counter(re.match(rf"({PREFIX})", r["id"]).group(1) for r in rules)
        summary[doc["id"]] = {"pages": len(pages), "sections": len(body), "rules": len(rules),
                              "per_prefix": dict(sorted(per.items())),
                              "callouts": len(callouts)}
        all_rules[doc["id"]] = {r["id"] for r in rules}

    print("== SUMMARY")
    for k, v in summary.items():
        print(k, json.dumps(v))
    if "m2026" in all_rules and "m2027" in all_rules:
        a, b = all_rules["m2026"], all_rules["m2027"]
        print("\n== rule IDs only in 2027:", sorted(b - a))
        print("== rule IDs only in 2026:", sorted(a - b))
    print("\n== PROBLEMS")
    for k, v in problems.items():
        print(f"-- {k} ({len(v)})")
        for x in v:
            print("   ", x)
    (OUT / "problems.json").write_text(json.dumps(problems, indent=1))


if __name__ == "__main__":
    sys.exit(main())
