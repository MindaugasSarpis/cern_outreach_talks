**Superseded on 4 Dec 2026 by `notes/storyboard-v2.md` (Act 1 rebuilt as one flow, B2); kept as the 3 Dec record.**

# Act 1 "Out": footage, numbers and licences

Working document for Task 5 (the slides), 3 Dec 2026. The design: `docs/superpowers/specs/2026-12-03-mastertalk-seminar-design.md`
§4 (Act 1 row) and §9 ("Act 1's zoom"). Plain statements; no speaker script.

## How the act is built

The spine is the owner's SpaceEngine edit `spaceengine/nftmc_zoom.mp4` (4:27.6, 1080p60), from FTMC in
Saulėtekis to the cosmic web. It is cut into five consecutive segments at its real speed (no remap: no
segment is too fast to watch; the fastest, zoom 2, is 17 s of the Sun's glare and a camera swing). The
segments together run source 0–253.45 s without a gap or an overlap (15 207 frames at 60 fps), and end on
the same frame Innoday's `nftmc_zoom_web.mp4` ends on (the takeover frame of Innoday, Karjera and this
talk's 26 Oct deck). After 253.45 s the source's web goes hazy and then holds; that tail is not used.

The zoom does not pass Mars or Saturn: SpaceEngine's camera leaves the Earth, swings past the Sun's glare
and flies on out. Each stop is cut in where the zoom is at that stop's scale:

- **Mars** after the Earth has shrunk to a thin crescent (the zoom is past the Moon's distance, the Sun
  about to come into view);
- **Saturn** after the Sun has become a small star (outer Solar System scale);
- **the Cosmic Cliffs** (Webb) inside the flight through the Milky Way's stars, just before its dust
  (a star-forming region 7 600 light-years away, inside our galaxy);
- the galaxy, the Local Group and the web are the zoom's own pictures; the act ends on the web's last
  frame turning into grains (`<StageTakeover>`, Task 4).

## Sound

The zoom segments and the Mars and Webb clips are silent (the edit's music and the Webb reel's music
have no checked licence). Under them plays the talk's existing Starfire bed (Scott Buckley, CC BY 4.0;
`public/audio/starfire_bed.m4a`, already in this deck), run by the soundtrack, from slide 1 through slide 9. On slide 4
Cassini plays its own score; the bed steps back there and returns on slide 5 (controller's ruling,
3 Dec).

## (a) Slides

Times are in each clip's own time (m:ss). Numbers go on screen as HTML (number and unit only), low left
as `.nums` does, from the time code to the end of the clip; each clip ends and waits for the press.

In the deck (3 Dec, Task 5): deck slide 1 is the zoom's first frame as a still (`figures/act1_zoom_first.jpg`),
so the deck opens quiet and the first press starts the zoom and the bed; the table's slides 1–2 are deck
slides 2–3, slide 2a (Opportunity, added 3 Dec at the owner's request) is deck slide 4, and slides 3–9 are
deck slides 5–11. Act 1 is deck slides 1–11. Each number shows when its clip reaches the time code (`<AtClip :at>`, setup/AtClip.vue).

| # | Clip | In/out | What is seen | Number (fact id, at) | Duration |
|---|---|---|---|---|---|
| 1 | `act1_zoom_1_earth.mp4` | full | FTMC, Saulėtekis, Vilnius, Lithuania (Google Earth, to 0:29.9), the clouds, the Earth's limb, the whole Earth, the Earth shrinking to a crescent | `12 756 km` (`earth-diameter-12756-km`, 0:56, the whole Earth); `384 400 km` (`moon-distance-384400-km`, 1:04, the Earth a crescent) | 1:10.5 |
| 2 | `act1_mars_curiosity.mp4` | full | Curiosity's Mastcam panorama from Mount Sharp, Gale Crater (7 Feb 2025): the whole panorama, a slow pan along it (the crater floor, a mesa, the crater rim on the horizon), the whole panorama again | `228 000 000 km` (`mars-sun-distance-228-million-km`, 0:03) | 1:00 |
| 2a | still `figures/opportunity_last_frame.jpg` (PIA22929) | — | Opportunity's last Pancam frame (sol 5111, 10 Jun 2018), noisy and incomplete, whole on black and scaled to the slide's height, never cropped: its black lower quarter was never sent. The owner says the line "my battery is low and it's getting dark" himself, as people put it (Jacob Margolis's interpretation, 12 Feb 2019, not words the rover sent); nothing on screen but the number | `45 km` (`opportunity-rover-distance-45-km`, on entry; also cited: `opportunity-rover-design-life-90-sols`, `opportunity-rover-last-data-sol-5111`, `opportunity-tau-10-5-energy-21-wh-2018-06-10`, `opportunity-battery-low-line-is-margolis-interpretation`) | ~0:30 |
| 3 | `act1_zoom_2_sun.mp4` | full | the Sun's glare as the camera swings past it, then the Sun a small star on the Milky Way's band | — | 0:17 |
| 4 | `act1_cassini_dives.mp4` | full | Cassini at Saturn (0:00–0:36), then the Grand Finale: the dives between the planet and its rings, the plunge into the atmosphere (0:37–1:47); NASA/JPL animation | `1 400 000 000 km` (`saturn-sun-distance-1432-million-km`, 0:05) | 1:47 |
| 5 | `act1_zoom_3_stars.mp4` | full | the Sun's glare shrinking to one star among others (to ~0:25), drifting with the band, then the flight past the stars (streaks from ~0:45) into the Milky Way's dust | `4.2 light-years` (`proxima-centauri-4-25-light-years`, 0:25, the Sun one star among others) | 1:07 |
| 6 | `act1_webb_cliffs.mp4` | full | the Cosmic Cliffs in the Carina Nebula, Webb's NIRCam image, in slow pans with depth | `7 600 light-years` (`cosmic-cliffs-ngc3324-7600-light-years`, 0:05) | 1:29 |
| 7 | `act1_zoom_4_galaxy.mp4` | full | through the Milky Way's dust lanes, over its core, the whole spiral (~0:35), turning edge-on and shrinking to a speck among other galaxies | `100 000 light-years` (`milky-way-100000-light-years`, 0:35) | 0:49.5 |
| 8 | `act1_zoom_5_web.mp4` | full | other galaxies receding (the Local Group's scale), ~20 s of near-black flight (0:02–0:22), the cosmic web from ~0:22 | `2 500 000 light-years` (`andromeda-2-5-million-light-years`, 0:02) | 0:49.5 |
| 9 | still `figures/act1_web_last.jpg` (no leading slash, on purpose: the venue zip) → `<StageTakeover src="figures/act1_web_last.jpg">` | — | the web's last frame (the same picture slide 8 ends on) breaking into grains | `46 000 000 000 light-years` (`observable-universe-radius-46-gly`, on entry; to the edge, a radius) | ~1:00 |

Notes for the numbers:
- The numbers grow along the zoom, and past the Moon each distance is from the Sun (Mars, Saturn), then
  light-years. The 17 s Sun cut (slide 3) carries no number, so 150 000 000 km does not fall between
  Mars and Saturn (controller's ruling, 3 Dec; `earth-sun-distance-150-million-km` stays in the bank).
- `4.2 light-years`: the fact stores 4.25 (NASA); the bank says to show 4.2.
- `1 400 000 000 km`: the fact stores 1432.0 million km, about 1.4 billion.
- `46 000 000 000 light-years` is the distance to the edge (the radius of the observable universe), not
  its diameter; the source does not support "93 billion across".
- Slide 8's number is Andromeda's distance, for the scale where the Milky Way's neighbours are specks;
  Andromeda is not named in the picture.
- Lithuanian cut: the numbers stay HTML; decimal comma (`4,2`), no-break spaces.

## (b) Assets and licences

| Asset | Used in | Source URL | Licence | Credit line |
|---|---|---|---|---|
| The zoom (SpaceEngine renders, the owner's edit `nftmc_zoom.mp4`, Resolve) | clips 1, 3, 5, 7, 8; still 9 | the owner's file; SpaceEngine: https://spaceengine.org | the owner's own edit of SpaceEngine renders (design §7: "SpaceEngine edits are the owner's") | Zoom: the speaker's SpaceEngine edit |
| Google Earth imagery (zoom 1, 0:00–0:29.9) | clip 1 | https://www.google.com/earth/ ; attribution rules: https://about.google/brand-resource-center/products-and-services/geo-guidelines/ | Google Earth terms: use in video with the attribution visible; the "Google Earth" logo is burnt into every Earth frame and the providers are named in the footage | Google Earth; Landsat / Copernicus; Airbus, CNES / Airbus, Maxar Technologies |
| The cosmic web (zoom 5, from 0:22; still 9) | clip 8, still 9 | "Cosmic Bubble Bath: How the First Galaxies Reionize the Universe", https://mediaspace.illinois.edu/media/t/1_um7mayva (NCSA AVL, CADENS, NSF ACI-1445176) | not stated on the page (University of Illinois); credited as in Innoday and Karjera; **unconfirmed** (concern 2) | Cosmic web: NCSA Advanced Visualization Lab ("Cosmic Bubble Bath", NSF) |
| Mars panoramas | clip 2 | NASA SVS 31343 "Curiosity Mars rover panoramas", https://svs.gsfc.nasa.gov/31343/ (file `mars_pia26551_zoom_and_pan.mp4`, 3840×2160); the image: https://photojournal.jpl.nasa.gov/catalog/PIA26551 ; NASA media guidelines: https://www.nasa.gov/nasa-brand-center/images-and-media/ | public domain (NASA work; SVS credits as listed) | NASA/JPL-Caltech/MSSS; NASA's Scientific Visualization Studio |
| Cassini's Grand Finale (2017) | clip 4 | https://www.jpl.nasa.gov/videos/cassinis-grand-finale/ ; https://commons.wikimedia.org/wiki/File:Cassini%27s_Grand_Finale.ogv | public domain (PD-USGov-NASA on Commons); NASA logo at its end not used | Cassini: NASA/JPL-Caltech (film by Erik Wernquist, music by Cristian Sandquist) |
| Webb, the Cosmic Cliffs | clip 6 | "Exploring the Cosmic Cliffs in 3D" (NASA's Universe of Learning, STScI, 7 May 2025), https://svs.gsfc.nasa.gov/31348 (also https://svs.gsfc.nasa.gov/14833); the library's `webb_reel.mp4` 1:29–2:58 shows the same moves as its ~0:04–1:35 (compared on contact sheets, 3 Dec); the image: https://science.nasa.gov/missions/webb/nasas-webb-reveals-cosmic-cliffs-glittering-landscape-of-star-birth/ | public domain (NASA media guidelines, https://www.nasa.gov/nasa-brand-center/images-and-media/; made by STScI under NASA award NNX16AC65A); the SVS versions' music is production music, and the reel's music is not used (the clip is silent) | NASA, ESA, CSA, STScI; visualisation: G. Bacon, F. Summers et al. (STScI), NASA's Universe of Learning |
| `opportunity_last_frame.jpg` (PIA22929, "Opportunity's Last Message", 1024×1024, 8-bit grey) | still 2a | https://science.nasa.gov/resource/opportunitys-last-message/ ; the same frame on Commons: https://commons.wikimedia.org/wiki/File:NASA-MarsOpportunityRover-LastImage-PanCam-Sol5111-20180610.jpg (in `assets/photos/photos.toml`) | NASA/JPL image use policy (https://www.jpl.nasa.gov/jpl-image-use-policy/) | Opportunity: NASA/JPL-Caltech/Cornell/ASU |
| `act1_zoom_first.jpg` (the first frame of clip 1) | deck slide 1 | our own frame of the zoom | as the zoom above | as the zoom above |
| `act1_web_last.jpg` (the last frame of clip 8, source 253.433 s) | still 9 | our own frame of the zoom | as the zoom and the web above | as the zoom and the web above |

On the credits slide (tiny print, last slide), add: Mars: NASA/JPL-Caltech/MSSS; NASA's Scientific Visualization Studio · Opportunity: NASA/JPL-Caltech/Cornell/ASU · Cassini: NASA/JPL-Caltech ·
the Cosmic Cliffs: NASA, ESA, CSA, STScI; visualisation: G. Bacon, F. Summers et al. (STScI), NASA's Universe of Learning; the zoom, Google Earth and the web credits are there already.

## (c) Clip names

Talk release `videos-2026-00-00-mastertalk` (talk-owned, in `videos/manifest.toml`):

- `act1_zoom_1_earth.mp4`
- `act1_mars_curiosity.mp4`
- `act1_zoom_2_sun.mp4`
- `act1_cassini_dives.mp4`
- `act1_zoom_3_stars.mp4`
- `act1_webb_cliffs.mp4`
- `act1_zoom_4_galaxy.mp4`
- `act1_zoom_5_web.mp4`

Library (by name, not in the manifest): none is played whole in Act 1. `cassini_grand_finale.mp4` (3:41)
is the alternative to clip 4 if the owner wants the whole film with its title and date cards (+1:54).

## (d) The final frame

`talks/2026_00_00_MasterTalk/public/figures/act1_web_last.jpg` (1920×1080, JPEG q 2 ≈ 90+): source
253.433 s of `nftmc_zoom.mp4`, the last frame of `act1_zoom_5_web.mp4` (SSIM 0.98 against the encoded
clip's last frame). In the deck: `figures/act1_web_last.jpg` (no leading slash, on purpose: the venue build rewrites a leading `/figures` to a path above the zip folder). The older `opener_last.jpg` (26 Oct) is
a frame of the earlier Innoday opener; the two differ slightly (SSIM 0.96).

## (e) Running time

| | |
|---|---|
| Zoom segments (5) | 4:13.5 |
| Stops (Mars, Cassini, Webb) | 4:16 (1:00 + 1:47 + 1:29) |
| Takeover (slide 9) | ~1:00 |
| Opportunity's last frame (slide 2a, 3 Dec) | ~0:30 |
| Footage, Opportunity's frame and the takeover | about 10:00 (9:30 without Opportunity) |
| With the owner's words at each clip's end (~30 s on each slide) | 14.3 min with Opportunity (`pnpm talk map`, 3 Dec: deck slides 1–11 timed 14.3 min) |

## Remaking the raws

The raws are cut on this machine into the main checkout's `videos/raw/` (one copy per machine); they are
not on gdrive, so never run a plain `videos:sync` for this talk. In the render slot
(`flock /tmp/slidev-stage-shots.lock`), with the env's ffmpeg first on PATH:

- Zoom segments, from `spaceengine/nftmc_zoom.mp4`: `ffmpeg -ss S -i nftmc_zoom.mp4 -t D -map 0:v:0 -an
  -map_metadata -1 -write_tmcd 0 -c:v libx264 -preset medium -crf 14 -profile:v high -pix_fmt yuv420p
  -movflags +faststart NAME`, with (NAME, S, D): (`act1_zoom_1_earth.mp4`, 0, 70.5),
  (`act1_zoom_2_sun.mp4`, 70.5, 17.0), (`act1_zoom_3_stars.mp4`, 87.5, 67.0),
  (`act1_zoom_4_galaxy.mp4`, 154.5, 49.5), (`act1_zoom_5_web.mp4`, 204.0, 49.45).
- `act1_cassini_dives.mp4`, from the library raw `cassini_grand_finale.mp4` (presentation_tools
  `videos/raw/`): `-filter_complex "[0:v]trim=0:37,setpts=PTS-STARTPTS[v1];[0:v]trim=129.5:200.5,setpts=PTS-STARTPTS[v2];[v1][v2]xfade=transition=fade:duration=1:offset=36,format=yuv420p[v];[0:a]atrim=0:37,asetpts=PTS-STARTPTS[a1];[0:a]atrim=129.5:200.5,asetpts=PTS-STARTPTS[a2];[a1][a2]acrossfade=d=1,afade=t=out:st=105:d=2[a]"`,
  x264 CRF 14, AAC 256k.
- `act1_webb_cliffs.mp4`, from the library raw `webb_reel.mp4`: `-ss 89 -i webb_reel.mp4 -map 0:v:0 -an`,
  x264 CRF 14.
- `act1_mars_curiosity.mp4`: SVS's `mars_pia26551_zoom_and_pan.mp4` (https://svs.gsfc.nasa.gov/vis/a030000/a031300/a031343/mars_pia26551_zoom_and_pan.mp4, sha256 a1621358…a1f33c0), unchanged, renamed.
- The still: `ffmpeg -ss 253.4333 -i nftmc_zoom.mp4 -frames:v 1 -q:v 2 act1_web_last.jpg`.

Then `pnpm talk render -- slidev-videos encode --project talks/2026_00_00_MasterTalk --only <names>`.

## Concerns for the owner

1. **Length.** The footage and the takeover run 9:30 (about 10:00 with Opportunity's frame); with about 30 s of the owner's words at each
   clip's end the act is 14.3 min timed with Opportunity (about 14 min without), against the design's ~15. Room to add, all licensed and at
   hand: the whole Cassini film by name (`cassini_grand_finale.mp4`, 3:41, +1:54, with its title and
   date cards); SVS 31343's second panorama (PIA26552, 1:00; its mosaic leaves black corners in most
   frames, so it was left out).
2. **The cosmic web's licence** (zoom 5 from 0:22, the still, the takeover): credited as Innoday and
   Karjera do, to NCSA's Advanced Visualization Lab ("Cosmic Bubble Bath", NSF). The likely source page
   (Illinois MediaSpace, CADENS, NSF ACI-1445176) states no licence. Open since Innoday; the owner or
   the AVL to confirm.
3. **Sound.** The zoom's own music (the owner's Resolve edit) and the Webb reel's music have no checked
   licence, so those clips are silent and the talk's Starfire bed plays under them (see Sound);
   Cassini keeps Cristian Sandquist's score from the NASA film (public domain as a NASA work on
   Commons). For the owner: restoring the edit's own music would mean re-cutting the zoom segments
   with their audio under new clip names and publishing them again.
4. **Burnt-in text.** Clip 1 carries Google Earth's logo and its imagery providers (required
   attribution). Cassini's title and date cards are cut out; nothing else in the stops has text.
5. **Scale, not the place.** The zoom never shows Mars or Saturn; the stops cut in where the zoom is at
   their scale (above). If the owner wants the planets themselves in the flight, that is a new
   SpaceEngine render, his to make (design §9).
6. **`pnpm talk check` until Task 5.** Resolved (3 Dec): `videos:check` reported the eight new clips as
   UNUSED MANIFEST until the deck referenced them; it passes since Task 5's slides are in.
