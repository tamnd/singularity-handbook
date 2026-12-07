---
title: "The transfer theorem and the Artin-Schreier form of (KD)"
nodes: []
sources: [EP, Sti]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The transfer theorem and the Artin-Schreier form of (KD)

Section 9.125 reduced the leaf R-CP3 to a search for a Krasner direction: an element $a$ of $F$ with a witness $b$ such that $K_0(a, b)$ is dense in $F$, $F$ is finite and separable over it, and $b$ is Krasner approximable over $L_a$. Two questions of that section stay in the way. The first is the converse transfer, item 4 of "What stays open" in Section 9.125, which we call O5: if $v$ is Krasner approximable over a field $B$ and $g' \ne 0$, is $g(v)$ Krasner approximable over $B$? The second is whether a direction depends on the choice of the witness. Both questions are about one element seen through a polynomial relation with another. This section proves one general transfer theorem for such a relation, and then uses it on both questions and on the Artin-Schreier pencils of Section 9.125.

The transfer theorem says this. Let $B$ be complete, and let $P(y, b) = 0$ with both partial derivatives of $P$ nonzero at $(y, b)$. If $y$ lies in the closure of $B(b)$ and $y$ is Krasner approximable over $B$, then so is $b$. The proof is local. Near a smooth point the curve $P = 0$ is the graph of a function with a nonzero derivative, so each good approximant $\alpha$ of $y$ has a unique partner $b_\alpha$ near $b$. The closure hypothesis, through a compactness argument in the Galois group, controls the conjugates of $b_\alpha$. Without the closure hypothesis we get an exact description of the defect, by a stabilizer $T$.

We prove these things.

- Tools (Lemmas 9.130.1 to 9.130.5). The closure of $B^{ac}$ is algebraically closed. A Galois criterion decides when a separable element lies in a closed field. Compactness turns pointwise statements about $G_B$ into uniform ones. A polynomial relation is linear near a smooth point, and it gives each approximant a unique partner root.
- The transfer theorem (Theorem 9.130.6). It contains Lemma 9.119.19 and, for complete $B$, Lemmas 9.101.12 and 9.125.2.
- The structure theorem (Theorem 9.130.7). If only $b$ lies in the closure of $B(y)$, then for large $D$ the group $H^b_D$ is $T\cdot H^y_{D+\theta}$, where $T$ is the stabilizer of $b$. This is the general form of Theorem 9.119.22, parts 4 and 5.
- O5 in the dense case (Corollary 9.130.8, Remarks 9.130.9 and 9.130.10). If $v$ lies in the closure of $B(g(v))$ and $v$ is Krasner approximable over $B$, then so is $g(v)$, for every $p$ and every $g$ with $g' \ne 0$. In the attained case O5 is equivalent to the existence of equivariant captured roots, and it stays open.
- Witnesses and pencils (Proposition 9.130.11, Corollary 9.130.12, Lemma 9.130.13 and Corollary 9.130.14). If $a$ is a direction, then every admissible element is a witness. So the kind of a maximal pencil is well defined.
- Artin-Schreier pencils (Lemmas 9.130.15 and 9.130.16, Propositions 9.130.17, 9.130.19 and 9.130.21, Theorems 9.130.18 and 9.130.20, Remark 9.130.22). For generic data, (KD-AS) of Question 9.125.21 is equivalent to a negative instance of the linear-move case of Question 9.114.24 for a bi-weak pair of a subfield of index $pq$.
- Transfers and pencils (Propositions 9.130.23 to 9.130.25). Every listed transfer statement stays inside one maximal pencil. The only known transfer between pencils, Lemma 9.114.28, moves the element.
- The chart route (Proposition 9.130.26). M on the final charts of one order already gives a Krasner pair.
- The descent chain (Propositions 9.130.27 and 9.130.28, Remark 9.130.29). The genus of $E_n$ over a fixed Artin-Schreier pencil decreases to $0$, and every invariant that sees only the completion, the henselization or the abstract field with its pencil $K_0(t_2)$ is constant.

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No statement of this section decides whether R_bi is empty or whether M holds on R_bi.

### Setting

We keep the setting of Section 9.125. So $k$ is algebraically closed of characteristic $p > 0$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$ and $m \ge 2$, and $\mathbb{M}$ is the big field of Section 9.8, with valuation $\nu$. The valuation is trivial on $k$. For data $(x, t_1, t_2)$ of T5-R we put $F = K_0(t_1, t_2)$, $U = K_0(t_2)$ and $L = L_{t_2}$. For a subfield $A$ of $\mathbb{M}$ we write $\operatorname{clos}(A)$ for its closure in $\mathbb{M}$, so $L_a = \operatorname{clos}(K_0(a))$. A *closed field* is a subfield of $\mathbb{M}$ that is closed in $\mathbb{M}$. It is complete. We use $S_{L_a} = \hat F \cap L_a^{sep}$, $\operatorname{cl}(\cdot)$ and $\tau$ of Definition 9.8.1, and the relative algebraic closure $A_F(u)$ of Section 9.125.

The closure of a pencil. For $c \in \mathbb{M}$ let $C_{L_c}$ be the closure of $L_c^{ac}$. Then $C_{L_c} = \operatorname{cl}(c)$. Indeed $\operatorname{cl}(c)$ is closed and algebraically closed (Lemma 9.8.2, part 1) and contains $L_c$, so it contains $C_{L_c}$. Conversely $L_c^{ac}$ contains $K_0(c)^{ac}$.

The Galois setting. Let $B$ be a complete subfield of $\mathbb{M}$. As in Part A of Section 9.105, $C_B$ is the closure of $B^{ac}$, $G_B = \operatorname{Aut}(B^{ac}/B)$, which we identify with $\operatorname{Gal}(B^{sep}/B)$, and $\hat\sigma$ is the unique isometric extension of $\sigma \in G_B$ to $C_B$. It is continuous, and $\widehat{\sigma\eta} = \hat\sigma\hat\eta$. The group $G_B$ is profinite, so it is compact. For $y \in C_B$ we put
$$d_y(\sigma) = \nu(\hat\sigma y - y), \qquad H^y_D = \{\sigma \in G_B : d_y(\sigma) \ge D\}, \qquad H^y_\infty = \{\sigma \in G_B : \hat\sigma y = y\},$$
and we let $M^y_D$ be the fixed field of $H^y_D$ in $B^{sep}$. These are $d$, $H_D$ and $M_D$ of Section 9.105 for $t = y$.

Captured roots. For $\alpha$ separable algebraic over $B$, $\kappa_B(\alpha)$ is the conjugate distance of Section 9.125. A *captured root* of $y$ over $B$ of depth $\gamma$ is an element $\alpha$, separable algebraic over $B$, with $\nu(y - \alpha) = \gamma > \kappa_B(\alpha)$. So $y$ is Krasner approximable over $B$ if and only if it has captured roots of unbounded depth. Otherwise $y$ is weak over $B$. By Lemma 9.105.2, part 3, if $\alpha$ is a captured root of $y$ of depth $\gamma$, then $M^y_\gamma = B(\alpha)$, so $H^y_\gamma = \operatorname{Gal}(B^{sep}/B(\alpha))$.

Directions and pencils. Krasner directions and witnesses are those of Definition 9.125.10. We call $b \in F$ *admissible* for $a \in F$ if the first two conditions of that definition hold: $K_0(a, b)$ is dense in $F$, and $F/K_0(a, b)$ is finite and separable. A *maximal pencil* of $F$ is a field $K_0(c)$ with $c \in F$ transcendental over $K_0$ and $K_0(c)$ algebraically closed in $F$. By Lemma 9.113.26 each $A_F(u)$ is a maximal pencil.

Two open items of Section 9.125. We write O2 for the converse of Theorem 9.125.11 (item 3 of "What stays open" in Section 9.125). It is not the class (O2). We write O5 for the converse transfer (item 4 there).

Polynomials. For $P \in B[X, Y]$ we write $P_X$ and $P_Y$ for its partial derivatives. When a point $(y, b)$ is fixed, $P_X$ and $P_Y$ also denote their values at $(y, b)$.

### Part A. Tools

The first two lemmas let us work inside $C_B$ with Galois theory. The next three make the relation $P(y, b) = 0$ quantitative.

**Lemma 9.130.1 ($C_B$ is algebraically closed).** For every subfield $B$ of $\mathbb{M}$, the closure $C_B$ of $B^{ac}$ in $\mathbb{M}$ is algebraically closed.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* $C_B$ is a field, as the closure of a field. Let $f = X^n + c_{n-1}X^{n-1} + \dots + c_0$ with $n \ge 1$ and $c_i \in C_B$, and let $z \in \mathbb{M}$ be a root of $f$. Choose monic $f_k$ of degree $n$ over $B^{ac}$ whose coefficients tend to those of $f$. Then $f_k(z) = f_k(z) - f(z)$ is a sum of terms $(c_{i,k} - c_i)z^i$, so $\nu(f_k(z)) \to \infty$. Write $f_k = \prod_i(X - r_{k,i})$ with $r_{k,i} \in B^{ac}$. Some $i$ has $\nu(z - r_{k,i}) \ge \nu(f_k(z))/n$. So $z$ is a limit of elements of $B^{ac}$, and $z \in C_B$. $\square$

**Lemma 9.130.2 (the Galois density criterion).** Let $B$ be complete, and let $N$ be a closed field with $B \subseteq N \subseteq C_B$. Let $z \in C_B$ be separable algebraic over $N$. Then $z \in N$ if and only if every $\sigma \in G_B$ such that $\hat\sigma$ fixes $N$ pointwise also fixes $z$. If $N = \operatorname{clos}(B(b))$ with $b \in C_B$, these $\sigma$ are exactly those with $\hat\sigma b = b$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* "Only if" is clear. For "if", note first that $C_N = C_B$. Indeed $N \subseteq C_B$, and $C_B$ is algebraically closed (Lemma 9.130.1), so $N^{ac} \subseteq C_B$ and $C_N \subseteq C_B$. Also $B^{ac} \subseteq N^{ac}$, so $C_B \subseteq C_N$.

Let $z \notin N$. Then $N(z)/N$ is finite, separable and nontrivial, so some $\psi \in G_N$ moves $z$. The field $N$ is complete, so the Galois setting holds over $N$, and $\psi$ has an isometric extension $\hat\psi$ to $C_N = C_B$ that fixes $N$. It fixes $B$, so it maps $B^{ac}$ onto itself. Let $\sigma \in G_B$ be the restriction of $\hat\psi$ to $B^{ac}$. The maps $\hat\sigma$ and $\hat\psi$ are continuous and agree on the dense subfield $B^{ac}$ of $C_B$, so $\hat\sigma = \hat\psi$, as in the proof of Lemma 9.105.5. So $\hat\sigma$ fixes $N$ and moves $z$.

For the last claim: $\hat\sigma$ is a continuous field automorphism that fixes $B$. So it fixes $\operatorname{clos}(B(b))$ pointwise if and only if it fixes $b$. $\square$

**Lemma 9.130.3 (continuity and compactness).** Let $B$ be complete, and let $y \in C_B$.

1. The map $\sigma \mapsto \hat\sigma y$ is continuous on $G_B$. Each $H^y_D$ is open and closed, $H^y_\infty$ is closed, and for $z \in \mathbb{M}$ and real $R$ the set $\{\sigma \in G_B : \nu(\hat\sigma y - z) \le R\}$ is closed.
2. Let $b \in C_B$ with $y \in \operatorname{clos}(B(b))$. For every real $R$ there is $D_0$ such that $d_b(\sigma) \ge D_0$ implies $d_y(\sigma) > R$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) $H^y_D$ is an open subgroup (Lemma 9.105.2, part 1). If $\sigma' = \sigma\eta$ with $\eta \in H^y_D$, then $\hat\sigma'y - \hat\sigma y = \hat\sigma(\hat\eta y - y)$ has value $d_y(\eta) \ge D$, since $\hat\sigma$ is an isometry. This is continuity. An open subgroup is closed, since its complement is a union of cosets. $H^y_\infty$ is the intersection of the $H^y_D$. The set $\{z' : \nu(z' - z) \le R\}$ is closed in $\mathbb{M}$, and its preimage under a continuous map is closed.

(2) Suppose that no such $D_0$ exists. Then the sets $Z_D = \{\sigma \in H^b_D : d_y(\sigma) \le R\}$ are nonempty for all $D$. They are closed by part 1, and they decrease as $D$ grows. $G_B$ is compact, so some $\sigma$ lies in all of them. Then $\hat\sigma b = b$ and $\hat\sigma y \ne y$. But $\hat\sigma$ fixes $\operatorname{clos}(B(b))$ pointwise (Lemma 9.130.2), and $y$ lies there. This is a contradiction. $\square$

**Lemma 9.130.4 (linearization).** Let $B$ be a subfield of $\mathbb{M}$, let $P \in B[X, Y]$, and let $y, b \in \mathbb{M}$ with $P(y, b) = 0$, $P_X(y, b) \ne 0$ and $P_Y(y, b) \ne 0$. Put
$$\theta = \nu(P_Y(y, b)) - \nu(P_X(y, b)).$$
There is a real $\delta_0$ with this property: whenever $U, V \in \mathbb{M}$ satisfy $P(y + U, b + V) = 0$ and $\min(\nu(U), \nu(V)) > \delta_0$, we have $\nu(U) = \nu(V) + \theta$. In particular $U = 0$ if and only if $V = 0$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Taylor expansion at $(y, b)$ gives $P(y + U, b + V) = \sum_{i,j}c_{ij}U^iV^j$, where the $c_{ij}$ are the Hasse derivatives of $P$ at $(y, b)$. So $c_{00} = 0$, $c_{10} = P_X$ and $c_{01} = P_Y$. Only finitely many $c_{ij}$ are nonzero. Choose $C \ge 0$ with $\nu(c_{ij}) \ge -C$ for all nonzero $c_{ij}$, and put $\delta_0 = C + \max(0, \nu(P_X), \nu(P_Y))$.

Let $(U, V) \ne (0, 0)$, and let $\mu = \min(\nu(U), \nu(V)) > \delta_0$. Then $\mu > 0$, so each term with $i + j \ge 2$ has value at least $-C + 2\mu$. If $\nu(V) = \mu$, then $\nu(P_YV) = \nu(P_Y) + \mu < -C + 2\mu$, since $\mu > C + \nu(P_Y)$. If $\nu(U) = \mu$, then in the same way $\nu(P_XU) < -C + 2\mu$. Now $P_XU + P_YV$ equals minus the sum of the higher terms, so it has value at least $-C + 2\mu$. If the two linear terms had different values, their sum would have the smaller value, which is below $-C + 2\mu$. So they have the same value, and this value is finite. Hence $\nu(P_X) + \nu(U) = \nu(P_Y) + \nu(V)$, which is the claim. $\square$

**Lemma 9.130.5 (the partner root).** Keep the setting of Lemma 9.130.4, with $C$ as in its proof. Put
$$R_0 = \max(0, C + \nu(P_Y)), \qquad \gamma_0 = \max(0, C + \nu(P_X), C + \nu(P_Y), R_0 + \theta).$$
Let $\alpha \in \mathbb{M}$ with $\gamma = \nu(y - \alpha)$ finite and $\gamma > \gamma_0$. Then the polynomial $P(\alpha, Z)$ has exactly one root $b_\alpha$ with $\nu(b - b_\alpha) > R_0$. This root is simple, and $\nu(b - b_\alpha) = \gamma - \theta$. Every other root $b'$ has $\nu(b_\alpha - b') = \nu(b - b') \le R_0$. If $\alpha$ is separable algebraic over $B$, so is $b_\alpha$. The same holds with the roles of $(X, y)$ and $(Y, b)$ exchanged, with $-\theta$ in place of $\theta$.

We call $b_\alpha$ the *partner* of $\alpha$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Put $\varepsilon = \alpha - y$, so $\nu(\varepsilon) = \gamma$, and write $Q(Z) = P(\alpha, b + Z) = \sum_ja_jZ^j$ with $a_j = \sum_ic_{ij}\varepsilon^i$. Since $\gamma > 0$, $\gamma > C + \nu(P_X)$ and $\gamma > C + \nu(P_Y)$, we get:

- $\nu(a_0) = \nu(P_X) + \gamma$, since $a_0 = P_X\varepsilon + \sum_{i \ge 2}c_{i0}\varepsilon^i$ and the sum has value at least $-C + 2\gamma$;
- $\nu(a_1) = \nu(P_Y)$, since the other terms of $a_1$ have value at least $-C + \gamma$;
- $\nu(a_j) \ge -C$ for $j \ge 2$.

Put $\lambda = \gamma - \theta$. Then $\lambda > R_0$. The line through $(0, \nu(a_0))$ and $(1, \nu(a_1))$ has slope $\nu(a_1) - \nu(a_0) = -\lambda$. At $j \ge 2$ it has height $\nu(P_Y) - (j - 1)\lambda$. Since $(j - 1)\lambda \ge \lambda > R_0 \ge C + \nu(P_Y)$, this height is below $-C \le \nu(a_j)$. So every point $(j, \nu(a_j))$ with $j \ge 2$ lies strictly above the line. The Newton polygon of $Q$ therefore begins with a segment from $0$ to $1$ of slope $-\lambda$, and no other segment has this slope. So $Q$ has exactly one root of value $\lambda$, and it is simple.

Let $Z$ be any root of $Q$ with $\nu(Z) = \lambda' > R_0$. For $j \ge 2$, $\nu(a_jZ^j) \ge -C + j\lambda' > \nu(P_Y) + \lambda' = \nu(a_1Z)$, since $(j - 1)\lambda' > C + \nu(P_Y)$. The terms of $Q(Z) = 0$ must cancel, so $\nu(a_0) = \nu(a_1Z)$, that is $\lambda' = \lambda$. So $b_\alpha = b + Z$ for the unique root $Z$ of value $\lambda$, and every other root $b'$ has $\nu(b - b') \le R_0 < \nu(b - b_\alpha)$, which gives $\nu(b_\alpha - b') = \nu(b - b')$.

The root $b_\alpha$ is simple, and $P(\alpha, Z)$ lies in $B(\alpha)[Z]$. So $b_\alpha$ is separable over $B(\alpha)$, and over $B$ if $\alpha$ is. The exchanged statement has the same proof. $\square$

### Part B. The transfer theorem

**Theorem 9.130.6 (transfer along a closed relation).** Let $B$ be a complete subfield of $\mathbb{M}$, let $y, b \in \mathbb{M}$ be transcendental over $B$, and let $P \in B[X, Y]$ satisfy $P(y, b) = 0$, $P_X(y, b) \ne 0$ and $P_Y(y, b) \ne 0$. Assume that $y \in \operatorname{clos}(B(b))$. If $y$ is Krasner approximable over $B$, then $b$ is Krasner approximable over $B$. More precisely, for each captured root $\alpha$ of $y$ of large depth $\gamma$, the partner $b_\alpha$ is a captured root of $b$ of depth $\gamma - \theta$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: the list of special cases after the theorem says that Lemma 9.125.2 and Lemma 9.101.12 are special cases only for complete $B$, and it obtains Theorem 9.119.22, part 3, through Theorem 9.125.7, part 2, and Corollary 9.125.8, part 2. The report checks that each hypothesis is used.

This statement is not in Lean.

*Proof.* Step 1 (both elements lie in $C_B$). The captured roots of $y$ lie in $B^{sep}$, and they tend to $y$. So $y \in C_B$. Since $P_Y(y, b) \ne 0$, $P(y, Y)$ is a nonzero polynomial over $B(y) \subseteq C_B$, and $b$ is a root of it. By Lemma 9.130.1, $b \in C_B$. So the Galois setting applies to $y$ and to $b$.

Step 2 (an inclusion of groups). Let $\delta_0$ be as in Lemma 9.130.4, and take $D_0$ from Lemma 9.130.3, part 2, with $R = \delta_0$. Put $D_1 = \max(D_0, \delta_0 + 1)$. Let $D \ge D_1$ and $\sigma \in H^b_D$. Then $d_y(\sigma) > \delta_0$ and $d_b(\sigma) \ge D > \delta_0$. The map $\hat\sigma$ fixes the coefficients of $P$, so $P(\hat\sigma y, \hat\sigma b) = 0$. Lemma 9.130.4 with $U = \hat\sigma y - y$ and $V = \hat\sigma b - b$ gives $d_y(\sigma) = d_b(\sigma) + \theta \ge D + \theta$. So
$$H^b_D \subseteq H^y_{D+\theta} \qquad \text{for } D \ge D_1.$$

Step 3 (the partner of a captured root). Let $\alpha$ be a captured root of $y$ of depth $\gamma > \max(\gamma_0, D_1 + \theta)$, and let $b_\alpha$ be its partner (Lemma 9.130.5). It is separable over $B$, and $\nu(b - b_\alpha) = \gamma' = \gamma - \theta$, with $\gamma' > D_1$ and $\gamma' > R_0$. Let $\sigma \in G_B$ with $\sigma b_\alpha \ne b_\alpha$, and suppose that $\nu(\sigma b_\alpha - b_\alpha) \ge \gamma'$. Then
$$\hat\sigma b - b = \hat\sigma(b - b_\alpha) + (\sigma b_\alpha - b_\alpha) + (b_\alpha - b)$$
has value at least $\gamma'$, so $\sigma \in H^b_{\gamma'}$. By Step 2, $\sigma \in H^y_{\gamma' + \theta} = H^y_\gamma = \operatorname{Gal}(B^{sep}/B(\alpha))$, so $\sigma\alpha = \alpha$. Then $\sigma b_\alpha$ is a root of $P(\alpha, Z)$ other than $b_\alpha$, so $\nu(\sigma b_\alpha - b_\alpha) \le R_0 < \gamma'$ by Lemma 9.130.5. This is a contradiction. So $\kappa_B(b_\alpha) < \gamma' = \nu(b - b_\alpha)$, and $b_\alpha$ is a captured root of $b$ of depth $\gamma - \theta$. Since $\gamma$ is unbounded, $b$ is Krasner approximable over $B$. $\square$

The theorem contains these earlier statements.

- Lemma 9.125.2, for complete $B$. Take $g = P_0/Q$ with $P_0$ and $Q$ coprime, $y = g(v)$, $b = v$ and $P = XQ(Y) - P_0(Y)$. Then $P_X = Q(v) \ne 0$, $P_Y = -g'(v)Q(v) \ne 0$, and $y \in B(b)$. Lemma 9.125.2 holds for every subfield $B$, so here we recover it only for complete $B$. Every use of it in this handbook has a complete base.
- Lemma 9.101.12, for complete $B$. Both directions are cases of the theorem, since $g(t) \in B(t)$ and $t \in B(g(t))$ for a Möbius map $g$. The lemma itself holds for every subfield $B$.
- Lemma 9.119.19, parts 1 and 2. Take $B = K = L_u$, $y = t_2$, $b = t_1$ and $P = cX + h(Y) - u$. Then $P_X = c$, $P_Y = h'(t_1) = e_0$, and $t_2 = (u - h(t_1))/c \in K(t_1)$. This is part 1. For $r = 0$, also $t_1 \in K(t_2)$, and the theorem with the roles exchanged gives part 2.
- Theorem 9.119.22, part 3, through Remark 9.130.10 below.
- Lemma 9.114.17 and the Krasner part of Proposition 9.114.22, through Proposition 9.130.11 below.

The hypothesis $y \in \operatorname{clos}(B(b))$ is used only in Step 2. The next theorem shows what happens without it.

**Theorem 9.130.7 (the structure without the closure hypothesis).** Let $B$, $P$, $y$ and $b$ be as in Theorem 9.130.6, with $y, b \in C_B$, but replace the hypothesis $y \in \operatorname{clos}(B(b))$ by $b \in \operatorname{clos}(B(y))$. Put $N = \operatorname{clos}(B(b))$ and $T = H^b_\infty = \{\sigma \in G_B : \hat\sigma b = b\}$, a closed subgroup. Let $\theta$ be as in Lemma 9.130.4.

1. $y \in N$ if and only if $T \subseteq H^y_\infty$.
2. There is $D_1$ such that $H^b_D = T\cdot H^y_{D+\theta}$ for every $D \ge D_1$.
3. For $D \ge D_1$, $M^b_D = M^y_{D+\theta} \cap N$.
4. $b$ is Krasner approximable over $B$ if and only if, for arbitrarily large $\gamma$, $y$ has a captured root $\alpha$ over $B$ of depth $\gamma$ whose partner $b_\alpha$ lies in $N$, that is, is fixed by $T$.
5. If $y \in N$, then $y$ is Krasner approximable over $B$ if and only if $b$ is.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found parts 1 to 4 correct, with its repair of part 5, which we apply: part 5 is proved by Theorem 9.130.6 in both directions. Corollary 9.105.3, part 1, does not give it, since $y$ and $b$ are different elements.

This statement is not in Lean.

*Proof.* (1) $P(X, b)$ is a nonzero polynomial over $B(b) \subseteq N$, since $P_X(y, b) \ne 0$, and $y$ is a simple root of it. So $y$ is separable algebraic over $N$. Lemma 9.130.2 with $z = y$ gives the claim.

(2), the inclusion $\supseteq$. Lemma 9.130.3, part 2, with the roles of $y$ and $b$ exchanged, and Lemma 9.130.4 give $D_2$ with $H^y_{D+\theta} \subseteq H^b_D$ for $D \ge D_2$. This is Step 2 of Theorem 9.130.6 with the roles exchanged. Let $\psi \in T$ and $\eta \in H^y_{D+\theta}$. Since $\hat\psi b = b$, we get $\hat\psi\hat\eta b - b = \hat\psi(\hat\eta b - b)$, so $d_b(\psi\eta) = d_b(\eta) \ge D$.

(2), the inclusion $\subseteq$. The set $Y_N = \{\hat\psi y : \psi \in T\}$ is finite, since each $\hat\psi y$ is a root of the nonzero polynomial $P(X, b)$. We claim: for each real $R$ there is $D_3$ such that $d_b(\sigma) \ge D_3$ implies $\nu(\hat\sigma y - y') > R$ for some $y' \in Y_N$. Otherwise the sets $\{\sigma \in H^b_D : \nu(\hat\sigma y - y') \le R \text{ for all } y' \in Y_N\}$ are closed (Lemma 9.130.3, part 1), nonempty, and decreasing in $D$. Compactness gives $\sigma$ in all of them. Then $\sigma \in T$, so $\hat\sigma y \in Y_N$, and $\hat\sigma y$ is at distance at most $R$ from itself. This is absurd. Now take $R = \delta_0$, let $D \ge \max(D_3, \delta_0 + 1)$ and $\sigma \in H^b_D$, and choose $\psi \in T$ with $\nu(\hat\sigma y - \hat\psi y) > \delta_0$. Put $\eta = \psi^{-1}\sigma$. Then $\hat\eta y - y = \hat\psi^{-1}(\hat\sigma y - \hat\psi y)$ has value above $\delta_0$, and $\hat\eta b - b = \hat\psi^{-1}(\hat\sigma b - b)$ has value $d_b(\sigma) \ge D > \delta_0$. Lemma 9.130.4 gives $d_y(\eta) = d_b(\eta) + \theta \ge D + \theta$. So $\sigma = \psi\eta \in T\cdot H^y_{D+\theta}$. Take $D_1 = \max(D_2, D_3, \delta_0 + 1)$.

(3) The group $H^b_D$ contains $T$ and $H^y_{D+\theta}$, and it is the set of products. So its fixed field in $B^{sep}$ is $(B^{sep})^T \cap M^y_{D+\theta}$. We show $(B^{sep})^T = B^{sep} \cap N$. The group $T$ fixes $N$. Conversely, an element of $B^{sep}$ that is not in $N$ is separable algebraic over $N$, and Lemma 9.130.2 gives an element of $T$ that moves it.

(4), "if". Let $\alpha$ be a captured root of $y$ of depth $\gamma$, with $\gamma > \max(\gamma_0, D_1 + \theta)$ and $b_\alpha \in N$. Put $\gamma' = \gamma - \theta$. Each $\eta \in H^y_\gamma$ fixes $\alpha$, and $\eta \in H^b_{\gamma'}$ by part 2. So $\eta b_\alpha$ is a root of $P(\alpha, Z)$, and $\nu(\eta b_\alpha - b_\alpha) \ge \gamma' > R_0$, since $\eta b_\alpha - b_\alpha = \hat\eta(b_\alpha - b) + (\hat\eta b - b) + (b - b_\alpha)$. By Lemma 9.130.5, $\eta b_\alpha = b_\alpha$. Each $\psi \in T$ fixes $b_\alpha$, since $b_\alpha \in N$. Now let $\sigma \in G_B$ with $\nu(\sigma b_\alpha - b_\alpha) \ge \gamma'$. As in Step 3 of Theorem 9.130.6, $d_b(\sigma) \ge \gamma'$, so $\sigma \in H^b_{\gamma'} = T\cdot H^y_\gamma$, and $\sigma$ fixes $b_\alpha$. So $\kappa_B(b_\alpha) < \gamma'$, and $b_\alpha$ is a captured root of $b$ of depth $\gamma'$.

(4), "only if". Let $\beta$ be a captured root of $b$ of large depth $\gamma'$. The exchanged form of Lemma 9.130.5 gives the root $\alpha_\beta$ of $P(X, \beta)$ with $\nu(y - \alpha_\beta) = \gamma' + \theta = \gamma$. Step 3 of Theorem 9.130.6 with the roles of $y$ and $b$ exchanged needs only $b \in \operatorname{clos}(B(y))$, which holds. It shows that $\alpha_\beta$ is a captured root of $y$ of depth $\gamma$. Now $\beta$ is a root of $P(\alpha_\beta, Z)$ with $\nu(b - \beta) = \gamma - \theta > R_0$, so $\beta = b_{\alpha_\beta}$ by the uniqueness in Lemma 9.130.5. Finally $\beta \in M^b_{\gamma'}$ (Lemma 9.105.2, part 3) and $T \subseteq H^b_{\gamma'}$, so $T$ fixes $\beta$, and $\beta \in N$ by part 3.

(5) Let $y \in N = \operatorname{clos}(B(b))$. Theorem 9.130.6 shows that $b$ is Krasner approximable if $y$ is. By hypothesis $b \in \operatorname{clos}(B(y))$, so Theorem 9.130.6 with the roles of $y$ and $b$ exchanged shows that $y$ is Krasner approximable if $b$ is. $\square$

**Corollary 9.130.8 (O5 in the dense case, and the equivariant criterion).** Let $B$ be complete, let $v \in C_B$ be transcendental over $B$, let $g = P_0/Q \in B(X)$ with $P_0$ and $Q$ coprime and $g' \ne 0$, and put $w = g(v)$. Put $N = \operatorname{clos}(B(w))$ and $T = \{\sigma \in G_B : \hat\sigma w = w\}$.

1. $v \in N$ if and only if no $\sigma \in G_B$ has $\hat\sigma w = w$ and $\hat\sigma v \ne v$.
2. If $v \in N$ and $v$ is Krasner approximable over $B$, then $w$ is Krasner approximable over $B$.
3. In general, $w$ is Krasner approximable over $B$ if and only if, for arbitrarily large $\gamma$, $v$ has a captured root $\alpha$ over $B$ of depth $\gamma$ with $g(\tau\alpha) = g(\alpha)$ for every $\tau \in T$.
4. Let $g$ be an additive polynomial with kernel $V$. Then for large $\gamma$ the condition in part 3 reads: $\tau\alpha - \alpha = \hat\tau v - v$ for every $\tau \in T$.

Part 2 is O5 in the dense case, for every $p$ and every $g$ with $g' \ne 0$. It settles item 4 of "What stays open" in Section 9.125 in the dense case, in particular for additive $h$ of degree $p^r$ and for the non-Möbius $\beta$ of (KD-AS). It also settles the last sentence of Question 9.125.21 in the dense case: there the question can be moved onto $w = \beta(t_2)$ (Theorem 9.130.18, part 3).

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. The report adds that in part 4 the elements $\tau \in T$ with $\hat\tau v = v$ impose nothing, as we note in the proof.

This statement is not in Lean.

*Proof.* Take $y = v$, $b = w$ and $P = YQ(X) - P_0(X)$. Then $P(v, w) = 0$, and $P_Y(v, w) = Q(v) \ne 0$, since $v$ is transcendental over $B$. From $g'Q^2 = P_0'Q - P_0Q'$ we get $P_X(v, w) = wQ'(v) - P_0'(v) = -g'(v)Q(v) \ne 0$. The element $w$ is transcendental over $B$, since otherwise $v$ would be a root of the nonzero polynomial $P_0(X) - wQ(X)$ over $B^{ac}$. Also $w \in B(v)$, so $w \in \operatorname{clos}(B(v))$ and $w \in C_B$. So Theorem 9.130.7 applies.

(1) This is Theorem 9.130.7, part 1. (2) This is Theorem 9.130.6. (3) This is Theorem 9.130.7, part 4. For $\alpha$ near $v$, $Q(\alpha) \ne 0$, and $P(\alpha, Z) = ZQ(\alpha) - P_0(\alpha)$ has the single root $g(\alpha)$. So $b_\alpha = g(\alpha)$, and $\tau(g(\alpha)) = g(\tau\alpha)$ for $\tau \in G_B$.

(4) Let $\tau \in T$. Then $g(\hat\tau v) = \hat\tau w = w = g(v)$, so $\hat\tau v - v \in V$. The condition $g(\tau\alpha) = g(\alpha)$ says $\tau\alpha - \alpha \in V$. Also
$$(\tau\alpha - \alpha) - (\hat\tau v - v) = \hat\tau(\alpha - v) - (\alpha - v)$$
has value at least $\gamma$. Let $\gamma$ exceed the value of every nonzero element of $V$. Then two elements of $V$ at distance at least $\gamma$ are equal. So $\tau\alpha - \alpha \in V$ holds if and only if $\tau\alpha - \alpha = \hat\tau v - v$. If $\hat\tau v = v$, then $\tau \in H^v_\infty \subseteq H^v_\gamma = \operatorname{Gal}(B^{sep}/B(\alpha))$, so $\tau\alpha = \alpha$ holds automatically. $\square$

**Remark 9.130.9 (what remains of O5).** O5 holds in the dense case $v \in \operatorname{clos}(B(g(v)))$ (Corollary 9.130.8, part 2). In the attained case, where some $\sigma \in G_B$ fixes $g(v)$ and moves $v$, O5 is equivalent to the existence of $T$-equivariant captured roots of unbounded depth (parts 3 and 4). At each level $\gamma$ only finitely many cosets of $T \cap H^v_\gamma$ in $T$ matter, since $H^v_\gamma$ is open. Whether such roots exist in the attained case is open for every $g$. At $p = 2$ with $g$ quadratic this is the open condition of Theorem 9.119.22, part 5.

Status: a remark of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

**Remark 9.130.10 (the cases of Section 9.119).** Take the Setting of Part E of Section 9.119: $p = 2$, $\delta(F) = 2$, $h = eX^2 + fX$ with $e, f \in K_0^\times$, $\rho = f/e$, $u = ct_2 + h(t_1)$, $K = L_u$ and $\kappa_0 = \nu(f) - \nu(c)$. Put $B = K$, $y = t_1$, $b = t_2$ and $P = cY + h(X) - u$. Then $P_X = h'(t_1) = f$, $P_Y = c$, and $\theta = \nu(c) - \nu(f) = -\kappa_0$. Both $t_1$ and $t_2$ lie in $C_K$ and are transcendental over $K$ (Corollary 9.114.20 and Lemma 9.107.6), and $t_2 \in K(t_1)$. So Theorem 9.130.7 applies.

1. The closure of $K(t_2)$ is the closure $M_h$ of $L(u)$, which is $\hat E_h$ for $E_h = K_0(t_2, u)$ (Theorem 9.125.7, part 1). By Theorem 9.125.7, part 2, and Corollary 9.125.8, part 2, $t_1 \in M_h$ if and only if $\rho \notin \varphi(G_L)$. By Theorem 9.119.22, parts 2 and 4, this holds if and only if $r(\rho) < \infty$. The two cases of Theorem 9.119.22, part 2, exclude each other: if $\varphi_1(\tau) = \rho$, then $\nu(\varphi_1(\tau) + \rho) = \infty$, so $r(\rho) = \infty$. So in the case $r(\rho) < \infty$, Theorem 9.130.6 gives "$t_1$ Krasner approximable over $K$ implies $t_2$ Krasner approximable over $K$". This is the new direction of Theorem 9.119.22, part 3.
2. In the attained case, $\hat\sigma t_2 - t_2 = -h(\varphi_1(\sigma))/c$, so $T = \{\sigma \in G_K : h(\varphi_1(\sigma)) = 0\} = H^1_\infty \sqcup \tau H^1_\infty$, where $\varphi_1(\tau) = \rho$. The partner of $\alpha$ is $(u - h(\alpha))/c$, and it is fixed by $T$ if and only if $h(\tau\alpha) = h(\alpha)$, that is $\tau\alpha \in \{\alpha, \alpha + \rho\}$. The case $\tau\alpha = \alpha$ is excluded, as in the proof of Theorem 9.119.22, part 5. So Theorem 9.130.7, part 4, is part 5 there.
3. Theorem 9.130.7, part 3, gives $M^2_D = M^1_{D'} \cap M_h$ with $D' = D - \kappa_0$. With part 2 above, this is the formula $M^2_D = (M^1_{D'})^\tau$ of Theorem 9.119.22, part 4.
4. Theorem 9.130.6 adds every $p$, every additive $h$ of any degree $p^r$ and every polynomial relation $P$. In particular, let $h = \sum_je_jX^{p^j}$ be additive with $e_0 \ne 0$, at any $p$, let $\delta(F) = 2$ and $u = ct_2 + h(t_1)$. If $K_0(t_2, u)$ is dense in $F$, then $t_1 \in \hat F$, and $\hat F$ is the closure of $K_0(t_2, u) \subseteq K(t_2)$. So Theorem 9.130.6 with $P_X = e_0$ and $P_Y = c$ reverses Lemma 9.119.19, part 1.

Status: a remark of this project from the cp3aa research notes, checked by the referee report on them, with its repair, which we apply: item 1 cites Theorem 9.125.7, part 2, and Corollary 9.125.8, part 2, which hold in every kind and need no design, and not Remark 9.119.25, which is stated in the design setting of Proposition 9.119.24.

This statement is not in Lean.

### Part C. Witnesses and pencils

A direction $a$ needs one witness. The transfer theorem shows that the choice of the witness does not matter.

**Proposition 9.130.11 (witness independence).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$, let $a \in F \setminus K_0$, and let $b$ and $b'$ be admissible for $a$. Then $b$ is Krasner approximable over $L_a$ if and only if $b'$ is. So, if $a$ is a Krasner direction, every element admissible for $a$ is a witness for $a$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Step 1. $E = K_0(a, b)$ has finite index in $F$, so it has transcendence degree $2$ over $K_0$, and $a$ and $b$ are algebraically independent. By Lemma 9.125.4, part 3, $(x, b, a)$ are data of T5-R for $E$ with $\delta(E) = 2$. Lemma 9.107.6 for $E$ makes $b$ transcendental over $L_a$. The same holds for $b'$.

Step 2. The kernel of $K_0(a)[X, Y] \to F$, $(X, Y) \mapsto (b, b')$, is a prime ideal. The image has transcendence degree $1$ over $K_0(a)$, so the prime has height $1$. In the unique factorization domain $K_0(a)[X, Y]$ it is principal, generated by an irreducible $P$.

Step 3. $P$ has positive degree in $X$, since $b'$ is transcendental over $K_0(a)$. By Gauss's lemma, $P(X, b')$ is irreducible over $K_0(a, b')$. It has the root $b$, so it is the minimal polynomial of $b$ up to a unit.

Step 4. $F/K_0(a, b')$ is separable, so $b$ is separable over $K_0(a, b')$, and $P_X(b, b') \ne 0$. In the same way $P_Y(b, b') \ne 0$.

Step 5. $b \in F \subseteq \hat F = \operatorname{clos}(K_0(a, b')) \subseteq \operatorname{clos}(L_a(b'))$.

Step 6. Theorem 9.130.6 with $B = L_a$, with $b$ in the role of $y$ and $b'$ in the role of $b$, shows that $b'$ is Krasner approximable if $b$ is. The situation is symmetric, which gives the converse. $\square$

**Corollary 9.130.12 (consequences of witness independence).**

1. Lemma 9.114.17 and the Krasner part of Proposition 9.114.22 are the cases of Proposition 9.130.11 with $K_0(a, b) = K_0(a, b') = F$.
2. (The pencil obstruction for one element.) If some element admissible for $a$ is weak over $L_a$, then $a$ is not a Krasner direction. This holds whether or not $F$ is rational over $K_0(a)$.
3. Let $K_0(c)$ be a maximal pencil of $F$. Its *kind* is K if $c$ is a Krasner direction, and W otherwise. The kind does not depend on the generator $c$. Some element of $K_0(c) \setminus K_0$ is a direction only if $c$ is one. By Proposition 9.130.11, the kind is decided by any single element admissible for $c$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. Part 2 extends Theorem 9.125.16, which needs a generating pair.

This statement is not in Lean.

*Proof.* (1) In Lemma 9.114.17, $K_0(u) = K_0(u')$, so $L_u = L_{u'}$, and $v$ and $v'$ are both admissible for $u$. In Proposition 9.114.22, a move $(a, b')$ of $(a, b)$ keeps $K_0(a)$, and $F = K_0(a, b) = K_0(a, b')$. The rest of the kind, which separates WD from N, depends only on the base $L_a$ and on $\hat F$ (Definition 9.107.7), and these are the same for both pairs. (2) This is the contrapositive of Proposition 9.130.11. (3) If $K_0(c) = K_0(c')$, then $c' \in K_0(c) \setminus K_0$ and $c \in K_0(c') \setminus K_0$, and Lemma 9.125.14 applies in both directions. The same lemma gives the second sentence. $\square$

The next lemma moves a direction down inside a pencil. It needs the hypothesis $a \in K_0(c)$: Exercise 2 shows that $L_a(c)$ can be larger than $L_c$ without it.

**Lemma 9.130.13 (pencil descent).** Let $a \in F \setminus K_0$, and let $c \in F$ with $a \in K_0(c)$ and $c$ separable algebraic over $K_0(a)$. Then $L_c = L_a(c)$. Let $y \in \mathbb{M}$ be transcendental over $L_a$ with $c \in \operatorname{clos}(L_a(y))$. Then $y$ is Krasner approximable over $L_a$ if and only if $y$ is Krasner approximable over $L_c$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, with its repair, which we apply: the hypothesis $a \in K_0(c)$ is added. Without it the first step fails (Exercise 2).

This statement is not in Lean.

*Proof.* Step 1. Since $a \in K_0(c)$, $L_a \subseteq L_c$. The field $L_a(c)$ is finite over the complete field $L_a$, so it is complete [EP]. It contains $K_0(c)$, so it contains $L_c$. It lies in $L_c$. So $L_a(c) = L_c$.

Step 2. "Only if" is Lemma 9.101.11, since $L_a \subseteq L_c$.

Step 3. For "if", let $y$ be Krasner approximable over $L_c$. Then $y \in C_{L_c}$, and $C_{L_c} = C_{L_a}$, since $L_c$ is algebraic over $L_a$. Put $B = L_a$ and $G' = \operatorname{Gal}(B^{sep}/B(c))$. The element $c$ is separable over $B$, so $G'$ is an open subgroup of $G_B$. So $G'$ and its complement are both closed.

Step 4. Suppose that $H^y_D \not\subseteq G'$ for every $D$. Then the sets $H^y_D \setminus G'$ are closed, nonempty and decreasing. Compactness gives $\sigma \notin G'$ with $\hat\sigma y = y$. Such a $\hat\sigma$ fixes $\operatorname{clos}(B(y))$, which contains $c$, so $\sigma \in G'$. This is a contradiction. So $H^y_D \subseteq G'$ for all large $D$.

Step 5. The Galois setting over $B(c) = L_c$ has the group $G'$, the same separable closure and the same extensions $\hat\sigma$. So its groups are $H^y_D \cap G'$, which equal $H^y_D$ for large $D$, and the fields $M^y_D$ over $B$ and over $B(c)$ coincide for large $D$. The element $y$ is transcendental over $L_c$, since $L_c$ is algebraic over $L_a$. Corollary 9.105.3, part 1, over $B$ and over $B(c)$, gives the claim. Here the element $y$ is the same on both sides. $\square$

**Corollary 9.130.14 (directions descend in a pencil).** Let $c$ be a Krasner direction with witness $b$. Let $a \in K_0(c) \setminus K_0$ with $c$ separable algebraic over $K_0(a)$ and $K_0(a, b)$ dense in $F$. Then $a$ is a Krasner direction with witness $b$. With Lemma 9.125.14, for such $a$ and $c$, $a$ is a direction if and only if $c$ is.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Step 1. $F/K_0(c, b)$ is finite and separable, and $K_0(c, b) = K_0(a, b)(c)$ with $c$ separable algebraic over $K_0(a)$. So $F/K_0(a, b)$ is finite and separable. Step 2. $K_0(a, b)$ is rational of finite index in $F$, so $(x, b, a)$ are data of T5-R for it (Lemma 9.125.4, part 3), and $b$ is transcendental over $L_a$ (Lemma 9.107.6). Step 3. $c \in F \subseteq \hat F = \operatorname{clos}(K_0(a, b)) \subseteq \operatorname{clos}(L_a(b))$. Step 4. $b$ is Krasner approximable over $L_c$, so Lemma 9.130.13 with $y = b$ makes it Krasner approximable over $L_a$. $\square$

### Part D. Artin-Schreier pencils

Section 9.125 asked (KD-AS) for the pencil of $s = t_1^p - at_1 + \beta(t_2)$, with the witness $t_2$ or $t_1$. Here we bring in two more elements of $F$, the parts $G = g(t_1)$ and $w = \beta(t_2)$ of $s$, and we show that in the generic case all four are admissible for $s$ at once.

Setting of Part D. Let $F$ lie in R_bi for the data $(x, t_1, t_2)$. Let $a \in K_0^\times$, put $g = X^p - aX$ with kernel $V = \{r : r^p = ar\}$, and let $\beta \in K_0[Y]$ have degree $q$ prime to $p$, with $q \ge 2$, so $q \ge 3$ if $p = 2$. Put
$$G = g(t_1), \qquad w = \beta(t_2), \qquad s = G + w = t_1^p - at_1 + \beta(t_2),$$
as in Theorem 9.125.19. Put
$$E_g = K_0(s, t_2) = K_0(G, t_2), \qquad E' = K_0(s, t_1) = K_0(t_1, w), \qquad E'' = K_0(s, w) = K_0(G, w).$$
Then $[F : E_g] = p$, $[F : E'] = q$ and $[F : E''] = pq$, and all three extensions are separable (Theorem 9.125.19, part 3, and $E' = E''(t_1)$ with $t_1$ a simple root of $g(X) - G$). For $\sigma \in G_L$ put $\varphi(\sigma) = \hat\sigma t_1 - t_1$, as in Section 9.125, and for $\sigma \in G_{L_w}$ put $\varphi_w(\sigma) = \hat\sigma t_1 - t_1$. The proofs of this part use only that $g$ is additive and separable. So they hold for $s = A(t_1) + \beta(t_2)$ with $A$ additive and separable, and $V = \ker A$.

**Lemma 9.130.15 (the closure of $s$).**

1. $\operatorname{cl}(s) = \operatorname{cl}(t_1) = \operatorname{cl}(t_2) = \operatorname{cl}(w) = \operatorname{cl}(G)$, and this field contains $F$.
2. So $C_{L_s} = C_L = C_{L_{t_1}} = C_{L_w} = C_{L_G}$, and the Galois setting holds over each of these bases for each element of $F$.
3. $t_1$, $t_2$, $w$ and $G$ are transcendental over $L_s$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) $E_g = K_0(s, t_2)$ is rational of index $p$ in $F$, so $(x, s, t_2)$ are data of T5-R for $E_g$ with $\delta(E_g) = 2$ (Lemma 9.125.4, part 3). Proposition 9.107.2 for $E_g$ gives $E_g \subseteq \operatorname{cl}(s)$. The field $\operatorname{cl}(s)$ is closed and algebraically closed (Lemma 9.8.2, part 1), and $F/E_g$ is algebraic, so $F \subseteq \operatorname{cl}(s)$. Proposition 9.107.2 for $F$ gives $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. So $s \in \operatorname{cl}(t_i)$ and $t_i \in \operatorname{cl}(s)$, and Lemma 9.8.2, part 1, gives $\operatorname{cl}(s) = \operatorname{cl}(s, t_i) = \operatorname{cl}(t_i)$. Next, $w \in K_0(t_2)$, and $t_2$ is algebraic over $K_0(w)$, so $\operatorname{cl}(w) = \operatorname{cl}(t_2)$. In the same way $\operatorname{cl}(G) = \operatorname{cl}(t_1)$. (2) $C_{L_c} = \operatorname{cl}(c)$ for each $c$ (Setting). (3) The proof of Theorem 9.125.19, part 5, shows that $t_1$ and $t_2$ are transcendental over $L_s$. If $w$ or $G$ were algebraic over $L_s$, then $t_2$ or $t_1$ would be too. $\square$

**Lemma 9.130.16 (three density criteria).**

1. $E_g$ is dense in $F$ if and only if $\varphi(G_L) \cap (V \setminus \{0\})$ is empty.
2. $E'$ is dense in $F$ if and only if no $\tau \in G_{L_{t_1}}$ has $\hat\tau t_2 \ne t_2$ and $\beta(\hat\tau t_2) = \beta(t_2)$.
3. $E''$ is dense in $E'$ if and only if $\varphi_w(G_{L_w}) \cap (V \setminus \{0\})$ is empty. So $E''$ is dense in $F$ if and only if $E'$ is dense in $F$ and this condition holds.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. Parts 1 and 2 are Theorem 9.125.19, part 4. Part 3 is new, and we state it in the form "dense in $E'$" that the report reads off from the proof.

This statement is not in Lean.

*Proof of part 3.* Put $N = \operatorname{clos}(E'')$. Since $E'' \subseteq L_w(G)$ and $L_w \subseteq N$, $N = \operatorname{clos}(L_w(G))$. Also $N \subseteq \operatorname{cl}(w) = C_{L_w}$ (Lemma 9.130.15). Since $E' = E''(t_1)$, $E''$ is dense in $E'$ if and only if $t_1 \in N$.

Suppose that some $\sigma \in G_{L_w}$ has $\varphi_w(\sigma) = r \in V \setminus \{0\}$. Then $\hat\sigma G = g(t_1 + r) = G + g(r) = G$. So $\hat\sigma$ fixes $L_w$ and $G$, hence $N$, but it moves $t_1$. So $t_1 \notin N$.

Conversely, suppose there is no such $\sigma$. The element $t_1$ is a root of $g(X) - G$, whose derivative is $-a \ne 0$, so $t_1$ is separable algebraic over $N$. Also $t_1 \in C_{L_w}$. If $t_1 \notin N$, Lemma 9.130.2 gives $\sigma \in G_{L_w}$ with $\hat\sigma$ fixing $N$ and $\hat\sigma t_1 \ne t_1$. Then $g(\hat\sigma t_1) = \hat\sigma G = G$, so $\varphi_w(\sigma) \in V \setminus \{0\}$, which is excluded. So $t_1 \in N$.

For the last sentence: if $E''$ is dense in $F$, then so is $E' \supseteq E''$, and $t_1 \in F \subseteq N$. Conversely, if $E'$ is dense in $F$ and $E' \subseteq N$, then $N \supseteq \operatorname{clos}(E') = \hat F$. $\square$

**Proposition 9.130.17 (generic Artin-Schreier pencils are fully dense).** Fix $q$ prime to $p$ with $q \ge 2$, and $q \ge 3$ if $p = 2$, and fix $a_0 \in K_0^\times$. For $\lambda \in k$ put $\beta_\lambda = Y^q + \lambda Y$.

1. For all but finitely many $\lambda \in k$, $E'$ is dense in $F$ for $\beta = \beta_\lambda$.
2. Fix such a $\lambda$. For all but finitely many $c \in k^\times$, with $a = c^{p-1}a_0$, the three fields $E_g$, $E'$ and $E''$ are dense in $F$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. Part 2 extends Corollary 9.125.24 from $G_L$ to $G_{L_w}$.

This statement is not in Lean.

*Proof.* (1) The data are bi-closed (Proposition 9.107.9, part 1), so $t_2 \in \operatorname{cl}(t_1) = C_{L_{t_1}}$. So the set $\Phi_2 = \{\hat\tau t_2 - t_2 : \tau \in G_{L_{t_1}}\}$ is compact, as the continuous image of a compact group (Lemma 9.130.3, part 1). Put $\Psi(Z) = ((t_2 + Z)^q - t_2^q)/Z$, a polynomial in $Z$. For $Z \ne 0$, $\beta_\lambda(t_2 + Z) = \beta_\lambda(t_2)$ holds if and only if $\Psi(Z) = -\lambda$. By Lemma 9.130.16, part 2, $E'$ fails to be dense exactly when some $Z \in \Phi_2 \setminus \{0\}$ has $\Psi(Z) = -\lambda$. Suppose this happens for infinitely many distinct $\lambda_n$, with $Z_n$. By compactness a subsequence of $(Z_n)$ converges. Then $-\lambda_n = \Psi(Z_n)$ is a Cauchy sequence along it. But $\nu(\lambda_n - \lambda_{n'}) = 0$ for $n \ne n'$, since $\nu$ is trivial on $k$. This is a contradiction.

(2) The kernel of $X^p - c^{p-1}a_0X$ is $cV_0$, where $V_0$ is the kernel of $X^p - a_0X$. The field $L$ is $L_w(t_2)$: it is finite over the complete field $L_w$, hence complete [EP], and it contains $K_0(t_2)$. The element $t_2$ is separable over $L_w$, since $\beta'(t_2) \ne 0$. So $G_L$ is an open subgroup of $G_{L_w}$, with the same extensions $\hat\sigma$, and $\varphi(G_L) \subseteq \Phi = \varphi_w(G_{L_w})$. The set $\Phi$ is compact (Lemma 9.130.3, part 1). For each of the $p - 1$ elements $r_0 \in V_0 \setminus \{0\}$, the points $cr_0$ with distinct $c \in k^\times$ are pairwise at value exactly $\nu(r_0)$, so a compact set contains only finitely many of them. So for all but finitely many $c$, $\Phi$ meets $cV_0$ only in $0$. Lemma 9.130.16, parts 1 and 3, gives the claim. The field $E'$ does not depend on $c$. $\square$

**Theorem 9.130.18 (what an Artin-Schreier direction is).**

0. $w$ is Krasner approximable over $L_s$ if and only if $G$ is. This holds always.
1. If $E_g$ is dense in $F$, then $s$ is a Krasner direction if and only if $t_2$ is Krasner approximable over $L_s$.
2. If $E'$ is dense in $F$, then $s$ is a Krasner direction if and only if $t_1$ is Krasner approximable over $L_s$.
3. If $E''$ is dense in $F$, so that $E_g$ and $E'$ are dense too, then these are equivalent: $s$ is a Krasner direction of $F$; $t_1$ is Krasner approximable over $L_s$; $t_2$ is; $w$ is; $G$ is.
4. In every case, if $w$ is Krasner approximable over $L_s$, then so are $t_1$ and $t_2$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. Part 4 is Theorem 9.125.19, part 5.

This statement is not in Lean.

*Proof.* (0) $G = s - w$ is an affine function of $w$ with coefficients in $L_s$, and $w$ is transcendental over $L_s$ (Lemma 9.130.15, part 3). Lemma 9.101.12 with $B = L_s$ applies.

(1) to (3). $E'' \subseteq E_g$ and $E'' \subseteq E'$, so density of $E''$ gives density of $E_g$ and $E'$. The element $t_2$ is admissible for $s$ when $E_g$ is dense, since $K_0(s, t_2) = E_g$ and $F/E_g$ is finite and separable. In the same way $t_1$ is admissible when $E'$ is dense, and $w$ and $G$ are admissible when $E''$ is dense, since $K_0(s, w) = K_0(s, G) = E''$. If $s$ is a direction, it has a witness, which is admissible, and Proposition 9.130.11 makes every admissible element Krasner approximable over $L_s$. Conversely an admissible element that is Krasner approximable over $L_s$ is a witness.

(4) This is Theorem 9.125.19, part 5. $\square$

So in the dense case $E''$, the question of Section 9.125 can be moved onto $w$, as Corollary 9.130.8 predicts. The next result shows that the pairs below $F$ formed by these elements are bi-weak, with no relative input.

**Proposition 9.130.19 (the bi-weak pairs below $F$).**

1. $t_1$ and $G$ are weak over $L_w$, and $G$ is weak over $L$.
2. $t_2$ and $w$ are weak over $L_G$, and $w$ is weak over $L_{t_1}$.
3. Hence $(t_1, w)$ is a bi-weak generating pair of $E'$, $(G, w)$ is one of $E''$, and $(G, t_2)$ is one of $E_g$, in the sense of Definition 9.114.21, part 3.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. It uses no relative input, and it improves Proposition 9.125.20, part 2, where the bi-weakness of $(t_2, g(t_1))$ was relative.

This statement is not in Lean.

*Proof.* (1) $t_1$ is weak over $L$ (Proposition 9.107.9, part 2) and transcendental over $L$ (Lemma 9.107.6). Lemma 9.125.2 with $B = L$ and $g' = -a \ne 0$, in its contrapositive form, makes $G = g(t_1)$ weak over $L$. Since $w \in K_0(t_2)$, $L_w \subseteq L$, and Lemma 9.101.11 makes $t_1$ and $G$ weak over $L_w$. (2) The swapped data $(x, t_2, t_1)$ are data of T5-R (Proposition 9.107.9, part 1), so $t_2$ is weak and transcendental over $L_{t_1}$. Since $\beta' \ne 0$, Lemma 9.125.2 makes $w$ weak over $L_{t_1}$. Since $L_G \subseteq L_{t_1}$, Lemma 9.101.11 makes $t_2$ and $w$ weak over $L_G$. (3) The three fields are rational of finite index in $F$, so Lemma 9.125.4, part 3, gives data of T5-R with $\delta = 2$ for them, and Definition 9.114.21 applies. Parts 1 and 2 give the six weakness statements. $\square$

**Theorem 9.130.20 (the reduction of (KD-AS)).** Assume that $E''$ is dense in $F$. Then the following are equivalent.

1. $s$ is a Krasner direction of $F$.
2. In $E''$, the bi-weak pair $(G, w)$ and its de Jonquières move $(G, w + G) = (G, s)$ violate the conclusion of Question 9.114.24 (EI-J): $G$ is Krasner approximable over $L_{w+G} = L_s$. The move is linear: $\alpha = \epsilon = 1$, $\gamma = 0$ and $\beta = G$ in Definition 9.114.21.
3. In $E'$, the move $(t_1, w + g(t_1)) = (t_1, s)$ of the bi-weak pair $(t_1, w)$ has its order $(t_1, s)$ of kind K, that is, $t_1$ is Krasner approximable over $L_s$.

For $p = 2$, item 3 is the question of Part E of Section 9.119 for the field $E'$, with the data $(x, t_1, w)$, $h = X^2 + aX$ (so $e = 1$ and $f = a$), $c = 1$, $u = s$, the ratio $\rho = a$, and $L_w$ in the role of $L$.

- The ratio is not exceptional, that is, no $\sigma \in G_{L_w}$ has $\varphi_w(\sigma) = a$, if and only if $E''$ is dense in $E'$ (Lemma 9.130.16, part 3).
- In that case the transfer of Part E is circular: $t_1$ is Krasner approximable over $L_s$ if and only if $w$ is (Theorem 9.130.6 or Corollary 9.125.32 in one direction, Lemma 9.119.19 in the other).

If M($F$) fails, then $E''$ lies in (O), and in R_bi for the pair $(G, w)$. In that case item 2 is a genuine negative instance of Question 9.114.24 for $E''$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found the equivalence and the identification at $p = 2$ correct, with its repair, which we apply: the last paragraph is relative to Lemma 9.100.5 and to the inputs of Theorem 9.7.2 and Theorem 9.10.16, part 1, through Corollary 9.125.6 or Theorem 9.125.9, parts 1 and 2. The rest has no relative input.

This statement is not in Lean.

*Proof.* The equivalence of items 1, 2 and 3 is Theorem 9.130.18, part 3. The pairs are bi-weak by Proposition 9.130.19. The move $(G, w) \to (G, w + G)$ adds $G \in K_0(G)$ to $w$, so it is a de Jonquières move with the stated coefficients, and $L_{w+G} = L_s$.

For $p = 2$: $E'$ is rational of index $q$ in $F$, so $(x, t_1, w)$ are data of T5-R for $E'$ with $\delta(E') = 2$ (Lemma 9.125.4, part 3). In characteristic $2$, $s = w + t_1^2 + at_1 = w + h(t_1)$. Corollary 9.114.20 for $E'$ and the pair $(t_1, s)$ gives $\operatorname{cl}(s) = \operatorname{cl}(w)$, which matches Lemma 9.130.15. So the Setting of Part E of Section 9.119 holds for $E'$. Since $V = \{0, a\}$, the ratio $a$ is exceptional exactly when the condition of Lemma 9.130.16, part 3, fails, by Theorem 9.119.22, part 4. At a ratio that is not exceptional, $t_1 \in \operatorname{clos}(E'') \subseteq \operatorname{clos}(L_s(w))$, and Theorem 9.130.6 with $B = L_s$, $y = t_1$, $b = w$ and $P = Y + h(X) - s$ gives one direction. Lemma 9.119.19, part 1, for $E'$ gives the other.

For the last paragraph: let M($F$) fail. $E''$ is dense in $F$ and $F/E''$ is finite and separable, so M($E''$) fails (Theorem 9.125.9, part 1), and $E''$ lies in R_bi for every generating pair, in both orders (Theorem 9.125.9, part 2). We have $\delta(E'') = 2$ (Lemma 9.125.4), so Theorem 9.107.4 puts $E''$ in (O). The pair $(G, w)$ is bi-weak by Proposition 9.130.19. Question 9.114.24 for $E''$, the pair $(G, w)$ and the move $(G, s)$ asks whether $G$ is weak over $L_s$. $\square$

**Proposition 9.130.21 (the case $p = 2$ when $E''$ is not dense).** Let $p = 2$, so $V = \{0, a\}$ and the ratio is $\rho = a$. Assume that $E'$ is dense in $F$ but $E''$ is not, so that some $\sigma \in G_{L_w}$ has $\varphi_w(\sigma) = a$ (Lemma 9.130.16, part 3). For $\tau \in G_{L_s}$ put $\varphi_1(\tau) = \hat\tau t_1 - t_1$, as in Section 9.119 with $K = L_s$.

1. $s$ is a Krasner direction if and only if $t_1$ is Krasner approximable over $L_s$.
2. Theorem 9.119.22, parts 4 and 5, and Lemma 9.119.23 hold for $E'$ with $K = L_s$, in the attained case.
3. Put $T = \{\tau \in G_{L_s} : \hat\tau w = w\}$. Then $w$ is Krasner approximable over $L_s$ if and only if, for arbitrarily large $\gamma$, $t_1$ has a captured root $\alpha$ over $L_s$ of depth $\gamma$ with $\tau\alpha = \alpha + a$ for every $\tau \in T$ with $\varphi_1(\tau) = a$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct, with its repair of the notation, which we apply: we write $\varphi_1(\tau) = \hat\tau t_1 - t_1$ as in Section 9.119, and $\ell$ for the polynomial of Part G. The report notes that the elements $\tau \in T$ with $\varphi_1(\tau) = 0$ fix $\alpha$ automatically, so part 3 states the full condition.

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.130.18, part 2. (2) The Setting of Part E of Section 9.119 holds for $E'$ (proof of Theorem 9.130.20). By Theorem 9.119.22, part 4, with $L_w$ in the role of $L$, the attained case holds exactly when some $\sigma \in G_{L_w}$ has $\varphi_w(\sigma) = a$, which is our hypothesis. (3) Apply Corollary 9.130.8, parts 3 and 4, with $B = L_s$, $v = t_1$ and $g = X^2 + aX$, whose kernel is $\{0, a\}$. Since $w = s - g(t_1)$ and $s \in L_s$, an element of $G_{L_s}$ fixes $w$ if and only if it fixes $g(t_1)$, so $T$ is the group of the corollary. By Theorem 9.130.18, part 0, $w$ is Krasner approximable if and only if $g(t_1)$ is. For $\tau \in T$, $\varphi_1(\tau) \in \{0, a\}$. If $\varphi_1(\tau) = 0$, then $\tau\alpha = \alpha$ holds automatically (proof of Corollary 9.130.8, part 4). If $\varphi_1(\tau) = a$, the condition is $\tau\alpha = \alpha + a$. $\square$

The case where $E''$ is not dense can always be avoided by the choice of $(\lambda, c)$ (Proposition 9.130.17). But then the question becomes item 2 of Theorem 9.130.20.

**Remark 9.130.22 (the status of (KD-AS)).** Question 9.125.21 stays open. In the generic case of Proposition 9.130.17, where $E_g$, $E'$ and $E''$ are dense, every instance is equivalent to a violation of the linear-move case of Question 9.114.24 at the bi-weak pair $(G, w)$ of the subfield $E''$ of index $pq$ (Theorem 9.130.20). The freedom in $a$ and $\beta$ only moves the question among these subfields. A positive answer to the linear-move case of Question 9.114.24 on all of (O) would rule out every generic Artin-Schreier direction. At $p = 2$ the question is the question of Part E of Section 9.119 for $E'$ at the ratio $\rho = a$, which is not exceptional, and there the transfer is circular. As a route to R-CP3, (KD-AS) is relative to Lemma 9.100.5 (Theorem 9.125.11). The statement that a direction is a negative instance of Question 9.114.24 for a field of (O) is relative to Lemma 9.100.5 and to the inputs of Theorem 9.7.2 and Theorem 9.10.16, part 1, through Corollary 9.125.6 or Theorem 9.125.9, parts 1 and 2.

Status: a remark of this project from the cp3aa research notes, checked by the referee report on them, with its repair of the relative clause, which we apply.

This statement is not in Lean.

### Part E. Transfers and pencils

The transfer statements of this handbook relate the Krasner property of elements over bases $L_c$. We show that each listed statement keeps the maximal pencil of the base.

**Proposition 9.130.23 (the listed transfers stay inside one maximal pencil).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$.

1. Let $c, c' \in F \setminus K_0$. If $L_{c'} \subseteq L_c$, then $c' \in A_F(c)$, and so $A_F(c') = A_F(c)$.
2. Each of the following statements relates the Krasner property of an element over $L_c$ to the Krasner property of an element over $L_{c'}$ only when $A_F(c) = A_F(c')$: Lemmas 9.101.11 and 9.101.12, Lemma 9.125.2, Lemmas 9.125.13 and 9.125.14, Theorems 9.130.6 and 9.130.7 (with $B = L_c$), Proposition 9.130.11, Lemma 9.130.13, Lemma 9.114.17, Proposition 9.114.22, Lemma 9.119.19 and Theorem 9.119.22.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct as an inspection of its list, with its repair, which we apply: the text after it speaks of every listed statement and of every known transfer of the Krasner property of a fixed element of $F$, and it names Lemma 9.114.28 as the one known transfer between different pencils.

This statement is not in Lean.

*Proof.* (1) Suppose that $F \cap L_c$ contains an element $c''$ transcendental over $K_0(c)$. Then $F$ is finite over $K_0(c, c'') \subseteq L_c$. So $FL_c$ is a finite extension of $L_c$, hence complete [EP], and $L_c \subseteq \hat F \subseteq FL_c$. So $\hat F$ is finite over $L_c$, and $[\hat F : \hat F^p] = [L_c : L_c^p]$. If $c \notin \operatorname{cl}(\emptyset)$, the proof of Lemma 9.101.3 gives $[L_c : L_c^p] = p^{m+1}$, as in the proof of Lemma 9.114.19, and this contradicts $\delta(F) = 2$ (Lemma 9.107.1). If $c \in \operatorname{cl}(\emptyset)$, then $F \subseteq \operatorname{cl}(\emptyset)$, so $\tau(F) = 0$, against $\tau(F) = 1$ (Proposition 9.107.2). So every element of $F \cap L_c$ is algebraic over $K_0(c)$. Now $c' \in F \cap L_{c'} \subseteq F \cap L_c$, so $c' \in A_F(c)$. Then $K_0(c, c')$ is algebraic over $K_0(c)$ and over $K_0(c')$, so $A_F(c') = A_F(c)$.

(2) Inspection. Each statement has one fixed base (Lemmas 9.101.12 and 9.125.2, Theorems 9.130.6 and 9.130.7, Proposition 9.130.11, Lemma 9.114.17, Proposition 9.114.22, Lemma 9.119.19 and Theorem 9.119.22), or the same element over two bases $B \subseteq B'$ (Lemma 9.101.11), or bases $L_a \subseteq L_c$ with $a \in K_0(c)$ (Lemmas 9.125.14 and 9.130.13), or one base $L_a$ in a smaller field $E'$ (Lemma 9.125.13). Part 1 applies in each case. $\square$

So every listed statement keeps the maximal pencil. More is true of the statements we know: we know no transfer of the Krasner property of a fixed element of $F$ between bases $L_c$ and $L_{c'}$ with $A_F(c) \ne A_F(c')$. The one known transfer between different pencils is Lemma 9.114.28 (Kaplansky transport). It relates an element $y$ over $L_u$ to $\iota^{-1}(y)$ over $L$, where $u$ is close to $t_2$ and $K_0(u)$ is in general a different maximal pencil from $K_0(t_2)$. It does not decide kinds, because it moves the element: $\iota^{-1}(y)$ need not lie in $F$. Proposition 9.114.15 relates $L$ to finite extensions $TP$ of $L$, which are not of the form $L_c$.

What is known on R_bi concerns the bases $L_c$ with $c \in K_0(t_1) \cup K_0(t_2)$, and the pencils of the orbit $\mathcal J$ that Question 9.114.24 would control. The pencil $K_0(s)$ of an Artin-Schreier element is maximal (Theorem 9.125.19, part 1), and it lies in no rational pencil (part 2 there). So no chain of the listed statements decides its kind. Inside $E''$, the pencils $K_0(G)$, $K_0(w)$ and $K_0(s)$ are three distinct maximal pencils of the same rational field (Exercise 5). Question 9.114.24 asks for a link between the kinds of such pencils, and Theorem 9.130.20 shows that (KD-AS) is exactly one instance of it.

**Proposition 9.130.24 (the kind is an invariant).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$.

1. The kind of a maximal pencil (Corollary 9.130.12, part 3) is a function on the maximal pencils of $F$. It can be K only on maximal pencils $K_0(c)$ for which $S_{L_c}$ is dense in $\hat F$ (Lemma 9.125.12). On the others it is W.
2. $F$ has a Krasner direction if and only if some maximal pencil of $F$ has kind K.
3. If $F$ lies in R_bi, then $K_0(t_1)$ and $K_0(t_2)$ have kind W.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. It restates Lemma 9.125.12, Lemma 9.125.14, Theorem 9.125.15 and Corollary 9.125.17 through Corollary 9.130.12.

This statement is not in Lean.

*Proof.* (1) Corollary 9.130.12, part 3, and Lemma 9.125.12. (2) If $a$ is a direction, Theorem 9.125.15, part 1, gives $c$ with $A_F(a) = K_0(c)$ and $c$ a direction, so $K_0(c)$ has kind K. The converse is the definition. (3) $(t_1, t_2)$ is a generating pair, so $K_0(t_1)$ and $K_0(t_2)$ are maximal pencils, and Corollary 9.125.17 says that $t_1$ and $t_2$ are not directions. $\square$

**Proposition 9.130.25 (when every pencil is weak).** Let $F$ lie in R_bi, and suppose that every maximal pencil of $F$ has kind W.

1. No dense rational subfield $E$ of $F$ with $F/E$ finite and separable has a Krasner pair. So the route through Corollary 9.100.15 and Theorem 3.45.12 cannot give M($F$).
2. Every generating pair of $F$ is bi-weak. For every finite set of generating pairs of $F$ there is a finite $\Sigma \subseteq F^\times$ such that no state whose ring is a final chart of a chain of Part D of Section 9.119 in any of these orders solves a problem whose target set contains $\Sigma$ (Theorem 9.119.17).

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. Whether M($F$) holds for such $F$ is open, and no implication in either direction is known.

This statement is not in Lean.

*Proof.* (1) Let $(c, d)$ be a Krasner pair of such an $E$. Then $E = K_0(c, d)$ is dense in $F$, $F/E$ is finite and separable, and $d$ is Krasner approximable over $L_c$. So $c$ is a direction of $F$ with witness $d$, and its maximal pencil $A_F(c)$ has kind K (Theorem 9.125.15, part 1). This is a contradiction. (2) Let $(a, b)$ be a generating pair that is not bi-weak, say $b$ Krasner approximable over $L_a$. By Lemma 9.114.19, $(x, b, a)$ are data of T5-R, so $(a, b)$ is a Krasner pair, and $a$ is a direction by Theorem 9.125.15, part 3. This is again a contradiction. So every generating pair is bi-weak, and Theorem 9.119.17 applies. $\square$

So the hypothesis "all pencils weak" is exactly the failure of both known routes to M.

### Part F. The chart route and O2

**Proposition 9.130.26 (the converse of Theorem 9.125.11 on the chart route).** Let $F$ lie in R_bi, and let $(a, b)$ be a generating pair. Suppose that for every finite $\Sigma \subseteq F^\times$ some state whose ring is a final chart of a chain of Part D of Section 9.119 in the order $(a, b)$ solves a problem whose target set contains $\Sigma$. Then $(a, b)$ is not bi-weak. So $a$ or $b$ is a Krasner direction, $F$ has a Krasner pair, and some maximal pencil of $F$ has kind K.

Status: a reading of Theorem 9.119.17 with $k = 1$, from the cp3aa research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: the proof does not use Corollary 9.119.14, and we do not cite it.

This statement is not in Lean.

*Proof.* If $(a, b)$ were bi-weak, Theorem 9.119.17 for this one pair would give a finite $\Sigma$ that no such state solves. So $(a, b)$ is not bi-weak. Say $b$ is Krasner approximable over $L_a$; the other case is the same with the swap. Then $(x, b, a)$ are data of T5-R (Lemma 9.114.19), so $(a, b)$ is a Krasner pair, and $a$ is a direction by Theorem 9.125.15, part 3. Proposition 9.130.24, part 2, gives the last claim. $\square$

By Proposition 9.130.11 and Corollary 9.130.12, O2 now reads: does M($F$) imply that some maximal pencil of $F$ has kind K? Proposition 9.130.26 settles this when M is realized on the final charts of Part D in one fixed order. It stays open when M($F$) is realized on charts that mix orders over an unbounded family of pairs (Corollary 9.119.18), on charts of pencils that are not rational, or by a state that is not on such a chart. Remark 9.119.7 shows that blowups of the chart give nothing beyond M($F$) itself.

### Part G. The descent chain

We keep the notation of Part G of Section 9.125. Fix $e \in K_0^\times$, put $\ell(X) = X^p + eX$, let $\ell^{(n)}$ be its $n$-fold composite, and put $y_n = \ell^{(n)}(t_1)$ and $E_n = K_0(t_2, y_n)$. The polynomial $\ell^{(j)}$ is additive, monic and separable of degree $p^j$, with derivative $e^j$. Let $\beta$ be as in Part D, and for $N \ge 1$ put
$$s_N = y_N + \beta(t_2).$$
Then $s_1 = t_1^p + et_1 + \beta(t_2)$ is the element $s$ of Theorem 9.125.19 with $a = -e$.

**Proposition 9.130.27 (the chain makes Artin-Schreier pencils rational).** Let $0 \le n \le N$.

1. $s_N \in E_n$, and $K_0(s_N)$ is algebraically closed in $E_n$.
2. $E_n$ is the function field over $K_0(s_N)$ of the absolutely irreducible curve $\ell^{(N-n)}(X) + \beta(Y) = s_N$, with $(X, Y) \mapsto (y_n, t_2)$. Its genus is $(p^{N-n} - 1)(q - 1)/2$.
3. At $n = N$, $E_N = K_0(s_N, t_2)$ is rational over $K_0(s_N)$. If $E_N$ is dense in $F$, then $s_N$ is a direction of $F$ if and only if $t_2$ is Krasner approximable over $L_{s_N}$, and then $(s_N, t_2)$ is a Krasner pair of $E_N$.

So the genus of $E_n$ over the fixed pencil $K_0(s_N)$ strictly decreases along the chain and reaches $0$ after $N$ steps. For fixed $n$ it grows without bound in $N$.

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, which found it correct. The genus formula is [Sti, Proposition 3.7.10]. The research notes check the genus on $10$ curves over finite fields at $p = 2$, and the referee report checks it independently on $17$ other curves at $p = 2$, $3$ and $5$, by full zeta functions. No proof depends on these computations.

This statement is not in Lean.

*Proof.* (1) $\ell^{(N)} = \ell^{(N-n)} \circ \ell^{(n)}$, so $s_N = \ell^{(N-n)}(y_n) + \beta(t_2) \in E_n$. The second claim follows from part 2.

(2) Let $j = N - n$, and first let $j \ge 1$. Put $K = K_0(s_N)$, let $\bar K$ be an algebraic closure of $K$, and put $A = \ell^{(j)}$. $A$ is additive and separable, and its $p^j$ roots lie in $K_0^{ac} \subseteq \bar K$. Over the rational function field $\bar K(Y)$, the function $s_N - \beta(Y)$ has a single pole, at infinity, of order $q$, and $q$ is prime to $p$. By [Sti, Proposition 3.7.10], the field $\bar K(Y, X)$ with $A(X) = s_N - \beta(Y)$ has degree $p^j$ over $\bar K(Y)$, its full constant field is $\bar K$, and its genus is
$$\frac{p^j - 1}{2}\bigl(-2 + (q + 1)\bigr) = \frac{(p^j - 1)(q - 1)}{2}.$$
So $A(X) + \beta(Y) - s_N$ is irreducible over $\bar K(Y)$. It is monic in $X$, so by Gauss's lemma it is irreducible in $\bar K[X, Y]$. The rest is word for word the proof of Theorem 9.125.19, part 1: the kernel of $K[X, Y] \to E_n$, $(X, Y) \mapsto (y_n, t_2)$, is a height-one prime, so it is generated by the irreducible polynomial; and $E_n \otimes_K \bar K$ is a domain, so $K$ is algebraically closed in $E_n$. For $j = 0$ the curve is $X + \beta(Y) = s_N$, and $E_N = K(t_2)$.

(3) $E_N = K_0(t_2, y_N) = K_0(t_2, s_N)$, and $F/E_N$ is finite and separable, since $t_1$ is a simple root of $\ell^{(N)}(X) - y_N$. So $t_2$ is admissible for $s_N$ when $E_N$ is dense, and Proposition 9.130.11 gives the equivalence. If $t_2$ is Krasner approximable over $L_{s_N}$, then $(s_N, t_2)$ is a generating pair of $E_N$, and $(x, t_2, s_N)$ are data of T5-R for $E_N$ (Lemma 9.125.4, part 3). $\square$

**Proposition 9.130.28 (what cannot decrease).** Let $\delta(F) = 2$.

1. The value group $\Gamma$, the residue field $k$, the $p$-degree $[\hat E_n : \hat E_n^p] = p^m$, the deficit $\delta(E_n) = 2$ and $\tau(E_n) = 1$ are the same for every $n$ (Lemma 9.1.2, part 4, and Lemma 9.125.4, parts 1 to 3). If $E_n$ is dense in $F$, for instance in the doubly inseparable case (Corollary 9.125.8, part 3), then also $\hat E_n = \hat F$ and $E_n^h = F^h$ (Proposition 9.125.25).
2. For each $n$ there is a $K_0(t_2)$-isomorphism $E_n \to F$ with $y_n \mapsto t_1$. So every invariant of the pair (field over $K_0$, pencil $K_0(t_2)$) that does not use the embedding in $\mathbb{M}$ is constant along the chain. This includes all genera of $E_n$ over its pencils.
3. Invariants of $F$ relative to $E_n$ only grow: $[F : E_n] = p^n$; the genus of $F$ over $K_0(s_n)$ is $(p^n - 1)(q - 1)/2$ for $n \ge 1$; and in $K_0(t_2)(t_1)/K_0(t_2)(y_n)$ the pole of $t_1$ is the only ramified place, it is totally and wildly ramified, and its different exponent is $2(p^n - 1)$.
4. The distance invariants $\lambda_n$ and $\inf W_n$ are real, monotone and bounded, so they converge (Proposition 9.125.27).

Status: a result of this project from the cp3aa research notes, checked by the referee report on them, with its repair of part 1, which we apply: $\hat E_n = \hat F$ and $E_n^h = F^h$ are claimed only when $E_n$ is dense in $F$. The value group, the residue field, the $p$-degree, $\delta$ and $\tau$ need no density.

This statement is not in Lean.

*Proof.* (1) $E_n$ lies between $K_0$ and $F$, and $[F : E_n] = p^n$ is finite, and $E_n$ is rational. Lemma 9.1.2, part 4, and Lemma 9.125.4 give the first sentence. Proposition 9.125.25 gives the second. (2) $t_1$ and $y_n$ are both transcendental over $K_0(t_2)$, and $E_n = K_0(t_2)(y_n)$, $F = K_0(t_2)(t_1)$. (3) The degree is that of $\ell^{(n)}$. The genus is Proposition 9.130.27 with $N = n$ and $n = 0$. For the different, put $K = K_0(t_2)$. Both $K(t_1)$ and $K(y_n)$ have genus $0$ and the full constant field $K$, and $K(t_1)/K(y_n)$ is separable of degree $p^n$. The Hurwitz formula gives
$$-2 = p^n(-2) + \deg\operatorname{Diff}, \qquad \deg\operatorname{Diff} = 2(p^n - 1).$$
The ring $K[t_1]$ is $K[y_n][X]/(\ell^{(n)}(X) - y_n)$, and the derivative of $\ell^{(n)}(X) - y_n$ is the unit $e^n$. So no finite place is ramified. The pole of $y_n$ has the single place above it, the pole of $t_1$, with ramification index $p^n$, so it is totally ramified, and wildly, since $p \mid p^n$. Its degree is $1$, so its different exponent is $2(p^n - 1)$. (4) This is Proposition 9.125.27. $\square$

**Remark 9.130.29 (what the descent chain would need).** Suppose that $F$ lies in R_bi, has doubly inseparable data, and fails M. Then every $E_n$ is dense in $F$ (Corollary 9.125.8, part 3) and fails M (Theorem 9.125.9, part 1). An invariant with values in a well-ordered set that strictly decreased at each step would therefore exclude $F$. Proposition 9.130.28 shows that such an invariant must depend on the embedding of $E_n$ in $\mathbb{M}$ beyond $\hat F$ and $F^h$. The only invariants of that kind known here are real-valued (part 4 there). The genus decreases only relative to a pencil fixed in advance (Proposition 9.130.27), and it stops after $N$ steps. Whether a strictly decreasing invariant with well-ordered values exists is open.

Status: an analysis of this project from the cp3aa research notes, checked by the referee report on them, which found it correctly labelled as an analysis and not a theorem.

This statement is not in Lean.

### What stays open

1. (KD-AS), Question 9.125.21, in its reduced form. Is there, for generic $(a, \beta)$, a bi-weak pair $(G, w) = (g(t_1), \beta(t_2))$ of $E'' = K_0(G, w)$ such that $G$ is Krasner approximable over $L_{G+w}$? Equivalently, is there a violation of the linear-move case of Question 9.114.24 on the subfields $E''$ (Theorem 9.130.20)? At $p = 2$ this is the question of Part E of Section 9.119 for $E'$ at the ratio $\rho = a$, which is not exceptional, and where the transfer is circular.
2. The Artin-Schreier pencils that are not generic: $E'$ dense in $F$ but $E''$ not dense. At $p = 2$ this is the question at an exceptional ratio of Section 9.119 for $E'$, with the criterion of Proposition 9.130.21, part 3, and the projection bound of Lemma 9.119.23.
3. O5 in the attained case. For $B$ complete, $v$ Krasner approximable over $B$ and the stabilizer $T$ of $g(v)$ not contained in $H^v_\infty$: does $v$ have $T$-equivariant captured roots of unbounded depth (Corollary 9.130.8, parts 3 and 4)? This is open for every $g$, including $p = 2$ with $g$ quadratic (Theorem 9.119.22, part 5).
4. O2 outside the final charts of one order. Does M($F$) imply that some maximal pencil of $F$ has kind K? Proposition 9.130.26 settles this only for M realized on the final charts of Part D in one fixed order. It is open for charts over unbounded families of orders (Corollary 9.119.18), for charts of pencils that are not rational, and for states that are not on such charts.
5. M on the fields of R_bi all of whose maximal pencils have kind W (Proposition 9.130.25). Both known routes to M fail there.
6. A transfer of the Krasner property of a fixed element of $F$ between different maximal pencils. No known statement links the kind of $K_0(c)$ to that of $K_0(c')$ when $A_F(c) \ne A_F(c')$ (Proposition 9.130.23). Lemma 9.114.28 transfers between pencils, but it moves the element out of $F$. Question 9.114.24 is the first instance needed.
7. A strictly decreasing invariant with well-ordered values along the descent chain $E_n$. By Proposition 9.130.28 it must use the embedding of $E_n$ in $\mathbb{M}$ beyond $\hat F$ and $F^h$. Whether $\lambda_n$ or $\inf W_n$ strictly decreases is also open, and strict decrease would not be enough.
8. Type PP. M on the fields of type PP in R_bi, or their exclusion from (O). Proposition 9.130.17 applies to every field of R_bi, so the generic Artin-Schreier pencils of a PP field are fully dense, and Theorem 9.130.20 reduces them to the linear-move case of Question 9.114.24 as well. We do not know whether $S_{L_s}$ can be dense in $\hat F$ for such $s$, which a direction needs (Lemma 9.125.12).
9. The seed problem, the emptiness of R_bi and the size of $\mathcal J$. No explicit field of R_bi is known, so (KD-AS) and Question 9.114.24 cannot be tested on an example.
10. R-CP3 itself. In Lean, none of the results of this section is formalized, and Lemma 9.100.5 is the named hypothesis `LemmaQFChoices`.

### Exercises

1. Let $g = P_0/Q$ and $P = YQ(X) - P_0(X)$. Show that $P_X(v, g(v)) = -g'(v)Q(v)$ and $P_Y(v, g(v)) = Q(v)$. *Hint:* $g'Q^2 = P_0'Q - P_0Q'$.
2. Let $p \notin \{2, 3\}$, let $d \in F$ be transcendental over $K_0$, and put $a = d^2$ and $c = d^3$. Show that $c$ is separable algebraic over $K_0(a)$, that $a \notin K_0(c)$, and that $d \in L_a(c)$, so $L_a(c) = L_d$. Conclude that Lemma 9.130.13 needs the hypothesis $a \in K_0(c)$. *Hint:* $c^2 = a^3$ and $d = c/a$. If $a \in K_0(c)$, then $[K_0(d) : K_0(a)] = 2$ would be a multiple of $[K_0(d) : K_0(c)] = 3$.
3. In Proposition 9.130.21, part 3, let $\tau \in T$ with $\varphi_1(\tau) = 0$. Show that $\tau\alpha = \alpha$ for every captured root $\alpha$ of $t_1$ over $L_s$. *Hint:* $\tau \in H^1_\infty \subseteq H^1_\gamma$, and Lemma 9.105.2, part 3, gives $H^1_\gamma = \operatorname{Gal}(L_s^{sep}/L_s(\alpha))$.
4. In Lemma 9.130.5, let $P = Y - f(X)$ with $f \in B[X]$ and $f'(y) \ne 0$. Show that $b_\alpha = f(\alpha)$ and $\theta = -\nu(f'(y))$. *Hint:* $P(\alpha, Z) = Z - f(\alpha)$ has one root.
5. Show that $K_0(G)$, $K_0(w)$ and $K_0(s)$ are three distinct maximal pencils of $E'' = K_0(G, w)$. *Hint:* $(G, w)$, $(w, G)$ and $(G, s)$ are generating pairs of $E''$, and $G$ and $w$ are algebraically independent over $K_0$.
6. Let $p = 2$ and $q = 3$. Use Proposition 9.130.27 to show that $E_n$ has genus $1$ over $K_0(s_N)$ when $N - n = 1$, and genus $3$ when $N - n = 2$. *Hint:* $(2^j - 1)(3 - 1)/2 = 2^j - 1$.
7. Check the Hurwitz count of Proposition 9.130.28, part 3, for $n = 1$: the different of $K(t_1)/K(t_1^p + et_1)$ has degree $2(p - 1)$, and it is supported at the pole of $t_1$. *Hint:* at that place the ramification index is $p$, and $y_1$ has a pole of order $p$.

### What this section does not prove

1. It does not prove R-CP3, Target T5 or $\mathrm{Res}(p, 4)$ (Conjecture 2.2.2). It does not decide whether R_bi is empty, or whether M holds on R_bi.
2. It does not decide Question 9.114.24 or Question 9.125.21. It reduces the generic case of the second to the linear-move case of the first.
3. It does not prove O5 in the attained case, for any $g$.
4. It does not prove O2 beyond the final charts of one order.
5. It does not give a transfer of the Krasner property of a fixed element of $F$ between different maximal pencils.
6. It does not give a strictly decreasing invariant with well-ordered values along the descent chain.
7. It does not claim that $\hat E_n = \hat F$ or $E_n^h = F^h$ without density.
8. It does not edit Sections 9.114, 9.119 or 9.125.
9. It does not formalize any statement in Lean.

### The next step

The transfer theorem settles every question that the closure hypothesis reaches, so what is left lies in two places. The first is the attained case of O5, where the stabilizer $T$ moves $v$. There one needs captured roots that are equivariant under a finite set of cosets of $T$ at each level, and a construction of such roots, or an obstruction to them, would decide the exceptional ratios of Section 9.119 and the non-generic Artin-Schreier pencils at once. The second is the linear-move case of Question 9.114.24 on the subfields $E''$. A proof that the linear move $(G, w) \to (G, G + w)$ keeps a bi-weak pair weak on all of (O) would exclude every generic Artin-Schreier direction. A counterexample would give a direction and so M($F$), relative to Lemma 9.100.5. Since no explicit field of R_bi is known, the natural test is on fields of (O) outside R_bi, where the Galois action of $G_{L_s}$ on $\hat F$ can be computed.

### Status

- All the numbered results of this section are new in this handbook. They are results of this project from the cp3aa research notes, checked by the referee report on them. The report found no false theorem. We state only the results that the report lists as safe for the handbook.
- The repairs of the referee report, which we apply: the list of special cases of Theorem 9.130.6 names Lemma 9.125.2 and Lemma 9.101.12 only for complete $B$; Theorem 9.130.7, part 5, is proved by Theorem 9.130.6 in both directions; Remark 9.130.10 cites Theorem 9.125.7, part 2, and Corollary 9.125.8, part 2, and not Remark 9.119.25; Lemma 9.130.13 has the hypothesis $a \in K_0(c)$, with the example of Exercise 2; the relative clause of Theorem 9.130.20 and Remark 9.130.22 names the inputs of Theorem 9.7.2 and Theorem 9.10.16, part 1; the notation $\varphi_1$ and $\ell$ is separated; the text after Proposition 9.130.23 speaks of the listed statements and of transfers of a fixed element of $F$, and names Lemma 9.114.28; Proposition 9.130.26 does not cite Corollary 9.119.14; Proposition 9.130.28, part 1, claims $\hat E_n = \hat F$ and $E_n^h = F^h$ only for dense $E_n$; the labels of the earlier notes are replaced by the numbers of Section 9.125. We drop only the overstated sentences and the citation of Corollary 9.119.14. No theorem is dropped.
- Corollary 9.130.8, part 2, answers item 4 of "What stays open" in Section 9.125 and the last sentence of Question 9.125.21 in the dense case.
- Relativity. The last paragraph of Theorem 9.130.20, and the corresponding sentence of Remark 9.130.22, are relative to Lemma 9.100.5 and to the inputs of Theorem 9.7.2 and Theorem 9.10.16, part 1, through Corollary 9.125.6 or Theorem 9.125.9, parts 1 and 2. (KD-AS) as a route to R-CP3 is relative to Lemma 9.100.5, through Theorem 9.125.11. Every other result of this section has no relative input. Proposition 9.130.27 uses [Sti, Proposition 3.7.10]. Lemma 9.130.13 and Propositions 9.130.17 and 9.130.23 use [EP].
- The research notes check the genus of Proposition 9.130.27 on $10$ curves over finite fields, and the referee report on $17$ other curves. No proof depends on these computations.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean. Lemma 9.100.5 is the named hypothesis `LemmaQFChoices` in Lean.
- No outside expert has read this section.

### Notes and references

The transfer theorem is a local statement about a plane curve at a smooth point, read through the Galois group of a complete field. Near $(y, b)$ the curve $P = 0$ is the graph of a function with a nonzero derivative, so a Newton polygon argument gives each good approximant $\alpha$ of $y$ a unique partner $b_\alpha$ near $b$, at a fixed shift $\theta$ of depth. The conjugates of $b_\alpha$ are then controlled by those of $\alpha$, once the stabilizer of $b$ is known to fix $y$. That is where the closure hypothesis enters, through a compactness argument in the profinite group $G_B$. Without it, the stabilizer $T$ of $b$ measures the defect exactly, and the Krasner property of $b$ becomes an equivariance condition on the captured roots of $y$. Section 9.119 found this condition at $p = 2$ for quadratic $h$, and this section shows that it is the general form. Applied to two admissible elements of one direction, the theorem shows that the witness does not matter. Applied to the Artin-Schreier pencils of Section 9.125, it shows that in the generic case the pencil $K_0(s)$ has four admissible elements, and that (KD-AS) is one instance of Question 9.114.24.

The genus of a generalized Artin-Schreier extension is a classical fact: H. Stichtenoth, Algebraic Function Fields and Codes, second edition, Springer, 2009, Proposition 3.7.10, in Proposition 9.130.27. We cite it as [Sti].

- [Sti] H. Stichtenoth, Algebraic Function Fields and Codes, second edition, Springer, 2009, Proposition 3.7.10. Used: the degree, the constant field and the genus of $A(X) = f(Y)$ for an additive separable $A$, in Proposition 9.130.27.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a finite extension of a complete field of rank one is complete, and a complete field of rank one is henselian, so the valuation has one extension to each algebraic extension, in the Galois setting, Lemma 9.130.2, Lemma 9.130.13 and Propositions 9.130.17 and 9.130.23.

Cross-references: Section 2.2 (Conjecture 2.2.2), Section 3.45 (Theorem 3.45.12), Section 9.1 (Lemma 9.1.2), Section 9.7 (Theorem 9.7.2), Section 9.8 (Definition 9.8.1, Lemma 9.8.2), Section 9.10 (Theorem 9.10.16), Section 9.100 (Lemma 9.100.5, Corollary 9.100.15), Section 9.101 (Lemmas 9.101.3, 9.101.11 and 9.101.12), Section 9.105 (Lemmas 9.105.2 and 9.105.5, Corollary 9.105.3), Section 9.107 (Lemmas 9.107.1 and 9.107.6, Proposition 9.107.2, Theorem 9.107.4, Definition 9.107.7, Proposition 9.107.9), Section 9.113 (Lemma 9.113.26), Section 9.114 (Proposition 9.114.15, Lemmas 9.114.17, 9.114.19 and 9.114.28, Corollary 9.114.20, Definition 9.114.21, Proposition 9.114.22, Question 9.114.24), Section 9.119 (Remark 9.119.7, Theorem 9.119.17, Corollary 9.119.18, Lemma 9.119.19, Theorem 9.119.22, Lemma 9.119.23, Remark 9.119.25), Section 9.125 (Lemmas 9.125.2, 9.125.4 and 9.125.12 to 9.125.14, Corollary 9.125.6, Theorem 9.125.7, Corollary 9.125.8, Theorem 9.125.9, Definition 9.125.10, Theorems 9.125.11, 9.125.15 and 9.125.16, Corollary 9.125.17, Theorem 9.125.19, Proposition 9.125.20, Question 9.125.21, Corollary 9.125.24, Propositions 9.125.25 and 9.125.27, Corollary 9.125.32).
