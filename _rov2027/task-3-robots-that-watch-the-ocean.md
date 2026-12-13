---
title: "Robots That Watch the Ocean: Real Floats and Ours"
order: 1
task: 3
classes: [scout, ranger]
slides: /rov2027/floats-slides/
slides_label: "Slides"
subtitle: "One period: the story of real profiling floats, then how ours compares. Slides adapted from the CS50 Profiling Float deck, with a two page graphic organizer. No coding for Scouts."
source: original
extra_links:
  - { label: "Graphic organizer (2 pages, front and back)", url: /rov2027/floats-organizer/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts carry a small Ranger note on the page, the slides and the worksheets (page 2). They are written so Scout students can do them too; the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-ESS2-6, MS-ETS1-1 (Scout); HS-ESS2-4 (Ranger); CA CS data standards for the Ranger extension (codes not looked up). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Adapted from your Profiling Float slides (cs50-psets/float-profile-slides). I copied the deck, kept the story slides (NASA video, problem, Argo photo and cutaway, one-trip animation, map of about 4,000 floats, growth chart, chemistry and biology videos, two oceans), added PAUSE bars tied to the organizer, replaced the competition slide with a Scout and Ranger version, and kept the three-floats simulation and a link to your problem page as the going-further part (R). I did not use the MATE logo.
- The deck still loads its data and pictures from /assets/js/cs50psets/ and /assets/img/cs50psets/. If those files move, this deck breaks. Say if you would rather I copy them.
- I did not watch the videos; the YouTube IDs are the ones in your deck. I did not re-check the numbers in your slide notes (about 1,000 and 2,000 m, 10 days, 15 floats in 1997, about 4,000 now, 313 and 867 chemistry and biology floats). The organizer answers use them as written.
- Scout facts (autonomous or manual, tethered, at most 50 cm tall and 18 cm across, two profiles, nine temperatures) are from the 2027 SCOUT Manual, Task 3, pp. 26 to 28. Ranger facts (no airline or line to the surface, under 60 cm tall and 18 cm across, holds 2.0 m for 30 s, light every 0.5 m on the way up) are from the 2027 RANGER Manual, pp. 49 to 53. The "New for 2027" label on the float specs is not reliable; I did not diff against 2026.
- Worksheet row "Data goes to" for our float says the station and the judge; the Scout manual has teams show readings to the station judge and record them by hand or on a computer.
- Not run with students. The organizer has not been tested for time; Part 5 is the longest.
-->

Floats are the Task 3 story. Before students build or code anything, they should know what a profiling float is for and why a robot with no propeller is the answer. This lesson is that story, taken from the Profiling Float slides, plus a graphic organizer to fill in as the slides go by. It needs no coding.

<small>R marks a little extra for Ranger. Scouts can try it too.</small>

<figure>
  <img src="{{ '/assets/img/cs50psets/argo-float-aranda.jpg' | relative_url }}" alt="A float on the deck of a research ship before it goes over the side" style="max-width: 100%; max-height: 420px; width: auto; height: auto;">
  <figcaption>An Argo float on a research ship before it goes over the side. Photo: Antti Leppanen, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://commons.wikimedia.org/">via Wikimedia Commons</a>.</figcaption>
</figure>

## The task in the manual

**Scout.** The float completes two vertical profiles (surface to the bottom and back up) and records nine temperatures. How it moves does not change the points: a buoyancy engine or something else, such as motors and propellers. It can be autonomous (a program) or manual (a person on the deck), tethered to the surface either way, at most 50 cm tall and 18 cm across. ([2027 SCOUT Manual, Task 3, pp. 26 to 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=27).)

**Ranger also.** No airline or line to the surface, under 60 cm tall and 18 cm across. It checks in with the station, holds 2.0 m for 30 seconds, then reports pressure, temperature and light every 0.5 m on the way up. ([2027 RANGER Manual, Task 3, pp. 49 to 53](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=50).)<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a pencil, the organizer printed (two pages, front and back) and a screen with internet for the slides and videos. Allow about 50 minutes.

## Learning goals

Students can:

1. Say why scientists use robots to measure the ocean, and how many there are.
2. Label the parts of a profiling float and say how it goes up and down without a propeller.
3. Describe one trip of a real float, from sinking to sending its data.
4. Read a map, a growth chart and a comparison of two oceans, and say what each does and does not prove.
5. Compare a real float with the float they will build.
6. Write the float's code and a judge for its data in Python.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

## Materials

- [Slides]({{ '/rov2027/floats-slides/' | relative_url }}). Eighteen slides, four with a PAUSE HERE bar. Videos autoplay muted (click for sound) and need internet; if YouTube is blocked, skip the video slides and tell the story from the notes. Add `?outline=1` for the speaker notes.
- [Graphic organizer]({{ '/rov2027/floats-organizer/' | relative_url }}). Two pages, front and back, one per student.
- Pencils. A screen and speakers.

## The period

**Launch (8 min).** Slides 1 to 3. The NASA video of ocean currents, then "How do you measure something this big?" Part 1 of the organizer.

**Meet the float (8 min).** Slides 4 and 5. A robot with no propeller, then the cutaway (down arrow). PAUSE: Parts 1 and 2.

**One trip (6 min).** Slides 6 and 7. The animation, then PAUSE: Part 3.

**The data (14 min).** Slides 8 to 12. The map of about 4,000 floats, the growth chart, the chemistry and biology video, two oceans, then PAUSE: Part 4.

**Our float (10 min).** Slides 13 and 14. The competition, then PAUSE: Part 5 and the words.

**Points (2 min).** Slide 15. Where Task 3's points are, for Scout and Ranger.

**Going further (about 10 min).** Slides 16 and 17. Three simulated floats, and a link to the Python problem. Scouts can watch the simulation.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

**Exit ticket (3 min).** Slide 18.

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Organizer, page 1**

1. Part 1: about 70 percent. A ship measures one place at one time. Ships are expensive and storms stop them. The answer: robots that stay in the ocean for years and talk to a satellite.
2. Part 2: A antenna, B pump, C oil bladder. It has no propeller. It goes down and up by changing its volume: more volume (oil pushed into the bladder) and it rises, less and it sinks. Nobody steers it.
3. Part 3: sink and drift to about 1,000 m for most of 10 days; dive deeper to about 2,000 m; rise slowly measuring temperature and salinity; at the surface send the data to a satellite; repeat every 10 days.
4. Question 6: the rise is slow and steady, so the readings are clean. Accept other reasonable answers.

**Organizer, page 2**

1. Part 4: about 4,000 floats. The empty patches are whatever students see on the map; I did not check which they are. In 1997 there were about 15 floats and now about 4,000, and after about 2015 the number levels off. The deep Atlantic has a lot of oxygen and the deep North Pacific very little; the Pacific has more nitrate.
2. Question 7: no. One float in each ocean is an example, not proof. Check with many more floats.
3. Part 5, a real Argo float: changes depth with oil in a rubber bladder; steered by nobody; about 2 m long; measures temperature and salinity (some also oxygen, nitrate and chlorophyll); sends its data to a satellite. Our float (Scout): its design decides, a buoyancy engine or something else; steered by a program or by a person on the deck; at most 50 cm tall and 18 cm across; measures temperature; the data goes to the station and the judge. The Ranger row<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>: no tether, under 60 cm tall, also light, sends data packets to a station.
4. Words: 8 salinity; 9 vertical profile; 10 buoyancy engine; 11 data packet.
5. Exit ticket: changing its volume, not its weight.

</details>

## Going further

- Do the [Reading the Water Column]({{ '/rov2027/task-3-reading-the-water-column/' | relative_url }}) lesson, which works out when a float sinks or rises, then the [Float Lab]({{ '/rov2027/task-3-float-lab-diver-and-thermocline/' | relative_url }}).
- Open the [Profiling Float problem]({{ '/cs50-psets/float-profile/' | relative_url }}) and write the float's code and the judge in Python.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>
- Ask how many floats it would take to know whether the two-oceans difference is typical.

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 3, pp. 26 to 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=27). [2027 RANGER Manual, Task 3, pp. 49 to 53](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=50). Paraphrased. Slides adapted from the Profiling Float slides in the CS50 problem sets. Argo float photo: Antti Leppanen, CC BY 4.0, via Wikimedia Commons. Ocean currents video: NASA/Goddard Space Flight Center Scientific Visualization Studio. Float data: Argo, via Argovis.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
