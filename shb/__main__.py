"""shb: build The Singularity Handbook from content/ and the map of tamnd/singularity.

    python -m shb check   [--volume N|all]
    python -m shb number  [--write]
    python -m shb formal  [--volume N] [--write]
    python -m shb build   [--volume N|all] [--formats tex,pdf,epub] [--out build] [--cache DIR [--prune]]

Each command takes --map PATH (default ../singularity, or the environment variable SHB_MAP) and --content PATH
(default content/).
"""

from __future__ import annotations

import argparse
import datetime
import glob
import hashlib
import json
import os
import shutil
import sys

from .book import Book, out_name
from .paths import ROOT


def edition() -> dict:
    """The file EDITION: 'version 0.1.0' and 'singularity <commit>'."""
    out = {"version": "0.1.0", "singularity": ""}
    p = os.path.join(ROOT, "EDITION")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            k, _, v = line.strip().partition(" ")
            if k:
                out[k] = v.strip()
    return out


def load(args) -> Book:
    book = Book(os.path.abspath(args.content), os.path.abspath(args.map), edition().get("singularity", ""))
    m = book.map
    print(f"map {m.root}: {len(m.nodes)} nodes, {len(m.papers)} papers, "
          f"{'no records/lean.json' if m.records is None else f'{len(m.records)} Lean records'}; "
          f"{len(book.volumes)} volumes", file=sys.stderr)
    return book


def pick(book: Book, which: str):
    if which == "all":
        return list(book.volumes)
    nums = {int(x) for x in which.split(",")}
    out = [v for v in book.volumes if v.number in nums]
    missing = nums - {v.number for v in out}
    if missing:
        raise SystemExit(f"no volume {', '.join(map(str, sorted(missing)))} in {book.content}")
    return out


def cmd_check(args):
    from .check import check
    book = load(args)
    faults, warns = check(pick(book, args.volume), book.map, os.path.dirname(book.content))
    for w in warns:
        print(f"warning: {w}")
    for f in faults:
        print(f)
    print(f"{len(faults)} faults, {len(warns)} warnings", file=sys.stderr)
    return 1 if faults else 0


def cmd_number(args):
    from . import number
    book = load(args)
    number.run(book.volumes, args.write)
    return 0


def cmd_formal(args):
    from . import formal
    book = load(args)
    return 0 if all([formal.run(v, book.map, args.write) for v in pick(book, args.volume)]) else 1


def builder_hash() -> str:
    """A hash of the builder: the code of shb, the TeX style, the EPUB style and the Lua filter, and the
    versions of the tools that the environment names in SHB_TOOLS."""
    h = hashlib.sha256(os.environ.get("SHB_TOOLS", "").encode())
    for pat in ("shb/*.py", "tex/*", "filters/*", "pyproject.toml"):
        for f in sorted(glob.glob(os.path.join(ROOT, pat))):
            h.update(os.path.relpath(f, ROOT).encode())
            h.update(open(f, "rb").read())
    return h.hexdigest()


def volume_key(v, md: str, fmts: set[str], builder: str) -> str:
    """The cache key of a volume: everything its books depend on except the edition, the date and the map commit.
    Two builds with the same key give the same books up to those three stamps."""
    h = hashlib.sha256()
    for part in (builder, ",".join(sorted(fmts)), str(v.number), v.dirname, v.title, v.subtitle,
                 json.dumps(v.squares), md):
        h.update(part.encode())
        h.update(b"\0")
    return h.hexdigest()[:20]


def cmd_build(args):
    from . import epub, latex
    book = load(args)
    version = edition()["version"]
    date = args.date or datetime.date.today().isoformat()
    fmts = set(args.formats.split(","))
    os.makedirs(args.out, exist_ok=True)
    cache = args.cache if "tex" not in fmts else ""   # the cache keeps books, not TeX sources
    builder = builder_hash() if cache else ""
    used = set()
    report = {}
    for v in pick(book, args.volume):
        md, st = book.markdown(v)
        d = os.path.join(args.out, v.dirname)
        os.makedirs(d, exist_ok=True)
        name = out_name(v, version)
        info = dict(st)
        cdir = ""
        if cache:
            key = f"{v.dirname}-{volume_key(v, md, fmts, builder)}"
            cdir = os.path.join(cache, key)
            used.add(key)
            meta = os.path.join(cdir, "info.json")
            if os.path.exists(meta) and all(os.path.exists(os.path.join(cdir, f"main.{e}"))
                                            for e in ("pdf", "epub") if e in fmts):
                info = json.load(open(meta))
                info["cached"] = key
                for ext in ("pdf", "epub"):
                    if ext in fmts:
                        dst = os.path.join(args.out, f"{name}.{ext}")
                        shutil.copy(os.path.join(cdir, f"main.{ext}"), dst)
                        info[ext] = dst
                report[v.number] = info
                print(f"volume {v.number} {v.title}: unchanged, from the cache {key}", file=sys.stderr)
                continue
        if fmts & {"tex", "pdf"}:
            info.update(latex.build(book, v, md, d, version, date, pdf="pdf" in fmts))
        if "epub" in fmts:
            info.update(epub.build(book, v, md, d, version, date))
        for ext in ("pdf", "epub"):
            src = os.path.join(d, f"main.{ext}")
            if ext in fmts and os.path.exists(src):
                dst = os.path.join(args.out, f"{name}.{ext}")
                shutil.copy(src, dst)
                info[ext] = dst
        err = info.pop("error", None)
        report[v.number] = info
        print(f"volume {v.number} {v.title}: " + json.dumps(info), file=sys.stderr)
        if err:
            print(err, file=sys.stderr)
        if cdir and info.get("ok") is not False and info.get("epub_ok") is not False:
            os.makedirs(cdir, exist_ok=True)
            for ext in ("pdf", "epub"):
                if ext in fmts:
                    shutil.copy(os.path.join(d, f"main.{ext}"), cdir)
            json.dump({k: x for k, x in info.items() if k not in ("pdf", "epub")} | {"edition": version, "date": date},
                      open(os.path.join(cdir, "info.json"), "w"), indent=1)
    if cache and args.prune and os.path.isdir(cache):   # keep only the entries of this build
        for e in os.listdir(cache):
            if e not in used:
                shutil.rmtree(os.path.join(cache, e), ignore_errors=True)
    json.dump(report, open(os.path.join(args.out, "report.json"), "w"), indent=1)
    bad = [n for n, i in report.items() if i.get("ok") is False or i.get("epub_ok") is False]
    return 1 if bad else 0


def main(argv=None):
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--map", default=argparse.SUPPRESS,
                        help="the checkout of tamnd/singularity (default ../singularity or $SHB_MAP)")
    common.add_argument("--content", default=argparse.SUPPRESS, help="the content folder (default content/)")
    ap = argparse.ArgumentParser(prog="shb", parents=[common])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", parents=[common])
    c.add_argument("--volume", default="all")
    nb = sub.add_parser("number", parents=[common])
    nb.add_argument("--write", action="store_true")
    fo = sub.add_parser("formal", parents=[common], help="the table of formal proofs of Appendix D")
    fo.add_argument("--volume", default="10")
    fo.add_argument("--write", action="store_true")
    b = sub.add_parser("build", parents=[common])
    b.add_argument("--volume", default="all")
    b.add_argument("--formats", default="pdf,epub")
    b.add_argument("--out", default=os.path.join(ROOT, "build"))
    b.add_argument("--date", default="")
    b.add_argument("--cache", default="", help="a folder of books from earlier builds: a volume whose key is there is "
                   "copied, not built, and a volume that is built is stored there")
    b.add_argument("--prune", action="store_true", help="remove the entries of the cache that this build did not use")
    args = ap.parse_args(argv)
    if not hasattr(args, "map"):
        args.map = os.environ.get("SHB_MAP") or os.path.join(ROOT, "..", "singularity")
    if not hasattr(args, "content"):
        args.content = os.path.join(ROOT, "content")
    return {"check": cmd_check, "build": cmd_build, "number": cmd_number, "formal": cmd_formal}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main() or 0)
