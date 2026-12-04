---
title: The cases that stay open
nodes: []
sources: [KK05, KK09, CP19, CJS20, Tem13, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The cases that stay open

Sections 11.7 and 11.8 prove Target T7 in the cells 1, 2 and 3, and the form M of Target T7 in the cell 3 and for $n \le 3$. This section treats what is left: the cells 4 and 5, the monomial Jacobian statement $\mathrm{MJ}(n, k)$, a good ring of the field $K_0$ of the tower, and Problem 2.8.19 outside the cell 3. For each of them we say what is missing, what is known, and what the smallest open statement is. We prove two small positive results. The pairs with a discrete value group satisfy Target T7 in each dimension. For $n = 4$, Target T7$^{\mathrm{rc}}$ in the cells 4 and 5 is equivalent to the kernels K2 and K3 of Section 2.7. A table at the end lists the cells and what this chapter proves in each.

We say it plainly: Target T7 for $n = 4$ in the cells 4 and 5 is open. This holds apart from the tame part of the cell 4, where Corollary 11.12.3 proves it from Theorem 5.1.1, which is a claim by its Status, and apart from the pairs with a discrete value group. This section does not change that.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$, the cells of Definition 11.1.4, the statements T7, T7$^{\mathrm{rc}}$ of Definitions 11.1.2 and 11.1.3, and T7$^{\mathrm{M}}$ of Definition 11.8.2. A set $c$ of pairs of $\mathcal{C}(n, k)$ is *closed under steps* if for each $(K, \nu)$ in $c$ and each $a \in K \setminus K^p$ the pair $(K(a^{1/p}), w)$ lies in $c$, where $w$ is the extension of $\nu$. By Corollary 11.2.7 each cell, and each part of the cell 4, is closed under steps.

**Lemma 11.9.1 (sets closed under steps).** Let $c$ be a set of pairs of $\mathcal{C}(n, k)$ that is closed under steps. If each pair in $c$ has local uniformization, then T7 and T7$^{\mathrm{rc}}$ hold in $c$.

This statement is not in Lean in this form. For one pair, `Singularity.T7Proof.hasRegularCenter_image_of_hasLocalUniformization` (tamnd/singularity-lean#844) gives the regular center of T7$^{\mathrm{rc}}$ from local uniformization of $w$. `Singularity.T7Assembly.hasLocalUniformization_of_step` (#831) gives local uniformization of $w$ when each pair with the data of the cell of $(K, \nu)$ has local uniformization. The Lean proofs of T7 and T7$^{\mathrm{rc}}$ in the cells 2 and 3 follow this lemma.

Status: proved in this handbook. It is the proof of Theorem 11.1.8, part 2, for any set closed under steps.

*Proof.* Let $(K, \nu)$ be in $c$, let $a \in K \setminus K^p$, let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$. The pair $(K', w)$ lies in $c$, so $w$ has local uniformization. This is the conclusion of T7. For T7$^{\mathrm{rc}}$, let $S \subseteq K$ be finite, and assume that $\nu$ has a regular center on an affine model of $K/k$ that contains $S$. Then $S \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_w$, and local uniformization of $w$ for $S$ gives a regular center of $w$ on an affine model of $K'/k$ that contains $S$. $\square$

### The pairs with a discrete value group

**Proposition 11.9.2 (a discrete value group).** Let $n \ge 1$, and let $(K, \nu) \in \mathcal{C}(n, k)$ with $\Gamma_K \cong \mathbb{Z}$.

1. Let $t \in K$ with $\nu(t)$ the positive generator of $\Gamma_K$. Then $k[t]$ is dense in $\mathcal{O}_\nu$, and $k(t)$ is dense in $K$. So $(K, \nu)$ is in the complete case of Theorem 2.7.7, with $F_0 = k(t)$.
2. $\nu$ has local uniformization.
3. For each $a \in K \setminus K^p$, the pair $(K(a^{1/p}), w)$ has a value group isomorphic to $\mathbb{Z}$. So the set of these pairs is closed under steps, and T7 and T7$^{\mathrm{rc}}$ hold in it.

For $n \ge 4$ these pairs lie in the cell 5, because $s = n - 1 \ge 3$.

This statement is not in Lean.

Status: part 1 is proved in this handbook. It is Proposition 2.7.9, part 3, and Proposition 13.8.3, part 3. Part 2 is a theorem of the literature, [KK09, Theorem 1.5] (Theorem 2.7.7), with part 1. Part 3 is proved here from part 2 and Proposition 11.2.6.

*Proof.* Part 1. Scale the values so that $\nu(t) = 1$ and $\Gamma_K = \mathbb{Z}$. Let $y \in \mathcal{O}_\nu$, and let $j \ge 1$. We find $P \in k[t]$ with $\nu(y - P) \ge j$. Put $y_0 = y$. If $y_i \in \mathcal{O}_\nu$ is given, let $c_i \in k$ be its residue, which exists because $K\nu = k$. Then $\nu(y_i - c_i) \ge 1$, so $y_{i+1} = (y_i - c_i)/t$ lies in $\mathcal{O}_\nu$. By induction,
$$y = c_0 + c_1t + \dots + c_{j-1}t^{j-1} + t^jy_j,$$
and $P = \sum_{i < j}c_it^i$ has $\nu(y - P) = j + \nu(y_j) \ge j$. So $k[t]$ is dense in $\mathcal{O}_\nu$. Let $y \in K$ be arbitrary, and choose $N \ge 0$ with $\nu(t^Ny) \ge 0$. If $\nu(t^Ny - P) \ge j + N$, then $\nu(y - P/t^N) \ge j$. So $k(t)$ is dense in $K$. The element $t$ is transcendental over $k$, as in the proof of Proposition 11.7.2. On $k(t)$ the valuation is Abhyankar: it has the rational rank $1 = \operatorname{trdeg}_kk(t)$. So $K$ lies in the completion of a subfunction field on which $\nu$ is an Abhyankar valuation.

Part 2. By part 1 and [KK09, Theorem 1.5] (Theorem 2.7.7). The conditions of that theorem hold: the value group of $k(t)$ is $\mathbb{Z}$, which is torsion-free, and its residue field $k$ is separable over $k$.

Part 3. By Proposition 11.2.6, $(K(a^{1/p}), w) \in \mathcal{C}(n, k)$, and its value group is finitely generated of rational rank $1$. A torsion-free group of this kind is isomorphic to $\mathbb{Z}$. So the set is closed under steps. Part 2 and Lemma 11.9.1 give the rest. $\square$

The complete case is larger than the case $\Gamma \cong \mathbb{Z}$. We do not claim that the complete case is closed under steps. A step $K \subseteq K(a^{1/p})$ keeps the value group finitely generated, but we do not know that $K(a^{1/p})$ lies in the completion of a subfunction field with an Abhyankar valuation when $K$ does. So we use the complete case only through Theorem 2.7.7, cell by cell, as in Theorem 11.9.3.

### Target T7 for $n = 4$ and the kernels

**Theorem 11.9.3 (Target T7 for $n = 4$ and the kernels K2 and K3).** Let $n = 4$.

1. T7$^{\mathrm{rc}}$ holds in the cell 4 if and only if Conjecture 2.7.11 (kernel K2) holds for $k$.
2. T7$^{\mathrm{rc}}$ holds in the wild part of the cell 4 if and only if each pair in the Setting of Section 3.50 with $m = 3$ and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma < 3$ has local uniformization. This is the half on local uniformization of Target T3($3$) of Definition 7.1.2.
3. T7$^{\mathrm{rc}}$ holds in the cell 5 if and only if Conjecture 2.7.12 (kernel K3) holds for $k$.
4. T7$^{\mathrm{rc}}$($4, k$) holds if and only if K2 and K3 hold for $k$. In each case of parts 1 to 4, T7 holds in the same set of pairs.

This statement is not in Lean in this form. The "if" directions of parts 1, 3 and 4 are in Lean for each $n \ge 4$, parts 3 and 4 with a stronger hypothesis in place of K3. `Singularity.T7Proof.regularCenterPthRootStepCellFour_of_notFinitelyGenerated` (tamnd/singularity-lean#844) gives T7$^{\mathrm{rc}}$ in the cell 4 from kernel K2 (`Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p (n - 1)`). `Singularity.T7Proof.regularCenterPthRootStepCellFive_of_cells` gives T7$^{\mathrm{rc}}$ in the cell 5 from local uniformization in each cell $(r, s)$ with $r + s = n$ and $s \ge 2$ (`Singularity.LocalUniformizationCellAlgClosed p r s`). This hypothesis asks more than K3, because it includes the complete case. `Singularity.T7Proof.regularCenterPthRootStep_of_four_le` gives T7$^{\mathrm{rc}}$($n, k$) from T7$^{\mathrm{rc}}$ in the cells 4 and 5. The forms for T7 are `Singularity.T7Assembly.localUniformizationPthRootStepCellFour_of_notFinitelyGenerated`, `Singularity.T7Assembly.localUniformizationPthRootStepCellFive_of_cells` and `Singularity.T7Assembly.localUniformizationPthRootStep_of_four_le` (#831). The "only if" directions and part 2 are not in Lean. Target T7 for $n = 4$ is also the proposition `Singularity.LocalUniformizationPthRootStepFour p`. It is stated and open. The end theorem `Singularity.T7Proof.hasLocalUniformization_of_four_le` takes T7$^{\mathrm{rc}}$ in the cells 4 and 5 as its open inputs (Section 11.10).

Status: parts 1 to 3 are proved in this handbook from Theorem 11.1.8 and, in part 3, from [KK09, Theorem 1.5]. Part 4 uses also Theorem 11.7.4 [KK05, Theorem 1.1] and Theorem 11.7.5, which rests on Theorem 4.1.3, a result of this project that no outside expert has read. The proof is new in this form, and it is not yet in a journal. It is bookkeeping, and the kernels on the right side are open. So this theorem proves no case of Target T7.

*Proof.* By Theorem 11.1.8, part 3, T7$^{\mathrm{rc}}$ holds in a cell, or in a part of the cell 4, if and only if each pair in it has local uniformization, and then T7 holds there.

Part 1. A pair of the cell 4 for $n = 4$ is a pair $(F, \nu)$ with $\operatorname{trdeg}_kF = 4$, rank one, $F\nu = k$, $r = 3$ and $\Gamma_F$ not finitely generated. These are exactly the pairs of K2.

Part 2. By Lemma 11.8.1, parts 1 and 3, the wild pairs of the cell 4 for $n = 4$ are the pairs of the Setting with $m = 3$ and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma < 3$. In Definition 7.1.1 these are the wild fields, and T3($3$) asks M and local uniformization for them.

Part 3. A pair of the cell 5 for $n = 4$ has $r \le 2$. If it is in the complete case, Theorem 2.7.7 gives local uniformization. So each pair of the cell 5 has local uniformization if and only if each pair with $r \le 2$ that is not in the complete case has it. That is K3.

Part 4. By Theorem 11.1.8, part 3, T7$^{\mathrm{rc}}$($4, k$) holds if and only if each pair of $\mathcal{C}(4, k)$ has local uniformization. The cell 1 is empty for $n = 4$. The pairs of the cell 2 have local uniformization by Theorem 11.7.4, and the pairs of the cell 3 by Theorem 11.7.5. So the condition is local uniformization in the cells 4 and 5, which is K2 and K3 by parts 1 and 3. $\square$

So Target T7$^{\mathrm{rc}}$ for $n = 4$ is as hard as K2 and K3 together. By Theorem 13.1.7, K2 and K3 give local uniformization for each valuation of each function field of transcendence degree 4 over $k$. Target T7 does not give a shorter route to them: Theorem 11.1.8 uses T7$^{\mathrm{rc}}$, and Remark 11.1.9 explains why T7 alone does not give local uniformization.

### The tame part of the cell 4

**Proposition 11.9.4 (the tame part of the cell 4, from Theorem 5.1.1).** Let $n \ge 4$. Assume Theorem 5.1.1. Then each pair of the tame part of the cell 4 has local uniformization and the property M. T7, T7$^{\mathrm{rc}}$ and T7$^{\mathrm{M}}$ hold in the tame part of the cell 4.

This statement is not in Lean. The two forms of Theorem 5.1.1 are the propositions `Singularity.LocalUniformizationTameCorankOne p r` and `Singularity.PropertyMTameCorankOne p r`. Both are stated in Lean. The theorems `Singularity.T2Assembly.localUniformizationTameCorankOne_of_hypotheses` and `Singularity.T2Assembly.propertyMTameCorankOne_of_hypotheses` derive them from inputs that have Lean proofs on the main branch for a prime $p$ (Remark 11.12.5). The module `Singularity.T2Proof` (tamnd/singularity-lean#698, Volume 9, Section 5.18) proves both for each prime $p$, as a result of this project. The case $p = 0$ is proved in Lean too, as a result of this project (tamnd/singularity-lean#744, Volume 9, Section 5.19).

Status: a conditional statement. Its proof is short. Its hypothesis, Theorem 5.1.1, is a result of this project with a written proof that no outside expert has read, and the reader must treat it as a claim. Corollary 11.12.3 replaces this proposition. It has no hypothesis, and it uses Theorem 5.1.1 as a cited result. So T7 in the tame part of the cell 4 is proved from Theorem 5.1.1, which is a claim by its Status, and it has the standing of Theorem 5.1.1.

*Proof.* A pair of the tame part of the cell 4 is in the Setting with $m = n - 1$ and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$ (Lemma 11.8.1). Theorem 5.1.1 gives M and local uniformization. Theorem 11.1.8, part 2, for the tame part gives T7 and T7$^{\mathrm{rc}}$. Theorem 11.12.2, part 2, which replaces Corollary 11.8.9, part 1, gives T7$^{\mathrm{M}}$. $\square$

Corollary 11.12.3 gives the same conclusion with no hypothesis, and adds a good ring on each pair. What is missing in the tame part is an outside reading of Theorem 5.1.1, not a new idea. The written proof does not use Section 3.47 or Proposition 3.50.7 (the status of Theorem 5.1.1).

### The wild part of the cell 4

**Problem 11.9.5 (Target T7 in the wild part of the cell 4).** Let $n = 4$. Prove T7$^{\mathrm{rc}}$ in the wild part of the cell 4. Equivalently (Theorem 11.9.3, part 2), prove local uniformization for each pair of $\mathcal{C}(4, k)$ with $s = 1$ and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \le 2$.

Status: open. The statement on local uniformization is the proposition `Singularity.LocalUniformizationWildCorankOne p 3` in Lean. It is stated and open.

What is missing. A method that gives local uniformization, or M, for a wild field of the Setting with $m = 3$. Chapter 7 reduces this to the step by a $p$-th root (UP$_3$) of Definition 7.1.2 (Theorem 7.1.3, part 2), which is open (Problem 6.11.13). The Lean form of (UP$_m$) is the proposition `Singularity.StepByPthRootProblem p m`, stated and open.

What is known. All of the following are claims with written proofs that no outside expert has read.

1. Chapter 6 proves HR and M for the fields of separable dense type (Corollary 6.3.4) and for the fields with $d = s$ (Corollary 6.6.8).
2. Theorem 7.1.3, part 1 (Theorem 7.3.12), gives HR($F$) for each field with $d \le m$, and part 3 turns HR into M and local uniformization.
3. Remark 7.1.4, part 4: HR($F$) is open only for the fields with $s < m$ and $d = m + 1$.

In the wild case the proof of M through Proposition 3.50.7 uses Theorem 3.47.2 in case (a), for which the project knows no literature support (Chapter 6).

The smallest open statement. HR($F$), or equivalently M($F$) (Proposition 3.50.7), for one field $F$ of the Setting with $m = 3$, $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F \le 2$ and $d(F) = 4$. Given the claims above, a proof of this for each such field gives Problem 11.9.5. Corollary 7.1.5 shows that it is equivalent to (UP$_3$), again given the claims.

### The cell 5

**Problem 11.9.6 (Target T7 in the cell 5).** Let $n = 4$. Prove T7$^{\mathrm{rc}}$ in the cell 5. Equivalently (Theorem 11.9.3, part 3), prove kernel K3: local uniformization for each pair of $\mathcal{C}(4, k)$ with $r \le 2$ that is not in the complete case.

Status: open. This statement is not in Lean.

What is missing. A method for the pairs of transcendence defect $s \ge 2$ with a value group $\mathbb{Z}^2$ and a finite distance, and for the pairs whose value group is not finitely generated with $r \le 2$. The form M of this chapter does not apply here: Definition 3.50.1 and Proposition 3.50.7 need $s = 1$.

What is known.

1. The pairs with $\Gamma \cong \mathbb{Z}$, by Proposition 11.9.2. This is a theorem of the literature [KK09] with a proof in this handbook.
2. The pairs with $\Gamma \cong \mathbb{Z}^2$ in the complete case, by Theorem 2.7.7 [KK09, Theorem 1.5] (Corollary 13.8.6). For these pairs T7 is not known in general, because we do not know that the complete case is closed under steps.
3. Target T4 (Theorem 8.1.2, with $m = 2$ and $s = 2$): M and local uniformization when $F$ lies in the closure of a field $k(x_1, x_2, t_1)$ with $t_1$ immediate over $k(x_1, x_2)$, also with a finite distance. A claim with no outside reading. It is proved in Lean with no hypothesis in both forms: with $t_1 \in F$ (Corollary 8.1.3), as `Singularity.T4Final.propertyMCompleteFirstLevel_holds` and `Singularity.T4Final.localUniformizationCompleteFirstLevel_holds` (tamnd/singularity-lean#777), and in the closure form, with $t_1$ in a valued field over $F$, as `Singularity.T4Final.propertyMCompleteFirstLevelClosure_holds` and `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds` (tamnd/singularity-lean#768 and tamnd/singularity-lean#777).
4. Target T5 (Chapter 9, with $m = 2$): M for $F = k(x_1, x_2, t_1, t_2)$ in the cells 1, 2 and 3 of Chapter 9 (Proposition 9.2.1, Theorem 9.3.3, Section 3.59). Claims with no outside reading. The Lean statement of T5-R is `Singularity.PropertyMSecondLevel`, stated and not proved. In Lean it follows from the second level exchange SLE alone (`Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange`, Corollary 9.5.26), and SLE is open.
5. Target T9 (Theorem 10.1.1): M goes up along a step of transcendental type. A claim with no outside reading. Its Lean statement is `Singularity.PropertyMPseudoLimitStep`, proved with no hypothesis as `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (tamnd/singularity-lean#717). The form for a pseudo Cauchy sequence indexed by any totally ordered set with no largest element is proved as `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds` (tamnd/singularity-lean#770).

These results cover parts of the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$. They do not cover the cell, and they say nothing on a value group that is not finitely generated. Each of them gives local uniformization of a pair, and not that a step keeps the property. Section 11.17 studies the pairs of rational rank one whose value group is not finitely generated. It shows that they have no arc chart and are not in the complete case (Lemma 11.17.2), and it proves the conclusion of $\mathrm{MJ}$ only along a curve of high contact (Theorem 11.17.5). Section 11.18 shows that such a curve need not exist: for a pair with $n = 2$ and $\Gamma = \mathbb{Z}[1/2]$ the contact stays at most $5/2$ on every regular model above $k[x, y]$ (Theorem 11.18.7), so for $f = xy^4$ no regular chart above $k[x, y]$ satisfies the criterion of Theorem 11.17.5 (Corollary 11.18.8). Section 11.19 replaces the curve by a surface. It proves the conclusion of $\mathrm{MJ}$ along a surface chart at a good stage of the quadratic sequence of the surface (Theorem 11.19.7), with a value criterion in rational rank one (Corollary 11.19.9), and it covers the data $J_{\{y\}}(xy^4) = y^4S_0$ of Section 11.18 (Example 11.19.13). It also has an obstruction by a surface contact (Proposition 11.19.10). Section 11.20 proves the conclusion of $\mathrm{MJ}$ for the field $M = F$, every model and every element, for the pairs of $\mathcal{C}(3, k)$ of Proposition 11.19.11 (Theorem 11.20.6), but not for all subfields $M$ (Problem 11.20.11). Section 11.21 adds the subfields $k(x^{q_1}, y^{q_2}, z)$ with $q_1$ odd and $\gcd(N, q_2) = 1$ with a new surface field (Theorem 11.21.9). Section 11.23 frees the surface field from the generators $x, y, z$ and adds, for each odd $p$, the fields $F^p(xP + Q)$ with $P, Q \in k(y, z)$ and $P \ne 0$, for example $F^p(x)$ and $F^p(z + cx)$, and all the monomial subfields $M$ with $F^p \subseteq M \subseteq F$ (Theorems 11.23.3 and 11.23.7, Corollaries 11.23.8 and 11.23.9), but not the fields of Problem 11.23.12, for example $F^p(x + x^py)$. Section 11.24 adds $F^p(x + x^py)$ and more one-generator fields for odd $p$ (Theorem 11.24.2, Corollary 11.24.3), but other fields stay open (Problem 11.24.6). Section 11.22 moves the method to the pairs of $\mathcal{C}(4, k)$ of Definition 11.22.1, which lie in the cell 5. It proves the conclusion of $\mathrm{MJ}$ for the field $M = F$, every model and every element (Theorem 11.22.5), and for the subfields with an admissible system (Theorem 11.22.11), but not for the fields of Problem 11.22.15. None of these sections gives a new case of local uniformization for these pairs.

The smallest open statement. T5-R in the cell 4 of Chapter 9 with $m = 2$: the property M for $F = k(x_1, x_2, t_1, t_2)$ in Setting S of Definition 3.59.1 with no good pair inside $F$. This is a case of the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$ and a finite distance. Chapter 9 says that the case $m = 2$ of T5-R is open exactly there. It is not the whole of K3 for $\Gamma \cong \mathbb{Z}^2$: a general pair of this cell is a finite extension of a field $k(x_1, x_2, t_1, t_2)$, and the property M must still go up along this finite extension.

### The monomial Jacobian statement

**Remark 11.9.7 (MJ in the open cells).** Problem 11.6.5, $\mathrm{MJ}(n, k)$, is open for $n \ge 4$. Theorem 11.11.9 proves it for $n = 2$, as a result of this project that no outside referee has read. Theorem 11.13.8 proves $\mathrm{MJ}(F, \nu)$ for each pair with $s = 0$, and so in the cell 2, as a result of this project that no outside referee has read. Theorem 11.14.12 proves $\mathrm{MJ}(F, \nu)$ for each pair with $\Gamma_F \cong \mathbb{Z}$, and so in the part of the cell 5 with $\Gamma \cong \mathbb{Z}$, as a result of this project that no outside referee has read. The handbook does not prove it for $n = 3$ and $s = 1$, for $n = 3$ and $s = 2$ with a value group that is not finitely generated, in the cells 3 and 4, or in the rest of the cell 5. For the pairs of rational rank one with a value group that is not finitely generated, Theorem 11.17.5 proves the conclusion of $\mathrm{MJ}$ for one $M$, one $A$ and one $f$ when a regular system of parameters has a contact larger than $\min(\lceil\beta_0/2\rceil, \beta_1)$, for two Jacobian orders $\beta_0$ and $\beta_1$ of $f$ along its curve. Proposition 11.17.6 shows that a translation of the parameters by polynomials in $t$ keeps the contact below a finite bound, and Problem 11.17.7 asks for such parameters. Corollary 11.18.8 shows that the statement of Problem 11.17.7 is false: for a pair with $n = 2$ and $\Gamma = \mathbb{Z}[1/2]$ every regular model above $k[x, y]$ has a contact at most $5/2$, while $f = xy^4$ has $\min(\lceil\beta_0/2\rceil, \beta_1) \ge 3$ on each of them. Corollary 11.18.2 shows that a solution for all $f$ above $A$ needs an unbounded contact above $A$ (Problem 11.18.9). Theorem 11.19.7 proves the conclusion of $\mathrm{MJ}$ along a surface chart, with a divisor of one or two components that the quadratic sequence of the surface produces, and Corollary 11.19.9 gives a value criterion in rational rank one. Proposition 11.19.12 proves the conclusion of $\mathrm{MJ}$ for one pair of $\mathcal{C}(3, k)$, the field $M = F$, the model $k[x, y, z]$ and each $f$ with $\partial_zf \ne 0$, and Problem 11.19.15 asks for adapted surface charts in general. Theorem 11.20.6 proves the conclusion of $\mathrm{MJ}$ for the pairs of Proposition 11.19.11, the field $M = F$, every affine model and every $f \notin F^p$, and Corollary 11.20.8 adds the subfields $k(x^q, y^q, z^{qq'})$. Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11 add the subfields $k(x^{q_1}, y^{q_2}, z)$ with $q_1$ odd and $\gcd(N, q_2) = 1$, their Frobenius images, and $k(x^p, y^p, z)$ for each odd $p$, with a new surface field. Theorem 11.23.7 and Corollaries 11.23.8 and 11.23.9 add, for each odd $p$, the fields $F^p(xP + Q)$ with $P, Q \in k(y, z)$ and $P \ne 0$ and all the monomial subfields of index $p$ and $p^2$, with a surface field that does not need generators in $x, y, z$. Theorem 11.24.2 and Corollary 11.24.3 add, for each odd $p$, more fields $F^p(h)$ with a twisted curve element, among them $F^p(x + x^py)$. Theorem 11.25.5 carries the conclusion from a field $M_0$ to each finite separable extension $M$ that lies in the henselization of $M_0$, in each dimension, under the local uniformization hypothesis (LU) and the bounded depth hypothesis (BD) of Definition 11.25.3 for $M_0$. It works in each dimension, so also in the cells 4 and 5, but there (LU) is open in general and (BD) is not known for any pair there, so it gives nothing unconditional (Problem 11.25.12). Theorem 11.26.3 proves (BD) for the fields with a surface system, which lie in $\mathcal{C}(3, k)$, and Corollary 11.26.5 gives the fields $F^p(x + G)$ that it states, for odd $p$. Theorem 11.22.5, Theorem 11.22.11 and Corollary 11.22.12 prove the same kind of results for the pairs of $\mathcal{C}(4, k)$ of Definition 11.22.1, in the cell 5. The other subfields of finite index stay open (Problems 11.20.11, 11.21.13, 11.22.15, 11.23.12, 11.24.6 and 11.26.7), so $\mathrm{MJ}(F, \nu)$ is not proved for these pairs. These are results of this project, and no outside referee has read their proofs. By Corollary 11.6.4, part 2, MJ in a cell gives local uniformization and Target T7 in the cell. In the cells 2 and 3 these conclusions are known by Theorems 11.7.4 and 11.7.5, so MJ there gives nothing new. In the tame part of the cell 4, Corollary 11.12.3 proves these conclusions from Theorem 5.1.1, which is a claim by its Status, and MJ would give a proof that does not rest on Theorem 5.1.1. The smallest case where MJ would give a new result is the wild part of the cell 4 with $n = 4$: by Theorem 11.9.3, part 2, it would give the half of T3($3$) on local uniformization. Section 11.6 shows the obstacles: the equality $J_{D'}(f) = J_D(f)R_1$ of Lemma 11.6.6 holds for blow-ups of strata, and for other centers the inclusion can be strict, a blow-up of another center can make a principal ideal not principal (Example 11.6.7), and in case D no decomposition of $f$ is a best approximation by $p$-th powers (Lemma 11.6.8).

This statement is not in Lean.

### A good ring of $K_0$

**Problem 11.9.8 (a good ring of $K_0$).** Let $(F, \nu)$ be a wild pair of the Setting with $m \ge 3$, let $S \subseteq \mathcal{O}_\nu$ be finite, and let $L$ and $K_0 = L^q$ be as in Proposition 11.1.6. Show that $K_0$ has a good ring.

Status: open. This is the literal reading, the reading (A) of Definition 11.28.1, where each admissible $L$ must work. Given claims of Chapter 7, the weaker reading (E), where we may choose $L$ and which the hypothesis of Proposition 11.8.5 uses, holds (Corollary 11.28.6). The reading (E) gives M($F$) for no new field. This statement is not in Lean.

What is missing. Theorem 11.1.5 gives a regular center of $w$ on an affine model of $L$, and so a regular center of $\nu$ on $K_0$ (Proposition 11.1.6, part 2). A good ring needs more: parameters $x_1, \dots, x_m$ whose values are linearly independent over $\mathbb{Q}$. We do not know how to get them from a regular center. By Proposition 11.8.4, part 2, the problem is the same as M($L$), and $L$ is a wild field of the Setting (Propositions 11.2.6 and 11.8.4, part 1). So the problem is a case of T3($m$), the half on M.

What is known. A good ring of $K_0$ exists when $\Gamma_F$ is finitely generated or $m \le 2$ (Theorem 11.8.8, part 3). It exists when $F$ is tame, with the standing of Theorem 5.1.1, which is a claim by its Status: then $K_0$ is in the Setting by Proposition 11.8.4, part 1, and it is tame by Lemma 11.8.1, part 4, along the tower $K_0 = M_0 \subsetneq \dots \subsetneq M_r = F$, and Theorem 11.12.2, part 1, gives a good ring of $K_0$. With a good ring of $K_0$ and T7$^{\mathrm{M}}$ along the tower, Proposition 11.8.5, part 3, gives M($F$).

The smallest open statement. M($L$) for one wild field $L$ of the Setting with $m = 3$ and $d(L) = 4$, as in Problem 11.9.5.

Section 11.28 studies this problem. The field $L = F(x^{1/q})$ of Chapter 7, with an admissible family $x$ and a large $q$, has HR by Theorem 7.4.19, a claim, and so $K_0 = F^q(x)$ has a good ring (Theorem 11.28.5). This gives the reading (E). The reading (A) is equivalent to the statement that a regular center gives a good ring on each wild field (Theorem 11.28.7), and it stays open. Given the claims and Proposition 11.8.3, M on all wild fields with the rational rank $m$ is equivalent to Problem 11.9.9 for them and to Problem 11.28.9 for all data, on one immediate link of a Frobenius tower (Theorems 11.28.8 and 11.28.10). Problem 11.28.9 is a case of Problem 11.9.9, not of this problem. The smallest open statement above does not change.

### Problem 2.8.19 outside the cell 3

**Problem 11.9.9 (the step of case D with a good ring below).** Let $(E, \nu)$ be a wild field of the Setting with $m \ge 3$ and a good ring, let $a \in E \setminus E^p$, and assume that the step $E' = E(a^{1/p})$ is in case D. Show that $E'$ has a good ring.

Status: open. This statement is not in Lean.

This is Problem 2.8.19 for the fields where Section 11.8 does not solve it. By Theorem 11.8.7 it is the form M of Target T7 for the wild fields.

What is missing. A tool that moves the property M across a purely inseparable immediate step. Lemma 3.45.8 and Theorem 3.45.12 do not apply (Remark 11.8.10).

What is known. Problem 2.8.19 holds when $\Gamma_E$ is finitely generated (Theorem 11.8.8, part 1), when $m \le 2$ (Theorem 11.8.8, part 2), over a rational base with $\Gamma = \bigoplus_i\mathbb{Z}\nu(u_i)$ (Proposition 11.8.6), when $E$ is tame, by Theorem 11.12.2, part 2, with the standing of Theorem 5.1.1, which is a claim by its Status, and, given the claim of Corollary 11.8.9, part 2, when $d(E') \le m$.

The smallest open statement. Problem 11.9.9 with $m = 3$ and $d(E') = 4$. Note that $d(E') = d(E)$, because the completion of $E'$ is a finite extension of the completion of $E$, and a finite extension keeps the $p$-degree (Exercise 3).

Section 11.29 extends the known cases. Theorem 11.29.6 gives a good ring of $E'$ for each unobstructed step, that is, when $E^p(a)$ contains a monomial $x^bu$ with $b \notin p\mathbb{Z}^m$ or an element of $\mathfrak{m}_R \setminus \mathfrak{m}_R^2$ with the right values, on some good ring $R$ of $E$. Theorem 11.29.8 and Corollary 11.29.9 treat the steps whose generator lies in a subfield of transcendence degree at most $3$. Examples 11.29.14 and 11.29.15 give explicit good rings above steps of case D with $m = 3$ and $d(E') = 4$ over the field of Corollary 6.10.17. Example 11.29.14 has only the claim of Corollary 6.10.17 as input, and Example 11.29.15 has the claims of Section 6.10 and Theorem 3.48.7 as input. Corollary 11.27.4 also covers these steps, with more claims. These are results of this project, not in a journal. No outside referee has read the proofs. What stays open is the obstructed step, Problem 11.29.17. With Section 11.28, and given the claims of Theorem 11.28.10, part 2, and Lemma 7.4.21, the smallest open statement becomes Problem 11.28.9 for one link that is obstructed. Problem 11.9.9 stays open.

### The table of the cells

The table lists the cells of Definition 11.1.4 and what this chapter proves in each. "Known" means a theorem of the literature. "Proved" means proved in this handbook, with the status that the named result states. "Claim" means a result of this project that rests on a claim with no outside reading. "Open" means that no proof is known to us. The column on M is empty where $s \ne 1$, because the form M of Definition 11.8.2 is defined only for $s = 1$.

| Cell | Condition | Local uniformization | T7 and T7$^{\mathrm{rc}}$ | M across the step | This chapter |
|---|---|---|---|---|---|
| 1 | $n = 1$ | proved, also in Lean (Proposition 11.7.2) | proved, each step in case R; T7 also in Lean | (not defined, $s = 0$) | Proposition 11.7.2 |
| 1 | $n \in \{2, 3\}$ | known [Abh56s], [CP08], [CP09] | known, with Theorem 11.1.8; in Lean from the cited theorems | proved for $s = 1$ from Theorem 3.48.7 | Theorem 11.7.3, Theorem 11.8.8 |
| 2 | $n \ge 4$, $s = 0$ | known [KK05]; in Lean through Theorem 13.7.5 | known, each step in case R; in Lean through Theorem 13.7.5 | (not defined) | Theorem 11.7.4 |
| 3 | $n \ge 4$, $s = 1$, $\Gamma$ finitely generated | proved from Theorem 4.1.3, also in Lean | proved from Theorem 4.1.3, T7 and T7$^{\mathrm{rc}}$ also in Lean | proved from Theorem 4.1.3, also in Lean | Theorem 11.7.5, Theorem 11.8.8 |
| 4, tame | $s = 1$, $\Gamma$ not finitely generated, $\dim\Gamma/p\Gamma = n - 1$ | claim (Theorem 5.1.1) | claim | claim | Corollary 11.12.3, Theorem 11.12.2 |
| 4, wild | $s = 1$, $\dim\Gamma/p\Gamma < n - 1$ | open (T3) | open; for $n = 4$, T7$^{\mathrm{rc}}$ is equivalent to the half of T3($3$) on local uniformization | open (Problem 11.9.9) | Theorem 11.9.3, Problem 11.9.5 |
| 5 | $s \ge 2$, $\Gamma \cong \mathbb{Z}$ | known [KK09] | known, with Proposition 11.9.2 | (not defined) | Proposition 11.9.2; MJ by Theorem 11.14.12 |
| 5 | $s \ge 2$, other $\Gamma$ | open (K3 for $n = 4$); parts are known or claims | open; for $n = 4$, T7$^{\mathrm{rc}}$ is equivalent to K3 | (not defined) | Theorem 11.9.3, Problem 11.9.6; for $\operatorname{rr}\Gamma = 1$, MJ along a curve of high contact by Theorem 11.17.5, such a curve need not exist by Corollary 11.18.8, MJ along a surface chart by Theorem 11.19.7, MJ for $M = F$ and every model for the pairs of Proposition 11.19.11 by Theorem 11.20.6, for more subfields by Theorem 11.21.9, for the fields $F^p(xP + Q)$ and the monomial subfields of index $p$ and $p^2$ with $p$ odd by Theorems 11.23.3 and 11.23.7, for $F^p(x + x^py)$ and more one-generator fields by Theorem 11.24.2, a transfer along Hensel extensions under a bounded depth hypothesis by Theorem 11.25.5, bounded depth for surface systems and the fields $F^p(x + G)$ by Theorem 11.26.3 and Corollary 11.26.5, for pairs of $\mathcal{C}(4, k)$ by Theorems 11.22.5 and 11.22.11, and Problems 11.17.8, 11.19.15, 11.20.11, 11.21.13, 11.22.15, 11.23.12, 11.24.6, 11.25.12 and 11.26.7 |

In the cells 2, 3 and 5 with $\Gamma \cong \mathbb{Z}$ the proofs of Target T7 do not use its hypothesis: they prove local uniformization above the step directly. In no cell does this chapter prove a step from local uniformization below to local uniformization above that uses the hypothesis below. In the cell 4 for $n = 4$, apart from the tame part, where Corollary 11.12.3 proves it from Theorem 5.1.1, which is a claim by its Status, and in the cell 5 for $n = 4$, apart from $\Gamma \cong \mathbb{Z}$, Target T7 is open.

### Worked examples

**Example 11.9.10 (a step of case D with a discrete value group).** Let $t$ be a variable, and choose $u_1, u_2, u_3 \in k[[t^p]]$ that are algebraically independent over $k(t^p)$. They exist, because $k((t^p))$ has an infinite transcendence degree over $k(t^p)$, as in Example 11.2.11. They are algebraically independent over $k(t)$ too, because $k(t)$ is algebraic over $k(t^p)$. Let $K = k(t, u_1, u_2, u_3) \subseteq k((t))$ with the $t$-adic valuation. Then $\Gamma_K = \mathbb{Z}$ and $K\nu = k$, so $(K, \nu) \in \mathcal{C}(4, k)$ with $r = 1$ and $s = 3$. It lies in the cell 5. Let $a = u_1$. It is one of four variables of a rational function field, so $a \notin K^p$. Write $u_1 = \sum_ic_it^{pi}$, and put $h_j = \sum_{i < j}c_i^{1/p}t^i$. Then $\nu(u_1 - h_j^p) \ge pj$, so $\delta(a) = \infty$, and the step $K' = K(u_1^{1/p})$ is in case D. By Proposition 11.9.2, part 3, $\Gamma_{K'} \cong \mathbb{Z}$, and the extension $w$ has local uniformization. Here $K' = k(t, v_1, u_2, u_3)$ with $v_1 = \sum_ic_i^{1/p}t^i$, and $k(t)$ is dense in $K'$. This step of defect satisfies Target T7, because the value group is discrete. Nothing like this is known when $\Gamma_K$ is not discrete.

**Example 11.9.11 (a wild pair of the cell 4).** Let $m = 3$, and let $F = k(x_1, x_2, x_3, t)$ be the field of Corollary 6.10.17, with $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$, $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 2$ and $d(F) = 4$. Corollary 6.10.17 is a claim with a written proof. The pair lies in the wild part of the cell 4 with $n = 4$. The field is a rational function field with the parameters $x_1, x_2, x_3$ of linearly independent values, so HR($F$) holds with $F = k(x, t)$. Theorem 7.1.3, part 3, gives M($F$) and local uniformization, with the status of Proposition 3.50.7 in the wild case. Let $a \in F \setminus F^p$, and let $F' = F(a^{1/p})$. By Lemma 11.8.1, part 4, $F'$ is wild, and $d(F') = d(F) = 4$ (Exercise 3). For some $a$ the field $F'$ is again rational with good parameters: for $a = t$ we get $F' = k(x_1, x_2, x_3, t^{1/p})$, a rational function field over the same $x$, so HR($F'$) holds with $F' = k(x, t^{1/p})$. Exercise 5 treats $a = x_1$. For a general $a$ the field $F'$ need not be rational in an evident way. But Corollary 11.27.4 shows, given the claims of Chapters 3 and 6 that it names, among them (UP$_1$) and Theorem 3.47.2 in case (a), that HR($F'$), M($F'$) and local uniformization hold for each $a$, through the completion: Corollary 6.19.24, part 4, and Theorem 7.1.3, part 3. So Target T7 for this pair holds given these claims. The pair is a case of Problem 11.9.5 and, if the step is in case D, of Problem 11.9.9, and these problems stay open in general. Section 11.27 states the smallest open statement that this method leaves (Problem 11.27.13).

### Exercises

1. Show that the set of the pairs of $\mathcal{C}(n, k)$ with $\Gamma \cong \mathbb{Z}^r$, for a fixed $r$, is closed under steps. Explain why this does not show that the set of the pairs in the complete case is closed under steps. Hint: Proposition 11.2.6. Let $K$ lie in the completion of $F_0$, and let $\theta^p = a \in K$. The field $F_0(\theta)$ need not be algebraic over $F_0$, because $a$ need not lie in $F_0$, so it is not a candidate for the new field $F_0'$. We know no other choice.
2. In the proof of Proposition 11.9.2, part 1, compute the elements $c_i$ for $K = k(t)$ and $y = 1/(1 - t)$. Hint: $c_i = 1$ for each $i$.
3. Let $E'/E$ be a finite extension of fields of characteristic $p$ with $[E : E^p] = p^d$ finite. Show that $[E' : E'^p] = p^d$. Conclude that $d(E') = d(E)$ in Problem 11.9.9. Hint: compute $[E' : E^p]$ in two ways through $E'^p$ and $E$, with $[E'^p : E^p] = [E' : E]$. The completion of $E'$ is $\hat E(a^{1/p})$, a finite extension of $\hat E$.
4. Check the table of the cells for $n = 4$ against the table of Section 2.7: match each row $(r, s)$ with a value group there to a row here. Hint: $(4, 0)$ is the cell 2, $(3, 1)$ with $\mathbb{Z}^3$ is the cell 3, $(3, 1)$ not finitely generated is the cell 4, and $(2, 2)$ and $(1, 3)$ are the cell 5.
5. Let $(F, \nu)$ be as in Example 11.9.11, and let $a = x_1$. Show that $F' = k(x_1^{1/p}, x_2, x_3, t)$, compute $\Gamma_{F'}$, and show that HR($F'$) holds. Hint: $\Gamma_F$ already contains $\mathbb{Z}[1/p]$, so $\Gamma_{F'} = \Gamma_F$ and the step is immediate. It is in case D, and HR still holds, because $F'$ is rational in $x_1^{1/p}, x_2, x_3, t$.

### What this section does not prove

- It does not prove Target T7 in the wild part of the cell 4 or in the cell 5 for $n = 4$, apart from the pairs with $\Gamma \cong \mathbb{Z}$. Theorem 11.9.3 shows that T7$^{\mathrm{rc}}$ in these cases is equivalent to the half of T3($3$) on local uniformization (the wild part) and to the open kernel K3.
- It does not prove Theorem 5.1.1. Corollary 11.12.3 proves T7 in the tame part of the cell 4 from Theorem 5.1.1, so T7 there has the standing of Theorem 5.1.1, a claim by its Status.
- It does not prove $\mathrm{MJ}(n, k)$ for any $n \ge 2$. Theorem 11.11.9 proves $\mathrm{MJ}(2, k)$, and Theorem 11.13.8 proves $\mathrm{MJ}(F, \nu)$ for the pairs with $s = 0$. Theorem 11.17.5 proves the conclusion of $\mathrm{MJ}$ only along a curve of high contact, for each pair, and Corollary 11.18.8 shows that such a curve need not exist. Theorem 11.19.7 proves the conclusion of $\mathrm{MJ}$ only along a surface chart at a good stage, and Proposition 11.19.12 only for one model of one pair of $\mathcal{C}(3, k)$ and the elements $f$ with $\partial_zf \ne 0$. Theorem 11.20.6 proves it for the pairs of Proposition 11.19.11 only for the field $M = F$, with each model and each element, and Corollary 11.20.8 only for the subfields $k(x^q, y^q, z^{qq'})$. Theorem 11.21.9 adds only the subfields $k(x^{q_1}, y^{q_2}, z)$ with $q_1$ odd and $\gcd(N, q_2) = 1$. Theorems 11.23.3 and 11.23.7 add only the fields with a surface system, among them, for odd $p$, the fields $F^p(xP + Q)$ and the monomial subfields $M$ with $F^p \subseteq M \subseteq F$, Theorem 11.24.2 adds only the fields $F^p(h)$ with a twisted curve element that it states, and the fields of Problem 11.24.6 stay open. Theorem 11.25.5 carries the statement to finite separable extensions inside the henselization only under the hypothesis (BD). Theorem 11.26.3 proves (BD) for the surface charts of the fields with a surface system, and Corollary 11.26.5 adds, for odd $p$, only the fields $F^p(x + G)$ that it states. The other fields stay open (Problem 11.26.7). Theorem 11.22.5 proves it for the pairs of Definition 11.22.1 only for the field $M = F$, and Theorem 11.22.11 only for the subfields with an admissible system.
- It does not prove that the complete case is closed under steps.
- It does not give a good ring of $K_0$ for the wild fields, and it does not solve Problem 2.8.19 for them.
- It does not prove local uniformization in dimension 4 or the open problem $\mathrm{Res}(p, 4)$.

### Status

- Lemma 11.9.1 is proved in this handbook.
- Proposition 11.9.2 is proved in this handbook from [KK09, Theorem 1.5].
- Theorem 11.9.3 is proved in this handbook as bookkeeping. Its part 4 uses Theorem 4.1.3. Its right sides, K2 and K3, are open, so it proves no case of Target T7.
- Proposition 11.9.4 is conditional on Theorem 5.1.1, a claim. Corollary 11.12.3 replaces it, with the standing of Theorem 5.1.1.
- Problems 11.9.5, 11.9.6, 11.9.8 and 11.9.9 are open. For Problem 11.9.8 this is the literal reading (A) of Definition 11.28.1. Given claims of Chapter 7, its weaker reading (E) holds (Corollary 11.28.6).
- Remark 11.9.7 reports the status of Problem 11.6.5, which is open for $n \ge 4$.
- Example 11.9.11 uses Corollary 6.10.17, a claim.
- Theorem 11.9.3 is in Lean in part: the "if" directions of parts 1, 3 and 4 hold for each $n \ge 4$, parts 3 and 4 with a stronger hypothesis in place of K3 (tamnd/singularity-lean#831, #844). The other statements of this section are not in Lean. Target T7 for $n = 4$, the wild part of the cell 4, (UP$_m$) and T5-R are stated in Lean as propositions, and none of them has a proof there. T9 is stated in Lean and proved there (tamnd/singularity-lean#717). The two Lean forms of Theorem 5.1.1, which give the tame part of the cell 4, are stated too. For each prime $p$ both are proved in Lean, as a result of this project (tamnd/singularity-lean#698, Remark 11.12.5). The case $p = 0$ is proved in Lean too, as a result of this project (tamnd/singularity-lean#744, Volume 9, Section 5.19).

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Theorem 1.1, through Theorem 11.7.4, in Theorem 11.9.3, part 4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, the complete case, in Proposition 11.9.2 and Theorem 11.9.3, part 3.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Theorem 1.1, through Theorem 3.48.7, in the table.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: Corollary 0.4, through Theorem 3.48.7, in the table.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: Theorem 11.1.5, through Theorem 11.1.8, and in Problem 11.9.8.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the facts on completions and henselizations through Sections 2.7 and 3.45.
