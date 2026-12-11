"""The table of formal proofs: one row for each theorem, proposition, lemma and corollary of a volume.

    python -m shb formal [--volume 10]           # say whether the committed table is up to date
    python -m shb formal [--volume 10] --write   # write it

A row has the number of the result, its tag, its Lean names and its state. The Lean names are those of its Node
line, or the lean.statement of its node when the Node line has none, or the proofs of its lean.parts for a result
that Lean proves in parts. The state comes from Map.status:

    proved                         the Lean proof exists and uses only the standard axioms, or, for a result
                                   with lean.parts, the proof of every part does
    proved from named hypotheses   the same, for a node with hypotheses
    partial                        no Lean statement of the whole result, but the Lean paragraph after the Node
                                   line names declarations that the Lean records have; the row lists those names.
                                   Also a result with lean.parts of which some part has no proof yet, while the
                                   proofs of the other parts are sound; the row lists those proofs
    stated                         the Lean statement exists, its proof does not
    missing                        no Lean statement, or one that the Lean records do not have

Under it a second table counts the states in each chapter, and a third lists, for each result proved from named
hypotheses, those hypotheses by their numbers in the book, each followed by the case that the proof takes when
its node gives one in hypothesis_cases, with a mark on each that is open in the book: a
Statement, a Conjecture or a Question. The state of such a result in the first table links to the third. The file is written to the appendix D-formal-proofs of
the volume, as its section 01-the-table-of-formal-proofs.md.
"""

from __future__ import annotations

import os
import re
from collections import Counter

from .content import Volume, read
from .map import Map
from .md import _FENCE, _STMT, OPEN_KINDS, UNPROVED_KINDS, _flip, _node_after, label_id, NODE

STATES = ("proved", "proved from named hypotheses", "partial", "stated", "missing")
FILE = os.path.join("D-formal-proofs", "01-the-table-of-formal-proofs.md")
_ITEM = re.compile(r"^\*\*([A-Z](?:\.[0-9]+)+)[ .*]")   # the head of an item of an appendix: **A.6.4 (title).**


def anchor(vol: Volume) -> str:
    """The identifier of Table D.1.3 in the book, as shb build gives identifiers in Appendix D."""
    return label_id(f"v{vol.number}-app-d", "named-hypotheses")


def state(smap: Map, tag: str | None) -> str:
    s = smap.status(tag) if tag else "planned"
    return {"proved": STATES[0], "proved-mod": STATES[1], "partial": STATES[2], "planned": STATES[4]}.get(s, STATES[3])


def _partial(lines: list[str], j: int, smap: Map) -> list[str]:
    """The names of the Lean paragraph that follows the Node line j, when the Lean records have them: the parts
    of a result that Lean proves when the whole result has no formal statement."""
    k = next((k for k in range(j + 1, len(lines)) if lines[k].strip()), None)
    if k is None or not lines[k].startswith("Lean:") or not smap.records:
        return []
    return list(dict.fromkeys(n for n in re.findall(r"`([^`]+)`", lines[k]) if n in smap.records))


def rows(vol: Volume, smap: Map) -> list[tuple[str, str, str, str, str]]:
    """(chapter, number, tag, Lean names, state) for each result of the volume, in the order of the book. The
    numbers are counted as `shb number` counts them."""
    out = []
    for ch in vol.chapters:
        if ch.preface:
            continue
        sec = 0
        for s in ch.sections:
            lines = s.body.split("\n")
            fence, stmt = None, 0
            for i, ln in enumerate(lines):
                if _FENCE.match(ln):
                    fence = _flip(fence, ln)
                    continue
                if fence:
                    continue
                if ln.startswith("## "):
                    sec, stmt = sec + 1, 0
                    continue
                m = _STMT.match(ln)
                if not m or m.group(3):   # Statement M keeps its letter and takes no number
                    continue
                stmt += 1
                if m.group(1) not in UNPROVED_KINDS:
                    continue
                j, tag = _node_after(lines, i)
                names = re.findall(r"`([^`]+)`", NODE.match(lines[j]).group(2) or "") if tag else []
                if not names and tag in smap.nodes and smap.nodes[tag].statement:
                    names = [smap.nodes[tag].statement]
                if not names and tag in smap.nodes:
                    names = list(dict.fromkeys(n for _, n in smap.nodes[tag].parts if n))
                st = state(smap, tag)
                if tag and not names and st == STATES[4]:
                    names = _partial(lines, j, smap)
                    st = STATES[2] if names else st
                out.append((ch.label, f"{m.group(1)} {ch.label}.{sec}.{stmt}", tag or "",
                            ", ".join(f"`{n}`" for n in names) or "none", st))
    return out


def labels(vol: Volume) -> dict[str, tuple[str, str]]:
    """The number in the book and the kind of each tag that a Node line names under a statement: ("Theorem
    1.6.4", "Theorem"), ("Statement M", "Statement"), or ("A.6.4", "") for an item of an appendix. The numbers
    are counted as rows() counts them."""
    out: dict[str, tuple[str, str]] = {}
    for ch in vol.chapters:
        if ch.preface:
            continue
        sec, cur = 0, None
        for s in ch.sections:
            fence, stmt = None, 0
            for ln in s.body.split("\n"):
                if _FENCE.match(ln):
                    fence = _flip(fence, ln)
                    continue
                if fence:
                    continue
                if ln.startswith("#"):
                    if ln.startswith("## "):
                        sec, stmt = sec + 1, 0
                    cur = None
                    continue
                m = _STMT.match(ln)
                if m:
                    if m.group(3):
                        cur = (f"{m.group(1)} {m.group(3)}", m.group(1))
                    else:
                        stmt += 1
                        cur = (f"{m.group(1)} {ch.label}.{sec}.{stmt}", m.group(1))
                    continue
                m = _ITEM.match(ln)
                if m:
                    cur = (m.group(1), "")
                    continue
                nm = NODE.match(ln)
                if nm and cur:
                    out.setdefault(nm.group(1), cur)
                    cur = None
    return out


def hypotheses(vol: Volume, smap: Map, rs: list | None = None) -> list[tuple[str, str]]:
    """(number, hypotheses) for each result proved from named hypotheses: the hypotheses of its node by their
    numbers in the book, each followed by its case in hypothesis_cases of the node, "(c)" or "for X", and marked
    "(open)" when it is a Statement, a Conjecture or a Question, or "(proved in Lean)" when such a hypothesis is
    proved in the map but the formal statement of the result still takes it."""
    rs = rows(vol, smap) if rs is None else rs
    lab = labels(vol)
    out = []
    for _, num, tag, _, st in rs:
        if st != STATES[1]:
            continue
        hs = []
        node = smap.nodes[tag]
        for h in node.hypotheses:
            name, kind = lab.get(h, (h, ""))
            case = node.cases.get(h, "")
            if case:
                name += case if case.startswith("(") else " " + case
            if kind in OPEN_KINDS:
                name += " (proved in Lean)" if smap.status(h) == "proved" else " (open)"
            hs.append(name)
        out.append((num, ", ".join(hs) or "none"))
    return out


def _table(head: list[str], body: list[list[str]]) -> list[str]:
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(r) + " |" for r in body]


def markdown(vol: Volume, smap: Map) -> str:
    rs = rows(vol, smap)
    hyp = hypotheses(vol, smap, rs)
    link = anchor(vol)
    counts: dict[str, Counter] = {}
    for ch, _, _, _, st in rs:
        counts.setdefault(ch, Counter())[st] += 1
    total = Counter(st for *_, st in rs)
    per = [[ch, str(sum(c.values()))] + [str(c[s]) for s in STATES] for ch, c in counts.items()]
    per.append(["all", str(len(rs))] + [str(total[s]) for s in STATES])
    return "\n".join([
        "---", "title: The table of formal proofs", "nodes: []", "sources: []", "status: drafted",
        "drafted_by: shb formal", "reviewed_by: []", "---", "## The table of formal proofs", "",
        "<!-- Written by python -m shb formal --write from the map and its Lean records. Do not edit by hand. -->", "",
        "Table D.1.1 has one row for each theorem, proposition, lemma and corollary of the book, in the order of "
        "the book. It gives the node of the result, the names of its formal statements, and the state of the formal "
        "proof. A result is *proved* if its formal proof is complete and uses no axioms beyond the three standard "
        "ones, propositional extensionality, the axiom of choice and the soundness of quotients. It is *proved from "
        "named hypotheses* if the same holds for a formal statement that assumes hypotheses which its node names, "
        "such as one of the Statements. It is *partial* if there is no formal statement of the whole result, but "
        "the Lean paragraph after its Node line names formal declarations for some of its parts; the row lists "
        "those declarations. It is *stated* if the formal statement exists and its proof does not, and "
        "*missing* if there is no formal statement yet. Table D.1.2 counts the states in each chapter. Table D.1.3 "
        "gives, for each result proved from named hypotheses, those hypotheses by their numbers in the book, and "
        "marks as open each that the book does not prove: a Statement, a Conjecture or a Question. A Statement "
        "that Lean proves is marked as proved in Lean: it stays a hypothesis when the formal statement of the "
        "result still takes it. In Table "
        "D.1.1 the state of such a result links to Table D.1.3. Some of the Lean names are declarations of Mathlib, "
        "at the version of Mathlib that the formal proofs use.", "",
        "**Table D.1.1 (the formal proofs).**", "",
        *_table(["Result", "Node", "Lean", "State"], [[n, t, l, f"[{s}](#{link})" if s == STATES[1] else s] for _, n, t, l, s in rs]), "",
        "**Table D.1.2 (the states by chapter).**", "",
        *_table(["Chapter", "Results", *STATES], per), "",
        f"[]{{#{link}}}**Table D.1.3 (named hypotheses).**", "",
        *_table(["Result", "Hypotheses"], [list(r) for r in hyp]), "",
    ])


def run(vol: Volume, smap: Map, write: bool) -> bool:
    """Write the table, or say whether it would change. True if the file is up to date or was written."""
    path = os.path.join(vol.dir, FILE)
    new = markdown(vol, smap)
    old = read(path) if os.path.exists(path) else None
    if old == new:
        print(f"{path} is up to date")
        return True
    if write:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"wrote {path}")
        return True
    print(f"{path} would change")
    return False
