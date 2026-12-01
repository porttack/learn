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
const noPage = lib.items.filter((i) => i.type !== "project" && i.type !== "section" && i.type !== "design" && !(i.cite || []).length);
ok(noPage.length === 0, `every item has a citation (${noPage.length} without)`);
ok(!JSON.stringify(lib.items).includes('"find"'), "no checker-only find phrases shipped");
// the 12-design option page: designs, steps and props are all present and findable
ok(lib.search("catch tool").some((i) => i.id === "design-5"), '"catch tool" finds design 5');
ok(lib.search("rotary tool breaker").some((i) => i.id === "design-4"), '"rotary tool breaker" finds design 4');
// breakdown data: needs lists have no loops, steps add up to the manual's totals (Task 1 is 120 against a stated 125)
const bd = JSON.parse((await import("node:fs")).readFileSync(new URL("../src/data/data.json", import.meta.url), "utf8")).breakdown;
const D = Object.fromEntries(bd.filter((e) => e.kind === "design").map((e) => [e.number, e]));
let loop = false; const st = {}; const visit = (n) => { if (st[n] === 1) loop = true; if (st[n]) return; st[n] = 1; D[n].depends_on.forEach(visit); st[n] = 2; }; Object.keys(D).forEach(visit);
ok(Object.keys(D).length === 12 && !loop, "12 designs, and the 'needs' lists have no loops");
const tot = (pre) => bd.filter((e) => e.kind === "row" && String(e.task).startsWith(pre)).reduce((a, r) => a + r.points * (r.per_profile ? 2 : 1), 0);
ok(tot("1.") === 120 && tot("2.") === 155 && tot("3") === 70 && tot("Size") === 60, `step points: Task 1 ${tot("1.")}, Task 2 ${tot("2.")}, Task 3 ${tot("3")}, size and weight ${tot("Size")}`);
ok(bd.filter((e) => e.kind === "row" || e.kind === "prop").every((e) => e.designs.every((n) => D[n])), "every step and prop names real designs");
// slide decks: three decks, every slide and detail slide cites a page, no checker-only fields
const decks = (await server.ssrLoadModule("/src/slides.jsx")) && JSON.parse((await import("node:fs")).readFileSync(new URL("../src/data/data.json", import.meta.url), "utf8")).decks;
ok(decks.length === 3, "3 slide decks: " + decks.map((d) => d.id).join(", "));
const slides = decks.flatMap((d) => d.slides.flatMap((x) => [x, ...(x.down || [])]));
ok(slides.every((x) => x.cite && x.cite.length), `every one of ${slides.length} slides and detail slides cites a page`);
ok(!JSON.stringify(decks).includes('"find"'), "no checker-only find phrases in the decks");
await server.close();
console.log(fail ? `\n${fail} FAILED` : "\nall passed");
process.exit(fail ? 1 : 0);
