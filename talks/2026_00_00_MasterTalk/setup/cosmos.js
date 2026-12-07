// The cosmic web round the zoom's last frame, as a world object: the `cosmos` builder.
//
// Provenance: buildCosmos and makeCosmos are copied from
// talks/2026_10_26_UzsikraukKarjerai/setup/takeover.js (lines 141–414, commit 9ee4187, 24 Oct 2026;
// this talk's setup/takeover.js is the same file), copied 4 Dec 2026 for MasterTalk's Act 1
// (notes/storyboard-v2.md, "The setup/ files", decision 4). What changed in the copy:
//   - it is a builder (registerBuilder('cosmos')) standing in a space.json station, not a child of
//     <WebTakeover>'s grains, so it outlives the takeover's slide: Act 2's morph (B3) takes its grains
//     after the Cassini block;
//   - the frame it reads its colours from is sampled by the engine's sampleFrame (40 000 grains are
//     all buildCosmos reads), and it is placed from the object's `pose` (the engine's poseCamera)
//     instead of the live camera at the moment of the takeover;
//   - steps on the bus (`name`): 0 hidden (fades out over 1 s), 1 shown and coming in as the camera
//     leaves the pose the frame was made from (the takeover's slide), 2 shown whole, fading in over
//     1.5 s from hidden (back at the web, Act 2's morph's source);
//   - flareCosmos(k): a flare runs out from the frame's knot through the filaments (each grain up in
//     0.6 s, down over 6 s, the front at 40 units a second since 4 Dec's visual fixes, 80 before), on the world clock; the knots and strands
//     take it, the haze a little, the warm gas not (buildCosmos marks each grain's kind);
//   - the twinkle on the world clock and the engine's shared twinkle uniform (`space.steady`).
//   - B3 (4 Dec, storyboard v2 beat 2.2): Act 2's morph. The grains carry the takeover web's morph
//     (Karjera's takeover.js VERT, lines 281-316, and its disk check DISK_GLSL and diskCheck, lines
//     258-271 and 432-445, copied here): `aTarget`, `aTcol`, `aOrder` from setup/funnel.js
//     funnelSeq.targetsPolar, set by prepareCosmosMorph(); the `share` of the grains (in view at slide 5's pose, nearest the knot first; 4 Dec)
//     (200 000 at tier 0) fly into the funnel (`aMove` 1), the rest fade as the morph begins. The
//     cosmos registers its points as funnelSeq.source, which drives `uMorph` and `uHand` (the hand-over
//     to the funnel's own grains) in every mode, so a funnel that stands hides the cosmos however the
//     slide was reached.
import { Group, Points, BufferGeometry, BufferAttribute, ShaderMaterial, AdditiveBlending, Vector3, PerspectiveCamera } from 'three'
import { stepper, sampleFrame, poseCamera, twinkleUniform } from 'slidev-addon-stage'
import { POINT_GLSL, viewScale } from './view.js'
import { useStageAudio } from './sfx.js'
import { funnelSeq } from './funnel.js'

const OFF = 1e9
const SHARE = [1, 0.7, 0.4, 0.25]   // the share of `n` per quality tier, as <WebTakeover> had it
const MOVERS = 200000   // B3: the grains nearest the knot that fly into the funnel at tier 0 (storyboard v2)
let flarePending = 0
let current = null      // B3: the built cosmos's morph preparation (prepareCosmosMorph)

// B3: where each flying grain lands in the funnel, worked out once the funnel and the cosmos stand (again
// if the CMB picture's colours arrived since: their disk grains take the map's colours). Returns whether
// the targets are set. <FunnelMorph> calls it on the slides before the morph.
export function prepareCosmosMorph() { return current ? current() : false }

// a flare through the filaments, k its strength (1: the climax); picked up on the next frame
export function flareCosmos(k = 1) { flarePending = k }

export function installCosmos(registerBuilder) {
  registerBuilder('cosmos', buildCosmosObject, { fields: ['src', 'pose'] })
}

// space.json: { type: 'cosmos', name, src, pose: { at, dist, yaw, pitch }, hub, box, n, size, gain, grains }
function buildCosmosObject(o, ctx) {
  useStageAudio(ctx)   // the talk's sound effects play through the stage's output (setup/sfx.js)
  const group = new Group()
  const name = String(o.name ?? 'cosmos')
  const s = stepper(name)
  const tier = ctx.tier ?? 0
  const share = SHARE[Math.min(SHARE.length - 1, tier)]
  const n = Math.round((o.n ?? 280000) * share)
  const size = (o.size ?? 1) / Math.sqrt(share)
  const gain = o.gain ?? 1.3
  // the camera the frame was made from: its place, its look and its matrix
  const pose = o.pose || { at: [0, 0, 0], dist: 18, yaw: 0, pitch: 0 }
  const P0 = poseCamera(pose)
  const look = new Vector3().fromArray(pose.at)
  const cam = new PerspectiveCamera(50, 16 / 9, 0.1, 400)
  cam.position.copy(P0); cam.lookAt(look); cam.updateMatrixWorld()
  const D0 = look.clone().sub(P0).normalize()
  let pts = null, fade = 0, lastT = null, from0 = false, placed = false
  const target = () => (s.step > 0 ? 1 : 0)

  const url = (src) => (src.startsWith('/') || /^(https?|blob|data):/.test(src)) ? (ctx.asset ? ctx.asset(src) : src) : (import.meta.env?.BASE_URL || '/') + src
  const img = new Image()
  img.decoding = 'async'
  img.src = url(String(o.src))
  img.decode().catch(() => null).then(() => {
    let sample = null
    try { if (img.naturalWidth) sample = sampleFrame(img, { n: 40000, w: 960, h: 540, gamma: 1.0 }) } catch { /* a tainted canvas (file://): the default colours */ }
    if (!sample || !sample.n) sample = defaultSample()
    const c = buildCosmos(sample, { n, hub: o.hub, box: o.box })
    pts = makeCosmos(c, cam.matrixWorld, { gain, size })
    // B3: the morph's source. The `movers` fly; their place in the history by their distance from the knot (c.dist),
    // their angle round the view axis (the camera's frame, about the knot). Which fly (4 Dec, the uniform web): those
    // in the frame seen from slide 5's pose (the picture's camera 1.5 units back) first, nearest the knot first, then
    // the nearest outside it; before, the 200 000 nearest the knot, a ball that was the bulge's
    const tanV = Math.tan(25 * Math.PI / 180), score = new Float32Array(c.n)
    for (let k = 0; k < c.n; k++) {
      const z = 1.5 - c.pos[k * 3 + 2], seen = z > 2 && Math.abs(c.pos[k * 3]) < tanV * 1.78 * z && Math.abs(c.pos[k * 3 + 1]) < tanV * z
      score[k] = c.dist[k] + (seen ? 0 : 1e4)
    }
    const hub = o.hub || [0.5, 0.8, -34]
    const movers = Math.min(c.n, Math.round((o.movers ?? MOVERS) * share))
    let withPx = false
    current = () => {
      if (!pts || !funnelSeq.parts) return false
      const px = !!funnelSeq.parts.diskPx
      if (pts.userData.targets && (withPx || !px)) return true
      // the movers: every grain within the movers-th smallest distance (a typed sort: ~20 ms, not a comparator's ~200)
      const thr = movers < c.n ? Float32Array.from(score).sort()[movers - 1] : Infinity
      const order = []
      for (let k = 0; k < c.n && order.length < movers; k++) if (score[k] <= thr) order.push(k)
      const rho = new Float32Array(movers), th = new Float32Array(movers)
      order.forEach((k, i) => { rho[i] = c.dist[k]; th[i] = Math.atan2(c.pos[k * 3 + 1] - hub[1], c.pos[k * 3] - hub[0]) })
      const tg = funnelSeq.targetsPolar(rho, th, movers)
      if (!tg) return false
      const g = pts.geometry
      const aT = g.getAttribute('aTarget'), aC = g.getAttribute('aTcol'), aO = g.getAttribute('aOrder'), aM = g.getAttribute('aMove')
      aM.array.fill(0)
      order.forEach((k, i) => {
        aT.array[k * 3] = tg.pos[i * 3]; aT.array[k * 3 + 1] = tg.pos[i * 3 + 1]; aT.array[k * 3 + 2] = tg.pos[i * 3 + 2]
        aC.array[k * 3] = tg.col[i * 3]; aC.array[k * 3 + 1] = tg.col[i * 3 + 1]; aC.array[k * 3 + 2] = tg.col[i * 3 + 2]
        aO.array[k] = tg.order[i]; aM.array[k] = 1
      })
      for (const a of [aT, aC, aO, aM]) a.needsUpdate = true
      pts.material.uniforms.uAxisO.value.copy(tg.axisO); pts.material.uniforms.uAxisD.value.copy(tg.axisD)
      pts.userData.targets = true; pts.userData.movers = movers; withPx = px
      return true
    }
    funnelSeq.attachSource(pts)
    const dir = new Vector3()
    pts.userData.frame = (r, camera) => {
      const u = pts.material.uniforms
      if (s.step >= 2) { u.uAway.value = 1; return }
      // seen from the frame's viewpoint the picture stays the picture: in as the camera leaves it
      const a = camera.position.distanceTo(P0) / 6 + Math.acos(Math.min(1, Math.max(-1, camera.getWorldDirection(dir).dot(D0)))) / 0.15
      const x = Math.min(1, a)
      u.uAway.value = x * x * (3 - 2 * x)
    }
    group.add(pts)
  })

  return {
    group,
    update(t) {
      // the builder's group stands at its station; the cosmos is placed in the world's own frame
      if (!placed && group.parent) {
        group.parent.updateWorldMatrix(true, false)
        const w = new Vector3().setFromMatrixPosition(group.parent.matrixWorld)
        group.position.set(-w.x, -w.y, -w.z)
        placed = true
      }
      const dt = lastT == null ? 0 : Math.max(0, Math.min(0.25, t - lastT))
      lastT = t
      if (s.fresh) {
        s.fresh = false
        if (s.step >= 2 && s.prev === 0) { fade = 0; from0 = true }   // back at the web: up from black
        else if (s.step === 1) { fade = 1; from0 = false }            // the takeover's slide: there at once (hidden at the pose)
      }
      const goal = target()
      if (fade < goal) fade = Math.min(goal, fade + dt / (from0 ? 1.5 : 0.3))
      else if (fade > goal) fade = Math.max(goal, fade - dt / 1.0)
      if (fade >= 1) from0 = false
      if (!pts) return
      const u = pts.material.uniforms
      u.uTime.value = t
      const e = fade * fade * (3 - 2 * fade)
      u.uFade.value = e
      pts.visible = e > 0.001 && u.uHand.value > 0.001   // (B3: and not yet gone into the funnel)
      if (flarePending) { u.uFlareT.value = t; u.uFlareK.value = flarePending; flarePending = 0 }
      if (u.uFlareT.value < OFF && t - u.uFlareT.value > 12) u.uFlareT.value = OFF   // the event ends: nothing carries on
    },
    api: { busy: () => fade > 0 && fade < 1, value: () => null },
    dispose() { s.off(); if (pts) funnelSeq.detachSource(pts); current = null },
  }
}

// cool blues and whites, warm orange gas: the frame's palette, for a frame that cannot be read
function defaultSample() {
  const n = 2000, col = new Float32Array(n * 3), lum = new Float32Array(n)
  for (let k = 0; k < n; k++) {
    const warm = k % 5 === 0, l = (k % 97) / 97
    const c = warm ? [1, 0.55 + 0.2 * l, 0.25] : [0.55 + 0.4 * l, 0.65 + 0.3 * l, 1]
    col.set(c, k * 3); lum[k] = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
  }
  return { n, col, lum, uv: new Float32Array(n * 2) }
}

// ---- the cosmos round the frame: a procedural cosmic web in the frame's colours ------
// (Karjera's comment, unchanged.) The frame shows one node of the web; the flight needs the web all
// round it. Clusters (nodes) stand at random in a box round the frame, their masses from a steep
// power law (a few rich, most small), the frame's own knot one of the richest; each is joined to its
// nearest neighbours by filaments, the rich ones to more. A filament is a bowed, slightly wavy
// strand, denser toward the clusters at its ends, as rich as its two clusters, inside a faint sheath
// of gas; the clusters are bright cuspy knots; warm clumps of gas sit along the strands, as the
// frame's orange does. Colours are the frame's own grains': the cool ones for the strands and the
// knots (the brightest for the cores), the warm ones for the gas. Built in the camera's frame at the
// takeover's pose (x right, y up, the camera at the origin looking down −z), in camera units;
// makeCosmos places it in the world. Here each grain also carries its kind (1 strand or knot, 0.35
// haze, 0 warm gas: what a flare lights) and its distance from the knot (when the flare reaches it).
export function buildCosmos(s, { n = 300000, hub = [0.5, 0.8, -34], box = [[-110, 90], [-62, 62], [-190, 30]], spacing = 24, seed = 7 } = {}) {
  const rnd = mulberry(seed)
  const cool = [], warm = []
  for (let k = 0; k < Math.min(s.n, 40000); k++) {
    const r = s.col[k * 3], g = s.col[k * 3 + 1], b = s.col[k * 3 + 2]
    ;(r > b * 1.05 ? warm : cool).push([s.lum[k], r, g, b])
  }
  cool.sort((a, b) => a[0] - b[0]); warm.sort((a, b) => a[0] - b[0])
  if (!cool.length) cool.push([1, 0.7, 0.8, 1])
  if (!warm.length) warm.push(...cool)
  const pick = (list, lo, hi) => list[Math.min(list.length - 1, Math.floor((lo + (hi - lo) * rnd()) * list.length))]
  const gvec = (sg) => [gaussR(rnd) * sg, gaussR(rnd) * sg, gaussR(rnd) * sg]
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
  // (4 Dec, the owner: "the web has a weird bulge, it should be more uniform") no falloff from the knot: Karjera's
  // 0.25 + 0.75·exp(−d/60) made the strands round the hub four times as rich as at the box's edge, and the cone the
  // picture fills from its pose was thinned to 0.45 (the cosmos is hidden at the pose anyway, and on slide 5, with
  // no picture, that cone is what the camera sees). Every strand and knot now weighs the same wherever it stands.
  const richness = () => 1
  // (4 Dec, uniform) one node a cell of a `spacing` lattice over the box, jittered by up to 0.4 of a cell, so
  // nodes and voids spread evenly (Karjera's were uniform at random, which clumps); masses in 1–4 (Karjera's power
  // law ran to 25, a few knots outshining the rest), the hub one of the richer, not twelve times the rest
  // (7 Dec, the owner on the web before the funnel: "don't want this bulging here") the hub an ordinary node: mass 2,
  // about the lattice's mean (1 + 3·E[u^1.5] = 2.2), and as many strands as its mass gives any node. At mass 3.5 with
  // four strands, each strand's grains crowding toward its heavier end, the grains within 5 units of the knot ran
  // 1.83x a typical inner node's (1.19x within 20); now 1.02-1.07x (a node check over the built web, 7 Dec)
  const nodes = [{ p: hub.slice(), m: 2, hub: true }]
  const cells = box.map(([a, b]) => Math.max(1, Math.round((b - a) / spacing)))
  for (let ix = 0; ix < cells[0]; ix++) for (let iy = 0; iy < cells[1]; iy++) for (let iz = 0; iz < cells[2]; iz++) {
    const p = [ix, iy, iz].map((c, q) => { const [a, b] = box[q], w = (b - a) / cells[q]; return a + (c + 0.5 + 0.8 * (rnd() - 0.5)) * w })
    if (Math.hypot(p[0] - hub[0], p[1] - hub[1], p[2] - hub[2]) < spacing * 0.6) continue
    nodes.push({ p, m: 1 + 3 * Math.pow(rnd(), 1.5) })
  }
  const edges = [], seen = new Set()
  for (let i = 0; i < nodes.length; i++) {
    const a = nodes[i], k = a.m > 2.5 ? 4 : a.m > 1.6 ? 3 : 2
    const near = []
    for (let j = 0; j < nodes.length; j++) {
      if (j === i) continue
      const b = nodes[j], d = Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1], a.p[2] - b.p[2])
      if (d < spacing * 2.2) near.push([d, j])
    }
    near.sort((x, y) => x[0] - y[0])
    for (const [d, j] of near.slice(0, k)) {
      const key = i < j ? i * 100000 + j : j * 100000 + i
      if (seen.has(key)) continue
      seen.add(key)
      const b = nodes[j], un = [0, 1, 2].map((q) => (b.p[q] - a.p[q]) / d)
      let b1 = cross(un, [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5]); const l1 = Math.hypot(...b1) || 1; b1 = b1.map((x) => x / l1)
      edges.push({ a, b, d, un, b1, b2: cross(un, b1), bow: (0.05 + 0.12 * rnd()) * d, wav: 0.035 * d * rnd(), ph: rnd() * 6.283, st: Math.sqrt(a.m * b.m) })
    }
  }
  const chooser = (items, wt) => {
    const cum = new Float64Array(items.length + 1)
    items.forEach((it, i) => { cum[i + 1] = cum[i] + Math.max(0, wt(it)) })
    return () => {
      const t = rnd() * cum[items.length]; let lo = 0, hi = items.length - 1
      while (lo < hi) { const mid = (lo + hi) >> 1; if (cum[mid + 1] < t) lo = mid + 1; else hi = mid }
      return items[lo]
    }
  }
  const at = (e, f) => {
    const sn = Math.sin(Math.PI * f), bw = e.bow * sn, wv = e.wav * Math.sin(2 * Math.PI * f + e.ph)
    return [0, 1, 2].map((i) => e.a.p[i] + e.un[i] * e.d * f + e.b1[i] * bw + e.b2[i] * wv)
  }
  const mid = (e) => at(e, 0.5)
  const pos = new Float32Array(n * 3), col = new Float32Array(n * 3), size = new Float32Array(n), sd = new Float32Array(n)
  const kind = new Float32Array(n), dist = new Float32Array(n)
  let m = 0
  const put = (q, c, sz, kd) => {
    if (m >= n) return
    pos[m * 3] = q[0]; pos[m * 3 + 1] = q[1]; pos[m * 3 + 2] = q[2]
    col[m * 3] = c[1]; col[m * 3 + 1] = c[2]; col[m * 3 + 2] = c[3]
    size[m] = sz; sd[m] = rnd(); kind[m] = kd
    dist[m] = Math.hypot(q[0] - hub[0], q[1] - hub[1], q[2] - hub[2]); m++
  }
  const want = { fil: Math.round(n * 0.52), node: Math.round(n * 0.18), haze: Math.round(n * 0.2) }
  const strandW = (e) => e.d * Math.pow(e.st, 1.3) * richness(mid(e))
  const pickE = chooser(edges, strandW)
  const filAt = []
  for (let got = 0; got < want.fil && edges.length; got++) {
    const e = pickE(), u = rnd(), wa = e.a.m / (e.a.m + e.b.m)
    const f = rnd() < wa ? 0.5 * Math.pow(u, 1.6) : 1 - 0.5 * Math.pow(u, 1.6)
    const sn = Math.sin(Math.PI * f)
    const o = gvec((0.08 + 0.05 * Math.min(4, e.st)) * (1.3 - 0.6 * sn))
    const q = at(e, f), r = [q[0] + o[0], q[1] + o[1], q[2] + o[2]]
    const hot = Math.min(1, e.st / 8)
    put(r, pick(cool, 0.45 + 0.35 * hot, 0.8 + 0.2 * hot), 0.9 * (0.7 + 0.6 * rnd()), 1)
    if ((got & 7) === 0) filAt.push(r)
  }
  const knots = nodes.filter((x) => !x.hub)
  const pickN = chooser(knots, (x) => Math.pow(x.m, 1.15) * richness(x.p))
  for (let got = 0; got < want.node && knots.length; got++) {
    const x = pickN(), sg = 0.35 * Math.pow(x.m, 0.45) * Math.pow(rnd(), 1.5)
    const o = gvec(sg)
    // (7 Dec) the knots' grains 0.6 (were 0.9): smaller, so a knot reads as a tight bright cluster, not a bloom
    put([x.p[0] + o[0], x.p[1] + o[1], x.p[2] + o[2]], pick(cool, 0.7 + 0.1 * Math.min(1, x.m / 10), 1), 0.6 * (0.7 + 0.6 * rnd()), 1)
  }
  for (let got = 0; got < want.haze && edges.length; got++) {
    const e = pickE(), f = rnd(), o = gvec(0.8 + 0.12 * e.d * rnd())
    const q = at(e, f)
    put([q[0] + o[0], q[1] + o[1], q[2] + o[2]], pick(cool, 0.02, 0.45), 1.3 * (0.7 + 0.6 * rnd()), 0.35)
  }
  while (m < n && filAt.length) {
    const c0 = filAt[Math.floor(rnd() * filAt.length)], R = 0.5 + 1.3 * rnd() * rnd(), k = 30 + Math.floor(80 * rnd())
    const tint = pick(warm, 0.15, 0.95)
    for (let j = 0; j < k && m < n; j++) {
      const o = gvec(R * 0.55)
      put([c0[0] + o[0], c0[1] + o[1], c0[2] + o[2]], rnd() < 0.8 ? tint : pick(warm, 0.1, 0.9), 1.0 * (0.7 + 0.6 * rnd()), 0)
    }
  }
  return { n: m, pos: pos.subarray(0, m * 3), col: col.subarray(0, m * 3), size: size.subarray(0, m), seed: sd.subarray(0, m), kind: kind.subarray(0, m), dist: dist.subarray(0, m) }
}

// ---- drawing: grains of light (Karjera's FRAG and CVERT; the flare and the shared twinkle added) ----
// (7 Dec, the owner: sharper galaxies, "hubble deep field like") a crisper grain: full to 0.08 of the sprite, out by
// 0.36 (was a soft 0.05 → 0.5 falloff, half its light in a halo that piled up into blooms at the knots)
const FRAG = /* glsl */ `
varying vec3 vColor; varying float vAlpha;
void main() {
  float d = length(gl_PointCoord - 0.5);
  float a = (1.0 - smoothstep(0.08, 0.36, d)) * vAlpha;
  gl_FragColor = vec4(pow(vColor * a, vec3(2.2)), 1.0);
}`
// (B3: Karjera's disk check, takeover.js 258-271) drawn without a depth test, the grains that land behind
// the funnel's CMB disk (the Big Bang knot) would show through its middle; a grain behind the disk's
// plane whose line of sight crosses the disk is dropped, as far as the disk stands (uOcc: diskCheck)
const DISK_GLSL = /* glsl */ `
uniform vec3 uDiskO, uDiskN; uniform float uDiskR, uOcc;
float diskOcc(vec3 wp) {
  if (uOcc <= 0.0) return 1.0;
  float sc = dot(cameraPosition - uDiskO, uDiskN), sp = dot(wp - uDiskO, uDiskN);
  if (sc <= 0.0 || sp >= 0.0) return 1.0;
  vec3 h = cameraPosition + (sc / (sc - sp)) * (wp - cameraPosition);
  return mix(1.0, smoothstep(uDiskR * 0.97, uDiskR * 1.03, length(h - uDiskO)), uOcc);
}`
const CVERT = /* glsl */ `
attribute vec3 aColor, aTarget, aTcol; attribute float aSize, aSeed, aKind, aDist, aOrder, aMove;
uniform float uTime, uGain, uAway, uFade, uTwinkle, uFlareT, uFlareK, uMorph, uHand, uSwirl, uDense, uTGain;
uniform vec3 uAxisO, uAxisD;
varying vec3 vColor; varying float vAlpha;
${POINT_GLSL}
${DISK_GLSL}
void main() {
  // uHand: B3's hand-over to the funnel's own grains; the grains that do not fly fade as the morph begins
  float on = clamp(uAway * 1.4 - aSeed * 0.4, 0.0, 1.0) * uFade * uHand * mix(1.0 - smoothstep(0.0, 0.25, uMorph), 1.0, aMove);
  if (on < 0.002) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0; vAlpha = 0.0; vColor = vec3(0.0); return; }
  // B3, the morph (Karjera's takeover.js VERT): each flying grain goes to its place in the funnel, the knot
  // first, turning a little round the funnel's axis on the way, and takes on the colour of where it lands
  vec3 p = position; vec3 col = aColor * uGain; float k = 0.0;
  if (uMorph > 0.0 && aMove > 0.5) {
    k = clamp((uMorph - 0.45 * aOrder - 0.05 * aSeed) / 0.5, 0.0, 1.0);
    k = k * k * (3.0 - 2.0 * k);
    p = mix(position, aTarget, k);
    vec3 o = p - uAxisO; float ang = uSwirl * sin(3.14159 * k);
    p = uAxisO + o * cos(ang) + cross(uAxisD, o) * sin(ang) + uAxisD * dot(uAxisD, o) * (1.0 - cos(ang));
    col = mix(col, aTcol * uTGain, smoothstep(0.3, 1.0, k));
  }
  float fly = sin(3.14159 * k);
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float tw = mix(0.9, 0.8 + 0.2 * sin(uTime * (0.6 + aSeed * 1.7) + aSeed * 50.0), uTwinkle);
  // the flare: a front from the knot at 40 units a second (80 until 4 Dec's visual fixes: a whole-frame pump,
  // not light seen travelling); each grain up in 0.6 s, down over 6 s
  float e = uTime - uFlareT - aDist / 40.0;
  float fl = uFlareK * aKind * smoothstep(0.0, 0.6, e) * (1.0 - smoothstep(0.6, 6.6, e));
  float ps = uView * aSize * (1.0 + 0.15 * fl) * (1.0 + 0.8 * fly) * (72.0 / max(-mv.z, 0.1));
  gl_PointSize = pointSize(ps, 40.0);
  float near = smoothstep(0.6, 1.5 + 5.0 * aSize, -mv.z);
  vColor = col * (1.0 + 0.6 * fl);   // 1.6 washed the frame white under the bloom (4 Dec shots); 0.9 with size 1.2 pumped the whole frame (luma 18 -> 87, visual review 4 Dec): the strands lit, not a haze
  // gathered into the funnel the grains crowd a smaller part of the frame: uDense keeps its light near the web's
  vAlpha = on * tw * coverage(ps) * near * mix(1.0, uDense, k) * (1.0 + 0.4 * fly) * diskOcc((modelMatrix * vec4(p, 1.0)).xyz);
}`
export function makeCosmos(c, matrix, { gain = 1.3, size = 1 } = {}) {
  const geo = new BufferGeometry()
  const pos = new Float32Array(c.n * 3), v = new Vector3()
  for (let k = 0; k < c.n; k++) { v.fromArray(c.pos, k * 3).applyMatrix4(matrix); v.toArray(pos, k * 3) }
  geo.setAttribute('position', new BufferAttribute(pos, 3))
  geo.setAttribute('aColor', new BufferAttribute(c.col, 3))
  geo.setAttribute('aSize', new BufferAttribute(size === 1 ? c.size : c.size.map((x) => x * size), 1))
  geo.setAttribute('aSeed', new BufferAttribute(c.seed, 1))
  geo.setAttribute('aKind', new BufferAttribute(c.kind, 1))
  geo.setAttribute('aDist', new BufferAttribute(c.dist, 1))
  // B3: where each grain lands in the funnel (prepareCosmosMorph), its colour there, its turn, whether it flies
  geo.setAttribute('aTarget', new BufferAttribute(new Float32Array(c.n * 3), 3))
  geo.setAttribute('aTcol', new BufferAttribute(new Uint8Array(c.n * 3), 3, true))
  geo.setAttribute('aOrder', new BufferAttribute(new Float32Array(c.n), 1))
  geo.setAttribute('aMove', new BufferAttribute(new Float32Array(c.n), 1))
  const mat = new ShaderMaterial({
    vertexShader: CVERT, fragmentShader: FRAG,
    uniforms: {
      uTime: { value: 0 }, uView: { value: 1 }, uGain: { value: gain }, uAway: { value: 0 }, uFade: { value: 0 },
      uTwinkle: twinkleUniform, uFlareT: { value: OFF }, uFlareK: { value: 0 },
      uMorph: { value: 0 }, uHand: { value: 1 }, uSwirl: { value: 0.9 }, uDense: { value: 0.55 }, uTGain: { value: 1.25 },
      uAxisO: { value: new Vector3() }, uAxisD: { value: new Vector3(0, 0, 1) },
      uDiskO: { value: new Vector3() }, uDiskN: { value: new Vector3(0, 0, 1) }, uDiskR: { value: 1 }, uOcc: { value: 0 },
    },
    transparent: true, depthWrite: false, depthTest: false, blending: AdditiveBlending,
  })
  const pts = new Points(geo, mat)
  pts.frustumCulled = false
  pts.visible = false
  pts.name = 'cosmos'
  pts.onBeforeRender = (r, scene, camera) => {
    mat.uniforms.uView.value = viewScale(r)
    pts.userData.frame?.(r, camera)
    if (mat.uniforms.uMorph.value > 0) diskCheck(pts, funnelSeq.parts)
  }
  return pts
}

// (B3: Karjera's diskCheck, takeover.js 432-445) the CMB disk (funnel.js's parts.disk) for the grains'
// disk check, every frame of the morph
const _o = new Vector3(), _n = new Vector3()
function diskCheck(pts, parts) {
  const u = pts.material.uniforms, d = parts?.disk
  if (!d || !d.parent) { u.uOcc.value = 0; return }
  d.updateWorldMatrix(true, false)
  d.getWorldPosition(_o)
  _n.set(0, 0, 1).transformDirection(d.matrixWorld)
  u.uDiskO.value.copy(_o); u.uDiskN.value.copy(_n)
  u.uDiskR.value = parts.geom?.r0 ?? 1
  // the disk as far as it is shown, and before it the web's own grains that make it: they land on the
  // disk's plane early in the morph (funnelSeq.targets), and the Big Bang knot behind them showed through
  const k = Math.min(1, Math.max(0, (u.uMorph.value - 0.35) / 0.35))
  u.uOcc.value = Math.max(d.visible ? Math.min(1, d.material?.opacity ?? 1) : 0, k * k * (3 - 2 * k))
}

// ---- small helpers (Karjera's) ------------------------------------------------------
function mulberry(a) {
  return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296 }
}
function gaussR(rnd) { const u = Math.max(1e-9, rnd()), v = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v) }
