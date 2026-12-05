---
title: Case (R) in every characteristic
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [Ful93, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Case (R) in every characteristic

Section 12.16 studies the test case (R). Let $k$ be a field of characteristic $p \ge 7$, and let $F = z^p + (w^2 - y^3)^2 + x w^5$ on $\mathbb{A}^4_k$, with $H = V(F)$. The question is whether K1 holds for the ideal $I = (F, x^a y^b)$. Example 12.16.31 reduces it to a resolution problem for $H$ over the $x$-axis. Theorem 12.16.50 reduces that problem to a sequence of blowups of the 3-fold $V = \mathbb{A}^3_k$, with coordinates $y, w, z$, that ends with a pencil condition. Proposition 12.16.51 gives such a sequence for $p = 7$ and for $p = 11$, and so the strong form of K1 for $a \ge 1$ and $b \ge 8$. For $p \ge 13$ the question stayed open there. This section takes up all primes.

This part of the section has three steps. First, we compute the value of $H$ at the center of each blowup, and we prove that the ratio $v_c(H)/v_c(y)$ is at most $\tfrac{15}{2}$ unless the center has high contact with one curve (Lemma 12.22.3 and Theorem 12.22.4). So one sequence with the pencil condition at the end gives K1 for all $b \ge 8$ (Corollary 12.22.5). Second, we prove by hand, for every $p \ge 11$, that a fixed list of blowups, the same for all $p$, finishes the problem at every point over the origin except near one point $P_W$ (Lemmas 12.22.6 to 12.22.8 and Corollary 12.22.9). Third, we study the toric part of the problem near $P_W$ (Lemma 12.22.10), and we find a corner chart in which the problem for $p$ comes back with $p - 12$ in place of $p$ (Lemma 12.22.11). With a computer search and two independent certificates we then get K1 for $p = 13, 17, 19, 23, 29, 31$ (Proposition 12.22.12).

We say which parts are proved by hand and which parts use a computer. Lemmas 12.22.2 to 12.22.11 and Corollaries 12.22.5 and 12.22.9 are proved by hand. Proposition 12.22.12 is computer-assisted: its sequences were found by a program and checked by an exact chart computation, and the reproducibility section at the end lists the programs.

### Conventions

We keep the notation of Section 12.16, subsection "Case (R): the graph lemma and large $b$". So $V = \mathbb{A}^3_k$ with coordinates $y, w, z$, and $U = \mathbb{A}^1_x \times V$. We put $f_0 = z^p + (w^2 - y^3)^2$, so that $F = f_0 + x w^5$, and $A_0 = f_0$ and $B_0 = w^5$. The letters $Y$ and $W$ denote the divisors $\operatorname{div}(y)$ and $\operatorname{div}(w)$ on $V$ and their strict transforms. The $x$-axis is $L = V(y, w, z) \subseteq U$, and "over 0" means "in the preimage of the origin of $V$". For a sequence of blowups $\pi_i \colon V_{i+1} \to V_i$ along centers $c_i$ we use $A_i$, $B_i$, $E_c$, $e_c$ and $m_c$ as in Lemma 12.16.49. For a component $c$ of a center, $v_c$ is the valuation of the exceptional divisor $\mathbb{A}^1 \times E_c$ of the blowup of $U_i$ along $\mathbb{A}^1 \times c$, as in Theorem 12.16.50. We use the same letter for its restriction to $k(y, w, z)$, which is the valuation of $E_c$. We write $v_c(H)$ for $v_c(F)$.

We use "K1 holds in the strong form" as in Section 12.16, that is, the strong form $\mathrm{Princ}_4$ of Definition 12.8.1. A *chart* is an affine open set of some $V_i$ with coordinates in which $A_i$ and $B_i$ are given by explicit polynomials. A *step* is the blowup along one center, and a center may have several components.

### The ratio bound

**Definition 12.22.1 (admissible and finishing sequences).** Let $k$ be a field of characteristic $p \ge 7$, with algebraic closure $\bar k$. Consider a sequence of blowups $\pi_i \colon V_{i+1} \to V_i$, for $0 \le i < N$, along closed centers $c_i$ over 0, with $A_i$ and $B_i$ defined as in Lemma 12.16.49.

1. The sequence is *admissible* if each $c_i$ is smooth over $k$, of dimension 0 or 1 at each point, and $c_i \subseteq V(A_i, B_i)$. The *product centers* of the sequence are the centers $\mathbb{A}^1_x \times c_i$ in $U_i = \mathbb{A}^1_x \times V_i$.
2. A closed point $v$ of $V_N \otimes_k \bar k$ over 0 is *bad* if $A_N(v) = B_N(v) = 0$ and $dA_N(v) \in \bar k \cdot dB_N(v)$ in $\mathfrak{m}_v / \mathfrak{m}_v^2$. The sequence is *finishing* if it is admissible and no point is bad.
3. The *ratio* of a component $c$ of a center is $R_c = v_c(H) / v_c(y)$.

So, over an algebraically closed field, an admissible sequence satisfies hypothesis 1 of Theorem 12.16.50, and a finishing sequence satisfies both hypotheses. A finishing sequence is one in which the test of Lemma 12.16.49, part 4, holds at every point over 0. The proof of Proposition 12.16.51 shows that its sequences are finishing, for $p = 7$ and $p = 11$, and that their ratios are at most $\tfrac{15}{2}$.

Lean: none.

**Lemma 12.22.2 (the end condition).** In the setting of Definition 12.22.1, let $v$ be a closed point of $V_N \otimes_k \bar k$ over 0 with $A_N(v) = B_N(v) = 0$. Then $v$ is not bad if and only if one of the following holds:

1. $\operatorname{ord}_v B_N \ge 2$, and $A_N$ is smooth at $v$, that is, $dA_N(v) \ne 0$;
2. $\operatorname{ord}_v B_N = 1$, and the restriction of $A_N$ to the regular surface $V(B_N)$ is smooth at $v$.

Lean: none.

Status: proved here.

*Proof.* Since $B_N(v) = 0$, $\operatorname{ord}_v B_N \ge 1$. If $\operatorname{ord}_v B_N \ge 2$, then $dB_N(v) = 0$, and $dA_N(v) \in \bar k \cdot 0$ means $dA_N(v) = 0$. If $\operatorname{ord}_v B_N = 1$, then $u = B_N$ is part of a regular system of parameters at $v$, and $V(u)$ is regular at $v$. The cotangent space of $V(u)$ at $v$ is $\mathfrak{m}_v / (\mathfrak{m}_v^2 + (u))$, and the image of $dA_N(v)$ in it is 0 exactly when $dA_N(v) \in \bar k \cdot du(v)$. $\square$

We call the condition of Lemma 12.22.2 the *end condition* at $v$. The sections below check it chart by chart. In the charts, $B_N$ is a unit times a monomial in local equations of divisors with normal crossings, so case 2 occurs exactly when $B_N$ is a unit times one divisor coordinate $u$, and then the test is that $A_N$ restricted to $\{u = 0\}$ is smooth.

**Lemma 12.22.3 (the value of $H$).** Let $k$ be any field of characteristic $p \ge 7$, and take a sequence of blowups along regular centers $c_i$ over 0, with $c_i \subseteq V(A_i, B_i)$. Let $c$ be a component of a center $c_i$.

1. $v_c(H) = \min(v_c(f_0), 5 v_c(w))$.
2. On $V_N$ we have $\operatorname{div}(A_N) = \pi^* \operatorname{div}(f_0) - \sum_c v_c(H) E_c$ and $\operatorname{div}(B_N) = \pi^* \operatorname{div}(w^5) - \sum_c v_c(H) E_c$. Here $\pi \colon V_N \to V$ is the composite, the sum runs over the components of all centers, and $E_c$ is the strict transform in $V_N$ of the exceptional divisor of $c$.
3. (Bookkeeping.) $v_c(H) = m_c + \sum_k v_k(H) \operatorname{ord}_c(e_k)$, where $k$ runs over the components of earlier centers, $e_k$ is a local equation of $E_k$ at the generic point of $c$, and $\operatorname{ord}_c(e_k) = 0$ unless $c \subseteq E_k$. If $E_k$ is regular at the generic point of $c$ and contains $c$, then $\operatorname{ord}_c(e_k) = 1$.

Lean: none.

Status: proved here.

*Proof.* Part 1. By Lemma 12.16.49, part 2, the blowup of $U_i$ along $\mathbb{A}^1 \times c$ is $\mathbb{A}^1 \times V_{i+1}$, with exceptional divisor $\mathbb{A}^1 \times E_c$. Let $R$ be the local ring of $V_{i+1}$ at the generic point of $E_c$. It is a discrete valuation ring with uniformizer $e_c$ and valuation $v_c$. The local ring of $\mathbb{A}^1 \times V_{i+1}$ at the generic point of $\mathbb{A}^1 \times E_c$ is $R[x]$ localized at $e_c R[x]$. Let $g = \sum_j g_j x^j$ with $g_j \in R$, and let $n = \min_j v_c(g_j)$. Then $g = e_c^n \sum_j g_j' x^j$, and some $g_j'$ is a unit of $R$. The image of $\sum_j g_j' x^j$ in the residue field $\kappa(E_c)(x)$ is a nonzero polynomial in $x$, because $x$ is transcendental over $\kappa(E_c)$. So $v_c(g) = \min_j v_c(g_j)$. This is the Gauss extension of $v_c$. For $g = f_0 + x w^5$ it gives part 1.

Part 2. Put $n_c = v_c(H)$. By Lemma 12.16.49, part 2, the strict transform of $H$ in $U_N$ is $V(A_N + x B_N)$. By the recursive definition, $\pi^* F = \prod_c e_c^{n_c'} (A_N + x B_N)$ locally, for some integers $n_c'$, and the same integers give $\pi^* f_0 = \prod_c e_c^{n_c'} A_N$ and $\pi^* w^5 = \prod_c e_c^{n_c'} B_N$. When $E_c$ is created, one of $A$ and $B$ has order 0 along it (the proof of Lemma 12.16.49), and later blowups do not change the order along its strict transform. So, by part 1 applied to $A_N + x B_N$, this function has value 0 along $\mathbb{A}^1 \times E_c$, and $n_c' = v_c(F) = n_c$.

Part 3. Apply part 2 at the stage $i$ at which $c$ is blown up. At the generic point of $c$ we get $f_0 = A_i \prod_k e_k^{v_k(H)}$ and $w^5 = B_i \prod_k e_k^{v_k(H)}$ up to units. By the fact before Theorem 12.16.14, $v_c(g) = \operatorname{ord}_c(g)$ for a function $g$ on $V_i$. So $v_c(f_0) = \operatorname{ord}_c A_i + s$ and $v_c(w^5) = \operatorname{ord}_c B_i + s$ with $s = \sum_k v_k(H) \operatorname{ord}_c(e_k)$, and part 1 gives $v_c(H) = m_c + s$. If $E_k$ is regular at the generic point of $c$, then $e_k$ is part of a regular system of parameters there, and its order along $c$ is 1. $\square$

Part 3 is the identity that Proposition 12.16.51 uses to compute $v(H)$. Since all the centers below lie on divisors with normal crossings, we use it in the form $v_c(H) = m_c + \sum_{E_k \supseteq c} v_k(H)$.

**Theorem 12.22.4 (the ratio bound).** Let $k$ be a field of characteristic $p \ge 7$, and let $v$ be a discrete valuation of $k(y, w, z)$ with integer values, trivial on $k$, with $v(y), v(w), v(z) > 0$. Put
$$R = \frac{\min(v(f_0), 5 v(w))}{v(y)}.$$
If $R > \tfrac{15}{2}$, then all of the following hold:

1. $v(w) > \tfrac{3}{2} v(y)$;
2. $p \, v(z) = 6 v(y)$, so $p$ divides $v(y)$;
3. $v(z^p + y^6) > 6 v(y)$.

In particular $R \le \tfrac{15}{2}$ when $p \nmid v(y)$. If $v$ is the monomial valuation with weights $(a, b, c)$ on $(y, w, z)$, then $R \le 6$.

Lean: none.

Status: proved here.

*Proof.* Put $u = w^2 - y^3$. Then
$$f_0 = z^p + u^2 = (z^p + y^6) + w^2 (w^2 - 2 y^3).$$
Assume $R > \tfrac{15}{2}$. Then $5 v(w) > \tfrac{15}{2} v(y)$, which is (1). By (1), $v(w^2) > v(y^3)$. Since $p \ne 2$, the element 2 is a unit, so $v(w^2 - 2 y^3) = 3 v(y)$ and $v(w^2 (w^2 - 2 y^3)) = 2 v(w) + 3 v(y) > 6 v(y)$. Also $v(f_0) > \tfrac{15}{2} v(y) > 6 v(y)$. So
$$v(z^p + y^6) \ge \min\big(v(f_0), \, v(w^2 (w^2 - 2 y^3))\big) > 6 v(y),$$
which is (3). If $p \, v(z) \ne 6 v(y)$, then $v(z^p + y^6) = \min(p \, v(z), 6 v(y)) \le 6 v(y)$, against (3). So $p \, v(z) = 6 v(y)$. These are integers and $p$ is prime to 6, so $p$ divides $v(y)$. This is (2).

For a monomial valuation, the value of a polynomial is the minimum of the values of its monomials. So $v(f_0) = \min(pc, 4b, 2b + 3a, 6a) \le 6a$, and $R \le v(f_0) / a \le 6$. $\square$

So a center can have $R_c > \tfrac{15}{2}$ only if its valuation has high contact, in the sense of (1) to (3), with the curve $\Gamma_0 = V(w, z^p + y^6) = V(A_0, B_0)$. This curve is the base curve of the pencil spanned by $A_0$ and $B_0$. Off the origin the pencil condition holds along $\Gamma_0$, because $H$ is regular off $L$ (Example 12.16.31, part 1).

**Corollary 12.22.5 (K1 from a finishing sequence).** Let $k$ be a perfect field of characteristic $p \ge 7$. Assume that there is a finishing sequence over $k$ in which every component $c$ of every center has $R_c \le \tfrac{15}{2}$. By Theorem 12.22.4 the last condition holds for each $c$ for which one of the conditions (1) to (3) there fails, for example when $p \nmid v_c(y)$. Then K1 holds in the strong form for $(\mathbb{A}^4_k, (F, x^a y^b))$ for all $a \ge 1$ and $b \ge 8$.

Lean: none.

Status: proved here, given Theorem 12.16.27.

*Proof.* First let $k$ be algebraically closed. The sequence satisfies both hypotheses of Theorem 12.16.50. Since $R_c \le \tfrac{15}{2}$, we have $\lfloor R_c \rfloor \le 7$, and Theorem 12.16.50 gives the claim for $b \ge 8$.

Now let $k$ be perfect. We follow Steps 3 and 4 of the proof of Proposition 12.16.51. Blowups commute with the flat base change to $\bar k$ [Stacks, Tag 0805], so the base change of the sequence is a sequence over $\bar k$. Its centers are smooth, so regular, and it satisfies hypotheses 1 and 2 of Theorem 12.16.50. By the proof of that theorem, the strict transform $H_N \otimes_k \bar k$ is regular, so it is smooth over $\bar k$. Hence $H_N$ is smooth over $k$, and it is regular [Mat, Theorem 23.7]. The centers $\mathbb{A}^1 \times c_i$ are smooth over $k$, of codimension at least 2, and they lie in the strict transforms of $H$, because these properties hold after the faithfully flat base change to $\bar k$. So (R1) to (R3) of Theorem 12.16.27 hold over $k$, with $D = H$, $B = \operatorname{div}(x) + \operatorname{div}(y)$ and the open set $U_N$, as in the proof of Example 12.16.31, part 2. For the main hypothesis, let $c$ be a component of a center. Its exceptional divisor $E_c$ is smooth over $k$, so $E_c \otimes_k \bar k$ is reduced, and a local equation of $E_c$ is a local equation of each component of $E_c \otimes_k \bar k$. So the values $v_c(y)$ and $v_c(H)$ are the same over $k$ and over $\bar k$. Also $v_c(x) = 0$, because the generic point of $\mathbb{A}^1 \times c$ maps to the generic point of $L$. So $v_c(a \operatorname{div}(x) + b \operatorname{div}(y)) = b \, v_c(y) \ge 8 v_c(y) > \tfrac{15}{2} v_c(y) \ge v_c(H)$. Theorem 12.16.27 gives the conclusion. $\square$

*Remarks.* (1) All the sequences of this section are defined over $\mathbb{F}_p$: their centers are given by equations with coefficients in $\mathbb{F}_p$. The base change of such a sequence to a perfect field $k$ of characteristic $p$ is a sequence over $k$. Its bad points form a constructible set defined over $\mathbb{F}_p$, so it is finishing over $k$ if and only if it is finishing over $\mathbb{F}_p$. So it is enough to construct finishing sequences over $\mathbb{F}_p$. (2) The bound $b \ge 8$ cannot be improved with product centers. By Remark (2) after Proposition 12.16.51, every sequence of product centers blows up the curve $\ell_3$ of Lemma 12.22.6, which has $v(H) = 14$ and $v(y) = 2$. So for $b = 7$ the main hypothesis of Theorem 12.16.27 fails at $\ell_3$. This says nothing about K1 for $b \le 7$, and nothing about centers that are not products. (3) The hypothesis "finishing" is not weakened by Theorem 12.22.4. The theorem only controls the ratios.

### The first three blowups

From here to the end of the section we compute in charts. A blowup of a regular center in $\mathbb{A}^3$ is covered by the standard charts, and we name a chart by the substitution that defines it. In all charts the divisor $E_c$ of the newest center is a coordinate hyperplane, and $A$ and $B$ are obtained from the previous ones by the substitution and division by $e_c^{m_c}$.

**Lemma 12.22.6 (the first three blowups, every $p \ge 7$).** Let $k$ be a field of characteristic $p \ge 7$.

1. Blow up the origin of $V$. The center has $(\operatorname{ord} A, \operatorname{ord} B) = (4, 5)$, so $m = 4$, and $v(y) = 1$, $v(H) = 4$. Over 0, the set $V(A_1, B_1)$ is the curve $\ell_1 = E_1 \cap W$, with $(\operatorname{ord} A, \operatorname{ord} B) = (2, 6)$.
2. Blow up $\ell_1$, with $v(y) = 1$ and $v(H) = 6$. Over 0, the set $V(A_2, B_2)$ is the union of the curves $\ell_2 = E_1 \cap E_2$ and $C = E_2 \cap Y$. Both are smooth rational curves. They meet in one point, $E_1 \cap E_2 \cap Y$. Along $\ell_2$, $(\operatorname{ord} A, \operatorname{ord} B) = (2, 5)$, $v(y) = 2$ and $v(H) = 12$. Along $C$, $(\operatorname{ord} A, \operatorname{ord} B) = (\min(p - 6, 2), 4)$, $v(y) = 2$, and $v(H) = 8$ for $p \ge 11$.
3. The curve $C$ meets $W$ in one point $P_W$. In the chart $y = z y_1$, $w = z^2 w_2$, $z = z$, which contains $P_W$ as its origin,
$$A_2 = z^{p-6} + (z w_2^2 - y_1^3)^2, \qquad B_2 = z^4 w_2^5,$$
with $E_2 = \{z = 0\}$, $Y = \{y_1 = 0\}$ and $W = \{w_2 = 0\}$. The strict transform of $\Gamma_0$ passes through $P_W$.
4. Blow up $\ell_2$. Over 0, the set $V(A_3, B_3)$ is the union of the strict transform $C'$ of $C$ and a curve $\ell_3 \subseteq E_3$. They meet in one point $Q = C' \cap E_3$. Along $\ell_3$, $(\operatorname{ord} A, \operatorname{ord} B) = (2, 3)$, $v(y) = 2$ and $v(H) = 14$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The orders of $f_0$ and $w^5$ at the origin are 4 and 5, so $m = 4$ and $v(H) = 4$. In the chart $w = y w_1$, $z = y z_1$,
$$A_1 = y^{p-4} z_1^p + (w_1^2 - y)^2, \qquad B_1 = y w_1^5,$$
with $E_1 = \{y = 0\}$ and $W = \{w_1 = 0\}$. On $E_1$, $A_1 = w_1^4$, so the set $V(A_1, B_1) \cap E_1$ is $V(y, w_1) = \ell_1$. In the chart $y = w y'$, $z = w z'$, $A_1 = w^{p-4} z'^p + (1 - w y'^3)^2$, which is 1 on $E_1 = \{w = 0\}$. In the chart $y = z y_1$, $w = z w_1$,
$$A_1 = z^{p-4} + (w_1^2 - z y_1^3)^2, \qquad B_1 = z w_1^5,$$
and on $E_1 = \{z = 0\}$ again $A_1 = w_1^4$, so $V(A_1, B_1) \cap E_1 = V(z, w_1)$, which is $\ell_1$ in this chart. Along $\ell_1$ the term $(w_1^2 - z y_1^3)^2$ has order 2, the term $z^{p-4}$ has order $p - 4 \ge 3$, and $B_1$ has order 6. By Lemma 12.22.3, part 3, $v(H) = 2 + 4 = 6$, and $v(y) = 1$.

Part 2. We blow up $\ell_1$ in the two charts that contain it. In the $y$-chart, the chart $y = w_1 y_2$ gives
$$A_2 = w_1^{p-6} y_2^{p-4} z_1^p + (w_1 - y_2)^2, \qquad B_2 = y_2 w_1^4,$$
with $E_2 = \{w_1 = 0\}$ and $E_1 = \{y_2 = 0\}$. On $E_2$, $A_2 = y_2^2$, and on $E_1$, $A_2 = w_1^2$. So $V(A_2, B_2) = V(w_1, y_2) = \ell_2$ in this chart. The chart $w_1 = y w_2$ gives $A_2 = y^{p-6} z_1^p + (y w_2^2 - 1)^2$, which is 1 on $\{y = 0\}$, so it has no point of $V(A_2, B_2)$ over 0. In the $z$-chart, the chart $z = w_1 z'$ gives
$$A_2 = w_1^{p-6} z'^{p-4} + (w_1 - z' y_1^3)^2, \qquad B_2 = z' w_1^4,$$
with $E_1 = \{z' = 0\}$, $E_2 = \{w_1 = 0\}$ and $Y = \{y_1 = 0\}$. Here $y = z' w_1 y_1$, $w = z' w_1^2$ and $z = z' w_1$. On $E_1$, $A_2 = w_1^2$. On $E_2$, $A_2 = z'^2 y_1^6$. So $V(A_2, B_2) = V(z', w_1) \cup V(w_1, y_1) = \ell_2 \cup C$, and the two curves meet at the origin of this chart. The chart $w_1 = z w_2$ gives the formula of part 3. On $E_2 = \{z = 0\}$ there, $A_2 = y_1^6$, so $V(A_2, B_2)$ over 0 is $V(z, y_1)$, which is $C$ again. So over 0, $V(A_2, B_2) = \ell_2 \cup C$. Both curves are lines in their charts, and $C$ is covered by the two $z$-charts, with $w_2 = 1 / z'$ on $C$, so $C \cong \mathbb{P}^1$.

Along $\ell_2 = V(z', w_1)$, the term $(w_1 - z' y_1^3)^2$ has order 2, the term $w_1^{p-6} z'^{p-4}$ has order $2p - 10$, and $B_2$ has order 5. Also $y = z' w_1 y_1$ has order 2, and $\ell_2$ lies on $E_1$ and $E_2$, so $v(H) = 2 + 4 + 6 = 12$. Along $C = V(w_1, y_1)$, the term $w_1^{p-6} z'^{p-4}$ has order $p - 6$, the term $(w_1 - z' y_1^3)^2$ has order 2, and $B_2$ has order 4. Also $y$ has order 2, and $C$ lies on $E_2$ only, so $v(H) = 2 + 6 = 8$ for $p \ge 11$.

Part 3. $C$ is $V(z, y_1)$ in the chart of part 3, and $W = \{w_2 = 0\}$ meets it at the origin $P_W$. On $W$, away from $E_2$, $V(A_2) = V(z^{p-6} + y_1^6)$, which is the strict transform of $\Gamma_0$. It passes through $P_W$.

Part 4. In the $y$-chart of part 2, the chart $w_1 = y_2 t$ gives
$$A_3 = y_2^{2p-12} t^{p-6} z_1^p + (t - 1)^2, \qquad B_3 = y_2^3 t^4,$$
as in Step 1 of the proof of Proposition 12.16.51. On $E_3 = \{y_2 = 0\}$ the set $V(A_3, B_3)$ is $\ell_3 = V(y_2, t - 1)$, and on $E_2 = \{t = 0\}$, $A_3 = 1$. The chart $y_2 = w_1 s$ gives $A_3 = w_1^{2p-12} s^{p-4} z_1^p + (1 - s)^2$, and over 0 it meets $V(A_3, B_3)$ only in points of $\ell_3$ with $s = 1$. In the $z$-chart of part 2, the chart $w_1 = z' T$ gives
$$A_3 = z'^{2p-12} T^{p-6} + (T - y_1^3)^2, \qquad B_3 = z'^3 T^4,$$
with $E_3 = \{z' = 0\}$, $E_2 = \{T = 0\}$ and $Y = \{y_1 = 0\}$. On $E_3$, $V(A_3, B_3)$ is the curve $V(z', T - y_1^3)$, which is $\ell_3$ again. On $E_2$, $A_3 = y_1^6$, so we get $V(T, y_1)$, which is $C'$. These meet at the origin $Q$. The chart $z' = w_1 z''$ gives $A_3 = w_1^{2p-12} z''^{p-4} + (1 - z'' y_1^3)^2$ and $B_3 = z'' w_1^3$, and over 0 it meets $V(A_3, B_3)$ only in points of $\ell_3$. The strict transform of $C$ away from $\ell_2$ is unchanged. The orders along $\ell_3$ come from the form $(t - 1)^2$ and from $y_2^3 t^4$, and $\ell_3$ lies on $E_3$ only, with $v_{\ell_2}(H) = 12$, so $v(H) = 2 + 12 = 14$. Finally $y = y_2^2 t$ has order 2 along $\ell_3$. $\square$

The two charts of part 4 that contain $\ell_3$ are related by $y_2 = z' y_1^2$, $t = T y_1^{-3}$ and $z_1 = 1 / y_1$. So $\ell_3 \cong \mathbb{P}^1$, the $y$-chart sees the points of $\ell_3$ with $y_1 \ne 0$, and the $z$-chart sees the points with $y_1$ finite. The point $Q$ is the point $y_1 = 0$, that is, $z_1 = \infty$.

For $p = 7$ the curve $C$ has $\operatorname{ord} A = 1$, and the sequence continues as in Proposition 12.16.51. From now on, until the end of Corollary 12.22.9, let $p \ge 11$.

### The curve $\ell_3$ and the point $Q$

**Lemma 12.22.7 (the curve $\ell_3$ away from $Q$).** Let $p \ge 11$. Use the chart $y = e^2 t$, $w = e^3 t^2$, $z = e^2 t z_1$ of Lemma 12.22.6, part 4, with $e = y_2$, $E_3 = \{e = 0\}$ and $E_2 = \{t = 0\}$.

1. On the open set $t \ne 0$ put $Z = t z_1$ and $S = (t - 1) t^3$. Then $(e, S, Z)$ are coordinates near $\ell_3 = V(e, S)$, and
$$A_3 = t^{-6} \big(e^{2p-12} Z^p + S^2\big), \qquad B_3 = t^4 e^3.$$
No divisor other than $E_3$ meets this open set near $\ell_3$. The chart sees all of $\ell_3$ except $Q$.
2. Blow up $\ell_3$. Then $m = 2$, $v(y) = 2$, $v(H) = 14$ and $R = 7$. In the chart $S = e S_1$ the new pair is $(e^{2p-14} Z^p + S_1^2, \, e)$ up to units, and the new divisor $E' = \{e = 0\}$ has $B$-exponent 1. In the chart $e = S e_1$, $A$ is the unit $S^{2p-14} e_1^{2p-12} Z^p + 1$ near $E'$.
3. On $E'$ the set $V(A, B)$ is the curve $D = V(e, S_1)$, and $A$ restricted to $E'$ is $S_1^2$, so all points of $D$ are bad. Blow up $D$. Then $m = 1$, $v(y) = 2$, $v(H) = 15$ and $R = \tfrac{15}{2}$. In the chart $S_1 = e S_2$ the new $B$ is a unit. In the chart $e = S_1 e_2$ the pair is
$$\big(S_1 (1 + S_1^{2p-16} e_2^{2p-14} Z^p), \ e_2\big).$$
So after these two blowups the end condition holds at every point over a neighbourhood of $\ell_3 \setminus \{Q\}$.
4. For $p = 7$ the restriction of $A$ to $E'$ in part 3 is $S_1^2 + Z^7$. This is the cusp of Step 2 of the proof of Proposition 12.16.51.

Lean: none.

Status: proved here.

*Proof.* Part 1. We have $f_0 = e^{2p} t^p z_1^p + e^{12} t^6 (t - 1)^2$ and $w^5 = e^{15} t^{10}$. The divisors $E_3$ and $E_2$ have $v(H) = 12$ and $6$, so $A_3 = f_0 / (e^{12} t^6)$ and $B_3 = w^5 / (e^{12} t^6)$, by Lemma 12.22.3, part 2. Near $t = 1$, $t^p z_1^p = Z^p$ and $t^6 (t - 1)^2 = S^2$, which gives the formula. At $t = 1$ the differentials of $S$ and $Z$ are $dt$ and $dz_1 + z_1 \, dt$, so $(e, S, Z)$ is a coordinate system. The divisors $E_1$, $Y$ and $W$ are not visible in this chart, and $E_2 = \{t = 0\}$ is away from $t = 1$. By the remark after Lemma 12.22.6, the chart sees all points of $\ell_3$ with $z_1$ finite, which is all of $\ell_3$ except $Q$.

Part 2. Along $V(e, S)$, $A$ has order $\min(2p - 12, 2) = 2$ and $B$ has order 3, so $m = 2$. Also $y = e^2 t$ has order 2, and $v(H) = 2 + 12 = 14$ by Lemma 12.22.3, part 3. The chart formulas are direct substitutions, with the unit $t^{-6}$ or $t^4$ in front.

Part 3. In the chart $S = e S_1$, $B = e$ up to a unit, and $A$ restricted to $\{e = 0\}$ is $S_1^2$, since $2p - 14 \ge 8$. So $V(A, B) \cap E' = V(e, S_1) = D$, and by Lemma 12.22.2, part 2, every point of $D$ is bad. Along $D$, $A$ has order 2 and $B$ has order 1, so $m = 1$. Also $v(y) = 2$, and $D$ lies on $E'$ only, so $v(H) = 1 + 14 = 15$. In the chart $S_1 = e S_2$, $A = e^{2p-15} Z^p + e S_2^2$ and $B = 1$. In the chart $e = S_1 e_2$, $A = (S_1^{2p-14} e_2^{2p-14} Z^p + S_1^2) / S_1$, which is the displayed form, and $B = S_1 e_2 / S_1 = e_2$. Over 0 we have $e = 0$, so $S_1 e_2 = 0$. If $A = 0$ at such a point, then the bracket $1 + S_1^{2p-16} e_2^{2p-14} Z^p$ is 1, since $2p - 16 \ge 6$, so $S_1 = 0$. There $dA$ is a unit times $dS_1$ and $dB = de_2$. These are independent, so the end condition holds. The other charts of the two blowups have no points of $V(A, B)$ over 0, as shown. Part 4 is the same computation with $2p - 14 = 0$. $\square$

**Lemma 12.22.8 (the point $Q$ and the curve $C$).** Let $p \ge 11$. Use the chart $w_1 = z' T$ of Lemma 12.22.6, part 4, with $e = z'$ and $Y = y_1$, so that
$$A_3 = e^{\alpha} T^{p-6} + (T - Y^3)^2, \qquad B_3 = e^3 T^4, \qquad \alpha = 2p - 12,$$
with $E_3 = \{e = 0\}$, $E_2 = \{T = 0\}$ and $Y = \{Y = 0\}$. Put $\beta = 3p - 24$. Here $C' = V(T, Y)$ and $\ell_3 = V(e, T - Y^3)$, and $Q$ is the origin. The following centers, blown up in this order, give the end condition at every point over 0 of the preimage of this chart.

1. Three times the curve "strict transform of $E_2$" $\cap$ "newest exceptional divisor": $V(T, Y)$, then $V(T_1, Y)$ with $T = Y T_1$, then $V(T_2, Y)$ with $T_1 = Y T_2$. Each time $m = 2$, and $\operatorname{ord} B = 4, 6, 8$, $v(y) = 2, 3, 4$ and $v(H) = 8, 16, 24$. In the chart $T_2 = Y T_3$, near $T_3 = 1$, the pair is
$$\big(u \, e^{\alpha} Y^{\beta} + S^2, \ e^3 Y^6\big)$$
up to units, where $S = (T_3 - 1) T_3^{-(p-7)/2}$, $u = T_3$ is a unit, and the only divisors are $E_3 = \{e = 0\}$ and the last exceptional divisor $E_9 = \{Y = 0\}$. Away from $T_3 = 1$, $A$ is a unit near $\{Y = 0\}$. In the charts $Y = T Y'$ and $Y = T_1 Y'$, $A$ is a unit near the new divisor. In the chart $Y = T_2 Y'$,
$$A = e^{\alpha} T_2^{3p-24} Y'^{2p-16} + (1 - Y')^2,$$
which is a unit near the new divisor except at the points with $Y' = 1$. These points lie in the chart $T_2 = Y T_3$, where $T_3 = 1 / Y'$, and they are treated there.
2. The curve $\ell_3 = V(e, S)$: $m = 2$, $\operatorname{ord} B = 3$, $v(y) = 2$, $v(H) = 14$ and $R = 7$. In the chart $S = e S_1$ the new pair is $(u \, e^{\alpha - 2} Y^{\beta} + S_1^2, \ e Y^6)$. In the chart $e = S e_1$, $A$ is a unit near the new divisor.
3. The curve $V(e, S_1)$: $m = 1$, $v(y) = 2$, $v(H) = 15$ and $R = \tfrac{15}{2}$. In the chart $e = S_1 e'$ the pair is $(S_1 \cdot \text{unit}, \ e' Y^6)$ near the points over 0, and the end condition holds there. In the chart $S_1 = e S_2$ the pair is $(u \, e^{\alpha - 3} Y^{\beta} + e S_2^2, \ Y^6)$, the new divisor $E_{11} = \{e = 0\}$ has $B$-exponent 0, and the bad points are the points of the curve $V(Y, S_2)$.
4. Three times the curve $V(Y, S_i)$, for $i = 2, 3, 4$, with $S_i = Y S_{i+1}$. Each time $m = 2$, and $\operatorname{ord} B = 6, 4, 2$, $v(y) = 4$, $v(H) = 26, 28, 30$ and $R = 6.5, 7, 7.5$. After the $j$-th of these blowups the pair is $(u \, e^{\alpha - 3} Y^{\beta - 2j} + e S_{j+2}^2, \ Y^{6 - 2j})$, and after the third one $B$ is a unit. In the other charts $Y = S_i Y'$, $A$ is $e$ times a unit near the points over 0, and $B$ is a monomial in $S_i$ and $Y'$ in which the exponent of $Y'$ is at least 2. The exponent of $S_i$ may be 0: in the chart $Y = S_4 Y'$ of the last blowup, $B = Y'^2$. So the end condition holds there.

Lean: none.

Status: proved here.

*Proof.* All the exponents used below are positive for $p \ge 11$, since $\alpha - 4 = 2p - 16 \ge 6$ and $\beta - 6 = 3p - 30 \ge 3$. In this chart $y = e^2 T Y$, by Lemma 12.22.6.

Part 1. Along $V(T, Y)$ the term $(T - Y^3)^2$ has order 2, the term $e^{\alpha} T^{p-6}$ has order $p - 6 \ge 5$, and $B_3$ has order 4. So $m = 2$. The function $y = e^2 T Y$ has order 2, and the curve lies on $E_2$ only among the exceptional divisors, so $v(H) = 2 + 6 = 8$. In the chart $T = Y T_1$,
$$A = e^{\alpha} Y^{p-8} T_1^{p-6} + (T_1 - Y^2)^2, \qquad B = e^3 Y^2 T_1^4.$$
Along $V(T_1, Y)$, $m = 2$ and $\operatorname{ord} B = 6$. Here $y = e^2 Y^2 T_1$ has order 3, and the curve lies on $E_2$ and on the newest divisor, which has $v(H) = 8$, so $v(H) = 2 + 6 + 8 = 16$. In the chart $T_1 = Y T_2$,
$$A = e^{\alpha} Y^{2p-16} T_2^{p-6} + (T_2 - Y)^2, \qquad B = e^3 Y^4 T_2^4.$$
Along $V(T_2, Y)$, $m = 2$ and $\operatorname{ord} B = 8$, $y = e^2 Y^3 T_2$ has order 4, and $v(H) = 2 + 6 + 16 = 24$. In the chart $T_2 = Y T_3$,
$$A = e^{\alpha} Y^{\beta} T_3^{p-6} + (T_3 - 1)^2, \qquad B = e^3 Y^6 T_3^4.$$
Near $T_3 = 1$ the function $T_3$ is a unit, and $(T_3 - 1)^2 = T_3^{p-7} S^2$ with $S$ as stated. So $A = T_3^{p-7} (T_3 \, e^{\alpha} Y^{\beta} + S^2)$, and $dS = dT_3$ at $T_3 = 1$. On $\{Y = 0\}$ and on $\{e = 0\}$, $A = (T_3 - 1)^2$, which is a unit away from $T_3 = 1$. In the chart $Y = T Y'$ of the first blowup, $A = e^{\alpha} T^{p-8} + (1 - T^2 Y'^3)^2$ after division by $T^2$, which is 1 on the new divisor $\{T = 0\}$. In the chart $Y = T_1 Y'$ of the second, $A = e^{\alpha} T_1^{2p-16} Y'^{p-8} + (1 - T_1 Y'^2)^2$, which is 1 on $\{T_1 = 0\}$. In the chart $Y = T_2 Y'$ of the third, $A$ is the displayed form, which is $(1 - Y')^2$ on $\{T_2 = 0\}$.

In these three charts there are also points over 0 off the new divisors, on $E_3 = \{e = 0\}$. They lie on the strict transform of $\ell_3$, away from $Q$, and Lemma 12.22.7 treats them. The blowups of part 1 do not change a neighbourhood of a point of $\ell_3 \setminus \{Q\}$, since their centers lie over $C'$, and $C' \cap \ell_3 = \{Q\}$.

Part 2. In the chart of $T_3$, near $T_3 = 1$, the computation is that of Lemma 12.22.7, part 2, with $Z^p$ replaced by $u \, Y^{\beta}$ and with the factor $Y^6$ in $B$. Along $V(e, S)$, $A$ has order 2 and $B$ has order 3, so $m = 2$, and the curve lies on $E_3$ and not on $E_9$, so $v(y) = 2$ and $v(H) = 2 + 12 = 14$. In the chart $e = S e_1$, $A = S^{\alpha - 2} e_1^{\alpha} Y^{\beta} u + 1$, which is 1 at the points over 0.

Part 3. Along $V(e, S_1)$, $A$ has order 2 and $B = e Y^6$ has order 1, so $m = 1$, and $v(H) = 1 + 14 = 15$. In the chart $e = S_1 e'$,
$$A = S_1 \big(1 + S_1^{\alpha - 4} e'^{\alpha - 2} Y^{\beta} u\big), \qquad B = e' Y^6.$$
A point over 0 has $S_1 e' Y = 0$, and there the bracket is 1, so $A = 0$ only where $S_1 = 0$. At such a point $dA$ is a unit times $dS_1$, while $dB$ is a combination of $de'$ and $dY$. So $dA \notin \bar k \cdot dB$. In the chart $S_1 = e S_2$,
$$A = u \, e^{\alpha - 3} Y^{\beta} + e S_2^2, \qquad B = Y^6.$$
At a point of $V(A, B)$ over 0 we have $Y = 0$, so $dB = 0$ and $dA = S_2^2 \, de + 2 e S_2 \, dS_2$, since $\beta \ge 2$. This is 0 exactly when $S_2 = 0$. So the bad points are the points of $V(Y, S_2)$.

Part 4. In the chart $S_{j+1} = Y S_{j+2}$ of the $j$-th blowup, the term $e S_{j+1}^2$ becomes $Y^2 e S_{j+2}^2$, and division by $Y^2$ gives the stated pair. Along $V(Y, S_{j+1})$, $A$ has order 2 because $\beta - 2j + 2 \ge 3$, and $B$ has order $8 - 2j$, so $m = 2$. Here $y = e_0^2 T_3 Y^4$, where $e_0$ is the coordinate $e$ of part 2, which is a unit along the curve. So $v(y) = 4$. The curve of the first of these blowups lies on $E_9$ only, with $v(H) = 24$, so its value is $2 + 24 = 26$. Each later curve lies on the newest divisor only, so the values are $28$ and $30$. In the chart $Y = S_{j+1} Y'$ of the $j$-th blowup,
$$A = e \big(1 + u \, e^{\alpha - 4} S_{j+1}^{\beta - 2j} Y'^{\beta - 2j + 2}\big), \qquad B = S_{j+1}^{6 - 2j} Y'^{8 - 2j}.$$
At the points over 0 the bracket is 1, so $A = e \cdot$ unit and $dA$ is a unit times $de$. The exponent $8 - 2j$ of $Y'$ is at least 2, so $dB = 0$ wherever $B = 0$, and the end condition holds. $\square$

**Corollary 12.22.9 (reduction to the point $P_W$).** Let $p \ge 11$. Blow up, in this order, the origin, $\ell_1$, $\ell_2$, $C'$, and then the centers of Lemma 12.22.8, parts 1 to 4, after $C'$. Then the end condition holds at every closed point over 0 whose image in $V_2$ is not $P_W$. All these centers are admissible, and their values are those of the table below.

Lean: none.

Status: proved here.

*Proof.* By Lemma 12.22.6, the set $V(A_2, B_2)$ over 0 is $\ell_2 \cup C$, and at a point over 0 outside this set, $A_2$ or $B_2$ does not vanish. Such a point is not changed by the later blowups, whose centers lie over $\ell_2 \cup C$. A point over $\ell_2 \cup C$ maps, after the blowup of $\ell_2$, to a point of $E_3$ or of $C'$. By Lemma 12.22.6, part 4, the points of $V(A_3, B_3)$ over 0 lie on $\ell_3 \cup C'$. Lemma 12.22.7 treats a neighbourhood of each point of $\ell_3 \setminus \{Q\}$, which the centers over $C'$ do not change. The chart of Lemma 12.22.8 contains $Q$ and all points of $C'$ except the point over $P_W$, because $e = z' = 1 / w_2$ on $C'$. Lemma 12.22.8 treats the preimage of this chart. The curves $\ell_3$ and $V(e, S_1)$ in the two lemmas are the same global curves. Each center is a regular curve: it is a coordinate line in each chart, so it is the intersection of two regular divisors meeting transversally, or of a divisor with the smooth surface $\{S_i = 0\}$. Each lies in $V(A, B)$ and over 0, as the chart formulas show. $\square$

The centers of Corollary 12.22.9, together with one center over $P_W$, form the common beginning of all the computer runs of Proposition 12.22.12 for $p \ge 13$. We number the steps as the runs do. The program counts the blowup of $\ell_2$ and of $C'$ as one step 3, which we split into 3a and 3b, and it has three empty steps 4 to 6. The center of step 7 is the curve $E_{3b} \cap W$, which lies over $P_W$. Its values come from Lemma 12.22.11 below.

| step | center | $m$ $(\operatorname{ord} A, \operatorname{ord} B)$ | $v(y)$ | $v(H)$ | ratio |
|---|---|---|---|---|---|
| 1 | the origin | 4 (4, 5) | 1 | 4 | 4 |
| 2 | $\ell_1 = E_1 \cap W$ | 2 (2, 6) | 1 | 6 | 6 |
| 3a | $\ell_2 = E_1 \cap E_2$ | 2 (2, 5) | 2 | 12 | 6 |
| 3b | $C' = E_2 \cap Y$ | 2 (2, 4) | 2 | 8 | 4 |
| 7 | $E_{3b} \cap W$ | 4 (4, 7) | 2 | 12 | 6 |
| 8 | $V(T_1, Y)$ | 2 (2, 6) | 3 | 16 | 5.33 |
| 9 | $V(T_2, Y)$ | 2 (2, 8) | 4 | 24 | 6 |
| 10 | $\ell_3$ | 2 (2, 3) | 2 | 14 | 7 |
| 11 | $V(e, S_1)$ on $E_{10}$ | 1 (2, 1) | 2 | 15 | 7.5 |
| 12 | $V(Y, S_2)$ | 2 (2, 6) | 4 | 26 | 6.5 |
| 13 | $V(Y, S_3)$ | 2 (2, 4) | 4 | 28 | 7 |
| 14 | $V(Y, S_4)$ | 2 (2, 2) | 4 | 30 | 7.5 |

For $p = 11$ the table is the same except at step 7, where $(\operatorname{ord} A, \operatorname{ord} B) = (3, 7)$, $m = 3$ and $v(H) = 11$. This agrees with the table of Proposition 12.16.51 for $p = 11$, whose steps 3 to 12 are the steps 3a, 3b and 7 to 14 above. For $p = 7$ the steps are different from step 3b on, because $C$ has $\operatorname{ord} A = 1$.

### Toric divisors and the corner chart

Near $P_W$ the problem is toric up to the curve $\{w^2 = y^3\}$. All centers so far, except $\ell_3$ and the curves after it, are orbit closures of the torus $\mathbb{G}_m^3$ acting on $V$ by scaling $y$, $w$ and $z$. We use the language of toric varieties [Ful93]. A *ray* is a primitive vector $\rho = (a, b, c)$ with $a, b, c \ge 0$, which we read as a weight on $(y, w, z)$. The rays $e_y = (1, 0, 0)$, $e_w = (0, 1, 0)$ and $e_z = (0, 0, 1)$ belong to the strict transforms of $Y$, $W$ and $\{z = 0\}$. For a monomial $y^i w^j z^l$ put $\langle y^i w^j z^l, \rho \rangle = ia + jb + lc$, and put
$$\operatorname{vf}(N, \rho) = \min(Nc, 4b, 2b + 3a, 6a), \qquad \operatorname{bexp}(N, \rho) = 5b - \operatorname{vf}(N, \rho).$$
A regular fan $\Sigma$ that refines the positive octant gives a toric modification $V_\Sigma \to V$. On the chart of a regular cone $\sigma$ with rays $\rho_1, \rho_2, \rho_3$ and coordinates $u_1, u_2, u_3$, a monomial $m$ pulls back to $\prod_i u_i^{\langle m, \rho_i \rangle}$.

**Lemma 12.22.10 (toric divisors).** Let $k$ be a field of characteristic $p \ge 7$, let $\Sigma$ be obtained from the positive octant by stellar subdivisions along cones whose orbit closures lie in $V(A, B)$ over 0, and let $\nu = (a, b, c)$ be a ray of $\Sigma$ with $a, b, c > 0$.

1. On the chart of a cone $\sigma$ of $\Sigma$,
$$A_\sigma = \sum_m \operatorname{coef}(m) \prod_i u_i^{\langle m, \rho_i \rangle - \operatorname{vf}(p, \rho_i)}, \qquad B_\sigma = \prod_i u_i^{\operatorname{bexp}(p, \rho_i)},$$
where $m$ runs over $z^p, w^4, w^2 y^3, y^6$, with coefficients $1, 1, -2, 1$. So $v_\nu(H) = \operatorname{vf}(p, \nu) = \min(pc, 4b, 6a)$, the divisor $E_\nu$ has $A$-exponent 0 and $B$-exponent $\operatorname{bexp}(p, \nu) \ge b \ge 1$, and $R_\nu \le 6$. Along the orbit closure of a face $\tau$ of $\sigma$, $\operatorname{ord} A_\sigma = \operatorname{vf}(p, \sum_{\rho \in \tau} \rho) - \sum_{\rho \in \tau} \operatorname{vf}(p, \rho)$ and $\operatorname{ord} B_\sigma = \sum_{\rho \in \tau} \operatorname{bexp}(p, \rho)$.
2. The restriction of $A_\sigma$ to the open orbit of $E_\nu$ is the initial form of $f_0$ for $\nu$. If $\nu$ is not on the *cusp plane* $2b = 3a$, or if $\nu = (2k, 3k, c)$ is on it with $pc \le 12k$, the open orbit of $E_\nu$ contains no bad point. If $\nu = (2k, 3k, c)$ with $pc > 12k$, put $\alpha = pc - 12k$. Then the points of $V(A, B)$ in the open orbit of $E_\nu$ form the curve $\{\chi = 1\}$, with $\chi = w^2 / y^3$. This curve is the intersection of $E_\nu$ with the strict transform of $\{w^2 = y^3\}$. Its points are bad if and only if $\alpha \ge 2$, that is, $pc \ge 12k + 2$. For $\alpha = 1$ the restriction of $A$ to $E_\nu$ is a square along the curve, but $A$ itself is regular along it.
3. (The corner chart.) A regular cone that contains $e_y$ and $e_w$ has the form $\{e_y, e_w, \nu\}$ with $\nu = (a, b, 1)$. Its chart is $y = t_1 t_3^a$, $w = t_2 t_3^b$, $z = t_3$, and its *corner* is the point $t_1 = t_2 = t_3 = 0$, where the strict transform of the $z$-axis meets $E_\nu$. If $p < \min(4b, 6a)$, the corner is not in $V(A)$. If $p > \min(4b, 6a)$, the corner is in $V(A, B)$, $B$ has order at least 5 there, and the end condition holds at the corner if and only if $\min(4b, 6a) = p - 1$. The smallest ray $(a, b, 1)$ whose corner is not in $V(A)$ is $(\lceil p/6 \rceil, \lceil p/4 \rceil, 1)$, and $(a, b)$ is
$$\Big(\tfrac{p+5}{6}, \tfrac{p+3}{4}\Big), \quad \Big(\tfrac{p+1}{6}, \tfrac{p+3}{4}\Big), \quad \Big(\tfrac{p+5}{6}, \tfrac{p+1}{4}\Big), \quad \Big(\tfrac{p+1}{6}, \tfrac{p+1}{4}\Big)$$
for $p \equiv 1, 5, 7, 11 \pmod{12}$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The divisor $E_\rho$ of a ray $\rho$ is the divisor $\{u_\rho = 0\}$ of each chart that contains $\rho$, and the order of a monomial $m$ along it is $\langle m, \rho \rangle$. The four monomials of $f_0$ have distinct exponents, so the order of $f_0$ along $E_\rho$ is the minimum of their orders, which is $\operatorname{vf}(p, \rho)$. Since $2b + 3a \ge \min(4b, 6a)$, this is $\min(pc, 4b, 6a)$. The order of $w^5$ is $5b \ge 4b \ge \operatorname{vf}(p, \rho)$. So $v_\rho(H) = \operatorname{vf}(p, \rho)$ by Lemma 12.22.3, part 1, and Lemma 12.22.3, part 2, gives $A_\sigma$ and $B_\sigma$. For $e_y$, $e_w$ and $e_z$ we have $\operatorname{vf} = 0$, which matches the fact that these divisors are not exceptional. Then $\operatorname{bexp}(p, \nu) = 5b - \operatorname{vf}(p, \nu) \ge b$, and $R_\nu \le 6$ by Theorem 12.22.4. Along the orbit closure of $\tau$, which is the set where the $u_\rho$ with $\rho \in \tau$ vanish, the order of a sum of monomials is the least sum of their exponents in these coordinates. For $A_\sigma$ this is $\min_m \langle m, \sum_{\rho \in \tau} \rho \rangle - \sum_{\rho \in \tau} \operatorname{vf}(p, \rho)$.

Part 2. On the chart of a cone $\sigma \ni \nu$, the restriction of $A_\sigma$ to $\{u_\nu = 0\}$ is the sum of the terms with $\langle m, \nu \rangle = \operatorname{vf}(p, \nu)$, which is the initial form. Off the cusp plane, $w^4$, $w^2 y^3$ and $y^6$ do not all have the same value, since $4b = 2b + 3a$ and $6a = 2b + 3a$ both mean $2b = 3a$. So the initial form is a monomial, or one of the binomials $z^p + w^4$ and $z^p + y^6$. A monomial is a unit on the open orbit. In the binomial case, on the open orbit of $E_\nu$, which is a 2-dimensional torus, $A$ is a unit times $1 + \chi'$, where $\chi'$ is the character $(0, -4, p)$ or $(-6, 0, p)$. These vectors are primitive, and they lie in the saturated lattice $\nu^\perp$, so $\chi'$ is a primitive character of the torus of $E_\nu$. A primitive character $\chi'$ is part of a basis of the character lattice, so it is a coordinate of the torus, and $1 + \chi'$ has nonzero differential in every characteristic. So $A|_{E_\nu}$ is smooth at its zeros. Then $A$ is smooth there, and, if $B$ has order 1, $A$ restricted to $E_\nu = V(B)$ is smooth. By Lemma 12.22.2 there is no bad point.

On the cusp plane, $\nu = (2k, 3k, c)$, the three monomials $w^4$, $w^2 y^3$ and $y^6$ have value $12k$, and the character $\chi = (-3, 2, 0)$ is orthogonal to $\nu$. Write $f_0 = z^p + y^6 (\chi - 1)^2$. If $pc < 12k$, the initial form is $z^p$ and $A$ is a unit on the open orbit. If $pc > 12k$, then on the chart of a cone $\{\nu, \rho', \rho''\}$, near a point of the open orbit of $E_\nu$,
$$A = M_1 t^{\alpha} + M_2 (\chi - 1)^2, \qquad B = M_3 t^{3k},$$
where $t = u_\nu$ and $M_1, M_2, M_3$ are monomials in $u_{\rho'}$ and $u_{\rho''}$, so units on the open orbit. Here $\operatorname{bexp}(p, \nu) = 15k - 12k = 3k \ge 3$. The character $\chi$ is primitive, so as above $s = \chi - 1$ is a coordinate of the torus of $E_\nu$ near $\{\chi = 1\}$, and $(t, s, \zeta)$ are local coordinates for a second torus coordinate $\zeta$. So $A = M_2 (v t^{\alpha} + s^2)$ with $v = M_1 / M_2$ a unit, and $B$ is a unit times $t^{3k}$. The set $V(A, B)$ in the open orbit is $\{t = s = 0\}$. There $\operatorname{ord} B \ge 3$, so by Lemma 12.22.2 a point is bad if and only if $dA = 0$ there. If $\alpha \ge 2$, then $dA = 0$ on $\{t = s = 0\}$. If $\alpha = 1$, then $dA = M_2 v \, dt \ne 0$. If $pc = 12k$, all four monomials are initial. Then $A|_{E_\nu} = y^6 (\chi_1 + (\chi - 1)^2)$ with $\chi_1 = (-6, 0, p)$, and $\chi_1$ and $\chi$ form a basis of $\nu^\perp$, because their cross product is $-(2p, 3p, 12)$ and $\nu = (2p, 3p, 12)$ is primitive. So $\{\chi_1 + (\chi - 1)^2 = 0\}$ is the graph of a function of the coordinate $\chi$ on the torus, hence smooth, and as in the binomial case there is no bad point. On the cusp plane the condition $pc = 12k$ with $\nu$ primitive forces $\nu = (2p, 3p, 12)$, which is the only ray where all four monomials are initial.

Part 3. A regular cone containing $e_y$ and $e_w$ has a third ray $\nu$ with determinant $\pm c$, so $c = 1$. Put $\mu = \min(p, 4b, 2b + 3a, 6a)$. Then
$$A = t_3^{p - \mu} + t_3^{4b - \mu} t_2^4 - 2 t_3^{2b + 3a - \mu} t_2^2 t_1^3 + t_3^{6a - \mu} t_1^6, \qquad B = t_3^{5b - \mu} t_2^5.$$
At the corner, the last three terms vanish, and they have degree at least 4 in $(t_1, t_2, t_3)$. Since $2b + 3a \ge \min(4b, 6a)$, $\mu = \min(p, 4b, 6a)$, and $p \ne 4b, 6a$ because $p$ is an odd prime greater than 3. If $p < \min(4b, 6a)$, then $\mu = p$ and $A$ is 1 at the corner. If $p > \min(4b, 6a)$, then $A$ vanishes at the corner, and $B$ has order at least 5 there because of $t_2^5$. The only possible linear term of $A$ at the corner is $t_3^{p - \mu}$. So $A$ is smooth at the corner if and only if $p - \mu = 1$, and by Lemma 12.22.2 this is the end condition. Finally, $p < 6a$ and $p < 4b$ mean $a \ge \lceil p/6 \rceil$ and $b \ge \lceil p/4 \rceil$, and the table lists these values. $\square$

The corner chart of Lemma 12.22.10, part 3, also shows the role of $\Gamma_0$. The strict transform of $\Gamma_0$ is $V(t_2, \ t_3^{p-\mu} + t_3^{6a - \mu} t_1^6)$, and for $p > 6a$ it runs through the corner.

**Lemma 12.22.11 (the corner identity).** Let $p \ge 13$. Blow up, in this order, the origin, $\ell_1 = E_1 \cap W$, $C = E_2 \cap Y$ and $E_C \cap W$, where $E_C$ is the exceptional divisor of $C$. These are the steps 1, 2, 3b and 7 of the table after Corollary 12.22.9, with the rays $(1, 1, 1)$, $(1, 2, 1)$, $(2, 2, 1)$ and $(2, 3, 1)$. The blowup of $\ell_2$ in step 3a does not meet the chart below. In the chart $y = Z^2 Y'$, $w = Z^3 W'$, $z = Z$ of the cone $\{e_y, e_w, (2, 3, 1)\}$,
$$A = Z^{p-12} + (W'^2 - Y'^3)^2, \qquad B = Z^3 W'^5,$$
with $E = \{Z = 0\}$ the last exceptional divisor, of $B$-exponent 3, $W = \{W' = 0\}$ and $Y = \{Y' = 0\}$.

Lean: none.

Status: proved here.

*Proof.* The stellar subdivisions at $\{e_y, e_w, e_z\}$, at $\{(1,1,1), e_w\}$, at $\{(1,2,1), e_y\}$ and at $\{(2,2,1), e_w\}$ give the rays $(1,1,1)$, $(1,2,1)$, $(2,2,1)$ and $(2,3,1)$. The last subdivision splits the cone $\{e_y, e_w, (2,2,1)\}$ and produces the cone $\{e_y, e_w, (2,3,1)\}$. The cone $\{(1,1,1), (1,2,1)\}$ of $\ell_2$ is not a face of it. In the chart, $f_0 = Z^p + Z^{12} (W'^2 - Y'^3)^2$ and $w^5 = Z^{15} W'^5$, and $\operatorname{vf}(p, (2,3,1)) = \min(p, 12) = 12$ for $p \ge 13$. Lemma 12.22.10, part 1, gives $A$ and $B$. The centers lie in $V(A, B)$ and over 0. By Lemma 12.22.10, part 1, their orders are $(4, 5)$, $(2, 6)$, $(2, 4)$ and $(\min(p, 12) - 8, 2 + 5) = (4, 7)$, so $m = 4, 2, 2, 4$. For step 7, $v(y) = 2$ and $v(H) = \operatorname{vf}(p, (2,3,1)) = 12$. $\square$

So the corner chart is the original problem with $p$ replaced by $n = p - 12$, except that $B$ has the extra factor $E^3$. The extra factor matters. The curve $\{Z = 0, \ W'^2 = Y'^3\}$ on $E$ lies over 0, and by Lemma 12.22.10, part 2, at the ray $(2, 3, 1)$ with $\alpha = p - 12$, it is a curve of bad points if $p \ge 14$. For $p = 13$ it is not bad, and $A = Z + (W'^2 - Y'^3)^2$ is regular. If one repeats the four toric steps in each new corner chart, the exponent runs through $p, p - 12, p - 24, \ldots$, and stops at the residue $n \in \{1, 5, 7, 11\}$ of $p$ modulo 12. At each level with remaining exponent $n \ge 2$ there is one double cusp curve of $B$-exponent at least 3 through the corner. For $n = 1$ the corner is regular for $A$, by Lemma 12.22.10, part 3. This explains why $p \bmod 12$ should matter. Lemma 12.22.11 by itself does not prove that each level can be finished by a fixed pattern.

### Computer runs for $13 \le p \le 31$

**Proposition 12.22.12 (K1 for case (R) with $b \ge 8$, for $13 \le p \le 31$).** Let $p \in \{13, 17, 19, 23, 29, 31\}$, and let $k$ be a perfect field of characteristic $p$. There is a finishing sequence defined over $\mathbb{F}_p$ whose centers are regular curves and points over 0, and every component $c$ of every center has $R_c \le \tfrac{15}{2}$. So K1 holds in the strong form for $(\mathbb{A}^4_k, (F, x^a y^b))$ for all $a \ge 1$ and $b \ge 8$.

Lean: none.

Status: proved here, given Theorem 12.16.27, and with a computer verification of the charts (Singular over $\mathbb{F}_p$; two certificates for $p = 13, 17, 19, 23$ and one for $p = 29, 31$).

*Proof.* By Corollary 12.22.5 and Remark (1) after it, it is enough to give a finishing sequence over $\mathbb{F}_p$ with all ratios at most $\tfrac{15}{2}$. The sequences were found by a search program and then certified.

*The search.* The search program is the program of Proposition 12.16.51, unchanged. It begins with six fixed steps and then chooses each center by a greedy rule: a class of bad curves with the largest order of $A$, else a class of curves of $V(A, B)$, else a set of special points. For $p \le 23$ it stops within 40 such steps, and for $p = 29$ and $31$ it needs a longer run of up to 150 steps. The search program keeps only the charts where the bad set is not empty, so it is not a certificate: a later center may pass through a chart that it has dropped (Remark (4) after Proposition 12.16.51).

*The first certificate.* A second program reads from the search log only the rule chosen at each step, and replays it with the full-cover engine of the referee of Proposition 12.16.51. The rules are intrinsic: a class of bad curves is the set of components of the bad set lying on a given set of divisors, and the special points are the isolated points of the bad set, its singular points, the meeting points of two of its curves, and the points where one of its curves is tangent to a divisor or meets two divisors. So the pieces found chart by chart glue to a closed subscheme. The engine works as in Step 3 of the proof of Proposition 12.16.51. It keeps every chart that meets the fibre over 0. It splits a chart only into a checked cover $D(\alpha) \cup D(\delta)$ with $V(\alpha, \delta)$ empty. It checks each piece of each center: the piece lies in $V(A, B)$ and over 0, it is regular, a point piece is a rational point, and the pieces of one step are disjoint. It checks normal crossings of all divisors at each step. It computes $v(H)$ directly as $\min(v(f_0), 5 v(w))$ (Lemma 12.22.3) and compares it with the bookkeeping identity at every piece. At the end it tests $A_N + x B_N$ by the Jacobian criterion in $\mathbb{F}_p[x, a, b, c]$ over the whole fibre, with $x$ free, and it checks that the bad set is empty and that a common factor of $A_N$ and $B_N$ is a unit of the chart.

*The second certificate.* For $p = 13, 17, 19, 23$ a third program, written independently by a referee, replays the runs again. It shares no code with the other programs. It takes from the search log only the name of the rule at each step. It moves a point center to the origin by a checked translation, and it straightens a curve that is not a coordinate line by a checked translation or by a checked unimodular change of torus coordinates on an open cover. At each piece it checks the same properties as above, except normal crossings, which Theorem 12.16.27 does not need, and it also checks the order condition $8 v(y) > v(H)$. At the end it runs the same Jacobian test and the same common factor test. For $p = 17$ the final test of one chart did not finish in 40 minutes. The program then divides $A_N$ and $B_N$ by the same power of an inverted variable, which divides $A_N + x B_N$ by a unit, and replaces the fibre ideal by the radical of its saturation, which has the same zero set. With these two exact changes all 149 final charts pass. For $p = 17$ the separate test that the bad set is empty ran on 73 of the 149 charts, and all passed. This test is not needed once the Jacobian test passes, by Lemma 12.16.49, part 4.

The results are in the table. A "piece" is one component of a center in one chart, so a center is counted once in each chart where it is blown up.

| $p$ | $p \bmod 12$ | steps | pieces | final charts | final test | max ratio | second certificate |
|---|---|---|---|---|---|---|---|
| 13 | 1 | 21 | 57 | 72 | pass | 7.5 | pass, same numbers |
| 17 | 5 | 31 | 116 | 149 | pass | 7.5 | pass, same numbers |
| 19 | 7 | 31 | 98 | 131 | pass | 7.5 | pass, same numbers |
| 23 | 11 | 40 | 149 | 187 | pass | 7.5 | pass, same numbers |
| 29 | 5 | 58 | 230 | 308 | pass | 7.5 | not run |
| 31 | 7 | 49 | 189 | 215 | pass | 7.5 | not run |

Here "steps" counts the steps of the search program, with the empty steps 4 to 6. In each run the first certificate flags one fact and nothing else: at step 3 the curves $\ell_2$ and $C$ meet at one point. The step is two blowups, 3a and 3b, as in the table after Corollary 12.22.9, and the program blows up $C'$ after $\ell_2$, so this is not an error. For $p = 13, 17, 19, 23$ the two certificates give the same multiset of values $(\operatorname{ord} A, \operatorname{ord} B, m, v(y), v(H))$ at each step. Each emptiness test is a Gröbner basis computation over $\mathbb{F}_p$. So each statement is certified over $\bar{\mathbb{F}}_p$, and Corollary 12.22.5 with Remark (1) after it gives the conclusion over $k$. $\square$

*Remarks.* (1) Steps 1 to 14 of all six runs are the steps of the table after Corollary 12.22.9. After step 14 the runs differ, and the order of the centers comes from the greedy rule, not from a structure in $p$. Some later centers have large $v(y)$, up to 62 for $p = 23$ and 116 for $p = 29$, so no bound on $v(y)$ independent of $p$ is visible, with ratios close to $\tfrac{15}{2}$, such as $418/56$ and $465/62$ for $p = 23$. (2) A few centers have $p \mid v(y)$, so Theorem 12.22.4 does not bound their ratio. For $p = 17$ the pairs $(v(y), v(H))$ are $(17, 102)$, $(34, 204)$, $(34, 254)$ and $(34, 255)$, and for $p = 19$ the pair is $(38, 228)$. Their ratios are at most $\tfrac{15}{2}$ by the direct computation. (3) The full cover finds pieces of the same global centers in charts that the search program had dropped. For $p = 17$ one such piece, at step 31, has values that the search log does not show at that step: a curve with $m = 1$, $v(y) = 52$ and $v(H) = 390$, so with ratio $\tfrac{15}{2}$. This does not change the maximum.

### Exercises

1. Let $v$ be the monomial valuation with weights $(a, b, c)$ on $(y, w, z)$. Show that $v(f_0) = \min(pc, 4b, 6a)$ and $R \le 6$, and show that $v$ never satisfies condition (3) of Theorem 12.22.4. Hint: the value of a sum of distinct monomials is the minimum of their values, and $2b + 3a \ge \min(4b, 6a)$ by convexity.
2. In the chart $w = y w_1$, $z = y z_1$ of the blowup of the origin, compute $A_1$ and $B_1$, and check that the only curve of $V(A_1, B_1)$ over 0 is $\ell_1$, with $m = 2$. Hint: $A_1 = y^{p-4} z_1^p + (w_1^2 - y)^2$.
3. Check the formula $A = e^{\alpha} T_2^{3p-24} Y'^{2p-16} + (1 - Y')^2$ in the chart $Y = T_2 Y'$ of Lemma 12.22.8, part 1, and show that the zero at $Y' = 1$ on the new divisor is the point $T_3 = 1$ of the other chart. Hint: substitute $T_2 = Y T_3$ and $Y = T_2 Y'$, and compare.
4. Let $p = 13$ and $\nu = (2, 3, 1)$. Use Lemma 12.22.11 to show that the curve $\{Z = 0, \ W'^2 = Y'^3\}$ on $E_\nu$ contains no bad point, and explain why this agrees with Lemma 12.22.10, part 2. Hint: $A = Z + (W'^2 - Y'^3)^2$ has $dA = dZ$ along the curve.
5. Show that a primitive vector $n \in \mathbb{Z}^2$ gives a character $\chi$ of $\mathbb{G}_m^2$ such that $1 + \chi$ is smooth in every characteristic. Show that this fails for $n = (p, 0)$ in characteristic $p$. Hint: extend $n$ to a basis of $\mathbb{Z}^2$; for $(p, 0)$, $1 + \chi = (1 + t_1)^p$.
6. Show that the bound $\tfrac{15}{2}$ of Theorem 12.22.4 is attained by a center of the table after Corollary 12.22.9 with $v(y) = 2$, and check that condition (2) of Theorem 12.22.4 fails for it. Explain why this does not contradict the theorem. Hint: step 11 has $v(H) = 15$ and $v(y) = 2$, and $p \nmid 2$; the theorem needs the strict inequality $R > \tfrac{15}{2}$.

### What this section does not prove

- It gives no finishing sequence for a prime $p \ge 37$. Proposition 12.22.12 covers only the primes $13 \le p \le 31$.
- It gives no result for $b \le 7$, except through Section 12.16 for $p = 7$. By Remark (2) after Corollary 12.22.5, product centers cannot give $b \le 7$.
- It does not prove that the corner identity of Lemma 12.22.11 gives a terminating recursion. That needs the finishing of each level, which is not done here.
- The greedy sequences of Proposition 12.22.12 follow no formula in $p$, and we make no claim that they have one.

### Status

- Lemmas 12.22.2, 12.22.3, 12.22.6, 12.22.7, 12.22.8, 12.22.10 and 12.22.11, Theorem 12.22.4 and Corollary 12.22.9 are proved here by hand, for the primes stated in each. Corollary 12.22.5 is proved here, given Theorem 12.16.27.
- Proposition 12.22.12 is proved here, given Theorem 12.16.27, with a computer verification of the charts. For $p = 13, 17, 19, 23$ two independent programs certify the sequences. For $p = 29$ and $31$ one program certifies them.
- The results come from a research note of this project on the core of case (R), Section 11, and from its referee report. While we checked it, we corrected these points. (1) In Lemma 12.22.8, part 1, one chart of the third blowup is not a unit near the new divisor at $Y' = 1$. That point lies in the chart of $T_3$. (2) In Lemma 12.22.8, part 4, the exponent of $S_4$ in $B$ is 0 in the last chart, and only the exponent of $Y'$ is at least 2. (3) The note took the base locus after two blowups from the computer runs. Lemma 12.22.6 proves it by hand for every $p \ge 7$. (4) The note said that $\ell_3$ is not a permitted center at $Q$ because it is tangent to $E_2$ there. Theorem 12.16.27 does not ask for normal crossings, so we only say that the sequence does not blow it up at that stage. (5) The note said that the cusp curve on $E_\nu$ is bad whenever $pc > 12k$. It is bad only for $pc \ge 12k + 2$ (Lemma 12.22.10, part 2), and so the curve at the corner of Lemma 12.22.11 is not bad for $p = 13$. (6) The lower bound $b \ge 8$ holds only for sequences of product centers (Remark (2) after Corollary 12.22.5).

### Reproducibility

All computations used Singular 4.4.1, installed with micromamba from conda-forge, over $\mathbb{F}_p$. The programs are Python scripts that call Singular, and they were run on a server, one process at a time.

- The search: `c14_engine.py` (the chart engine of Proposition 12.16.51, with the path of Singular in the variable `SING`), `c15_script.py` (the driver with the script `try2`: six fixed steps and up to 40 greedy steps) and `c16_longrun.py` (the same driver with the script `try3`, up to 150 greedy steps, used for $p = 29$ and $31$). Usage: `python3 c16_longrun.py 29 try3`, run from the folder of the scripts, because it imports `c15_script`.
- The first certificate: `c18_fullcover.py` replays the rules of a search log with the engine `ref2_engine.py` of the referee of Proposition 12.16.51. Usage: `python3 c18_fullcover.py 13 c16_try2_p13.log`, with the environment variable `SING` set to the Singular binary. It prints the data of each piece, the final test and the list of problems, and it writes a JSON log. `c17_ratio_check.py` reads a log and prints the number of steps and pieces, the maximal ratio and the centers with $p \mid v(y)$.
- The second certificate: `indep.py` of the referee of Section 11 of the note, for $p = 13, 17, 19, 23$.
- The logs: `c16_try2_p13.log`, `c16_try2_p17.log`, `c16_try2_p19.log`, `c16_try2_p23.log`, `c16_try3_p29.log` and `c16_try3_p31.log` for the search, and `c18_p13.out` to `c18_p31.out` for the first certificate.

### Notes and references

The ratio bound and the hand computations of this section are elementary: they use only the Gauss extension of a valuation, monomial valuations and the charts of blowups. The toric language follows [Ful93]. The computer part follows the method of Proposition 12.16.51.

- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, stellar subdivisions and the charts of regular cones, in Lemmas 12.22.10 and 12.22.11.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 23.7 (a scheme smooth over a perfect field is regular), in Corollary 12.22.5.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups commute with flat base change), in Corollary 12.22.5.
