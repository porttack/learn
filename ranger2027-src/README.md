# RANGER 2027 Manual Navigator

A static study aid for the MATE ROV Competition 2027 RANGER class. Students are not allowed to use AI, so **all AI work happens at build time** and the published site has no models, no API calls and no tracking. Search runs in the browser (MiniSearch).

Served at `/ranger2027/` by learn's normal Jekyll deployment. `ranger2027-src/` is excluded from the Jekyll build; `ranger2027/` is the committed build output (plain static files, do not edit by hand).

## The one rule

The manuals are CC BY-NC-ND 4.0, so **no manual text is published**. Everything shown is our own paraphrase with a citation. `data/extracted/` holds the manuals' text for checking only. It is gitignored and never bundled.

## Layout

```
sources.json            which PDFs in ../attic to read
config/pdfs.json        official MATE PDF URLs (TODO until you paste them; citations link to <url>#page=N)
extract/extract.py      Step 1: pages, sections, rules, callouts -> data/extracted/ (gitignored)
data/content/           the reviewed content. Edit the *_src.py / qa*.py files, not the generated .json
tools/check_content.py  checks every citation against the extracted pages, and for copied text
tools/build_data.mjs    content -> src/data/data.json (drops checker-only fields and teacher-only notes)
tools/check_bundle.py   after the build: no manual text, no outside URLs, no network calls, no files starting with _
tools/search_test.mjs   search quality test on real student questions
src/                    React app (Vite, HashRouter)
```

## Everyday commands (from this folder)

```
python3 -I extract/extract.py                       # only if the PDFs change
python3 -I data/content/qa.py                       # regenerate qa.json after editing qa.py or qa_b*.py
python3 -I tools/check_content.py                   # must say no ERROR lines
node tools/search_test.mjs                          # search checks
npm run dev                                         # http://localhost:4013/ranger2027/ (never use port 4000)
npm run build                                       # builds into ../ranger2027 and runs the bundle check
```

Then commit `ranger2027/` and the source. Pushing publishes it.

## Plan the work

`#/plan`, from `data/content/breakdown_src.py` (the file keeps its old name). A planner, not a plan: students enter their own team size, weekly hours, a person and an hour estimate per item, and see the arithmetic. It has no default numbers and never says what to conclude, because the teacher wants the team to find out for themselves how much work there is. The 12 designs, the 14 deliverables with due dates, and the steps and props behind them are all cited like everything else. Nothing is stored; the plan lives in the page address. `REVIEW.md` says what was verified and what is judgment.

## Slide decks

Three decks at `#/slides/tasks`, `#/slides/subsystems` and `#/slides/changes`. They are built from the reviewed content by `data/content/decks_src.py` (edit that file, run it, then run the checker). Every slide and every detail slide must cite a page, and the checker fails if one does not.

- Keys: left and right move between slides, down and up open and close the detail slides, N shows speaker notes (hidden by default), A switches 16:9 and 4:3, F is full screen, O is the printable outline.
- Deep links: `#/slides/tasks?slide=3&extra=2` opens slide 3, detail slide 2. Add `&outline=1` for the outline.
- The pair-projects deck is not built yet. It waits for the review of `PROJECTS-REVIEW.md`.

## Add or fix a Q&A

Open `data/content/qa_b*.py` (or `qa.py`) and add or edit a `q(...)` call:

```python
q(["wiring-sid","safety"], "rov", "Question in the words a student would use?",
  "Short answer in your own words. Do not copy the manual.",
  [c(76, "3.3.3 Current", "ELEC-009R", find="no other components between")])
```

- Tags: frame, wiring-sid, connectors-tether, imaging, rov-sensors, float-em, float-sensors, room-inventory, documentation, safety, scoring.
- Vehicle: `"rov"`, `"float"` or `"team"`.
- Every citation is the document, the **printed** page, the section, and the rule ID if there is one. `find=` is a phrase of up to 8 words that must appear on that page. The checker verifies it and it is not published.
- Do not say "new for 2027" unless the 2026 manual really lacks it. MATE labels carried-over text "Note for 2027". Check `data/content/changes_src.py`.

## Review notes (generated, for the teacher)

```
python3 -I tools/make_review.py            # REVIEW.md: low-confidence items, possible manual errors, a fixed random sample to spot-check
python3 -I tools/make_projects_review.py   # PROJECTS-REVIEW.md: the pair-projects doc checked against the manual, and the gaps
```

Rerun both after changing content. They read `data/extracted/`, so run them on the machine that has the PDFs in `attic/`.

## Before publishing

1. Paste the real MATE PDF URLs into `config/pdfs.json`.
2. `python3 -I tools/check_content.py` and `node tools/search_test.mjs` pass.
3. `npm run build` passes.
4. Regenerate `REVIEW.md` and `PROJECTS-REVIEW.md`.
