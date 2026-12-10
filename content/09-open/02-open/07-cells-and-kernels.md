---
title: The two layers and the cells of dimension four
nodes: [SG0000000Y, SG0000001H, SG0000001J, SG0000001E, SG0000001G]
sources: [Zar40, Zar44, Pil, Cut09, Tem13, Tem23, NS14, KK05, KK09, Cut20, CP08, CP09, CP19, Abh56, ZS2, Kuh-book, Hir17]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The two layers and the cells of dimension four

This section is a map of the open problem $\mathrm{Res}(p, 4)$ (Conjecture 2.1.1) on the route of valuations (Section 2.3). We split the problem into named statements. For each statement we say if it is a theorem of the literature, a reduction that this handbook proves, a reduction that we only sketch, or an open problem. The open statements are three kernels K1, K2 and K3 of a local layer and one patching statement of a global layer. The section proves no new case of local uniformization. The last parts say what it does not prove.

### The two layers

In this section $p$ is a prime number and $k$ is a perfect field of characteristic $p$. In the parts after this one, $k$ is algebraically closed, except in Conjecture 2.7.13. A function field $F/k$ has a transcendence degree $n$, and a valuation $\nu$ of $F/k$ is a valuation of $F$ that is trivial on $k$. We write $\mathcal{O}_\nu$ for its ring, $\Gamma$ for its value group and $F\nu$ for its residue field. A model of $F/k$ is an integral variety over $k$ with function field $F$, and the center of $\nu$ on a model is the point whose local ring $\mathcal{O}_\nu$ dominates (Volume 3, Definition 1.4.1).

**Definition 2.7.1 (the two layers).** Let $n \ge 1$.

1. $\mathrm{LU}_n$ is the statement: for each function field $F/k$ of transcendence degree $n$, each valuation of $F/k$ has local uniformization (Volume 3, Definition 4.1.1). By Volume 3, Proposition 4.1.6, this is the affine form: for each finite set $S \subseteq \mathcal{O}_\nu$ there is an affine model $A$ with $S \subseteq A \subseteq \mathcal{O}_\nu$ whose local ring at the center of $\nu$ is regular.
2. $\mathrm{Res}_n$ is the statement: each integral variety $X$ of dimension $n$ over $k$ has a proper birational morphism $X' \to X$ with $X'$ regular.
3. $\mathrm{Patch}_n$ is the statement: if $\mathrm{LU}_n$ holds, then $\mathrm{Res}_n$ holds. Layer I is $\mathrm{LU}_4$, and Layer II is $\mathrm{Patch}_4$.

Lean: the statements of Layer I and Layer II are `Singularity.LocalUniformizationFour` and `Singularity.resolution_of_localUniformization_four` (the statements only, Section 2.3, Conjectures 2.3.1 and 2.3.2)

The arrow "$\mathrm{LU}_4$ and $\mathrm{Patch}_4$ give $\mathrm{Res}_4$" is not a theorem. It holds by the definition of $\mathrm{Patch}_4$. Conversely $\mathrm{Res}_n$ gives $\mathrm{LU}_n$: resolve a model, and the valuative criterion of properness gives a center on the resolution, which is a regular point. So a result on Layer I alone can end with $\mathrm{LU}_4$, and not with $\mathrm{Res}_4$. Each result toward the problem must name its layer.

The patching works on the Zariski-Riemann space $\operatorname{ZR}(F/k)$ of all valuation rings of $F$ that contain $k$ (Volume 3, Definition 1.5.1). This space is quasi-compact (Volume 3, Theorem 1.5.3, due to Zariski). So under $\mathrm{LU}_n$ a proper model has finitely many modifications such that each valuation has a regular center on one of them (Volume 3, Proposition 4.1.2). *Patching* is the step that joins these finitely many local solutions into one regular model. This is the second step of Zariski's method [Zar40, Zar44], as in Section 2.3.

The status of Layer II is this. Zariski did the patching in dimension at most 3 in characteristic 0 [Zar44]. Cutkosky proves a patching theorem for threefolds over an algebraically closed field [Cut09, Theorem 9.1], and [Cut09, Corollary 9.2] gives a nonsingular projective model. The patching theorem has no hypothesis on the characteristic. The hypothesis $p > 5$ of the resolution theorem [Cut09, Theorem 1.1] comes from the local step (Section 2.9). That proof uses embedded resolution of surfaces in a nonsingular threefold and principalization of ideals on a nonsingular threefold [Cut09, Theorems 1.2 and 1.3]. Cutkosky writes: "The major obstacle to extending the proof of Theorem 1.1 to higher dimensions is the extension of Theorems 1.2 and 1.3", and "The patching argument of Step 4 and the argument of step 5 also do not extend to higher dimensions" [Cut09]. Piltant gives an axiomatic form of Zariski's patching theorem for threefolds [Pil]. Temkin writes that "it is unknown if one can reduce global desingularization to local uniformization in higher dimensions" [Tem13, Section 1.2]. So $\mathrm{Patch}_n$ for $n \ge 4$ has no known proof by patching in any characteristic. In characteristic 0 the conclusion is true by the theorem of Hironaka, which does not use patching.

### The invariants of a valuation

**Definition 2.7.2 (the invariants).** Let $\nu$ be a valuation of a function field $F/k$ of transcendence degree $n$. The *rank* of $\nu$ is the rank of $\Gamma$ (Volume 3, Definition 1.2.1). The *rational rank* is $r = \dim_\mathbb{Q}(\Gamma \otimes \mathbb{Q})$. The *residue transcendence degree* is $d = \operatorname{trdeg}_k F\nu$. The *transcendence defect* is $s = n - r - d$.

This statement is not in Lean. Section 3.35 calls $s$ the defect number (Definition 3.35.1). It is not the defect of an extension of valued fields.

**Proposition 2.7.3 (Abhyankar inequality, Abhyankar [Abh56]).** In Definition 2.7.2 we have $r + d \le n$, so $s \ge 0$. The rank of $\nu$ is at most $r$.

Node: SG0000000Y · Lean: `Singularity.abhyankar_inequality`

The inequality is Volume 3, Theorem 2.1.5, and the bound on the rank is Volume 3, Proposition 1.2.5. The field form with its proof is in [ZS2, Chapter VI] and [Kuh-book]. The valuation is an *Abhyankar valuation* if $s = 0$. Then $\Gamma \cong \mathbb{Z}^r$ and $F\nu$ is finitely generated over $k$ (Volume 3, Theorem 2.2.2 and Corollary 2.2.4). The numbers $r$, $d$ and $s$ do not change under a finite extension of $F$ (Volume 3, Theorem 2.1.4, as in Section 3.35).

### The reductions

Each reduction below has one of three marks: a theorem of the literature, a reduction proved in this handbook, or a reduction only sketched here.

**Theorem 2.7.4 (reduction to rank one, Novacoski and Spivakovsky [NS14, Theorem 1.1]).** Let $\mathcal{M}$ be a class of Noetherian local rings that is closed under homomorphic images, finitely generated birational extensions and localizations. Assume that each valuation of rank one centered in a ring of $\mathcal{M}$ has local uniformization. Then each valuation centered in a ring of $\mathcal{M}$ has local uniformization.

This statement is not in Lean.

Mark: a theorem of the literature. Temkin proves the same reduction for a class of quasi-excellent schemes that is closed under modifications and closed immersions [Tem23, Theorem 2.3.1]. The hypothesis of rank one must hold on all rings of the class, so also on homomorphic images and localizations, which are local rings over fields that are not perfect. The papers make no statement on the dimension, and we do not use a form of Theorem 2.7.4 with a bound on the dimension. Volume 5, Section 5.1, discusses the reduction.

**Theorem 2.7.5 (rank at least 2, or $d \ge 1$, in transcendence degree 4).** Let $F/k$ be a function field of transcendence degree 4. Each valuation of $F/k$ of rank at least 2, and each valuation with $d \ge 1$, has local uniformization.

Lean: `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim_four` (rank at least 2) and `Singularity.T6RankReduction.localUniformizationInDim_four_iff` (the equivalence in Corollary 3.43.10), for $p$ prime, with local uniformization in transcendence degrees 2 and 3 as hypotheses (tamnd/singularity-lean#735). The case $d \ge 1$ is `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`.

Mark: a reduction proved in this handbook. It is Volume 9, Corollary 3.43.10, with Lemma 3.43.4 for $d \ge 1$ and Proposition 3.43.8 for rank at least 2. The proof is direct, for function fields, and it does not use Theorem 2.7.4. Its input is local uniformization in transcendence degree at most 3 over fields that are not perfect, such as $k(y)$ for a transcendental $y$. This input is Lemma 3.43.3, which rests on Cossart and Piltant [CP19, Theorem 1.1] (Theorem 2.1.4). So the open part of $\mathrm{LU}_4$ is rank one with $d = 0$. Then $F\nu = k$, because $F\nu$ is algebraic over $k$ and $k$ is algebraically closed. Temkin writes that "already uniformizability of valuations on fourfolds over a perfect fields is wide open" [Tem23, Remark 2.1.11].

**Theorem 2.7.6 (Abhyankar valuations, Knaf and Kuhlmann [KK05, Theorem 1.1]).** Each Abhyankar valuation of a function field $F/k$ has local uniformization.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar_holds` (the proof of the statement `Singularity.localUniformization_abhyankar`)

Mark: a theorem of the literature (Theorem 2.3.3). The theorem of [KK05] asks that $F\nu/k$ be separable. Here $k$ is perfect and $F\nu$ is finitely generated, so this holds. Cutkosky removes the condition [Cut20]. In Lean the theorem of [KK05] is proved in every characteristic, as `Singularity.localUniformization_abhyankar_holds` (tamnd/singularity-lean#2870). The step from it to the cell $(n, 0)$ over a perfect field is proved: `Singularity.isSeparablyGenerated_residueField_of_residueTrdeg_eq_zero` shows that the residue field is separably generated, and `Singularity.localUniformizationCellPerfect_abhyankar_of_localUniformization_abhyankar` gives the cell (tamnd/singularity-lean#738). Since tamnd/singularity-lean#2898 the cell form takes no hypothesis.

**Theorem 2.7.7 (the complete case, Knaf and Kuhlmann [KK09, Theorem 1.5]).** Let $\nu$ be a valuation of $F/k$. Assume that $F$ lies in the completion of a subfunction field $F_0$ on which $\nu$ is an Abhyankar valuation. Then $\nu$ has local uniformization.

This statement is not in Lean.

Mark: a theorem of the literature (Theorem 3.23.2). The theorem of [KK09] also asks that $\nu F_0$ be torsion free and $F_0\nu/k$ be separable. Both hold here, because $\nu$ is trivial on $k$ and $k$ is perfect. We say that $(F, \nu)$ is in the *complete case* if such an $F_0$ exists.

**Proposition 2.7.8 (the property M).** Let $\nu$ be a nontrivial valuation of $F/k$ with $F\nu = k$. Say that $\mathrm{M}(F)$ holds if there are $y_1, \dots, y_n \in F$ with $k(y) \subseteq F \subseteq k(y)^h$, where $k(y)^h$ is a henselization of $(k(y), \nu)$ inside a henselization of $F$.

1. If $\mathrm{M}(F)$ holds with $y$, and $(k(y), \nu)$ has local uniformization, then $(F, \nu)$ has local uniformization.
2. If $\nu$ has local uniformization, then $\mathrm{M}(F)$ holds [KK09, Theorem 1.6].

This statement is not in Lean.

*Proof.* 1. The field $F$ is finitely generated over $k(y)$ and algebraic over it, because $k(y)^h/k(y)$ is algebraic. So $F/k(y)$ is finite. The restriction of $\nu$ to $k(y)$ is not trivial, because $F/k(y)$ is algebraic. Volume 9, Theorem 3.23.11, gives the claim. 2. This is [KK09, Theorem 1.6], in the form of Theorem 3.35.2, item 5. $\square$

Mark: part 1 is a reduction proved in this handbook. Theorem 3.23.11 is a result of this project, and its proof is not yet in a journal. Part 2 is a theorem of the literature. The rational field $k(y)$ has the same invariants and the same value group as $F$ (Exercise 3). So the property M does not lower $r$, $d$ or $s$. It reduces a field to a rational function field with the same invariants and value group.

### The cells of dimension four

Let $F/k$ have transcendence degree $n$, and let $\nu$ have rank one with $F\nu = k$. Then $\Gamma \subseteq \mathbb{R}$, $d = 0$, $1 \le r \le n$ and $s = n - r$. A group $\Gamma \subseteq \mathbb{R}$ of rational rank $r$ is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$, because it is torsion free.

**Proposition 2.7.9 (the complete case and the distance).** Let $\nu$ be as above.

1. If $(F, \nu)$ is in the complete case, then $\Gamma \cong \mathbb{Z}^r$.
2. Assume $\Gamma \cong \mathbb{Z}^r$. Choose $x_1, \dots, x_r \in F$ whose values are a basis of $\Gamma$, and let $K_0 = k(x)$. Then $\nu$ is an Abhyankar valuation on $K_0$, and $F/K_0$ is immediate. If $(F, \nu)$ is not in the complete case, then some $y \in F$ has a finite distance $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$ to $K_0$.
3. If $r = 1$ and $\Gamma \cong \mathbb{Z}$, then $(F, \nu)$ is in the complete case.

Status: a result of this project. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new. Parts 1 and 3 are proved in Lean (tamnd/singularity-lean#716), part 3 over an algebraically closed field. Part 2 is not in Lean.

Lean: in `Singularity/Valuation/T6CompleteCase.lean`. Part 1 is `Singularity.IsCompleteCase.finite_free` and `Singularity.IsCompleteCase.exists_valueGroup_linearEquiv`, over each field $k$. Part 3 is `Singularity.T6CompleteCase.exists_denseSubfield_adjoin` and `Singularity.T6CompleteCase.isCompleteCase_of_rationalRank_eq_one_of_finite`, for $k$ algebraically closed. `Singularity.T6CompleteCase.isCompleteCase_iff_finite_of_rationalRank_eq_one` joins parts 1 and 3 for $r = 1$. Section 13.8 proves this statement again as Proposition 13.8.3 and gives the details.

*Proof.* 1. The completion of $(F_0, \nu)$ has the value group $\nu F_0$ [Kuh-book]. So $\nu F_0 \subseteq \Gamma \subseteq \nu F_0$. By Volume 3, Corollary 2.2.4, $\nu F_0$ is finitely generated, so $\Gamma \cong \mathbb{Z}^r$. 2. By Volume 3, Theorem 2.1.4, the $x_i$ are algebraically independent, so $\operatorname{trdeg} K_0 = r$. The value group of $K_0$ contains the basis of $\Gamma$, so it is $\Gamma$, and the residue field is $k$. So $\nu$ is an Abhyankar valuation on $K_0$, and $F/K_0$ is immediate. If $\Lambda(y) = \infty$, there are $a_j \in K_0$ with $\nu(y - a_j) \to \infty$, so $y$ lies in the completion of $K_0$. If this holds for each $y \in F$, then $F$ lies in the completion of $K_0$, and $(F, \nu)$ is in the complete case. 3. This is the proof of Proposition 3.35.3: for $\nu(t) = 1$, $F$ lies in the completion of $k(t)$. $\square$

So for $\Gamma \cong \mathbb{Z}^r$ the cell splits into the complete case and the case of a finite distance. For $\Gamma$ not finitely generated, Theorem 2.7.7 does not apply, by part 1. For $n = 4$, rank one and $d = 0$ the cells are these.

| $(r, s)$ | value group | status |
|---|---|---|
| $(4, 0)$ | $\mathbb{Z}^4$ | known: Theorem 2.7.6 [KK05, Theorem 1.1] |
| $(3, 1)$ | $\mathbb{Z}^3$, complete case | known: Theorem 2.7.7 [KK09, Theorem 1.5] |
| $(3, 1)$ | $\mathbb{Z}^3$, finite distance | proved over an algebraically closed field (Target T1): Theorem 4.1.1, with no outside reading; this is kernel K1, Conjecture 2.7.10 |
| $(3, 1)$ | not finitely generated | open: kernel K2, Conjecture 2.7.11 |
| $(2, 2)$ | $\mathbb{Z}^2$, complete case | known: Theorem 2.7.7 |
| $(2, 2)$ | $\mathbb{Z}^2$ with a finite distance, or not finitely generated | open: kernel K3, Conjecture 2.7.12 |
| $(1, 3)$ | $\mathbb{Z}$ | known: Proposition 2.7.9, part 3, with Theorem 2.7.7 |
| $(1, 3)$ | not discrete | open: kernel K3, Conjecture 2.7.12 |

Section 13.10 gives this table again, with the source of each row and a proof of Theorem 13.1.7 from the table. Section 13.11 states the open rows and the open steps around them precisely.

Chapter 14 (Target T0) assembles the cells, the kernels and the patching into $\mathrm{Res}(p, 4)$. Its main theorem, Theorem 14.1.3, gives $\mathrm{Res}(p, 4)$ from four open statements: kernels K2 and K3, the step $\mathrm{G}(p)$ from algebraically closed fields to each field, and the patching statement $\mathrm{P}(p)$, which is Conjecture 2.7.13.

The cell $(4, 0)$ has only the group $\mathbb{Z}^4$, by Volume 3, Corollary 2.2.4. For $r = 1$ a finitely generated group is $\mathbb{Z}$, and Proposition 2.7.9, part 3, leaves no case of a finite distance.

The same table for $n = 2$ and $n = 3$ is a test bed. There each cell is known: by Abhyankar for $n = 2$ (Volume 3, Theorem 4.1.4) and by Cossart and Piltant for $n = 3$ (Volume 3, Theorem 4.1.5; Theorem 2.1.5). We use these cells only as tests. A method for a kernel in dimension 4 that works in each dimension must also give the cell of the same shape in dimension 2 or 3, where the answer is known.

| $n$ | $(r, s)$ | value group | shape in dimension 4 | status |
|---|---|---|---|---|
| 2 | $(1, 1)$ | $\mathbb{Z}$ | complete case | known |
| 2 | $(1, 1)$ | not discrete | K2 ($r = n - 1$, not finitely generated) | known |
| 3 | $(2, 1)$ | $\mathbb{Z}^2$, complete case | complete case | known |
| 3 | $(2, 1)$ | $\mathbb{Z}^2$, finite distance | K1 | known |
| 3 | $(2, 1)$ | not finitely generated | K2 | known |
| 3 | $(1, 2)$ | $\mathbb{Z}$ | complete case | known |
| 3 | $(1, 2)$ | not discrete | K3 | known |

### The kernels and the patching statement

In Conjectures 2.7.10 to 2.7.12, $F/k$ is a function field of transcendence degree 4 and $\nu$ is a valuation of $F/k$ of rank one with $F\nu = k$. Each kernel is a case of Conjecture 2.3.1.

**Conjecture 2.7.10 (kernel K1).** Assume that $\Gamma \cong \mathbb{Z}^3$ and that $(F, \nu)$ is not in the complete case. Then $\nu$ has local uniformization.

Status: proved over an algebraically closed field (Target T1). It is the case $n = 4$ of Theorem 4.1.1, a result of this project with a written proof in Chapter 4. Its Lean form is proved as `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. The form for the cell $(3, 1)$ with a finitely generated value group is `Singularity.T6DefectOneCell.hasLocalUniformization_defectOne_of_finite`, proved for each prime $p$ (tamnd/singularity-lean#810). The written proof is not in a journal, and an outside expert has not read it or the Lean proof. The statement keeps the name Conjecture 2.7.10 until an outside reading. Chapter 13 uses it as Theorem 4.1.1.

By Proposition 2.7.8, K1 splits into the property M for these fields and local uniformization of rational function fields $k(y)$ with the same invariants and value group. Sections 3.50 to 3.54 work with valuations of this type, with the base $K_0 = k(x_1, x_2, x_3)$ of Proposition 2.7.9. Section 3.50 states the property M as a good ring (Proposition 3.50.7), keeps a good ring under several kinds of steps (Lemmas 3.50.8 and 3.50.10, Corollary 3.50.11), and leaves the Artin-Schreier defect step (Problem 3.50.20) and the immediate purely inseparable step open. Sections 3.52, 3.53 and 3.54 treat cases of the Artin-Schreier defect step (Theorem 3.52.13, Corollary 3.53.13, Corollary 3.54.17), and Problem 3.50.20 stays open. Section 3.51 is on another question, the rises of Remark 3.30.21. Volume 5, Sections 4.5, 4.7 and 4.8, treat some fields of the cell $(3, 1)$ that are given by one equation (Section 3.35). These are partial results toward K1. Sections 3.50 to 3.54 give no result toward K2, K3 or the patching statement.

**Conjecture 2.7.11 (kernel K2).** Assume that $r = 3$ and that $\Gamma$ is not finitely generated. Then $\nu$ has local uniformization.

Status: open. Over an algebraically closed field, Theorem 5.1.1 proves the tame part and Theorem 7.14.1 proves the wild part (Proposition 13.9.9). They are results of this project that no outside expert has read, so under the policy of Theorem 13.9.7 they do not yet close K2.

Lean: the statement `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`, a definition of type `Prop`. The theorem `Singularity.T6DefectOneCell.localUniformizationDefectOneNotFinitelyGenerated_of_wild` is proved: for a prime $p$, Target T3 (`Singularity.LocalUniformizationWildCorankOne p 3`) gives K2, because the Lean form of Target T2 is proved (tamnd/singularity-lean#810). Lean proves Target T3 (`Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065), so the Lean form of K2 follows from proved theorems. The theorem `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` gives this proof under its own name, for each prime $p$ and each $r$ (tamnd/singularity-lean#1094). On paper Theorem 7.14.1 proves Target T3, as a result of this project with no outside reading. So, under the policy of Theorem 13.9.7, K2 stays open.

The test beds of K2 are the cell $(1, 1)$ of surfaces with a value group that is not discrete, and the cell $(2, 1)$ of threefolds with a group that is not finitely generated.

**Conjecture 2.7.12 (kernel K3).** Assume that $r \le 2$ and that $(F, \nu)$ is not in the complete case. Then $\nu$ has local uniformization.

Status: open.

Lean: the statement `Singularity.LocalUniformizationNotCompleteCell p r s` with $r + s = 4$ and $r \le 2$, a definition of type `Prop` with no proof.

The first case with a finitely generated group is $\Gamma \cong \mathbb{Z}^2$. Section 3.23 proves the cases where a projection has the ball property at each step (Theorem 3.23.15 and Corollary 3.23.16). These are partial results, and they do not cover the cell. The test bed is the cell $(1, 2)$ of threefolds with a value group that is not discrete.

**Conjecture 2.7.13 (patching in dimension 4).** This is $\mathrm{Patch}_4$ in the form of Conjecture 2.3.2: let $X$ be a variety of dimension 4 over a field of characteristic $p$; if each valuation of the function field of each irreducible component of $X$ has local uniformization, then $X$ has a resolution.

Node: SG0000001J · Lean: `Singularity.resolution_of_localUniformization_four` (the statement only)

Status: open for each prime $p$. The text does not say which form of local uniformization a proof would need, for example an embedded form.

**Proposition 2.7.14 (the kernels give Layer I).** Assume Conjectures 2.7.10, 2.7.11 and 2.7.12. Then each valuation of each function field $F/k$ of transcendence degree 4 has local uniformization.

Status: a result of this project. The proof is new, and it is not yet in a journal. It is bookkeeping of the cited results.

Lean: the form with Conjecture 2.7.10 replaced by Target T1 is `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable`, proved with the structure `Singularity.T6CellTableFour` as its hypothesis (tamnd/singularity-lean#808). Its fields are the cited theorems of Lipman, of Cossart and Piltant and [KK09], and the open Conjectures 2.7.11 and 2.7.12. So Lean does not prove Layer I.

*Proof.* The trivial valuation has its center at the generic point, which is regular. By Theorem 2.7.5 we can assume that $\nu$ has rank one and $d = 0$, so $F\nu = k$ and $1 \le r \le 4$. The table lists each case for each $r$: the group is $\mathbb{Z}^r$ or not finitely generated, and for $\mathbb{Z}^r$ the field is in the complete case or not. The known cases are Theorems 2.7.6 and 2.7.7 with Proposition 2.7.9, and the other cases are the three conjectures. $\square$

Proposition 2.7.14 does not make the problem smaller. The kernels K2 and K3 are open, and $\mathrm{Res}_4$ needs Conjecture 2.7.13 in addition. Kernel K1 is Theorem 4.1.1 over an algebraically closed field, with no outside reading. So the hypothesis of Proposition 2.7.14 reduces to Conjectures 2.7.11 and 2.7.12. Chapter 13 states this form as Theorem 13.1.7. Section 13.4 writes the case $d \ge 1$ of Theorem 2.7.5 in full (arrow (b), the change of the ground field), and Section 13.5 writes the case of rank at least 2 (arrow (a)). Lean proves both cases (tamnd/singularity-lean#735). The proposition is for an algebraically closed field. The text does not prove that the case of a perfect field reduces to it.

### The second decomposition

A second split of Layer I does not use the cells. It follows a purely inseparable tower.

**Theorem 2.7.15 (Temkin [Tem13, Theorem 1.3.2]).** Let $\nu$ be a valuation of a function field $F/k$, and let $S \subseteq \mathcal{O}_\nu$ be finite. There is a finite purely inseparable extension $F'$ of $F$ such that the extension of $\nu$ to $F'$ has a regular center on an affine model that contains $S$.

Node: SG0000001G · Lean: `Singularity.localUniformization_inseparable` (the statement only)

Mark: a theorem of the literature. It is Volume 5, Theorem 4.1.1, and Theorem 2.3.4.

**Theorem 2.7.16 (the step $z^p = a$, Volume 5, Theorem 4.3.2).** Assume that the step of degree $p$ holds in transcendence degree $n$ over $k$ (Volume 5, Definition 4.3.1). Then $\mathrm{LU}_n$ holds.

Lean: `Singularity.hasLocalUniformization_of_regularCenterInseparableStep`

Mark: a reduction proved in this handbook, with a Lean proof. The proof is a Frobenius descent from Theorem 2.7.15, which the handbook cites and which is a hypothesis in Lean. In local terms one step is the hypersurface $z^p = a$ over a regular local ring of dimension $n$ along $\nu$. Over a valuation of rank one with a perfect residue field, one step has two cases (Volume 5, Theorem 4.6.6 and Corollary 4.6.7). If $\nu(a - h^p)$ has a largest value, the step is ramified of index $p$. If not, the step is immediate, and over the henselization it has the defect $p$. Volume 5, Section 4.4, gives a criterion for one step: the step holds if foliated log monomialization holds (Theorem 4.4.11 and Corollary 4.4.12), and a principal log Jacobian ideal on a regular model gives the needed form (Corollary 4.4.17). The existence of such models along each valuation is open for $n \ge 4$ (Volume 5, Section 4.4).

**Remark 2.7.17 (how the two decompositions meet).** Let $\nu$ be in the cell of K1, so $\Gamma \cong \mathbb{Z}^3$, $F\nu = k$ and $s = 1$. Each field $M$ of the tower in the proof of Theorem 2.7.16 lies in $F$, and $F/M$ is finite. So $M$ has the same $r$, $d$ and $s$, its residue field is $k$, and its value group has finite index in $\Gamma$, so it is again isomorphic to $\mathbb{Z}^3$. In the ramified case of one step, with $g = a - h^p$, Lemma 3.50.10 keeps a good ring if the field below the step has one. In the immediate case the step is the immediate purely inseparable step that Section 3.50 leaves open. So the defect is the common obstruction: it is the Artin-Schreier defect step and the purely inseparable defect step in the first decomposition, and the immediate case of one step in the second. This remark is a sketch. The text does not prove that the complete case is kept along the tower, and it does not prove that a solution in one decomposition gives a solution in the other.

### Texts that claim a full proof

Some texts claim a proof of resolution of singularities in positive characteristic in each dimension. Hironaka posted a manuscript dated 23 March 2017 [Hir17], which is not on arXiv and has no journal version. Yi Hu posted arXiv:2203.03842 (2022), arXiv:2507.21400 (2025, with a weaker statement), and arXiv:2608.10272 and arXiv:2609.24047 (2026). Chenxiao Tian posted arXiv:2608.20066 (2026, 798 pages). We know of no refereed publication and no independent account that confirms one of these proofs. The handbook does not use these texts, and it makes no claim on whether they are right.

### Exercises

The exercises check the bookkeeping of the cells. They do not touch the kernels.

1. Let $\nu$ be an Abhyankar valuation of $F/k$. Use Volume 3, Theorem 2.2.2, to show that $\Gamma \cong \mathbb{Z}^r$ and that $F\nu$ is finitely generated over $k$. Deduce that the cell $(4, 0)$ has one value group.
2. Let $\Gamma \subseteq \mathbb{R}$ be a subgroup of rational rank $r$. Show that $\Gamma$ is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$. Give a subgroup of rational rank 1 that is not discrete, and a subgroup of rational rank 3 that is not finitely generated.
3. In Proposition 2.7.8, show that $F/k(y)$ is immediate. Deduce that $k(y)$ and $F$ have the same $r$, $d$, $s$ and value group.
4. Let $\nu$ have $\Gamma = \mathbb{Z}$ and $F\nu = k$, and let $\nu(t) = 1$. Show that each $\phi \in F$ is a limit of Laurent polynomials in $t$ over $k$. Deduce Proposition 2.7.9, part 3, and compare with Proposition 3.35.3.
5. Let $(L, \nu)$ have rank one and residue field $k$, and let $a \in L \setminus L^p$. Assume that $\nu(a - h^p) = p\gamma$ for some $h \in L$ and $\gamma \in \Gamma$. Find $h' \in L$ with $\nu(a - h'^p) > \nu(a - h^p)$. Compare with Volume 5, Lemma 4.6.3.

### What this section does not prove

This section does not prove local uniformization or resolution of singularities in positive characteristic and dimension 4 or more. It does not prove Conjectures 2.7.10 to 2.7.13. Conjecture 2.7.10 is the case $n = 4$ of Theorem 4.1.1 (Chapter 4), not a result of this section. It does not prove a new case of a cell of dimension 4. It does not prove the reduction from a perfect field to an algebraically closed field. It does not prove a form of Theorem 2.7.4 with a bound on the dimension. Remark 2.7.17 is a sketch.

### Status

This section is a survey with two small statements. Theorems 2.7.4, 2.7.6, 2.7.7 and 2.7.15 and part 2 of Proposition 2.7.8 are cited from the literature. Proposition 2.7.3 and Theorems 2.7.5 and 2.7.16 are proved in Volumes 3, 5 and 9. Part 1 of Proposition 2.7.8 rests on Theorem 3.23.11. Propositions 2.7.9 and 2.7.14 are elementary and proved here. Parts 1 and 3 of Proposition 2.7.9 are proved in Lean (tamnd/singularity-lean#716), and so is Theorem 2.7.5, with the cited theorems in transcendence degrees 2 and 3 as hypotheses (tamnd/singularity-lean#735). Conjectures 2.7.11 to 2.7.13 are open. Conjecture 2.7.10 is proved over an algebraically closed field by Theorem 4.1.1 (Target T1), with no outside reading.

### Notes and references

The first decomposition follows the type of the valuation, as in Sections 3.35 and 3.43. The second follows Temkin [Tem13] and Volume 5, Chapter 4. Section 2.6 is the survey of henselian rationality, which bears on K1.

- [Zar40, Zar44] O. Zariski, Ann. of Math. 41 (1940) and 45 (1944). Local uniformization in characteristic 0 and the patching in dimension at most 3.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv math/0606530. Used: Theorems 1.2, 1.3 and 9.1, Corollary 9.2, and the two quoted sentences.
- [Pil] O. Piltant, An axiomatic version of Zariski's patching theorem, RACSAM 107 (2013). Cited for the axiomatic patching of threefolds.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 1.3.2 and Section 1.2.
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160. Used: Theorem 2.3.1.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used: Theorem 1.1.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005), arXiv math/0304159. Used: Theorem 1.1.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorems 1.5 and 1.6.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), arXiv 2003.06374.
- [CP08, CP09, CP19] V. Cossart and O. Piltant, resolution of threefolds in positive characteristic, J. Algebra 320 (2008) and 321 (2009), and arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used: [CP19, Theorem 1.1].
- [Abh56] S. S. Abhyankar, Amer. J. Math. 78 (1956). The inequality.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II, Chapter VI. [Kuh-book] F.-V. Kuhlmann, Valuation theory, book in preparation.
- [Hir17] H. Hironaka, Resolution of singularities in positive characteristics, manuscript dated 23 March 2017.
