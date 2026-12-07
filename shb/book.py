"""The volumes of the handbook and the Markdown of each.

A volume is content/<NN-slug>/. Its Markdown is the preface (if any), the volume intro.md (if any), then each
chapter: a # heading with the number of the chapter, a Draft mark when the chapter is not reviewed, the chapter
intro.md, its sections with numbered headings and statements, and the list of the papers that its sections cite.
A line <!-- shb:node-table --> in a chapter becomes the table of all Node lines of the volume: tag, kind, number,
title and status.

A part of the volume is a # heading with the class .part (in LaTeX the command hbpart) and its intro, before the
first of its chapters. The preface has a # heading with no number, and its statements take no number. An appendix
has the # heading "Appendix A. <title>" with no number attribute, and its sections and statements are numbered
A.1 and A.1.2.
"""

from __future__ import annotations

import re

from . import content
from .content import Chapter, Part, Volume
from .map import Map
from .md import _TABLE_MARK, Converter


class Book:
    def __init__(self, content_dir: str, map_dir: str, pin: str = ""):
        self.content = content_dir
        self.map = Map.load(map_dir)
        self.volumes = content.load(content_dir)
        self.map_commit = self.map.commit() or pin or "unknown"

    def volume(self, n: int) -> Volume:
        return next(v for v in self.volumes if v.number == n)

    def markdown(self, v: Volume) -> tuple[str, dict]:
        conv = Converter(self.map, highlight=v.highlight)
        out = []
        pre = f"v{v.number}"
        chapters = list(v.chapters)
        if chapters and chapters[0].preface:   # the preface comes before the introduction
            out.append(self._chapter(v, chapters.pop(0), conv))
        if v.intro.strip():
            out.append(f"# Introduction {{#{pre}-intro}}\n")
            out.append(conv.page(v.intro, shift=0, prefix=f"{pre}-intro"))
        started: set[int] = set()
        for ch in chapters:
            i = v.part_of(ch)
            if i is not None and i not in started:   # the heading of a part, before its first chapter
                started.add(i)
                out.append(self._part(v, i + 1, v.parts[i], conv))
            out.append(self._chapter(v, ch, conv))
        md = "\n\n".join(out)
        if _TABLE_MARK in md:   # the table of the Node lines, now that all of them are read
            md = md.replace(_TABLE_MARK, "\n" + conv.node_table() + "\n")
        stats = {"words": len(re.findall(r"\b\w+\b", md)), "nodes": len(conv.nodes),
                 "chapters": len(v.chapters), "drafts": sum(1 for c in v.chapters if c.draft)}
        return md, stats

    def _part(self, v: Volume, i: int, part: Part, conv: Converter) -> str:
        prefix = f"v{v.number}-part-{i}"
        out = [f"# {conv.inline(part.title)} {{#{prefix} .part}}\n"]
        if part.intro.strip():
            out.append(conv.page(part.intro, shift=0, prefix=prefix))
        return "\n\n".join(out)

    def _chapter(self, v: Volume, ch: Chapter, conv: Converter) -> str:
        n = None if ch.preface else ch.label
        if ch.preface:
            prefix = f"v{v.number}-preface"
            out = [f"# {conv.inline(ch.title)} {{#{prefix}}}\n"]
        elif ch.letter:
            prefix = f"v{v.number}-app-{ch.letter.lower()}"
            out = [f"# Appendix {ch.letter}. {conv.inline(ch.title)} {{#{prefix}}}\n"]
        else:
            prefix = f"v{v.number}-c{ch.num}"
            out = [f"# {conv.inline(ch.title)} {{#{prefix} num=\"{n}\"}}\n"]
        if ch.draft:
            out.append(draft_mark(ch.status))
        if ch.intro.strip():
            out.append(conv.page(ch.intro, shift=0, prefix=prefix))
        if ch.sections:
            out.append(conv.page(ch.text, shift=0, prefix=prefix, numbering=n))
        refs = self._references(ch)
        if refs:
            out.append(f"## References {{#{prefix}-references}}\n")
            out.append("\n".join(refs) + "\n")
        return "\n\n".join(out)

    def _references(self, ch: Chapter) -> list[str]:
        keys: list[str] = []
        for s in ch.sections:
            for k in s.fm.get("sources") or []:
                if str(k) not in keys:
                    keys.append(str(k))
        out = []
        for k in keys:
            p = self.map.papers.get(k)
            out.append(f"- **{k}**. {p.cite()}" if p else f"- **{k}**.")
        return out


def draft_mark(status: str) -> str:
    """The mark at the start of a chapter that is not reviewed: a box in the PDF (with DRAFT across the first
    page) and a box in the EPUB."""
    return (f"::: {{.draft latex-env=\"hbdraft\"}}\n**Draft.** The status of this chapter is {status}. "
            "No reviewer has signed it yet, and it can contain errors.\n:::\n")


def out_name(v: Volume, version: str) -> str:
    return f"singularity-handbook-{v.dirname}-{version}"
