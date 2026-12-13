# Source for autonomy.json: the "What wants to be autonomous in 2027" section.
# Facts about autonomy come from the manual (cited, checked). Items marked judgment say so on the page.
# Run: python3 -I data/content/autonomy_src.py
exec(open(__file__.replace("autonomy_src.py","_lib.py")).read())
TASKS = {e["id"]: e for e in json.loads((HERE / "tasks.json").read_text())}
PLAN = json.loads((HERE / "plans" / "plan-b.json").read_text())
PB = {e["item"]: e for e in PLAN if e["kind"] == "assignment"}
A = []
T1, T12, T24, T26, T3 = "TASK 1: Zone Defense: Protecting the Pacific", "Task 1.2 Mid-water play by play", "Task 2.4 Catch the Pass: Cargo Payload Docking", "Task 2.6 Technical Difficulties", "TASK 3: The Vertical Game: MATE Floats! 2027"
def L(text, *cites): return {"text": text, "cite": list(cites)}
def pts(i): return TASKS[i]["points"]
def design_codes(*items):
    out = []
    for i in items:
        a = PB[i]
        for d in [a["primary"], *a["supporting"]]:
            if d not in out: out.append(d)
    return out

# the numbers the whole section leans on, read from the task list so they cannot drift
assert (pts("t1-2-program"), pts("t1-2-identify"), pts("t2-4-dock"), pts("t2-6-protocol"), pts("t2-6-surface"), pts("t2-6-signal")) == (5, 20, 20, 5, 20, 5)
PREMIUM = {"species": 20 - 10, "docking": 20 - 10, "surfacing": 20 - 10}        # autonomous score minus the next best way
FULL = 20 + 20 + 20

def opp(slug, title, task, blurb, steps, defn, who_starts, how, rules, docs, practice, plan_items, before, tags, vehicle="rov"):
    A.append({"id": f"aut-{slug}", "kind": "opportunity", "slug": slug, "title": title, "task": task, "blurb": blurb, "steps": steps,
              "definition": defn, "who_starts": who_starts, "how": how, "rules": rules, "docs": docs, "practice": practice,
              "plan_b": design_codes(*plan_items), "before": before, "premium": PREMIUM.get(slug), "tags": tags, "vehicle": vehicle, "no_cite": True})

# ---------------------------------------------------------------- 1. species in a video (Task 1.2)
opp("species", "Identify species in a video", "Task 1.2 Mid-water play by play",
 "A program finds the organisms in a 45 second video, boxes them, and writes a table of when each was first and last seen. Done by a program it earns 20 points, done by a person 10.",
 [{"name": "Develop the program (submit the explanation and bring a printed copy)", "points": 5, "alts": []},
  {"name": "Identify the species of interest", "points": 20, "alts": [{"label": "by hand in a spreadsheet", "points": 10}]}],
 L("The program runs on its own, draws the boxes on its own and fills the table on its own. A person may load the video and press start.", c(30,T12,find="manually input the mp4 video"), c(30,T12,find="autonomously providing an annotated")),
 L("A person loads the 45 second video and starts the program. After that the boxes and the table must come from the program.", c(30,T12,find="manually input the mp4 video")),
 [L("MATE gives you a 45 second mp4 on a USB type A thumb drive when the run starts.", c(29,T12,find="45 second .mp4")),
  L("Draw a box around any organism that is not marine snow. You do not have to say what species it is.", c(29,T12,find="bounding box around any organism"), c(29,T12,find="not required to identify")),
  L("You may use one box color for a sure species and another for a possible one.", c(30,T12,find="different colored bounding boxes")),
  L("The table lists every species of interest with the time it first appears and the time it disappears.", c(30,T12,find="annotated table")),
  L("Show the judge the program running over the whole video, and the table, before time ends.", c(30,T12,find="running on the entire video"))],
 [L("Marine snow, the small white drifting particles, must not be boxed. A species that looks like snow can be marked as possible because of how it moves.", c(29,T12,find="marine snow")),
  L("Doing it by hand earns 10 points, but the data must go into a computer spreadsheet, not onto paper.", c(31,T12,find="cannot show the judge a")),
  L("The program must be in the early documents and a printed copy brought to the station for the 5 points. You may keep improving it, and what you bring may differ from what you sent.", c(29,T12,find="allowed to be different"))],
 [L("Send an explanation of the program with the other documents (May 20, 2027 at the World Championship). A regional may or may not ask for it early.", c(105,"5.1 Documentation",find="explanation of their program documentation"), c(29,T12,find="may or may not be required"))],
 [L("MATE provides practice videos and a few annotated examples ahead of the event.", c(31,T12,find="Practice videos will be available")),
  L("A simulator of the 2027 tasks is planned for late winter or early spring 2027.", c(54,"Product Demonstration Resources",find="PaleBlue simulator access link"))],
 ["t1-2-program", "t1-2-identify"],
 [L("2026 also rewarded autonomy for images: crabs counted by image recognition earned 15 points against 5 by hand.", c(32,"Task 2.1 Mitigate invasive species",doc=M26,find="Using image recognition – 15 points"))],
 ["imaging", "scoring"], vehicle="team")

# ---------------------------------------------------------------- 2. docking (Task 2.4), new in 2027
opp("docking", "Dock the cargo payload", "Task 2.4 Catch the Pass: Cargo Payload Docking",
 "The ROV carries the cargo payload into a docking bay. With a program flying it from the surface and the pilot hands-off, it earns 20 points. By hand it earns 10.",
 [{"name": "Maneuver the cargo payload into the docking bay", "points": 20, "alts": [{"label": "manually", "points": 10}]}],
 L("A computer program controls the ROV's movement and the pilot goes hands free. The ROV starts on the surface.", c(42,T24,find="hands free"), c(42,T24,find="must start on the surface")),
 L("The pilot may put the ROV anywhere on the surface and press a button or flip a switch to start. After that the pilot is hands-off the controls.", c(42,T24,find="may press a button")),
 [L("The payload is a 5 gallon bucket carried only by its #386 U-bolt, with an AprilTag on the end of the insert pipe.", c(41,T24,find="they cannot attach to any other"), c(41,T24,find="April Tag")),
  L("MATE puts a camera in the docking bay, pointing up inside a 4 inch pipe. You may use its feed or build your own bay and camera.", c(41,T24,find="MATE will provide a camera"), c(42,T24,find="inside a pipe 4-inches")),
  L("The ROV's own cameras may be blocked by the payload, so the bay camera is the guide for the pilot or the control program.", c(43,T24,find="obscured by the cargo payload")),
  L("After the insert pipe is in, the pilot may take over to release the payload.", c(42,T24,find="may resume controlling"))],
 [L("If the autonomous try fails or the payload comes out, the ROV must come back to the surface with it and start the whole process again from there.", c(42,T24,find="begin at the surface")),
  L("The payload must stay in the port for the rest of the run. If it comes out you lose the points and may try again.", c(42,T24,find="remain inserted into the port")),
  L("The payload weighs under 10 N in water.", c(43,T24,find="less than 10 Newtons")),
  L("The manual calls the insert pipe 2 inch on p. 41 and 1 inch on p. 42. Treat the size as unconfirmed.", c(41,T24,find="pipe will be located within"), c(42,T24,find="1-inch PVC pipe of the cargo"))],
 [L("A company-built bay camera counts as an independent sensor, so it needs surface power and its own SID.", c(42,T24,find="qualifies as an independent sensor"))],
 [L("MATE's practice resources and the simulator are listed with the other tasks.", c(54,"Product Demonstration Resources",find="PaleBlue simulator access link"))],
 ["t2-4-dock"],
 [L("New in 2027: the 2026 manual has no docking task. Its Task 2 was SmartAtlantic.", c(21,"RFP",doc=M26,find="SmartAtlantic Alliance"))],
 ["imaging", "frame"])

# ---------------------------------------------------------------- 3. surfacing after losing communications (Task 2.6), new in 2027
opp("surfacing", "Surface after losing communications", "Task 2.6 Technical Difficulties",
 "The crew cuts all communications to the ROV (not power). The ROV must reach the surface. By its own program it earns 20 points, with a program started before the cut 10, floating up 5.",
 [{"name": "Describe the loss of communication protocol (document)", "points": 5, "alts": []},
  {"name": "Surface after communications are cut", "points": 20, "alts": [{"label": "a program started before the cut", "points": 10}, {"label": "floating up on buoyancy", "points": 5}]},
  {"name": "Signal to the mission station after surfacing", "points": 5, "alts": []}],
 L("The vehicle's own program notices that communications are lost and then runs the thrusters to the surface. No program may be started before the cut.", c(44,T26,find="may not engage a program prior"), c(44,T26,find="recognize that communications have been lost")),
 L("Nobody starts it. The crew cuts communications and then stays completely hands free until the ROV breaks the surface.", c(45,T26,find="completely hands free")),
 [L("Park the ROV on the bottom inside the 1 m blue square, tell the judge which task you are attempting, and wait for the judge to confirm.", c(44,T26,find="1 meter x 1 meter square designated")),
  L("Then disable communications. Power stays on: the switch cuts communications only.", c(43,T26,find="but not power")),
  L("Points come when the ROV breaks the surface.", c(45,T26,find="breaks the surface of the water")),
  L("After surfacing the ROV signals the station with a message or lights. The signal may not start until after it surfaces.", c(45,T26,find="should not engage until after"))],
 [L("A program started before the cut, set to act a fixed time later, earns 10. Floating up on buoyancy alone earns 5 and needs no program.", c(44,T26,find="set period of time after"), c(45,T26,find="natural buoyancy")),
  L("A failed attempt can be repeated, but you must turn communications back on, move back into the square and start over.", c(45,T26,find="reengage communications")),
  L("LEDs that are on the whole run do not count as the signal. They must turn on after losing communications.", c(45,T26,find="must turn on after losing"))],
 [L("Send a document describing how communications are cut, what the vehicle does to return to the surface, and how it signals. Due May 20, 2027, and bring it to the station.", c(44,T26,find="should include the"), c(44,T26,find="May 20th, 2027"))],
 [L("MATE's own context for the task: positive buoyancy brings a disabled ROV up, and safety programming can command it to ascend or hold position.", c(16,"Context & Need",find="safety programming will initiate"))],
 ["t2-6-protocol", "t2-6-surface", "t2-6-signal"],
 [L("New in 2027: the 2026 manual has no loss of communications task. Its only on/off switch was for lasers.", c(86,"3.10 Laser Safety Rules",doc=M26,find="Lasers must have an on/off switch"))],
 ["rov-sensors", "wiring-sid"])

# ---------------------------------------------------------------- 4. the float (Task 3)
opp("float", "The float", "Task 3 MATE Floats!",
 "The float is not scored as autonomous, but the rules leave it no tether. It runs two dives on its own, holds a depth, takes readings and sends data.",
 [{"name": "The float mission (two vertical profiles, data and graphs)", "points": 70, "alts": []}],
 L("The manual does not use the word autonomous for the RANGER float. It says the float must operate independently.", c(54,T3,find="operate independently")),
 L("You hand-launch it at the pool side. After that it is on its own, except for any commands you send, and those must be described in the float document.", c(48,T3,find="hand-launch the float"), c(62,"2.2.1 Safety documentation requirements",find="If any commands are given")),
 [L("It must send at least one data packet before it descends, then go to 4.0 m and come back up, twice.", c(49,T3,find="may recover the float"), c(49,T3,find="breaking the surface once again")),
  L("It must hold 2.0 m, within 33 cm, for 30 seconds, measured at the top of the float.", c(49,T3,find="2.33 meters")),
  L("It takes readings every 0.5 m on the way up and sends the data when it reaches the surface.", c(51,T3,find="at 3.5 meters")),
  L("The graphs are made on a computer inside the 15 minute run.", c(53,T3,find="Graphing of data must occur"))],
 [L("No tether, airline or rope to the shore, the surface or the bottom, and the ROV may not interact with it.", c(54,T3,find="operate independently")),
  L("If the depth drifts out of range during the hold, the 30 seconds starts over.", c(50,T3,find="entirely new 30 second period")),
  L("Touching the bottom costs 5 points once per profile.", c(49,T3,find="Companies can only get one penalty"))],
 [L("The two page float document must describe the buoyancy engine, how the float communicates, and any commands sent after deployment.", c(62,"2.2.1 Safety documentation requirements","DOC-004"))],
 [L("MATE's float practice data is among the practice resources.", c(54,"Product Demonstration Resources",find="MATE Floats data practice examples"))],
 ["t3-plan", "t3-profile", "t3-hold", "t3-send"],
 [L("In 2026 the float already sent its data on its own after recovery, and under ice.", c(46,"TASK 4: MATE Floats Under the Ice",doc=M26,find="transmits data autonomously"))],
 ["float-em", "float-sensors"], vehicle="float")

# ---------------------------------------------------------------- candidates (judgment): not scored as autonomy
def cand(slug, title, task, why, caveat, tags):
    A.append({"id": f"aut-cand-{slug}", "kind": "candidate", "title": title, "task": task, "why": why, "caveat": caveat, "judgment": True, "tags": tags, "vehicle": "rov", "no_cite": True})
cand("tool", "Catching the dropped tool", "Task 2.2",
 [L("The ROV must stay on the bottom, inside a 1 m square, until the tool hits the water. Only then may it rise to catch it.", c(37,"Task 2.2 Orbital Fumble Recovery",find="company member may throw the tool")),
  L("Catching it before it touches the bottom or a prop is 15 points. After, it is 5.", c(37,"Task 2.2 Orbital Fumble Recovery",find="before any part of the tool")),
  L("The tool is negatively buoyant and is thrown in by a teammate.", c(36,"Task 2.2 Orbital Fumble Recovery",find="negatively buoyant"))],
 "The manual gives no sink rate and does not score this as autonomy. Whether a pilot is quick enough, or the ROV should climb by itself on a cue, is for practice to show.", ["frame"])
cand("transect", "Following the transect rope", "Task 1.1",
 [L("An 8 m rope carries ten numbers. The judge must be able to read each one on one of your cameras.", c(26,"Task 1.1 The Seagrass Field Championship",find="ten 2-inch numbers"), c(26,"Task 1.1 The Seagrass Field Championship",find="close enough for the station judge")),
  L("Pilots lose points for looking at the pool, so everything is done by camera.", c(84,"3.8.2 Cameras","CCC-004R"))],
 "Not scored as autonomy. Steadier steering along a line may help the pilot, but the manual rewards only what the judge can read.", ["imaging"])
cand("grid", "Comparing the seagrass images", "Task 1.1",
 [L("Two 10 by 10 grids of green and white squares. You report the net change in green squares.", c(26,"Task 1.1 The Seagrass Field Championship",find="10x10 grid"), c(27,"Task 1.1 The Seagrass Field Championship",find="62 green squares"))],
 "A small step (5 points) that a program could do from a picture. The manual only asks for the right number.", ["imaging"])
cand("hurricane", "The hurricane points", "Task 2.3",
 [L("The eight data points come on a USB thumb drive as a csv and an xls file, and as a printed sheet.", c(38,"Task 2.3 Video Review",find="as a .csv file and an .xls file")),
  L("The eye's latitude and longitude must be within 5 arcminutes, and you get one try.", c(37,"Task 2.3 Video Review",find="5 arcminutes"))],
 "Reading the file and plotting the points is a script, not an autonomous vehicle. The manual asks for the result on a display.", ["scoring"])

# ---------------------------------------------------------------- what the manual means by autonomous, and what it does not
A.append({"id": "aut-not-ai", "kind": "clarify", "title": "Autonomous is not the same as AI", "tags": ["documentation", "scoring"], "vehicle": "team", "no_cite": True,
  "lines": [
   L("The species program is not required to name species, and the manual does not require any method. Machine learning appears only as background on how researchers speed up video review.", c(29,T12,find="not required to identify"), c(10,"Request for Proposals (RFP)",find="applying machine learning")),
   L("The AI rule is about documents: the technical documentation and engineering presentation must not be written with AI.", c(94,"Part 4: Engineering & Communication",find="must not use AI to write")),
   L("One task does use AI: the hurricane prompt that makes the predicted-path graphic.", c(41,"Task 2.3 Video Review",find="four estimated points"))]})
A.append({"id": "aut-power-vs-comms", "kind": "clarify", "title": "Cutting communications is not cutting power", "tags": ["wiring-sid", "safety"], "vehicle": "rov", "no_cite": True,
  "lines": [
   L("In the loss of communications test only communications are disabled. Power stays on.", c(43,T26,find="but not power")),
   L("The separate safety rule is about the surface power supply: if the ROV is disconnected from it, everything must stop in under 5 seconds.", c(79,"3.5 Power Shutdown","ELEC-020R"))]})
write("autonomy.json", A)
print("premium over the next best way:", PREMIUM, "= %d points; the three autonomous top scores = %d points" % (sum(PREMIUM.values()), FULL))
