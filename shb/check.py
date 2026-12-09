"""The checks of `shb check`.

A fault fails the check:
- the map (tamnd/singularity) is not found;
- a volume has no volume.yaml, or the file has no title;
- a part in volume.yaml has no title, names a chapter that the volume does not have, or names an intro file that
  does not exist;
- a section of the preface has a numbered statement (a preface has none);
- a section has no title, no status, a status that is not drafted, checked or reviewed, no drafted_by, or the
  status reviewed with an empty reviewed_by;
- a section does not open with a ## heading;
- a tag in `nodes` or on a Node line is not a node of the map;
- a key in `sources` is not a paper of the map;
- a line starts with "Node:" and does not have the form of a Node line;
- a Node line marks a Lean name as "the statement only", and records/lean.json exists and does not have
  the name;
- the node of a Node line is proved in parts (lean.parts in the map), and the Lean paragraph after the Node line
  does not name the proof of every part, or, when every part has a proof, says that something is not in Lean;
- an en dash, an em dash or a word of the banned list in the prose.

A warning does not fail the check:
- a tag on a Node line is not in the `nodes` of its section;
- the Lean name on a Node line is not the lean.statement or lean.proof of the node;
- a theorem, proposition, lemma, corollary or Statement has no Node line and no Lean line under it.

A Node line can say that the statement has no formal counterpart yet: `Node: TAG · Lean: none`.
"""

from __future__ import annotations

import os
import re

from .content import STATUSES, Volume, front, read
from .map import Map
from .md import _FENCE, _STMT, NODE

BANNED = (r"\b(leverag(?:e|es|ed|ing)|showcas(?:e|es|ed|ing)|powerful|elegant(?:ly)?|seamless(?:ly)?|crucial(?:ly)?|"
          r"delv(?:e|es|ed|ing)|journey|landscape|tapestry|realm|intricate|pivotal|robust|underscores?|"
          r"notably|furthermore|moreover)\b")
_ANY_NODE = re.compile(r"^(?:>\s*)?Node:\s*([^\s·,;]+)")


def _prose(t: str) -> str:
    p = re.sub(r"```.*?```|\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`", " ", t, flags=re.S)
    return re.sub(r"\]\([^)]*\)", "]", p)


def _style(rel: str, text: str, faults: list[str]):
    prose = _prose(text)
    for w in sorted(set(re.findall(BANNED, prose, flags=re.I))):
        faults.append(f"{rel}: style: the word '{w}'")
    if re.search("[\u2013\u2014]", prose):
        faults.append(f"{rel}: style: an en dash or an em dash")


def _body(rel: str, body: str, offset: int, fm_nodes: set, smap: Map, faults: list[str], warns: list[str]):
    fence = None
    open_stmt = None     # (line, kind) of a theorem-like statement with no Node line yet
    lines = body.split("\n")
    for i, ln in enumerate(lines, offset):
        f = _FENCE.match(ln)
        if f:
            fence = None if fence == f.group(1)[0] else (fence or f.group(1)[0])
            continue
        if fence:
            continue
        sm = _STMT.match(ln)
        if sm or ln.startswith("#"):
            if open_stmt:
                warns.append(f"{rel}:{open_stmt[0]}: {open_stmt[1]} with no Node line")
            open_stmt = (i, sm.group(1)) if sm and sm.group(1) in ("Theorem", "Proposition", "Lemma",
                                                                    "Corollary", "Statement") else None
            continue
        if re.match(r"^\*?Lean:", ln):
            open_stmt = None
            continue
        a = _ANY_NODE.match(ln)
        if not a and re.match(r"^(?:>\s*)?Node:", ln):
            faults.append(f"{rel}:{i}: a Node line without a tag")
            continue
        if not a:
            continue
        tag = a.group(1)
        quoted = ln.startswith(">")
        if not quoted:
            open_stmt = None
            if not NODE.match(ln):
                faults.append(f"{rel}:{i}: a Node line not of the form 'Node: TAG · Lean: `Name`'")
        node = smap.nodes.get(tag)
        if node is None:
            faults.append(f"{rel}:{i}: the node {tag} is not in the map")
            continue
        if quoted:
            continue
        if tag not in fm_nodes:
            warns.append(f"{rel}:{i}: the node {tag} is not in the nodes of the front matter")
        names = re.findall(r"`([^`]+)`", ln)
        known = {n for n in (node.statement, node.proof) if n}
        for nm in names:
            if known and nm not in known:
                warns.append(f"{rel}:{i}: the Lean name {nm} is not the Lean name of {tag} in the map "
                             f"({', '.join(sorted(known))})")
        if node.parts:
            _parts(rel, i, node, lines[i - offset + 1:], faults)
        if smap.records is not None and "statement only" in ln:
            for nm in names:
                if nm not in smap.records:
                    faults.append(f"{rel}:{i}: the Lean name {nm} is marked as a statement, but it is not in "
                                  f"records/lean.json")
    if open_stmt:
        warns.append(f"{rel}:{open_stmt[0]}: {open_stmt[1]} with no Node line")


_MISSING = re.compile(r"\bnot (?:in Lean|proved|stated)\b", re.I)


def _parts(rel: str, i: int, node, after: list[str], faults: list[str]):
    """A node proved in parts: the Lean paragraph after its Node line names the proof of every part and does not
    say that a part is missing."""
    para = next((ln for ln in after if ln.strip()), "")
    if not re.match(r"^\*?Lean:", para):
        faults.append(f"{rel}:{i}: {node.tag} is proved in parts, and no Lean paragraph after its Node line names them")
        return
    named = set(re.findall(r"`([^`]+)`", para))
    for label, name in node.parts:
        if name and name not in named:
            faults.append(f"{rel}:{i}: the Lean paragraph of {node.tag} does not name {name}, the proof of part {label}")
    m = _MISSING.search(_prose(para))
    if m and all(name for _, name in node.parts):
        faults.append(f"{rel}:{i}: {node.tag} is proved in parts, but its Lean paragraph says '{m.group(0)}'")


def check(volumes: list[Volume], smap: Map, root: str) -> tuple[list[str], list[str]]:
    faults: list[str] = []
    warns: list[str] = []
    if not smap.exists:
        faults.append(f"the map is not found at {smap.root} (give it with --map PATH)")
    for v in volumes:
        vrel = os.path.relpath(v.dir, root)
        vy = os.path.join(v.dir, "volume.yaml")
        if not os.path.exists(vy):
            faults.append(f"{vrel}: no volume.yaml")
        p = os.path.join(v.dir, "intro.md")
        if os.path.exists(p):
            _style(os.path.relpath(p, root), read(p), faults)
        labels = {ch.label for ch in v.chapters}
        for i, part in enumerate(v.parts, 1):
            if not part.title:
                faults.append(f"{vrel}/volume.yaml: part {i} has no title")
            for c in part.chapters:
                if c not in labels:
                    faults.append(f"{vrel}/volume.yaml: part {i} names chapter {c}, which the volume does not have")
            if part.intro_path and not os.path.exists(part.intro_path):
                faults.append(f"{vrel}/volume.yaml: the intro of part {i} is not found")
            elif part.intro_path:
                _style(os.path.relpath(part.intro_path, root), read(part.intro_path), faults)
        for ch in v.chapters:
            ip = os.path.join(ch.dir, "intro.md")
            if os.path.exists(ip):
                _style(os.path.relpath(ip, root), read(ip), faults)
            for s in ch.sections:
                rel = os.path.relpath(s.path, root)
                text = read(s.path)
                fm, body = front(text)
                offset = text[:len(text) - len(body)].count("\n") + 1
                _style(rel, text, faults)
                for k in ("title", "status", "drafted_by"):
                    if not fm.get(k):
                        faults.append(f"{rel}: the front matter has no {k}")
                st = fm.get("status")
                if st and st not in STATUSES:
                    faults.append(f"{rel}: the status '{st}' is not one of {', '.join(STATUSES)}")
                if st == "reviewed" and not fm.get("reviewed_by"):
                    faults.append(f"{rel}: the status is reviewed and reviewed_by is empty")
                if not re.match(r"\s*## ", body):
                    faults.append(f"{rel}: a section must open with a ## heading")
                if ch.preface and any((m := _STMT.match(ln)) and not m.group(3) for ln in body.split("\n")):
                    faults.append(f"{rel}: a numbered statement in the preface")
                fm_nodes = {str(t) for t in fm.get("nodes") or []}
                for t in sorted(fm_nodes):
                    if smap.exists and t not in smap.nodes:
                        faults.append(f"{rel}: the node {t} of the front matter is not in the map")
                for k in fm.get("sources") or []:
                    if smap.exists and str(k) not in smap.papers:
                        faults.append(f"{rel}: the source {k} is not a paper of the map")
                if smap.exists:
                    _body(rel, body, offset, fm_nodes, smap, faults, warns)
    return faults, warns
