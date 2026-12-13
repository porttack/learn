import MiniSearch from "minisearch";
import data from "./data/data.json";

export const docs = data.docs;
export const builtOn = data.built;

// ---------- topics (the student project tags) ----------
export const TOPICS = {
  frame: { label: "Frame and buoyancy", group: "ROV", blurb: "Size, weight, thrusters, guards, housings, tools and props." },
  "wiring-sid": { label: "Power and SID", group: "ROV", blurb: "Power supply, fuse, FLA, Anderson plug, control box and the wiring diagram." },
  "connectors-tether": { label: "Connectors and tether", group: "ROV", blurb: "Connectors, penetrators, sealing, strain relief and the tether." },
  imaging: { label: "Imaging", group: "ROV", blurb: "Cameras, screens, video path, the docking camera and image tasks." },
  "rov-sensors": { label: "ROV sensors", group: "ROV", blurb: "Turbidity, the pressure and tilt sensor, independent sensors, depth and heading." },
  "float-em": { label: "Float: hull, engine and electrical", group: "Float", blurb: "Size, buoyancy engine, batteries, fusing and pressure relief." },
  "float-sensors": { label: "Float: sensors and data", group: "Float", blurb: "Depth, temperature, light, data packets, radio and graphs." },
  safety: { label: "Safety and inspection", group: "Team", blurb: "Inspections, JSEA, safe design and what fails." },
  documentation: { label: "Documentation", group: "Team", blurb: "SIDs, safety review, technical document, presentation, marketing and deadlines." },
  scoring: { label: "Scoring and the run", group: "Team", blurb: "Points, time, the demo team and the rules of conduct." },
  "room-inventory": { label: "Room and inventory", group: "Team", blurb: "Spec sheet folder, spares and what to bring to the station." },
};
export const GROUPS = ["ROV", "Float", "Team"];
export const topicsIn = (g) => Object.entries(TOPICS).filter(([, v]) => v.group === g);

export const TYPES = {
  qa: "Q&A", rule: "Rule", task: "Task", glossary: "Glossary", change: "Change", table: "Table", project: "Project", section: "Section", design: "Design option", autonomy: "Autonomy",
};

// ---------- citations ----------
export const isNum = (s) => /^\d/.test(s || "");
export function citeFull(c) {
  const d = docs[c.doc];
  return `${d.title}, p. ${c.printed_page}, ${isNum(c.section) ? "§" : ""}${c.section}${c.rule ? ", " + c.rule : ""}`;
}
export function citeShort(c) {
  const d = docs[c.doc];
  const sec = isNum(c.section) ? " §" + c.section.split(" ")[0] : "";
  return `${d.short} p. ${c.printed_page}${sec}${c.rule ? " " + c.rule : ""}`;
}
export function citeHref(c) {
  const d = docs[c.doc];
  return d.url ? `${d.url}#page=${c.printed_page + d.offset}` : null;
}
export const GITHUB_ISSUES = "https://github.com/porttack/learn/issues/new";
export function reportHref(item) {
  const title = `RANGER navigator: ${item.type} ${item.id}`;
  const body = `Item: ${item.id} (${item.type})\nPage: ${typeof location !== "undefined" ? location.href : ""}\n\nWhat is wrong or unclear?\n\n`;
  return `${GITHUB_ISSUES}?title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}&labels=ranger2027`;
}

// ---------- unified items ----------
const flat = (rows) => rows.map((r) => r.join(" ")).join(" ");
export const items = [];
const add = (it) => items.push({ vehicle: "team", tags: [], cite: [], extra: "", ...it });
for (const e of data.qa) add({ type: "qa", id: e.id, title: e.q, text: e.a, tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e });
for (const e of data.rules) add({ type: "rule", id: e.id, title: `${e.id}: ${e.title}`, text: e.summary, tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e });
for (const e of data.tasks) add(e.kind === "task"
  ? { type: "task", id: e.id, title: e.name, text: e.theme, extra: e.note || "", tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e }
  : { type: "task", id: e.id, title: `${e.task === "extra" ? "Scored outside the tasks" : "Task " + e.task}: ${e.name}`, text: e.success, extra: `${e.points} points ${e.points_detail || ""} ${e.props || ""}`, tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e });
for (const e of data.glossary) add({ type: "glossary", id: e.id, title: e.term, text: e.definition, extra: (e.also || []).join(" "), tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e });
for (const e of data.changes) add({ type: "change", id: e.id, title: e.rule ? `${e.rule}: ${e.title}` : e.title, text: e.summary, extra: `${e.status} ${e.old || ""} ${e.new || ""} 2026 2027`, tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e });
for (const e of data.tables) add({ type: "table", id: e.id, title: e.title, text: e.note || "", extra: flat(e.rows), tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e });
for (const e of data.projects) add(e.kind === "project"
  ? { type: "project", id: e.id, title: `Project ${e.number}: ${e.title}`, text: e.goal, extra: `${e.owns} ${e.design_questions.join(" ")} ${e.turn_in.join(" ")} ${e.bom_traps.join(" ")}`, tags: e.tags, vehicle: e.vehicle, cite: e.cite, raw: e }
  : { type: "project", id: e.id, title: e.title, text: "How pair projects work: turn-ins, gates, the BOM standard.", extra: e.turn_ins.join(" "), tags: e.tags, vehicle: e.vehicle, cite: [], raw: e });
for (const e of data.plan.filter((x) => x.kind === "design")) add({ type: "design", id: `b:${e.id}`, title: `Plan B, ${e.code}: ${e.name}`, text: [e.summary, e.scope].filter(Boolean).join(" "), extra: "plan teacher's plan thirteen designs who does what", tags: e.tags, vehicle: e.vehicle, cite: [], raw: e });
for (const e of data.autonomy.filter((x) => x.kind === "opportunity")) add({ type: "autonomy", id: e.id, title: `Autonomy: ${e.title}`, text: e.blurb, extra: `autonomous autonomy ${e.task} ${e.how.map((h) => h.text).join(" ")} ${e.rules.map((h) => h.text).join(" ")}`, tags: e.tags, vehicle: e.vehicle, cite: [], raw: e });
for (const e of data.autonomy.filter((x) => x.kind === "candidate")) add({ type: "autonomy", id: e.id, title: `Autonomy (judgment): ${e.title}`, text: e.caveat, extra: `autonomous autonomy candidate ${e.task} ${e.why.map((h) => h.text).join(" ")}`, tags: e.tags, vehicle: e.vehicle, cite: [], raw: e });
for (const s of data.sections) add({ type: "section", id: `sec:${s.doc}:${s.section}`, title: s.section, text: `${docs[s.doc].title}, p. ${s.printed_page}`, vehicle: "team", cite: [{ doc: s.doc, printed_page: s.printed_page, section: s.section }], raw: s });

export const byId = Object.fromEntries(items.map((i) => [i.id, i]));
export const rulesList = items.filter((i) => i.type === "rule");
export const changeByRule = Object.fromEntries(data.changes.filter((c) => c.rule).map((c) => [c.rule, c]));
export const pathFor = (it) => (it.type === "autonomy" ? (it.raw.kind === "opportunity" ? `/autonomy/${it.raw.slug}` : "/autonomy") : it.type === "design" ? "/plans/b" : it.type === "rule" ? `/rules/${it.id}` : it.type === "project" && it.raw.kind === "project" ? `/projects/${it.raw.number}` : it.type === "project" ? "/projects" : `/item/${it.id}`);

// related: items whose citations mention the same rule
export function relatedTo(it) {
  const ids = new Set((it.cite || []).map((c) => c.rule).filter(Boolean));
  if (it.type === "rule") ids.add(it.id);
  if (!ids.size) return [];
  return items.filter((o) => o.id !== it.id && o.type !== "section" && (o.cite || []).some((c) => ids.has(c.rule)) ).slice(0, 12);
}

// ---------- search ----------
const ID_RE = /[a-z]+(?:-[a-z]+)*-\d{3}[a-z]?/gi;
function tokenize(text) {
  const words = text.split(/[^A-Za-z0-9]+/).filter(Boolean); // elec, nrd, 005 ...
  const ids = (text.match(ID_RE) || []).map((x) => x.toLowerCase()); // ... and the whole id: elec-nrd-005
  return [...words, ...ids];
}
const STOP = new Set("the a an of to in is are do does we our how many much what when where which can could should i it for on and or be my you your us with if there this that".split(" "));
// lower case, drop filler words, and treat simple plurals as the same word (screens = screen)
const processTerm = (t) => {
  const w = t.toLowerCase();
  if (STOP.has(w)) return false;
  return w.length > 3 && w.endsWith("s") && !w.endsWith("ss") ? w.slice(0, -1) : w;
};
const mini = new MiniSearch({
  fields: ["title", "text", "extra", "tagLabels"],
  storeFields: ["id"],
  tokenize,
  processTerm,
  searchOptions: { prefix: true, fuzzy: (t) => (t.length >= 6 ? 2 : t.length >= 4 ? 1 : false), boost: { title: 3, tagLabels: 1.5 }, combineWith: "AND" },
});
mini.addAll(items.map((i) => ({ id: i.id, title: i.title, text: i.text, extra: i.extra, tagLabels: (i.tags || []).map((t) => TOPICS[t]?.label || t).join(" ") })));

export function search(query, { type = "all", vehicle = "all", topic = "all" } = {}) {
  const q = query.trim();
  if (!q) return [];
  // items matching every word come first; if there are few, add items matching any word after them
  let hits = mini.search(q);
  if (hits.length < 8) {
    const seen = new Set(hits.map((h) => h.id));
    hits = [...hits, ...mini.search(q, { combineWith: "OR" }).filter((h) => !seen.has(h.id))];
  }
  let out = hits.map((h) => byId[h.id]).filter(Boolean);
  if (type !== "all") out = out.filter((i) => i.type === type);
  if (vehicle !== "all") out = out.filter((i) => i.vehicle === vehicle);
  if (topic !== "all") out = out.filter((i) => (i.tags || []).includes(topic));
  return out;
}

// "elec 009r", "ELEC-NRD-5", "mech-002" -> a rule that exists, else null
export function ruleIdFromQuery(query) {
  const m = query.trim().toUpperCase().match(/^(MECH|ELEC|DOC|CCC|OPER|FLUID)[\s-]*(NRD|IS)?[\s-]*0*(\d{1,3})\s*([A-Z])?$/);
  if (!m) return null;
  const num = m[3].padStart(3, "0");
  const cands = [`${m[1]}${m[2] ? "-" + m[2] : ""}-${num}${m[4] || ""}`, `${m[1]}${m[2] ? "-" + m[2] : ""}-${num}R`, `${m[1]}${m[2] ? "-" + m[2] : ""}-${num}`];
  return cands.find((c) => byId[c]?.type === "rule") || null;
}

export function snippet(text, n = 190) {
  if (!text) return "";
  return text.length > n ? text.slice(0, n).replace(/\s+\S*$/, "") + "…" : text;
}
