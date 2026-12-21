<script setup>
// <AugustasWords of="aug" :aside="$clicks > 0" :pose="{ at: [-0.75, 0, 1.45], dist: 12.8, yaw: 8, pitch: 52 }" />
// LPPM's own (17 Dec 2026, the owner: "In lppm i want text showing different parts of Augustas"), from the visual
// library's <AugustasLabels> (visuals-v0.8.1, components/AugustasLabels.vue), whose title, layer names, input, output
// and log it keeps as they were on this slide. What it adds: the names of the twelve parts, at 18 px, where they fit
// at that size, and each lit with its part (setup/augustasWords.js sends where they stand and the parts' lights).
//   - the gates' and the agent's parts' names hang under the front edge of their terrace, a tool's stands on its
//     terrace in front of it; the three long ones on two lines ("Analysis / strategy", "Amplitude fit / on GPU",
//     "Anomaly / statistics": at 18 px on one line they ran into their neighbours, the columns being ~122 px apart);
//   - the words come up with their terrace (the tools first, as the form is built), stand at 0.8, and go to full white
//     with a soft glow while their part is lit: a tool while it works, the agent's parts as its light goes round, a
//     gate as the result reaches it (flickering if it routes the result back); "Pentaquark spectrum" as a result lands;
//   - as the form draws back (the click) the names go out in the first part of the way, and the name alone comes in
//     again small at the form's left (the library's behaviour).
// Where no frame is drawn (the fallback's plate or still, print) everything stands where `pose` puts it, at full
// strength. The part names' words are the proposal's (part B1; Home's brief of 17 Dec): the agent "plans, calls the
// tools, verifies, documents"; the gates "analysis strategy, blind results, unblinding, publication"; the tools
// "datasets, calibration, the amplitude-model generator with GPU fits, anomaly statistics".
// A library follow-up: <AugustasLabels> with these part names and their lights (the builder's pins would carry the
// anchors and `lit`); then this file and setup/augustasWords.js go.
import { computed, onBeforeUnmount, onMounted, reactive, ref } from 'vue'
import { layout, placeAt, toObject, fields, flow } from 'slidev-addon-visuals/augustas-flow'
import { wordAnchors, WORD_EVENT } from './augustasWords.js'

const props = defineProps({
  of: { type: String, default: 'aug' },
  pose: { type: Object, default: null },
  aside: { type: Boolean, default: false },
  shown: { type: Boolean, default: true },
  object: { type: Object, default: null },
  aspect: { type: Number, default: 16 / 9 },
})
const OBJ = fields(props.object || {})
const L = layout(flow, OBJ)
const W = wordAnchors(L)
const smooth = (u) => { u = Math.min(1, Math.max(0, u)); return u * u * (3 - 2 * u) }

// the parts: their lines, the terrace (0 tools, 1 agent, 2 physicists), the light's index, how the name hangs
const LINES = {
  datasets: ['Datasets'], calibration: ['Calibration'], fit: ['Amplitude fit', 'on GPU'], anomaly: ['Anomaly', 'statistics'],
  plan: ['Plan'], call: ['Call tools'], verify: ['Verify'], document: ['Document'],
  strategy: ['Analysis', 'strategy'], blind: ['Blind results'], unblinding: ['Unblinding'], publication: ['Publication'],
}
const parts = [
  ...L.tools.map((n, k) => ({ id: n.id, tier: 0, li: k, kind: 'tool' })),
  ...L.nodes.map((n, k) => ({ id: n.id, tier: 1, li: 4 + k, kind: 'under' })),
  ...L.gates.map((n, k) => ({ id: n.id, tier: 2, li: 8 + k, kind: 'under' })),
].map((p) => ({ ...p, lines: LINES[p.id] || [flow.layers.flatMap((l) => l.nodes).find((n) => n.id === p.id)?.label || p.id] }))
// the other words, as the library's: the layers' names, the input, the output, the log
const others = [
  { id: 'tools', text: flow.layers[0].label, kind: 'layer', tier: 0 },
  { id: 'agent', text: flow.layers[1].label, kind: 'layer', tier: 1 },
  { id: 'physicists', text: flow.layers[2].label, kind: 'layer', tier: 2 },
  { id: 'data', text: flow.input.label, kind: 'io', tier: 0 },
  { id: 'log', text: flow.log.label, kind: 'io', tier: 0 },
  { id: 'spectrum', text: flow.output.label, kind: 'io-end', tier: 2 },
]
const spelt = flow.spelt.split(' ').map((w) => (/^[A-Z]/.test(w) ? `<b>${w[0]}</b>${w.slice(1)}` : w)).join(' ')

// where a point of the object's frame falls on screen for `pose` (the stage's camera: 50° high; `aspect` wide)
function project(p) {
  const P = props.pose; if (!P) return null
  const D = Math.PI / 180, y = (P.yaw || 0) * D, q = (P.pitch || 0) * D, at = P.at || [0, 0, 0]
  const cam = [at[0] + P.dist * Math.sin(y) * Math.cos(q), at[1] + P.dist * Math.sin(q), at[2] + P.dist * Math.cos(y) * Math.cos(q)]
  const f = [at[0] - cam[0], at[1] - cam[1], at[2] - cam[2]], fl = Math.hypot(...f); f.forEach((v, i) => { f[i] = v / fl })
  const r = [-f[2], 0, f[0]]; const rl = Math.hypot(...r) || 1; r[0] /= rl; r[2] /= rl
  const u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
  const d = [p[0] - cam[0], p[1] - cam[1], p[2] - cam[2]]
  const z = d[0] * f[0] + d[1] * f[1] + d[2] * f[2]; if (z <= 0.1) return null
  const t = Math.tan(25 * D)
  return [0.5 + (d[0] * r[0] + d[1] * r[1] + d[2] * r[2]) / (z * t * props.aspect) / 2, 0.5 - (d[0] * u[0] + d[1] * u[1] + d[2] * u[2]) / (z * t) / 2]
}
const stillAt = (aside) => {
  const P = placeAt(aside ? 1 : 0, OBJ), out = {}
  for (const [id, p] of Object.entries(L.anchors)) out[id] = project(toObject(p, P))
  for (const [id, p] of Object.entries(W)) out['w-' + id] = project(toObject(p, P))
  return out
}
const still = computed(() => stillAt(props.aside))

const pins = reactive({})
const levels = reactive({ show: 1, aside: 0 })
const lit = reactive(new Array(12).fill(0))
const flash = ref(0)
const live = ref(false)
// what stands under the slide (the stage marks <html>): while the world runs, the words wait for its pins
const world = ref(false)
const readLayer = () => { world.value = /^world/.test(document.documentElement.dataset.stageLayer || '') }
let quiet = 0, watcher = null
function onPin(e) {
  const d = e.detail; if (d?.name !== props.of) return
  for (const [id, p] of Object.entries(d.pins || {})) pins[id] = p
  if (d.levels) Object.assign(levels, d.levels)
  live.value = true
  clearTimeout(quiet)
  // no frame for a while (the world hidden, or resting under a plate): back to the still's places
  quiet = setTimeout(() => { live.value = false }, 1500)
}
function onWords(e) {
  const d = e.detail; if (d?.name !== props.of) return
  for (const [id, p] of Object.entries(d.pins || {})) pins['w-' + id] = p
  if (d.lit) for (let i = 0; i < 12; i++) lit[i] = d.lit[i] || 0
  flash.value = d.flash || 0
}
onMounted(() => {
  window.addEventListener('slidev-visuals:pin', onPin)
  window.addEventListener(WORD_EVENT, onWords)
  readLayer()
  watcher = new MutationObserver(readLayer); watcher.observe(document.documentElement, { attributes: true, attributeFilter: ['data-stage-layer'] })
})
onBeforeUnmount(() => { window.removeEventListener('slidev-visuals:pin', onPin); window.removeEventListener(WORD_EVENT, onWords); clearTimeout(quiet); watcher?.disconnect() })

const at = (id) => (live.value ? pins[id] : still.value[id]) || null
const lv = computed(() => (live.value ? levels : { show: world.value ? 0 : 1, aside: props.aside ? 1 : 0 }))
const place = (id) => { const p = at(id); return p ? { left: `${(p[0] * 100).toFixed(2)}%`, top: `${(p[1] * 100).toFixed(2)}%` } : { display: 'none' } }
// a terrace's words come up with it (the tools first); all go in the first part of the way back
const away = computed(() => 1 - smooth(lv.value.aside * 5))
const up = (tier) => smooth((lv.value.show - (0.3 + 0.2 * tier)) / 0.3) * away.value
// a dark halo round a part's name: the tools' second lines cross their terrace's front edge (in front of the tools the
// terrace is too shallow for two lines at 18 px), and the halo breaks the edge's line behind the words
const HALO = '0 0 3px rgba(0, 2, 6, 1), 0 0 7px rgba(0, 2, 6, 1), 0 0 12px rgba(0, 2, 6, 0.85)'
// a part's name: 0.8 at rest, full and white with a glow while its part is lit (at full strength where no world runs)
function partStyle(p) {
  const k = live.value ? Math.min(1, lit[p.li] * 1.4) : 0, rest = live.value ? 0.8 : 1
  const g = (a, b) => Math.round(a + (b - a) * k)
  return {
    ...place('w-' + p.id),
    opacity: up(p.tier) * (rest + (1 - rest) * k),
    color: `rgb(${g(207, 255)}, ${g(226, 255)}, 255)`,
    textShadow: `${HALO}${k > 0.02 ? `, 0 0 ${(12 * k).toFixed(1)}px rgba(150, 200, 255, ${(0.85 * k).toFixed(2)})` : ''}`,
  }
}
function otherStyle(o) {
  const k = o.id === 'spectrum' && live.value ? flash.value : 0
  return { ...place(o.id), opacity: up(o.tier), textShadow: `0 0 6px rgba(0, 2, 6, 0.95), 0 0 2px rgba(0, 2, 6, 1)${k > 0.02 ? `, 0 0 ${(12 * k).toFixed(1)}px rgba(150, 200, 255, ${(0.85 * k).toFixed(2)})` : ''}` }
}
// the title (the library's): top left while the form is at work; as it draws back the name goes out where it is and
// comes in, small, at its place left of the form
const HOME = [0.036, 0.045]
const titleStyle = computed(() => {
  const a = lv.value.aside, p = at('tag'), there = a > 0.5 && !!p
  const fade = a < 0.5 ? 1 - smooth(a / 0.22) : smooth((a - 0.8) / 0.2)
  return there
    ? { left: `${(p[0] * 100).toFixed(2)}%`, top: `${(p[1] * 100).toFixed(2)}%`, fontSize: '0.45em', transform: 'translate(-100%, -50%)', opacity: fade }
    : { left: `${HOME[0] * 100}%`, top: `${HOME[1] * 100}%`, fontSize: '1em', transform: 'none', opacity: fade }
})
const speltOn = computed(() => lv.value.aside < 0.5)
</script>

<template>
  <div class="agw" :class="{ on: shown }">
    <div v-for="o in others" v-show="up(o.tier) > 0.004" :key="o.id" class="agw-w" :class="`agw-${o.kind}`" :style="otherStyle(o)">{{ o.text }}</div>
    <div v-for="p in parts" v-show="up(p.tier) > 0.004" :key="p.id" class="agw-w agw-part" :class="`agw-${p.kind}`" :style="partStyle(p)">
      <div v-for="(line, i) in p.lines" :key="i">{{ line }}</div>
    </div>
    <div class="agw-title" :style="titleStyle">
      <div class="agw-name">{{ flow.name }}<div v-show="speltOn" class="agw-spelt" v-html="spelt" /></div>
    </div>
  </div>
</template>

<style>
.slidev-layout .agw { position: absolute; inset: 0; pointer-events: none; opacity: 0; transition: opacity 0.8s ease; text-transform: none; letter-spacing: 0; font-size: 16px; }
.slidev-layout .agw.on { opacity: 1; }
.agw-w { position: absolute; white-space: nowrap; line-height: 1.1; text-shadow: 0 0 6px rgba(0, 2, 6, 0.95), 0 0 2px rgba(0, 2, 6, 1); }
/* a part's name, at the 18 px floor: under its terrace's front edge (a gate, the agent's parts), or on the terrace in
   front of it (a tool); the lines centred on the part's column; 18.3 px, so no rounding reads it under 18 */
.agw-part { font-size: 18.3px; font-weight: 500; line-height: 1.04; text-align: center; }
.agw-under { transform: translate(-50%, 7px); }
.agw-tool { transform: translate(-50%, 0); }
/* a layer's name: left of the terrace's far left corner */
.agw-layer { transform: translate(-100%, -50%); font-size: 1.2em; font-weight: 700; color: #fff; letter-spacing: 0.03em; }
/* the input and the log: under their left end; the output: over its right end */
.agw-io { transform: translate(0, 0.3em); font-size: 1.2em; font-weight: 600; color: #fff; }
.agw-io-end { transform: translate(-100%, -110%); font-size: 1.2em; font-weight: 600; color: #fff; }
.agw-title { position: absolute; white-space: nowrap; text-shadow: 0 0 8px rgba(0, 2, 6, 0.95), 0 0 2px rgba(0, 2, 6, 1); }
.agw-name { position: relative; font-size: 1.7em; font-weight: 700; letter-spacing: 0.08em; color: #fff; line-height: 1.1; }
/* the spelt-out form: on the name's line, to its right (out of the name's own box, so the name alone moves with the form), at 18 px, set a little tighter so it ends clear of the frame's right edge */
.agw-spelt { position: absolute; left: 100%; bottom: 0.1em; margin-left: 0.7em; font-size: 0.665em; font-weight: 400; letter-spacing: -0.012em; line-height: 1.3; color: #b9d3ee; }
.agw-spelt b { color: #fff; font-weight: 700; }
</style>
