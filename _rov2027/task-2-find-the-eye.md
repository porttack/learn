---
title: "Find the Eye: From x and y to Latitude and Longitude"
order: 1
task: 2
classes: [scout, ranger]
slides: /rov2027/find-the-eye-slides/
slides_label: "Slides"
subtitle: "One or two class periods: read a hurricane's position off a map in degrees and minutes, starting from the coordinate plane. Two printable worksheets. Ranger adds a day with the Hurricane Map Tool."
source: original
extra_links:
  - { label: "Worksheet: x and y, then latitude and longitude (2 pages)", url: /rov2027/find-the-eye-worksheet/ }
  - { label: "Worksheet: the curved map (1 page)", url: /rov2027/find-the-eye-curved-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Moved here from the porttack.com draft post (2026-12-11). Date and publish status are yours.
- Scout source: 2027 SCOUT Manual, Task 2.2 "Video Review: AI Predictions From Satellite Imagery," printed pp. 23 to 24 (the eye reading is on p. 24). Ranger source: 2027 RANGER Manual, Task 2.3, printed pp. 37 to 41. I read both from the PDFs in attic/ and checked the printed page from the footer, but did not run the check_content tool on this page.
- The hurricane, the ship and the numbers on the worksheets are made up. Hilo (19 degrees 43 minutes N, 155 degrees 05 minutes W) is real, rounded from memory. Check it before you print.
- The worksheets stop at minutes. The competition also wants seconds.
- I do not know whether the competition map is straight-gridded or curved. The manual only says it has longitude and latitude lines.
- Step 3 (the AI graphic) is not covered by a worksheet. See the last section. The district filter blocks AI tools, so the plan there is open.
- No standards alignment yet; this lesson is not in a carrier file.
- Slides added 2026-12-13 (rov2027/find-the-eye-slides.html), built on the Why We Float deck. The speaker notes are Claude's wording. Hilo is quoted from memory in the notes; check it. Only the slide pages were viewed in headless Chrome, not the whole deck.
- Not viewed in a browser. I only rendered the worksheets to PDF to check that each page fits on one sheet.
- Hurricane Map Tool (rov2027/maptool.html) linked from Materials 2026-12-13; that link is an addition.
- Ranger day added 2026-12-13 (the Ranger section, two answer-key paragraphs, the eye-check embed and R marks). All of it is Claude's wording. Check: the sample sheet numbers are from RANGER p. 38 (I read the PDF); the answer key arithmetic was done by hand and from the tool's own category function, not rechecked against NOAA. The 50-minute timing is a guess. A printed data sheet and a hand-plotting grid for step 1 do not exist yet. The slide numbers (12 to 17 and "slide 14") must match the deck; recheck if slides move (slides 18 to 23 are Ranger).
- The Hurricane Map Tool frames are live copies of the tool (rov2027/maptool.html, ?embed=). They print as the address. Not viewed in a browser.
- Hurricane Path Practice (rov2027/hurricane-practice.html, assets/js/rov2027/, tools/check_hurricane_practice.mjs) added 2026-12-13, built like the unplugged generators. All storms and numbers are made up. The three storm names and the spin directions are general knowledge, not checked against a source in this repo. The Saffir-Simpson ranges are the Ranger manual's (p. 39), used in every region because the competition uses them; other regions' agencies use other scales.
-->

Task 2 has a job that has nothing to do with the robot. The team gets a map of the Pacific with a hurricane on it and has one try to say where the eye is, in latitude and longitude, within 5 arcminutes. The points are all or nothing, so before we build anything, we spend a period on how to read a map.

The trick is that kids already know most of it. It is the coordinate plane from math class, with different names on the axes.

## The task in the manual

**Both classes.** At the start of the run the team gets a map with longitude and latitude lines and a hurricane with a clear eye. They report **both** values to the station judge in degrees, minutes and seconds, and each must be within 5 arcminutes of the true position. They get one try. The manual's own example is 18°28'N, 153°11'W. (2027 SCOUT Manual, Task 2.2, p. 24; 2027 RANGER Manual, Task 2.3, p. 37.)

**Scout** scores the eye reading at 10 of Task 2's 50 points, and stops there.

**Ranger**<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup> scores it at 5 points and adds two more steps (pp. 38 to 41), up to 15 more points:

1. The team then gets a data sheet of 8 latitude and longitude points, in degrees and minutes, with wind speed, pressure and sea surface temperature. They plot all 8 in mapping software and show the judge (5 points).
2. They make a track image with each point's wind speed and a Saffir-Simpson key (5 points).
3. They write an AI prompt from the data and show the judge a graphic of the hurricane's predicted path, with at least four estimated points past the last one (5 points).

The skill underneath is the same in both classes, so the two worksheets below serve both. Ranger classes add a day for plotting and predicting, described in [Ranger: plotting and predicting](#ranger-plotting-and-predicting) below.

## Learning goals

Students can:

1. Read and plot points as (x, y), across first, then up.
2. Say which of latitude and longitude is x and which is y.
3. Read a position off a map in degrees and minutes, within 5 minutes.
4. Convert degrees and minutes to a decimal, and explain why west is negative.

## Materials

- [The slides]({{ '/rov2027/find-the-eye-slides/' | relative_url }}). Sixteen slides with a PAUSE HERE bar and timer before each worksheet page. Add `?outline=1` to print the speaker notes.
- [Worksheet: x and y, then latitude and longitude]({{ '/rov2027/find-the-eye-worksheet/' | relative_url }}). Two pages, one sheet front and back. Page 1 is a 0 to 10 grid. Page 2 is a map from 16°N to 22°N and 150°W to 156°W with ticks every 10 minutes.
- [Worksheet: the curved map]({{ '/rov2027/find-the-eye-curved-worksheet/' | relative_url }}). One page, for a second day or early finishers. Same part of the Pacific, drawn the way a globe gets flattened.
- The [Hurricane Map Tool]({{ '/rov2027/maptool/' | relative_url }}). Its eye check is for everyone. Its plotting, wind labels, Saffir-Simpson key and AI prompt are for the Ranger day.<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>
- [Hurricane Path Practice]({{ '/rov2027/hurricane-practice/' | relative_url }}). A fresh practice sheet every time, for a place anywhere in the world: reading the eye, minutes to decimals, plotting the track, categories and a prediction. Add `?key=1` to the address for the answer key.
- Pencils and a ruler per student.
- A world map or globe for the five-minute launch.

## The period

**Launch (5 min).** Ask where the nearest airplane or ship is and how you would tell someone. Kids say "over there." Say that a ship's captain can't say "over there," and ask what you would need. Let them get to "two numbers."

**Page 1 (15 min).** x and y. Students plot the storm track and notice it moves 2 across and 1 up every day, so they can predict days 5 and 6. The last question is the bridge: the island has the smaller x, so it is farther west. Bigger x means farther east. Latitude and longitude run on the same rule.

**Bridge (5 min).** Put the map on the board. Longitude runs east and west, so it is x. Latitude runs north and south, so it is y. Two differences from math class. The numbers carry a letter (N, S, E, W) instead of a plus or minus sign. And a degree is cut into 60 minutes, like an hour, not into tenths.

**Page 2 (20 min).** Work the Hilo question together, to the nearest degree. Then students do the ship and the eye on their own. Walk around and watch the minutes. The common mistake is reading the ticks as tenths of a degree. They are sixths: six ticks of 10 minutes each. The last question trades coordinates with a partner, which is a good check because a wrong sign puts the point in the wrong ocean.

**Close (5 min).** Show the manual's own example, 18°28'N, 153°11'W, and ask students to find it on their map. It lands southeast of the Big Island. Read the 5-minute rule out of the manual.

## Answer key

**Worksheet, page 1**

1. Island (3, 8). Ship (8, 2). Eye (6, 5).
2. Day 4 lands on the eye, (6, 5).
3. 2 across, 1 up.
4. Day 5 (8, 6). Day 6 (10, 7).
5. No. The storm passes through (8, 6), which is directly above the ship at (8, 2), four units north. It is not in the path, though a student who says "close" is right too.
6. The ship. Its x is 8 and the island's is 3, and bigger x is farther east.

**Worksheet, page 2**

1. Longitude is x. Latitude is y.
2. Hilo is 20°N, 155°W. It is really 19°43'N, 155°05'W, so rounding up to 20 surprises some kids.
3. Ship: 20°30'N, 151°15'W.
4. Eye: 17°43'N, 152°22'W. Accept 17°38' to 17°48' and 152°17' to 152°27', the manual's 5-minute tolerance.
5. 17 + 43/60 = 17.72, and 152 + 22/60 = 152.37, so the point is x = -152.37, y = 17.72.
6. Partner check. No key.

**Ranger day, the manual's sample sheet (p. 38)**<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

1. Point 1 is 30°13'N, 76°35'W, which is 30.2167, -76.5833. Point 8 is 33°39'N, 74°54'W, which is 33.65, -74.9.
2. Categories from the wind speeds, using the manual's table (p. 39): 141 is Category 1; 160 and 163 are Category 2; 194 and 202 are Category 3; 170 is Category 2; 148 and 131 are Category 1.
3. Wind peaks at point 5 (6 PM, 202 km/h). Pressure is lowest one point earlier, at point 4 (948 mb). Both are the storm's strongest stretch.
4. It heads north and west for two steps (25' and 18' west), then turns and heads east on every step after that. Latitude gains peak at 55' and fall to 5' by the last step.
5. The straight-line guess uses the last step, 5' north and 40' east, so it runs almost due east: 33°44'N 74°14'W, 33°49'N 73°34'W, 33°54'N 72°54'W, 33°59'N 72°14'W. Whether the real storm keeps turning is the point of the argument.

**Curved-map sheet** (the map is the same ocean with a different grid; 153°W is the only straight longitude line)

1. Longitude lines get closer together going north.
2. Latitude lines curve up at the ends, like a smile.
3. Hilo 20°N, 155°W. Ship (really 25°10'N, 143°00'W) 25°N, 143°W.
4. Yes. 153°W is the straight line.
5. Eye is really 16°20'N, 147°40'W. Accept 15°50' to 16°50'N and 147°10' to 148°10'W. I widened the tolerance to 30 minutes because estimating between curved lines is much harder than reading ticks on a flat grid.
6. 5 nautical miles. 60 nautical miles in a degree. (One minute of latitude is one nautical mile.)
7. Open answer. Looking for the idea that a sphere can't be flattened without stretching or tearing something.

## Going further

- **Seconds.** The competition wants degrees, minutes and seconds. One minute is 60 seconds, same idea one level down. Hand students the manual's 18°28'N, 153°11'W and have them write it as a decimal.
- **Why west is negative.** Longitude counts from a line through Greenwich, England. Going west from it, the numbers get more negative. This is the same number line as the x-axis, rotated onto a globe.
- **Other oceans.** The same kind of storm is a hurricane in the Atlantic and the eastern Pacific, a typhoon in the Northwest Pacific and a cyclone in the Indian Ocean and near Australia. Pick another place on Hurricane Path Practice to try the Southern Hemisphere, where latitude is south and the winds spin clockwise.
- **Practice.** The manual lists practice examples for the eye reading under Product Demonstration Resources, on the MATE Competition Class page. Students type their reading from one of those maps, and MATE's answer, into the eye check below. It says how many arcminutes off each value is and whether both are inside 5. (At the competition there is one try and no answer, so this is for practice only.)

{% include maptool-embed.html view="eye" title="The eye check in the Hurricane Map Tool" height="360" %}

## Ranger: plotting and predicting<sup style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>

This is a second day, for Ranger classes. Scouts stop at the eye reading, and a Scout class that finishes early can try it too.

**The data sheet.** Once the team has reported the eye, right or wrong, the judge hands over eight points, one every two hours. Each row has the time, latitude and longitude in degrees and minutes, wind speed in km/h, pressure in millibars and sea surface temperature in degrees C. It comes on a USB-A thumb drive as a .csv and an .xls, and on paper (2027 RANGER Manual, p. 38). The manual prints a sample sheet that starts at 30°13'N, 76°35'W.

**The tool.** The [Hurricane Map Tool]({{ '/rov2027/maptool/' | relative_url }}) is one page where students do all of it: type or paste the eight rows, see the points plotted with each one's wind speed and the Saffir-Simpson key, and get the AI prompt written from their data. It also saves a .kml that opens in Google Earth. Nothing is stored, so students download what they want to keep. Its checklist follows the three scored items, so a student can see what a judge will look for.

{% include maptool-embed.html view="plot" query="&example=1" title="The data sheet from the manual, plotted in the Hurricane Map Tool" height="560" width="1100" %}

**A caution about the tool.** The manual names Google Earth, ArcGIS Earth, NASA WorldWind and Marble, and says another program is allowed (p. 38). I have not asked MATE whether a page like ours counts. Until someone does, a team that wants to be safe should open the .kml in Google Earth and show the judge that.

**The period (about 50 minutes).**

1. **By hand first (10 min).** Put the first three rows of the manual's sample on the board as decimals and have students plot them on a grid. They have done this on page 1. Ask what the storm is doing.
2. **Degrees to decimals (5 min).** Slide 19. Minutes divided by 60, and west is negative. This is page 2, question 5, again.
3. **Plot all 8 (15 min).** Students open the tool and type the eight rows from the printed sheet. Make them type it once, so they see what a mistyped row does: the box turns red, or the storm lands in the wrong ocean. Then switch between Flat and Projected and talk about why the track bends differently. That is the curved-map sheet again.
4. **Wind speed and the key (5 min).** Each dot is colored by its category and labeled with its wind speed. The manual says one map can satisfy both the plotting and the detailed-track items (p. 40), and this one does.
5. **Predict (15 min).** Students press the straight-line guess and then argue about it, because a hurricane curves. Then they copy the prompt the tool wrote, change it if they like, and give it to the AI.

{% include maptool-embed.html view="predict" query="&example=1&guess=1" title="A straight-line guess and the AI prompt in the Hurricane Map Tool" height="560" width="1100" %}

**The AI step.** The manual asks for an AI-generated graphic of the predicted path, with at least four estimated points past the last one (p. 41). Which AI tools students may use at school is not settled. Until it is, students can predict the path by hand and write the prompt, and run it at home or at the competition. The tool never calls an AI itself.

**Slides.** Slides 18 to 23 of [the slides]({{ '/rov2027/find-the-eye-slides/' | relative_url }}) are the Ranger day, marked with a small R. Slides 21 to 23 hold the live tool.

Sources: 2027 SCOUT Manual, MATE ROV Competition, Task 2.2, p. 24. 2027 RANGER Manual, Task 2.3, pp. 37 to 41. Paraphrased. Slide photo: Hurricane Lane from the International Space Station, August 21, 2018, NASA, public domain, via Wikimedia Commons.
