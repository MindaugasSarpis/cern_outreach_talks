# LPPM2026: LHCb Week and LHCb Vilnius — design

Talk: `talks/2026_12_21_LPPM` (worktree `.claude/worktrees/lppm`, branch `talk/lppm`).
Brief and the owner's answers: `talks/2026_12_21_LPPM/CLAUDE.md` (Brief, Decisions).

## Intent

A short slot at the Sixth Lithuanian Particle Physics Meeting (21 Dec 2026, hybrid, English)
that introduces two things: LHCb Week, held in Vilnius in September 2026, and the LHCb Vilnius
group. The audience is particle physicists with Lithuanian ties, undergraduates to professors;
they know the physics. What the owner wants from it (7 Dec): the room should "just be very
excited about LHCb in Lithuania".

## Goals

- The room and the Zoom viewers come out excited about LHCb in Lithuania.
- They see the week (the aftermovie), where Vilnius sits in LHCb (the globe), what the group
  works on (the SciFi and its light injection system) and who the group are (LDFK's honeycomb of portraits).
- About 12 minutes of talk, so the 15-minute slot keeps room for questions.

## Non-goals

- No report: no list of tasks, papers, grants or outreach events (that was LDFK, 2 Dec).
- Nothing on the CERN membership bid (its own slot; the owner: "no").
- No physics tutorial.

## Anti-goals (a failure even if it runs)

- Any number on screen (the owner: "no number on screen"); any title, slogan or statement.
- Any music beyond the aftermovie's own soundtrack (the owner: "no music (just the aftermovie)").
- A deck that stutters, echoes or turns to mush once shared to Zoom.
- Marketing or AI-sounding wording anywhere, notes included.

## Constraints

- Delivery: the owner's Mac (the owner, 7 Dec: "It will be my mac"), on the room's projector,
  and the same Mac shares to Zoom with "Optimize for video clip" and "Share sound" on (the
  owner: "optimized for video sharing"). Zoom then favours frame rate over sharpness: slow
  camera moves and large pictures survive; thin grains and small faces blur. The Mac runs the
  world and Zoom's encoder at once, so the world's load is kept under the house budget.
- The Mac lessons: Chrome, not Safari; the projector's HDMI chosen as the sound output before
  the deck opens (Licėjus, 2 Dec); `maxBufferWidth: 1920` (Innoday, a Retina laptop); the
  heaviest slide rehearsed on the Mac from the venue zip, start to end and back, logged in
  Status (Užsikrauk karjerai, 26 Oct). The only sound is a clip's (a `<video>` element), not
  Web Audio music, so the Licėjus failure (silent music, clips audible) does not apply.
- Engine: slidev-addon-stage v1.0.0-rc.7, then rc.8 (clip-first loading, a Safari audio unlock)
  when Home releases it. 16:9, `lang: en`.
- House rules: pictures and numbers only (here: pictures and names only), the cover's plain
  title the one exception; a name of a word or two for a thing shown (a city, a person, SciFi);
  one flow, no dust or pixel transitions (a fade through black only at a change of place); a
  clip ends and waits for the press (no `advance-on-end`); grain budget about 600k per slide;
  `stage.motion: floor` with recorded plates for a machine without WebGL.
- Fallbacks: the venue zip on a USB stick; a static PDF (`pnpm export`) as the last resort.
- Reuse with provenance; never edit another talk's directory.

## Approaches (considered on 7 Dec; the owner chose A)

- **A. The film first** (chosen). The aftermovie whole on the first press; its end hands over
  to the world: the globe, LHCb, SciFi, the people. Excitement from the
  first second; the end is quieter.
- B. The film in chapters, the world between them. Keeps the film's sound returning, but cuts
  a 2:28 film's own build and puts four clip cues through Zoom.
- C. The film last, as the close. Builds to the peak, but the first eight minutes are silent.

## The arc (about 11.5 min)

| # | What is on screen | On screen in words | Source to lift | min |
|---|---|---|---|---|
| 1 | The cover: a pentaquark in grains, turning slowly; a plain title and the owner's name | "LHCb in Lithuania"; "Mindaugas Šarpis, Vilnius University" | MasterTalk's `setup/pentaquark.js` (its slide 22's form, `pq5`); LDFK's cover for the name line | 0.3 |
| 2 | The aftermovie, whole, with its own sound, faded in from the cover (a change of place); it ends and holds its last frame | none | LDFK's opener (`lhcb_week_aftermovie.mp4`, LDFK's release) | 2.5 |
| 3 | Fade through black (a change of place) into the globe of LHCb's institutes forming, Vilnius last and brightest | none | MasterTalk slide 30 (`setup/globe.js`, Innoday's builder) | 1.5 |
| 4 | Fade through black (a change of place) into LHCb in its real geometry, lit part by part; the cavern floor; the 1.83 m person at the muon wall | none | MasterTalk slide 13 (the kit's `lhcb` plugin, `lhcb-dense`) | 1.5 |
| 5 | LHCb stays; everything but the SciFi dims, the SciFi stays white, the camera moves in on it | "SciFi" | MasterTalk slide 13's form, LDFK slide 8's `det` (SciFi white, the rest faint) | 1 |
| 6 | A SciFi frame going into the cavern (CERN's photo) | none | LDFK `public/figures/scifi.jpg` (`assets/photos/photos.toml`) | 0.5 |
| 7 | A module from end to end, down to its cold box; the light injection system writes the flag (`lis_flag_50.mp4`, silent) | none | MasterTalk slide 33, LDFK slide 9 | 0.7 |
| 8 | The module's end from its CAD model as grains; the light injection parts light up white, then a pulse of light runs from the laser along the fibre into the mats | "LIS" | LDFK slide 11 (`public/data/lis-module.bin`, `bake/lis_module.py`); the pulse is new | 1.5 |
| 9 | The group as LDFK's honeycomb of 3D hexagonal portraits, one click a year (2024, 2025, 2026, 2027); tiles fly to their places; the 2027 step brings Gustė and the open places | first names | LDFK slide 6: `setup/HexTeam.vue`, `HexTile.vue`, `team.ts`, `public/team/` (CSS 3D, no WebGL) | 2 |
| 10 | A still from the week (the hall, LDFK's `lw_hall.jpg`), held through the questions | none | LDFK `public/figures/lw_*.jpg` | 0.5 |
|   | Credits for licensed material in tiny print on slide 10 | | `assets/photos/photos.toml` | |

Total about 11.5 min. If long, slide 6 goes first, then slide 8's pulse. The SciFi and its light
injection system get four slides (the owner, 7 Dec: "need more on scifi lis"); the hexagonal
honeycomb is the group picture (the owner, 7 Dec: "need a group picture", "I mean the hex
interactive one from ldfk"). (The owner, 7 Dec: no road round Europe, no dive into Vilnius; both dropped.)

## Sound

Only the aftermovie's soundtrack (slide 2). `stage.sound` all off; no `StageSoundtrack`, no
`sfx.js`. The press that starts the film unlocks the audio (rc.8 adds a Safari unlock; the room
PC runs Chromium-class browsers anyway). Zoom needs "Share sound" ticked; that goes in the
venue checklist under Status.

## Zoom and the Mac

- Grain sizes and exposure raised over MasterTalk's where a slide reads as mush in a Zoom-like
  test (a 1280×720, 15–30 fps, ~1.5 Mbps H.264 re-encode of `pnpm talk record`'s MP4s).
- Camera moves slow and continuous; holds while names are up.
- Plates for every world slide (`pnpm talk record lppm --plates`), so a machine without WebGL
  still shows the flow.
- The heaviest slide (4, LHCb, about 450k grains) gets the Mac rehearsal with Zoom sharing on
  (house rule, "The show machine"); if it stutters, slide 4 becomes a recorded clip of itself
  (Innoday's `drop` precedent), the default for a heavy slide anyway.

## Facts

No numbers on screen; the notes cite facts for what the owner may say:
lhcb-week-vilnius, lhcb-week-vilnius-attendance-sources (the forecasts disagree: say "about
two hundred in the hall" at most), lhcb-vilnius-joined, lhcb-vilnius-associate-institute,
lhcb-vilnius-scifi-lis, lhcb-vilnius-students, lhcb-vilnius-work, lhcb-vilnius-racz,
lhcb-collaboration-sep-2026. Notes stay minimal (the owner does not use speaker notes): a line
on what the picture is, the sources, and `(~N min)`.

## Decided by the owner

- 15 min with questions; the room machine shared to Zoom, optimized for video; the aftermovie
  and photos; nothing on the membership bid; no number on screen; no music but the aftermovie;
  reuse the point cloud, the globe and the SciFi/LIS clip (7 Dec, Brief answers).
- No road round Europe and no dive into Vilnius (7 Dec).
- More on the SciFi and its light injection system; the group picture is LDFK's interactive
  honeycomb (7 Dec).
- Approach A, the film first (7 Dec).
- The cover: "some generic title with my name, maybe a pentaquark" (7 Dec). The title "LHCb in
  Lithuania" is the session's wording, from the owner's aim; the owner may change it.
- The presenting machine is his Mac (7 Dec).
- The aim: the room "very excited about LHCb in Lithuania" (7 Dec).

## Left to the builder

- How the lifted code lands in this talk (copy MasterTalk's `globe.js` and its data; the `lhcb` plugin is the kit's), and how slide 2's last frame hands to slide 3
  (a hold, then the fade through black).
- Slide 8's pulse is a new world mechanic: prototype it first (house rule §4.2) and show the
  owner before it stays. LDFK left open whether the module's CAD may be shown publicly; LDFK's
  deck showed it; the owner confirms.
- The honeycomb as LDFK had it (its `team.ts`: who, the year each joined, alumni as LDFK showed
  them), the names only (LDFK's Lithuanian roles dropped), laid out for 16:9. LDFK's next slide
  (the three directions, people picked out a click at a time) is not lifted.
- Grain sizes, poses and timings for the Zoom test.
