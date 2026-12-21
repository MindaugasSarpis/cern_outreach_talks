"""talk_lint.py, talk_map.py and the deck parser on two small fixture talks.

python3 -m unittest discover -s tests
"""
import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import talk_deck as td      # noqa: E402
import talk_lint            # noqa: E402
import talk_map             # noqa: E402

FIX = HERE / "fixtures"
LT = FIX / "lt_talk"
EN = FIX / "en_talk"
NOTES = FIX / "notes_src_talk"
BANK = FIX / "facts.jsonl"


def lint(talk, release=False):
    return talk_lint.Lint(talk, release, BANK).run()


def codes(lt, code):
    return [f for f in lt.findings if f.code == code]


class DeckParser(unittest.TestCase):
    def test_slides_frontmatter_notes(self):
        d = td.parse_deck(EN / "deck.md")
        self.assertEqual(len(d.slides), 6)
        self.assertEqual([s.number for s in d.slides], [1, None, 2, 3, 4, 5])
        self.assertEqual(d.headmatter["duration"], "10min")
        self.assertEqual(d.slides[0].layout, "cover")
        self.assertTrue(d.slides[1].hidden)
        self.assertTrue(d.slides[2].notes.startswith("Speaker (~2 min)"))
        self.assertIn("not a slide separator", d.slides[2].content)     # fenced --- skipped

    def test_flow_mapping(self):
        d = td.parse_deck(LT / "deck.md")
        self.assertEqual(d.slides[2].frontmatter["space"], {"at": "hero", "dist": 12})
        self.assertEqual(d.headmatter["addons"], ["slidev-addon-videos", "slidev-addon-stage"])

    def test_yaml_subset(self):
        y = td.parse_yaml("a: 1\nb: { x: [1, 2.5, 'q'], y: true }  # c\ninfo: |\n  two\n  lines\nlist:\n  - one\n  - k: v\n")
        self.assertEqual(y["a"], 1)
        self.assertEqual(y["b"], {"x": [1, 2.5, "q"], "y": True})
        self.assertEqual(y["info"], "two\nlines\n")
        self.assertEqual(y["list"], ["one", {"k": "v"}])

    def test_durations(self):
        self.assertEqual(td.parse_duration("30min"), 30)
        self.assertEqual(td.parse_duration("1h30min"), 90)
        self.assertEqual(td.parse_duration("6:30"), 6.5)
        self.assertEqual(td.parse_duration(12), 12)
        self.assertIsNone(td.parse_duration("soon"))


class LithuanianFixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.l = lint(LT)

    def test_lang(self):
        self.assertEqual(self.l.lang, "lt")

    def test_cyrillic(self):
        f = codes(self.l, "CYRILLIC")
        self.assertEqual(len(f), 1)
        self.assertEqual((f[0].severity, f[0].slide), ("error", 3))

    def test_lhcb_uppercase(self):
        hits = sorted((f.slide, f.line) for f in codes(self.l, "LHCB-UPPER"))
        # the cover byline, the section title, the kicker; the cover title's <span class="nc"> is fine
        self.assertEqual([s for s, _ in hits], [1, 2, 3])
        byline = codes(self.l, "LHCB-UPPER")[0]
        self.assertIn(".mt-md", byline.message)
        self.assertEqual(byline.severity, "error")

    def test_check_warning_then_error(self):
        # [CHECK …] and [PATIKSLINTI …] on slide 3, [ASR …] on slide 5; the headmatter's
        # info, which names [PATIKSLINTI], is not a mark
        found = codes(self.l, "CHECK")
        self.assertEqual([(f.slide, f.line) for f in found], [(3, 50), (3, 51), (5, 72)])
        self.assertEqual({f.severity for f in found}, {"warning"})
        self.assertIn("[PATIKSLINTI: ar tikrai 5600 tonų?]", found[1].message)
        self.assertIn("[ASR: re-listen]", found[2].message)
        self.assertEqual([f.severity for f in codes(lint(LT, release=True), "CHECK")], ["error"] * 3)

    def test_optional_mark_stays_a_warning(self):
        # [PATIKSLINTI, neprivaloma: …] on slide 5 is a question the talk can go without
        for release in (False, True):
            found = codes(lint(LT, release=release), "CHECK-OPTIONAL")
            self.assertEqual([(f.slide, f.line, f.severity) for f in found], [(5, 73, "warning")])
            self.assertIn("[PATIKSLINTI, neprivaloma: ar paminėti, kas pakvietė]", found[0].message)

    def test_optional_pattern(self):
        opt = lambda s: bool(talk_lint.OPTIONAL_MARK.search(s))
        self.assertTrue(all(map(opt, ("[CHECK, optional: x]", "[PATIKSLINTI, neprivaloma: …]",
                                      "[PATIKSLINTI (neprivaloma) kas?]", "[CHECK optional]", "[TODO, Optional: poza]"))))
        self.assertFalse(any(map(opt, ("[CHECK: is it optional?]", "[CHECK the optional part]",
                                       "[PATIKSLINTI: privaloma]", "[PATIKSLINTI]", "optional [CHECK]"))))

    def test_open_marks_pattern(self):
        hit = lambda s: bool(talk_lint.OPEN_MARK.search(s))
        self.assertTrue(all(map(hit, ("[CHECK]", "[CHECK: masė]", "[PATIKSLINTI, neprivaloma: …]",
                                      "09:53 [ASR]", "[TODO poza]"))))
        self.assertFalse(any(map(hit, ("[CHECKED]", "[ASRS]", "[check]", "CHECK:", "[Patikslinta]"))))

    def test_timing_over(self):
        t = self.l.timing
        # 0.5 + 0.5 + 3 + 1 (manifest trim wins over the frames index and the notes) + 2.5
        self.assertAlmostEqual(t["total_minutes"], 7.5)
        self.assertEqual(t["duration_minutes"], 5)
        self.assertEqual(len(codes(self.l, "TIME-OVER")), 1)
        self.assertEqual(codes(self.l, "TIME-NODUR"), [])

    def test_facts(self):
        self.assertEqual([f.message for f in codes(self.l, "FACT-UNKNOWN")], ["fact 'lt-missing-fact' is not in the bank"])
        self.assertEqual(len(codes(self.l, "FACT-UNUSABLE")), 1)

    def test_a_cited_fact_without_a_url_is_an_error_for_this_talk(self):
        import facts as fx
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            entries = [json.loads(l) for l in BANK.read_text().splitlines() if l.strip()]
            nourl = dict(entries[0], id="a-private-report", source_url=None, verdict="confirmed",
                         verified_on="2026-12-14", verified_by="test")
            fx.write_bank(entries + [nourl], tmp / "facts.jsonl")
            talk = tmp / "2099_01_01_T"
            talk.mkdir()
            (talk / "deck.md").write_text("---\ntitle: T\n---\n\n# One\n\n<!-- facts: a-private-report -->\n\n<!-- notes -->\n")
            found = codes(talk_lint.Lint(talk, False, tmp / "facts.jsonl").run(), "FACT-NO-URL")
            self.assertEqual([(f.severity, f.slide) for f in found], [("error", 1)])
            self.assertIn("'a-private-report' has no source_url", found[0].message)
            other = tmp / "2099_01_02_U"                  # a talk that does not cite it is not affected
            other.mkdir()
            (other / "deck.md").write_text("---\ntitle: U\n---\n\n# One\n")
            self.assertEqual(codes(talk_lint.Lint(other, True, tmp / "facts.jsonl").run(), "FACT-NO-URL"), [])

    def test_lithuanian_typography(self):
        self.assertTrue(any("6,8" in f.message for f in codes(self.l, "LT-DECIMAL")))
        self.assertEqual(len(codes(self.l, "LT-QUOTES")), 1)
        self.assertTrue(any("26 659" in f.message for f in codes(self.l, "LT-THOUSANDS")))
        self.assertEqual([f.slide for f in codes(self.l, "LT-ENGLISH")], [5])

    def test_other_checks(self):
        self.assertEqual([f.slide for f in codes(self.l, "EMOJI-HEADING")], [3])
        self.assertEqual([f.slide for f in codes(self.l, "NO-SRC")], [3])
        small = codes(self.l, "FONT-SMALL")
        self.assertEqual(len(small), 1)
        self.assertIn(".card p", small[0].message)

    def test_cli_exit_and_json(self):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = talk_lint.main([str(LT), "--json", "--facts", str(BANK)])
        self.assertEqual(rc, 1)
        rep = json.loads(out.getvalue())
        self.assertFalse(rep["ok"])
        self.assertEqual(rep["lang"], "lt")
        self.assertIn("LHCB-UPPER", rep["counts"])
        self.assertIn("error(s)", err.getvalue())


class CleanFixture(unittest.TestCase):
    def test_no_errors(self):
        l = lint(EN)
        errors = [f for f in l.findings if f.severity == "error"]
        self.assertEqual(errors, [], [(f.code, f.message) for f in errors])
        self.assertEqual(l.lang, "en")
        # cover 1 + 2 + the clip's 0:30 from its comment + 1.5 over a loop (the loop adds nothing) + 0.5;
        # the hidden slide's 5 min do not count
        self.assertAlmostEqual(l.timing["total_minutes"], 5.5)
        self.assertEqual(codes(l, "SLIDE-REF"), [])

    def test_exit_zero(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(talk_lint.main([str(EN), "--facts", str(BANK)]), 0)

    def test_release_with_an_optional_check(self):
        # the deck's only mark is [CHECK, optional: …]: --release still passes
        l = lint(EN, release=True)
        self.assertEqual([f.code for f in l.findings if f.severity == "error"], [])
        self.assertEqual([f.slide for f in codes(l, "CHECK-OPTIONAL")], [2])
        with redirect_stdout(io.StringIO()):
            self.assertEqual(talk_lint.main([str(EN), "--release", "--facts", str(BANK)]), 0)

    def test_optional_mark_on_screen_is_an_open_check(self):
        # Slidev shows a bracket in the slide text as it is, so 'optional' only counts in the notes or a comment
        with tempfile.TemporaryDirectory() as d:
            talk = Path(d) / "en_talk"
            shutil.copytree(EN, talk)
            deck = (talk / "deck.md").read_text(encoding="utf-8")
            deck = deck.replace("<div class=\"mt-md\">A. Speaker",
                                "Run 3 started in 2022 [CHECK, optional: the month]\n\n"
                                "<!-- [TODO, optional: a photo of the cavern] -->\n\n<div class=\"mt-md\">A. Speaker")
            (talk / "deck.md").write_text(deck, encoding="utf-8")
            l = lint(talk, release=True)
            self.assertEqual([(f.slide, f.line, f.severity) for f in codes(l, "CHECK")], [(1, 17, "error")])
            self.assertIn("on screen", codes(l, "CHECK")[0].message)
            self.assertEqual([(f.slide, f.line) for f in codes(l, "CHECK-OPTIONAL")], [(1, 19), (2, 55)])
            with redirect_stdout(io.StringIO()):
                self.assertEqual(talk_lint.main([str(talk), "--release", "--facts", str(BANK)]), 1)

    def test_advance_on_end_is_the_owners_call(self):
        # a clip ends and waits for the press unless the owner asked for that clip by name (2026-10-21,
        # after a clip clicked a deck on without WebGL); `:advance-on-end="false"` and a comment are not it
        self.assertEqual(codes(lint(EN), "ADVANCE"), [])
        with tempfile.TemporaryDirectory() as d:
            talk = Path(d) / "en_talk"
            shutil.copytree(EN, talk)
            deck = (talk / "deck.md").read_text(encoding="utf-8")
            deck = deck.replace('<VideoPlayer src="zoom.mp4" />',
                                '<VideoPlayer src="zoom.mp4" advance-on-end exit="push" />')
            deck = deck.replace('<VideoPlayer src="loop.mp4" loop muted />',
                                '<VideoPlayer src="loop.mp4" loop muted :advance-on-end="false" />\n'
                                '<!-- <VideoPlayer src="old.mp4" advance-on-end /> -->\n'
                                '<VideoPlayer\n  src="tour.mp4"\n  advanceOnEnd\n/>')
            (talk / "deck.md").write_text(deck, encoding="utf-8")
            l = lint(talk)
            found = codes(l, "ADVANCE")
            self.assertEqual([(f.slide, f.line, f.severity) for f in found], [(3, 57, "warning"), (4, 67, "warning")])
            self.assertEqual(found[0].message, "advance-on-end on 'zoom.mp4' (the owner asks for it by name, "
                             "2026-10-21; a clip ends and waits for the press otherwise)")
            self.assertIn("'tour.mp4'", found[1].message)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(talk_lint.main([str(talk), "--release", "--facts", str(BANK)]), 0)   # a warning, not a gate

    def test_usage_errors(self):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(talk_lint.main([]), 2)
            self.assertEqual(talk_lint.main([str(FIX / "no_such_talk")]), 2)


class SourcesInNotes(unittest.TestCase):
    def lint_text(self, deck: str):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "deck.md").write_text(deck, encoding="utf-8")
            return lint(Path(d))

    def test_notes_mode(self):
        # `sources: notes`: 'Sources:', 'Šaltiniai:' and a .src footer all do; slide 5 has none
        l = lint(NOTES)
        self.assertEqual(l.sources, "notes")
        found = codes(l, "NO-SRC")
        self.assertEqual([f.slide for f in found], [5])
        self.assertEqual(found[0].severity, "warning")
        self.assertIn("'Sources:' line in its notes", found[0].message)

    def test_default_mode_names_the_choice(self):
        # an older deck (words on screen): sources default to slides
        l = self.lint_text((NOTES / "deck.md").read_text(encoding="utf-8").replace("sources: notes\n", "onscreen: words\n"))
        self.assertEqual(l.sources, "slides")
        found = codes(l, "NO-SRC")
        self.assertEqual([f.slide for f in found], [2, 3, 5])
        self.assertIn("its notes have a 'Sources:' line, so if the deck keeps its sources there, "
                      "say `sources: notes` in the headmatter", found[0].message)
        self.assertIn("'Šaltiniai:' line", found[1].message)
        self.assertNotIn("sources: notes", found[2].message)       # slide 5's notes have no source line

    def test_unknown_value(self):
        l = self.lint_text((NOTES / "deck.md").read_text(encoding="utf-8").replace("sources: notes", "sources: footer"))
        found = codes(l, "NO-SRC")
        self.assertEqual([(f.line, f.slide) for f in found][0], (1, None))
        self.assertIn("neither slides nor notes", found[0].message)
        self.assertEqual([f.slide for f in found[1:]], [2, 3, 5])

    def test_notes_source_pattern(self):
        hit = lambda s: bool(talk_lint.NOTES_SRC.search(s))
        self.assertTrue(all(map(hit, ("Sources: a · b", "x\nSource: CERN", "Šaltiniai: home.cern",
                                      "  - Šaltinis: lrt.lt", "References (checked 2026-10-08): arXiv"))))
        self.assertFalse(any(map(hit, ("The source for 600 PB is open.", "Sources say so", "Resources: none"))))


class NumbersOnly(unittest.TestCase):
    """No titles, statements, captions or credits on screen: numbers stay (CLAUDE.md, 2026-10-10)."""

    def lint_at(self, name: str, deck: str):
        with tempfile.TemporaryDirectory() as d:
            talk = Path(d) / name
            talk.mkdir()
            (talk / "deck.md").write_text(deck, encoding="utf-8")
            return lint(talk)

    DECK = """---
theme: ../../theme
duration: 4min
{extra}---

# The detector

---

<div class="big">13,6 TeV</div>
<div>12 639 · 95 % · 3 mln.</div>

<!--
Speaker (~1 min). Notes are free to say anything at all.
Sources: CERN.
-->

---

<div class="big">2026</div>
<div class="credit">Photo: CERN</div>
"""

    def test_words_are_flagged_numbers_and_notes_are_not(self):
        l = self.lint_at("2026_11_01_New", self.DECK.format(extra=""))
        self.assertTrue(l.numbers_only)
        found = codes(l, "TEXT")
        self.assertEqual([f.slide for f in found], [3])             # the credit; the cover keeps its title
        self.assertIn("'Photo CERN'", found[0].message)
        plain = self.DECK.format(extra="layout: default\n")              # a first slide that is no cover
        self.assertIn(1, [f.slide for f in codes(self.lint_at("2026_11_01_New", plain), "TEXT")])
        self.assertEqual(l.sources, "notes")
        self.assertEqual(codes(l, "NO-SRC"), [])

    def test_units_beside_a_counter_and_credits_on_the_last_slide(self):
        deck = self.DECK.format(extra="").replace('<div class="credit">Photo: CERN</div>',
            '<div class="big"><Count :to="800" /><span class="unit">TB</span> <Count :to="4" /> PB</div>\n'
            '<div class="credits">Photo: J. Doe, CC BY 4.0</div>')
        l = self.lint_at("2026_11_01_New", deck)
        self.assertEqual([f.slide for f in codes(l, "TEXT")], [])        # the last slide: units and its credits pass
        moved = deck.replace("<div>12 639 · 95 % · 3 mln.</div>", '<div class="credits">Photo: J. Doe</div>')
        found = codes(self.lint_at("2026_11_01_New", moved), "TEXT")
        self.assertEqual([f.slide for f in found], [2])                 # credits on any other slide are text
        self.assertIn("'Photo J Doe'", found[0].message)

    def test_named_numbers_captions_and_bare_numbers(self):
        deck = """---
theme: ../../theme
---

<div class="big">140 taškų</div>
<div class="caption">Pirmasis tranzistorius</div>

---

<div class="big">20</div>

---

<div class="caption">Tai buvo pirmasis tranzistorius, pakeitęs pasaulį.</div>

---

<div class="big"><Count :to="12" /> <span class="name">užklausų</span></div>
"""
        l = self.lint_at("2026_11_01_New", deck)
        self.assertEqual([f.slide for f in codes(l, "TEXT")], [3])            # a sentence is no caption
        self.assertEqual([f.slide for f in codes(l, "NUMBER-BARE")], [2])     # 20 of what?

    def test_older_decks_and_opt_outs(self):
        self.assertEqual(codes(self.lint_at("2026_09_10_Old", self.DECK.format(extra="")), "TEXT"), [])
        self.assertEqual(codes(self.lint_at("2026_11_01_New", self.DECK.format(extra="onscreen: words\n")), "TEXT"), [])
        self.assertEqual(len(codes(self.lint_at("2026_09_10_Old", self.DECK.format(extra="onscreen: numbers\n")), "TEXT")), 2)

    def test_a_slide_of_its_own(self):
        """An owner-granted title or „Ačiū“ keeps its words: `onscreen: words` in the slide's frontmatter."""
        deck = """---
theme: ../../theme
---

<div class="big">13,6 TeV</div>

---
onscreen: words
---

# The detector

<div>20</div>

---

# Ačiū
"""
        l = self.lint_at("2026_11_01_New", deck)
        self.assertEqual([f.slide for f in codes(l, "TEXT")], [3])            # only the granted slide keeps words
        self.assertEqual([f.slide for f in codes(l, "NUMBER-BARE")], [2])     # its numbers still need a name
        opted_in = deck.replace("onscreen: words", "onscreen: numbers")
        self.assertEqual([f.slide for f in codes(self.lint_at("2026_09_10_Old", opted_in), "TEXT")], [2])


class Map(unittest.TestCase):
    def test_rows(self):
        m = talk_map.build(EN)
        self.assertEqual([r["slide"] for r in m["slides"]], [1, 2, 3, 4, 5])
        self.assertEqual(m["slides"][0]["title"], "Inside the detector")
        self.assertEqual(m["slides"][1]["title"], "What LHCb measures")
        self.assertEqual(m["slides"][2]["video"], "zoom.mp4")
        self.assertEqual(m["slides"][2]["minutes"], 0.5)
        self.assertEqual(m["hidden_slide_lines"], [23])
        lt = talk_map.build(LT)
        self.assertEqual(lt["slides"][2]["at"], "hero")
        self.assertEqual(lt["slides"][3]["minutes"], 1.0)

    def test_map_lists_the_forward_transition_from_the_slide_left(self):
        # LPPM put `transition: fade` on slides 7 and 8 to get 7 -> 8 and 8 -> 9 (T12)
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            talk = Path(tmp) / "2099_01_01_T"
            talk.mkdir()
            (talk / "deck.md").write_text(
                "---\ntitle: T\ntransition: none\n---\n\n# One\n\n---\ntransition: fade\n---\n\n# Two\n\n"
                "---\ntransition: slide-left\n---\n\n# Three\n\n---\nhide: true\n---\n\n# Hidden\n\n"
                "---\ntransition: fade-out | zoom\n---\n\n# Four\n\n# Five is the same slide\n\n---\n\n# Five\n")
            m = talk_map.build(talk)
            self.assertEqual([(t["from"], t["to"], t["forward"], t["backward"], t["set_by"]) for t in m["transitions"]], [
                (1, 2, "none", "none", "deck"),                 # slide 1's is the headmatter's
                (2, 3, "fade", "fade", "slide 2"),              # the slide left sets it, both ways
                (3, 4, "slide-left", "slide-right", "slide 3"),  # a named reverse; the hidden slide is not a boundary
                (4, 5, "fade-out", "zoom", "slide 4"),          # forward | backward
            ])
            self.assertIn("3 | 4", talk_map.human(m))


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------- stable slide ids

IDS_DECK = ("---\ntitle: T\n---\n\n# LHCb in Lithuania\n\n<!-- notes one -->\n\n---\n\n# The group\n\nwords\n\n"
            "---\nid: globe\n---\n\n# The globe\n\n---\nlayout: default\n---\n\n<Hero />\n\n<!-- The finale, with music -->\n")


class SlideIds(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.talk = self.tmp / "2099_01_01_T"
        self.talk.mkdir()
        (self.talk / "deck.md").write_text(IDS_DECK)

    def test_first_sight_frontmatter_and_slugs(self):
        ids = td.slide_ids(self.talk)
        self.assertRegex(ids[1], r"^lhcb-in-lithuania-[0-9a-f]{4}$")
        self.assertRegex(ids[2], r"^the-group-[0-9a-f]{4}$")
        self.assertEqual(ids[3], "globe")                                   # the frontmatter's id wins
        self.assertRegex(ids[4], r"^the-finale-with-music-[0-9a-f]{4}$")  # no heading: the first notes line
        self.assertFalse((self.talk / td.IDS_FILE).exists())               # reading writes nothing

    def test_ids_survive_renumbering_and_edits(self):
        first = td.slide_ids(self.talk, write=True)
        recorded = json.loads((self.talk / td.IDS_FILE).read_text())
        self.assertEqual([e["id"] for e in recorded["slides"]], [first[n] for n in (1, 2, 3, 4)])
        deck = IDS_DECK.replace("# The group\n\nwords", "# The group\n\nother words")         # edited, heading kept
        deck = deck.replace("---\n\n# The group", "---\n\n# A new slide\n\n---\n\n# The group")  # one inserted before it
        deck = deck.replace("# LHCb in Lithuania", "# LHCb, Vilnius")                          # a retitled cover
        (self.talk / "deck.md").write_text(deck)
        now = td.slide_ids(self.talk, write=True)
        self.assertEqual(now[1], first[1])                  # its heading and content changed: found at its place
        self.assertRegex(now[2], r"^a-new-slide-[0-9a-f]{4}$")
        self.assertEqual((now[3], now[4], now[5]), (first[2], first[3], first[4]))   # renumbered, same ids
        before = (self.talk / td.IDS_FILE).read_text()
        td.slide_ids(self.talk, write=True)
        self.assertEqual((self.talk / td.IDS_FILE).read_text(), before)      # nothing new: the file as it was

    def test_map_writes_and_lists_the_ids(self):
        out = io.StringIO()
        with __import__("contextlib").redirect_stdout(out), __import__("contextlib").redirect_stderr(io.StringIO()):
            talk_map.main([str(self.talk), "--no-write", "--json"])
        self.assertFalse((self.talk / td.IDS_FILE).exists())
        rows = json.loads(out.getvalue())["slides"]
        self.assertEqual(rows[2]["id"], "globe")
        out = io.StringIO()
        with __import__("contextlib").redirect_stdout(out):
            self.assertEqual(talk_map.main([str(self.talk), "--ids"]), 0)
        self.assertTrue((self.talk / td.IDS_FILE).exists())
        lines = out.getvalue().splitlines()
        self.assertEqual(len(lines), 4)
        self.assertIn("globe", lines[2])
        self.assertIn("frontmatter", lines[2])

    def test_lint_names_the_id_and_warns_on_a_status_number(self):
        (self.talk / "CLAUDE.md").write_text("# T\n\n## Status\n\n- slide 2 is done; slides 3 and 4 wait\n"
                                             "- slide 3 (`globe`) recorded\n\n## Decisions\n\n- slide 2 stays\n")
        lt = talk_lint.Lint(self.talk, False, BANK).run()
        self.assertEqual(codes(lt, "SLIDE-NUM-REF"), [])               # no slides.ids.json yet: numbers are all there is
        ids = td.slide_ids(self.talk, write=True)
        lt = talk_lint.Lint(self.talk, False, BANK).run()
        found = codes(lt, "SLIDE-NUM-REF")
        self.assertEqual([(f.file, f.line, f.severity) for f in found], [("CLAUDE.md", 5, "warning")])
        self.assertIn(f"`{ids[2]}`", found[0].message)
        self.assertIn("slide 4", found[0].message)
        words = [f for f in lt.findings if f.slide == 2]
        self.assertTrue(all(f.slide_id == ids[2] for f in words))
        self.assertTrue(any(f"slide 2 [{ids[2]}]" in line for line in lt.human().splitlines()) or not words)
