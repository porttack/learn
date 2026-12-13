---
title: "Float Lab: A Cartesian Diver and a Layered Tank"
order: 3
task: 3
classes: [scout, ranger]
slides: /rov2027/float-lab-slides/
slides_label: "Slides"
subtitle: "One period of hands-on work: a bottle diver that sinks when you squeeze it, and a tank of warm water floating on cold. Why a float changes volume, and what a thermocline looks like."
source: original
extra_links:
  - { label: "Worksheet: diver and thermocline (1 page)", url: /rov2027/float-lab-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts carry a small Ranger note on the page, the slides and the worksheets (page 2). They are written so Scout students can do them too; the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-PS1 density, MS-ESS2-6, MS-ETS1-2 (Scout); HS-ETS1-2 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 3, printed pp. 26 and 29; 2027 RANGER Manual, Task 3, p. 50 (temperature and light every 0.5 m).
- I have NOT run either activity. The Cartesian diver is a standard classroom demonstration; the layered tank is the brief's suggestion. Try both once first: the diver needs just enough air in the pen cap to barely float.
- Use warm tap water, not hot. Put the tank on a tray.
-->

This is the hands-on companion to [Reading the Water Column]({{ '/rov2027/task-3-reading-the-water-column/' | relative_url }}). The main lesson needs no materials; this one needs a bottle, a tank, warm and cold water and food coloring.

<small>R marks a little extra for Ranger. Scouts can try it too.</small>

<figure>
  <img src="{{ '/assets/img/rov2027/argo-float-deploy.jpg' | relative_url }}" alt="An Argo profiling float underwater with a diver beside it" style="max-width: 100%; height: auto;">
  <figcaption>An Argo profiling float during a deployment dive. Photo: Olivier Dugornay / Ifremer, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Plong%C3%A9e_de_d%C3%A9ploiement_d%27un_profileur_Argo_Arvor_(Ifremer_00800-91157_-_52169).jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a clear plastic bottle with a cap, a pen cap, a clear glass or jar, warm and cold water, food coloring and a thermometer. If you do not have a thermometer, skip part 2 and use the practice profile in Reading the Water Column. Allow about 40 minutes.

## Learning goals

Students can:

1. Make a Cartesian diver sink and rise, and say why in terms of volume and density.
2. Build a layer of warm water on cold water and find where the temperature changes fastest.
3. Say what the experiment has to do with a profiling float.
4. Record temperature against depth with a sensor on a string.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Materials

- [Slides]({{ '/rov2027/float-lab-slides/' | relative_url }}). Eight slides, two with a PAUSE HERE bar. Add `?outline=1` for the speaker notes.
- [Worksheet]({{ '/rov2027/float-lab-worksheet/' | relative_url }}). One page.
- A clear plastic bottle with a cap, a pen cap or small dropper, water.
- A clear tank or tall jar, cold water with blue food coloring, warm tap water with red food coloring, a spoon, thermometers, a tray.
- For the sensor part: a waterproof temperature sensor on a string and a board to read it.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## The period (50 min)

**Launch (5 min).** Slide 1. A real float changes its volume, not its mass.

**Cartesian diver (15 min).** Slides 2 and 3. Fill the bottle to the top with a pen cap holding a small air bubble, cap it and squeeze. The bubble compresses, the diver takes in water, becomes denser and sinks. Let go and it rises.

**Thermocline tank (20 min).** Slides 4 and 5. Cold blue water in the bottom. Pour warm red water slowly over the back of a spoon so it sits on top. Read the temperature at five depths. If it mixes, say what happened and try again slower.

**Going further (about 15 min).** Slide 6.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

**Points (2 min).** Slide 7. Where Task 3's points are.

**Exit ticket (3 min).** Slide 8.

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Worksheet**

1. The diver sinks when you squeeze and rises when you let go.
2. The bubble gets smaller when you squeeze.
3. Squeezing raises the pressure, which shrinks the bubble, so the diver displaces less water. Its mass has not changed, so it is denser than the water and sinks. A float does the same with oil: it changes volume, not mass.
4. The tank readings are the students' own. Expect the biggest change between two neighboring readings near the interface between the layers.
5. The colors stay mostly separate where the layers meet, which shows that warm and cold water do not mix quickly. If they mixed, the pour was too fast.

</details>

## Going further

- Real floats: the [Profiling Float slides]({{ '/cs50-psets/float-profile-slides/' | relative_url }}) (slides 1 to 10 are the story, no coding) show a map of about 4,000 of them and videos.
- Lower the sensor on a string a few centimeters at a time and plot the readings. Compare your graph with the practice profile in Reading the Water Column.
- Chill the bottom layer with ice before the warm water goes in. Does the thermocline get sharper?
- Ranger: the float reports every 0.5 m on the way up, not on the way down. Why might it be better to measure while rising?<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 3, pp. 26 and 29](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=27). [2027 RANGER Manual, Task 3, p. 50](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=51). Paraphrased. Float photo: Olivier Dugornay / Ifremer, CC BY 4.0, via Wikimedia Commons.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
