#!/usr/bin/env python3
"""The deck the dive's take is recorded from (MasterTalk B3, 4 Dec 2026; notes/storyboard-v2.md, beat 2.4).

Writes dive_take.md beside deck.md (gitignored by the run: dive_atoms.sh deletes it after the build): the deck's
headmatter, then four slides: 1 the web's pose (the morph's source), 2 deck slide 6 (<FunnelMorph span 3>, so the
funnel shows on 2-4), 3 deck slide 7 (down the funnel to the CMB disk, its frontmatter copied from deck.md), 4 the
dive: from slide 7's last pose the camera holds 1 s, then dives to dist 0.6 before the disk over 6 s, and holds.
`slidev-stage-record --slides 4` films slide 4 arriving from slide 3 settled at its last pose, so the take's first
frame is deck slide 7's last frame (without its number, which is slide 7's HTML).

  python3 videos/clips/dive_take.py   # in the talk directory
"""
import re
from pathlib import Path

deck = Path('deck.md').read_text()
parts = deck.split('\n---\n')
head = parts[0] + '\n---\n'                      # '---\n<headmatter>' up to its closing line
head = re.sub(r'\ninfo: \|\n(  .*\n)+', '\ninfo: the dive take (videos/clips/dive_take.py)\n', head)


def frontmatter_before(marker):
    """the frontmatter block of the slide whose body holds `marker`"""
    i = deck.index(marker)
    end = deck.rindex('\n---\n', 0, i)
    start = deck.rindex('\n---\n', 0, end)
    return deck[start + 5:end]


fm6, fm7 = frontmatter_before('<!-- Beat 2.2'), frontmatter_before('<!-- Beat 2.3')
last7 = re.findall(r'- \[30, (\{[^\n]*\})\]', fm7)[-1]          # slide 7's last key
dive = f"""space:
  sway: 0
  dim: 0.1
  ambient: 0
  hum: false
  path:
    - [0, {last7}]
    - [1, {last7}]
    - [7, {{ at: [30, 40, -136], dist: 0.6, yaw: 0, pitch: 0 }}]"""
out = head + '\n' + '\n'.join([
    '<!-- 1: the web pose (the morph source) -->',
    '', '---', fm6, '---', '', '<FunnelMorph :span="3" />', '',
    '---', fm7, '---', '', '<!-- 3: deck slide 7 -->', '',
    '---', dive, '---', '', '<!-- 4: the dive -->', '',
])
Path('dive_take.md').write_text(out)
print('dive_take.md: slide 7 last pose', last7)
