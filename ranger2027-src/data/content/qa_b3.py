# Batch 3: Task 1, Zone Defense: Protecting the Pacific
T1 = "TASK 1: Zone Defense: Protecting the Pacific"
T11, T12, T13 = "Task 1.1 The Seagrass Field Championship", "Task 1.2 Mid-water play by play", "Task 1.3 Deep Sea Relay"

q(["scoring"],"rov","How many points are in Task 1, and how is it split?",
  "The manual gives Task 1 a total of 125 points across three parts: 1.1 seagrass field, 1.2 mid-water species program, and 1.3 deep sea relay. The listed items add up to 120 (50, 25 and 45). The three task totals add to the manual's stated 350, so a Task 1 item may be listed 5 points low. Ask MATE or check the rulings.",
  [c(25,T1,find="Total points = 125"), c(25,T1,find="Install the primary node")], low=True)
q(["scoring"],"rov","Does Task 1 have to be done in a set order?",
  "No. The Task 1 missions can be done in any order, and you can leave for other tasks and come back.",
  [c(25,T1,find="may be completed in any order")])
q(["frame","scoring"],"rov","How do we collect the seagrass, and what is it worth?",
  "Take the healthy seagrass from its 30 cm by 30 cm green square on the bottom and put it on the pool deck for 5 points. The seagrass is a painted PVC tee with pipe cleaners.",
  [c(26,T11,find="healthy seagrass bed")])
q(["imaging","scoring"],"rov","How does the transect survey work?",
  "An 8 m rope runs through the area with ten 2 inch numbers, 0 through 9. Drive along it and show the judge all ten on one of your cameras for 10 points. Seeing at least four but not all ten earns 5.",
  [c(26,T11,find="ten 2-inch numbers")])
q(["imaging","scoring"],"rov","Could a transect number be face down?",
  "No. Numbers may face up or sideways, but never down toward the pool floor. The judge has to be able to read each one on your video.",
  [c(26,T11,find="face down against the bottom")])
q(["frame","scoring"],"rov","How do we score the seedling planting?",
  "Plant two seedlings in each of the two black 30 cm squares attached to the transect rope, for 5 points per square and 10 total. Four seedlings wait at the pool side at the start.",
  [c(26,T11,find="plant two seagrass seedlings in each")])
q(["frame","scoring"],"rov","What counts as a planted seedling?",
  "The green base tee must be completely inside the black pipe of the square. Both seedlings in a square must be inside to score, and they must stay there all run. If one is moved out you lose the points but can replant it.",
  [c(26,T11,find="completely inside the black pipe")])
q(["scoring"],"rov","What if only one seedling is in a square?",
  "No points for that square yet, but you can keep moving the seedling or seedlings into place until both are inside.",
  [c(26,T11,find="or only one")])
q(["imaging","scoring"],"rov","How does the seagrass image comparison work?",
  "Compare last year's 10 by 10 grid image, kept at the mission station, with the current laminated grid on the pool bottom. Green squares mean seagrass. Tell the judge the overall change in green squares for 5 points.",
  [c(26,T11,find="10x10 grid"), c(27,T11,find="overall")])
q(["imaging","scoring"],"rov","How do we report the change in the grid?",
  "Report the net change in green squares: 62 green before and 67 now is a recovery of 5 squares, 58 before and 47 now is a decrease of 11, and no change is zero squares.",
  [c(27,T11,find="62 green squares")])
q(["rov-sensors","scoring"],"rov","What are the two parts of the turbidity task?",
  "Remove the cover from the water sample for 5 points, then report the sample's turbidity in NTU and its level for another 5, up to 10 in all.",
  [c(25,T1,find="Remove the cover"), c(27,T11,find="successfully removing the cover is defined")])
q(["frame","rov-sensors"],"rov","What is the turbidity cover and does it count as debris?",
  "It is a 3 inch PVC end cap with a rope handle. Once the ROV controls it and it no longer touches the 2 inch pipe it counts, and it is not debris, so you can leave it on the bottom or bring it up.",
  [c(27,T11,find="NOT considered")])
q(["rov-sensors"],"rov","How can we measure turbidity: in the water or on the surface?",
  "Either one. You can measure in place in the 2 inch pipe, or bring a sample to the pool side and test it there. Both earn the same 5 points.",
  [c(27,T11,find="in situ")])
q(["rov-sensors"],"rov","What is the water sample made of, and can we calibrate against anything?",
  "Water mixed with salt for density and milk for cloudiness. MATE keeps a turbid sample on the pool deck for teams to test, calibrate and compare their sensors against.",
  [c(27,T11,find="mixed with salt"), c(28,T11,find="available on the pool deck")])
q(["rov-sensors","scoring"],"rov","What is the HIGH turbidity level?",
  "Anything above 500 NTU. The other levels are ZERO under 5, LOW 5.01 to 40, and MEDIUM 40.01 to 500.",
  [c(28,T11,find="HIGH")])
q(["rov-sensors","wiring-sid"],"rov","Can the turbidity sensor be an independent sensor?",
  "Yes, it may be built as one but does not have to be. An independent sensor needs surface power and a SID of its own, and it can be removable so it is left out of the ROV weight.",
  [c(74,"3.3.2 Independent Sensors",find="but is not required to be"), c(61,"2.2.1 Safety documentation requirements",find="turbidity sensor for Task 1.1")])
q(["frame","scoring"],"rov","How does the crab trap task work?",
  "Place a new crab trap upright inside a 40 cm yellow square on the bottom for 5 points, and bring the old trap to the pool deck for 5 more. The two traps are identical mesh covered PVC frames with a #386 U-bolt on top.",
  [c(28,T11,find="40 cm x 40 cm")])
q(["frame","scoring"],"rov","When is the new crab trap counted as deployed?",
  "When it is no longer touching the ROV, completely inside the yellow pipe, and upright. It must stay there all run, or you lose the points and have to redeploy it.",
  [c(28,T11,find="completely inside the yellow")])
q(["frame"],"rov","How heavy are the Task 1 props?",
  "In water, the crab traps weigh under 15 N, the primary node under 20 N, and the pressure and tilt sensor under 30 N.",
  [c(28,T11,find="less than 15 Newtons"), c(31,T13,find="less than 20 Newtons"), c(32,T13,find="less than 30 Newtons")])
q(["frame"],"rov","What do we grab to carry props with a #386 U-bolt?",
  "The crab traps, the solar panels, and the cargo payload all have a #386 U-bolt as the carrying point. The cargo payload may only be carried by its U-bolt.",
  [c(28,T11,find="#386 U-bolt"), c(35,"Task 2.1 Solar Panel Pit Stop",find="#386 U-bolt"), c(41,"Task 2.4 Catch the Pass: Cargo Payload Docking",find="they cannot attach to any other")])
q(["imaging","scoring"],"rov","What is the mid-water program task?",
  "Develop a program that finds organisms in a MATE video and draws a box around each one. It earns 5 points when you submit an explanation of the program before the event and bring a printed copy to the mission station.",
  [c(29,T12,find="bounding box around any organism")])
q(["imaging","documentation"],"rov","Do we need to submit the program explanation early?",
  "At the World Championship, yes, submit it with your other documents, and the file type is called explanation of program. You must also carry a printed copy to the mission station. A regional may or may not require early submission.",
  [c(29,T12,find="explanation of program")])
q(["imaging"],"rov","Can we improve the program after we submit it?",
  "Yes. What you bring to the mission station may be different from what you turned in.",
  [c(29,T12,find="allowed")])
q(["imaging"],"rov","What do we get to run the mid-water program on?",
  "A USB type A thumb drive with a 45 second mp4 video, handed to you when the run starts. Practice videos and a few annotated examples are available beforehand.",
  [c(29,T12,find="45 second .mp4"), c(31,T12,find="Practice videos")])
q(["imaging"],"rov","What counts as a species of interest, and what is marine snow?",
  "Any organism that is not marine snow, the small white drifting particles. You can mark a definite species and a possible species with different box colors.",
  [c(29,T12,find="not marine snow")])
q(["imaging","scoring"],"rov","How many points is identifying species worth?",
  "20 points if your program does it autonomously, or 10 points if a person watches and enters the data manually.",
  [c(25,T1,find="Autonomously – 20 points")])
q(["imaging","documentation"],"rov","What must the annotation spreadsheet show?",
  "An entry for every species of interest, definite or possible, with the time it first appears and the time it disappears in the video. For example, species 2 seen from the 16 second mark to the 23 second mark.",
  [c(30,T12,find="annotated table")])
q(["imaging"],"rov","How autonomous does the program have to be for 20 points?",
  "You may open the video and start the program by hand, but the program itself must draw the boxes and fill in the spreadsheet. You must show the whole video run and the spreadsheet before time ends.",
  [c(30,T12,find="manually input the mp4 video")])
q(["imaging"],"rov","Can we write the manual annotation on paper?",
  "You can take notes on paper while you watch, but the data must be typed into a computer spreadsheet before you show the judge. A paper sheet is not accepted.",
  [c(31,T12,find="cannot show the judge a")])
q(["frame","scoring"],"rov","What are the points and rules for installing the primary node?",
  "10 points for putting the milk crate node completely inside the orange 35 cm square, not touching the ROV. If any part rests on the pipe it does not count, and it must stay there all run.",
  [c(31,T13,find="35 cm x 35 cm")])
q(["frame","scoring"],"rov","How do we connect the primary node to the generator?",
  "The generator is on the bottom within 1 m of the node's square. Remove its cover for 5 points, then push the node's 2 inch connector into the generator's 3 inch port for 5 more. It must stay in all run.",
  [c(31,T13,find="within 1 meter of the primary node"), c(32,T13,find="2-inch connector no longer in contact")])
q(["frame","rov-sensors","scoring"],"rov","What are the three pressure and tilt sensor jobs?",
  "Install it in its red 50 cm square for 5 points, connect it to the primary node for 5 points, and level it for 15 points. All three legs must be inside the red pipe.",
  [c(32,T13,find="50 cm x 50 cm"), c(32,T13,find="three legs of the sensor")])
q(["frame","rov-sensors"],"rov","How is the sensor connected to the node?",
  "A 2 m rope joins a connector to the sensor. Push the connector's two half inch pipes into the node's two 1 and a half inch pipes. The red square is within 1 m of the orange square.",
  [c(32,T13,find="2 meters of")])
q(["rov-sensors","scoring"],"rov","How is the sensor leveled and what counts as level?",
  "Each leg has a hex bolt, and turning the tee at the top of a leg raises or lowers it. The sensor is level when the bubble in the bubble level is completely inside the 2 degree circle, and you show the judge.",
  [c(33,T13,find="2o circle")])
q(["rov-sensors","scoring"],"rov","Can we level the sensor on the surface and then place it?",
  "No. Leveling must be done on the bottom of the pool. You can level it before or after connecting it to the node.",
  [c(32,T13,find="bottom of the pool")])
q(["rov-sensors"],"rov","Does the sensor need to stay level for the whole run?",
  "The install and connection points must stay in place all run. For leveling, the manual defines success as showing the judge the bubble inside the 2 degree circle, so show it clearly.",
  [c(33,T13,find="Companies must show the station")], low=True)
q(["imaging","rov-sensors","scoring"],"rov","How many points are in Task 1.3?",
  "Up to 45 by the listed items: 10 for the primary node, up to 10 for the generator connection, and up to 25 for the sensor (5 install, 5 connect, 15 level).",
  [c(25,T1,find="Anchor the Starting Block")])
q(["scoring"],"rov","How many points are in Task 1.1 and 1.2?",
  "Task 1.1 items add up to 50: seagrass 5, transect up to 10, seedlings 10, image comparison 5, turbidity up to 10, crab traps up to 10. Task 1.2 adds up to 25: 5 for the program and up to 20 for the identification.",
  [c(24,T1,find="Draft the All-Stars"), c(25,T1,find="Mid-water Play by Play")])
