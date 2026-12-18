// FrassPulse: holder that keeps the temperature probe at a set depth and the gas sensor above the surface
// CAD drafted. Rendered to STL; not sliced or printed. Check every dimension against the real part first.
// Revision 3 (2026-12-18): 2.4 mm flange stiffened by four gussets that blend into the tube;
// chamfered edges. Same bore, flange diameter, overall height and a closed (solid) flange.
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
    translate([0,0,-1]) cylinder(d=probe_d+0.3, h=lid_t+22, $fn=48);
  }
}
holder();
