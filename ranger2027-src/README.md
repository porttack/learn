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

## Plan B and Plan the work

- `#/plans/b`: Plan B, the teacher's plan (13 designs, B1 to B13), presented the way the teacher sees the work, with the manual's evidence behind each design (cited), points by design, a points-priority list, steps by design, props, and a "what this plan leaves out" list. It is for thinking and presenting, not for comparing. (An earlier Plan A and a comparison page were removed on request; they are in git history, commits 27ff553 and 4875236.)
- `#/plan`: a planner, not a plan. Students enter their own team size, weekly hours, a person and an hour estimate per item, and see the arithmetic. No default numbers, no verdict wording, nothing stored (the plan lives in the page address).
- **Data:** the scored items live once in `data/content/tasks.json`. `data/content/plans/plan-b.json` (from `plans_src.py`) only references item ids, and holds the designs, the evidence lines and the gaps. Props, deliverables with due dates, the event people count and open questions are in `breakdown_src.py`. The checker fails on an unknown item or design, an item assigned twice, an evidence line or gap without a citation, or a dependency loop.
- The grouping of steps into designs is a judgment, not a rule of the manual. `REVIEW.md` lists what was given and what was inferred.

## Autonomy section

`#/autonomy` (overview) and `#/autonomy/species`, `docking`, `surfacing`, `float`, from `data/content/autonomy_src.py`. It gathers everywhere the manual scores or defines autonomy (cited and checked), what changed since 2026, and a few clearly marked judgment candidates. The numbers on the overview (3 tasks, 60 points, 30 premium, 70 float) are computed from `tasks.json` and tested in `tools/search_test.mjs`. Anything that is the author's reading, and not the manual's words, is marked "judgment" on the page and listed in `REVIEW.md`.

## Slide decks

Four decks at `#/slides/tasks`, `#/slides/subsystems`, `#/slides/changes` and `#/slides/planb` (Plan B, for presenting). They are built from the reviewed content by `data/content/decks_src.py` (edit that file, run it, then run the checker). Every slide and every detail slide must cite a page, and the checker fails if one does not.

- Keys: left and right move between slides, down and up open and close the detail slides, N shows speaker notes (hidden by default), A switches 16:9 and 4:3, F is full screen, O is the printable outline.
- Deep links: `#/slides/tasks?slide=3&extra=2` opens slide 3, detail slide 2. Add `&outline=1` for the outline.
- A pair-projects deck for the 8-project structure is not built; the user is presenting Plan B instead.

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
