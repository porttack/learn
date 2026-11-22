import { mountGenerator } from "./generator-shell.js";
import { playerBoardsHtml } from "./battleship-render.js";
import { LEVELS, placeValues, generateFleet } from "./battleship.js";

const root = document.querySelector(".puzzle-generator");

function referenceCardHtml(level) {
  const L = LEVELS[level];
  if (L.hex) {
    const digits = Array.from({ length: 16 }, (_, i) => i);
    return `<h2>Reference</h2>
      <p>Every label on this board is a single hex digit, standing for a number from 0 to 15.</p>
      <table class="battleship-ref">
        <tr><th>Hex</th>${digits.map((n) => `<td>${n.toString(16).toUpperCase()}</td>`).join("")}</tr>
        <tr><th>Decimal</th>${digits.map((n) => `<td>${n}</td>`).join("")}</tr>
      </table>`;
  }
  const values = placeValues(level);
  return `<h2>Reference</h2>
    <p>Every label is a ${L.bits}-bit binary number. Add up the place value under every 1 digit to get its decimal row or column number.</p>
    <table class="battleship-ref">
      <tr><th>Place value</th>${values.map((v) => `<td>${v}</td>`).join("")}</tr>
    </table>`;
}

mountGenerator({
  root,
  options: [
    {
      name: "level",
      label: "Level",
      default: "easy",
      choices: Object.entries(LEVELS).map(([k, v]) => [k, v.label]),
    },
  ],
  // Double-sided by default: with Sets per student left alone, most
  // students get a second independent board on the back, ready for a
  // rematch with no reprint.
  defaultPer: 2,
  render(rng, opts, seed) {
    // One independent fleet per page. Nothing pairs it with anyone else's
    // board: hand any two different printed pages to a pair and they can
    // play, so a class set is just "Copies" set to the number of students,
    // not the number of pairs.
    const fleet = generateFleet(rng, opts.level);
    const qroot = root.querySelector(".puzzle-questions");
    // idPrefix must be unique per board, not just per render() call: a class
    // set keeps the last-drawn board around as a hidden .class-set-original
    // (see _generator.scss), and a browser won't paint fill="url(#id)" when
    // the winning element lives inside a display:none ancestor. A shared
    // "gen" prefix made every visible board's hatch pattern resolve to that
    // hidden original's <pattern>, so every "My ships" grid rendered blank.
    qroot.innerHTML = `<div class="name-line" aria-hidden="true"><span>Name <i></i></span><span>Date <i></i></span><span>Period <i></i></span><img class="name-line-logo" src="/assets/img/unplugged/apple-touch-icon.png" alt=""></div>
      ${playerBoardsHtml(fleet.level, fleet.ships, `gen-${seed}`)}`;
    const kroot = root.querySelector(".puzzle-key");
    if (kroot) kroot.innerHTML = referenceCardHtml(fleet.level);
  },
});
