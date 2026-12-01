import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useParams, useSearchParams } from "react-router-dom";
import data from "./data/data.json";
import { citeFull, citeShort, citeHref } from "./lib.js";
import { PageTitle } from "./components.jsx";

const decks = data.decks;
const count = (d) => d.slides.reduce((n, s) => n + 1 + (s.down?.length || 0), 0);

export function SlidesIndex() {
  return (
    <>
      <PageTitle title="Slides" sub="Short decks for the class. Arrow keys move around, the down arrow opens detail, N shows notes, F goes full screen." />
      <div className="grid">
        {decks.map((d) => (
          <Link key={d.id} className="tile" to={`/slides/${d.id}`}>
            <strong>{d.title}</strong><span>{d.description}</span><em>{d.slides.length} slides, {count(d) - d.slides.length} detail slides</em>
          </Link>
        ))}
      </div>
      <p className="small">Each slide names the manual page to read. The manual is the authority. Add <code>?outline=1</code> to a deck's address, or press O, for a printable outline with the speaker notes.</p>
    </>
  );
}

function Bullet({ b }) {
  if (typeof b === "string") return <li>{b}</li>;
  return <li><Link to={b.to}>{b.text}</Link></li>;
}
function SlideBody({ s }) {
  return (
    <div className={`slide kind-${s.kind}`}>
      <h2 className="s-title">{s.title}</h2>
      {s.sub && <p className="s-sub">{s.sub}</p>}
      {s.bullets && <ul className="s-bullets">{s.bullets.map((b, i) => <Bullet key={i} b={b} />)}</ul>}
      {s.rows && (
        <table className="s-rows">
          <thead><tr><th></th><th>2026</th><th>2027</th></tr></thead>
          <tbody>{s.rows.map((r, i) => <tr key={i}><th scope="row">{r[0]}</th><td>{r[1]}</td><td>{r[2]}</td></tr>)}</tbody>
        </table>
      )}
    </div>
  );
}
function SlideCites({ cite, full }) {
  return (
    <div className="s-cites" aria-label="Citations">
      {cite.map((c, i) => {
        const href = citeHref(c);
        const text = full ? citeFull(c) : citeShort(c);
        return href ? <a key={i} className="cite" href={href} target="_blank" rel="noopener noreferrer" title={citeFull(c)}>{text}</a> : <span key={i} className="cite" title={citeFull(c)}>{text}</span>;
      })}
    </div>
  );
}

function Outline({ deck }) {
  return (
    <div className="outline">
      <p className="crumbs no-print"><Link to="/slides">Slides</Link> / <Link to={`/slides/${deck.id}`}>{deck.title}</Link> / Outline</p>
      <h1>{deck.title}: outline</h1>
      <p className="small">Speaker notes and the page to check for each slide. Indented cards are detail slides reached with the down arrow. <button className="btn no-print" onClick={() => window.print()}>Print</button></p>
      {deck.slides.flatMap((s, i) => [[s, `${i + 1}`, false], ...(s.down || []).map((d, j) => [d, `${i + 1}.${j + 1}`, true])]).map(([s, num, nested]) => (
        <section key={s.id} className={`o-slide ${nested ? "nested" : ""}`}>
          <h2>{num}. {s.title}</h2>
          {s.sub && <p className="small">{s.sub}</p>}
          {s.bullets && <ul>{s.bullets.map((b, i) => <li key={i}>{typeof b === "string" ? b : b.text}</li>)}</ul>}
          {s.rows && <table><thead><tr><th></th><th>2026</th><th>2027</th></tr></thead><tbody>{s.rows.map((r, i) => <tr key={i}><th scope="row">{r[0]}</th><td>{r[1]}</td><td>{r[2]}</td></tr>)}</tbody></table>}
          {s.notes && <p className="o-notes">{s.notes.split("\n").map((l, i) => <span key={i}>{l}<br /></span>)}</p>}
          <SlideCites cite={s.cite} full />
        </section>
      ))}
    </div>
  );
}

export function DeckPage() {
  const { deck: id } = useParams();
  const deck = decks.find((d) => d.id === id);
  const [sp, setSp] = useSearchParams();
  const [notes, setNotes] = useState(false);
  const [aspect, setAspect] = useState("16:9");
  const [full, setFull] = useState(false);
  const wrap = useRef(null);
  const outline = sp.get("outline") === "1";
  const n = deck ? deck.slides.length : 0;
  const slideNo = Math.min(Math.max(parseInt(sp.get("slide") || "1", 10) || 1, 1), Math.max(n, 1));
  const main = deck?.slides[slideNo - 1];
  const extra = Math.min(Math.max(parseInt(sp.get("extra") || "0", 10) || 0, 0), main?.down?.length || 0);
  const current = extra > 0 ? main.down[extra - 1] : main;
  const go = useCallback((s, e = 0) => { const q = new URLSearchParams(sp); q.set("slide", String(s)); if (e) q.set("extra", String(e)); else q.delete("extra"); setSp(q, { replace: true }); }, [sp, setSp]);
  const setOutline = (on) => { const q = new URLSearchParams(sp); if (on) q.set("outline", "1"); else q.delete("outline"); setSp(q, { replace: true }); };
  const next = () => slideNo < n && go(slideNo + 1);
  const prev = () => slideNo > 1 && go(slideNo - 1);
  const down = () => main?.down && extra < main.down.length && go(slideNo, extra + 1);
  const up = () => (extra > 0 ? go(slideNo, extra - 1) : null);
  const toggleFull = () => { if (document.fullscreenElement) document.exitFullscreen?.(); else wrap.current?.requestFullscreen?.(); };

  useEffect(() => {
    const onFs = () => setFull(!!document.fullscreenElement);
    document.addEventListener("fullscreenchange", onFs);
    return () => document.removeEventListener("fullscreenchange", onFs);
  }, []);
  useEffect(() => {
    if (!deck) return;
    const onKey = (e) => {
      if (/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName) || e.metaKey || e.ctrlKey || e.altKey) return;
      if (outline) { if (e.key === "Escape") setOutline(false); return; }
      const k = e.key;
      if (k === "ArrowRight" || k === "PageDown" || k === " ") { e.preventDefault(); next(); }
      else if (k === "ArrowLeft" || k === "PageUp") { e.preventDefault(); prev(); }
      else if (k === "ArrowDown") { e.preventDefault(); down(); }
      else if (k === "ArrowUp") { e.preventDefault(); up(); }
      else if (k === "Home") go(1);
      else if (k === "End") go(n);
      else if (k === "n" || k === "N") setNotes((v) => !v);
      else if (k === "f" || k === "F") toggleFull();
      else if (k === "a" || k === "A") setAspect((a) => (a === "16:9" ? "4:3" : "16:9"));
      else if (k === "o" || k === "O") setOutline(true);
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  });
  if (!deck) return <PageTitle title="Deck not found" sub="Choose a deck on the Slides page." />;
  if (outline) return <Outline deck={deck} />;
  const ratio = aspect === "16:9" ? "16 / 9" : "4 / 3";
  const hasDown = !!main.down?.length;
  return (
    <div ref={wrap} className={`deck ${full ? "is-full" : ""}`}>
      {!full && <p className="crumbs"><Link to="/slides">Slides</Link> / {deck.title}</p>}
      <div className="stage-row">
        <div className="stage" style={{ "--ratio": ratio }}>
          <SlideBody s={current} />
          <SlideCites cite={current.cite} />
          {extra > 0 && <span className="s-badge">Detail {extra} of {main.down.length}</span>}
          {hasDown && extra === 0 && <button className="s-more" onClick={down}>Detail ({main.down.length}) ↓</button>}
        </div>
        {notes && (
          <aside className="notes-panel" aria-label="Speaker notes">
            <h3>Notes</h3>
            <p>{(current.notes || "No notes for this slide.").split("\n").map((l, i) => <span key={i}>{l}<br /></span>)}</p>
            <h3>Read in the manual</h3>
            <ul>{current.cite.map((c, i) => <li key={i}>{citeFull(c)}</li>)}</ul>
          </aside>
        )}
      </div>
      <div className="deck-bar" role="toolbar" aria-label="Deck controls">
        <button className="btn" onClick={prev} disabled={slideNo === 1}>← Back</button>
        <span className="pos" aria-live="polite">Slide {slideNo} of {n}{extra > 0 ? `, detail ${extra}` : ""}</span>
        <button className="btn" onClick={next} disabled={slideNo === n}>Next →</button>
        {hasDown && <><button className="btn" onClick={up} disabled={extra === 0}>↑ Up</button><button className="btn" onClick={down} disabled={extra >= main.down.length}>↓ Detail</button></>}
        <span className="grow" />
        <button className={`btn ${notes ? "on" : ""}`} onClick={() => setNotes(!notes)} aria-pressed={notes}>Notes (N)</button>
        <button className="btn" onClick={() => setAspect(aspect === "16:9" ? "4:3" : "16:9")}>{aspect === "16:9" ? "4:3" : "16:9"} (A)</button>
        <button className="btn" onClick={toggleFull}>{full ? "Exit full screen" : "Full screen (F)"}</button>
        <button className="btn" onClick={() => setOutline(true)}>Outline (O)</button>
      </div>
      <p className="small no-print deck-hint">Keys: ← → slides, ↓ ↑ detail, N notes, A shape, F full screen, O outline.</p>
    </div>
  );
}
