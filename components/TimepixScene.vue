<script setup>
// A Timepix hybrid pixel detector recording single particles.
//
// What is on screen, all of it physical (units: millimetres):
//   - the silicon sensor, 300 um thick, with the 256 x 256 matrix of 55 um
//     pixels (14.08 mm a side) and its guard ring, bump-bonded on the readout
//     chip, whose periphery is wire-bonded to the carrier board;
//   - particles arriving at random: a thin streak for the particle, and the
//     pixels it crosses lit by the charge it left (cool blue to white), fading
//     over seconds like an accumulating frame;
//       gamma / X-ray  1-4 pixels
//       electron       a thin curly track, densest where it stops
//       muon           a long straight line, the odd delta-ray spur
//       alpha          a round saturated blob
//   - the camera: one continuous pull-up and rotation from a grazing close-up
//     to the whole matrix seen almost top-down (about 28 s), then a slow sway.
//
// Runs only while the slide is active and only in the live slide / presenter
// views; anything else (overview, print, no WebGL2, reduced motion, a lost
// context) shows the `fallback` photograph. Coming back to the slide restarts
// the story. The clock is the rAF timestamp, so the headless shots tool can
// drive it (`pnpm talk shots NAME --slides N -- --dust 280` is second 28).
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import * as THREE from 'three'
import { tick } from './kit/sound.js'
import { asset } from './kit/asset.js'

const props = defineProps({ fallback: { type: String, default: '' } })

const root = ref(null)
const canvas = ref(null)
const veil = ref(null)
const isActive = useIsSlideActive()
const { $renderContext } = useSlideContext()
const isLive = computed(() => $renderContext.value === 'slide' || $renderContext.value === 'presenter')
const failed = ref(false)
const showFallback = computed(() => failed.value || !isLive.value)

// ---- the chip -------------------------------------------------------------
const N = 256
const PITCH = 0.055
const HALF = (N * PITCH) / 2          // 7.04
const SENSOR = 14.9                   // sensor edge, guard ring included
const SENSOR_T = 0.3
const CHIP_TOP = -(SENSOR_T + 0.02)   // readout chip top, under the bump bonds
const CHIP_T = 0.5
const BOARD_Y = CHIP_TOP - CHIP_T
const CHIP_Z0 = -7.3, CHIP_Z1 = 9.2   // the periphery sticks out on +z
const TAU = 7.5                       // s, decay of a lit pixel

// ---- the camera move --------------------------------------------------------
const T_MOVE = 28
const FOV = 30
const D0 = 2.8, D1 = 38
const EL0 = 18 * Math.PI / 180, EL1 = 80 * Math.PI / 180
const AZ0 = -58 * Math.PI / 180
const TG0 = [-2.4, 0, 1.8], TG1 = [0, 0, 1.7]

const lerp = (a, b, s) => a + (b - a) * s
const sstep = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u) }
const smoother = (x) => x * x * x * (x * (x * 6 - 15) + 10)
const G0 = smoother(0.12)
const gauss = () => {
  const u = 1 - Math.random(), v = Math.random()
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v)
}

// camera state at story time t: already moving at t = 0, at rest at T_MOVE,
// then a slow sway that fades in around the end of the move
function camState(t, o) {
  const u = Math.min(Math.max(t, 0) / T_MOVE, 1)
  const s = (smoother(0.12 + 0.88 * u) - G0) / (1 - G0)
  const w = sstep(T_MOVE - 8, T_MOVE + 8, t)
  const ph = (t - T_MOVE) * (2 * Math.PI / 80)
  o.az = lerp(AZ0, 0, s) + w * 0.035 * Math.sin(ph)
  o.el = lerp(EL0, EL1, s) - w * 0.035 * (0.5 - 0.5 * Math.cos(ph * 0.6))
  o.d = Math.exp(lerp(Math.log(D0), Math.log(D1), s)) * (1 - w * 0.03 * (0.5 - 0.5 * Math.cos(ph * 0.8)))
  o.tx = lerp(TG0[0], TG1[0], s)
  o.tz = lerp(TG0[2], TG1[2], s)
  return o
}

// ---- shaders ----------------------------------------------------------------
// What the metal reflects: a soft box low beyond the chip (the sheen of the
// grazing close-up), a weak light overhead, a dim room.
const ENV = /* glsl */`
vec3 envLight(vec3 R) {
  float d1 = max(dot(R, normalize(vec3(0.837, 0.342, -0.427))), 0.0);
  float d2 = max(dot(R, normalize(vec3(0.30, 0.93, -0.25))), 0.0);
  float box = pow(d1, 60.0) * 0.42 + pow(d1, 7.0) * 0.14;
  float top = pow(d2, 6.0) * 0.46;
  float room = 0.018 + 0.02 * max(R.y, 0.0);
  return vec3(0.80, 0.89, 1.0) * (box + top + room);
}
float fogAt(float dist, float focus) {
  return exp(-max(dist - focus * 1.15, 0.0) / (focus * 2.2));
}
`
const VERT = /* glsl */`
varying vec3 vW;
varying vec3 vN;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  #ifdef USE_INSTANCING
  w = modelMatrix * instanceMatrix * vec4(position, 1.0);
  #endif
  vW = w.xyz;
  vN = normal;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
const SENSOR_FRAG = /* glsl */`
precision highp float;
uniform sampler2D uCharge;
uniform vec3 uCam;
uniform float uFocus;
varying vec3 vW;
varying vec3 vN;
${ENV}
float hash(vec2 c) { return fract(sin(dot(c, vec2(127.1, 311.7))) * 43758.5453); }
vec3 ramp(float q) {
  float s = smoothstep(0.05, 0.9, q);
  return min(mix(vec3(0.40, 0.73, 1.0), vec3(0.90, 0.98, 1.0), s) * pow(q, 0.45) * 1.25, vec3(0.90, 0.975, 1.0));
}
void main() {
  vec3 toCam = uCam - vW;
  float dist = length(toCam);
  vec3 V = toCam / dist;
  vec3 Nn = normalize(vN);
  vec3 R = reflect(-V, Nn);
  float fres = pow(1.0 - max(dot(Nn, V), 0.0), 5.0);
  float fog = fogAt(dist, uFocus);
  vec3 col;
  if (Nn.y > 0.5) {
    vec2 p = (vW.xz + ${HALF.toFixed(3)}) / ${PITCH.toFixed(3)};
    vec2 fw = fwidth(p) + 1e-4;
    float lod = max(fw.x, fw.y);
    vec2 in2 = step(vec2(0.0), p) * step(p, vec2(${N}.0));
    float inside = in2.x * in2.y;
    vec2 cell = floor(p);
    vec2 f = p - cell;
    vec2 e = min(f, 1.0 - f);
    // the pixel pads and the gaps between them; below about two screen pixels
    // a pad the lines dissolve into their mean (no moire)
    vec2 fade = smoothstep(vec2(0.22), vec2(0.6), fw);
    vec2 m = mix(smoothstep(0.075 - fw * 0.75, 0.075 + fw * 0.75, e), vec2(0.85), fade);
    float pad = m.x * m.y;
    float fine = 1.0 - smoothstep(0.12, 0.45, lod);
    float bump = (1.0 - smoothstep(0.19 - lod, 0.19 + lod, length(f - 0.5))) * fine;
    float F0 = mix(0.06, 0.40 + (hash(cell) - 0.5) * 0.10 * fine, pad) + bump * 0.14;
    // outside the matrix: the guard ring
    vec2 dE = max(-p, p - ${N}.0) * ${PITCH.toFixed(3)};
    float dOut = max(dE.x, dE.y);
    float wOut = max(fw.x, fw.y) * ${PITCH.toFixed(3)};
    float ring = smoothstep(0.035 + wOut, 0.035, abs(dOut - 0.13)) + smoothstep(0.02 + wOut, 0.02, abs(dOut - 0.26));
    F0 = mix(0.30 * (1.0 - 0.75 * min(ring, 1.0)), F0, inside);
    col = envLight(R) * (F0 + (1.0 - F0) * fres) * fog;
    // the charge each pixel holds: a square on the grid when close, the
    // filtered frame when far
    vec2 uv = p / ${N}.0;
    float q0 = textureLod(uCharge, (cell + 0.5) / ${N}.0, 0.0).r; q0 *= q0;
    vec2 s2 = mix(smoothstep(0.045 - fw * 0.75, 0.045 + fw * 0.75, e), vec2(1.0), smoothstep(vec2(0.12), vec2(0.4), fw));
    float ql = texture(uCharge, uv).r; ql *= ql;
    float q = mix(q0 * s2.x * s2.y, ql, smoothstep(0.3, 0.7, lod)) * inside;
    // a cheap glow from the frame's own mip levels, stronger when the pixels are small
    float far = smoothstep(0.15, 0.5, lod);
    float g = (textureLod(uCharge, uv, 2.0).r * 0.7 + textureLod(uCharge, uv, 3.5).r * 0.5) * inside;
    col += (ramp(q) * (1.0 + 0.2 * far) + vec3(0.25, 0.62, 1.0) * g * (0.35 + 0.6 * far)) * sqrt(fog);
  } else {
    col = (envLight(R) * (0.10 + 0.9 * fres) * 0.7 + vec3(0.003, 0.004, 0.006)) * fog;
  }
  gl_FragColor = vec4(col, 1.0);
}
`
const METAL_FRAG = /* glsl */`
precision highp float;
uniform vec3 uCam;
uniform float uFocus;
uniform float uF0;
uniform vec3 uTint;
uniform float uBoard;
varying vec3 vW;
varying vec3 vN;
${ENV}
void main() {
  vec3 toCam = uCam - vW;
  float dist = length(toCam);
  vec3 V = toCam / dist;
  vec3 Nn = normalize(vN);
  vec3 R = reflect(-V, Nn);
  float fres = pow(1.0 - max(dot(Nn, V), 0.0), 5.0);
  vec3 col = envLight(R) * (uF0 + (1.0 - uF0) * fres) * uTint;
  // the carrier board is lit only around the chip
  float r = length(vW.xz - vec2(0.0, 1.2));
  col *= mix(1.0, exp(-r * r / 150.0), uBoard);
  gl_FragColor = vec4(col * fogAt(dist, uFocus), 1.0);
}
`
// A particle's path: a thin camera-facing ribbon between A and B. The particle
// passes the point u at aP.x + u * aP.y; behind it the trail fades.
const STREAK_VERT = /* glsl */`
attribute vec3 aA;
attribute vec3 aB;
attribute vec3 aP;
uniform vec2 uRes;
uniform float uHalf;
varying float vU;
varying float vS;
varying vec3 vP;
void main() {
  vec4 va = viewMatrix * vec4(aA, 1.0);
  vec4 vb = viewMatrix * vec4(aB, 1.0);
  float near = -0.25;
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
  vec4 c = projectionMatrix * mix(va, vb, u);
  c.xy += nrm * position.y * uHalf * 2.0 / uRes * c.w;
  vU = u; vS = position.y; vP = aP;
  gl_Position = c;
}
`
const STREAK_FRAG = /* glsl */`
precision highp float;
uniform float uT;
uniform vec2 uRes;
varying float vU;
varying float vS;
varying vec3 vP;
void main() {
  float age = uT - (vP.x + vU * vP.y);
  if (age < 0.0) discard;
  // no streak under the deck's two numbers (top left, bottom right)
  vec2 sc = gl_FragCoord.xy / uRes;
  float clear = smoothstep(0.0, 0.05, max(sc.x - 0.25, 0.70 - sc.y)) * smoothstep(0.0, 0.05, max(0.80 - sc.x, sc.y - 0.34));
  float prof = exp(-vS * vS * 4.5) * clear;
  float a = vP.z * prof * (exp(-age / 0.6) * 0.6 + exp(-age / 0.05) * 0.6) * smoothstep(0.0, 0.3, vU);
  gl_FragColor = vec4(vec3(0.70, 0.86, 1.0) * a, 1.0);
}
`

// ---- the scene --------------------------------------------------------------
const STREAKS = 32
const SPEED = 60      // mm/s the streak's head travels (slowed some 5 000 000 000 times)

function createScene(canvasEl, container, veilEl, onLost) {
  const renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: false, powerPreference: 'high-performance' })
  if (!renderer.capabilities.isWebGL2) { renderer.dispose(); throw new Error('no WebGL2') }
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
  renderer.setPixelRatio(dpr)
  renderer.setClearColor(0x000000, 1)

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(FOV, 16 / 9, 0.2, 200)
  const disposables = []
  const keep = (x) => { disposables.push(x); return x }

  // the frame: the charge each pixel holds, sent to the GPU as sqrt in 8 bits
  const charge = new Float32Array(N * N)
  const bytes = new Uint8Array(N * N)
  const tex = keep(new THREE.DataTexture(bytes, N, N, THREE.RedFormat, THREE.UnsignedByteType))
  tex.magFilter = THREE.LinearFilter
  tex.minFilter = THREE.LinearMipmapLinearFilter
  tex.generateMipmaps = true
  tex.anisotropy = Math.min(4, renderer.capabilities.getMaxAnisotropy())
  tex.needsUpdate = true

  const shared = { uCam: { value: new THREE.Vector3() }, uFocus: { value: D0 } }
  const metal = (F0, tint, board = 0) => keep(new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: METAL_FRAG,
    uniforms: { ...shared, uF0: { value: F0 }, uTint: { value: new THREE.Vector3(...tint) }, uBoard: { value: board } },
  }))

  // sensor
  const sensorMat = keep(new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: SENSOR_FRAG,
    uniforms: { ...shared, uCharge: { value: tex } },
  }))
  const sensor = new THREE.Mesh(keep(new THREE.BoxGeometry(SENSOR, SENSOR_T, SENSOR)), sensorMat)
  sensor.position.y = -SENSOR_T / 2
  scene.add(sensor)

  // readout chip under it, its periphery on +z
  const chip = new THREE.Mesh(keep(new THREE.BoxGeometry(14.3, CHIP_T, CHIP_Z1 - CHIP_Z0)), metal(0.2, [0.8, 0.9, 1.05]))
  chip.position.set(0, CHIP_TOP - CHIP_T / 2, (CHIP_Z0 + CHIP_Z1) / 2)
  scene.add(chip)

  // carrier board
  const board = new THREE.Mesh(keep(new THREE.PlaneGeometry(90, 90)), metal(0.08, [0.75, 0.95, 0.95], 1))
  board.rotation.x = -Math.PI / 2
  board.position.y = BOARD_Y
  scene.add(board)

  // bond pads on the chip and on the board, and the wires between them
  const WIRES = 110
  const padGeo = keep(new THREE.PlaneGeometry(0.075, 0.16))
  padGeo.rotateX(-Math.PI / 2)
  const pads = new THREE.InstancedMesh(padGeo, metal(0.55, [1, 1, 1]), WIRES * 2)
  const mtx = new THREE.Matrix4()
  const wire = new Float32Array(WIRES * 8 * 2 * 3)
  const zc = CHIP_Z1 - 0.3, zb = CHIP_Z1 + 0.85
  for (let i = 0, k = 0; i < WIRES; i++) {
    const x0 = -6.6 + (13.2 * i) / (WIRES - 1), x1 = x0 * 1.06
    pads.setMatrixAt(i * 2, mtx.makeTranslation(x0, CHIP_TOP + 0.008, zc))
    pads.setMatrixAt(i * 2 + 1, mtx.makeTranslation(x1, BOARD_Y + 0.008, zb))
    for (let j = 0; j < 8; j++) {
      for (const s of [j / 8, (j + 1) / 8]) {
        wire[k++] = lerp(x0, x1, s)
        wire[k++] = lerp(CHIP_TOP, BOARD_Y, s * s) + 0.01 + 0.2 * 4 * s * (1 - s)
        wire[k++] = lerp(zc, zb, s)
      }
    }
  }
  scene.add(pads)
  const wireGeo = keep(new THREE.BufferGeometry())
  wireGeo.setAttribute('position', new THREE.BufferAttribute(wire, 3))
  scene.add(new THREE.LineSegments(wireGeo, keep(new THREE.LineBasicMaterial({ color: new THREE.Color(0.15, 0.17, 0.2) }))))

  // particle streaks
  const sGeo = keep(new THREE.InstancedBufferGeometry())
  sGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0]), 3))
  sGeo.setIndex([0, 1, 2, 0, 2, 3])
  const aA = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  const aB = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  const aP = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  sGeo.setAttribute('aA', aA); sGeo.setAttribute('aB', aB); sGeo.setAttribute('aP', aP)
  sGeo.instanceCount = STREAKS
  const streakMat = keep(new THREE.ShaderMaterial({
    vertexShader: STREAK_VERT, fragmentShader: STREAK_FRAG,
    uniforms: { uT: { value: 0 }, uRes: { value: new THREE.Vector2(1, 1) }, uHalf: { value: 2 } },
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  }))
  const streaks = new THREE.Mesh(sGeo, streakMat)
  streaks.frustumCulled = false
  scene.add(streaks)

  // ---- the story's state ----
  let t = 0, streakI = 0, scriptI = 0, nextAt = 0
  let pending = []      // { t, idx: [], dq: [] } charge still to arrive
  const cam = {}
  const SCRIPT = [
    { t: 0.7, kind: 'gamma', a: 0.10, b: -0.06 },
    { t: 2.3, kind: 'electron', a: 0.30, b: 0.20 },
    { t: 4.3, kind: 'muon', a: 0.30, b: 0.0 },
    { t: 6.4, kind: 'alpha', a: 0.0, b: -0.2 },
  ]

  function reset() {
    t = 0; streakI = 0; scriptI = 0; nextAt = 3
    pending = []
    charge.fill(0); bytes.fill(0); tex.needsUpdate = true
    for (let i = 0; i < STREAKS; i++) aP.setXYZ(i, -1e4, 0, 0)
    aP.needsUpdate = true
  }

  const put = (g, x, y, dq) => {
    const ix = Math.floor(x), iy = Math.floor(y)
    if (ix < 0 || iy < 0 || ix >= N || iy >= N) return
    g.idx.push(iy * N + ix); g.dq.push(dq)
  }
  function streak(ax, ay, az, bx, by, bz, t0, amp) {
    const i = streakI++ % STREAKS
    const len = Math.hypot(bx - ax, by - ay, bz - az)
    aA.setXYZ(i, ax, ay, az); aB.setXYZ(i, bx, by, bz); aP.setXYZ(i, t0, len / SPEED, amp)
    aA.needsUpdate = aB.needsUpdate = aP.needsUpdate = true
    return len / SPEED
  }
  const world = (px) => px * PITCH - HALF

  // an electron scattering to a stop: more charge and more turns towards the end
  function electronPath(g, x, y, th, n, q0, q1) {
    let k = gauss() * 0.06
    for (let i = 0; i < n; i++) {
      const s = i / n
      k = k * 0.92 + gauss() * 0.05
      th += k + gauss() * 0.09 * (1 + 2.5 * s)
      if (Math.random() < 0.035) th += (Math.random() < 0.5 ? -1 : 1) * (0.5 + Math.random() * 0.8)
      x += Math.cos(th) * 0.5; y += Math.sin(th) * 0.5
      put(g, x, y, lerp(q0, q1, s * s) * (0.75 + 0.5 * Math.random()))
    }
    put(g, x, y, q1 * 1.2)
  }
  // from above, stopping in the sensor at pixel (x, y)
  function fromAbove(x, y, t0, amp, depth) {
    const zen = Math.random() * 0.9, phi = Math.random() * 2 * Math.PI, L = 11
    const wx = world(x), wz = world(y)
    return t0 + streak(
      wx + Math.sin(zen) * Math.cos(phi) * L, Math.cos(zen) * L, wz + Math.sin(zen) * Math.sin(phi) * L,
      wx, -depth, wz, t0, amp)
  }

  function fire(kind, x, y, t0) {
    // the hit heard: a click per particle, pitch and weight by kind, panned by where it lands
    const TK = { gamma: [3400, 0.025, 0.02], electron: [2300, 0.04, 0.03], muon: [1700, 0.06, 0.05], alpha: [700, 0.11, 0.09] }[kind]
    if (TK) setTimeout(() => tick({ freq: TK[0], gain: TK[1], decay: TK[2], pan: (x / 128 - 1) * 0.7 }), Math.max(0, (t0 - t) * 1000))
    if (kind === 'gamma') {
      const g = { t: fromAbove(x, y, t0, 0.22, 0.12), idx: [], dq: [] }
      put(g, x, y, 0.3 + Math.random() * 0.45)
      if (Math.random() < 0.55) {
        const d = Math.random() < 0.5 ? [Math.random() < 0.5 ? -1 : 1, 0] : [0, Math.random() < 0.5 ? -1 : 1]
        put(g, x + d[0], y + d[1], 0.15 + Math.random() * 0.3)
        if (Math.random() < 0.4) put(g, x + d[1], y + d[0], 0.1 + Math.random() * 0.2)
      }
      pending.push(g)
    } else if (kind === 'electron') {
      const g = { t: fromAbove(x, y, t0, 0.42, 0.05), idx: [], dq: [] }
      electronPath(g, x, y, Math.random() * 2 * Math.PI, 30 + Math.floor(Math.random() * 80), 0.15, 0.42)
      pending.push(g)
    } else if (kind === 'alpha') {
      const g = { t: fromAbove(x, y, t0, 0.7, 0.02), idx: [], dq: [] }
      const sg = 1.25 + Math.random() * 0.6, r = Math.ceil(sg * 2.8)
      for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) {
        const dx = Math.floor(x) + i + 0.5 - x, dy = Math.floor(y) + j + 0.5 - y
        const q = 2.4 * Math.exp(-(dx * dx + dy * dy) / (2 * sg * sg))
        if (q > 0.04) put(g, x + i, y + j, q)
      }
      pending.push(g)
    } else {
      // muon: nearly parallel to the surface, in at the top face, out at the bottom
      const th = Math.random() * 2 * Math.PI, c = Math.cos(th), s = Math.sin(th)
      const Lpx = 90 + Math.random() * 170, back = Lpx * (0.3 + Math.random() * 0.4)
      const x0 = x - c * back, y0 = y - s * back
      const Lmm = Lpx * PITCH, lead = 14, slope = SENSOR_T / Lmm
      const tIn = t0 + lead / SPEED
      streak(world(x0) - c * lead, slope * lead, world(y0) - s * lead,
        world(x0) + c * (Lmm + 0.6), -SENSOR_T - slope * 0.6, world(y0) + s * (Lmm + 0.6), t0, 0.6)
      const steps = Math.floor(Lpx * 2), per = 24
      for (let i = 0; i < steps; i += per) {
        const g = { t: tIn + (i * 0.5 * PITCH) / SPEED, idx: [], dq: [] }
        for (let j = i; j < Math.min(i + per, steps); j++) {
          const mx = x0 + c * j * 0.5, my = y0 + s * j * 0.5
          put(g, mx, my, 0.2 * (0.7 + 0.6 * Math.random()))
          if (Math.random() < 0.012) electronPath(g, mx, my, th + (Math.random() < 0.5 ? -1 : 1) * (0.6 + Math.random()), 6 + Math.floor(Math.random() * 12), 0.14, 0.3)
        }
        pending.push(g)
      }
    }
  }

  // where on the matrix: in the camera's view while it is close, anywhere later
  const RIGHT_TAN = Math.tan((FOV / 2) * Math.PI / 180) * 16 / 9
  function place(a, b) {
    const fx = -Math.sin(cam.az), fz = -Math.cos(cam.az)
    const wx = cam.tx + fx * a * cam.d - fz * b * cam.d
    const wz = cam.tz + fz * a * cam.d + fx * b * cam.d
    return [(wx + HALF) / PITCH, (wz + HALF) / PITCH]
  }
  function randomPlace() {
    if (Math.random() >= Math.max(0.2, sstep(4, 13, cam.d))) {
      const a = lerp(-0.2, 1.3, Math.random())
      const p = place(a, (Math.random() * 2 - 1) * RIGHT_TAN * 0.8 * (1 + a * 0.7))
      if (p[0] > 3 && p[1] > 3 && p[0] < N - 3 && p[1] < N - 3) return p
    }
    return [3 + Math.random() * (N - 6), 3 + Math.random() * (N - 6)]
  }
  const rate = (time) => 0.7 + 2.0 * sstep(4, 18, time)

  function spawn() {
    while (scriptI < SCRIPT.length && SCRIPT[scriptI].t <= t) {
      const e = SCRIPT[scriptI++]
      const p = place(e.a, e.b)
      fire(e.kind, p[0], p[1], t)
    }
    while (nextAt <= t) {
      const r = Math.random()
      const kind = r < 0.50 ? 'gamma' : r < 0.88 ? 'electron' : r < 0.94 ? 'muon' : 'alpha'
      const p = randomPlace()
      fire(kind, p[0], p[1], t)
      nextAt += -Math.log(1 - Math.random()) / rate(nextAt)
    }
  }

  function integrate(dt) {
    const k = Math.exp(-dt / TAU)
    for (let i = 0; i < charge.length; i++) {
      const v = charge[i]
      if (v === 0) continue
      if (v < 0.003) { charge[i] = 0; bytes[i] = 0; continue }
      charge[i] = v * k
    }
    if (pending.length) {
      let left = 0
      for (const g of pending) {
        if (g.t > t) { pending[left++] = g; continue }
        for (let j = 0; j < g.idx.length; j++) charge[g.idx[j]] = Math.min(charge[g.idx[j]] + g.dq[j], 1.6)
      }
      pending.length = left
    }
    for (let i = 0; i < charge.length; i++) {
      const v = charge[i]
      if (v !== 0) bytes[i] = v >= 1 ? 255 : Math.sqrt(v) * 255
    }
    tex.needsUpdate = true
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
    // a narrower screen keeps the whole chip in view
    camera.fov = camera.aspect >= 16 / 9 ? FOV : 2 * Math.atan(Math.tan((FOV / 2) * Math.PI / 180) * (16 / 9) / camera.aspect) * 180 / Math.PI
    camera.updateProjectionMatrix()
    streakMat.uniforms.uRes.value.set(w * dpr, h * dpr)
    streakMat.uniforms.uHalf.value = Math.max(1.6, (2.3 * h * dpr) / 1080)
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
    streakMat.uniforms.uT.value = t
    // the two corners under the deck's numbers stay dark while the chip fills the screen
    if (veilEl) veilEl.style.opacity = (1 - sstep(16, 24, t)).toFixed(3)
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
  function restart() { reset(); resize(); camState(0, cam); frame() }

  const lost = (e) => { e.preventDefault(); onLost() }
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
  return { setRunning, restart, dispose }
}

// ---- lifecycle ----------------------------------------------------------------
let sc = null
let mounted = false

function fallBack() {
  failed.value = true
  sc?.dispose()
  sc = null
}
function boot() {
  if (sc || failed.value || !isLive.value) return
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { failed.value = true; return }
  try {
    sc = createScene(canvas.value, root.value, veil.value, fallBack)
  } catch {
    sc = null
    failed.value = true
  }
}
function activate() {
  boot()
  if (!sc) return
  sc.restart()
  sc.setRunning(!document.hidden)
}
watch(isActive, (active) => {
  if (!mounted) return
  if (active) activate()
  else sc?.setRunning(false)
})
const onVisibility = () => sc?.setRunning(!document.hidden && isActive.value)

onMounted(() => {
  mounted = true
  document.addEventListener('visibilitychange', onVisibility)
  if (isActive.value) activate()
})
onUnmounted(() => {
  mounted = false
  document.removeEventListener('visibilitychange', onVisibility)
  sc?.dispose()
  sc = null
})
</script>

<template>
  <div ref="root" class="scene-root" data-scene="timepix">
    <canvas v-show="!showFallback" ref="canvas" class="scene-canvas" aria-hidden="true"></canvas>
    <div v-show="!showFallback" ref="veil" class="scene-veil" aria-hidden="true"></div>
    <img v-if="fallback && showFallback" class="scene-fallback" :src="asset(fallback)" alt="" />
  </div>
</template>

<style scoped>
.scene-root { position: absolute; inset: 0; background: #000; overflow: hidden; }
.scene-canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.scene-veil {
  position: absolute; inset: 0; pointer-events: none;
  background:
    radial-gradient(ellipse 50% 58% at 0% 0%, rgba(0,0,0,.95) 0%, rgba(0,0,0,.95) 50%, rgba(0,0,0,0) 100%),
    radial-gradient(ellipse 44% 54% at 100% 100%, rgba(0,0,0,.95) 0%, rgba(0,0,0,.95) 50%, rgba(0,0,0,0) 100%);
}
.scene-fallback { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: .55; }
</style>
