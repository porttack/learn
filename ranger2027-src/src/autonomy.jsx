import { Link, useParams } from "react-router-dom";
import data from "./data/data.json";
import { Cites, PageTitle, Report } from "./components.jsx";
import { M } from "./planlib.js";

const A = data.autonomy;
const opps = A.filter((e) => e.kind === "opportunity");
const cands = A.filter((e) => e.kind === "candidate");
const clarify = A.filter((e) => e.kind === "clarify");
const bySlug = Object.fromEntries(opps.map((o) => [o.slug, o]));
const scored = opps.filter((o) => o.premium != null);
const best = (o) => o.steps.find((s) => s.alts.length);   // the step autonomy actually changes
const altText = (s) => s.alts.map((a) => `${a.points} ${a.label}`).join(", ");
const FULL = scored.reduce((a, o) => a + best(o).points, 0);
const PREMIUM = scored.reduce((a, o) => a + o.premium, 0);
const floatPts = bySlug.float.steps[0].points;

function Lines({ lines, tag }) {
  return <ul className="evidence">{lines.map((l, i) => <li key={i}>{l.text}<Cites cite={l.cite} max={3} /></li>)}</ul>;
}
function PlanChips({ codes }) {
  return <span className="plan-chips">{codes.map((c) => <Link key={c} className="dchip primary" to="/plans/b" title={M.name[c]}>{c}</Link>)}</span>;
}

export function AutonomyIndex() {
  return (
    <>
      <PageTitle title="What wants to be autonomous in 2027" sub="Where the manual scores autonomy, what it means by the word in each task, what changed since 2026, and what looks suited to it." />
      <div className="option-banner" role="note">
        <strong>Facts first, judgment marked.</strong> What the manual says about autonomy is cited to its page. Anything marked <span className="badge status-changed">judgment</span> is a way to think about the work, not a rule.
      </div>

      <div className="stat-grid">
        <div className="stat"><span className="v">{scored.length}</span><span className="l">tasks where the manual scores autonomy: species in a video, cargo docking, surfacing after losing communications</span></div>
        <div className="stat"><span className="v">{FULL}</span><span className="l">points need autonomy for the full score (three 20 point steps)</span></div>
        <div className="stat"><span className="v">{PREMIUM}</span><span className="l">points are the premium for doing it autonomously: 10 more than the next best way, three times</span></div>
        <div className="stat"><span className="v">{floatPts}</span><span className="l">float points run on a float with no tether, which the manual says must operate independently</span></div>
      </div>

      <h2>Where the manual scores autonomy</h2>
      <div className="table-wrap"><table>
        <thead><tr><th>Task</th><th>Autonomous</th><th>Next best</th><th>Who starts it</th><th>Read</th></tr></thead>
        <tbody>{scored.map((o) => { const s = best(o); return (
          <tr key={o.id}>
            <td><Link to={`/autonomy/${o.slug}`}><strong>{o.title}</strong></Link><div className="small">{o.task}</div></td>
            <td className="pts">{s.points}</td><td>{altText(s)}</td>
            <td>{o.who_starts.text}<Cites cite={o.who_starts.cite} max={1} /></td>
            <td><Link to={`/autonomy/${o.slug}`}>Details</Link></td>
          </tr>); })}</tbody>
      </table></div>
      <p className="small">Within the three tasks, the biggest single steps are these three, tied at 20 points. The autonomous way is the only way to the full 20 in each.</p>

      <h2>Same word, three meanings</h2>
      <p className="small">"Autonomous" is defined separately in each task, and the differences matter when you plan the program.</p>
      <div className="design-cards">{scored.map((o) => (
        <article key={o.id} className="card design-card"><h3 className="card-title">{o.title}</h3>
          <p className="answer">{o.definition.text}</p><Cites cite={o.definition.cite} max={3} />
          <p className="small"><Link to={`/autonomy/${o.slug}`}>Rules and details</Link></p></article>))}</div>

      <h2>And the float</h2>
      <article className="card"><h3 className="card-title"><Link to="/autonomy/float">{bySlug.float.title}</Link></h3>
        <p className="answer">{bySlug.float.blurb}</p><Cites cite={bySlug.float.definition.cite} max={2} /></article>

      <h2>What changed since 2026</h2>
      <p className="small">2026 rewarded autonomy too, in different places. In 2027 two of the three autonomous tasks are new.</p>
      <ul className="evidence">{opps.map((o) => o.before.map((l, i) => <li key={o.id + i}><strong>{o.title}.</strong> {l.text}<Cites cite={l.cite} max={2} /></li>))}</ul>

      <h2>What looks suited to autonomy <span className="badge status-changed">judgment</span></h2>
      <p className="small">Not scored as autonomy. These are places where the manual's own rules make a program or a script worth considering. Whether it pays is for practice to show.</p>
      <div className="design-cards">{cands.map((c) => (
        <article key={c.id} className="card design-card"><h3 className="card-title">{c.title}</h3><p className="small">{c.task}</p>
          <Lines lines={c.why} /><p className="answer"><strong>Judgment.</strong> {c.caveat}</p></article>))}</div>

      <h2>Two things easy to mix up</h2>
      {clarify.map((c) => (<article key={c.id} className="card"><h3 className="card-title">{c.title}</h3><Lines lines={c.lines} /></article>))}

      <h2>Which Plan B designs carry it</h2>
      <div className="table-wrap"><table><thead><tr><th>Opportunity</th><th>Plan B designs</th></tr></thead>
        <tbody>{opps.map((o) => <tr key={o.id}><td><Link to={`/autonomy/${o.slug}`}>{o.title}</Link></td><td><PlanChips codes={o.plan_b} /> <span className="small">{o.plan_b.map((c) => M.name[c]).join(", ")}</span></td></tr>)}</tbody></table></div>
      <p className="small">See <Link to="/plans/b">Plan B</Link> for the designs, and <Link to="/plan">Plan the work</Link> to put your own numbers on them.</p>
    </>
  );
}

export function AutonomyDetail() {
  const { slug } = useParams();
  const o = bySlug[slug];
  if (!o) return <PageTitle title="Not found" sub="Choose an item on the Autonomy page." />;
  return (
    <>
      <p className="crumbs"><Link to="/autonomy">Autonomy</Link> / {o.title}</p>
      <PageTitle title={o.title} sub={`${o.task}. ${o.blurb}`} />
      <div className="table-wrap"><table>
        <thead><tr><th>Step</th><th>Points</th><th>Other ways</th></tr></thead>
        <tbody>{o.steps.map((s) => <tr key={s.name}><td>{s.name}</td><td className="pts">{s.points}</td><td>{s.alts.length ? altText(s) : <span className="small">no other way</span>}</td></tr>)}</tbody></table></div>
      {o.premium != null && <p className="small">The autonomous way earns {o.premium} more points than the next best way.</p>}

      <h2>What counts as autonomous here</h2>
      <article className="card"><p className="answer">{o.definition.text}</p><Cites cite={o.definition.cite} /></article>
      <h2>Who starts it</h2>
      <article className="card"><p className="answer">{o.who_starts.text}</p><Cites cite={o.who_starts.cite} /></article>
      <h2>How an attempt goes</h2><Lines lines={o.how} />
      <h2>Rules and gotchas</h2><Lines lines={o.rules} />
      <h2>Documents</h2><Lines lines={o.docs} />
      <h2>Practice</h2><Lines lines={o.practice} />
      <h2>Which Plan B designs carry it</h2>
      <p><PlanChips codes={o.plan_b} /> {o.plan_b.map((c) => `${c} ${M.name[c]}`).join("; ")}. <Link to="/plans/b">Plan B</Link></p>
      <h2>2026 and 2027</h2><Lines lines={o.before} />
      <p className="small"><Report item={{ type: "autonomy", id: o.id }} /> <Link to="/autonomy">Back to Autonomy</Link></p>
    </>
  );
}
