---
title: "Rebuilding a release"
nodes: [SG00000006]
sources: [Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Rebuilding a release

A Lean line of the form "Lean: `N` (Release 0.10.33)" asks the reader to trust a build. This section says how to repeat that build from the tag, what each step establishes, and what the reader must still trust after all steps pass. The checks of the axioms and the independent checkers are in Section 13.4. All facts are about Release 0.10.33 of tamnd/singularity-lean (tag `v0.10.33`, commit `85d0e06`, 2026-12-06).

### What a release fixes

A release is a tag of the Lean repository, together with a section of its file `CHANGELOG.md`. The tag fixes the source files. Three further files fix everything that the build reads from outside.

1. `lean-toolchain` contains `leanprover/lean4:v4.35.0`. The tool `elan` reads it and installs this version of Lean, with its kernel and its compiler.
2. `lake-manifest.json` pins Mathlib to commit `56a005855ea1` (the tag `v4.35.0` of Mathlib) and pins each dependency of Mathlib to one commit. The file is in the repository, and Lake reads it.
3. `manifests/base.yaml` pins the characteristic 0 base, resolutionorg/hironaka, to commit `044d89c94558`, with Lean `v4.35.0` and Mathlib `v4.35.0`. Only the second package in `base/` (`SingularityBase`) depends on it. The main package `Singularity` does not.

So two clones of the same tag build the same declarations from the same sources. The file `lakefile.toml` names two libraries: `Singularity`, the default target, and `Challenge`, the challenge of the comparator in `comparator/Challenge.lean`. `Singularity` does not import `Challenge`.

### The layout of the repository

At the tag the top folders are these.

| Folder or file | Content |
|---|---|
| `Singularity/` | the main tree; `Singularity.lean` imports each module of it |
| `Singularity/Statements/` | the statement layer: `ResolutionInDim` and the other main statements (Section 1.3) |
| `Singularity/General/` | the general targets: `Targets.lean` and the folders `G2Reductions`, `G3Known`, `G4LayerI`, `G5DegreeP`, `G7GroundField`, `G10Invariants` and `G11Arcs` |
| `base/` | the package `SingularityBase`, the characteristic 0 case from resolutionorg/hironaka |
| `comparator/`, `comparator.json` | the challenge and the list of theorems for the comparator (Section 1.5) |
| `manifests/` | `statements.sha256` (Section 1.4) and `base.yaml` |
| `formalization.yaml` | the status file (Section 1.6) |
| `reviews/` | the review records (Section 13.5) |
| `scripts/` | `scan.sh`, `axioms.py`, `Export.lean`, `Decls.lean`, `layout.py` and `style.py` |

The file `docs/layout.md` gives four rules for the tree. Each file starts with a copyright header, then its imports, then a module docstring. Each folder two levels below `Singularity` has a root file that imports it. `Singularity.lean` imports everything. A move of files is a pull request of its own that changes no declaration name and no proof. The script `scripts/layout.py` checks the first three rules. The table of folders in `docs/layout.md` does not list `Singularity/General` at the tag.

There is no folder for the targets G1, G6, G8 and G9 at the tag, and no Lean statement of G1, G2, G6 or G9. The folder `G8Patching` is on main after the release. Section 1.2 lists the named targets that `Targets.lean` defines.

### The steps

The procedure needs `git`, `curl`, Python 3 and a machine with enough memory for Mathlib. The workflow `build` of the repository adds up to 16 GB of swap space to a hosted runner before it builds, because the build and the export use more memory than the runner has.

Step 1. Clone and check out the tag.

```sh
git clone https://github.com/tamnd/singularity-lean
cd singularity-lean
git checkout v0.10.33
```

Step 2. Install `elan` with no default toolchain. In the folder of the clone, `elan` then installs the version of `lean-toolchain`.

```sh
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o elan-init.sh
sh elan-init.sh -y --default-toolchain none
```

Step 3. Get the compiled Mathlib and build the main tree.

```sh
lake exe cache get
lake build
git diff --exit-code -- lake-manifest.json
```

The last command checks that the build did not change the pins.

Step 4. Run the fast checks of the job "style, scan and hashes".

```sh
sh scripts/scan.sh
python3 scripts/layout.py
sha256sum --check --strict manifests/statements.sha256
```

Step 5. Write the record of the build and check its axioms. The folder `records/` is not in the repository, so make it first.

```sh
mkdir -p records
lake env lean --run scripts/Export.lean "$(git rev-parse HEAD)" v4.35.0 "$(date -u +%Y-%m-%d)" > records/lean.json
python3 scripts/axioms.py records/lean.json
```

Step 6. For the characteristic 0 case, build the base package. It has about 630 files in the import closure that it uses, so the first build takes a long time.

```sh
cd base
lake exe cache get
lake build SingularityBase
```

**Proposition 13.2.1 (what the steps establish).** Assume steps 1 to 5 pass at the tag `v0.10.33`. Then the following hold, relative to the soundness of the kernel and the elaborator of Lean `v4.35.0` and to the correctness of the compiled Mathlib files that step 3 downloads.

1. Each declaration of the main tree at the tag is accepted by the kernel of Lean.
2. No line of a file of the main tree contains `sorry`, `admit`, a declaration `axiom`, `native_decide`, `implemented_by` or `@[extern]`, except lines that start with a comment mark (the scan).
3. Each declaration of the main tree depends only on the permitted axioms of Definition 1.5.1 (the record and `axioms.py`).
4. Each file of `manifests/statements.sha256` has the content for which its digest was last written (Proposition 1.4.2).

Status: a description of the checks, from the scripts at the tag. Parts 1 and 3 are Proposition 1.5.2 for the commit of the tag. Part 4 is Proposition 1.4.2.

Lean: not in Lean. It is a statement about the build, not a Lean theorem.

*Proof.* Part 1 is the meaning of a passing `lake build`: Lake elaborates each module that `Singularity.lean` imports, and the kernel checks each declaration. Part 2 is the content of `scripts/scan.sh`, which searches the files of `Singularity` and of `base/SingularityBase` for these words. It skips the folder `Singularity/WIP`, which `Singularity.lean` does not import, and the lines that start with `--`, `/-` or `*`. Part 3 is the content of `scripts/axioms.py`, which fails if a declaration of the record has an axiom outside the set `STANDARD` = {`propext`, `Classical.choice`, `Quot.sound`}. Part 4 is Proposition 1.4.2. $\square$

The download in step 3 can be avoided. Without `lake exe cache get`, the command `lake build` compiles Mathlib from its sources at the pinned commit. This takes much longer, and it removes the trust in the cache. The checker `leanchecker --fresh` of Section 13.4 replays the declarations of Mathlib in the kernel too, so it also checks the downloaded files.

### What must still be trusted

After all steps pass, these things remain.

1. The kernel of Lean `v4.35.0`. Section 13.4 reduces this trust with checkers that are second implementations: `lean4lean` and `nanoda`.
2. The meaning of the Mathlib definitions that the statements use. The statement layer uses `AlgebraicGeometry.Scheme`, `IsProper`, `topologicalKrullDim`, the stalks of a scheme, `CharP` and `IsRegularLocalRing` from Mathlib. The checks above say nothing about whether these definitions mean what a geometer means. Section 13.5 treats this question.
3. The faithfulness of the project-local definitions: `regularLocus`, `IsRegularScheme`, `IsResolution` and `IsVariety` in `Singularity/Statements/Basic.lean`, and the statements of the general targets. Section 1.3 proves the faithfulness of `ResolutionInDim` on paper, and Section 13.5 gives the procedure for the other statements.
4. The cited theorems. They are hypotheses in Lean (Proposition 13.1.2), so the build does not use them, but a conditional theorem says nothing about G0 unless they hold.
5. The metatheory: that a clean Lean theorem is a theorem of ZFC with enough inaccessible cardinals (Section 1.5).

**Example 13.2.2 (reading the record of one theorem).** After step 5 the file `records/lean.json` has a key `decls`. For each declaration it gives the kind, the file, the line, the type and the list of axioms. For example the entry of `Singularity.General.G10Invariants.mohBoundInDim_holds` gives the file `Singularity/General/G10Invariants/Moh.lean` and the line 63. Its list of axioms must be a subset of the three permitted axioms, or step 5 fails. The command

```sh
python3 -c 'import json; print(json.load(open("records/lean.json"))["decls"]["Singularity.General.G10Invariants.mohBoundInDim_holds"]["axioms"])'
```

prints that list. A reader can check each Lean line of form 1 of Definition 13.1.1 against the record in the same way.

### The state of the build of Release 0.10.33

The workflow `build` runs on each pull request and on each push to `main`. It runs steps 3 and 5 and uploads the record as the artifact `lean-record`. It does not run on tags. For Release 0.10.33 two runs are relevant. The run on the push of the release commit `85d0e06` to `main` was cancelled. The run on the release pull request (tamnd/singularity-lean#1328, run 47656987832) passed. It built the commit `a29062b`, the merge of the head of the pull request into `7a65cdc`, which is the parent of `85d0e06`. The squash merge `85d0e06` applies the change of the same pull request to the same parent, so this run built the tree of the tag, given that the merge had no conflict. The job "style, scan and hashes" also passed on that pull request. So steps 3 to 5 have a recorded pass for the release, and the record of that run is its artifact `lean-record`. A reader who does not want to trust the runners of GitHub runs the steps above.

### Exercises

1. Explain why `git diff --exit-code -- lake-manifest.json` after `lake build` is a check of the pins. What would a non-empty diff mean?
2. The scan excludes `Singularity/WIP`. Show that a `sorry` in a file of `Singularity/WIP` cannot affect any declaration of the main tree, given rule 3 of `docs/layout.md`. What would break this argument?
3. Which steps of the procedure would fail if a pull request added `axiom foo : False` to a file of the main tree? Which steps would fail if it added it to a file that no module imports?
4. Step 6 builds the base package. Find in `base/` the theorem that gives `ResolutionInDim 0 n`, and say which theorem of the main tree it needs for reduced varieties that are not integral.

### Status

- Proposition 13.2.1 is a description of the checks at the tag `v0.10.33`, relative to the soundness of the toolchain.
- The procedure is the one of `README.md` and of the workflows `build` and `check` at the tag. It has not been run for this section.
- The build and the axiom record passed on the release pull request, on the merge commit `a29062b`, whose tree is the tree of the tag if the merge had no conflict. The run on the push of the tag commit was cancelled.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0, commit `56a005855ea1`. The pin is in `lake-manifest.json`.

The pins answer risk R1 of project note 10 (the dependencies of the build were not locked); see Section 1.4. This section treats items A.8 and A.9 of Appendix A in the volume outline (project note 23). The outline asks also for an import DAG check, a file size limit, a duplication detector and a script `samedecls.py` that shows that a move changes no theorem. None of these is in the repository at the tag.
