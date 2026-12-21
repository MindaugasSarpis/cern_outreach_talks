// The dipole scene behind DipoleScene.vue: how the LHC's main dipoles steer
// two beams. Framework-free: it needs only three, a canvas and the element
// whose size it follows.
//
//   const scene = createDipoleScene(canvas, container, { onLost })
//   scene.setPaused(false) · scene.restart() · scene.dispose()
//
// What is drawn, and what each thing is:
//   cut face     one "two-in-one" dipole, cut across: the blue vacuum vessel
//                (914 mm), the thermal shield, the cold mass with its iron
//                yoke (the hole above the middle carries the 1.9 K helium),
//                the steel collars, and in each of the two apertures, 194 mm
//                apart, the niobium-titanium coil (six blocks of cable a
//                quadrant, the turns drawn) around a 50 mm beam pipe
//   blue lines   the magnetic field in the plane of the cut, traced from the
//                coil blocks' currents with the yoke closing the flux: up in
//                one aperture, down in the other; the dashes run along it
//   glows        proton bunches, 7.5 m apart: towards the camera in one pipe,
//                away in the other; each lights the pipe's wall as it passes
//   blue tubes   the other dipoles, 15 m each, end to end; 1232 of them close
//                a circle of 2.9 km radius (the bending radius: the real ring
//                adds straight sections and other magnets to reach 27 km)
//   two lines    the two beams inside the magnets, seen through the steel once
//                the camera is far; the trains of bunches run opposite ways
//
// Everything is authored in the ring's own coordinates (x outwards, y up, s
// along the beam, metres, s = 0 at the cut) and bent onto the circle in the
// vertex shader, so the pipes curve as the real ones do: 36 mm sideways over
// one magnet. Far away, a tube thinner than a few pixels is drawn a few pixels
// wide and the beams a few pixels apart; near, every size is the real one.
//
// The story runs on its own clock (restart() puts it back to 0): the cut face,
// the field by 4 s, bunches from 3 s, then one move up and back, the magnet as
// a tube by 19 s, its neighbours by 23 s, the arc from above by 30 s; after
// CAM.T the camera only sways.
import * as THREE from 'three'

const TAU = Math.PI * 2
const rad = (deg) => deg * Math.PI / 180

// ---- the machine (metres) -------------------------------------------------------------------
const N_DIP = 1232, PITCH = 15
const R_RING = N_DIP * PITCH / TAU          // 2941 m
const AP = 0.097                            // an aperture's centre from the magnet's axis
const R_VES = 0.457, R_VES_IN = 0.445       // vacuum vessel
const R_SH0 = 0.372, R_SH1 = 0.377          // thermal shield
const R_CM = 0.285, R_YOKE = 0.275          // cold mass: its shell, the yoke inside
const COLLAR = 0.100                        // the collars: a stadium round both apertures
const R_COL = 0.0605                        // the collars' hole round a coil
const R_COIL0 = 0.028, R_COIL1 = 0.0434, R_COIL2 = 0.0439, R_COIL3 = 0.0593   // inner and outer layer
const R_BORE = 0.025, R_TUBE = 0.0265       // the beam pipe (cold bore tube)
const HX_Y = 0.18, HX_R0 = 0.027, HX_R1 = 0.030   // the heat exchanger tube
const VES_END = 0.4                         // a vessel ends this far from its slot's end; a sleeve covers the join
const R_SLEEVE = 0.468
const HERO_LEN = PITCH - VES_END            // the cut magnet: from s = -14.6 to the cut at 0
const BORE_LEN = 46                         // the pipes run on through the next magnets
// a coil quadrant, degrees from the midplane: [from, to, turns]
const INNER = [[0.4, 18, 5], [21, 38.6, 5], [47, 57.6, 3], [65, 72, 2]]
const OUTER = [[0.5, 31.5, 16], [35, 52.5, 9]]
const BUNCH_GAP = 7.5                       // 25 ns

// ---- the story ------------------------------------------------------------------------------
const CAM = {
  fov: 34,
  d0: 1.31, d1: 1500,                       // from the look-at point: start (the frame is 0.8 m high there) and end
  T: 36, a: 2.6, b: 2.0,                    // the move's length and its easing: slow out, slower in
  el: rad(40),                              // above the ring's plane, at the end
  az1: rad(34), az2: rad(15),               // round to the outside of the ring: mid-move, and at the end
  sEnd: 560,                                // the look-at point ends this far along the ring, ahead of the cut
  shift0: 0.07, shift1: -0.02,              // the picture stands left of the middle by this share of the width
}
const V0 = 5                                // bunches, m/s at the start; faster as the view widens
const T_FIELD = 1.4
const REVEAL = { from: 21, rate: 2.2 }      // neighbours appear once the camera is this far, then this many metres a metre
const MAX_DT = 0.1

const fl = (x) => (Number.isInteger(x) ? x.toFixed(1) : String(x))
const DEFS = /* glsl */`
  #define R_RING ${fl(R_RING)}
  #define AP ${fl(AP)}
  #define R_VES ${fl(R_VES)}
  #define R_VES_IN ${fl(R_VES_IN)}
  #define R_SH0 ${fl(R_SH0)}
  #define R_SH1 ${fl(R_SH1)}
  #define R_CM ${fl(R_CM)}
  #define R_YOKE ${fl(R_YOKE)}
  #define COLLAR ${fl(COLLAR)}
  #define R_COL ${fl(R_COL)}
  #define R_COIL0 ${fl(R_COIL0)}
  #define R_COIL1 ${fl(R_COIL1)}
  #define R_COIL2 ${fl(R_COIL2)}
  #define R_COIL3 ${fl(R_COIL3)}
  #define R_BORE ${fl(R_BORE)}
  #define R_TUBE ${fl(R_TUBE)}
  #define HX_Y ${fl(HX_Y)}
  #define HX_R0 ${fl(HX_R0)}
  #define HX_R1 ${fl(HX_R1)}
  #define PITCH ${fl(PITCH)}
  #define BUNCH_GAP ${fl(BUNCH_GAP)}
`

// ---- shaders --------------------------------------------------------------------------------
// ring coordinates (x outwards, y up, s along) onto the circle; the cut is at the origin, the beam runs along z there
const RING = /* glsl */`
  vec3 ringPos(float s, float x, float y) {
    float a = s / R_RING, h = sin(a * .5);
    return vec3(x * cos(a) - 2. * R_RING * h * h, y, (R_RING + x) * sin(a));
  }
  vec3 ringDir(float s, vec3 n) {
    float a = s / R_RING, c = cos(a), sn = sin(a);
    return vec3(n.x * c - n.z * sn, n.y, n.x * sn + n.z * c);
  }
`
// A dark hall with four soft lamps: what the steel and the paint reflect. g: 0 matt, 1 polished.
const ENV = /* glsl */`
  const vec3 K1 = vec3(-.2515, .8552, .4528);    // overhead, towards the cut
  const vec3 K2 = vec3(-.3814, .3312, .8631);    // in front of the cut, upper left
  const vec3 K3 = vec3(.6992, .4195, -.5793);    // a cool rim from beyond
  const vec3 K4 = vec3(.1501, .8004, -.5803);    // overhead, beyond
  vec3 env(vec3 r, float g) {
    float e = exp2(mix(1.6, 7.5, g)), k = .30 + .70 * g;
    vec3 c = vec3(.90, .95, 1.) * 1.35 * pow(max(dot(r, K1), 0.), e)
           + vec3(.85, .92, 1.) * 1.05 * pow(max(dot(r, K2), 0.), e)
           + vec3(.55, .75, 1.) * 0.85 * pow(max(dot(r, K3), 0.), e)
           + vec3(.75, .87, 1.) * 1.15 * pow(max(dot(r, K4), 0.), e);
    return c * k + vec3(.016, .023, .034) * (.6 + .4 * r.y);
  }
`
// the bunch nearest to s in the pipe on side sgn (+1: the outer pipe, its bunches run towards +s):
// d metres from it, and whether it is there (trains of 72 with gaps, as the LHC is filled)
const BUNCH = /* glsl */`
  uniform float uPhase, uAll;
  uniform vec2 uHead;
  float bunch(float s, float sgn, out float d) {
    float u = (s - sgn * uPhase) / BUNCH_GAP + .5;
    float n = floor(u);
    d = (u - n - .5) * BUNCH_GAP;
    float sc = s - d;
    float train = step(mod(n + 30., 82.), 71.5) * step(mod(n + 30., 410.), 369.5);
    float started = sgn > 0. ? step(sc, uHead.x) : step(uHead.y, sc);
    return train * max(uAll, started);
  }
`
// neighbours and the far beams appear outwards from the cut magnet
const REVEAL_FN = /* glsl */`
  uniform vec2 uRev;
  float revealed(float s) {
    float dist = s > -.5 * PITCH ? s : -PITCH - s;
    return smoothstep(0., uRev.y, uRev.x - dist);
  }
`

const SOLID_VS = /* glsl */`
  ${DEFS}
  #ifdef INSTANCED
    attribute float aS0;
  #endif
  #ifdef WALL
    attribute float aKind;
    varying float vKind;
  #endif
  uniform float uWpp, uMinPx;
  varying vec3 vN, vW, vL;
  varying float vK, vS0;
  ${RING}
  void main() {
    float s0 = 0.;
    #ifdef INSTANCED
      s0 = aS0;
    #endif
    #ifdef WALL
      vKind = aKind;
    #endif
    float s = position.z + s0;
    mat4 pv = projectionMatrix * viewMatrix;
    // a tube thinner than a few pixels is drawn that wide
    float w = (pv * vec4(ringPos(s, 0., 0.), 1.)).w;
    float k = max(1., uMinPx * uWpp * max(w, 0.) / R_VES);
    vec3 p = ringPos(s, position.x * k, position.y * k);
    vN = ringDir(s, normal); vW = p; vL = vec3(position.xy, s); vK = k; vS0 = s0;
    gl_Position = pv * vec4(p, 1.);
  }
`
// the vessel's blue paint, and the bare steel sleeve over each join
const PAINT_FS = /* glsl */`
  ${DEFS}
  uniform float uGain, uSleeve;
  varying vec3 vN, vW, vL;
  varying float vK, vS0;
  ${ENV}
  #ifdef INSTANCED
    ${REVEAL_FN}
  #endif
  float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float vnoise(vec2 p) {
    vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
    return mix(mix(hash(i), hash(i + vec2(1., 0.)), f.x), mix(hash(i + vec2(0., 1.)), hash(i + vec2(1., 1.)), f.x), f.y);
  }
  void main() {
    float a = 1.;
    #ifdef INSTANCED
      a = revealed(uSleeve > .5 ? vS0 : vL.z);
      if (a < .004) discard;
    #endif
    vec3 n = normalize(vN), v = normalize(cameraPosition - vW);
    float ndv = clamp(dot(n, v), 0., 1.), fr = pow(1. - ndv, 5.);
    float lam = max(dot(n, K1), 0.) + .40 * max(dot(n, K2), 0.) + .55 * max(dot(n, K4), 0.) + .25 * max(dot(n, K3), 0.) + .05;
    vec3 r = reflect(-v, n);
    // paint: a little uneven, as a sprayed tube is
    float m = vnoise(vec2(vL.x * 5. + vL.z * 1.7, vL.y * 5. - vL.z * 1.1)) - .5;
    vec3 paint = vec3(.026, .150, .400) * lam * (1. + .16 * m) + (.045 + .955 * fr) * env(r, .50 + .10 * m) * .75;
    vec3 steel = vec3(.030, .033, .038) * lam + (.50 + .50 * fr) * env(r, .42) * .85;
    // far away the joins are finer than a pixel
    vec3 col = mix(paint, steel, uSleeve * (1. - smoothstep(1., 2.4, vK)));
    gl_FragColor = vec4(col * uGain, a);
  }
`
// the surfaces inside the cut magnet; in a beam pipe, the light of the passing bunch
const WALL_FS = /* glsl */`
  ${DEFS}
  uniform float uGain;
  varying vec3 vN, vW, vL;
  varying float vKind;
  ${ENV}
  ${BUNCH}
  void main() {
    vec3 n = normalize(vN);
    if (!gl_FrontFacing) n = -n;
    vec3 v = normalize(cameraPosition - vW);
    float fr = pow(1. - clamp(dot(n, v), 0., 1.), 5.);
    // the hall's light comes in through the cut end only
    float lit = mix(.03, 1., exp(vL.z / 2.2));
    vec3 col = (vec3(.010, .011, .013) + (.34 + .66 * fr) * env(reflect(-v, n), .38) * .55) * lit;
    if (vKind > .5) {
      float d, sgn = vL.x > 0. ? 1. : -1.;
      float on = bunch(vL.z, sgn, d);
      col += vec3(.50, .74, 1.) * on * (.55 / pow(1. + d * d / .0064, 1.25) + .05 / (1. + d * d / .5));
    }
    gl_FragColor = vec4(col * uGain, 1.);
  }
`
// the cut: every part of the cross-section, by where the pixel is
const FACE_FS = /* glsl */`
  ${DEFS}
  uniform float uGain;
  varying vec3 vN, vW, vL;
  ${ENV}
  float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float vnoise(vec2 p) {
    vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
    return mix(mix(hash(i), hash(i + vec2(1., 0.)), f.x), mix(hash(i + vec2(0., 1.)), hash(i + vec2(1., 1.)), f.x), f.y);
  }
  // one coil layer at th degrees from the midplane: how much cable block is here, how much of the
  // collar's pole, and u, the place across the block's turns
  void layer(float th, float aa, vec4 lo, vec4 hi, vec4 nt, float top, out float cable, out float pole, out float u, out float du) {
    cable = 0.; u = .5; du = 1.;
    for (int i = 0; i < 4; i++) {
      cable += smoothstep(lo[i] - aa, lo[i] + aa, th) * (1. - smoothstep(hi[i] - aa, hi[i] + aa, th));
      if (th >= lo[i] && th <= hi[i]) { du = nt[i] / (hi[i] - lo[i]); u = (th - lo[i]) * du; }
    }
    pole = smoothstep(top - aa, top + aa, th);
  }
  void main() {
    vec2 p = vL.xy;
    float px = max(length(vec2(dFdx(p.x), dFdy(p.x))), length(vec2(dFdx(p.y), dFdy(p.y))));   // metres a pixel spans
    float rr = length(p);
    vec3 f0 = vec3(.5), diff = vec3(.03);
    float gloss = .45, dv = 1., ed = 1., tone = 1.;
    if (rr > R_VES_IN) {                                   // the vacuum vessel's wall
      f0 = vec3(.44, .47, .51); diff = vec3(.030, .032, .036); gloss = .40;
      dv = min(R_VES - rr, rr - R_VES_IN);
    } else if (rr > R_SH1) { discard; }
    else if (rr > R_SH0) {                                 // the thermal shield, aluminium
      f0 = vec3(.70, .74, .78); diff = vec3(.04); gloss = .50;
      dv = min(R_SH1 - rr, rr - R_SH0);
    } else if (rr > R_CM) { discard; }
    else if (rr > R_YOKE) {                                // the cold mass's steel shell
      f0 = vec3(.52, .55, .59); diff = vec3(.032, .034, .038); gloss = .50;
      dv = R_CM - rr; ed = rr - R_YOKE;
    } else {
      float dh = length(p - vec2(0., HX_Y));
      vec2 q = vec2(abs(p.x) - AP, p.y);
      float rq = length(q);
      float ds = length(vec2(max(abs(p.x) - AP, 0.), p.y)) - COLLAR;
      if (dh < HX_R0) { discard; }
      else if (dh < HX_R1) {                               // the heat exchanger tube
        f0 = vec3(.55, .57, .60); diff = vec3(.03); gloss = .5;
        dv = dh - HX_R0; ed = HX_R1 - dh;
      } else if (ds > 0.) {                                // the iron yoke, in two halves
        f0 = vec3(.26, .28, .31); diff = vec3(.020, .022, .026); gloss = .30;
        ed = min(min(ds, R_YOKE - rr), min(dh - HX_R1, abs(p.x) - .0007));
      } else if (rq > R_COL) {                             // the collars
        f0 = vec3(.60, .64, .69); diff = vec3(.045, .048, .054); gloss = .55;
        ed = min(-ds, rq - R_COL);
      } else if (rq > R_COIL0 && (rq < R_COIL1 || rq > R_COIL2) && rq < R_COIL3) {   // a coil layer
        float th = degrees(atan(abs(q.y), abs(q.x)));
        float aa = degrees(px / rq) * .8;
        float cable, pole, u, du, r0, r1, ns;
        if (rq > R_COIL2) {
          layer(th, aa, vec4(${fl(OUTER[0][0])}, ${fl(OUTER[1][0])}, 200., 200.), vec4(${fl(OUTER[0][1])}, ${fl(OUTER[1][1])}, 201., 201.), vec4(${fl(OUTER[0][2])}, ${fl(OUTER[1][2])}, 1., 1.), 53.6, cable, pole, u, du);
          r0 = R_COIL2; r1 = R_COIL3; ns = 18.;
        } else {
          layer(th, aa, vec4(${INNER.map((b) => fl(b[0])).join(', ')}), vec4(${INNER.map((b) => fl(b[1])).join(', ')}), vec4(${INNER.map((b) => fl(b[2])).join(', ')}), 73.2, cable, pole, u, du);
          r0 = R_COIL0; r1 = R_COIL1; ns = 14.;
        }
        // the cable's turns, and across each turn its two rows of strands
        float e = .5 - abs(fract(u) - .5), au = aa * du;
        float line = mix(1. - smoothstep(.06, .08 + au, e), .15, clamp(au * 1.6 - .1, 0., 1.));
        float vv = (rq - r0) / (r1 - r0) * ns, av = px * ns / (r1 - r0);
        float dots = mix((.5 - .5 * cos(6.2832 * vv)) * (.5 - .5 * cos(12.5664 * u)), .25, clamp(av * 1.3 - .1, 0., 1.));
        vec3 cuF = vec3(.92, .55, .36), cuD = vec3(.36, .17, .085);
        float ct = (.55 + .9 * dots) * (1. - .88 * line);
        f0 = mix(cuF * .55, cuF * ct * .62, cable); diff = mix(cuD * .30, cuD * ct, cable); gloss = mix(.5, .30, cable);
        f0 = mix(f0, vec3(.60, .64, .69), pole); diff = mix(diff, vec3(.045, .048, .054), pole); gloss = mix(gloss, .55, pole);
        tone = smoothstep(.25 - aa, .25 + aa, th);         // the midplane's insulation
        ed = min(rq - r0, r1 - rq);
      } else if (rq > R_TUBE) {        // insulation between the layers and round the coil
        f0 = vec3(.05, .04, .03); diff = vec3(.012, .009, .006); gloss = .3;
      } else if (rq > R_BORE) {                            // the beam pipe
        f0 = vec3(.58, .61, .65); diff = vec3(.035); gloss = .55;
        dv = rq - R_BORE; ed = R_TUBE - rq;
      } else { discard; }
    }
    vec3 n = normalize(vN), v = normalize(cameraPosition - vW);
    // a sawn and ground face: faint streaks, uneven from place to place
    float fine = 1. - clamp(px * 900., 0., 1.);
    float streak = (vnoise(vec2(p.x * 22., p.y * 560.)) - .5) * fine;
    float mott = vnoise(p * 46.) - .5 + (vnoise(p * 230.) - .5) * (1. - clamp(px * 400., 0., 1.));
    vec3 nb = normalize(n + vec3(.02 * mott, .11 * streak, 0.));
    float fr = pow(1. - clamp(dot(nb, v), 0., 1.), 5.);
    float lam = .9 * max(dot(n, K2), 0.) + .5 * max(dot(n, K1), 0.) + .05;
    vec3 col = diff * lam * (1. + .30 * mott) + (f0 + (1. - f0) * fr) * env(reflect(-v, nb), gloss) * (1. + .22 * mott);
    col *= tone;
    col *= mix(.20, 1., smoothstep(0., 1.5 * px, ed));     // the seam between two parts
    col *= mix(.45, 1., smoothstep(0., .0035, dv));        // an edge over a gap is in shade
    gl_FragColor = vec4(col * uGain, clamp(dv / px + .5, 0., 1.));
  }
`

// a beam: a ribbon along the ring that faces the camera
const BEAM_VS = /* glsl */`
  ${DEFS}
  uniform float uSgn, uWpp, uSepPx, uSigPx, uSig;
  varying float vS, vA;
  ${RING}
  void main() {
    float s = position.x;
    mat4 pv = projectionMatrix * viewMatrix;
    float px = uWpp * max((pv * vec4(ringPos(s, 0., 0.), 1.)).w, 0.);
    // far away the two beams stay a few pixels apart and a pixel wide
    vec3 c = ringPos(s, uSgn * max(AP, uSepPx * px), 0.);
    vec3 side = normalize(cross(ringDir(s, vec3(0., 0., 1.)), cameraPosition - c));
    float sig = max(uSig, uSigPx * px);
    vS = s; vA = position.y * 10.;
    gl_Position = pv * vec4(c + side * (position.y * 10. * sig), 1.);
  }
`
const BEAM_FS = /* glsl */`
  ${DEFS}
  uniform float uSgn, uLen, uAlpha, uGain, uMask;
  varying float vS, vA;
  ${BUNCH}
  ${REVEAL_FN}
  void main() {
    float d, on = bunch(vS, uSgn, d);
    float fw = fwidth(vS);                                  // metres of beam a pixel spans
    float len = max(uLen, .55 * fw);
    float b = on * (exp(-.5 * d * d / (len * len)) + .20 * smoothstep(.08, .8, fw));
    float a2 = vA * vA;
    vec3 col = vec3(.86, .94, 1.) * exp(-.5 * a2) + vec3(.26, .52, 1.) * .20 * exp(-.5 * a2 / 11.);
    float m = mix(1., revealed(vS), uMask);
    gl_FragColor = vec4(col * (b * uAlpha * m * uGain), 1.);
  }
`
// a field line: a ribbon in the plane of the cut
const FIELD_VS = /* glsl */`
  ${DEFS}
  attribute vec2 aN;
  attribute vec3 aT;
  uniform float uWpp, uLinePx;
  varying float vU, vA, vIn;
  ${RING}
  void main() {
    mat4 pv = projectionMatrix * viewMatrix;
    float px = uWpp * max((pv * vec4(ringPos(.004, position.x, position.y), 1.)).w, 0.);
    vec2 q = position.xy + aN * (aT.y * 2.6 * uLinePx * px);
    vU = aT.x; vA = aT.y * 2.6; vIn = aT.z;
    gl_Position = pv * vec4(ringPos(.004, q.x, q.y), 1.);
  }
`
const FIELD_FS = /* glsl */`
  uniform float uTime, uGain;
  uniform vec2 uField;
  varying float vU, vA, vIn;
  void main() {
    float f = fract(vU - uTime * 1.25);
    float dash = smoothstep(0., .78, f) * (1. - smoothstep(.82, .97, f));    // a dash brightens to its head
    float a = exp(-.5 * vA * vA) * (.30 + .70 * dash * dash);
    gl_FragColor = vec4(vec3(.48, .77, 1.) * (a * mix(uField.y * .40, uField.x, vIn) * uGain), 1.);
  }
`

// ---- helpers --------------------------------------------------------------------------------
const lerp = (a, b, k) => a + (b - a) * k
const clamp01 = (x) => Math.min(1, Math.max(0, x))
const smooth = (a, b, x) => { const k = clamp01((x - a) / (b - a)); return k * k * (3 - 2 * k) }
function ringPoint(s, out) {
  const a = s / R_RING, h = Math.sin(a / 2)
  return out.set(-2 * R_RING * h * h, 0, R_RING * Math.sin(a))
}

// an open tube along s from s0 to s1, round (x, y); kind marks a beam pipe
function tube(r, s0, s1, x, y, radial, along, kind) {
  const g = new THREE.CylinderGeometry(r, r, s1 - s0, radial, along, true)
  g.rotateX(Math.PI / 2)
  g.translate(x, y, (s0 + s1) / 2)
  g.setAttribute('aKind', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count).fill(kind), 1))
  return g
}
function merge(parts) {
  let nv = 0, ni = 0
  for (const g of parts) { nv += g.attributes.position.count; ni += g.index.count }
  const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), kind = new Float32Array(nv), idx = new Uint32Array(ni)
  let v = 0, i = 0
  for (const g of parts) {
    pos.set(g.attributes.position.array, v * 3); nor.set(g.attributes.normal.array, v * 3); kind.set(g.attributes.aKind.array, v)
    for (let j = 0; j < g.index.count; j++) idx[i + j] = g.index.array[j] + v
    v += g.attributes.position.count; i += g.index.count
    g.dispose()
  }
  const out = new THREE.BufferGeometry()
  out.setAttribute('position', new THREE.BufferAttribute(pos, 3))
  out.setAttribute('normal', new THREE.BufferAttribute(nor, 3))
  out.setAttribute('aKind', new THREE.BufferAttribute(kind, 1))
  out.setIndex(new THREE.BufferAttribute(idx, 1))
  return out
}
// one tube for every slot in list
function instancedTube(r, len, radial, along, slots) {
  const c = new THREE.CylinderGeometry(r, r, len, radial, along, true)
  c.rotateX(Math.PI / 2)
  const g = new THREE.InstancedBufferGeometry()
  g.setIndex(c.index)
  g.setAttribute('position', c.attributes.position)
  g.setAttribute('normal', c.attributes.normal)
  g.setAttribute('aS0', new THREE.InstancedBufferAttribute(new Float32Array(slots), 1))
  g.instanceCount = slots.length
  return g
}

// The field in the plane of the cut, from the coils' own currents: each cable
// block as a few line currents, and for each its mirror current in the yoke's
// outer radius, which keeps the flux inside the iron. Lines are followed from
// points across one aperture until they close; a line that stays on its own
// side has a twin in the other aperture, running the other way.
// → [{ pts: Float32Array (x, y pairs, closed), len }]
export function traceField() {
  const fil = []
  for (const ap of [1, -1]) {
    for (const [r0, r1, blocks] of [[R_COIL0, R_COIL1, INNER], [R_COIL2, R_COIL3, OUTER]]) {
      for (const [a0, a1] of blocks) {
        const na = Math.max(2, Math.round((a1 - a0) / 3))
        for (let i = 0; i < na; i++) for (let j = 0; j < 2; j++) {
          const th = rad(a0 + (i + 0.5) * (a1 - a0) / na), r = r0 + (j + 0.5) * (r1 - r0) / 2
          const w = (a1 - a0) / na * r
          for (const sx of [1, -1]) for (const sy of [1, -1]) {
            const x = ap * AP + sx * r * Math.cos(th), y = sy * r * Math.sin(th)
            const I = -ap * sx * w                     // the outer aperture's field points up, the inner's down
            const k = R_YOKE * R_YOKE / (x * x + y * y)
            fil.push(x, y, I, x * k, y * k, -I)
          }
        }
      }
    }
  }
  const B = (x, y, out) => {
    let bx = 0, by = 0
    for (let i = 0; i < fil.length; i += 3) {
      const dx = x - fil[i], dy = y - fil[i + 1], q = fil[i + 2] / (dx * dx + dy * dy)
      bx -= dy * q; by += dx * q
    }
    const m = Math.hypot(bx, by) || 1
    out[0] = bx / m; out[1] = by / m
  }
  const lines = [], b = [0, 0], h = 0.0015
  for (const dx of [-0.0185, -0.0095, 0, 0.0095, 0.0185]) {
    const x0 = AP + dx
    let x = x0, y = 0, minX = x0
    const pts = [x, y]
    for (let n = 0; n < 6000; n++) {
      B(x, y, b)
      const mx = x + b[0] * h / 2, my = y + b[1] * h / 2
      B(mx, my, b)
      x += b[0] * h; y += b[1] * h
      if (Math.hypot(x, y) > R_YOKE - 0.002) break                 // never, with the mirror currents
      if (n > 20 && Math.hypot(x - x0, y) < h * 1.1) break
      pts.push(x, y); minX = Math.min(minX, x)
    }
    pts.push(x0, 0)
    lines.push(pts)
    if (minX > 0) {                                                // its twin, mirrored and run backwards
      const tw = []
      for (let i = pts.length - 2; i >= 0; i -= 2) tw.push(-pts[i], pts[i + 1])
      lines.push(tw)
    }
  }
  return lines.map((pts) => {
    let len = 0
    for (let i = 2; i < pts.length; i += 2) len += Math.hypot(pts[i] - pts[i - 2], pts[i + 1] - pts[i - 1])
    return { pts: new Float32Array(pts), len }
  })
}

function fieldGeometry() {
  const lines = traceField()
  const pos = [], nor = [], att = [], idx = []
  const DASH = 0.024
  for (const { pts, len } of lines) {
    const n = pts.length / 2, dashes = Math.max(1, Math.round(len / DASH)), base = pos.length / 3
    let s = 0
    for (let i = 0; i < n; i++) {
      const x = pts[i * 2], y = pts[i * 2 + 1]
      const ia = i === 0 ? n - 2 : i - 1, ib = i === n - 1 ? 1 : i + 1       // closed: the last point is the first
      let tx = pts[ib * 2] - pts[ia * 2], ty = pts[ib * 2 + 1] - pts[ia * 2 + 1]
      const tl = Math.hypot(tx, ty) || 1
      tx /= tl; ty /= tl
      if (i > 0) s += Math.hypot(x - pts[i * 2 - 2], y - pts[i * 2 - 1])
      const inBore = 1 - smooth(R_BORE - 0.002, R_COIL0 + 0.002, Math.hypot(Math.abs(x) - AP, y))
      for (const side of [-1, 1]) {
        pos.push(x, y, 0); nor.push(-ty, tx); att.push(s / len * dashes, side, inBore)
      }
      if (i > 0) { const k = base + i * 2; idx.push(k - 2, k - 1, k, k, k - 1, k + 1) }
    }
  }
  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3))
  g.setAttribute('aN', new THREE.Float32BufferAttribute(nor, 2))
  g.setAttribute('aT', new THREE.Float32BufferAttribute(att, 3))
  g.setIndex(idx)
  return g
}

// the ribbon of one beam, all the way round: fine near the cut, 7.5 m steps beyond
function beamGeometry() {
  const half = [], end = Math.PI * R_RING
  for (let s = 0.5, ds = 0.5; s < end; s += ds) { half.push(s); if (s > 80) ds = Math.min(7.5, ds * 1.06) }
  half.push(end)
  const ss = [...half.map((s) => -s).reverse(), 0, ...half]
  const pos = [], idx = []
  ss.forEach((s, i) => {
    pos.push(s, -1, 0, s, 1, 0)
    if (i > 0) { const k = i * 2; idx.push(k - 2, k - 1, k, k, k - 1, k + 1) }
  })
  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3))
  g.setIndex(idx)
  return g
}

export function createDipoleScene(canvas, container, { onLost } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' })
  renderer.autoClear = false
  renderer.setClearColor(0x000000, 1)
  const baseDpr = Math.min(window.devicePixelRatio || 1, 1.5)
  let dprScale = 1
  renderer.setPixelRatio(baseDpr)

  const disposables = []
  const keep = (x) => { disposables.push(x); return x }
  const camera = new THREE.PerspectiveCamera(CAM.fov, 16 / 9, 0.03, 200)

  // uniforms the materials share
  const U = {
    uGain: { value: 1 }, uWpp: { value: 1 }, uMinPx: { value: 2.6 },
    uPhase: { value: 0 }, uAll: { value: 0 }, uHead: { value: new THREE.Vector2() },
    uRev: { value: new THREE.Vector2(0, 6) }, uTime: { value: 0 },
  }
  const solid = (fs, defines, uniforms = {}, extra = {}) => keep(new THREE.ShaderMaterial({
    vertexShader: SOLID_VS, fragmentShader: fs, defines,
    uniforms: { uGain: U.uGain, uWpp: U.uWpp, uMinPx: U.uMinPx, ...uniforms }, ...extra,
  }))
  const additive = { blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthWrite: false, transparent: true }
  const mesh = (g, m, scene) => { const o = new THREE.Mesh(keep(g), m); o.frustumCulled = false; scene.add(o); return o }

  // ---- the cut magnet ----
  const heroScene = new THREE.Scene()
  mesh(tube(R_VES, -HERO_LEN, 0, 0, 0, 96, 12, 0), solid(PAINT_FS, {}, { uSleeve: { value: 0 } }), heroScene)
  mesh(merge([
    tube(R_BORE, -BORE_LEN, 0, AP, 0, 40, 46, 1), tube(R_BORE, -BORE_LEN, 0, -AP, 0, 40, 46, 1),
    tube(HX_R0, -HERO_LEN, 0, 0, HX_Y, 24, 6, 0),
    tube(R_VES_IN, -HERO_LEN, 0, 0, 0, 96, 6, 0), tube((R_SH0 + R_SH1) / 2, -HERO_LEN, 0, 0, 0, 96, 6, 0),
    tube(R_CM, -HERO_LEN, 0, 0, 0, 96, 6, 0),
  ]), solid(WALL_FS, { WALL: 1 }, { uPhase: U.uPhase, uAll: U.uAll, uHead: U.uHead }, { side: THREE.DoubleSide }), heroScene)
  {
    mesh(new THREE.CircleGeometry(R_VES, 160), solid(FACE_FS, {}, {}, { alphaToCoverage: true, side: THREE.DoubleSide }), heroScene)
  }

  // ---- the other 1231, and the sleeve over every join ----
  const chainScene = new THREE.Scene()
  {
    const vessels = [], sleeves = []
    for (let k = -N_DIP / 2 + 1; k <= N_DIP / 2; k++) {
      if (k !== 0) vessels.push(k * PITCH - PITCH / 2)
      sleeves.push(k * PITCH)
    }
    const blend = { transparent: true }
    const rev = { uRev: U.uRev }
    mesh(instancedTube(R_VES, PITCH - 2 * VES_END, 28, 4, vessels), solid(PAINT_FS, { INSTANCED: 1 }, { uSleeve: { value: 0 }, ...rev }, blend), chainScene)
    mesh(instancedTube(R_SLEEVE, 2 * VES_END, 28, 1, sleeves), solid(PAINT_FS, { INSTANCED: 1 }, { uSleeve: { value: 1 }, ...rev }, blend), chainScene)
  }

  // ---- the beams: in the open and down the pipes, then through the steel ----
  const beamScene = new THREE.Scene(), xrayScene = new THREE.Scene()
  const beamGeo = keep(beamGeometry())
  const uSepPx = { value: 1.9 }, uSigPx = { value: 0.55 }, uXray = { value: 0 }
  for (const sgn of [1, -1]) {
    for (const [scene, far] of [[beamScene, false], [xrayScene, true]]) {
      const m = keep(new THREE.ShaderMaterial({
        vertexShader: BEAM_VS, fragmentShader: BEAM_FS, side: THREE.DoubleSide, ...additive, depthTest: !far,
        uniforms: {
          uSgn: { value: sgn }, uWpp: U.uWpp, uSepPx, uSigPx, uSig: { value: 0.0016 }, uLen: { value: 0.11 },
          uAlpha: far ? uXray : { value: 1 }, uMask: { value: far ? 1 : 0 }, uGain: U.uGain,
          uPhase: U.uPhase, uAll: U.uAll, uHead: U.uHead, uRev: U.uRev,
        },
      }))
      const o = new THREE.Mesh(beamGeo, m)
      o.frustumCulled = false
      scene.add(o)
    }
  }

  // ---- the field ----
  const fieldScene = new THREE.Scene()
  const uField = { value: new THREE.Vector2() }, uLinePx = { value: 0.9 }
  mesh(fieldGeometry(), keep(new THREE.ShaderMaterial({
    vertexShader: FIELD_VS, fragmentShader: FIELD_FS, side: THREE.DoubleSide, ...additive,
    uniforms: { uWpp: U.uWpp, uLinePx, uTime: U.uTime, uField, uGain: U.uGain },
  })), fieldScene)

  // ---- the story's state ----
  let t = 0, run = 0, dist = CAM.d0
  const target = new THREE.Vector3()

  // the camera: one move, from in front of the cut to high above the arc
  function pose() {
    const x = clamp01(t / CAM.T)
    const xa = Math.pow(x, CAM.a), xb = Math.pow(1 - x, CAM.b)
    const e = xa / (xa + xb)
    const tau = Math.max(0, t - CAM.T)                               // after the move: a slow sway
    const d = CAM.d0 * Math.pow(CAM.d1 / CAM.d0, e) * (1 + 0.035 * (1 - Math.cos(0.05 * tau)))
    const el = CAM.el * smooth(0.05, 0.66, e) + rad(1.5) * (1 - Math.cos(0.037 * tau))
    const az = CAM.az1 * smooth(0.08, 0.50, e) + (CAM.az2 - CAM.az1) * smooth(0.46, 1, e) + rad(3) * (1 - Math.cos(0.031 * tau))
    const sT = -7.3 * smooth(0.10, 0.42, e) - CAM.sEnd * Math.pow(smooth(0.48, 1, e), 1.5)
    ringPoint(sT, target)
    camera.position.set(target.x + d * Math.sin(az) * Math.cos(el), d * Math.sin(el), target.z + d * Math.cos(az) * Math.cos(el))
    camera.lookAt(target)
    camera.near = Math.max(0.03, 0.02 * d)
    camera.far = 14 * d + 120
    camera.setViewOffset(1, 1, lerp(CAM.shift0, CAM.shift1, smooth(0.25, 0.9, e)), 0, 1, 1)   // also updates the projection
    camera.updateMatrixWorld()
    dist = d
  }

  function step(dt) {
    t += dt
    pose()
    run += V0 * Math.pow(dist / CAM.d0, 0.42) * dt
    U.uTime.value = t
    U.uPhase.value = run % (BUNCH_GAP * 410)
    // the first bunch of each beam: one from round the bend of its pipe, one from behind the camera
    U.uHead.value.set(run - 4 * BUNCH_GAP + 0.1, 3 * BUNCH_GAP - run - 0.1)
    U.uAll.value = smooth(21, 23, t)
    U.uGain.value = smooth(0, 0.9, t)
    const near = 1 - smooth(5, 18, dist)
    uField.value.set(smooth(T_FIELD, T_FIELD + 2.2, t) * near, smooth(T_FIELD + 1.2, T_FIELD + 3.6, t) * near)
    const rev = Math.max(0, dist - REVEAL.from) * REVEAL.rate
    U.uRev.value.set(rev, 5 + 0.3 * rev)
    uXray.value = smooth(110, 420, dist)
  }

  // ---- size ----
  let viewW = 0, viewH = 0
  const buf = new THREE.Vector2()
  function resize(force = false) {
    const rect = container.getBoundingClientRect()
    const w = Math.max(1, Math.round(rect.width)), h = Math.max(1, Math.round(rect.height))
    if (!force && w === viewW && h === viewH) return
    viewW = w; viewH = h
    renderer.setPixelRatio(baseDpr * dprScale)
    renderer.setSize(w, h, false)
    renderer.getDrawingBufferSize(buf)
    camera.aspect = w / h
    camera.updateProjectionMatrix()
    const k = buf.y / 1080
    U.uWpp.value = 2 * Math.tan(rad(CAM.fov) / 2) / buf.y
    U.uMinPx.value = 2.6 * k
    uSepPx.value = 1.9 * k
    uSigPx.value = Math.max(0.5, 0.55 * k)
    uLinePx.value = Math.max(0.7, 0.9 * k)
  }
  const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(() => { resize(); if (!running && !disposed) draw() }) : null
  ro?.observe(container)
  const onWinResize = () => resize()
  window.addEventListener('resize', onWinResize)

  function draw() {
    renderer.clear(true, true, false)
    renderer.render(heroScene, camera)
    renderer.render(beamScene, camera)
    if (U.uRev.value.x > 0) renderer.render(chainScene, camera)
    if (uField.value.x > 0.002) renderer.render(fieldScene, camera)
    if (uXray.value > 0.002) renderer.render(xrayScene, camera)
  }

  // ---- the loop ----
  let raf = 0, running = false, last = 0, disposed = false, frames = 0
  let guardT = 0, guardN = 0, guardStage = 0
  function frame(now) {
    if (!running) return
    raf = requestAnimationFrame(frame)
    const raw = Math.max(0, (now - last) / 1000)
    last = now
    if ((frames++ & 15) === 0) resize()           // a deck scales its slide with a transform: no resize event
    step(Math.min(raw, MAX_DT))
    draw()
    // a slow machine: fewer pixels, twice at most (frames of a held or stepped clock do not count)
    if (t > 3 && guardStage < 2 && raw > 0 && raw < 0.09) {
      guardT += raw; guardN++
      if (guardT >= 2.5) {
        if (guardN / guardT < 42) { guardStage++; dprScale = guardStage === 1 ? 0.75 : 0.6; resize(true) }
        guardT = 0; guardN = 0
      }
    }
  }
  function setRunning(on) {
    if (disposed || on === running) return
    running = on
    cancelAnimationFrame(raf)
    if (on) { last = performance.now(); raf = requestAnimationFrame(frame) }
  }
  function restart() {
    t = 0; run = 0
    guardT = 0; guardN = 0
    if (!disposed) { resize(); step(0); draw() }
  }
  // the picture at story time `time`, whatever the clock says (for stills and recordings)
  function seek(time) {
    t = 0; run = 0
    for (let left = Math.max(0, time); left > 1e-9; left -= 1 / 60) step(Math.min(1 / 60, left))
    if (!disposed) { resize(); step(0); draw() }
  }

  const lost = (e) => { e.preventDefault(); setRunning(false); onLost?.() }
  canvas.addEventListener('webglcontextlost', lost)

  resize(true)
  restart()

  return {
    restart,
    seek,
    setPaused: (p) => setRunning(!p),
    get time() { return t },
    dispose() {
      if (disposed) return
      setRunning(false)
      disposed = true
      ro?.disconnect()
      window.removeEventListener('resize', onWinResize)
      canvas.removeEventListener('webglcontextlost', lost)
      for (const d of disposables) d.dispose()
      renderer.dispose()
      renderer.forceContextLoss()
    },
  }
}
