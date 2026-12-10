---
title: What fails in characteristic p
nodes: [SG0V10010D, SG00000018, SG00000013, SG0V10010R, SG00000010]
sources: [Nar83, Moh87, Hau03, Hau10, HP19a, Kuh-def, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What fails in characteristic $p$

Three phenomena break the proof of Section 1.3 in characteristic $p$, and all three shape the method of this book. First, the locus of maximal order of a hypersurface need not lie in any regular hypersurface, so there is no hypersurface of maximal contact and no induction on the dimension of an ambient space. Second, the natural invariants that should drop under blowups can increase. Third, the valuations that measure progress in a local proof can have defect, and then the classical measures of progress do not move. Each phenomenon is shown here on a computation that the reader can repeat by hand.

Throughout this section $k$ is a field of characteristic $p > 0$. We use the Hasse derivatives of Definition 1.3.1 and the following consequence of their Leibniz rule $D^{(\alpha)}(gh) = \sum_{\beta + \gamma = \alpha} D^{(\beta)} g\, D^{(\gamma)} h$: if $\mathfrak p$ is a prime ideal of $k[x_1, \dots, x_n]$ and $e \ge |\alpha|$, then $D^{(\alpha)}(\mathfrak p^e) \subseteq \mathfrak p^{e - |\alpha|}$. Indeed, applied to a product $g_1 \cdots g_e$ of elements of $\mathfrak p$, the iterated Leibniz rule gives a sum of products $\prod_i D^{(\beta_i)} g_i$ with $\sum_i \beta_i = \alpha$, and at least $e - |\alpha|$ of the $\beta_i$ are zero.

### No hypersurface of maximal contact

**Definition 1.4.1 (locus of maximal order).** Let $M$ be a regular Noetherian scheme and $f \in \mathcal O(M)$, nonzero at every generic point, such that $d = \max_{a \in M} \operatorname{ord}_a f$ is finite. The *locus of maximal order* of $f$ is $\operatorname{Max}(f) = \{a \in M : \operatorname{ord}_a f = d\}$.

Node: SG0V10010D · Lean: none

If $k$ is algebraically closed and $M = \mathbb A^n_k$, then by Taylor's formula (Section 1.3) the closed points of $\operatorname{Max}(f)$ are the common zeros of the Hasse derivatives $D^{(\alpha)} f$ with $|\alpha| < d$. For example $\operatorname{Max}(y^2 - x^3) = \{0\}$ with $d = 2$, and $\operatorname{Max}(xy)$ on $\mathbb A^3_k$ with coordinates $x, y, z$ is the $z$-axis, which is also the singular locus of $V(xy)$. In general the two differ. For $f = x^2 y$ on $\mathbb A^3_k$ the scheme $V(f)$ is not reduced along the plane $V(x)$, so $\operatorname{Sing} V(f) = V(x)$, while $f$ has order $3$ on the $z$-axis $V(x, y)$ and order at most $2$ elsewhere, so $\operatorname{Max}(f) = V(x, y)$. The locus of maximal order is the locus where the singularity is worst, and it is the natural first centre of a blowup.

The following example is due to Narasimhan [Nar83].

**Proposition 1.4.2 (Narasimhan).** Let $k$ have characteristic $2$ and
$$f = z^2 + x y^3 + y w^3 + x^7 w \in k[x, y, w, z].$$
Let $\gamma(t) = (t^7, t^{19}, t^{15}, t^{32})$ give the values of $(x, y, w, z)$. Then:

1. $\operatorname{ord}_a f \le 2$ at every point $a$ of $\mathbb A^4_k$, and $\operatorname{ord}_0 f = 2$;
2. $f$ has order $2$ at the point $\gamma(c)$ for every $c$ in every field extension of $k$;
3. no power series $h \in k[[x, y, w, z]]$ of order $1$ satisfies $h(\gamma(t)) = 0$ in $k[[t]]$.

Consequently no formal regular hypersurface germ at the origin contains the formal curve $\gamma$. If $k$ is infinite, no regular hypersurface $H$ defined on a neighbourhood $U$ of the origin contains all the $k$-points of $U$ at which $f$ has order $2$. In particular $f$ has no hypersurface of maximal contact at the origin: condition 1 of Definition 1.3.2 already fails.

Node: SG00000018 · Lean: `Singularity.Examples.narasimhan`

*Proof.* (1) The Hasse derivative $D_z^{(2)} f$ is the coefficient of $T^2$ in $f(x, y, w, z + T)$, which is $1$. If $f \in \mathfrak p_a^3$ for the prime $\mathfrak p_a$ of a point $a$, then $1 = D_z^{(2)} f \in \mathfrak p_a$, which is absurd. So $\operatorname{ord}_a f \le 2$. Every monomial of $f$ has degree at least $2$, so $\operatorname{ord}_0 f = 2$.

(2) In characteristic $2$ the first partial derivatives are
$$\partial_x f = y^3 + x^6 w, \quad \partial_y f = x y^2 + w^3, \quad \partial_w f = y w^2 + x^7, \quad \partial_z f = 0,$$
using $7 \equiv 3 \equiv 1$ and $2 \equiv 0$. Substitute $\gamma(t)$. Each monomial of $f$ becomes $t^{64}$: $z^2 = t^{64}$, $x y^3 = t^{7 + 57}$, $y w^3 = t^{19 + 45}$, $x^7 w = t^{49 + 15}$. So $f(\gamma(t)) = 4t^{64} = 0$. Similarly
$$\partial_x f(\gamma) = t^{57} + t^{42 + 15} = 0, \quad \partial_y f(\gamma) = t^{7 + 38} + t^{45} = 0, \quad \partial_w f(\gamma) = t^{19 + 30} + t^{49} = 0.$$
These are identities in $k[t]$, so they hold at $t = c$ for every $c$ in every extension field $k'$ of $k$. The point $\gamma(c)$ is $k'$-rational, and by Taylor's formula $f$ has order at least $2$ there, because $f$ and its first Hasse derivatives (which are the first partial derivatives) vanish at it. By (1) the order is exactly $2$.

(3) Let $h \in k[[x, y, w, z]]$ have order $1$, and write its linear part as $c_x x + c_y y + c_w w + c_z z \ne 0$. Give $x, y, w, z$ the weights $7, 19, 15, 32$, so that a monomial $x^{\beta_1} y^{\beta_2} w^{\beta_3} z^{\beta_4}$ becomes $t$ to the power of its weight under $\gamma$. We claim that none of the four numbers $7, 15, 19, 32$ is the weight of a monomial of degree at least $2$, that is, none is a sum of two or more elements of $\{7, 15, 19, 32\}$ (repetitions allowed). The sums of two or more elements that are at most $32$ are $14, 21, 22, 26, 28, 29, 30$ (namely $7+7$, $7+7+7$, $7+15$, $7+19$, $7 \cdot 4$, $7+7+15$, $15+15$), and none of $7, 15, 19, 32$ is among them. Now choose one of the variables, say $u$ of weight $e$, with $c_u \ne 0$. The coefficient of $t^e$ in $h(\gamma(t))$ is the sum of the coefficients of the monomials of $h$ of weight $e$. By the claim, the only such monomial is $u$ itself. So the coefficient of $t^e$ in $h(\gamma(t))$ is $c_u \ne 0$, and $h(\gamma(t)) \ne 0$.

*The consequences.* A formal regular hypersurface germ at the origin is $V(h)$ for some $h \in k[[x, y, w, z]]$ of order $1$, and it contains $\gamma$ if $h(\gamma(t)) = 0$; by (3) this never happens. Next let $k$ be infinite and let $H$ be a regular hypersurface in a neighbourhood $U$ of the origin, with $0 \in H$. The local ring $R = \mathcal O_{\mathbb A^4, 0}$ is a unique factorization domain [Mat, Theorem 20.3], so the height one prime of $H$ at $0$ is principal, generated by some $h = a/b$ with $a, b \in k[x, y, w, z]$ and $b(0) \ne 0$. Since $R/hR$ is regular of dimension $3$, its maximal ideal needs only $3$ generators, so $h \notin \mathfrak m_0^2$, that is, $\operatorname{ord}_0 h = 1$ [Mat, Theorem 14.2]. Shrinking $U$, we may assume that $b$ is invertible on $U$ and $H = V(a) \cap U$. Suppose that $H$ contains every $k$-point of $U$ at which $f$ has order $2$. The set of $c \in k$ with $\gamma(c) \in U$ is a nonempty open subset of the line, hence infinite because $k$ is infinite, and by (2) $a(\gamma(c)) = 0$ for all such $c$. So the polynomial $a(\gamma(t))$ has infinitely many roots and is zero, and $h(\gamma(t)) = a(\gamma(t))/b(\gamma(t)) = 0$ in $k[[t]]$. This contradicts (3). $\square$

**Remark 1.4.3 (the embedding dimension of the curve).** The proof of (3) has a geometric meaning. The exponents $7, 15, 19, 32$ are the minimal generators of the numerical semigroup $S = \langle 7, 15, 19, 32 \rangle$ that they generate, and the complete local ring of the image curve of $\gamma$ at the origin is $k[[t^s : s \in S]]$, a ring of embedding dimension $4$. Indeed, $k[t]$ is finite over $k[t^7]$, so the image of $\gamma$ is closed, with coordinate ring $A = k[t^7, t^{15}, t^{19}, t^{32}] \subseteq k[t]$, spanned by the $t^s$ with $s \in S$. Let $\mathfrak m = (t^7, t^{15}, t^{19}, t^{32})A$. Then $\mathfrak m^n \subseteq t^{7n}k[t]$, and an element of $A$ divisible by $t^{32n}$ is a combination of monomials $t^s$ with $s \in S$ and $s \ge 32n$, each a product of at least $n$ of the four generators, so it lies in $\mathfrak m^n$. So the $\mathfrak m$-adic topology of $A$ is the one induced by the $t$-adic topology of $k[t]$, and the completion of $A$ at $\mathfrak m$ is its closure in $k[[t]]$, the ring of power series supported on $S$. Its maximal ideal modulo the square has the classes of $t^7, t^{15}, t^{19}, t^{32}$ as a basis, since by the proof of (3) none of these exponents is a sum of two or more elements of $S \setminus \{0\}$, while every other element of $S \setminus \{0\}$ is such a sum. A regular hypersurface containing the curve would present this ring as a quotient of a regular local ring of dimension $3$, which has embedding dimension at most $3$. So the curve needs all four coordinates: it is not contained in any regular hypersurface. Only the containment of this one curve is needed, so the argument does not require a description of the whole locus of order $2$. In characteristic zero this cannot happen, by Proposition 1.3.3 (3). The variable names fixed here are used again in Chapter 24.

### Invariants that increase

Since there is no hypersurface of maximal contact, the characteristic $p$ approaches to resolution measure a singularity by invariants defined in other ways. The simplest setting is a purely inseparable equation $z^p + F(x)$. Here a coordinate change $z \mapsto z + u(x)$ replaces $F$ by $F + u^p$, so the monomials of $F$ that are $p$-th powers carry no information, and should be removed before $F$ is measured.

**Definition 1.4.4 (residual order).** Let $k$ be perfect, $f = z^p + F$ with $F \in k[[x_1, \dots, x_m]]$, and let $E = V(x_1 \cdots x_r)$, $0 \le r \le m$, be the exceptional divisor of the earlier blowups. Call $F$ *clean* if no monomial of $F$ has its exponent in $p\mathbb N^m$. Every $F$ can be cleaned: the monomials $c\,x^{p\beta}$ of $F$ form a series $\sum c_\beta x^{p\beta} = u^p$ with $u = \sum c_\beta^{1/p} x^\beta$, and the change $z \mapsto z + u$ replaces $F$ by $F - u^p$, which is clean. Write the cleaned $F$ as $x_1^{a_1} \cdots x_r^{a_r} G$, where $G$ is divisible by none of $x_1, \dots, x_r$. The *residual order* of $f$ is $\operatorname{ord}_0 G$.

Node: SG00000013 · Lean: `Singularity.residualOrderAlong`

The cleaned series is unique: every change $z \mapsto z + v(x)$ adds $v^p$ to $F$, and $v^p$ has all its exponents in $p\mathbb N^m$, so it does not change the clean part of $F$. Hence the residual order depends only on $f$ and $E$. The monomial factor $x^a$ is set aside because, along the exceptional divisor, the earlier blowups have already put $F$ in a normal form; $G$ is the part that is still to be resolved. For example, $f = z^2 + x^2 + y^3$ with $E = \emptyset$ has cleaned $F = y^3$ and residual order $3$. For a non-example of the naive measure, $\operatorname{ord}_0 F$ for $F = x^2 + y^3$ is $2$, but this number changes under $z \mapsto z + x$ and so is not an invariant of $f$.

In characteristic zero the analogous invariants do not increase under the permitted blowups; this is what makes Hironaka's induction terminate. In characteristic $p$ the residual order can increase. The points where it does were called *kangaroo points* by Hauser [Hau10], because the invariant jumps up at a point that the data before the blowup do not single out.

**Example 1.4.5 (a kangaroo point, $p = 2$).** Let $k$ be perfect of characteristic $2$, $f = z^2 + x^3 y + x y^3$ on $\mathbb A^3_k$, and $E = V(xy)$: both coordinate planes are exceptional, coming from earlier blowups. Then
$$F = x^3 y + x y^3 = xy(x^2 + y^2) = xy(x + y)^2.$$
Its monomials have exponents $(3, 1)$ and $(1, 3)$, not in $2\mathbb N^2$, so $F$ is clean. The monomial factor is $xy$ and $G = (x + y)^2$, so the residual order is $2$. The order of $f$ is $2$ at the origin and at most $2$ everywhere ($D_z^{(2)} f = 1$), so the origin lies in the locus of maximal order. Blow it up.

*The chart $y = x y_1$, $z = x z_1$.* Here
$$f = x^2 z_1^2 + x^4 y_1 + x^4 y_1^3 = x^2\big(z_1^2 + x^2 y_1 (1 + y_1)^2\big),$$
so the strict transform is $f' = z_1^2 + F'$ with $F' = x^2 y_1 (1 + y_1)^2$. In this chart the exceptional divisor is $V(x)$ (the new exceptional plane) together with $V(y_1)$ (the strict transform of $V(y)$); the strict transform of $V(x)$ does not meet the chart. The points of the new exceptional plane at which $f'$ has order $2$ are the points of the line $x = z_1 = 0$. We compute the residual order at the points of this line.

- At $y_1 = 1$. Put $u = y_1 + 1$, so $y_1 = 1 + u$ and $1 + y_1 = u$. Then $F' = x^2(1 + u)u^2 = x^2 u^2 + x^2 u^3$. The monomial $x^2 u^2 = (xu)^2$ is a square, and $z_2 = z_1 + xu$ gives $f' = z_2^2 + x^2 u^3$, which is clean. At this point $V(y_1)$ does not pass, so the exceptional divisor is $V(x)$ alone, the monomial factor is $x^2$, and $G' = u^3$. The residual order is $3$.
- At $y_1 = 0$. The series $F' = x^2 y_1 + x^2 y_1^3$ is clean, the exceptional divisor is $V(x y_1)$, the monomial factor is $x^2 y_1$, and $G' = (1 + y_1)^2$ is a unit. The residual order is $0$.
- At $y_1 = c$ with $c \ne 0, 1$ (over the algebraic closure if needed). Put $v = y_1 + c$. Then $F' = x^2 (v + c)(v + 1 + c)^2 = x^2\big(v^3 + c v^2 + (1 + c)^2 v + c(1 + c)^2\big)$. The monomials $c x^2 v^2$ and $c(1 + c)^2 x^2$ are squares and are removed by cleaning, which leaves $x^2\big(v^3 + (1 + c)^2 v\big) = x^2 v (v + 1 + c)^2$. The exceptional divisor is $V(x)$, and $G' = v(v + 1 + c)^2$ has order $1$, since $1 + c \ne 0$.

*The chart $x = z x_2$, $y = z y_2$.* Here $f = z^2\big(1 + z^2(x_2^3 y_2 + x_2 y_2^3)\big)$, and the strict transform is a unit along the exceptional plane $V(z)$. The chart $x = x_1 y$, $z = y z_1$ is symmetric to the first one (Exercise 1.9.7).

So the residual order goes up from $2$ to $3$ at the point $y_1 = 1$. Before the blowup, that point is the direction of the line $x + y = 0$, the zero set of the factor $(x + y)^2$ of $G$; it is not the direction of either exceptional plane, and nothing in the numerical data at the origin marks it. The increase has two causes: the square $x^2u^2$ that appears after the blowup and is cleaned away, and the loss of the exceptional component $V(y)$, which no longer passes through the point and so no longer absorbs the factor $1 + u$ of $F'$. The second cause is essential. If only $V(x)$ is exceptional before the blowup, then $F = x \cdot y(x + y)^2$, the residual order at the origin is $\operatorname{ord}\, y(x+y)^2 = 3$, and after the blowup it is $3$ at $y_1 = 1$, at most $1$ at the other points of the line (at $y_1 = 0$, $V(y_1)$ is now not exceptional and $G' = y_1(1+y_1)^2$), and the invariant does not increase.

At a closed point $a'$ whose residue field is a finite extension $L$ of $k$, the residual order is computed after the base change from $k$ to $L$: over $L$ there is an $L$-rational point over $a'$, and the residual order at $a'$ is that of Definition 1.4.4 in coordinates centred at it. Example 1.4.5 did the same over the algebraic closure at the points $y_1 = c$.

The increase is bounded. The following theorem is due to Moh [Moh87]; see [Hau10] for a discussion in the language used here.

**Proposition 1.4.6 (Moh's bound).** Let $k$ be perfect of characteristic $p$, $q = p^e$ with $e \ge 1$, and $f = z^q + F$ with $F$ clean (with $p$-th powers replaced by $q$-th powers in Definition 1.4.4) and $\operatorname{ord}_0 F \ge q$. Blow up the origin, take as the new exceptional divisor the exceptional component of the blowup together with the strict transforms of the components of $E$, and let $a'$ be a point over the origin at which the strict transform of $f$ still has order $q$. Then the residual order at $a'$ is at most the residual order at the origin plus $q/p$. In particular, for $q = p$ the residual order increases by at most $1$.

Node: SG0V10010R · Lean: `Singularity.seriesResidualOrderAlong_pointChart_map_le`

Lean: at every closed point over the origin with this convention, over any field of characteristic $p$: for power series, `Singularity.seriesResidualOrderAlong_pointChart_map_le`, with the residual order of Definition 1.4.4 for power series `Singularity.seriesResidualOrderAlong` and `Singularity.seriesResidualOrderAlong_pointChart_le`, and for polynomials, `Singularity.residualOrderAlong_pointChart_map_le`, from `Singularity.residualOrderAlong_pointChart_le` and the invariance under base change `Singularity.residualOrderAlong_map`.

Example 1.4.5 attains the bound for $q = p = 2$. A bounded increase is not enough for an induction: it allows the invariant to oscillate, and the many programmes for resolution in characteristic $p$ that are based on such invariants differ in how they control the oscillation (Chapter 24).

### Defect

The third difficulty is algebraic, and it is the one that the method of this book confronts directly. Local proofs of resolution, beginning with Zariski's, work one valuation at a time. Their measures of progress are the invariants of a finite extension of valued fields: the ramification index and the residue degree. In characteristic $p$ there are extensions of positive degree in which both are $1$.

**Definition 1.4.7 (defect).** Let $(K, v)$ be a Henselian valued field and $L/K$ a finite extension, with the unique extension $w$ of $v$ to $L$. Let $e = (w(L^\times) : v(K^\times))$ be the ramification index and $f = [\kappa_w : \kappa_v]$ the residue degree, where $\kappa_v$ and $\kappa_w$ are the residue fields of $v$ and $w$. The *defect* of $L/K$ is
$$d(L/K) = \frac{[L : K]}{e f}.$$

Node: SG00000010 · Lean: none

By the lemma of Ostrowski, $d(L/K)$ is a power of the characteristic exponent of the residue field, that is, $1$ if $\operatorname{char} \kappa_v = 0$ and a power of $p$ if $\operatorname{char} \kappa_v = p$ [Kuh-def]. So defect is a phenomenon of positive residue characteristic. For a non-example, every finite separable extension of a complete discretely valued field has $[L : K] = e f$, so its defect is $1$ [Kuh-book]. Section 4.4 develops the theory.

**Example 1.4.8 (an Artin-Schreier extension with defect).** Let
$$K = \mathbb F_p((x))^{\mathrm{perf}} = \bigcup_{m \ge 0} \mathbb F_p((x^{1/p^m})),$$
with the valuation $v$ trivial on $\mathbb F_p$ and $v(x) = 1$. Each $\mathbb F_p((x^{1/p^m}))$ is complete, hence Henselian, and an increasing union of Henselian valued fields is Henselian, since a polynomial over $K$ has its coefficients in one of them. The value group of $K$ is $\mathbb Z[1/p]$ and its residue field is $\mathbb F_p$. All these fields lie in the Hahn field $\mathbb F_p((x^{\mathbb Q}))$ of formal sums $\sum_{s \in S} c_s x^s$ with well-ordered support $S \subseteq \mathbb Q$ (Chapter 5), whose valuation sends a nonzero series to the least element of its support.

Consider the Artin-Schreier polynomial $T^p - T - x^{-1}$ and the element
$$\vartheta = \sum_{i \ge 1} x^{-1/p^i} = x^{-1/p} + x^{-1/p^2} + x^{-1/p^3} + \cdots$$
of $\mathbb F_p((x^{\mathbb Q}))$; its support $\{-1/p, -1/p^2, \dots\}$ is increasing, hence well-ordered. Since the $p$-th power map is additive and fixes $\mathbb F_p$,
$$\vartheta^p = \sum_{i \ge 1} x^{-1/p^{i-1}} = x^{-1} + \vartheta,$$
so $\vartheta$ is a root. It does not lie in $K$: an element of $K$ lies in some $\mathbb F_p((x^{1/p^m}))$, so its support lies in $p^{-m}\mathbb Z$, while the support of $\vartheta$ contains $-1/p^{m+1}$. The roots of $T^p - T - x^{-1}$ are $\vartheta + i$, $i \in \mathbb F_p$, so the polynomial has no root in $K$, and an Artin-Schreier polynomial with no root is irreducible. So $L = K(\vartheta)$ has degree $p$.

The ramification index is $1$. The value group $\Gamma_L$ of $L$ contains $\mathbb Z[1/p]$ with index $e$, and $e f d(L/K) = [L : K] = p$ with $d(L/K)$ a power of $p$ (the lemma of Ostrowski after Definition 1.4.7), so $e$ is $1$ or $p$. If $e = p$, there is $\gamma \in \Gamma_L \setminus \mathbb Z[1/p]$ with $p\gamma \in \mathbb Z[1/p]$, and then $\gamma = (p\gamma)/p \in \mathbb Z[1/p]$, because $\mathbb Z[1/p]$ is divisible by $p$. This is a contradiction. The residue degree is $1$: the residue field of $L$ lies in the residue field of $\mathbb F_p((x^{\mathbb Q}))$, which is $\mathbb F_p$. Since $K$ is Henselian, the valuation of $L$ is the restriction of the Hahn valuation. So
$$[L : K] = p, \qquad e = f = 1, \qquad d(L/K) = p.$$

A local proof that measures progress by $e$ and $f$ sees no progress in passing from $K$ to $L$, although the degree is $p$. The reason is that $\vartheta$ is a limit, in a weak sense, of a sequence of elements of $K$ that has no limit in $K$. The partial sums $s_m = x^{-1/p} + \cdots + x^{-1/p^m}$ lie in $K$, and $v(\vartheta - s_m) = -1/p^{m+1}$ increases with $m$, so they approximate $\vartheta$ better and better. But no element of $K$ approximates $\vartheta$ to a value $\ge 0$: if $c \in \mathbb F_p((x^{1/p^m}))$, then the terms $x^{-1/p^i}$ of $\vartheta$ with $i > m$ survive in $\vartheta - c$, so $v(\vartheta - c) \le -1/p^{m+1} < 0$. The values $v(\vartheta - c)$, $c \in K$, approach $0$ and never reach it. This is the typical behaviour of a defect extension, and it is why the extension is invisible to $e$ and $f$. Running example E3 (Example 2.6.3) is the same equation $\vartheta^p - \vartheta = x^{-1}$ over the henselization of the perfect hull of $k(x)$, and Chapters 4, 5 and 16 return to it.
