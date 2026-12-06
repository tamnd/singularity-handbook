---
title: "Changing a pinned statement"
nodes: [SG00000006]
sources: [Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Changing a pinned statement

Section 1.4 defines the statement manifest and proves what its check guarantees. This section gives the procedure for a change of a pinned file, the list of pinned files at Release 0.10.33, and the limits of the check: which statements it does not see, and which parts of the rule no workflow enforces. All facts are about the tag `v0.10.33` of tamnd/singularity-lean and its main branch at commit `3312af9`.

### The procedure

The file `CONTRIBUTING.md` of the Lean repository says that a change to a file of `Singularity/Statements/` changes the meaning of the project, and that the same rule applies to each other file of `manifests/statements.sha256`. A pull request that changes such a file does these things.

1. It has the label `type/statement`.
2. It writes the new digest of each changed file into `manifests/statements.sha256`. The digest comes from `sha256sum` applied to the file, and the line has the form "digest, two spaces, path".
3. Its description gives the reason for the change.
4. If the changed file defines a notion that `comparator/Challenge.lean` states again, it changes the challenge in the same way, or the comparator fails (Example 1.5.8).
5. It updates the entry of the changed statement in `formalization.yaml`, and the handbook sections whose Lean lines name the statement (Section 13.6).

A change of a docstring alone changes the digest too (Example 1.4.4), so it needs step 2. Step 2 is checked by the command `sha256sum --check --strict manifests/statements.sha256` in the job "style, scan and hashes", on each pull request.

**Example 13.3.1 (the steps for one file).** Suppose a pull request corrects the docstring of `Singularity.General.G7` in `Singularity/General/Targets.lean`. Before the push the author runs

```sh
sha256sum Singularity/General/Targets.lean
```

and replaces the line of `Singularity/General/Targets.lean` in the manifest with the output. Then `sha256sum --check --strict manifests/statements.sha256` prints "OK" for each of the listed files. The diff of the pull request shows two changed files: the docstring and the manifest line. A reviewer who sees a changed manifest line knows that a pinned file changed, and reads the change of that file.

### The pinned files at Release 0.10.33

**Proposition 13.3.2 (the coverage of the manifest at Release 0.10.33).** At the tag `v0.10.33` the file `manifests/statements.sha256` lists 22 files.

1. The eight files of `Singularity/Statements/`: `Basic`, `Core`, `Embedded`, `Fundamental`, `LocalUniformization`, `Main`, `Principalization` and `PrincipalizationQP`.
2. Six files of `Singularity/Valuation/`: `T0Statements`, `T0OpenInDim`, `T6Statements`, `LocalUniformizationCells`, `TargetT` and `OpenCasePatchFund4`.
3. Eight files of `Singularity/General/`: `Targets`, `G7GroundField/Statements`, `G10Invariants/Statements`, `G4LayerI/Kernels`, `G4LayerI/Parts`, `G4LayerI/PartCount`, `G3Known/KnownInputs` and `G11Arcs/PthPower`.

Compared with Release 0.10.32 (Proposition 1.4.3), the files `G10Invariants/Statements`, `G4LayerI/PartCount`, `G3Known/KnownInputs` and `G11Arcs/PthPower` are new.

Status: a check of the file at the tags `v0.10.32` and `v0.10.33`. The list at the main branch, commit `3312af9`, is the same as at `v0.10.33`.

Lean: not in Lean. It is a fact about a file of the repository, not a Lean theorem.

So the situation of Example 1.4.5, a change of `Singularity.General.G11` that the manifest does not see, is closed at Release 0.10.33. The pin of the statement files of G3 and G11 came in tamnd/singularity-lean#1314.

### What the manifest does not see

The digest of a file covers its bytes and nothing else. A statement in a pinned file can use a definition from a file that is not pinned. Then a change of that definition changes the meaning of the pinned statement, and the digest stays the same.

**Proposition 13.3.3 (a pinned statement with an unpinned definition).** At the tag `v0.10.33` the statement `Singularity.General.G5` in the pinned file `Singularity/General/Targets.lean` is defined as `∀ p m : ℕ, p.Prime → RegularCenterPthRootStep.{u} p m`. The definition `Singularity.RegularCenterPthRootStep` is in `Singularity/Valuation/T7Tower.lean`, which the manifest does not list. So the check of the manifest does not detect a change of the meaning of G5 that is made in `T7Tower.lean`.

Status: a check of the files at the tag `v0.10.33`.

Lean: not in Lean. It is a fact about the files of the repository.

The other targets of `Targets.lean` use definitions from pinned files: `ResolutionInDim` is in `Statements/Main.lean`, `LocalUniformizationInDim` in `Statements/LocalUniformization.lean`, `LocalUniformizationAlgClosedInDim` in `Valuation/T6Statements.lean`, and `PatchInDim` in `Valuation/T0Statements.lean`. A reader who checks a statement must follow its definitions to the first file that is not pinned. One other check sees such a change, but only when the definition is stated again in the challenge: the comparator compares the body in the library with the body in `comparator/Challenge.lean` (Proposition 1.5.4). At the tag `comparator.json` lists one theorem of `Singularity.General`, namely `G0_of_G4_G7_G8`, and `comparator/Challenge.lean` does not mention G5 or `RegularCenterPthRootStep`. So no check of the repository sees a change of the meaning of `RegularCenterPthRootStep`. The build sees only whether the proofs that use it still check.

Some statement files of the general targets are not pinned at all. At the tag `v0.10.33` these files define propositions that the handbook names as targets or sub-targets, and the manifest does not list them.

| File | Statements |
|---|---|
| `G5DegreeP/ValuativeFoliation.lean` | `InsDescInDim` (G5.1), `ValFolInDim` (G5.2), `JacobsonDegreeP`, `SmoothQuotientInDim`, `MultiplicativeQuotientInDim` |
| `G10Invariants/Moh.lean` | `MohBoundInDim`, `MohBoundNotDvdInDim` (G10.8) |
| `G2Reductions/QuasiOrdinary.lean` | `IsQuasiOrdinary` |

On main after the release, the folder `G8Patching` adds `CodimTwo.lean` and `PatchStep.lean`, which define further notions, and the manifest does not list them either. The list of pinned files in `CONTRIBUTING.md` does not name these files, and it does not name `G10Invariants/Statements.lean`, which the manifest does list.

### What no workflow enforces

The manifest check enforces step 2 of the procedure. The other steps rest on the authors and on the reviewer.

1. No workflow checks that a pull request that changes a pinned file has the label `type/statement`.
2. The file `.github/CODEOWNERS` names one owner for all files. So GitHub does not require a second reviewer for a change of a statement. The volume outline asks that a statement change needs a second reviewer "by construction". At the tag this is a rule of conduct, not a check.
3. No workflow checks that the reason in the description is there.

These gaps do not weaken Proposition 1.4.2: a passing check still shows that each listed file has the content of its last manifest line. They weaken only the link from a manifest change to a human reading of the change.

### Exercises

1. A pull request changes `Singularity/Statements/Main.lean` and does not change the manifest. Which job fails, and with which message of `sha256sum`?
2. Find a second statement of `Targets.lean` or of a pinned file of `Singularity/General/` whose definition goes through a file that is not pinned, or show that G5 is the only one at the tag.
3. Suppose a pull request changes `InsDescInDim` so that it drops the condition that the descent model contains $B \cap M'$. Which checks of Sections 13.2 to 13.4 fail? What should the reviewer of Section 13.5 ask?
4. Write the lines that `manifests/statements.sha256` would need to pin the files of the table. What else must change in `CONTRIBUTING.md`?

### Status

- Proposition 13.3.2 is a check of the manifest at the tags `v0.10.32` and `v0.10.33`.
- Proposition 13.3.3 and the table of unpinned files are checks of the sources at the tag `v0.10.33`.
- The pin of `T7Tower.lean`, `G5DegreeP/ValuativeFoliation.lean`, `G10Invariants/Moh.lean` and `G2Reductions/QuasiOrdinary.lean` is open work of G1.4.
- An enforced second review of a statement change is open work of G1.4.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. The manifest pins no file of Mathlib, because `lake-manifest.json` pins all of Mathlib to one commit.

This section treats item A.3 of Appendix A in the volume outline (project note 23), in its part on the hashed statement layer. The outline lists `Singularity.General.G1` to `G11` as top statements. At the tag `v0.10.33` the Lean repository has statements of G0, G3, G4, G5, G7, G8, G10 and G11, and none of G1, G2, G6 or G9. The review records of the statements are in Section 13.5.
