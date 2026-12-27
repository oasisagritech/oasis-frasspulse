// FrassPulse: holder that keeps the temperature probe at a set depth and the gas sensor above the surface
// CAD drafted. Rendered to STL; not sliced or printed. Check every dimension against the real part first.
// Revision 3 (2026-12-18): 2.4 mm flange stiffened by four gussets that blend into the tube;
// chamfered edges. Same bore, flange diameter, overall height and a closed (solid) flange.

// ---------- material profile: https://oasisagritech.org/designs/print-guide/ ----------
// Starting values, not print-tested. Export mating parts with the same profile.
material_profile = "PLA_BENCH";  // "PLA_BENCH" (geometry as drawn) | "PETG_FIELD" | "ASA_FIELD"
shrink_comp = -1;                // added size in percent; -1 = profile value (ASA 0.3, others 0)
fit_clearance = -1;              // added radial clearance in mm on sliding and snap fits; -1 = profile value
mat_shrink = shrink_comp >= 0 ? shrink_comp : material_profile == "ASA_FIELD" ? 0.3 : 0;
mat_fit = fit_clearance >= 0 ? fit_clearance : material_profile == "ASA_FIELD" ? 0.2 : material_profile == "PETG_FIELD" ? 0.1 : 0;
assert(material_profile == "PLA_BENCH" || material_profile == "PETG_FIELD" || material_profile == "ASA_FIELD", "unknown material_profile");
module mat_scale() { scale((1 + mat_shrink / 100) * [1, 1, 1]) children(); }
probe_d = 6;      // mm, probe stem diameter (measure yours)
depth = 150;      // mm, probe length below the lid
lid_t = 4;        // tube starts here, as before
plate_t = 2.4;    // flange web
eps = 0.05;
module holder() {
  tube_d = probe_d + 6;
  top = lid_t + 20;
  difference() {
    union() {
      // flange web: 0.6 mm chamfer on the bed edge, softened top edge
      cylinder(d1=40-1.2, d2=40, h=0.6+eps, $fn=96);
      translate([0,0,0.6]) cylinder(d=40, h=plate_t-1.2+eps, $fn=96);
      translate([0,0,plate_t-0.6]) cylinder(d1=40, d2=40-1.2, h=0.6, $fn=96);
      // tube with a fillet into the flange and a chamfered top
      cylinder(d=tube_d, h=top-0.6, $fn=48);
      translate([0,0,top-0.6-eps]) cylinder(d1=tube_d, d2=tube_d-1.2, h=0.6+eps, $fn=48);
      translate([0,0,plate_t-eps]) cylinder(d1=tube_d+6, d2=tube_d, h=3+eps, $fn=48);
      // four gussets from the tube out to near the edge, rounded tops
      for (a=[45:90:315]) rotate([0,0,a]) hull() {
        translate([tube_d/2-1, 0, plate_t-eps]) cylinder(d=2.4, h=10, $fn=16);
        translate([40/2-3, 0, plate_t-eps]) cylinder(d=2.4, h=0.6, $fn=16);
      }
    }
    translate([0,0,-1]) cylinder(d=probe_d+0.3+2*mat_fit, h=lid_t+22, $fn=48);
  }
}
// Sensor hood (added 2026-12-22) for the DFRobot SEN0469 ammonia sensor: board 37 x 32 mm, holes 30 x 25 mm
// (maker's drawing). It screws over a 30 mm hole in the bin lid; the sensor faces down into the bin air.
// The height of the sensor cell is not on the drawing: 25 mm is allowed, measure yours.
in_x = 42; in_y = 37; wall = 2.4; post_h = 6; board_t = 1.6; cell = 25;
hood_h = wall + post_h + board_t + cell;
module hood() {      // as mounted: open end at z = 0
  ox = in_x + 2*wall; oy = in_y + 2*wall;
  difference() {
    union() {
      translate([-ox/2, -oy/2, 0]) cube([ox, oy, hood_h]);
      for (s = [-1, 1]) scale([s, 1, 1]) translate([ox/2 - eps, 0, 0]) difference() {   // screw ears, sloped on top
        translate([0, 7, 0]) rotate([90, 0, 0]) linear_extrude(height = 14) polygon([[0, 0], [12, 0], [12, 3], [0, 15]]);
        translate([7, 0, -1]) cylinder(d = 4.5, h = 20, $fn = 24);
      }
    }
    translate([-in_x/2, -in_y/2, -1]) cube([in_x, in_y, hood_h - wall + 1]);
    for (x = [-12, 0, 12], s = [-1, 1]) translate([x - 1.5, s*(oy/2) - 5, 4]) cube([3, 10, 16]);   // vents
    translate([-ox/2 - 1, -7, hood_h - wall - post_h - 4]) cube([wall + 2, 14, 4]);                 // cable slot
  }
  for (x = [-15, 15], y = [-12.5, 12.5]) translate([x, y, hood_h - wall - post_h]) difference() {
    cylinder(d = 7, h = post_h + eps, $fn = 32);
    translate([0, 0, -1]) cylinder(d = 2.6, h = post_h, $fn = 24);
  }
}
part = "all";  // "all", "holder" or "hood"
mat_scale() if (part == "holder") holder();
mat_scale() if (part == "hood") translate([0, 0, hood_h]) rotate([180, 0, 0]) hood();   // printed top-down
mat_scale() if (part == "all") { holder(); translate([55, 0, hood_h]) rotate([180, 0, 0]) hood(); }
