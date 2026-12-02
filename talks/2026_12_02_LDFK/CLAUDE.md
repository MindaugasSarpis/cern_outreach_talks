# LHCb Vilnius 2026 m. ataskaita (talks/2026_12_02_LDFK)

The notes for this talk. Sessions read this file first, then the root
CLAUDE.md. Keep it current: Status after each deploy, Decisions as the owner
makes them, Figures as they are checked. The repo is public: private context
(mail, contacts, drafts the owner shared) goes to
~/.local/share/outreach_talks/briefs/2026-12-00-ldfk.md, never here.

## Brief

- Event: the LHCb Vilnius group's annual report to the Lithuanian Particle
  Physics Consortium (LDFK) council, covering 2026. Last year's report was
  given on 6 January 2026 (a PowerPoint deck, 37 slides).
- Structure asked by the consortium (26 Nov 2026, "as last year"): a report
  by the points of the 2026 plan, and a plan for 2027 by six points: 1 the
  group's name, leader and direction (one or two sentences); 2 organisational
  activity (cooperation with CERN's units and bodies); 3 direct participation
  in CERN's research, in running or upgrading an experiment; 4 projects on
  CERN topics; 5 scientific activity (directions, expected results, their
  publicity); 6 attracting young researchers and students, and work with
  them. The owner, the same day: "now only report for 2026", so this deck
  is the report, laid out by the six points; the 2027 plan is not in it.
- Slot: up to 10 min and a few minutes of questions, "a little more" for
  the LHCb group. `duration: 15min`; `pnpm talk map ldfk` gives the minutes,
  the 2:28 film and the 16 s module clip in them (14.7 on 27 Nov).
- Date: 2 December 2026, 14:10–14:30 (the owner, 1 Dec 2026); the directory was `2026_12_00_LDFK` until 1 Dec.
- Delivery: the consortium wants the file in its MS Teams folder „2026 m.
  grupių ataskaitos“ (the owner uploads the PDF).
- Venue and screen: unknown; 16:9.
- Audience: the consortium's council, and people from the ministry (the
  owner, 26 Nov 2026). The council knows CERN and the group; the ministry's
  people do not know the physics, so the notes carry a plain sentence for
  each term.
- Language: Lithuanian for slides and notes (`lang: lt`); chat with the owner in English
- Look: the shared theme with this talk's own kit (`styles/index.css`), over the stage: a silent
  world behind the report (the owner, 27 Nov 2026), a still of it under each PDF page.
- Must-haves (owner, 25 Nov 2026): the composition of the group; talks, papers,
  analysis and events; LHCb Week with the media reach and the aftermovie;
  what the students do, what the PhD students do, the group's
  contributions to the experiment; the hexagonal group picture of last year's
  deck, animated; a PDF as well.
- Must-haves (owner, 26 Nov 2026): the scientific directions highlighted; the
  light injection system highlighted; outreach on one slide; LHCb Week on a
  few slides; the paper with Rapševičiūtė, "highlighted in veritasium"; the
  LRT nomination for an award.

## Status

- 2 Dec 2026, 07:00: AUGUSTAS' full English title back on slide 25 (Decisions, 2 Dec, morning). Deployed
  with only the length check skipped: commit 8835296, `ready`'s other steps passed, Pages run 46813646776
  green, the URL and the PDF answer 200 (the live PDF is the committed one, 33 pages), the live walk
  passed all 27 slides. The slide's shot and PDF page looked at: the title on one line, no overflow.

- 2 Dec 2026, 05:00: slide 20's decay diagrams redrawn (Decisions, 2 Dec, morning). Deployed with only
  the length check skipped: commit 0303ca4, `ready`'s other steps passed, Pages run 46798897901 green,
  the URL and the PDF answer 200 (the live PDF is the committed one, 33 pages), the live walk passed all
  27 slides. A fresh subagent's look at the shot and the PDF page: physics and labels right, screen and
  PDF alike, nothing to change.

- 2 Dec 2026, 02:50: PHANTOM's „Mindaugas“, the new slide 19 (the 3D Dalitz plot, PRL 122 (2019)
  222001), slide 20's two decay trees with short panels, the AUGUSTAS diagram redrawn (Decisions, 1 Dec,
  night). 27 slides, 33 PDF pages, 19.2 min by the lint (its only error TIME-OVER). Deployed with only
  the length check skipped: commit 4ea47f9 (after 958cae2), `ready`'s other steps passed (check, shots,
  pages, preflight, venue), Pages run 46782186333 green, the URL and the PDF answer 200 (the live PDF
  has 33 pages with the new slides' text), the live walk passed all 27 slides. Known: the faint patch
  behind the moving forms in the PDF; Run 3's „metų pabaigoje“ as the owner had it.

- 1 Dec 2026, late night: the final pass and the five notes after it are live: commit 0060fed (after
  37f0733), Pages run 46736342334 green, the URL and the PDF answer 200, the live walk passed all 26
  slides; only the length check skipped (18.6 min by the lint). The three items then open are done in
  the entry above.

- 1 Dec 2026, night: moving forms, the split by kind, Neilas' 4,7, „sustabdytas“ (Decisions). 26 slides,
  32 PDF pages, 18.6 min by the lint. Deployed on the owner's "deploy, I will review again", only the
  length check skipped: commit 797c1a1, Pages run 46723277295 green, the URL and the PDF answer 200, the
  live walk passed all 26 slides.

- 1 Dec 2026, night: the owner's answers 3–7 and the VVT trolleybus (Decisions). Deployed with only the
  length check skipped: commit 54b82ce, Pages run 46718658723 green, the URL and the PDF answer 200, the
  live walk passed all 25 slides. 18.3 min by the lint.

- 1 Dec 2026, late night: the rename to 2026_12_02_LDFK, the flow and copy pass, the embassy photo,
  Ramūnas, VU's 55 k EUR (Decisions, 1 Dec, late night). 25 slides, 31 PDF pages, 18.3 min by the lint.
  Deployed on the owner's word with only the length check skipped (`talk deploy --ready-skip lint`;
  lint's only error was TIME-OVER): commit f776936, `ready`'s other steps passed (check, shots, pages,
  preflight, venue), Pages run 46713917715 green, https://mindaugassarpis.github.io/cern_outreach_talks/2026_12_02_LDFK/
  and its PDF answer 200, the live walk passed all 25 slides. The old /2026_12_00_LDFK/ URL no longer
  answers.

- 1 Dec 2026, night: the owner's lists of the group's 2026 items (Decisions, 1 Dec, night). 25 slides,
  31 PDF pages, 18.3 min by the lint (limit 15.8 for 15 min). Committed and pushed, NOT deployed (the
  coordinator: wait for the owner's choice on the length). `talk check` ok; shots of all 25 slides
  without overflow or page errors; a subagent's look at the four changed PDF pages, its fixes applied.
  Stills renumbered by copying for the new slide 16. The live site is still 2c732a1.

- 1 Dec 2026, late: the LRT clips, AUGUSTAS, slide 16's pictures, the dimmer close (Decisions, 1 Dec,
  late). 24 slides, 30 PDF pages. NOT deployed: `talk lint` stops on TIME-OVER, 17.6 min of notes and
  clips (5.1 min of clips) against the limit of 15.8 for `duration: 15min`, so `talk ready` and
  `talk deploy` refuse; skipping the lint step or raising `duration` is the owner's call, and cutting
  slides was not asked for. The live site is still 2c732a1. Checked: `talk check` ok, preflight ok
  (the LRT clips -16.1 and -16.3 LUFS, 4.3 and 5.3 Mbit/s), shots of all 24 slides without overflow
  or page or HTTP errors, three subagent looks at the changed PDF pages, their findings applied.
  Published on the release: `labas_rytas_lhcb.mp4`, `panorama_lhcb.mp4`, `lis_in_lhcb2.mp4`,
  `lhcb_to_fcc2.mp4`.

- 1 Dec 2026, evening: the 2027 finale (Decisions, 1 Dec, evening). 21 slides, 27 PDF pages, 14.8
  of 15 min. Deployed: commit 2c732a1, `talk ready` passed with nothing skipped, Pages run
  46688630243 green, the URL and the PDF answer 200, the live walk passed all 21 slides. Two
  subagent looks at the finale's PDF page, their findings applied. New on the release:
  `lhcb_to_fcc.mp4` (published 1 Dec). Not looked at: the live slide at the clip's end (the PDF
  page shows the same composition over the same last frame).

- 1 Dec 2026, the owner's sixteen notes of the day before the talk (Decisions, 1 Dec). 20 slides,
  26 PDF pages, 14.2 of 15 min. Deployed: commit c6553be (talk/ldfk with main merged in), `talk
  ready` passed with nothing skipped, Pages run 46655475758 green, the URL and the PDF answer 200,
  the live walk passed all 20 slides (tier 0). Shots of all 20 slides without overflow, page or
  HTTP errors; three subagent passes (the changed slides and the tiles, a recheck, the PDF's
  pages), their findings applied except the tiles under Open questions, 13. New on the release
  `videos-2026-12-00-ldfk`: `lis_in_lhcb.mp4` (published 1 Dec), with its frame strip and poster
  in `public/video-frames/`. The world's stills and the PDF are of this version.

- 27 Nov 2026, the EOSC study on slide 16 (Decisions, 27 Nov, the last entry). 19 slides, 25 PDF
  pages, 14.2 of 15 min. Deployed on the owner's word: commit 2b5f849, `talk ready` passed with
  nothing skipped, Pages run 45931716965 green, the URL and the PDF answer 200, the live walk
  passed all 19 slides. Slide 16 shot without overflow and looked at by a subagent, its findings
  applied; in the PDF the study's title stands on one line.

- 27 Nov 2026, the cover: Tokyo's three pictures of the pentaquark at station `hero` (Decisions,
  27 Nov, the last entry). 19 slides, 25 PDF pages, 14.2 of 15 min. Deployed on the owner's word:
  commit 9483cac, `talk ready` passed with nothing skipped, Pages run 45927837857 green, the URL
  and the PDF answer 200, the live walk passed all 19 slides. A framing pass by a subagent set the
  forms and the poses of slides 1, 2, 15 to 17 and 19; shots of all 25 frames without overflow or
  page errors. Not looked at by a reviewer after the last render: the PDF's first page.

- 27 Nov 2026, later: the owner's four follow-ups (Decisions, 27 Nov, the two entries after the
  first): Go Vilnius merged into 65 k EUR from the private sector, the communication report's
  media figures, no PhD slide, the aftermovie as the opener. 19 slides (25 PDF pages with the
  clicks), 14.2 of 15 min. Deployed on the owner's word: commit 6c63883, `talk ready` passed with
  nothing skipped, Pages run 45924086927 green, the URL and the PDF answer 200, the live walk
  passed all 19 slides. Shots of all 25 frames without overflow or page errors; two short
  subagent checks of the changed slides against the PDF, their findings applied.

- 27 Nov 2026: the owner's "improve it, and deploy", with a moving background, more on the light
  injection system and no sound (Decisions, 27 Nov). 20 slides (28 PDF pages with the clicks),
  14.7 of 15 min. Toolkit v0.11.0, the stage added. The open marks are off the slides: "Open
  questions" below is the list.
  Checked: `talk lint --release` 0 errors (14 WORDS, the LT-THOUSANDS on the article number);
  `talk check` ok (lockfile, videos:check, stage:check, build); shots of all 20 slides and every
  click of slides 2, 3 and 18 (28 frames) with the world running, none overflowing, no page or
  HTTP errors; the PDF's 28 pages each over the world's still, in PT Serif. Five subagent passes
  (two sheet reviews, two framing rounds for the detector, the module, the cover and three tiles,
  one check of screen against PDF), their findings applied. Left as they are: Adam's and
  Mindaugas' tiles (tight head shots: they need wider crops of the photographs); KaTeX indices at 12 to 13 px.
  The module clip `lis_flag_50.mp4` is on this talk's release (published 27 Nov).
  Deployed on the owner's word: commit 370b103, `talk ready` passed with nothing skipped, Pages
  run 45921620805 green, the URL, the PDF and the module's grains answer 200, the live walk passed
  all 20 slides (tier 0, no lost context).

- 26 Nov 2026, second round: the owner's list after reading the rework (Decisions, 26 Nov, the
  last two entries). 17 slides (25 PDF pages with the clicks), 13.7 of 15 min. Not deployed: the
  live site and its PDF are of e3e04c3. Open with the owner: "Open questions" below, first the
  embassy photo and the light injection system's 2026 work.
  Checked: `talk lint` 0 errors (16 CHECK, 13 optional, 14 WORDS, the LT-THOUSANDS on the article
  number); `talk check` ok; shots of all 17 slides and every click of slides 2, 3 and 15 (25
  frames) without overflow or page errors; three subagent passes (the tiles' framing, a sheet
  review, a check of its fixes), their findings applied. Left as they are: Mikas', Adam's,
  Dainius' and Gustė's chins meet the name on their tiles (the photos end there), Anni sits left
  of centre. The PDF in `public/` is of this version, 25 pages. Committed on `talk/ldfk`, not
  pushed (the push is the owner's, as below).

- 26 Nov 2026: reworked on the owner's word and the consortium's structure
  (Decisions, 26 Nov). 18 slides (25 PDF pages with the clicks), 13.9 of 15 min. Not
  deployed: the live site and the PDF in `public/` before this commit's
  export are of e3e04c3. Open with the owner: the list under "Open
  questions" below.
  Checked: `talk lint` 0 errors (25 CHECK, 7 optional, 12 WORDS, one
  LT-THOUSANDS on the article number 100478, which is not a count);
  `talk check` ok; shots of all 18 slides and of every click of slides 3,
  12 and 16 without overflow or page errors; two sheet reviews by
  subagents, their findings applied. Not applied: recrops of
  `public/team/mikas.jpg`, `sophia.jpg` and `adam.jpg` (the faces sit low
  or off-centre at the larger tile). The PDF in `public/` is of this
  version, 25 pages. Committed on `talk/ldfk`, not pushed: the session's
  permission check refused the push, so it is the owner's to run.

- 25 Nov 2026: first version, 20 slides (23 PDF pages with the group slide's
  clicks). `pnpm talk check ldfk` passes; `pnpm talk lint ldfk` gives 0 errors
  and warnings of two kinds only: the open marks (24 CHECK, 8 optional) and
  WORDS (a report has more than 60 words a slide).
- The PDF is `public/LHCb_Vilnius_2026_ataskaita.pdf`, made with
  `pnpm export --with-clicks` and moved there, so the site serves it beside
  the deck. It is a snapshot: export again after the slides change.
- 25 Nov 2026, the owner: "deploy". Deployed: commit 2ea428c, Pages run
  45568416486 green, the URL and the PDF answer 200, the live walk passed.
  The open marks stay on the slides in this version, so ready ran with its
  lint step skipped (`--ready-skip lint`, the owner's word, given after
  being told ready would refuse); check, shots, pages, preflight and venue
  passed.
- 25 Nov 2026, later: the copy pass the owner asked for ("a bit marketing-like, some repetition as
  well") and the one budget slide. Deployed on the owner's word: commit e3e04c3, Pages run
  45573691789 green, the URL and the PDF answer 200, the live walk passed; ready's lint step skipped
  again (the open marks stay on the slides). The PDF in `public/` is of this version. What changed is
  under Decisions.
- Branch `talk/ldfk`, worktree `.claude/worktrees/ldfk` (`pnpm talk open ldfk`)
- URL: https://mindaugassarpis.github.io/cern_outreach_talks/2026_12_02_LDFK/
  (the PDF: `…/2026_12_02_LDFK/LHCb_Vilnius_2026_ataskaita.pdf`)
- The aftermovie `lhcb_week_aftermovie.mp4` (Innoday's web encode, copied
  from its venue bundle on this machine) is published on this talk's release
  `videos-2026-12-00-ldfk` (25 Nov 2026).
- `pnpm talk ready` will fail until the `[PATIKSLINTI…]` marks are settled:
  `--release` turns them into errors.
- On this machine `pnpm install` drops `path: /packages/stage` from two
  lockfile entries (the known pnpm fault `pnpm talk check` reports). The two
  lines were restored from origin/main's text; nothing else in the lockfile
  was edited by hand.

## Arc

The kicker of each slide carries the number of the consortium's point. The world's station is in
brackets (`public/data/space.json`).

1. Title: the group's name, leader and direction in one sentence; it stands while the room
   settles. [hero: the three pictures of the pentaquark]
2. The opener: the LHCb Week aftermovie, whole (2:28), on the first press; the first words come
   after it, at slide 3. May be skipped with a press.
3. Point 2 (shown first, the owner, 1 Dec), LHCb Week: the facts (~200 in Vilnius, ~300 with the
   remote ones, 5 days), the venues, the opening; the full hall. [lhc: a collider ring]
4. LHCb Week, the programme day by day (Indico's timetable), three stills of the film.
5. LHCb Week: patron, organisers, partners, sponsors; the media figures of the communication
   report (52 mentions, 11.9 M potential audience).
6. Point 1, the group: the honeycomb, three clicks (2024, 2025, 2026, 2027). The 2027 step:
   Gustė and two open places. [group: open dust]
7. Point 1, the three directions on the honeycomb, three clicks, the people of each picked out
   (students too, the owner, 1 Dec); the PhD students and the postdoc are spoken here.
8. Point 3, participation in the experiment: SciFi (*Scintillating fiber tracker*), CERN's photo
   of a SciFi frame going into the cavern, three numbers; LHCb's geometry dimmed behind. [det]
9. A SciFi module, the Blender clip of Užsikrauk karjerai (16 s): down the module to the cold
   box, the flag.
10. Where that module sits in LHCb: the first 16 s of Užsikrauk karjerai's close, recorded
    (`lis_in_lhcb.mp4`): the flag breaks into grains, the camera draws back through LHCb as a
    point cloud, a 1.83 m person for scale.
11. The module's end from its CAD model as grains, the light injection parts white; a legend.
    [lis]
12. How the light injection system works (a chain of five steps), what it is for, what Vilnius
    does.
13. Data, software and the experiment's work as a flow of five steps, the people under each.
    [det, from afar]
14. Point 4, projects: the Lithuania–Japan project, the embassy event of 18 Nov and the Nagoya
    workshop. [projects: open dust]
15. Projects and attracted funds: the only slide with money on it.
16. Point 5, science: pentaquark searches (the ECC paper, two Run 2 papers, two Run 3 analyses).
    [hero]
17. Papers and talks: the Physics Open review with the Veritasium frame (5.5 M views), the EOSC
    feasibility study, the year's talks.
18. Outreach, one slide: schools, public and business, the year's media items by month (the
    Faculty's list), recognition (the LRT nomination).
19. Point 6, young researchers: students and teaching. [group]
20. (Since the late round of 1 Dec the slides from 6 on shift: 6 and 7 the LRT clips, 22 AUGUSTAS,
    23 the finale, 24 thanks.) The finale, 2027 (the owner, 1 Dec): `lhcb_to_fcc.mp4` (28 s, silent; LHCb, a collision, the
    climb to the LHC and FCC rings), and over its last frame the outlook: 3 papers, Run 3 results,
    two ERC proposals (4 M EUR), Gustė from October, the second workshop with Japan in October; the
    LHC's shutdown to 2030 and the FCC decision by 2028 as context.
21. Thanks; no credits on it (the owner, 1 Dec; they are in its notes). [hero]

## Figures

The checked facts are cited in the slides' notes (`<!-- facts: … -->`). The
numbers below are not in the facts bank; each has a `[PATIKSLINTI…]` mark or a
source line in its slide's notes.

| Value | Claim | Source | OK / CHECK |
| ----- | ----- | ------ | ---------- |
| 37 | media items on LHCb Week, 8–20 Sep 2026 | the Faculty of Physics media list (to 28 Oct 2026), counted by script | OK as a count of that list; now only the September bar of slide 17's chart |
| 52, 11.9 M, 35, 16, 7 | mentions of LHCb Week in the media on 10–17 Sep 2026; the week's potential audience; items on the opening day, 14 Sep; LRT's and Delfi's mentions | „CERN „LHCb Week Vilnius“ renginio komunikacijos ataskaita“ (VU communications, the owner's file, 27 Nov 2026) | OK |
| 71 | media items on the group and LHCb, Jan–Oct 2026 | the same list; CMS and other groups' rows left out | OK as a count of that list |
| 21, 3 | posters at LHCb Week, poster prizes | the poster registration list; the event's cost sheet | CHECK (only 21 is on a slide) |
| ~300 | LHCb Week's participants with the remote ones | the owner's word (1 Dec 2026); it replaces VU's forecast of ~600 | OK |
| ~200 | LHCb Week's participants in Vilnius | VU's press release before the event (a forecast) | CHECK |
| 14–18 Sep, the day-by-day programme, 8 parallel sessions | LHCb Week's timetable | Indico's public export of event 1696594 (fact `lhcb-week-vilnius-programme`) | OK |
| ~20 000 | pupils who watched Užsikrauk karjerai | the owner's word (1 Dec 2026) | OK |
| 100 k EUR | the ministry's funding for LHCb Week | the group briefings of 13 Jan and 14 Apr 2026 | CHECK |
| 65 k EUR | LHCb Week's funds from the private sector, Go Vilnius' contribution merged into it (20 k EUR in the briefings) | the owner's word (27 Nov 2026) | OK |
| 197 k EUR, Aug 2025 – Jul 2027 | PHANTOM's maximum grant amount and dates | the grant agreement (project 101244743) | CHECK (show it publicly?) |
| 527,4 k EUR (472,4 earlier on 1 Dec, 462 before) | the sum of the seven budget rows (197 + 100 + 100 + 55 + 65 + 6,612 + 3,8; VU's 55 for LHCb Week the owner's word, 1 Dec; Erasmus+ 3 × 2 204 EUR, LMT 2 000 + 1 800 EUR, the owner 1 Dec) | arithmetic on the rows above | OK as a sum |
| 100 k EUR, Apr 2026 – Mar 2028 | the Lithuania–Japan project | the group briefing of 14 Apr 2026; the Tokyo talk | OK |
| 2, 4 M EUR | ERC proposals | the group briefing of 14 Oct 2026 | OK |
| 140, 16, 1 231, 15 | the course's students, lectures, slides, seminars | VU's educational-initiative report, 28 Oct 2026 | OK |
| 12, 17, 13 | the group by year | last year's report; the team board of 14 Oct 2026 | CHECK (who left) |

| „Būtini pokyčiai ir investicijų kryptys siekiant Lietuvos įsijungimo į Europos atvirojo mokslo debesį: galimybių studija“, Vilnius, 2026, ISBN 978-609-95905-7-8; 12 experts | the Research Council's feasibility study on Lithuania joining EOSC; the owner is one of the twelve experts of its group | the study's PDF on lmt.lrv.lt (fact `lt-eosc-feasibility-study-2026`) | OK |
| Physics Open 29 (2026) 100478 | the review with Rapševičiūtė, Šilalė and Rapševičius | Crossref's record of DOI 10.1016/j.physo.2026.100478 (fact `physics-open-mc-overview-2026`) | OK |
| "parodytas „Veritasium“ vaizdo įraše", 5,5 mln. (was 4,4), 21,5 mln. | the review's first page is shown in Veritasium's "Randomness is a lie. Let me explain"; 4.4 M views "7d ago", 21.5 M subscribers | the owner's screenshot of the YouTube page, 26 Nov 2026 (`public/figures/veritasium.jpg` is its video frame); 5,5 mln. views: the owner, 1 Dec 2026 | OK as of 1 Dec |
| 18 Nov 2026, the embassy | the project's presentation at the Embassy of Lithuania in Tokyo: the Ambassador's welcome, the two project leaders (15 min each), RIKEN researchers; scientists of both countries and the embassy's guests | the Tokyo talk's Brief (`talks/2026_11_18_Tokyo/CLAUDE.md`: the owner, 5 and 11 Nov) | OK; no public page found; the event's name and a photo: CHECK |
| Sophia and Mikas | MSc theses defended in 2026; Margarita's thesis is not on VELO; Dominykas is in MSc year 1 | the owner's word (26 Nov 2026) | OK |
| "Nominacija LRT apdovanojimams" | an LRT award nomination | the owner's word (26 Nov 2026); LRT's page of 25 Nov 2026 names categories, no nominees | CHECK (award, category, who) |
| 11 000 km, 524 288, 670 nm, 12 layers, 6 m × 5 m | the SciFi and its light injection system | facts `lhcb-scifi`, `lhcb-scifi-channels`, `lhcb-scifi-lis-vcsel`, `lhcb-scifi-layout` | OK |
| "nuo 2026 m. sausio tiriamos Vilniuje" | irradiated SciFi fibres in Vilnius | the group briefing of 13 Jan 2026 | OK |

## Open questions

For the owner, one list. Since 27 Nov 2026 the open marks are here and no longer on the slides or
in their notes (`docs/talk-quality.md` §3, rule 11): the slides say only what a source supports,
and `pnpm talk ready` runs with its lint step.

1. Slides 11 and 12: what the group did on the light injection system in 2026 and what comes
   next; the results of the fibre measurements; what the prototype module of slide 11 is, and
   whether its geometry may be shown publicly as grains. Publicly confirmed is only that SciFi
   and the LIS are the group's service work.
2. Slide 14: a photo of the embassy event of 18 Nov; the event's name and who else spoke.
3. Slide 18: which LRT award and category, and who is nominated.
4. Slide 15: LDFK's funds to the group in 2026, LHCb Week's total budget, the fees' sum, the VU
   educational-initiative sum; whether PHANTOM's 197 k EUR may be shown.
5. Slide 6 (optional): whether Dainius, Karolina and Venera left; when Anni starts; Gustė's
   surname.
6. Slide 3: the ~200 in Vilnius is still VU's forecast (the owner gave ~300 with the remote ones
   on 1 Dec); a check-in count would settle it. The poster count (21) is from the registration
   list.
7. Slide 20 (optional): the students' talk titles at Nagoya (the speakers are confirmed, the owner,
   1 Dec); summer talks; Confinement 2026.
8. Slide 5: the sponsor list and its tiers; one logo of the grid was not read („VVT“?).
9. Slide 19 (optional): Mikas' thesis topic; the BSc theses' topics and dates.
10. Slides 13 and 16: the state of the VELO work and of the three papers on the day of the talk;
    how many shifts the group took in 2026; what Dominykas does in software (the slide names him
    on the owner's word only).
11. Slide 14 (optional): the place and dates of the October 2027 workshop; the project's start
    (1 May in the briefing, April 2026 in the Tokyo talk).
13. The hexes: Adam's tile is still the 360 px selfie (Drive's Adam.png is 128 px); Anni's,
    Karolina's and Margarita's originals are 387, 472 and 480 px wide, so their tiles are their
    native size; Anni's narrow selfie is centred by `zoom`; Venera's original is soft; Šarūnas' and
    Dominykas' faces fill their photos, so the name still touches the chin (a wider margin, mirrored
    or blurred, looked worse): wider photos of the two would fix it.

14. Slide 20, the 2027 outlook, is thin by design (only dated, sourced items): for a fuller one the
    owner would give the group's 2027 asks of LDFK (posts, travel, computing), the detector work
    planned for Long Shutdown 3 (the LIS, Upgrade II roles), when the ERC decisions come, the 2027
    masterclass date, and the steps of the CERN membership the group takes part in.

16. The talk runs 18.3 min by the lint against 15: the owner chose to skip the length check (1 Dec).

## Talk-owned code

- `setup/team.ts`: the people, their tile's place on the board, the year they
  join and the year they are shown as alumni from; `pos` and `zoom` frame a
  person's photo inside the tile; `openSlots` are the outlined places of the
  2027 step. Edit this to change the honeycomb.
- `setup/HexTile.vue`: one hexagonal photo tile with thickness (stacked
  clipped layers in a preserve-3d box). `<HexTile who="ruta" :size="96" />`.
- `setup/HexTeam.vue`: the honeycomb. `<HexTeam :year="2026" />`; tiles whose
  year has not come wait behind the board and fly to their place. `:focus`
  takes ids from `team.ts`: those tiles come forward and the rest fade (who
  does what, a click at a time); `:until` is the last year the deck shows, so
  the board is no wider than the columns in use; `settled` puts the tiles
  in place at once. CSS 3D, no
  WebGL, so the PDF shows what the screen shows; in print nothing moves.
- `setup/Tex.vue`: inline maths inside HTML blocks, `<Tex v="\pi^0" />`
  (KaTeX; Markdown's `$…$` is not read there). `katex` is a dependency of
  this talk for it.
- `setup/main.ts`: registers the three, and `AtClipEnd` (1 Dec, the Licejus talk's: what it wraps
  comes in as the slide's clip ends; slide 20), and loads KaTeX's stylesheet.
- `.finale` in `styles/index.css` (1 Dec): the 2027 outlook over the finale clip's last frame.
- `public/video-frames/lhcb_to_fcc.mp4.poster.jpg` is the clip's LAST frame, set by hand so print
  shows the rings under the list; `videos:frames` would write the first one back.
- `styles/index.css`: the report's kit (panels, key numbers, tags, person
  rows, dated lists, the bar chart). One font size per slide scales
  everything: `class: dense | snug | full | roomy | airy` in a slide's
  frontmatter.
- `slide-top.vue`: the page number, on screen and in the PDF.
- `public/team/`: square portraits, 720 px (or the original's own size when smaller), re-cut on
  1 Dec 2026 from the originals in the owner's Drive (the group's photo folder): eyes centred at
  38 % of the square, `pos: '50% 40%'` in `team.ts` for all; Rūta's is her portrait, not the
  control-room shot (its 11 MB original is over the connector's limit). Adam's and Mindaugas'
  squares are the older ones (no larger original).
- `public/figures/veritasium.jpg`: the video frame cut from the owner's
  screenshot (26 Nov 2026), credited on the last slide.
- `public/figures/lw_*.jpg`: stills from the aftermovie (`lw_hall`, and `lw_president`,
  `lw_panel`, `lw_mapping` on the programme slide); `nagoya_workshop.jpg`: the workshop's group photo; `scifi.jpg`:
  CERN's photo of a SciFi frame going into the cavern (`assets/photos/photos.toml`).
- Kit classes added 27 Nov: `.world-nums`, `.world-legend`, `.world-cap` (numbers, a legend and one
  line on a slide whose picture is the world), `.chain` (steps left to right, an arrowhead between
  them), `.credits` (the foot of the last slide); the `html[data-stage]` rules at the file's end.
- `.chain-who` (1 Dec): a chain whose steps name their people at the foot (slide 13).
- `bake/lis_module.py`: the module's grains from the CAD's STEP file (FreeCAD).
- `setup/interiors.js` and `setup/grains.js`: the Tokyo talk's `interior` builder (the molecule,
  the compact particle, the hadroquarkonium, each moving) and the grains' material it needs, copied
  as they are on 27 Nov; `setup/main.ts` registers the builder; `vite.config.ts` is Tokyo's (one
  `three` for setup/ and the engine under `slidev dev`).
- Kit classes added 26 Nov: `.kick b` (the point's number), `.kpi.long`
  (a long number in a narrow panel), `.ref` (a paper), `.team-side h3`, `.rl`,
  `.after` (the text beside a honeycomb with people picked out),
  `.cover-rep .d` (the direction on the cover).
- Kit changes of 26 Nov, second round: list items have their own line-height
  (1.36; the theme's 1.8 made a wrapped bullet read as two); panel headings
  are in rem; `.ph.slot` is the place of a photo still owed; `.team-side` has
  one height, so the text beside the board starts at the same line at every
  click. A slide whose extra item does not fit a column puts it in a
  full-width strip under the row of panels (slides 9, 12, 13, 16).

- 27 Nov 2026, the owner, after the deploy of 370b103: "Go Vilnius contribution can be merged in
  65kEUR from private sector". Slide 14: the row „Go Vilnius“ (20) became „Privatus sektorius“,
  65 k EUR for LHCb Week, and the total 462 (was 417); the sponsors left the line under the table,
  the fees stay there. Claude's reading: 65 is the whole private-sector sum with Go Vilnius' 20 in
  it, not 65 beside it. Go Vilnius stays among the partners on slide 6.

- 27 Nov 2026, the owner, three more: the communication report on LHCb Week's media coverage
  (a file); "Don't need to show another 3 slides on PhDs and Anni, I will already cover at the
  start"; "maybe we start with a cold-starter - LHCb week aftermoview?". Done:
  - Slide 6 carries the report's figures (52 mentions on 10–17 Sep, 11.9 M potential audience, 35
    on the opening day, LRT 16 and Delfi 7) in place of the Faculty list's 37. Slide 17's chart is
    still the Faculty's list, and says so, because the report covers one week: its September bar
    (37) counts articles and programmes, the report every mention.
  - The slide „Doktorantai ir podoktorantė“ (three steps) is gone; what it said of Rūta, Šarūnas
    and Anni is in the notes of the directions slide. It is in 370b103
    (`git show 370b103:talks/2026_12_02_LDFK/deck.md`).
  - The aftermovie is slide 2, straight after the title, and no longer sits between the LHCb Week
    slides. Claude's call: the title stays slide 1 and not the film, so that the PDF opens on the
    title, the film has a slide before it to buffer, and the press that starts it lets the browser
    play its sound. To open on the film itself, move the film's slide above the cover's content
    (the headmatter stays first) and give it `:autoplay="false"`.

- 27 Nov 2026, the owner: "The cover pentaquark can be the one from tokyo embassy, where we have 3
  different types (can show all three)". Station `hero` holds Tokyo's three `interior` forms in
  place of the five-node constellation: a triangle at the right of the cover and of the last
  slide, behind the panels of slides 15 to 17. No labels on them (the cover is a title; the notes
  of slides 1 and 15 name the three). Their colours are Tokyo's: light blue, cyan, rose, violet.

- 27 Nov 2026, the owner: "We want to measure this feasibility study of EOSC node in Lithuania which
  I am a coauthor of" (Claude's reading: "mention"; no file came with the message, the study was
  found on the Research Council's site). Slide 16 names it on a line of its own, with the publisher,
  the year and „M. Šarpis – vienas iš 12 studijos ekspertų“; the notes carry its recommendation (a
  national EOSC-LT node). For room on that slide: the Veritasium frame is cut lower, the talks list
  lost the embassy event (it is on slide 13), the slide is at the default type size.

## The world

- `stage:` in the headmatter: palette `blue`, `plugins: [lhcb]`, no sound, no halo, a faint film
  grain (0.006; `grain: 0` would make `talk ready` treat the deck as a broadcast talk and run the TV
  safe-area check), `motion: floor`. Five stations in `public/data/space.json`: `hero` (the three pictures of the pentaquark, Tokyo's `interior` forms:
  molecule, compact, hadroquarkonium), `group` and `projects` (open dust), `lhc` (a collider
  ring), `det` (LHCb's Run 3 geometry, the plugin's `detector`, SciFi white and the rest faint),
  `lis` (the module's end: the same builder on this talk's own grains, `public/data/lis-module.bin`).
- Every slide has a `space:` pose; `steps: { det, lis }` in the frontmatter of slides 8 to 13
  lights the two forms and puts them out.
- The grains of the module: `bake/lis_module.py` (FreeCAD reads the CAD's STEP file, which is not
  in the repository). Groups: fibre mats, panels, cold box, electronics, cooling, light injection.
- The PDF and print take `public/stills/NN.jpg`, the world alone at each slide's pose:
  `node talks/2026_12_02_LDFK/node_modules/slidev-addon-stage/bin/shots.mjs /tmp/talk-ldfk/site
  talks/2026_12_02_LDFK/public/stills --stills` through `pnpm talk render --`, after a build; make
  them again after a pose or the space file changes, then export the PDF.
- Without WebGL the stage shows the still, drifting (no plates recorded: `pnpm talk record ldfk
  --plates` and a publish would add them).
- The stage's kit sets its own typeface and title size on `html[data-stage]`; the end of
  `styles/index.css` puts the deck's back and drops the veil the theme's photograph needed.

## Decisions

- 2 Dec 2026, morning, the owner: "ldfk slide 25 need english name not only acronym". The full title,
  *Autonomous Universal Generative Unbiased Spectroscopy Toolkit for Anomaly Searches*, is back under the
  heading, in italics on one line (muted); nothing else on the slide changed (it still fits, 11 px spare).

- 2 Dec 2026, morning, the owner: "Don't like decay diagrams in slide 20, please rework". `setup/DecayTree.vue`
  redrawn as an LHCb paper's decay topology, both channels on one layout: a panel each (navy, nearly
  opaque), titled with the channel (Λb0 → Λc+ D̄*0 K−; Λb0 → Σc+ D̄0 K−); left to right with aligned
  levels Λb0 → Pc+ K−, Pc+ (a double line, „Pc+ ?“) → the stable charm hadron and the one that decays
  (D̄*0 → D̄0 π0/γ; Σc+ → Λc+ π0), the neutral dashed and grey with „neatkurta“ under its name; no
  Λc+ or D̄0 decays. The world's scrim on slide 20 is 0.95 (was 0.75). The panels below unchanged.

- 1 Dec 2026, night (the owner went to sleep: "finish to completion"): "Mindaugas" for PHANTOM's
  person; of the pentaquark slide "I would totally rework this... give the decay topology of these two
  channels, can show the 3D dalitz plot from other talks"; of the AUGUSTAS figure "can this be redrawn
  to fit the style of these slides?". Done:
  - Slide 19, new: the Tokyo/Licėjus talks' `Dalitz3D` (copied with `public/data/dalitz-2019.json` and
    `public/figures/dalitz_end.jpg`; its own WebGL, about 16 s, then holds; without WebGL and in print
    its end as a picture), captioned „LHCb, 2019: Λb0 → J/ψ p K−, PRL 122 (2019) 222001 · pentakvarkai
    atrasti 2015 m.“ (CC BY 4.0; the plot the open-charm channels are compared against, not the
    group's data).
  - Slide 20: `setup/DecayTree.vue`, the two channels as trees (Λb0 → Λc+ D̄*0 K− with D̄*0 → D̄0 π0/γ;
    Λb0 → Σc+ D̄0 K− with Σc+ → Λc+ π0), the baryon–meson pair in a band „Pc+ ?“, the neutral dashed,
    „neatkurta“; under them the three panels in short lines (ECC, „Run 2: du straipsniai (rengiami)“,
    „Run 3: abu kanalai“) and the strip of new topics; the prose is in the notes.
  - Slide 25: `setup/AugustasDiagram.vue`, the owner's figure redrawn in the deck's panels (English as
    his): the three layers, G1–G4 as bars through layers 3 and 2, input and outputs, the tool calls,
    the route back, the dashed provenance log; the PNG is gone. For room the KPI boxes became one line
    („Dr. M. Šarpis (VU) · 60 mėn. · ≥20 neištirtų kanalų“ and the aim) and the long English title went
    to the notes.
  - 27 slides; 19.2 min by the lint.

- 1 Dec 2026, late night, the owner: "not published yet" (Run 2: „du straipsniai (rengiami)“, „I – rengiamas
  pirmas …“, „II – planuojamas 2027 m. pradžioje“); "just modeliai" („modeliai su Japonijos teoretikais“);
  "neatkurtomis" („2 neatkurtos neutralios dalelės“); the talks slide "difficult to read … bullets and
  sub-bullets", "dates not that important" (two columns, one bullet per event, the names under it, no
  dates); "not ministras - viceministrė" (the CERN tours: „EIMIN viceministrė“, the notes too).

- 1 Dec 2026, late night, the owner's review notes (simuliacijų koordinatorius; ERC rows „Mindaugas,
  Gediminas“; plain names in the projects table; no „3 santraukos (Adam)“; „66 Kauno mokyklų vadovai“;
  „Magistrantai: Dominykas“), then "on ldfk just see if the slides are not sloppy / too wordy / flow is
  good, improve if needed and deploy". From a fresh outside reader's pass: slides 3, 14 and 19 in short
  lines (no sentences), the directions' one-line leads, the group slide's lines in one „Name: role“ form,
  the data chain's columns evened, the LHCb Week kicker back to „2 Organizacinė veikla: LHCb savaitė“,
  LIS named on its first slide, SiPM named one way, „Kiti leidiniai“ under the papers, Olegas' February
  DPA/RTA talk on the talks slide, one row per item on the finale („ERC sprendimai: Mindaugas,
  Gediminas“), „ECC metodo ir dviejų Run 2 analizių“, the cover's direction line in short items.
  Not changed (owner content or unknown): Run 3's „Pirmieji rezultatai: metų pabaigoje“; dates of the
  CHEP talk and the ML workshop; the media chart's caption; the LHCb Week title; PHANTOM's person
  („–“).

- 1 Dec 2026, night, the owner: "these should be moving and not in squares" (the pentaquark pictures);
  "Neilas 4700 EUR"; "this needs to be compacted - papers with papers, projects with projects
  (applications), talks with talks"; "so to separate slides, slides shouldn't be so wordy"; "not
  ilgoji stotelė "sustabdytas""; "deploy, I will review again". Done:
  - Slide 16: `pc_forms_loop.mp4` (new on the release): the cover's world recorded alone
    (slidev-stage-record --plate-only), the three forms cropped side by side, the ground crushed to
    black, played forward then back (15 s), muted and looped, shown with `mix-blend-mode: screen` so
    no box shows; the labels under it. Print shows its poster (crushed to black and feathered by hand). The three still crops are gone. The first cut
    (`pc_forms_loop.mp4`) left a navy box; `pc_forms_loop2.mp4` is on true black, with feathered edges.
    In the PDF a faint darker patch remains behind the forms (print does not blend).
  - The table „Adam ir Šarūnas“ is gone; its items went by kind: Adam's simulation roles into the data
    chain's „Simuliacijos“ step; a new slide „Projektai ir paraiškos“ (Penta-Charm with Šarūnas' post,
    PHANTOM, ChipsC²-LT, HIγS, ERC with AUGUSTAS, DAINA 4), one row each, the funds slide keeping the
    money only („Pritrauktos lėšos“); the publications slide keeps the papers („Straipsniai“) and a
    new slide „Pranešimai“ holds every talk (Šarūnas' posters and Nagoya, Adam's ML talk and CHEP
    abstracts with the others); the CERN tours and the Ξcc+ interview on the outreach slide, Šarūnas
    with the masterclass; the summer student and the PhD schools on the students' slide, which is now
    short lines only. Full titles and links are in the notes.
  - Funds: „LMT – studento stažuotė CERN – 4,7“, total 532,1 (197 + 100 + 100 + 55 + 65 + 6,612 + 3,8
    + 4,7 = 532,112); Neilas' 4 700 EUR on the students' slide.
  - „LHC: sustabdytas iki 2030 m.“ on the finale (and „sustabdymas“ in its notes); the term is in the
    lt-copy glossary.

- 1 Dec 2026, the owner's answers 3–7: "take out" (Run 1: the open-data step of the data slide shows
  „LHCb Ntupling Service“ (arXiv:2610.28296), Mindaugas and Adam, in its place); "Physics in Advent take
  out" (gone; the LRT nomination stays); "don't need" (Mikas' topic, closed); "it's ok" (VTT, see
  below); "can do ordering" (the directions slide now runs spectroscopy, detector, data, as the point-3
  slides do). Then "also need the VVT bus wrapped in LHCb sticker photo / video": a VU communications
  video of 17 Sep 2026 in the organisers' Drive folder („quick Troleibusas … BE GARSO.mp4“, 8 s,
  vertical) shows the wrapped trolleybus (VVT runs trolleybuses); a frame from it, cut to 2:1, is on
  slide 5 („VVT troleibusas, 2026 m. rugsėjis“), the line beside it names it. "VTT" on the people
  table was VVT (Vilniaus viešasis transportas: its logo is in the sponsors' logo folder, „6. VVT“),
  now spelled so, and VVT is among the sponsors' tags. Neilas' LMT row still waits for its amount.

- 1 Dec 2026, late night, the owner: "skip the length check, see if the flow is good"; "make sure there
  are no sloppy or marketing-like phrases"; the embassy photo; "Ramunas in ldfk with detektoriu
  technologijos"; "With budgets - VU 55k for LHCb week". Done, from an outside reader's flow and copy
  pass over the PDF (a fresh subagent):
  - Order: the LHCb Week block's kicker is „2026 LHCb savaitė (2 punktas)“, so the point numbers after
    it run 1, 3, 4, 5, 6 in order; the table „Adam ir Šarūnas“ (kicker 2–6) moved from between points 3
    and 4 to after the students' slide, as a summary before the 2027 part.
  - The embassy photo (the owner's, 18 Nov) beside Nagoya's on slide 16, both whole (Nagoya's at 2:1,
    cut from the ceiling, not the people); the next workshop's date is left to the finale.
  - Copy: no quoted superlative (LRT's „didžiausias … susitikimas“ headline left slide 5); „~200 fizikų
    Vilniuje (VU prognozė)“; „paminėjimų auditorijų suma“ for the 11,9 M; „35 paminėjimai“; Meda and
    Dominykas no longer listed in the VELO group (only Eliza); „ECC metodo ir du Run 2 analizės“
    straipsniai on the finale; one name for the Japan project („Penta-Charm“); HIγS as a proposal;
    „Kolaboracijos tarybos posėdis“; „Europos horizontas“; „dalyvių mokesčiai“; ECC and FSR spelled
    out, „(DPA)“ dropped; dates with „d.“ and no-break spaces before „m.“; the straight apostrophe in
    „Lithuania’s“; „1,5; 2,5 ir 4,5“; the Open Readings date 04 27 in the talks list; the media chart's
    caption „71 įrašas … (Fizikos fakulteto suvestinė)“.
  - Ramūnas is picked out with the detector direction; VU's 55 k EUR for LHCb Week is its own row, the
    total 527,4 (it was in no other row).
  - Left as questions (they would change owner-given content): whether ~200 should go (the owner, 1 Dec:
    "yes", keep it as „VU prognozė“; closed); the LMT-funded 3-week stay of Neilas (the owner: "can add";
    no amount in his Drive or mail, so no row until he gives the sum); „Run 1 atvėrimas“ is past work; „Physics in Advent“
    and the LRT nomination say no who; Mikas' thesis topic; VTT unexplained; the directions' order
    (spectroscopy, data, detector) against point 3's (detector, then data).

- 1 Dec 2026, the owner: "ldfk date is also 02-12-2026". The talk is `talks/2026_12_02_LDFK` (was
  `2026_12_00_LDFK`); its URL is …/cern_outreach_talks/2026_12_02_LDFK/ and the old one stops answering
  after the deploy. The video release keeps its tag `videos-2026-12-00-ldfk` (deck `videos.release`,
  `videos.toml`): renaming a release with assets on it the night before was not worth the risk. The
  private brief keeps its file name.

- 1 Dec 2026, the owner, "total ok, yes, yes, yes", to four questions: the funds total of 472,4 with
  the students' Erasmus+ and LMT money stays; AUGUSTAS is one of the two ERC proposals of 4 M EUR, so
  the finale has one ERC row, „4 mln. EUR – sprendimai dėl dviejų ERC paraiškų, tarp jų AUGUSTAS“
  (the AUGUSTAS slide stays); Adam's PJAS of January–February was in 2026; the Nagoya speakers (Rūta,
  Šarūnas, Meda, Neilas, Dominykas) are right. Those open questions are closed.

- 1 Dec 2026, the owner: "brown can be removed". The data slide's open-data step says „Run 1 atvėrimas“
  only; the Brown University paper (arXiv:2609.09275) left the slide, its notes and its facts line
  (the fact `lhcb-opendata-brown-2026` stays in the bank).

- 1 Dec 2026, night, the owner's lists (relayed): "Acording INSPIRE since 2026 LHCb colab: * 66 articles * 28
  published"; Adam's 2026 items (the Ntupling Service paper, ChipsC²-LT, HIγS HIgS-P-18-26, the DAINA 4
  application with NCBJ, PJAS "Jan, Feb", the summer student J. Kimmins, the two simulation work-package
  roles, 3 weeks as MC Production Chief, the ML workshop talk, 3 CHEP abstracts, four CERN tours, the FF
  and LRT interview); Šarūnas's 2026 list; the internships (Dominykas, Meda and Eliza on Erasmus+ at
  2 204 EUR each, Eliza in the VELO group; Meda's LMT summer practice 2 000 + 1 800 EUR; Margarita in the
  VELO group on LHCb's 3 441 CHF); "Neilas - CERN summer student programme". No deploy (the owner has
  not chosen how to handle the length). Done:
  - Slide 20 (publications): „66 straipsniai · 28 publikuoti – LHCb kolaboracijos straipsniai su grupės
    autoriais, INSPIRE, nuo 2026 m.“ (the owner's counts; INSPIRE's public API gave 69 and 30 refereed
    for „a Sarpis and collaboration:LHCb and de >= 2026“ on 1 Dec, noted in the slide's notes); the
    Ntupling Service paper (arXiv:2610.28296, fact `lhcb-ntupling-service-arxiv-2026`); the muted line
    under the Physics Open paper is gone and the Veritasium column narrower, for room.
  - Slide 16, new: „Adam ir Šarūnas: 2026 m.“, a table by the consortium's points 2–6 (Claude's call:
    the items of two people over five slides would have overflowed each; one table keeps them
    schematic), at the default type size, months spelled out. Full titles and links in its notes. Šarūnas: 1 oral talk (Nagoya) and 3 posters (Open
    Readings, LHCb Week, CERN Baltic), 2 PhD schools, the Penta-Charm post from May.
  - Slide 18 (funds): rows „Erasmus+ – 3 studentų stažuotės CERN – 6,6“ and „LMT – studentės vasaros
    praktika – 3,8“, total 472,4 (was 462); LHCb's 3 441 CHF named under the table, in francs, not
    summed; DAINA 4 under the applications.
  - Slide 22 (students): the internships with their sums; Neilas' summer programme was already there.
  - The summer-student report is fact `cern-summer-report-kimmins-2026`. The work-package pages and the
    Indico links were not checked (the WP pages name no coordinator); they are in the notes as the
    owner's links.
  - 25 slides; the lint counts 18.3 min of notes and clips against the 15.8 limit.

- 1 Dec 2026, late, the owner: "for ldfk can we have a cut from labas rytas of me and Tim?"; "and from
  panorama"; "don't need this:" (the strip „Taip pat: Neilas …“ of the data slide); "On slide 14 also
  need photo from the embassy"; "on 14, show the 3 possible Pc configurations (like in the cover)";
  "add" and "also this" / "to erc" (his ERC Starting Grant 2027 proposal AUGUSTAS, its B1 cover page
  and its architecture figure); "with 2027 perpectives - hep studijų dalykų peržiūrėjimas ir
  struktūrizavimas"; of the person in the close: "don't like the extremities and head glowing on this
  one". Done:
  - Slides 6 and 7, after the media slide: `labas_rytas_lhcb.mp4` (LRT „Labas rytas, Lietuva“,
    14 Sep 2026, 55 s: the host introduces Gershon and Šarpis; Gershon hopes young Lithuanians will do
    a PhD "su mano nuostabiu kolega Mindaugu") and `panorama_lhcb.mp4` (LRT „Panorama“, 14 Sep 2026,
    42 s: Gershon on matter and antimatter; the reporter on VU beside MIT, Oxford, Cambridge; Šarpis:
    an equal member, 55 PB). With their own sound at -16 LUFS, a one-line caption each, credit in the
    notes; the manifest has the URLs and the cut times. Found through LRT's own search API.
  - The data slide's strip is gone.
  - Slide 16 (the owner's 14): the cover's three pictures of the pentaquark, cut from the cover's
    world still, in the project panel („molekulė“, „kompaktiškas“, *hadroquarkonium*). The embassy
    photo: none in Drive (the only November photos are Nagoya's) or Gmail, and the embassy's site
    refused the request (403); still open.
  - Slide 22, new: „ERC Starting Grant 2027: AUGUSTAS“: the full English title, the PI and host, 60
    mėn., ≥20 neištirtų kanalų, one line of aim, and the owner's architecture figure (PDF rendered at
    3×, `public/figures/augustas_architecture.png`, in English as he drew it). The rest of the
    proposal is in the notes only (the deck is public). The finale lists AUGUSTAS first and keeps „4
    mln. EUR – sprendimai dėl dviejų ERC paraiškų“ apart: whether AUGUSTAS is one of the two is not
    known (Open questions, 15).
  - The finale has the row „Studijos – HEP studijų dalykų peržiūrėjimas ir struktūrizavimas“.
  - The close re-recorded with the person dimmer (close2.mp4 on the Licejus release): both clips cut
    again under new names, `lis_in_lhcb2.mp4` and `lhcb_to_fcc2.mp4` (crf 18, maxrate 8M); the old
    two left the manifest (their assets stay on the release); the finale's poster is again the last
    frame, set by hand.
  - The stills were renumbered for the 24 slides by copying (the new slides share their neighbours'
    poses), not rendered again.
  - Length: 24 slides, 16.8 min by the map, 1.8 over the 15: the two LRT clips (1.6 min) and the
    AUGUSTAS slide (0.6). Nothing else was cut (the coordinator: report, do not cut).

- 1 Dec 2026, evening, the owner: "ldfk need to finish on an outlook to 2027"; "a strong outlook.. .";
  "like a finale slide". Done: slide 20, before the thanks. The picture is a recorded clip, not a live
  scene (the owner's M2 MacBook): `lhcb_to_fcc.mp4`, 17,0 to 45,3 s of Licejus' close.mp4, cut before
  that recording's Lithuanian labels for pupils; silent, as the deck. The outlook comes in 2,5 s before
  the clip ends (`AtClipEnd`, copied from the Licejus talk) over a veil at the left; the print poster
  is the clip's last frame, so the PDF page shows the rings with the list. On it only what a source
  dates to 2027: the three papers and the Run 3 results at conferences (the group briefing of
  14 Oct, as in e3e04c3's 2027 slide), the ERC decisions (the same briefing; their dates are not
  known), Gustė from October 2027, the second workshop with Japan in October 2027 (the owner,
  26 Nov), Penta-Charm to March 2028; context from the facts bank: LS3 to 2030 and HL-LHC physics
  from June 2030 (`cern-ls3-hllhc`), the FCC decision by 2028 (`cern-espp-2026`,
  `cern-fcc-council-2025`). Left off for want of a source: what the group asks of LDFK for 2027, the
  detector work in the shutdown (LIS, Upgrade II), the masterclass of 2027, the membership's next
  steps (Open questions, 14). 21 slides, 14.8 of 15 min: nothing else was cut.

- 1 Dec 2026, the owner, the day before the talk (relayed by the coordinating session), in this
  order: "in the ldfk, after the cold start, give all information about LHCb week, when we
  continue with the group picture and the rest"; "make sure photos in hexes are good quality";
  "In mokslines kryptys include students (meda, neilas, dominykas, in spectroscopy), Dominykas in
  programine iranga, Eliza, also in detectors"; "LHCb week slide ~300 dalyviu su nuotoliniais";
  "don't need slide cern ir lietuva"; "SciFi "Scintillating fiber tracker" in italic"; "skaidulu -
  šviesolaidžių"; "SciFi show real image of SciFi, the next slide show how this 3D rendering with
  lithuanian flag is possitioned in the LHCb geometry (like in uzsikrauk karjerai)"; "Rework
  duomenys, programine įranga, too much text, should be more schematic"; "randomness is a lie now
  5.5 mil view"; "nagoya, Neilas, Dominykas, Meda, Sarunas, Ruta also gave talks"; "Uzsikrauk
  karjerai reach ~ 20 000 students"; "World of particles not vieša paskaita"; "don't mention
  "prie knygu""; "Don't mention margarita rengia darba"; "no need for credits on the last slide".
  Done:
  - LHCb Week is slides 3 to 5, straight after the film, before the group: the facts slide, a
    new programme slide (the day-by-day timetable from Indico's public export, fact
    `lhcb-week-vilnius-programme`, and three of the film's stills that had left the deck on
    26 Nov), the partners and media slide. Their kicker keeps point 2, so the points run 2, 1, 3…
    (Claude's call: the number says where the slide belongs in the consortium's plan). The facts
    slide: ~300 with the remote ones (was VU's forecast of ~600), the venues, the yearly
    out-of-CERN meeting and the bid of Nov 2024 (from its notes). Not on a slide: the 3 poster
    prizes (a cost sheet only), the gala dinner's venue, the check-in count.
  - „Lietuva ir CERN 2026 m.“ is gone (in 2b5f849). The coordinator post stays on slide 13.
  - SciFi: its slide shows CERN's photo of a SciFi frame going into the cavern (the photo left the
    light injection slide, whose two panels now stand side by side) and three numbers; its title is
    „SciFi: *Scintillating fiber tracker*“, and the cover and the directions slide name it the same
    way (Claude's reading of the owner's "in italic": at the title and at the first mention on a
    slide, not on every caption). After the module clip, `lis_in_lhcb.mp4` (new, on this talk's
    release): the first 16 s of Užsikrauk karjerai's close as recorded on the Licejus release.
  - Fibres are „šviesolaidžiai“ on the slides and in the notes; the term is in the lt-copy
    glossary.
  - The data and software slide is a chain of five steps (experiment, software, simulations,
    preservation, open data) with the people under each, one strip under it; the prose is in its
    notes. Dominykas is under software on the owner's word only (no source says what he does).
  - The directions slide picks out Meda, Neilas and Dominykas for spectroscopy, Dominykas for
    software and Eliza for detectors.
  - The hexes: 17 portraits re-cut from the originals in the owner's Drive at 720 px (or the
    original's size), eyes centred alike; Rūta's tile is her portrait now (Talk-owned code; Open
    questions, 13, for the tiles that could not be improved).
  - Veritasium: „5,5 mln. peržiūrų“. Užsikrauk karjerai: „~20 000 moksleivių“. World of
    Particles: „atviro kurso įvadinė paskaita“, apart from the public lectures. „Prie knygų“ and
    Margarita's thesis line are gone (slide and notes). Nagoya: Rūta, Šarūnas, Meda, Neilas and
    Dominykas gave talks too (Claude's reading; Open questions, 7).
  - The last slide has no credits (the owner's call for this talk, against the house rule of tiny
    print on the last slide); the attributions are in its notes.

- 27 Nov 2026, the owner: "was working on ldfk talk, improve it, and deploy"; then "Can have some
  dynammic background like in tokyo embassy talk, but should also look good on pdf"; "also need to
  expand on LIS, can take some ideas from uzsikrauk karjerai"; "just no soundtrack"; "this is the
  real geometry if you need it" (a STEP file of a SciFi module). Done:
  - The open marks left the slides and the notes for "Open questions" above. Slide 14 lists only
    rows with a sum; what has none is named under the table. The embassy photo's empty place is
    gone. To put a mark back on a slide: `<span class="todo">…</span>` (the kit keeps the class).
  - The stage, silent, as the background (The world, above). The deck keeps its PT Serif and its
    panels (Claude's call: the owner asked for the background, not for Tokyo's wordless slides).
    To undo: drop `slidev-addon-stage` from `addons`, the `stage:` block and the last section of
    `styles/index.css`; the `space:` lines are then ignored.
  - The light injection system has four slides, 8 to 11, where it had one: LHCb's real geometry
    with SciFi lit; Užsikrauk karjerai's module clip (a second copy on this talk's release, as the
    aftermovie is; a third talk using it says it belongs in the library); the module's end from
    the owner's CAD file as grains; how the system works, in five steps from the facts bank
    (`lhcb-scifi-lis`, `lhcb-scifi-lis-vcsel`). What the group did on it in 2026 is still not on a
    slide: no source at hand says (Open questions, 1).
  - Claude's reading of the CAD file: its part names say a prototype module with a cold box, LEDs
    and light-injection fibres across the mats' ends. The slide says „SciFi modulio prototipo
    galas pagal konstrukcinį (CAD) modelį“ and nothing about what the prototype is for. The site
    carries 167 000 points sampled from its surfaces, not the model.
  - Layout, from two sheet reviews by subagents: the page number on the kicker's line (at the
    foot it met the panels' borders), none on the last slide; the open-data strip of slide 12
    folded into its first panel; one-line panel headings and one way of naming people there; the
    Veritasium frame cut lower; the media chart as tall as its column; the honeycomb at 108 px and
    its side text at the `roomy` size; credits at the foot of the last slide, with the licence
    line of LHCb's geometry (GPL-3.0, HSF Phoenix).
  - Wording: „Rankraštis baigiamas“ for the ECC paper (the slide said „iki gruodžio“, which goes
    stale in December); „pirmiausia, LHCb fizikos koordinatoriaus prašymu“ for the first Run 2
    paper.


- 25 Nov 2026, the owner: build it in outreach_talks; it may be deployed, the
  content is public ("it's public so can deploy, not a problem").
- 25 Nov 2026, the owner: a group picture like last year's 3D hexagons with
  animation, and the deck must also be available as a PDF. So this talk's
  slides carry titles and lists (`onscreen: words`), an exception to the house
  rule of wordless slides.
- 25 Nov 2026, the owner: LHCb Week is the most important part, with the media
  reach reports and the aftermovie; also what the students and the PhD
  students do and the group's contributions to the experiment.
- 25 Nov 2026 (Claude's calls, to be confirmed): the board's alumni are the
  people on last year's board who are not on the team board of 14 Oct 2026;
  the event's budget total is left as an open mark, not copied from the cost
  sheet; no e-mail address on the last slide.

- 25 Nov 2026, the owner: "unslop the ldfk talk, it's a bit marketing-like, some repetition as well, need
  a slide of budgets / attracted funds (only one)". Done by `docs/unslop-lt.md`:
  - Money is on slide 17 only. It left the numbers slide, the partners slide, the Japan slide and the
    outlook ("ERC sprendimai" without the sum).
  - Cut as promotion or unsupported: the title „Metai, kai LHCb atvyko į Vilnių“; „kelias į visateisę
    narystę“; the sponsors line about companies presenting themselves; „LHCb savaitė parodė, kad Lietuva
    gali priimti visą kolaboraciją“; „Pagrindas visoms tolesnėms analizėms“; „rekordas“; the media line
    on Rūta's card; the speculative „Kryptis ateičiai“ on lasers; in the notes, „valstybės lygio
    renginiu“, „didžiausiais duomenų kiekiais“, „rezultatų metai“, „matomiausias pavyzdys“.
  - A claim corrected: the Brown University preprint was called the first independent work on LHCb open
    data; the facts bank does not say first, so the word is gone.
  - Said once now: LRT's headline (the media slide), the patron (the partners slide), the membership
    bid (slide 10), the coordinator post (slide 14), Open Readings and the Nagoya talks (slide 15).

- 26 Nov 2026, the owner: "the ldfk talk needs reworking, now only report for 2026, outreach should be
  one slide, lhcb week a few slides, our scientific directions are not highlighted, light injection
  system is not highlighted, there will be people from the ministry as well"; then "mention the paper
  with Rapseviciute, it was highlighted in veritasium, mention LRT nomination for award"; then the
  consortium's structure (Brief). Done:
  - The order follows the consortium's six points, the point's number in each kicker. Yesterday's
    "LHCb Week first" gave way to it: LHCb Week is under point 2, after the group. To undo, move
    slides 4 to 7 before slide 3.
  - Report only (Claude's reading of "now only report for 2026"): the 2027 slide, the honeycomb's
    2027 step and „ir 2027 m. perspektyvos“ on the cover are gone. They are in e3e04c3
    (`git show e3e04c3:talks/2026_12_02_LDFK/deck.md`). Gustė (from October 2027) stays as one
    line under the PhD slide and one under new topics.
  - LHCb Week: five slides became three (facts with the programme folded in, the film, partners
    with the media). The programme's three stills and the audience-reach panel are gone.
  - The directions: a slide of three (spectroscopy; data and software; detector), the same three
    as last year's report; one sentence of them on the cover and a key number on slide 2.
  - The light injection system has its own slide, first under point 3, with CERN's SciFi photo.
    What the group did on it in 2026 is an open mark: no source at hand says.
  - „Kas ką daro“ and „Ką grupė duoda LHCb“ are gone; their content is on the directions slide and
    on the two slides of point 3.
  - Outreach is one slide and holds the year's media chart; teaching moved to the students' slide.
  - The paper with Rapševičiūtė is on „Straipsniai ir pranešimai“; the Veritasium mention and the
    LRT nomination are on the slides in the owner's words, each with an open mark, since neither
    could be confirmed from a public page.
  - Cut from the talks list for room: the DPA and RTA meeting (it is on slide 9) and the Japan
    project's kick-off.

- 26 Nov 2026, the owner: "The hexes with pictures should be larger, and then we can use the same
  layout to focus on who's doing what, select one or few people at a time". The honeycomb is 112 px a
  tile (88 before, 106 on 25 Nov) and no wider than the six columns in use; `HexTeam` has `focus`. The
  directions slide and the PhD slide are the honeycomb with clicks (Claude's choice of slides); the
  students' slide keeps its panels, for the theses and the placements. The direction's sentence
  moved to the cover to give the tiles the height.

- 26 Nov 2026, the owner, after reading the reworked deck: "Don't need slide 2. My photo is a
  incorrectly cropped in 3. Mikas also defended MSc thesis. It's clear what grey ones are, don't
  need to state it. Moksline veikla with these hexes should go directly after the group
  introduction. atviro žavesio - open charm in italic. veritasium need a screenshot, on randomness.
  11 11 we didn't do. need more info on 11 18 event in the embassy, a photo. VU atvirojo mokslo we
  din't get, don't mention. mention Guste only in growth in 2027. margarita MSc not on Velo,
  Dominykas still in year 1. Rework the style / flow / wording a bit." Then the owner's screenshot
  of the Veritasium video. Done:
  - The numbers slide is gone: 17 slides.
  - The directions slide follows the group slide and carries point 1's kicker (the consortium's
    point 1 asks for the group's direction); point 5 opens with the pentaquark slide.
  - Gustė is on the group slide's new 2027 step only, with two open places (Claude's reading of
    "only in growth in 2027": the step the deployed e3e04c3 had). With the October workshop
    (below) it is the deck's only look ahead; to drop it, set the group slide back to `clicks: 2` and three years. Her line on the PhD slide
    is gone.
  - „atviro žavesio“ is *open charm*, in italics, in the title and the text of slide 12 (Claude's
    reading: the English term in place of the calque; the notes explain it in a sentence).
  - The Veritasium frame is on slide 13 with the video's title and its views; the open mark is
    closed. The frame is cut from the owner's screenshot and credited on the last slide.
  - The Reinterpretation workshop (11 Nov) and VU's open-science competition are off the slides
    and the notes.
  - The embassy event has its own panel on slide 10 (from the Tokyo talk's Brief) and a marked
    place for its photo: none was found in Drive, Gmail or on this Mac, and no public page
    reports the event. The talks list names it as the project's presentation, not as a "forum"
    (a name an earlier draft had without a source).
  - Sophia and Mikas: MSc theses defended. Margarita: writing hers, no topic on the slide (not
    VELO; her VELO placement at CERN stays under the placements). Dominykas: MSc year 1.
  - The grey tiles' legend is gone.
  - The owner's tile uses the OpenData talk's portrait (`2026_10_21_OpenData/public/figures/people/
    mindaugas-sarpis.jpg`): the old square was a stage shot from below, face low and turned.
    Twelve other tiles are reframed with `pos`/`zoom` in `setup/team.ts`.
  - Style, from a sheet review by a subagent: the list line-height, uneven panels evened out on
    slides 7, 9, 10, 14 and 16, the tiles' names at the type floor, the leader's rim fading with
    his tile, slides 9, 12, 14 and 16 at the default type size. Not taken: abbreviated month names
    in the dated lists (the numeric „09 15“ is the Lithuanian form) and moving „Lietuva ir CERN“
    before LHCb Week.

- 26 Nov 2026, the owner: "workshop with japanese colleagues will be held in October". One line
  on slide 10, „Kitas bendras darbo seminaras: 2027 m. spalį“ (Claude's reading: the next October,
  2027; no place given, so none is named).

## Verify

```bash
pnpm talk check ldfk     # the lockfile, videos:check, a build into /tmp/talk-ldfk/site
pnpm talk lint ldfk      # 0 errors; CHECK and WORDS warnings are expected
pnpm talk shots ldfk --sheet
pnpm -C talks/2026_12_02_LDFK export --with-clicks   # the PDF, one page per click; move it into public/
pnpm talk ready ldfk     # before the venue: needs the open marks settled
```
