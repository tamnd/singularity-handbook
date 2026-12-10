---
title: "Dimension n"
nodes: [SG00000006, SG0000001E, SG0000001G, SG0000001K, SG0000001X]
sources: [KK05, KK09, Cut20, Tem13, Tem08, Tem23, NS14, dJ96, Hir64, Lip78, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension n

The proof of Theorem 14.6.2 does not use the number 4 in an essential way. This section runs the same assembly in each dimension $n \ge 4$. Layer I in dimension $n$ is proved by induction on $m$ from 4 to $n$, and each step $m$ needs three open statements: two kernels over algebraically closed fields and the step $\mathrm{G}_m(p)$ from Section 14.5. Then $\mathrm{Patch}(p, n)$ gives $\mathrm{Res}(p, n)$. The section proves which parts of each cell are theorems: the Abhyankar cell, the complete case, and the finitely generated part of the cell $(m - 1, 1)$, which is Target T1 for each $r$. It names the new kernels exactly. It ends with the literature that holds in every dimension. Nothing here proves $\mathrm{Res}(p, n)$ for any $n \ge 4$ and any prime $p$.

Volume 10 treats the problem in every dimension by another method. Its main theorem gives resolution in every dimension over an F-finite field from three local statements, Statements M, F and C, and a patching theorem on the normalized link (Volume 10, Chapter 1, Resolution of singularities, and Chapter 8, The reduction to local statements). The statement $\mathrm{Res}(p, n)$ for every prime $p$ and every $n$ is the target G0 of the project. Its Lean form is the statement `Singularity.General.G0` in `Singularity/General/Targets.lean` of singularity-lean.

### Setting

We keep the setting of Sections 14.1 and 14.5. For $n \ge 0$, $\mathrm{Res}(p, n)$ is Definition 2.5.1, with the Lean form `Singularity.ResolutionInDim p n`. Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$ are those of Definition 14.1.2. The forms $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{LU}^{\mathrm{ac}}_{\mathrm{cell}}(p, r, s)$ are those of Definition 14.3.1, and $\mathrm{G}_n(p)$ is Definition 14.5.2. For a valuation $\nu$ of a function field $F/k$ we use $\rho$, $r$, $d$, $s$, $\Gamma$ and $\kappa_\nu$ as before, and the complete case of Definition 13.8.1. The definition of the complete case does not depend on the transcendence degree.

### The kernels in dimension m

**Definition 14.7.1 (the kernels in dimension $m$).** Let $p$ be a prime, let $m \ge 2$, and let $k$ be an algebraically closed field of characteristic $p$.

1. $\mathrm{K2}_m(k)$ is the statement: let $F/k$ be a function field of transcendence degree $m$, and let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r = m - 1$, such that $\Gamma$ is not finitely generated. Then $\nu$ has local uniformization.
2. $\mathrm{K3}_m(k)$ is the statement: let $F/k$ be a function field of transcendence degree $m$, and let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $1 \le r \le m - 2$, such that $(F, \nu)$ is not in the complete case. Then $\nu$ has local uniformization.
3. $\mathrm{K2}_m(p)$ and $\mathrm{K3}_m(p)$ are $\mathrm{K2}_m(k)$ and $\mathrm{K3}_m(k)$ for each algebraically closed field $k$ of characteristic $p$.

So $\mathrm{K2}_4$ is (K2) of Section 14.1 (Conjecture 14.4.3), and $\mathrm{K3}_4$ is (K3) (Conjecture 14.4.6). The statement $\mathrm{K2}_m$ is the part of the cell $(m - 1, 1)$ with a value group that is not finitely generated, and $\mathrm{K3}_m$ is the part of the cells $(r, m - r)$ with $s = m - r \ge 2$ outside the complete case.

Status: definitions. $\mathrm{K3}_m(p)$ is open for each $m \ge 4$ and each prime $p$. On paper $\mathrm{K2}_m(p)$ is open for each $m \ge 4$: Proposition 14.11.5 gives it from Theorems 5.1.1 and 7.14.1, which no outside expert has read, so under the policy of Theorem 13.9.7 they do not yet close it. Lean proves it for each $m$. For $m \le 3$ they hold, because $\mathrm{LU}(p, m)$ holds (Proposition 14.3.5).

Lean: $\mathrm{K2}_m(p)$ is `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p (m - 1)`, and $\mathrm{K3}_m(p)$ is the family `Singularity.LocalUniformizationNotCompleteCell p r (m - r)` for $1 \le r \le m - 2$. These are definitions on main. Lean proves $\mathrm{K2}_m(p)$ for each prime $p$ and each $m$ (`Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`, tamnd/singularity-lean#1094), and it stays open on paper. The family $\mathrm{K3}_m(p)$ is the statement only.

**Lemma 14.7.2 (the kernels are parts of the cells).** Let $p$ be a prime, let $m \ge 2$, and let $k$ be an algebraically closed field of characteristic $p$. A valuation of $\mathrm{K2}_m(k)$ lies in the cell $(m - 1, 1)$. A valuation of $\mathrm{K3}_m(k)$ with rational rank $r$ lies in the cell $(r, m - r)$, and $m - r \ge 2$. Conversely, if $\mathrm{LU}^{\mathrm{ac}}_{\mathrm{cell}}(p, r, m - r)$ holds for each $1 \le r \le m - 1$, then $\mathrm{K2}_m(p)$ and $\mathrm{K3}_m(p)$ hold.

Status: elementary.

Lean: `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated.of_cellAlgClosed` and `Singularity.LocalUniformizationNotCompleteCell.of_cellAlgClosed` give the converse. They are proved.

*Proof.* A valuation of $\mathrm{K2}_m(k)$ has rank one, $\kappa_\nu = k$, so $d = 0$, and $r = m - 1$. So $s = m - (m - 1) - 0 = 1$, and it lies in the cell $(m - 1, 1)$. A valuation of $\mathrm{K3}_m(k)$ has rank one, $d = 0$ and $1 \le r \le m - 2$, so $s = m - r \ge 2$. The converse follows, because each valuation of a kernel lies in one of these cells. $\square$

### The known parts of each cell

**Proposition 14.7.3 (the known parts of the cells of dimension $m$).** Let $p$ be a prime, let $m \ge 1$, and let $k$ be an algebraically closed field of characteristic $p$. Let $F/k$ be a function field of transcendence degree $m$, and let $\nu$ be a valuation of $F/k$ of rank one with $d = 0$. Then $\kappa_\nu = k$, and $\nu$ has local uniformization in each of these cases.

1. $r = m$: the Abhyankar cell $(m, 0)$. This holds over each field of characteristic $p$, not only over $k$.
2. $r = m - 1$ and $\Gamma$ is finitely generated: the finitely generated part of the cell $(m - 1, 1)$. Then $\Gamma \cong \mathbb{Z}^{m - 1}$.
3. $(F, \nu)$ is in the complete case, for any $r$.
4. $m \le 3$, for any $r$.

Status: part 1 is cited ([KK05, Theorem 1.1] over a perfect field and [Cut20, Theorem 1.1] over each field, Theorem 13.7.8). Part 2 is (R3), Theorem 14.4.2, a result of this project. Part 3 is cited ([KK09, Theorem 1.5], Theorem 13.8.2). Part 4 is Proposition 14.3.5, from (C1) and (C2).

Lean: part 1 over an algebraically closed field is `Singularity.localUniformizationCellAlgClosed_abhyankar_of_completeCase`, proved from the statement `Singularity.LocalUniformizationCompleteCase p`, and also `Singularity.localUniformizationCellAlgClosed_abhyankar_holds p m`, proved with no hypothesis (Theorem 13.7.5); over each field it is `Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable`, proved from the statement `Singularity.LocalUniformizationAbhyankarInseparable`. Part 2 is `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds p r` with $r = m - 1$. It is proved, with the standard axioms only. Part 3 is the statement `Singularity.LocalUniformizationCompleteCase p`, cited and not proved in Lean.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar_holds` (the proof of the statement `Singularity.localUniformization_abhyankar`)

*Proof.* Since $d = 0$, the field $\kappa_\nu$ is algebraic over the algebraically closed field $k$, so $\kappa_\nu = k$.

1. A valuation of rank one with $d = 0$ and $r = m$ satisfies $r + d = m = \operatorname{trdeg}_k F$, so it is an Abhyankar valuation. [Cut20, Theorem 1.1] gives local uniformization over each field. This is Theorem 13.7.8.

2. As in the proof of Lemma 14.6.1, $\Gamma$ is a finitely generated torsion free group of rational rank $m - 1$, so $\Gamma \cong \mathbb{Z}^{m - 1}$. Theorem 14.4.2 with $n = m$ applies. Its statement and its proof hold for each $n$.

3. This is [KK09, Theorem 1.5], as in Proposition 14.4.5. Its hypotheses do not depend on the transcendence degree.

4. This is part of $\mathrm{LU}(p, m)$. $\square$

**Proposition 14.7.4 (the kernels give the cells).** Let $p$ be a prime and let $m \ge 2$. Assume $\mathrm{K2}_m(p)$ and $\mathrm{K3}_m(p)$. Then $\mathrm{LU}^{\mathrm{ac}}_{\mathrm{cell}}(p, r, m - r)$ holds for each $1 \le r \le m$.

Status: a result of this project with cited input: Proposition 14.7.3 and its status.

Lean: the three cell steps are proved for general $r$ and $s$: `Singularity.localUniformizationCellAlgClosed_abhyankar_of_completeCase` for $r = m$, `Singularity.localUniformizationCellAlgClosed_defectOne` for $r = m - 1$, and `Singularity.localUniformizationCellAlgClosed_of_completeCase` for $r \le m - 2$. The case split over all $r$ for a general $m$ is not on main. For $m = 4$ it is `Singularity.localUniformizationCellAlgClosed_four_of_cellTable`, and `Singularity.T6Proof.localUniformizationCellAlgClosed_of_cellTable`, which takes the cell $(4, 0)$ from `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` with no hypothesis and Target T1 from its proof (tamnd/singularity-lean#808).

*Proof.* Let $k$ be algebraically closed of characteristic $p$, let $1 \le r \le m$, and let $\nu$ be a valuation in the cell $(r, m - r)$ of a function field $F/k$. Then $\nu$ has rank one, $d = 0$ and $\kappa_\nu = k$.

If $r = m$, Proposition 14.7.3, part 1, applies.

If $r = m - 1$: when $\Gamma$ is finitely generated, Proposition 14.7.3, part 2, applies; otherwise $\nu$ satisfies the hypotheses of $\mathrm{K2}_m(k)$.

If $1 \le r \le m - 2$: when $(F, \nu)$ is in the complete case, Proposition 14.7.3, part 3, applies; otherwise $\nu$ satisfies the hypotheses of $\mathrm{K3}_m(k)$. $\square$

For $m = 2$ the range $1 \le r \le m - 2$ is empty, and $\mathrm{K3}_2$ says nothing. For $m = 3$ the kernels hold by Proposition 14.3.5. The first dimension with open kernels is $m = 4$.

### The assembly in dimension n

**Theorem 14.7.5 (Target T0 in dimension $n$ from the kernels).** Let $p$ be a prime and let $n \ge 4$. Assume these statements.

1. For each $m$ with $4 \le m \le n$: $\mathrm{K2}_m(p)$, $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$.
2. $\mathrm{Patch}(p, n)$.

Then $\mathrm{Res}(p, n)$ holds: each variety of dimension at most $n$ over each field of characteristic $p$ has a resolution. Without part 2 of the hypotheses, Layer I in dimension $n$ holds.

Status: a result of this project with cited input. The cited input is (C1) to (C5) of Section 14.1, for each $m \le n$. The results of this project that it uses are (R1), (R2) and (R3). The hypotheses are open for each prime $p$ and each $n \ge 4$. So the theorem does not prove $\mathrm{Res}(p, n)$ for any $n \ge 4$.

Lean: `Singularity.T0Assembly.resolutionInDim_of_kernels`, proved (tamnd/singularity-lean#702), with the structure `Singularity.T0Statements.T0KernelsInDim p n` as its only hypothesis. $\mathrm{Patch}(p, n)$ is `Singularity.T0Statements.PatchInDim p n`. The fields of the structure are $\mathrm{LU}(p, 2)$, $\mathrm{LU}(p, 3)$, the reduction to rank one and the cells $(r, m - r)$ with $r \ge 1$ over each field of characteristic $p$ for $4 \le m \le n$, and $\mathrm{Patch}(p, n)$. So the cells over each field replace $\mathrm{K2}_m(p)$, $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$, as in Exercise 5. Its Layer I is `Singularity.T0Induction.localUniformizationInDim_le_of_kernels`. Also on main, the step for one $m$ over the algebraically closed fields is `Singularity.localUniformizationAlgClosedInDim_of_cells`, proved, with the reduction to rank one (C5) as a named hypothesis.

*Proof.* We prove $\mathrm{LU}(p, m)$ for each $m \le n$ by strong induction on $m$.

For $m \le 3$, $\mathrm{LU}(p, m)$ holds by Proposition 14.3.5. It needs no hypothesis.

Let $4 \le m \le n$, and assume $\mathrm{LU}(p, j)$ for each $j < m$. Let $k$ be an algebraically closed field of characteristic $p$. By Proposition 14.7.4 with $\mathrm{K2}_m(p)$ and $\mathrm{K3}_m(p)$, each valuation in each cell $(r, m - r)$ with $1 \le r \le m$ of each function field over $k$ has local uniformization. Theorem 14.3.6 with $n$ replaced by $m$ applies to the field $k$, since $\mathrm{LU}(p, j)$ holds for $j < m$ over each field. So each valuation of each function field of transcendence degree $m$ over $k$ has local uniformization. This holds for each such $k$, so $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds. Then $\mathrm{G}_m(p)$ gives $\mathrm{LU}(p, m)$.

This proves Layer I in dimension $n$. It is the premise of $\mathrm{Patch}(p, n)$, so $\mathrm{Patch}(p, n)$ gives $\mathrm{Res}(p, n)$. $\square$

For $n = 4$, Theorem 14.7.5 is Theorem 14.6.2. For $n = 5$ the hypotheses are $\mathrm{K2}_4$, $\mathrm{K3}_4$, $\mathrm{G}_4$, $\mathrm{K2}_5$, $\mathrm{K3}_5$, $\mathrm{G}_5$ and $\mathrm{Patch}(p, 5)$.

**Proposition 14.7.6 (the converse in dimension $n$).** Let $p$ be a prime and let $n \ge 4$. If $\mathrm{Res}(p, n)$ holds, then all the hypotheses of Theorem 14.7.5 hold.

Status: elementary, given Proposition 14.2.4.

Lean: this statement is not in Lean.

*Proof.* By Proposition 14.2.4, $\mathrm{Res}(p, n)$ gives $\mathrm{LU}(p, m)$ for each $m \le n$. Let $4 \le m \le n$. The conclusions of $\mathrm{K2}_m(k)$ and $\mathrm{K3}_m(k)$ are cases of $\mathrm{LU}(p, m)$, so they hold. The conclusion of $\mathrm{G}_m(p)$ is $\mathrm{LU}(p, m)$, which holds, so $\mathrm{G}_m(p)$ holds. The conclusion of $\mathrm{Patch}(p, n)$ is $\mathrm{Res}(p, n)$, which holds by hypothesis. $\square$

**Corollary 14.7.7 (consequences in dimension $n$).** Let $p$ be a prime and let $n \ge 4$. Assume the hypotheses of Theorem 14.7.5. Then P1 holds in $n$ variables (Conjecture 1.5.1), and each integral variety of dimension at most $n$ over a field of characteristic $p$ has a regular alteration that is a resolution.

Node: SG0000001X · Lean: `Singularity.purelyInseparableHypersurfaceResolution_of_resolutionInDim`

Status: elementary, given Theorem 14.7.5, Lemma 14.6.4 and Lemma 14.6.6. The hypotheses are open.

Lean: `Singularity.purelyInseparableHypersurfaceResolution_of_resolutionInDim` and `Singularity.regularAlterationInDim_of_resolutionInDim` derive the two claims from `Singularity.ResolutionInDim p n`. Both are proved.

*Proof.* Theorem 14.7.5 gives $\mathrm{Res}(p, n)$. Corollary 14.6.7 and Corollary 14.6.5, with $n$ in place of 4, give the claims. $\square$

### Why the ground field enters at each step

**Remark 14.7.8 (the step $\mathrm{G}_m$ at each level).** The induction of Theorem 14.7.5 needs $\mathrm{G}_m(p)$ for each $m$ with $4 \le m \le n$, not only for $m = n$.

1. The step $m + 1$ over an algebraically closed field $k$ uses arrow (b), Proposition 14.3.4. It applies $\mathrm{LU}(p, j)$ for $j \le m$ over the fields $k(y_1, \dots, y_e)$, which are not perfect (Lemma 13.1.9). So $\mathrm{LU}^{\mathrm{ac}}(p, m)$ is not enough, and $\mathrm{LU}(p, m)$ over all fields is needed. This is Remark 14.3.10, part 3.
2. Arrow (a), Proposition 14.3.3, also uses $\mathrm{LU}(p, j)$ for $j < m + 1$ over fields that are not algebraically closed: the residue fields of the valuations in the composition.
3. One can avoid the steps $\mathrm{G}_m(p)$ only with a stronger form of the kernels: the statements $\mathrm{LU}_{\mathrm{cell}}(p, r, m - r)$ over each field. Over a field that is not algebraically closed, a valuation with $d = 0$ can have $\kappa_\nu \ne k$, and Lemma 14.7.2 and Proposition 14.7.3, part 2, are stated only for $\kappa_\nu = k$. Over each field, Proposition 13.11.8 has the analogue in dimension $m$ given $\mathrm{LU}(p, j)$ for $j < m$: arrows (a) and (b), the cell $(m, 0)$ by [Cut20, Theorem 1.1], and the complete case with $\kappa_\nu/k$ separable by [KK09, Theorem 1.5]. So $\mathrm{G}_m(p)$ reduces to the cells $(r, m - r)$ with $1 \le r \le m - 1$, as Proposition 14.5.18 does for $m = 4$.
4. The results of Section 14.5 hold in each dimension $m$: Corollary 14.5.10 keeps the cell, and Proposition 14.5.12 moves a model from $\bar k$ to a finite extension of $k$. The open part is the descent $\mathrm{D}^{\mathrm{c}}_m(p)$ of Definition 14.5.13. By Proposition 14.5.14, $\mathrm{D}^{\mathrm{c}}_m(p)$ implies $\mathrm{G}_m(p)$.

Status: a summary of the proofs of Sections 14.3 and 14.5. It adds no claim.

Lean: this statement is not in Lean.

### The new kernels in dimension n

**Remark 14.7.9 (the exact list of open statements in dimension $n$).** By Theorem 14.7.5 and Proposition 14.7.6, given the cited input and (R1) to (R3), $\mathrm{Res}(p, n)$ for $n \ge 4$ is equivalent to the following list.

1. The cells with $s \ge 2$ outside the complete case: $\mathrm{K3}_m(p)$ for $4 \le m \le n$. In dimension $m$ these are $m - 2$ cells, $(r, m - r)$ for $1 \le r \le m - 2$.
2. The defect one cells that are not finitely generated: $\mathrm{K2}_m(p)$ for $4 \le m \le n$, one cell $(m - 1, 1)$ in each dimension.
3. The ground field: $\mathrm{G}_m(p)$ for $4 \le m \le n$.
4. Patching in dimension $n$: $\mathrm{Patch}(p, n)$.

So dimension $n$ has $3(n - 3) + 1$ open statements in this form. The finitely generated part of each cell $(m - 1, 1)$ is not on the list, because Target T1 holds for each $r$ (Proposition 14.7.3, part 2). The cell $(m, 0)$ is not on the list, because of [Cut20]. The complete case in each cell is not on the list, because of [KK09, Theorem 1.5]. Theorem 14.11.10 removes the items $\mathrm{K2}_m(p)$ from the list, given Theorems 5.1.1 and 7.14.1, and leaves $2(n - 3) + 1$ statements.

Status: a consequence of Theorem 14.7.5 and Proposition 14.7.6. It adds no claim.

Lean: this statement is not in Lean. `Singularity.T0Assembly.resolutionInDim_of_kernels` takes the cells over each field as its hypotheses, not this list (tamnd/singularity-lean#702). The direction from the shorter list of Theorem 14.11.10 to $\mathrm{Res}(p, n)$ is `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, proved for each prime $p$ and each $n$ (tamnd/singularity-lean#1113).

**Remark 14.7.10 (patching in the top dimension only).** $\mathrm{Patch}(p, n)$ does not imply $\mathrm{Patch}(p, n - 1)$ by a formal argument. If $\mathrm{Patch}(p, n)$ and Layer I in dimension $n$ hold, then $\mathrm{Res}(p, n)$ holds, and $\mathrm{Res}(p, n)$ contains $\mathrm{Res}(p, n - 1)$. But the premise of $\mathrm{Patch}(p, n - 1)$ is Layer I in dimension $n - 1$ only, and $\mathrm{Patch}(p, n)$ says nothing without Layer I in dimension $n$. So Theorem 14.7.5 asks for patching in the top dimension only, and it obtains the lower dimensions from the conclusion.

Status: elementary.

Lean: this statement is not in Lean.

### The literature in each dimension

**Remark 14.7.11 (what is known in each dimension).** The following theorems hold in each dimension $n$ and each characteristic. None of them proves $\mathrm{LU}(p, n)$ or $\mathrm{Res}(p, n)$ for any $n \ge 4$ and any prime $p$.

1. Abhyankar valuations. Each Abhyankar valuation of a function field has local uniformization: [KK05, Theorem 1.1] when $\kappa_\nu/k$ is separable, and [Cut20, Theorem 1.1] over each field. This is the cell $(n, 0)$, and more generally each valuation with $r + d = n$.
2. The complete case. [KK09, Theorem 1.5] gives local uniformization in the complete case, under conditions on $\Gamma$ and $\kappa_\nu$ that hold over an algebraically closed field.
3. Local uniformization after a finite extension. Each place of a function field has local uniformization after a finite extension of the function field [KK09]. Temkin proves that the extension can be chosen purely inseparable [Tem13, Theorem 1.3.2] (Theorem 2.7.15). No known argument descends local uniformization along such an extension (Remark 3.43.13, Proposition 13.11.9).
4. Regular alterations. Each integral variety over a field has an alteration with a regular source [dJ96, Theorem 4.1] (Theorem 2.3.8). This is the weak form of $\mathrm{Res}(p, n)$ of Corollary 14.6.5, and it holds in each dimension.
5. The reduction to rank one. [NS14, Theorem 1.1] reduces local uniformization to valuations of rank one, and [Tem23, Theorem 2.3.1] gives another form. In this chapter it is (C5), and arrow (a) is the proof of this project.
6. Characteristic 0. Hironaka proves resolution in each dimension in characteristic 0 [Hir64], and Temkin extends it to quasi-excellent schemes over $\mathbb{Q}$ [Tem08]. These results do not apply in characteristic $p$.
7. Low dimension. In characteristic $p$, resolution holds in dimension 2 [Lip78] and in dimension 3 ([CP19], Theorem 2.1.4). So $\mathrm{Res}(p, n)$ holds for $n \le 3$, and the first open case is $n = 4$.

Status: a summary of the cited results with their status. It adds no claim.

Lean: these statements are not in Lean as one statement. The node lines below name the Lean statements of parts 1, 3 and 4.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar_holds` (the proof of the statement `Singularity.localUniformization_abhyankar`)

Node: SG0000001G · Lean: `Singularity.localUniformization_inseparable` (the statement only)

Node: SG0000001K · Lean: `Singularity.deJongAlteration` (the statement only)

### Examples

**Example 14.7.12 (one valuation in each cell of dimension $m$).** Let $m \ge 2$, let $k$ be a field, and let $\alpha = 2^{1/m} \in \mathbb{R}$. The polynomial $X^m - 2$ is irreducible over $\mathbb{Q}$ by the criterion of Eisenstein at 2, so $1, \alpha, \dots, \alpha^{m - 1}$ are linearly independent over $\mathbb{Q}$. Let $1 \le r \le m$. The construction of Lemma 14.4.10 with $4$ replaced by $m$ gives a function field $F_r = k(x_1, \dots, x_r, y_1, \dots, y_{m - r})$ and a valuation $\nu$ with $\Gamma = \mathbb{Z} + \mathbb{Z}\alpha + \dots + \mathbb{Z}\alpha^{r - 1} \cong \mathbb{Z}^r$, rank one and $\kappa_\nu = k$, in the complete case. The proof of Lemma 14.4.10 holds word for word, with $m - r$ power series $\varphi_j$ from Section 13.8, Exercise 1, and with the linear independence of $1, \alpha, \dots, \alpha^{m - 1}$ in place of part 1. So $\nu$ lies in the cell $(r, m - r)$, and Proposition 14.7.3 gives local uniformization over an algebraically closed $k$, by part 3, and also by part 1 for $r = m$ and by part 2 for $r = m - 1$. As in dimension 4, these valuations do not reach the kernels.

Status: elementary, given Lemma 14.4.10.

**Example 14.7.13 (a valuation of $\mathrm{K2}_5$ from one of $\mathrm{K2}_4$).** Let $k$ be algebraically closed of characteristic $p$, let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$ in kernel K2, as in Example 13.9.11. Let $F' = F(w)$ with $w$ transcendental over $F$, and let $\nu'$ be the valuation of $F'$ given by $\nu'(\sum_i a_i w^i) = \min_i (\nu(a_i) + i\beta)$ with $\beta \in \mathbb{R}$ outside the divisible hull $\mathbb{Q}\Gamma$ of $\Gamma$. Such a $\beta$ exists, because $\mathbb{Q}\Gamma$ is countable and $\mathbb{R}$ is not. Then $\nu'$ has rank one, value group $\Gamma + \mathbb{Z}\beta$, rational rank 4 and residue field $k$, as in part 2 of the proof of Lemma 14.4.10. Its value group is not finitely generated, because $\Gamma$ is not. So $\nu'$ satisfies the hypotheses of $\mathrm{K2}_5(k)$. Thus each dimension $m \ge 4$ has valuations in $\mathrm{K2}_m$.

Status: elementary, given Example 13.9.11 for the existence of $\nu$. The claim that $\nu'$ is a valuation is Exercise 2.

**Example 14.7.14 (the count for $n = 5$ and $n = 6$).** For $n = 5$ the list of Remark 14.7.9 has 7 statements: $\mathrm{K2}_4$, $\mathrm{K3}_4$, $\mathrm{G}_4$, $\mathrm{K2}_5$, $\mathrm{K3}_5$, $\mathrm{G}_5$ and $\mathrm{Patch}(p, 5)$. Here $\mathrm{K3}_5$ covers the three cells $(3, 2)$, $(2, 3)$ and $(1, 4)$ outside the complete case, and $\mathrm{K2}_5$ covers the part of the cell $(4, 1)$ with a value group that is not finitely generated. For $n = 6$ the list has 10 statements.

Status: elementary.

### Exercises

1. Let $k$ be algebraically closed, and let $\nu$ be a valuation of rank one of $k(x, y)/k$ with $\Gamma \cong \mathbb{Z}$ and $\kappa_\nu = k$. Show that $\nu$ is not divisorial, so arrow (b) does not apply to it, and that Proposition 14.7.3, parts 2 and 4, both give local uniformization for it.
2. In Example 14.7.13, prove that $\nu'$ is a valuation with the stated value group and residue field. Hint: the values $\nu(a_i) + i\beta$ with $a_i \ne 0$ are distinct, since $\beta \notin \mathbb{Q}\Gamma$.
3. Show that the number of cells $(r, s)$ with $r \ge 1$ and $r + s = m$ is $m$, and that exactly $m - 2$ of them have $s \ge 2$. Deduce the count $3(n - 3) + 1$ of Remark 14.7.9.
4. Write out the hypotheses of the Lean statement `Singularity.T0Assembly.resolutionInDim_of_kernels` for $n = 5$. Compare them with the list of Remark 14.7.9 in the notation of the Lean definitions of Definition 14.7.1.
5. Show that Theorem 14.7.5 remains true if, for each $m$ with $4 \le m \le n$, the three statements $\mathrm{K2}_m(p)$, $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$ are replaced by the statements $\mathrm{LU}_{\mathrm{cell}}(p, r, m - r)$ over each field, for $1 \le r \le m - 1$. Hint: use Theorem 14.3.6 over each field $k$ and Proposition 14.7.3, part 1.
6. Let $m \ge 4$. Show that $\mathrm{D}^{\mathrm{c}}_m(p)$, $\mathrm{K2}_m(p)$ and $\mathrm{K3}_m(p)$, together with $\mathrm{LU}(p, j)$ for $j < m$, give $\mathrm{LU}(p, m)$. Hint: use Proposition 14.7.4, Theorem 14.3.6 and Proposition 14.5.14, part 1.

### What this section does not prove

- It does not prove $\mathrm{Res}(p, n)$, $\mathrm{LU}(p, n)$ or $\mathrm{LU}^{\mathrm{ac}}(p, n)$ for any $n \ge 4$ and any prime $p$.
- It does not prove any of the statements $\mathrm{K2}_m(p)$, $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$ for $m \ge 4$, or $\mathrm{Patch}(p, n)$ for $n \ge 4$.
- It does not claim that the kernels in dimension $m + 1$ are harder than those in dimension $m$, or that they imply them.

### Status

- Definition 14.7.1 is a definition. The kernels are open on paper for $m \ge 4$. Lean proves $\mathrm{K2}_m(p)$ for each $m$, and Section 14.11 removes it from the list of Remark 14.7.9 relative to Theorems 5.1.1 and 7.14.1.
- Lemma 14.7.2 and Proposition 14.7.6 are elementary.
- Propositions 14.7.3 and 14.7.4 are results with cited input. Part 2 of Proposition 14.7.3 is Target T1, a result of this project that no outside expert has read.
- Theorem 14.7.5 and Corollary 14.7.7 are results of this project with cited input. Their hypotheses are open. A form of Theorem 14.7.5 with the cells over each field as hypotheses is proved in Lean.
- Remarks 14.7.8 to 14.7.11 and Examples 14.7.12 to 14.7.14 add no claim beyond the cited results.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: Theorem 1.1, in Proposition 14.7.3 and Remark 14.7.11.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Used: Theorem 1.1, the cell $(m, 0)$ over each field.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, the complete case, and the main theorem, in Remark 14.7.11.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Used: Theorem 1.3.2, in Remark 14.7.11.
- [dJ96] A. J. de Jong, Smoothness, semi-stability and alterations, Publ. Math. IHES 83 (1996). Used: Theorem 4.1, in Remark 14.7.11.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used: Theorem 1.1, (C5).
- [Tem23] M. Temkin, arXiv 2301.09160. Used: Theorem 2.3.1, another form of (C5).
- [Tem08] M. Temkin, Desingularization of quasi-excellent schemes in characteristic zero, Adv. Math. 219 (2008). Cited in Remark 14.7.11 for characteristic 0.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero, Ann. of Math. 79 (1964). Cited in Remark 14.7.11 for characteristic 0.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: (C1), and Remark 14.7.11 for dimension 2.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: (C2), through Theorem 2.1.4.
