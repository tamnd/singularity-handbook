---
title: "The cell (3, 1)"
nodes: []
sources: [KK09, Zar40, CP19, ZS2, KK05, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The cell (3, 1)

The cell $(3, 1)$ is the class of the valuations of rank one with $d = 0$ and rational rank 3 on a function field of transcendence degree 4. Its transcendence defect is $s = 1$, so it is the first cell after the Abhyankar cell. This section splits the cell by its value group. If the group is finitely generated, then it is $\mathbb{Z}^3$, and Theorem 4.1.1 (Target T1) gives local uniformization. If the group is not finitely generated, then the cell is the kernel K2, Conjecture 2.7.11, and it is open. Targets T2 and T3 are methods for two parts of K2. This section states exactly what each of them proves, what each of them claims, and where each of them stops.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, $F/k$ is a function field of transcendence degree 4, and $\nu$ is a valuation of $F/k$ with value group $\Gamma$ and residue field $\kappa_\nu$. We say that $\nu$ is in the cell $(3, 1)$ if $\nu$ has rank one, $d = 0$ and $r = 3$ (Definition 13.1.4). Then $s = 4 - 3 - 0 = 1$. An ordered group of rank one is archimedean, so it embeds in $(\mathbb{R}, +)$ as an ordered group by the theorem of Hölder [ZS2, Chapter VI]. We fix such an embedding. For a torsion free abelian group $G$ we write
$$e(G) = \dim_{\mathbb{F}_p} G/pG.$$
For a valued field $(F, \nu)$ in the cell we write $\delta(F)$ for the integer with $[\hat F : \hat F^p] = p^{\delta(F)}$, where $\hat F$ is the completion of $F$. Definition 7.1.1 writes $s$ for $e(\Gamma)$ and $d$ for $\delta(F)$. In this chapter $s$ and $d$ are the transcendence defect and the residue transcendence degree, so we use the new letters. If $p = 0$, local uniformization holds for each valuation of each function field by the theorem of Zariski [Zar40], and the cell needs no work. This is why we assume $p > 0$.

### Groups of finite rational rank

The split of the cell rests on two elementary facts about torsion free groups.

**Lemma 13.9.1 (torsion free groups of finite rational rank).** Let $G$ be a torsion free abelian group of rational rank $r = \dim_\mathbb{Q}(G \otimes_\mathbb{Z} \mathbb{Q})$, with $r$ finite, and let $p$ be a prime.

1. $e(G) \le r$.
2. $G$ is finitely generated if and only if $G \cong \mathbb{Z}^r$.
3. If $G \cong \mathbb{Z}^r$, then $e(G) = r$.

Status: elementary.

Lean: part 2 for value groups is `Singularity.nonempty_valueGroup_linearEquiv_fin`, and part 3 in the form of a family that is independent modulo $p$ is `Singularity.isIndependentModP_of_linearEquiv`. Both are proved. Part 1 is not in Lean.

*Proof.* Since $G$ is torsion free, the map $G \to G \otimes_\mathbb{Z} \mathbb{Q}$ is injective, because $G \otimes_\mathbb{Z} \mathbb{Q}$ is the localization of $G$ at $\mathbb{Z} \setminus \{0\}$.

1. Let $g_0, \dots, g_r \in G$. Their images in the vector space $G \otimes_\mathbb{Z} \mathbb{Q}$ of dimension $r$ are linearly dependent. Clear the denominators of a relation. This gives integers $c_0, \dots, c_r$, not all 0, with $\sum_i c_i g_i = 0$ in $G \otimes_\mathbb{Z} \mathbb{Q}$, and so in $G$ by the injectivity. Let $c$ be the greatest common divisor of the $c_i$. Then $c \cdot \sum_i (c_i/c) g_i = 0$, and $G$ is torsion free, so $\sum_i (c_i/c) g_i = 0$. The integers $c_i/c$ have no common prime factor, so $p$ does not divide one of them. So the images of $g_0, \dots, g_r$ in $G/pG$ satisfy a relation over $\mathbb{F}_p$ with a nonzero coefficient. Each $r + 1$ elements of $G/pG$ are linearly dependent over $\mathbb{F}_p$, so $e(G) \le r$.
2. If $G \cong \mathbb{Z}^r$, then $G$ is finitely generated. Conversely, a finitely generated torsion free abelian group is free, by the structure theorem of finitely generated abelian groups. So $G \cong \mathbb{Z}^m$ for some $m$. Then $G \otimes_\mathbb{Z} \mathbb{Q} \cong \mathbb{Q}^m$, so $m = r$.
3. $\mathbb{Z}^r/p\mathbb{Z}^r = \mathbb{F}_p^r$ has dimension $r$ over $\mathbb{F}_p$. $\square$

A group of rational rank $r$ that is not finitely generated can have each value of $e$ from $0$ to $r$. For $r = 3$, let $\ell \ne p$ be a prime. The groups $\mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$, $\mathbb{Z}[1/p] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$, $\mathbb{Z}[1/p] + \mathbb{Z}[1/p]\sqrt 2 + \mathbb{Z}\sqrt 3$ and $\mathbb{Z}[1/p] + \mathbb{Z}[1/p]\sqrt 2 + \mathbb{Z}[1/p]\sqrt 3$ in $\mathbb{R}$ have $e = 3, 2, 1, 0$ (Exercise 1).

### The split of the cell

**Lemma 13.9.2 (the cell $(3, 1)$ and the Setting of Chapters 4 to 7).** The valuation $\nu$ is in the cell $(3, 1)$ if and only if $\nu$ has rank one, $\kappa_\nu = k$ and $r = 3$. So the cell $(3, 1)$ is the class of the valued fields of Theorem 4.1.3, of Theorem 5.1.1 and of the Setting of Definition 7.1.1, each with $m = 3$, apart from the condition on the group.

Status: elementary.

Lean: the step from $\kappa_\nu = k$ to $d = 0$ is `Singularity.residueTrdeg_eq_zero_of_surjective`. The lemma itself is not in Lean.

*Proof.* If $\nu$ is in the cell, then $d = 0$, and Remark 13.1.6 gives $\kappa_\nu = k$. Conversely, if $\kappa_\nu = k$, then $d = \operatorname{trdeg}_k \kappa_\nu = 0$. In both directions $\nu$ has rank one and $r = 3$. The valued fields of Theorem 4.1.3, of Theorem 5.1.1 and of Definition 7.1.1 with $m = 3$ are the fields $F/k$ with $\operatorname{trdeg}_k F = m + 1 = 4$ and a valuation of rank one, trivial on $k$, with residue field $k$ and value group of rational rank $m = 3$. Theorem 4.1.3 asks in addition that the group is finitely generated, and Theorem 5.1.1 asks that $e(\Gamma) = 3$. $\square$

**Lemma 13.9.3 (the three parts of the cell).** Let $\nu$ be in the cell $(3, 1)$. Then $0 \le e(\Gamma) \le 3$, and exactly one of these holds.

1. $\Gamma \cong \mathbb{Z}^3$. Then $e(\Gamma) = 3$.
2. $\Gamma$ is not finitely generated, and $e(\Gamma) = 3$. We call this the *tame part* of K2.
3. $\Gamma$ is not finitely generated, and $e(\Gamma) \le 2$. We call this the *wild part* of K2.

In part 3, $e(\Gamma) \le \delta(F) \le 4$.

Status: elementary, given Lemma 7.2.3 for the last line.

Lean: this statement is not in Lean.

*Proof.* An ordered group is torsion free (proof of Lemma 13.1.5), and $\Gamma$ has rational rank 3. By Lemma 13.9.1, part 1, $e(\Gamma) \le 3$. By part 2, $\Gamma$ is finitely generated if and only if $\Gamma \cong \mathbb{Z}^3$, and then $e(\Gamma) = 3$ by part 3. If $\Gamma$ is not finitely generated, then $e(\Gamma) = 3$ or $e(\Gamma) \le 2$. The three cases exclude each other. By Lemma 13.9.2, $(F, \nu)$ is in the Setting of Definition 7.1.1 with $m = 3$, and Lemma 7.2.3 gives $e(\Gamma) \le \delta(F) \le m + 1 = 4$. $\square$

So the wild part of the cell lies inside K2, and part 1 of the cell is tame. This is Lemma 6.1.1, part 1, for $m = 3$.

### The finitely generated part

The first part of the cell is the case $n = 4$ of Target T1. We state Theorem 4.1.1 with its exact hypotheses.

**Theorem 13.9.4 (Theorem 4.1.1, Target T1).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $F|k$ be a function field of transcendence degree $n$. Let $\nu$ be a valuation of $F|k$ of rank one, with residue field $k$ and with a value group isomorphic to $\mathbb{Z}^{n-1}$. Then $F$ has the property M (Definition 3.45.3), and $\nu$ has local uniformization on $F$.

Status: a result of this project with cited input, listed in the Status line of Theorem 4.1.1. The proof is in Chapter 4. It is not in a journal, and no outside expert has read it. Until an outside reading, the reader must treat it as a claim with a written proof and not as an accepted theorem (Status line of Theorem 4.1.1). Its parts on local uniformization and on the property M are proved in Lean for each prime $p$ (below).

Lean: the part on local uniformization, for each $n = r + 1$ and each prime $p$, is the statement `Singularity.LocalUniformizationDefectOneFinitelyGenerated p r`. It is proved as `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. The Lean statement asks for a finitely generated group of rational rank $r$ instead of $\mathbb{Z}^{n-1}$. The two forms agree by Lemma 13.9.1, part 2. The property M is not part of this Lean statement. It is the separate statement `Singularity.PropertyMDefectOneFinitelyGenerated p r`, proved for each prime $p$ as `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#712, Theorem 4.8.24).

*Proof.* This is Theorem 4.1.1. Lemma 4.1.4 reduces it to Theorem 4.1.3 with $m = n - 1$, and Chapter 4 proves Theorem 4.1.3. $\square$

**Corollary 13.9.5 (the finitely generated part of the cell $(3, 1)$).** Let $\nu$ be in the cell $(3, 1)$, and assume that $\Gamma$ is finitely generated. Then $\Gamma \cong \mathbb{Z}^3$, $F$ has the property M, and $\nu$ has local uniformization.

Status: a consequence of Theorem 4.1.1, with its status.

Lean: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds`, the case $r = 3$, for local uniformization. It is proved. The property M for $r = 3$ is `Singularity.T1PropertyM.propertyMDefectOneFinitelyGeneratedFour_holds` (tamnd/singularity-lean#712). It is proved. The form for the cell over an algebraically closed field is `Singularity.T6DefectOneCell.hasLocalUniformization_defectOne_of_finite`, proved for each prime $p$ with no hypothesis (box A6, tamnd/singularity-lean#810).

*Proof.* By Lemma 13.9.3, part 1, $\Gamma \cong \mathbb{Z}^3$. By Lemma 13.9.2, $\kappa_\nu = k$, and $\nu$ has rank one. So $\nu$ satisfies the hypotheses of Theorem 13.9.4 with $n = 4$, since $\mathbb{Z}^3 = \mathbb{Z}^{n-1}$. Theorem 13.9.4 gives the property M and local uniformization. $\square$

The corollary covers the whole of part 1 of the cell. Proposition 13.8.3, part 2, splits part 1 into the complete case and the case where some element is at a finite distance from $k(x_1, x_2, x_3)$. In the complete case local uniformization was known before, by [KK09, Theorem 1.5] (Theorem 13.8.5). The case of a finite distance is the kernel K1, Conjecture 2.7.10, and Theorem 4.1.1 is the only source for it. Inside the proof of Theorem 4.1.3, the case of an infinite distance is Proposition 3.55.3 (Remark 4.1.5). Section 2.7 keeps the name Conjecture 2.7.10 until an outside reading.

### The part that is not finitely generated

**Conjecture 13.9.6 (kernel K2, Conjecture 2.7.11).** Let $\nu$ be in the cell $(3, 1)$, and assume that $\Gamma$ is not finitely generated. Then $\nu$ has local uniformization.

Status: open.

Lean: the statement `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`, the field `k2` of `Singularity.T6CellTableFour` (Remark 13.1.8). Both are in the main branch of tamnd/singularity-lean, as definitions of type `Prop` and not as axioms. The theorem `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` proves the statement for each prime $p$ and each $r$ (tamnd/singularity-lean#1094). Its proof applies `Singularity.T6DefectOneCell.localUniformizationDefectOneNotFinitelyGenerated_of_tame_of_wild` to `Singularity.T2Proof.localUniformizationTameCorankOne_holds` and `Singularity.T3Main.localUniformizationWildCorankOne_holds` (tamnd/singularity-lean#1065). This Lean proof does not change the status on paper. The theorem `Singularity.T6DefectOneCell.localUniformizationCellAlgClosed_defectOne_of_notFinitelyGenerated` is proved: for a prime $p$, K2 alone gives the cell $(r, 1)$ over an algebraically closed field, because Target T1 gives the finitely generated part (box B9, tamnd/singularity-lean#810). With the Lean proof of K2, `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_defectOne_holds` and `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_three_one_holds` give the cells $(r, 1)$ and $(3, 1)$ with no hypothesis (tamnd/singularity-lean#1094).

Target T2 is a method for the tame part of K2, and Target T3 for the wild part. Neither of them changes the status of Conjecture 13.9.6. We state what each of them gives.

**Theorem 13.9.7 (the tame part, Theorem 5.1.1 for $m = 3$).** Let $\nu$ be in the cell $(3, 1)$ with $e(\Gamma) = 3$. Then $F$ has the property M, and $\nu$ has local uniformization. In particular this holds for the tame part of K2.

Status: a claim of this project. It is Theorem 5.1.1 with $m = 3$, by Lemma 13.9.2. The written proof is in Chapter 5. It is not in a journal, and no outside expert has read it. So this text does not count the tame part of K2 as proved, and Conjecture 13.9.6 stays open.

Lean: the statement is `Singularity.LocalUniformizationTameCorankOne p 3`. The theorem `Singularity.T2Assembly.localUniformizationTameCorankOne_of_hypotheses` derives it from the structure `T2Assembly.T2Hypotheses p r` and Target T1, and Remark 5.17.9 records a Lean proof of each field of that structure for $p$ prime. The theorem `Singularity.T2Proof.localUniformizationTameCorankOne_holds` (tamnd/singularity-lean#698, Section 5.18) proves it for each prime $p$, as a result of this project. No reader outside the project has checked this Lean proof.

*Proof.* By Lemma 13.9.2, $(F, \nu)$ satisfies the hypotheses of Theorem 5.1.1 with $m = 3$ and $G = \Gamma$, since $\dim_{\mathbb{F}_p} G/pG = e(\Gamma) = 3$. Theorem 5.1.1 gives the claim. $\square$

By Lemma 13.9.1, part 3, a group $\mathbb{Z}^3$ has $e = 3$. So Theorem 13.9.7 covers part 1 of the cell again. In Lean this is `Singularity.localUniformizationDefectOneFinitelyGenerated_of_tameCorankOne`: the statement of Target T2 gives the statement of Target T1.

**Theorem 13.9.8 (the wild part, Theorem 7.1.3 for $m = 3$).** Let $\nu$ be in the cell $(3, 1)$ with $e(\Gamma) \le 2$.

1. If $\delta(F) \le 3$, then $F$ is henselian rational in the sense of HR($F$) of Definition 7.1.1, $F$ has the property M, and $\nu$ has local uniformization.
2. If $\delta(F) = 4$ and the step by a $p$-th root (UP$_3$) of Definition 7.1.2 holds for $k$, then the same conclusions hold.

Status: a claim of this project with a written proof, and not an accepted theorem. Part 1 is Theorem 7.3.12 (HR), with Theorem 7.5.36 (from HR to M and local uniformization). Theorem 7.3.12 had one line by line check inside the project, and its text here had no check by a second person (its Status line). Part 2 is Theorem 7.1.3, parts 2 and 3. Part 2 of Theorem 7.1.3 is Theorem 7.4.27, part 4, a claim with a written proof, which depends on Theorem 7.4.19. The first proof of Theorem 7.4.19 quotes [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4]. Through Corollary 7.4.48, this step rests on Theorem 7.13.36 instead, with no quoted input. Since $\Gamma$ is not finitely generated, the route of Theorem 7.1.3, part 3, through case (a) of Theorem 3.47.2 has no literature support known to the project. So we use Theorem 7.5.36 for this step, which writes each step from HR to M in Section 7.5. No outside expert has read these proofs. Theorem 7.14.1 proves (UP$_3$) and T3($3$), with Corollary 7.4.48 in the place of Theorem 7.4.19, and so solves Problem 6.11.13 for $m = 3$. It is a result of this project, it is not yet in a journal, and no outside expert has read it. So part 2 holds with no condition, with the status of Theorem 7.14.1. Under the policy of Theorem 13.9.7 this does not yet close the row K2. The Lean forms of (UP$_3$) and of T3($3$) are proved in Lean with no named hypothesis (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065).

Lean: the statement of the wild part for local uniformization is `Singularity.LocalUniformizationWildCorankOne p 3`. Lean proves it with no named hypothesis (`Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065). (UP$_m$) is stated as `Singularity.StepByPthRootProblem`, and Lean proves it for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035, Section 7.12). Theorem 13.9.8 itself is not in Lean.

*Proof.* By Lemma 13.9.2, $(F, \nu)$ is in the Setting of Definition 7.1.1 with $m = 3$, and it is wild there, because $e(\Gamma) < 3$. By Lemma 13.9.3, $\delta(F) \le 4 = m + 1$, so the two parts cover each case.

1. By Lemma 13.9.2, $(F, \nu)$ is in the Setting of Definition 7.1.1 with $m = 3$. Theorem 7.1.3, part 1, with $\delta(F) \le m$, gives HR($F$). Theorem 7.5.36, which gives part 3 of Theorem 7.1.3, gives M($F$) and local uniformization.
2. Theorem 7.1.3, part 2, gives HR($F$) from (UP$_3$), and Theorem 7.5.36 gives M($F$) and local uniformization. $\square$

**Proposition 13.9.9 (the split of K2).** Let $k$ be an algebraically closed field of characteristic $p > 0$.

1. Conjecture 13.9.6 for $k$ holds if and only if local uniformization holds for each $\nu$ in its tame part and for each $\nu$ in its wild part.
2. Theorem 13.9.7 and Target T3 for $m = 3$ over $k$ (Definition 7.1.2) together give Conjecture 13.9.6 for $k$.
3. Theorem 13.9.7 and (UP$_3$) for $k$ together give Conjecture 13.9.6 for $k$.

Status: a step of logic, given the cited results with their status. Theorem 7.14.1 proves T3($3$) and (UP$_3$) in this text, as a result of this project with no outside reading, and Theorem 13.9.7 is a claim with no outside reading. So, under the policy of Theorem 13.9.7, part 3 does not yet close Conjecture 13.9.6, and the conjecture stays open.

Lean: `Singularity.localUniformization_of_tame_of_wild` with $r = 3$, which is proved. It says that the statements of Target T2 and Target T3 together give local uniformization for each valuation of rank one with residue field $k$ and rational rank 3, over each algebraically closed field of characteristic $p$, with no condition on the group. For a prime $p$ its hypothesis on Target T2 is proved in Lean (tamnd/singularity-lean#698). Its hypothesis on Target T3 is proved in Lean (tamnd/singularity-lean#1065), and `Singularity.T3Main.localUniformization_rankOne_holds` gives the cell $(r, 1)$ for a prime $p$ with no named hypothesis. The form for K2 is `Singularity.T6DefectOneCell.localUniformizationDefectOneNotFinitelyGenerated_of_tame_of_wild`, proved (box B9, tamnd/singularity-lean#810). Since the Lean form of Target T2 is proved, `Singularity.T6DefectOneCell.localUniformizationDefectOneNotFinitelyGenerated_of_wild` and `Singularity.T6DefectOneCell.localUniformizationCellAlgClosed_defectOne_of_wild` give K2 and the cell $(r, 1)$ from Target T3 alone, for a prime $p$. They are proved, with the hypothesis `Singularity.LocalUniformizationWildCorankOne p r`, which `Singularity.T3Main.localUniformizationWildCorankOne_holds` proves. The theorem `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` states the result: K2 for each prime $p$ and each $r$ (tamnd/singularity-lean#1094).

*Proof.* 1. By Lemma 13.9.3 each $\nu$ of Conjecture 13.9.6 is in the tame part or in the wild part.

2. Let $\nu$ be in the tame part. Theorem 13.9.7 gives local uniformization. Let $\nu$ be in the wild part. By Lemma 13.9.2, $(F, \nu)$ is in the Setting of Definition 7.1.1 with $m = 3$ and $e(\Gamma) < m$. T3($3$) gives local uniformization. Part 1 gives the conjecture.

3. By Theorem 7.1.3, (UP$_3$) gives T3($3$). Then part 2 applies. Theorem 13.9.8 gives the same result field by field. $\square$

By Corollary 7.1.5, T3($3$) holds if and only if (UP$_3$) holds. So, given Theorem 5.1.1, the hard part of K2 is exactly one statement on complete fields: the step by a $p$-th root for $m = 3$. Theorem 7.14.1 proves this statement, as a result of this project with no outside reading, so under the policy of Theorem 13.9.7 the row K2 stays open. Theorem 13.9.8, part 1, shows that the wild fields with $\delta(F) \le 3$ need no open hypothesis. The fields that need (UP$_3$) are the wild fields with $\delta(F) = 4$, the case $d = m + 1$ of Remark 7.1.4, part 4. Section 13.11 states where the known methods stop.

### What is proved and what is open in the cell

The table collects the parts of the cell $(3, 1)$ over an algebraically closed field of characteristic $p > 0$.

| Part of the cell $(3, 1)$ | $e(\Gamma)$ | $\delta(F)$ | Status | Source |
|---|---|---|---|---|
| $\Gamma \cong \mathbb{Z}^3$, complete case | 3 | any | known | [KK09, Theorem 1.5]; also Theorem 4.1.1 |
| $\Gamma \cong \mathbb{Z}^3$, a finite distance | 3 | any | a claim with a written proof over an algebraically closed field, no outside reading; proved in Lean | Theorem 4.1.1 (kernel K1); Lean: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` |
| not finitely generated, tame | 3 | any | a claim with a written proof, no outside reading; proved in Lean (kernel K2) | Theorem 5.1.1 (Target T2); Lean: `Singularity.T2Proof.localUniformizationTameCorankOne_holds` |
| not finitely generated, wild | 0 to 2 | 0 to 3 | open (kernel K2) | claim: Theorem 7.1.3, parts 1 and 3 (Target T3) |
| not finitely generated, wild | 0 to 2 | 4 | open (kernel K2) | (UP$_3$) gives it: Theorem 7.1.3, parts 2 and 3; Theorem 7.14.1 proves (UP$_3$) and T3($3$) (Problem 6.11.13), a result of this project with no outside reading; the Lean forms of (UP$_3$) and T3($3$) are proved (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065), and so is the Lean form of K2, `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` (tamnd/singularity-lean#1094) |

Over a field $k$ that is not algebraically closed, the residue field of a valuation with $d = 0$ can be a proper finite extension of $k$ (Remark 13.1.6), and none of Theorems 4.1.1, 5.1.1 and 7.1.3 applies. The complete case is then covered by [KK09, Theorem 1.5] when the residue field is separable over $k$. The rest of the cell over such a field is open (Remark 13.1.11 and Section 13.11).

### Examples

**Example 13.9.10 (a valuation in the cell $(3, 1)$ with $\Gamma \cong \mathbb{Z}^3$).** Let $L = k((t))$ with the valuation $\operatorname{ord}_t$, and let $s_1, s_2$ be algebraically independent over $L$. Give $L(s_1, s_2)$ the monomial valuation $\nu(\sum_{i, j} a_{ij} s_1^i s_2^j) = \min_{i, j}(\operatorname{ord}_t(a_{ij}) + i\sqrt 2 + j\sqrt 3)$ over $L$ (Volume 3, Lemma 1.6.1). The numbers $1$, $\sqrt 2$, $\sqrt 3$ are linearly independent over $\mathbb{Q}$, so two distinct pairs $(i, j)$ give distinct values for any nonzero coefficients, and the minimum is attained at one term. So $\nu$ is a valuation with values in $\mathbb{Z} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$, and its residue field is $k$, by the argument of Lemma 13.7.2, part 2, over $L$. Choose $\varphi \in tk[[t]]$ with $t$ and $\varphi$ algebraically independent over $k$ (Section 13.8, Exercise 1). Let $F = k(x_1, x_2, x_3, y)$, and map $x_1 \mapsto t$, $x_2 \mapsto s_1$, $x_3 \mapsto s_2$, $y \mapsto \varphi$. The images are algebraically independent over $k$, as in Example 13.8.9, so this is a field embedding of $F$ in $L(s_1, s_2)$. Let $\nu$ also denote the restriction. Then $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$ and $\nu(x_3) = \sqrt 3$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3 \cong \mathbb{Z}^3$. The group lies in $\mathbb{R}$, so $\nu$ has rank one. Its residue field lies between $k$ and the residue field $k$ of $L(s_1, s_2)$, so it is $k$. So $\nu$ is in the cell $(3, 1)$ with $\Gamma \cong \mathbb{Z}^3$, and Corollary 13.9.5 gives local uniformization. Here $y$ is a limit of polynomials in $x_1$, as in Example 13.8.8, so $k(x_1, x_2, x_3)$ is dense in $F$, and the field is in the complete case. So [KK09, Theorem 1.5] also applies.

Status: elementary, given Section 13.8, Exercise 1, for the existence of $\varphi$, and Theorem 4.1.1 or [KK09, Theorem 1.5] for local uniformization.

Lean: this example is not in Lean.

**Example 13.9.11 (a valuation in the tame part of K2).** Let $\ell \ne p$ be a prime. Let $E = k(u, y)$ with $y = \sum_{i \ge 1} u^{1 - \ell^{-i}}$ in the field of Hahn series $k((u^\mathbb{Q}))$, as in Example 3.46.17. That example shows that $y$ is transcendental over $k(u)$ and that the value group of $E$ is $\mathbb{Z}[1/\ell]$. The field of Hahn series has residue field $k$, and $E$ contains $k$, so the residue field of $E$ is $k$. Let $z_1, z_2$ be algebraically independent over $E$, let $F = E(z_1, z_2)$, and give $F$ the monomial valuation $\nu(\sum_{i, j} a_{ij} z_1^i z_2^j) = \min_{i, j}(\nu(a_{ij}) + i\sqrt 2 + j\sqrt 3)$ over $E$. Two distinct pairs $(i, j)$ give values that differ modulo $\mathbb{Q}$, because $1$, $\sqrt 2$, $\sqrt 3$ are linearly independent over $\mathbb{Q}$ and $\nu(E^\times) \subseteq \mathbb{Q}$. So the minimum is attained at one term, $\nu$ is a valuation by Volume 3, Lemma 1.6.1, and
$$\Gamma = \mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3 \subseteq \mathbb{R}.$$
The residue field is the residue field of $E$, which is $k$, by the argument of Lemma 13.7.2, part 2. So $F/k$ has transcendence degree 4, $\nu$ has rank one, $d = 0$ and $r = 3$, and $\nu$ is in the cell $(3, 1)$. The group $\Gamma$ contains $\mathbb{Z}[1/\ell]$, which is not finitely generated, and a subgroup of a finitely generated abelian group is finitely generated. So $\Gamma$ is not finitely generated, and $\nu$ is in K2. Finally $\Gamma \cong \mathbb{Z}[1/\ell] \oplus \mathbb{Z}^2$, and $\mathbb{Z}[1/\ell]/p\mathbb{Z}[1/\ell] \cong \mathbb{F}_p$ because $p$ is not invertible in $\mathbb{Z}[1/\ell]$ and $\ell$ is invertible modulo $p$ (Exercise 1). So $e(\Gamma) = 3$, and $\nu$ is in the tame part. Theorem 13.9.7 claims local uniformization for it. No theorem of the literature that this text knows covers it.

Status: elementary, given Example 3.46.17.

Lean: this example is not in Lean.

**Example 13.9.12 (a field in the wild part with $\delta(F) = 4$).** Let $m = 3$ in Corollary 6.10.17. Take $\gamma_2 = \sqrt 2$ and $\gamma_3 = \sqrt 3$. The corollary gives a field $F = k(x_1, x_2, x_3, t)$ in the Setting of Definition 7.1.1, with
$$\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt 2 \oplus \mathbb{Z}\sqrt 3, \qquad e(\Gamma) = 2, \qquad \delta(F) = 4.$$
By Lemma 13.9.2, $\nu$ is in the cell $(3, 1)$. The group is not finitely generated, so $\nu$ is in the wild part of K2, and Theorem 13.9.8, part 1, does not apply to it. Still, $F$ is the rational function field $k(x_1, x_2, x_3, t)$, and the values of $x_1, x_2, x_3$ are linearly independent over $\mathbb{Q}$. So HR($F$) holds with $k(x, t) = F$ (Remark 7.1.4, part 4), and Theorem 7.1.3, part 3, gives M($F$) and local uniformization. So this field is not a counterexample to anything. It shows that the class of the wild fields with $\delta(F) = 4$ is not empty. Chapter 6 gives no field of this class for which HR fails (Remark 7.1.4, part 4).

Status: a claim with a written proof, given Corollary 6.10.17 and Theorem 7.1.3, part 3, with their status.

Lean: this example is not in Lean.

### Exercises

1. Let $\ell \ne p$ be primes. Show that $\mathbb{Z}[1/\ell]/p\mathbb{Z}[1/\ell] \cong \mathbb{F}_p$ and that $\mathbb{Z}[1/p] = p\mathbb{Z}[1/p]$. Deduce the values $e = 3, 2, 1, 0$ for the four groups after Lemma 13.9.1. Hint: map $a/\ell^j$ to $a\ell^{-j}$ in $\mathbb{F}_p$, and use $G/pG \cong \bigoplus_i G_i/pG_i$ for a direct sum.
2. Let $G = \mathbb{Z}/p\mathbb{Z}$. Show that $G$ has rational rank 0 and $e(G) = 1$. So Lemma 13.9.1, part 1, needs the hypothesis that $G$ is torsion free. Hint: $G \otimes_\mathbb{Z} \mathbb{Q} = 0$, because $1 \otimes q = p \otimes (q/p) = 0$, and $pG = 0$, so $G/pG = \mathbb{F}_p$.
3. Let $\nu$ be in the cell $(3, 1)$. Show that $\Gamma$ is countable, and that $\Gamma$ is the union of an increasing sequence of subgroups $G_1 \subseteq G_2 \subseteq \dots$ with $G_j \cong \mathbb{Z}^3$. Hint: $\Gamma$ embeds in $\Gamma \otimes_\mathbb{Z} \mathbb{Q} \cong \mathbb{Q}^3$. Start with three elements of $\Gamma$ that are linearly independent over $\mathbb{Q}$, add the elements of $\Gamma$ one at a time, and use Lemma 13.9.1, part 2.
4. Show that a valued field in the wild part of the cell $(3, 1)$ has a value group that is not finitely generated, so that the wild part of the cell lies in K2. Hint: Lemma 13.9.1, part 3.
5. In Example 13.9.10, find a polynomial $P_N \in k[x_1]$ with $\nu(y - P_N) \ge N$ for each $N$, and deduce that $k(x_1, x_2, x_3)$ is dense in $F$. Hint: let $P_N$ be the truncation of the series $\varphi$ below degree $N$, with $t$ replaced by $x_1$. Then $y - P_N$ maps to a series in $t^N k[[t]]$, and $\nu = \operatorname{ord}_t$ on $L$.
6. State the analogue of Lemma 13.9.3 for the cell $(2, 1)$ of a function field of transcendence degree 3, and explain why each of its parts has local uniformization. Hint: Lemma 3.43.3 ([CP19, Theorem 1.1]); for the property M, Remark 7.1.4, part 1.
7. Let $\Gamma = \mathbb{Q} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$. Compute $e(\Gamma)$. Is a valuation in the cell $(3, 1)$ with this group in the tame part or in the wild part? Hint: $\mathbb{Q} = p\mathbb{Q}$, so $\Gamma/p\Gamma \cong \mathbb{F}_p^2$ and $e(\Gamma) = 2$.

### What this section does not prove

- It does not prove Conjecture 13.9.6, the kernel K2. The tame part is a claim of Chapter 5, and the wild part with $\delta(F) = 4$ needs the statement (UP$_3$). Theorem 7.14.1 proves (UP$_3$) and T3($3$) in this text, as a result of this project that no outside expert has read. So, under the policy of Theorem 13.9.7, they do not yet close the row K2. The Lean forms of (UP$_3$) and T3($3$) are proved in Lean (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065), and so is the Lean form of K2 (tamnd/singularity-lean#1094).
- It does not prove Theorem 4.1.1, Theorem 5.1.1 or Theorem 7.1.3. It cites them with their status.
- It does not treat the cell $(3, 1)$ over a field that is not algebraically closed.
- It does not prove local uniformization in transcendence degree 4, and it does not prove resolution of singularities in characteristic $p$ in dimension 4 or more.

### Status

- Lemmas 13.9.1, 13.9.2 and 13.9.3 are elementary and proved here.
- Theorem 13.9.4 is Theorem 4.1.1, a result of this project with cited input and no outside reading. Until an outside reading it is a claim with a written proof. Its part on local uniformization and its part on the property M are proved in Lean for each prime $p$ (tamnd/singularity-lean#667 and #712).
- Corollary 13.9.5 follows from Theorem 4.1.1. Its Lean form is proved, and so is its form for the cell over an algebraically closed field (tamnd/singularity-lean#810).
- Conjecture 13.9.6 (kernel K2) is open.
- Theorems 13.9.7 and 13.9.8 are claims of this project with written proofs and no outside reading. Part 2 of Theorem 13.9.8 assumes the statement (UP$_3$), which Theorem 7.14.1 proves in this text as a result of this project with no outside reading, and whose Lean form is proved in Lean (tamnd/singularity-lean#1035), and it rests on [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4] through the first proof of Theorem 7.4.19, or, through Corollary 7.4.48, on Theorem 7.13.36, with no quoted input.
- Conjecture 13.9.6 is in Lean as a definition, and `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` proves it on `main` (tamnd/singularity-lean#1094). In Lean it gives the cell $(3, 1)$, and Target T3 gives it (tamnd/singularity-lean#810). Lean proves Target T3 (tamnd/singularity-lean#1065), so the Lean form of K2 follows from proved theorems. On paper Theorem 7.14.1 proves Target T3, as a result of this project with no outside reading. So, under the policy of Theorem 13.9.7, K2 stays open.
- Proposition 13.9.9 is a step of logic. Its Lean form `Singularity.localUniformization_of_tame_of_wild` is proved, with open hypotheses.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, for the complete case of the part $\Gamma \cong \mathbb{Z}^3$.
- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Used: local uniformization in characteristic 0, so that the section can assume $p > 0$.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Theorem 1.1, through Lemma 3.43.3, in Exercise 6.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Theorem 3.4, through the first proof of Theorem 7.4.19, in the Status line of Theorem 13.9.8. Corollary 7.4.48 does not use it.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119. Used: Theorem 3.2.6, through the first proof of Theorem 7.4.19, in the Status line of Theorem 13.9.8. Corollary 7.4.48 does not use it.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra, Volume II, Van Nostrand 1960. Used: Chapter VI, the theorem of Hölder, for the embedding of $\Gamma$ in $\mathbb{R}$.
- Chapters 4, 5 and 7 contain the proofs of Theorems 4.1.1, 5.1.1 and 7.1.3. Chapter 6 states (UP$_m$) and Problem 6.11.13.
