# Shared helpers, exec'd by the content source scripts (python -I cannot import from the script folder).
import json
from pathlib import Path
HERE = Path(__file__).parent
M, M26, F, B = "m2027", "m2026", "f2027", "b2027"
def c(page, section, rule=None, doc=M, find=None):
    d = {"doc": doc, "printed_page": page, "section": section}
    if rule: d["rule"] = rule
    if find: d["find"] = find
    return d
def write(name, items):
    ids = [e["id"] for e in items]; assert len(ids) == len(set(ids)), "duplicate ids"
    (HERE / name).write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n")
    print(name, len(items), "items")
