// Builds src/data/data.json from the reviewed content in data/content. Run by `npm run data`.
// - strips the checker-only `find` phrases from citations
// - adds the printed-page to PDF-page offset per document (read from the extraction, numbers only)
// - never copies any extracted manual text
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const rd = (p) => JSON.parse(fs.readFileSync(path.join(root, p), "utf8"));
const sources = rd("sources.json").docs;
const pdfs = rd("config/pdfs.json");
const names = ["qa", "rules", "changes", "tasks", "tables", "glossary", "projects", "decks", "breakdown", "autonomy"];
const strip = (o) => {
  if (Array.isArray(o)) return o.map(strip);
  if (o && typeof o === "object") {
    const out = {};
    for (const [k, v] of Object.entries(o)) if (k !== "find") out[k] = strip(v);
    return out;
  }
  return o;
};
const data = {};
for (const n of names) data[n] = strip(rd(`data/content/${n}.json`));
// teacher-only review notes about the pair-projects doc never ship to students
data.projects = data.projects.map(({ verified, ...rest }) => rest);

// printed -> pdf offsets (constant per document, asserted)
const offsets = {};
for (const d of sources) {
  const f = path.join(root, "data/extracted", `${d.id}.pages.json`);
  if (!fs.existsSync(f)) continue;
  const diffs = new Set(rd(`data/extracted/${d.id}.pages.json`).filter((p) => p.printed_page).map((p) => p.pdf_page - p.printed_page));
  if (diffs.size !== 1) throw new Error(`${d.id}: printed/pdf page offset is not constant: ${[...diffs]}`);
  offsets[d.id] = [...diffs][0];
}
// the plan reads the scored items in tasks.json by id
data.plan = rd("data/content/plans/plan-b.json");
data.docs = Object.fromEntries(sources.map((d) => [d.id, { title: d.title, short: d.short, year: d.year, kind: d.kind, url: pdfs[d.id] && pdfs[d.id] !== "TODO" ? pdfs[d.id] : null, offset: offsets[d.id] ?? 0 }]));

// section titles (headings we cite), one entry per doc + section, earliest cited page
const secs = new Map();
const walk = (o) => {
  if (Array.isArray(o)) return o.forEach(walk);
  if (o && typeof o === "object") {
    if (Array.isArray(o.cite)) for (const c of o.cite) {
      const key = `${c.doc}|${c.section}`;
      if (!secs.has(key) || c.printed_page < secs.get(key).printed_page) secs.set(key, { doc: c.doc, section: c.section, printed_page: c.printed_page });
    }
    Object.values(o).forEach(walk);
  }
};
for (const n of names) walk(data[n]);
data.sections = [...secs.values()].sort((a, b) => a.doc.localeCompare(b.doc) || a.printed_page - b.printed_page);
data.built = new Date().toISOString().slice(0, 10);
fs.writeFileSync(path.join(root, "src/data/data.json"), JSON.stringify(data));
console.log("data.json:", names.map((n) => `${n} ${data[n].length}`).join(", "), `, sections ${data.sections.length}`);
