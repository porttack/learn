import { useMemo } from "react";
import { Link, useSearchParams } from "react-router-dom";
import data from "./data/data.json";
import { Cites, PageTitle } from "./components.jsx";
import { Reference } from "./breakdown.jsx";

const B = data.breakdown;
const designs = B.filter((e) => e.kind === "design");
const rows = B.filter((e) => e.kind === "row");
const delivs = B.filter((e) => e.kind === "deliverable");
const event = B.find((e) => e.kind === "event");
const roles = B.find((e) => e.kind === "roles");
const maxPts = (r) => r.points * (r.per_profile ? 2 : 1);
const pointsOf = (n) => rows.filter((r) => r.designs[0] === n).reduce((a, r) => a + maxPts(r), 0);
const DATES = [
  ["2027-05-15", "May 15, 2027: video due"],
  ["2027-05-20", "May 20, 2027: documents due"],
  ["2027-06-22", "June 22, 2027: first safety inspection"],
  ["custom", "A different date (your regional?)"],
];
const fmt = (iso) => new Date(iso + "T12:00:00").toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" });
const num = (v) => { const x = parseFloat(v); return Number.isFinite(x) && x >= 0 ? x : 0; };

// the work list: designs, then deliverables
const WORK = [
  ...designs.map((d) => ({ id: d.id, group: "Designs", name: `${d.number}. ${d.name}`, sub: d.covers, points: pointsOf(d.number) })),
  ...delivs.map((d) => ({ id: d.id, group: "Documents and other deliverables", name: d.name, sub: d.note, due: d.due, optional: d.optional, cite: d.cite })),
];

function parseA(s) {
  const m = {};
  for (const part of (s || "").split(",")) { const [id, who, hrs] = part.split("|"); if (id) m[id] = { who: who || "", hrs: hrs || "" }; }
  return m;
}
const stringifyA = (m) => Object.entries(m).filter(([, v]) => v.who || v.hrs).map(([id, v]) => `${id}|${v.who}|${v.hrs}`).join(",");

export function PlanPage() {
  const [sp, setSp] = useSearchParams();
  const n = Math.max(0, Math.min(40, parseInt(sp.get("n") || "", 10) || 0));
  const h = sp.get("h") || "";
  const dKey = sp.get("d") || "2027-05-20";
  const custom = sp.get("cd") || "";
  const wOverride = sp.get("w") || "";
  const A = useMemo(() => parseA(sp.get("a")), [sp]);
  const set = (k, v) => { const q = new URLSearchParams(sp); if (v === "" || v == null) q.delete(k); else q.set(k, v); setSp(q, { replace: true }); };
  const setItem = (id, field, value) => { const next = { ...A, [id]: { ...(A[id] || { who: "", hrs: "" }), [field]: value } }; set("a", stringifyA(next)); };

  const deadline = dKey === "custom" ? custom : dKey;
  const today = new Date(); today.setHours(12, 0, 0, 0);
  const daysLeft = deadline ? Math.round((new Date(deadline + "T12:00:00") - today) / 86400000) : null;
  const autoWeeks = daysLeft == null ? 0 : Math.max(0, Math.round((daysLeft / 7) * 10) / 10);
  const weeks = wOverride !== "" ? num(wOverride) : autoWeeks;
  const perWeek = num(h);
  const capacity = n * perWeek * weeks;

  const items = WORK.map((w) => {
    const a = A[w.id] || { who: "", hrs: "" };
    const who = parseInt(a.who, 10);
    return { ...w, who: who >= 1 && who <= n ? who : 0, hrs: num(a.hrs), hrsRaw: a.hrs };
  });
  const required = items.filter((i) => !i.optional);
  const claimed = items.filter((i) => i.who);
  const unclaimed = items.filter((i) => !i.who);
  const unclaimedReq = required.filter((i) => !i.who);
  const demand = items.reduce((a, i) => a + i.hrs, 0);
  const demandClaimedByWho = Array.from({ length: n }, (_, k) => ({ p: k + 1, hrs: items.filter((i) => i.who === k + 1).reduce((a, i) => a + i.hrs, 0), count: items.filter((i) => i.who === k + 1).length }));
  const maxHrs = Math.max(1, ...demandClaimedByWho.map((x) => x.hrs));
  const pointsNamed = items.filter((i) => i.who && i.points).reduce((a, i) => a + i.points, 0);
  const pointsAll = items.reduce((a, i) => a + (i.points || 0), 0);
  const have = n > 0;
  const estimated = items.filter((i) => i.hrs > 0).length;

  return (
    <>
      <PageTitle title="Plan the work" sub="Everything the 2027 manual asks a company to build and hand in, in one list. Put in your team, give each item a person and your own hours, and see what the numbers say." />
      <p className="small">Nothing is saved. The address in your browser holds your numbers, so you can bookmark it or share it. The manual gives no hours for anything, so the hours are your estimates. Honest estimates make this useful.</p>

      <section className="plan-inputs" aria-label="Your team">
        <label>People on the team <input type="number" min="0" max="40" inputMode="numeric" value={n || ""} placeholder="?" onChange={(e) => set("n", e.target.value)} /></label>
        <label>Hours each person can give per week <input type="number" min="0" step="0.5" inputMode="decimal" value={h} placeholder="?" onChange={(e) => set("h", e.target.value)} /></label>
        <label>Finish by <select value={dKey} onChange={(e) => set("d", e.target.value)}>{DATES.map(([k, l]) => <option key={k} value={k}>{l}</option>)}</select></label>
        {dKey === "custom" && <label>Date <input type="date" value={custom} onChange={(e) => set("cd", e.target.value)} /></label>}
        <label>Weeks you really have <input type="number" min="0" step="0.5" inputMode="decimal" value={wOverride !== "" ? wOverride : autoWeeks || ""} onChange={(e) => set("w", e.target.value)} /></label>
      </section>
      <p className="small">{daysLeft == null ? "Pick a date." : daysLeft >= 0 ? `${daysLeft} days from today to ${fmt(deadline)}.` : `${fmt(deadline)} has passed.`} Weeks defaults to the calendar. Lower it for breaks, tests, and days the room is not open.</p>

      <section className="plan-summary" aria-live="polite" aria-label="What the numbers say">
        <h2>What the numbers say</h2>
        {!have || !perWeek ? <p>Enter how many people and how many hours a week to begin.</p> : (
          <div className="stat-grid">
            <div className="stat"><span className="v">{Math.round(capacity)}</span><span className="l">hours the team has before {fmt(deadline)} ({n} people x {perWeek} h x {weeks} weeks)</span></div>
            <div className="stat"><span className="v">{Math.round(demand)}</span><span className="l">hours you estimated, across {estimated} of {items.length} items</span></div>
            <div className="stat"><span className="v">{capacity ? Math.round((demand / capacity) * 100) : 0}%</span><span className="l">of the team's hours are used by those estimates</span></div>
            <div className="stat"><span className="v">{claimed.length} of {items.length}</span><span className="l">items have a person ({unclaimedReq.length} required items have none)</span></div>
            <div className="stat"><span className="v">{pointsNamed} of {pointsAll}</span><span className="l">design points sit with a named person (points are the designs' own steps)</span></div>
            <div className="stat"><span className="v">{n} and {event.min_rov + event.float}</span><span className="l">people you have, and the least the manual puts on the deck at the World Championship ({event.min_rov} at the ROV station, {event.float} at the float)</span></div>
          </div>
        )}
        {have && perWeek > 0 && (
          <>
            <h3>Per person</h3>
            <ul className="bars">{demandClaimedByWho.map((x) => (
              <li key={x.p}><span className="bl">Person {x.p}</span><span className="bar"><i style={{ width: `${(x.hrs / maxHrs) * 100}%` }} /></span><span className="bv">{Math.round(x.hrs)} h</span><span className="bn small">{x.count} item{x.count === 1 ? "" : "s"}</span></li>
            ))}</ul>
            <p className="small">Each person has {Math.round(perWeek * weeks)} hours before {fmt(deadline)}.</p>
          </>
        )}
        {have && unclaimed.length > 0 && <details><summary>{unclaimed.length} items with no person yet</summary><ul>{unclaimed.map((i) => <li key={i.id}>{i.name}{i.optional ? " (optional)" : ""}</li>)}</ul></details>}
      </section>

      {["Designs", "Documents and other deliverables"].map((g) => (
        <section key={g}>
          <h2>{g}</h2>
          {g === "Designs" && <p className="small">One way to group the tool and system work, from the tasks and rules. Group it your own way if you like. Points are what the design's steps can earn, counted once under the first design listed.</p>}
          {g !== "Designs" && <p className="small">Dates come from the manual. Optional items are marked, but check what your regional requires.</p>}
          <div className="table-wrap"><table className="plan-table">
            <thead><tr><th>Item</th>{g === "Designs" ? <th>Points</th> : <th>Due</th>}<th>Person</th><th>Your hours</th></tr></thead>
            <tbody>{items.filter((i) => i.group === g).map((i) => (
              <tr key={i.id}>
                <td><strong>{i.name}</strong>{i.optional ? <span className="badge status-unchanged"> optional</span> : null}<div className="small">{i.sub}</div>{i.cite && <Cites cite={i.cite} max={1} />}</td>
                <td className="pts">{g === "Designs" ? (i.points || <span className="small">supports</span>) : i.due ? <span title={i.due}>{fmt(i.due)}</span> : ""}</td>
                <td><select aria-label={`Person for ${i.name}`} value={i.who || ""} onChange={(e) => setItem(i.id, "who", e.target.value)} disabled={!have}><option value="">no one yet</option>{Array.from({ length: n }, (_, k) => <option key={k} value={k + 1}>Person {k + 1}</option>)}</select></td>
                <td><input aria-label={`Hours for ${i.name}`} type="number" min="0" step="1" inputMode="numeric" className="hrs" value={i.hrsRaw ?? ""} onChange={(e) => setItem(i.id, "hrs", e.target.value)} /></td>
              </tr>))}</tbody>
          </table></div>
        </section>
      ))}

      <section>
        <h2>Questions to talk about</h2>
        <ul className="talk">
          <li>Which items have no one's name on them? What happens if they stay that way?</li>
          <li>Who carries the most hours? Are those hours before the date, or after it?</li>
          <li>What did your hour estimates leave out: testing in the water, rebuilding, practice runs, waiting for parts, the days the pool or room is not available?</li>
          <li>The manual puts people on the deck at the event. How many do you have, and who is where?</li>
          <li>One person is out for a week. What moves?</li>
          <li>Which of these items could only be done well by someone who has already done something like it?</li>
        </ul>
        {roles && <details><summary>{roles.name}</summary><ul>{roles.roles.map((r) => <li key={r}>{r}</li>)}</ul><p className="small">{roles.note}</p><Cites cite={roles.cite} /></details>}
        {event && <p className="small">At the event: {event.note} <Cites cite={event.cite} /></p>}
      </section>

      <details className="reference">
        <summary><strong>Reference:</strong> the steps, points and props behind the designs</summary>
        <Reference />
      </details>
      <p className="small">See also <Link to="/projects">Pair projects</Link> and <Link to="/tasks">Tasks and points</Link>.</p>
    </>
  );
}
