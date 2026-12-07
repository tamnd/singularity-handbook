"""The conversion of the Markdown of a chapter into the Markdown of a volume.

Each ## heading of a chapter gets a number (2.3) and each bold statement head the number of its section and its
place there: **Theorem (Moh).** becomes Theorem 2.3.1 (Moh). A line `Node: TAG · Lean: `Name`` under a
statement gets a link to the node on the site and the status of the node: "(status: proved)". A link to a path
of the site (/node/SG.../) becomes a link to https://singularity.tamnd.com.

A head can carry a letter in place of a number: **Statement M (monomialization).** keeps its letter and takes
no number. In an appendix the numbers start with its letter: Section A.1, Theorem A.1.2.

In a volume with `highlight_unproved: true` in its volume.yaml, a theorem, proposition, lemma or corollary whose
node is not proved, and every statement, conjecture and question, is set in a Div .unproved
(LaTeX: the environment hbunproved, a thin bar at the left) from its head to its Node line, with its head and
the status in the warning colour. The line <!-- shb:node-table --> becomes the table of the Node lines of the
volume (Book.markdown).
"""

from __future__ import annotations

import re

from .content import anchor
from .map import SITE, Map, node_url

KINDS = ("Definition|Theorem|Proposition|Lemma|Corollary|Example|Worked example|Counterexample|Remark|Conjecture"
         "|Hypothesis|Problem|Question|Construction|Convention|Statement")
# the kinds that are highlighted until their node is proved, and the kinds that are highlighted always
UNPROVED_KINDS = ("Theorem", "Proposition", "Lemma", "Corollary")
OPEN_KINDS = ("Statement", "Conjecture", "Question")
NODE_TABLE = "<!-- shb:node-table -->"

_FENCE = re.compile(r"^(`{3,}|~{3,})")
_MATH = re.compile(r"\$\$.*?\$\$|(?<![\\$])\$[^$\n]+\$", re.S)
_LINK = re.compile(r"(?<!!)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)")
# groups: the kind, a lower case word after it, a letter in place of the number (Statement M), the name
_STMT = re.compile(r"^\*\*(" + KINDS + r")((?: [a-z]+)?)(?: ([A-Z][0-9]*'*)| (?:[A-Z]\.)?[0-9]+(?:\.[0-9]+)*)?"
                   r"((?: \((?:[^()]|\([^()]*\))*\))?)\.\*\*")
# Node: SG0000000A · Lean: `Singularity.foo` (status: proved)
NODE = re.compile(r"^Node:\s*(\S+?)(?:\s*·\s*(.*?))?(?:\s*\(status: [a-z-]+\))?\s*$")


def label_id(*parts: str) -> str:
    return "-".join(p for p in parts if p).replace("_", "-")


_TABLE_MARK = "\x00node-table\x00"   # where the table of the Node lines goes, until the volume is converted


def _flip(fence: str | None, ln: str) -> str | None:
    f = _FENCE.match(ln)
    if not f:
        return fence
    return None if fence == f.group(1)[0] else (fence or f.group(1)[0])


def _node_after(lines: list[str], i: int) -> tuple[int, str | None]:
    """The Node line of the statement whose head is line i: its index and its tag. With no Node line before the
    next statement, heading or proof, the last line of the head paragraph and None."""
    fence, end = None, None
    for j in range(i + 1, len(lines)):
        ln = lines[j]
        if _FENCE.match(ln):
            fence = _flip(fence, ln)
            continue
        if fence:
            continue
        if _STMT.match(ln) or ln.startswith("#") or ln.startswith("*Proof"):
            break
        if end is None and not ln.strip():
            end = j - 1
        nm = NODE.match(ln)
        if nm:
            return j, nm.group(1)
    return (len(lines) - 1 if end is None else end), None


class Converter:
    """Converts the Markdown of one chapter for one volume."""

    def __init__(self, smap: Map, highlight: bool = False):
        self.map = smap
        self.highlight = highlight     # highlight what is not formally proved (volume.yaml: highlight_unproved)
        self.nodes: list[str] = []     # the tags of the Node lines, in order
        # one row of the table of the Node lines for each: tag, kind, number, title, anchor, status, highlighted
        self.rows: list[tuple[str, str, str, str, str, str, bool]] = []

    def unproved(self, kind: str, status: str | None) -> bool:
        """A statement is highlighted when its kind is always open, or when it is a theorem-like kind and its node
        (if it has one) is not proved."""
        if not self.highlight:
            return False
        return kind in OPEN_KINDS or (kind in UNPROVED_KINDS and status != "proved")

    def resolve(self, dest: str, text: str) -> str:
        if dest.startswith("/") and not dest.startswith("//"):
            return f"[{text}]({SITE}{dest})"
        return f"[{text}]({dest})"

    def inline(self, s: str) -> str:
        """Links in one line of prose, outside code and mathematics."""
        keep: list[str] = []

        def hold(m: re.Match) -> str:
            keep.append(m.group(0))
            return f"\x00{len(keep) - 1}\x00"

        s = re.sub(r"`[^`\n]*`", hold, s)
        s = _MATH.sub(hold, s)
        s = _LINK.sub(lambda m: self.resolve(m[2], m[1]), s)
        while "\x00" in s:
            s = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m[1])], s)
        return s

    @staticmethod
    def status_text(status: str, warn: bool) -> str:
        return f"[{status}]{{.unproved latex-cmd=\"hbwarn\"}}" if warn else status

    def node_line(self, tag: str, rest: str | None, warn: bool = False) -> str:
        """The Node line as the book prints it: a link to the node, the Lean name, the computed status."""
        self.nodes.append(tag)
        parts = [f"Node: [{tag}]({node_url(tag)})"]
        if rest:
            parts.append(self.inline(rest))
        status = self.status_text(self.map.status(tag), warn)
        return f"[{' · '.join(parts)} (status: {status})]{{.node latex-cmd=\"hblean\"}}"

    def node_table(self) -> str:
        """The table of all Node lines of the volume, in the order of the book: tag, kind, number, title, status."""
        out = ["| Tag | Kind | Number | Title | Status |", "|:-------------|:-------|:-----|:-------------------|:-------|"]
        for tag, kind, num, title, lab, status, warn in self.rows:
            cells = [f"[{tag}]({node_url(tag)})", kind, f"[{num}](#{lab})" if num else "",
                     title or (self.map.nodes[tag].title if tag in self.map.nodes else ""),
                     self.status_text(status, warn)]
            out.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
        return "\n".join(out)

    def page(self, md: str, *, shift: int, prefix: str, numbering: str | None = None) -> str:
        """Convert a page. `shift` moves every heading down (## becomes ### for shift 1). Headings get the
        identifier `prefix-<anchor>`. With `numbering` ("3"), each ## heading gets a number 3.1, 3.2, and each
        bold statement head the number of its section and its place there: Definition 3.2.1."""
        out, fence = [], None
        sec = stmt = 0
        lines = md.split("\n")
        close = None     # the index of the last line in the open Div .unproved
        node = None      # (index of its Node line, kind, number, title, anchor, highlighted) of the last statement
        for i, ln in enumerate(lines):
            if close is not None and i > close:
                out.append("\n:::\n")
                close = None
            if _FENCE.match(ln):
                fence = _flip(fence, ln)
                out.append(ln)
                continue
            if fence:
                out.append(ln)
                continue
            if ln.strip() == NODE_TABLE:
                out.append(_TABLE_MARK)
                continue
            m = re.match(r"^(#{1,6}) +(.*?)\s*$", ln)
            if m:
                level = len(m.group(1))
                title = m.group(2)
                lab = label_id(prefix, anchor(title))
                if level > 2 and sec:   # a subsection: its anchor has the number of its section, so that each is unique
                    lab = label_id(prefix, str(sec), anchor(title))
                head = "#" * min(6, level + shift)
                if numbering and level == 2:
                    sec += 1
                    stmt = 0
                    out.append(f"{head} {self.inline(title)} {{#{lab} num=\"{numbering}.{sec}\"}}")
                else:
                    out.append(f"{head} {self.inline(title)} {{#{lab}}}")
                continue
            m = _STMT.match(ln)
            if m and numbering:
                kind, more, letter, name = m.group(1), m.group(2), m.group(3), m.group(4)
                if letter:   # Statement M keeps its letter and takes no number
                    num = letter
                    lab = label_id(prefix, "st", str(sec), anchor(letter))
                else:
                    stmt += 1
                    num = f"{numbering}.{sec}.{stmt}"
                    lab = label_id(prefix, "st", str(sec), str(stmt))
                rest = ln[m.end():]
                end, tag = _node_after(lines, i)
                warn = self.unproved(kind, self.map.status(tag) if tag else None)
                node = (end if tag else None, kind + more, num, name.strip()[1:-1], lab, warn)
                if warn:
                    out.append("\n::: {.unproved latex-env=\"hbunproved\"}\n")
                    close = end
                    head = f"[{kind}{more} {num}{self.inline(name)}.]{{.unproved latex-cmd=\"hbstwarn\"}}"
                else:
                    head = f"[{kind}{more} {num}{self.inline(name)}.]{{latex-cmd=\"hbsthead\"}}"
                    if not out or not out[-1].strip():   # a paragraph of its own: a little space above it
                        out.append("```{=latex}\n\\hbstskip\\hbnoindentnext\n```\n")
                out.append(f"[]{{#{lab}}}{head}{self.inline(rest)}")
                continue
            nm = NODE.match(ln)
            if nm:
                tag = nm.group(1)
                mine = node is not None and node[0] == i
                _, kind, num, title, lab, warn = node if mine else (None, "", "", "", "", False)
                out.append(self.node_line(tag, nm.group(2), warn))
                self.rows.append((tag, kind, num, self.inline(title), lab, self.map.status(tag), warn))
                continue
            lm = re.match(r"^\*?Lean:\*? (.*)$", ln)
            if lm:
                out.append(f"[Lean: {self.inline(lm.group(1))}]{{.node latex-cmd=\"hblean\"}}")
                continue
            out.append(self.inline(ln))
        if close is not None:
            out.append("\n:::\n")
        return "\n".join(out)
