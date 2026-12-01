import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import data from "./data/data.json";
import { Cites, Report } from "./components.jsx";

const B = data.breakdown;
const designs = B.filter((e) => e.kind === "design");
const rows = B.filter((e) => e.kind === "row");
const props = B.filter((e) => e.kind === "prop");
const outside = B.filter((e) => e.kind === "outside");
const questions = B.filter((e) => e.kind === "question");
export { designs, rows };
const dName = Object.fromEntries(designs.map((d) => [d.number, d.name]));
const WORK = { laptop: "Laptop", room: "Room", both: "Laptop and room" };
const maxPts = (r) => r.points * (r.per_profile ? 2 : 1);
const taskLabel = (t) => (/^\d/.test(t) ? `Task ${t}` : t);

function DesignChip({ n, primary, onPick }) {
  return <button className={`dchip ${primary ? "primary" : ""}`} title={dName[n]} onClick={() => onPick(n)}>{n}</button>;
}

export function Reference() {
  const [focus, setFocus] = useState(0);
  const pick = (n) => setFocus(focus === n ? 0 : n);
  const stats = useMemo(() => designs.map((d) => {
    const prim = rows.filter((r) => r.designs[0] === d.number);
    const inv = rows.filter((r) => r.designs.includes(d.number));
    return { n: d.number, primary: prim.reduce((a, r) => a + maxPts(r), 0), involved: inv.reduce((a, r) => a + maxPts(r), 0) };
  }), []);
  const total = rows.reduce((a, r) => a + maxPts(r), 0);
  const topInvolved = Math.max(...stats.map((s) => s.involved));
  const shownRows = focus ? rows.filter((r) => r.designs.includes(focus)) : rows;
  const shownProps = focus ? props.filter((p) => p.designs.includes(focus)) : props;
  const groups = [];
  for (const r of shownRows) { let g = groups.find((x) => x.task === r.task); if (!g) groups.push((g = { task: r.task, rows: [] })); g.rows.push(r); }
  return (
    <>
      <h3>The 12 designs</h3>
      <p className="small">Select a design to show only its steps and props below. "Needs" lists the designs it depends on.</p>
      <div className="table-wrap"><table className="designs">
        <thead><tr><th>#</th><th>Design</th><th>Covers</th><th>Work</th><th>Needs</th><th>Points</th></tr></thead>
        <tbody>{designs.map((d) => {
          const st = stats.find((s) => s.n === d.number);
          return (
            <tr key={d.id} className={focus === d.number ? "focus" : ""}>
              <td><button className="dnum" onClick={() => pick(d.number)} aria-pressed={focus === d.number} aria-label={`Design ${d.number}: ${d.name}. Select to filter.`}>{d.number}</button></td>
              <td><strong>{d.name}</strong></td><td>{d.covers}</td><td>{WORK[d.work]}</td>
              <td>{d.depends_on.length ? d.depends_on.map((n, i) => <span key={n}>{i ? ", " : ""}<span title={dName[n]}>{n}</span></span>) : <span className="small">none</span>}</td>
              <td className="pts">{st.involved === 0 && d.supporting ? <span className="small" title={d.supporting}>Supporting</span> : <><span title="Points where this is the first design listed">{st.primary}</span><div className="small" title="Points where this design is involved at all">{st.involved} involved</div></>}</td>
            </tr>
          );
        })}</tbody>
      </table></div>

      <h3>Where the points fall</h3>
      <p className="small">Bar length is the points in steps where the design is involved. The number in the table above is the points where it is listed first. {total} points are mapped to designs (the three tasks and size and weight).</p>
      <ul className="bars">{stats.map((s) => (
        <li key={s.n}><span className="bl">{s.n}. {dName[s.n]}</span><span className="bar"><i style={{ width: `${(s.involved / topInvolved) * 100}%` }} /></span><span className="bv">{s.involved || "support"}</span></li>
      ))}</ul>

      <h3>Steps and points, by design</h3>
      <p className="small">The first design listed (filled) is the main one for the step, the others support it. Points shown are the most the step can earn. Float steps scored per vertical profile are counted twice.{focus ? <> Showing design {focus}: <strong>{dName[focus]}</strong>. <button className="linkbtn" onClick={() => setFocus(0)}>Show all</button></> : null}</p>
      {groups.map((g) => (
        <section key={g.task} className="task-group">
          <h3>{taskLabel(g.task)}</h3>
          <div className="table-wrap"><table className="tasks">
            <thead><tr><th>Step</th><th>Points</th><th>Designs</th><th>Where</th></tr></thead>
            <tbody>{g.rows.map((r) => (
              <tr key={r.id}>
                <td>{r.step}{r.flag ? <div className="small flag">{r.flag}</div> : null}</td>
                <td className="pts">{r.points}{r.per_profile ? <div className="small">each of 2 profiles</div> : r.points_detail ? <div className="small">{r.points_detail}</div> : null}</td>
                <td className="dchips">{r.designs.map((n, i) => <DesignChip key={n} n={n} primary={i === 0} onPick={pick} />)}</td>
                <td><Cites cite={r.cite} max={1} /></td>
              </tr>))}</tbody>
          </table></div>
        </section>
      ))}

      <h3>Props the tools must handle</h3>
      <div className="table-wrap"><table className="props">
        <thead><tr><th>Prop</th><th>How it is carried</th><th>Weight in water</th><th>Where it goes</th><th>Designs</th></tr></thead>
        <tbody>{shownProps.map((p) => (
          <tr key={p.id}>
            <td><strong>{p.prop}</strong><Cites cite={p.cite} max={2} />{p.flag ? <div className="small flag">{p.flag}</div> : null}</td>
            <td>{p.carry}</td><td>{p.weight}</td><td>{p.placement}</td>
            <td className="dchips">{p.designs.map((n, i) => <DesignChip key={n} n={n} primary={i === 0} onPick={pick} />)}</td>
          </tr>))}</tbody>
      </table></div>

      <h3>Also scored, outside these designs</h3>
      <p className="small">These points do not belong to any of the 12 designs, but they are in the manual's scoring.</p>
      <div className="table-wrap"><table><thead><tr><th>Component</th><th>Points</th><th>Note</th><th>Where</th></tr></thead>
        <tbody>{outside.map((o) => <tr key={o.id}><td>{o.name}</td><td className="pts">{o.points}</td><td>{o.note}</td><td><Cites cite={o.cite} max={1} /></td></tr>)}</tbody></table></div>

      <h3>Things to check in the manual</h3>
      {questions.map((q) => (
        <article key={q.id} className="card"><h3 className="card-title">{q.title}</h3><p className="answer">{q.text}</p><Cites cite={q.cite} /><Report item={{ type: "breakdown", id: q.id }} /></article>
      ))}
    </>
  );
}
