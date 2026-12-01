# Pair projects: review against the 2027 manual

Source: `attic/ROV 2027 RANGER Pair Projects and the BOM Standard.md`. Nothing in that file was edited. Every number in it was checked against the 2027 RANGER Competition Manual (and, for the float, the Floats Preview). This note is generated from `data/content/projects.json`; regenerate it with `python3 -I tools/make_projects_review.py`.

## Summary

- 15 claims confirmed, 6 to correct, 15 manual rules the doc does not mention.
- Six numbers or references to fix are below. The rest of the doc's numbers (size and weight tiers, fuse table, 25 A, 14.8 V, tether math, turbidity levels, float depths) are correct.
- The bigger finding is **what no pair owns** (last section): about 95 of the 350 product demonstration points and almost all of the 300 engineering and communication points.

## Corrections

1. **Project 2, ROV wiring diagram (SID) and power path.** The doc cites ELEC-009R for the fuse type and the 30 cm rule. The ATO or MINI requirement is in ELEC-008R and the 30 cm placement is in ELEC-009R, so cite both.
   - Fix: Both rules are listed above; the doc's rule table merges them.
   - See: 2027 RANGER Competition Manual, p. 75, §3.3.3 Current

2. **Project 5, ROV sensors.** The doc says leveling the sensor (15 points) is 'the biggest single item in Task 1'. The mid-water species identification is worth up to 20 points autonomously.
   - Fix: Leveling is the biggest single item in Task 1.3, and the second biggest in Task 1.
   - See: 2027 RANGER Competition Manual, p. 25, TASK 1: Zone Defense: Protecting the Pacific; 2027 RANGER Competition Manual, p. 25, TASK 1: Zone Defense: Protecting the Pacific

3. **Project 5, ROV sensors.** The doc says removable independent sensors 'skip the weigh-in'. The manual excludes removable independent sensors from the weight measurement. It does not clearly exclude them from the size measurement.
   - Fix: Say 'not in the weight' and ask MATE about size.
   - See: 2027 RANGER Competition Manual, p. 22, Size and Weight Restrictions

4. **Project 5, ROV sensors.** The doc asks which sensor tells the ROV it lost the topside. In the manual, a program on the ROV recognizes that communications stopped. No particular sensor is required.
   - Fix: Reword as which program or signal detects loss of communications.
   - See: 2027 RANGER Competition Manual, p. 44, Task 2.6 Technical Difficulties

5. **Project 6, Float electrical and mechanical.** The doc says the battery pack type 'follows from FLA (check ELEC-008E)'. There is no ELEC-008E in the 2027 manual. The battery types and maximum fuses are in ELEC-NRD-003, and ELEC-008R explains how to measure FLA.
   - Fix: Replace ELEC-008E with ELEC-NRD-003 and ELEC-008R.
   - See: 2027 RANGER Competition Manual, p. 71, §3.3.1 Non-ROV Device Power Specifications, ELEC-NRD-003

6. **Project 6, Float electrical and mechanical.** The doc gives the valve spec date as May 1, 2027 only. The manual says May 1, 2027 or at least 2 weeks before your regional, so a regional competitor's date may come first.
   - Fix: Add the 2 weeks before regional rule and the regional date.
   - See: 2027 RANGER Competition Manual, p. 74, §3.3.1 Non-ROV Device Power Specifications

## Rules the doc does not mention, by project

### Project 1: ROV frame and physical design

- The doc lists crab traps and the cargo payload only. Other props have weights too: the primary node is under 20 N, the pressure and tilt sensor under 30 N, and the solar panels and SGANT under 10 N each. The solar panels also have a #386 U-bolt, and the node has a pipe handle.
  - Suggest: Add these to the payload list so the thrust and buoyancy margin covers the heaviest prop (the sensor, 30 N).
  - See: 2027 RANGER Competition Manual, p. 32, Task 1.3 Deep Sea Relay; 2027 RANGER Competition Manual, p. 31, Task 1.3 Deep Sea Relay
- Everything the ROV uses must be in the size and weight measurement, including any collection basket.
  - Suggest: A collection basket counts toward weight and is debris if left in the pool, and must be deployed and returned by the ROV.
  - See: 2027 RANGER Competition Manual, p. 54, Product Demonstration Responsibilities

### Project 2: ROV wiring diagram (SID) and power path

- The manual says not to itemize individual device currents on the SID, and to report only the measured in-water FLA. A predicted FLA is useful for planning, but the SID and safety review show the measured value with a meter photo.
  - Suggest: Keep the predicted FLA out of the SID and say so in the project.
  - See: 2027 RANGER Competition Manual, p. 75, §3.3.3 Current
- The control box has more rules than the doc lists: connections covered to IP-30 while in use, 120 V AC wiring separated and labeled from DC (if present), no rat's nest, and a fuse placed before any E-stop.
  - Suggest: Add IP-30 covers (ELEC-022R) and AC and DC separation (ELEC-023R) to the box layout, and check that the fuse comes before the E-stop.
  - See: 2027 RANGER Competition Manual, p. 83, §3.7 Control Systems; 2027 RANGER Competition Manual, p. 76, §3.3.3 Current
- Other ROV electrical rules that are not mentioned: everything must stop within 5 seconds of losing the supply (ELEC-020R), no onboard power on the ROV (ELEC-019R), sealed connections (ELEC-017R) and waterproof brushless motors (ELEC-018R).
  - Suggest: Add these to the SID review checklist.
  - See: 2027 RANGER Competition Manual, p. 79, §3.5 Power Shutdown

### Project 3: Connectors and tether

- Rules not in the doc that affect connectors: electrical connections that touch water must be truly sealed, not just taped (ELEC-017R). Tether signals must be low current (under 500 mA) except main power (ELEC-013R). A dedicated camera power line is allowed if it runs through the fuse.
  - Suggest: Add ELEC-017R and ELEC-013R to the project's rules.
  - See: 2027 RANGER Competition Manual, p. 78, §3.3.6 Exposed Connections and Disposable Motors; 2027 RANGER Competition Manual, p. 77, §3.3.5 Tether Voltages
- The manual says a brushless motor must be waterproof with manufacturer documentation or your own documented method (ELEC-018R).
  - Suggest: Add to the penetrator and sealing deliverables.
  - See: 2027 RANGER Competition Manual, p. 78, §3.3.6 Exposed Connections and Disposable Motors

### Project 4: Imaging system

- The solar panel damage is only a 3 cm by 0.5 cm strip of tape, so the camera needs enough detail to show it. The transect numbers are 2 inch signs.
  - Suggest: Put these sizes in the camera matrix as detail needed.
  - See: 2027 RANGER Competition Manual, p. 34, Task 2.1 Solar Panel Pit Stop; 2027 RANGER Competition Manual, p. 26, Task 1.1 The Seagrass Field Championship
- The task listing has imaging software work that nobody is assigned: the Task 2.3 hurricane tasks (plot eight points on mapping software, a labeled track, an AI generated predicted path).
  - Suggest: See the gaps in the review note.
  - See: 2027 RANGER Competition Manual, p. 38, Task 2.3 Video Review

### Project 6: Float electrical and mechanical

- Battery constraints are missing from the project: only NiMH or AGM is allowed (no LiPo, alkaline, or outdoor 12 V rechargeables), with a maximum fuse for each type, at most eight NiMH cells in series, and a fuse within 5 cm of the battery positive.
  - Suggest: Put ELEC-NRD-003 and ELEC-NRD-004 into the battery pack design question.
  - See: 2027 RANGER Competition Manual, p. 72, §3.3.1 Non-ROV Device Power Specifications
- A hole closed by a rubber stopper no longer counts as the main pressure relief method in 2027. Pop-off caps cannot be clamped or fastened.
  - Suggest: Add this to the pressure relief design question.
  - See: 2027 RANGER Competition Manual, p. 74, §3.3.1 Non-ROV Device Power Specifications
- The manual's wording for the 5 point 'Game Plan' score can be read as requiring a buoyancy engine, though a different mechanism still earns profile points.
  - Suggest: Ask MATE if a float without a buoyancy engine still earns the 5 points.
  - See: 2027 RANGER Competition Manual, p. 47, TASK 3: The Vertical Game: MATE Floats! 2027

### Project 7: Float sensors and data

- A failed send is not fatal: the float can keep doing profiles until it transmits, and the judge keeps the higher score for each item. Teams must tell the judge and show the data.
  - Suggest: Add this to the radio design question.
  - See: 2027 RANGER Competition Manual, p. 52, TASK 3: The Vertical Game: MATE Floats! 2027
- Units: depth in meters or centimeters, pressure in pascals or kilopascals, temperature in degrees Celsius.
  - Suggest: Add the required units to the packet format.
  - See: 2027 RANGER Competition Manual, p. 48, TASK 3: The Vertical Game: MATE Floats! 2027

### Project 8: Room organization and inventory

- Project 8 could also own the safety inspection and deck packing list: spare fuses in every size (MATE supplies none), a ruler for the fuse distance photo, an ammeter, and the printed documents the manual says to bring to the station (JSEA, explanation of program, loss of communication protocol).
  - Suggest: Consider adding a 'bring to the station' checklist to this project.
  - See: 2027 RANGER Competition Manual, p. 76, §3.3.3 Current

## Manual requirements that no pair owns

| Requirement | Points | Where in the manual | Closest pair |
|---|---|---|---|
| Task 1.2 mid-water species program (autonomous 20, manual 10, early explanation 5) | 25 | 2027 RANGER Competition Manual, p. 29 to 31, Task 1.2 | Project 4 says "or split off" |
| Task 2.3 hurricane tasks: eye position, mapping software plot, labeled track, AI predicted path | 20 | 2027 RANGER Competition Manual, p. 37 to 41, Task 2.3 | none |
| Task 2.4 autonomous docking (20 versus 10 manual) | 20 | 2027 RANGER Competition Manual, p. 41 to 43, Task 2.4 | Project 4 (camera), no software owner |
| Task 2.6 loss of communications: off switch, surfacing program, signal, protocol document | 30 | 2027 RANGER Competition Manual, p. 43 to 45, Task 2.6 | Project 5 mentions it, no software owner |
| Pilot controls, thruster mixing, PWM current limit, topside software | part of every task | 2027 RANGER Competition Manual, p. 76, §3.3.3 Current | Project 2 mentions the PWM cap only |
| Manipulators and mission tools for every prop (grabbers, a level-turning tool, a plug inserter) | most of the 350 | 2027 RANGER Competition Manual, p. 25 to 43, Tasks 1 to 2 | Project 1 lists tool mounts only |
| Technical documentation (25 pages) | 100 | 2027 RANGER Competition Manual, p. 96, §4.2 Technical Documentation | none |
| Engineering presentation (15 minutes plus 15 minutes of questions, no slides) | 100 | 2027 RANGER Competition Manual, p. 96 to 97, §4.3 Engineering Presentation | none |
| Marketing display (digital copy by May 20, printed 36 by 48 in) | 60 | 2027 RANGER Competition Manual, p. 98 to 100, §4.4 Marketing Display | none |
| Spec sheet, corporate responsibility | 20 + 20 | 2027 RANGER Competition Manual, p. 94 and p. 100, §4.1 and §4.5 | none |
| JSEA (required to run at the World Championship), company safety review (DOC-005), pre-inspection documents | 5 + 10 + 20 | 2027 RANGER Competition Manual, p. 57 to 64, §2.1 and §2.2 | none |
| Fluid power quiz (only if hydraulics or pneumatics are used) | gate | 2027 RANGER Competition Manual, p. 82, §3.6.8 Fluid Power Quiz, FLUID-013 | none |
| Deck operations: launch and recovery by hand, two float operators, demo team roles, size and weight line-up | scored per run | 2027 RANGER Competition Manual, p. 88 to 90, §3.2 Procedural | none |

## Recommendations (nothing is changed until you decide)

1. **Add a ninth project: controls, autonomy and mission tools.** It would own pilot software, the PWM current cap (Project 2's FLA depends on it), autonomous docking, the loss of communications protocol, the species program and the hurricane tasks, plus the manipulators. Project 4's software note already points that way.
2. **Make documentation a team job with named owners,** not a project. The manual itself suggests roles (CEO, CFO, regulatory affairs, R&D, systems engineering, marketing, ESG analyst): 2027 RANGER Competition Manual, p. 3, Think of Yourselves as Entrepreneurs. Each pair could write its own section of the 25 page technical document from its design brief.
3. **Give Project 8 the deck and inspection checklist** (spare fuses, ruler, ammeter, printed JSEA and documents, clear enclosures).
4. **Check the head count.** Eight projects need 16 students. Your doc covers an odd count by giving Project 8 three, but 14 students would leave one project without a pair.

## Possible errors in the manual itself (ask MATE)

- Task 1 is stated as 125 points, but its listed items add to 120. The three task totals add to the stated 350, so one Task 1 item may be listed 5 points low. See 2027 RANGER Competition Manual, p. 25, Task 1.
- The marketing display is 60 points on the scoring overview (2027 RANGER Competition Manual, p. 6, Scoring Overview), but the display section says each judge gives up to 50 (p. 99, §4.4 Marketing Display). The total rose from 745 to 805, which fits 60.
- The float's 5 point 'Game Plan' wording seems to require a buoyancy engine, though a different mechanism still earns profile points. See 2027 MATE Floats Preview Mission (RANGER/PIONEER), p. 3, Task 3.
