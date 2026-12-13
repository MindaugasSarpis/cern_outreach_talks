// Lifted 2026-12-07 from talks/2026_00_00_MasterTalk/setup/globe.js @ 9ea9c10 (LPPM: the talk's own copy; the original stays MasterTalk's).
// LPPM additions, 8 Dec 2026 (the owner: "show the globe (with Lithuanian contour very bright) a bit more detailed than now and
// rotating", then the projects): every change is marked "LPPM".
//   outline?: 'data/lithuania-lonlat.json' (a lon/lat ring), outlineGain?: 1.6, outlineSpacing?: 0.04 (deg): kind 5, the ring bright;
//   step 2: the spin eases to a stop at `focusLon` (deg, the centre's longitude) over 2.5 s and the `arcs` draw from `from`;
//   arcs?: [{ to: [lon, lat], lift?: 0.16, dash?: false, delay?: 0 }], from?: [lon, lat] (Vilnius), arcGrains?: 700;
//   (13 Dec) the data's `scale` (10, or 100 for bake/globe_hires.py's hundredths), coastJitter?: 0.0025 (unit sphere), landJitter?: 1.6 (deg), landPer?: 2;
//   back at step 1 the spin goes on from where it stopped.
//   instKnot?: 1, instCore?: 1, instAlpha?: 1, vilGlow?: 1: the institutes' knot radius, core size, brightness, Vilnius' extra size
//   (the owner, 8 Dec: "point where LHCb institutes are more resolved": a tight knot and a small bright core each).
// MasterTalk Act 3, beat 3.5 (4 Dec 2026, notes/storyboard-v2.md): a globe of LHCb's institutes in grains, Vilnius lit last
// and brightest. Copied from Innoday's setup/globe.js (talks/2026_10_23_Innoday, df30e62, 22 Oct 2026: "Photo -> globe of
// institutes"; Tokyo's later copy adds a tour, a strand and a pentaquark, none needed here) with its data
// public/data/globe.json (Natural Earth 1:50m coastlines and 1:110m land, public domain; LHCb's institutes from CERN's
// Greybook, 21 Oct 2026: 111 institutes at 92 places in 28 countries). Changed here:
//   - no photo: <CollabGlobe> and its photo's grains are not used, so the sequence starts from nothing (T below) and the
//     data loads when the world builds (Innoday waited for its `places` latch, a cover's);
//   - its steps come from the kit's bus (`stepper(name)`): 0 hidden, 1 the globe forms (its body and coasts 0.2-1.4 s,
//     the institutes in a random order over 2 s from 1.0 s, Vilnius last); a jump to step 1 forms it too, from nothing;
//   - `spin` 0.3 deg/s here (the deck's), so Vilnius stays in view for the slide; coast spacing from `spacing`.
//   { type: collab-globe, name: 'globe', pos, src?: 'data/globe.json', radius?: 3.8, tilt?: 26, roll?: -8, lon?: 30,
//     spin?: 1.5, size?: 0.5, coast?: 1, land?: 0.24, ocean?: 0.06, color?: '#9cc4ff', hot?: '#dfe8ff', lit?: '#ffffff',
//     spacing?: 0.3, delay?: 0 (world s from the step to the forming) }
// To lift into the engine (talk CLAUDE.md): the kit has no globe; Innoday, Tokyo and this talk each hold a copy.
import { BufferGeometry, BufferAttribute, Points, Group, Color, Vector3, Matrix3, Matrix4, ShaderMaterial, AdditiveBlending } from 'three'
import { POINT_GLSL, viewScale } from './view.js'
import { stepper } from 'slidev-addon-stage'

// the sequence, world seconds from start(): the photo holds, dissolves, its grains fly
export const T = {
  hold: 0,         // (Innoday: the photo held 1.2 s; none here)
  dissolve: 1,
  morph: 0,
  fly: 1,
  globe: 0.2,      // the globe's own grains come in (1.2 s)
  inst: 1.0,       // … its institutes light, one after another (over 2 s, each 0.8 s), Vilnius last
  fade: 0,
  nums: 1.0,
  end: 4.4,        // settled
}

// the live builder, for <CollabGlobe>; `pending` keeps the world busy from the slide's arrival
// until the component has started the sequence (or given up)
export const collab = { inst: null, pending: false }

const lin = (hex) => { const c = new Color(hex); return [c.r, c.g, c.b] }
const D2R = Math.PI / 180
const dir = (lon, lat) => { const a = lon * D2R, b = lat * D2R; return [Math.cos(b) * Math.sin(a), Math.sin(b), Math.cos(b) * Math.cos(a)] }

const COMMON = /* glsl */ `
uniform float uTime;
${POINT_GLSL}
float hash(float n) { return fract(sin(n * 12.9898 + 78.233) * 43758.5453); }
`
const FRAG = /* glsl */ `
varying vec3 vColor; varying float vAlpha;
void main() {
  float d = length(gl_PointCoord - 0.5);
  float a = (1.0 - smoothstep(0.05, 0.5, d)) * vAlpha;
  gl_FragColor = vec4(pow(vColor * a, vec3(2.2)), 1.0);
}`

// ---- the globe ---------------------------------------------------------------------
// kind 0 coast, 1 land, 2 ocean (the sphere's body, its rim brighter), 3 an institute's knot,
// 4 its core (aW: institutes there; aV: 1 Vilnius)
const GLOBE_VERT = COMMON + /* glsl */ `
attribute float aKind, aSeed, aStart, aW, aV;
attribute vec3 aOff;
uniform mat3 uRot;
uniform float uR, uShow, uInstT, uFar, uSize, uCoast, uLand, uOcean, uOutline, uVil, uInstA, uCore, uKnotA;   // LPPM: uOutline, uVil, uInstA, uCore, uKnotA
uniform vec3 uColor, uHot, uLit;
varying vec3 vColor; varying float vAlpha;
void hide() { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 1.0; vColor = vec3(0.0); vAlpha = 0.0; }
void main() {
  if (uFar < 0.002) { hide(); return; }
  vec3 n = uRot * position;
  vec3 c = (modelMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
  float f = dot(n, normalize(cameraPosition - c));
  float front = mix(0.07, 1.0, smoothstep(-0.18, 0.12, f));
  float k = aKind, a = 0.0, s = uSize;
  vec3 p = n * uR, col = uColor;
  if (k > 4.5) { a = uOutline * uShow * front; p *= 1.006; s *= 0.8; col = uLit; }   // LPPM: Lithuania's ring, bright and crisp (small grains: a dense pile blooms)
  else if (k < 0.5) { a = uCoast * uShow * front; p *= 1.003; }
  else if (k < 1.5) { a = uLand * uShow * front * (0.6 + 0.8 * hash(aSeed * 3.0)); s *= 0.9; }
  else if (k < 2.5) {
    float rim = pow(1.0 - abs(f), 3.0);
    a = uOcean * uShow * (0.3 + 2.2 * rim) * (f > 0.0 ? 1.0 : 0.35); p *= 0.996; s *= 0.8;
    col = mix(uColor, uHot, 0.3);
  } else {
    float e = smoothstep(aStart, aStart + 0.8, uInstT);
    if (e <= 0.0) { hide(); return; }
    float vil = aV;
    if (k < 3.5) {
      p = n * uR * 1.008 + uRot * aOff * uR;
      a = (0.6 + 0.3 * vil) * e * front * uInstA * uKnotA; s *= 0.95 + 0.35 * vil * uVil;   // LPPM: uInstA, uVil, uKnotA (the knot's glow)
      col = mix(uHot, uLit, 0.4 + 0.6 * vil);
    } else {
      p = n * uR * 1.012;
      a = (0.85 + 0.15 * vil) * e * front * uInstA; s *= (2.8 + 0.4 * sqrt(aW)) * (1.0 + 0.6 * vil * uVil) * uCore;   // LPPM: uInstA, uVil, uCore (a smaller, sharper core)
      col = uLit;
    }
  }
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float tw = 0.86 + 0.14 * sin(uTime * (0.6 + aSeed * 1.2) + aSeed * 40.0);
  float ps = uView * s * tw * (72.0 / max(-mv.z, 0.1));
  gl_PointSize = pointSize(ps, 14.0);
  vColor = col;
  vAlpha = a * uFar * coverage(ps) * smoothstep(1.5, 4.0, -mv.z);
}`

// ---- the photo's grains: from the picture to the globe -------------------------------
const PHOTO_VERT = COMMON + /* glsl */ `
attribute vec3 aColor, aDir;
attribute float aSize, aSeed, aOrder, aInst;
uniform mat3 uRot;
uniform float uR, uReveal, uMorph, uFade, uGain, uDense;
uniform vec3 uColor, uLit;
varying vec3 vColor; varying float vAlpha;
void main() {
  vec3 tgt = uRot * aDir * uR * (1.006 + 0.01 * aInst);
  float k = clamp((uMorph - 0.45 * aOrder - 0.1 * aSeed) / 0.45, 0.0, 1.0);
  k = k * k * (3.0 - 2.0 * k);
  // an arc out round the globe: the bend away from its middle, a little up
  vec3 mid = 0.5 * (position + tgt);
  float L = length(position - tgt);
  vec3 ctl = mid + normalize(mid + vec3(0.0, 0.35 * uR, 0.0)) * L * 0.28;
  vec3 p = mix(mix(position, ctl, k), mix(ctl, tgt, k), k);
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float tw = 0.8 + 0.2 * sin(uTime * (0.8 + aSeed * 1.9) + aSeed * 40.0);
  float r = clamp(uReveal * 1.35 - aSeed * 0.35, 0.0, 1.0);
  // landed, a grain on the far side dims as the globe's own grains do
  vec3 c = (modelMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
  float f = dot(normalize(uRot * aDir), normalize(cameraPosition - c));
  float back = mix(1.0, mix(0.07, 1.0, smoothstep(-0.18, 0.12, f)), k);
  float ps = uView * aSize * mix(1.0, 0.75, k) * (72.0 / max(-mv.z, 0.1));
  gl_PointSize = pointSize(ps, 14.0);   // capped small: the grains nearest the camera are the fill-rate
  vColor = mix(aColor * uGain, aInst > 0.5 ? uLit : uColor, smoothstep(0.25, 1.0, k));
  vAlpha = r * tw * coverage(ps) * smoothstep(0.5, 2.0, -mv.z) * uFade * mix(1.0, uDense * (1.0 - 0.6 * aInst), k) * back;
}`

// LPPM: the projects' arcs from Vilnius, drawn on at step 2; a packet of light runs out along each
const ARC_VERT = COMMON + /* glsl */ `
attribute float aT, aSeed, aDelay, aArc;
uniform mat3 uRot;
uniform float uR, uArcT, uFar, uSize;
uniform vec3 uLit;
varying vec3 vColor; varying float vAlpha;
void main() {
  float e = clamp((uArcT - aDelay) / 1.4, 0.0, 1.0);
  if (aT > e || uArcT < 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 1.0; vColor = vec3(0.0); vAlpha = 0.0; return; }
  vec3 p = uRot * position * uR;
  vec3 c = (modelMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
  float f = dot(normalize(uRot * position), normalize(cameraPosition - c));
  float front = mix(0.15, 1.0, smoothstep(-0.25, 0.1, f));
  float head = fract(uTime * 0.3 + aArc * 0.37);
  float pk = exp(-pow((aT - head) / 0.035, 2.0));
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float ps = uView * uSize * (1.0 + 0.6 * pk) * (72.0 / max(-mv.z, 0.1));
  gl_PointSize = pointSize(ps, 14.0);
  vColor = uLit;
  vAlpha = (0.5 + 0.8 * pk) * front * uFar * coverage(ps) * smoothstep(1.5, 4.0, -mv.z) * mix(1.0, 0.45, smoothstep(0.85, 1.0, aT));   // LPPM: dimmer, and dimmer still at the far end, where arcs meet
}`

function buildGlobe(o, ctx) {
  const g = new Group()
  const P = o.pos || [0, 0, 0]
  g.position.set(P[0] || 0, P[1] || 0, P[2] || 0)
  const R = o.radius ?? 3.8
  const tier = Math.min(3, ctx.tier ?? 0)
  const f = [1, 0.8, 0.55, 0.4][tier]
  const uRot = { value: new Matrix3() }
  const common = { uTime: { value: 0 }, uView: { value: 1 }, uRot, uR: { value: R } }
  const color = lin(o.color || '#9cc4ff'), hot = lin(o.hot || '#dfe8ff'), litc = lin(o.lit || '#ffffff')
  const mat = new ShaderMaterial({
    vertexShader: GLOBE_VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, depthTest: false, blending: AdditiveBlending,
    uniforms: {
      ...common, uShow: { value: 1 }, uInstT: { value: 1e4 }, uFar: { value: 1 }, uSize: { value: o.size ?? 0.5 },
      uCoast: { value: o.coast ?? 1.0 }, uLand: { value: o.land ?? 0.24 }, uOcean: { value: o.ocean ?? 0.06 }, uOutline: { value: o.outlineGain ?? 1.6 }, uVil: { value: o.vilGlow ?? 1 }, uInstA: { value: o.instAlpha ?? 1 }, uCore: { value: o.instCore ?? 1 }, uKnotA: { value: o.knotAlpha ?? 1 },
      uColor: { value: new Vector3(...color) }, uHot: { value: new Vector3(...hot) }, uLit: { value: new Vector3(...litc) },
    },
  })
  const u = mat.uniforms
  let pts = null, photo = null, alive = true, loaded = false, data = null, targets = null, inst = []
  let arcs = null, arcMat = null, mode = 1, cNow = null, fFrom = 0, fT = 0, arcT0 = null   // LPPM
  let resolveReady
  const ready = new Promise((r) => { resolveReady = r })

  // the turn: the centre's longitude C(t) = lon - spin (t - tRef), tRef the moment the globe has
  // formed (or its first frame, when nothing started it)
  const tilt = (o.tilt ?? 26) * D2R, roll = (o.roll ?? -8) * D2R, lon0 = o.lon ?? 30, spin = o.spin ?? 1.5
  const m4 = new Matrix4(), mA = new Matrix4(), mB = new Matrix4()
  const rotAt = (C, out) => {
    m4.makeRotationZ(roll).multiply(mA.makeRotationX(tilt)).multiply(mB.makeRotationY(-C * D2R))
    return out.setFromMatrix4(m4)
  }

  let outline = null   // LPPM
  const asset = (src) => ctx.asset('/' + String(src).replace(/^\//, ''))
  const outlineReady = o.outline ? fetch(asset(o.outline)).then((r) => r.json()).then((d) => { outline = d.ring }).catch((e) => console.warn('stage: globe outline failed', e)) : Promise.resolve()
  const offLatch = ((go) => { go(); return () => {} })(() => {
    outlineReady.then(() => fetch(asset(o.src || 'data/globe.json')))
      .then((r) => { if (!r.ok) throw new Error(r.status + ' ' + o.src); return r.json() })
      .then((d) => {
        if (!alive) return
        data = d
        const out = { pos: [], kind: [], seed: [], start: [], w: [], v: [], off: [] }
        const push = (p, kind, start = 0, w = 0, v = 0, off = [0, 0, 0]) => {
          out.pos.push(...p); out.kind.push(kind); out.seed.push(Math.random()); out.start.push(start); out.w.push(w); out.v.push(v); out.off.push(...off)
        }
        targets = []
        // coastlines: grains along each line, about every `spacing` degrees of arc
        const sp = (o.spacing ?? 0.3) / f   // MasterTalk: the deck sets 0.2
        const cs = d.scale || 10, cj = o.coastJitter ?? 0.0025   // LPPM 13 Dec: hundredths of a degree (scale 100), a finer jitter (the owner: "UK better resolved")
        for (const l of d.coast) {
          for (let i = 2; i < l.length; i += 2) {
            const a = dir(l[i - 2] / cs, l[i - 1] / cs), b = dir(l[i] / cs, l[i + 1] / cs)
            const ang = Math.acos(Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2])) / D2R
            let n = ang / sp; n = Math.floor(n) + (Math.random() < n % 1 ? 1 : 0)
            for (let k = 0; k < n; k++) {
              const t = Math.random(), j = cj
              const q = [a[0] + (b[0] - a[0]) * t + (Math.random() - 0.5) * j, a[1] + (b[1] - a[1]) * t + (Math.random() - 0.5) * j, a[2] + (b[2] - a[2]) * t + (Math.random() - 0.5) * j]
              const L = Math.hypot(...q); q[0] /= L; q[1] /= L; q[2] /= L
              push(q, 0); targets.push(q)
            }
          }
        }
        // the land's faint fill
        const per = Math.max(1, Math.round((o.landPer ?? 2) * f)), lj = o.landJitter ?? 1.6   // LPPM 13 Dec: landPer, landJitter (the baked points already sit on land)
        for (let i = 0; i < d.land.length; i += 2) {
          for (let k = 0; k < per; k++) {
            const q = dir(d.land[i] / cs + (Math.random() - 0.5) * lj, d.land[i + 1] / cs + (Math.random() - 0.5) * lj)
            push(q, 1); if (k === 0 && Math.random() < 0.5) targets.push(q)
          }
        }
        // the sphere's body: a Fibonacci lattice
        const NO = Math.round(6000 * f), ga = Math.PI * (3 - Math.sqrt(5))
        for (let i = 0; i < NO; i++) {
          const y = 1 - (2 * (i + 0.5)) / NO, r = Math.sqrt(1 - y * y), th = ga * i
          push([r * Math.sin(th), y, r * Math.cos(th)], 2)
        }
        // the institutes: Vilnius last; the others in a random order over 2 s
        inst = d.inst.map((p) => ({ d: dir(p.p[0] / 100, p.p[1] / 100), n: p.n || 1, v: p.v ? 1 : 0 }))
        const order = inst.map((_, i) => i).sort(() => Math.random() - 0.5)
        order.forEach((i, k) => { inst[i].start = inst[i].v ? 2.0 : 1.8 * k / Math.max(1, order.length - 1) })
        const KN = Math.round(48 * f)
        for (const p of inst) {
          const rr = 0.012 * (o.instKnot ?? 1) * Math.sqrt(p.n) * (p.v ? 1.6 : 1)   // LPPM: instKnot, a tighter knot
          for (let k = 0; k < KN; k++) {
            const z = 2 * Math.random() - 1, ph = Math.random() * Math.PI * 2, q = Math.sqrt(1 - z * z), r = rr * Math.cbrt(Math.random())
            push(p.d, 3, p.start, p.n, p.v, [r * q * Math.cos(ph), r * z, r * q * Math.sin(ph)])
          }
          push(p.d, 4, p.start, p.n, p.v)
        }
        // LPPM: Lithuania's ring, grains every `outlineSpacing` degrees of arc (kind 5)
        if (outline) {
          const r = outline, osp = o.outlineSpacing ?? 0.04
          for (let i = 2; i <= r.length; i += 2) {
            const j = i % r.length
            const a = dir(r[i - 2], r[i - 1]), b = dir(r[j], r[j + 1])
            const ang = Math.acos(Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2])) / D2R
            const n = Math.max(1, Math.round(ang / osp))
            for (let k = 0; k < n; k++) {
              const t = k / n, q = [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]
              const L = Math.hypot(...q); push([q[0] / L, q[1] / L, q[2] / L], 5)
            }
          }
        }
        const geo = new BufferGeometry()
        const F = (a) => new Float32Array(a)
        geo.setAttribute('position', new BufferAttribute(F(out.pos), 3))
        for (const [k, a, n] of [['aKind', out.kind, 1], ['aSeed', out.seed, 1], ['aStart', out.start, 1], ['aW', out.w, 1], ['aV', out.v, 1], ['aOff', out.off, 3]]) geo.setAttribute(k, new BufferAttribute(F(a), n))
        pts = new Points(geo, mat); pts.frustumCulled = false; pts.renderOrder = 10
        pts.onBeforeRender = (r) => { u.uView.value = viewScale(r) }
        g.add(pts)
        // LPPM: the arcs (great circles from `from`, lifted toward their middle; a dashed arc skips every other stretch)
        if (o.arcs?.length) {
          const A = dir(...(o.from || [25.28, 54.69])), N = o.arcGrains ?? 700
          const ap = [], at = [], as = [], ad = [], ai = []
          o.arcs.forEach((arc, idx) => {
            const B = dir(...arc.to), om = Math.acos(Math.min(1, A[0] * B[0] + A[1] * B[1] + A[2] * B[2])), so = Math.sin(om) || 1
            for (let k = 0; k < N; k++) {
              const t = k / (N - 1)
              if (arc.dash && Math.floor(t * 24) % 2 === 1) continue
              const wa = Math.sin((1 - t) * om) / so, wb = Math.sin(t * om) / so
              const q = [A[0] * wa + B[0] * wb, A[1] * wa + B[1] * wb, A[2] * wa + B[2] * wb]
              const h = 1.006 + (arc.lift ?? 0.16) * Math.sin(Math.PI * t), j = 0.004
              ap.push(q[0] * h + (Math.random() - 0.5) * j, q[1] * h + (Math.random() - 0.5) * j, q[2] * h + (Math.random() - 0.5) * j)
              at.push(t); as.push(Math.random()); ad.push(arc.delay ?? idx * 0.5); ai.push(idx)
            }
          })
          const ag = new BufferGeometry()
          ag.setAttribute('position', new BufferAttribute(new Float32Array(ap), 3))
          for (const [k, a] of [['aT', at], ['aSeed', as], ['aDelay', ad], ['aArc', ai]]) ag.setAttribute(k, new BufferAttribute(new Float32Array(a), 1))
          arcMat = new ShaderMaterial({
            vertexShader: ARC_VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, depthTest: false, blending: AdditiveBlending,
            uniforms: { ...common, uArcT: { value: -1 }, uFar: u.uFar, uSize: { value: o.arcSize ?? 0.55 }, uLit: { value: new Vector3(...litc) } },
          })
          arcs = new Points(ag, arcMat); arcs.frustumCulled = false; arcs.renderOrder = 12
          arcs.onBeforeRender = (r) => { u.uView.value = viewScale(r) }
          g.add(arcs)
        }
        loaded = true
        resolveReady(true)
      })
      .catch((e) => { loaded = true; resolveReady(false); console.warn('stage: globe failed', e) })
  })

  // ---- the sequence ----------------------------------------------------------------
  let now = 0, last = null, t0 = null, startReq = false, skip = 0, tRef = null, done = true
  const steps = stepper(o.name || 'globe')   // MasterTalk: 0 hidden, 1 forms (from nothing on any arrival)
  let shown = false
  const el = () => (t0 == null ? -1 : now - t0)
  const wp = new Vector3()
  const self = {
    ready, R,
    center: () => g.getWorldPosition(new Vector3()),
    elapsed: () => (startReq ? 0 : el()),
    // the photo's grains: `s` the sample (uv, col, lum, n), `pos` their world places along their
    // pixels' rays, `cam` the camera's world position (the globe's facing side at landing)
    prime(s, pos, cam, { gain = 1.25, size = 0.5, dense = 0.5, share = 0.22 } = {}) {
      if (!loaded || !targets) return false
      const c = self.center()
      const n = s.n
      const local = new Float32Array(n * 3)
      for (let i = 0; i < n; i++) { local[i * 3] = pos[i * 3] - c.x; local[i * 3 + 1] = pos[i * 3 + 1] - c.y; local[i * 3 + 2] = pos[i * 3 + 2] - c.z }
      // targets on the side that faces the camera when the grains land
      const M = rotAt(lon0 - spin * (T.morph + T.fly * 0.75 - (T.globe + 1.2)), new Matrix3())
      const toCam = new Vector3().subVectors(cam, c).normalize()
      const v = new Vector3()
      const facing = (q) => v.set(q[0], q[1], q[2]).applyMatrix3(M).dot(toCam)
      const front = targets.filter((q) => facing(q) > 0.15)
      const frontInst = inst.filter((p) => facing(p.d) > 0.05)
      const wsum = frontInst.reduce((a, p) => a + Math.sqrt(p.n), 0)
      const pickInst = () => { let r = Math.random() * wsum; for (const p of frontInst) { r -= Math.sqrt(p.n); if (r <= 0) return p } return frontInst[frontInst.length - 1] }
      const dirs = new Float32Array(n * 3), isInst = new Float32Array(n), ord = new Float32Array(n), sz = new Float32Array(n), sd = new Float32Array(n)
      for (let i = 0; i < n; i++) {
        let q
        if (frontInst.length && Math.random() < share) {
          const p = pickInst(); isInst[i] = 1
          const z = 2 * Math.random() - 1, ph = Math.random() * Math.PI * 2, qq = Math.sqrt(1 - z * z), r = 0.02 * Math.sqrt(p.n) * Math.cbrt(Math.random())
          q = [p.d[0] + r * qq * Math.cos(ph), p.d[1] + r * z, p.d[2] + r * qq * Math.sin(ph)]
        } else q = front.length ? front[(Math.random() * front.length) | 0] : targets[(Math.random() * targets.length) | 0]
        dirs[i * 3] = q[0]; dirs[i * 3 + 1] = q[1]; dirs[i * 3 + 2] = q[2]
        // the picture's lower half (the people) sets out first, from the middle out
        const ux = s.uv[i * 2] - 0.5, uy = s.uv[i * 2 + 1]
        ord[i] = Math.min(1, Math.max(0, 0.55 * (1 - uy) + 0.45 * Math.abs(ux) * 2 + 0.1 * Math.random()))
        sd[i] = Math.random()
        sz[i] = size * (0.6 + 0.8 * Math.random()) * (0.8 + 0.6 * s.lum[i])
      }
      if (photo && photo.geometry.getAttribute('position').count !== n) { g.remove(photo); photo.geometry.dispose(); photo.material.dispose(); photo = null }
      if (!photo) {
        const geo = new BufferGeometry()
        geo.setAttribute('position', new BufferAttribute(local, 3))
        geo.setAttribute('aColor', new BufferAttribute(s.col, 3))
        for (const [k, a, m] of [['aDir', dirs, 3], ['aInst', isInst, 1], ['aOrder', ord, 1], ['aSize', sz, 1], ['aSeed', sd, 1]]) geo.setAttribute(k, new BufferAttribute(a, m))
        const pm = new ShaderMaterial({
          vertexShader: PHOTO_VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, depthTest: false, blending: AdditiveBlending,
          uniforms: {
            ...common, uReveal: { value: 0 }, uMorph: { value: 0 }, uFade: { value: 1 }, uGain: { value: gain }, uDense: { value: dense },
            uColor: { value: new Vector3(...color) }, uLit: { value: new Vector3(...litc) },
          },
        })
        photo = new Points(geo, pm); photo.frustumCulled = false; photo.renderOrder = 11
        photo.onBeforeRender = (r) => { u.uView.value = viewScale(r) }
        g.add(photo)
      } else {
        const ga = photo.geometry
        for (const [k, a] of [['position', local], ['aColor', s.col], ['aDir', dirs], ['aInst', isInst], ['aOrder', ord], ['aSize', sz], ['aSeed', sd]]) { const at = ga.getAttribute(k); at.array.set(a); at.needsUpdate = true }
      }
      const pu = photo.material.uniforms
      pu.uReveal.value = 0; pu.uMorph.value = 0; pu.uFade.value = 1
      photo.visible = true
      // the globe stands hidden until the grains make it
      u.uShow.value = 0; u.uInstT.value = -1
      done = false
      return true
    },
    // `from`: world seconds of the sequence already behind (the photo held for its click)
    start(from = 0) { startReq = true; skip = from; done = false },
    // left mid-way, or nothing to dissolve: the globe whole at once
    finish() {
      startReq = false
      if (t0 != null && !done) tRef = now - (el() - (T.hold + T.globe + 1.2))
      t0 = null; done = true
      u.uShow.value = 1; u.uInstT.value = 1e4
      if (photo) photo.visible = false
    },
  }
  collab.inst = self

  return {
    group: g, labels: [],
    api: { busy: () => (shown && !loaded) || startReq || (!done && t0 != null && el() < T.hold + T.end) || (collab.pending && !loaded) },
    update(t, cam) {
      const dt = last == null ? 0 : Math.max(0, t - last); last = t; now = t
      u.uTime.value = t
      if (tRef == null) tRef = t
      if (steps.fresh) {
        steps.fresh = false
        if (steps.step > 0 && !shown) { shown = true; u.uShow.value = 0; u.uInstT.value = -1; self.start(-(o.delay ?? 0)) }   // `delay`: world s before it forms
        else if (!(steps.step > 0)) { shown = false; startReq = false; t0 = null; done = true }
      }
      g.visible = shown
      if (startReq) { startReq = false; t0 = t - skip; tRef = t0 + T.hold + T.globe + 1.2 }
      // LPPM: step 2 eases the turn to a stop at `focusLon` and draws the arcs; back at step 1 the spin goes on
      if (steps.step >= 2 && o.focusLon != null) {
        if (mode !== 2) { mode = 2; fFrom = cNow ?? lon0; fT = t; arcT0 = t + 1.2 }
        const d = ((o.focusLon - fFrom + 540) % 360) - 180, x = Math.min(1, (t - fT) / 2.5), e = x * x * (3 - 2 * x)
        cNow = fFrom + d * e
      } else {
        if (mode === 2) { mode = 1; arcT0 = null; if (spin) tRef = t - (lon0 - cNow) / spin }
        cNow = lon0 - spin * (t - tRef)
      }
      rotAt(cNow, uRot.value)
      if (arcMat) { arcMat.uniforms.uArcT.value = arcT0 == null ? -1 : t - arcT0; arcMat.uniforms.uTime.value = t; arcs.visible = arcT0 != null }
      if (cam) { g.getWorldPosition(wp); const dd = wp.distanceTo(cam); u.uFar.value = 1 - Math.min(1, Math.max(0, (dd - 40) / 25)) }
      if (pts) pts.visible = u.uFar.value > 0.002
      if (!done && t0 != null) {
        const e = el(), H = T.hold
        const sm = (a, b, x) => { const k = Math.min(1, Math.max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k) }
        u.uShow.value = sm(H + T.globe, H + T.globe + 1.2, e)
        u.uInstT.value = e - (H + T.inst)
        if (photo) {
          const pu = photo.material.uniforms
          pu.uReveal.value = Math.min(1, Math.max(0, (e - H) / T.dissolve) * 1.3)
          pu.uMorph.value = Math.min(1, Math.max(0, (e - H - T.morph) / T.fly))
          pu.uFade.value = 1 - sm(H + T.fade, H + T.fade + 1.2, e)
          photo.visible = pu.uFade.value > 0
        }
        if (e >= H + T.end) { done = true; t0 = null; u.uShow.value = 1; u.uInstT.value = 1e4; if (photo) photo.visible = false }
      }
      void dt
    },
    dispose() { alive = false; offLatch(); steps.off(); if (collab.inst === self) collab.inst = null },
  }
}

export function installGlobe(registerBuilder) {
  registerBuilder('collab-globe', buildGlobe, { fields: ['pos'] })
}

