#!/usr/bin/env python3 -I
"""After `vite build`: make sure the published bundle holds no manual text, makes no outside requests, and no file name starts with _ (Jekyll would drop it).
Checks every file in ../ranger2027 for: 12 word runs copied from the extracted manuals, http(s) URLs other than the allowed links, and eval/fetch.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "ranger2027"
EXT = ROOT / "data" / "extracted"
N = 12
def words(s): return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower())
grams = set()
for f in EXT.glob("*.pages.json"):
    for p in json.loads(f.read_text()):
        w = words(p["text"])
        for i in range(len(w) - N + 1): grams.add(" ".join(w[i:i + N]))
# the only outside addresses allowed are the official PDFs listed in config/pdfs.json (they are links, never requested by the page)
PDFS = [v for v in json.loads((ROOT / "config" / "pdfs.json").read_text()).values() if isinstance(v, str) and v.startswith("https://")]
errors = []
files = [p for p in OUT.rglob("*") if p.is_file()]
if not files: errors.append(f"no build output in {OUT}")
for p in files:
    if any(part.startswith("_") for part in p.relative_to(OUT).parts): errors.append(f"Jekyll would drop {p.relative_to(OUT)} (name starts with _)")
    if p.suffix not in {".js", ".css", ".html", ".json", ".svg"}: continue
    t = p.read_text(errors="ignore")
    # test every string literal on its own (as check_content.py does), so a table's separate cells are not read as one passage
    pieces = re.findall(r'"((?:[^"\\]|\\.)*)"', t) if p.suffix in {".js", ".json"} else [t]
    found = False
    for piece in pieces:
        w = words(piece)
        for i in range(len(w) - N + 1):
            if " ".join(w[i:i + N]) in grams:
                errors.append(f"{p.name}: {N} word run copied from a manual: {' '.join(w[i:i+N])!r}"); found = True; break
        if found: break
    if p.suffix == ".js":
        for m in re.finditer(r"https?://[^\s\"'`)<>\\]+", t):
            u = m.group(0)
            if not any(u.startswith(a) for a in (*PDFS, "https://github.com/porttack/learn/issues/new", "https://creativecommons.org/licenses/by-nc-nd/4.0", "https://materovcompetition.org", "http://www.w3.org", "https://reactrouter.com", "https://react.dev", "https://reactjs.org", "https://github.com/facebook/react")):
                errors.append(f"{p.name}: unexpected URL {u[:80]}")
        NET = r"\beval\(|new Function\(|(?<![.\w])fetch\(|XMLHttpRequest|sendBeacon|WebSocket"  # a bare fetch( is the browser API; .fetch( is MiniSearch's tree
        def real_hits(text):
            out = set()
            for m in re.finditer(NET, text):
                # `fetch(a,b){...}` is a method declaration (MiniSearch's tree), not a call to the browser API
                if m.group(0) == "fetch(" and re.match(r"fetch\([^()]*\)\s*\{", text[m.start():m.start() + 80]): continue
                out.add(m.group(0))
            return out
        hits = real_hits(t)
        if hits:
            errors.append(f"{p.name}: network or eval API present in bundle: {sorted(hits)} (check it is not reachable)")
print(f"checked {len(files)} files in {OUT.name}/")
for e in errors: print("ERROR", e)
sys.exit(1 if errors else 0)
