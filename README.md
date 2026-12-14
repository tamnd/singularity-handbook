# The Singularity Handbook

> [!NOTE]
> Volume 10 follows the route of an anonymous Lean proof of resolution of singularities in positive and mixed characteristic, which Bhargav Bhatt and János Kollár posted at https://www.math.ias.edu/~bhatt/resolutions/ in December 2026. We did not write that proof, and we thank its author. [NOTICE.md](NOTICE.md) says what we took from it, how the volume credits it, and what our licences cover.

This is a set of books about resolution of singularities, written by people who are learning the subject in depth and want to leave a clear path behind them. It starts with curves and ends at the open problem in characteristic $p > 0$. It is meant for graduate students and working mathematicians, and it comes as PDF and EPUB.

## What the books cover

Resolution of singularities says that every algebraic variety can be replaced by a smooth one without changing the part that was already smooth. Hironaka proved it in characteristic 0 in 1964. In characteristic $p > 0$ it was known in dimension at most 3, and dimension 4 and higher has been open for a long time.

The first eight volumes retell the known theory, following the published proofs. Volume 9 describes the open problem and the work on it. Volume 10 develops a complete route to resolution in positive characteristic, and its Lean counterpart is being built in [singularity-lean](https://github.com/tamnd/singularity-lean).

| | Volume |
|---|---|
| 0 | Guide |
| 1 | Commutative algebra for resolution |
| 2 | Resolution in characteristic 0 |
| 3 | Valuations |
| 4 | Curves and surfaces in every characteristic |
| 5 | Local uniformization |
| 6 | Threefolds in positive characteristic |
| 7 | Invariants in positive characteristic |
| 8 | Alterations |
| 9 | The open problem |
| 10 | Resolution of singularities in positive characteristic |

The books are on the [releases page](https://github.com/tamnd/singularity-handbook/releases).

## What the books claim, and what they do not

We try hard not to claim more than we know. Every statement that has a formal counterpart carries a line under it with its node on the [map](https://singularity.tamnd.com) and its Lean name, and the builder fills in the status of that node from the records of the Lean build: proved, stated, open or planned. Nobody types a status by hand. In Volume 10, statements that are not yet formally proved are highlighted in amber, and the highlight goes away by itself once the Lean proof lands.

So when you read Volume 10, you can see at every step whether you are reading something checked by a computer, something we believe and have written out on paper, or something still open. The open case is not proved by this project yet, and the books do not say otherwise.

## How the books are made

A volume is a folder of Markdown under `content/`, one file for each section. The builder `shb` checks the sources against the map, numbers the statements, and turns everything into PDF through pandoc and LaTeX, and into EPUB 3 with MathML. Each section has a status, `drafted`, `checked` or `reviewed`, and a chapter that has not been reviewed by a person carries a Draft mark.

A volume gets a release once all its chapters are reviewed. Volumes 9 and 10 are exceptions: they are research reports, and they get a release at each milestone of the project.

The full description of the source format is in [docs/format.md](docs/format.md).

## Building

You need Python 3.11 or later, [pandoc](https://pandoc.org) 3.8 or later, and [Tectonic](https://tectonic-typesetting.github.io). Put a checkout of [tamnd/singularity](https://github.com/tamnd/singularity), the map, next to this repository at `../singularity`, or pass its path with `--map PATH` or the environment variable `SHB_MAP`.

```sh
pip install .
python scripts/style.py
python -m shb check
python -m shb number --write
python -m shb build --volume 0,9 --formats pdf,epub
python -m unittest discover -s tests
```

The books land in `build/`. The edition number is the first line of `EDITION`, and the second line names the commit of the map that the edition describes.

## Licence

The text is under [CC BY 4.0](LICENSE-CONTENT). The builder, the filter and the style files are under the [MIT licence](LICENSE). Neither covers the work we credit in [NOTICE.md](NOTICE.md).

If you find a mistake, please [open an issue](https://github.com/tamnd/singularity-handbook/issues). [CONTRIBUTING.md](CONTRIBUTING.md) explains how to send a change.
