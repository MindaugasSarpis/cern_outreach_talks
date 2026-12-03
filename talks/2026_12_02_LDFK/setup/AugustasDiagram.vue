<script setup>
// <AugustasDiagram />: the owner's AUGUSTAS architecture figure (his ERC proposal, 1 Dec 2026) redrawn in the deck's
// own style (the owner: "can this be redrawn to fit the style of these slides?"). Same content, in English as his
// figure is: three layers, the four gates through layers 2–3, the input at the left, the outputs at the right, the
// tool calls between layers 1 and 2, the route back on rejection, the append-only provenance log under all.
</script>

<template>
  <div class="ag">
    <div class="io in"><b>LHCb trigger output</b><span>calibrated, offline-quality samples</span></div>
    <div class="core">
      <div class="layer l3"><b>Layer 3 — Human governance</b><span>physicists inspect the provenance bundle; release or route back at each gate</span></div>
      <div class="back"><svg class="sym" width="13" height="13" viewBox="0 0 12 12"><path d="M9.6 4.2A4 4 0 1 0 10 7.2M9.6 1v3.3H6.3" fill="none" stroke="currentColor" stroke-width="1.4"/></svg> route back on rejection</div>
      <div class="layer l2"><b>Layer 2 — Agent orchestration</b><span>plan → call tools → verify → document</span></div>
      <div class="calls"><svg class="sym" width="13" height="13" viewBox="0 0 12 12"><path d="M3.5 10V2M1.5 4l2-2 2 2M8.5 2v8M6.5 8l2 2 2-2" fill="none" stroke="currentColor" stroke-width="1.3"/></svg> logged tool calls / results</div>
      <div class="layer l1"><b>Layer 1 — Deterministic physics tools</b><span>dataset assembly · calibration · amplitude-model generator + GPU fit · anomaly statistics</span><span class="em">separately validated, fixed versions — no language model computes physics</span></div>
      <div class="gates">
        <div class="g" v-for="(t, i) in ['analysis strategy', 'blind-stage results', 'unblinding', 'publication readiness']" :key="i"><b>G{{ i + 1 }}</b><span>{{ t }}</span></div>
      </div>
    </div>
    <div class="io out"><b>Physics outputs</b><span>fits · limits<br>spectrum map<br>provenance bundles</span></div>
    <div class="log">append-only provenance log — every action recorded; any step rerunnable</div>
  </div>
</template>

<style scoped>
.ag { position: relative; display: grid; grid-template-columns: 7.5rem minmax(0, 1fr) 7.5rem; column-gap: 0.9rem; row-gap: 0.3rem; align-items: center; font-family: 'PT Serif', serif; }
.io { border: 1px solid rgba(125, 211, 252, 0.45); border-radius: 10px; background: rgba(4, 14, 36, 0.78); padding: 0.45rem 0.55rem; display: grid; gap: 0.2rem; text-align: center; position: relative; }
.io b { color: #fff; font-size: 0.98rem; line-height: 1.15; }
.io span { color: #b9d3ee; font-size: 0.94rem; line-height: 1.2; }
.io.in::after, .io.out::before { content: '→'; position: absolute; top: 50%; transform: translateY(-50%); color: #7dd3fc; font-size: 1.3rem; }
.io.in::after { right: -0.95rem; }
.io.out::before { left: -0.95rem; }
.core { position: relative; display: grid; gap: 0.2rem; padding-top: 3.2rem; }
.l3 span { max-width: 17rem; }
.back svg, .calls svg { display: inline-block; vertical-align: -0.1em; margin-right: 0.3em; }
.layer { border: 1px solid rgba(125, 211, 252, 0.45); border-radius: 10px; background: rgba(4, 14, 36, 0.78); padding: 0.4rem 0.7rem; display: grid; gap: 0.12rem; }
.layer b { color: #fff; font-size: 1rem; }
.layer span { color: #cfe3f7; font-size: 0.9rem; line-height: 1.25; }
.layer span.em { color: #7dd3fc; font-size: 0.94rem; }
.l3, .l2 { margin-right: 0; }
.back, .calls { color: #9fcbf2; font-size: 0.94rem; text-align: center; line-height: 1; }
.back { text-align: left; padding-left: 0.6rem; }
/* the four gates: thin vertical bars down through layers 3 and 2, their names above */
.gates { position: absolute; left: 40%; right: 0; top: 0; height: 12.4rem; display: grid; grid-template-columns: repeat(4, 1fr); pointer-events: none; }
.g { display: grid; justify-items: center; align-content: start; gap: 0.05rem; border-left: 0; position: relative; }
.g::after { content: ''; position: absolute; top: 2.95rem; bottom: 0; width: 2px; border-radius: 2px; background: rgba(125, 211, 252, 0.6); }
.g b { color: #7dd3fc; font-size: 0.92rem; line-height: 1; }
.g span { color: #b9d3ee; font-size: 0.9rem; line-height: 1.1; text-align: center; max-width: 4.8rem; }
.log { grid-column: 1 / -1; border: 1.5px dashed rgba(125, 211, 252, 0.6); border-radius: 10px; padding: 0.25rem 0.7rem; color: #cfe3f7; font-size: 0.9rem; text-align: center; }
</style>
