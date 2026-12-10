---
title: The cells of dimension four and the targets
nodes: [SG0000001E]
sources: [KK05, KK09, Cut20, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The cells of dimension four and the targets

By Corollary 14.3.9, local uniformization in transcendence degree 4 over an algebraically closed field $k$ is equivalent to the four cells $(4, 0)$, $(3, 1)$, $(2, 2)$ and $(1, 3)$ over $k$. This section treats the four cells one at a time. The cell $(4, 0)$ is a theorem of the literature. The cell $(3, 1)$ splits by the value group: the finitely generated part is Target T1, and the other part is kernel K2. The cells $(2, 2)$ and $(1, 3)$ split by the complete case: the complete part is a theorem of Knaf and Kuhlmann, and the other part is kernel K3. For each kernel the section says which targets of this volume are routes toward it. Theorem 14.4.8 and Proposition 14.4.9 prove that Layer I over an algebraically closed field is equivalent to K2 and K3. Lemma 14.4.10 builds one explicit valuation in each cell, and the examples check local uniformization on it. Theorem 14.4.16 and Proposition 14.4.17 give the sharp form: given Theorem 13.9.7, the only open part of the cell $(3, 1)$ is the wild part of K2.

### Setting

Let $p$ be a prime and let $k$ be an algebraically closed field of characteristic $p$, unless we say otherwise. Let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$ with the invariants of Section 14.3. A valuation in a cell has rank one, so $\Gamma$ embeds in $\mathbb{R}$ as an ordered group. It has $d = 0$, so $\kappa_\nu = k$ (Remark 13.1.6). The valued field $(F, \nu)$ is in the *complete case* if there is a subfunction field $F_0$ of $F/k$ such that $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$ and $F_0$ is dense in $F$ (Definition 13.8.1).

### The cell (4, 0)

**Proposition 14.4.1 (the cell $(4, 0)$).** Let $p$ be a prime. Then $\mathrm{LU}_{\mathrm{cell}}(p, 4, 0)$ holds: each valuation in the cell $(4, 0)$ of each function field over each field of characteristic $p$ has local uniformization.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar_holds` (the proof of the statement `Singularity.localUniformization_abhyankar`)

Status: a theorem of the literature. Over a field $k$ with $\kappa_\nu/k$ separable, for example over an algebraically closed field, it is [KK05, Theorem 1.1] (Corollary 13.7.7). Over each field it is [Cut20, Theorem 1.1] (Theorem 13.7.8). Over an algebraically closed field, Theorem 13.7.5 gives a proof of this project, which an outside expert has not read. This is (C3) of the list.

Lean: over the algebraically closed fields, `Singularity.localUniformizationCellAlgClosed_abhyankar_of_localUniformization_abhyankar` derives the cell from the statement of Knaf and Kuhlmann, and `Singularity.localUniformizationCellAlgClosed_abhyankar_of_completeCase` derives it from the complete case. Over each field, `Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable` derives it from the statement `Singularity.LocalUniformizationAbhyankarInseparable` of [Cut20]. All three are proved, and the statements they start from are hypotheses. The library proves the statement of Knaf and Kuhlmann (`Singularity.localUniformization_abhyankar_holds`), so over each perfect field `Singularity.hasLocalUniformization_of_cell_of_perfectField` gives each valuation of the cell local uniformization with no hypothesis. Theorem 13.7.5, the proof of this project over an algebraically closed field, is `Singularity.localUniformizationCellAlgClosed_abhyankar_holds`. It is proved for each prime $p$ with no hypothesis (tamnd/singularity-lean#728). So in Lean the cell $(4, 0)$ over the algebraically closed fields needs no cited statement.

*Proof.* A valuation in the cell $(4, 0)$ has $r + d = 4 + 0 = 4 = \operatorname{trdeg}_k F$, so it is an Abhyankar valuation. Theorem 13.7.8, part 2, gives local uniformization over each field. Over an algebraically closed field, there is a second proof from (C4): an Abhyankar valuation is in the complete case with $F_0 = F$, since each field is dense in itself. $\square$

### The cell (3, 1): Target T1 and kernel K2

**Theorem 14.4.2 (Target T1).** Let $k$ be an algebraically closed field of characteristic $p$, and let $F/k$ be a function field of transcendence degree $n$. Let $\nu$ be a valuation of $F/k$ of rank one with residue field $k$ and with $\Gamma \cong \mathbb{Z}^{n - 1}$. Then $\nu$ has local uniformization.

This is Theorem 4.1.1, in the form of Theorem 13.9.4. It is (R3) of the list.

Status: a result of this project with cited input, listed in the Status line of Theorem 4.1.1. It is not in a journal, and no outside expert has read it.

Lean: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`, and for $n = 4$ `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds`. Both are proved. The Lean statement asks for a finitely generated group of rational rank $n - 1$, which is the same by Lemma 13.9.1.

**Conjecture 14.4.3 (kernel K2).** Let $k$ be an algebraically closed field of characteristic $p$, and let $F/k$ be a function field of transcendence degree 4. Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r = 3$, such that $\Gamma$ is not finitely generated. Then $\nu$ has local uniformization.

This is Conjecture 13.11.2, which is Conjecture 2.7.11 and Conjecture 13.9.6.

Status: open for each prime $p$, in the sense of the policy of Theorem 13.9.7. Theorems 13.9.7 and 7.14.1 give written proofs of its two parts, and no outside expert has read them.

Lean: `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`. It is the field `k2` of `Singularity.T6CellTableFour`. Lean proves it for each prime $p$ (`Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`, tamnd/singularity-lean#1094), and Proposition 14.8.9 shows that it is the statement above.

The targets of this volume that serve kernel K2 are these. By Lemma 13.9.3, K2 has a tame part, with $e(\Gamma) = 3$, and a wild part, with $e(\Gamma) \le 2$. Target T2 (Theorem 5.1.1 with $m = 3$, Theorem 13.9.7) covers the tame part, and it is a claim of this project that no outside expert has read. For a prime $p$ its Lean statement is proved in Lean (tamnd/singularity-lean#698, Section 5.18), as a result of this project. Target T3 (Theorem 7.1.3 with $m = 3$, Theorem 13.9.8) covers the wild part under the hypothesis (UP$_3$). Theorem 7.14.1 proves (UP$_3$) and T3($3$) in this text, as a result of this project that no outside expert has read. So, under the policy of Theorem 13.9.7, they do not yet close the row K2. The Lean form of (UP$_3$), `Singularity.StepByPthRootProblem p 3`, is proved in Lean with no named hypothesis (tamnd/singularity-lean#1035). The Lean line of Problem 6.11.13 says how it relates to (UP$_3$). The Lean form of Target T3 is proved in Lean with no named hypothesis (tamnd/singularity-lean#1065). Proposition 13.9.9 puts the two parts together: Theorem 13.9.7 and Target T3($3$), or Theorem 13.9.7 and (UP$_3$), give K2. Target T7 for $n = 4$ in the cell 4 is equivalent to K2 (Theorem 11.9.3, part 1). So T7 is not a smaller problem than K2. It is the same problem, stated as one step of degree $p$.

**Proposition 14.4.4 (the cell $(3, 1)$ and kernel K2).** Let $k$ be an algebraically closed field of characteristic $p$. Then each valuation in the cell $(3, 1)$ of each function field over $k$ has local uniformization if and only if Conjecture 14.4.3 holds for $k$.

Status: a step of logic, given Theorem 14.4.2.

Lean: `Singularity.localUniformizationCellAlgClosed_defectOne` (Target T1 and K2 give the cell) and `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated.of_cellAlgClosed` (the cell gives K2). Both are proved, over all algebraically closed fields of characteristic $p$ at the same time. The equivalence itself is `Singularity.T0DefectOne.localUniformizationCellAlgClosed_defectOne_iff`, proved for each prime $p$ with no hypothesis, since Target T1 is proved in Lean (`Singularity.T6DefectOneCell.hasLocalUniformization_defectOne_of_finite`). The cell $(3, 1)$ is `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_three_one_holds`, proved for each prime $p$ with no hypothesis (tamnd/singularity-lean#1094).

*Proof.* A valuation of Conjecture 14.4.3 has rank one, $\kappa_\nu = k$, so $d = 0$, and $r = 3$, in transcendence degree 4. So it lies in the cell $(3, 1)$, and the cell gives the conjecture. Conversely, assume Conjecture 14.4.3 for $k$, and let $\nu$ be in the cell $(3, 1)$ of a function field $F/k$. Then $\kappa_\nu = k$ (Remark 13.1.6). If $\Gamma$ is not finitely generated, Conjecture 14.4.3 applies. If $\Gamma$ is finitely generated, then $\Gamma$ is torsion free, because it is an ordered group, so $\Gamma \cong \mathbb{Z}^q$ for some $q$. The rational rank of $\mathbb{Z}^q$ is $q$, so $q = r = 3 = 4 - 1$. Theorem 14.4.2 with $n = 4$ applies. $\square$

### The cells (2, 2) and (1, 3): the complete case and kernel K3

**Proposition 14.4.5 (the complete parts of the cells $(2, 2)$ and $(1, 3)$).** Let $k$ be an algebraically closed field of characteristic $p$, and let $\nu$ be a valuation in the cell $(2, 2)$ or $(1, 3)$ of a function field $F/k$.

1. If $(F, \nu)$ is in the complete case, then $\nu$ has local uniformization.
2. If $\nu$ is in the cell $(1, 3)$ and $\Gamma \cong \mathbb{Z}$, then $(F, \nu)$ is in the complete case.
3. If $\Gamma$ is not finitely generated, then $(F, \nu)$ is not in the complete case.

Status: part 1 is a theorem of the literature [KK09, Theorem 1.5], through Theorem 13.8.2. This is (C4) of the list. Parts 2 and 3 are Proposition 13.8.3, which is elementary. This is Corollary 13.8.6.

Lean: part 1 is `Singularity.LocalUniformizationCompleteCase p` (the statement only), the field `complete` of `Singularity.T6CellTableFour`. Parts 2 and 3 are not in Lean.

*Proof.* Part 1. Let $F_0$ be as in the complete case. The field $F_0$ is dense in $F$, so $\nu(F_0^\times) = \Gamma$ and the residue field of $F_0$ is $\kappa_\nu = k$: for $f \in F^\times$ choose $f_0 \in F_0$ with $\nu(f - f_0) > \nu(f)$, and then $\nu(f_0) = \nu(f)$, and $f$ and $f_0$ have the same residue if $\nu(f) = 0$. So $\nu(F_0^\times) = \Gamma$ is torsion free, the residue extension $k/k$ is separable, and $\nu$ is trivial on $k$. These are the hypotheses of Theorem 13.8.2 for the Abhyankar valuation $\nu|_{F_0}$. It gives a model of $F/k$ that is smooth at the center of $\nu$ and contains a given finite set $Z \subseteq \mathcal{O}_\nu$ in the local ring at the center. A smooth local ring is regular, so $\nu$ has local uniformization (Volume 3, Proposition 4.1.6). Parts 2 and 3 are Corollary 13.8.6, parts 1 and 3. $\square$

**Conjecture 14.4.6 (kernel K3).** Let $k$ be an algebraically closed field of characteristic $p$, and let $F/k$ be a function field of transcendence degree 4. Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r \le 2$, such that $(F, \nu)$ is not in the complete case. Then $\nu$ has local uniformization.

This is Conjecture 13.11.4, which is Conjecture 2.7.12.

Status: open for each prime $p$.

Lean: `Singularity.LocalUniformizationNotCompleteCell p r s` for $(r, s) = (2, 2)$ and $(1, 3)$ (the statement only). It is the field `k3` of `Singularity.T6CellTableFour`.

By Proposition 13.11.5, K3 has three parts: $r = 1$ with $\Gamma$ not finitely generated; $r = 2$ with $\Gamma$ not finitely generated; and $r = 2$, $\Gamma \cong \mathbb{Z}^2$, with an element at a finite distance from each subfield $k(x_1, x_2)$ whose values give a basis of $\Gamma$. The targets of this volume that serve K3 are these. Target T4 (Theorem 8.1.2) describes the fields in the completion of the first level, and it names no case of K3. Target T5 (Definitions 9.1.4 and 9.1.5) treats the closure of the second level: T5-R is proved in cells 1 to 3 of Chapter 9 and open in cell 4, and T5-HR is open. Target T9 (Theorem 10.1.1) proves that the property M goes up along a step of transcendental type, which is one kind of step inside K3. Target T7 for $n = 4$ in the cell 5 is equivalent to K3 (Theorem 11.9.3, part 3). Remark 13.11.6 lists where each method for K3 stops. In Lean, case (b) of Theorem 3.47.2 for an immediate extension is proved (`Singularity.T4Final.rationalFieldM_holds`), and T5-R in the case of transcendental type is proved (`Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds`). Neither result proves a case of K3.

**Proposition 14.4.7 (the cells $(2, 2)$ and $(1, 3)$ and kernel K3).** Let $k$ be an algebraically closed field of characteristic $p$. Then each valuation in the cells $(2, 2)$ and $(1, 3)$ of each function field over $k$ has local uniformization if and only if Conjecture 14.4.6 holds for $k$.

Status: a step of logic, given Proposition 14.4.5, part 1.

Lean: `Singularity.localUniformizationCellAlgClosed_of_completeCase` (the complete case and K3 give the cell) and `Singularity.LocalUniformizationNotCompleteCell.of_cellAlgClosed` (the cell gives K3). Both are proved.

*Proof.* A valuation of Conjecture 14.4.6 has rank one, $\kappa_\nu = k$ and $r \in \{1, 2\}$, since $r \ge 1$ for a valuation of rank one (Lemma 13.1.5). With $d = 0$ and transcendence degree 4, it lies in the cell $(r, 4 - r)$, which is $(1, 3)$ or $(2, 2)$. So the two cells give the conjecture. Conversely, assume Conjecture 14.4.6 for $k$, and let $\nu$ be in the cell $(2, 2)$ or $(1, 3)$ of a function field $F/k$. Then $\kappa_\nu = k$ and $r \le 2$. If $(F, \nu)$ is in the complete case, Proposition 14.4.5, part 1, applies. If not, Conjecture 14.4.6 applies. $\square$

### Layer I over an algebraically closed field

**Theorem 14.4.8 (the kernels give Layer I over an algebraically closed field).** Let $p$ be a prime and let $k$ be an algebraically closed field of characteristic $p$. Assume Conjecture 14.4.3 (K2) and Conjecture 14.4.6 (K3) for $k$. Then each valuation of each function field of transcendence degree 4 over $k$ has local uniformization.

This is Theorem 13.10.2.

Status: a result of this project with cited input. The cited input is (C1) and (C2) through Proposition 14.3.5, (C3) through Proposition 14.4.1, and (C4) through Proposition 14.4.5. The results of this project that it uses are (R1), (R2) and (R3). The two hypotheses are open. So the theorem does not prove local uniformization in transcendence degree 4 over any field.

Lean: `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows`, for all primes and all algebraically closed fields at the same time. It is proved, with `Singularity.T6CellTableFour` (the fields `two`, `three`, `complete`, `k2` and `k3`), the reduction to rank one over each algebraically closed field, and Target T1 in dimension 4 as named hypotheses. Its cell step is `Singularity.localUniformizationCellAlgClosed_four_of_cellTable`. The form `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` is proved with `Singularity.T6CellTableFour` as its only hypothesis, and its cell step is `Singularity.T6Proof.localUniformizationCellAlgClosed_of_cellTable` (tamnd/singularity-lean#808). The form `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` has no hypothesis for the field `k2`, because Lean proves it (tamnd/singularity-lean#1094).

*Proof.* By Corollary 14.3.9 it is enough to prove that, for $r = 1, 2, 3, 4$, each valuation in the cell $(r, 4 - r)$ of each function field over $k$ has local uniformization. For $r = 4$ this is Proposition 14.4.1. For $r = 3$ it is Proposition 14.4.4 with K2. For $r = 2$ and $r = 1$ it is Proposition 14.4.7 with K3. $\square$

**Proposition 14.4.9 (the converse).** Let $k$ be an algebraically closed field of characteristic $p$. If each valuation of each function field of transcendence degree 4 over $k$ has local uniformization, then Conjectures 14.4.3 and 14.4.6 hold for $k$.

Status: elementary.

Lean: `Singularity.localUniformizationCellAlgClosed_of_algClosedInDim` with `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated.of_cellAlgClosed` and `Singularity.LocalUniformizationNotCompleteCell.of_cellAlgClosed`. All are proved.

*Proof.* The valuations of Conjectures 14.4.3 and 14.4.6 are valuations of function fields of transcendence degree 4 over $k$. $\square$

So over an algebraically closed field $k$, given the inputs, local uniformization in transcendence degree 4 is equivalent to K2 and K3 for $k$. The table sums up the four cells.

| Cell | Part | Statement | Status |
| --- | --- | --- | --- |
| $(4, 0)$ | all | Proposition 14.4.1, (C3) | theorem of the literature |
| $(3, 1)$ | $\Gamma \cong \mathbb{Z}^3$ | Theorem 14.4.2, (R3), Target T1 | result of this project |
| $(3, 1)$ | $\Gamma$ not finitely generated | Conjecture 14.4.3, K2 | open |
| $(2, 2)$, $(1, 3)$ | complete case | Proposition 14.4.5, (C4) | theorem of the literature |
| $(2, 2)$, $(1, 3)$ | not complete | Conjecture 14.4.6, K3 | open |

### A valuation in each cell

**Lemma 14.4.10 (the test fields).** Let $k$ be a field, let $\alpha = 2^{1/4} \in \mathbb{R}$, and let $1 \le r \le 4$. Let $L = k((t))$ with the valuation $\operatorname{ord}_t$, and let $s_1, \dots, s_{r - 1}$ be algebraically independent over $L$. Choose $\varphi_1, \dots, \varphi_{4 - r} \in tk[[t]]$ such that $t, \varphi_1, \dots, \varphi_{4 - r}$ are algebraically independent over $k$ (Section 13.8, Exercise 1). Let $F_r = k(x_1, \dots, x_r, y_1, \dots, y_{4 - r})$ be a rational function field.

1. The numbers $1, \alpha, \alpha^2, \alpha^3$ are linearly independent over $\mathbb{Q}$.
2. The rule $\mu(\sum_I a_Is^I) = \min_I (\operatorname{ord}_t(a_I) + \sum_{j = 1}^{r - 1} i_j\alpha^j)$, for $a_I \in L$ and $I = (i_1, \dots, i_{r - 1})$, defines a valuation $\mu$ of $L(s_1, \dots, s_{r - 1})$ with the value group $G_r = \mathbb{Z} + \mathbb{Z}\alpha + \dots + \mathbb{Z}\alpha^{r - 1}$ and the residue field $k$.
3. The map $x_1 \mapsto t$, $x_i \mapsto s_{i - 1}$ for $2 \le i \le r$, $y_j \mapsto \varphi_j$ extends to a field embedding $\iota \colon F_r \to L(s_1, \dots, s_{r - 1})$ over $k$.
4. Let $\nu = \mu \circ \iota$. Then $\nu$ is a valuation of $F_r/k$ with $\Gamma = G_r \cong \mathbb{Z}^r$, rank one and $\kappa_\nu = k$. So $\nu$ lies in the cell $(r, 4 - r)$.
5. The subfield $F_0 = k(x_1, \dots, x_r)$ is dense in $F_r$, and $\nu|_{F_0}$ is an Abhyankar valuation. So $(F_r, \nu)$ is in the complete case.
6. If $k$ is algebraically closed of characteristic $p$, then $\nu$ has local uniformization.

Status: elementary, given Section 13.8, Exercise 1, for the existence of the $\varphi_j$, and the cited theorems for part 6. It puts Examples 13.7.10, 13.8.8, 13.8.9 and 13.9.10 in one family.

Lean: this statement is not in Lean.

*Proof.* Part 1. The polynomial $X^4 - 2$ is irreducible over $\mathbb{Q}$ by the criterion of Eisenstein at the prime 2. So $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 4$, and $1, \alpha, \alpha^2, \alpha^3$ is a basis of $\mathbb{Q}(\alpha)$ over $\mathbb{Q}$. In particular these numbers are linearly independent over $\mathbb{Q}$.

Part 2. Let $w(I) = \sum_j i_j\alpha^j$. If $I \ne J$ and $a, b \in \mathbb{Z}$, then $a + w(I) \ne b + w(J)$, by part 1, since $r - 1 \le 3$. So for a nonzero $f = \sum_I a_Is^I \in L[s]$ the numbers $\operatorname{ord}_t(a_I) + w(I)$ with $a_I \ne 0$ are distinct, and the minimum is attained at exactly one index $I(f)$. Call $a_{I(f)}s^{I(f)}$ the leading term of $f$. For $f, g \ne 0$, the leading term of $fg$ is the product of the leading terms: each other product of terms has a larger value, and no other pair of indices gives the same index with the smallest value. So $\mu(fg) = \mu(f) + \mu(g)$. Also $\mu(f + g) \ge \min(\mu(f), \mu(g))$, since each term of $f + g$ is a sum of a term of $f$ and a term of $g$ with the same index. So $\mu$ extends to a valuation of $L(s)$ by $\mu(f/g) = \mu(f) - \mu(g)$, as in Volume 3, Lemma 1.6.1. Its values are in $G_r$, and $\mu(t) = 1$ and $\mu(s_j) = \alpha^j$ give all of $G_r$. For the residue field, let $\mu(f/g) = 0$. Then $\mu(f) = \mu(g)$, and by part 1 the leading terms $a s^I$ of $f$ and $b s^J$ of $g$ have $I = J$ and $\operatorname{ord}_t(a) = \operatorname{ord}_t(b)$. Let $c = a/b \in L$. Then $\operatorname{ord}_t(c) = 0$, and the leading term of $f - cg$ cancels, so $\mu(f - cg) > \mu(g)$ and $\mu(f/g - c) > 0$. So the residue of $f/g$ is the residue of $c$, which is the constant coefficient of $c$, an element of $k$. So the residue field is $k$.

Part 3. The elements $t, \varphi_1, \dots, \varphi_{4 - r}$ of $L$ are algebraically independent over $k$, and $s_1, \dots, s_{r - 1}$ are algebraically independent over $L$. Let $P \in k[x, y]$ with $P(t, s, \varphi) = 0$. Write $P$ as a polynomial in $x_2, \dots, x_r$ with coefficients $P_J \in k[x_1, y]$. Then $\sum_J P_J(t, \varphi)s^J = 0$ in $L[s]$, so each $P_J(t, \varphi) = 0$, and then each $P_J = 0$. So $P = 0$, and the four images are algebraically independent over $k$. So $k[x, y] \to L(s)$ is injective, and it extends to $F_r$.

Part 4. The map $\mu \circ \iota$ is a valuation of $F_r$, trivial on $k$. Its value group contains $\nu(x_1) = 1$ and $\nu(x_i) = \alpha^{i - 1}$ for $2 \le i \le r$, so it contains $G_r$, and it lies in $G_r$ by part 2. By part 1, $G_r$ is free of rank $r$, and $G_r \subseteq \mathbb{R}$ is not 0, so $\nu$ has rank one. The residue field of $\nu$ contains $k$ and lies in the residue field $k$ of $\mu$, so it is $k$, and $d = 0$. The transcendence degree of $F_r$ is 4, and the rational rank is $r$. So $\nu$ lies in the cell $(r, 4 - r)$.

Part 5. The restriction of $\nu$ to $F_0$ has value group $G_r$ of rational rank $r = \operatorname{trdeg}_k F_0$ and residue field $k$, so it is an Abhyankar valuation. We show that $\iota(F_0) = k(t, s)$ is dense in $L(s)$. Let $f = \sum_I a_Is^I \in L[s]$ and $N \in \mathbb{Z}$. Let $b_I \in k[t, t^{-1}]$ be the sum of the terms of $a_I$ of degree less than $N$. Then $\operatorname{ord}_t(a_I - b_I) \ge N$, and $w(I) \ge 0$, so $\mu(f - \sum_I b_Is^I) \ge N$. So $k(t)[s]$ is dense in $L[s]$. Let $f/g \in L(s)$ with $g \ne 0$, and choose $f', g' \in k(t)[s]$ with $\mu(f - f') \ge N$ and $\mu(g - g') \ge N$, where $N > \mu(g)$. Then $\mu(g') = \mu(g)$, and
$$\frac{f}{g} - \frac{f'}{g'} = \frac{(f - f')g' - f(g - g')}{gg'},$$
so $\mu(f/g - f'/g') \ge N + \min(0, \mu(f) - \mu(g)) - \mu(g)$. This tends to infinity with $N$. So $k(t, s)$ is dense in $L(s)$, and then $F_0$ is dense in $F_r$, since $\iota(F_0) \subseteq \iota(F_r) \subseteq L(s)$.

Part 6. By part 5 and Proposition 14.4.5, part 1, $\nu$ has local uniformization. For $r = 4$, Proposition 14.4.1 applies as well, and for $r = 3$, Theorem 14.4.2 applies, since $\Gamma \cong \mathbb{Z}^3$. $\square$

The test fields lie in the parts of the cells that are theorems. A valuation in a kernel needs a value group that is not finitely generated, or a field outside the complete case. Example 14.4.15 gives references for such valuations.

### Examples

**Example 14.4.11 (the cell $(4, 0)$).** Let $k$ be algebraically closed, and let $\nu$ be the valuation of Lemma 14.4.10 with $r = 4$. It is the monomial valuation of $F_4 = k(x_1, x_2, x_3, x_4)$ with the weights $1, \alpha, \alpha^2, \alpha^3$. Let $Z = \{x_2/x_1\}$. Then $\nu(x_2/x_1) = \alpha - 1 > 0$, since $\alpha > 1$. Let $u_1 = x_1$, $u_2 = x_2/x_1$, $u_3 = x_3$ and $u_4 = x_4$. Then $x_2 = u_1u_2$, so $A = k[u_1, u_2, u_3, u_4]$ has the fraction field $F_4$. The $u_i$ are algebraically independent, so $A$ is a polynomial ring. Each $u_i$ has a positive value, so $\mathfrak{m}_\nu \cap A = (u_1, u_2, u_3, u_4)$, and the local ring at this ideal is regular. So $A$ is a local uniformization for $Z$, as in Example 13.7.10.

Status: elementary.

**Example 14.4.12 (the cell $(3, 1)$).** Let $k$ be algebraically closed of characteristic $p$, and let $\nu$ be the valuation of Lemma 14.4.10 with $r = 3$ on $F_3 = k(x_1, x_2, x_3, y_1)$. Then $\Gamma = \mathbb{Z} + \mathbb{Z}\alpha + \mathbb{Z}\alpha^2 \cong \mathbb{Z}^3$ and $\kappa_\nu = k$. So $\nu$ is in the finitely generated part of the cell $(3, 1)$, and Target T1 (Theorem 14.4.2) gives local uniformization. It is not in kernel K2. For $Z = \{y_1/x_1\}$, write $\varphi_1 = ct + (\text{terms of degree at least } 2)$ with $c \in k$. Then $\nu(y_1/x_1 - c) > 0$. The ring $A = k[x_1, x_2, x_3, y_1/x_1]$ is a polynomial ring with fraction field $F_3$, it lies in $\mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap A$ is the maximal ideal $(x_1, x_2, x_3, y_1/x_1 - c)$. So the local ring at the center is regular.

Status: elementary, given Theorem 14.4.2 for the general statement.

**Example 14.4.13 (the cell $(2, 2)$).** Let $k$ be algebraically closed of characteristic $p$, and let $\nu$ be the valuation of Lemma 14.4.10 with $r = 2$ on $F_2 = k(x_1, x_2, y_1, y_2)$. Then $\Gamma = \mathbb{Z} + \mathbb{Z}\alpha \cong \mathbb{Z}^2$, and $(F_2, \nu)$ is in the complete case with $F_0 = k(x_1, x_2)$. So $\nu$ is in the complete part of the cell $(2, 2)$, and Proposition 14.4.5, part 1, gives local uniformization. It is not in kernel K3. Here $y_1$ is the limit of the polynomials $P_N(x_1)$ obtained by truncating $\varphi_1$ at degree $N$, as in Example 13.8.8.

Status: elementary, given [KK09, Theorem 1.5].

**Example 14.4.14 (the cell $(1, 3)$).** Let $k$ be algebraically closed of characteristic $p$, and let $\nu$ be the valuation of Lemma 14.4.10 with $r = 1$ on $F_1 = k(x_1, y_1, y_2, y_3)$. Then $\nu = \operatorname{ord}_t \circ \iota$ and $\Gamma = \mathbb{Z}$. This is Example 13.8.8. By Proposition 14.4.5, part 2, each valuation in the cell $(1, 3)$ with $\Gamma \cong \mathbb{Z}$ is in the complete case. So the part $r = 1$ of K3 consists of the valuations with $\Gamma$ not finitely generated (Proposition 13.11.5, part 1).

Status: elementary, given [KK09, Theorem 1.5] for local uniformization.

**Example 14.4.15 (valuations in the kernels).** The test fields of Lemma 14.4.10 do not reach the kernels. Chapter 13 gives the following valuations in the kernels, or near them.

1. Example 13.9.11: a valuation in the tame part of K2, with $\Gamma = \mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$ for a prime $\ell \ne p$. Target T2 claims local uniformization for it.
2. Example 13.9.12: a field in the wild part of K2, with $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt 2 \oplus \mathbb{Z}\sqrt 3$ and $\delta(F) = 4$. For this field HR($F$) holds, and Theorem 7.1.3, part 3, gives local uniformization. In general Theorem 7.14.1 proves the wild part, as a result of this project with no outside reading. Under the policy of Theorem 13.9.7 it stays open in the ledger.
3. Example 13.10.9: a valuation in the cell $(1, 3)$ with $\mathbb{Z}[1/\ell] \subseteq \Gamma \subseteq \mathbb{Q}$, built from the Hahn series $\sum_{i \ge 1} u^{1 - \ell^{-i}}$. It is in K3, and no case of the table gives local uniformization for it.
4. Example 13.11.13: a field of the cell $(2, 2)$ for which we cannot decide whether it is in the complete case.

Status: see the cited examples.

### The sharp form of the kernels

Theorem 14.4.8 takes all of K2 as a hypothesis. By Lemma 13.9.3, K2 has a tame part and a wild part, and Theorem 13.9.7 claims the tame part. So, given Theorem 13.9.7, only the wild part of K2 is a hypothesis. This subsection states this sharp form. The wild part of K2 for $k$ is this statement: each valuation $\nu$ in the cell $(3, 1)$ of a function field over $k$ with $\Gamma$ not finitely generated and $e(\Gamma) \le 2$ has local uniformization. This is the part of T3($3$) of Definition 7.1.2 on local uniformization, by Lemma 13.9.2.

**Theorem 14.4.16 (the sharp kernels give Layer I over an algebraically closed field).** Let $p$ be a prime and let $k$ be an algebraically closed field of characteristic $p$. Assume the wild part of K2 for $k$ and Conjecture 14.4.6 (K3) for $k$. Then each valuation of each function field of transcendence degree 4 over $k$ has local uniformization.

Status: a result of this project with cited input. The cited input is that of Theorem 14.4.8. The theorem also uses Theorem 13.9.7, a claim of this project that no outside expert has read. The two hypotheses are open. So the theorem does not prove local uniformization in transcendence degree 4 over any field.

Lean: `Singularity.T0GroundField.localUniformizationAlgClosedInDim_four_of_kernels`, for all algebraically closed fields of characteristic $p$ at the same time. It is proved, with the theorems of Lipman and of Cossart and Piltant, the wild part `Singularity.LocalUniformizationWildCorankOne p 3`, and the cells `Singularity.LocalUniformizationCellAlgClosed p 2 2` and `p 1 3` as named hypotheses. The Lean statement of the wild part asks that $\dim_{\mathbb{F}_p} \Gamma/p\Gamma < 3$. This is $e(\Gamma) \le 2$, and it forces $\Gamma$ to be not finitely generated, by Lemma 13.9.1, parts 2 and 3. The Lean form differs from the theorem in two points. First, Lean has no proof of (C4), so the cells $(2, 2)$ and $(1, 3)$ are hypotheses in place of K3. Second, the reduction to rank one is not a hypothesis: `Singularity.T6Proof.rankOneReductionOverField_four` proves it over each field of characteristic $p$ in transcendence degree 4 from (C1), (C2) and Proposition 14.3.3. The cell $(4, 0)$ is Theorem 13.7.5 in Lean, and the tame part is `Singularity.T2Proof.localUniformizationTameCorankOne_holds` (tamnd/singularity-lean#698). The cell step is `Singularity.T0GroundField.localUniformizationCellAlgClosed_four_of_kernels`.

*Proof.* We prove that each valuation in the cell $(3, 1)$ of a function field over $k$ has local uniformization. Let $\nu$ be such a valuation. By Lemma 13.9.3, $\Gamma \cong \mathbb{Z}^3$, or $\nu$ is in the tame part of K2, or $\nu$ is in the wild part of K2. In the first case Theorem 14.4.2 applies. In the second case Theorem 13.9.7 applies. In the third case the hypothesis applies. So Conjecture 14.4.3 holds for $k$ (Proposition 14.4.4, or Proposition 13.9.9, part 1). Theorem 14.4.8 with K2 and K3 gives the claim. $\square$

**Proposition 14.4.17 (kernel K2 is its wild part).** Let $p$ be a prime and let $k$ be an algebraically closed field of characteristic $p$. Then Conjecture 14.4.3 holds for $k$ if and only if the wild part of K2 holds for $k$.

Status: a step of logic, given Theorem 13.9.7. It does not prove K2. By Corollary 7.1.5 the wild part is equivalent to (UP$_3$). Theorem 7.14.1 proves both in this text, as a result of this project that no outside expert has read, so under the policy of Theorem 13.9.7 K2 stays open. The Lean forms of (UP$_3$) and of Target T3 are proved in Lean (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065). Corollary 7.1.5 is in Lean only in the direction from (UP$_3$) to T3($3$).

Lean: `Singularity.T0DefectOne.localUniformizationDefectOneNotFinitelyGenerated_iff_wild`, over all algebraically closed fields of characteristic $p$ at the same time. It is proved for each prime $p$ with no hypothesis. The two directions are `Singularity.T0DefectOne.localUniformizationWildCorankOne_of_notFinitelyGenerated` and `Singularity.T6DefectOneCell.localUniformizationCellAlgClosed_defectOne_of_wild`. The second one uses the Lean proof of Theorem 13.9.7. The cell $(3, 1)$ is also equivalent to the wild part (`Singularity.T0DefectOne.localUniformizationCellAlgClosed_defectOne_iff_wild`).

*Proof.* A valuation in the wild part of K2 is a valuation of Conjecture 14.4.3. So K2 gives the wild part. Conversely, assume the wild part, and let $\nu$ be a valuation of Conjecture 14.4.3. By Lemma 13.9.2, $\nu$ is in the cell $(3, 1)$, and $\Gamma$ is not finitely generated. By Lemma 13.9.3, $\nu$ is in the tame part or in the wild part. Theorem 13.9.7 or the hypothesis gives local uniformization. $\square$

### Exercises

1. Show that a finitely generated subgroup of $\mathbb{R}$ of rational rank $q$ is isomorphic to $\mathbb{Z}^q$. Use it to complete the proof of Proposition 14.4.4.
2. In Lemma 14.4.10, replace $\alpha$ by $\sqrt 2$ and let $r = 3$. Show that part 2 fails: find two distinct monomials in $s_1, s_2$ with the same value modulo $\mathbb{Z}$. Find weights for $r = 3$ that work, as in Example 13.9.10.
3. Let $k$ be a field that is not algebraically closed. Show that parts 1 to 5 of Lemma 14.4.10 hold over $k$, and that $\kappa_\nu = k$. Which of the cited theorems give local uniformization of $\nu$ over $k$? Hint: Theorem 13.7.8 for $r = 4$, and Proposition 13.11.8, part 3, for the other $r$.
4. In Example 14.4.12, compute the center of $\nu$ on $\operatorname{Spec} k[x_1, x_2, x_3, y_1]$. Show that it is the maximal ideal $(x_1, x_2, x_3, y_1)$, and that the local ring there is regular. Explain why this does not finish the local uniformization for the set $Z = \{y_1/x_1\}$.
5. Show that Theorem 14.4.8 and Proposition 14.4.9 together give, for an algebraically closed field $k$ of characteristic $p$: local uniformization in transcendence degree 4 over $k$ holds if and only if K2 and K3 hold for $k$. Compare with Proposition 13.11.1, parts 1 and 2.

### What this section does not prove

- It does not prove kernel K2 or kernel K3, or any new case of them.
- It does not prove Targets T2, T3, T4, T5, T7 or T9 again, and it does not use them as hypotheses.
- It does not prove the theorems of Knaf and Kuhlmann [KK05, KK09] or of Cutkosky [Cut20]. Chapter 13 contains the proofs of this project for some cases, with their status.
- It works over an algebraically closed field. The step to each field is $\mathrm{G}(p)$, and Section 14.5 treats it.
- Theorem 14.4.16 and Proposition 14.4.17 do not prove the wild part of K2. They show that, given Theorem 13.9.7, it is the only open part of K2.

### Status

- Proposition 14.4.1 is a theorem of the literature.
- Theorem 14.4.2 is Target T1, a result of this project with cited input. It is proved in Lean.
- Conjectures 14.4.3 and 14.4.6 are open for each prime $p$.
- Propositions 14.4.4 and 14.4.7 are steps of logic, given the cited and project results. They are proved in Lean.
- Proposition 14.4.5 is a theorem of the literature for part 1 and elementary for parts 2 and 3.
- Theorem 14.4.8 is a result of this project with cited input. It is proved in Lean with named hypotheses. It does not prove local uniformization in transcendence degree 4.
- Proposition 14.4.9 is elementary.
- Lemma 14.4.10 is elementary, given Section 13.8, Exercise 1, and the cited theorems for part 6. Examples 14.4.11 to 14.4.14 are elementary, given the cited theorems.
- Theorem 14.4.16 is a result of this project with cited input, given Theorem 13.9.7, a claim that no outside expert has read. It is proved in Lean with named hypotheses. Its hypotheses are open, so it does not prove local uniformization in transcendence degree 4.
- Proposition 14.4.17 is a step of logic, given Theorem 13.9.7. It is proved in Lean.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Cited: Theorem 1.1, for Proposition 14.4.1 over a field with a separable residue extension.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, for Proposition 14.4.5, part 1.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Cited: Theorem 1.1, for Proposition 14.4.1 over each field.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Background for the pseudo-Cauchy sequences behind Targets T2, T4 and T9.
