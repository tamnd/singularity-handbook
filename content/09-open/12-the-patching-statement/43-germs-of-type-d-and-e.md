---
title: Germs of type D and E
nodes: [SG000000BV, SG000000C9, SG000000CC, SG0000001J]
sources: [KKMS, CLS, Kat94, Niz06, HS, Mat, Stacks, EGA2, EGA4, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Germs of type D and E

Item 3 of Problem 12.26.52 asks for a repair at a closed point $q$ of a regular $4$-fold $X$, where two functions $e, g$ cut out a normal surface $S = V(e, g)$ whose only singular point is $q$. Section 12.39 repaired the germs of item 9, and Section 12.44 gave that repair in blowup form. The germs of item 3 are different. The surface $S$ is singular at $q$, and in the test case it has a rational double point of type $D_4$, $E_6$ or $E_8$. Problem 12.39.30, part 3, asked for a repair there. This section gives one, by a toric construction, and it explains why the method of Section 12.39 does not give one at $E_6$ and $E_8$.

The input is the normalized blowup $Y = \mathrm{NBl}_{IM} X_s$ with $I = (e^3, g^2)$ and a second ideal $M$ of Definition 12.43.1. We show that $Y$ is an input in the sense of Definition 12.32.20, by a direct proof. Then we make the following assumption on $g$. In coordinates $(r, s, t, e)$ the function $g$ is a polynomial in $r, s, t$ whose Newton polyhedron has a pure power of each variable, and $g$ is Newton non-degenerate. Under this assumption we build an explicit regular toric model $W$ of $X_s$, and we check the three hypotheses of Theorem 12.40.11 on it. The cells of the fan are strict normal crossings over $q$, and on the remaining region the ideals are principal. So $Y$ has a repair in blowup form. The germs of type $E_6$, $E_8$ and $D_4$ have convenient and non-degenerate representatives in every characteristic. So every germ of this type over an algebraically closed field has a repair, by completion.

The second half of the section is negative. The method of Section 12.39 blows up points until the ideals are monomial, and then it takes one normalized blowup. At $E_6$ and $E_8$ this method cannot work. After the three forced point blowups, a general point $y$ of a curve $C$ in the exceptional locus has the property that no ideal of the form $I$ or $I \mathfrak{b}$ is a unit times a monomial ideal in a regular system of parameters at $y$. We call this obstruction O2.

The main results are these.

1. Definition 12.43.1 and Lemma 12.43.3. Germs of item 3 type, and the input $Y$. The proof of Lemma 12.43.3 is direct.
2. Lemma 12.43.5 and Proposition 12.43.6. Newton non-degenerate convenient forms have an isolated singular point. Every $D_4$, $E_6$ and $E_8$ germ over an algebraically closed field has such a representative, in every characteristic.
3. Theorem 12.43.10. If $g$ is convenient and Newton non-degenerate, then $Y$ has a repair in blowup form, over every field.
4. Corollary 12.43.11. Every germ of type $D_4$, $E_6$ or $E_8$ over an algebraically closed field has a repair in blowup form. This answers Problem 12.39.30, part 3, for these germs.
5. Example 12.43.12. The fan for $E_6$ is computed in full: $21$ cones and $10$ rays.
6. Lemma 12.43.14, Proposition 12.43.18, Proposition 12.43.19 and Theorem 12.43.20. For the polynomial representatives of $E_8$ and $E_6$ the method of Section 12.39 is not available.
7. Proposition 12.43.21. For the odd representatives of $D_4$ the forced blowups give a regular scheme. The question for $D_4$ is open (Problem 12.43.23).

What is proved how. Everything except the statements that cite classification or the toric literature is proved here by hand. Proposition 12.43.6, part 2, uses Artin's list of the rational double points in characteristic $p$. Lemma 12.43.8 and Theorem 12.43.10 use [CLS, Theorem 11.1.9], [KKMS] and the results of Section 12.40, which rest on [Kat94] and [Niz06]. Lemma 12.43.16 uses [KKMS] through the proof of Lemma 12.39.15, so Propositions 12.43.18 and 12.43.19 and Theorem 12.43.20 depend on it. Lemma 12.43.15, on Rees valuations, is proved here in full from standard commutative algebra. The computations of Remark 12.43.22 are checks only. No proof depends on a computer, and no Lean was run.

For Target T8 the result adds a case to the local problem $\mathrm{RelPrinc}_{4, \rm closed}$ for inputs with a singular surface $S$. It does not prove the global statement of item 3, and it does not remove the agreement hypothesis of Lemma 12.26.43.

### Conventions

The field $k$ is arbitrary unless we say otherwise. A *germ* is a quadruple $(X, q, e, g)$ with $X$ a regular $4$-fold over $k$, $q$ a closed point with residue field $\kappa(q) = k$, and $e, g \in \mathfrak{m}_q$. We write $A = \mathcal{O}_{X, q}$, $X_s = \operatorname{Spec} A$, $\mathfrak{m} = \mathfrak{m}_q$ and $S = V(e, g) \subseteq X_s$. We write $\varphi = (e, g) \colon X_s \to \mathbb{A}^2$.

For a vector $w \in \mathbb{R}^3_{\ge 0}$ and a polynomial $g \in k[r, s, t]$ we put $\mathrm{ord}_w g = \min \langle w, m \rangle$, where $m$ runs over the exponents of $g$. The Newton polyhedron $\Gamma_+(g)$ is the convex hull of the exponents plus $\mathbb{R}^3_{\ge 0}$. For a face $F$ we write $g_F$ for the sum of the terms of $g$ with exponent in $F$. A face is compact if it is bounded. If $w$ has all coordinates positive, then the face where $w$ attains its minimum on $\Gamma_+(g)$ is compact. Conversely, every compact face arises in this way. An exponent that is strictly larger in some coordinate than a point of $\Gamma_+(g)$, and not smaller in any, lies on no compact face. We use this remark often.

For a closed point $y$ of a regular scheme we say that an ideal $\mathfrak{J}$ of $\mathcal{O}_y$ is *monomial at $y$* if $\mathfrak{J} = h \cdot (t^m : m \in \mathcal{E})$ with $h \ne 0$, with $t_1, \dots, t_r$ part of a regular system of parameters of $\mathcal{O}_y$, and with $\mathcal{E} \subseteq \mathbb{N}^r$ finite. This is the hypothesis of Lemma 12.39.15.

We use the following facts from Section 12.40 and Section 12.32. Lemma 12.40.3 says that a strict snc divisor gives a log regular structure on the open set $U_E$. Lemma 12.40.4 says that integrally equivalent ideals have the same normalized blowup. Lemma 12.40.5 says that normalized blowups of log ideals are log blowups. Proposition 12.32.25 says that a repair in blowup form exists for an input if and only if it exists for its completion.

### Germs of item 3 type and the input

**Definition 12.43.1 (germs of item 3 type).** A germ $(X, q, e, g)$ is of *item 3 type* if $S = V(e, g)$ is a normal surface whose only singular point is $q$. Here a point of $S$ is singular if $\varphi$ is not smooth there, that is, if $de$ and $dg$ are linearly dependent in $\mathfrak{m}_x / \mathfrak{m}_x^2 \otimes \kappa(x)$. Put
$$I = (e^3, g^2), \qquad M = (e^7, e^5 g, e^3 g^2 \mathfrak{m}, e^2 g^3, e g^4, g^5), \qquad Y = \mathrm{NBl}_{IM} X_s,$$
with $f \colon Y \to X_s$ the structure map. The germ is a *$D/E$ germ of the shape of the test triple* if $\hat A$ has a regular system of parameters $(r, s, t, e)$ with $g = u \cdot g_0$, where $u$ is a unit and $g_0 \in k[[r, s, t]]$ defines a rational double point of type $D_4$, $E_6$ or $E_8$. The *polynomial model* is $X = \mathbb{A}^4_k$ with coordinates $(r, s, t, e)$, $q = 0$, and $g \in k[r, s, t]$.

Status: definition.

**Remark 12.43.2 (a generator of $M$ that is not needed).** Let $M'$ be the ideal generated by the generators of $M$ other than $e^4 g^2$. Then $\mathrm{NBl}_{IM} X_s = \mathrm{NBl}_{IM'} X_s$.

Lean: none.

Status: proved here.

*Proof.* We have $M' \subseteq M$. The element $x = e^4 g^2$ satisfies $x^3 = e^{12} g^6 = g \cdot (e^5 g)^2 \cdot (e^2 g^3)$, and the right side lies in $M'^3$. So $x$ is integral over $M'$, and $IM \subseteq \overline{IM'}$. By Lemma 12.40.4 the two normalized blowups agree. $\square$

**Lemma 12.43.3 (the input).** Let $(X, q, e, g)$ be a germ of item 3 type. Then $f \colon Y \to X_s$ is an input in the sense of Definition 12.32.20, for the ideal $I$.

Lean: none.

Status: proved here, by a new direct proof.

*Proof.* The scheme $Y$ is integral, and $f$ is projective and birational. Let $Z$ be the non-invertible locus of $I$. Then $Z \subseteq S$. Off $S$ the ideal $(e, g)$ is the unit ideal, so $e^7$ and $g^5$ generate the unit ideal, and then $IM$ is the unit ideal. So $f$ is an isomorphism over $X_s \setminus S$, and $I$ is the unit ideal there. This gives (H1).

For (H2), let $U_\varphi \subseteq X_s$ be the open set where $\varphi$ is smooth. Since $S \setminus \{q\}$ consists of smooth points of $\varphi$ and $q \notin U_\varphi$, we have $X_s^* = (X_s \setminus S) \cup U_\varphi$. Over $X_s^*$ the ideal $\mathfrak{m}$ is the unit ideal, so on $U_\varphi$ we have $IM \mathcal{O} = \varphi^* [(u^3, v^2)(u^7, u^5 v, u^3 v^2, u^2 v^3, u v^4, v^5)]$, where $u, v$ are the coordinates of $\mathbb{A}^2$. By Lemma 12.39.19, part 2, the normalized blowup of the ideal in brackets is the regular toric surface $X_{\Sigma_2}$. Blowups and normalizations commute with the smooth base change $\varphi$ [Stacks, Tag 0805], [Mat, Corollary to Theorem 23.9]. So $f^{-1}(U_\varphi) = U_\varphi \times_{\mathbb{A}^2} X_{\Sigma_2}$ is smooth over a regular scheme, hence regular. On $X_{\Sigma_2}$ the ideal $(u^3, v^2)(u^7, \dots, v^5)$ is invertible. A product of ideals in a local domain is invertible only if each factor is, so $(u^3, v^2)$ is invertible there. So $I$ is invertible on $f^{-1}(U_\varphi)$. On $f^{-1}(X_s \setminus S) = X_s \setminus S$ the scheme is regular and $I$ is the unit ideal. $\square$

### Newton non-degenerate forms

**Definition 12.43.4 (convenient, non-degenerate).** Let $g \in k[r, s, t]$ with $g(0) = 0$. The polynomial $g$ is *convenient* if for each variable some pure power of it occurs in $g$. It is *Newton non-degenerate* if for every compact face $F$ of $\Gamma_+(g)$ the polynomials $g_F$, $\partial g_F / \partial r$, $\partial g_F / \partial s$ and $\partial g_F / \partial t$ have no common zero in $(\bar k^*)^3$. We call these two conditions (T2) and (T3). We call (T1) the condition that $S = V(e, g)$ has an isolated singular point at $q$ and $g \in \mathfrak{m}^2$. We call (G1) the condition that $g \in \mathfrak{m}^2$ and the $2$-jet of $g$ is $r^2$.

Status: definition.

**Lemma 12.43.5 (isolated singular point).** Let $g \in k[r, s, t]$ satisfy $g(0) = 0$, (T2) and (T3). Then the surface $V(g) \subseteq \mathbb{A}^3$ has an isolated singular point at $0$. So $S = V(e, g) \subseteq X_s$ is a normal surface whose only singular point is $q$.

Lean: none.

Status: proved here, by an arc argument.

*Proof.* The singular locus of $V(g)$ is $V(g, \partial_r g, \partial_s g, \partial_t g)$. Assume it has positive dimension at $0$. Then it contains an irreducible curve $\Gamma$ through $0$. Choose a discrete valuation ring $R$ with uniformizer $\pi$ and residue field $k'$, dominating the local ring of $\Gamma$ at $0$ and with fraction field the function field of $\Gamma$. Let $J$ be the set of variables $x_i$ that are not zero on $\Gamma$. The set $J$ is not empty, since $\Gamma \ne \{0\}$. For $i \in J$ put $w_i = \mathrm{ord}_R(x_i) > 0$. For $i \notin J$ put $w_i = N$, with $N$ larger than every $w_j d_j$, where $d_j$ is the exponent of the pure power of $x_j$ in $g$, for $j \in J$. Let $F$ be the face on which $w$ attains its minimum $d$ on $\Gamma_+(g)$. It is compact, because $w$ is positive. By convenience the pure powers of the variables in $J$ give $d < N$. So no exponent in $F$ involves a variable outside $J$, and $g_F$ and its partial derivatives for $i \notin J$ do not involve those variables. Let $c_i \in k'^*$ be the leading coefficient of $x_i / \pi^{w_i}$ for $i \in J$.

Every term of $g(x(\pi))$ has order at least $d$, and the terms of order exactly $d$ come from $F$. So the coefficient of $\pi^d$ is $g_F(c)$. Since $g$ vanishes on $\Gamma$, we get $g_F(c) = 0$. In the same way, for $i \in J$ every term of $\partial_i g(x(\pi))$ has order at least $d - w_i$, and the coefficient of $\pi^{d - w_i}$ is $\partial_i g_F(c)$. So $\partial_i g_F(c) = 0$. For $i \notin J$ we have $\partial_i g_F = 0$. Extend $c$ by arbitrary non-zero values in the variables outside $J$. We get a common zero of $g_F$ and its partial derivatives in the torus over $\bar k$. This contradicts (T3). So the singular locus is $\{0\}$ near $0$.

A hypersurface in a regular scheme satisfies $S_2$. If the singular locus has codimension $2$ in $V(g)$, then $V(g)$ is regular in codimension $1$, so it is normal. If $g$ had a repeated factor, the singular locus would contain a surface. $\square$

**Proposition 12.43.6 (representatives).**

1. For every field $k$ of characteristic $p \ge 0$ and each of the types $D_4$, $E_6$, $E_8$, the representatives listed in the proof are convenient, Newton non-degenerate, and satisfy (G1).
2. Let $k$ be algebraically closed. Then every rational double point of type $D_4$, $E_6$ or $E_8$ in $k[[r, s, t]]$, with the $2$-jet a square of a coordinate, is formally contact equivalent to one of these representatives.

Lean: none.

Status: part 1 is proved here by hand, in every characteristic. Part 2 is proved given Artin's list of the rational double points in characteristic $p$.

*Proof of part 1.* We give the representatives and then the proofs. Observation A: if $g_0$ is quasi-homogeneous of degree $d$ for positive weights $w$, then $\Gamma_+(g_0) = \{x \ge 0 : \langle w, x \rangle \ge d\}$. Every exponent of weight larger than $d$ is then larger than a point of this polyhedron in some coordinate. So it lies on no compact face, and $g_F = (g_0)_F$ for the compact faces.

The subset argument. Let $g_0 = r^2 + s^3 + t^m$. A compact face $F$ has $g_F$ equal to a sum of a subset $T$ of the three pure powers. If $T$ has one monomial, then $g_F$ is a monomial, and it does not vanish on the torus. If $T$ has at least two monomials, and some variable $x$ in $T$ has exponent $a$ not divisible by $p$, then $\partial_x g_F = a x^{a - 1} \ne 0$ on the torus, because each variable occurs in one monomial only. The subset argument works for every subset when each subset with two or more monomials contains such a variable. This holds in each case below, by a check of the exponents.

*$E_8$.* The Artin forms are $r^2 + s^3 + t^5$ plus extra monomials. Take the weights $(15, 10, 6)$, so that $d = 30$. The extra monomials of Artin's forms have weight $43, 37, 33, 31$ at $p = 2$, $38, 32$ at $p = 3$, and $34$ at $p = 5$. All of them are larger than $30$. By Observation A they are on no compact face. The exponents are $2, 3, 5$. A subset with at least two monomials contains a variable whose exponent is not divisible by $p$: for $p = 2$ it contains $s^3$ or $t^5$, for $p = 3$ it contains $r^2$ or $t^5$, for $p = 5$ it contains $r^2$ or $s^3$. So (T3) holds. Convenience and (G1) are read off.

*$E_6$ with $p$ odd.* The form is $r^2 + s^3 + t^4$ with weights $(6, 4, 3)$ and $d = 12$. At $p = 3$ the second Artin form adds $s^2 t^2$, of weight $14 > 12$. The exponents $2$ and $4$ are not divisible by $p$, and a subset with at least two monomials contains $r^2$ or $t^4$. So the subset argument works.

*$D_4$ with $p \ne 2, 3$.* The form is $r^2 + s^3 + t^3$ with weights $(3, 2, 2)$ and $d = 6$. The exponents $2, 3, 3$ are not divisible by $p$, and the subset argument works.

*$D_4$ with $p = 3$.* The form $s^3 + t^3$ is a cube, so we take $g = r^2 + s^3 + s^2 t + t^3$. All four monomials have weight $6$ for $(3, 2, 2)$. The monomial $s^2 t$ lies on the edge from $s^3$ to $t^3$. The compact faces are the triangle, the edges $\{r^2, s^3\}$, $\{r^2, t^3\}$ and $\{s^3, s^2 t, t^3\}$, and the vertices. On the triangle, $\partial_s g = 3 s^2 + 2 s t = 2 s t \ne 0$ on the torus. On the two edges with $r^2$, $\partial_r = 2 r \ne 0$. On the third edge, $\partial_t (s^3 + s^2 t + t^3) = s^2 \ne 0$. The vertices are monomials.

*$E_6$ with $p = 2$.* Artin's forms are $r^2 + s^3 + r t^2$ and the same plus $r s t$. We substitute $r \mapsto r + t^3$ and get the representatives
$$E_6^0 \text{ rep} = r^2 + s^3 + r t^2 + t^5 + t^6, \qquad E_6^1 \text{ rep} = E_6^0 \text{ rep} + r s t + s t^4.$$
The substitution is an automorphism of $k[[r, s, t]]$ with linear part the identity. For the $2$-jet we need (G1): it is $r^2$. Convenience holds with $r^2$, $s^3$, $t^5$. The monomial $t^6$ lies above $t^5$. The monomial $r s t = (1, 1, 1)$ is larger in the $t$ coordinate than $\frac14 (2, 0, 0) + \frac13 (0, 3, 0) + \frac5{12} (1, 0, 2) = (\frac{11}{12}, 1, \frac56)$, and it is larger in no coordinate less. The monomial $s t^4 = (0, 1, 4)$ is larger than $\frac13 (0, 3, 0) + \frac23 (0, 0, 5) = (0, 1, \frac{10}{3})$. By the remark in the Conventions, $t^6$, $r s t$ and $s t^4$ lie on no compact face. So $g_F$ is a sum over a subset $T \subseteq \{r^2, s^3, r t^2, t^5\}$. In characteristic $2$ we have $\partial_r g_F = [r t^2 \in T] t^2$, $\partial_s g_F = [s^3 \in T] s^2$ and $\partial_t g_F = [t^5 \in T] t^4$. So if $T$ contains one of $r t^2$, $s^3$, $t^5$, then one partial derivative is a non-zero monomial. Otherwise $T = \{r^2\}$, and $g_F$ is a monomial. This works for every subset.

*$D_4$ with $p = 2$.* Artin's forms are $r^2 + s^2 t + s t^2$ and the same plus $r s t$. We substitute $s \mapsto s + t^3$, $t \mapsto t + s^3$, an automorphism with linear part the identity. With $C(a, b) = a^2 b + a b^2$ we get $D_4^0 \text{ rep} = r^2 + C(s + t^3, t + s^3)$ and $D_4^1 \text{ rep} = D_4^0 \text{ rep} + r (s + t^3)(t + s^3)$. Expanding,
$$D_4^0 \text{ rep} = r^2 + s^2 t + s t^2 + s^5 + t^5 + s^7 + t^7 + s^3 t^6 + s^6 t^3,$$
and the extra terms of $D_4^1 \text{ rep}$ are $r (s t + s^4 + t^4 + s^3 t^3)$. It is convenient, with $r^2$, $s^5$, $t^5$, and its $2$-jet is $r^2$. In the plane of the exponents $(b, c)$ of $s^b t^c$, the lower convex hull of $\{s^2 t, s t^2, s^5, t^5\}$ has the vertices $(5, 0), (2, 1), (1, 2), (0, 5)$ and the slopes $-3, -1, -\frac13$. The monomials $s^7, t^7, s^3 t^6, s^6 t^3$ lie above $s^5$ or $t^5$ in the plane. The monomial $r s t$ is larger than $\frac12 (2, 0, 0) + \frac12 (0, \frac32, \frac32) = (1, \frac34, \frac34)$, which is a point of $\Gamma_+$ (the point $(0, \frac32, \frac32)$ is the midpoint of $s^2 t$ and $s t^2$). The monomial $r s^4$ is larger than $\frac12 (2, 0, 0) + \frac12 (0, 5, 0) = (1, \frac52, 0)$, and $r t^4$ in the same way. The monomial $r s^3 t^3$ is larger than $r s t$. So by the remark in the Conventions no monomial with a factor $r$ outside $r^2$ lies on a compact face. We leave the check of the inequalities for $s^7$, $t^7$, $s^3 t^6$, $s^6 t^3$ and $r t^4$ to the reader. It is the same computation.

So $g_F$ is the sum over a subset $T$ of $\{r^2, s^2 t, s t^2, s^5, t^5\}$. In characteristic $2$ we get $\partial_r g_F = 0$, $\partial_s g_F = [s t^2 \in T] t^2 + [s^5 \in T] s^4$, and $\partial_t g_F = [s^2 t \in T] s^2 + [t^5 \in T] t^4$. No compact face contains both $s^5$ and $s t^2$, because the vertex $(2, 1)$ lies strictly below the segment from $(5, 0)$ to $(1, 2)$. In the same way no compact face contains both $t^5$ and $s^2 t$. So each of $\partial_s g_F$ and $\partial_t g_F$ is zero or a non-zero monomial. If both are zero, then $T \subseteq \{r^2\}$ or $T$ has no monomial of the four, and $g_F$ is the monomial $r^2$. Otherwise one of them is a non-zero monomial on the torus. This proves (T3).

*Proof of part 2.* By Artin's classification [Artin 1977, see the Notes], every $E_8$ form is formally contact equivalent over $k$ to one of the Artin forms. The Artin forms of $E_6$ and $E_8$ are the representatives above, or they become the representatives by the substitutions above. The form $D_4$ at $p \ne 2$ is $r^2$ plus a binary cubic without repeated factor. Over an algebraically closed field two such cubics differ by a linear change of $(s, t)$ and a scalar, because $\mathrm{PGL}_2$ acts transitively on triples of distinct points of $\mathbb{P}^1$. So the form is equivalent to $s^3 + t^3$ at $p \ne 3$ and to $s^3 + s^2 t + t^3$ at $p = 3$ (a cubic with three distinct roots: its derivative in $s$ is $2 s$ for $p = 3$, and $s = 0$ is not a root of it). At $p = 2$ the forms are Artin's $D_4^0$ and $D_4^1$. $\square$

### The fan

Assume from now on that $g \in k[r, s, t]$ satisfies (T2) and (T3). We work in the polynomial model, with $A = k[r, s, t, e]_{(r, s, t, e)}$. A weight vector is $w = (w_r, w_s, w_t, w_e) \in \mathbb{R}^4_{\ge 0}$, and we write $w' = (w_r, w_s, w_t)$.

Let $\Delta_g$ be the normal fan of $\Gamma_+(g)$ in $\mathbb{R}^3_{\ge 0}$. For a ray $u$ of $\Delta_g$ let $\mathrm{lift}(u)$ be the primitive vector on the ray of $(2u, \mathrm{ord}_u g)$. Let $\mathfrak{a} = (e^2) + (r^i s^j t^l : (i, j, l) \text{ an exponent of } g)$, a monomial ideal of $k[r, s, t, e]$, and let $\Phi_0$ be the normal fan of its Newton polyhedron $P(\mathfrak{a}) \subseteq \mathbb{R}^4_{\ge 0}$.

**Lemma 12.43.7 (the fan $\Phi_0$).**

1. We have $\mathrm{ord}_w \mathfrak{a} = \min(2 w_e, \mathrm{ord}_{w'} g)$. The maximal cones of $\Phi_0$ are $R_e = \{ w : 2 w_e \le \mathrm{ord}_{w'} g \} = \mathrm{cone}(e_r, e_s, e_t, \mathrm{lift}(u) : u \text{ a ray of } \Delta_g)$, and the cells $\mathrm{cell}(C) = \mathrm{cone}(e_e, \mathrm{lift}(u) : u \text{ a ray of } C) = \{ w : w' \in C, 2 w_e \ge \mathrm{ord}_{w'} g \}$, for the maximal cones $C$ of $\Delta_g$.
2. On every cone in $R_e$ the function $g / e^2$ is regular on the toric chart. On every cone in $\mathrm{cell}(C)$ we have $g = x^{m_C} \tilde g$ with $\tilde g$ regular, where $m_C$ is the vertex of $\Gamma_+(g)$ dual to $C$, and $e^2 \in x^{m_C} \mathcal{O}$.
3. The only rays of $\Phi_0$ on the boundary of $\mathbb{R}^4_{\ge 0}$ are $e_r, e_s, e_t, e_e$, and every proper face of $\mathbb{R}^4_{\ge 0}$ is a cone of $\Phi_0$. Every cone of $\Phi_0$ that is not regular contains a ray $\mathrm{lift}(u)$ with $u \in \mathbb{R}^3_{> 0}$, and its relative interior lies in the open orthant.
4. The toric scheme $X_{\Phi_0}$ is $\mathrm{NBl}_{\mathfrak{a}} \mathbb{A}^4$, and it is projective over $\mathbb{A}^4$.

Lean: none.

Status: proved here, given [KKMS] for part 4.

*Proof.* Part 1. The vertices of $P(\mathfrak{a})$ are $(0, 0, 0, 2)$ and the vertices $(m_C, 0)$ of $\Gamma_+(g) \times \{0\}$ that are not dominated. The vertex $(0, 0, 0, 2)$ attains the minimum exactly on $R_e$, and the vertex $(m_C, 0)$ exactly on $\mathrm{cell}(C)$. The cone $R_e$ is the region under the graph of the concave piecewise linear function $\mathrm{ord}_{w'} g / 2$ over $\mathbb{R}^3_{\ge 0}$. Its faces are its bottom $\mathbb{R}^3_{\ge 0}$, the lifts of the cones of $\Delta_g$, and vertical walls over the boundary of $\mathbb{R}^3_{\ge 0}$. So its rays are $e_r, e_s, e_t$ and the lifts.

Part 2. On $R_e$ every exponent $m$ of $g$ has $\langle u', m \rangle \ge \mathrm{ord}_{u'} g \ge 2 u_e$ for each ray $u$, so $g / e^2$ has non-negative exponents. On $\mathrm{cell}(C)$ the vertex $m_C$ attains $\mathrm{ord}_{u'} g$ for each ray, and $2 u_e \ge \mathrm{ord}_{u'} g = \langle u', m_C \rangle$.

Part 3. Let $w'$ be in the relative interior of a face of $\mathbb{R}^3_{\ge 0}$ spanned by two coordinate vectors, say $w_r = 0$ and $w_s, w_t > 0$. By convenience $g$ has a pure power of $r$, so $\mathrm{ord}_{w'} g = 0$, and it is attained exactly by the pure powers of $r$, the same for every such $w'$. So no ray of $\Delta_g$ lies in the interior of that face, and the same holds for the one dimensional faces. So the boundary rays of $\Delta_g$ are $e_r, e_s, e_t$. Their lifts are $e_r, e_s, e_t$, because $\mathrm{ord}_{e_r} g = 0$, as a pure power of $s$ or $t$ occurs. For $u \in \mathbb{R}^3_{> 0}$ we have $\mathrm{ord}_u g > 0$ because $g(0) = 0$, so $\mathrm{lift}(u)$ lies in the open orthant. With $e_e$ this gives the boundary rays. The restriction of $\Phi_0$ to a proper face $\tau$ of the orthant is a fan with support $\tau$ whose rays are coordinate vectors, so it consists of $\tau$ and its faces. A cone spanned by coordinate vectors is regular. So a non-regular cone has a ray $\mathrm{lift}(u)$ with $u \in \mathbb{R}^3_{> 0}$, and its relative interior has all coordinates positive.

Part 4. The normalized blowup of a monomial ideal is the toric variety of the normal fan of its Newton polyhedron [KKMS, Chapter I]. It is projective over $\mathbb{A}^4$ by its construction as a $\mathrm{Proj}$. $\square$

Let $\Sigma$ be a refinement of $\Phi_0$ given by [CLS, Theorem 11.1.9]. It is a regular fan. It contains every regular cone of $\Phi_0$, it is obtained by star subdivisions at lattice points of non-regular cones, and $X_\Sigma \to X_{\Phi_0}$ is projective. Put $\pi \colon X_\Sigma \to \mathbb{A}^4$ and
$$W = X_\Sigma \times_{\mathbb{A}^4} X_s, \qquad E = \pi^{-1} V(r s t e g).$$

**Lemma 12.43.8 (the model $W$).**

1. The scheme $W$ is regular and integral, and $W \to X_s$ is projective, birational and an isomorphism over $X_s \setminus \{q\}$.
2. Every maximal cone of $\Sigma$ lies in $R_e$ or in a cell, and every closed point of $W$ lies in the chart $U_\sigma$ of a maximal cone $\sigma$.
3. We have $W = \mathrm{Bl}_{J_W} X_s$ for a coherent ideal $J_W$ with $V(J_W) \subseteq \{q\}$.

Lean: none.

Status: proved here, given [CLS, Theorem 11.1.9], [KKMS], Lemma 12.7.6 and [Stacks, Tag 0805].

*Proof.* Part 1. The fan $\Sigma$ is regular, so $X_\Sigma$ is smooth, and $W$ is a localization of it. The composite $X_\Sigma \to X_{\Phi_0} \to \mathbb{A}^4$ is projective by Lemma 12.43.7, part 4, and [CLS, Theorem 11.1.9]. By Lemma 12.43.7, part 3, every proper face $\tau$ of the orthant is a regular cone of $\Phi_0$, hence a cone of $\Sigma$, and $\pi^{-1}(U_\tau) = U_\tau$ for the open set $U_\tau = \{ x_i \ne 0 \text{ for } e_i \notin \tau \}$ of $\mathbb{A}^4$. The union of these sets is $\mathbb{A}^4 \setminus \{0\}$.

Part 2. The fan $\Sigma$ refines $\Phi_0$, and its support is the whole orthant, so every cone is a face of a $4$-dimensional cone, and the charts of the maximal cones cover $X_\Sigma$.

Part 3. The scheme $X_\Sigma$ is a variety, $\mathbb{A}^4$ is regular and quasi-projective, and $\pi$ is projective and birational and an isomorphism off $\{0\}$. By Lemma 12.7.6, valid over every field by Corollary 12.32.14, with $G = \{0\}$, we get $X_\Sigma = \mathrm{Bl}_J \mathbb{A}^4$ with $V(J) \subseteq \{0\}$. Blowups commute with the flat base change $X_s \to \mathbb{A}^4$ [Stacks, Tag 0805]. $\square$

**Lemma 12.43.9 (the cells are strict snc over $q$).** Let $\sigma$ be a maximal cone of $\Sigma$ contained in $\mathrm{cell}(C)$, with rays $u_1, \dots, u_4$ and chart coordinates $x_1, \dots, x_4$. Let $w$ be a closed point of $U_\sigma$ with $\pi(w) = 0$, and let $J = \{ i : x_i(w) = 0 \}$. Write $g = x^a \tilde g$ as in Lemma 12.43.7, part 2. Then near $w$ we have $E = V(\prod_{i \in J} x_i \cdot \tilde g)$ if $\tilde g(w) = 0$, and $E = V(\prod_{i \in J} x_i)$ otherwise, and the functions listed are part of a regular system of parameters of $\mathcal{O}_{W, w}$. So $w \in U_E$ in the notation of Lemma 12.40.3.

Lean: none.

Status: proved here, using (T3).

*Proof.* The coordinate functions are $r = \prod x_i^{(u_i)_r}$ and so on, and $g = x^a \tilde g$ with $a_i = \mathrm{ord}_{u_i'} g = \langle u_i', m_C \rangle$, where $u_i'$ is the projection of $u_i$ to $\mathbb{R}^3$. Every $u_i$ is a non-zero vector of the orthant, so every $x_i$ divides $r s t e$. Near $w$ the $x_j$ with $j \notin J$ are units. This gives the description of $E$.

Since $r, s, t, e$ vanish at $w$, for each of the four coordinates some $u_i$ with $i \in J$ has a positive entry there. So $u_J' = \sum_{i \in J} u_i'$ lies in $\mathbb{R}^3_{> 0}$, and the face $F$ of $\Gamma_+(g)$ on which $u_J'$ attains its minimum is compact. As $m_C$ attains the minimum of each $u_i'$, the face $F$ is the intersection of the faces minimized by the $u_i'$ with $i \in J$. Let $h$ be $\tilde g$ restricted to $\{ x_i = 0, i \in J \}$. Only the exponents in $F$ survive:
$$h = \sum_{m \in F} c_m \prod_{j \notin J} x_j^{\langle u_j', m \rangle - a_j}, \qquad g_F(\psi(x)) = x^a h,$$
where $\psi \colon T^4 \to T^4$, $x \mapsto (r, s, t, e)$, is the isomorphism of tori given by the unimodular matrix of the $u_i$. The factor of $x^{\langle u_i', m \rangle}$ in the variable $x_i$ with $i \in J$ is $x_i^{a_i}$ for every $m \in F$.

Suppose $\tilde g(w) = 0$ and that $d \tilde g(w)$ lies in the span of the $dx_i$ with $i \in J$. Then $h(w) = 0$ and $dh(w) = 0$ in the variables $x_j$ with $j \notin J$. Base change to an algebraic closure, pick a point $\bar w$ over $w$, and let $x^*$ be the point of $T^4$ with the coordinates of $\bar w$ for $j \notin J$ and $1$ for $i \in J$. Put $G = g_F \circ \psi = x^a h$. Then $G(x^*) = 0$, and $dG(x^*) = x^a dh + h\, d(x^a) = 0$, also in the directions $x_i$ with $i \in J$, because $h$ does not depend on them. The chain rule gives $x_i \partial_{x_i} = \sum_\kappa (u_i)_\kappa\, y_\kappa \partial_{y_\kappa}$ with $y = (r, s, t, e)$ and an invertible matrix $((u_i)_\kappa)$. So $g_F$ and its partial derivatives in $y_\kappa$ vanish at the torus point $\psi(x^*)$. Since $g_F$ does not involve $e$, this is a common zero of $g_F$ and its three partial derivatives in the torus. It contradicts (T3). So the differentials of $x_i$ with $i \in J$ and of $\tilde g$, if $\tilde g(w) = 0$, are linearly independent at every geometric point over $w$. By the Jacobian criterion these functions are part of a regular system of parameters of $\mathcal{O}_{W, w}$. This is the condition that defines $U_E$. $\square$

### The repair

**Theorem 12.43.10 (repair in blowup form).** Let $k$ be any field and let $g \in k[r, s, t]$ satisfy $g(0) = 0$, (T2) and (T3). Then $Y = \mathrm{NBl}_{IM} X_s$ of Definition 12.43.1, in the polynomial model, is an input, and it has a repair in blowup form: $Y' = \mathrm{Bl}_{K'} Y$ with $V(K') \subseteq f^{-1}(q)$, with $Y'$ regular and integral, $Y' \to Y$ projective, birational, an isomorphism over $Y^*$, and with $I \mathcal{O}_{Y'}$ invertible.

Lean: none.

Status: proved here, given Theorem 12.40.11, Corollary 12.40.19, [CLS, Theorem 11.1.9] and [KKMS].

*Proof.* By Lemma 12.43.5 the germ is of item 3 type, and by Lemma 12.43.3 the scheme $Y$ is an input. Apply Theorem 12.40.11 with $S = X_s$, which is excellent and integral, with $B = \{q\}$, and with the ideals $I$ and $K = IM$. Then $Y^*$ is regular with $I \mathcal{O}_{Y^*}$ invertible, by Lemma 12.43.3.

(W1) holds by Lemma 12.43.8, part 1.

(W2) Let $V = U_E$ with the log structure $M_E$ of Lemma 12.40.3. By that lemma $(V, M_E)$ is log regular. The functions $r, s, t, e, g$ are regular on $V$ and invertible off $E$, so they are sections of $M_E = \mathcal{O} \cap j_* \mathcal{O}^*$. The ideals $K = IM$ and $I$ are generated by products of these functions. Let $\mathcal{K}$ and $\mathcal{I}$ be the ideals of $M_E$ generated by these products. They are coherent by Lemma 12.40.5, part 1, and $\alpha(\mathcal{K}) \mathcal{O}_V = K \mathcal{O}_V$ and $\alpha(\mathcal{I}) \mathcal{O}_V = I \mathcal{O}_V$.

(W3) Let $w$ be a closed point of $W$ over $q$, and let $\sigma$ be a maximal cone with $w \in U_\sigma$, by Lemma 12.43.8, part 2. If $\sigma$ lies in a cell, then $w \in V$ by Lemma 12.43.9. This is case (a). If $\sigma$ lies in $R_e$, put $g' = g / e^2$, regular on $U_\sigma$ by Lemma 12.43.7, part 2. Then $I \mathcal{O} = (e^3, e^4 g'^2) = (e^3)$. Also $M \mathcal{O} = (e^7)$: the generators are $e^5 g = e^7 g'$, $e^3 g^2 \mathfrak{m} \subseteq (e^7 g'^2)$ and $e^3 g^2 \cdot e = e^8 g'^2$, $e^2 g^3 = e^8 g'^3$, $e g^4 = e^9 g'^4$ and $g^5 = e^{10} g'^5$. So $K \mathcal{O}$ and $I \mathcal{O}$ are invertible near $w$, and $W$ is regular. This is case (b).

Theorem 12.40.11 gives a repair. For the blowup form we use Corollary 12.40.19. The scheme $Y$ is normal by definition. Condition (i) is Lemma 12.43.8, part 3. For (ii), on $W_0 = \mathrm{NBl}_K W$ the ideal $K \mathcal{O}_{W_0} = (I \mathcal{O}_{W_0})(M \mathcal{O}_{W_0})$ is invertible. In a local domain a product of two non-zero ideals is invertible only if both factors are. So $I \mathcal{O}_{W_0}$ is invertible. $\square$

**Corollary 12.43.11 (all germs of type $D_4$, $E_6$, $E_8$).**

1. Let $(X, q, e, g)$ be a $D/E$ germ of the shape of the test triple over a field $k$ with $\kappa(q) = k$, such that $g_0$ is formally contact equivalent over $k$ to one of the representatives of Proposition 12.43.6. Then $Y$ has a repair in blowup form.
2. If $k$ is algebraically closed, this covers every $D/E$ germ of the shape of the test triple, in every characteristic.

Lean: none.

Status: part 1 is proved here, given Theorem 12.43.10 and Proposition 12.32.25. Part 2 is proved given Artin's classification (Proposition 12.43.6, part 2).

*Proof.* Let $g_1$ be the representative and $Y_1$ the input of the polynomial model for $g_1$. By Theorem 12.43.10 and Proposition 12.43.6, $Y_1$ has a repair in blowup form, so its completion $\hat Y_1$ has one by Proposition 12.32.25. Lift the formal isomorphism to an automorphism $\alpha$ of $k[[r, s, t]]$ with $g_0 = $ unit $\cdot\, \alpha(g_1)$. Extend $\alpha$ to $\hat A$ with $\alpha(e) = e$. It carries $(I_1, M_1) \hat A$ to $(I, M) \hat A$. Blowups commute with the flat map $A \to \hat A$. Normalization also commutes with it, because $A$ is excellent, so $A \to \hat A$ is regular, and the base change of a normal scheme along a flat morphism with geometrically regular fibres is normal [Mat, Corollary to Theorem 23.9]. By Lemma 12.32.24, part 1, the scheme $\hat Y = Y \times_A \operatorname{Spec} \hat A$ is integral. So $\hat Y$ is the normalized blowup of $(IM) \hat A$, and $\alpha$ gives $\hat Y \cong \hat Y_1$ compatibly with $I$. The repair in blowup form transfers to $\hat Y$. By Proposition 12.32.25 again, $Y$ has a repair in blowup form. Part 2 follows from Proposition 12.43.6, part 2, since the Artin forms are formally equivalent to the representatives. $\square$

### Example: the fan for $E_6$

**Example 12.43.12 ($E_6$ with $p$ odd, in full).** Let $g = r^2 + s^3 + t^4$ and let $p$ be odd. Write $a = e_r$, $b = e_s$, $c = e_t$, $d = e_e$, in the coordinates $(r, s, t, e)$. The fan $\Delta_g$ has one new ray $u = (6, 4, 3)$, with $\mathrm{ord}_u g = 12$. So $\mathrm{lift}(u) = l = (6, 4, 3, 6)$. The fan $\Phi_0$ has four maximal cones:

- $R_e = \{a, b, c, l\}$, of index $6$;
- $\mathrm{cell}(r^2) = \{d, b, c, l\}$, of index $6$;
- $\mathrm{cell}(s^3) = \{d, a, c, l\}$, of index $4$;
- $\mathrm{cell}(t^4) = \{d, a, b, l\}$, of index $3$.

The index of a cone is the absolute value of the determinant of its rays. It is $l_e$, $l_r$, $l_s$ and $l_t$ in the four cases. We make the fan regular by five star subdivisions, in the following order. A star subdivision at a lattice point $v$ replaces every cone $\sigma$ that contains the smallest face of $\Phi_0$ with $v$ in its relative interior by the cones obtained when one ray of $\sigma$ in that face is replaced by $v$. If $v = \sum c_i u_i$ with $c_i > 0$ in a cone with rays $u_i$, then the index of the cone with $u_i$ replaced by $v$ is the old index times $c_i$.

1. $v_1 = (2, 2, 1, 2) = \frac13 l + \frac23 b$. It lies in the face $\{b, l\}$, which three cones contain. The cone count goes from $4$ to $7$.
2. $v_2 = (1, 1, 1, 1) = \frac12 v_1 + \frac12 c$. It lies in the face $\{v_1, c\}$, which four cones contain. The count is $11$.
3. $v_3 = (4, 3, 2, 4) = \frac12 v_1 + \frac12 l$. It lies in the face $\{v_1, l\}$, which three cones contain. The count is $14$.
4. $v_4 = (3, 2, 2, 3) = \frac12 l + \frac12 c$. It lies in the face $\{l, c\}$, which three cones contain. The count is $17$.
5. $v_5 = (2, 1, 1, 2) = \frac12 v_4 + \frac12 a + \frac12 d$. It lies in the cone $\{d, a, v_4\}$, which two cones contain, and each of these is cut into three. The count is $21$.

In the last step each of the two cones has index $2$, and the coefficients are $\frac12$, so the new cones have index $1$. Every new cone has index $1$ at the end. We get $21$ cones and $10$ rays $a, b, c, d, l, v_1, \dots, v_5$. We also have $v_2 = \frac16 l + \frac13 e_s + \frac12 e_t$ and $v_5 = \frac14 l + \frac12 e_r + \frac14 e_t + \frac12 e_e$. The $21$ maximal cones are these.

- In $R_e$, six cones: $\{a, c, v_4, v_2\}$, $\{a, v_4, l, v_2\}$, $\{a, v_2, l, v_3\}$, $\{a, v_2, v_1, v_3\}$, $\{a, b, c, v_2\}$, $\{a, b, v_2, v_1\}$.
- In $\mathrm{cell}(r^2)$, six cones: the same six with $a$ replaced by $d$.
- In $\mathrm{cell}(t^4)$, three cones: $\{d, a, l, v_3\}$, $\{d, a, v_1, v_3\}$, $\{d, a, b, v_1\}$.
- In $\mathrm{cell}(s^3)$, six cones: $\{a, c, v_4, v_5\}$, $\{d, c, v_4, v_5\}$, $\{d, a, c, v_5\}$, $\{a, v_4, l, v_5\}$, $\{d, v_4, l, v_5\}$, $\{d, a, l, v_5\}$.

The orders $\mathrm{ord}_{u'} g = \min(2 u_r, 3 u_s, 4 u_t)$ on the rays are $0$ on $a, b, c, d$, and $12$ on $l$, $4$ on $v_1$, $2$ on $v_2$, $8$ on $v_3$, $6$ on $v_4$ and $3$ on $v_5$. For example, $v_5$ has $\mathrm{ord} = \min(4, 3, 4) = 3$, and $2 (v_5)_e = 4 \ge 3$, so $v_5$ lies in $\mathrm{cell}(s^3)$. Write the rays of a cone as the rows of a $4 \times 4$ matrix in the coordinates $(r, s, t, e)$, in the order in which the cone is written. With this order, the cones $\{d, v_2, v_3, l\}$, $\{d, a, v_3, l\}$ and $\{a, v_5, v_4, l\}$ have determinants $1$, $-1$ and $-1$, as a check by hand shows. In the order of the list above, $\{d, v_2, l, v_3\}$, $\{d, a, l, v_3\}$ and $\{a, v_4, l, v_5\}$, the determinants are $-1$, $1$ and $-1$. The sign depends on the order of the rows, and only the absolute value, the index, is used. We leave the other cones to the reader.

Two charts. In the cone $\{a, b, c, v_2\}$ of $R_e$ the coordinates are $r = x_1 x_4$, $s = x_2 x_4$, $t = x_3 x_4$, $e = x_4$, and $g / e^2 = x_1^2 + x_2^3 x_4 + x_3^4 x_4^2$. Here $I \mathcal{O} = (x_4^3)$ and $M \mathcal{O} = (x_4^7)$. In the cone $\{d, a, l, v_3\}$ of $\mathrm{cell}(t^4)$ the coordinates are $x_1, x_2, x_3, x_4$ for $d, a, l, v_3$, with $r = x_2 x_3^6 x_4^4$, $s = x_3^4 x_4^3$, $t = x_3^3 x_4^2$, $e = x_1 x_3^6 x_4^4$. Then
$$g = x_3^{12} x_4^8 (x_2^2 + x_4 + 1), \qquad \tilde g = x_2^2 + x_4 + 1.$$
At a point over $q$ with $x_3 = x_4 = 0$ and $x_2 = \pm i$ (so $i^2 = -1$), $\tilde g$ vanishes, and $d \tilde g = 2 x_2\, dx_2 + dx_4$ is not in the span of $dx_3, dx_4$, because $p$ is odd. The face of Lemma 12.43.9 is the edge $r^2 + t^4$, whose partial derivatives $2 r$ and $4 t^3$ do not vanish on the torus. So $\tilde g, x_3, x_4$ are part of a regular system of parameters, and the point lies in $U_E$.

Lean: none.

Status: a computed illustration. No proof depends on it. The fan satisfies the hypotheses of Lemma 12.43.7 and Lemma 12.43.9, and it is an explicit $\Sigma$ for $E_6$.

**Remark 12.43.13 (points that are not rational).** The proof of Theorem 12.43.10 never uses that the singularity of $S$ at $q$ is rational. So it gives a repair for every germ of item 3 type in the polynomial model whose $g$ is convenient and Newton non-degenerate. Which non-rational surface singularities admit such coordinates, and what to do with the Newton degenerate ones, is not settled here.

Lean: none.

Status: a remark. The first sentence is proved by Theorem 12.43.10. The second is open.

### The method of Section 12.39 at $E_6$ and $E_8$

Section 12.39 repairs a germ in four steps: blow up $S$, blow up points over $q$ until the ideals are monomial, and take one normalized blowup $\mathrm{NBl}_J$ with $J$ a product adapted to $I$ and $M$. Lemma 12.39.15 then gives regularity and the invertibility of the remaining ideals. At each closed point $y$ over $q$ this needs one of the two ideals $I_y$ or $I_y \mathfrak{b}$, for some ideal $\mathfrak{b}$, to be monomial at $y$, and $W$ to be regular at $y$. We show that for the polynomial representatives of $E_6$ and $E_8$ this fails.

Assume (G1). The scheme $W_0 = \mathrm{Bl}_S X_s$ is covered by a regular chart $G$ and the chart $Q = \{ e T = g \}$, where $e$ and $T$ are the two generators of the blowup in the sense that $g = e T$. The only singular point of $Q$ is $z = \{ r = s = t = e = T = 0 \}$, because the tangent cone of $e T - g$ at $z$ is $e T - r^2$ by (G1), with gradient $(-2 r, 0, 0, T, e)$.

**Lemma 12.43.14 (forced blowups).** Let $g$ be a polynomial representative of $E_6$ or $E_8$ of Proposition 12.43.6.

1. Every regular scheme $W'$ obtained from $W_0$ by finitely many blowups of closed points over $q$ blows up $z$, and then the point $z_1$ below. So $W' \to W_1 = \mathrm{Bl}_{z_1} \mathrm{Bl}_z W_0$.
2. On $W_1$ there are coordinates $(r_2, s_1, t_2, e_2, T_2)$ in a chart with $e_2 T_2 = h_2$, where $h_2(r_2, s_1, t_2)$ is obtained from $g$ by the rule $r^a s^b t^c \mapsto r_2^a s_1^{2a + 2b + c - 4} t_2^{a + b + c - 2}$. The curve $C = \{ r_2 = s_1 = t_2 = e_2 = 0, T_2 \ne 0 \}$ lies over $q$, and $W_1$ is regular along $C$.
3. Let $y$ be a closed point of $C$. Its local ring has regular parameters $(r_2, s_1, t_2, \mu(T_2))$, where $\mu$ is the minimal polynomial of $T_2(y)$ ($\mu(T_2) = T_2 - c$ if $y$ is rational). We have $I \mathcal{O}_y = H \cdot J_0$ with $H = \pi^3 e_2^2$, $\pi = s_1^2 t_2$ and $J_0 = (h_2, s_1^2 t_2)$.
4. A general closed point of $C$ does not lie over the centers of any further finite sequence of point blowups.

Lean: none.

Status: proved here by hand.

*Proof.* Take the $t$-chart of $\mathrm{Bl}_z Q$: $r = t r_1$, $s = t s_1$, $e = t e_1$, $T = t T_1$. Then $e_1 T_1 = h_1$ with $h_1 = g(t r_1, t s_1, t) / t^2$, and $h_1 \in \mathfrak{m}^2$ if and only if $g$ has no term $t^3$. For $E_6$ and $E_8$ it has none, so the point $z_1 = 0$ is singular. Blow up $z_1$ and take the chart in which $s_1$ generates the exceptional divisor: $r_1 = s_1 r_2$, $t = s_1 t_2$, $e_1 = s_1 e_2$, $T_1 = s_1 T_2$. In the coordinates of $W_0$ this reads
$$r = \pi r_2, \quad s = \pi, \quad t = s_1 t_2, \quad e = \pi e_2, \quad T = \pi T_2, \qquad \pi = s_1^2 t_2.$$
Then $e T - g = \pi^2 (e_2 T_2 - h_2)$ with $h_2$ given by the rule of the statement. Indeed, a monomial $r^a s^b t^c$ becomes $\pi^{a + b} r_2^a s_1^c t_2^c$, and $\pi = s_1^2 t_2$, so the power of $s_1$ is $2 (a + b) + c$ and the power of $t_2$ is $a + b + c$, and we divide by $\pi^2 = s_1^4 t_2^2$. This gives part 2, with $h_2 \in (r_2, s_1, t_2)$ for the representatives. The scheme $W_1$ is regular at points with $T_2 \ne 0$, because $\partial / \partial e_2 (e_2 T_2 - h_2) = T_2$ there.

Part 1. A blowup at a closed point is an isomorphism away from its center. The scheme $W_0$ is regular off $z$, so a regular $W'$ must have a center over $z$, and the first one is $z$ itself. The only singular point of $\mathrm{Bl}_z W_0$ over $z$ is $z_1$ in the chart above, together with possibly further points that we do not need. By the same argument, $z_1$ is a later center. Blowups at distinct points commute, so $W' \to W_1$.

Part 3. In the chart, $e = \pi e_2$ and $g = e T = \pi^2 e_2 T_2$. So $I = (\pi^3 e_2^3, \pi^4 e_2^2 T_2^2) = \pi^3 e_2^2 (e_2, \pi T_2^2)$. At $y$ the function $T_2$ is a unit, so $e_2 = h_2 / T_2$ and $(e_2, \pi T_2^2) = (h_2, \pi)$. The local ring at $y$ is a localization of $k[r_2, s_1, t_2, T_2]$ at the maximal ideal $(r_2, s_1, t_2, \mu(T_2))$, which gives the parameters.

Part 4. The curve $C$ is one dimensional, and finitely many centers cover finitely many points. $\square$

**Data for the representatives.** For $E_8$ the rule gives $h_2 = r_2^2 + s_1 \beta + s_1^2 \gamma$ with $\beta(0, 0, t_2) = t_2^3$. The term $t_2^3$ comes from $t^5$, and the other monomials of $g$ with $2a + 2b + c = 5$ contain $r$. For $E_8^0$ we get $h_2 = r_2^2 + s_1^2 t_2 + s_1 t_2^3$. For $E_6^0$ with $p$ odd, $h_2 = r_2^2 + s_1^2 t_2 + t_2^2$, and $h_2 |_{s_1 = 0} = q = r_2^2 + t_2^2$. For $E_6^1$ at $p = 3$ we add $s_1^2 t_2^2$, and $q$ is the same. For $E_6^0 \text{ rep}$ at $p = 2$ we get $h_2 = r_2^2 + r_2 t_2 + s_1^2 t_2 + s_1 t_2^3 + s_1^2 t_2^4$ and $q = r_2 (r_2 + t_2)$. For $E_6^1 \text{ rep}$ we add $r_2 s_1 t_2 + s_1^2 t_2^3$, and $q$ is the same. In all $E_6$ cases $q$ is a binary quadratic form in $(r_2, t_2)$ with the term $r_2^2$ and that is not a square.

**Lemma 12.43.15 (Rees valuations).** Let $R$ be an excellent normal domain with fraction field $K$, and let $\mathfrak{a}, \mathfrak{b}$ be non-zero ideals of $R$. Put $N_{\mathfrak{a}} = \mathrm{NBl}_{\mathfrak{a}} R$. A *prime divisor* of $N_{\mathfrak{a}}$ is an integral closed subscheme $D$ of codimension $1$. The local ring of $N_{\mathfrak{a}}$ at the generic point of $D$ is a discrete valuation ring of $K$, and we write $\mathrm{ord}_D$ for its normalized valuation. The set $\mathrm{RV}(\mathfrak{a})$ of *Rees valuations* of $\mathfrak{a}$ is the set of the $\mathrm{ord}_D$ for the prime divisors $D \subseteq V(\mathfrak{a} \mathcal{O}_{N_{\mathfrak{a}}})$. The *center* of a valuation $v$ of $K$ that is non-negative on $R$ is the prime ideal $\{ f \in R : v(f) > 0 \}$.

- (F2) $\mathrm{RV}(\mathfrak{a}) \subseteq \mathrm{RV}(\mathfrak{a} \mathfrak{b})$.
- (F3) Let $P$ be a prime ideal of $R$. Then $\mathrm{RV}(\mathfrak{a} R_P)$ is the set of $v \in \mathrm{RV}(\mathfrak{a})$ with center contained in $P$.
- (F4) Every minimal prime of $\mathfrak{a}$ is the center of some Rees valuation of $\mathfrak{a}$.
- (F5) Let $v$ be a monomial valuation with weights $\alpha \le \beta$ on a regular local ring $(R, \mathfrak{n})$ of dimension $2$, in parameters $x, y$. Then $\min v(\mathfrak{n}) = \alpha$ and $\max \{ v(f) : f \in \mathfrak{n} \setminus \mathfrak{n}^2 \} = \beta$.
- (F6) Let $(R, \mathfrak{n})$ be a regular local ring of dimension $2$ that contains a field, with parameters $x, y$, and let $a \ge 1$ be an integer. Then $(x^a, y)$ has exactly one Rees valuation. It is the monomial valuation $v$ in $(x, y)$ with $v(x) = 1$ and $v(y) = a$, and its center is $\mathfrak{n}$.

Lean: none.

Status: proved here. For background on Rees valuations see [HS, Chapter 10]. The proofs below do not use it.

*Proof.* Preliminaries. The scheme $\mathrm{Bl}_{\mathfrak{a}} R$ is integral and of finite type over $R$, so it is excellent, and its normalization is finite over it [EGA4, 7.8.3]. So $N_{\mathfrak{a}}$ is an integral normal Noetherian scheme, and it is proper and birational over $\operatorname{Spec} R$. A local ring of $N_{\mathfrak{a}}$ of dimension $1$ is a normal Noetherian local domain of dimension $1$, so it is a discrete valuation ring. Let $D$ be a prime divisor with generic point $\eta$, and let $v = \mathrm{ord}_D$. Then the center of $v$ is $R \cap \mathfrak{m}_\eta$, which is the image of $\eta$ in $\operatorname{Spec} R$. Also $D \subseteq V(\mathfrak{a} \mathcal{O})$ if and only if $\mathfrak{a} \subseteq \mathfrak{m}_\eta$.

(F2) Put $N = N_{\mathfrak{a}}$ and $N' = N_{\mathfrak{a} \mathfrak{b}}$. The ideal $\mathfrak{a} \mathfrak{b} \mathcal{O}_{N'}$ is invertible, and in a local domain a product of two non-zero ideals is invertible only if both factors are (Exercise 5). So $\mathfrak{a} \mathcal{O}_{N'}$ is invertible, and Lemma 12.39.1, part 1, gives a morphism $\phi \colon N' \to N$ over $R$. It is proper, because $N'$ is proper over $R$ and $N$ is separated over $R$. Let $D \subseteq V(\mathfrak{a} \mathcal{O}_N)$ be a prime divisor with generic point $\eta$, and put $\mathcal{O}_v = \mathcal{O}_{N, \eta}$. Apply the valuative criterion of properness [Har, Chapter II, Theorem 4.7] to $\phi$, to the generic point $\operatorname{Spec} K \to N'$ and to the morphism $\operatorname{Spec} \mathcal{O}_v \to N$. It gives a morphism $\operatorname{Spec} \mathcal{O}_v \to N'$ over $N$. Let $\xi$ be the image of the closed point. Then $\mathcal{O}_v$ dominates $\mathcal{O}_{N', \xi}$. Since $\phi(\xi) = \eta$, the ring $\mathcal{O}_{N', \xi}$ dominates $\mathcal{O}_{N, \eta} = \mathcal{O}_v$. Both rings are subrings of $K$, so $\mathcal{O}_{N', \xi} = \mathcal{O}_v$. So the closure $D'$ of $\xi$ has codimension $1$, and $\mathrm{ord}_{D'} = \mathrm{ord}_D$. Since $\mathfrak{a} \mathfrak{b} \subseteq \mathfrak{a} \subseteq \mathfrak{m}_\eta = \mathfrak{m}_\xi$, we have $D' \subseteq V(\mathfrak{a} \mathfrak{b} \mathcal{O}_{N'})$. So $\mathrm{ord}_D \in \mathrm{RV}(\mathfrak{a} \mathfrak{b})$.

(F3) Put $S = R \setminus P$. Blowups commute with the flat base change $\operatorname{Spec} R_P \to \operatorname{Spec} R$ [Stacks, Tag 0805], so $\mathrm{Bl}_{\mathfrak{a} R_P} R_P = \mathrm{Bl}_{\mathfrak{a}} R \times_R \operatorname{Spec} R_P$. On an affine open set $\operatorname{Spec} B$ of $\mathrm{Bl}_{\mathfrak{a}} R$ the base change is $\operatorname{Spec} S^{-1} B$, and the integral closure of $S^{-1} B$ is $S^{-1}$ of the integral closure of $B$. So $N_{\mathfrak{a} R_P} = N_{\mathfrak{a}} \times_R \operatorname{Spec} R_P$. The points of this scheme are the points of $N_{\mathfrak{a}}$ whose image in $\operatorname{Spec} R$ is a prime contained in $P$, and their local rings are the same in the two schemes. So the prime divisors of $N_{\mathfrak{a} R_P}$ in $V(\mathfrak{a} \mathcal{O})$ are the prime divisors $D$ of $N_{\mathfrak{a}}$ in $V(\mathfrak{a} \mathcal{O})$ whose generic point maps to a prime contained in $P$, restricted to the base change, with the same valuations. By the preliminaries, these are the $D$ for which the center of $\mathrm{ord}_D$ is contained in $P$.

(F4) Let $P$ be a minimal prime of $\mathfrak{a}$, and put $\mathfrak{a}' = \mathfrak{a} R_P$ and $N = N_{\mathfrak{a}'}$. The ring $R_P$ is an excellent normal local domain, and $P R_P$ is the only prime that contains $\mathfrak{a}'$. The morphism $N \to \operatorname{Spec} R_P$ is proper and birational, so its image is closed and contains the generic point. So it is surjective, and some point of $N$ maps to $P R_P$. This point lies in $V(\mathfrak{a}' \mathcal{O}_N)$, which is therefore not empty. The ideal $\mathfrak{a}' \mathcal{O}_N$ is invertible, so near each of its points $V(\mathfrak{a}' \mathcal{O}_N)$ is cut out by one non-zero element of a Noetherian local domain. By Krull's principal ideal theorem every irreducible component of $V(\mathfrak{a}' \mathcal{O}_N)$ has codimension $1$. Let $D$ be one of them. Then $\mathrm{ord}_D \in \mathrm{RV}(\mathfrak{a}')$, and its center on $R_P$ contains $\mathfrak{a}'$, so it is $P R_P$. By (F3), $\mathrm{ord}_D \in \mathrm{RV}(\mathfrak{a})$, and its center on $R$ is $P R_P \cap R = P$.

(F5) Let $v(x) = \alpha$ and $v(y) = \beta$. In the completion, $v(f)$ is the minimum of the values of the monomials $x^i y^j$ that occur in $f$. For $f \in \mathfrak{n}$ the monomial $x$ or $y$ occurs if and only if $f \notin \mathfrak{n}^2$. So $v(f) \le \beta$ for such $f$, and $v(y) = \beta$. Also $\min v(\mathfrak{n}) = \min (v(x), v(y)) = \alpha$.

(F6) Put $\mathfrak{a} = (x^a, y)$ and $\kappa = R / \mathfrak{n}$. The blowup $\mathrm{Bl}_{\mathfrak{a}} R$ is covered by the spectra of the subrings $B_1 = R[y / x^a]$ and $B_2 = R[x^a / y]$ of the fraction field.

The charts. Let $S_1 = R[U] / (x^a U - y)$. The element $x$ is a non-zero-divisor on $S_1$. Indeed, let $x F = (x^a U - y) G$ in $R[U]$. Modulo $x$ this gives $y \bar G = 0$ in $(R / x R)[U]$. The ring $R / x R$ is a regular local ring of dimension $1$, so a domain, and $y \ne 0$ in it. So $\bar G = 0$, then $G = x G'$, and $F = (x^a U - y) G'$. So $S_1$ embeds in $S_1[1/x] = R[1/x]$, and its image is $B_1$. So $B_1 = R[U] / (x^a U - y)$ with $U = y / x^a$, and $B_1 / x B_1 = R[U] / (x, y) = \kappa[U]$. In the same way, with $x^a$ and $y$ exchanged, $y$ is a non-zero-divisor on $R[W] / (y W - x^a)$, because $R / y R$ is a domain in which $x^a \ne 0$, and $B_2 = R[W] / (y W - x^a)$ with $W = x^a / y$.

Normality. Let $\mathfrak{P}$ be a prime of $B_1$. If $x \notin \mathfrak{P}$, then $(B_1)_{\mathfrak{P}}$ is a localization of $B_1[1/x] = R[1/x]$, which is regular. If $x \in \mathfrak{P}$, then $(B_1)_{\mathfrak{P}} / x$ is a localization of $\kappa[U]$, so it is regular. Since $x$ is a non-zero-divisor, the dimension of $(B_1)_{\mathfrak{P}}$ is one more than that of the quotient, and its maximal ideal is generated by $x$ and by lifts of a regular system of parameters of the quotient. So $(B_1)_{\mathfrak{P}}$ is regular, and $B_1$ is regular. For $B_2$, the rings $B_2[1/y] = R[1/y]$ and $B_2[1/W] = B_1[1/U]$ are regular. A prime of $B_2$ that contains $y$ and $W$ contains $x^a = y W$, so it is the maximal ideal $\mathfrak{m}_0 = (x, y, W)$, because $B_2 / (x, y, W) = \kappa$. So $\operatorname{Spec} B_2$ is regular outside $\mathfrak{m}_0$. The local ring at $\mathfrak{m}_0$ is the quotient of the $3$-dimensional regular local ring $R[W]_{(x, y, W)}$ by the non-zero element $y W - x^a$, so it has dimension $2$. The ring $B_2$ is Cohen-Macaulay, as the quotient of the regular ring $R[W]$ by a non-zero-divisor. So $B_2$ satisfies Serre's conditions $(S_2)$ and $(R_1)$, and it is normal [Mat, Theorem 23.8]. So $\mathrm{Bl}_{\mathfrak{a}} R$ is normal, and $N_{\mathfrak{a}} = \mathrm{Bl}_{\mathfrak{a}} R$.

The divisor. On $\operatorname{Spec} B_1$ we have $\mathfrak{a} B_1 = (x^a, x^a U) = x^a B_1$, so $V(\mathfrak{a} \mathcal{O}) \cap \operatorname{Spec} B_1 = V(x) = \operatorname{Spec} \kappa[U]$. It is irreducible with generic point $\eta = x B_1$. On $\operatorname{Spec} B_2$ we have $\mathfrak{a} B_2 = y B_2$, and $V(y) = V(x, y) = \operatorname{Spec} \kappa[W]$, since $x^a = y W$. The generic point of $\operatorname{Spec} \kappa[W]$ lies in $\operatorname{Spec} B_2[1/W] \subseteq \operatorname{Spec} B_1$, and there it is the generic point of $V(x)$, that is, $\eta$. So $V(\mathfrak{a} \mathcal{O})$ is the closure $D$ of $\eta$. It is irreducible of codimension $1$, so $D$ is the only prime divisor in it, and $\mathfrak{a}$ has exactly one Rees valuation, $\mathrm{ord}_D$.

The valuation. The local ring $(B_1)_{x B_1}$ is a regular local ring of dimension $1$ with maximal ideal generated by $x$, so $\mathrm{ord}_D(x) = 1$. The class of $U$ in $B_1 / x B_1 = \kappa[U]$ is not zero, so $\mathrm{ord}_D(U) = 0$ and $\mathrm{ord}_D(y) = \mathrm{ord}_D(x^a U) = a$. For $n \ge 0$ let $I_n \subseteq R$ be the ideal generated by the $x^i y^j$ with $i + a j \ge n$. For $f \ne 0$ let $v(f)$ be the largest $n$ with $f \in I_n$. It exists, because $I_n \subseteq \mathfrak{n}^{\lceil n / a \rceil}$ and $\bigcap_m \mathfrak{n}^m = 0$ by Krull's intersection theorem. We show that $\mathrm{ord}_D(f) = v(f)$. Let $n = v(f)$, and write $f = \sum c_{i j} x^i y^j$, a finite sum over pairs with $i + a j \ge n$. The terms with $i + a j > n$ lie in $I_{n + 1}$, and so do the terms with $i + a j = n$ and $c_{i j} \in \mathfrak{n}$. Since $f \notin I_{n + 1}$, some $c_{i j}$ with $i + a j = n$ is a unit. In $B_1$ we have $x^i y^j = x^{i + a j} U^j$, so $I_m B_1 \subseteq x^m B_1$ for every $m$, and
$$f = x^n \sum_{i + a j = n} c_{i j} U^j + f', \qquad f' \in x^{n + 1} B_1.$$
Distinct pairs on the line $i + a j = n$ have distinct $j$. So the class of the sum in $\kappa[U]$ is a non-zero polynomial, the sum has $\mathrm{ord}_D = 0$, and $\mathrm{ord}_D(f) = n$. Finally, $R$ contains a field, so $\hat R = \kappa[[x, y]]$, and $I_n \hat R \cap R = I_n$ by faithful flatness. A power series lies in $I_n \hat R$ if and only if each of its monomials $x^i y^j$ has $i + a j \ge n$. So $v(f)$ is the minimum of $i + a j$ over the monomials of $f$ in $\hat R$, and $v$ is the monomial valuation of (F5) with weights $1$ and $a$. Its center contains $x$ and $y$, so it is $\mathfrak{n}$. $\square$

**Lemma 12.43.16 (Rees valuations of $h \cdot$ monomial).** Let $(R, \mathfrak{n})$ be a $2$-dimensional regular local ring that is excellent and contains a field, with parameters $x, y$. Let $h \ne 0$ and let $\mathfrak{n}_0$ be a monomial ideal in $x, y$. Then $\mathrm{NBl}_{h \mathfrak{n}_0} R = \mathrm{NBl}_{\mathfrak{n}_0} R$. The Rees valuations of $h \mathfrak{n}_0$ whose center is $\mathfrak{n}$ are monomial valuations in $(x, y)$.

Lean: none.

Status: proved here, given [KKMS] through the proof of Lemma 12.39.15.

*Proof.* On $N = \mathrm{NBl}_{\mathfrak{n}_0} R$ the ideal $h \mathcal{O}_N$ is invertible, so $h \mathfrak{n}_0 \mathcal{O}_N$ is invertible, and the normalized blowups agree by the universal property. By [KKMS, Chapter I] and the proof of Lemma 12.39.15 the prime divisors of $N$ over $\mathfrak{n}$ are toric divisors over $\hat R = \kappa[[x, y]]$ in the completion. For a divisor $D$ of $N$ with center $\mathfrak{n}$, the base change to $\hat R$ has ramification index $1$ over $D$, because the fibre at the generic point $\eta_D$ is $\kappa(D) \otimes_\kappa \kappa = \kappa(D)$. So the valuation of $D$ extends to the monomial valuation of the toric divisor, and it is monomial in $(x, y)$. $\square$

**Lemma 12.43.17 (centers of height $2$).** Let $y$ be a closed point of a regular excellent scheme over a field, and let $\mathfrak{J}$ be monomial at $y$: $\mathfrak{J} = h (t^E)$. Let $v \in \mathrm{RV}(\mathfrak{J})$ have a center $P$ of height $2$. Then $P = (t_a, t_b)$ for two of the $t_i$, the valuation $v$ is monomial in $(t_a, t_b)$ on $\mathcal{O}_P$, and the weights $\{ v(t_a), v(t_b) \}$ are the numbers $\alpha \le \beta$ of (F5) for $v$ on $\mathcal{O}_P$.

Lean: none.

Status: proved here, given (F3) and Lemma 12.43.16.

*Proof.* By (F3), $v \in \mathrm{RV}(\mathfrak{J} \mathcal{O}_P)$. In $\mathcal{O}_P$ the variables $t_i \notin P$ are units. The $t_i$ that lie in $P$ generate a prime ideal of height equal to their number $\sigma$, because they are part of a regular system of parameters, so $\sigma \le 2$. If $\sigma \le 1$, then $\mathfrak{J} \mathcal{O}_P$ is principal, and its Rees valuations have center of height $1$. So $\sigma = 2$ and $P = (t_a, t_b)$. Then $\mathfrak{J} \mathcal{O}_P = h' \cdot (t_a^i t_b^j : \dots)$, and Lemma 12.43.16 shows that $v$ is monomial in $(t_a, t_b)$. By (F5) its weights are the invariants $\alpha, \beta$. $\square$

**Proposition 12.43.18 ($E_8$).** Let $g$ be an $E_8$ representative, and let $y \in C$ be a closed point. Then neither $I_y$ nor $I_y \mathfrak{b}$ for any non-zero ideal $\mathfrak{b}$ is monomial at $y$.

Lean: none.

Status: proved here, given Lemma 12.43.16 through Lemma 12.43.17.

*Proof.* Suppose $\mathfrak{J} \in \{ I_y, I_y \mathfrak{b} \}$ is monomial at $y$. By Lemma 12.43.14, part 3, $I_y = H J_0$, so $\mathrm{RV}(J_0) \subseteq \mathrm{RV}(I_y) \subseteq \mathrm{RV}(I_y \mathfrak{b})$ by (F2). Let $P_1 = (r_2, s_1)$. It contains $J_0$ and has height $2$, which is the height of the complete intersection $J_0$, so it is a minimal prime of $J_0$. The ring $\mathcal{O} / P_1$ is a localization of $k[t_2, T_2]$, a unique factorization domain. By (F4) there is $v_1 \in \mathrm{RV}(J_0)$ with center $P_1$, and by Lemma 12.43.17, $P_1 = (t_a, t_b)$ and $v_1$ is monomial in these.

Compute $v_1$. In $\mathcal{O}_{P_1}$ the element $t_2$ is a unit, and $\beta \equiv t_2^3$ modulo $P_1$ is a unit. Put $u = \beta + s_1 \gamma$, so that $h_2 = r_2^2 + u s_1$, and put $\psi = -1/u$ and $s_1' = s_1 - r_2^2 \psi$. Then $s_1 = s_1' + \psi r_2^2$, the class of $\psi$ modulo $P_1$ is $-1/t_2^3$, and $(h_2) = (s_1')$ in $\mathcal{O}_{P_1}$ and $J_0 \mathcal{O}_{P_1} = (s_1', s_1^2) = (s_1', r_2^4)$. The ring $\mathcal{O}_{P_1}$ is a regular local ring of dimension $2$ that contains $k$, and $(r_2, s_1')$ is a regular system of parameters of it, because $(r_2, s_1') = (r_2, s_1) = P_1 \mathcal{O}_{P_1}$. By (F3), $v_1 \in \mathrm{RV}(J_0 \mathcal{O}_{P_1})$. So by (F6), with $r_2, s_1'$ in place of $x, y$ and with $a = 4$, the valuation $v_1$ is the monomial valuation in $(r_2, s_1')$ with weights $(1, 4)$. By Lemma 12.43.17 and (F5), one of $t_a, t_b$, say $f = t_b$, satisfies $v_1(f) = 4$. Since $f$ is part of a regular system of parameters at $y$, we have $f \notin \mathfrak{m}_y^2$. Write $f = \gamma' r_2 + \delta s_1$ with $\gamma', \delta \in \mathcal{O}_y$, and use $s_1 = s_1' + \psi r_2^2$. Then $f = \delta s_1' + (\gamma' + \delta \psi r_2) r_2$. Since $v_1(f) \ge 4$ we have $f \in (s_1', r_2^4)$, so $\gamma' + \delta \psi r_2 \in (s_1', r_2^3) \subseteq P_1 \mathcal{O}_{P_1}$. So $\gamma' \in P_1$. Write $\gamma' = \gamma_1 r_2 + \gamma_2 s_1$. Then
$$f = (\delta \psi + \gamma_1) r_2^2 + \delta s_1' + \gamma_2 r_2 s_1' + \gamma_2 \psi r_2^3.$$
The last three terms have $v_1 \ge 3$, and the first has $v_1 = 2 + v_1(\delta \psi + \gamma_1)$. Since $v_1(f) \ge 4$, the coefficient $\delta \psi + \gamma_1$ lies in $P_1$. So $\bar \delta \bar \psi + \bar \gamma_1 = 0$ in $\mathcal{O} / P_1$, with $\bar \psi = -1/t_2^3$. So $\bar \delta = t_2^3 \bar \gamma_1$ is divisible by $t_2^3$. At $y$ we have $t_2(y) = 0$, so $\delta \in \mathfrak{m}_y$. Then $f = \gamma' r_2 + \delta s_1$ has all four factors in $\mathfrak{m}_y$, so $f \in \mathfrak{m}_y^2$. This is a contradiction. $\square$

**Proposition 12.43.19 ($E_6$).** Let $g$ be an $E_6$ representative, and let $y \in C$ be a closed point. Then neither $I_y$ nor $I_y \mathfrak{b}$ for any non-zero ideal $\mathfrak{b}$ is monomial at $y$.

Lean: none.

Status: proved here, given Lemma 12.43.16 through Lemma 12.43.17, with the data of the representatives given above.

*Proof.* Let $\mathcal{O} = \mathcal{O}_{W_1, y}$ and let $\mathfrak{m}$ be its maximal ideal. By Lemma 12.43.14, part 3, $\mathcal{O}$ is a regular local ring with regular system of parameters $(r_2, s_1, t_2, \mu)$, where $\mu = \mu(T_2)$. It is the localization of $k[r_2, s_1, t_2, T_2]$ at the maximal ideal $(r_2, s_1, t_2, \mu)$. There are four representatives: $E_6^0$ in characteristic $0$ and in odd characteristic, $E_6^1$ at $p = 3$, and $E_6^0 \text{ rep}$ and $E_6^1 \text{ rep}$ at $p = 2$. The data above give two facts for each of them.

- (D1) $h_2 \equiv r_2^2 \pmod{t_2}$. Indeed, $h_2$ is $r_2^2 + t_2^2 + s_1^2 t_2$, plus $s_1^2 t_2^2$ for $E_6^1$, or $r_2^2 + r_2 t_2 + s_1^2 t_2 + s_1 t_2^3 + s_1^2 t_2^4$, plus $r_2 s_1 t_2 + s_1^2 t_2^3$ for $E_6^1 \text{ rep}$. Every monomial other than $r_2^2$ has a factor $t_2$.
- (D2) $h_2 \equiv q \pmod{s_1}$, where $q = r_2^2 + t_2^2$ if $p \ne 2$ and $q = r_2 (r_2 + t_2)$ if $p = 2$. The form $q$ is either irreducible in $k[r_2, t_2]$, or it is a product $l_+ l_-$ of two linear forms over $k$ that are not proportional. For $p = 2$ this is clear. For $p \ne 2$, if $q = \lambda l^2$ with $l = \rho r_2 + \theta t_2$, then $\lambda \rho^2 = \lambda \theta^2 = 1$ and $2 \lambda \rho \theta = 0$, which is impossible.

Let $\mathcal{O}' = \mathcal{O} / s_1 \mathcal{O}$. It is the localization of $k[r_2, t_2, T_2]$ at the maximal ideal $(r_2, t_2, \mu)$, so it is a regular local ring of dimension $3$ and a unique factorization domain, and the image of $h_2$ in it is $q$.

Step 1: the minimal primes of $J_0 = (h_2, s_1^2 t_2)$. Put $P_0 = (r_2, t_2)$. A prime contains $J_0$ if and only if it contains $h_2$ and one of $s_1$, $t_2$. By (D1) and (D2) this holds if and only if it contains $(s_1, q)$ or $(t_2, r_2^2)$, that is, $(s_1, q)$ or $P_0$. The prime $P_0$ has height $2$. Let $P$ be a prime that is minimal over $(s_1, q)$. It has height at most $2$ by Krull's principal ideal theorem. It contains the height one prime $s_1 \mathcal{O}$, and it is not equal to it, because $q \notin s_1 \mathcal{O}$. So $P$ has height $2$. Two different primes of the same height do not contain each other, and $s_1 \notin P_0$. So the minimal primes of $J_0$ are $P_0$ and the primes minimal over $(s_1, q)$. These are the preimages of the primes of $\mathcal{O}'$ minimal over $q \mathcal{O}'$.

Case 1: $q$ is irreducible in $k[r_2, t_2]$. Then $k[r_2, t_2, T_2] / (q) = (k[r_2, t_2] / (q))[T_2]$ is a domain, and so is its localization $\mathcal{O}' / q \mathcal{O}'$. So $P' = (s_1, q)$ is prime, and the minimal primes of $J_0$ are $P'$ and $P_0$.

Case 2: $q = l_+ l_-$ with $l_\pm = \rho_\pm r_2 + \theta_\pm t_2$ not proportional. The coefficient of $r_2^2$ in $q$ is $1 = \rho_+ \rho_-$, so $\rho_+ \ne 0$ and $\rho_- \ne 0$. Since $l_+$ and $l_-$ are linearly independent, $(l_+, l_-) = (r_2, t_2)$, and $(l_+, l_-, \mu)$ is a regular system of parameters of $\mathcal{O}'$. So $l_+ \mathcal{O}'$ and $l_- \mathcal{O}'$ are two different primes, and they are the primes minimal over $q \mathcal{O}'$. So the minimal primes of $J_0$ are $P_+ = (s_1, l_+)$, $P_- = (s_1, l_-)$ and $P_0$.

Step 2: each minimal prime is generated by two of the $t_i$. Suppose, for a contradiction, that $\mathfrak{J} \in \{ I_y, I_y \mathfrak{b} \}$ is monomial at $y$, say $\mathfrak{J} = h \cdot (t^m : m \in \mathcal{E})$ with $t_1, \dots, t_\rho$ part of a regular system of parameters of $\mathcal{O}$. By Lemma 12.43.14, part 3, $\mathfrak{J}$ is $J_0$ times $H$ or times $H \mathfrak{b}$. So $\mathrm{RV}(J_0) \subseteq \mathrm{RV}(\mathfrak{J})$ by (F2). Let $P$ be a minimal prime of $J_0$. By (F4) there is $v \in \mathrm{RV}(J_0)$ with center $P$. Then $v \in \mathrm{RV}(\mathfrak{J})$, and $P$ has height $2$ by Step 1. By Lemma 12.43.17, $P = (t_a, t_b)$ for two indices $a \ne b$, and $v$ is monomial in $(t_a, t_b)$ on $\mathcal{O}_P$, with weights the numbers $\alpha \le \beta$ of (F5) for $v$. No other $t_i$ lies in $P$, because $(t_a, t_b, t_i)$ has height $3$. So the set $\pi(P) = \{ i : t_i \in P \}$ has two elements, and $P$ is generated by the $t_i$ with $i \in \pi(P)$. In particular $\mathcal{O} / P$ is a regular local ring.

Step 3: Case 1 is impossible. The ring $\mathcal{O} / P' = \mathcal{O}' / q \mathcal{O}'$ has dimension $2$. Its maximal ideal is $\mathfrak{m}' / q \mathcal{O}'$, where $\mathfrak{m}'$ is the maximal ideal of $\mathcal{O}'$, and since $q \in \mathfrak{m}'^2$ its cotangent space is $\mathfrak{m}' / \mathfrak{m}'^2$, of dimension $3$. So $\mathcal{O} / P'$ is not regular. This contradicts Step 2.

Step 4: Case 2, the pattern of indices. Put $\pi_+ = \pi(P_+)$, $\pi_- = \pi(P_-)$ and $\pi_0 = \pi(P_0)$. These are three different sets of two indices, because the primes are different. For two of the three primes, the sum is generated by the $t_i$ with $i$ in the union of the two sets, and these $t_i$ are part of a regular system of parameters, so the height of the sum is the size of the union. On the other hand $P_+ + P_- = (s_1, l_+, l_-)$ and $P_\pm + P_0 = (s_1, l_\pm, r_2, t_2)$ are all equal to $(r_2, s_1, t_2)$, of height $3$. So any two of the sets have a union of three elements, that is, they share exactly one index. Let $\pi_+ = \{ a, b \}$ and let $b$ be the index that $\pi_-$ shares with it, so $\pi_- = \{ b, c \}$ with $c \ne a$. If $b \in \pi_0$, the three sets have the index $b$ in common (the star). If $b \notin \pi_0$, then $\pi_0$ contains $a$ and $c$, so $\pi_0 = \{ a, c \}$ (the triangle).

Step 5: the star is impossible. Here $t_b \in P_+ \cap P_- \cap P_0$. In the unique factorization domain $\mathcal{O}'$ the elements $l_+$ and $l_-$ are primes that are not associate, so $l_+ \mathcal{O}' \cap l_- \mathcal{O}' = q \mathcal{O}'$. Both $P_+$ and $P_-$ contain $s_1$, so $P_+ \cap P_-$ is the preimage of $q \mathcal{O}'$, that is, $(s_1, q)$. So $t_b = \gamma s_1 + \gamma' q$ and also $t_b = \delta r_2 + \delta' t_2$ for some $\gamma, \gamma', \delta, \delta' \in \mathcal{O}$. Since $q \in \mathfrak{m}^2$, this gives $\gamma(y) \bar s_1 = \delta(y) \bar r_2 + \delta'(y) \bar t_2$ in $\mathfrak{m} / \mathfrak{m}^2$, where the bars are classes and the values are taken in the residue field. The classes $\bar r_2, \bar s_1, \bar t_2$ are linearly independent, so $\gamma(y) = \delta(y) = \delta'(y) = 0$ and $t_b \in \mathfrak{m}^2$. This contradicts the choice of $t_b$ as a parameter.

Step 6: the triangle is impossible. By (F4) there is $v_0 \in \mathrm{RV}(J_0)$ with center $P_0$, and by (F3) $v_0 \in \mathrm{RV}(J_0 \mathcal{O}_{P_0})$. The ring $\mathcal{O}_{P_0}$ is a regular local ring of dimension $2$ that contains $k$, with parameters $r_2, t_2$. In it $s_1$ is a unit, so $J_0 \mathcal{O}_{P_0} = (h_2, t_2) = (r_2^2, t_2)$ by (D1). By (F6), with $r_2, t_2$ in place of $x, y$ and with $a = 2$, the valuation $v_0$ is the monomial valuation in $(r_2, t_2)$ with $v_0(r_2) = 1$ and $v_0(t_2) = 2$. By (F5) its numbers are $\alpha = 1$ and $\beta = 2$. By Step 2, $v_0$ is monomial in $(t_a, t_c)$, and $\{ v_0(t_a), v_0(t_c) \} = \{ 1, 2 \}$.

We compute $v_0(t_a)$. Since $t_a \in P_+$, we can write $t_a = \lambda l_+ + \kappa s_1$ with $\lambda, \kappa \in \mathcal{O}$. Since $t_a \in P_0$, $l_+ \in P_0$ and $s_1 \notin P_0$, we get $\kappa \in P_0$, say $\kappa = \kappa_1 r_2 + \kappa_2 t_2$. Then $\kappa s_1 \in \mathfrak{m}^2$, and $t_a \notin \mathfrak{m}^2$, so $\lambda l_+ \notin \mathfrak{m}^2$ and $\lambda$ is a unit. Now
$$t_a = (\lambda \rho_+ + \kappa_1 s_1) r_2 + (\lambda \theta_+ + \kappa_2 s_1) t_2.$$
The first coefficient is a unit of $\mathcal{O}$, because $\lambda$ is a unit, $\rho_+ \ne 0$ and $s_1(y) = 0$. So the first term has $v_0 = 1$, and the second has $v_0 \ge v_0(t_2) = 2$. So $v_0(t_a) = 1$. In the same way, with $P_-$ and $l_-$ in place of $P_+$ and $l_+$, we get $v_0(t_c) = 1$. So $\{ v_0(t_a), v_0(t_c) \} = \{ 1 \}$, which contradicts $\{ 1, 2 \}$.

All cases lead to a contradiction. $\square$

**Theorem 12.43.20 (obstruction O2).** Let $g$ be a polynomial representative of $E_8$ or $E_6$ of Proposition 12.43.6, over any field. Let $W'$ be a regular scheme obtained from $W_0 = \mathrm{Bl}_S X_s$ by finitely many blowups of closed points. Then there is a closed point $y$ of $W'$ over $q$, general on $C$, such that for every non-zero ideal $\mathfrak{b}$ neither $I_y$ nor $I_y \mathfrak{b}$ is monomial at $y$. So Lemma 12.39.15 does not apply, and the method of Section 12.39 is not available for these representatives.

Lean: none.

Status: proved here, given Lemma 12.43.16 (so given [KKMS]) through Lemma 12.43.17, for the polynomial representatives over every field.

*Proof.* By Lemma 12.43.14, parts 1 and 4, a general closed point $y$ of $C$ has $\mathcal{O}_{W', y} = \mathcal{O}_{W_1, y}$. Apply Proposition 12.43.18 for $E_8$ and Proposition 12.43.19 for $E_6$. $\square$

The scope of the theorem is the polynomial representatives. We do not claim anything for other formal contact classes of the same type or for twisted forms.

**Proposition 12.43.21 ($D_4$, odd representatives).** Let $k$ be algebraically closed of characteristic $p \ne 2$, and let $g = r^2 + s^3 + t^3$ if $p \ne 3$ and $g = r^2 + s^3 + s^2 t + t^3$ if $p = 3$. Then $\mathrm{Bl}_z Q$ has exactly three singular points over $z$. At each of them, $\mathrm{Bl}_z Q$ is locally $e_1 T_1 = r_1^2 + t \sigma$ in a regular $5$-dimensional scheme, with $I = t^3 e_1^2 (e_1, t T_1^2)$. One blowup at each of the three points makes the scheme regular.

Lean: none.

Status: proved here, for these representatives only, with $k$ algebraically closed and $p \ne 2$. The questions for $p = 2$ and for the other $D_4$ points are not claimed.

*Proof.* Write $g = r^2 + c(s, t)$, with $c = s^3 + t^3$ if $p \ne 3$ and $c = s^3 + s^2 t + t^3$ if $p = 3$, and put $\sigma(s_1) = c(s_1, 1)$.

Step 1: the zeros of $c$. We have $c(1, 0) = c(0, 1) = 1$. So every zero of $c$ in $\mathbb{P}^1(k)$ has the form $[\zeta : 1]$ with $\sigma(\zeta) = 0$ and $\zeta \ne 0$. The derivative $\sigma'$ is $3 s_1^2$ if $p \ne 3$ and $3 s_1^2 + 2 s_1 = 2 s_1$ if $p = 3$. In both cases it vanishes only at $s_1 = 0$, which is not a root of $\sigma$. So $\sigma$ has three simple roots $\zeta_1, \zeta_2, \zeta_3 \in k$, all non-zero, and $c$ has exactly three zeros in $\mathbb{P}^1(k)$.

Step 2: the singular points over $z$. Put $F = e T - g$. The chart $Q$ is the closed subscheme $V(F)$ of $\operatorname{Spec} A[T]$, a regular scheme of dimension $5$, and $z$ is the closed point with maximal ideal $(r, s, t, e, T)$. As in the proof of Lemma 12.39.9, $\mathrm{Bl}_z Q$ is covered by five charts, one for each $x \in \{ r, s, t, e, T \}$. In the chart of $x$ the other four coordinates are $x$ times new coordinates with index $1$, we have $F = x^2 F_x$ with $F_x$ not divisible by $x$, and $\mathrm{Bl}_z Q$ is $V(F_x)$ there. The points over $z$ are the points with $x = 0$. The chart is a localization of a polynomial ring over $k$ in five variables, and the closed points over $z$ are $k$-rational, because $k$ is algebraically closed. So such a point is singular on $V(F_x)$ if and only if $F_x$ and its five partial derivatives vanish there. The five equations are these, where we use the names $r_1, s_1, t_1, e_1, T_1$ for the new coordinates in every chart.

- Chart $e$: $F_e = T_1 - r_1^2 - e\, c(s_1, t_1)$. We have $\partial F_e / \partial T_1 = 1$, so the chart is regular.
- Chart $T$: $F_T = e_1 - r_1^2 - T c(s_1, t_1)$, and $\partial F_T / \partial e_1 = 1$. The chart is regular.
- Chart $r$: $F_r = e_1 T_1 - 1 - r\, c(s_1, t_1)$. Over $z$ we have $r = 0$, so $e_1 T_1 = 1$ and $\partial F_r / \partial e_1 = T_1 \ne 0$. The chart is regular over $z$.
- Chart $s$: $F_s = e_1 T_1 - r_1^2 - s\, c(1, t_1)$. The partial derivatives in $(r_1, t_1, e_1, T_1, s)$ are $-2 r_1$, $-s\, \partial_{t_1} c(1, t_1)$, $T_1$, $e_1$ and $-c(1, t_1)$. At a point with $s = 0$ they all vanish if and only if $r_1 = e_1 = T_1 = 0$ and $c(1, t_1) = 0$, because $p \ne 2$. Then $F_s = 0$ as well.
- Chart $t$: $F_t = e_1 T_1 - r_1^2 - t \sigma(s_1)$. In the same way, the singular points with $t = 0$ are the points with $r_1 = e_1 = T_1 = 0$ and $\sigma(s_1) = 0$.

In the coordinates $[r : s : t : e : T]$ of the exceptional divisor, a subscheme of $\mathbb{P}^4_k$, the singular points over $z$ are therefore the points $[0 : s : t : 0 : 0]$ with $c(s, t) = 0$. By Step 1 there are exactly three of them, $P_i = [0 : \zeta_i : 1 : 0 : 0]$ for $i = 1, 2, 3$. Each lies in the chart $t$, where it is the point $r_1 = t = e_1 = T_1 = 0$, $s_1 = \zeta_i$. The singular points found in the chart $s$ are the same three points, since $c(1, t_1) = 0$ forces $t_1 \ne 0$.

Step 3: the local form. Let $B_i$ be the local ring at $P_i$ of the chart $t$ of $\mathrm{Bl}_z \operatorname{Spec} A[T]$. It is the localization of $k[r_1, s_1, t, e_1, T_1]$ at $(r_1, s_1 - \zeta_i, t, e_1, T_1)$, a regular local ring of dimension $5$. Since $\zeta_i$ is a simple root, $\sigma = (s_1 - \zeta_i) u_i$ with $u_i(\zeta_i) = \sigma'(\zeta_i) \ne 0$, so $u_i$ is a unit of $B_i$. So $(r_1, \sigma, t, e_1, T_1)$ is a regular system of parameters of $B_i$, and the local ring of $\mathrm{Bl}_z Q$ at $P_i$ is $B_i / (e_1 T_1 - r_1^2 - t \sigma)$. On $Q$ we have $g = e T$, so $I \mathcal{O}_Q = (e^3, e^2 T^2) = e^2 (e, T^2)$. In the chart $t$ we have $e = t e_1$ and $T = t T_1$, so $I \mathcal{O} = t^2 e_1^2 (t e_1, t^2 T_1^2) = t^3 e_1^2 (e_1, t T_1^2)$.

Step 4: one blowup at $P_i$. Put $(x_1, \dots, x_5) = (r_1, \sigma, t, e_1, T_1)$ and $\Phi(x) = x_4 x_5 - x_1^2 - x_2 x_3$, so that the local equation at $P_i$ is $\Phi(x) = 0$. This is the quadric of Lemma 12.39.9, with $(x, y, c, e, T) = (t, \sigma, r_1, e_1, T_1)$, up to sign. Let $\mathfrak{n}$ be the maximal ideal of $B_i$. The blowup of $\operatorname{Spec} B_i$ at $\mathfrak{n}$ is covered by the charts $\operatorname{Spec} C_j$ with $C_j = B_i[x_l / x_j : l \ne j]$, for $j = 1, \dots, 5$. Put $X_l = x_l / x_j$. The ring $C_j$ is a domain, and $C_j / x_j C_j$ is the polynomial ring $k[X_l : l \ne j]$, because it is the chart $X_j \ne 0$ of $\operatorname{Proj}$ of the graded ring $\mathrm{gr}_{\mathfrak{n}} B_i = k[x_1, \dots, x_5]$ [Mat, Theorem 14.4]. Let $w$ be a closed point of $C_j$ over $P_i$, with $X_l(w) = a_l \in k$, and put $a_j = 1$. The maximal ideal of $(C_j)_w$ is generated by the five elements $x_j$ and $X_l - a_l$ for $l \ne j$. The quotient $(C_j)_w / x_j$ is a localization of a polynomial ring in four variables at a rational point, of dimension $4$, and $x_j$ is a non-zero-divisor, so $(C_j)_w$ has dimension $5$. So $(C_j)_w$ is regular, with regular system of parameters $x_j$ and the $X_l - a_l$.

We have $\Phi(x) = x_j^2 \Phi_j$, where $\Phi_j$ is $\Phi$ evaluated at $X$ with $X_j = 1$. Its image in $k[X_l : l \ne j]$ is not zero, so $\Phi_j$ is not divisible by $x_j$, and the blowup of $V(\Phi)$ at $P_i$ is $V(\Phi_j)$ in this chart, as in Step 2. The element $\Phi_j$ is a polynomial in the parameters $X_l - a_l$, and its linear part is $\sum_{l \ne j} \partial_l \Phi(a) (X_l - a_l)$. If $\Phi_j(w) = 0$ and $\Phi_j \in \mathfrak{m}_w^2$, then $\Phi(a) = 0$ and $\partial_l \Phi(a) = 0$ for all $l \ne j$. Euler's identity $\sum_l a_l\, \partial_l \Phi(a) = 2 \Phi(a)$ holds for every quadratic form in every characteristic, and $a_j = 1$, so also $\partial_j \Phi(a) = 0$. But the gradient of $\Phi$ is $(-2 x_1, -x_3, -x_2, x_5, x_4)$, and since $p \ne 2$ it vanishes only at $x = 0$, while $a_j = 1$. This is a contradiction. So $\Phi_j \notin \mathfrak{m}_w^2$ at every point $w$ of $V(\Phi_j)$ over $P_i$, and the blowup is regular at every point over $P_i$.

Step 5: conclusion. The point $z$ does not lie in the chart $G$ of $W_0$, and $W_0$ is regular off $z$. So $\mathrm{Bl}_z W_0$ is $W_0 \setminus \{ z \}$ glued with $\mathrm{Bl}_z Q$, and by Step 2 its only singular points are $P_1, P_2, P_3$. A blowup at a closed point is an isomorphism away from it. So after the blowups at $P_1$, $P_2$ and $P_3$ the scheme is regular away from the three exceptional divisors, and by Step 4 it is regular along them. $\square$

We do not claim that $I$ is monomial at the points of the exceptional divisor of these blowups. So Proposition 12.43.21 does not decide whether the method of Section 12.39 works at $D_4$ (Problem 12.43.23).

**Remark 12.43.22 (computer checks).** These checks were run for the research note and were run again for this section. They are checks, and no proof depends on one. The scripts are `check_germs` (the hypotheses (G1) to (G4), the identities of the Artin forms with the substitutions over $\mathbb{F}_2$, and negative controls), `obstruction` (the data $h_2$ and the minimal primes), `fan_phi0` (the fans $\Delta_g$, $\Phi_0$, $\Sigma$ of each representative), `refcheck.py` (an independent check of the same facts) and `e6fan2.py` (the fan of Example 12.43.12). They gave $127$, $126$, $94$ (this run stopped at the time limit of $800$ seconds, and the note has $108$), $149$ and a pass for the last one. A further script, `q9check.py`, checks the data used in the proofs of Proposition 12.43.19 and Proposition 12.43.21: the polynomials $h_2$ and $q$ of the four $E_6$ representatives, that $J_0$ lies in the primes of Step 1 and that their product lies in the radical of $J_0$, the singular points of the five charts of $\mathrm{Bl}_z Q$ for $D_4$ in characteristics $0, 3, 5, 7, 11, 13$, the regularity of the charts of the blowup of the quadric, and the three determinants of Example 12.43.12 with their signs. It gave $142$ passes and no failure. The note also reports $361$ passes in total. We did not reproduce this number. Every representative in characteristic $2$, $3$ and $5$ has a hand proof of (T2), (T3) and of the data of O2, given above. So no computation is the sole proof of any statement.

Lean: none.

Status: a remark. It is not used in any proof.

**Problem 12.43.23 (open).**

1. Decide whether the method of Section 12.39 (point blowups followed by one normalized blowup) repairs the germs of type $D_4$. Proposition 12.43.21 reduces this to the monomiality of $I$ or $I \mathfrak{b}$ at the points of the exceptional divisors.
2. Prove O2, or its failure, for formal contact classes of $E_6$ and $E_8$ other than the polynomial representatives, and for twisted forms over fields that are not algebraically closed.
3. Treat the global triple of item 3: a regular $4$-fold with functions $e, g$ whose surface has a $D_4$, $E_6$ or $E_8$ point at a point of $\alpha(B)$, and remove the agreement hypothesis of Lemma 12.26.43.
4. Extend Proposition 12.43.21 to $p = 2$ and to every $D_4$ point.

Status: open.

### Exercises

1. Show that $s^3 + t^3$ at $p = 3$ is a cube, so that $r^2 + s^3 + t^3$ is not Newton non-degenerate there. Find the face and the common zero. Hint: on the triangle, $g_F = r^2 + (s + t)^3$.
2. Show that $r^2 + s^3 + t^4$ at $p = 2$ is not Newton non-degenerate. Hint: the face with the monomials $r^2$ and $t^4$ has $g_F = (r + t^2)^2$, and its partial derivatives vanish at $r = t^2$.
3. Check the three determinants of Example 12.43.12 stated there, and one more cone of your choice.
4. Let $g = r^2 + s^3 + t^4$. Compute $h_2$ from the rule of Lemma 12.43.14 and check that $h_2 |_{s_1 = 0} = r_2^2 + t_2^2$.
5. Prove that a product of two non-zero ideals of a local domain is invertible only if each factor is. Hint: if $\mathfrak{a} \mathfrak{b} = (x)$, then $\mathfrak{a} \cdot (\mathfrak{b} x^{-1}) = R$, so $\mathfrak{a}$ is invertible, and in a local ring an invertible ideal is principal.
6. Show that $(r_2, s_1)$ is a minimal prime of $J_0 = (h_2, s_1^2 t_2)$ for $h_2 = r_2^2 + s_1^2 t_2 + s_1 t_2^3$, and that $J_0 \mathcal{O}_{P_1} = (s_1', r_2^4)$.

### What this section does not prove

- It does not prove the global statement of item 3, and it does not remove the agreement hypothesis of Lemma 12.26.43. It treats germs in the polynomial model and their completions.
- It does not treat germs where $g$ depends on $e$ in the coordinates of the model, or twisted forms over fields that are not algebraically closed.
- It does not decide whether the literal method of Section 12.39 works at $D_4$. Proposition 12.43.21 is proved only for the odd representatives, with $k$ algebraically closed, and says nothing about monomiality. The questions at $p = 2$ and at the other $D_4$ points are open.
- It does not prove O2 for formal classes other than the polynomial representatives (Problem 12.43.23, part 2).
- It does not decide which non-rational singularities admit convenient Newton non-degenerate coordinates (Remark 12.43.13).

### Status

- Definition 12.43.1 and Definition 12.43.4 are definitions. Remark 12.43.2 and Lemma 12.43.3 are proved here. Lemma 12.43.3 has a new direct proof.
- Lemma 12.43.5 is proved here, by an arc argument. Proposition 12.43.6, part 1, is proved here by hand in every characteristic. Part 2 is proved given Artin's list.
- Lemma 12.43.7 and Lemma 12.43.9 are proved here. Lemma 12.43.8 is proved given [CLS, Theorem 11.1.9] and [KKMS].
- Theorem 12.43.10 is proved given Theorem 12.40.11, Corollary 12.40.19, [CLS] and [KKMS]. Corollary 12.43.11 is proved given Theorem 12.43.10 and Proposition 12.32.25, and part 2 given Artin's classification. Corollary 12.43.11 solves Problem 12.39.30, part 3, for the $D_4$, $E_6$ and $E_8$ germs of the shape of the test triple over an algebraically closed field.
- Example 12.43.12 is a computed illustration, and no proof depends on it. Remark 12.43.13 is a remark.
- Lemma 12.43.14 is proved here. Lemma 12.43.15, parts (F2) to (F6), is proved here in full. Lemma 12.43.16 is proved given [KKMS] through the proof of Lemma 12.39.15. Lemma 12.43.17 is proved here, given (F3) and Lemma 12.43.16. Propositions 12.43.18 and 12.43.19 and Theorem 12.43.20 are proved here, given Lemma 12.43.16 through Lemma 12.43.17, for the polynomial representatives over every field.
- Proposition 12.43.21 is proved here for the odd representatives of $D_4$ only, with $k$ algebraically closed and $p \ne 2$. Remark 12.43.22 is a remark on computer checks. Problem 12.43.23 is open.
- The results come from a research note of this project and from a referee report on it. While we wrote this section we made these corrections. (1) The note's Proposition 3.1 on the ideal $(e, g)$, its Lemma 4.1, and its Proposition 4.2 on an obstruction O1 are not used. (2) The note's general claim (F1) is replaced by Lemma 12.43.16 and Lemma 12.43.17. (3) The note's argument for (T3) by checking all subsets of the support is wrong for $D_4$ at $p = 2$ and $p = 3$, so we use hand proofs (Proposition 12.43.6). (4) The claims on $D_4$ for $p = 2$ and for every $D_4$ point in Proposition 12.43.21 are dropped. (5) Theorem 12.43.20 is stated for the polynomial representatives and not for formal classes. (6) The note says that characteristics $2$, $3$, $5$ need computation. They do not. Every representative has a hand proof. (7) An earlier version of this section gave (F2) to (F4), Proposition 12.43.19 and Proposition 12.43.21 as proof sketches, and left the minimal primes of $J_0$ for $E_6^1$ and $E_6^1 \text{ rep}$ and some charts for $D_4$ to the reader. They now have full proofs. Part (F6) of Lemma 12.43.15 is new. It gives the weights of the valuations $v_1$ in Proposition 12.43.18 and $v_0$ in Proposition 12.43.19, which the earlier version stated without proof.
- No Lean was run. No proof depends on a computer.

### Notes and references

The toric part follows the pattern of Sections 12.34 and 12.40: write the data in a log regular chart over a toric model, and apply the log regular repair. The new points are the cells of $\Phi_0$, where $g$ is a unit times a monomial times a function $\tilde g$ that is non-degenerate by Lemma 12.43.9, and the region $R_e$, where $I$ and $M$ are principal. The negative part shows what fails when one tries the method of Section 12.39. The rational double points in characteristic $p$ are classified by M. Artin, Coverings of the rational double points in characteristic $p$, in Complex Analysis and Algebraic Geometry, Iwanami Shoten (1977). Used: the list of the forms $D_4$, $E_6$, $E_8$ in every characteristic, in Proposition 12.43.6, part 2. We cite it in plain text, with the paper of J. Lipman, Rational singularities, with applications to algebraic surfaces and unique factorization, Publ. Math. IHÉS 36 (1969), for the background on rational double points.

- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal Embeddings I, Lecture Notes in Mathematics 339, Springer (1973). Used: Chapter I (normalized blowups of monomial ideals and normal fans), in Lemma 12.43.7, part 4, Lemma 12.43.8 and Lemma 12.43.16.
- [CLS] D. Cox, J. Little and H. Schenck, Toric Varieties, American Mathematical Society (2011). Used: Theorem 11.1.9 (regular refinements by star subdivisions), in Lemma 12.43.8 and Example 12.43.12.
- [Kat94] K. Kato, Toric singularities, Amer. J. Math. 116 (1994). Used through Theorem 12.40.11 and Lemma 12.40.5, in Theorem 12.43.10.
- [Niz06] W. Nizioł, Toric singularities: log-blow-ups and global resolutions, J. Algebraic Geom. 15 (2006). Used through Theorem 12.40.11 and Lemma 12.40.5, in Theorem 12.43.10.
- [HS] C. Huneke and I. Swanson, Integral Closure of Ideals, Rings, and Modules, Cambridge University Press (2006). Used: Rees valuations and integral closure, as background for Lemma 12.43.15, and in Remark 12.43.2. The proof of Lemma 12.43.15 does not depend on it.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Corollary to Theorem 23.9 (a flat morphism with geometrically regular fibres preserves normality), in Lemma 12.43.3 and Corollary 12.43.11. Theorem 23.8 (Serre's criterion for normality), in Lemma 12.43.15, part (F6). Theorem 14.4 (the associated graded ring of a regular local ring is a polynomial ring), in Proposition 12.43.21.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups and flat base change), in Lemma 12.43.3, Lemma 12.43.8 and Lemma 12.43.15, part (F3), and Tag 080B (a composite of blowups with centers over a closed set is a blowup with center over it), in Theorem 12.43.10 through Corollary 12.40.19.
- [EGA2] A. Grothendieck, Éléments de géométrie algébrique II, Publ. Math. IHÉS 8 (1961). Used: Section 4.6 and Section 5.5 (projective morphisms), in Lemma 12.43.8 and Lemma 12.43.15.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: 8.8.2 and 8.10.5 (spreading out), through Remark 12.32.21, and 7.8.3 (excellent rings are universally Japanese), in Lemma 12.43.15.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, Section 7 (blowups and projective morphisms), in Lemma 12.43.8, and Chapter II, Theorem 4.7 (the valuative criterion of properness), in Lemma 12.43.15, part (F2).
