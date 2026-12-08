<script setup>
// LPPM's own (8 Dec 2026; the owner: "maybe something cool schematic on AUGUSTAS erc diagram"): the owner's ERC
// Starting Grant proposal AUGUSTAS as a moving schematic, after LDFK's <AugustasDiagram> (the proposal's
// architecture figure redrawn, 1 Dec 2026). Three layers, bottom to top: deterministic physics tools, the agent that
// plans, calls the tools, verifies and documents, and the physicists who release or route back at four gates. LHCb
// data come in at the left, results leave at the right; under all, the provenance log fills as work is done.
// Packets of light: from the data into the tools, up to the agent, up to a gate; three of four pass and go on to the
// right, one is routed back down. Words: the layers' names, the input and the output only (the owner's grant for this
// slide: `onscreen: words` in deck.md). SVG with SMIL motion, so it runs without WebGL and in the PDF as a still.
const W = 900, H = 470
// layer bands (y top, height)
const L = { phys: [70, 70], agent: [200, 70], tools: [330, 70] }
const X0 = 150, X1 = 750
const gates = [255, 385, 515, 645]
// a packet's route: data → tools → agent → gate i → (pass: right along the top to results | back: down to the tools)
const route = (i, back) => {
  const gx = gates[i], ty = L.tools[0] + 35, ay = L.agent[0] + 35, gy = L.phys[0] + L.phys[1] + 30
  const start = `M 60 ${ty} L ${X0 + 30} ${ty} L ${gx - 40} ${ty} L ${gx - 20} ${ay} L ${gx} ${gy}`
  return back
    ? `${start} L ${gx} ${L.phys[0] + 50} L ${gx + 12} ${L.phys[0] + 60} L ${gx + 25} ${ay} L ${gx + 30} ${ty}`
    : `${start} L ${gx} ${L.phys[0] + 35} L ${X1 + 40} ${L.phys[0] + 35} L 845 ${ty}`
}
const packets = [
  { i: 0, back: false, begin: 0 }, { i: 1, back: false, begin: 1.6 }, { i: 2, back: true, begin: 3.2 },
  { i: 3, back: false, begin: 4.8 }, { i: 1, back: true, begin: 6.4 }, { i: 2, back: false, begin: 8.0 },
]
const logDots = Array.from({ length: 48 }, (_, k) => k)
</script>

<template>
  <div class="aug">
    <svg :viewBox="`0 0 ${W} ${H}`" class="aug-svg">
      <defs>
        <filter id="aug-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" /></filter>
      </defs>
      <!-- the three layers -->
      <g v-for="(b, k) in [L.phys, L.agent, L.tools]" :key="k">
        <rect :x="X0" :y="b[0]" :width="X1 - X0" :height="b[1]" rx="14" class="band" :class="['b' + k]" />
      </g>
      <!-- the four gates, between the agent and the physicists -->
      <g v-for="(gx, k) in gates" :key="'g' + k">
        <circle :cx="gx" :cy="L.phys[0] + L.phys[1] + 30" r="9" class="gate" />
        <circle :cx="gx" :cy="L.phys[0] + L.phys[1] + 30" r="9" class="gate-pulse">
          <animate attributeName="r" values="9;17;9" dur="3.2s" :begin="`${k * 0.8}s`" repeatCount="indefinite" />
          <animate attributeName="opacity" values="0.6;0;0.6" dur="3.2s" :begin="`${k * 0.8}s`" repeatCount="indefinite" />
        </circle>
      </g>
      <!-- in and out -->
      <text x="20" :y="L.tools[0] + 92" class="io">LHCb data</text>
      <text x="880" :y="L.tools[0] + 92" class="io" text-anchor="end">Results</text>
      <!-- the provenance log: a line of grains that fills -->
      <g>
        <circle v-for="k in logDots" :key="'l' + k" :cx="X0 + 6 + k * ((X1 - X0 - 12) / 47)" :cy="H - 20" r="2.2" class="log">
          <animate attributeName="opacity" values="0.12;0.12;0.9;0.5" keyTimes="0;0.4;0.5;1" dur="9.6s" :begin="`${(k / 48) * 9.6}s`" repeatCount="indefinite" />
        </circle>
      </g>
      <!-- the packets -->
      <g v-for="(p, k) in packets" :key="'p' + k">
        <circle r="7" :class="p.back ? 'pk back' : 'pk'" filter="url(#aug-glow)">
          <animateMotion :path="route(p.i, p.back)" dur="5s" :begin="`${p.begin}s`" repeatCount="indefinite" calcMode="linear" />
        </circle>
        <circle r="3.2" :class="p.back ? 'pkc back' : 'pkc'">
          <animateMotion :path="route(p.i, p.back)" dur="5s" :begin="`${p.begin}s`" repeatCount="indefinite" calcMode="linear" />
        </circle>
      </g>
      <!-- the layers' names last, over the packets -->
      <text :x="X0 + 18" :y="L.phys[0] + 42" class="lbl">Physicists</text>
      <text :x="X0 + 18" :y="L.agent[0] + 42" class="lbl">Agent</text>
      <text :x="X0 + 18" :y="L.tools[0] + 42" class="lbl">Physics tools</text>
    </svg>
    <div class="aug-name">AUGUSTAS
      <!-- the acronym spelt out (the owner, 8 Dec: "Show augustas acronym expanded"), its letters in white -->
      <div class="aug-full"><b>A</b>utonomous <b>U</b>niversal <b>G</b>enerative <b>U</b>nbiased <b>S</b>pectroscopy <b>T</b>oolkit for <b>A</b>nomaly <b>S</b>earches</div>
    </div>
  </div>
</template>

<style scoped>
.aug { position: absolute; inset: 0; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 1rem; }
.aug-svg { width: 86%; height: auto; overflow: visible; }
.band { fill: rgba(91, 147, 255, 0.07); stroke: rgba(156, 196, 255, 0.55); stroke-width: 1.5; stroke-dasharray: 2 5; stroke-linecap: round; }
.band.b0 { fill: rgba(255, 255, 255, 0.06); stroke: rgba(255, 255, 255, 0.7); }
.lbl { paint-order: stroke; stroke: #000206; stroke-width: 6px; fill: #fff; font-size: 26px; font-weight: 600; letter-spacing: 0.02em; }
.io { fill: #cfe2ff; font-size: 22px; }
.gate { fill: #000206; stroke: #fff; stroke-width: 2.5; }
.gate-pulse { fill: none; stroke: #9cc4ff; stroke-width: 1.5; }
.log { fill: #9cc4ff; }
.pk { fill: #9cc4ff; opacity: 0.8; }
.pkc { fill: #fff; }
.pk.back { fill: #5b6f8f; }   /* routed back: a dimmer blue (white or light blue, never gold: house rule) */
.pkc.back { fill: #9fb0c8; }
.aug-name { position: absolute; left: 2.2rem; top: 1.1rem; font-size: 1.5rem; font-weight: 700; letter-spacing: 0.08em; color: #fff; }
.aug-full { margin-top: 0.25rem; font-size: 0.92rem; font-weight: 400; letter-spacing: 0.01em; color: #b9d3ee; white-space: nowrap; }
.aug-full b { color: #fff; font-weight: 700; }
</style>
