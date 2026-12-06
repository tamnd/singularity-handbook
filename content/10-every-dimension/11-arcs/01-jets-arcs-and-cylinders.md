---
title: "Jets, arcs and cylinders in characteristic p"
nodes: []
sources: [IR15, EM09, DL99, Gre66]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Jets, arcs and cylinders in characteristic p

This section sets up the jet schemes and the arc space of a scheme over a field of characteristic $p$, and the cylinders in the arc space. Most of the material is in characteristic $0$ in the older literature. We take each statement from a source that proves it in every characteristic, and we say where a source needs characteristic $0$. The section has no [U] or [Q] claim: each statement is cited, with the place in the source, or proved here. Two examples (Examples 11.1.4 and 11.1.11) are computations of this project, and the second shows that the theorem of Kolchin fails in characteristic $p$. Section 11.2 uses the set up for the hypersurfaces $z^p = f$, and Section 11.3 uses it for the Mather-Jacobian discrepancies.

### Setting

In this section $k$ is a field. From Proposition 11.1.7 on, $k$ is algebraically closed of characteristic $p > 0$, as in [IR15, Section 2]. A *variety* over $k$ is a reduced scheme of finite type over $k$ of pure dimension, as in [IR15, Section 2]. We write $K[t]_m = K[t]/(t^{m+1})$ for a field $K \supseteq k$ and $m \ge 0$.

The sources differ in their hypotheses on $k$, and we use them as follows. Sections 2 to 6 of [EM09] work over an algebraically closed field of arbitrary characteristic: the jet schemes, the arc space, the truncation maps, the cylinders and their codimension. From Section 7 on, [EM09] assumes characteristic $0$. In Section 3 of [EM09], the theorem of Kolchin is proved only in characteristic $0$ ([EM09, Theorem 3.3]), and [EM09, Remark 3.4] notes that it fails in positive characteristic. The paper [DL99] works in characteristic $0$. The paper [IR15] works over an algebraically closed field of arbitrary characteristic. It quotes [DL99] only for results that [EM09] or later papers prove in every characteristic, and it says so at each use.

### Jets and arcs

**Definition 11.1.1 (jets and arcs).** Let $X$ be a scheme of finite type over $k$ and let $K \supseteq k$ be a field. For $m \ge 0$, an *$m$-jet* of $X$ over $K$ is a $k$-morphism $\operatorname{Spec} K[t]_m \to X$. An *arc* of $X$ over $K$ is a $k$-morphism $\operatorname{Spec} K[[t]] \to X$. The image of the closed point is the *center* of the jet or of the arc.

1. The functor $Z \mapsto \operatorname{Hom}_k(Z \times_k \operatorname{Spec} k[t]_m, X)$ on $k$-schemes is represented by a scheme $X_m$ of finite type over $k$, the *$m$-th jet scheme* of $X$.
2. The truncations $k[t]_{m'} \to k[t]_m$ for $m' \ge m$ give affine morphisms $\psi_{m', m} \colon X_{m'} \to X_m$. The limit $X_\infty = \varprojlim_m X_m$ exists, it is the *arc space* of $X$, and for each $k$-algebra $A$ there is a bijection $\operatorname{Hom}_k(\operatorname{Spec} A, X_\infty) \cong \operatorname{Hom}_k(\operatorname{Spec} A[[t]], X)$.
3. We write $\psi_m \colon X_\infty \to X_m$ for the truncation maps, $\pi_m = \psi_{m, 0} \colon X_m \to X$, and $\pi = \psi_0 \colon X_\infty \to X$.

Status: a definition, with two cited facts. Parts 1 and 2 are [IR15, Theorem 3.2] and [EM09, Section 2 and Section 3], in every characteristic. The notation of part 3 is [IR15, Definition 3.3].

A point of $X_m$ with residue field $K$ gives an $m$-jet over $K$, and a point of $X_\infty$ with residue field $K$ gives an arc over $K$. We use the two words for the points and for the morphisms.

**Example 11.1.2 (the jet schemes of a hypersurface).** Let $X = V(F) \subseteq \mathbb{A}^N$ with $F \in k[x_1, \dots, x_N]$. Write an $m$-jet of $\mathbb{A}^N$ over a $k$-algebra $A$ as $x(t) = (x_1(t), \dots, x_N(t))$ with $x_i(t) = \sum_{j = 0}^m x_i^{(j)} t^j$ and $x_i^{(j)} \in A$. Expand
$$F(x(t)) \equiv \sum_{j = 0}^m F_j\, t^j \pmod{t^{m + 1}}, \qquad F_j \in k[x_i^{(l)} : 1 \le i \le N,\ 0 \le l \le j].$$
Then $X_m = V(F_0, \dots, F_m) \subseteq \mathbb{A}^{N(m + 1)}$. Here $F_0 = F(x^{(0)})$ and $F_1 = \sum_i \frac{\partial F}{\partial x_i}(x^{(0)})\, x_i^{(1)}$, so $X_1$ is the tangent space scheme of $X$. The fibre $\pi_m^{-1}(0)$ over the origin is the closed subscheme of $X_m$ given by $x^{(0)} = 0$. For a closed subscheme of $\mathbb{A}^N$ with more equations, take the equations $F_j$ of each generator.

Status: proved, elementary. It is the construction of [EM09, Section 2] for an affine scheme.

**Lemma 11.1.3 (smooth varieties).** Let $X$ be a smooth variety of dimension $d$ over an algebraically closed field $k$. Then each $\psi_{m, m - 1} \colon X_m \to X_{m - 1}$ is locally trivial with fibre $\mathbb{A}^d$, and $X_m$ is smooth of dimension $(m + 1) d$. Each truncation $\psi_m \colon X_\infty \to X_m$ is surjective.

Status: known (cited). The first claim is [EM09, Corollary 2.11], in every characteristic. Surjectivity follows from the first claim, because a jet lifts one level at a time.

Lean: not in Lean.

**Example 11.1.4 (the node).** Let $X = V(xy) \subseteq \mathbb{A}^2$ over an algebraically closed field of any characteristic, and let $m \ge 1$. A jet in $\pi_m^{-1}(0)$ is a pair $x(t), y(t) \in t K[t]_m$ with $x(t) y(t) \equiv 0 \pmod{t^{m + 1}}$. For $1 \le a \le m$ let $Z_a$ be the set of the pairs with $\operatorname{ord} x \ge a$ and $\operatorname{ord} y \ge m + 1 - a$. Each $Z_a$ is a linear space of dimension $(m - a + 1) + a = m + 1$. If $\operatorname{ord} x = a \le m$ and $\operatorname{ord} y = b$, then $x y$ has order $a + b$, so $a + b \ge m + 1$ and the pair lies in $Z_a$. If $x \equiv 0$, the pair lies in $Z_m$. So $\pi_m^{-1}(0) = Z_1 \cup \dots \cup Z_m$, with $m$ irreducible components of dimension $m + 1$. In particular $(m + 1) \cdot 1 - \dim \pi_m^{-1}(0) = 0$ for each $m \ge 1$. By Corollary 11.3.7 below this gives $\mathrm{mld}_{MJ}(0; X) = 0$, the value of a normal crossing point of a curve.

Status: proved, elementary.

### Cylinders and contact loci

**Definition 11.1.5 (cylinders, thin sets, contact loci).** Let $X$ be a variety over $k$ of dimension $d$.

1. A *cylinder* is a subset $\psi_m^{-1}(S) \subseteq X_\infty$ with $m \ge 0$ and $S \subseteq X_m$ constructible.
2. A subset $C \subseteq X_\infty$ is *thin* if there is a closed subset $Z \subsetneq X$ with $\dim Z < d$ and $C \subseteq Z_\infty$.
3. For an arc $\gamma$ with center $x$ and an ideal $\mathfrak{a} \subseteq \mathcal{O}_X$, let $\gamma^* \colon \mathcal{O}_{X, x} \to K[[t]]$ be the ring map of $\gamma$, and let $\operatorname{ord}_\gamma(\mathfrak{a}) = \sup \{r \ge 0 : \gamma^*(\mathfrak{a}) \subseteq (t^r)\}$. The *contact loci* are $\mathrm{Cont}^m(\mathfrak{a}) = \{\gamma : \operatorname{ord}_\gamma(\mathfrak{a}) = m\}$ and $\mathrm{Cont}^{\ge m}(\mathfrak{a}) = \{\gamma : \operatorname{ord}_\gamma(\mathfrak{a}) \ge m\}$.
4. An *irreducible component* of a cylinder is a maximal irreducible closed subset of it.

Status: a definition. It is [IR15, Definitions 3.4 and 3.5]. We have $\mathrm{Cont}^{\ge m}(\mathfrak{a}) = \psi_{m - 1}^{-1}(Z(\mathfrak{a})_{m - 1})$, where $Z(\mathfrak{a})$ is the closed subscheme of $\mathfrak{a}$, so contact loci are cylinders [IR15, Definition 3.5].

In characteristic $0$, or if $\dim X \le 3$, each cylinder has finitely many irreducible components [IR15, Definition 3.4]. In general [IR15] gets the components from Zorn's lemma. The proof of [IR15, Lemma 3.9], on the generic point of a component, does not use a finite number of components, and the text before that lemma says so.

**Theorem 11.1.6 (Greenberg).** Let $X$ be a scheme of finite type over $k$. For each $m \ge 0$, the image $\psi_m(X_\infty) \subseteq X_m$ is constructible. So the image of a cylinder under each $\psi_{m'}$ is constructible.

Status: known (cited). It is [EM09, Proposition 5.7 and Corollary 5.8], which give a proof in characteristic $0$ and refer to [Gre66] for the general case. We read the statement in [EM09]. We did not read [Gre66].

Lean: not in Lean.

The next statement is the fibration lemma. It compares the levels of a cylinder away from the singular locus. We write $J_X$ for the Jacobian ideal of $X$, the Fitting ideal $\mathrm{Fitt}^d(\Omega_X)$.

**Proposition 11.1.7 (the fibration lemma).** Let $k$ be algebraically closed, let $X$ be a variety over $k$ of dimension $d$, and let $e \ge 0$. For $m \ge e$, the truncation $X_{m + 1} \to X_m$ gives a piecewise trivial fibration
$$\psi_{m + 1}(\mathrm{Cont}^e(J_X)) \to \psi_m(\mathrm{Cont}^e(J_X))$$
with fibre $\mathbb{A}^d$. Also $\psi_m(\mathrm{Cont}^e(J_X)) = \psi_{m + e, m}(\mathrm{Cont}^e(J_X)_{m + e})$, where $\mathrm{Cont}^e(J_X)_{m + e}$ is the set of the $(m + e)$-jets along which $J_X$ has order $e$. So an $m$-jet with this order lifts to an arc if and only if it lifts to an $(m + e)$-jet.

Status: known (cited). It is [EM09, Proposition 4.1], in Section 4 of [EM09], which works in every characteristic. The original is [DL99, Lemma 4.1] in characteristic $0$. The form in [IR15, Proposition 3.7] has $m \ge ce$ for a constant $c$, and [IR15] notes that the proof of [DL99] works over perfect fields by [EM09] and by the work of Reguera.

Lean: not in Lean.

**Definition 11.1.8 (codimension of a cylinder).** Let $X$ be a variety of dimension $d$ over an algebraically closed field. Let $C$ be a cylinder, and put $C^{(e)} = C \cap \mathrm{Cont}^e(J_X)$. By Proposition 11.1.7 the number $(m + 1) d - \dim \psi_m(C^{(e)})$ does not depend on $m$ for $m \gg 0$. This number is $\operatorname{codim} C^{(e)}$, and $\operatorname{codim} C = \min_e \operatorname{codim} C^{(e)}$. If $C \subseteq (\mathrm{Sing}\,X)_\infty$ we put $\operatorname{codim} C = \infty$. For an irreducible component $C$ of a cylinder with $C \not\subseteq (\mathrm{Sing}\,X)_\infty$, [IR15, Definition 3.11] defines $\operatorname{codim} C$ by the same formula with $e = \operatorname{ord}_\gamma(J_X)$ for the generic point $\gamma$ of $C$.

Status: a definition. It is [EM09, Section 5] and [IR15, Definition 3.11]. If $X$ is smooth then $J_X = \mathcal{O}_X$ and $\operatorname{codim} C = (m + 1) d - \dim \psi_m(C)$ for each $m$ with $C = \psi_m^{-1}(\psi_m(C))$.

**Lemma 11.1.9 (cylinders that are not thin).** Let $X$ be a variety and let $C \subseteq X_\infty$ be a cylinder. Then $C$ is not thin if and only if $C \not\subseteq (\mathrm{Sing}\,X)_\infty$.

Status: known (cited). It is [EM09, Lemma 5.1], in every characteristic.

Lean: not in Lean.

**Example 11.1.10 (a cylinder and a weighted blowup).** Let $X = \mathbb{A}^2$ with coordinates $x, y$, and let $a, b \ge 1$. The cylinder $C = \mathrm{Cont}^{\ge a}(x) \cap \mathrm{Cont}^{\ge b}(y)$ is $\psi_m^{-1}(S)$ for $m = \max(a, b)$, where $S$ is the linear space of the $m$-jets with $x^{(j)} = 0$ for $j < a$ and $y^{(j)} = 0$ for $j < b$. So $C$ is irreducible and $\operatorname{codim} C = a + b$. Take $(a, b) = (2, 3)$. A generic arc of $C$ is $x(t) = \alpha t^2 + \dots$, $y(t) = \beta t^3 + \dots$ with coefficients that are algebraically independent over $k$. For $g = \sum c_{ij} x^i y^j$, let $g_w$ be the part of $g$ of least weight $w$ for the weights $(2, 3)$. Then $g(x(t), y(t)) = g_w(\alpha, \beta) t^w + \dots$ and $g_w(\alpha, \beta) \ne 0$. So the generic arc of $C$ gives the monomial valuation $v$ with $v(x) = 2$ and $v(y) = 3$. This is the valuation of the exceptional divisor $E$ of the weighted blowup with weights $(2, 3)$, and $k_E = 2 + 3 - 1 = 4$ (toric geometry). So $\operatorname{codim} C = 5 = k_E + 1$, as Theorem 11.3.3 below predicts. Example 11.3.5 reaches $E$ by three point blowups along the generic arc.

Status: proved, elementary, given the standard value $k_E = a + b - 1$ for a weighted blowup of $\mathbb{A}^2$ with coprime weights $(a, b)$.

### The theorem of Kolchin in characteristic p

In characteristic $0$, the arc space of an irreducible variety is irreducible (the theorem of Kolchin, [EM09, Theorem 3.3]). In positive characteristic this fails, and [EM09, Remark 3.4] refers to a counterexample of Nicaise and Sebag. The hypersurfaces $z^p = f$ of Section 11.2 give simple counterexamples.

**Example 11.1.11 (a reducible arc space).** Let $k$ have characteristic $p$, and let $X = V(x^p - y^p z) \subseteq \mathbb{A}^3$. The polynomial $y^p z$ is not a $p$-th power in $k(y, z)$, so $T^p - y^p z$ is irreducible over $k(y, z)$ and $X$ is an integral surface. Its singular locus is the line $L = \{x = y = 0\}$, because the partial derivatives are $0$, $0$ and $-y^p$. Let $(x(t), y(t), z(t))$ be an arc of $X$ over a field $K$. Differentiate $x(t)^p = y(t)^p z(t)$ with respect to $t$: the left side has derivative $p\, x^{p - 1} x' = 0$, and the derivative of $y(t)^p$ is $0$. So $y(t)^p z'(t) = 0$, and since $K[[t]]$ is a domain, $y(t) = 0$ or $z'(t) = 0$. Let $A = \{\gamma : y(t) = 0\}$ and $B = \{\gamma : z'(t) = 0\}$. Both are closed in $X_\infty$: $A$ is given by the coefficients of $y$, and $B$ by the coefficients $z^{(j)}$ with $p \nmid j$. We have shown $X_\infty = A \cup B$ on points. If $y(t) = 0$ then $x(t)^p = 0$ and $x(t) = 0$, so $A = L_\infty$. The arc $(0, 0, t)$ is in $A$ and not in $B$. The arc $(t^2, t, t^p)$ is in $B$ and not in $A$. So $X_\infty$ is reducible, and its component $L_\infty = (\mathrm{Sing}\,X)_\infty$ is a thin set that is not in the closure of the arcs that are not in $L_\infty$. For $p = 2$ this surface is the pinch point $z^2 = x^2 y$ of Example 11.2.11, after a change of names.

Status: proved, elementary.

### Exercises

1. Let $X = V(F) \subseteq \mathbb{A}^N$ and $j \ge 1$. Show that $F_j$ in Example 11.1.2 is $\sum_{|\beta| \ge 1} (D^\beta F)(x^{(0)}) \cdot c_{\beta, j}$, where $D^\beta$ is the Hasse derivative of multi-index $\beta$ and $c_{\beta, j}$ is the coefficient of $t^j$ in $\prod_i (x_i(t) - x_i^{(0)})^{\beta_i}$. Explain why one needs Hasse derivatives in characteristic $p$.
2. In Example 11.1.4, show that $Z_a \not\subseteq Z_{a'}$ for $a \ne a'$, so that the $Z_a$ are the irreducible components.
3. Let $X = \mathbb{A}^2$ and $a, b \ge 1$ coprime. Show that $\mathrm{Cont}^{\ge a}(x) \cap \mathrm{Cont}^{\ge b}(y)$ has codimension $a + b$, and that its generic arc gives the monomial valuation with weights $(a, b)$. Check that $a + b = k_E + 1$ for the weighted blowup.
4. In Example 11.1.11, let $p = 2$. Find the irreducible components of $\pi_2^{-1}(0) \subseteq X_2$ and their dimensions.
5. Let $X$ be the cuspidal cubic $V(y^2 - x^3) \subseteq \mathbb{A}^2$ over an algebraically closed field of characteristic $p \ne 2, 3$. Show that $(m + 1) - \dim \pi_m^{-1}(0)$ is $0$ for $m = 4$ and $-1$ for $m = 5$. Hint: for $m \ge 3$ each jet in $\pi_m^{-1}(0)$ has $\operatorname{ord} x \ge 2$; for $m = 5$ look at the jets with $\operatorname{ord} x \ge 2$ and $\operatorname{ord} y \ge 3$. With Corollary 11.3.7 and [IR15, Definition 2.6], deduce $\mathrm{mld}_{MJ}(0; X) = -\infty$.

### Status

- Definitions 11.1.1, 11.1.5 and 11.1.8 are definitions, with cited facts from [IR15] and [EM09].
- Lemmas 11.1.3 and 11.1.9, Theorem 11.1.6 and Proposition 11.1.7 are cited. They hold in every characteristic.
- Examples 11.1.2, 11.1.4 and 11.1.11 are proved here, elementary. Example 11.1.10 is proved here given the standard discrepancy of a weighted blowup.

### Notes and references

- [IR15] S. Ishii and A. J. Reguera, Singularities in arbitrary characteristic via jet schemes, arXiv:1510.05210 (version 2, 2016). We checked the statements against version 2 of the arXiv text. Used: Section 2 (the setting), Theorem 3.2, Definitions 3.3 to 3.5 and 3.11, Proposition 3.7.
- [EM09] L. Ein and M. Mustaţă, Jet schemes and singularities, in Algebraic Geometry, Seattle 2005, Proc. Sympos. Pure Math. 80, Part 2 (2009), 505 to 546, arXiv:math/0612862. Used: Sections 2 to 5, Corollary 2.11, Theorem 3.3, Remark 3.4, Proposition 4.1, Lemma 5.1, Proposition 5.7 and Corollary 5.8. Sections 2 to 6 work in every characteristic.
- [DL99] J. Denef and F. Loeser, Germs of arcs on singular algebraic varieties and motivic integration, Invent. Math. 135 (1999), 201 to 232, arXiv:math/9803039. Used: Lemma 4.1, the fibration lemma, in characteristic $0$. The paper assumes characteristic $0$ throughout.
- [Gre66] M. J. Greenberg, Rational points in Henselian discrete valuation rings, Publ. Math. IHÉS 31 (1966), 59 to 64. Used: the constructibility of $\psi_m(X_\infty)$, through [EM09, Proposition 5.7]. We did not read it.
- The hypersurfaces of Example 11.1.11 come back in Section 11.2. The value $\mathrm{mld}_{MJ}(0; X) = 0$ of Example 11.1.4 agrees with [IR15, Theorem 4.8] for $\dim X = 1$.
