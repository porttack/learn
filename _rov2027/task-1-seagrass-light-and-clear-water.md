---
title: "Seagrass: Light and Clear Water"
order: 1
task: 1
classes: [scout, ranger]
slides: /rov2027/seagrass-slides/
slides_label: "Slides"
subtitle: "One period: why seagrass needs light, how cloudy water takes it away, and what that means for planting. A Secchi disk lab, a worksheet, and a Ranger extension on counting cover and measuring turbidity."
source: original
extra_links:
  - { label: "Worksheet: Secchi depth, then Ranger page (2 pages)", url: /rov2027/seagrass-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Ranger-only parts are labeled on the page, on the slides (a RANGER badge, and a Scout view button that skips them) and on the worksheets (page 2, with a Print page 1 only button).
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-LS2-1, MS-LS2-5, MS-LS1-6 (Scout); HS-LS2-5, HS-LS2-7, HS-ETS1-3 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 1.1, printed pp. 20 to 21, background p. 10. 2027 RANGER Manual, Task 1.1, printed pp. 26 to 28.
- The lab steps (Secchi disk, silt, LED and photoresistor) are the brief's suggestions. I have not run them. The sensor reading numbers are for students to fill in; there are no sample numbers in the worksheet.
- The two 10 by 10 grids on Ranger page 2 are made up. The key numbers below were counted by the script that drew them.
- The manual bans lasers in 2027 (from my notes on the 2027 changes). I did not re-check the page; check before you rely on it.
- Not checked: what the competition's turbidity levels are called. The manual asks for NTU and a level; ask MATE or read pp. 27 to 28 for the level names.
-->

Seagrass is the first thing in Task 1. The competition wants a team to collect seagrass, plant seedlings and, for Ranger, survey and measure the bed. This lesson is the science behind all of it. Seagrass is a plant, so it needs light, and cloudy water takes the light away.

## The task in the manual

**Both classes.** Collect two seagrasses from a healthy bed, 5 points each. Plant two seedlings in each of two black 30 cm squares, 10 points. The seedlings are painted PVC tees and have to sit completely inside the square for the whole run. (2027 SCOUT Manual, Task 1.1, pp. 20 to 21; 2027 RANGER Manual, Task 1.1, p. 26.)

**Ranger only.** Survey along an 8 m transect rope and show the judge ten numbers (10 points). Tell the judge the net change in green squares between last year's 10 by 10 grid and the grid on the bottom (5). Take off the turbidity cover (5) and report the sample's turbidity in NTU and its level (5). (2027 RANGER Manual, pp. 26 to 28.)

## Learning goals

Students can:

1. Say why seagrass beds matter: nursery for young fish and crabs, shoreline protection, carbon storage.
2. Explain why a plant needs light, and why cloudy water limits how deep it can grow.
3. Measure water clarity with a Secchi disk and describe how it changes as silt is added, with numbers.
4. Connect that to what a gripper must and must not do when it plants a seedling.

**Ranger only:** 5. Count percent cover and net change between two grids. 6. Calibrate a light sensor against known silt levels and read an unknown.

## Materials

- [Slides]({{ '/rov2027/seagrass-slides/' | relative_url }}). Twelve slides, two with a PAUSE HERE bar. Slides marked RANGER can be skipped with the Scout view button. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/seagrass-worksheet/' | relative_url }}). Page 1 for everyone, page 2 Ranger. Print page 1 only for Scout.
- Two jars of water, one clear and one with silt stirred in.
- A clear tub or tank at least 40 cm deep, a few scoops of garden soil or fine sand, a spoon for stirring.
- A Secchi disk per group: a jar lid painted or marked in black and white quarters, a few washers underneath and a string marked every 5 cm.
- **Ranger only:** an ESP32 or other board, an LED, a light sensor (a photoresistor in a voltage divider works), a clear cup, and the same silt.

## The period

**Launch (5 min).** The two jars. Ask which lets a plant grow deeper. Take reasons, not corrections.

**Why it matters (5 min).** Slides 3 to 5. A seagrass bed is a neighborhood and a plant. Turbidity means how cloudy.

**Secchi lab (20 min).** Slides 6 and 7, then the worksheet. Lower the disk until black and white blur together and read the string. Stir in a scoop of silt, let the big pieces settle for three seconds, measure again. Four scoops. Everyone reads from the same side. Then plot.

**Say it (7 min).** Claim, evidence, reasoning, on the worksheet. Push for numbers in the evidence line.

**The ROV (5 min).** Slide 9. Ask for two things a gripper must not do. Do not give them a design. Write the ideas on the board.

**Exit ticket (3 min).** The box at the bottom of page 1.

**Ranger only (about 25 min).** Slides 10 and 11 and worksheet page 2. Ranger can run this after the lab, or as a second session.

## Answer key

**Worksheet, page 1.** The numbers are the students' own. Expect the Secchi depth to fall with every scoop, quickly at first and then more slowly. A good claim: the depth dropped as the water got cloudier. Good evidence quotes two readings. Good reasoning says cloudy water blocks and scatters light, a plant on the bottom gets less of it, and it can only grow where enough light arrives. Question 7: crush, drag or drop the tee, knock the neighbor out of the square, or let go before the tee is inside.

**Worksheet, page 2 (Ranger).**

1. Green squares last year: 34.
2. Green squares now: 52.
3. Net change: +18 (22 squares gained, 4 lost).
4. Percent cover: 34% last year, 52% now.
5. Net change counts gains and losses together, so it says whether the bed grew, which is what restoration is trying to do. A new count alone hides losses.
6. to 9. Student data. The reading should fall as silt rises, because silt scatters and absorbs the light before it reaches the sensor. Calibrating against known cups gives a scale to read an unknown against.

## Ranger only: the turbidity sensor

The task wants the turbidity in NTU and its level. A cheap way to understand the idea is an LED on one side of a clear cup and a light sensor on the other. Silt blocks and scatters light, so the sensor reading falls as the water gets cloudier. Students fill in the calibration table, then read an unknown cup against it. A sketch for an ESP32 running MicroPython, untested, reading the sensor 20 times and averaging:

```python
from machine import ADC, Pin
import time

sensor = ADC(Pin(34))          # light sensor in a voltage divider
sensor.atten(ADC.ATTN_11DB)    # read the full 0 to 3.3 V range

def reading():
    total = 0
    for _ in range(20):
        total += sensor.read()
        time.sleep_ms(10)
    return total // 20

print(reading())
```

Use an ordinary LED. Lasers are not allowed in 2027.

## Going further

- Try a different silt: sand settles quickly, soil stays cloudy. Which does the Secchi disk handle better?
- Turn the water cloudy with the ROV's thrusters in a tub. How long does it take to clear?
- Ranger: write the conversion from sensor reading to silt level as a small function and test it on the cups.

Sources: 2027 SCOUT Manual, MATE ROV Competition, Task 1.1, pp. 10 and 20 to 21. 2027 RANGER Manual, Task 1.1, pp. 26 to 28. Paraphrased.
