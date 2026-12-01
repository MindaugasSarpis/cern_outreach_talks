<script setup>
// <DecayTree kind="lc" /> or kind="sc": the two open-charm channels the group studies, drawn as decay trees
// (1 Dec 2026, the owner: "give the decay topology of these two channels").
//   lc: Λb⁰ → Λc⁺ D̄*⁰ K⁻, with D̄*⁰ → D̄⁰ π⁰/γ (the neutral not reconstructed: the ECC method's case)
//   sc: Λb⁰ → Σc⁺ D̄⁰ K⁻, with Σc⁺ → Λc⁺ π⁰ (the same)
// The band marks the baryon–meson pair a P_c⁺ would decay to. Lines in SVG, labels in HTML with KaTeX (<Tex>),
// so screen and print are the same picture.
import { computed } from 'vue'
import Tex from './Tex.vue'

const props = defineProps({ kind: { type: String, default: 'lc' } })
const W = 400, H = 190
const T = computed(() => props.kind === 'sc'
  ? { top: '\\Sigma_c^+', mid: '\\bar{D}^{0}', sub: [['\\Lambda_c^+', 0], ['\\pi^0', 1]], subFrom: 'top' }
  : { top: '\\Lambda_c^+', mid: '\\bar{D}^{*0}', sub: [['\\bar{D}^{0}', 0], ['\\pi^0 / \\gamma', 1]], subFrom: 'mid' })
// positions, px in the 400 × 190 box
const P = { b: [34, 95], v: [92, 95], top: [190, 34], mid: [190, 95], k: [190, 158] }
const subY = computed(() => (T.value.subFrom === 'top' ? [14, 58] : [76, 118]))
const from = computed(() => P[T.value.subFrom])
</script>

<template>
  <div class="dt" :style="{ width: W + 'px', height: H + 'px' }">
    <svg :width="W" :height="H" class="dt-svg">
      <rect class="band" :x="P.top[0] - 30" :y="P.top[1] - 22" width="74" :height="P.mid[1] - P.top[1] + 44" rx="12" />
      <line class="ln" :x1="P.b[0] + 26" :y1="P.b[1]" :x2="P.v[0]" :y2="P.v[1]" />
      <line class="ln" :x1="P.v[0]" :y1="P.v[1]" :x2="P.top[0] - 30" :y2="P.top[1]" />
      <line class="ln" :x1="P.v[0]" :y1="P.v[1]" :x2="P.mid[0] - 30" :y2="P.mid[1]" />
      <line class="ln" :x1="P.v[0]" :y1="P.v[1]" :x2="P.k[0] - 22" :y2="P.k[1]" />
      <circle class="vx" :cx="P.v[0]" :cy="P.v[1]" r="3.5" />
      <line class="ln" :x1="from[0] + 38" :y1="from[1]" :x2="300" :y2="subY[0]" />
      <line class="ln miss" :x1="from[0] + 38" :y1="from[1]" :x2="300" :y2="subY[1]" />
    </svg>
    <div class="lb big" :style="{ left: P.b[0] + 'px', top: P.b[1] + 'px' }"><Tex v="\Lambda_b^0" /></div>
    <div class="lb" :style="{ left: P.top[0] + 'px', top: P.top[1] + 'px' }"><Tex :v="T.top" /></div>
    <div class="lb" :style="{ left: P.mid[0] + 'px', top: P.mid[1] + 'px' }"><Tex :v="T.mid" /></div>
    <div class="lb" :style="{ left: P.k[0] + 'px', top: P.k[1] + 'px' }"><Tex v="K^-" /></div>
    <div class="lb pc" :style="{ left: (P.top[0] + 7) + 'px', top: (P.top[1] + P.mid[1]) / 2 + 'px' }"><Tex v="P_c^+\,?" /></div>
    <div class="lb sub" :style="{ left: '334px', top: subY[0] + 'px' }"><Tex :v="T.sub[0][0]" /></div>
    <div class="lb sub miss" :style="{ left: '334px', top: subY[1] + 'px' }"><Tex :v="T.sub[1][0]" /></div>
    <div class="note" :style="{ left: '334px', top: subY[1] + 18 + 'px' }">neatkurta</div>
  </div>
</template>

<style scoped>
.dt { position: relative; margin: 0 auto; }
.dt-svg { position: absolute; left: 0; top: 0; overflow: visible; }
.ln { stroke: #9fcbf2; stroke-width: 1.6; }
.ln.miss { stroke-dasharray: 5 4; stroke: #6f8fb4; }
.vx { fill: #e8f6ff; }
.band { fill: rgba(125, 211, 252, 0.12); stroke: rgba(125, 211, 252, 0.55); stroke-width: 1.2; }
.lb { position: absolute; transform: translate(-50%, -50%); color: #fff; font-size: 1.15rem; white-space: nowrap; }
.lb.big { font-size: 1.3rem; }
.lb.sub { font-size: 1.05rem; color: #dbeafe; }
.lb.miss { color: #9bb3cf; }
.lb.pc { transform: translate(-50%, -50%); color: #7dd3fc; font-size: 1.1rem; }
.lb, .note { text-shadow: 0 0 6px rgba(2, 8, 22, 0.95); }
.note { position: absolute; transform: translate(-50%, 0); font-size: 0.94rem; color: #9bb3cf; white-space: nowrap; }
</style>
