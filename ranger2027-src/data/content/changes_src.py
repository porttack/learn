# Source for changes.json: 2026 vs 2027 by rule ID, plus non-rule changes. Run: python3 -I data/content/changes_src.py
exec(open(__file__.replace("changes_src.py","_lib.py")).read())
import re
EXT = HERE.parent / "extracted"
HEAD = re.compile(r"^(\d\.\d+(?:\.\d+)?)\s+([A-Z][^.]{2,80})$")
def pretty(t): return t.title().replace("Rov","ROV").replace("Sid","SID") if t.isupper() else t
def load(doc):
    pages = json.loads((EXT / f"{doc}.pages.json").read_text())
    rules = {r["id"]: r for r in json.loads((EXT / f"{doc}.rules.json").read_text())}
    sect, cur = {}, None
    for p in pages:
        for ln in p["text"].splitlines():
            s = ln.strip()
            if "...." in s: continue
            m = HEAD.match(s)
            if m: cur = f"{m.group(1)} {pretty(m.group(2))}"
            m2 = re.match(r"^[\s●•\-–]*((?:MECH|ELEC(?:-NRD|-IS)?|DOC|CCC|OPER|FLUID|LASR)-\d{3}[A-Z]?)\s*:", ln)
            if m2 and m2.group(1) not in sect: sect[m2.group(1)] = cur
    return rules, sect
r26, s26 = load("m2026"); r27, s27 = load("m2027")
titles = {r["id"]: r["title"] for r in json.loads((HERE / "rules.json").read_text())}
CH = []
def rule_cites(rid, f26=None, f27=None, p26=None, p27=None, sec26=None, sec27=None):
    out = []
    for doc, rules, sect, p, sec, f in ((M26, r26, s26, p26, sec26, f26), (M, r27, s27, p27, sec27, f27)):
        rid_here = rid in rules
        if not rid_here: continue
        if isinstance(f, tuple):
            out.append(c(p or rules[rid]["printed_page"], sec or sect[rid], rid if not p else None, doc))
            out.append(c(f[0], sec or sect[rid], None, doc, f[1]))
        else:
            out.append(c(p or rules[rid]["printed_page"], sec or sect[rid], rid if not p else None, doc, f))
    return out
# hand written: id -> (status, title, summary, old, new, tags, vehicle, find26, find27, extra kwargs)
D = {}
def d(rid, status, summary, old, new, tags, vehicle, f26=None, f27=None, **kw):
    D[rid] = (status, summary, old, new, tags, vehicle, f26, f27, kw)

d("DOC-003","changed","The turbidity sensor and a company-built docking bay with a camera may now be independent sensors, so each needs its own SID. The FLA and fuse size go on every SID.","SID for non-ROV devices (the float and a powered release container)","SID for the float and for independent sensors, including the turbidity sensor and docking bay",["documentation","wiring-sid"],"rov","powered release container","turbidity sensor for Task 1.1")
d("DOC-004","changed","The float document gains a photo of the meter reading in buoyancy mode, a description of the pressure relief method, and descriptions of the temperature and light sensors with units. The 2026 table of current measurements is replaced by the two-mode FLA determination.","Table of full load current measurements; no sensor or relief descriptions","FLA for waiting and buoyancy modes with a meter photo, relief mechanism and sensor descriptions",["float-em","documentation"],"float",(63,"A table of the measurements"),"temperature sensor and light sensor")
d("DOC-005","changed","The company safety review adds the open-lid mechanism (MECH-010) with a photo, and a photo of the FLA meter reading. The housing depth is now 6 m instead of 5 m, and MECH-007 joins the sharp edges item. The penalty for using fuse calculations is replaced by a penalty for no meter photo.","Housings withstand 5 m; no FLA meter photo","Housings withstand 6 m; FLA meter photo and open-lid mechanism photo required",["safety","documentation"],"team",(64,"pressure at 5 meters"),"pressure at 6 meters")
d("OPER-002","changed","The ice tank and its EGADS water mix are gone. The water is simply fresh and chlorinated, from -2 to 30 degrees C, and conductive.","World Championship in an ice tank with an EGADS water mix at 0 to 0.5 degrees C","Fresh chlorinated pool water from -2 to 30 degrees C",["frame","safety"],"rov","ice tank","fresh, chlorinated water")
d("OPER-003","changed","Surface ice and waves no longer cause low light. The pool is not covered or darkened, though a task may still require low light operation.","Surface ice or waves may cause low light","Pool is not covered or darkened; tasks may still need low light",["imaging"],"rov","Surface ice or waves","will not be covered")
d("OPER-004","changed","There is no flume tank current in 2027. Only pool filter outlets may cause unexpected currents.","Flume tank with a current at the World Championship","Pool filter outlets may cause unexpected currents",["frame"],"rov","flume tank with a current","filtration system outlets")
d("OPER-006","changed","The water is level with the deck, so there is no lifting over a 30 cm rail or launching from a raised platform.","Water up to 30 cm below the deck; lift over a 30 cm rail","Water level with the deck",["frame"],"rov","30 cm below","level of the pool deck")
d("OPER-007","changed","Two extra students now run the float at its own station. Up to eight may be on the deck, with at most six at the ROV station and two at the float station.","Crew of 3 to 6, no more than 6 on the deck","Crew of 3 to 6 plus 2 for the float, up to 8 on the deck",["scoring"],"team","more than six can be on","no more than eight can be on")
d("MECH-001","changed","Housings must work to 6 m, one meter deeper than before. The note about deeper regional venues is gone.","5 m housing depth","6 m housing depth",["frame","safety"],"rov","depths of 5 meters","depths of 6 meters")
d("MECH-002","changed","The weight limit drops from 25 kg to 22 kg, and a new 90 cm limit applies to any one dimension. Smaller as well as lighter ROVs now score extra. The 2026 advice not to rely on carts is gone.","25 kg maximum, no size limit rule","22 kg maximum and 90 cm in any one dimension",["frame","scoring"],"rov","maximum weight, in air, of 25 kg","maximum weight, in air, of 22 kg")
d("MECH-003R","changed","The tether math changes: the maximum pool depth is 3.1 m instead of 4 m, props are within 8 m of the pool side, and the station is within 3 m. The three distances to add are now spelled out.","Pool depth 4 m (13.2 ft)","Pool depth 3.1 m (10 ft), station within 3 m, props within 8 m",["connectors-tether","frame"],"rov","maximum pool depth of 4 meters","maximum pool depth of 3.1 meters")
d("MECH-004","changed","Hand powered lifts and levers are now banned for launch and recovery. The ROV, float and independent sensors must all go in and out of the pool by hand.","Hand-powered lifts and levers allowed (with LARS rules)","Hand-powered lifts and levers not allowed",["frame","safety"],"rov","may be used to launch and recover","may NOT be used to launch")
d("MECH-005","changed","This ID now means not damaging the pool. In 2026 it held the rules for a launch and recovery system (LARS): documenting it, inspecting it, and no ladders or tripods. Those rules are gone with the LARS.","Rules for a hand-powered launch and recovery system","Vehicle and equipment must not damage the pool or deck",["frame","safety"],"rov","launch and recovery system (LARS)","must not damage any part of the pool")
d("ELEC-NRD-004","changed","The series limit changes from eight alkaline cells to eight 1.2 V NiMH cells, with the reason given: alkaline and NiMH cells look alike. The multi-pack negative terminal fusing rule is kept.","No more than eight 1.5 V alkaline cells in series","No more than eight 1.2 V NiMH cells in series",["float-em","safety"],"float",(73,"1.5V alkaline"),"eight 1.2 V NiMH")
d("ELEC-NRD-006","changed","Pressure relief valves are now allowed (15 PSI or less, specs sent by May 1, 2027 or 2 weeks before a regional). A hole closed with a rubber stopper is no longer a primary method and only counts as a backup. In 2026, valves were not accepted.","Relief hole with rubber stopper allowed; valves not acceptable","Pop-off end cap or a 15 PSI relief valve; stopper only as a backup",["float-em","safety"],"float",(75,"cannot be tested at the competition"),(74,"maximum of 15 PSI"))
d("ELEC-IS-002","changed","MATE now provides a 12 V supply with Anderson Powerpoles at every RANGER station for independent sensors.","MATE 12 V supply allowed","MATE 12 V supply available at all RANGER stations",["rov-sensors","wiring-sid"],"rov","MATE 12-volt power supply","available at all RANGER stations")
d("ELEC-IS-003","changed","The docking station is an exception to the no camera rule, so a company-built docking bay can contain a camera.","Independent sensors may contain only the sensor","Docking station may include a camera",["rov-sensors","imaging"],"rov",None,"exception to the no camera rule")
d("ELEC-IS-004","changed","The independent sensor fuse no longer has to be fast blow. It is a 3 A or smaller fuse on the positive side.","3 A or smaller fast blow fuse","3 A or smaller fuse",["rov-sensors","wiring-sid"],"rov","fast blow fuse","3 amp (or less) fuse")
d("ELEC-008R","changed","The FLA method is the same as 2026, but 2027 adds a photo of the meter reading and softens the penalty: a SID without FLA loses points instead of failing inspection. The MATE supply now has circuit protection, and a trip is treated as a fault in your ROV. The rule against multiplying by 150 percent is no longer mentioned.","SIDs without FLA do not pass; supply has an internal 30 A fuse","SIDs without FLA lose points; photo of the meter reading; a supply trip is treated as an ROV fault",["wiring-sid","safety"],"rov","will not pass the safety inspection","assumed that there is an electrical fault",p26=76,sec26="3.3.3 Current",p27=76,sec27="3.3.3 Current")
d("ELEC-010R","changed","The sentence saying hand crimp tools lack the force for safe connections was removed. The proper mechanical crimper requirement stays.","States hand crimp tools are not strong enough","Still requires a proper mechanical crimper; the hand tool sentence is gone",["wiring-sid","connectors-tether"],"rov","Hand crimp tools","proper mechanical crimper")
d("ELEC-011R","changed","The advice changes from a power lead for a supply up to 3 m away to a lead of at least 2 m with the Anderson connector on its end, for a supply up to 2 m away.","Supply up to 3 m from the control system","Supply up to 2 m from the control system; use a 2 m lead",["wiring-sid"],"rov","up to 3 meters from your control system","up to 2 meters away")
d("ELEC-016R","changed","Companies at the World Championship should add an HDMI splitter at the station so officials can livestream the ROV camera view. MATE supplies an HDMI connection box and a 2 m cable.","No livestream splitter","HDMI splitter at the control station",["imaging","connectors-tether"],"rov",None,(78,"HDMI splitter"))
d("FLUID-008","changed","Company compressors are for regionals only. At the World Championship MATE supplies compressed air at each station and companies may not use their own, so bring an air hose of at least 2 m.","Compressor part of inspection at all events","Own compressors at regionals only; MATE air at the World Championship",["safety","frame"],"rov",None,"providing its own air compressor")
d("FLUID-010","changed","The rule widens from electronics housings to every enclosure on the ROV, which must stay at ambient pressure unless it is an approved accumulator.","Do not pressurize the electronics housing","Do not pressurize any enclosure beyond ambient (except an approved accumulator)",["frame","safety"],"rov","not pressurize their electronics housing","any enclosure on the ROV")
d("FLUID-012","changed","A custom accumulator must now survive 2.5 times the maximum operating pressure without rupture. 2026 said only the specified pressures.","Withstand the specified pressures","Withstand 2.5 times maximum operating pressure",["safety"],"rov","withstanding the specified pressures","2.5 times the maximum operating")
d("CCC-003","changed","Supplying a fluid system from a pre-pressurized cylinder is no longer listed. Only electric or manual pumps remain.","Manual pumps or a pre-pressurized cylinder","Manual pumps only (besides electric pumps)",["safety"],"rov","pre-pressurized cylinder",None)
d("DOC-008","changed","A note was added that the printed poster is 48 by 36 inches while the digital file should use A1 or standard poster size.","Digital A1 or 24 by 36 in","Same, with a note that the printed poster is 48 by 36 in",["documentation"],"team",None,(106,"48 in x 36 in"))
d("DOC-009","changed","Corporate responsibility is now one PDF of up to 8 MB with open links, instead of many files of up to 2 MB each.","Multiple files, 2 MB each, numbered","One PDF, up to 8 MB",["documentation"],"team","should not exceed 2 MB","may be up to 8 MB in size")
d("DOC-010","changed","Team ID numbers now stay the same from year to year. A team name change may only change the suffix.","New company ID assigned each registration","Team ID number stays the same every year",["documentation"],"team",None,"Team ID numbers do not change")
d("DOC-011","changed","The World Championship documentation deadline moves from May 21, 2026 to May 20, 2027.","May 21, 2026","May 20, 2027",["documentation","scoring"],"team","May 21, 2026","May 20, 2027")
# wording, year or date only: listed as unchanged with a note
for rid in ["DOC-001","OPER-005","MECH-006","MECH-008","ELEC-NRD-002","ELEC-NRD-003","ELEC-NRD-005","ELEC-009R","FLUID-002","FLUID-004","FLUID-006","FLUID-009","FLUID-013","ELEC-022R","ELEC-024R","ELEC-025R","CCC-005R","DOC-007","DOC-014","DOC-015"]:
    D[rid] = ("unchanged", "Only wording, an example link, a year or a flag label changed.", None, None, [], "team", None, None, {"note": "wording or year only"})

all_ids = sorted(set(r26) | set(r27), key=lambda x: (x.split("-")[0], x))
for rid in all_ids:
    title = titles.get(rid) or ("Laser rule" if rid.startswith("LASR") else rid)
    if rid in r26 and rid not in r27:
        txt = re.sub(r"\s+", " ", r26[rid]["text"])[:0]
        e = {"id": f"chg-{rid}", "kind": "rule", "rule": rid, "status": "removed", "title": f"{rid} (laser rule)",
             "summary": "All ten laser rules (LASR-001 to LASR-010) are gone because lasers are not permitted in 2027.",
             "tags": ["safety","frame"], "vehicle": "rov", "cite": [c(r26[rid]["printed_page"], s26[rid], rid, M26)]}
    elif rid in r27 and rid not in r26:
        e = {"id": f"chg-{rid}", "kind": "rule", "rule": rid, "status": "added", "title": titles[rid],
             "summary": {"MECH-009":"New rule: wires through the topside control box need both strain relief and abrasion relief.",
                         "MECH-010":"New rule: if wires cross an open control box lid or drawer, a solid mechanism such as a spring must keep it from closing."}[rid],
             "tags": ["connectors-tether","safety"], "vehicle": "rov", "cite": [c(r27[rid]["printed_page"], s27[rid], rid, M)]}
    elif rid in D:
        st, summ, old, new, tags, veh, f26, f27, kw = D[rid]
        e = {"id": f"chg-{rid}", "kind": "rule", "rule": rid, "status": st, "title": titles[rid], "summary": summ,
             "tags": tags or ([t for t in json.loads((HERE/"rules.json").read_text()) if t["id"]==rid][0]["tags"]),
             "vehicle": [t for t in json.loads((HERE/"rules.json").read_text()) if t["id"]==rid][0]["vehicle"] if not tags else veh,
             "cite": rule_cites(rid, f26, f27, kw.get("p26"), kw.get("p27"), kw.get("sec26"), kw.get("sec27"))}
        if old: e["old"] = old
        if new: e["new"] = new
        if kw.get("note"): e["note"] = kw["note"]
    else:
        rr = [t for t in json.loads((HERE/"rules.json").read_text()) if t["id"]==rid][0]
        e = {"id": f"chg-{rid}", "kind": "rule", "rule": rid, "status": "unchanged", "title": titles[rid],
             "summary": "Identical text in both manuals.", "tags": rr["tags"], "vehicle": rr["vehicle"],
             "cite": rule_cites(rid)}
    CH.append(e)

# ---------------- non-rule changes (structure, scoring, tasks, process) ----------------
def x(id, status, title, summary, old, new, tags, vehicle, cites, kind="structure"):
    CH.append({"id": id, "kind": kind, "status": status, "title": title, "summary": summary, "old": old, "new": new,
               "tags": tags, "vehicle": vehicle, "cite": cites})
O, N = "Part 1: Product Demonstration, Overview", "Part 1: Product Demonstration, Overview"
x("chg-venue","changed","Venue and structure","The 2026 World Championship used three venues in Newfoundland (an ice tank, a wave tank and a flume tank), and the tasks were split among them. In 2027 all tasks are at one venue, a pool, and the float runs separately in the diving well.",
  "Three venues, tasks split between ice, wave and flume tanks","One pool venue; float in a designated area of the diving well",["scoring","frame"],"team",
  [c(6,O,doc=M26,find="ice tank"), c(5,N,find="same venue")])
x("chg-attempts","changed","Number of attempts","2026 gave one attempt at each product demonstration task. 2027 gives two attempts at the whole demonstration, and the higher score counts.",
  "One attempt at each task","Two attempts at one demonstration; higher score counts",["scoring"],"team",
  [c(6,O,doc=M26,find="only ONE attempt"), c(5,N,find="two attempts at the")])
x("chg-task-count","changed","Number of tasks","2026 had four tasks plus a collaborative sonar bonus mission. 2027 has three tasks and no bonus mission.",
  "Four tasks plus a collaborative bonus mission","Three tasks: Zone Defense, Zero-G Training Camp, MATE Floats!",["scoring"],"team",
  [c(5,O,doc=M26,find="four distinct tasks"), c(5,N,find="three distinct tasks")])
x("chg-bonus-mission","removed","Collaborative sonar bonus mission","The 2026 bonus mission with a Cerulean imaging sonar that every company mounted on its ROV is not part of 2027.",
  "Collaborative bonus mission with an Omniscan sonar, details sent after documentation","None",["scoring","rov-sensors"],"rov",
  [c(54,"Preview of the Collaborative Bonus Mission at the World Championship",doc=M26,find="collaborative bonus mission")])
x("chg-themes-t1","changed","Task 1 theme","Task 1 changes from cold water corals to protecting the Pacific: seagrass restoration, a mid-water species program, and a deep sea relay with a pressure and tilt sensor. The mid-water species program is the new autonomy task.",
  "Seabed 2030: coral garden in cold water (baskets stars, 3D image, flying a transect in a current)","Zone Defense: seagrass, mid-water species identification, primary node, generator and sensor",["scoring"],"rov",
  [c(21,"RFP",doc=M26,find="coral garden"), c(24,"TASK 1: Zone Defense: Protecting the Pacific",find="Seagrass Field Championship")],kind="task-theme")
x("chg-themes-t2","changed","Task 2 theme","2026 Task 2 was SmartAtlantic (green crab counting, iceberg keel, oil platform data). 2027 Task 2 uses water as a stand-in for space: a solar panel swap, a dropped tool, hurricane tracking, cargo docking, an antenna, and a loss of communications test.",
  "SmartAtlantic Alliance: crab image recognition, iceberg keel, other data tasks","Zero-G Training Camp: solar panel, tool catch, hurricane track, docking, SGANT, loss of communications",["scoring"],"rov",
  [c(21,"RFP",doc=M26,find="SmartAtlantic Alliance"), c(33,"TASK 2: Zero-G Training Camp: From Sea to Space",find="Solar Panel Pit Stop")],kind="task-theme")
x("chg-themes-t3","removed","2026 Task 3 oil platform","2026 Task 3 was a wind-powered offshore oil platform (bubble curtain, micropile, power connector). Nothing like it is in 2027, where Task 3 is the float.",
  "Wind-Powered Offshore Oil Platform: bubble curtain, micropile, power connector, cable","Not in 2027",["scoring"],"rov",
  [c(21,"RFP",doc=M26,find="bubble curtain")],kind="task-theme")
x("chg-task-points","changed","Task point totals","2026 task totals were 85, 135, 60 and 70. 2027 totals are 125, 155 and 70. Both years total 350 points for the product demonstration.",
  "85 + 135 + 60 + 70 = 350","125 + 155 + 70 = 350",["scoring"],"team",
  [c(7,"Scoring Overview",doc=M26,find="TOTAL POINTS = 745"), c(25,"TASK 1: Zone Defense: Protecting the Pacific",find="Total points = 125")],kind="scoring")
x("chg-total","changed","Total possible points","The total grows from 745 to 805. The 60 point increase is the new size and weight score (60 instead of 10) plus a larger marketing display score (60 instead of 50).",
  "745 points","805 points",["scoring"],"team",
  [c(7,"Scoring Overview",doc=M26,find="TOTAL POINTS = 745"), c(6,"Scoring Overview",find="TOTAL POINTS = 805")],kind="scoring")
x("chg-size-weight","changed","Size and weight scoring","2026 scored weight only, for 10 points, with tiers at 15 and 20 kg and a 25 kg limit. 2027 scores size and weight for 30 points each, with the best tier at under 6 kg and under 100 cm total, a 22 kg limit and a 90 cm single dimension limit.",
  "Weight only: under 15 kg +10, 15.01 to 20 +5, 20.01 to 25 +0; max 25 kg","Size and weight: under 100 cm +30 and under 6 kg +30; max 22 kg and 90 cm",["frame","scoring"],"rov",
  [c(24,"Weight Restrictions",doc=M26,find="< 15 kg +10 points"), c(24,"Size and Weight Restrictions",find="< 6 kg +30 points")],kind="scoring")
x("chg-measure-timing","changed","When size and weight are measured","In 2026 weight was measured during the onsite safety inspection. In 2027 size and weight are measured in the on-deck circle before each product demonstration, 20 to 30 minutes early, and the result goes on that run's score sheet.",
  "Weight during the onsite safety inspection","Size and weight before each run in the on-deck circle",["frame","scoring"],"rov",
  [c(23,"Weight Restrictions",doc=M26,find="during their onsite safety inspection"), c(22,"Size and Weight Restrictions",find="on-deck circle prior to each")],kind="scoring")
x("chg-marketing-points","changed","Marketing display points","The marketing display is worth 60 points on the 2027 scoring overview, up from 50. The display section of the manual still says 50 per judge, which looks like carried over text.",
  "50 points","60 points on the overview (50 per judge in the display section)",["documentation","scoring"],"team",
  [c(7,"Scoring Overview",doc=M26,find="Marketing displays"), c(6,"Scoring Overview",find="60 points (max)")],kind="scoring")
x("chg-float-mission","changed","Float mission","The 2026 float went under ice, held 2.5 m (plus or minus 40 cm), sent data after recovery and graphed depth over time. The 2027 float holds 2.0 m (plus or minus 33 cm) for 30 seconds, dives to 4.0 m, takes temperature and light readings every 0.5 m on the way up, sends data from the surface, and graphs temperature and light against depth.",
  "Two profiles under ice; hold 2.5 m; data after recovery; graph depth over time","Two profiles; hold 2.0 m for 30 s; readings every 0.5 m; wireless data at the surface; two graphs",["float-em","float-sensors","scoring"],"float",
  [c(21,"RFP",doc=M26,find="2.5 meters and 40 cm"), c(46,"TASK 3: The Vertical Game: MATE Floats! 2027",find="2.0 meters for 30")],kind="task-theme")
x("chg-float-size","changed","Float height limit","The float height limit drops from under 1 m to under 60 cm. The 18 cm width limit and the no tether rule are unchanged.",
  "Under 1 m tall, under 18 cm wide","Under 60 cm tall, under 18 cm wide",["float-em"],"float",
  [c(52,"TASK 4: MATE Floats Under the Ice",doc=M26,find="less than 1 meter in overall height"), c(53,"TASK 3: The Vertical Game: MATE Floats! 2027",find="less than 60 cm in overall height")])
x("chg-inspection","changed","Safety inspection process","2026 split inspection into safety and workmanship parts. In 2027 they are one inspection, safety is pass or fail with three tries, and workmanship is a single 50 point inspection. You must pass safety before opening ceremonies instead of by the end of day one, and a missed first inspection costs all 50 workmanship points.",
  "Two part inspection; must pass by end of day one","One combined inspection; safety pass/fail; pass before opening ceremonies; no-show loses 50 points",["safety","scoring"],"team",
  [c(66,"2.4 Safety Inspection Protocol",doc=M26,find="by the end of the first day"), c(65,"2.3 Onsite Safety Inspection",find="prior to opening ceremonies")])
x("chg-checkin-dates","changed","Check-in and first inspection dates","The first onsite safety inspection is on June 22 or 23, 2027, instead of June 23 or 24, 2026.",
  "June 23 or 24, 2026","June 22 or 23, 2027",["safety"],"team",
  [c(65,"2.3 Onsite Safety Inspection",doc=M26,find="Tuesday, June 23rd"), c(65,"2.3 Onsite Safety Inspection",find="Tuesday, June 22nd")])
x("chg-pfd","changed","Personal flotation devices","Life jackets were required at the 2026 World Championship for members at poolside, and provided. They are not required in 2027 and none will be provided. Regionals may still require them.",
  "PFDs required and provided","PFDs not required, none provided",["safety"],"team",
  [c(93,"3.3 Design & Safety Considerations",doc=M26,find="flotation devices (PFDs) will be"), c(92,"3.3 Design & Safety Considerations",find="will not be required at the World")])
x("chg-lasers","removed","Lasers","The 2026 manual allowed lasers under ten LASR rules (specs, on/off switch on the surface, MATE power only, a beam stop and so on). In 2027 lasers are not permitted at all.",
  "Lasers allowed with LASR-001 to LASR-010","Lasers not permitted",["safety","frame"],"rov",
  [c(86,"3.10 Laser Safety Rules",doc=M26,find="LASR-003"), c(86,"3.10 Laser Safety Rules",find="Lasers are not permitted")])
x("chg-ai-note","changed","AI note","Both years say not to use AI to write the technical documentation or engineering presentation, and to describe any AI use during the build. The 2026 wording said you should not. The 2027 wording says you must not and adds that AI should deepen understanding, not replace it.",
  "You should not use AI to write or prepare the documentation or presentation","You must not use AI to write or prepare the documentation or presentation",["documentation"],"team",
  [c(94,"Part 4: Engineering & Communication",doc=M26,find="should not use AI to write"), c(94,"Part 4: Engineering & Communication",find="must not use AI to write")],kind="process")
x("chg-docs-same","unchanged","Documentation rules that carried over","The 25 page technical document limit, the two 30 second videos in the presentation, original technical content, the JSEA requirement, and the digital marketing display copy were already in 2026. Only dates changed.",
  "Same","Same",["documentation"],"team",
  [c(97,"4.3 Engineering Presentation",doc=M26,find="maximum of two videos"), c(97,"4.3 Engineering Presentation",find="maximum of two videos")],kind="process")



write("changes.json", CH)
