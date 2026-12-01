# Batch 4: Task 2 (Zero-G Training Camp) and Task 3 (MATE Floats!) details
T2 = "TASK 2: Zero-G Training Camp: From Sea to Space"
T21, T22, T23, T24, T25, T26 = ("Task 2.1 Solar Panel Pit Stop", "Task 2.2 Orbital Fumble Recovery", "Task 2.3 Video Review",
    "Task 2.4 Catch the Pass: Cargo Payload Docking", "Task 2.5 Call in the Play", "Task 2.6 Technical Difficulties")
T3 = "TASK 3: The Vertical Game: MATE Floats! 2027"

# ---------------- Task 2 ----------------
q(["scoring"],"rov","How many points are in Task 2 and how is it split?",
  "The manual lists 155 points: 2.1 solar panel 45, 2.2 recover a tool 25, 2.3 hurricane 20, 2.4 cargo docking 20, 2.5 antenna 15, and 2.6 loss of communications 30.",
  [c(34,T2,find="Total points = 155"), c(33,T2,find="Task 2.1 Solar Panel Pit Stop")])
q(["scoring"],"rov","Does Task 2 have to be done in order?",
  "The six parts can be done in any order, but the steps inside 2.1 must be done in order. You can pause 2.1 midway, do other tasks, and come back to finish it.",
  [c(34,T2,find="steps of Task 2.1 must")])
q(["imaging","scoring"],"rov","How do we identify the damaged solar panel area?",
  "Show the judge the damaged spot on a video screen for 5 points. The damage is a small piece of black tape, 3 cm by 0.5 cm, on the panel.",
  [c(34,T21,find="3 cm x 0.5 cm")])
q(["frame","scoring"],"rov","What are the steps and points in the solar panel pit stop?",
  "Identify the damage 5, disengage the breaker 5, unplug main power 5, remove the damaged panel 5, install the new panel 15, plug main power back in 5, and re-engage the breaker 5. That is 45 points.",
  [c(33,T2,find="Install a new solar panel – 15 points")])
q(["frame"],"rov","Can we swap the solar panel before we disconnect power?",
  "No. You must find the damage, disconnect the array, then remove and replace the panel, then reconnect. Removing the panel before disconnecting is not allowed.",
  [c(34,T21,find="Companies cannot remove and replace")])
q(["frame","scoring"],"rov","How do we disengage the breaker?",
  "Rotate its handle 90 degrees. That moves a magnet away from a reed switch and a blue LED turns off, which you show the judge for 5 points. If a regional builds it without the LED, turning the handle 90 degrees counts.",
  [c(35,T21,find="rotate a handle 90")])
q(["frame","scoring"],"rov","How do we disconnect and reconnect main power?",
  "Pull the 2 inch plug out of the 3 inch socket and a green LED goes off (5 points). Later push it back in and the LED comes on (5 points). Without the LED at a regional, the plug just needs to be out of or in the socket.",
  [c(35,T21,find="remove the power plug from the socket"), c(36,T21,find="reconnect main power")])
q(["frame","scoring"],"rov","How do we remove and replace the solar panel?",
  "Take the damaged panel to the pool deck by its U-bolt for 5 points. Carry the new panel down and set it between the two parallel half inch pipes, about 3.5 cm apart, with the panel's 2 inch pipe touching both, for 15 points.",
  [c(35,T21,find="approximately 3.5 cm apart")])
q(["frame","scoring"],"rov","What must stay true after we reconnect the array?",
  "Both the main power LED and the breaker LED must stay on for the rest of the run. If one turns off you lose those points but can turn it back on to regain them.",
  [c(36,T21,find="must remain on for the entire")])
q(["frame"],"rov","How heavy is a solar panel?",
  "Both the damaged panel and the new one weigh under 10 N in water.",
  [c(35,T21,find="less than 10 Newtons")])
q(["frame","scoring"],"rov","How do we start the dropped tool recovery?",
  "Park the ROV on the bottom with at least part of it inside the 1 m blue square and show the judge for 5 points. The tool starts on the pool side and is negatively buoyant.",
  [c(36,T22,find="1 meter x 1 meter square")])
q(["frame","scoring"],"rov","How does the tool toss work and how many points can we get?",
  "After the judge confirms you are in the square, a teammate throws the tool in. The ROV must stay on the bottom until the tool hits the water, then it may go catch it. Catching it before it touches the bottom is 15 points, after is 5.",
  [c(37,T22,find="company member may throw the tool")])
q(["frame","scoring"],"rov","What does 'before the tool hits bottom' include?",
  "The tool must be under the ROV's control before it touches the pool floor or any prop on the bottom. Touching a prop counts as hitting the bottom.",
  [c(37,T22,find="before any part of the tool")])
q(["scoring"],"rov","Do we have to bring the recovered tool back?",
  "Yes, for 5 more points you put it on the pool deck.",
  [c(37,T22,find="placing the tool on the pool deck")])
q(["imaging","scoring"],"rov","How exact does the hurricane eye position have to be?",
  "Within 5 arcminutes of the true latitude and longitude, reported in degrees, minutes and seconds, for 5 points. You get only one chance.",
  [c(37,T23,find="5 arcminutes")])
q(["scoring"],"team","What is the hurricane tracking task?",
  "First find the eye's position on a map. Then you get 8 data points to plot on mapping software for 5 points, make a labeled track with wind speed and a hurricane category key for 5 points, and make an AI graphic of the predicted path for 5 points.",
  [c(33,T2,find="Display all 8 data points")])
q(["scoring"],"team","When and how do we get the eight hurricane data points?",
  "After you report the eye's position, whether right or wrong. They come on a USB A thumb drive as csv and xls files and as a printed sheet.",
  [c(38,T23,find="8 latitude and longitude data points")])
q(["scoring"],"team","Which mapping software can we use?",
  "Google Earth, ArcGIS Earth, NASA WorldWind, Marble, or another program. Success is showing the judge the eight points on a video display.",
  [c(38,T23,find="Google Earth, ArcGIS Earth")])
q(["scoring"],"team","What must the hurricane track image include?",
  "Each data point labeled with its wind speed, plus a key based on the Saffir-Simpson wind scale. The same map may combine the plotted points and the track.",
  [c(39,T23,find="Saffir-Simpson"), c(40,T23,find="may combine the plotting")])
q(["scoring"],"team","What wind speeds are each hurricane category?",
  "Category 1 is 119 to 153 km/h, 2 is 154 to 177, 3 is 178 to 208, 4 is 209 to 251, and 5 is over 252. Tropical storm is 62 to 118 and tropical depression is under 61.",
  [c(39,T23,find="209 to 251")])
q(["scoring","documentation"],"team","Does the hurricane task make us use AI?",
  "Yes, for this one task. You use the eight positions plus wind speed, pressure and sea surface temperature to write a prompt that makes an AI graphic of the predicted path, showing at least four estimated points past the last one. Showing the judge the result earns 5 points.",
  [c(41,T23,find="four estimated points")])
q(["frame","imaging"],"rov","What is the cargo payload and how do we carry it?",
  "A 5 gallon bucket with corrugated plastic, a 2 inch pipe that goes into the docking bay port, and a #386 U-bolt. You may only carry it by that U-bolt.",
  [c(41,T24,find="5-gallon bucket")])
q(["imaging"],"rov","What camera does MATE put in the docking bay?",
  "A simple color camera pointing up inside the 4 inch bay pipe, feeding a monitor on the surface. You can use that monitor or send the feed to your own monitor.",
  [c(41,T24,find="MATE will provide a camera")])
q(["imaging","wiring-sid"],"rov","Can we bring our own docking camera?",
  "Yes. Tell the station judges when you enter at setup. It must sit in a pipe 4 inches or smaller, at least 15 cm inside, and the pipe must be opaque. It counts as an independent sensor, so it needs surface power and a SID.",
  [c(42,T24,find="inside a pipe 4-inches")])
q(["frame","imaging"],"rov","How big can a company-built docking bay be?",
  "Under 60 cm tall, with the base reaching no more than 25 cm from the center of the pipe, so under 50 cm across. You build the whole thing, including the base, weight and the cable to the surface.",
  [c(42,T24,find="less than 60 cm in height")])
q(["scoring"],"rov","How does autonomous docking work for 20 points?",
  "The ROV starts at the surface with the payload, the pilot may press a button to start, then must go hands-off while the program inserts the payload. After it is in, the pilot can take over to release it.",
  [c(42,T24,find="hands-off")])
q(["scoring"],"rov","What if the autonomous docking fails?",
  "You may try again, but you must bring the payload back to the surface and start the whole process again from there.",
  [c(42,T24,find="begin at the surface")])
q(["scoring"],"rov","How many points is manual docking?",
  "10 points when the payload is no longer touching the ROV and is inserted in the bay. The camera in the bay may guide you. Autonomous docking earns 20.",
  [c(42,T24,find="10 points if they successfully manually")])
q(["imaging"],"rov","Why use an external camera for docking?",
  "Because the payload can block your own cameras. Extra corrugated plastic may even be added to hide the bay from the ROV, so the bay camera is how you guide it in.",
  [c(43,T24,find="obscured by the cargo payload")])
q(["frame"],"rov","How heavy is the cargo payload?",
  "Under 10 N in water.",
  [c(43,T24,find="less than 10 Newtons")])
q(["frame","scoring"],"rov","How does the SGANT antenna task work?",
  "Install the new antenna by pushing its two base pipes through the slot in the corrugated plastic port for 10 points, then insert its power and communications link into the 1 and a quarter inch port for 5 points. Both must stay in all run.",
  [c(43,T25,find="Install the new SGANT")])
q(["frame"],"rov","How heavy is the SGANT?",
  "Under 10 N in water.",
  [c(43,T25,find="SGANT will weigh less than 10")])
q(["rov-sensors","scoring","wiring-sid"],"rov","What is the loss of communications task?",
  "Build an off switch that cuts all communications to the ROV but not its power. The ROV then must reach the surface and signal the mission station. The points depend on how it surfaces.",
  [c(43,T26,find="off switch for their communications")])
q(["documentation","scoring"],"rov","What do we submit for the loss of communications protocol?",
  "A document describing how you shut off communications, what the vehicle does to return to the surface, and how it signals once there, with a short description of any program. It earns 5 points when submitted early and shown at the station, due May 20, 2027 for the World Championship.",
  [c(44,T26,find="should include the")])
q(["scoring"],"rov","How many points for each way of surfacing after losing communications?",
  "Fully autonomous is 20 points, initiating a timed program first is 10, and floating up by buoyancy alone is 5.",
  [c(44,T26,find="Fully Autonomous"), c(45,T26,find="Buoyancy: Companies")])
q(["scoring"],"rov","What counts as fully autonomous surfacing?",
  "A program on the vehicle notices communications are lost and then runs the thrusters to bring it up. You may not start a program before disabling communications.",
  [c(44,T26,find="may not engage a program prior")])
q(["scoring"],"rov","What counts as the initiate-program option?",
  "You start a program, then cut communications, and the program thrusts the ROV up after a set delay. It is worth 10 points.",
  [c(44,T26,find="set period of time after")])
q(["scoring","frame"],"rov","What counts as surfacing by buoyancy?",
  "The thrusters do not run and the ROV rises on its own buoyancy, for 5 points. No program is needed.",
  [c(45,T26,find="natural buoyancy")])
q(["scoring"],"rov","Where does the ROV start for the loss of communications test, and can we touch the controls?",
  "In the 1 m blue square on the bottom, the same square as Task 2.2, and tell the judge which task you are attempting. After you disable communications you must be completely hands-free until the ROV breaks the surface.",
  [c(44,T26,find="1 meter x 1 meter square designated"), c(45,T26,find="completely hands free")])
q(["scoring","rov-sensors"],"rov","How must the ROV signal the station after it surfaces?",
  "With an electronic message or a visual signal such as lights, as long as it matches your documentation, for 5 points. The signal may only start after the ROV surfaces. LEDs that are on the whole run do not count.",
  [c(45,T26,find="signal to the shore side station")])
q(["scoring"],"rov","What if the surfacing test fails?",
  "You may try again, but you must turn communications back on, move back into the blue square, and start over.",
  [c(45,T26,find="reengage communications")])

# ---------------- Task 3: the float mission ----------------
q(["float-em","documentation","scoring"],"float","How do we earn the 5 Game Plan points?",
  "Submit a non-ROV device document that meets DOC-004 and bring the float to the product demonstration station. The manual words it as the float having a buoyancy engine, so a float without one may be at risk for these points.",
  [c(47,T3,find="Companies will receive 5 points for"), c(62,"2.2.1 Safety documentation requirements","DOC-004")], low=True)
q(["float-em"],"float","What counts as a buoyancy engine?",
  "A system that moves fluid between the inside and outside of the float to change its density. Using motors to move air or liquid counts. Thrusters that push the float with a propeller or a water jet do not.",
  [c(47,T3,find="A buoyancy engine moves fluid")])
q(["float-sensors","scoring"],"float","What must the float send before it dives?",
  "At least one complete data packet to the shore receiver once it is deployed on the surface, for 5 points. Extra packets are fine.",
  [c(48,T3,find="Successfully transmitting the information")])
q(["float-sensors"],"float","What if the float forgets to transmit before descending?",
  "If it has not started its first profile you may recover it and repair it. If it already descended, you can keep going but lose the points for transmitting before the first profile.",
  [c(49,T3,find="may recover the float")])
q(["float-sensors"],"float","What is in the data packet?",
  "Company number, time, pressure or depth, water temperature, and light, plus anything extra you want. Everything must line up with the same time stamp.",
  [c(48,T3,find="defined data packet")])
q(["float-sensors"],"float","What units must the float's data use?",
  "Pressure in pascals or kilopascals, depth in meters or centimeters, and temperature in degrees Celsius. Light may be in any unit that fits your sensor, like W/m2, lux, volts or digital counts, as long as you say what it is.",
  [c(48,T3,find="Pressure data must be displayed")])
q(["float-sensors"],"float","How do other floats not mess up our data link?",
  "MATE only requires what is sent, not how. You decide the radio method, and the manual warns that other companies will be transmitting at the same time, while your receiver should only accept your own float.",
  [c(48,T3,find="other companies transmitting")])
q(["float-em","scoring"],"float","When does a profile count as complete?",
  "Any part of the float starts on or above the surface, goes down to 4.0 m or deeper, and comes back up to break the surface. A float that sinks to the pool floor still completes it, but it loses the hold points and takes the touching bottom penalty.",
  [c(49,T3,find="breaking the surface once again")])
q(["float-sensors","scoring"],"float","How many data packets do we show after each profile?",
  "At least 10 packets from the profile, shown on a screen for the station judge, to earn the 5 transmission points for that profile.",
  [c(49,T3,find="at least 10 data packets")])
q(["float-sensors","scoring"],"float","What if the depth sensor is not at the top of the float?",
  "Tell the judge the offset before deployment. The top of the float is what must be at 2.0 m, so the sensor's allowed range shifts. Example: a sensor 25 cm below the top reads 1.92 to 2.58 m.",
  [c(50,T3,find="communicate the offset")])
q(["float-sensors","scoring"],"float","What are the nine depths and how is temperature judged?",
  "Readings at 4.0, 3.5, 3.0, 2.5, 2.0, 1.5, 1.0, 0.5 and 0.0 m, each within 20 cm. All nine temperatures must be within 2.0 C of the true value. MATE has a temperature readout in the practice area for comparison.",
  [c(50,T3,find="MATE will supply a temperature readout")])
q(["float-sensors","scoring"],"float","How strict is the light reading?",
  "There is no range limit. You just need a light value for each of the nine depths, and each packet must show the right depth and a temperature in range.",
  [c(50,T3,find="no range limit")])
q(["float-sensors"],"float","What light sensor can we use?",
  "Any you like. You must report what physical quantity it measures and its units, and DOC-004 must describe the sensor type and units. A photoresistor reports resistance, while an irradiance sensor reports W/m2.",
  [c(52,T3,find="simple photoresistor")])
q(["float-em","scoring"],"float","What if the float misses on the first profile but works on a later one?",
  "It can keep doing profiles until data transmits, and the judge keeps the higher score for each item. You must tell the judge and show the data that proves the extra points. A third profile adds nothing for completing a profile.",
  [c(52,T3,find="replace the lower score")])
q(["float-sensors","scoring"],"float","How do we graph the float data?",
  "Make a graph of temperature against depth and another of light against depth, with the measurement on the X axis and depth on the Y axis, for 5 points each. Use data from one profile, and draw them on a computer, not by hand.",
  [c(53,T3,find="depth on the Y axis")])
q(["float-sensors","scoring"],"float","When must the graphs be finished?",
  "Within the 15 minute product demonstration time. You can type or paste the data points into a device by hand.",
  [c(53,T3,find="Graphing of data must occur")])
q(["float-sensors","scoring"],"float","What happens if we ask for MATE's data to graph?",
  "You get MATE temperature and light data to graph for 5 points each, but you give up the points for sending packets, taking sensor readings, and graphing your own data. Depth hold points can still count if your data shows it.",
  [c(53,T3,find="forfeit the opportunity")])
q(["float-em","scoring"],"float","What is the penalty for touching the bottom?",
  "5 points, once per vertical profile, no matter how many times the float touches.",
  [c(49,T3,find="Companies can only get one penalty")])
q(["float-em"],"float","What does the float station look like at the World Championship?",
  "A separate station in the diving well run by two company members, with AC power but no compressed air. The pool there is 5.18 m deep, and a shallower regional pool adjusts the depths.",
  [c(48,T3,find="compressed air will not"), c(50,T3,find="5.18 meters")])
q(["float-em"],"float","Can the float use a camera or thrusters?",
  "Thrusters are allowed, but no camera may be on the float to take images or video of sensor data and send them up.",
  [c(71,"3.3.1 Non-ROV Device Power Specifications","ELEC-NRD-002")])
q(["float-em","safety"],"float","Can button batteries run a timer in the float?",
  "Yes, small button batteries may power timing devices. All other float batteries must follow the non-ROV battery rules.",
  [c(54,T3,find="Small button batteries")])
q(["float-em"],"float","Can the ROV touch the float, or the float have a tether?",
  "No. The float must work independently with no tether or rope to the shore, bottom or surface, and the ROV cannot interact with it. Any air must be stored on the float.",
  [c(54,T3,find="operate independently")])
