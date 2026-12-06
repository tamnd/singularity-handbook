---
title: "The status file formalization.yaml"
nodes: [SG00000006]
sources: [Mathlib, Lip78, CP19, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The status file formalization.yaml

This volume marks each claim as proved, cited or open. The Lean repository keeps the same kind of record for its declarations, in the file `formalization.yaml` at its root. This section says what the file contains, what each status means in mathematical terms, how the file records the target tree, and where it is not yet complete. All facts are about the file at the tag `v0.10.32` of tamnd/singularity-lean.

### The file

**Definition 1.6.1 (the status file).** The file `formalization.yaml` follows version 0.4 of the formalization schema that the base project resolutionorg/hironaka also uses. It has the keys `version`, `project`, `sources`, `classification` and `status`. The block `status` has these keys.

1. `scope`: the value `statements`.
2. `sorry_count`: the value 0, and `sorry_in_definitions`: the value `false`.
3. `axioms`: the list `propext`, `Classical.choice`, `Quot.sound`, the permitted axioms of Definition 1.5.1.
4. `main_results`: a list of entries. An entry has a Lean `name`, a `kind`, a `status` and a `note`. It can have the key `target`, whose value is the id of a target or sub-target of the tree, for example `G2.1`.

The kinds are `theorem`, `definition`, `structure` and `statement`. A statement is a definition whose type is `Prop`: a named proposition that other theorems take as a hypothesis.

Status: a definition, the description of the file at the tag `v0.10.32`. The header comment of the file gives the meaning of the key `target`. The key came with tamnd/singularity-lean#1274 (G1.4-5, Release 0.10.32).

**Definition 1.6.2 (the statuses).** For an entry with name `N`, the statuses mean the following.

1. `proved`, for a theorem: `N` is a clean theorem of the main tree (Proposition 1.5.2). Its type can be an implication whose hypotheses are statements of any status.
2. `proved`, for a statement: some clean theorem of the main tree has type `N`, with no hypothesis that is open. The note names that theorem.
3. `known`, for a statement: `N` is a cited theorem. It is true by the published proof, and it is not proved in Lean. The note gives the reference.
4. `open`, for a statement: `N` is neither proved nor refuted, in Lean or on paper.
5. `refuted`: `N` is false. The note names the counterexample. Each theorem that takes `N` as a hypothesis is vacuous.
6. `proved`, for a definition or a structure: the declaration is in the main tree. For these kinds the status says only that the declaration exists.

Status: a definition. It is the reading of the notes of the entries, and the file has no formal schema for the statuses.

The three statuses `proved`, `known` and `open` are the statuses proved, cited and open of this volume, applied to Lean names. Status 1 is the main source of confusion. A theorem with status `proved` can have an open hypothesis, and then its conclusion is not proved. The note of such an entry says so. So a reader of the file must read the type and the note, and not only the status.

### The counts at Release 0.10.32

At the tag `v0.10.32` the list `main_results` has 10707 entries. By status: 10364 `proved`, 283 `open`, 52 `known` and 5 `refuted`, and 3 entries have no valid status. By kind: 9235 theorems, 979 definitions, 468 statements and 23 structures, and 2 entries have no valid kind. The exceptions are listed below. The 280 open statements and the 46 known statements are the hypotheses that the theorems of the tree can use.

### The target tree in the file

**Proposition 1.6.3 (the entries of the tree).** At the tag `v0.10.32` exactly 19 entries have the key `target`. They are these.

1. G0: `Singularity.General.G0`, a statement, open.
2. G1.1: `Singularity.General.G0_of_G4_G7_G8`, a theorem, proved.
3. G2.1: `Singularity.T0OpenInDim.T0OpenKernelsInDim`, a statement, open, and `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, a theorem, proved.
4. G2.2: `Singularity.T6RankReduction.rankOneReductionInDim_holds`, a theorem, proved.
5. G2.6: four entries, the definition `IsQuasiOrdinary` and the theorems `discr_X_pow_char_add`, `discr_artinSchreier` and `isQuasiOrdinary_artinSchreier_of_monomial`, in the namespace `Singularity.General`, all proved.
6. G4: `Singularity.General.G4` and `Singularity.LocalUniformizationAlgClosedInDim`, statements, open.
7. G4.1: `Singularity.T0OpenInDim.localUniformizationCellAlgClosed_of_le_one` and `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`, theorems, proved.
8. G7: `Singularity.General.G7`, a statement, open.
9. G8: `Singularity.General.G8` and `Singularity.T0Statements.PatchInDim`, statements, open.
10. G11 and G11.3(a): the definition `Singularity.General.G11`, and the theorems `G11Arcs.arc_lift_iff` and `G11Arcs.mem_range_frobenius_iff_derivative_eq_zero`, proved.

Lean: the file `formalization.yaml` at the tag `v0.10.32`.

The statuses agree with the status table of Section 0.3: G0, G4, G7 and G8 are open, and the proved entries are reductions and special cases.

Status: checked here by reading the file at the tag `v0.10.32`.

These entries do not have the key `target`, and they should have it: the theorems `Singularity.General.G7GroundField.g7_iff_ground` and `Singularity.General.G4_iff_kernelThreeEveryDim` of Proposition 1.2.4 have no entry at all, and the target G3 (`Singularity.General.G3` and `KnownInputs`) has no entry. Four entries are outside the scheme of Definition 1.6.1: the entry `Singularity.ImmediateOver.exists_valuation_sub_lt` at line 2312 has no kind and no status, the entry `Singularity.T3ChartStepInput.stepInput` has the kind `def` in place of `definition`, and the two definitions `Singularity.T3CaseDAtMostM.IsHRFamily` and `Singularity.T3HRSmall.CompletionIsAlgClosed` have the status `statement`, which is not a status. No workflow of the Lean repository checks the file. A check of the schema and of the key `target` against the index of Section 1.2 is open work in G1.4.

### The hypotheses of G0 in Lean

The file and the Lean types together give the list of hypotheses on which the Lean form of G0 rests. Theorem 1.5.6 gives G0 from `T0OpenKernelsInDim p n` for all $p$ and $n$. That structure has five fields.

| Field | Content | Status |
| --- | --- | --- |
| `two` | $\mathrm{LU}(p, 2)$ | known [Lip78] |
| `three` | $\mathrm{LU}(p, 3)$ | known [CP19] |
| `cell` | local uniformization on the cells $(r, s)$ with $s \ge 2$, $4 \le r + s \le n$, over algebraically closed fields | open, with a cited complete part [KK09, Theorem 1.5] |
| `ground` | $\mathrm{GF}_m(p)$ for $4 \le m \le n$ | open |
| `patch` | $\mathrm{Patch}(p, n)$ | open |

**Proposition 1.6.4 (the inventory of G0).** In Release 0.10.32, G0 follows in Lean from the five fields of the table for every prime $p$ and every $n$. Two fields are cited theorems, and three are open.

Lean: `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`

Status: proved in Lean from the fields as hypotheses (Theorem 1.5.6). The statuses of the fields are those of the docstrings of `T0OpenKernelsInDim` and of the entries of `formalization.yaml`.

*Proof.* Theorem 1.5.6 and Definition 1.6.2. $\square$

The field `cell` mixes a cited part and an open part. This is risk R6 of Section 1.1. Until the field is split, the inventory cannot be generated from the file alone: the file marks the structure as open, and only the docstring says which part is cited.

### Examples

**Example 1.6.5 (reading the entry of the assembly).** The entry of `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim` has kind `theorem`, target `G2.1` and status `proved`. Its note says: "For a prime p, T0OpenKernelsInDim p n gives ResolutionInDim p n. The axioms are propext, Classical.choice and Quot.sound. The fields cell, ground and patch are open, so resolution in dimension n >= 4 is not proved." So the status `proved` is about the implication, and the note says that the conclusion is open. This is status 1 of Definition 1.6.2.

**Example 1.6.6 (a refuted entry).** The entry of `Singularity.T5Assembly.SecondLevelExchange` has kind `statement` and status `refuted`. Its note says that the statement is false at $\tau = 1$, with a field $F_{\mathrm{ex}}$ that the note names as a counterexample, and that results which take it as a hypothesis are vacuous. The note also names the forms of the statement that are still open. The other refuted entries are `T5Assembly.AlgebraicTypeTermination`, `T5Termination.AlgebraicTypeTerminationCellFour`, `T5ExchangeForms.ExchangeAll` and `T5ExchangeForms.ExchangeUnrestricted`. The file keeps them, so that no later work takes them as hypotheses again. Chapter 4 uses them as tests for a proof of Layer I.

### Exercises

1. Find the entry of `Singularity.T5Assembly.AlgebraicTypeTermination` and say in words which step of a termination argument for steps of algebraic type it rules out.
2. Write the entries that `formalization.yaml` needs for `g7_iff_ground` and `G4_iff_kernelThreeEveryDim`, with the key `target` and a note that names the hypotheses.
3. Write a check, in words, that fails when an entry with the key `target` names an id that is not in the index of Section 1.2, or when a statement of `Targets.lean` has no entry.
4. A theorem with status `proved` has an open hypothesis $H$. Later $H$ is refuted. What must change in the file, and what does the change say about the theorem?
5. Explain why Definition 1.6.2 has no status for a statement that is proved from a cited theorem. Propose one, and say how the inventory of Proposition 1.6.4 would use it.

### Status

- Definitions 1.6.1 and 1.6.2 describe the file at the tag `v0.10.32`.
- The counts and Proposition 1.6.3 are a check of the file at the tag `v0.10.32`.
- Proposition 1.6.4 is proved in Lean in Release 0.10.32, from the fields of `T0OpenKernelsInDim` as hypotheses.
- The missing entries, the entries outside the scheme and a check of the file in a workflow are open work in G1.4.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for the field `two`.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited for the field `three`.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete part of the field `cell`.

The generated inventory of hypotheses is item A.1 of project note 10. The procedure that keeps the file in step with the handbook at each release is in Section 13.6.
