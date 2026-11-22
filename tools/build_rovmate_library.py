#!/usr/bin/env python3
"""Build the /rov library from the AngelFish materials saved in attic/angelfish/.

Reads (all gitignored, saved from the links in SeaMATE's AngelFish General Guide):
    attic/angelfish/decks/NN-title.md   title and source link of each slide deck
    attic/angelfish/decks/raw/*.html    the published decks (slide text is read from these)
    attic/angelfish/docs/*.txt          the published Google Docs (title and source link only are used)
    attic/angelfish/standards/*.pdf     the standards and assessment PDFs (names only)

Writes:
    _rovmatedecks/NN-slug.md   one page per deck: its slide text as an outline, credited to MATE (CC BY-NC-SA 4.0)
    _data/rovmate_library.yml  every deck, document and PDF, with its guide section, for the library page and the session pages

Run again after the attic changes; it overwrites what it wrote. The slide text is MATE's, kept on pages whose source
is `mate-angelfish`, never mixed into the teacher's own session pages.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "attic" / "angelfish"

# The guide's own order and times. id, kind, title as the guide words it, section id.
SECTIONS = [
    ("intro", "Intro to ROVs", "2 h for quick building, 20 min for the mission"),
    ("tools", "Tools and frame", "20 to 30 min tools, 1 h frame"),
    ("team", "Team building", "30 min"),
    ("electronics", "Basic electronics", "1 h"),
    ("power", "Power", "20 min"),
    ("control", "Control box", "2 h"),
    ("tether", "Tether", "30 min"),
    ("propulsion", "Propulsion", "45 min"),
    ("troubleshooting", "Troubleshooting", "45 min"),
    ("payload", "Payload (hydraulics)", "1 h"),
    ("buoyancy", "Buoyancy and ballast", "30 min"),
    ("outside", "ROVs outside the classroom", "1 h competition, 30 min field trips, 15 min workforce, 2 h questions"),
    ("safety", "Safety and operations", "20 min safety, 1 to 3 h pool"),
    ("kit", "Kit and materials", ""),
    ("standards", "Standards and assessments", ""),
]
ITEMS = [
    # id, kind, title (matches the saved file's title), section
    ("rov-101", "deck", "ROV 101 and ROV Design", "intro"),
    ("design-cycle", "deck", "Engineering Design Cycle using ROV-in-a-Bag", "intro"),
    ("rov-mission", "deck", "ROV Mission", "intro"),
    ("bag-howto", "doc", "How to Implement ROV-in-a-Bag", "intro"),
    ("team-started", "deck", "How to Get a Team Started", "intro"),
    ("using-tools", "deck", "Using Tools", "tools"),
    ("frame-info", "doc", "General Frame Information", "tools"),
    ("frame-design", "deck", "Frame Design and Stability", "tools"),
    ("rovar", "deck", "ROVAR: Physics of ROV Motion App", "tools"),
    ("tool-management", "deck", "Tools and Tool Management in the Classroom", "tools"),
    ("company-formation", "doc", "Company Formation", "team"),
    ("multimeter", "deck", "Multi-meter Basics", "electronics"),
    ("switches", "deck", "How Switches Work", "electronics"),
    ("solder-seal", "deck", "Solder & Seal Connectors", "power"),
    ("power-wire", "deck", "Creating your ROV’s power wire", "power"),
    ("power-options", "doc", "Power Options for your ROV", "power"),
    ("control-box", "doc", "Building the AngelFish Control Box", "control"),
    ("tether-info", "doc", "General Tether Information", "tether"),
    ("tether-connect", "deck", "Connecting the Tether to the Control Box", "tether"),
    ("propellers", "deck", "Attaching Propellers to the Motors", "propulsion"),
    ("tether-cross", "deck", "Creating the Tether Management Cross", "propulsion"),
    ("motors", "deck", "Connecting the Motors to the Tether", "propulsion"),
    ("sid", "deck", "AngelFish System Integration Diagram (SID)", "troubleshooting"),
    ("troubleshooting", "deck", "Basic Electrical Troubleshooting - AngelFish", "troubleshooting"),
    ("tracing-voltage", "deck", "Tracing Voltage through the AngelFish ROV", "troubleshooting"),
    ("hydraulics", "deck", "Hydraulic Manipulators", "payload"),
    ("manipulators", "deck", "Non-moving manipulators", "payload"),
    ("buoyancy", "deck", "ROV Buoyancy", "buoyancy"),
    ("competition", "deck", "The MATE ROV Competition", "outside"),
    ("competition-videos", "doc", "MATE ROV Competition Videos", "outside"),
    ("field-trips", "doc", "Virtual Field Trips", "outside"),
    ("learning-questions", "doc", "Directed Learning Questions", "outside"),
    ("learning-searches", "doc", "Directed Learning Questions Searches", "outside"),
    ("safety", "deck", "General ROV Safety", "safety"),
    ("pvc", "doc", "Recommended PVC for Your Own Design", "kit"),
    ("reuse-kit", "doc", "Reusing the AngelFish ROV Kit", "kit"),
]


def slug(t):
    return re.sub(r"[^A-Za-z0-9]+", "-", t).strip("-")[:60] or "untitled"


def deck_files():
    out = {}
    for md in sorted((A / "decks").glob("[0-9][0-9]-*.md")):
        lines = md.read_text(encoding="utf-8").splitlines()
        title = lines[0][2:].strip()
        src = next((l[8:].strip() for l in lines if l.startswith("Source: ")), "")
        raw = A / "decks" / "raw" / (md.stem + ".html")
        out[title] = (md, src, raw if raw.exists() else None)
    return out


def slides_of(raw_html):
    """The text of each slide, in reading order, with slide numbers and the licence boilerplate left out."""
    slides, seen = [], set()
    for part in raw_html.split("SK_svgData = '")[1:]:
        end = part.find("';")
        m = re.search(r"setPageData\('([^']+)'", part[end:])
        if not m or m.group(1) in seen:
            continue
        seen.add(m.group(1))
        # the page escapes with \xNN and \/ ; non-latin1 characters are real characters already
        svg = part[:end].encode("latin-1", "backslashreplace").decode("unicode_escape")
        texts = []
        for a in re.findall(r'aria-label="([^"]*)"', svg):
            t = re.sub(r"\s+", " ", html.unescape(a)).replace("\\/", "/").strip()
            if t and not re.fullmatch(r"\d{1,3}", t) and not re.fullmatch(r"[\w .()-]+\.(png|jpe?g|gif|svg|webp)", t, flags=re.I):
                texts.append(t)
        # a long label that contains the shorter ones is the whole text box; keep it, drop the parts
        keep = [t for i, t in enumerate(texts) if not any(t != u and t in u for u in texts)]
        seen_t = []
        for t in keep:
            if t not in seen_t:
                seen_t.append(t)
        slides.append(seen_t)
    return slides


BOILER = ("Educational Resources by MATE", "Creative Commons Attribution", "This material is based upon work supported",
          "Marine Advanced Technology Education (MATE) Center was established", "Under this license you may download",
          "www.materovcompetition.org/rov-kits", "www.materovcompetition.org\\/rov-kits")


def is_boiler(t):
    return any(b in t for b in BOILER)


def yq(s):
    return json.dumps(s, ensure_ascii=False)


def main():
    decks = deck_files()
    docs = {}
    for f in sorted((A / "docs").glob("*.txt")):
        lines = f.read_text(encoding="utf-8").splitlines()
        title = lines[0].strip()
        src = next((l[8:].strip() for l in lines if l.startswith("Source: ")), "")
        docs[title] = src
    sect_title = {s[0]: s[1] for s in SECTIONS}
    out_dir = ROOT / "_rovmatedecks"
    out_dir.mkdir(exist_ok=True)
    lib = []
    order = 0
    for iid, kind, title, sect in ITEMS:
        entry = {"id": iid, "kind": kind, "title": title, "section": sect}
        if kind == "deck":
            md, src, raw = decks.get(title, (None, "", None))
            entry["source_url"] = src
            if raw is None:
                entry["status"] = "gone"
                lib.append(entry)
                continue
            order += 1
            slides = slides_of(raw.read_text(encoding="utf-8", errors="replace"))
            entry["slides"] = len(slides)
            entry["page"] = f"/rovmate/decks/{iid}/"
            body = []
            for n, s in enumerate(slides, 1):
                texts = [t for t in s if not is_boiler(t)]
                body.append(f"### Slide {n}\n")
                body += [f"- {t}" for t in texts] or ["- (pictures only)"]
                body.append("")
            front = (f"---\nlayout: lesson\ntitle: {yq(title)}\npathway: rovmatedecks\nlabel: \"AngelFish slides, text outline\"\n"
                     f"order: {order}\nsource: mate-angelfish\nsource_url: {yq(src)}\nlink_label: \"original slides\"\n"
                     f"deck_id: {iid}\nslide_count: {len(slides)}\nsection: {sect}\nstandards_open: true\npermalink: /rovmate/decks/{iid}/\n---\n")
            intro = (f"<p class=\"rov-back\"><a href=\"/rovmate/library/\">&larr; ROV library</a></p>\n\n"
                     f"The slide text of <strong>{title}</strong>, from the <em>{sect_title[sect]}</em> part of SeaMATE's AngelFish General Guide: "
                     f"{len(slides)} slides. Pictures, diagrams and the instructor's narration are in the [original slides on Google]({src}); "
                     "this page is the text, so it can be searched and printed. Slide text is MATE's, shared under CC BY-NC-SA 4.0.\n\n")
            (out_dir / f"{order:02d}-{iid}.md").write_text(front + intro + "\n".join(body) + "\n", encoding="utf-8")
        elif kind == "doc":
            entry["source_url"] = docs.get(title, "")
            entry["status"] = "ok" if entry["source_url"] else "missing"
        lib.append(entry)
    # PDFs: standards, assessments, safety sheet, activity PDF. Source links come from the README saved with them.
    pdf_urls = {}
    readme = A / "README.md"
    if readme.exists():
        for line in readme.read_text(encoding="utf-8").splitlines():
            m = re.match(r"- (.+\.pdf) \((https://[^)]+)\)", line)
            if m:
                pdf_urls[m.group(1)] = m.group(2)
    alias = {"How Switches Work Updated.pdf": "switches-sheet", "MATE_ROV_Safety_Inspection_Sheet_Updated.pdf": "safety-sheet"}
    for f in sorted((A / "standards").glob("*.pdf")):
        n = f.name
        if "Standards_Alignment" in n or "Standards Alignment" in n.replace("_", " "):
            sect, label = "standards", n.replace("Angelfish_ROV_Standards_Alignment", "Standards alignment").replace("Pufferfish_ROV_Standards_Alignment", "Standards alignment").replace(".pdf", "").strip()
        elif "Assessments" in n:
            sect, label = "standards", "Assessments for the AngelFish ROV kit"
        elif "Safety_Inspection" in n:
            sect, label = "safety", "Safety inspection sheet"
        elif "Switches" in n:
            sect, label = "electronics", "How Switches Work (activity sheet)"
        else:
            sect, label = "standards", n.replace(".pdf", "")
        lib.append({"id": alias.get(n) or "pdf-" + slug(n.replace(".pdf", "")).lower(), "kind": "pdf", "title": label, "section": sect, "file": n,
                    "source_url": pdf_urls.get(n, "")})
    # write the data file by hand (plain YAML, no dependency)
    lines = ["# Generated by tools/build_rovmate_library.py from attic/angelfish/. Do not edit by hand.", "sections:"]
    for sid, st, tm in SECTIONS:
        lines += [f"  - id: {sid}", f"    title: {yq(st)}", f"    guide_time: {yq(tm)}"]
    lines.append("items:")
    for e in lib:
        lines.append(f"  - id: {e['id']}")
        for k in ("kind", "title", "section", "slides", "page", "source_url", "status", "file"):
            if k in e:
                v = e[k]
                lines.append(f"    {k}: {v if isinstance(v, int) else yq(v)}")
    (ROOT / "_data" / "rovmate_library.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    decks_n = sum(1 for e in lib if e["kind"] == "deck" and e.get("slides"))
    print(f"{decks_n} deck pages, {sum(e.get('slides', 0) for e in lib)} slides, "
          f"{sum(1 for e in lib if e['kind'] == 'doc')} documents, {sum(1 for e in lib if e['kind'] == 'pdf')} PDFs")


if __name__ == "__main__":
    main()
