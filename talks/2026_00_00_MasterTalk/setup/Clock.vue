<script setup>
import { watch } from 'vue'
import { onSlideEnter, useSlideContext, useNav } from '@slidev/client'
import { setClock } from './clock.js'

// <Clock :from="-25" :to="0" unit="ns" :run="20" />, <Clock :keys="[[0, -25], [1.5, 0]]" unit="ns" />,
// or <Clock off />:
// sets the talk's one running clock when this slide becomes the current one.
// Only the live slide (and the presenter view) steers it; the overview and
// the previews render every slide at once.
const props = defineProps({
  from: { type: Number, default: 0 },
  to: { type: Number, default: undefined },
  unit: { type: String, default: 'ns' },
  run: { type: Number, default: 0 },
  digits: { type: Number, default: 0 },
  off: { type: Boolean, default: false },
  keys: { type: Array, default: null },
  // (7 Dec) `click`: set from that click of the slide on, not on its arrival (the merged trigger slide: ms for HLT1,
  // then hours for HLT2 on its click)
  click: { type: Number, default: 0 },
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const steering = () => ['slide', 'presenter'].includes($renderContext?.value)
const set = () => setClock({ ...props, to: props.to ?? props.from })
onSlideEnter(() => {
  if (!steering()) return
  if (props.click > 0 && (nav.clicks?.value || 0) < props.click) return
  set()
})
if (props.click > 0) {
  watch(() => [nav.currentSlideNo?.value, nav.clicks?.value], ([n, k], old) => {
    if (!steering() || n !== ($page?.value ?? $page)) return
    if ((k || 0) >= props.click && (old?.[1] || 0) < props.click && old?.[0] === n) set()
  })
}
</script>

<template><span class="clock-step" aria-hidden="true" /></template>
