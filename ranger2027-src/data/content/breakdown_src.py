# Source for breakdown.json: the work list behind the "Plan the work" page (12 designs, deliverables with due dates, steps, props).
# Points, weights and sizes come from the manual (checked by tools/check_content.py). The grouping of steps into designs is a
# suggestion, not a manual fact. Run: python3 -I data/content/breakdown_src.py
exec(open(__file__.replace("breakdown_src.py","_lib.py")).read())
import copy
TASKS = {e["id"]: e for e in json.loads((HERE / "tasks.json").read_text())}
TBL = {e["id"]: e for e in json.loads((HERE / "tables.json").read_text())}
B = []
LAP, ROOM, BOTH = "laptop", "room", "both"

# ---------------- the 12 designs ----------------
DESIGNS = [
 (1,"Vehicle architecture","Frame, thruster layout, buoyancy, mass and volume budget, positive buoyancy for loss-of-communications surfacing",LAP,[],["frame","scoring"],"rov"),
 (2,"Power and control electronics","Topside box, fuse and FLA, tether, connectors, onboard electronics, SID",BOTH,[1],["wiring-sid","connectors-tether"],"rov"),
 (3,"Primary manipulator","Grab, carry, release, insert: U-bolts, PVC handles, ropes, PVC plugs into sockets",ROOM,[1,2,6],["frame"],"rov"),
 (4,"Rotary tool","Breaker handle 90 degrees (off and on) and the three leveling tees on the pressure and tilt sensor",ROOM,[1,3,6],["frame","rov-sensors"],"rov"),
 (5,"Catch tool","Leave the bottom fast, catch a sinking tool in midwater, return it",ROOM,[1,6,7],["frame"],"rov"),
 (6,"Vision system","Cameras, lights, video path, HDMI split, inspection and survey views",ROOM,[1,2],["imaging"],"rov"),
 (7,"Control software and autonomy","Pilot interface, depth and heading hold, loss-of-communications protocol, autonomous docking (AprilTag)",BOTH,[2,6],["wiring-sid","rov-sensors"],"rov"),
 (8,"Turbidity sensor","NTU measurement and calibration, onboard versus independent sensor",ROOM,[2],["rov-sensors"],"rov"),
 (9,"Dry-land analysis software","Species identification program, hurricane latitude and longitude and mapping, seagrass grid comparison",LAP,[],["imaging","scoring"],"team"),
 (10,"Float hull and buoyancy engine","Hull, engine, batteries, pressure relief, depth hold",ROOM,[],["float-em"],"float"),
 (11,"Float electronics and data","Sensors, packets, radio, graphing",BOTH,[10],["float-sensors"],"float"),
 (12,"Practice props and room organization","Build practice props, test schedule, inventory",ROOM,[],["room-inventory"],"team"),
]
for n, name, covers, work, dep, tags, veh in DESIGNS:
    e = {"id": f"design-{n}", "kind": "design", "number": n, "name": name, "covers": covers, "work": work, "depends_on": dep,
         "tags": tags, "vehicle": veh, "no_cite": True}
    if n == 2: e["supporting"] = "Supporting: no step is scored on it alone, but every powered step depends on it"
    if n == 12: e["supporting"] = "Supporting: no points of its own, but every design uses the props, schedule and parts"
    B.append(e)

# ---------------- steps -> designs (first = primary) ----------------
MAP = {
 "t1-1-collect":[3,6], "t1-1-transect":[6,7], "t1-1-plant":[3,6], "t1-1-compare":[9,6], "t1-1-cover":[3], "t1-1-turbidity":[8], "t1-1-trap-in":[3], "t1-1-trap-out":[3],
 "t1-2-program":[9], "t1-2-identify":[9],
 "t1-3-node":[3], "t1-3-cover":[3], "t1-3-power":[3,6], "t1-3-sensor":[3], "t1-3-connect":[3,6], "t1-3-level":[4,6],
 "t2-1-identify":[6], "t2-1-breaker-off":[4], "t2-1-unplug":[3], "t2-1-remove":[3], "t2-1-install":[3,6], "t2-1-plug":[3], "t2-1-breaker-on":[4],
 "t2-2-locate":[7,1], "t2-2-secure":[5,6], "t2-2-return":[5,3],
 "t2-3-eye":[9], "t2-3-plot":[9], "t2-3-track":[9], "t2-3-ai":[9],
 "t2-4-dock":[3,7,6], "t2-5-sgant":[3], "t2-5-link":[3,6],
 "t2-6-protocol":[7], "t2-6-surface":[7,1], "t2-6-signal":[7],
 "t3-plan":[10,11], "t3-checkin":[11], "t3-profile":[10], "t3-send":[11], "t3-hold":[10,11], "t3-readings":[11], "t3-graph-temp":[11], "t3-graph-light":[11],
}
PER_PROFILE = {"t3-profile", "t3-send", "t3-hold", "t3-readings"}   # scored once per vertical profile, two profiles
FLAGS = {"t2-3-ai": "Uses AI to make the predicted-path graphic. Check school policy before the class does this step.",
         "t3-plan": "The manual words this as a document that shows a buoyancy engine. Ask MATE how a float without one is scored."}
for iid, ds in MAP.items():
    t = TASKS[iid]
    row = {"id": f"row-{iid}", "kind": "row", "task": t["task"], "step": t["name"], "points": t["points"], "designs": ds,
           "success": t["success"], "tags": t["tags"], "vehicle": t["vehicle"], "cite": copy.deepcopy(t["cite"])}
    if iid in PER_PROFILE: row["per_profile"] = True
    if iid in FLAGS: row["flag"] = FLAGS[iid]
    if t.get("points_detail"): row["points_detail"] = t["points_detail"]
    B.append(row)
for rid, name, pts_, tid, ds, txt in [("size", "Size: total of length, width and height under 100 cm", 30, "tbl-size", [1], None), ("weight", "Weight: under 6 kg", 30, "tbl-weight", [1], None)]:
    B.append({"id": f"row-{rid}", "kind": "row", "task": "Size and weight", "step": name, "points": pts_, "designs": ds, "success": "Measured with everything attached, before each run at the World Championship. Tether, topside box, float and removable independent sensors are left out of the weight.",
              "tags": ["frame", "scoring"], "vehicle": "rov", "cite": copy.deepcopy(TBL[tid]["cite"])})

# ---------------- props: what each tool must handle ----------------
S1, S2 = "Task 1.1 The Seagrass Field Championship", "Task 1.3 Deep Sea Relay"
def prop(id, name, carry, weight, placement, ds, cites, tags, flag=None, vehicle="rov"):
    e = {"id": f"prop-{id}", "kind": "prop", "prop": name, "carry": carry, "weight": weight, "placement": placement, "designs": ds, "tags": tags, "vehicle": vehicle, "cite": cites}
    if flag: e["flag"] = flag
    B.append(e)
prop("seagrass","Healthy seagrass sample","A half-inch PVC tee painted brown with green pipe cleaners. No handle is described.","Not stated","From a 30 cm green square on the bottom to the pool deck",[3,6],[c(26,S1,find="healthy seagrass bed"),c(26,S1,find="painted brown")],["frame"])
prop("seedlings","Seagrass seedlings (four)","A half-inch PVC tee painted green with green pipe cleaners. They wait at the pool side.","Not stated","Two in each of two black 30 cm squares on the transect rope. The base tee must be completely inside the black pipe and stay there",[3,6],[c(26,S1,find="Four seedlings"),c(26,S1,find="completely inside the black pipe")],["frame"])
prop("transect","Transect rope and numbers","An 8 m rope with ten 2 inch numbers (0 to 9) on corrugated plastic. Numbers face up or sideways, never down.","Not applicable (survey by camera)","The judge must read each number on one of your cameras",[6,7],[c(26,S1,find="ten 2-inch numbers"),c(26,S1,find="face down against the bottom")],["imaging"])
prop("grid","Seagrass grid images","A 10 by 10 grid of green and white squares. Last year's image is at the station, this year's is a laminated sheet on the bottom.","Not applicable","Report the net change in green squares",[9,6],[c(26,S1,find="10x10 grid"),c(27,S1,find="62 green squares")],["imaging"])
prop("turbidity","Turbidity cover and sample","Cover: a 3 inch PVC end cap with a rope as the carrying handle. Sample: water with salt and milk in a 2 inch pipe on a half-inch base.","Not stated","Remove the cover (it need not come to the surface), then measure in place or bring a sample up",[3,8],[c(27,S1,find="3-inch PVC end cap"),c(27,S1,find="mixed with salt")],["rov-sensors","frame"])
prop("crab","Crab traps (old and new)","#386 U-bolt at top center. Half-inch PVC frame with green plastic mesh.","Under 15 N in water","New trap upright and completely inside a 40 cm by 40 cm yellow square, staying there. Old trap to the pool deck",[3],[c(28,S1,find="#386 U-bolt"),c(28,S1,find="less than 15 Newtons")],["frame"])
prop("mid-water","Mid-water video","A 45 second mp4 on a USB type A thumb drive, given at the start of the run.","Not applicable","Run the program, show boxes on the whole video and the spreadsheet before time ends",[9],[c(29,"Task 1.2 Mid-water play by play",find="45 second .mp4")],["imaging"],vehicle="team")
prop("node","Primary node","A milk crate with a half-inch PVC pipe handle. Starts at the pool side.","Under 20 N in water","Completely inside the 35 cm orange square, not resting on the pipe, staying there",[3],[c(31,S2,find="35 cm x 35 cm"),c(31,S2,find="less than 20 Newtons")],["frame"])
prop("generator","Generator port and cover","Cover: corrugated plastic with a half-inch PVC handle, tied to the port by a rope. Port: a 3 inch pipe on a half-inch PVC frame.","Not stated","On the bottom within 1 m of the node's square. Remove the cover, then insert the node's connector",[3],[c(31,S2,find="within 1 meter of the primary node"),c(31,S2,find="removing the cover is defined")],["frame"])
prop("node-connector","Node power connector","A 2 inch PVC pipe.","Not stated","Inside the generator's 3 inch port, no longer touching the ROV, staying there",[3,6],[c(32,S2,find="2-inch connector no longer in contact")],["frame"])
prop("sensor","Pressure and tilt sensor","Rope carry handle. Half-inch and 1 inch PVC. Starts on a platform on the bottom.","Under 30 N in water","All three legs completely inside the 50 cm red square, staying there",[3,4],[c(32,S2,find="less than 30 Newtons"),c(32,S2,find="50 cm x 50 cm")],["frame","rov-sensors"])
prop("sensor-legs","Sensor leveling legs","Each leg has a 3/8 by 5 and a half inch hex bolt in a nut. Turning the tee at the top of a leg raises or lowers it. A bubble level sits on top.","Not applicable","Level on the bottom, never on the surface. Bubble completely inside the 2 degree circle, shown to the judge",[4,6],[c(33,S2,find="Rotating a tee at the"),c(33,S2,find="2o circle")],["frame","rov-sensors"])
prop("sensor-link","Sensor connector","A half-inch PVC connector in a 1 inch holder, on a 2 m rope. The node's port is two 1 and a half inch pipes.","Not stated","The connector's two half-inch pipes inside the node's two 1 and a half inch pipes. The red square is within 1 m of the orange square",[3,6],[c(32,S2,find="2 meters of"),c(32,S2,find="within 1 meter of the designated")],["frame"])
prop("solar","Solar panel (damaged and new)","#386 U-bolt on the 2 inch pipe at the top.","Under 10 N in water","New panel between two parallel half-inch pipes about 3.5 cm apart, its 2 inch pipe touching both",[3,6],[c(35,"Task 2.1 Solar Panel Pit Stop",find="#386 U-bolt"),c(35,"Task 2.1 Solar Panel Pit Stop",find="approximately 3.5 cm apart"),c(35,"Task 2.1 Solar Panel Pit Stop",find="less than 10 Newtons")],["frame"])
prop("breaker","Breaker handle","A half-inch PVC handle. Rotate 90 degrees: a blue LED goes off, then on.","Not applicable","Show the judge the LED. Some regionals skip the LED and use the 90 degree turn",[4],[c(35,"Task 2.1 Solar Panel Pit Stop",find="rotate a handle 90")],["frame"])
prop("plug","Main power plug","A 2 inch PVC plug in a 3 inch socket. A green LED goes off when unplugged and on when plugged in.","Not stated","Plug no longer touching the ROV and inserted, LED on, for the rest of the run",[3],[c(35,"Task 2.1 Solar Panel Pit Stop",find="remove the power plug from the socket"),c(36,"Task 2.1 Solar Panel Pit Stop",find="reconnect main power")],["frame"])
prop("tool","Dropped tool","Half-inch PVC and corrugated plastic, negatively buoyant. Thrown in by a teammate after the judge confirms.","Not stated","The ROV waits on the bottom inside a 1 m blue square until the tool hits the water. Catch before it touches the bottom or a prop for 15 points",[5,6],[c(36,"Task 2.2 Orbital Fumble Recovery",find="negatively buoyant"),c(37,"Task 2.2 Orbital Fumble Recovery",find="company member may throw the tool")],["frame"])
prop("cargo","Cargo payload","A #386 U-bolt on a 5 gallon bucket. It may be carried only by that U-bolt. An AprilTag is on the end of the insert pipe. Extra corrugated plastic may hide the bay from the ROV.","Under 10 N in water","The insert pipe goes into a docking bay port built from 4 inch PVC on a half-inch base, and stays there",[3,7],[c(41,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="5-gallon bucket"),c(43,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="less than 10 Newtons"),c(41,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="4-inch PVC")],["frame","imaging"],
     flag="The manual gives the insert pipe as 2 inch on p. 41 and as 1 inch on p. 42. See the open questions.")
prop("sgant","SGANT antenna","Half-inch PVC, 1 inch pipe, corrugated plastic and a 5 gallon bucket lid. A power and communications link on a 1 m cable.","Under 10 N in water","Two half-inch base pipes through the slot and below it. The link's half-inch pipe goes into a 1 and a quarter inch port. Both stay in",[3,6],[c(43,"Task 2.5 Call in the Play",find="SGANT will weigh less than 10"),c(43,"Task 2.5 Call in the Play",find="1 ¼-")],["frame"])

# ---------------- scored outside the designs ----------------
def outside(id, name, points, note, cites, tags=["documentation","scoring"]):
    B.append({"id": f"out-{id}", "kind": "outside", "name": name, "points": points, "note": note, "tags": tags, "vehicle": "team", "cite": cites})
SO = "Scoring Overview"
outside("techdoc","Technical documentation",100,"25 pages including the SID. Judged by professionals.",[c(6,SO,find="Technical documentation"),c(96,"4.2 Technical Documentation",find="limited to 25 pages")])
outside("presentation","Engineering presentation",100,"15 minutes plus up to 15 minutes of questions. No slide shows.",[c(6,SO,find="Engineering presentations"),c(96,"4.3 Engineering Presentation",find="15 minutes to deliver")])
outside("marketing","Marketing display",60,"Digital copy due May 20, printed display at most 36 by 48 inches.",[c(6,SO,find="Marketing displays"),c(99,"4.4 Marketing Display",find="submit a digital copy")])
outside("spec","Company spec sheet",20,"One page.",[c(6,SO,find="Company Spec Sheet"),c(94,"4.1 Company Spec Sheet",find="Total student-hours")])
outside("csr","Corporate responsibility",20,"Optional outreach document.",[c(6,SO,find="Corporate Responsibility"),c(100,"4.5 Corporate Responsibility",find="up to 20 points")])
outside("review","Initial safety and documentation review",20,"Documents sent before the event.",[c(6,SO,find="Initial Safety and Documentation Review"),c(60,"2.2 Safety Pre-Inspection",find="This inspection will be worth 20")],["safety","documentation","scoring"])
outside("workmanship","Safety and workmanship inspection",50,"Workmanship is one inspection, 5 to 10 points lost per issue. Safety is pass or fail.",[c(6,SO,find="Safety and Workmanship Inspection"),c(66,"2.3.2 Safety Inspection Points",find="5 to 10 points per issue")],["safety","scoring"])
outside("jsea","JSEA",15,"5 points when shown at the station and 10 for the JSEA review. Without one you cannot run.",[c(6,SO,find="Jobsite Safety and Environment Analysis"),c(57,"2.1 Jobsite Safety and Environment Analysis",find="5 points on their product demonstration")],["safety","documentation","scoring"])
outside("org","Organizational and operational effectiveness",10,"Teamwork, communication, project management, problem solving and system design and control.",[c(24,"Product Demonstration",find="posted by March 1, 2027")])

# ---------------- deliverables with due dates (what the manual asks a company to hand in or do) ----------------
def deliverable(id, name, due, note, cites, optional=False, tags=["documentation"]):
    e = {"id": f"del-{id}", "kind": "deliverable", "name": name, "due": due, "note": note, "optional": optional, "tags": tags, "vehicle": "team", "cite": cites}
    B.append(e)
P5 = "5.1 Documentation"
deliverable("video","Video demonstration (spec video and a complete, uncut product demonstration)","2027-05-15","Links that anyone can open, showing company ID, school, company name and 2027. A company that cannot show it meets the specs is not eligible for the World Championship.",[c(107,"5.1.1 Video Demonstration Requirements","DOC-014"),c(107,"5.1.1 Video Demonstration Requirements","DOC-015")],tags=["documentation","scoring"])
deliverable("techdoc","Technical documentation","2027-05-20","25 pages including the SID and appendices. Original content, no AI writing it.",[c(96,"4.2 Technical Documentation",find="limited to 25 pages"),c(106,P5,"DOC-011")])
deliverable("spec","Company spec sheet","2027-05-20","One page.",[c(94,"4.1 Company Spec Sheet",find="Total student-hours")])
deliverable("sid","Electrical SID (and a SID for the float and for each independent sensor)","2027-05-20","One page each, CAD only, with the in-water FLA and fuse size.",[c(60,"2.2.1 Safety documentation requirements","DOC-001"),c(61,"2.2.1 Safety documentation requirements","DOC-003")],tags=["wiring-sid","documentation"])
deliverable("float-doc","Float design document (DOC-004)","2027-05-20","Two pages plus a one page SID, with photos of the battery, fuse and meter readings.",[c(62,"2.2.1 Safety documentation requirements","DOC-004")],tags=["float-em","documentation"])
deliverable("safety-review","Company safety review (DOC-005)","2027-05-20","Photos showing how the ROV meets each safety rule.",[c(63,"2.2.1 Safety documentation requirements","DOC-005")],tags=["safety","documentation"])
deliverable("jsea","JSEA for deck and dive operations","2027-05-20","Without one a company cannot run the product demonstration.",[c(57,"2.1 Jobsite Safety and Environment Analysis",find="without a JSEA will not be allowed")],tags=["safety","documentation"])
deliverable("marketing","Marketing display (digital copy, then a printed display at the event)","2027-05-20","Printed display fits in 36 by 48 inches.",[c(99,"4.4 Marketing Display",find="submit a digital copy")])
deliverable("csr","Corporate responsibility document","2027-05-20","Optional. Worth up to 20 points.",[c(100,"4.5 Corporate Responsibility",find="up to 20 points")],optional=True)
deliverable("species-doc","Explanation of the species program (Task 1.2)","2027-05-20","Optional to send early, but a printed copy goes to the mission station. Worth 5 points.",[c(29,"Task 1.2 Mid-water play by play",find="explanation of program")],optional=True,tags=["imaging","documentation"])
deliverable("comms-doc","Loss of communications protocol document (Task 2.6)","2027-05-20","Worth 5 points.",[c(44,"Task 2.6 Technical Difficulties",find="should include the")],optional=True,tags=["rov-sensors","documentation"])
deliverable("quiz","Fluid power quiz (only if hydraulics or pneumatics are used)","2027-04-30","Pass at 100 percent. Up to 5 tries.",[c(82,"3.6.8 Fluid Power Quiz","FLUID-013")],optional=True,tags=["safety"])
deliverable("presentation","Engineering presentation: 15 minutes plus questions, every student ready","2027-06-22","At the event. No slide shows.",[c(96,"4.3 Engineering Presentation",find="15 minutes to deliver")])
deliverable("inspection","Pass the safety inspection before opening ceremonies","2027-06-22","First inspection on June 22 or 23, 2027. Three tries.",[c(65,"2.3 Onsite Safety Inspection",find="prior to opening ceremonies")],tags=["safety"])
# people the manual asks for at the event
B.append({"id": "event-people", "kind": "event", "name": "People on the pool deck at the World Championship", "min_rov": 3, "max_rov": 6, "float": 2, "max_total": 8,
          "note": "At least 3 and at most 6 operate the ROV, and 2 more operate the float at a separate station. No more than 8 on the deck.",
          "tags": ["scoring"], "vehicle": "team", "cite": [c(67,"3.1.3 Service Requirements","OPER-007")]})
# the manual's own suggested company roles
B.append({"id": "roles", "kind": "roles", "name": "Roles the manual suggests a company think about",
          "roles": ["CEO","CFO","Government and regulatory affairs (knows the rules)","Research and development","Systems engineering, integration, testing and operations","Fundraising, marketing and media outreach","ESG research and engagement analyst"],
          "note": "One person may fill several roles, or several people may share one.", "tags": ["documentation"], "vehicle": "team",
          "cite": [c(3,"Think of Yourselves as Entrepreneurs",find="CFO")]})

# ---------------- open questions (manual says one thing in two places) ----------------
def question(id, title, text, cites, tags):
    B.append({"id": f"q-{id}", "kind": "question", "title": title, "text": text, "tags": tags, "vehicle": "team", "cite": cites})
question("task1","Task 1 adds to 120, but the manual states 125","The manual gives Task 1 a total of 125 points. Its listed steps add to 120 (Task 1.1 is 50, Task 1.2 is 25, Task 1.3 is 45). The three task totals add to the stated 350, so one step may be listed 5 points low. No step in the text shows a missing 5. Ask MATE on the forum.",[c(25,"TASK 1: Zone Defense: Protecting the Pacific",find="Total points = 125")],["scoring"])
question("cargo","Cargo payload pipe: 2 inch or 1 inch","The manual calls the cargo payload's insert pipe 2 inch on p. 41 (and says the 2 inch pipe carries the AprilTag), then calls it the 1 inch pipe on p. 42 when describing a successful insertion. The docking port is 4 inch PVC. Treat the size as unconfirmed and ask MATE before cutting a plug.",[c(41,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="pipe will be located within"),c(42,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="1-inch PVC pipe of the cargo")],["frame","imaging"])
question("props","Prop building instructions are separate","The manual says the prop building instructions and photos are released separately from the competition manual. Until then, the task text above gives pipe sizes and dimensions for most props, but not every weight or handle.",[c(55,"Product Demonstration Prop Building Instructions & Photos",find="released separate")],["room-inventory","frame"])
question("seagrass","Seagrass collection and transect: how they work","Collect: take the healthy seagrass tee from its 30 cm green square to the pool deck (5 points). Transect: drive along the 8 m rope so the judge can read all ten numbers on one of your cameras (10 points). Four to nine numbers earns 5. Numbers face up or sideways.",[c(26,"Task 1.1 The Seagrass Field Championship",find="Companies that successfully survey"),c(26,"Task 1.1 The Seagrass Field Championship",find="removed from the pool")],["imaging","frame"])
write("breakdown.json", B)
# self-check: step points add up to what the manual lists for Tasks 2 and 3, and to 120 for Task 1
def total(prefix):
    s = 0
    for e in B:
        if e["kind"] != "row": continue
        if str(e["task"]).startswith(prefix): s += e["points"] * (2 if e.get("per_profile") else 1)
    return s
print("task 1 steps:", total("1."), "(manual states 125)"); print("task 2 steps:", total("2."), "(manual 155)"); print("task 3 steps:", total("3"), "(manual 70)")
