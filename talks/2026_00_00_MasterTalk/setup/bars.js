// A music file's downbeats (its bars file, written by videos/music/*.py: `downbeats` in file seconds, `heard`
// the stretches where the music marks them, `bar` in seconds), for cues set on the audio clock through
// music.accent (setup/FunnelMorph.vue, setup/DownbeatCue.vue). MasterTalk B3, 4 Dec 2026.
const cache = new Map()
export function loadBars(url) {
  if (!cache.has(url)) {
    const base = import.meta.env?.BASE_URL || '/'
    cache.set(url, fetch(base + url.replace(/^\//, '')).then((r) => r.json()).catch(() => ({ downbeats: [], heard: [], bar: 3.0005 })))
  }
  return cache.get(url)
}
export const heard = (g, d) => (g.heard || []).some(([a, b]) => d >= a && d <= b)
// the first downbeat at least `lead` s after `now` that the music marks; if that is more than `maxWait` s away,
// the first one of the grid. → [seconds, index] or null
export function nextDownbeat(g, now, { lead = 0.3, maxWait = 6.6 } = {}) {
  const after = (g.downbeats || []).map((d, i) => [d, i]).filter(([d]) => d >= now + lead)
  let pick = after.find(([d]) => heard(g, d))
  if (!pick || pick[0] - now > maxWait) pick = after[0]
  return pick || null
}
