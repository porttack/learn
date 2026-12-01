# Source for tasks.json. Run: python3 -I data/content/tasks_src.py
exec(open(__file__.replace("tasks_src.py","_lib.py")).read())
K = []
T1, T2, T3 = "TASK 1: Zone Defense: Protecting the Pacific", "TASK 2: Zero-G Training Camp: From Sea to Space", "TASK 3: The Vertical Game: MATE Floats! 2027"
def task(id, name, theme, listed, summed, tags, vehicle, cites, note=None):
    e = {"id": id, "kind": "task", "name": name, "theme": theme, "points_listed": listed, "points_sum_of_items": summed,
         "tags": tags, "vehicle": vehicle, "cite": cites}
    if note: e["note"] = note
    K.append(e)
def item(id, task_no, name, points, success, tags, vehicle, cites, detail=None, props=None, low=False):
    e = {"id": id, "kind": "item", "task": task_no, "name": name, "points": points, "success": success,
         "tags": tags, "vehicle": vehicle, "cite": cites}
    if detail: e["points_detail"] = detail
    if props: e["props"] = props
    if low: e["confidence"] = "low"
    K.append(e)

task("task-1","Task 1: Zone Defense: Protecting the Pacific","Restoring seagrass, counting mid-water life with a program, and reconnecting a seafloor sensor network.",125,120,["scoring"],"rov",
     [c(25,T1,find="Total points = 125")],"The manual's items add up to 120. See the check in the tables.")
task("task-2","Task 2: Zero-G Training Camp: From Sea to Space","Space station repairs and satellite data, done in water as a test bed: solar panel swap, dropped tool, hurricane tracking, cargo docking, antenna, and loss of communications.",155,155,["scoring"],"rov",
     [c(34,T2,find="Total points = 155")],"Task 2.1 must be done in order. The six parts can be done in any order.")
task("task-3","Task 3: The Vertical Game: MATE Floats! 2027","Build a vertical profiling float that holds depth, rises through the water taking readings, sends data to shore, and make graphs.",70,70,["scoring","float-em","float-sensors"],"float",
     [c(46,T3,find="Total points = 70")],"Runs separately from the ROV tasks at the World Championship, by two extra students.")

# ---- Task 1.1
item("t1-1-collect","1.1","Draft the All-Stars: collect seagrass",5,"The healthy seagrass sample (a painted PVC tee with pipe cleaners) from its 30 cm green square is taken out of the pool and onto the deck.",["frame"],"rov",[c(26,"Task 1.1 The Seagrass Field Championship",find="healthy seagrass bed")])
item("t1-1-transect","1.1","Run the Sideline: survey along the transect",10,"Drive along the 8 m rope and show the judge all ten numbers (0 to 9) on a camera. Seeing 4 to 9 numbers earns 5.",["imaging"],"rov",[c(26,"Task 1.1 The Seagrass Field Championship",find="ten 2-inch numbers")],detail="10 for all ten numbers, 5 for 4 to 9")
item("t1-1-plant","1.1","Plant the Starting Line Up: plant seedlings",10,"Two seedlings completely inside each of two black 30 cm squares, and they stay there for the whole run. 5 per square.",["frame"],"rov",[c(26,"Task 1.1 The Seagrass Field Championship",find="plant two seagrass seedlings in each")],detail="5 per square, 10 total")
item("t1-1-compare","1.1","Instant Replay Review: compare grid images",5,"Tell the judge the net change in green squares between last year's 10 by 10 grid and the laminated grid on the bottom.",["imaging"],"rov",[c(26,"Task 1.1 The Seagrass Field Championship",find="10x10 grid"),c(27,"Task 1.1 The Seagrass Field Championship",find="62 green squares")])
item("t1-1-cover","1.1","Check the Playing Conditions: remove the cover",5,"The turbidity cover (a 3 inch end cap with a rope) is under the ROV's control and off the 2 inch pipe.",["frame","rov-sensors"],"rov",[c(27,"Task 1.1 The Seagrass Field Championship",find="successfully removing the cover is defined")])
item("t1-1-turbidity","1.1","Check the Playing Conditions: determine turbidity",5,"Report the sample's turbidity in NTU and its level, matching the real level. Measure in place or on the surface.",["rov-sensors"],"rov",[c(27,"Task 1.1 The Seagrass Field Championship",find="in situ"),c(28,"Task 1.1 The Seagrass Field Championship",find="Nephelometric Turbidity Units")])
item("t1-1-trap-in","1.1","Into the Net: deploy the new crab trap",5,"The trap is upright, completely inside the 40 cm yellow square, no longer touching the ROV, and stays there.",["frame"],"rov",[c(28,"Task 1.1 The Seagrass Field Championship",find="completely inside the yellow")],props="under 15 N in water, #386 U-bolt on top")
item("t1-1-trap-out","1.1","Into the Net: return the old crab trap",5,"The old trap is taken out of the water and placed on the pool deck.",["frame"],"rov",[c(28,"Task 1.1 The Seagrass Field Championship",find="placing it on the pool")])
# ---- Task 1.2
item("t1-2-program","1.2","Mid-water Play by Play: develop the program",5,"Submit an explanation of your species program before the event and bring a printed copy to the station.",["imaging","documentation"],"rov",[c(29,"Task 1.2 Mid-water play by play",find="explanation of program")])
item("t1-2-identify","1.2","You Make the Call: identify species",20,"Mark every species of interest in the 45 second video and make a table with first and last time seen. Autonomous program 20, manual spreadsheet 10.",["imaging"],"rov",[c(30,"Task 1.2 Mid-water play by play",find="annotated table"),c(25,T1,find="Autonomously – 20 points")],detail="20 autonomous, 10 manual")
# ---- Task 1.3
item("t1-3-node","1.3","Anchor the Starting Block: install the primary node",10,"The milk crate node is completely inside the orange 35 cm square, not touching the ROV, not resting on the pipe, and stays there.",["frame"],"rov",[c(31,"Task 1.3 Deep Sea Relay",find="35 cm x 35 cm")],props="under 20 N in water")
item("t1-3-cover","1.3","Power Play: remove the generator cover",5,"The cover is off the generator port and no longer touching the ROV.",["frame"],"rov",[c(31,"Task 1.3 Deep Sea Relay",find="removing the cover")])
item("t1-3-power","1.3","Power Play: install the power connector",5,"The node's 2 inch connector is inside the generator's 3 inch port, no longer touching the ROV, and stays in.",["frame"],"rov",[c(32,"Task 1.3 Deep Sea Relay",find="2-inch connector no longer in contact")])
item("t1-3-sensor","1.3","Sensor, Set, Match: install the pressure and tilt sensor",5,"All three legs are completely inside the red 50 cm square and stay there.",["frame","rov-sensors"],"rov",[c(32,"Task 1.3 Deep Sea Relay",find="three legs of the sensor")],props="under 30 N in water")
item("t1-3-connect","1.3","Sensor, Set, Match: connect to the node",5,"The sensor's connector is no longer touching the ROV and its two half inch pipes are inside the node's two 1 and a half inch pipes.",["frame","rov-sensors"],"rov",[c(32,"Task 1.3 Deep Sea Relay",find="1 ½-")])
item("t1-3-level","1.3","Sensor, Set, Match: level the sensor",15,"On the bottom, turn the leg tees until the bubble is completely inside the 2 degree circle, and show the judge.",["rov-sensors"],"rov",[c(33,"Task 1.3 Deep Sea Relay",find="2o circle"),c(32,"Task 1.3 Deep Sea Relay",find="bottom of the pool")])
# ---- Task 2.1
item("t2-1-identify","2.1","Debris on the Track: identify the damaged area",5,"Show the judge the black tape (3 cm by 0.5 cm) on a video screen.",["imaging"],"rov",[c(34,"Task 2.1 Solar Panel Pit Stop",find="3 cm x 0.5 cm")])
item("t2-1-breaker-off","2.1","Raise the Red Flag: disengage the breaker",5,"Rotate the handle 90 degrees so the blue LED goes off, and show the judge.",["frame"],"rov",[c(35,"Task 2.1 Solar Panel Pit Stop",find="rotate a handle 90")])
item("t2-1-unplug","2.1","Raise the Red Flag: disconnect main power",5,"Pull the 2 inch plug from the 3 inch socket so the green LED goes off, and show the judge.",["frame"],"rov",[c(35,"Task 2.1 Solar Panel Pit Stop",find="remove the power plug from the socket")])
item("t2-1-remove","2.1","Enter the Pits: remove the damaged panel",5,"The damaged panel is on the pool deck. It has a #386 U-bolt to carry.",["frame"],"rov",[c(35,"Task 2.1 Solar Panel Pit Stop",find="#386 U-bolt")],props="under 10 N in water")
item("t2-1-install","2.1","Enter the Pits: install the new panel",15,"The new panel is between the two parallel half inch pipes, about 3.5 cm apart, with its 2 inch pipe touching both, and no longer touching the ROV.",["frame"],"rov",[c(35,"Task 2.1 Solar Panel Pit Stop",find="approximately 3.5 cm apart")])
item("t2-1-plug","2.1","Wave the Green Flag: reconnect main power",5,"Plug the 2 inch plug into the socket so the green LED comes on, and show the judge.",["frame"],"rov",[c(36,"Task 2.1 Solar Panel Pit Stop",find="reconnect main power")])
item("t2-1-breaker-on","2.1","Wave the Green Flag: re-engage the breaker",5,"Rotate the handle back 90 degrees so the blue LED comes on. Both LEDs must stay on for the rest of the run.",["frame"],"rov",[c(36,"Task 2.1 Solar Panel Pit Stop",find="reengage the breaker")])
# ---- Task 2.2
item("t2-2-locate","2.2","Locate: move to the blue square",5,"The ROV is on the bottom with at least one part inside the 1 m blue square, and the judge sees it.",["frame"],"rov",[c(36,"Task 2.2 Orbital Fumble Recovery",find="1 meter x 1 meter square")])
item("t2-2-secure","2.2","Secure: recover the tool",15,"After the judge confirms, a teammate throws the tool in and the ROV catches it. Before it touches bottom or a prop is 15, after is 5.",["frame"],"rov",[c(37,"Task 2.2 Orbital Fumble Recovery",find="before any part of the tool")],detail="15 before the tool hits bottom, 5 after")
item("t2-2-return","2.2","Protect and Advance: return the tool",5,"The tool is on the pool deck.",["frame"],"rov",[c(37,"Task 2.2 Orbital Fumble Recovery",find="placing the tool on the pool deck")])
# ---- Task 2.3
item("t2-3-eye","2.3","Video Assistant Referee: find the hurricane eye",5,"Report the eye's latitude and longitude in degrees, minutes and seconds, within 5 arcminutes, on your only try.",["scoring"],"rov",[c(37,"Task 2.3 Video Review",find="5 arcminutes")])
item("t2-3-plot","2.3","Use the Telestrator: plot eight data points",5,"Show the judge all eight points on mapping software on a display.",["scoring"],"rov",[c(38,"Task 2.3 Video Review",find="Google Earth, ArcGIS Earth")])
item("t2-3-track","2.3","Use the Telestrator: detailed track",5,"An image where each point shows its wind speed and a Saffir-Simpson key is included. It may be combined with the plot.",["scoring"],"rov",[c(39,"Task 2.3 Video Review",find="Saffir-Simpson"),c(40,"Task 2.3 Video Review",find="may combine the plotting")])
item("t2-3-ai","2.3","Expert Analysis: AI predicted path graphic",5,"Use the data to write a prompt that makes a graphic of the predicted path with at least four estimated points past the last data point, and show the judge.",["scoring"],"rov",[c(41,"Task 2.3 Video Review",find="four estimated points")])
# ---- Task 2.4
item("t2-4-dock","2.4","1st Down Completion: dock the cargo payload",20,"Carry the payload by its U-bolt and insert its 2 inch pipe in the docking bay port. Autonomous from the surface with no pilot input is 20, manual is 10.",["imaging","frame"],"rov",[c(42,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="hands-off"),c(34,T2,find="Maneuver Cargo Payload")],detail="20 autonomous, 10 manual",props="under 10 N in water")
# ---- Task 2.5
item("t2-5-sgant","2.5","Call in the Play: install the SGANT",10,"Both sections of the SGANT base go through the slot and sit below it, no longer touching the ROV, and stay in.",["frame"],"rov",[c(43,"Task 2.5 Call in the Play",find="Install the new SGANT")],props="under 10 N in water")
item("t2-5-link","2.5","Call in the Play: connect the power and communications link",5,"The link's half inch pipe is inside the 1 and a quarter inch port, no longer touching the ROV, and stays in.",["frame"],"rov",[c(43,"Task 2.5 Call in the Play",find="1 ¼-")])
# ---- Task 2.6
item("t2-6-protocol","2.6","The Crew is Working: describe the loss of communication protocol",5,"Submit the protocol document early (by May 20) and show it at the mission station.",["documentation","rov-sensors"],"rov",[c(44,"Task 2.6 Technical Difficulties",find="should include the")])
item("t2-6-surface","2.6","Trying our Best to Restore Systems: surface after communications are cut",20,"From the blue square on the bottom, cut communications (not power) and be hands-free until the ROV breaks the surface. Fully autonomous 20, a timed program started first 10, buoyancy alone 5.",["rov-sensors","imaging"],"rov",[c(44,"Task 2.6 Technical Difficulties",find="Fully Autonomous"),c(45,"Task 2.6 Technical Difficulties",find="Buoyancy: Companies")],detail="20 autonomous, 10 initiate program, 5 buoyancy")
item("t2-6-signal","2.6","Back on the Air: signal to the mission station",5,"After surfacing, give the signal named in your documentation. It may not start before the ROV surfaces.",["rov-sensors"],"rov",[c(45,"Task 2.6 Technical Difficulties",find="signal to the shore side station")])
# ---- Task 3
item("t3-plan","3","Game Plan: design and build a float",5,"Submit a non-ROV device document that meets DOC-004 and bring the float to the station. The manual's wording may require a buoyancy engine for these points.",["float-em","documentation"],"float",[c(47,T3,find="Companies will receive 5 points for"),c(62,"2.2.1 Safety documentation requirements","DOC-004")],low=True)
item("t3-checkin","3","Mic'd Up: the float talks to the station before diving",5,"At least one defined data packet appears on the station display after deployment and before the first profile.",["float-sensors"],"float",[c(48,T3,find="Successfully transmitting the information")])
item("t3-profile","3","Execute: complete a vertical profile (per profile, up to two)",10,"Start on the surface, go down to 4.0 m or more, come back up and break the surface. Buoyancy engine 10, other mechanism 5, for each of two profiles.",["float-em"],"float",[c(49,T3,find="breaking the surface once again")],detail="10 with a buoyancy engine, 5 with another mechanism, per profile")
item("t3-send","3","Execute: send the profile data (per profile)",5,"Show at least 10 data packets from the profile on a screen.",["float-sensors"],"float",[c(49,T3,find="at least 10 data packets")],detail="5 per profile")
item("t3-hold","3","Execute: hold 2.0 m for 30 seconds (per profile)",5,"Seven sequential packets, 5 seconds apart, with the top of the float between 1.67 and 2.33 m.",["float-em","float-sensors"],"float",[c(49,T3,find="2.33 meters"),c(50,T3,find="entirely new 30 second period")],detail="5 per profile")
item("t3-readings","3","Execute: temperature and light at each depth (per profile)",5,"Nine packets, one at each of 4.0 down to 0.0 m in 0.5 m steps within 20 cm, each with temperature within 2.0 C and a light reading.",["float-sensors"],"float",[c(50,T3,find="within 2.0")],detail="5 per profile")
item("t3-bottom","3","Penalty: float touches the bottom",-5,"Lose 5 points once per vertical profile, however many times it touches.",["float-em"],"float",[c(49,T3,find="Companies can only get one penalty")],detail="-5 per profile")
item("t3-graph-temp","3","Review the Play: graph temperature against depth",5,"Made on a computer with temperature across the bottom and depth up the side, from one profile's data, and finished inside the 15 minute run.",["float-sensors"],"float",[c(53,T3,find="depth on the Y axis"),c(53,T3,find="Graphing of data must occur")])
item("t3-graph-light","3","Review the Play: graph light against depth",5,"Made on a computer with light across the bottom and depth up the side, from float data that covers every required depth.",["float-sensors"],"float",[c(53,T3,find="graph light")])
item("t3-fallback","3","Fallback: graph MATE's data instead",10,"If there is no float or it fails to communicate, ask for MATE data and graph both for 5 points each. You forfeit the points for sending packets, taking readings and graphing your own data.",["float-sensors"],"float",[c(53,T3,find="forfeit the opportunity")],detail="5 for each graph")
# ---- outside the three tasks
item("x-size","extra","Size score",30,"Total of length, width and height with everything attached. Under 100 cm earns 30, then 10, 5, 0. Measured before each run at the World Championship.",["frame","scoring"],"rov",[c(24,"Size and Weight Restrictions",find="100.1 to 130 cm")],detail="30 under 100 cm total")
item("x-weight","extra","Weight score",30,"Weight in air of the ROV with all tools. Under 6 kg earns 30, then 10, 5, 0. The tether, topside box, float and removable independent sensors are left out.",["frame","scoring"],"rov",[c(24,"Size and Weight Restrictions",find="6.01 - 10 kg")],detail="30 under 6 kg")
item("x-org","extra","Organizational and operational effectiveness",10,"Teamwork, communication, project management, problem solving and system design and control, scored on a rubric posted by March 1, 2027.",["scoring"],"team",[c(24,"Product Demonstration",find="posted by March 1, 2027")])
item("x-jsea","extra","JSEA presented at the station",5,"Give the product demonstration judges your JSEA before setup. No JSEA means no run.",["safety","documentation"],"team",[c(57,"2.1 Jobsite Safety and Environment Analysis",find="5 points on their product demonstration")])

SO = "Scoring Overview"
item("x-review","extra","Initial safety and documentation review",20,"Safety inspectors review the documents sent before the event, and violations must be answered.",["safety","documentation","scoring"],"team",[c(6,SO,find="Initial Safety and Documentation Review"),c(60,"2.2 Safety Pre-Inspection",find="This inspection will be worth 20")])
item("x-workmanship","extra","Safety and workmanship inspection",50,"One workmanship inspection, 5 to 10 points lost per issue. Safety is pass or fail with three tries.",["safety","scoring"],"team",[c(6,SO,find="Safety and Workmanship Inspection"),c(66,"2.3.2 Safety Inspection Points",find="5 to 10 points per issue")])
item("x-jsea-review","extra","JSEA review",10,"The JSEA is reviewed as part of the safety scoring.",["safety","documentation","scoring"],"team",[c(6,SO,find="Jobsite Safety and Environment Analysis"),c(57,"2.1 Jobsite Safety and Environment Analysis",find="describes job tasks")])
item("x-tech","extra","Technical documentation",100,"25 pages including the SID. Judged by professionals. No AI writing it.",["documentation","scoring"],"team",[c(6,SO,find="Technical documentation"),c(96,"4.2 Technical Documentation",find="limited to 25 pages")])
item("x-pres","extra","Engineering presentation",100,"15 minutes plus up to 15 minutes of questions, every student ready. No slide shows.",["documentation","scoring"],"team",[c(6,SO,find="Engineering presentations"),c(96,"4.3 Engineering Presentation",find="15 minutes to deliver")])
item("x-market","extra","Marketing display",60,"Digital copy due May 20, then a printed display of at most 36 by 48 inches at the event.",["documentation","scoring"],"team",[c(6,SO,find="Marketing displays"),c(99,"4.4 Marketing Display",find="submit a digital copy")])
item("x-spec","extra","Company spec sheet",20,"One page snapshot of the company and the ROV.",["documentation","scoring"],"team",[c(6,SO,find="Company Spec Sheet"),c(94,"4.1 Company Spec Sheet",find="Total student-hours")])
item("x-csr","extra","Corporate responsibility",20,"Optional outreach document: education, community, environment, knowledge sharing.",["documentation","scoring"],"team",[c(6,SO,find="Corporate Responsibility"),c(100,"4.5 Corporate Responsibility",find="up to 20 points")])

# fields the plans need: per-profile float steps count twice, penalties and fallbacks are not points to win, and flags
for e in K:
    if e["id"] in ("t3-profile","t3-send","t3-hold","t3-readings"): e["per_profile"] = True
    if e["id"] in ("t3-bottom","t3-fallback"): e["counts"] = False
    if e["id"] == "t2-3-ai": e["flag"] = "Uses AI to make the predicted-path graphic. Check school policy before the class does this step."
    if e["id"] == "t3-plan": e["flag"] = "The manual words this as a document that shows a buoyancy engine. Ask MATE how a float without one is scored."
write("tasks.json", K)
