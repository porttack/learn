---
title: "Reading the Water Column: Temperature, Light and a Float"
order: 1
task: 3
classes: [scout, ranger]
slides: /rov2027/water-column-slides/
slides_label: "Slides"
subtitle: "One period: why a float changes volume, what a thermocline is, and how to read temperature and light against depth. A Cartesian diver, a layered tank and a graph, with a Ranger extension on light and holding depth."
source: original
extra_links:
  - { label: "Worksheet: temperature, then Ranger light page (2 pages)", url: /rov2027/water-column-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Ranger-only parts are labeled on the page, on the slides (a RANGER badge, and a Scout view button that skips them) and on the worksheets (page 2, with a Print page 1 only button).
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-ESS2-6, MS-ETS1-1, MS-ETS1-2 (Scout); HS-ESS2-4, HS-ESS3-5, HS-ETS1-2 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 3, printed pp. 26 and 29. 2027 RANGER Manual, Task 3, pp. 47 to 53. The Floats preview mission document for Ranger was also read.
- The practice data (nine temperatures from 24.0 down to 17.2 C, and nine light readings from 1000 down to 247) are made up. The light numbers come from 1000 times e to the minus 0.35 times depth, rounded.
- I did not check whether the manual says which way the depth axis points. The worksheet draws depth increasing downward, with 0 at the top. The manual says depth up the side. Check pp. 26 and 53.
- Scout float scoring: I read 15 points per profile for an autonomous float and 10 for a manual one (p. 29) and 10 points for nine temperatures. Check the full Task 3 summary on p. 26 before you tell students the numbers.
- This overlaps /rov/why-we-float/. That lesson is the ocean problem and the words. This one is the data. They can run in either order.
-->

The profiling float in Task 3 does one job: go down, come up, write down what it sees. This lesson is about what it sees. Temperature drops with depth, and light drops faster.

## The task in the manual

**Scout.** The float completes up to two vertical profiles and records nine temperatures (surface, midwater going down, bottom, midwater coming up, and the surface between and after). An autonomous float scores 15 per profile and a manual one 10. Temperature must be within 4 degrees C of the station's sensor. Graph temperature against depth. (2027 SCOUT Manual, Task 3, pp. 26 and 29.)

**Ranger only.** The float checks in with the station before it dives, holds 2.0 m for 30 seconds (the top of the float between 1.67 and 2.33 m, seven packets 5 seconds apart), then reports temperature and light every 0.5 m on the way up, and the team graphs both against depth. (2027 RANGER Manual, Task 3, pp. 48 to 53.)

## Learning goals

Students can:

1. Say how a float sinks and rises: it changes volume, not mass.
2. Explain a thermocline and find one on a graph.
3. Plot a temperature profile with depth increasing downward and read it.
4. Say what the nine Scout readings are for.

**Ranger only:** 5. Show that light decays by the same fraction each meter and find k from a slope. 6. Say why holding a depth band takes a control loop.

## Materials

- [Slides]({{ '/rov2027/water-column-slides/' | relative_url }}). Thirteen slides, with the Ranger slides marked and skipped by the Scout view button. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/water-column-worksheet/' | relative_url }}). Page 1 for everyone, page 2 Ranger.
- A clear plastic bottle with a cap, a pen cap or a small dropper, for the Cartesian diver.
- A clear tank or tall jar, warm and cold water, red and blue food coloring, a spoon, ice, thermometers or the temperature sensors.
- **Ranger only:** a calculator with an ln button.

## The period

**Launch (5 min).** A float goes down 4 meters and comes back up. What should it measure? Which way would you draw the graph?

**How it moves (10 min).** Slides 4 and 5. Fill a bottle with water and a small air bubble in a pen cap, cap it, squeeze. A real float pushes oil in and out of a bladder or moves a piston. Same mass, new volume.

**Thermocline tank (20 min).** Slides 6 and 7. Cold blue water in the bottom. Pour warm red water slowly over the back of a spoon so it sits on top. Read the temperature at five depths. If it mixes, say what happened and try again slower.

**The graph (10 min).** Slide 8 and the worksheet. Plot the practice data, depth down the side with 0 at the top.

**Scout scoring (5 min).** Slide 9.

**Exit ticket (3 min).**

**Ranger only (about 30 min).** Slides 10 to 12 and page 2.

## Answer key

**Worksheet, page 1**

1. Student data.
2. Student answer. Expect the biggest change between two adjacent readings, near the interface.
3. Between 2.0 m and 2.5 m, where the temperature falls 2.5 degrees, from 21.0 to 18.5. The thermocline in this profile is about there.
4. The bottom reading is the cold end of the profile. A graph needs both ends to show the whole change, and the surface readings alone would show a flat line.

**Worksheet, page 2 (Ranger)**

ln(light), in order: 6.91, 6.73, 6.56, 6.38, 6.21, 6.03, 5.86, 5.68, 5.51.

1. (5.51 - 6.91) / 4 = -0.35 per meter, so k is about 0.35 per meter.
2. e to the minus 0.35 is about 0.70, so about 70 percent is left after one meter.
3. Less. A bigger k loses a larger fraction every meter, so less light reaches the bottom, and by 4 m the difference is large.
4. 2.33 - 1.67 = 0.66 m wide.
5. It can drift 0.33 m before it leaves the band. 0.33 / 0.1 = 3.3 seconds. Thirty seconds is nine times longer than that.
6. Open. A good answer is feedback: too deep, make the float more buoyant; too shallow, less, and a small correction each step. Do not hand them a controller.

## Ranger only: the hold

A float that only goes to 2.0 m and stops will drift out of the band in seconds. The task needs the float to measure its depth, compare it to 2.0 m, and push back. Let them describe that loop in words before anyone writes code. The question to leave them with is how hard to push, since too much will overshoot.

## Going further

- Take the temperature profile of a deeper container, such as a trash can, with a sensor on a string. Does a thermocline form by itself in a day?
- Ranger: make the light data real with a sensor on a string in a pool or tank, and compare k for clear and cloudy water. Link to the seagrass lesson.
- Ask how a float knows its depth. The manual's depth packets are covered in the Floats section of the manual.

Sources: 2027 SCOUT Manual, MATE ROV Competition, Task 3, pp. 26 and 29. 2027 RANGER Manual, Task 3, pp. 47 to 53. Paraphrased.
