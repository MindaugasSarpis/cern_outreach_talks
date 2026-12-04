// The talk's own sound effects, three Web Audio voices (notes/storyboard-v2.md, "The sound effects").
//
// Provenance (4 Dec 2026): the swell is the approach of components/lhc-opening/sound.js (commit 27e9837,
// 13 Oct 2026: a 38 Hz sine and its octave over brown noise low-passed at 140 Hz); the voice shape (a
// gain envelope per voice, nodes let go once silent) is talks/2026_11_18_Tokyo/setup/heartbeat.js's.
// What changed: no AudioContext of its own, ever. Every voice goes to the stage's output
// (`ctx.audio()` of a builder: `{ context, out }`, at the stage's effects level, under the master
// `+` `-` `0`, moved with the music to a new output on `devicechange`). Licėjus' venue failure on
// 2 Dec ("the entire soundtrack didn't work just the way effect") came from a context opened on the
// laptop's speakers before the HDMI. Before a press has unlocked audio, in the presenter's window
// and with `stage.sound: false` the stage gives none, and the voices stay silent.
//
//   swell(level, rise, fall)  38 Hz and its octave over brown noise under 140 Hz: up over `rise` s, down over `fall` s
//   settle(level)             a glide 92 → 36 Hz with its harmonics, 2 s, nothing above 200 Hz (Act 2's mesh, B3)
//   converge(chord)           three tones gliding into one chord, B minor by default (Act 2's proton, B3)

let source = null
// the cosmos builder hands over its ctx (setup/cosmos.js); a rebuilt world hands over the new one
export function useStageAudio(ctx) { if (ctx && typeof ctx.audio === 'function') source = () => ctx.audio() }
const audio = () => { try { return source ? source() : null } catch { return null } }

function brown(ac, secs) {
  const n = Math.round(ac.sampleRate * secs), buf = ac.createBuffer(1, n, ac.sampleRate), d = buf.getChannelData(0)
  let last = 0
  for (let i = 0; i < n; i++) { last = (last + 0.02 * (Math.random() * 2 - 1)) / 1.02; d[i] = last * 3.5 }
  const src = ac.createBufferSource(); src.buffer = buf; src.loop = true
  return src
}
// a voice's own gain into the stage's output, its nodes let go `after` s from now
function voice(a, level, after) {
  const ac = a.context, g = ac.createGain(); g.gain.value = level
  const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 200; lp.Q.value = 0.5
  g.connect(lp).connect(a.out)
  const nodes = [g, lp]
  setTimeout(() => { for (const n of nodes) { try { n.stop?.(); n.disconnect() } catch { /* gone */ } } }, (after + 0.3) * 1000)
  return { ac, g, nodes, t: ac.currentTime + 0.02 }
}

export function swell(level = 0.5, rise = 3, fall = 4) {
  const a = audio(); if (!a) return false
  const { ac, g, nodes, t } = voice(a, level, rise + fall)
  const sub = ac.createOscillator(); sub.type = 'sine'
  const oct = ac.createOscillator(); oct.type = 'sine'
  const octG = ac.createGain(); octG.gain.value = 0.3
  const noise = brown(ac, 4), lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 140; lp.Q.value = 0.7
  const noiseG = ac.createGain(); noiseG.gain.value = 0.5
  const env = ac.createGain()
  env.gain.setValueAtTime(0.0001, t)
  env.gain.exponentialRampToValueAtTime(0.7, t + rise)
  env.gain.exponentialRampToValueAtTime(0.0001, t + rise + fall)
  sub.frequency.setValueAtTime(36, t); sub.frequency.linearRampToValueAtTime(40, t + rise)
  oct.frequency.setValueAtTime(72, t); oct.frequency.linearRampToValueAtTime(80, t + rise)
  sub.connect(env); oct.connect(octG).connect(env); noise.connect(lp).connect(noiseG).connect(env)
  env.connect(g)
  for (const s of [sub, oct, noise]) { s.start(t); s.stop(t + rise + fall + 0.1) }
  nodes.push(sub, oct, octG, noise, lp, noiseG, env)
  return true
}

export function settle(level = 0.4) {
  const a = audio(); if (!a) return false
  const { ac, g, nodes, t } = voice(a, level, 2.2)
  for (const [k, amp] of [[1, 1], [2, 0.35], [3, 0.12]]) {
    const o = ac.createOscillator(), v = ac.createGain()
    o.type = 'sine'; o.frequency.setValueAtTime(92 * k, t); o.frequency.exponentialRampToValueAtTime(36 * k, t + 2)
    v.gain.setValueAtTime(0.0001, t); v.gain.exponentialRampToValueAtTime(amp, t + 0.08); v.gain.exponentialRampToValueAtTime(0.0001, t + 2)
    o.connect(v).connect(g); o.start(t); o.stop(t + 2.05)
    nodes.push(o, v)
  }
  return true
}

// B minor: B1, F♯2, D3 by default (Hz); three tones a fifth and more apart glide into it over `glide` s
export function converge(chord = [61.74, 92.5, 146.83], { level = 0.4, glide = 2.4, hold = 2.5 } = {}) {
  const a = audio(); if (!a) return false
  const { ac, g, nodes, t } = voice(a, level, glide + hold + 1.5)
  const starts = [chord[0] * 0.84, chord[1] * 1.19, chord[2] * 0.89]
  chord.forEach((f, i) => {
    const o = ac.createOscillator(), v = ac.createGain()
    o.type = 'sine'; o.frequency.setValueAtTime(starts[i], t); o.frequency.exponentialRampToValueAtTime(f, t + glide)
    v.gain.setValueAtTime(0.0001, t); v.gain.exponentialRampToValueAtTime(0.33, t + 0.6)
    v.gain.setValueAtTime(0.33, t + glide + hold); v.gain.exponentialRampToValueAtTime(0.0001, t + glide + hold + 1.5)
    o.connect(v).connect(g); o.start(t); o.stop(t + glide + hold + 1.55)
    nodes.push(o, v)
  })
  return true
}

// Act 4 (4 Dec 2026). `heartbeat`: talks/2026_11_18_Tokyo/setup/heartbeat.js (13–14 Nov: two low thumps 0.46 s apart, the
// first the heavier, 58 → 36 Hz, each with its octave so a small speaker carries it), one heartbeat a call, on the stage's
// output, so <HeartCue> can set each on a beat of the music. `tick`: Užsikrauk karjerai's setup/DataSfx.vue `click` (a
// band-passed noise tick, 12 ms, panned), the patter of grains landing in a plot (<LandingTicks>).
export function heartbeat(level = 0.8) {
  const a = audio(); if (!a) return false
  const ac = a.context, out = ac.createGain(); out.gain.value = level
  const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 220
  out.connect(lp).connect(a.out)
  const t = ac.currentTime + 0.02
  const thump = (t0, f0, f1, dur, gain) => {
    for (const [k, amp] of [[1, 1], [2, 0.38]]) {
      const o = ac.createOscillator(), v = ac.createGain()
      o.type = 'sine'; o.frequency.setValueAtTime(f0 * k, t0); o.frequency.exponentialRampToValueAtTime(f1 * k, t0 + dur * 0.6)
      v.gain.setValueAtTime(0.0001, t0); v.gain.exponentialRampToValueAtTime(gain * amp, t0 + 0.014); v.gain.exponentialRampToValueAtTime(0.0001, t0 + dur)
      o.connect(v).connect(out); o.start(t0); o.stop(t0 + dur + 0.05)
    }
  }
  thump(t, 58, 36, 0.42, 1.0)
  thump(t + 0.46, 66, 42, 0.32, 0.72)
  setTimeout(() => { try { out.disconnect(); lp.disconnect() } catch { /* gone */ } }, 1500)
  return true
}

let noiseBuf = null
export function tick({ f = 4000, q = 1.2, dur = 0.012, gain = 0.1, x = 0 } = {}) {
  const a = audio(); if (!a) return false
  const ac = a.context
  if (!noiseBuf || noiseBuf.sampleRate !== ac.sampleRate) {
    const n = ac.sampleRate; noiseBuf = ac.createBuffer(1, n, n)
    const d = noiseBuf.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1
  }
  const t = ac.currentTime + 0.01
  const s = ac.createBufferSource(); s.buffer = noiseBuf
  const bp = ac.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = f; bp.Q.value = q
  const g = ac.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(gain, t + 0.002); g.gain.exponentialRampToValueAtTime(0.0001, t + dur)
  const p = ac.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, x))
  s.connect(bp).connect(g).connect(p).connect(a.out)
  s.start(t, Math.random() * 0.9); s.stop(t + dur + 0.02)
  s.onended = () => { for (const n of [s, bp, g, p]) { try { n.disconnect() } catch { /* gone */ } } }
  return true
}
