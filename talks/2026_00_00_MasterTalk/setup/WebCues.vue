<script setup>
import { onUnmounted } from 'vue'
import { onSlideLeave, useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import { whenEntered, music, musicClock } from 'slidev-addon-stage'
import { flareCosmos } from './cosmos.js'
import { swell } from './sfx.js'

// <WebCues /> on the web's slide (storyboard v2, beat 1.3), 4 Dec 2026:
//   - a low swell as the still breaks into grains (<StageTakeover>'s hold, 0.45 s in): 3 s up, 4 s down,
//     at `swellLevel` of the effects' level (setup/sfx.js, the stage's output);
//   - the flare through the cosmos's filaments on „Age of Wonder“'s climax: `music.accent` at file
//     281.0 s of wonder_out.m4a (piece 284.0 s, notes/storyboard-v2.md "Measured (B1)"), on the audio
//     clock, never the world's.
// The accent is cancelled when the slide is left (a step back to the zoom, or on to Cassini), and its
// call checks that this slide is still the one on screen and that the music really stands at the
// climax: on rc.5 an accent's call fires at once when its track stops sounding (a pause with P reads
// as no clock), so such a call arms again instead of flaring; a slide reached after the climax has
// passed (more than `late` s) does not flare. Only the audience's window plays or lights anything.
const props = defineProps({
  track: { type: String, default: 'wonder_out' },
  at: { type: Number, default: 281.0 },
  late: { type: Number, default: 3 },
  swellAt: { type: Number, default: 0.45 },
  swellLevel: { type: Number, default: 0.5 },
})
const { $renderContext, $page } = useSlideContext()
const nav = useNav()
const page = () => $page?.value ?? $page
const live = () => $renderContext?.value === 'slide' && !nav.isPresenter?.value && !nav.isPrintMode?.value
const here = () => nav.currentSlideNo?.value === page()

let cancel = null, timer = 0
function arm() {
  cancel?.()
  cancel = music.accent(props.track, props.at, {
    call: () => {
      if (!here()) return
      const now = musicClock(props.track)
      if (now == null || now < props.at - 0.5) { arm(); return }   // stopped or paused: wait for it to sound again
      if (now > props.at + props.late) return                       // reached long after the climax
      flareCosmos(1)
    },
  })
}
function stop() { cancel?.(); cancel = null; clearTimeout(timer); timer = 0 }

whenEntered(useIsSlideActive(), () => {
  if (!live()) return
  stop()
  timer = setTimeout(() => { if (here()) swell(props.swellLevel, 3, 4) }, props.swellAt * 1000)
  arm()
})
onSlideLeave(stop)
onUnmounted(stop)
</script>

<template><span class="web-cues" aria-hidden="true" /></template>
