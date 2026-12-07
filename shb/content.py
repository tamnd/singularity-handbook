"""The content of the handbook: content/<NN-volume>/<NN-chapter>/ with an optional intro.md and one file
NN-<slug>.md per section.

A volume folder has a volume.yaml with title, subtitle and number, and optionally highlight_unproved: true (the
book highlights each statement that is not formally proved) and parts. A section file has YAML front matter
(title, nodes, sources, status, drafted_by, reviewed_by), and its text starts with a ## heading.

Three kinds of chapter folder have their own rules:
- 00-preface/ is the preface: its heading is its title with no number, and its statements take no number;
- <L>-<slug>/, with a capital letter L, is an appendix: it comes after the numbered chapters, its heading is
  "Appendix L. <title>", and its sections and statements are numbered L.1 and L.1.2;
- every other folder NN-<slug>/ is chapter NN.

The list parts in volume.yaml groups the chapters into parts. Each part has a title, the chapters it holds
(numbers, or letters for appendices) and optionally intro, a Markdown file of the volume folder:

    parts:
      - title: Part I. The problem
        chapters: [1, 2]
        intro: part-1.md

The book puts the heading of a part (and its intro) before the first of its chapters.
"""

from __future__ import annotations

import glob
import os
import re
from dataclasses import dataclass, field

import yaml

STATUSES = ("drafted", "checked", "reviewed")


def read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def front(text: str) -> tuple[dict, str]:
    """Split a Markdown file into its YAML front matter and its body."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end > 0:
            return yaml.safe_load(text[4:end]) or {}, text[end + 5:]
    return {}, text


_SLUG = re.compile(r"[^a-z0-9 -]")


def anchor(heading: str) -> str:
    """The anchor of a heading: lower case, spaces become hyphens, other punctuation goes."""
    s = _SLUG.sub("", heading.strip().lower())
    return re.sub(r" +", "-", s).strip("-")


@dataclass
class Section:
    path: str
    fm: dict
    body: str

    @property
    def status(self) -> str:
        return str(self.fm.get("status") or "drafted")

    @property
    def title(self) -> str:
        return str(self.fm.get("title") or "")


@dataclass
class Chapter:
    num: int          # the NN of the folder (0 for an appendix)
    slug: str
    dir: str
    title: str
    intro: str        # intro.md without its # title line
    sections: list[Section] = field(default_factory=list)
    letter: str = ""  # the letter of an appendix

    @property
    def label(self) -> str:
        """The number of the chapter in the book: 3, or A for an appendix."""
        return self.letter or str(self.num)

    @property
    def preface(self) -> bool:
        return self.num == 0 and self.slug == "preface" and not self.letter

    @property
    def status(self) -> str:
        """The lowest status of its sections. A chapter with no sections is a draft."""
        if not self.sections:
            return "drafted"
        rank = min(STATUSES.index(s.status) if s.status in STATUSES else 0 for s in self.sections)
        return STATUSES[rank]

    @property
    def draft(self) -> bool:
        return self.status != "reviewed"

    @property
    def text(self) -> str:
        return "\n\n".join(s.body.strip("\n") for s in self.sections)


@dataclass
class Part:
    title: str
    chapters: list[str]   # the labels of its chapters: "1", "2", "A"
    intro: str = ""       # the text of its intro file, without its # title line
    intro_path: str = ""


@dataclass
class Volume:
    number: int
    dirname: str      # 00-guide
    dir: str
    title: str
    subtitle: str
    intro: str
    chapters: list[Chapter] = field(default_factory=list)
    highlight: bool = False   # highlight_unproved in volume.yaml
    parts: list[Part] = field(default_factory=list)

    def part_of(self, ch: Chapter) -> int | None:
        """The index of the part that holds the chapter, if any."""
        return next((i for i, p in enumerate(self.parts) if ch.label in p.chapters), None)

    @property
    def slug(self) -> str:
        return self.dirname[3:]

    @property
    def squares(self) -> list[float]:
        """The cover: one square per chapter, filled by its status."""
        fill = {"drafted": 0.25, "checked": 0.6, "reviewed": 1.0}
        return [fill.get(c.status, 0.0) for c in self.chapters]


def _intro(path: str) -> tuple[str, str]:
    """The title (its # line) and the rest of an intro.md."""
    if not os.path.exists(path):
        return "", ""
    _, body = front(read(path))
    lines = body.lstrip("\n").split("\n")
    if lines and lines[0].startswith("# "):
        return lines[0][2:].strip(), "\n".join(lines[1:]).strip("\n")
    return "", body.strip("\n")


def load_volume(d: str) -> Volume:
    vy = os.path.join(d, "volume.yaml")
    v = (yaml.safe_load(read(vy)) or {}) if os.path.exists(vy) else {}
    base = os.path.basename(d)
    _, vintro = _intro(os.path.join(d, "intro.md"))
    vol = Volume(int(v.get("number", base[:2])), base, d, str(v.get("title") or base[3:].title()),
                 str(v.get("subtitle") or ""), vintro, highlight=bool(v.get("highlight_unproved")))
    for p in v.get("parts") or []:
        ip = os.path.join(d, str(p["intro"])) if p.get("intro") else ""
        vol.parts.append(Part(str(p.get("title") or ""), [str(c) for c in p.get("chapters") or []],
                              _intro(ip)[1] if ip else "", ip))
    # the numbered chapters, then the appendices A-, B-, ...
    dirs = sorted(glob.glob(os.path.join(d, "[0-9][0-9]-*"))) + sorted(glob.glob(os.path.join(d, "[A-Z]-*")))
    for cdir in dirs:
        if not os.path.isdir(cdir):
            continue
        cbase = os.path.basename(cdir)
        letter = cbase[0] if cbase[0].isalpha() else ""
        slug = cbase[2:] if letter else cbase[3:]
        title, intro = _intro(os.path.join(cdir, "intro.md"))
        secs = []
        # Section files are numbered 01- to 99-, then 100- and up: sort by the number, not by the name.
        for sp in sorted(glob.glob(os.path.join(cdir, "[0-9]*-*.md")),
                         key=lambda p: int(os.path.basename(p).split("-")[0])):
            fm, body = front(read(sp))
            secs.append(Section(sp, fm, body))
        if not secs and not intro and not title:   # a chapter of the plan with nothing written yet
            continue
        if not title:
            title = slug.replace("-", " ").capitalize()
        vol.chapters.append(Chapter(0 if letter else int(cbase[:2]), slug, cdir, title, intro, secs, letter))
    return vol


def load(content: str) -> list[Volume]:
    out = []
    for d in sorted(glob.glob(os.path.join(content, "[0-9][0-9]-*"))):
        if os.path.isdir(d):
            out.append(load_volume(d))
    return sorted(out, key=lambda v: v.number)
