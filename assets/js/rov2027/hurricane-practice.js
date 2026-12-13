// Page module for /rov2027/hurricane-practice/: the "New set" toolbar (shared with the
// unplugged generators) around the hurricane practice sets.
import { mountGenerator } from "../unplugged/generator-shell.js";
import { generateSet, REGIONS, REGION_IDS } from "./hurricane-gen.js";
import { renderSet } from "./hurricane-render.js";

if (new URLSearchParams(location.search).get("key")) document.documentElement.classList.add("show-key");

const root = document.querySelector(".puzzle-generator");
mountGenerator({
  root,
  options: [
    {
      name: "region",
      label: "Where in the world",
      default: "hawaii",
      choices: [
        ["any", "A different place each time"],
        ...REGION_IDS.map((id) => [id, `${REGIONS[id].label} (${REGIONS[id].type})`]),
      ],
    },
    {
      name: "mode",
      label: "Practice",
      default: "full",
      choices: [
        ["full", "A whole storm, step by step"],
        ["eye", "Read the eye (three maps)"],
        ["plot", "Plot the track"],
        ["predict", "Categories and a prediction"],
        ["convert", "Minutes and decimals"],
      ],
    },
    {
      name: "precision",
      label: "Positions",
      default: "1",
      choices: [
        ["1", "Any minute (like the competition)"],
        ["10", "Nearest 10 minutes (easier)"],
      ],
    },
  ],
  render(rng, opts) {
    const set = generateSet(rng, { region: opts.region, mode: opts.mode, precision: opts.precision });
    renderSet(set, root.querySelector(".puzzle-questions"), root.querySelector(".puzzle-key"), { land: window.LAND });
  },
});
