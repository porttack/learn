#!/usr/bin/env python3
"""Builds the Project 2.2 worksheet and its answer key as .docx and .html
from ONE content model, so the two never drift. PDF comes from the HTML via
headless Chrome (see make.sh). Needs python-docx.

Block kinds:
  ("strip", term, definition)       grey vocabulary strip
  ("h", text)                       section heading
  ("code", [lines])                 boxed code (Courier New)
  ("row", left, nlines)             left = list of (text, is_code) runs-as-paragraphs,
                                    nlines = ruled lines on the right
  ("table", header, nrows)          measurement table
  ("pagebreak",)
In the key, a row's right side holds the answer instead of lines.
"""
import sys, html, re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SAMPLES = "samples = [31200, 31540, 30980, 31310, 31650, 31090, 31420, 31270]"

STRIPS = [
 ("list", "an ordered collection of values stored under one name"),
 ("element", "one value inside a list"),
 ("index", "an element's position in the list, counting from 0"),
 ("iteration", "one pass through a loop; this loop iterates 8 times"),
]

def P(t, code=False): return (t, code)

def spaced(runs):
    out = []
    for i, (t, c) in enumerate(runs):
        if not c and i + 1 < len(runs) and runs[i+1][1] and not t.endswith(" "): t += " "
        out.append((t, c))
    return out

def worksheet(key):
    b = []
    b += [("strip", t, d) for t, d in STRIPS]
    b += [("h", "A. Wiring check")]
    b += [("row", [P("Three wires go from the potentiometer to the Pico. Write the physical pin number each one reaches (count pins down the left side, then up the right).")], 0)]
    b += [("row", [P("Outer leg 1, to 3V3 (OUT)")], 1, "pin 36")]
    b += [("row", [P("Outer leg 2, to GND")], 1, "pin 38 (any GND pin works: 3, 8, 13, 18, 23, 28, 33, 38)")]
    b += [("row", [P("Wiper (middle leg), to "), P("GP26", True)], 1, "pin 31")]
    b += [("h", "B. Measurement table")]
    b += [("row", [P("Turn the knob to each position. Read the wiper-to-ground voltage with the multimeter, then read what your program prints. Difference = multimeter minus Pico.")], 0)]
    b += [("table", ["Knob position", "Multimeter volts", "Pico volts", "Difference"],
           ["minimum", "1/4 turn", "1/2 turn", "3/4 turn", "maximum"])]
    b += [("pagebreak",)]
    b += [("h", "C. Lists on paper")]
    b += [("row", [P("Do these before you touch the code. Here is a list:")], 0)]
    b += [("code", [SAMPLES])]
    b += [("row", [P("How many elements are in the list?"), P("len(samples)", True)], 1, "8")]
    b += [("row", [P("What is the first element?"), P("samples[0]", True)], 1, "31200")]
    b += [("row", [P("What is the last element?"), P("samples[7]", True)], 1, "31270")]
    b += [("row", [P("The spread:"), P("max(samples) - min(samples)", True)], 1, "31650 - 30980 = 670")]
    b += [("row", [P("The average:"), P("sum(samples) // len(samples)", True)], 1, "250460 // 8 = 31307 (31307.5, and // drops the .5)")]
    b += [("row", [P("Predict what this does, and why:"), P("samples[8]", True)], 2, "IndexError. The list has 8 elements, so the valid indexes are 0 to 7. There is no index 8.")]
    b += [("h", "D. Your own data")]
    b += [("row", [P("Hold the knob still. Add "), P("print(samples)", True), P(" to your program and copy one printed list.")], 2, "(Answers vary: eight different numbers close together.)")]
    b += [("row", [P("Its spread, "), P("max(samples) - min(samples)", True), P(":")], 1, "(Varies. Should equal the biggest number minus the smallest in the list above.)")]
    b += [("h", "E. Reflection")]
    b += [("row", [P("Why does the program average 8 readings instead of using just one? Use the word list in your answer.")], 4,
           "Electrical noise makes every single reading a little different (the spread). The program puts 8 readings in a list and averages the elements, so the result is closer to the true voltage than any one reading. Full credit needs the word list used correctly.")]
    return b

# ---------------- HTML ----------------
CSS = """
@page { size: Letter; margin: 0.6in 0.7in; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 10.5pt; color:#000; margin:0; }
.c, code, .code { font-family: 'Courier New', Courier, monospace; }
.nd { display:flex; justify-content:space-between; font-size:10.5pt; margin-bottom:6pt; }
.nd span { display:inline-block; border-bottom:1px solid #000; }
h1 { font-size:16pt; margin:0 0 6pt; }
.strip { background:#d9d9d9; padding:3pt 7pt; margin:0 0 2pt; }
.strip b { font-family:'Courier New',monospace; }
h2 { font-size:12pt; margin:11pt 0 4pt; border-bottom:1.5px solid #000; }
table.r { width:100%; border-collapse:collapse; table-layout:fixed; }
table.r td { vertical-align:top; padding:4pt 0; }
td.l { width:46%; padding-right:10pt !important; }
td.rt { width:54%; }
.ln { border-bottom:1px solid #000; height:25pt; }
.ans { font-family:'Courier New',monospace; font-weight:bold; padding-top:4pt; }
.codebox { border:1px solid #000; padding:5pt 8pt; margin:2pt 0 4pt; font-family:'Courier New',monospace; font-size:9.5pt; }
table.m { width:100%; border-collapse:collapse; margin-top:4pt; }
table.m th, table.m td { border:1px solid #000; padding:0 6pt; height:30pt; text-align:left; }
table.m th { background:#d9d9d9; height:auto; padding:4pt 6pt; font-size:10pt; }
.pb { page-break-after:always; }
tr, .strip, .codebox { break-inside: avoid; }
"""
def run_html(runs):
    return "".join(f'<span class="c">{html.escape(t)}</span>' if c else html.escape(t) for t, c in runs)

def to_html(blocks, key, title):
    o = [f"<!doctype html><meta charset=utf-8><title>{title}</title><style>{CSS}</style>"]
    o.append('<div class="nd"><div>Name <span style="width:2.6in"></span></div><div>Date <span style="width:1.2in"></span></div></div>')
    o.append(f"<h1>{title}</h1>")
    inrows = False
    for blk in blocks:
        k = blk[0]
        if inrows and k != "row": o.append("</table>"); inrows = False
        if k == "strip": o.append(f'<div class="strip"><b>{blk[1]}</b>: {blk[2]}</div>')
        elif k == "h": o.append(f"<h2>{html.escape(blk[1])}</h2>")
        elif k == "code": o.append('<div class="codebox">' + "<br>".join(html.escape(l) for l in blk[1]) + "</div>")
        elif k == "pagebreak": o.append('<div class="pb"></div>')
        elif k == "table":
            o.append('<table class="m"><tr>' + "".join(f"<th>{h}</th>" for h in blk[1]) + "</tr>")
            for r in blk[2]: o.append(f"<tr><td>{r}</td><td></td><td></td><td></td></tr>")
            o.append("</table>")
        elif k == "row":
            if not inrows: o.append('<table class="r">'); inrows = True
            n = blk[2]
            if key and len(blk) > 3: right = f'<div class="ans">{html.escape(blk[3])}</div>'
            else: right = "".join('<div class="ln"></div>' for _ in range(n))
            o.append(f'<tr><td class="l">{run_html(spaced(blk[1]))}</td><td class="rt">{right}</td></tr>')
    if inrows: o.append("</table>")
    return "\n".join(o)

# ---------------- DOCX ----------------
def shade(cell_or_p, fill, para=False):
    el = cell_or_p._p.get_or_add_pPr() if para else cell_or_p._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), fill); el.append(sh)

def border(el, sides, sz=6):
    pr = el._p.get_or_add_pPr() if hasattr(el, "_p") else el._tc.get_or_add_tcPr()
    tag = "w:pBdr" if hasattr(el, "_p") else "w:tcBorders"
    bd = OxmlElement(tag)
    for s in sides:
        e = OxmlElement(f"w:{s}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:space"), "1"); e.set(qn("w:color"), "000000"); bd.append(e)
    pr.append(bd)

def fmt(par, before=0, after=0):
    par.paragraph_format.space_before = Pt(before); par.paragraph_format.space_after = Pt(after)

def add_runs(par, runs, size=10.5):
    for t, c in runs:
        r = par.add_run(t); r.font.size = Pt(size)
        r.font.name = "Courier New" if c else "Arial"
        r._element.rPr.rFonts.set(qn("w:eastAsia"), r.font.name)
        r._element.rPr.rFonts.set(qn("w:cs"), r.font.name)

def widths(table, ws):
    table.autofit = False
    for row in table.rows:
        for c, w in zip(row.cells, ws): c.width = Inches(w)

def to_docx(blocks, key, title, path):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches(0.7); s.top_margin = s.bottom_margin = Inches(0.6)
    st = d.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(10.5)
    st.paragraph_format.space_after = Pt(0)
    W = 7.1
    p = d.add_paragraph(); fmt(p, 0, 6)
    add_runs(p, [("Name ______________________________________        Date ______________", False)])
    p = d.add_paragraph(); fmt(p, 0, 6); r = p.add_run(title); r.bold = True; r.font.size = Pt(16)
    cur = None
    for blk in blocks:
        k = blk[0]
        if k != "row": cur = None
        if k == "strip":
            p = d.add_paragraph(); fmt(p, 0, 2); shade(p, "D9D9D9", True)
            r = p.add_run(blk[1]); r.bold = True; r.font.name = "Courier New"; r.font.size = Pt(10.5)
            r = p.add_run(": " + blk[2]); r.font.size = Pt(10.5)
        elif k == "h":
            p = d.add_paragraph(); fmt(p, 11, 4); border(p, ["bottom"], 12)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(blk[1]); r.bold = True; r.font.size = Pt(12)
        elif k == "code":
            p = d.add_paragraph(); fmt(p, 2, 4); border(p, ["top", "left", "bottom", "right"])
            add_runs(p, [(blk[1][0], True)], 9.5)
        elif k == "pagebreak":
            d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif k == "table":
            t = d.add_table(rows=1 + len(blk[2]), cols=4); t.style = "Table Grid"
            for i, h in enumerate(blk[1]):
                c = t.rows[0].cells[i]; shade(c, "D9D9D9"); c.paragraphs[0].add_run(h).bold = True
            for ri, rl in enumerate(blk[2], 1):
                t.rows[ri].cells[0].paragraphs[0].add_run(rl)
                t.rows[ri].height = Pt(30)
            widths(t, [W/4]*4)
        elif k == "row":
            if cur is None:
                cur = d.add_table(rows=0, cols=2); widths(cur, [W*0.46, W*0.54])
            row = cur.add_row(); widths(cur, [W*0.46, W*0.54])
            lc, rc = row.cells
            p = lc.paragraphs[0]; fmt(p, 4, 4); add_runs(p, spaced(blk[1]))
            if key and len(blk) > 3:
                p = rc.paragraphs[0]; fmt(p, 4, 4); add_runs(p, [(blk[3], True)], 10)
                for r in p.runs: r.bold = True
            else:
                first = True
                for _ in range(blk[2]):
                    p = rc.paragraphs[0] if first else rc.add_paragraph(); first = False
                    fmt(p, 0, 0); p.paragraph_format.line_spacing = Pt(25); border(p, ["bottom"])
    d.save(path)

if __name__ == "__main__":
    out = sys.argv[1]
    for key, name, title in [(False, "pico-2-2-potentiometer-worksheet", "Project 2.2: The Potentiometer and Lists"),
                             (True, "pico-2-2-potentiometer-worksheet-KEY", "Project 2.2 Answer Key")]:
        blocks = worksheet(key)
        to_docx(blocks, key, title, f"{out}/{name}.docx")
        open(f"{out}/{name}.html", "w").write(to_html(blocks, key, title))
