# Source for plans/plan-b.json: Plan B (the teacher's plan, 13 designs), the manual evidence behind each design, and what it leaves out.
# The scored items live once, in tasks.json; the plan only says which design is primary and which support each item.
# Run: python3 -I data/content/plans_src.py
exec(open(__file__.replace("plans_src.py","_lib.py")).read())
import copy
TASKS = {e["id"]: e for e in json.loads((HERE / "tasks.json").read_text())}
RULES = {e["id"]: e for e in json.loads((HERE / "rules.json").read_text())}
TBL = {e["id"]: e for e in json.loads((HERE / "tables.json").read_text())}
ITEMS = [e for e in TASKS.values() if e["kind"] == "item" and e.get("counts", True)]
P = lambda e: e["points"] * (2 if e.get("per_profile") else 1)
(HERE / "plans").mkdir(exist_ok=True)
def rc(*ids): return sum((copy.deepcopy(RULES[i]["cite"]) for i in ids), [])
def ic(*ids): return sum((copy.deepcopy(TASKS[i]["cite"]) for i in ids), [])
def tc(*ids): return sum((copy.deepcopy(TBL[i]["cite"]) for i in ids), [])

# ============================================================ the 13 designs (summary = the teacher's own words, scope = added detail)
B = [
 ("B1","ROV physical design","All components enumerated with rough sketches, including thrusters, cameras, computers, sensors, watertight hulls, and physical cables identified and located. General idea about the claw. What decisions are not yet made? BOM.","Owns the master BOM and the mass and volume budget. Selects and mounts ROV sensors (turbidity, depth, IMU) with B3. Sets net buoyancy so the ROV floats up when comms are cut.",["frame","rov-sensors","scoring"],"rov"),
 ("B2","Primary manipulator","Design and alternatives described, with pros and cons. BOM.","Designed against a prop table of every grip point (#386 U-bolts, 1/2-in PVC handles, rope), weight in water (up to 30 N), and insertion fit (2-in into 3-in, 1/2-in into 1-1/4 to 1-1/2-in).",["frame"],"rov"),
 ("B3","ROV electrical design","Must align with the physical design BOM.","Power path from the Anderson plug to every load, fuse and FLA, topside control box, onboard electronics, wiring for ROV sensors and cameras, one-page SID.",["wiring-sid","safety"],"rov"),
 ("B4","ROV software design","","Pilot controls and display, depth and heading hold, comms-loss detection and auto-surfacing, signaling the station, autonomous docking (AprilTag).",["wiring-sid","rov-sensors"],"rov"),
 ("B5","Float physical design","Includes all sensors.","Hull under 60 cm tall (antenna included) and 18 cm wide, buoyancy engine, pressure relief, sensor selection and mounting (depth, temperature, light).",["float-em"],"float"),
 ("B6","Float electrical design","","Battery pack (12 V, 5 A max), single fuse, FLA in waiting and buoyancy-change modes, internal wiring, float SID.",["float-em","wiring-sid"],"float"),
 ("B7","Float software design","","Depth control loop, readings every 0.5 m on ascent, data packets, radio to shore, graphing script.",["float-sensors"],"float"),
 ("B8","Vision/camera hardware and software","","Cameras, mounts, lights, video path, HDMI splitter, camera-to-task matrix. Docking bay camera if built (independent sensor).",["imaging"],"rov"),
 ("B9","Tactics","Help prioritize everything. Address last year's weaknesses, both technical and teamwork, and areas for improvement.","Keeps the points-priority list and scores practice runs against the rubric.",["scoring"],"team"),
 ("B10","Company and marketing","Treasurer and outreach, including funding. Plan scrimmages. Plan practice presentations. Plan, plan, plan.","Owns all competition documents and their deadlines: technical documentation, spec sheet, company safety review, JSEA, SID submissions, DOC-004, comms-loss protocol, species-program explanation.",["documentation","scoring"],"team"),
 ("B11","Dry-land analysis","Interesting vision software. Takes focus, but not difficult. Good learning.","Species-ID program, hurricane lat/long and mapping, seagrass grid comparison. Runs at the station during the demo.",["imaging","scoring"],"team"),
 ("B12","Specialty tools","","Rotary tool for the breaker handle and the three leveling tees; midwater catch tool for the dropped tool.",["frame","rov-sensors"],"rov"),
 ("B13","Connections and tether","Takes on things the other designs keep getting distracted by.","Connector schedule (every connection, both halves, wet or dry, rating), penetrators, tether build and length (14.1 m before slack), strain relief, labels.",["connectors-tether"],"rov"),
]
DESIGNS = []
for code, name, summary, scope, tags, veh in B:
    d = {"id": code, "kind": "design", "plan": "b", "code": code, "name": name, "scope": scope, "work": "laptop" if code == "B11" else "tbd", "depends_on": [], "tags": tags, "vehicle": veh, "no_cite": True}
    if summary: d["summary"] = summary
    DESIGNS.append(d)
ids = {d["id"] for d in DESIGNS}

GRAB = ["t1-1-collect","t1-1-plant","t1-1-cover","t1-1-trap-in","t1-1-trap-out","t1-3-node","t1-3-cover","t1-3-power","t1-3-sensor","t1-3-connect","t2-1-unplug","t2-1-remove","t2-1-install","t2-1-plug","t2-4-dock","t2-5-sgant","t2-5-link"]
MAP = {i: ("B2", ["B8"]) for i in GRAB}
MAP["t2-4-dock"] = ("B2", ["B8", "B4"], "B2 for the manual docking (10 points). B4 for the extra 10 points when docking is autonomous.")
MAP.update({"t1-1-turbidity": ("B1", ["B3"], "B1 selects and mounts the sensor; B3 wires it."),
  **{i: ("B12", ["B8"]) for i in ["t1-3-level","t2-1-breaker-off","t2-1-breaker-on","t2-2-secure","t2-2-return"]},
  "t1-1-transect": ("B8", []), "t2-1-identify": ("B8", []),
  "t2-6-protocol": ("B4", ["B10"], "B4 writes it; B10 submits it."), "t2-6-surface": ("B4", ["B1"], "B1 sets the net buoyancy for the 5 point option; B4 writes the programs for 10 and 20 points."), "t2-6-signal": ("B4", []), "t2-2-locate": ("B4", []),
  "t1-1-compare": ("B11", []), "t1-2-program": ("B11", ["B10"], "B10 submits the early explanation."), "t1-2-identify": ("B11", []),
  "t2-3-eye": ("B11", []), "t2-3-plot": ("B11", []), "t2-3-track": ("B11", []), "t2-3-ai": ("B11", []),
  "t3-plan": ("B5", ["B6", "B10"], "B5 designs and builds; B6 supplies the FLA and fuse; B10 submits DOC-004."), "t3-checkin": ("B7", []), "t3-profile": ("B5", []), "t3-send": ("B7", []),
  "t3-hold": ("B7", ["B5"]), "t3-readings": ("B7", ["B5"]), "t3-graph-temp": ("B7", []), "t3-graph-light": ("B7", []),
  "x-size": ("B1", []), "x-weight": ("B1", []), "x-org": ("B9", []),
  "x-review": ("B3", ["B10"], "B3 passes the inspection items; B10 owns the submissions."),
  "x-tech": ("B10", []), "x-pres": ("B10", []), "x-market": ("B10", []), "x-spec": ("B10", []),
  "x-jsea": ("B10", [], "B10 owns the JSEA (listed in its scope)."), "x-jsea-review": ("B10", [])})
OUT = list(DESIGNS)
for item_id, (prim, sup, *note) in MAP.items():
    assert item_id in TASKS and TASKS[item_id]["kind"] == "item", item_id
    assert prim in ids and all(x in ids for x in sup), item_id
    e = {"id": f"as-b-{item_id}", "kind": "assignment", "plan": "b", "item": item_id, "primary": prim, "supporting": list(sup), "tags": TASKS[item_id]["tags"], "vehicle": TASKS[item_id]["vehicle"], "no_cite": True}
    if note: e["note"] = note[0]
    OUT.append(e)
for i, (name, why) in enumerate([("Room organization and inventory", "Not assigned to a design in this plan."), ("Practice props", "Needed to test B2 and B12. Not assigned to a design in this plan.")]):
    OUT.append({"id": f"un-b-{i+1}", "kind": "unassigned", "plan": "b", "name": name, "note": why, "tags": ["room-inventory"], "vehicle": "team", "no_cite": True})

# ---- computed points per design, so every number in the evidence text is checked against the plan
def prim_pts(code): return sum(P(TASKS[i]) for i, v in MAP.items() if v[0] == code)
def prim_steps(code): return sum(1 for v in MAP.values() if v[0] == code)
PT = {c: prim_pts(c) for c in ids}
TOTAL = sum(P(e) for e in ITEMS); MAPPED = sum(PT.values())
assert (PT["B1"], PT["B2"], PT["B3"], PT["B4"], PT["B5"], PT["B6"], PT["B7"], PT["B8"], PT["B9"], PT["B10"], PT["B11"], PT["B12"], PT["B13"]) == (65, 125, 20, 35, 25, 0, 45, 15, 10, 295, 50, 45, 0), PT
assert (TOTAL, MAPPED) == (800, 730) and prim_steps("B2") == 17
n_elec = sum(1 for k in RULES if k.startswith("ELEC-") and not k.startswith(("ELEC-NRD", "ELEC-IS")))
n_nrd = sum(1 for k in RULES if k.startswith("ELEC-NRD")); n_conn = sum(1 for r in RULES.values() if "connectors-tether" in r["tags"])
assert (n_elec, n_nrd, n_conn) == (25, 7, 14), (n_elec, n_nrd, n_conn)

# ============================================================ evidence: what the manual says that bears on each design (facts, cited)
EV = {
 "B1": [
  ("Size and weight are worth 60 points: 30 for a total of length, width and height under 100 cm, and 30 for under 6 kg.", tc("tbl-size", "tbl-weight")),
  ("Hard limits: 90 cm on any one side and 22 kg. Every electronics housing must work to 6 m.", rc("MECH-002", "MECH-001")),
  ("Floating up on its own buoyancy when communications are cut is the 5 point option in Task 2.6.", ic("t2-6-surface")),
  ("Turbidity can be measured in place or from a sample brought up, and a removable independent sensor is left out of the weight.", [c(27,"Task 1.1 The Seagrass Field Championship",find="in situ"), c(22,"Size and Weight Restrictions",find="Any independent sensors if removable")])],
 "B2": [
  (f"{prim_steps('B2')} grab, carry, release and insert steps are first-listed here, worth {PT['B2']} points, more than any other design that builds hardware.", ic("t1-1-plant", "t1-3-node", "t2-1-install")),
  ("Crab traps, solar panels and the cargo payload are all carried by a #386 U-bolt, and the cargo payload may be carried by nothing else.", [c(28,"Task 1.1 The Seagrass Field Championship",find="#386 U-bolt"), c(35,"Task 2.1 Solar Panel Pit Stop",find="#386 U-bolt"), c(41,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="they cannot attach to any other")]),
  ("The heaviest prop is the pressure and tilt sensor, under 30 N in water. The node is under 20 N, and crab traps are under 15 N.", [c(32,"Task 1.3 Deep Sea Relay",find="less than 30 Newtons"), c(31,"Task 1.3 Deep Sea Relay",find="less than 20 Newtons"), c(28,"Task 1.1 The Seagrass Field Championship",find="less than 15 Newtons")]),
  ("The inserts are fixed sizes: the node's power connector is 2 inch into a 3 inch port, and the sensor and antenna links are half inch pipes into 1 and a half and 1 and a quarter inch ports.", [c(32,"Task 1.3 Deep Sea Relay",find="2-inch connector no longer in contact"), c(32,"Task 1.3 Deep Sea Relay",find="2 meters of"), c(43,"Task 2.5 Call in the Play",find="1 ¼-")])],
 "B3": [
  ("There are 25 ROV electrical rules (ELEC-001R to ELEC-025R), the largest group in the manual: 12 V from MATE (up to 14.8 V), 25 A, and one fuse within 30 cm of the plug.", rc("ELEC-002R", "ELEC-008R", "ELEC-009R")),
  ("The SID must be one page, CAD, and show the measured in-water FLA and fuse size.", rc("DOC-001")),
  (f"The initial safety and documentation review is worth {TASKS['x-review']['points']} points, and the safety and workmanship inspection is worth {TASKS['x-workmanship']['points']}.", ic("x-review", "x-workmanship")),
  ("Everything must stop within 5 seconds of losing the surface supply.", rc("ELEC-020R"))],
 "B4": [
  (f"Software decides {PT['B4']} points by itself (reaching the blue square 5, surfacing after losing communications 20, the protocol 5, the signal 5), plus the extra 10 for autonomous docking.", ic("t2-2-locate", "t2-6-surface", "t2-6-signal", "t2-4-dock")),
  ("For the 20 point surfacing the vehicle's own program must notice that communications are lost, and the crew is hands-free until it surfaces.", [c(44,"Task 2.6 Technical Difficulties",find="recognize that communications have been lost"), c(45,"Task 2.6 Technical Difficulties",find="completely hands free")]),
  ("Autonomous docking starts at the surface, and after the start the pilot must be hands-off.", [c(42,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="hands-off")])],
 "B5": [
  ("Task 3 is 70 points: two vertical profiles, and a buoyancy engine earns 10 per profile against 5 for another mechanism.", ic("task-3", "t3-profile")),
  ("The hull is under 60 cm tall including the antenna and under 18 cm wide, with no tether, rope or airline.", [c(53,"TASK 3: The Vertical Game: MATE Floats! 2027",find="less than 18 cm"), c(54,"TASK 3: The Vertical Game: MATE Floats! 2027",find="operate independently")]),
  ("Pressure relief is required: a pop-off cap with a seal of at least 2.5 cm, or an approved 15 PSI valve.", rc("ELEC-NRD-006"))],
 "B6": [
  (f"The float has its own {n_nrd} electrical rules (ELEC-NRD-001 to -007), separate from the ROV's {n_elec}: onboard batteries only, 12 V and 5 A at most, through one fuse.", rc("ELEC-NRD-001", "ELEC-NRD-004")),
  ("Only NiMH or AGM batteries are allowed, each type with its own maximum fuse.", rc("ELEC-NRD-003")),
  ("FLA is measured in waiting mode and in buoyancy-change mode, with a photo of the meter reading in the float document.", rc("ELEC-NRD-005") + [c(62,"2.2.1 Safety documentation requirements",find="buoyancy change mode")]),
  ("The float design document is 2 pages plus a one page SID.", rc("DOC-004"))],
 "B7": [
  (f"Float data steps are first-listed here, worth {PT['B7']} points: the check-in 5, then per profile the packets 5, the depth hold 5 and the readings 5, plus two graphs at 5 each.", ic("t3-checkin", "t3-send", "t3-hold", "t3-graph-temp")),
  ("Readings are taken every 0.5 m from 4.0 m to the surface, within 20 cm of each depth, with temperature within 2.0 C.", [c(50,"TASK 3: The Vertical Game: MATE Floats! 2027",find="MATE will supply a temperature readout")]),
  ("Graphs must be made on a computer, with depth on the Y axis, inside the 15 minute run.", ic("t3-graph-temp"))],
 "B8": [
  ("Cameras are required, and pilots lose points for looking at the pool. At most three live screens, plus three for data.", rc("CCC-004R", "CCC-005R")),
  ("Two scored steps depend on what the cameras can show the judge: the transect numbers (10) and the damaged panel (5).", ic("t1-1-transect", "t2-1-identify")),
  ("A company-built docking bay camera counts as an independent sensor with its own SID.", [c(42,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="inside a pipe 4-inches")]),
  ("An HDMI splitter at the station feeds the livestream without interrupting your own feed.", rc("ELEC-016R"))],
 "B9": [
  ("One demonstration holds 350 points across three tasks, in 15 minutes, and the best of two attempts counts.", [c(6,"Scoring Overview",find="350 points (max)"), c(6,"Time",find="5 minutes to set up"), c(5,"Part 1: Product Demonstration, Overview",find="two attempts at the")]),
  ("Doing the work autonomously doubles three scores: species identification 20 against 10, cargo docking 20 against 10, and surfacing after losing communications up to 20.", ic("t1-2-identify", "t2-4-dock", "t2-6-surface")),
  ("The 10 point organizational and operational effectiveness score covers teamwork, communication, project management and problem solving.", ic("x-org")),
  ("The biggest single steps are worth 20 points (the autonomous versions of species identification, docking and surfacing), then 15 (installing the solar panel, leveling the sensor, catching the tool before it touches the bottom).", ic("t1-2-identify", "t2-4-dock", "t2-6-surface", "t2-1-install", "t1-3-level", "t2-2-secure"))],
 "B10": [
  (f"Engineering and communication is 300 of the 805 points (37 percent). The manual itself says these parts are 40 percent of the overall score.", [c(6,"Scoring Overview",find="Marketing displays"), c(104,"Part 4: Engineering & Communication",find="40% of a company")]),
  (f"Documents and the presentation carry {PT['B10']} first-listed points here: technical documentation 100, engineering presentation 100, marketing display 60, spec sheet 20, and the JSEA 15.", ic("x-tech", "x-pres", "x-market", "x-spec", "x-jsea", "x-jsea-review")),
  ("Without a JSEA a company cannot run the product demonstration.", [c(57,"2.1 Jobsite Safety and Environment Analysis",find="without a JSEA will not be allowed")]),
  ("The technical documentation and presentation must be the team's own work, with no AI writing them.", [c(94,"Part 4: Engineering & Communication",find="must not use AI to write")]),
  ("Documents are due May 20, 2027 and the video May 15, 2027. The planner lists every deliverable with its date.", rc("DOC-011", "DOC-014"))],
 "B11": [
  (f"Dry-land analysis is {PT['B11']} points: species identification 25, the hurricane tasks 20, and the seagrass grid comparison 5.", ic("t1-2-identify", "t2-3-eye", "t1-1-compare")),
  ("The species program runs on a 45 second video MATE hands over at the start, and must be shown running on the whole video before time ends.", [c(29,"Task 1.2 Mid-water play by play",find="45 second .mp4"), c(30,"Task 1.2 Mid-water play by play",find="running on the entire video")]),
  ("The hurricane track is built on a computer with mapping software from eight data points, and includes an AI generated predicted path.", [c(38,"Task 2.3 Video Review",find="Google Earth, ArcGIS Earth"), c(41,"Task 2.3 Video Review",find="four estimated points")])],
 "B12": [
  (f"Three tool jobs are worth {PT['B12']} points: leveling the sensor 15, the breaker off and on 10, and catching and returning the dropped tool 20.", ic("t1-3-level", "t2-1-breaker-off", "t2-2-secure")),
  ("Leveling turns the tee on each of three legs, on the bottom, until the bubble is inside the 2 degree circle.", [c(32,"Task 1.3 Deep Sea Relay",find="bottom of the pool"), c(33,"Task 1.3 Deep Sea Relay",find="2o circle")]),
  ("The breaker handle rotates 90 degrees, and the plug and breaker must stay as set for the rest of the run.", [c(35,"Task 2.1 Solar Panel Pit Stop",find="rotate a handle 90"), c(36,"Task 2.1 Solar Panel Pit Stop",find="must remain on for the entire")]),
  ("The ROV waits on the bottom until the thrown tool hits the water. Catching it before it touches the bottom is 15 points, after is 5.", [c(37,"Task 2.2 Orbital Fumble Recovery",find="company member may throw the tool")])],
 "B13": [
  (f"{n_conn} rules in the manual are about connectors, sealing, strain relief and the tether. This design owns them, and has no steps of its own because the connection steps are scored under B2.", rc("ELEC-017R", "ELEC-024R", "ELEC-025R")),
  ("Wet connections must be truly sealed (tape alone fails), strain relief is needed at both ends, and connectors must be DC rated.", rc("ELEC-017R", "ELEC-024R", "ELEC-025R")),
  ("The tether must reach: 3 m to the pool edge, 3.1 m deep and 8 m to the farthest prop is 14.1 m before slack.", rc("MECH-003R")),
  ("Wires through the control box need strain and abrasion relief, and the lid must stay open if wires cross it.", rc("MECH-009", "MECH-010"))],
}
for code, lines in EV.items():
    assert code in ids
    for n, (text, cites) in enumerate(lines, 1):
        assert cites, f"{code} evidence {n} has no citation"
        OUT.append({"id": f"ev-{code}-{n}", "kind": "evidence", "plan": "b", "design": code, "text": text, "tags": next(d["tags"] for d in DESIGNS if d["id"] == code), "vehicle": next(d["vehicle"] for d in DESIGNS if d["id"] == code), "cite": cites})

# ============================================================ what this plan leaves out (facts, cited)
def gap(id, name, note, cites, points=None):
    e = {"id": f"gap-{id}", "kind": "gap", "plan": "b", "name": name, "note": note, "tags": ["scoring"], "vehicle": "team", "cite": cites}
    if points is not None: e["points"] = points
    OUT.append(e)
gap("workmanship", "Safety and workmanship inspection", "Not in any design. One workmanship inspection, 5 to 10 points lost per issue. B3 is the likely home.", ic("x-workmanship"), 50)
gap("csr", "Corporate responsibility", "Not in any design. An optional outreach document, so it may belong with B10.", ic("x-csr"), 20)
gap("fluid", "Fluid power quiz", "Only if hydraulics or pneumatics are used. It must be passed at 100 percent by April 30, 2027, or fluid power is not allowed.", rc("FLUID-013"))
gap("deck", "People and jobs on the pool deck", "At least 3 people run the ROV station and 2 run the float, with at most 8 on the deck. The ROV and float go in by hand. No design names these jobs.", rc("OPER-007", "MECH-004"))
gap("practice", "Practice time and the simulator", "MATE says a simulator of the 2027 tasks will be released in late winter or early spring 2027. Practice props and pool time are named only as unassigned.", [c(54,"Product Demonstration Resources",find="PaleBlue simulator access link")])
gap("rubrics", "Scoring rubrics not yet posted", "The rubrics for the technical documentation, presentation, marketing display and organizational score are due to be posted by March 1, 2027. Until then the previous year's rubrics are the guide.", [c(24,"Product Demonstration",find="posted by March 1, 2027")])
gap("regional", "Regional differences", "The manual says again and again that regional events can change tasks, timing, attempts, documents and equipment. No design checks the regional's own rules.", [c(5,"Part 1: Product Demonstration, Overview",find="Regional competitions may not include all three tasks")])

ids_all = [e["id"] for e in OUT]; assert len(ids_all) == len(set(ids_all))
(HERE / "plans" / "plan-b.json").write_text(json.dumps(OUT, indent=1, ensure_ascii=False) + "\n")
print("plans/plan-b.json", len(OUT), "items;", f"{MAPPED} of {TOTAL} points have a primary design ({round(100*MAPPED/TOTAL)} percent)")
left = [e for e in ITEMS if e["id"] not in MAP]
print("no design:", ", ".join(f'{e["name"]} ({e["points"]})' for e in left))
