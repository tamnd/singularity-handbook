"""Tests of shb on the small volume in tests/fixture. They do not need Tectonic. One test needs pandoc and is
skipped without it.

    python -m unittest discover -s tests
    python -m pytest tests
"""

from __future__ import annotations

import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from shb import formal, number  # noqa: E402
from shb.__main__ import main  # noqa: E402
from shb.book import Book, out_name  # noqa: E402
from shb.check import check  # noqa: E402
from shb.content import load, read  # noqa: E402
from shb.map import Map  # noqa: E402

FIXTURE = os.path.join(HERE, "fixture")
CONTENT = os.path.join(FIXTURE, "content")
MAP = os.path.join(FIXTURE, "map")


class Tmp(unittest.TestCase):
    """A copy of the fixture that a test can change."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        shutil.copytree(FIXTURE, os.path.join(self.tmp, "fixture"))
        self.content = os.path.join(self.tmp, "fixture", "content")
        self.map = os.path.join(self.tmp, "fixture", "map")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, rel: str, text: str):
        p = os.path.join(self.content, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)


class TestParse(unittest.TestCase):
    def test_volume(self):
        (v,) = load(CONTENT)
        self.assertEqual((v.number, v.dirname, v.title, v.subtitle), (0, "00-test", "Test", "A small volume for the tests"))
        self.assertEqual([c.num for c in v.chapters], [1, 2])
        first, second = v.chapters
        self.assertEqual(first.title, "The first chapter")
        self.assertEqual(second.title, "Second")
        self.assertEqual(len(first.sections), 2)
        self.assertEqual(first.sections[0].fm["nodes"], ["SG0000000A"])
        self.assertEqual((first.status, first.draft), ("reviewed", False))
        self.assertEqual((second.status, second.draft), ("drafted", True))

    def test_out_name(self):
        (v,) = load(CONTENT)
        self.assertEqual(out_name(v, "0.1.0"), "singularity-handbook-00-test-0.1.0")


class TestStatus(unittest.TestCase):
    def test_with_records(self):
        m = Map.load(MAP)
        self.assertEqual(m.status("SG0000000A"), "proved")
        self.assertEqual(m.status("SG0000000B"), "open")
        self.assertEqual(m.status("SG0000000C"), "planned")

    def test_decls_and_hypotheses(self):
        # The form that tamnd/singularity-lean writes has the key "decls". A node with hypotheses is proved-mod.
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, "map")
            shutil.copytree(MAP, root)
            with open(os.path.join(root, "records", "lean.json"), "w") as f:
                f.write('{"commit": "x", "decls": {"Singularity.isResolution_id": {"axioms": []}}}')
            with open(os.path.join(root, "blueprint", "nodes", "SG0000000A.yaml"), "a") as f:
                f.write("hypotheses:\n- SG0000000B\n")
            m = Map.load(root)
            self.assertEqual(set(m.records), {"Singularity.isResolution_id"})
            self.assertEqual(m.status("SG0000000A"), "proved-mod")

    def test_theorem_records(self):
        # A statement that is a theorem is its own proof, if it uses only the standard axioms; sorryAx is not one.
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, "map")
            shutil.copytree(MAP, root)
            with open(os.path.join(root, "blueprint", "nodes", "SG0000000C.yaml"), "a") as f:
                f.write("lean:\n  statement: Singularity.domain\n")
            for axioms, want in ((["propext", "Quot.sound"], "proved"), (["propext", "sorryAx"], "stated")):
                with open(os.path.join(root, "records", "lean.json"), "w") as f:
                    f.write('{"decls": {"Singularity.domain": {"kind": "theorem", "axioms": %s},'
                            ' "Singularity.isResolution_id": {"axioms": %s}}}' % (json.dumps(axioms), json.dumps(axioms)))
                m = Map.load(root)
                self.assertEqual(m.status("SG0000000C"), want)
                self.assertEqual(m.status("SG0000000A"), want)

    def test_parts(self):
        # A result proved in parts is proved when every part is, planned while one has no record, and stated
        # while one has a sorry.
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, "map")
            shutil.copytree(MAP, root)
            with open(os.path.join(root, "blueprint", "nodes", "SG0000000C.yaml"), "a") as f:
                f.write("lean:\n  parts:\n  - part: (a)\n    proof: Singularity.partA\n"
                        "  - part: (b)\n    proof: Singularity.partB\n")
            for recs, want in (({"partA": [], "partB": ["propext"]}, "proved"), ({"partA": []}, "planned"),
                               ({"partA": [], "partB": ["sorryAx"]}, "stated")):
                with open(os.path.join(root, "records", "lean.json"), "w") as f:
                    json.dump({"decls": {"Singularity." + k: {"kind": "theorem", "axioms": a} for k, a in recs.items()}}, f)
                m = Map.load(root)
                self.assertEqual(m.nodes["SG0000000C"].parts, [("(a)", "Singularity.partA"), ("(b)", "Singularity.partB")])
                self.assertEqual(m.status("SG0000000C"), want)

    def test_mathlib(self):
        # A name marked mathlib is looked up in records/mathlib.json, and only there. A part with no proof makes
        # the node partial while the other parts are sound.
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, "map")
            shutil.copytree(MAP, root)
            node = os.path.join(root, "blueprint", "nodes", "SG0000000C.yaml")
            base = read(node)
            with open(os.path.join(root, "records", "lean.json"), "w") as f:
                json.dump({"decls": {"Singularity.partA": {"kind": "theorem", "axioms": []},
                                     "Set.IsWF.mul": {"kind": "theorem", "axioms": []}}}, f)
            with open(os.path.join(root, "records", "mathlib.json"), "w") as f:
                json.dump({"mathlib": "v4.35.0", "decls": {"Set.IsWF.add": {"kind": "theorem", "axioms": ["propext"]},
                                                           "Bad.sorry": {"kind": "theorem", "axioms": ["sorryAx"]}}}, f)
            parts = ("lean:\n  parts:\n  - part: (a)\n    proof: Set.IsWF.add\n    mathlib: true\n"
                     "  - part: (b)\n    proof: Singularity.partA\n")
            for extra, want in (("", "proved"), ("  - part: (c)\n", "partial"),
                                ("  - part: (c)\n    proof: Bad.sorry\n    mathlib: true\n", "stated"),
                                ("  - part: (c)\n    proof: Set.IsWF.mul\n    mathlib: true\n", "planned")):
                with open(node, "w") as f:
                    f.write(base + parts + extra)
                m = Map.load(root)
                self.assertEqual(m.nodes["SG0000000C"].mathlib, {"Set.IsWF.add"} | ({"Bad.sorry"} if "sorry" in extra else set())
                                 | ({"Set.IsWF.mul"} if "mul" in extra else set()))
                self.assertEqual(m.status("SG0000000C"), want, extra)
            with open(node, "w") as f:
                f.write(base + "lean:\n  parts:\n  - part: (a)\n")
            self.assertEqual(Map.load(root).status("SG0000000C"), "planned")
            with open(node, "w") as f:
                f.write(base + "lean:\n  statement: Set.IsWF.add\n  mathlib: true\n")
            self.assertEqual(Map.load(root).status("SG0000000C"), "proved")
            with open(node, "w") as f:
                f.write(base + "lean:\n  statement: Set.IsWF.add\n")
            self.assertEqual(Map.load(root).status("SG0000000C"), "planned")

    def test_without_records(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copytree(MAP, os.path.join(d, "map"), ignore=shutil.ignore_patterns("records"))
            m = Map.load(os.path.join(d, "map"))
            self.assertIsNone(m.records)
            self.assertEqual({m.status(t) for t in m.nodes}, {"planned"})


class TestMarkdown(unittest.TestCase):
    def setUp(self):
        self.book = Book(CONTENT, MAP)
        self.md, self.stats = self.book.markdown(self.book.volume(0))

    def test_numbers(self):
        self.assertIn('# The first chapter {#v0-c1 num="1"}', self.md)
        self.assertIn('## The start {#v0-c1-the-start num="1.1"}', self.md)
        self.assertIn('## More {#v0-c1-more num="1.2"}', self.md)
        self.assertIn("[Theorem 1.1.1 (identity).]", self.md)
        self.assertIn("[Definition 1.1.2.]", self.md)
        self.assertIn("[Conjecture 1.2.1 (dimension 4).]", self.md)
        self.assertIn("[Lemma 2.1.1.]", self.md)

    def test_node_lines(self):
        self.assertIn("[Node: [SG0000000A](https://singularity.tamnd.com/node/SG0000000A/) · Lean: "
                      "`Singularity.isResolution_id` (status: proved)]{.node latex-cmd=\"hblean\"}", self.md)
        # a status written in the source is replaced by the computed one
        self.assertIn("`Singularity.ResolutionDimFourCharP` (status: open)]", self.md)
        self.assertNotIn("(status: proved) (status", self.md)
        self.assertIn("[Node: [SG0000000C](https://singularity.tamnd.com/node/SG0000000C/) (status: planned)]", self.md)
        self.assertEqual(self.stats["nodes"], 3)

    def test_draft_mark(self):
        self.assertEqual(self.md.count('::: {.draft latex-env="hbdraft"}'), 1)
        self.assertLess(self.md.index("# Second"), self.md.index(".draft"))

    def test_references(self):
        self.assertIn("- **Hir64**. Heisuke Hironaka. Resolution of singularities", self.md)
        self.assertIn("<https://arxiv.org/abs/2503.17321>", self.md)


class TestNumber(Tmp):
    def test_write(self):
        with redirect_stdout(io.StringIO()):
            changed = number.run(load(self.content), write=True)
        self.assertEqual(len(changed), 3)
        t = read(os.path.join(self.content, "00-test", "01-first", "01-start.md"))
        self.assertIn("**Theorem 1.1.1 (identity).**", t)
        self.assertIn("**Definition 1.1.2.**", t)
        self.assertTrue(t.startswith("---\ntitle: The start\n"))
        t = read(os.path.join(self.content, "00-test", "01-first", "02-more.md"))
        self.assertIn("**Conjecture 1.2.1 (dimension 4).**", t)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(number.run(load(self.content), write=True), [])   # a second run changes nothing

    def test_dry_run(self):
        with redirect_stdout(io.StringIO()):
            changed = number.run(load(self.content), write=False)
        self.assertEqual(len(changed), 3)
        self.assertIn("**Theorem (identity).**", read(changed[0]))

    def test_problems_count(self):
        # a problem, a question, a construction and a convention take a number in the same sequence as a lemma
        text = ("## A\n\n**Lemma 1.1.1.** x\n\n**Problem 1.1.2 (a name).** y\n\n**Question 1.1.3.** z\n\n"
                "**Construction 1.1.4.** u\n\n**Convention 1.1.5.** v\n\n**Lemma 1.1.6.** w")
        self.assertEqual(number.stamp(text, 1, 0), (text, 1))

    def test_worked_example_counts(self):
        # a worked example takes a number in the same sequence, so the proposition after it is the third
        text = "## A\n\n**Lemma 1.1.1.** x\n\n**Worked example 1.1.2 (a case).** y\n\n**Proposition 1.1.3.** z"
        self.assertEqual(number.stamp(text, 1, 0), (text, 1))


class TestCheck(Tmp):
    def faults(self):
        return check(load(self.content), Map.load(self.map), self.tmp)

    def test_clean(self):
        faults, warns = self.faults()
        self.assertEqual(faults, [])
        self.assertEqual(warns, [])

    def test_faults(self):
        self.write("00-test/02-second/02-bad.md", "---\ntitle: Bad\nnodes: [SG0000000Y]\nsources: [Nope99]\n"
                   "status: done\ndrafted_by: writer\n---\n## Bad\n\n**Theorem.** A claim.\n\n"
                   "Node: SG0000000Z · Lean: `Singularity.nothing`\n\nNode:\n")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("02-bad.md:12: the node SG0000000Z is not in the map", text)
        self.assertIn("the node SG0000000Y of the front matter is not in the map", text)
        self.assertIn("the source Nope99 is not a paper of the map", text)
        self.assertIn("the status 'done' is not one of drafted, checked, reviewed", text)
        self.assertIn("02-bad.md:14: a Node line without a tag", text)

    def test_statement_not_in_records(self):
        self.write("00-test/02-second/02-planned.md", "---\ntitle: Planned\nnodes: [SG0000000B]\nstatus: drafted\n"
                   "drafted_by: writer\n---\n## Planned\n\n**Theorem.** A claim.\n\n"
                   "Node: SG0000000B · Lean: `Singularity.missing` (the statement only)\n")
        faults, _ = self.faults()
        self.assertIn("02-planned.md:11: the Lean name Singularity.missing is marked as a statement, but it is not "
                      "in records/lean.json", "\n".join(faults))

    def test_section_rules(self):
        self.write("00-test/02-second/02-bad.md", "---\ntitle: Bad\nstatus: reviewed\ndrafted_by: writer\n"
                   "reviewed_by: []\n---\nNo heading here, and a dash \u2014 here.\n")
        faults, _ = self.faults()
        text = "\n".join(faults)
        self.assertIn("a section must open with a ## heading", text)
        self.assertIn("the status is reviewed and reviewed_by is empty", text)
        self.assertIn("an en dash or an em dash", text)

    def test_warnings(self):
        self.write("00-test/02-second/02-warn.md", "---\ntitle: Warn\nnodes: []\nstatus: drafted\ndrafted_by: writer\n"
                   "---\n## Warn\n\n**Theorem.** A claim.\n\n**Lemma.** Another claim.\n\n"
                   "Node: SG0000000A · Lean: `Singularity.other`\n")
        faults, warns = self.faults()
        self.assertEqual(faults, [])
        text = "\n".join(warns)
        self.assertIn("02-warn.md:9: Theorem with no Node line", text)
        self.assertIn("the node SG0000000A is not in the nodes of the front matter", text)
        self.assertIn("the Lean name Singularity.other is not the Lean name of SG0000000A", text)

    def test_no_map(self):
        faults, _ = check(load(self.content), Map.load(os.path.join(self.tmp, "nowhere")), self.tmp)
        self.assertTrue(faults[0].startswith("the map is not found"))


NEW_SECTION = ("---\ntitle: New\nnodes: [SG0000000C, SG0000000A]\nstatus: drafted\ndrafted_by: writer\n---\n"
               "## New\n\n**Statement M (monomialization).** Each valuation is monomial.\n\n"
               "Node: SG0000000C · Lean: none\n\n**Lemma.** A claim.\n\nNode: SG0000000A · Lean: "
               "`Singularity.isResolution_id`\n\n*Proof.* Clear. $\\square$\n\n**Statement (a name).** Another.\n\n"
               "Node: SG0000000C · Lean: none\n\n**Theorem.** With no Node line.\n\n*Proof.* Clear.\n\n"
               "**Definition.** A word.\n\nNode: SG0000000C · Lean: none\n")
TABLE_SECTION = ("---\ntitle: Table\nstatus: drafted\ndrafted_by: writer\n---\n## The table\n\n"
                 "<!-- shb:node-table -->\n\n```\n<!-- shb:node-table -->\n```\n")


class HighlightVolume(Tmp):
    """The fixture with highlight_unproved in its volume.yaml and a section with Statements."""

    def setUp(self):
        super().setUp()
        self.write("00-test/volume.yaml", "number: 0\ntitle: Test\nsubtitle: A small volume for the tests\n"
                   "highlight_unproved: true\n")
        self.write("00-test/02-second/02-new.md", NEW_SECTION)

    def markdown(self, highlight=True):
        book = Book(self.content, self.map)
        book.volume(0).highlight = highlight
        return book.markdown(book.volume(0))[0]


class TestHighlight(HighlightVolume):
    """The highlight of what is not formally proved, the kind Statement and the table of the Node lines."""

    def test_off(self):
        md = self.markdown(highlight=False)
        self.assertNotIn("unproved", md)
        self.assertIn("[Statement M (monomialization).]{latex-cmd=\"hbsthead\"}", md)

    def test_on(self):
        md = self.markdown()
        # proved: the normal style
        self.assertIn("[Theorem 1.1.1 (identity).]{latex-cmd=\"hbsthead\"}", md)
        self.assertIn("`Singularity.isResolution_id` (status: proved)]{.node", md)
        # a conjecture is highlighted whatever its status, a lemma whose node is planned too
        self.assertIn("[Conjecture 1.2.1 (dimension 4).]{.unproved latex-cmd=\"hbstwarn\"}", md)
        self.assertIn("(status: [open]{.unproved latex-cmd=\"hbwarn\"})]{.node", md)
        self.assertIn("[Lemma 2.1.1.]{.unproved latex-cmd=\"hbstwarn\"}", md)
        # the Div goes from the head to the Node line, and the proof is outside it
        i = md.index("[Statement M (monomialization).]")
        self.assertEqual(md.rindex(":::", 0, i), md.rindex("::: {.unproved latex-env=\"hbunproved\"}", 0, i))
        j = md.index("Node: [SG0000000C]", i)
        self.assertEqual(md[md.index("\n", j):md.index("\n", j) + 6], "\n\n:::\n")
        # a theorem with no Node line: only its head paragraph
        k = md.index("[Theorem 2.2.3.]{.unproved")
        self.assertLess(md.index(":::", k), md.index("*Proof.* Clear.\n", k))
        # a definition is never highlighted
        self.assertIn("[Definition 2.2.4.]{latex-cmd=\"hbsthead\"}", md)
        self.assertEqual(md.count("::: {.unproved"), md.count("\n:::\n") - md.count("::: {.draft"))

    def test_statement(self):
        md = self.markdown()
        self.assertIn("[Statement M (monomialization).]{.unproved latex-cmd=\"hbstwarn\"}", md)
        self.assertIn("[]{#v0-c2-st-2-m}", md)
        self.assertIn("Lean: none (status: [planned]{.unproved latex-cmd=\"hbwarn\"})", md)
        # a Statement is highlighted even when its node is proved; a lettered one takes no number
        self.assertIn("[Lemma 2.2.1.]{latex-cmd=\"hbsthead\"}", md)
        self.assertIn("[Statement 2.2.2 (a name).]{.unproved", md)
        text, _ = number.stamp(NEW_SECTION.split("---\n", 2)[2], 2, 1)
        self.assertIn("**Statement M (monomialization).**", text)
        self.assertIn("**Lemma 2.2.1.**", text)
        self.assertIn("**Statement 2.2.2 (a name).**", text)

    def test_proved_again(self):
        # when the map records a proof, the next build shows the lemma in the normal style
        with open(os.path.join(self.map, "blueprint", "nodes", "SG0000000C.yaml"), "a") as f:
            f.write("lean:\n  statement: Singularity.lemmaC\n  proof: Singularity.lemmaC\n")
        with open(os.path.join(self.map, "records", "lean.json"), "w") as f:
            f.write('{"declarations": {"Singularity.isResolution_id": {}, "Singularity.lemmaC": {}}}')
        md = self.markdown()
        self.assertIn("[Lemma 2.1.1.]{latex-cmd=\"hbsthead\"}", md)
        self.assertIn("[Statement M (monomialization).]{.unproved", md)

    def test_volume_yaml(self):
        (v,) = load(self.content)
        self.assertTrue(v.highlight)
        (v,) = load(CONTENT)
        self.assertFalse(v.highlight)

    def test_node_table(self):
        self.write("00-test/03-appendix/01-table.md", TABLE_SECTION)
        md = self.markdown()
        self.assertIn("| Tag | Kind | Number | Title | Status |", md)
        self.assertIn("| [SG0000000A](https://singularity.tamnd.com/node/SG0000000A/) | Theorem | "
                      "[1.1.1](#v0-c1-st-1-1) | identity | proved |", md)
        self.assertIn("| Conjecture | [1.2.1](#v0-c1-st-2-1) | dimension 4 | [open]{.unproved", md)
        self.assertIn("| Statement | [M](#v0-c2-st-2-m) | monomialization | [planned]{.unproved", md)
        # with no name, the title of the node in the map
        self.assertIn("| Definition | [2.2.4](#v0-c2-st-2-4) | A lemma with no Lean statement yet | planned |", md)
        self.assertEqual(md.count("| Tag | Kind |"), 1)
        self.assertIn("```\n<!-- shb:node-table -->\n```", md)   # not in a code block

    def test_node_table_v10(self):
        # the nodes of Volume 10 have tags V10.*: the map reads them, and the table shows them like SG nodes;
        # with no name in the head, the title of the node in the map
        nodes = os.path.join(self.map, "blueprint", "nodes")
        with open(os.path.join(nodes, "V10.RED.ONE.yaml"), "w") as f:
            f.write("tag: V10.RED.ONE\nkind: theorem\ntitle: One blowup resolves\nlean:\n"
                    "  statement: Singularity.isResolution_id\n  proof: Singularity.isResolution_id\n")
        with open(os.path.join(nodes, "V10.STMT.F.yaml"), "w") as f:
            f.write("kind: statement\ntitle: Approximate additive flows\n")
        smap = Map.load(self.map)
        self.assertEqual(smap.nodes["V10.STMT.F"].title, "Approximate additive flows")
        self.assertEqual(smap.status("V10.RED.ONE"), "proved")
        self.write("00-test/02-second/03-v10.md", "---\ntitle: V10\nnodes: [V10.RED.ONE, V10.STMT.F]\n"
                   "status: drafted\ndrafted_by: writer\n---\n## V10\n\n**Theorem (one blowup).** A claim.\n\n"
                   "Node: V10.RED.ONE · Lean: `Singularity.isResolution_id`\n\n**Statement F.** Flows exist.\n\n"
                   "Node: V10.STMT.F · Lean: none\n\n**Definition.** A word.\n\nNode: V10.STMT.F · Lean: none\n")
        self.write("00-test/03-appendix/01-table.md", TABLE_SECTION)
        md = self.markdown()
        self.assertIn("| [V10.RED.ONE](https://singularity.tamnd.com/node/V10.RED.ONE/) | Theorem | "
                      "[2.3.1](#v0-c2-st-3-1) | one blowup | proved |", md)
        self.assertIn("| [V10.STMT.F](https://singularity.tamnd.com/node/V10.STMT.F/) | Statement | "
                      "[F](#v0-c2-st-3-f) | Approximate additive flows | [planned]{.unproved", md)
        self.assertIn("| Definition | [2.3.2](#v0-c2-st-3-2) | Approximate additive flows | planned |", md)
        # shb check takes the V10 tags of the map, with Lean: none
        faults, _ = check(load(self.content), smap, self.tmp)
        self.assertEqual(faults, [])
        # a V10 tag with no node file in the map is a fault, as for any tag
        self.write("00-test/02-second/04-v10.md", "---\ntitle: V10 bis\nstatus: drafted\ndrafted_by: writer\n---\n"
                   "## V10 bis\n\n**Statement C.** Charts exist.\n\nNode: V10.STMT.C · Lean: none\n")
        faults, _ = check(load(self.content), smap, self.tmp)
        self.assertEqual(faults, ["fixture/content/00-test/02-second/04-v10.md:10: the node V10.STMT.C is not in the map"])

    def test_check(self):
        # Lean: none and the kind Statement, with and without a letter, are accepted
        faults, warns = check(load(self.content), Map.load(self.map), self.tmp)
        self.assertEqual(faults, [])
        self.assertEqual(warns, ["fixture/content/00-test/02-second/02-new.md:23: Theorem with no Node line"])
        self.write("00-test/02-second/03-bare.md", "---\ntitle: Bare\nstatus: drafted\ndrafted_by: writer\n---\n"
                   "## Bare\n\n**Statement F.** A claim.\n")
        faults, warns = check(load(self.content), Map.load(self.map), self.tmp)
        self.assertEqual(faults, [])
        self.assertIn("03-bare.md:8: Statement with no Node line", "\n".join(warns))


APPENDIX_SECTION = ("---\ntitle: Notation\nnodes: [SG0000000A]\nstatus: drafted\ndrafted_by: writer\n---\n"
                    "## Notation\n\n**Definition.** A word.\n\n**Theorem (a name).** A claim.\n\n"
                    "Node: SG0000000A · Lean: `Singularity.isResolution_id`\n")


class PartsVolume(Tmp):
    """The fixture with two parts, a preface and an appendix."""

    def setUp(self):
        super().setUp()
        self.write("00-test/volume.yaml", "number: 0\ntitle: Test\nsubtitle: A small volume for the tests\nparts:\n"
                   "  - title: Part I. The start\n    chapters: [1]\n    intro: part-1.md\n"
                   "  - title: Part II. The rest\n    chapters: [2]\n  - title: Appendices\n    chapters: [A]\n")
        self.write("00-test/part-1.md", "# Part I\n\nThis part has one chapter.\n")
        self.write("00-test/intro.md", "# Introduction\n\nWhat the volume does.\n")
        self.write("00-test/00-preface/intro.md", "# Preface\n\nWhat the book does.\n")
        self.write("00-test/A-notation/intro.md", "# Notation\n\nThe symbols of the book.\n")
        self.write("00-test/A-notation/01-notation.md", APPENDIX_SECTION)

    def markdown(self):
        book = Book(self.content, self.map)
        return book.markdown(book.volume(0))[0]


class TestParts(PartsVolume):
    def test_load(self):
        (v,) = load(self.content)
        self.assertEqual([c.label for c in v.chapters], ["0", "1", "2", "A"])
        pre, app = v.chapters[0], v.chapters[-1]
        self.assertTrue(pre.preface)
        self.assertEqual((app.letter, app.slug, app.title, app.preface), ("A", "notation", "Notation", False))
        self.assertEqual([(p.title, p.chapters) for p in v.parts],
                         [("Part I. The start", ["1"]), ("Part II. The rest", ["2"]), ("Appendices", ["A"])])
        self.assertEqual(v.parts[0].intro, "This part has one chapter.")
        self.assertEqual([v.part_of(c) for c in v.chapters], [None, 0, 1, 2])

    def test_markdown(self):
        md = self.markdown()
        self.assertIn("# Preface {#v0-preface}", md)
        self.assertIn("# Part I. The start {#v0-part-1 .part}\n\n\nThis part has one chapter.", md)
        self.assertIn("# Appendices {#v0-part-3 .part}", md)
        self.assertIn("# Appendix A. Notation {#v0-app-a}", md)
        self.assertIn('## Notation {#v0-app-a-notation num="A.1"}', md)
        self.assertIn("[Definition A.1.1.]", md)
        self.assertIn("[Theorem A.1.2 (a name).]", md)
        # each part heading comes once, just before its first chapter, and the preface is before all parts
        order = [md.index(s) for s in ("# Preface", "# Introduction", "# Part I.", "# The first chapter", "# Part II.", "# Second",
                                       "# Appendices", "# Appendix A.")]
        self.assertEqual(order, sorted(order))
        self.assertEqual(md.count(".part}"), 3)

    def test_number(self):
        self.write("00-test/00-preface/01-why.md", "---\ntitle: Why\nstatus: drafted\ndrafted_by: writer\n---\n"
                   "## Why\n\n**Remark.** A remark.\n")
        with redirect_stdout(io.StringIO()):
            changed = number.run(load(self.content), write=True)
        self.assertNotIn("01-why.md", "\n".join(changed))
        t = read(os.path.join(self.content, "00-test", "A-notation", "01-notation.md"))
        self.assertIn("**Definition A.1.1.**", t)
        self.assertIn("**Theorem A.1.2 (a name).**", t)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(number.run(load(self.content), write=True), [])   # a second run changes nothing
        self.assertIn("[Theorem A.1.2 (a name).]", self.markdown())

    def test_check(self):
        faults, warns = check(load(self.content), Map.load(self.map), self.tmp)
        self.assertEqual((faults, warns), ([], []))
        self.write("00-test/volume.yaml", "number: 0\ntitle: Test\nparts:\n  - chapters: [1, 7]\n    intro: nope.md\n")
        self.write("00-test/00-preface/01-why.md", "---\ntitle: Why\nstatus: drafted\ndrafted_by: writer\n---\n"
                   "## Why\n\n**Theorem.** A claim.\n\nNode: SG0000000A · Lean: `Singularity.isResolution_id`\n")
        faults, _ = check(load(self.content), Map.load(self.map), self.tmp)
        text = "\n".join(faults)
        self.assertIn("part 1 has no title", text)
        self.assertIn("part 1 names chapter 7, which the volume does not have", text)
        self.assertIn("the intro of part 1 is not found", text)
        self.assertIn("01-why.md: a numbered statement in the preface", text)


class TestCli(unittest.TestCase):
    def run_cli(self, argv):
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
            code = main(argv)
        return code, out.getvalue()

    def test_check(self):
        self.assertEqual(self.run_cli(["--map", MAP, "--content", CONTENT, "check"])[0], 0)
        self.assertEqual(self.run_cli(["check", "--map", MAP, "--content", CONTENT, "--volume", "0"])[0], 0)

    def test_check_bad_map(self):
        code, out = self.run_cli(["check", "--map", os.path.join(HERE, "nowhere"), "--content", CONTENT])
        self.assertEqual(code, 1)
        self.assertIn("the map is not found", out)


class TestFormal(Tmp):
    """The table of formal proofs of Appendix D."""

    def test_rows(self):
        (v,) = load(self.content)
        self.assertEqual(formal.rows(v, Map.load(self.map)), [
            ("1", "Theorem 1.1.1", "SG0000000A", "`Singularity.isResolution_id`", "proved"),
            ("2", "Lemma 2.1.1", "SG0000000C", "none", "missing")])

    def test_partial(self):
        """A Lean paragraph after the Node line of a result with no formal statement makes the row partial, with
        the names that the Lean records have."""
        p = os.path.join(self.content, "00-test", "02-second", "01-only.md")
        self.write(os.path.join("00-test", "02-second", "01-only.md"), read(p) + "\nLean: part (a) is "
                   "`Singularity.ResolutionDimFourCharP`, from `Mathlib.foo`; the rest is not in Lean.\n")
        (v,) = load(self.content)
        self.assertEqual(formal.rows(v, Map.load(self.map))[1],
                         ("2", "Lemma 2.1.1", "SG0000000C", "`Singularity.ResolutionDimFourCharP`", "partial"))

    def parts(self, para: str):
        """Lemma 2.1.1 proved in two parts, with the Lean paragraph `para` after its Node line."""
        with open(os.path.join(self.map, "blueprint", "nodes", "SG0000000C.yaml"), "a") as f:
            f.write("lean:\n  parts:\n  - part: (a)\n    proof: Singularity.isResolution_id\n"
                    "  - part: (b)\n    proof: Singularity.ResolutionDimFourCharP\n")
        p = os.path.join(self.content, "00-test", "02-second", "01-only.md")
        self.write(os.path.join("00-test", "02-second", "01-only.md"), read(p) + "\n" + para + "\n")

    def test_parts(self):
        """A result that Lean proves in parts is proved, and its row lists the proofs of the parts."""
        self.parts("Lean: part (a) is `Singularity.isResolution_id` and part (b) is "
                   "`Singularity.ResolutionDimFourCharP`.")
        (v,) = load(self.content)
        smap = Map.load(self.map)
        self.assertEqual(formal.rows(v, smap)[1], ("2", "Lemma 2.1.1", "SG0000000C",
                         "`Singularity.isResolution_id`, `Singularity.ResolutionDimFourCharP`", "proved"))
        faults, _ = check(load(self.content), smap, self.tmp)
        self.assertEqual(faults, [])

    def test_parts_check(self):
        """The Lean paragraph of a result proved in parts names every part and says nothing is missing."""
        self.parts("Lean: part (a) is `Singularity.isResolution_id`; the rest is not in Lean.")
        faults, _ = check(load(self.content), Map.load(self.map), self.tmp)
        text = "\n".join(faults)
        self.assertIn("does not name Singularity.ResolutionDimFourCharP, the proof of part (b)", text)
        self.assertIn("SG0000000C is proved in parts, but its Lean paragraph says 'not in Lean'", text)

    def test_parts_partial(self):
        """A result with a part that has no proof yet is partial, its row lists the proofs of the other parts, and its
        Lean paragraph may say what is not in Lean."""
        with open(os.path.join(self.map, "blueprint", "nodes", "SG0000000C.yaml"), "a") as f:
            f.write("lean:\n  parts:\n  - part: (a)\n    proof: Singularity.isResolution_id\n  - part: (b)\n")
        p = os.path.join(self.content, "00-test", "02-second", "01-only.md")
        self.write(os.path.join("00-test", "02-second", "01-only.md"),
                   read(p) + "\nLean: part (a) is `Singularity.isResolution_id`; part (b) is not in Lean.\n")
        (v,) = load(self.content)
        smap = Map.load(self.map)
        self.assertEqual(formal.rows(v, smap)[1], ("2", "Lemma 2.1.1", "SG0000000C",
                         "`Singularity.isResolution_id`", "partial"))
        faults, _ = check(load(self.content), smap, self.tmp)
        self.assertEqual(faults, [])

    def hypotheses(self):
        """Theorem 1.1.1 proved from three named hypotheses: Conjecture 1.2.1, the item A.1.1 of an appendix,
        and a tag that the book does not have."""
        p = os.path.join(self.map, "blueprint", "nodes", "SG0000000A.yaml")
        with open(p, "a", encoding="utf-8") as f:
            f.write("hypotheses: [SG0000000B, SG0000000D, SG0000000Z]\n")
        self.write("00-test/A-facts/01-facts.md", "---\ntitle: Facts\nnodes: []\nsources: []\nstatus: drafted\n"
                   "drafted_by: writer\nreviewed_by: []\n---\n## Facts\n\n**A.1.1 (a fact).** A fact.\n\n"
                   "Node: SG0000000D · Lean: none\n")

    def test_labels(self):
        self.hypotheses()
        (v,) = load(self.content)
        lab = formal.labels(v)
        self.assertEqual(lab["SG0000000A"], ("Theorem 1.1.1", "Theorem"))
        self.assertEqual(lab["SG0000000B"], ("Conjecture 1.2.1", "Conjecture"))
        self.assertEqual(lab["SG0000000D"], ("A.1.1", ""))

    def test_hypotheses(self):
        """A result proved from named hypotheses has a row in Table D.1.3 that gives them by their numbers in the
        book, with a mark on each that is open, and its state in Table D.1.1 links to that table."""
        self.hypotheses()
        (v,) = load(self.content)
        smap = Map.load(self.map)
        self.assertEqual(formal.rows(v, smap)[0][4], "proved from named hypotheses")
        self.assertEqual(formal.hypotheses(v, smap),
                         [("Theorem 1.1.1", "Conjecture 1.2.1 (open), A.1.1, SG0000000Z")])
        text = formal.markdown(v, smap)
        self.assertIn("| Theorem 1.1.1 | SG0000000A | `Singularity.isResolution_id` | "
                      "[proved from named hypotheses](#v0-app-d-named-hypotheses) |", text)
        self.assertIn("[]{#v0-app-d-named-hypotheses}**Table D.1.3 (named hypotheses).**", text)
        self.assertIn("| Theorem 1.1.1 | Conjecture 1.2.1 (open), A.1.1, SG0000000Z |", text)
        self.assertIn("| all | 2 | 0 | 1 | 0 | 0 | 1 |", text)

    def test_hypothesis_proved_in_lean(self):
        """A Statement that Lean proves stays a named hypothesis while the formal statement takes it, and Table
        D.1.3 marks it as proved in Lean."""
        self.hypotheses()
        p = os.path.join(self.map, "blueprint", "nodes", "SG0000000B.yaml")
        with open(p, "a", encoding="utf-8") as f:
            f.write("  proof: Singularity.isResolution_id\n")
        (v,) = load(self.content)
        smap = Map.load(self.map)
        self.assertEqual(smap.status("SG0000000B"), "proved")
        self.assertEqual(formal.hypotheses(v, smap),
                         [("Theorem 1.1.1", "Conjecture 1.2.1 (proved in Lean), A.1.1, SG0000000Z")])

    def test_hypothesis_cases(self):
        """A node may give the case of a hypothesis that its proof takes: a part, which follows the number, or a
        setting, which follows it after a space."""
        self.hypotheses()
        p = os.path.join(self.map, "blueprint", "nodes", "SG0000000A.yaml")
        with open(p, "a", encoding="utf-8") as f:
            f.write("hypothesis_cases:\n  SG0000000B: (b)\n  SG0000000D: for curves\n")
        (v,) = load(self.content)
        smap = Map.load(self.map)
        self.assertEqual(smap.status("SG0000000A"), "proved-mod")
        self.assertEqual(formal.hypotheses(v, smap),
                         [("Theorem 1.1.1", "Conjecture 1.2.1(b) (open), A.1.1 for curves, SG0000000Z")])

    def test_write(self):
        argv = ["formal", "--map", self.map, "--content", self.content, "--volume", "0"]
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(main(argv), 1)              # no table yet
            self.assertEqual(main(argv + ["--write"]), 0)
            self.assertEqual(main(argv), 0)              # up to date
        text = read(os.path.join(self.content, "00-test", formal.FILE))
        self.assertIn("| Theorem 1.1.1 | SG0000000A | `Singularity.isResolution_id` | proved |", text)
        self.assertIn("| 1 | 1 | 1 | 0 | 0 | 0 | 0 |", text)
        self.assertIn("| all | 2 | 1 | 0 | 0 | 0 | 1 |", text)
        self.assertTrue(text.endswith("**Table D.1.3 (named hypotheses).**\n\n| Result | Hypotheses |\n|---|---|\n"))
        faults, _ = check(load(self.content), Map.load(self.map), self.tmp)
        self.assertEqual(faults, [])


class TestGuardScripts(unittest.TestCase):
    def test_scripts(self):
        from shb.latex import guard_scripts
        self.assertEqual(guard_scripts(r"Let \(x_i^2 + y_{jk} + z^\alpha_\times\) be."),
                         r"Let \(x_{{}i}^{{}2} + y_{{}jk} + z^{{}\alpha}_{{}\times}\) be.")
        self.assertEqual(guard_scripts(r"\[\sum_{i=1}^n a^*\]"), r"\[\sum_{{}i=1}^{{}n} a^{{}*}\]")

    def test_unchanged(self):
        from shb.latex import guard_scripts
        for s in (r"a\_b and \(x_\hat{y}\)", r"\(x_{{}i}\)", r"\begin{Verbatim}\(a_b\)\end{Verbatim}", r"a\\[2pt] b_c \]"):
            self.assertEqual(guard_scripts(s), s)


@unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
class TestLatex(unittest.TestCase):
    def test_pandoc(self):
        from shb.latex import pandoc_latex
        book = Book(CONTENT, MAP)
        md, _ = book.markdown(book.volume(0))
        tex = pandoc_latex(md)
        self.assertIn(r"\hbchapter{1}{The first chapter}{v0-c1}", tex)
        self.assertIn(r"\hbsection{1.1}{The start}{v0-c1-the-start}", tex)
        self.assertIn(r"\href{https://singularity.tamnd.com/node/SG0000000A/}{SG0000000A}", tex)
        self.assertIn(r"\hblean{", tex)
        self.assertEqual(tex.count(r"\begin{hbdraft}"), 1)


@unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
class TestHighlightOutput(HighlightVolume):
    """The highlight in LaTeX and in the XHTML of the EPUB."""

    def test_latex(self):
        from shb.latex import pandoc_latex
        tex = pandoc_latex(self.markdown())
        self.assertIn(r"\begin{hbunproved}", tex)
        self.assertIn(r"\hbstwarn{Statement M (monomialization).}", tex)
        self.assertIn(r"\hbwarn{planned}", tex)
        self.assertIn(r"\hbsthead{Theorem 1.1.1 (identity).}", tex)
        self.assertEqual(tex.count(r"\begin{hbunproved}"), tex.count(r"\end{hbunproved}"))

    def test_html(self):
        import subprocess
        from shb.paths import ROOT
        r = subprocess.run(["pandoc", "-f", "markdown-auto_identifiers-raw_tex", "-t", "html5", "--wrap=none", "--lua-filter",
                            os.path.join(ROOT, "filters", "shb.lua")], input=self.markdown(), capture_output=True,
                           text=True, check=True)
        self.assertIn('<div class="unproved">', r.stdout)
        self.assertIn('<span class="unproved"><strong>Statement M (monomialization).</strong></span>', r.stdout)
        self.assertIn('<span class="unproved">planned</span>', r.stdout)
        self.assertNotIn("latex-", r.stdout)


@unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
class TestPartsOutput(PartsVolume):
    def test_latex(self):
        from shb.latex import pandoc_latex
        tex = pandoc_latex(self.markdown())
        self.assertIn(r"\hbpart{Part I. The start}{v0-part-1}", tex)
        self.assertIn(r"\hbintro{Preface}{v0-preface}", tex)
        self.assertIn(r"\hbintro{Appendix A. Notation}{v0-app-a}", tex)
        self.assertIn(r"\hbsection{A.1}{Notation}{v0-app-a-notation}", tex)

    def test_html(self):
        import subprocess
        from shb.paths import ROOT
        r = subprocess.run(["pandoc", "-f", "markdown-auto_identifiers-raw_tex", "-t", "html5", "--wrap=none", "--lua-filter",
                            os.path.join(ROOT, "filters", "shb.lua")], input=self.markdown(), capture_output=True,
                           text=True, check=True)
        self.assertIn('<h1 class="part" id="v0-part-1">Part I. The start</h1>', r.stdout)
        self.assertIn('<h1 id="v0-app-a">Appendix A. Notation</h1>', r.stdout)
        self.assertIn('<h2 id="v0-app-a-notation">A.1 Notation</h2>', r.stdout)


class TestBuildCache(Tmp):
    """shb build --cache copies a volume whose inputs did not change, and builds it again when they did. The builders
    are replaced by stubs that write a small file, so the test needs neither pandoc nor Tectonic."""

    def setUp(self):
        super().setUp()
        from shb import epub, latex
        self.calls = []

        def fake(ext, ok):
            def build(book, vol, md, outdir, edition, date, pdf=True):
                self.calls.append((vol.number, ext))
                open(os.path.join(outdir, f"main.{ext}"), "w").write(f"{ext} {edition}")
                return {ok: True}
            return build
        self.saved = latex.build, epub.build
        latex.build, epub.build = fake("pdf", "ok"), fake("epub", "epub_ok")
        self.cache = os.path.join(self.tmp, "cache")
        self.out = os.path.join(self.tmp, "out")

    def tearDown(self):
        from shb import epub, latex
        latex.build, epub.build = self.saved
        super().tearDown()

    def build(self, *extra):
        with redirect_stderr(io.StringIO()):
            return main(["build", "--map", self.map, "--content", self.content, "--out", self.out,
                         "--cache", self.cache, "--date", "2026-01-01", *extra])

    def test_cache(self):
        self.assertEqual(self.build(), 0)
        self.assertEqual(self.calls, [(0, "pdf"), (0, "epub")])
        (entry,) = os.listdir(self.cache)
        self.build()
        self.assertEqual(len(self.calls), 2)   # the second build copied both books
        report = open(os.path.join(self.out, "report.json")).read()
        self.assertIn(entry, report)
        # a change of the text makes a new key, and --prune drops the old entry
        intro = os.path.join(self.content, "00-test", "intro.md")
        open(intro, "a").write("\n\nOne more sentence.\n")
        self.build("--prune")
        self.assertEqual(len(self.calls), 4)
        self.assertEqual(len(os.listdir(self.cache)), 1)
        self.assertNotIn(entry, os.listdir(self.cache))


if __name__ == "__main__":
    unittest.main()
