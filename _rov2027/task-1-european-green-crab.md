---
title: "European Green Crab: Food Webs and Traps"
order: 3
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
- Going-further parts carry a small Ranger note on the page, the slides and the worksheets (page 2). They are written so Scout students can do them too; the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-LS2-2, MS-LS2-4 (Scout); HS-LS2-2, HS-LS2-7 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 1.1 (Into the Net), printed pp. 21 to 22, background p. 11. 2027 RANGER Manual, Task 1.1, p. 28.
- The food web is simplified on purpose. I did not check it against a source for a Puget Sound bed; the arrows are the ones the manual's background supports (crabs eat native invertebrates and damage eelgrass) plus ordinary ecology (clams filter plankton, small fish shelter in eelgrass). Check them with a biologist if a judge might ask.
- The model in the Ranger section uses made-up numbers (r = 0.5, 100 crabs). It is not about real crabs.
-->

The invasive European green crab is why Task 1 has a crab trap in it. It eats young shellfish and damages eelgrass, so it links straight back to the seagrass lesson.

<figure>
  <img src="{{ '/assets/img/rov2027/green-crab.jpg' | relative_url }}" alt="A green crab seen from above on wet sand" style="max-width: 100%; height: auto;">
  <figcaption>A European green crab (<em>Carcinus maenas</em>). Photo: Ian Manning, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Carcinus_maenas_117608202.jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-crab-trap.svg' | relative_url }}" alt="A crab trap: a pipe frame covered in green mesh with a U-bolt on top" style="max-width: 100%; height: auto;">
  <figcaption>The crab trap. Our drawing from the manual's description; the manual's size is not in this section, so none is claimed.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/layout-task-1-1.svg' | relative_url }}" alt="Top-down sketch of the pool deck and the squares on the bottom, with the yellow square holding the old crab trap" style="max-width: 100%; height: auto;">
  <figcaption>The area, as a top-down sketch. The squares are to scale with each other; where they sit in the pool is not.</figcaption>
</figure>

## The task in the manual

**Both classes.** Deploy a new crab trap upright and completely inside a 40 cm yellow square, 5 points, and return the old trap to the pool deck, 5 points. The traps are identical (half inch PVC, green mesh, a U-bolt on top as the carrying point) and each weighs under 10 N in water. ([2027 SCOUT Manual, Task 1.1, pp. 21 to 22](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=22); [2027 RANGER Manual, Task 1.1, p. 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=29).)

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a pencil and the worksheet. Allow about 25 minutes for page 1. Page 2 goes further: it needs a calculator or Python, and about 25 more minutes.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Learning goals

Students can:

1. Follow arrows in a food web to predict what happens when one species is added.
2. Describe what the green crab does to young shellfish, eelgrass and the animals that depend on eelgrass.
3. Say why trapping is the main tool and why it has to be sustained.
4. Name something that could go wrong in a trap swap and one thing the ROV can do about it.

5. Run a simple growth-and-removal model and find the trapping rate that holds the population steady.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>
6. Say what the model leaves out.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Materials

- [Slides]({{ '/rov2027/crab-slides/' | relative_url }}). Sixteen slides. Slides with a small Ranger note go a little further. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/crab-worksheet/' | relative_url }}). Page 1 is the core. Page 2 goes further<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>.
- Pencils. A calculator or spreadsheet for Ranger. Python for the last part of page 2.

## The period

**Launch (5 min).** Slides 1 and 2. A new animal arrives and nothing eats it. What happens?

**The crab (5 min).** Slide 3. Paraphrase the manual: its digging and feeding disturb the bottom and damage or uproot eelgrass, and its eating of native invertebrates can change the food web.

**Food web (15 min).** Slides 4 and 5 and worksheet page 1, parts 1 to 6. The arrow points the way the food goes. The common slip is the opposite direction.

**The response (5 min).** Slide 6. More than 50 partners, traps on the coast and in the Salish Sea, and more than 2 million crabs removed as of June 30, 2026 ([2027 SCOUT Manual, p. 11](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=12)).

**The trap swap (10 min).** Slides 7 to 10, then question 7 on the sheet. The mission, the trap, the area, and a design talk. Do not design it for them.

**Going further (about 30 min).** Slides 11 to 14 and page 2. Scouts with some arithmetic can do it too.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

**Points (2 min).** Slide 15. Where Into the Net's points are.

**Exit ticket (3 min).** Slide 16.

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Worksheet, page 1**

1. Arrows: plankton to clams; eelgrass to small fish (dashed, shelter); young clams to green crab; eelgrass to green crab (wavy, damaged by).
2. Triple the crabs: young clams go down (more eaten). Eelgrass goes down (more digging). Small fish go down because they lose the eelgrass they hide in.
3. The small fish take two steps: crab to eelgrass, then eelgrass to fish.
4. Open. Reasonable risks: the trap swings and tips over, it gets knocked out of the square, the mesh snags. Reasonable ROV answers: a hook or gripper that matches the U-bolt, approaching from above, a slow approach.

**Worksheet, page 2**<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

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

</details>

## Going further: the toy model

The rule is next = now &times; (1 + r) &times; (1 - f). It is made up on purpose, so students can see the shape of the answer: growth is multiplied, so a trapping rate has to beat the growth rate, not just reduce the count. The tipping point is f = r / (1 + r). This is also a lesson in what a model can and cannot say. It says a fraction removed each cycle has a threshold. It does not say what real trapping effort that is.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Going further

- Put the model in a spreadsheet and chart three trapping rates with a slider for f.
- Change the model so that trapping removes a fixed number of crabs, not a fraction. What changes?
- Ranger: add a column for crabs arriving from outside each cycle. How does that move the threshold?

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 1.1, pp. 11 and 21 to 22](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=12). [2027 RANGER Manual, Task 1.1, p. 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=29). Paraphrased. Crab photo: Ian Manning, CC BY 4.0, via Wikimedia Commons.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
