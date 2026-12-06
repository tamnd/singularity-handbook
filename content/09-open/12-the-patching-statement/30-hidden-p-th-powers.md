---
title: Hidden p-th powers and a second re-embedding
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Ful93, Har, Kol07, Mat, Moh87, HP19a]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Hidden p-th powers and a second re-embedding

Example 12.27.28 gives a pair on $\mathbb{A}^4$ to which the methods of Sections 12.27 and 12.28 do not apply. Let $k$ be algebraically closed of characteristic $p \ge 3$, and let
$$F = (w^2 - y^3)^p + y^{2p - 3} w^2 z^p + x y^{3p}, \qquad x^\gamma = x^a y^b, \tag{12.30.1}$$
with $a, b \ge 0$ not both 0. Theorem 12.27.13 does not apply, because (T2) fails (Example 12.27.28). Theorem 12.28.10 does not apply to the hidden coordinate $q = w^2 - y^3$, because (H4) fails (Proposition 12.28.23). The reason is the same in both cases. On the graph $s = q$ the face $s^p + y^{2p - 3} w^2 z^p$ is $(s + y^2 z)^p$, a $p$-th power that the polynomial $P = s^p + y^{2p - 3} w^2 z^p + x y^{3p}$ does not show. We call it a *hidden $p$-th power*. In this section we prove the strong form of K1 for this pair, for all $p \ge 3$ and all $a, b$ (Theorem 12.30.28).

The natural next step is a second re-embedding with the coordinate $s' = s + y^2 z$, that is, with the hidden coordinate $q' = q + y^2 z$. We first give two general forms of Theorem 12.28.10: Theorem 12.30.10, with several hidden coordinates at once, and Theorem 12.30.17, which re-embeds again over an embedded 4-fold. Then we show that neither applies to this $F$: the condition (H2) fails on a cone of weights where $\operatorname{in} q' = y^2 z$ (Proposition 12.30.20). The way out is to localize. In the chart of the β-structure of Section 12.27 the graph of $q'$ is the change of coordinate $\beta \mapsto r = \beta + z / y$ (Remark 12.30.19), and Theorem 12.30.27 (Theorem RC) runs the procedure of Kollár in the new coordinate on an open toric chart, with a proof that its centers are closed. Theorem 12.30.28 applies it to this $F$.

The last part asks how general this is. For a face $\beta^p + a_1 \beta + a_0$ in the chart of the β-structure, with a monomial $a_1$, a sequence of substitutions $\beta \mapsto \beta - c$ removes all hidden $p$-th powers, with an explicit bound on the number of steps (Theorem 12.30.33). For a general $a_1$ one substitution removes them (Lemma 12.30.36). Example 12.30.38 shows that a face can still be degenerate after this. Problem 12.30.40 lists the open parts.

Section 12.29 asks for the log form $\mathrm{K1}^{\log}$ (Conjecture 12.16.37), and Theorem 12.29.25 collects the cases in which the earlier results of the chapter give it. Theorem 12.30.28 gives the strong form of K1. We do not check the snc clause of Section 12.29 for it.

We say which parts are proved by hand and which parts use a computer. All the proofs in this section are by hand. We cite two results and do not prove them: [Kol07, Theorem 68], through Theorem 12.25.7, and [CJS20, Theorem 0.3], through Theorem 12.16.14 and Lemma 12.16.68, part 5. We also use standard facts from [Har] and [Mat]. No item depends on a computer. Remark 12.30.41 describes the computer checks of the author and of a referee.

### Conventions

We keep the conventions of Sections 12.25, 12.27 and 12.28: the toric notation, the charts of a regular fan with the coordinates $T_i$, "linear on a cone", singular zeros, faces, non-degenerate Laurent polynomials, and the strong form $\mathrm{Princ}_4$ of K1 with the two-sided bookkeeping of Lemma 12.16.68. A function $\min_i l_i$ with linear $l_i$ is linear on a convex cone $\tau$ if and only if one $l_i$ attains the minimum at each ray of $\tau$. (If it is linear, take an $l_i$ that attains it at a point of the relative interior. Then $l_i - \min$ is linear, at least 0 on $\tau$ and 0 at an interior point, so it is 0 on $\tau$.) We call this the *min-of-linear lemma*.

As in Section 12.28, $u$ is a closed point, $\tilde x_c$ is a torus point of the pointwise test (Lemma 12.27.6), and $\xi$ is a point that is not closed. A tuple $(f_1, \dots, f_e)$ of Laurent polynomials has *independent differentials at common torus zeros* if at each torus point where all the $f_i$ vanish, $df_1, \dots, df_e$ are linearly independent. The letter $k$ is the field, and $\ell$ is the number of hidden coordinates. For a polynomial $h$, $\operatorname{val}_h$ and $\operatorname{in}_v h$ are as in Section 12.28, and $\operatorname{in}_\tau h$ is $\operatorname{in}_v h$ for $v$ in the relative interior of $\tau$.

Two clashes of letters are hard to avoid, because we keep the notation of Sections 12.27 and 12.28. In the general theorems $t = (t_1, \dots, t_\ell)$ is the weight of the hidden coordinates. In the sections on the test polynomial, $u = y^2 / w$ and $t = z / y$ are coordinates of the chart of Lemma 12.27.19, and closed points are called $\tilde x$ or $\tilde y$ there. Also $P$ is a polynomial in the general theorems and the plane $m_0^\perp$ of Section 12.27 in the sections on the β-structure. The context always says which is meant. In Section 12.27, $E$ is the vector of Definition 12.27.2, part 5, and $E_\rho$ is the toric divisor of a ray $\rho$. We use the letter $E$ only in these two ways.

### The test polynomial

In this part $k$ is algebraically closed of characteristic $p \ge 3$, the coordinates of $\mathbb{A}^4$ are $x, y, w, z$, and $F$ and $x^\gamma$ are as in (12.30.1), so $\gamma = (a, b, 0, 0)$. Put
$$q = w^2 - y^3, \qquad q' = q + y^2 z, \qquad m_0 = (0, -3, 2, 0), \qquad b_0 = \chi^{m_0} = w^2 / y^3.$$
In characteristic $p$, $(w^2 - y^3)^p = w^{2p} - y^{3p}$, so $F$ has the four terms
$$A = w^{2p}, \qquad B = -y^{3p}, \qquad C = y^{2p - 3} w^2 z^p, \qquad B_x = x y^{3p}.$$

**Lemma 12.30.1 (the faces of $F$).** Let $p \ge 3$.

1. The vertices of $\Gamma(F)$ are the exponents of $A$, $B$ and $C$, and the exponent of $B_x$ is not a vertex. So $J = (x^a y^b, w^{2p}, y^{3p}, y^{2p - 3} w^2 z^p)$.
2. For $v \in \mathbb{R}^4_{\ge 0}$, the face $\operatorname{in}_v F$ has a singular zero on the torus if and only if $\operatorname{in}_v F = A + B = (w^2 - y^3)^p$. This holds if and only if $v$ lies in
$$R_{\deg} = \{ v \in \mathbb{R}^4_{\ge 0} : 2 v_w = 3 v_y, \ v_x > 0, \ v_z > v_y \}.$$
3. (T0) holds, and (T1) holds with $r = 1$, the pair $(m_0, \Lambda = \{1\})$ and no exceptional face. (T3) is empty.
4. $\operatorname{Sing} V(F) = \{y = w = 0\}$.

Lean: none.

Status: proved here.

*Proof.* Part 1. $\Gamma(F)$ is the convex hull of the four exponents plus the orthant. The exponent of $B_x$ is the exponent of $B$ plus $e_x$, so it is not a vertex. Each of $A$, $B$ and $C$ is the unique term of minimal weight at some weight, so its exponent is a vertex. At $e_y + e_z$ the weights of $A$, $B$, $C$ and $B_x$ are $0$, $3p$, $3p - 3$ and $3p$. At $e_x + e_w + e_z$ they are $2p$, $0$, $p + 2$ and $1$. At $(1, 1, 1, 0)$ they are $2p$, $3p$, $2p - 1$ and $3p + 1$.

Part 2. Let $f = \operatorname{in}_v F$. If $f$ contains $B_x$, then $\partial_x f = y^{3p} \ne 0$ on the torus, because $B_x$ is the only term with $x$. If $f$ contains $C$ and not $B_x$, then $\partial_w f = 2 y^{2p - 3} w z^p \ne 0$ on the torus, because $\partial_w A = 2p w^{2p - 1} = 0$, $\partial_w B = 0$ and $p \ne 2$. In the other cases $f$ is $A$, $B$ or $A + B$. A monomial has no zero on the torus. All the partial derivatives of $A + B = (w^2 - y^3)^p$ vanish, and it has zeros on the torus, the points with $w^2 = y^3$. So $f$ has a singular zero on the torus if and only if $f = A + B$. This is the face if and only if the weights $2p v_w$ and $3p v_y$ of $A$ and $B$ are equal and smaller than the weights of $C$ and $B_x$. The weight of $B_x$ minus the weight of $B$ is $v_x$. If $2 v_w = 3 v_y$, the weight of $C$ is $(2p - 3) v_y + 2 v_w + p v_z = 2p v_y + p v_z$, and this is larger than $3p v_y$ if and only if $v_z > v_y$.

Part 3. No coordinate divides $F$: $A$ has no $x$, $y$ and $z$, and $B$ has no $w$. Also $\gamma \ne 0$. By part 2 each singular zero on the torus of each face is a zero of $(w^2 - y^3)^p$ at a weight $v \in R_{\deg} \subseteq m_0^\perp$, and there $b_0 = 1$. So (a) of (T1') holds at each of them with $\Lambda = \{1\}$, and (b) is never needed. With $r = 1$ the condition (T3) is empty.

Part 4. The partial derivatives are
$$\partial_x F = y^{3p}, \qquad \partial_y F = -3 y^{2p - 4} w^2 z^p, \qquad \partial_w F = 2 y^{2p - 3} w z^p, \qquad \partial_z F = 0,$$
because $2p - 3 = -3$ in $k$. At a singular point of $V(F)$, $\partial_x F = 0$ gives $y = 0$, and then $F = w^{2p} = 0$ gives $w = 0$. Conversely $F$ and all the partial derivatives vanish on $\{y = w = 0\}$, because $2p - 4 \ge 2$ and $2p - 3 \ge 3$. $\square$

**Lemma 12.30.2 (identities in characteristic $p$).** Put
$$P_1 = s^p + y^{2p - 3} w^2 z^p + x y^{3p}, \qquad P_2 = s_2^p + y^{2p - 3} z^p s_1 + x y^{3p},$$
$$P' = s'^p + y^{2p - 3} z^p s' - y^{2p - 1} z^{p + 1} + x y^{3p}, \qquad P_T = s'^p + y^{2p - 3} z^p s + x y^{3p}.$$

1. $F = q'^p + y^{2p - 3} z^p q + x y^{3p}$. So $F = P_2(x, q, q')$, and $F = P_1(x, q)$.
2. $F = q'^p + y^{2p - 3} z^p q' - y^{2p - 1} z^{p + 1} + x y^{3p} = P'(x, q')$.
3. $P_T(x, s, s + y^2 z) - P_1(x, s) = y^{2p - 3} z^p (s - q)$. So $P_T(x, s, s + y^2 z) = P_1(x, s)$ on $V(s - q)$.
4. Over $\mathbb{Q}$, with $F$ defined by (12.30.1), the identity of part 1 fails.

Lean: none.

Status: proved here.

*Proof.* Part 1. In characteristic $p$, $q'^p = q^p + y^{2p} z^p$, and $C = y^{2p - 3} z^p (q + y^3) = y^{2p - 3} z^p q + y^{2p} z^p$. So $F = q^p + C + B_x = q'^p + y^{2p - 3} z^p q + x y^{3p}$. Also $q^p = A + B$, so $F = P_1(x, q)$.

Part 2. Substitute $q = q' - y^2 z$ in part 1.

Part 3. $P_T(x, s, s + y^2 z) = s^p + y^{2p} z^p + y^{2p - 3} z^p s + x y^{3p}$, and $P_1(x, s) = s^p + y^{2p - 3} w^2 z^p + x y^{3p}$. The difference is $y^{2p - 3} z^p (y^3 + s - w^2) = y^{2p - 3} z^p (s - q)$.

Part 4. Over $\mathbb{Q}$, $F - q'^p - y^{2p - 3} z^p q - x y^{3p} = q^p + y^{2p} z^p - (q + y^2 z)^p = -\sum_{i = 1}^{p - 1} \binom{p}{i} q^{p - i} (y^2 z)^i$, which is not 0. $\square$

Part 4 says that the identities use the characteristic. Nothing below uses them over $\mathbb{Q}$.

**Lemma 12.30.3 (the β-chart).** Take $E = (0, 1, 2, 1)$ and $\lambda = 1$ as in Lemma 12.27.19, and the coordinates $(x, u, t, b_0) = (x, y^2 / w, z / y, w^2 / y^3)$, so that $y = u^2 b_0$, $w = u^3 b_0^2$ and $z = t u^2 b_0$ (Lemma 12.27.19, part 1). Put $\beta = b_0 - 1$, and let $P = m_0^\perp$ be the plane of Section 12.27.

1. $q = y^3 \beta$ and $q' = y^3 r$ with $r = \beta + t$.
2. $F = u^{6p} b_0^{3p} h_r$ with $h_r = r^p + r t^p - t^{p + 1} + x$. In $\beta$, $F = b_0^{3p} \tilde h$ with $\tilde h = u^{6p} (\beta^p + (1 + \beta) t^p + x)$, and $F^\flat = u^{6p} (\beta^p + t^p + x)$.
3. A weight $v \in P$ is $v = (v_x, 2 v_u, 3 v_u, v_z)$, where $v_u$ is the weight of $u$, and the weight of $t$ is $v_t = v_z - 2 v_u$. At $v$ the weights of $A$ and $B$ are $6p v_u$, the weight of $C$ is $6p v_u + p v_t$, and the weight of $B_x$ is $6p v_u + v_x$. So $\operatorname{val}(v) = 6p v_u + \min(0, p v_t)$ on $P \cap \mathbb{R}^4_{\ge 0}$.
4. $P \cap \mathbb{R}^4_{\ge 0} = \{v_x \ge 0, \ v_u \ge 0, \ v_t \ge -2 v_u\}$ in the coordinates $(v_x, v_u, v_t)$ of $P_N$.

Lean: none.

Status: proved here.

*Proof.* Part 1. $w^2 - y^3 = u^6 b_0^4 - u^6 b_0^3 = y^3 (b_0 - 1)$, and $y^2 z = y^3 \cdot z / y = y^3 t$.

Part 2. By Lemma 12.30.2, part 2, and part 1, $F = y^{3p} r^p + y^{2p} z^p r - y^{2p - 1} z^{p + 1} + x y^{3p}$. Here $y^{2p} z^p = y^{3p} t^p$, $y^{2p - 1} z^{p + 1} = y^{3p} t^{p + 1}$ and $y^{3p} = u^{6p} b_0^{3p}$. In $\beta$, $r^p + r t^p - t^{p + 1} = \beta^p + t^p + \beta t^p$. The formula for $F^\flat$ is in Example 12.27.28.

Part 3. The weight of $u = y^2 / w$ is $2 v_y - v_w$. On $P$, $2 v_w = 3 v_y$, so $v_y = 2 v_u$ and $v_w = 3 v_u$. The weights of the four terms are $2p v_w = 6p v_u$, $3p v_y = 6p v_u$, $(2p - 3) v_y + 2 v_w + p v_z = 4p v_u + p v_z = 6p v_u + p v_t$ and $6p v_u + v_x$. On the orthant $v_x \ge 0$, so the minimum is $6p v_u + \min(0, p v_t)$.

Part 4. $v_y = 2 v_u$, $v_w = 3 v_u$ and $v_z = v_t + 2 v_u$. $\square$

**Remark 12.30.4 (the failure of (T2)).** At the weights $(v, w_\beta)$ with $v \in P \cap \mathbb{R}^4_{\ge 0}$, $0 < p w_\beta = p v_t < v_x$, the face of $F^\flat$ is $u^{6p} (\beta^p + t^p) = u^{6p} (\beta + t)^p$, and (T2) fails. This is Example 12.27.28. It shows that class 3 of Proposition 12.27.27 needs a condition on the other faces, which is correction (11) of Section 12.27. This was found in the referee reports on the research note of Section 12.27, and it is not new here. The new content of this section is K1 for this pair, Theorem 12.30.28. The substitution $r = \beta + t$ of Lemma 12.30.3 turns the face $(\beta + t)^p$ into $r^p$.

**Example 12.30.5 (the first re-embedding, $p \ge 3$).** Take $\ell = 1$, the hidden coordinate $q$, the polynomial $P_1$ of Lemma 12.30.2 and $L = s - q$, as in Proposition 12.28.23. This extends Proposition 12.28.23 to $p \ge 3$.

1. (H0), (H1) and (H2) of Definition 12.28.1 hold.
2. Let $v \in \mathbb{R}^4_{\ge 0}$ with $2 v_w = 3 v_y$ and $0 < p (v_z - v_y) < v_x$, and put $t = 2 v_y + v_z$. Then $t > \operatorname{val}_q(v)$, $\operatorname{in}_{(v, t)} P_1 = s^p + C$ and $\operatorname{in}_{(v, t)} L = -(w^2 - y^3)$. On $\{w^2 = y^3\}$,
$$d(\operatorname{in}_{(v, t)} P_1) = -y^{2p - 3} z^p \, d(\operatorname{in}_{(v, t)} L),$$
and the common zeros on $\hat T$ are the points with $w^2 = y^3$ and $s = -y^2 z$. So (H4) fails. On $V(\operatorname{in} L)$ the face $s^p + C$ is $(s + y^2 z)^p$, a hidden $p$-th power. If $a \ge 1$ and $v_x$ is large, $\hat\varphi(v, t) > 0$.
3. For each $(v, t)$ with $v \in \mathbb{R}^4_{\ge 0}$ and $t \ge \operatorname{val}_q(v)$, $\operatorname{in}_{(v, t)} P_1$ does not vanish identically on any irreducible component of $V(\operatorname{in}_{(v, t)} L) \cap \hat T$.

We did not check (H3) for $P_1$. It is not needed below.

Lean: none.

Status: proved here.

*Proof.* Part 1. At $v \in \mathbb{R}^4_{\ge 0}$, $\operatorname{in}_v q$ is $w^2$, $-y^3$ or $w^2 - y^3$. A monomial has no zero on the torus. The exponents of the binomial differ by $m_0 = (0, -3, 2, 0) \notin p M$, so by Corollary 12.27.17 it has no singular zero on the torus. This is (H0). (H1) is Lemma 12.30.2, part 1. For (H2): $P_1(x, q) = q^p + C + B_x$, and $q^p = A + B$. So the four terms of $F$ are distinct monomials, each coming from one monomial of $P_1(x, \cdot)$, and $\operatorname{val}_F(v) = \min(p \operatorname{val}_q(v), \operatorname{wt}_v C, \operatorname{wt}_v B_x) = \operatorname{val}_{P_1}(v, \operatorname{val}_q(v))$.

Part 2. $\operatorname{val}_q(v) = 3 v_y$, and $t > 3 v_y$ because $v_z > v_y$. At $(v, t)$ the weights of $s^p$, $C$ and $B_x$ are $p t = 2p v_y + p v_z$, $2p v_y + p v_z$ (as in Lemma 12.30.1) and $3p v_y + v_x > 2p v_y + p v_z$. This gives the faces, by (12.28.1). In the order $x, y, w, z, s$,
$$d(s^p + C) = (0, \ (2p - 3) y^{2p - 4} w^2 z^p, \ 2 y^{2p - 3} w z^p, \ 0, \ 0), \qquad d(-(w^2 - y^3)) = (0, \ 3 y^2, \ -2 w, \ 0, \ 0).$$
On $w^2 = y^3$, $(2p - 3) y^{2p - 4} w^2 z^p = -3 y^{2p - 1} z^p$, so the first vector is $-y^{2p - 3} z^p$ times the second. The common zeros are the points with $w^2 = y^3$ and $s^p + y^{2p} z^p = (s + y^2 z)^p = 0$. For $a \ge 1$, $\hat\varphi(v, t) = a v_x + b v_y - (2p v_y + p v_z)$, which is positive for $v_x$ large, and the conditions on $v$ allow $v_x$ to be large.

Part 3. If $t = \operatorname{val}_q(v)$, then $V(\operatorname{in} L) \cap \hat T$ is the graph of $\operatorname{in}_v q$ over $T \setminus V(\operatorname{in}_v q)$, which is irreducible. The restriction of $\operatorname{in}_{(v, t)} P_1$ to it is $\operatorname{in}_{(v, t)} P_1(x, \operatorname{in}_v q)$, which is the part of weight $\operatorname{val}_{P_1}(v, t)$ of $P_1(x, q(x)) = F$. By (H2) this is $\operatorname{in}_v F \ne 0$. If $t > \operatorname{val}_q(v)$, then $V(\operatorname{in} L) \cap \hat T = V(\operatorname{in}_v q) \times \mathbb{G}_m$, where the factor $\mathbb{G}_m$ is the coordinate $s$. It is empty unless $\operatorname{in}_v q = w^2 - y^3$, and then it is irreducible, because $\{w^2 = y^3\} \cap T = \{b_0 = 1\}$ is a torus of dimension 3. If $\operatorname{in}_{(v, t)} P_1$ contains $s^p$, it depends on $s$, so it does not vanish on this set. Otherwise it is $C$, $B_x$ or $C + B_x$. A monomial has no zero on the torus, and on $w^2 = y^3$, $C + B_x = y^{2p} (z^p + x y^p) \ne 0$. $\square$

So the face pair of (H4) that fails is a hidden $p$-th power, and the condition of the (NC) step of Lemma 12.28.8 holds. This suggests a second re-embedding with $s' = s + y^2 z$.

### Several hidden coordinates

We first extend Theorem 12.28.10 to several hidden coordinates $q_1, \dots, q_\ell$ at once. The proof is the proof of Theorem 12.28.10. The only new ingredient is a transversality lemma for complete intersections.

**Definition 12.30.6 (the setting with $\ell$ hidden coordinates).** Let $k$ be algebraically closed of characteristic $p \ge 0$. Let $F$ and $x^\gamma$ satisfy (T0) of Definition 12.27.2, and let $D$, $G$, $Z$, $\operatorname{val} = \operatorname{val}_F$, $g$, $\varphi$, $\mu$ and $J$ be as there. Let $\ell \ge 1$, let $q_1, \dots, q_\ell \in k[x_1, \dots, x_4]$ and $P \in k[x_1, \dots, x_4, s_1, \dots, s_\ell]$, and put $L_j = s_j - q_j$. Put $\hat N = N \oplus \mathbb{Z}^\ell$ and $\hat M = M \oplus \mathbb{Z}^\ell$, with the characters $s_j = \chi^{(0, e_j)}$ and the rays $e_{s_j} = (0, e_j)$, and let $\hat T$ be the torus of $\hat N$. A weight on $\hat N$ is a pair $(v, t)$ with $t = (t_1, \dots, t_\ell)$, where $t_j$ is the weight of $s_j$. Put $\operatorname{val}_q(v) = (\operatorname{val}_{q_1}(v), \dots, \operatorname{val}_{q_\ell}(v))$, and write $t \ge \operatorname{val}_q(v)$ if $t_j \ge \operatorname{val}_{q_j}(v)$ for each $j$.

1. (H0$_\ell$) For each $v \in \mathbb{R}^4_{\ge 0}$ and each nonempty $\Delta \subseteq \{1, \dots, \ell\}$, the tuple $(\operatorname{in}_v q_j)_{j \in \Delta}$ has independent differentials at common torus zeros.
2. (H1$_\ell$) $F = P(x, q_1, \dots, q_\ell)$.
3. (H2$_\ell$) $\operatorname{val}_F(v) = \operatorname{val}_P(v, \operatorname{val}_q(v))$ for each $v \in \mathbb{R}^4_{\ge 0}$.
4. (H3$_\ell$) For each cone $\tau \subseteq \mathbb{R}^4_{\ge 0}$ on which $\operatorname{val}_F$ is linear and for which $\operatorname{in}_\tau F$ is not a monomial, each $\operatorname{val}_{q_j}$ is linear on $\tau$.
5. Let $\hat\gamma = (\gamma, 0)$, $\hat g(v, t) = g(v)$, $\hat\varphi = \hat g - \operatorname{val}_P$ and $\hat\mu = \min(\hat g, \operatorname{val}_P)$. Let $\hat J$ be the ideal generated by $\chi^{\hat\gamma} = x^\gamma$ and the monomials $\chi^n$ with $n$ a vertex of $\Gamma(P) \subseteq \mathbb{R}^{4 + \ell}_{\ge 0}$.
6. (H4$_\ell$) Let $(v, t)$ with $v \in \mathbb{R}^4_{\ge 0}$ and $t \ge \operatorname{val}_q(v)$, and let $\zeta \in \hat T(k)$ be a common zero of $\operatorname{in}_{(v, t)} P, \operatorname{in}_{(v, t)} L_1, \dots, \operatorname{in}_{(v, t)} L_\ell$ at which these $\ell + 1$ differentials are linearly dependent. Then $t = \operatorname{val}_q(v)$, and $v$ lies in the relative interior of a face $\omega$ of the orthant on which $\mu$ and all the $\operatorname{val}_{q_j}$ are linear.
7. (H4$_\ell^G$) The same as (H4$_\ell$), but only for the $(v, t)$ with $\hat\varphi(v, t) > 0$.
8. A face $\omega$ of the orthant is *exceptional* if (H4$_\ell^G$) occurs for it, that is, if there are $(v, t)$ with $\hat\varphi(v, t) > 0$ and $\zeta$ as in (H4$_\ell$) with $v$ in the relative interior of $\omega$. Put $S_{\rm exc} = \operatorname{Sing} V(F) \cap \bigcup_{\omega \text{ exceptional}} O_\omega$, and let $B_H$ be its closure in $\mathbb{A}^4$.

Lean: none.

For $\ell = 1$, (H0$_1$) to (H4$_1$) are (H0) to (H4) of Definition 12.28.1. On the region $t \ge \operatorname{val}_q(v)$ we have $\operatorname{val}_{L_j}(v, t) = \min(t_j, \operatorname{val}_{q_j}(v)) = \operatorname{val}_{q_j}(v)$, and
$$\operatorname{in}_{(v, t)} L_j = s_j - \operatorname{in}_v q_j \ \text{ if } t_j = \operatorname{val}_{q_j}(v), \qquad \operatorname{in}_{(v, t)} L_j = -\operatorname{in}_v q_j \ \text{ if } t_j > \operatorname{val}_{q_j}(v). \tag{12.30.2}$$

**Lemma 12.30.7 (transversality of complete intersections).** Let $\Sigma$ be a regular fan in $N_{\mathbb{R}}$, where $N$ has any rank $n$. Let $f_1, \dots, f_e \in k[M]$ be Laurent polynomials such that each $\operatorname{val}_{f_i}$ is linear on each cone of $\Sigma$, and such that for each $v \in |\Sigma|$ the tuple $(\operatorname{in}_v f_1, \dots, \operatorname{in}_v f_e)$ has independent differentials at common torus zeros. Let $V$ be the closure of $V(f_1, \dots, f_e) \cap T_N$ in $X_\Sigma$. Let $\sigma \in \Sigma$, and for each $i$ let $\chi^{m_i}$ be a monomial of $f_i$ that attains $\operatorname{val}_{f_i}$ at each ray of $\sigma$.

1. $\tilde f_i = \chi^{-m_i} f_i$ is regular on $U_\sigma$, and $V \cap U_\sigma = V(\tilde f_1, \dots, \tilde f_e)$.
2. Let $\gamma$ be a face of $\sigma$, with the rays $\rho_j$ for $j$ in a set $I$, and let $u$ be a closed point of $V \cap O_\gamma$. Then $d\tilde f_1(u), \dots, d\tilde f_e(u)$ and the $dT_j(u)$, $j \in I$, are linearly independent.
3. $V$ is empty or regular of pure codimension $e$. For $\gamma \in \Sigma$, the scheme $V \cap V(\gamma)$ is empty or regular of pure codimension $\dim \gamma$ in $V$, and its connected components are its irreducible components, which are pairwise disjoint.

Lean: none.

Status: proved here.

The monomials $\chi^{m_i}$ exist by the min-of-linear lemma.

*Proof.* Step 1 (the chart). Let $\rho_1, \dots, \rho_l$ be the rays of $\sigma$. They are part of a basis of $N$. Complete them by $\nu_{l+1}, \dots, \nu_n$, and let $T_1, \dots, T_n$ be the characters of the dual basis. Then $U_\sigma \cong \mathbb{A}^l \times \mathbb{G}_m^{n - l}$ with the coordinates $T_i$. We do not assume that $\sigma$ is maximal or of full dimension. For each exponent $m$ of $f_i$, $m - m_i \in \sigma^\vee$, so $\tilde f_i$ is a polynomial in $T_1, \dots, T_l$ and a Laurent polynomial in $T_{l+1}, \dots, T_n$. Write $\tilde f_i = g_i + h_i$, where $g_i$ is $\tilde f_i$ with $T_j = 0$ for $j \in I$, and $h_i$ lies in the ideal of the $T_j$, $j \in I$. For $v$ in the relative interior of $\gamma$, $\operatorname{in}_v f_i = \chi^{m_i} g_i$ on the torus, as in the proof of Lemma 12.27.6.

Step 2 (a dependence). Suppose that $u \in O_\gamma$, $\tilde f_i(u) = 0$ for each $i$, and $\sum_i \lambda_i \, d\tilde f_i(u) + \sum_{j \in I} \mu_j \, dT_j(u) = 0$ with coefficients not all 0. The $dT_j(u)$ are independent, so $\lambda \ne 0$. Since $T_j(u) = 0$ for $j \in I$, each $dh_i(u)$ lies in the span of the $dT_j(u)$, $j \in I$. So the $T_{j'}$-entries of $\sum_i \lambda_i \, dg_i(u)$ vanish for $j' \notin I$. The $g_i$ do not depend on the $T_j$, $j \in I$, so $\sum_i \lambda_i \, dg_i(u) = 0$. Also $g_i(u) = \tilde f_i(u) = 0$.

Step 3 (the torus translation). For $c \in (k^*)^I$ let $\tilde x_c$ be the point with $T_j = c_j$ for $j \in I$ and $T_{j'} = T_{j'}(u)$ for $j' \notin I$. Since $u \in O_\gamma$, $T_{j'}(u) \ne 0$ for $j' \notin I$, so $\tilde x_c$ lies on the torus. The $g_i$ do not depend on the $T_j$, $j \in I$, so $g_i(\tilde x_c) = 0$ and $\sum_i \lambda_i \, dg_i(\tilde x_c) = 0$. At $\tilde x_c$, $\operatorname{in}_v f_i = \chi^{m_i} g_i$ vanishes, and $d(\operatorname{in}_v f_i) = \chi^{m_i} dg_i$ there, because $g_i(\tilde x_c) = 0$. So $\sum_i \lambda_i \chi^{-m_i}(\tilde x_c) \, d(\operatorname{in}_v f_i)(\tilde x_c) = 0$. The $T_i$ are the characters of a basis of $M$, so their differentials form a basis of the cotangent space at each torus point, and the dependence holds in any coordinates. So $\tilde x_c$ is a common torus zero of the face tuple at $v$ with dependent differentials. This contradicts the hypothesis, and proves part 2 for the points of $V(\tilde f_\bullet)$.

Step 4 (the closure). By step 3 with $\gamma$ the face of $\sigma$ with $u \in O_\gamma$, the $d\tilde f_i(u)$ are independent at each closed point $u$ of $V(\tilde f_\bullet)$. So $V(\tilde f_\bullet)$ is regular of pure codimension $e$ at its closed points, and so at all its points [Mat, Theorem 19.3]. Let $Y$ be an irreducible component of $V(\tilde f_\bullet)$. Suppose that $Y \subseteq V(T_j)$ for some $j \le l$. Each closed point $u$ of $V(\tilde f_\bullet, T_j)$ lies on an orbit $O_{\gamma'}$ with $\rho_j \in \gamma'$, so by step 3 the differentials $d\tilde f_i(u)$ and $dT_j(u)$ are independent. So $V(\tilde f_\bullet, T_j)$ has codimension $e + 1$, and it cannot contain the component $Y$ of codimension $e$. So each component meets the torus $\{T_1 \cdots T_l \ne 0\}$, and $V(\tilde f_\bullet)$ is the closure in $U_\sigma$ of $V(\tilde f_\bullet) \cap T_N = V(f_\bullet) \cap T_N$. This is part 1, and part 2 follows from step 3.

Part 3. The charts $U_\sigma$ cover $X_\Sigma$, so $V$ is regular of pure codimension $e$ by step 4. Let $u$ be a closed point of $V \cap V(\gamma)$, and let $u \in O_{\gamma'}$. Then $\gamma$ is a face of $\gamma'$, and near $u$ the scheme $V \cap V(\gamma)$ is $V(\tilde f_\bullet, T_j : \rho_j \in \gamma)$ in the chart $U_{\gamma'}$. By part 2 these $e + \dim \gamma$ differentials are independent at $u$. So the scheme is regular at $u$, of codimension $\dim \gamma$ in $V$, and so at all its points [Mat, Theorem 19.3]. The local rings of a regular scheme are domains, so two irreducible components do not meet. $\square$

Now we build the fan. Call a cone $\tau$ of a fan in $\mathbb{R}^4_{\ge 0}$ a *q-cone* if each $\operatorname{val}_{q_j}$ is linear on $\tau$. For a q-cone $\tau$ fix exponents $m_{q_j} = m_{q_j}(\tau)$ of $q_j$ that attain $\operatorname{val}_{q_j}$ at each ray of $\tau$. If $\tau$ has the rays $\rho_1, \dots, \rho_l$, and $\Delta \subseteq \{1, \dots, \ell\}$, put
$$\operatorname{lift}(\tau) = \operatorname{cone}\big( (\rho_i, \operatorname{val}_q(\rho_i)) : i \le l \big), \qquad \hat\tau_\Delta = \operatorname{lift}(\tau) + \operatorname{cone}(e_{s_j} : j \in \Delta), \qquad \hat\tau = \hat\tau_{\{1, \dots, \ell\}}.$$
Since each $\operatorname{val}_{q_j}$ is linear on $\tau$,
$$\hat\tau_\Delta = \{ (v, t) : v \in \tau, \ t_j = \operatorname{val}_{q_j}(v) \text{ for } j \notin \Delta, \ t_j \ge \operatorname{val}_{q_j}(v) \text{ for } j \in \Delta \}.$$
Put $S_{j, \tau} = \chi^{(-m_{q_j}, e_j)}$ and $\tilde q_{j, \tau} = q_j / \chi^{m_{q_j}}$.

**Lemma 12.30.8 (the lifted fan and the graph).** Let $\Sigma_M$ be a regular fan in $\mathbb{R}^4_{\ge 0}$ such that $X_M = X_{\Sigma_M}$ is quasi-projective over $k$ and over $\bar{\mathbb{Q}}$. Let $W$ be the union of the charts $U_\tau$ over the q-cones $\tau$ of $\Sigma_M$, and let $\hat\Sigma$ be the set of the cones $\hat\tau_\Delta$ over all q-cones $\tau$ and all $\Delta \subseteq \{1, \dots, \ell\}$.

1. $\hat\Sigma$ is a regular fan in $\hat N_{\mathbb{R}}$ with $|\hat\Sigma| \subseteq \mathbb{R}^{4 + \ell}_{\ge 0}$. The faces of $\hat\tau_\Delta$ are the cones $\hat\sigma_{\Delta'}$ for the faces $\sigma$ of $\tau$ and the subsets $\Delta' \subseteq \Delta$, and $\hat\tau_\Delta \cap \hat\tau'_{\Delta''} = (\tau \cap \tau')^\wedge_{\Delta \cap \Delta''}$.
2. $(m, n) \in \hat\tau^\vee$ if and only if $n \in \mathbb{Z}^\ell_{\ge 0}$ and $m + \sum_j n_j m_{q_j} \in \tau^\vee$. So $U_{\hat\tau} = U_\tau \times \mathbb{A}^\ell$ with the coordinates $S_{j, \tau}$ on $\mathbb{A}^\ell$.
3. The projection $\hat N \to N$ gives a toric morphism $\pi \colon X_{\hat\Sigma} \to W$ with $\pi^{-1}(U_\tau) = U_{\hat\tau}$. There is a closed embedding $\Psi \colon W \to X_{\hat\Sigma}$ with $\pi \circ \Psi = \mathrm{id}_W$ and $\Psi^* \chi^{(m, n)} = \chi^m q_1^{n_1} \cdots q_\ell^{n_\ell}$. On $U_\tau$ it is the graph of $(\tilde q_{1, \tau}, \dots, \tilde q_{\ell, \tau})$.
4. Put $\widehat W = \Psi(W)$. Then $\widehat W \cap U_{\hat\tau} = V(\tilde L_1, \dots, \tilde L_\ell)$ with $\tilde L_j = S_{j, \tau} - \tilde q_{j, \tau} = \chi^{-(m_{q_j}, 0)} L_j$, $\widehat W \cap \hat T = V(L_1, \dots, L_\ell) \cap \hat T$, and $\widehat W$ is the closure of $V(L_\bullet) \cap \hat T$ in $X_{\hat\Sigma}$. If $F = P(x, q)$, then $\Psi^* P = F$, and $\Psi^* \chi^{\hat\gamma} = x^\gamma$. For a ray $\rho$ of a q-cone, $\Psi^* T_{\operatorname{lift}(\rho)} = T_\rho$ in the charts.
5. $X_{\hat\Sigma}$ is the total space of the vector bundle $\mathcal{L}_1 \oplus \dots \oplus \mathcal{L}_\ell$ over $W$, where $\mathcal{L}_j$ is the line bundle with the transition functions $\chi^{m_{q_j}(\tau') - m_{q_j}(\tau)}$. It is quasi-projective over $k$ and over $\bar{\mathbb{Q}}$, the generators of $\hat J$ are regular on it, and Theorem 12.25.7 applies to $(\hat\Sigma, \hat J)$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The map $(v, t') \mapsto (v, t' + \operatorname{val}_q(v))$, with $\operatorname{val}_q(v) = (\langle v, m_{q_j} \rangle)_j$, is a linear automorphism of $\hat N$, and it maps $\tau \times \operatorname{cone}(e_j : j \in \Delta)$ onto $\hat\tau_\Delta$. So the faces of $\hat\tau_\Delta$ are the images of the faces $\sigma \times \operatorname{cone}(e_j : j \in \Delta')$, that is, the $\hat\sigma_{\Delta'}$. The rays of $\tau$ are part of a basis of $N$, so the lifted rays and the $e_{s_j}$ are part of a basis of $\hat N$, and $\hat\tau_\Delta$ is regular. The intersection formula follows from the description of $\hat\tau_\Delta$ as a set, because $\tau \cap \tau'$ is a common face, so a q-cone, and the $\operatorname{val}_{q_j}$ are functions on $N_{\mathbb{R}}$. It is a face of both cones. On the orthant $t_j \ge \operatorname{val}_{q_j}(v) \ge 0$, because $q_j$ is a polynomial.

Part 2. The pairing of $(m, n)$ with $e_{s_j}$ is $n_j$, and with $(\rho_i, \operatorname{val}_q(\rho_i))$ it is $\langle \rho_i, m + \sum_j n_j m_{q_j} \rangle$. So $(m, n) = (m + \sum_j n_j m_{q_j}, 0) + \sum_j n_j (-m_{q_j}, e_j)$, and $k[\hat\tau^\vee \cap \hat M] = k[\tau^\vee \cap M][S_{1, \tau}, \dots, S_{\ell, \tau}]$.

Part 3. As in Lemma 12.28.4, part 3, coordinate by coordinate. The cones of $\hat\Sigma$ that map into $\tau$ are the faces of $\hat\tau$, so $\pi^{-1}(U_\tau) = U_{\hat\tau}$. Each $\tilde q_{j, \tau}$ is regular on $U_\tau$, and $\Psi$ on $U_\tau$ is $S_{j, \tau} \mapsto \tilde q_{j, \tau}$. Then $\Psi^* \chi^{(m, n)} = \chi^{m + \sum n_j m_{q_j}} \prod_j \tilde q_{j, \tau}^{n_j} = \chi^m \prod_j q_j^{n_j}$, which does not depend on $\tau$. So the maps glue. On $U_{\hat\tau}$ the image is a graph, which is closed, so $\Psi$ is a closed embedding.

Part 4. As in Lemma 12.28.4, part 4. A point of $\hat T$ lies over $T$ and has all $s_j \ne 0$, so $\widehat W \cap \hat T = V(L_\bullet) \cap \hat T$. The set $W$ is irreducible, so $\widehat W$ is irreducible, and it meets $\hat T$, so it is the closure of $\widehat W \cap \hat T$. With a basis $\rho_i$, $\nu_j$ of $N$ as in Lemma 12.28.4, part 4, the dual basis of the basis $(\rho_i, \operatorname{val}_q(\rho_i))$, $(\nu_j, \operatorname{val}_q(\nu_j))$, $e_{s_j}$ of $\hat N$ is $(m_i, 0)$ and $(-m_{q_j}, e_j)$, which gives $\Psi^* T_{\operatorname{lift}(\rho_i)} = T_{\rho_i}$.

Part 5. On $U_\tau \cap U_{\tau'} = U_{\tau \cap \tau'}$, $S_{j, \tau} = \chi^{(m_{q_j}(\tau') - m_{q_j}(\tau), 0)} S_{j, \tau'}$, and $m_{q_j}(\tau') - m_{q_j}(\tau)$ vanishes on $\tau \cap \tau'$, because both exponents give $\operatorname{val}_{q_j}$ there. So the character is a unit on $U_{\tau \cap \tau'}$, and $X_{\hat\Sigma}$ is the total space of $\bigoplus_j \mathcal{L}_j$. This total space is open in the projective bundle $\mathbb{P}(\mathcal{O} \oplus \bigoplus_j \mathcal{L}_j)$, which is projective over $W$ [Har, II, Section 7]. $W$ is open in $X_M$, which is quasi-projective. So $X_{\hat\Sigma}$ is quasi-projective, over $\bar{\mathbb{Q}}$ as over $k$. The generators of $\hat J$ are characters with exponents in $\mathbb{Z}^{4 + \ell}_{\ge 0}$, and $|\hat\Sigma|$ lies in the orthant, so they are regular. $\square$

**Lemma 12.30.9 (transversality of the embedded 4-fold).** Assume (H0$_\ell$), and keep the setting of Lemma 12.30.8. Let $\Sigma'$ be a fan obtained from $\hat\Sigma$ by finitely many star subdivisions, and let $\widehat W'$ be the closure of $V(L_\bullet) \cap \hat T$ in $X_{\Sigma'}$.

1. $\widehat W'$ is the strict transform of $\widehat W$, and it is irreducible.
2. Each $\operatorname{val}_{L_j}$ is linear on each cone of $\Sigma'$, and the face tuples $(\operatorname{in}_{(v, t)} L_1, \dots, \operatorname{in}_{(v, t)} L_\ell)$, $(v, t) \in |\Sigma'|$, have independent differentials at common torus zeros. So Lemma 12.30.7 applies to $L_1, \dots, L_\ell$ on $\Sigma'$.
3. $\widehat W'$ is regular. For $\gamma \in \Sigma'$, $\widehat W' \cap V(\gamma)$ is empty or regular of pure codimension $\dim \gamma$ in $\widehat W'$, and its components are pairwise disjoint.
4. Let $\gamma \in \Sigma'$ with $\dim \gamma \ge 2$, and let $\Sigma''$ be the star subdivision at $\gamma$. Then the strict transform of $\widehat W'$ in $X_{\Sigma''}$ is the blowup of $\widehat W'$ along $\widehat W' \cap V(\gamma)$, that is, the result of the blowups along its components, one at a time, in any order.

Lean: none.

Status: proved here.

*Proof.* Part 1. The morphism $X_{\Sigma'} \to X_{\hat\Sigma}$ is a composite of blowups, and it is an isomorphism over $\hat T$. The projection $(x, s) \mapsto x$ maps $V(L_\bullet) \cap \hat T$ isomorphically onto $T \setminus V(q_1 \cdots q_\ell)$, which is irreducible. So the strict transform is the closure of $V(L_\bullet) \cap \hat T$, and it is irreducible.

Part 2. On $|\hat\Sigma|$, $\operatorname{val}_{L_j}(v, t) = \operatorname{val}_{q_j}(v)$, which is linear on each cone of $\hat\Sigma$, and so on each cone of $\Sigma'$. Let $(v, t) \in |\Sigma'|$, so $t \ge \operatorname{val}_q(v)$ and $v \in \mathbb{R}^4_{\ge 0}$, and put $\Delta = \{j : t_j > \operatorname{val}_{q_j}(v)\}$. Let $\zeta$ be a common torus zero of the faces of the $L_j$ with $\sum_j \lambda_j \, d(\operatorname{in} L_j)(\zeta) = 0$. By (12.30.2), for $j \notin \Delta$ the face $\operatorname{in} L_j = s_j - \operatorname{in}_v q_j$ is the only face of the tuple that contains $s_j$, and its $ds_j$-entry is 1. So $\lambda_j = 0$ for $j \notin \Delta$. The remaining faces are $-\operatorname{in}_v q_j$, $j \in \Delta$, and the $x$-part of $\zeta$ is a common torus zero of them. If $\Delta \ne \emptyset$, (H0$_\ell$) gives $\lambda_j = 0$ for $j \in \Delta$.

Part 3 is Lemma 12.30.7, part 3. Part 4. By [Har, II, Corollary 7.15], the strict transform of the closed subscheme $\widehat W'$ under the blowup along $V(\gamma)$ is the blowup of $\widehat W'$ along $\widehat W' \cap V(\gamma)$. By part 3 this scheme is the disjoint union of its components, so the blowup is the composite of the blowups along the components, in any order. $\square$

**Theorem 12.30.10 (Theorem $H_\ell$, several hidden coordinates).** Let $k$ be algebraically closed, and assume (T0), (H0$_\ell$), (H1$_\ell$), (H2$_\ell$), (H3$_\ell$) and (H4$_\ell^G$). Let $\Pi_H$ be Stage M followed by Stage Q, built as in Theorem 12.28.10 with the fan $\hat\Sigma$ of Lemma 12.30.8 and the embedded 4-folds $\widehat W_i$, the closures of $V(L_\bullet) \cap \hat T$. Then $\Pi_H \colon X_N \to \mathbb{A}^4_k$ is a finite sequence of blowups of Lemma 12.16.68 for $D$ and $G$, with centers that are regular, irreducible and closed. The centers of Stage M map into $Z \cap V(J)$, and the centers of Stage Q map into $Z \cap V(\Psi^* \hat J)$, where $\Psi^* \hat J = (x^\gamma) + (x^m q_1^{n_1} \cdots q_\ell^{n_\ell} : (m, n) \text{ a vertex of } \Gamma(P))$. $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B_H$. If $S_{\rm exc} = \emptyset$, then K1 holds for $(\mathbb{A}^4_k, (F, x^\gamma))$ in the strong form.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* We follow Lemmas 12.28.3 to 12.28.9 and the proof of Theorem 12.28.10, and we list the changes. The (H4$_\ell^G$) is used in only two places, steps 4 and 7 below, and both have $\hat\varphi > 0$.

Step 1 (Stage M). Lemma 12.28.3 holds with "q-cone" in the sense above, with (H4$_\ell^G$) in place of (H4) and (H3$_\ell$) in place of (H3). Its proof uses (H4) only to know that $\mu$ is linear on each exceptional face, and (H3) only to put $Z_M$ in $W$. So $Z_M \subseteq W$, and $X_M$ is projective over $\mathbb{A}^4$.

Step 2 (the fan and the 4-folds). Lemmas 12.30.8 and 12.30.9 replace Lemmas 12.28.4 and 12.28.5. By Lemma 12.30.8, part 5, Theorem 12.25.7 gives fans $\hat\Sigma = \hat\Sigma_0, \dots, \hat\Sigma_r = \Sigma_Q$, where $\hat\Sigma_{i+1}$ is the star subdivision of $\hat\Sigma_i$ at a cone $\gamma_i$ with $\dim \gamma_i \ge 2$ on which $\hat\mu$ is not linear, and $\hat\mu$ is linear on each cone of $\Sigma_Q$. Let $(\hat D_i, \hat G_i)$ be the pair of Lemma 12.28.2 on $X_{\hat\Sigma_i}$ for $h = P$ and $\chi^{\hat\gamma}$, with $n = 4 + \ell$. Define $W_i$ and $X_{M, i}$ as in Section 12.28.

Step 3 (lifts). Lemma 12.28.6 holds by (H2$_\ell$): $\hat\varphi = \varphi$ and $\hat\mu = \mu$ on $\operatorname{lift}(\tau)$. Lemma 12.28.7 holds word for word, with $U_{\operatorname{lift}(\omega)} = U_\omega \times \mathbb{G}_m^\ell$ and $U_{\operatorname{lift}(\omega)} \cap \widehat W_i = \Psi(U_\omega \cap \{\tilde q_{1, \omega} \cdots \tilde q_{\ell, \omega} \ne 0\})$.

Step 4 (restriction of the pair). Lemma 12.28.8 holds. Steps 1, 2, 4 and 5 of its proof are unchanged, with Lemma 12.30.9 in place of Lemma 12.28.5. In step 1, $P$ restricts to $\Psi^* P = F \ne 0$ by (H1$_\ell$). Step 3 changes as follows. Let $\rho$ be a ray of $\hat\Sigma_i$ with $\hat\varphi(\rho) > 0$, let $C$ be a component of $E_\rho \cap \widehat W_i$, and suppose that $C \subseteq \hat H_i$. By Lemma 12.30.9, part 3, $C \cap O_\rho$ is dense in $C$. In the chart $U_\rho$ with the coordinate $T_1$ for $\rho$, put $l_{0, j} = \tilde L_j|_{T_1 = 0}$ and $p_0 = \tilde P|_{T_1 = 0}$. Then $C \cap O_\rho$ is a component $C_0$ of $V(l_{0, 1}, \dots, l_{0, \ell}) \subseteq O_\rho$, and $p_0$ vanishes on $C_0$. By Lemma 12.30.9, part 2, and steps 2 and 3 of the proof of Lemma 12.30.7, the $dl_{0, j}$ are independent along $V(l_{0, \bullet})$, so near a general point of $C_0$ the $l_{0, j}$ generate the ideal of $C_0$, and $p_0 = \sum_j h_j l_{0, j}$ there. So $dp_0 = \sum_j h_j \, dl_{0, j}$ at these points of $C_0$. As in step 3 of Lemma 12.28.8, at the torus points $\tilde x_c$ over them the faces $\operatorname{in}_\rho P$ and $\operatorname{in}_\rho L_j$ vanish, and their $\ell + 1$ differentials are dependent. Since $\hat\varphi(\rho) > 0$, (H4$_\ell^G$) applies, and the end of step 3 of Lemma 12.28.8 gives $\rho = \operatorname{lift}(e_j)$ for a coordinate ray $e_j$ with $x_j \mid F$. This contradicts (T0).

Step 5 (the centers). Lemma 12.28.9 holds with the same proof. In its last claim, $\gamma_i$ has a ray $(v, t)$ with $t_j > \operatorname{val}_{q_j}(v)$ for some $j$: otherwise $\gamma_i \subseteq \operatorname{lift}(\tau)$, on which $\hat\mu$ is linear.

Step 6 (gluing and closedness). Step 2 of the proof of Theorem 12.28.10 is unchanged.

Step 7 (the criterion and the torus). Let $u$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, $u \in O_\gamma$ with $\gamma \in \Sigma_Q$. As in step 3 of the proof of Theorem 12.28.10, $\gamma$ has a G-side ray and no D-side ray, $M_P(\gamma) \ne \emptyset$, and $\hat D_r = \hat H_r$ near $u$. In the chart $U_\gamma$ with the coordinates $T_1, \dots, T_{4 + \ell}$, $\widehat W_r = V(\tilde L_1, \dots, \tilde L_\ell)$ with independent $d\tilde L_j(u)$ (Lemma 12.30.9), so near $u$, $D_N$ is the subscheme $V(\tilde L_1, \dots, \tilde L_\ell, \tilde P)$ of the regular $(4 + \ell)$-fold $U_\gamma$. By the Jacobian criterion, $D_N$ is not regular at $u$ if and only if $\tilde P(u) = 0$ and $d\tilde P(u)$ lies in the span of the $d\tilde L_j(u)$. In that case steps 2 and 3 of the proof of Lemma 12.30.7, applied to the $\ell + 1$ functions $\tilde P, \tilde L_1, \dots, \tilde L_\ell$, give a common torus zero of $(\operatorname{in}_\gamma P, \operatorname{in}_\gamma L_\bullet)$ at which the $\ell + 1$ differentials are dependent. Let $(v, t)$ be in the relative interior of $\gamma$. Since $\gamma$ has no D-side ray and $M_P(\gamma) \ne \emptyset$, $\operatorname{val}_P$ is linear on $\gamma$, so $\hat\varphi$ is linear on $\gamma$. It is at least 0 at each ray and positive at the G-side ray, so $\hat\varphi(v, t) > 0$. So (H4$_\ell^G$) applies: $t = \operatorname{val}_q(v)$ and $v$ lies in the relative interior of an exceptional face $\omega$. Then $(v, t)$ lies in the relative interiors of $\gamma$ and of $\operatorname{lift}(\omega)$, both cones of $\Sigma_Q$ (step 3), so $\gamma = \operatorname{lift}(\omega)$.

Step 8 (the end). Steps 6 to 8 of the proof of Theorem 12.28.10 are unchanged. They show that $u$ lies over $S_{\rm exc}$, treat the points that are not closed with [Mat, Theorem 19.3], and give the strong form when $S_{\rm exc} = \emptyset$ by Lemma 12.16.68, part 5, and Theorem 12.16.14. $\square$

**Remark 12.30.11 (the columns of the $s_j$).** Assume (H0$_\ell$). Let $(v, t)$ with $t \ge \operatorname{val}_q(v)$ and $t_j > \operatorname{val}_{q_j}(v)$ for some $j$, and suppose that $\operatorname{in}_{(v, t)} P = c \chi^n s^{n'} + (\text{terms free of } s_j)$ with $c \ne 0$ and $p \nmid n'_j$. Then (H4$_\ell$) holds at $(v, t)$. Indeed $\partial (\operatorname{in} P) / \partial s_j$ is a nonzero monomial on the torus, while no face $\operatorname{in} L_i$ depends on $s_j$: by (12.30.2), $\operatorname{in} L_j = -\operatorname{in}_v q_j$, and the other $L_i$ do not contain $s_j$. The faces of the $L_i$ have rank $\ell$ at common torus zeros (Lemma 12.30.9, part 2), so the Jacobian of the $\ell + 1$ faces has rank $\ell + 1$ there. This is the form for $\ell$ coordinates of the observation that a term $s^e$ with $p \nmid e$ is harmless when it is the only term with $s$ (compare correction (5) of Section 12.28).

**Remark 12.30.12 (a failure of (H2) forces a failure of the (NC) step).** Suppose that $\operatorname{val}_F(v) > \operatorname{val}_P(v, \operatorname{val}_q(v))$ at some $v \in \mathbb{R}^4_{\ge 0}$, and put $t = \operatorname{val}_q(v)$. For each monomial $c \chi^m s^n$ of $P$, the part of minimal weight of $c \chi^m \prod_j q_j^{n_j}$ is $c \chi^m \prod_j (\operatorname{in}_v q_j)^{n_j}$, of the same weight. So the part of weight $\operatorname{val}_P(v, t)$ of $P(x, q(x)) = F$ is $\operatorname{in}_{(v, t)} P(x, \operatorname{in}_v q(x))$, and it is 0, because $\operatorname{val}_F(v)$ is larger. So $\operatorname{in}_{(v, t)} P$ vanishes on the whole graph $V(s_j - \operatorname{in}_v q_j : \text{all } j) \cap \hat T = V(\operatorname{in}_{(v, t)} L_\bullet) \cap \hat T$. At such a weight the argument of step 4 of the proof of Theorem 12.30.10 has nothing to work with, and if $\hat\varphi(v, t) > 0$, then (H4$_\ell^G$) fails on a whole component. So (H2$_\ell$) cannot be dropped.

### Re-embedding over an embedded base

Theorem 12.30.10 adds all the hidden coordinates at once, over $\mathbb{A}^4$. A second re-embedding is done after the first one, over the embedded 4-fold that the first one produces. We now state the data that such a base must have.

**Definition 12.30.13 (admissible base).** Let $k$ be algebraically closed, and let $F$ and $x^\gamma$ satisfy (T0). An *admissible base* with $\ell_B \ge 0$ equations is the following data.

1. (B0) The lattice $N_B = \mathbb{Z}^{4 + \ell_B}$ with the coordinates $x_1, \dots, x_4, s_1, \dots, s_{\ell_B}$, a regular fan $\Sigma_B$ with $|\Sigma_B| \subseteq \mathbb{R}^{4 + \ell_B}_{\ge 0}$ such that $X_B = X_{\Sigma_B}$ is quasi-projective over $k$ and over $\bar{\mathbb{Q}}$, Laurent polynomials $L_1, \dots, L_{\ell_B}$ and a polynomial $P_B$ in these coordinates. Each $\operatorname{val}_{L_i}$ is linear on each cone of $\Sigma_B$. Let $V_B$ be the closure of $V(L_1, \dots, L_{\ell_B}) \cap T_B$ in $X_B$.
2. (B1) For each $v \in |\Sigma_B|$, the tuple $(\operatorname{in}_v L_1, \dots, \operatorname{in}_v L_{\ell_B})$ has independent differentials at common torus zeros.
3. (B2) There are a space $X$ obtained from $\mathbb{A}^4$ by a finite sequence of blowups of Lemma 12.16.68 for $D = \operatorname{div}(F)$ and $G = \operatorname{div}(x^\gamma)$, with the pair $(D_X, G_X)$, an open set $W_X \subseteq X$ that contains $Z_X = \operatorname{Supp} D_X \cap \operatorname{Supp} G_X$, and an isomorphism $W_X \cong V_B$ over $\mathbb{A}^4$, under which $(D_X, G_X)$ is the restriction to $V_B$ of the toric pair $(\hat D_B, \hat G_B)$ of Lemma 12.28.2 for $h = P_B$ and $\chi^{\hat\gamma}$ on $X_B$. Here $V_B \to \mathbb{A}^4$ is the composite of the inclusion and the projection $X_B \to \mathbb{A}^4$ given by the characters $x_1, \dots, x_4$.
4. (NC$_B$) For each ray $\rho$ of $\Sigma_B$ with $\varphi_B(\rho) > 0$, no irreducible component of $E_\rho \cap V_B$ lies in $\operatorname{Supp} \hat H_B$, where $\hat H_B$ is the strict transform part of $\hat D_B$, $g_B(v) = \langle v, \hat\gamma \rangle$ and $\varphi_B = g_B - \operatorname{val}_{P_B}$.
5. (B3) $\mu_B = \min(g_B, \operatorname{val}_{P_B})$ is linear on each cone of $\Sigma_B$.

Lean: none.

The isomorphism of (B2) is part of the data. In (B2), $\hat\gamma = (\gamma, 0)$, and the closed set $Z_X$ lies in the open set $W_X$.

**Example 12.30.14 (the first base).** The output $X_M$ of Stage M (Lemma 12.28.3, for any $F$ with (T0)) is an admissible base with $\ell_B = 0$: $\Sigma_B = \Sigma_M$, $P_B = F$, $V_B = X_B = X_M = W_X$. (B0) holds by Lemma 12.28.3, and (B1) is empty. (B2) is Lemma 12.27.3: the pair of Lemma 12.16.68 on $X_M$ is the toric pair. (NC$_B$) holds, because the strict transform of $F$ restricts to $\chi^{-m} \operatorname{in}_\rho F \ne 0$ on $O_\rho$, so no component of $E_\rho$ lies in $\hat H_B$. (B3) is the output of Stage M. More generally, the output of Theorem 12.30.10 before its last step is an admissible base with $\ell_B = \ell$, by Lemmas 12.30.8, 12.30.9 and the proof of Theorem 12.30.10, steps 2 to 6.

Let an admissible base be given. Choose $q_1, \dots, q_\ell \in k[x, s_1, \dots, s_{\ell_B}]$ and $P \in k[x, s, s'_1, \dots, s'_\ell]$, and put $L'_j = s'_j - q_j$. The weights are $(v, t)$ with $v \in |\Sigma_B|$ and $t \in \mathbb{R}^\ell$. Define q-cones of $\Sigma_B$, the cones $\hat\tau_\Delta$, the fan $\hat\Sigma$, $\hat g$, $\hat\varphi = \hat g - \operatorname{val}_P$, $\hat\mu$ and $\hat J$ as before Lemma 12.30.8, with $N_B$ in place of $N$.

**Definition 12.30.15 (the hypotheses over a base).** Keep the setting above.

1. (H0$_T$) For each $v \in |\Sigma_B|$ and each $\Delta \subseteq \{1, \dots, \ell\}$, the tuple $(\operatorname{in}_v L_1, \dots, \operatorname{in}_v L_{\ell_B}, (\operatorname{in}_v q_j)_{j \in \Delta})$ has independent differentials at common torus zeros.
2. (H1$_T$) $P(\chi, q) = P_B$ on $V(L_1, \dots, L_{\ell_B}) \cap T_B$.
3. (H2$_T$) $\operatorname{val}_{P_B}(v) = \operatorname{val}_P(v, \operatorname{val}_q(v))$ for each $v \in |\Sigma_B|$.
4. (H3$_T$) Each cone $\tau$ of $\Sigma_B$ that has a ray $\rho$ with $\varphi_B(\rho) > 0$ and for which $\operatorname{in}_\tau P_B$ is not a monomial is a q-cone.
5. (H4$_T^{\rm NC}$) For each $(v, t)$ with $v \in |\Sigma_B|$, $t \ge \operatorname{val}_q(v)$ and $\hat\varphi(v, t) > 0$, the face $\operatorname{in}_{(v, t)} P$ does not vanish identically on any irreducible component of $V(\operatorname{in} L_1, \dots, \operatorname{in} L_{\ell_B}, \operatorname{in} L'_1, \dots, \operatorname{in} L'_\ell) \cap \hat T$, where all the faces are taken at $(v, t)$.
6. (H4$_T^G$) For each $(v, t)$ as in (H4$_T^{\rm NC}$), the $\ell_B + \ell + 1$ faces $\operatorname{in} P, \operatorname{in} L_\bullet, \operatorname{in} L'_\bullet$ at $(v, t)$ have independent differentials at common torus zeros.

Lean: none.

The faces of the $L'_j$ satisfy (12.30.2), with $q_j$ a function on the base torus. The faces of the $L_i$ at $(v, t)$ are their faces at $v$, because the $L_i$ do not contain the $s'_j$.

**Lemma 12.30.16 ((H4$_T^G$) implies (H4$_T^{\rm NC}$)).** Assume (H0$_T$). If (H4$_T^G$) holds at $(v, t)$, then (H4$_T^{\rm NC}$) holds at $(v, t)$.

Lean: none.

Status: proved here.

*Proof.* Put $f_1, \dots, f_e$ for the $e = \ell_B + \ell$ faces of the $L_i$ and $L'_j$ at $(v, t)$. By (H0$_T$) and the argument of Lemma 12.30.9, part 2 (the coefficient of $ds'_j$ for $j \notin \Delta$, then (H0$_T$) on $\Delta$), the $df_i$ are independent at the common torus zeros. So $Y = V(f_1, \dots, f_e) \cap \hat T$ is regular of pure codimension $e$, and near each of its points the $f_i$ generate its ideal. Suppose that $\operatorname{in} P$ vanishes on a component $Y_0$ of $Y$. Near a point $\zeta$ of $Y_0$ that lies on no other component, $\operatorname{in} P = \sum_i h_i f_i$ with regular $h_i$, so $d(\operatorname{in} P)(\zeta) = \sum_i h_i(\zeta) \, df_i(\zeta)$. Then $\zeta$ is a common torus zero of all $e + 1$ faces with dependent differentials, which contradicts (H4$_T^G$). $\square$

**Theorem 12.30.17 (Theorem $H_T^-$, re-embedding over a base).** Let an admissible base with $\ell_B$ equations be given, and let $q_1, \dots, q_\ell$ and $P$ satisfy (H0$_T$), (H1$_T$), (H2$_T$), (H3$_T$) and (H4$_T^{\rm NC}$). Let $W$ be the union of the charts $U_\tau$ over the q-cones $\tau$ of $\Sigma_B$, and $\Psi \colon W \to X_{\hat\Sigma}$ the graph of $q$ (Lemma 12.30.8 over $N_B$). Run Stage Q, that is, Theorem 12.25.7 on $\hat\Sigma$ for $\hat J$, and take the closures $\widehat W_i$ of $V(L_\bullet, L'_\bullet) \cap \hat T$.

1. Stage Q gives a finite sequence of blowups of Lemma 12.16.68 of $X$ for $(D_X, G_X)$, with centers that are regular, irreducible and closed and that lie over $Z_X$.
2. The result is an admissible base with $\ell_B + \ell$ equations $L_\bullet, L'_\bullet$, the polynomial $P$ and the same $x^\gamma$.
3. At the end, $D$ is regular at each point of $\operatorname{Supp} D \cap \operatorname{Supp} G$ that lies on an orbit $O_\gamma$ such that for $(v, t)$ in the relative interior of $\gamma$ the $\ell_B + \ell + 1$ faces $\operatorname{in} P, \operatorname{in} L_\bullet, \operatorname{in} L'_\bullet$ have independent differentials at common torus zeros. In particular, if (H4$_T^G$) holds, then $D$ is regular at each point of $\operatorname{Supp} D \cap \operatorname{Supp} G$.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* We follow the proof of Theorem 12.30.10 and list the changes.

Step 1 ($Z_X$ lies in the chart of the graph). Let $\xi \in Z_X$. Under the isomorphism of (B2), $\xi \in V_B \cap O_\tau$ for a cone $\tau$ of $\Sigma_B$. Since $\xi \in \operatorname{Supp} \hat G_B$, $\tau$ has a ray $\rho$ with $\varphi_B(\rho) > 0$. Since $\xi \in \operatorname{Supp} \hat D_B$, by Lemma 12.28.2 either $\xi$ lies in $\hat H_B$, or $\tau$ has a ray $\rho'$ with $\varphi_B(\rho') < 0$. The second case is impossible: by the min-of-linear lemma and (B3), one linear form, $g_B$ or the weight of one monomial of $P_B$, attains $\mu_B$ at both $\rho$ and $\rho'$, while $g_B > \operatorname{val}_{P_B}$ at $\rho$ and $g_B < \operatorname{val}_{P_B}$ at $\rho'$. If $\operatorname{in}_\tau P_B$ were a monomial, the strict transform of $P_B$ would be a unit near $O_\tau$ in the chart $U_\tau$, and $\xi$ would not lie in $\hat H_B$. So $\operatorname{in}_\tau P_B$ is not a monomial, and $\tau$ is a q-cone by (H3$_T$). So $Z_X \subseteq W_X \cap W$, that is, $Z_X$ lies in the part of $V_B$ over which the graph is taken.

Step 2 (the fan and the transversality). Lemma 12.30.8 holds over $N_B$ with the same proof, with $W$ open in $X_B$. Its part 5 makes $X_{\hat\Sigma}$ quasi-projective, because $X_B$ is quasi-projective by (B0). Lemma 12.30.9 holds for the tuple $(L_\bullet, L'_\bullet)$: on the cones of $\hat\Sigma$, $\operatorname{val}_{L'_j} = \operatorname{val}_{q_j}$ and $\operatorname{val}_{L_i}$ are linear, and in the Jacobian of the faces the rows of the $\operatorname{in}_v L_i$ are added to the rows of the $\operatorname{in}_v q_j$ with $j \in \Delta$, so (H0$_T$) gives the independence, as in Lemma 12.30.16. So Lemma 12.30.7 applies, and the strict transforms $\widehat W_i$ are regular and meet each orbit closure transversally.

Step 3 (lifts). By (H2$_T$), $\hat\varphi = \varphi_B$ and $\hat\mu = \mu_B$ on each lift, so $\hat\mu$ is linear on each lift by (B3), and no center of Stage Q is a face of a lift. This is Lemma 12.28.6 and Lemma 12.28.7.

Step 4 (restriction of the pair). As in Lemma 12.28.8. In steps 1, 2, 4 and 5 of its proof, the difference of the two divisors $\hat G_i - \hat D_i$ restricted to $\widehat W_i$ is the pullback of $\operatorname{div}(\chi^{\hat\gamma} / P)$. On the graph $P = P_B$ by (H1$_T$), and on $W_X$ the pullback of $\operatorname{div}(x^\gamma / P_B)$ is $G_X - D_X$ by (B2). The step (NC): a component $C$ of $E_\rho \cap \widehat W_i$ with $\hat\varphi(\rho) > 0$ that lies in $\hat H_i$ meets $O_\rho$ in a dense open set (Lemma 12.30.9, part 3), and its preimage in $\hat T$ under the orbit map is a component of $V(\operatorname{in}_\rho L_\bullet, \operatorname{in}_\rho L'_\bullet) \cap \hat T$ on which $\operatorname{in}_\rho P$ vanishes, as in step 3 of Lemma 12.28.8. This is excluded by (H4$_T^{\rm NC}$).

Step 5 (gluing). As in step 2 of the proof of Theorem 12.28.10. The centers of Stage Q lie over $Z_X$ by Lemma 12.28.9, and $Z_X$ is closed in $X$ and lies in $W_X$. So each center, mapped to $X$, is closed in $X$, and the blowups glue with the identity outside $W_X$.

Step 6 (part 2). (B0): $\operatorname{val}_{L'_j} = \operatorname{val}_{q_j}$ is linear on the cones of $\hat\Sigma$ and of its subdivisions, and the final toric variety is quasi-projective by step 2 and because a toric blowup of a quasi-projective toric variety is quasi-projective. (B1) is step 2. (B2) is step 4, with $X$ replaced by the space after Stage Q and $W_X$ by the preimage of $W_X \cap W$. (NC$_B$) is the (NC) step of step 4. (B3) is the output of Theorem 12.25.7.

Step 7 (part 3). This is step 7 of the proof of Theorem 12.30.10, with $\ell_B + \ell$ equations in place of $\ell$. All points of $\operatorname{Supp} D \cap \operatorname{Supp} G$ lie in the graph, by step 1. At such a point $D$ is cut out in a regular chart by $\tilde P$ and the $\ell_B + \ell$ equations, and if it is not regular there, steps 2 and 3 of the proof of Lemma 12.30.7 give a common torus zero of the faces at the relative interior of $\gamma$ with dependent differentials. $\square$

**Corollary 12.30.18 (iteration).** Start with the base of Example 12.30.14, and apply Theorem 12.30.17 several times, each time with new hidden coordinates. If at some stage (H4$_T^G$) holds, then the composite of all the stages is a finite sequence of blowups of Lemma 12.16.68 of $\mathbb{A}^4$ with regular, irreducible and closed centers, at whose end $D$ is regular at each point of $\operatorname{Supp} D \cap \operatorname{Supp} G$. So K1 holds for $(\mathbb{A}^4_k, (F, x^\gamma))$ in the strong form.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* Part 2 of Theorem 12.30.17 gives the next base, part 1 gives the bookkeeping of Lemma 12.16.68, and part 3 gives the end. The strong form follows by Lemma 12.16.68, part 5, and Theorem 12.16.14, as in step 8 of the proof of Theorem 12.28.10. $\square$

Theorem 12.30.10 with $S_{\rm exc} = \emptyset$ is the case $\ell_B = 0$ of Corollary 12.30.18 with one stage. The exceptional faces of Theorem 12.30.10 have no analogue in Theorem 12.30.17, and this is the reason for the superscript in its name.

In all these results the graph is taken over all the q-cones of the base, and (H2$_T$) is asked on all of $|\Sigma_B|$. A natural general statement would take the graph only over an open toric set that contains the bad set, with a lemma that the centers are closed, as Lemma 12.27.10 does for Theorem 12.27.13. We do not prove such a statement (Problem 12.30.40, part 1). Theorem 12.30.27 is one case of it, proved in full, in which the graph becomes a change of coordinates.

**Remark 12.30.19 (the graph along a binomial is the coordinate β).** Let $q = w^2 - y^3$ and $P = m_0^\perp$, as in Lemma 12.30.3. On each cone $\tau \subseteq P$ of $\Sigma_M$, $\operatorname{val}_q = \langle \cdot, (0, 3, 0, 0) \rangle$ is linear, because $w^2$ and $y^3$ have the same weight on $P$, and $\tilde q = q / y^3 = b_0 - 1 = \beta$. So over the open set $U_P$ of Lemma 12.27.8 the graph of $q$ is $S = \beta$, and the first re-embedding adds no new coordinate: the hidden coordinate is the coordinate $\beta$ of Lemma 12.27.8. In the same way, on the cones in $P$ where $\operatorname{val}_{q'} = \operatorname{val}_q$, that is, where $v_z \ge v_y$, the graph of $q'$ is the change of coordinate $\beta \mapsto r = \beta + (q' - q) / y^3 = \beta + t$. Theorem 12.30.27 is built on this observation.

### The global second re-embedding fails

We return to the test polynomial. The hidden $p$-th power of Example 12.30.5 suggests the hidden coordinate $q' = q + y^2 z$. Lemma 12.30.2 gives three ways to use it: one hidden coordinate $q'$ with $P'$, two hidden coordinates $q, q'$ with $P_2$, or a second stage with $P_T$ over the first stage. All three fail (H2), on a cone of weights where $\operatorname{in} q' = y^2 z$.

**Proposition 12.30.20 (the failure of (H2)).** Let $p \ge 3$, and put
$$R_c = \{ v \in \mathbb{R}^4_{\ge 0} : v_z < v_y, \ 3 v_y < 2 v_w \}.$$
Let $v \in R_c$.

1. $\operatorname{val}_q(v) = 3 v_y$, $\operatorname{val}_{q'}(v) = 2 v_y + v_z$ and $\operatorname{in}_v q' = y^2 z$.
2. $\operatorname{val}_F(v) > p (2 v_y + v_z)$.
3. Let $\tilde P$ be a polynomial in $x$ and hidden coordinates, one of which, $s'$, stands for $q'$, such that $s'^p$ is a monomial of $\tilde P$ and $\tilde P(x, q, q') = F$. Then $\operatorname{val}_{\tilde P}$ at the lift of $v$ is at most $p (2 v_y + v_z) < \operatorname{val}_F(v)$. So (H2$_\ell$) fails at $v$ for $P'$ (with $\ell = 1$) and for $P_2$ (with $\ell = 2$).
4. Assume that the first stage of Example 12.30.5 gives an admissible base with $\ell_B = 1$, $P_B = P_1$ and $L_1 = s - q$, over the fan $\Sigma_M$ of Stage M. Let $v$ lie in a q-cone of $\Sigma_M$ (a cone on which $\operatorname{val}_q$ is linear), and put $v_B = (v, 3 v_y)$, the lift of $v$. Then (H2$_T$) for $P_T$ and $q_1 = s + y^2 z$ fails at $v_B$.
5. If $a \ge 1$, then $R_c \cap \{\varphi > 0\}$ contains a nonempty open cone.

Lean: none.

Status: proved here.

*Proof.* Part 1. Since $3 v_y < 2 v_w$, $\operatorname{in}_v q = -y^3$. The term $y^2 z$ has the weight $2 v_y + v_z < 3 v_y$, so it is the face of $q' = w^2 - y^3 + y^2 z$.

Part 2. The weights of $A$, $B$, $C$ and $B_x$ are $2p v_w > 3p v_y$, $3p v_y$, $(2p - 3) v_y + 2 v_w + p v_z > 2p v_y + p v_z$ and $3p v_y + v_x \ge 3p v_y$. Since $v_z < v_y$, $3p v_y > 2p v_y + p v_z$. So all four weights are larger than $p (2 v_y + v_z)$.

Part 3. At the lift the weight of $s'$ is $\operatorname{val}_{q'}(v) = 2 v_y + v_z$, so the weight of $s'^p$ is $p (2 v_y + v_z)$. The valuation is at most the weight of each monomial. By Lemma 12.30.2, $P'(x, q') = F$ and $P_2(x, q, q') = F$, and both contain $s'^p$ (for $P_2$, $s' = s_2$).

Part 4. The base lift $v_B = (v, \operatorname{val}_q(v))$ lies in the lift of a q-cone, so in $|\Sigma_B|$. At $v_B$ the weight of $s$ is $3 v_y$, so the weight of $q_1 = s + y^2 z$ is $\operatorname{val}_{q_1}(v_B) = \min(3 v_y, 2 v_y + v_z) = 2 v_y + v_z$, and $\operatorname{val}_{P_T}(v_B, \operatorname{val}_{q_1}(v_B)) \le p (2 v_y + v_z)$, the weight of $s'^p$. On the other side, $\operatorname{val}_{P_B}(v_B) = \operatorname{val}_{P_1}(v, \operatorname{val}_q(v)) = \operatorname{val}_F(v)$ by (H2) for $P_1$ (Example 12.30.5, part 1). By part 2 the two sides of (H2$_T$) differ.

Part 5. Take $v = (v_x, 2, 10, 1)$. It lies in the open set $R_c$, and $\varphi(v) = a v_x + 2b - \operatorname{val}_F(v)$, where $\operatorname{val}_F(v) \le 6p$ (the weight of $B$) does not depend on $v_x$. So $\varphi(v) > 0$ for $v_x > 6p$. The set $R_c \cap \{\varphi > 0\}$ is open in $\mathbb{R}^4_{\ge 0}$ and stable under positive scaling. $\square$

**Example 12.30.21 (a witness).** Take $v = (100, 2, 10, 1) \in R_c$. Then $\operatorname{val}_q(v) = 6$ and $\operatorname{val}_{q'}(v) = 5$. The weights of $A$, $B$, $C$ and $B_x$ are $20p$, $6p$, $5p + 14$ and $6p + 100$, so $\operatorname{val}_F(v) = \min(6p, 5p + 14)$, which is $6p$ for $p \le 13$. At the lift $(v, 6, 5)$ the monomials $s_2^p$ and $y^{2p - 3} z^p s_1$ of $P_2$ both have the weight $5p$, and $x y^{3p}$ has the weight $6p + 100$. So $\operatorname{val}_{P_2} = 5p$. At the lift $(v, 5)$ the monomials $y^{2p - 3} z^p s'$ and $y^{2p - 1} z^{p + 1}$ of $P'$ both have the weight $5p - 1$, and they cancel after the substitution $s' = \operatorname{in}_v q' = y^2 z$. So $\operatorname{val}_{P'} = 5p - 1$, and $\operatorname{in} P' = y^{2p - 3} z^p (s' - y^2 z)$ vanishes on the graph of $\operatorname{in}_v q'$.

| $p$ | $\operatorname{val}_F(v)$ | $\operatorname{val}_{P_2}$ at $(v, 6, 5)$ | $\operatorname{val}_{P'}$ at $(v, 5)$ |
|---|---|---|---|
| 3 | 18 | 15 | 14 |
| 5 | 30 | 25 | 24 |
| 7 | 42 | 35 | 34 |
| 11 | 66 | 55 | 54 |
| 13 | 78 | 65 | 64 |

For $a \ge 1$, $g(v) = 100 a + 2b > 6p$ for $p \le 13$, so $\varphi(v) > 0$.

**Remark 12.30.22 (what the failure means).** By Remark 12.30.12, at a lift in $R_c$ with $\hat\varphi > 0$ the face of the polynomial vanishes on a whole component of the graph, so the (NC) step fails too. So for $a \ge 1$ none of Theorems 12.30.10 and 12.30.17 applies with $q'$ among the hidden coordinates. For $a = 0$ the part of $R_c$ with $\varphi > 0$ is smaller, because there $\varphi = b v_y - \operatorname{val}_F$, and we do not know whether the failure of (H2) then blocks the method. The theorems ask (H2) at all $v$, so they do not apply in this case either. The region $R_c$ lies in $\{\langle v, m_0 \rangle > 0\}$, because $\langle v, m_0 \rangle = 2 v_w - 3 v_y$. So it does not meet the plane $P = m_0^\perp$, where the bad points of Stage M lie. On the part of $P$ with $v_z \ge v_y$, $\operatorname{val}_{q'} = \operatorname{val}_q$, and the graph of $q'$ is the coordinate change of Remark 12.30.19. The next theorem takes the graph only there.

### Theorem RC: the second re-embedding as a change of coordinates

We now take the graph of the second hidden coordinate only over an open toric chart, where it becomes a change of the coordinate $\beta$ of Lemma 12.27.8. The price is a proof that the centers are closed. We state the result for a general pair with one degenerate direction.

**Definition 12.30.23 (the setting of Theorem RC).** Let $k$ be algebraically closed. Let $F$ and $x^\gamma$ satisfy (T0), and (T1) of Definition 12.27.2 with $r = 1$, one pair $(m_0, \Lambda = \{\lambda\})$ and no exceptional face. Let $\Sigma_M$ be the fan of Proposition 12.27.7, and let $E$, $P = m_0^\perp$, $P_N$, $\Sigma^P$, $U_P$, $Y_P$, $\beta = b_0 / \lambda - 1$, $k_{\min}$, $\tilde h$ and $\gamma'$ be as in Definition 12.27.2 and Lemma 12.27.8. We identify $E^\perp$ with the dual lattice of $P_N$, so that $\tilde h \in k[E^\perp][\beta]$. A set *contains a mixed pair* if it contains points $v_+$ and $v_-$ with $\langle v_+, m_0 \rangle > 0 > \langle v_-, m_0 \rangle$. So a cone of $\Sigma_M$ contains a mixed pair if and only if it is mixed for $P$.

1. Choose $c = \sum_{i = 1}^{n_c} c_i \chi^{n_i}$ with $n_c \ge 1$, $c_i \in k^*$ and pairwise different $n_i \in E^\perp$. Put $r = \beta + c$ and $h_r(r) = \tilde h(r - c) \in k[E^\perp][r]$.
2. Put $Q = \{ v \in P \cap \mathbb{R}^4_{\ge 0} : \langle v, n_i \rangle \ge 0 \text{ for all } i \}$. Let $\Sigma^Q$ be the set of the cones of $\Sigma_M$ that lie in $Q$, put $U^Q = \bigcup_{\sigma \in \Sigma^Q} U_\sigma \subseteq U_P$, and $Y_0 = X_{\Sigma^Q}(P_N) \times \mathbb{A}^1_r$, the toric variety of the fan $\Sigma^Q \times e_r$ in $N'' = P_N \oplus \mathbb{Z} e_r$.
3. For a weight $(v, w_r) \in N''_{\mathbb{R}}$, $\operatorname{val}''(v, w_r)$ and $\operatorname{in}''_{(v, w_r)} h_r$ are the valuation and the face of $h_r$. Put $g''(v, w_r) = \langle v, \gamma' \rangle$, $\varphi'' = g'' - \operatorname{val}''$ and $\mu'' = \min(g'', \operatorname{val}'')$. Let $J''$ be the ideal generated by $\chi^{\gamma'}$ and the monomials of $h_r$. For a vertex $m$ of $\Gamma(F)$, let $N_m$ be the set of the $v \in \mathbb{R}^4_{\ge 0}$ at which $\langle v, m \rangle = \operatorname{val}(v)$.

The hypotheses of Theorem RC are these.

- (R0) The setting above: (T0), and (T1) with one pair $(m_0, \{\lambda\})$ and no exceptional face.
- (R1) For $v \in P \cap \mathbb{R}^4_{\ge 0}$, if $\operatorname{in}_v F$ has a singular zero on the torus, then $\langle v, n_i \rangle > 0$ for each $i$.
- (R2) Each monomial of $h_r$ has a weight at least 0 on $Q \times \mathbb{R}_{\ge 0}$, and $\operatorname{val}''(v, 0) = \operatorname{val}(v)$ for $v \in Q$.
- (R3) $h_r(0) \ne 0$, and $\operatorname{val}_{h_r(0)}(v) = \operatorname{val}(v)$ for $v \in Q \cap \bigcup_i n_i^\perp$. Here $h_r(0) \in k[E^\perp]$ is the sum of the monomials of $h_r$ that do not contain $r$.
- (R4) For each vertex $m$ of $\Gamma(F)$ such that $N_m$ contains a mixed pair or a point of $(P \cap \mathbb{R}^4_{\ge 0}) \setminus Q$, $N_m \cap Q \subseteq \bigcup_i n_i^\perp$.
- (R5) For each $(v, w_r) \in Q \times \mathbb{R}_{\ge 0}$, the face $\operatorname{in}''_{(v, w_r)} h_r$ has no singular zero on the torus $T''$ of $N''$.

Lean: none.

If $c = 0$, then $r = \beta$ and $Q = P \cap \mathbb{R}^4_{\ge 0}$, and the construction is Stage β of Theorem 12.27.13 with one direction. The point of $c$ is that $r$ can remove a hidden $p$-th power that $\beta$ shows: in Remark 12.30.4 the face $(\beta + t)^p$ becomes $r^p$. The functions $\chi^{n_i}$ are regular on $U^Q$, because $\langle \rho, n_i \rangle \ge 0$ at each ray $\rho$ of a cone of $\Sigma^Q$. So $c$ and $r$ are regular on $U^Q$.

**Lemma 12.30.24 (the chart).** In the setting of Definition 12.30.23, assume (R2) and (R3).

1. $U^Q \cong X_{\Sigma^Q}(P_N) \times \mathbb{G}_m$, with the coordinate $b_0$ on $\mathbb{G}_m$. The map $\iota \colon U^Q \to Y_0$, $(y, b_0) \mapsto (y, b_0 / \lambda - 1 + c(y))$, is an open embedding with the image $\{1 + r - c \ne 0\}$. The fan $\Sigma^Q \times e_r$ is regular, $Y_0$ is quasi-projective over $k$ and over $\bar{\mathbb{Q}}$, and the generators of $J''$ are regular on $Y_0$.
2. Let $W \subseteq U^Q$ be open. Let $\Sigma''$ be a regular fan obtained from $\Sigma^Q \times e_r$ by star subdivisions, put $Y'' = X_{\Sigma''}$, and let $X'' \to X_M$ be a sequence of blowups that continues the sequence of Proposition 12.27.7 in the sense of Lemma 12.16.68. Assume that the preimage of $W$ in $X''$ is identified over $W$, through $\iota$, with the preimage of $\iota(W)$ in $Y''$. Then over $W$ the pair of Lemma 12.16.68 on $X''$ is
$$G'' = \sum_{\varphi''(\rho) > 0} \varphi''(\rho) E_\rho, \qquad D'' = H'' + \sum_{\varphi''(\rho) < 0} (-\varphi''(\rho)) E_\rho,$$
where $H''$ is the closure in $Y''$ of $\operatorname{div}(h_r)|_{T''}$.
3. In the setting of part 2, let $\tau' \in \Sigma''$, and let $M''(\tau')$ be the set of the monomials of $h_r$ that attain $\operatorname{val}''$ at each ray of $\tau'$. Then $\mu''$ is not linear on $\tau'$ if and only if $\tau'$ has a ray with $\varphi'' > 0$, and $\tau'$ has a ray with $\varphi'' < 0$ or $M''(\tau') = \emptyset$. If $\mu''$ is not linear on $\tau'$, then $\dim \tau' \ge 2$, and over $W$, $V(\tau') \subseteq \operatorname{Supp} D'' \cap \operatorname{Supp} G''$. If $\mu''$ is linear on $\tau'$ and a point $\tilde x \in O_{\tau'}$ over $\iota(W)$ lies in $\operatorname{Supp} D'' \cap \operatorname{Supp} G''$, then $M''(\tau') \ne \emptyset$ and $D'' = H''$ near $\tilde x$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The first claim is Lemma 12.27.8, part 1, for the subfan $\Sigma^Q$ of $\Sigma^P$. The map $(y, \beta) \mapsto (y, \beta + c(y))$ is an automorphism of $X_{\Sigma^Q}(P_N) \times \mathbb{A}^1$, with the inverse $(y, r) \mapsto (y, r - c(y))$, because $c$ is regular on $X_{\Sigma^Q}(P_N)$. It maps $\{\beta \ne -1\}$ onto $\{1 + r - c \ne 0\}$. The fan $\Sigma^Q \times e_r$ is regular by Lemma 12.27.8, part 1. The variety $X_{\Sigma^Q}(P_N)$ is open in $X_{\Sigma^P}(P_N)$, which is quasi-projective over every field by Lemma 12.27.8, part 1. So $Y_0 = X_{\Sigma^Q}(P_N) \times \mathbb{A}^1$ is quasi-projective over $k$ and over $\bar{\mathbb{Q}}$. The rays of $\Sigma^Q \times e_r$ lie in $Q \times \mathbb{R}_{\ge 0}$. By (R2) each monomial of $h_r$ has a weight at least 0 there, and $\langle \rho, \gamma' \rangle = g(\rho) \ge 0$ for $\rho \in Q$ by Lemma 12.27.8, part 3, while the weight of $\chi^{\gamma'}$ at $e_r$ is 0. A character with a weight at least 0 at each ray of a cone is regular on its chart, so the generators of $J''$ are regular on $Y_0$.

Part 2. As in Lemma 12.27.8, part 4. By Lemma 12.16.68, part 4, $G'' - D''$ is the pullback of $G - D = \operatorname{div}(x^\gamma / F)$. On $U^Q$, $F = b_0^{k_{\min}} \tilde h = b_0^{k_{\min}} \iota^* h_r$ and $x^\gamma = b_0^{\langle E, \gamma \rangle} \iota^* \chi^{\gamma'}$ by Lemma 12.27.8, part 2, and $b_0$ is a unit. So over $W$, $G'' - D''$ is $\operatorname{div}(\chi^{\gamma'}) - \operatorname{div}(h_r)$. By Lemma 12.25.3, part 1, $\operatorname{div} h_r = H'' + \sum_\rho \operatorname{val}''(\rho) E_\rho$ and $\operatorname{div} \chi^{\gamma'} = \sum_\rho g''(\rho) E_\rho$. By Lemma 12.16.68, part 1, $G''$ and $D''$ are effective with no common component, and $H''$ has no toric component. This gives the formula. In particular, with no blowups, the coefficient of $E_\rho$ for a ray $\rho$ of $\Sigma^Q$ is given by $\varphi''(\rho, 0) = \varphi(\rho)$, by (R2) and Lemma 12.27.8, part 3, and $\varphi''(e_r) = 0$, because $g''(e_r) = 0$ and $\operatorname{val}''(e_r) = 0$ by (R3) and (R2). So $\{r = 0\}$ is in neither divisor.

Part 3. The proof of Lemma 12.27.8, part 5, applies with $h_r$ in place of $\tilde h$. It is simpler here, because each monomial of $h_r$ is a generator of $J''$. $\square$

**Lemma 12.30.25 (partners).** In the setting of Definition 12.30.23, assume (R2), (R3) and (R4).

1. $\mu''(v, 0) = \mu(v)$ for $v \in Q$, and $\mu''(e_r) = 0$. So $\mu''$ is linear on each cone $\sigma' \in \Sigma^Q$ and on $\operatorname{cone}(e_r)$.
2. Let $\sigma' \in \Sigma^Q$ with $\sigma' \ne \{0\}$. Then $\mu''$ is linear on $\sigma' + e_r$ in each of these cases. (Case 1) $\sigma' \subseteq n_i^\perp$ for some $i$. (Case 2) $\sigma'$ is a face of a cone $\tau \in \Sigma_M$ that is mixed for $P$. (Case 3) $\sigma'$ is a face of a cone $\tau \in \Sigma_M$ that contains a point of $(P \cap \mathbb{R}^4_{\ge 0}) \setminus Q$.

Lean: none.

Status: proved here.

*Proof.* Part 1. By (R2), $\operatorname{val}''(v, 0) = \operatorname{val}(v)$, and $g''(v, 0) = g(v)$ by Lemma 12.27.8, part 3. So $\mu''(v, 0) = \mu(v)$. At $e_r$ the weight of $\chi^{\gamma'}$ is 0, and each monomial of $h_r$ has a weight at least 0 there, so $\mu''(e_r) = 0$. By Proposition 12.27.7, part 1, $\mu$ is linear on each cone of $\Sigma_M$. Let $\sigma' \in \Sigma^Q$. By the min-of-linear lemma some generator of $J$ attains $\mu$ at each ray of $\sigma'$. If it is $x^\gamma$, then $\chi^{\gamma'}$ attains $\mu''$ at each ray of $\sigma'$. If it is $x^m$, then $\operatorname{val} = \langle \cdot, m \rangle$ is linear on $\sigma'$, so $\operatorname{val}'' = \operatorname{val}$ is linear on $\sigma' \times 0$, and by the min-of-linear lemma, applied to the monomials of $h_r$, one monomial of $h_r$ attains $\operatorname{val}'' = \mu''$ at each ray of $\sigma'$.

Part 2. By Proposition 12.27.7, part 1, $\mu$ is linear on each cone of $\Sigma_M$. In cases 2 and 3 let $\tau$ be the cone of the case, and in case 1 put $\tau = \sigma'$. By the min-of-linear lemma, a generator of $J$ attains $\mu$ at each ray of $\tau$, so at each ray of $\sigma'$.

If the generator is $x^\gamma$: its partner $\chi^{\gamma'}$ has the weight $g = \mu = \mu''$ at each ray of $\sigma'$ (part 1), and the weight $0 = \mu''(e_r)$ at $e_r$. So it attains $\mu''$ at each ray of $\sigma' + e_r$.

Case 1 with the generator $x^m$, $m$ a vertex of $\Gamma(F)$. Then $\mu = \operatorname{val} = \langle \cdot, m \rangle$ on $\sigma'$, so $\operatorname{val}$ is linear on $\sigma'$. By (R3), $\operatorname{val}_{h_r(0)} = \operatorname{val}$ on $\sigma'$, and so it is linear there. It is the minimum of the weights of the monomials of $h_r$ without $r$. By the min-of-linear lemma, one such monomial attains it at each ray of $\sigma'$. There $\operatorname{val}_{h_r(0)} = \operatorname{val} = \operatorname{val}'' = \mu''$, so this monomial attains $\mu''$ at each ray of $\sigma'$. Its weight at $e_r$ is $0 = \mu''(e_r)$.

Cases 2 and 3 with the generator $x^m$. Then $\tau \subseteq N_m$, and $N_m$ contains a mixed pair or a point of $(P \cap \mathbb{R}^4_{\ge 0}) \setminus Q$. By (R4), $\sigma' \subseteq \tau \cap Q \subseteq N_m \cap Q \subseteq \bigcup_i n_i^\perp$. A convex cone that lies in a finite union of linear subspaces lies in one of them: otherwise each subspace meets the linear span of the cone in a proper subspace, and finitely many proper subspaces do not cover the cone, which has a nonempty interior in its span. So $\sigma' \subseteq n_i^\perp$ for some $i$, and case 1 applies. $\square$

Call a cone $\sigma' \in \Sigma^Q$ with $\sigma' \ne \{0\}$ *essential* if it is in none of the cases 1, 2 and 3 of Lemma 12.30.25. For an essential $\sigma'$ and a point $v$ of its relative interior, $\langle v, n_i \rangle > 0$ for each $i$. Indeed $\langle \cdot, n_i \rangle \ge 0$ on $\sigma' \subseteq Q$, and a linear form that is at least 0 on a cone and 0 at a point of its relative interior is 0 on the cone, which would put $\sigma'$ in case 1. Put
$$S(\sigma') = V_{U^Q}(\sigma') \cap \{ b_0 = \lambda \}, \qquad K = \bigcup_{\sigma' \text{ essential}} S(\sigma').$$

**Lemma 12.30.26 (the centers and their closedness).** In the setting of Definition 12.30.23, assume (R2), (R3) and (R4).

1. Let $\Sigma''$ be obtained from $\Sigma^Q \times e_r$ by star subdivisions at cones $\gamma_i$ on which $\mu''$ is not linear. Then the smallest cone of $\Sigma^Q \times e_r$ that contains $\gamma_i$ is $\sigma' + e_r$ for an essential $\sigma'$, and the image of $V(\gamma_i)$ in $Y_0$ lies in $V(\sigma' + e_r)$.
2. Let $\sigma'$ be essential. Then $c = 0$ on $V(\sigma') \subseteq Y_0$, $V(\sigma' + e_r) = V(\sigma') \cap \{r = 0\}$ lies in $\iota(U^Q)$, and $\iota^{-1}(V(\sigma' + e_r)) = S(\sigma')$.
3. Each $S(\sigma')$ is closed in $X_M$. So $K$ is closed in $X_M$, and $K \subseteq U^Q$.

Lean: none.

Status: proved here.

*Proof.* Part 1. A star subdivision subdivides cones, so each cone of $\Sigma''$ lies in a cone of $\Sigma^Q \times e_r$. Let $\kappa$ be the smallest one that contains $\gamma_i$. If $\mu''$ were linear on $\kappa$, it would be linear on $\gamma_i$. The cones of $\Sigma^Q \times e_r$ are the $\sigma'$ and the $\sigma' + e_r$ with $\sigma' \in \Sigma^Q$. By Lemma 12.30.25, part 1, $\mu''$ is linear on the $\sigma'$ and on $\operatorname{cone}(e_r)$. So $\kappa = \sigma' + e_r$ with $\sigma' \ne \{0\}$, and by Lemma 12.30.25, part 2, $\sigma'$ is essential. The relative interior of $\gamma_i$ lies in the relative interior of $\kappa$, so the toric morphism maps $O_{\gamma_i}$ into $O_\kappa$, and $V(\gamma_i)$ into $V(\kappa)$.

Part 2. $V(\sigma')$ is the union of the orbits $O_\tau$ with $\tau \supseteq \sigma'$. For such $\tau \in \Sigma^Q \times e_r$ and each $i$, $\langle \cdot, n_i \rangle \ge 0$ on $\tau$ and $> 0$ at the points of the relative interior of $\sigma'$, so $> 0$ on the relative interior of $\tau$. So $\chi^{n_i}$ vanishes on $O_\tau$, and $c = 0$ on $V(\sigma')$. On $V(\sigma') \cap \{r = 0\}$, $1 + r - c = 1$, so this set lies in $\iota(U^Q)$. Its preimage is $V_{U^Q}(\sigma') \cap \{\beta + c = 0\} = V_{U^Q}(\sigma') \cap \{\beta = 0\} = S(\sigma')$.

Part 3. Let $\tilde x$ be a point of the closure of $S(\sigma')$ in $X_M$, and let $\tilde x \in O_\tau$ with $\tau \in \Sigma_M$. The closure of $S(\sigma')$ lies in the closed set $V_{X_M}(\sigma')$, so $\tau \supseteq \sigma'$. Suppose that $\tau \not\subseteq P$. Since $\sigma'$ is not in case 2, $\tau$ is not mixed for $P$, so $\langle \cdot, m_0 \rangle \ge 0$ at each ray of $\tau$, or $\le 0$ at each ray, and it is not 0 at all rays. In the first case $b_0$ is regular on $U_\tau$ and vanishes on $O_\tau$. The set $\{b_0 = \lambda\} \cap U_\tau$ is closed in $U_\tau$ and contains $S(\sigma') \cap U_\tau$, so it contains $\tilde x$, and $b_0(\tilde x) = \lambda \ne 0$. This is a contradiction. In the second case use $1 / b_0$ and $1 / \lambda$. So $\tau \subseteq P$, and $\tau \subseteq P \cap \mathbb{R}^4_{\ge 0}$. If $\tau \not\subseteq Q$, then $\tau$ contains a point of $(P \cap \mathbb{R}^4_{\ge 0}) \setminus Q$, and $\sigma'$ is in case 3, which is excluded. So $\tau \in \Sigma^Q$, and $\tilde x \in U^Q$. The set $S(\sigma')$ is closed in $U^Q$, so $\tilde x \in S(\sigma')$. There are finitely many essential cones, so $K$ is closed. $\square$

**Theorem 12.30.27 (Theorem RC).** Let $k$ be algebraically closed, and assume (R0) to (R5) of Definition 12.30.23. Let Stage M be the sequence of Proposition 12.27.7. Let Stage R be the sequence of Theorem 12.25.7 on the fan $\Sigma^Q \times e_r$ for $J''$, carried to $X_M$ through $\iota$ and Proposition 12.27.12 with one open set $V_1 = U^Q$ and $K_1 = K$. Then Stage M followed by Stage R is a finite sequence of blowups $X_N \to \mathbb{A}^4_k$ of Lemma 12.16.68 for $D$ and $G$, with centers that are regular, irreducible and closed, and $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So K1 holds for $(\mathbb{A}^4_k, (F, x^\gamma))$ in the strong form.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* Step 1 (Stage M). By Proposition 12.27.7, part 1, Stage M is a sequence of Lemma 12.16.68 with regular, irreducible and closed centers. $X_M$ is regular and quasi-projective, of dimension 4.

Step 2 (Stage R on $Y_0$). By Lemma 12.30.24, part 1, Theorem 12.25.7 applies to $\Sigma^Q \times e_r$ and the generators of $J''$. It gives fans $\Sigma''_0 = \Sigma^Q \times e_r, \Sigma''_1, \dots, \Sigma''_s$, where $\Sigma''_{i+1}$ is the star subdivision of $\Sigma''_i$ at a cone $\gamma_i$ with $\dim \gamma_i \ge 2$ on which $\mu''$ is not linear, and $\mu''$ is linear on each cone of $\Sigma''_s$. By Lemma 12.30.26, parts 1 and 2, $V(\gamma_i)$ lies over $\iota(K)$, and $\iota(K) \subseteq \iota(U^Q)$. So the blowup along $V(\gamma_i)$ is a blowup of the preimage of $\iota(U^Q)$ along a center that lies over $\iota(K)$. By Lemma 12.25.3, part 5, the center is closed, irreducible and regular. By induction on $i$, Lemma 12.30.24, part 2, with $W = U^Q$, identifies the pair of Lemma 12.16.68 with the toric pair $(D'', G'')$, and Lemma 12.30.24, part 3, gives $V(\gamma_i) \subseteq \operatorname{Supp} D'' \cap \operatorname{Supp} G''$. So we get a sequence $\Pi_1$ of Lemma 12.16.68 for $(U^Q, D|_{U^Q}, G|_{U^Q})$, whose centers lie over $K$.

Step 3 (patching). Apply Proposition 12.27.12 to $U = X_M$, $s = 1$, $V_1 = U^Q$, $K_1 = K$ and $\Pi_1$. The set $K$ is closed in $X_M$ and lies in $U^Q$ by Lemma 12.30.26, part 3. This gives Stage R, a sequence $X_N \to X_M$ of Lemma 12.16.68, which is an isomorphism over $X_M \setminus K$, and over $U^Q$ it is $\Pi_1$, with its pair. Its centers are closed by Proposition 12.27.12, and regular and irreducible by step 2. The bad points of $X_M$ lie in $U^Q$, by step 4 (b) below, but not necessarily in $K$. The points of $U^Q \setminus K$ are covered by step 4 (a).

Step 4 (the end). Let $\tilde x$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$.

(a) Suppose that $\tilde x$ lies over $U^Q$. Then $\tilde x$ lies in $X_{\Sigma''_s}$ over $\iota(U^Q)$, and the pair near $\tilde x$ is the toric pair of Lemma 12.30.24, part 2. Let $\tilde x \in O_{\tau'}$ with $\tau' \in \Sigma''_s$. Since $\mu''$ is linear on $\tau'$, Lemma 12.30.24, part 3, gives $M''(\tau') \ne \emptyset$ and $D_N = H''$ near $\tilde x$. If $H''$ is not regular at $\tilde x$, then by Lemma 12.27.6 and Lemma 12.25.3, part 6, the face $\operatorname{in}''_{(v, w_r)} h_r$ has a singular zero on $T''$, where $(v, w_r)$ is a point of the relative interior of $\tau'$. Here $(v, w_r) \in |\Sigma^Q \times e_r| = Q \times \mathbb{R}_{\ge 0}$. This contradicts (R5).

(b) Suppose that $\tilde x$ does not lie over $U^Q$. Then it does not lie over $K$, so $X_N \to X_M$ is an isomorphism near $\tilde x$, and the pair near $\tilde x$ is the pair of $X_M$ near the image $\tilde y$ of $\tilde x$. Suppose that $D_N$ is not regular at $\tilde x$. By Proposition 12.27.7, part 2, and (R0), $\tilde y$ is a bad point of case 1: $\tilde y \in O_\tau$ with $\tau \subseteq P$. By the proof of Proposition 12.27.7, part 2, and Lemma 12.27.6, $\operatorname{in}_v F$ has a singular zero on the torus for each $v$ in the relative interior of $\tau$. Such $v$ lie in $P \cap \mathbb{R}^4_{\ge 0}$, so $\langle v, n_i \rangle > 0$ for each $i$ by (R1). So the relative interior of $\tau$ lies in $Q$, and so $\tau \subseteq Q$, $\tau \in \Sigma^Q$ and $\tilde y \in U^Q$. This contradicts the assumption of (b).

So $D_N$ is regular at each closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. The set of the points of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ at which $D_N$ is not regular is closed [Mat, Theorem 19.3], so if it were not empty it would contain a closed point. So $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. The strong form of K1 follows by Lemma 12.16.68, part 5, and Theorem 12.16.14, as in the proof of Theorem 12.27.13. $\square$

The localization in Theorem 12.30.27 replaces the global condition (H2) by the closedness of Lemma 12.30.26, which is paid for by (R1) and (R4).

**Theorem 12.30.28 (K1 for Example 12.27.28).** Let $k$ be algebraically closed of characteristic $p \ge 3$, let $a, b \ge 0$ be not both 0, and let $F$ and $x^\gamma = x^a y^b$ be as in (12.30.1). Then Stage M followed by Stage R with $c = t = z / y$ is a finite sequence of blowups $X_N \to \mathbb{A}^4_k$ of Lemma 12.16.68 for $D = \operatorname{div} F$ and $G = \operatorname{div} x^a y^b$, with centers that are regular, irreducible and closed, and $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So the strong form $\mathrm{Princ}_4$ of K1 holds for this pair. In particular K1 holds for this pair for all $p \ge 7$, and also for $p = 3$ and $p = 5$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

For $p = 3$ and $p = 5$ we use Remark 12.27.25: Lemma 12.16.68, Theorem 12.16.14 and Theorem 12.25.7 hold in every characteristic. Example 12.27.28 is stated for $p \ge 7$, but none of the arguments below uses $p \ge 7$.

*Proof.* We check (R0) to (R5) of Definition 12.30.23 with $m_0 = (0, -3, 2, 0)$, $\lambda = 1$, the vector $E = (0, 1, 2, 1)$ and the coordinates $x, u, t, b_0$ of Lemma 12.30.3. The characters $x$, $u = y^2 / w$ and $t = z / y$ lie in $E^\perp$ and form a basis of it, and the weights of $x$, $u$ and $t$ are coordinates $(v_x, v_u, v_t)$ on $P_N$. Take $c = t$, so $n_c = 1$ and $n_1$ is the exponent of $t$. By Lemma 12.30.3, part 2, $\tilde h = u^{6p} (\beta^p + (1 + \beta) t^p + x)$ with $k_{\min} = 3p$, and
$$h_r = u^{6p} \big( (r - t)^p + (1 + r - t) t^p + x \big) = u^{6p} (r^p + r t^p - t^{p + 1} + x).$$
Also $\langle E, \gamma \rangle = b$, $\gamma' = \gamma - b m_0 = (a, 4b, -2b, 0)$ and $\chi^{\gamma'} = x^a u^{2b}$. By Lemma 12.30.3, part 4, $P \cap \mathbb{R}^4_{\ge 0} = \{v_x \ge 0, v_u \ge 0, v_t \ge -2 v_u\}$, so $Q = \{v_x \ge 0, v_u \ge 0, v_t \ge 0\}$.

(R0) is Lemma 12.30.1, part 3.

(R1). By Lemma 12.30.1, part 2, a face $\operatorname{in}_v F$ with a singular zero on the torus has $v \in R_{\deg}$, so $v_z > v_y$. On $P$, $v_y = 2 v_u$ and $v_z = v_t + 2 v_u$, so $\langle v, n_1 \rangle = v_t > 0$.

(R2). The exponents of the monomials of $h_r$ in $x, u, t, r$ are at least 0, so their weights are at least 0 on $Q \times \mathbb{R}_{\ge 0}$. The weights of $u^{6p} r^p$, $u^{6p} r t^p$, $u^{6p} t^{p + 1}$ and $u^{6p} x$ at $(v, 0)$ are $6p v_u$, $6p v_u + p v_t$, $6p v_u + (p + 1) v_t$ and $6p v_u + v_x$. On $Q$ the minimum is $6p v_u$, which is $\operatorname{val}(v)$ by Lemma 12.30.3, part 3.

(R3). $h_r(0) = u^{6p} (x - t^{p + 1}) \ne 0$. On $Q \cap n_1^\perp = Q \cap \{v_t = 0\}$ its valuation is $6p v_u + \min(v_x, 0) = 6p v_u = \operatorname{val}(v)$.

(R4). By Lemma 12.30.1, part 1, the vertices of $\Gamma(F)$ are the exponents of $A$, $B$ and $C$. We have $\langle v, m_0 \rangle = 2 v_w - 3 v_y$. The term $A$ attains $\operatorname{val}$ only where $2p v_w \le 3p v_y$, so $N_A \subseteq \{\langle \cdot, m_0 \rangle \le 0\}$, and in the same way $N_B \subseteq \{\langle \cdot, m_0 \rangle \ge 0\}$. So neither contains a mixed pair. A point $v$ of $(P \cap \mathbb{R}^4_{\ge 0}) \setminus Q$ has $v_t < 0$. There $\operatorname{val}(v) = 6p v_u + p v_t < 6p v_u$, the common weight of $A$ and $B$ on $P$ (Lemma 12.30.3, part 3), so $v \notin N_A \cup N_B$. So (R4) holds for $A$ and $B$, because its hypothesis fails. For $C$: on $Q$ the weight of $C$ is $6p v_u + p v_t$, and it equals $\operatorname{val}(v) = 6p v_u$ only if $v_t = 0$. So $N_C \cap Q \subseteq n_1^\perp$, and (R4) holds for $C$.

(R5). On the torus $u^{6p}$ is a unit, so a face of $h_r$ is $u^{6p}$ times a sub-sum $f$ of $r^p + r t^p - t^{p + 1} + x$, and it has a singular zero on the torus if and only if $f$ has one. If $f$ contains $x$, then $\partial_x f = 1$. Otherwise $f$ is a sub-sum of $r^p + r t^p - t^{p + 1}$. A monomial has no zero on the torus. The exponents of $r^p$, $r t^p$ and $t^{p + 1}$ in the coordinates $x, u, t, r$ are $(0, 0, 0, p)$, $(0, 0, p, 1)$ and $(0, 0, p + 1, 0)$. The differences from the first are $(0, 0, p, 1 - p)$ and $(0, 0, p + 1, -p)$, which are $(0, 0, 0, 1)$ and $(0, 0, 1, 0)$ modulo $p$, and are linearly independent in $\mathbb{F}_p^4$. So each sub-sum with at least two terms has affinely independent exponents modulo $p$, and by Lemma 12.27.16 it has no singular zero on the torus.

So Theorem 12.30.27 applies. $\square$

**Corollary 12.30.29 (where the centers go).** In Theorem 12.30.28, the centers of Stage M map into $Z \cap \{y = w = 0\}$, and the centers of Stage R map into $Z \cap \{w^2 = y^3, \ z = 0\}$.

Lean: none.

Status: proved here.

*Proof.* The generators $w^{2p}$ and $y^{3p}$ of $J$ are pure powers, so by Lemma 12.27.5 the centers of Stage M map into $\{y = 0\} \cap \{w = 0\}$. By Lemma 12.30.26, the centers of Stage R map into the sets $S(\sigma')$ with $\sigma'$ essential. On $S(\sigma')$, $b_0 = 1$, so $q = y^3 \beta = 0$ by Lemma 12.30.3, part 1, and $t = c = 0$ by Lemma 12.30.26, part 2, so $z = t u^2 b_0 = 0$. All centers lie over $Z$, because they lie in the support of the pair. $\square$

**Remark 12.30.30 (the graph over $Q$).** On $Q$, that is, for $v \in P$ with $v_t \ge 0$, $\operatorname{val}_{q'} = \operatorname{val}_q = 6 v_u$ and $r = q' / y^3$ (Lemma 12.30.3, part 1). So Stage R is the graph of $q'$ over $U^Q$ in the sense of Remark 12.30.19, and the coordinate $r$ is the hidden coordinate $s'$ divided by $y^3$. The region $R_c$ of Proposition 12.30.20, where the global graph of $q'$ fails (H2), lies outside $P$ (Remark 12.30.22). For $p \ge 3$ the only hypothesis that needed the localization is (H2).

### Removing hidden $p$-th powers in the β-chart

How general is Theorem 12.30.28? We study the substitution $\beta \mapsto r = \beta + c$ for a model polynomial. Keep the notation of Definition 12.30.23, let $k$ be algebraically closed of characteristic $p \ge 3$, put $M_P = E^\perp$, the dual lattice of $P_N$, and let $N' = P_N \oplus \mathbb{Z} e_\beta$, a lattice of rank 4. We treat the *linear case*
$$h = \beta^p + a_1 \beta + a_0, \qquad a_1, a_0 \in k[M_P], \tag{12.30.3}$$
and allow a monomial factor: $\tilde h = \chi^{n_0} h$ with $n_0 \in M_P$. In Theorem 12.30.28, $\tilde h = u^{6p} h$ with $a_1 = t^p$ and $a_0 = t^p + x$. The linear case occurs, for example, when the class of the degenerate face gives a monomial times $\beta^p$ in $\tilde h$ and each other class $C$ of Definition 12.27.2, part 5, has $\deg q_C \le 1$. The substitution $\beta = r - c$ with $c \in k[M_P]$ gives
$$h = r^p + a_1 r + a'_0, \qquad a'_0 = a_0 - c^p - a_1 c,$$
because $(r - c)^p = r^p - c^p$ in characteristic $p$. The weights are $(v, w)$ with $v \in (P_N)_{\mathbb{R}}$ and $w$ the weight of $\beta$ or $r$.

**Lemma 12.30.31 (the faces of $h$).** Let $h = r^p + a_1 r + a_0$ be as in (12.30.3), with $r$ in place of $\beta$, let $(v, w) \in N'_{\mathbb{R}}$, and let $h_0 = \operatorname{in}_{(v, w)} h$.

1. If $a_1 = c_\alpha \chi^\alpha$ is a monomial with $c_\alpha \ne 0$ and $h_0$ contains the term $c_\alpha \chi^\alpha r$, then $h_0$ has no singular zero on the torus.
2. If $h_0$ contains no term of $a_1 r$, then $h_0 = \varepsilon r^p + B$ with $\varepsilon \in \{0, 1\}$ and $B$ a face of $a_0$ or $B = 0$. If $\varepsilon = 1$, then $h_0$ has a singular zero on the torus if and only if $B$ has a torus point $\zeta$ with $dB(\zeta) = 0$ and $B(\zeta) \ne 0$. If $\varepsilon = 0$, then $h_0$ has a singular zero on the torus if and only if $B$ has one.
3. Let $B = \sum_{j} b_j \chi^{m_j}$ with at least one term and all $b_j \ne 0$. If the images of the $m_j$ in $M_P / p M_P$ are linearly independent over $\mathbb{F}_p$, then $dB$ has no zero on the torus. If the images of the differences $m_j - m_1$ are linearly independent, then $B$ has no singular zero on the torus.

Lean: none.

Status: proved here.

*Proof.* Part 1. $\partial_r h_0 = c_\alpha \chi^\alpha \ne 0$ on the torus, because $\partial_r r^p = 0$ and no other term of $h_0$ contains $r$.

Part 2. All the partial derivatives of $r^p$ vanish, so the singular zeros of $h_0$ on the torus are the torus points with $\varepsilon r^p + B = 0$ and $dB = 0$. If $\varepsilon = 1$, then for each torus point $\zeta$ of the variables of $M_P$ there is a unique $r$ with $r^p = -B(\zeta)$, and it is a torus coordinate if and only if $B(\zeta) \ne 0$.

Part 3. Let $x_1, \dots, x_3$ be the characters of a basis of $M_P$. Then $x_i \partial_{x_i} B = \sum_j b_j m_{j, i} \chi^{m_j}$, where $m_{j, i}$ is the $i$-th coordinate of $m_j$. If $dB(\zeta) = 0$ at a torus point $\zeta$, then $\sum_j (b_j \chi^{m_j}(\zeta)) \bar m_j = 0$ in $k^3$, where $\bar m_j \in \mathbb{F}_p^3 \subseteq k^3$ is the image of $m_j$. Vectors with entries in $\mathbb{F}_p$ that are independent over $\mathbb{F}_p$ are independent over $k$, because the rank of a matrix does not change under a field extension. So $b_j \chi^{m_j}(\zeta) = 0$ for each $j$, which is impossible on the torus. The second statement is Lemma 12.27.16 for the lattice $M_P \oplus \mathbb{Z}$ of rank 4, since the $m_j$ have the $r$-entry 0. $\square$

So the degenerate faces of (12.30.3) are of two kinds. *Hidden $p$-th powers*: faces $r^p + B$ with $B \ne 0$ and all the exponents of $B$ in $p M_P$, so that $dB = 0$ and $r^p + B = (r + B^{1/p})^p$. *Other degeneracies*: a face $B$ with a critical point that does not come from $p$-th powers, or a face of $a_1$ that is not a monomial and has a zero on the torus.

Now let $a_1 = c_\alpha \chi^\alpha$ with $c_\alpha \ne 0$. For $m \in M_P$ put $d(m) = (p - 1) m - p \alpha$. For $d \ne 0$ let $v_p(d)$ be the largest $e \ge 0$ with $d \in p^e M_P$. Put $m^* = p \alpha / (p - 1)$ when this is in $M_P$.

**Lemma 12.30.32 (the invariant $d$).**

1. $m \in p M_P$ if and only if $d(m) \in p M_P$.
2. For $m \in p M_P$, $d(\alpha + m / p) = d(m) / p$.
3. $d(m) = 0$ if and only if $m = m^*$.
4. Let $w = \langle v, m \rangle / p$, so that $\chi^m$ and $r^p$ have the same weight at $(v, w)$. Then the weight of $\chi^m$ is smaller than the weight of $c_\alpha \chi^\alpha r$ if and only if $\langle v, d(m) \rangle < 0$, and they are equal if and only if $\langle v, d(m) \rangle = 0$. For $m \in p M_P$ the region $\{\langle v, d(m) \rangle < 0\}$ is the same for $m$ and for $\alpha + m / p$.

Lean: none.

Status: proved here.

*Proof.* Part 1. $d(m) \equiv -m$ modulo $p M_P$. Part 2. $(p - 1)(\alpha + m / p) - p \alpha = ((p - 1) m - p \alpha) / p$. Part 3 is clear. Part 4. At $(v, w)$ the weight of $\chi^\alpha r$ is $\langle v, \alpha \rangle + \langle v, m \rangle / p$, and $\langle v, m \rangle - \langle v, \alpha \rangle - \langle v, m \rangle / p = \langle v, d(m) \rangle / p$. The last claim follows from part 2. $\square$

**Theorem 12.30.33 (Theorem P, cleaning a monomial $a_1$).** Let $h = \beta^p + c_\alpha \chi^\alpha \beta + a_0$ with $c_\alpha \ne 0$ and $a_0 = \sum_m b_m \chi^m \in k[M_P]$, and put
$$\Phi(a_0) = \sum_{m \in \operatorname{supp} a_0, \ d(m) \ne 0} v_p(d(m)).$$

1. There is $c \in k[M_P]$, a sum of at most $\Phi(a_0)$ monomials, such that with $r = \beta + c$, $h = r^p + c_\alpha \chi^\alpha r + a_0^N$ and $\operatorname{supp} a_0^N \cap p M_P \subseteq \{m^*\}$. It is obtained by at most $\Phi(a_0)$ cleaning steps, one at a time, or by at most $\max v_p(d(m))$ rounds of steps done together.
2. No face of $h_N = r^p + c_\alpha \chi^\alpha r + a_0^N$ at a weight of $N'_{\mathbb{R}}$ is a hidden $p$-th power, that is, a face $r^p + B$ with $B \ne 0$ and all the exponents of $B$ in $p M_P$.
3. Assume that for each weight $(v, w) \in N'_{\mathbb{R}}$ at which $\operatorname{in}_{(v, w)} h_N$ does not contain $c_\alpha \chi^\alpha r$ and its part $B$ without $r$ has at least two terms, the exponents of $B$ are linearly independent modulo $p$. Then no face of $h_N$ at a weight of $N'_{\mathbb{R}}$ has a singular zero on the torus.

Lean: none.

Status: proved here.

*Proof.* Part 1. A *cleaning step* at $m \in \operatorname{supp} a_0 \cap p M_P$ with $d(m) \ne 0$ is the substitution $\beta = r - c_m$ with $c_m = b_m^{1/p} \chi^{m / p}$, where $b_m^{1/p} \in k$ exists because $k$ is algebraically closed. It replaces $a_0$ by
$$a'_0 = a_0 - b_m \chi^m - c_\alpha b_m^{1/p} \chi^{\alpha + m / p}.$$
Since $d(m) \ne 0$, $\alpha + m / p \ne m$, so the term $\chi^m$ disappears, and at most one other coefficient changes, at $m' = \alpha + m / p$. By Lemma 12.30.32, part 1, the exponents $m$ with $d(m) \ne 0$ and $v_p(d(m)) \ge 1$ are those in $p M_P \setminus \{m^*\}$. The removed exponent contributes $v_p(d(m)) \ge 1$ to $\Phi$. By Lemma 12.30.32, part 2, $d(m') = d(m) / p \ne 0$, so if $m'$ is new, it contributes $v_p(d(m)) - 1$. If $m'$ was already in $\operatorname{supp} a_0$, its contribution does not change, or becomes 0 if its coefficient vanishes. So $\Phi$ drops by at least 1 at each step, and after at most $\Phi(a_0)$ steps no exponent in $p M_P \setminus \{m^*\}$ is left. The substitutions add up: if $\beta = r_1 - c_1$ and $r_1 = r - c_2$, then $\beta = r - (c_1 + c_2)$. So $c$ is the sum of the $c_m$ of the steps, and has at most $\Phi(a_0)$ monomials.

The steps along different chains $m, \alpha + m / p, \dots$ need not commute: a new exponent $\alpha + m / p$ can be an exponent $m''$ that is already in $a_0$, and then the order of the steps changes their number. Rounds avoid this. In one round, clean all the current $m \in \operatorname{supp} a_0 \cap p M_P$ with $d(m) \ne 0$ at once, with $c = \sum_m c_m$. Since $c \mapsto c^p + c_\alpha \chi^\alpha c$ is additive, the new $a_0$ is $a_0 - \sum_m b_m \chi^m - \sum_m c_\alpha b_m^{1/p} \chi^{\alpha + m / p}$. Each exponent of the new $a_0$ in $p M_P$ with $d \ne 0$ is $\alpha + m / p$ for an $m$ of the round, because the other exponents in $p M_P$ with $d \ne 0$ were removed. So its $v_p$ is $v_p(d(m)) - 1$, and the largest $v_p$ drops by at least 1 in each round.

Part 2. Let $r^p + B$ be a face with $B \ne 0$ and all the exponents of $B$ in $p M_P$. By part 1, $B = b \chi^{m^*}$. Then $p w = \langle v, m^* \rangle$, and by Lemma 12.30.32, part 4, with $d(m^*) = 0$, the term $c_\alpha \chi^\alpha r$ has the same weight. So the face contains it, and it is not of the form $r^p + B$.

Part 3. Let $h_0$ be a face. If it contains $c_\alpha \chi^\alpha r$, use Lemma 12.30.31, part 1. Otherwise $h_0 = \varepsilon r^p + B$ as in Lemma 12.30.31, part 2. If $B = 0$, then $h_0 = r^p$ has no zero on the torus. If $B$ has at least two terms, $dB$ has no zero on the torus by the hypothesis and Lemma 12.30.31, part 3, so $h_0$ has no singular zero. Let $B = b \chi^m$ be one term. If $\varepsilon = 0$, $h_0$ is a monomial. If $\varepsilon = 1$, then $m \ne m^*$ by part 2, so $m \notin p M_P$ by part 1, and $dB \ne 0$ on the torus by Lemma 12.30.31, part 3. $\square$

Part 3 is, in substance, a restatement of Lemma 12.30.31. Its content is the sufficient condition on the faces of $a_0^N$. It is stated over all weights of $N'_{\mathbb{R}}$, and so it gives (R5), which asks only for the weights of $Q \times \mathbb{R}_{\ge 0}$.

**Example 12.30.34 (the test).** In Theorem 12.30.28, $h = \beta^p + t^p \beta + t^p + x$, so $\alpha = p e_t$, $c_\alpha = 1$ and $a_0 = t^p + x$. For $m = p e_t$, $d(m) = (p - 1) p e_t - p^2 e_t = -p e_t$, so $v_p(d(m)) = 1$. For $m = e_x$, $v_p(d(m)) = 0$. So $\Phi(a_0) = 1$. The region $\{\langle v, d(p e_t) \rangle < 0\}$ is $\{v_t > 0\}$, and it contains $R_{\deg} \cap P$, on which $v_t > 0$ (see the check of (R1) in the proof of Theorem 12.30.28). One cleaning step, $\beta = r - t$, gives $a_0^N = t^p + x - t^p - t^p \cdot t = x - t^{p + 1}$, whose exponents $e_x$ and $(p + 1) e_t$ are linearly independent modulo $p$. Also $m^* = p^2 e_t / (p - 1) \notin M_P$ for $p \ge 3$. So the hypothesis of Theorem 12.30.33, part 3, holds. This is the substitution $c = t$ of Theorem 12.30.28.

**Corollary 12.30.35 (faces $q^p$ plus terms of higher weight, $q$ a binomial).** Let $F$ and $x^\gamma$ satisfy (R0) of Definition 12.30.23. Assume that $\tilde h = \chi^{n_0} h$ with $n_0 \in M_P$ and $h = \beta^p + c_\alpha \chi^\alpha \beta + a_0$ as in Theorem 12.30.33. Let $c$ be the polynomial of Theorem 12.30.33, part 1, assume that $c \ne 0$, and that the hypothesis of part 3 holds. If (R1) to (R4) hold for $c$, then K1 holds for $(\mathbb{A}^4_k, (F, x^\gamma))$ in the strong form.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* $h_r = \chi^{n_0} h_N$, and on the torus $\chi^{n_0}$ is a unit, so the faces of $h_r$ and of $h_N$ at the same weight have the same singular zeros on the torus. By Theorem 12.30.33, part 3, (R5) holds. Theorem 12.30.27 applies. $\square$

(R1) to (R4) are not automatic. The polynomial $c$ can contain monomials that are not regular on the region where the degenerate faces live, and then (R2) or (R4) fails. We do not claim (R1) to (R4) in general (Problem 12.30.40, part 4).

Now let $a_1 = \sum_{i = 1}^{n_a} a_{1, i} \chi^{\alpha_i}$ with $a_{1, i} \ne 0$. Let $\Gamma_0 \subseteq M_P$ be the smallest set that contains $m / p$ for each $m \in \operatorname{supp} a_0 \cap p M_P$, and that contains $(\alpha_i + \gamma_0) / p$ whenever $\gamma_0 \in \Gamma_0$ and $\alpha_i + \gamma_0 \in p M_P$. We call it the *chain closure*.

**Lemma 12.30.36 (one Artin-Schreier substitution).** $\Gamma_0$ is finite, and there is $c = \sum_{\gamma_0 \in \Gamma_0} C_{\gamma_0} \chi^{\gamma_0}$ with $C_{\gamma_0} \in k$ such that $a'_0 = a_0 - c^p - a_1 c$ has no exponent in $p M_P$.

Lean: none.

Status: proved here.

*Proof.* Step 1 (finiteness). Fix a norm on $(M_P)_{\mathbb{R}}$, put $A = \max_i \|\alpha_i\|$, and let $R$ bound the norms of the $m / p$, $m \in \operatorname{supp} a_0 \cap p M_P$. Put $R' = \max(R, A / (p - 1))$. If $\|\gamma_0\| \le R'$, then $\|(\alpha_i + \gamma_0) / p\| \le (A + R') / p \le R'$, because $A \le (p - 1) R'$. So the set of the lattice points of norm at most $R'$ has the closure property, and it contains the starting set. So $\Gamma_0$ lies in it, and it is finite.

Step 2 (the coefficients). The exponents of $a'_0$ lie in $\operatorname{supp} a_0 \cup p \Gamma_0 \cup \bigcup_i (\alpha_i + \Gamma_0)$. Those in $p M_P$ are of the form $p \gamma_0$ with $\gamma_0 \in \Gamma_0$: for $\operatorname{supp} a_0 \cap p M_P$ and $p \Gamma_0$ by the definition, and for $\alpha_i + \gamma'_0 \in p M_P$ with $\gamma'_0 \in \Gamma_0$ by the closure property. The coefficient of $\chi^{p \gamma_0}$ in $a'_0$ is
$$b_{p \gamma_0} - C_{\gamma_0}^p - \sum_{i : \, p \gamma_0 - \alpha_i \in \Gamma_0} a_{1, i} C_{p \gamma_0 - \alpha_i},$$
where $b_{p \gamma_0}$ is the coefficient of $\chi^{p \gamma_0}$ in $a_0$, possibly 0. Here we use $c^p = \sum_{\gamma_0} C_{\gamma_0}^p \chi^{p \gamma_0}$.

Step 3 (the system). So we need a solution in $k^{\Gamma_0}$ of the system $f_{\gamma_0}(C) = b_{p \gamma_0}$, $\gamma_0 \in \Gamma_0$, where $f_{\gamma_0} = C_{\gamma_0}^p + \sum_i a_{1, i} C_{p \gamma_0 - \alpha_i}$. Let $f \colon \mathbb{A}^{\Gamma_0} \to \mathbb{A}^{\Gamma_0}$ be the map with these components. We show that $k[C]$ is generated as a $k[f]$-module by the monomials $C^e$ with all exponents $e_{\gamma_0} < p$. By induction on the degree: if a monomial $C^e$ has $e_{\gamma_0} \ge p$, write $C^e = C^{e'} C_{\gamma_0}^p$ with $\deg C^{e'} = \deg C^e - p$. Then $C^e = f_{\gamma_0} C^{e'} - C^{e'} l_{\gamma_0}$, where $l_{\gamma_0}$ is the linear part of $f_{\gamma_0}$. Both $C^{e'}$ and $C^{e'} l_{\gamma_0}$ have degree less than $\deg C^e$, because $p \ge 2$, so they lie in the module by induction, and so does $C^e$. So $k[C]$ is a finite $k[f]$-module. Then the $f_{\gamma_0}$ are algebraically independent, because $k[C]$ is integral over $k[f]$ and has transcendence degree $|\Gamma_0|$. So $f$ is finite and dominant. A finite morphism is closed, so $f$ is surjective, and the system has a solution. $\square$

So the hidden $p$-th powers always go away in one substitution. We do not claim that the monomials $\chi^{\gamma_0}$ are regular where they are needed.

**Lemma 12.30.37 (cycles).** Follow a chain $\gamma_{j + 1} = (\alpha_{i_j} + \gamma_j) / p$ for $j = 0, \dots, l - 1$. If $\gamma_l = \gamma_0$, then
$$\gamma_0 = \frac{1}{p^l - 1} \sum_{j = 0}^{l - 1} p^j \alpha_{i_j}.$$
For $l = 1$ this is $\gamma_0 = \alpha / (p - 1) = m^* / p$.

Lean: none.

Status: proved here.

*Proof.* By induction on $l$, $\gamma_l = \gamma_0 / p^l + \sum_{j = 0}^{l - 1} \alpha_{i_j} / p^{l - j}$. If $\gamma_l = \gamma_0$, multiply by $p^l$: $(p^l - 1) \gamma_0 = \sum_j p^j \alpha_{i_j}$. $\square$

By step 1 of the proof of Lemma 12.30.36 each chain stays in a finite set, so it stops (when $\alpha_i + \gamma_j \notin p M_P$ for all $i$) or becomes periodic. Periodic chains do not matter for Lemma 12.30.36, because the system is solved at once and not step by step.

**Example 12.30.38 (a face without hidden $p$-th powers that is still degenerate).** Let $p \ge 3$, use the characters $x$ and $t$ of $M_P$, and let $B = x t^p + x^{p + 2}$. Its exponents $(1, p)$ and $(p + 2, 0)$ do not lie in $p M_P$, because $p \nmid 1$ and $p \nmid p + 2$. Here $\partial_t B = 0$ and $\partial_x B = t^p + 2 x^{p + 1}$. At the torus points with $t^p = -2 x^{p + 1}$, $dB = 0$ and $B = x (t^p + x^{p + 1}) = -x^{p + 2} \ne 0$. By Lemma 12.30.31, part 2, $\beta^p + x t^p + x^{p + 2}$ has singular zeros on the torus, the points with $t^p = -2 x^{p + 1}$ and $\beta^p = x^{p + 2}$, although it has no hidden $p$-th power. Its exponents are $(1, 0)$ and $(2, 0)$ modulo $p$, which are linearly dependent. No substitution $\beta \mapsto \beta + c$ changes this face at the weights where it is the face of $a_0$: such a face is of the kind of the face $z^p + w^4 + w^5$ of case (S) of Section 12.27, which is treated there by a second toric structure at its singular points. A general form of that step is open (Problem 12.30.40, part 3).

**Remark 12.30.39 (literature).** That naive coordinate changes need not terminate in characteristic $p$ goes back to the examples of Moh [Moh87] (Volume 7, Example 1.4.2), and cycles of singularities in positive characteristic are studied by Hauser and Perlega [HP19a] (Volume 7, Theorem 1.4.3). We did not compare these sources with the statements of this section, and the relation is only a pointer. Theorem 12.30.33 gives a bound on the number of steps for one model, (12.30.3) with a monomial $a_1$, and Lemma 12.30.37 shows where periodic chains of exponents can close.

**Problem 12.30.40 (open items).**

1. The localized form of Theorem 12.30.17, with the graph taken over an open toric set that contains the bad set, as a general theorem. Theorem 12.30.27 is one case.
2. Higher powers of $\beta$ in the other classes, beyond the linear case (12.30.3).
3. A non-monomial $a_1$: the faces $r^p + A r + B$ in which $A$ has zeros on the torus, and the critical points of faces of $a'_0$ with several terms, as in Example 12.30.38.
4. (R1) to (R4) for the cleaning polynomial of Theorem 12.30.33 or Lemma 12.30.36 in general.
5. For the test polynomial with $a = 0$: whether the failure of (H2) on $R_c$ matters for a version of Theorem 12.30.10 that asks (H2) only at G-side lifts. This is not needed, because Theorem 12.30.28 covers $a = 0$.
6. (H3) for the first stage of the test polynomial (Example 12.30.5). This is not needed.

Lean: none.

Status: open. Corollary 12.37.11 settles the instance of part 3 given by Example 12.30.38: the strong form of K1 holds for $(\mathbb{A}^4, (h_\varepsilon, x^a t^b \beta^d u^c))$ with $h_\varepsilon = \beta^p + x t^p + x^{p + 2} + \varepsilon x^{p + 1} t u$, $\varepsilon = 0, 1$, for every $p \ge 3$.

**Remark 12.30.41 (computer checks).** No item of this section depends on these runs. Singular zeros on the torus were tested by a Gröbner basis over $\mathbb{F}_p$ of $f$, its partial derivatives (or the $x_i \partial_i f$) and $1 - T \prod_i x_i$, which is $\{1\}$ exactly when $f$ has no singular zero on the torus over the algebraic closure.

1. The author. Sympy over $\mathbb{F}_p$ for $p = 7, 11, 13$. The identities of Lemmas 12.30.2 and 12.30.3 hold. Among the subsets of the four terms of $F$, only $\{A, B\}$ has a singular zero on the torus, and no subset of the monomials of $r^p + r t^p - t^{p + 1} + x$ has one. At $v = (100, 2, 10, 1)$ the values of Example 12.30.21 hold.
2. The referee. Sympy 1.14.0 over $\mathbb{F}_p$ for $p = 3, 5, 7, 11, 13$. The identities of Lemmas 12.30.2 and 12.30.3 hold, and the identity of Lemma 12.30.2, part 1, fails over $\mathbb{Q}$. Only $\{A, B\}$ is degenerate. The values of Example 12.30.21 hold. On 400 random points of $R_c$ for each $p$, Proposition 12.30.20 has no violation. The first stage has a common zero of rank 1 (Example 12.30.5). No subset of the monomials of $h_r$ is degenerate, and (R2) to (R4) hold on 6000 random weights. Example 12.30.38 has a singular zero on the torus for $p = 3, 5, 7$. Example 12.30.34 gives $\Phi = 1$, one step and $a_0^N = x - t^{p + 1}$. Theorem 12.30.33 was tested on 1200 random instances over $\mathbb{F}_3$, $\mathbb{F}_5$ and $\mathbb{F}_7$ in ranks 2 and 3, with a random order of the steps: $\Phi$ dropped at each step, the number of steps was at most $\Phi(a_0)$, and the final support met $p M_P$ at most in $m^*$. 75 random systems of Lemma 12.30.36 for $p = 3, 5, 7$ were all solvable, and Lemma 12.30.37 held on 16723 cycles in exact rational arithmetic.

### Exercises

1. Check Lemma 12.30.2, part 1, for $p = 3$ by expanding both sides. Hint: $(q + y^2 z)^3 = q^3 + y^6 z^3$ in characteristic 3.
2. Show that $\gamma' = (a, 4b, -2b, 0)$ and $\chi^{\gamma'} = x^a u^{2b}$ in Theorem 12.30.28. Hint: $\langle E, \gamma \rangle = b$ and $y^4 / w^2 = u^2$.
3. Compute $h_r$ from $\tilde h$ in Theorem 12.30.28, and check that the $r$-free part is $u^{6p} (x - t^{p + 1})$. Hint: $(r - t)^p = r^p - t^p$.
4. In Example 12.30.21, compute $\operatorname{val}_F(v)$ for $p = 17$, and say whether $\operatorname{val}_{P_2} < \operatorname{val}_F$ still holds. Hint: $\min(6p, 5p + 14)$.
5. Show that $N_A \subseteq \{\langle \cdot, m_0 \rangle \le 0\}$ for the vertex $A = w^{2p}$ of $\Gamma(F)$. Hint: compare the weights of $A$ and $B$.
6. Let $a_1 = \chi^{\alpha}$ with $\alpha \notin p M_P$, and $a_0 = \chi^{p^2 m_1}$ with $m_1 \in M_P$. Show that $\Phi(a_0) = 1$, and that one cleaning step gives $a_0^N = -\chi^{\alpha + p m_1}$. Hint: $d(p^2 m_1) \equiv -p \alpha$ modulo $p^2 M_P$.
7. Prove that the cycle point of Lemma 12.30.37 for $l = 2$, $\alpha_{i_0} = \alpha_{i_1} = \alpha$ is $\alpha / (p - 1)$. Hint: $(1 + p) / (p^2 - 1) = 1 / (p - 1)$.
8. Find the singular zeros of $\beta^p + x t^p + x^{p + 2}$ for $p = 3$. Hint: $t^3 = -2 x^4 = x^4$ in characteristic 3.

### What this section does not prove

- It does not check the snc clause of Section 12.29 for the pair of Theorem 12.30.28, so it does not give $\mathrm{K1}^{\log}$ (Conjecture 12.16.37) for it, and it does not extend Theorem 12.29.25.
- It does not prove the localized form of Theorem 12.30.17 (Problem 12.30.40, part 1).
- It does not answer Question 12.28.24 in general. It shows that Example 12.27.28 is not a counterexample.
- It does not treat the cases of Problem 12.30.40, parts 2 to 4: higher powers of $\beta$, a non-monomial $a_1$, and (R1) to (R4) for the cleaning polynomial.
- It does not prove K1 in general, nor Conjecture 12.16.24 or Conjecture 12.16.25.
- It works over an algebraically closed field. We do not do the descent to other fields here.

### Status

- Lemmas 12.30.1 to 12.30.3, 12.30.7 to 12.30.9, 12.30.16, 12.30.24 to 12.30.26, 12.30.31, 12.30.32, 12.30.36 and 12.30.37, Proposition 12.30.20, Theorem 12.30.33, Corollary 12.30.29 and Examples 12.30.5, 12.30.21, 12.30.34 and 12.30.38 are proved here by hand.
- Theorems 12.30.10, 12.30.27 and 12.30.28 and Corollaries 12.30.18 and 12.30.35 are proved here, given Theorem 12.25.7 and Theorem 12.16.14, that is, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Lemma 12.16.68, part 5. Theorem 12.30.17 is proved here, given Theorem 12.25.7. They do not depend on a computer.
- Problem 12.30.40 is open. Remark 12.30.41 describes computer checks, and no item depends on them.
- The results come from a research note of this project and from a referee report on it. The referee read the hand proofs and checked the computations by computer. While we checked the note, we corrected these points. (1) Theorem 12.25.7 needs a quasi-projective toric variety: Lemma 12.30.8, part 5, proves that $X_{\hat\Sigma}$ is quasi-projective, and (B0) and step 6 of the proof of Theorem 12.30.17 carry this through the iteration. (2) Lemma 12.30.7 allows cones that are not of full dimension. (3) The identities of Lemma 12.30.2 hold in characteristic $p$, not in every characteristic (part 4). (4) The clause of Proposition 12.30.20 for $P_T$ is stated only for $v$ in a q-cone of $\Sigma_M$, where the base lift exists. (5) Lemma 12.30.24, part 1, proves that $Y_0$ is quasi-projective. (6) Lemma 12.30.24, parts 2 and 3, gives the bookkeeping of Lemma 12.16.68 on the chart, with Lemma 12.27.8, parts 4 and 5, and Lemma 12.25.3, part 1. (7) The closedness of the centers is proved in Lemma 12.30.26, part 3, and Theorem 12.30.27 uses Proposition 12.27.12 with one open set. The bad points lie in $U^Q$ but not necessarily in $K$, and step 4 (a) covers $U^Q \setminus K$. (8) The note said that the cleaning steps of different chains commute. This is false when chains merge, and Theorem 12.30.33, part 1, uses rounds instead. (9) Theorem 12.30.33, part 3, states the weights, and its content is the sufficient condition. (10) The finiteness in step 3 of the proof of Lemma 12.30.36 is proved by induction on the degree. (11) That class 3 of Proposition 12.27.27 fails for this $F$ is not new: it is Example 12.27.28 and correction (11) of Section 12.27. The new result is Theorem 12.30.28. (12) Theorem 12.30.28 is a statement about one pair, for all $p \ge 3$, with Remark 12.27.25 for $p = 3$ and $p = 5$. (13) In Example 12.30.34 the region $\{v_t > 0\}$ contains $R_{\deg}$, and is larger.

### Notes and references

Section 12.28 adds a hidden coordinate $s = q$ and embeds the 4-fold as a graph. Here we add several at once, re-embed again over an embedded base, and show by the test polynomial of Example 12.27.28 that the global second re-embedding can fail (H2). The way out is local: in the chart of the β-structure the graph of the second hidden coordinate is a change of the coordinate $\beta$, and the price is a proof that the centers are closed. The cleaning of Theorem 12.30.33 is a form of the Artin-Schreier substitutions that are standard in positive characteristic. The results are results of this project, not in a journal. A referee of this project checked them.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.16.14 and Lemma 12.16.68, part 5.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, star subdivisions, orbits and the charts of regular cones, as in Section 12.25.
- [Har] R. Hartshorne, Algebraic geometry, Graduate Texts in Mathematics 52, Springer (1977). Used: II, Corollary 7.15 (the strict transform of a closed subscheme is the blowup along the restricted center), in Lemma 12.30.9; II, Section 7 (projective bundles), in Lemma 12.30.8 and Theorem 12.30.17.
- [HP19a] H. Hauser and S. Perlega, Cycles of singularities appearing in the resolution problem in positive characteristic, J. Algebraic Geom. 28 (2019), 391-403, arXiv 1802.05010. Cited through Volume 7, Theorem 1.4.3.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 19.3 (a localization of a regular local ring is regular), in Lemma 12.30.7 and Theorems 12.30.10, 12.30.17 and 12.30.27.
- [Moh87] T. T. Moh, Publ. RIMS 23 (1987). Cited through Volume 7, Example 1.4.2.

### Appendix: reproducibility

All computations are exact: Gröbner bases over $\mathbb{F}_p$ and exact rational arithmetic in sympy. No floating point is used. No Lean was run. The programs and the logs belong to the research note and its referee report, and they are not in the repository. The folders on the servers are deleted.

**Part 1: the author.** Scripts in sympy over $\mathbb{F}_p$, $p = 7, 11, 13$: the identities of Lemmas 12.30.2 and 12.30.3, the faces of $F$ and of $r^p + r t^p - t^{p + 1} + x$ with a singular zero on the torus, and the valuations of Example 12.30.21.

**Part 2: the referee.** Scripts in sympy 1.14.0 over $\mathbb{F}_p$, $p = 3, 5, 7, 11, 13$, run with a memory limit and a time limit: the identities, also over $\mathbb{Q}$; the faces of $F$ on a grid of weights; the random points of $R_c$; the first stage; the faces of $h_r$ and (R2) to (R4) on random weights; Examples 12.30.34 and 12.30.38; random tests of Theorem 12.30.33 and of Lemma 12.30.36; and the cycle formula.

**Summary.** The table lists each statement, its proof, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Lemma 12.30.1 | by hand | author and referee (only $\{A, B\}$ is degenerate) |
| Lemma 12.30.2 | by hand | author and referee (characteristic $p$); referee (fails over $\mathbb{Q}$) |
| Lemma 12.30.3 | by hand | author and referee |
| Example 12.30.5 | by hand | referee (common zero of rank 1) |
| Theorems 12.30.10 and 12.30.17 | by hand, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] | referee read the proofs |
| Proposition 12.30.20 and Example 12.30.21 | by hand | author ($p = 7, 11, 13$); referee ($p = 3$ to $13$, 400 random points of $R_c$ for each $p$) |
| Theorem 12.30.27 | by hand, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] | referee read the proof |
| Theorem 12.30.28 | by hand, given Theorem 12.30.27 | author and referee (faces of $h_r$); referee ((R2) to (R4) on 6000 random weights) |
| Theorem 12.30.33 and Example 12.30.34 | by hand | referee (1200 random instances; the cleaning of the test) |
| Lemmas 12.30.36 and 12.30.37 | by hand | referee (75 systems; 16723 cycles) |
| Example 12.30.38 | by hand | referee ($p = 3, 5, 7$) |
| Problem 12.30.40 | open | none |
