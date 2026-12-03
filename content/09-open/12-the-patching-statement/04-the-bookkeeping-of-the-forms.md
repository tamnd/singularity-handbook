---
title: The bookkeeping of the forms
nodes: [SG0000001J, SG0000001P]
sources: [Har, Mat, Stacks, Tem13, Tem23, CM17, NS14, CP19, Cut09, Hir64, Zar44]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The bookkeeping of the forms

Target T8 has several forms. Section 2.9 states two forms of the patching statement and a problem on two models, and Section 12.1 states the global form $\mathrm{Patch}_n(k)$ (Definition 12.1.2). This section proves how these statements depend on each other. It proves Propositions 2.9.10 and 2.9.11 of Section 2.9 in each dimension $n$, with each step written out. It proves that Form 1 of the patching statement gives Form 2. It explains why everything holds in characteristic 0, and why this gives no proof by patching. It ends with the reductions of Section 2.7 that change the hypothesis of Target T8.

The results of this section are elementary. They are bookkeeping, and none of them makes the open problem smaller. The main lesson is Corollary 12.4.5: once local uniformization is known in dimension $n$, the problem on two models in dimension $n$ is exactly as hard as resolution in dimension $n$. For $n = 4$ this extends Proposition 12.1.6. So a proof of Target T8 must contain a proof of something as strong as resolution of fourfolds, under the hypothesis of local uniformization.

### What we use

We use the setting of Section 12.1 and the results of Sections 12.2 and 12.3. Models, birational morphisms and centers are those of Definitions 12.2.1 and 12.2.2. A center is unique (Proposition 12.2.5). A birational morphism maps centers to centers, a proper birational morphism $X' \to X$ gives $\operatorname{ZR}_{X'} = \operatorname{ZR}_X$, and each valuation has a center on a model that is proper over $k$ (Proposition 12.2.8). Each point $y$ of a model $Y$ is the center of some valuation of $F/k$, namely of a valuation ring of $F$ that dominates $\mathcal{O}_{Y,y}$ (Volume 3, Theorem 1.3.2). The join of two models over a third model is a model with birational projections, and a projection is proper if the other model is proper over the base (Definition 12.2.18 and Proposition 12.2.19). The regular locus is open (Theorem 12.3.6). The forms of local uniformization are those of Definition 12.1.3: the plain form is part 1, and the embedded form is part 5. An integral variety $X$ over $k$ is a model of its function field $k(X)$, and its dimension is the transcendence degree of $k(X)$ over $k$ [Har, Chapter I, Theorem 1.8A, and Chapter II, Exercise 3.20].

### The statements

We keep the statements $\mathrm{LU}_n(k)$, $\mathrm{Res}_n(k)$ and $\mathrm{Patch}_n(k)$ of Definition 12.1.2. The statement $\mathrm{Patch}_n(k)$ is the *global form* of the patching statement. We add the problem on two models and the two forms of the patching statement for one variety at a time.

**Definition 12.4.1 (regular modifications and the problem on two models).** Let $k$ be a field and let $n \ge 1$. A *regular modification* of an integral variety $X$ over $k$ is a proper birational morphism $X' \to X$, where $X'$ is a model of $k(X)/k$ and $X'$ is regular.

1. $\mathrm{E}_n(k)$, the problem on two models: let $S$ be an integral variety of dimension $n$ over $k$, and let $X_1 \to S$ and $X_2 \to S$ be proper birational morphisms of models. Then there are a model $Y$, a proper birational morphism $Y \to S$, and morphisms $\pi_i \colon Y \to X_i$ over $S$, such that $$\pi_1^{-1}(\operatorname{Reg} X_1) \cup \pi_2^{-1}(\operatorname{Reg} X_2) \subseteq \operatorname{Reg} Y.$$
2. $\mathrm{Patch}^1_n(k)$, Form 1: let $X$ be an integral variety of dimension $n$ over $k$, and assume that each valuation of $k(X)/k$ with a center on $X$ has local uniformization (Definition 12.1.3, part 1). Then $X$ has a regular modification.
3. $\mathrm{Patch}^2_n(k)$, Form 2: the same as Form 1, with the embedded form of local uniformization (Definition 12.1.3, part 5) in the hypothesis.

Lean: for $n = 4$, parts 1 to 3 are `Singularity.T8Statements.TwoModelsFour`, `Singularity.T8Statements.PatchFour` and `Singularity.T8Statements.PatchFourEmbedded`, in the file `Singularity/Valuation/T8Statements.lean`, with the Zariski models of Definition 12.2.14 in place of varieties. They are stated and open. The global form of Section 2.7, Conjecture 2.7.13, is `Singularity.resolution_of_localUniformization_four` (the statement only).

For $n = 4$ and a field $k$ of characteristic $p > 0$, Form 1 is Conjecture 2.9.7, which is Target T8 (Conjecture 12.1.1) for all integral varieties of dimension 4 over $k$. Form 2 is Conjecture 2.9.8. The problem on two models is Conjecture 2.9.9. The global form $\mathrm{Patch}_4(k)$ is Layer II of Definition 12.1.2. Each of them is open for each prime $p$.

The two models $X_1$ and $X_2$ in part 1 may both be singular. The condition asks for a model $Y$ that is regular at each point whose image in $X_1$ is regular, and at each point whose image in $X_2$ is regular. It does not ask that $Y$ be regular. Example 12.2.22 and Example 12.5.10 show that the join of $X_1$ and $X_2$ need not have this property.

**Remark 12.4.2 (a regular source is enough).** Definition 12.1.2, part 2, like Definition 2.7.1, asks for a proper birational morphism $X' \to X$ with $X'$ regular, and it does not say that $X'$ is integral. This makes no difference. A regular Noetherian scheme has local rings that are domains (Theorem 1.3.2 of Section 1.3, not the theorem of Chevalley in Volume 3), so two of its irreducible components never meet, and each connected component is integral, open and closed. Let $f \colon X' \to X$ be proper, with $X'$ regular, and assume that $f$ is an isomorphism over a dense open set $V \subseteq X$. Let $X'_0$ be the connected component of $X'$ that contains the point over the generic point of $X$. The inclusion $X'_0 \to X'$ is a closed immersion, so $X'_0 \to X$ is proper, and it is birational. So $X'_0 \to X$ is a regular modification. In particular, $\mathrm{Res}_n(k)$ holds if and only if each integral variety of dimension $n$ over $k$ has a regular modification. On the other hand, a regular modification is weaker than a resolution in the sense of Volume 0, Definition 2.1.5. A resolution must be an isomorphism over $\operatorname{Reg}(X)$, and a regular modification need not be. Target T8 and all the forms of Definition 12.4.1 ask only for a regular modification.

### Compactness and the problem on two models give Form 1

We now prove Proposition 2.9.10 in each dimension. The first step is the compactness theorem, Theorem 12.3.9, part 1. Its proof does not use the dimension.

**Theorem 12.4.3 (compactness and $\mathrm{E}_n$ give Form 1).** Let $k$ be a field and let $n \ge 1$. Assume $\mathrm{E}_n(k)$. Let $X$ be an integral variety of dimension $n$ over $k$ such that each valuation of $k(X)/k$ with a center on $X$ has local uniformization. Then $X$ has a regular modification. So $\mathrm{E}_n(k)$ gives $\mathrm{Patch}^1_n(k)$. For $n = 4$, Conjecture 2.9.9 gives Conjecture 2.9.7.

Lean: for the models of Zariski, `Singularity.T8Bookkeeping.exists_isRegularModel_of_twoModels` proves the statement for one model $X$ in each dimension, with $\mathrm{E}_n$ over $X$ as a hypothesis. For $n = 4$ the last claim is `Singularity.T8Bookkeeping.patchFour_of_twoModelsFour` (box C3 of tamnd/singularity-lean#686). Both are proved. The Lean proof uses Theorem 12.3.9, part 1, in the form of box C1.

Status: this is Proposition 2.9.10, in each dimension. It is a result of this project, it is elementary, and we do not claim that it is new. The hypothesis $\mathrm{E}_n(k)$ is open for $n = 4$ and each field of characteristic $p$.

*Proof.* Write $F = k(X)$.

Step 1: the finite list. Theorem 12.3.9, part 1, gives models $X_1, \dots, X_m$, projective birational morphisms $X_i \to X$ and open sets $U_i \subseteq \operatorname{Reg}(X_i)$ such that each $\nu \in \operatorname{ZR}_X$ has its center on some $X_i$ in $U_i$. We have $m \ge 1$, because the trivial valuation $\mathcal{O}_\nu = F$ lies in $\operatorname{ZR}_X$. A projective morphism is proper [Har, Chapter II, Theorem 4.9].

Step 2: the tower. Put $Y_1 = X_1$. Let $2 \le j \le m$, and assume that $Y_{j-1}$ is a model with a proper birational morphism $Y_{j-1} \to X$. We apply $\mathrm{E}_n(k)$ with $S = X$ to the two models $Y_{j-1}$ and $X_j$. It gives a model $Y_j$, a proper birational morphism $Y_j \to X$, and morphisms $\alpha_j \colon Y_j \to Y_{j-1}$ and $\beta_j \colon Y_j \to X_j$ over $X$ with $$\alpha_j^{-1}(\operatorname{Reg} Y_{j-1}) \cup \beta_j^{-1}(\operatorname{Reg} X_j) \subseteq \operatorname{Reg} Y_j.$$ The morphisms $\alpha_j$ and $\beta_j$ are birational. Indeed, $Y_{j-1} \to X$ is an isomorphism over a dense open subset of $X$, so the only point of $Y_{j-1}$ over the generic point of $X$ is the generic point of $Y_{j-1}$. The morphism $\alpha_j$ maps the generic point of $Y_j$ over the generic point of $X$, so it maps it to the generic point of $Y_{j-1}$. The field maps $F \to F \to F$ of $X$, $Y_{j-1}$ and $Y_j$ compose to the identity, and the first one is the identity, so the second is the identity too. The same holds for $\beta_j$.

Step 3: centers go to centers. Let $\nu \in \operatorname{ZR}_X$. By Proposition 12.2.8, part 3, $\nu$ has a center on each $Y_j$ and on each $X_i$. Let $y$ be its center on $Y_j$. By Proposition 12.2.8, part 2, $\alpha_j(y)$ is the center of $\nu$ on $Y_{j-1}$, and $\beta_j(y)$ is the center of $\nu$ on $X_j$.

Step 4: the induction. We show by induction on $j$ this claim: if $\nu \in \operatorname{ZR}_X$ and the center of $\nu$ on $X_i$ lies in $\operatorname{Reg}(X_i)$ for some $i \le j$, then the center of $\nu$ on $Y_j$ is a regular point. For $j = 1$ we have $i = 1$ and $Y_1 = X_1$. Let $j \ge 2$, and let $y$ be the center of $\nu$ on $Y_j$. If $i = j$, then $\beta_j(y)$ is the center on $X_j$, so it lies in $\operatorname{Reg}(X_j)$, and $y \in \beta_j^{-1}(\operatorname{Reg} X_j) \subseteq \operatorname{Reg}(Y_j)$. If $i < j$, then the induction hypothesis says that the center $\alpha_j(y)$ of $\nu$ on $Y_{j-1}$ is regular, and $y \in \alpha_j^{-1}(\operatorname{Reg} Y_{j-1}) \subseteq \operatorname{Reg}(Y_j)$.

Step 5: each point of $Y_m$ is regular. Let $y \in Y_m$. By Volume 3, Theorem 1.3.2, some valuation $\nu$ of $F/k$ has the center $y$ on $Y_m$. By Proposition 12.2.8, part 2, applied to $Y_m \to X$, the valuation $\nu$ lies in $\operatorname{ZR}_X$. By Step 1 its center on some $X_i$ lies in $U_i \subseteq \operatorname{Reg}(X_i)$. By Step 4 with $j = m$, the point $y$ is regular. So $Y_m$ is regular, and $Y_m \to X$ is a regular modification. $\square$

The proof uses the dimension only through $\mathrm{E}_n(k)$, which it applies $m - 1$ times. Theorem 12.3.9 and the results of Section 12.2 hold in each dimension. The proof never looks at the singular points of $X$. It only moves regular points along the tower: Step 4 says that a point of $Y_j$ is regular as soon as its image in one of $X_1, \dots, X_j$ is regular. The tower is the tower of Step 3 of the proof of Proposition 12.1.7, with $\mathrm{E}_n(k)$ in place of $\mathrm{Fund}_4$.

### The problem on two models is as hard as resolution

By Lemma 12.1.4, part 4, $\mathrm{Res}_n(k)$ gives $\mathrm{LU}_n(k)$ for each field $k$ and each $n \ge 1$. The next theorem adds the problem on two models.

**Theorem 12.4.4 ($\mathrm{Res}_n$ gives $\mathrm{E}_n$).** Let $k$ be a field and let $n \ge 1$. If $\mathrm{Res}_n(k)$ holds, then $\mathrm{E}_n(k)$ holds. If $\mathrm{LU}_n(k)$ holds, then $\mathrm{E}_n(k)$ is equivalent to $\mathrm{Res}_n(k)$.

Lean: for $n = 4$, for the models of Zariski, and for all fields of characteristic $p$ at once (box C4 of tamnd/singularity-lean#686). Resolution of models is `Singularity.T8Bookkeeping.ModelResolutionFour`. The first claim is `Singularity.T8Bookkeeping.twoModelsFour_of_modelResolutionFour`, and the second claim is `Singularity.T8Bookkeeping.modelResolutionFour_iff_twoModelsFour`. Both are proved. The proof of the first claim uses the join of box B4.

Status: this is Proposition 2.9.11, in each dimension. It is a result of this project, it is elementary, and we do not claim that it is new.

*Proof.* Assume $\mathrm{Res}_n(k)$. Let $S$, $X_1$ and $X_2$ be as in Definition 12.4.1, part 1, and let $\Gamma$ be the join of $X_1$ and $X_2$ over $S$ (Definition 12.2.18). By Proposition 12.2.19, parts 1 and 3, $\Gamma$ is a model of $k(S)$, and the projections $p_i \colon \Gamma \to X_i$ are proper and birational. So $\Gamma \to S$, which is the composite of $p_1$ with $X_1 \to S$, is proper and birational. The function field of $\Gamma$ has transcendence degree $n$ over $k$, so $\Gamma$ is an integral variety of dimension $n$. Let $Y \to \Gamma$ be a regular modification (Remark 12.4.2), and let $\pi_i$ be its composite with $p_i$. Then $Y \to S$ is proper and birational, and $\operatorname{Reg} Y = Y$, so the inclusion of Definition 12.4.1, part 1, holds.

Now assume $\mathrm{LU}_n(k)$ and $\mathrm{E}_n(k)$. Let $X$ be an integral variety of dimension $n$ over $k$. Each valuation of $k(X)/k$ has local uniformization. So Theorem 12.4.3 gives a regular modification of $X$. This proves $\mathrm{Res}_n(k)$. $\square$

**Corollary 12.4.5 (the bookkeeping in one place).** Let $k$ be a field and let $n \ge 1$.

1. $\mathrm{Res}_n(k)$ holds if and only if both $\mathrm{LU}_n(k)$ and $\mathrm{E}_n(k)$ hold.
2. $\mathrm{E}_n(k)$ gives $\mathrm{Patch}^1_n(k)$. $\mathrm{Patch}^1_n(k)$ gives $\mathrm{Patch}^2_n(k)$ and $\mathrm{Patch}_n(k)$.
3. If $\mathrm{LU}_n(k)$ holds, then $\mathrm{Res}_n(k)$, $\mathrm{E}_n(k)$, $\mathrm{Patch}^1_n(k)$ and $\mathrm{Patch}_n(k)$ are equivalent.

Lean: this statement is not in Lean.

*Proof.* Part 1. If $\mathrm{Res}_n(k)$ holds, then Lemma 12.1.4, part 4, and Theorem 12.4.4 give $\mathrm{LU}_n(k)$ and $\mathrm{E}_n(k)$. Conversely, Theorem 12.4.4 gives $\mathrm{Res}_n(k)$ from $\mathrm{LU}_n(k)$ and $\mathrm{E}_n(k)$.

Part 2. The first claim is Theorem 12.4.3. The claim on Form 2 is Proposition 12.4.7 below. The claim on the global form is the proof of Proposition 12.1.6, part 2, with $n$ in place of 4: under $\mathrm{LU}_n(k)$, each integral variety of dimension $n$ over $k$ satisfies the hypothesis of Form 1, so it has a regular modification.

Part 3. Assume $\mathrm{LU}_n(k)$. Then $\mathrm{Res}_n(k)$ gives $\mathrm{E}_n(k)$ by Theorem 12.4.4, $\mathrm{E}_n(k)$ gives $\mathrm{Patch}^1_n(k)$ by Theorem 12.4.3, and $\mathrm{Patch}^1_n(k)$ gives $\mathrm{Patch}_n(k)$ by part 2. Finally $\mathrm{Patch}_n(k)$ and $\mathrm{LU}_n(k)$ give $\mathrm{Res}_n(k)$ by Definition 12.1.2, part 3. $\square$

For $n = 4$ and a field of characteristic $p$, part 3 is Proposition 12.1.6, part 3, together with the global form. It says this. If someone proves local uniformization in transcendence degree 4, then Target T8, the problem on two models and resolution of fourfolds become one problem. A proof of Target T8 by patching would then be a proof of resolution of fourfolds. This is why we call the results of this section bookkeeping: they do not make the open problem smaller.

**Example 12.4.6 (dimension 1).** Let $n = 1$. Let $X$ be an integral variety of dimension 1 over $k$, and let $X' \to X$ be its normalization. It is finite and birational, so it is proper, and $X'$ is normal of dimension 1, so its local rings at closed points are Noetherian normal local domains of dimension 1, which are discrete valuation rings [Stacks, Tag 00PD]. So $X'$ is regular, and $\mathrm{Res}_1(k)$ holds for each field $k$. This is Exercise 1 of Section 12.1. By Corollary 12.4.5, part 1, the statements $\mathrm{LU}_1(k)$ and $\mathrm{E}_1(k)$ hold. Here is the model $Y$ of $\mathrm{E}_1(k)$ in concrete terms. Let $X_1, X_2 \to S$ be proper birational morphisms of curves. Their join $\Gamma$ is a curve, and $Y$ is the normalization of $\Gamma$. In dimension 1 the model $Y$ is also the normalization of $X_1$ and of $X_2$, because a proper birational morphism of regular curves is an isomorphism (Exercise 1 below). So in dimension 1 the problem on two models has nothing to glue.

### Form 1 gives Form 2

Lemma 12.1.4, part 1, says that the embedded form of local uniformization implies the plain form. Its proof uses the embedded form only with $q = 1$ and $f_1 = 1$. With one element the divisibility condition is empty, so the same proof shows that the weak embedded form implies the plain form.

**Proposition 12.4.7 (Form 1 gives Form 2).** For each field $k$ and each $n \ge 1$, $\mathrm{Patch}^1_n(k)$ gives $\mathrm{Patch}^2_n(k)$. For $n = 4$, Conjecture 2.9.7 gives Conjecture 2.9.8.

Lean: for $n = 4$ this is `Singularity.T8Statements.patchFourEmbedded_of_patchFour`, and it is proved.

*Proof.* Let $X$ satisfy the hypothesis of Form 2. Each valuation of $k(X)/k$ with a center on $X$ has the embedded form, so it has the plain form by Lemma 12.1.4, part 1. So $X$ satisfies the hypothesis of Form 1, and Form 1 gives a regular modification of $X$. $\square$

**Remark 12.4.8 (the converse is not known).** The proof of Proposition 12.4.7 uses only that the embedded hypothesis is stronger than the plain one. So Form 2 is the weaker conjecture. To deduce Form 1 from Form 2, one would need that the plain form gives the embedded form, for the valuations of function fields of transcendence degree 4 with a center on $X$. We do not know a proof of this, and this handbook does not use it. The equivalence of the weak and the strong embedded forms that Novacoski and Spivakovsky report (see the text after Lemma 12.1.4) does not give this step. The reason to state Form 2 at all is Theorem 12.3.9, part 2: with the embedded form, the finite list of local solutions can be chosen such that a given ideal becomes invertible on each $U_i$. The proofs of patching in dimension 3 [Cut09], [CP19] use this kind of control.

### Characteristic zero

**Theorem 12.4.9 (characteristic 0).** Let $k$ be a field of characteristic 0 and let $n \ge 1$. Then $\mathrm{Res}_n(k)$, $\mathrm{LU}_n(k)$ and $\mathrm{E}_n(k)$ hold, and the conclusions of $\mathrm{Patch}^1_n(k)$, $\mathrm{Patch}^2_n(k)$ and $\mathrm{Patch}_n(k)$ hold with no hypothesis.

Lean: for $n = 4$ and the models of Zariski, `Singularity.T8Bookkeeping.charZero_of_resolutionInDim` (box C6 of tamnd/singularity-lean#686) gives resolution of models, $\mathrm{E}_4$ and Forms 1 and 2 in characteristic 0. It is proved with two hypotheses: `Singularity.ResolutionInDim 0 4` and the named Prop `Singularity.T8Bookkeeping.ModelResolutionBridge`, which says that resolution of schemes gives resolution of models. The first hypothesis is Hironaka's theorem, `Singularity.resolutionInDim_charZero` (node SG0000001P), in the package `base`, which the T8 files do not import. The second is open in Lean (Proposition 12.2.15 is not in Lean).

Status: a consequence of the theorem of Hironaka [Hir64] (Volume 2, Theorem 1.1.1), with the bookkeeping of this section.

*Proof.* Let $X$ be an integral variety of dimension $n$ over $k$. By Volume 2, Theorem 1.1.1, $X$ has a resolution $\pi \colon X'' \to X$ in the sense of Volume 0, Definition 2.1.5. So $X''$ is regular, $\pi$ is proper, and $\pi$ is an isomorphism over $\operatorname{Reg}(X)$. The set $\operatorname{Reg}(X)$ is open, and it is not empty, because the local ring at the generic point is the field $k(X)$. By Remark 12.4.2, a connected component of $X''$ is a regular modification of $X$. This proves $\mathrm{Res}_n(k)$. Lemma 12.1.4, part 4, gives $\mathrm{LU}_n(k)$, and Theorem 12.4.4 gives $\mathrm{E}_n(k)$. The conclusion of each form of the patching statement is the existence of a regular modification, which $\mathrm{Res}_n(k)$ gives. $\square$

**Remark 12.4.10 (this is not a proof by patching).** Theorem 12.4.9 deduces local uniformization and the problem on two models from global resolution. It goes in the direction opposite to patching. In characteristic 0 and in dimension at most 3, Zariski proved resolution by patching [Zar44], in the form of Theorem 2.9.3. In dimension 4 or more no proof by patching is known, even in characteristic 0. This is the sentence of Temkin quoted after Conjecture 12.1.1 [Tem13, Section 1.2(ii)]. Cutkosky and Mourtada write that "there still is not a direct proof (even in characteristic zero)" of the patching [CM17, Section 1]. So characteristic 0 gives no evidence on the method. It shows only that the statements of Definitions 12.1.2 and 12.4.1 are not false for a trivial reason.

### The reductions of Section 2.7

Target T8 assumes that each valuation with a center on $X$ has local uniformization. Some of these valuations have local uniformization for known reasons. This part removes them from the hypothesis. It also explains how Target T8 relates to the statements of Section 2.7 on varieties that are not integral and on the base field.

**Lemma 12.4.11 (the trivial valuation and coarsenings).** Let $F/k$ be a function field.

1. The trivial valuation $\mathcal{O}_\nu = F$ has local uniformization. Its center on each model is the generic point.
2. Let $\nu$ and $\mu$ be valuations of $F/k$ with $\mathcal{O}_\nu \subseteq \mathcal{O}_\mu$. If $\nu$ has a regular center $x$ on a model $X$, then $\mu$ has a center $x'$ on $X$. The point $x$ lies in the closure of $x'$, and $x'$ is regular.
3. In part 2, if $\nu$ has local uniformization, then $\mu$ has local uniformization.

Lean: part 1 is `Singularity.Fidelity.hasLocalUniformization_top`, and it is proved. Parts 2 and 3 are not in Lean.

*Proof.* Part 1. This is Exercise 2 of Section 12.1. On a model $X$ with generic point $\eta$ we have $\mathcal{O}_{X,\eta} = F$ with maximal ideal $0$, so $\eta$ is the center. The field $F$ is a regular local ring of dimension 0.

Part 2. We have $\mathcal{O}_{X,x} \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_\mu$. Let $\mathfrak{q} = \mathfrak{m}_\mu \cap \mathcal{O}_{X,x}$. It is a prime ideal of $\mathcal{O}_{X,x}$. Choose an affine open set $\operatorname{Spec} A$ that contains $x$, with $x$ the prime $P$. The primes of $\mathcal{O}_{X,x} = A_P$ are the primes $QA_P$ with $Q \subseteq P$, and $(A_P)_{QA_P} = A_Q$. So $\mathfrak{q} = QA_P$ for a point $x' = Q$ of $\operatorname{Spec} A$ with $x \in \overline{\{x'\}}$, and $\mathcal{O}_{X,x'} = (\mathcal{O}_{X,x})_\mathfrak{q}$. The elements of $\mathcal{O}_{X,x} \setminus \mathfrak{q}$ are units of $\mathcal{O}_\mu$. So $\mathcal{O}_{X,x'} \subseteq \mathcal{O}_\mu$, and its maximal ideal $\mathfrak{q}\mathcal{O}_{X,x'}$ lies in $\mathfrak{m}_\mu$. So $x'$ is the center of $\mu$. A localization of a regular local ring at a prime ideal is regular [Mat, Theorem 19.3]. So $x'$ is regular.

Part 3. We use the affine form of local uniformization, which is equivalent to the plain form (Lemma 12.1.4, part 3). Let $T \subseteq \mathcal{O}_\mu$ be finite. As in the proof of Lemma 12.1.4, part 1, choose generators $t_1, \dots, t_n$ of $F$ in $\mathcal{O}_\mu$, and let $A_0 = k[T, t_1, \dots, t_n]$. It is an affine model with $A_0 \subseteq \mathcal{O}_\mu$. Choose a closed embedding $\operatorname{Spec} A_0 \subseteq \mathbb{A}^N_k$, and let $Z$ be the closure of $\operatorname{Spec} A_0$ in $\mathbb{P}^N_k$ with the reduced structure. Then $Z$ is a model, it is projective over $k$, and $\operatorname{Spec} A_0$ is an open subset of $Z$. By Proposition 12.2.8, part 1, the valuation $\nu$ has a center on $Z$. Local uniformization of $\nu$ gives a proper birational morphism $g \colon Z' \to Z$ such that the center $z'$ of $\nu$ on $Z'$ is regular. By part 2, the center $z''$ of $\mu$ on $Z'$ is regular. By Proposition 12.2.8, part 2, $g(z'')$ is the center of $\mu$ on $Z$. The point $\mathfrak{m}_\mu \cap A_0$ of the open set $\operatorname{Spec} A_0$ is also a center of $\mu$ on $Z$ (Lemma 12.2.3), so $g(z'') \in \operatorname{Spec} A_0$ by Proposition 12.2.5. Choose an affine open set $\operatorname{Spec} A \subseteq g^{-1}(\operatorname{Spec} A_0)$ that contains $z''$. Then $A_0 \subseteq A \subseteq \mathcal{O}_{Z',z''} \subseteq \mathcal{O}_\mu$, so $T \subseteq A$, and the local ring of $A$ at $\mathfrak{m}_\mu \cap A$ is $\mathcal{O}_{Z',z''}$, which is regular. So $\mu$ has the affine form, and by Lemma 12.1.4, part 3, it has local uniformization. $\square$

The converse of part 3 is the hard direction. The reduction of Novacoski and Spivakovsky goes from rank one to all ranks, for a class of local rings with strong closure properties [NS14, Theorem 1.1] (Theorem 2.7.4). In transcendence degree 4 the handbook has a direct reduction, which we now use.

**Proposition 12.4.12 (the hypothesis of Target T8 in a smaller form).** Let $k$ be a field of characteristic $p > 0$, and let $X$ be an integral variety of dimension 4 over $k$. The following are equivalent.

1. Each valuation of $k(X)/k$ with a center on $X$ has local uniformization.
2. Each valuation $\nu$ of $k(X)/k$ of rank one, with a center on $X$, whose residue field is algebraic over $k$, has local uniformization.

So in Target T8 one may assume the hypothesis only for the valuations of rank one with a residue field algebraic over $k$. If $k$ is algebraically closed, these are the valuations of rank one with residue field $k$.

Lean: this statement is not in Lean. A weaker form of the reduction behind it is `Singularity.localUniformizationFour_iff_zeroDimensional`, as in Theorem 2.7.5.

Status: a result of this project. It rests on Corollary 3.43.10 (Theorem 2.7.5), which is a result of this project and rests on the theorem of Cossart and Piltant [CP19] in transcendence degree at most 3.

*Proof.* Part 1 gives part 2. Assume part 2, and let $\nu$ be a valuation of $k(X)/k$ with a center on $X$. If $\nu$ is trivial, it has local uniformization by Lemma 12.4.11, part 1. If $\nu$ has rank at least 2, or if its residue field has transcendence degree at least 1 over $k$, it has local uniformization by Corollary 3.43.10, which holds over each field of characteristic $p$. The remaining case is rank one with a residue field of transcendence degree 0, that is, algebraic over $k$, and part 2 covers it. If $k$ is algebraically closed, a residue field that is algebraic over $k$ is $k$ itself. $\square$

**Proposition 12.4.13 (varieties that are not integral).** Let $k$ be a field of characteristic $p > 0$, and assume $\mathrm{Patch}^1_4(k)$. Let $X$ be a reduced variety of dimension at most 4 over $k$ such that, for each irreducible component $X_i$ of $X$ with its reduced structure, each valuation of $k(X_i)/k$ with a center on $X_i$ has local uniformization. Then there is a proper morphism $\pi \colon Y \to X$ with $Y$ regular such that, for each $i$, the restriction of $\pi$ to some union of connected components of $Y$ is a regular modification of $X_i$.

Lean: this statement is not in Lean.

*Proof.* Each $X_i$ is an integral variety of dimension at most 4. If $\dim X_i = 4$, Form 1 gives a regular modification $Y_i \to X_i$. If $\dim X_i \le 3$, then $X_i$ is excellent, and the theorem of Cossart and Piltant (Theorem 2.1.4) gives a proper birational morphism $Y_i \to X_i$ with $Y_i$ regular, which we may take integral by Remark 12.4.2. Let $Y$ be the disjoint union of the $Y_i$, and let $\pi$ be the composite of $Y_i \to X_i$ with the closed immersion $X_i \to X$ on $Y_i$. Each piece is proper. The scheme $Y$ is a finite disjoint union of schemes that are separated and of finite type over $k$, so it is quasi-separated, and $\pi$ is proper by Lemma 1.3.5 of Section 1.3. $\square$

Proposition 12.4.13 does not give a resolution of $X$ in the sense of Volume 0, Definition 2.1.5. Proposition 1.3.3 of Section 1.3 glues resolutions of the components into a resolution of $X$, but it needs resolutions, which are isomorphisms over the regular locus. Form 1 gives only regular modifications, and we do not prove that a regular modification of a fourfold can be replaced by a resolution. So Conjecture 2.7.13, which asks for a resolution, does not follow from Target T8 by this argument.

**Remark 12.4.14 (the base field).** Target T8 is stated over each field $k$ of characteristic $p$, and Theorem 12.4.3 holds over each field. The cells of Section 2.7, Conjectures 2.7.10 to 2.7.12, are stated over an algebraically closed field. So a proof of these cells would give the hypothesis of Target T8 only over an algebraically closed field. Proposition 2.7.14 says this, and this handbook does not prove that the case of a perfect field, or of each field, reduces to it. The same gap appears in Layer II as the kernel K4 (Conjecture 12.1.11): we know no argument that passes from an algebraically closed field to an arbitrary field (Remark 12.1.15). Proposition 12.4.12 holds over each field, because Corollary 3.43.10 does.

### Exercises

1. Let $f \colon Y \to X$ be a proper birational morphism of regular models of dimension 1. Show that $f$ is an isomorphism. Hint: each local ring of $X$ at a closed point is a discrete valuation ring, so it is a maximal subring for domination (Volume 3, Theorem 1.3.2). Use Propositions 12.2.8 and 12.2.13.
2. In Theorem 12.4.3, assume that $m = 1$ in Theorem 12.3.9, part 1. Show without $\mathrm{E}_n(k)$ that $X_1$ is regular.
3. Give a direct proof that $\mathrm{Res}_n(k)$ gives $\mathrm{E}_n(k)$ with a model $Y$ that is regular. Show that the model $Y$ of Definition 12.4.1, part 1, can always be replaced by a regular model if $\mathrm{Res}_n(k)$ holds, and explain why the definition does not ask for this.
4. Let $k$ have characteristic 0, let $X$ be a smooth variety over $k$, let $x \in X$ be the center of a valuation $\nu$, and let $f_1, \dots, f_q \in \mathcal{O}_{X,x}$ be nonzero with $\nu(f_1) \le \dots \le \nu(f_q)$. Apply Volume 2, Theorem 1.1.5, to the product of the ideals $(f_i, f_j)$ for $i < j$, and show that on the result $X'$ the center $x'$ of $\nu$ satisfies $f_1 \mid f_2 \mid \dots \mid f_q$ in $\mathcal{O}_{X',x'}$. Hint: if a product of ideals of a local domain is principal and nonzero, then each factor is principal, and a principal ideal $(a, b)$ of a local ring is generated by $a$ or by $b$. Then use $\mathfrak{m}_{X',x'} \subseteq \mathfrak{m}_\nu$ to see that $f_i$ divides $f_j$.
5. Let $\nu$ be a valuation of rank 2 of $F/k$, with coarsening $\mu$, so $\mathcal{O}_\nu \subsetneq \mathcal{O}_\mu \subsetneq F$. Show by an example in $F = k(x, y)$ that $\mu$ can have a center on a model on which $\nu$ has no center. Explain why the proof of Lemma 12.4.11, part 3, passes through a projective model.
6. Write out Corollary 12.4.5 for $n = 3$ and a field $k$ of characteristic $p > 0$, using that $\mathrm{Res}_3(k)$ holds by the theorem of Cossart and Piltant (Theorem 2.1.4). Which of the statements of Definitions 12.1.2 and 12.4.1 are then theorems? Compare with Theorem 12.5.8 for $n = 2$.

### What this section does not prove

- It does not prove Target T8, and it does not prove $\mathrm{E}_4$, $\mathrm{LU}_4$ or $\mathrm{Res}_4$ in characteristic $p$. Each of them is open.
- It does not prove that the plain form of local uniformization gives the embedded form, so it does not prove that Form 2 gives Form 1.
- It gives no proof by patching in characteristic 0. Theorem 12.4.9 uses global resolution.
- It does not prove that the case of an arbitrary field of characteristic $p$ reduces to the case of an algebraically closed field.
- It does not prove that a regular modification of a fourfold can be replaced by a resolution in the sense of Volume 0, Definition 2.1.5.

### Status

- Definition 12.4.1 adds the problem on two models and Forms 1 and 2 to the statements of Definition 12.1.2. They restate the statements of Section 2.9. $\mathrm{E}_4$, Forms 1 and 2 and the global form in dimension 4 are open in characteristic $p$.
- Theorems 12.4.3 and 12.4.4, Corollary 12.4.5, Proposition 12.4.7, Lemma 12.4.11 and Proposition 12.4.13 are proved here in full. They are elementary, and we do not claim that they are new. Theorem 12.4.3 uses Theorem 12.3.9, which is Proposition 2.9.2, parts 1 and 2.
- Theorem 12.4.9 is a consequence of the theorem of Hironaka (Volume 2, Theorem 1.1.1), which is cited.
- Proposition 12.4.12 rests on Corollary 3.43.10, a result of this project that rests on the theorem of Cossart and Piltant.
- Proposition 12.4.13 rests on the theorem of Cossart and Piltant (Theorem 2.1.4), which is cited.
- Lean: Theorem 12.4.3 (box C3), Theorem 12.4.4 for $n = 4$ (box C4) and Proposition 12.4.7 for $n = 4$ (box C5) are proved on `main` for the models of Zariski. Theorem 12.4.9 for $n = 4$ (box C6) is proved there with the named Prop `ModelResolutionBridge` as a hypothesis. Section 12.9 gives the names.

### Notes and references

Sections 2.7 and 2.9 state these results with short proofs. This section writes the proofs in full and in each dimension. The facts on models, centers and joins are proved in Section 12.2, and the compactness theorem in Section 12.3.

- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter I, Theorem 1.8A, and Chapter II, Theorem 4.9 and Exercise 3.20.
- [Stacks] The Stacks project. Used: Tag 00PD (the characterizations of a discrete valuation ring).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: Theorem 19.3 (a localization of a regular local ring is regular).
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero, Ann. of Math. 79 (1964). Used through Volume 2, Theorem 1.1.1.
- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944). Cited as described in [Tem13] and [CP19].
- [Tem13] M. Temkin, J. Algebra 373 (2013), arXiv 0804.1554. Used: the sentence of Section 1.2(ii), quoted in Section 12.1.
- [Tem23] M. Temkin, arXiv 2301.09160. Used: Theorem 2.3.1, through Theorem 2.7.4.
- [CM17] S. D. Cutkosky and H. Mourtada, arXiv 1711.02726. Used: the quoted sentence of Section 1.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751, Theorem 1.1, and the survey arXiv 1509.06350.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv math/0606530. Cited for the use of the embedded form.
- [CP19] V. Cossart and O. Piltant, J. Algebra 529 (2019), arXiv 1412.0868. Used through Theorem 2.1.4 and Corollary 3.43.10.
