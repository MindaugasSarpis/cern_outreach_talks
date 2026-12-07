// MasterTalk (7 Dec 2026, the visual review): the kit's `label` (stage/builders.js, a tracked one-line sprite) with
// two options of the talk's own. Without them a label is the kit's, unchanged (the helper it calls).
//   shadow: true   the name drawn over a dark halo of its own (0.9 of the palette's black, blurred), so a light name
//                  reads on a glow behind it (slide 23's interiors: grey on the skins' glow before)
//   name: 'inside' the label follows that step on the kit's bus: shown from step 1, hidden at 0, a 1.5 s fade either
//                  way (slide 22 kept the interiors hidden, and their names would have stood alone below the pentaquark)
// To lift into the engine: `shadow` and `name` on the kit's label.
import { CanvasTexture, SRGBColorSpace, LinearFilter, SpriteMaterial, Sprite } from 'three'
import { onStep, stepOf } from 'slidev-addon-stage'

const FONT = '"Space Grotesk", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif'

function shadowLabel(text, { px = 64, color = '#cfeaff', weight = 600, worldH = 0.6, letterSpacing = 0.06, upper = false } = {}) {
  const c = document.createElement('canvas')
  const g = c.getContext('2d')
  const t = (upper ? String(text).toUpperCase() : String(text)).split('').join(String.fromCharCode(8202))
  const pad = Math.round(px * 0.55)
  const mat = new SpriteMaterial({ transparent: true, depthWrite: false, depthTest: false, opacity: 0.95 })
  const s = new Sprite(mat)
  const draw = () => {
    g.font = `${weight} ${px}px ${FONT}`
    const w = Math.ceil(g.measureText(t).width * (1 + letterSpacing * 0.5)) + 2 * pad
    c.width = w; c.height = Math.ceil(px * 1.2) + 2 * pad
    g.font = `${weight} ${px}px ${FONT}`; g.textBaseline = 'middle'; g.textAlign = 'center'
    // the halo: the text in the palette's black, blurred, twice (a wide soft ground, then a close one)
    g.fillStyle = 'rgba(0, 2, 6, 0.9)'
    for (const blur of [px * 0.42, px * 0.16]) { g.shadowColor = 'rgba(0, 2, 6, 0.95)'; g.shadowBlur = blur; g.fillText(t, w / 2, c.height / 2) }
    g.shadowBlur = 0; g.shadowColor = 'transparent'
    g.fillStyle = color; g.fillText(t, w / 2, c.height / 2)
    mat.map?.dispose()
    const tex = new CanvasTexture(c); tex.colorSpace = SRGBColorSpace; tex.minFilter = LinearFilter; tex.generateMipmaps = false
    mat.map = tex; mat.needsUpdate = true
    // worldH is the height of the glyphs' line (px * 1.5 in the kit's label), the padding on top of it
    const unit = worldH / (px * 1.5)
    s.scale.set(c.width * unit, c.height * unit, 1)
  }
  draw()
  if (document.fonts?.load) document.fonts.load(`${weight} ${px}px "Space Grotesk"`).then(draw).catch(() => {})
  return s
}

export function installNameLabel(registerBuilder) {
  registerBuilder('label', (o, ctx) => {
    const opts = { worldH: o.height || 0.5, color: o.color || ctx.palette.dim, letterSpacing: o.tracking ?? 0.1, upper: o.upper !== false }
    const s = o.shadow ? shadowLabel(o.text, opts) : ctx.helpers.makeLabel(o.text, opts)
    s.position.set(o.pos?.[0] || 0, o.pos?.[1] || 0, o.pos?.[2] || 0)
    if (!o.name) return { group: s, labels: [s] }
    const full = () => s.userData.dimOp ?? 0.9   // the world's dim (setDim) sets dimOp
    let on = (stepOf(o.name) ?? 0) >= 1 ? 1 : 0, goal = on, last = null
    const off = onStep(o.name, (k) => { goal = (k ?? 0) >= 1 ? 1 : 0 })
    s.material.opacity = on * full(); s.visible = on > 0.002
    return {
      group: s, labels: [s],
      api: { busy: () => Math.abs(goal - on) > 0.01 },
      update(t) {
        if (last != null) on += Math.sign(goal - on) * Math.min(Math.abs(goal - on), (t - last) / 1.5)
        last = t
        s.material.opacity = on * full(); s.visible = on > 0.002
      },
      dispose: off,
    }
  }, { fields: ['text', 'pos'] })
}
