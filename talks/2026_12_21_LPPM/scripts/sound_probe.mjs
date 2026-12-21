// The sound probe of 21 Dec 2026 (the soundtrack silent at LPPM2026, clips with sound).
// node sound_probe.mjs <scenario> <url> [autoplay policy], with
//   STAGE_LIB=<slidev-addon-stage>/bin/lib  SLIDEV_STAGE_CHROMIUM=<playwright chromium>  [BACKEND=d3d12]
//   [START=1] [UNTIL=15], inside `flock /tmp/slidev-stage-shots.lock`, the env's bin first on PATH.
// scenarios: single-click (one window, one click), pres-noclick (presenter window drives, the
// audience window never pressed), pres-click (one click in the audience window), pres-click-reload
// (the audience window reloaded on leaving slide 5, no press after).
// Two things make it honest about Chrome's autoplay rule: the policy is Chrome's own
// (document-user-activation-required; the stage's tools launch with no-user-gesture-required), and
// the page state is read through CDP Runtime.evaluate with userGesture: false (Playwright's
// page.evaluate runs as a user gesture and gives the page activation by itself).
const LIB = process.env.STAGE_LIB
const { launch, loadPlaywright } = await import(`${LIB}/chromium.mjs`)
const [scenario, url, policy = 'document-user-activation-required'] = process.argv.slice(2)
const pw = loadPlaywright('lppm sound probe').chromium
const chromium = {
  launch: (o) => pw.launch({ ...o, args: [...o.args.filter((a) => !/^--autoplay-policy/.test(a)), `--autoplay-policy=${policy}`] }),
  executablePath: () => pw.executablePath(),
}
const backend = process.env.BACKEND || 'd3d12'
const r = await launch({ backend, chromium, tool: 'lppm sound probe', options: { env: { ...process.env } } })
const ctx = await r.browser.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 })
const log = (...a) => console.log(new Date().toISOString().slice(11, 23), ...a)
log('renderer', r.renderer, 'policy', policy, 'scenario', scenario)

await ctx.addInitScript(() => {
  window.__media = new Set(); window.__plays = []
  const play = HTMLMediaElement.prototype.play
  HTMLMediaElement.prototype.play = function (...a) {
    window.__media.add(this)
    const name = (this.currentSrc || this.src || '').split('/').pop().slice(0, 40) || '(none)'
    const rec = { t: Math.round(performance.now()), name, music: this.dataset?.stageMusic === '1', muted: this.muted, res: 'pending' }
    window.__plays.push(rec)
    let p
    try { p = play.apply(this, a) } catch (e) { rec.res = 'throw ' + e.name; throw e }
    p?.then?.(() => { rec.res = 'ok' }, (e) => { rec.res = e.name })
    return p
  }
  window.__probe = () => {
    const el = (e) => ({
      name: (e.currentSrc || e.src || '').split('/').pop().slice(0, 40) || '(none)',
      paused: e.paused, muted: e.muted, t: +e.currentTime.toFixed(2),
      vol: +(e.__nativeVolume ?? e.volume).toFixed(3),
    })
    const music = [...window.__media].filter((e) => e instanceof HTMLAudioElement && e.dataset?.stageMusic === '1' && !/base64/.test(e.currentSrc || e.src || '') && (e.currentSrc || e.src)).map((e) => ({ ...el(e), dur: +(e.duration || 0).toFixed(1), ready: e.readyState, err: e.error?.code ?? null }))
    const clips = [...document.querySelectorAll('video')].filter((v) => v.currentSrc && (!v.paused || v.currentTime > 0)).map(el)
    return { hash: location.hash, active: navigator.userActivation?.hasBeenActive, music, clips }
  }
})
const sleep = (ms) => new Promise((res) => setTimeout(res, ms))
const watch = (p, tag) => p.on('console', (m) => { const s = m.text(); if (/StageSoundtrack|Unmut|autoplay|NotAllowed|play\(\)/i.test(s)) log(tag, 'console', m.type(), s.slice(0, 200)) })
const cdp = new Map()
const ev = async (p, expression) => {
  if (!cdp.has(p)) cdp.set(p, await ctx.newCDPSession(p))
  const r = await cdp.get(p).send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true, userGesture: false })
  return r.result.value
}
const state = async (p, tag, what) => {
  const s = await ev(p, 'window.__probe()')
  log(tag, what, JSON.stringify(s))
}
const plays = async (p, tag) => {
  const a = await ev(p, "window.__plays.filter((x) => x.name !== '(none)' && !/base64/.test(x.name)).map((x) => x.name + (x.music ? '[music]' : '') + (x.muted ? '[muted]' : '') + '=' + x.res)")
  log(tag, 'plays', JSON.stringify(a))
}
const ready = async (p) => { for (let i = 0; i < 180; i++) { if (await ev(p, 'window.__stage?.state?.().frames > 10')) return; await sleep(500) } log('no stage frames') }

const A = await ctx.newPage(); watch(A, 'AUD')
const two = /^pres/.test(scenario)
let P = null
const startAt = Number(process.env.START || 1)
await A.goto(`${url}#/${startAt}`, { waitUntil: 'load' }); await ready(A)
if (two) {
  P = await ctx.newPage(); watch(P, 'PRE')
  await P.goto(`${url}#/presenter/${startAt}`, { waitUntil: 'load' }); await sleep(4000)
}
const driver = P || A
// a press in the audience window (a click to go full screen, say)
if (scenario === 'single-click' || scenario === 'pres-click' || scenario === 'pres-click-reload') { await A.bringToFront(); await A.mouse.click(1275, 5); log('AUD click') }
if (P) await P.bringToFront()

const step = async (key, wait, what) => {
  await driver.keyboard.press(key); await sleep(wait)
  await state(A, 'AUD', what); if (P) await state(P, 'PRE', what)
}
const target = Number(process.env.UNTIL || 15)
let n = startAt
await state(A, 'AUD', `slide ${n}`)
while (n < target) {
  n++
  if (scenario === 'pres-click-reload' && n === 6) {
    await A.reload({ waitUntil: 'load' }); await ready(A); log('AUD reloaded at 5, no press after')
    if (P) await P.bringToFront()
  }
  const wait = n === 2 ? 7000 : n === 3 ? 6000 : n === 14 ? 26000 : n === 6 ? 5000 : 2500
  await step('ArrowDown', wait, `slide ${n}`)
}
await plays(A, 'AUD'); if (P) await plays(P, 'PRE')
await r.browser.close()
