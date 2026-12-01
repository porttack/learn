import { useMemo, useState } from "react";
import { Link, useNavigate, useParams, useSearchParams, Navigate } from "react-router-dom";
import { TOPICS, GROUPS, topicsIn, TYPES, items, byId, rulesList, changeByRule, relatedTo, search, ruleIdFromQuery, pathFor, citeFull, citeHref, docs, builtOn, GITHUB_ISSUES } from "./lib.js";
import data from "./data/data.json";
import { Cites, Cite, Tags, Report, ItemCard, PageTitle, Table, StatusBadge } from "./components.jsx";

const PAGE = 40;
function More({ total, shown, onMore }) {
  return shown < total ? <p className="more-row"><button className="btn" onClick={onMore}>Show more ({total - shown} left)</button></p> : null;
}

// ---------------- Search (home) ----------------
const EXAMPLES = ["fuse", "ELEC-009R", "tether length", "float battery", "turbidity", "size score", "JSEA", "HDMI splitter"];
export function SearchPage() {
  const [sp, setSp] = useSearchParams();
  const nav = useNavigate();
  const q = sp.get("q") || "";
  const type = sp.get("type") || "all";
  const vehicle = sp.get("vehicle") || "all";
  const topic = sp.get("topic") || "all";
  const [limit, setLimit] = useState(PAGE);
  const set = (k, v) => { const n = new URLSearchParams(sp); if (!v || v === "all") n.delete(k); else n.set(k, v); setSp(n, { replace: true }); setLimit(PAGE); };
  const jump = ruleIdFromQuery(q);
  const results = useMemo(() => search(q, { type, vehicle, topic }), [q, type, vehicle, topic]);
  const counts = useMemo(() => { const c = {}; for (const r of search(q, { vehicle, topic })) c[r.type] = (c[r.type] || 0) + 1; return c; }, [q, vehicle, topic]);
  const onSubmit = (e) => { e.preventDefault(); if (jump) nav(`/rules/${jump}`); };
  return (
    <>
      <PageTitle title="RANGER 2027 Manual Navigator" sub="Search the 2027 RANGER rules, tasks, points and what changed from 2026. It runs in your browser and nothing is sent anywhere." />
      <form className="searchbar" role="search" onSubmit={onSubmit}>
        <label htmlFor="q" className="sr">Search</label>
        <input id="q" type="search" autoFocus autoComplete="off" spellCheck="false" value={q} placeholder="Try: fuse, ELEC-009R, tether length, float battery" onChange={(e) => set("q", e.target.value)} />
        <button className="btn primary" type="submit">{jump ? "Go to rule" : "Search"}</button>
      </form>
      {jump && <p className="jump">Rule found: <Link to={`/rules/${jump}`}><strong>{jump}</strong> {byId[jump].title.replace(/^[^:]+:\s*/, "")}</Link> (press Enter to open)</p>}
      {!q.trim() ? (
        <section>
          <p className="examples">Examples: {EXAMPLES.map((x) => <button key={x} className="chip" onClick={() => set("q", x)}>{x}</button>)}</p>
          {GROUPS.map((g) => (
            <div key={g} className="topic-group">
              <h2>{g === "Team" ? "Team and competition" : g}</h2>
              <div className="grid">
                {topicsIn(g).map(([k, v]) => (
                  <Link key={k} className="tile" to={`/topic/${k}`}><strong>{v.label}</strong><span>{v.blurb}</span></Link>
                ))}
              </div>
            </div>
          ))}
          <p className="small">Also: <Link to="/tasks">Tasks and points</Link>, <Link to="/changes">What changed since 2026</Link>, <Link to="/projects">Pair projects</Link>, <Link to="/glossary">Glossary</Link>, <Link to="/tables">Tables</Link>.</p>
        </section>
      ) : (
        <section aria-live="polite">
          <div className="filters">
            <div className="chips" role="group" aria-label="Result type">
              <button className={`chip ${type === "all" ? "on" : ""}`} onClick={() => set("type", "all")}>All ({Object.values(counts).reduce((a, b) => a + b, 0)})</button>
              {Object.entries(TYPES).filter(([k]) => counts[k]).map(([k, label]) => <button key={k} className={`chip ${type === k ? "on" : ""}`} onClick={() => set("type", k)}>{label} ({counts[k]})</button>)}
            </div>
            <label>Vehicle <select value={vehicle} onChange={(e) => set("vehicle", e.target.value)}><option value="all">Any</option><option value="rov">ROV</option><option value="float">Float</option><option value="team">Team</option></select></label>
            <label>Topic <select value={topic} onChange={(e) => set("topic", e.target.value)}><option value="all">Any</option>{Object.entries(TOPICS).map(([k, v]) => <option key={k} value={k}>{v.label}</option>)}</select></label>
          </div>
          <p className="count">{results.length} result{results.length === 1 ? "" : "s"}</p>
          {results.slice(0, limit).map((it) => <ItemCard key={it.id} item={it} compact />)}
          <More total={results.length} shown={limit} onMore={() => setLimit(limit + PAGE)} />
          {!results.length && <p className="empty">Nothing found. Try fewer or different words, or browse the topics on the <Link to="/">home page</Link>.</p>}
        </section>
      )}
    </>
  );
}

// ---------------- Topics ----------------
export function GroupPage({ group }) {
  const subs = { ROV: "The ROV, split by subsystem.", Float: "The vertical profiling float: hull, engine, electrical and data.", Team: "Safety, documents, scoring, the run, and the room." };
  return (
    <>
      <PageTitle title={group === "Team" ? "Team and competition" : group} sub={subs[group]} />
      <div className="grid">
        {topicsIn(group).map(([k, v]) => {
          const n = items.filter((i) => i.type !== "section" && (i.tags || []).includes(k)).length;
          return <Link key={k} className="tile" to={`/topic/${k}`}><strong>{v.label}</strong><span>{v.blurb}</span><em>{n} items</em></Link>;
        })}
      </div>
    </>
  );
}
const ORDER = ["rule", "qa", "task", "table", "glossary", "change"];
export function TopicPage() {
  const { tag } = useParams();
  const t = TOPICS[tag];
  const [tab, setTab] = useState("all");
  const [limit, setLimit] = useState(PAGE);
  const list = useMemo(() => items.filter((i) => i.type !== "section" && (i.tags || []).includes(tag)).sort((a, b) => ORDER.indexOf(a.type) - ORDER.indexOf(b.type)), [tag]);
  if (!t) return <NotFound />;
  const counts = {}; for (const i of list) counts[i.type] = (counts[i.type] || 0) + 1;
  const shown = tab === "all" ? list : list.filter((i) => i.type === tab);
  return (
    <>
      <PageTitle title={t.label} sub={t.blurb} />
      <p className="crumbs"><Link to={`/${t.group === "Team" ? "team" : t.group.toLowerCase()}`}>{t.group === "Team" ? "Team and competition" : t.group}</Link> / {t.label}</p>
      <div className="chips" role="group" aria-label="Show">
        <button className={`chip ${tab === "all" ? "on" : ""}`} onClick={() => { setTab("all"); setLimit(PAGE); }}>All ({list.length})</button>
        {ORDER.filter((k) => counts[k]).map((k) => <button key={k} className={`chip ${tab === k ? "on" : ""}`} onClick={() => { setTab(k); setLimit(PAGE); }}>{TYPES[k]} ({counts[k]})</button>)}
      </div>
      {shown.slice(0, limit).map((it) => <ItemCard key={it.id} item={it} compact />)}
      <More total={shown.length} shown={limit} onMore={() => setLimit(limit + PAGE)} />
    </>
  );
}

// ---------------- Item detail ----------------
function ChangeBody({ e }) {
  return (
    <>
      <p><span className={`badge status-${e.status}`}>{e.status === "added" ? "Added in 2027" : e.status === "removed" ? "Removed in 2027" : e.status === "changed" ? "Changed in 2027" : "Same as 2026"}</span></p>
      {(e.old || e.new) && <div className="oldnew"><div><h4>2026</h4><p>{e.old || "None"}</p></div><div><h4>2027</h4><p>{e.new || "None"}</p></div></div>}
      {e.note && <p className="small">{e.note}</p>}
    </>
  );
}
export function ItemPage({ rule }) {
  const params = useParams();
  const id = rule ? params.id : params.id;
  const it = byId[id] || byId[decodeURIComponent(id || "")];
  if (!it) return <NotFound />;
  const raw = it.raw;
  const rel = relatedTo(it);
  const ch = it.type === "rule" ? changeByRule[it.id] : null;
  return (
    <>
      <p className="crumbs"><Link to="/">Search</Link> / {TYPES[it.type]}</p>
      <article className="detail">
        <div className="card-head"><span className={`badge type-${it.type}`}>{TYPES[it.type]}</span>{it.type === "rule" && <StatusBadge rule={it.id} />}{it.vehicle !== "team" && <span className="badge vehicle">{it.vehicle === "float" ? "Float" : "ROV"}</span>}</div>
        <h1>{it.title}</h1>
        {it.type === "task" && raw.kind === "item" && <p className="points"><strong>{raw.points > 0 ? "+" : ""}{raw.points} points</strong>{raw.points_detail ? ` (${raw.points_detail})` : ""}</p>}
        {it.type === "task" && raw.kind === "task" && <p className="points">Listed total <strong>{raw.points_listed}</strong> points{raw.points_listed !== raw.points_sum_of_items ? `. The items add up to ${raw.points_sum_of_items}.` : "."}</p>}
        <p className="answer big">{it.text}</p>
        {it.type === "task" && raw.props && <p><strong>Prop:</strong> {raw.props}</p>}
        {it.type === "task" && raw.note && <p className="small">{raw.note}</p>}
        {it.type === "glossary" && raw.also && <p className="small">Also called: {raw.also.join(", ")}</p>}
        {it.type === "change" && <ChangeBody e={raw} />}
        {it.type === "table" && <><Table columns={raw.columns} rows={raw.rows} />{raw.note && <p className="small">{raw.note}</p>}</>}
        {it.type === "rule" && raw.callouts_2027_in_text?.length ? <p className="small">The manual marks text near this rule with a "{raw.callouts_2027_in_text.join('" and "')} for 2027" label. That label is MATE's, and some labeled text is the same as 2026. See the change note below for what actually changed.</p> : null}
        <Cites cite={it.cite} />
        <Tags tags={it.tags} />
        <Report item={it} />
      </article>
      {ch && <section><h2>2026 to 2027</h2><div className="card"><h3 className="card-title"><Link to={`/item/${ch.id}`}>{ch.title}</Link></h3><ChangeBody e={ch} /><p>{ch.summary}</p><Cites cite={ch.cite} /></div></section>}
      {rel.length > 0 && <section><h2>Related</h2>{rel.map((r) => <ItemCard key={r.id} item={r} compact />)}</section>}
    </>
  );
}

// ---------------- Rules ----------------
const PREFIXES = ["OPER", "MECH", "ELEC", "ELEC-IS", "ELEC-NRD", "FLUID", "CCC", "DOC"];
const prefixOf = (id) => id.replace(/-\d{3}[A-Z]?$/, "");
export function RulesPage() {
  const [prefix, setPrefix] = useState("all");
  const [tag, setTag] = useState("all");
  const [veh, setVeh] = useState("all");
  const [only, setOnly] = useState(false);
  const [limit, setLimit] = useState(60);
  const list = rulesList.filter((r) => (prefix === "all" || prefixOf(r.id) === prefix) && (tag === "all" || r.tags.includes(tag)) && (veh === "all" || r.vehicle === veh) && (!only || (changeByRule[r.id] && changeByRule[r.id].status !== "unchanged")));
  return (
    <>
      <PageTitle title="Rules" sub="Every rule ID in the 2027 RANGER manual, in plain language, with the page to check." />
      <div className="filters">
        <div className="chips" role="group" aria-label="Prefix">
          <button className={`chip ${prefix === "all" ? "on" : ""}`} onClick={() => setPrefix("all")}>All</button>
          {PREFIXES.map((p) => <button key={p} className={`chip ${prefix === p ? "on" : ""}`} onClick={() => setPrefix(p)}>{p}</button>)}
        </div>
        <label>Topic <select value={tag} onChange={(e) => setTag(e.target.value)}><option value="all">Any</option>{Object.entries(TOPICS).map(([k, v]) => <option key={k} value={k}>{v.label}</option>)}</select></label>
        <label>Vehicle <select value={veh} onChange={(e) => setVeh(e.target.value)}><option value="all">Any</option><option value="rov">ROV</option><option value="float">Float</option><option value="team">Team</option></select></label>
        <label className="check"><input type="checkbox" checked={only} onChange={(e) => setOnly(e.target.checked)} /> Only rules that changed since 2026</label>
      </div>
      <p className="count">{list.length} rule{list.length === 1 ? "" : "s"}</p>
      {list.slice(0, limit).map((r) => <ItemCard key={r.id} item={r} compact />)}
      <More total={list.length} shown={limit} onMore={() => setLimit(limit + 60)} />
    </>
  );
}

// ---------------- Tasks and points ----------------
export function TasksPage() {
  const tasks = data.tasks.filter((t) => t.kind === "task");
  const its = data.tasks.filter((t) => t.kind === "item");
  const groups = [
    ...tasks.map((t) => ({ head: t, items: its.filter((i) => i.task.startsWith(t.id.replace("task-", "") === "3" ? "3" : t.id.replace("task-", "") + ".")) })),
    { head: null, items: its.filter((i) => i.task === "extra") },
  ];
  return (
    <>
      <PageTitle title="Tasks and points" sub="The three mission tasks, every step, and what counts as success. Check the manual's own pages for the exact wording and pictures." />
      <p className="small">See also the <Link to="/tables">point tables</Link> and <Link to="/changes">what changed from 2026</Link>.</p>
      {groups.map((g, gi) => (
        <section key={gi} className="task-group">
          <h2>{g.head ? g.head.name : "Scored outside the three tasks"}</h2>
          {g.head && <><p>{g.head.theme}</p><p className="points">Listed total <strong>{g.head.points_listed}</strong> points{g.head.points_listed !== g.head.points_sum_of_items ? <> (the listed items add up to {g.head.points_sum_of_items}; this may be an error in the manual)</> : null}. <Cite c={g.head.cite[0]} /></p></>}
          <div className="table-wrap"><table className="tasks">
            <thead><tr><th>Step</th><th>Points</th><th>What counts as success</th><th>Where</th></tr></thead>
            <tbody>{g.items.map((i) => (
              <tr key={i.id}><td><Link to={`/item/${i.id}`}>{i.task !== "extra" ? i.task + " " : ""}{i.name}</Link>{i.props ? <div className="small">{i.props}</div> : null}</td>
                <td className="pts">{i.points > 0 ? "+" : ""}{i.points}{i.points_detail ? <div className="small">{i.points_detail}</div> : null}</td>
                <td>{i.success}</td><td><Cites cite={i.cite} max={1} /></td></tr>))}</tbody>
          </table></div>
        </section>
      ))}
    </>
  );
}

// ---------------- What changed ----------------
const STATUS_LABEL = { changed: "Changed", added: "Added", removed: "Removed", unchanged: "Same" };
export function ChangesPage() {
  const [status, setStatus] = useState("diff");
  const [rulesOnly, setRulesOnly] = useState("all");
  const all = data.changes;
  const counts = {}; for (const c of all) counts[c.status] = (counts[c.status] || 0) + 1;
  const big = all.filter((c) => c.kind !== "rule" && (status === "diff" ? c.status !== "unchanged" : status === "all" || c.status === status));
  const rules = all.filter((c) => c.kind === "rule" && (status === "diff" ? c.status !== "unchanged" : status === "all" || c.status === status));
  const Card = ({ c }) => (
    <article className="card">
      <div className="card-head"><span className={`badge status-${c.status}`}>{STATUS_LABEL[c.status]}</span>{c.rule && <Link className="badge" to={`/rules/${c.rule}`}>{c.rule}</Link>}</div>
      <h3 className="card-title"><Link to={`/item/${c.id}`}>{c.title}</Link></h3>
      <p className="answer">{c.summary}</p>
      {(c.old || c.new) && <div className="oldnew"><div><h4>2026</h4><p>{c.old || "None"}</p></div><div><h4>2027</h4><p>{c.new || "None"}</p></div></div>}
      <Cites cite={c.cite} />
      <Report item={{ type: "change", id: c.id }} />
    </article>
  );
  return (
    <>
      <PageTitle title="What changed, 2026 to 2027" sub="Rule by rule, plus the big changes to venues, scoring and tasks. Task themes change every year, so those are summarized at a high level." />
      <div className="chips" role="group" aria-label="Show">
        <button className={`chip ${status === "diff" ? "on" : ""}`} onClick={() => setStatus("diff")}>Everything that changed ({all.length - (counts.unchanged || 0)})</button>
        {["added", "changed", "removed", "unchanged"].map((s) => <button key={s} className={`chip ${status === s ? "on" : ""}`} onClick={() => setStatus(s)}>{STATUS_LABEL[s]} ({counts[s] || 0})</button>)}
        <button className={`chip ${status === "all" ? "on" : ""}`} onClick={() => setStatus("all")}>All</button>
      </div>
      <p className="small">"Same" includes rules where only wording, a year, a date, or MATE's "New or Note for 2027" label changed. MATE sometimes marks carried-over text as "Note for 2027", so this page compares the two manuals directly.</p>
      <h2>The big picture</h2>
      {big.map((c) => <Card key={c.id} c={c} />)}
      {!big.length && <p className="empty">Nothing in this view.</p>}
      <h2>Rule by rule</h2>
      {rules.map((c) => <Card key={c.id} c={c} />)}
      {!rules.length && <p className="empty">Nothing in this view.</p>}
    </>
  );
}

// ---------------- Pair projects ----------------
export function ProjectsPage() {
  const projects = data.projects.filter((p) => p.kind === "project");
  const proc = data.projects.find((p) => p.kind === "process");
  return (
    <>
      <PageTitle title="Pair projects" sub="Eight subsystems, one design package each. Each project page lists the rules that bind it, with pages to check." />
      <div className="grid">
        {projects.map((p) => <Link key={p.id} className="tile" to={`/projects/${p.number}`}><strong>{p.number}. {p.title}</strong><span>{p.owns}</span><em>Works with projects {p.interfaces.join(", ")}</em></Link>)}
      </div>
      <p className="small">Plan who does what, with your own hours: <Link to="/plan">Plan the work</Link>.</p>
      <h2>How pair projects work</h2>
      <h3>Every pair turns in</h3><ol>{proc.turn_ins.map((t) => <li key={t}>{t}</li>)}</ol>
      <h3>Gates</h3><Table columns={["Gate", "What you show", "Passes when"]} rows={proc.gates.map((g) => [g.gate, g.shows, g.passes_when])} />
      <p>{proc.daily_accountability}</p>
      <h3>The BOM standard</h3>
      <p>{proc.bom_rule}</p>
      <p><strong>Columns:</strong> {proc.bom_columns.join(", ")}.</p>
      <h4>The half-baked checklist</h4><ul>{proc.half_baked_checklist.map((t) => <li key={t}>{t}</li>)}</ul>
      <p><strong>The trace test.</strong> {proc.trace_test}</p>
      <h4>The box test (Gate G2)</h4><ol>{proc.box_test.map((t) => <li key={t}>{t}</li>)}</ol>
      <h3>Interfaces that cause the most trouble</h3>
      <Table columns={["Interface", "Between projects", "Agree on"]} rows={proc.trouble_interfaces} />
      <h3>Sequence</h3><ol>{proc.integration_weeks.map((t) => <li key={t}>{t}</li>)}</ol>
    </>
  );
}
export function ProjectDetail() {
  const { n } = useParams();
  const p = data.projects.find((x) => x.kind === "project" && String(x.number) === n);
  if (!p) return <NotFound />;
  const rel = items.filter((i) => i.type !== "section" && i.type !== "project" && (i.tags || []).some((t) => p.tags.includes(t))).slice(0, 8);
  return (
    <>
      <p className="crumbs"><Link to="/projects">Pair projects</Link> / Project {p.number}</p>
      <PageTitle title={`Project ${p.number}: ${p.title}`} sub={p.goal} />
      <p><strong>You own:</strong> {p.owns}.</p>
      <p><strong>Agree interfaces with:</strong> {p.interfaces.map((i, k) => <span key={i}>{k ? ", " : ""}<Link to={`/projects/${i}`}>Project {i}</Link></span>)}.</p>
      <h2>Rules that bind you</h2>
      <div className="table-wrap"><table><thead><tr><th>Rule</th><th>Requirement</th><th>Where</th></tr></thead>
        <tbody>{p.rules.map((r) => <tr key={r.label}><td>{r.label}</td><td>{r.requirement}</td><td><Cites cite={r.cite} /></td></tr>)}</tbody></table></div>
      <h2>Design questions to answer in writing</h2><ul>{p.design_questions.map((q) => <li key={q}>{q}</li>)}</ul>
      <h2>Turn in</h2><ul>{p.turn_in.map((q) => <li key={q}>{q}</li>)}</ul>
      <h2>BOM traps for this project</h2><ul>{p.bom_traps.map((q) => <li key={q}>{q}</li>)}</ul>
      <h2>Search this subsystem</h2>
      <p>{p.tags.map((t) => <Link key={t} className="tag" to={`/topic/${t}`}>{TOPICS[t].label}</Link>)}</p>
      {rel.map((r) => <ItemCard key={r.id} item={r} compact />)}
    </>
  );
}

// ---------------- Glossary, tables, about ----------------
export function GlossaryPage() {
  const [f, setF] = useState("");
  const list = items.filter((i) => i.type === "glossary").filter((i) => !f.trim() || (i.title + " " + i.text + " " + i.extra).toLowerCase().includes(f.trim().toLowerCase())).sort((a, b) => a.title.localeCompare(b.title));
  return (
    <>
      <PageTitle title="Glossary" sub="Terms you will see in the manual." />
      <label className="sr" htmlFor="gf">Filter terms</label>
      <input id="gf" className="filter" type="search" placeholder="Filter terms" value={f} onChange={(e) => setF(e.target.value)} />
      <dl className="glossary">
        {list.map((g) => (
          <div key={g.id} id={g.id}><dt>{g.title}{g.raw.also ? <span className="small"> ({g.raw.also.join(", ")})</span> : null}</dt><dd>{g.text} <Cites cite={g.cite} max={1} /> <Report item={g} /></dd></div>
        ))}
      </dl>
    </>
  );
}
export function TablesPage() {
  return (
    <>
      <PageTitle title="Tables" sub="The numbers you look up most." />
      {data.tables.map((t) => (
        <section key={t.id} id={t.id}><h2>{t.title}</h2><Table columns={t.columns} rows={t.rows} />{t.note && <p className="small">{t.note}</p>}<Cites cite={t.cite} /><Report item={{ type: "table", id: t.id }} /></section>
      ))}
    </>
  );
}
export function AboutPage() {
  return (
    <>
      <PageTitle title="About this site" />
      <p>This is an <strong>unofficial study aid</strong> for the MATE ROV Competition 2027 RANGER class. The official manual is the authority, and where this site and the manual differ, the manual wins. Always check the page cited.</p>
      <h2>How it works</h2>
      <ul>
        <li>Every summary, question and answer was written in advance in plain language, with the page and section of the manual. There is no AI running on this site, and no model, API or tracking. Search happens in your browser.</li>
        <li>Citations show the document, the <em>printed</em> page number, the section, and the rule ID. When the official PDF address is set, a citation opens the PDF on that page.</li>
        <li>Nothing here copies the manual's text. It is a paraphrase meant to help you find the right place to read.</li>
        <li>If something looks wrong, use the "Report a problem" link on that item. It opens a prefilled issue on GitHub.</li>
      </ul>
      <h2>Documents used</h2>
      <ul>{Object.entries(docs).map(([k, d]) => <li key={k}>{d.title}{d.url ? <> (<a href={d.url} target="_blank" rel="noopener noreferrer">official PDF</a>)</> : null}</li>)}</ul>
      <h2>Credit and license</h2>
      <p>The competition manuals and briefing are by the MATE ROV Competition and are licensed CC BY-NC-ND 4.0. See <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/" target="_blank" rel="noopener noreferrer">the license</a> and the official <a href="https://materovcompetition.org" target="_blank" rel="noopener noreferrer">MATE ROV Competition</a> site. This study aid is not affiliated with or endorsed by MATE.</p>
      <p className="small">Content built {builtOn}. Report problems or ask questions at <a href={GITHUB_ISSUES} target="_blank" rel="noopener noreferrer">GitHub issues</a>.</p>
    </>
  );
}
export function NotFound() {
  return (<><PageTitle title="Not found" /><p>That page does not exist. <Link to="/">Go to search</Link>.</p></>);
}
export { Navigate };
