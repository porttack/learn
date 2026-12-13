import { Link } from "react-router-dom";
import { TOPICS, TYPES, citeFull, citeShort, citeHref, reportHref, pathFor, snippet, changeByRule } from "./lib.js";

export function Cite({ c }) {
  const href = citeHref(c);
  const inner = (
    <>
      <span className="cite-short">{citeShort(c)}</span>
      <span className="cite-long">{citeFull(c)}</span>
    </>
  );
  return href ? (
    <a className="cite" href={href} target="_blank" rel="noopener noreferrer" title={`${citeFull(c)} (opens the official PDF)`}>{inner}</a>
  ) : (
    <span className="cite" title={citeFull(c)}>{inner}</span>
  );
}
export const Cites = ({ cite, max }) => {
  // two facts on the same page and section share one chip
  const seen = new Set();
  const all = (cite || []).filter((c) => { const k = citeFull(c); if (seen.has(k)) return false; seen.add(k); return true; });
  const list = all.slice(0, max || 99);
  return list.length ? <div className="cites" aria-label="Citations">{list.map((c, i) => <Cite key={i} c={c} />)}{max && all.length > max ? <span className="more">+{all.length - max} more</span> : null}</div> : null;
};

export const Tags = ({ tags }) => (
  <div className="tags">{(tags || []).map((t) => <Link key={t} className="tag" to={`/topic/${t}`}>{TOPICS[t]?.label || t}</Link>)}</div>
);

export const Report = ({ item }) => (
  <a className="report" href={reportHref(item)} target="_blank" rel="noopener noreferrer">Report a problem</a>
);

export function StatusBadge({ rule }) {
  const ch = changeByRule[rule];
  if (!ch || ch.status === "unchanged") return null;
  return <Link className={`badge status-${ch.status}`} to={`/item/${ch.id}`}>{ch.status === "added" ? "New in 2027" : ch.status === "removed" ? "Removed" : "Changed in 2027"}</Link>;
}

export function ItemCard({ item, compact }) {
  const isQa = item.type === "qa";
  const to = pathFor(item);
  return (
    <article className={`card type-${item.type}`}>
      <div className="card-head">
        <span className={`badge type-${item.type}`}>{TYPES[item.type]}</span>
        {item.type === "rule" && <StatusBadge rule={item.id} />}
        {item.vehicle !== "team" && item.type !== "section" && <span className="badge vehicle">{item.vehicle === "float" ? "Float" : "ROV"}</span>}
      </div>
      <h3 className="card-title">
        {item.type === "section" ? <span>{item.title}</span> : <Link to={to}>{item.title}</Link>}
      </h3>
      <p className="answer">{compact && !isQa ? snippet(item.text, 240) : item.text}</p>
      <Cites cite={item.cite} max={2} />
      {!compact && <Tags tags={item.tags} />}
      {item.type !== "section" && <Report item={item} />}
    </article>
  );
}

export function PageTitle({ title, sub }) {
  return (<header className="page-title"><h1>{title}</h1>{sub ? <p className="sub">{sub}</p> : null}</header>);
}

export function Table({ columns, rows }) {
  return (
    <div className="table-wrap">
      <table>
        <thead><tr>{columns.map((c) => <th key={c}>{c}</th>)}</tr></thead>
        <tbody>{rows.map((r, i) => <tr key={i}>{r.map((v, j) => <td key={j}>{v}</td>)}</tr>)}</tbody>
      </table>
    </div>
  );
}
