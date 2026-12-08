<script setup>
// LPPM's own (8 Dec 2026). The owner's ERC Starting Grant proposal AUGUSTAS as a moving schematic, after LDFK's
// <AugustasDiagram> (the proposal's architecture figure redrawn, 1 Dec 2026). Second version, the same day (the owner:
// "Augustas slide more spectacular", "And detailed"): every part of the figure is on it and moves.
//   bottom  the deterministic physics tools (dataset assembly, calibration, the amplitude-model generator with its GPU
//           fit, anomaly statistics): no physics is computed by a language model;
//   middle  the agent's loop: plan → call tools → verify → document, a light going round it, calls down to the tools;
//   top     the physicists' four gates (analysis strategy, blind-stage results, unblinding, publication readiness), lit
//           one after another; at a gate a result is released or routed back (the dim packet);
//   left    LHCb's data in; right, the output as a spectrum: the three pentaquarks LHCb observed in 2019 solid, the four
//           more that heavy-quark symmetry predicts for hadron molecules dashed, filling in as the programme runs;
//   foot    the append-only provenance log, filling.
// Words by the owner's grant for this slide (`onscreen: words` in deck.md); no numbers. SVG with SMIL motion: it runs
// without WebGL, and prints as a still.
const X = [265, 390, 515, 640]
const tools = ['Datasets', 'Calibration', 'Amplitude fit · GPU', 'Anomaly statistics']
const loop = ['Plan', 'Call tools', 'Verify', 'Document']
const gates = ['Strategy', 'Blind results', 'Unblinding', 'Publication']
const hex = (cx, cy, r) => Array.from({ length: 6 }, (_, k) => { const a = Math.PI / 3 * k + Math.PI / 6; return `${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * Math.sin(a)).toFixed(1)}` }).join(' ')
const peak = (x, h) => `M ${x - 10} 392 C ${x - 4} 392, ${x - 4} ${392 - h}, ${x} ${392 - h} C ${x + 4} ${392 - h}, ${x + 4} 392, ${x + 10} 392`
const seen = [[768, 150], [800, 95], [816, 120]]
const predicted = [[846, 80], [868, 110], [892, 70], [918, 95]]
const logDots = Array.from({ length: 64 }, (_, k) => k)
// a result's way: tools → the agent → a gate → out to the spectrum; or back down at the third gate
const out = `M 640 395 L 640 270 L 640 150 L 700 150 C 730 150, 730 250, 752 300`
const back = `M 515 395 L 515 270 L 515 150 C 560 150, 575 230, 575 270 L 575 395`
</script>

<template>
  <div class="aug">
    <svg viewBox="0 0 980 551" class="aug-svg">
      <defs>
        <filter id="ag-glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="4" /></filter>
        <filter id="ag-soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.2" /></filter>
        <linearGradient id="ag-band" x1="0" x2="1"><stop offset="0" stop-color="#5b93ff" stop-opacity="0.16" /><stop offset="1" stop-color="#5b93ff" stop-opacity="0.04" /></linearGradient>
        <linearGradient id="ag-top" x1="0" x2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.14" /><stop offset="1" stop-color="#9cc4ff" stop-opacity="0.04" /></linearGradient>
      </defs>

      <!-- the three layers -->
      <rect x="190" y="108" width="510" height="88" rx="16" class="band top" />
      <rect x="190" y="224" width="510" height="92" rx="16" class="band" />
      <rect x="190" y="350" width="510" height="92" rx="16" class="band" />

      <!-- LHCb's data in: three streams into the tools -->
      <g v-for="k in 3" :key="'in' + k">
        <line x1="34" :y1="381 + k * 7" x2="190" :y2="381 + k * 7" class="stream"><animate attributeName="stroke-dashoffset" from="24" to="0" :dur="`${0.9 + k * 0.2}s`" repeatCount="indefinite" /></line>
      </g>

      <!-- the agent's calls down to the tools, and the way up to the gates -->
      <g v-for="(x, k) in X" :key="'c' + k">
        <path :d="`M 390 284 C 390 320, ${x} 320, ${x} 372`" class="call"><animate attributeName="stroke-dashoffset" from="0" to="-20" dur="1.2s" repeatCount="indefinite" /></path>
        <line :x1="x" y1="254" :x2="x" y2="166" class="up"><animate attributeName="stroke-dashoffset" from="0" to="20" dur="1.6s" repeatCount="indefinite" /></line>
      </g>

      <!-- the tools -->
      <g v-for="(x, k) in X" :key="'t' + k">
        <polygon :points="hex(x, 392, 21)" class="tool" />
        <polygon :points="hex(x, 392, 21)" class="tool-lit"><animate attributeName="opacity" values="0;0.9;0" dur="4.8s" :begin="`${k * 1.2}s`" repeatCount="indefinite" /></polygon>
        <text :x="x" y="432" class="small" text-anchor="middle">{{ tools[k] }}</text>
      </g>

      <!-- the agent's loop -->
      <path d="M 265 270 L 640 270" class="loop" /><path d="M 640 256 C 640 228, 265 228, 265 256" class="loop"><animate attributeName="stroke-dashoffset" from="0" to="20" dur="1.4s" repeatCount="indefinite" /></path>
      <g v-for="(x, k) in X" :key="'a' + k">
        <circle :cx="x" cy="270" r="14" class="node" />
        <text :x="x" y="304" class="small" text-anchor="middle">{{ loop[k] }}</text>
      </g>
      <circle r="17" class="ring" filter="url(#ag-soft)"><animateMotion path="M 265 270 L 640 270 C 640 214, 265 214, 265 270" dur="6s" repeatCount="indefinite" /></circle>
      <circle r="6" class="spark" filter="url(#ag-glow)"><animateMotion path="M 265 270 L 640 270 C 640 214, 265 214, 265 270" dur="6s" repeatCount="indefinite" /></circle>

      <!-- the physicists' gates -->
      <g v-for="(x, k) in X" :key="'g' + k">
        <rect :x="x - 11" y="139" width="22" height="22" rx="3" :transform="`rotate(45 ${x} 150)`" class="gate" />
        <rect :x="x - 11" y="139" width="22" height="22" rx="3" :transform="`rotate(45 ${x} 150)`" class="gate-lit" filter="url(#ag-soft)"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.3;0.45" dur="9.6s" :begin="`${k * 2.4}s`" repeatCount="indefinite" /></rect>
        <text :x="x" y="186" class="small" text-anchor="middle">{{ gates[k] }}</text>
      </g>

      <!-- results released to the right; one routed back -->
      <path :d="out" class="way" /><path :d="back" class="way dim" />
      <g v-for="b in [0, 3.2, 6.4]" :key="'o' + b">
        <circle r="8" class="pk" filter="url(#ag-glow)"><animateMotion :path="out" dur="4.8s" :begin="`${b}s`" repeatCount="indefinite" /></circle>
        <circle r="3.4" class="pkc"><animateMotion :path="out" dur="4.8s" :begin="`${b}s`" repeatCount="indefinite" /></circle>
      </g>
      <circle r="3.4" class="pkb"><animateMotion :path="back" dur="6.4s" begin="1.6s" repeatCount="indefinite" /></circle>

      <!-- the output: the spectrum, observed and predicted -->
      <line x1="750" y1="392" x2="945" y2="392" class="axis" />
      <path v-for="(p, k) in seen" :key="'s' + k" :d="peak(p[0], p[1])" class="peak" />
      <g v-for="(p, k) in predicted" :key="'p' + k">
        <path :d="peak(p[0], p[1])" class="ghost" />
        <path :d="peak(p[0], p[1])" class="peak new"><animate attributeName="opacity" values="0;0;1;1;0" :keyTimes="`0;${0.15 + k * 0.17};${0.25 + k * 0.17};0.95;1`" dur="16s" repeatCount="indefinite" /></path>
      </g>
      <text x="792" y="412" class="small" text-anchor="middle">observed</text>
      <text x="882" y="412" class="small" text-anchor="middle">predicted</text>

      <!-- the provenance log -->
      <circle v-for="k in logDots" :key="'l' + k" :cx="196 + k * 7.9" cy="478" r="2" class="log"><animate attributeName="opacity" values="0.1;0.1;1;0.45" keyTimes="0;0.45;0.5;1" dur="12.8s" :begin="`${k * 0.2}s`" repeatCount="indefinite" /></circle>

      <!-- words, over everything -->
      <text x="204" y="128" class="lbl">Physicists</text>
      <text x="204" y="244" class="lbl">Agent</text>
      <text x="204" y="370" class="lbl">Physics tools</text>
      <text x="34" y="420" class="io">LHCb data</text>
      <text x="750" y="238" class="io">Pentaquark spectrum</text>
      <text x="196" y="500" class="small">Provenance log</text>
      <text x="40" y="50" class="title">AUGUSTAS</text>
      <text x="40" y="74" class="full"><tspan class="cap">A</tspan>utonomous <tspan class="cap">U</tspan>niversal <tspan class="cap">G</tspan>enerative <tspan class="cap">U</tspan>nbiased <tspan class="cap">S</tspan>pectroscopy <tspan class="cap">T</tspan>oolkit for <tspan class="cap">A</tspan>nomaly <tspan class="cap">S</tspan>earches</text>
    </svg>
  </div>
</template>

<style scoped>
.aug { position: absolute; inset: 0; }
.aug-svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.band { fill: url(#ag-band); stroke: rgba(156, 196, 255, 0.6); stroke-width: 1.3; }
.band.top { fill: url(#ag-top); stroke: rgba(255, 255, 255, 0.75); }
.stream { stroke: #9cc4ff; stroke-width: 1.6; stroke-dasharray: 3 9; stroke-linecap: round; }
.call { fill: none; stroke: rgba(156, 196, 255, 0.55); stroke-width: 1.2; stroke-dasharray: 2 8; stroke-linecap: round; }
.up { stroke: rgba(255, 255, 255, 0.4); stroke-width: 1.2; stroke-dasharray: 2 8; stroke-linecap: round; }
.tool { fill: #04122c; stroke: #9cc4ff; stroke-width: 1.6; }
.tool-lit { fill: #cfe2ff; }
.loop { fill: none; stroke: rgba(156, 196, 255, 0.7); stroke-width: 1.4; stroke-dasharray: 4 6; }
.node { fill: #04122c; stroke: #cfe2ff; stroke-width: 1.8; }
.ring { fill: none; stroke: #fff; stroke-width: 2.4; }
.spark { fill: #fff; }
.gate { fill: #000206; stroke: #fff; stroke-width: 2; }
.gate-lit { fill: #fff; }
.way { fill: none; stroke: rgba(255, 255, 255, 0.16); stroke-width: 1; }
.way.dim { stroke: rgba(156, 196, 255, 0.12); }
.pk { fill: #9cc4ff; opacity: 0.85; }
.pkc { fill: #fff; }
.pkb { fill: #6f86ab; }
.axis { stroke: rgba(207, 226, 255, 0.7); stroke-width: 1.2; }
.peak { fill: rgba(156, 196, 255, 0.25); stroke: #fff; stroke-width: 1.8; }
.peak.new { fill: rgba(255, 255, 255, 0.3); }
.ghost { fill: none; stroke: rgba(156, 196, 255, 0.6); stroke-width: 1.1; stroke-dasharray: 3 4; }
.log { fill: #9cc4ff; }
.lbl { fill: #fff; font-size: 15px; font-weight: 700; letter-spacing: 0.03em; paint-order: stroke; stroke: #000206; stroke-width: 4px; }
.io { fill: #fff; font-size: 15px; font-weight: 600; }
.small { fill: #cfe2ff; font-size: 11.5px; letter-spacing: 0.01em; paint-order: stroke; stroke: #000206; stroke-width: 3px; }
.title { fill: #fff; font-size: 27px; font-weight: 700; letter-spacing: 0.08em; }
.full { fill: #b9d3ee; font-size: 13.5px; }
.cap { fill: #fff; font-weight: 700; }
</style>
