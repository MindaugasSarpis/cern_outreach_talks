<script setup>
// <Drone :level="0.22" />: Act 5's constant low drone under speech (storyboard v2: "No bed: the stage's low drone").
// Provenance: talks/2026_10_23_Innoday/setup/Drone.vue (23 Oct 2026), the voice moved into setup/sfx.js `drone()` on
// the stage's ctx.audio(); one voice held across consecutive Drone slides (no dip at each press), faded over 1.5 s
// when a slide without one comes. Only the audience's window sounds (ctx.audio() gives none elsewhere).
import { onUnmounted } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
import { drone, droneOff } from './sfx.js'
const props = defineProps({ level: { type: Number, default: 0.22 }, fadeIn: { type: Number, default: 3 } })
const { $renderContext } = useSlideContext()
const nav = useNav()
const live = () => $renderContext?.value === 'slide' && !nav.isPrintMode?.value
let tries = 0, timer = null
// before the stage's audio is ready (a direct load, before a press) try again for a few seconds
function start() { clearTimeout(timer); if (!drone(props.level, props.fadeIn) && tries++ < 20) timer = setTimeout(start, 500) }
onSlideEnter(() => { if (live()) { tries = 0; start() } })
onSlideLeave(() => { clearTimeout(timer); if (live()) droneOff() })
onUnmounted(() => clearTimeout(timer))
</script>

<template><span class="drone" aria-hidden="true" /></template>
