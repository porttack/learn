# Batch 2: how the competition runs (structure, scoring, clock, conduct, inspection, JSEA, who may work on the ROV)
OVW, SCO, TIM, TBN = "Part 1: Product Demonstration, Overview", "Scoring Overview", "Time", "Time Bonus"
CONDUCT, PROC = "Part 3: Competition Rules, 3.1 General", "Part 3: Competition Rules, 3.2 Procedural"
SAF2, INSP, PRE = "2.0 Safety", "2.3 Onsite Safety Inspection", "2.2 Safety Pre-Inspection"

q(["scoring"],"team","How many product demonstrations do we get, and how many tasks are in one?",
  "One product demonstration made of three tasks: Zone Defense, Zero-G Training Camp, and MATE Floats. Companies get two attempts, and regionals may differ.",
  [c(5,OVW,find="two attempts at the")])
q(["scoring"],"team","Which of the two attempts counts?",
  "The higher score of the two is added to your engineering and communication score and your safety score.",
  [c(5,OVW,find="higher score of the two")])
q(["scoring"],"team","What is the most any company can score in total?",
  "805 points across product demonstration, engineering and communication, and safety. The time bonus is extra and is only for the product demonstration.",
  [c(6,SCO,find="TOTAL POINTS = 805")])
q(["scoring"],"team","How many product demonstration points are there?",
  "350 points from the three tasks (the manual lists Task 1 as 125, Task 2 as 155 and Task 3 as 70), plus a time bonus. Size and weight (60), organizational effectiveness (10) and the JSEA (5) are scored on top of that.",
  [c(6,SCO,find="350 points (max)"), c(25,"TASK 1: Zone Defense: Protecting the Pacific",find="Total points = 125"), c(34,"TASK 2: Zero-G Training Camp: From Sea to Space",find="Total points = 155"), c(46,"TASK 3: The Vertical Game: MATE Floats! 2027",find="Total points = 70")])
q(["scoring","documentation"],"team","How are the engineering and communication points split?",
  "Technical documentation 100, engineering presentation 100, marketing display 60, company spec sheet 20, and corporate responsibility 20.",
  [c(6,SCO,find="Marketing displays")])
q(["scoring","documentation"],"team","How much of our total score comes from engineering and communication?",
  "The manual says these components are 40 percent of a company's overall score, which is why it urges starting the documentation and practicing the presentation early.",
  [c(104,"Part 4: Engineering & Communication",find="40% of a company")])
q(["scoring","safety"],"team","How are the safety points split?",
  "20 points for the initial safety and documentation review, 50 for the safety and workmanship inspection, and 10 for the JSEA review. The JSEA also earns 5 points on the product demonstration score sheet.",
  [c(6,SCO,find="Initial Safety and Documentation Review"), c(57,"2.1 Jobsite Safety and Environment Analysis",find="5 points on their product demonstration")])
q(["scoring"],"team","What is organizational and operational effectiveness worth?",
  "Up to 10 points for teamwork, communication, project management, problem solving, and system design and control. The rubric is due to be posted by March 1, 2027.",
  [c(24,"Product Demonstration",find="posted by March 1, 2027")])
q(["scoring"],"team","How long is a product demonstration?",
  "5 minutes to set up, 15 minutes to attempt the tasks, and 5 minutes to break down and leave the station. Regionals may change these times.",
  [c(6,TIM,find="5 minutes to set up")])
q(["scoring"],"team","When does the 15 minute task clock start?",
  "After the full 5 minute setup ends, even if you are not ready. It can start sooner if your CEO tells the judges you are ready. You may put the ROV in the water during setup to test and trim it.",
  [c(7,TIM,find="full 5 minutes of set up time")])
q(["scoring"],"team","Can we pull the ROV out of the water during the run?",
  "Yes, to fix buoyancy, change tools or troubleshoot. The clock keeps running unless a judge decides a stop is needed for reasons beyond your control. You also do not have to surface between tasks.",
  [c(7,TIM,find="buoyancy adjustments")])
q(["scoring"],"team","When does the run clock stop for good?",
  "Only after all tasks are done and the ROV has been piloted to the side of the pool and is in a team member's grasp, unless a judge stops it earlier for reasons beyond your control.",
  [c(7,TIM,find="within the grasp of a company member")])
q(["scoring"],"team","How does the time bonus work?",
  "You get it only if you finish all the tasks, bring the ROV to the surface under its own power so it touches the pool side, and physically touch it before time ends. The bonus is worth 1 point per minute left plus 0.01 per extra second, measured against the 15 minute limit.",
  [c(7,TBN,find="physically touch your vehicle")])
q(["scoring"],"team","What happens if we are slow leaving the station at the end?",
  "You lose 1 point for each extra minute the demo team and equipment are still in the station after the 5 minute breakdown.",
  [c(89,PROC,find="penalized 1 point for each additional minute")])
q(["scoring","safety"],"team","How many people can be on the demo team?",
  "Three to six people operate the ROV at its station. At the World Championship two more students run the float at its own station, for at most eight on the deck, with at most six and two at each station.",
  [c(67,"3.1.3 Service Requirements","OPER-007"), c(88,PROC,find="two additional")])
q(["scoring","safety"],"team","Who is allowed inside the product demonstration station?",
  "Only the demo team and the judges, including during setup and breakdown. Everyone else watches from outside the station or from the viewing areas.",
  [c(89,PROC,find="Only the demo team members and judges")])
q(["scoring"],"team","What can the pool-edge crew say to the pilot?",
  "Only tether management, like how much tether is out. They may not give directions or task information. After a warning, each further problem costs 5 points.",
  [c(90,PROC,find="Only tether management issues")])
q(["scoring","safety"],"team","Can we use phones or video calls during the run?",
  "No. Texting, calling or any video chat is not allowed, and the ROV or control system may not broadcast anything outside the station. Broadcasting data out leads to disqualification.",
  [c(90,PROC,find="NOT permitted during the")])
q(["scoring"],"team","Can we pull on the tether to speed things up?",
  "No. Gently freeing the tether from snags is fine, but pulling to retrieve items or return the ROV faster earns a warning and then 5 points off for each later time.",
  [c(89,PROC,find="Manipulating the tether"), c(90,PROC,find="5 points deducted")])
q(["scoring","safety"],"team","What does a diver assist cost?",
  "5 points each, and the clock does not stop. At the World Championship you ask a station judge, and divers may not be available at a regional.",
  [c(90,PROC,find="each diver assist will incur")])
q(["scoring"],"team","What counts as debris, and what happens if we leave some in the pool?",
  "Debris means pieces of your ROV, weights, floats or other things you made. Leaving any in the pool when time ends is penalized, so recover it with the ROV. Task props are not debris unless the task notes say so.",
  [c(90,PROC,find="Companies are not permitted to leave debris")])
q(["scoring","safety"],"team","Can a team member reach into the pool to get something?",
  "Only arms and hands may go into the pool, and no one may enter the water for a recovery. Breaking that is penalized or leads to disqualification depending on how serious it is.",
  [c(90,PROC,find="No demo team member shall enter the water")])
q(["scoring"],"team","When can the pilot leave the station to work on the ROV?",
  "Only when the ROV is on the surface at the side of the pool.",
  [c(90,PROC,find="Pilots can only leave")])
q(["scoring"],"team","How do we challenge a judge's decision?",
  "Say so right away during the 15 minute run, or while the judge reviews scoring with your CEO in the 5 minute breakdown. The chief judge's ruling is final, and pushing it further can cost points.",
  [c(91,PROC,find="during the 15-minute product demonstration run")])
q(["scoring"],"team","What does the product demonstration station look like?",
  "It is roped off with 2 or 3 chairs and a 6 foot table within 3 m of the pool edge. It is set up so the pilots can only see the ROV through its cameras.",
  [c(89,PROC,find="2-3 chairs")])
q(["scoring"],"team","Can we use our own video to challenge a ruling or the timing?",
  "No. You may film for fun and learning, but video is not used as an instant replay to review judges' decisions or timing.",
  [c(89,PROC,find="instant replay")])
q(["safety"],"team","How many times can we try to pass safety inspection?",
  "Three. After a failure you can fix the problem and be inspected twice more. Fail the third time, with the chief judge confirming, and you are out of the underwater product demonstration. You can still do the engineering and communication parts.",
  [c(56,SAF2,find="re-inspected twice"), c(66,"2.3.1 Safety Inspection Protocol",find="third safety inspection")])
q(["safety","scoring"],"team","Is the safety inspection scored?",
  "New for 2027, it is pass or fail and you do not lose points for failing. The separate workmanship inspection is worth 50 points.",
  [c(66,"2.3.2 Safety Inspection Points",find="pass/fail")])
q(["safety","scoring"],"team","How are workmanship points lost?",
  "You lose 5 to 10 points for each workmanship issue the inspector finds, out of 50. You get only one workmanship inspection.",
  [c(66,"2.3.2 Safety Inspection Points",find="5 to 10 points per issue"), c(66,"2.3.1 Safety Inspection Protocol",find="one workmanship inspection")])
q(["safety"],"team","Can a workmanship problem keep us out of the water?",
  "No. Workmanship problems only cost points. A safety problem is what keeps you out of the water until it is fixed.",
  [c(56,SAF2,find="workmanship standards will have points deducted")])
q(["safety"],"team","When must we do our first safety inspection at the World Championship?",
  "Right after you check in, which is Tuesday June 22 or Wednesday June 23, 2027. You must pass before opening ceremonies on Day 1 or you are out of the underwater product demonstration.",
  [c(65,INSP,find="Tuesday, June 22nd"), c(65,INSP,find="prior to opening ceremonies")])
q(["safety","scoring"],"team","What if we do not show up for our first inspection?",
  "It is done without you, which costs all 50 workmanship points and counts as a failed first safety inspection. You still get two more tries at safety.",
  [c(65,INSP,find="in absentia")])
q(["safety"],"team","What is the Blue PASSED card?",
  "The card you get when you pass inspection, with your company number on it. You show it to the pool practice or product demonstration judge before the ROV goes in the water.",
  [c(65,"2.3.1 Safety Inspection Protocol",find="Blue PASSED Card")])
q(["safety"],"team","Does every piece of equipment have to be inspected?",
  "Yes. Everything used on the ROV must take part in and pass inspection, and using a device that did not is a disqualification. Prepare as if you were heading to a run.",
  [c(65,INSP,find="MUST participate in and pass safety inspection")])
q(["safety"],"team","Should we use see-through enclosures?",
  "MATE highly recommends clear enclosures on the ROV and float. Inspectors must be able to see inside, so if yours is not clear you must open it for them.",
  [c(66,"2.3.2 Safety Inspection Points",find="transparent, see-through"), c(67,"2.3.2 Safety Inspection Points",find="display the contents")])
q(["safety"],"team","What are some safety violations teams have been caught with before?",
  "Using equipment that was not inspected, pneumatics without a diagram or without passing the fluid power quiz, motors or gears not guarded to IP-20, and sharp objects that were not marked.",
  [c(56,SAF2,find="Examples of safety violations")])
q(["safety","documentation"],"team","What are some workmanship violations teams have been caught with before?",
  "An SID with no fuse or no FLA, loose boards, weak strain relief, a messy control box with unlabeled wires, bad terminations, exposed copper, and jumper pins in the final control box.",
  [c(56,SAF2,find="Examples of workmanship violations"), c(57,SAF2,find="Jumper pins")])
q(["safety","documentation"],"team","Who has to make a JSEA, and what happens without one?",
  "Companies going to the World Championship must submit one, bring it to the safety inspection and show it at the mission station before each attempt. You earn 5 points for presenting it, and no JSEA means no product demonstration run. A regional may or may not require it.",
  [c(57,"2.1 Jobsite Safety and Environment Analysis",find="without a JSEA will not be allowed")])
q(["safety","documentation"],"team","What should the JSEA cover?",
  "Only deck and dive operations: entering the deck, system setup, power up checks, pool side operation, launch and recovery, and breakdown. Shop and tool safety for building the ROV does not belong in it.",
  [c(59,"2.1 Jobsite Safety and Environment Analysis",find="deck/dive operations only")])
q(["safety","documentation"],"team","What is a JSEA?",
  "A step by step list of a job's tasks, the hazards at each step, and the controls that reduce the risk. It also names who is responsible for each safeguard. Offshore companies use them all the time.",
  [c(57,"2.1 Jobsite Safety and Environment Analysis",find="step-by-step"), c(58,"2.1 Jobsite Safety and Environment Analysis",find="Assign responsibility")])
q(["safety","documentation"],"team","In what order should safeguards in a JSEA be chosen?",
  "First try to eliminate the risk, then engineer a way to reduce it, and only then rely on personal protective equipment for what remains.",
  [c(58,"2.1 Jobsite Safety and Environment Analysis",find="Safeguard Hierarchy")])
q(["safety","room-inventory"],"team","What should we wear at the pool and in the workshop?",
  "Closed-toe shoes on the pool deck and safety glasses whenever you work on the vehicle. Tie back long hair and secure loose clothing and jewelry.",
  [c(92,"3.3 Design & Safety Considerations",find="Close-toed shoes")])
q(["safety"],"team","Are wireless controllers allowed?",
  "Radio transmitters on a separate battery are permitted, but MATE will not stop the clock for interference, and nearby controllers can even hijack yours. Use them at your own risk.",
  [c(92,"3.3 Design & Safety Considerations",find="hijack")])
q(["safety"],"team","Do we need life jackets?",
  "Not at the World Championship, and none are provided. A regional may require them, so ask your regional coordinator.",
  [c(92,"3.3 Design & Safety Considerations",find="Personal flotation devices")])
q(["scoring"],"team","Who is allowed to work on the ROV?",
  "Only student company members. Teachers, mentors, parents and non-competing students can advise but cannot work on it, which includes writing or editing code, at home, at school or at the event.",
  [c(87,CONDUCT,find="ALL work done on the vehicle")])
q(["scoring"],"team","Can adults do the calibration or fix the ROV at the event?",
  "No. Calibration and field maintenance must be done by company members, not mentors or advisors.",
  [c(68,"3.1.4 Maintenance and Calibration Requirement","OPER-008"), c(68,"3.1.4 Maintenance and Calibration Requirement","OPER-009")])
q(["scoring"],"team","Can we buy a complete ROV?",
  "No. Buying and competing with a complete assembled commercial ROV is not allowed. Kits and commercial or reused parts are fine if they meet the rules and you can explain why you chose them.",
  [c(88,CONDUCT,find="complete, assembled, commercial")])
q(["scoring","documentation"],"team","Is it okay to buy parts instead of building them?",
  "Yes, commercial and reused parts are fine if they meet the specs. The judges score how well you explain the choice, including build versus buy and new versus used, in your documentation and presentation.",
  [c(87,CONDUCT,find="build or buy")])
q(["scoring"],"team","What if we miss our assigned time slot?",
  "You get no score for that category. Slots cannot be swapped with another company.",
  [c(88,PROC,find="NOT permitted to switch time slots")])
q(["scoring","frame"],"team","When should we show up for size and weight at the World Championship?",
  "In the on-deck circle 20 to 30 minutes before your run. If you are late, you still must be measured first, and the mission clock starts anyway.",
  [c(88,PROC,find="20 to 30 minutes")])
q(["scoring"],"team","Will our regional use the same rules and scoring?",
  "Not necessarily. The manual says over and over that regionals can change tasks, timing, attempts, documents and equipment. Ask your regional coordinator or read your regional contest's website.",
  [c(5,OVW,find="Regional competitions may not include all three tasks")])
q(["scoring","documentation"],"team","Where do we ask MATE a rules question?",
  "Post it on the MATE ROV Competition Forum Board, where staff answer so every company sees it. Search first so you do not repeat a question, and name the rule, such as ELEC-002R, and your class. All rulings go on the 2027 Official Rulings thread.",
  [c(55,"1.0 General",find="Forum")])
