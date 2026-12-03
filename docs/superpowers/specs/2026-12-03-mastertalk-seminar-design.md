# MasterTalk: the 90-minute seminar, built act by act on engine v1

Date: 2026-12-03. Status: approved by the owner, 3 Dec 2026 (relayed by the Home session).
Talk: `talks/2026_00_00_MasterTalk` on `talk/mastertalk` (worktree `.claude/worktrees/mastertalk`).
Engine: `MindaugasSarpis/presentation_tools` (renamed from slidev-videos), branch `feat/engine-v1`,
tag `v1.0.0-rc.1`; its design is `docs/superpowers/specs/2026-12-02-engine-v1-design.md` there.
Both repos are public: no private context here.

## 1. What the owner asked for

- 2 Dec: "mastertalk, which should be ~1.5h talk introducing CERN from zoomout to the edge of the
  universe (full length) and then gradual introduction to CERN, particle physics, it's knowledge
  transfer. Like a full scale seminar." Also: "we can use this mastertalk as a test bench for the engine".
- 3 Dec: audience **general public, in English**.
- 3 Dec, what success is: "that it was the most incredible presentation they have seen and their mind is
  blown (I got quite a few reactions like this for 10 years now)".
- 3 Dec, the moments that got those reactions: "the zoomout from the building to the universe, LHCb
  detector (thank_you clip), 3d space views, view of mars surface (but that's licenced, can't use
  anymore), cassini video is always great, but also lhcb geometry and collision you built with matched
  audio effects is great".
- 3 Dec: no date; maybe the Vilnius Lyceum "in the next few weeks or early next year"; "so we have time
  for iterations". Approach chosen: act by act (C below).

The 26 Oct "master deck" idea still holds: venue talks are cut from the master (`notes/master.md`).

## 2. Goals, non-goals, anti-goals

Goals
1. A 90-minute English seminar for a general audience that lands "mind blown" more than once, not only
   at the open and the close.
2. Built and deployed act by act; the owner watches each act and reacts before the next.
3. Every heavy moment survives a venue machine through engine v1 (plates, the check, R, sound).
4. Each new 3D piece is built so the engine can take it as an element (plans 2–3 lift them).

Non-goals
- Speaker notes or spoken scripts (owner, 24 Oct: none; keep existing notes and fact ids).
- Changing any other talk.
- A Lithuanian version now (a Lyceum cut comes later, from the master).

Anti-goals
- Slides of text; explanation on screen. House rule: no title or section slides, titles or statements (the
  owner narrates); on screen only numbers with their unit or a word naming them, and a name of a word or
  two for a thing shown. White or light blue, never gold. Licence credits in tiny print on the last slide.
- Synthetic-looking imagery where a real photo or real data exists.
- Marketing lines anywhere (captions, headlines, notes): say plainly what is shown.
- Anything that advances without a press; a live heavy finale on a laptop (record it).
- Too many slides (the first Užsikrauk karjerai deck was rejected for that): one strong moment per
  minute or two, not a slide every 20 s.
- Committee-written words: on-screen words are few and checked against `research/facts.jsonl`.

## 3. Approaches

| | Approach | Trade-off |
|---|---|---|
| A | Talk first on rc.1 with talk-owned code, lift into the engine after | fastest full deck; repeats the copy-paste problem; nothing to see until the end |
| B | Engine plans 2–3 first, then the talk on v1.0 | cleanest; weeks before a new slide |
| **C** | **Act by act: each act's engine pieces and slides together, deployed for review** | **owner sees the spectacle every week or so; the engine grows from real slides; finished acts can be cut for the Lyceum** |

Picked: C (owner, 3 Dec: "so we have time for iterations").

## 4. The seminar (proposal; the owner shapes it act by act)

Minutes are targets. Each act names its "mind blown" moment and what it reuses.

| Act | Min | What the audience sees | The moment | Reuses / new |
|---|---|---|---|---|
| 1 Out | ~15 | From the building, the full zoom out: city, Earth, Moon, Mars, Saturn with Cassini's ring dives, the Sun, the galaxy, the Local Group, the cosmic web, the edge of the observable universe; one number per scale | the zoom itself, full length, and Cassini | the owner's SpaceEngine zoom edits (`vilnius_zoom`, `nftmc_zoom_web`, `licejus_web`, `vu_ff_zoom`), `cassini_grand_finale.mp4` (3:41), `webb_reel.mp4`; NASA Mars imagery in place of the licensed `mars_surface.mp4`; the engine's scale axis (design §6.9) for 3D space views between clips |
| 2 In | ~15 | Back from the cosmic web to one atom, then the funnel through 13.8 billion years to protons and quarks: "what is everything made of" | the web breaking into grains and the funnel | Karjera/Innoday web-to-grains takeover and `expansion_funnel.webm`; quark recipes (Tokyo/Licėjus) |
| 3 The machine | ~20 | CERN from above, the 27 km tunnel, a dipole, then LHCb in its real geometry, a person for scale, a real collision with its sound matched to the hits; LHCb's people; `lhcb_thanks` | the LHCb geometry and the collision with sound | the LHCb plugin geometry, the collision builder and its synthesised sound, `lhcb_thanks.mp4`, LHCb's people clip; needs the engine's one renderer and show clock (plan 2) |
| 4 The answer | ~20 | How one collision becomes data (trigger, data centre, open data), then the pentaquark discovery: dots filling the J/ψp histogram, the 2019 peaks, the Dalitz plot in 3D; Vilnius's part | the peaks appearing out of the dots, the Dalitz fly-over | the pilot's stations (readout, HLT1, HLT2, grid), Tokyo's data-taking take + `jpsip-2019-fit.json`, `Dalitz3D` + `dalitz-2019.json`; elements `data-taking`, `dalitz-3d` (plan 2) |
| 5 What it gave | ~15 | Knowledge transfer: the web and the first server, the touchscreen, hadron therapy, detectors in medicine (PET, Timepix), superconducting magnets, White Rabbit; each tied to the physics problem that forced it | the first website on the first server; a strand from a detector to a hospital | Innoday's inventions and strands, OpenData's first-website still |
| Close | ~5 | The LHCb → FCC finale: LHCb's point cloud, the beams, out to the LHC and the FCC, "Thank you" out of a collision | the finale with its sound | element `finale-lhcb-fcc` (recorded, mix on a cue sheet), English words |

Total about 90 minutes. The Lyceum cut (later): Acts 1, 3 and the close, Lithuanian, ~30 min.

## 5. How each act is built (the loop)

For act N:
1. **Brief** from the owner's reaction to act N−1 (and this table). Facts first from
   `research/facts.jsonl`; new facts through the talk-research skill, each with a source.
2. **Storyboard**: slide list, the moment, the timing, the assets, licences. Short; the owner may
   answer in one line.
3. **Engine pieces** the act needs, built in `presentation_tools` (`feat/engine-v1`) as elements or engine
   features, each with tests and a recording recipe; released as `v1.0.0-rc.N` when the act needs them.
4. **Slides** in the talk, pinned to that rc; plates recorded (`talk record --plates`); the check
   (Shift+C) passes on the workstation.
5. **Deploy** to Pages (green run + 200, the house rule) and send the owner the link with the act's
   start slide and what to try (keys, R, Shift+C).
6. **React**: the owner's words go into the talk's CLAUDE.md Decisions; fixes before the next act.

Order: Act 1 first (the moment the owner knows works), then the close (the finale and "thank you":
it frames the whole), then Act 3, Act 4, Act 2, Act 5. The deck is playable start to end from Act 1 on;
an unbuilt act is one still from its source (no title card: the owner narrates) until built.

## 6. Who does what

- **MasterTalk session** (outreach_talks, worktree `.claude/worktrees/mastertalk`, started with
  `pnpm talk session mastertalk`): storyboards, slides, research, recording, deploy. First job: bring
  `talk/mastertalk` up to date with main (204 commits behind) and re-pin to `v1.0.0-rc.1`.
- **Tools session** (presentation_tools): the engine pieces each act needs, via the engine plans 2–3,
  re-ordered to follow the acts; rc releases.
- **Home session**: briefs both, keeps them in step, relays the owner's reactions, keeps the decisions.

## 7. Constraints

- Engine rules: one heavy scene per slide within the grain budget; a heavy finale is a recording;
  accents on the audio clock; no advance-on-end; plates for every 3D slide.
- Video: 1080p H.264 web tier, −16 LUFS; re-cut clips get new names.
- Licences: NASA/ESA public domain or CC; SpaceEngine edits are the owner's; no `mars_surface.mp4`;
  CERN/LHCb images with their terms; every asset's source and licence in the talk's credits.
- The deck works from the web on a venue Windows laptop, from the zip on the Mac, at 1920×1080.
- Heavy renders through `flock /tmp/slidev-stage-shots.lock`, one at a time.

## 9. Decisions after the builder check (3 Dec; "call" = the Home session's, the owner can overrule)

- **The spine.** The acts follow the owner's 2 Dec order (out, then CERN, particle physics, knowledge
  transfer). Call: the pilot's "one collision" becomes the thread *inside* Acts 3–4: the collision is
  followed from the beam pipe through the detector, the trigger and the data centre to its dot in the
  2019 peak; the pilot's stations 2–10 fold in there, stations 0–1 (the out-of-focus peak, the dive) give
  way to Act 1; "the camera always follows something" stays as a camera rule.
- **Act 1's zoom.** The full-length source exists: the owner's SpaceEngine edit from FTMC in Saulėtekis
  to the cosmic web, 4 min 27 s, 1080p (`videos/raw/spaceengine/nftmc_zoom.mp4`, with its
  `nftmc_zoom.motion.npy`). Call: FTMC is the master's building (the owner's own); a venue cut may swap in
  its own building's zoom (`zoomout_licejus_src.mp4` for the Lyceum). Stops along it (Mars, Saturn and
  Cassini, the galaxy) are cut in as real footage: NASA/ESA imagery (public domain) for Mars, the
  existing `cassini_grand_finale.mp4`, `webb_reel.mp4`; the engine's scale axis is used only as glue
  between real footage and for the grains takeover, never in place of real imagery. A new SpaceEngine
  render is not needed for Act 1; if the owner wants one later, it is his to make.
- **Review builds.** Call: each act is deployed on Pages at 1920×1080 with sound, recorded plates and the
  Shift+C check working; the owner watches on a laptop. "Act done" = deployed (green run + 200), shots
  reviewed, the owner's reaction recorded in the talk's CLAUDE.md.
- **Engine timing.** Call: the Tools session follows the act order; an act needing an engine piece
  waits for its rc (no talk-owned copies). Act 1 needs nothing beyond rc.1 except the grains takeover,
  which already exists in Innoday/Karjera code — it becomes the first element (`takeover`).
- **Facts.** New on-screen numbers are researched with sources and added to `research/facts.jsonl`
  (the talk-research skill), as for every talk.
- **Music.** The owner's earlier tracks (already in public decks) are reused; any new track needs its
  licence checked before it goes in the repo.
- **Language.** Call: no words baked into recordings except the finale's closing word, which is recorded
  per language (the engine's element recording takes the talk's words); on-screen words stay HTML so a
  Lithuanian cut swaps them.

## 8. Left to the builder

Slide counts per act; which zoom edit (or a new one) carries Act 1 at full length; the exact NASA Mars
imagery; the order of the inventions in Act 5; how the pilot's twelve stations fold into Acts 3–4; the
music (the owner's earlier choices first: Starfire, Age of Wonder).
