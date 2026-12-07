# LHCb Week and the LHCb Vilnius group (talks/2026_12_21_LPPM)

The notes for this talk. Sessions read this file first, then the root
CLAUDE.md. Keep it current: Status after each deploy, Decisions as the owner
makes them, Figures as they are checked. The repo is public: private context
(mail, contacts, drafts the owner shared) goes to
~/.local/share/outreach_talks/briefs/lppm.md, never here.

## Brief

- Event: the Sixth Lithuanian Particle Physics Meeting (LPPM2026), https://indico.cern.ch/e/LPPM2026.
  The programme has short overviews of the Lithuanian particle physics consortium, LHCb Week in
  Vilnius and Lithuania's bid for full CERN membership (its own slot), and short scientific talks.
- Date and slot: Mon 2026-12-21, afternoon session; talk ~15 min (questions in or out: asked).
- Venue and screen: room D401, NFTMC (Saulėtekio al. 3, Vilnius), hybrid with remote participants
  on Zoom. The owner's Mac on the projector, sharing to Zoom (optimized for video); 16:9.
- Audience: particle physicists with Lithuanian connections, undergraduates to professors. They
  know the physics; the talk tells the community story (LHCb Week, the group).
- Language: English for slides and notes (`lang: en`); chat with the owner in English.
- The owner's ask (7 Dec): introduce LHCb Week and the LHCb Vilnius group, a short talk of
  ~15 min, "not too many numbers".
- Look: slidev-addon-stage on toolkit v1.0.0-rc.7 (rc.8 to follow); palette classic. Few
  slides, each a picture with at most one number; one flow, no dust or pixel transitions.
- Over Zoom: light music and clips; a static PDF and the venue zip as fallbacks (LDFK, 2 Dec:
  Teams sharing lagged and echoed).
- Reuse, with provenance, never editing the other talks' directories: Innoday's LHCb point
  cloud with the 1.83 m person; the globe of LHCb institutes with Vilnius last (`setup/globe.js`);
  the SciFi module and `lis_flag_50.mp4`; LDFK's LHCb
  Week stills (`lw_*.jpg`) and group portraits (`public/team/`).
- Facts bank, first: lhcb-week-vilnius, lhcb-week-vilnius-attendance-sources (the attendance
  forecasts disagree), lhcb-vilnius-joined, lhcb-vilnius-associate-institute, lhcb-vilnius-racz,
  lhcb-vilnius-scifi-lis, lhcb-vilnius-students, lhcb-vilnius-work, lhcb-collaboration-sep-2026.
- Private context (the invitation, contacts): `~/.local/share/outreach_talks/briefs/lppm.md`.

Open questions (asked 7 Dec 2026, answered the same day: see Decisions; defaults in brackets):

1. Is ~15 min with questions or without? [15 min of talk, questions after]
2. Room PC or the owner's laptop, and who shares to Zoom? [web deck on the room's Windows PC,
   shared from it; the zip on a stick, the PDF as the last fallback]
3. Which LHCb Week photos and which group photos; has each person shown agreed? [LDFK's
   aftermovie stills and the portraits LDFK used, if the owner confirms consent]
4. Anything on the CERN membership bid? [nothing: it has its own slot; at most one line
   pointing to it]
5. The one thing to leave with? [Vilnius is now an LHCb institute with a young group that
   hosted LHCb Week; students can join]
6. Music: one bed, or silent over Zoom? [silent in the deck, one short clip with sound at most]

## Status

- Branch `talk/lppm`, worktree `.claude/worktrees/lppm` (`pnpm talk open lppm`)
- URL: https://mindaugassarpis.github.io/cern_outreach_talks/2026_12_21_LPPM/
- 7 Dec 2026: scaffolded (`pnpm talk new`, stage, classic), pinned to v1.0.0-rc.7 (the
  lockfile keeps the other talks' `path: /packages/stage` keys); `pnpm talk check lppm` ok.
  Brief filled; the owner answered the same day.
- 7 Dec 2026: design approved by the owner (`docs/superpowers/specs/2026-12-07-lppm-design.md`);
  build plan `docs/superpowers/plans/2026-12-07-lppm-build.md` (8 tasks). Next: Task 1. Bump to
  rc.8 when Home says.
- Not deployed yet. `pnpm talk deploy` records each deploy in
  `.git/talk-status/lppm.json`; `pnpm talk status` shows it.

## Arc

One line per slide: what it shows, what is said, how long.

1. Cover:

## Figures

Every number on a slide, with its source. Search the facts bank first
(`pnpm talk facts search <words>`); cite its ids in the slide notes as
`<!-- facts: id1, id2 -->`.

| Value | Claim | Source (URL) | Accessed | Fact id | OK / CHECK |
| ----- | ----- | ------------ | -------- | ------- | ---------- |

## Talk-owned code

Files of this talk's own (setup/, styles/, vite.config.ts) and what each does.
A piece a second talk needs moves to the shared kit instead of being copied.

## Decisions

The owner's decisions, dated, newest last.

- 2026-12-07 (session): toolkit v1.0.0-rc.7, the new engine, as MasterTalk; rc.8 (clip-first
  loading, a Safari audio unlock) when Home releases it. Undo: `pnpm talk pin lppm <ref>`.
- 2026-12-07 (session): palette `classic` for the scaffold; open to change in the brainstorm.
- 2026-12-07, the owner's answers to the Brief questions:
  1. 15 min with questions (so about 12 min of talk).
  2. Run on the room machine, shared to Zoom, "optimized for video sharing" (Zoom's
     "Optimize for video clip": motion over sharpness). The deck must hold up as a video stream.
  3. Pictures: the LHCb Week aftermovie and photos. (Consent per person: assumed as for LDFK's
     portraits; confirm when the people are chosen.)
  4. The CERN membership bid: no.
  5. Takeaway: not answered; the default stands (Vilnius is an LHCb institute since 2024, a
     young group, hosted LHCb Week; students can join).
  6. No number on screen, at all.
  7. No music; the aftermovie's own soundtrack is the only sound.
  8. Reuse the point cloud, the globe, Karjera's road and the SciFi/LIS clip: yes.
- 2026-12-07, the owner: the purpose, "just be very excited about lhcb in lithuania"; the story
  is approach A, the film first (`docs/superpowers/specs/2026-12-07-lppm-design.md`); the
  presenting machine is his Mac ("It will be my mac").
- 2026-12-07, the owner: no road round Europe, no dive into Vilnius (7 slides, about 10 min).
- 2026-12-07, the owner: "need more on scifi lis" (four slides: SciFi in LHCb, CERN's photo, the
  flag clip, the module's end with the light injection parts and a pulse); "need a group
  picture", "I mean the hex interactive one from ldfk" (LDFK's slide 6, the honeycomb by year).
- 2026-12-07, the owner: the cover is "some generic title with my name, maybe a pentaquark". The
  session's wording: "LHCb in Lithuania", "Mindaugas Šarpis, Vilnius University", over
  MasterTalk's pentaquark in grains. Undo: the cover's text in `deck.md`.

## Verify

```bash
pnpm talk check lppm     # videos:check, stage:check, a build into /tmp/talk-lppm/site
pnpm talk review lppm    # check, then shots of the changed slides and a contact sheet
pnpm talk ready lppm     # before the venue: lint --release, check, shots, preflight, venue --dry-run
```
