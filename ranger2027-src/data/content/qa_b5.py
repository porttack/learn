# Batch 5: specifications and safety rules (fluid power, float batteries, independent sensors, environment, control box, C3)
FP, NRD, IND = "3.6 Fluid Power", "3.3.1 Non-ROV Device Power Specifications", "3.3.2 Independent Sensors"
ENV, CTRL, C3 = "3.1.2 Environmental", "3.7 Control Systems", "3.8 Command, Control, & Communications (C3)"

# ---- fluid power ----
q(["safety","frame"],"rov","What counts as fluid power?",
  "Any system that uses a battery or electricity to make pressure, such as an air or water pump on the ROV or topside. A hand powered syringe is not fluid power.",
  [c(79,FP,find="Fluid power is defined as")])
q(["safety","frame"],"rov","Is a bicycle pump fluid power?",
  "It is if you use it to pressurize a closed system. It is not if you only fill an unpressurized container with it.",
  [c(79,FP,find="Manual pumps ARE considered")])
q(["safety","frame"],"rov","What fluid can a hydraulic system use, and at what pressure?",
  "Water only, at no more than 10.33 bar (150 psig). Every line and fitting must be rated for at least twice the supply pressure.",
  [c(80,"3.6.1 Hydraulic Power","FLUID-001"), c(80,"3.6.1 Hydraulic Power","FLUID-002"), c(80,"3.6.1 Hydraulic Power","FLUID-003")])
q(["safety","frame"],"rov","What must a hydraulic pump have to pass inspection?",
  "A pressure relief valve set at 300 psig or less placed before the regulator, a regulator set to 150 psig or less, no rust, secure wiring and guards in place. It may run from the 15 A AC outlet only if the fluid is not used to move the ROV.",
  [c(80,"3.6.1 Hydraulic Power","FLUID-004")])
q(["safety","frame"],"rov","What are the pneumatic limits?",
  "Compressed air or an inert gas only, at no more than 2.75 bar (40 psig), and every part rated for at least 2.5 times the supply pressure. Aquarium tubing is not generally rated high enough.",
  [c(80,"3.6.2 Pneumatic Power","FLUID-005"), c(80,"3.6.2 Pneumatic Power","FLUID-006"), c(80,"3.6.2 Pneumatic Power","FLUID-007")])
q(["safety","frame"],"rov","Where does our compressed air come from at the World Championship?",
  "MATE supplies it at each station through a standard quarter inch NPT male fitting. You may not use your own compressor. Plan an air hose at least 2 m long.",
  [c(81,"3.6.2 Pneumatic Power",find="may not use their own compressor"), c(85,"3.9 MATE Provided Equipment",find="NPT male fitting")])
q(["safety","frame"],"rov","Can we bring our own air compressor to a regional?",
  "Maybe, if the regional allows. It must pass inspection with a regulator, shut-off valve and manual release, a regulator set to 40 psig or less, no rust, a drain that opens with no more than 5 ml of water, and guards in place. The air can only be used for buoyancy, grippers and actuators, not thrust.",
  [c(80,"3.6.2 Pneumatic Power","FLUID-008"), c(81,"3.6.2 Pneumatic Power",find="5 ml of water")])
q(["safety","frame"],"rov","Can the ROV use SCUBA tanks or pressurized housings?",
  "No. Pressurized cylinders such as SCUBA tanks are not allowed, and electronics housings and other enclosures must stay at surface pressure unless they are an approved accumulator.",
  [c(81,"3.6.3 Pressurized Cylinders","FLUID-009"), c(81,"3.6.3 Pressurized Cylinders","FLUID-010")])
q(["safety","frame"],"rov","Are soft bladders or flexible grippers allowed above ambient pressure?",
  "Yes, as soft walled pressure operated devices with a relief valve of 12 psi at most. Send the valve's specs and cut sheets and a description of the device to the Competition Technical Manager by May 15, 2027.",
  [c(81,"3.6.4 Pressure Operated Devices (PSO)",find="12 psi maximum")])
q(["safety","frame"],"rov","What must an unpressurized air container on the ROV have?",
  "A hole about a quarter inch across drilled in the bottom so extra air can escape, and it may never go above ambient pressure.",
  [c(82,"3.6.5 Unpressurized Cylinders","FLUID-011")])
q(["safety","frame"],"rov","Can we use an accumulator on the ROV?",
  "Yes, up to 1.25 L total storage and no higher pressure than the air or hydraulic limits. If you build your own, you must show it survives 2.5 times its working pressure.",
  [c(82,"3.6.6 Pressure Storage Devices (Pressure Accumulators)","FLUID-012")])
q(["safety"],"rov","Can we make gas with a chemical reaction?",
  "No. The chemical creation of gases is not allowed.",
  [c(82,"3.6.7 Chemical Creation of Gases",find="not allowed")])
q(["safety","documentation"],"rov","What is the fluid power quiz?",
  "An online quiz that a company must pass at 100 percent to use hydraulics or pneumatics. Students answer it, one test per company, with up to 5 tries. It must be passed by April 30, 2027, or fluid power is not allowed, with no exceptions.",
  [c(82,"3.6.8 Fluid Power Quiz","FLUID-013")])
q(["safety","documentation"],"rov","Do we take the quiz if we only use a hand pump or unpressurized containers?",
  "No, but you still must submit documentation about your fluid power system, including a fluid power SID for a hand pump in a closed system.",
  [c(82,"3.6.8 Fluid Power Quiz",find="Companies ONLY using manual pumps")])
q(["wiring-sid","documentation"],"rov","Do we need a fluid power SID?",
  "Yes, if you use fluid power. It is a CAD diagram with ANSI, NEMA or IEC symbols showing regulators and valves on the surface and on the ROV, and it can share the electrical SID's page.",
  [c(61,"2.2.1 Safety documentation requirements","DOC-002")])
q(["wiring-sid","safety"],"rov","Where does power for a fluid pump come from?",
  "If the fluid moves the ROV, the pump must run from the MATE DC power supply. Pumps for grippers and actuators may use the AC outlet, with the limits in the fluid rules.",
  [c(84,"3.8.1 Power Provided","CCC-002")])
q(["safety","wiring-sid"],"team","What can the 115 V AC outlet power?",
  "Pumps and other surface support gear like video displays and control boxes. MATE provides one GFI protected outlet at 15 A. It may never directly or indirectly power the vehicle.",
  [c(84,"3.8.1 Power Provided","CCC-001")])

# ---- float battery and non-ROV details ----
q(["float-em"],"float","Which devices count as non-ROV devices in 2027?",
  "Only the vertical profiling float. No other device qualifies.",
  [c(71,NRD,find="No other devices qualify")])
q(["float-em","safety"],"float","What is the maximum fuse for each float battery type?",
  "NiMH AA is 2 A, NiMH C or D is 5 A, NiMH 9 volt is 200 mA, and a brick sized 12 V NiMH or AGM battery is 5 A. Packs of small cells wrapped together use the small-cell size.",
  [c(72,NRD,find="NiMH AA")])
q(["float-em","safety"],"float","How do we find the fuse size for our float batteries?",
  "Take the battery's mAh rating and divide by 1000. A 2300 mAh AA cell gives 2.3 A, so use a 2 A fuse. A 1900 mAh cell gives 1.9 A, so use a 1 A fuse.",
  [c(72,NRD,find="Divide that number by 1000")])
q(["float-em","safety"],"float","How many NiMH cells can go in series?",
  "At most eight 1.2 V cells, and never more than a nominal 12 V. The limit exists because a 1.5 V alkaline cell looks the same as a 1.2 V NiMH cell.",
  [c(72,NRD,find="No more than eight 1.2 V")])
q(["float-em","safety"],"float","What happens to the fuse size when we put battery strings in parallel?",
  "The number of parallel strings multiplies the fuse allowance for one string, but the pack's current can never exceed 5 A. The manual's own example for AA cells uses two strings and 4 A.",
  [c(72,NRD,find="number of series strings in parallel")])
q(["float-em","safety"],"float","How do we fuse a float with more than one battery pack?",
  "Connect the packs at the negative side, put the main fuse (5 A max) off the common negative, and also fuse each individual pack with its own correct size. A single battery in parallel counts as a pack.",
  [c(73,NRD,find="common negative terminal")])
q(["float-em","safety"],"float","Which fuse types can the float use?",
  "Cartridge, ATO blade or MINI blade fuses in 1, 2, 3, 4 or 5 A. They must be 32 V rated at least, color coded for blade types, and have the amps stamped on cartridge ends.",
  [c(72,NRD,find="1A, 2A, 3A, 4A and 5A")])
q(["float-em","safety"],"float","Can we use a pop-off end cap held on with a clamp?",
  "No. Pop-off caps must not be secured in any way that stops them popping off, so hose clamps and Twist-Tite style fasteners are out.",
  [c(74,NRD,find="hose clamp")])
q(["float-em","safety"],"float","Is a rubber stopper in a hole still allowed for pressure relief?",
  "Not as the main method. New for 2027, a stopper may only be a backup, and you must still have a pop-off cap or an approved 15 PSI valve as the primary method.",
  [c(74,NRD,find="rubber stopper")])
q(["float-em","safety","documentation"],"float","What do we bring to inspection if we use a pressure relief valve?",
  "The valve's specification showing its pressure release rating, either printed or digital.",
  [c(74,NRD,find="bring the pressure release valve")])
q(["wiring-sid","float-em","documentation"],"float","Does the float need a SID?",
  "Yes. Any non-ROV device that uses electrical power needs a SID, one page, with a standard fuse symbol and the in-water FLA and fuse size. It goes with the 2 page DOC-004 document.",
  [c(74,NRD,"ELEC-NRD-007"), c(62,"2.2.1 Safety documentation requirements",find="3 pages")])

# ---- independent sensors ----
q(["rov-sensors","wiring-sid"],"rov","What is an independent sensor?",
  "An electrically powered sensor that is separate from the ROV, for a task that needs one. In 2027 that can be the turbidity sensor, and a company-built docking station.",
  [c(74,IND,find="independent of the vehicle")])
q(["rov-sensors","wiring-sid","safety"],"rov","How can an independent sensor be powered?",
  "From the surface only, never an onboard battery. The limit is 12 V and 3 A. You can use USB, a surface battery pack up to 12 V, or the MATE 12 V supply at each station through Anderson Powerpoles.",
  [c(74,IND,"ELEC-IS-001"), c(74,IND,"ELEC-IS-002")])
q(["rov-sensors","wiring-sid"],"rov","What else can we attach to an independent sensor?",
  "Nothing beyond the sensor itself. No thrusters or cameras, except that in 2027 the docking station may include a camera.",
  [c(74,IND,"ELEC-IS-003")])
q(["rov-sensors","wiring-sid","safety"],"rov","What fuse does an independent sensor need?",
  "A 3 A or smaller fuse on the positive side. A sensor powered only by USB can rely on USB's own limit and does not need a fuse.",
  [c(75,IND,"ELEC-IS-004")])
q(["rov-sensors","wiring-sid","documentation"],"rov","Does an independent sensor need a SID?",
  "Yes, one for each sensor, done to the DOC-001 rules, with its in-water FLA and fuse size shown.",
  [c(75,IND,"ELEC-IS-005"), c(61,"2.2.1 Safety documentation requirements","DOC-003")])

# ---- environment and electrical odds and ends ----
q(["frame","safety"],"rov","What water conditions must the ROV handle?",
  "Fresh, chlorinated water from -2 to 30 degrees C. Treat the water as conductive. Pool filter outlets can make unexpected currents, and the pool is not covered or darkened.",
  [c(67,ENV,"OPER-002"), c(67,ENV,"OPER-004")])
q(["frame"],"rov","What is the bottom and deck level like at the World Championship?",
  "The pool bottom is flat and smooth, and the water is level with the deck, so you do not lift the ROV over a wall or launch from a raised platform. Regional pools may differ.",
  [c(67,ENV,"OPER-005"), c(67,ENV,"OPER-006")])
q(["frame","safety"],"rov","Can the ROV or gear damage the pool?",
  "No. The vehicle and its equipment must not damage any part of the pool or the deck.",
  [c(69,"3.2.4 Vehicle Deployment and Recovery","MECH-005")])
q(["wiring-sid"],"rov","Can we convert voltage on the topside box?",
  "Yes. You may deliver any voltage at or below 12 V to the ROV and convert before it arrives. Just never go above a nominal 12 V anywhere in the system.",
  [c(70,"3.3 Electrical","ELEC-003R"), c(70,"3.3 Electrical","ELEC-004R")])
q(["wiring-sid"],"rov","Do motor voltage spikes break the voltage rule?",
  "No. Inductive spikes from switching motors and solenoids are allowed and not penalized, but you should design to handle them.",
  [c(71,"3.3 Electrical","ELEC-007R")])
q(["wiring-sid","connectors-tether"],"rov","What is the single point of connection rule?",
  "All power for the ROV, including cameras and tools, must come through the MATE supply. It passes through the MATE fuse and your single in-line fuse.",
  [c(70,"3.3 Electrical","ELEC-001R")])
q(["wiring-sid","connectors-tether"],"rov","Where will the MATE power supply be?",
  "Up to 1 m from the station table on either side, so it may be up to about 2 m from your control system. MATE suggests a power cable at least 2 m long ending in your Anderson connector.",
  [c(77,"3.3.4 Power Connections","ELEC-011R")])
q(["wiring-sid","connectors-tether"],"rov","What signals can run in the tether?",
  "12 V DC main power, low voltage low current control or sensor signals (under 500 mA), Ethernet, USB or other accepted serial signals, NTSC or PAL video, and fiber optic cable.",
  [c(77,"3.3.5 Tether Voltages","ELEC-012R"), c(77,"3.3.5 Tether Voltages","ELEC-013R"), c(77,"3.3.5 Tether Voltages","ELEC-014R")])
q(["wiring-sid","imaging"],"rov","Can we put a dedicated power line for the camera in the tether?",
  "Yes, if it still runs through the single fuse. It helps if voltage loss in a long tether dims a camera.",
  [c(77,"3.3.5 Tether Voltages",find="dedicated line for cameras")])
q(["wiring-sid","safety"],"rov","Where does the fuse go if we use an E-stop or control box?",
  "Before any of them. The fuse stays within 30 cm of the Anderson connection with no other part between them.",
  [c(76,"3.3.3 Current",find="locate their fuse before")])
q(["connectors-tether","safety"],"rov","Are disposable motors allowed, and what about brushless motors?",
  "Disposable motors, meaning exposed motors with no waterproofing, are not allowed. Brushless motors must be waterproof, shown by manufacturer papers or by your own documented method.",
  [c(78,"3.3.6 Exposed Connections and Disposable Motors","ELEC-018R")])
q(["wiring-sid","safety"],"rov","Can we have AC wiring in the control box?",
  "It is allowed, but 120 V AC wiring must be physically separate and clearly labeled apart from DC, with a sign inside the box saying which color standard you use. If you use none, say so in the safety review.",
  [c(83,CTRL,"ELEC-023R")])
q(["wiring-sid"],"rov","What kind of control system do we have to use?",
  "Any kind, as long as it meets the other design and safety rules.",
  [c(83,CTRL,"ELEC-021R")])
q(["safety","wiring-sid"],"rov","What counts as neat control box wiring?",
  "No loose parts or loose wires, no rat's nest or spaghetti, every conductor insulated, and AC and DC kept apart. Messy wiring does not pass inspection.",
  [c(83,CTRL,"ELEC-022R"), c(83,CTRL,find="rat's nests")])
q(["imaging","safety"],"rov","Can the display power come from the AC outlet?",
  "Yes, display devices can use the GFI protected 115 V outlet. All C3 gear must run on that one outlet or its own internal battery, and cannot power the ROV.",
  [c(85,"3.8.3 Displays","CCC-006R"), c(85,"3.8.3 Displays","CCC-007R")])
q(["imaging","safety"],"rov","Do the monitors have to be secured?",
  "Yes. Large monitors that are not secured and stable on the station table are not permitted.",
  [c(85,"3.8.3 Displays","CCC-008R")])
q(["imaging","room-inventory"],"team","Does MATE provide video monitors at the World Championship?",
  "No. Companies advancing to the World Championship must bring their own. A regional may supply them, so ask your coordinator.",
  [c(85,"3.9 MATE Provided Equipment",find="will NOT provide video monitors")])
q(["room-inventory","scoring"],"team","What equipment can two companies share?",
  "Monitors and joysticks or controllers. They may not share control systems or payload tools like grippers. Sharing at the World Championship must be reported to the Competition Technical Manager at least 4 weeks ahead.",
  [c(86,"3.9.1 Companies Sharing Equipment",find="Companies may share")])
q(["safety","frame"],"rov","Are lasers allowed?",
  "No. New for 2027, lasers are not permitted at all.",
  [c(86,"3.10 Laser Safety Rules",find="Lasers are not permitted")])
q(["safety"],"rov","Do we need warning labels?",
  "Warning labels should be on parts of the system that are hazardous.",
  [c(92,"3.3 Design & Safety Considerations",find="Warning labels")])
q(["safety","scoring"],"team","What are the rules about sabotage and cheating?",
  "Sabotaging or stealing another company's equipment gets you disqualified, and so does cheating. Rude behavior toward judges, staff or other companies leads to penalty points or disqualification.",
  [c(86,CONDUCT if False else "Part 3: Competition Rules, 3.1 General",find="Sabotaging, stealing")])
