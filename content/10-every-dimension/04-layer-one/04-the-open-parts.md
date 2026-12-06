---
title: "The open parts"
nodes: []
sources: [KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The open parts

This section treats the parts of $\mathrm{K3}_m$: the parts $\mathrm{N}(r, m - r)$ for $1 \le r \le m - 2$ and $\mathrm{Z}(r, m - r)$ for $2 \le r \le m - 2$ (Lemma 4.2.2). Local uniformization on each of them is open for each $m \ge 4$ and each prime $p$. We prove that each part $\mathrm{N}$ is not empty over an algebraic closure of $\mathbb{F}_p$ (Proposition 4.4.3), and we give worked examples in dimensions 4 and 5. For the parts $\mathrm{Z}$ we describe the tower of immediate steps that each of their valuations carries, and the sub-targets of the plan for it. We state the first steps of the plan for both kinds of parts. No statement of this section proves local uniformization on an open part.

We keep the Setting of Section 4.1. For a subfield $K_0 \subseteq F$ and $y \in F$, the *distance* of $y$ to $K_0$ is $\Lambda(y) = \sup \{\nu(y - a) : a \in K_0\} \in \mathbb{R} \cup \{\infty\}$, as in Volume 9, Section 13.8. So $K_0$ is dense in $F$ if and only if $\Lambda(y) = \infty$ for each $y \in F$.

### The open parts and a new variable

**Definition 4.4.1 (the open parts).** Let $m \ge 4$. The *open parts of dimension $m$* are the $2m - 5$ parts of Lemma 4.2.2, part 2: $\mathrm{N}(r, m - r)$ for $1 \le r \le m - 2$ and $\mathrm{Z}(r, m - r)$ for $2 \le r \le m - 2$.

Status: a definition. Local uniformization on the open parts of dimension $m$ is $\mathrm{K3}_m(p)$ (Lemma 4.2.2). It is open for each $m \ge 4$ and each prime $p$. For $m = 4$ the open parts are $\mathrm{Z}(2, 2)$, $\mathrm{N}(2, 2)$ and $\mathrm{N}(1, 3)$.

Lean: `Singularity.LocalUniformizationNotCompleteCell p r (m - r)`, open, for each $1 \le r \le m - 2$. Together they are `Singularity.General.KernelThreeInDim p m` (tamnd/singularity-lean#1259). The parts as named classes are issue G4-2 of singularity-lean (tamnd/singularity-lean#1262). Note that the docstring of `Singularity.LocalUniformizationNotCompleteCell` in the module `T6Statements` still uses the words of dimension 4. The statement itself has $r$ and $s$ as parameters.

The next lemma adds one variable and one value. It moves a valuation from the cell $(r, s)$ of dimension $m$ to the cell $(r + 1, s)$ of dimension $m + 1$, and it keeps the part.

**Lemma 4.4.2 (a new variable with a new value).** Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$, in the cell $(r, s)$. Let $\beta \in \mathbb{R} \setminus \mathbb{Q}\Gamma$, and let $F' = F(w)$ with $w$ transcendental over $F$. Then there is a valuation $\nu'$ of $F'/k$ with
$$\nu'\Big(\sum_i a_i w^i\Big) = \min_i \big(\nu(a_i) + i\beta\big)$$
for each nonzero polynomial $\sum_i a_i w^i \in F[w]$, and it has these properties.

1. $\nu'$ extends $\nu$, it has rank one, its value group is $\Gamma' = \Gamma \oplus \mathbb{Z}\beta$, and its residue field is $k$.
2. $\nu'$ is in the cell $(r + 1, s)$, and $e(\Gamma') = e(\Gamma) + 1$.
3. $\Gamma'$ is finitely generated if and only if $\Gamma$ is finitely generated.

Such a $\beta$ exists, because $\mathbb{Q}\Gamma$ is countable and $\mathbb{R}$ is not.

Status: proved, elementary. It is Volume 9, Lemma 14.11.3.

Lean: this statement is not in Lean.

*Proof.* Let $f = \sum_i a_i w^i$ be a nonzero polynomial. If $a_i \ne 0$, $a_j \ne 0$ and $i \ne j$, then $\nu(a_i) + i\beta \ne \nu(a_j) + j\beta$, since otherwise $\beta = (\nu(a_i) - \nu(a_j))/(j - i) \in \mathbb{Q}\Gamma$. So the minimum is taken at exactly one index $i_f$. Let $g = \sum_j b_j w^j$ be another nonzero polynomial, with index $j_g$. The coefficient of $w^l$ in $fg$ is $c_l = \sum_{i + j = l} a_i b_j$, and each term has $\nu(a_i b_j) + l\beta \ge \nu'(f) + \nu'(g)$. For $l = i_f + j_g$, the term $a_{i_f} b_{j_g}$ has the value $\nu'(f) + \nu'(g) - l\beta$, and each other term of $c_l$ has a strictly larger value, because $i \ne i_f$ or $j \ne j_g$. So $\nu'(fg) = \nu'(f) + \nu'(g)$. The inequality $\nu'(f + g) \ge \min(\nu'(f), \nu'(g))$ holds term by term. So $\nu'(f/g) = \nu'(f) - \nu'(g)$ is a well defined valuation of $F'$. It is trivial on $k$.

1. On $F$ the valuation $\nu'$ is $\nu$. Its values are $\nu(a) + i\beta$ with $a \in F^\times$ and $i \in \mathbb{Z}$, so $\Gamma' = \Gamma + \mathbb{Z}\beta \subseteq \mathbb{R}$, and the sum is direct since $\beta \notin \mathbb{Q}\Gamma$. A nonzero subgroup of $\mathbb{R}$ gives rank one. Let $f/g$ have value 0. Then $\nu(a_{i_f}) + i_f\beta = \nu(b_{j_g}) + j_g\beta$, so $i_f = j_g$ and $\nu(a_{i_f}) = \nu(b_{j_g})$. Write $f = a_{i_f} w^{i_f}(1 + u)$ and $g = b_{j_g} w^{j_g}(1 + v)$ with $\nu'(u) > 0$ and $\nu'(v) > 0$. The residue of $f/g$ is the residue of $a_{i_f}/b_{j_g}$, which lies in $\kappa_\nu = k$. So the residue field of $\nu'$ is $k$.

2. $\operatorname{trdeg}_k F' = m + 1$, the rational rank of $\Gamma'$ is $r + 1$, and $d = 0$. So $\nu'$ is in the cell $(r + 1, (m + 1) - (r + 1)) = (r + 1, s)$. Also $\Gamma'/p\Gamma' \cong \Gamma/p\Gamma \oplus \mathbb{Z}/p\mathbb{Z}$, so $e(\Gamma') = e(\Gamma) + 1$.

3. A subgroup of a finitely generated abelian group is finitely generated, and $\Gamma \subseteq \Gamma'$. Conversely, if $\Gamma$ is finitely generated, so is $\Gamma \oplus \mathbb{Z}\beta$. $\square$

So Lemma 4.4.2 sends $\mathrm{N}(r, s)$ in dimension $m$ to $\mathrm{N}(r + 1, s)$ in dimension $m + 1$. It sends the complete part to the complete part (Exercise 3). It does not move local uniformization in either direction.

### The parts N

**Proposition 4.4.3 (the parts N are not empty).** Let $k$ be an algebraic closure of $\mathbb{F}_p$. For each $r \ge 1$ and $s \ge 1$ there are a function field $F/k$ of dimension $r + s$ and a valuation $\nu$ of $F/k$ of rank one, with $\kappa_\nu = k$ and rational rank $r$, such that $\Gamma$ is not finitely generated. So for each $m \ge 3$ and each $1 \le r \le m - 2$ the part $\mathrm{N}(r, m - r)$ over $k$ is not empty.

Status: proved, elementary given Volume 9, Example 3.46.17. It is Volume 9, Proposition 14.11.4.

Lean: this statement is not in Lean.

*Proof.* First let $r = 1$. Let $\ell \ne p$ be a prime, let $H = k((u^{\mathbb{Q}}))$ be the field of Hahn series with the valuation given by the least exponent, let $y = \sum_{i \ge 1} u^{1 - \ell^{-i}} \in H$, and let $E = k(u, y)$. By Volume 9, Example 3.46.17, $y$ is transcendental over $k(u)$, and $\nu(E^\times) = \mathbb{Z}[1/\ell]$. The field $k$ is countable, so the algebraic closure in $H$ of a field generated over $k$ by finitely many elements is countable. The ring $k[[u]] \subseteq H$ is not countable. So we can choose $\varphi_1, \dots, \varphi_{s - 1} \in k[[u]]$ such that each $\varphi_j$ is transcendental over $E(\varphi_1, \dots, \varphi_{j - 1})$. Let $F = E(\varphi_1, \dots, \varphi_{s - 1})$ with the restriction of the valuation of $H$. Then $\operatorname{trdeg}_k F = 2 + (s - 1) = 1 + s$. The value group satisfies $\mathbb{Z}[1/\ell] \subseteq \Gamma \subseteq \mathbb{Q}$, so $r = 1$ and the rank is one. The group $\Gamma$ is not finitely generated, because a finitely generated subgroup of $\mathbb{Q}$ is cyclic and $\mathbb{Z}[1/\ell]$ is not. The residue field lies between $k$ and the residue field $k$ of $H$, so it is $k$.

Now let $r \ge 2$. Apply Lemma 4.4.2 $r - 1$ times to the valued field of the first step. Each step adds 1 to the dimension and to the rational rank, keeps the residue field $k$, and keeps a group that is not finitely generated. The result has dimension $r + s$ and rational rank $r$.

For $s \ge 2$ the valuation lies in $\mathrm{N}(r, s)$ by Definition 4.1.7. $\square$

So $\mathrm{K3}_m(p)$ is a statement on a class that is not empty, at least for $k$ an algebraic closure of $\mathbb{F}_p$. For $s = 1$ the same construction gives valuations of $\mathrm{K2}_{r + 1}(k)$, which Section 4.3 covers.

**Example 4.4.4 (dimension 4, the part $\mathrm{N}(1, 3)$).** Take $r = 1$ and $s = 3$ in the proof of Proposition 4.4.3. Then $F = k(u, y, \varphi_1, \varphi_2)$ has dimension 4, $\mathbb{Z}[1/\ell] \subseteq \Gamma \subseteq \mathbb{Q}$, and $\kappa_\nu = k$. So $\nu$ is in $\mathrm{N}(1, 3)$, and it is a valuation of $\mathrm{K3}_4(k)$. This is Volume 9, Example 13.10.9. The elements $u$, $y$ and $\varphi_j$ lie in the Hahn series with exponents in $\mathbb{Z}[1/\ell]$, so in fact $\Gamma = \mathbb{Z}[1/\ell]$ and $e(\Gamma) = 1 = r$ (Exercise 4).

**Example 4.4.5 (dimension 5, the part $\mathrm{N}(1, 4)$).** Take $r = 1$ and $s = 4$ in the proof of Proposition 4.4.3: choose $\varphi_1, \varphi_2, \varphi_3 \in k[[u]]$, each transcendental over the field generated by $E$ and the ones before, and let $F = k(u, y, \varphi_1, \varphi_2, \varphi_3)$. Then $\operatorname{trdeg}_k F = 5$, $\Gamma = \mathbb{Z}[1/\ell]$, the rank is one and $\kappa_\nu = k$. So $\nu$ is in $\mathrm{N}(1, 4)$, and it is a valuation of $\mathrm{K3}_5(k)$. This is Example 4.4.4 with one more power series, and it is Volume 9, Example 14.11.14. No result of this handbook gives local uniformization for it. Targets T1, T2 and T3 need $s = 1$. The complete case does not apply, by Theorem 4.1.8, part 4. Targets T4 and T5 need $\Gamma \cong \mathbb{Z}^r$. Its local uniformization is an open case of $\mathrm{K3}_5$.

**Example 4.4.6 (dimension 5, the part $\mathrm{N}(2, 3)$).** Let $(F, \nu)$ be the field of Example 4.4.4, in $\mathrm{N}(1, 3)$ with $\Gamma \subseteq \mathbb{Q}$. So $\mathbb{Q}\Gamma = \mathbb{Q}$, and $\beta = \sqrt 2 \notin \mathbb{Q}\Gamma$. Lemma 4.4.2 gives $F' = F(w)$ with $\nu'(w) = \sqrt 2$, dimension 5, residue field $k$, and $\Gamma' = \Gamma \oplus \mathbb{Z}\sqrt 2$, which is not finitely generated. So $\nu'$ is in $\mathrm{N}(2, 3)$, and it is a valuation of $\mathrm{K3}_5(k)$, while its restriction to $F$ is a valuation of $\mathrm{K3}_4(k)$. We know no argument that gives local uniformization for $\nu'$ from local uniformization for $\nu$, or the converse. This is Volume 9, Example 14.11.15.

In the cell $(m - 1, 1)$ the groups that are not finitely generated split by the invariant $e$ into the tame part and the wild part, and Targets T2 and T3 treat them by different methods. The plan uses the same split for the parts $\mathrm{N}$.

**Definition 4.4.7 (the tame and the wild part of $\mathrm{N}(r, s)$).** Let $s \ge 2$, and let $\nu$ be in $\mathrm{N}(r, s)$. Then $e(\Gamma) \le r$ by Lemma 4.1.4, part 1. The valuation is in the *tame part* of $\mathrm{N}(r, s)$ if $e(\Gamma) = r$, and in the *wild part* of $\mathrm{N}(r, s)$ if $e(\Gamma) < r$.

Status: a definition, from the plan (target G4.4, after note 01, items G6.1 and G7.2). The valuations of Examples 4.4.4 and 4.4.5 are in the tame part, and so is the valuation of Example 4.4.6, since $e(\Gamma') = 2$ by Lemma 4.4.2, part 2.

**Remark 4.4.8 (the state of the parts N).** Local uniformization on the parts $\mathrm{N}(r, s)$ with $s \ge 2$ is target G4.4 of the plan. It is open, and no existing target of Volume 9 treats it. Methods 2 to 4 of Volume 9, Remark 13.11.6, start from a basis of $\Gamma$, and the complete case forces $\Gamma \cong \mathbb{Z}^r$, so none of them applies. The plan splits G4.4 into G4.4.1, the tame part of $\mathrm{N}(r, s)$, as an analogue of Target T2, and G4.4.2, the wild part, as an analogue of Target T3, together with a separation of the value group part from the immediate part. Its first step is G4.4.1 by the method of Target T2 with $s = 2$. In dimension 4 the parts are $\mathrm{N}(2, 2)$ and $\mathrm{N}(1, 3)$.

Status: the status of target G4.4 in the plan. It adds no claim.

### The parts Z

Let $\nu$ be in $\mathrm{Z}(r, s)$, so $\Gamma \cong \mathbb{Z}^r$, $\kappa_\nu = k$, $s \ge 2$, and $(F, \nu)$ is not in the complete case. By Theorem 4.1.8, part 3, $r \ge 2$. Choose $x_1, \dots, x_r \in F$ with values that are a basis of $\Gamma$, and let $K_0 = k(x_1, \dots, x_r)$.

**Proposition 4.4.9 (the tower of a valuation in a part Z).** Let $\nu$ be in $\mathrm{Z}(r, s)$, and let $x$ and $K_0$ be as above.

1. $\nu|_{K_0}$ is a monomial valuation and an Abhyankar valuation of $K_0/k$, and $F/K_0$ is an immediate extension of transcendence degree $s$.
2. Some $y \in F$ has a finite distance $\Lambda(y) < \infty$ to $K_0$.
3. There are $t_1, \dots, t_s \in F$ such that $F$ is algebraic over $k(x, t_1, \dots, t_s)$, and each step of the tower $K_0 \subseteq k(x, t_1) \subseteq \dots \subseteq k(x, t_1, \dots, t_s)$ is immediate.

Status: parts 1 and 2 are Volume 9, Proposition 13.8.3, part 2, a result of this project that is elementary and that we do not claim as new. Part 3 follows from part 1. It is the tower of Volume 9, Remark 14.11.12, item 2.

Lean: this statement is not in Lean.

*Proof.* 1 and 2. This is Volume 9, Proposition 13.8.3, part 2. Part 2 there says: if $\Lambda(y) = \infty$ for each $y \in F$, then $(F, \nu)$ is in the complete case with $F_0 = K_0$. Our $\nu$ is not in the complete case, so some $y$ has $\Lambda(y) < \infty$.

3. The field $F$ has transcendence degree $m = r + s$ over $k$, and $K_0$ has transcendence degree $r$. Choose a transcendence basis $t_1, \dots, t_s$ of $F/K_0$. Then $F$ is algebraic over $k(x, t_1, \dots, t_s)$. Each intermediate field lies between $K_0$ and $F$, and $F/K_0$ is immediate. So each intermediate field has the value group $\Gamma$ and the residue field $k$, and each step is immediate. $\square$

So a valuation in $\mathrm{Z}(r, s)$ comes with a tower of $s$ immediate steps over a monomial base, and at least one element at a finite distance from the base. A step $E \subseteq E(t)$ of the tower is of *transcendental type* or of *algebraic type*, according to the pseudo Cauchy sequences in $E$ that have $t$ as a limit (Volume 9, Section 3.58 and Chapter 10). The plan splits target G4.3 along these two types.

**Remark 4.4.10 (the sub-targets of the parts Z).** Local uniformization on the parts $\mathrm{Z}(r, s)$ with $r \ge 2$ and $s \ge 2$ is target G4.3 of the plan. It is open. The plan has three sub-targets.

1. G4.3.1, towers of transcendental type: if $F$ is reached from a field with the property M of Volume 9 by a finite tower of immediate steps of transcendental type, then $F$ has the property M and local uniformization. Status: proved in Lean, as Target T9 (Volume 9, Theorem 10.1.1 and Corollary 10.7.7), a result of this project. Lean: `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` for one step, and `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds` for the towers.
2. G4.3.2, the step of algebraic type at level $j \ge 2$: the property M goes up along an immediate step of algebraic type over a field with the property M and transcendence defect $j - 1$. Status: open. Part T5-R of Target T5 is open in cell 4 of Volume 9, Chapter 9. Three Lean statements of Target T5 for this step are false: `Singularity.T5Assembly.SecondLevelExchange`, `Singularity.T5Assembly.AlgebraicTypeTermination` and `Singularity.T5Termination.AlgebraicTypeTerminationCellFour`. Their docstrings record the counterexample.
3. G4.3.3, the distance dichotomy: each element of a part $\mathrm{Z}$ has a finite or an infinite distance to the subfield $K_0$, and the two cases reduce to G4.3.1 and G4.3.2. Status: open.

Status: the status of target G4.3 in the plan. It adds no claim. The Lean names in item 1 are proved on the main branch of singularity-lean, and the three names in item 2 are definitions of propositions that the Lean library records as false.

**Remark 4.4.11 (the number of levels).** Target T4 (Theorem 4.3.9) treats fields that lie in the closure of the first level $k(x, t_1)$. Target T5 treats two levels, so $s = 2$ (Volume 9, Lemma 9.1.2), and Target T9 treats one step of transcendental type. In dimension 4 the only cell with $s \ge 3$ is $(1, 3)$, and $\mathrm{Z}(1, 3)$ is empty by Theorem 4.1.8, part 3. So in dimension 4 each part $\mathrm{Z}$ has $s = 2$, the shape of Target T5. In dimension 5, $\mathrm{Z}(2, 3)$ has $s = 3$, and it is the first part $\mathrm{Z}$ with three levels. In dimension $m \ge 4$ there are $m - 4$ parts $\mathrm{Z}(r, m - r)$ with $s \ge 3$, one for each $2 \le r \le m - 3$. No target of Volume 9 treats three or more levels.

Status: a count, elementary given Theorem 4.1.8 and Lemma 4.2.2. It is Volume 9, Remark 14.11.12, item 2. It adds no claim on local uniformization.

**Example 4.4.12 (dimension 4, the data of Target T5).** The data of Target T5 (Volume 9, Definition 9.1.1) with $r = 2$ give fields $F = k(x_1, x_2, t_1, t_2)$ of dimension 4 in the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$. By Theorem 4.1.8, part 2, such a field is in the complete part, where Theorem 4.3.8 gives local uniformization, or in $\mathrm{Z}(2, 2)$. We do not know whether some data of Target T5 lie in $\mathrm{Z}(2, 2)$ (Volume 9, Remark 8.1.6 and Proposition 14.11.7, part 2). The plan of target G6 gives a pair of $\mathrm{Z}(2, 2)$, so this part is not empty: a field of dimension 4 with a step of word $\mathrm{D}\,\mathrm{C}$, which is not in the complete case because some basis of $\Gamma$ spans a subfield that is not dense (Chapter 6, Remark 6.4.4). It seems to be the first known valuation in part 3 of Volume 9, Proposition 13.11.5. This handbook does not yet include the proof, so we record it as a claim of the plan, not checked here. The pair lies in the class $\mathcal{D}_3$ of Volume 9, Lemma 14.9.4, so it has local uniformization and is not a new case. Chapter 6, Proposition 6.6.6, gives a second pair of the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$, with a step of word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$. That it lies in $\mathrm{Z}(2, 2)$ is a claim of the plan, and whether it lies in $\mathcal{D}_3$ is open (Chapter 6, Problem 6.6.19). For other $r \ge 2$ and $s \ge 2$ we know no valuation in $\mathrm{Z}(r, s)$, and we know no test that decides whether a valued field with $\Gamma \cong \mathbb{Z}^r$ is in the complete case. So the parts $\mathrm{Z}$ stay open: local uniformization on them is open, and for $(r, s) \ne (2, 2)$ we do not know whether they are empty.

### The open parts in one table

**Remark 4.4.13 (the state of the open parts).** The table gives the state of the sub-targets of the open parts. It adds no claim beyond Remarks 4.4.8 and 4.4.10.

| Sub-target | Parts | Status |
|---|---|---|
| G4.3.1, towers of transcendental type | inside $\mathrm{Z}(r, s)$ | proved in Lean (Target T9) |
| G4.3.2, the step of algebraic type | inside $\mathrm{Z}(r, s)$ | open; three Lean statements of Target T5 are false |
| G4.3.3, the distance dichotomy | $\mathrm{Z}(r, s)$ | open |
| G4.4.1, the tame part of $\mathrm{N}(r, s)$ | $\mathrm{N}(r, s)$ with $e(\Gamma) = r$ | open; first step: the method of Target T2 with $s = 2$ |
| G4.4.2, the wild part of $\mathrm{N}(r, s)$ | $\mathrm{N}(r, s)$ with $e(\Gamma) < r$ | open |

Status: a summary of the plan. G4.3 and G4.4 are open for each $m \ge 4$.

### Exercises

1. Let $\nu$ be in $\mathrm{N}(r, s)$ with $s \ge 2$. Show that $e(\Gamma) \le r$. Show that in Examples 4.4.4 and 4.4.5 the value group is $\mathbb{Z}[1/\ell]$ and $e(\Gamma) = 1$, and that in Example 4.4.6 $e(\Gamma') = 2$. Hint: Lemma 4.1.4, part 1, and Lemma 4.4.2, part 2.
2. Let $\nu$ be in $\mathrm{Z}(r, s)$, and let $\nu'$ be as in Lemma 4.4.2. Show that $\Gamma' \cong \mathbb{Z}^{r + 1}$ and that $\nu'$ is in the cell $(r + 1, s)$. What more must one show to put $\nu'$ in $\mathrm{Z}(r + 1, s)$? Why does this give no example in a part $\mathrm{Z}$? Compare with Exercise 3.
3. In Lemma 4.4.2, assume that $(F, \nu)$ is in the complete case. Show that $(F', \nu')$ is in the complete case. Hint: let $F_0 \subseteq F$ be as in Definition 4.1.5. Show that $\nu'$ is an Abhyankar valuation on $F_0(w)$, and that $F_0(w)$ is dense in $F'$: approximate each coefficient of a polynomial in $w$ by an element of $F_0$, and use the formula for $\nu'$.
4. In Example 4.4.4, show that $\Gamma = \mathbb{Z}[1/\ell]$. Hint: the series with exponents in $\mathbb{Z}[1/\ell]$ form a subfield of $H$ that contains $u$, $y$ and the $\varphi_j$.
5. Read the docstring of `Singularity.T5Assembly.AlgebraicTypeTermination` in `Singularity/Valuation/T5Assembly.lean`. State in words what the statement asks, and explain why each Lean result that takes it as a hypothesis proves nothing. Which live forms does the docstring name? Hint: a false hypothesis makes an implication true for every conclusion.
6. Show that the data of Target T5 never lie in a cell with $s \ge 3$. Hint: Volume 9, Lemma 9.1.2, part 3.
7. List the open parts of dimension 6 with $s \ge 3$. Which of them is a part $\mathrm{Z}$ with three levels, and which has four?

### What this section does not prove

- It does not prove local uniformization on any open part, in any dimension $m \ge 4$.
- It does not show that any part $\mathrm{Z}(r, s)$ with $r \ge 2$ and $s \ge 2$ is not empty.
- It does not show that the data of Targets T4 or T5 meet a part $\mathrm{Z}$.
- It does not prove that local uniformization in one dimension implies it in another. Lemma 4.4.2 moves valuations, not local uniformization.
- It shows that the parts $\mathrm{N}$ are not empty only over an algebraic closure of $\mathbb{F}_p$.

### Status

- Definitions 4.4.1 and 4.4.7 are definitions. Local uniformization on the open parts is $\mathrm{K3}_m(p)$, open for each $m \ge 4$.
- Lemma 4.4.2 and Proposition 4.4.3 are proved here. Proposition 4.4.3 uses Volume 9, Example 3.46.17.
- Proposition 4.4.9 is Volume 9, Proposition 13.8.3, part 2, with an elementary addition.
- Examples 4.4.4 to 4.4.6 and 4.4.12 and Remarks 4.4.8, 4.4.10, 4.4.11 and 4.4.13 add no claim beyond the statements that they cite.
- Lean: the open parts are open in Lean, as `Singularity.LocalUniformizationNotCompleteCell p r s`. G4.3.1 is proved in Lean. The kernels are on the main branch (`Singularity.General.KernelThreeInDim`, tamnd/singularity-lean#1259). The parts and the count are issues G4-2 (tamnd/singularity-lean#1262) and G4-3 of singularity-lean, not yet on the main branch.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, the complete case, through Theorem 4.3.8 in Example 4.4.12.
- The other inputs are sections of this handbook: Volume 9, Example 3.46.17, Chapters 9 and 10, Sections 13.8, 13.10, 13.11 and 14.11, and Sections 4.1 to 4.3 of this volume.
