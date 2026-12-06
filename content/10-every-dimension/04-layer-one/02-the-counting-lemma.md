---
title: "The counting lemma"
nodes: []
sources: [KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The counting lemma

This section counts the open parts of Layer I. It defines the two kernels $\mathrm{K2}_m$ and $\mathrm{K3}_m$ of dimension $m$, and it shows that $\mathrm{K3}_m$ is local uniformization on $2m - 5$ parts of Definition 4.1.7, in $m - 2$ cells (Lemma 4.2.2). Up to dimension $n$ this gives $(n - 3)(n - 1)$ open parts (Theorem 4.2.3). Both statements have full proofs. They are bookkeeping: they prove no case of local uniformization. Their use is to fix the size of target G4 in each dimension, and to show how it grows with $n$.

We keep the Setting of Section 4.1.

### The kernels

**Definition 4.2.1 (the kernels in dimension $m$).** Let $m \ge 2$.

1. $\mathrm{K2}_m(k)$ is the statement: let $F/k$ be a function field of dimension $m$, and let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r = m - 1$, such that $\Gamma$ is not finitely generated. Then $\nu$ has local uniformization.
2. $\mathrm{K3}_m(k)$ is the statement: let $F/k$ be a function field of dimension $m$, and let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $1 \le r \le m - 2$, such that $(F, \nu)$ is not in the complete case. Then $\nu$ has local uniformization.
3. $\mathrm{K2}_m(p)$ and $\mathrm{K3}_m(p)$ are $\mathrm{K2}_m(k)$ and $\mathrm{K3}_m(k)$ for each algebraically closed field $k$ of characteristic $p$.

Status: definitions. It is Volume 9, Definition 14.7.1. $\mathrm{K3}_m(p)$ is open for each $m \ge 4$ and each prime $p$. $\mathrm{K2}_m(p)$ is proved in Lean for each $m$ (Section 4.3). For $m \le 3$ both hold, because local uniformization holds in dimension at most 3 (Volume 9, Proposition 14.3.5).

Lean: $\mathrm{K2}_m(p)$ is `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p (m - 1)`. Local uniformization on the cell $(r, s)$ outside the complete case is `Singularity.LocalUniformizationNotCompleteCell p r s`, so $\mathrm{K3}_m(p)$ is this statement for $1 \le r \le m - 2$ and $s = m - r$. The named kernels in every dimension are in `Singularity/General/G4LayerI/Kernels.lean` (issue G4-1, tamnd/singularity-lean#1259, in Release 0.10.31 of singularity-lean): $\mathrm{K2}_m(p)$ is `Singularity.General.KernelTwoInDim p m`, proved for each prime $p$ and each $m$ as `Singularity.General.kernelTwoInDim_holds`, and $\mathrm{K3}_m(p)$ is `Singularity.General.KernelThreeInDim p m`, open. The statement "$\mathrm{K3}_m(p)$ for every prime $p$ and every $m \ge 4$" is `Singularity.General.KernelThreeEveryDim`, open.

Since $\kappa_\nu = k$ gives $d = 0$, a valuation of $\mathrm{K2}_m(k)$ lies in the cell $(m - 1, 1)$, and a valuation of $\mathrm{K3}_m(k)$ lies in a cell $(r, m - r)$ with $s = m - r \ge 2$. Target G4 is the statement "$\mathrm{K3}_m(p)$ for every prime $p$ and every $m \ge 4$" (Section 0.1, Theorem 0.1.4).

### The count in one dimension

**Lemma 4.2.2 (the counting lemma).** Let $m \ge 3$.

1. $\mathrm{K2}_m(k)$ is local uniformization on the tame part and the wild part of the cell $(m - 1, 1)$.
2. $\mathrm{K3}_m(k)$ is local uniformization on the parts $\mathrm{N}(r, m - r)$ for $1 \le r \le m - 2$ and $\mathrm{Z}(r, m - r)$ for $2 \le r \le m - 2$.
3. These are $2m - 5$ parts, in the $m - 2$ cells $(r, m - r)$ with $1 \le r \le m - 2$: $m - 2$ parts $\mathrm{N}$ and $m - 3$ parts $\mathrm{Z}$.

Status: proved, elementary given Theorem 4.1.8. It is Volume 9, Lemma 14.11.2, part 3.

Lean: issue G4-3 of singularity-lean (issue #1267, merged in tamnd/singularity-lean#1272, in Release 0.10.31 of singularity-lean), in `Singularity/General/G4LayerI/PartCount.lean`. Part 1 is `Singularity.General.kernelTwoInDim_holds`, which proves $\mathrm{K2}_m(p)$. The tame part and the wild part have no names of their own. Part 2 is `Singularity.General.kernelThreeInDim_iff_parts` (in `Parts.lean`) and `Singularity.General.kernelThreeInDim_iff_openParts`. Part 3 is `Singularity.General.card_openParts` ($2m - 5$ parts) and `Singularity.General.card_cellsInDim` ($m - 2$ cells).

*Proof.* 1. A valuation of $\mathrm{K2}_m(k)$ lies in the cell $(m - 1, 1)$, and its group is not finitely generated. By Theorem 4.1.8, part 1, and Definition 4.1.7, part 2, these are exactly the valuations of the tame part and of the wild part. So the class of valuations in $\mathrm{K2}_m(k)$ is the union of these two parts.

2. Let $\nu$ be a valuation in the hypotheses of $\mathrm{K3}_m(k)$. It lies in a cell $(r, s)$ with $1 \le r \le m - 2$ and $s = m - r \ge 2$, and it is not in the complete case. By Theorem 4.1.8, part 2, it lies in $\mathrm{Z}(r, s)$ or in $\mathrm{N}(r, s)$. By Theorem 4.1.8, part 3, it does not lie in $\mathrm{Z}(1, m - 1)$. So it lies in one of the parts of the list. Conversely, let $\nu$ lie in a part of the list. It has rank one, $\kappa_\nu = k$ and $1 \le r \le m - 2$. If it lies in $\mathrm{Z}(r, s)$, it is not in the complete case by the definition of $\mathrm{Z}(r, s)$. If it lies in $\mathrm{N}(r, s)$, it is not in the complete case by Theorem 4.1.8, part 4. So it is in the hypotheses of $\mathrm{K3}_m(k)$.

3. The parts $\mathrm{N}(r, m - r)$ are one for each $r$ with $1 \le r \le m - 2$, so there are $m - 2$ of them. The parts $\mathrm{Z}(r, m - r)$ are one for each $r$ with $2 \le r \le m - 2$, so there are $m - 3$ of them. The total is $(m - 2) + (m - 3) = 2m - 5$. The cells that contain them are the cells $(r, m - r)$ with $1 \le r \le m - 2$, and there are $m - 2$ of them. $\square$

For $m = 3$ the list is the one part $\mathrm{N}(1, 2)$, and $\mathrm{K3}_3(p)$ holds. For $m = 4$ it is $\mathrm{N}(2, 2)$, $\mathrm{Z}(2, 2)$ and $\mathrm{N}(1, 3)$: these are parts 2, 3 and 1 of the kernel (K3) of Volume 9, Proposition 13.11.5.

The count does not say that each part of the list is not empty. Each part $\mathrm{N}(r, m - r)$ is not empty over an algebraic closure of $\mathbb{F}_p$ (Proposition 4.4.3). For the parts $\mathrm{Z}(r, m - r)$ with $r \ge 2$ this is unknown (Section 4.4). So "$2m - 5$ parts" is a count of the classes that $\mathrm{K3}_m$ must treat, and some of these classes can be empty.

### The count up to dimension n

**Theorem 4.2.3 (the count up to dimension $n$).** Let $n \ge 4$.

1. The cells $(r, m - r)$ with $s = m - r \ge 2$ and $4 \le m \le n$ are $(n - 2)(n - 1)/2 - 1$ cells.
2. The parts of the kernels $\mathrm{K3}_m$ for $4 \le m \le n$ are $(n - 3)(n - 1)$ parts.

Status: proved, elementary given Lemma 4.2.2. It is Volume 9, Lemma 14.11.2, part 4.

Lean: issue G4-3 of singularity-lean (issue #1267, merged in tamnd/singularity-lean#1272, in Release 0.10.31 of singularity-lean), in `Singularity/General/G4LayerI/PartCount.lean`. Part 1 is `Singularity.General.card_cellsUpTo` and part 2 is `Singularity.General.card_openPartsUpTo`.

*Proof.* 1. Dimension $m$ has the $m - 2$ cells $(r, m - r)$ with $1 \le r \le m - 2$ and $s \ge 2$. So the number of cells is
$$\sum_{m = 4}^{n} (m - 2) = \sum_{j = 2}^{n - 2} j = \frac{(n - 2)(n - 1)}{2} - 1.$$

2. By Lemma 4.2.2, part 3, the number of parts is
$$\sum_{m = 4}^{n} (2m - 5) = 3 + 5 + \dots + (2n - 5).$$
This is a sum of $n - 3$ terms in arithmetic progression, with first term 3 and last term $2n - 5$. Their mean is $(3 + 2n - 5)/2 = n - 1$. So the sum is $(n - 3)(n - 1)$.

A second proof is by induction on $n$. For $n = 4$ the sum is $3 = 1 \cdot 3$. If the sum up to $n$ is $(n - 3)(n - 1)$, then the sum up to $n + 1$ is $(n - 3)(n - 1) + (2(n + 1) - 5) = n^2 - 4n + 3 + 2n - 3 = n^2 - 2n = (n - 2)n$, which is $((n + 1) - 3)((n + 1) - 1)$. $\square$

So each new dimension $n$ adds $n - 2$ cells and $2n - 5$ open parts. The number of open parts grows like $n^2$.

**Remark 4.2.4 (what the count means for target G4).** Given the proved reductions of target G2, the cited inputs of target G3, and the cells with $s \le 1$ (target G4.1, Section 4.3), target G4 is equivalent to $\mathrm{K3}_m(p)$ for every $m \ge 4$. That is local uniformization on the $2m - 5$ parts of Lemma 4.2.2 in each dimension $m \ge 4$. To reach dimension $n$ one needs the $(n - 3)(n - 1)$ parts of Theorem 4.2.3, together with the ground field statements and patching of targets G7 and G8 (Theorem 0.1.4). The complete part of each cell is not in this count: it is known [KK09, Theorem 1.5] (Section 4.3).

In Lean, `Singularity.General.G4_iff_kernelThreeEveryDim` proves that G4 holds if and only if `Singularity.General.KernelThreeEveryDim` holds, with four hypotheses: local uniformization in dimensions 2 and 3 (cited), the complete case [KK09, Theorem 1.5] (cited), and target G7 (open). The direction from G4 to $\mathrm{K3}$ needs no hypothesis (`Singularity.General.kernelThreeEveryDim_of_G4`). Target G7 enters the other direction because the induction on $m$ passes through local uniformization over fields that are not algebraically closed (tamnd/singularity-lean#1259).

Status: a restatement of Section 0.1 and of the status of G4 in the plan. It adds no claim beyond Lemma 4.2.2, Theorem 4.2.3 and Theorem 0.1.4.

### Tables

**Example 4.2.5 (the open parts in dimensions 4, 5, 6 and 7).** The table lists the cells with $s \ge 2$ and the parts of $\mathrm{K3}_m$ for small $m$. The last column is the running total of Theorem 4.2.3, part 2.

| $m$ | Cells with $s \ge 2$ | Parts of $\mathrm{K3}_m$ | Number | Total up to $m$ |
|---|---|---|---|---|
| 4 | $(2, 2)$, $(1, 3)$ | $\mathrm{N}(2, 2)$, $\mathrm{Z}(2, 2)$, $\mathrm{N}(1, 3)$ | 3 | 3 |
| 5 | $(3, 2)$, $(2, 3)$, $(1, 4)$ | $\mathrm{N}(3, 2)$, $\mathrm{Z}(3, 2)$, $\mathrm{N}(2, 3)$, $\mathrm{Z}(2, 3)$, $\mathrm{N}(1, 4)$ | 5 | 8 |
| 6 | $(4, 2)$, $(3, 3)$, $(2, 4)$, $(1, 5)$ | $\mathrm{N}(4, 2)$, $\mathrm{Z}(4, 2)$, $\mathrm{N}(3, 3)$, $\mathrm{Z}(3, 3)$, $\mathrm{N}(2, 4)$, $\mathrm{Z}(2, 4)$, $\mathrm{N}(1, 5)$ | 7 | 15 |
| 7 | $(5, 2)$, $(4, 3)$, $(3, 4)$, $(2, 5)$, $(1, 6)$ | $\mathrm{N}(r, 7 - r)$ for $1 \le r \le 5$, $\mathrm{Z}(r, 7 - r)$ for $2 \le r \le 5$ | 9 | 24 |

The totals are $3 = 1 \cdot 3$, $8 = 2 \cdot 4$, $15 = 3 \cdot 5$ and $24 = 4 \cdot 6$, as Theorem 4.2.3 says. The numbers of cells are $2$, $5$, $9$ and $14$, which are $(n - 2)(n - 1)/2 - 1$ for $n = 4, 5, 6, 7$.

**Example 4.2.6 (the dimension 5 parts).** In dimension 5 the cells with $s \ge 2$ are $(3, 2)$, $(2, 3)$ and $(1, 4)$. Each has a complete part, which is known (Section 4.3), and a part $\mathrm{N}$. The cells $(3, 2)$ and $(2, 3)$ also have a part $\mathrm{Z}$. The cell $(1, 4)$ has none, because $\mathrm{Z}(1, 4)$ is empty by Theorem 4.1.8, part 3. So $\mathrm{K3}_5$ has the five parts $\mathrm{N}(3, 2)$, $\mathrm{Z}(3, 2)$, $\mathrm{N}(2, 3)$, $\mathrm{Z}(2, 3)$ and $\mathrm{N}(1, 4)$. With the three parts of dimension 4, a proof of $\mathrm{LU}^{\mathrm{ac}}$ up to dimension 5 needs $8 = (5 - 3)(5 - 1)$ open parts. Dimension 5 is the first dimension with a part $\mathrm{Z}$ that has $s = 3$, namely $\mathrm{Z}(2, 3)$ (Section 4.4).

### Exercises

1. Prove $\sum_{m = 4}^{n} (2m - 5) = (n - 3)(n - 1)$ by writing the sum as $2\sum_{m = 4}^{n} m - 5(n - 3)$.
2. Show that dimension 6 has 7 open parts, and list them. Show that dimension 7 has 9 open parts. Hint: Lemma 4.2.2, part 3.
3. Let $m \ge 3$. Show that the cells of dimension $m$ have $3m - 2$ parts in all, and that one of them, $\mathrm{Z}(1, m - 1)$, is empty. Hint: one part for $s = 0$, three for $s = 1$, and three for each of the $m - 2$ cells with $s \ge 2$.
4. Let $m \ge 4$. Show that the parts of $\mathrm{K3}_m$ with $s \ge 3$ are $2m - 7$ parts: $m - 3$ parts $\mathrm{N}$ and $m - 4$ parts $\mathrm{Z}$. For which $m$ is there a part $\mathrm{Z}$ with $s \ge 3$?
5. Show that the number of cells with $s \ge 2$ of dimension at most $n$ (Theorem 4.2.3, part 1) is also $\binom{n - 1}{2} - 1$.
6. Let $P(n) = (n - 3)(n - 1)$. Show that $P(n + 1) - P(n) = 2n - 3$, and explain this with Lemma 4.2.2 for $m = n + 1$.

### What this section does not prove

- It does not prove local uniformization on any part. The count is bookkeeping.
- It does not show that the parts $\mathrm{Z}(r, m - r)$ with $r \ge 2$ are not empty.
- It does not show that one part of dimension $m$ implies a part of another dimension. Lemma 4.4.2 moves a valuation from dimension $m$ to dimension $m + 1$, but it does not move local uniformization.

### Status

- Definition 4.2.1 is a definition. $\mathrm{K3}_m(p)$ is open for each $m \ge 4$.
- Lemma 4.2.2 and Theorem 4.2.3 are proved here. They are elementary given Theorem 4.1.8.
- Remark 4.2.4 and Examples 4.2.5 and 4.2.6 add no claim beyond the statements that they cite.
- Lean: the kernels are on the main branch of singularity-lean (`Singularity.General.KernelTwoInDim`, `Singularity.General.KernelThreeInDim`, tamnd/singularity-lean#1259). The count is in `Singularity/General/G4LayerI/PartCount.lean` (issue G4-3, tamnd/singularity-lean#1272, in Release 0.10.31 of singularity-lean).

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, the complete case, in Remark 4.2.4.
- The other inputs are sections of this handbook: Volume 9, Sections 13.11, 14.3, 14.7 and 14.11, and Section 0.1 of this volume.
