import { useState } from "react";
import { Link } from "react-router-dom";
import data from "./data/data.json";
import { Cites, Report, PageTitle } from "./components.jsx";
import { M, PLAN, ITEMS, pts, groupOf, totalPoints } from "./planlib.js";

const props = data.breakdown.filter((e) => e.kind === "prop");
const questions = data.breakdown.filter((e) => e.kind === "question");
const WORK = { laptop: "Laptop", tbd: "To be decided" };
const idOf = Object.fromEntries(M.designs.map((d) => [d.code, d.id]));

function Chip({ code, primary, onPick, title }) {
  return <button className={`dchip ${primary ? "primary" : ""}`} title={title} onClick={() => onPick(code)}>{code}</button>;
}

export function PlanDetail() {
  const [focus, setFocus] = useState("");
  const [openAll, setOpenAll] = useState(false);
  const pick = (c) => setFocus(focus === c ? "" : c);
  const fid = focus ? idOf[focus] : "";
  const inFocus = (i) => M.assign[i.id] && (!fid || M.assign[i.id].primary === fid || M.assign[i.id].supporting.includes(fid));
  const rows = ITEMS.filter((i) => M.assign[i.id]).filter(inFocus);
  const groups = [];
  for (const r of rows) { const g = groupOf(r); let x = groups.find((q) => q.g === g); if (!x) groups.push((x = { g, rows: [] })); x.rows.push(r); }
  const topPrim = Math.max(1, ...M.stats.map((s) => s.primary));
  const shownProps = props.filter((p) => !fid || p.designs.includes(fid));
  const chips = (a) => [a.primary, ...a.supporting].map((id, i) => <Chip key={id} code={M.code[id]} primary={i === 0} onPick={pick} title={M.name[id]} />);
  const eng = ITEMS.filter((i) => ["x-tech", "x-pres", "x-market", "x-spec", "x-csr"].includes(i.id)).reduce((a, i) => a + pts(i), 0);
  const priority = [...ITEMS].sort((a, b) => pts(b) - pts(a) || a.name.localeCompare(b.name)).slice(0, 14);
  return (
    <>
      <PageTitle title={PLAN.title} sub={PLAN.sub} />
      <div className="option-banner" role="note">
        <strong>One view of the work, for thinking and presenting.</strong> The points, weights and sizes come from the 2027 manual, with the page to check. How the steps are grouped into designs is a judgment, not a rule of the manual. To present it, use the <Link to="/slides/planb">Plan B slides</Link>. To try it with your own numbers, use <Link to="/plan">Plan the work</Link>.
      </div>

      <div className="stat-grid">
        <div className="stat"><span className="v">{M.designs.length}</span><span className="l">designs</span></div>
        <div className="stat"><span className="v">{M.mappedPoints} of {totalPoints}</span><span className="l">itemized points sit with a first-listed design ({Math.round((100 * M.mappedPoints) / totalPoints)} percent)</span></div>
        <div className="stat"><span className="v">{eng} of 805</span><span className="l">points are engineering and communication, which B10 covers (the manual says these are 40 percent of the overall score)</span></div>
        <div className="stat"><span className="v">{M.nonePoints}</span><span className="l">points have no design yet. See "What this plan leaves out"</span></div>
      </div>

      <h2>The {M.designs.length} designs</h2>
      <p className="small">Select a design to show only its steps and props below. Open the manual's evidence for each design, or <button className="linkbtn" onClick={() => setOpenAll(!openAll)}>{openAll ? "close all" : "open all"}</button>.</p>
      <div className="design-cards">{M.designs.map((d) => { const st = M.stats.find((s) => s.id === d.id); const ev = M.evidence(d.id); return (
        <article key={d.id} className={`card design-card ${focus === d.code ? "focus" : ""}`}>
          <h3 className="card-title"><button className="dnum" onClick={() => pick(d.code)} aria-pressed={focus === d.code} aria-label={`Design ${d.code}: ${d.name}. Select to filter.`}>{d.code}</button> {d.name}</h3>
          {d.summary ? <p className="answer"><strong>Summary.</strong> {d.summary}</p> : null}
          <p className="answer"><strong>Scope.</strong> {d.scope}</p>
          <p className="small">Work: {WORK[d.work]}. Points: {st.primary || "support only"}{st.involved > st.primary ? ` first-listed, ${st.involved} involved` : ""}.</p>
          <details open={openAll}><summary>What the manual says ({ev.length})</summary>
            <ul className="evidence">{ev.map((e) => <li key={e.id}>{e.text}<Cites cite={e.cite} max={3} /></li>)}</ul>
          </details>
        </article>); })}</div>

      <h2>Where the points fall</h2>
      <p className="small">Bar length is the points in steps where the design is listed first.</p>
      <ul className="bars">{M.stats.map((s) => { const d = M.designs.find((x) => x.id === s.id); return (
        <li key={s.id}><span className="bl">{d.code}. {d.name}</span><span className="bar"><i style={{ width: `${(s.primary / topPrim) * 100}%` }} /></span><span className="bv">{s.primary || "support"}</span></li>); })}</ul>

      <h2>Points-priority list</h2>
      <p className="small">The biggest single steps, from the manual's own point values. Autonomy doubles the first three.</p>
      <div className="table-wrap"><table className="tasks"><thead><tr><th>Step</th><th>Points</th><th>Designs</th></tr></thead>
        <tbody>{priority.map((i) => (<tr key={i.id}><td>{i.name}<div className="small">{groupOf(i)}</div></td><td className="pts">{pts(i)}{i.points_detail ? <div className="small">{i.points_detail}</div> : null}</td><td className="dchips">{M.assign[i.id] ? chips(M.assign[i.id]) : <span className="small">no design</span>}</td></tr>))}</tbody></table></div>

      <h2>Steps and points, by design</h2>
      <p className="small">The first design listed (filled) is the main one for the step, the others support it. Points shown are the most the step can earn; float steps scored per vertical profile are counted twice.{focus ? <> Showing <strong>{focus}</strong>: {M.name[fid]}. <button className="linkbtn" onClick={() => setFocus("")}>Show all</button></> : null}</p>
      {groups.map((g) => (
        <section key={g.g} className="task-group"><h3>{g.g}</h3>
          <div className="table-wrap"><table className="tasks">
            <thead><tr><th>Step</th><th>Points</th><th>Designs</th><th>Where</th></tr></thead>
            <tbody>{g.rows.map((r) => (
              <tr key={r.id}>
                <td>{r.name}{r.flag ? <div className="small flag">{r.flag}</div> : null}{M.assign[r.id].note ? <div className="small">{M.assign[r.id].note}</div> : null}</td>
                <td className="pts">{r.points}{r.per_profile ? <div className="small">each of 2 profiles</div> : r.points_detail ? <div className="small">{r.points_detail}</div> : null}</td>
                <td className="dchips">{chips(M.assign[r.id])}</td>
                <td><Cites cite={r.cite} max={1} /></td>
              </tr>))}</tbody>
          </table></div></section>
      ))}
      <details className="matrix"><summary>Matrix view: every step against every design</summary>
        <div className="table-wrap"><table className="matrix-table">
          <thead><tr><th>Step</th><th>Pts</th>{M.designs.map((d) => <th key={d.id} title={d.name}>{d.code}</th>)}</tr></thead>
          <tbody>{ITEMS.filter((i) => M.assign[i.id]).map((i) => { const a = M.assign[i.id]; return (
            <tr key={i.id}><td>{i.name}</td><td className="pts">{pts(i)}</td>{M.designs.map((d) => <td key={d.id} className="mx" aria-label={a.primary === d.id ? "primary" : a.supporting.includes(d.id) ? "supporting" : ""}>{a.primary === d.id ? "●" : a.supporting.includes(d.id) ? "○" : ""}</td>)}</tr>); })}</tbody>
        </table></div>
        <p className="small">● primary, ○ supporting.</p>
      </details>

      <h2>What this plan leaves out</h2>
      <p className="small">Things the manual scores or asks for that no design names yet. This is a list to think with, not a verdict.</p>
      <div className="unassigned">
        {M.unassigned.length > 0 && <><p><strong>Named as unassigned in the plan:</strong></p><ul>{M.unassigned.map((u) => <li key={u.id}>{u.name}. <span className="small">{u.note}</span></li>)}</ul></>}
        <p><strong>In the manual, but with no design:</strong></p>
        <ul className="evidence">{M.gaps.map((g) => <li key={g.id}><strong>{g.name}</strong>{g.points ? ` (${g.points} points)` : ""}. {g.note}<Cites cite={g.cite} max={2} /></li>)}</ul>
      </div>

      <h2>Props the tools must handle</h2>
      <div className="table-wrap"><table className="props">
        <thead><tr><th>Prop</th><th>How it is carried</th><th>Weight in water</th><th>Where it goes</th><th>Designs</th></tr></thead>
        <tbody>{shownProps.map((p) => (
          <tr key={p.id}>
            <td><strong>{p.prop}</strong><Cites cite={p.cite} max={2} />{p.flag ? <div className="small flag">{p.flag}</div> : null}</td>
            <td>{p.carry}</td><td>{p.weight}</td><td>{p.placement}</td>
            <td className="dchips">{p.designs.map((id, i) => <Chip key={id} code={M.code[id]} primary={i === 0} onPick={pick} title={M.name[id]} />)}</td>
          </tr>))}</tbody>
      </table></div>

      <h2>Things to check in the manual</h2>
      {questions.map((q) => (<article key={q.id} className="card"><h3 className="card-title">{q.title}</h3><p className="answer">{q.text}</p><Cites cite={q.cite} /><Report item={{ type: "plan", id: q.id }} /></article>))}
    </>
  );
}
