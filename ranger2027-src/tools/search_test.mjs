// Dev test: loads src/lib.js through Vite (no browser) and checks that real student queries find the right items.
// Run: node tools/search_test.mjs
import { createServer } from "vite";
const server = await createServer({ appType: "custom", server: { middlewareMode: true }, logLevel: "error" });
const lib = await server.ssrLoadModule("/src/lib.js");
let fail = 0;
const ok = (cond, msg) => { if (!cond) { fail++; console.log("FAIL", msg); } else console.log("ok  ", msg); };
const top = (q, n = 5, o) => lib.search(q, o).slice(0, n).map((i) => i.id);

// rule IDs jump straight to the rule
for (const [q, id] of [["ELEC-009R", "ELEC-009R"], ["elec 009r", "ELEC-009R"], ["elec-009", "ELEC-009R"], ["ELEC-NRD-5", "ELEC-NRD-005"], ["elec nrd 006", "ELEC-NRD-006"], ["mech 2", "MECH-002"], ["doc-1", "DOC-001"], ["ccc 4", "CCC-004R"], ["fluid 13", "FLUID-013"], ["elec is 4", "ELEC-IS-004"], ["oper-007", "OPER-007"]])
  ok(lib.ruleIdFromQuery(q) === id, `rule id "${q}" -> ${id} (got ${lib.ruleIdFromQuery(q)})`);
ok(lib.ruleIdFromQuery("fuse") === null && lib.ruleIdFromQuery("mech 99") === null, "non-ids and unknown ids do not jump");
ok(top("ELEC-009R", 3).includes("ELEC-009R"), 'search "ELEC-009R" lists the rule in the top 3: ' + top("ELEC-009R", 3));

// plain-language questions find the right rule or Q&A
const want = [
  ["fuse anderson", (i) => i.type === "qa" && /How close does the fuse/.test(i.title)],
  ["tether length", (i) => i.id === "MECH-003R"],
  ["float battery", (i) => i.id === "ELEC-NRD-003"],
  ["turbidity", (i) => /turbidity/i.test(i.title)],
  ["size score", (i) => i.id === "tbl-size"],
  ["jsea", (i) => i.id === "gl-jsea"],
  ["hdmi splitter", (i) => i.id === "ELEC-016R"],
  ["weight limit", (i) => i.id === "MECH-002"],
  ["thruster guard", (i) => i.id === "MECH-006"],
  ["pressure relief float", (i) => i.id === "ELEC-NRD-006"],
  ["how many cameras screens", (i) => i.id === "CCC-005R"],
  ["lasers", (i) => i.id === "chg-lasers" || /laser/i.test(i.title)],
  ["fla fuse size", (i) => i.id === "tbl-fuse-rov"],
  ["when are documents due", (i) => i.id === "DOC-011" || /due/i.test(i.title)],
  ["hurricane", (i) => /hurricane/i.test(i.title + i.text)],
  ["docking camera", (i) => /dock/i.test(i.title)],
  ["tehter", (i) => i.id === "MECH-003R" || /tether/i.test(i.title)], // typo
];
for (const [q, f] of want) { const r = lib.search(q).slice(0, 6); ok(r.some(f), `"${q}" finds the target in the top 6: ${r.slice(0, 3).map((i) => i.id).join(", ")}`); }

// filters
ok(lib.search("fuse", { type: "rule" }).every((i) => i.type === "rule"), "type filter");
ok(lib.search("battery", { vehicle: "float" }).every((i) => i.vehicle === "float"), "vehicle filter");
ok(lib.search("fuse", { topic: "float-em" }).every((i) => i.tags.includes("float-em")), "topic filter");
ok(lib.search("zzzzqqq").length === 0, "gibberish finds nothing");
// page links: printed page + offset = the PDF page index
ok(lib.docs.m2027.offset === 1 && lib.docs.m2026.offset === 1, "2027 and 2026 manuals: PDF page = printed page + 1 (cover page)");
ok(lib.docs.f2027.offset === 0 && lib.docs.b2027.offset === 0, "Floats preview and briefing: printed page = PDF page");
ok(lib.citeFull(lib.byId["ELEC-009R"].cite[0]) === "2027 RANGER Competition Manual, p. 76, §3.3.3 Current, ELEC-009R", "citation text format");
// data sanity
ok(lib.items.filter((i) => i.type === "rule").length === 92, "92 rules");
ok(lib.items.filter((i) => i.type === "qa").length >= 300, "300+ Q&As");
const noPage = lib.items.filter((i) => i.type !== "project" && i.type !== "section" && i.type !== "design" && i.type !== "autonomy" && !(i.cite || []).length);
ok(noPage.length === 0, `every item has a citation (${noPage.length} without)`);
ok(!JSON.stringify(lib.items).includes('"find"'), "no checker-only find phrases shipped");
// Plan B: designs are findable, the plan reads the shared scored items, and the numbers reconcile with the manual
ok(lib.search("specialty tools").some((i) => i.id === "b:B12"), '"specialty tools" finds Plan B design B12');
ok(lib.search("company and marketing").some((i) => i.id === "b:B10"), '"company and marketing" finds Plan B design B10');
ok(lib.search("float electrical battery fuse").some((i) => i.id === "b:B6"), '"float electrical battery fuse" finds B6');
const dd = JSON.parse((await import("node:fs")).readFileSync(new URL("../src/data/data.json", import.meta.url), "utf8"));
const itemsT = dd.tasks.filter((t) => t.kind === "item" && t.counts !== false);
const P = (it) => it.points * (it.per_profile ? 2 : 1);
const total = itemsT.reduce((a, i) => a + P(i), 0);
const byTask = (pre) => itemsT.filter((e) => String(e.task).startsWith(pre)).reduce((a, i) => a + P(i), 0);
ok(byTask("1.") === 120 && byTask("2.") === 155 && byTask("3") === 70 && byTask("extra") === 455, `itemized points: Task 1 ${byTask("1.")}, Task 2 ${byTask("2.")}, Task 3 ${byTask("3")}, outside the tasks ${byTask("extra")}`);
ok(total === 800 && 805 - total === 5, `itemized total ${total}; the manual states 805, so the whole gap (5) is Task 1's 120 against its stated 125`);
const it = dd.plan, D = it.filter((e) => e.kind === "design"), As = it.filter((e) => e.kind === "assignment"), ids = new Set(D.map((e) => e.id));
ok(D.length === 13 && D.every((d) => d.id === d.code), "13 designs, B1 to B13");
ok(As.every((e) => itemsT.some((t) => t.id === e.item) && ids.has(e.primary) && e.supporting.every((x) => ids.has(x)) && !e.supporting.includes(e.primary)), "every assignment names a real scored item and real designs");
ok(new Set(As.map((e) => e.item)).size === As.length, "no item assigned twice");
const mp = As.reduce((a, e) => a + P(itemsT.find((t) => t.id === e.item)), 0);
ok(mp === 730, `${mp} of ${total} points have a primary design (730 expected)`);
const left = itemsT.filter((t) => !As.some((e) => e.item === t.id)).map((t) => t.id).sort().join(",");
ok(left === "x-csr,x-workmanship", `the only scored items with no design are corporate responsibility and workmanship (${left})`);
const ev = it.filter((e) => e.kind === "evidence");
ok(D.every((d) => ev.filter((e) => e.design === d.id).length >= 3), "every design has at least 3 lines of manual evidence");
ok(ev.every((e) => e.cite && e.cite.length), `all ${ev.length} evidence lines cite a page`);
ok(it.filter((e) => e.kind === "gap").length === 7 && it.filter((e) => e.kind === "gap").every((g) => g.cite.length), "7 'what this plan leaves out' items, each cited");
ok(it.filter((e) => e.kind === "unassigned").map((e) => e.name).join("|") === "Room organization and inventory|Practice props", "the two items you named as unassigned");
ok(!JSON.stringify(dd).includes("Plan A") && !JSON.stringify(dd).includes("Option A"), "no Plan A or Option A text left in the shipped data");
// autonomy section: the claims on the page are true of the task list
ok(lib.search("autonomous docking").some((i) => i.id === "aut-docking"), '"autonomous docking" finds the docking page');
ok(lib.search("surface after losing communications").some((i) => i.id === "aut-surfacing"), '"surface after losing communications" finds the surfacing page');
ok(lib.search("species video program").some((i) => i.id === "aut-species"), '"species video program" finds the species page');
const au = dd.autonomy, opp = au.filter((e) => e.kind === "opportunity");
const taskSteps = dd.tasks.filter((t) => t.kind === "item" && t.task !== "extra" && t.counts !== false);
const twenty = taskSteps.filter((t) => t.points === 20).map((t) => t.id).sort().join(",");
ok(Math.max(...taskSteps.map((t) => t.points)) === 20 && twenty === "t1-2-identify,t2-4-dock,t2-6-surface", `within the three tasks the biggest single steps are the three autonomous ones, tied at 20 (${twenty})`);
const prem = opp.filter((o) => o.premium != null);
ok(prem.length === 3 && prem.reduce((a, o) => a + o.premium, 0) === 30, "autonomy premium is 10 + 10 + 10 = 30 points");
ok(opp.length === 4 && au.filter((e) => e.kind === "candidate").every((c) => c.judgment === true), "4 opportunities, and every 'what looks suited' candidate is marked judgment");
const nested = JSON.stringify(au).match(/"cite":\[\{/g) || [];
ok(nested.length >= 40, `autonomy section has ${nested.length} cited statements`);
ok(!JSON.stringify(au).includes('"find"'), "no checker-only find phrases in the autonomy section");
// slide decks: three decks, every slide and detail slide cites a page, no checker-only fields
const decks = (await server.ssrLoadModule("/src/slides.jsx")) && JSON.parse((await import("node:fs")).readFileSync(new URL("../src/data/data.json", import.meta.url), "utf8")).decks;
ok(decks.length === 4, "4 slide decks: " + decks.map((d) => d.id).join(", "));
const slides = decks.flatMap((d) => d.slides.flatMap((x) => [x, ...(x.down || [])]));
ok(slides.every((x) => x.cite && x.cite.length), `every one of ${slides.length} slides and detail slides cites a page`);
ok(!JSON.stringify(decks).includes('"find"'), "no checker-only find phrases in the decks");
await server.close();
console.log(fail ? `\n${fail} FAILED` : "\nall passed");
process.exit(fail ? 1 : 0);
