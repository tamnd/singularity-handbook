---
title: An invariant along curves for the recursion of Theorem D
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Kol07, Hir67, Moh87, HP19a, Hau08]
status: drafted
drafted_by: writer
reviewed_by: []
---
## An invariant along curves for the recursion of Theorem D

Section 12.41 introduced the recursion of Theorem D. When the face condition of Theorem 12.37.9 fails, the bad points lie over finitely many torus points, and near such a point the problem starts again one level down. The divisor $G$ of Lemma 12.16.68 is the brake of this descent: a point that leaves $\operatorname{Supp} G$ needs no further work. Lemma 12.41.7 follows the largest coefficient $\varphi_{\max}$ of $G$, and it bounds $\varphi_{\max}$ along a step whose new divisors put total weight at most 1 on the components of $G$. It says nothing about the other steps (Problem 12.41.11, item 4), and in such steps $\varphi_{\max}$ can go up. Example 12.45.8 below is a step of this kind in which $\varphi_{\max}$ goes from 10 to 18.

In this section we follow a different quantity. Fix a formal curve $C$ through the point that does not lie in $\operatorname{Supp} G$, and measure $G$ along $C$. The result $\Psi_C$ is the order of $G$ on $C$, that is, the intersection number $(G \cdot C)$ at the point when the parametrization is primitive. Theorem 12.45.5 shows that $\Psi_C$ drops by at least 2 at every step that follows $C$, under a genericity condition (H') on the coordinates. The proof does not use the weights of the new rays, so it covers the steps of Problem 12.41.11, item 4. Corollary 12.45.6 bounds the number of steps that follow one curve.

We then return to the germ $H_0$ of Example 12.41.8. Its singular locus is a curve $C$ that is not in $\operatorname{Supp} G$. Proposition 12.45.9 computes the first two steps along $C$ by hand: $\Psi_C$ drops by $2p$ and then by $p$. Proposition 12.45.10 shows that K1 holds in the strong form for the pair $(H_0, u^b)$ on $\mathbb{A}^4$, by a coordinate change that is not toric followed by Theorem 12.27.13. The recursion does not make this coordinate change. This leads to the main open question of the section, the preparation step (Problem 12.45.13). Remark 12.45.12 records a computer run in characteristic 3 in which the recursion meets a curve of singular points inside $\operatorname{Supp} G$, where $\Psi_C$ gives no information.

All proofs are by hand. Proposition 12.45.10 uses Theorem 12.27.13, and so it depends on [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Theorems 12.25.7 and 12.16.14. No item depends on a computer. Remark 12.45.14 records the computer checks, and they are evidence only.

### Conventions

We keep the notation of Sections 12.27, 12.37 and 12.41. For a ring $A$ we write $A[[s]]$ for formal power series and $A((s))$ for formal Laurent series, and $\operatorname{ord}_s$ for the order in $s$, with $\operatorname{ord}_s 0 = \infty$. For $w, e \in \mathbb{R}^n$ we write $\langle w, e \rangle = \sum_j w_j e_j$. For an element $H$ of $k[[x_1, \dots, x_n]]$ we write $\operatorname{supp} H$ for the set of the exponents of its monomials and $\operatorname{ord}_0 H$ for its order. The recursion of Theorem D is not a procedure of the handbook (Section 12.41, first paragraph). The statements of this section are about the formal model of a step in Definition 12.45.1, and Remark 12.45.2 explains how it relates to the steps of Theorem D.

### The model of a step

**Definition 12.45.1 (nodes and steps).** Let $k$ be a field.

1. A *node* is a triple $(H, r, \varphi)$, where $H \in k[[x_1, \dots, x_n]]$ with $\operatorname{ord}_0 H \ge 2$, $0 \le r \le n$, and $\varphi = (\varphi_1, \dots, \varphi_r) \in \mathbb{Z}^r$. The coordinates $x_1, \dots, x_r$ are *toric* and $x_{r+1}, \dots, x_n$ are *free*. For $w \in \mathbb{R}^n_{\ge 0}$ put
$$\operatorname{val}(w) = \min_{e \in \operatorname{supp} H} \langle w, e \rangle, \qquad \varphi(w) = \sum_{j = 1}^{r} \varphi_j w_j - \operatorname{val}(w).$$
2. A *step* at a node is a triple $(\tau, M, c)$. Here $\tau$ is the cone spanned by vectors $\rho_1, \dots, \rho_k \in \mathbb{Z}^n_{\ge 0}$ with $1 \le k \le n$, $M \in \mathrm{GL}_n(\mathbb{Z})$ is a matrix whose rows $1, \dots, k$ are $\rho_1, \dots, \rho_k$, and $c = (c_{k+1}, \dots, c_n) \in (k^*)^{n - k}$. We require:
   - (R0) every entry of $\rho_1 + \dots + \rho_k$ is positive;
   - (R1) $\operatorname{val}$ is linear on $\tau$;
   - (R2) $\varphi(\rho_i) \ge 0$ for each $i$, and $\varphi(\rho_i) > 0$ for some $i$.
3. The *chart* of the step is $x_j = \prod_{i = 1}^{n} y_i^{M_{ij}}$ for $j = 1, \dots, n$. Put $y_i = c_i + y'_i$ for $i > k$. By (R0), each monomial $x^e$ becomes $\prod_{i \le k} y_i^{\langle \rho_i, e \rangle}$ times a power series in $y'$, and $\sum_{i \le k} \langle \rho_i, e \rangle \ge \sum_j e_j$. So $H$ becomes a power series $H(x(y))$ in $y_1, \dots, y_k, y'_{k+1}, \dots, y'_n$, and
$$H(x(y)) = y_1^{\operatorname{val}(\rho_1)} \cdots y_k^{\operatorname{val}(\rho_k)} \, H^\tau$$
with $H^\tau \in k[[y_1, \dots, y_k, y'_{k+1}, \dots, y'_n]]$.
4. If $\operatorname{ord}_0 H^\tau \ge 2$, the *child* of the step is the node $(H^\tau, k, (\varphi(\rho_1), \dots, \varphi(\rho_k)))$ in the coordinates $y_1, \dots, y_k, y'_{k+1}, \dots, y'_n$. Its toric coordinates are $y_1, \dots, y_k$.

Lean: none.

The point $(0, c)$ of the chart lies over the origin, because each $x_j$ has a positive exponent of some $y_i$ with $i \le k$, by (R0). The child is the germ of the strict transform of $V(H)$ at this point, and $\{y_i = 0\}$ is the exceptional divisor $E_{\rho_i}$ of the toric morphism. The new coefficient $\varphi(\rho_i)$ is the coefficient of $E_{\rho_i}$ given by Lemma 12.41.7, part 1, since $v_{E_{\rho_i}}(x_j) = \rho_{i,j}$ and $v_{E_{\rho_i}}(H) = \operatorname{val}(\rho_i)$. The free coordinates are treated as coordinates of the orthant, as in the descent of Section 12.41: a ray may have positive entries at free coordinates. A toric coordinate with $\varphi_j = 0$ is never moved by a preparation of Problem 12.45.13, and Section 12.60 adds a release step that makes it free (Definition 12.60.13).

**Remark 12.45.2 (the steps of Theorem D).** Conditions (R1) and (R2) are what the toric stages of Sections 12.27 and 12.37 give at a point that the descent must treat. Let $\tau'$ be a cone of a fan of Stage D on which $\mu'$ is linear, and let $z \in O_{\tau'}$ lie in $\operatorname{Supp} D' \cap \operatorname{Supp} G'$. By Lemma 12.37.6, part 2, some monomial of $h^\natural$ attains $\operatorname{val}'$ at each ray of $\tau'$, and $D' = H'$ near $z$, so no ray of $\tau'$ has $\varphi' < 0$. Let $\chi^m$ be such a monomial. By the definition of the minimum, $\langle v, m \rangle \ge \operatorname{val}'(v)$ for every $v$. Since $\operatorname{val}'$ is a minimum of linear functions, it is concave, so for $v = \sum_i t_i \rho_i$ with $t_i \ge 0$ we get $\operatorname{val}'(v) \ge \sum_i t_i \operatorname{val}'(\rho_i) = \sum_i t_i \langle \rho_i, m \rangle = \langle v, m \rangle$. So $\operatorname{val}' = \langle \cdot, m \rangle$ on $\tau'$, which is (R1). The point $z$ lies in $\operatorname{Supp} G'$, so by Lemma 12.37.6, part 1, some ray of $\tau'$ has $\varphi' > 0$, which is (R2). The same argument with Lemma 12.27.4, part 4, applies on a reached fan of Theorem 12.27.13. The chart is that of Lemma 12.25.3. We do not prove that the recursion of Theorem D consists of steps of Definition 12.45.1, because the recursion is not defined in the handbook beyond its first level. The choice of the rows $k + 1, \dots, n$ of $M$ is free in Sections 12.37 and 12.41, and Example 12.45.8 shows that it matters.

### The invariant

**Definition 12.45.3 (the order of $G$ along a curve).** Let $(H, r, \varphi)$ be a node. A *formal curve* at the node is a vector $x(s) = (x_1(s), \dots, x_n(s))$ with $x_j(s) \in s \, k[[s]]$. We say that $C$ is *not in $G$* if $x_j(s) \ne 0$ for each $j \le r$ with $\varphi_j > 0$. Then we put
$$\Psi_C = \sum_{j \le r, \ \varphi_j > 0} \varphi_j \operatorname{ord}_s x_j(s).$$
We say that $C$ satisfies (H') if $x_j(s) \ne 0$ for every $j = 1, \dots, n$, and then we put $w_C = (\operatorname{ord}_s x_1(s), \dots, \operatorname{ord}_s x_n(s))$. Each entry of $w_C$ is at least 1.

Lean: none.

$\Psi_C$ is a non-negative integer, and it is positive exactly when some $x_j$ with $\varphi_j > 0$ is a coordinate of the node. It does not depend on the coordinates, in this sense. In the setting of Lemma 12.41.7, the proof of that lemma shows that $G_i = \sum_{\varphi_j > 0} \varphi_j \operatorname{div}(x_j)$ near $z$. So $\Psi_C = \operatorname{ord}_s g(x(s))$, where $g = \prod_{\varphi_j > 0} x_j^{\varphi_j}$ is a local equation of $G_i$ at $z$. If $C$ is the branch of a curve with a primitive parametrization, this is the intersection number $(G_i \cdot C)_z$. If $C$ satisfies (H'), then $\Psi_C = \sum_{\varphi_j > 0} \varphi_j (w_C)_j$.

**Definition 12.45.4 (steps that follow a curve).** Let $C$ satisfy (H') at a node, and let $(\tau, M, c)$ be a step. Let $N = M^{-1}$. The *lift* of $C$ is the vector $y(s) \in k((s))^n$ with
$$y_i(s) = \prod_{j = 1}^{n} x_j(s)^{N_{ji}}.$$
It is defined because each $x_j(s)$ is a unit of $k((s))$ by (H'). We say that the step *follows* $C$ if $\operatorname{ord}_s y_i(s) \ge 1$ for $i \le k$, and $y_i(s) \in k[[s]]$ with $y_i(0) = c_i$ for $i > k$. Then the *lifted curve* $C'$ at the child is $s \mapsto (y_1(s), \dots, y_k(s), y_{k+1}(s) - c_{k+1}, \dots, y_n(s) - c_n)$.

Lean: none.

Since $NM$ is the identity, $\prod_i y_i(s)^{M_{ij}} = x_j(s)$. So the lifted curve is mapped to $C$ by the chart. It is the branch at $(0, c)$ of the strict transform of $C$. A curve $C'$ obtained in this way is not in $G$ at the child, because each $y_i(s)$ with $i \le k$ has a finite order. It need not satisfy (H'), because $y_i(s) - c_i$ can be 0 for some $i > k$.

**Theorem 12.45.5 ($\Psi$ drops along a curve).** Let $k$ be a field, let $(H, r, \varphi)$ be a node, and let $C$ be a formal curve at the node that satisfies (H'). Let $(\tau, M, c)$ be a step that follows $C$, with a child $(H^\tau, k, \varphi^\tau)$, and let $C'$ be the lifted curve. Put $m_i = \operatorname{ord}_s y_i(s)$ for $i \le k$.

1. Each $m_i$ is an integer with $m_i \ge 1$, and $w_C = m_1 \rho_1 + \dots + m_k \rho_k$.
2. $\Psi_{C'} = \sum_{j \le r} \varphi_j (w_C)_j - \operatorname{val}(w_C) \le \Psi_C - \operatorname{val}(w_C)$, with equality if $\varphi_j \ge 0$ for every $j$.
3. $\operatorname{val}(w_C) \ge \operatorname{ord}_0 H \ge 2$. So $\Psi_{C'} \le \Psi_C - 2$.
4. $\Psi_{C'} \ge 1$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The step follows $C$, so $m_i \ge 1$ for $i \le k$ and $\operatorname{ord}_s y_i(s) = 0$ for $i > k$, because $y_i(0) = c_i \ne 0$. The orders are finite, because each $y_i(s)$ is a product of units of $k((s))$. From $x_j(s) = \prod_i y_i(s)^{M_{ij}}$ we get
$$(w_C)_j = \operatorname{ord}_s x_j(s) = \sum_{i = 1}^{n} M_{ij} \operatorname{ord}_s y_i(s) = \sum_{i \le k} m_i \rho_{i,j}.$$

Part 2. By (R2), $\varphi(\rho_i) \ge 0$ for every $i$, so every toric coordinate $y_i$ of the child with a positive coefficient contributes to $\Psi_{C'}$, and the others contribute 0. So
$$\Psi_{C'} = \sum_{i \le k} \varphi(\rho_i) \, m_i = \sum_{i \le k} m_i \sum_{j \le r} \varphi_j \rho_{i,j} - \sum_{i \le k} m_i \operatorname{val}(\rho_i).$$
By part 1, the first sum is $\sum_{j \le r} \varphi_j (w_C)_j$. By part 1, $w_C$ lies in $\tau$ with the coefficients $m_i \ge 0$, so by (R1) the second sum is $\operatorname{val}(w_C)$. This gives the equality. The terms of the first sum with $\varphi_j < 0$ are at most 0, and the terms with $\varphi_j > 0$ add up to $\Psi_C$. This gives the inequality, and it is an equality when no $\varphi_j$ is negative.

Part 3. Each monomial $x^e$ of $H$ has $\sum_j e_j \ge \operatorname{ord}_0 H$, and each entry of $w_C$ is at least 1. So $\langle w_C, e \rangle \ge \operatorname{ord}_0 H$, and $\operatorname{val}(w_C) \ge \operatorname{ord}_0 H \ge 2$. Part 2 gives the second claim.

Part 4. By (R2) some $\varphi(\rho_i)$ is positive, and $m_i \ge 1$. So $\Psi_{C'} \ge \varphi(\rho_i) m_i \ge 1$. $\square$

The theorem uses no condition on the weights of the rays. A ray that puts weight 2 or more on the toric coordinates with $\varphi_j > 0$ is allowed, and these are the steps of Problem 12.41.11, item 4. The intersection numbers $m_i$ absorb the weights. For the blowup of a point $z$ that lies on exactly one component of $\operatorname{Supp} G$, and a curve $C$ that is transversal to it, $\Psi_C = \varphi_{\max}(z)$, and part 2 gives back the bound $\varphi(E) \le \varphi_{\max}(z) - e$ after Lemma 12.41.7.

**Corollary 12.45.6 (chains along a curve).** Let $z_0, z_1, \dots, z_N$ be nodes with $N \ge 1$, where $z_{t+1}$ is the child of a step at $z_t$. Let $C_0$ be a formal curve at $z_0$, and assume that for each $t < N$ the curve $C_t$ satisfies (H') at $z_t$, the step at $z_t$ follows $C_t$, and $C_{t+1}$ is the lifted curve. Then
$$N \le \frac{\Psi_{C_0}(z_0) - 1}{2}.$$
In particular, no infinite chain of steps follows one formal curve with (H') at every node, and no step follows $C_0$ if $\Psi_{C_0}(z_0) \le 2$.

Lean: none.

Status: proved here.

*Proof.* By Theorem 12.45.5, part 3, $\Psi_{C_{t+1}}(z_{t+1}) \le \Psi_{C_t}(z_t) - 2$ for each $t < N$, so $\Psi_{C_N}(z_N) \le \Psi_{C_0}(z_0) - 2N$. By part 4 for the last step, $\Psi_{C_N}(z_N) \ge 1$. $\square$

**Remark 12.45.7 (what the theorem does not cover).**

1. Condition (H') can fail at a child, as in Example 12.45.8. Then the lift of Definition 12.45.4 is not defined, and the curve can lie in the center of the next toric morphism, so that its strict transform is not defined. We make no claim about the steps at such a node.
2. The theorem gives no information about a chain that does not follow one curve. In particular it says nothing about a chain through the points of a curve of singular points that lies in $\operatorname{Supp} G$, because for such a curve some $x_j(s)$ with $\varphi_j > 0$ is 0, and $\Psi$ is not defined. Remark 12.45.12 shows that the recursion meets such curves.
3. The theorem holds for every choice of the rows $k + 1, \dots, n$ of $M$. But the child, and so condition (H') at the child, depends on this choice.

### A step in which $\varphi_{\max}$ goes up

**Example 12.45.8 ($\varphi_{\max}$ goes up and $\Psi_C$ goes down).** Let $k$ be a field of characteristic 3. Take the node $(h, 2, (10, 10))$ in the coordinates $u_1, u_2, a$, with
$$h = (a - u_1)^2 + (u_1 - u_2)^3 = a^2 + a u_1 + u_1^2 + u_1^3 - u_2^3.$$

1. $\operatorname{Sing} V(h)$ is the curve $C = \{a = u_1 = u_2\}$, with the parametrization $s \mapsto (s, s, s)$. It satisfies (H'), $w_C = (1, 1, 1)$, and $\Psi_C = 20$.
2. At the weight $(1, 1, 1)$ the face of $h$ is $(a - u_1)^2$. Its singular zeros on the torus fill the hypersurface $\{a = u_1\}$ of the torus, so it is degenerate.
3. The step with the ray $\rho = (1, 1, 1)$, the rows $(0, 1, 0)$ and $(0, 0, 1)$, and $c = (1, 1)$ follows $C$. Its chart is $u_1 = t$, $u_2 = t U$, $a = t A$, and
$$h = t^2 \big( (A - 1)^2 + t (1 - U)^3 \big).$$
The only singular point of $V((A - 1)^2 + t(1 - U)^3)$ on $\{t = 0\}$ is $(U, A) = (1, 1)$. In the coordinates $t$, $U' = U - 1$, $A' = A - 1$ the child is the node $(A'^2 - t U'^3, 1, (18))$, and the lifted curve is $s \mapsto (s, 0, 0)$.
4. So $\varphi_{\max}$ goes from 10 to 18, while $\Psi$ goes from 20 to $18 = 20 - \operatorname{val}(w_C)$. The lifted curve does not satisfy (H').
5. Every face of $A'^2 - t U'^3$ is non-degenerate, so the descent does not continue at the child.

Lean: none.

Status: proved here.

*Proof.* Part 1. In characteristic 3, $-2 = 1$ and $(u_1 - u_2)^3 = u_1^3 - u_2^3$, which gives the second form of $h$. The partial derivatives are $\partial_a h = 2(a - u_1)$, $\partial_{u_1} h = -2(a - u_1)$ and $\partial_{u_2} h = 0$. So a singular point has $a = u_1$, and then $h = (u_1 - u_2)^3 = 0$ gives $u_1 = u_2$. All coordinates of $(s, s, s)$ have order 1, and $\Psi_C = 10 + 10$.

Part 2. At $(1, 1, 1)$ the three terms of degree 2 have the weight 2 and the two terms of degree 3 have the weight 3. All partial derivatives of $(a - u_1)^2$ vanish where $a = u_1$.

Part 3. The matrix with the rows $(1, 1, 1)$, $(0, 1, 0)$, $(0, 0, 1)$ has determinant 1. Here $\operatorname{val}(\rho) = 2$ and $\varphi(\rho) = 10 + 10 - 2 = 18 > 0$, and (R0), (R1) and (R2) hold. The chart gives $(tA - t)^2 + (t - tU)^3$, which is the displayed form. Put $h_1 = (A - 1)^2 + t(1 - U)^3$. Then $\partial_A h_1 = 2(A - 1)$, $\partial_U h_1 = -3t(1 - U)^2 = 0$ and $\partial_t h_1 = (1 - U)^3$. At $t = 0$ a singular point has $A = 1$ and $(1 - U)^3 = 0$, so $U = 1$, and then $h_1 = 0$. With $N = M^{-1}$ the lift of $C$ is $t = s$, $U = u_2 / u_1 = 1$, $A = a / u_1 = 1$. So the step follows $C$, and in the new coordinates the lift is $(s, 0, 0)$. Finally $(A' + 1 - 1)^2 + t(-U')^3 = A'^2 - t U'^3$.

Part 4 follows from parts 1 and 3, and agrees with Theorem 12.45.5, part 2, with equality.

Part 5. The faces of $A'^2 - t U'^3$ are $A'^2$, $-t U'^3$ and $A'^2 - t U'^3$. The two monomials have no zero on the torus, and the derivative of the binomial in $A'$ is $2 A'$, which does not vanish on the torus. $\square$

The ray $(1, 1, 1)$ puts the total weight 2 on the two components of $G$, so Lemma 12.41.7, part 2, does not apply to this step. With other rows $k + 1, \dots, n$ of $M$ the same ray gives a different child. A computer program of the research note behind this section takes the same ray with other rows. Its child has 10 terms and 12 children of its own, none on the lifted curve, and all of them end within 3 more steps (Remark 12.45.14). This is evidence only. It shows that the steps after a given step depend on the rows that complete $M$.

### The germ $H_0$

We return to Example 12.41.8. Let $k$ have characteristic $p \ge 3$, and on $\mathbb{A}^3$ with the coordinates $u, a, m$ let
$$H_0 = m^p + a^2 + u^p a + u^{2p} a, \qquad y = a + \frac{u^p (1 + u^p)}{2}, \qquad z = m - \frac{u^2 (1 + u)^2}{4},$$
so that $H_0 = y^2 + z^p$ (Example 12.41.8, parts 1 and 2). We take $u$ as the toric coordinate, with the coefficient $b \ge 1$, so the node is $(H_0, 1, (b))$.

**Proposition 12.45.9 (the first two steps along the singular curve).** In this setting, let $C$ be the formal curve
$$s \mapsto \Big( s, \ -\frac{s^p (1 + s^p)}{2}, \ \frac{s^2 (1 + s)^2}{4} \Big).$$

1. $C$ parametrizes $\operatorname{Sing} V(H_0) = \{y = z = 0\}$. It satisfies (H'), $w_C = (1, p, 2)$ and $\Psi_C = b$.
2. $\operatorname{val}(w_C) = 2p$. So every step that follows $C$ gives $\Psi_{C'} = b - 2p$. If $b \le 2p$, no step follows $C$.
3. Let $b > 2p$. The step with the ray $\rho = (1, p, 2)$, the rows $(0, 1, 0)$ and $(0, 0, 1)$, and $c = (-1/2, 1/4)$ follows $C$. Its chart is $u = t$, $a = t^p A$, $m = t^2 M$, and
$$H_0 = t^{2p} \big( M^p + A^2 + A + t^p A \big).$$
The point $(A, M) = (-1/2, 1/4)$ is the only singular point of $V(M^p + A^2 + A + t^p A)$ on $\{t = 0\}$. With $A = -1/2 + A_1$ and $M = 1/4 + M_1$ the child is $(H_1, 1, (b - 2p))$ with
$$H_1 = M_1^p + A_1^2 + t^p A_1 - \frac{t^p}{2},$$
and the lifted curve $C'$ is $s \mapsto (s, -s^p / 2, s / 2 + s^2 / 4)$ in the coordinates $t, A_1, M_1$.
4. $C'$ satisfies (H'), $w_{C'} = (1, p, 1)$ and $\operatorname{val}(w_{C'}) = p$. So every step at the node $(H_1, 1, (b - 2p))$ that follows $C'$ gives $\Psi = b - 3p$. If $b \le 3p$, no such step exists.
5. For a weight $(1, w, 1)$ with $2w > p$, the face of $H_1$ is $(M_1 - t/2)^p$. Its singular zeros on the torus fill the hypersurface $\{M_1 = t / 2\}$ of the torus.

Lean: none.

Status: proved here.

*Proof.* We use $4^p = 4$ and $2^p = 2$ in $k$, so that $(1/4)^p = 1/4$ and $(1/2)^p = 1/2$.

Part 1. Along $C$, $y = a(s) + s^p(1 + s^p)/2 = 0$ and $z = m(s) - s^2(1 + s)^2/4 = 0$. By Example 12.41.8, part 2, $\operatorname{Sing} V(H_0) = \{y = z = 0\}$, which is the graph of the map $u \mapsto (-u^p(1 + u^p)/2, u^2(1 + u)^2/4)$, so $C$ parametrizes it. The orders of the three coordinates are 1, $p$ and 2, and $\Psi_C = b \cdot 1$.

Part 2. At $(1, p, 2)$ the monomials $m^p$, $a^2$, $u^p a$ and $u^{2p} a$ have the weights $2p$, $2p$, $2p$ and $3p$. Since $\varphi = (b)$ is not negative, Theorem 12.45.5, part 2, gives equality, and part 4 of the theorem gives the last claim.

Part 3. The matrix has determinant 1, $\operatorname{val}(\rho) = 2p$ and $\varphi(\rho) = b - 2p > 0$, so (R0), (R1) and (R2) hold. The chart gives $t^{2p} M^p + t^{2p} A^2 + t^{2p} A + t^{3p} A$. Put $h' = M^p + A^2 + A + t^p A$. Then $\partial_A h' = 2A + 1 + t^p$, $\partial_M h' = p M^{p-1} = 0$ and $\partial_t h' = p t^{p-1} A = 0$. At $t = 0$ a singular point has $A = -1/2$ and $M^p = 1/2 - 1/4 = 1/4$. The $p$-th root is unique in characteristic $p$, and $(1/4)^p = 1/4$, so $M = 1/4$. The lift of $C$ is $t = s$, $A = a(s)/s^p = -(1 + s^p)/2$ and $M = m(s)/s^2 = (1 + s)^2/4$, which tends to $(-1/2, 1/4)$. So the step follows $C$, and the lifted curve is $A_1 = -s^p/2$, $M_1 = ((1 + s)^2 - 1)/4 = s/2 + s^2/4$. Finally
$$(1/4 + M_1)^p + (A_1 - 1/2)^2 + (A_1 - 1/2)(1 + t^p) = 1/4 + M_1^p + A_1^2 - A_1 + 1/4 + A_1 - 1/2 + t^p A_1 - t^p/2,$$
which is $H_1$.

Part 4. The orders of $s$, $-s^p/2$ and $s/2 + s^2/4$ are 1, $p$ and 1. At $(1, p, 1)$ the monomials $M_1^p$, $A_1^2$, $t^p A_1$ and $t^p$ have the weights $p$, $2p$, $2p$ and $p$. As in part 2, Theorem 12.45.5 gives $\Psi = (b - 2p) - p$ and the last claim.

Part 5. At $(1, w, 1)$ the four monomials have the weights $p$, $2w$, $p + w$ and $p$, and $2w > p$. So the face is $M_1^p - t^p/2 = (M_1 - t/2)^p$. All partial derivatives of a $p$-th power vanish, so its singular zeros on the torus are its zeros. $\square$

The face of part 5 is the $p$-th power of a binomial in a free and a toric coordinate. It is the next term of the coordinate $z$, seen one level down. The first step removed the terms $u^p/2$ of $y$ and $u^2/4$ of $z$, and the face of part 5 asks for the next term $u/2$ of $z$ after the chart. The recursion makes only translations by constants after a chart, so it builds $y$ and $z$ one term at a time.

**Proposition 12.45.10 (K1 for the pair of $H_0$).** Let $k$ be algebraically closed of characteristic $p \ge 3$, and let $b \ge 1$. On $\mathbb{A}^4_k$ with the coordinates $u, a, m, x_4$, K1 holds in the strong form $\mathrm{Princ}_4$ for $(\mathbb{A}^4_k, (H_0, u^b))$.

Lean: none.

Status: proved here, given Theorem 12.27.13, that is, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* The map $(u, a, m, x_4) \mapsto (u, y, z, x_4)$ is triangular with the identity as linear part, so $u, y, z, x_4$ are coordinates on $\mathbb{A}^4_k$. In these coordinates the ideal is $(F, x^\gamma)$ with $F = y^2 + z^p$ and $x^\gamma = u^b$, that is, $\gamma = (b, 0, 0, 0)$. We check the hypotheses of Theorem 12.27.13 in these coordinates, as in Example 12.27.29, part 3. (T0) holds: no coordinate divides $F$, and $\gamma \ne 0$. For $v \in \mathbb{R}^4_{\ge 0}$ the face $\operatorname{in}_v F$ is $y^2$, $z^p$ or $y^2 + z^p$. The monomials have no zero on the torus. The derivative of $y^2 + z^p$ in $y$ is $2y$, which does not vanish on the torus, since $p \ne 2$. So no face has a singular zero on the torus, and (T1') holds with $r = 0$ and no exceptional face, that is, (T1) holds. With $r = 0$, (T2) and (T3) are empty. Theorem 12.27.13 gives the strong form for $(\mathbb{A}^4_k, (F, u^b))$, which is the same pair. $\square$

This settles the pair $(H_0, u^b)$ as a pair on $\mathbb{A}^4$, without any recursion. It does not settle the recursion at $H_0$. In a run of Theorem 12.37.9 the germ $H_0$ appears at a point $q$ of a chart (Example 12.41.8), not as a polynomial on $\mathbb{A}^4$ with its orthant. To use Proposition 12.45.10 there, one would need coordinates near $q$ in which the germ has the form $y^2 + z^p$ and $G$ is toric, a toric run in these coordinates on a neighbourhood of $q$, and the patching of Proposition 12.27.12 with the rest of the run. The coordinate change from $(u, a, m)$ to $(u, y, z)$ is a translation of the free coordinates by polynomials in the toric coordinate. This is the preparation step of Problem 12.45.13, and we do not prove it in general.

**Remark 12.45.11 (the decrease comes from $G$).** Let $z_0, z_1, \dots$ be a chain of steps that follows $C$ from the node $(H_0, 1, (b))$, as in Corollary 12.45.6. Here all the data are algebraic: each node $z_t$ is the germ at a point of the strict transform $V_t$ of $V(H_0)$ under a composite of toric charts and translations, and $C_t$ is the germ of the strict transform of the algebraic curve $C$. A toric chart maps the complement of the divisors $\{y_i = 0\}$, $i \le k$, isomorphically onto the open set where all the coordinates of the previous node are units. By (H') at $z_t$, the generic point of $C_t$ lies in this open set. By induction on $t$, the composite of the charts is an isomorphism from a neighbourhood of the generic point of $C_t$ in $V_t$ onto a neighbourhood of the generic point of $C$ in $V(H_0)$. So the local ring of $V_t$ at the generic point of $C_t$ is isomorphic to the local ring of $V(H_0)$ at the generic point of $C$, which is that of the plane curve $y^2 + z^p$ times a line. Every invariant of the singularity at the generic point of the curve is therefore the same at every node of the chain. The bound of Corollary 12.45.6, which is $N \le (b - 1)/2$ here, comes from $G$ alone. This sharpens the remark after Example 12.41.8: an invariant that measures only the singularity of $h$ along the chain cannot decrease at $H_0$.

### Curves of singular points inside $G$

**Remark 12.45.12 (an obstruction in characteristic 3, computer evidence only).** No item of this section depends on this remark. A computer program of the research note follows the descent at $H_0$ for given $p$ and $b$, and carries the curve $C$ as truncated power series over $\mathbb{F}_p$. The referee ran it again with the same parameters.

1. For $p = 5$ and $b = 60$, $\Psi$ along the curve takes the values $60, 50, 45, 40, \dots, 10, 5$, and the chain ends at depth 10 with no degenerate face left. The drops are $2p$ and then $p$ at every step, as in Proposition 12.45.9, and Theorem 12.45.5, part 2, holds with equality at every step.
2. For $p = 3$ and $b = 45$, $\Psi$ along the curve takes the values $45, 39, 36, 33, 30, 27, 24, 21, 18, 15, 13, 11, 7$, and the run stops at a size limit at depth 12. At depth 11 the strict transform contains whole curves of singular points inside the new exceptional divisor $E$, which has the coefficient 11 in $G$. In the chart of the child on the curve, the greatest common divisor over $\mathbb{F}_3$ of the restrictions to $E$ of $H$ and its partial derivatives is $x_1 (x_1 + 1)^9 (x_2 - 1)^{18}$. The program also follows points of these curves. At one of them a two-dimensional cone with the rays $(1, 1, 1)$ and $(2, 2, 1)$ gives new divisors with the coefficients 11 and 22, so $\varphi_{\max}$ goes from 13 to 22.

These curves lie in $\operatorname{Supp} G$, so Theorem 12.45.5 gives no information about them (Remark 12.45.7, part 2). This is the classical case of a singular curve inside the boundary, and neither Lemma 12.41.7 nor $\Psi_C$ controls it. The runs found no infinite chain. They stopped at a size limit, so they do not show that the recursion at $H_0$ terminates for $p = 3$, and they do not show that it does not.

### The preparation step

**Problem 12.45.13 (the preparation step).** Let $k$ be algebraically closed of characteristic $p > 0$, and let $(H, r, \varphi)$ be a node. A *preparation* of the node is a change of the free coordinates
$$x'_j = x_j - f_j(x_1, \dots, x_r), \qquad j = r + 1, \dots, n,$$
with $f_j \in k[[x_1, \dots, x_r]]$ and $f_j(0) = 0$. It does not change the toric coordinates, so it does not change $\varphi$ or $G$ near the point. Call a face $\operatorname{in}_w H$ with $\varphi(w) > 0$ *removable* if it has the form $\lambda_0 x^\nu (x_j - \lambda x^\alpha)^q$, where $j > r$, $\lambda_0, \lambda \in k^*$, $\alpha \in \mathbb{Z}^r_{\ge 0}$ involves only the toric coordinates, $w_j = \sum_{i \le r} \alpha_i w_i$, and $q$ is a power of $p$.

1. (Existence.) Does every node have a preparation after which no face is removable?
2. (Termination.) Call the *prepared recursion* the descent in which each node is first prepared and then a step of Definition 12.45.1 is made at a degenerate face. Is there an invariant, with values in a well ordered set, that drops at every step of the prepared recursion? Along a formal curve that is not in $G$ and satisfies (H') at every node, $\Psi_C$ is such an invariant by Theorem 12.45.5. The open case is the chain through the points of a curve of singular points inside $\operatorname{Supp} G$, as in Remark 12.45.12.
3. (The completion.) Fix the rows $k + 1, \dots, n$ of $M$ at each step, or show that the answer to part 2 does not depend on them (Example 12.45.8).

Lean: none.

Status: open.

For the node of $H_0$ the preparation $y, z$ gives a positive answer to part 1. When $b > 3p$, the face $(M_1 - t/2)^p$ of $H_1$ in Proposition 12.45.9, part 5, is removable, since $\varphi(1, w, 1) = b - 3p > 0$, and the faces $y^2$, $z^p$ and $y^2 + z^p$ of $H_0 = y^2 + z^p$ are not. After this preparation every face is non-degenerate, so the prepared recursion makes no step at $H_0$, and Proposition 12.45.10 gives the conclusion on $\mathbb{A}^4$. The model for part 1 is Hironaka's characteristic polyhedron [Hir67], which is attained by a preparation of the dependent coordinates by formal power series in the independent ones. We have not checked that his setting covers the nodes of Definition 12.45.1, which have several free coordinates and a boundary with coefficients. Section 12.52 adds that this preparation is polynomial, so it is defined on a Zariski neighbourhood of the point (Remark 12.52.1). It shows that a transversal regular curve of singular points has no chart point over it after a toric preparation (Propositions 12.52.2 and 12.52.3). It gives a node at which the recursion in the coordinates of the node branches infinitely along a curve inside $\operatorname{Supp} G$, while Theorem 12.28.10 makes the pair a base case (Example 12.52.4, Proposition 12.52.5 and Corollary 12.52.6). Problem 12.52.9 lists what the preparation step still needs. Section 12.60 completes the square at the chain nodes of the runs of Remark 12.45.12 with one toric coordinate. It transfers the conclusion along changes of coordinates that are power series in $x_1$ (Lemmas 12.60.16 to 12.60.19), brings a node of order 2 into the normal form $Y^2 + R$ (Proposition 12.60.21), and shows that each recorded chain node with $r = 1$ is a base case near its point (Example 12.60.29).

One might hope to avoid the preparation by blowing up the singular curve $C$ of $H_0$ instead of following it with points. This is not a step of Lemma 12.16.68, because the centers of that lemma lie in $\operatorname{Supp} D_i \cap \operatorname{Supp} G_i$, and $C$ is not contained in $\operatorname{Supp} G$. This is why the descent follows $C$ by points, and why $\Psi_C$ measures the length of that descent.

Part 2 is where the difficulties of characteristic $p$ live. Under a point blowup the residual order of a purely inseparable equation can increase, by an example of Moh [Moh87] (Volume 7, Example 1.4.2), and along an infinite sequence of blowups it can tend to infinity [HP19a] (Volume 7, Theorem 1.4.3). Hauser calls the points where it increases kangaroo points [Hau08]. So an invariant of the prepared Newton polyhedron alone need not drop at every step, and part 2 needs more than such an invariant.

**Remark 12.45.14 (computer checks).** No item of this section depends on these runs. They are evidence only.

1. The research note. Python with sympy 1.14.0 over $\mathbb{F}_p$, on a server. A program follows the descent in the form of Definition 12.45.1, with the rays and the rows of $M$ that it chooses, and carries a formal curve as power series truncated at the precision 300. It reports $\Psi$, whether each node lies on the lifted curve, and whether Theorem 12.45.5, part 2, holds with equality. A second program computes, at each node, the greatest common divisor over $\mathbb{F}_p$ of $H$ and its partial derivatives restricted to each toric divisor.
2. The referee, on a server, with sympy 1.14.0. The identities of Example 12.45.8 and the Gröbner basis of its singular locus. For $p = 3, 5, 7, 11, 13$, the identities of Proposition 12.45.9, parts 1 to 5: the identity $H_0 = y^2 + z^p$, the curve, the weights, the chart, the unique singular point on $\{t = 0\}$, the polynomial $H_1$, the lifted curve and the face $(M_1 - t/2)^p$. For $p = 3, 5, 7$, Gröbner bases over $\mathbb{F}_p$ show that the faces $y^2$, $z^p$ and $y^2 + z^p$ have no singular zero on the torus. The runs of Example 12.45.8 (the program's completion: 12 children at depth 1, all ended by depth 4) and of Remark 12.45.12 for $p = 3$, $b = 45$ and $p = 5$, $b = 60$ were repeated, with the results stated there.

### Exercises

1. In Example 12.45.8, check that the rows $(1, 1, 1)$, $(0, 1, 0)$, $(0, 0, 1)$ give $N = M^{-1}$ with the lift $t = u_1$, $U = u_2 / u_1$, $A = a / u_1$. Hint: write $y = x^N$ and check $x = y^M$.
2. In Proposition 12.45.9, part 3, check for $p = 3$ that $M^3 = 1/4$ has the solution $M = 1/4$ in $\mathbb{F}_3$. Hint: $1/4 = 1$ in $\mathbb{F}_3$.
3. Let $b \ge 1$, and take the node $(x_2^2 + x_1^3, 1, (b))$ with the toric coordinate $x_1$ and the free coordinate $x_2$. Let $C$ be the formal curve $s \mapsto (s^2, s^3)$. Show that $C$ satisfies (H'), that $\Psi_C = 2b$, and that every step at this node that follows $C$ lowers $\Psi$ by exactly 6. Deduce that no step follows $C$ if $b \le 3$. Hint: $w_C = (2, 3)$ and $\operatorname{val}(2, 3) = 6$.
4. Let $C$ satisfy (H') at a node with $\varphi_j \ge 0$ for all $j$. Show that the bound of Theorem 12.45.5, part 2, is an equality, and deduce that in Proposition 12.45.9 the number $b - 2p$ does not depend on the step at the first node, and $b - 3p$ does not depend on the step at the node of $H_1$.
5. Show that the curve $C$ of Proposition 12.45.9 is not contained in $\operatorname{Supp} G$, and conclude that the blowup of $C$ is not a step of Lemma 12.16.68. Hint: $u = s$ along $C$.

### What this section does not prove

This section does not prove that the recursion of Theorem D terminates, at $H_0$ or for any class of germs. Theorem 12.45.5 and Corollary 12.45.6 concern chains that follow one formal curve that is not in $G$ and satisfies (H') at every node. They make no claim when (H') fails, and no claim about chains through curves of singular points inside $\operatorname{Supp} G$. Remark 12.45.12 is evidence only: it shows that the recursion meets such curves for $p = 3$, but it does not show an infinite chain. Proposition 12.45.10 proves K1 in the strong form for the pair $(H_0, u^b)$ on $\mathbb{A}^4$, and not for the germ at the point $q$ of a run of Theorem 12.37.9. It does not use Theorem 12.37.9, and we do not check the hypotheses (D0), (D1) and (D3) of that theorem at $q$. The preparation step, its termination and the choice of the completion are open (Problem 12.45.13). The lengths of the chains in Remark 12.45.12 are evidence only.

### Status

- Remark 12.45.2, Theorem 12.45.5, Corollary 12.45.6, Remark 12.45.7, Example 12.45.8, Proposition 12.45.9 and Remark 12.45.11 are proved here by hand, except the statement about the program's completion after Example 12.45.8, which is evidence only.
- Proposition 12.45.10 is proved here, given Theorem 12.27.13, that is, given Theorems 12.25.7 and 12.16.14, and so given [Kol07, Theorem 68] and [CJS20, Theorem 0.3].
- Remark 12.45.12 is checked by computer only, and no item depends on it. Problem 12.45.13 is open. Problem 12.41.11 stays open; Theorem 12.45.5 settles item 4 of it only for chains that follow one curve with (H').
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections. (1) The note stated the bound of Corollary 12.45.6 as $\Psi_C(z_0)/2 + 1$ in one place and $\Psi_C(z_0)/2$ in another. The proof gives $(\Psi_C(z_0) - 1)/2$. (2) The note said that $\Psi$ never increases without (H'). Without (H') the lift is not defined, and the curve can lie in the center of the next toric morphism. This claim is dropped (Remark 12.45.7, part 1), and so is a displayed inequality of the note for curves inside $G$, which has the same gap. (3) The note said that blowing up the singular curve is a permissible center. It is not a center of Lemma 12.16.68, because the curve is not in $\operatorname{Supp} G$. (4) The note checked the non-degeneracy of the faces of $y^2 + z^p$ only at the weights with positive free weights. It holds at every weight of the orthant, and with it Proposition 12.45.10 follows from Theorem 12.27.13, which the note did not use. (5) The note stated the termination of the prepared recursion as a proposal. It appears here only as Problem 12.45.13.

### Notes and references

Section 12.41 introduced the recursion of Theorem D and the bound of Lemma 12.41.7 on $\varphi_{\max}$. This section replaces $\varphi_{\max}$ by the order of $G$ along a curve, which drops also in the ramified steps. The idea of measuring a boundary divisor along a curve and of using the intersection numbers to absorb the weights of the new rays is elementary. The germ $H_0$ and its coordinates $y, z$ come from Example 12.41.8. The results are results of this project, not in a journal. A referee of this project checked them.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.16.14 and Theorem 12.27.13, in Proposition 12.45.10.
- [Hau08] H. Hauser, Kangaroo points and oblique polynomials, arXiv:0811.4151. Not used in a proof. Cited for the name kangaroo point in the discussion after Problem 12.45.13.
- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. Not used in a proof. Cited as the model for the preparation step in Problem 12.45.13.
- [HP19a] H. Hauser and S. Perlega, Cycles of singularities appearing in the resolution problem in positive characteristic, J. Algebraic Geom. 28 (2019), 391-403, arXiv:1802.05010. Not used in a proof. Cited through Volume 7, Theorem 1.4.3.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7 and Theorem 12.27.13, in Proposition 12.45.10.
- [Moh87] T. T. Moh, Publ. RIMS 23 (1987). Not used in a proof. Cited through Volume 7, Example 1.4.2.
