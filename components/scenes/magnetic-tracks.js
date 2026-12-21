// Tracks in a magnetic field, and how Anderson read his 1932 photograph: the
// scene core, framework-free (three only; see README.md). The Slidev wrapper
// is components/MagneticTracksScene.vue.
//
// What is on screen, all of it physical (units: centimetres):
//   - a cloud chamber seen through its window: a glass cylinder 15 cm across
//     and 3 cm deep, lit from the left, a few stray droplets in the vapour,
//     and a 6 mm lead plate across the middle (Anderson's chamber);
//   - the magnetic field, along the line of sight and into the picture: a
//     faint lattice of small crosses on the back wall, nothing else;
//   - tracks, drawn as the droplets that condense along a particle's path:
//       1.4 s   a photon (unseen) converts below the plate: an electron curls
//               one way, a positron the other, each a helix that ends on a
//               window
//       9.5 s   three negative particles heading the same way: a fast one
//               that barely bends and goes through the plate, a slower one on
//               a quarter circle, a slow electron that spirals inward, its
//               track thicker as it slows
//       24 s    Anderson's track: up from below on a 14 cm radius, through
//               the plate, on above on a 5 cm radius (63 MeV and 23 MeV in
//               his 1.5 T). The tighter half is the later half, so it went
//               upward, and for that direction the curl is a positive charge
//     earlier tracks sink and disperse, as droplets do; the last one stays;
//   - the camera: one continuous move from a close oblique look under the
//     plate, up past it, to the whole chamber face-on like the photograph
//     (34 s), then a slow sway.
//
// createMagneticTracksScene(canvas, container, { onLost })
//   canvas     the <canvas> to draw into (WebGL2; throws without it)
//   container  the element whose on-screen size the canvas takes
//   onLost     called when the WebGL context is lost
// returns { setPaused(bool), restart(), dispose() }; it starts paused. The
// picture is a function of the story time alone (the clock is the rAF
// timestamp), so a headless capture can drive it and a restart is exact.
import * as THREE from 'three'

// ---- the chamber ------------------------------------------------------------
const R = 7.5            // inner radius
const ZH = 1.5           // half depth
const PH = 0.3           // half thickness of the lead plate

// ---- the story ----------------------------------------------------------------
const T_PAIR = 1.4
const T_FAST = 9.5, T_MED = 12.2, T_SLOW = 15.0
const T_FADE1 = 14.5     // the pair starts to disperse
const T_FADE2 = 20.0     // the three tracks
const T_AND = 24.0       // Anderson's track enters
const FADE = 5.0         // s, a track's dispersal

// ---- the camera move ----------------------------------------------------------
const T_MOVE = 34
const FOV = 30
const K0 = { x: 3.0, y: -2.2, d: 12.5, az: 0.60, el: -0.16 }
const K1 = { x: 0.4, y: 3.3, d: 25, az: -0.34, el: 0.18 }
const K2 = { x: 0, y: 0, d: 31.5, az: 0, el: 0 }

const sstep = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u) }
const smoother = (x) => x * x * x * (x * (x * 6 - 15) + 10)
const G0 = smoother(0.12)
// a quadratic through a (s = 0), m (s = 0.5) and b (s = 1)
const thru = (a, m, b, s) => { const c = 2 * m - (a + b) / 2; return (1 - s) * (1 - s) * a + 2 * s * (1 - s) * c + s * s * b }

// camera state at story time t: already moving at t = 0, at rest at T_MOVE,
// then a slow sway that fades in around the end of the move
function camState(t, o) {
  const u = Math.min(Math.max(t, 0) / T_MOVE, 1)
  const s = (smoother(0.12 + 0.88 * u) - G0) / (1 - G0)
  const w = sstep(T_MOVE - 8, T_MOVE + 8, t)
  const ph = (t - T_MOVE) * (2 * Math.PI / 70)
  o.x = thru(K0.x, K1.x, K2.x, s)
  o.y = thru(K0.y, K1.y, K2.y, s)
  o.d = Math.exp(thru(Math.log(K0.d), Math.log(K1.d), Math.log(K2.d), s)) * (1 - w * 0.025 * (0.5 - 0.5 * Math.cos(ph * 0.8)))
  o.az = thru(K0.az, K1.az, K2.az, s) + w * 0.045 * Math.sin(ph)
  o.el = thru(K0.el, K1.el, K2.el, s) + w * 0.02 * Math.sin(ph * 0.7)
  return o
}

// ---- the tracks -----------------------------------------------------------------
function rng(seed) {
  let a = seed >>> 0
  const f = () => {
    a = (a + 0x6D2B79F5) >>> 0
    let x = Math.imul(a ^ (a >>> 15), 1 | a)
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296
  }
  f.gauss = () => Math.sqrt(-2 * Math.log(1 - f())) * Math.cos(2 * Math.PI * f())
  return f
}

const DS = 0.02
// A charged particle in the field (along -z): its heading in the picture
// plane turns by ds / r per step, anticlockwise for a positive charge
// (sign +1), clockwise for a negative one; `lam` is its pitch out of the
// plane (a helix). It ends on the glass, on the lead, or when it has stopped.
// `scatter` adds the small random kicks of a slow particle in the gas.
function trace({ x, y, z = 0, phi, lam = 0, sign, radius, len = 60, scatter = 0 }, rnd) {
  const p = []
  const cl = Math.cos(lam), sl = Math.sin(lam)
  let s = 0
  for (;;) {
    p.push(x, y, z)
    const r = radius(s)
    if (r < 0.05 || s >= len) break
    phi += (sign * DS * cl) / r + (scatter ? scatter * rnd.gauss() * Math.sqrt(DS) / r : 0)
    x += Math.cos(phi) * cl * DS; y += Math.sin(phi) * cl * DS; z += sl * DS
    s += DS
    if (x * x + y * y > (R - 0.04) * (R - 0.04) || Math.abs(z) > ZH - 0.02 || Math.abs(y) < PH) break
  }
  return p
}
// the same path run backwards from its last point (to find where a track
// that reaches the plate at a given point came in)
function traceBack(o, rnd) {
  const p = trace({ ...o, phi: o.phi + Math.PI, lam: -(o.lam || 0), sign: -o.sign }, rnd)
  const q = []
  for (let i = p.length - 3; i >= 0; i -= 3) q.push(p[i], p[i + 1], p[i + 2])
  return q
}

const DEG = Math.PI / 180

// every droplet of every track: where, when it condenses, when its track
// starts to disperse, how big
function buildTracks() {
  const rnd = rng(1932)
  const pos = [], aA = [], aJ = []
  // droplets along a path. birth(u) is when the particle passes the fraction u
  // of the path; ion(u) the ionisation there, relative to a fast particle
  function beads(p, { t0, dur, birth = (u) => u, ion = () => 1, fade = 1e6, dens = 105 }) {
    const n = p.length / 3 - 1
    let acc = rnd(), clump = 1
    for (let i = 0; i < n; i++) {
      const u = i / n
      if (i % 6 === 0) clump = 0.45 + 1.1 * rnd()          // droplets come in clusters
      acc += dens * DS * ion(u) * clump
      while (acc >= 1) {
        acc -= 1
        const f = rnd(), k = i * 3
        pos.push(p[k] + (p[k + 3] - p[k]) * f, p[k + 1] + (p[k + 4] - p[k + 1]) * f, p[k + 2] + (p[k + 5] - p[k + 2]) * f)
        const big = rnd() < 0.13
        const size = big ? 0.075 + 0.07 * rnd() * rnd() : 0.036 + 0.03 * rnd()
        aA.push(t0 + dur * birth(u + f / n), fade, size, rnd())
        const j = 0.014 * Math.sqrt(ion(u))
        aJ.push(rnd.gauss() * j, rnd.gauss() * j, rnd.gauss() * j)
      }
    }
    return t0 + dur
  }

  // 1. a photon from above converts in the gas under the plate: the positron
  // (anticlockwise) and the electron (clockwise) share its energy unequally
  // and leave with opposite pitch, each ending on a window
  const V = { x: 2.7, y: -2.05, z: 0.15 }
  beads(trace({ ...V, phi: -93 * DEG, lam: 0.118, sign: +1, radius: (s) => 1.6 * Math.exp(-s / 34), len: 11.4 }, rnd),
    { t0: T_PAIR, dur: 3.2, fade: T_FADE1 })
  beads(trace({ ...V, phi: -87 * DEG, lam: -0.172, sign: -1, radius: (s) => 1.0 * Math.exp(-s / 16), len: 9.2 }, rnd),
    { t0: T_PAIR, dur: 2.7, fade: T_FADE1 })

  // 2. three negative particles heading the same way, down and to the left.
  // The fast one (a muon) keeps its curve through the lead
  const H = -110 * DEG
  const fastA = trace({ x: 3.25, y: 6.72, z: 0.5, phi: H, lam: -0.03, sign: -1, radius: () => 90 }, rnd)
  let k = fastA.length - 3
  const tA = beads(fastA, { t0: T_FAST, dur: 1.25, fade: T_FADE2, dens: 85 })
  const fastB = trace({ x: fastA[k] - 0.22, y: -PH - 0.001, z: fastA[k + 2] - 0.02, phi: H - 0.08, lam: -0.03, sign: -1, radius: () => 80 }, rnd)
  beads(fastB, { t0: tA + 0.1, dur: 1.4, fade: T_FADE2, dens: 85 })
  // the slower one: a quarter circle to the wall
  beads(trace({ x: 0.5, y: 7.44, z: -0.3, phi: H, lam: 0.035, sign: -1, radius: () => 6 }, rnd),
    { t0: T_MED, dur: 2.3, fade: T_FADE2 })
  // the slow electron, knocked on in the gas: it loses its energy to the gas,
  // so the circle shrinks to a stop, and it ionises more as it slows
  const L = 14.5
  beads(trace({ x: 5.9, y: 3.15, z: -0.35, phi: H, lam: 0.05, sign: -1, radius: (s) => 1.5 * Math.pow(Math.max(1 - s / L, 0), 0.55), len: L, scatter: 0.05 }, rnd),
    { t0: T_SLOW, dur: 4.4, birth: (u) => 1 - Math.pow(1 - Math.min(u, 1), 1 / 1.7), ion: (u) => 1 + 2.2 * u * u, fade: T_FADE2 })

  // 3. Anderson's positron. Below the plate a 14 cm radius, reaching the lead
  // 18 degrees off the vertical; above it 5 cm (the plate also scattered it a
  // little). In the lead itself nothing is seen.
  const below = traceBack({ x: -0.75, y: -PH - 0.001, z: 0.1, phi: 72 * DEG, lam: 0.012, sign: +1, radius: () => 14 }, rnd)
  const tB = beads(below, { t0: T_AND, dur: 3.3 })
  const above = trace({ x: -0.55, y: PH + 0.001, z: 0.11, phi: 84 * DEG, lam: 0.012, sign: +1, radius: () => 5 }, rnd)
  beads(above, { t0: tB + 0.45, dur: 3.7 })

  return { pos: new Float32Array(pos), aA: new Float32Array(aA), aJ: new Float32Array(aJ) }
}

// the stray droplets of the vapour
function buildMist(n) {
  const rnd = rng(7)
  const pos = new Float32Array(n * 3), aS = new Float32Array(n * 2)
  for (let i = 0; i < n; i++) {
    let x, y
    do { x = (rnd() * 2 - 1) * R; y = (rnd() * 2 - 1) * R } while (x * x + y * y > (R - 0.15) * (R - 0.15) || Math.abs(y) < PH + 0.05)
    pos[i * 3] = x; pos[i * 3 + 1] = y; pos[i * 3 + 2] = (rnd() * 2 - 1) * (ZH - 0.1)
    aS[i * 2] = 0.03 + 0.06 * rnd() * rnd(); aS[i * 2 + 1] = rnd()
  }
  return { pos, aS }
}

// ---- shaders ------------------------------------------------------------------
const LIGHT = /* glsl */`
// the lamp: to the left, a little above and in front
const vec3 Ldir = vec3(-0.794, 0.348, 0.497);
float lampAt(vec3 w) { return mix(1.0, 0.5, clamp((w.x + 7.5) / 15.0, 0.0, 1.0)); }
float hash(vec2 c) { return fract(sin(dot(c, vec2(127.1, 311.7))) * 43758.5453); }
float vnoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}
`
const VERT = /* glsl */`
varying vec3 vW;
varying vec3 vN;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vW = w.xyz;
  vN = mat3(modelMatrix) * normal;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
// rolled lead sheet: dull grey, streaked along its length, a soft sheen
const PLATE_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
varying vec3 vW;
varying vec3 vN;
${LIGHT}
void main() {
  vec3 N = normalize(vN);
  vec3 V = normalize(uCam - vW);
  // across the rolling direction (x) the streaks are fine, along it long
  float q = vW.y * 1.3 + vW.z;
  float along = vnoise(vec2(vW.x * 0.45, q * 9.0)) * 0.5 + vnoise(vec2(vW.x * 1.3 + 7.0, q * 31.0)) * 0.3 + vnoise(vec2(vW.x * 3.1, q * 90.0)) * 0.2;
  float blot = vnoise(vW.xy * 1.7 + vW.z * 1.3) * 0.6 + vnoise(vW.xz * 6.0 + vW.y * 5.0) * 0.4;
  float grain = hash(floor(vW.xy * 260.0) + floor(vW.z * 260.0));
  vec3 alb = vec3(0.285, 0.295, 0.32) * (0.80 + 0.20 * along + 0.16 * blot + 0.05 * grain);
  float lamp = lampAt(vW);
  float nl = max(dot(N, Ldir), 0.0);
  float sp = pow(max(dot(N, normalize(Ldir + V)), 0.0), 14.0) * (0.10 + 0.14 * along);
  // what the dark chamber gives back from below and behind
  float amb = 0.11 + 0.05 * max(-N.y, 0.0);
  vec3 col = alb * (amb + 0.95 * nl * lamp) + vec3(0.78, 0.86, 1.0) * sp * lamp;
  // the worn upper edges of the sheet catch the lamp
  float edge = smoothstep(${(PH - 0.035).toFixed(3)}, ${PH.toFixed(3)}, vW.y) * smoothstep(${(ZH - 0.06).toFixed(3)}, ${(ZH - 0.02).toFixed(3)}, abs(vW.z));
  col += vec3(0.78, 0.86, 1.0) * edge * (0.05 + 0.08 * along) * lamp;
  gl_FragColor = vec4(col, 1.0);
}
`
// the glass: the inside of the cylinder (uRing 0) and the two rims (uRing 1)
const GLASS_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uRing;
varying vec3 vW;
varying vec3 vN;
${LIGHT}
void main() {
  vec3 V = normalize(uCam - vW);
  vec3 N = normalize(vN);
  if (uRing < 0.5) N = -normalize(vec3(vW.xy, 0.0));
  float nl = max(dot(N, Ldir), 0.0);
  float sp = pow(max(dot(N, normalize(Ldir + V)), 0.0), mix(20.0, 40.0, uRing));
  float fres = pow(1.0 - max(dot(N, V), 0.0), 3.0);
  // where the lamp shines in through the wall
  float entry = pow(max(dot(normalize(vW.xy), normalize(Ldir.xy)), 0.0), 10.0);
  vec3 tint = vec3(0.72, 0.84, 1.0);
  vec3 col = tint * (0.006 + 0.030 * nl + 0.05 * sp + 0.022 * fres + 0.05 * entry * (1.0 - uRing));
  col += tint * uRing * (0.03 + 0.22 * sp + 0.05 * nl);
  gl_FragColor = vec4(col, 1.0);
}
`
// the back wall: black, with the field's crosses (the field points into it)
const BACK_FRAG = /* glsl */`
precision highp float;
varying vec3 vW;
void main() {
  const float STEP = 1.25;
  vec2 f = (fract(vW.xy / STEP) - 0.5) * STEP;
  vec2 r = vec2(f.x + f.y, f.x - f.y) * 0.7071;
  float px = max(fwidth(vW.x), fwidth(vW.y)) + 1e-5;
  const float ARM = 0.105;
  const float LW = 0.011;
  float d = min(length(vec2(max(abs(r.x) - ARM, 0.0), r.y)), length(vec2(max(abs(r.y) - ARM, 0.0), r.x)));
  float c = (1.0 - smoothstep(LW, LW + px, d)) * min(1.0, 0.35 + 2.0 * LW / px);
  float rad = length(vW.xy);
  c *= 1.0 - smoothstep(6.3, 7.1, rad);
  vec3 col = vec3(0.0045, 0.0055, 0.0075) * (1.0 - 0.5 * smoothstep(3.0, 7.5, rad));
  col += vec3(0.30, 0.52, 1.0) * c * 0.17;
  gl_FragColor = vec4(col, 1.0);
}
`
// a droplet of a track. aA: when it condenses, when its track starts to
// disperse, its size (cm), a random number. aJ: its offset from the path
const BEAD_VERT = /* glsl */`
attribute vec4 aA;
attribute vec3 aJ;
uniform float uT;
uniform float uScale;
uniform float uMinPx;
uniform float uMaxPx;
varying float vA;
void main() {
  float age = uT - aA.x;
  if (age < 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 1.0; vA = 0.0; return; }
  float gone = max(uT - aA.y, 0.0);
  float live = 1.0 - smoothstep(0.0, ${FADE.toFixed(1)}, gone);
  if (live <= 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 1.0; vA = 0.0; return; }
  // droplets drift apart a little, then sink and disperse
  vec3 p = position + aJ * (1.0 + 0.5 * sqrt(min(age, 5.0)) + 1.7 * gone * (0.4 + aA.w));
  p.y -= (0.014 + 0.014 * aA.w) * gone * gone;
  vec4 mv = viewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float grow = smoothstep(0.0, 0.25, age);
  float size = aA.z * (0.55 + 0.45 * grow) * (1.0 + 0.2 * gone) * uScale / -mv.z;
  float a = grow * (1.0 + 1.1 * exp(-age / 0.35)) * live * live;
  a *= 0.9 + 0.1 * sin(uT * (1.1 + 1.7 * aA.w) + aA.w * 60.0);
  if (size < uMinPx) { a *= (size * size) / (uMinPx * uMinPx); size = uMinPx; }
  // close up a droplet stays a droplet, not a ball
  size = min(size, uMaxPx * (0.6 + 6.0 * aA.z));
  gl_PointSize = size;
  vA = a;
}
`
const MIST_VERT = /* glsl */`
attribute vec2 aS;
uniform float uT;
uniform float uScale;
uniform float uMinPx;
varying float vA;
void main() {
  float ph = aS.y * 6.283;
  vec3 p = position + vec3(sin(uT * 0.11 + ph * 3.0), sin(uT * 0.07 + ph * 5.0), cos(uT * 0.09 + ph * 2.0)) * 0.12;
  vec4 mv = viewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float size = aS.x * uScale / -mv.z;
  // lit from the left
  float a = (0.16 + 0.40 * aS.y * aS.y) * mix(1.0, 0.30, clamp((p.x + 7.5) / 15.0, 0.0, 1.0));
  if (size < uMinPx) { a *= (size * size) / (uMinPx * uMinPx); size = uMinPx; }
  gl_PointSize = size;
  vA = a;
}
`
const DROP_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCol;
varying float vA;
void main() {
  vec2 c = gl_PointCoord - 0.5;
  float r2 = dot(c, c) * 4.0;
  if (r2 > 1.0) discard;
  float g = exp(-r2 * 5.5) * 0.9 + exp(-r2 * 1.6) * 0.1 * (1.0 - r2);
  gl_FragColor = vec4(uCol * vA * g, 1.0);
}
`

export function createMagneticTracksScene(canvasEl, container, { onLost } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: false, powerPreference: 'high-performance' })
  if (!renderer.capabilities.isWebGL2) { renderer.dispose(); throw new Error('no WebGL2') }
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
  renderer.setPixelRatio(dpr)
  renderer.setClearColor(0x000000, 1)

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(FOV, 16 / 9, 0.5, 120)
  const disposables = []
  const keep = (x) => { disposables.push(x); return x }
  const uCam = { value: new THREE.Vector3() }

  // the chamber: back wall, glass cylinder, its two rims, the lead plate
  const back = new THREE.Mesh(keep(new THREE.CircleGeometry(R, 96)), keep(new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: BACK_FRAG })))
  back.position.z = -ZH
  scene.add(back)

  const glass = (ring, side) => keep(new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: GLASS_FRAG, side,
    uniforms: { uCam, uRing: { value: ring } },
  }))
  const wallGeo = keep(new THREE.CylinderGeometry(R, R, ZH * 2, 128, 1, true))
  wallGeo.rotateX(Math.PI / 2)
  scene.add(new THREE.Mesh(wallGeo, glass(0, THREE.BackSide)))
  const rimGeo = keep(new THREE.TorusGeometry(R + 0.03, 0.06, 8, 192))
  const rimMat = glass(1, THREE.FrontSide)
  for (const z of [-ZH, ZH]) {
    const rim = new THREE.Mesh(rimGeo, rimMat)
    rim.position.z = z
    scene.add(rim)
  }

  const plate = new THREE.Mesh(
    keep(new THREE.BoxGeometry(2 * Math.sqrt(R * R - PH * PH) - 0.02, PH * 2, ZH * 2 - 0.04)),
    keep(new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: PLATE_FRAG, uniforms: { uCam } })),
  )
  scene.add(plate)

  // the droplets
  const drops = { uT: { value: 0 }, uScale: { value: 1 }, uMinPx: { value: 1.5 }, uMaxPx: { value: 9 } }
  const dropMat = (vertexShader, col) => keep(new THREE.ShaderMaterial({
    vertexShader, fragmentShader: DROP_FRAG,
    uniforms: { ...drops, uCol: { value: new THREE.Vector3(...col) } },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  }))
  const mist = buildMist(1100)
  const mistGeo = keep(new THREE.BufferGeometry())
  mistGeo.setAttribute('position', new THREE.BufferAttribute(mist.pos, 3))
  mistGeo.setAttribute('aS', new THREE.BufferAttribute(mist.aS, 2))
  const mistPts = new THREE.Points(mistGeo, dropMat(MIST_VERT, [0.62, 0.78, 1.0]))
  mistPts.frustumCulled = false
  scene.add(mistPts)

  const tr = buildTracks()
  const trGeo = keep(new THREE.BufferGeometry())
  trGeo.setAttribute('position', new THREE.BufferAttribute(tr.pos, 3))
  trGeo.setAttribute('aA', new THREE.BufferAttribute(tr.aA, 4))
  trGeo.setAttribute('aJ', new THREE.BufferAttribute(tr.aJ, 3))
  const trPts = new THREE.Points(trGeo, dropMat(BEAD_VERT, [0.84, 0.92, 1.0]))
  trPts.frustumCulled = false
  scene.add(trPts)

  let t = 0
  const cam = {}
  let vw = 0, vh = 0, fovTan = Math.tan((FOV / 2) * Math.PI / 180)
  function resize() {
    const r = container.getBoundingClientRect()
    const w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height))
    if (w === vw && h === vh) return
    vw = w; vh = h
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    // a narrow screen keeps the whole chamber in view
    fovTan = Math.tan((FOV / 2) * Math.PI / 180) * Math.max(1, 1.12 / camera.aspect)
    camera.fov = 2 * Math.atan(fovTan) * 180 / Math.PI
    camera.updateProjectionMatrix()
    drops.uScale.value = (h * dpr) / (2 * fovTan)
    drops.uMinPx.value = Math.max(1.5, (2.0 * h * dpr) / 1080)
    drops.uMaxPx.value = (9.0 * h * dpr) / 1080
  }
  const ro = new ResizeObserver(resize)
  ro.observe(container)
  window.addEventListener('resize', resize)

  function frame() {
    camState(t, cam)
    const ce = Math.cos(cam.el)
    camera.position.set(cam.x + cam.d * ce * Math.sin(cam.az), cam.y + cam.d * Math.sin(cam.el), cam.d * ce * Math.cos(cam.az))
    camera.lookAt(cam.x, cam.y, 0)
    uCam.value.copy(camera.position)
    drops.uT.value = t
    renderer.render(scene, camera)
  }

  let raf = 0, last = -1, frames = 0, running = false, dead = false
  function loop(ts) {
    raf = requestAnimationFrame(loop)
    const dt = last < 0 ? 0 : Math.min(Math.max((ts - last) / 1000, 0), 0.12)
    last = ts
    if ((++frames & 31) === 0) resize()
    t += dt
    frame()
  }
  function setRunning(on) {
    if (dead || on === running) return
    running = on
    cancelAnimationFrame(raf)
    if (on) { last = -1; resize(); raf = requestAnimationFrame(loop) }
  }
  function restart() { t = 0; resize(); frame() }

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

  return { setPaused: (p) => setRunning(!p), restart, dispose }
}
