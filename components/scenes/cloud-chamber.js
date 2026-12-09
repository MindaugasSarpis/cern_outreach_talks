// How a cloud chamber makes a track: the scene core, framework-free (three
// only; see README.md). The Slidev wrapper is components/CloudChamberScene.vue.
//
// What is on screen, all of it physical (the unit is about a millimetre; the
// molecules and droplets are drawn far larger than life, and the first track
// is slowed down):
//   - vapour molecules of the supersaturated gas: dim grey-blue points,
//     drifting; too small to see once the camera has pulled back;
//   - a fast charged particle: a thin bright line crossing the view at 4 s;
//   - the ions it leaves: a pale burst where a molecule loses an electron (the
//     electron flies off and fades), then a faint glow;
//   - condensation: nearby molecules move onto each ion and a droplet grows
//     there, lit from the left like a chamber's lamp;
//   - from further away the row of droplets is a thin white track, and other
//     particles leave theirs: an alpha (short, thick, straight), an electron
//     (thin, wandering), a muon (long, thin, straight). A track spreads, sinks
//     and fades over some seconds;
//   - the cold black plate under the sensitive layer with its faint mist, and
//     the fine drizzle of background droplets;
//   - the camera: one continuous pull-back, from 3 units off the particle's
//     path to the whole chamber seen from above (29 s), then a slow sway.
//
// createCloudChamberScene(canvas, container, { onLost })
//   canvas     the <canvas> to draw into (WebGL2; throws without it)
//   container  the element whose on-screen size the canvas takes
//   onLost     called when the WebGL context is lost
// returns { setPaused(bool), restart(), dispose() }; it starts paused. The
// clock is the rAF timestamp, so a headless capture can drive it.
import * as THREE from 'three'

// ---- the camera move --------------------------------------------------------
const T_MOVE = 29
const T_PULL = 8                      // the pull-back proper starts here; before it, a creep
const FOV = 30
const D0 = 3.0, D1 = 235
const EL0 = 5 * Math.PI / 180, EL1 = 60 * Math.PI / 180
const AZ0 = 0.06, AZ1 = -0.36
const TG1 = [10, 0, 20]               // what the camera looks at in the end (at first: the origin)
const LIGHT = new THREE.Vector3(-0.86, 0.34, 0.38).normalize()   // towards the lamp

// ---- the chamber --------------------------------------------------------------
const PLATE_Y = -7
const FALL = 6                        // a droplet sinks this far over its life
const T_PASS = 4.0                    // the first particle is at the origin
const V_NEAR = 7, V_FAR = 500         // its speed in view (slowed) and out of it, units/s
const S_NEAR = 4
const HERO_HALF = 135                 // half the first track's length
const HERO_DIR = (() => { const l = Math.hypot(1, 0.22); return [1 / l, 0, -0.22 / l] })()
const BOX = [28, 9, 15], BOX_C = [0, 0, -2]     // where the molecules are drawn
const MOLECULES = 9000
const GATHER = 2.2                    // s a molecule takes to reach its ion
const MAXD = 16384                    // droplets, a ring
const KICKS = 256
const RAIN = 2600

const lerp = (a, b, s) => a + (b - a) * s
const clamp01 = (x) => Math.min(1, Math.max(0, x))
const sstep = (a, b, x) => { const u = clamp01((x - a) / (b - a)); return u * u * (3 - 2 * u) }
const smoother = (x) => x * x * x * (x * (x * 6 - 15) + 10)
const gauss = () => {
  const u = 1 - Math.random(), v = Math.random()
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v)
}

// ln(distance) against time, 0..1: a slow creep from the first frame, the
// pull-back proper from T_PULL, at rest at T_MOVE
const ZDT = 0.05
const ZOOM = (() => {
  const n = Math.ceil(T_MOVE / ZDT) + 1, a = new Float32Array(n)
  let s = 0
  for (let i = 1; i < n; i++) {
    const tm = (i - 0.5) * ZDT
    const x = clamp01((tm - T_PULL) / (T_MOVE - T_PULL))
    s += (0.036 * (1 - sstep(T_MOVE - 8, T_MOVE, tm)) + 3.45 * 30 * x * x * (1 - x) * (1 - x) / (T_MOVE - T_PULL)) * ZDT
    a[i] = s
  }
  for (let i = 0; i < n; i++) a[i] /= s
  return a
})()
function zoomAt(t) {
  const f = clamp01(t / T_MOVE) * (ZOOM.length - 1), i = Math.min(Math.floor(f), ZOOM.length - 2)
  return lerp(ZOOM[i], ZOOM[i + 1], f - i)
}
const G0 = smoother(0.1)
function camState(t, o) {
  const tt = Math.max(t, 0)
  const z = zoomAt(tt)
  const u = Math.min(tt / T_MOVE, 1)
  const w = sstep(T_MOVE - 8, T_MOVE + 8, t)
  const ph = (t - T_MOVE) * (2 * Math.PI / 90)
  o.d = Math.exp(lerp(Math.log(D0), Math.log(D1), z)) * (1 - w * 0.025 * (0.5 - 0.5 * Math.cos(ph * 0.8)))
  o.el = lerp(EL0, EL1, smoother(clamp01((tt - 7) / (T_MOVE - 7)))) - w * 0.03 * (0.5 - 0.5 * Math.cos(ph * 0.6))
  o.az = lerp(AZ0, AZ1, (smoother(0.1 + 0.9 * u) - G0) / (1 - G0)) + w * 0.035 * Math.sin(ph)
  const k = (o.d - D0) / (D1 - D0)     // the pan grows with the field of view
  o.tx = TG1[0] * k; o.ty = TG1[1] * k; o.tz = TG1[2] * k
  return o
}

// ---- shaders ----------------------------------------------------------------
// A droplet, drawn as a camera-facing square: a ball of water lit from the
// side when it is large on screen, a soft dot when it is small. The same
// square carries the burst and the glow of the ion the droplet grows on.
const DROP_VERT = /* glsl */`
attribute vec3 aPos;
attribute vec4 aT;     // born, growth delay, growth time, life
attribute vec4 aR;     // radius, spread, spread exponent, -
attribute vec3 aDir;
attribute vec2 aX;     // ion shown (0 or 1), brightness
uniform float uT;
uniform float uPx;
uniform float uMinPx;
uniform float uFloor;
uniform vec2 uRes;
varying vec2 vPx;
varying float vRpx;
varying float vI;
varying float vSharp;
varying vec4 vF;
void main() {
  float age = uT - aT.x;
  if (age < 0.0 || age >= aT.w) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  float u = age / aT.w;
  float g = clamp((age - aT.y) / aT.z, 0.0, 1.0);
  float gg = 1.0 - (1.0 - g) * (1.0 - g) * (1.0 - g);
  float r = aR.x * gg * (1.0 + 0.3 * u);
  vec3 p = aPos + aDir * (aR.y * pow(u, aR.z));
  p.y -= ${FALL.toFixed(1)} * u * u * u;
  vec4 mv = viewMatrix * vec4(p, 1.0);
  float dist = -mv.z;
  if (dist < 0.35) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  float px = uPx / dist;
  float rpx = r * px;
  float rd = max(rpx, uMinPx);
  float k = rpx / rd;
  float fade = 1.0 - smoothstep(0.7, 1.0, u);
  vSharp = smoothstep(uMinPx * 1.3, uMinPx * 4.0, rpx);
  vI = fade * aX.y * mix(max(k * k, uFloor * smoothstep(0.0, 0.4, gg)), 1.0, vSharp);
  float flashI = aX.x * 1.5 * exp(-age / 0.17);
  float flashR = (0.05 + 0.2 * (1.0 - exp(-age / 0.1))) * px;
  float ionI = aX.x * 0.55 * smoothstep(0.0, 0.06, age) * (1.0 - smoothstep(0.1, 0.55, g));
  float ionR = 0.034 * px;
  vF = vec4(flashI, flashR, ionI, ionR);
  float hs = rd * 3.0 + 1.0;
  if (flashI > 0.004) hs = max(hs, flashR * 2.4);
  if (ionI > 0.004) hs = max(hs, ionR * 2.6);
  vPx = position.xy * hs;
  vRpx = rd;
  vec4 c = projectionMatrix * mv;
  c.xy += position.xy * hs * 2.0 / uRes * c.w;
  gl_Position = c;
}
`
const DROP_FRAG = /* glsl */`
precision highp float;
uniform vec3 uLv;      // towards the lamp, in view space
varying vec2 vPx;
varying float vRpx;
varying float vI;
varying float vSharp;
varying vec4 vF;
void main() {
  float d = length(vPx);
  float q = d / vRpx;
  float tiny = 0.9 * exp(-q * q * 1.5);
  float ball = 0.0;
  if (q < 1.0) {
    float z = sqrt(1.0 - q * q);
    vec3 N = vec3(vPx / vRpx, z);
    float ndl = dot(N, uLv);
    // clear water against black: the limb facing the lamp, the lamp's
    // reflection, and its light leaving the drop on the far side
    float lit = pow(clamp(ndl * 0.5 + 0.5, 0.0, 1.0), 3.0);
    float limb = pow(1.0 - z, 1.5);
    vec3 H = normalize(uLv + vec3(0.0, 0.0, 1.0));
    float spec = pow(max(dot(N, H), 0.0), 90.0);
    float back = pow(max(dot(N, normalize(vec3(-uLv.xy, 0.38))), 0.0), 9.0);
    ball = (0.018 + 0.20 * lit + 0.85 * lit * limb + 1.7 * spec + 0.05 * limb + 0.5 * back) * clamp((1.0 - q) * vRpx, 0.0, 1.0);
  }
  float halo = exp(-q * q * 0.42) * mix(0.10, 0.035, vSharp);
  vec3 col = vec3(0.87, 0.94, 1.0) * (mix(tiny, ball, vSharp) + halo) * vI;
  col += vec3(0.60, 0.80, 1.0) * (vF.x * exp(-d * d / (vF.y * vF.y)) + vF.z * exp(-d * d / (vF.w * vF.w)));
  gl_FragColor = vec4(col, 1.0);
}
`
// Vapour molecules. One that is caught stops drifting at aGather.w and moves
// onto its ion. Out of the plane the camera looks at, a point is a wider,
// fainter disc.
const MOL_VERT = /* glsl */`
attribute vec3 aVel;
attribute vec4 aGather;   // the ion's place, when it starts (0: never)
attribute vec4 aSeed;
uniform float uT;
uniform float uPx;
uniform float uFocus;
uniform float uFade;
uniform float uDpr;
varying float vA;
varying float vSoft;
const vec3 BOX = vec3(${BOX.map((v) => v.toFixed(1)).join(', ')});
const vec3 BOXC = vec3(${BOX_C.map((v) => v.toFixed(1)).join(', ')});
void main() {
  float caught = step(0.001, aGather.w);
  float tt = mix(uT, min(uT, aGather.w), caught);
  vec3 p = position + aVel * tt + 0.05 * sin(tt * (0.5 + aSeed.xyz) + aSeed.yzx * 6.283);
  p = mod(p - BOXC + 0.5 * BOX, BOX) - 0.5 * BOX + BOXC;
  vec3 e = abs(p - BOXC) / (0.5 * BOX);
  float a = (1.0 - smoothstep(0.7, 1.0, e.x)) * (1.0 - smoothstep(0.65, 1.0, e.y)) * (1.0 - smoothstep(0.7, 1.0, e.z));
  float g = caught * clamp((uT - aGather.w) / ${GATHER.toFixed(1)}, 0.0, 1.0);
  p = mix(p, aGather.xyz, g * g);
  a *= 1.0 - smoothstep(0.86, 1.0, g);
  vec4 mv = viewMatrix * vec4(p, 1.0);
  float dist = max(-mv.z, 0.05);
  float px = uPx / dist;
  float r = 0.0085 * (0.75 + 0.5 * aSeed.w) * px;
  float coc = 0.016 * abs(dist - uFocus) / dist * uPx / uFocus;
  float rd = clamp(sqrt(r * r + coc * coc), 0.9 * uDpr, 15.0 * uDpr);
  vSoft = clamp(coc / rd, 0.0, 1.0);
  vA = uFade * a * min(1.0, (r * r) / (rd * rd) * 2.2) * smoothstep(0.5, 2.0, dist) * exp(-max(dist - uFocus, 0.0) / (uFocus * 2.5)) * (1.0 + 0.6 * g);
  gl_PointSize = 2.0 * rd;
  gl_Position = projectionMatrix * mv;
}
`
const MOL_FRAG = /* glsl */`
precision highp float;
varying float vA;
varying float vSoft;
void main() {
  float q = length(gl_PointCoord - 0.5) * 2.0;
  float a = mix(1.0 - smoothstep(0.45, 1.0, q), 0.8 * exp(-q * q * 2.6), vSoft) * vA;
  gl_FragColor = vec4(vec3(0.43, 0.53, 0.70) * a, 1.0);
}
`
// The electron an ionised molecule loses: off it goes, slows and fades.
const KICK_VERT = /* glsl */`
attribute vec3 aDir;
attribute float aT0;
uniform float uT;
uniform float uPx;
uniform float uDpr;
varying float vA;
void main() {
  float age = uT - aT0;
  if (age < 0.0 || age > 2.5) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec3 p = position + aDir * (1.0 - exp(-age / 0.24));
  vec4 mv = viewMatrix * vec4(p, 1.0);
  float r = 0.011 * uPx / max(-mv.z, 0.05);
  float rd = max(r, 0.9 * uDpr);
  vA = exp(-age / 0.42) * min(1.0, r * r / (rd * rd));
  gl_PointSize = 2.0 * rd * 2.2;
  gl_Position = projectionMatrix * mv;
}
`
const KICK_FRAG = /* glsl */`
precision highp float;
varying float vA;
void main() {
  float q = length(gl_PointCoord - 0.5) * 2.0;
  gl_FragColor = vec4(vec3(0.66, 0.86, 1.0) * exp(-q * q * 4.5) * vA * 1.3, 1.0);
}
`
// The particle: a thin camera-facing ribbon from A to B. It is at the point u
// at aP.x + u * aP.y; behind it the line fades.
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
  vec4 c = projectionMatrix * mix(va, vb, u);
  c.xy += nrm * position.y * uHalf * 3.0 * 2.0 / uRes * c.w;
  vU = u; vS = position.y * 3.0; vP = aP;
  gl_Position = c;
}
`
const STREAK_FRAG = /* glsl */`
precision highp float;
uniform float uT;
varying float vU;
varying float vS;
varying vec3 vP;
void main() {
  float age = uT - (vP.x + vU * vP.y);
  if (age < 0.0) discard;
  float core = exp(-vS * vS * 2.2), glow = exp(-vS * vS * 0.35);
  float a = vP.z * (core * (exp(-age / 0.28) * 0.75 + exp(-age / 0.035) * 0.9) + glow * exp(-age / 0.06) * 0.35);
  gl_FragColor = vec4(vec3(0.74, 0.89, 1.0) * a, 1.0);
}
`
// The cold plate under the sensitive layer: black, with the mist above it
// catching a little of the lamp, more on the lamp's side.
const PLATE_VERT = /* glsl */`
varying vec3 vW;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vW = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`
const PLATE_FRAG = /* glsl */`
precision highp float;
uniform float uT;
uniform float uMist;
varying vec3 vW;
float hash(vec2 c) { return fract(sin(dot(c, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}
void main() {
  vec2 p = vW.xz;
  vec2 q = p * 0.016 + vec2(uT * 0.011, -uT * 0.006);
  float n = noise(q) * 0.55 + noise(q * 2.3 + 7.1) * 0.3 + noise(q * 5.1 - 3.7 + uT * 0.01) * 0.15;
  float e = dot(p * vec2(1.0 / 190.0, 1.0 / 150.0), p * vec2(1.0 / 190.0, 1.0 / 150.0));
  float lamp = 0.55 + 0.45 * smoothstep(150.0, -150.0, p.x);
  float m = (0.010 + 0.062 * n * n) * exp(-e * e) * lamp * uMist;
  gl_FragColor = vec4(vec3(0.62, 0.76, 0.95) * m + (hash(gl_FragCoord.xy) - 0.5) / 255.0, 1.0);
}
`
// Background droplets: they form all the time in the layer and fall to the plate.
const RAIN_VERT = /* glsl */`
attribute vec4 aSeed;   // -, fall speed, size, brightness
uniform float uT;
uniform float uPx;
uniform float uMist;
uniform float uDpr;
varying float vA;
void main() {
  float h = mod(position.y + aSeed.y * uT, 11.0);
  vec3 p = vec3(position.x + sin(uT * 0.21 + aSeed.x * 6.283) * 0.6, 4.0 - h, position.z);
  float u = h / 11.0;
  vec4 mv = viewMatrix * vec4(p, 1.0);
  float r = 0.07 * aSeed.z * uPx / max(-mv.z, 0.05);
  float rd = max(r, 0.85 * uDpr);
  vA = uMist * aSeed.w * smoothstep(0.0, 0.2, u) * (1.0 - smoothstep(0.75, 1.0, u)) * min(1.0, r * r / (rd * rd) + 0.35);
  gl_PointSize = 2.0 * rd * 1.6;
  gl_Position = projectionMatrix * mv;
}
`
const RAIN_FRAG = /* glsl */`
precision highp float;
varying float vA;
void main() {
  float q = length(gl_PointCoord - 0.5) * 2.0;
  gl_FragColor = vec4(vec3(0.82, 0.90, 1.0) * exp(-q * q * 3.5) * vA, 1.0);
}
`

// ---- the scene --------------------------------------------------------------
const STREAKS = 8

export function createCloudChamberScene(canvasEl, container, { onLost } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: false, powerPreference: 'high-performance' })
  if (!renderer.capabilities.isWebGL2) { renderer.dispose(); throw new Error('no WebGL2') }
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
  renderer.setPixelRatio(dpr)
  renderer.setClearColor(0x000000, 1)

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(FOV, 16 / 9, 0.1, 1200)
  const disposables = []
  const keep = (x) => { disposables.push(x); return x }
  const additive = { transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending }
  const uT = { value: 0 }, uPx = { value: 1000 }, uRes = { value: new THREE.Vector2(1, 1) }, uDpr = { value: dpr }
  const uMist = { value: 0 }

  // the plate and its mist
  const plateMat = keep(new THREE.ShaderMaterial({ vertexShader: PLATE_VERT, fragmentShader: PLATE_FRAG, uniforms: { uT, uMist }, depthWrite: false, depthTest: false }))
  const plate = new THREE.Mesh(keep(new THREE.PlaneGeometry(1100, 900)), plateMat)
  plate.rotation.x = -Math.PI / 2
  plate.position.set(TG1[0], PLATE_Y, TG1[2])
  plate.renderOrder = 0
  scene.add(plate)

  // the drizzle
  const rainGeo = keep(new THREE.BufferGeometry())
  {
    const p = new Float32Array(RAIN * 3), s = new Float32Array(RAIN * 4)
    for (let i = 0; i < RAIN; i++) {
      p[i * 3] = TG1[0] + (Math.random() * 2 - 1) * 190
      p[i * 3 + 1] = Math.random() * 11
      p[i * 3 + 2] = TG1[2] + (Math.random() * 2 - 1) * 150
      s[i * 4] = Math.random(); s[i * 4 + 1] = 0.7 + Math.random() * 1.1
      s[i * 4 + 2] = 0.6 + Math.random() * 0.9; s[i * 4 + 3] = 0.12 + 0.3 * Math.random() * Math.random()
    }
    rainGeo.setAttribute('position', new THREE.BufferAttribute(p, 3))
    rainGeo.setAttribute('aSeed', new THREE.BufferAttribute(s, 4))
  }
  const rain = new THREE.Points(rainGeo, keep(new THREE.ShaderMaterial({ vertexShader: RAIN_VERT, fragmentShader: RAIN_FRAG, uniforms: { uT, uPx, uMist, uDpr }, ...additive })))
  rain.frustumCulled = false
  rain.renderOrder = 1
  scene.add(rain)

  // the vapour molecules
  const molGeo = keep(new THREE.BufferGeometry())
  const molPos = new Float32Array(MOLECULES * 3), molVel = new Float32Array(MOLECULES * 3)
  const molGather = new THREE.BufferAttribute(new Float32Array(MOLECULES * 4), 4)
  {
    const s = new Float32Array(MOLECULES * 4)
    for (let i = 0; i < MOLECULES; i++) {
      for (let a = 0; a < 3; a++) {
        molPos[i * 3 + a] = BOX_C[a] + (Math.random() - 0.5) * BOX[a]
        molVel[i * 3 + a] = gauss() * 0.045
      }
      s[i * 4] = Math.random(); s[i * 4 + 1] = Math.random(); s[i * 4 + 2] = Math.random(); s[i * 4 + 3] = Math.random()
    }
    molGeo.setAttribute('position', new THREE.BufferAttribute(molPos, 3))
    molGeo.setAttribute('aVel', new THREE.BufferAttribute(molVel, 3))
    molGeo.setAttribute('aSeed', new THREE.BufferAttribute(s, 4))
    molGeo.setAttribute('aGather', molGather)
  }
  const molMat = keep(new THREE.ShaderMaterial({
    vertexShader: MOL_VERT, fragmentShader: MOL_FRAG,
    uniforms: { uT, uPx, uDpr, uFocus: { value: D0 }, uFade: { value: 1 } }, ...additive,
  }))
  const molecules = new THREE.Points(molGeo, molMat)
  molecules.frustumCulled = false
  molecules.renderOrder = 2
  scene.add(molecules)

  // the droplets (and the ions they grow on)
  const quad = new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0])
  const dGeo = keep(new THREE.InstancedBufferGeometry())
  dGeo.setAttribute('position', new THREE.BufferAttribute(quad, 3))
  dGeo.setIndex([0, 1, 2, 0, 2, 3])
  const dPos = new THREE.InstancedBufferAttribute(new Float32Array(MAXD * 3), 3)
  const dT = new THREE.InstancedBufferAttribute(new Float32Array(MAXD * 4), 4)
  const dR = new THREE.InstancedBufferAttribute(new Float32Array(MAXD * 4), 4)
  const dDir = new THREE.InstancedBufferAttribute(new Float32Array(MAXD * 3), 3)
  const dX = new THREE.InstancedBufferAttribute(new Float32Array(MAXD * 2), 2)
  dGeo.setAttribute('aPos', dPos); dGeo.setAttribute('aT', dT); dGeo.setAttribute('aR', dR)
  dGeo.setAttribute('aDir', dDir); dGeo.setAttribute('aX', dX)
  dGeo.instanceCount = MAXD
  const dropMat = keep(new THREE.ShaderMaterial({
    vertexShader: DROP_VERT, fragmentShader: DROP_FRAG,
    uniforms: { uT, uPx, uRes, uMinPx: { value: 1.4 }, uFloor: { value: 0 }, uLv: { value: new THREE.Vector3(-1, 0, 0) } },
    ...additive, side: THREE.DoubleSide,
  }))
  const drops = new THREE.Mesh(dGeo, dropMat)
  drops.frustumCulled = false
  drops.renderOrder = 3
  scene.add(drops)

  // the electrons knocked off
  const kGeo = keep(new THREE.BufferGeometry())
  const kPos = new THREE.BufferAttribute(new Float32Array(KICKS * 3), 3)
  const kDir = new THREE.BufferAttribute(new Float32Array(KICKS * 3), 3)
  const kT0 = new THREE.BufferAttribute(new Float32Array(KICKS), 1)
  kGeo.setAttribute('position', kPos); kGeo.setAttribute('aDir', kDir); kGeo.setAttribute('aT0', kT0)
  const kicks = new THREE.Points(kGeo, keep(new THREE.ShaderMaterial({ vertexShader: KICK_VERT, fragmentShader: KICK_FRAG, uniforms: { uT, uPx, uDpr }, ...additive })))
  kicks.frustumCulled = false
  kicks.renderOrder = 4
  scene.add(kicks)

  // the particle
  const sGeo = keep(new THREE.InstancedBufferGeometry())
  sGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0]), 3))
  sGeo.setIndex([0, 1, 2, 0, 2, 3])
  const sA = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  const sB = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  const sP = new THREE.InstancedBufferAttribute(new Float32Array(STREAKS * 3), 3)
  sGeo.setAttribute('aA', sA); sGeo.setAttribute('aB', sB); sGeo.setAttribute('aP', sP)
  sGeo.instanceCount = STREAKS
  const streakMat = keep(new THREE.ShaderMaterial({
    vertexShader: STREAK_VERT, fragmentShader: STREAK_FRAG,
    uniforms: { uT, uRes, uHalf: { value: 2 } }, ...additive, side: THREE.DoubleSide,
  }))
  const streaks = new THREE.Mesh(sGeo, streakMat)
  streaks.frustumCulled = false
  streaks.renderOrder = 5
  scene.add(streaks)

  // ---- the story's state ----
  let t = 0, dropI = 0, scriptI = 0, nextAt = 0, dirty = false
  const cam = {}
  // the later tracks are placed in the last view: right and forward on the layer
  const RX = Math.cos(AZ1), RZ = -Math.sin(AZ1), FX = -Math.sin(AZ1), FZ = -Math.cos(AZ1)
  const SCRIPT = [
    { t: 20.6, kind: 'alpha', r: 0.13, f: -0.17, th: 0.75 },
    { t: 22.4, kind: 'electron', r: -0.30, f: -0.12, th: -0.3 },
    { t: 24.3, kind: 'muon', r: 0.05, f: -0.19, th: 0.3 },
  ]

  function drop(x, y, z, born, delay, grow, life, R, D, pw, ion, gain) {
    const i = dropI
    dropI = (dropI + 1) % MAXD
    dPos.array[i * 3] = x; dPos.array[i * 3 + 1] = y; dPos.array[i * 3 + 2] = z
    dT.array[i * 4] = born; dT.array[i * 4 + 1] = delay; dT.array[i * 4 + 2] = grow; dT.array[i * 4 + 3] = life
    dR.array[i * 4] = R; dR.array[i * 4 + 1] = D; dR.array[i * 4 + 2] = pw
    dDir.array[i * 3] = gauss(); dDir.array[i * 3 + 1] = gauss() * 0.5; dDir.array[i * 3 + 2] = gauss()
    dX.array[i * 2] = ion; dX.array[i * 2 + 1] = gain
    dirty = true
  }

  // a straight track: n droplets at random along it, born as the particle passes
  function straight(ax, ay, az, bx, by, bz, t0, o) {
    const dur = Math.hypot(bx - ax, by - ay, bz - az) / o.speed
    for (let i = 0; i < o.n; i++) {
      const s = Math.random()
      drop(lerp(ax, bx, s) + gauss() * o.sigma, lerp(ay, by, s) + gauss() * o.sigma, lerp(az, bz, s) + gauss() * o.sigma,
        t0 + s * dur, 0.02 + Math.random() * 0.12, o.grow * (0.7 + 0.6 * Math.random()), o.life * (0.85 + 0.3 * Math.random()),
        o.R * (0.7 + 0.6 * Math.random()), o.D, 0.6, 0, o.gain * (0.55 + 0.9 * Math.random()))
    }
  }
  const ALPHA = { sigma: 0.42, R: 0.10, D: 1.5, life: 7.5, grow: 0.5, gain: 1.0, speed: 90 }
  const MUON = { sigma: 0.10, R: 0.075, D: 0.85, life: 6.5, grow: 0.5, gain: 0.8, speed: 900 }
  function alpha(x, z, th, t0) {
    const len = 22 + Math.random() * 12, y = gauss() * 0.8
    straight(x, y, z, x + Math.cos(th) * len, y + gauss() * 0.6, z + Math.sin(th) * len, t0, { ...ALPHA, n: Math.round(len * 24) })
  }
  function muon(x, z, th, t0, len = 110 + Math.random() * 150) {
    const c = Math.cos(th) * len / 2, s = Math.sin(th) * len / 2, y = gauss() * 0.8, dy = gauss() * 1.2
    straight(x - c, y - dy, z - s, x + c, y + dy, z + s, t0, { ...MUON, n: Math.round(len * 2.7) })
  }
  // an electron scattering to a stop: more turns towards the end
  function electron(x, z, th, t0) {
    let y = gauss() * 0.8, k = gauss() * 0.02
    const n = 55 + Math.floor(Math.random() * 75), step = 0.7
    for (let i = 0; i < n; i++) {
      const s = i / n
      k = k * 0.9 + gauss() * 0.022 * (1 + 2 * s)
      th += k + gauss() * 0.04 * (1 + 3 * s * s)
      if (Math.random() < 0.02) th += (Math.random() < 0.5 ? -1 : 1) * (0.4 + Math.random() * 0.9)
      x += Math.cos(th) * step; z += Math.sin(th) * step; y += gauss() * 0.05
      const m = 1 + (Math.random() < 0.45 ? 1 : 0) + (s > 0.88 ? 1 : 0)
      for (let j = 0; j < m; j++) {
        drop(x + gauss() * 0.1, y + gauss() * 0.1, z + gauss() * 0.1, t0 + (i * step) / 280, 0.02 + Math.random() * 0.12,
          0.35 + Math.random() * 0.3, 5.5 * (0.85 + 0.3 * Math.random()), 0.07 * (0.7 + 0.6 * Math.random()), 0.75, 0.6, 0, 0.6 * (0.55 + 0.9 * Math.random()))
      }
    }
  }

  // the first particle: where it is at time, by its place s along the track
  const tOf = (s) => T_PASS + Math.sign(s) * (Math.min(Math.abs(s), S_NEAR) / V_NEAR + Math.max(Math.abs(s) - S_NEAR, 0) / V_FAR)
  function streak(i, s0, s1) {
    sA.setXYZ(i, HERO_DIR[0] * s0, 0, HERO_DIR[2] * s0)
    sB.setXYZ(i, HERO_DIR[0] * s1, 0, HERO_DIR[2] * s1)
    sP.setXYZ(i, tOf(s0), tOf(s1) - tOf(s0), 1)
  }
  function hero() {
    for (let i = 0; i < STREAKS; i++) sP.setXYZ(i, 1e6, 0, 0)
    streak(0, -HERO_HALF, -S_NEAR); streak(1, -S_NEAR, S_NEAR); streak(2, S_NEAR, HERO_HALF)
    sA.needsUpdate = sB.needsUpdate = sP.needsUpdate = true
    // the ions: at random, a little closer together where the camera starts
    const ions = []
    let s = -HERO_HALF, kI = 0
    while (s < HERO_HALF) {
      s += Math.abs(s) < 18 ? 0.11 + -Math.log(1 - Math.random()) * 0.19 : -Math.log(1 - Math.random()) * 0.36
      const x = HERO_DIR[0] * s + gauss() * 0.025, y = gauss() * 0.025, z = HERO_DIR[2] * s + gauss() * 0.025
      const born = tOf(s), near = Math.abs(s) < 45
      drop(x, y, z, born, 1.1 + Math.random() * 0.9, 6.5 + Math.random() * 2, 36 + Math.random() * 3,
        0.085 * (0.75 + 0.5 * Math.random()), 1.1, 2.2, near ? 1 : 0, 0.85 + 0.3 * Math.random())
      if (Math.abs(s) < 20) ions.push({ s, x, y, z, born, n: 0 })
      if (Math.abs(s) < 14 && kI < KICKS) {
        const th = Math.random() * 2 * Math.PI, c = Math.random() * 2 - 1, q = Math.sqrt(1 - c * c), rg = 0.25 + Math.random() * 0.45
        kPos.setXYZ(kI, x, y, z); kDir.setXYZ(kI, q * Math.cos(th) * rg, c * rg, q * Math.sin(th) * rg); kT0.setX(kI, born)
        kI++
      }
    }
    for (; kI < KICKS; kI++) kT0.setX(kI, 1e6)
    kPos.needsUpdate = kDir.needsUpdate = kT0.needsUpdate = true
    // the molecules each ion collects: the nearest ones, a few seconds apart
    const g = molGather.array
    g.fill(0)
    const wrap = (v, a) => { const b = BOX[a]; return ((((v - BOX_C[a] + b / 2) % b) + b) % b) - b / 2 + BOX_C[a] }
    for (let i = 0; i < MOLECULES; i++) {
      const ts0 = T_PASS + 3
      const px = wrap(molPos[i * 3] + molVel[i * 3] * ts0, 0), py = wrap(molPos[i * 3 + 1] + molVel[i * 3 + 1] * ts0, 1), pz = wrap(molPos[i * 3 + 2] + molVel[i * 3 + 2] * ts0, 2)
      const sm = px * HERO_DIR[0] + pz * HERO_DIR[2]
      if (Math.abs(sm) > 19) continue
      // the ion nearest along the track (they are in order of s)
      let lo = 0, hi = ions.length - 1
      while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (ions[mid].s < sm) lo = mid; else hi = mid }
      const ion = Math.abs(ions[lo].s - sm) < Math.abs(ions[hi].s - sm) ? ions[lo] : ions[hi]
      const dd = Math.hypot(px - ion.x, py - ion.y, pz - ion.z)
      if (dd > 1.7 || ion.n >= 12 || Math.random() < (dd / 1.7) ** 2 * 0.7) continue
      ion.n++
      g[i * 4] = ion.x; g[i * 4 + 1] = ion.y; g[i * 4 + 2] = ion.z
      g[i * 4 + 3] = ion.born + 0.6 + Math.random() * 5.2
    }
    molGather.needsUpdate = true
  }

  function reset() {
    t = 0; dropI = 0; scriptI = 0; nextAt = 25.6
    for (let i = 0; i < MAXD; i++) dT.array[i * 4] = 1e6
    hero()
    dirty = true
  }

  function fire(kind, x, z, th) {
    if (kind === 'alpha') alpha(x, z, th, t)
    else if (kind === 'electron') electron(x, z, th, t)
    else muon(x, z, th, t)
  }
  function spawn() {
    while (scriptI < SCRIPT.length && SCRIPT[scriptI].t <= t) {
      const e = SCRIPT[scriptI++]
      const r = e.r * cam.d, f = e.f * cam.d, th = e.th - AZ1
      const x = cam.tx + RX * r + FX * f, z = cam.tz + RZ * r + FZ * f
      if (e.kind === 'muon') muon(x, z, th, t, 290)
      else fire(e.kind, x, z, th)
    }
    while (nextAt <= t) {
      const q = Math.random()
      const kind = q < 0.46 ? 'electron' : q < 0.74 ? 'alpha' : 'muon'
      const r = (Math.random() * 2 - 1) * (kind === 'muon' ? 60 : 95), f = lerp(-50, 70, Math.random())
      fire(kind, TG1[0] + RX * r + FX * f, TG1[2] + RZ * r + FZ * f, Math.random() * 2 * Math.PI)
      nextAt += 0.35 + -Math.log(1 - Math.random()) / 0.95
    }
    if (dirty) {
      dPos.needsUpdate = dT.needsUpdate = dR.needsUpdate = dDir.needsUpdate = dX.needsUpdate = true
      dirty = false
    }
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
    // a narrower screen keeps the whole width in view
    camera.fov = camera.aspect >= 16 / 9 ? FOV : 2 * Math.atan(Math.tan((FOV / 2) * Math.PI / 180) * (16 / 9) / camera.aspect) * 180 / Math.PI
    camera.updateProjectionMatrix()
    uRes.value.set(w * dpr, h * dpr)
    uPx.value = (h * dpr / 2) / Math.tan((camera.fov / 2) * Math.PI / 180)
    const k = Math.max(1, (h * dpr) / 900)
    dropMat.uniforms.uMinPx.value = 1.4 * k
    streakMat.uniforms.uHalf.value = 1.5 * k
  }
  const ro = new ResizeObserver(resize)
  ro.observe(container)
  window.addEventListener('resize', resize)

  const lv = new THREE.Vector3()
  function frame() {
    camState(t, cam)
    const ce = Math.cos(cam.el)
    camera.position.set(cam.tx + cam.d * ce * Math.sin(cam.az), cam.ty + cam.d * Math.sin(cam.el), cam.tz + cam.d * ce * Math.cos(cam.az))
    camera.lookAt(cam.tx, cam.ty, cam.tz)
    camera.updateMatrixWorld()
    uT.value = t
    dropMat.uniforms.uLv.value.copy(lv.copy(LIGHT).transformDirection(camera.matrixWorldInverse))
    dropMat.uniforms.uFloor.value = 0.62 * sstep(7, 40, cam.d)
    molMat.uniforms.uFocus.value = cam.d
    molMat.uniforms.uFade.value = 1 - sstep(7, 22, cam.d)
    molecules.visible = cam.d < 22
    uMist.value = sstep(14, 110, cam.d)
    plate.visible = rain.visible = cam.d > 14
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
    frame()
  }
  function setRunning(on) {
    if (dead || on === running) return
    running = on
    cancelAnimationFrame(raf)
    if (on) { last = -1; resize(); raf = requestAnimationFrame(loop) }
  }
  function restart() { reset(); resize(); camState(0, cam); spawn(); frame() }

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
