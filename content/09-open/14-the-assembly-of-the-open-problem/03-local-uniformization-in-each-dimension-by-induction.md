---
title: Local uniformization in each dimension by induction
nodes: [SG0000001F]
sources: [NS14, Tem23, Lip78, CP08, CP09, CP19, KK05, Cut20, Zar40]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Local uniformization in each dimension by induction

This section proves Layer I from the cells. The two arrows of Chapter 13 remove the valuations of rank at least 2 and the valuations with a residue field that is not algebraic. The valuations that stay are those of rank one with $d = 0$, and each of them lies in exactly one cell. Theorem 14.3.6 does this step for one ground field at a time, with local uniformization in the lower transcendence degrees as a hypothesis. Theorem 14.3.7 then removes this hypothesis by strong induction on the transcendence degree. So Layer I in dimension $n$ is equivalent to the cells $(r, s)$ with $r \ge 1$ and $r + s \le n$. For $n = 4$ the cells of lower dimension are theorems, and only the four cells of dimension 4 stay (Corollary 14.3.8).

### Setting

The setting is the one of Chapter 13. Let $p$ be a prime, let $k$ be a field of characteristic $p$, and let $F/k$ be a function field of transcendence degree $n$. A valuation $\nu$ of $F/k$ has the value group $\Gamma$, the valuation ring $\mathcal{O}_\nu$ with the maximal ideal $\mathfrak{m}_\nu$, and the residue field $\kappa_\nu$. We use local uniformization in the affine form: $\nu$ has *local uniformization* if for each finite set $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A$ of $F/k$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that the local ring $A_{\mathfrak{m}_\nu \cap A}$ is regular (Volume 3, Proposition 4.1.6). The invariants of $\nu$ are those of Definition 13.1.2: the rank $\rho$, the rational rank $r = \dim_{\mathbb{Q}} (\Gamma \otimes \mathbb{Q})$, the residue transcendence degree $d = \operatorname{trdeg}_k \kappa_\nu$, and $s = n - r - d$. By the Abhyankar inequality (Proposition 13.1.3), $\rho \le r$ and $s \ge 0$. By Theorem 13.2.13 the rank is finite.

**Definition 14.3.1 (the cell statements).** Let $p$ be a prime, and let $r \ge 1$ and $s \ge 0$.

1. $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$ is the statement of Definition 13.1.4: for each field $k$ of characteristic $p$, each valuation in the cell $(r, s)$ of each function field $F/k$ has local uniformization. The cell $(r, s)$ is the class of the valuations of rank one with $d = 0$ and rational rank $r$ of function fields of transcendence degree $r + s$.
2. $\mathrm{Cells}(p, n)$ is the statement: $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$ holds for each $r \ge 1$ and $s \ge 0$ with $r + s \le n$.
3. $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{LU}^{\mathrm{ac}}_{\mathrm{cell}}(p, r, s)$ are the statements $\mathrm{LU}(p, n)$ and $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$ with the field $k$ algebraically closed.

Lean: `Singularity.LocalUniformizationCell p r s`, `Singularity.LocalUniformizationAlgClosedInDim p n` and `Singularity.LocalUniformizationCellAlgClosed p r s`. These are definitions on main. The statement $\mathrm{Cells}(p, n)$ is not a separate definition in Lean.

The cell $(0, s)$ is empty (Lemma 13.1.5), so Definition 14.3.1 asks for $r \ge 1$. Over an algebraically closed field $k$, a residue field that is algebraic over $k$ is $k$ itself (Remark 13.1.6). So in the algebraically closed form, $d = 0$ means $\kappa_\nu = k$.

### The core and the two arrows

**Lemma 14.3.2 (the core is the union of the cells).** Let $p$ be a prime and let $n \ge 1$. Then $\mathrm{Core}(p, n)$ holds if and only if $\mathrm{LU}_{\mathrm{cell}}(p, r, n - r)$ holds for each $r$ with $1 \le r \le n$.

Status: elementary.

Lean: `Singularity.localUniformizationRankOneAlgebraicInDim_iff_cells`. It is proved.

*Proof.* A valuation $\nu$ of $\mathrm{Core}(p, n)$ has rank one, and $\kappa_\nu$ is algebraic over $k$, so $d = 0$. By Lemma 13.1.5, $1 \le r \le n$, and $\nu$ lies in the cell $(r, n - r)$. Conversely, a valuation in a cell $(r, n - r)$ has rank one and $d = 0$, so $\kappa_\nu$ is algebraic over $k$, and $\nu$ is a valuation of $\mathrm{Core}(p, n)$. So the two statements ask local uniformization for the same class of valuations. $\square$

**Proposition 14.3.3 (arrow (a), the valuations of rank at least 2).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ of rank at least 2. Then $\nu$ has local uniformization.

This is Proposition 13.5.5, which is Proposition 3.43.8. It is (R1) of the list of Section 14.1.

Status: a result of this project. The proof is new, it is not yet in a journal, and an outside expert has not read it. The statement is a form of [NS14, Theorem 1.1] for function fields (Remark 13.5.9). Temkin proves another form [Tem23, Theorem 2.3.1].

Lean: `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim`, proved, with $\mathrm{LU}(p, m)$ for $m < n$ as the hypothesis (tamnd/singularity-lean#735). It gives the reduction to rank one over all fields of characteristic $p$, `Singularity.RankOneReductionInDim p n`, for each $p$ and $n$ with no hypothesis (`Singularity.T6RankReduction.rankOneReductionInDim_holds`). The theorems of the case split over the algebraically closed fields still take the reduction over one field $k$, `Singularity.RankOneReductionOverField k n`, as a named hypothesis. This is (C5) of the list. The step of the Lean proof works over one field (`Singularity.T6RankReduction.hasLocalUniformization_of_ringKrullDim_eq_one_imp`), and for $n = 4$ `Singularity.T0GroundField.rankOneReductionOverField_four` uses it to prove this hypothesis over each field of characteristic $p$ from (C1) and (C2) (tamnd/singularity-lean#702). Box A7 gives the same step as `Singularity.T6Proof.rankOneReductionOverField_of_lt` for each $n$, with $\mathrm{LU}(p, m)$ for $m < n$ as the hypothesis, and as `Singularity.T6Proof.rankOneReductionOverField_four` for $n = 4$ (tamnd/singularity-lean#808).

**Proposition 14.3.4 (arrow (b), the residue fields that are not algebraic).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ with $d \ge 1$. Then $\nu$ has local uniformization.

This is Corollary 13.4.6, which is Lemma 3.43.4. It is (R2) of the list.

Status: a result of this project. In characteristic 0 it is a theorem of Zariski [Zar40].

Lean: `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`. It is proved.

Both arrows assume $\mathrm{LU}(p, m)$ for $m < n$ over each field of characteristic $p$, and not only over $k$. Arrow (b) uses it over a purely transcendental extension $k(y_1, \dots, y_d)$ of $k$, and arrow (a) uses it over such a field for the coarsening (Proposition 13.6.8). These fields are not perfect (Lemma 13.1.9).

### Transcendence degree at most 3

**Proposition 14.3.5 (local uniformization in transcendence degree at most 3).** Let $p$ be a prime. Then $\mathrm{LU}(p, m)$ holds for each $m \le 3$.

Node: SG0000001F · Lean: `Singularity.localUniformization_three` (the statement only)

Status: cited for $m = 2$ and $m = 3$. The case $m = 3$ rests on the theorem of Cossart and Piltant [CP08, CP09, CP19], and the case $m = 2$ on the theorem of Lipman [Lip78]. The cases $m = 0$ and $m = 1$ are elementary.

Lean: `Singularity.localUniformizationInDim_lt_four` proves the statement from `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three`, which are statements only. The form for each $m \le 3$ is `Singularity.T0Induction.localUniformizationInDim_le_three`, proved from the same two statements (tamnd/singularity-lean#702).

*Proof.* For $m = 0$ this is Lemma 13.6.1, and for $m = 1$ it is Proposition 13.6.2. For $m = 2$ it is Theorem 13.6.5, and for $m = 3$ it is Theorem 13.6.6. Theorems 13.6.5 and 13.6.6 deduce local uniformization from the resolution theorems of Lipman and of Cossart and Piltant by Lemma 13.6.4, which is also the last step of Proposition 14.2.4. $\square$

### One field at a time

**Theorem 14.3.6 (from the cells to local uniformization over one field).** Let $p$ be a prime, let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$. Assume that, for each function field $F/k$ of transcendence degree $n$ and each $r$ with $1 \le r \le n$, each valuation of $F/k$ in the cell $(r, n - r)$ has local uniformization. Then each valuation of each function field $F/k$ of transcendence degree $n$ has local uniformization.

Status: a result of this project, given Propositions 14.3.3 and 14.3.4. The case split is elementary. Arrow (a) and arrow (b) carry the status of Propositions 14.3.3 and 14.3.4.

Lean: `Singularity.localUniformizationInDim_of_cells`, over all fields of characteristic $p$ at the same time, and `Singularity.localUniformizationAlgClosedInDim_of_cells`, over all algebraically closed fields of characteristic $p$. Both are proved, with arrow (a) as a named hypothesis. For the first, the hypothesis is `Singularity.RankOneReductionInDim p n`, and `Singularity.T6RankReduction.rankOneReductionInDim_holds p n` proves it (tamnd/singularity-lean#735). For the second, it is `Singularity.RankOneReductionOverField k n` for each algebraically closed field $k$ of characteristic $p$ (Proposition 14.3.3). The form `Singularity.T6Proof.localUniformizationAlgClosedInDim_of_lt_of_cells` has no such hypothesis: it proves it from $\mathrm{LU}(p, m)$ for $m < n$ (tamnd/singularity-lean#808).

*Proof.* Let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$. The rank $\rho$ of $\nu$ is finite (Theorem 13.2.13). There are four cases.

Case 1: $\rho = 0$. Then $\nu$ is trivial, $\mathcal{O}_\nu = F$ and $\mathfrak{m}_\nu = 0$. Let $Z \subseteq F$ be finite. Choose $f_1, \dots, f_q \in F$ that generate $F$ as a field over $k$, and let $A = k[Z, f_1, \dots, f_q]$. Then $A$ is a domain of finite type over $k$ with fraction field $F$, so $A$ is an affine model of $F/k$, and $Z \subseteq A \subseteq \mathcal{O}_\nu$. The prime $\mathfrak{m}_\nu \cap A$ is $0$, and $A_{(0)} = F$ is a field. A field is a regular local ring of dimension 0. So $\nu$ has local uniformization.

Case 2: $\rho \ge 2$. Proposition 14.3.3 applies, because $\mathrm{LU}(p, m)$ holds for each $m < n$.

Case 3: $\rho = 1$ and $d \ge 1$. Proposition 14.3.4 applies, for the same reason.

Case 4: $\rho = 1$ and $d = 0$. By Lemma 13.1.5, $1 \le r \le n$, and $\nu$ lies in the cell $(r, n - r)$. By hypothesis, $\nu$ has local uniformization.

The four cases cover each valuation, because $\rho$ is a natural number, and $d \ge 1$ or $d = 0$. $\square$

Case 1 needs no hypothesis. In the Lean proof it is part of the reduction to rank one, because the trivial valuation has $d = n \ge 1$, and arrow (b) also covers it.

### The induction

**Theorem 14.3.7 (Layer I from the cells by strong induction).** Let $p$ be a prime and let $n \ge 0$. Then $\mathrm{LU}(p, m)$ holds for each $m \le n$ if and only if $\mathrm{Cells}(p, n)$ holds.

Status: a result of this project, given Propositions 14.3.3 and 14.3.4. The induction itself is elementary. This is Corollary 13.5.8 cut off at $n$, with the cells in place of $\mathrm{Core}$.

Lean: the direction from the cells is `Singularity.T0Induction.localUniformizationInDim_le_of_cells`, proved (tamnd/singularity-lean#702), with arrow (a) in each transcendence degree $m \le n$, `Singularity.RankOneReductionInDim p m`, as a named hypothesis. `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves that hypothesis. Its step for one $n$ is `Singularity.localUniformizationInDim_of_cells`. The other direction is `Singularity.localUniformizationCell_of_localUniformizationInDim` for each cell.

*Proof.* First assume $\mathrm{LU}(p, m)$ for each $m \le n$. Let $r \ge 1$ and $s \ge 0$ with $r + s \le n$. A valuation in the cell $(r, s)$ is a valuation of a function field of transcendence degree $r + s \le n$, so it has local uniformization by $\mathrm{LU}(p, r + s)$. So $\mathrm{Cells}(p, n)$ holds.

Now assume $\mathrm{Cells}(p, n)$. We prove $\mathrm{LU}(p, m)$ for each $m \le n$ by strong induction on $m$. Let $m \le n$, and assume $\mathrm{LU}(p, j)$ for each $j < m$.

If $m = 0$, then $\mathrm{LU}(p, 0)$ holds by Lemma 13.6.1. Each valuation of a finite extension of $k$ is trivial, and Case 1 of the proof of Theorem 14.3.6 applies.

Let $m \ge 1$. Let $k$ be a field of characteristic $p$. For each $r$ with $1 \le r \le m$ we have $r + (m - r) = m \le n$, so $\mathrm{LU}_{\mathrm{cell}}(p, r, m - r)$ is a part of $\mathrm{Cells}(p, n)$. So each valuation in a cell $(r, m - r)$ of each function field over $k$ has local uniformization. The induction hypothesis gives $\mathrm{LU}(p, j)$ for each $j < m$. So Theorem 14.3.6 applies with $m$ in place of $n$, and each valuation of each function field of transcendence degree $m$ over $k$ has local uniformization. This holds for each field $k$ of characteristic $p$, so $\mathrm{LU}(p, m)$ holds. $\square$

The induction must run over all fields of characteristic $p$ at each step. The step for $m$ over $k$ uses $\mathrm{LU}(p, j)$ for $j < m$ over fields $k(y_1, \dots, y_e)$, and these fields are not algebraically closed. So the induction does not work with $\mathrm{LU}^{\mathrm{ac}}$ in place of $\mathrm{LU}$ at the lower steps (Remark 14.3.10).

### Dimension 4

**Corollary 14.3.8 (Layer I in dimension 4 from the four cells).** Let $p$ be a prime. Then the following statements are equivalent.

1. $\mathrm{LU}(p, 4)$.
2. Layer I in dimension 4: $\mathrm{LU}(p, m)$ for each $m \le 4$.
3. $\mathrm{LU}_{\mathrm{cell}}(p, r, 4 - r)$ for $r = 1, 2, 3, 4$.
4. $\mathrm{LU}_{\mathrm{cell}}(p, r, 4 - r)$ for $r = 1, 2, 3$.

Status: a result of this project with cited input: (C1) and (C2) through Proposition 14.3.5, [Cut20, Theorem 1.1] through Theorem 13.7.8 for the cell $(4, 0)$, and (R1) and (R2). The three cells $(3, 1)$, $(2, 2)$ and $(1, 3)$ are open over the fields that are not algebraically closed, and also over the algebraically closed fields (Section 14.4). So the corollary does not prove $\mathrm{LU}(p, 4)$.

Lean: `Singularity.localUniformizationFour_of_cells`, for all primes at the same time. It is proved, with the reduction to rank one, the four cells and (C1) and (C2) as named hypotheses. The reduction to rank one is `Singularity.RankOneReductionInDim p 4`, which `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves (tamnd/singularity-lean#735).

*Proof.* Statement 1 gives statement 2 by Proposition 14.3.5. Statement 2 gives statement 3 by the first half of the proof of Theorem 14.3.7. Statement 3 gives statement 4, since statement 4 is a part of it. Assume statement 4. The cell $(4, 0)$ holds over each field of characteristic $p$ by Theorem 13.7.8, part 2. So $\mathrm{LU}_{\mathrm{cell}}(p, r, 4 - r)$ holds for $1 \le r \le 4$. By Proposition 14.3.5, $\mathrm{LU}(p, m)$ holds for each $m < 4$. For each field $k$ of characteristic $p$, Theorem 14.3.6 with $n = 4$ gives local uniformization of each valuation of each function field of transcendence degree 4 over $k$. So statement 1 holds. $\square$

So, given the inputs, $\mathrm{LU}(p, 4)$ asks for exactly three cells over each field. The cells of dimension at most 3 are theorems: they are parts of $\mathrm{LU}(p, m)$ for $m \le 3$.

**Corollary 14.3.9 (the form over an algebraically closed field).** Let $p$ be a prime and let $k$ be an algebraically closed field of characteristic $p$. Assume that, for each $r$ with $1 \le r \le 4$, each valuation in the cell $(r, 4 - r)$ of each function field over $k$ has local uniformization. Then each valuation of each function field of transcendence degree 4 over $k$ has local uniformization.

Status: a result of this project with cited input, as Corollary 14.3.8, without [Cut20].

Lean: `Singularity.localUniformizationAlgClosedInDim_of_cells` with $n = 4$, over all algebraically closed fields of characteristic $p$ at the same time. It is proved, with the reduction to rank one over each algebraically closed field as the named hypothesis. For $n = 4$, `Singularity.T0GroundField.rankOneReductionOverField_four` proves this hypothesis from (C1), (C2) and the Lean proof of Proposition 14.3.3, and `Singularity.T0GroundField.localUniformizationAlgClosedInDim_four_of_kernels` (Theorem 14.4.16) uses it. The form `Singularity.T6Proof.localUniformizationAlgClosedInDim_of_lt_of_cells` with $n = 4$ has no such hypothesis (box A7, tamnd/singularity-lean#808).

*Proof.* By Proposition 14.3.5, $\mathrm{LU}(p, m)$ holds for each $m < 4$, over each field of characteristic $p$. Theorem 14.3.6 with $n = 4$ applies to the field $k$. $\square$

The hypothesis of Corollary 14.3.9 is on the field $k$ only. Its proof uses $\mathrm{LU}(p, m)$ for $m \le 3$ over fields that are not algebraically closed, and Proposition 14.3.5 gives these statements over each field.

**Remark 14.3.10 (the ground field).** Three facts on the ground field enter the proof of Theorem 14.1.3.

1. Arrow (b) passes from $k$ to $k(y_1, \dots, y_d)$, and this field is not perfect, even if $k$ is algebraically closed (Lemma 13.1.9). So Proposition 14.3.5 must hold over each field. The theorems of Cossart and Piltant [CP19] and of Lipman [Lip78] hold over each field, and the older forms for a perfect field are not enough for $m = 2$ (Proposition 13.6.8).
2. The kernels K2 and K3 are stated over algebraically closed fields. So Section 14.4 reaches only $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, and the step $\mathrm{G}(p)$ is needed to reach $\mathrm{LU}(p, 4)$. Proposition 13.11.8 shows that over each field the valuations with $\rho \ge 2$ or $d \ge 1$ and the cell $(4, 0)$ need no extra step.
3. For $n \ge 5$, the step for $m = 5$ over an algebraically closed field uses $\mathrm{LU}(p, 4)$ over fields $k(y_1, \dots, y_e)$. So $\mathrm{G}(p)$, or a stronger form of the kernels, enters again at the next dimension. Section 14.7 treats this.

### Examples

**Example 14.3.11 (the case $n = 2$).** Let $k$ be a field of characteristic $p$, and let $F = k(x, y)$. The valuations of $F/k$ fall into the cases of Theorem 14.3.6 as follows.

1. The trivial valuation. Case 1 applies.
2. The valuation with values in $\mathbb{Z}^2$ with the lexicographic order and $\nu(x) = (1, 0)$, $\nu(y) = (0, 1)$. It has rank 2, and Case 2 applies (Example 14.3.12).
3. The order of vanishing along the line $x = 0$. It has rank one and $\kappa_\nu = k(y)$, so $d = 1$, and Case 3 applies.
4. The monomial valuation with $\nu(x) = 1$ and $\nu(y) = \sqrt 2$. It has rank one, $r = 2$ and $\kappa_\nu = k$, so it lies in the cell $(2, 0)$.
5. The valuation $\nu = \operatorname{ord}_t \circ \iota$, where $\iota \colon F \to k((t))$ maps $x$ to $t$ and $y$ to a power series $\varphi \in tk[[t]]$ that is transcendental over $k(t)$. It has $\Gamma = \mathbb{Z}$, $r = 1$ and $\kappa_\nu = k$, so it lies in the cell $(1, 1)$.

All of them have local uniformization, by Theorem 13.6.5. The cells $(2, 0)$ and $(1, 1)$ are parts of $\mathrm{LU}(p, 2)$.

Status: elementary, given Theorem 13.6.5 and, for part 5, Section 13.8, Exercise 1.

**Example 14.3.12 (a valuation of rank 2).** Let $\nu$ be the valuation of part 2 of Example 14.3.11. For $m \ge 1$, $\nu(x/y^m) = (1, -m) > 0$ in the lexicographic order. So $x/y^m \in \mathfrak{m}_\nu$. Let $A_m = k[x/y^m, y]$. Then $x = (x/y^m)y^m \in A_m$, so the fraction field of $A_m$ is $F$. The elements $x/y^m$ and $y$ are algebraically independent over $k$, so $A_m$ is a polynomial ring in two variables. Both generators lie in $\mathfrak{m}_\nu$, so $\mathfrak{m}_\nu \cap A_m$ is the maximal ideal $(x/y^m, y)$, and the local ring at it is regular. So for $Z = \{x/y^m\}$ the ring $A_m$ is a local uniformization. The coarsening of $\nu$ is the order of vanishing along $x = 0$, with residue field $k(y)$. Arrow (a) treats $\nu$ through this coarsening and the valuation that $\nu$ induces on $k(y)$ (Section 13.5).

Status: elementary.

**Example 14.3.13 (a divisorial valuation in transcendence degree 4).** Let $F = k(x_1, x_2, x_3, x_4)$, and let $\nu$ be the order of vanishing along $x_1 = 0$. Then $\Gamma = \mathbb{Z}$, $\rho = 1$, $\kappa_\nu = k(x_2, x_3, x_4)$, $d = 3$, $r = 1$ and $s = 0$. Case 3 of Theorem 14.3.6 applies. Here the local uniformization is direct: $\mathcal{O}_\nu = k[x_1, \dots, x_4]_{(x_1)}$, and for a finite set $Z \subseteq \mathcal{O}_\nu$ let $g$ be the product of the denominators of the elements of $Z$, written with denominators prime to $x_1$. Then $A = k[x_1, \dots, x_4, 1/g]$ contains $Z$, it lies in $\mathcal{O}_\nu$, and $A_{(x_1)} = \mathcal{O}_\nu$ is a discrete valuation ring, so it is regular.

Status: elementary.

### Exercises

1. Prove directly that the cell $(0, s)$ is empty: a valuation of rank one has $\Gamma \ne 0$, and a nonzero subgroup of $\mathbb{R}$ has rational rank at least 1.
2. Write out Theorem 14.3.7 for $n = 1$. Show that $\mathrm{Cells}(p, 1)$ is $\mathrm{LU}_{\mathrm{cell}}(p, 1, 0)$, and prove it directly. Hint: a valuation in the cell $(1, 0)$ of a function field of transcendence degree 1 is discrete, and Proposition 13.6.2 applies.
3. Show that $\mathrm{Cells}(p, n)$ holds for each $n$ if and only if $\mathrm{LU}(p, n)$ holds for each $n$. Compare with Corollary 13.5.8.
4. Let $\nu$ be the valuation of $k(x, y, z)$ that is the monomial valuation with $\nu(x) = 1$ and $\nu(y) = \sqrt 2$ on $k(x, y)$, extended to $k(x, y)(z)$ by $\nu(\sum_i a_iz^i) = \min_i \nu(a_i)$. Compute $\rho$, $r$, $d$ and $s$, and say which case of Theorem 14.3.6 applies.
5. Explain why Corollary 14.3.9 does not follow from the statement $\mathrm{LU}^{\mathrm{ac}}(p, m)$ for $m \le 3$ alone. Which step of the proof of Theorem 14.3.6 uses a field that is not algebraically closed?

### What this section does not prove

- It does not prove any cell of dimension 4 other than $(4, 0)$, and it does not prove $\mathrm{LU}(p, 4)$.
- It does not prove arrow (a) or arrow (b) again. Sections 13.4 and 13.5 contain the proofs.
- It does not prove the theorems of Lipman and of Cossart and Piltant.
- It does not prove the reduction to rank one over one field without cited input. Proposition 14.3.3 is proved in Lean (tamnd/singularity-lean#735), and the reduction over one field for $n = 4$ is proved in Lean with (C1) and (C2) as hypotheses (`Singularity.T6Proof.rankOneReductionOverField_four`, tamnd/singularity-lean#808).

### Status

- Definition 14.3.1 restates Definition 13.1.4.
- Lemma 14.3.2 is elementary and proved in Lean.
- Propositions 14.3.3 and 14.3.4 are results of this project (Chapter 13). Both are proved in Lean, Proposition 14.3.3 by tamnd/singularity-lean#735.
- Proposition 14.3.5 is cited for $m = 2$ and $m = 3$.
- Theorem 14.3.6 and Theorem 14.3.7 are results of this project, given the arrows. The case split and the induction are proved here in full. Theorem 14.3.6 is proved in Lean with arrow (a) as a hypothesis, and arrow (a) over all fields of characteristic $p$ is proved (tamnd/singularity-lean#735); the direction of Theorem 14.3.7 from the cells is proved in Lean with arrow (a) as a hypothesis (tamnd/singularity-lean#702).
- Corollaries 14.3.8 and 14.3.9 are results of this project with cited input, and they are proved in Lean with named hypotheses. They do not prove $\mathrm{LU}(p, 4)$.

### Notes and references

- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Cited: Theorem 1.1, the reduction to rank one, as the Lean hypothesis (C5) of the case split.
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160. Cited: Theorem 2.3.1, another form of the reduction to rank one.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for Proposition 14.3.5, $m = 2$, through Theorem 13.6.5.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Cited for Proposition 14.3.5, $m = 3$, over a field that is differentially finite over a perfect subfield.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Cited with [CP08].
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited: Theorem 1.1, for Proposition 14.3.5, $m = 3$, over each field, through Theorem 13.6.6.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Background for the cell $(4, 0)$ in Corollary 14.3.8.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Cited: Theorem 1.1, for the cell $(4, 0)$ over each field in Corollary 14.3.8, through Theorem 13.7.8.
- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Cited for arrow (b) in characteristic 0.
