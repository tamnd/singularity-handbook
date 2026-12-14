---
title: Fields of definition and the separable hull
nodes: [SG0V102301, SG0V102302, SG0V102303, SG0V102304, SG0V102305, SG0V102306]
sources: [Stacks, Mat, EGA4, Mac39, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Fields of definition and the separable hull

A scheme of finite type over a field $K$ is given by finitely many polynomials and finitely many gluing maps, so it is defined over every subfield of $K$ that contains their coefficients. If $X = X_0 \times_{K_0}K$ for a subfield $K_0$ and $X_0$ has a strong resolution, base change gives a blowup of $X$, and the question is whether it is still a strong resolution. This section proves that it is when $K/K_0$ is separable (Theorem 23.1.4), and shows by an example that it can fail otherwise. It then introduces the smallest subfield of $K$ that contains a given set and over which $K$ is separable, the separable hull. This is the natural place to look for a field of definition, and the next two sections ask when it is F-finite.

Throughout the chapter $p$ is a prime and all fields have characteristic $p$. Recall from Definition 3.2.2 that $K/E$ is *separable*, or that $E$ is *separably placed* in $K$, if $E$ and $K^p$ are linearly disjoint over $E^p$: every family of elements of $E$ that is linearly independent over $E^p$ stays linearly independent over $K^p$. By the Mac Lane criterion (Theorem 3.2.7) this holds if and only if $K \otimes_EE^{1/p}$ is reduced, if and only if some (equivalently every) $p$-basis of $E$ stays $p$-independent in $K$. The definition does not ask $K/E$ to be algebraic or finitely generated.

### Resolution over a field

**Definition 23.1.1 (resolution over a field).** Let $K$ be a field and $n \ge 0$. We write $\mathrm{Res}_n(K)$ for the assertion: every reduced separated scheme $X$ of finite type over $K$ with $\dim X \le n$ has a strong resolution by one blowup in the sense of Definition 1.2.5, that is, a coherent ideal $J \subseteq \mathcal O_X$ such that $V(J) \subseteq \operatorname{Sing}X$, $W = \operatorname{Bl}_JX$ is regular and $\pi^{-1}(V(J))$ is an snc divisor on $W$, where $\pi \colon W \to X$ is the blowup.

Node: SG0V102301 · Lean: `Singularity.ResolutionOver`

By Proposition 1.2.8, a strong resolution has $V(J) = \operatorname{Sing}X$, is an isomorphism over $\operatorname{Reg}X$ and is a resolution and a log resolution of $X$; so $\pi^{-1}(\operatorname{Sing}X)$ is an snc divisor. The main theorem over F-finite fields is stated for pairs (Definition 8.1.3); applied to the pair $(X, \operatorname{Sing}X)$ it gives $\mathrm{Res}_n(k)$ for an F-finite field $k$ [under Statements M, F, C and P and a positive answer to Question 8.4.3]{.unproved latex-cmd="hbwarn"} (Theorem 1.6.4(2), which is Theorem 22.1.1(2)). The passage to other fields is cleanest for one scheme at a time, which is why this chapter works with $\mathrm{Res}_n$. Two remarks on the definition. First, $\mathrm{Res}_1(K)$ holds for every field $K$: for a reduced separated curve the normalization is the blowup of the conductor, and this is a strong resolution (Exercise 23.5.12). Second, $\mathrm{Res}_n(K)$ asks for a regular $W$, not for a $W$ smooth over $K$, and over an imperfect field the stronger request is false: the curve $y^2 = x^3 + t$ over $\mathbb F_3(t)$ of Example 1.1.7 is regular and not smooth, and by Remark 1.2.6 the identity is its only strong resolution.

### Separable extensions in towers

The following facts about towers are used throughout the chapter. Part (c) is the computational form of linear disjointness: a separably placed subfield contains the coefficients of its elements in any $p$-independent set that it contains.

**Lemma 23.1.2 (separably placed subfields).** Let $k \subseteq E \subseteq K$ be fields.

(a) If $K/k$ is separable, then $E/k$ is separable.

(b) If $E/k$ and $K/E$ are separable, then $K/k$ is separable.

(c) Let $E$ be separably placed in $K$, let $B_0 \subseteq E$ be a finite set that is $p$-independent in $K$, and let $z \in E$ have an expression $z = \sum_\alpha c_\alpha^pb^\alpha$ with $c_\alpha \in K$, where $\alpha$ runs over the exponents with $0 \le \alpha_b < p$ for $b \in B_0$ and $b^\alpha = \prod_{b \in B_0}b^{\alpha_b}$. Then every $c_\alpha$ lies in $E$.

Node: SG0V102302 · Lean: in parts, below

Lean: part (a) is `Singularity.IsSeparablyPlaced.comap`, part (b) is `Singularity.IsSeparablyPlaced.trans` and part (c) is `Singularity.mem_of_expansion`.

*Proof.* (a) Let $(e_i)$ be a family in $k$ that is linearly independent over $k^p$. It stays independent over $K^p$, hence over the subfield $E^p \subseteq K^p$.

(b) Let $B$ be a $p$-basis of $k$. By Theorem 3.2.7 applied to $E/k$, $B$ is $p$-independent in $E$ and extends to a $p$-basis $B'$ of $E$. By Theorem 3.2.7 applied to $K/E$, $B'$ is $p$-independent in $K$, hence so is $B \subseteq B'$, and Theorem 3.2.7(iii) shows that $K/k$ is separable.

(c) The monomials $b^\alpha$ are linearly independent over $K^p$, hence over $E^p$. The family consisting of $z$ and the $b^\alpha$ is linearly dependent over $K^p$, by the given expression. By linear disjointness it is linearly dependent over $E^p$: there are $\mu, \mu_\alpha \in E^p$, not all zero, with $\mu z + \sum_\alpha\mu_\alpha b^\alpha = 0$. If $\mu = 0$, the $b^\alpha$ would be dependent over $E^p$; so $\mu \ne 0$ and $z = \sum_\alpha\nu_\alpha b^\alpha$ with $\nu_\alpha = -\mu_\alpha/\mu \in E^p$. Since the $b^\alpha$ are independent over $K^p$, comparing with $z = \sum_\alpha c_\alpha^pb^\alpha$ gives $c_\alpha^p = \nu_\alpha \in E^p$, and since Frobenius is injective, $c_\alpha \in E$. $\square$

Part (a) has no converse in the other direction: $K/E$ need not be separable when $K/k$ and $E/k$ are. For instance, with $k = \mathbb F_p$, $K = \mathbb F_p(s, t)$ and $E = \mathbb F_p(s, t^p)$, both $E/k$ and $K/k$ are separable because $\mathbb F_p$ is perfect, while the $p$-basis $\{s, t^p\}$ of $E$ is not $p$-independent in $K$. Part (c) is used three times below: for the hull in $\mathbb F_p((s))$ (Worked example 23.1.8), for fields of definition that are finitely generated (Proposition 23.2.9) and for the field outside class (FU) (Theorem 23.3.3).

### Fields of definition

**Proposition 23.1.3 (fields of definition).** Let $X$ be a reduced separated scheme of finite type over a field $K$. There is a finite set $S \subseteq K$ such that for every subfield $E \subseteq K$ with $S \subseteq E$ there is a scheme $X_E$ of finite type over $E$ with $X_E \times_EK \cong X$ over $K$. Every scheme $X_E$ of finite type over a subfield $E$ with $X_E \times_EK \cong X$ is reduced and separated, and $\dim X_E = \dim X$.

Node: SG0V102303 · Lean: in parts, below

Lean: the existence of $X_E$ is `Singularity.exists_model_over_subfield`, from A.6.1 for separated schemes, `Singularity.schemeOverFilteredUnion_of_isSeparated`, and the claim on every such $X_E$ is `Singularity.isVariety_of_isPullback_specOfSubfield`, which uses the dimension claim of A.6.4, proved as `Singularity.krullDimBaseChangeField_holds`. Appendix A.6.2 is proved.

*Proof.* *Existence.* The field $K$ is the union of the directed family of its subfields $K_i$ that are finitely generated over $\mathbb F_p$, so $\operatorname{Spec}K = \lim_i\operatorname{Spec}K_i$, a limit of affine schemes along affine transition maps. Since $K$ is Noetherian, $X$ is of finite presentation over $K$. By [Stacks, Tag 01ZM] there are an index $i$ and a scheme $X_i$ of finite presentation over $K_i$ with $X_i \times_{K_i}K \cong X$. Let $S$ be a finite set of generators of $K_i$ over $\mathbb F_p$. If $E \supseteq S$, then $E \supseteq K_i$, and $X_E = X_i \times_{K_i}E$ satisfies $X_E \times_EK = X_i \times_{K_i}K \cong X$. Concretely, $S$ consists of the coefficients of the equations of a finite affine cover of $X$ and of the gluing data; compare [EGA4, 8.8.2 and 8.10.5].

*Reduced.* Let $\operatorname{Spec}A \subseteq X_E$ be an affine open. Its preimage in $X$ is $\operatorname{Spec}(A \otimes_EK)$, which is reduced. Since $K$ is a free $E$-module with a basis containing $1$, the map $A \to A \otimes_EK$, $a \mapsto a \otimes 1$, is injective. A subring of a reduced ring is reduced, so $A$ is reduced.

*Separated.* The morphism $\operatorname{Spec}K \to \operatorname{Spec}E$ is flat, surjective and quasi-compact, and $X_E \times_EK \to \operatorname{Spec}K$ is separated. Being separated is local on the base for the fpqc topology [Stacks, Tag 02KU], so $X_E \to \operatorname{Spec}E$ is separated.

*Dimension.* For a finitely generated $E$-algebra $A$ we have $\dim(A \otimes_EK) = \dim A$ [Stacks, Tag 00P3]. If $X_E$ is covered by finitely many affine opens $\operatorname{Spec}A_j$, then $X$ is covered by the affine opens $\operatorname{Spec}(A_j \otimes_EK)$, and $\dim X = \max_j\dim(A_j \otimes_EK) = \max_j\dim A_j = \dim X_E$. $\square$

### Separable descent of resolutions

**Theorem 23.1.4 (separable descent of resolutions).** Let $K_0 \subseteq K$ be fields with $K/K_0$ separable, let $X_0$ be a reduced separated scheme of finite type over $K_0$, let $X = X_0 \times_{K_0}K$ and let $q \colon X \to X_0$ be the projection.

1. $X$ is reduced, separated and of finite type over $K$, $\dim X = \dim X_0$, and $\operatorname{Sing}X = q^{-1}(\operatorname{Sing}X_0)$.
2. Let $J_0$ be a strong resolution of $X_0$, with blowup $\pi_0 \colon W_0 = \operatorname{Bl}_{J_0}X_0 \to X_0$. Then $J = J_0\mathcal O_X$ is a strong resolution of $X$, and $\operatorname{Bl}_JX \to X$ is the base change $\pi_0 \times_{K_0}K \colon W_0 \times_{K_0}K \to X$.

The field $K_0$ need not be finitely generated, and $K/K_0$ need not be algebraic.

Node: SG0V102304 · Lean: in parts, below

Lean: part (1) is `Singularity.isVariety_baseChange_of_separable`, with A.6.3 proved in the case used, `Singularity.separableGeometricallyRegular_holds`, and A.6.4 proved, `Singularity.reducedBaseChangeSeparable_holds`, and part (2) is `Singularity.strongResolution_baseChange_of_separable`, again with `Singularity.separableGeometricallyRegular_holds`; A.6.5 is proved for locally Noetherian schemes, as `Singularity.blowupFlatBaseChange_holds`.

*Idea of the proof.* A separable field extension is geometrically regular: $L \otimes_{K_0}K$ is regular for every finitely generated extension $L/K_0$. So $q$ and the projection $W_0 \times_{K_0}K \to W_0$ are flat with regular fibres. Regularity goes up along flat local maps with regular closed fibre and comes down along all flat local maps, so the singular locus of $X$ is the preimage of that of $X_0$, and $W$ is regular. Blowing up commutes with flat base change. For the snc condition, a regular system of parameters downstairs extends to one upstairs by parameters of the fibre, and the boundary stays reduced because a separable base change keeps reducedness.

*Proof.* *Step 1: the fibres are regular.* By Theorem 3.2.7(ii), $K \otimes_{K_0}K_0^{1/p}$ is reduced, so $K/K_0$ is separable in the sense of [Stacks, Tag 0322]. By [Stacks, Tag 07EQ] the ring map $K_0 \to K$ is regular, which by definition [Stacks, Tag 07BZ] means that the $K_0$-algebra $K$ is geometrically regular. By [Stacks, Tags 0381 and 0382] this says that $L \otimes_{K_0}K$ is a regular ring for every finitely generated field extension $L/K_0$. Now let $Y_0$ be any scheme of finite type over $K_0$, $Y = Y_0 \times_{K_0}K$, $q_Y \colon Y \to Y_0$ the projection, and $y_0 \in Y_0$. The residue field $\kappa(y_0)$ is a finitely generated extension of $K_0$, so the fibre $q_Y^{-1}(y_0) = \operatorname{Spec}(\kappa(y_0) \otimes_{K_0}K)$ is a nonempty regular scheme. In particular $q_Y$ is surjective. It is flat, as a base change of $\operatorname{Spec}K \to \operatorname{Spec}K_0$.

*Step 2: regularity goes up and down.* Keep the notation of Step 1, and let $y \in Y$ lie over $y_0$. Choose an affine open $\operatorname{Spec}A \ni y_0$, so that $y$ is a prime $\mathfrak P$ of $A \otimes_{K_0}K$ over a prime $\mathfrak p$ of $A$. The map $\mathcal O_{Y_0,y_0} = A_{\mathfrak p} \to (A \otimes_{K_0}K)_{\mathfrak P} = \mathcal O_{Y,y}$ is a flat local homomorphism of Noetherian local rings, since $A \otimes_{K_0}K$ is a free $A$-module. Its closed fibre $\mathcal O_{Y,y}/\mathfrak p\mathcal O_{Y,y}$ is the local ring at $y$ of the fibre $q_Y^{-1}(y_0)$, a localization of $\kappa(y_0) \otimes_{K_0}K$, so it is regular by Step 1. By [Mat, Theorem 23.7] (see also [Stacks, Tags 031E and 07NG]), $\mathcal O_{Y,y}$ is regular if and only if $\mathcal O_{Y_0,y_0}$ is regular: if $\mathcal O_{Y_0,y_0}$ is regular, so is $\mathcal O_{Y,y}$ because the closed fibre is regular, and if $\mathcal O_{Y,y}$ is regular, so is $\mathcal O_{Y_0,y_0}$ by flatness. Since $q_Y$ is surjective, $\operatorname{Sing}Y = q_Y^{-1}(\operatorname{Sing}Y_0)$, and $Y$ is regular if and only if $Y_0$ is.

For $Y_0 = X_0$ this is the last assertion of (1). The rest of (1): $X$ is of finite type and separated over $K$ as a base change; it is reduced because $K/K_0$ is separable and $X_0$ is reduced [Stacks, Tag 030U], applied to the rings of an affine cover; and $\dim X = \dim X_0$ by [Stacks, Tag 00P3], as in the proof of Proposition 23.1.3.

*Step 3: the blowup.* Since $q$ is flat, blowing up commutes with base change along $q$ [Stacks, Tag 0805]: the blowup of $X$ in the inverse image of the closed subscheme $V(J_0)$, whose ideal is $J = J_0\mathcal O_X$, is $W = W_0 \times_{X_0}X = W_0 \times_{K_0}K$, and $\pi \colon W \to X$ is the base change of $\pi_0$. The ideal $J$ is coherent, being of finite type on the Noetherian scheme $X$. Condition (a) of Definition 1.2.5 holds: $V(J) = q^{-1}(V(J_0)) \subseteq q^{-1}(\operatorname{Sing}X_0) = \operatorname{Sing}X$ by (1). The scheme $W_0$ is of finite type over $K_0$, since $\pi_0$ is projective over every affine open subset of $X_0$, hence proper (Proposition 6.1.4(1)), and it is regular. Step 2 for $Y_0 = W_0$ shows that $W$ is regular, which is condition (b). Let $q' \colon W \to W_0$ be the projection.

*Step 4: the boundary is reduced.* Let $D_0 = \pi_0^{-1}(V(J_0))$ and $D = \pi^{-1}(V(J))$. Since $\pi$ and $q'$ are the base changes of $\pi_0$ and $q$, we have $D = \pi^{-1}(q^{-1}(V(J_0))) = q'^{-1}(D_0)$. Give $D_0$ its reduced structure, with ideal $\mathcal I_0$. On an affine open $\operatorname{Spec}R$ of $W_0$, the closed subscheme $D_0 \times_{K_0}K$ of $W$ is $\operatorname{Spec}((R/\mathcal I_0) \otimes_{K_0}K)$, which is reduced by [Stacks, Tag 030U] because $K/K_0$ is separable. Its underlying set is $q'^{-1}(D_0) = D$. So $\mathcal I_0\mathcal O_W$ is the ideal of $D$ with its reduced structure.

*Step 5: the snc condition.* Let $w \in D$ and $w_0 = q'(w) \in D_0$. Put $A = \mathcal O_{W_0,w_0}$ and $B = \mathcal O_{W,w}$, with maximal ideals $\mathfrak m_A$ and $\mathfrak m_B$. Since $D_0$ is an snc divisor, there are a regular system of parameters $z_1, \dots, z_d$ of $A$ and $1 \le r \le d$ with $\mathcal I_{0,w_0} = (z_1\cdots z_r)A$. By Step 2, $A \to B$ is a flat local homomorphism whose closed fibre $F = B/\mathfrak m_AB$ is a regular local ring, say of dimension $e$. By the dimension formula for flat local homomorphisms [Mat, Theorem 15.1], $\dim B = d + e$. Choose $u_1, \dots, u_e \in B$ whose images form a regular system of parameters of $F$. Then $\mathfrak m_B = \mathfrak m_AB + (u_1, \dots, u_e)B = (z_1, \dots, z_d, u_1, \dots, u_e)B$, so the $d + e = \dim B$ elements $z_1, \dots, z_d, u_1, \dots, u_e$ form a regular system of parameters of $B$. By Step 4 the ideal of $D$ at $w$ is $\mathcal I_{0,w_0}B = (z_1\cdots z_r)B$. This is condition 1 of Definition 1.2.1 at $w$.

For condition 2, let $Z_{0,1}, \dots, Z_{0,c}$ be the irreducible components of $D_0$, each regular with its reduced structure. The closed subscheme $T_j = Z_{0,j} \times_{K_0}K$ of $W$ has underlying set $q'^{-1}(Z_{0,j})$, and it is regular by Step 2 applied to $Y_0 = Z_{0,j}$. Let $Z$ be an irreducible component of $D = \bigcup_jq'^{-1}(Z_{0,j})$. Being irreducible, $Z$ lies in some $q'^{-1}(Z_{0,j})$, and it is an irreducible component of it, since an irreducible closed subset of $q'^{-1}(Z_{0,j})$ containing $Z$ lies in $D$. The local rings of the regular scheme $T_j$ are domains, so no point of $T_j$ lies on two irreducible components; the finitely many components of $T_j$ are therefore pairwise disjoint, closed, and hence also open in $T_j$. So $Z$ is an open and closed subscheme of $T_j$. As a subscheme of the reduced scheme $T_j$ it is reduced, so it is $Z$ with its reduced structure, and it is regular. Thus $D$ is an snc divisor on $W$, which is condition (c). $\square$

Separability is used three times: for the regular fibres (Step 1), for the reducedness of $X$ (Step 2) and for the reducedness of the boundary (Step 4). The hypotheses that $X_0$ is reduced and separated are used only so that $X_0$ is in the range of Definition 23.1.1; Definition 1.2.5 needs $X_0$ reduced. The next example shows that separability cannot be dropped.

**Example 23.1.5 (separability is needed).** Let $p$ be odd, $K_0 = \mathbb F_p(t)$, and $X_0 = V(f) \subseteq \mathbb A^2_{K_0}$ with $f = y^2 - x^p - t$. For $p = 3$ this is the twisted cusp of Example 1.1.7.

*$X_0$ is regular.* At a point of $X_0$ where $y \ne 0$ in the residue field, the partial derivative $\partial f/\partial y = 2y$ is a unit, so $X_0$ is smooth there by the Jacobian criterion, hence regular. If $y = 0$ at a point of $X_0$, then also $x^p + t = 0$ there, so the point is the prime $\mathfrak m = (y, x^p + t)$ of $K_0[x, y]$. The polynomial $x^p + t$ is irreducible over $K_0$, because $-t$ is not a $p$-th power in $K_0$ (Proposition 3.1.4(b)), so $\mathfrak m$ is a maximal ideal and $K_0[x, y]_{\mathfrak m}$ is a regular local ring of dimension $2$ with regular system of parameters $y, x^p + t$. Now $f = y^2 - (x^p + t) \equiv -(x^p + t) \pmod{\mathfrak m^2}$, so $f \notin \mathfrak m^2$, and $\mathcal O_{X_0,\mathfrak m} = K_0[x, y]_{\mathfrak m}/(f)$ is regular [Mat, Theorem 14.2]. So $X_0$ is regular, reduced and separated, and the unit ideal is a strong resolution of $X_0$; its blowup is the identity.

*After an inseparable base change.* Let $K = K_0(u)$ with $u^p = t$, a purely inseparable extension of degree $p$, and $X = X_0 \times_{K_0}K$. Over $K$, $f = y^2 - (x + u)^p$. At the $K$-rational point $P = (x + u, y)$ of $X$ we have $y^2 \in P^2$ and $(x + u)^p \in P^p \subseteq P^2$, so $f \in P^2$. Hence the maximal ideal of $\mathcal O_{X,P} = K[x, y]_P/(f)$ needs two generators, while $\dim\mathcal O_{X,P} = 1$, and $X$ is singular at $P$. The base change of the strong resolution of $X_0$ is the identity of $X$, which is not a strong resolution. The extension $K/K_0$ is not separable: the $p$-basis $\{t\}$ of $K_0$ lies in $K^p$.

### The separable hull

Theorem 23.1.4 turns the search for a resolution over $K$ into the search for a good field of definition: a subfield that contains the coefficients of $X$ and over which $K$ is separable. The smallest candidate is the following.

**Definition 23.1.6 (the separable hull).** Let $K$ be a field and $S \subseteq K$ a subset. The *separable hull* $C_K(S)$ of $S$ in $K$ is the smallest subfield of $K$ that contains $S$ and is separably placed in $K$.

Node: SG0V102305 · Lean: `Singularity.sepHull`

The hull exists by Proposition 23.1.7. If any subfield $E \supseteq S$ with $K/E$ separable is F-finite, then so is $C_K(S)$ (Proposition 23.2.6); so the hull decides whether the coefficients of $X$ lie in an F-finite separably placed subfield. Example: $C_{\mathbb F_p((s))}(\{s\}) = \mathbb F_p(s)$. Indeed $\{s\}$ is a $p$-basis of $\mathbb F_p(s)$ and of $\mathbb F_p((s))$ (Section 3.2), so $\mathbb F_p(s)$ is separably placed in $\mathbb F_p((s))$ by Theorem 3.2.7(iii), and it is the smallest subfield containing $s$. Non-example: for $y \in \mathbb F_p[[s]]$ transcendental over $\mathbb F_p(s)$, the field $\mathbb F_p(s, y)$ is not $C_{\mathbb F_p((s))}(\{s, y\})$, because it is not separably placed: $\{s, y\}$ is a $p$-basis of $\mathbb F_p(s, y)$ (Theorem 3.2.4(a)), but $y \in \mathbb F_p((s)) = \mathbb F_p((s))^p(s)$, so $\{s, y\}$ is not $p$-independent in $\mathbb F_p((s))$. Worked example 23.1.8 computes the hull.

The proof of existence rests on a description of separable placement by linear algebra. For a subfield $E \subseteq K$ and a finite family $e = (e_1, \dots, e_m)$ of elements of $E$, let
$$W_e = \Big\{(\lambda_1, \dots, \lambda_m) \in (K^p)^m : \sum_i\lambda_ie_i = 0\Big\},$$
the $K^p$-space of linear relations among the $e_i$. It depends on $e$ and $K$, not on $E$. Recall that a subspace of $F^m$, for a field $F$, has a unique basis in reduced row echelon form, and that if the subspace is spanned by vectors with entries in a subfield $F_1 \subseteq F$, Gaussian elimination applied to these vectors runs inside $F_1$ and produces this basis; so the subspace is spanned by vectors with entries in $F_1$ if and only if its reduced row echelon basis has entries in $F_1$.

**Proposition 23.1.7 (existence and first properties of the hull).** Let $K$ be a field and $S \subseteq K$.

(a) The intersection of a nonempty family of subfields of $K$ that are separably placed in $K$ is separably placed in $K$. Hence $C_K(S)$ exists: it is the intersection of all separably placed subfields of $K$ that contain $S$.

(b) If $S$ is countable, then $C_K(S)$ is countable.

(c) $C_{C_K(S)}(S) = C_K(S)$.

Node: SG0V102306 · Lean: `Singularity.sepHull_spec`

Lean: part (a), with `Singularity.isSeparablyPlaced_sInf`. Part (b) is `Singularity.countable_sepHull` and part (c) is `Singularity.sepHull_sepHull`.

*Proof.* *Step 1: a criterion.* A subfield $E \subseteq K$ is separably placed in $K$ if and only if for every finite family $e$ in $E$ the reduced row echelon basis of $W_e$ has all its entries in $E^p$. By the remark before the proposition, the condition says that each $W_e$ is spanned by vectors in $(E^p)^m$. Suppose $E$ is separably placed and $e = (e_1, \dots, e_m)$. Renumbering, let $e_1, \dots, e_k$ be a maximal subfamily that is linearly independent over $E^p$, and write $e_j = \sum_{i \le k}c_{ji}e_i$ with $c_{ji} \in E^p$ for $j > k$. By linear disjointness $e_1, \dots, e_k$ are independent over $K^p$, so $\dim W_e = m - k$, and the $m - k$ relations $e_j - \sum_{i \le k}c_{ji}e_i = 0$, which have entries in $E^p$ and are independent, span $W_e$. Conversely, suppose each $W_e$ is spanned by vectors in $(E^p)^m$. If $e$ is linearly independent over $E^p$, then $W_e \cap (E^p)^m = 0$, so $W_e = 0$ and $e$ is independent over $K^p$; thus $E$ is separably placed.

*Step 2: (a).* Let $(E_\gamma)$ be a nonempty family of separably placed subfields and $T = \bigcap_\gamma E_\gamma$. Let $e$ be a finite family in $T$ and $c$ an entry of the reduced row echelon basis of $W_e$. By Step 1, $c \in E_\gamma^p$ for every $\gamma$, that is, $c^{1/p} \in E_\gamma$ for every $\gamma$, where $c^{1/p}$ is the unique $p$-th root of $c$ in $K$. So $c^{1/p} \in T$ and $c \in T^p$. By Step 1, $T$ is separably placed. The field $K$ is separably placed in itself and contains $S$, so the family of separably placed subfields containing $S$ is not empty, and its intersection is the smallest such subfield.

*Step 3: a construction from below, and (b).* For a subfield $E \subseteq K$ let $\Phi(E)$ be the subfield generated over $E$ by the elements $c^{1/p}$, where $c$ runs over the entries of the reduced row echelon bases of the spaces $W_e$ for all finite families $e$ in $E$. Put $E_0 = \mathbb F_p(S)$, $E_{j+1} = \Phi(E_j)$ and $C = \bigcup_jE_j$, an increasing union of fields, hence a field. A finite family in $C$ lies in some $E_j$, and the $p$-th roots of the entries of its echelon basis lie in $E_{j+1} \subseteq C$; so $C$ is separably placed by Step 1, and $C_K(S) \subseteq C$. Conversely, if $D \supseteq S$ is separably placed, then $D \supseteq E_0$, and if $D \supseteq E_j$, then Step 1 applied to the families in $E_j$, which are families in $D$, gives $D \supseteq E_{j+1}$. So $C = C_K(S)$. If $S$ is countable, then $E_0$ is countable, and if $E_j$ is countable, it has countably many finite families, each contributing finitely many entries; so every $E_j$ is countable, and so is $C$.

*Step 4: (c).* Write $C = C_K(S)$. It is separably placed in itself and contains $S$, so $C_C(S) \subseteq C$. Let $D$ be a subfield with $S \subseteq D \subseteq C$ and $C/D$ separable. Since $K/C$ is separable, Lemma 23.1.2(b) shows that $K/D$ is separable, so $D \supseteq C$ by minimality of $C$. Hence $C_C(S) = C$. $\square$

The construction of Step 3 is the one used in computations: one adjoins, again and again, the $p$-th roots that linear disjointness forces. The hull is monotone in $S$, and $C_K(S) = K$ when $S$ generates $K$. If $K$ is perfect, then $K^p = K$, and Step 1 shows that a subfield is separably placed exactly when it is perfect; so $C_K(S)$ is the perfect closure of $\mathbb F_p(S)$ in $K$ (Exercise 23.5.5).

**Worked example 23.1.8 (a hull in a Laurent series field).** Let $K = \mathbb F_p((s))$, so $K^p = \mathbb F_p((s^p))$ and $K = K^p \oplus K^ps \oplus \dots \oplus K^ps^{p-1}$. Every $z \in K$ has a unique expansion
$$z = \sum_{i=0}^{p-1}C_i(z)^ps^i, \qquad C_i(z) \in K;$$
explicitly, if $z = \sum_nz_ns^n$ with $z_n \in \mathbb F_p$, then $C_i(z) = \sum_mz_{pm+i}s^m$, because $z_n^p = z_n$. The maps $C_i \colon K \to K$ are additive and carry $\mathbb F_p[[s]]$ into itself. For a word $\omega = (i_1, \dots, i_l)$ in the letters $0, \dots, p-1$ put $C_\omega = C_{i_1} \circ \dots \circ C_{i_l}$, with $C_\omega$ the identity for the empty word. Let $y \in \mathbb F_p[[s]]$ be transcendental over $\mathbb F_p(s)$; such $y$ exist because $\mathbb F_p[[s]]$ is uncountable while the algebraic closure of $\mathbb F_p(s)$ in $K$ is countable. We compute $C_K(\{s, y\})$.

*(i) The hull contains all $C_\omega(y)$.* Let $D \supseteq \{s, y\}$ be separably placed in $K$. The set $\{s\}$ is $p$-independent in $K$. If $C_\omega(y) \in D$, Lemma 23.1.2(c) applied to $z = C_\omega(y) = \sum_iC_i(C_\omega(y))^ps^i$ gives $C_i(C_\omega(y)) = C_{(i,\omega)}(y) \in D$ for every $i$. By induction on the length of $\omega$, $D$ contains every $C_\omega(y)$. So $C_K(\{s, y\})$ contains $E = \mathbb F_p(s)(C_\omega(y) : \omega \text{ a word})$.

*(ii) $E$ is closed under the $C_i$.* Let $R$ be the set of $z \in E$ with $C_i(z) \in E$ for all $i$. It contains $\mathbb F_p$ ($C_0(c) = c$ and $C_i(c) = 0$ for $i > 0$, since $c^p = c$), the element $s$ ($C_1(s) = 1$ and $C_i(s) = 0$ for $i \ne 1$), and every $C_\omega(y)$. It is closed under addition and negatives because the $C_i$ are additive. For products, if $z = \sum_ia_i^ps^i$ and $w = \sum_jb_j^ps^j$ with $a_i, b_j \in E$, then
$$zw = \sum_{i,j}(a_ib_j)^ps^{i+j} = \sum_{k=0}^{p-1}\Big(\sum_{i+j=k}a_ib_j + s\sum_{i+j=k+p}a_ib_j\Big)^ps^k,$$
using $(a_ib_j)^ps^{i+j} = (sa_ib_j)^ps^{i+j-p}$ when $i + j \ge p$; by uniqueness of the expansion, $C_k(zw)$ is the bracket, which lies in $E$. For inverses, let $z \in R$ be nonzero and write $z^{p-1} = \sum_kd_k^ps^k$ with $d_k \in E$, which is possible because $R$ is closed under products. Then $z^{-1} = z^{p-1}(z^{-1})^p = \sum_k(d_kz^{-1})^ps^k$, so $C_k(z^{-1}) = d_kz^{-1} \in E$. Thus $R$ is a subfield of $E$ containing the generators of $E$, and $R = E$.

*(iii) $E$ is separably placed, with $p$-basis $\{s\}$.* By (ii), every $z \in E$ equals $\sum_iC_i(z)^ps^i \in E^p(s)$, so $E = E^p(s)$. Since $s \notin K^p$, $s \notin E^p$, and $\{s\}$ is a $p$-basis of $E$. It is $p$-independent in $K$, so $E$ is separably placed in $K$ by Theorem 3.2.7(iii).

*(iv) Conclusion.* By (i) and (iii), $C_K(\{s, y\}) = E$. It is F-finite with $p$-basis $\{s\}$ and is countable. It is not finitely generated over $\mathbb F_p$: a finitely generated extension of $\mathbb F_p$ containing the algebraically independent elements $s, y$ has transcendence degree at least $2$, hence $p$-degree at least $2$ by Theorem 3.2.4(c), while $E$ has $p$-degree $1$. So the smallest good field of definition of a scheme with coefficients $s$ and $y$ is F-finite but not finitely generated. Exercise 23.5.4 computes the first terms of $C_0(y)$, $C_1(y)$ and $C_{(0,1)}(y)$ for $p = 2$ and $y = \sum_{m \ge 0}s^{2^m + m}$; the computation does not need the transcendence of this $y$, which is used only in (iv).

The section has proved that separably placed fields of definition carry strong resolutions to $K$, and it has produced the smallest candidate, the hull $C_K(S)$. In the example the hull was F-finite. The next section asks when this happens for every finite $S$.
