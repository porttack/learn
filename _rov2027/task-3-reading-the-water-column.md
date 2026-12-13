---
title: "Reading the Water Column: Density, Temperature and a Float"
order: 2
task: 3
classes: [scout, ranger]
slides: /rov2027/water-column-slides/
slides_label: "Slides"
subtitle: "One period, no materials: why a float sinks and rises, what a thermocline is, and how to read temperature and light against depth. A worksheet with a density problem and a graph."
source: original
extra_links:
  - { label: "Hands-on version: the Float Lab", url: /rov2027/task-3-float-lab-diver-and-thermocline/ }
  - { label: "Worksheet: density and temperature, then light (2 pages)", url: /rov2027/water-column-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts carry a small Ranger note on the page, the slides and the worksheets (page 2). They are written so Scout students can do them too; the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-ESS2-6, MS-ETS1-1, MS-ETS1-2, MS-PS1 density (Scout); HS-ESS2-4, HS-ESS3-5, HS-ETS1-2 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 3, printed pp. 26 and 29. 2027 RANGER Manual, Task 3, pp. 47 to 53. The Floats preview mission document for Ranger was also read.
- This is the version that needs no materials. The hands-on version (Cartesian diver and layered tank) is the separate Float Lab.
- The float mass and volumes (1.20 kg, 1.15 L, 1.25 L) are made up. Water is taken as 1.00 kg per liter.
- The practice data (nine temperatures from 24.0 down to 17.2 C, and nine light readings from 1000 down to 247) are made up. The light numbers come from 1000 times e to the minus 0.35 times depth, rounded.
- I did not check whether the manual says which way the depth axis points. The worksheet draws depth increasing downward, with 0 at the top. The manual says depth up the side. Check pp. 26 and 53.
- Scout float scoring: I read 15 points per profile for an autonomous float and 10 for a manual one (p. 29) and 10 points for nine temperatures. Check the full Task 3 summary on p. 26 before you tell students the numbers.
- This overlaps /rov/why-we-float/. That lesson is the ocean problem and the words. This one is the data. They can run in either order.
-->

The profiling float in Task 3 does one job: go down, come up, write down what it sees. This lesson is about how it moves and what it sees. It needs no materials. For a hands-on version use the [Float Lab]({{ '/rov2027/task-3-float-lab-diver-and-thermocline/' | relative_url }}).

<small>R marks a little extra for Ranger. Scouts can try it too.</small>

<figure>
  <img src="{{ '/assets/img/rov2027/argo-float-deploy.jpg' | relative_url }}" alt="An Argo profiling float underwater with a diver beside it" style="max-width: 100%; height: auto;">
  <figcaption>An Argo profiling float during a deployment dive. Photo: Olivier Dugornay / Ifremer, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Plong%C3%A9e_de_d%C3%A9ploiement_d%27un_profileur_Argo_Arvor_(Ifremer_00800-91157_-_52169).jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

## The task in the manual

**Scout.** The float completes up to two vertical profiles and records nine temperatures (surface, midwater going down, bottom, midwater coming up, and the surface between and after). An autonomous float scores 15 per profile and a manual one 10. Temperature must be within 4 degrees C of the station's sensor. Graph temperature against depth. ([2027 SCOUT Manual, Task 3, pp. 26 and 29](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=27).)

**Ranger also.** The float checks in with the station before it dives, holds 2.0 m for 30 seconds (the top of the float between 1.67 and 2.33 m, seven packets 5 seconds apart), then reports temperature and light every 0.5 m on the way up, and the team graphs both against depth. ([2027 RANGER Manual, Task 3, pp. 48 to 53](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=49).)<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a pencil, a calculator and the worksheet. Allow about 35 minutes for page 1. Page 2 goes further and needs a calculator with an ln button.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Learning goals

Students can:

1. Say how a float sinks and rises: it changes volume, not mass, so its density changes.
2. Work out a density and say whether something sinks or rises.
3. Explain a thermocline and find one on a graph.
4. Plot a temperature profile with depth increasing downward and read it.
5. Say what the nine Scout readings are for.
6. Show that light decays by the same fraction each meter and find k from a slope.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>
7. Say why holding a depth band takes a control loop.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Materials

- [Slides]({{ '/rov2027/water-column-slides/' | relative_url }}). Fifteen slides, three with a PAUSE HERE bar. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/water-column-worksheet/' | relative_url }}). Page 1 is the core. Page 2 goes further.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>
- Pencils and a calculator. For the light part, a calculator with an ln button.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## The period

**Launch (5 min).** Slides 1 and 2. A float goes down 4 meters and comes back up. What should it measure? Which way would you draw the graph?

**The mission (5 min).** Slide 3.

**How it moves (15 min).** Slides 4 and 5. Density is mass divided by volume. The worksheet has a float with a mass of 1.20 kg whose volume changes. A real float pushes oil in and out of a bladder or moves a piston.

**Layers and the graph (20 min).** Slides 6 to 8 and worksheet page 1, part 2. Warm water floats on cold, and the layer in between is the thermocline. Plot the practice profile, depth down the side with 0 at the top.

**Scout scoring (5 min).** Slide 9.

**Going further (about 25 min).** Slides 10 to 12 and page 2.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

**Points (2 min).** Slide 13. Where Task 3's points are, for Scout and Ranger.

**Learn more (about 5 min).** Slide 14. A link to the Profiling Float slides.

**Exit ticket (3 min).** Slide 15.

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Worksheet, page 1**

1. Density is 1.20 / 1.15 = about 1.04 kg per liter. It is denser than water (1.00), so it sinks.
2. 1.20 / 1.25 = 0.96 kg per liter. Less dense than water, so it rises.
3. 1.20 L. Mass 1.20 kg divided by 1.20 L is 1.00, the same as water.
4. Between 2.0 m and 2.5 m, where the temperature falls 2.5 degrees, from 21.0 to 18.5. The thermocline in this profile is about there.
5. The bottom reading is the cold end of the profile. A graph needs both ends to show the whole change, and the surface readings alone would show a flat line.

**Worksheet, page 2**<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

ln(light), in order: 6.91, 6.73, 6.56, 6.38, 6.21, 6.03, 5.86, 5.68, 5.51.

1. (5.51 - 6.91) / 4 = -0.35 per meter, so k is about 0.35 per meter.
2. e to the minus 0.35 is about 0.70, so about 70 percent is left after one meter.
3. Less. A bigger k loses a larger fraction every meter, so less light reaches the bottom, and by 4 m the difference is large.
4. 2.33 - 1.67 = 0.66 m wide.
5. It can drift 0.33 m before it leaves the band. 0.33 / 0.1 = 3.3 seconds. Thirty seconds is nine times longer than that.
6. Open. A good answer is feedback: too deep, make the float more buoyant; too shallow, less, and a small correction each step. Do not hand them a controller.

</details>

## The hold

A float that only goes to 2.0 m and stops will drift out of the band in seconds. The task needs the float to measure its depth, compare it to 2.0 m, and push back.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup> Let them describe that loop in words before anyone writes code. The question to leave them with is how hard to push, since too much will overshoot.

## Going further

- Do the [Float Lab]({{ '/rov2027/task-3-float-lab-diver-and-thermocline/' | relative_url }}): a Cartesian diver and a layered tank.
- Watch the [Profiling Float slides]({{ '/cs50-psets/float-profile-slides/' | relative_url }}). Slides 1 to 10 tell the story of real floats (a map of about 4,000 of them, videos, a comparison of two oceans and the MATE Floats task) and are good for Scout students. Slides 11 to 15 and the [problem page]({{ '/cs50-psets/float-profile/' | relative_url }}) are Python, writing the float's brain and a judge for its data, which is the R part.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>
- Ask how a float knows its depth. The manual's depth packets are covered in the Floats section of the manual.
- Make the light data real with a sensor on a string in a pool or tank, and compare k for clear and cloudy water. Link to the seagrass lesson.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 3, pp. 26 and 29](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=27). [2027 RANGER Manual, Task 3, pp. 47 to 53](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=48). Paraphrased. Float photo: Olivier Dugornay / Ifremer, CC BY 4.0, via Wikimedia Commons.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
