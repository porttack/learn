// Worm gear generator: numbers and OpenSCAD code. No DOM, so node can test it
// (node tools/test_wormgen.mjs). Used by /3d/wormgen/.
//
// Vocabulary: module m is the axial module of the worm and the transverse module of the
// wheel (the two must match). The worm's pitch diameter is chosen freely (worm_d); the
// lead angle follows from it. The wheel is a helical gear (helix angle = the lead angle)
// that can be throated, so it wraps around the worm.

export const DEFAULTS = {
  m: 1.5, starts: 1, wheel_teeth: 30, worm_d: 15, pressure_angle: 20,
  worm_len: 32, wheel_width: 8, worm_bore: 5, wheel_bore: 5,
  hub_d: 0, hub_len: 0, flange_d: 0, flange_h: 1.2, backlash: 0.15, right_hand: true, throat: true, part: "assembly",
};

const rad = (d) => (d * Math.PI) / 180, deg = (r) => (r * 180) / Math.PI;

export function derive(p) {
  const px = Math.PI * p.m, lead = p.starts * px;
  const r1 = p.worm_d / 2, r2 = (p.m * p.wheel_teeth) / 2, a = r1 + r2;
  const lead_angle = deg(Math.atan(lead / (Math.PI * p.worm_d)));
  const rho = r1 - p.m;                                   // throat circle (worm root plus clearance)
  const mu = 0.15;                                        // sliding friction, plastic on plastic
  const eta = Math.tan(rad(lead_angle)) / Math.tan(rad(lead_angle) + Math.atan(mu / Math.cos(rad(p.pressure_angle))));
  const warnings = [];
  const r_out = p.throat && p.wheel_width / 2 < rho ? a - Math.sqrt(rho * rho - p.wheel_width * p.wheel_width / 4) : r2 + p.m;
  const r_wheel_max = Math.max(r_out, r2 + p.m);
  const foot_room = 2 * (a - Math.sqrt(Math.max(0, r_wheel_max * r_wheel_max - p.worm_len * p.worm_len / 4))) - 0.6;
  const fd = p.flange_d > 0 ? p.flange_d : Math.min(p.worm_d + 2 * p.m + 4, foot_room);
  if (!(p.m > 0 && p.wheel_teeth >= 1 && p.starts >= 1 && p.worm_d > 0)) warnings.push("Module, teeth, starts and worm diameter must all be above zero.");
  if (p.worm_d - 2.5 * p.m - p.worm_bore < 2) warnings.push("The worm's bore leaves a wall thinner than 1 mm at the bottom of the thread. Make the bore smaller or the worm diameter larger.");
  if (p.worm_d < 2 * p.m * 3) warnings.push("The worm is very thin for its tooth size. Try a worm diameter of at least 5 times the module.");
  if (p.wheel_teeth < 17 * 1) warnings.push("A wheel with fewer than about 17 teeth has undercut teeth (the root is narrower than the involute). It still turns, but the profile is approximate.");
  if (p.throat && p.wheel_width / 2 >= rho) warnings.push("The wheel is too wide for the throat. Make the face width smaller than twice " + (rho).toFixed(1) + " mm, or turn the throat off.");
  if (p.wheel_bore > 2 * (r2 - 1.25 * p.m) - 2) warnings.push("The wheel's bore is too big for its root diameter.");
  if (lead_angle > 25) warnings.push("The lead angle is steep (" + lead_angle.toFixed(0) + " degrees). Worm gears this steep are inefficient to build and the wheel gets very twisted.");
  // Printing: the worm stands upright, so the underside of its thread leans at the pressure angle
  // from flat. The wheel lies flat, so the rim of a throated wheel leans out as it rises.
  const throat_overhang = p.throat && p.wheel_width / 2 < rho ? deg(Math.atan((p.wheel_width / 2) / Math.sqrt(rho * rho - p.wheel_width * p.wheel_width / 4))) : 0;
  if (p.flange_h > 0 && fd > foot_room + 0.01) warnings.push("The foot of the worm would hit the wheel. Make it smaller (at most " + foot_room.toFixed(1) + " mm), or make the worm longer.");
  else if (p.flange_h > 0 && fd < p.worm_d + 2 * p.m) warnings.push("The worm is short, so its foot has to be narrower than the thread (" + fd.toFixed(1) + " mm). Make the worm longer for a foot that grips the bed better.");
  if (p.pressure_angle < 30) warnings.push("Printing hint: the underside of the worm's thread is only " + p.pressure_angle + "\u00b0 from flat, so a printer will probably need supports there. 30\u00b0 or more prints much better.");
  if (throat_overhang > 45) warnings.push("Printing hint: the wheel's curved rim leans out " + throat_overhang.toFixed(0) + "\u00b0 from straight up. Under about 45\u00b0 prints without supports. Make the wheel thinner.");
  return {
    thread_flat_angle: p.pressure_angle, throat_overhang, flange_diameter: fd,
    px, lead, r1, r2, a,
    ratio: p.wheel_teeth / p.starts, lead_angle,
    worm_tip_d: p.worm_d + 2 * p.m, worm_root_d: p.worm_d - 2.5 * p.m,
    wheel_d: 2 * r2, wheel_tip_d: 2 * (r2 + p.m), wheel_root_d: 2 * (r2 - 1.25 * p.m),
    center_distance: a, max_width: p.throat ? 2 * Math.sqrt(Math.max(0, rho * rho)) : Infinity,
    eta, self_locking: lead_angle < deg(Math.atan(mu / Math.cos(rad(p.pressure_angle)))),
    warnings,
  };
}

const num = (v) => String(+Number(v).toFixed(4));

export function buildScad(p, part) {
  const q = { ...DEFAULTS, ...p };
  if (part) q.part = part;
  const head = `// Worm gear set, made at https://learn.porttack.com/3d/wormgen/
// Open this in OpenSCAD, or paste it into https://learn.porttack.com/openscad/
// Change the numbers in the first block. Everything else is worked out from them.

// ---- Your numbers (millimeters, degrees) ----
m = ${num(q.m)};                  // module: tooth size. The worm and the wheel MUST use the same one.
starts = ${q.starts};                 // threads on the worm. 1 gives the biggest ratio.
wheel_teeth = ${q.wheel_teeth};          // teeth on the wheel. Ratio = wheel_teeth / starts.
worm_d = ${num(q.worm_d)};              // worm pitch diameter (the middle of the thread's height)
pressure_angle = ${num(q.pressure_angle)};      // 20 is standard. 14.5 is old, 25 is strong.
worm_len = ${num(q.worm_len)};            // length of the threaded part of the worm
wheel_width = ${num(q.wheel_width)};          // thickness of the wheel (its face width)
worm_bore = ${num(q.worm_bore)};            // hole through the worm for its shaft
wheel_bore = ${num(q.wheel_bore)};           // hole through the wheel for its shaft
hub_d = ${num(q.hub_d)};                 // wheel hub diameter (0 = no hub)
hub_len = ${num(q.hub_len)};                // wheel hub length, sticking out of the top
flange_h = ${num(q.flange_h)};              // thickness of the flat disk at the worm's foot that grips the bed (0 = none)
flange_d = ${num(q.flange_d)};                // its diameter (0 = automatic: a little wider than the thread, but clear of the wheel)
backlash = ${num(q.backlash)};            // extra gap between teeth. 0.1 to 0.3 suits a 3D printer.
right_hand = ${q.right_hand ? "true" : "false"};         // worm and wheel always share a hand
throat = ${q.throat ? "true" : "false"};             // true: the wheel's rim curves around the worm
part = "${q.part}";           // "assembly", "worm", "wheel", "print" (both, as printed), "worm_print" or "wheel_print"
`;
  return head + LIBRARY;
}

const LIBRARY = `
// ---- Worked out from the numbers above ----
px = PI * m;                          // distance between threads along the worm
lead = starts * px;                   // how far the worm advances in one turn
r1 = worm_d / 2;                      // worm pitch radius
r2 = m * wheel_teeth / 2;             // wheel pitch radius
a = r1 + r2;                          // distance between the two axles
lead_angle = atan(lead / (PI * worm_d));
echo(ratio = wheel_teeth / starts, lead_angle = lead_angle, axle_distance = a);

// ---- The worm ----
// Seen from the end, a worm is a spiral: the radius at each angle is the height of the
// thread at that point along the axle. Twisting that shape as it is extruded makes the thread.
function clampv(x, lo, hi) = min(hi, max(lo, x));
rtip1 = r1 + m;
rroot1 = r1 - 1.25 * m;
hw0 = px / 4 - backlash / 2;                       // half the thread thickness at the pitch line
function wr(u) = clampv(r1 + (hw0 - abs(u)) / tan(pressure_angle), rroot1, rtip1);
uT = max(0.01, hw0 - m * tan(pressure_angle));     // half the flat on top of a thread
uR = hw0 + 1.25 * m * tan(pressure_angle);         // half the width at the bottom
B = [-px / 2, -uR, -uT, uT, uR, px / 2];
us = [for (i = [0 : 4]) let (n = (i == 1 || i == 3) ? 6 : 1)
        for (j = [0 : n - 1]) B[i] + (B[i + 1] - B[i]) * j / n];
worm_pts = [for (k = [0 : starts - 1]) for (u = us)
        let (t = (u + k * px) / lead * 360, r = wr(u)) [r * cos(t), r * sin(t)]];

module worm_rh() {
    twist = -360 * worm_len / lead;
    difference() {
        union() {
            // The turn by half the twist puts the middle slice at angle 0, whatever the length.
            rotate(twist / 2)
                linear_extrude(height = worm_len, center = true, twist = twist,
                               slices = max(2, ceil(abs(twist) / 5)), convexity = 10)
                    polygon(worm_pts);
            // The foot: a flat disk that sticks to the bed and holds the worm upright while it prints.
            if (flange_h > 0)
                translate([0, 0, -worm_len / 2 - flange_h]) cylinder(d = fd, h = flange_h + 0.01, $fn = 96);
        }
        cylinder(d = worm_bore, h = worm_len + 2 * flange_h + 2, center = true, $fn = 48);
    }
}
module worm() { if (right_hand) worm_rh(); else mirror([1, 0, 0]) worm_rh(); }

// ---- The wheel: an involute helical gear, optionally throated ----
function inv(x) = tan(x) * 180 / PI - x;
rb = r2 * cos(pressure_angle);
rf = r2 - 1.25 * m;
rho = r1 - m;                                      // the throat curves around the worm's roots
r_out = throat ? a - sqrt(max(0, rho * rho - wheel_width * wheel_width / 4)) : r2 + m;
// The foot must clear the wheel: the wheel's edge passes the worm at the foot's end of the thread.
r_wheel_max = max(r_out, r2 + m);
foot_room = 2 * (a - sqrt(max(0, r_wheel_max * r_wheel_max - worm_len * worm_len / 4))) - 0.6;
fd = flange_d > 0 ? flange_d : min(worm_d + 2 * m + 4, foot_room);
function phi(r) = acos(min(1, rb / r));
function psi(r) = 90 / wheel_teeth + inv(pressure_angle) - inv(phi(r));   // half the tooth's angle at radius r
r0 = max(rb, rf);
nr = 14;
rs = [for (i = [0 : nr]) let (r = r0 + (r_out - r0) * i / nr) if (psi(r) > 0.3) r];
rads = concat(rf < r0 - 0.001 ? [rf] : [], rs);
function ang(r) = psi(max(r, r0));
tooth = concat(
    [for (r = rads) [r * cos(-ang(r)), r * sin(-ang(r))]],
    [for (i = [len(rads) - 1 : -1 : 0]) let (r = rads[i]) [r * cos(ang(r)), r * sin(ang(r))]]);

module gear2d() {
    union() {
        circle(r = rf + 0.001, $fn = max(48, wheel_teeth * 6));
        for (i = [0 : wheel_teeth - 1]) rotate(i * 360 / wheel_teeth) polygon(tooth);
    }
}
module wheel_rh() {
    tw = deg_tw();
    difference() {
        union() {
            difference() {
                rotate(-tw / 2)
                    linear_extrude(height = wheel_width, center = true, twist = -tw,
                                   slices = max(2, ceil(tw / 2)), convexity = 10) gear2d();
                if (throat) rotate_extrude($fn = 120) translate([a, 0]) circle(r = rho, $fn = 64);
            }
            if (hub_d > 0 && hub_len > 0)
                translate([0, 0, wheel_width / 2 - 0.01]) cylinder(d = hub_d, h = hub_len + 0.01, $fn = 64);
        }
        cylinder(d = wheel_bore, h = wheel_width + hub_len + 4, center = true, $fn = 48);
    }
}
// The teeth lean at the worm's lead angle, so the twist over the width is this many degrees.
function deg_tw() = wheel_width * tan(lead_angle) / r2 * 180 / PI;
module wheel() { if (right_hand) wheel_rh(); else mirror([0, 1, 0]) wheel_rh(); }   // tooth 0 stays on the X axis

// ---- Put them together ----
// The wheel lies flat and the worm lies along the Y axis beside it. In OpenSCAD, press
// View > Animate (set FPS 10 and Steps 60) to watch the worm turn the wheel.
module assembly() {
    turn = $t * 360;                                       // one turn of the worm
    // A worm with an even number of starts, or a left hand one, shows a tooth, not a gap,
    // to the wheel's tooth 0, so the wheel is turned half a tooth.
    phase = (starts % 2 == 0 || !right_hand) ? 180 / wheel_teeth : 0;
    dir = right_hand ? 1 : -1;
    rotate(phase + dir * turn * starts / wheel_teeth) wheel();
    translate([a, 0, 0]) rotate([90, 0, 0]) rotate(turn) worm();
}
// Printing: the wheel lies flat (hub up) and the worm stands on its foot. Each part sits on z = 0.
module wheel_print() { translate([0, 0, wheel_width / 2]) wheel(); }
module worm_print() { translate([0, 0, worm_len / 2 + flange_h]) worm(); }
module print_layout() {
    wheel_print();
    translate([max(r_out, r2 + m) + max(fd, worm_d + 2 * m) / 2 + 6, 0, 0]) worm_print();
}

if (part == "worm") worm();
else if (part == "wheel") wheel();
else if (part == "print") print_layout();
else if (part == "worm_print") worm_print();
else if (part == "wheel_print") wheel_print();
else assembly();
`;
