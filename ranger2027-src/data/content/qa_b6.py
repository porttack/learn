B = "b2027"
# Batch 6: documentation, deadlines, engineering and communication, spec folder, briefing
P4, P5, DOCS, DL = "Part 4: Engineering & Communication", "Part 5: Submission Guidelines and Key Deadlines", "5.1 Documentation", "5.2 Key Deadlines"
PRE, VID = "2.2 Safety Pre-Inspection", "5.1.1 Video Demonstration Requirements"

q(["documentation"],"team","What documents must a World Championship company submit?",
  "Seven core items: technical documentation, spec sheet, SID, JSEA, safety review, marketing display, and a fluid power diagram if you use fluid power. The float adds a design document and its own SID, and each independent sensor adds a SID. Corporate responsibility, the species program explanation and the loss of communications protocol are optional.",
  [c(105,DOCS,find="are required to submit technical")])
q(["documentation","safety"],"team","What goes in the safety pre-inspection?",
  "Technical documentation, company spec sheet, SIDs (electrical, pneumatic and hydraulic as used), the non-ROV device design and SID if used, the company safety review, and the JSEA. It is worth 20 points. Regionals may not require all of them.",
  [c(60,PRE,find="Safety pre-inspection document submissions")])
q(["documentation"],"team","What file format do documents have to be?",
  "Searchable PDF. The technical documentation may be up to 8 MB and every other document up to 2 MB.",
  [c(105,DOCS,"DOC-006"), c(105,DOCS,"DOC-007")])
q(["documentation"],"team","What are the marketing display file rules?",
  "A single PDF, at least 300 dpi, sized for 24 by 36 inch or A1 poster output, fonts embedded, RGB color, no crop marks or bleeds, under 25 MB. The printed display at the event is 48 by 36 inches.",
  [c(105,DOCS,"DOC-008"), c(106,DOCS,find="48 in x 36 in")])
q(["documentation"],"team","How must we name our documents?",
  "Company ID, school or organization name, company name, document type, and 2027, joined with underscores and ending in .pdf. The document type is one of eight labels: technical documentation, spec sheet, SID (electrical or fluid), float design, safety review, JSEA, marketing display, corporate responsibility.",
  [c(106,DOCS,"DOC-010")])
q(["documentation"],"team","What is a team ID, and does it change?",
  "Four numbers followed by a letter, like 0098A. It stays the same from year to year, and a new team gets one when registering. It goes in every document name.",
  [c(106,DOCS,find="Team ID numbers are four numbers")])
q(["documentation","scoring"],"team","How do we submit the documents?",
  "All final documents in one email or form. Revised documents sent later are not accepted, and the date stamp sets your initial submission. Check that every file attached and that it all uploaded.",
  [c(106,DOCS,find="final documents in one email")])
q(["documentation","scoring"],"team","When are the World Championship documents due?",
  "11:59 PM Hawaii time on May 20, 2027. Regionals set their own date and where to send documents.",
  [c(106,DOCS,"DOC-011"), c(108,DL,find="May 20, 2027")])
q(["documentation","scoring"],"team","How can we lose points on the initial safety and documentation review?",
  "By turning documents in late, going over a size or page limit, using the wrong file name, or not sending everything on one form. A SID with no fuse symbol or no FLA, a missing FLA meter photo in the safety review, or a missing fluid or non-ROV diagram also cost points.",
  [c(106,DOCS,"DOC-012"), c(64,PRE,find="Penalty points will be deducted")])
q(["documentation"],"team","What are the video demonstration rules?",
  "Submit links to a YouTube, Vimeo or Google Drive video that anyone with the link can open. It must show the company ID, school and company name, and 2027. You can send the spec video and the product demonstration as two videos, and the demonstration part must be one uncut take.",
  [c(107,VID,"DOC-015")])
q(["documentation","scoring"],"team","When is the video due and when will MATE reply?",
  "May 15, 2027 at 11:59 PM Hawaii time, with no extensions. MATE reviews them and replies by May 19, and may take up to 5 working days, so send it early.",
  [c(107,VID,"DOC-014"), c(107,VID,find="respond by May 19th")])
q(["documentation","scoring"],"team","What happens if our video does not show the specs and tasks?",
  "The company is not eligible for the World Championship. No video is accepted after May 15 and no conferences are scheduled after that.",
  [c(107,VID,find="not eligible to participate")])
q(["documentation","scoring"],"team","What are the key dates for the 2027 season?",
  "Registration opens December 1, 2026. The fluid power quiz deadline is April 30, 2027. Registering for the World Championship closes May 12. Videos are due May 15 and documents May 20. Regionals have their own dates.",
  [c(107,DL,find="December 1, 2026"), c(108,DL,find="May 12, 2027")])
q(["documentation","float-em"],"float","What other deadlines might apply to us?",
  "Pressure relief valve specs for the float by May 1, 2027 or 2 weeks before a regional. Soft pressure device specs by May 15, 2027. The scoring rubrics are due to be posted by March 1, 2027. Equipment sharing needs 4 weeks notice for the World Championship.",
  [c(74,NRD if False else "3.3.1 Non-ROV Device Power Specifications",find="May 1st, 2027"), c(81,"3.6.4 Pressure Operated Devices (PSO)",find="May 15th, 2027"), c(86,"3.9.1 Companies Sharing Equipment",find="at least 4 weeks")])
q(["documentation"],"team","What is on the company spec sheet?",
  "One page with team ID, company and school name, home place, travel distance, past participation, a company photo with names and roles, and grade levels. For the ROV: name, total cost including donated items, size and weight, student hours, safety features, special features and a photo.",
  [c(94,"4.1 Company Spec Sheet",find="Total student-hours")])
q(["documentation","scoring"],"team","How hard are the spec sheet points?",
  "The manual calls it an easy 20 points if all the information is there, it is one page, the file size and name are right, and it is on time. Anything past page one is not scored.",
  [c(95,"4.1 Company Spec Sheet",find="easy")])
q(["documentation","scoring"],"team","How long can the technical documentation be?",
  "25 pages, counting the SID, safety checklists and all appendices. Anything past page 25 is not evaluated. Each judge scores up to 100 points, and revised versions are not rescored.",
  [c(96,"4.2 Technical Documentation",find="limited to 25 pages")])
q(["documentation"],"team","What should the technical documentation focus on?",
  "The technical and safety aspects of the ROV, the reasons behind design choices, and a critical look at testing and troubleshooting. It should be logical and complete, and useful to future team members.",
  [c(95,"4.2 Technical Documentation",find="design rationale")])
q(["documentation"],"team","Can we reuse last year's technical document?",
  "Write original content and do not reuse parts of old documents. If a choice is the same as last year, say so in your own words and explain why it still fits.",
  [c(95,"4.2 Technical Documentation",find="original content")])
q(["documentation","scoring"],"team","Why does build versus buy matter?",
  "Judges give points for explaining why you built or bought a part, and why new or reused. Buying or reusing is never penalized by itself. The explanation is what is scored.",
  [c(95,"4.2 Technical Documentation",find="build vs. buy")])
q(["documentation"],"team","Can we use AI to write our documentation or presentation?",
  "No. The manual says AI must not be used to write or prepare the technical documentation or engineering presentation. If you used AI during the build, explain how it supported your learning without replacing it.",
  [c(93,P4,find="Notes on the use of AI"), c(94,P4,find="must not use AI to write")])
q(["documentation","scoring"],"team","How does the engineering presentation work?",
  "A 15 minute talk to a panel of professionals, then up to 15 minutes of questions. Every student must be ready to take part. It is scored on its own, so facts only in your technical document earn nothing here.",
  [c(96,"4.3 Engineering Presentation",find="15 minutes to deliver")])
q(["documentation"],"team","Can we use slides in the engineering presentation?",
  "No. Electronic slide shows are not permitted and MATE provides no projector or screens. Handouts are fine. You must bring the ROV but cannot power it.",
  [c(97,"4.3 Engineering Presentation",find="Electronic forms of presentation")])
q(["documentation"],"team","Can we show videos in the engineering presentation?",
  "You may bring up to two videos of at most 30 seconds each to show something that is hard to show without powering the ROV. They cannot contain an explanation, you bring your own device, and the time counts toward your 15 minutes.",
  [c(97,"4.3 Engineering Presentation",find="maximum of two videos")])
q(["documentation"],"team","Who can answer the judges' questions?",
  "All students should be ready. Someone can hand a question to the teammate who led that system without penalty. Mentors and instructors may watch but may not take part.",
  [c(97,"4.3 Engineering Presentation",find="defer the question")])
q(["documentation"],"team","How should we prepare for the presentation?",
  "Learn the whole ROV, not only your part, read the technical document together, and practice explaining instead of memorizing. Ask mentors to give feedback on your talk and your answers.",
  [c(98,"4.3 Engineering Presentation",find="Know your ROV beyond your specialty")])
q(["documentation"],"team","Who is the marketing display for?",
  "A non-technical audience including judges from marketing and public relations and visitors who may know nothing about ROVs. It should sell your company and not be a copy of the technical documentation.",
  [c(98,"4.4 Marketing Display",find="non-technical audience")])
q(["documentation","scoring"],"team","How is the marketing display scored?",
  "By professionals who score the display on content and, on site, aesthetics. The score overview lists 60 points for it, up from 50 in 2026, which fits the total rising from 745 to 805. The display section still says each judge gives up to 50, so check the rubric when MATE posts it.",
  [c(6,SCO if False else "Scoring Overview",find="Marketing displays"), c(99,"4.4 Marketing Display",find="50 points max")], low=True)
q(["documentation"],"team","What do World Championship companies submit for the marketing display?",
  "Submit a digital copy on May 20 with your other documents so judges can see the content before the event. You also must bring the same printed version and your own display board.",
  [c(99,"4.4 Marketing Display",find="submit a digital copy")])
q(["documentation","room-inventory"],"team","How big can the display board be?",
  "The text and pictures cannot take more than 36 inches tall by 48 inches wide, and nothing may be mounted above it. MATE provides no boards, but gives tables, shared by two companies, plus scissors, tape and glue.",
  [c(99,"4.4 Marketing Display",find="36” tall by 48” wide"), c(100,"4.4 Marketing Display",find="scissors, tape")])
q(["documentation"],"team","What should we not leave on the display table?",
  "Anything you would hate to lose. Items not attached or marked please do not remove may be taken as giveaways.",
  [c(99,"4.4 Marketing Display",find="giveaways")])
q(["documentation","scoring"],"team","What is corporate responsibility worth and how is it submitted?",
  "Up to 20 points, reviewed by competition coordinators. It is submitted as one PDF of up to 8 MB, and links to videos or media are allowed if they are open to everyone.",
  [c(100,"4.5 Corporate Responsibility",find="up to 20 points"), c(106,DOCS,"DOC-009")])
q(["documentation","scoring"],"team","What kinds of corporate responsibility count?",
  "Education initiatives like mentoring teams, community engagement like booths and media coverage, environmental impact like water monitoring or cleanups, and knowledge sharing like open source code and project blogs. MATE emphasizes going deeper in two or three categories rather than covering all four.",
  [c(101,"4.5 Corporate Responsibility",find="Education focused initiatives"), c(103,"4.5 Corporate Responsibility",find="two (or three)")])
q(["documentation","scoring"],"team","What do we include in the corporate responsibility write up?",
  "The type of activity, where and when and how long, how many people took part, what you did and what came of it, and for media outreach a press release, contact list and coverage summary. Impact and outcomes matter most.",
  [c(102,"4.5 Corporate Responsibility",find="Type of activity")])
q(["documentation"],"team","What should a project notebook have?",
  "Research, ideas, designs, alternatives you compared, experiments, data, specs and test results, plus spending, donations and each member's time. Keep it all season, not just before documents are due.",
  [c(104,P4,find="project notebook")])
q(["documentation"],"team","What problems should we document?",
  "A good rule of thumb is anything that took you longer than 20 minutes to sort out, along with how you tracked it down and what you learned.",
  [c(104,P4,find="more than 20 minutes")])
q(["documentation","room-inventory","safety"],"team","What spec sheets should we keep on hand?",
  "A folder, paper or digital, with specification sheets for every purchased part, and test procedures and results for anything homemade. For a thruster, print its spec section and note any software current limits you added. Inspectors may ask for them.",
  [c(64,PRE,find="folder with specification sheets")])
q(["documentation"],"team","Where do I find examples of past documents?",
  "The manual points to past examples in the MATE ROV Competition Archives and in its own links, including SIDs, safety reviews and float documents from 2026.",
  [c(95,"4.1 Company Spec Sheet",find="Archives")])
q(["scoring","documentation"],"team","What jobs should a company have?",
  "The manual suggests a CEO, a CFO, someone for regulatory affairs who knows the rules, R&D, systems engineering and testing, fundraising and marketing, and an ESG research analyst. One person can hold several roles.",
  [c(3,"Think of Yourselves as Entrepreneurs",find="CFO")])
q(["scoring"],"team","How do we get to the World Championship?",
  "By advancing from a regional, or by sending a video demonstration that MATE approves if you live too far from a regional. No RANGER company competes there without one of those.",
  [c(5,"RANGER Class, Regional Participation/Demonstration",find="prohibitively far")])
q(["scoring"],"team","When is the World Championship?",
  "In June 2027 in the Pacific Northwest, the 25th MATE World Championship. Check-in and the first safety inspection are Tuesday June 22 or Wednesday June 23.",
  [c(8,"Context & Need",find="home field"), c(65,"2.3 Onsite Safety Inspection",find="Tuesday, June 22nd")])
q(["documentation","scoring"],"team","What practice resources does MATE provide?",
  "Seagrass practice images, mid-water practice videos, hurricane eye and data point practice examples, and MATE Floats practice data. A PaleBlue simulator of the 2027 tasks is planned for late winter or early spring 2027.",
  [c(54,"Product Demonstration Resources",find="Seagrass restoration practice images")])
q(["frame","scoring"],"team","When will the prop building instructions come out?",
  "They are released separately from the competition manual.",
  [c(55,"Product Demonstration Prop Building Instructions & Photos",find="released separate")])
q(["scoring","safety"],"team","Will judges talk to our mentors?",
  "Only during pre and post competition briefings. During the run, judges and officials talk to students about product demonstration issues.",
  [c(91,PROC if False else "Part 3: Competition Rules, 3.2 Procedural",find="will only communicate with")])
q(["frame","scoring"],"team","What are the RANGER specs in the competition briefing?",
  "12 V and 25 A DC with conversion allowed topside and on the ROV, ATO or MINI blade fuses, pneumatics and hydraulics allowed, no lasers, a required camera, depth up to 6 m at the international event, 90 cm maximum size, and 22 kg maximum weight.",
  [c(8,"Specs",doc=B,find="12 volts, 25 amps DC")])
q(["scoring","frame"],"team","Which classes get the same tasks as RANGER?",
  "The briefing tags every task with the classes that attempt it. Turbidity, species identification, the hurricane track and the autonomous options are tagged for EXPLORER, PIONEER and RANGER, while NAVIGATOR and SCOUT have their own float task.",
  [c(5,"Design Brief",doc=B,find="EX PN RN")])
