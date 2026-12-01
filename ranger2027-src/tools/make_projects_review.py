#!/usr/bin/env python3 -I
"""Writes PROJECTS-REVIEW.md from data/content/projects.json (so the review note cannot drift from the checked citations)."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = {d["id"]: d for d in json.loads((ROOT / "sources.json").read_text())["docs"]}
P = json.loads((ROOT / "data/content/projects.json").read_text())
def cite(c):
    out = f'{SRC[c["doc"]]["title"]}, p. {c["printed_page"]}, §{c["section"]}' if c["section"][0].isdigit() else f'{SRC[c["doc"]]["title"]}, p. {c["printed_page"]}, {c["section"]}'
    return out + (f', {c["rule"]}' if c.get("rule") else "")
def cites(cs): return "; ".join(cite(c) for c in cs)
L = ["# Pair projects: review against the 2027 manual", "",
 "Source: `attic/ROV 2027 RANGER Pair Projects and the BOM Standard.md`. Nothing in that file was edited. Every number in it was checked against the 2027 RANGER Competition Manual (and, for the float, the Floats Preview). This note is generated from `data/content/projects.json`; regenerate it with `python3 -I tools/make_projects_review.py`.", "",
 "## Summary", ""]
cnt = {"ok": 0, "fix": 0, "missing": 0}
for p in P:
    for v in p.get("verified", []): cnt[v["status"]] += 1
L += [f"- {cnt['ok']} claims confirmed, {cnt['fix']} to correct, {cnt['missing']} manual rules the doc does not mention.",
      "- Six numbers or references to fix are below. The rest of the doc's numbers (size and weight tiers, fuse table, 25 A, 14.8 V, tether math, turbidity levels, float depths) are correct.",
      "- The bigger finding is **what no pair owns** (last section): about 95 of the 350 product demonstration points and almost all of the 300 engineering and communication points.", "",
      "## Corrections", ""]
n = 0
for p in P:
    for v in p.get("verified", []):
        if v["status"] == "fix":
            n += 1; L += [f"{n}. **Project {p['number']}, {p['title']}.** {v['claim']}", f"   - Fix: {v['note']}", f"   - See: {cites(v['cite'])}", ""]
L += ["## Rules the doc does not mention, by project", ""]
for p in P:
    ms = [v for v in p.get("verified", []) if v["status"] == "missing"]
    if not ms: continue
    L += [f"### Project {p['number']}: {p['title']}", ""]
    for v in ms: L += [f"- {v['claim']}", f"  - Suggest: {v['note']}", f"  - See: {cites(v['cite'])}"]
    L += [""]
L += ["## Manual requirements that no pair owns", "",
 "| Requirement | Points | Where in the manual | Closest pair |", "|---|---|---|---|",
 "| Task 1.2 mid-water species program (autonomous 20, manual 10, early explanation 5) | 25 | 2027 RANGER Competition Manual, p. 29 to 31, Task 1.2 | Project 4 says \"or split off\" |",
 "| Task 2.3 hurricane tasks: eye position, mapping software plot, labeled track, AI predicted path | 20 | 2027 RANGER Competition Manual, p. 37 to 41, Task 2.3 | none |",
 "| Task 2.4 autonomous docking (20 versus 10 manual) | 20 | 2027 RANGER Competition Manual, p. 41 to 43, Task 2.4 | Project 4 (camera), no software owner |",
 "| Task 2.6 loss of communications: off switch, surfacing program, signal, protocol document | 30 | 2027 RANGER Competition Manual, p. 43 to 45, Task 2.6 | Project 5 mentions it, no software owner |",
 "| Pilot controls, thruster mixing, PWM current limit, topside software | part of every task | 2027 RANGER Competition Manual, p. 76, §3.3.3 Current | Project 2 mentions the PWM cap only |",
 "| Manipulators and mission tools for every prop (grabbers, a level-turning tool, a plug inserter) | most of the 350 | 2027 RANGER Competition Manual, p. 25 to 43, Tasks 1 to 2 | Project 1 lists tool mounts only |",
 "| Technical documentation (25 pages) | 100 | 2027 RANGER Competition Manual, p. 96, §4.2 Technical Documentation | none |",
 "| Engineering presentation (15 minutes plus 15 minutes of questions, no slides) | 100 | 2027 RANGER Competition Manual, p. 96 to 97, §4.3 Engineering Presentation | none |",
 "| Marketing display (digital copy by May 20, printed 36 by 48 in) | 60 | 2027 RANGER Competition Manual, p. 98 to 100, §4.4 Marketing Display | none |",
 "| Spec sheet, corporate responsibility | 20 + 20 | 2027 RANGER Competition Manual, p. 94 and p. 100, §4.1 and §4.5 | none |",
 "| JSEA (required to run at the World Championship), company safety review (DOC-005), pre-inspection documents | 5 + 10 + 20 | 2027 RANGER Competition Manual, p. 57 to 64, §2.1 and §2.2 | none |",
 "| Fluid power quiz (only if hydraulics or pneumatics are used) | gate | 2027 RANGER Competition Manual, p. 82, §3.6.8 Fluid Power Quiz, FLUID-013 | none |",
 "| Deck operations: launch and recovery by hand, two float operators, demo team roles, size and weight line-up | scored per run | 2027 RANGER Competition Manual, p. 88 to 90, §3.2 Procedural | none |", "",
 "## Recommendations (nothing is changed until you decide)", "",
 "1. **Add a ninth project: controls, autonomy and mission tools.** It would own pilot software, the PWM current cap (Project 2's FLA depends on it), autonomous docking, the loss of communications protocol, the species program and the hurricane tasks, plus the manipulators. Project 4's software note already points that way.",
 "2. **Make documentation a team job with named owners,** not a project. The manual itself suggests roles (CEO, CFO, regulatory affairs, R&D, systems engineering, marketing, ESG analyst): 2027 RANGER Competition Manual, p. 3, Think of Yourselves as Entrepreneurs. Each pair could write its own section of the 25 page technical document from its design brief.",
 "3. **Give Project 8 the deck and inspection checklist** (spare fuses, ruler, ammeter, printed JSEA and documents, clear enclosures).",
 "4. **Check the head count.** Eight projects need 16 students. Your doc covers an odd count by giving Project 8 three, but 14 students would leave one project without a pair.", "",
 "## Possible errors in the manual itself (ask MATE)", "",
 "- Task 1 is stated as 125 points, but its listed items add to 120. The three task totals add to the stated 350, so one Task 1 item may be listed 5 points low. See 2027 RANGER Competition Manual, p. 25, Task 1.",
 "- The marketing display is 60 points on the scoring overview (2027 RANGER Competition Manual, p. 6, Scoring Overview), but the display section says each judge gives up to 50 (p. 99, §4.4 Marketing Display). The total rose from 745 to 805, which fits 60.",
 "- The float's 5 point 'Game Plan' wording seems to require a buoyancy engine, though a different mechanism still earns profile points. See 2027 MATE Floats Preview Mission (RANGER/PIONEER), p. 3, Task 3.", ""]
(ROOT / "PROJECTS-REVIEW.md").write_text("\n".join(L))
print("wrote PROJECTS-REVIEW.md", len(L), "lines")
