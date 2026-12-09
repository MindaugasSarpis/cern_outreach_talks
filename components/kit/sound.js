// The kit's sound: one continuous low bed for a whole talk, plus small
// event voices (a swell, a detector tick), all synthesised with Web Audio
// (no assets). Shared by <SoundBed> and the 3D scenes.
//
// The bed is the hadron space's hum (components/hadron-space/sound.js) made
// talk-long: a 55 Hz drone, two sawtooths 5 cents apart (the second at 0.4)
// and a sine an octave up for laptop speakers, through a low-pass that
// breathes on a slow LFO. Its level follows the slide (setBed); it peaks
// near -16 dBFS at level 1, so it sits under speech.
//
// Autoplay policy: nothing sounds before the page has seen a key press or a
// pointer down (warm()). Every failure path returns quietly: a venue machine
// without an audio device must never show an error. `m` mutes everything
// (SoundBed binds it); muted() is shared so the scenes go quiet too.

let ctx = null, bus = null, bed = null, isMuted = false, noiseBuf = null

function ac() {
  if (ctx) return ctx
  const AC = window.AudioContext || window.webkitAudioContext
  if (!AC) return null
  try {
    ctx = new AC()
    // one master bus with a gentle limiter, so stacked voices never clip
    const lim = ctx.createDynamicsCompressor()
    lim.threshold.value = -10; lim.knee.value = 6; lim.ratio.value = 12
    lim.attack.value = 0.003; lim.release.value = 0.25
    bus = ctx.createGain(); bus.gain.value = 1
    bus.connect(lim); lim.connect(ctx.destination)
  } catch { ctx = null }
  return ctx
}

export function warm() {
  const a = ac()
  if (a && a.state !== 'running') { try { a.resume().catch(() => {}) } catch {} }
  return a
}
export const ready = () => !!ctx && ctx.state === 'running'
export const muted = () => isMuted

function glide(p, t, v, s) {
  const cur = p.value
  p.cancelScheduledValues(t); p.setValueAtTime(cur, t); p.linearRampToValueAtTime(v, t + s)
}

const BED_PEAK = 0.085, F0 = 55

function buildBed(a) {
  const master = a.createGain(); master.gain.value = 0
  const filter = a.createBiquadFilter(); filter.type = 'lowpass'; filter.frequency.value = 200; filter.Q.value = 1.6
  const sawA = a.createOscillator(); sawA.type = 'sawtooth'; sawA.frequency.value = F0
  const sawB = a.createOscillator(); sawB.type = 'sawtooth'; sawB.frequency.value = F0; sawB.detune.value = 5
  const gB = a.createGain(); gB.gain.value = 0.4
  const oct = a.createOscillator(); oct.type = 'sine'; oct.frequency.value = F0 * 2
  const gO = a.createGain(); gO.gain.value = 0.35
  const fifth = a.createOscillator(); fifth.type = 'sine'; fifth.frequency.value = F0 * 3
  const gF = a.createGain(); gF.gain.value = 0.06
  const lfo = a.createOscillator(); lfo.frequency.value = 0.07
  const lfoG = a.createGain(); lfoG.gain.value = 45
  lfo.connect(lfoG); lfoG.connect(filter.frequency)
  sawA.connect(filter); sawB.connect(gB); gB.connect(filter)
  oct.connect(gO); gO.connect(filter); fifth.connect(gF); gF.connect(filter)
  filter.connect(master); master.connect(bus)
  for (const o of [sawA, sawB, oct, fifth, lfo]) o.start()
  return { master, filter, level: 0 }
}

// level 0..1.2 of the bed; secs to get there
export function setBed(level, secs = 2.5) {
  const a = ctx
  if (!a || a.state !== 'running') return
  try {
    if (!bed) bed = buildBed(a)
    bed.level = level
    const t = a.currentTime
    const v = isMuted ? 0 : BED_PEAK * level
    glide(bed.master.gain, t, v, secs)
    glide(bed.filter.frequency, t, 140 + 220 * Math.min(level, 1.2), secs)
  } catch {}
}

function noise(a) {
  if (noiseBuf) return noiseBuf
  const n = a.sampleRate * 3, b = a.createBuffer(1, n, a.sampleRate), d = b.getChannelData(0)
  for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1
  return (noiseBuf = b)
}

// a slow airy rise and settle (part cards, a scene's arrival): band-passed
// noise sweeping up over `secs`, with a soft low sine under it
export function swell(secs = 3.2, gain = 0.12) {
  const a = ctx
  if (!a || a.state !== 'running' || isMuted) return
  try {
    const t = a.currentTime
    const src = a.createBufferSource(); src.buffer = noise(a)
    const bp = a.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = 0.9
    bp.frequency.setValueAtTime(180, t); bp.frequency.exponentialRampToValueAtTime(1400, t + secs * 0.8)
    const g = a.createGain(); g.gain.setValueAtTime(0, t)
    g.gain.linearRampToValueAtTime(gain, t + secs * 0.75); g.gain.exponentialRampToValueAtTime(0.0001, t + secs * 1.35)
    const s = a.createOscillator(); s.type = 'sine'
    s.frequency.setValueAtTime(41, t); s.frequency.linearRampToValueAtTime(55, t + secs)
    const gs = a.createGain(); gs.gain.setValueAtTime(0, t)
    gs.gain.linearRampToValueAtTime(gain * 1.4, t + secs * 0.8); gs.gain.exponentialRampToValueAtTime(0.0001, t + secs * 1.4)
    src.connect(bp); bp.connect(g); g.connect(bus); s.connect(gs); gs.connect(bus)
    src.start(t); src.stop(t + secs * 1.4); s.start(t); s.stop(t + secs * 1.45)
  } catch {}
}

// a detector tick: a short click with a little pitch (a pixel hit, a
// coincidence); `pan` -1..1, `gain` small (stacked ticks go through the limiter)
let tickTimes = []
export function tick({ freq = 2400, gain = 0.05, pan = 0, decay = 0.035, maxPerSec = 24 } = {}) {
  const a = ctx
  if (!a || a.state !== 'running' || isMuted) return
  // at high rates the clicks thin out rather than pile up into noise
  const now = a.currentTime
  tickTimes = tickTimes.filter((x) => now - x < 1)
  if (tickTimes.length >= maxPerSec) return
  tickTimes.push(now)
  try {
    const t = a.currentTime
    const o = a.createOscillator(); o.type = 'triangle'
    o.frequency.setValueAtTime(freq, t); o.frequency.exponentialRampToValueAtTime(freq * 0.5, t + decay)
    const g = a.createGain(); g.gain.setValueAtTime(gain, t); g.gain.exponentialRampToValueAtTime(0.0001, t + decay)
    let out = g
    if (a.createStereoPanner) { const p = a.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, pan)); g.connect(p); out = p }
    o.connect(g); out.connect(bus)
    o.start(t); o.stop(t + decay + 0.01)
  } catch {}
}

export function setMuted(m) {
  isMuted = !!m
  if (bed && ctx) { try { glide(bed.master.gain, ctx.currentTime, isMuted ? 0 : BED_PEAK * bed.level, 0.4) } catch {} }
}
