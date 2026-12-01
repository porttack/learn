// Model for Plan B. The scored items live once (tasks.json); the plan only says which design is primary and which support each item.
import data from "./data/data.json";

export const PLAN = { short: "Plan B", title: "Plan B: Teacher's plan (13 designs)", sub: "The ROV and the float each split into physical, electrical and software designs, with tactics, company and marketing, and connections." };
export const ITEMS = data.tasks.filter((t) => t.kind === "item" && t.counts !== false);
export const pts = (it) => it.points * (it.per_profile ? 2 : 1);
export const totalPoints = ITEMS.reduce((a, i) => a + pts(i), 0);
export const groupOf = (it) => (it.task === "extra" ? "Scored outside the three tasks" : `Task ${it.task}`);

const all = data.plan;
const designs = all.filter((e) => e.kind === "design");
const assign = Object.fromEntries(all.filter((e) => e.kind === "assignment").map((e) => [e.item, e]));
const code = Object.fromEntries(designs.map((d) => [d.id, d.code]));
const name = Object.fromEntries(designs.map((d) => [d.id, d.name]));
const stats = designs.map((d) => {
  const prim = ITEMS.filter((i) => assign[i.id]?.primary === d.id);
  const inv = ITEMS.filter((i) => assign[i.id] && (assign[i.id].primary === d.id || assign[i.id].supporting.includes(d.id)));
  return { id: d.id, primary: prim.reduce((a, i) => a + pts(i), 0), involved: inv.reduce((a, i) => a + pts(i), 0), steps: prim.length };
});
const mapped = ITEMS.filter((i) => assign[i.id]);
const none = ITEMS.filter((i) => !assign[i.id]);
export const M = {
  designs, assign, code, name, stats, none,
  unassigned: all.filter((e) => e.kind === "unassigned"),
  evidence: (id) => all.filter((e) => e.kind === "evidence" && e.design === id),
  gaps: all.filter((e) => e.kind === "gap"),
  mappedPoints: mapped.reduce((a, i) => a + pts(i), 0),
  nonePoints: none.reduce((a, i) => a + pts(i), 0),
};
