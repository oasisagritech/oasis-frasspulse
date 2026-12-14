// FrassPulse: holder that keeps the temperature probe at a set depth and the gas sensor above the surface
// CAD drafted. Rendered to STL; not sliced or printed. Check every dimension against the real part first.
probe_d = 6;      // mm, probe stem diameter (measure yours)
depth = 150;      // mm, probe length below the lid
lid_t = 4;
module holder() {
  difference() {
    union() {
      cylinder(d=40, h=lid_t, $fn=64);
      translate([0,0,lid_t]) cylinder(d=probe_d+6, h=20, $fn=48);
    }
    translate([0,0,-1]) cylinder(d=probe_d+0.3, h=lid_t+22, $fn=48);
  }
}
holder();
