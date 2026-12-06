---
title: "Reviewing a statement"
nodes: [SG00000006]
sources: [Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Reviewing a statement

The checks of Sections 13.2 to 13.4 show that the Lean proofs prove their types. They do not show that a type says what the handbook says. That is a question of reading, and Section 1.1 calls a Lean proposition faithful to a handbook statement if a written argument shows that the two are equivalent (Definition 1.1.1). Section 1.3 gives such an argument for `ResolutionInDim`. This section gives the general procedure, the form of the record that it leaves, the one record that exists at Release 0.10.33, and the division of the vocabulary between Mathlib and the project. All facts are about the tag `v0.10.33` of tamnd/singularity-lean.

### The procedure

A review of a statement has four steps.

1. Fix the objects. Name the handbook statement with its place, the Lean declarations, the commit of the Lean repository and the commit of the handbook. A review is about these versions only.
2. Answer the checklist. The record uses the checklist of project note 10, Section 5.5. Its first seven items are the checklist of Section 1.1: ground field, objects, dimension and the empty case, quantifier order, universes, existence or data, and degenerate cases. Three items follow.
   - Fidelity lemmas: which positive and negative lemmas of Section 1.1 test the definitions.
   - Converse lemma: whether the converse of each arrow that uses the statement as a hypothesis is in Lean (non-vacuity, Definition 1.1.5).
   - Cited statements: whether each cited theorem is a hypothesis, and not an `axiom`.
3. Follow the definitions. For each definition that the statement uses, say whether it comes from Mathlib or from the project, and read each project-local definition to the end. If a definition is read only through its docstring and its type, say so.
4. Write the record, with each finding and its fix, and a verdict.

**Definition 13.5.1 (a review record).** A review record is a file in the folder `reviews/` of the Lean repository. It starts with a YAML block with these keys: `title`, `item` (the plan item), `target`, `theorem` (the handbook statements), `handbook_path`, `handbook_commit`, `lean_statements`, `lean_proofs`, `lean_commit`, `reviewers`, `kind`, `date`, `verdict` and `issue`. The body has the sections "Scope", "What was checked", "Gaps or findings", "Verdict" and "What was not read".

Status: a definition. It is the form of the one record at the tag `v0.10.33`. No script of the repository checks the form; the volume outline names a script `reviews.py` that would, and it is not in the repository.

The key `kind` matters most for the reader. It says who read the statement. A reading inside the project and a reading by an outside expert have different weight, in the same way as the two kinds of paper proof in Section 13.1.

### The record at Release 0.10.33

**Example 13.5.2 (the review of the cells, the parts, G7 and G0).** The file `reviews/general-cells.md` came in tamnd/singularity-lean#1297. Its YAML block has the item G1-1, the target G1.4, the issue 1282, the Lean commit `807fbb3a`, the handbook commit `0e9e561a` and the date 2026-12-06. The reviewer is "referee agent of the project (Claude)", and the kind is "referee reading inside the project, not an outside expert reading". The verdict is "sign-off with minor fixes".

Its list `lean_statements` has 23 names, among them `Singularity.General.G0`, `Singularity.ResolutionInDim`, the cells and parts of Chapter 4, `Singularity.General.G4`, `Singularity.General.G7` and the statements of G7 in `G7GroundField`, among them `GroundFieldInDim`, `DescentInsInDim` and `DescentGalInDim`. Its list `lean_proofs` has six theorems, among them `G4_iff_kernelThreeEveryDim`, `g7_iff_ground` and `G0_of_G4_G7_G8`.

The record answers the checklist once for all its statements. The answers that concern `GroundFieldInDim` are these, in short.

1. Ground field: each field of characteristic $p$, as in the handbook; perfect only in `DescentGalInDim`.
2. Objects: valuation subrings of $K$ with `IsScalarTower k V K`, that is, valuations of $K/k$, and function fields given by the project-local `IsFunctionField` (finitely generated).
3. Dimension: the transcendence degree; the empty cell is treated and documented.
4. Quantifier order: the field, the function field and the valuation are universal, and the model is existential after them.
5. Universes: one universe `u` throughout.
6. Existence or data: each conclusion is a `Prop` with an existential quantifier.
7. Degenerate cases: the case $m \le 3$ of GF agrees with the handbook.
8. Fidelity lemmas: for G0 the files `Fidelity/Positive.lean` and `Fidelity/Negative.lean`.
9. Converse lemma: the converse of the main arrow, the bridge B4, is not in Lean (finding 9).
10. Cited statements: transcendence degree 2 and 3 and the complete case are fields of `Singularity.General.KnownInputs`, not axioms.

The record has nine findings. Findings 1 to 4 were fixed in the same pull request: two docstrings of `Targets.lean`, the two forms of G4 and G7, and the pin of `G4LayerI/Kernels.lean` and `Parts.lean` in the manifest. Findings 6 and 7 are stale "not in Lean" lines in Volume 9. Finding 9 is risk R4 of note 10, the missing converse B4. The section "What was not read" says that the Lean proofs were not read, and that `IsRegularScheme`, `regularLocus`, `IsAffineModel`, `valuationCenter`, `rationalRank` and `residueTrdeg` were read only through their docstrings and types.

So the record supports the faithfulness of the statements in its list, as a reading inside the project, at the commit `807fbb3a`. It does not cover G3, G5, G8, G10 or G11, and it does not cover the statements that came after that commit.

### Mathlib and the project

A review follows each definition to its source. The statement layer draws on two sources.

| Source | Definitions used by `ResolutionInDim` and the general targets |
|---|---|
| Mathlib | `AlgebraicGeometry.Scheme`, morphisms of schemes, `IsProper`, `LocallyOfFiniteType`, `QuasiCompact`, `IsSeparated`, `IsReduced`, `topologicalKrullDim`, stalks, `morphismRestrict`, `CharP`, `IsRegularLocalRing`, `ValuationSubring`, `Algebra.trdeg`, `Derivation` |
| the project | `regularLocus`, `IsRegularScheme`, the structure `IsResolution` and the class `IsVariety` in `Statements/Basic.lean`; the valuative notions `IsFunctionField`, `IsAffineModel`, `valuationCenter` and `HasRegularCenter` in `Statements/LocalUniformization.lean`, and `rationalRank` and `residueTrdeg` in `Valuation/LocalUniformizationCells.lean`; the statements of the targets |

The Mathlib definitions are reviewed by the Mathlib community and are used across the library, so they carry less risk than the project-local ones. They are still read in a review, because a Mathlib notion can differ from the handbook notion in a degenerate case. Section 1.3, for example, checks that the empty scheme is a variety of dimension $-\infty$ for `topologicalKrullDim`, and that the identity resolves it.

Part of the vocabulary of the handbook is not in the version of Mathlib that the project uses. Section 0.2 notes two gaps: there is no projective space over a base scheme, and no blowup of a scheme along an ideal sheaf. So the projective variants of G0 wait for sub-target G1.5, and the Lean lines of several sections say "not in Lean" for this reason. The volume outline names an "upstream list" of project definitions that are on their way to Mathlib. At the tag there is no such list in the repository.

### Exercises

1. Write the YAML block of a review record for `Singularity.General.G11`, with the keys of Definition 13.5.1. Which items of the checklist are trivial for G11, and which are not?
2. `IsCompleteCase` takes `[Algebra k V]` without `IsScalarTower k V K` (finding 5 of the record). Explain why this is not a faithfulness error, and when it would be one.
3. Item 9 of the checklist asks for the converse of each arrow. State the converse of `G0_of_G4_G7_G8` and say which bridge of G1.3 it needs.
4. Choose a definition of the table that comes from Mathlib. Find its definition in Mathlib `v4.35.0` and compare it with the handbook notion in the empty case and in dimension 0.

### Status

- Definition 13.5.1 is the form of the record at the tag `v0.10.33`.
- Example 13.5.2 is a summary of `reviews/general-cells.md` at the tag `v0.10.33`. The record is a reading inside the project by an agent; no outside expert has read the statements.
- A review record for the statements of G3, G5, G8, G10 and G11 is open work of G1.4.
- The converse B4 is not in Lean (finding 9). The projective variants of G0 wait for G1.5.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. The definitions of the first row of the table are from this version.

This section treats item A.3 of Appendix A in the volume outline (project note 23), in its part on the review records, and item A.10. The outline asks for a worked review record of `GroundFieldInDim`; Example 13.5.2 gives the answers of the existing record for it.
