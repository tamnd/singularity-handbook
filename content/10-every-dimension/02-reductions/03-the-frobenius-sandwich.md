---
title: "The Frobenius sandwich"
nodes: [SG0000001G]
sources: [Tem13, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Frobenius sandwich

This section states sub-target G2.3, the Frobenius sandwich. It says that, given the theorem of Temkin on inseparable local uniformization, local uniformization on a cell is the same as the step along one purely inseparable extension of degree $p$ inside the cell. If it holds, the whole open content of Layer I in dimension $m$ is the degree $p$ step G5 in dimension $m$. The plan records G2.3 as a claim on paper, with the status [U]. This handbook has no written proof of G2.3 in the form of the plan. We state it, we prove the direction that is easy, and we prove the model form, which is Theorem 5.1.11 on a cell. For the reverse direction in the form of the plan we know no proof. G2.3 is not in Lean.

### Setting

We keep the Setting of Sections 4.1 and 5.1. The field $k$ is algebraically closed of characteristic $p$, $m \ge 1$, and $\mathcal{C}(m, k)$ is the class of the pairs $(F, \nu)$ where $F/k$ is a function field of dimension $m$ and $\nu$ is a valuation of $F/k$ of rank one with residue field $k$. A cell $(r, s)$ with $r + s = m$ is a class inside $\mathcal{C}(m, k)$ (Definition 4.1.1). A step of degree $p$ is an extension $K \subseteq L$ with $L = K(a^{1/p})$ for some $a \in K \setminus K^p$. By Lemma 5.1.2, part 2, these are the purely inseparable extensions of degree $p$, and they are also the extensions $M' \subseteq M$ with $M^p \subseteq M'$ and $[M : M'] = p$. For a class $c$, $\mathrm{LU}(c)$ says that each pair in $c$ has local uniformization. The four statements $\mathrm{Asc}(c)$, $\mathrm{Desc}(c)$, $\mathrm{Asc}^{\mathrm{ff}}(c)$ and $\mathrm{Desc}^{\mathrm{ff}}(c)$ are those of Definition 5.1.5.

### The statement

**Problem 2.3.1 (the Frobenius sandwich, G2.3, in the form of the plan).** Let $(r, s)$ be a cell of dimension $m$, and let $c$ be the class of its pairs. Assume the theorem of Temkin (Theorem 5.1.9). Then these three statements are equivalent.

1. Each pair in $c$ has local uniformization: $\mathrm{LU}(c)$.
2. The ascent on the cell: for each $(K, \nu) \in c$ with local uniformization and each $a \in K \setminus K^p$, the extension of $\nu$ to $K(a^{1/p})$ has local uniformization. This is $\mathrm{Asc}^{\mathrm{ff}}(c)$.
3. The descent on the cell: if $M^p \subseteq M' \subseteq M$ with $[M : M'] = p$, both with the valuation in $c$, and $\nu$ has local uniformization on $M$, then the restriction of $\nu$ to $M'$ has local uniformization. This is $\mathrm{Desc}^{\mathrm{ff}}(c)$.

Status: a claim of the plan, paper [U] (project note 08, Proposition 4.2.1, "project, elementary"; project note 02, Proposition 7.1.1). This handbook has no written proof of it in this form. The directions from part 1 to parts 2 and 3 are proved (Proposition 2.3.3). For the directions from part 2 or part 3 to part 1 we know no proof, even given Theorem 5.1.9 (Proposition 5.1.12, part 4). The plan writes T7$^{\mathrm{rc}}_m$ for part 2. As worded, part 2 is the function field form, which is Target T7 on the cell, and T7$^{\mathrm{rc}}$ is the model form $\mathrm{Asc}$ (Proposition 5.1.10, part 1; Remark 5.1.13).

Lean: not in Lean. The plan proposes the name `lu_cell_of_inseparableLU_of_ascent` in the file `Singularity/General/G2Reductions/FrobeniusSandwich.lean` (issue G2.3-1). The file is not on main.

The name comes from the fields $F^p \subseteq M' \subseteq F$. The map $y \mapsto y^p$ is an isomorphism of $F$ onto $F^p$, so the field $M'$ lies between two copies of the same valued field. Example 2.3.5 shows this with numbers.

### What is proved

**Theorem 2.3.2 (the sandwich in the model form).** Let $(r, s)$ be a cell of dimension $m$, and let $c$ be the class of its pairs.

1. $\mathrm{Asc}(c)$ and $\mathrm{Desc}(c)$ are equivalent, with no use of Theorem 5.1.9.
2. $\mathrm{LU}(c)$ implies $\mathrm{Asc}(c)$.
3. Given Theorem 5.1.9, $\mathrm{LU}(c)$, $\mathrm{Asc}(c)$ and $\mathrm{Desc}(c)$ are equivalent.

Status: proved, given the cited Theorem 5.1.9 [Tem13, Theorem 1.3.2] in part 3. It is Theorem 5.1.11 for the class of a cell. It is a result of this project with no outside reading.

Lean: for the class $\mathcal{C}(m, k)$ the direction from $\mathrm{Asc}$ to $\mathrm{LU}$ in part 3 is `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` (tamnd/singularity-lean#838), with the hypotheses `Singularity.localUniformization_inseparable` and `Singularity.RegularCenterPthRootStep p m`. The class of one cell, part 1 and the descent are not in Lean.

*Proof.* By Lemma 5.1.4, part 3, the class of a cell is stable (Definition 5.1.3). Theorem 5.1.11 holds for each stable class. Its parts 1 and 2 give part 1, its part 3 gives part 2, and its part 5 gives part 3. $\square$

We recall the direct proof that the ascent gives local uniformization, because it explains the name. It is Volume 9, Theorem 11.1.8, part 1, which the proof of Theorem 5.1.11, part 4, cites. The proof in Section 5.1 goes down the tower from $L$ to $F$ with $\mathrm{Desc}(c)$. Let $(F, \nu) \in c$ and let $S \subseteq \mathcal{O}_\nu$ be finite. Theorem 5.1.9 gives a finite purely inseparable extension $L/F$ with a regular model that contains $S$. Lemma 5.1.2 gives $q = p^e$ with $L^q \subseteq F$, so $L^q \subseteq F \subseteq L$. The Frobenius transport (Lemma 5.1.7) moves the regular model of $L$ to a regular model of $L^q$ that contains $S^q$, and $L^q$ is a copy of $L$. The field $F$ lies between $L^q$ and $L$, and Lemma 5.1.2, part 3, splits $F/L^q$ into steps of degree $p$. The pairs of each step are in $c$, because $c$ is stable. $\mathrm{Asc}(c)$ carries the regular model up through these steps to $F$, with $S^q$ inside, and Lemma 5.1.8 adds $S$. The model form is needed: each step must keep the model of the step before it. The function field form gives a model at each step, but not one that contains the model of the step before it.

**Proposition 2.3.3 (the easy direction of G2.3).** Let $(r, s)$ be a cell of dimension $m$, and let $c$ be the class of its pairs. Then $\mathrm{LU}(c)$ implies $\mathrm{Asc}^{\mathrm{ff}}(c)$ and $\mathrm{Desc}^{\mathrm{ff}}(c)$. So parts 2 and 3 of Problem 2.3.1 follow from part 1, with no use of Theorem 5.1.9.

Status: proved, elementary. It is Proposition 5.1.12, part 1, for the stable class of a cell.

Lean: for one pair, the claim that the field after a step lies in the cell of the field before it, so that local uniformization on the cell applies to it, is `Singularity.T7Assembly.hasLocalUniformization_of_step` (Volume 9, Corollary 11.2.7, for the cells of Volume 9, Definition 11.1.4). The descent is not in Lean.

*Proof.* Let $(K, \nu) \in c$, and let $L = K(a^{1/p})$ with the extension $w$ of $\nu$. Since $c$ is stable, $(L, w) \in c$, and $\mathrm{LU}(c)$ gives local uniformization of $w$. In the same way, if $(M, \nu) \in c$ and $M' \subseteq M$ is a step of degree $p$, then $(M', \nu) \in c$, and $\mathrm{LU}(c)$ applies. $\square$

**Remark 2.3.4 (what is missing for the reverse direction).** Let $\mathrm{UT}(c)$ say: for each $(F, \nu) \in c$ there is one finite purely inseparable extension $L/F$ on which the extension of $\nu$ has local uniformization, for all finite sets at once. Then $\mathrm{UT}(c)$ and part 2 of Problem 2.3.1 give part 1, and so do $\mathrm{UT}(c)$ and part 3 (Proposition 5.1.12, part 3). Theorem 5.1.9 is weaker: there the field $L$ depends on the finite set $S$. A proof of the reverse direction of G2.3 in the form of the plan needs a way around this, or the model form of Theorem 2.3.2. Remark 5.1.13 suggests that the Lean statements of G5 and G5.1 use the model form for this reason.

**Example 2.3.5 (a sandwich in the cell $(2, 0)$).** Let $K = k(x, y)$, and let $\nu$ be the monomial valuation with $\nu(x) = 1$ and $\nu(y) = \sqrt 2$. Its value group is $\mathbb{Z} + \mathbb{Z}\sqrt 2$ and its residue field is $k$, so $(K, \nu)$ is in the cell $(2, 0)$. The elements $x, y$ form a $p$-basis of $K$: $K^p = k(x^p, y^p)$ and $[K : K^p] = p^2$. Put $K' = k(x^p, y)$. Then $K^p \subseteq K' \subseteq K$, $K = K'(x)$, $x^p \in K'$ and $x \notin K'$, so $K' \subseteq K$ is a step of degree $p$, and so is $K^p \subseteq K'$, with $K' = K^p(y)$.

The map $\varphi(y') = y'^p$ is a ring isomorphism of $K$ onto $K^p$. It maps $k$ onto $k$, because $k$ is perfect, and $\nu(\varphi(y')) = p\,\nu(y')$, so it maps $\mathcal{O}_\nu$ onto $\mathcal{O}_\nu \cap K^p$. So $(K^p, \nu)$ is a copy of $(K, \nu)$, and the step $K' \subseteq K$ lies between two copies of the same valued field. The model $A = k[x, y]$ has the regular center $(x, y)$. Its image $\varphi(A) = k[x^p, y^p]$ is a model of $K^p$ with the regular center $(x^p, y^p)$ (Lemma 5.1.7, part 1). Along $K^p \subseteq K'$ the model $k[x^p, y]$ contains it and is regular at $(x^p, y)$, and along $K' \subseteq K$ the model $k[x, y]$ contains that. So in this example each ascent has a solution. The descent along $K' \subseteq K$ takes $B = k[x, y]$ to $B \cap K' = k[x^p, y]$, which is regular at $(x^p, y)$. In this cell local uniformization is known (Theorem 4.3.1), so the example shows only the shape of the fields.

**Remark 2.3.6 (the Lean pieces).** These Lean declarations are on main. None of them states G2.3.

- `Singularity.localUniformization_inseparable` is the theorem of Temkin (the map node SG0000001G, the known input G3.6). It is a named statement. The library does not prove it, and the theorems below take it as a hypothesis.
- `Singularity.IsInT7Class.exists_pthRoot_tower` (tamnd/singularity-lean#838) builds, from the theorem of Temkin, the field $K_0$ with $F^q \subseteq K_0 \subseteq F$, a regular center on $K_0$, and a tower of steps of degree $p$ from $K_0$ to $F$ inside $\mathcal{C}(n, k)$. This is the tower of the proof of Theorem 2.3.2.
- `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` (tamnd/singularity-lean#838) gives local uniformization on $\mathcal{C}(n, k)$ from the theorem of Temkin and the model ascent `Singularity.RegularCenterPthRootStep p n`.
- `Singularity.hasLocalUniformization_of_regularCenterInseparableStep` gives local uniformization over a perfect field $k$, for all valuations, from the theorem of Temkin and the hypothesis `Singularity.RegularCenterInseparableStep p n k`. This hypothesis moves one regular center up through one purely inseparable step of degree $p$. For $n \le 3$ it follows from local uniformization in dimension at most 3, and for $n = 4$ it is open.
- `Singularity.LocalUniformizationPthRootStep p n` is Target T7, the function field form, over the whole class. `Singularity.T3KernelTwo.localUniformizationPthRootStepCellFour_holds` proves it in the cell 4 of Volume 9, Definition 11.1.4, for each $n$. `Singularity.T3KernelTwo.localUniformizationPthRootStep_of_cellFive` gives it for $n \ge 4$ from the cell 5, which is open.

**Remark 2.3.7 (the open content).** If G2.3 holds, or if one works with the model form of Theorem 2.3.2, the open content of Layer I in dimension $m$ is the degree $p$ step on the open parts of the cells (Chapter 5). Project note 01 records that, for $m = 4$, Target T7 in the cell 5 is equivalent to the kernel $\mathrm{K3}_4$, given [KK09, Theorem 1.5] (Section 0.4). This is a record of the plan [P via note 01], and this section adds no proof of it. G2.3 is a reduction. It does not prove a case of Layer I. It shows that each route to Layer I must cross the degree $p$ step.

### Exercises

1. In Example 2.3.5, show that $1, x, \dots, x^{p-1}$ is a basis of $K$ over $K'$, and that $k[x, y] \cap K' = k[x^p, y]$.
2. Let $\nu$ be a valuation of a function field $F/k$ with $k$ perfect. Show that $y \mapsto y^p$ maps $\mathcal{O}_\nu$ onto $\mathcal{O}_\nu \cap F^p$.
3. In Example 2.3.5, find the value group of the restriction of $\nu$ to $K'$ and to $K^p$, and show that both pairs are in the cell $(2, 0)$.
4. Explain why the proof of Theorem 2.3.2 does not prove part 1 of Problem 2.3.1 from part 2. Hint: Remark 2.3.4.

### Status

- Problem 2.3.1 (G2.3) is a claim of the plan, paper [U]. This handbook has no written proof of it. It is not in Lean.
- Theorem 2.3.2 is proved, given the cited theorem of Temkin in part 3. The direction from the ascent to local uniformization on the whole class $\mathcal{C}(m, k)$ is proved in Lean.
- Proposition 2.3.3 is proved, elementary.
- Example 2.3.5 and Remarks 2.3.4, 2.3.6 and 2.3.7 add no new claim.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv:0804.1554. Cited: Theorem 1.3.2, in the affine form of Theorem 5.1.9, in Theorem 2.3.2, part 3, and in Problem 2.3.1.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete case, in Remark 2.3.7.
