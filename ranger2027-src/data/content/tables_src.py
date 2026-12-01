# Source for tables.json (structured data). Run: python3 -I data/content/tables_src.py
exec(open(Path(__file__).with_name("_lib.py") if False else __file__.replace("tables_src.py","_lib.py")).read())
T = []
def t(id, title, tags, vehicle, columns, rows, cites, note=None):
    e = {"id": id, "title": title, "tags": tags, "vehicle": vehicle, "columns": columns, "rows": rows, "cite": cites}
    if note: e["note"] = note
    T.append(e)

t("tbl-size","Size score (length + width + height, everything attached)",["frame","scoring"],"rov",
  ["Total L+W+H","Points"],[["under 100 cm","+30"],["100.1 to 130 cm","+10"],["130.1 to 160 cm","+5"],["over 160.1 cm","0"]],
  [c(24,"Size and Weight Restrictions",find="100.1 to 130 cm")],
  "No single dimension may exceed 90 cm (MECH-002). Tether, topside control box, float and removable independent sensors are not measured.")
t("tbl-weight","Weight score (in air)",["frame","scoring"],"rov",
  ["Weight","Points"],[["under 6 kg","+30"],["6.01 to 10 kg","+10"],["10.01 to 15 kg","+5"],["15.01 to 22 kg","0"]],
  [c(24,"Size and Weight Restrictions",find="6.01 - 10 kg")],
  "Over 22 kg may not compete (MECH-002). Weight excludes the tether, topside system, float and removable independent sensors.")
t("tbl-fuse-rov","ROV fuse size from measured in-water full load amps (FLA)",["wiring-sid","safety"],"rov",
  ["Full load amps","Fuse size","Fuse color"],
  [["under 10.5 A","10 A","Red"],["10.6 to 15.5 A","15 A","Blue"],["15.6 to 20.5 A","20 A","Yellow"],["20.6 to 26.3 A","25 A","Clear"]],
  [c(75,"3.3.3 Current","ELEC-008R",find="20.6 A to 26.3 A")],
  "Measure with the ROV in water at full down and full forward on all motors. ATO or MINI blade fuses only.")
t("tbl-fuse-float","Float battery type and maximum fuse size",["float-em","safety"],"float",
  ["Battery type","Maximum fuse"],
  [["NiMH AA","2.0 A"],["NiMH C or D","5.0 A"],["NiMH 9 volt","200 mA"],["NiMH or AGM 12 V brick","5.0 A"]],
  [c(72,"3.3.1 Non-ROV Device Power Specifications",find="NiMH AA"), c(71,"3.3.1 Non-ROV Device Power Specifications","ELEC-NRD-003")],
  "Multi-cell packs wrapped together use the small-cell size. The float's overall fuse may be 5 A at most (ELEC-NRD-004).")
t("tbl-turbidity","Turbidity levels (report NTU and the level)",["rov-sensors","scoring"],"rov",
  ["Level","NTU"],[["ZERO","under 5.00"],["LOW","5.01 to 40.00"],["MEDIUM","40.01 to 500.00"],["HIGH","over 500"]],
  [c(28,"Task 1.1 The Seagrass Field Championship",find="40.01 to 500.00")])
t("tbl-saffir","Saffir-Simpson hurricane wind scale used in Task 2.3",["scoring"],"rov",
  ["Category","Wind speed (km/h)","Wind speed (mph)"],
  [["5","over 252","over 156"],["4","209 to 251","130 to 156"],["3","178 to 208","111 to 129"],["2","154 to 177","96 to 110"],
   ["1","119 to 153","74 to 95"],["Tropical storm","62 to 118","39 to 73"],["Tropical depression","under 61","under 38"]],
  [c(39,"Task 2.3 Video Review",find="209 to 251")])
t("tbl-points","Where the 805 points come from",["scoring"],"team",
  ["Part","Component","Max points"],
  [["Product demonstration","Three tasks (plus time bonus)","350"],["Product demonstration","Size and weight","60"],
   ["Product demonstration","Organizational effectiveness","10"],["Product demonstration","JSEA presented at the station","5"],
   ["Engineering and communication","Technical documentation","100"],["Engineering and communication","Engineering presentation","100"],
   ["Engineering and communication","Marketing display","60"],["Engineering and communication","Company spec sheet","20"],
   ["Engineering and communication","Corporate responsibility","20"],["Safety","Initial safety and documentation review","20"],
   ["Safety","Safety and workmanship inspection","50"],["Safety","JSEA review","10"]],
  [c(6,"Scoring Overview",find="TOTAL POINTS = 805")],
  "The rows add to 805 as the manual states. The manual's marketing display section mentions 50 points per judge, so the 60 may be split.")
t("tbl-task-points","Task point totals",["scoring"],"team",
  ["Task","Listed total","Sum of listed items"],
  [["Task 1 Zone Defense","125","120"],["Task 2 Zero-G Training Camp","155","155"],["Task 3 MATE Floats!","70","70"]],
  [c(25,"TASK 1: Zone Defense: Protecting the Pacific",find="Total points = 125"), c(34,"TASK 2: Zero-G Training Camp: From Sea to Space",find="Total points = 155"), c(46,"TASK 3: The Vertical Game: MATE Floats! 2027",find="Total points = 70")],
  "Task 1's listed items add to 120, not 125. This is a possible error in the manual.")
t("tbl-docs","Document limits for the World Championship",["documentation"],"team",
  ["Document","Limit","File size"],
  [["Technical documentation","25 pages including SID and appendices","8 MB"],["Company spec sheet","1 page","2 MB"],
   ["Electrical SID","1 page, 8.5 by 11 in","2 MB"],["Float design document (DOC-004)","2 pages plus 1 page SID","2 MB"],
   ["Marketing display (digital)","single PDF, A1 or 24 by 36 in, 300 dpi","25 MB"],["Corporate responsibility","one PDF","8 MB"]],
  [c(96,"4.2 Technical Documentation",find="limited to 25 pages"), c(105,"5.1 Documentation","DOC-007"), c(106,"5.1 Documentation","DOC-009")],
  "All required documents are searchable PDFs named per DOC-010.")
t("tbl-dates","Key dates, 2027 season",["documentation","scoring"],"team",
  ["Date","What"],
  [["Dec 1, 2026","Registration opens"],["Mar 1, 2027","Scoring rubrics due to be posted"],["Apr 30, 2027","Fluid power quiz deadline"],
   ["May 1, 2027","Float pressure relief valve specs due (or 2 weeks before a regional)"],["May 12, 2027","Last day to register for the World Championship"],
   ["May 15, 2027","Video demonstration due; soft pressure device specs due"],["May 20, 2027","All documentation due, 11:59 PM Hawaii time"],
   ["Jun 22 or 23, 2027","World Championship check-in and first safety inspection"]],
  [c(107,"5.2 Key Deadlines",find="December 1, 2026"), c(108,"5.2 Key Deadlines",find="May 20, 2027"), c(65,"2.3 Onsite Safety Inspection",find="Tuesday, June 22nd")],
  "Regional competitions set their own dates.")
t("tbl-float-depths","Float profile depths and tolerances",["float-sensors","scoring"],"float",
  ["Item","Value"],
  [["Hold depth (top of float)","2.0 m, within 33 cm, for 30 s"],["Hold proof","7 sequential packets 5 s apart between 1.67 and 2.33 m"],
   ["Deepest point","4.0 m (top of float)"],["Reading depths on ascent","4.0, 3.5, 3.0, 2.5, 2.0, 1.5, 1.0, 0.5, 0.0 m, each within 20 cm"],
   ["Temperature accuracy","within 2.0 C of true"],["Packets per profile","at least 10"],["Float size","under 60 cm tall, under 18 cm wide"]],
  [c(49,"TASK 3: The Vertical Game: MATE Floats! 2027",find="2.33 meters"), c(50,"TASK 3: The Vertical Game: MATE Floats! 2027",find="within 2.0"), c(53,"TASK 3: The Vertical Game: MATE Floats! 2027",find="less than 18 cm")],
  "Pool depth at the World Championship is 5.18 m. Regional pools may change the depths.")
t("tbl-stations","Key limits at a glance (ROV and float)",["frame","wiring-sid","safety"],"rov",
  ["Item","ROV","Float"],
  [["Supply","12 V nominal, up to 14.8 V from MATE","onboard batteries only, 12 V max"],["Current limit","25 A at 12 V","5 A"],
   ["Fuse","ATO or MINI blade, within 30 cm of the Anderson plug","one fuse, 5 A max, within 5 cm of battery +"],
   ["Max size","90 cm any one side","60 cm tall, 18 cm wide"],["Max weight","22 kg","not weighed"],
   ["Housing rating","6 m","pressure relief required"],["Shutdown on power loss","under 5 s","not stated"]],
  [c(70,"3.3 Electrical","ELEC-002R",find="14.8 volts"), c(75,"3.3.3 Current","ELEC-008R",find="25 amps at 12 volts"), c(71,"3.3.1 Non-ROV Device Power Specifications","ELEC-NRD-001",find="12 VDC maximum")],
  "A comparison table. The float has no weight limit in the manual.", )
write("tables.json", T)
