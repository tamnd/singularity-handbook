---
title: "The table and the main theorem"
nodes: []
sources: [CP19, CP08, CP09, Lip78, NS14, KK05, KK09, Cut20, Zar40]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The table and the main theorem

This section puts the chapter together. It lists each possible set of invariants of a valuation of a function field of transcendence degree 4, it gives the table of the cells with the status and the source of each row, and it proves Theorem 13.1.7 again from the table. The proof is bookkeeping. Its weight lies in the results that Sections 13.4 to 13.9 prove or cite. Theorem 13.1.7 has two open hypotheses, the kernels K2 and K3. So this section does not prove local uniformization in transcendence degree 4. At the end it states the same result over a field that is not algebraically closed, with a third open hypothesis.

### Setting

In this section $F/k$ is a function field of transcendence degree 4, and $\nu$ is a valuation of $F/k$ with value group $\Gamma$, residue field $\kappa_\nu$ and rank $\rho$. As in Definition 13.1.2, $r$ is the rational rank, $d = \operatorname{trdeg}_k \kappa_\nu$, and $s = 4 - r - d$. A valuation is *trivial* if $\mathcal{O}_\nu = F$. Until the last part of the section, $k$ is algebraically closed of characteristic $p$, where $p = 0$ or $p$ is a prime.

### The possible invariants

**Lemma 13.10.1 (the invariants in transcendence degree 4).** Let $k$ be any field.

1. $0 \le \rho \le r \le 4 - d$, so $s \ge 0$.
2. These are equivalent: $\nu$ is trivial; $\rho = 0$; $r = 0$; $d = 4$. In this case $s = 0$.
3. If $\nu$ is not trivial, then $1 \le \rho \le r$, $1 \le r \le 4$ and $0 \le d \le 3$.
4. If $\rho \ge 2$, then $r \ge 2$ and $d \le 2$.

Status: elementary.

Lean: `Singularity.exists_rationalRank_eq_of_ringKrullDim_eq_one` gives the bounds $1 \le r \le n$ in rank one, and `Singularity.localUniformizationCellAlgClosed_zero_left` uses that the cell $(0, s)$ is empty. Both are proved. The lemma itself is not in Lean.

*Proof.* 1. This is Proposition 13.1.3 with $n = 4$.

2. If $\nu$ is trivial, then $\Gamma = F^\times/\mathcal{O}_\nu^\times = 0$, so $\rho = 0$, and $\kappa_\nu = F$, so $d = 4$. If $\rho = 0$, then $\Gamma$ has no convex subgroup other than $\Gamma$ itself, and $0$ is a convex subgroup, so $\Gamma = 0$. If $r = 0$, then $\Gamma \otimes_\mathbb{Z} \mathbb{Q} = 0$, and $\Gamma$ is torsion free, so $\Gamma = 0$ (proof of Lemma 13.1.5). If $\Gamma = 0$, then each nonzero element of $F$ is a unit of $\mathcal{O}_\nu$, so $\mathcal{O}_\nu = F$, and $\nu$ is trivial. So the first three conditions are equivalent. If $d = 4$, then part 1 gives $r \le 0$, so $r = 0$. Conversely $\nu$ trivial gives $d = 4$. Then $s = 4 - 0 - 4 = 0$.

3. By part 2, $\rho \ge 1$, $r \ge 1$ and $d \le 3$. Part 1 gives $\rho \le r \le 4$.

4. Part 1 gives $r \ge \rho \ge 2$, and then $d \le 4 - r \le 2$. $\square$

The next table lists each pair $(r, d)$ that Lemma 13.10.1 allows, with $s = 4 - r - d$, the ranks that the lemma allows, and the case of the proof of Theorem 13.10.2 below that treats it. A pair $(0, d)$ with $d \le 3$ does not occur, by part 2. So each nontrivial valuation has $r \ge 1$, and the cell $(0, 4)$ is empty (Lemma 13.1.5).

| $r$ | $d$ | $s$ | rank $\rho$ | case of the proof |
|---|---|---|---|---|
| 0 | 4 | 0 | 0 | A: the trivial valuation |
| 1 | 3 | 0 | 1 | C: arrow (b) |
| 1 | 2 | 1 | 1 | C: arrow (b) |
| 1 | 1 | 2 | 1 | C: arrow (b) |
| 1 | 0 | 3 | 1 | D: the cell $(1, 3)$ |
| 2 | 2 | 0 | 1 or 2 | B if $\rho = 2$; C if $\rho = 1$ |
| 2 | 1 | 1 | 1 or 2 | B if $\rho = 2$; C if $\rho = 1$ |
| 2 | 0 | 2 | 1 or 2 | B if $\rho = 2$; D: the cell $(2, 2)$ if $\rho = 1$ |
| 3 | 1 | 0 | 1 to 3 | B if $\rho \ge 2$; C if $\rho = 1$ |
| 3 | 0 | 1 | 1 to 3 | B if $\rho \ge 2$; D: the cell $(3, 1)$ if $\rho = 1$ |
| 4 | 0 | 0 | 1 to 4 | B if $\rho \ge 2$; D: the cell $(4, 0)$ if $\rho = 1$ |

### The table of the cells

The second table is the table of Section 13.1 with the source of each row. The ground field $k$ is algebraically closed of characteristic $p > 0$. "Proved here" means that this chapter writes the proof. "Known" means a theorem of the literature with the exact source. "Open" means that no proof is known.

| Class | $\rho$ | $r$ | $d$ | $s$ | Value group | Status | Source | Section |
|---|---|---|---|---|---|---|---|---|
| trivial | 0 | 0 | 4 | 0 | $0$ | proved here | the center is the generic point | 13.10 |
| arrow (a) | 2 to 4 | 2 to 4 | 0 to 2 | 0 to 2 | any | proved, with cited input; result of this project | Proposition 3.43.8, from Lemma 3.43.3 over $k$ and over $k(y_1, \dots, y_t)$, $1 \le t \le 3$ ([CP19, Theorem 1.1] or [CP08, CP09] for $m = 3$; [Lip78] for $m = 2$) | 13.5 |
| arrow (b) | 1 | 1 to 3 | 1 to 3 | 0 to 2 | any | proved here, with cited input | Corollary 13.4.7 (Lemma 3.43.4), from Lemma 3.43.3 over $k(y_1, \dots, y_d)$ ([CP19, Theorem 1.1] or [CP08, CP09] for $d = 1$; [Lip78] for $d = 2$) | 13.4 |
| $(4, 0)$ | 1 | 4 | 0 | 0 | $\mathbb{Z}^4$ | proved here; also known | Theorem 13.7.5; [KK05, Theorem 1.1] | 13.7 |
| $(3, 1)$ | 1 | 3 | 0 | 1 | $\mathbb{Z}^3$, complete case | known | [KK09, Theorem 1.5]; also Theorem 4.1.1 | 13.8, 13.9 |
| $(3, 1)$ | 1 | 3 | 0 | 1 | $\mathbb{Z}^3$, a finite distance | a claim of this project with a written proof, no outside reading; proved in Lean | Theorem 4.1.1 (Corollary 13.9.5); Lean: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` | 13.9 |
| $(3, 1)$ | 1 | 3 | 0 | 1 | not finitely generated | open: kernel K2 | Conjecture 2.7.11; claims for parts: Theorems 13.9.7 and 13.9.8 | 13.9, 13.11 |
| $(2, 2)$ | 1 | 2 | 0 | 2 | $\mathbb{Z}^2$, complete case | known | [KK09, Theorem 1.5] (Corollary 13.8.6, part 2) | 13.8 |
| $(2, 2)$ | 1 | 2 | 0 | 2 | $\mathbb{Z}^2$, a finite distance | open: kernel K3 | Conjecture 2.7.12 | 13.11 |
| $(2, 2)$ | 1 | 2 | 0 | 2 | not finitely generated | open: kernel K3 | Conjecture 2.7.12; never complete (Proposition 13.8.3, part 1) | 13.11 |
| $(1, 3)$ | 1 | 1 | 0 | 3 | $\mathbb{Z}$ | known | Proposition 13.8.3, part 3, with [KK09, Theorem 1.5] (Corollary 13.8.6, part 1) | 13.8 |
| $(1, 3)$ | 1 | 1 | 0 | 3 | not finitely generated | open: kernel K3 | Conjecture 2.7.12 | 13.11 |

In the rows of the cells, $\Gamma$ is torsion free of rational rank $r$, so $\Gamma$ is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$ (Lemma 13.9.1). The cell $(4, 0)$ has only the group $\mathbb{Z}^4$ (Lemma 13.7.1). For $r = 1$ a finitely generated group is $\mathbb{Z}$, and it is always in the complete case. So the rows of each cell cover each valuation of the cell.

Over a field $k$ that is not algebraically closed, the table has fewer known rows.

| Class, over a field $k$ of characteristic $p > 0$ | Status | Source |
|---|---|---|
| trivial, arrow (a), arrow (b) | proved, with cited input | Lemma 3.43.3 holds over each field; Proposition 3.43.8 and Lemma 3.43.4 |
| $(4, 0)$ | known | Theorem 13.7.8 ([KK05, Theorem 1.1] with a separable residue field; [Cut20, Theorem 1.1] in general) |
| complete case of $(r, 4 - r)$, $\kappa_\nu/k$ separable | known | [KK09, Theorem 1.5] (Theorem 13.8.2) |
| the rest of the cells $(3, 1)$, $(2, 2)$, $(1, 3)$ | open | no reduction to the algebraically closed case is known (Remark 13.1.11, Section 13.11) |

### The main theorem

**Theorem 13.10.2 (Theorem 13.1.7, the cells of dimension four).** Let $k$ be an algebraically closed field of characteristic $p$. Assume Conjecture 2.7.11 (kernel K2) and Conjecture 2.7.12 (kernel K3) for $k$. Then each valuation of each function field $F/k$ of transcendence degree 4 has local uniformization.

Status: a result of this project with cited input. The cited theorems are [CP19, Theorem 1.1] (or [CP08, CP09], by Lemma 13.6.7) and [Lip78] through Theorems 13.6.5 and 13.6.6 (Lemma 3.43.3), [KK05, Theorem 1.1] (or Theorem 13.7.5), [KK09, Theorem 1.5], and [Zar40] when $p = 0$. The results of this project that it uses are Proposition 13.5.5 (Proposition 3.43.8), Corollary 13.4.6 (Lemma 3.43.4) and Theorem 4.1.1. They have written proofs, they are not in a journal, and no outside expert has read them. Until an outside reading, Theorem 4.1.1 is a claim with a written proof and not an accepted theorem (the Status line of Theorem 4.1.1). Conjectures 2.7.11 and 2.7.12 are open. So the theorem does not prove local uniformization in transcendence degree 4 over any field.

Lean: `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows` is proved in the main branch of tamnd/singularity-lean. Its hypotheses are the table `Singularity.T6CellTableFour` (Remark 13.10.7), arrow (a) over each algebraically closed field of characteristic $p$ in the form `Singularity.RankOneReductionOverField k 4`, and Target T1 in dimension 4, `Singularity.LocalUniformizationDefectOneFinitelyGeneratedFour p`, for each prime $p$. Its conclusion is `Singularity.LocalUniformizationAlgClosedInDim p 4` for each prime $p$. The case $p = 0$ is not part of the Lean statement. The hypothesis on Target T1 is proved as `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds`. The final form `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable`, with the table as its only hypothesis, is proved on the main branch (tamnd/singularity-lean#808). The table has the open field `k3`, so this theorem does not prove local uniformization in dimension 4. Its field `k2` is proved in Lean, and `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` is the final form with the table built from the fields `two`, `three`, `complete` and `k3` (tamnd/singularity-lean#1094).

*Proof.* Let $\nu$ be a valuation of $F/k$, with the invariants $\rho$, $r$, $d$ and $s = 4 - r - d$. By Theorem 13.2.13 the rank $\rho$ is finite, and Lemma 13.10.1, part 1, gives $\rho \le r \le 4$.

Case 0: $p = 0$. Zariski proved that each valuation of a function field over a field of characteristic 0 has local uniformization [Zar40]. From now on $p > 0$, so $p$ is a prime.

The inputs in lower transcendence degree. Proposition 13.5.5 and Corollary 13.4.6 with $n = 4$ assume $\mathrm{LU}(p, m)$ for each $m < 4$. Recall that $\mathrm{LU}(p, m)$ is a statement about each field of characteristic $p$. By Theorem 13.6.6 (Lemma 3.43.3), $\mathrm{LU}(p, m)$ holds for each $m \le 3$. So the hypothesis of both arrows holds. We check which form of each cited theorem the arrows use, because the ground fields that occur are not algebraically closed. By Proposition 13.6.8, the proofs for $n = 4$ use $\mathrm{LU}(p, m)$ only over these fields:

- (I1) a field $k_t = k(y_1, \dots, y_t)$, purely transcendental over $k$ of transcendence degree $t$ with $1 \le t \le 3$, and $m = 4 - t$. This occurs in arrow (b) with $t = d$ and in arrow (a) for the coarsening $\nu_1$ with $t = d(\nu_1)$.
- (I2) the field $k$ itself, with $m \le 3$. This occurs in Step (ii) of arrow (a).

By Lemma 13.1.9 the field $k_t$ is not perfect, because $y_1$ is not a $p$-th power in $k_t$. So $X^p - y_1$ has no root in $k_t$, and $k_t$ is not algebraically closed either. The inputs cover these fields, as follows.

- $m = 3$, over $k_1 = k(y_1)$ or over $k$. Theorem 13.6.6 uses [CP19, Theorem 1.1] in the form for a reduced, separated, quasi-excellent Noetherian scheme of dimension at most 3. An affine model of a function field over any field is such a scheme, so this form holds over $k_1$. Alternatively, $k$ is algebraically closed, so it is perfect, and $k_1$ is finitely generated over $k$. By Lemma 13.6.7, $k_1$ is differentially finite over the perfect field $k$, and [CP08, CP09] give $\mathrm{LU}(p, 3)$ over $k_1$ and over $k$.
- $m = 2$, over $k_2 = k(y_1, y_2)$ or over $k$. Theorem 13.6.5 uses the theorem of Lipman [Lip78] in the form for a reduced excellent Noetherian scheme of dimension at most 2. An affine model of a function field over any field is excellent, so this form holds over $k_2$. The theorem of Abhyankar (Volume 3, Theorem 4.1.4) asks for an algebraically closed ground field, so it does not apply over $k_2$. Over $k$ it applies too.
- $m = 1$, over $k_3 = k(y_1, y_2, y_3)$ or over $k$. Proposition 13.6.2 holds over each field.
- $m = 0$, over $k$. Lemma 13.6.1 holds over each field.

The proofs of the arrows ask for regular centers and not for smooth centers, so these inputs in the form "regular" are enough (Remark 13.4.8 and the text after Proposition 13.6.8).

The case split. By Lemma 13.10.1, exactly one of the cases A, B, C, D below applies: either $\rho = 0$, or $\rho \ge 2$, or $\rho = 1$ and $d \ge 1$, or $\rho = 1$ and $d = 0$.

Case A: $\rho = 0$. By Lemma 13.10.1, part 2, $\nu$ is trivial, and $r = 0$, $d = 4$, $s = 0$. Then $\mathcal{O}_\nu = F$. Let $X$ be a model of $F/k$. The center of $\nu$ on $X$ is the generic point, and its local ring is the field $F$. A field is a regular local ring of dimension 0. So $\nu$ has local uniformization. Corollary 3.43.10 covers this case too, since $d = 4 \ge 1$. By Lemma 13.10.1, part 2, Case A is also the only case with $r = 0$, and the only case with $d = 4$. So in the cases B, C and D we have $r \ge 1$ and $d \le 3$.

Case B: $\rho \ge 2$. By Lemma 13.10.1, part 4, $2 \le r \le 4$ and $d \le 2$. Proposition 13.5.5 with $n = 4$ (arrow (a), Proposition 3.43.8) gives local uniformization. It asks nothing of the value group or of $d$. Its proof uses $\mathrm{LU}(p, m)$ twice. First, Corollary 13.4.6 for the coarsening $\nu_1$ uses $\mathrm{LU}(p, 4 - t)$ over $k_t$ with $t = d(\nu_1)$. Here $t \ge 1$ by Theorem 13.3.9, part 4, and $t \le 3$, because $\nu_1$ is not trivial (Proposition 13.6.8). This is (I1). Second, Step (ii) uses $\mathrm{LU}(p, m)$ with $m \le 3$ over $k$. This is (I2). Both are covered above.

Case C: $\rho = 1$ and $d \ge 1$. By Lemma 13.10.1, parts 2 and 3, $1 \le d \le 3$ and $1 \le r \le 4 - d$. Corollary 13.4.7 (Corollary 13.4.6 with $n = 4$, Lemma 3.43.4) gives local uniformization. It asks nothing of the value group. Its proof chooses $y_1, \dots, y_d \in \mathcal{O}_\nu$ whose residues are a transcendence basis of $\kappa_\nu/k$, views $\nu$ as a valuation of the function field $F/k_d$ of transcendence degree $4 - d$ (Proposition 13.4.4), and uses $\mathrm{LU}(p, 4 - d)$ over $k_d$ (Theorem 13.4.5). This is (I1) with $t = d$. For $d = 1$ the input is $\mathrm{LU}(p, 3)$ over $k(y_1)$, from [CP19, Theorem 1.1] or from [CP08, CP09]. For $d = 2$ it is $\mathrm{LU}(p, 2)$ over $k(y_1, y_2)$, from [Lip78]. For $d = 3$ it is $\mathrm{LU}(p, 1)$ over $k(y_1, y_2, y_3)$, from Proposition 13.6.2. Lemma 13.4.2 moves the regular center over $k_d$ back to a regular center over $k$.

Case D: $\rho = 1$ and $d = 0$. By Remark 13.1.6, $\kappa_\nu = k$. By Lemma 13.1.5, $1 \le r \le 4$, and $\nu$ is in the cell $(r, 4 - r)$, so $s = 4 - r$. The value $r = 0$ does not occur, because $\rho = 1$ and Lemma 13.10.1, part 2, give $\nu$ nontrivial and so $r \ge 1$. The group $\Gamma$ is torsion free of rational rank $r$, so by Lemma 13.9.1, part 2, it is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$. We split by $r$.

- D1: $r = 4$, $s = 0$. By Lemma 13.7.1, $\Gamma \cong \mathbb{Z}^4$, and $\nu$ is an Abhyankar valuation. Theorem 13.7.5 gives local uniformization. It is also [KK05, Theorem 1.1] (Theorem 2.7.6), because the residue field $k$ is separable over $k$.
- D2: $r = 3$, $s = 1$, and $\Gamma$ is finitely generated. Then $\Gamma \cong \mathbb{Z}^3$. The data satisfy the exact hypotheses of Theorem 4.1.1 with $n = 4$: the field $k$ is algebraically closed of characteristic $p > 0$, $\operatorname{trdeg}_k F = 4$, $\nu$ has rank one, $\kappa_\nu = k$, and $\Gamma \cong \mathbb{Z}^{n - 1}$. So Corollary 13.9.5 (Theorem 4.1.1 with $n = 4$) gives local uniformization. This covers both the complete case and the case of an element at a finite distance (Proposition 13.8.3, part 2).
- D3: $r = 3$, $s = 1$, and $\Gamma$ is not finitely generated. This is the hypothesis of Conjecture 2.7.11: rank one, residue field $k$, $r = 3$, a group that is not finitely generated. The conjecture, which we assume, gives local uniformization.
- D4: $r \in \{1, 2\}$, $s = 4 - r \in \{3, 2\}$, and $(F, \nu)$ is in the complete case. The field $k$ is perfect, so Theorem 13.8.5 ([KK09, Theorem 1.5]) gives local uniformization. Its hypotheses on the subfield $F_0$ hold: the group $\nu(F_0^\times)$ is free and so torsion free, and the residue field $\kappa_\nu = k$ is separable over $k$. By Proposition 13.8.3, part 1, $\Gamma \cong \mathbb{Z}^r$ here.
- D5: $r \in \{1, 2\}$, $s = 4 - r \in \{3, 2\}$, and $(F, \nu)$ is not in the complete case. This is the hypothesis of Conjecture 2.7.12: rank one, residue field $k$, $r \le 2$, not in the complete case. The conjecture, which we assume, gives local uniformization.

In case D the value $r = 4$ is D1, the value $r = 3$ is D2 or D3, and the values $r = 1$ and $r = 2$ are D4 or D5. These are all the values of $r$ that Lemma 13.1.5 allows. So the cases A to D cover each valuation of $F/k$, and each of them has local uniformization. $\square$

In case D5 with $r = 1$, the group $\Gamma$ is not finitely generated, because $\Gamma \cong \mathbb{Z}$ gives the complete case (Proposition 13.8.3, part 3). In case D5 with $r = 2$, either $\Gamma \cong \mathbb{Z}^2$ with some element at a finite distance from $k(x_1, x_2)$, or $\Gamma$ is not finitely generated (Proposition 13.8.3, parts 1 and 2). So the open hypotheses enter in exactly the rows of the table marked open.

The value group enters only in case D. Cases B and C hold for each value group, finitely generated or not. In case D the conditions are: $\Gamma \cong \mathbb{Z}^4$ always (D1); $\Gamma$ finitely generated, that is, $\Gamma \cong \mathbb{Z}^3$ (D2), or not (D3); the complete case, which forces $\Gamma \cong \mathbb{Z}^r$ (D4), or not (D5).

The proof shows more than the theorem: it shows which valuations need the open hypotheses. We state this part separately, because it holds with no open hypothesis.

**Corollary 13.10.3 (the part of the table without the kernels).** Let $k$ be an algebraically closed field of characteristic $p > 0$, let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$. Assume that $\nu$ is not in the class of Conjecture 2.7.11 and not in the class of Conjecture 2.7.12. That is, assume that $\nu$ does not have rank one, $d = 0$, $r = 3$ and a group that is not finitely generated, and that $\nu$ does not have rank one, $d = 0$, $r \le 2$ and a field outside the complete case. Then $\nu$ has local uniformization.

Status: a result of this project with cited input, with the same inputs and the same status as Theorem 13.10.2 apart from the two conjectures.

Lean: this statement is not in Lean as one theorem. Box A7 has one theorem for each cell (tamnd/singularity-lean#808): `Singularity.T6Proof.localUniformizationCellAlgClosed_four_zero` with no hypothesis, `Singularity.T6Proof.localUniformizationCellAlgClosed_three_one` with K2 (and `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_three_one_holds` with no hypothesis, tamnd/singularity-lean#1094), and `Singularity.T6Proof.localUniformizationCellAlgClosed_two_two` and `Singularity.T6Proof.localUniformizationCellAlgClosed_one_three` with the field `complete` and K3. In the Lean proof of Theorem 13.10.2 the field `k2` of `Singularity.T6CellTableFour` enters only through `Singularity.localUniformizationCellAlgClosed_defectOne` (the cell $(3, 1)$), and the field `k3` only through `Singularity.localUniformizationCellAlgClosed_of_completeCase` (the cells $(2, 2)$ and $(1, 3)$). Both are proved.

*Proof.* Follow the proof of Theorem 13.10.2 for $\nu$. Cases A, B and C use no open statement, and they use no hypothesis on the value group. In case D the valuation has rank one and $d = 0$, so it lies in exactly one of D1 to D5. Case D3 is the class of Conjecture 2.7.11, and case D5 is the class of Conjecture 2.7.12. The hypothesis excludes these two classes, so $\nu$ is in D1, D2 or D4. These cases use Theorem 13.7.5, Theorem 4.1.1 and Theorem 13.8.5, and no open statement. $\square$

**Remark 13.10.4 (the inputs and their status).** The proof of Theorem 13.10.2 uses these inputs.

1. Theorem 13.6.6 (Lemma 3.43.3): [CP19, Theorem 1.1] for $m = 3$, [Lip78] for $m = 2$ (Theorem 13.6.5), and elementary facts for $m \le 1$ (Lean: `Singularity.localUniformizationInDim_zero` and `Singularity.localUniformizationInDim_one`). It is needed over $k$ and over the fields $k(y_1, \dots, y_t)$ with $1 \le t \le 3$, which are not perfect (Remark 13.1.11, part 1, and Proposition 13.6.8). Over an algebraically closed $k$, [CP08, CP09] can replace [CP19] (Lemma 13.6.7). Lipman's theorem cannot be replaced by the theorem of Abhyankar over $k(y_1, y_2)$.
2. Proposition 13.5.5 (arrow (a), Proposition 3.43.8) and Lemma 3.43.4 (arrow (b)). Both are results of this project. Section 13.4 proves arrow (b) in full, and Section 13.5 proves arrow (a), with the gluing lemma, Lemma 13.5.2 (Lemma 3.43.5), and Theorem 13.5.6 (Theorem 3.43.9).
3. Theorem 13.7.5, or [KK05, Theorem 1.1], for the cell $(4, 0)$.
4. [KK09, Theorem 1.5] for the complete case, with Proposition 13.8.3.
5. Theorem 4.1.1 for the finitely generated part of the cell $(3, 1)$. It is a claim of this project with a written proof and no outside reading. Its parts on local uniformization and on the property M are proved in Lean.
6. [Zar40] for $p = 0$.
7. Conjectures 2.7.11 and 2.7.12, which are open.

Status: a list. It adds no claim.

Lean: this remark is not in Lean. In the Lean form of Theorem 13.10.2, items 1 and 4 are the fields `two`, `three` and `complete` of `Singularity.T6CellTableFour`, and item 7 is the fields `k2` and `k3`.

### Over a field that is not algebraically closed

Theorem 13.10.2 is only over an algebraically closed field. To reach each field of characteristic $p$, one needs the step of Remark 13.1.11, part 2. We name it.

**Definition 13.10.5 (the step from algebraically closed fields).** Let $p$ be a prime. $\mathrm{G}(p)$ is the statement: if each valuation of each function field of transcendence degree 4 over each algebraically closed field of characteristic $p$ has local uniformization, then $\mathrm{LU}(p, 4)$ holds.

Status: a definition. The statement $\mathrm{G}(p)$ is open for each prime $p$ (Remark 13.1.11, part 2, and Remark 3.43.13).

Lean: `Singularity.LocalUniformizationOfAlgClosedFour`, the statement for all primes $p$ together. It is in the main branch of tamnd/singularity-lean as a definition of type `Prop`, not as an axiom, and it has no proof.

**Corollary 13.10.6 (the cells over each field).** Let $p$ be a prime. Assume Conjectures 2.7.11 and 2.7.12 for each algebraically closed field of characteristic $p$, and assume $\mathrm{G}(p)$. Then $\mathrm{LU}(p, 4)$ holds: each valuation of each function field of transcendence degree 4 over each field of characteristic $p$ has local uniformization.

Status: a step of logic from Theorem 13.10.2, with its status. Its three hypotheses are open. So it does not prove $\mathrm{LU}(p, 4)$.

Lean: `Singularity.localUniformizationFour_of_cellTable_of_arrows` is proved in the main branch of tamnd/singularity-lean, for all primes together. Its hypotheses are `Singularity.T6CellTableFour`, arrow (a) in the form `Singularity.RankOneReductionOverField`, Target T1 in the form `Singularity.LocalUniformizationDefectOneFinitelyGeneratedFour` and the ground field statement `Singularity.LocalUniformizationOfAlgClosedFour`. Its conclusion is `Singularity.LocalUniformizationFour`. The final form `Singularity.T6Proof.localUniformizationFour_of_cellTable`, with only the table and the ground field statement as hypotheses, is proved on the main branch (tamnd/singularity-lean#808). Its hypotheses have open parts, so it does not prove $\mathrm{LU}(p, 4)$.

*Proof.* Let $k$ be an algebraically closed field of characteristic $p$. By the first hypothesis, Conjectures 2.7.11 and 2.7.12 hold for $k$. By Theorem 13.10.2, each valuation of each function field of transcendence degree 4 over $k$ has local uniformization. This holds for each such $k$, so the premise of $\mathrm{G}(p)$ holds. Then $\mathrm{G}(p)$ gives $\mathrm{LU}(p, 4)$. $\square$

By Corollary 13.5.7 (Corollary 3.43.10), $\mathrm{LU}(p, 4)$ is equivalent to $\mathrm{Core}(p, 4)$, so the conclusion is the same as the statement on valuations of rank one with an algebraic residue field over each field of characteristic $p$. The hypothesis $\mathrm{G}(p)$ is not a small step. It asks to move local uniformization down along the extension $\bar k/k$ of the ground field, and Section 13.11 explains why no known method does this.

**Remark 13.10.7 (the form in Lean).** The main branch of tamnd/singularity-lean has the structure `Singularity.T6CellTableFour` of Remark 13.1.8 in the module `T6Statements`. Its fields `two`, `three` and `complete` are the theorems of the literature in items 1 and 4 of Remark 13.10.4: `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three` over each field, and `Singularity.LocalUniformizationCompleteCase` over each algebraically closed field. They are hypotheses in Lean because the proofs of [Lip78], [CP19] and [KK09] are not formalized. The fields `k2` and `k3` are Conjectures 2.7.11 and 2.7.12, in the forms `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3` and `Singularity.LocalUniformizationNotCompleteCell p r s` with $r + s = 4$ and $r \le 2$. Lean proves the field `k2` with `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` (tamnd/singularity-lean#1094). The complete case is `Singularity.IsCompleteCase`: a dense intermediate field $F_0$ with $r + d = \operatorname{trdeg}_k F_0$. A dense subfield has the value group and the residue field of $F$ (Lemma 3.45.5, part 2), so this equation says that $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$, as in Definition 13.8.1.

The proved theorem `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows` follows the proof of Theorem 13.10.2, with these differences.

1. Arrow (a) is the hypothesis `Singularity.RankOneReductionOverField k 4`, the form of [NS14, Theorem 1.1] over a field. Proposition 13.5.5 is proved in Lean (box B5, tamnd/singularity-lean#735), and so is arrow (a) over all fields of characteristic $p$ (box A1). The form over one field follows from Proposition 13.5.5 and the fields `two` and `three` (Definition 13.12.5). The hypothesis stays in this theorem. Box A7 proves it from the fields `two` and `three` as `Singularity.T6Proof.rankOneReductionOverField_four` (tamnd/singularity-lean#808).
2. Arrow (b) is proved inside the Lean proof, as `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`, from `Singularity.localUniformizationInDim_lt_four`, which takes the fields `two` and `three`.
3. Target T1 is the hypothesis `Singularity.LocalUniformizationDefectOneFinitelyGeneratedFour p`. It is proved separately, as `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds`, and box A6 restates it for each prime as `Singularity.T6DefectOneCell.localUniformizationDefectOneFinitelyGeneratedFour_holds` (tamnd/singularity-lean#810).
4. The cell $(4, 0)$ comes from the field `complete`, through `Singularity.isCompleteCase_of_isAbhyankarValuation`: an Abhyankar valuation is in the complete case with $F_0 = F$. So the Lean proof uses [KK09] in place of Theorem 13.7.5 there.
5. The cells $(2, 2)$ and $(1, 3)$ split by the complete case, with the fields `complete` and `k3` (`Singularity.localUniformizationCellAlgClosed_of_completeCase`). The Lean proof does not need Proposition 13.8.3, part 3, because the discrete part of the cell $(1, 3)$ is a part of the complete case.

The main branch also has the proved theorem `Singularity.localUniformizationFour_of_cells`. It is a different assembly: it takes a reduction to rank one (`Singularity.RankOneReductionInDim p 4`, which `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves), local uniformization in transcendence degrees 2 and 3, and the four cells $(4, 0)$, $(3, 1)$, $(2, 2)$ and $(1, 3)$ over each field of characteristic $p$ as hypotheses, and it concludes `Singularity.LocalUniformizationFour`. Its cell hypotheses are open, and they are stronger than the hypotheses of Theorem 13.10.2. The form `Singularity.T6Proof.localUniformizationFour_of_fourCells` takes the same cells and no reduction to rank one (tamnd/singularity-lean#808).

The final form `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` of box A7 (tamnd/singularity-lean#808) has no hypothesis for items 1 and 3, and it changes item 4. Item 1 is proved by `Singularity.T6Proof.rankOneReductionOverField_of_lt`. Item 3 is proved from Target T1 inside `Singularity.T6Proof.localUniformizationCellAlgClosed_three_one`. For item 4 it uses Theorem 13.7.5, through `Singularity.T6Proof.localUniformizationCellAlgClosed_four_zero`, and not the field `complete`. Items 2 and 5 are the same.

Status: a description of Lean statements. The names `Singularity.T6CellTableFour`, `Singularity.IsCompleteCase`, `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows` and `Singularity.localUniformizationFour_of_cellTable_of_arrows` are in the main branch, and the two theorems are proved with the hypotheses above. The final forms `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` and `Singularity.T6Proof.localUniformizationFour_of_cellTable` are in the main branch, and they are proved with the table and, for the second, the ground field statement as hypotheses (tamnd/singularity-lean#808).

Lean: this remark adds no Lean statement.

### Examples

**Example 13.10.8 (one valuation for each case of the proof).** Let $k$ be algebraically closed of characteristic $p > 0$.

1. Case A. The trivial valuation of $k(x, y, z, w)$ has $\rho = 0$, $r = 0$, $d = 4$ and $s = 0$.
2. Case B. The monomial valuation of $k(x_1, x_2, x_3, x_4)$ with values in $\mathbb{Z}^4$ with the lexicographic order and $\nu(x_i) = e_i$ has $\rho = 4$, $r = 4$, $d = 0$ and $s = 0$ (Section 13.1, Exercise 1(b)). It is an Abhyankar valuation, but it is not in a cell, because its rank is not one. Arrow (a) treats it.
3. Case C. The valuation $\operatorname{ord}_x$ of Example 13.4.9 has $\rho = 1$, $r = 1$, $d = 3$ and $s = 0$. The valuation of Example 13.4.11 has $\rho = 1$, $r = 3$, $d = 1$ and $s = 0$.
4. Case D1. The monomial valuation of Example 13.7.10, with the weights $1, \sqrt 2, \sqrt 3, \sqrt 5$, is in the cell $(4, 0)$.
5. Case D2. The valuation of Example 13.9.10 is in the cell $(3, 1)$ with $\Gamma \cong \mathbb{Z}^3$.
6. Case D3. The valuation of Example 13.9.11 is in the cell $(3, 1)$ with $\Gamma = \mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$. It is in K2.
7. Case D4. The valuations of Examples 13.8.8 and 13.8.9 are in the complete case of the cells $(1, 3)$ and $(2, 2)$.
8. Case D5. The valuation of Example 13.10.9 is in the cell $(1, 3)$ with a group that is not finitely generated. It is in K3.

Status: elementary, given the examples it names.

Lean: this example is not in Lean.

**Example 13.10.9 (a valuation in K3).** Let $k$ be an algebraic closure of $\mathbb{F}_p$, let $\ell \ne p$ be a prime, and let $H = k((u^\mathbb{Q}))$ be the field of Hahn series with the valuation given by the least exponent, as in Example 3.46.17. Let $y = \sum_{i \ge 1} u^{1 - \ell^{-i}} \in H$ and $E = k(u, y)$. By Example 3.46.17, $y$ is transcendental over $k(u)$ and $\nu(E^\times) = \mathbb{Z}[1/\ell]$. The field $k$ is countable, so the algebraic closure of a field generated over $k$ by finitely many elements is countable. The ring $k[[u]] \subseteq H$ is uncountable. So there is $\varphi_1 \in k[[u]]$ that is transcendental over $E$, and then $\varphi_2 \in k[[u]]$ that is transcendental over $E(\varphi_1)$. Let $F = E(\varphi_1, \varphi_2) = k(u, y, \varphi_1, \varphi_2)$, with the restriction of the valuation of $H$. Then $\operatorname{trdeg}_k F = 4$. The value group $\Gamma$ satisfies $\mathbb{Z}[1/\ell] \subseteq \Gamma \subseteq \mathbb{Q}$, so $r = 1$, the rank is one, and $\Gamma$ is not finitely generated. The residue field lies between $k$ and the residue field $k$ of $H$, so it is $k$, and $d = 0$. So $\nu$ is in the cell $(1, 3)$ with a group that is not finitely generated. By Proposition 13.8.3, part 1, $(F, \nu)$ is not in the complete case. So $\nu$ is in the class of Conjecture 2.7.12. No case of the table gives local uniformization for it.

Status: elementary, given Example 3.46.17.

Lean: this example is not in Lean.

### Exercises

1. Show directly, without Proposition 13.1.3, that a valuation of $F/k$ with $r = 0$ is trivial. Hint: a torsion free group with $\Gamma \otimes_\mathbb{Z} \mathbb{Q} = 0$ is $0$.
2. Write the analogue of Lemma 13.10.1 and of the first table for a function field of transcendence degree 3. Explain why the analogue of Theorem 13.10.2 for $n = 3$ needs no hypothesis. Hint: Lemma 3.43.3 for $m = 3$.
3. Prove the converse of Theorem 13.10.2: if each valuation of each function field of transcendence degree 4 over $k$ has local uniformization, then Conjectures 2.7.11 and 2.7.12 hold for $k$. So, given the cited results, Theorem 13.10.2 is an equivalence. Hint: the hypotheses of Conjectures 2.7.11 and 2.7.12 describe valuations of function fields of transcendence degree 4 over $k$, so their conclusions are special cases of the premise.
4. Let $k = \mathbb{F}_p(t)$. Find the step of the proof of Theorem 13.10.2 that fails for a valuation of $k(x, y, z, w)$ with $d = 0$ and $\kappa_\nu \ne k$. Hint: Remark 13.1.6 and the hypotheses of Theorem 4.1.1.
5. In Example 13.10.9, show that no subfunction field $F_0$ of $F$ on which $\nu$ is an Abhyankar valuation is dense in $F$. Hint: Proposition 13.8.3, part 1, or the argument of Section 13.8, Exercise 4.
6. Show that the valuation of item 2 of Example 13.10.8 has the convex subgroups $0^{4-j} \times \mathbb{Z}^j$ for $0 \le j \le 4$, and find its coarsening $\nu_1$ of Section 13.3. Hint: in the lexicographic order the first coordinate decides, so a convex subgroup is a set of vectors whose first coordinates vanish. The smallest nonzero convex subgroup is $\Delta = 0^3 \times \mathbb{Z}$, and $\nu_1$ has the value group $\mathbb{Z}^4/\Delta \cong \mathbb{Z}^3$ and the residue field $k(x_4)$, so $d(\nu_1) = 1$.

### What this section does not prove

- It does not prove local uniformization in transcendence degree 4. Theorem 13.10.2 assumes the open kernels K2 and K3, and Corollary 13.10.6 assumes in addition the open statement $\mathrm{G}(p)$.
- It does not prove the cited inputs of Remark 13.10.4. Sections 13.4 to 13.9 prove some of them and cite the others.
- It does not prove resolution of singularities in characteristic $p$ in dimension 4 or more. The patching statement, Conjecture 2.7.13, is open (Section 13.11).

### Status

- Lemma 13.10.1 is elementary and proved here.
- Theorem 13.10.2 (Theorem 13.1.7) is a result of this project with cited input. It assumes Conjectures 2.7.11 and 2.7.12, which are open. Its Lean form with arrow (a) and Target T1 as extra hypotheses, `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows`, is proved. The final form `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable`, with the table as its only hypothesis, is proved (tamnd/singularity-lean#808).
- Corollary 13.10.3 is a result of this project with cited input and no open hypothesis. It is not in Lean as one theorem.
- Corollary 13.10.6 is a step of logic with three open hypotheses. Its Lean form with the same extra hypotheses, `Singularity.localUniformizationFour_of_cellTable_of_arrows`, is proved. The final form `Singularity.T6Proof.localUniformizationFour_of_cellTable` is proved with the table and the ground field statement as hypotheses (tamnd/singularity-lean#808).

### Notes and references

- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Theorem 1.1, through Lemma 3.43.3, for $\mathrm{LU}(p, 3)$ over $k$ and over $k(y_1)$.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). With [CP09], enough in place of [CP19] over an algebraically closed $k$, through Lemma 13.6.7.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Used: with [CP08], as above.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151-207. Used: $\mathrm{LU}(p, 2)$ over each field, through Volume 5, Proposition 3.1.2, in particular over the fields $k(y_1, y_2)$, which are not perfect.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, in Valuation Theory in Interaction, EMS, 2014. Cited for the Lean form of arrow (a) in Remark 13.10.7.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used: Theorem 1.1, for the cell $(4, 0)$.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, for the complete case.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), arXiv 2003.06374. Used: Theorem 1.1, through Theorem 13.7.8, for the cell $(4, 0)$ over a field with an inseparable residue field.
- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Used: local uniformization in characteristic 0, in case 0 of the proof.
