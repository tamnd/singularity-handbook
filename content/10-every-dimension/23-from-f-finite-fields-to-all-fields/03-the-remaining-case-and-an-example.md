---
title: The remaining case and an example
nodes: [SG0V10230E, SG0V10230F, SG0V10230G, SG0V10230H, SG0V10230J, SG0V10230K]
sources: [Stacks, Sil09, Lip78, CP19, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The remaining case and an example

By Theorem 23.2.2 resolution passes from F-finite fields to every field of class (FU), and by Proposition 23.2.6(d) a field is in class (FU) exactly when the separable hull of every finite subset is F-finite. A field over which the method of the chapter fails must therefore contain a finite set whose hull has infinite $p$-degree. This section shows that only the hulls themselves matter, which are countable fields of a special kind (Proposition 23.3.2), constructs such a field of infinite $p$-degree inside $\mathbb F_p(t_1, t_2, \dots)((s))$ (Theorem 23.3.3), and shows on a smooth projective scheme of dimension $1$ over it that descent to an F-finite separably placed subfield really fails (Proposition 23.3.5). It ends with the exact statement of what remains open (Theorem 23.3.7 and Question 23.3.8).

### Own-hull fields

Proposition 23.1.3 and Theorem 23.1.4 let us replace the ground field $K$ by any separably placed subfield containing a finite set of coefficients, and the smallest such subfield is the hull $C_K(S)$. A hull is its own hull (Proposition 23.1.7(c)). This suggests the following class of fields, which is the only one we need to consider.

**Definition 23.3.1 (own-hull field).** A field $K$ of characteristic $p$ is an *own-hull field* if $K = C_K(S)$ for some finite subset $S \subseteq K$.

Node: SG0V10230E · Lean: `Singularity.IsOwnHull`

So $K$ is an own-hull field if some finite subset of $K$ is contained in no proper subfield over which $K$ is separable. For example, $\mathbb F_p(s)$ is an own-hull field with $S = \{s\}$: a subfield containing $s$ is all of $\mathbb F_p(s)$. The field $E$ of Worked example 23.1.8 is an own-hull field with $S = \{s, y\}$, since $E = C_{\mathbb F_p((s))}(\{s, y\})$ and $C_E(\{s, y\}) = E$ by Proposition 23.1.7(c).

The field $K = \mathbb F_p(t_1, t_2, \dots)$ is not an own-hull field. A finite set $S \subseteq K$ lies in $F = \mathbb F_p(t_1, \dots, t_m)$ for some $m$. The set $\{t_{m+1}, t_{m+2}, \dots\}$ is algebraically independent over $F$ and generates $K$ over $F$, so $K/F$ is separable by Corollary 3.2.10. Hence $C_K(S) \subseteq F \ne K$. Nor is $\mathbb F_p((s))$, which is uncountable, by the next proposition.

**Proposition 23.3.2 (reduction to own-hull fields).** Let $n \ge 0$ and let $K$ be a field of characteristic $p$.

(a) For every finite $S \subseteq K$, the hull $C_K(S)$ is a countable own-hull field.

(b) If $\mathrm{Res}_n(C_K(S))$ holds for every finite $S \subseteq K$, then $\mathrm{Res}_n(K)$ holds.

(c) An own-hull field is in class (FU) if and only if it is F-finite.

(d) If $\mathrm{Res}_n(E)$ holds for every own-hull field $E$ of characteristic $p$, then $\mathrm{Res}_n(K)$ holds for every field $K$ of characteristic $p$.

Node: SG0V10230F · Lean: `Singularity.resolution_of_ownHull`

Lean: part (d), with A.6.3 proved for schemes locally of finite type, `Singularity.separableGeometricallyRegular_holds`; A.6.1 is proved for separated schemes, which is the case used. Part (a) is `Singularity.isOwnHull_sepHull` and `Singularity.countable_sepHull_finset`, part (b) is `Singularity.resolution_of_sepHull`, and part (c) is `Singularity.isFU_iff_isFFiniteField_of_isOwnHull`.

*Proof.* (a) $C_{C_K(S)}(S) = C_K(S)$ by Proposition 23.1.7(c), so $C_K(S)$ is an own-hull field, and it is countable by Proposition 23.1.7(b) since $S$ is finite.

(b) Let $X$ be a reduced separated scheme of finite type over $K$ with $\dim X \le n$. Proposition 23.1.3 gives a finite set $S$; put $E = C_K(S)$. Since $S \subseteq E$, Proposition 23.1.3 gives a scheme $X_E$ of finite type over $E$ with $X_E \times_EK \cong X$, which is reduced and separated with $\dim X_E = \dim X \le n$. By hypothesis $X_E$ has a strong resolution $J_E$. Since $K/E$ is separable, Theorem 23.1.4(2) shows that $J_E\mathcal O_X$ is a strong resolution of $X$.

(c) Let $E = C_E(S)$ with $S$ finite. If $E$ is in class (FU), then $C_E(S) = E$ is F-finite by Proposition 23.2.6(d). Conversely an F-finite field is in class (FU) by Proposition 23.2.7(1).

(d) This follows from (a) and (b). $\square$

The proposition reduces the passage from F-finite fields to all fields to countable own-hull fields, and part (c) splits these into the F-finite ones, covered by Theorem 23.2.2, and those of infinite $p$-degree. Part (b) is field by field: to resolve schemes over a given $K$ one needs resolution only over the hulls of finite subsets of $K$. We now show that own-hull fields of infinite $p$-degree exist.

### A field outside class (FU)

Let $L = \mathbb F_p(t_1, t_2, \dots)$ and $K = L((s))$. The field $L$ is in class (FU) (Proposition 23.2.7), and $\mathbb F_p((s))$ is F-finite. The next theorem shows that $K$ is not in class (FU), so the class is not closed under passing from a field to its Laurent series field. The idea is to write down a power series whose expansion along the $p$-basis direction $s$ has, as coefficients, a new variable $t_1$ and a new series $a_1$ of the same shape, so that Lemma 23.1.2(c) forces a separably placed field containing it to contain $t_1, t_2, \dots$ one after the other.

**Theorem 23.3.3 (a field outside class (FU)).** Let $L = \mathbb F_p(t_1, t_2, \dots)$, $K = L((s))$, and for $i \ge 0$ put
$$a_i = \sum_{m \ge 0}t_{i+m+1}^{p^{m+1}}\,s^{(p^m - 1)/(p - 1)} \in L[[s]].$$

(a) $a_i = t_{i+1}^p + s\,a_{i+1}^p$ for every $i \ge 0$.

(b) Every subfield $E \subseteq K$ with $K/E$ separable and $s, a_0 \in E$ contains every $t_i$ and every $a_i$, and has infinite $p$-degree.

(c) $C_K(\{s, a_0\})$ is an own-hull field of infinite $p$-degree, and $K$ is not in class (FU).

Node: SG0V10230G · Lean: `Singularity.not_isFU_laurent`

Lean: part (a) is `Singularity.InfLaurent.a_eq`, part (b) is `Singularity.InfLaurent.mem_of_isSeparablyPlaced` and `Singularity.InfLaurent.not_isFFiniteField_of_isSeparablyPlaced`, and part (c) is `Singularity.InfLaurent.isOwnHull_sepHull`, `Singularity.InfLaurent.not_isFFiniteField_sepHull` and `Singularity.not_isFU_laurent`.

*Proof.* The exponents $(p^m - 1)/(p - 1) = 1 + p + \dots + p^{m-1}$ are nonnegative integers that increase strictly with $m$, so $a_i$ is a well defined power series.

*Step 1: the recursion (a).* Frobenius on $L[[s]]$ raises each coefficient and $s$ to the $p$-th power, so
$$s\,a_{i+1}^p = \sum_{m \ge 0}t_{i+m+2}^{p^{m+2}}\,s^{1 + p(p^m - 1)/(p - 1)}.$$
Since $1 + p\frac{p^m - 1}{p - 1} = \frac{p^{m+1} - 1}{p - 1}$, the substitution $m' = m + 1$ turns the right side into $\sum_{m' \ge 1}t_{i+m'+1}^{p^{m'+1}}s^{(p^{m'} - 1)/(p - 1)}$, which is the part of $a_i$ with $m' \ge 1$. The term of $a_i$ with $m = 0$ is $t_{i+1}^p$. This proves (a).

*Step 2: $p$-independence.* The set $\{s, t_1, t_2, \dots\}$ is $p$-independent in $K$: a relation involves finitely many elements, so this is Worked example 23.2.8(i) applied with $N$ large. In particular $\{s\}$ is $p$-independent in $K$.

*Step 3: induction.* Let $E$ be as in (b). We show by induction on $i$ that $t_1, \dots, t_i, a_i \in E$. For $i = 0$ this is the hypothesis $a_0 \in E$. Suppose $a_i \in E$. By (a),
$$a_i = (t_{i+1})^p\cdot 1 + (a_{i+1})^p\cdot s,$$
an expansion of $a_i$ in the form of Lemma 23.1.2(c) with $B_0 = \{s\}$, which lies in $E$ and is $p$-independent in $K$ by Step 2, and with coefficients $c_0 = t_{i+1}$ and $c_1 = a_{i+1}$ (and $c_j = 0$ for $2 \le j < p$). Lemma 23.1.2(c) gives $t_{i+1}, a_{i+1} \in E$.

*Step 4: infinite $p$-degree.* By Step 3, $E$ contains $\{s, t_1, t_2, \dots\}$, which is $p$-independent in $K$ by Step 2. Since $E^p \subseteq K^p$, a family of $p$-monomials that is linearly independent over $K^p$ is linearly independent over $E^p$, so the set is $p$-independent in $E$. By Theorem 3.2.3(a) it extends to a $p$-basis of $E$, which is infinite. This proves (b).

*Step 5: conclusion.* The hull $C_K(\{s, a_0\})$ is separably placed in $K$ and contains $s$ and $a_0$, so it has infinite $p$-degree by (b), and it is an own-hull field by Proposition 23.3.2(a). By Proposition 23.2.6(d) applied to $S = \{s, a_0\}$, $K$ is not in class (FU). $\square$

By Corollary 23.2.5, the theorem says that $\{s, a_0\}$ lies in no closure $K_{B_0}$ with $B_0 \subseteq K$ finite and $p$-independent. Worked example 23.2.8 found an element in no closure of the special form $B_0 = \{s, t_1, \dots, t_N\}$; the theorem rules out every $B_0$ at once, without computing any closure.

**Worked example 23.3.4 (the first terms, for $p = 2$).** For $p = 2$ the exponents $(2^m - 1)/(2 - 1) = 2^m - 1$ are $0, 1, 3, 7, 15, \dots$, so
$$a_0 = t_1^2 + t_2^4s + t_3^8s^3 + t_4^{16}s^7 + t_5^{32}s^{15} + \cdots, \qquad a_1 = t_2^2 + t_3^4s + t_4^8s^3 + t_5^{16}s^7 + \cdots.$$
We check (a) for $i = 0$ up to the term $s^{15}$. In characteristic $2$, squaring is additive, so
$$s\,a_1^2 = s\big(t_2^4 + t_3^8s^2 + t_4^{16}s^6 + t_5^{32}s^{14} + \cdots\big) = t_2^4s + t_3^8s^3 + t_4^{16}s^7 + t_5^{32}s^{15} + \cdots,$$
and $t_1^2 + s\,a_1^2$ is the displayed series for $a_0$. Now run Step 3 once. Let $E \subseteq K$ be separably placed with $s, a_0 \in E$. The field $E$ and $K^2$ are linearly disjoint over $E^2$, and $1, s \in E$ are linearly independent over $K^2$, since $s \notin K^2 = L^2((s^2))$. The three elements $1, s, a_0$ of $E$ satisfy the relation $t_1^2\cdot 1 + a_1^2\cdot s + 1\cdot a_0 = 0$ with coefficients in $K^2$, so by linear disjointness they satisfy a nontrivial relation $\alpha\cdot 1 + \beta\cdot s + \gamma\cdot a_0 = 0$ with $\alpha, \beta, \gamma \in E^2$. Here $\gamma \ne 0$, because $1, s$ are independent over $E^2 \subseteq K^2$; dividing by $\gamma$ we get $a_0 = \alpha' + \beta's$ with $\alpha', \beta' \in E^2$. Comparing with $a_0 = t_1^2 + a_1^2s$ and using the independence of $1, s$ over $K^2$ gives $\alpha' = t_1^2$ and $\beta' = a_1^2$. Since Frobenius is injective, the square roots of $\alpha'$ and $\beta'$ in $E$ are $t_1$ and $a_1$, so $t_1, a_1 \in E$. This is the proof of Lemma 23.1.2(c) in the case at hand. Repeating with $a_1 = t_2^2 + s\,a_2^2$ gives $t_2, a_2 \in E$, and so on.

### Descent fails

Theorem 23.3.3 shows that the hypothesis of Theorem 23.2.2 fails for $K = \mathbb F_p(t_1, t_2, \dots)((s))$. It does not yet show that the conclusion of Proposition 23.1.3 together with Theorem 23.1.4 fails for some scheme: a particular scheme might be defined over an F-finite separably placed subfield even though the coefficients of a chosen set of equations are not. The next proposition gives a smooth projective scheme of dimension $1$ over $K$, the disjoint union of two elliptic curves, for which no such subfield exists. Its proof uses facts on elliptic curves and their $j$-invariants from [Sil09] and [Har], collected in A.6.8 and A.6.9. The book cites these facts without proof. Lean proves the proposition without the cited ones, by comparing $j$-invariants through an isomorphism of function fields (see the Lean paragraph after it).

For an element $j \ne 0, 1728$ of a field $F$ let $W(j)$ be the plane projective cubic over $F$ with affine equation
$$y^2 + xy = x^3 - \frac{36}{j - 1728}x - \frac{1}{j - 1728}.$$
Its discriminant is $\Delta = j^2/(j - 1728)^3 \ne 0$ and its $j$-invariant is $j$ (A.6.9(a)). These are identities of rational functions in $j$ with denominators powers of $j - 1728$, so they hold in every characteristic; in characteristic $2$ and $3$ the equation reads $y^2 + xy = x^3 - 1/j$. Since $\Delta \ne 0$, the base change of $W(j)$ to an algebraically closed field $\bar F \supseteq F$ is a nonsingular cubic (A.6.9(b)), so by A.6.9(c) it is an integral projective scheme of dimension $1$ over $\bar F$, in particular connected, and an elliptic curve with base point the point at infinity. So $W(j)$ is smooth over $F$ (smoothness is fpqc local on the base [Stacks, Tag 02VL]), proper, geometrically connected, and of dimension $1$.

**Proposition 23.3.5 (a scheme that does not descend).** Let $K = \mathbb F_p(t_1, t_2, \dots)((s))$ and $a_0$ be as in Theorem 23.3.3, and let $X = W(s) \sqcup W(a_0)$, a smooth projective scheme of dimension $1$ over $K$ with two connected components. There is no F-finite subfield $k_0 \subseteq K$ with $K/k_0$ separable and a scheme $X_0$ over $k_0$ with $X_0 \times_{k_0}K \cong X$ over $K$.

Node: SG0V10230H · Lean: `Singularity.InfLaurent.not_descends_ellipticPair`

Lean: the proposition is `Singularity.InfLaurent.not_descends_ellipticPair`, for $X$ as `Singularity.ellipticPair` over $K$ and a scheme $X_0$ over $k_0$ given by a pullback square, with no cited input. Steps 1 to 4 for both components are `Singularity.exists_weierstrassModels_of_isPullback`. Step 1 is `Singularity.smooth_isProper_of_isPullback`, Steps 4 and 5 in coordinates, `Singularity.InfLaurent.not_weierstrassModels`, with `Singularity.j_eq_of_variableChange_map` and `Singularity.isAlgebraic_of_variableChange_map`, the conclusion drawn from Step 5, `Singularity.InfLaurent.not_isAlgebraic_s_a`, and the facts on $W(j)$, `Singularity.isElliptic_weierstrassJ` and `Singularity.weierstrassJ_j`. The plane cubic $W(E)$ of a Weierstrass equation $E$ over $F$ is `Singularity.weierstrassProj`, proper over $F$ by `Singularity.isProper_weierstrassToSpec` and smooth over $F$ when $E$ is elliptic by `Singularity.smooth_weierstrassToSpec`. For one component of $Y$, Step 2 is `Singularity.exists_isPullback_of_isClosed_range`, with `Singularity.isOpen_connectedComponent_of_noetherianSpace`, and Step 3 with the first half of Step 4 is `Singularity.exists_variableChange_of_isPullback`, which gives the change of coordinates itself where the proof compares $j$-invariants. Lean proves it without A.6.8(b), (c) and A.6.9(c) to (f), by an argument on the $j$-invariant in place of Steps 3 and 4. Let $E'$ be a Weierstrass equation over $\Omega$ whose cubic is isomorphic to $D_\Omega$. For an automorphism $\sigma$ of $\Omega$ over $\bar k_0$, the cubic of $\sigma(E')$ is again isomorphic to $D_\Omega$, so the function fields of $\sigma(E')$ and $E'$ are isomorphic over $\Omega$. An isomorphism of the function fields of two elliptic curves over an algebraically closed field comes from a change of coordinates, `Singularity.exists_variableChange_of_functionField_algEquiv`: it carries the place at infinity to the place at infinity or to the place of a point, which a translation moves to infinity. So $\sigma(j(E')) = j(E')$ for every $\sigma$, hence $j(E') \in \bar k_0$, and the curve over $\bar k_0$ with this $j$-invariant is a change of coordinates of $E'$. For these steps Lean also has the genus `Singularity.genus`, the point at infinity of $W(E)$, `Singularity.weierstrassInfinity`, the base change of $W(E)$ along a field extension, `Singularity.isPullback_weierstrassBaseChange`, the base change of Proj, `Singularity.isPullback_projToSpec`, the grading of a quotient by a homogeneous ideal, `Singularity.quotientGrading`, the standard charts of its Proj, `Singularity.projDehomogenizeEquiv`, and the Jacobian criterion `Singularity.smooth_of_span_pderiv`.

The scheme $X$ is well defined: $s \ne 0, 1728$ because $s$ is transcendental over $\mathbb F_p$, and $a_0 \ne 0, 1728$ because the constant term of $a_0$ is $t_1^p \notin \mathbb F_p$.

*Idea of the proof.* If $X$ came from $X_0$ over $k_0$, then over an algebraic closure the two components of $X$ would come from two elliptic curves over the algebraic closure of $k_0$, whose $j$-invariants are $s$ and $a_0$. So $s$ and $a_0$ would be algebraic over $k_0$, and adjoining them to $k_0$ would give an F-finite separably placed subfield containing $s$ and $a_0$, which Theorem 23.3.3 forbids.

*Proof.* Suppose $k_0$ and $X_0$ exist. Fix an algebraic closure $\Omega$ of $K$ and let $\bar k_0 \subseteq \Omega$ be the algebraic closure of $k_0$ in $\Omega$, an algebraically closed field.

*Step 1: the model over $\bar k_0$.* Put $Y = X_0 \times_{k_0}\bar k_0$. Then
$$Y \times_{\bar k_0}\Omega \cong X_0 \times_{k_0}\Omega \cong X \times_K\Omega = W(s)_\Omega \sqcup W(a_0)_\Omega.$$
The morphism $\operatorname{Spec}\Omega \to \operatorname{Spec}\bar k_0$ is faithfully flat and quasi-compact, and being of finite type, smooth or proper is fpqc local on the base [Stacks, Tags 02KZ, 02VL and 02L1]. So $Y$ is of finite type, smooth and proper over $\bar k_0$.

*Step 2: the components.* As a Noetherian scheme, $Y$ is the disjoint union of its finitely many connected components, each open and closed. Let $D$ be one of them. It is nonempty and of finite type over the algebraically closed field $\bar k_0$, so it has a $\bar k_0$-rational point, and being connected it is geometrically connected (A.6.8(a)). So $D_\Omega$ is connected; it is also nonempty, open and closed in $Y_\Omega$. The scheme $Y_\Omega$ is the disjoint union of the $D_\Omega$, and also of the two schemes $W(s)_\Omega$ and $W(a_0)_\Omega$, which are connected by A.6.9(c), because $\Omega$ is algebraically closed. Each $D_\Omega$, being connected, open and closed, is one of these two, and each of the two occurs. Choose components $D_1, D_2$ of $Y$ with $D_{1,\Omega} \cong W(s)_\Omega$ and $D_{2,\Omega} \cong W(a_0)_\Omega$.

*Step 3: the components are elliptic curves.* Fix $i$. The scheme $D_i$ is smooth over $\bar k_0$, so its local rings are regular, hence domains; a connected Noetherian scheme whose local rings are domains is integral. It is proper over $\bar k_0$ of dimension $\dim D_{i,\Omega} = 1$ [Stacks, Tag 00P3], where $D_{i,\Omega}$ has dimension $1$ by A.6.9(c), hence projective (A.6.8(b)). So $D_i$ is an integral nonsingular projective scheme of dimension $1$ over $\bar k_0$, a nonsingular projective curve in the sense of A.6.8(d). Now $\dim_{\bar k_0}H^0(D_i, \Omega^1_{D_i/\bar k_0}) = \dim_\Omega H^0(D_{i,\Omega}, \Omega^1_{D_{i,\Omega}/\Omega}) = 1$: the first equality is flat base change (A.6.8(c)), since $\Omega^1_{D_i/\bar k_0}$ pulls back to $\Omega^1_{D_{i,\Omega}/\Omega}$, and the second holds because $D_{i,\Omega}$ is a nonsingular plane cubic given by a Weierstrass equation over the algebraically closed field $\Omega$ (A.6.9(c)). By A.6.8(d), which is Serre duality, the genus $\dim_{\bar k_0}H^1(D_i, \mathcal O_{D_i})$ of $D_i$ is also $1$. So $D_i$ is a nonsingular projective curve of genus $1$ over the algebraically closed field $\bar k_0$, and with any $\bar k_0$-point $O_i$ it is an elliptic curve; it has a Weierstrass equation with coefficients in $\bar k_0$ that carries $O_i$ to the point at infinity (A.6.9(d)). Let $j_i \in \bar k_0$ be its $j$-invariant.

*Step 4: comparing $j$-invariants.* The Weierstrass equation of $D_i$, read over $\Omega$, is a Weierstrass equation of $D_{i,\Omega}$, with the same $j$-invariant $j_i$. Let $\varphi \colon D_{i,\Omega} \to W_i$ be an isomorphism, where $W_1 = W(s)_\Omega$ and $W_2 = W(a_0)_\Omega$. Composing $\varphi$ with a translation of the elliptic curve $W_i$, which is an automorphism of the curve (A.6.9(f)), we may assume that $\varphi$ carries $O_i$ to the point at infinity. Then $\varphi$ is an isomorphism of elliptic curves over the algebraically closed field $\Omega$, so it is given by a change of Weierstrass coordinates (A.6.9(e)), and the two curves have the same $j$-invariant (A.6.9(b)). Hence $j_1 = s$ and $j_2 = a_0$. So $s, a_0 \in \bar k_0 \cap K$: both are algebraic over $k_0$.

*Step 5: a separably placed F-finite field containing $s$ and $a_0$.* Let $k_1 = k_0(s, a_0) \subseteq K$, a finite extension of $k_0$. By Theorem 3.2.4(b), $k_1$ is F-finite with $\operatorname{pdeg}k_1 = \operatorname{pdeg}k_0 = d$. Let $B$ be a $p$-basis of $k_0$, so $\lvert B\rvert = d$. Since $K/k_0$ is separable, $B$ is $p$-independent in $K$ by Theorem 3.2.7(iv), hence in $k_1$, because $k_1^p \subseteq K^p$. By Theorem 3.2.3(a) and (b), $B$ extends to a $p$-basis of $k_1$, which has $d$ elements, so $B$ is a $p$-basis of $k_1$. It is $p$-independent in $K$, so $K/k_1$ is separable by Theorem 3.2.7(iii). Thus $k_1$ is an F-finite subfield of $K$, separably placed, containing $s$ and $a_0$. By Theorem 23.3.3(b) it has infinite $p$-degree, a contradiction. $\square$

Step 5 is where the hypotheses on $k_0$ enter: a finite extension of an F-finite separably placed subfield inside $K$ is again F-finite and separably placed. The two components are needed because Theorem 23.3.3 forces infinite $p$-degree from the pair $\{s, a_0\}$; a single curve $W(a_0)$ would only give $a_0$ algebraic over $k_0$.

**Remark 23.3.6 (what the example shows and what it does not).** The scheme $X$ is smooth, so it needs no resolution, and $\mathrm{Res}_1(K)$ holds over every field $K$ by normalization (Section 23.1 and Exercise 23.5.12). Proposition 23.3.5 shows that the method of Theorem 23.2.2, which descends a scheme to an F-finite separably placed subfield, resolves it there and base changes the resolution, cannot be applied to every scheme over $K$. It says nothing about whether $\mathrm{Res}_n(K)$ holds. Nothing in the construction depends on the dimension: Theorem 23.3.3 is a statement about the field, and the obstruction concerns the coefficients of a scheme, not its singularities. The relevant schemes in dimension $n$ are those that, like $X$, have no model over any F-finite separably placed subfield; Proposition 23.3.2(b) still applies to them, with the infinite-$p$-degree hull $C_K(S)$ in place of an F-finite field.

### The exact gap

Proposition 23.3.2 and Theorem 23.3.3 together determine what is left.

**Theorem 23.3.7 (the exact gap).** Let $n \ge 0$ and assume $\mathrm{Res}_n(k)$ for every F-finite field $k$ of characteristic $p$. Then $\mathrm{Res}_n(K)$ holds for every field $K$ of characteristic $p$ if and only if it holds for every own-hull field $K$ of characteristic $p$ with $[K : K^p] = \infty$. Such fields exist: $C_K(\{s, a_0\})$ of Theorem 23.3.3 is one.

Node: SG0V10230J · Lean: `Singularity.resolution_iff_ownHull_infinite`

Lean: the equivalence, with A.6.3 proved for schemes locally of finite type, `Singularity.separableGeometricallyRegular_holds`, is `Singularity.resolution_iff_ownHull_infinite`, and the last sentence is `Singularity.exists_isOwnHull_not_isFFiniteField`.

*Proof.* The "only if" direction is clear. For "if", by Proposition 23.3.2(d) it suffices to prove $\mathrm{Res}_n(E)$ for every own-hull field $E$. If $[E : E^p] = \infty$ this is the assumption. Otherwise $E$ is F-finite and $\mathrm{Res}_n(E)$ is the hypothesis of the theorem. The last sentence is Theorem 23.3.3(c). $\square$

By Theorem 1.6.4(2), which is Theorem 22.1.1(2), the hypothesis of Theorem 23.3.7 holds if [Statements $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$ hold and Question 8.4.3 has a positive answer for every F-finite field $k$]{.unproved latex-cmd="hbwarn"}. So under these hypotheses, resolution by one blowup over all fields of characteristic $p$ in dimension at most $n$ is equivalent to resolution over the countable own-hull fields of infinite $p$-degree. This is the sense in which the main theorem of the book, with its hypotheses, reaches every field of class (FU) and not every field.

**Question 23.3.8 (resolution over own-hull fields of infinite $p$-degree).** Let $K$ be an own-hull field of characteristic $p$ with $[K : K^p] = \infty$, for instance $C_K(\{s, a_0\})$ of Theorem 23.3.3, and let $n \ge 2$. Does $\mathrm{Res}_n(K)$ hold?

Node: SG0V10230K · Lean: `Singularity.QuestionOwnHull`

For $n \le 1$ the answer is yes (Remark 23.3.6). By the theorems of Lipman [Lip78] and Cossart-Piltant [CP19], which the book cites without proof, [for $n = 2$ and $n = 3$ every reduced excellent scheme, in particular every reduced scheme of finite type over any field, has a resolution of singularities, that is, a proper birational morphism from a regular scheme that is an isomorphism over the regular locus]{.unproved latex-cmd="hbwarn"}. In those dimensions the question asks only whether these results can be brought to the form of Definition 23.1.1, with one blowup centred in the singular locus and an snc preimage of the centre; Section 22.3 compares the method of the book with these proofs. For $n \ge 4$ nothing is known over these fields, and the book proves nothing about them.

### Approaches to the question

We list the approaches to Question 23.3.8 that come to mind, and where each one stops.

*A direct method.* One could try to run the proof of Theorem 22.1.1 over a ground field of infinite $p$-degree. The local statements of Section 8.3 are formulated over F-finite fields, and the algebra of Chapter 3 that supports them uses F-finiteness: the absolute Jacobian criterion (Theorem 3.3.6) and its behaviour under separable base change (Proposition 3.3.7) work with the module of absolute differentials, which for a scheme of finite type over $K$ is finitely generated only when $K$ is F-finite. So the method does not extend as it stands; a version over fields of infinite $p$-degree would need replacements for these tools. This is the most direct route, and it is open.

*Local uniformization first.* A form of the passage for local uniformization meets the same problem: a valuation ring of a function field over $K$ and the finitely many elements to be uniformized are described by finitely many elements of $K$, and to use the F-finite theory one needs an F-finite separably placed subfield containing them, which does not exist in general (Theorem 23.3.3).

*Spreading out.* A scheme over $K$ is the base change of a scheme $X_A$ of finite type over a finitely generated $\mathbb F_p$-algebra $A \subseteq K$, and $X_A$ is of finite type over the F-finite ring $A$. A resolution of $X_A$ gives one of $X$ when $A \to K$ is regular, and then Proposition 23.2.10 shows that $K$ is separable over an F-finite subfield through which the map factors, which is the situation of Theorem 23.2.2. When $A \to K$ is not regular, regularity need not be preserved by the base change (Example 23.1.5), and Proposition 23.2.9 shows that this is the typical case for fields outside class (FU).

*Inseparable extensions of the ground field.* Over the perfect closure $K^{\mathrm{perf}}$ the problem is the one over a perfect field (Corollary 1.6.5). But $K^{\mathrm{perf}}/K$ is purely inseparable, and a resolution over $K^{\mathrm{perf}}$ does not descend to $K$: Example 23.1.5 shows that regularity is not preserved by inseparable base change. This approach gives results after a purely inseparable extension of the ground field, as in Temkin's inseparable local uniformization (Section 24.6), not over $K$ itself.

*Large characteristic.* No argument is known that uses a large characteristic to control a ground field of infinite $p$-degree; the size of $p$ and the $p$-degree of $K$ are independent.

*Restricting the theorem.* The main theorem can be stated over fields of class (FU) only. This is what the book does. It is a statement of the result, not a method for the remaining fields.

The passage from F-finite fields to all fields is thus proved for the class (FU), and reduced, in every dimension, to one class of countable fields. One field of that class has been computed explicitly, and a smooth projective scheme of dimension $1$ over it shows that the method of descent cannot reach it.
