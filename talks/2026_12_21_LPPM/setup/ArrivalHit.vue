<script setup>
// LPPM's own (16 Dec 2026), slide 12: the detector's collision on the music's arrival (the owner, 16 Dec: "time the
// LHCb detector slide with a culmination in the audio (something like uzsikrauk karjerai) and a collision sound
// (clean, low-tone boom, but substantial)").
//
//   <ArrivalHit track="audio/starfire_lhcb.m4a" :hit="11.12" pulse="lppm-crossing" :at="12" />
//
// The slide's <StageSoundtrack :drop> starts `track` so that its arrival (`hit` s into it, where the boom is mixed in:
// scripts/starfire_lhcb.py) lands on the camera's arrival (`at` s into the slide), and the slide's `space.clock: music`
// keeps the world, and so the camera, on that track's time (Užsikrauk karjerai's accent missed because its collision
// ran on the world's clock, which a long frame left behind the music). The boom is in the file, so it sounds with the
// music to the sample on any machine. This sets off the detector's collision on the same second: the library's
// `lhcb-shaded` sends a debris front down the detector from the interaction point (its `pulse`, named `pulse` in
// space.json; lib/bus.js 'start', `cross` in the world's seconds, which on this slide keep the track's time: the
// crossing is now's world second plus the music's seconds left).
// Each entry of the slide is its own: the track counts only once it has been started on this visit (seen before its
// hit: back from slide 13 it plays on, far past it, until the drop starts it again).
// Without the music (no sound allowed yet, the track failed): the collision comes on the world's own second `at`
// (wall time). If the track's clock stands still while the slide is current (a file that never plays), the world is
// let go of it, so the camera does not wait for it.
// Only in the audience's window; nothing in print, the overview or the presenter's window. Never moves the slide on.
// The log (window.__lppmHit) is for the headless walk.
import { onBeforeUnmount } from 'vue'
import { useIsSlideActive, useNav, useSlideContext, onSlideLeave } from '@slidev/client'
import { whenEntered, musicClock } from 'slidev-addon-stage'
// the library's bus, the very module lhcb-shaded listens on (not in the addon's exports: reached by its path)
import { bus } from '../node_modules/slidev-addon-visuals/lib/bus.js'
import { useAudienceView } from './motion.js'

const props = defineProps({
  track: { type: String, required: true },
  hit: { type: Number, required: true },
  pulse: { type: String, required: true },
  at: { type: Number, required: true },
})
const LEAD = 0.25        // s before the hit the crossing is set, at its world second
const STUCK = 2          // s of wall time the track's clock may stand still before the world is let go of it
const nav = useNav()
const { $page } = useSlideContext()
const me = () => $page?.value ?? $page
const audience = useAudienceView()
const log = (o) => { if (typeof window !== 'undefined') (window.__lppmHit ||= []).push({ wall: performance.now(), ...o }) }
const world = () => globalThis.__stage?.state?.()?.elapsed ?? null

let raf = 0
function cross(left, w, how) {
  const at = w != null ? w + Math.max(0, left) : null
  if (at != null) bus.emit('start', { name: props.pulse, at: w, cross: at })
  log({ ev: 'cross', how, left, world: w, cross: at })
}
function visit() {
  cancelAnimationFrame(raf)
  const w0 = world(), t0 = performance.now()
  let armed = false, done = false, lastM = null, lastMAt = t0, released = false
  log({ ev: 'enter', world: w0 })
  const tick = () => {
    if (nav.currentSlideNo?.value !== me()) return
    const m = musicClock(props.track), w = world(), now = performance.now()
    if (m != null && !armed && m < props.hit - 2 * LEAD) { armed = true; log({ ev: 'armed', m, world: w }) }
    if (m !== lastM) { lastM = m; lastMAt = now }
    else if (armed && m != null && !released && now - lastMAt > STUCK * 1000) {
      released = true; globalThis.__stage?.space?.setClockSource?.(null); log({ ev: 'clock-released', m, world: w })
    }
    if (!done && armed && !released && m != null && m >= props.hit - LEAD) { done = true; cross(props.hit - m, w, 'music') }
    else if (!done && (!armed || released) && w != null && w0 != null && w - w0 >= props.at) { done = true; cross(0, w, 'world') }
    if (!done || (armed && !released)) raf = requestAnimationFrame(tick)
  }
  raf = requestAnimationFrame(tick)
}
whenEntered(useIsSlideActive(), () => { if (audience.value) visit() })
onSlideLeave(() => cancelAnimationFrame(raf))
onBeforeUnmount(() => cancelAnimationFrame(raf))
</script>

<template><span hidden aria-hidden="true" /></template>
