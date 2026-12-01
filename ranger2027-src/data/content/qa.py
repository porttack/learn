# Source for qa.json. Run: python3 -I data/content/qa.py  (writes qa.json next to it)
# Each entry: (tags, vehicle, question, answer, [cite...]); cite = (doc, printed_page, section, rule_or_None)
import json
from pathlib import Path
M, F = "m2027", "f2027"
def c(page, section, rule=None, doc=M, find=None):
    """find = a short phrase (a few words) that must appear on that printed page; the checker verifies it."""
    d = {"doc": doc, "printed_page": page, "section": section}
    if rule: d["rule"] = rule
    if find: d["find"] = find
    return d

E = []
def q(tags, vehicle, question, answer, cites, low=False):
    e = {"id": f"qa-{len(E)+1:03d}", "tags": tags, "vehicle": vehicle, "q": question, "a": answer, "cite": cites}
    if low: e["confidence"] = "low"
    E.append(e)

SW = "Size and Weight Restrictions"
# ---------- frame and physical ----------
q(["frame","scoring"],"rov","What is the biggest any single side of the ROV can be?",
  "90 cm. A vehicle with any one dimension over 90 cm cannot compete in the product demonstration.",
  [c(68,"3.2.2 Size and Weight","MECH-002"), c(24,SW)])
q(["frame"],"rov","What is the maximum ROV weight?",
  "22 kg in air. A heavier vehicle is not allowed to compete.",
  [c(68,"3.2.2 Size and Weight","MECH-002")])
q(["frame","scoring"],"rov","How is the size score worked out?",
  "Add the length, width and height of everything on the vehicle. Under 100 cm earns +30, 100.1 to 130 cm earns +10, 130.1 to 160 cm earns +5, and more than 160.1 cm earns 0.",
  [c(23,SW), c(24,SW)])
q(["frame","scoring"],"rov","What are the weight score tiers?",
  "Under 6 kg earns +30, 6.01 to 10 kg earns +10, 10.01 to 15 kg earns +5, and 15.01 to 22 kg earns 0.",
  [c(24,SW)])
q(["frame","scoring"],"rov","What is the most we can earn from size and weight together?",
  "60 points: 30 for being under 100 cm total size plus 30 for being under 6 kg.",
  [c(5,"Scoring Overview"), c(24,SW)])
q(["frame","scoring"],"rov","Does the tether count toward the ROV weight or size?",
  "No. The tether, the topside control system, the float, and independent sensors that can be removed from the ROV are all left out of the weight. The size and weight measurement also leaves out the tether.",
  [c(22,SW)])
q(["frame","scoring"],"rov","When and where is the ROV measured at the World Championship?",
  "In the on-deck circle, right before each product demonstration. This is new for 2027. The numbers go on the score sheet for that run. Regionals may do it differently.",
  [c(22,SW)])
q(["frame"],"rov","Can we take a manipulator arm off for the size measurement?",
  "Yes, you can detach tools and set them next to, on top of, or inside the frame, but every tool you will use must be there when it is measured. You can reinstall detached parts during the 5 minute setup, and you cannot add anything that was not measured.",
  [c(23,SW)])
q(["frame","safety"],"rov","Can we use a hand lift or lever to launch and recover the ROV?",
  "No. New for 2027: hand powered lifts and levers are out, as are winches and cranes. The ROV, float and independent sensors go in and out of the pool by hand.",
  [c(69,"3.2.4 Vehicle Deployment and Recovery","MECH-004")])
q(["frame","safety"],"rov","How must thruster propellers be guarded?",
  "Every propeller needs a guard that fully surrounds it and sticks out at least 2 mm in front of and behind it. Openings must be covered with mesh smaller than 12.5 mm, so a finger cannot touch the propeller. Without guards the ROV fails inspection.",
  [c(69,"3.2.5 Propellers","MECH-006")])
q(["frame","safety"],"rov","What counts as a sharp edge, and how do we cut cable ties?",
  "Anything that could hurt a person or the environment, including a cut zip tie with a spiky end. MATE suggests flush cutters so the cut end is smooth. Glass is banned on the pool deck, which includes monitors with glass faces.",
  [c(69,"3.2.6 Sharp Edges and Pinch Points","MECH-007")])
q(["frame","safety"],"rov","Are gears allowed on the ROV?",
  "Yes, but they must be shrouded so a finger cannot reach the turning gears. A solid cover or mesh smaller than 12.5 mm works.",
  [c(69,"3.2.6 Sharp Edges and Pinch Points","MECH-008")])
q(["frame","safety"],"rov","How deep must electronics housings be rated?",
  "At the World Championship every electronics housing on the ROV must work down to 6 meters.",
  [c(68,"3.2.1 Materials","MECH-001")])
q(["frame","connectors-tether"],"rov","How long should the tether be?",
  "Add three distances: the station to the pool edge (up to 3 m), the pool depth (up to 3.1 m), and how far out the farthest prop can be from the side (up to 8 m). Regional pools can be different, so ask your regional coordinator.",
  [c(68,"3.2.3 Tether Length","MECH-003R")])

# ---------- power, fuse, SID ----------
q(["wiring-sid"],"rov","What voltage does the MATE supply give the ROV?",
  "A nominal 12 V that can run as high as 14.8 V, so design for 14.8 V. At the World Championship it comes from isolated power supplies.",
  [c(70,"3.3 Electrical","ELEC-002R")])
q(["wiring-sid"],"rov","Can we boost the voltage above 12 V anywhere on the ROV?",
  "No. You can use any voltage up to 12 V, but you may not step it up anywhere. That is why sonar units with a boost converter are not allowed.",
  [c(70,"3.3 Electrical","ELEC-005R"), c(70,"3.3 Electrical","ELEC-006R")])
q(["wiring-sid"],"rov","What is the current limit for the ROV?",
  "25 A at 12 V.",
  [c(75,"3.3.3 Current","ELEC-008R")])
q(["wiring-sid","safety"],"rov","What kind of fuse do we have to use on the ROV?",
  "An ATO blade fuse or a MINI blade fuse. The color must match the standard color code for the amps. A company without a proper blade fuse does not pass safety inspection.",
  [c(75,"3.3.3 Current","ELEC-008R")])
q(["wiring-sid","safety"],"rov","How do we pick our fuse size in 2027?",
  "Put the ROV in water, run full down and full forward on all motors, and read the full load amps (FLA) with an ammeter. Photograph the highest reading, then use the fuse size from the table. Do not add up individual part currents.",
  [c(75,"3.3.3 Current","ELEC-008R")])
q(["wiring-sid","safety"],"rov","What fuse do we need for each FLA range?",
  "Under 10.5 A uses a 10 A red fuse. 10.6 to 15.5 A uses 15 A blue. 15.6 to 20.5 A uses 20 A yellow. 20.6 to 26.3 A uses 25 A clear.",
  [c(75,"3.3.3 Current","ELEC-008R")])
q(["wiring-sid","safety"],"rov","What if our measured FLA is more than the fuse allowance?",
  "You must limit the ROV's current so the fuse does not blow during the run. The manual's example is capping the PWM sent to the thrusters.",
  [c(75,"3.3.3 Current","ELEC-008R"), c(76,"3.3.3 Current",find="limiting the maximum PWM")])
q(["wiring-sid","safety"],"rov","How close does the fuse have to be to the Anderson plug?",
  "Within 30 cm of the connection to the MATE 12 V supply, and you should be ready to show the distance with a ruler. Nothing else may sit between the Anderson connection and the fuse.",
  [c(76,"3.3.3 Current","ELEC-009R",find="no other components between"), c(63,"2.2 Safety Pre-Inspection",find="use a ruler to show this distance")], low=True)
q(["wiring-sid","safety"],"rov","How many spare fuses can we use during a run?",
  "One replacement is allowed. If the second fuse blows, the run is over and no more points count. MATE does not supply fuses, so bring enough of every size you might need.",
  [c(76,"3.3.4 Power Connections","ELEC-009R")])
q(["wiring-sid","connectors-tether"],"rov","What connector do we use to plug into the MATE power supply?",
  "Red and black Anderson Powerpoles, crimped on with a proper mechanical crimper. The red and black pieces must be attached to each other, and loose ones fail inspection. MATE does not provide connectors or adapters.",
  [c(76,"3.3.4 Power Connections","ELEC-010R")])
q(["wiring-sid","safety"],"rov","What happens if the power supply's own protection trips during our run?",
  "The judges assume there is an electrical fault in your ROV. The lead safety inspector decides whether you may continue and whether the ROV must be inspected again.",
  [c(75,"3.3.3 Current","ELEC-008R"), c(76,"3.3.3 Current",find="integrated circuit protection")])
q(["wiring-sid","documentation"],"rov","What must the electrical SID look like?",
  "One page of 8.5 by 11 inches, drawn in a CAD program (no hand drawing), using ANSI, NEMA or IEC symbols, with a fuse symbol. It has an above-water section and a below-water section.",
  [c(60,"2.2.1 Safety documentation requirements","DOC-001")])
q(["wiring-sid","documentation"],"rov","Do we put our FLA on the SID?",
  "Yes. The SID shows the measured in-water FLA and the fuse size chosen, instead of fuse calculations. This replaced fuse math in 2026. The same numbers go in the company safety review, and a SID without them loses points.",
  [c(60,"2.2.1 Safety documentation requirements","DOC-001"), c(75,"3.3.3 Current","ELEC-008R"), c(76,"3.3.3 Current",find="SIDs without FLA values")])
q(["wiring-sid","safety"],"rov","Can the ROV carry its own batteries?",
  "Not the main ROV. All its power must come through the tether from the MATE supply. Onboard batteries are for non-ROV devices like the float.",
  [c(79,"3.4 Onboard Electrical Power","ELEC-019R")])
q(["wiring-sid","safety"],"rov","How fast must the ROV stop if it loses its surface supply?",
  "In less than 5 seconds. That covers electrical, air and fluid power, so capacitors and accumulators have to be sized so they do not keep things running.",
  [c(79,"3.5 Power Shutdown","ELEC-020R")])

# ---------- connectors, tether, control box ----------
q(["connectors-tether","safety"],"rov","Is electrical tape enough to seal a connection?",
  "No. A connection that touches water must be truly sealed with something like silicone RTV, hot melt glue, epoxy, self-vulcanizing tape, or a housing. Tape alone does not count.",
  [c(78,"3.3.6 Exposed Connections and Disposable Motors","ELEC-017R")])
q(["connectors-tether","safety"],"rov","What strain relief do we need where the tether meets the ROV?",
  "A real strain relief connector that wires pass through. Tape, glue and zip ties are not acceptable. You should be able to lift the ROV by the tether without damaging the connection.",
  [c(83,"3.7 Control Systems","ELEC-024R")])
q(["connectors-tether"],"rov","What ratings must our connectors have?",
  "They must be made for the job, rated at or above the voltage and current used. AC rated connectors must not be used on DC.",
  [c(84,"3.7 Control Systems","ELEC-025R")])
q(["connectors-tether","safety"],"rov","What do wires entering the topside control box need?",
  "Both strain relief and abrasion relief on every wire that goes through the box wall.",
  [c(70,"3.2.7 Wire Connections to the Control Box","MECH-009")])
q(["connectors-tether","safety"],"rov","What if wires go over the top of an open control box lid?",
  "The lid must be held open by a solid support, such as a spring, so it cannot close on the wires. A wedge that could fall out does not count. This rule is new for 2027.",
  [c(70,"3.2.7 Wire Connections to the Control Box","MECH-010")])
q(["connectors-tether","safety"],"rov","How must the connections inside the control box be protected?",
  "While the ROV is in use, every connection in the box must be covered or shielded to the IP-30 level (openings under 2.5 mm). Guards must be in place whenever the box has power.",
  [c(83,"3.7 Control Systems","ELEC-022R")])

# ---------- imaging ----------
q(["imaging"],"rov","Do we have to use cameras to pilot the ROV?",
  "Yes. Pilots lose points for looking into the pool while driving.",
  [c(84,"3.8.2 Cameras","CCC-004R")])
q(["imaging","wiring-sid"],"rov","How do we power a USB camera?",
  "From the MATE supply, usually through a USB extender with its own power input at the ROV end. A USB camera plugged straight into a laptop is not allowed. Show the camera power on your SID.",
  [c(84,"3.8.2 Cameras","CCC-004R"), c(85,"3.8.2 Cameras",find="USB cameras plugged directly into laptops")])
q(["imaging"],"rov","How many video screens can we use?",
  "Up to three live video screens, plus up to three more for status and sensor data. Taking a phone photo of a screen does not count as an extra display.",
  [c(85,"3.8.3 Displays","CCC-005R")])
q(["imaging"],"rov","Do we need an HDMI splitter at the station?",
  "At the World Championship, you should include one so officials can put your ROV camera view on the livestream. This is new for 2027. MATE supplies an HDMI connection box and a 2 m cable at the station.",
  [c(78,"3.3.5 Tether Voltages",find="HDMI splitter"), c(77,"3.3.5 Tether Voltages","ELEC-016R")])
q(["imaging","frame"],"rov","Can we use a camera that floats free of the ROV?",
  "No. Free floating cameras are not allowed. A camera for a bird's eye view is fine if it is hard connected to the vehicle frame, and wiring does not count as the hard connection.",
  [c(67,"3.1 Operational","OPER-001")])

# ---------- sensors / tasks ----------
q(["rov-sensors","scoring"],"rov","How does the turbidity report work?",
  "Report the sample's turbidity in NTU and also the level it falls in. The level must match the sample. Levels: ZERO under 5, LOW 5.01 to 40, MEDIUM 40.01 to 500. Other units must be converted to NTU.",
  [c(28,"TASK 1: Zone Defense: Protecting the Pacific")])
q(["rov-sensors","scoring"],"rov","How many points is leveling the pressure and tilt sensor worth?",
  "15 points, the biggest part of Task 1.3. The task also gives 5 for installing it in the right place and 5 for connecting it to the primary node.",
  [c(25,"TASK 1: Zone Defense: Protecting the Pacific")])

# ---------- float ----------
q(["float-em"],"float","How big can the float be?",
  "Under 60 cm tall and under 18 cm in diameter, length or width, for the whole mission. The height limit was 1 m in 2026.",
  [c(53,"TASK 3: The Vertical Game: MATE Floats! 2027"), c(9,"Float Specifications", doc=F)])
q(["float-em","safety"],"float","How can the float be powered?",
  "Only by onboard batteries, never from the surface. Maximum 12 V and 5 A, and everything runs through a single fuse.",
  [c(71,"3.3.1 Non-ROV Device Power Specifications","ELEC-NRD-001")])
q(["float-em","safety"],"float","What batteries are allowed in the float?",
  "NiMH or AGM only. Alkaline cells are out, high discharge LiPo is out, and 12 V outdoor rechargeable batteries are out. Batteries must not be loose inside the container.",
  [c(71,"3.3.1 Non-ROV Device Power Specifications","ELEC-NRD-003")])
q(["float-em","safety"],"float","What are the float fuse rules?",
  "One fuse that shuts everything off if it blows, at most 5 A, mounted within 5 cm of the battery positive terminal. You must be able to read its amp rating by looking through a clear housing or right after opening the case.",
  [c(72,"3.3.1 Non-ROV Device Power Specifications","ELEC-NRD-004")])
q(["float-em","safety"],"float","How does the float battery housing relieve pressure?",
  "Two ways. An end cap that pops off, with a seal at least 2.5 cm across, or a store-bought relief valve set to 15 PSI at most. For a valve, send its specs to the Competition Technical Manager by May 1, 2027, or at least 2 weeks before your regional if that is sooner.",
  [c(73,"3.3.1 Non-ROV Device Power Specifications","ELEC-NRD-006"), c(74,"3.3.1 Non-ROV Device Power Specifications",find="Competition Technical Manager by May")])
q(["float-em","scoring"],"float","How many points is the float mission worth, and how do the profile points work?",
  "70 points total. Each of two profiles earns 10 for a buoyancy engine (5 for another mechanism), 5 for sending data, 5 for holding depth and 5 for correct temperature and light data. Building the float earns 5, the pre-dive check-in 5, and the two graphs 5 each. Touching the bottom costs 5 per profile.",
  [c(46,"TASK 3: The Vertical Game: MATE Floats! 2027")])
q(["float-em","float-sensors","scoring"],"float","How long must the float hold 2.0 m, and how close?",
  "30 seconds with the top of the float within 33 cm of 2.0 m. If it drifts out, the 30 seconds starts over. You show seven packets in a row at the right depth.",
  [c(49,"TASK 3: The Vertical Game: MATE Floats! 2027"), c(50,"TASK 3: The Vertical Game: MATE Floats! 2027")])
q(["float-sensors","scoring"],"float","Where must the float take readings on the way up?",
  "Every 0.5 m from 4.0 m to the surface, each within 20 cm of its depth. Temperature must be within 2.0 C of the true value, and each reading needs a light value.",
  [c(50,"TASK 3: The Vertical Game: MATE Floats! 2027")])

if __name__ == "__main__":
    import glob
    here = Path(__file__).parent
    for batch in sorted(glob.glob(str(here / "qa_b*.py"))):
        exec(compile(open(batch).read(), batch, "exec"), globals())
    Path(__file__).with_name("qa.json").write_text(json.dumps(E, indent=1, ensure_ascii=False) + "\n")
    ids = [e["id"] for e in E]; assert len(ids) == len(set(ids))
    print(len(E), "entries")
