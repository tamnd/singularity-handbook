---
title: "The statement hash manifest"
nodes: [SG00000006]
sources: [Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The statement hash manifest

Section 1.3 proves that `ResolutionInDim` is faithful. That proof is about one version of one file. This section says how the project keeps the proof valid when the files change. The tool is a list of hashes of the statement files, checked on each pull request. The section states what the check guarantees in mathematical terms, and which statements it covers. Chapter 13, Section 13.3, gives the procedure. All facts in this section are about Release 0.10.32 of tamnd/singularity-lean, which is also the state of its main branch at the time of writing.

### The manifest

**Definition 1.4.1 (the statement manifest).** The file `manifests/statements.sha256` of the Lean repository is a list of pairs (hash, path). The hash is the SHA-256 digest of the bytes of the file at the path. The check of the manifest is the command `sha256sum --check --strict manifests/statements.sha256`. It passes if each listed file exists and has the listed digest. The CI job "style, scan and hashes" runs it on each pull request.

Status: a definition.

In Release 0.10.32 the manifest lists 18 files.

1. Eight files in `Singularity/Statements/`: `Basic`, `Core`, `Embedded`, `Fundamental`, `LocalUniformization`, `Main`, `Principalization` and `PrincipalizationQP`.
2. Six files in `Singularity/Valuation/`: `T0Statements`, `T0OpenInDim`, `T6Statements`, `LocalUniformizationCells`, `TargetT` and `OpenCasePatchFund4`.
3. Four files in `Singularity/General/`: `Targets`, `G7GroundField/Statements`, `G4LayerI/Kernels` and `G4LayerI/Parts`.

The first eight came first. The files of part 2 and `Targets.lean` were added by tamnd/singularity-lean#1265 (G1.4-2, Release 0.10.31). The other three came with the files themselves, in tamnd/singularity-lean#1276 and #1297 (Release 0.10.32).

**Proposition 1.4.2 (what the check guarantees).** Assume the check of the manifest passes at a commit $c$, and let $F$ be a listed file. Then the content of $F$ at $c$ is the content for which its digest was last written into the manifest. In particular, a commit that changes $F$ and passes the check also changes the line of $F$ in the manifest.

Lean: no Lean form. The check is `sha256sum --check --strict manifests/statements.sha256`.

Status: proved here, given the collision resistance of SHA-256. Collision resistance is a standard cryptographic assumption and has no proof.

*Proof.* The check computes the digest of $F$ at $c$ and compares it with the listed digest. If the contents differ and the digests agree, we have a collision. $\square$

The guarantee is about change, and not about truth. A pull request that changes a statement must also change the manifest, and the reviewer sees both in the diff. The file `CONTRIBUTING.md` of the Lean repository adds the rule: a change to a listed file needs the label `type/statement`, a new line in the manifest, and a reason in the description. The hash makes that rule hard to miss. It does not stop a reviewer from accepting a wrong change.

### Which statements are covered

A Lean statement is covered by the manifest if each definition of the project that it unfolds to lies in a listed file. The definitions of Mathlib are covered in another way: the file `lake-manifest.json` pins Mathlib to one commit (`56a0058`, the tag `v4.35.0`), and the build fails if Lake changes it (issue tamnd/singularity-lean#1229, G1.4-1, Release 0.10.31).

**Proposition 1.4.3 (the coverage of the general statements).** In Release 0.10.32 these statements are covered by the manifest.

1. `Singularity.ResolutionInDim` and `Singularity.General.G0`. They unfold to `IsVariety`, `IsResolution`, `regularLocus` and `IsRegularScheme`, in `Statements/Basic.lean` and `Statements/Main.lean`.
2. `Singularity.General.G4`, `G7` and `G8`. They unfold in addition to `LocalUniformizationInDim`, `HasLocalUniformization`, `HasRegularCenter`, `valuationCenter` and `IsFunctionField` in `Statements/LocalUniformization.lean`, to `LocalUniformizationAlgClosedInDim` in `Valuation/T6Statements.lean`, and to `PatchInDim` in `Valuation/T0Statements.lean`.
3. The structure `T0OpenKernelsInDim` of the assembly G2.1. It unfolds in addition to `LocalUniformizationCellAlgClosed` in `Valuation/T6Statements.lean`, and to `rationalRank` and `residueTrdeg` in `Valuation/LocalUniformizationCells.lean`.
4. `GroundFieldInDim` and its forms, and `KernelTwoInDim` and `KernelThreeInDim`, in the listed files of `Singularity/General/`.

Lean: the file `manifests/statements.sha256` at the tag `v0.10.32`.

These statements are not covered: `Singularity.General.G3` and the structure `KnownInputs` (`G3Known/KnownInputs.lean`), `Singularity.General.G11` (`G11Arcs/PthPower.lean`), and `IntegralResolutionInDim` and `ReductionToIntegral` (`Hypotheses/Integral.lean`).

Status: checked here by reading the files and their imports at the tag `v0.10.32`. This is a check of the sources, not a theorem.

*Proof.* `Targets.lean` imports `Statements/Main.lean`, `Valuation/T6Statements.lean` and `Valuation/T0Statements.lean`. `Main.lean` imports only `Statements/Basic.lean`, and `Basic.lean` imports only Mathlib. The definitions named in parts 1 to 3 are in the listed files, as stated. Each definition that they use and that is not in Mathlib is one of those named. For part 4 the files are listed. The uncovered files are not in the manifest. $\square$

A pinned file can import a file that is not pinned. For example `Valuation/T6Statements.lean` imports `Valuation/DefectOneFinitelyGenerated.lean`. A change in that imported file cannot change the statements of part 2, because they do not use it. It can change other statements of `T6Statements.lean`. The comparator (Section 1.5) closes part of this gap: it restates the definitions that its theorems use and compares their bodies.

### Examples

**Example 1.4.4 (a docstring change).** A pull request that changes only the docstring of `ResolutionInDim` changes the bytes of `Statements/Main.lean`. The check fails until the pull request writes the new digest. The meaning has not changed, but the reviewer must look. The cost is one line in the diff.

**Example 1.4.5 (a change that the manifest does not see).** Suppose a pull request changes the body of `Singularity.General.G11` in `G11Arcs/PthPower.lean`. The manifest does not list this file, so the check passes. The change shows in the diff only as an ordinary edit. This is acceptable for G11 now, because its present form is a proved special case, and no theorem of the tree uses it as a hypothesis. When G11 gets its general form, the plan pins the file.

### Exercises

1. Explain why the manifest hashes whole files and not single declarations. What would a hash of the elaborated declaration catch that a file hash misses, and the other way round?
2. List the files that a reviewer must read to check the faithfulness of `PatchInDim`, and check that each is in the manifest.
3. Suppose a new target G5 is stated in `Singularity/General/G5DegreePStep/Statements.lean`. Write the steps that the pull request must take so that G5 is covered in the sense of Proposition 1.4.3.
4. The manifest guards the files against change. Give an example of a wrong statement that the manifest would keep wrong.

### Status

- Definition 1.4.1 is a definition. The list of 18 files is the content of the manifest at the tag `v0.10.32`.
- Proposition 1.4.2 is proved here, given the collision resistance of SHA-256.
- Proposition 1.4.3 is a check of the sources at the tag `v0.10.32`.
- Examples 1.4.4 and 1.4.5 describe the behaviour of the check.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. The pin in `lake-manifest.json` fixes the definitions of Mathlib that the statements use.

The manifest is the answer of the plan to risk R2 of project note 10 (the general statement files were not hashed, so their definitions could change with no sign in the manifest). The pin of `lake-manifest.json` is the answer to risk R1 (the dependencies of the build were not locked). The procedure for a change of a pinned file is in Section 13.3.
