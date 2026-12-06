---
title: "The dimension 4 instance"
nodes: [SG00000007, SG0000001J, SG0000001F]
sources: [Lip78, CP08, CP09, CP19, KK09, Cut20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The dimension 4 instance

The case $n = 4$ of G0 is Target T0 of Volume 9. It is the first open case, and it is the test of each general target. This section states T0, gives its reduction to three open families in Lean, places the targets T1 to T9 of Volume 9 in the tree, and says what each general target adds to its dimension 4 case. It proves nothing new. Each status below is the status in Volume 9 and in tamnd/singularity-lean.

### The statement

**Problem 0.4.1 (Target T0).** For every prime $p$, $\mathrm{Res}(p, 4)$ holds.

Node: SG00000007 · Lean: `Singularity.ResolutionDimFourCharP`

Status: open for every prime $p$. No counterexample is known.

### The inputs and the kernels

The reduction uses two cited theorems and three open statements.

**Theorem 0.4.2 (local uniformization in transcendence degree at most 3).** Let $p$ be a prime. Then $\mathrm{LU}(p, 2)$ and $\mathrm{LU}(p, 3)$ hold.

Node: SG0000001F · Lean: `Singularity.localUniformization_three`

Status: known. For transcendence degree 2 it follows from Lipman [Lip78] (Volume 9, Theorem 13.6.5). For transcendence degree 3 it is due to Cossart and Piltant [CP08, CP09, CP19] (Volume 9, Theorem 13.6.6). Neither case is proved in Lean. The Lean statements are `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three`, and the Lean reduction below takes them as hypotheses.

The three open statements at $n = 4$ are these.

- $\mathrm{K3}_4(p)$: local uniformization on the parts $\mathrm{N}(1, 3)$, $\mathrm{N}(2, 2)$ and $\mathrm{Z}(2, 2)$ over each algebraically closed field of characteristic $p$ (Volume 9, Definition 14.11.1). In Lean it is part of the cells $(2, 2)$ and $(1, 3)$, `Singularity.LocalUniformizationCellAlgClosed p 2 2` and `Singularity.LocalUniformizationCellAlgClosed p 1 3`, which also contain the complete part [KK09, Theorem 1.5].
- $\mathrm{GF}_4(p)$: $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies $\mathrm{LU}(p, 4)$. In Lean it is `Singularity.LocalUniformizationOfAlgClosedFour`, for all $p$ at once.
- $\mathrm{Patch}(p, 4)$: the patching statement of Section 0.1 for $n = 4$.

Node: SG0000001J · Lean: `Singularity.resolution_of_localUniformization_four`

**Theorem 0.4.3 (T0 from the kernels).** Assume Theorem 0.4.2. Assume also, for every prime $p$, local uniformization on the cells $(2, 2)$ and $(1, 3)$ over each algebraically closed field of characteristic $p$, $\mathrm{GF}_4(p)$ and $\mathrm{Patch}(p, 4)$. Then T0 holds.

Status: a result of this project with cited input. On paper it is Volume 9, Theorem 14.1.9, with the kernel $\mathrm{K2}_4(p)$ from Volume 9, Theorems 5.1.1 and 7.14.1. Theorem 14.1.9 uses Volume 9, Theorem 13.9.7, and Theorems 5.1.1, 7.14.1 and 13.9.7 are results of this project that no outside expert has read. In Lean the kernel $\mathrm{K2}_4(p)$ is proved, so it is not a hypothesis.

Lean: `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels`, in Release 0.10.30 of tamnd/singularity-lean. Its hypotheses are `htwo` and `hthree` (Theorem 0.4.2), `h22` and `h13` (the two cells), `hground` and `hpatch`. The structure `Singularity.T0Open.T0OpenKernelsFour` collects the same hypotheses as fields. The kernel K2 is `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`, and its wild part is `Singularity.T3Main.localUniformizationWildCorankOne_holds`.

Theorem 0.4.3 is the case $n = 4$ of the main arrow (Theorem 0.1.4). The converse also holds: $\mathrm{Res}(p, 4)$ implies $\mathrm{K3}_4(p)$, $\mathrm{GF}_4(p)$ and $\mathrm{Patch}(p, 4)$ (Volume 9, Proposition 14.1.4). So the three families are exactly as hard as T0. The converse is elementary on paper, given Volume 9, Proposition 14.2.4. In Lean, `Singularity.T0Statements.T0KernelsFour.of_layers` gives the kernels from $\mathrm{LU}(p, 4)$, the patching statement and the cited input. The step from $\mathrm{Res}(p, 4)$ to $\mathrm{LU}(p, 4)$ is not in Lean.

### The targets T1 to T9 in the tree

The table places each target of Volume 9 in the tree of this volume. The last column says what the general target adds to the dimension 4 case.

| T | Content (Volume 9) | Status | General target | What the general target adds |
|--|------|----|---|------|
| T0 | $\mathrm{Res}(p, 4)$ | open; the reduction to the kernels is Lean | G0 at $n = 4$; G2.1 | every $n$ (the assembly is already Lean for every $n$) |
| T1 | cell $(3, 1)$, finitely generated value group | Lean | G4.1 | every $m$ (Lean) |
| T2 | cell $(3, 1)$, tame part | Lean; on paper Theorem 5.1.1, with no outside reading | G4.1 | every $m$ (Lean) |
| T3 | cell $(3, 1)$, wild part | Lean; on paper Theorem 7.14.1, with no outside reading | G4.1 | every $m$ (Lean) |
| T4 | the complete case over the first level | Lean | G4.2 | all levels, cited from [KK09] |
| T5 | the closure of the second level ($s = 2$) | transcendental type Lean; algebraic type open; three Lean entries refuted (Section 0.6) | G4.3, G6 | $s \ge 2$, and the parts $\mathrm{N}(r, s)$ (G4.4), which no T target treats |
| T6 | the cell table and its reduction | the reduction is Lean | G2.2 | every $n$ (Lean) |
| T7 | the step by a $p$-th root | cells 2, 3 and 4 Lean; cell 5 open, and equivalent to $\mathrm{K3}_4$ given [KK09] | G5, through G2.3 | every $m$, and the other forms of the step |
| T8 | $\mathrm{Patch}(p, 4)$ | open; a reduction to two kernels over all fields is Lean | G8 at $n = 4$ | the closing of the induction in every dimension |
| T9 | the step of transcendental type | Lean | G4.3 | towers of any length (Lean) |

The Lean names behind the column "Status" include `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (T1), `Singularity.T2Proof.localUniformizationTameCorankOne_holds` (T2), `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds` (T4), `Singularity.T6RankReduction.rankOneReductionInDim_holds` (T6), `Singularity.T3KernelTwo.localUniformizationPthRootStepCellFour_holds` (T7, cell 4) and `Singularity.T8RegularLocalUFD.patchFour_of_kernelOneTwo_allFields` (T8). All are in Release 0.10.30.

### What dimension 4 does not show

Some general targets have no T target behind them, and some dimension 4 statements are needed by the tree but are not T targets.

- The parts $\mathrm{N}(r, s)$ of G4.4. In dimension 4 they are $\mathrm{N}(2, 2)$ and $\mathrm{N}(1, 3)$, inside the open cell 5 of T7.
- The monomial case in valuative form, G4.5, for valuations of rational rank 1.
- Principalization in dimension 4 without the theorem of Bertini, for G8.3.
- The first place where dimension 4 feeds dimension 5: the transcendental steps of G4.6 at $m = 5$ need T0 as a named hypothesis.
- Spreading out (G2.8) gives T0 over the fields finitely generated of transcendence degree $d$ over a perfect field from resolution over perfect fields in dimension $4 + d$ (Theorem 2.7.1). For the other fields of finite $p$-degree it is open (Problem 2.7.5). So it does not reduce T0 to a statement in dimension 4.

### Worked example: the cells of dimension 4

**Example 0.4.4 (the cell table for $m = 4$).** Let $k$ be algebraically closed of characteristic $p$, and let $\nu$ be a valuation of rank one of a function field $F/k$ of transcendence degree 4, with residue field $k$ and rational rank $r \ge 1$. Then $\nu$ is in the cell $(r, 4 - r)$, and the parts are these (Volume 9, Definition 14.11.1).

- $(4, 0)$: the Abhyankar part. Known (G3).
- $(3, 1)$: the finitely generated part (T1), the tame part (T2) and the wild part (T3). Lean.
- $(2, 2)$: the complete part (known [KK09, Theorem 1.5]), $\mathrm{Z}(2, 2)$ and $\mathrm{N}(2, 2)$ (open).
- $(1, 3)$: the complete part (known), $\mathrm{Z}(1, 3)$, which is empty (Volume 9, Lemma 14.11.2), and $\mathrm{N}(1, 3)$ (open).

So the open parts are $\mathrm{Z}(2, 2)$, $\mathrm{N}(2, 2)$ and $\mathrm{N}(1, 3)$. This is $2 \cdot 4 - 5 = 3$, as in Example 0.3.3. Volume 9, Theorem 14.34.5, gives a coarser count in the language of types $(\rho, r, d)$ (rank, rational rank, transcendence degree of the residue field). In dimension 4, the types that its written proofs do not reach with the cited input and the arrows alone are $(1, r, 0)$ with $1 \le r \le 3$: 3 of the 21 allowed types, against 10 of the 36 allowed types in dimension 5. These three types are the cells $(3, 1)$, $(2, 2)$ and $(1, 3)$, and each of them contains parts that are known or Lean.

### Exercises

1. Write the list of open parts for $m = 5$, and match each part with a target of Volume 9 that treats its dimension 4 shadow, if there is one. Hint: Example 0.3.3 gives the list. The parts $\mathrm{N}(r, s)$ have no T target.
2. In Volume 9, Theorem 14.34.5, the type $(1, 3, 0)$ of dimension 4, that is the cell $(3, 1)$, is in the list of types that need open input, but Lean proves the kernel K2. Explain why. Hint: read the status of that theorem. "No open input" there means (C1), (C2), [Cut20, Theorem 1.1] and the arrows, and nothing else. The proofs of T1, T2 and T3 are not in this list.
3. Show that Theorem 0.4.3 and Theorem 0.1.4 for $n = 4$ have the same open hypotheses.

### Status

- T0 is open for every prime $p$.
- Theorem 0.4.2 is known, and it is cited. It is not in Lean.
- Theorem 0.4.3 is a result of this project with cited input, and it is proved in Lean. Its open hypotheses are $\mathrm{K3}_4(p)$, $\mathrm{GF}_4(p)$ and $\mathrm{Patch}(p, 4)$.
- The converse is elementary on paper. In Lean it starts from $\mathrm{LU}(p, 4)$, and the step from $\mathrm{Res}(p, 4)$ to $\mathrm{LU}(p, 4)$ is not in Lean.

### Notes and references

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for $\mathrm{LU}(p, 2)$.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Cited for $\mathrm{LU}(p, 3)$.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Cited for $\mathrm{LU}(p, 3)$.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited for $\mathrm{LU}(p, 3)$ over all fields.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete part of the cells.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Cited: Theorem 1.1, local uniformization of Abhyankar valuations, in Exercise 2.
