---
title: "Running the axiom checks and the independent checkers"
nodes: [SG00000006]
sources: [Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Running the axiom checks and the independent checkers

Section 1.5 states what the scan, the axiom record, the independent checkers and the comparator guarantee. This section gives the commands, in the order in which a reader runs them after the build of Section 13.2, and the state of the weekly runs at Release 0.10.33. All facts are about the tag `v0.10.33` of tamnd/singularity-lean (commit `85d0e06`) and its workflow `trust`.

### The order of the checks

The checks form a chain. Each one assumes less than the one before it.

| Check | Command | What it uses | Where it runs |
|---|---|---|---|
| scan | `sh scripts/scan.sh` | the source text | job "style, scan and hashes", each pull request |
| axiom record | `Export.lean`, then `axioms.py` | the elaborated terms | job "lake build and the axioms", each pull request and push to `main` |
| `leanchecker --fresh` | `lake env leanchecker --fresh Singularity` | the kernel of Lean, in a fresh environment | workflow `trust`, weekly |
| `lean4lean` | `lean4lean` on each module | a second kernel, written in Lean | workflow `trust`, weekly |
| `nanoda` | `leanexport`, then `nanoda_bin` | a second kernel, written in Rust | workflow `trust`, weekly |
| comparator | `lake comparator --paranoid` | the challenge, a sandbox and several checkers | workflow `trust`, weekly |

The workflow `trust` runs each Monday at 03:17 UTC, and it can also be started by hand. It has the four checks of the table for the package `Singularity`, and `leanchecker`, `nanoda` and the comparator for the package `SingularityBase`.

### The commands

The scan and the axiom record are steps 4 and 5 of Section 13.2. The other checks run in the clone of the tag, after `lake build`.

Step 1. The kernel replay. It replays each declaration of the package and of its imports, Mathlib included, in the kernel of Lean, starting from an empty environment.

```sh
lake env leanchecker --fresh Singularity
```

It finds an environment that a tactic or a metaprogram has changed. It uses the same kernel as the build, so it is not an independent check of the kernel.

Step 2. The second kernel in Lean. Build `lean4lean` (digama0/lean4lean) at commit `b3ad4b39d945`, the commit that the workflow pins for the toolchain `v4.35.0`, and run it on each module of the package.

```sh
mods=$( (echo Singularity; find Singularity -name '*.lean' | sed 's/\.lean$//; s#/#.#g') | sort)
for m in $mods; do lake env path/to/lean4lean "$m"; done
```

It checks the declarations of each module and takes the imports as correct, so it does not check Mathlib again.

Step 3. The second kernel in Rust. Build `nanoda` (ammkrn/nanoda_lib) at commit `0da9f98feadd` with `cargo build --release --locked`. Export the package with all the declarations that it uses, Mathlib included, and check the export. The commands are for `bash`.

```sh
lake env lean --run scripts/Decls.lean Singularity > decls.txt
mapfile -t decls < decls.txt
lake env leanexport Singularity -- "${decls[@]}" > export.ndjson
```

The workflow then runs `nanoda_bin` with a configuration file that names the export, permits the three axioms of Definition 1.5.1, and makes any other axiom a hard error.

Step 4. The comparator. It needs `bubblewrap` and unprivileged user namespaces. The workflow installs only `elan` and `bubblewrap` for this job, so `lake comparator` comes with the toolchain.

```sh
lake exe cache get
lake comparator --paranoid
```

It reads `comparator.json`, builds `Challenge` and `Singularity` again inside the sandbox, and compares each of the 353 listed theorems with its statement in `comparator/Challenge.lean` (Definition 1.5.3).

**Proposition 13.4.1 (what a full pass adds to the build).** Assume steps 1 to 5 of Section 13.2 and the four commands above pass at the tag `v0.10.33`. Then parts 1 and 3 of Proposition 13.2.1 hold relative to the soundness of each one of the kernels of Lean, `lean4lean` and `nanoda`, and not only of the kernel of Lean. For each of the 353 theorems of `comparator.json`, its type is also the type written in `comparator/Challenge.lean`, read with the definitions written there (Proposition 1.5.4).

Status: a description of the checks, from the workflow `trust` at the tag. The weakening "relative to each one of the kernels" is exact for `nanoda`, which checks the whole export. For `lean4lean` it holds for the declarations of `Singularity` only, because `lean4lean` takes the imports as correct.

Lean: not in Lean. It is a statement about the checkers, not a Lean theorem.

The three kernels are not independent in design. `lean4lean` follows the design of the kernel of Lean, and Section 1.5, Exercise 4, asks for a fault that two checkers could share. What the chain buys is independence of code: a bug in the C++ code of one kernel is unlikely to be repeated in Lean code and in Rust code.

### The state at Release 0.10.33

The weekly run on the commit of the tag is run 47657041195 of tamnd/singularity-lean, started on 2026-12-06. At the time of writing three jobs of this run had passed: `leanchecker --fresh SingularityBase`, `nanoda` on the export of `SingularityBase`, and the comparator on `SingularityBase`. The four jobs for `Singularity` were still running.

The two weekly runs before it failed. The run of 2026-11-30 (commit `fa28e5f`) is described in Section 1.5: `leanchecker` and `nanoda` passed for both packages and the comparator passed for the base package, but the job of `lean4lean` failed in its check step and the comparator for `Singularity` failed in its compare step. The run of 2026-11-28 (commit `1c77989`) also failed.

So at the time of writing no weekly run has a full pass that this section can cite. A Lean line of the volume rests on the build and the axiom record of Section 13.2. It rests on `leanchecker` and `nanoda` only for the commits where those jobs passed. It rests on the comparator only for the base package. The Lean lines do not repeat this; this section is the place where it is said.

**Example 13.4.2 (reading a failed job).** The comparator job for `Singularity` on 2026-11-30 failed in the step "compare". A failed compare step can mean three different things: a theorem of the list has a type that differs from the challenge, a theorem uses an axiom outside the list, or the comparator itself failed, for example in the sandbox or by a timeout. Only the log tells which. Until the log is read and the cause is recorded, the reader may not conclude that the comparator found a false statement, and may not conclude that the statements agree.

### Exercises

1. Explain why the scan runs before the axiom record, although the record catches each case that the scan catches.
2. `lean4lean` takes the imports of each module as correct. Show that the loop over all modules still checks each declaration of `Singularity` once. Which declarations does it never check?
3. The configuration of `nanoda` has `"unpermitted_axiom_hard_error": true`. Give a declaration that would pass `axioms.py` but fail here, or show that there is none.
4. Write a short procedure that a reader can follow to turn a weekly run into a record: which run, which commit, which jobs, which result. Where in this volume should the record go?

### Status

- Proposition 13.4.1 is a description of the checks at the tag `v0.10.33`, relative to the soundness of the checkers.
- A full pass of the workflow `trust` on a release is open. At the time of writing, the run on `v0.10.33` had passed three jobs for `SingularityBase`, and four jobs for `Singularity` were still running.
- The cause of the failures of `lean4lean` and of the comparator for `Singularity` on 2026-11-30 is not recorded in this volume.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. `leanchecker --fresh` and `nanoda` check the declarations of Mathlib that the package uses; `lean4lean` does not.

This section treats items A.5 to A.7 of Appendix A in the volume outline (project note 23). The outline names a per-theorem report `records/axioms.json` with a weekly diff. At the tag there is no such file: the per-declaration axioms are in `records/lean.json`, which the workflow `build` writes as an artifact and does not commit, and no workflow compares two records. The outline also names a weekly replay on server3 or server4 in a folder of its own; the weekly replay of the repository runs on hosted runners of GitHub.
