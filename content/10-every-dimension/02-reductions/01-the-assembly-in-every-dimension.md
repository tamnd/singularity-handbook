---
title: "The assembly in every dimension"
nodes: [SG00000006, SG0000001F, SG0000001J]
sources: [Lip78, CP19, KK09, Cut20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The assembly in every dimension

This section treats sub-target G2.1, the assembly. For each prime $p$ and each $n \ge 4$ it derives $\mathrm{Res}(p, n)$ from local uniformization in transcendence degree 2 and 3, from the cells with $s \ge 2$ and the ground field step in each dimension $m$ with $4 \le m \le n$, and from patching in dimension $n$. It also proves the converse. The assembly is the main arrow of Section 0.1, Theorem 0.1.4. Here we state it with its Lean hypothesis, we write the proof, and we give the converse and the count of the open parts. The assembly proves no case of G0, because its open hypotheses are open for each $n \ge 4$.

### The hypotheses

We use the notation of Section 0.1: $\mathrm{LU}(p, m)$, $\mathrm{LU}^{\mathrm{ac}}(p, m)$, the cells $(r, s)$, $\mathrm{K3}_m(p)$, $\mathrm{GF}_m(p)$ and $\mathrm{Patch}(p, n)$. The cells are defined in Section 4.1 (Definition 4.1.1), and the kernels $\mathrm{K2}_m(p)$ and $\mathrm{K3}_m(p)$ in Section 4.2 (Definition 4.2.1). In Lean, $\mathrm{Patch}(p, n)$ is `Singularity.T0Statements.PatchInDim p n`: if $\mathrm{LU}(p, m)$ holds for each $m \le n$, then $\mathrm{Res}(p, n)$ holds.

**Definition 2.1.1 (the open kernels in dimension $n$).** Let $p$ be a prime and let $n \ge 0$. $\mathrm{OK}(p, n)$ is the conjunction of these five statements.

1. (two) $\mathrm{LU}(p, 2)$.
2. (three) $\mathrm{LU}(p, 3)$.
3. (cell) For each $m$ with $4 \le m \le n$ and each $r, s$ with $r + s = m$, $r \ge 1$ and $s \ge 2$: each valuation in the cell $(r, s)$ of each function field over each algebraically closed field of characteristic $p$ has local uniformization.
4. (ground) For each $m$ with $4 \le m \le n$: $\mathrm{GF}_m(p)$.
5. (patch) $\mathrm{Patch}(p, n)$.

Status: a definition.

Lean: `Singularity.T0OpenInDim.T0OpenKernelsInDim p n`, a structure with the fields `two`, `three`, `cell`, `ground` and `patch` in this order. The field `cell` takes `Singularity.LocalUniformizationCellAlgClosed p r s`.

Parts 1 and 2 are known (Section 3.1). In part 3, the complete part of each cell is known [KK09, Theorem 1.5] (Section 4.3, Theorem 4.3.8), and the rest of the cells of dimension $m$ is $\mathrm{K3}_m(p)$. So the open content of $\mathrm{OK}(p, n)$ is $\mathrm{K3}_m(p)$ and $\mathrm{GF}_m(p)$ for $4 \le m \le n$, and $\mathrm{Patch}(p, n)$. The field `cell` does not separate the complete part from $\mathrm{K3}_m(p)$. So in Lean the complete part is a hypothesis, where on paper it is a cited theorem (Remark 2.1.6).

### The assembly

**Theorem 2.1.2 (the assembly, G2.1).** Let $p$ be a prime and let $n \ge 4$. Assume $\mathrm{OK}(p, n)$. Then $\mathrm{LU}(p, m)$ holds for each $m \le n$, and $\mathrm{Res}(p, n)$ holds.

Status: a result of this project with cited input. The proof below uses the reductions of Section 2.2 and the cells with $s \le 1$ (Section 4.3, Corollary 4.3.6). On paper it is Volume 9, Theorem 14.11.10, and it rests there on Volume 9, Theorems 5.1.1 and 7.14.1 for the kernel $\mathrm{K2}_m(p)$. Theorem 5.1.1 is a claim, and Theorem 7.14.1 has a complete written proof. No outside expert has read either. The form with $\mathrm{K2}_m(p)$ as a further hypothesis is Volume 9, Theorem 14.7.5.

Lean: `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, proved for each prime $p$ and each $n$ (tamnd/singularity-lean#1113, first in Release 0.10.5 of singularity-lean). Its hypotheses are `hp : p.Prime` and `h : T0OpenKernelsInDim p n`. The first claim is `Singularity.T0OpenInDim.T0OpenKernelsInDim.localUniformizationInDim_le`. In Lean the cells with $s \le 1$ are proved for each $r$ (`Singularity.T0OpenInDim.localUniformizationCellAlgClosed_of_le_one`), so Lean does not use Volume 9, Theorems 5.1.1 and 7.14.1.

*Proof.* We prove $\mathrm{LU}(p, m)$ for each $m \le n$ by strong induction on $m$.

For $m \le 1$, local uniformization holds over each field. In Lean these cases are `Singularity.localUniformizationInDim_zero` and `Singularity.localUniformizationInDim_one`. For $m = 2$ and $m = 3$ it is part 1 and part 2 of $\mathrm{OK}(p, n)$.

Let $4 \le m \le n$, and assume $\mathrm{LU}(p, j)$ for each $j < m$. Let $k$ be an algebraically closed field of characteristic $p$. We show that each valuation of each function field $F/k$ of transcendence degree $m$ is in a case with local uniformization. By Theorem 2.2.4 over the field $k$, it suffices to treat the cells $(r, m - r)$ with $1 \le r \le m$. The cell $(m, 0)$ and the cell $(m - 1, 1)$ have local uniformization by Corollary 4.3.6. The cells $(r, m - r)$ with $m - r \ge 2$ have local uniformization by part 3. So $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds. Part 4 gives $\mathrm{GF}_m(p)$, so $\mathrm{LU}(p, m)$ holds. This ends the induction.

So $\mathrm{LU}(p, m)$ holds for each $m \le n$. Part 5 gives $\mathrm{Res}(p, n)$. $\square$

The induction uses $\mathrm{LU}(p, j)$ for $j < m$ over all fields, and not only over algebraically closed fields. Theorem 2.2.4 uses the arrows (a) and (b) of Section 2.2, and arrow (b) passes to the ground field $k(y_1, \dots, y_e)$, which is not perfect. This is why part 4 asks $\mathrm{GF}_m(p)$ for each $m$ with $4 \le m \le n$ and not only for $m = n$ (Remark 2.2.8).

### The converse

**Proposition 2.1.3 (the converse, Volume 9, Proposition 14.7.6).** Let $p$ be a prime and let $n \ge 4$. If $\mathrm{Res}(p, n)$ holds, then $\mathrm{K3}_m(p)$ and $\mathrm{GF}_m(p)$ hold for each $m$ with $4 \le m \le n$, and $\mathrm{Patch}(p, n)$ holds.

Status: elementary, given Volume 9, Proposition 14.2.4.

Lean: not in Lean. Its Lean form is the bridge B4 of target G1.3.

*Proof.* By Volume 9, Proposition 14.2.4, $\mathrm{Res}(p, n)$ gives $\mathrm{LU}(p, m)$ for each $m \le n$: a resolution of a model gives a regular center to each valuation. Let $4 \le m \le n$. The conclusion of $\mathrm{K3}_m(p)$ is a case of $\mathrm{LU}(p, m)$, so it holds. The conclusion of $\mathrm{GF}_m(p)$ is $\mathrm{LU}(p, m)$, so the implication $\mathrm{GF}_m(p)$ holds. The conclusion of $\mathrm{Patch}(p, n)$ is $\mathrm{Res}(p, n)$, so the implication $\mathrm{Patch}(p, n)$ holds. $\square$

**Corollary 2.1.4 (the open hypotheses are as hard as G0).** Let $p$ be a prime and let $n \ge 4$. Given the cited inputs $\mathrm{LU}(p, 2)$, $\mathrm{LU}(p, 3)$ and [KK09, Theorem 1.5], $\mathrm{Res}(p, n)$ holds if and only if $\mathrm{K3}_m(p)$ and $\mathrm{GF}_m(p)$ hold for each $m$ with $4 \le m \le n$ and $\mathrm{Patch}(p, n)$ holds.

Status: a result of this project with cited input, from Theorem 2.1.2 and Proposition 2.1.3.

Lean: one direction is Theorem 2.1.2. The other direction is not in Lean, because Proposition 2.1.3 is not.

*Proof.* The direction from the hypotheses is Theorem 2.1.2, with part 3 of $\mathrm{OK}(p, n)$ given by $\mathrm{K3}_m(p)$ and the complete part [KK09, Theorem 1.5]. The other direction is Proposition 2.1.3. $\square$

For all $p$ and $n$ together this is Theorem 0.3.2 of Section 0.3: $\mathrm{G4} \wedge \mathrm{G7} \wedge \mathrm{G8} \Rightarrow \mathrm{G0}$, given the cited inputs of G3.

### The count and the Lean forms

**Remark 2.1.5 (the count).** The hypothesis $\mathrm{K3}_m(p)$ is local uniformization on $2m - 5$ parts, in the $m - 2$ cells $(r, m - r)$ with $1 \le r \le m - 2$ (Section 4.2, Lemma 4.2.2). So the open parts of Layer I up to dimension $n$ are $(n - 3)(n - 1)$ parts (Theorem 4.2.3). With $\mathrm{GF}_m(p)$ for $4 \le m \le n$ and $\mathrm{Patch}(p, n)$, Theorem 2.1.2 has $(n - 3)(n - 1) + (n - 3) + 1$ open hypotheses for each prime $p$. For $n = 4$ these are 5 hypotheses: the parts $\mathrm{N}(1, 3)$, $\mathrm{N}(2, 2)$ and $\mathrm{Z}(2, 2)$, $\mathrm{GF}_4(p)$ and $\mathrm{Patch}(p, 4)$ (Section 0.4).

**Remark 2.1.6 (the complete part in Lean).** The field `cell` contains the complete part, which on paper is cited from [KK09, Theorem 1.5]. So a Lean proof of $\mathrm{K3}_m(p)$ alone does not fill the field: the complete part must also be supplied. The plan calls this risk R6. The fix is a split form with the complete part as a separate named cited hypothesis. The plan proposes the name `resolutionInDim_of_generalOpenKernels` for it, in Phase 3. It is not on main of singularity-lean.

**Remark 2.1.7 (the earlier Lean form).** The first Lean assembly in dimension $n$ is `Singularity.T0Assembly.resolutionInDim_of_kernels` (tamnd/singularity-lean#702). Its hypothesis is the structure `Singularity.T0Statements.T0KernelsInDim p n`, with the cells over each field of characteristic $p$ in place of the cells over the algebraically closed fields and $\mathrm{GF}_m(p)$. For a prime $p$ the two structures are equivalent: `Singularity.T0OpenInDim.t0OpenKernelsInDim_iff` proves $\mathrm{OK}(p, n) \Leftrightarrow$ `T0KernelsInDim p n`.

### Examples

**Example 2.1.8 (dimension 5).** Let $n = 5$. The hypotheses of Theorem 2.1.2 are these.

| Level | Hypotheses | Status |
|---|------|------|
| $m \le 3$ | $\mathrm{LU}(p, 2)$, $\mathrm{LU}(p, 3)$ | known [Lip78, CP19] |
| $m = 4$ | the cells $(2, 2)$ and $(1, 3)$; $\mathrm{GF}_4(p)$ | the complete parts known; 3 parts and $\mathrm{GF}_4(p)$ open |
| $m = 5$ | the cells $(3, 2)$, $(2, 3)$ and $(1, 4)$; $\mathrm{GF}_5(p)$ | the complete parts known; 5 parts and $\mathrm{GF}_5(p)$ open |
| top | $\mathrm{Patch}(p, 5)$ | open |

The open parts are $3 + 5 = 8 = (5 - 3)(5 - 1)$, as in Remark 2.1.5. The cells $(5, 0)$, $(4, 1)$, $(4, 0)$ and $(3, 1)$ are not hypotheses. The cell $(5, 0)$ is the Abhyankar cell [Cut20, Theorem 1.1] (Theorem 4.3.1), and the cell $(4, 1)$ contains the kernel $\mathrm{K2}_5(p)$, proved in Lean (Theorem 4.3.5).

**Example 2.1.9 (why the level $m = 4$ is in the list for $n = 5$).** Let $\nu$ be a valuation of $k(x_1, \dots, x_5)$, with $k$ algebraically closed, whose residue field is $k(y)$ with $y$ transcendental over $k$. Arrow (b) of Section 2.2 asks for local uniformization of $\nu$ as a valuation over the ground field $k(y)$, in transcendence degree 4. The field $k(y)$ is not perfect. So the step $m = 5$ needs $\mathrm{LU}(p, 4)$ over $k(y)$, and $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ does not give it without $\mathrm{GF}_4(p)$.

### Exercises

1. Check that the case $n = 4$ of Theorem 2.1.2 has the hypotheses of Theorem 0.4.3.
2. Show that the number of cells $(r, m - r)$ with $r \ge 1$ and $m - r \ge 2$, for $4 \le m \le n$, is $(n - 2)(n - 1)/2 - 1$. Hint: there are $m - 2$ such cells in dimension $m$.
3. Show that $\mathrm{OK}(p, n)$ implies $\mathrm{OK}(p, n')$ for $4 \le n' \le n$, provided that $\mathrm{Patch}(p, n)$ implies $\mathrm{Patch}(p, n')$. Which part of the proof of Theorem 2.1.2 uses $n' \le n$?
4. In the proof of Proposition 2.1.3, which statement uses a resolution of a model of a function field, and which statements follow from logic alone?

### Status

- Definition 2.1.1 is a definition. It is the Lean structure `Singularity.T0OpenInDim.T0OpenKernelsInDim`.
- Theorem 2.1.2 is a result of this project with cited input. It is proved in Lean for each $p$ and $n$ (tamnd/singularity-lean#1113, Release 0.10.5). On paper it rests on Volume 9, Theorems 5.1.1 and 7.14.1, with no outside reading.
- Proposition 2.1.3 is elementary, given Volume 9, Proposition 14.2.4. It is not in Lean.
- Corollary 2.1.4 is a result of this project with cited input. One direction is in Lean.
- Remarks 2.1.5 to 2.1.7 and Examples 2.1.8 and 2.1.9 add no new claim.
- No open case of G0 follows from this section.

### Notes and references

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151 to 207. Cited for $\mathrm{LU}(p, 2)$ through Volume 9, Theorem 13.6.5.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268 to 535, arXiv:1412.0868. Cited for $\mathrm{LU}(p, 3)$ through Volume 9, Theorem 13.6.6.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete part of the cells.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), arXiv 2003.06374. Cited: Theorem 1.1, the cell $(m, 0)$, in Example 2.1.8.
