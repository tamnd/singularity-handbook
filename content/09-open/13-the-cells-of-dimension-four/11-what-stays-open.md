---
title: "What stays open"
nodes: [SG0000001J]
sources: [KK09, KK05, Cut20, Tem13, Cut09, Pil, Zar44, CP19, Lip78, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What stays open

Theorem 13.1.7 has two open hypotheses, and it speaks only of algebraically closed ground fields and of local uniformization. So four statements stand between this chapter and resolution of singularities in dimension 4 and characteristic $p > 0$: the kernel K2, the kernel K3, the step from algebraically closed ground fields to all ground fields, and the patching of Layer II. This section states each of them precisely. For each one it lists the methods that the handbook knows, and it says at which point each method stops. The section proves no open statement. Its proved statements are reductions and splittings, and they do not make an open problem smaller unless the text says so.

### Setting

In this section $p$ is a prime and $k$ is a field of characteristic $p$. Until the part on the ground field, $k$ is algebraically closed. $F/k$ is a function field of transcendence degree 4, and $\nu$ is a valuation of $F/k$ with value group $\Gamma$, residue field $\kappa_\nu$ and rank $\rho$. As in Definition 13.1.2, $r$ is the rational rank of $\Gamma$, $d = \operatorname{trdeg}_k \kappa_\nu$ and $s = 4 - r - d$. If $\nu$ has rank one, we fix an embedding of $\Gamma$ in $\mathbb{R}$ as in Section 13.9. For a subfield $K_0 \subseteq F$ and $y \in F$, $\Lambda(y) = \sup\{\nu(y - a) : a \in K_0\}$ is the distance of Section 13.8. The complete case is Definition 13.8.1. As in Section 13.9, $e(\Gamma) = \dim_{\mathbb{F}_p} \Gamma/p\Gamma$, and $\delta(F)$ is the integer with $[\hat F : \hat F^p] = p^{\delta(F)}$. The kernels K2 and K3 in this section are the cells of Layer I (Conjectures 2.7.11 and 2.7.12). Chapter 12 uses the names K1, K2 and K4 for other statements, of Layer II (Remark 12.1.14). When we refer to those, we always add the words "of Chapter 12".

### The open part of Layer I

The first statement says that the open part of Layer I in transcendence degree 4 is exactly the three statements K2, K3 and $\mathrm{G}(p)$, given the inputs of Theorem 13.10.2. One direction needs these inputs, and the other direction needs nothing. The statement keeps the two directions apart.

**Proposition 13.11.1 (the open part of Layer I).** Let $p$ be a prime, and consider the following three statements.

1. Conjecture 2.7.11 (kernel K2) holds for each algebraically closed field of characteristic $p$.
2. Conjecture 2.7.12 (kernel K3) holds for each algebraically closed field of characteristic $p$.
3. $\mathrm{G}(p)$ of Definition 13.10.5 holds.

Then:

- (a) If $\mathrm{LU}(p, 4)$ holds, then 1, 2 and 3 hold.
- (b) Assume the inputs of Theorem 13.10.2 in items 1 to 5 of Remark 13.10.4. If 1, 2 and 3 hold, then $\mathrm{LU}(p, 4)$ holds.

So, given these inputs, $\mathrm{LU}(p, 4)$ holds if and only if 1, 2 and 3 hold.

Status: a step of logic. Part (a) is elementary, and it uses no input. Part (b) is Corollary 13.10.6, and it has the status of Theorem 13.10.2: it rests on cited theorems ([CP19, Theorem 1.1], [Lip78], [KK05, Theorem 1.1], [KK09, Theorem 1.5]) and on results of this project with no outside reading (Proposition 13.5.5, Lemma 3.43.4, Theorem 4.1.1). Theorem 4.1.1 is a claim with a written proof and not an accepted theorem (its Status line). This is why the equivalence is stated under these inputs. Statements 1, 2 and 3 are open, so the proposition does not prove $\mathrm{LU}(p, 4)$.

Lean: the proposition is not in Lean as one theorem. Part (b), with arrow (a) and Target T1 as extra hypotheses and for all primes together, is `Singularity.localUniformizationFour_of_cellTable_of_arrows`, which is proved. Part (b) with only the table and statement 3 as hypotheses, for all primes together, is `Singularity.T6Proof.localUniformizationFour_of_cellTable`, which is proved (tamnd/singularity-lean#808). Lean proves statement 1, K2, so part (b) with the cited fields `two`, `three` and `complete`, statement 2 and statement 3 as hypotheses is `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree`, which is proved (tamnd/singularity-lean#1094). For part (a), `Singularity.LocalUniformizationAlgClosedInDim.of_localUniformizationInDim`, `Singularity.localUniformizationCellAlgClosed_of_algClosedInDim`, `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated.of_cellAlgClosed` and `Singularity.LocalUniformizationNotCompleteCell.of_cellAlgClosed` are proved, and together they give statements 1 and 2 from $\mathrm{LU}(p, 4)$.

*Proof.* (b) Assume 1, 2 and 3, and the inputs. Corollary 13.10.6 gives $\mathrm{LU}(p, 4)$.

(a) Assume $\mathrm{LU}(p, 4)$. Then each valuation of each function field of transcendence degree 4 over each field of characteristic $p$ has local uniformization. An algebraically closed field of characteristic $p$ is such a field. The hypotheses of Conjectures 2.7.11 and 2.7.12 describe valuations of function fields of transcendence degree 4 over such a field, so the conclusions of the conjectures hold over it, and 1 and 2 hold. The statement $\mathrm{G}(p)$ is an implication whose conclusion is $\mathrm{LU}(p, 4)$. Its conclusion is true, so the implication is true, and 3 holds. $\square$

The proof of the second direction is empty in content. It shows only that none of the three statements is stronger than $\mathrm{LU}(p, 4)$. So a proof of $\mathrm{LU}(p, 4)$ through Theorem 13.10.2 must prove K2, K3 and $\mathrm{G}(p)$, or replace one of them by a stronger input.

### Kernel K2

**Conjecture 13.11.2 (kernel K2; Conjecture 2.7.11, Conjecture 13.9.6).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $F/k$ be a function field of transcendence degree 4. Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r = 3$, such that $\Gamma$ is not finitely generated. Then $\nu$ has local uniformization.

Status: open for each prime $p$.

Lean: `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`, the field `k2` of `Singularity.T6CellTableFour`. Both are in the main branch of tamnd/singularity-lean, as definitions of type `Prop` and not as axioms. The theorem `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` proves the statement for each prime $p$ and each $r$ (tamnd/singularity-lean#1094), from Target T2 and Target T3 (`Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065). This Lean proof does not change the status on paper.

By Lemma 13.9.3, Conjecture 13.11.2 has two parts. The tame part has $e(\Gamma) = 3$. The wild part has $e(\Gamma) \le 2$, and then $e(\Gamma) \le \delta(F) \le 4$. Proposition 13.9.9 says that the two parts together are the conjecture.

**Remark 13.11.3 (where the methods for K2 stop).** The handbook knows three methods for the cell $(3, 1)$. Each of them stops at a definite point.

1. Target T1 (Theorem 4.1.1). The proof starts from elements $x_1, x_2, x_3 \in F$ whose values are a basis of $\Gamma$, so that $k(x)$ has the full value group and $F/k(x)$ is immediate. This needs $\Gamma \cong \mathbb{Z}^3$. If $\Gamma$ is not finitely generated and $x_1, x_2, x_3 \in F$ have values that are linearly independent over $\mathbb{Q}$, then $\nu(k(x)^\times) = \bigoplus_i \mathbb{Z}\nu(x_i)$ by Lemma 9.1.2, part 1. This group is finitely generated, so it is not $\Gamma$, and $F/k(x)$ is not immediate (Exercise 2). So the method does not reach K2.
2. Target T2 (Theorem 5.1.1). It replaces the field $k(x)$ by a union base (Section 5.2), and it needs $e(\Gamma) = 3$. It covers the tame part (Theorem 13.9.7). It is a claim of this project with a written proof and no outside reading. Its Lean statement is proved in Lean for each prime $p$, as a result of this project (tamnd/singularity-lean#698, Section 5.18). No reader outside the project has checked the proof. So the text does not count the tame part as proved.
3. Target T3 (Theorem 7.1.3 with $m = 3$). It treats the wild part through the statement HR($F$) of Definition 7.1.1. Part 1 gives HR($F$) when $\delta(F) \le 3$, as a claim with a written proof. When $\delta(F) = 4$ it needs the step by a $p$-th root (UP$_3$) of Definition 7.1.2 (Problem 6.11.13). Theorem 7.14.1 proves (UP$_3$) and T3($3$) in this text, as a result of this project that no outside expert has read. So, under the policy of Theorem 13.9.7, they do not yet close the row K2. The Lean forms of (UP$_3$) and of T3($3$) are proved in Lean (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065). Theorem 7.1.3, part 4, shows that this is not a defect of the proof: if HR holds for each field of the Setting with $m = 3$, then (UP$_3$) holds. So each proof of the wild part that goes through HR for all fields of the Setting proves (UP$_3$). By Remark 7.1.4, part 4, HR is open only for the fields with $e(\Gamma) < 3$ and $\delta(F) = 4$. Chapter 6 gives no field of this kind for which HR fails.
4. The lower dimensions. For $m = 1$ and $m = 2$, (UP$_m$) holds (Remark 7.1.4, part 1). The proof goes through M for each field of the Setting in transcendence degree at most 3 (Theorem 3.48.7), and that rests on [CP19, Theorem 1.1], which is a theorem on threefolds. For $m = 1$ Section 6.13 has a second proof by a derivation and the normal form of Giraud. Sections 6.11 to 6.32 prove (UP$_m$) for many special elements $c$, and they give equivalent forms of it. They do not prove it in general (Remark 7.1.4, part 3).

In Lean the wild part is the statement `Singularity.LocalUniformizationWildCorankOne p 3`, proved with no named hypothesis (`Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065), and (UP$_m$) is `Singularity.StepByPthRootProblem`, proved with no named hypothesis (tamnd/singularity-lean#1035, Section 7.12).

Status: a summary of the cited results with their status. It adds no claim.

Lean: this statement is not in Lean.

### Kernel K3

**Conjecture 13.11.4 (kernel K3; Conjecture 2.7.12).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $F/k$ be a function field of transcendence degree 4. Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r \le 2$, such that $(F, \nu)$ is not in the complete case. Then $\nu$ has local uniformization.

Status: open for each prime $p$.

Lean: `Singularity.LocalUniformizationNotCompleteCell p r s` for $r + s = 4$ and $r \le 2$, the field `k3` of `Singularity.T6CellTableFour`, with the complete case `Singularity.IsCompleteCase`. All three are in the main branch of tamnd/singularity-lean, as definitions and not as axioms. The statement has no proof.

The hypothesis "not in the complete case" is a negative condition, and it is hard to test on a given valuation. The next proposition replaces it by conditions on the value group and on distances, as far as this is possible.

**Proposition 13.11.5 (the three parts of K3).** Let $k$ be algebraically closed of characteristic $p > 0$, and let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r \le 2$. If $(F, \nu)$ is not in the complete case, then exactly one of the following holds.

1. $r = 1$, and $\Gamma$ is not finitely generated.
2. $r = 2$, and $\Gamma$ is not finitely generated.
3. $r = 2$, $\Gamma \cong \mathbb{Z}^2$, and for each $x_1, x_2 \in F$ whose values are a basis of $\Gamma$ there is $y \in F$ with a finite distance $\Lambda(y)$ to $k(x_1, x_2)$.

Conversely, if 1 or 2 holds, then $(F, \nu)$ is not in the complete case.

Status: a result of this project. It is elementary given Proposition 13.8.3 and Lemma 13.9.1. We do not claim that it is new.

Lean: this statement is not in Lean.

*Proof.* Since $\nu$ has rank one, $\Gamma \ne 0$, so $r \ge 1$. So $r \in \{1, 2\}$. The group $\Gamma$ is torsion free of rational rank $r$, so by Lemma 13.9.1, part 2, it is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$.

The three conditions exclude each other: conditions 1 and 2 differ in $r$, and in condition 3 the group is finitely generated. Assume that $(F, \nu)$ is not in the complete case. If $\Gamma$ is not finitely generated, then condition 1 or 2 holds, according to $r$. Let $\Gamma$ be finitely generated, so $\Gamma \cong \mathbb{Z}^r$. If $r = 1$, then $\Gamma \cong \mathbb{Z}$, and Proposition 13.8.3, part 3, puts $(F, \nu)$ in the complete case. This is not so. So $r = 2$ and $\Gamma \cong \mathbb{Z}^2$. Let $x_1, x_2 \in F$ have values that are a basis of $\Gamma$. Proposition 13.8.3, part 2, applies with $K_0 = k(x_1, x_2)$, since $\kappa_\nu = k$. Its last sentence gives $y \in F$ with $\Lambda(y) < \infty$. So condition 3 holds.

For the converse, if $(F, \nu)$ is in the complete case, then $\Gamma \cong \mathbb{Z}^r$ by Proposition 13.8.3, part 1, so $\Gamma$ is finitely generated. Under condition 1 or 2 it is not. $\square$

We call the three classes parts 1, 2 and 3 of K3. The converse has no analogue for part 3. A field with $\Gamma \cong \mathbb{Z}^2$ and an element at a finite distance from $k(x_1, x_2)$ may still be in the complete case with another subfield, and we know no test that decides this (Remark 8.1.6). So parts 1 and 2 of K3 are described by the value group alone, and Example 13.10.9 gives a valuation in part 1. We cannot recognize the valuations of part 3.

**Remark 13.11.6 (where the methods for K3 stop).** Five methods touch the cells $(2, 2)$ and $(1, 3)$.

1. The complete case [KK09, Theorem 1.5] (Theorem 13.8.5). It needs a dense subfunction field on which $\nu$ is an Abhyankar valuation. By Proposition 13.8.3, part 1, this forces $\Gamma \cong \mathbb{Z}^r$. So it never reaches parts 1 and 2. The fields of part 3 are outside the complete case by the definition of K3, so the method does not apply to them either.
2. Towers with the ball property (Section 3.23). Theorem 3.23.15 gives local uniformization and local monomialization for $\Gamma \cong \mathbb{Z}^2$ on a rational function field $K = k(x_1, x_2, x_3, x_4)$, with $x_1, x_2$ adapted, when $x_3$ has the ball property over $K_2 = k(x_1, x_2)$ and $x_4$ has the ball property over $K_3 = k(x_1, x_2, x_3)$. Corollary 3.23.16 passes to fields $F \subseteq K^h$. The method stops when no projection has the ball property at both steps. Then a cofinal pseudo Cauchy sequence of $x_4$ in $K_3$ can be of algebraic type, and by [Kap42, Theorem 3] the field $K_3^h$ has a proper immediate algebraic extension, with a defect (end of Section 3.23). Conjecture 3.23.17, that a good projection always exists, is open.
3. Target T4 (Theorem 8.1.2). It treats fields in the completion of $E_1 = k(x, t_1)$. For $m = s = 2$ such a field lies in the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$. If $\lambda = \infty$ it is in the complete case. If $\lambda < \infty$, we do not know whether it lies outside the complete case (Remark 8.1.6). So Target T4 gives no case of K3 that we can name.
4. Target T5 (Chapter 9). Its data with $m = 2$ are fields $F = k(x_1, x_2, t_1, t_2)$ in the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$ (Remark 9.1.6, part 2). T5-R is proved in cells 1, 2 and 3 of Chapter 9, and it is open in cell 4: Setting S of Definition 3.59.1 with no good pair of generators inside $F$. The step of algebraic type is the obstacle. Section 3.59 reduces it to M on a finite extension $F'$ inside the henselization, and the descent from M($F'$) to M($F$) is Question 3.59.15. Question 3.59.23 is a case with $p = 2$. T5-HR is open. As in Remark 8.1.6, Proposition 13.8.3 does not show that a field of these data lies outside the complete case.
5. The step of transcendental type (Theorem 10.1.1). It lifts M along a step $E \subseteq E(t)$ when $t$ is a limit of a pseudo Cauchy sequence of transcendental type, with no hypothesis on the value group. It is the only one of the five methods that does not assume $\Gamma \cong \mathbb{Z}^r$. Its Lean form `Singularity.PropertyMPseudoLimitStep` is proved, as `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (tamnd/singularity-lean#717). The form for a pseudo Cauchy sequence indexed by any totally ordered set with no largest element is proved as `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds` (tamnd/singularity-lean#770). The analogous step of algebraic type is open.

Methods 2 to 4 start from elements whose values are a basis of $\Gamma$. So they assume that $\Gamma$ is finitely generated, and parts 1 and 2 of K3 are outside their reach for the reason of Remark 13.11.3, item 1. In all methods the obstacle is the same: an immediate step of algebraic type, which carries a defect.

Status: a summary of the cited results with their status. It adds no claim.

Lean: this statement is not in Lean.

### The ground field

Theorem 13.1.7 and its table speak of an algebraically closed field $k$. The statement $\mathrm{LU}(p, 4)$ asks for each field of characteristic $p$.

**Conjecture 13.11.7 (the step from algebraically closed fields; $\mathrm{G}(p)$ of Definition 13.10.5).** Let $p$ be a prime. If each valuation of each function field of transcendence degree 4 over each algebraically closed field of characteristic $p$ has local uniformization, then $\mathrm{LU}(p, 4)$ holds.

Status: open for each prime $p$ (Remark 13.1.11, part 2, and Remark 3.43.13). It is true if $\mathrm{LU}(p, 4)$ is true (Proposition 13.11.1).

Lean: `Singularity.LocalUniformizationOfAlgClosedFour`, for all primes together. It is in the main branch of tamnd/singularity-lean, as a definition of type `Prop` and not as an axiom. It has no proof.

Over a field that is not algebraically closed, a large part of the table holds all the same. The next statement collects it. It shows that the step $\mathrm{G}(p)$ is needed only for the valuations of rank one with an algebraic residue field.

**Proposition 13.11.8 (what holds over each field).** Let $k$ be a field of characteristic $p > 0$, let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$. Then $\nu$ has local uniformization in each of these cases.

1. $\rho \ge 2$, or $d \ge 1$, or $\nu$ is trivial.
2. $\nu$ is in the cell $(4, 0)$.
3. $(F, \nu)$ is in the complete case, and $\kappa_\nu/k$ is separable.

So, over $k$, local uniformization can fail only for valuations of rank one with $d = 0$ and $r \le 3$, outside the complete case with a separable residue field.

Status: a consequence of cited theorems and of results of this project, with their status. Part 1 is Corollary 13.5.7, part 2 is Theorem 13.7.8 ([KK05, Theorem 1.1] and [Cut20, Theorem 1.1]), and part 3 is [KK09, Theorem 1.5].

Lean: this statement is not in Lean as one theorem. Part 2 is `Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable`, with the cited theorem of Cutkosky `Singularity.LocalUniformizationAbhyankarInseparable` as its hypothesis. It is proved.

*Proof.* 1. A trivial valuation has the generic point as its center on each model, and its local ring is the field $F$, which is regular. If $\rho \ge 2$ or $d \ge 1$, Corollary 13.5.7 gives local uniformization over each field of characteristic $p > 0$.

2. This is Theorem 13.7.8, part 2.

3. Let $F_0$ be a subfunction field of $F/k$ as in Definition 13.8.1: $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$, and $F_0$ is dense in $F$. Density gives that $F/F_0$ is immediate (Lemma 3.45.5, part 2), so $F_0$ has the residue field $\kappa_\nu$, which is separable over $k$. The value group $\nu(F_0^\times)$ of the Abhyankar valuation $\nu|_{F_0}$ is finitely generated (Volume 3, Corollary 2.2.4), and it is torsion free, so it is free. Since $\nu(k^\times) = 0$, the group $\nu(F_0^\times)/\nu(k^\times)$ is torsion free. The valuation is trivial on $k$, so its place is the identity on $k$. So the hypotheses of [KK09, Theorem 1.5] hold with $K = k$, as in the proof of Theorem 13.8.5, where perfectness of $k$ is used only to make $\kappa_\nu/k$ separable. The theorem gives local uniformization.

For the last sentence: by Lemma 13.10.1, a valuation that is not covered by 1 has rank one and $d = 0$, so $1 \le r \le 4$. If $r = 4$, it is in the cell $(4, 0)$ and 2 applies. $\square$

The natural route to $\mathrm{G}(p)$ is a descent. Let $\bar k$ be an algebraic closure of $k$. A regular center for an extension of $\nu$ to a function field over $\bar k$ is defined over a finite extension $k'$ of $k$, and so it lives on a model of a finite extension $F'$ of $F$. One then needs to move local uniformization from $F'$ down to $F$. The next proposition shows that a descent along finite extensions in general is as hard as local uniformization itself.

**Proposition 13.11.9 (a general descent is as hard as local uniformization).** Let $n \ge 1$. Consider the statement $\mathrm{D}_n$: for each field $k$, each function field $F/k$ of transcendence degree $n$, each finite purely inseparable extension $F'$ of $F$, each valuation $\nu$ of $F/k$ with its extension $\nu'$ to $F'$, and each finite set $S \subseteq \mathcal{O}_\nu$, if $\nu'$ has a regular center on an affine model of $F'/k$ that contains $S$, then $\nu$ has a regular center on an affine model of $F/k$ that contains $S$. Then $\mathrm{D}_n$ implies local uniformization in transcendence degree $n$ over each field.

Status: a step of logic, given the theorem of Temkin [Tem13, Theorem 1.3.2] (Theorem 2.7.15). It gives no new case of local uniformization. Since $\mathrm{D}_n$ implies local uniformization in transcendence degree $n$, it is open for $n \ge 4$ in positive characteristic.

Lean: this statement is not in Lean.

*Proof.* Assume $\mathrm{D}_n$. Let $k$ be a field, let $F/k$ be a function field of transcendence degree $n$, let $\nu$ be a valuation of $F/k$, and let $S \subseteq \mathcal{O}_\nu$ be finite. By Theorem 2.7.15 there is a finite purely inseparable extension $F'$ of $F$ such that the extension $\nu'$ of $\nu$ to $F'$ has a regular center on an affine model of $F'/k$ that contains $S$.

We check that $F'$, $\nu'$ and $S$ are data of $\mathrm{D}_n$. The extension $\nu'$ is unique. Indeed, let $z \in F'^\times$. Since $F'/F$ is finite and purely inseparable, some power $z^{p^e}$ lies in $F$, and each extension $\mu$ of $\nu$ to $F'$ satisfies $p^e \mu(z) = \nu(z^{p^e})$, so $\mu(z) = p^{-e}\nu(z^{p^e})$ in the divisible hull of $\Gamma$. The field $F'$ is finite over $F$, so it is finitely generated over $k$, and it is algebraic over $F$, so $\operatorname{trdeg}_k F' = n$. The valuation $\nu'$ is trivial on $k$, because $\nu$ is. So $F'/k$ is a function field of transcendence degree $n$, and $\nu'$ is a valuation of $F'/k$. Finally $S \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu'}$.

Now $\mathrm{D}_n$, applied to $k$, $F \subseteq F'$, $\nu$, $\nu'$ and $S$, gives a regular center of $\nu$ on an affine model of $F/k$ that contains $S$. Since $S$ is arbitrary, $\nu$ has local uniformization. Since $k$, $F$ and $\nu$ are arbitrary, local uniformization holds in transcendence degree $n$ over each field. $\square$

The proof shows the shape of the obstacle. Over a perfect field $k$ the extension $\bar k/k$ is separable, so a descent from $\bar k$ to $k$ only needs to cross separable extensions of $F$. Over an imperfect field, $\bar k/k$ also has a purely inseparable part, and by Proposition 13.11.9 a descent along all purely inseparable extensions of $F$ would prove local uniformization in every dimension. So a proof of $\mathrm{G}(p)$ has to use that $F'$ comes from an extension of the constants, or it has to avoid descent.

**Remark 13.11.10 (where the methods for the ground field stop).**

1. [KK09] proves that each place has local uniformization after a finite extension of the function field, and [Tem13, Theorem 1.3.2] gives local uniformization after a finite purely inseparable extension (Theorem 2.7.15). Neither result descends to $F$. Remark 3.43.13 records that no known argument moves local uniformization down along a finite extension of $F$.
2. Theorem 2.7.16 reduces local uniformization in transcendence degree $n$ to one purely inseparable step $z^p = a$ (Volume 5, Theorem 4.3.2). The step implies $\mathrm{LU}_n$, so it is open for $n \ge 4$ (Section 2.7). Over a valuation of rank one with a perfect residue field the immediate case of the step is the purely inseparable defect step, the same obstruction as in the kernels.
3. The main branch of tamnd/singularity-lean has the statement `Singularity.LocalUniformizationOfPerfectFour` (Definition 3.71.1): if local uniformization in transcendence degree 4 holds over each perfect field of characteristic $p$, then it holds over each field of characteristic $p$. It is a hypothesis there, with no proof. The Lean proof over a perfect field uses perfectness only in the Frobenius descent (Section 3.71). So the ground field question has two layers: from algebraically closed to perfect fields, and from perfect to all fields. Both are open in transcendence degree 4.
4. The question goes upward only. Downward, arrow (b) needs local uniformization in transcendence degree at most 3 over fields that are not perfect, and [CP19, Theorem 1.1] gives it (Remark 13.1.11, part 1, and Theorem 13.6.6).

Status: a summary of the cited results with their status. It adds no claim.

Lean: this statement is not in Lean.

### Layer II: patching

Local uniformization is a statement about one valuation at a time. Resolution asks for one model on which all valuations have regular centers. The passage is Layer II.

**Conjecture 13.11.11 (patching in dimension 4; Conjecture 2.7.13).** Let $p$ be a prime. If local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$, then each variety of dimension at most 4 over each field of characteristic $p$ has a resolution in the sense of Section 2.3.

Node: SG0000001J

Status: open for each prime $p$. Chapter 12 states the form for one variety as Target T8 (Conjecture 12.1.1).

Lean: `Singularity.resolution_of_localUniformization_four` (the statement only). Proposition 12.1.8 splits it into $\mathrm{Patch}_4^{\rm ac}$ (`Singularity.PatchingAlgClosedFour`) and K4 of Chapter 12 (`Singularity.ResolutionBaseChangeFour`), and the split is proved in Lean as `Singularity.resolution_of_localUniformization_four_iff`.

**Remark 13.11.12 (where the methods for patching stop).**

1. Zariski proved the patching in dimension at most 3 in characteristic 0 [Zar44].
2. Cutkosky proves a patching theorem for threefolds over an algebraically closed field of each characteristic [Cut09, Theorem 9.1]. His proof of resolution of threefolds uses embedded resolution of surfaces in a nonsingular threefold and principalization of ideals on a nonsingular threefold. He writes that "The major obstacle to extending the proof of Theorem 1.1 to higher dimensions is the extension of Theorems 1.2 and 1.3", and that "The patching argument of Step 4 and the argument of step 5 also do not extend to higher dimensions" [Cut09].
3. Piltant gives an axiomatic form of the patching theorem of Zariski for threefolds [Pil]. It is also a statement in dimension 3.
4. Temkin writes that "it is unknown if one can reduce global desingularization to local uniformization in higher dimensions" [Tem13, Section 1.2].
5. The route of Chapter 12. Over an algebraically closed field, $\mathrm{Fund}_4$ (Conjecture 3.24.3) gives Target T8 (Proposition 12.1.7), and the kernels K1 and K2 of Chapter 12 give $\mathrm{Fund}_4$ (Proposition 12.1.12). Kernel K1 of Chapter 12 is weak principalization in dimension 4 (Conjecture 12.1.9). Theorem 3.29.11 reduces it to embedded resolution of threefolds with a boundary, $\mathrm{Emb}_3^{\rm bd,iso}$, which is open in characteristic $p$. Kernel K2 of Chapter 12 is the condition (A$^{\rm w}$) (Conjecture 12.1.10). Its stronger form follows from a factorization statement, and the factorization statement $\mathrm{Fac}_3$ is false over each field (Corollary 3.24.18). The condition (A$^{\rm w}$) fails for a toric pair with one choice of the ideal in Step 2 (Theorem 3.24.20, part 2), and it is open for the other choices.
6. Fields that are not algebraically closed. Kernel K4 of Chapter 12 (Conjecture 12.1.11) asks for the whole conclusion over such fields, and no known argument uses its premise of resolution over algebraically closed fields (Remark 12.1.15). So for these fields Chapter 12 gives no reduction.

So $\mathrm{Patch}_n$ for $n \ge 4$ has no known proof by patching in any characteristic (Section 2.7). In characteristic 0 the conclusion is true by the theorem of Hironaka, which does not use patching.

Status: a summary of the cited results with their status. It adds no claim.

Lean: this statement is not in Lean.

### Examples

**Example 13.11.13 (a field of the cell $(2, 2)$ whose part we cannot decide).** Take the data of Target T5 with $m = 2$ and both distances finite, as in Example 9.1.8: $F = k(x_1, x_2, t_1, t_2)$, with $\nu(x_1), \nu(x_2)$ linearly independent over $\mathbb{Q}$, $E = k(x, t_1)$ immediate over $k(x)$, $F$ immediate over $E$, $\lambda_1 < \infty$ and $\lambda_2 < \infty$. By Lemma 9.1.2, $\nu$ has rank one, $\kappa_\nu = k$, $\Gamma = \mathbb{Z}\nu(x_1) \oplus \mathbb{Z}\nu(x_2) \cong \mathbb{Z}^2$, and $\operatorname{trdeg}_k F = 4$. So $\nu$ is in the cell $(2, 2)$ with a finitely generated group. The element $t_1$ has the finite distance $\lambda_1$ to $k(x_1, x_2)$. By Proposition 13.11.5, either $(F, \nu)$ is in the complete case with some other subfield, or it is in part 3 of K3. We do not know which. If $t_2$ is of transcendental type over $E$, then T5-R gives M($F$) (cell 2 of Chapter 9, Theorem 9.3.3), and Lemma 3.45.6 gives local uniformization in either case. If the field is in cell 4, the question is open.

Status: elementary, given Lemma 9.1.2, Proposition 13.11.5 and Theorem 9.3.3, with their status.

Lean: this example is not in Lean.

**Example 13.11.14 (an inseparable extension of the constants).** Let $k = \mathbb{F}_p(t)$ with $t$ transcendental over $\mathbb{F}_p$, and let $F = k(x_1, x_2, x_3, x_4)$ be a rational function field. Then $t \notin F^p$. Indeed $F^p = L(x_1^p, \dots, x_4^p)$ with $L = \mathbb{F}_p(t^p)$. If $t = P/Q$ with polynomials $P, Q$ over $L$ in the $x_i^p$, then $tQ - P = 0$ is a polynomial relation over $\mathbb{F}_p(t)$ between the algebraically independent elements $x_1^p, \dots, x_4^p$. So $tQ = P$ coefficient by coefficient. A nonzero coefficient $q$ of $Q$ and the coefficient $tq$ of $P$ give $t \in L$, which is false, because $[\mathbb{F}_p(t) : \mathbb{F}_p(t^p)] = p$. So $F' = F(t^{1/p})$ is a purely inseparable extension of $F$ of degree $p$, and $F' = k'(x_1, \dots, x_4)$ with $k' = k(t^{1/p}) \subseteq \bar k$. A descent from $\bar k$ to $k$ for this $F$ must cross the extension $F'/F$, which is purely inseparable. Proposition 13.11.9 shows that a descent along all such extensions would prove local uniformization in general. Here the extension comes from the constants, and this is the extra structure that a proof of $\mathrm{G}(p)$ could use.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.11.15 (the two kernels of the same name).** Kernel K2 of this chapter is a class of valuations: rank one, $\kappa_\nu = k$, $r = 3$, $\Gamma$ not finitely generated. Kernel K2 of Chapter 12 is the condition (A$^{\rm w}$) on principalizations in the proof of Theorem 3.24.13. The first is a statement of Layer I, the second a statement of Layer II. A proof of one says nothing about the other. Remark 12.1.14 records the clash of names.

Status: a remark on names. It adds no claim.

Lean: this example is not in Lean.

### Exercises

1. Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$ and $r = 1$. Show directly, without Proposition 13.8.3, that if $\Gamma \cong \mathbb{Z}$, then $k(t)$ is dense in $F$ for each $t$ with $\nu(t)$ the positive generator of $\Gamma$. Deduce that part 1 of K3 is the whole of K3 in the cell $(1, 3)$. Hint: normalize $\nu(t) = 1$. For $\phi \in F^\times$ with $\nu(\phi) = m$, the residue $c$ of $\phi t^{-m}$ lies in $k^\times$, and $\nu(\phi - ct^m) \ge m + 1$, because the values lie in $\mathbb{Z}$. Repeat. For the deduction, use Proposition 13.11.5.
2. Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$, rational rank $r$ and a group $\Gamma$ that is not finitely generated. Let $x_1, \dots, x_r \in F$ have values that are linearly independent over $\mathbb{Q}$. Show that $\nu(k(x)^\times) = \bigoplus_i \mathbb{Z}\nu(x_i)$, and deduce that $F/k(x)$ is not immediate. Hint: distinct monomials in $x$ have distinct values, as in the proof of Lemma 9.1.2, part 1. Show also that $F$ is not in the completion of $k(x)$.
3. Show that Proposition 13.11.9 stays true if $\mathrm{D}_n$ is asked only for extensions $F'/F$ of degree a power of $p$ inside $F^{1/p^\infty}$. Hint: a finite purely inseparable extension of $F$ has degree a power of $p$, and it embeds over $F$ in $F^{1/p^\infty}$ inside an algebraic closure of $F$. The proof uses $\mathrm{D}_n$ only for the field $F'$ of Theorem 2.7.15.
4. In Example 13.11.14, show that $[F' : F] = p$ and that $\nu$ has exactly one extension to $F'$ for each valuation $\nu$ of $F/k$. Compute the value group and the residue field of the extension of the monomial valuation with $\nu(x_i) = \sqrt{q_i}$ for distinct primes $q_1, \dots, q_4$. Hint: the numbers $\sqrt{q_i}$ are linearly independent over $\mathbb{Q}$. The monomial valuation of $k'(x_1, \dots, x_4)$ with the same weights extends $\nu$. Its residue field contains $k'$, so $f \ge p$, and the fundamental inequality $ef \le [F' : F] = p$ gives $e = 1$. So the value group is $\bigoplus_i \mathbb{Z}\sqrt{q_i}$, and the residue field is $k'$.
5. Show that Target T8 for each integral variety of dimension 4 over $k$ implies $\mathrm{Patch}_4(k)$ of Definition 12.1.2. Compare with Proposition 12.1.6, part 2. Hint: assume $\mathrm{LU}_4(k)$. Then each valuation of $k(X)/k$ with a center on $X$ has local uniformization, which is the premise of Target T8 for $X$.
6. Let $k$ be a perfect field that is not algebraically closed. Use Proposition 13.11.8 to list the cells of dimension 4 over $k$ in which local uniformization is known, and compare the list with the table of Section 13.10 over $\bar k$. Hint: over a perfect field each algebraic residue field is separable, so part 3 of Proposition 13.11.8 covers the whole complete case. Theorem 4.1.1 asks for an algebraically closed field, so the finitely generated part of the cell $(3, 1)$ outside the complete case is known only over $\bar k$.

### What this section does not prove

- It does not prove Conjecture 13.11.2 (kernel K2), Conjecture 13.11.4 (kernel K3), Conjecture 13.11.7 ($\mathrm{G}(p)$) or Conjecture 13.11.11 ($\mathrm{Patch}_4$).
- It does not prove local uniformization in transcendence degree 4, and it does not prove resolution of singularities in dimension 4, in any characteristic $p > 0$.
- It does not prove that part 3 of K3 (Proposition 13.11.5) contains a valuation.
- It does not decide whether the field of Example 13.11.13 is in the complete case.
- It does not prove the descent $\mathrm{D}_n$ of Proposition 13.11.9 for any $n \ge 4$.

### Status

Proposition 13.11.1 is a step of logic. Its part (a) is elementary, and its part (b) has the status of Theorem 13.10.2, so the equivalence holds given the inputs of Theorem 13.10.2. Proposition 13.11.5 is a result of this project with an elementary proof. Proposition 13.11.8 rests on Corollary 13.5.7, which is a result of this project with no outside reading, and on the cited theorems [KK05], [Cut20] and [KK09]. Proposition 13.11.9 is a step of logic from [Tem13, Theorem 1.3.2]. Conjectures 13.11.2, 13.11.4, 13.11.7 and 13.11.11 are open. Remarks 13.11.3, 13.11.6, 13.11.10 and 13.11.12 add no claim. The Lean statements of K3 and $\mathrm{G}(p)$ are in the main branch as definitions with no proof. The Lean statement of K2 is proved there (`Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`, tamnd/singularity-lean#1094), and K2 stays open on paper, and part (b) of Proposition 13.11.1, with arrow (a) and Target T1 as extra hypotheses, is the proved theorem `Singularity.localUniformizationFour_of_cellTable_of_arrows`. The Lean statements of patching on the main branch are statements only, except the split `Singularity.resolution_of_localUniformization_four_iff`, which is proved.

### Notes and references

The list of the open statements follows Section 2.7 and Remark 3.43.13. The methods for K2 are those of Chapters 4 to 7, the methods for K3 those of Section 3.23 and Chapters 8 to 10, and the route of patching is that of Chapter 12.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5 for the complete case, and the main theorem in Remark 13.11.10.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Theorem 1.1, through Theorem 13.7.8.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), arXiv 2003.06374. Used: Theorem 1.1, through Theorem 13.7.8.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119. Used: Theorem 1.3.2 (Theorem 2.7.15), and the sentence of Section 1.2 quoted in Remark 13.11.12.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009). Used: Theorem 9.1 and the two sentences quoted in Remark 13.11.12.
- [Pil] O. Piltant, An axiomatic version of Zariski's patching theorem, RACSAM 107 (2013). Cited for the axiomatic patching of threefolds.
- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944). Cited as described in [Tem13] and [CP19].
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Theorem 1.1, for local uniformization in transcendence degree at most 3 over each field (Theorem 13.6.6).
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151-207. Used: $\mathrm{LU}(p, 2)$ over each field, through Theorem 13.6.5.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Used: Theorem 3, through Section 3.23.
