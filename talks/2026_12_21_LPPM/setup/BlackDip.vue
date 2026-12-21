<script setup>
// Lifted 2026-12-07 from talks/2026_00_00_MasterTalk/setup/BlackDip.vue @ 9ea9c10, unchanged.
// <BlackDip />: a fade through black on a slide's arrival, for a real change of place inside the world (storyboard v2's
// FB: Act 4's interiors → CERN's ring, Act 5's ring → the Europe map), where no clip covers the camera's cut. The page
// goes to black over `down` s, holds `hold` s (the slide's `space.path` moves the camera there, unseen), and opens over
// `up` s. The talk's own (4 Dec, Act 5); Act 3's and Act 4's changes of place went through a clip's black instead.
// Only the live slide plays it: the overview, the presenter's previews and print show the slide without it.
import { ref } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
const props = defineProps({ down: { type: Number, default: 0.7 }, hold: { type: Number, default: 0.9 }, up: { type: Number, default: 1.6 } })
const { $renderContext } = useSlideContext()
const nav = useNav()
const live = () => $renderContext?.value === 'slide' && !nav.isPrintMode?.value
const el = ref(null)
let anim = null
onSlideEnter(() => {
  if (!live() || !el.value?.animate) return
  anim?.cancel()
  const T = props.down + props.hold + props.up
  anim = el.value.animate([{ opacity: 0 }, { opacity: 1, offset: props.down / T }, { opacity: 1, offset: (props.down + props.hold) / T }, { opacity: 0 }],
    { duration: T * 1000, easing: 'linear', fill: 'forwards' })
})
onSlideLeave(() => { anim?.cancel(); anim = null })
</script>

<template><div ref="el" class="blackdip" aria-hidden="true" /></template>

<style>
.blackdip { position: absolute; inset: 0; z-index: 40; pointer-events: none; background: #000206; opacity: 0; }
</style>
