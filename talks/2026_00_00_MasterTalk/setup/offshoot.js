import {
  Group, Points, ShaderMaterial, BufferGeometry, BufferAttribute, AdditiveBlending, Color,
  Mesh, PlaneGeometry, MeshBasicMaterial, TextureLoader, SRGBColorSpace, DoubleSide, Vector3,
} from 'three'
import { onStep, stepOf } from 'slidev-addon-stage'
import { POINT_GLSL, viewScale } from './view.js'
import { glint } from './sfx.js'

// The master deck's inventions under spine A (notes/master.md, 27 Oct): each one
// grows out of the part of the route whose problem forced it. Innoday's `strands`
// cut down to one strand between two points: grains flowing on an arc from `from`
// (the part: the VELO, CERN's store) to `to` (the product), where a slow cluster
// stands and the slide's StagePhoto place stands with the invention's picture.
// Prototype on two slides (one sparse, one dense) for the owner before it spreads.
//
//   { type: offshoot, name, pos, from: [x,y,z], to: [x,y,z], grains?: 1400, node?: 600,
//     nodeRadius?: 0.5, lift?: 0.3, speed?: 0.12, size?: 1, alpha?: 0.55, color?: '#cfe2ff',
//     photo?: { src, width: 4, at?: `to`, yaw?: 0, pitch?: 0, crop?: [x0, y0, x1, y1], edge?: true } }
//
// `photo`: the invention's picture as a sheet at the product, `width` units wide (its height
// from the image), facing `yaw`, fading with the strand: the slide's wide pose keeps the part,
// the strand and the picture in one frame (27 Oct review: a StagePhoto place hands over to a
// full-screen image on its slide, and the strand went out of frame).
// Step 0 hidden, 1 shown (a 1.5 s fade on the engine clock).
//
// (Act 5, 4 Dec) `photo2`: a second picture at the same end (PET and Timepix, one strand from the detectors);
// `photo.step` (default 1): the step from which the pictures show, so Act 5's first slide can show all six strands
// with their pictures still to come (step 1), each invention slide raising its own to 2. A picture arriving in the
// audience's window rings a soft glint (setup/sfx.js, on the stage's ctx.audio()) as it is two-thirds in.
const gauss = () => { let s = 0; for (let i = 0; i < 4; i++) s += Math.random(); return (s - 2) / 1.2 }
const VERT = /* glsl */ `
attribute float aSeed, aKind;          // 0 a grain on the way, 1 a grain of the end cluster
attribute vec3 aFrom, aEnd, aCtl, aOff;
uniform float uTime, uSpeed, uSize, uAlpha, uNodeR, uNodeA, uOn, uLow;
uniform vec3 uColor, uWhite;
varying vec3 vColor; varying float vAlpha;
float hash(float n) { return fract(sin(n * 12.9898 + 78.233) * 43758.5453); }
${POINT_GLSL}
void main() {
  vec3 p; float alpha; float size;
  if (aKind < 0.5) {
    float s = fract(aSeed * 7.31 + uSpeed * uTime);
    vec3 a = mix(aFrom, aCtl, s), b = mix(aCtl, aEnd, s);
    p = mix(a, b, s) + aOff * (0.35 + sin(s * 3.14159));
    alpha = uAlpha * smoothstep(0.0, 0.08, s) * (1.0 - smoothstep(0.88, 1.0, s));
    size = uSize * (0.7 + 0.7 * hash(aSeed * 13.0));
  } else {
    float w = uTime * (0.2 + 0.35 * hash(aSeed * 5.0));
    vec3 o = aOff * uNodeR;
    p = aEnd + vec3(cos(w) * o.x - sin(w) * o.z, o.y, sin(w) * o.x + cos(w) * o.z);
    alpha = uAlpha * uNodeA;
    size = uSize * (0.9 + 0.9 * hash(aSeed * 29.0));
  }
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float tw = 0.72 + 0.28 * sin(uTime * (1.1 + aSeed * 2.3) + aSeed * 40.0);
  float ps = uView * size * tw * (72.0 / max(-mv.z, 0.1));
  gl_PointSize = pointSize(ps, 48.0);
  vColor = mix(uColor, uWhite, 0.35 * hash(aSeed * 41.0) + (aKind > 0.5 ? 0.25 : 0.0));
  vAlpha = alpha * tw * uOn * coverage(ps);
  // (7 Dec) near its picture the strand fades out below 70 % of the frame's height (gone by 85 %): it ran to the bottom
  // edge through the lower third beside the number
  if (aKind < 0.5) vAlpha *= mix(1.0, smoothstep(-0.7, -0.4, gl_Position.y / gl_Position.w), uLow);
}`
const FRAG = /* glsl */ `
varying vec3 vColor; varying float vAlpha;
void main() {
  float d = length(gl_PointCoord - 0.5);
  float a = (1.0 - smoothstep(0.04, 0.5, d)) * vAlpha;
  gl_FragColor = vec4(pow(vColor * a, vec3(2.2)), 1.0);
}`

function buildOffshoot(o, ctx) {
  const per = Math.round(o.grains ?? 1400), node = Math.round(o.node ?? 600), N = per + node
  const f = o.from || [0, 0, 0], e = o.to || [0, 5, 5]
  const len = Math.hypot(e[0] - f[0], e[1] - f[1], e[2] - f[2])
  const c = [(f[0] + e[0]) / 2, (f[1] + e[1]) / 2 + (o.lift ?? 0.3) * len, (f[2] + e[2]) / 2]
  const seed = new Float32Array(N), kind = new Float32Array(N)
  const from = new Float32Array(N * 3), end = new Float32Array(N * 3), ctl = new Float32Array(N * 3), off = new Float32Array(N * 3)
  const spread = o.spread ?? 0.06
  for (let n = 0; n < N; n++) {
    seed[n] = Math.random(); kind[n] = n < per ? 0 : 1
    from.set(f, n * 3); end.set(e, n * 3); ctl.set(c, n * 3)
    if (n < per) off.set([gauss() * spread * len * 0.1, gauss() * spread * len * 0.1, gauss() * spread * len * 0.1], n * 3)
    else {
      const z = 2 * Math.random() - 1, ph = Math.random() * Math.PI * 2, q = Math.sqrt(1 - z * z), r = Math.cbrt(Math.random())
      off.set([r * q * Math.cos(ph), r * z * 0.8, r * q * Math.sin(ph)], n * 3)
    }
  }
  const geo = new BufferGeometry()
  geo.setAttribute('position', new BufferAttribute(end.slice(), 3))
  for (const [k, a, sz] of [['aSeed', seed, 1], ['aKind', kind, 1], ['aFrom', from, 3], ['aEnd', end, 3], ['aCtl', ctl, 3], ['aOff', off, 3]]) geo.setAttribute(k, new BufferAttribute(a, sz))
  const mat = new ShaderMaterial({
    vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, depthTest: false, blending: AdditiveBlending,
    uniforms: {
      uTime: { value: 0 }, uView: { value: 1 },
      uSpeed: { value: o.speed ?? 0.12 }, uSize: { value: o.size ?? 1 }, uAlpha: { value: o.alpha ?? 0.55 },
      uNodeR: { value: o.nodeRadius ?? 0.5 }, uNodeA: { value: o.nodeAlpha ?? 1.4 }, uLow: { value: 0 }, uOn: { value: (stepOf(o.name) ?? 0) >= 1 ? 1 : 0 },
      uColor: { value: new Color(o.color || '#cfe2ff').convertLinearToSRGB() }, uWhite: { value: new Color(1, 1, 1) },
    },
  })
  const pts = new Points(geo, mat); pts.frustumCulled = false
  pts.onBeforeRender = (r) => { mat.uniforms.uView.value = viewScale(r) }
  const g = new Group(); g.add(pts)
  g.position.set(o.pos?.[0] || 0, o.pos?.[1] || 0, o.pos?.[2] || 0)
  const sheets = []
  for (const ph of [o.photo, o.photo2]) {
    if (!ph?.src) continue
    let sheet = null
    const w = ph.width ?? 4
    const sm = new MeshBasicMaterial({ transparent: true, opacity: 0, side: DoubleSide, depthWrite: false, toneMapped: false })
    sheet = new Mesh(new PlaneGeometry(w, w * 9 / 16), sm)
    new TextureLoader().load(ctx.asset ? ctx.asset(ph.src) : ph.src, (tex) => {
      tex.colorSpace = SRGBColorSpace; sm.map = tex; sm.needsUpdate = true
      // `crop: [x0, y0, x1, y1]`, shares of the image from its top left: the part shown
      const [x0, y0, x1, y1] = ph.crop || [0, 0, 1, 1]
      tex.repeat.set(x1 - x0, y1 - y0); tex.offset.set(x0, 1 - y1)
      const im = tex.image; if (im?.width) sheet.scale.y = ((im.height * (y1 - y0)) / (im.width * (x1 - x0))) / (9 / 16)
    })
    const at = ph.at || e
    // (7 Dec) `pitch`: the sheet leans back that many degrees, facing a camera at that yaw and pitch square-on (Act 5's
    // arrivals look down onto each picture; seen from high above, every picture shows its face)
    sheet.position.set(at[0], at[1], at[2]); sheet.rotation.set((-(ph.pitch ?? 0) * Math.PI) / 180, ((ph.yaw ?? 0) * Math.PI) / 180, 0, 'YXZ')
    sheet.renderOrder = 2
    g.add(sheet); sheets.push({ sheet, alpha: ph.alpha ?? 0.92 })
    // a faint light-blue edge behind it, so a dark picture (a CRT page) reads as a sheet
    if (ph.edge !== false) {
      const em = new MeshBasicMaterial({ color: new Color('#9cc4ff'), transparent: true, opacity: 0, side: DoubleSide, depthWrite: false, blending: AdditiveBlending })
      const edge = new Mesh(new PlaneGeometry(w * 1.05, w * 9 / 16 * 1.08), em)
      edge.position.z = -0.04; sheet.add(edge); sheet.userData.edge = edge
    }
  }
  const pstep = o.photo?.step ?? 1
  let goal = mat.uniforms.uOn.value, last = null, pOn = (stepOf(o.name) ?? 0) >= pstep ? 1 : 0, pGoal = pOn, rang = pOn > 0
  const off_ = onStep(o.name, (k) => { goal = (k ?? 0) >= 1 ? 1 : 0; pGoal = (k ?? 0) >= pstep ? 1 : 0 })
  let last0 = null
  // (7 Dec) `uLow` 1 with the camera within 12 units of the strand's end (an invention's own slide), 0 beyond 20 (the ring's views)
  const endW = new Vector3(), lowNear = o.lowNear ?? 12, lowFar = o.lowFar ?? 20
  return {
    group: g, labels: [],
    // busy while it fades in or out (the flow itself never stops, as Innoday's strands)
    api: { busy: () => Math.abs(goal - mat.uniforms.uOn.value) > 0.01 || Math.abs(pGoal - pOn) > 0.01 },
    update(t, camPos) {
      const u = mat.uniforms
      if (camPos) {
        endW.set(e[0], e[1], e[2]); g.localToWorld(endW)
        const d = camPos.distanceTo(endW), k = Math.min(1, Math.max(0, (lowFar - d) / (lowFar - lowNear)))
        u.uLow.value = k * k * (3 - 2 * k)
      }
      if (last != null) u.uOn.value += Math.sign(goal - u.uOn.value) * Math.min(Math.abs(goal - u.uOn.value), (t - last) / 1.5)
      last = t; u.uTime.value = t
      pts.visible = u.uOn.value > 0.002 || goal > 0
      if (last0 != null) pOn += Math.sign(pGoal - pOn) * Math.min(Math.abs(pGoal - pOn), (t - last0) / 1.5)
      last0 = t
      if (pGoal > 0 && pOn > 0.66 && !rang) { rang = true; if (o.glint !== false) glint(o.glint ?? 0.12) }
      if (pGoal === 0 && pOn < 0.05) rang = false
      const show = Math.min(u.uOn.value, pOn)
      for (const { sheet, alpha } of sheets) { sheet.material.opacity = show * alpha; sheet.visible = show > 0.002; const ed = sheet.userData.edge; if (ed) ed.material.opacity = show * 0.22 }
    },
    dispose() { off_(); geo.dispose(); mat.dispose(); for (const { sheet } of sheets) { sheet.geometry.dispose(); sheet.material.map?.dispose(); sheet.material.dispose() } },
  }
}

export function installOffshoot(registerBuilder) {
  registerBuilder('offshoot', buildOffshoot, { fields: ['pos', 'name'] })
}

// ---- ring (Act 5, 4 Dec) ----------------------------------------------------------------------------------------
// The LHC the inventions leave from: a ring of grains streaming both ways round, two bright bunches meeting twice a
// lap (the engine's `collider` drawn the same way, cut down), on the steps bus so it draws nothing off Act 5 (the
// engine's collider has no step, and would light its grains on every slide, slide 3's budget among them).
//   { type: ring-grains, name, pos, radius: 7, grains?: 24000 (the total), lap?: 8, width?: 0.16, size?: 1.2,
//     alpha?: 0.6, color?: '#9cc4ff' }     step 0 hidden, 1 shown (a 1.5 s fade)
const RING_VERT = /* glsl */ `
attribute float aSeed, aDir, aKind;     // aKind 0 the stream, 1 a bunch
attribute vec3 aOff;
uniform float uTime, uR, uLap, uSize, uAlpha, uOn;
uniform vec3 uColor, uWhite;
varying vec3 vColor; varying float vAlpha;
float hash(float n) { return fract(sin(n * 12.9898 + 78.233) * 43758.5453); }
${POINT_GLSL}
void main() {
  float w = 6.2831853 / uLap;
  float a = aKind < 0.5 ? aSeed * 6.2831853 + aDir * uTime * w * (0.35 + 0.3 * hash(aSeed * 3.0)) : aDir * uTime * w + aOff.x * 0.6;
  float r = uR + aOff.y;
  vec3 p = vec3(cos(a) * r, aOff.z, sin(a) * r);
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float tw = 0.75 + 0.25 * sin(uTime * (1.3 + aSeed * 2.0) + aSeed * 50.0);
  float size = uSize * (aKind > 0.5 ? 1.5 : (0.7 + 0.6 * hash(aSeed * 17.0)));
  float ps = uView * size * tw * (72.0 / max(-mv.z, 0.1));
  gl_PointSize = pointSize(ps, 40.0);
  vColor = mix(uColor, uWhite, aKind > 0.5 ? 0.7 : 0.25 * hash(aSeed * 41.0));
  vAlpha = uAlpha * (aKind > 0.5 ? 1.6 : 1.0) * tw * uOn * coverage(ps);
}`
function buildRing(o, ctx) {
  const N = Math.round(o.grains ?? 24000), nb = Math.min(1200, Math.round(N * 0.05)), wdt = o.width ?? 0.16
  const seed = new Float32Array(N), dir = new Float32Array(N), kind = new Float32Array(N), off = new Float32Array(N * 3)
  for (let n = 0; n < N; n++) {
    seed[n] = Math.random(); dir[n] = n % 2 ? 1 : -1; kind[n] = n < nb ? 1 : 0
    off.set([n < nb ? gauss() * 0.4 : 0, gauss() * wdt, gauss() * wdt * 0.6], n * 3)
  }
  const geo = new BufferGeometry()
  geo.setAttribute('position', new BufferAttribute(new Float32Array(N * 3), 3))
  for (const [k, arr, sz] of [['aSeed', seed, 1], ['aDir', dir, 1], ['aKind', kind, 1], ['aOff', off, 3]]) geo.setAttribute(k, new BufferAttribute(arr, sz))
  const mat = new ShaderMaterial({
    vertexShader: RING_VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, depthTest: false, blending: AdditiveBlending,
    uniforms: {
      uTime: { value: 0 }, uView: { value: 1 }, uR: { value: o.radius ?? 7 }, uLap: { value: o.lap ?? 8 },
      uSize: { value: o.size ?? 1.2 }, uAlpha: { value: o.alpha ?? 0.6 }, uOn: { value: (stepOf(o.name) ?? 0) >= 1 ? 1 : 0 },
      uColor: { value: new Color(o.color || '#9cc4ff').convertLinearToSRGB() }, uWhite: { value: new Color(1, 1, 1) },
    },
  })
  const pts = new Points(geo, mat); pts.frustumCulled = false
  pts.onBeforeRender = (r) => { mat.uniforms.uView.value = viewScale(r) }
  const g = new Group(); g.add(pts); g.position.set(o.pos?.[0] || 0, o.pos?.[1] || 0, o.pos?.[2] || 0)
  let goal = mat.uniforms.uOn.value, last = null
  const off_ = onStep(o.name, (k) => { goal = (k ?? 0) >= 1 ? 1 : 0 })
  return {
    group: g, labels: [],
    api: { busy: () => Math.abs(goal - mat.uniforms.uOn.value) > 0.01 },
    update(t) {
      const u = mat.uniforms
      if (last != null) u.uOn.value += Math.sign(goal - u.uOn.value) * Math.min(Math.abs(goal - u.uOn.value), (t - last) / 1.5)
      last = t; u.uTime.value = t; pts.visible = u.uOn.value > 0.002 || goal > 0
    },
    dispose() { off_(); geo.dispose(); mat.dispose() },
  }
}
export function installRing(registerBuilder) {
  registerBuilder('ring-grains', buildRing, { fields: ['pos', 'name'] })
}
