# Source for decks.json: three slide decks built from the reviewed content (tasks, subsystems, what changed).
# Slides carry short text, speaker notes, and citations. Run: python3 -I data/content/decks_src.py
exec(open(__file__.replace("decks_src.py","_lib.py")).read())
import copy, itertools
def load(n): return json.loads((HERE / n).read_text())
TASKS = {e["id"]: e for e in load("tasks.json")}
RULES = {e["id"]: e for e in load("rules.json")}
CHG = {e["id"]: e for e in load("changes.json")}
TBL = {e["id"]: e for e in load("tables.json")}
def rc(rid): return copy.deepcopy(RULES[rid]["cite"])
def tc(tid): return copy.deepcopy(TBL[tid]["cite"])
def kc(cid): return copy.deepcopy(CHG[cid]["cite"])
def ic(iid): return copy.deepcopy(TASKS[iid]["cite"])
def dedupe(cites, limit=6):
    seen, out = set(), []
    for c0 in cites:
        key = (c0["doc"], c0["printed_page"], c0.get("rule"))
        if key in seen: continue
        seen.add(key); out.append(c0)
    return out[:limit]

class Deck:
    def __init__(self, id, title, desc): self.d = {"id": id, "title": title, "description": desc, "tags": ["scoring"], "vehicle": "team", "no_cite": True, "slides": []}; self.n = 0
    def slide(self, kind, title, bullets=None, rows=None, sub=None, notes="", cite=None, down=None):
        self.n += 1
        s = {"id": f'{self.d["id"]}-{self.n}', "kind": kind, "title": title, "notes": notes, "cite": dedupe(cite or [])}
        if sub: s["sub"] = sub
        if bullets: s["bullets"] = bullets
        if rows: s["rows"] = rows
        if down: s["down"] = down
        self.d["slides"].append(s); return s
def dn(deck, kind, title, bullets=None, rows=None, sub=None, notes="", cite=None, idx=[0]):
    idx[0] += 1
    s = {"id": f'{deck.d["id"]}-d{idx[0]}', "kind": kind, "title": title, "notes": notes, "cite": dedupe(cite or [])}
    if sub: s["sub"] = sub
    if bullets: s["bullets"] = bullets
    if rows: s["rows"] = rows
    return s
def pts(p, detail=None):
    return ("%+d" % p if p < 0 else str(p)) + (f" ({detail})" if detail else "")

DECKS = []
SEC = {"T1": "TASK 1: Zone Defense: Protecting the Pacific", "T2": "TASK 2: Zero-G Training Camp: From Sea to Space", "T3": "TASK 3: The Vertical Game: MATE Floats! 2027"}

# =========================================================================== DECK 1: tasks
d1 = Deck("tasks", "The 2027 tasks", "Three tasks, every step, the points, and what counts as success.")
SUBNAMES = {"1.1": "Task 1.1 Seagrass field", "1.2": "Task 1.2 Mid-water species", "1.3": "Task 1.3 Deep sea relay", "2.1": "Task 2.1 Solar panel pit stop",
            "2.2": "Task 2.2 Dropped tool recovery", "2.3": "Task 2.3 Hurricane tracking", "2.4": "Task 2.4 Cargo docking", "2.5": "Task 2.5 Antenna (SGANT)",
            "2.6": "Task 2.6 Loss of communications", "3": "Task 3 The float"}
def subdown(task_no, chunk=None):
    its = [e for e in TASKS.values() if e["kind"] == "item" and e["task"] == task_no]
    if chunk: its = its[chunk[0]:chunk[1]]
    return dn(d1, "bullets", SUBNAMES.get(task_no, "Scored outside the tasks") + (" (more)" if chunk and chunk[0] else ""),
              bullets=[f'{pts(e["points"], e.get("points_detail"))} points: {e["name"].split(": ",1)[-1]}' for e in its],
              notes="\n".join(f'{e["name"]}: {e["success"]}' + (f' Prop: {e["props"]}.' if e.get("props") else "") for e in its),
              cite=sum((copy.deepcopy(e["cite"]) for e in its), []))
d1.slide("title", "The 2027 tasks", sub="Three tasks, 350 points, 15 minutes", cite=tc("tbl-points"),
         notes="Use the arrow keys. Right and left move through the main slides. Down opens the detail slides under a task. Press N for notes and F for full screen. Every slide names the page of the manual to read.")
d1.slide("bullets", "How a run works",
         bullets=["One demonstration, three tasks, two attempts: the best one counts", "5 minutes to set up, 15 to work, 5 to break down", "A time bonus only if everything is done and you touch the ROV", "The float runs separately, in the diving well"],
         notes="At the World Championship the float is run by two extra students at its own station. Regionals can change the attempts, timing and which tasks are included, so check your regional's website.",
         cite=[c(5,"Part 1: Product Demonstration, Overview",find="two attempts at the"), c(6,"Time",find="5 minutes to set up"), c(7,"Time Bonus",find="physically touch your vehicle"), c(5,"Part 1: Product Demonstration, Overview",find="diving well")])
d1.slide("bullets", "Task 1: Zone Defense",
         bullets=["Seagrass: collect, survey, plant, compare, turbidity, crab traps", "Mid-water species program", "Deep sea relay: node, generator, sensor", "Listed total 125 points"],
         sub="Protecting the Pacific",
         notes="Task 1 can be done in any order. The manual lists the total as 125 points, but the steps add up to 120. The three task totals add to the stated 350, so one step may be listed 5 points low. Ask MATE or check the rulings.",
         cite=ic("task-1") + ic("t1-1-collect"),
         down=[subdown("1.1"), subdown("1.2"), subdown("1.3")])
d1.slide("bullets", "Task 2: Zero-G Training Camp",
         bullets=["Solar panel swap: 45", "Dropped tool: 25", "Hurricane track: 20", "Cargo docking: 20", "Antenna: 15", "Loss of communications: 30"],
         sub="From sea to space, 155 points",
         notes="Task 2 parts can be done in any order, but the steps inside the solar panel swap (2.1) must be done in order. You can pause 2.1 and come back.",
         cite=ic("task-2") + ic("t2-1-install"),
         down=[subdown(n) for n in ("2.1", "2.2", "2.3", "2.4", "2.5", "2.6")])
d1.slide("bullets", "Task 3: The float",
         bullets=["Build a vertical profiling float", "Two profiles: down to 4.0 m and back up", "Hold 2.0 m for 30 seconds", "Temperature and light every 0.5 m on the way up", "Send the data and graph it"],
         sub="MATE Floats!, 70 points",
         notes="Two extra students run the float station. If you have no float or it never sends data, you can graph MATE's data for 5 points each, but you lose the points for sending packets, taking readings and graphing your own data.",
         cite=ic("task-3") + ic("t3-profile"),
         down=[subdown("3", (0, 5)), subdown("3", (5, 10))])
d1.slide("bullets", "Autonomy pays",
         bullets=["Species program: 20 autonomous, 10 manual", "Cargo docking: 20 autonomous, 10 manual", "Surfacing after losing communications: 20, 10 or 5", "Plan the software early"],
         notes="Three tasks reward software. Species identification and docking are worth double when your program does the work with no one at the controls. Loss of communications pays 20 for fully autonomous surfacing, 10 for a program started before communications are cut, and 5 for floating up on buoyancy alone.",
         cite=ic("t1-2-identify") + ic("t2-4-dock") + ic("t2-6-surface"))
d1.slide("bullets", "Points outside the tasks",
         bullets=["Size and weight: up to 60 (30 + 30)", "Organizational effectiveness: up to 10", "JSEA shown at the station: 5", "Penalties: diver assist, tether pulling, outside help"],
         notes="Size and weight are measured before each run at the World Championship. The JSEA is also required to run at all. Diver assists cost 5 points each. After a warning, tether pulling and talking directions to the pilot cost 5 points each time.",
         cite=ic("x-size") + ic("x-org") + ic("x-jsea") + [c(90,"Part 3: Competition Rules, 3.2 Procedural",find="each diver assist will incur")])
d1.slide("bullets", "Read the manual page",
         bullets=[{"text": "Tasks and points table", "to": "/tasks"}, {"text": "Search every rule and question", "to": "/"}, {"text": "What changed from 2026", "to": "/changes"}],
         notes="These slides are a guide. The manual is the authority. Look up the exact wording, pictures and dimensions on the page cited at the bottom of each slide.",
         cite=tc("tbl-task-points"))
DECKS.append(d1.d)

# =========================================================================== DECK 2: subsystems
d2 = Deck("subsystems", "The subsystems", "The ROV by subsystem, then the float: key numbers and every rule.")
def rule_down(deck, tag, vehicle, per=3):
    rs = [r for r in RULES.values() if tag in r["tags"] and r["vehicle"] in (vehicle, "team")]
    out = []
    for i in range(0, len(rs), per):
        chunk = rs[i:i + per]
        out.append(dn(deck, "bullets", f'Every rule ({i // per + 1} of {-(-len(rs) // per)})', bullets=[f'{r["id"]}: {r["title"]}' for r in chunk],
                      notes="\n".join(f'{r["id"]} {r["title"]}: {r["summary"]}' for r in chunk), cite=sum((copy.deepcopy(r["cite"]) for r in chunk), [])))
    return out
def topic(deck, label, sub, tag, vehicle, bullets, notes, cite):
    deck.slide("bullets", label, sub=sub, bullets=bullets, notes=notes, cite=cite, down=rule_down(deck, tag, vehicle))
d2.slide("title", "The subsystems", sub="ROV: frame, power, connectors, imaging, sensors. Float: hull and data.", cite=tc("tbl-stations"),
         notes="Each subsystem has a main slide with the numbers that matter. Press the down arrow for every rule that touches it. The same eight pair projects map onto these slides.")
d2.slide("section", "The ROV", sub="Five subsystems", notes="Frame, power and wiring, connectors and tether, imaging, and sensors.", cite=tc("tbl-stations"))
topic(d2, "Frame and buoyancy", "Projects 1", "frame", "rov",
      ["90 cm on any side, 22 kg at most", "Under 100 cm total: +30. Under 6 kg: +30", "Housings rated to 6 m", "Guards: openings under 12.5 mm", "Launch by hand only"],
      "Everything attached is measured, including tools and any basket. A tether mounted rigidly to the frame counts toward size, a flexible mesh grip does not. Thruster guards must extend at least 2 mm past the propeller. No hand powered lifts or levers.",
      rc("MECH-002") + tc("tbl-size") + rc("MECH-001") + rc("MECH-006") + rc("MECH-004"))
topic(d2, "Power and the SID", "Project 2", "wiring-sid", "rov",
      ["12 V nominal, up to 14.8 V. Never boost", "25 A maximum, ATO or MINI blade fuse", "Fuse within 30 cm of the Anderson plug", "Fuse size comes from measured in-water FLA", "SID: one page, CAD, FLA and fuse shown", "Stops in under 5 seconds if power is lost"],
      "Measure FLA with the ROV in water at full down and full forward, and photograph the meter. Do not add up individual currents. Put the fuse before any E-stop or control box. The SID is a block diagram with a standard fuse symbol.",
      rc("ELEC-002R") + rc("ELEC-008R") + rc("ELEC-009R") + tc("tbl-fuse-rov") + rc("DOC-001") + rc("ELEC-020R"))
topic(d2, "Connectors and tether", "Project 3", "connectors-tether", "rov",
      ["Tether: 3 m + 3.1 m + 8 m = 14.1 m, plus slack", "Strain relief at both ends", "Abrasion relief where wires enter the box", "Seal every wet connection: tape alone fails", "DC-rated connectors only for DC", "A lid support if wires cross the lid"],
      "The three distances are the station to the pool edge, the pool depth, and the farthest prop from the side. Tape, glue and zip ties are not acceptable strain relief. Brushless motors must be waterproof with proof.",
      rc("MECH-003R") + rc("ELEC-024R") + rc("MECH-009") + rc("ELEC-017R") + rc("ELEC-025R") + rc("MECH-010"))
topic(d2, "Imaging", "Project 4", "imaging", "rov",
      ["Cameras are required. Looking at the pool costs points", "USB cameras: powered extender, never straight into a laptop", "At most 3 live screens, plus 3 for data", "HDMI splitter for the livestream", "Cameras hard mounted to the frame", "Own docking camera: opaque pipe 4 in or less"],
      "A camera that floats free of the frame is not allowed. Glass faced monitors are not allowed on the deck. The docking camera counts as an independent sensor, so it needs surface power and its own SID. The mid-water program and the grid comparison also depend on video.",
      rc("CCC-004R") + rc("CCC-005R") + rc("ELEC-016R") + rc("OPER-001") + [c(42,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="inside a pipe 4-inches")])
topic(d2, "ROV sensors", "Project 5", "rov-sensors", "rov",
      ["Turbidity: report NTU and the level", "ZERO under 5, LOW to 40, MEDIUM to 500, HIGH over 500", "Level the sensor: bubble inside 2 degrees, on the bottom", "Independent sensor: surface power, 12 V, 3 A, 3 A fuse, own SID", "Students calibrate. MATE has a sample on deck"],
      "Turbidity can be measured in place or on the surface from a returned sample. Convert to NTU if your sensor uses another unit. Leveling is worth 15 points and must be done on the bottom of the pool.",
      tc("tbl-turbidity") + ic("t1-3-level") + rc("ELEC-IS-001") + rc("ELEC-IS-004") + rc("OPER-008"))
d2.slide("section", "The float", sub="Hull, engine, electrical, sensors and data", notes="Two subsystems, both feeding one document: the two page float design document (DOC-004) and its SID.", cite=ic("task-3"))
topic(d2, "Float: hull, engine and electrical", "Projects 6", "float-em", "float",
      ["Under 60 cm tall, under 18 cm wide", "12 V and 5 A at most, through one fuse", "NiMH or AGM batteries only", "Pressure relief: pop-off cap or a 15 PSI valve", "Buoyancy engine: 10 points a profile, other 5", "No tether, rope or airline"],
      "The fuse is 5 A at most and within 5 cm of the battery positive. Pop-off caps cannot be clamped, and a rubber stopper is only a backup. A valve's specs go to MATE by May 1, 2027 or 2 weeks before your regional. Thrusters are allowed but cameras are not.",
      tc("tbl-float-depths") + rc("ELEC-NRD-001") + rc("ELEC-NRD-003") + rc("ELEC-NRD-006") + ic("t3-profile") + [c(54,"TASK 3: The Vertical Game: MATE Floats! 2027",find="operate independently")])
topic(d2, "Float: sensors and data", "Project 7", "float-sensors", "float",
      ["Hold 2.0 m (within 33 cm) for 30 seconds", "Readings every 0.5 m, from 4.0 m to the surface", "Temperature within 2.0 C. Any light sensor, with units", "At least 10 packets. Seven in a row at depth", "Graph temperature and light against depth in the 15 minutes"],
      "Each packet has the company number, time, pressure or depth, temperature and light. The top of the float is what must hold depth, so report any sensor offset. If the first send fails the float can keep doing profiles until it transmits, and you show the judge the data that earns the extra points.",
      tc("tbl-float-depths") + ic("t3-readings") + ic("t3-send") + ic("t3-graph-temp"))
d2.slide("bullets", "Find your rules",
         bullets=[{"text": "Browse by subsystem", "to": "/rov"}, {"text": "The float", "to": "/float"}, {"text": "Pair projects", "to": "/projects"}, {"text": "Every rule", "to": "/rules"}],
         notes="The ROV, float and team pages group the same rules, Q&As, tasks and tables by subsystem. Each pair project page lists the rules that bind it.", cite=tc("tbl-stations"))
DECKS.append(d2.d)

# =========================================================================== DECK 3: what changed
d3 = Deck("changes", "What changed, 2026 to 2027", "The big shifts and the rule changes, with the old and new numbers.")
def row(cid, label=None, old=None, new=None):
    e = CHG[cid]; return [label or e["title"], old or e.get("old") or "No rule", new or e.get("new") or e["summary"]]
def detail(cid, label=None, old=None, new=None):
    e = CHG[cid]
    return dn(d3, "oldnew", label or e["title"], rows=[row(cid, label or "Then and now", old, new)], notes=e["summary"], cite=kc(cid))
def change_slide(title, cids, sub=None, notes="", labels=None):
    labels = labels or {}
    d3.slide("oldnew", title, sub=sub, rows=[row(c0, *labels.get(c0, ())) for c0 in cids], notes=notes,
             cite=sum((kc(c0) for c0 in cids), []), down=[detail(c0, *labels.get(c0, ())) for c0 in cids])
d3.slide("title", "What changed, 2026 to 2027", sub="Venue, scoring, limits, wiring, float and documents", cite=kc("chg-total"),
         notes="This deck compares the 2026 and 2027 RANGER manuals directly. MATE sometimes labels carried-over text 'Note for 2027', so the labels alone are not a reliable guide. The down arrow opens the detail for each change.")
change_slide("The big shift", ["chg-venue", "chg-attempts", "chg-task-count", "chg-total"], sub="2026 then 2027",
             notes="2026 was held in Newfoundland across an ice tank, a wave tank and a flume tank, with one attempt per task. 2027 is one pool venue with two attempts. The total goes from 745 to 805 points.",
             labels={"chg-venue": ("Venue", "Three venues: ice, wave, flume tanks", "One pool; float in the diving well"), "chg-attempts": ("Attempts", "One per task", "Two, best counts"),
                     "chg-task-count": ("Tasks", "Four plus a sonar bonus", "Three"), "chg-total": ("Total points", "745", "805")})
change_slide("Scoring", ["chg-size-weight", "chg-marketing-points", "chg-task-points", "chg-measure-timing"], sub="Size now counts",
             notes="Size is new. The best size and weight tiers are under 100 cm and under 6 kg. The marketing display is 60 on the overview but the display section still says 50 per judge, so check the rubric.",
             labels={"chg-size-weight": ("Size and weight", "Weight only: 10 points", "Size 30 plus weight 30"), "chg-marketing-points": ("Marketing display", "50", "60"),
                     "chg-task-points": ("Task totals", "85, 135, 60, 70", "125, 155, 70"), "chg-measure-timing": ("Measured", "During the safety inspection", "Before each run")})
d3.slide("oldnew", "Limits", sub="Smaller and shallower", rows=[
    row("chg-MECH-002", "Weight limit", "25 kg", "22 kg, and 90 cm on any side"), row("chg-MECH-001", "Housing depth", "5 m", "6 m"),
    row("chg-MECH-003R", "Pool depth for the tether", "4 m", "3.1 m"), row("chg-OPER-006", "Water level", "Up to 30 cm below the deck", "Level with the deck"), row("chg-float-size", "Float height", "Under 1 m", "Under 60 cm")],
    notes="Add the new tether distances yourself: 3 m station to edge, 3.1 m depth and 8 m to the farthest prop make 14.1 m before slack. The 90 cm side limit is new, and smaller ROVs now score extra.",
    cite=kc("chg-MECH-002") + kc("chg-MECH-001") + kc("chg-MECH-003R") + kc("chg-OPER-006") + kc("chg-float-size"),
    down=[detail("chg-MECH-002", "Weight and size limit"), detail("chg-MECH-001", "Housing depth"), detail("chg-MECH-003R", "Tether math"), detail("chg-OPER-006", "Water level"), detail("chg-OPER-002", "Water conditions"), detail("chg-float-size", "Float height")])
d3.slide("oldnew", "New rules for the ROV", sub="Launch, control box, video", rows=[
    ["Launch and recovery", "Lifts and levers allowed", "By hand only"], ["Control box wires", "No rule", "Strain and abrasion relief"], ["Control box lid", "No rule", "A solid support keeps it open"],
    row("chg-ELEC-016R", "Livestream", "No splitter", "HDMI splitter at the station")],
    notes="MECH-009 and MECH-010 are new rule IDs, so they are new in 2027 even though strain relief itself was already expected in 2026.",
    cite=kc("chg-MECH-004") + kc("chg-MECH-009") + kc("chg-MECH-010") + kc("chg-ELEC-016R"),
    down=[detail("chg-MECH-004", "Launch and recovery"), dn(d3, "oldnew", "Control box rules", rows=[["MECH-009", "No rule", "Strain relief and abrasion relief on wires through the box"], ["MECH-010", "No rule", "A solid mechanism keeps the lid open if wires cross it"]], notes=CHG["chg-MECH-009"]["summary"] + " " + CHG["chg-MECH-010"]["summary"], cite=kc("chg-MECH-009") + kc("chg-MECH-010")),
          detail("chg-ELEC-016R", "HDMI splitter")])
d3.slide("oldnew", "Power and sensors", sub="Wiring-side changes", rows=[
    row("chg-ELEC-011R", "Power supply distance", "Up to 3 m away", "Up to 2 m away"), row("chg-ELEC-008R", "SID without FLA", "Fails inspection", "Loses points; add a meter photo"),
    row("chg-ELEC-IS-002", "Independent sensor power", "MATE 12 V allowed", "MATE 12 V at every station"), row("chg-ELEC-IS-003", "Docking station", "Sensor only", "A camera is allowed")],
    notes="The FLA fuse method itself is the same as 2026. What changed is the meter photo and the penalty for a SID without the FLA. A power supply trip is now treated as a fault in your ROV.",
    cite=kc("chg-ELEC-011R") + kc("chg-ELEC-008R") + kc("chg-ELEC-IS-002") + kc("chg-ELEC-IS-003"),
    down=[detail("chg-ELEC-011R", "Power supply distance"), detail("chg-ELEC-008R", "FLA and the SID"), detail("chg-ELEC-IS-002", "Independent sensor power"), detail("chg-ELEC-IS-003", "Docking station camera")])
change_slide("The float", ["chg-float-mission", "chg-ELEC-NRD-004", "chg-ELEC-NRD-006", "chg-DOC-004"], sub="Rules and the mission",
             notes="Float batteries were already NiMH or AGM only in 2026. The series limit now names NiMH, relief valves are allowed, and a rubber stopper is only a backup. The float document gains three required items.",
             labels={"chg-float-mission": ("Mission", "Under ice, hold 2.5 m, data after recovery", "Hold 2.0 m for 30 s, readings every 0.5 m, data at the surface"), "chg-ELEC-NRD-004": ("Series limit", "Eight alkaline cells", "Eight 1.2 V NiMH cells"),
                     "chg-ELEC-NRD-006": ("Pressure relief", "Stopper hole; valves not accepted", "Pop-off cap or 15 PSI valve; stopper is a backup"), "chg-DOC-004": ("Float document", "No sensor or relief descriptions", "Meter photo, relief method, sensors")})
d3.slide("oldnew", "Lasers and fluid power", rows=[
    row("chg-lasers", "Lasers", "Allowed with ten rules", "Not permitted"), row("chg-FLUID-008", "Compressors", "Part of inspection", "Regionals only; MATE air at Worlds"),
    row("chg-FLUID-010", "Pressurized enclosures", "Electronics housing", "Any enclosure"), row("chg-FLUID-012", "Custom accumulator", "Specified pressures", "2.5 times working pressure"), row("chg-CCC-003", "Pre-pressurized cylinder", "Allowed", "Not listed")],
    notes="All ten laser rules are gone. If you use air at the World Championship, plan an air hose of at least 2 m and use MATE's supply.",
    cite=kc("chg-lasers") + kc("chg-FLUID-008") + kc("chg-FLUID-010") + kc("chg-FLUID-012") + kc("chg-CCC-003"),
    down=[detail("chg-lasers", "Lasers"), detail("chg-FLUID-008", "Compressors"), detail("chg-FLUID-010", "Pressurized enclosures"), detail("chg-FLUID-012", "Accumulators"), detail("chg-CCC-003", "Pumps and cylinders")])
d3.slide("oldnew", "Safety and documents", rows=[
    row("chg-inspection", "Safety inspection", "Two parts; pass by end of day one", "One inspection; pass before opening ceremonies"), row("chg-checkin-dates", "First inspection", "June 23 or 24", "June 22 or 23"),
    row("chg-pfd", "Life jackets", "Required", "Not required"), row("chg-DOC-009", "Corporate responsibility", "Many files, 2 MB each", "One PDF, up to 8 MB"), row("chg-DOC-011", "Documents due", "May 21", "May 20"), row("chg-ai-note", "AI in documents", "Should not use AI", "Must not use AI")],
    notes="The video deadline is May 15 in both years. The AI note is firmer in 2027 and still allows describing how you used AI as a learning tool during the build.",
    cite=kc("chg-inspection") + kc("chg-checkin-dates") + kc("chg-pfd") + kc("chg-DOC-009") + kc("chg-DOC-011") + kc("chg-ai-note"),
    down=[detail("chg-inspection", "Safety inspection"), detail("chg-checkin-dates", "Check-in dates"), detail("chg-pfd", "Life jackets"), detail("chg-DOC-005", "Company safety review"), detail("chg-DOC-009", "Corporate responsibility file"), detail("chg-DOC-010", "Team ID"), detail("chg-DOC-011", "Due date"), detail("chg-ai-note", "AI note")])
d3.slide("bullets", "Task themes", sub="New every year", bullets=["Task 1: corals in cold water to seagrass and a seafloor sensor network", "Task 2: SmartAtlantic to space station repairs", "Task 3: oil platform gone; the float is Task 3", "Sonar bonus mission is gone"],
         notes="Task themes change every year. The point totals and the steps are on the Tasks deck.",
         cite=kc("chg-themes-t1") + kc("chg-themes-t2") + kc("chg-themes-t3"),
         down=[dn(d3, "oldnew", CHG[k]["title"], rows=[["Theme", CHG[k]["old"], CHG[k]["new"]]], notes=CHG[k]["summary"], cite=kc(k)) for k in ("chg-themes-t1", "chg-themes-t2", "chg-themes-t3", "chg-bonus-mission")])
d3.slide("bullets", "What stayed the same", bullets=["The FLA fuse method and FLA on the SID", "Fuse within 30 cm of the Anderson plug", "Attached Powerpoles, IP-30 covers in the box", "NiMH or AGM only in the float", "25 page technical document, JSEA, video due May 15"],
         notes="All of these carried over from 2026 unchanged, even where the 2027 manual labels them 'Note for 2027'. Do not treat them as new.",
         cite=kc("chg-ELEC-009R") + kc("chg-ELEC-022R") + kc("chg-ELEC-NRD-003") + kc("chg-docs-same") + kc("chg-DOC-014"))
d3.slide("bullets", "Careful with 'Note for 2027'", bullets=["MATE labels carried-over text too", "Compare to 2026 before calling it new", "The What Changed page does that for you"],
         notes="Examples of text the manual labels as a 2027 note that was already in 2026: the FLA method, the 30 cm fuse rule, the attached Powerpole halves, and the IP-30 covers.",
         cite=kc("chg-ELEC-009R") + kc("chg-ELEC-022R"))
d3.slide("bullets", "See every change", bullets=[{"text": "What changed, rule by rule", "to": "/changes"}, {"text": "The tasks deck", "to": "/slides/tasks"}, {"text": "The subsystems deck", "to": "/slides/subsystems"}], notes="The What Changed page lists every rule ID with its status.", cite=kc("chg-total"))
DECKS.append(d3.d)

# =========================================================================== DECK 4: Plan B (the teacher's plan), built from plans/plan-b.json
PB = json.loads((HERE / "plans" / "plan-b.json").read_text())
PBD = [e for e in PB if e["kind"] == "design"]; ic4 = lambda *ids: sum((ic(x) for x in ids), [])
PBA = {e["item"]: e for e in PB if e["kind"] == "assignment"}; PBE = [e for e in PB if e["kind"] == "evidence"]; PBG = [e for e in PB if e["kind"] == "gap"]
d4 = Deck("planb", "Plan B: the work in 13 designs", "How the work divides, what the manual says about each design, and what the plan leaves out.")
ITEMS4 = [e for e in TASKS.values() if e["kind"] == "item" and e.get("counts", True)]
P4 = lambda e: e["points"] * (2 if e.get("per_profile") else 1)
TOTAL4 = sum(P4(e) for e in ITEMS4)
def prim(code): return [e for e in ITEMS4 if PBA.get(e["id"], {}).get("primary") == code]
PTS = {d["code"]: sum(P4(e) for e in prim(d["code"])) for d in PBD}
MAPPED4 = sum(PTS.values()); ENG = sum(P4(TASKS[i]) for i in ("x-tech", "x-pres", "x-market", "x-spec", "x-csr"))
assert (TOTAL4, MAPPED4, ENG) == (800, 730, 300), (TOTAL4, MAPPED4, ENG)
def design_slide(code):
    d = next(x for x in PBD if x["code"] == code); steps = sorted(prim(code), key=lambda e: -P4(e)); ev = [e for e in PBE if e["design"] == code]
    bullets = [f"{PTS[code]} points first-listed, in {len(steps)} step{'s' if len(steps) != 1 else ''}" if steps else "Supports other designs; no steps of its own"]
    bullets += [f'{P4(e)}: {e["name"].split(": ", 1)[-1]}' for e in steps[:3]]
    notes = (("Summary: " + d["summary"] + "\n") if d.get("summary") else "") + "Scope: " + d["scope"]
    cites = sum((copy.deepcopy(e["cite"]) for e in steps[:2]), []) or copy.deepcopy(ev[0]["cite"])
    down = [dn(d4, "bullets", f'{code}: what the manual says ({i + 1} of {len(ev)})', bullets=[e["text"]], cite=copy.deepcopy(e["cite"])) for i, e in enumerate(ev)]
    d4.slide("bullets", f'{code} {d["name"]}', sub="Plan B", bullets=bullets, notes=notes, cite=cites, down=down)
d4.slide("title", "Plan B: the work in 13 designs", sub="How the work divides, and what the manual says about each part", cite=tc("tbl-points"),
         notes="One view of the work, for thinking and presenting. The points, weights and sizes come from the 2027 manual. How the steps are grouped into designs is a judgment, not a rule of the manual. Press the down arrow on a design to see what the manual says about it.")
d4.slide("bullets", "At a glance", bullets=["13 designs", f"{MAPPED4} of {TOTAL4} itemized points sit with a first-listed design", f"{ENG} of 805 points are engineering and communication", "70 points have no design yet"],
         notes="The itemized points add to 800 against the manual's stated 805. The whole 5 point gap is in Task 1, whose steps add to 120 against a stated 125. The 70 points with no design are the workmanship inspection (50) and corporate responsibility (20).",
         cite=tc("tbl-points") + ic4("x-workmanship", "x-csr"))
d4.slide("bullets", "The shape of it", bullets=["ROV: physical, electrical, software", "Float: physical, electrical, software", "Cameras, tools and connections", "Tactics, company and marketing, dry-land analysis"],
         notes="Plan B splits the ROV and the float each into physical, electrical and software designs, then adds designs for vision, specialty tools and connections, and three that cover the team side: tactics, company and marketing, and dry-land analysis.",
         cite=tc("tbl-stations"))
d4.slide("section", "The ROV", sub="B1 to B4", notes="Physical design and BOM, the primary manipulator, electrical design, and software.", cite=tc("tbl-stations"))
for code in ("B1", "B2", "B3", "B4"): design_slide(code)
d4.slide("section", "The float", sub="B5 to B7", notes="Physical, electrical and software, feeding one float document.", cite=ic4("task-3"))
for code in ("B5", "B6", "B7"): design_slide(code)
d4.slide("section", "Cameras, tools and connections", sub="B8, B12, B13", notes="The pieces the ROV designs keep needing: what the cameras can show, the tools for the breaker, the leveling tees and the dropped tool, and every connection.", cite=tc("tbl-stations"))
for code in ("B8", "B12", "B13"): design_slide(code)
d4.slide("section", "The team side", sub="B9 to B11", notes="Tactics, company and marketing, and the dry-land analysis software.", cite=tc("tbl-points"))
for code in ("B9", "B10", "B11"): design_slide(code)
bars = sorted(PBD, key=lambda x: -PTS[x["code"]])
d4.slide("bullets", "Where the points fall", sub="First-listed points by design", bullets=[f'{PTS[x["code"]]}: {x["code"]} {x["name"]}' for x in bars[:6]] + ["The rest are smaller, or support others"],
         notes="Counts each step once, under the design listed first. B6 and B13 have no steps of their own, because the float battery work is scored under B5 and B7, and the connection steps are scored under B2. " + "; ".join(f'{x["code"]} {PTS[x["code"]]}' for x in bars),
         cite=tc("tbl-points") + ic4("x-tech", "x-pres"))
top = sorted(ITEMS4, key=lambda e: (-P4(e), e["name"]))[:6]
d4.slide("bullets", "The biggest steps", sub="From the manual's own point values", bullets=[f'{P4(e)}: {e["name"].split(": ", 1)[-1]}' for e in top],
         notes="Autonomy doubles three of these: species identification, cargo docking and surfacing after losing communications are worth 20 when the program does the work and 10 or less when done by hand.", cite=sum((copy.deepcopy(e["cite"]) for e in top[:3]), []))
d4.slide("bullets", "What this plan leaves out", sub="A list to think with", bullets=["Workmanship inspection: 50 points", "Corporate responsibility: 20 points", "Room organization and practice props", "Fluid power quiz, deck jobs, simulator, rubrics, regional rules"],
         notes="; ".join(g["name"] + ": " + g["note"] for g in PBG), cite=copy.deepcopy(PBG[0]["cite"]) + copy.deepcopy(PBG[1]["cite"]),
         down=[dn(d4, "bullets", g["name"], bullets=[g["note"]], cite=copy.deepcopy(g["cite"])) for g in PBG])
d4.slide("bullets", "Try it with your numbers", bullets=[{"text": "Plan the work: people, hours, who does what", "to": "/plan"}, {"text": "Plan B in full", "to": "/plans/b"}, {"text": "Tasks and points", "to": "/tasks"}],
         notes="The planner takes the team's own size and hours and the students' own estimates. Nothing is saved, and the plan lives in the page address.", cite=tc("tbl-task-points"))
DECKS.append(d4.d)
write("decks.json", DECKS)
