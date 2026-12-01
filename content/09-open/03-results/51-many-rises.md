---
title: Many rises and the limits of the W cycle
nodes: [SG0000009R, SG0000009S, SG0000009T, SG000000CR]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Many rises and the limits of the W cycle

This section reports the fifty-first research result. It is from the track M2 (tamnd/singularity#287), and it continues Section 3.44. Section 3.44 gave a germ with two $(1,1,1)$ rises on one branch of Rule 61.9'. The target here is the question of Remark 3.30.21: is the number of rises on a branch bounded by a function of $\delta(\xi_0)$ and $|E(\xi_0)|$? The section does not answer the question. It gives partial bounds for the cycle of four steps that makes the rises of Section 3.44, a new germ $V$ with two rises, and the reason why $V$ has no third rise.

The results are of three kinds. First, the cycle acts on the exponents by an explicit injective map (Lemma 3.51.3). With this map we prove, for every odd $p$, how the square $(z^p + cF)^2$ comes back after one cycle (Proposition 3.51.5), and, under a hypothesis (H) on the coordinates, an inequality between two successive rises (Theorem 3.51.6). For $p = 3$ only $\delta' \in \{\frac94, \frac73\}$ can be followed at once by a second rise (Corollary 3.51.7). A rise to $\frac73$ needs a monomial of a special kind, a *breaker*, at the next start (Lemma 3.51.9), and a breaker must be prepared one cycle before by a factor $\Theta^k$ (Proposition 3.51.10). Second, the germ $V$ uses this factor. Its branch has two rises, the second one to $\delta = \frac73$, and it returns to a point $R$ with the same slope data as the points from which $W$ rises (Theorem 3.51.13) [C]. No point over $R$ rises, and the reason is a monomial that the translation at the second rise leaves behind, the *echo* of $P$ (Proposition 3.51.14). Third, the computer finds no branch with three rises in any tree, and the best candidate for a quantity that the rises use up stays a question (Question 3.51.16).

The results come from research note 114 and from its referee check, research note 114a (the task R4 of tamnd/singularity#362). The check repeated the branches and the trees with its own programs, written from the definitions, and it proved by hand some statements that note 114 had only computed. It also found that the loop of note 114 answers a question of Volume 7. That part is in Volume 7, Proposition 4.4.16. This section applies all the fixes of the check (see the Status).

### Motivation

Theorem 3.44.6 gave a branch with two rises. The branch has a clear shape. From a point $\xi_0$ with $\delta = 2$ and $E = \{0, 2\}$, a point step rises to $N$, the rule then takes a divisorial step and two steps at chart origins, and the branch reaches $N_2$, again with $\delta = 2$ and $E = \{0, 2\}$. From $N_2$ a second point step rises. So a natural plan for many rises is to repeat these four steps. We call them the *W cycle*. This plan is Direction A. A second plan, Direction B, is to find a quantity that each rise uses up and that the cycle does not restore. Such a quantity would bound the number of rises.

The section carries out Direction A as far as we can. The cycle has an exact description in exponents, so we can say what one cycle allows. The answer is restrictive. After a rise to $\frac{13}6$, as on the branch of $W$, no point step from the next start rises (Corollary 3.51.7). A second rise to $\frac73$ is possible, and the germ $V$ has one, but the translation at that rise leaves a monomial that blocks the third rise. For Direction B we test the natural candidates on the computed branches. One candidate survives: the value of $\omega$ at the start of a rise. We have no proof that it decreases.

### Setting

We keep the setting of Sections 3.34, 3.40, 3.42 and 3.44. So $p$ is an odd prime, $k$ is a perfect field of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and $f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}$ with $a_i \in R$, $\operatorname{ord} a_i \ge i$ and $a_0 = 1$, with a boundary $E \subseteq \{0, 1, 2\}$. The seven weights, $\delta(w)$, $\delta$, $\mu_k$, $\omega$, $\delta(\mathbb 1_S)$, the solvable vertices and the simultaneously prepared coordinates are as in Definition 4.4.1 of Volume 7. A rise and a $(1,1,1)$ rise are as in Definition 3.30.16. As in Section 3.44, the coefficients of $f$ in the coordinate $z' - \varphi$ are the $a_i^{(-\varphi)}$. All points are $k$-rational.

Rule 61.9' is Definition 4.4.5 of Volume 7. The proofs below use each of its cases, so we quote it. At $\xi$, choose base coordinates adapted to $E$ and a simultaneously prepared $z$. Then:

1. *Divisorial step.* If $\mu_k \ge 1$ for some $k$, blow up $V(z, x_k)$, for the largest $\mu_k$ with $k \in E$ first, then for the smallest index.
2. *Monomial step.* Otherwise, if $\omega = 0$, blow up the permissible coordinate center of smallest codimension.
3. *Main step.* Otherwise, blow up the permissible $\omega$-constant coordinate center of largest dimension. Among several, take the one with the larger $\sum_{k \in E \cap S} \mu_k$, then the smaller $S$.

Here the curve $V(z, x_S)$, $|S| = 2$, is $\omega$-constant if $\omega(\eta_S) = \delta(\mathbb 1_S) - \sum_{k \in E \cap S} \mu_k$ equals $\omega$, and it is permissible if and only if $\delta(\mathbb 1_S) \ge 1$ (Remark 4.4.2 (4) of Volume 7). A surface $V(z, x_k)$ is permissible if and only if $\mu_k \ge 1$. Note that step 1 applies also for $k \notin E$.

For a point step we use the notation of Section 3.40: the chart of $x_j$, the point $x_k / x_j = \lambda_k$ and $z / x_j = \nu$, the set $K = \{k \ne j : \lambda_k \ne 0\}$, the coordinates $y_j = x_j$ and $y_k = x_k / x_j - \lambda_k$ for $k \ne j$, the coefficients $a_i / y_j^i$ of the strict transform in $z' = z / y_j$, the boundary $E' = \{j\} \sqcup E_0$ with $E_0 = E \setminus (K \cup \{j\})$, and $M = [j \in E]\, \mu_j + \sum_{k \in K \cap E} \mu_k$. We use these results. A rise at a rational point has $\nu = 0$, $\delta \in \mathbb Z$ and is a $(1,1,1)$ rise (Theorem 3.40.6). After the blowup of the point at a rational point with $\nu = 0$, $\mu_j(\xi') \ge \delta(\xi) - 1$ (the proof of Proposition 3.40.2). The window of Lemma 3.40.8 is $2\delta - 1 - M < \delta' \le 2\delta - 1 - \theta_j(c)$, and by its part (1), if $\mu_j > 0$ and $M \le 1$, then $\delta' \notin \mathbb Z$. A divisorial step lowers $\delta$ by $1$ and keeps $\omega$ when $k \in E$ (Lemma 3.42.3). Each of $\delta$, $\mu_k$ and $\delta(\mathbb 1_S)$ lies in $\frac1i \mathbb Z$ for some $i \le 2p$ (Remark 4.4.3 of Volume 7).

For $p = 3$ and $a_1 = a_4 = 0$ the formulas (T) of Section 3.44 are
$$a_2^{(c)} = a_2, \quad a_3^{(c)} = a_3 + a_2 c + 2c^3, \quad a_5^{(c)} = a_5 + a_2 c^3, \quad a_6^{(c)} = a_6 + a_5 c + a_3 c^3 + a_2 c^4 + c^6, \tag{T}$$
and $a_1$ and $a_4$ stay $0$. The point blowups at chart origins and the divisorial steps keep $a_1 = a_4 = 0$.

For $p = 3$ let $F = x_0 x_1^3 x_2^2$, $P = x_0 x_1^6 x_2^4$ and $G_1 = x_0^3 x_1^7 x_2^3$, as in Section 3.44. For an integer $N \ge 5$ put $A_N = x_0^N x_1 x_2^2$ and
$$W_N = (z^3 + F)^2 + A_N z^4 + P z + G_1 .$$
So $W_7$ is the germ $W$ of Theorem 3.44.6. Put $\Theta = (x_2 - x_0)^2 - x_0^5$. The germs of this section are over $\mathbb F_3$ with $E = \{0, 2\}$:

- $W_N$, and the germs $Q_1 + P z$ and $S_3 = Q_1 + 2x_0^{12}x_1^6x_2^{16} z + 2x_0^2x_1^5x_2^2 z^2$ of Proposition 3.44.14 (1);
- $V = W_9 + x_0^3 x_1^4 x_2^4\, \Theta^2$, with the last term in $a_6$;
- $U = W_9 + x_0^2 x_1^2 x_2^3\, \Theta^4 + x_0^{15} x_1 x_2^6\, \Theta^2$, with both terms in $a_6$;
- $V_t = V + x_0^7 x_1^4 x_2^7 z + 2 x_0^6 x_1^8 x_2^6 z^3$.

Over $\mathbb F_3$ we have $\Theta^2 = x_0^4 + 2x_0^3x_2 + 2x_0x_2^3 + x_2^4 + x_0^5x_2^2 + x_0^6x_2 + x_0^7 + x_0^{10}$. So the new term of $V$ is the sum of the eight monomials $x^{(3,4,8)} + 2x^{(4,4,7)} + 2x^{(6,4,5)} + x^{(7,4,4)} + x^{(8,4,6)} + x^{(9,4,5)} + x^{(10,4,4)} + x^{(13,4,4)}$, where $x^{(e_0, e_1, e_2)} = x_0^{e_0} x_1^{e_1} x_2^{e_2}$.

**Definition 3.51.1 (the W cycle, groups, pieces and breakers).** Let $p$ be an odd prime.

1. A *start* is a point $\xi$ of multiplicity $2p$ with $\delta(\xi) = 2$ and $E(\xi) = \{0, 2\}$.
2. The *W cycle* from a start $\xi$, with $\lambda \in k^*$ and $c \in k$, has four steps. (a) The blowup of the point, the point $x_1' = 0$, $x_2' = \lambda$, $\nu = 0$ of the chart of $x_0$, and the translation $z' \mapsto z' - c\, y_0 y_1$. This is the point $N$, the *$\lambda$-point* of $\xi$. (b) The blowup of $V(z, y_0)$ and the origin of the chart $z = y_0 z'$: the point $N_0$. (c) The blowup of the point and the origin of the chart of $y_0$: the point $N_1$. (d) The blowup of the point and the origin of the chart of $y_2$: the point $\xi_+$, the *next start* if it is a start. Then $E(N) = E(N_0) = E(N_1) = \{0\}$ and $E(\xi_+) = \{0, 2\}$.
3. At a start, for integers $n, b$ let $P_{n,b} = x_1^b\, p_{n,b}(x_0, x_2)$ be the sum of the terms $x^e$ of $a_i$ with $|e| = n$ and $e_1 = b$. This is a *group* of $a_i$. At the $\lambda$-point, $P_{n,b} / y_0^i$ is $y_0^{n-i} y_1^b\, p_{n,b}(1, \lambda + y_2)$, and its *piece* $r$ is its term with $y_2^r$. For a monomial $x^e$ of $a_i$ we put $u_k = e_k / i$, $s = |e| / i$, $\kappa = (e_1 + e_2)/i$ and $\Lambda = s + u_1 - 1$, and for its piece $r$ we put $\rho = r / i$.
4. A *breaker* at a point is a monomial of some $a_i$, at a simultaneously prepared coordinate, with $\kappa < \frac53$.
5. For a point step $\xi \to \eta$ with $\nu = 0$, the *threshold* is $\tau = \omega(\xi) + \sum_{k \in E(\eta)} \mu_k(\eta)$. A *$\lambda$-step* is a point step with $\nu = 0$ and $K \ne \emptyset$, and its *gap* is $\sigma - \tau$, with the shadow slope $\sigma$ of Definition 3.44.3.
6. In a tree of the rule, the *phase* of a node is the number of rises on its path from the root: $0$, $1$, or $2$ for two or more.

Since $p_{n,b}$ is homogeneous and $\lambda \ne 0$, the pieces $r < k$ of $P_{n,b}$ vanish if and only if $(x_2 - \lambda x_0)^k$ divides $p_{n,b}$. Since $\omega(\eta) = \delta(\eta) - \sum_{k \in E(\eta)} \mu_k(\eta)$, a point step rises if and only if $\delta(\eta) > \tau$, and by Proposition 3.44.4 a $\lambda$-step has $\delta(\eta) \le \sigma$. So a rise needs a positive gap, but a positive gap is not enough.

**Definition 3.51.2 (the hypotheses (H) and (C)).** Let $\xi$ be a start.

1. The cycle from $\xi$ satisfies *(H)* if the coordinate $z_N$ at $N$, the chart coordinate after the translation of (a), is simultaneously prepared at $N$, and its transforms are simultaneously prepared at $N_0$, $N_1$ and $\xi_+$. So no translation is made after the translation of (a).
2. *(C)* holds at a point step $\xi \to \eta$ if the following is true: if the step rises, then $\delta(\eta) \le \frac73$.

The words "at $N$" in (H) matter. The translation of (a) is fixed, and in general it does not prepare $z'$ at $N$. The hypothesis (C) is about rising steps only. Without this restriction it is false: at the origin of the chart of $x_0$ over a start, $\delta = \frac83$ on every computed branch (Proposition 3.51.15 (2)).

### The W cycle in exponents

**Lemma 3.51.3 (the exponent map).** Let $p$ be an odd prime, let $\xi$ be a start, and follow the four steps of the cycle with no translation after (a). Ignore the translation of (a).

1. The piece $r$ of the group $P_{n,b}$ of $a_i$ goes to the monomial
$$T(n, b, r) = (n + b + r - 3i,\ b,\ n + 2b + 2r - 4i)$$
of $a_i$ at $\xi_+$. The map $(n, b, r) \mapsto T(n, b, r)$ is injective, so the images of different pieces do not cancel. [P]
2. Put $t = x_2 - \lambda x_0$. In the coordinates $(x_0, x_1, t)$ the cycle maps the monomial $x_0^a x_1^b t^r$ of $a_i$ to $(a + 2b + 2r - 3i,\ b,\ a + 3b + 3r - 4i)$. This map is injective, and the total degree of the image is $2a + 6b + 5r - 7i$. [P]
3. For $x^e$ and its piece $r$, the image has the slope $s' = 2s + 4u_1 + 3\rho - 7$. So $s' - s^* = 2(s - s^*)$ with $s^* = 7 - 4u_1 - 3\rho$, and $u_2' - u_0' = u_1 + \rho - 1$. [P]
4. $T(|e|, e_1, r) = e$ if and only if $|e| = 7i - 4e_1 - 3r$, $e_0 = 4i - 3e_1 - 2r$ and $e_2 = 3i - 2e_1 - r$. For example $F$ with $r = 1$ is fixed. [P]

Lean, in part: `Singularity.EchoIdentities.expT_eq_cyc`, `Singularity.EchoIdentities.expTInv_expT`, `Singularity.EchoIdentities.expT_expTInv` and `Singularity.EchoIdentities.expT_injective` in `Singularity/Invariant/EchoIdentities.lean` prove part 1 for the exponents, with the inverse map `Singularity.EchoIdentities.expTInv`. `Singularity.EchoIdentities.expCoord_eq_cyc`, `Singularity.EchoIdentities.expCoordInv_expCoord`, `Singularity.EchoIdentities.expCoord_expCoordInv` and `Singularity.EchoIdentities.expCoord_sum` prove the map and the total degree of part 2, with the inverse map `Singularity.EchoIdentities.expCoordInv`. `Singularity.EchoIdentities.expT_sum`, `Singularity.EchoIdentities.expT_last_sub_first`, `Singularity.EchoIdentities.slope_expT`, `Singularity.EchoIdentities.slope_expT_sub_fix` and `Singularity.EchoIdentities.u_diff_expT` prove part 3, and `Singularity.EchoIdentities.expT_eq_self_iff` and `Singularity.EchoIdentities.expT_F` prove part 4. The exponents are integers there. The steps of the cycle and the coefficients of the pieces are not in Lean.

*Proof.* (1) At (a), $x_0 = y_0$, $x_1 = y_0 y_1$, $x_2 = y_0(\lambda + y_2)$ and $z = y_0 z'$. So a monomial $x^e$ of $a_i$ goes to $y_0^{|e| - i} y_1^{e_1} (\lambda + y_2)^{e_2}$ after the division by $y_0^i$, and the piece $r$ of $P_{n,b}$ is a multiple of $y^f$ with $f = (n - i, b, r)$. The step (b) maps $f$ to $(f_0 - i, f_1, f_2)$. The step (c) maps $(a, b, c)$ to $(a + b + c - i, b, c)$, and the step (d) maps $(a, b, c)$ to $(a, b, a + b + c - i)$. The composite of (b), (c) and (d) is
$$f \mapsto (|f| - 2i,\ f_1,\ |f| + f_1 + f_2 - 3i). \tag{3.51.1}$$
With $|f| = n + b + r - i$ this gives $T(n, b, r)$. Let $T(n, b, r) = (A, B', C)$. Then $b = B'$, $r = C - A - b + i$ and $n = A - b - r + 3i$. So the map is injective. Each step maps distinct monomials to distinct monomials, so the coefficients do not mix.

(2) Since $t \mapsto y_0 y_2$ at (a), the monomial $x_0^a x_1^b t^r$ goes to $y^f$ with $f = (a + b + r - i, b, r)$, and $|f| = a + 2b + 2r - i$. Then (3.51.1) gives the image. The inverse is $b = B'$, $r = C - A - B' + i$ and $a = A - 2B' - 2r + 3i$. The sum of the three coordinates is $2a + 6b + 5r - 7i$.

(3) The sum of the coordinates of $T(n, b, r)$ is $2n + 4b + 3r - 7i$. Divide by $i$, with $n = |e|$ and $b = e_1$. Then $s' - s^* = 2s + 8u_1 + 6\rho - 14 = 2(s - s^*)$. The difference of the third and the first coordinates is $b + r - i$, and this gives $u_2' - u_0'$.

(4) The equation $T(e, r) = e$ for the sums gives $|e| = 2|e| + 4e_1 + 3r - 7i$. Then the first coordinate gives $e_0 = |e| + e_1 + r - 3i = 4i - 3e_1 - 2r$, and the third gives $e_2 = |e| + 2e_1 + 2r - 4i = 3i - 2e_1 - r$. For $F$ we have $i = 3$, $e_1 = 3$ and $r = 1$, so $e_0 = 1$ and $e_2 = 2$. $\square$

So one cycle doubles the distance of the slope from the value $s^*$. A monomial above $s^*$ moves up, and a monomial below $s^*$ moves down. Only the monomials near $s^*$ can stay near the slope $2$ for several cycles.

**Example 3.51.4 (the monomials of $W$ under one cycle).** Let $p = 3$ and $\lambda \in \mathbb F_3^*$, and ignore the translation.

1. $F$ is the group $(6, 3)$ of $a_3$, with $p_{6,3} = x_0 x_2^2$. Its pieces are $\lambda^2$, $2\lambda$ and $1$ times $(3, 3, r)$ for $r = 0, 1, 2$, and $T(6, 3, r) = (r, 3, 2r)$. The piece $1$ gives $F$ back. The piece $2$ gives $x_0^2 x_1^3 x_2^4$, of slope $3$. The piece $0$ would give $x_1^3$, of slope $1$, but the translation of (a) removes it (Proposition 3.51.5).
2. $P$ is the group $(11, 6)$ of $a_5$, and $T(11, 6, r) = (2 + r, 6, 3 + 2r)$. The piece $0$ gives $x_0^2 x_1^6 x_2^3$, of slope $\frac{11}5$.
3. $G_1$ is the group $(13, 7)$ of $a_6$, and $T(13, 7, r) = (2 + r, 7, 3 + 2r)$. The piece $0$ is the monomial $y_0^7 y_1^7$ at $N$, and it would give $x_0^2 x_1^7 x_2^3$, of slope $2$. On the branch of $W$ with $\lambda = 1$, the term $c\, a_5$ of the translation cancels it at $N$ (Theorem 3.44.6).
4. $A_N$ is the group $(N + 3, 1)$ of $a_2$, and $T(N + 3, 1, r) = (N - 2 + r, 1, N - 3 + 2r)$. Since $a_2^{(c)} = a_2$, the translation does not change these monomials.

[P]

The two monomials $x_0^2 x_1^6 x_2^3$ of $a_5$ and $x_0^2 x_1^7 x_2^3$ of $a_6$ come back in Proposition 3.51.14.

**Proposition 3.51.5 (the $F$-return).** Let $p$ be an odd prime, let $k = \mathbb F_p$, $\lambda, c \in \mathbb F_p^*$ and $F = x_0 x_1^p x_2^{p-1}$. Apply the four steps of the cycle to $(z^p + cF)^2$, with the translation $z' \mapsto z' - c\, y_0 y_1$ of (a) and no other translation. The result is
$$\Big(z^p + c\, x_1^p \sum_{r=1}^{p-1} \gamma_r\, x_0^r x_2^{2r}\Big)^2, \qquad \gamma_r = \binom{p-1}{r} \lambda^{p-1-r}, \quad \gamma_1 = -\lambda^{-1}.$$
The least slope of the sum is $\frac{p+3}p$, at $r = 1$. So for $p = 3$ the cycle gives back $-c\lambda^{-1} F$ plus $c\, x_0^2 x_1^3 x_2^4$, of slope $3$. For $p \ge 5$ the result has a monomial of slope $\frac{p+3}p < 2$ in $a_p$. After $p - 3$ more blowups of the point, each at the origin of the chart of $x_2$, the sum becomes $c\, x_1^p((\lambda + y)^{p-1} - 1)$ with $y = x_0 x_2^{p-1}$, which is $-c\lambda^{-1} F$ times a unit. [P]

*Proof.* The blowups and the translation are ring maps, and the strict transform of a product is the product of the strict transforms. So the square transforms as the square, and we follow $z^p + cF$. At (a), $z^p + cF$ becomes $y_0^p (z'^p + c\, y_0^p y_1^p (\lambda + y_2)^{p-1})$. In characteristic $p$ the translation changes $z'^p$ to $z'^p - c^p y_0^p y_1^p$, and $c^p = c$ and $\lambda^{p-1} = 1$ since $c, \lambda \in \mathbb F_p^*$. So the result is $z'^p + c\, y_0^p y_1^p ((\lambda + y_2)^{p-1} - \lambda^{p-1})$, and this is $z'^p + c\, y_0^p y_1^p \sum_{r \ge 1} \gamma_r y_2^r$. Here $\gamma_1 = (p - 1)\lambda^{p-2} = -\lambda^{-1}$. The term of $z'^p$ lies in $a_p$, so (3.51.1) applies with $i = p$, and $f = (p, p, r)$ goes to $(r, p, 2r)$. Its slope is $\frac{p + 3r}p$, and the least value is $\frac{p+3}p$ at $r = 1$. For $p = 3$, $\gamma_2 = 1$. One more blowup at the origin of the chart of $x_2$ maps $(r, p, m)$ to $(r, p, m + r)$ in $a_p$. After $p - 3$ of them, $(r, p, 2r)$ becomes $(r, p, (p-1)r)$, that is, $x_1^p y^r$. Finally $\sum_{r \ge 1} \gamma_r y^r = (\lambda + y)^{p-1} - \lambda^{p-1}$, which is $y$ times a unit with the constant term $\gamma_1 = -\lambda^{-1}$, and $x_1^p y = F$. $\square$

The computer checks the formula with a program of note 114a, written for any odd $p$ [C]. It applies the four steps to $(z^p + cF)^2$ for all $\lambda, c \in \mathbb F_p^*$ and $p = 3, 5, 7, 11$, that is, in $4$, $16$, $36$ and $100$ cases. The formula holds in all $156$ cases. The least monomial of $a_p / 2$ is $(1, p, 2)$ with the coefficient $-c\lambda^{-1}$, and the slopes are $2$, $\frac85$, $\frac{10}7$ and $\frac{14}{11}$. A program of note 114 with its own arithmetic gives the same values. So the W cycle closes only for $p = 3$. For $p \ge 5$ a second start needs $p - 3$ more chart origins, and the rule must take each of them.

### What one cycle allows

**Theorem 3.51.6 (the rise-chain inequality).** Let $p$ be an odd prime, let $\xi$ be a start, let the cycle from $\xi$ satisfy (H), and put $\delta' = \delta(N)$. Then:

1. $\mu_0(\xi_+) = \delta' - 2$ and $\mu_2(\xi_+) \le 2\delta' - 4$;
2. $\omega(\xi_+) \ge \delta(\xi_+) + 6 - 3\delta'$;
3. if $\delta(\xi_+) = 2$, then every point step $\xi_+ \to \eta$ to a rational point that rises has $\delta(\eta) > 9 - 3\delta'$.

The theorem does not assume that $\xi \to N$ is a rise. [P]

*Proof.* At $\xi$ every monomial $x^e$ of $a_i$ has $|e| \ge 2i$, at a prepared coordinate. At $N$ it gives $y_0^{|e| - i}$ times a polynomial in $y_1, y_2$, so the $y_0$-exponent is at least $i$. The translation term $\binom{6 - i + r}{r} a_{i - r} (-c\, y_0 y_1)^r$ has the $y_0$-order at least $(i - r) + r = i$. So every monomial $y^f$ of $a_i$ at $N$, in the coordinate $z_N$, has $f_0 \ge i$, and the step (b) is defined on each monomial. This is the bound $\mu_0(N) \ge \delta(\xi) - 1 = 1$ of the proof of Proposition 3.40.2, and it is the only place where the step $\xi \to N$ enters. By (H) there is no translation after $N$. The steps (b), (c) and (d) are at chart origins, and (3.51.1) is injective, so the monomials of $a_i$ at $\xi_+$ are exactly the images of the monomials of $a_i$ at $N$, with the same coefficients. By (H), $z_N$ is prepared at $N$, so $\min_i \min_f |f| / i = \delta'$, and the transform of $z_N$ is simultaneously prepared at $\xi_+$, so $\mu_0(\xi_+)$ and $\mu_2(\xi_+)$ are minima over these images.

(1) The $x_0$-exponent of the image of $f$ is $|f| - 2i$. So $\mu_0(\xi_+) = \min_i \min_f |f| / i - 2 = \delta' - 2$. Take $f$ in $a_i$ with $|f| = i\delta'$. The $x_2$-exponent of its image is $|f| + f_1 + f_2 - 3i = 2|f| - f_0 - 3i \le 2i\delta' - i - 3i$, since $f_0 \ge i$. So $\mu_2(\xi_+) \le 2\delta' - 4$.

(2) Since $E(\xi_+) = \{0, 2\}$, $\omega(\xi_+) = \delta(\xi_+) - \mu_0(\xi_+) - \mu_2(\xi_+)$. Use (1).

(3) Let $\xi_+ \to \eta$ rise, with $\eta$ in the chart of $x_j$. By Theorem 3.40.6, $\nu = 0$. Then $j \in E(\eta)$ and $\mu_j(\eta) \ge \delta(\xi_+) - 1 = 1$ by the proof of Proposition 3.40.2. So $\tau \ge \omega(\xi_+) + 1 \ge 9 - 3\delta'$ by (2), and the rise needs $\delta(\eta) > \tau$. $\square$

On the branch of $V$ (Theorem 3.51.13): $\mu_0(N_2) = \frac13 = \frac73 - 2$, $\mu_2(N_2) = \frac35 \le \frac23$, and the second rise has $\delta(N_3) = \frac73 > 2 = 9 - 3 \cdot \frac73$. On all the computed branches with two rises $3\delta' + \delta'' > 9$, where $\delta''$ is the value after the second rise: the sum is $\frac{28}3$ for $V$ and $\frac{55}6$ for $W$.

**Corollary 3.51.7 (which rises can be followed by a rise).** Let $p = 3$, let $\xi$ be a start, let the cycle from $\xi$ satisfy (H), and let $\xi \to N$ be a rise with $\delta(\xi_+) = 2$. Assume (C) at the step $\xi \to N$ and at the step $\xi_+ \to \eta$. If $\xi_+ \to \eta$ is a point rise, then $\delta' = \delta(N) \in \{\frac94, \frac73\}$, and if $\delta' = \frac94$, then $\delta(\eta) = \frac73$. In particular, after a rise with $\delta' \le \frac{20}9$, for example to $\frac{13}6$, no point step from the next start rises. [P]

*Proof.* By (C) at $\xi \to N$, $\delta' \le \frac73$. By Theorem 3.51.6 (3) and (C) at $\xi_+ \to \eta$, $9 - 3\delta' < \delta(\eta) \le \frac73$, so $\delta' > \frac{20}9$. Each value of $\delta$ is $\frac mi$ with integers $m$ and $1 \le i \le 6$. The only such fractions in $(\frac{20}9, \frac73]$ are $\frac94$ and $\frac73$. If $\delta' = \frac94$, then $\delta(\eta) \in (\frac94, \frac73]$, and the only such fraction is $\frac73$. $\square$

The second rises of $W$, $Q_1 + P z$ and $S_3$ go to $\frac{13}6$ (Proposition 3.44.14 (1)), and (H) and (C) hold on these branches (Proposition 3.51.15 (2)). So the corollary explains why these branches have no third rise at the next start. The first rises of all computed branches with two rises go to $\frac73$. Hypothesis (C) holds at $\eta$ if the prepared $a_3$ at $\eta$ contains $y_0^3 y_1^3 y_2$, the piece $1$ of $F$, since its slope is $\frac73$.

**Corollary 3.51.8 (the window has no integer).** In the setting of Theorem 3.51.6, let $\delta(\xi_+) = 2$ and $2 < \delta' \le \frac73$, and let $\xi_+ \to \eta$ be the step to the $\lambda$-point of $\xi_+$ (the chart of $x_0$, $K = \{2\}$). Then $M = \mu_0(\xi_+) + \mu_2(\xi_+) \le 3\delta' - 6 \le 1$ and $\mu_0(\xi_+) > 0$. So if this step rises, then $\delta(\eta) \notin \mathbb Z$. The lower end $3 - M$ of the window of Lemma 3.40.8 is at least $9 - 3\delta'$, the bound of Theorem 3.51.6 (3). [P]

*Proof.* Here $j = 0 \in E$ and $K \cap E = \{2\}$, so $M = \mu_0 + \mu_2$. By Theorem 3.51.6 (1), $M \le (\delta' - 2) + (2\delta' - 4) = 3\delta' - 6$ and $\mu_0 = \delta' - 2 > 0$. Lemma 3.40.8 (1) gives $\delta(\eta) \notin \mathbb Z$. Finally $2\delta(\xi_+) - 1 - M = 3 - M \ge 9 - 3\delta'$. $\square$

So the number of integers in the window of Lemma 3.40.8 is $0$ at each rise from a start in the cycle. This quantity does not change, so a rise does not use it up. The computed values are $M = \frac7{10}$ at $\xi_0$, $\frac{14}{15}$ at $N_2$, and $\frac56$ at $R$ and at the loop starts of Volume 7, Proposition 4.4.16 [C].

### Breakers

**Lemma 3.51.9 (a rise to $\frac73$ needs a breaker).** Let $p = 3$, and let $\xi_+$ be a start whose simultaneously prepared $a_3$ contains $F = x_0 x_1^3 x_2^2$ with a nonzero coefficient.

1. $\mu_0(\xi_+) \le \frac13$, $\mu_1(\xi_+) \le 1$, $\mu_2(\xi_+) \le \frac23$, $\delta(\mathbb 1_{12}) \le \frac53$ and $\omega(\xi_+) \ge 1$.
2. If $\mu_1(\xi_+) = 1$, the rule takes the divisorial step along $V(z, x_1)$, which is not a point.
3. If $\mu_1(\xi_+) < 1$, the curve $V(z, x_1, x_2)$ is $\omega$-constant if and only if $\mu_0(\xi_+) = \frac13$ and $\delta(\mathbb 1_{12}) = \frac53$, and then it is permissible and the rule does not take the point.
4. So if $\mu_0(\xi_+) = \frac13$, the rule takes the point at $\xi_+$ only if there is a breaker at $\xi_+$.
5. If $\xi_+$ is reached by a cycle with (H), then $\mu_0(\xi_+) = \frac13$ if and only if $\delta(N) = \frac73$, and $\delta(N) \le \frac73$.

[P]

*Proof.* (1) At a simultaneously prepared coordinate each slope is a minimum over the monomials. The monomial $F$ of $a_3$ gives $u_0 = \frac13$, $u_1 = 1$, $u_2 = \frac23$ and $\kappa = \frac53$. Since $E = \{0, 2\}$, $\omega = 2 - \mu_0 - \mu_2 \ge 2 - \frac13 - \frac23 = 1$.

(2) Since $\mu_0, \mu_2 < 1$, the index $1$ is the only one with $\mu_k \ge 1$, and step 1 of the rule applies with $k = 1$. Its center is a surface.

(3) Now all $\mu_k < 1$ and $\omega > 0$, so the rule takes a main step, and no surface is permissible. With $S = \{1, 2\}$ and $S \cap E = \{2\}$, the curve is $\omega$-constant if and only if $\delta(\mathbb 1_{12}) - \mu_2 = 2 - \mu_0 - \mu_2$, that is, $\delta(\mathbb 1_{12}) = 2 - \mu_0$. The left side is at most $\frac53$ and the right side is at least $\frac53$. So equality holds if and only if both sides are $\frac53$. Then $\delta(\mathbb 1_{12}) = \frac53 \ge 1$, so the curve is permissible, and the main step takes a center of dimension $1$.

(4) If $\mu_0 = \frac13$ and the rule takes the point, then by (2) and (3) $\delta(\mathbb 1_{12}) < \frac53$. Since $\delta(\mathbb 1_{12})$ is the least value of $\kappa$ over the monomials, some monomial has $\kappa < \frac53$.

(5) By Theorem 3.51.6 (1), $\mu_0(\xi_+) = \delta(N) - 2$, and $\mu_0(\xi_+) \le \frac13$ by (1). $\square$

In $V$ the breaker at $N_2$ is $x_0^7 x_1^4 x_2^5$ in $a_6$, with $\kappa = \frac32$, and $\delta(\mathbb 1_{12}) = \frac32$ at $N_2$ [C]. It is the only breaker at $N_2$ (Theorem 3.51.13). Its origin is in Example 3.51.11.

**Proposition 3.51.10 (what a breaker costs).** Let $p = 3$, and let $\xi_+$ be a start reached from a start $\xi$ by a cycle with (H).

1. Every monomial of $a_i$ at $\xi_+$ satisfies $u_2 - u_0 \ge u_1 - 1$. So $s \le 2u_2 + 1$ and $\Lambda \le 2\kappa - u_1$. [P]
2. For every monomial $x^e$ at a start and every piece $r$, the image $e' = T(|e|, e_1, r)$ satisfies $\kappa(e') = s + 3u_1 + 2\rho - 4$ and $\Lambda(e') = \frac12(\Lambda(e) + 3\kappa(e') - 3)$. If $e'$ is a breaker, then $\Lambda(e') < \frac12\Lambda(e) + 1$. If $e$ is a fixed point and a breaker, then $\Lambda(e) = 3\kappa(e) - 3 < 2$. [P]
3. Let $x^e$ be a breaker at $\xi_+$ in the group $(n, b)$ of $a_i$, and let the cycle from $\xi_+$, with the value $\lambda'$ and the next start $\xi_{++}$, satisfy (H). The image of the piece $0$ of $x^e$ at $\xi_{++}$ has the slope at most $4\kappa - 5 < \frac53$. Put $k = \lceil (9i - 2n - 4b)/3 \rceil$. Then $k \ge 1$, and if $\delta(\xi_{++}) \ge 2$, then for each $r < k$ the image of the piece $r$ of $P_{n,b}$, plus the images of the terms of the translation at the $\lambda$-point of $\xi_+$ with the same exponent, is $0$. If no term of this translation has the exponent $(n - i, b, r)$ in $a_i$ for some $r < k$, then $(x_2 - \lambda' x_0)^k$ divides $p_{n,b}$. In particular, if the breaker is the only term of its group and no term of the translation has the exponent $(n - i, b, 0)$ in $a_i$, then $\delta(\xi_{++}) < 2$, so $\xi_{++}$ is not a start. [P]
4. Let $k \ge 1$, let $\lambda'$ be the value at the $\lambda$-point of $\xi_+$, and put $t = x_2 - \lambda x_0$ and $\Theta_{\lambda'} = t^2 - \lambda' x_0^5$ at $\xi$. Ignore the translation of the cycle from $\xi$. Then the group $(n', b)$ of $a_i$ at $\xi_+$ is the image of the part of $a_i$ at $\xi$ with the $x_1$-exponent $b$ that is quasi-homogeneous of a fixed degree in $(x_0, t)$ for the weights $(2, 5)$. This group is divisible by $(x_2 - \lambda' x_0)^k$ if and only if the part is divisible by $\Theta_{\lambda'}^k$. Then the part has a span of at least $2k$ in the $t$-degree and of at least $5k$ in the $x_0$-degree. If the translation of the cycle from $\xi$ has terms with the exponents of this group, the same holds for the part plus these terms. [P]

*Proof.* (1) By (3.51.1), a monomial at $\xi_+$ is the image of a monomial $y^f$ of $a_i$ at $N$, and $u_2 - u_0 = (f_1 + f_2 - i)/i \ge f_1 / i - 1 = u_1 - 1$. Then $s = u_0 + u_1 + u_2 \le 2u_2 + 1$, and $\Lambda = s + u_1 - 1 \le 2u_2 + u_1 = 2\kappa - u_1$.

(2) By Lemma 3.51.3, $s' = 2s + 4u_1 + 3\rho - 7$ and $u_1' = u_1$, and the third coordinate of $T$ gives $u_2' = s + 2u_1 + 2\rho - 4$. So $\kappa' = s + 3u_1 + 2\rho - 4$ and $\Lambda' = s' + u_1 - 1 = 2s + 5u_1 + 3\rho - 8$. Also $\frac12(\Lambda + 3\kappa' - 3) = \frac12(4s + 10u_1 + 6\rho - 16)$, which is the same. If $\kappa' < \frac53$, then $3\kappa' - 3 < 2$. A fixed point has $\Lambda' = \Lambda$ and $\kappa' = \kappa$.

(3) By Lemma 3.51.3 (3) with $\rho = 0$ and by (1), the image of the piece $0$ has the slope $2s + 4u_1 - 7 \le 2(2u_2 + 1) + 4u_1 - 7 = 4\kappa - 5$, and $4\kappa - 5 < \frac{20}3 - 5 = \frac53$. More generally the image of the piece $r$ has the slope $(2n + 4b + 3r - 7i)/i$, and this is less than $2$ if and only if $3r < 9i - 2n - 4b$, that is, $r < k$. For $r = 0$ the slope is less than $\frac53$, so $k \ge 1$. At the $\lambda$-point of $\xi_+$ the coefficient of $y_0^{n-i} y_1^b y_2^r$ in $a_i$, in the coordinate after the translation, is the coefficient of the piece $r$ plus the coefficients of the terms of the translation with this exponent. By (H) and the injectivity of (3.51.1), this sum is the coefficient of $T(n, b, r)$ at $\xi_{++}$, and $z$ is prepared there. So if $\delta(\xi_{++}) \ge 2$, the sum is $0$ for each $r < k$. If no term of the translation has these exponents, the pieces $r < k$ vanish, and $(x_2 - \lambda' x_0)^k$ divides $p_{n,b}$ (Definition 3.51.1). If the group is one monomial $x_0^\alpha x_1^b x_2^\beta$, its piece $0$ is $\lambda'^\beta \ne 0$ times $y_0^{n-i} y_1^b$, so the image of the piece $0$ stays, and $\delta(\xi_{++}) < \frac53$.

(4) By Lemma 3.51.3 (2), for fixed $b$ the total degree $2a + 6b + 5r - 7i$ of the image of $x_0^a x_1^b t^r$ is fixed if and only if $2a + 5r$ is fixed. A polynomial in $(x_0, t)$ that is quasi-homogeneous for the weights $(2, 5)$ has the form $x_0^\alpha t^\beta h(t^2, x_0^5)$ with a binary form $h(T, X)$ of some degree $d$, because $2a + 5r$ is fixed only if $a$ changes by multiples of $5$ when $r$ changes by multiples of $2$. Up to a monomial factor, the map of Lemma 3.51.3 (2) sends $x_0$ to $Z_0 Z_2$ and $t$ to $Z_0^2 Z_2^3$, where $Z_0, Z_1, Z_2$ are the coordinates at $\xi_+$. So $\Theta_{\lambda'}$ goes to $Z_0^4 Z_2^5 (Z_2 - \lambda' Z_0)$, and $h(t^2, x_0^5)$ goes to $h(Z_0^4 Z_2^6, Z_0^5 Z_2^5) = Z_0^{4d} Z_2^{5d}\, h(Z_2, Z_0)$. So $(Z_2 - \lambda' Z_0)^k$ divides the image if and only if $(T - \lambda' X)^k$ divides $h(T, X)$. If $(T - \lambda' X)^k$ divides $h$, then $\Theta_{\lambda'}^k$ divides $h(t^2, x_0^5)$. For the converse, write $h = (T - \lambda' X)^m g$ with $g$ not divisible by $T - \lambda' X$, so $g(\lambda', 1) \ne 0$, and let $\Theta_{\lambda'}^k$ divide the part, with $m < k$. Then $\Theta_{\lambda'}$ divides $g(t^2, x_0^5)$. The polynomial $\Theta_{\lambda'}$ is irreducible, since $\lambda' \ne 0$ and the exponent $5$ is odd, and $x_0 \notin (\Theta_{\lambda'})$. Modulo $\Theta_{\lambda'}$ we can set $t^2 = \lambda' x_0^5$, and $g(\lambda' x_0^5, x_0^5) = x_0^{5 \deg g} g(\lambda', 1)$ is not $0$ in the domain $k[x_0, t]/(\Theta_{\lambda'})$. This is a contradiction. Finally the spans add in a product of binary forms, and $(T - \lambda' X)^k$ has the span $k$ in $T$ and in $X$. Since $T = t^2$ and $X = x_0^5$, the spans are at least $2k$ in $t$ and $5k$ in $x_0$. The last sentence holds because the translation terms join the same groups. $\square$

So a breaker cannot come from one monomial. It needs a group with a factor $(x_2 - \lambda' x_0)^k$, and by (4) this factor comes from a factor $\Theta_{\lambda'}^k$ one cycle before. For the breaker $(7, 4, 5)$ at $N_2$ of $V$: $i = 6$, $n = 16$ and $b = 4$, so $k = \lceil (54 - 32 - 16)/3 \rceil = 2$. This is why $V$ uses $\Theta^2$.

**Example 3.51.11 (the groups of $\Theta^2$ in $V$).** Let $\lambda = 1$ at $\xi_0$ and $\lambda' = 1$ at $N_2$, so $t = x_2 - x_0$ and $\Theta = \Theta_1 = t^2 - x_0^5$. Write the new term of $V$ as
$$x_0^3 x_1^4 x_2^4\, \Theta^2 = x_1^4 \sum_{j=0}^{4} \binom4j\, x_0^{7-j} t^j\, \Theta^2 ,$$
since $x_2 = t + x_0$. Here $\binom4j \equiv 1, 1, 0, 1, 1 \pmod 3$. The part $x_0^{7-j} t^j \Theta^2$ is quasi-homogeneous of degree $34 + 3j$ for the weights $(2, 5)$. By Lemma 3.51.3 (2) with $i = 6$ and $b = 4$, the monomials $x_0^{7-j} t^{j+4}$, $x_0^{12-j} t^{j+2}$ and $x_0^{17-j} t^j$ go to $(5 + j, 4, 7 + 2j)$, $(6 + j, 4, 6 + 2j)$ and $(7 + j, 4, 5 + 2j)$. So, ignoring the translations, the part goes to the group
$$x_0^{5+j} x_1^4 x_2^{5+2j} (x_2 - x_0)^2$$
of $a_6$ at $N_2$, of total degree $16 + 3j$, for $j = 0, 1, 3, 4$. For $j = 0$ this is the group $(16, 4)$, and it contains the breaker $(7, 4, 5)$, with $\kappa = \frac32$. The other monomials of these groups have $\kappa \ge \frac53$. The factor $(x_2 - x_0)^2$ is the factor of Proposition 3.51.10 (4) with $k = 2$, so the pieces $0$ and $1$ of these groups vanish at the $\lambda$-point of $N_2$ with $\lambda' = 1$. The translations do not change this. The translation at $N$ and at $N_3$ is $\varphi = c\, y_0 y_1$, and by (T) its terms in $a_6$ are $a_5 \varphi$, $a_3 \varphi^3$, $a_2 \varphi^4$ and $\varphi^6$. On the branch, $a_2$ is the transform of $A_9$ and has the $x_1$-exponent $1$, and by (T) every monomial of $a_3$ has the $x_1$-exponent at least $2$ and every monomial of $a_5$ at least $4$, since the steps (b), (c) and (d) keep the $x_1$-exponent. So the $y_1$-exponents of the four terms are at least $5$, and none of them has the $y_1$-exponent $4$. This is [P] given (H) on the two cycles, and (H) is [C] (Theorem 3.51.13).

**Lemma 3.51.12 (the initial-form obstruction).** Let $p$ be an odd prime, let $\xi$ be a start, and let $N$ be its $\lambda$-point. Let $x^e$ be a monomial of $a_i$ with $|e| = 2i$, and put $b = e_1$. Suppose that the coefficient of $y_0^i y_1^b$ in the simultaneously prepared $a_i$ at $N$ is not $0$. For example, this holds if $p_{2i,b}(1, \lambda) \ne 0$ and the translation at $N$ does not change this coefficient. Then $\delta(N) \le 1 + b/i$. So if $\xi \to N$ rises, then $b/i > \omega(\xi)$. [P]

*Proof.* The piece $0$ of $P_{2i,b}$ is $p_{2i,b}(1, \lambda)\, y_0^i y_1^b$, of slope $1 + b/i$. So $\delta(N) \le 1 + b/i$. A rise needs $\delta(N) > \tau \ge \omega(\xi) + \mu_0(N) \ge \omega(\xi) + 1$, since $\mu_0(N) \ge \delta(\xi) - 1 = 1$. $\square$

At $R$ in $V$ the initial form has, besides $2F$ in $a_3$ and $F^2$ in $a_6$, the monomials $x_0^2 x_1^7 x_2^3$ and $x_0^4 x_1^4 x_2^4$ in $a_6$ [C]. Their values of $b/i$ are $\frac76 = \omega(R)$ and $\frac23$. They give the slopes $\frac{13}6$ and $\frac53$ at the $\lambda$-points, and $\delta = \frac53$ at the $\lambda$-points of $R$ [C].

### A second rise to 7/3, and the echo of P

**Theorem 3.51.13 (the germ $V$).** Let $p = 3$, $k = \mathbb F_3$, $E = \{0, 2\}$ and $V = W_9 + x_0^3 x_1^4 x_2^4\, \Theta^2$. Take $\lambda = 1$ at $\xi_0$ and $\lambda' = 1$ at $N_2$. The rule has the branch below, through the two cycles $\xi_0 \to N \to N_0 \to N_1 \to N_2$ and $N_2 \to N_3 \to N_4 \to N_5 \to R$. At each point the center is the unique center of the rule, and each point is an $\mathbb F_3$-rational point of multiplicity $6$.

| point | step to it | $\delta$ | $\mu$ | $\omega$ | $E$ | center of the rule | translation |
|---|---|---|---|---|---|---|---|
| $\xi_0$ | | $2$ | $(\frac15, \frac12, \frac12)$ | $\frac{13}{10}$ | $\{0,2\}$ | the point | none |
| $N$ | (a), $\lambda = 1$ | $\frac73$ | $(1, \frac12, 0)$ | $\frac43$ | $\{0\}$ | $V(z, y_0)$ | $c = 1$ |
| $N_0$ | (b) | $\frac43$ | $(0, \frac12, 0)$ | $\frac43$ | $\{0\}$ | the point | none |
| $N_1$ | (c) | $\frac85$ | $(\frac13, \frac12, 0)$ | $\frac{19}{15}$ | $\{0\}$ | the point | none |
| $N_2$ | (d) | $2$ | $(\frac13, \frac12, \frac35)$ | $\frac{16}{15}$ | $\{0,2\}$ | the point | none |
| $N_3$ | (a), $\lambda' = 1$ | $\frac73$ | $(1, \frac12, 0)$ | $\frac43$ | $\{0\}$ | $V(z, y_0)$ | $c = 2$ |
| $N_4$ | (b) | $\frac43$ | $(0, \frac12, 0)$ | $\frac43$ | $\{0\}$ | the point | none |
| $N_5$ | (c) | $\frac32$ | $(\frac13, \frac12, 0)$ | $\frac76$ | $\{0\}$ | the point | none |
| $R$ | (d) | $2$ | $(\frac13, \frac12, \frac12)$ | $\frac76$ | $\{0,2\}$ | the point | none |

1. The steps $\xi_0 \to N$ and $N_2 \to N_3$ are $(1,1,1)$ rises. The step $\xi_0 \to N$ has $\sigma = \frac{12}5$, $\tau = \frac{23}{10}$ and the gap $\frac1{10}$. The step $N_2 \to N_3$ has $\sigma = \frac73$, $\tau = \frac{31}{15}$ and the gap $\frac4{15}$.
2. At $N_2$, $\delta(\mathbb 1_{12}) = \frac32$, and the only breaker is $(7, 4, 5)$ in $a_6$. At $N_2$ both values $\lambda' = 1$ and $\lambda' = 2$ give a rise. At $\xi_0$ only $\lambda = 1$ gives a rise: for $\lambda = 2$ the point $N$ has $\delta = \frac{13}6$ and $\omega = \frac76$.
3. The point $R$ has the same $(\delta, \mu, \omega, E)$ as the points from which the second rise of $W$ starts. Over $R$, the $\lambda$-points have $\delta = \frac53$ and $\omega = \frac23$, the origin of the chart of $x_0$ has $\omega = \frac56$, and the origin of the chart of $x_2$ has $\omega = 1$. No child of $R$ has $\omega > \frac76$. At $R$ the breakers are $(4, 4, 4)$ and $(5, 5, 4)$.
4. The full tree of the rule from $\xi_0$ is complete in each of the conventions of Proposition 3.51.15 (1), with $1$ rise in the phase $0$, $2$ rises in the phase $1$ and none in the phase $2$. The two branches with two rises are the two values of $\lambda'$ at $N_2$. So no branch of $V$ has three rises.

[C]

The theorem rests on three independent computations of the branch and two of the tree.

- *Branch, first method.* A program of note 114 that uses only the reference code of note 113a: the preparation by the vertex criterion, the rule with the full list of candidates, and $466$ translations by brute force at each of the $9$ points. No translation raises a slope $\delta_z(w)$.
- *Branch, second method.* Two programs of note 114 on the code of note 86, one that follows the branch and one that computes the shadow.
- *Branch, third method.* A program of note 114a, written from the definitions for any odd $p$. At each of the $9$ points it tries $566$ translations: each monomial of degree $1$ to $6$ with each nonzero coefficient, and $400$ random sums of $2$ or $3$ such terms. None raises a slope of the seven weights.
- *The hypothesis (H).* A program of note 114 lists the translations on the branch: one at $N$, one at $N_3$, and none at the other points. A second program of note 114 confirms the one translation at $N_3$, and the program of note 114a finds the same.
- *Tree, first method.* The shadow program of note 114 gives a complete tree of $520$ nodes, in its own convention, with the rises $1, 2, 0$ in the phases $0, 1, 2$.
- *Tree, second method.* The tree program of note 114a, in four conventions (Proposition 3.51.15 (1)).

All methods give the table. The largest gaps of the $\lambda$-steps per phase depend on the set of steps (Definition 3.51.1 (5)). Over the $\lambda$-steps from nodes with $\delta \in \mathbb Z$, they are $\frac1{10}$, $\frac4{15}$ and $-\frac13$ in the phases $0$, $1$, $2$. Over all $\lambda$-steps, they are $\frac1{10}$, $\frac4{15}$ and $0$. The phase-2 gap $0$ is at a $\lambda$-step from a node with $\delta = \frac76$, where no rise is possible by Theorem 3.40.6. The germ $W_9$ alone has at most one rise on each branch (Proposition 3.51.15 (3)). So the term $x_0^3 x_1^4 x_2^4 \Theta^2$ makes the second rise: it adds the breaker at $N_2$ (Example 3.51.11).

**Proposition 3.51.14 (the echo of $P$).** Let $p = 3$, let $\xi$ be a start with $a_1 = a_4 = 0$, and let the translation at its $\lambda$-point be $z' \mapsto z' - \varphi$ with $\varphi = c\, y_0 y_1$.

1. The coefficient of $y_0^7 y_1^7$ in $a_6$ after the translation is
$$\gamma = [a_6]_{770} - c\, [a_5]_{660} - c^3 [a_3]_{440} + c^4 [a_2]_{330},$$
where $[a_i]_f$ is the coefficient of $y^f$ in $a_i$ at the $\lambda$-point before the translation. More generally, if the cycle satisfies (H), the piece $0$ of a monomial $x^e$ of $a_i$ contributes, through the term $a_i (-\varphi)^{6-i}$, to the coefficient of the monomial $(|e| + e_1 - 3i,\ e_1 + 6 - i,\ |e| + 2e_1 - 4i)$ of $a_6$ at the next start. [P]
2. Apply (1) at $N_2$ of a branch as in Theorem 3.51.13, so that the $\lambda$-point is $N_3$ and the next start is $R$. If $\gamma \ne 0$ and the cycle from $N_2$ satisfies (H), then $a_6$ at $R$ contains $\gamma\, x_0^2 x_1^7 x_2^3$. So $\mu_2(R) \le \frac12$, and at a $\lambda$-point of $R$ the piece $0$ of this monomial is $\gamma \lambda^3 y_0^6 y_1^7$, of slope $\frac{13}6$. If also $\delta(R) = 2$, $\mu_0(R) = \frac13$, and the coefficient of $y_0^6 y_1^7$ in the simultaneously prepared $a_6$ at the $\lambda$-point is not $0$, then $\tau \ge \frac{13}6 \ge \delta$ at the $\lambda$-point, and the $\lambda$-point does not rise. [P]
3. In $V$ and in $U$, before the translation at $N_3$, $[a_6]_{770} = 0$, $[a_5]_{660} = 1$ and $[a_3]_{440} = [a_2]_{330} = 0$, and $c = 2$. So $\gamma = -2 = 1$ in $\mathbb F_3$. The term $[a_5]_{660}$ is the piece $0$ of the monomial $x_0^2 x_1^6 x_2^3$ of $a_5$ at $N_2$, the image of $P$ (Example 3.51.4 (2)). At $R$, $a_6$ contains $x_0^2 x_1^7 x_2^3$ with the coefficient $1$, and $a_5$ contains $x_0^2 x_1^6 x_2^3$. [C]

*Proof.* (1) By (T), $a_6^{(-\varphi)} = a_6 - a_5 \varphi - a_3 \varphi^3 + a_2 \varphi^4 + \varphi^6$, and $\varphi^{6-i} = c^{6-i} (y_0 y_1)^{6-i}$. So the term with $a_i$ contributes to $y_0^7 y_1^7$ only through the monomial $(i + 1, i + 1, 0)$ of $a_i$, and $\varphi^6 = c^6 y_0^6 y_1^6$ does not contribute. This gives $\gamma$. For the second claim, the piece $0$ of $x^e$ is a multiple of $(|e| - i, e_1, 0)$ in $a_i$. Times $\varphi^{6-i}$ it gives $f = (|e| - 2i + 6,\ e_1 + 6 - i,\ 0)$ in $a_6$, with $|f| = |e| + e_1 - 3i + 12$. By (H) the next three steps apply (3.51.1) with $i = 6$, and this gives the monomial of the claim.

(2) The map (3.51.1) with $i = 6$ sends $(7, 7, 0)$ to $(2, 7, 3)$. By (H) and the injectivity of (3.51.1), the coefficient of $(2, 7, 3)$ in $a_6$ at $R$ is $\gamma$. Its value for $e_2$ is $\frac36 = \frac12$, so $\mu_2(R) \le \frac12$. At a $\lambda$-point of $R$, $(2, 7, 3)$ goes to $y_0^6 y_1^7 (\lambda + y_2)^3$, with the piece $0$ equal to $\lambda^3 y_0^6 y_1^7$ and of slope $\frac{13}6$. So $\delta \le \frac{13}6$ at the $\lambda$-point under the last hypothesis. Also $\omega(R) = 2 - \mu_0(R) - \mu_2(R) \ge 2 - \frac13 - \frac12 = \frac76$, and $\tau \ge \omega(R) + 1 \ge \frac{13}6$ as in the proof of Theorem 3.51.6 (3). A rise needs $\delta > \tau$.

(3) The program of note 114 computes the coefficients with the code of note 86, and a second program uses only the reference code of note 113a. The program of note 114a gives the same values. $\square$

So the monomial $P$, which makes the second rise of $W$ possible (Theorem 3.44.6), leaves through the translation at the second rise the monomial $x_0^2 x_1^7 x_2^3$ at $R$. We call it the *echo* of $P$. By Example 3.51.4 (2) and (3), the piece $0$ of $G_1$ and the term $c\, a_5$ of the translation meet at the same exponent $(7, 7, 0)$ of the $\lambda$-point. At the first rise they cancel (Theorem 3.44.6). At the second rise only the term of $a_5$ is there, and it stays.

The germ $U$ shows the effect [C]. Its branch follows the table of Theorem 3.51.13 to $R$, and at $R$ it has $(\delta, \mu, \omega) = (2, (\frac13, \frac16, \frac12), \frac76)$ and the breakers $(11, 1, 8)$ and $(5, 5, 4)$. The only monomial with $u_2 = \frac12$ is the echo $(2, 7, 3)$. The echo and $(5, 5, 4)$ both have the $\lambda$-slope $\frac{13}6$, and the $\lambda$-points of $R$ have $\delta = \sigma = \tau = \frac{13}6$. So the gap at $R$ is $0$ exactly. If we delete the echo at $R$, then $\mu_2(R) = \frac35$ from $(2, 6, 3)$ in $a_5$, $\omega = \frac{16}{15}$, $\tau = \frac{31}{15}$ and $\sigma = \frac{13}6$, so the gap would be $\frac1{10}$. The monomial $P$ cannot simply be removed: without $P$ the branch reaches $N_2$ with the gap $0$ (research note 113, Proposition 113.13; compare Proposition 3.44.11 and Remark 3.44.12). So on this route a third rise at a $\lambda$-point of $R$ needs $\gamma = 0$, that is, a cancellation of $c\, [a_5]_{660}$ by the other terms of (1) at $N_3$, and a breaker at $R$ at the same time (Lemma 3.51.9). We know no such germ [O].

### What the computer shows

**Proposition 3.51.15 (checks by computation).** The following are exact computations over $\mathbb F_3$ at rational points [C]. A tree follows all $\mathbb F_3$-rational points of multiplicity $6$ and all $\nu$. "Ties: all" follows every tied center of Definition 4.4.5 (2) and (3), and "ties: rule" only the tie-break of (3). "$\omega = 0$: stop" counts a node with $\omega = 0$ but does not expand it, since Theorem 4.4.13 of Volume 7 applies there.

1. *The trees of note 114a.* All trees in the table are complete. The gaps are the largest values of $\sigma - \tau$ per phase, first over the $\lambda$-steps from nodes with $\delta \in \mathbb Z$, then over all $\lambda$-steps. "None" means that the phase has no $\lambda$-step from a node with $\delta \in \mathbb Z$.

| germ | ties | $\omega = 0$ | nodes | rises per phase | gaps, $\delta \in \mathbb Z$ | gaps, all $\lambda$-steps |
|---|---|---|---|---|---|---|
| $V$ | all | expand | $715$ | $1, 2$ | $\frac1{10}, \frac4{15}, -\frac13$ | $\frac1{10}, \frac4{15}, 0$ |
| $V$ | all | stop | $563$ | $1, 2$ | $\frac1{10}, \frac4{15}, -\frac13$ | $\frac1{10}, \frac4{15}, 0$ |
| $V$ | rule | expand | $526$ | $1, 2$ | $\frac1{10}, \frac4{15}, -\frac13$ | $\frac1{10}, \frac4{15}, 0$ |
| $V$ | rule | stop | $469$ | $1, 2$ | $\frac1{10}, \frac4{15}, -\frac13$ | $\frac1{10}, \frac4{15}, 0$ |
| $W_7$ | all | expand | $35682$ | $8, 2$ | $\frac16, \frac1{10}$, none | $\frac16, \frac1{10}, -\frac13$ |
| $W_7$ | rule | expand | $1559$ | $8, 2$ | $\frac16, \frac1{10}$, none | $\frac16, \frac1{10}, -\frac13$ |
| $W_8$ | all | stop | $82309$ | $10$ | $\frac16, 0$ | $\frac16, 0$ |
| $W_8$ | rule | expand | $2165$ | $10$ | $\frac16, 0$ | $\frac16, 0$ |
| $W_9$ | all | stop | $305281$ | $12$ | $\frac16, \frac13$ | $\frac16, \frac13$ |
| $W_9$ | rule | expand | $2897$ | $12$ | $\frac16, \frac13$ | $\frac16, \frac13$ |
| $W_{11}$ | rule | expand | $5098$ | $16$ | $\frac16, \frac13$ | $\frac16, \frac13$ |
| $W_{13}$ | rule | expand | $7690$ | $20$ | $\frac16, \frac13$ | $\frac16, \frac13$ |
| $Q_1 + P z$ | rule | expand | $2277$ | $10, 2$ | $\frac16, \frac1{10}$, none | $\frac16, \frac1{10}, -\frac13$ |
| $S_3$ | rule | expand | $2040$ | $8, 2$ | $\frac7{30}, \frac1{10}$, none | $\frac7{30}, \frac1{10}, -\frac13$ |
| $S_3$ | all | stop | $68562$ | $8, 2$ | $\frac7{30}, \frac1{10}$, none | $\frac7{30}, \frac1{10}, -\frac13$ |
| $U$ | all | stop | $1396$ | $1, 4$ | $\frac1{10}, \frac4{15}, 0$ | $\frac1{10}, \frac4{15}, 0$ |
| $U$ | rule | expand | $1459$ | $1, 4$ | $\frac1{10}, \frac4{15}, 0$ | $\frac1{10}, \frac4{15}, 0$ |

The numbers of nodes depend on the convention. The shadow program of note 114 uses its own convention and gives $520$ nodes for $V$, $2103$ for $W$, $2620$ for $Q_1 + P z$, $2356$ for $S_3$, and $4405$, $8202$ and $13851$ for $W_9$, $W_{11}$ and $W_{13}$. The counts of Proposition 3.44.14 (1) are in this convention. In every convention the numbers of rises per phase agree.
2. *The rises.* In each tree of (1), no rise starts at a node with $\omega = 0$, and every rise is a $(1,1,1)$ rise. The values of $\omega$ at the starts of the rises are $\frac{13}{10}$, $\frac{17}{15}$ or $\frac76$ in the phase $0$ and $\frac{16}{15}$ in the phase $1$. The largest value of $\delta(\eta)$ over the point steps $\xi \to \eta$ from a start is $\frac83$, at the origin of the chart of $x_0$. The largest value at the $\lambda$-points, and also at the steps that rise, is $\frac73$. So the repaired (C) holds in these trees, and the unrepaired form fails at the origin of the chart of $x_0$. The hypotheses (H) and (C) hold on all the branches with two rises in these trees and on the branches of $V$ and $U$.
3. *The family $W_N$.* The phase $0$ of the tree of $W_N$ has $2N - 6$ rises for $N = 7, 8, 9, 11, 13$: two at the root and two at each loop start $m = 1, \dots, N - 4$ of Volume 7, Proposition 4.4.16. For $N = 8, 9, 11, 13$ these are all the rises of the tree, and no branch has two rises. The tree of $W_7$ has $10$ rises: $8$ in the phase $0$ and $2$ in the phase $1$. In $W_9$, $W_{11}$ and $W_{13}$ the phase $1$ has a $\lambda$-step with the gap $\frac13$ but no rise.
4. *The germ $U$.* Its tree has four branches with two rises. On two of them the second rise is at the depth $4$, to $\delta = \frac73$ with the gap $\frac4{15}$. On the other two it is at the depth $9$, to $\frac{13}6$ with the gap $\frac1{10}$. No branch has three rises.
5. *The initial forms.* At the starts of the rises of $V$, $W$ and $S_3$, and at the loop starts $1$, $2$ and $3$ of $W$, the initial form has $a_3 = \pm F$ and $a_6 = F^2$ in the degree $2i$, so it is the initial form of $(z^3 \pm F)^2$. This is one method of note 114. Note 114a checked it by computation at $N_2$ and $R$ of $V$, and by hand at the loop starts with $a \ge 2$ (Volume 7, Proposition 4.4.16). The other starts are not checked again.
6. *The searches of note 114, one method.* A design program tried, for $i = 6$, $r = 2, 3, 4$ and $\lambda_2 = 1, 2$, the $2142$ terms $x^{(\alpha, \beta, m)} \Theta_{\lambda_2}^r$ of each $r$, with $\alpha \le 16$, $\beta \le 6$ and $m \le 8$, in two cycles of Lemma 3.51.3 with no translation. It found $8$ terms that keep every slope of the branch of $V$ and give a breaker at $N_2$, and $90$ that give a breaker at $R$. No term does both. Then for each of the $8 \times 91 = 728$ pairs, with the second term among the $90$ or absent, added to $W_9$, a program followed the $8$ steps of the branch of $V$ and then ran the tree. For $667$ pairs the prefix has fewer than two rises. The other $61$ pairs all have the first term $x_0^2 x_1^2 x_2^3 \Theta^4$. All $61$ trees reach the phase $2$ with the gap $0$, none reaches the phase $3$, and all stop at the cap of $3000$ nodes and $20$ s. The germ $U$ is one of them, and its tree is complete in (1). A third program tried $1800$ random perturbations of $V$ by two terms $c\, x^\alpha (x_2 - \lambda x_0)^m$, with the prefix of the branch to $R$ or to $N_2$, and with a cap on each tree. One trial has a phase-2 gap above the threshold of the search, and it is $V_t$. The tree of $V_t$ has $666$ nodes and is incomplete at $2$ nodes, where the polynomials exceed the cap. Its largest phase-2 gap is $\frac{13}{30}$, but no step of the phase $2$ rises. Note 114a did not repeat these searches.
7. *The case $p = 5$, note 114, one method.* The analogue $W_5'$ of $W$, with $F = x_0 x_1^5 x_2^4$ in $a_5$, $F^2$ in $a_{10}$ and analogues of $P$ and $G_1$, rises at the root, with $\omega$ from $\frac{107}{90}$ to $\frac65$ and $\delta' = \frac{11}5$. After the steps (b), (c) and (d) it reaches $(\delta, \mu, \omega) = (\frac85, (\frac15, \frac12, \frac13), \frac{16}{15})$, as Proposition 3.51.5 predicts, and there the rule takes the curve $V(z, x_1, x_2)$, since $\delta(\mathbb 1_{12}) = \frac75$. So the cycle stops. Another germ $T_5$ has a complete tree of $484$ nodes, with the largest phase $1$. The tree of $W_5'$ is incomplete at $1354$ nodes, with the largest phase $1$. In $150$ perturbations of each germ the largest phase is $0$ or $1$. So no branch with two rises was found for $p = 5$.

The trees of (1) come from the tree program of note 114a, and the counts of rises agree with the shadow program of note 114. The reference code of note 113a has a slip in its curve blowup: it drops the components of $E$ in the center from the new boundary also at the origin of the chart. This does not change the results, because the branches above take a curve center only at the last step.

### Where the question stands

**Question 3.51.16 (Direction B).** Along every branch of Rule 61.9', does the value of $\omega$ at the start of a rise decrease strictly from one rise to the next? [O]

Section 3.56 gives partial results on this question: a proof of the decrease for one pair of rises under hypotheses on the climb, the bound under a positive answer, and the computed evidence.

If the answer is yes, then for $p = 3$ the number of rises on a branch is at most $60\, \omega_1$, where $\omega_1$ is the value of $\omega$ at the start of the first rise. Indeed $\omega \in \frac1{60}\mathbb Z$ (Remark 4.4.3 of Volume 7), and no rise starts at $\omega = 0$ (Theorem 4.4.13 of Volume 7). A bound in terms of $\delta(\xi_0)$ would also need a bound on $\omega_1$. The data are few [C]. The computed branches with two rises are $12$ branches from the five germs $W_7$, $V$, $Q_1 + P z$, $S_3$ and $U$: two branches each in the first four, for the two values of $\lambda'$, and four in $U$. The values are $\frac{13}{10} \to \frac{16}{15}$ for $W_7$, $V$, $Q_1 + P z$ and $U$, and $\frac76 \to \frac{16}{15}$ for $S_3$. All of them come from the W cycle. At $R$ of $V$ the value is $\frac76 > \frac{16}{15}$, and no point over $R$ rises, so $V$ agrees with the question.

The other candidates of Direction B fail on the same branches. The table gives the data on the branches of $W$, $V$ and $S_3$.

| candidate | first rise | second rise | at $R$ (no rise) | verdict |
|---|---|---|---|---|
| $\delta$ before the rise | $2$ | $2$ | $2$ | $\delta$ returns to $2$ |
| denominator of $\omega$ | $10$ | $15$ | $6$ | not monotone |
| integers in the window | $0$ | $0$ | $0$ | always $0$ in the cycle (Corollary 3.51.8) [P] |
| gap $\sigma - \tau$ | $W$, $V$: $\frac1{10}$; $S_3$: $\frac7{30}$ | $W$, $S_3$: $\frac1{10}$; $V$: $\frac4{15}$ | $U$: $0$ | not monotone |
| $\mu_0$ at the start | $\frac15$ | $\frac13$ | $\frac13$ | goes up, then stays |
| initial form at the start | $(z^3 + cF)^2$ | $(z^3 + cF)^2$ | extra $(2,7,3)$, $(4,4,4)$ | not used up |

The point $R$ has the same $(\delta, \mu, \omega, E)$ as the loop starts of $W$ that rise, but $R$ does not rise. So these slope data alone do not decide a rise. The extra initial monomials at $R$ block a rise by Lemma 3.51.12.

**Remark 3.51.17 (Remark 3.30.21 after this section).** The question of Remark 3.30.21 stays open [O]: no bound on the number of rises on a branch is proved, and no germ with three rises is known. The largest number of rises on a computed branch is still $2$ [C]. The results of this section bound the rises only inside the W cycle, under (H) and (C) (Theorem 3.51.6 and Corollary 3.51.7). They say nothing about a branch that leaves the cycle and comes back to a start later. A family of germs with $k$ rises for every $k$ and the same $(\delta, |E|)$ at the root would answer Remark 3.30.21 in the negative, but it would not refute Conjecture 4.4.6 of Volume 7, since each branch could still be finite. Volume 7, Proposition 4.4.16, shows that the runs between the rises are not bounded by the slope data at the root: the germs $W_N$ have the same $(\delta, \mu, \omega, E)$ at the root for all $N \ge 5$, and an $\omega$-constant run of $5N - 6$ steps. These runs are finite by Theorem 4.5.21 of Volume 7. So a proof of Conjecture 4.4.6 through "a bounded number of rises and runs of bounded length" cannot bound the length by the slope data. It needs a termination argument for the runs that uses more, in the style of the pair $(\omega, \ell)$ of Corollary 4.5.10 of Volume 7.

### The place on the map

The section belongs to the track M2 of Section 2.5. The main statement of the track is Conjecture 4.4.6 of Volume 7 (node SG0000009T), which is open. The open entry of the track is the bound on the rises of Remark 3.30.21. The section adds partial bounds for the W cycle [P], a second germ with two rises [C], and a named obstruction to a third rise. It uses the termination at $\omega = 0$, Theorem 4.4.13 of Volume 7 (node SG0000009R), to exclude rises at $\omega = 0$. Its loop of $W_N$ is stated and proved in Volume 7, Proposition 4.4.16, next to the period-5 mechanism of Proposition 4.4.14 (node SG0000009S). The loop is a toric branch with boundary $\{0, 2\}$, so it is finite by Theorem 4.5.21 of Volume 7 (node SG000000CR). The new statements of this section have no nodes yet.

### What is open

1. The question of Remark 3.30.21: a bound on the number of rises on a branch by a function of $\delta(\xi_0)$ and $|E(\xi_0)|$, or a germ with an unbounded number. A first step is a germ with three rises. On the route of this section it needs $\gamma = 0$ in Proposition 3.51.14 and a breaker at $R$ at the same time. Section 3.62 shows that, under its hypotheses, $\gamma = s'\lambda'^3\pi$ at the second rise, so this needs $s'\pi = 0$ (Theorem 3.62.4 and Corollary 3.62.7). Section 3.63 proves a partial bound: every rise except the last one has $\delta(\xi') > \delta(\xi)$, so under the cap $\delta \le 2$ a branch has at most one rise (Theorem 3.63.6). Section 3.64 shows that $s' \ne 0$ at a second rise at a rational point (Corollary 3.64.2), so on this route a third rise needs $\pi = 0$, and it gives branches with two rises and $\pi = 0$ on which the route stops before the next start (Propositions 3.64.8 and 3.64.9) [C]. Section 3.65 proves the stop at the point $7$ under hypotheses (Theorem 3.65.5), and with one more term the route passes the point $7$ and closes the second cycle, with $\delta(\xi_2) < 2$ and no rise at the children of $\xi_2$ [C].
2. Question 3.51.16.
3. Theorem 3.51.6 and Corollary 3.51.7 without (H) and (C), and for branches that leave the W cycle.
4. The case $p \ge 5$: a germ in which the rule takes the $p - 3$ extra chart origins of Proposition 3.51.5, and a germ with two rises. Section 3.61 gives a germ $W_5$ with two rises for $p = 5$, with one more chart origin in the place of the $p - 3 = 2$ extra ones (Propositions 3.61.1 and 3.61.3).
5. Many trees of the searches are incomplete (the pairs, the perturbations, $V_t$ and $W_5'$), so their counts are lower bounds. The searches of Proposition 3.51.15 (6) and (7) have one method only.
6. Other base coordinates, and points that are not rational. The rule depends on the free coordinate $x_1$ through the curves $V(z, x_0, x_1)$ and $V(z, x_1, x_2)$, and all branches and trees here use the chart coordinates.

### Exercises

1. Check the expansion of $\Theta^2$ over $\mathbb F_3$ and the eight monomials of the new term of $V$.
2. Check the composite (3.51.1) from the maps of the steps (b), (c) and (d), and the inverse of $T$ in Lemma 3.51.3 (1).
3. Show that the only fractions $\frac mi$ with $1 \le i \le 6$ in the interval $(\frac{20}9, \frac73]$ are $\frac94$ and $\frac73$.
4. For $p = 5$, $\lambda = 1$ and $c = 1$, compute the result of Proposition 3.51.5 and its least slope $\frac85$. Then do the two extra blowups at the origin of the chart of $x_2$.
5. For $W$ at $\lambda \in \mathbb F_3^*$, with $c = 1$, compute $\gamma$ of Proposition 3.51.14 (1) at $N$. Show that $\gamma = \lambda^3 - \lambda^4$, and compare with Remark 3.44.9.
6. In Example 3.51.11, compute the four groups and their values of $\kappa$. Then show that for $\lambda' = 2$ the factor $(x_2 - 2x_0)^2$ does not divide the group $(16, 4)$.
7. Let $x^e$ be a breaker that is a fixed point of $T$ for some $r$. Show that $\Lambda(e) < 2$, and find all such $e$ for $i = 6$.

### Status

The results are new in research note 114, which continues research note 113 on the track M2. Before this section was written, research note 114a, the task R4 of tamnd/singularity#362, checked note 114 by hand and with its own programs, written for any odd $p$ from the definitions. It did not use the programs of note 114, and it compared the outputs only at the end. It checked the proofs of Lemma 114.1 to Lemma 114.8 and of Propositions 114.2 and 114.10, the germ $V$ of Theorem 114.9, the loop of Proposition 114.11 and the candidate of Direction B. Here these are Lemmas 3.51.3, 3.51.9 and 3.51.12, Propositions 3.51.5, 3.51.10 and 3.51.14, Theorem 3.51.6, Corollaries 3.51.7 and 3.51.8, Theorem 3.51.13 and Question 3.51.16. The loop is Proposition 4.4.16 of Volume 7. The check found the results correct, with fourteen fixes, which this section and Volume 7 apply. (1) The tree of $W_7$ has $10$ rises, not $2N - 6 = 8$; the value $2N - 6$ counts the phase $0$ (Proposition 3.51.15 (3)). (2) "At most one rise on each branch" is computed for $N = 8, 9, 11, 13$ only, and it is stated so. (3) The loop of $W_N$ is a toric branch with boundary $\{0, 2\}$, so it is finite by Theorem 4.5.21 of Volume 7. (4) The loop answers the first question of item 3 of the open list of Volume 7, Section 4.4, and it is compared with Proposition 4.4.14 and Example 4.4.15 there. (5) The hypothesis (H) includes "prepared at $N$", and Theorem 3.51.6 does not assume a rise (Definition 3.51.2). (6) The hypothesis (C) is restricted to rising steps, because the origin of the chart of $x_0$ over a start has $\delta = \frac83$ (Definition 3.51.2 and Proposition 3.51.15 (2)). (7) Proposition 3.51.10 (3) and (4) take the terms of the translation into account. (8) The node counts are given with their conventions (Proposition 3.51.15 (1)). (9) Lemma 3.51.9 (2) treats the case $\mu_1 = 1$. (10) The Setting quotes Definition 4.4.5 of Volume 7, including the divisorial step for each $k$ and the monomial step. (11) The gaps are given over two sets of $\lambda$-steps (Definition 3.51.1 (5) and Proposition 3.51.15 (1)). (12) The value $\omega = \frac76$ holds at the points $1$ to $5N - 5$, that is, for $5N - 6$ steps, and the loop has $5N - 3$ steps (Volume 7, Proposition 4.4.16). (13) The bound of Question 3.51.16 is $60\, \omega_1$, and the five germs and the $12$ branches are named. (14) Corollary 3.51.7 no longer names a rise to $\frac{11}5$ on the branches of $W$, $Q_1 + P z$ and $S_3$, whose rises go to $\frac73$ and $\frac{13}6$. Following items 1, 2, 5, 6 and 7 of the list of what the handbook needs in note 114a, Theorem 3.51.13 is [C] with three methods for the branch and two for the tree, Proposition 3.51.14 is [P] in (1) and (2) and [C] in (3), Theorem 3.51.6 and Corollary 3.51.7 are [P] with the repaired (H) and (C), Question 3.51.16 is [O], and Remark 3.51.17 keeps Remark 3.30.21 open. Note 114a also gave the second, independent tree of $W$ that item 4 of the open list of Section 3.44 asked for (Proposition 3.51.15 (1)). The check did not repeat the searches of Proposition 3.51.15 (6) and (7), the tree of $V_t$, other base coordinates, or points that are not rational. The map has nodes for Theorem 4.4.13, Proposition 4.4.14, Conjecture 4.4.6 and Theorem 4.5.21 of Volume 7, which this section uses, and no nodes yet for its new statements. The exponent computations of Lemma 3.51.3 are in Lean, in `Singularity/Invariant/EchoIdentities.lean` (the declarations named at the lemma). No other statement of this section has a Lean proof. An outside expert has not yet read the result.

### Notes and references

The results are in research notes 114 and 114a, which continue Sections 3.30, 3.38, 3.40, 3.42 and 3.44, Volume 7, Sections 4.4 and 4.5, and research notes 113 and 113a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the solvable vertices are those that the preparation removes.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

The W cycle in exponents, the breakers, the germs $V$ and $U$ and the echo are new. Research note 114 does not know a source for them.
