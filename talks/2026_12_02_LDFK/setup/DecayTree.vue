<script setup>
// <DecayTree kind="lc" /> or kind="sc": the two open-charm channels the group studies, as the decay topology an
// LHCb paper draws (2 Dec 2026, the owner: "Don't like decay diagrams in slide 20, please rework"). Both channels
// on one layout, left to right, levels aligned:
//   Λb⁰ → P_c⁺ K⁻;  P_c⁺ → (stable charm baryon or meson) + (the state that decays);  that state → charged + neutral
//   lc: P_c⁺ → Λc⁺ D̄*⁰,  D̄*⁰ → D̄⁰ π⁰/γ
//   sc: P_c⁺ → D̄⁰ Σc⁺,   Σc⁺ → Λc⁺ π⁰
// The searched-for P_c⁺ is a double line; the neutral the ECC method recovers is dashed and muted, „neatkurta“.
// Lines in SVG, labels in HTML with KaTeX (<Tex>), so screen and print are the same picture.
import { computed } from 'vue'
import Tex from './Tex.vue'

const props = defineProps({ kind: { type: String, default: 'lc' } })
const W = 380, H = 150
const T = computed(() => props.kind === 'sc'
  ? { title: '\\Lambda_b^0 \\to \\Sigma_c^+ \\, \\bar{D}^{0} \\, K^-', up: '\\bar{D}^{0}', mid: '\\Sigma_c^+', ch: '\\Lambda_c^+', nu: '\\pi^0' }
  : { title: '\\Lambda_b^0 \\to \\Lambda_c^+ \\, \\bar{D}^{*0} \\, K^-', up: '\\Lambda_c^+', mid: '\\bar{D}^{*0}', ch: '\\bar{D}^{0}', nu: '\\pi^0/\\gamma' })
// vertices and line ends, px in the W × H box; final states end at x = E, their names start at x = E + 8
const E = 304
const V0 = [62, 80], V1 = [146, 50], V2 = [232, 84]
const Y = { up: 14, ch: 64, nu: 96, k: 142 }
// the double line of P_c⁺: two strokes offset across its direction
const dx = V1[0] - V0[0], dy = V1[1] - V0[1], len = Math.hypot(dx, dy)
const off = [(-dy / len) * 2.2, (dx / len) * 2.2]
</script>

<template>
  <div class="dt-panel">
    <div class="dt-title"><Tex :v="T.title" /></div>
    <div class="dt" :style="{ width: W + 'px', height: H + 'px' }">
      <svg :width="W" :height="H" class="dt-svg">
        <line class="ln" :x1="38" :y1="V0[1]" :x2="V0[0]" :y2="V0[1]" />
        <line class="ln pc" :x1="V0[0] + off[0]" :y1="V0[1] + off[1]" :x2="V1[0] + off[0]" :y2="V1[1] + off[1]" />
        <line class="ln pc" :x1="V0[0] - off[0]" :y1="V0[1] - off[1]" :x2="V1[0] - off[0]" :y2="V1[1] - off[1]" />
        <line class="ln" :x1="V0[0]" :y1="V0[1]" :x2="E" :y2="Y.k" />
        <line class="ln" :x1="V1[0]" :y1="V1[1]" :x2="E" :y2="Y.up" />
        <line class="ln" :x1="V1[0]" :y1="V1[1]" :x2="V2[0]" :y2="V2[1]" />
        <line class="ln" :x1="V2[0]" :y1="V2[1]" :x2="E" :y2="Y.ch" />
        <line class="ln miss" :x1="V2[0]" :y1="V2[1]" :x2="E" :y2="Y.nu" />
        <circle class="vx" :cx="V0[0]" :cy="V0[1]" r="4" />
        <circle class="vx" :cx="V1[0]" :cy="V1[1]" r="3.2" />
        <circle class="vx" :cx="V2[0]" :cy="V2[1]" r="3.2" />
      </svg>
      <div class="lb mid" :style="{ left: '18px', top: V0[1] + 'px' }"><Tex v="\Lambda_b^0" /></div>
      <div class="lb mid pc" :style="{ left: '92px', top: '42px' }"><Tex v="P_c^+" /><span class="q">?</span></div>
      <div class="lb mid" :style="{ left: '178px', top: '87px' }"><Tex :v="T.mid" /></div>
      <div class="lb end" :style="{ left: E + 8 + 'px', top: Y.up + 'px' }"><Tex :v="T.up" /></div>
      <div class="lb end" :style="{ left: E + 8 + 'px', top: Y.ch + 'px' }"><Tex :v="T.ch" /></div>
      <div class="lb end miss" :style="{ left: E + 8 + 'px', top: Y.nu + 'px' }"><Tex :v="T.nu" /></div>
      <div class="note" :style="{ left: E + 8 + 'px', top: Y.nu + 14 + 'px' }">neatkurta</div>
      <div class="lb end" :style="{ left: E + 8 + 'px', top: Y.k + 'px' }"><Tex v="K^-" /></div>
    </div>
  </div>
</template>

<style scoped>
.dt-panel { background: rgba(4, 14, 36, 0.9); border: 1px solid rgba(125, 211, 252, 0.3); border-radius: 12px; padding: 0.4rem 0.6rem 0.5rem; }
.dt-title { color: #fff; font-size: 1.08rem; font-weight: 700; margin-bottom: 0.1rem; }
.dt { position: relative; margin: 0 auto; }
.dt-svg { position: absolute; left: 0; top: 0; overflow: visible; }
.ln { stroke: #9fdcff; stroke-width: 2.2; stroke-linecap: round; }
.ln.pc { stroke: #7dd3fc; stroke-width: 1.8; }
.ln.miss { stroke: #8a9bb3; stroke-dasharray: 6 5; stroke-width: 2; }
.vx { fill: #fff; }
.lb { position: absolute; color: #fff; font-size: 1.12rem; white-space: nowrap; line-height: 1; }
.lb.mid { transform: translate(-50%, -50%); }
.lb.end { transform: translate(0, -50%); }
.lb.pc { color: #7dd3fc; }
.lb.pc .q { margin-left: 0.15em; font-size: 0.95rem; }
.lb.miss { color: #a9b7ca; }
.note { position: absolute; font-size: 0.86rem; color: #a9b7ca; white-space: nowrap; line-height: 1; }
</style>
