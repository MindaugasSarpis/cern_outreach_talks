# What the reference talks did well, for MasterTalk's seamless seminar

4 Dec 2026. Distilled from two longer studies of the owner's reference decks (read the same day from this
worktree, not committed). Paths are relative to `talks/`: Tokyo `2026_11_18_Tokyo` (T), Užsikrauk karjerai
`2026_10_26_UzsikraukKarjerai` (K), Innoday `2026_10_23_Innoday` (I), Licėjus `2026_12_02_Licejus` (L).

The owner, 4 Dec: "the previous talks, tokyo one, uzsikrauk karjerai, innoday were really good ones. Lyceum one
was also good but had audio problems. This pixelated transition I don't like anymore should be more seemless.
The pixels remind me of early pptx."

## Innoday (23 Oct, 27.5 min, a business audience)

"Innoday went great! And it's very good content" (I/CLAUDE.md:3). Slides 2 to 6 ran about 7 minutes with no seam.

1. **The zoom's last frame breaking into a 3D web the camera then flies through** (slides 2→3). The owner, 21 Oct:
   "Slide 2-3 auto move on, and also rotate, fly through this point cloud universe, can be more substantial,
   busy, better resolved". Each grain sits on its pixel's line of sight, so nothing shows until the camera
   moves; 380 000 generated web grains round the frame give the depth. Later he called these "the first few
   very cool slides". This is the "very nice 3d space which could be traversed" MasterTalk lost.
2. **The web's own grains building the funnel** (3→4). The owner, 13 Oct: it "should transition to the funnel by
   arranging particles such that they make up the funnel … And then the mesh appears underneath".
3. **Flights inside the funnel** to the CMB disk (4→5→6): one world, no cut.
4. **The close at eye level beside LHCb, its collision on the music's arrival.** "Looks amazing"; then "make it
   even more spectacular? don't need to rush to zoom out". A 1.83 m person sets the scale.
5. **The music's measured peak after a beat of near-silence**: Starfire's 2:54.85 downbeat, found in the file;
   the recorded close's playback rate slaved to the music, so one clock carries both.
6. **The bookend**: the close flies back down onto NFTMC. "shouldn't there be world zooming out and so on to
   Vilnius?"
7. **The sound level**: "innoday had a good sound level, the bang just has to be substantial, low sound, high
   fidelity" (owner, 1 Dec, L/CLAUDE.md:122).

## Užsikrauk karjerai (26 Oct, 15 min, filmed for TV)

"Innoday went really well, we improved quite a lot for uzsikrauk karjerai, but missed the finale with the crash,
pointcloud blinking from the start and missed soundtrack accent. Other elements from those two are good."

1. **Zoom → web → funnel on one picture all the way** (2→3→4): "take from innoday and improve the point based
   universe web"; "no blue in the back just clear visitble strands, monumental, vast"; "make slide 4 look more
   dramatic, and vast".
2. **Scale jumps inside the zoom as 1.4 s zoom-dissolves**, after "This immediate switch from galaxy to universe
   web and from earth to galaxy doesn't work" (K/scripts/remap_zoom.py).
3. **The detector making the data on screen** (10): grains rise from LHCb and land in the Ωc⁰ bins, each landing
   a click, the peaks rung in Starfire's key (K/setup/DataSfx.vue).
4. **The road round Europe, then the dive home** (13→14 on one pose).
5. **The flag clip's last frame turning into LHCb's point cloud** (15→16, K/setup/LisFlag.vue, SSIM 0.986).
6. **The close timed to Starfire**: the collision on the 1:37.38 arrival, the climb on the breath at 1:54.8;
   "Maximize effect, keeping the soundtrack in mind".
7. **One piece for the whole talk**: "Can we use Scott Buckley starfire for the entire deck? … everything
   coherently connected"; after levelling, "sound is really good now".

## Tokyo (18 Nov, 15 min)

1. **The cover: a collision, and only then the particle out of its flash**: "Need a very cool collision on the
   cover, like from the uzsikrauk karjerai. And only then a pentaquark appears".
2. **The data clip**: "a slow zoomout from close up at eye level, then past a person looking at lhcb and then
   show the data taking"; the low hit on the frame the bunches meet, not on the flash.
3. **The finale on Starfire's arrival**, the bed fading out and Starfire rising from nothing over 6.5 s; "Other
   than that it's good".
4. **Dalitz3D and the moving interiors**: "13 is cool"; then "This talk is good, can we propagate something to
   tools?"
5. **The pentaquark with four heartbeats**: "Slide 7 pentaquark has to be much more substantial"; "Heartbeat
   should be only on slide 7".
6. **A bed that only walks forward**: "the sountrack was just restarted to make the buildup last, it went better in
   uzsikrauk karjerai" (T/videos/music/wonder_bed.py).
7. **Nothing freezes after a clip**: "15 definitely shouldn't freeze, slowly rotate earth, pulse the line";
   `<ClipLoop>` and `<EndDrift>`.

## Licėjus (2 Dec, 23 min, grades 9–12; built in one day from T and K)

1. **Zoom, web and grains as one clip, no press, no pixels**: "transition to slide 3 3d space should be automatic
   and without this pixelation effect".
2. **Warps timed to the music**: "With these warp effects, they look really cool. Match the soundtrack";
   "panning out to cosmic web should be slow and dramatic" (L/videos/clips/licejus_zoom.py).
3. **The low hit**: "the bang just has to be substantial, low sound, high fidelity"; "in one of uzsikrauk
   karjerai renditions the collision was nicely timed and good effect" (L/videos/clips/lowbang.py).
4. **Scenes that never stop**: "The particles shouldn't just stop in the map".
5. **The close as one recorded take split on its click** (25→26→27), "the collision on last slide should fill up
   the screen". Its mix baked offline at measured levels after five rounds of "huge jump in audio!!!".

## Joins that work

| Join | Where it lives | What it needs |
|---|---|---|
| **Frame-match takeover**: a clip ends on a frame, the next slide opens on that frame as a still, the still becomes grains on their pixels' lines of sight, then the camera moves | I and K `setup/WebTakeover.vue` + `takeover.js`; the engine's `<StageTakeover>` (rc.2 on, `look="world"` rc.5); K `LisFlag.vue` + `lisGrains.js` with a depth map | the clip cut on the exact frame (SSIM ≥ 0.98 against the still); the clip slide's `space.path` cuts the camera to the takeover pose under the clip; `cameraRate [[0,0],[4,0],[6,1]]` holds the camera for the dissolve |
| **Procedural depth round the frame** (what makes the web traversable) | `takeover.js` `buildCosmos` / `makeCosmos` (I, K; this talk's copy is identical to K's) | the frame's colours; a hub at [30.6, 40.8, −86] for the knot; a path that turns round the knot and passes through the web (I/deck.md:96-110) |
| **Grain morph**: the same grains become the next form | `funnel.js` `funnelSeq` (I, K, here) | the source grains with targets (`setTargets`); world clock; morph 0–4.4 s, body, mesh |
| **One camera through one world** | K 10→11→12, 13→14 and the close; the pilot's stations here | stations close together (no empty flights); `space.path` keys every ~1.5 s for eases (I history:644-646) |
| **Dissolve inside a recorded clip** | T `videos/finale/segments.sh` (xfade), K `scripts/remap_zoom.py` (zoom-dissolves), L `licejus_zoom.py` (frame-exact concat) | the takes cut from one source or one recording; x264 crf 17, aq-mode 3 against blocking in the dark |
| **World → recorded take that starts on the world's frame**, and one take split on its clicks | L close6 / close_thanks6; T takes.md | the take recorded from the same deck and pose; an empty slide before each take (T pitfall 7) |
| **Clip → loop hand-over** | T `setup/ClipLoop.vue`, `EndDrift.vue`, `AtClipEnd.vue` | a loop cut from the same take starting on the frame after the clip's last |
| **Subject continuity under a clip** | K deck.md:283 (the world cut to the next pose under `lhcb.mp4`) | the clip ending on the subject the next slide shows |
| **Music-led accents** | K `InsideLhcb.vue` `sync-to`; the engine's `music.accent(src, at, { call })`, `drop`, `clock: music`, `recorded: { kind, music, at }` | the peak read from the file's loudness curve, confirmed by ear; the picture follows the music, never the reverse |
| **Accents baked into a clip** | L `lowbang.py`, `riser.py`; T `videos/clips/data_swoosh.py` | the crossing read frame by frame; the mix at measured levels, −16 LUFS, played at 0.5 |

## Rejected

- **Dust and pixels.** Every deck set `videos.transition: dust`; the owner now calls it "early pptx" and
  "cheap". `exit="push"` throws the clip's grains past the camera: the same look. Licėjus still had three dust
  arrivals in its middle (L/deck.md:106, 210, 228), which is where it read as slides.
- **Cuts out of the zoom.** MasterTalk's Act 1 (3 Dec) stopped the zoom five times for Mars, Opportunity,
  Cassini and Webb: "jumping to videos / stills from the zoomout video breaks the flow … cassini and such are out
  of place". The owner: "cassini would go as a separate block after the zoomout in order not to break it".
- **Flat stills and flat overlays.** "web of the universe looks like a flat image": the takeover without the
  depth round it and without the flight. T's QcdStorm, QuarkRecipes and Dalitz3D fade in on their own canvases
  over a darkened world, five times in a row; the placeholder act stills; empty flights between far stations
  (K: 5.5 s of empty blue).
- **The static spectrum.** Act 4's placeholder still of the 2019 peaks; T's "too static" Dalitz edge and frozen
  globe; "15 definitely shouldn't freeze".
- **Sound.** Flight and clip whooshes ("transitions were like driving sounds"); a high zoom swoosh; a pulsating
  drone; a hum longer than "2-3s"; music too loud twice (0.9 → 0.3); accents on the world clock (K's missed
  accent); live cross-track drops ("it blasts at first then quiets donwn").
- **Licėjus' venue audio.** From the zip on the owner's Mac over HDMI, "the entire soundtrack didn't work just
  the way effect", and "+- also didn't work": the music went through Web Audio, probably opened on the laptop's
  speakers before HDMI came up; the clips (plain `<video>`) played. Fixed in the talk after the event
  (L/setup/main.ts: `musicFollowsTheOutput`, `masterSound`, `holdOnOverlap`) and in the engine from rc.1 (the
  music on its own `<audio>`, outputs followed on `devicechange`, one master `+` `-` `0` for music, clips and
  effects). Not yet heard on the Mac over HDMI.
- **The live heavy close.** K's 1.1 M grains went white on the M2 while filmed; Innoday's M2 "can't quite handle
  the final slide". Hence ~600 k grains a slide and a recorded finale.
