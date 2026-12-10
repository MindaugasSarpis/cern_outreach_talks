// The PET scene behind components/PetScene.vue: a ring of scintillator crystals,
// annihilations inside it, and the image that the lines of response build.
//
// What is drawn, and what each thing is:
//   crystals   6720 small blocks in flat detector modules (48 around, 4 block
//              rings), on a bore of 82 cm; behind each block its photosensor
//              board, around them the gantry ring that carries them
//   warm dot   a positron, in the slow first events only
//   pulses     the two 511 keV photons of one annihilation, back to back
//   flashes    the two crystals they stop in (scintillation light)
//   lines      the line of response between the two crystals; every line stays,
//              summed in a half-float target and tone-mapped, so the picture in
//              the middle is the plain backprojection of the lines and nothing
//              else. The tracer itself is never drawn.
//
// Units are metres; the scanner's axis is z. The story runs on its own clock
// (restart() puts it back to 0): single slow events, then faster, 6000 lines
// by about 35 s, then a steady 16 events a second, each new line replacing
// the oldest one.
import * as THREE from 'three'

const TAU = Math.PI * 2

// ---- the scanner ----------------------------------------------------------------------------
const R_IN = 0.41                       // bore radius: the crystals' front faces
const DEPTH = 0.024, PITCH = 0.007, CRY = 0.0058
const N_MOD = 48, NC = 7                // modules around, crystals across one
const N_BLK = 4, NR = 5, BLK_GAP = 0.004
const BLK_LEN = NR * PITCH, N_ROWS = N_BLK * NR
const HALF_Z = (N_BLK * BLK_LEN + (N_BLK - 1) * BLK_GAP) / 2
const N_CRY = N_MOD * NC * N_ROWS
const D_ANG = TAU / N_MOD
const R_BOARD = R_IN + DEPTH + 0.0015 + 0.007, BOARD_T = 0.014
const R_SHELL_IN = 0.454, R_SHELL_OUT = 0.476, SHELL_HALF = HALF_Z + 0.012

// ---- the tracer (never drawn) ---------------------------------------------------------------
const HOT = { x: -0.055, y: 0.032, s: 0.006 }          // a small tumour: sigma 6 mm
const BODY = { x: 0, y: -0.008, a: 0.17, b: 0.115 }    // the faint background: a body's cross-section
const HOT_FRAC = 0.42
// the first events: where from, and the in-plane angle of the photon pair
const SCRIPT = [
  { hot: true, phi: 0.55 }, { hot: true, phi: 2.45 }, { hot: false, phi: 1.35 },
  { hot: true, phi: 1.62 }, { hot: true, phi: 3.02 }, { hot: false, phi: 0.2 },
]

// ---- the story ------------------------------------------------------------------------------
const T_FIRST = 1.8, T_MOVE = 26
const RATE_SLOW = 0.3, RATE_FAST = 600, RATE_STEADY = 16
const N_MAX = 6000
// shift: the picture stands left of the middle (the deck's number is bottom right); fill: the ring's radius in frame heights
const CAM = { fov: 40, az0: 50 * Math.PI / 180, el0: 14 * Math.PI / 180, d0: 2.15, shift: 0.065, fill: 0.40 }
const MAX_DT = 0.1

const N_PULSE = 512, N_POINT = 1024, N_FRESH = 64, N_DELTA = 256

// ---- shaders --------------------------------------------------------------------------------
// A dark room with four soft lamps: what the glass and the metal reflect.
const ENV = /* glsl */`
  const vec3 K1 = vec3(0.3020, 0.8054, 0.5034);
  const vec3 K2 = vec3(-0.4003, 0.2502, 0.8806);
  const vec3 K3 = vec3(-0.8433, 0.1054, -0.5270);
  const vec3 K4 = vec3(0.2507, 0.3510, -0.9022);
  vec3 env(vec3 r, float k) {
    float a = max(dot(r, K1), 0.), b = max(dot(r, K2), 0.), c = max(dot(r, K3), 0.), d = max(dot(r, K4), 0.);
    vec3 e = vec3(.86, .93, 1.) * smoothstep(1. - .30 / k, 1. - .02 / k, a) * 1.5
           + vec3(.80, .90, 1.) * smoothstep(1. - .24 / k, 1. - .02 / k, b) * 1.0
           + vec3(.55, .75, 1.) * smoothstep(1. - .30 / k, 1. - .03 / k, c) * .9
           + vec3(.70, .85, 1.) * smoothstep(1. - .24 / k, 1. - .02 / k, d) * .9;
    return e + vec3(.022, .031, .044) * (.65 + .35 * r.y);
  }
`

const CRYSTAL_VS = /* glsl */`
  attribute float aHit, aSeed;
  uniform float uTime, uTau;
  varying vec3 vN, vW, vL;
  varying float vFlash, vSeed;
  void main() {
    vec4 w = instanceMatrix * vec4(position, 1.);
    vN = mat3(instanceMatrix) * normal;
    vW = w.xyz; vL = position; vSeed = aSeed;
    float age = uTime - aHit;
    vFlash = age >= 0. ? exp(-age / uTau) : 0.;
    gl_Position = projectionMatrix * viewMatrix * w;
  }
`
const CRYSTAL_FS = /* glsl */`
  uniform vec3 uCam, uHalf;
  uniform float uFlash;
  varying vec3 vN, vW, vL;
  varying float vFlash, vSeed;
  ${ENV}
  void main() {
    vec3 j = fract(sin(vSeed * vec3(12.9898, 78.233, 37.719)) * 43758.5453) - .5;
    vec3 n = normalize(normalize(vN) + j * .03);
    vec3 v = normalize(uCam - vW);
    float ndv = clamp(dot(n, v), 0., 1.);
    float F = .085 + .915 * pow(1. - ndv, 5.);            // glass of index 1.8
    vec3 col = vec3(.010, .015, .022) + F * env(reflect(-v, n), 1.);
    // light that entered, met the far face and came back out
    vec3 t = refract(-v, n, 1. / 1.8);
    col += (1. - F) * .22 * vec3(.75, .88, 1.) * env(reflect(t, -normalize(n + j * .25)), .6);
    // the cut edges catch a little more
    vec3 e = abs(vL) / uHalf;
    float edge = smoothstep(.80, 1., min(max(e.x, e.y), min(max(e.y, e.z), max(e.x, e.z))));
    col *= 1. + edge * 1.2;
    col *= .92 + .16 * fract(vSeed * 7.31);
    // scintillation: the whole crystal lights
    col += vec3(.66, .90, 1.) * vFlash * uFlash * (.75 + .5 * edge);
    gl_FragColor = vec4(col, 1.);
  }
`
const METAL_VS = /* glsl */`
  varying vec3 vN, vW;
  void main() {
    #ifdef USE_INSTANCING
      vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.);
      vN = mat3(modelMatrix) * mat3(instanceMatrix) * normal;
    #else
      vec4 w = modelMatrix * vec4(position, 1.);
      vN = mat3(modelMatrix) * normal;
    #endif
    vW = w.xyz;
    gl_Position = projectionMatrix * viewMatrix * w;
  }
`
const METAL_FS = /* glsl */`
  uniform vec3 uCam;
  uniform float uShine;
  varying vec3 vN, vW;
  ${ENV}
  void main() {
    vec3 n = normalize(vN);
    if (!gl_FrontFacing) n = -n;
    vec3 v = normalize(uCam - vW);
    float F = .30 + .70 * pow(1. - clamp(dot(n, v), 0., 1.), 5.);
    vec3 col = vec3(.009, .010, .012) + F * env(reflect(-v, n), .30) * uShine;
    gl_FragColor = vec4(col, 1.);
  }
`

// A segment as a quad a few pixels wide, with round ends: c0 and c1 are its
// ends in clip space. vP is the pixel's place along and across it, vL its length.
const SEGMENT = /* glsl */`
  uniform vec2 uRes;
  varying vec2 vP;
  varying float vL;
  vec4 segment(vec4 c0, vec4 c1, float pad) {
    vec2 s0 = c0.xy / c0.w * uRes * .5, s1 = c1.xy / c1.w * uRes * .5;
    vec2 d = s1 - s0;
    float L = length(d);
    d = L > 1e-4 ? d / L : vec2(1., 0.);
    vec2 n = vec2(-d.y, d.x);
    float end = position.x * 2. - 1.;
    vec4 c = mix(c0, c1, position.x);
    c.xy += (d * end * pad + n * position.y * pad) / (uRes * .5) * c.w;
    vP = vec2(position.x * L + end * pad, position.y * pad);
    vL = L;
    return c;
  }
`
const SEG_DIST = /* glsl */`
  float segDist2() { float dx = max(max(-vP.x, vP.x - vL), 0.); return dx * dx + vP.y * vP.y; }
`

// a line of response, summed: its weight is +1, or -1 to take an old one out
const LINE_VS = /* glsl */`
  attribute vec3 aP0, aP1;
  attribute float aW;
  uniform float uWidth;
  varying float vW;
  ${SEGMENT}
  void main() {
    mat4 pv = projectionMatrix * viewMatrix;
    vW = aW;
    gl_Position = segment(pv * vec4(aP0, 1.), pv * vec4(aP1, 1.), uWidth * 2. + .5);
  }
`
const LINE_FS = /* glsl */`
  uniform float uWidth;
  varying vec2 vP;
  varying float vL, vW;
  ${SEG_DIST}
  void main() { gl_FragColor = vec4(vW * exp(-segDist2() / (uWidth * uWidth))); }
`
// the line just drawn, bright for a moment
const FRESH_VS = /* glsl */`
  attribute vec3 aP0, aP1, aT;
  uniform float uTime, uWidth;
  varying float vA;
  ${SEGMENT}
  void main() {
    float age = uTime - aT.x;
    vA = age >= 0. ? aT.y * exp(-age / aT.z) : 0.;
    if (vA < .004) { gl_Position = vec4(2., 2., 2., 1.); vP = vec2(0.); vL = 0.; return; }
    mat4 pv = projectionMatrix * viewMatrix;
    gl_Position = segment(pv * vec4(aP0, 1.), pv * vec4(aP1, 1.), uWidth * 2. + .5);
  }
`
const FRESH_FS = /* glsl */`
  uniform float uWidth;
  varying vec2 vP;
  varying float vL, vA;
  ${SEG_DIST}
  void main() { gl_FragColor = vec4(vec3(.62, .86, 1.) * vA * exp(-segDist2() / (uWidth * uWidth)), 1.); }
`
// a photon: a short pulse from aO along aD. aT: born, speed, the distance to its crystal, length
const PULSE_VS = /* glsl */`
  attribute vec3 aO, aD;
  attribute vec4 aT;
  attribute float aB;
  uniform float uTime, uWidth, uHead;
  varying float vB;
  ${SEGMENT}
  void main() {
    float s = (uTime - aT.x) * aT.y;
    float head = min(s, aT.z), tail = clamp(s - aT.w, 0., aT.z);
    vB = aB;
    if (s < 0. || tail >= aT.z) { gl_Position = vec4(2., 2., 2., 1.); vP = vec2(0.); vL = 0.; return; }
    mat4 pv = projectionMatrix * viewMatrix;
    gl_Position = segment(pv * vec4(aO + aD * tail, 1.), pv * vec4(aO + aD * head, 1.), max(uWidth * 2., uHead * 2.2) + 1.);
  }
`
const PULSE_FS = /* glsl */`
  uniform float uWidth, uHead;
  varying vec2 vP;
  varying float vL, vB;
  ${SEG_DIST}
  void main() {
    float u = clamp(vP.x / max(vL, 1e-3), 0., 1.);
    float w = uWidth * (.6 + .4 * vB), hr = uHead * (.3 + .7 * vB * vB);   // the slow first photons are drawn larger
    float core = exp(-segDist2() / (w * w)) * (.08 + .92 * u * u);
    vec2 h = vec2(vP.x - vL, vP.y);
    float head = exp(-dot(h, h) / (hr * hr));
    gl_FragColor = vec4((vec3(.42, .70, 1.) * core + vec3(.88, .96, 1.) * head) * vB, 1.);
  }
`
// soft dots. aA: born, lasts, size in metres, kind (0 positron, 1 annihilation, 2 light of a hit crystal)
const POINT_VS = /* glsl */`
  attribute vec4 aA;
  attribute float aB;
  uniform float uTime, uPx;
  varying float vAge, vKind, vB;
  void main() {
    float age = (uTime - aA.x) / aA.y;
    vAge = age; vKind = aA.w; vB = aB;
    vec4 mv = viewMatrix * vec4(position, 1.);
    gl_Position = projectionMatrix * mv;
    gl_PointSize = max(aA.z * uPx / max(-mv.z, .01), 3.);
    if (age < 0. || age > 1.) { gl_Position = vec4(2., 2., 2., 1.); gl_PointSize = 0.; }
  }
`
const POINT_FS = /* glsl */`
  varying float vAge, vKind, vB;
  void main() {
    vec2 p = gl_PointCoord * 2. - 1.;
    float r2 = dot(p, p);
    if (r2 > 1.) discard;
    float g = exp(-r2 * 4.6) - .010;
    float a; vec3 c;
    if (vKind < .5) { a = smoothstep(0., .12, vAge) * (1. - smoothstep(.94, 1., vAge)); c = vec3(1., .72, .56); g = exp(-r2 * 7.); }
    else if (vKind < 1.5) { a = (1. - vAge) * (1. - vAge); c = vec3(.90, .97, 1.); g += .7 * exp(-r2 * 40.); }
    else { a = exp(-vAge * 4.5); c = vec3(.58, .86, 1.); }
    gl_FragColor = vec4(c * max(g, 0.) * a * vB, 1.);
  }
`
// the summed lines, shown: few lines read one by one, many as a picture
const COMP_VS = /* glsl */`
  varying vec2 vUv;
  void main() { vUv = position.xy * .5 + .5; gl_Position = vec4(position.xy, 0., 1.); }
`
const COMP_FS = /* glsl */`
  uniform sampler2D tAcc;
  uniform float uGain, uCurve;
  varying vec2 vUv;
  void main() {
    float a = max(texture2D(tAcc, vUv).r, 0.);
    float i = 1. - exp(-a * uGain);
    vec3 c = mix(vec3(.26, .58, .95), vec3(.93, .98, 1.), smoothstep(.30, .95, i));
    gl_FragColor = vec4(c * pow(i, uCurve), 1.);
  }
`

// ---- helpers --------------------------------------------------------------------------------
function mulberry32(seed) {
  let a = seed >>> 0
  return () => {
    a = (a + 0x6D2B79F5) | 0
    let t = Math.imul(a ^ (a >>> 15), 1 | a)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}
const lerp = (a, b, k) => a + (b - a) * k
const clamp01 = (x) => Math.min(1, Math.max(0, x))
const smooth = (a, b, x) => { const k = clamp01((x - a) / (b - a)); return k * k * (3 - 2 * k) }
const geom = (a, b, q) => a * Math.pow(b / a, q)      // a at q 0, b at q 1, evenly in ratio

function quadGeometry() {
  const g = new THREE.InstancedBufferGeometry()
  g.setAttribute('position', new THREE.Float32BufferAttribute([0, -1, 0, 1, -1, 0, 0, 1, 0, 1, 1, 0], 3))
  g.setIndex([0, 1, 2, 2, 1, 3])
  return g
}
function instanced(g, name, n, size) {
  const a = new THREE.InstancedBufferAttribute(new Float32Array(n * size), size)
  a.setUsage(THREE.DynamicDrawUsage)
  g.setAttribute(name, a)
  return a
}
const additive = { blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthWrite: false, transparent: true }

export function createPetScene(canvas, container, { onLost, onHit } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' })
  if (!renderer.extensions.has('EXT_color_buffer_float') && !renderer.extensions.has('EXT_color_buffer_half_float')) {
    renderer.dispose()
    throw new Error('no float render targets')
  }
  renderer.autoClear = false
  renderer.setClearColor(0x000000, 1)
  const baseDpr = Math.min(window.devicePixelRatio || 1, 1.5)
  let dprScale = 1
  renderer.setPixelRatio(baseDpr)

  const disposables = []
  const keep = (x) => { disposables.push(x); return x }
  const uTime = { value: 0 }, uCam = { value: new THREE.Vector3() }, uRes = { value: new THREE.Vector2(1, 1) }
  const uLineW = { value: 0.7 }

  const camera = new THREE.PerspectiveCamera(CAM.fov, 16 / 9, 0.05, 20)

  // ---- the ring ----
  const ringScene = new THREE.Scene()
  const crystalMat = keep(new THREE.ShaderMaterial({
    vertexShader: CRYSTAL_VS, fragmentShader: CRYSTAL_FS,
    uniforms: { uTime, uCam, uTau: { value: 0.4 }, uFlash: { value: 1.5 }, uHalf: { value: new THREE.Vector3(DEPTH / 2, CRY / 2, CRY / 2) } },
  }))
  const crystalGeo = keep(new THREE.BoxGeometry(DEPTH, CRY, CRY))
  const crystals = new THREE.InstancedMesh(crystalGeo, crystalMat, N_CRY)
  crystals.frustumCulled = false
  const fronts = new Float32Array(N_CRY * 3)       // just inside the bore, in front of each crystal
  const lineEnds = new Float32Array(N_CRY * 3)     // the middle of each crystal's front face
  const rowZ = new Float32Array(N_ROWS)
  for (let b = 0; b < N_BLK; b++) for (let j = 0; j < NR; j++) rowZ[b * NR + j] = -HALF_Z + b * (BLK_LEN + BLK_GAP) + (j + 0.5) * PITCH
  const aHit = new THREE.InstancedBufferAttribute(new Float32Array(N_CRY).fill(-1e4), 1)
  aHit.setUsage(THREE.DynamicDrawUsage)
  const aSeed = new THREE.InstancedBufferAttribute(new Float32Array(N_CRY), 1)
  crystalGeo.setAttribute('aHit', aHit)
  crystalGeo.setAttribute('aSeed', aSeed)
  {
    const m4 = new THREE.Matrix4(), rnd = mulberry32(7)
    for (let m = 0; m < N_MOD; m++) {
      const ca = Math.cos(m * D_ANG), sa = Math.sin(m * D_ANG)
      for (let i = 0; i < NC; i++) {
        const u = (i - (NC - 1) / 2) * PITCH, rad = R_IN + DEPTH / 2
        for (let r = 0; r < N_ROWS; r++) {
          const id = (m * NC + i) * N_ROWS + r
          const x = ca * rad - sa * u, y = sa * rad + ca * u, z = rowZ[r]
          m4.set(ca, -sa, 0, x, sa, ca, 0, y, 0, 0, 1, z, 0, 0, 0, 1)
          crystals.setMatrixAt(id, m4)
          aSeed.array[id] = rnd() * 100
          lineEnds[id * 3] = x - ca * (DEPTH / 2 + 0.001); lineEnds[id * 3 + 1] = y - sa * (DEPTH / 2 + 0.001); lineEnds[id * 3 + 2] = z
          fronts[id * 3] = x - ca * (DEPTH / 2 + 0.004); fronts[id * 3 + 1] = y - sa * (DEPTH / 2 + 0.004); fronts[id * 3 + 2] = z
        }
      }
    }
  }
  ringScene.add(crystals)

  // the photosensor board behind each block, and the gantry ring that carries the modules
  const metalMat = (shine) => keep(new THREE.ShaderMaterial({
    vertexShader: METAL_VS, fragmentShader: METAL_FS, uniforms: { uCam, uShine: { value: shine } }, side: THREE.DoubleSide,
  }))
  {
    const boardGeo = keep(new THREE.BoxGeometry(BOARD_T, NC * PITCH + 0.002, BLK_LEN))
    const boards = new THREE.InstancedMesh(boardGeo, metalMat(0.30), N_MOD * N_BLK)
    boards.frustumCulled = false
    const m4 = new THREE.Matrix4()
    for (let m = 0; m < N_MOD; m++) {
      const ca = Math.cos(m * D_ANG), sa = Math.sin(m * D_ANG)
      for (let b = 0; b < N_BLK; b++) {
        const z = -HALF_Z + b * (BLK_LEN + BLK_GAP) + BLK_LEN / 2
        m4.set(ca, -sa, 0, ca * R_BOARD, sa, ca, 0, sa * R_BOARD, 0, 0, 1, z, 0, 0, 0, 1)
        boards.setMatrixAt(m * N_BLK + b, m4)
      }
    }
    ringScene.add(boards)
    const shellMat = metalMat(0.42)
    const tube = (r) => {
      const g = keep(new THREE.CylinderGeometry(r, r, SHELL_HALF * 2, 144, 1, true))
      g.rotateX(Math.PI / 2)
      return new THREE.Mesh(g, shellMat)
    }
    ringScene.add(tube(R_SHELL_OUT), tube(R_SHELL_IN))
    for (const s of [-1, 1]) {
      const g = keep(new THREE.RingGeometry(R_SHELL_IN, R_SHELL_OUT, 144, 1))
      if (s < 0) g.rotateY(Math.PI)
      g.translate(0, 0, s * SHELL_HALF)
      ringScene.add(new THREE.Mesh(g, shellMat))
    }
  }
  const depthOnly = keep(new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide }))

  // ---- the lines of response ----
  const acc = keep(new THREE.WebGLRenderTarget(4, 4, {
    type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: true,
    minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false,
  }))
  const lineMat = keep(new THREE.ShaderMaterial({
    vertexShader: LINE_VS, fragmentShader: LINE_FS, uniforms: { uRes, uWidth: uLineW }, side: THREE.DoubleSide, ...additive,
  }))
  const lineScene = new THREE.Scene(), deltaScene = new THREE.Scene()
  const lineGeo = keep(quadGeometry())
  const lP0 = instanced(lineGeo, 'aP0', N_MAX, 3), lP1 = instanced(lineGeo, 'aP1', N_MAX, 3)
  lineGeo.setAttribute('aW', new THREE.InstancedBufferAttribute(new Float32Array(N_MAX).fill(1), 1))
  lineGeo.instanceCount = 0
  const lines = new THREE.Mesh(lineGeo, lineMat)
  lines.frustumCulled = false
  lineScene.add(lines)
  const deltaGeo = keep(quadGeometry())
  const dP0 = instanced(deltaGeo, 'aP0', N_DELTA, 3), dP1 = instanced(deltaGeo, 'aP1', N_DELTA, 3), dW = instanced(deltaGeo, 'aW', N_DELTA, 1)
  deltaGeo.instanceCount = 0
  const delta = new THREE.Mesh(deltaGeo, lineMat)
  delta.frustumCulled = false
  deltaScene.add(delta)

  const compScene = new THREE.Scene()
  const compGeo = keep(new THREE.BufferGeometry())
  compGeo.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3))
  const compMat = keep(new THREE.ShaderMaterial({
    vertexShader: COMP_VS, fragmentShader: COMP_FS, depthTest: false, ...additive,
    uniforms: { tAcc: { value: acc.texture }, uGain: { value: 0.5 }, uCurve: { value: 1.25 } },
  }))
  const comp = new THREE.Mesh(compGeo, compMat)
  comp.frustumCulled = false
  compScene.add(comp)

  // ---- what moves: photons, dots, the line just drawn ----
  const fxScene = new THREE.Scene()
  const freshGeo = keep(quadGeometry())
  const fP0 = instanced(freshGeo, 'aP0', N_FRESH, 3), fP1 = instanced(freshGeo, 'aP1', N_FRESH, 3), fT = instanced(freshGeo, 'aT', N_FRESH, 3)
  freshGeo.instanceCount = N_FRESH
  const fresh = new THREE.Mesh(freshGeo, keep(new THREE.ShaderMaterial({
    vertexShader: FRESH_VS, fragmentShader: FRESH_FS, uniforms: { uTime, uRes, uWidth: { value: 1 } }, side: THREE.DoubleSide, ...additive,
  })))
  fresh.frustumCulled = false
  const pulseGeo = keep(quadGeometry())
  const pO = instanced(pulseGeo, 'aO', N_PULSE, 3), pD = instanced(pulseGeo, 'aD', N_PULSE, 3), pT = instanced(pulseGeo, 'aT', N_PULSE, 4), pB = instanced(pulseGeo, 'aB', N_PULSE, 1)
  pulseGeo.instanceCount = N_PULSE
  const pulseMat = keep(new THREE.ShaderMaterial({
    vertexShader: PULSE_VS, fragmentShader: PULSE_FS, side: THREE.DoubleSide, ...additive,
    uniforms: { uTime, uRes, uWidth: { value: 1.4 }, uHead: { value: 3 } },
  }))
  const pulses = new THREE.Mesh(pulseGeo, pulseMat)
  pulses.frustumCulled = false
  const pointGeo = keep(new THREE.BufferGeometry())
  const ptPos = new THREE.BufferAttribute(new Float32Array(N_POINT * 3), 3), ptA = new THREE.BufferAttribute(new Float32Array(N_POINT * 4), 4), ptB = new THREE.BufferAttribute(new Float32Array(N_POINT), 1)
  for (const a of [ptPos, ptA, ptB]) a.setUsage(THREE.DynamicDrawUsage)
  pointGeo.setAttribute('position', ptPos); pointGeo.setAttribute('aA', ptA); pointGeo.setAttribute('aB', ptB)
  const pointMat = keep(new THREE.ShaderMaterial({
    vertexShader: POINT_VS, fragmentShader: POINT_FS, uniforms: { uTime, uPx: { value: 1000 } }, ...additive,
  }))
  const points = new THREE.Points(pointGeo, pointMat)
  points.frustumCulled = false
  fxScene.add(fresh, pulses, points)

  // ---- the story's state ----
  let t = 0, rnd = mulberry32(511), spare = null
  let nEvents = 0, nextEvent = T_FIRST, tFull = -1
  let lineCount = 0, lineHead = 0, dirtyLo = Infinity, dirtyHi = -1
  let deltaCount = 0, deltaOver = false, needFull = true, sinceFull = 0
  let iPulse = 0, iPoint = 0, iFresh = 0
  let pulseDirty = false, pointDirty = false, freshDirty = false, hitDirty = false
  let gain = 0.5
  const pending = []

  const gauss = () => {
    if (spare !== null) { const s = spare; spare = null; return s }
    let u, v, s
    do { u = rnd() * 2 - 1; v = rnd() * 2 - 1; s = u * u + v * v } while (s >= 1 || s === 0)
    const k = Math.sqrt(-2 * Math.log(s) / s)
    spare = v * k
    return u * k
  }

  function rate(time) {
    if (tFull >= 0) return geom(RATE_FAST, RATE_STEADY, clamp01((time - tFull) / 3))
    if (time < 9) return RATE_SLOW
    if (time < 16) return geom(RATE_SLOW, 4, (time - 9) / 7)
    if (time < 22) return geom(4, 40, (time - 16) / 6)
    if (time < 26) return geom(40, RATE_FAST, (time - 22) / 4)
    return RATE_FAST
  }
  // 0 for the slow single events, 1 at the fastest
  const pace = (r) => clamp01(Math.log(r / RATE_SLOW) / Math.log(RATE_FAST / RATE_SLOW))

  function addPoint(x, y, z, born, lasts, size, kind, bright) {
    const i = iPoint; iPoint = (iPoint + 1) % N_POINT
    ptPos.array[i * 3] = x; ptPos.array[i * 3 + 1] = y; ptPos.array[i * 3 + 2] = z
    ptA.array[i * 4] = born; ptA.array[i * 4 + 1] = lasts; ptA.array[i * 4 + 2] = size; ptA.array[i * 4 + 3] = kind
    ptB.array[i] = bright
    pointDirty = true
  }
  function addPulse(ox, oy, oz, dx, dy, dz, born, speed, dist, len, bright) {
    const i = iPulse; iPulse = (iPulse + 1) % N_PULSE
    pO.array[i * 3] = ox; pO.array[i * 3 + 1] = oy; pO.array[i * 3 + 2] = oz
    pD.array[i * 3] = dx; pD.array[i * 3 + 1] = dy; pD.array[i * 3 + 2] = dz
    pT.array[i * 4] = born; pT.array[i * 4 + 1] = speed; pT.array[i * 4 + 2] = dist; pT.array[i * 4 + 3] = len
    pB.array[i] = bright
    pulseDirty = true
  }
  function addDelta(x0, y0, z0, x1, y1, z1, w) {
    if (deltaCount >= N_DELTA) { deltaOver = true; return }
    const i = deltaCount++
    dP0.array[i * 3] = x0; dP0.array[i * 3 + 1] = y0; dP0.array[i * 3 + 2] = z0
    dP1.array[i * 3] = x1; dP1.array[i * 3 + 1] = y1; dP1.array[i * 3 + 2] = z1
    dW.array[i] = w
  }
  function addLine(a, b, when, look) {
    const A = lineEnds, i = lineHead, p0 = lP0.array, p1 = lP1.array
    if (lineCount === N_MAX) addDelta(p0[i * 3], p0[i * 3 + 1], p0[i * 3 + 2], p1[i * 3], p1[i * 3 + 1], p1[i * 3 + 2], -1)
    else lineCount++
    p0[i * 3] = A[a * 3]; p0[i * 3 + 1] = A[a * 3 + 1]; p0[i * 3 + 2] = A[a * 3 + 2]
    p1[i * 3] = A[b * 3]; p1[i * 3 + 1] = A[b * 3 + 1]; p1[i * 3 + 2] = A[b * 3 + 2]
    addDelta(p0[i * 3], p0[i * 3 + 1], p0[i * 3 + 2], p1[i * 3], p1[i * 3 + 1], p1[i * 3 + 2], 1)
    dirtyLo = Math.min(dirtyLo, i); dirtyHi = Math.max(dirtyHi, i)
    lineHead = (i + 1) % N_MAX
    if (lineCount === N_MAX && tFull < 0) tFull = when
    const f = iFresh; iFresh = (iFresh + 1) % N_FRESH
    fP0.array.set(p0.subarray(i * 3, i * 3 + 3), f * 3)
    fP1.array.set(p1.subarray(i * 3, i * 3 + 3), f * 3)
    fT.array[f * 3] = when; fT.array[f * 3 + 1] = look.fresh; fT.array[f * 3 + 2] = look.freshTau
    freshDirty = true
  }
  function hit(id, when, look) {
    aHit.array[id] = when
    if (onHit) { try { onHit(fronts[id * 3]) } catch {} }
    hitDirty = true
    addPoint(fronts[id * 3], fronts[id * 3 + 1], fronts[id * 3 + 2], when, look.tau * 4.5, lerp(0.07, 0.035, look.q), 2, look.glow)
  }
  // the crystal a photon stops in, from where it meets the bore
  function crystalAt(x, y, z) {
    let ang = Math.atan2(y, x)
    if (ang < 0) ang += TAU
    const m = Math.round(ang / D_ANG) % N_MOD
    let da = ang - Math.round(ang / D_ANG) * D_ANG
    const i = Math.min(NC - 1, Math.max(0, Math.round(R_IN * Math.tan(da) / PITCH + (NC - 1) / 2)))
    const zz = z + HALF_Z
    const b = Math.min(N_BLK - 1, Math.max(0, Math.floor(zz / (BLK_LEN + BLK_GAP))))
    const j = Math.min(NR - 1, Math.max(0, Math.floor((zz - b * (BLK_LEN + BLK_GAP)) / PITCH)))
    return (m * NC + i) * N_ROWS + b * NR + j
  }

  function spawn(te) {
    const q = pace(rate(te))
    const script = SCRIPT[nEvents]
    nEvents++
    // where the positron stops
    let ox, oy, oz
    if (script ? script.hot : rnd() < HOT_FRAC) {
      ox = HOT.x + gauss() * HOT.s; oy = HOT.y + gauss() * HOT.s; oz = gauss() * HOT.s
    } else {
      let x, y
      do { x = rnd() * 2 - 1; y = rnd() * 2 - 1 } while (x * x + y * y > 1)
      ox = BODY.x + x * BODY.a; oy = BODY.y + y * BODY.b; oz = (rnd() * 2 - 1) * HALF_Z * 0.8
    }
    // a pair the ring catches: both photons must stop in a crystal
    let dx = 1, dy = 0, dz = 0, s1 = 0, s2 = 0, ok = false
    for (let n = 0; n < 40 && !ok; n++) {
      const phi = script && n === 0 ? script.phi : rnd() * TAU
      dz = (script ? 0.25 : 1) * (rnd() * 2 - 1) * 0.2
      const k = Math.sqrt(1 - dz * dz)
      dx = Math.cos(phi) * k; dy = Math.sin(phi) * k
      const a = dx * dx + dy * dy, b = ox * dx + oy * dy, c = ox * ox + oy * oy - R_IN * R_IN
      const root = Math.sqrt(b * b - a * c)
      s1 = (-b + root) / a; s2 = (b + root) / a
      ok = Math.abs(oz + dz * s1) < HALF_Z && Math.abs(oz - dz * s2) < HALF_Z
    }
    if (!ok) return
    const id1 = crystalAt(ox + dx * s1, oy + dy * s1, oz + dz * s1), id2 = crystalAt(ox - dx * s2, oy - dy * s2, oz - dz * s2)
    const speed = geom(0.38, 2.6, q)
    const slow = clamp01(1 - q / 0.45)                 // the positron is shown in the slow events only
    const look = {
      q, tau: geom(0.45, 0.09, q), glow: lerp(1.0, 0.25, q),
      fresh: geom(0.6, 0.035, q), freshTau: geom(0.7, 0.15, q),
    }
    const tAnn = te + 0.75 * slow
    if (slow > 0.05) addPoint(ox, oy, oz, te, 0.75 * slow, 0.024, 0, Math.min(1, slow * 2))
    addPoint(ox, oy, oz, tAnn, geom(0.55, 0.14, q), 0.034, 1, lerp(1.0, 0.08, smooth(0.1, 0.8, q)))
    const len = Math.min(0.10, Math.max(0.06, speed * 0.05)), bright = lerp(1.0, 0.16, smooth(0.25, 1.0, q))
    addPulse(ox, oy, oz, dx, dy, dz, tAnn, speed, s1, len, bright)
    addPulse(ox, oy, oz, -dx, -dy, -dz, tAnn, speed, s2, len, bright)
    const t1 = tAnn + s1 / speed, t2 = tAnn + s2 / speed
    pending.push({ t1, t2, tl: Math.max(t1, t2) + 0.12 * (1 - q), id1, id2, f1: false, f2: false, look })
  }

  function step(dt) {
    t += dt
    while (nextEvent <= t) { spawn(nextEvent); nextEvent += 1 / rate(nextEvent) }
    for (let i = pending.length - 1; i >= 0; i--) {
      const e = pending[i]
      if (!e.f1 && t >= e.t1) { e.f1 = true; hit(e.id1, e.t1, e.look) }
      if (!e.f2 && t >= e.t2) { e.f2 = true; hit(e.id2, e.t2, e.look) }
      if (t >= e.tl) { addLine(e.id1, e.id2, e.tl, e.look); pending[i] = pending[pending.length - 1]; pending.pop() }
    }
    const q = pace(rate(t))
    crystalMat.uniforms.uTau.value = geom(0.45, 0.09, q)
    crystalMat.uniforms.uFlash.value = lerp(2.2, 1.0, q)
    // few lines are shown one by one; as they grow in number the exposure comes down
    const target = 0.55 / Math.pow(1 + lineCount / 40, 0.73)
    gain = lineCount === 0 ? target : gain + (target - gain) * Math.min(1, dt * 6)
    compMat.uniforms.uGain.value = gain
    uTime.value = t
  }

  // ---- the camera: one move, from outside and above to looking along the axis ----
  const target = new THREE.Vector3(0, 0, 0)
  camera.setViewOffset(1, 1, CAM.shift, 0, 1, 1)
  function placeCamera() {
    const half = Math.tan(CAM.fov * Math.PI / 360)
    const dEnd = Math.max(R_SHELL_OUT / (2 * half * CAM.fill), R_SHELL_OUT / (2 * half * camera.aspect * (0.46 - CAM.shift))) + SHELL_HALF
    const u = clamp01(t / T_MOVE)
    const e = 1 - Math.pow(1 - u, 1.8)
    const az = CAM.az0 * (1 - e), el = CAM.el0 * (1 - e), d = lerp(CAM.d0, dEnd, e)
    camera.position.set(target.x + d * Math.sin(az) * Math.cos(el), d * Math.sin(el), d * Math.cos(az) * Math.cos(el))
    camera.lookAt(target)
    camera.updateMatrixWorld()
    uCam.value.copy(camera.position)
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
    acc.setSize(buf.x, buf.y)
    camera.aspect = w / h
    camera.updateProjectionMatrix()
    uRes.value.copy(buf)
    const k = buf.y / 1080
    uLineW.value = Math.max(0.6, 0.72 * k)
    fresh.material.uniforms.uWidth.value = Math.max(0.8, 1.0 * k)
    pulseMat.uniforms.uWidth.value = Math.max(1.2, 1.8 * k)
    pulseMat.uniforms.uHead.value = Math.max(3.0, 4.5 * k)
    pointMat.uniforms.uPx.value = buf.y / (2 * Math.tan(CAM.fov * Math.PI / 360))
    needFull = true
  }
  const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(() => resize()) : null
  ro?.observe(container)
  const onWinResize = () => resize()
  window.addEventListener('resize', onWinResize)

  // ---- drawing ----
  const lastView = new Float32Array(32)
  function cameraMoved() {
    const a = camera.matrixWorld.elements, b = camera.projectionMatrix.elements
    let moved = false
    for (let i = 0; i < 16; i++) {
      if (lastView[i] !== a[i] || lastView[16 + i] !== b[i]) moved = true
      lastView[i] = a[i]; lastView[16 + i] = b[i]
    }
    return moved
  }
  function draw(dt) {
    if (hitDirty) { aHit.needsUpdate = true; hitDirty = false }
    if (pulseDirty) { pO.needsUpdate = pD.needsUpdate = pT.needsUpdate = pB.needsUpdate = true; pulseDirty = false }
    if (pointDirty) { ptPos.needsUpdate = ptA.needsUpdate = ptB.needsUpdate = true; pointDirty = false }
    if (freshDirty) { fP0.needsUpdate = fP1.needsUpdate = fT.needsUpdate = true; freshDirty = false }

    // The sum of the lines. While the camera moves, all of them are drawn again
    // each frame (there are few yet); once it stands, only the lines that came
    // and went, and all of them every 20 s to shed the rounding.
    sinceFull += dt
    const moved = cameraMoved()
    if (moved || needFull || deltaOver || sinceFull > 20) {
      if (dirtyHi >= 0) {
        lP0.addUpdateRange(dirtyLo * 3, (dirtyHi - dirtyLo + 1) * 3); lP1.addUpdateRange(dirtyLo * 3, (dirtyHi - dirtyLo + 1) * 3)
        lP0.needsUpdate = lP1.needsUpdate = true
        dirtyLo = Infinity; dirtyHi = -1
      }
      lineGeo.instanceCount = lineCount
      renderer.setRenderTarget(acc)
      renderer.clear(true, true, false)
      ringScene.overrideMaterial = depthOnly
      renderer.render(ringScene, camera)
      ringScene.overrideMaterial = null
      if (lineCount > 0) renderer.render(lineScene, camera)
      needFull = false; sinceFull = 0
    } else if (deltaCount > 0) {
      dP0.needsUpdate = dP1.needsUpdate = dW.needsUpdate = true
      deltaGeo.instanceCount = deltaCount
      renderer.setRenderTarget(acc)
      renderer.render(deltaScene, camera)
    }
    deltaCount = 0; deltaOver = false

    renderer.setRenderTarget(null)
    renderer.clear(true, true, false)
    renderer.render(ringScene, camera)
    renderer.render(compScene, camera)
    renderer.render(fxScene, camera)
  }

  // ---- the loop ----
  let raf = 0, running = false, last = 0, disposed = false, frames = 0
  let guardT = 0, guardN = 0, guardStage = 0
  function frame(now) {
    if (!running) return
    raf = requestAnimationFrame(frame)
    const raw = Math.max(0, (now - last) / 1000)
    last = now
    const dt = Math.min(raw, MAX_DT)
    if ((frames++ & 15) === 0) resize()           // the deck scales the slide with a transform: no resize event
    step(dt)
    placeCamera()
    draw(dt)
    // a slow machine: fewer pixels, twice at most (frames of a paused or stepped clock do not count)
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
    t = 0; rnd = mulberry32(511); spare = null
    nEvents = 0; nextEvent = T_FIRST; tFull = -1
    lineCount = 0; lineHead = 0; dirtyLo = Infinity; dirtyHi = -1
    deltaCount = 0; deltaOver = false; needFull = true
    pending.length = 0
    aHit.array.fill(-1e4); hitDirty = true
    pT.array.fill(0); for (let i = 0; i < N_PULSE; i++) pT.array[i * 4] = 1e9
    pulseDirty = true
    ptA.array.fill(0); for (let i = 0; i < N_POINT; i++) { ptA.array[i * 4] = 1e9; ptA.array[i * 4 + 1] = 1 }
    pointDirty = true
    fT.array.fill(0); for (let i = 0; i < N_FRESH; i++) { fT.array[i * 3] = 1e9; fT.array[i * 3 + 2] = 1 }
    freshDirty = true
    iPulse = iPoint = iFresh = 0
    guardT = 0; guardN = 0
    uTime.value = 0
    if (!disposed) { resize(); step(0); placeCamera(); draw(0) }
  }

  const lost = (e) => { e.preventDefault(); setRunning(false); onLost?.() }
  canvas.addEventListener('webglcontextlost', lost)

  resize(true)
  restart()

  return {
    restart,
    setPaused: (p) => setRunning(!p),
    get time() { return t },
    get lines() { return lineCount },
    dispose() {
      if (disposed) return
      setRunning(false)
      disposed = true
      ro?.disconnect()
      window.removeEventListener('resize', onWinResize)
      canvas.removeEventListener('webglcontextlost', lost)
      for (const d of disposables) d.dispose()
      crystals.dispose()
      renderer.dispose()
      renderer.forceContextLoss()
    },
  }
}

// the earlier name
export const createPetRing = createPetScene
