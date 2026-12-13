---
title: "You Make the Call: Finding Species in Midwater Video"
order: 4
task: 1
classes: [ranger]
slides: /rov2027/midwater-slides/
slides_label: "Slides"
subtitle: "One period, a Ranger task that Scouts can learn from: build the first-seen and last-seen table from a log, then grade a program's calls against a person's with true and false positives. Two printable pages."
source: original
extra_links:
  - { label: "Worksheet: build the table, then grade the program (2 pages)", url: /rov2027/midwater-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts carry a small Ranger note on the page, the slides and the worksheets (page 2). They are written so Scout students can do them too; the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: HS-ETS1-2, CA CS 9-12 data and modeling (codes not looked up). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- This is a Ranger task. The 2027 SCOUT Manual's Task 1 has no midwater task; I read its task list. The table and the checking idea are data skills Scout students can learn too, which is why the lesson is not walled off. Source: 2027 RANGER Manual, Task 1.2, printed pp. 29 to 30 (task items from the data in ranger2027-src).
- The log, the species and the 12 clips are made up. Species A and B are invented. I do not have MATE's video; their practice videos are on the Ranger class page (materovcompetition.org/ranger), so link there, do not copy.
- I did not check how the manual wants a species that leaves and returns to be tabled. The sheet treats first and last seen overall. Check p. 30.
- The manual has a note about AI. I did not re-read it for this lesson. Check it before anyone uses a trained model in the species program. The district filter blocks AI tools on student devices; do not plan a workaround. Rule-based programs are fine to start with and are easier to explain in the 5 point write-up.
-->

The midwater task is the one place in Task 1 where the program matters more than the vehicle. Ranger teams mark every species of interest in a 45 second video and make a table of the first and last time each is seen. A program that does it autonomously scores 20 points, a person doing it by hand 10, and a written explanation of the program is worth 5. This lesson is about how you would know if your program is any good.

## The task in the manual

The team gets a video, marks every species of interest, and makes an annotated table with the first and last time each is seen. Autonomous program 20 points, manual spreadsheet 10. The program explanation is submitted before the event and a printed copy goes to the station, 5 points. ([2027 RANGER Manual, Task 1.2, pp. 29 to 30](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=30).)

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a pencil and a calculator. Allow about 30 minutes for both pages.

## Learning goals

Students can:

1. Build a first-seen and last-seen table from a log of sightings.
2. Write a rule a camera could follow to tell two species apart.
3. Classify a program's calls as true positive, false positive, false negative or true negative against a person's calls.
4. Compute precision and recall, and say which mistake matters more for this task.
5. Say what belongs in the written explanation of a program.

## Materials

- [Slides]({{ '/rov2027/midwater-slides/' | relative_url }}). Twelve slides, two with a PAUSE HERE bar. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/midwater-worksheet/' | relative_url }}). Two pages.
- A calculator.
- MATE's midwater practice videos on the [Ranger class page](https://materovcompetition.org/ranger) (link, do not copy). Use one to let the class try the human version for a few minutes if there is time.

## The period

**Launch (5 min).** How would you count animals in a video of open water? Let them invent the table.

**The task (5 min).** Slides 3 and 4.

**Table from a log (15 min).** Slide 5 and worksheet page 1.

**Rules and classifiers (10 min).** Slide 6. A program decides with rules.

**Grading a program (15 min).** Slides 7 and 8 and page 2.

**Which mistake costs more (5 min).** Slide 9.

**The write-up, points and exit ticket (7 min).** Slides 10 to 12. Slide 11 shows where Task 1.2's points are.

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Page 1**

| Species | First seen | Last seen |
|---|---|---|
| A | 4 s | 33 s |
| B | 12 s | 42 s |

1. Open. One row for the species, showing the first and the last time, is what the sheet assumes. Note the gap in the notes. Check p. 30 of the manual for how a judge wants it.
2. Seconds seen: A is 10, B is 9.
3. The frame number or time of the first frame where it was seen, and the most recent frame where it was seen.
4. Open. Examples: B is smaller, A is brighter, B moves faster across the frame.

**Page 2**

Clips by number, person then program: TP for clips 1, 2, 6, 9 and 11. FP for clips 5 and 10. FN for clip 4. TN for clips 3, 7, 8 and 12.

1. TP 5, FP 2, FN 1, TN 4.
2. Precision = 5 / 7, about 0.71.
3. Recall = 5 / 6, about 0.83.
4. Open. For a table that must list every species, a false negative leaves a row out, so recall is the one to raise first. A false positive adds a wrong row, so a judge who checks the table will care about that too.
5. What goes in (the video), the rule that decides, how it was tested, and what it gets wrong.

</details>

## Going further

- Try a different rule on the same 12 clips. Does it raise recall and lower precision? That tradeoff is the whole story.
- Run the same check on a short clip of MATE's practice video by hand, then with a threshold program written in Python. Do it on the team's own computer.
- Write the 5 point explanation for the program as a one page document and have a partner try to follow it.

Sources: [2027 RANGER Manual, MATE ROV Competition, Task 1.2, pp. 29 to 30](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=30). Paraphrased.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
