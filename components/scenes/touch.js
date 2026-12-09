// How a capacitive touchscreen finds a finger: the scene core, framework-free
// (three and ../kit/sound.js only; see README.md). The Slidev wrapper is
// components/TouchScene.vue.
//
// What is on screen, all of it physical (units: millimetres):
//   - a glass panel, 3 mm thick, green at its edges, carrying transparent
//     indium-tin-oxide electrodes: 16 rows on one layer and 24 columns on the
//     other, 5 mm apart, each joined by a fine metal trace along the border to
//     the bond pads at the near edge (where the measuring electronics attach);
//   - the electric field between rows and columns: at every crossing, field
//     lines arc above the glass from the row to the column (cool blue, steady);
//   - a fingertip, a conductor joined to the body: as it nears, the field lines
//     under it leave the column and end on the finger instead, so those
//     crossings lose capacitance;
//   - what the electronics measure: each row and column glows by how much it
//     changed (strongest under the finger, a little along its whole length and
//     down its trace);
//   - what they compute: a bright point at the weighted centre, reported many
//     times a second (the fading dots behind a sliding finger are the earlier
//     reports); two fingers give two points;
//   - the camera: one continuous orbit and pull-back from a grazing close-up
//     to the whole panel (about 34 s), then a slow sway while single touches
//     go on.
//
// createTouchScene(canvas, container, { onLost, sound = true })
//   canvas     the <canvas> to draw into (WebGL2; throws without it)
//   container  the element whose on-screen size the canvas takes
//   onLost     called when the WebGL context is lost
//   sound      a very soft tick as a finger lands (tick() from ../kit/sound.js)
// returns { setPaused(bool), restart(), dispose() }; it starts paused. The
// clock is the rAF timestamp, so a headless capture can drive it.
import * as THREE from 'three'
import { tick } from '../kit/sound.js'

// ---- the panel --------------------------------------------------------------
const PITCH = 5
const NC = 24, NR = 16
const AX = (NC * PITCH) / 2            // 60: half the active area along x
const AZ = (NR * PITCH) / 2            // 40: half of it along z
const X0 = -69, X1 = 65, Z0 = -45, Z1 = 50   // the glass; rows' traces on -x, the pads on +z
const THICK = 3
const STRIP = 0.45                     // half-width of an electrode strip
const SIGMA = 4.6                      // how far a finger's change reaches across electrodes
const TRACE = 0.07                     // half-width of a border trace
const ZPAD = Z1 - 2.6                  // where the bond pads begin

// ---- the fingers ------------------------------------------------------------
const TIP_R = 6.5                      // the sphere the field lines end on
const HIGH = 50                        // mm above the glass: out of the light
const FINGERS = [
  { head: [0.10, -0.995], tilt: 40 * Math.PI / 180 },
  { head: [0.22, -0.975], tilt: 37 * Math.PI / 180 },
]
// the story: where each fingertip is (x, z) and how far above the glass (g).
// e: how the step from the key before is eased; via: a point the slide bends towards
const STORY = [
  [
    { t: 4.2, x: -11.5, z: 0.5, g: HIGH },
    { t: 8.9, x: -10, z: 6, g: 0, e: 'down' },
    { t: 10.2, x: -10, z: 6, g: 0 },
    { t: 16.4, x: 13, z: -5, g: 0, via: [3, 9] },
    { t: 19.6, x: 13, z: -5, g: 0 },
    { t: 23.2, x: 19, z: -11, g: 0 },
    { t: 24.6, x: 19, z: -11, g: 0 },
    { t: 27.4, x: 20, z: -15, g: HIGH, e: 'up' },
  ],
  [
    { t: 15.4, x: -9, z: 3, g: HIGH },
    { t: 18.7, x: -8, z: 8, g: 0, e: 'down' },
    { t: 19.6, x: -8, z: 8, g: 0 },
    { t: 23.2, x: -17, z: 15, g: 0 },
    { t: 25.2, x: -17, z: 15, g: 0 },
    { t: 28.0, x: -18, z: 11, g: HIGH, e: 'up' },
  ],
]
const T_STEADY = 33.5                  // single touches from here on
const STEADY_EVERY = 7.5

// ---- the camera move --------------------------------------------------------
const T_MOVE = 34
const FOV = 30
const D0 = 50, D1 = 236
const EL0 = 15.5 * Math.PI / 180, EL1 = 41 * Math.PI / 180
const AZ0 = -44 * Math.PI / 180, AZ1 = 11 * Math.PI / 180
const TG0 = [-9, 5], TG1 = [-1.5, 4.5]

const lerp = (a, b, s) => a + (b - a) * s
const clamp01 = (x) => Math.min(1, Math.max(0, x))
const sstep = (a, b, x) => { const u = clamp01((x - a) / (b - a)); return u * u * (3 - 2 * u) }
const smoother = (x) => x * x * x * (x * (x * 6 - 15) + 10)
const G0 = smoother(0.10)

// camera state at story time t: already moving at t = 0, at rest at T_MOVE,
// then a slow sway that fades in around the end of the move
function camState(t, o) {
  const u = clamp01(t / T_MOVE)
  const s = (smoother(0.10 + 0.90 * u) - G0) / (1 - G0)
  const w = sstep(T_MOVE - 9, T_MOVE + 9, t)
  const ph = (t - T_MOVE) * (2 * Math.PI / 90)
  o.az = lerp(AZ0, AZ1, s) + w * 0.06 * Math.sin(ph)
  o.el = lerp(EL0, EL1, s) - w * 0.03 * (0.5 - 0.5 * Math.cos(ph * 0.7))
  o.d = Math.exp(lerp(Math.log(D0), Math.log(D1), s)) * (1 - w * 0.03 * (0.5 - 0.5 * Math.cos(ph * 0.8)))
  o.tx = lerp(TG0[0], TG1[0], s)
  o.tz = lerp(TG0[1], TG1[1], s)
  return o
}

// a small deterministic generator, so the steady touches repeat after a restart
function rng(seed) {
  let a = (seed * 2654435761) >>> 0
  return () => {
    a = (a + 0x6D2B79F5) >>> 0
    let x = Math.imul(a ^ (a >>> 15), 1 | a)
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296
  }
}

// ---- shaders ----------------------------------------------------------------
const f1 = (x) => x.toFixed(3)
const CONSTS = /* glsl */`
const float PITCH = ${f1(PITCH)};
const float AX = ${f1(AX)};
const float AZ = ${f1(AZ)};
const float NC = ${f1(NC)};
const float NR = ${f1(NR)};
const float X0 = ${f1(X0)};
const float X1 = ${f1(X1)};
const float Z0 = ${f1(Z0)};
const float Z1 = ${f1(Z1)};
const float THICK = ${f1(THICK)};
const float SIG2 = ${f1(2 * SIGMA * SIGMA)};
const vec3 EDGE = vec3(0.13, 0.40, 0.31);
// what the glass and the metal reflect: a soft box above and beyond the far
// edge, a dim room
vec3 envLight(vec3 R) {
  float d1 = max(dot(R, normalize(vec3(0.22, 0.74, -0.63))), 0.0);
  float box = pow(d1, 9.0) * 0.50 + pow(d1, 70.0) * 0.35;
  float room = 0.030 + 0.035 * max(R.y, 0.0);
  return vec3(0.80, 0.89, 1.0) * (box + room);
}
float fogAt(float dist, float focus) {
  return exp(-max(dist - focus * 1.2, 0.0) / (focus * 2.4));
}
// what an electrode's reading changed by: cool blue, to white where it is largest
vec3 heat(float h) {
  float k = clamp(h, 0.0, 1.3);
  return mix(vec3(0.16, 0.50, 1.0), vec3(0.86, 0.96, 1.0), smoothstep(0.25, 1.0, k)) * pow(k, 0.8);
}
`
const VERT = /* glsl */`
varying vec3 vW;
varying vec3 vN;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vW = w.xyz;
  vN = normal;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
// The top face: what the glass reflects, the electrodes under it, what they
// measure, and the inside of the far edges seen through the glass.
const TOP_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uFocus;
uniform vec4 uF[2];      // a finger: x, z, how strongly it couples (0..1)
varying vec3 vW;
${CONSTS}
float cover(float d, float hw, float fw) { return 1.0 - smoothstep(hw - fw, hw + fw, abs(d)); }
void main() {
  vec2 p = vW.xz;
  vec3 toCam = uCam - vW;
  float dist = length(toCam);
  vec3 V = toCam / dist;
  float cosI = max(V.y, 0.0);
  float fres = 0.04 + 0.96 * pow(1.0 - cosI, 5.0);
  vec3 R = vec3(-V.x, V.y, -V.z);
  float fog = fogAt(dist, uFocus);
  vec2 fw = fwidth(p) * 0.75 + 1e-4;

  // the electrodes: rows along x, columns along z
  float inX = 1.0 - smoothstep(AX + 0.5 - fw.x, AX + 0.5 + fw.x, abs(p.x));
  float inZ = 1.0 - smoothstep(AZ + 0.5 - fw.y, AZ + 0.5 + fw.y, abs(p.y));
  float zc = -AZ + (clamp(floor((p.y + AZ) / PITCH), 0.0, NR - 1.0) + 0.5) * PITCH;
  float xc = -AX + (clamp(floor((p.x + AX) / PITCH), 0.0, NC - 1.0) + 0.5) * PITCH;
  float dz = p.y - zc, dx = p.x - xc;
  float row = cover(dz, ${f1(STRIP)}, fw.y) * inX;
  float colm = cover(dx, ${f1(STRIP)}, fw.x) * inZ;
  float ito = max(row, colm * 0.8);

  // what each one measures
  float hr = 0.0, hc = 0.0, shade = 0.0;
  for (int k = 0; k < 2; k++) {
    vec4 f = uF[k];
    float gz = exp(-(zc - f.y) * (zc - f.y) / SIG2);
    float gx = exp(-(xc - f.x) * (xc - f.x) / SIG2);
    float lx = 0.13 + 0.87 * exp(-(p.x - f.x) * (p.x - f.x) / 130.0);
    float lz = 0.13 + 0.87 * exp(-(p.y - f.y) * (p.y - f.y) / 130.0);
    hr += f.z * gz * lx;
    hc += f.z * gx * lz;
    vec2 d = p - f.xy;
    shade += f.z * exp(-dot(d, d) / 110.0);
  }

  vec3 col = envLight(R) * (fres + 0.035 * ito) * mix(0.55, 1.0, fog);
  col += vec3(0.030, 0.040, 0.050) * ito * fog;
  // the field at the glass: brightest around each crossing, less under a finger
  float cross = exp(-(dx * dx + dz * dz) / 5.0) * inX * inZ;
  col += vec3(0.05, 0.14, 0.34) * cross * (1.0 - 0.85 * min(shade, 1.0)) * fog * 0.55;
  // the change measured, on the strips and a little around them
  float soft = 1.0 - smoothstep(0.0, 1.0, max(fw.x, fw.y) * 2.0);
  col += heat(hr) * (row + 0.40 * exp(-dz * dz / 1.6) * inX * (0.4 + 0.6 * soft));
  col += heat(hc) * (colm + 0.40 * exp(-dx * dx / 1.6) * inZ * (0.4 + 0.6 * soft)) * 0.9;

  // through the top, near a far edge: the inside of the edge face
  vec2 hd = -V.xz;
  float sinI = length(hd);
  hd /= max(sinI, 1e-4);
  float sinT = sinI / 1.5;
  float tanT = sinT / sqrt(1.0 - sinT * sinT);
  float tx = (hd.x > 0.0 ? X1 - p.x : p.x - X0) / max(abs(hd.x), 1e-4);
  float tz = (hd.y > 0.0 ? Z1 - p.y : p.y - Z0) / max(abs(hd.y), 1e-4);
  float deep = min(tx, tz) / max(tanT, 1e-4);
  float seen = 1.0 - smoothstep(THICK - 0.25, THICK, deep);
  col += EDGE * seen * (1.0 - fres) * (0.20 + 0.30 * (1.0 - deep / THICK)) * mix(0.5, 1.0, fog);

  // the arris, where the top meets the edge faces
  float e = min(min(p.x - X0, X1 - p.x), min(p.y - Z0, Z1 - p.y));
  float few = max(fw.x, fw.y);
  float rim = 1.0 - smoothstep(0.16, 0.30 + few, e);
  col += rim * (envLight(normalize(R + vec3(0.0, 0.6, 0.0))) * 0.9 + vec3(0.020, 0.032, 0.030)) * mix(0.5, 1.0, fog);
  gl_FragColor = vec4(col, 1.0);
}
`
// The edge faces: the green of the glass.
const SIDE_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uFocus;
varying vec3 vW;
varying vec3 vN;
${CONSTS}
void main() {
  if (vN.y > 0.5) discard;
  vec3 toCam = uCam - vW;
  float dist = length(toCam);
  vec3 V = toCam / dist;
  vec3 Nn = normalize(vN);
  float fres = 0.04 + 0.96 * pow(1.0 - max(dot(Nn, V), 0.0), 5.0);
  float h = clamp(-vW.y / THICK, 0.0, 1.0);
  float lines = smoothstep(0.12, 0.0, h) + 0.6 * smoothstep(0.90, 1.0, h);
  vec3 col = EDGE * (0.16 + 0.22 * (1.0 - h) + 0.30 * lines) + envLight(reflect(-V, Nn)) * fres;
  gl_FragColor = vec4(col * mix(0.5, 1.0, fogAt(dist, uFocus)), 1.0);
}
`
// The border traces and bond pads: thin metal; a trace whose electrode's
// reading changed carries that change to the pads.
const TRACE_VERT = /* glsl */`
attribute vec2 aE;       // 0: a row, 1: a column; its z or x
uniform vec4 uF[2];
varying vec3 vW;
varying float vSig;
${CONSTS}
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vW = w.xyz;
  float s = 0.0;
  for (int k = 0; k < 2; k++) {
    float d = aE.y - (aE.x < 0.5 ? uF[k].y : uF[k].x);
    s += uF[k].z * exp(-d * d / SIG2);
  }
  vSig = s;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
const TRACE_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uFocus;
varying vec3 vW;
varying float vSig;
${CONSTS}
void main() {
  vec3 toCam = uCam - vW;
  float dist = length(toCam);
  vec3 V = toCam / dist;
  vec3 R = vec3(-V.x, V.y, -V.z);
  float fres = 0.55 + 0.45 * pow(1.0 - max(V.y, 0.0), 5.0);
  vec3 col = (envLight(R) * fres * 1.5 + vec3(0.040, 0.046, 0.052)) * mix(0.5, 1.0, fogAt(dist, uFocus));
  col += heat(vSig) * 0.42;
  gl_FragColor = vec4(col, 1.0);
}
`
// A fingertip. uMirror: its image in the glass, drawn only where the top face
// is and at the strength the glass reflects there.
const FINGER_VERT = /* glsl */`
varying vec3 vW;
varying vec3 vN;
varying vec3 vL;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vW = w.xyz;
  vN = mat3(modelMatrix) * normal;
  vL = position;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
const FINGER_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uLit;
uniform float uMirror;
uniform float uGlow;
varying vec3 vW;
varying vec3 vN;
varying vec3 vL;
${CONSTS}
void main() {
  vec3 N = normalize(vN);
  vec3 V = normalize(uCam - vW);
  float sgn = 1.0, glass = 1.0;
  if (uMirror > 0.5) {
    float k = uCam.y / (uCam.y - vW.y);
    vec3 hit = uCam + (vW - uCam) * k;
    if (hit.x < X0 || hit.x > X1 || hit.z < Z0 || hit.z > Z1) discard;
    sgn = -1.0;
    glass = 0.04 + 0.96 * pow(1.0 - max(V.y, 0.0), 5.0);
  }
  // the nail: the far side of the tip from the glass
  vec2 q = vec2(vL.x / 7.6, vL.z / 6.3);
  float dors = q.y / max(length(q), 1e-3);
  float nail = smoothstep(0.52, 0.62, dors) * smoothstep(1.6, 2.6, vL.y) * (1.0 - smoothstep(13.2, 14.2, vL.y));
  vec3 Lk = normalize(vec3(0.22, 0.74 * sgn, -0.63));
  vec3 Lf = normalize(vec3(-0.45, 0.35 * sgn, 0.82));
  vec3 alb = mix(vec3(0.33, 0.265, 0.235), vec3(0.42, 0.36, 0.34), nail);
  float kd = max((dot(N, Lk) + 0.4) / 1.4, 0.0);
  float fd = max((dot(N, Lf) + 0.6) / 1.6, 0.0);
  vec3 H = normalize(Lk + V);
  float sp = pow(max(dot(N, H), 0.0), mix(14.0, 80.0, nail)) * mix(0.07, 0.40, nail);
  float rim = pow(1.0 - max(dot(N, V), 0.0), 3.0) * (0.5 + 0.5 * dot(N, Lk));
  vec3 col = alb * (kd * 0.80 + fd * 0.16) + vec3(0.80, 0.89, 1.0) * (sp + rim * 0.10);
  // the field's light on the pad, near the glass
  float under = max(-N.y * sgn, 0.0) * exp(-abs(vW.y) / 4.0);
  col += vec3(0.16, 0.42, 0.95) * under * uGlow;
  col *= uLit * (1.0 - smoothstep(22.0, 58.0, vL.y)) * glass;
  gl_FragColor = vec4(col, 1.0);
}
`
// A field line: a thin camera-facing ribbon from the row (A) over to the
// column (B). Near a fingertip it leaves the column and ends on the finger.
const ARC_VERT = /* glsl */`
attribute vec3 aA;
attribute vec3 aB;
attribute float aH;
uniform vec4 uC[2];      // a fingertip: the centre of its end and the radius (0: away)
uniform vec2 uRes;
uniform float uHalf;
uniform vec3 uCam;
uniform float uFocus;
uniform float uGain;
varying float vS;
varying float vA;
varying float vCap;
const float PI = 3.14159265;
${CONSTS}
vec3 path(float s, out float cap) {
  float c = 0.5 - 0.5 * cos(PI * s);
  vec3 p = mix(aA, aB, c);
  p.y += aH * sin(PI * s);
  vec3 M = 0.5 * (aA + aB);
  cap = 0.0;
  for (int k = 0; k < 2; k++) {
    vec3 C = uC[k].xyz;
    float R = uC[k].w;
    if (R <= 0.0) continue;
    float d = length(vec3(M.x, 1.0, M.z) - C);
    float w = 1.0 - smoothstep(R + 1.0, R + 9.5, d);
    vec3 T = C + R * normalize(vec3(M.x, 0.0, M.z) - C);
    vec3 ctl = vec3(aA.x, max(0.62 * T.y, aH * 1.5), aA.z);
    float u = 1.0 - s;
    vec3 b = u * u * aA + 2.0 * u * s * ctl + s * s * T;
    p = mix(p, b, w);
    cap = max(cap, w);
  }
  return p;
}
void main() {
  float s = position.x;
  float cap, c0;
  float s0 = min(s, 0.96);
  vec3 P = path(s, cap);
  vec4 ca = projectionMatrix * viewMatrix * vec4(path(s0, c0), 1.0);
  vec4 cb = projectionMatrix * viewMatrix * vec4(path(s0 + 0.04, c0), 1.0);
  vec4 cp = projectionMatrix * viewMatrix * vec4(P, 1.0);
  if (cp.w < 0.5 || ca.w < 0.5 || cb.w < 0.5) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec2 dir = (cb.xy / cb.w - ca.xy / ca.w) * uRes;
  float len = length(dir);
  dir = len > 1e-4 ? dir / len : vec2(1.0, 0.0);
  vec2 nrm = vec2(-dir.y, dir.x);
  cp.xy += nrm * position.y * uHalf * 2.0 / uRes * cp.w;
  float dist = length(uCam - P);
  // a line on its way from the column to the finger ends in mid-air: let that end fade
  float loose = 1.0 - 0.9 * smoothstep(0.45, 1.0, s) * 4.0 * cap * (1.0 - cap);
  vS = position.y;
  vCap = cap;
  vA = uGain * fogAt(dist, uFocus) * loose * (1.0 + 0.7 * cap);
  gl_Position = cp;
}
`
const ARC_FRAG = /* glsl */`
precision highp float;
varying float vS;
varying float vA;
varying float vCap;
void main() {
  float prof = exp(-vS * vS * 3.5);
  vec3 c = mix(vec3(0.22, 0.50, 1.0), vec3(0.55, 0.78, 1.0), vCap);
  gl_FragColor = vec4(c * prof * vA, 1.0);
}
`
// A computed position: a small bright point lying on the glass.
const DOT_VERT = /* glsl */`
attribute vec4 aD;       // x, z, brightness, radius
varying vec2 vUv;
varying float vI;
void main() {
  vUv = position.xy;
  vI = aD.z;
  vec3 w = vec3(aD.x + position.x * aD.w, 0.05, aD.y + position.y * aD.w);
  gl_Position = aD.z > 0.002 ? projectionMatrix * viewMatrix * vec4(w, 1.0) : vec4(2.0, 2.0, 2.0, 1.0);
}
`
const DOT_FRAG = /* glsl */`
precision highp float;
varying vec2 vUv;
varying float vI;
void main() {
  float r2 = dot(vUv, vUv);
  float a = (exp(-r2 * 26.0) * 1.3 + exp(-r2 * 4.5) * 0.30) * (1.0 - smoothstep(0.7, 1.0, r2));
  gl_FragColor = vec4(vec3(0.80, 0.92, 1.0) * a * vI, 1.0);
}
`

// ---- geometry ---------------------------------------------------------------
// A fingertip: local y along the finger from its end, z towards the nail.
function fingerGeometry() {
  const SEG = 40, CAP = 12, BODY = 22, LEN = 62, C = 7.0, A = 7.6, B = 6.3
  const ys = []
  for (let k = 1; k <= CAP; k++) ys.push(C * (1 - Math.cos((k / CAP) * Math.PI / 2)))
  for (let k = 1; k <= BODY; k++) ys.push(C + ((LEN - C) * k) / BODY)
  const pos = [0, 0, 0]
  for (const y of ys) {
    const r = y < C ? Math.sqrt(Math.max(0, 1 - ((C - y) / C) ** 2)) : 1
    const pad = 1 + 0.10 * Math.exp(-((y - 12) ** 2) / 70)             // the pulp of the pad
    const joint = 1 - 0.045 * Math.exp(-((y - 27) ** 2) / 14)          // the last joint
    const grow = 1 + 0.07 * sstep(20, LEN, y)
    const flat = 1 - 0.07 * sstep(2, 5, y) * (1 - sstep(12, 16, y))    // the nail lies flatter
    for (let j = 0; j < SEG; j++) {
      const ph = (j / SEG) * 2 * Math.PI
      const sx = Math.cos(ph), sz = Math.sin(ph)
      pos.push(A * r * joint * grow * sx, y, B * r * joint * grow * sz * (sz < 0 ? pad : flat))
    }
  }
  const idx = []
  for (let j = 0; j < SEG; j++) idx.push(0, 1 + j, 1 + ((j + 1) % SEG))
  for (let k = 0; k < ys.length - 1; k++) {
    const a = 1 + k * SEG, b = a + SEG
    for (let j = 0; j < SEG; j++) {
      const j1 = (j + 1) % SEG
      idx.push(a + j, b + j, b + j1, a + j, b + j1, a + j1)
    }
  }
  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3))
  g.setIndex(idx)
  g.computeVertexNormals()
  return { geometry: g, capCentre: C }
}

// The border traces: every row out to the left and down to the pads, every
// column fanned in to the pads at the middle of the near edge. No two cross.
function traceGeometry() {
  const pos = [], el = []
  const quad = (x0, z0, x1, z1, kind, coord) => {
    const y = -0.02
    pos.push(x0, y, z0, x0, y, z1, x1, y, z1, x0, y, z0, x1, y, z1, x1, y, z0)
    for (let i = 0; i < 6; i++) el.push(kind, coord)
  }
  const seg = (ax, az, bx, bz, kind, coord, hw = TRACE) =>
    quad(Math.min(ax, bx) - hw, Math.min(az, bz) - hw, Math.max(ax, bx) + hw, Math.max(az, bz) + hw, kind, coord)
  for (let i = 0; i < NR; i++) {
    const z = -AZ + (i + 0.5) * PITCH
    const x = -AX - 1.6 - 0.4 * (NR - 1 - i)
    seg(-AX - 0.5, z, x, z, 0, z)
    seg(x, z, x, ZPAD, 0, z)
    seg(x, ZPAD, x, ZPAD + 1.5, 0, z, 0.12)
  }
  for (let j = 0; j < NC; j++) {
    const x = -AX + (j + 0.5) * PITCH
    const px = (j - (NC - 1) / 2) * 0.55
    const zb = AZ + 1.4 + 0.34 * (Math.abs(j - (NC - 1) / 2) - 0.5)
    seg(x, AZ + 0.5, x, zb, 1, x)
    seg(x, zb, px, zb, 1, x)
    seg(px, zb, px, ZPAD, 1, x)
    seg(px, ZPAD, px, ZPAD + 1.5, 1, x, 0.15)
  }
  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3))
  g.setAttribute('aE', new THREE.BufferAttribute(new Float32Array(el), 2))
  return g
}

// ---- the scene --------------------------------------------------------------
const ARC_SEG = 10
const DOTS = 48
const TRAIL_EVERY = 0.13               // s between the reports that are drawn

export function createTouchScene(canvasEl, container, { onLost, sound = true } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: false, powerPreference: 'high-performance' })
  if (!renderer.capabilities.isWebGL2) { renderer.dispose(); throw new Error('no WebGL2') }
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
  renderer.setPixelRatio(dpr)
  renderer.setClearColor(0x000000, 1)

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(FOV, 16 / 9, 1, 900)
  const disposables = []
  const keep = (x) => { disposables.push(x); return x }

  const uF = [new THREE.Vector4(0, 0, 0, 0), new THREE.Vector4(0, 0, 0, 0)]
  const uC = [new THREE.Vector4(0, 0, 0, 0), new THREE.Vector4(0, 0, 0, 0)]
  const shared = { uCam: { value: new THREE.Vector3() }, uFocus: { value: D0 }, uF: { value: uF } }

  // the glass: its edge faces, then the top face over everything under it
  const glassGeo = keep(new THREE.BoxGeometry(X1 - X0, THICK, Z1 - Z0))
  const sides = new THREE.Mesh(glassGeo, keep(new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: SIDE_FRAG, uniforms: shared })))
  sides.position.set((X0 + X1) / 2, -THICK / 2, (Z0 + Z1) / 2)
  scene.add(sides)
  const topGeo = keep(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0))
  topGeo.rotateX(-Math.PI / 2)
  const top = new THREE.Mesh(topGeo, keep(new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: TOP_FRAG, uniforms: shared,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  })))
  top.position.set((X0 + X1) / 2, 0, (Z0 + Z1) / 2)
  top.renderOrder = 2
  scene.add(top)

  const traces = new THREE.Mesh(keep(traceGeometry()), keep(new THREE.ShaderMaterial({
    vertexShader: TRACE_VERT, fragmentShader: TRACE_FRAG, uniforms: shared,
  })))
  scene.add(traces)

  // the fingers and their images in the glass
  const fg = fingerGeometry()
  keep(fg.geometry)
  const fingers = FINGERS.map((def) => {
    const mat = (mirror) => keep(new THREE.ShaderMaterial({
      vertexShader: FINGER_VERT, fragmentShader: FINGER_FRAG,
      uniforms: { uCam: shared.uCam, uLit: { value: 0 }, uGlow: { value: 0 }, uMirror: { value: mirror } },
    }))
    const real = new THREE.Mesh(fg.geometry, mat(0)), image = new THREE.Mesh(fg.geometry, mat(1))
    real.matrixAutoUpdate = image.matrixAutoUpdate = false
    real.frustumCulled = image.frustumCulled = false
    real.visible = image.visible = false
    scene.add(real, image)
    // the finger's axes in the world, and its lowest point
    const [hx, hz] = def.head, ct = Math.cos(def.tilt), st = Math.sin(def.tilt)
    const Y = new THREE.Vector3(ct * hx, st, ct * hz).normalize()
    const Z = new THREE.Vector3(-st * hx, ct, -st * hz).normalize()
    const X = new THREE.Vector3().crossVectors(Y, Z)
    const basis = new THREE.Matrix4().makeBasis(X, Y, Z)
    const p = fg.geometry.attributes.position, v = new THREE.Vector3()
    let low = Infinity
    const lowAt = new THREE.Vector3()
    for (let i = 0; i < p.count; i++) {
      v.fromBufferAttribute(p, i).applyMatrix4(basis)
      if (v.y < low) { low = v.y; lowAt.copy(v) }
    }
    const cap = new THREE.Vector3(0, fg.capCentre, 0).applyMatrix4(basis)
    return { real, image, basis, lowAt, cap, x: 0, z: 0, g: HIGH, on: false, s: 0, wasDown: false }
  })
  const MIRROR = new THREE.Matrix4().makeScale(1, -1, 1)

  // the field lines: eight at every crossing
  const arcGeo = keep(new THREE.InstancedBufferGeometry())
  {
    const strip = new Float32Array((ARC_SEG + 1) * 2 * 3), idx = []
    for (let i = 0; i <= ARC_SEG; i++) {
      strip.set([i / ARC_SEG, -1, 0, i / ARC_SEG, 1, 0], i * 6)
      if (i < ARC_SEG) idx.push(i * 2, i * 2 + 1, i * 2 + 3, i * 2, i * 2 + 3, i * 2 + 2)
    }
    arcGeo.setAttribute('position', new THREE.BufferAttribute(strip, 3))
    arcGeo.setIndex(idx)
    const n = NC * NR * 8
    const a = new Float32Array(n * 3), b = new Float32Array(n * 3), h = new Float32Array(n)
    let k = 0
    for (let i = 0; i < NR; i++) for (let j = 0; j < NC; j++) {
      const x = -AX + (j + 0.5) * PITCH, z = -AZ + (i + 0.5) * PITCH
      for (const [r, hh] of [[1.45, 0.95], [2.25, 1.75]]) for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
        a.set([x + sx * r, 0.02, z], k * 3)
        b.set([x, 0.02, z + sz * r], k * 3)
        h[k++] = hh
      }
    }
    arcGeo.setAttribute('aA', new THREE.InstancedBufferAttribute(a, 3))
    arcGeo.setAttribute('aB', new THREE.InstancedBufferAttribute(b, 3))
    arcGeo.setAttribute('aH', new THREE.InstancedBufferAttribute(h, 1))
    arcGeo.instanceCount = n
  }
  const arcMat = keep(new THREE.ShaderMaterial({
    vertexShader: ARC_VERT, fragmentShader: ARC_FRAG,
    uniforms: { uCam: shared.uCam, uFocus: shared.uFocus, uC: { value: uC }, uRes: { value: new THREE.Vector2(1, 1) }, uHalf: { value: 1.5 }, uGain: { value: 0.3 } },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  }))
  const arcs = new THREE.Mesh(arcGeo, arcMat)
  arcs.frustumCulled = false
  arcs.renderOrder = 4
  scene.add(arcs)

  // the computed positions
  const dotGeo = keep(new THREE.InstancedBufferGeometry())
  dotGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3))
  dotGeo.setIndex([0, 1, 2, 0, 2, 3])
  const dotData = new Float32Array(DOTS * 4)
  const aD = new THREE.InstancedBufferAttribute(dotData, 4)
  aD.setUsage(THREE.DynamicDrawUsage)
  dotGeo.setAttribute('aD', aD)
  dotGeo.instanceCount = DOTS
  const dots = new THREE.Mesh(dotGeo, keep(new THREE.ShaderMaterial({
    vertexShader: DOT_VERT, fragmentShader: DOT_FRAG,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  })))
  dots.frustumCulled = false
  dots.renderOrder = 3
  scene.add(dots)

  // ---- the story's state ----
  let t = 0
  const cam = {}
  let steadyN = -1, steadyKeys = null
  // per finger: the point being reported (it lingers a moment after the finger
  // lifts) and, behind a sliding finger, the reports before it
  const heads = fingers.map(() => ({ x: 0, z: 0, i: 0, tracking: false, lt: 0, lx: 0, lz: 0 }))
  const trail = []                     // { x, z, t0 }
  const TRAIL_LIFE = 1.5

  function reset() {
    t = 0; steadyN = -1; steadyKeys = null
    trail.length = 0
    for (const h of heads) { h.i = 0; h.tracking = false }
    for (const f of fingers) { f.on = false; f.s = 0; f.g = HIGH; f.wasDown = false }
    dotData.fill(0); aD.needsUpdate = true
  }

  // one touch after another once the story is told: a tap, or a short slide
  function steady(n) {
    const r = rng(n + 11)
    const t0 = T_STEADY + n * STEADY_EVERY
    const x = lerp(-42, 42, r()), z = lerp(-26, 24, r())
    const keys = [
      { t: t0, x: x + 0.6, z: z - 5, g: HIGH },
      { t: t0 + 2.3, x, z, g: 0, e: 'down' },
      { t: t0 + 3.3, x, z, g: 0 },
    ]
    let end = t0 + 3.3, x1 = x, z1 = z
    if (n % 3 === 1) {
      const a = r() * 2 * Math.PI, L = 16 + 8 * r()
      x1 = Math.min(48, Math.max(-48, x + Math.cos(a) * L)); z1 = Math.min(30, Math.max(-30, z + Math.sin(a) * L))
      end += 2.4
      keys.push({ t: end, x: x1, z: z1, g: 0, via: [(x + x1) / 2 + (z1 - z) * 0.2, (z + z1) / 2 - (x1 - x) * 0.2] }, { t: end + 0.5, x: x1, z: z1, g: 0 })
      end += 0.5
    }
    keys.push({ t: end + 2.0, x: x1 + 0.5, z: z1 - 4, g: HIGH, e: 'up' })
    return keys
  }

  function pose(f, keys) {
    if (!keys || t < keys[0].t || t >= keys[keys.length - 1].t) { f.on = false; return }
    let k = 0
    while (t >= keys[k + 1].t) k++
    const a = keys[k], b = keys[k + 1]
    const u = (t - a.t) / (b.t - a.t)
    const e = u * u * (3 - 2 * u)
    if (b.via) {
      const v = 1 - e
      f.x = v * v * a.x + 2 * v * e * b.via[0] + e * e * b.x
      f.z = v * v * a.z + 2 * v * e * b.via[1] + e * e * b.z
    } else { f.x = lerp(a.x, b.x, e); f.z = lerp(a.z, b.z, e) }
    // coming down it slows as it nears the glass; going up it leaves slowly
    const eg = b.e === 'down' ? 1 - (1 - u) ** 2.6 : b.e === 'up' ? u ** 2.6 : e
    f.g = lerp(a.g, b.g, eg)
    f.on = true
  }

  const m4 = new THREE.Matrix4()
  function step(dt) {
    if (t < T_STEADY) pose(fingers[0], STORY[0])
    else {
      const n = Math.floor((t - T_STEADY) / STEADY_EVERY)
      if (n !== steadyN) { steadyN = n; steadyKeys = steady(n) }
      pose(fingers[0], steadyKeys)
    }
    pose(fingers[1], STORY[1])
    let nd = 0
    const put = (x, z, i, r) => { if (nd < DOTS) { dotData.set([x, z, i, r], nd * 4); nd++ } }
    fingers.forEach((f, k) => {
      const h = heads[k]
      f.real.visible = f.image.visible = f.on
      f.s = f.on ? Math.exp(-f.g / 3.6) : 0
      if (f.on) {
        // the mesh so that its lowest point is over (x, z), g above the glass
        m4.copy(f.basis).setPosition(f.x - f.lowAt.x, f.g - f.lowAt.y, f.z - f.lowAt.z)
        f.real.matrix.copy(m4)
        f.image.matrix.multiplyMatrices(MIRROR, m4)
        f.real.matrixWorldNeedsUpdate = f.image.matrixWorldNeedsUpdate = true
        const lit = 1 - sstep(14, HIGH, f.g)
        for (const m of [f.real, f.image]) { m.material.uniforms.uLit.value = lit; m.material.uniforms.uGlow.value = 0.10 + 0.30 * f.s }
        uC[k].set(f.x - f.lowAt.x + f.cap.x, f.g - f.lowAt.y + f.cap.y, f.z - f.lowAt.z + f.cap.z, TIP_R)
        uF[k].set(f.x, f.z, f.s, 0)
      } else {
        uC[k].set(0, 1e3, 0, 0)
        uF[k].set(0, 0, 0, 0)
      }
      const down = f.on && f.g < 0.05
      if (down && !f.wasDown && sound) tick({ freq: 1100, gain: 0.022, decay: 0.03, pan: Math.max(-0.7, Math.min(0.7, f.x / 60)) })
      f.wasDown = down
      // the point: there as soon as the change is large enough to place it
      const found = sstep(0.42, 0.62, f.s)
      if (found > 0) {
        if (!h.tracking) { h.tracking = true; h.lt = t; h.lx = f.x; h.lz = f.z }
        else if (t - h.lt >= TRAIL_EVERY) {
          if (Math.hypot(f.x - h.lx, f.z - h.lz) > 0.5) trail.push({ x: h.lx, z: h.lz, t0: t })
          h.lt = t; h.lx = f.x; h.lz = f.z
        }
        h.x = f.x; h.z = f.z
      } else h.tracking = false
      h.i = Math.max(found, h.i * Math.exp(-dt / 0.45))
      put(h.x, h.z, h.i, 4.2)
    })
    while (trail.length && t - trail[0].t0 > TRAIL_LIFE) trail.shift()
    for (const d of trail) {
      const age = (t - d.t0) / TRAIL_LIFE
      put(d.x, d.z, 0.55 * (1 - age) * (1 - age), 2.6)
    }
    for (let i = nd; i < DOTS; i++) dotData[i * 4 + 2] = 0
    aD.needsUpdate = true
  }

  // ---- size: the element's on-screen size (after Slidev's transform) ----
  let vw = 0, vh = 0
  function resize() {
    const r = container.getBoundingClientRect()
    const w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height))
    if (w === vw && h === vh) return
    vw = w; vh = h
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    // a narrower screen keeps the whole panel in view
    camera.fov = camera.aspect >= 16 / 9 ? FOV : 2 * Math.atan(Math.tan((FOV / 2) * Math.PI / 180) * (16 / 9) / camera.aspect) * 180 / Math.PI
    camera.updateProjectionMatrix()
    arcMat.uniforms.uRes.value.set(w * dpr, h * dpr)
    arcMat.uniforms.uHalf.value = Math.max(1.3, (1.9 * h * dpr) / 1080)
  }
  const ro = new ResizeObserver(resize)
  ro.observe(container)
  window.addEventListener('resize', resize)

  function frame() {
    camState(t, cam)
    const ce = Math.cos(cam.el)
    camera.position.set(cam.tx + cam.d * ce * Math.sin(cam.az), cam.d * Math.sin(cam.el), cam.tz + cam.d * ce * Math.cos(cam.az))
    camera.lookAt(cam.tx, 0, cam.tz)
    shared.uCam.value.copy(camera.position)
    shared.uFocus.value = cam.d
    // from far away the lines are small and close together: each a little fainter
    arcMat.uniforms.uGain.value = lerp(0.34, 0.20, sstep(Math.log(D0), Math.log(D1), Math.log(cam.d)))
    renderer.render(scene, camera)
  }

  let raf = 0, last = -1, frames = 0, running = false, dead = false
  function loop(ts) {
    raf = requestAnimationFrame(loop)
    const dt = last < 0 ? 0 : Math.min(Math.max((ts - last) / 1000, 0), 0.12)
    last = ts
    if ((++frames & 31) === 0) resize()
    t += dt
    step(dt)
    frame()
  }
  function setRunning(on) {
    if (dead || on === running) return
    running = on
    cancelAnimationFrame(raf)
    if (on) { last = -1; resize(); raf = requestAnimationFrame(loop) }
  }
  function restart() { reset(); resize(); step(0); frame() }

  const lost = (e) => { e.preventDefault(); setRunning(false); onLost?.() }
  canvasEl.addEventListener('webglcontextlost', lost)

  function dispose() {
    if (dead) return
    dead = true; running = false
    cancelAnimationFrame(raf)
    ro.disconnect()
    window.removeEventListener('resize', resize)
    canvasEl.removeEventListener('webglcontextlost', lost)
    for (const d of disposables) d.dispose()
    renderer.dispose()
    renderer.forceContextLoss()
  }

  reset()
  return { setPaused: (p) => setRunning(!p), restart, dispose }
}
