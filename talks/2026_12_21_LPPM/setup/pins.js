// LPPM's own (16 Dec 2026): `lppm-pins`, an object that only says where points of the world are on screen, so a word on
// the slide can stand beside them while the camera moves (<VisualPin of="<name>" anchor="<id>">, the visual library's
// component, which reads the event `slidev-visuals:pin` that the library's own visuals send).
//
//   { type: lppm-pins, name, pos?: [x, y, z], anchors: { id: [x, y, z], … }, step?: '<a step's name>' }
//
// Why (the review, 16 Dec): slide 11's three names were the stage's own `label` objects, drawn on a canvas when the
// station is built. The stage draws them at weight 600 in "Space Grotesk", which this deck bundles at 400, 500 and 700
// only, and before any face has loaded, so they came out in a fallback face, wide and round, beside the deck's words.
// As words on the page (`.pc-name`) they are in the deck's own face. A toolkit fix (draw the labels again once the
// font is in) is the lasting one.
//
// One point, drawn transparent, never culled: three.js calls its onBeforeRender with the camera of each frame drawn,
// and the anchors are projected then (the library's lib/pins.js does the same for its visuals). Sent only while the
// step `step` (when given) is above 0, so a hidden form's names do not move about.
import { Group, Points, BufferGeometry, BufferAttribute, PointsMaterial, Vector3 } from 'three'
import { stepOf } from 'slidev-addon-stage'

const PIN_EVENT = 'slidev-visuals:pin'

function buildPins(o) {
  const g = new Group(); g.name = 'lppm-pins:' + (o.name || ''); g.position.set(...(o.pos || [0, 0, 0]))
  const geo = new BufferGeometry(); geo.setAttribute('position', new BufferAttribute(new Float32Array(3), 3))
  const mat = new PointsMaterial({ size: 0, transparent: true, opacity: 0, depthWrite: false, depthTest: false })
  const pts = new Points(geo, mat); pts.frustumCulled = false
  const pins = Object.entries(o.anchors || {}).map(([id, p]) => [id, new Vector3(...p)])
  const v = new Vector3()
  pts.onBeforeRender = (_r, _s, camera) => {
    if (typeof window === 'undefined' || (o.step && !(stepOf(o.step) > 0))) return
    const out = {}
    for (const [id, p] of pins) { v.copy(p).applyMatrix4(g.matrixWorld).project(camera); if (v.z < 1) out[id] = [v.x * 0.5 + 0.5, 0.5 - v.y * 0.5] }
    window.dispatchEvent(new CustomEvent(PIN_EVENT, { detail: { name: o.name, pins: out } }))
  }
  g.add(pts)
  return { group: g, labels: [], update() {}, dispose() { geo.dispose(); mat.dispose() } }
}

export function installPins(registerBuilder) {
  registerBuilder('lppm-pins', buildPins, { fields: ['pos', 'name'] })
}
