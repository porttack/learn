---
title: "Cloudy Water Lab: How Much Cloudy Water Hides a Pattern?"
order: 2
task: 1
classes: [scout, ranger]
slides: /rov2027/seagrass-lab-slides/
slides_label: "Slides"
subtitle: "One period of hands-on work with a glass and some milk: how does the amount of cloud change how far light gets through? A Secchi-disk idea, a worksheet, and an extension with a Pico and a light sensor."
source: original
extra_links:
  - { label: "Worksheet: the disappearing pattern, then a sensor (2 pages)", url: /rov2027/seagrass-lab-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts carry a small Ranger note on the page, the slides and the worksheets (page 2). They are written so Scout students can do them too; the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-LS2-1, MS-LS1-6 (Scout); HS-LS2-5 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, background p. 10 (water-quality monitoring and turbid water); 2027 RANGER Manual, Task 1.1, pp. 27 to 28 (the turbidity task and its milk and salt sample).
- I have NOT run this lab. The brief suggested a Secchi disk in a tub with silt. A Secchi disk is a real instrument, but in a shallow tub you see the disk all the way to the bottom, so I changed it to the transparency-tube method: pour a cloudy mixture over a printed black and white target until it disappears and measure the height. The milk amounts (1/4, 1/2, 1 teaspoon per cup) are a guess. Try it once and adjust the amounts on the worksheet and slide 4.
- The Pico snippet is untested. It uses ADC(26) and read_u16(), which I believe are right for MicroPython on a Pico, and the wiring is a standard photoresistor divider. Check on a real board.
-->

This is the hands-on companion to [Seagrass: Light and Clear Water]({{ '/rov2027/task-1-seagrass-light-and-clear-water/' | relative_url }}). The main lesson needs no materials; this one needs a glass and some milk. Oceanographers measure how clear water is by lowering a black and white disk until it vanishes. Here you turn that around: fix the thickness of water and change how cloudy it is.

<small>R marks a little extra for Ranger. Scouts can try it too.</small>

## Key words

- **Turbidity:** how cloudy water is. Tiny bits of silt or algae (here, milk) hang in it and scatter and block light, so less light gets through.
- **Secchi disk:** a black and white disk lowered on a rope until the pattern vanishes. The depth where it vanishes is the **Secchi depth**.
- **NTU:** Nephelometric Turbidity Units, the unit turbidity is reported in.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a clear straight-sided glass, a measuring cup, milk, a teaspoon, a ruler and a printer (print the worksheet at 100 percent so the target is the right size). Allow about 30 minutes for page 1. Page 2 needs a Pico and a light sensor.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Learning goals

Students can:

1. Measure how much cloudy water it takes to hide a pattern, and describe how that changes with the amount of milk, with numbers.
2. Explain why cloudy water limits the light that reaches a plant on the bottom.
3. Calibrate a light sensor against cups they know and read an unknown.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Materials

- [Slides]({{ '/rov2027/seagrass-lab-slides/' | relative_url }}). Nine slides, two with a PAUSE HERE bar. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/seagrass-lab-worksheet/' | relative_url }}). Page 1 is the lab. Page 2 is the sensor.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>
- Per group or student: a clear straight-sided glass or jar (taller is better), a measuring cup, milk, a teaspoon, a ruler, and the printed target on worksheet page 1 (print at 100 percent).
- For the real instrument, if you have a deep tank or a pool: a Secchi disk, which is a jar lid painted in black and white quarters, a washer or two underneath and a string marked every 5 cm.
- For the sensor part: a Raspberry Pi Pico, an LED and a 330 ohm resistor, a photoresistor and a 10 kilohm resistor, a clear cup.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## The lab

1. Set the glass on the target and look straight down.
2. Stir 1/4 teaspoon of milk into a cup of water. Pour it into the glass slowly. Stop when the pattern disappears. Measure the height of the water.
3. Repeat with 1/2 and then 1 teaspoon. If the pattern vanishes almost at once, use half as much milk; if the glass fills and the pattern is still there, use twice as much.
4. Fill in milk times height on the last row. Plot the three points. Then claim, evidence, reasoning.

Why this way? In a classroom tub you can see a Secchi disk all the way to the bottom of clear water, so a real Secchi depth does not fit. Fixing the layer of water and changing the milk is the same physics: the thicker the layer and the cloudier the water, the less light gets through.

## The period (45 min)

**Launch (5 min).** Slides 1 and 2. The disk on a rope, and the glass version.

**Setup and lab (25 min).** Slides 3 and 4 and worksheet page 1.

**What to expect and say it (10 min).** Slides 5 and 6.

**Going further (about 20 min).** Slide 7 and worksheet page 2.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

**Points (2 min).** Slide 8. The Ranger turbidity items; Scout has none.

**Exit ticket (3 min).** Slide 9.

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Worksheet, page 1.** The numbers are the students' own, and I have not run this lab, so these are the expected pattern and not measured values. The more milk in the cup, the less water it takes to hide the pattern, so the height falls as the milk goes up. Doubling the milk should roughly halve the height, which makes milk times height come out about the same on each row (expect scatter of a third or so). That is light being absorbed and scattered as it passes through cloudy water. A good claim: the height dropped as the water got cloudier. Good evidence quotes two readings. Good reasoning says cloudy water blocks and scatters light, a plant on the bottom gets less of it, and it can only grow where enough light arrives.

**Worksheet, page 2.** Student data. The reading should fall as milk rises, because milk scatters and absorbs the light before it reaches the sensor. Calibrating against known cups gives a scale to read an unknown against. For the NTU question: with a cup of known NTU, add it as a calibration point and draw a line, or a table, from reading to NTU.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

</details>

## Going further

- Use a real Secchi disk in a pool, a pond or a deep tank. How deep can you see on a clear day? In the sea the Secchi depth is measured in meters.
- Try a different cloudiness: fine soil, or a pinch of flour. Does milk times height still come out about the same?
- Turn the water cloudy with the ROV's thrusters in a tub. How long does it take to clear?

## A light sensor on a Pico

The turbidity task asks for NTU and a level. At the competition the sample is water mixed with salt and milk ([2027 RANGER Manual, p. 27](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=28)). A cheap way to understand the idea is an LED on one side of a clear cup and a light sensor on the other. Milk blocks and scatters light, so the sensor reading falls as the water gets cloudier.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup> Wire the LED with its resistor from GP15 to ground, and a photoresistor from 3V3 to GP26 with a 10 kilohm resistor from GP26 to ground. This sketch is untested; it averages 20 readings:

```python
from machine import ADC, Pin
import time

led = Pin(15, Pin.OUT)     # LED with a 330 ohm resistor to ground
sensor = ADC(26)           # GP26: photoresistor and 10k resistor divider
led.value(1)

def reading():
    total = 0
    for _ in range(20):
        total += sensor.read_u16()
        time.sleep_ms(10)
    return total // 20

print(reading())
```

Use an ordinary LED. Lasers are not allowed in 2027.

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 1.1, p. 10](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=11). [2027 RANGER Manual, Task 1.1, pp. 27 to 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=28). Paraphrased.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
