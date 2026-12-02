---
title: Rational singularities
nodes: []
sources: [Lip78, Art86, Har, Stacks, Mat, AM69]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Rational singularities

The proof of Lipman has two parts. The first part reduces the problem to surfaces with rational singularities, and the second part resolves rational singularities. In this section we define rational singularities and we prove the formal parts of the first step. The main input is a bound on the length of $H^1(Y, \mathcal{O}_Y)$, which we cite from [Lip78].

*Why the condition $R^1 f_* \mathcal{O}_Y = 0$.* Let $f : Y \to X$ be a normal modification. By Lemma 2.1.2, part 1, we have $f_* \mathcal{O}_Y = \mathcal{O}_X$, so $Y$ and $X$ have the same regular functions over each open set of $X$. By Lemma 2.1.2, parts 4 and 5, the only other difference that the cohomology of $\mathcal{O}$ can see is the sheaf $R^1 f_* \mathcal{O}_Y$. It is coherent, it is supported at finitely many singular points, and $R^i f_* \mathcal{O}_Y = 0$ for $i \ge 2$. For a normal curve this sheaf is always 0, and for a regular surface it is also 0 (Exercise 1). So the condition $R^1 f_* \mathcal{O}_Y = 0$ for all $f$ says that the singular point looks like a regular point to the cohomology of $\mathcal{O}$. The proof of Lipman uses three consequences. First, each curve over a rational singularity has $H^1 = 0$ (Proposition 2.1.9), so over an algebraically closed field the regular exceptional curves are projective lines, and two of them meet in at most one point (Corollary 2.1.10). Second, rationality passes to each normal modification (Lemma 2.1.5), so once the process reaches rational singularities it stays there. Third, the blowup of a rational singularity at its closed point is already normal [Stacks, Tag 0B4Z], so from that stage on the normalization step of the process does nothing. To reach rational singularities, Lipman uses the length of $H^1(Y, \mathcal{O}_Y)$: it does not go down when we replace $Y$ by a normal modification of $Y$ (the exact sequence in the proof of Proposition 2.1.7), and it is bounded (Theorem 2.1.6). Where it is largest, the singularities are rational (Proposition 2.1.7).

*What fails for the cone over a cubic.* Let $X$ be the affine cone over a smooth plane cubic $C$ over an algebraically closed field $k$, as in Example 2.3.14. One blowup of the vertex gives a regular surface $X'$, and its exceptional curve $E$ is isomorphic to $C$, a curve of genus 1. Example 2.1.12 below computes $H^1(X', \mathcal{O}_{X'}) \cong k$. So the vertex is not a rational singularity, and the conclusions above fail: $H^1(E, \mathcal{O}_E) \cong k$ is not 0, and $E$ is not a projective line. This point is not an obstacle for the resolution, because $X'$ is already regular. The theorem of Lipman does not say that each singularity is rational. It says that the length of $H^1$ is bounded, and that past the place where it is largest only rational singularities remain. For the cone over a cubic the length is 1 after one blowup, and it stays 1 (Example 2.2.7). Example 2.1.11 shows the opposite case: for the singularity $A_n$ the length is 0 on the resolution.

Throughout this section, $X$ is a normal integral excellent scheme with $\dim X \le 2$, and $K$ is its function field.

### Normal modifications

**Definition 2.1.1.** A *normal modification* of $X$ is a proper morphism $f : Y \to X$ such that $Y$ is a normal integral scheme and $f$ is birational, that is, there is a dense open $U \subseteq X$ such that $f^{-1}(U)$ is dense in $Y$ and $f^{-1}(U) \to U$ is an isomorphism.

Lean: `Singularity.IsNormalModification`, `Singularity.isNormalModification_id` (with normal read as integrally closed stalks).

By Corollary 1.2.5, the normalization of the blowup of $X$ at its singular points is a normal modification of $X$. A composite of two normal modifications is a normal modification. A normal modification $f : Y \to X$ is of finite type, so $Y$ is excellent by Theorem 5.2.8 of Volume 1, and the function field of $Y$ is $K$.

**Lemma 2.1.2.** Let $f : Y \to X$ be a normal modification.

1. The map $\mathcal{O}_X \to f_* \mathcal{O}_Y$ is an isomorphism.
2. Let $x \in X$ with $\dim \mathcal{O}_{X,x} \le 1$. Then $Y \times_X \operatorname{Spec} \mathcal{O}_{X,x} \to \operatorname{Spec} \mathcal{O}_{X,x}$ is an isomorphism.
3. Each fibre of $f$ has dimension at most 1, and $\dim Y \le 2$.
4. The sheaf $R^1 f_* \mathcal{O}_Y$ is coherent, and its support is a finite set of closed points $x$ with $\dim \mathcal{O}_{X,x} = 2$. If $X = \operatorname{Spec} A$ is affine, then $H^1(Y, \mathcal{O}_Y)$ is an $A$-module of finite length.
5. For each coherent sheaf $\mathcal{F}$ on $Y$ and each $i \ge 2$, we have $R^i f_* \mathcal{F} = 0$. If $X$ is affine, then $H^i(Y, \mathcal{F}) = 0$ for $i \ge 2$.

Lean: `Singularity.Lipman.subalgebra_eq_bot_of_finite` (the affine step of part 1: a finite subalgebra of $K$ over a normal domain $R$ is $R$). The sheaf statement and parts 2 to 5 are not in Lean yet.

*Proof.* 1. For a proper morphism and a coherent sheaf, the higher direct images are coherent [Har, Theorem III.8.8] for projective morphisms, and [Stacks, Tag 02O5] in general. Let $\operatorname{Spec} R \subseteq X$ be an affine open. Then $B = \Gamma(f^{-1}(\operatorname{Spec} R), \mathcal{O}_Y)$ is a finite $R$-module. It is a subring of $K$, because $Y$ is integral with function field $K$. Thus each element of $B$ is integral over $R$. Since $R$ is integrally closed in $K$, we get $B = R$.

2. Let $\mathcal{O} = \mathcal{O}_{X,x}$ and $Y_x = Y \times_X \operatorname{Spec} \mathcal{O}$. The ring $\mathcal{O}$ is a field or a discrete valuation ring, by Theorem 1.4.2 of Volume 1. Over an affine open $\operatorname{Spec} R$ of $X$, the scheme $Y_x$ is covered by the localizations of the rings of the affine opens of $Y$, and these are subrings of $K$. Thus $Y_x$ is integral with function field $K$. The morphism $Y_x \to \operatorname{Spec} \mathcal{O}$ is proper. By the valuative criterion [Har, Theorem II.4.7], the point $\operatorname{Spec} K \to Y_x$ extends to a section $s : \operatorname{Spec} \mathcal{O} \to Y_x$. A section of a separated morphism is a closed immersion [Stacks, Tag 01KT]. Its image is closed and contains the generic point of $Y_x$, so it is all of $Y_x$. A closed immersion onto a reduced scheme is an isomorphism. Thus $s$ is an isomorphism, and so is its inverse $Y_x \to \operatorname{Spec} \mathcal{O}$.

3. Let $y \in Y$, let $x = f(y)$, and choose affine opens $\operatorname{Spec} B \ni y$ and $\operatorname{Spec} R \ni x$ with $R \subseteq B \subseteq K$. The dimension inequality [Mat, Theorem 15.5] gives $\dim \mathcal{O}_{Y,y} + \operatorname{tr.deg}_{\kappa(x)} \kappa(y) \le \dim \mathcal{O}_{X,x}$. Thus $\dim \mathcal{O}_{Y,y} \le 2$, and $\dim Y \le 2$. Assume that the fibre over $x$ has dimension 2. Then it has a point $y$ with $\operatorname{tr.deg}_{\kappa(x)} \kappa(y) = 2$. The inequality gives $\dim \mathcal{O}_{X,x} = 2$ and $\dim \mathcal{O}_{Y,y} = 0$. Thus $y$ is the generic point of $Y$, and $f(y)$ is the generic point of $X$. This contradicts $\dim \mathcal{O}_{X,x} = 2$.

4. The sheaf $R^1 f_* \mathcal{O}_Y$ is coherent by the reference in part 1. The morphism $\operatorname{Spec} \mathcal{O}_{X,x} \to X$ is flat. By flat base change [Har, Proposition III.9.3], the stalk $(R^1 f_* \mathcal{O}_Y)_x$ is $H^1(Y_x, \mathcal{O}_{Y_x})$. If $\dim \mathcal{O}_{X,x} \le 1$, then $Y_x$ is affine by part 2, so this group is 0. Thus the support is a closed set of points $x$ with $\dim \mathcal{O}_{X,x} = 2$. By Lemma 1.2.3 it is a finite set of closed points. If $X = \operatorname{Spec} A$, then $H^1(Y, \mathcal{O}_Y)$ is the module of global sections of $R^1 f_* \mathcal{O}_Y$ [Har, Proposition III.8.5]. It is a finitely generated $A$-module with support at finitely many maximal ideals, so it has finite length.

5. By part 3, the fibres of $f$ have dimension at most 1. For a projective morphism this gives $R^i f_* \mathcal{F} = 0$ for $i \ge 2$ by the theorem on formal functions [Har, Corollary III.11.2]. The same argument works for a proper morphism [Stacks, Tags 02OC and 02V7]: the completion of the stalk of $R^i f_* \mathcal{F}$ at $x$ is a limit of groups $H^i$ on the thickenings of the fibre, and these vanish for $i \ge 2$ by the theorem of Grothendieck [Har, Theorem III.2.7]. The last claim follows from [Har, Proposition III.8.5]. $\square$

### The definition

Lemma 2.1.2 says that for an affine $X$ and a normal modification $Y \to X$, the group $H^1(Y, \mathcal{O}_Y)$ is a module of finite length, supported at finitely many closed points $x$ with $\dim \mathcal{O}_{X,x} = 2$. This module measures how much the modification changes the structure sheaf. For a curve the analogous module is always 0, because a normal curve is regular (Theorem 1.4.2 of Volume 1). For a surface it can be nonzero. In Example 2.3.6 a resolution of $z^2 = x^4 + y^4$ has a curve of genus 1 over the singular point, and $H^1$ is not 0. In Example 2.3.7 the resolution of $xy = z^2$ has a projective line over the singular point, and $H^1 = 0$. The rational singularities are those for which no normal modification produces such a module.

**Definition 2.1.3.** The scheme $X$ has *rational singularities* if $R^1 f_* \mathcal{O}_Y = 0$ for each normal modification $f : Y \to X$. Let $A$ be an excellent normal local domain of dimension 2. Then $A$ has a *rational singularity* if $\operatorname{Spec} A$ has rational singularities.

Lean: `Singularity.HasRationalSingularities`, `Singularity.IsRationalSingularity` (with the sheaf cohomology of Mathlib, without the hypotheses of excellence).

**Remark 2.1.4.** Many texts define a rational singularity with one resolution: $A$ is rational if $H^1(Y, \mathcal{O}_Y) = 0$ for a resolution $Y \to \operatorname{Spec} A$. Once resolutions exist (Theorem 2.2.1), this agrees with Definition 2.1.3 for excellent $A$. We do not use this fact, and we do not prove it. Definition 2.1.3 has the advantage that it does not need the existence of a resolution.

Lean: `Singularity.r1PushforwardVanishes_of_hasRationalSingularities`, `Singularity.r1PushforwardVanishes_of_isRationalSingularity` (the easy direction). The converse is not in Lean yet.

### Two properties

**Lemma 2.1.5.** Assume that $X$ has rational singularities and let $h : Y \to X$ be a normal modification. Then $Y$ has rational singularities.

Lean: `Singularity.subsingleton_of_exact`, `Singularity.subsingleton_of_forall_pi_subsingleton` (the algebra steps). The statement on higher direct images is not in Lean yet.

*Proof.* The scheme $Y$ is a normal integral excellent scheme with $\dim Y \le 2$, by Lemma 2.1.2 and the remarks before it. Let $g : Y' \to Y$ be a normal modification and let $f = h \circ g$. Then $f$ is a normal modification of $X$. The Leray spectral sequence $R^p h_* R^q g_* \mathcal{O}_{Y'} \Rightarrow R^{p+q} f_* \mathcal{O}_{Y'}$ gives the exact sequence of low degrees

$$0 \to R^1 h_* (g_* \mathcal{O}_{Y'}) \to R^1 f_* \mathcal{O}_{Y'} \to h_* R^1 g_* \mathcal{O}_{Y'} \to R^2 h_* (g_* \mathcal{O}_{Y'}).$$

By Lemma 2.1.2 for $g$, we have $g_* \mathcal{O}_{Y'} = \mathcal{O}_Y$. By Lemma 2.1.2 for $h$, we have $R^2 h_* \mathcal{O}_Y = 0$. Since $X$ has rational singularities, $R^1 f_* \mathcal{O}_{Y'} = 0$. Thus $h_* R^1 g_* \mathcal{O}_{Y'} = 0$.

Let $\mathcal{G} = R^1 g_* \mathcal{O}_{Y'}$. By Lemma 2.1.2 for $g$, the support of $\mathcal{G}$ is a finite set of closed points $y_1, \dots, y_s$ of $Y$. Thus $\Gamma(W, \mathcal{G}) = \bigoplus_{y_j \in W} \mathcal{G}_{y_j}$ for each open $W \subseteq Y$. For each affine open $V \subseteq X$ we get $0 = \Gamma(V, h_* \mathcal{G}) = \bigoplus_{y_j \in h^{-1}(V)} \mathcal{G}_{y_j}$. The sets $h^{-1}(V)$ cover $Y$, so $\mathcal{G}_{y_j} = 0$ for each $j$, and $\mathcal{G} = 0$. $\square$

**Theorem 2.1.6 (Lipman).** Let $A$ be an excellent normal local domain of dimension 2. Then there is an integer $N$ such that $\ell_A(H^1(Y, \mathcal{O}_Y)) \le N$ for each normal modification $Y \to \operatorname{Spec} A$.

Lean: none yet

This is the main input of the first part of the proof. We do not prove the theorem. Lipman proves a bound of this kind in [Lip78], and Artin gives an account of the proof in [Art86]. We state it in the form that this volume uses, for an excellent local ring. In the language of the Stacks project, the theorem says that "reduction to rational singularities is possible" for $A$ [Stacks, Tag 0B4N, part 2]. The Stacks project proves this for a complete $A$ in the proof of [Stacks, Tag 0BGN], from the regular case with [Stacks, Tags 0AXL and 0B4U].

**Proposition 2.1.7.** Let $A$ be an excellent normal local domain of dimension 2 and let $h : Y \to \operatorname{Spec} A$ be a normal modification such that $\ell_A(H^1(Y, \mathcal{O}_Y))$ is the largest value over all normal modifications of $\operatorname{Spec} A$. Then $Y$ has rational singularities. Such a $Y$ exists by Theorem 2.1.6.

Lean: `Singularity.Lipman.subsingleton_of_length_le` (the step on lengths). The cohomology is not in Lean yet.

*Proof.* Let $g : Y' \to Y$ be a normal modification. Then $h \circ g$ is a normal modification of $\operatorname{Spec} A$. The Leray spectral sequence $H^p(Y, R^q g_* \mathcal{O}_{Y'}) \Rightarrow H^{p+q}(Y', \mathcal{O}_{Y'})$ and $g_* \mathcal{O}_{Y'} = \mathcal{O}_Y$ give the exact sequence

$$0 \to H^1(Y, \mathcal{O}_Y) \to H^1(Y', \mathcal{O}_{Y'}) \to H^0(Y, R^1 g_* \mathcal{O}_{Y'}) \to H^2(Y, \mathcal{O}_Y).$$

By Lemma 2.1.2 for $h$, we have $H^2(Y, \mathcal{O}_Y) = 0$. Thus

$$\ell_A(H^1(Y', \mathcal{O}_{Y'})) = \ell_A(H^1(Y, \mathcal{O}_Y)) + \ell_A(H^0(Y, R^1 g_* \mathcal{O}_{Y'})),$$

and the lengths are finite by Lemma 2.1.2. By the choice of $Y$, the left side is at most $\ell_A(H^1(Y, \mathcal{O}_Y))$. Thus $H^0(Y, R^1 g_* \mathcal{O}_{Y'}) = 0$. The sheaf $R^1 g_* \mathcal{O}_{Y'}$ is supported on finitely many closed points, as in the proof of Lemma 2.1.5, so it is 0. Since $g$ is arbitrary, $Y$ has rational singularities. $\square$

### Rationality is local

The definition asks for a condition on all normal modifications of $X$. The next lemma reduces it to the local rings of $X$ at its points of dimension 2. These points are closed, by the proof of Lemma 1.2.3. Thus we can check rationality at one point at a time.

**Lemma 2.1.8.** Assume that for each point $x \in X$ with $\dim \mathcal{O}_{X,x} = 2$, the ring $\mathcal{O}_{X,x}$ has a rational singularity. Then $X$ has rational singularities.

Lean: `Singularity.isIntegrallyClosed_localization_of_le` (the algebra step). The statement on cohomology is not in Lean yet.

*Proof.* Let $f : Y \to X$ be a normal modification, and let $x \in X$. Let $\mathcal{O} = \mathcal{O}_{X,x}$, let $Y_x = Y \times_X \operatorname{Spec} \mathcal{O}$, and let $f_x : Y_x \to \operatorname{Spec} \mathcal{O}$ be the projection. As in the proof of Lemma 2.1.2, part 4, flat base change gives $(R^1 f_* \mathcal{O}_Y)_x \cong H^1(Y_x, \mathcal{O}_{Y_x})$. If $\dim \mathcal{O} \le 1$, this group is 0 by Lemma 2.1.2, part 4.

Let $\dim \mathcal{O} = 2$. We show that $f_x$ is a normal modification. It is proper, since properness is stable under base change [Har, Corollary II.4.8]. As in the proof of Lemma 2.1.2, part 2, the scheme $Y_x$ is covered by the spectra of the rings $B_\Sigma$, where $\operatorname{Spec} B$ is an affine open of $Y$ and $\Sigma$ is a multiplicative subset of $B$. Each $B$ is an integrally closed domain with field of fractions $K$, and so is each $B_\Sigma$ [AM69, Proposition 5.12]. Thus $Y_x$ is a normal integral scheme with function field $K$. Let $U \subseteq X$ be a dense open set such that $f^{-1}(U) \to U$ is an isomorphism. It contains the generic point of $X$. Its inverse image $U_x$ in $\operatorname{Spec} \mathcal{O}$ contains the generic point, so it is a dense open set. The morphism $f_x^{-1}(U_x) \to U_x$ is the base change of $f^{-1}(U) \to U$, so it is an isomorphism. In particular $f_x^{-1}(U_x)$ is a nonempty open subset of the integral scheme $Y_x$, so it is dense. Thus $f_x$ is a normal modification. Since $\mathcal{O}$ has a rational singularity, $R^1 f_{x*} \mathcal{O}_{Y_x} = 0$. Its module of global sections is $H^1(Y_x, \mathcal{O}_{Y_x})$ [Har, Proposition III.8.5], so this group is 0.

Thus all stalks of $R^1 f_* \mathcal{O}_Y$ are 0, and $R^1 f_* \mathcal{O}_Y = 0$. Since $f$ is arbitrary, $X$ has rational singularities. $\square$

The converse is also true, but its proof needs more. A normal modification of $\operatorname{Spec} \mathcal{O}_{X,x}$ must be extended to a normal modification of an open neighbourhood of $x$. We do not use the converse.

### The exceptional curves of a rational singularity

The definition of a rational singularity uses the cohomology of the whole modification. The next proposition passes from the modification to its closed subschemes. It gives a bound on the cohomology of the curves over a singular point, and for a rational singularity it gives the vanishing of their $H^1$. This is the main tool that turns rationality into a statement about curves.

**Proposition 2.1.9.** Assume that $X = \operatorname{Spec} A$ is affine, and let $f : Y \to X$ be a normal modification. Let $D \subseteq Y$ be a closed subscheme.

1. The restriction map $H^1(Y, \mathcal{O}_Y) \to H^1(D, \mathcal{O}_D)$ is onto.
2. If $A$ is local of dimension 2, then $\ell_A(H^1(D, \mathcal{O}_D)) \le \ell_A(H^1(Y, \mathcal{O}_Y)) \le N$, where $N$ is the integer of Theorem 2.1.6.
3. If $X$ has rational singularities, then $H^1(D, \mathcal{O}_D) = 0$.

Lean: `Singularity.Lipman.length_le_of_surjective'` (the step on lengths in part 2). The cohomology is not in Lean yet.

*Proof.* 1. Let $\mathcal{I}_D$ be the ideal sheaf of $D$. The exact sequence $0 \to \mathcal{I}_D \to \mathcal{O}_Y \to \mathcal{O}_D \to 0$ gives the exact sequence

$$H^1(Y, \mathcal{O}_Y) \to H^1(D, \mathcal{O}_D) \to H^2(Y, \mathcal{I}_D).$$

The sheaf $\mathcal{I}_D$ is coherent and $X$ is affine, so $H^2(Y, \mathcal{I}_D) = 0$ by Lemma 2.1.2, part 5.

2. The map of part 1 is $A$-linear. The length of $H^1(Y, \mathcal{O}_Y)$ is finite by Lemma 2.1.2, part 4, and it is at most $N$ by Theorem 2.1.6. A quotient module has at most the length of the module.

3. By [Har, Proposition III.8.5], $H^1(Y, \mathcal{O}_Y)$ is the module of global sections of $R^1 f_* \mathcal{O}_Y$, and this sheaf is 0. Part 1 gives the claim. $\square$

Part 2 is the form in which the bound of Lipman controls the curves. Let $A$ be local of dimension 2 with residue field $\kappa$, and let $C \subseteq Y$ be an integral curve that maps to the closed point. Then $C$ is proper over $\kappa$, and $\ell_A(H^1(C, \mathcal{O}_C)) = \dim_\kappa H^1(C, \mathcal{O}_C)$, because $\mathfrak{m}$ kills $\mathcal{O}_C$. If $C$ is regular and $H^0(C, \mathcal{O}_C) = \kappa$, this number is the genus of $C$. Thus the genus of each curve over the singular point, in each normal modification, is at most $N$. Example 2.3.6 and Example 2.3.14 show curves of genus 1.

**Corollary 2.1.10.** Let $A$ be an excellent normal local domain of dimension 2 with residue field $\kappa$, and assume that $A$ has a rational singularity. Let $f : Y \to \operatorname{Spec} A$ be a normal modification, and let $C, C' \subseteq Y$ be distinct integral closed curves that map to the closed point.

1. $H^1(C, \mathcal{O}_C) = 0$.
2. Assume that $H^0(C, \mathcal{O}_C) = H^0(C', \mathcal{O}_{C'}) = \kappa$. Let $T = C \cap C'$ be the closed subscheme with ideal sheaf $\mathcal{I}_C + \mathcal{I}_{C'}$. Then $T$ is empty, or it is one point $t$ with $\mathcal{O}_{T,t} = \kappa$.
3. If $\kappa$ is algebraically closed and $C$ is regular, then $C \cong \mathbb{P}^1_\kappa$.

Lean: `Singularity.Lipman.exact_diagQuotInf_diffQuotSup`, `Singularity.Lipman.length_quot_sup_le_one` (the exact sequence and the count of lengths in part 2, for rings). The step to sheaves and parts 1 and 3 are not in Lean yet.

*Proof.* 1. This is Proposition 2.1.9, part 3, with $D = C$.

2. The curves are distinct and integral, so $C \not\subseteq C'$, and $T$ is a proper closed subset of the curve $C$. Thus $T$ is a finite set of closed points. Let $D$ be the closed subscheme with ideal sheaf $\mathcal{I}_C \cap \mathcal{I}_{C'}$. For ideals $I, J$ of a ring $R$, the sequence $0 \to R/(I \cap J) \to R/I \oplus R/J \to R/(I + J) \to 0$ is exact, with the maps $r \mapsto (r, r)$ and $(a, b) \mapsto a - b$. This gives an exact sequence of sheaves on $Y$:

$$0 \to \mathcal{O}_D \to \mathcal{O}_C \oplus \mathcal{O}_{C'} \to \mathcal{O}_T \to 0.$$

By Proposition 2.1.9, part 3, we have $H^1(D, \mathcal{O}_D) = 0$. Thus the sequence of global sections

$$0 \to H^0(D, \mathcal{O}_D) \to \kappa \oplus \kappa \to H^0(T, \mathcal{O}_T) \to 0$$

is exact. The ring $H^0(D, \mathcal{O}_D)$ is not 0, because $D$ is not empty, so its length over $A$ is at least 1. Thus $\ell_A(H^0(T, \mathcal{O}_T)) \le 2 - 1 = 1$. Since $T$ is finite, $H^0(T, \mathcal{O}_T) = \bigoplus_{t \in T} \mathcal{O}_{T,t}$, and each summand has length at least 1. Thus $T$ has at most one point $t$, and then $\mathcal{O}_{T,t}$ has length 1. An $A$-algebra of length 1 is isomorphic to $\kappa$ as an $A$-module. Thus it is spanned by 1, and it is the field $\kappa$.

3. The curve $C$ is proper over $\kappa$ and regular, and $H^1(C, \mathcal{O}_C) = 0$ by part 1. Since $\kappa$ is algebraically closed and $C$ is integral and proper, $H^0(C, \mathcal{O}_C) = \kappa$. Thus $C$ has genus 0. A regular proper curve of genus 0 over an algebraically closed field is isomorphic to $\mathbb{P}^1_\kappa$ [Har, Example IV.1.3.5]. $\square$

Assume also that $Y$ is regular at the point $t$ of part 2. Then the local equations $a$ and $b$ of $C$ and $C'$ at $t$ satisfy $\ell(\mathcal{O}_{Y,t}/(a, b)) = 1$. Thus $(a, b)$ is the maximal ideal, and $a, b$ is a regular system of parameters. So let $Y$ be a resolution of a rational singularity, and let $C, C'$ be two exceptional curves with $H^0(C, \mathcal{O}_C) = H^0(C', \mathcal{O}_{C'}) = \kappa$. This holds for example if $\kappa$ is algebraically closed. Then $C$ and $C'$ meet in at most one point, and they meet transversally there. The resolutions of Section 2.3 show this: their exceptional curves form chains and trees of projective lines. Lipman proves more in his theory of rational singularities, for example that the dual graph is a tree. We do not use these facts.

### Worked examples

The next two examples compute $H^1$ of a resolution in full. The first one is a rational singularity, and the second one is not. Both use only the Čech complex of an affine cover and the grading of the rings by monomials.

**Example 2.1.11 (the singularity $A_n$).** Let $k$ be a field of any characteristic, let $n \ge 1$ and $m = n + 1$, let $X = X_m = V(xy - z^m) \subseteq \mathbb{A}^3_k$, and let $\pi : \tilde X \to X$ be the end result of the process of Theorem 2.2.1, with the charts $U_0, \dots, U_{m-1}$ of Proposition 2.3.10.

1. The scheme $\tilde X$ is regular, and $\pi$ is a normal modification. The fibre $\pi^{-1}(0)$ is the chain $E_1, \dots, E_n$ of projective lines. We have $E_i \cdot E_i = -2$, the curves $E_i$ and $E_{i+1}$ meet transversally in one point, and the other pairs are disjoint.
2. $H^1(\tilde X, \mathcal{O}_{\tilde X}) = 0$.
3. For each closed subscheme $D \subseteq \tilde X$ we have $H^1(D, \mathcal{O}_D) = 0$.
4. If we admit the fact of Remark 2.1.4, the origin of $X$ is a rational singularity. Exercise 5 proves this from Definition 2.1.3.

Lean: `Singularity.aChain_chart_mul`, `Singularity.aChain_glue_x`, `Singularity.aChainChart_equation` (the charts and the gluing of Proposition 2.3.10). The exponent sequences and the cohomology are not in Lean yet.

*Proof.* 1. By Proposition 2.3.2, part 4, each normalization in the process is the identity, so $\pi$ is a composite of blowups. It is proper, and it is an isomorphism over $X \setminus \{0\}$. Each $U_i$ is a plane, so $\tilde X$ is regular, hence normal. It is integral, since the blowup of an integral surface in a closed point is integral (Lemma 1.1.3). Thus $\pi$ is a normal modification. The claims on the fibre are Proposition 2.3.10, parts 2 and 3, with $m - 1 = n$.

2. *Step 1: the exponent sequence of a monomial.* The function field of $\tilde X$ is $k(s_0, t_0)$. The gluing of Proposition 2.3.10, part 1, gives $t_i = s_{i-1}^{-1}$ and $s_i = t_{i-1} s_{i-1}^2$. By induction on $i$ we get $s_i = s_0^{i+1} t_0^i$ and $t_i = s_0^{-i} t_0^{1-i}$. The exponent vectors $(i + 1, i)$ and $(-i, 1 - i)$ form a matrix of determinant $(i + 1)(1 - i) + i^2 = 1$, so the group $M$ of Laurent monomials in $s_0, t_0$ is also the group of Laurent monomials in $s_i, t_i$, for each $i$. Let $\chi \in M$, and write $\chi = s_i^{a_i} t_i^{b_i}$ for $0 \le i \le m - 1$. The gluing gives

$$s_i^a t_i^b = (t_{i-1} s_{i-1}^2)^a s_{i-1}^{-b} = s_{i-1}^{2a - b} t_{i-1}^a,$$

so $a_{i-1} = 2a_i - b_i$ and $b_{i-1} = a_i$. Let $c_i = a_i$ for $0 \le i \le m - 1$ and $c_m = b_{m-1}$. Then $b_i = c_{i+1}$ for each $i$, and $c_{i-1} + c_{i+1} = 2c_i$. Thus $c_0, c_1, \dots, c_m$ is an arithmetic progression, and

$$\chi = s_i^{c_i} t_i^{c_{i+1}} \quad \text{on } U_i, \text{ for } 0 \le i \le m - 1.$$

For example, $z = s_i t_i$ has $c_j = 1$ for each $j$, $x$ has $c_j = m - j$, and $y$ has $c_j = j$, by Proposition 2.3.10, part 1. For $m = 3$ this says $x = s_0^3 t_0^2 = s_1^2 t_1 = s_2$. For $1 \le i \le m - 1$, the number $c_i$ is the order of $\chi$ along $E_i$, as in Proposition 2.3.10, part 5.

*Step 2: the overlaps.* The ring $\mathcal{O}(U_j) = k[s_j, t_j]$ has the $k$-basis of the $\chi$ with $c_j \ge 0$ and $c_{j+1} \ge 0$. Let $1 \le i \le m - 1$, and let $D(t_i) \subseteq U_i$ be the open set $t_i \ne 0$. The monomial $t_i^{-1}$ has $c_i = 0$ and $c_{i+1} = -1$, so $c_l = i - l$, and on $U_j$ it is $s_j^{i-j} t_j^{i-j-1}$. For $j \le i - 1$ both exponents are $\ge 0$. So $t_i^{-1}$ is regular on $U_j$, and $U_j \cap U_i \subseteq D(t_i)$. By Proposition 2.3.10, part 1, $D(t_i)$ is the open set of $U_i$ that is glued to $U_{i-1}$, so $D(t_i) \subseteq U_{i-1} \cap U_i$. Let $W_i = U_0 \cup \dots \cup U_i$. Then $W_{i-1} \cap U_i = D(t_i)$, and $\mathcal{O}(D(t_i)) = k[s_i, t_i, t_i^{-1}]$ has the $k$-basis of the $\chi$ with $c_i \ge 0$.

*Step 3: the Mayer-Vietoris sequence.* We show $H^1(W_i, \mathcal{O}) = 0$ by induction on $i$. The set $W_0 = U_0$ is affine, so $H^1(W_0, \mathcal{O}) = 0$ [Har, Theorem III.3.5]. Let $i \ge 1$. The Mayer-Vietoris sequence for $W_i = W_{i-1} \cup U_i$ [Stacks, Tag 01EB] gives the exact sequence

$$\mathcal{O}(W_{i-1}) \oplus \mathcal{O}(U_i) \to \mathcal{O}(D(t_i)) \to H^1(W_i, \mathcal{O}) \to H^1(W_{i-1}, \mathcal{O}) \oplus H^1(U_i, \mathcal{O}).$$

The right group is 0 by induction and because $U_i$ is affine. So it suffices to show that each $\chi$ with $c_i \ge 0$ lies in $\mathcal{O}(W_{i-1})$ or in $\mathcal{O}(U_i)$. If $c_{i+1} \ge 0$, then $\chi \in \mathcal{O}(U_i)$. If $c_{i+1} < 0$, then the progression goes down, so $c_l \ge c_i \ge 0$ for each $l \le i$. Thus $\chi \in \mathcal{O}(U_j)$ for each $j \le i - 1$. The scheme $\tilde X$ is integral, so $\mathcal{O}(W_{i-1})$ is the intersection of the rings $\mathcal{O}(U_j)$ in the function field, and $\chi \in \mathcal{O}(W_{i-1})$. Thus $H^1(W_i, \mathcal{O}) = 0$. For $i = m - 1$ we get $W_{m-1} = \tilde X$ and $H^1(\tilde X, \mathcal{O}_{\tilde X}) = 0$.

3. The scheme $X$ is affine, and $\pi$ is a normal modification by part 1. By Proposition 2.1.9, part 1, the group $H^1(D, \mathcal{O}_D)$ is a quotient of $H^1(\tilde X, \mathcal{O}_{\tilde X}) = 0$.

4. By part 2, the resolution $\tilde X$ has $H^1 = 0$, which is the condition of Remark 2.1.4. $\square$

For $m = 2$ the proof is the computation of Example 2.3.7, part 3, with the two charts $U = U_1$ and $V = U_0$. Part 3 agrees with Corollary 2.1.10: each $E_i$ is a projective line, and two of them meet in at most one point. It also applies to the reduced fibre $D = E_1 \cup \dots \cup E_n$, which is a chain of lines. Two lines that meet in two points give a curve with $H^1 \ne 0$ (Exercise 3), so such a pair cannot occur in $\tilde X$.

**Example 2.1.12 (the cone over a smooth plane cubic).** Let $k$, $F$, $C$ and $X$ be as in Example 2.3.14, let $\pi : X' \to X$ be the blowup at the origin, and let $E$ be its exceptional curve with its reduced structure. Let $X_0, X_1, X_2$ be the homogeneous coordinates of $\mathbb{P}^2_k$ that correspond to $x, y, z$.

1. The projections of the three charts glue to a morphism $q : X' \to C$, and $q_* \mathcal{O}_{X'} \cong \bigoplus_{n \ge 0} \mathcal{O}_C(n)$ as $\mathcal{O}_C$-modules.
2. $H^1(X', \mathcal{O}_{X'}) \cong \bigoplus_{n \ge 0} H^1(C, \mathcal{O}_C(n)) = H^1(C, \mathcal{O}_C) \cong k$, and the restriction map $H^1(X', \mathcal{O}_{X'}) \to H^1(E, \mathcal{O}_E)$ is an isomorphism.
3. The sheaf $R^1 \pi_* \mathcal{O}_{X'}$ is the skyscraper sheaf $k$ at the origin, of length 1. The origin is not a rational singularity, and $E$ is not a projective line.

Lean: `Singularity.cubicCone_fermat_xChart`, `Singularity.cubicCone_three_xChart`, `Singularity.cubicCone_exceptional_ideal` (the equation of the $x$-chart for the two cubics, and the ideal $(x)$ of $E$ in it). The morphism $q$, the grading and the cohomology are not in Lean yet.

*Proof.* 1. Let $B_0 = k[y_1, z_1]/(F(1, y_1, z_1))$ be the ring of the affine curve $C \cap D_+(X_0)$, with $y_1 = X_1/X_0$ and $z_1 = X_2/X_0$. By the proof of Example 2.3.14, part 3, the $x$-chart of $X'$ is $V_0 = \operatorname{Spec} B_0[x]$, with $y = x y_1$ and $z = x z_1$. The same holds for the $y$-chart $V_1$ and the $z$-chart $V_2$, with rings $B_1[y]$ and $B_2[z]$. The projection $V_0 \to C \cap D_+(X_0)$ is given by $B_0 \subseteq B_0[x]$. On $V_0 \cap V_1$ the element $y_1 = y/x$ is a unit, so $V_0 \cap V_1 = \operatorname{Spec} B_{01}[x]$, where $B_{01} = B_0[y_1^{-1}]$ is the ring of $C \cap D_+(X_0 X_1)$. The two projections agree there, so they glue to $q$, and $q^{-1}(C \cap D_+(X_i)) = V_i$. Thus $q$ is affine. On $V_0$ we map $b x^n$ to the section $b X_0^n$ of $\mathcal{O}_C(n)$, for $b \in B_0$. On the overlap $y^n = y_1^n x^n$, and $y_1^n X_0^n = X_1^n$. So these maps agree on the overlaps, and they glue to an isomorphism $q_* \mathcal{O}_{X'} \cong \bigoplus_{n \ge 0} \mathcal{O}_C(n)$.

2. The scheme $X'$ is separated, so the Čech complex of the affine cover $\{V_0, V_1, V_2\}$ computes $H^1(X', \mathcal{O}_{X'})$ [Har, Theorem III.4.5]. By part 1, this complex is the direct sum over $n \ge 0$ of the Čech complexes of $\mathcal{O}_C(n)$ for the cover $\{C \cap D_+(X_i)\}$ of $C$, and the differentials keep the degree $n$. Thus $H^1(X', \mathcal{O}_{X'}) = \bigoplus_{n \ge 0} H^1(C, \mathcal{O}_C(n))$. The exact sequence $0 \to \mathcal{O}_{\mathbb{P}^2}(n - 3) \to \mathcal{O}_{\mathbb{P}^2}(n) \to \mathcal{O}_C(n) \to 0$ gives the exact sequence

$$H^1(\mathbb{P}^2, \mathcal{O}(n)) \to H^1(C, \mathcal{O}_C(n)) \to H^2(\mathbb{P}^2, \mathcal{O}(n - 3)).$$

By [Har, Theorem III.5.1], the left group is 0 for each $n$, and the right group is 0 for $n - 3 \ge -2$, that is, for $n \ge 1$. So $H^1(C, \mathcal{O}_C(n)) = 0$ for $n \ge 1$, and for $n = 0$ we get $H^1(C, \mathcal{O}_C) \cong k$, as in the proof of Example 2.3.14, part 1. The curve $E$ is $V(x)$ in $V_0$, and the map $\mathcal{O}_{X'} \to \mathcal{O}_E$ is the projection to the summand of degree 0. So the restriction map on $H^1$ is the projection to the summand $H^1(C, \mathcal{O}_C)$, and it is an isomorphism.

3. The elements $x, y, z$ have degree 1, so they map $H^1(C, \mathcal{O}_C)$ to the summand of degree 1, which is 0. Thus the maximal ideal $\mathfrak{m} = (x, y, z)$ kills $H^1(X', \mathcal{O}_{X'})$, and this is a module of length 1 over $A = k[x, y, z]/(F)$. Since $X$ is affine, $R^1 \pi_* \mathcal{O}_{X'}$ is the sheaf that corresponds to this module [Har, Proposition III.8.5]. It is the skyscraper sheaf $k$ at the origin. The blowup $\pi$ is a normal modification, by the proof of Example 2.3.14, part 4. So $\operatorname{Spec} A$ does not have rational singularities, and by flat base change, as in the proof of Lemma 2.1.8, neither does $\mathcal{O}_{X,0}$. The curve $E \cong C$ has $H^1(E, \mathcal{O}_E) \cong k$, so it is not a projective line. $\square$

The grading explains the difference with Example 2.1.11. For the cone over a conic, which is the case $m = 2$ of Example 2.1.11, the same argument gives $\bigoplus_{n \ge 0} H^1(\mathbb{P}^1, \mathcal{O}(2n)) = 0$. For the cone over a cubic the summand of degree 0 is the group $H^1$ of the curve $C$ itself, which is $k$ because $C$ has genus 1. For a plane curve of degree $d$ more summands appear (Exercise 4). For the ring $A$ of Example 2.1.12, the integer $N$ of Theorem 2.1.6 is at least 1.

### Exercises

1. Let $A$ be a regular local ring of dimension 2. Show that $A$ has a rational singularity. Hint: let $f : Y \to \operatorname{Spec} A$ be a normal modification. By Lemma 2.1.2, part 2, $f$ is an isomorphism over the punctured spectrum. By [Stacks, Tag 0AHI], some sequence of blowups $X_r \to \dots \to X_0 = \operatorname{Spec} A$ in closed points factors through $Y$. Each $X_j$ is regular by Theorem 1.1.7. By [Stacks, Tag 0AGS, part 2] with $n = 0$ and flat base change, $R^1 g_* \mathcal{O} = 0$ for each blowup $g : X_{j+1} \to X_j$. Use the exact sequence in the proof of Proposition 2.1.7 twice: first to get $H^1(X_r, \mathcal{O}) = 0$, and then to embed $H^1(Y, \mathcal{O}_Y)$ in $H^1(X_r, \mathcal{O})$. This is [Stacks, Tag 0B4Q].
2. In the situation of Example 2.1.11, show that $H^0(\tilde X, \mathcal{O}_{\tilde X}) = k[x, y, z]/(xy - z^m)$, and check Lemma 2.1.2, part 1, in this case. Hint: a monomial $\chi$ is regular on $\tilde X$ if and only if $c_j \ge 0$ for each $j$, that is, $c_0 \ge 0$ and $c_m \ge 0$. The map $\chi \mapsto (c_0, c_m)$ is injective, and $c_m \equiv c_0 \pmod m$. The pairs $(a, b)$ with $a, b \ge 0$ and $a \equiv b \pmod m$ are generated by $(m, 0)$, $(0, m)$ and $(1, 1)$, which are the pairs of $x$, $y$ and $z$. For $m = 2$ this is Example 2.3.7, part 3.
3. Let $\kappa$ be an algebraically closed field, let $Y$ be a normal modification of $\operatorname{Spec} A$ as in Corollary 2.1.10, and let $C, C' \subseteq Y$ be two curves over the closed point with $C \cong C' \cong \mathbb{P}^1_\kappa$. Assume that $C \cap C'$ is two reduced points. Show that the reduced curve $D = C \cup C'$ has $H^1(D, \mathcal{O}_D) \cong \kappa$. Deduce that this configuration does not occur over a rational singularity, and compare with Corollary 2.1.10, part 2. Hint: use the exact sequence $0 \to \mathcal{O}_D \to \mathcal{O}_C \oplus \mathcal{O}_{C'} \to \mathcal{O}_{C \cap C'} \to 0$ from the proof of Corollary 2.1.10. On global sections the map $\kappa \oplus \kappa \to \kappa \oplus \kappa$ is $(a, b) \mapsto (a - b, a - b)$, and $H^1(C, \mathcal{O}_C) = H^1(C', \mathcal{O}_{C'}) = 0$.
4. Let $k$ be an algebraically closed field, let $d \ge 2$, let $C \subseteq \mathbb{P}^2_k$ be a regular plane curve of degree $d$, and let $X$ be the affine cone over $C$. Show that the blowup $X'$ of the origin is regular, and that $\ell(H^1(X', \mathcal{O}_{X'})) = \sum_{n=0}^{d-3} \binom{d-1-n}{2} = \binom{d}{3}$. Check the values 0, 1 and 4 for $d = 2, 3, 4$. Hint: follow the proof of Example 2.1.12. The sequence $0 \to \mathcal{O}(n - d) \to \mathcal{O}(n) \to \mathcal{O}_C(n) \to 0$ and [Har, Theorem III.5.1] give $H^1(C, \mathcal{O}_C(n)) \cong H^2(\mathbb{P}^2, \mathcal{O}(n - d))$ for $n \ge 0$, of dimension $\binom{d-n-1}{2}$. Use $\sum_{j=2}^{d-1} \binom{j}{2} = \binom{d}{3}$.
5. Show that the origin of $X_m = V(xy - z^m)$ is a rational singularity in the sense of Definition 2.1.3, without the fact of Remark 2.1.4. Hint: let $Y \to X_m$ be a normal modification. By [Stacks, Tag 0BBT], some sequence of normalized blowups $Y_r \to \dots \to Y_0 = X_m$ in closed points factors through $Y$. By Proposition 2.3.2, parts 1 and 3, and Lemma 2.2.5, each closed point of each $Y_j$ is regular or has a neighbourhood isomorphic to a neighbourhood of the origin of some $X_l$ with $l \ge 2$. For a regular point use Exercise 1. For the origin of $X_l$, the blowup $X'_l$ is normal, and $H^1(X'_l, \mathcal{O})$ embeds in $H^1(\tilde X_l, \mathcal{O}) = 0$ by the exact sequence in the proof of Proposition 2.1.7 and Example 2.1.11. Conclude as in Exercise 1.

### Notes and references

Rational singularities of surfaces go back to Artin, for surfaces over a field. Lipman developed the theory for two-dimensional normal local rings, and [Lip78] uses it for the resolution. The definition we use, with all normal modifications, avoids the need for a resolution in the definition. Theorem 2.1.6 and Proposition 2.1.7 together give a normal modification of $\operatorname{Spec} A$ with only rational singularities. Section 2.2 explains how Lipman connects this with the process of Theorem 2.2.1. Proposition 2.1.9 and Corollary 2.1.10 are short consequences of the vanishing of $H^2$ in Lemma 2.1.2. They are the first steps of the study of the exceptional curves of a rational singularity. Definition 2.1.3 is [Stacks, Tag 0B4N, part 1], for a local ring. The exact sequence in the proof of Proposition 2.1.7 is [Stacks, Tag 0AXF], and Proposition 2.1.7 is the first step of [Stacks, Tag 0B4P]. Lemma 2.1.5 is close to [Stacks, Tag 0BG0]. Example 2.1.11 is the classical computation for the rational double point $A_n$, done here with the charts of Proposition 2.3.10. Exercise 1 is [Stacks, Tag 0B4Q]. Example 2.1.12 and Exercise 4 compute $H^1$ of the cone over a plane curve with the grading of [Har, Theorem III.5.1]. For the full theory see [Lip78], [Art86] and the chapter "Resolution of Surfaces" of [Stacks, Tag 0ADW].
