<script setup>
// <StepLater :after="4.5" :set="{ grid: 2 }" /> (MasterTalk, 7 Dec 2026, the visual review): on entry at click 0, the
// steps in `set`, `after` s of world time later (the kit's setStepLater, so a shots run's fast world keeps the timing).
// Slide 17: the grid's sites light while the camera draws back from the store, so "1 EB" arrives on the store and the
// sites it spreads to, not on a faint ball. Entered at a later click (a back-step), the slide's <StageSteps> clicks stand
// and nothing is set; a click before the time cancels it; back to click 0 the steps are set at once (<StageSteps> has
// just put its base back).
import { watch, onUnmounted } from 'vue'
import { onSlideLeave, useIsSlideActive, useSlideContext } from '@slidev/client'
import { whenEntered, setStepLater, setSteps } from 'slidev-addon-stage'
const props = defineProps({
  after: { type: Number, default: 4.5 },
  set: { type: Object, default: () => ({}) },
})
const { $clicks, $renderContext } = useSlideContext()
const active = useIsSlideActive()
const live = () => ['slide', 'presenter'].includes($renderContext?.value)
let cancels = [], armed = false
const stop = () => { cancels.forEach((c) => c?.()); cancels = [] }
whenEntered(active, () => {
  stop(); armed = false
  if (!live() || $clicks.value > 0) return
  armed = true
  for (const [name, step] of Object.entries(props.set)) cancels.push(setStepLater(name, step, props.after))
})
watch($clicks, (k) => {
  if (!active.value || !live()) return
  if (k > 0) stop()
  else if (armed) { stop(); setSteps(props.set) }
}, { flush: 'post' })
onSlideLeave(() => { stop(); armed = false })
onUnmounted(stop)
</script>

<template><span class="step-later" aria-hidden="true" /></template>
