// What the World Wide Web is: documents on many computers, joined by links.
// The scene core, framework-free (three and ../kit/sound.js only; see
// README.md). The Slidev wrapper is components/WebScene.vue.
//
// What is on screen, all of it physical (units: about a metre, loosely):
//   - servers: small dark machines on the floor, each with a status light.
//     The first one is a black cube, the NeXT computer of the slide before;
//   - the network: thin dim fibres on the floor from machine to machine. It
//     is there from the start (the Internet is older than the Web);
//   - documents: pale sheets above the server that holds them, with lines of
//     text strokes. The light blue fragments are links (HTML);
//   - a click: a link brightens, a request leaves the reader's machine and
//     runs along the fibres to the server that holds the page (HTTP). The
//     page lifts off that server, and a copy of it comes back the same way
//     and is shown beside the page the reader was on, for a while;
//   - a thread: from the link to the page it points at, wherever that is (the
//     address, URL). The threads together are the Web; they stay.
//   - the camera: one continuous pull back, from one page over one machine
//     to the whole field (about 34 s), then a slow sway. Clicks come faster
//     and faster until about 30 s, then one now and then; a link followed
//     again sends a glint along its thread.
//
// createWebScene(canvas, container, { onLost, sound = true })
//   canvas     the <canvas> to draw into (WebGL2; throws without it)
//   container  the element whose on-screen size the canvas takes
//   onLost     called when the WebGL context is lost
//   sound      a very soft click per request (tick() from ../kit/sound.js)
// returns { setPaused(bool), restart(), dispose() }; it starts paused. The
// clock is the rAF timestamp, so a headless capture can drive it; the story
// is seeded, the same every time.
import * as THREE from 'three'
import { tick } from '../kit/sound.js'

// ---- the world --------------------------------------------------------------
const SEED = 20
const N_SERVERS = 34
const FIELD_X = 18, FIELD_Z = 11      // the field: an ellipse on the floor
const SEP = 3.9                       // least distance between two machines
const HERO = [-5.5, 4.0]              // the first server
const FAR = [0.9, -1.2]               // the server of the first request
const SHEET_W = 0.6, SHEET_H = 0.8
const ROWS = 15, CELLS = 16           // text rows on a sheet, cells in a row
const LINK_ROWS = [3, 6, 9, 12]       // the rows that can carry a link
const FACE = -14 * Math.PI / 180      // where the sheets face, on average

const MAX_THREADS = 230, THREAD_SEG = 26
const FIBRE_SEG = 14
const MAX_COPIES = 128
const MAX_SPRITES = 900

// ---- the camera move --------------------------------------------------------
const FOV = 32
const T_MOVE = 34
const DEG = Math.PI / 180
//            t     dist  elev  azim  towards the field's centre
const KEYS = [
  [0.0, 3.7, 6, -30, 0.0],
  [2.5, 4.1, 7, -28.5, 0.03],
  [6.0, 10.5, 15, -22, 0.42],
  [10.0, 14.0, 20, -17, 0.58],
  [18.0, 23.0, 27, -9, 0.85],
  [26.0, 32.0, 31.5, -3, 0.97],
  [T_MOVE, 37.0, 33, 0, 1.0],
]
const CENTRE = [0, 0.7, 0.4]

// ---- the story's clock ------------------------------------------------------
const FIRST = [2.4, 10.4, 12.8, 14.6, 16.0, 17.1]   // the first clicks, by hand
const RATE_PEAK = 11                  // clicks per second at the busiest
const T_CALM = 29.5                   // from here the clicks thin out
const RATE_CALM = 0.42                // "a pulse now and then"

const lerp = (a, b, s) => a + (b - a) * s
const clamp = (x, a, b) => Math.min(b, Math.max(a, x))
const sstep = (a, b, x) => { const u = clamp((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u) }
const easeOut = (x) => 1 - (1 - x) * (1 - x) * (1 - x)
const easeIO = (x) => x * x * (3 - 2 * x)

function mulberry(seed) {
  let a = seed >>> 0
  return () => {
    a = (a + 0x6D2B79F5) >>> 0
    let t = a
    t = Math.imul(t ^ (t >>> 15), t | 1)
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

// a monotone cubic through keys (no overshoot, so the pull back never reverses)
function curve(xs, ys) {
  const n = xs.length, h = [], d = [], m = new Array(n)
  for (let i = 0; i < n - 1; i++) { h[i] = xs[i + 1] - xs[i]; d[i] = (ys[i + 1] - ys[i]) / h[i] }
  m[0] = d[0]; m[n - 1] = 0
  for (let i = 1; i < n - 1; i++) {
    m[i] = d[i - 1] * d[i] <= 0 ? 0
      : (3 * (h[i - 1] + h[i])) / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i])
  }
  return (x) => {
    if (x <= xs[0]) return ys[0]
    if (x >= xs[n - 1]) return ys[n - 1]
    let i = 0
    while (x > xs[i + 1]) i++
    const s = (x - xs[i]) / h[i], s2 = s * s, s3 = s2 * s
    return (2 * s3 - 3 * s2 + 1) * ys[i] + (s3 - 2 * s2 + s) * h[i] * m[i]
      + (-2 * s3 + 3 * s2) * ys[i + 1] + (s3 - s2) * h[i] * m[i + 1]
  }
}
const KT = KEYS.map((k) => k[0])
const cLogD = curve(KT, KEYS.map((k) => Math.log(k[1])))
const cEl = curve(KT, KEYS.map((k) => k[2] * DEG))
const cAz = curve(KT, KEYS.map((k) => k[3] * DEG))
const cW = curve(KT, KEYS.map((k) => k[4]))

function camState(t, o) {
  const w = sstep(T_MOVE - 7, T_MOVE + 9, t)
  const ph = (t - T_MOVE) * (2 * Math.PI / 90)
  o.d = Math.exp(cLogD(t)) * (1 - w * 0.025 * (0.5 - 0.5 * Math.cos(ph * 0.8)))
  o.el = cEl(t) - w * 0.02 * (0.5 - 0.5 * Math.cos(ph * 0.6))
  o.az = cAz(t) + w * 0.055 * Math.sin(ph)
  const k = cW(t)
  o.tx = lerp(HERO[0], CENTRE[0], k)
  o.ty = lerp(0.84, CENTRE[1], k)
  o.tz = lerp(HERO[1], CENTRE[2], k)
  return o
}

// ---- shaders ----------------------------------------------------------------
const FOG = /* glsl */`
float fogAt(float dist, float focus) {
  return exp(-max(dist - focus * 1.2, 0.0) / (focus * 2.4));
}
`
// the machines: dark cases under a dim room light, their tops lit by the
// pages above them, a status light on the front
const SERVER_VERT = /* glsl */`
attribute vec3 aDim;
attribute vec3 aState;   // x the light the pages shed, y the status light, z the kind of case
varying vec3 vW;
varying vec3 vN;
varying vec3 vL;
varying vec3 vDim;
varying vec3 vState;
void main() {
  vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.0);
  vW = w.xyz;
  vN = normalize(mat3(instanceMatrix) * normal);
  vL = position * aDim;
  vDim = aDim * 0.5;
  vState = aState;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
const SERVER_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uFocus;
varying vec3 vW;
varying vec3 vN;
varying vec3 vL;
varying vec3 vDim;
varying vec3 vState;
${FOG}
void main() {
  vec3 toCam = uCam - vW;
  float dist = length(toCam);
  vec3 V = toCam / dist;
  vec3 N = normalize(vN);
  vec3 R = reflect(-V, N);
  float fres = pow(1.0 - max(dot(N, V), 0.0), 5.0);
  // which face, in the case's own axes, and how far from its edges
  vec3 a = abs(vL) / vDim;
  vec3 e3 = vDim - abs(vL);
  float edge; vec2 f; float front = 0.0;
  if (a.y > a.x && a.y > a.z) { edge = min(e3.x, e3.z); f = vL.xz; }
  else if (a.x > a.z) { edge = min(e3.y, e3.z); f = vL.zy; }
  else { edge = min(e3.x, e3.y); f = vL.xy; front = step(0.0, vL.z); }
  float lod = fwidth(vL.x) + fwidth(vL.y) + fwidth(vL.z);
  float fine = 1.0 - smoothstep(0.004, 0.02, lod);
  // a dim room: soft light from above, a weak key from the front left
  vec3 Lk = normalize(vec3(-0.45, 0.5, 0.74));
  float diff = 0.55 * max(N.y, 0.0) + 0.6 * max(dot(N, Lk), 0.0) + 0.22;
  float spec = pow(max(R.y, 0.0), 4.0) * 0.05 + pow(max(dot(R, Lk), 0.0), 18.0) * 0.07;
  vec3 col = vec3(0.80, 0.88, 1.0) * (0.030 * diff + spec * (0.25 + 0.75 * fres) + 0.02 * fres);
  // the pages above shed their light on the case
  col += vec3(0.78, 0.86, 1.0) * vState.x * (0.05 * max(N.y, 0.0) + 0.010);
  // the case's edges catch the light; ribs on the sides of a cube, a seam on the others
  col += vec3(0.80, 0.88, 1.0) * exp(-edge / 0.007) * 0.05 * (0.4 + diff) * fine;
  float side = step(a.y, max(a.x, a.z));
  if (vState.z < 0.5) {
    float rib = abs(fract(vL.y / 0.042) - 0.5);
    col *= 1.0 - side * fine * 0.45 * smoothstep(0.38, 0.5, rib);
  } else {
    float seam = smoothstep(0.006, 0.0, abs(vL.y - vDim.y * 0.35));
    col *= 1.0 - side * front * fine * 0.6 * seam;
  }
  // the status light, low on the front
  vec2 lp = f - vec2(vDim.x * 0.62, -vDim.y * 0.55);
  float led = (1.0 - smoothstep(0.011, 0.016, length(lp))) * front;
  col += vec3(0.55, 0.95, 0.80) * led * vState.y * 1.3;
  gl_FragColor = vec4(col * fogAt(dist, uFocus), 1.0);
}
`
// the light the pages shed on the floor around their machine
const POOL_VERT = /* glsl */`
attribute float aLit;
varying vec2 vQ;
varying float vLit;
varying vec3 vW;
void main() {
  vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.0);
  vQ = position.xy;
  vLit = aLit;
  vW = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
const POOL_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uFocus;
varying vec2 vQ;
varying float vLit;
varying vec3 vW;
${FOG}
void main() {
  float r = length(vQ) * 2.0;
  float a = pow(max(1.0 - r, 0.0), 2.2);
  gl_FragColor = vec4(vec3(0.70, 0.82, 1.0) * a * vLit * 0.055 * fogAt(length(uCam - vW), uFocus), 1.0);
}
`
// a page: pale paper, rows of ink strokes, up to four links
const SHEET_VERT = /* glsl */`
attribute vec2 aPage;    // x the page's seed, y how visible it is
attribute vec4 aLx;      // where each link starts, across the sheet (0..1)
attribute vec4 aLw;      // each link's width; 0 is no link in that row
attribute vec4 aLk;      // each link's glow
varying vec2 vUv;
varying vec2 vPage;
varying vec4 vLx;
varying vec4 vLw;
varying vec4 vLk;
varying vec3 vW;
varying vec3 vN;
void main() {
  vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.0);
  vUv = uv; vPage = aPage; vLx = aLx; vLw = aLw; vLk = aLk;
  vW = w.xyz;
  vN = normalize(mat3(instanceMatrix) * normal);
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
const SHEET_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uFocus;
varying vec2 vUv;
varying vec2 vPage;
varying vec4 vLx;
varying vec4 vLw;
varying vec4 vLk;
varying vec3 vW;
varying vec3 vN;
${FOG}
float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void main() {
  if (vPage.y <= 0.001) discard;
  float dist = length(uCam - vW);
  vec3 N = normalize(vN);
  float facing = gl_FrontFacing ? 1.0 : 0.0;
  vec2 uv = vUv;
  if (facing < 0.5) { N = -N; }
  float seed = floor(vPage.x + 0.5);
  // rows of text between the margins
  float ry = (0.90 - uv.y) / 0.80 * ${ROWS}.0;
  float row = floor(ry), fy = fract(ry);
  float cx = (uv.x - 0.10) / 0.80 * ${CELLS}.0;
  float cell = floor(cx);
  float fwy = fwidth(ry) + 1e-4, fwx = fwidth(cx) + 1e-4;
  float inside = step(0.0, ry) * step(ry, ${ROWS}.0) * step(0.0, cx) * step(cx, ${CELLS}.0);
  float title = step(row, 0.5);
  float gapRow = max(step(abs(row - 1.0), 0.5), step(0.84, hash(vec2(row * 1.7 + 3.0, seed))) * step(1.5, row));
  float last = step(0.84, hash(vec2((row + 1.0) * 1.7 + 3.0, seed)));   // the last line of a paragraph is shorter
  float len = mix(mix(${CELLS}.0 - 2.0 * hash(vec2(row, seed + 7.0)), 4.0 + 9.0 * hash(vec2(row, seed + 9.0)), last),
                  5.0 + floor(hash(vec2(seed, 1.0)) * 5.0), title);
  float word = step(0.17, hash(vec2(cell + row * 31.0, seed)));
  float half_ = mix(0.21, 0.36, title);
  float band = clamp((half_ - abs(fy - 0.5)) / fwy + 0.5, 0.0, 1.0);
  float ink = band * word * step(cell, len - 0.5) * (1.0 - gapRow) * inside;
  // the links
  float lk = 0.0, glow = 0.0, lit = 0.0;
  for (int j = 0; j < 4; j++) {
    float inRow = step(abs(row - (3.0 + 3.0 * float(j))), 0.5);
    float inX = clamp((uv.x - vLx[j]) / (fwx * 0.05) + 0.5, 0.0, 1.0) * clamp((vLx[j] + vLw[j] - uv.x) / (fwx * 0.05) + 0.5, 0.0, 1.0) * step(0.001, vLw[j]);
    float m = inRow * inX;
    lk = max(lk, m * band);
    glow += m * exp(-pow((fy - 0.5) / 0.3, 2.0));
    lit = max(lit, m * vLk[j]);
  }
  ink = max(ink * (1.0 - lk), 0.0);
  // far away the strokes dissolve into the page's grey
  float detail = 1.0 - smoothstep(0.55, 1.3, fwy);
  float cover = mix(0.30 * inside * (1.0 - gapRow), ink, detail);
  vec3 Lk = normalize(vec3(-0.35, 0.6, 0.72));
  float shade = 0.80 + 0.20 * max(dot(N, Lk), 0.0) + 0.06 * (uv.y - 0.5);
  vec3 paper = vec3(0.82, 0.88, 0.97) * 0.52 * shade;
  vec3 col = paper * (1.0 - 0.72 * cover * mix(0.35, 1.0, facing));
  col *= mix(0.6, 1.0, facing);
  // a link: light blue, brighter than the paper; brighter still when clicked
  vec3 blue = vec3(0.42, 0.72, 1.0);
  float keep = mix(0.55, 1.0, detail) * facing;
  col = mix(col, blue * (0.92 + 1.1 * lit) + vec3(0.6) * max(lit - 0.5, 0.0), lk * keep);
  col += blue * glow * (0.05 + 0.30 * lit) * (1.0 - lk) * facing;
  gl_FragColor = vec4(col * min(vPage.y, 1.7) * fogAt(dist, uFocus), 1.0);
}
`
// a fibre or a thread: a thin ribbon between A and B that faces the camera.
// aU is the place along the whole line (0..1) at A and at B; aP is the time
// it starts to be drawn, how long that takes, the time of its last glint and
// its strength.
const RIBBON_VERT = /* glsl */`
attribute vec3 aA;
attribute vec3 aB;
attribute vec2 aU;
attribute vec4 aP;
uniform vec2 uRes;
uniform float uHalf;
varying float vU;
varying float vS;
varying vec4 vP;
varying float vD;
void main() {
  vec4 va = viewMatrix * vec4(aA, 1.0);
  vec4 vb = viewMatrix * vec4(aB, 1.0);
  if (va.z > -0.12 || vb.z > -0.12 || aP.w <= 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec4 ca = projectionMatrix * va;
  vec4 cb = projectionMatrix * vb;
  vec2 dir = (cb.xy / cb.w - ca.xy / ca.w) * uRes;
  float len = length(dir);
  dir = len > 1e-4 ? dir / len : vec2(1.0, 0.0);
  vec2 nrm = vec2(-dir.y, dir.x);
  vec4 c = mix(ca, cb, position.x);
  c.xy += nrm * position.y * uHalf * 2.0 / uRes * c.w;
  vU = mix(aU.x, aU.y, position.x);
  vS = position.y;
  vP = aP;
  vD = -mix(va.z, vb.z, position.x);
  gl_Position = c;
}
`
const RIBBON_FRAG = /* glsl */`
precision highp float;
uniform float uT;
uniform float uFocus;
uniform vec3 uColor;
uniform float uBase;
varying float vU;
varying float vS;
varying vec4 vP;
varying float vD;
${FOG}
void main() {
  float prog = (uT - vP.x) / vP.y;
  if (vU > prog) discard;
  float tip = exp(-(prog - vU) * 9.0) * step(prog, 1.6);
  float fresh = exp(-max(uT - vP.x - vP.y, 0.0) / 3.0);
  float gu = (uT - vP.z) / 0.9;
  float glint = exp(-pow((vU - gu) / 0.07, 2.0)) * step(0.0, gu) * step(gu, 1.3);
  float prof = exp(-vS * vS * 4.5);
  float a = vP.w * prof * (uBase + 0.9 * tip + 0.45 * fresh + 1.3 * glint);
  gl_FragColor = vec4(uColor * a * sqrt(fogAt(vD, uFocus)), 1.0);
}
`
// a small light: a request, a page on its way, a status light's halo
const SPRITE_VERT = /* glsl */`
attribute vec3 aC;
attribute vec4 aS;      // radius in the world, least radius in pixels, brightness, sharpness
attribute vec3 aCol;
uniform vec2 uRes;
uniform float uProj;
varying vec2 vQ;
varying vec3 vCol;
varying float vK;
void main() {
  vec4 mv = viewMatrix * vec4(aC, 1.0);
  float dist = -mv.z;
  if (dist < 0.15 || aS.z <= 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  float px = max(aS.x * uProj / dist, aS.y);
  mv.z += min(0.09, dist * 0.4);   // a little towards the camera, so a surface does not cut the glow
  vec4 c = projectionMatrix * mv;
  c.xy += position.xy * px * 2.0 / uRes * c.w;
  vQ = position.xy;
  vCol = aCol * aS.z;
  vK = aS.w;
  gl_Position = c;
}
`
const SPRITE_FRAG = /* glsl */`
precision highp float;
varying vec2 vQ;
varying vec3 vCol;
varying float vK;
void main() {
  float r2 = dot(vQ, vQ);
  float a = max(exp(-r2 * vK) - exp(-vK), 0.0);
  gl_FragColor = vec4(vCol * a, 1.0);
}
`

// ---- the layout: where the machines stand, what they hold, how they are wired
function buildWorld() {
  const rnd = mulberry(SEED)
  const servers = [{ x: HERO[0], z: HERO[1] }, { x: FAR[0], z: FAR[1] }]
  // the camera's way out from the first page stays clear, and so does the first fibre
  const cdx = Math.sin(KEYS[0][3] * DEG), cdz = Math.cos(KEYS[0][3] * DEG)
  const hx = FAR[0] - HERO[0], hz = FAR[1] - HERO[1], hl = Math.hypot(hx, hz)
  for (let tries = 0; servers.length < N_SERVERS && tries < 6000; tries++) {
    const a = rnd() * 2 * Math.PI, r = Math.sqrt(rnd())
    const x = Math.cos(a) * r * FIELD_X, z = Math.sin(a) * r * FIELD_Z
    if (servers.some((s) => Math.hypot(s.x - x, s.z - z) < SEP)) continue
    const px = x - HERO[0], pz = z - HERO[1]
    const along = px * cdx + pz * cdz, across = Math.abs(px * cdz - pz * cdx)
    if (along > 0 && across < 2.6 + 0.3 * along) continue
    const u = clamp((px * hx + pz * hz) / (hl * hl), 0, 1)
    if (Math.hypot(px - hx * u, pz - hz * u) < 2.4) continue
    servers.push({ x, z })
  }
  const CASES = [[0.26, 0.62, 0.58], [0.66, 0.17, 0.60], [0.46, 0.46, 0.46], [0.55, 0.80, 0.70], [0.62, 0.11, 0.55], [0.30, 0.50, 0.50]]
  const pages = []
  servers.forEach((s, i) => {
    s.dim = i === 0 ? [0.5, 0.5, 0.5] : CASES[Math.floor(rnd() * CASES.length)]
    s.kind = i === 0 ? 0 : 1
    s.yaw = i === 0 ? -20 * DEG : FACE + (rnd() - 0.5) * 50 * DEG
    s.adj = []
    s.pages = []
    // the pages it holds, fanned above it
    const n = i === 0 ? 3 : i === 1 ? 3 : 2 + Math.floor(rnd() * 3.4)
    const SLOTS = i === 0
      ? [[0, 0.02, 0.56], [-1.05, 0.95, 0.74], [-0.45, 0.55, 1.62]]
      : [[0, 0.10, 0.58], [-0.95, 0.85, 0.72], [0.95, 0.85, 0.66], [-0.4, 0.5, 1.60], [0.5, 0.5, 1.68]]
    for (let k = 0; k < n; k++) {
      const [phi, rad, up] = SLOTS[k]
      const dir = s.yaw + phi
      const yaw = s.yaw + phi * 0.6 + (i === 0 && k === 0 ? 0 : (rnd() - 0.5) * 0.3)
      const tilt = i === 0 && k === 0 ? 0.07 : 0.10 + rnd() * 0.18
      const links = []
      const nl = i === 0 && k === 0 ? 3 : 2 + Math.floor(rnd() * 2.6)
      const rows = [0, 1, 2, 3].sort(() => rnd() - 0.5).slice(0, nl)
      for (let j = 0; j < 4; j++) {
        if (!rows.includes(j)) { links.push(null); continue }
        const wc = 3 + Math.floor(rnd() * 3), c0 = Math.floor(rnd() * (CELLS - wc - 3))
        links.push({ x0: 0.1 + (c0 / CELLS) * 0.8, w: (wc / CELLS) * 0.8, to: -1, thread: -1 })
      }
      const p = {
        server: i, seed: 1 + Math.floor(rnd() * 900), yaw, tilt, links,
        pos: new THREE.Vector3(s.x + Math.sin(dir) * rad, s.dim[1] + up + (k ? rnd() * 0.12 : 0), s.z + Math.cos(dir) * rad),
      }
      s.pages.push(pages.length)
      pages.push(p)
    }
  })
  // the hero page's links: three, well apart, the first one in the upper half
  pages[0].links = [
    { x0: 0.30, w: 0.25, to: -1, thread: -1 },
    { x0: 0.10, w: 0.20, to: -1, thread: -1 },
    null,
    { x0: 0.45, w: 0.30, to: -1, thread: -1 },
  ]
  pages[0].seed = 37

  // the fibres: each machine to its two nearest, then whatever joins the islands
  const edges = new Map()
  const key = (a, b) => (a < b ? a * 1000 + b : b * 1000 + a)
  const link = (a, b) => {
    if (a === b || edges.has(key(a, b))) return
    const A = servers[a], B = servers[b]
    const i0 = Math.min(a, b), i1 = Math.max(a, b)
    const P = servers[i0], Q = servers[i1]
    const dx = Q.x - P.x, dz = Q.z - P.z
    const off = (rnd() - 0.5) * 0.26
    const cx = (P.x + Q.x) / 2 - dz * off, cz = (P.z + Q.z) / 2 + dx * off
    const pts = new Float32Array((FIBRE_SEG + 1) * 3)
    let len = 0
    for (let s = 0; s <= FIBRE_SEG; s++) {
      const u = s / FIBRE_SEG, v = 1 - u
      pts[s * 3] = v * v * P.x + 2 * v * u * cx + u * u * Q.x
      pts[s * 3 + 1] = 0.014
      pts[s * 3 + 2] = v * v * P.z + 2 * v * u * cz + u * u * Q.z
      if (s) len += Math.hypot(pts[s * 3] - pts[s * 3 - 3], pts[s * 3 + 2] - pts[s * 3 - 1])
    }
    edges.set(key(a, b), { a: i0, b: i1, pts, len })
    A.adj.push(b); B.adj.push(a)
  }
  link(0, 1)
  const dist = (a, b) => Math.hypot(servers[a].x - servers[b].x, servers[a].z - servers[b].z)
  servers.forEach((s, i) => {
    const near = servers.map((_, j) => j).filter((j) => j !== i).sort((a, b) => dist(i, a) - dist(i, b))
    link(i, near[0]); link(i, near[1])
  })
  const comp = servers.map((_, i) => i)
  const find = (i) => (comp[i] === i ? i : (comp[i] = find(comp[i])))
  for (const e of edges.values()) comp[find(e.a)] = find(e.b)
  for (;;) {
    let best = null
    for (let a = 0; a < servers.length; a++) for (let b = a + 1; b < servers.length; b++) {
      if (find(a) !== find(b) && (!best || dist(a, b) < best[2])) best = [a, b, dist(a, b)]
    }
    if (!best) break
    link(best[0], best[1]); comp[find(best[0])] = find(best[1])
  }
  // the shortest way along the fibres, from every machine to every other
  const n = servers.length
  const next = []
  for (let src = 0; src < n; src++) {
    const d = new Array(n).fill(Infinity), prev = new Array(n).fill(-1), done = new Array(n).fill(false)
    d[src] = 0
    for (;;) {
      let u = -1
      for (let i = 0; i < n; i++) if (!done[i] && (u < 0 || d[i] < d[u])) u = i
      if (u < 0 || d[u] === Infinity) break
      done[u] = true
      for (const v of servers[u].adj) {
        const nd = d[u] + edges.get(key(u, v)).len
        if (nd < d[v]) { d[v] = nd; prev[v] = u }
      }
    }
    next.push(prev)      // prev[v]: the machine before v on the way from src
  }
  // the fibre route from a to b as one line of points
  function route(a, b) {
    const nodes = [b]
    while (nodes[0] !== a) nodes.unshift(next[a][nodes[0]])
    const out = []
    for (let i = 0; i + 1 < nodes.length; i++) {
      const e = edges.get(key(nodes[i], nodes[i + 1]))
      const fwd = e.a === nodes[i]
      for (let s = i ? 1 : 0; s <= FIBRE_SEG; s++) {
        const k = (fwd ? s : FIBRE_SEG - s) * 3
        out.push(e.pts[k], e.pts[k + 1], e.pts[k + 2])
      }
    }
    return out
  }
  return { servers, pages, edges: [...edges.values()], route, dist }
}

// a line of points one can walk along by distance
function makePath(arr) {
  const pts = Float32Array.from(arr), n = pts.length / 3
  const cum = new Float32Array(n)
  for (let i = 1; i < n; i++) {
    cum[i] = cum[i - 1] + Math.hypot(pts[i * 3] - pts[i * 3 - 3], pts[i * 3 + 1] - pts[i * 3 - 2], pts[i * 3 + 2] - pts[i * 3 - 1])
  }
  return { pts, cum, n, len: cum[n - 1] }
}
function along(path, s, out) {
  const { pts, cum, n } = path
  s = clamp(s, 0, path.len)
  let i = path.hint || 0
  if (i > n - 2 || cum[i] > s) i = 0
  while (i < n - 2 && cum[i + 1] < s) i++
  path.hint = i
  const seg = cum[i + 1] - cum[i]
  const u = seg > 1e-6 ? (s - cum[i]) / seg : 0
  out.set(lerp(pts[i * 3], pts[i * 3 + 3], u), lerp(pts[i * 3 + 1], pts[i * 3 + 4], u), lerp(pts[i * 3 + 2], pts[i * 3 + 5], u))
  return out
}

// ---- the scene --------------------------------------------------------------
export function createWebScene(canvasEl, container, { onLost, sound = true } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: false, powerPreference: 'high-performance' })
  if (!renderer.capabilities.isWebGL2) { renderer.dispose(); throw new Error('no WebGL2') }
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
  renderer.setPixelRatio(dpr)
  renderer.setClearColor(0x000000, 1)

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(FOV, 16 / 9, 0.1, 300)
  const disposables = []
  const keep = (x) => { disposables.push(x); return x }
  const shared = { uCam: { value: new THREE.Vector3() }, uFocus: { value: 3 } }

  const world = buildWorld()
  const { servers, pages } = world
  const NS = servers.length, NP = pages.length

  const m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), eu = new THREE.Euler(0, 0, 0, 'YXZ')
  const v3 = new THREE.Vector3(), v3b = new THREE.Vector3(), sc3 = new THREE.Vector3()
  const pose = (pos, yaw, tilt, s, out) => {
    eu.set(-tilt, yaw, 0)
    return out.compose(pos, q4.setFromEuler(eu), sc3.set(s, s, s))
  }

  // ---- machines ----
  const boxGeo = keep(new THREE.BoxGeometry(1, 1, 1))
  const aDim = new THREE.InstancedBufferAttribute(new Float32Array(NS * 3), 3)
  const aState = new THREE.InstancedBufferAttribute(new Float32Array(NS * 3), 3)
  aState.setUsage(THREE.DynamicDrawUsage)
  boxGeo.setAttribute('aDim', aDim); boxGeo.setAttribute('aState', aState)
  const boxes = new THREE.InstancedMesh(boxGeo, keep(new THREE.ShaderMaterial({
    vertexShader: SERVER_VERT, fragmentShader: SERVER_FRAG, uniforms: { ...shared },
  })), NS)
  boxes.frustumCulled = false
  const poolGeo = keep(new THREE.PlaneGeometry(1, 1))
  const aPool = new THREE.InstancedBufferAttribute(new Float32Array(NS), 1)
  aPool.setUsage(THREE.DynamicDrawUsage)
  poolGeo.setAttribute('aLit', aPool)
  const pools = new THREE.InstancedMesh(poolGeo, keep(new THREE.ShaderMaterial({
    vertexShader: POOL_VERT, fragmentShader: POOL_FRAG, uniforms: { ...shared },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  })), NS)
  pools.frustumCulled = false
  servers.forEach((s, i) => {
    eu.set(0, s.yaw, 0)
    boxes.setMatrixAt(i, m4.compose(v3.set(s.x, s.dim[1] / 2, s.z), q4.setFromEuler(eu), sc3.set(...s.dim)))
    aDim.setXYZ(i, ...s.dim)
    eu.set(-Math.PI / 2, 0, 0)
    pools.setMatrixAt(i, m4.compose(v3.set(s.x, 0.004, s.z), q4.setFromEuler(eu), sc3.set(5.5, 5.5, 1)))
    // the status light, in the world: low on the front of the case
    s.led = new THREE.Vector3(s.dim[0] * 0.31, -s.dim[1] * 0.275, s.dim[2] * 0.5 + 0.004)
      .applyAxisAngle(v3.set(0, 1, 0), s.yaw).add(v3b.set(s.x, s.dim[1] / 2, s.z))
    s.boost = 0; s.lit = 0
  })
  scene.add(pools, boxes)

  // ---- pages, and the copies of pages that readers hold ----
  const NSH = NP + MAX_COPIES
  const sheetGeo = keep(new THREE.PlaneGeometry(SHEET_W, SHEET_H))
  const aPage = new THREE.InstancedBufferAttribute(new Float32Array(NSH * 2), 2)
  const aLx = new THREE.InstancedBufferAttribute(new Float32Array(NSH * 4), 4)
  const aLw = new THREE.InstancedBufferAttribute(new Float32Array(NSH * 4), 4)
  const aLk = new THREE.InstancedBufferAttribute(new Float32Array(NSH * 4), 4)
  aPage.setUsage(THREE.DynamicDrawUsage); aLk.setUsage(THREE.DynamicDrawUsage)
  sheetGeo.setAttribute('aPage', aPage); sheetGeo.setAttribute('aLx', aLx)
  sheetGeo.setAttribute('aLw', aLw); sheetGeo.setAttribute('aLk', aLk)
  const sheets = new THREE.InstancedMesh(sheetGeo, keep(new THREE.ShaderMaterial({
    vertexShader: SHEET_VERT, fragmentShader: SHEET_FRAG, uniforms: { ...shared }, side: THREE.DoubleSide,
  })), NSH)
  sheets.instanceMatrix.setUsage(THREE.DynamicDrawUsage)
  sheets.frustumCulled = false
  scene.add(sheets)
  const writeLinks = (i, p) => {
    for (let j = 0; j < 4; j++) {
      aLx.array[i * 4 + j] = p.links[j] ? p.links[j].x0 : 0
      aLw.array[i * 4 + j] = p.links[j] ? p.links[j].w : 0
    }
    aLx.needsUpdate = aLw.needsUpdate = true
  }
  pages.forEach((p, i) => {
    p.rest = pose(p.pos, p.yaw, p.tilt, 1, new THREE.Matrix4())
    p.normal = new THREE.Vector3(0, 0, 1).transformDirection(p.rest)
    // where a thread leaves each link, and where a thread arrives on the page
    p.linkAt = p.links.map((l, j) => l && new THREE.Vector3(
      (l.x0 + l.w / 2 - 0.5) * SHEET_W, (0.9 - (LINK_ROWS[j] + 0.5) * 0.8 / ROWS - 0.5) * SHEET_H, 0.004).applyMatrix4(p.rest))
    p.top = new THREE.Vector3(0, SHEET_H * 0.34, 0.004).applyMatrix4(p.rest)
    aPage.setX(i, p.seed)
    writeLinks(i, p)
  })

  // ---- fibres and threads ----
  function ribbons(capacity, color, base) {
    const geo = keep(new THREE.InstancedBufferGeometry())
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0]), 3))
    geo.setIndex([0, 1, 2, 0, 2, 3])
    const A = new THREE.InstancedBufferAttribute(new Float32Array(capacity * 3), 3)
    const B = new THREE.InstancedBufferAttribute(new Float32Array(capacity * 3), 3)
    const U = new THREE.InstancedBufferAttribute(new Float32Array(capacity * 2), 2)
    const P = new THREE.InstancedBufferAttribute(new Float32Array(capacity * 4), 4)
    geo.setAttribute('aA', A); geo.setAttribute('aB', B); geo.setAttribute('aU', U); geo.setAttribute('aP', P)
    geo.instanceCount = 0
    const mat = keep(new THREE.ShaderMaterial({
      vertexShader: RIBBON_VERT, fragmentShader: RIBBON_FRAG,
      uniforms: {
        uT: { value: 0 }, uFocus: shared.uFocus, uRes: { value: new THREE.Vector2(1, 1) }, uHalf: { value: 2 },
        uColor: { value: new THREE.Vector3(...color) }, uBase: { value: base },
      },
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    }))
    const mesh = new THREE.Mesh(geo, mat)
    mesh.frustumCulled = false
    scene.add(mesh)
    return { geo, mat, A, B, U, P }
  }
  const fibres = ribbons(world.edges.length * FIBRE_SEG, [0.42, 0.56, 0.78], 0.20)
  world.edges.forEach((e, k) => {
    for (let s = 0; s < FIBRE_SEG; s++) {
      const i = k * FIBRE_SEG + s
      fibres.A.setXYZ(i, e.pts[s * 3], e.pts[s * 3 + 1], e.pts[s * 3 + 2])
      fibres.B.setXYZ(i, e.pts[s * 3 + 3], e.pts[s * 3 + 4], e.pts[s * 3 + 5])
      fibres.U.setXY(i, s / FIBRE_SEG, (s + 1) / FIBRE_SEG)
      fibres.P.setXYZW(i, -1e4, 1, -1e4, 1)
    }
  })
  fibres.geo.instanceCount = world.edges.length * FIBRE_SEG
  const threads = ribbons(MAX_THREADS * THREAD_SEG, [0.56, 0.80, 1.0], 0.30)
  threads.P.setUsage(THREE.DynamicDrawUsage)

  // ---- small lights ----
  const sprGeo = keep(new THREE.InstancedBufferGeometry())
  sprGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3))
  sprGeo.setIndex([0, 1, 2, 0, 2, 3])
  const sC = new THREE.InstancedBufferAttribute(new Float32Array(MAX_SPRITES * 3), 3)
  const sS = new THREE.InstancedBufferAttribute(new Float32Array(MAX_SPRITES * 4), 4)
  const sCol = new THREE.InstancedBufferAttribute(new Float32Array(MAX_SPRITES * 3), 3)
  for (const a of [sC, sS, sCol]) a.setUsage(THREE.DynamicDrawUsage)
  sprGeo.setAttribute('aC', sC); sprGeo.setAttribute('aS', sS); sprGeo.setAttribute('aCol', sCol)
  const sprMat = keep(new THREE.ShaderMaterial({
    vertexShader: SPRITE_VERT, fragmentShader: SPRITE_FRAG,
    uniforms: { uRes: { value: new THREE.Vector2(1, 1) }, uProj: { value: 1 } },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  }))
  const sprites = new THREE.Mesh(sprGeo, sprMat)
  sprites.frustumCulled = false
  sprites.renderOrder = 2
  scene.add(sprites)
  let nSpr = 0, pxScale = 1
  const spr = (p, rad, minPx, bright, sharp, r, g, b) => {
    if (nSpr >= MAX_SPRITES || bright <= 0) return
    sC.setXYZ(nSpr, p.x, p.y, p.z)
    sS.setXYZW(nSpr, rad, minPx * pxScale, bright, sharp)
    sCol.setXYZ(nSpr, r, g, b)
    nSpr++
  }

  // ---- the story's state ----
  const cam = {}
  let t = 0, rnd = mulberry(SEED + 1)
  let events = [], reveals = [], glows = [], copies = [], freeCopies = []
  let nThreads = 0, clicks = 0, nextAt = 0
  const threadList = []      // { a, slot, b } of each thread, in order
  const vis = new Float32Array(NP)       // 0 not yet asked for, 1 there
  const shown = new Uint8Array(NP)

  function reset() {
    t = 0; rnd = mulberry(SEED + 1)
    events = []; reveals = []; glows = []; copies = []
    freeCopies = Array.from({ length: MAX_COPIES }, (_, i) => MAX_COPIES - 1 - i)
    nThreads = 0; clicks = 0; nextAt = FIRST[0]
    threadList.length = 0
    threads.geo.instanceCount = 0
    vis.fill(0); shown.fill(0)
    aLk.array.fill(0)
    m4.makeScale(0, 0, 0)
    for (let i = 0; i < NSH; i++) { sheets.setMatrixAt(i, i < NP ? pages[i].rest : m4); aPage.setY(i, 0) }
    for (const p of pages) for (const l of p.links) if (l) { l.to = -1; l.thread = -1; l.busy = false }
    for (const s of servers) { s.boost = 0; s.lit = 0 }
    // the one page there from the start
    vis[0] = 1; shown[0] = 1; aPage.setY(0, 1)
    sheets.instanceMatrix.needsUpdate = aPage.needsUpdate = aLk.needsUpdate = true
  }

  const rate = (time) => (time < T_CALM
    ? Math.min(RATE_PEAK, 1.1 * Math.exp(0.25 * (time - FIRST[FIRST.length - 1])))
    : RATE_CALM + (RATE_PEAK - RATE_CALM) * Math.exp(-(time - T_CALM) / 1.1))

  // pick by weight from a list
  function pick(list, weight) {
    let sum = 0
    const w = list.map((x) => { const v = weight(x); sum += v; return v })
    if (sum <= 0) return -1
    let r = rnd() * sum
    for (let i = 0; i < list.length; i++) { r -= w[i]; if (r <= 0) return list[i] }
    return list[list.length - 1]
  }
  const all = pages.map((_, i) => i)
  const freeSlot = (p) => { for (let j = 0; j < 4; j++) if (p.links[j] && p.links[j].to < 0 && !p.links[j].busy) return j; return -1 }
  const serverShown = (s) => servers[s].pages.some((i) => shown[i])

  // who clicks what: a page that is there, a free link on it, and the page it points at
  function choose() {
    const n = clicks
    if (n === 0) return [0, 0, servers[1].pages[0]]
    let a = -1, b = -1
    const follow = nThreads >= MAX_THREADS || (t > T_CALM + 3 && rnd() < 0.5)
    if (follow && threadList.length) {
      const th = threadList[Math.floor(rnd() * threadList.length)]
      if (!pages[th.a].links[th.slot].busy) return [th.a, th.slot, th.b]
    }
    if (nThreads >= MAX_THREADS) return null
    if (n === 1) a = 0
    else if (n === 2) a = servers[1].pages[0]
    else a = pick(all, (i) => (vis[i] >= 1 && freeSlot(pages[i]) >= 0 ? 1 : 0))
    if (a < 0) return null
    const slot = n === 1 ? 3 : freeSlot(pages[a])
    if (slot < 0) return null
    const sa = pages[a].server
    const fresh = rnd() < 0.86
    if (fresh) {
      b = pick(all, (i) => (shown[i] || pages[i].server === sa ? 0
        : Math.exp(-world.dist(sa, pages[i].server) / (n < 8 ? 3.5 : 6.5)) * (serverShown(pages[i].server) ? 1 : 3.5)))
    }
    if (b < 0) b = pick(all, (i) => (vis[i] >= 1 && pages[i].server !== sa ? Math.exp(-world.dist(sa, pages[i].server) / 9) : 0))
    if (b < 0) return null
    return [a, slot, b]
  }

  function launch(t0) {
    const c = choose()
    clicks++
    if (!c) return
    const [a, slot, b] = c
    const A = pages[a], B = pages[b], link = A.links[slot]
    const sa = A.server, sb = B.server
    const v = clamp(0.33 * camState(t0, {}).d, 3.0, 14)
    const k = clamp(3.4 / v, 0.3, 1)
    const req = makePath(world.route(sa, sb))
    const isNew = link.to < 0
    link.to = b; link.busy = true
    shown[b] = 1
    const e = {
      a, slot, b, sa, sb, req, k, isNew, pan: clamp(servers[sa].x / FIELD_X, -1, 1) * 0.6,
      t0, tSend: t0 + 0.3 * k,
    }
    e.tArrive = e.tSend + req.len / v
    e.tDepart = e.tArrive + (vis[b] >= 1 ? 0.3 : 0.85) * k
    // the page's copy comes back: off the page, down to the fibre, along it, up beside the reader's page
    const side = slot % 2 ? -1 : 1
    e.land = new THREE.Vector3(side * (SHEET_W + 0.07), -0.05, 0.16).applyMatrix4(A.rest)
    const hop = 0.24, r = req, L = r.len, cut = Math.min(1.1, L * 0.3)
    const pts = []
    const p0 = B.pos, pa = along(r, L - cut, new THREE.Vector3()), pc = along(r, L, new THREE.Vector3())
    for (let s = 0; s < 8; s++) {
      const u = s / 8, w = 1 - u
      pts.push(w * w * p0.x + 2 * w * u * pc.x + u * u * pa.x, w * w * p0.y + 2 * w * u * (hop + 0.5) + u * u * hop, w * w * p0.z + 2 * w * u * pc.z + u * u * pa.z)
    }
    const steps = Math.max(2, Math.ceil((L - 2 * cut) / 0.35))
    for (let s = 0; s <= steps; s++) { along(r, L - cut - (L - 2 * cut) * (s / steps), v3); pts.push(v3.x, hop, v3.z) }
    const pb = along(r, cut, new THREE.Vector3()), pd = along(r, cut * 0.25, new THREE.Vector3())
    for (let s = 1; s <= 8; s++) {
      const u = s / 8, w = 1 - u
      pts.push(w * w * pb.x + 2 * w * u * lerp(pd.x, e.land.x, 0.5) + u * u * e.land.x, w * w * hop + 2 * w * u * (hop + 0.1) + u * u * e.land.y, w * w * pb.z + 2 * w * u * lerp(pd.z, e.land.z, 0.5) + u * u * e.land.z)
    }
    e.back = makePath(pts)
    const v2 = clamp(0.33 * camState(e.tDepart, {}).d, 3.0, 14)
    e.tBack = e.tDepart + e.back.len / v2
    e.show = lerp(9, 2.6, sstep(15, 24, t0)) + (t0 > T_CALM ? 4 * sstep(T_CALM, T_CALM + 5, t0) : 0)
    events.push(e)
    glows.push({ a, slot, t0, t1: e.tBack })
    servers[sa].boost = 1
    if (sound) tick({ freq: 2500, gain: 0.016, decay: 0.022, pan: e.pan, maxPerSec: 6 })
  }

  // the thread from a link to the page it points at: out of the page, up and over, down onto the other
  function addThread(e) {
    const i = nThreads++
    const A = pages[e.a], B = pages[e.b]
    const P0 = A.linkAt[e.slot], P3 = B.top
    const d = P0.distanceTo(P3)
    const C1 = v3.copy(P0).addScaledVector(A.normal, 0.32 + 0.02 * d)
    C1.y += 0.45 + 0.07 * d
    const C2 = v3b.copy(P3).addScaledVector(B.normal, 0.28 + 0.02 * d)
    C2.y += 0.5 + 0.15 * d
    let px = P0.x, py = P0.y, pz = P0.z
    for (let s = 1; s <= THREAD_SEG; s++) {
      const u = s / THREAD_SEG, w = 1 - u
      const b0 = w * w * w, b1 = 3 * w * w * u, b2 = 3 * w * u * u, b3 = u * u * u
      const x = b0 * P0.x + b1 * C1.x + b2 * C2.x + b3 * P3.x
      const y = b0 * P0.y + b1 * C1.y + b2 * C2.y + b3 * P3.y
      const z = b0 * P0.z + b1 * C1.z + b2 * C2.z + b3 * P3.z
      const k = i * THREAD_SEG + s - 1
      threads.A.setXYZ(k, px, py, pz); threads.B.setXYZ(k, x, y, z)
      threads.U.setXY(k, (s - 1) / THREAD_SEG, u)
      threads.P.setXYZW(k, e.tBack, 1.15 * Math.max(e.k, 0.45), -1e4, 1)
      px = x; py = y; pz = z
    }
    threads.A.needsUpdate = threads.B.needsUpdate = threads.U.needsUpdate = threads.P.needsUpdate = true
    threads.geo.instanceCount = nThreads * THREAD_SEG
    A.links[e.slot].thread = i
    threadList.push({ a: e.a, slot: e.slot, b: e.b })
  }
  function glint(i, at) {
    for (let s = 0; s < THREAD_SEG; s++) threads.P.setZ(i * THREAD_SEG + s, at)
    threads.P.needsUpdate = true
  }

  const BLUE = [0.45, 0.74, 1.0], WHITE = [0.86, 0.93, 1.0], LED = [0.55, 0.95, 0.80]

  function step(dt) {
    // new clicks
    while (nextAt <= t) {
      launch(nextAt)
      nextAt = clicks < FIRST.length ? FIRST[clicks] : nextAt + (0.8 + 0.4 * rnd()) / rate(nextAt)
    }
    nSpr = 0
    let sheetMoved = false, pageDirty = false, linkDirty = false
    const far = sstep(8, 30, cam.d)          // far away the small lights are held at a least size

    // each click in flight
    let left = 0
    for (const e of events) {
      const A = pages[e.a], B = pages[e.b]
      // the request, along the fibres
      if (t >= e.tSend && t < e.tArrive) {
        const s = ((t - e.tSend) / (e.tArrive - e.tSend)) * e.req.len
        const tail = e.req.len * 0.012 + 0.10 / e.k
        along(e.req, s, v3); v3.y += 0.03
        spr(v3, 0.20, 5, 0.34, 3.2, ...BLUE)
        spr(v3, 0.05, 1.7, 1.25, 2.6, ...WHITE)
        for (let j = 1; j <= 4; j++) {
          along(e.req, s - tail * j, v3); v3.y += 0.03
          if (s - tail * j > 0) spr(v3, 0.04, 1.4, 0.75 * Math.pow(0.6, j), 2.6, ...BLUE)
        }
      }
      // it arrives: the page lifts off its server (or, if it is there already, answers with a flash)
      if (!e.arrived && t >= e.tArrive) {
        e.arrived = true
        servers[e.sb].boost = 1
        reveals.push({ p: e.b, t0: e.tArrive, dur: e.tDepart - e.tArrive, lift: vis[e.b] < 1 })
      }
      // the copy on its way back
      if (t >= e.tDepart) {
        if (e.copy === undefined) {
          e.copy = freeCopies.length ? freeCopies.pop() : -1
          if (e.copy >= 0) {
            const ci = NP + e.copy
            aPage.setX(ci, B.seed)
            writeLinks(ci, B)
            for (let j = 0; j < 4; j++) aLk.array[ci * 4 + j] = 0
            linkDirty = true
          }
        }
        const u = clamp((t - e.tDepart) / (e.tBack - e.tDepart), 0, 1)
        const s = (0.15 * u + 0.85 * easeIO(u)) * e.back.len
        along(e.back, s, v3)
        if (u < 1) {
          spr(v3, 0.16, 4, 0.22 + 0.25 * far, 3.0, ...WHITE)
          if (far > 0.05) spr(v3, 0.04, 1.6, 1.1 * far, 2.6, ...WHITE)
        }
        if (e.copy >= 0) {
          const ci = NP + e.copy
          const size = lerp(0.40, 1, Math.max(1 - sstep(0, 0.16, u), sstep(0.80, 1, u)))
          const yaw = lerp(B.yaw, A.yaw, easeIO(u)), tilt = lerp(B.tilt, A.tilt, u)
          sheets.setMatrixAt(ci, pose(u >= 1 ? e.land : v3, yaw, tilt, size, m4))
          aPage.setY(ci, 1.3)
          sheetMoved = pageDirty = true
        }
      }
      if (t >= e.tBack) {
        // it is back: the reader holds the page, and the link now has its thread
        A.links[e.slot].busy = false
        if (e.isNew && nThreads < MAX_THREADS) addThread(e)
        else if (A.links[e.slot].thread >= 0) glint(A.links[e.slot].thread, e.tBack)
        if (e.copy >= 0) copies.push({ i: e.copy, t0: e.tBack, show: e.show })
        continue
      }
      events[left++] = e
    }
    events.length = left

    // pages lifting off their server, or answering
    left = 0
    for (const r of reveals) {
      const p = pages[r.p], age = t - r.t0
      let v
      if (r.lift) {
        const u = clamp(age / r.dur, 0, 1), g = easeOut(u)
        const s = servers[p.server]
        v3.set(lerp(s.x, p.pos.x, g), lerp(s.dim[1] + 0.05, p.pos.y, g), lerp(s.z, p.pos.z, g))
        sheets.setMatrixAt(r.p, pose(v3, p.yaw, lerp(1.2, p.tilt, g), lerp(0.25, 1, g), m4))
        sheetMoved = true
        v = Math.max(0.02, sstep(0, 0.5, u)) * (1 + 0.6 * Math.exp(-Math.max(age - r.dur, 0) / 0.9))
        if (u >= 1) vis[r.p] = 1
      } else {
        v = 1 + 0.55 * Math.exp(-age / 0.6)
      }
      const done = age > r.dur + 4
      aPage.setY(r.p, done ? 1 : v)
      pageDirty = true
      if (done) { if (r.lift) sheets.setMatrixAt(r.p, p.rest); continue }
      reveals[left++] = r
    }
    reveals.length = left

    // the copies readers hold: shown for a while, then put away
    left = 0
    for (const c of copies) {
      const age = t - c.t0
      const v = (1 + 0.3 * Math.exp(-age / 0.8)) * (1 - sstep(c.show, c.show + 2.2, age))
      aPage.setY(NP + c.i, v)
      pageDirty = true
      if (age > c.show + 2.2) {
        sheets.setMatrixAt(NP + c.i, m4.makeScale(0, 0, 0)); sheetMoved = true
        freeCopies.push(c.i)
        continue
      }
      copies[left++] = c
    }
    copies.length = left

    // the links: clicked bright, then the steady glow of a link that has its thread
    left = 0
    for (const g of glows) {
      const up = sstep(0, 0.18, t - g.t0)
      const v = t < g.t1 ? up : 0.42 + 0.58 * Math.exp(-(t - g.t1) / 1.6)
      aLk.array[g.a * 4 + g.slot] = v
      linkDirty = true
      if (t < g.t1) {
        const k = 0.5 + 0.5 * Math.exp(-(t - g.t0) / 0.5)
        spr(pages[g.a].linkAt[g.slot], 0.17, 4.5, 0.5 * up * k, 3.0, ...BLUE)
      }
      if (t > g.t1 + 9) { aLk.array[g.a * 4 + g.slot] = 0.42; continue }
      glows[left++] = g
    }
    glows.length = left

    // the machines: status lights, and the light their pages shed
    for (let i = 0; i < NS; i++) {
      const s = servers[i]
      s.boost *= Math.exp(-dt / 0.35)
      let n = 0
      for (const p of s.pages) n += Math.min(vis[p], 1)
      s.lit += (Math.min(n / 2.5, 1.2) - s.lit) * (1 - Math.exp(-dt / 0.8))
      const led = 0.55 + 1.6 * s.boost
      aState.setXYZ(i, s.lit, led, s.kind)
      aPool.setX(i, 0.12 + s.lit)
      spr(s.led, 0.012, 1.1, (0.25 + 0.75 * far) * led, 2.6, ...LED)
      spr(s.led, 0.13, 3.2, 0.10 * led, 3.0, ...LED)
    }
    aState.needsUpdate = aPool.needsUpdate = true
    if (sheetMoved) sheets.instanceMatrix.needsUpdate = true
    if (pageDirty) aPage.needsUpdate = true
    if (linkDirty) aLk.needsUpdate = true
    sprGeo.instanceCount = nSpr
    sC.needsUpdate = sS.needsUpdate = sCol.needsUpdate = true
  }

  // ---- size: the element's on-screen size (after any CSS transform) ----
  let vw = 0, vh = 0
  function resize() {
    const r = container.getBoundingClientRect()
    const w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height))
    if (w === vw && h === vh) return
    vw = w; vh = h
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    // a narrower screen keeps the whole field in view
    camera.fov = camera.aspect >= 16 / 9 ? FOV : 2 * Math.atan(Math.tan((FOV / 2) * DEG) * (16 / 9) / camera.aspect) / DEG
    camera.updateProjectionMatrix()
    const W = w * dpr, Hh = h * dpr
    pxScale = Hh / 1080
    for (const m of [fibres.mat, threads.mat, sprMat]) m.uniforms.uRes.value.set(W, Hh)
    fibres.mat.uniforms.uHalf.value = Math.max(1.4, 1.9 * pxScale)
    threads.mat.uniforms.uHalf.value = Math.max(1.5, 2.2 * pxScale)
    sprMat.uniforms.uProj.value = (0.5 * Hh) / Math.tan((camera.fov / 2) * DEG)
  }
  const ro = new ResizeObserver(resize)
  ro.observe(container)
  window.addEventListener('resize', resize)

  function frame() {
    const ce = Math.cos(cam.el)
    camera.position.set(cam.tx + cam.d * ce * Math.sin(cam.az), cam.ty + cam.d * Math.sin(cam.el), cam.tz + cam.d * ce * Math.cos(cam.az))
    camera.lookAt(cam.tx, cam.ty, cam.tz)
    shared.uCam.value.copy(camera.position)
    shared.uFocus.value = cam.d
    fibres.mat.uniforms.uT.value = threads.mat.uniforms.uT.value = t
    renderer.render(scene, camera)
  }

  let raf = 0, last = -1, frames = 0, running = false, dead = false
  function loop(ts) {
    raf = requestAnimationFrame(loop)
    const dt = last < 0 ? 0 : clamp((ts - last) / 1000, 0, 0.12)
    last = ts
    if ((++frames & 31) === 0) resize()
    t += dt
    camState(t, cam)
    step(dt)
    frame()
  }
  function setRunning(on) {
    if (dead || on === running) return
    running = on
    cancelAnimationFrame(raf)
    if (on) { last = -1; resize(); raf = requestAnimationFrame(loop) }
  }
  function restart() { reset(); resize(); camState(0, cam); step(0); frame() }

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
    boxes.dispose(); pools.dispose(); sheets.dispose()
    renderer.dispose()
    renderer.forceContextLoss()
  }

  reset()
  camState(0, cam)
  return { setPaused: (p) => setRunning(!p), restart, dispose }
}
