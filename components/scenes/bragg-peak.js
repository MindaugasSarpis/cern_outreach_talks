// The three.js scene behind components/BraggScene.vue: one block of tissue, two
// beams entering it from the left, the dose each leaves along its path.
//
// Units: 1 = 2 cm. The block is 24 cm of tissue along the beam (x), the
// tumour sits 16 cm deep in both lanes.
//   upper lane (y = +LANE)  X-rays, a 6 MV photon beam: the dose builds up
//                           over the first 1.5 cm, then falls off
//                           exponentially and leaves through the far side.
//   lower lane (y = -LANE)  protons with a 16 cm range: a low entry plateau,
//                           the Bragg peak at the end of the range, nothing
//                           beyond it.
// Each curve is normalised to its own maximum. The whole picture is a
// function of the story time alone (no simulation state), so a restart is
// just time zero again.
import * as THREE from 'three'

const L = 12            // block length along the beam
const HY = 3.3          // half height
const HZ = 1.6          // half depth
const LANE = 1.78       // the lanes' height above and below the middle
const RANGE = 8.04      // proton range (16 cm); the peak falls just short of it
const TUMOUR = 7.9      // the tumour's depth, where the Bragg peak stands
const S0 = 0.3          // beam sigma at the entry face
const CM = 2            // cm per unit

const T_ON = 1.0        // the beams switch on
const T_DOSE = 27       // the dose is delivered by now
const T_MOVE = 25       // the camera has arrived

// ---- the two depth-dose curves ------------------------------------------------------------

// n samples over the block's length, each curve normalised to its maximum.
//   xray:   (1 - a e^(-d/b)) e^(-mu d): build-up to a maximum near 1.5 cm,
//           then mu = 0.0554 /cm (a 6 MV beam in water: about 46 % at 16 cm).
//   proton: Bortfeld's analytic Bragg curve (Med. Phys. 24, 1997; p = 1.77,
//           beta = 0.012 /cm, gamma = 0.6) folded with a Gaussian for range
//           straggling and the beam's energy spread.
export function doseCurves(n = 1024, sigmaCm = 0.34) {
  const xray = new Float32Array(n)
  const proton = new Float32Array(n)
  const lenCm = L * CM
  const rCm = RANGE * CM
  let mx = 0
  for (let i = 0; i < n; i++) {
    const d = (i / (n - 1)) * lenCm
    xray[i] = (1 - 0.8 * Math.exp(-d / 0.45)) * Math.exp(-0.0554 * d)
    mx = Math.max(mx, xray[i])
  }
  for (let i = 0; i < n; i++) xray[i] /= mx

  // the unstraggled curve on a fine grid (residual range r = R - z, in cm)
  const h = 0.004
  const m = Math.ceil((rCm + 6 * sigmaCm) / h)
  const raw = new Float32Array(m)
  const p = 1.77
  const k = 0.012 + 0.6 * 0.012 * p
  for (let j = 0; j < m; j++) {
    const r = rCm - (j + 0.5) * h
    raw[j] = r > 0 ? Math.pow(r, 1 / p - 1) + k * Math.pow(r, 1 / p) : 0
  }
  const half = Math.ceil((5 * sigmaCm) / h)
  const g = new Float32Array(2 * half + 1)
  let gs = 0
  for (let j = -half; j <= half; j++) { g[j + half] = Math.exp(-0.5 * ((j * h) / sigmaCm) ** 2); gs += g[j + half] }
  let mp = 0
  for (let i = 0; i < n; i++) {
    const z = (i / (n - 1)) * lenCm
    const c = Math.round(z / h - 0.5)
    let s = 0
    for (let j = -half; j <= half; j++) {
      // before the entry face the curve continues as it would in more tissue
      const q = Math.min(m - 1, c + j)
      s += g[j + half] * (q < 0 ? raw[0] : raw[q])
    }
    proton[i] = s / gs
    mp = Math.max(mp, proton[i])
  }
  for (let i = 0; i < n; i++) proton[i] /= mp
  return { xray, proton }
}

function doseTexture() {
  const n = 1024
  const { xray, proton } = doseCurves(n)
  const data = new Uint16Array(n * 4)
  for (let i = 0; i < n; i++) {
    data[i * 4] = THREE.DataUtils.toHalfFloat(xray[i])
    data[i * 4 + 1] = THREE.DataUtils.toHalfFloat(proton[i])
    data[i * 4 + 2] = 0
    data[i * 4 + 3] = THREE.DataUtils.toHalfFloat(1)
  }
  const tex = new THREE.DataTexture(data, n, 1, THREE.RGBAFormat, THREE.HalfFloatType)
  tex.minFilter = tex.magFilter = THREE.LinearFilter
  tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping
  tex.generateMipmaps = false
  tex.needsUpdate = true
  return tex
}

// ---- shaders ---------------------------------------------------------------------------------

const f = (x) => (Number.isInteger(x) ? `${x}.0` : `${x}`)
const CONSTS = `
const float L = ${f(L)};
const float HY = ${f(HY)};
const float HZ = ${f(HZ)};
const float LANE = ${f(LANE)};
const float RANGE = ${f(RANGE)};
const float TUMOUR = ${f(TUMOUR)};
const float S0 = ${f(S0)};
const float T_ON = ${f(T_ON)};
`

// The block, the tumours and the dose, in one full-screen pass: each pixel's
// ray is cut by the box, and what it crosses inside adds up.
const VOLUME_VERT = `
varying vec2 vUv;
void main() {
  vUv = position.xy * 0.5 + 0.5;
  gl_Position = vec4(position.xy, 0.0, 1.0);
}`

const VOLUME_FRAG = `
precision highp float;
${CONSTS}
varying vec2 vUv;
uniform vec3 uCam, uFwd, uRight, uUp;
uniform float uDose;
uniform float uResY;
uniform sampler2D uLut;

const vec3 BMIN = vec3(0.0, -HY, -HZ);
const vec3 BMAX = vec3(L, HY, HZ);
const int NS = 10;
const float RT = 0.62;         // the tumour's radius (2.5 cm across)

float sq(float x) { return x * x; }
float hash13(vec3 p) {
  p = fract(p * 0.1031);
  p += dot(p, p.zyx + 31.32);
  return fract((p.x + p.y) * p.z);
}
float hash12(vec2 p) {
  vec3 p3 = fract(vec3(p.xyx) * 0.1031);
  p3 += dot(p3, p3.yzx + 33.33);
  return fract((p3.x + p3.y) * p3.z);
}
float vnoise(vec3 p) {
  vec3 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(
    mix(mix(hash13(i), hash13(i + vec3(1, 0, 0)), f.x), mix(hash13(i + vec3(0, 1, 0)), hash13(i + vec3(1, 1, 0)), f.x), f.y),
    mix(mix(hash13(i + vec3(0, 0, 1)), hash13(i + vec3(1, 0, 1)), f.x), mix(hash13(i + vec3(0, 1, 1)), hash13(i + vec3(1, 1, 1)), f.x), f.y),
    f.z);
}

// distance from a point on the block's surface to the nearest edge
float edgeDist(vec3 p) {
  vec3 d = max(min(p - BMIN, BMAX - p), 0.0);
  return max(min(d.x, d.y), min(max(d.x, d.y), d.z));
}

// the dose a ray collects from one lane: a Gaussian tube around the beam
// axis, as bright along x as the depth-dose curve. A ray straight through
// the axis returns the curve's value there.
float lane(vec3 ro, vec3 rd, float tn, float tf, float y0, float ch, float jit) {
  vec2 o = vec2(ro.y - y0, ro.z);
  vec2 d = rd.yz;
  float dd = max(dot(d, d), 1e-4);
  float tc = -dot(o, d) / dd;
  float w = 2.7 * S0 * 1.28 / sqrt(dd);
  float a = max(tn, tc - w), b = min(tf, tc + w);
  if (b <= a) return 0.0;
  float dt = (b - a) / float(NS);
  float s = 0.0;
  for (int i = 0; i < NS; i++) {
    vec3 p = ro + rd * (a + (float(i) + jit) * dt);
    vec2 D = texture2D(uLut, vec2(p.x / L, 0.5)).rg;
    // protons scatter: the pencil widens toward the end of its range
    float sg = S0 * (1.0 + ch * 0.28 * sq(clamp(p.x / RANGE, 0.0, 1.0)));
    vec2 q = vec2(p.y - y0, p.z);
    s += mix(D.r, D.g, ch) * exp(-dot(q, q) / (2.0 * sg * sg));
  }
  return s * dt / (S0 * 2.5066);
}

// the tumour: a denser, uneven mass, the same in both lanes
float tumour(vec3 ro, vec3 rd, float tn, float tf, vec3 c, float jit) {
  vec3 oc = ro - c;
  float b = dot(oc, rd);
  float h = b * b - (dot(oc, oc) - sq(RT * 1.3));
  if (h <= 0.0) return 0.0;
  h = sqrt(h);
  float a = max(-b - h, tn), e = min(-b + h, tf);
  if (e <= a) return 0.0;
  float dt = (e - a) / 8.0;
  float acc = 0.0;
  for (int i = 0; i < 8; i++) {
    vec3 q = (ro + rd * (a + (float(i) + jit) * dt) - c) / RT;
    float n = vnoise(q * 1.3 + 7.3) * 0.7 + vnoise(q * 2.9 + 2.1) * 0.3;
    float dens = smoothstep(1.05, 0.4, length(q * vec3(0.95, 1.08, 1.0)) + (n - 0.5) * 0.75);
    dens *= 0.6 + 0.8 * vnoise(q * 4.5 + 11.0);
    acc += dens * dt;
  }
  return acc;
}

vec3 doseColour(float v) {
  vec3 c = mix(vec3(0.48, 0.73, 1.0), vec3(0.88, 0.95, 1.0), smoothstep(0.2, 0.8, v));
  c = mix(c, vec3(1.0, 0.80, 0.58), 0.55 * smoothstep(0.78, 1.02, v));
  return c * v;
}

void main() {
  vec2 ndc = vUv * 2.0 - 1.0;
  vec3 rd = normalize(uFwd + ndc.x * uRight + ndc.y * uUp);
  vec3 ro = uCam;
  vec3 col = vec3(0.0);

  vec3 inv = 1.0 / rd;
  vec3 t0 = (BMIN - ro) * inv, t1 = (BMAX - ro) * inv;
  vec3 tmin = min(t0, t1), tmax = max(t0, t1);
  float tn = max(max(tmin.x, tmin.y), tmin.z);
  float tf = min(min(tmax.x, tmax.y), tmax.z);

  if (tf > max(tn, 0.0)) {
    tn = max(tn, 0.0);
    float jit = hash12(gl_FragCoord.xy);
    vec3 pin = ro + rd * tn, pout = ro + rd * tf;
    vec3 pmid = 0.5 * (pin + pout);
    float path = tf - tn;

    // the gel itself: a faint haze, deeper where the ray stays longer, a
    // little uneven like tissue, lighter toward the lit top
    float cloud = (vnoise(pin * 0.9 + 3.0) + vnoise(pmid * 0.9 + 3.0) + vnoise(pout * 0.9 + 3.0)) / 3.0;
    float haze = (1.0 - exp(-path * 0.17)) * (0.78 + 0.44 * cloud) * (0.82 + 0.18 * pmid.y / HY);
    col += vec3(0.125, 0.160, 0.205) * haze;

    // its surface: a soft overhead light, seen only at a glancing angle
    vec3 n = -sign(rd) * step(tmin.yzx, tmin.xyz) * step(tmin.zxy, tmin.xyz);
    float fres = 0.03 + 0.97 * pow(1.0 - max(dot(-rd, n), 0.0), 5.0);
    vec3 r = reflect(rd, n);
    float soft = smoothstep(0.0, 0.5, r.y) * exp(-(sq(r.z + 0.45) / 0.35 + sq(r.x - 0.45) / 0.8));
    col += vec3(0.80, 0.88, 1.0) * fres * (1.5 * soft + 0.05);

    // its edges catch the light, the far ones seen through the gel
    float px = 1.4 * length(uUp) * 2.0 / uResY;
    float e1 = edgeDist(pin), e2 = edgeDist(pout);
    float w1 = max(0.014, px * tn), w2 = max(0.014, px * tf);
    col += vec3(0.62, 0.74, 0.90) * (0.20 * exp(-sq(e1 / w1)) + 0.035 * exp(-e1 / 0.12));
    col += vec3(0.62, 0.74, 0.90) * (0.07 * exp(-sq(e2 / w2)) + 0.015 * exp(-e2 / 0.12));

    // the tumour, the same one in each lane
    float tu = tumour(ro, rd, tn, tf, vec3(TUMOUR, LANE, 0.0), jit)
             + tumour(ro, rd, tn, tf, vec3(TUMOUR, -LANE, 0.0), jit);
    col += vec3(0.30, 0.33, 0.37) * (1.0 - exp(-tu * 2.4));

    // the dose left so far
    float dx = lane(ro, rd, tn, tf, LANE, 0.0, jit) * uDose;
    float dp = lane(ro, rd, tn, tf, -LANE, 1.0, jit) * uDose;
    col += (doseColour(dx) + doseColour(dp)) * 0.84;
  }

  // a soft shoulder above 0.8, and a dither against banding in the dark
  col = mix(col, 0.8 + 0.2 * (1.0 - exp(-(col - 0.8) / 0.2)), step(0.8, col));
  col += (hash12(gl_FragCoord.xy + 17.0) - 0.5) / 255.0;
  gl_FragColor = vec4(max(col, 0.0), 1.0);
}`

// The particles: one streak each, as long as the distance it covers in a
// fixed exposure, so a proton's streak shortens as it slows down and ends
// where it stops. Photons cross at twice the protons' entry speed; one that
// interacts ends there, and they thin out with depth as the dose does.
const STREAK_VERT = `
precision highp float;
${CONSTS}
attribute vec4 aSeed;
attribute float aKind;       // 0 photon, 1 proton
uniform float uTime;
uniform vec2 uRes;
varying vec2 vQ;
varying float vA;
varying float vKind;

const float X0 = -3.2;       // where a particle starts, in the air before the block
const float VPH = 14.0;      // photon speed
const float VPR = 7.0;       // proton speed at the entry (about half of c at 150 MeV)
const float PPH = 1.5;       // the instance's period
const float PPR = 2.3;
const float EXPO = 0.075;    // the exposure a streak stands for
const float MU = 0.111;      // photon attenuation per unit (0.0554 /cm)

float hash11(float p) {
  p = fract(p * 0.1031);
  p *= p + 33.33;
  p *= p + p;
  return fract(p);
}
float sq(float x) { return x * x; }

float xPhoton(float t, float stop) { return min(X0 + VPH * t, stop); }

// residual range falls as (1 - t/T)^(1/0.72): Bragg-Kleeman, v ~ sqrt(E)
float xProton(float t, float range) {
  float te = -X0 / VPR;
  if (t < te) return X0 + VPR * t;
  float u = clamp((t - te) * 0.72 * VPR / range, 0.0, 1.0);
  return range * (1.0 - pow(1.0 - u, 1.389));
}

void main() {
  float P = mix(PPH, PPR, aKind);
  float ph = aSeed.x * P;
  float k = floor((uTime - ph) / P);
  float tl = uTime - ph - k * P;
  float launched = uTime - tl;

  // a new particle each period
  float h1 = hash11(aSeed.y * 91.7 + k * 0.137);
  float h2 = hash11(aSeed.z * 57.3 + k * 0.291);
  float h3 = hash11(aSeed.w * 33.1 + k * 0.713);
  float h4 = hash11(aSeed.x * 71.9 + k * 0.519);
  float h5 = hash11(aSeed.y * 13.7 + k * 0.377);

  float rr = sqrt(-2.0 * log(max(h1, 1e-4)));
  vec2 lat = S0 * min(rr, 2.6) * vec2(cos(6.2832 * h2), sin(6.2832 * h2));

  float xh, xt, fade = 1.0, gain = 1.0;
  if (aKind < 0.5) {
    float stop = -log(max(h4, 1e-5)) / MU;
    if (stop > L) stop = 1e3;
    xh = xPhoton(tl, stop);
    xt = xPhoton(tl - EXPO, stop);
    fade = 1.0 - smoothstep(15.0, 17.0, xh);
    // an interaction: the streak runs into the point and is gone
    fade *= 1.0 - smoothstep(0.0, 0.05, tl - (stop - X0) / VPH);
  } else {
    float range = RANGE + 0.13 * sqrt(-2.0 * log(max(h4, 1e-4))) * cos(6.2832 * h5);
    xh = xProton(tl, range);
    xt = xProton(tl - EXPO, range);
    float tstop = -X0 / VPR + range / (0.72 * VPR);
    fade = 1.0 - smoothstep(tstop, tstop + 0.11, tl);
    // it gives up most of its energy over the last stretch
    gain = 1.0 + 0.3 * smoothstep(0.82, 1.0, xh / range);
  }
  xt = min(xt, xh - 0.05);

  float y0 = mix(LANE, -LANE, aKind);
  float wh = 1.0 + aKind * 0.28 * sq(clamp(xh / RANGE, 0.0, 1.0));
  float wt = 1.0 + aKind * 0.28 * sq(clamp(xt / RANGE, 0.0, 1.0));
  vec3 head = vec3(xh, y0 + lat.x * wh, lat.y * wh);
  vec3 tail = vec3(xt, y0 + lat.x * wt, lat.y * wt);

  // the beam comes on, runs, then eases to a steady trickle
  float rate = smoothstep(T_ON, T_ON + 1.5, launched) * mix(1.0, 0.45, smoothstep(26.0, 33.0, launched));
  float on = step(T_ON, launched) * step(h3, rate);
  // out of the dark before the block; dimmer in air than in tissue
  float air = smoothstep(X0, X0 + 1.2, xh) * mix(0.55, 1.0, smoothstep(-0.3, 0.2, xh));
  vA = on * fade * air * gain * (0.55 + 0.45 * h5);
  vKind = aKind;

  vec4 ch = projectionMatrix * viewMatrix * vec4(head, 1.0);
  vec4 ct = projectionMatrix * viewMatrix * vec4(tail, 1.0);
  vec2 sh = ch.xy / ch.w * uRes * 0.5, st = ct.xy / ct.w * uRes * 0.5;
  vec2 dir = sh - st;
  float len = length(dir);
  dir = len > 1e-4 ? dir / len : vec2(1.0, 0.0);
  vec2 nrm = vec2(-dir.y, dir.x);
  float wpx = mix(1.5, 1.8, aKind) * (uRes.y / 900.0) * clamp(21.0 / ch.w, 0.8, 1.7);
  wpx = max(wpx, 1.1);
  vec4 c = mix(ct, ch, position.x);
  vec2 off = nrm * position.y * wpx + dir * (position.x * 2.0 - 1.0) * wpx;
  c.xy += off / (uRes * 0.5) * c.w;
  vQ = vec2(position.x, position.y);
  gl_Position = vA > 0.0 ? c : vec4(2.0, 2.0, 2.0, 1.0);
}`

const STREAK_FRAG = `
precision highp float;
varying vec2 vQ;
varying float vA;
varying float vKind;
uniform vec2 uRes;
uniform float uGain;
void main() {
  float across = exp(-vQ.y * vQ.y * 3.2);
  float along = smoothstep(0.0, 1.0, vQ.x);
  along = mix(along * along, along, 0.25) * (1.0 - smoothstep(0.9, 1.0, vQ.x) * 0.6);
  vec3 tint = mix(vec3(0.60, 0.80, 1.0), vec3(0.86, 0.93, 1.0), vKind);
  float a = vA * across * along * mix(0.40, 0.46, vKind) * uGain;
  // the left edge of the frame stays dark: the deck's two words stand there
  a *= smoothstep(0.165, 0.215, gl_FragCoord.x / uRes.x);
  gl_FragColor = vec4(tint * a, 1.0);
}`

// ---- the camera's one move -----------------------------------------------------------------

const DEG = Math.PI / 180
const lerp = (a, b, t) => a + (b - a) * t
// from three-quarters above the entry face to nearly side-on
const CAM0 = { az: -50 * DEG, el: 22 * DEG, r: 27, x: 4.6, y: -0.4 }
const CAM1 = { az: -4.5 * DEG, el: 3.2 * DEG, r: 22, x: 5.1, y: -0.09 }

function cameraAt(t, out) {
  const u = Math.min(Math.max(t / T_MOVE, 0), 1)
  // moving from the first frame, landing softly
  const e = 0.5 * (u * u * (3 - 2 * u) + 1 - (1 - u) * (1 - u))
  // then a slow breath, starting from rest
  const d = t > T_MOVE ? 0.5 * (1 - Math.cos(((t - T_MOVE) * 2 * Math.PI) / 80)) : 0
  const az = lerp(CAM0.az, CAM1.az, e) - d * 2.0 * DEG
  const el = lerp(CAM0.el, CAM1.el, e) + d * 0.9 * DEG
  const r = lerp(CAM0.r, CAM1.r, e)
  out.target.set(lerp(CAM0.x, CAM1.x, e), lerp(CAM0.y, CAM1.y, e), 0)
  out.position.set(
    out.target.x + r * Math.sin(az) * Math.cos(el),
    out.target.y + r * Math.sin(el),
    r * Math.cos(az) * Math.cos(el),
  )
}

// ---- the scene ---------------------------------------------------------------------------------

// Throws when the canvas gives no WebGL2 context. The scene starts paused.
export function createBraggScene(canvas, container, { onLost } = {}) {
  const gl = canvas.getContext('webgl2', {
    antialias: false, alpha: false, depth: false, stencil: false, powerPreference: 'high-performance',
  })
  if (!gl) throw new Error('no WebGL2')
  const renderer = new THREE.WebGLRenderer({ canvas, context: gl })
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
  renderer.setPixelRatio(dpr)
  renderer.setClearColor(0x000000, 1)

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(24, 16 / 9, 0.5, 200)
  const pose = { position: camera.position, target: new THREE.Vector3() }

  const lut = doseTexture()
  const volumeGeo = new THREE.BufferGeometry()
  volumeGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3))
  const volumeMat = new THREE.ShaderMaterial({
    vertexShader: VOLUME_VERT,
    fragmentShader: VOLUME_FRAG,
    uniforms: {
      uCam: { value: new THREE.Vector3() },
      uFwd: { value: new THREE.Vector3() },
      uRight: { value: new THREE.Vector3() },
      uUp: { value: new THREE.Vector3() },
      uDose: { value: 0 },
      uResY: { value: 900 },
      uLut: { value: lut },
    },
    depthTest: false,
    depthWrite: false,
  })
  const volume = new THREE.Mesh(volumeGeo, volumeMat)
  volume.frustumCulled = false
  volume.renderOrder = 0
  scene.add(volume)

  const N_PHOTON = 520, N_PROTON = 420
  const count = N_PHOTON + N_PROTON
  const streakGeo = new THREE.InstancedBufferGeometry()
  streakGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0]), 3))
  streakGeo.setIndex([0, 1, 2, 0, 2, 3])
  const seeds = new Float32Array(count * 4)
  const kinds = new Float32Array(count)
  // a fixed sequence: the same beam on every run
  let s = 0x2f6e2b1
  const rnd = () => {
    s = (s + 0x6d2b79f5) | 0
    let t = Math.imul(s ^ (s >>> 15), 1 | s)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
  for (let i = 0; i < count; i++) {
    for (let j = 0; j < 4; j++) seeds[i * 4 + j] = rnd()
    kinds[i] = i < N_PHOTON ? 0 : 1
  }
  streakGeo.setAttribute('aSeed', new THREE.InstancedBufferAttribute(seeds, 4))
  streakGeo.setAttribute('aKind', new THREE.InstancedBufferAttribute(kinds, 1))
  streakGeo.instanceCount = count
  const streakMat = new THREE.ShaderMaterial({
    vertexShader: STREAK_VERT,
    fragmentShader: STREAK_FRAG,
    uniforms: {
      uTime: { value: 0 },
      uRes: { value: new THREE.Vector2(1600, 900) },
      uGain: { value: 1 },
    },
    blending: THREE.AdditiveBlending,
    transparent: true,
    depthTest: false,
    depthWrite: false,
  })
  const streaks = new THREE.Mesh(streakGeo, streakMat)
  streaks.frustumCulled = false
  streaks.renderOrder = 1
  scene.add(streaks)

  let width = 0, height = 0, quality = 1
  function resize(force = false) {
    const rect = container.getBoundingClientRect()
    const w = Math.max(1, Math.round(rect.width)), h = Math.max(1, Math.round(rect.height))
    if (w === width && h === height && force !== true) return
    width = w; height = h
    const pr = dpr * quality
    renderer.setPixelRatio(pr)
    renderer.setSize(w, h, false)       // the drawing buffer only; CSS keeps the canvas at 100 %
    camera.aspect = w / h
    camera.updateProjectionMatrix()
    streakMat.uniforms.uRes.value.set(w * pr, h * pr)
    volumeMat.uniforms.uResY.value = h * pr
  }

  // A machine that cannot hold the frame rate gets fewer pixels, twice at
  // most. Timed on the wall clock (Date.now), which the review tools leave
  // alone when they drive performance.now and the frame timestamps.
  let guardT = 0, guardN = 0
  function guard() {
    const now = Date.now()
    if (!guardT) { guardT = now; guardN = 0; return }
    if (++guardN < 90) return
    const ms = (now - guardT) / guardN
    guardT = now; guardN = 0
    if (ms > 24 && quality > 0.6) { quality *= 0.75; resize(true) }
  }

  const right = new THREE.Vector3(), up = new THREE.Vector3()
  function draw(t) {
    cameraAt(t, pose)
    camera.lookAt(pose.target)
    camera.updateMatrixWorld()
    const tanF = Math.tan((camera.fov * DEG) / 2)
    const u = volumeMat.uniforms
    u.uCam.value.copy(camera.position)
    camera.getWorldDirection(u.uFwd.value)
    right.set(1, 0, 0).applyQuaternion(camera.quaternion)
    up.set(0, 1, 0).applyQuaternion(camera.quaternion)
    u.uRight.value.copy(right).multiplyScalar(tanF * camera.aspect)
    u.uUp.value.copy(up).multiplyScalar(tanF)
    // dose in step with the beam: nothing before it is on, all of it by T_DOSE, then held
    const a = Math.min(Math.max((t - T_ON - 0.4) / (T_DOSE - T_ON - 0.4), 0), 1)
    u.uDose.value = 1 - Math.pow(1 - a, 1.7)
    streakMat.uniforms.uTime.value = t
    renderer.render(scene, camera)
  }

  let raf = 0, last = -1, elapsed = 0, frames = 0, disposed = false
  function frame(ts) {
    raf = requestAnimationFrame(frame)
    if (last >= 0) elapsed += Math.max(0, (ts - last) / 1000)
    last = ts
    // Slidev scales the slide with a transform, which no ResizeObserver sees
    if (frames < 60 || frames % 30 === 0) resize()
    frames++
    guard()
    draw(elapsed)
  }

  const onResize = () => resize()
  const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(onResize) : null
  ro?.observe(container)
  window.addEventListener('resize', onResize)
  const lost = (e) => { e.preventDefault(); onLost?.() }
  canvas.addEventListener('webglcontextlost', lost)

  resize()
  draw(0)

  return {
    camera,
    setPaused(p) {
      if (disposed) return
      if (p) { cancelAnimationFrame(raf); raf = 0; last = -1; guardT = 0 }
      else if (!raf) { last = -1; resize(); raf = requestAnimationFrame(frame) }
    },
    restart() { elapsed = 0; last = -1 },
    dispose() {
      if (disposed) return
      disposed = true
      cancelAnimationFrame(raf); raf = 0
      ro?.disconnect()
      window.removeEventListener('resize', onResize)
      canvas.removeEventListener('webglcontextlost', lost)
      volumeGeo.dispose(); volumeMat.dispose()
      streakGeo.dispose(); streakMat.dispose()
      lut.dispose()
      renderer.dispose()
    },
  }
}

// the earlier name
export const createScene = createBraggScene
