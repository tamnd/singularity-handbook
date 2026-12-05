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

The section has five steps. First, we compute the value of $H$ at the center of each blowup, and we prove that the ratio $v_c(H)/v_c(y)$ is at most $\tfrac{15}{2}$ unless the center has high contact with one curve (Lemma 12.22.3 and Theorem 12.22.4). So one sequence with the pencil condition at the end gives K1 for all $b \ge 8$ (Corollary 12.22.5). Second, we prove by hand, for every $p \ge 11$, that a fixed list of blowups, the same for all $p$, finishes the problem at every point over the origin except near one point $P_W$ (Lemmas 12.22.6 to 12.22.8 and Corollary 12.22.9). Third, we study the toric part of the problem near $P_W$ (Lemma 12.22.10), and we find a corner chart in which the problem for $p$ comes back with $p - 12$ in place of $p$ (Lemma 12.22.11). With a computer search and two independent certificates we then get K1 for $p = 13, 17, 19, 23, 29, 31$ (Proposition 12.22.12). Fourth, we define one sequence $S(p)$ for every prime $p \ge 13$: it repeats a fixed toric plan at the levels $p, p - 12, p - 24, \ldots$, and then it resolves the cusp curves by a local rule. We prove that $S(p)$ is finishing for every prime $p \ge 37$ with $p \equiv 1, 7, 8, 11, 13 \pmod{15}$ and for $p = 13, 23, 31$ (Theorem 12.22.29). For $p \equiv 2, 4, 14 \pmod{15}$ it meets three local models that it does not finish. Fifth, we finish these three models, and one more model that occurs only for $p = 17$, by explicit lists of toric blowups (Theorem 12.22.33). The sequence $S'(p)$ with these post-fixes is finishing for every prime $p \ge 13$ (Theorem 12.22.35). With Proposition 12.16.51 for $p = 7$ and $11$, this proves the main result: K1 holds in the strong form for $(F, x^a y^b)$ with $a \ge 1$ and $b \ge 8$ for every prime $p \ge 7$ (Theorem 12.22.36).

We say which parts are proved by hand and which parts use a computer. Lemmas 12.22.2 to 12.22.11 and Corollaries 12.22.5 and 12.22.9 are proved by hand. Proposition 12.22.12 is computer-assisted: its sequences were found by a program and checked by an exact chart computation, and the appendix at the end lists the programs. For the uniform sequence, Lemmas 12.22.15, 12.22.17 to 12.22.23, 12.22.25 and 12.22.28 are proved by hand. Lemma 12.22.16 and Propositions 12.22.24, 12.22.26 and 12.22.27 reduce to exact finite checks by a computer, so Theorem 12.22.29 is computer-assisted. An independent program replays $S(p)$ on a full chart cover for $p = 13, 23, 37, 41, 43, 97$. Lemmas 12.22.30 and 12.22.31 are proved by hand. Theorem 12.22.33 rests on an exact integer certificate for 110 charts and a hand argument for the unit $\lambda$, and Theorems 12.22.35 and 12.22.36 are computer-assisted. A third program replays $S'(p)$ for $p = 13, 17, 19, 23, 29, 31, 37, 47, 59, 79, 89, 107$. The appendix at the end of the section lists every program and the claim it supports.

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

Lean: `Singularity.T8KernelOneRatio.ratio_bound` (parts 1 to 3) and `Singularity.T8KernelOneRatio.not_ratio_gt_of_not_dvd` (the sentence that begins with "In particular") in `Singularity/Valuation/T8KernelOneRatio.lean` (tamnd/singularity-lean#1144). They hold for an additive valuation with values in $\mathbb{Z} \cup \{\infty\}$, a prime $p \ge 5$ and $v(y) \ge 0$, with $R > \tfrac{15}{2}$ in the form $15 v(y) < 2 v(f_0)$ and $15 v(y) < 10 v(w)$. The last sentence is `Singularity.T8KernelOneRatio.min_vf_le_six_mul` in the form $\min(\operatorname{vf}, 5 b) \le 6 a$ on the weights. That $v(f_0) = \operatorname{vf}$ for a monomial valuation is not in Lean.

Status: proved here.

*Proof.* Put $u = w^2 - y^3$. Then
$$f_0 = z^p + u^2 = (z^p + y^6) + w^2 (w^2 - 2 y^3).$$
Assume $R > \tfrac{15}{2}$. Then $5 v(w) > \tfrac{15}{2} v(y)$, which is (1). By (1), $v(w^2) > v(y^3)$. Since $p \ne 2$, the element 2 is a unit, so $v(w^2 - 2 y^3) = 3 v(y)$ and $v(w^2 (w^2 - 2 y^3)) = 2 v(w) + 3 v(y) > 6 v(y)$. Also $v(f_0) > \tfrac{15}{2} v(y) > 6 v(y)$. So
$$v(z^p + y^6) \ge \min\big(v(f_0), \, v(w^2 (w^2 - 2 y^3))\big) > 6 v(y),$$
which is (3). If $p \, v(z) \ne 6 v(y)$, then $v(z^p + y^6) = \min(p \, v(z), 6 v(y)) \le 6 v(y)$, against (3). So $p \, v(z) = 6 v(y)$. These are integers and $p$ is prime to 6, so $p$ divides $v(y)$. This is (2).

For a monomial valuation, the value of a polynomial is the minimum of the values of its monomials. So $v(f_0) = \min(pc, 4b, 2b + 3a, 6a) \le 6a$, and $R \le v(f_0) / a \le 6$. $\square$

So a center can have $R_c > \tfrac{15}{2}$ only if its valuation has high contact, in the sense of (1) to (3), with the curve $\Gamma_0 = V(w, z^p + y^6) = V(A_0, B_0)$. This curve is the base curve of the pencil spanned by $A_0$ and $B_0$. Off the origin the pencil condition holds along $\Gamma_0$, because $H$ is regular off $L$ (Example 12.16.31, part 1).

**Corollary 12.22.5 (K1 from a finishing sequence).** Let $k$ be a perfect field of characteristic $p \ge 7$. Assume that there is a finishing sequence over $k$ in which every component $c$ of every center has $R_c \le \tfrac{15}{2}$. By Theorem 12.22.4 the last condition holds for each $c$ for which one of the conditions (1) to (3) there fails, for example when $p \nmid v_c(y)$. Then K1 holds in the strong form for $(\mathbb{A}^4_k, (F, x^a y^b))$ for all $a \ge 1$ and $b \ge 8$.

Lean: part, the numbers of Remark (2) only: `Singularity.T8KernelOneRatio.not_seven_order` in `Singularity/Valuation/T8KernelOneRatio.lean` (tamnd/singularity-lean#1144) says that $v(H) = 14$ and $v(y) = 2$ give $7 v(y) > v(H)$ false and $8 v(y) > v(H)$ true. The corollary is not in Lean.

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

Lean: part 3, the formulas for $A_2$ and $B_2$ only: `Singularity.T8KernelOneCharts.chart_PW` in `Singularity/Valuation/T8KernelOneCharts.lean` (tamnd/singularity-lean#1144), for $p \ge 6$ over any commutative ring. The other parts are not in Lean.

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

Lean: part, the identities of $A$ and $B$ in the charts only, in `Singularity/Valuation/T8KernelOneCharts.lean` (tamnd/singularity-lean#1144). Part 1 is `Singularity.T8KernelOneCharts.chart_ell3` and `Singularity.T8KernelOneCharts.chart_ell3_square`, part 2 in the chart $S = e S_1$ is `Singularity.T8KernelOneCharts.chart_ell3_blowup`, and part 3 in the chart $e = S_1 e_2$ is `Singularity.T8KernelOneCharts.chart_ell3_blowup_two`. The claims on the bad points and on the other charts are not in Lean.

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

Lean: part, the formulas for $A_3$ and $B_3$ in the statement only: `Singularity.T8KernelOneCharts.chart_Q` and `Singularity.T8KernelOneCharts.chart_Q_ell2` in `Singularity/Valuation/T8KernelOneCharts.lean` (tamnd/singularity-lean#1144). Parts 1 to 4 are not in Lean.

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

Lean: part, the arithmetic only, in `Singularity/Valuation/T8KernelOneRatio.lean` and `Singularity/Valuation/T8KernelOneCharts.lean` (tamnd/singularity-lean#1144). Part 1: `Singularity.T8KernelOneRatio.vf_eq_min`, `Singularity.T8KernelOneRatio.le_bexp` and `Singularity.T8KernelOneRatio.min_vf_le_six_mul` give $\operatorname{vf}(p, \nu) = \min(p c, 4 b, 6 a)$, $\operatorname{bexp}(p, \nu) \ge b$ and $R_\nu \le 6$. Part 2: `Singularity.T8KernelOneRatio.two_le_alpha_iff` and `Singularity.T8KernelOneRatio.alpha_thirteen`, and `Singularity.T8KernelOneCharts.cusp_singular_iff` says that for $\alpha \ge 1$ the curve $s^2 + t^\alpha$ is singular at 0 if and only if $\alpha \ge 2$. Part 3, the last sentence and the table: `Singularity.T8KernelOneRatio.lt_cornerRay`, `Singularity.T8KernelOneRatio.prime_mod_twelve`, `Singularity.T8KernelOneRatio.cornerRay_one`, `Singularity.T8KernelOneRatio.cornerRay_five`, `Singularity.T8KernelOneRatio.cornerRay_seven` and `Singularity.T8KernelOneRatio.cornerRay_eleven`. The chart formulas are not in Lean.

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

Lean: `Singularity.T8KernelOneCharts.chart_corner` in `Singularity/Valuation/T8KernelOneCharts.lean` (tamnd/singularity-lean#1144), for $p \ge 12$ over any commutative ring. It gives $f_0 = Z^{12} \big(Z^{p-12} + (W'^2 - Y'^3)^2\big)$ and $w^5 = Z^{12} \cdot Z^3 W'^5$ in the corner chart.

Status: proved here.

*Proof.* The stellar subdivisions at $\{e_y, e_w, e_z\}$, at $\{(1,1,1), e_w\}$, at $\{(1,2,1), e_y\}$ and at $\{(2,2,1), e_w\}$ give the rays $(1,1,1)$, $(1,2,1)$, $(2,2,1)$ and $(2,3,1)$. The last subdivision splits the cone $\{e_y, e_w, (2,2,1)\}$ and produces the cone $\{e_y, e_w, (2,3,1)\}$. The cone $\{(1,1,1), (1,2,1)\}$ of $\ell_2$ is not a face of it. In the chart, $f_0 = Z^p + Z^{12} (W'^2 - Y'^3)^2$ and $w^5 = Z^{15} W'^5$, and $\operatorname{vf}(p, (2,3,1)) = \min(p, 12) = 12$ for $p \ge 13$. Lemma 12.22.10, part 1, gives $A$ and $B$. The centers lie in $V(A, B)$ and over 0. By Lemma 12.22.10, part 1, their orders are $(4, 5)$, $(2, 6)$, $(2, 4)$ and $(\min(p, 12) - 8, 2 + 5) = (4, 7)$, so $m = 4, 2, 2, 4$. For step 7, $v(y) = 2$ and $v(H) = \operatorname{vf}(p, (2,3,1)) = 12$. $\square$

So the corner chart is the original problem with $p$ replaced by $n = p - 12$, except that $B$ has the extra factor $E^3$. The extra factor matters. The curve $\{Z = 0, \ W'^2 = Y'^3\}$ on $E$ lies over 0, and by Lemma 12.22.10, part 2, at the ray $(2, 3, 1)$ with $\alpha = p - 12$, it is a curve of bad points if $p \ge 14$. For $p = 13$ it is not bad, and $A = Z + (W'^2 - Y'^3)^2$ is regular. If one repeats the four toric steps in each new corner chart, the exponent runs through $p, p - 12, p - 24, \ldots$, and stops at the residue $n \in \{1, 5, 7, 11\}$ of $p$ modulo 12. At each level with remaining exponent $n \ge 2$ there is one double cusp curve of $B$-exponent at least 3 through the corner. For $n = 1$ the corner is regular for $A$, by Lemma 12.22.10, part 3. This explains why $p \bmod 12$ should matter. Lemma 12.22.11 by itself does not prove that each level can be finished by a fixed pattern. Theorem 12.22.29 below does this for five classes of $p$ modulo 15, and Theorem 12.22.35 for every $p \ge 13$.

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

### The uniform sequence $S(p)$

The greedy runs of Proposition 12.22.12 do not follow a pattern in $p$. In this subsection we define one sequence $S(p)$ for every prime $p \ge 13$, by a rule, and we prove that it finishes for all $p \ge 37$ in five of the eight classes of $p$ modulo 15, and for $p = 13, 23, 31$. The idea comes from Lemma 12.22.11: near $P_W$ the problem for $p$ contains, in a corner chart, the problem for $p - 12$. So we repeat a fixed toric plan at the levels $p, p - 12, p - 24, \ldots$, and we then resolve the cusp curves on the cusp plane by a local rule.

We use the toric notation of Lemma 12.22.10. For an integer $N$ and a ray $\rho = (a, b, c)$ put
$$\operatorname{vf}(N, \rho) = \min(Nc, 4b, 2b + 3a, 6a), \qquad \operatorname{bexp}(N, \rho) = 5b - \operatorname{vf}(N, \rho).$$
For $N = p$ these are $v_\rho(H)$ and the $B$-exponent of $E_\rho$ (Lemma 12.22.10, part 1). For the *cusp plane* $\Pi = \{2b = 3a\}$, a ray on $\Pi$ has the form $\rho = (2k, 3k, c)$, and we put $\alpha(\rho) = pc - 12k$. If $\alpha(\rho) > 0$ we put $\beta(\rho) = \operatorname{bexp}(p, \rho) = 3k$. If $\alpha(\rho) < 0$ we put $\gamma(\rho) = -\alpha(\rho)$, and then $\operatorname{bexp}(p, \rho) = 15k - pc = 3k + \gamma(\rho)$. The value $\alpha(\rho) = 0$ does not occur for the rays below. We write $\chi = w^2 / y^3$ for the character $(-3, 2, 0)$, and $\operatorname{pos}(\rho) = a / c$ for a ray with $c > 0$.

**Definition 12.22.13 (the toric part $S_{\mathrm{tor}}(p)$).** Let $T$ be the linear map $T(a, b, c) = (a + 2c, b + 3c, c)$. It is unimodular, it fixes $e_y$ and $e_w$, and it maps $\Pi$ to $\Pi$. Put $\mu_j = T^j e_z = (2j, 3j, 1)$.

1. The *level 0 plan* is the list of seven stellar subdivisions
$$E1_0 = (1,1,1), \ E2_0 = (1,2,1), \ E3_0 = (2,3,2), \ C_0 = (2,2,1), \ E7_0 = (2,3,1), \ E8_0 = (3,4,2), \ E9_0 = (4,6,3),$$
at the cones $\{e_y, e_w, e_z\}$, $\{E1_0, e_w\}$, $\{E1_0, E2_0\}$, $\{E2_0, e_y\}$, $\{C_0, e_w\}$, $\{E2_0, C_0\}$ and $\{E2_0, E8_0\}$, in this order. These are the steps 1, 2, 3a, 3b, 7, 8 and 9 of the table after Corollary 12.22.9. After them the fan contains the *corner cone* $\{e_y, e_w, E7_0\} = T\{e_y, e_w, e_z\}$.
2. The *level $j$ plan* is $T^j$ applied to the level 0 plan. It is performed inside the corner cone $\{e_y, e_w, \mu_j\}$ of level $j - 1$. Its rays are $E1_j = T^j E1_0$, and so on, and its corner ray is $E7_j = \mu_{j+1}$.
3. Write $p = 12q + r$ with $r \in \{1, 5, 7, 11\}$. Then $S_{\mathrm{tor}}(p)$ performs the plans of the levels $0, 1, \ldots, q - 1$, and then a *base plan* inside the corner cone $\{e_y, e_w, \mu_q\}$:
   - $r = 1$: nothing;
   - $r = 11$: the level $q$ plan;
   - $r = 7$: the subdivisions at $E1_q$, $E2_q$, $E3_q$, $C_q$, $E8_q$ and $E9_q$ of the level $q$ plan, without $E7_q$, then the rays $G_q = E3_q + E9_q$ and $H_q = E3_q + E8_q$;
   - $r = 5$: the rays $E1_q$ and $E2_q$, then the point $K_q = E1_q + \mu_q + E2_q$ of the cone $\{E1_q, \mu_q, E2_q\}$, then the rays $E3_q$, $M_q = K_q + E3_q$ and $N_q = E1_q + E3_q$.

For example, $p = 41$ has $K_3 = (20, 30, 3)$, $M_3 = (34, 51, 5)$ and $N_3 = (21, 31, 3)$, and $p = 43$ has $G_3 = (36, 54, 5)$ and $H_3 = (29, 43, 4)$.

Lean: part, the ray sums of the examples for $p = 41$ and $p = 43$ only: `Singularity.T8KernelOneLevels.base_plans` in `Singularity/Valuation/T8KernelOneLevels.lean` (tamnd/singularity-lean#1144).

The rays of $S_{\mathrm{tor}}(p)$ on $\Pi$ with $\alpha \ge 1$ are $\mu_j$, $E3_j$ and $E9_j$, and the base rays on $\Pi$. On the rays of level $j$ we have
$$\alpha(\mu_j) = p - 12j, \quad \beta(\mu_j) = 3j; \qquad \alpha(E3_j) = 2p - 24j - 12, \quad \beta(E3_j) = 6j + 3; \qquad \alpha(E9_j) = 3p - 36j - 24, \quad \beta(E9_j) = 9j + 6.$$

**Definition 12.22.14 (D curves, crossings, transitions and the sequence $S(p)$).** Let $\Sigma$ be the fan of $S_{\mathrm{tor}}(p)$.

1. For a ray $\rho$ of $\Sigma$ on $\Pi$ with $\alpha(\rho) \ge 1$, the *D curve* $D(\rho)$ is the closure in $E_\rho$ of the curve $\{\chi = 1\}$ in the open orbit of $E_\rho$. By Lemma 12.22.10, part 2, its points are bad when $\alpha(\rho) \ge 2$, and not when $\alpha(\rho) = 1$.
2. The fan is *$\Pi$-compatible* at $\rho$ if the plane $\Pi$ is, near $\rho$, a union of two 2-dimensional cones $\{\rho, \rho'\}$ and $\{\rho, \rho''\}$ of $\Sigma$. Then $\rho'$ and $\rho''$ are the *$\Pi$-neighbours* of $\rho$, and the points $D(\rho) \cap E_{\rho'}$ and $D(\rho) \cap E_{\rho''}$ are the two *ends* of $D(\rho)$ (Lemma 12.22.17). An end on $E_{\rho'}$ is a *crossing* if $\alpha(\rho') > 0$, and a *transition* if $\alpha(\rho') < 0$.
3. The *D steps* of a ray $\rho$ with $\alpha(\rho) \ge 2$: let $(x, u)$ be the current pair, with $(x, u) = (\alpha(\rho), \beta(\rho))$ at the start. While $x \ge 2$ and $u \ge 2$, blow up the current D curve, which is the strict transform of $D(\rho)$ on the newest divisor that contains it, and replace $(x, u)$ by $(x - 2, u - 2)$. These are the *$m = 2$ steps*. After them, if $u = 1$ and $x \ge 1$, blow up the current D curve once more. This is the *$m = 1$ step*.
4. At some crossings a finite list of *local fixes* is blown up near the crossing point, before the $m = 1$ steps (*pre-fix*) or after them (*post-fix*). They are given in Proposition 12.22.26.
5. The sequence $S(p)$ is $S_{\mathrm{tor}}(p)$ followed by four phases: all $m = 2$ steps of all D curves, curve by curve in the order of increasing $\operatorname{pos}(\rho)$; all pre-fixes; all $m = 1$ steps, in the order of increasing $\operatorname{pos}(\rho)$; all post-fixes.

Lean: none.

At level $j$ the crossings are $C1_j = (\mu_j, E3_j)$, $C2_j = (E3_j, E9_j)$ and $C3_j = (E9_j, \mu_{j+1})$. At level 0, $C1$ is replaced by the crossing $(e_z, E3_0)$, because $\mu_0 = e_z$. The base plans add a few crossings and transitions, listed in Proposition 12.22.27. For the rays $E3_0$ and $E9_0$ the D steps are the steps 10 to 14 of the table after Corollary 12.22.9: $(2p - 12, 3)$ gives one $m = 2$ step and one $m = 1$ step, and $(3p - 24, 6)$ gives three $m = 2$ steps. So $S(p)$ contains all the centers of Corollary 12.22.9 and the center of step 7, and it treats the whole fibre over 0.

### The toric stage

**Lemma 12.22.15 (level shift).** For every ray $\rho = (a, b, c)$ and every $j \ge 0$,
$$\operatorname{vf}(p, T^j \rho) = \operatorname{vf}(p - 12j, \rho) + 12jc, \qquad \operatorname{bexp}(p, T^j \rho) = \operatorname{bexp}(p - 12j, \rho) + 3jc.$$
So the chart of a regular cone $T^j \sigma$ for $p$ is the chart of $\sigma$ for $N = p - 12j$, with the same $A_\sigma$, and with $B_\sigma$ multiplied by $\prod_i u_i^{3 j c_i}$, where $c_i$ is the last coordinate of the $i$-th ray of $\sigma$.

Lean: `Singularity.T8KernelOneLevels.vf_shift` and `Singularity.T8KernelOneLevels.bexp_shift` (the two formulas, for all integers $j$) and `Singularity.T8KernelOneLevels.alpha_shift` in `Singularity/Valuation/T8KernelOneLevels.lean` (tamnd/singularity-lean#1144). The claim on the charts is not in Lean.

Status: proved here.

*Proof.* We have $\langle z^p, T^j \rho \rangle = pc$, and $\langle m, T^j \rho \rangle = \langle m, \rho \rangle + 12jc$ for $m = w^4, w^2 y^3, y^6$, because $\langle m, (2, 3, 0) \rangle = 12$ for these three monomials. So $\operatorname{vf}(p, T^j \rho) = 12jc + \min((p - 12j)c, 4b, 2b + 3a, 6a)$. The $A$-exponent of $z^p$ on $T^j \rho$ is $pc - \operatorname{vf}(p, T^j \rho) = (p - 12j)c - \operatorname{vf}(p - 12j, \rho)$, and the $A$-exponent of each other monomial $m$ is $\langle m, \rho \rangle - \operatorname{vf}(p - 12j, \rho)$. These are the exponents for $N = p - 12j$ on $\rho$. For $B$, $\langle w^5, T^j \rho \rangle = 5b + 15jc$. Since $T$ is unimodular, it maps regular cones to regular cones, and the chart coordinates correspond. $\square$

For a cone $\tau$ of a fan and a chart $\sigma \supseteq \tau$, let $S(\tau)$ be the set of the monomials of $f_0$ whose $A$-exponents vanish on every ray of $\tau$. These are the monomials that are units on the orbit $O(\tau)$.

**Lemma 12.22.16 (the toric stage).** Let $p \ge 13$ be prime, and let $\Sigma$ be the fan of $S_{\mathrm{tor}}(p)$. Every center of $S_{\mathrm{tor}}(p)$ is the orbit closure of a cone of the current fan, it lies in $V(A, B)$ and over 0, and the fan stays regular. Every orbit $O(\tau)$ of $\Sigma$ over 0 satisfies the end condition at its points, except at the points of the following sets: the D curves $D(\rho)$ with $\alpha(\rho) \ge 1$, the 1-dimensional orbits $O(\{\rho, \rho'\})$ of the crossings, and the 1-dimensional orbits of the transitions. These exceptional sets behave as follows. On the orbit of a crossing, $A$ is a unit times $s^2$, so its points other than the crossing point are not in $V(A)$. On the orbit of a transition, the end condition holds at every point other than the end of the D curve. The fan is $\Pi$-compatible at every ray $\rho$ with $\alpha(\rho) \ge 1$, except at $\mu_q$ for $r = 1$, where $\alpha(\mu_q) = 1$.

Lean: none.

Status: proved here, with a finite exact computer check.

*Proof.* The maximal cones of $\Sigma$ are the cones $T^j \sigma$, with $\sigma$ a cone of the level 0 fan other than the corner cone and $0 \le j < q$, and the cones $T^q \sigma$ with $\sigma$ a cone of the base fan for $r$. By Lemma 12.22.15, the data of $T^j \sigma$ are those of $\sigma$ for $N_j = p - 12j$, with $B$ multiplied by a factor of order at least $3j$ on every orbit over 0. Every orbit over 0 has a ray with $c \ge 1$ in $\tau$, because the rays with $c = 0$ are $e_y$ and $e_w$, and $O(\{e_y, e_w\})$ is not over 0.

(a) Level 0 with $N \ge 14$. On the rays $e_z$, $E1$, $E2$, $E3$, $C$, $E7$, $E8$, $E9$ of the level 0 fan, the $A$-exponent of $z^p$ is $N$, $N - 4$, $N - 6$, $2N - 12$, $N - 8$, $N - 12$, $2N - 16$ and $3N - 24$. For $N \ge 14$ all of them are at least 2, and the minimum that defines $\operatorname{vf}(N, \rho)$ is attained by a monomial other than $z^p$, with a value that does not depend on $N$. So along every orbit over 0 the monomial $z^p$ vanishes to order at least 2. It is never a unit there, and it never gives a linear term. So the check of $O(\tau)$ does not depend on $N \ge 14$.

(b) Level 0 with $N = 13$. This is the last regular level $j = q - 1$ for $r = 1$. There the $A$-exponent of $z^p$ on $E7 = \mu_q$ is $N - 12 = 1$, and (a) fails. This case is checked separately, once with the level 0 data of $B$ (this is $p = 13$) and once with $\operatorname{ord} B \ge 3$ (this is $p = 37$). For $r = 5, 7, 11$ the last regular level has $N = 17, 19, 23$, and (a) applies.

(c) Levels $j \ge 1$. Here $\operatorname{ord} B \ge 3j \ge 3$ on every orbit over 0. So the end condition is that $A$ is smooth, by Lemma 12.22.2, and by (a) and (b) the check does not depend on $j$.

(d) The base. Here $N = r$, and $\operatorname{ord} B \ge 3q \ge 3$ on every orbit over 0. So the check is that $A$ is smooth, with the fixed data of the base fan for $r$.

In all cases $A_\sigma$ is a sum of four monomials with known exponents, and the end condition on $O(\tau)$ is decided by the following tests.

- $|S(\tau)| = 1$. Then $A$ is a unit near $O(\tau)$.
- $S(\tau) = \{z^p, w^4\}$ or $\{z^p, y^6\}$. Then $A|_{O(\tau)}$ is a unit times $1 + \chi'$, with $\chi'$ the restriction of $(0, -4, p)$ or $(-6, 0, p)$. These characters are primitive, and $\tau^\perp \cap \mathbb{Z}^3$ is saturated, so their restrictions are primitive characters of the torus $O(\tau)$, and $1 + \chi'$ is smooth (Lemma 12.22.10, part 2). For a point orbit the value is $2 \ne 0$. The test also asks that $B$ does not have order 1 there.
- $S(\tau)$ contains $w^4$, $w^2 y^3$ and $y^6$ and not $z^p$. Then every ray of $\tau$ is on $\Pi$. For $\tau = \{\rho\}$ this is the open orbit of $E_\rho$, and the points of $V(A, B)$ on it are the points of $D(\rho)$. For $\tau = \{\rho, \rho'\}$ it is a crossing or a transition. Anything else is reported as a failure.
- $S(\tau)$ is empty, so $O(\tau) \subseteq V(A)$. For a point orbit, the test asks for a ray $\rho \in \tau$ such that the sum of the coefficients of the monomials that are linear in $u_\rho$ and units in the other coordinates is not 0, so that $\partial A / \partial u_\rho \ne 0$. For an orbit of dimension 1 or 2 it asks for a ray with exactly one such monomial. If $B$ has order 1 on $O(\tau)$, the linear term must come from a ray other than the one that carries $B$.
- $\Pi$-compatibility. If a ray $\rho$ with $\alpha(\rho) \ge 1$ lies in a cone whose two other rays are on opposite sides of $\Pi$, a failure is reported, except at the corner cone $\{e_y, e_w, \mu_q\}$ for $r = 1$. There $\alpha(\mu_q) = 1$, and $A$ is regular by Lemma 12.22.10, part 3, with $N = 1$.

On the orbit of a crossing $\{\rho, \rho'\}$, the chart form of Lemma 12.22.17, part 2, gives $A = $ unit $\cdot s^2$ there, since $t = t' = 0$. On the orbit of a transition, Lemma 12.22.17, part 3, gives $A = \lambda t^\alpha + t'^\gamma s^2$, and the test asks that $\min(\alpha, \gamma) = 1$. Then $\operatorname{ord} B \ge 2$ on the orbit, and $dA$ contains $\lambda \, dt$ if $\alpha = 1$, or $s^2 \, dt'$ with $s \ne 0$ off the end if $\gamma = 1$. So the end condition holds on the orbit minus the end.

The finite list of cases is: the level 0 cones with $N \ge 14$, with the level 0 data of $B$ and with $\operatorname{ord} B \ge 3$; the same cones with $N = 13$ and both kinds of $B$-data; and the four base fans with $\operatorname{ord} B \ge 3$. All of them occur in $S_{\mathrm{tor}}(p)$ for $p = 13, 37, 41, 43, 47$, which have $r = 1, 1, 5, 7, 11$ and $q = 1, 3, 3, 3, 3$. The exact checker `toric.py` runs the tests above on every orbit over 0 for these primes, and it reports no failure. It also checks that each toric center is a face of a cone of the current fan, contained in $V(A, B)$ and over 0. The tests decide only whether an exponent is 0, 1 or at least 2, which monomials are units, and the sign of $\alpha$, so the finite check covers all $p \ge 13$. $\square$

*Remarks.* (1) The same checker reports no failure for any prime $p$ with $13 \le p \le 1500$. This is a consistency check. (2) The orbits on the strict transforms of $Y$, $W$ and $\{z = 0\}$ alone are not over 0.

### The D curves

In the next lemmas we use a *local toric structure* near an end. At a crossing or a transition $P$, the lemma below gives coordinates $(t, t', s)$ on a neighbourhood $U_P$ of $P$, with $P$ the origin. We read them as the coordinates of $\mathbb{A}^3$ with its torus, with the rays $ET = (1, 0, 0)$, $ET2 = (0, 1, 0)$ and $ES = (0, 0, 1)$. A *local center* is the orbit closure $V(\tau)$ of a cone $\tau$ of a regular fan that refines the positive octant of this structure. Its blowup is again described by charts as in Lemma 12.22.10. The surface $\{s = 0\}$ is the strict transform of $\{w^2 = y^3\}$ near $P$.

**Lemma 12.22.17 (local forms along a D curve).** Let $\rho = (2k, 3k, c)$ be a ray of $\Sigma$ on $\Pi$ with $\alpha = \alpha(\rho) \ge 1$ and $\beta = 3k$, and assume that $\Sigma$ is $\Pi$-compatible at $\rho$.

1. $D(\rho)$ is a smooth rational curve, and it meets the boundary of $E_\rho$ in two points, its two ends. At a point of $D(\rho)$ that is not an end, there are local coordinates $(t, s, \zeta)$ with $E_\rho = \{t = 0\}$ and $D(\rho) = \{t = s = 0\}$, and
$$A = \text{unit} \cdot (\lambda t^\alpha + s^2), \qquad B = \text{unit} \cdot t^\beta,$$
with $\lambda = (1 + s)^e \zeta^f$ for some integers $e$ and $f$.
2. At a crossing with an $\Pi$-neighbour $\rho'$, with the regular cone $\{\rho, \rho', \rho''\}$, there are local coordinates $(t, t', s)$ with $t = u_\rho$, $t' = u_{\rho'}$ and $s = u_{\rho''}^{\pm 1} - 1$, and
$$A = \text{unit} \cdot \big((1 + s)^e t^\alpha t'^{\alpha'} + s^2\big), \qquad B = \text{unit} \cdot t^\beta t'^{\beta'},$$
with $\alpha' = \alpha(\rho')$, $\beta' = \beta(\rho')$ and some integer $e$.
3. At a transition, the neighbour $\rho' = (2k', 3k', c')$ is on $\Pi$ with $\alpha(\rho') < 0$. With $\gamma = \gamma(\rho')$ and coordinates as in part 2,
$$A = \text{unit} \cdot \big((1 + s)^e t^\alpha + t'^\gamma s^2\big), \qquad B = \text{unit} \cdot t^\beta t'^{3k' + \gamma}.$$
4. The units in front of $A$ and $B$ can be removed. Precisely, the end condition and the product centers do not change if $A$ and $B$ are multiplied by units. So we may take $A$ and $B$ equal to the brackets in parts 1 to 3.

Lean: part 3, the exponent only: `Singularity.T8KernelOneLevels.bexp_transition` in `Singularity/Valuation/T8KernelOneLevels.lean` (tamnd/singularity-lean#1144) says that a ray $(2k, 3k, c)$ with $p c < 12 k$ has the $A$-exponent 0 and the $B$-exponent $3 k + \gamma$. The local forms are not in Lean.

Status: proved here.

*Proof.* The character $\chi = (-3, 2, 0)$ is primitive and orthogonal to every ray on $\Pi$. On a regular cone $\{\rho, \rho', \rho''\}$ with $\rho, \rho'$ on $\Pi$, the function $\chi$ is $\prod_i u_i^{\langle \chi, \rho_i \rangle} = u_{\rho''}^{\langle \chi, \rho'' \rangle}$. The integers $\langle \chi, \rho_i \rangle$ are the coordinates of $\chi$ in the dual basis, and $\chi$ is primitive, so $\langle \chi, \rho'' \rangle = \pm 1$. Now $f_0 = z^p + y^6 (\chi - 1)^2$. On $\rho$ the minimum $\operatorname{vf}(p, \rho)$ is $12k$, attained by $y^6$, and on $\rho'$ it is $12k'$ if $\alpha' > 0$, and $pc'$ if $\alpha' < 0$. Division by the strip $\prod u_i^{\operatorname{vf}(p, \rho_i)}$ gives part 2 and part 3, where the unit is the power of $u_{\rho''}$ and $(1 + s)^e$ is the part of the $z^p$ monomial that is a power of $u_{\rho''}$. In part 3 the three cusp monomials have the common exponent $12k' - pc' = \gamma$ on $\rho'$, and $\operatorname{bexp}(p, \rho') = 15k' - pc' = 3k' + \gamma$.

For part 1, use the same computation on the open orbit of $E_\rho$, which is a 2-dimensional torus. Since $\chi$ is primitive on its character lattice, $s = \chi - 1$ and a second character $\zeta$ give coordinates near $\{\chi = 1\}$, and the $z^p$ monomial is $(1 + s)^e \zeta^f$ times a unit. The curve $\{\chi = 1\}$ is a translate of the 1-dimensional subtorus $\ker \chi$, whose cocharacters lie in $\Pi$. Its closure in the toric surface $E_\rho$ meets the boundary in the orbits of the two rays of the star of $\rho$ in the directions $\pm \ker \chi$. By $\Pi$-compatibility these are the images of the $\Pi$-neighbours $\rho'$ and $\rho''$. In the chart of a cone $\{\rho, \rho', \rho'''\}$ the closure is $\{u_\rho = 0, \ u_{\rho'''}^{\pm 1} = 1\}$, which is smooth. So $D(\rho)$ is a smooth rational curve with two ends.

Part 4. Write $A = a_0 A'$ and $B = b_0 B'$ with units $a_0$ and $b_0$. Then $A + xB = a_0 (A' + x' B')$ with $x' = x b_0 / a_0$, and $(x, P) \mapsto (x', P)$ is an automorphism of $\mathbb{A}^1 \times U_P$ over $U_P$. It maps product centers to product centers. At a point with $A = B = 0$ we have $dA = a_0 \, dA'$ and $dB = b_0 \, dB'$, so the end condition is the same for $(A, B)$ and $(A', B')$. $\square$

**Lemma 12.22.18 (the minimal model).** For integers $\alpha, \beta \ge 0$ let $\operatorname{red}(\alpha, \beta)$ be the pair obtained by subtracting 2 from both entries while both are at least 2. Then
$$\operatorname{red}(\alpha, \beta) = \begin{cases} (\alpha - \beta, 0) & \text{if } \alpha \ge \beta \text{ and } \beta \text{ is even}, \\ (\alpha - \beta + 1, 1) & \text{if } \alpha \ge \beta \text{ and } \beta \text{ is odd}, \\ (0, \beta - \alpha) & \text{if } \alpha < \beta \text{ and } \alpha \text{ is even}, \\ (1, \beta - \alpha + 1) & \text{if } \alpha < \beta \text{ and } \alpha \text{ is odd}. \end{cases}$$
The number of subtractions is $\lfloor \min(\alpha, \beta) / 2 \rfloor$. So $\operatorname{red}(\alpha, \beta)$ depends only on $\alpha - \beta$ and on the parities of $\alpha$ and $\beta$.

Lean: `Singularity.T8KernelOneLevels.red` in `Singularity/Valuation/T8KernelOneLevels.lean` (tamnd/singularity-lean#1144) is the recursive definition. `Singularity.T8KernelOneLevels.red_of_le` and `Singularity.T8KernelOneLevels.red_of_lt` give the four cases, and `Singularity.T8KernelOneLevels.red_eq_side` says that $\operatorname{red}(\alpha, \beta)$ depends only on $\alpha - \beta$ and on the parities. The number of subtractions is not in Lean.

Status: proved here.

*Proof.* The subtraction stops when the smaller entry is 0 or 1, that is, after $\lfloor \min(\alpha, \beta) / 2 \rfloor$ steps. The smaller entry ends at its parity, and the difference of the entries does not change. $\square$

**Lemma 12.22.19 (the $m = 2$ steps near a crossing).** In the local form of Lemma 12.22.17, part 2, let $\rho$ be the ray with smaller $\operatorname{pos}$. Let $k$ and $l$ be the numbers of $m = 2$ steps of $D(\rho)$ and $D(\rho')$. Do first the $k$ steps of $D(\rho)$, with centers $V(t, s)$ and then $V(t_i, s_i)$, and then the $l$ steps of $D(\rho')$. Then the local fan consists of:

1. the cone $\sigma_0 = \{(1, 0, k), (0, 1, l), ES\}$, whose chart carries
$$A = \lambda t^x t'^y + s^2, \qquad B = t^u t'^v,$$
with $(x, u) = \operatorname{red}(\alpha, \beta)$, $(y, v) = \operatorname{red}(\alpha', \beta')$ and $\lambda$ a unit equal to 1 on $\{s = 0\}$;
2. the cones $\{(1, 0, i), (1, 0, i + 1), ET2\}$ for $0 \le i < k$, and $\{(1, 0, k), (0, 1, j), (0, 1, j + 1)\}$ for $0 \le j < l$.

We call the data in part 1 the *minimal model* $M(x, u, y, v)$ of the crossing. On the cones of part 2 the end condition holds at every point over $P$, and no later center of $S(p)$ meets their charts over $P$. The same holds at a transition, with $l = 0$ and $A = \lambda t^x + t'^\gamma s^2$ on $\sigma_0$.

Lean: none.

Status: proved here.

*Proof.* The $i$-th step is the stellar subdivision at $\{(1, 0, i), ES\}$, with $(1, 0, 0) = ET$. Each step has $m = 2$: along the current curve, $A$ has order $\min(x_i, 2) = 2$ and $B$ has order $u_i \ge 2$, where $(x_i, u_i)$ is the current pair. On the chart of $\{(1, 0, i), (1, 0, i + 1), ET2\}$, with coordinates $u_1, u_2, u_3$, we have $t = u_1 u_2$, $t' = u_3$ and $s = u_1^i u_2^{i+1}$. The strip on $(1, 0, i)$ is $u_1^{2i}$, since $2i \le 2k - 2 \le \alpha - 2$, and on $(1, 0, i + 1)$ it is $u_2^{2i+2}$. So
$$A = \lambda u_1^{\alpha - 2i} u_2^{\alpha - 2i - 2} u_3^{\alpha'} + 1.$$
The preimage of $P$ is $\{u_3 = 0, \ u_1 u_2 = 0\}$. Since $\alpha' \ge 1$ at a crossing, the first term vanishes there and $A$ is a unit. On the chart of $\{(1, 0, k), (0, 1, j), (0, 1, j + 1)\}$ the same computation gives $A = \lambda u_1^{x} u_2^{\alpha' - 2j} u_3^{\alpha' - 2j - 2} + 1$, and the preimage of $P$ is $\{u_1 = 0, \ u_2 u_3 = 0\}$. If $x \ge 1$, $A$ is a unit there. If $x = 0$, the first term vanishes on the preimage of $P$ unless $j = l - 1$, $\alpha' - 2j - 2 = 0$ and $u_3 = 0$. There $A = 1 + \lambda u_2^2$. Here $\lambda = (1 + s)^e$ with $s = u_1^k u_2^j u_3^{j+1}$, so $\partial \lambda / \partial u_2 = 0$ on $\{u_3 = 0\}$, and at a zero of $A$ we get $\partial A / \partial u_2 = 2 \lambda u_2 \ne 0$, since $u_2 \ne 0$ there and $p \ne 2$. This also gives the smoothness of the restriction of $A$ to each coordinate hyperplane through the point. So the end condition holds.

The cone $\sigma_0$ has $t = u_1$, $t' = u_2$ and $s = u_1^k u_2^l u_3$. The strip is $u_1^{2k} u_2^{2l}$, and division gives part 1, with $\lambda = (1 + s)^e$, which is 1 on $\{s = 0\}$. The later centers of $S(p)$ near $P$ are the $m = 1$ steps of the two curves and the fixes at $P$. They are orbit closures of cones that contain $ES$ and are not faces of the cones of part 2, so they miss the charts of these cones. The D curves of other rays do not pass through $P$. At a transition there are no steps of $\rho'$, and on the side cones $A = \lambda M + u_3^\gamma$ with a monomial $M$ that vanishes over $P$. If $\gamma = 1$ then $\partial A / \partial u_3 = 1$, and if $\alpha = 1$ there are no steps. In $S(p)$ one of these holds by Lemma 12.22.16. $\square$

The order matters. In $S(p)$ the curve of smaller $\operatorname{pos}$ is always treated first, by Definition 12.22.14, part 5.

**Lemma 12.22.20 (the unit $\lambda$ is harmless).** Let $M(x, u, y, v)$ be a minimal model. Then the exact orbit tests of Lemma 12.22.16, applied to a local fan over $\sigma_0$, give the same answers for $A = \lambda t^x t'^y + s^2$ as for $A = t^x t'^y + s^2$, on a neighbourhood of the preimage of $P$.

Lean: none.

Status: proved here.

*Proof.* Every orbit $O(\tau)$ of a local fan that lies over $P$ has a ray with positive $s$-coordinate in $\tau$. So $s$ vanishes on $O(\tau)$, and $\lambda = (1 + s)^e = 1$ there. The tests use only the restriction of $A$ to $O(\tau)$, the restrictions of the derivatives $\partial A / \partial u_\rho$ to $O(\tau)$ for $\rho \in \tau$ when neither monomial is a unit on $O(\tau)$, and the same data for the restriction of $A$ to a divisor $\{u_i = 0\}$. For the first, $(\lambda M_1 + M_2)|_{O(\tau)} = (M_1 + M_2)|_{O(\tau)}$. For the second, $\partial(\lambda M_1) / \partial u_\rho = \lambda \, \partial M_1 / \partial u_\rho + M_1 \, \partial \lambda / \partial u_\rho$, and $M_1$ vanishes on $O(\tau)$, so the restriction is that of $\partial M_1 / \partial u_\rho$. The third is the same argument inside the divisor. The end condition is an open condition, and the preimage of $P$ is proper, so the conclusion holds on a neighbourhood. $\square$

**Lemma 12.22.21 (generic points of a D curve).** Let $\rho$ be a ray with $\alpha(\rho) \ge 2$, and let $(x, u) = \operatorname{red}(\alpha, \beta)$. Let $Q_0$ be a point of $D(\rho)$ that is not an end. After the D steps of $\rho$, the end condition holds at every point over $Q_0$. In detail, with the *state* of $(x, u)$:

- A0 ($x = 0$, $u \ge 2$) and A1 ($x = 1$, $u \ge 2$): no further step, and $A$ is smooth;
- B0 ($x \ge 2$, $u = 0$), S10 ($x = 1$, $u = 0$) and S00 ($x = u = 0$): $B$ is a unit;
- S01 ($x = 0$, $u = 1$): no further step, and $A$ restricted to $\{t = 0\}$ is smooth;
- B1 ($x \ge 2$, $u = 1$) and S11 ($x = u = 1$): after the $m = 1$ step the end condition holds.

Lean: none.

Status: proved here.

*Proof.* Use Lemma 12.22.17, parts 1 and 4: $A = \lambda t^\alpha + s^2$ and $B = t^\beta$ with $\lambda = (1 + s)^e \zeta^f$. After the $k$ steps of $m = 2$, in the chart $s = t^k s_k$, we have $A = \lambda t^x + s_k^2$ and $B = t^u$. The other charts of these steps are treated as the side cones in Lemma 12.22.19. The unit $\lambda$ is not constant along the curve, but $s = t^k s_k$ with $k \ge 1$, because $k = \lfloor \min(\alpha, \beta) / 2 \rfloor \ge 1$ when $\alpha, \beta \ge 2$. So $\partial \lambda / \partial s_k = 0$ on $\{t = 0\}$. In $S(p)$ every ray $\rho$ with $\alpha(\rho) \ge 2$ has $\beta(\rho) = 3k$. If $k = 0$, then $\rho = e_z$, the state is B0, and $B = 1$ near $D(e_z)$, so there is nothing to prove. Otherwise $\beta \ge 3$, and $k \ge 1$ as above.

In state A0, $A = \lambda + s_k^2$ vanishes only where $s_k \ne 0$, and there $\partial A / \partial s_k = 2 s_k \ne 0$ on $\{t = 0\}$. In state A1, $\partial A / \partial t = \lambda \ne 0$ on $\{t = 0\}$. In states B0, S10 and S00, $B$ is a unit. In state S01, $B = t$, and $A|_{\{t = 0\}} = \lambda|_{\{t = 0\}} + s_k^2$, whose $s_k$-derivative is $2 s_k \ne 0$ at its zeros. In states B1 and S11 the $m = 1$ step blows up $V(t, s_k)$, along which $A$ has order at least 1 and $B$ has order 1. In the chart $s_k = t s'$ the new $B$ is 1. In the chart $t = t_2 s_k$ the pair is $(\lambda t_2^x s_k^{x - 1} + s_k, \ t_2)$, and $A|_{\{t_2 = 0\}} = s_k$ is smooth. $\square$

**Lemma 12.22.22 (phases and locality).** Call a local center $V(\tau)$ *local* if the sum of the rays of $\tau$ has all three coordinates at least 1. A local center lies over the crossing point $P$. All the fixes of Proposition 12.22.26 are local. So the fixes at different crossings are disjoint, they lie over 0, and on a neighbourhood $U_P$ of a crossing $P$ of $D(\rho)$ and $D(\rho')$, with $\operatorname{pos}(\rho) < \operatorname{pos}(\rho')$, the restriction of $S(p)$ is the *local sequence*: the $m = 2$ steps of $D(\rho)$ and of $D(\rho')$, the pre-fix at $P$, the $m = 1$ step of $D(\rho)$, the $m = 1$ step of $D(\rho')$, and the post-fix at $P$. All its centers are regular, they lie in $V(A, B)$, and the local fans stay regular.

Lean: none.

Status: proved here, with the check that each center of the fixes has $\operatorname{ord} A \ge 1$ and $\operatorname{ord} B \ge 1$.

*Proof.* If the sum $n$ of the rays of $\tau$ has $n_1, n_2, n_3 \ge 1$, then $t$, $t'$ and $s$ all vanish on $V(\tau)$, so $V(\tau)$ lies over $P$. Two crossing points are distinct, so their preimages are disjoint. A D curve passes through exactly the two ends, so the only centers of $S(p)$ that meet $U_P$ are the D steps of the two curves through $P$ and the fixes at $P$, in the order of the phases. A D step blows up a whole closed curve. It is regular by Lemma 12.22.17, part 1, and the chart forms above, it lies in $V(A, B)$, and it lies in an exceptional divisor over 0. The orbit closures of a regular fan are regular. $\square$

### The local models

At every end of every D curve, the model after the $m = 2$ steps is a minimal model $M(x, u, y, v)$ at a crossing (Lemma 12.22.19), or a transition model. A *side* $(x, u)$ of a minimal model is in one of the states A0, A1, B0, B1 or S$xu$ of Lemma 12.22.21. A *treatment* of a crossing is a choice of local centers. The three standard treatments are: *std*, which is the $m = 1$ steps only; *AA*, which is std followed by the point $V(ET, ET2, ES)$; and *BB*, which is std followed by the curve $V(ET2, (1, 0, 1))$. We check a treatment by the exact local orbit tests of Lemma 12.22.16 on the final local fan, for all orbits over $P$. By Lemma 12.22.20 the unit $\lambda$ does not change the result.

Some exponents are unbounded. We use parametric certificates.

**Lemma 12.22.23 (parametric certificates).** Let the exponents $x, u, y, v$ (and $\gamma$ at a transition) of a local model be affine functions, with nonnegative slopes, of a vector $\pi$ of integer parameters, and fix a list of local centers. Run the local tests at a base point $\pi_0$, and assume:

- (H1) on every ray of the final local fan, the minimum that defines the strip is attained by a monomial whose exponent on that ray does not depend on the unbounded parameters;
- (H2) every exponent of $A$ or $B$ on a ray that depends on an unbounded parameter is at least 2 at $\pi_0$;
- (H3) no decision of the tests depends on a parameter-dependent exponent, and every binomial test uses a difference of exponents that does not depend on the parameters and has absolute value less than $p$.

Then the tests give the same answers for every $\pi \ge \pi_0$ in the unbounded coordinates.

Lean: none.

Status: proved here.

*Proof.* The rays of a local fan have nonnegative coordinates, so the exponent of a monomial on a ray is a nondecreasing function of each parameter. By (H1) the strip on each ray does not depend on the parameters, so the strip-relative exponents are nondecreasing too. By (H2), an exponent that depends on a parameter is at least 2 at $\pi_0$, so it is at least 2 for all larger values. The tests only ask whether an exponent is 0, 1 or at least 2, which monomials are units, and whether a binomial difference is 0 modulo $p$. So all decisions are the same, by (H3). The list of centers is fixed, so the final fan is the same, and the rays of the intermediate fans persist in the final fan, so (H1) and (H2) on the final rays cover them. $\square$

In all certificates below the binomial differences have absolute value at most 1. So they are valid for all $p \ge 17$, and for $p = 13$ we check the models directly.

**Proposition 12.22.24 (the side-state grid).** Consider the minimal models $M(x, u, y, v)$ with the side states of $(x, u)$ and $(y, v)$, where each entry runs through $0, 1, 2, 3$ and "at least 4". Then:

1. std finishes the pairs A0 with A0, A1, S00, S01, S10, S11; A1 with A0, S00, S01, S11; B0 with B0, B1, S00, S10, S11; B1 with B0, S00, S10; S00 with every state; S01 with A0, A1, S00, S01, S10, S11; S10 with A0, B0, B1, S00, S01, S10, S11; S11 with A0, A1, B0, S00, S01, S10;
2. AA finishes A1A1, A1S10 and S10A1;
3. BB finishes B1B1, B1S11, S11A1, S11B1 and S11S11;
4. none of std, AA and BB finishes the twelve mixed pairs A0B0, A0B1, A1B0, A1B1, B0A0, B0A1, B0S01, B1A0, B1A1, B1S01, S01B0 and S01B1.

Here the first state is that of the side of smaller $\operatorname{pos}$, and "finishes" means that the end condition holds at every point over $P$ after the treatment.

Lean: none.

Status: proved here, computer-assisted (exact local orbit tests with parametric certificates, `certify_all.py`).

*Proof.* For each pair of states and each treatment, the program builds the final local fan and runs the tests on all orbits over $P$, with the value "at least 4" as an unbounded parameter certified by Lemma 12.22.23. The lists are its output. The referee of the research note reran the program and got the same lists. $\square$

The mixed pairs, with one side of small $A$-exponent and large $B$-exponent and the other side the reverse, occur in $S(p)$ only in a finite band of the table below.

**Lemma 12.22.25 (the regular levels).** Let $j$ be a regular level, that is, $1 \le j \le q - 1$, or $j = 0$ for $C2$ and $C3$, or $j = q$ for $C1$ and $C2$ when $r = 11$. Put $D = p - 15j$. Then $D \equiv p \pmod{15}$, $\gcd(D, 15) = 1$, $j \equiv D + 1 \pmod 2$, and the minimal models of the crossings of level $j$ depend only on $D$:

- $C1_j = (\mu_j, E3_j)$: the sides have $\alpha - \beta = D$ with $\alpha$ odd and $\beta \equiv j$, and $\alpha - \beta = 2D - 15$ with $\alpha$ even and $\beta$ odd;
- $C2_j = (E3_j, E9_j)$: $2D - 15$ as above, and $3D - 30$ with $\alpha$ odd and $\beta \equiv j$;
- $C3_j = (E9_j, \mu_{j+1})$: $3D - 30$ as above, and $D - 15$ with $\alpha$ odd and $\beta \equiv j + 1$.

Here the congruences of $\beta$ are modulo 2.

Lean: part, the arithmetic of the levels and the three crossings, in `Singularity/Valuation/T8KernelOneLevels.lean` (tamnd/singularity-lean#1144). `Singularity.T8KernelOneLevels.level_mod` gives $D \equiv p \pmod{15}$, and `Singularity.T8KernelOneLevels.isCoprime_level` gives $\gcd(D, 15) = 1$ for a prime $p \ge 7$. `Singularity.T8KernelOneLevels.crossing_C1`, `Singularity.T8KernelOneLevels.crossing_C2` and `Singularity.T8KernelOneLevels.crossing_C3` give the reduced sides of $C1_j$, $C2_j$ and $C3_j$ as functions of $D$ alone, for odd $p$ and $p \ge 12 j + 6$, $12 j + 8$ or $12 j + 12$. In them the parity of $\beta$ is $D + 1$ modulo 2. The claim $j \equiv D + 1 \pmod 2$ is not a separate statement in Lean.

Status: proved here.

*Proof.* From the values after Definition 12.22.13: $\alpha(\mu_j) - \beta(\mu_j) = p - 15j$, $\alpha(E3_j) - \beta(E3_j) = 2p - 30j - 15$, $\alpha(E9_j) - \beta(E9_j) = 3p - 45j - 30$, and $\alpha(\mu_{j+1}) - \beta(\mu_{j+1}) = p - 15j - 15$. The numbers $p - 12j$ and $3p - 36j - 24$ are odd, $2p - 24j - 12$ is even, $3j$ and $9j + 6$ have the parity of $j$, and $6j + 3$ is odd. Then $D = p - 15j$ has the parity of $1 + j$, and $\gcd(D, 15) = \gcd(p, 15) = 1$. By Lemma 12.22.18, the minimal model depends only on these data. $\square$

Lemma 12.22.18 then gives the table of the minimal models $(x, u, y, v)$, with the states and the treatment. The entries marked "open" are not finished in this part.

| $D$ | $C1$ | $C2$ | $C3$ |
|---|---|---|---|
| $D \le -4$ | $(1, 1 - D, 0, 15 - 2D)$ A1-A0 std | $(0, 15 - 2D, 1, 31 - 3D)$ A0-A1 std | $(1, 31 - 3D, 1, 16 - D)$ A1-A1 AA |
| $-2$ | $(1, 3, 0, 19)$ std | $(0, 19, 1, 37)$ std | $(1, 37, 1, 18)$ AA |
| $-1$ | $(1, 2, 0, 17)$ std | $(0, 17, 1, 34)$ std | $(1, 34, 1, 17)$ AA |
| $1$ | $(1, 0, 0, 13)$ S10-A0 std | $(0, 13, 1, 28)$ std | $(1, 28, 1, 15)$ AA |
| $2$ | $(3, 1, 0, 11)$ B1-A0 open | $(0, 11, 1, 25)$ std | $(1, 25, 1, 14)$ AA |
| $4$ | $(5, 1, 0, 7)$ B1-A0 open | $(0, 7, 1, 19)$ std | $(1, 19, 1, 12)$ AA |
| $7$ | $(7, 0, 0, 1)$ B0-S01 fix F7 | $(0, 1, 1, 10)$ S01-A1 std | $(1, 10, 1, 9)$ AA |
| $8$ | $(9, 1, 2, 1)$ B1-B1 BB | $(2, 1, 1, 7)$ B1-A1 fix F2 | $(1, 7, 1, 8)$ AA |
| $11$ | $(11, 0, 8, 1)$ B0-B1 std | $(8, 1, 3, 0)$ B1-B0 std | $(3, 0, 1, 5)$ B0-A1 fix F3 |
| $13$ | $(13, 0, 12, 1)$ std | $(12, 1, 9, 0)$ std | $(9, 0, 1, 3)$ B0-A1 fix F9 |
| $14$ | $(15, 1, 14, 1)$ B1-B1 BB | $(14, 1, 13, 1)$ BB | $(13, 1, 1, 2)$ B1-A1 open |
| $16$ | $(17, 1, 18, 1)$ BB | $(18, 1, 19, 1)$ BB | $(19, 1, 1, 0)$ B1-S10 std |
| $17, 19$ | B0-B1 std | B1-B0 std | B0-B1 std |
| $D \ge 19$ | B0-B1 or B1-B1 | B1-B0 or B1-B1 | B0 or B1 with B0 or B1 |

For $D \ge 19$ all sides are in the states B0 or B1, because the $x$-entries are at least $D$, $2D - 14$, $3D - 30$ and $D - 15 \ge 4$, and every pair of B states is finished by std or BB. For $D \le -4$ the states are A1-A0, A0-A1 and A1-A1, finished by std and AA. The values $D \in \{-3, 0, 3, 5, 6, 9, 10, 12, 15, 18\}$ have $\gcd(D, 15) > 1$ and do not occur.

**Proposition 12.22.26 (the local fixes).** The following lists of local centers, written as cones of the local fan with the rays $ET$, $ET2$, $ES$ and new rays named by their coordinates, finish the indicated models.

- F7 for $(7, 0, 0, 1)$, post-fix: $\{ES, ET2, ET\}$, $\{ET2, (1,1,1)\}$, $\{ES, ET2, (1,2,1)\}$, $\{ET2, (1,3,2)\}$, $\{ES, ET2, (1,4,2)\}$, $\{ET2, (1,5,3)\}$. Six centers and 13 final cones.
- F3 for $(3, 0, 1, 5)$, post-fix: $\{ES, ET2, ET\}$, $\{ES, (1,1,1)\}$, $\{ES, ET, (1,1,2)\}$, $\{(1,1,2), (2,1,3)\}$. Four centers and 9 final cones.
- F9 for $(9, 0, 1, 3)$, post-fix: $\{ES, ET2, ET\}$, $\{ES, (1,1,1)\}$, $\{ES, ET2, (1,1,2)\}$, $\{ES, ET2, (1,2,3)\}$, $\{ES, (1,3,4)\}$, $\{ES, ET2, (1,3,5)\}$, $\{ES, ET2, (1,4,6)\}$. Seven centers and 15 final cones.
- F2 for $(2, 1, 1, 7)$, pre-fix, followed by the $m = 1$ step of the first curve: $\{ES, ET2, ET\}$, $\{ES, ET, (1,1,1)\}$, $\{ES, ET, (2,1,2)\}$, $\{ES, ET, (3,1,3)\}$, $\{ES, ET, (4,1,4)\}$, $\{ES, (1,1,1)\}$, $\{ES, (3,1,3)\}$, $\{ES, (5,1,5)\}$, $\{ES, ET, (5,1,6)\}$, $\{ET, (6,1,7)\}$. Ten centers and 22 final cones.

Every center of every fix, and the centers of AA and BB, are local in the sense of Lemma 12.22.22.

Lean: none.

Status: proved here, computer-assisted (exact local orbit tests, `certify_all.py`).

*Proof.* The program checks, for each list, that each center is a face of a cone of the current local fan with $\operatorname{ord} A \ge 1$ and $\operatorname{ord} B \ge 1$, that the final fan is regular, and that every orbit over $P$ passes the tests. The binomial differences are at most 1. Locality is a check of the sums of the rays. The fixes were found by a search, but the certificate is the check of the final fan, which does not depend on how the fix was found. As an independent check, a second program builds the 81 charts of the final local fans of 14 models (the four fixes, three models with AA, one with BB and six with std) in Singular over $\mathbb{F}_p$, removes the common powers of the divisor coordinates, and checks the end condition on each whole chart by Gröbner bases. All 81 charts pass for $p = 37$ and $p = 10007$. As a negative control, the models $(3, 1, 0, 11)$, $(13, 1, 1, 2)$, $(9, 1, 2, 1)$ and $(1, 2, 1, 19)$ with std are all flagged. $\square$

**Proposition 12.22.27 (the base crossings and the transitions).** The following models occur in $S(p)$ besides the regular levels, and they are finished as stated.

1. The crossing $(e_z, E3_0)$, with $\operatorname{pos}(e_z) = 0$, has the minimal model $(p, 0, 2p - 14, 1)$. It is finished by std for all $p \ge 17$, by a parametric certificate with $p$ unbounded, and for $p = 13$ by a direct check.
2. $r = 5$, $q \ge 2$: the crossings $(\mu_q, K_q)$ and $(K_q, M_q)$ have the models $(1, 3q - 4, 1, 9q + 1)$ and $(1, 9q + 1, 1, 15q + 6)$, finished by AA. The transition at $M_q$ has $(\alpha, \beta, \gamma, \beta') = (1, 15q + 6, 2, 6q + 5)$, with no steps since $\alpha = 1$.
3. $r = 7$: the crossing $(\mu_q, E3_q)$ has the model $(1, 3q - 6, 0, 6q + 1)$, finished by std for $q \ge 3$. For $q = 2$, that is $p = 31$, it is in the state S10-A0 and covered by Proposition 12.22.24. The transition at $E3_q$ is $(0, 6q + 1, 1, 15q + 10)$ after one $m = 2$ step, $q \ge 2$.
4. $r = 11$: the crossings $C1_q$ and $C2_q$ are in the table of Lemma 12.22.25 with $D = 11 - 3q$, and the transition at $E9_q$ is $(1, 9q - 2, 1, 3q + 4)$ after four $m = 2$ steps, $q \ge 2$.
5. $r = 1$: there is no base crossing. The crossing $C3_{q-1}$ has the side $\mu_q$ with $\alpha = 1$, and it is in the table with $D - 15 = 1 - 3q$.

Every transition that occurs has $\alpha = 1$ or $\gamma = 1$.

Lean: part, the minimal models only, in `Singularity/Valuation/T8KernelOneLevels.lean` (tamnd/singularity-lean#1144). Part 1: `Singularity.T8KernelOneLevels.base_ez`, for $p \ge 7$. Part 2: `Singularity.T8KernelOneLevels.base_r5`, for $q \ge 2$, gives the sides $(1, 3q - 4)$, $(1, 9q + 1)$ and $(1, 15q + 6)$. Part 3: `Singularity.T8KernelOneLevels.base_r7`, for $q \ge 3$ only. Part 4: `Singularity.T8KernelOneLevels.base_r11` gives $D = 11 - 3q$. The claims that the models are finished, and the transitions, are not in Lean.

Status: proved here, computer-assisted (parametric certificates in $q$ or $p$, `cert_tr.py`).

*Proof.* The models follow from the rays of Definition 12.22.13 and Lemma 12.22.18. For example, in part 1, $\alpha(e_z) = p$ and $\beta(e_z) = 0$, so $\operatorname{red}(p, 0) = (p, 0)$, and $\operatorname{red}(2p - 12, 3) = (2p - 14, 1)$. The program `cert_tr.py` checks each model with the parametric method of Lemma 12.22.23, at the base points $q_0 = 3, 4, 17, 19$, and at $p_0 = 17, 19$ for part 1. For $(1, 3q - 6, 0, 6q + 1)$ the hypothesis (H2) fails at $q = 2$, which is why $p = 31$ is treated separately. $\square$

### The ratio bound and the theorem for $S(p)$

**Lemma 12.22.28 (the ratios of $S(p)$).** Every center of $S(p)$ has $R \le \tfrac{15}{2}$, and every toric center has $R \le 6$. In particular $8 v_c(y) > v_c(H)$ for every component $c$ of every center.

Lean: part, the arithmetic only, in `Singularity/Valuation/T8KernelOneRatio.lean` (tamnd/singularity-lean#1144). `Singularity.T8KernelOneRatio.cusp_ray_value` and `Singularity.T8KernelOneRatio.two_mul_vH_le` give $2 v(H) \le 15 v(y)$ from $v(H) \le 5 v(w)$ at a center whose valuation is a sum of two rays on the cusp plane. `Singularity.T8KernelOneRatio.two_le_vy` gives $v(y) \ge 2$ there. `Singularity.T8KernelOneRatio.min_vf_le_six_mul` gives $R \le 6$ for a toric center, in the form of weights. `Singularity.T8KernelOneRatio.vH_lt_eight_mul` and `Singularity.T8KernelOneRatio.lt_mul_of_two_mul_le` give the last sentence. That the centers of $S(p)$ have these valuations is not in Lean.

Status: proved here.

*Proof.* A toric center has a monomial valuation, so $R \le 6$ by Theorem 12.22.4. Let $c$ be a D step or a fix center near a crossing $P$ of $E_\rho$ and $E_{\rho'}$, with $\rho = (a, b, c_\rho)$ and $\rho' = (a', b', c')$ on $\Pi$, or near a point of $E_\rho$ alone, with $n_2 = 0$ below. Its valuation is the monomial valuation of a ray $(n_1, n_2, n_3)$ in the coordinates $(t, t', s)$. The functions $y$ and $w$ are monomials in $u_\rho$, $u_{\rho'}$ and $u_{\rho''}$ with exponents $(a, a', a'')$ and $(b, b', b'')$, and $u_{\rho''}$ is a unit near $P$, because $s = u_{\rho''}^{\pm 1} - 1$. So $v_c(y) = n_1 a + n_2 a'$ and $v_c(w) = n_1 b + n_2 b' = \tfrac{3}{2} v_c(y)$, since both rays are on $\Pi$. By Lemma 12.22.3, part 1, $v_c(H) \le 5 v_c(w) = \tfrac{15}{2} v_c(y)$. It remains to see that $v_c(y) > 0$. The only ray on $\Pi$ with $a = 0$ is $e_z$. It has $\beta(e_z) = 0$, so it carries no D steps, and the crossing $(e_z, E3_0)$ has no fix. So a D step has $n_1 \ge 1$ on a ray $\rho \ne e_z$, with $a \ge 2$, and a fix center has $n_1, n_2 \ge 1$ at a crossing of two rays other than $e_z$. At a transition the only centers are the D steps of $\rho$, with $n_2 = 0$. $\square$

**Theorem 12.22.29 (the uniform sequence finishes).** Let $p$ be a prime with $p \ge 37$ and $p \equiv 1, 7, 8, 11$ or $13 \pmod{15}$, or let $p \in \{13, 23, 31\}$. Then $S(p)$ is a finishing sequence, defined over $\mathbb{F}_p$, of regular centers over 0, and every component of every center has $R \le \tfrac{15}{2}$. So, for every perfect field $k$ of characteristic $p$, K1 holds in the strong form for $(\mathbb{A}^4_k, (F, x^a y^b))$ for all $a \ge 1$ and $b \ge 8$.

Lean: none.

Status: proved here, given Theorem 12.16.27, and computer-assisted: Lemma 12.22.16 and Propositions 12.22.24, 12.22.26 and 12.22.27 use exact computer checks.

*Proof.* Admissibility: the toric centers are covered by Lemma 12.22.16, and the D steps and fixes by Lemma 12.22.22. All centers are defined over $\mathbb{F}_p$. We cover the fibre over 0 of the final variety by four kinds of sets.

(i) The preimages of the toric orbits over 0 that are not D curves and not 1-dimensional orbits of crossings or transitions. Lemma 12.22.16 applies there, and the later centers do not meet them, since every later center lies over a D curve.

(ii) The preimages of the 1-dimensional orbits of crossings and transitions, minus the ends. On a crossing orbit, $A = $ unit $\cdot s^2$ is not 0 off the end. On a transition orbit, the end condition holds by Lemma 12.22.16. No later center meets these sets off the ends.

(iii) The preimages of the open parts of the D curves. For $\alpha \ge 2$, Lemma 12.22.21 applies. For $\alpha = 1$, which happens for $\mu_q$ when $r = 1$ and for $M_q$ when $r = 5$, the curve is not processed, and Lemma 12.22.10, part 2, shows that $A = \lambda t + s^2$ is smooth there.

(iv) The preimages of neighbourhoods $U_P$ of the ends. Lemma 12.22.22 reduces $S(p)$ there to the local sequence, and Lemmas 12.22.19 and 12.22.20 reduce it to the minimal model or the transition model. Then we need that every end model is finished. At the regular levels $D \equiv p \pmod{15}$, so for $p \equiv 1, 7, 8, 11, 13 \pmod{15}$ the band values of $D$ that occur are among $\{1, 16\}$, $\{7, -8\}$, $\{8, -7\}$, $\{11, -4\}$ and $\{13, -2\}$, together with values $D \le -4$ or $D \ge 19$. All of these are finished, by Proposition 12.22.24 and the fixes of Proposition 12.22.26. The open entries $D = 2, 4, 14$ do not occur. The base crossings and the transitions are finished for $q \ge 3$, that is for $p \ge 37$, by Proposition 12.22.27, and the crossing $(e_z, E3_0)$ for $p \ge 17$. The parametric certificates need $p \ge 17$ for the binomial differences, which are at most 1. For $p = 13, 23, 31$ the toric stage and every local model were checked directly at the given $p$.

So the end condition holds at every point over 0, and $S(p)$ is finishing. Lemma 12.22.28 gives the ratios. Corollary 12.22.5, with Remark (1) after it, gives K1. $\square$

*Remarks.* (1) (Independent replay.) The referee of the research note wrote a generator of $S(p)$ from the definitions alone and extended the full-cover engine of Proposition 12.22.12 so that it can express every center of $S(p)$: toric centers as intersections of named divisors, D steps as the intersection of the strict transform of $\{w^2 = y^3\}$ with the newest divisor on the curve, and fix centers through the same translation. The engine replays $S(p)$ in Singular over $\mathbb{F}_p$ on a full chart cover, checks each piece as in Proposition 12.22.12, computes $v(H) = \min(v(f_0), 5 v(w))$ directly, checks $8 v(y) > v(H)$ at each piece, and at the end runs the Jacobian test of $A + x B$ along each exceptional divisor. It shares no code with the programs of the note. The results:

| $p$ | $r$ | centers | pieces | final charts | binomial covers | final test | max $R$ (all / toric) |
|---|---|---|---|---|---|---|---|
| 13 | 1 | 19 | 57 | 72 | 3 | pass | 7.5 / 6 |
| 23 | 11 | 41 | 153 | 179 | 11 | pass | 7.5 / 6 |
| 37 | 1 | 67 | 282 | 313 | 19 | pass | 7.5 / 6 |
| 41 | 5 | 81 | 337 | 375 | 24 | pass | 7.5 / 6 |
| 43 | 7 | 85 | 356 | 398 | 27 | pass | 7.5 / 6 |
| 97 | 1 | 311 | 1558 | 1636 | 59 | pass | 7.5 / 6 |

So Theorem 12.22.29 is certified independently for $p = 13, 23, 37, 41, 43$ and $97$. These runs use every fix, AA, BB, the level with $N = 13$, and all four base plans. As negative controls, $S(13)$ without the fix F9 fails the final test exactly at the crossing $(E9_0, E7_0)$, and $S(17)$ fails exactly at the crossing $(E7_0, K_1)$. For the other primes of the theorem the proof rests on the hand lemmas and the parametric certificates. (2) The maximum $R = \tfrac{15}{2}$ is attained; the replay above computes $v(H)$ directly. The numbers of centers (toric, D steps, fixes) are $19 = 7 + 5 + 7$ for $p = 13$, $41 = 14 + 16 + 11$ for $p = 23$, $48 = 22 + 24 + 2$ for $p = 31$, $67 = 21 + 37 + 9$ for $p = 37$, $311 = 56 + 241 + 14$ for $p = 97$, and $26173 = 588 + 25502 + 83$ for $p = 1009$. The number of D steps grows like $p^2$, because the $B$-exponents grow linearly with the level and there are about $p/12$ levels. (3) A program builds $S(p)$ for every prime $37 \le p \le 1500$ and checks the toric stage and every local model at the actual $p$. The 143 primes with $p \bmod 15 \in \{1, 7, 8, 11, 13\}$ pass. Each of the 85 primes with $p \bmod 15 \in \{2, 4, 14\}$ meets an open model and passes everywhere else. This is a consistency check, not part of the proof. (4) For $p = 17, 19, 29$ the sequence $S(p)$ is not finishing: $p = 17$ meets the model $(3, 1, 1, 10)$ at the base for $r = 5$, $p = 19$ meets $(5, 1, 0, 7)$, and $p = 29$ meets $(13, 1, 1, 2)$. These primes are covered by Proposition 12.22.12, and by Theorem 12.22.35. For $p = 7$ and $11$, $S(p)$ is not defined, and Proposition 12.16.51 covers them.

**The open models.** For $p \ge 47$ with $p \equiv 2, 4, 14 \pmod{15}$, $S(p)$ meets one of three models, which do not depend on $p$:

- $(3, 1, 0, 11)$, state B1-A0, $A = t^3 + s^2$, $B = t \, t'^{11}$: the crossing $C1$ with $D = 2$, for example at $p = 47$ and $p = 107$;
- $(5, 1, 0, 7)$, state B1-A0, $A = t^5 + s^2$, $B = t \, t'^7$: the crossing $C1$ with $D = 4$, first at $p = 79$;
- $(13, 1, 1, 2)$, state B1-A1, $A = t^{13} t' + s^2$, $B = t \, t'^2$: the crossing $C3$ with $D = 14$, first at $p = 59$.

In each of them the $m = 1$ step of the B1 side leaves a point over $P$ where $A$ is singular and $B$ has order at least 2, and neither AA nor BB removes it. The first such primes are $47, 59, 79, 89, 107, 109, 137, 139, 149, 167, 179, 197$. Since the rest of the proof of Theorem 12.22.29 does not depend on $p \bmod 15$, a finishing local treatment of these three models extends the theorem to all $p \ge 37$. Lemma 12.22.30 shows what goes wrong, and Theorem 12.22.33 gives such treatments.

### The open models and the sequence $S'(p)$

In this subsection we finish the three open models, and the model $(3, 1, 1, 10)$ that $S(17)$ meets, by explicit post-fixes. With them, a small change of $S(p)$ is finishing for every prime $p \ge 13$, and K1 follows for every prime $p \ge 7$. We keep the local toric structure of Lemma 12.22.19 at a crossing point $P$, with the coordinates $(t, t', s)$ and the rays $ET$, $ET2$, $ES$.

**Lemma 12.22.30 (the bad point after std).** Let the minimal model be $(a, 1, a_2, b_2)$ with $a \ge 3$, $a_2 \le 1$ and $b_2 \ge 2$. This covers the four models $(3, 1, 0, 11)$, $(5, 1, 0, 7)$, $(13, 1, 1, 2)$ and $(3, 1, 1, 10)$. The $m = 1$ step of the first side is the stellar subdivision at $\{ET, ES\}$, with the new ray $(1, 0, 1)$. On the chart $\sigma_Q = \{(1, 0, 1), ET2, ES\}$, with coordinates $(t_1, t_2, s_1)$ and $t = t_1$, $t' = t_2$, $s = t_1 s_1$, the pair is
$$A_1 = t_1 \big(\lambda t_1^{a - 2} t_2^{a_2} + s_1^2\big), \qquad B_1 = t_2^{b_2}.$$
At the origin $Q$ of this chart, $\operatorname{ord} B_1 = b_2 \ge 2$ and $\operatorname{ord} A_1 \ge 2$, so $Q$ is a bad point. The second side, in state A0 or A1, gets no further step.

Lean: part, the formula for $A_1$ only: `Singularity.T8KernelOneCharts.chart_bad_point` in `Singularity/Valuation/T8KernelOneCharts.lean` (tamnd/singularity-lean#1144), for $a \ge 2$. The claim that $Q$ is a bad point is not in Lean.

Status: proved here.

*Proof.* Substitution gives $A = t_1^2 (\lambda t_1^{a - 2} t_2^{a_2} + s_1^2)$ and $B = t_1 t_2^{b_2}$. Along the center $V(t, s)$ we have $\operatorname{ord} A = 2$ and $\operatorname{ord} B = 1$, so $m = 1$, and division by $t_1$ gives $A_1$ and $B_1$. The order of $A_1$ at $Q$ is $1 + \min(a - 2 + a_2, 2) \ge 2$, because $a \ge 3$. So $dA_1(Q) = 0$ and $dB_1(Q) = 0$, and $Q$ is bad by Lemma 12.22.2. The second side $(a_2, b_2)$ has $a_2 \le 1$, so the rule of Definition 12.22.14, part 3, gives no step for it. $\square$

The point $Q$ is the orbit closure $V(\{(1, 0, 1), ET2, ES\})$, and it lies over $P$. Exercise 11 is the case $(3, 1, 0, 11)$.

To treat $Q$ we go up one dimension and look at $H$ itself.

**Lemma 12.22.31 (the four-dimensional model).** Let $U_P$ be the neighbourhood of a crossing point $P$ of Lemma 12.22.22, and let the minimal model at $P$ be $(a, u, a_2, b_2)$ with $u = 1$. On $\mathbb{A}^1_x \times U_P$, after the $m = 2$ steps, the strict transform of $H$ is $V(h)$ with
$$h = \lambda t^a t'^{a_2} + s^2 + x' t \, t'^{b_2}, \qquad x' = x g,$$
where $g$ is a unit on $U_P$ and $\lambda = (1 + s)^e$. The map $(x, q) \mapsto (x g(q), q)$ is an automorphism of $\mathbb{A}^1_x \times U_P$ over $U_P$, and it maps every product center $\mathbb{A}^1_x \times C$ to itself. So, after any product blowups along centers over $P$, the strict transform $H_N$ is regular at every point of $\mathbb{A}^1_x \times \{q\}$, for $q$ over $P$, if and only if the strict transform $V(h_N)$ of $V(h)$ is regular there, and this is the end condition at $q$.

Lean: none.

Status: proved here.

*Proof.* By Lemma 12.16.49, part 2, the strict transform is $V(A + x B)$. By Lemma 12.22.17, part 4, and Lemma 12.22.19, $A = a_0 (\lambda t^a t'^{a_2} + s^2)$ and $B = b_0 \, t \, t'^{b_2}$ near $P$, with units $a_0$ and $b_0$. So $A + x B = a_0 h$ with $g = b_0 / a_0$, and a unit factor does not change the hypersurface. The map is an automorphism because $g$ is invertible, and it is the identity on the factor $U_P$, so it maps $\mathbb{A}^1_x \times C$ to itself for every $C \subseteq U_P$. So it commutes with the blowups along such centers. The last statement is Lemma 12.16.49, part 4. $\square$

So the problem at $Q$ is a problem about a hypersurface in the coordinates $(x', t, t', s)$, given by three monomials and the unit $\lambda$. A product center over $P$ is the orbit closure of a cone whose rays have $x'$-coordinate 0. For $\lambda = 1$ this is a toric problem for a trinomial: the exponent vectors $(0, a, a_2, 0)$, $(0, 0, 0, 2)$ and $(1, 1, b_2, 0)$ in $(x', t, t', s)$ are linearly independent.

**Definition 12.22.32 (the post-fixes N2, N4, N14 and N17).** Each post-fix is a list of local centers, blown up in this order after the $m = 1$ step at $\{ET, ES\}$, which creates the ray $(1, 0, 1)$. We write each center as a cone, and after the arrow its new ray, which is the sum of its rays. A cone with three rays is a point center, and a cone with two rays is a curve center.

N2, for $(3, 1, 0, 11)$. Nine centers and 20 final cones.

1. $\{ES, ET2, (1,0,1)\} \to (1,1,2)$
2. $\{(1,0,1), (1,1,2)\} \to (2,1,3)$
3. $\{ES, (1,0,1), (2,1,3)\} \to (3,1,5)$
4. $\{(1,0,1), (3,1,5)\} \to (4,1,6)$
5. $\{ES, (1,0,1), (4,1,6)\} \to (5,1,8)$
6. $\{(1,0,1), (5,1,8)\} \to (6,1,9)$
7. $\{(4,1,6), (6,1,9)\} \to (10,2,15)$
8. $\{(6,1,9), (10,2,15)\} \to (16,3,24)$
9. $\{(6,1,9), (16,3,24)\} \to (22,4,33)$

N4, for $(5, 1, 0, 7)$. Ten centers and 22 final cones.

1. $\{ES, ET2, (1,0,1)\} \to (1,1,2)$
2. $\{ES, (1,0,1), (1,1,2)\} \to (2,1,4)$
3. $\{(1,0,1), (2,1,4)\} \to (3,1,5)$
4. $\{ES, (1,1,2)\} \to (1,1,3)$
5. $\{ES, (2,1,4)\} \to (2,1,5)$
6. $\{(1,1,3), (2,1,4), (2,1,5)\} \to (5,3,12)$
7. $\{(1,1,3), (2,1,5)\} \to (3,2,8)$
8. $\{(2,1,5), (3,2,8)\} \to (5,3,13)$
9. $\{(2,1,5), (5,3,12), (5,3,13)\} \to (12,7,30)$
10. $\{(2,1,5), (12,7,30)\} \to (14,8,35)$

N14, for $(13, 1, 1, 2)$. Twenty-four point centers and 50 final cones: first, for $k = 0, 1, \ldots, 11$ in this order, $\{ES, ET2, (1, k, k + 1)\} \to (1, k + 1, k + 2)$; then, for $k = 0, 1, \ldots, 11$ in this order, $\{ET2, (1, k, k + 1), (1, k + 1, k + 2)\} \to (2, 2k + 2, 2k + 3)$.

N17, for $(3, 1, 1, 10)$. Eight centers and 18 final cones.

1. $\{ES, ET2, (1,0,1)\} \to (1,1,2)$
2. $\{ES, (1,0,1), (1,1,2)\} \to (2,1,4)$
3. $\{(1,0,1), (2,1,4)\} \to (3,1,5)$
4. $\{ES, (1,0,1), (3,1,5)\} \to (4,1,7)$
5. $\{(1,0,1), (4,1,7)\} \to (5,1,8)$
6. $\{(3,1,5), (5,1,8)\} \to (8,2,13)$
7. $\{(5,1,8), (8,2,13)\} \to (13,3,21)$
8. $\{(5,1,8), (13,3,21)\} \to (18,4,29)$

Lean: part, the claim that each new ray is the sum of the rays of its center: `Singularity.T8KernelOneLevels.N2_sums`, `Singularity.T8KernelOneLevels.N4_sums`, `Singularity.T8KernelOneLevels.N14_sums` (for every $k$) and `Singularity.T8KernelOneLevels.N17_sums` in `Singularity/Valuation/T8KernelOneLevels.lean` (tamnd/singularity-lean#1144).

The names give the value of $D$ (Lemma 12.22.25) at which the model occurs, and 17 for the prime $p = 17$. They are not the pre-fix F2 of Proposition 12.22.26, which treats the different model $(2, 1, 1, 7)$. In each list the first center is the bad point $Q$ of Lemma 12.22.30. Every new ray has all three coordinates at least 1, so every center is local in the sense of Lemma 12.22.22, and lies over $P$.

**Theorem 12.22.33 (the post-fixes finish their models).** Let $(a, 1, a_2, b_2)$ be one of $(3, 1, 0, 11)$, $(5, 1, 0, 7)$, $(13, 1, 1, 2)$ and $(3, 1, 1, 10)$. Apply std, and then N2, N4, N14 or N17, to this minimal model. Then:

1. each center is the orbit closure of a face of a cone of the current local fan, it lies in $V(A_i, B_i)$, it is local, and every intermediate fan is regular;
2. for every prime $p \ge 7$, after the last center the end condition holds at every point over $P$.

The orders $m$ along the centers, with the $m = 1$ step of std first, are:

| fix | $m$ along the centers |
|---|---|
| N2 | 1, 2, 2, 2, 2, 2, 1, 1, 1, 1 |
| N4 | 1, 3, 3, 1, 1, 1, 2, 1, 1, 2, 1 |
| N14 | 1, then 2 for all 24 centers |
| N17 | 1, 3, 2, 2, 2, 1, 1, 1, 1 |

Lean: none.

Status: proved here, computer-assisted (an exact integer certificate, and a second proof by exact orbit tests).

*Proof.* Part 1 is a finite check. A program replays the centers and asserts, at each center, that its cone is a face of a cone of the current fan, that $\operatorname{ord} A \ge 1$ and $\operatorname{ord} B \ge 1$ along it, and that the sum of its rays has three positive coordinates. A stellar subdivision of a regular fan at a face is regular, and the program also checks that every final cone has determinant $\pm 1$. Two programs with no shared code did this, and they find the same new rays, the same orders and the same numbers of final cones.

Part 2. By Lemma 12.22.31 it is enough to show that $V(h_N)$ is regular at every point over $P$. The final 4-dimensional fan is the product of the final local fan with the ray $EX'$ of $x'$. Its maximal cones are $\sigma = \sigma_3 \cup \{EX'\}$, with $\sigma_3$ a maximal cone of the local fan, and on the chart of $\sigma$, with coordinates $z_\rho$ for $\rho \in \sigma$ and $z_{EX'} = x'$, the strict transform is
$$h_\sigma = \lambda \prod_\rho z_\rho^{E_\rho(m_1)} + \prod_\rho z_\rho^{E_\rho(m_2)} + \prod_\rho z_\rho^{E_\rho(m_3)}, \qquad E_\rho(m) = \langle m, \rho \rangle - \min_{m'} \langle m', \rho \rangle,$$
where $m_1, m_2, m_3$ are the three monomials of $h$ and $m'$ runs over them.

(a) The model with $\lambda = 1$. For each of the $110 = 20 + 22 + 50 + 18$ final charts, a computation in Singular over the ring $\mathbb{Z}$, with a strong standard basis, shows that 1 lies in the ideal
$$J_\sigma = \Big(h_\sigma, \ \frac{\partial h_\sigma}{\partial x'}, \ \frac{\partial h_\sigma}{\partial z_1}, \ \frac{\partial h_\sigma}{\partial z_2}, \ \frac{\partial h_\sigma}{\partial z_3}\Big) \subseteq \mathbb{Z}[x', z_1, z_2, z_3].$$
So $J_\sigma \otimes K$ is the unit ideal for every field $K$, and $V(h_\sigma)$ is smooth, hence regular, on the whole chart, for all $x'$ and in every characteristic.

(b) The unit $\lambda$. Let $\hat{\mathcal{O}} = k[[t, t', s]]$ be the completion of the local ring of $U_P$ at $P$. Since $\lambda(P) = 1$ and $p$ is odd, the binomial series gives $\lambda^{-1/2} \in \hat{\mathcal{O}}$. Put $s_1 = s \lambda^{-1/2}$. Then $(t, t', s_1)$ is a regular system of parameters, and
$$h = \lambda \big(t^a t'^{a_2} + s_1^2 + x'' t \, t'^{b_2}\big), \qquad x'' = x' / \lambda.$$
The map $x' \mapsto x''$ is again an automorphism over $\operatorname{Spec} \hat{\mathcal{O}}$ that fixes every product center. Every center of std and of the post-fix is an intersection of the strict transforms of $\{t = 0\}$, $\{t' = 0\}$, $\{s = 0\}$ and of the earlier exceptional divisors, and $\{s = 0\} = \{s_1 = 0\}$. Blowups commute with flat base change [Stacks, Tag 0805]. So, after base change to $\operatorname{Spec} \hat{\mathcal{O}}$, the sequence and $V(h_N)$ are the base change of the toric sequence and of the model of (a), in the coordinates $(t, t', s_1)$, along the flat map $\operatorname{Spec} \hat{\mathcal{O}} \to \mathbb{A}^3$, whose fibres are regular. By (a) and [Mat, Theorem 23.7, part (ii)], the base change of $V(h_N)$ is regular at every point over $P$. The map $\operatorname{Spec} \hat{\mathcal{O}} \to U_P$ is flat, and its fibre over $P$ is one point with the same residue field, so every point of $V(h_N)$ over $P$ has a point over it with a flat local homomorphism of local rings. By [Mat, Theorem 23.7, part (i)], $V(h_N)$ is regular at every point over $P$. $\square$

*Remarks.* (1) (A second proof by orbit tests.) A second program, written by the author of the research note, decides each orbit $O(\tau)$ over $P$ of the final 4-dimensional fan by one of three exact criteria, as in Lemma 12.22.16. Let $U$ be the set of the monomials of $h_\sigma$ that are units on $O(\tau)$, with monomials that agree on $O(\tau)$ merged, so that their coefficients add up. If $|U| = 1$, $V(h_\sigma)$ misses $O(\tau)$. If $|U| \ge 2$, a singular point $q$ of $V(h_\sigma)$ on $O(\tau)$ gives a solution $y_m = c_m T^{e_m}(q) \ne 0$ of the linear system $\sum_m y_m = 0$ and $\sum_m e_m[j] y_m = 0$ for all $j$. The program finds a nonzero $|U| \times |U|$ minor of its integer matrix, so for $p$ prime to this minor there is no such point. If $U$ is empty, the program finds a ray $\rho \in \tau$ such that exactly one merged monomial with coefficient $c$ is linear in $z_\rho$ and a unit in the other coordinates of $\tau$, so for $p \nmid c$ the derivative $\partial h_\sigma / \partial z_\rho$ has no zero on $O(\tau)$. The unit $\lambda$ does not change these tests, by the argument of Lemma 12.22.20, because $s$ vanishes on every orbit over $P$. The recorded integers are $1, 3$ for N2 and N17, $1, 2, 3, 5$ for N4, and $1, \ldots, 14, 16, 18, 20, 22$ for N14. So this proof gives part 2 for every $p \ge 7$ for N2, N4 and N17, and for every $p \ge 23$ for N14. The integer certificate of (a) shows that these integers come from the particular minors that the program chose, and that they are not real bad primes. (2) (Cross-checks.) The local checker of Proposition 12.22.24 replays the four post-fixes after std at $p = 17, 19, 23, 29, 47, 59, 79, 89, 107, 10007$, and a Gröbner basis check of each final chart in sympy, with $\lambda = 1$, runs over $\mathbb{Q}$ and over $\mathbb{F}_p$ for the same primes. All pass. These are checks at the listed primes and over $\mathbb{Q}$ only. A check over $\mathbb{Q}$ does not say which primes are excluded, and a finite list of primes says nothing about other primes. The statement for all $p$ rests on (a), and for $p$ outside the recorded integers also on Remark (1). (3) (Negative controls.) After std alone, the chart $\sigma_Q$ is singular in all four models, over $\mathbb{Q}$ and over every $\mathbb{F}_p$ tested, and the integer computation gives the ideal $(0)$ there in place of $(1)$. (4) The post-fixes were found by greedy and randomized searches in the 4-dimensional engine. They use rays with $t'$-coordinate up to 24, and N14 has 24 centers, which is why the searches behind the table after Lemma 12.22.25 did not find them. How they were found plays no role in the proof. We do not claim that they are the shortest post-fixes.

**Definition 12.22.34 (the sequence $S'(p)$).** For a prime $p \ge 13$, the sequence $S'(p)$ is $S(p)$ of Definition 12.22.14, with the last phase extended: at every crossing whose minimal model, with the side of smaller $\operatorname{pos}$ first, is $(3, 1, 0, 11)$, $(5, 1, 0, 7)$, $(13, 1, 1, 2)$ or $(3, 1, 1, 10)$, the post-fix is N2, N4, N14 or N17. Nothing else changes.

Lean: none.

The post-fixes glue into a global sequence for the reasons of Lemma 12.22.22. At $P$ the coordinates $(t, t', s)$ are a translate of chart coordinates. Every center of a post-fix is a component of an intersection of named divisors, so it does not depend on the choice of coordinates. Every center is local, so it lies in the fibre over the point $P$; it is closed in $U_P$ and proper over $P$, hence closed in the whole variety, and its blowup is the identity away from $P$. Centers at different crossings are disjoint, so their order does not matter. The $m = 1$ step before the post-fix is not local: it is the global $m = 1$ step of the D curve, the same blowup seen from both ends of the curve.

**Theorem 12.22.35 (the sequence $S'(p)$ finishes).** Let $p \ge 13$ be prime. Then $S'(p)$ is a finishing sequence, defined over $\mathbb{F}_p$, of regular centers over 0, and every component of every center has $R \le \tfrac{15}{2}$. So, for every perfect field $k$ of characteristic $p$, K1 holds in the strong form for $(\mathbb{A}^4_k, (F, x^a y^b))$ for all $a \ge 1$ and $b \ge 8$.

Lean: none.

Status: proved here, given Theorem 12.16.27, and computer-assisted, through Theorems 12.22.29 and 12.22.33.

*Proof.* We follow the proof of Theorem 12.22.29. The parts (i) to (iii) of the cover do not change, because the post-fixes are local and lie over crossing points. Only part (iv) changes: the end models that occur, and their treatments.

(1) $p \ge 37$. For $p \equiv 1, 7, 8, 11, 13 \pmod{15}$ no new model occurs, and the proof of Theorem 12.22.29 applies. Let $p \equiv 2, 4, 14 \pmod{15}$. At the regular levels $D \equiv p \pmod{15}$ (Lemma 12.22.25). The values of $D$ in the band $-4 < D < 19$ with $D \equiv p$ are $\{2, 17\}$, $\{4\}$ and $\{-1, 14\}$. The other values are at most $-4$ or at least 19, and these models are finished by std, AA or BB (Proposition 12.22.24). The table after Lemma 12.22.25 gives:

- $D = 2$: $(3, 1, 0, 11)$ with N2, $(0, 11, 1, 25)$ with std, $(1, 25, 1, 14)$ with AA;
- $D = 4$: $(5, 1, 0, 7)$ with N4, $(0, 7, 1, 19)$ with std, $(1, 19, 1, 12)$ with AA;
- $D = 14$: $(15, 1, 14, 1)$ with BB, $(14, 1, 13, 1)$ with BB, $(13, 1, 1, 2)$ with N14;
- $D = 17$: $(17, 0, 20, 1)$, $(20, 1, 21, 0)$ and $(21, 0, 3, 1)$, all with std;
- $D = -1$: $(1, 2, 0, 17)$ and $(0, 17, 1, 34)$ with std, $(1, 34, 1, 17)$ with AA.

The base crossings and the transitions are finished for $q \ge 3$, whatever $p \bmod 15$ is (Proposition 12.22.27). For $r = 11$ the crossings $C1_q$ and $C2_q$ have $D = 11 - 3q \equiv p \pmod{15}$, so they are entries of the table; for example $p = 47$ has $q = 3$ and $D = 2$, and uses N2 at its base. The new models are finished by Theorem 12.22.33.

(2) $13 \le p \le 31$. As for $p = 13, 23, 31$ in Theorem 12.22.29, the toric stage and every crossing and transition model of $S'(p)$ were checked directly at the given $p$ with the exact checkers of Lemma 12.22.16 and Proposition 12.22.24, and with Theorem 12.22.33 for the new models. Here $p = 17$ uses N17 at the base crossing $(E7_0, K_1)$, $p = 19$ uses N4 at the base crossing $(\mu_1, E3_1)$, and $p = 29$ uses N14 at $C3_1$.

(3) Admissibility and ratios. The new centers are faces of the local fans, regular, and contained in $V(A_i, B_i)$ (Theorem 12.22.33, part 1), and they are local, so Lemma 12.22.22 applies to them. They lie at crossings of two rays on the cusp plane other than $e_z$; for N17 the rays are $E7_0 = (2, 3, 1)$ and $K_1 = (8, 12, 3)$. So Lemma 12.22.28 gives $R \le \tfrac{15}{2}$ for them. Corollary 12.22.5, with Remark (1) after it, gives K1. $\square$

*Remarks.* (1) (Independent replay of $S'(p)$.) The referee of Section 13 of the research note wrote a third program, which shares no code with the others. It builds $S'(p)$ from the text alone and checks the final fan over the fibre over 0 in Singular over $\mathbb{F}_p$, with the true units and not the model with $\lambda = 1$. On the cones that contain two rays on the cusp plane, one of them a D ray, it replays the whole local process in the true coordinates, with $u_{\rho''} = 1 + s$ and the unit expanded exactly modulo $p$, and it checks that every final chart is regular. On the cones with one D ray and no other ray on the cusp plane, it checks the end condition away from the crossings by a saturation. On all other cones it checks the whole chart. The results:

| $p$ | $p \bmod 15$ | new post-fix | centers | charts | bad charts | max $R$ |
|---|---|---|---|---|---|---|
| 13 | 13 | none | 19 | 63 | 0 | 15/2 |
| 17 | 2 | N17 | 30 | 95 | 0 | 15/2 |
| 19 | 4 | N4 | 33 | 103 | 0 | 15/2 |
| 23 | 8 | none | 41 | 137 | 0 | 15/2 |
| 29 | 14 | N14 | 71 | 245 | 0 | 15/2 |
| 31 | 1 | none | 48 | 149 | 0 | 15/2 |
| 37 | 7 | none | 67 | 227 | 0 | 15/2 |
| 47 | 2 | N2 | 96 | 329 | 0 | 15/2 |
| 59 | 14 | N14 | 153 | 543 | 0 | 15/2 |
| 79 | 4 | N4 | 223 | 793 | 0 | 15/2 |
| 89 | 14 | N14 | 291 | 1055 | 0 | 15/2 |
| 107 | 2 | N2 | 370 | 1355 | 0 | 15/2 |

So Theorem 12.22.35 is certified independently for the twelve replay primes $p = 13, 17, 19, 23, 29, 31, 37, 47, 59, 79, 89, 107$, which cover the three new classes 2, 4 and 14 modulo 15 and every new post-fix. In every replay the maximum of $R$ over the local centers is $\tfrac{15}{2}$, the maximum over the toric centers is 6, and $8 v(y) > v(H)$ holds at every center. The same program, without Singular, checked every prime $13 \le p \le 300$: every end gets a treatment, the D steps agree from both ends, and $b = 8$ works. Its center counts at $p = 13, 23, 31, 37, 41, 43, 53, 61, 101$ agree with Remark (2) after Theorem 12.22.29. It also tested that the model of a regular level crossing depends only on $D$, over 565 pairs of a normalized crossing and a value of $D$, with no exception. (2) (Sweep.) A program builds $S'(p)$ for every prime $13 \le p \le 1500$ and checks the toric stage and every crossing and transition model at the actual $p$. All 234 primes pass. The new post-fixes are used by the 30 primes with $p \equiv 2 \pmod{15}$ (29 with N2, and $p = 17$ with N17), by the 28 primes with $p \equiv 4$ (N4, including $p = 19$) and by the 30 primes with $p \equiv 14$ (N14, including $p = 29$), and by no other prime. For $p \ge 37$ this is a consistency check; for $13 \le p \le 31$ it is part (2) of the proof. (3) The post-fixes use only toric product centers. So the global order of $S(p)$ is unchanged except for the last phase, no non-toric center and no two-sided bookkeeping is needed, and the strong form of K1 holds. (4) The searches also found fixes of $(3, 1, 0, 11)$ and $(5, 1, 0, 7)$ with one center inside the strict transform of $\{x = 0\}$. They are not product centers, and we do not use them.

We can now state the main result of the section.

**Theorem 12.22.36 (K1 for case (R) with $b \ge 8$ in every characteristic).** Let $p \ge 7$ be prime, and let $k$ be a perfect field of characteristic $p$. Then K1 holds in the strong form $\mathrm{Princ}_4$ for $(\mathbb{A}^4_k, (F, x^a y^b))$, with $F = z^p + (w^2 - y^3)^2 + x w^5$, for all $a \ge 1$ and $b \ge 8$. The principalization uses only product centers $\mathbb{A}^1_x \times C$, with $C$ regular of dimension 0 or 1 over the origin.

Lean: none.

Status: proved here, given Theorem 12.16.27, and computer-assisted: for $p = 7, 11$ through Proposition 12.16.51, and for $p \ge 13$ through Theorem 12.22.35.

*Proof.* For $p = 7$ and $p = 11$ this is Proposition 12.16.51. For $p \ge 13$ it is Theorem 12.22.35. $\square$

*Remarks.* (1) For $p = 13, 17, 19, 23, 29, 31$ there are two proofs: the greedy sequences of Proposition 12.22.12, and $S'(p)$. (2) The hand part of the proof is: the ratio bound (Theorem 12.22.4 and Corollary 12.22.5), the reduction to $P_W$ (Corollary 12.22.9), the level shift, the local forms and the reduction of $S'(p)$ to finitely many local models (Lemmas 12.22.15 to 12.22.23, 12.22.25, 12.22.28, 12.22.30 and 12.22.31), and part (b) of the proof of Theorem 12.22.33. The computer part is: the toric check of Lemma 12.22.16, the local checks of Propositions 12.22.24, 12.22.26 and 12.22.27, the integer certificate of Theorem 12.22.33, and the direct checks for $13 \le p \le 31$. Each of these checks is exact and finite, and the appendix at the end of the section says how to repeat it.

### Exercises

1. Let $v$ be the monomial valuation with weights $(a, b, c)$ on $(y, w, z)$. Show that $v(f_0) = \min(pc, 4b, 6a)$ and $R \le 6$, and show that $v$ never satisfies condition (3) of Theorem 12.22.4. Hint: the value of a sum of distinct monomials is the minimum of their values, and $2b + 3a \ge \min(4b, 6a)$ by convexity.
2. In the chart $w = y w_1$, $z = y z_1$ of the blowup of the origin, compute $A_1$ and $B_1$, and check that the only curve of $V(A_1, B_1)$ over 0 is $\ell_1$, with $m = 2$. Hint: $A_1 = y^{p-4} z_1^p + (w_1^2 - y)^2$.
3. Check the formula $A = e^{\alpha} T_2^{3p-24} Y'^{2p-16} + (1 - Y')^2$ in the chart $Y = T_2 Y'$ of Lemma 12.22.8, part 1, and show that the zero at $Y' = 1$ on the new divisor is the point $T_3 = 1$ of the other chart. Hint: substitute $T_2 = Y T_3$ and $Y = T_2 Y'$, and compare.
4. Let $p = 13$ and $\nu = (2, 3, 1)$. Use Lemma 12.22.11 to show that the curve $\{Z = 0, \ W'^2 = Y'^3\}$ on $E_\nu$ contains no bad point, and explain why this agrees with Lemma 12.22.10, part 2. Hint: $A = Z + (W'^2 - Y'^3)^2$ has $dA = dZ$ along the curve.
5. Show that a primitive vector $n \in \mathbb{Z}^2$ gives a character $\chi$ of $\mathbb{G}_m^2$ such that $1 + \chi$ is smooth in every characteristic. Show that this fails for $n = (p, 0)$ in characteristic $p$. Hint: extend $n$ to a basis of $\mathbb{Z}^2$; for $(p, 0)$, $1 + \chi = (1 + t_1)^p$.
6. Show that the bound $\tfrac{15}{2}$ of Theorem 12.22.4 is attained by a center of the table after Corollary 12.22.9 with $v(y) = 2$, and check that condition (2) of Theorem 12.22.4 fails for it. Explain why this does not contradict the theorem. Hint: step 11 has $v(H) = 15$ and $v(y) = 2$, and $p \nmid 2$; the theorem needs the strict inequality $R > \tfrac{15}{2}$.
7. Check Lemma 12.22.15 for $\rho = (1, 1, 1)$, $j = 1$ and $p \ge 17$: compute $\operatorname{vf}(p, (3, 4, 1))$ and $\operatorname{bexp}(p, (3, 4, 1))$ directly, and compare them with $\operatorname{vf}(p - 12, (1, 1, 1)) + 12$ and $\operatorname{bexp}(p - 12, (1, 1, 1)) + 3$. Hint: both sides give $\operatorname{vf} = 16$ and $\operatorname{bexp} = 4$.
8. Show that $S_{\mathrm{tor}}(p)$ has $7q$, $7q + 7$, $7q + 8$ and $7q + 6$ centers for $r = 1, 11, 7, 5$, and compare with the counts in Remark (2) after Theorem 12.22.29. Hint: count the subdivisions of each plan in Definition 12.22.13; for example $p = 41$ gives $21 + 6 = 27$.
9. Derive the row $D = 7$ of the table after Lemma 12.22.25 from Lemmas 12.22.18 and 12.22.25. Hint: for $C1$ the sides have $\alpha - \beta = 7$ with $\beta$ even and $\alpha - \beta = -1$ with $\alpha$ even, which give $(7, 0)$ and $(0, 1)$.
10. Let $r = 5$. Show that $K_q = (6q + 2, 9q + 3, 3)$, $M_q = (10q + 4, 15q + 6, 5)$ and $E3_q = (4q + 2, 6q + 3, 2)$. Show that $\alpha(M_q) = 1$, $\beta(M_q) = 15q + 6$, $\alpha(E3_q) = -2$ and $\operatorname{bexp}(p, E3_q) = 6q + 5$, as in Proposition 12.22.27, part 2. Hint: $T^q(a, b, c) = (a + 2qc, b + 3qc, c)$, and use $\operatorname{bexp} = 3k' + \gamma$ for a ray with $\alpha < 0$.
11. In the model $(3, 1, 0, 11)$, with $A = t^3 + s^2$ and $B = t \, t'^{11}$, blow up $V(t, s)$, and show that the chart $s = t s_1$ contains a bad point over $P$. Hint: there $A = t^2 + t s_1^2$ and $B = t'^{11}$, so at $t = s_1 = t' = 0$ we have $dA = 0$ and $\operatorname{ord} B = 11$.
12. Let $\rho$ be a ray with $\alpha(\rho) \ge 2$ in state A0 after its $m = 2$ steps, so that $A = \lambda + s_k^2$ near a generic point of the last divisor. Show that the end condition holds there, and explain why the proof needs $\partial \lambda / \partial s_k = 0$ on $\{t = 0\}$. Hint: if $\lambda$ depended on $s_k$ along $\{t = 0\}$, the derivative $\partial A / \partial s_k$ would be $2 s_k + \partial \lambda / \partial s_k$, which could vanish at a zero of $A$.
13. For the model $(13, 1, 1, 2)$, compute $A_1$ and $B_1$ on the chart $\sigma_Q$ of Lemma 12.22.30, and check that the first center of N14 is the point $Q$. Hint: $A_1 = t_1 (\lambda t_1^{11} t_2 + s_1^2)$ and $B_1 = t_2^2$; the cone $\{ES, ET2, (1, 0, 1)\}$ is $\sigma_Q$ itself.
14. Show that each cone $\{ES, ET2, (1, k, k + 1)\}$ and $\{ET2, (1, k, k + 1), (1, k + 1, k + 2)\}$ of N14 is regular, and that the new rays are $(1, k + 1, k + 2)$ and $(2, 2k + 2, 2k + 3)$. Hint: compute the determinants; for the second cone, subtract the second row from the third.
15. Let the crossing be $C1_j = (\mu_j, E3_j)$, and let $c$ be the first center of N2, with ray $(1, 1, 2)$ in $(t, t', s)$. Show that $v_c(y) = 6j + 2$ and $v_c(w) = 9j + 3$, and deduce $R_c \le \tfrac{15}{2}$ from Lemma 12.22.3. Hint: $v_c(y) = n_1 a + n_2 a'$ with $\mu_j = (2j, 3j, 1)$ and $E3_j = (4j + 2, 6j + 3, 2)$, as in the proof of Lemma 12.22.28.
16. Let $K$ be a field of characteristic $p \ne 2$, and let $\lambda \in K[[t, t', s]]$ with $\lambda(0) = 1$. Show that $\lambda$ has a square root $\mu$ with $\mu(0) = 1$, and that $s_1 = s / \mu$ gives $\lambda t^a t'^{a_2} + s^2 = \lambda (t^a t'^{a_2} + s_1^2)$. Hint: write $\lambda = 1 + n$ with $n$ in the maximal ideal, and use the binomial series of $(1 + n)^{1/2}$, whose coefficients lie in $\mathbb{Z}[\tfrac{1}{2}]$.

### What this section does not prove

- For the primes other than the replay primes ($13, 23, 37, 41, 43, 97$ for $S(p)$ and $13, 17, 19, 23, 29, 31, 37, 47, 59, 79, 89, 107$ for $S'(p)$), no full chart replay was run. For them the proof rests on the reduction to finitely many local models, the parametric certificates and the integer certificate.
- It gives no result for $b \le 7$, except through Section 12.16 for $p = 7$. By Remark (2) after Corollary 12.22.5, product centers cannot give $b \le 7$.
- It does not claim that the post-fixes N2, N4, N14 and N17 are the shortest possible, and it gives no conceptual reason why they exist.
- Lean proves only the algebra and the arithmetic of some items, as each item says (tamnd/singularity-lean#1144): the ratio bound of Theorem 12.22.4, chart identities, the level shift, the minimal models and the crossings, and the ray sums of the post-fixes. It does not prove the blowup sequences $S(p)$ and $S'(p)$, Proposition 12.22.12 or Theorems 12.22.29, 12.22.33, 12.22.35 and 12.22.36.
- The greedy sequences of Proposition 12.22.12 follow no formula in $p$, and we make no claim that they have one.

### Status

- Lemmas 12.22.2, 12.22.3, 12.22.6, 12.22.7, 12.22.8, 12.22.10 and 12.22.11, Theorem 12.22.4 and Corollary 12.22.9 are proved here by hand, for the primes stated in each. Corollary 12.22.5 is proved here, given Theorem 12.16.27.
- Proposition 12.22.12 is proved here, given Theorem 12.16.27, with a computer verification of the charts. For $p = 13, 17, 19, 23$ two independent programs certify the sequences. For $p = 29$ and $31$ one program certifies them.
- The results come from a research note of this project on the core of case (R), Section 11, and from its referee report. While we checked it, we corrected these points. (1) In Lemma 12.22.8, part 1, one chart of the third blowup is not a unit near the new divisor at $Y' = 1$. That point lies in the chart of $T_3$. (2) In Lemma 12.22.8, part 4, the exponent of $S_4$ in $B$ is 0 in the last chart, and only the exponent of $Y'$ is at least 2. (3) The note took the base locus after two blowups from the computer runs. Lemma 12.22.6 proves it by hand for every $p \ge 7$. (4) The note said that $\ell_3$ is not a permitted center at $Q$ because it is tangent to $E_2$ there. Theorem 12.16.27 does not ask for normal crossings, so we only say that the sequence does not blow it up at that stage. (5) The note said that the cusp curve on $E_\nu$ is bad whenever $pc > 12k$. It is bad only for $pc \ge 12k + 2$ (Lemma 12.22.10, part 2), and so the curve at the corner of Lemma 12.22.11 is not bad for $p = 13$. (6) The lower bound $b \ge 8$ holds only for sequences of product centers (Remark (2) after Corollary 12.22.5).
- Lemmas 12.22.15, 12.22.17 to 12.22.23, 12.22.25 and 12.22.28 are proved here by hand. Lemma 12.22.16 and Propositions 12.22.24, 12.22.26 and 12.22.27 are proved here by a hand reduction to an exact finite computer check. Theorem 12.22.29 is proved here, given Theorem 12.16.27, and it is computer-assisted. A second program, which shares no code with the first, replays $S(p)$ on a full chart cover and certifies Theorem 12.22.29 for $p = 13, 23, 37, 41, 43, 97$.
- The uniform sequence comes from Section 12 of the same research note and from its referee report. While we checked it, we corrected these points. (7) The finite list of the toric check did not contain the level with $N = 13$, which occurs for $p \equiv 1 \pmod{12}$; Lemma 12.22.16, part (b), adds it. (8) The note did not treat the 1-dimensional orbit of a transition; Lemma 12.22.16 now does. (9) The neighbour at a transition is a ray on the cusp plane with $\alpha < 0$, and its $B$-exponent is $3k' + \gamma$, not $3k'$ (Lemma 12.22.17, part 3). (10) That a D curve has two ends depends on $\Pi$-compatibility, which is a checked property with one exception (Lemma 12.22.16). (11) The $m = 2$ steps near a crossing treat the curve of smaller $\operatorname{pos}$ first, so the crossing with $e_z$ has the model $(p, 0, 2p - 14, 1)$, not $(2p - 14, 1, p, 0)$. (12) The unit $\lambda$ is not constant along a D curve; the proof of Lemma 12.22.21 uses that $\partial \lambda / \partial s_k = 0$ on $\{t = 0\}$. (13) The proof of Lemma 12.22.28 needs $v(y) > 0$, which we check. (14) The step counter of the note caps the ratio at $\tfrac{15}{2}$, so the claim that $\tfrac{15}{2}$ is attained rests on the independent replay, which computes $v(H)$ directly. (15) The cover in the proof of Theorem 12.22.29 now contains the orbits of crossings and transitions and the D curves with $\alpha = 1$.
- Lemmas 12.22.30 and 12.22.31 are proved here by hand. Theorem 12.22.33 is proved here with an exact integer certificate and a hand argument for the unit, and a second exact program proves it again for $p$ outside a short list of integers. Theorems 12.22.35 and 12.22.36 are proved here, given Theorem 12.16.27, and they are computer-assisted. A third program, which shares no code with the others, certifies Theorem 12.22.35 for $p = 13, 17, 19, 23, 29, 31, 37, 47, 59, 79, 89, 107$.
- The post-fixes come from Section 13 of the same research note and from its referee report. While we checked it, we corrected these points. (16) The note called the post-fix for $(3, 1, 0, 11)$ F2, the name of the pre-fix of Proposition 12.22.26; we call the post-fixes N2, N4, N14 and N17. (17) The note said that three programs prove Theorem 12.22.33 for every prime. Only the orbit tests prove it for all $p$ outside the recorded integers; the checks at ten primes and over $\mathbb{Q}$ are cross-checks. (18) The note proved N14 only for $p \ge 23$. The integer certificate of the referee, with part (b) of the proof, gives every $p \ge 7$. Theorem 12.22.35 needs N14 only for $p \equiv 14 \pmod{15}$, so the old bound was enough there. (19) The note did not replay $S'(p)$ with an independent program; the referee did, at twelve primes.

### Notes and references

The ratio bound and the hand computations of this section are elementary: they use only the Gauss extension of a valuation, monomial valuations and the charts of blowups. The toric language follows [Ful93]. The computer part follows the method of Proposition 12.16.51. The uniform sequence $S(p)$, its local models, the parametric certificates and the post-fixes of $S'(p)$ are results of this project, not in a journal, and they were checked by the referees of the research note.

- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, stellar subdivisions, orbits and the charts of regular cones, in Lemmas 12.22.10, 12.22.11 and 12.22.15 to 12.22.17.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 23.7 (a scheme smooth over a perfect field is regular; regularity under flat local homomorphisms), in Corollary 12.22.5 and Theorem 12.22.33.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups commute with flat base change), in Corollary 12.22.5 and Theorem 12.22.33.

### Appendix: reproducibility

This appendix lists the programs behind each computer-assisted statement of the section, and what each run proves. All computations are exact: they use integer arithmetic, computations over $\mathbb{F}_p$, $\mathbb{Q}$ or $\mathbb{Z}$, and Gröbner bases, and no floating point. The Singular runs used Singular 4.4.1, installed with micromamba from conda-forge, on a server, one process at a time. No Lean was run.

**Part 1: Proposition 12.22.12.**

- The search: `c14_engine.py` (the chart engine of Proposition 12.16.51, with the path of Singular in the variable `SING`), `c15_script.py` (the driver with the script `try2`: six fixed steps and up to 40 greedy steps) and `c16_longrun.py` (the same driver with the script `try3`, up to 150 greedy steps, used for $p = 29$ and $31$). Usage: `python3 c16_longrun.py 29 try3`, run from the folder of the scripts, because it imports `c15_script`.
- The first certificate: `c18_fullcover.py` replays the rules of a search log with the engine `ref2_engine.py` of the referee of Proposition 12.16.51. Usage: `python3 c18_fullcover.py 13 c16_try2_p13.log`, with the environment variable `SING` set to the Singular binary. It prints the data of each piece, the final test and the list of problems, and it writes a JSON log. `c17_ratio_check.py` reads a log and prints the number of steps and pieces, the maximal ratio and the centers with $p \mid v(y)$.
- The second certificate: `indep.py` of the referee of Section 11 of the note, for $p = 13, 17, 19, 23$.
- The logs: `c16_try2_p13.log`, `c16_try2_p17.log`, `c16_try2_p19.log`, `c16_try2_p23.log`, `c16_try3_p29.log` and `c16_try3_p31.log` for the search, and `c18_p13.out` to `c18_p31.out` for the first certificate.

**Part 2: the uniform sequence $S(p)$.**

- The certificates: the pure Python scripts `toric.py` and `run_toric.py` (the toric check of Lemma 12.22.16), `bases.py` (the plans of Definition 12.22.13), `local.py`, `minimal.py` and `enum.py` (local fans and minimal models), `pverify.py` (Lemma 12.22.23), `sides.py` and `certify_all.py` (Propositions 12.22.24 and 12.22.26), `cert_tr.py` (Proposition 12.22.27), `sweep.py` with `sweep_lib.py` (Remark (3) after Theorem 12.22.29; usage `python3 sweep.py 37 1500`, about 30 seconds) and `stepcount.py` (the counts of Remark (2)). They need no Singular. The second check of Proposition 12.22.26 is `mkcharts.py` with `chartcheck.py`, which call Singular, with the outputs `check37.out`, `check10007.out` and `neg37.out`.
- The independent replay of Theorem 12.22.29: `gen12.py` (the generator of $S(p)$ from the definitions) and `indep12.py` (the full-cover engine), written by the referee of Section 12 of the note, with the environment variable `SING` set to the Singular binary.
- The replay primes for $S(p)$ are $p = 13, 23, 37, 41, 43, 97$ (Remark (1) after Theorem 12.22.29). The run for $p = 97$ has 311 centers and 1636 final charts, and its final test takes about two minutes.

**Part 3: the post-fixes and $S'(p)$.**

- The definitions: `postfix13.py` holds N2, N4, N14 and N17 as lists of cones in $(t, t', s)$.
- Theorem 12.22.33, part 1, and Remark (1) after it: `eng4.py` (the 4-dimensional toric engine, with the face, center and locality assertions and the three orbit criteria, which records the integers) and `verify13.py` (it replays std and each post-fix and prints the centers, the new rays, the orders, the bad orbits, the irregular cones and the recorded integers; output `verify13.out`).
- Theorem 12.22.33, part 2 (a): the integer certificate of the referee of Section 13 of the note. `tor.py` replays the fixes with its own fan code, and `item1.py` writes, for each of the 110 final charts, a Singular script over the ring $\mathbb{Z}$ that computes a strong standard basis of the Jacobian ideal $J_\sigma$ and prints its constant. The constant is 1 for all 110 charts. The same scripts run over $\mathbb{Q}$ and over $\mathbb{F}_p$ for $p = 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 47, 59, 79, 89, 107, 10007$ as a cross-check.
- Cross-checks of Theorem 12.22.33 (Remark (2)): `cross3d.py` replays the post-fixes with the local checker `local.py` of Part 2 at ten primes, with negative controls (output `cross3d.out`), and `gb4.py` is the Gröbner check in sympy, with its negative control `gbneg.py`.
- Theorem 12.22.35, part (2), and Remark (2) after it: `sweep13.py` is `sweep.py` with the post-fixes. Usage: `python3 sweep13.py 13 1500`, about 35 seconds; output `sweep13_13_1500.out`.
- The independent replay of $S'(p)$ (Remark (1) after Theorem 12.22.35): `glob.py` of the referee of Section 13 builds $S'(p)$ from the text and writes the Singular checks of the final charts. The replay primes for $S'(p)$ are $p = 13, 17, 19, 23, 29, 31, 37, 47, 59, 79, 89, 107$. The same program without Singular runs the sweep over $13 \le p \le 300$.
- The searches that found the post-fixes, `greedy4.py`, `prodonly.py` and `randp.py`, are not needed for any proof.

**Summary.** The table lists each computer-assisted statement, the program that proves it, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Proposition 12.22.12 | `c18_fullcover.py` with `ref2_engine.py`, $p = 13, 17, 19, 23, 29, 31$ | `indep.py`, $p = 13, 17, 19, 23$ |
| Lemma 12.22.16 | `toric.py` at $p = 13, 37, 41, 43, 47$ | `indep12.py` at the replay primes of $S(p)$ |
| Propositions 12.22.24 and 12.22.26 | `certify_all.py` with `pverify.py` | `chartcheck.py` at $p = 37, 10007$; rerun by the referee |
| Proposition 12.22.27 | `cert_tr.py` | rerun by the referee |
| Theorem 12.22.29 | the hand lemmas with the three rows above | `gen12.py` and `indep12.py`, $p = 13, 23, 37, 41, 43, 97$ |
| Theorem 12.22.33 | the integer certificate (`item1.py`) | `eng4.py` with `verify13.py`; `cross3d.py`; `gb4.py` |
| Theorem 12.22.35 | Theorems 12.22.29 and 12.22.33; `sweep13.py` for $13 \le p \le 31$ | `glob.py`, $p = 13, 17, 19, 23, 29, 31, 37, 47, 59, 79, 89, 107$ |
