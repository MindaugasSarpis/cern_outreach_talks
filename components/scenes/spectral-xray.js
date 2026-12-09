// Why a Medipix detector gives colour X-rays: the scene core, framework-free
// (three only; see README.md). The Slidev wrapper is
// components/SpectralXrayScene.vue.
//
// What is on screen, all of it physical (lengths in arbitrary units, not to scale):
//   - an X-ray tube on the left: photons leave its window one by one, with a
//     spread of energies (three bands here: low, middle, high);
//   - a wrist-like object in the beam: a translucent sleeve of soft tissue,
//     two bones (dense shell, marrow inside) and one thin vessel filled with a
//     contrast agent. Each photon is followed along its own ray: it is
//     absorbed or passes with the probability the materials on that ray give
//     its energy band (bone takes the low energies; the contrast agent has an
//     absorption edge and takes the high band; soft tissue takes little).
//     An absorbed photon ends where it was absorbed;
//   - a hybrid pixel detector on the right (48 x 48 pixels drawn), which counts
//     the photons that arrive. Its picture is computed from those counts, with
//     counting noise, in three steps:
//       1. every photon adds the same to its pixel: a grey shadow;
//       2. from T_SORT the pixel sorts each photon by energy into three
//          counters, drawn as three bars in the pixel (warm, green, blue);
//       3. the three counts of a pixel are compared (a 3 x 3 inversion of the
//          attenuation matrix: tissue, bone, contrast agent), and each
//          material gets its own colour: tissue a muted warm red, bone a cool
//          white, the contrast agent cyan.
//   - the camera: one continuous move from the side of the beam line to
//     facing the detector (about 27 s), then a slow sway.
//
// The drawn photons are a sample: the counters also take the many photons not
// drawn (the same probabilities, per pixel). The beam starts thin and thickens.
//
// createSpectralXrayScene(canvas, container, { onLost })
//   canvas     the <canvas> to draw into (WebGL2; throws without it)
//   container  the element whose on-screen size the canvas takes
//   onLost     called when the WebGL context is lost
// returns { setPaused(bool), restart(), dispose() }; it starts paused. The
// clock is the rAF timestamp, so a headless capture can drive it.
import * as THREE from 'three'

// ---- the set-up -------------------------------------------------------------
const N = 48                    // pixels a side (drawn large; a Medipix3 has 256)
const CHIP = 10                 // the pixel matrix, edge
const HALF = CHIP / 2
const PITCH = CHIP / N
const XS = -17                  // the tube's focal spot, on the beam axis (x)
const XD = 20                   // the sensor's face
const SPAN = XD - XS
const SPEED = 22                // units/s a drawn photon travels
const FLIGHT = SPAN / SPEED

// the story
const T_ON = 0.4                // the first photon leaves
const T_ARR = T_ON + FLIGHT     // the first photon arrives
const T_SORT = 12               // the pixels start sorting by energy
const T_MAT0 = 20.5, T_MAT1 = 26.5   // the material colours come in
const X_FULL_G = 110            // open-beam counts per band at which the grey picture is fully lit
const X_FULL_B = 1700           // the same for the three bars

// the camera move
const T_MOVE = 27
const FOV = 40
const TAN = Math.tan((FOV / 2) * Math.PI / 180)
const D0 = 36, D1 = (HALF / 0.9) / TAN     // at rest the matrix takes 90 % of the height
const AZ0 = 64 * Math.PI / 180, EL0 = 12 * Math.PI / 180
const TX0 = 1.6, TX1 = XD

const lerp = (a, b, s) => a + (b - a) * s
const sstep = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u) }
const smoother = (x) => x * x * x * (x * (x * 6 - 15) + 10)
const G0 = smoother(0.12)
const gauss = () => {
  const u = 1 - Math.random(), v = Math.random()
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v)
}

// ---- the object: cross-sections at height y (the hand is up) -----------------
const sleeveAz = (y) => 1.5 + 0.85 * (1 - Math.exp(-(((y + 0.6) / 5.5) ** 2)))   // across the beam
const sleeveAx = (y) => 0.72 * sleeveAz(y)                                        // along the beam
const spread = (y) => 0.07 * sstep(1.5, -3.0, y)
const BONES = [
  { cx: 0.08, cz: (y) => -0.62 - spread(y), r: (y) => 0.42 + 0.15 * sstep(0.2, 3.4, y) },
  { cx: -0.06, cz: (y) => 0.54 + spread(y), r: (y) => 0.33 + 0.08 * sstep(0.8, 2.8, y) },
]
const MARROW = 0.6              // inner radius of the dense shell, of the outer
const VESSEL_CX = -0.3, VESSEL_R = 0.13
const vesselCz = (y) => 1.28 + 0.06 * Math.sin(0.55 * y + 0.4)

// attenuation per unit length: rows are the energy bands (low, middle, high),
// columns the materials (soft tissue, bone, contrast agent)
const MU = [
  [0.17, 2.3, 1.6],
  [0.125, 0.9, 0.6],
  [0.10, 0.42, 4.6],
]

// the line from the focal spot to (XD, yd, zd), cut with an ellipse in the
// x-z plane: the x of the two crossings in out[k], out[k + 1]
function cut(kz, cx, cz, rx, rz, out, k) {
  const q = kz * (cx - XS) - cz
  const a = 1 / (rx * rx) + (kz * kz) / (rz * rz)
  const b = (2 * kz * q) / (rz * rz)
  const c = (q * q) / (rz * rz) - 1
  const disc = b * b - 4 * a * c
  if (disc <= 0) return false
  const s = Math.sqrt(disc)
  out[k] = cx + (-b - s) / (2 * a)
  out[k + 1] = cx + (-b + s) / (2 * a)
  return true
}
// what that ray crosses: len[0..2] the lengths in tissue, bone, contrast agent;
// seg the x-intervals (sleeve; up to four of bone shell; vessel)
const RAY = { len: [0, 0, 0], sleeve: [0, 0], bone: new Float64Array(8), nb: 0, vessel: [0, 0], hasV: false, hit: false, kz: 0, ky: 0 }
const TMP = [0, 0, 0, 0]
function trace(yd, zd) {
  const o = RAY
  const kz = zd / SPAN, ky = yd / SPAN
  const lf = Math.sqrt(1 + kz * kz + ky * ky)
  o.kz = kz; o.ky = ky; o.nb = 0; o.hasV = false
  o.len[0] = o.len[1] = o.len[2] = 0
  const y0 = ky * -XS
  o.hit = cut(kz, 0, 0, sleeveAx(y0), sleeveAz(y0), o.sleeve, 0)
  if (!o.hit) return o
  let tissue = o.sleeve[1] - o.sleeve[0], bone = 0
  for (const B of BONES) {
    const yb = ky * (B.cx - XS), r = B.r(yb), cz = B.cz(yb)
    if (!cut(kz, B.cx, cz, r, r, TMP, 0)) continue
    tissue -= TMP[1] - TMP[0]
    if (cut(kz, B.cx, cz, r * MARROW, r * MARROW, TMP, 2)) {
      o.bone[o.nb * 2] = TMP[0]; o.bone[o.nb * 2 + 1] = TMP[2]; o.nb++
      o.bone[o.nb * 2] = TMP[3]; o.bone[o.nb * 2 + 1] = TMP[1]; o.nb++
      bone += TMP[2] - TMP[0] + TMP[1] - TMP[3]
      tissue += TMP[3] - TMP[2]      // marrow counts as soft tissue
    } else {
      o.bone[o.nb * 2] = TMP[0]; o.bone[o.nb * 2 + 1] = TMP[1]; o.nb++
      bone += TMP[1] - TMP[0]
    }
  }
  const yv = ky * (VESSEL_CX - XS)
  if (cut(kz, VESSEL_CX, vesselCz(yv), VESSEL_R, VESSEL_R, o.vessel, 0)) {
    o.hasV = true
    o.len[2] = (o.vessel[1] - o.vessel[0]) * lf
    tissue -= o.vessel[1] - o.vessel[0]
  }
  o.len[0] = Math.max(tissue, 0) * lf
  o.len[1] = bone * lf
  return o
}

// ---- the camera -------------------------------------------------------------
// already moving at t = 0, at rest at T_MOVE, then a slow sway
function camState(t, o) {
  const u = Math.min(Math.max(t, 0) / T_MOVE, 1)
  const s = (smoother(0.12 + 0.88 * u) - G0) / (1 - G0)
  const w = sstep(T_MOVE - 7, T_MOVE + 7, t)
  const ph = (t - T_MOVE) * (2 * Math.PI / 70)
  o.az = lerp(AZ0, 0, s) + w * 0.03 * Math.sin(ph)
  o.el = lerp(EL0, 0, s) + w * 0.012 * Math.sin(ph * 0.7 + 1)
  o.d = Math.exp(lerp(Math.log(D0), Math.log(D1), s)) * (1 + w * 0.012 * (0.5 - 0.5 * Math.cos(ph * 0.8)))
  o.tx = lerp(TX0, TX1, s)
  return o
}

// ---- shaders ----------------------------------------------------------------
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
// Metal, board, bone: a key light from above the camera's side, a weak back light
const SOLID_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform vec3 uBase;
uniform float uSpec;
uniform float uEnds;     // > 0: fades to black towards the ends (|y|)
uniform float uPool;     // > 0: lit only around the detector's axis (y-z)
varying vec3 vW;
varying vec3 vN;
void main() {
  vec3 V = normalize(uCam - vW);
  vec3 Nn = normalize(vN);
  if (dot(Nn, V) < 0.0) Nn = -Nn;
  vec3 L1 = normalize(vec3(-0.35, 0.72, 0.60));
  vec3 L2 = normalize(vec3(0.55, 0.25, -0.80));
  float d1 = max(dot(Nn, L1), 0.0), d2 = max(dot(Nn, L2), 0.0);
  float sp = pow(max(dot(Nn, normalize(L1 + V)), 0.0), 36.0);
  float fres = pow(1.0 - max(dot(Nn, V), 0.0), 4.0);
  vec3 col = uBase * (0.05 + 0.80 * d1 + 0.22 * d2) + vec3(0.80, 0.89, 1.0) * uSpec * (sp + 0.22 * fres);
  if (uEnds > 0.0) col *= 1.0 - smoothstep(uEnds * 0.55, uEnds, abs(vW.y));
  if (uPool > 0.0) col *= exp(-dot(vW.yz, vW.yz) / uPool);
  gl_FragColor = vec4(col, 1.0);
}
`
// The soft tissue: a clear sleeve, seen by its rim
const SLEEVE_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
varying vec3 vW;
varying vec3 vN;
void main() {
  vec3 V = normalize(uCam - vW);
  vec3 Nn = normalize(vN);
  float nv = abs(dot(Nn, V));
  if (dot(Nn, V) < 0.0) Nn = -Nn;
  vec3 L1 = normalize(vec3(-0.35, 0.72, 0.60));
  float sp = pow(max(dot(Nn, normalize(L1 + V)), 0.0), 60.0);
  float a = 0.030 + 0.30 * pow(1.0 - nv, 2.4) + 0.25 * sp;
  a *= 1.0 - smoothstep(5.0, 9.5, abs(vW.y));
  gl_FragColor = vec4(vec3(0.62, 0.74, 0.88) * a, 1.0);
}
`
// The sensor: the pixel matrix on its face (x = XD, looking back at the tube)
const SENSOR_FRAG = /* glsl */`
precision highp float;
uniform sampler2D uBins;    // r g b: the three counters; a: the plain count (all sqrt-coded)
uniform sampler2D uMat;     // the material picture
uniform sampler2D uFlash;   // the drawn photons' arrivals
uniform vec3 uCam;
uniform float uWA;          // grey picture
uniform float uWB;          // bars
uniform float uWC;          // material picture
varying vec3 vW;
varying vec3 vN;
const vec3 CL = vec3(1.0, 0.40, 0.28);
const vec3 CM = vec3(0.30, 0.92, 0.48);
const vec3 CH = vec3(0.32, 0.56, 1.0);
vec3 envLight(vec3 R) {
  float d1 = max(dot(R, normalize(vec3(-0.74, 0.22, -0.63))), 0.0);
  float box = pow(d1, 50.0) * 0.40 + pow(d1, 6.0) * 0.12;
  float room = 0.014 + 0.02 * max(R.y, 0.0);
  return vec3(0.80, 0.89, 1.0) * (box + room);
}
void main() {
  vec3 V = normalize(uCam - vW);
  vec3 Nn = normalize(vN);
  vec3 R = reflect(-V, Nn);
  float fres = pow(1.0 - max(dot(Nn, V), 0.0), 5.0);
  vec3 col;
  if (Nn.x < -0.5) {
    vec2 p = (vW.zy + ${HALF.toFixed(1)}) / ${PITCH.toFixed(6)};
    vec2 fw = fwidth(p) + 1e-4;
    float lod = max(fw.x, fw.y);
    vec2 in2 = step(vec2(0.0), p) * step(p, vec2(${N}.0));
    float inside = in2.x * in2.y;
    vec2 cell = floor(p);
    vec2 f = p - cell;
    vec2 e = min(f, 1.0 - f);
    // the pixel pads and the gaps between them; small on screen they dissolve into their mean
    vec2 fade = smoothstep(vec2(0.25), vec2(0.7), fw);
    vec2 m = mix(smoothstep(0.045 - fw * 0.75, 0.045 + fw * 0.75, e), vec2(0.91), fade);
    float pad = m.x * m.y;
    float F0 = mix(0.26, mix(0.05, 0.32, pad), inside);
    col = envLight(R) * (F0 + (1.0 - F0) * fres);

    vec2 uv = (cell + 0.5) / ${N}.0;
    vec4 b = texture2D(uBins, uv);
    b = b * b * 1.25;
    // 1. the plain count: the whole pad, grey
    vec3 em = vec3(0.62, 0.68, 0.76) * pow(b.a, 1.25) * uWA * pad;
    // 2. the three counters: three bars side by side, rising from the pad's lower edge
    float cx = (f.x - 0.10) / 0.80 * 3.0;
    float ci = clamp(floor(cx), 0.0, 2.0);
    float cf = cx - ci;
    float wx = fw.x * 3.0 / 0.80 * 0.75;
    float colMask = smoothstep(0.07 - wx, 0.07 + wx, cf) * (1.0 - smoothstep(0.93 - wx, 0.93 + wx, cf));
    float fill = ci < 0.5 ? b.r : (ci < 1.5 ? b.g : b.b);
    vec3 bc = ci < 0.5 ? CL : (ci < 1.5 ? CM : CH);
    float y0 = 0.10, h = 0.80 * min(fill, 1.0);
    float wy = fw.y * 0.75;
    float barMask = smoothstep(y0 - wy, y0 + wy, f.y) * (1.0 - smoothstep(y0 + h - wy, y0 + h + wy, f.y)) * step(0.004, fill);
    vec3 near = bc * colMask * barMask;
    vec3 far = (CL * min(b.r, 1.0) + CM * min(b.g, 1.0) + CH * min(b.b, 1.0)) * 0.183;
    em += mix(near, far, smoothstep(0.10, 0.24, lod)) * uWB;
    // 3. the material picture
    em += texture2D(uMat, uv).rgb * pad * uWC;
    // a drawn photon arriving
    em += texture2D(uFlash, uv).rgb * pad;
    col += em * inside;
  } else {
    col = envLight(R) * (0.10 + 0.9 * fres) * 0.7 + vec3(0.003, 0.004, 0.006);
  }
  gl_FragColor = vec4(col, 1.0);
}
`
// A photon: a short camera-facing streak whose head is at u = (uT - t0) / dur
// on the way from A to B; it ends at B (the sensor, or where it was absorbed).
const STREAK_VERT = /* glsl */`
attribute vec3 aA;
attribute vec3 aB;
attribute vec4 aP;       // t0, dur, band, length
uniform vec2 uRes;
uniform float uHalf;
uniform float uT;
varying float vAlong;
varying float vS;
varying float vBand;
varying float vFade;
void main() {
  float h = (uT - aP.x) / aP.y;
  float u1 = clamp(h, 0.0, 1.0), u0 = clamp(h - 1.15 / aP.w, 0.0, 1.0);
  if (u1 - u0 < 1e-5) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec4 va = viewMatrix * vec4(mix(aA, aB, u0), 1.0);
  vec4 vb = viewMatrix * vec4(mix(aA, aB, u1), 1.0);
  float near = -0.3;
  float ta = 0.0, tb = 1.0;
  if (va.z > near && vb.z > near) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  if (va.z > near) ta = (near - va.z) / (vb.z - va.z);
  if (vb.z > near) tb = (near - va.z) / (vb.z - va.z);
  vec4 ca = projectionMatrix * mix(va, vb, ta);
  vec4 cb = projectionMatrix * mix(va, vb, tb);
  vec2 dir = (cb.xy / cb.w - ca.xy / ca.w) * uRes;
  float len = length(dir);
  dir = len > 1e-4 ? dir / len : vec2(1.0, 0.0);
  vec2 nrm = vec2(-dir.y, dir.x);
  float u = mix(ta, tb, position.x);
  vec4 v = mix(va, vb, u);
  vec4 c = projectionMatrix * v;
  c.xy += nrm * position.y * uHalf * 2.0 / uRes * c.w;
  // a photon passing close to the camera fades out
  vFade = smoothstep(0.6, 4.5, -v.z) * (u1 - u0) / (1.15 / aP.w);
  vAlong = u; vS = position.y; vBand = aP.z;
  gl_Position = c;
}
`
const STREAK_FRAG = /* glsl */`
precision highp float;
uniform float uSat;
uniform float uAmp;
varying float vAlong;
varying float vS;
varying float vBand;
varying float vFade;
void main() {
  vec3 hue = vBand < 0.5 ? vec3(1.0, 0.40, 0.28) : (vBand < 1.5 ? vec3(0.30, 0.92, 0.48) : vec3(0.32, 0.56, 1.0));
  vec3 col = mix(vec3(0.78, 0.86, 1.0), hue * 1.15, uSat);
  float a = exp(-vS * vS * 4.5) * pow(vAlong, 1.7) * vFade * uAmp;
  gl_FragColor = vec4(col * a, 1.0);
}
`

// the colours of the three bands (as in the shaders) and of the three materials
const BAND = [[1.0, 0.40, 0.28], [0.30, 0.92, 0.48], [0.32, 0.56, 1.0]]
const WHITE = [0.78, 0.86, 1.0]
const C_TISSUE = [0.50, 0.19, 0.16]
const C_BONE = [0.86, 0.93, 1.0]
const C_AGENT = [0.10, 0.86, 0.95]

const STREAKS = 720

export function createSpectralXrayScene(canvasEl, container, { onLost } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: false, powerPreference: 'high-performance' })
  if (!renderer.capabilities.isWebGL2) { renderer.dispose(); throw new Error('no WebGL2') }
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
  renderer.setPixelRatio(dpr)
  renderer.setClearColor(0x000000, 1)

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(FOV, 16 / 9, 0.2, 300)
  const disposables = []
  const keep = (x) => { disposables.push(x); return x }
  const shared = { uCam: { value: new THREE.Vector3() } }
  const solid = (base, spec, { ends = 0, pool = 0, side = THREE.FrontSide } = {}) => keep(new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: SOLID_FRAG, side,
    uniforms: { ...shared, uBase: { value: new THREE.Vector3(...base) }, uSpec: { value: spec }, uEnds: { value: ends }, uPool: { value: pool } },
  }))
  const add = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(keep(geo), mat); m.position.set(x, y, z); scene.add(m); return m }

  // ---- the tube: its housing, the port and the window the photons leave by ----
  const steel = solid([0.085, 0.095, 0.11], 0.55)
  add(new THREE.CylinderGeometry(2.1, 2.1, 7.4, 48), steel, XS, 0, 0)
  add(new THREE.CylinderGeometry(2.25, 2.25, 0.5, 48), steel, XS, 3.95, 0)
  add(new THREE.CylinderGeometry(2.25, 2.25, 0.5, 48), steel, XS, -3.95, 0)
  const port = add(new THREE.CylinderGeometry(0.95, 0.95, 1.3, 40, 1, true), solid([0.085, 0.095, 0.11], 0.55, { side: THREE.DoubleSide }), XS + 2.55, 0, 0)
  port.rotation.z = Math.PI / 2
  const win = add(new THREE.CircleGeometry(0.95, 40), solid([0.20, 0.215, 0.23], 0.35), XS + 2.75, 0, 0)
  win.rotation.y = Math.PI / 2

  // ---- the object ----
  function tubeGeo(cxFn, czFn, rxFn, rzFn, y0, y1, ny, nr) {
    const pos = new Float32Array((ny + 1) * (nr + 1) * 3), nor = new Float32Array(pos.length), idx = []
    for (let j = 0, k = 0; j <= ny; j++) {
      const y = lerp(y0, y1, j / ny), cx = cxFn(y), cz = czFn(y), rx = rxFn(y), rz = rzFn(y)
      for (let i = 0; i <= nr; i++, k += 3) {
        const th = (i / nr) * 2 * Math.PI, c = Math.cos(th), s = Math.sin(th)
        pos[k] = cx + rx * c; pos[k + 1] = y; pos[k + 2] = cz + rz * s
        const nl = Math.hypot(c / rx, s / rz)
        nor[k] = c / rx / nl; nor[k + 2] = s / rz / nl
      }
    }
    for (let j = 0; j < ny; j++) for (let i = 0; i < nr; i++) {
      const a = j * (nr + 1) + i, b = a + nr + 1
      idx.push(a, b, a + 1, b, b + 1, a + 1)
    }
    const g = keep(new THREE.BufferGeometry())
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3))
    g.setAttribute('normal', new THREE.BufferAttribute(nor, 3))
    g.setIndex(idx)
    return g
  }
  const YEND = 10
  const boneMat = solid([0.50, 0.53, 0.57], 0.06, { ends: YEND, side: THREE.DoubleSide })
  for (const B of BONES) {
    const m = new THREE.Mesh(tubeGeo(() => B.cx, B.cz, B.r, B.r, -YEND, YEND, 80, 28), boneMat)
    m.renderOrder = 1
    scene.add(m)
  }
  const vessel = new THREE.Mesh(tubeGeo(() => VESSEL_CX, vesselCz, () => VESSEL_R, () => VESSEL_R, -YEND, YEND, 80, 12),
    solid([0.20, 0.46, 0.52], 0.5, { ends: YEND, side: THREE.DoubleSide }))
  vessel.renderOrder = 1
  scene.add(vessel)
  const sleeve = new THREE.Mesh(tubeGeo(() => 0, () => 0, sleeveAx, sleeveAz, -YEND, YEND, 80, 56), keep(new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: SLEEVE_FRAG, uniforms: { ...shared },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  })))
  sleeve.renderOrder = 2
  scene.add(sleeve)

  // ---- the detector: sensor, readout chip (its periphery below), carrier board ----
  const mkTex = () => {
    const data = new Uint8Array(N * N * 4)
    const tex = keep(new THREE.DataTexture(data, N, N, THREE.RGBAFormat, THREE.UnsignedByteType))
    tex.magFilter = tex.minFilter = THREE.NearestFilter
    tex.needsUpdate = true
    return { data, tex }
  }
  const binsT = mkTex(), matT = mkTex(), flashT = mkTex()
  const sensorMat = keep(new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: SENSOR_FRAG,
    uniforms: { ...shared, uBins: { value: binsT.tex }, uMat: { value: matT.tex }, uFlash: { value: flashT.tex }, uWA: { value: 1 }, uWB: { value: 1 }, uWC: { value: 0 } },
  }))
  const ST = 0.3, CT = 0.45
  add(new THREE.BoxGeometry(ST, CHIP + 0.5, CHIP + 0.5), sensorMat, XD + ST / 2, 0, 0)
  const CY0 = -HALF - 1.75, CY1 = HALF + 0.15
  add(new THREE.BoxGeometry(CT, CY1 - CY0, CHIP + 0.3), solid([0.10, 0.115, 0.135], 0.5), XD + ST + 0.03 + CT / 2, (CY0 + CY1) / 2, 0)
  const BX = XD + ST + 0.03 + CT
  add(new THREE.BoxGeometry(0.3, 19, 16), solid([0.035, 0.065, 0.06], 0.12, { pool: 150 }), BX + 0.15, -1.2, 0)
  // the wire bonds from the chip's periphery to the board
  const WIRES = 72
  const padGeo = keep(new THREE.PlaneGeometry(0.2, 0.075))
  padGeo.rotateY(-Math.PI / 2)
  const pads = new THREE.InstancedMesh(padGeo, solid([0.42, 0.45, 0.48], 0.6), WIRES * 2)
  const mtx = new THREE.Matrix4()
  const wire = new Float32Array(WIRES * 8 * 2 * 3)
  const yc = CY0 + 0.3, yb = CY0 - 0.85, xc = XD + ST + 0.03, xb = BX
  for (let i = 0, k = 0; i < WIRES; i++) {
    const z0 = -4.7 + (9.4 * i) / (WIRES - 1), z1 = z0 * 1.06
    pads.setMatrixAt(i * 2, mtx.makeTranslation(xc - 0.008, yc, z0))
    pads.setMatrixAt(i * 2 + 1, mtx.makeTranslation(xb - 0.008, yb, z1))
    for (let j = 0; j < 8; j++) {
      for (const s of [j / 8, (j + 1) / 8]) {
        wire[k++] = lerp(xc, xb, s * s) - 0.01 - 0.22 * 4 * s * (1 - s)
        wire[k++] = lerp(yc, yb, s)
        wire[k++] = lerp(z0, z1, s)
      }
    }
  }
  scene.add(pads)
  const wireGeo = keep(new THREE.BufferGeometry())
  wireGeo.setAttribute('position', new THREE.BufferAttribute(wire, 3))
  scene.add(new THREE.LineSegments(wireGeo, keep(new THREE.LineBasicMaterial({ color: new THREE.Color(0.13, 0.15, 0.18) }))))

  // ---- the photons that are drawn ----
  const sGeo = keep(new THREE.InstancedBufferGeometry())
  sGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0]), 3))
  sGeo.setIndex([0, 1, 2, 0, 2, 3])
  const aA = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  const aB = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  const aP = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 4), 4)
  sGeo.setAttribute('aA', aA); sGeo.setAttribute('aB', aB); sGeo.setAttribute('aP', aP)
  sGeo.instanceCount = STREAKS
  const streakMat = keep(new THREE.ShaderMaterial({
    vertexShader: STREAK_VERT, fragmentShader: STREAK_FRAG,
    uniforms: { uT: { value: 0 }, uRes: { value: new THREE.Vector2(1, 1) }, uHalf: { value: 2 }, uSat: { value: 0 }, uAmp: { value: 1 } },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  }))
  const streaks = new THREE.Mesh(sGeo, streakMat)
  streaks.frustumCulled = false
  streaks.renderOrder = 3
  scene.add(streaks)

  // ---- what each pixel is expected to receive, per band (3 x 3 rays a pixel) ----
  const NP = N * N
  const trans = new Float32Array(NP * 3)
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const p = (j * N + i) * 3
    for (let b = 0; b < 3; b++) for (let a = 0; a < 3; a++) {
      const r = trace(-HALF + (j + (b + 0.5) / 3) * PITCH, -HALF + (i + (a + 0.5) / 3) * PITCH)
      for (let e = 0; e < 3; e++) trans[p + e] += Math.exp(-(MU[e][0] * r.len[0] + MU[e][1] * r.len[1] + MU[e][2] * r.len[2])) / 9
    }
  }
  // lengths of the three materials from the three attenuations: the inverse of MU
  const INV = new THREE.Matrix3().set(...MU[0], ...MU[1], ...MU[2]).invert().elements   // column-major

  // ---- the story's state ----
  let t = 0, streakI = 0, nextAt = T_ON, xG = 0, xB = 0, matOn = false
  let arrivals = []                               // { t, p, band } drawn photons on their way to a pixel
  const grey = new Float32Array(NP)               // the plain count
  const bins = new Float32Array(NP * 3)           // the three counters
  const flash = new Float32Array(NP * 3)
  const tis = new Float32Array(NP), tis2 = new Float32Array(NP), bon = new Float32Array(NP), agt = new Float32Array(NP)
  const cam = {}

  function reset() {
    t = 0; streakI = 0; nextAt = T_ON; xG = 0; xB = 0; matOn = false
    arrivals = []
    grey.fill(0); bins.fill(0); flash.fill(0)
    for (const T of [binsT, matT, flashT]) { T.data.fill(0); T.tex.needsUpdate = true }
    for (let i = 0; i < STREAKS; i++) aP.setXYZW(i, -1e4, 1, 0, 1)
    aP.needsUpdate = true
  }

  // the beam starts thin and thickens: drawn photons a second, and counts a
  // second in one band of an uncovered pixel (the drawn ones are a sample)
  const drawnRate = (time) => lerp(26, 300, sstep(T_ON, 13, time))
  const countRate = (time) => Math.exp(lerp(Math.log(5), Math.log(400), sstep(0, 14, time - T_ARR)))
  const satAt = (time) => 0.15 + 0.85 * sstep(T_SORT - 2.5, T_SORT + 0.5, time)

  // one photon: a band, a ray to a point of the matrix, and its fate on that ray
  function emit(t0) {
    const band = Math.min(2, Math.floor(Math.random() * 3))
    const yd = (Math.random() - 0.5) * CHIP, zd = (Math.random() - 0.5) * CHIP
    const r = trace(yd, zd)
    const mu = MU[band]
    const a0 = mu[0] * r.len[0], a1 = mu[1] * r.len[1], a2 = mu[2] * r.len[2]
    let xe = XD
    if (r.hit && Math.random() > Math.exp(-(a0 + a1 + a2))) {
      // absorbed: in which material, and where along the ray
      let pick = Math.random() * (a0 + a1 + a2)
      if (pick < a2 && r.hasV) xe = lerp(r.vessel[0], r.vessel[1], Math.random())
      else if (pick < a2 + a1 && r.nb) {
        const k = Math.floor(Math.random() * r.nb)
        xe = lerp(r.bone[k * 2], r.bone[k * 2 + 1], Math.random())
      } else xe = lerp(r.sleeve[0], r.sleeve[1], Math.random())
    }
    const i = streakI++ % STREAKS
    const dx = xe - XS, len = dx * Math.sqrt(1 + r.kz * r.kz + r.ky * r.ky)
    aA.setXYZ(i, XS, 0, 0)
    aB.setXYZ(i, xe, r.ky * dx, r.kz * dx)
    aP.setXYZW(i, t0, len / SPEED, band, len)
    aA.needsUpdate = aB.needsUpdate = aP.needsUpdate = true
    if (xe === XD) {
      const pi = Math.min(N - 1, Math.floor((zd + HALF) / PITCH)), pj = Math.min(N - 1, Math.floor((yd + HALF) / PITCH))
      arrivals.push({ t: t0 + len / SPEED, p: pj * N + pi, band })
    }
  }
  function spawn() {
    let n = 0
    while (nextAt <= t && n++ < 80) {
      emit(nextAt)
      nextAt += -Math.log(1 - Math.random()) / drawnRate(nextAt)
    }
    if (nextAt < t) nextAt = t
  }

  function integrate(dt) {
    // the drawn photons that have arrived: a flash in their pixel
    const kf = Math.exp(-dt / 0.22)
    for (let i = 0; i < flash.length; i++) flash[i] *= kf
    if (arrivals.length) {
      const sat = satAt(t)
      let left = 0
      for (const a of arrivals) {
        if (a.t > t) { arrivals[left++] = a; continue }
        const c = BAND[a.band]
        for (let e = 0; e < 3; e++) flash[a.p * 3 + e] += lerp(WHITE[e], c[e], sat) * 0.5
      }
      arrivals.length = left
    }
    // all the photons: counts with their statistical noise
    const m0 = t > T_ARR ? countRate(t) * dt : 0
    if (m0 > 0) {
      if (t < T_SORT + 3) {
        xG += m0
        for (let p = 0; p < NP; p++) {
          const m = m0 * (trans[p * 3] + trans[p * 3 + 1] + trans[p * 3 + 2])
          grey[p] = Math.max(0, grey[p] + m + Math.sqrt(m) * gauss())
        }
      }
      if (t >= T_SORT) {
        xB += m0
        for (let q = 0; q < NP * 3; q++) {
          const m = m0 * trans[q]
          bins[q] = Math.max(0, bins[q] + m + Math.sqrt(m) * gauss())
        }
      }
    }
    // to the GPU
    const bd = binsT.data, fd = flashT.data
    const ng = 1 / (3 * Math.max(xG, X_FULL_G) * 1.25), nb = 1 / (Math.max(xB, X_FULL_B) * 1.25)
    for (let p = 0, q = 0, o = 0; p < NP; p++, q += 3, o += 4) {
      bd[o] = Math.sqrt(Math.min(bins[q] * nb, 1)) * 255
      bd[o + 1] = Math.sqrt(Math.min(bins[q + 1] * nb, 1)) * 255
      bd[o + 2] = Math.sqrt(Math.min(bins[q + 2] * nb, 1)) * 255
      bd[o + 3] = Math.sqrt(Math.min(grey[p] * ng, 1)) * 255
      fd[o] = Math.min(flash[q], 1) * 255
      fd[o + 1] = Math.min(flash[q + 1], 1) * 255
      fd[o + 2] = Math.min(flash[q + 2], 1) * 255
    }
    binsT.tex.needsUpdate = true
    flashT.tex.needsUpdate = true
    if (t >= T_MAT0 - 0.5) materials()
  }

  // the three counts of each pixel compared: how much tissue, bone and contrast
  // agent its ray crossed, and a colour for each
  function materials() {
    const md = matT.data
    const x0 = Math.max(xB, 1)
    for (let p = 0, q = 0; p < NP; p++, q += 3) {
      const aL = -Math.log(Math.max(bins[q], 0.5) / x0), aM = -Math.log(Math.max(bins[q + 1], 0.5) / x0), aH = -Math.log(Math.max(bins[q + 2], 0.5) / x0)
      tis[p] = INV[0] * aL + INV[3] * aM + INV[6] * aH
      bon[p] = Math.max(INV[1] * aL + INV[4] * aM + INV[7] * aH, 0)
      agt[p] = Math.max(INV[2] * aL + INV[5] * aM + INV[8] * aH, 0)
    }
    // soft tissue absorbs least, so its estimate is the noisiest: averaged over 3 x 3 pixels
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const i0 = Math.max(i - 1, 0), i1 = Math.min(i + 1, N - 1), r = j * N
      tis2[r + i] = tis[r + i0] + 2 * tis[r + i] + tis[r + i1]
    }
    for (let j = 0; j < N; j++) {
      const r0 = Math.max(j - 1, 0) * N, r1 = Math.min(j + 1, N - 1) * N, r = j * N
      for (let i = 0; i < N; i++) {
        const o = (r + i) * 4
        const tT = Math.max((tis2[r0 + i] + 2 * tis2[r + i] + tis2[r1 + i]) / 16 - 0.1, 0)
        const iT = 1 - Math.exp(-tT / 1.5)
        const iB = 1 - Math.exp(-bon[r + i] / 0.32)
        const iA = 1 - Math.exp(-agt[r + i] / 0.07)
        const kT = iT * (1 - 0.65 * iB) * (1 - 0.8 * iA)
        md[o] = Math.min(C_TISSUE[0] * kT + C_BONE[0] * iB + C_AGENT[0] * iA, 1) * 255
        md[o + 1] = Math.min(C_TISSUE[1] * kT + C_BONE[1] * iB + C_AGENT[1] * iA, 1) * 255
        md[o + 2] = Math.min(C_TISSUE[2] * kT + C_BONE[2] * iB + C_AGENT[2] * iA, 1) * 255
      }
    }
    matT.tex.needsUpdate = true
    matOn = true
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
    // a narrower screen keeps the same width in view
    camera.fov = camera.aspect >= 16 / 9 ? FOV : 2 * Math.atan(TAN * (16 / 9) / camera.aspect) * 180 / Math.PI
    camera.updateProjectionMatrix()
    streakMat.uniforms.uRes.value.set(w * dpr, h * dpr)
    streakMat.uniforms.uHalf.value = Math.max(1.5, (2.1 * h * dpr) / 1080)
  }
  const ro = new ResizeObserver(resize)
  ro.observe(container)
  window.addEventListener('resize', resize)

  function frame() {
    camState(t, cam)
    const ce = Math.cos(cam.el)
    camera.position.set(cam.tx - cam.d * ce * Math.cos(cam.az), cam.d * Math.sin(cam.el), cam.d * ce * Math.sin(cam.az))
    camera.lookAt(cam.tx, 0, 0)
    shared.uCam.value.copy(camera.position)
    const wC = matOn ? sstep(T_MAT0, T_MAT1, t) : 0
    sensorMat.uniforms.uWA.value = 1 - sstep(T_SORT, T_SORT + 2.5, t)
    sensorMat.uniforms.uWB.value = 1 - 0.88 * wC
    sensorMat.uniforms.uWC.value = wC
    streakMat.uniforms.uT.value = t
    streakMat.uniforms.uSat.value = satAt(t)
    streakMat.uniforms.uAmp.value = lerp(0.95, 0.6, sstep(18, 27, t))
    renderer.render(scene, camera)
  }

  let raf = 0, last = -1, frames = 0, running = false, dead = false
  function loop(ts) {
    raf = requestAnimationFrame(loop)
    const dt = last < 0 ? 0 : Math.min(Math.max((ts - last) / 1000, 0), 0.12)
    last = ts
    if ((++frames & 31) === 0) resize()
    t += dt
    spawn()
    integrate(dt)
    frame()
  }
  function setRunning(on) {
    if (dead || on === running) return
    running = on
    cancelAnimationFrame(raf)
    if (on) { last = -1; resize(); raf = requestAnimationFrame(loop) }
  }
  function restart() { reset(); resize(); frame() }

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
    pads.dispose()
    renderer.dispose()
    renderer.forceContextLoss()
  }

  reset()
  return { setPaused: (p) => setRunning(!p), restart, dispose }
}
