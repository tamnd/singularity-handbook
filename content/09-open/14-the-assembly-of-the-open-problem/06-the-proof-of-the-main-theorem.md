---
title: "The proof of the main theorem"
nodes: [SG00000007, SG0000001X, SG0000001J]
sources: [Lip78, CP08, CP09, CP19, KK05, KK09, Cut20, NS14, dJ96, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The proof of the main theorem

This section gives the proof of Theorem 14.1.3 in one place, with each step and each reference, so that a reader can check it line by line. Then it derives two consequences of the conclusion $\mathrm{Res}(p, 4)$: regular alterations in dimension 4, and the core problem P1 in dimension 4. It ends with the partial forms of the theorem: what each subset of the hypotheses gives, and the form over an algebraically closed field. The theorem assumes four open statements. So nothing in this section proves $\mathrm{Res}(p, 4)$ for any prime $p$.

### Setting

We keep the setting of Section 14.1 and the forms $\mathrm{LU}^{\mathrm{ac}}$, $\mathrm{LU}^{\mathrm{perf}}$ and $\mathrm{G}_n(p)$ of Section 14.5. The labels (C1) to (C5), (R1) to (R3), (K2), (K3), (G) and (P) are those of the list in Section 14.1. For a valuation $\nu$ we write $\rho$ for its rank, $r$ for its rational rank, $\Gamma$ for its value group, $\kappa_\nu$ for its residue field and $d = \operatorname{trdeg}_k \kappa_\nu$.

For an algebraically closed field $k$ we write $\mathrm{Res}^{\mathrm{ac}}(p, n)$ for the statement: each variety of dimension at most $n$ over each algebraically closed field of characteristic $p$ has a resolution. The Lean form is `Singularity.ResolutionInDimAlgClosed p n`.

An *alteration* of an integral variety $X$ over $k$ is a morphism $\varphi \colon X' \to X$ of varieties over $k$ such that $X'$ is integral, $\varphi$ is proper and dominant, and there is a nonempty open set $U \subseteq X$ such that $\varphi^{-1}(U) \to U$ is finite (Volume 8, Chapter 1). For $n \ge 0$, $\mathrm{Alt}(p, n)$ is the statement: each integral variety of dimension at most $n$ over each field of characteristic $p$ has an alteration $\varphi \colon X' \to X$ with $X'$ regular. The Lean forms are `Singularity.IsAlteration` and `Singularity.RegularAlterationInDim p n`.

### The case split in transcendence degree 4

**Lemma 14.6.1 (the eight cases).** Let $k$ be an algebraically closed field of characteristic $p$, let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$. Then exactly one of the following holds.

1. $\nu$ is trivial.
2. $\rho \ge 2$.
3. $\rho = 1$ and $d \ge 1$.
4. $\rho = 1$, $d = 0$ and $r = 4$. Then $\nu$ is in the cell $(4, 0)$.
5. $\rho = 1$, $d = 0$, $r = 3$ and $\Gamma$ is finitely generated. Then $\kappa_\nu = k$ and $\Gamma \cong \mathbb{Z}^3$.
6. $\rho = 1$, $d = 0$, $r = 3$ and $\Gamma$ is not finitely generated. Then $\kappa_\nu = k$.
7. $\rho = 1$, $d = 0$, $r \le 2$, and $(F, \nu)$ is in the complete case. Then $r \ge 1$ and $\kappa_\nu = k$.
8. $\rho = 1$, $d = 0$, $r \le 2$, and $(F, \nu)$ is not in the complete case. Then $r \ge 1$ and $\kappa_\nu = k$.

Status: elementary, given Lemma 13.10.1.

Lean: this statement is not in Lean as one lemma. The case split is in the proofs of `Singularity.localUniformizationAlgClosedInDim_of_cells` (cases 1 to 3 and the cells) and `Singularity.localUniformizationCellAlgClosed_four_of_cellTable` (cases 4 to 8).

*Proof.* The rank $\rho$ is a natural number (Theorem 13.2.13). The valuation $\nu$ is trivial if and only if $\rho = 0$ (Lemma 13.10.1, part 2). So exactly one of these holds: $\rho = 0$, $\rho \ge 2$, $\rho = 1$. In the case $\rho = 1$, either $d \ge 1$ or $d = 0$. Let $\rho = 1$ and $d = 0$. By Lemma 13.10.1, part 3, $1 \le r \le 4$. So $r = 4$, $r = 3$ or $1 \le r \le 2$. The further splits, by whether $\Gamma$ is finitely generated and by whether $(F, \nu)$ is in the complete case, are splits by a property and its negation. So the eight cases cover each valuation, and they are disjoint.

Let $d = 0$. Then $\kappa_\nu$ is algebraic over $k$, and $k$ is algebraically closed, so $\kappa_\nu = k$. In case 5, $\Gamma$ is a finitely generated subgroup of an ordered group, so it is torsion free, and a finitely generated torsion free abelian group is free. Its rank is $\dim_\mathbb{Q}(\Gamma \otimes \mathbb{Q}) = r = 3$. So $\Gamma \cong \mathbb{Z}^3$. $\square$

### The proof

**Theorem 14.6.2 (Theorem 14.1.3, with all references).** Let $p$ be a prime. Assume the following four statements.

- (K2) Conjecture 14.4.3, for each algebraically closed field of characteristic $p$.
- (K3) Conjecture 14.4.6, for each algebraically closed field of characteristic $p$.
- (G) $\mathrm{G}(p)$ of Definition 14.5.2.
- (P) $\mathrm{P}(p)$ of Definition 14.1.2.

Then $\mathrm{Res}(p, 4)$ holds: each variety of dimension at most 4 over each field of characteristic $p$ has a resolution.

Node: SG00000007 · Lean: `Singularity.ResolutionDimFourCharP` (the statement only)

Status: a result of this project with cited input, as Theorem 14.1.3. The cited input is (C1) to (C4). The results of this project that it uses are (R1), (R2) and (R3). The four hypotheses are open for each prime $p$. So the theorem does not prove $\mathrm{Res}(p, 4)$ for any prime $p$.

Lean: `Singularity.T0Assembly.resolutionDimFourCharP_of_kernels`, proved (tamnd/singularity-lean#702), with the structure `Singularity.T0Statements.T0KernelsFour` as its only hypothesis (see the Lean line of Theorem 14.1.3). The sharp form is `Singularity.T0GroundField.resolutionDimFourCharP_of_sharpKernels` (Theorem 14.1.9). The form `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels` has no hypothesis for K2 (tamnd/singularity-lean#1094). Also on main, Steps 1 to 3 below are `Singularity.localUniformizationFour_of_cellTable_of_arrows`, proved, with the structure `Singularity.T6CellTableFour`, the reduction to rank one (C5) and Target T1 in dimension 4 as named hypotheses. The hypothesis on Target T1 is discharged by `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds`, which is proved. The hypothesis (C5) follows from the fields `two` and `three` by `Singularity.T6RankReduction.hasLocalUniformization_of_ringKrullDim_eq_one_imp`, which is proved (tamnd/singularity-lean#735). For $n = 4$ this is `Singularity.T6Proof.rankOneReductionOverField_four`. The form `Singularity.T6Proof.localUniformizationFour_of_cellTable` of Steps 1 to 3 takes only `Singularity.T6CellTableFour` and the ground field statement, and it is proved (box A7, tamnd/singularity-lean#808). The form `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree` of Steps 1 to 3 takes the fields `two`, `three` and `complete`, K3 and the ground field statement, and no hypothesis for K2 (tamnd/singularity-lean#1094). Step 4 is the application of `Singularity.resolution_of_localUniformization_four`, the statement only.

*Proof.* Fix the prime $p$ and assume (K2), (K3), (G) and (P).

Step 1: the dimensions at most 3. Let $m \le 3$. Then $\mathrm{LU}(p, m)$ holds. For $m = 0$ this is Lemma 13.6.1. For $m = 1$ it is Proposition 13.6.2. For $m = 2$ it is (C1), the theorem of Lipman (Theorem 13.6.5). For $m = 3$ it is (C2), the theorem of Cossart and Piltant (Theorem 13.6.6). This is Proposition 14.3.5. These statements hold over each field of characteristic $p$, perfect or not.

Step 2: transcendence degree 4 over an algebraically closed field. Let $k$ be an algebraically closed field of characteristic $p$, let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$. We show that $\nu$ has local uniformization. Lemma 14.6.1 puts $\nu$ in exactly one of eight cases.

- Case 1: $\nu$ is trivial. Case 1 of the proof of Theorem 14.3.6 gives local uniformization. It uses no hypothesis.
- Case 2: $\rho \ge 2$. By Step 1, $\mathrm{LU}(p, m)$ holds for each $m < 4$. So Proposition 14.3.3, arrow (a), applies. This is (R1), Proposition 13.5.5.
- Case 3: $\rho = 1$ and $d \ge 1$. By Step 1, $\mathrm{LU}(p, m)$ holds for each $m < 4$ over each field. Proposition 14.3.4, arrow (b), applies. This is (R2), Corollary 13.4.6. It uses $\mathrm{LU}(p, m)$ over the field $k(y_1, \dots, y_d)$, which is not perfect (Remark 14.5.6). Step 1 covers this field.
- Case 4: the cell $(4, 0)$. Proposition 14.4.1 applies. This is (C3), [Cut20, Theorem 1.1], and over an algebraically closed field also [KK05, Theorem 1.1].
- Case 5: the finitely generated part of the cell $(3, 1)$. By Lemma 14.6.1, $\kappa_\nu = k$ and $\Gamma \cong \mathbb{Z}^3 = \mathbb{Z}^{4 - 1}$. Theorem 14.4.2 with $n = 4$ applies. This is (R3), Target T1.
- Case 6: the other part of the cell $(3, 1)$. The valuation has rank one, $\kappa_\nu = k$, $r = 3$, and $\Gamma$ is not finitely generated. These are the hypotheses of Conjecture 14.4.3. So (K2) for $k$ gives local uniformization.
- Case 7: the complete parts of the cells $(2, 2)$ and $(1, 3)$. Here $r + s = 4$ with $s = 4 - r$, since $d = 0$. Proposition 14.4.5 applies. This is (C4), [KK09, Theorem 1.5].
- Case 8: the other parts of the cells $(2, 2)$ and $(1, 3)$. The valuation has rank one, $\kappa_\nu = k$, $r \le 2$, and $(F, \nu)$ is not in the complete case. These are the hypotheses of Conjecture 14.4.6. So (K3) for $k$ gives local uniformization.

So each valuation of each function field of transcendence degree 4 over $k$ has local uniformization. This holds for each algebraically closed field $k$ of characteristic $p$, so $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ holds. Step 2 is Theorem 14.4.8, with the case split written out.

Step 3: the ground field. $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ is the premise of $\mathrm{G}(p)$ (Definition 14.5.2). So (G) gives $\mathrm{LU}(p, 4)$: each valuation of each function field of transcendence degree 4 over each field of characteristic $p$ has local uniformization.

Step 4: patching. Steps 1 and 3 give $\mathrm{LU}(p, m)$ for each $m \le 4$. This is Layer I in dimension 4 (Definition 14.1.2), and it is the premise of $\mathrm{P}(p) = \mathrm{Patch}(p, 4)$. So (P) gives $\mathrm{Res}(p, 4)$. $\square$

The proof has no step beyond the four hypotheses and the cited results. Each case of Step 2 uses exactly one input. Steps 3 and 4 are applications of an implication to its premise. The difficulty of $\mathrm{Res}(p, 4)$ is in (K2), (K3), (G) and (P), and Proposition 14.1.4 shows that each of them is a consequence of $\mathrm{Res}(p, 4)$.

**Corollary 14.6.3 (the Lean statement of the problem).** Assume (K2), (K3), $\mathrm{G}(p)$ and $\mathrm{P}(p)$ for each prime $p$. Then the Lean statement `Singularity.ResolutionDimFourCharP` holds: for each prime $p$, each variety of dimension at most 4 over each field of characteristic $p$ has a resolution.

Node: SG00000007 · Lean: `Singularity.ResolutionDimFourCharP` (the statement only)

Status: a result of this project with cited input, as Theorem 14.6.2. The hypotheses are open.

Lean: `Singularity.T0Assembly.resolutionDimFourCharP_of_kernels`, proved, with `Singularity.T0Statements.T0KernelsFour` as its only hypothesis (tamnd/singularity-lean#702). The sharp form is `Singularity.T0GroundField.resolutionDimFourCharP_of_sharpKernels`. Some fields of each structure are open, so neither theorem proves `Singularity.ResolutionDimFourCharP`. The form `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels` has no hypothesis for K2 (tamnd/singularity-lean#1094). Some of its hypotheses are open, so it does not prove `Singularity.ResolutionDimFourCharP` either.

*Proof.* Apply Theorem 14.6.2 to each prime $p$. $\square$

### Regular alterations in dimension 4

**Lemma 14.6.4 (a resolution of an integral variety is an alteration).** Let $X$ be an integral variety over a field $k$, and let $\pi \colon Y \to X$ be a resolution. Then $\pi$ is an alteration, and $Y$ is regular.

Status: elementary, given Lemma 14.2.3.

Lean: `Singularity.IsResolution.isAlteration`. It is proved.

*Proof.* By Lemma 14.2.3, $Y$ is integral, $\pi$ is birational, and $Y$ is a variety over $k$. Let $U = \operatorname{Reg} X$. The proof of Lemma 14.2.3 shows that $U$ is open and nonempty. The morphism $\pi$ is proper by the definition of a resolution. The morphism $\pi^{-1}(U) \to U$ is an isomorphism, so it is finite. Its image is $U$, so the image of $\pi$ contains the nonempty open set $U$ of the irreducible space $X$, and it is dense. So $\pi$ is dominant. So $\pi$ is an alteration. The scheme $Y$ is regular by the definition of a resolution. $\square$

**Corollary 14.6.5 (regular alterations in dimension 4).** Let $p$ be a prime, and assume (K2), (K3), $\mathrm{G}(p)$ and $\mathrm{P}(p)$. Then $\mathrm{Alt}(p, 4)$ holds: each integral variety of dimension at most 4 over each field of characteristic $p$ has an alteration with a regular source. More generally, $\mathrm{Res}(p, n)$ implies $\mathrm{Alt}(p, n)$ for each $n$.

Status: elementary, given Theorem 14.6.2 and Lemma 14.6.4. The conclusion $\mathrm{Alt}(p, n)$ is a theorem for each $n$, by the theorem of de Jong [dJ96, Theorem 4.1] (Theorem 2.3.8). So the corollary gives no new result. It is a check that the conclusion of Theorem 14.6.2 is consistent with the known theorem.

Lean: `Singularity.regularAlterationInDim_of_resolutionInDim` is the implication from $\mathrm{Res}(p, n)$ to $\mathrm{Alt}(p, n)$. It is proved. The composite with Theorem 14.6.2 is `Singularity.T0Assembly.regularAlterationInDimFour_of_kernels`, proved with `Singularity.T0Statements.T0KernelsFour` as its hypothesis. `Singularity.regularAlterationInDim_of_deJongAlteration` derives $\mathrm{Alt}(p, n)$ from the statement of the theorem of de Jong. It is proved.

*Proof.* Theorem 14.6.2 gives $\mathrm{Res}(p, 4)$. Let $X$ be an integral variety of dimension at most $n$ over a field of characteristic $p$, and assume $\mathrm{Res}(p, n)$. Then $X$ has a resolution $\pi \colon Y \to X$, and Lemma 14.6.4 shows that $\pi$ is an alteration with $Y$ regular. Take $n = 4$. $\square$

The converse fails in a precise sense. An alteration can have degree greater than 1, and it need not be an isomorphism over $\operatorname{Reg} X$. So $\mathrm{Alt}(p, 4)$, which is known, gives no part of $\mathrm{Res}(p, 4)$ by itself.

### The core problem P1 in dimension 4

For a field $k$, an $n \ge 0$ and $g \in k[x_1, \dots, x_n]$, let $X_g = \operatorname{Spec} k[x_1, \dots, x_n, z]/(z^p + g)$. Conjecture 1.5.1 (P1) asks for a resolution of $X_g$ when $X_g$ is reduced.

**Lemma 14.6.6 (the hypersurface of P1).** Let $k$ be a field of characteristic $p$, let $n \ge 0$ and let $g \in k[x_1, \dots, x_n]$.

1. The polynomial $f = z^p + g$ is not zero, and $X_g$ has dimension at most $n$.
2. $X_g$ is reduced if and only if $X_g$ is integral, and this holds if and only if $g$ is not a $p$th power in $k[x_1, \dots, x_n]$.
3. If $X_g$ is reduced, then $X_g$ is a variety over $k$ of dimension $n$.

Status: elementary.

Lean: part 1 is `Singularity.topologicalKrullDim_p1Hypersurface_le`, and part 3 without the equality of dimension is `Singularity.isVariety_p1Hypersurface`. Both are proved. Part 2 is not in Lean.

*Proof.* 1. The coefficient of $z^p$ in $f$ is 1, so $f \ne 0$. The ring $B = k[x_1, \dots, x_n, z]$ is a domain of dimension $n + 1$, and $f$ is a nonzero element. If $f$ is a unit, then $X_g$ is empty. Otherwise each minimal prime over $(f)$ has height 1 by the principal ideal theorem [Mat, Theorem 13.5], and for a domain of finite type over a field the height of a prime and the dimension of the quotient add up to the dimension [Mat, Theorem 5.6]. So $\dim B/(f) \le n$.

2. Let $L = k(x_1, \dots, x_n)$ and $R = k[x_1, \dots, x_n]$. The polynomial $f$ is monic in $z$ over the factorial ring $R$. Assume that $g$ is not a $p$th power in $R$. Then $-g$ is not a $p$th power in $L$: if $-g = h^p$ with $h \in L$, then $h$ is integral over $R$, so $h \in R$, since a factorial ring is integrally closed, and then $g = (-h)^p$ is a $p$th power in $R$. In characteristic $p$ a polynomial $z^p - a$ over a field $L$ is irreducible if $a$ is not a $p$th power in $L$. Indeed, over an algebraic closure $z^p - a = (z - b)^p$ with $b^p = a$, so a monic factor of degree $e$ with $0 < e < p$ is $(z - b)^e$, and its coefficient $-eb$ of $z^{e - 1}$ lies in $L$, so $b \in L$. So $f$ is irreducible in $L[z]$. A monic polynomial over a factorial ring that is irreducible over the fraction field is irreducible over the ring, by the lemma of Gauss. So $f$ is a prime element of the factorial ring $B$, and $B/(f)$ is a domain. So $X_g$ is integral, and in particular reduced.

Conversely, assume $g = h^p$ with $h \in R$. Then $f = z^p + h^p = (z + h)^p$. The element $z + h$ is not in $(f)$, by degree in $z$, and its $p$th power is in $(f)$. So $B/(f)$ has a nonzero nilpotent element, and $X_g$ is not reduced. An integral scheme is reduced. So the three conditions are equivalent.

3. $X_g$ is affine, so it is separated, and it is of finite type over $k$. If it is reduced, it is a variety. By part 2 it is integral, defined by the prime ideal $(f)$ of height 1 in $B$, so its dimension is $n + 1 - 1 = n$ [Mat, Theorem 5.6]. $\square$

**Corollary 14.6.7 (P1 in dimension 4).** Let $p$ be a prime, and assume (K2), (K3), $\mathrm{G}(p)$ and $\mathrm{P}(p)$. Let $k$ be a field of characteristic $p$, and let $g \in k[x_1, x_2, x_3, x_4]$ be an element that is not a $p$th power. Then the hypersurface $X_g = \{z^p + g = 0\} \subseteq \mathbb{A}^5_k$ has a resolution. More generally, $\mathrm{Res}(p, n)$ implies Conjecture 1.5.1 for $n$ variables.

Node: SG0000001X · Lean: `Singularity.purelyInseparableHypersurfaceResolution_of_resolutionInDim`

Status: elementary, given Theorem 14.6.2 and Lemma 14.6.6. The hypotheses are open, so the corollary does not prove P1 in dimension 4. P1 for $n = 4$ is open (node SG00000009).

Lean: `Singularity.purelyInseparableHypersurfaceResolution_four` derives `Singularity.PurelyInseparableHypersurfaceResolution p 4` from `Singularity.ResolutionDimFourCharP`. It is proved. The composite with Theorem 14.6.2 is `Singularity.T0Assembly.purelyInseparableHypersurfaceResolution_four_of_kernels`, proved with `Singularity.T0Statements.T0KernelsFour` as its hypothesis.

*Proof.* Theorem 14.6.2 gives $\mathrm{Res}(p, 4)$. By Lemma 14.6.6, $X_g$ is a variety of dimension 4 over $k$. So $\mathrm{Res}(p, 4)$ gives it a resolution. The same argument with $n$ variables gives the general claim. $\square$

The corollary shows the direction of the reduction of Chapter 1: P1 is a special case of $\mathrm{Res}(p, 4)$. The converse is not known. A proof of P1 for $n = 4$ would not give $\mathrm{Res}(p, 4)$ by any argument of this volume.

### The partial forms

**Proposition 14.6.8 (what each part of the list gives).** Let $p$ be a prime.

1. If (K2) and (K3) hold for each algebraically closed field of characteristic $p$, then $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ holds.
2. If, in addition, $\mathrm{G}(p)$ holds, then Layer I in dimension 4 holds: $\mathrm{LU}(p, m)$ for each $m \le 4$.
3. If $\mathrm{LU}(p, 4)$ holds, then $\mathrm{P}(p)$ alone gives $\mathrm{Res}(p, 4)$.
4. Without any open hypothesis: over each algebraically closed field $k$ of characteristic $p$, each valuation of a function field of transcendence degree 4 over $k$ that is in none of the cases 6 and 8 of Lemma 14.6.1 has local uniformization. Over each field of characteristic $p$, each valuation of transcendence degree 4 has local uniformization if $\rho \ge 2$, or $d \ge 1$, or $\nu$ is trivial, or $\nu$ is in the cell $(4, 0)$, or $(F, \nu)$ is in the complete case with $\kappa_\nu/k$ separable.

Status: parts 1 to 3 are steps of the proof of Theorem 14.6.2. Part 4 is Corollary 13.10.3 with Theorem 14.4.2, and Proposition 13.11.8, with their status.

Lean: part 1 is `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows`, and parts 1 and 2 in dimension 4 are `Singularity.localUniformizationFour_of_cellTable_of_arrows`. Both are proved with named hypotheses. The forms `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` and `Singularity.T6Proof.localUniformizationFour_of_cellTable` have only the table and, for the second, the ground field statement as hypotheses (tamnd/singularity-lean#808). The forms `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` and `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree` have no hypothesis for K2 (tamnd/singularity-lean#1094). Part 3 is the statement `Singularity.resolution_of_localUniformization_four` with `Singularity.localUniformizationInDim_lt_four`. Part 4 is not in Lean as one statement.

*Proof.* 1. This is Step 2 of the proof of Theorem 14.6.2. It uses Step 1, which needs no hypothesis.

2. Step 3 gives $\mathrm{LU}(p, 4)$, and Step 1 gives $\mathrm{LU}(p, m)$ for $m \le 3$.

3. With Step 1, $\mathrm{LU}(p, 4)$ gives Layer I in dimension 4, which is the premise of $\mathrm{P}(p)$.

4. In Step 2, the cases 1 to 5 and 7 use no open hypothesis. Over each field, Proposition 13.11.8 gives the listed cases. $\square$

The form over an algebraically closed field needs a patching statement with the premise over algebraically closed fields only. We define it here. It is not in the list of Section 14.1.

**Definition 14.6.9 (patching over algebraically closed fields).** Let $p$ be a prime and let $n \ge 0$. $\mathrm{Patch}^{\mathrm{ac}}(p, n)$ is the statement: if $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds for each $m \le n$, then $\mathrm{Res}^{\mathrm{ac}}(p, n)$ holds. We write $\mathrm{P}^{\mathrm{ac}}(p) = \mathrm{Patch}^{\mathrm{ac}}(p, 4)$.

Status: a definition. $\mathrm{P}^{\mathrm{ac}}(p)$ is open for each prime $p$.

Lean: $\mathrm{P}^{\mathrm{ac}}(p)$ is not in Lean. The nearest statement on main is `Singularity.PatchingAlgClosedFour`, with the premise $\mathrm{LU}(p, m)$ for $m \le 4$ over all fields and the conclusion `Singularity.ResolutionInDimAlgClosed p 4`.

**Theorem 14.6.10 (the form over an algebraically closed field).** Let $p$ be a prime. Assume (K2) and (K3) for each algebraically closed field of characteristic $p$, and assume $\mathrm{P}^{\mathrm{ac}}(p)$. Then $\mathrm{Res}^{\mathrm{ac}}(p, 4)$ holds: each variety of dimension at most 4 over each algebraically closed field of characteristic $p$ has a resolution. The step $\mathrm{G}(p)$ is not used.

Status: a result of this project with cited input, as Theorem 14.6.2 without (G). The three hypotheses are open. So the theorem does not prove $\mathrm{Res}^{\mathrm{ac}}(p, 4)$ for any prime $p$.

Lean: this statement is not in Lean. Its step for Layer I is `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows`, proved with named hypotheses, or `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable`, proved with the table as its only hypothesis (tamnd/singularity-lean#808), or `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree`, proved with no hypothesis for K2 (tamnd/singularity-lean#1094).

*Proof.* Let $m \le 3$. Step 1 of the proof of Theorem 14.6.2 gives $\mathrm{LU}(p, m)$, and Lemma 14.5.3 gives $\mathrm{LU}^{\mathrm{ac}}(p, m)$. Proposition 14.6.8, part 1, gives $\mathrm{LU}^{\mathrm{ac}}(p, 4)$. So $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds for each $m \le 4$, and $\mathrm{P}^{\mathrm{ac}}(p)$ gives $\mathrm{Res}^{\mathrm{ac}}(p, 4)$. $\square$

**Remark 14.6.11 (the patching statements compared).**

1. $\mathrm{P}^{\mathrm{ac}}(p)$ implies the Lean statement `Singularity.PatchingAlgClosedFour` at $p$: the premise of the second is $\mathrm{LU}(p, m)$ for $m \le 4$, and it implies $\mathrm{LU}^{\mathrm{ac}}(p, m)$ for $m \le 4$ by Lemma 14.5.3. The two have the same conclusion.
2. $\mathrm{P}(p)$ also implies `Singularity.PatchingAlgClosedFour` at $p$, since its conclusion $\mathrm{Res}(p, 4)$ contains $\mathrm{Res}^{\mathrm{ac}}(p, 4)$. On main, `Singularity.resolution_of_localUniformization_four_iff` proves that $\mathrm{P}(p)$ for each prime $p$ is equivalent to `Singularity.PatchingAlgClosedFour` together with `Singularity.ResolutionBaseChangeFour`, the change of the base field for resolution.
3. $\mathrm{P}(p)$ and $\mathrm{P}^{\mathrm{ac}}(p)$ are not comparable by a formal argument. $\mathrm{P}(p)$ has the stronger premise and the stronger conclusion.
4. $\mathrm{Res}^{\mathrm{ac}}(p, 4)$ does not give $\mathrm{Res}(p, 4)$ by any known argument. A resolution of $X \times_k \bar k$ is defined over a finite extension of $k$, and we know no descent of it to $k$ (Remark 14.5.17 for the local form of the same problem).

Status: elementary for parts 1 to 3, given the cited Lean statements. Part 4 records an open question.

Lean: `Singularity.resolution_of_localUniformization_four_iff` is proved. The definitions `Singularity.PatchingAlgClosedFour` and `Singularity.ResolutionBaseChangeFour` are on main.

### Examples

**Example 14.6.12 (P1 with a product).** Let $k$ be algebraically closed of characteristic $p$, and let $g = x_1x_2x_3x_4$. Then $g$ is not a $p$th power, since each variable has exponent $1 < p$. So $X_g$ is an integral variety of dimension 4 by Lemma 14.6.6. Over the perfect field $k$ the Jacobian criterion applies. The partial derivatives of $f = z^p + x_1x_2x_3x_4$ are $\partial f/\partial z = pz^{p - 1} = 0$ and $\partial f/\partial x_1 = x_2x_3x_4$, and the same for the other $x_i$. A point of $X_g$ is singular if and only if the four products of three of the $x_i$ vanish there, that is, if and only if at least two of the $x_i$ vanish. Then $z^p = -g = 0$, so $z = 0$. So the singular locus is the union of the six planes $\{x_i = x_j = z = 0\}$ with $i < j$, and it has dimension 2. Theorem 14.6.2 would give a resolution of $X_g$. The singular locus has codimension 2, and $X_g$ is a hypersurface, so $X_g$ is normal by the criterion of Serre [Mat, Theorem 23.8].

Status: elementary.

**Example 14.6.13 (a field that is not perfect).** Let $k = \mathbb{F}_p(t)$ and $g = t + x_1^p$. Then $g$ is not a $p$th power in $k[x_1, \dots, x_4]$: a $p$th power $h^p$ has all its coefficients in $k^p = \mathbb{F}_p(t^p)$, and $t \notin k^p$. So $X_g$ is an integral variety of dimension 4. Its ring $k[x, z]/(z^p + x_1^p + t)$ is regular: it is the polynomial ring $k(\tau)[x_1, \dots, x_4]$ with $\tau = t^{1/p}$, through $z \mapsto -x_1 - \tau$, because $z + x_1$ satisfies $(z + x_1)^p = -t$. Over $\bar k$ the ring becomes $\bar k[x, z]/((z + x_1 + \tau)^p)$, which is not reduced. So $X_g$ is regular, but its base change to $\bar k$ is not reduced. This shows why $\mathrm{Res}(p, 4)$ and $\mathrm{P}(p)$ are stated over each field, and why $\mathrm{Res}^{\mathrm{ac}}(p, 4)$ cannot be applied to $X_g \times_k \bar k$.

Status: elementary.

**Example 14.6.14 (a resolution as an alteration).** Let $X = \operatorname{Spec} k[t^2, t^3]$, the cusp, and let $\pi \colon Y = \operatorname{Spec} k[t] \to X$ be the normalization. It is a resolution (Example 14.2.11). The regular locus of $X$ is $U = X \setminus \{0\}$, and $\pi^{-1}(U) \to U$ is an isomorphism. The morphism $\pi$ is finite, so it is proper, and it is dominant. So $\pi$ is an alteration of degree 1, as Lemma 14.6.4 says. The map $\operatorname{Spec} k[s] \to X$ given by $t \mapsto s^2$ is also an alteration with a regular source, of degree 2. It is not a resolution, because it is not an isomorphism over $U$.

Status: elementary.

### Exercises

1. In Lemma 14.6.1, show that the cases 4, 5 and 6 cannot occur if $\operatorname{trdeg}_k F \le 2$. Show that for $\operatorname{trdeg}_k F = 3$ the case 6 does not occur, and explain the gap with the cell $(2, 1)$.
2. Write the proof of Theorem 14.6.2 for $\mathrm{Res}(p, 3)$ with the same steps, and check that no open hypothesis is needed. Which cited theorem makes Step 4 unnecessary in dimension 3?
3. Let $g \in k[x_1, \dots, x_n]$, and let $k$ be perfect. Show that $g$ is a $p$th power in $k[x_1, \dots, x_n]$ if and only if $g \in k[x_1^p, \dots, x_n^p]$. Give an example over $\mathbb{F}_p(t)$ where the two conditions differ.
4. Let $\varphi \colon X' \to X$ be an alteration of integral varieties. Show that $\dim X' = \dim X$ and that the function field of $X'$ is a finite extension of that of $X$.
5. In Example 14.6.12, show that the blowup of $X_g$ along the plane $\{x_1 = x_2 = z = 0\}$ is not regular. Hint: compute the strict transform in the chart where $x_1$ generates the ideal, and look at the origin of this chart.
6. Assume (K2), (K3) and $\mathrm{G}(p)$, and assume the statements `Singularity.PatchingAlgClosedFour` and `Singularity.ResolutionBaseChangeFour` for the prime $p$. Show that $\mathrm{Res}(p, 4)$ holds. Compare with Remark 14.6.11, part 2.

### What this section does not prove

- It does not prove $\mathrm{Res}(p, 4)$ for any prime $p$. Each of (K2), (K3), $\mathrm{G}(p)$ and $\mathrm{P}(p)$ is open.
- It does not prove P1 in dimension 4. Corollary 14.6.7 derives it from the four open hypotheses.
- It gives no new case of regular alterations. These are known by [dJ96, Theorem 4.1].
- It does not prove $\mathrm{Res}^{\mathrm{ac}}(p, 4)$, and it does not prove $\mathrm{P}^{\mathrm{ac}}(p)$.

### Status

- Lemma 14.6.1, Lemma 14.6.4 and Lemma 14.6.6 are elementary, and their proofs are complete here.
- Theorem 14.6.2 and Corollary 14.6.3 are results of this project with cited input. Their four hypotheses are open.
- Corollaries 14.6.5 and 14.6.7 are consequences of Theorem 14.6.2. They are conditional on the same four hypotheses.
- Proposition 14.6.8 and Theorem 14.6.10 are partial forms with the status of their inputs. Definition 14.6.9 is a definition, and $\mathrm{P}^{\mathrm{ac}}(p)$ is open.
- Remark 14.6.11 and Examples 14.6.12 to 14.6.14 add no claim beyond the cited results.

### Notes and references

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: (C1), through Theorem 13.6.5.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Used: (C2), through Theorem 13.6.6.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Used: (C2), through Theorem 13.6.6.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: Theorem 1.1, (C2) over each field, through Theorem 13.6.6.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: Theorem 1.1, (C3) in Case 4.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Used: Theorem 1.1, (C3) in Case 4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, (C4) in Case 7.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used: Theorem 1.1, (C5), as the named hypothesis of the Lean form.
- [dJ96] A. J. de Jong, Smoothness, semi-stability and alterations, Publ. Math. IHES 83 (1996). Used: Theorem 4.1, in Corollary 14.6.5.
- [Har] R. Hartshorne, Algebraic Geometry (1977). Used through Lemma 14.2.3.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 13.5, the principal ideal theorem, Theorem 5.6 on the dimension of a domain of finite type, and Theorem 23.8, the criterion of Serre, in Lemma 14.6.6 and Example 14.6.12.
