---
title: "Find the Eye: From x and y to Latitude and Longitude"
order: 1
task: 2
classes: [scout, ranger]
slides: /rov2027/find-the-eye-slides/
slides_label: "Slides"
subtitle: "One or two class periods: read a hurricane's position off a map in degrees and minutes, starting from the coordinate plane. Two printable worksheets."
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
-->

Task 2 has a job that has nothing to do with the robot. The team gets a map of the Pacific with a hurricane on it and has one try to say where the eye is, in latitude and longitude, within 5 arcminutes. The points are all or nothing, so before we build anything, we spend a period on how to read a map.

The trick is that kids already know most of it. It is the coordinate plane from math class, with different names on the axes.

## The task in the manual

**Both classes.** At the start of the run the team gets a map with longitude and latitude lines and a hurricane with a clear eye. They report **both** values to the station judge in degrees, minutes and seconds, and each must be within 5 arcminutes of the true position. They get one try. The manual's own example is 18°28'N, 153°11'W. (2027 SCOUT Manual, Task 2.2, p. 24; 2027 RANGER Manual, Task 2.3, p. 37.)

**Scout** scores the eye reading at 10 of Task 2's 50 points, and stops there.

**Ranger** scores it at 5 points and adds two more steps (pp. 38 to 41), up to 15 more points:

1. The team then gets a data sheet of 8 latitude and longitude points, in degrees and minutes, with wind speed, pressure and sea surface temperature. They plot all 8 in mapping software and show the judge (5 points).
2. They make a track image with each point's wind speed and a Saffir-Simpson key (5 points).
3. They write an AI prompt from the data and show the judge a graphic of the hurricane's predicted path, with at least four estimated points past the last one (5 points).

The skill underneath is the same in both classes, so the two worksheets below serve both. Ranger classes add a day for plotting and predicting.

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
- **Practice.** The manual lists practice examples for the eye reading under Product Demonstration Resources, on the MATE Competition Class page.

## Ranger: plotting and predicting

Ranger teams do the same reading, then plot 8 points. The next steps for a Ranger class:

- **Plot by hand first.** Page 1 already has the habit: plot a track, see the step between points, predict the next two. Make up 8 points and have students plot them on a grid before they touch software.
- **Then plot in software.** Mapping programs want decimals more often than degrees and minutes. Page 2's conversion (question 5) is the bridge. The manual names Google Earth, ArcGIS Earth, NASA WorldWind and Marble, and allows another program. I have not checked whether a program written for this site would be accepted; ask MATE before a team depends on it.
- **The AI step.** The manual asks for an AI-generated graphic of the predicted path. Which tools students may use at school is not settled. Until it is, students can write the prompt and predict the path by hand, as on page 1, and run the AI step at home or at the competition.

Sources: 2027 SCOUT Manual, MATE ROV Competition, Task 2.2, p. 24. 2027 RANGER Manual, Task 2.3, pp. 37 to 41. Paraphrased.
