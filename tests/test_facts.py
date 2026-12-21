"""facts.py: schema, public sources, search, the add/show/check verbs, and the committed bank.

python3 -m unittest discover -s tests
"""
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import facts as fx      # noqa: E402

FIX = HERE / "fixtures" / "facts.jsonl"
LANE_FACTS = HERE.parent / ".claude" / "skills" / "talk-research" / "lane_facts.py"   # the talk-research skill's


def good(**kw):
    e = {"id": "lhc-circumference", "claim_en": "The LHC ring is 26 659 m round.", "claim_lt": None,
         "value": 26659, "unit": "m", "as_of": "2026", "source_url": "https://home.cern/science/accelerators/large-hadron-collider/",
         "quote": None, "verdict": "confirmed", "verified_on": "2026-10-07", "verified_by": "test", "used_in": []}
    e.update(kw)
    return e


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        rc = fx.main(list(argv))
    return rc, out.getvalue(), err.getvalue()


class Schema(unittest.TestCase):
    def test_good_entry(self):
        self.assertEqual(fx.validate(good()), [])

    def test_bad_entries(self):
        self.assertTrue(any("slug" in e for e in fx.validate(good(id="Not A Slug"))))
        self.assertTrue(any("unknown keys" in e for e in fx.validate(good(note="x"))))
        e = good()
        del e["quote"]
        self.assertTrue(any("missing keys" in x for x in fx.validate(e)))
        self.assertTrue(any("verdict" in x for x in fx.validate(good(verdict="maybe"))))
        self.assertTrue(any("as_of" in x for x in fx.validate(good(as_of="Oct 2026"))))
        self.assertTrue(any("verified_on is required" in x for x in fx.validate(good(verified_on=None))))
        self.assertEqual(fx.validate(good(verdict="unverified", verified_on=None, verified_by=None)), [])

    def test_public_sources(self):
        for url in ("https://drive.google.com/file/d/x", "https://docs.google.com/document/d/x",
                    "https://mail.google.com/mail/u/0", "https://calendar.google.com/x",
                    "http://localhost:3030/", "http://192.168.1.4/a", "file:///home/x.pdf",
                    "https://user:pw@example.org/", "https://a.example.org/x https://b.example.org/y",
                    "https://x.sharepoint.com/sites/a", "", None):
            self.assertIsNotNone(fx.public_url_problem(url), url)
        for url in ("https://home.cern/about", "http://web.archive.org/web/2022/https://x.org/",
                    "https://arxiv.org/abs/2106.07701", "https://www.vu.lt/en/all-news/x"):
            self.assertIsNone(fx.public_url_problem(url), url)


class Search(unittest.TestCase):
    def setUp(self):
        self.entries = [
            good(id="gave-touch-stumpe-1972", claim_en="In 1972 Bent Stumpe proposed a capacitive touch screen."),
            good(id="lhcb-vilnius", claim_en="Dr Šarpis leads LHCb Vilnius.", claim_lt="LHCb Vilnius grupė"),
            good(id="cern-founding", claim_en="CERN was founded in 1954."),
        ]

    def test_rank_and_fold(self):
        hits = fx.search(self.entries, ["touchscreen"])
        self.assertEqual([e["id"] for _, e in hits], ["gave-touch-stumpe-1972"])
        self.assertEqual([e["id"] for _, e in fx.search(self.entries, ["sarpis"])], ["lhcb-vilnius"])
        self.assertEqual([e["id"] for _, e in fx.search(self.entries, ["grupe"])], ["lhcb-vilnius"])
        both = fx.search(self.entries, ["1954", "cern"])
        self.assertEqual(both[0][1]["id"], "cern-founding")

    def test_slugify_and_dupes(self):
        self.assertEqual(fx.slugify("The LHC is 27 km round", set()), "lhc-27-km-round")
        self.assertEqual(fx.slugify("The LHC is 27 km round", {"lhc-27-km-round"}), "lhc-27-km-round-2")
        a = good(id="a", claim_en="CERN signed 89 knowledge transfer contracts in the year 2025 alone")
        b = good(id="b", claim_en="CERN signed 89 knowledge transfer contracts in the year 2025")
        self.assertEqual([(x, y) for x, y, _ in fx.near_duplicates([a, b])], [("a", "b")])

    def test_cited_ids(self):
        self.assertEqual(fx.cited_ids("x <!-- facts: a-1, b-2 c --> y <!--fact: d-->"), ["a-1", "b-2", "c", "d"])

    def test_page_key(self):
        k = fx.page_key
        self.assertEqual(k("https://www.cerncourier.com/a/touch/"), k("http://cerncourier.com/a/touch#top"))
        self.assertNotEqual(k("https://cerncourier.com/?p=1"), k("https://cerncourier.com/?p=2"))
        self.assertEqual(k("https://home.cern"), "home.cern/")

    def test_same_page_usable_only(self):
        a = good(id="a", source_url="https://cerncourier.com/a/touch/")
        b = good(id="b", source_url="https://cerncourier.com/a/touch", verified_by="another run")
        c = good(id="c", source_url="https://cerncourier.com/a/touch", verdict="refuted")
        d = good(id="d", source_url="https://home.cern/")
        self.assertEqual({k: [e["id"] for e in v] for k, v in fx.same_page([a, b, c, d]).items()},
                         {"cerncourier.com/a/touch": ["a", "b"]})


class Cli(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        (self.dir / "research").mkdir()
        (self.dir / "talks" / "t1").mkdir(parents=True)
        self.bank = self.dir / "research" / "facts.jsonl"
        shutil.copy(FIX, self.bank)

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_search_show(self):
        rc, out, _ = run("search", "byte", "--facts", str(self.bank), "--json")
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(out)["results"][0]["id"], "en-known-fact")
        rc, out, _ = run("byte", "--facts", str(self.bank))            # a bare word searches
        self.assertEqual(rc, 0)
        self.assertIn("en-known-fact", out)
        self.assertEqual(run("search", "zzzz", "--facts", str(self.bank))[0], 1)
        rc, out, _ = run("show", "en-known", "--facts", str(self.bank), "--json")   # unique prefix
        self.assertEqual((rc, json.loads(out)["fact"]["id"]), (0, "en-known-fact"))
        self.assertEqual(run("show", "nope", "--facts", str(self.bank))[0], 1)

    def test_add_flags_and_refusals(self):
        rc, out, _ = run("add", "--facts", str(self.bank), "--claim-en", "CERN was founded in 1954.",
                         "--source-url", "https://home.cern/about/who-we-are/our-history", "--value", "1954",
                         "--as-of", "1954-09-29", "--verified-by", "test", "--used-in", "t1", "--json")
        self.assertEqual(rc, 0, out)
        added = json.loads(out)["added"]
        self.assertEqual(added, ["cern-founded-1954"])
        lines = self.bank.read_text(encoding="utf-8").splitlines()
        ids = [json.loads(x)["id"] for x in lines]
        self.assertEqual(ids, sorted(ids))
        e = {x["id"]: x for x in map(json.loads, lines)}["cern-founded-1954"]
        self.assertEqual((e["value"], e["verdict"]), (1954, "confirmed"))
        self.assertTrue(e["verified_on"])
        # private source, duplicate id
        self.assertEqual(run("add", "--facts", str(self.bank), "--claim-en", "x", "--source-url",
                             "https://drive.google.com/file/d/abc", "--verified-by", "t")[0], 1)
        self.assertEqual(run("add", "--facts", str(self.bank), "--id", "en-known-fact", "--claim-en", "x",
                             "--source-url", "https://home.cern/", "--verified-by", "t")[0], 1)
        self.assertEqual(run("add", "--facts", str(self.bank), "--claim-en", "x")[0], 2)

    def test_add_from_json_loose(self):
        src = self.dir / "run.json"
        src.write_text(json.dumps([
            {"id": "lt-test", "claim": "Old wording", "corrected_claim": "New wording, corrected.",
             "verdict": "corrected", "source_url": "https://drive.google.com/x",
             "evidence_url": "https://home.cern/x ; https://other.org", "date": "2018-01-08", "confidence": "high"},
        ]), encoding="utf-8")
        self.assertEqual(run("add", "--facts", str(self.bank), "--from-json", str(src))[0], 1)   # strict: unknown keys
        rc, out, _ = run("add", "--facts", str(self.bank), "--from-json", str(src), "--loose",
                         "--verified-by", "a run", "--json")
        self.assertEqual(rc, 0, out)
        e = {x["id"]: x for x in map(json.loads, self.bank.read_text(encoding="utf-8").splitlines())}["lt-test"]
        self.assertEqual((e["claim_en"], e["source_url"], e["as_of"]), ("New wording, corrected.", "https://home.cern/x", "2018-01-08"))
        self.assertIn("confidence", json.loads(out)["notes"][0])

    def lane(self, name="lhc"):
        """A lane file as talk-research-gaps writes it: empty strings, value a string, a stray key."""
        d = self.dir / "talks" / "t1" / "research"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{name}.json").write_text(json.dumps({
            "lane": name, "slides": "3-5", "topic": "the LHC", "status": "verified",
            "facts": [
                good(id="lhc-circumference", claim_lt="", value="26659", as_of="", used_in=["t1"],
                     verified_by="talk-research-gaps verify:lhc 2026-11-01") | {"confidence": "high"},
                good(id="lhc-run3-energy", claim_en="Run 3 collides protons at 13.6 TeV.", value="13.6", unit="TeV",
                     verdict="unverified", verified_on="", verified_by="", used_in=["t1"]),
            ],
            "notes": [{"id": "lhc-circumference", "note": "often rounded to 27 km"}], "open_questions": [],
        }), encoding="utf-8")
        (d / "images.json").write_text('{"images": [], "missing": []}', encoding="utf-8")
        return d / f"{name}.json"

    def test_lane_file_hint_is_the_command(self):
        lane = self.lane()
        # --from-json refuses a lane file and names the verb that takes it
        rc, out, _ = run("add", "--facts", str(self.bank), "--from-json", str(lane), "--loose", "--json")
        self.assertEqual(rc, 1)
        self.assertIn(f"facts.py add --from-lane {lane}", json.loads(out)["errors"][0]["errors"][0])
        # check says what to run, from the repo root; run exactly that
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        warns = json.loads(out)["warnings"]
        hint = next(w for w in warns if w.startswith("talks/t1/research/lhc.json"))
        self.assertIn("2 of its 2 facts are not in the bank", hint)
        self.assertTrue(any(w.startswith("talks/t1/research/images.json") and "--record" in w for w in warns))
        cmd = re.search(r"facts\.py (add --from-lane \S+ --dry-run)", hint).group(1).split()
        cmd[2] = str(self.dir / cmd[2])                                # the hint is relative to the repo root
        before = self.bank.read_text(encoding="utf-8")
        rc, out, _ = run(*cmd, "--facts", str(self.bank), "--json")
        self.assertEqual((rc, json.loads(out)["added"]), (0, ["lhc-circumference", "lhc-run3-energy"]))
        self.assertEqual(self.bank.read_text(encoding="utf-8"), before)
        rc, out, _ = run(*cmd[:-1], "--facts", str(self.bank), "--json")
        self.assertEqual(rc, 0, out)
        self.assertTrue(any("dropped keys confidence" in n for n in json.loads(out)["notes"]))
        e = {x["id"]: x for x in map(json.loads, self.bank.read_text(encoding="utf-8").splitlines())}
        self.assertEqual((e["lhc-circumference"]["value"], e["lhc-circumference"]["as_of"],
                          e["lhc-circumference"]["claim_lt"]), (26659, None, None))
        self.assertEqual((e["lhc-run3-energy"]["value"], e["lhc-run3-energy"]["verified_on"]), (13.6, None))
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        hint = next(w for w in json.loads(out)["warnings"] if w.startswith("talks/t1/research/lhc.json"))
        self.assertIn("its facts are all filed", hint)        # "" and "26659" as the bank stores them
        self.assertIn("then delete it", hint)

    def test_lane_recheck_is_not_filed_yet(self):
        # the lane re-checked a fact the deck cites under the same id, and the bank still has the old one
        with self.bank.open("a", encoding="utf-8") as f:
            f.write(json.dumps(good(value=27, unit="km", verified_on="2020-01-01")) + "\n")
        d = self.dir / "talks" / "t1" / "research"
        d.mkdir(parents=True)
        (d / "lhc.json").write_text(json.dumps({
            "lane": "lhc", "slides": "3", "topic": "the LHC", "status": "verified", "notes": [], "open_questions": [],
            "facts": [good(claim_en="The LHC ring is 26.7 km round.", value="26.7", unit="km", verdict="corrected",
                           verified_on="2026-10-08", claim_lt="")]}), encoding="utf-8")
        self.assertEqual(run("add", "--facts", str(self.bank), "--from-lane", str(d / "lhc.json"))[0], 1)   # id exists
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        hint = next(w for w in json.loads(out)["warnings"] if w.startswith("talks/t1/research/lhc.json"))
        self.assertNotIn("all filed", hint)
        self.assertNotIn("all in the bank", hint)
        self.assertIn("1 of its 1 facts differs from the bank's fact with the same id", hint)
        self.assertIn("facts.py show lhc-circumference", hint)
        cmd = re.search(r"facts\.py (add --from-lane \S+ --only lhc-circumference --replace)", hint).group(1).split()
        cmd[2] = str(self.dir / cmd[2])
        self.assertEqual(run(*cmd, "--facts", str(self.bank))[0], 0)
        e = {x["id"]: x for x in map(json.loads, self.bank.read_text(encoding="utf-8").splitlines())}["lhc-circumference"]
        self.assertEqual((e["value"], e["verdict"], e["verified_on"]), (26.7, "corrected", "2026-10-08"))
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        hint = next(w for w in json.loads(out)["warnings"] if w.startswith("talks/t1/research/lhc.json"))
        self.assertIn("its facts are all filed", hint)
        # a new fact and two re-checks: both steps, and the generic id for several
        bank = {i: good(id=i) for i in ("a-one", "a-two")}
        (d / "lhc.json").write_text(json.dumps({"lane": "lhc", "facts": [
            good(id="a-one", verdict="corrected"), good(id="a-two", value=1), good(id="a-new")]}), encoding="utf-8")
        hint = fx.scratch_hint(d / "lhc.json", "x.json", bank)
        self.assertIn("1 of its 3 facts is not in the bank", hint)
        self.assertIn("2 of its 3 facts differ from the bank's facts with the same ids (a-one, a-two)", hint)
        self.assertIn("--only <id> --replace", hint)
        self.assertIn("once they are filed", hint)

    def test_lane_only_and_replace(self):
        lane = self.lane()
        self.assertEqual(run("add", "--facts", str(self.bank), "--from-lane", str(lane))[0], 0)
        self.assertEqual(run("add", "--facts", str(self.bank), "--from-lane", str(lane))[0], 1)    # ids exist
        rc, out, _ = run("add", "--facts", str(self.bank), "--from-lane", str(lane), "--only", "lhc-circumference",
                         "--replace", "--json")
        self.assertEqual((rc, json.loads(out)["added"]), (0, ["lhc-circumference"]))
        rc, out, _ = run("add", "--facts", str(self.bank), "--from-lane", str(lane), "--only", "nope", "--json")
        self.assertEqual((rc, json.loads(out)["errors"][0]["id"]), (1, "nope"))
        self.assertEqual(run("add", "--facts", str(self.bank), "--only", "lhc-circumference")[0], 2)
        facts_list = self.dir / "facts.json"
        facts_list.write_text(json.dumps([good(id="a-list-not-a-lane")]), encoding="utf-8")
        rc, out, _ = run("add", "--facts", str(self.bank), "--from-lane", str(facts_list), "--json")
        self.assertEqual(rc, 1)
        self.assertIn("not a lane file", json.loads(out)["errors"][0]["errors"][0])
        shutil.move(facts_list, lane.parent / "run.json")             # a research run's own list: --from-json --loose
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        self.assertTrue(any("facts.py add --from-json talks/t1/research/run.json --loose" in w
                            for w in json.loads(out)["warnings"]))

    @unittest.skipUnless(LANE_FACTS.is_file(), "the talk-research skill's lane_facts.py is not on this checkout")
    def test_lane_route_matches_the_skill(self):
        # `lane_facts.py <lanes> | facts.py add --from-json -` and `--from-lane <lanes>` file the same lines
        lanes = [self.lane("lhc"), self.lane("lhcb")]
        lanes[1].write_text(lanes[1].read_text(encoding="utf-8").replace("lhc-", "lhcb-"), encoding="utf-8")
        files = [str(p) for p in sorted(lanes[0].parent.glob("*.json"))]            # images.json too
        piped = subprocess.run([sys.executable, "-I", str(LANE_FACTS), *files], capture_output=True, text=True)
        self.assertEqual(piped.returncode, 0, piped.stderr)
        other = self.dir / "research" / "other.jsonl"
        shutil.copy(self.bank, other)
        with mock.patch("sys.stdin", io.StringIO(piped.stdout)):
            self.assertEqual(run("add", "--facts", str(other), "--from-json", "-")[0], 0)
        self.assertEqual(run("add", "--facts", str(self.bank), "--from-lane", *files)[0], 0)
        self.assertEqual(self.bank.read_text(encoding="utf-8"), other.read_text(encoding="utf-8"))
        piped = subprocess.run([sys.executable, "-I", str(LANE_FACTS), *files, "--id", "lhcb-run3-energy"],
                               capture_output=True, text=True)
        with mock.patch("sys.stdin", io.StringIO(piped.stdout)):
            self.assertEqual(run("add", "--facts", str(other), "--from-json", "-", "--replace", "--json")[0], 0)
        rc, out, _ = run("add", "--facts", str(self.bank), "--from-lane", *files, "--only", "lhcb-run3-energy",
                         "--replace", "--json")
        self.assertEqual((rc, json.loads(out)["added"]), (0, ["lhcb-run3-energy"]))
        self.assertEqual(self.bank.read_text(encoding="utf-8"), other.read_text(encoding="utf-8"))

    def test_check(self):
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        rep = json.loads(out)
        self.assertEqual((rc, rep["ok"], rep["facts"]), (0, True, 3))
        (self.dir / "talks" / "t1" / "deck.md").write_text("<!-- facts: lt-unverified-fact, ghost -->\n", encoding="utf-8")
        with self.bank.open("a", encoding="utf-8") as f:
            f.write(self.bank.read_text(encoding="utf-8").splitlines()[0] + "\n")
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        errs = json.loads(out)["errors"]
        self.assertEqual(rc, 1)
        self.assertTrue(any("duplicate id" in e for e in errs))
        self.assertTrue(any("unknown fact 'ghost'" in e for e in errs))
        self.assertTrue(any("verdict unverified" in e for e in errs))


    def test_same_page_show_and_check(self):
        rc, out, _ = run("show", "lt-known-fact", "--facts", str(self.bank), "--json")
        self.assertEqual(json.loads(out)["same_page"], [])          # the other home.cern fact is unverified
        new = self.dir / "new.jsonl"
        new.write_text(json.dumps(good(id="cern-page-fact", source_url="https://www.home.cern", verified_by="run b")),
                       encoding="utf-8")
        self.assertEqual(run("add", "--facts", str(self.bank), "--from-json", str(new))[0], 0)
        self.assertIn("same page: cern-page-fact", run("show", "lt-known-fact", "--facts", str(self.bank))[1])
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        runs = [w for w in json.loads(out)["warnings"] if "checked by 2 runs" in w]
        self.assertEqual(rc, 0)
        self.assertEqual(len(runs), 1)
        self.assertTrue(runs[0].endswith("cern-page-fact, lt-known-fact"), runs[0])
        # one re-check of both clears it
        new.write_text(json.dumps(good(id="cern-page-fact", source_url="https://home.cern/", verified_by="test")),
                       encoding="utf-8")
        self.assertEqual(run("add", "--facts", str(self.bank), "--from-json", str(new), "--replace")[0], 0)
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        self.assertFalse([w for w in json.loads(out)["warnings"] if " runs; " in w])


class NoUrl(unittest.TestCase):
    """A fact without a source URL warns in the bank-wide check and errs only in a talk that cites it."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / "research").mkdir()
        self.bank = self.tmp / "research" / "facts.jsonl"
        fx.write_bank([good(), good(id="private-report", source_url=None)], self.bank)

    def test_the_bank_loads_and_check_warns(self):
        entries, problems = fx.load_bank(self.bank)
        self.assertEqual(problems, [])
        self.assertEqual(len(entries), 2)
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        res = json.loads(out)
        self.assertEqual(rc, 0)
        self.assertEqual(res["errors"], [])
        self.assertIn("private-report: source_url is missing; a talk that cites it fails its lint", res["warnings"])

    def test_check_names_the_talk_that_cites_it(self):
        talk = self.tmp / "talks" / "2099_01_01_T"
        talk.mkdir(parents=True)
        (talk / "deck.md").write_text("---\ntitle: T\n---\n\n# One\n\n<!-- facts: private-report -->\n")
        rc, out, _ = run("check", "--facts", str(self.bank), "--json")
        self.assertEqual(rc, 0)
        self.assertIn("private-report: source_url is missing; the lint of 2099_01_01_T fails on it", json.loads(out)["warnings"])

    def test_add_still_wants_a_url(self):
        self.assertIn("source_url is missing", fx.validate(good(source_url=None)))


class CommittedBank(unittest.TestCase):
    def test_bank_is_valid(self):
        entries, problems = fx.load_bank(fx.BANK)
        self.assertEqual(problems, [])                 # a fact without a URL warns in `check`, see NoUrl
        self.assertGreaterEqual(len(entries), 228)
        ids = [e["id"] for e in entries]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(ids, sorted(ids))

    def test_touchscreen_entry(self):
        # `facts.py touchscreen` (ten results by default) returns Stumpe's 1972 note with its source
        rc, out, _ = run("touchscreen", "--json")
        stumpe = [e for e in json.loads(out)["results"] if "Stumpe" in e["claim_en"] and "1972" in e["claim_en"]]
        self.assertEqual(rc, 0)
        self.assertTrue(stumpe)
        self.assertTrue(stumpe[0]["source_url"].startswith("https://"))
        entries, _ = fx.load_bank(fx.BANK)
        self.assertEqual(fx.search(entries, ["stumpe", "1972"])[0][1]["id"], "gave-touch-stumpe-1972")

    def test_touchscreen_page_read_together(self):
        # two runs once read the CERN Courier touch-screen article and one of them
        # wrote that it does not say the screen was sold by 1977; it does
        entries, _ = fx.load_bank(fx.BANK)
        group = fx.same_page(entries)["cerncourier.com/a/the-first-capacitative-touch-screens-at-cern"]
        self.assertIn("touchscreen-hannover-1977", [e["id"] for e in group])
        self.assertEqual(len({e["verified_by"] for e in group}), 1)
        self.assertFalse([e["id"] for e in group if "not supported" in e["claim_en"]])

    def test_no_private_data(self):
        text = fx.BANK.read_text(encoding="utf-8")
        for needle in ("@gmail", "drive.google", "docs.google", "mail.google", "calendar.google"):
            self.assertNotIn(needle, text)


if __name__ == "__main__":
    unittest.main()
