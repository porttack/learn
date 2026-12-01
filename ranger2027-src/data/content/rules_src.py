# Source for rules.json. Page, section and the New/Note-for-2027 flags come from the extracted manual, not from this file.
# Run: python3 -I data/content/rules_src.py
exec(open(__file__.replace("rules_src.py","_lib.py")).read())
import re
EXT = HERE.parent / "extracted"
pages = json.loads((EXT / "m2027.pages.json").read_text())
rules = {r["id"]: r for r in json.loads((EXT / "m2027.rules.json").read_text())}
HEAD = re.compile(r"^(\d\.\d+(?:\.\d+)?)\s+([A-Z][^.]{2,80})$")
def pretty(t): return t.title().replace("(C3)", "(C3)").replace("Rov","ROV").replace("Sid","SID") if t.isupper() else t
# section in force at each rule's definition line
sect_at, cur = {}, None
for p in pages:
    for ln in p["text"].splitlines():
        s = ln.strip()
        if "...." in s: continue
        m = HEAD.match(s)
        if m: cur = f"{m.group(1)} {pretty(m.group(2))}"
        m2 = re.match(r"^[\s●•\-–]*((?:MECH|ELEC(?:-NRD|-IS)?|DOC|CCC|OPER|FLUID)-\d{3}[A-Z]?)\s*:", ln)
        if m2 and m2.group(1) not in sect_at: sect_at[m2.group(1)] = cur
R = []
def r(id, title, tags, vehicle, summary):
    src = rules[id]; txt = src["text"]
    e = {"id": id, "title": title, "tags": tags, "vehicle": vehicle, "summary": summary,
         "callouts_2027_in_text": sorted({m.title() for m in re.findall(r"(New|Note) for 2027", txt, re.I)}),
         "cite": [c(src["printed_page"], sect_at[id], id)]}
    R.append(e)

# documentation
r("DOC-001","Electrical SID",["wiring-sid","documentation"],"rov","One page CAD diagram of the whole electrical system, above and below water, with ANSI, NEMA or IEC symbols and a fuse symbol. It shows the in-water FLA and fuse size instead of fuse calculations, as in 2026. Block level only, no board pins.")
r("DOC-002","Fluid power SID",["wiring-sid","documentation"],"rov","If you use fluid power, draw a one page CAD diagram with standard symbols showing regulators, valves and parts on the surface and on the ROV. It can share the electrical SID page.")
r("DOC-003","SID for non-ROV devices and independent sensors",["wiring-sid","documentation"],"team","Any electrically powered float or independent sensor needs a SID to the DOC-001 standard, with its in-water FLA and fuse size. New for 2027 the turbidity sensor and a company docking bay may be independent sensors.")
r("DOC-004","Float design document",["float-em","documentation"],"float","A 2 page write up of the float (plus a 1 page SID) with photos of the float, battery and fuse, FLA readings in waiting and buoyancy modes, the engine, communications, pressure relief, and sensors. New for 2027 it adds the buoyancy-mode meter photo, pressure relief and sensor descriptions.")
r("DOC-005","Company safety review",["safety","documentation"],"team","A document with photos that shows how the ROV meets the key safety rules: Anderson plug, fuse within 30 cm with a ruler, FLA, control box, strain relief, fluid power parts, housings, propeller guards and no sharp edges.")
# operational
r("OPER-001","One ROV, no free-floating cameras",["frame","imaging"],"rov","Build one ROV. Cameras must be hard mounted to its frame. Wires do not count as the mounting.")
r("OPER-002","Water conditions",["frame","safety"],"rov","The ROV must work in fresh chlorinated water from -2 to 30 degrees C. Treat the water as electrically conductive.")
r("OPER-003","Pool lighting",["imaging"],"rov","The pool is not covered or darkened, but a task may still need low light operation.")
r("OPER-004","Filter currents",["frame"],"rov","Pool filter outlets may create unexpected currents, depending on the venue.")
r("OPER-005","Pool bottom",["frame"],"rov","The World Championship pool has a flat, smooth bottom.")
r("OPER-006","Water level",["frame"],"rov","At the World Championship the water is level with the deck. Regional pools can differ.")
r("OPER-007","Crew size",["scoring"],"team","Three to six people run the ROV and two more run the float. No more than eight on the deck, and no more than six and two at each station.")
r("OPER-008","Calibration",["rov-sensors","scoring"],"team","Measurement devices are calibrated by company members using the maker's procedure. Mentors may not do it.")
r("OPER-009","Maintenance",["scoring"],"team","Students maintain the system at their workstation, and mentors may not work on it. The company brings all parts and equipment needed.")
# mechanical
r("MECH-001","Housing depth rating",["frame","safety"],"rov","At the World Championship, every electronics housing on the ROV must work to 6 meters.")
r("MECH-002","Size and weight limits",["frame","scoring"],"rov","No more than 22 kg in air and 90 cm in any one dimension. You must carry the ROV yourselves and be able to hand launch it. Smaller and lighter ROVs score extra.")
r("MECH-003R","Tether length",["connectors-tether","frame"],"rov","Plan for a pool up to 3.1 m deep, props up to 8 m from the side, and a station up to 3 m from the edge. Add the three distances for tether length.")
r("MECH-004","Launch and recovery",["frame","safety"],"rov","Launch and recover by hand with no winches or cranes. New for 2027, hand powered lifts and levers are also out, and the float and independent sensors go in by hand too.")
r("MECH-005","Protect the pool",["safety"],"team","Nothing may damage the pool or the deck.")
r("MECH-006","Thruster guards",["frame","safety"],"rov","Every propeller needs a guard that fully surrounds it, extends at least 2 mm past each side, and has openings under 12.5 mm so a finger cannot touch it.")
r("MECH-007","No sharps",["frame","safety"],"rov","No sharp edges or points, including cut zip tie ends. No glass on the deck, so no glass faced monitors. A needed sharp tool must be marked with caution colors and reported.")
r("MECH-008","Gear guards",["frame","safety"],"rov","Gears must be shrouded so a finger cannot reach the pinch points.")
r("MECH-009","Control box wire relief",["connectors-tether","safety"],"rov","New for 2027: wires through the topside control box need strain relief and abrasion relief.")
r("MECH-010","Lid must stay open",["connectors-tether","safety"],"rov","New for 2027: if wires cross an open lid or drawer, a solid mechanism such as a spring must keep it from closing. A wedge or prop is not enough.")
# electrical (ROV)
r("ELEC-001R","Single power connection",["wiring-sid","connectors-tether"],"rov","All power for the ROV, including cameras and tools, comes through one connection from the MATE supply, through the MATE fuse and your single in-line fuse.")
r("ELEC-002R","Supply voltage",["wiring-sid"],"rov","Design for 12 V nominal power that can reach 14.8 V. At the World Championship it comes from isolated supplies.")
r("ELEC-003R","Voltage to the ROV",["wiring-sid"],"rov","You may send any voltage at or below 12 V to the ROV and may convert before it arrives.")
r("ELEC-004R","Allowed voltages",["wiring-sid"],"rov","Any voltage up to 12 V may be used.")
r("ELEC-005R","No boosting",["wiring-sid","safety"],"rov","Voltage may not be raised above 12 V anywhere in the system.")
r("ELEC-006R","No sonar boosters",["wiring-sid","rov-sensors"],"rov","Sonar or other gear that makes more than 12 V internally is not allowed.")
r("ELEC-007R","Voltage spikes",["wiring-sid"],"rov","Brief spikes from switching motors and coils are allowed. Design to handle them.")
r("ELEC-008R","Current limit and fuse size",["wiring-sid","safety"],"rov","25 A at 12 V maximum with an ATO or MINI blade fuse. Measure FLA in water and pick the fuse from a table (the same method as 2026). FLA goes on every SID and in the safety review, now with a meter photo. A power supply trip is treated as a fault in your ROV.")
r("ELEC-009R","Fuse placement and spares",["wiring-sid","safety"],"rov","One replacement fuse is allowed during a run, and the second blown fuse ends it. The fuse must be within 30 cm of the Anderson connection with nothing between them, and before any E-stop or control box.")
r("ELEC-010R","Anderson Powerpole",["wiring-sid","connectors-tether"],"rov","Use red and black Anderson Powerpoles crimped with a proper mechanical crimper. The two halves must be attached together. MATE gives no connectors.")
r("ELEC-011R","Power supply location",["wiring-sid"],"rov","The supply can be up to 1 m from the table, so use a power lead of about 2 m.")
r("ELEC-012R","Tether main power",["connectors-tether"],"rov","The tether may carry the 12 V DC main supply from MATE.")
r("ELEC-013R","Low current signals",["connectors-tether"],"rov","Low voltage, low current (under 500 mA) control or sensor signals are allowed. A dedicated camera power line is allowed if it passes through the fuse.")
r("ELEC-014R","Serial and network signals",["connectors-tether"],"rov","Ethernet, USB and other accepted serial protocols may run in the tether.")
r("ELEC-015R","Analog video",["connectors-tether","imaging"],"rov","NTSC or PAL video signals are allowed.")
r("ELEC-016R","Fiber and HDMI splitter",["connectors-tether","imaging"],"rov","Any fiber optic cable may be used. New for 2027, include an HDMI splitter at the station so officials can livestream your camera view.")
r("ELEC-017R","Seal all connections",["connectors-tether","safety"],"rov","Electrical connections that touch water must be truly sealed. Tape alone is not enough.")
r("ELEC-018R","No disposable motors",["connectors-tether","safety"],"rov","Exposed motors are not allowed, and brushless motors must be waterproof with documents to show it.")
r("ELEC-019R","No onboard power",["wiring-sid","safety"],"rov","The main ROV may not carry its own electrical power. Battery housings must open under internal pressure.")
r("ELEC-020R","Shutdown in 5 seconds",["wiring-sid","safety"],"rov","If the ROV loses its surface supply, everything must stop within 5 seconds, including fluid power.")
r("ELEC-021R","Control system freedom",["wiring-sid"],"rov","Any control system is allowed if it follows the other rules.")
r("ELEC-022R","Neat control station",["wiring-sid","safety"],"rov","Control stations must be neat with nothing loose, and connections in the box are covered to the IP-30 level while it is in use.")
r("ELEC-023R","Separate AC from DC",["wiring-sid","safety"],"rov","Keep 120 V AC wiring physically apart from DC, clearly identified, fully insulated, and in standard colors with a sign saying which standard. No rat's nests.")
r("ELEC-024R","Strain relief at the ROV and topside",["connectors-tether","safety"],"rov","Use real strain relief and abrasion protection where the tether enters the ROV and the control system. You must be able to lift the ROV by the tether safely.")
r("ELEC-025R","Connector ratings",["connectors-tether","wiring-sid"],"rov","Connectors must be rated for DC if used on DC and at or above the voltage and current they carry.")
# float power (non-ROV)
r("ELEC-NRD-001","Float power limits",["float-em","safety"],"float","The float uses onboard batteries only, at most 12 V and 5 A, all through one fuse.")
r("ELEC-NRD-002","Float thrusters and cameras",["float-em"],"float","Thrusters are allowed. No cameras may be used to send images or video of sensor data.")
r("ELEC-NRD-003","Float battery types",["float-em","safety"],"float","Only NiMH and AGM batteries, with a maximum fuse for each type. No alkaline, LiPo or outdoor 12 V rechargeables, and batteries must be held in place.")
r("ELEC-NRD-004","Float fusing",["float-em","safety"],"float","One fuse of 5 A or less within 5 cm of the battery positive that shuts down all power, visible for inspection. Limits on batteries in series and parallel apply.")
r("ELEC-NRD-005","Float FLA",["float-em","wiring-sid"],"float","Measure FLA in waiting mode and in buoyancy change mode. Choose the standard fuse closest to the FLA.")
r("ELEC-NRD-006","Float pressure relief",["float-em","safety"],"float","The battery housing must open if inside pressure exceeds outside pressure, by a pop-off cap (seal at least 2.5 cm) or a new for 2027 approved relief valve at 15 PSI or less. Rubber stoppers are only a backup.")
r("ELEC-NRD-007","Float SID",["float-em","wiring-sid","documentation"],"float","Any powered non-ROV device needs a SID.")
# independent sensors
r("ELEC-IS-001","Independent sensor power",["rov-sensors","wiring-sid"],"rov","Independent sensors are powered from the surface only, at most 12 V and 3 A.")
r("ELEC-IS-002","Independent sensor power sources",["rov-sensors","wiring-sid"],"rov","Power them by USB, a surface battery pack up to 12 V, or the MATE 12 V supply at every station.")
r("ELEC-IS-003","Sensor only",["rov-sensors"],"rov","Only the sensor may be on it, with no thrusters or cameras, except the 2027 docking station camera.")
r("ELEC-IS-004","Independent sensor fuse",["rov-sensors","wiring-sid","safety"],"rov","A 3 A or smaller fuse on the positive side, unless USB alone powers it.")
r("ELEC-IS-005","Independent sensor SID",["rov-sensors","wiring-sid","documentation"],"rov","A powered independent sensor needs a SID.")
# fluid power
r("FLUID-001","Hydraulic fluid",["safety"],"rov","Hydraulics use water only.")
r("FLUID-002","Hydraulic pressure limit",["safety"],"rov","Maximum 10.33 bar (150 psig).")
r("FLUID-003","Hydraulic part ratings",["safety","documentation"],"rov","Lines, fittings and devices must be rated for twice the supply pressure, and their specs go in the safety review.")
r("FLUID-004","Hydraulic pump inspection",["safety"],"rov","Pumps need a relief valve at 300 psig or less before a regulator set to 150 psig or less, with no rust, secure wiring and guards. Hand pumped systems need neither.")
r("FLUID-005","Pneumatic fluid",["safety"],"rov","Compressed air or an inert gas only.")
r("FLUID-006","Pneumatic pressure limit",["safety"],"rov","Maximum 2.75 bar (40 psig).")
r("FLUID-007","Pneumatic part ratings",["safety","documentation"],"rov","Parts must be rated for 2.5 times the supply pressure, with specs in the safety review. Aquarium tubing is not generally rated enough.")
r("FLUID-008","Company compressors at regionals",["safety"],"rov","A compressor brought to a regional is inspected, needs a regulator at 40 psig or less, shut-off and release valves, a clean drain, and may not power thrust. At the World Championship you use MATE's air.")
r("FLUID-009","No SCUBA tanks",["safety"],"rov","Pressurized cylinders such as SCUBA tanks are not allowed.")
r("FLUID-010","Housings at surface pressure",["frame","safety"],"rov","Electronics housings and enclosures may not be pressurized above ambient unless they are an approved accumulator. In 2026 the rule named only electronics housings.")
r("FLUID-011","Unpressurized containers",["safety"],"rov","Air containers must never exceed ambient pressure and need a quarter inch hole at the bottom.")
r("FLUID-012","Accumulators",["safety"],"rov","Up to 1.25 L, within the pressure limits, and custom ones must survive 2.5 times working pressure.")
r("FLUID-013","Fluid power quiz",["safety","documentation"],"team","A fluid power company must pass an online quiz at 100 percent by April 30, 2027, with up to 5 tries and one test per company.")
# command, control, communications
r("CCC-001","Surface AC power",["wiring-sid","safety"],"team","MATE gives one GFI protected 115 V, 15 A outlet for pumps, screens and control boxes, never for the vehicle.")
r("CCC-002","Pump power for thrust",["wiring-sid"],"rov","If fluid power moves the ROV, the pump runs from the MATE DC supply.")
r("CCC-003","Manual pumps",["wiring-sid","safety"],"rov","Hand pumps are allowed but still follow fluid rules, including a fluid power SID.")
r("CCC-004R","Cameras required",["imaging","wiring-sid"],"rov","Pilots must use cameras and lose points for looking at the pool. Every camera is powered from the MATE supply, and USB cameras need a powered extender, never straight into a laptop.")
r("CCC-005R","Screen limits",["imaging"],"rov","Up to three live video screens and three more for status or sensor data. A phone photo of a screen does not count as an extra display.")
r("CCC-006R","Display power",["imaging","wiring-sid"],"rov","Screens may run from the MATE AC outlet.")
r("CCC-007R","C3 power",["wiring-sid"],"rov","C3 gear must run on that one outlet or its own battery and can never power the ROV.")
r("CCC-008R","Stable monitors",["imaging","room-inventory"],"rov","Everything at the station must be secured. Large loose monitors and glass faced devices are not allowed.")
# submission rules
r("DOC-006","Searchable PDFs",["documentation"],"team","All documents sent to MATE must be searchable PDFs.")
r("DOC-007","File size limits",["documentation"],"team","The technical documentation may be 8 MB and all other documents 2 MB.")
r("DOC-008","Marketing display file",["documentation"],"team","A single PDF, 300 dpi or more, A1 or 24 by 36 inch, fonts embedded, RGB, no crop marks, under 25 MB.")
r("DOC-009","One corporate responsibility file",["documentation"],"team","New for 2027: send only one corporate responsibility PDF, up to 8 MB, with open links.")
r("DOC-010","Document names",["documentation"],"team","Name files with company ID, school, company name, document type and 2027. Team IDs stay the same year to year.")
r("DOC-011","Documentation due date",["documentation","scoring"],"team","Due 11:59 PM Hawaii time on May 20, 2027 for the World Championship.")
r("DOC-012","Documentation penalties",["documentation","scoring"],"team","Lose initial review points for late, oversize, wrongly named, or split submissions.")
r("DOC-013","Video submission instructions",["documentation"],"team","The Documentation Submissions Guidelines say how to send demonstration videos.")
r("DOC-014","Video due date",["documentation","scoring"],"team","Due 11:59 PM Hawaii time on May 15, 2027 for the World Championship.")
r("DOC-015","Video requirements",["documentation"],"team","Send video links anyone can open, showing company ID, school, company name and 2027. The demonstration part must be one uncut video.")
assert len(R) == 92, len(R)
write("rules.json", R)
