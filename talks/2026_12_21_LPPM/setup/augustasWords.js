// LPPM's own (17 Dec 2026, the owner: "In lppm i want text showing different parts of Augustas"): what slide 10's
// <AugustasWords> needs from the library's `augustas-flow` (visuals-v0.8.1) that its <AugustasLabels> does not have.
//
//   - the names of the twelve parts at the 18 px floor, each where there is room for it at that size: a gate's and an
//     agent part's just under the front edge of its terrace, a tool's on its terrace just in front of it (the
//     library's anchors put them on the terraces, where at 18 px they ran into the parts and each other: the review of
//     16 Dec hid them);
//   - each part's light (`lit`: the tools 0-3, the agent's parts 4-7, the gates 8-11), so that its name lights with it:
//     a gate's as the result reaches it, a tool's while it works, the agent's as its light goes round.
//
// How: the library's builder registered again under its own type, wrapped (the addon registers it first, the deck's
// setup after, as `hex-board` in setup/main.ts). The wrap adds one thing: after the library's own pin event of each
// frame drawn, an event `lppm-augustas` { name, pins: { '<part id>': [x, y] }, lit: [12], flash } with the extra
// points and the lights read from the form's uniforms. The form itself is not touched: same grains, same places, so
// the plates and stills of the world are as before.
// A library follow-up (no pin moves before 21 Dec): these anchors and `lit` in the builder's own pin event, and
// <AugustasLabels> with the part names at the floor (setup/AugustasWords.vue is the model).
import { Vector3 } from 'three'
import { install as installAugustas, layout, fields, flow } from 'slidev-addon-visuals/augustas-flow'

export const WORD_EVENT = 'lppm-augustas'

// where each part's name hangs, in the form's own space (layout.js's L): a gate's and an agent part's on the front
// edge of its terrace (the name hangs below it), a tool's on its terrace in front of the tool (the name's top)
export function wordAnchors(L) {
  const G = L.G, [T, A, P] = L.levels
  const a = {}
  for (const n of L.gates) a[n.id] = [n.p[0], P.y, P.z + G.depth / 2]
  for (const n of L.nodes) a[n.id] = [n.p[0], A.y, A.z + G.depth / 2]
  for (const n of L.tools) a[n.id] = [n.p[0], T.y, T.z + G.node + 0.72]
  return a
}

function wrap(build) {
  return (o, ctx) => {
    const inner = build(o, ctx)
    if (typeof window === 'undefined') return inner
    // the form: the grains in the rig (the stream to the field is the same material, straight in the group)
    let form = null
    inner.group.traverse((x) => { if (!form && x.isPoints && x.material?.uniforms?.uLit && x.parent !== inner.group) form = x })
    if (!form) return inner
    const rig = form.parent, u = form.material.uniforms, name = o.name || 'aug'
    // the same layout the builder made (its fields as it read them)
    const L = layout(flow, fields(o))
    const pins = Object.entries(wordAnchors(L)).map(([id, p]) => [id, new Vector3(...p)])
    const v = new Vector3()
    const before = form.onBeforeRender
    form.onBeforeRender = function (renderer, scene, camera, ...rest) {
      before.call(this, renderer, scene, camera, ...rest)
      if (!(u.uShow.value > 0.02) || !(u.uFade.value > 0)) return
      const out = {}
      for (const [id, p] of pins) { v.copy(p).applyMatrix4(rig.matrixWorld).project(camera); if (v.z < 1) out[id] = [v.x * 0.5 + 0.5, 0.5 - v.y * 0.5] }
      window.dispatchEvent(new CustomEvent(WORD_EVENT, { detail: { name, pins: out, lit: Array.from(u.uLit.value.slice(0, 12)), flash: u.uFlash.value } }))
    }
    return inner
  }
}

export function installAugustasWords(registerBuilder) {
  installAugustas((type, build, opts) => registerBuilder(type, wrap(build), opts))
}
