// The trigger scene behind TriggerScene.vue: why LHCb chooses, in real time,
// which collisions to keep. Framework-free: three.js and the kit's sound.
//
// What is drawn, and what each thing is:
//   bunches    two bunches of protons meeting head-on at the interaction
//              point; squeezed there (the beams are focused at the point).
//              Above about ten crossings a second they run into two beams
//   flash      the collisions of one crossing
//   tracks     a few particles of that crossing, leaving forward (LHCb looks
//              one way along the beam)
//   packet     the event: the same tracks, read out, as a small cluster that
//              flows along the stream to the right
//   plane      the trigger: almost every event ends on it, as dust that
//              sinks and fades; about one in four hundred goes on, brighter
//   store      the kept events, in rows; it holds earlier ones from the
//              start and each kept event adds one light
//
// The story runs on its own clock (restart() puts it back to 0): a crossing
// every 1.5 s, then the rate grows exponentially from 4.5 s to 24 s, a
// thousand a second from then on. The camera makes one move, from the
// interaction point out to the whole line, in 26 s. Sound (the kit's): a
// click per crossing; as the clicks get too fast to count a quiet tone takes
// over, rising with the rate; a lower tick for each kept event.
import * as THREE from 'three'
import { tick, warm, ready, muted } from '../kit/sound.js'

const TAU = Math.PI * 2
const clamp01 = (x) => Math.min(1, Math.max(0, x))
const lerp = (a, b, u) => a + (b - a) * u
const smooth = (x) => { x = clamp01(x); return x * x * (3 - 2 * x) }
const smoother = (x) => { x = clamp01(x); return x * x * x * (x * (6 * x - 15) + 10) }

function mulberry32(a) {
  return () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0
    let t = Math.imul(a ^ (a >>> 15), 1 | a)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

// ---- the story's clock ----------------------------------------------------------------------
const R0 = 1 / 1.5                      // crossings a second at the start
const T_FIRST = 1.0                     // the first crossing
const T_HOLD = 4.5, T_FULL = 24         // the rate grows between these
const R_MAX = 1000                      // crossings a second drawn at full rate
const K_RATE = Math.log(R_MAX / R0) / (T_FULL - T_HOLD)
const PHI_HOLD = R0 * T_HOLD, PHI_FULL = PHI_HOLD + (R_MAX - R0) / K_RATE, PHI_0 = R0 * T_FIRST
const P_KEEP = 1 / 400                  // the share the trigger keeps
const K_FIRST = 77, K_SECOND = 300      // the first two kept events (they meet the plane at 18 s and 22 s)
const T_MOVE = 26                       // the camera's move
const MAX_DT = 0.1

const rate = (t) => t < T_HOLD ? R0 : t < T_FULL ? R0 * Math.exp(K_RATE * (t - T_HOLD)) : R_MAX
// crossings up to t, as a real number, and the time of the p-th
const phi = (t) => t <= 0 ? 0 : t < T_HOLD ? R0 * t
  : t < T_FULL ? PHI_HOLD + (R0 / K_RATE) * (Math.exp(K_RATE * (t - T_HOLD)) - 1) : PHI_FULL + R_MAX * (t - T_FULL)
const phiInv = (p) => p <= PHI_HOLD ? p / R0
  : p <= PHI_FULL ? T_HOLD + Math.log(1 + (p - PHI_HOLD) * K_RATE / R0) / K_RATE : T_FULL + (p - PHI_FULL) / R_MAX

// ---- the line: interaction point, stream, trigger plane, store ------------------------------
const TILT = 11 * Math.PI / 180         // the beam against the stream, so the two do not overlap
const B = [Math.cos(TILT), 0, -Math.sin(TILT)]     // forward along the beam
const V = 2                             // the stream's speed
const X_F = 6, X_S = 12.8               // the plane, the store's near face
const T_F = X_F / V, T_S = (X_S - X_F) / V
const PLANE_HALF = 2.0
const NF = 7                            // tracks drawn per event
const MINI = 0.05                       // a packet is its event at this scale
const R_STREAM = 0.30
const N_KEPT = 48, N_REG = 6400, N_PKT = N_KEPT + N_REG
const LIFE_REG = T_F + 2.3, LIFE_KEPT = T_F + T_S + 0.35

const VB = 4, WIN = 3.2                 // bunch speed; the beam is drawn this far either side of the point
const LOOK = WIN / VB + 0.05            // crossings are planned this far ahead, for their bunches
const N_SLOT = 20, PER_BUNCH = 900, N_CONT = 5000
const BUNCH_MAX_RATE = 12
const SIG_S = 0.26, SIG_T = 0.02, BETA = 2.0

const NXS = 12, NZS = 1, PER_LAYER = NXS * NZS, PITCH = 0.15
const N_LAYERS = 38, N_RING = (N_LAYERS + 3) * PER_LAYER
const PRE = 20 * PER_LAYER              // events already in the store
const Y_BASE = -1.8

const CAM = {
  fov: 30, d0: 4.2, d1: 21.5,
  yaw0: -5 * Math.PI / 180, yaw1: -17 * Math.PI / 180,
  pitch0: 7 * Math.PI / 180, pitch1: 8.5 * Math.PI / 180,
  // where the interaction point sits left of the middle, as a share of the distance
  off0: 0.131, off1: 0.276, y0: 0.0, y1: 0.55,
}

const CLICK_RATE = 18
const TRACK_RATE = 24                   // events a second whose tracks are drawn, at most

// ---- shaders --------------------------------------------------------------------------------
const f = (x) => { const s = Number(x).toFixed(5); return s.includes('.') ? s : s + '.0' }
const v3 = (a) => `vec3(${f(a[0])}, ${f(a[1])}, ${f(a[2])})`

const COMMON = /* glsl */`
  const float TAU = 6.28318530718;
  const vec3 B = ${v3(B)};
  const vec3 N1 = vec3(0.0, 1.0, 0.0);
  const vec3 N2 = ${v3([B[2], 0, -B[0]])};
  float hash(float n) { return fract(sin(n) * 43758.5453123); }
  uniform float uScroll;
  vec3 slotPos(float n) {
    float layer = floor(n / ${f(PER_LAYER)});
    float w = n - layer * ${f(PER_LAYER)};
    float iz = floor(w / ${f(NXS)}), ix = w - iz * ${f(NXS)};
    return vec3(${f(X_S)} + ix * ${f(PITCH)}, ${f(Y_BASE)} + (layer - uScroll) * ${f(PITCH)}, (iz - ${f((NZS - 1) / 2)}) * ${f(PITCH)});
  }
`

// One instance is one track of one event; NF instances share a packet's
// attribute. The whole life of the event is a function of its age.
const PACKET_VS = /* glsl */`
  attribute vec2 aQ;                    // along 0..1, across -1..1
  attribute vec4 aPkt;                  // crossing time, seed, kept, the store slot
  uniform float uTime, uWidth, uTrackA, uStreamA, uShare, uThin;
  uniform vec2 uRes;
  varying vec3 vCol;
  varying float vA, vV, vHalo;
  varying vec3 vL;                      // px along from the first end, length, half width
  ${COMMON}
  void main() {
    float a = uTime - aPkt.x;
    bool kept = aPkt.z > 0.5;
    vA = 0.0; vV = 0.0; vHalo = 0.0; vCol = vec3(0.0); vL = vec3(0.0);
    if (a <= 0.0 || a >= (kept ? ${f(LIFE_KEPT)} : ${f(LIFE_REG)})) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
    float fi = float(gl_InstanceID - (gl_InstanceID / ${NF}) * ${NF});
    float seed = aPkt.y;

    // the track: forward, inside about 300 mrad of the beam
    float h1 = hash(seed + fi * 17.13), h2 = hash(seed * 1.37 + fi * 5.71 + 3.1), h3 = hash(seed * 2.11 + fi * 9.37 + 7.7);
    float th = 0.03 + 0.27 * pow(h1, 1.15), ph = TAU * h2;
    vec3 d = normalize(B + tan(th) * (cos(ph) * N1 + sin(ph) * N2));
    vec3 r1 = d * ((0.9 + 2.3 * h3) * (1.0 - exp(-a / 0.07)));
    vec3 rc = B * 1.1;

    // read out: the event shrinks to a packet and joins the stream
    float k = smoothstep(0.40, 1.25, a);
    float s = pow(${f(MINI)}, k);
    vec2 o = (vec2(hash(seed * 3.3 + 1.0), hash(seed * 4.7 + 2.0)) + vec2(hash(seed * 5.9 + 3.0), hash(seed * 7.3 + 4.0)) - 1.0) * ${f(R_STREAM)};
    vec3 S = vec3(${f(V)} * a, o.x, o.y);
    vec3 c = mix(rc, S, k);
    vec3 p0 = c - s * rc, p1 = c + s * (r1 - rc);
    // at high rates the tracks of a sample of the events are drawn; the rest show once they are packets
    // (and dimmer while they are still large, so the mouth of the stream is not a white wedge)
    float alpha = mix(mix(uTrackA, uStreamA, k), uStreamA * smoothstep(0.4, 1.0, k) * pow(${f(MINI)} / s, 0.75), uThin);
    if (hash(seed * 9.1 + 5.0) < uShare) alpha = max(alpha, mix(uTrackA, uStreamA, k) * (1.0 - smoothstep(0.3, 0.9, k) * uThin));
    vec3 col = mix(vec3(0.86, 0.93, 1.0), vec3(0.50, 0.74, 1.0), k);
    float wmul = 1.0;

    float e = a - ${f(T_F)};
    if (e > 0.0) {
      if (kept) {
        // kept: on to its place in the store
        vec3 c2 = mix(S, slotPos(aPkt.w), smoothstep(${f(T_S - 1.8)}, ${f(T_S)}, e));
        p0 += c2 - c; p1 += c2 - c; c = c2;
        float flare = exp(-e / 0.25);
        alpha = (0.95 + 0.6 * flare) * (1.0 - smoothstep(${f(T_S - 0.1)}, ${f(T_S + 0.3)}, e));
        col = vec3(0.93, 0.97, 1.0);
        wmul = 1.7;
        if (fi < 0.5) { p0 = c; p1 = c; vHalo = 1.0; wmul = 15.0 + 13.0 * flare; alpha *= 0.5; }
      } else {
        // not kept: each track a mote that stops behind the plane, sinks and fades
        vec3 m = 0.5 * (p0 + p1), hv = 0.5 * (p1 - p0) * (1.0 - smoothstep(0.0, 0.3, e));
        vec3 rd = vec3(hash(seed + fi * 3.1 + 11.0), hash(seed + fi * 4.3 + 12.0), hash(seed + fi * 6.7 + 13.0)) - 0.5;
        m.x += ${f(V * 0.25)} * (1.0 - exp(-e / 0.25)) - ${f(V)} * e;
        m += rd * (0.34 * (1.0 - exp(-e / 0.45)));
        m.y -= 0.42 * pow(e, 1.6);
        p0 = m - hv; p1 = m + hv;
        alpha = uStreamA * (0.9 + 0.9 * exp(-e / 0.12)) * (1.0 - smoothstep(0.2, 2.3, e));
        col = vec3(0.42, 0.56, 0.78);
        wmul = 1.25;
      }
    }

    // a line of constant width on screen, with round ends
    vec4 c0 = projectionMatrix * modelViewMatrix * vec4(p0, 1.0), c1 = projectionMatrix * modelViewMatrix * vec4(p1, 1.0);
    vec2 d2 = (c1.xy / c1.w - c0.xy / c0.w) * uRes * 0.5;
    float len = length(d2);
    vec2 dir = len > 1e-3 ? d2 / len : vec2(1.0, 0.0);
    float hw = 0.5 * uWidth * wmul, pad = hw + 1.0;
    vec4 cc = mix(c0, c1, aQ.x);
    vec2 off = dir * ((aQ.x * 2.0 - 1.0) * pad) + vec2(-dir.y, dir.x) * (aQ.y * pad);
    cc.xy += off * 2.0 / uRes * cc.w;
    gl_Position = cc;
    vL = vec3(aQ.x * len + (aQ.x * 2.0 - 1.0) * pad, len, hw);
    vV = aQ.y * pad;
    vA = alpha; vCol = col;
  }
`
const PACKET_FS = /* glsl */`
  varying vec3 vCol;
  varying float vA, vV, vHalo;
  varying vec3 vL;
  void main() {
    float dist = length(vec2(vL.x - clamp(vL.x, 0.0, vL.y), vV));
    float m = vHalo > 0.5 ? exp(-3.5 * dist * dist / (vL.z * vL.z)) : clamp(vL.z + 0.5 - dist, 0.0, 1.0);
    gl_FragColor = vec4(vCol * (vA * m), 1.0);
  }
`

// The protons: points of a bunch (a slot's crossing time moves it), and above
// about ten crossings a second points of two unbroken beams.
const BEAM_VS = /* glsl */`
  attribute vec3 aG;                    // unit gaussians: along, and two across
  attribute vec3 aInfo;                 // bunch slot (-1: the unbroken beam), direction, place along
  uniform float uTc[${N_SLOT}];
  uniform float uTime, uPx, uBunchA, uContA;
  varying float vA;
  ${COMMON}
  void main() {
    float s, alpha;
    if (aInfo.x >= 0.0) { s = ${f(VB)} * (uTime - uTc[int(aInfo.x + 0.5)]) + aG.x * ${f(SIG_S)}; alpha = uBunchA; }
    else { s = mod(aInfo.z + ${f(VB)} * uTime, ${f(2 * WIN)}) - ${f(WIN)}; alpha = uContA; }
    alpha *= 1.0 - smoothstep(${f(0.55 * WIN)}, ${f(WIN)}, abs(s));
    vA = 0.0;
    if (alpha < 0.002) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 1.0; return; }
    // focused at the point: wider away from it
    vec3 p = B * (aInfo.y * s) + (N1 * aG.y + N2 * aG.z) * (${f(SIG_T)} * sqrt(1.0 + s * s / ${f(BETA * BETA)}));
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    gl_PointSize = clamp(uPx * 0.06 / -mv.z, 2.0, 44.0);
    vA = alpha;
  }
`
const DOT_FS = /* glsl */`
  uniform vec3 uColor;
  varying float vA;
  void main() {
    vec2 q = gl_PointCoord * 2.0 - 1.0;
    float r2 = dot(q, q);
    if (r2 > 1.0) discard;
    gl_FragColor = vec4(uColor * (vA * exp(-3.2 * r2)), 1.0);
  }
`

const STORE_VS = /* glsl */`
  attribute vec2 aSlot;                 // which event of the store, when it arrives
  uniform float uTime, uPx;
  varying float vA;
  ${COMMON}
  void main() {
    float age = uTime - aSlot.y;
    vA = 0.0;
    if (aSlot.x < 0.0 || age <= 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 1.0; return; }
    vec3 p = slotPos(aSlot.x);
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    float fresh = exp(-age / 1.6);
    gl_PointSize = clamp(uPx * 0.082 * (1.0 + 0.9 * fresh) / -mv.z, 1.8, 40.0);
    // the oldest row leaves at the bottom when the store is full
    float low = smoothstep(${f(Y_BASE - PITCH)}, ${f(Y_BASE - 0.2 * PITCH)}, p.y);
    vA = low * (0.84 + 0.16 * hash(aSlot.x * 1.7 + 0.3)) * (1.0 - exp(-age / 0.15)) * (1.0 + 1.5 * fresh);
  }
`

const PLANE_VS = /* glsl */`
  varying vec2 vUv;
  void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }
`
const PLANE_FS = /* glsl */`
  uniform float uHit, uKeep;
  varying vec2 vUv;
  void main() {
    float edge = max(abs(vUv.x), abs(vUv.y));
    float rim = smoothstep(0.94, 0.985, edge);
    float r2 = dot(vUv, vUv);
    float a = 0.026 + 0.085 * rim + uHit * 0.20 * exp(-r2 / 0.02) + uKeep * 0.55 * exp(-r2 / 0.008);
    a *= 1.0 - smoothstep(0.985, 1.0, edge);
    gl_FragColor = vec4(vec3(0.42, 0.72, 1.0) * a, 1.0);
  }
`

const FLASH_VS = /* glsl */`
  uniform float uSize;
  varying vec2 vUv;
  void main() {
    vUv = position.xy;
    vec4 mv = modelViewMatrix * vec4(0.0, 0.0, 0.0, 1.0);
    mv.xy += position.xy * uSize;
    gl_Position = projectionMatrix * mv;
  }
`
const FLASH_FS = /* glsl */`
  uniform float uLevel;
  varying vec2 vUv;
  void main() {
    float r2 = dot(vUv, vUv);
    float g = (0.45 * exp(-r2 * 9.0) + exp(-r2 * 70.0)) * (1.0 - smoothstep(0.7, 1.0, sqrt(r2)));
    gl_FragColor = vec4(vec3(0.86, 0.93, 1.0) * (g * uLevel), 1.0);
  }
`

/**
 * @param {HTMLCanvasElement} canvas
 * @param {HTMLElement} container  the scene follows its size
 * @param {{ onLost?: () => void, sound?: boolean }} [opts]
 * @returns {{ setPaused(p: boolean): void, restart(): void, dispose(): void }}
 */
export function createTriggerScene(canvas, container, { onLost, sound = true } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: false, powerPreference: 'high-performance' })
  renderer.setClearColor(0x000000, 1)
  const baseDpr = Math.min(window.devicePixelRatio || 1, 1.5)
  let dprScale = 1
  renderer.setPixelRatio(baseDpr)

  const disposables = []
  const keep = (x) => { disposables.push(x); return x }
  const uTime = { value: 0 }, uPx = { value: 1000 }, uScroll = { value: 0 }, uRes = { value: new THREE.Vector2(1, 1) }
  const additive = { transparent: true, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false }

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(CAM.fov, 16 / 9, 0.1, 200)
  const add = (o) => { o.frustumCulled = false; scene.add(o); return o }

  // ---- the beams ----
  const N_BEAM = 2 * (N_SLOT * PER_BUNCH + N_CONT)
  const beamGeo = keep(new THREE.BufferGeometry())
  {
    const g = new Float32Array(N_BEAM * 3), info = new Float32Array(N_BEAM * 3), rnd = mulberry32(40)
    const gauss = () => { let s = 0; for (let i = 0; i < 4; i++) s += rnd(); return (s - 2) * 1.732 }
    let i = 0
    for (const dirn of [1, -1]) {
      for (let slot = -1; slot < N_SLOT; slot++) {
        const n = slot < 0 ? N_CONT : PER_BUNCH
        for (let j = 0; j < n; j++, i++) {
          g[i * 3] = gauss(); g[i * 3 + 1] = gauss(); g[i * 3 + 2] = gauss()
          info[i * 3] = slot; info[i * 3 + 1] = dirn; info[i * 3 + 2] = rnd() * 2 * WIN
        }
      }
    }
    beamGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N_BEAM * 3), 3))
    beamGeo.setAttribute('aG', new THREE.BufferAttribute(g, 3))
    beamGeo.setAttribute('aInfo', new THREE.BufferAttribute(info, 3))
  }
  const tc = new Float32Array(N_SLOT)
  const beamMat = keep(new THREE.ShaderMaterial({
    vertexShader: BEAM_VS, fragmentShader: DOT_FS, ...additive,
    uniforms: { uTime, uPx, uScroll, uTc: { value: tc }, uBunchA: { value: 0 }, uContA: { value: 0 }, uColor: { value: new THREE.Color(0.80, 0.90, 1.0) } },
  }))
  add(new THREE.Points(beamGeo, beamMat))

  // ---- the collisions of a crossing ----
  const quad = () => {
    const g = keep(new THREE.BufferGeometry())
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3))
    g.setIndex([0, 1, 2, 0, 2, 3])
    return g
  }
  const flashMat = keep(new THREE.ShaderMaterial({
    vertexShader: FLASH_VS, fragmentShader: FLASH_FS, ...additive,
    uniforms: { uLevel: { value: 0 }, uSize: { value: 0.55 } },
  }))
  add(new THREE.Mesh(quad(), flashMat))

  // ---- the events: tracks, packets, dust, the kept ----
  const pktGeo = keep(new THREE.InstancedBufferGeometry())
  pktGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(12), 3))
  pktGeo.setAttribute('aQ', new THREE.BufferAttribute(new Float32Array([0, -1, 1, -1, 1, 1, 0, 1]), 2))
  pktGeo.setIndex([0, 1, 2, 0, 2, 3])
  const aPkt = new THREE.InstancedBufferAttribute(new Float32Array(N_PKT * 4), 4, false, NF)
  aPkt.setUsage(THREE.DynamicDrawUsage)
  pktGeo.setAttribute('aPkt', aPkt)
  pktGeo.instanceCount = N_PKT * NF
  const pktMat = keep(new THREE.ShaderMaterial({
    vertexShader: PACKET_VS, fragmentShader: PACKET_FS, ...additive,
    uniforms: { uTime, uScroll, uRes, uWidth: { value: 1.25 }, uTrackA: { value: 0.9 }, uStreamA: { value: 0.8 }, uShare: { value: 1 }, uThin: { value: 0 } },
  }))
  add(new THREE.Mesh(pktGeo, pktMat))

  // ---- the trigger ----
  const planeGeo = keep(new THREE.BufferGeometry())
  {
    const h = PLANE_HALF
    planeGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([X_F, -h, -h, X_F, -h, h, X_F, h, h, X_F, h, -h]), 3))
    planeGeo.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([-1, -1, 1, -1, 1, 1, -1, 1]), 2))
    planeGeo.setIndex([0, 1, 2, 0, 2, 3])
  }
  const planeMat = keep(new THREE.ShaderMaterial({
    vertexShader: PLANE_VS, fragmentShader: PLANE_FS, ...additive, side: THREE.DoubleSide,
    uniforms: { uHit: { value: 0 }, uKeep: { value: 0 } },
  }))
  add(new THREE.Mesh(planeGeo, planeMat))

  // ---- the store ----
  const storeGeo = keep(new THREE.BufferGeometry())
  storeGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N_RING * 3), 3))
  const aSlot = new THREE.BufferAttribute(new Float32Array(N_RING * 2), 2)
  aSlot.setUsage(THREE.DynamicDrawUsage)
  storeGeo.setAttribute('aSlot', aSlot)
  const storeMat = keep(new THREE.ShaderMaterial({
    vertexShader: STORE_VS, fragmentShader: DOT_FS, ...additive,
    uniforms: { uTime, uPx, uScroll, uColor: { value: new THREE.Color(0.84, 0.93, 1.0) } },
  }))
  add(new THREE.Points(storeGeo, storeMat))

  // ---- sound ----
  const TONE_PEAK = 0.016
  let tone = null, toneLvl = 0, toneF = 0, toneMuted = false
  function setTone(level, freq) {
    if (!sound) return
    try {
      if (!tone) {
        if (level < 0.005 || !ready()) return
        const a = warm()
        if (!a) return
        const o = a.createOscillator(); o.type = 'triangle'; o.frequency.value = freq
        const lp = a.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 520; lp.Q.value = 0.5
        const g = a.createGain(); g.gain.value = 0
        o.connect(lp); lp.connect(g); g.connect(a.destination); o.start()
        tone = { a, o, g }; toneLvl = -1
      }
      const m = muted()
      if (Math.abs(level - toneLvl) < 0.01 && Math.abs(freq - toneF) <= toneF * 0.004 && m === toneMuted && (level > 0 || toneLvl === 0)) return
      toneLvl = level; toneF = freq; toneMuted = m
      const now = tone.a.currentTime
      tone.g.gain.setTargetAtTime(m ? 0 : TONE_PEAK * level, now, level > 0 ? 0.2 : 0.06)
      if (freq > 0) tone.o.frequency.setTargetAtTime(freq, now, 0.12)
    } catch {}
  }
  function endTone() {
    if (!tone) return
    try {
      const now = tone.a.currentTime
      tone.g.gain.setTargetAtTime(0, now, 0.04)
      tone.o.stop(now + 0.4)
      const g = tone.g
      setTimeout(() => { try { g.disconnect() } catch {} }, 600)
    } catch {}
    tone = null
  }
  const click = (gain) => { if (sound) tick({ freq: 2300, gain, decay: 0.03, pan: -0.3, maxPerSec: 22 }) }
  const bell = () => { if (sound) tick({ freq: 900, gain: 0.06, decay: 0.11, pan: 0.15, maxPerSec: 40 }) }

  // ---- the story ----
  let t = 0, rnd = mulberry32(2022)
  let nSched = 0, nNow = 0, slotHead = 0, regHead = 0, keptHead = 0, stored = PRE
  let flash = 0, keepGlow = 0, clickAcc = 0
  const keptAt = []                      // when each kept event in flight meets the plane
  let regLo = Infinity, regHi = -1, regWrapped = false, keptDirty = false, storeDirty = false

  function spawn(k, when) {
    if (rate(when) < BUNCH_MAX_RATE) tc[slotHead++ % N_SLOT] = when
    const kept = k === K_FIRST || k === K_SECOND || (k > K_SECOND && rnd() < P_KEEP)
    let i, n = 0
    if (kept) {
      i = keptHead++ % N_KEPT
      n = stored++
      const r = n % N_RING
      aSlot.array[r * 2] = n; aSlot.array[r * 2 + 1] = when + T_F + T_S - 0.1
      keptAt.push(when + T_F)
      keptDirty = storeDirty = true
    } else {
      const j = regHead++ % N_REG
      i = N_KEPT + j
      if (j < regLo) regLo = j
      if (j > regHi) regHi = j
      if (j === 0 && regHead > 1) regWrapped = true
    }
    const a = aPkt.array
    a[i * 4] = when; a[i * 4 + 1] = rnd() * 900; a[i * 4 + 2] = kept ? 1 : 0; a[i * 4 + 3] = n
  }

  function step(dt) {
    t += dt
    uTime.value = t
    const r = rate(t), lr = Math.log(r)

    // crossings to come, planned ahead so their bunches can set off
    const upTo = Math.floor(phi(t + LOOK) - PHI_0) + 1
    for (let guard = 0; nSched < upTo && guard < 2000; guard++, nSched++) spawn(nSched, phiInv(nSched + PHI_0))

    // crossings that have just happened
    flash *= Math.exp(-dt / 0.11)
    keepGlow *= Math.exp(-dt / 0.3)
    const done = Math.floor(phi(t) - PHI_0) + 1
    const cnt = done - nNow
    nNow = done
    if (cnt > 0) {
      flash = Math.min(1.25, flash + cnt / (1 + r / 6))
      if (r < CLICK_RATE) for (let i = 0; i < Math.min(cnt, 2); i++) click(0.04)
    }
    if (r >= CLICK_RATE) {
      // too fast to count: a steady patter that gives way to the tone
      clickAcc += dt * CLICK_RATE
      if (clickAcc >= 1) {
        clickAcc %= 1
        const g = 0.04 * (1 - smooth((lr - Math.log(CLICK_RATE)) / (Math.log(220) - Math.log(CLICK_RATE))))
        if (g > 0.002) click(g)
      }
    }
    while (keptAt.length && keptAt[0] <= t) { keptAt.shift(); keepGlow = 1; bell() }
    const fuse = smooth((lr - Math.log(14)) / (Math.log(110) - Math.log(14)))
    setTone(fuse * (1 - 0.45 * smooth((t - T_FULL) / 10)), Math.min(220, Math.max(40, 55 * Math.pow(r / 20, 0.354))))

    // brightness against the rate, so a thousand a second read as a stream and not a white bar
    pktMat.uniforms.uTrackA.value = 0.92 / (1 + Math.min(r, TRACK_RATE) / 10)
    pktMat.uniforms.uShare.value = Math.min(1, TRACK_RATE / r)
    pktMat.uniforms.uThin.value = smooth((lr - Math.log(20)) / (Math.log(150) - Math.log(20)))
    pktMat.uniforms.uStreamA.value = 0.85 / Math.pow(1 + r / 40, 0.82)
    beamMat.uniforms.uBunchA.value = 0.05 * (1 - smooth((r - 6) / (BUNCH_MAX_RATE - 1 - 6)))
    beamMat.uniforms.uContA.value = 0.022 * smooth((r - 5) / (BUNCH_MAX_RATE - 5))
    flashMat.uniforms.uLevel.value = flash * lerp(1, 0.7, fuse)
    const rHit = rate(t - T_F)
    planeMat.uniforms.uHit.value = t > T_F + T_FIRST ? Math.min(1, 0.25 + 0.75 * smooth(Math.log(rHit / R0) / Math.log(R_MAX / R0))) : 0
    planeMat.uniforms.uKeep.value = keepGlow

    // a full store lets its oldest row go
    const top = Math.floor((stored - 1) / PER_LAYER)
    uScroll.value += (Math.max(0, top - (N_LAYERS - 1)) - uScroll.value) * (1 - Math.exp(-dt / 1.5))
  }

  const target = new THREE.Vector3()
  function placeCamera() {
    const u = smoother(t / T_MOVE)
    // a narrow container: stand further back, so the whole line still fits
    const d = CAM.d0 * Math.pow(CAM.d1 * Math.max(1, (16 / 9) / camera.aspect) / CAM.d0, u)
    // after the move, a slow sway
    const ts = t - T_MOVE * 0.8
    const sway = smooth(ts / 14) * Math.sin(ts * TAU / 58)
    const yaw = lerp(CAM.yaw0, CAM.yaw1, u) + sway * 0.022
    const pitch = lerp(CAM.pitch0, CAM.pitch1, u) + sway * 0.004
    target.set(d * lerp(CAM.off0, CAM.off1, u), lerp(CAM.y0, CAM.y1, u), 0)
    camera.position.set(target.x + d * Math.sin(yaw) * Math.cos(pitch), target.y + d * Math.sin(pitch), d * Math.cos(yaw) * Math.cos(pitch))
    camera.lookAt(target)
    camera.updateMatrixWorld()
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
    uRes.value.copy(buf)
    uPx.value = buf.y / (2 * Math.tan(CAM.fov * Math.PI / 360))
    pktMat.uniforms.uWidth.value = Math.max(1.0, 1.25 * buf.y / 1080)
  }
  const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(() => resize()) : null
  ro?.observe(container)
  const onWinResize = () => resize()
  window.addEventListener('resize', onWinResize)

  function draw() {
    if (regHi >= 0) {
      if (regWrapped) aPkt.addUpdateRange(N_KEPT * 4, N_REG * 4)
      else aPkt.addUpdateRange((N_KEPT + regLo) * 4, (regHi - regLo + 1) * 4)
      aPkt.needsUpdate = true
      regLo = Infinity; regHi = -1; regWrapped = false
    }
    if (keptDirty) { aPkt.addUpdateRange(0, N_KEPT * 4); aPkt.needsUpdate = true; keptDirty = false }
    if (storeDirty) { aSlot.needsUpdate = true; storeDirty = false }
    renderer.render(scene, camera)
  }

  // ---- the loop ----
  let raf = 0, running = false, last = 0, disposed = false, frames = 0
  let guardT = 0, guardN = 0, guardStage = 0
  function frame(now) {
    if (!running) return
    raf = requestAnimationFrame(frame)
    const raw = Math.max(0, (now - last) / 1000)
    last = now
    if ((frames++ & 15) === 0) resize()            // a slide deck scales its slide with a transform: no resize event
    step(Math.min(raw, MAX_DT))
    placeCamera()
    draw()
    // a slow machine: fewer pixels, twice at most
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
    else setTone(0, 0)
  }
  function restart() {
    t = 0; rnd = mulberry32(2022)
    nSched = 0; nNow = 0; slotHead = 0; regHead = 0; keptHead = 0; stored = PRE
    flash = 0; keepGlow = 0; clickAcc = 0; keptAt.length = 0
    tc.fill(1e9)
    const a = aPkt.array
    a.fill(0)
    for (let i = 0; i < N_PKT; i++) a[i * 4] = 1e9
    aPkt.clearUpdateRanges(); aPkt.needsUpdate = true
    regLo = Infinity; regHi = -1; regWrapped = false; keptDirty = false
    const s = aSlot.array
    for (let i = 0; i < N_RING; i++) { s[i * 2] = i < PRE ? i : -1; s[i * 2 + 1] = -100 }
    storeDirty = true
    uScroll.value = 0
    guardT = 0; guardN = 0
    setTone(0, 0)
    if (!disposed) { resize(); step(0); placeCamera(); draw() }
  }

  const lost = (e) => { e.preventDefault(); setRunning(false); endTone(); onLost?.() }
  canvas.addEventListener('webglcontextlost', lost)

  resize(true)
  restart()

  return {
    restart,
    setPaused: (p) => setRunning(!p),
    get time() { return t },
    dispose() {
      if (disposed) return
      setRunning(false)
      disposed = true
      endTone()
      ro?.disconnect()
      window.removeEventListener('resize', onWinResize)
      canvas.removeEventListener('webglcontextlost', lost)
      for (const d of disposables) d.dispose()
      renderer.dispose()
      renderer.forceContextLoss()
    },
  }
}
