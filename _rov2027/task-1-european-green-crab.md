---
title: "European Green Crab: Food Webs and Traps"
order: 2
task: 1
classes: [scout, ranger]
slides: /rov2027/crab-slides/
slides_label: "Slides"
subtitle: "One period: how an invader changes an eelgrass bed, what trapping does about it, and how to swap a trap with an ROV. A food web sheet, and a Ranger toy model of growth and trapping."
source: original
extra_links:
  - { label: "Worksheet: food web, then Ranger model (2 pages)", url: /rov2027/crab-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Ranger-only parts are labeled on the page, on the slides (a RANGER badge, and a Scout view button that skips them) and on the worksheets (page 2, with a Print page 1 only button).
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-LS2-2, MS-LS2-4 (Scout); HS-LS2-2, HS-LS2-7 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 1.1 (Into the Net), printed pp. 21 to 22, background p. 11. 2027 RANGER Manual, Task 1.1, p. 28.
- The food web is simplified on purpose. I did not check it against a source for a Puget Sound bed; the arrows are the ones the manual's background supports (crabs eat native invertebrates and damage eelgrass) plus ordinary ecology (clams filter plankton, small fish shelter in eelgrass). Check them with a biologist if a judge might ask.
- The model in the Ranger section uses made-up numbers (r = 0.5, 100 crabs). It is not about real crabs.
-->

The invasive European green crab is why Task 1 has a crab trap in it. It eats young shellfish and damages eelgrass, so it links straight back to the seagrass lesson.

## The task in the manual

**Both classes.** Deploy a new crab trap upright and completely inside a 40 cm yellow square, 5 points, and return the old trap to the pool deck, 5 points. The traps are identical (half inch PVC, green mesh, a U-bolt on top as the carrying point) and each weighs under 10 N in water. (2027 SCOUT Manual, Task 1.1, pp. 21 to 22; 2027 RANGER Manual, Task 1.1, p. 28.)

## Learning goals

Students can:

1. Follow arrows in a food web to predict what happens when one species is added.
2. Describe what the green crab does to young shellfish, eelgrass and the animals that depend on eelgrass.
3. Say why trapping is the main tool and why it has to be sustained.
4. Name something that could go wrong in a trap swap and one thing the ROV can do about it.

**Ranger only:** 5. Run a simple growth-and-removal model and find the trapping rate that holds the population steady. 6. Say what the model leaves out.

## Materials

- [Slides]({{ '/rov2027/crab-slides/' | relative_url }}). Thirteen slides, with the Ranger slides marked and skipped by the Scout view button. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/crab-worksheet/' | relative_url }}). Page 1 for everyone, page 2 Ranger.
- Pencils. A calculator or spreadsheet for Ranger. Python for the last part of page 2.

## The period

**Launch (5 min).** A new animal arrives and nothing eats it. What happens?

**The crab (5 min).** Slides 3 and 4. Paraphrase the manual: its digging and feeding disturb the bottom and damage or uproot eelgrass, and its eating of native invertebrates can change the food web.

**Food web (15 min).** Worksheet page 1, parts 1 to 6. The arrow points the way the food goes. The common slip is the opposite direction.

**The response (5 min).** Slide 6. More than 50 partners, traps on the coast and in the Salish Sea, and more than 2 million crabs removed as of June 30, 2026 (2027 SCOUT Manual, p. 11).

**The trap swap (10 min).** Slides 7 and 8, then question 7 on the sheet. Do not design it for them.

**Exit ticket (3 min).**

**Ranger only (about 30 min).** Slides 9 to 12 and page 2.

## Answer key

**Worksheet, page 1**

1. Arrows: plankton to clams; eelgrass to small fish (dashed, shelter); young clams to green crab; eelgrass to green crab (wavy, damaged by).
2. Triple the crabs: young clams go down (more eaten). Eelgrass goes down (more digging). Small fish go down because they lose the eelgrass they hide in.
3. The small fish take two steps: crab to eelgrass, then eelgrass to fish.
4. Open. Reasonable risks: the trap swings and tips over, it gets knocked out of the square, the mesh snags. Reasonable ROV answers: a hook or gripper that matches the U-bolt, approaching from above, a slow approach.

**Worksheet, page 2 (Ranger)**

| Cycle | f = 0 | f = 0.2 | f = 0.4 |
|---|---|---|---|
| 0 | 100 | 100 | 100 |
| 1 | 150 | 120 | 90 |
| 2 | 225 | 144 | 81 |
| 3 | 338 | 173 | 73 |
| 4 | 506 | 207 | 66 |
| 5 | 759 | 249 | 59 |

1. f = 0 and f = 0.2 keep growing. f = 0.4 shrinks.
2. (1 + 0.5)(1 - f) = 1, so 1 - f = 2/3 and f = 1/3, about 0.33.
3. 100 &times; 1.5 &times; (2/3) = 100. It holds steady.
4. With f = 0.1 the factor is 1.35 per cycle, and the population first passes 1000 on cycle 8.
5. Open. Examples: crabs arrive from outside the trapped area (trapping looks better than reality or worse, depending on the source); traps catch some places more than others (worse); growth is not the same every cycle (either way).

## Ranger only: the toy model

The rule is next = now &times; (1 + r) &times; (1 - f). It is made up on purpose, so students can see the shape of the answer: growth is multiplied, so a trapping rate has to beat the growth rate, not just reduce the count. The tipping point is f = r / (1 + r). This is also a lesson in what a model can and cannot say. It says a fraction removed each cycle has a threshold. It does not say what real trapping effort that is.

## Going further

- Put the model in a spreadsheet and chart three trapping rates with a slider for f.
- Change the model so that trapping removes a fixed number of crabs, not a fraction. What changes?
- Ranger: add a column for crabs arriving from outside each cycle. How does that move the threshold?

Sources: 2027 SCOUT Manual, MATE ROV Competition, Task 1.1, pp. 11 and 21 to 22. 2027 RANGER Manual, Task 1.1, p. 28. Paraphrased.
