<script setup>
// <BigNumber value="1.4 million" unit="CPU cores" at="tl" count />
//   value  the number as shown ("45,000", "1.4 million", "<1 ns", "1927")
//   unit   the word or two naming what it counts (light blue, under it)
//   at     tl | tr | bl | br (a corner, with a veil darkening it) | row (inside <NumberRow>) | c (centre, large)
//   count  count up from zero when the slide opens (quantities, never years)
//   veil   false to drop the corner's veil
// It fades in 0.6 s after the slide opens; print and overview show the value.
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
const props = defineProps({
  value: { type: [String, Number], required: true },
  unit: { type: String, default: '' },
  at: { type: String, default: 'tr' },
  count: { type: Boolean, default: false },
  veil: { type: Boolean, default: true },
  ms: { type: Number, default: 1800 },
})
const isActive = useIsSlideActive()
const { $renderContext } = useSlideContext()
const live = computed(() => $renderContext.value === 'slide')
const text = String(props.value)
// split "<prefix><number><suffix>": "1.4 million" -> 1.4, " million"; "45,000" -> 45000 (commas kept)
const m = text.match(/^([^0-9]*)([0-9][0-9,]*(?:\.[0-9]+)?)(.*)$/)
const target = m ? parseFloat(m[2].replace(/,/g, '')) : NaN
const decimals = m && m[2].includes('.') ? m[2].split('.')[1].length : 0
const commas = !!(m && m[2].includes(','))
const shown = ref(text)
let raf = 0
function fmt(v) {
  let s = v.toFixed(decimals)
  if (commas) s = Number(s).toLocaleString('en-US', { minimumFractionDigits: decimals, maximumFractionDigits: decimals })
  return m[1] + s + m[3]
}
function run() {
  cancelAnimationFrame(raf)
  if (!props.count || !m || !live.value || matchMedia('(prefers-reduced-motion: reduce)').matches) { shown.value = text; return }
  const t0 = performance.now() + 500
  const step = (now) => {
    const k = Math.min(1, Math.max(0, (now - t0) / props.ms))
    const e = 1 - Math.pow(1 - k, 4)
    shown.value = k >= 1 ? text : fmt(target * e)
    if (k < 1) raf = requestAnimationFrame(step)
  }
  shown.value = fmt(0)
  raf = requestAnimationFrame(step)
}
watch(isActive, (a) => { if (a) run() })
onMounted(() => { if (isActive.value) run() })
onUnmounted(() => cancelAnimationFrame(raf))
</script>

<template>
  <div v-if="veil && ['tl','tr','bl','br'].includes(at)" class="kit-veil" :class="at" />
  <div class="kit-num" :class="`at-${at}`">{{ shown }}<span v-if="unit">{{ unit }}</span></div>
</template>
