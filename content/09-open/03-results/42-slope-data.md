---
title: What the slope data prove about the rises
nodes: [SG0000009K, SG0000009M, SG0000009R, SG0000009T, SG000000CX]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What the slope data prove about the rises

This section reports the forty-second research result. It is from the track M2 (tamnd/singularity#287), and it works on the task V3 of tamnd/singularity#354. The target is again Conjecture 3.34.12: along each branch of Rule 61.9', the residual slope $\omega$ goes up at most once. The conjecture is not proved here, and Section 3.44 shows that it is false (Theorem 3.44.6). The section proves what the *slope data* $(\delta, \mu, \omega, E)$ of the points of a branch say about a second rise, and it shows by an example why they cannot say more.

There are four positive results. First, a divisorial step never raises $\omega$, and its effect on the slopes is exact (Lemma 3.42.3). Second, the value $\delta = 1$ is a trap: at a point with $\delta = 1$ no step rises, and the later points of the branch keep $\delta = 1$ (Theorem 3.42.4). Third, at a point rise the face of the new preparation always contains the exceptional variable, so an integer $\delta'$ after a rise satisfies $\delta' \le 2\delta - 2$ (Proposition 3.42.6). Fourth, a point rise after which $\delta$ does not go up is the last rise on every branch through it (Corollary 3.42.7). Together they give the shape of a branch with two rises (Corollary 3.42.8): after a first rise from $\delta = 2$, the branch must go down to a value of $\delta$ in $(1, 2)$ and climb back to an integer $\delta \ge 2$ before it can rise again.

The negative result is Example 3.42.9. In the germ of Example 3.34.10 a branch climbs back three steps after its rise, to a point with exactly the slope data of the point of the rise. No step from that point rises, but the reason is not in the slope data. It is in the germ: the shadows of Proposition 3.34.8. So the slope data alone do not separate the known germs from a germ with two rises (Remark 3.42.10), and a bound on the number of rises needs an invariant that is finer than the slope data. Section 3.44 changes the germ of Example 3.34.10 in two monomials, and then the point that the climb reaches rises (Theorem 3.44.6).

The results come from research note 112 and from its referee check, research note 112a. The check found the proofs correct for rational points after its fixes. It found that the claim of note 112 on $\omega$ at a divisorial step was false at a free index, and it found the climb back of Example 3.42.9 in the trees of Section 3.34. This section applies all the fixes of the check (see the Status).

### Motivation

Section 3.40 proved what one rise needs: $\delta \in \mathbb Z$ before the step, a component of the boundary that the new point leaves, and a lift of order exactly $\delta$ (Theorem 3.40.6). It also showed that $\delta'$ can be an integer after a rise (Example 3.40.10), so the next step is not excluded by integrality. The natural next question is about the whole branch after a rise. Each step of the rule changes $\delta$, $\mu$, $\omega$ and $E$ by rules that the earlier sections bound. Can these bounds alone prevent a second rise?

The answer has two parts. For some rises the answer is yes. After a rise with $\delta' \le \delta$ the rule must take divisorial steps until $\delta$ is $1$, and then the trap $\delta = 1$ holds. So the rises of Section 3.40 with an integer $\delta'$, and the rises of research note 110a with $\delta' < \delta$, are the last ones on their branches. For the other rises the answer is no. After the rise of Example 3.34.10, with $\delta' = \frac73 > \delta = 2$, the bounds allow a climb back to $\delta = 2$, and the climb really happens. At the top of the climb the slope data are those of a point that rises. So any proof must look at the germ itself.

### Setting

We keep the setting of Sections 3.38 and 3.40. So $p$ is odd, $k$ is perfect of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and $f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}$ with $\operatorname{ord} a_i \ge i$, with a boundary $E \subseteq \{0, 1, 2\}$, and $f$ is not a unit times $(z - \varphi)^{2p}$. For a coordinate $c$ and $v \in \mathbb R_{\ge 0}^3$, $\varphi_c(v) = \min_i v(a_i^{(c)})/i$, as in Section 3.38. The base coordinates $x$ are adapted to $E$, and $z$ is simultaneously prepared, so $\varphi_z(1,1,1) = \delta$, $\varphi_z(e_k) = \mu_k$ and $\omega = \delta - \sum_{k \in E} \mu_k$. We call the quadruple $(\delta, \mu, \omega, E)$, with $\mu = (\mu_0, \mu_1, \mu_2)$, the *slope data* of the point.

A *rise* is a step $\xi \to \xi'$ of Rule 61.9' (Definition 4.4.5 of Volume 7) between two points of multiplicity $2p$ with $\omega(\xi') > \omega(\xi)$. A *branch* is a sequence $\xi_0, \xi_1, \dots$ in which $\xi_{n+1}$ is a point of multiplicity $2p$ over the center that the rule chooses at $\xi_n$, for any tie-break. For a point step we use the notation of Section 3.40: the chart of $x_j$, the point $x_k / x_j = \lambda_k$ and $z / x_j = \nu$, the set $K = \{k \ne j : \lambda_k \ne 0\}$, the coordinates $\tilde x_k = x_k - \lambda_k x_j$, the boundary $E' = \{j\} \sqcup E_0$ with $E_0 = E \setminus (K \cup \{j\})$, the sum $M = [j \in E]\, \mu_j + \sum_{k \in K \cap E} \mu_k$, the end $c$ of the lifts, the $\delta$-face $F(c)$ and the number $\theta_j(c) = \max\{\alpha_j / i : (i, \alpha) \in F(c)\}$.

We use these results of the earlier sections, all for $k$-rational points $\xi'$:

- Theorem 3.38.4: $\omega(\xi') \le \omega(\xi) + \sum_{k \in K \cap E} \mu_k - [j \notin E]\, \mu_j$ when $\omega(\xi) > 0$. So a rise needs some $k \in K \cap E$ with $\mu_k > 0$ (Corollary 3.38.5 (1)).
- Proposition 3.38.3: $\delta(\xi') \le 2\delta - 1 - \mu_j$ after the blowup of the point with $\nu = 0$, and $\delta(\xi') \le 2\delta - 1$ after the blowup of the point or of a curve in general.
- The proof of Proposition 3.40.2: after the blowup of the point with $\nu = 0$, $\mu_j(\xi') \ge \delta - 1$, $\mu_k(\xi') \ge \mu_k$ for $k \notin K \cup \{j\}$, and $\delta(\xi') = \varphi_c(\mathbf w_j) - 1 \le 2\delta - 1 - \theta_j(c)$.
- Theorem 3.40.6: a rise is a main step at the point or at an $\omega$-constant curve, with $\nu = 0$, $K \cap E \ne \emptyset$, $\delta \in \mathbb Z$, and a lift of order exactly $\delta$. By Lemma 3.40.1, a lift $x_j C_n$ of a curve step $V(z, x_j, x_l)$ with third index $m$ has the order $1 + \beta_j + \beta_m$, minimized over the monomials $y^\beta$ of $C_n$.
- Lemma 3.40.8: at a point rise, $2\delta - 1 - M < \delta(\xi') \le 2\delta - 1 - \theta_j(c)$.
- Theorem 4.4.13 of Volume 7: if $\omega = 0$ at a point of a branch, then $\omega = 0$ at all later points. So a rise starts at a point with $\omega > 0$.

### Multiplicity and the slope

The rule follows only points of multiplicity $2p$. The first lemma says how to read this from $\delta$. For a point $\eta$ over $\xi$ at which the strict transform is $c^{2p} + \sum_i b_i c^{2p-i}$, for a regular parameter $c$ that vanishes at $\eta$, the formula of Definition 4.4.1 of Volume 7 defines $\delta(\eta)$ also when the multiplicity is less than $2p$.

**Lemma 3.42.1 (multiplicity and the slope).** Let $c$ be a coordinate at a point $\eta$ as above. The multiplicity of the strict transform at $\eta$ is $2p$ if and only if $\operatorname{ord} b_i^{(c)} \ge i$ for all $i$. This holds for one coordinate $c$ if and only if it holds for every coordinate. It holds if and only if $\delta(\eta) \ge 1$.

Lean: none yet

*Proof.* Write $g = c^{2p} + \sum_i b_i c^{2p-i}$. The terms $b_i c^{2p-i}$ have distinct degrees in $c$, so no cancellation happens between them, and
$$\operatorname{ord}_\eta g = \min\big(2p, \min_i (\operatorname{ord} b_i + 2p - i)\big).$$
So $\operatorname{ord}_\eta g = 2p$ if and only if $\operatorname{ord} b_i \ge i$ for all $i$. The order of $g$ at $\eta$ does not depend on the coordinates, so the condition holds for one $c$ if and only if it holds for every $c$. It says $\varphi_c(1,1,1) \ge 1$. If it holds, then $\delta(\eta) \ge \varphi_c(1,1,1) \ge 1$. If it fails, then $\varphi_c(1,1,1) < 1$ for every $c$. Each $\varphi_c(1,1,1)$ is a minimum of numbers $n/i$ with $n \in \mathbb Z$ and $1 \le i \le 2p$, so it is in $\frac1B \mathbb Z$ with $B = \operatorname{lcm}(1, \dots, 2p)$. Then $\varphi_c(1,1,1) \le 1 - \frac1B$ for every $c$, and $\delta(\eta) \le 1 - \frac1B < 1$. $\square$

### Cones

The proof of the trap uses one elementary fact about polynomials.

**Lemma 3.42.2 (cones).** Let $\Phi(t, u, w) \in k[t, u_1, \dots, u_r, w]$ be homogeneous of degree $d$, and let $\lambda \in k^r$ and $\nu \in k$. Put $\Psi(u, w) = \Phi(1, \lambda + u, \nu + w)$, and suppose that $\Psi$ has order at least $d$ at the origin. Then $\Psi$ is homogeneous of degree $d$ (or zero), and
$$\Phi(t, u, w) = \Psi(u - \lambda t,\ w - \nu t).$$

Lean: none yet

*Proof.* The polynomial $\Psi$ comes from $\Phi$ by an affine substitution, so its degree is at most $d$. Its order is at least $d$. A polynomial of degree at most $d$ and order at least $d$ is homogeneous of degree $d$, or zero. Since $\Phi$ is homogeneous, $\Phi(t, u, w) = t^d\, \Phi(1, u/t, w/t) = t^d\, \Psi(u/t - \lambda, w/t - \nu)$, and since $\Psi$ is homogeneous of degree $d$, this is $\Psi(u - \lambda t, w - \nu t)$. $\square$

So $\Phi$ is a *cone*: in the coordinates $(t, u - \lambda t, w - \nu t)$ it does not contain $t$. Geometrically, the hypersurface $\Phi = 0$ is a cone over the point $(1, \lambda, \nu)$ when the affine piece at $t = 1$ has multiplicity $d$ there.

### Divisorial steps

**Lemma 3.42.3 (divisorial steps).** Let the rule take a divisorial step at $\xi$, the blowup of $V(z, x_k)$ with $\mu_k \ge 1$. Then the only point over $\xi$ that can have multiplicity $2p$ is the origin of the chart $z = x_k z'$. At this point:

1. $z'$ is simultaneously prepared, $\delta' = \delta - 1$, $\mu'_k = \mu_k - 1$, and $\mu'_l = \mu_l$ for $l \ne k$;
2. $E' = E \cup \{k\}$;
3. $\omega' = \omega$ if $k \in E$, and $\omega' = \omega - \mu_k \le \omega - 1$ if $k \notin E$.

In particular a divisorial step never raises $\omega$. The statement holds for every closed point over $\xi$, rational or not.

Lean: none yet

*Proof.* Since $z$ is simultaneously prepared, $v_{e_k}(a_i) \ge i \mu_k \ge i$, so $x_k^i$ divides $a_i$ for each $i$.

*The chart of $z$.* The fiber over $\xi$ is a projective line with the coordinates $(z : x_k)$, and its only point outside the chart of $x_k$ is the point $x_k' = x_k / z = 0$ of the chart of $z$. There $a_i / z^i = x_k'^i\, (a_i / x_k^i)$, so the strict transform $1 + \sum_i a_i / z^i$ has the value $1$ on $x_k' = 0$. So this point is not on the strict transform.

*The points with $z' \ne 0$.* In the chart $z = x_k z'$ the strict transform is $f' = z'^{2p} + \sum_i a_i' z'^{2p-i}$ with $a_i' = a_i / x_k^i \in R$. The points over $\xi$ are on the line $x = 0$, and the restriction of $f'$ to this line is a polynomial of degree $2p$ in $z'$. Let $\eta$ be a closed point over $\xi$ of multiplicity $2p$. The restriction to a regular curve through $\eta$ does not lower the order, so this polynomial vanishes to order $2p$ at $\eta$. So $\eta$ is a root of multiplicity $2p$ of a polynomial of degree $2p$. Hence $\eta$ is rational, at $z' = \nu$ with $\nu \in k$, and the polynomial is $(z' - \nu)^{2p}$. Suppose that $\nu \ne 0$, and put $z_1 = z - \nu x_k$. Then $z' - \nu = z_1 / x_k$, and
$$x_k^{2p} f' = f = \sum_i a_i^{(z_1)} z_1^{2p-i}, \qquad f' = \sum_i \frac{a_i^{(z_1)}}{x_k^i} \Big(\frac{z_1}{x_k}\Big)^{2p-i}.$$
By Lemma 3.42.1 with the coordinate $z' - \nu$ at $\eta$, $\operatorname{ord}(a_i^{(z_1)} / x_k^i) \ge i$, so $\operatorname{ord} a_i^{(z_1)} \ge 2i$. Now give $x$ and $z$ the degree $1$. Each term $a_i^{(z_1)} z_1^{2p-i}$ with $i \ge 1$ has order at least $2i + 2p - i > 2p$, so the part of $f$ of degree $2p$ is $z_1^{2p} = (z - \nu x_k)^{2p}$. In the coordinate $z$ the same part is $\sum_i \operatorname{in}_i(a_i) z^{2p-i}$, where $\operatorname{in}_i$ is the part of degree $i$. So
$$\sum_i \operatorname{in}_i(a_i)\, z^{2p-i} = (z - \nu x_k)^{2p} = (z^p - \nu^p x_k^p)^2,$$
and $\operatorname{in}_p(a_p) = -2\nu^p x_k^p \ne 0$. Hence $\varphi_z(1,1,1) \le 1$. But $\varphi_{z_1}(1,1,1) \ge 2$, so $\delta \ge 2 > \varphi_z(1,1,1)$, and $z$ is not prepared. This is a contradiction. So $\nu = 0$, and $\eta$ is the origin of the chart.

*The slopes at the origin.* The base coordinates at the origin are $x_0, x_1, x_2$ again, and a coordinate there is $z' + h'$ with $h' \in \mathfrak m_R$. Put $c = z + x_k h'$, so that $z' + h' = c / x_k$. As above, $a_i^{(c)} = x_k^i\, a_i'^{(h')}$, where $a_i'^{(h')}$ are the coefficients of $f'$ in $z' + h'$. For a weight $w$, $v_w(x_k^i) = i w_k$, so
$$\varphi_{z' + h'}(w) = \varphi_{c}(w) - w_k.$$
The supremum over $h'$ is at most $\delta(w) - w_k$, since $c$ runs over a part of the coordinates at $\xi$. For $h' = 0$ it is $\varphi_z(w) - w_k = \delta(w) - w_k$, for each of the seven weights, since $z$ is simultaneously prepared. So $\delta'(w) = \delta(w) - w_k$, with the value reached at $z'$. This is (1), since $w_k = 1$ for $w = (1,1,1)$ and $w = e_k$, and $w_k = 0$ for $w = e_l$, $l \ne k$.

*The boundary.* In the chart $z = x_k z'$ the exceptional divisor is $V(x_k)$. The strict transform of $V(x_k)$ is in the chart of $z$ only, and the components $V(x_l)$, $l \in E \setminus \{k\}$, pass through the origin. So $E' = E \cup \{k\}$, which is (2).

*The residual slope.* If $k \in E$, then $E' = E$ and
$$\omega' = (\delta - 1) - \sum_{l \in E \setminus \{k\}} \mu_l - (\mu_k - 1) = \omega.$$
If $k \notin E$, then $E' = E \sqcup \{k\}$ and $\omega' = (\delta - 1) - \sum_{l \in E} \mu_l - (\mu_k - 1) = \omega - \mu_k$. $\square$

The case $k \notin E$ happens. Definition 4.4.5 (1) prefers an index of $E$, but it takes a divisorial step at a free index $k$ when $\mu_k \ge 1$ and no index of $E$ has $\mu \ge 1$. The bound $\omega' \le \omega - \mu_k$ is also the divisorial case of Theorem 3.38.4, with $j = k \notin E$ and $K = \emptyset$. The lemma is exact for every tie-break. A different choice among several indices with $\mu \ge 1$ changes only which $\mu$ goes down by $1$.

### The value $\delta = 1$ is a trap

**Theorem 3.42.4 ($\delta = 1$ is a trap).** Let $\xi$ be a point of multiplicity $2p$ with $\delta(\xi) = 1$ and $\omega(\xi) > 0$.

1. No step of Rule 61.9' at $\xi$, divisorial, point or curve, goes to a $k$-rational point of multiplicity $2p$ with a larger $\omega$.
2. Let $\xi = \xi_0, \xi_1, \dots$ be a branch whose points are $k$-rational. If $\omega(\xi_m) > 0$ for all $m < n$, then $\delta(\xi_n) = 1$. If $\omega(\xi_m) = 0$, then $\omega(\xi_n) = 0$ for all $n \ge m$.
3. No step of such a branch, from $\xi$ on, is a rise.

Lean: none yet

*Proof.* Since $\omega > 0$, the rule takes a divisorial step or a main step. Let
$$\Phi(x, z) = z^{2p} + \sum_i P_i\, z^{2p-i}, \qquad P_i = \operatorname{in}_i(a_i),$$
be the part of $f$ of degree $2p$, with the degree $1$ on $x$ and on $z$. Since $\delta = \varphi_z(1,1,1) = 1$, this is the initial form $\operatorname{in}_{(1,1,1), z, 1} f$ of Definition 4.4.1 of Volume 7, and some $P_i$ is not zero. Since $z$ is prepared, the vertex of $z$ for $(1,1,1)$ is not solvable. So $\Phi \ne (z + C)^{2p}$ for every linear form $C$, also for $C = 0$.

*Divisorial steps.* By Lemma 3.42.3 the only candidate is the origin of the chart, with $\delta' = \delta - 1 = 0$. By Lemma 3.42.1 it does not have multiplicity $2p$. (In any case a divisorial step does not raise $\omega$.)

*Point steps.* Let $\xi'$ be the point in the chart of $x_j$ at $\lambda$ and $\nu$, with $\lambda_k, \nu \in k$, and suppose that it has multiplicity $2p$ and that $\omega(\xi') > \omega(\xi)$. By Theorem 3.38.4 there is $k \in K \cap E$ with $\mu_k > 0$. Then $x_k$ divides every $a_i$, $i \ge 1$, and so it divides every $P_i$.

- With $z = x_j z'$ and $x_l = x_j (\lambda_l + y_l)$ for $l \ne j$, a monomial $x^\alpha z^{2p-i}$ of $f$ becomes $x_j^{2p} \cdot x_j^{|\alpha| - i} (\lambda + y)^{\alpha_{\ne j}}\, z'^{2p-i}$, where $(\lambda + y)^{\alpha_{\ne j}} = \prod_{l \ne j} (\lambda_l + y_l)^{\alpha_l}$, and $|\alpha| \ge i$. So the strict transform $f' = f / x_j^{2p}$ satisfies
$$f' \equiv \Phi(1, \lambda + y, z') \pmod{x_j}.$$
- The point $\xi'$ is $y = 0$, $z' = \nu$, and $f'$ has order $2p$ there. Reduction modulo $x_j$ does not lower the order. So $\Phi(1, \lambda + y, \nu + w)$ has order at least $2p$ in $(y, w)$.
- By Lemma 3.42.2, with $t = x_j$ and $u = x_{\ne j}$, the polynomial $\Psi(y, w) = \Phi(1, \lambda + y, \nu + w)$ is homogeneous of degree $2p$, and $\Phi(x, z) = \Psi(\tilde x_{\ne j},\ z - \nu x_j)$.
- Restrict to the plane $x_k = 0$, where $\Phi = z^{2p}$. Let $m$ be the third index. On this plane $\tilde x_k = -\lambda_k x_j$ and $\tilde x_m = x_m - \lambda_m x_j$, and the map $(x_j, x_m, z) \mapsto (\tilde x_k, \tilde x_m, w)$ with $w = z - \nu x_j$ is linear and invertible, since $\lambda_k \ne 0$. In the new variables $z = w - (\nu / \lambda_k)\, \tilde x_k$. So $\Psi(\tilde x_k, \tilde x_m, w) = (w - (\nu/\lambda_k)\, \tilde x_k)^{2p}$, as an identity of polynomials in three free variables.
- Hence, for all $x$ and $z$,
$$\Phi(x, z) = \Big(z - \nu x_j - \frac{\nu}{\lambda_k}(x_k - \lambda_k x_j)\Big)^{2p} = \Big(z - \frac{\nu}{\lambda_k}\, x_k\Big)^{2p}.$$
This contradicts $\Phi \ne (z + C)^{2p}$.

*Curve steps.* Let the rule blow up an $\omega$-constant curve $V(z, x_j, x_l)$ with third index $m$, and let $\xi'$ be a $k$-rational point of multiplicity $2p$ in the chart of $x_j$, at $y_l = \lambda$, with $\omega(\xi') > \omega(\xi)$. By Theorem 3.40.6, $\nu = 0$, $K = \{l\}$ with $l \in E$, $\lambda \ne 0$, and some lift has order $\delta = 1$. By Theorem 3.38.4, $\mu_l > 0$. The coordinates at $\xi'$ are $y_j = x_j$, $y_l = x_l / x_j - \lambda$, $y_m = x_m$ and $z' = z / x_j$.

- The curve is permissible, so $\delta(\mathbb 1_S) \ge 1$ with $S = \{j, l\}$ (Remark 4.4.2 (4) of Volume 7), and $\delta(\mathbb 1_S) \le \delta = 1$ (Remark 4.4.2 (5)). So $\alpha_j + \alpha_l \ge i$ for each monomial $x^\alpha$ of $a_i$. Let $\Phi_S(x_j, x_l, z; x_m) = z^{2p} + \sum_i Q_i z^{2p-i}$, where $Q_i$ is the part of $a_i$ with $\alpha_j + \alpha_l = i$. As in the point case,
$$f' \equiv \Phi_S(1, \lambda + y_l, z'; y_m) \pmod{y_j}.$$
- Put also $y_m = 0$. The form $\Phi_S(x_j, x_l, z; 0)$ is homogeneous of degree $2p$ in $(x_j, x_l, z)$, and $\Phi_S(1, \lambda + y_l, w; 0)$ has order at least $2p$ in $(y_l, w)$, since $\nu = 0$. By Lemma 3.42.2 with $r = 1$, $\Phi_S(x_j, x_l, z; 0) = \Psi_S(x_l - \lambda x_j, z)$ with $\Psi_S$ homogeneous of degree $2p$.
- Since $\mu_l > 0$, $x_l$ divides every $a_i$, $i \ge 1$, so $\Phi_S(x_j, x_l, z; 0) \equiv z^{2p}$ modulo $x_l$. On $x_l = 0$ this gives $\Psi_S(-\lambda x_j, z) = z^{2p}$ for all $x_j, z$, and $\lambda \ne 0$. So $\Psi_S(u, w) = w^{2p}$ and $f' \equiv z'^{2p}$ modulo $(y_j, y_m)$.
- Now follow the lifts of Section 3.40. Suppose that $f'$ in a coordinate $c'_n$ is $c_n'^{2p} + \sum_i b_i c_n'^{2p-i}$ with every $b_i$ in the ideal $(y_j, y_m)$. If the vertex of $c'_n$ for $(1,1,1)$ is solvable with the form $C_n$, then $\operatorname{in}_{(1,1,1)} b_p = 2C_n^p$. Since $k$ is perfect, $C_n^p = \sum_\beta c_\beta^p\, y^{p\beta}$ has the monomials $y^{p\beta}$ for $\beta \in \operatorname{supp} C_n$. The ideal $(y_j, y_m)$ is generated by monomials, so each $\beta$ has $\beta_j + \beta_m \ge 1$, and $C_n \in (y_j, y_m)$. Then $f'$ in $c'_{n+1} = c'_n + C_n$ again has all its coefficients $b_i$, $i \ge 1$, in $(y_j, y_m)$, by Taylor's formula (38.1).
- By induction, every form $C_n$ has $\beta_j + \beta_m \ge 1$ at each monomial, and by Lemma 3.40.1 every lift has order $1 + \beta_j + \beta_m \ge 2 > \delta$. This contradicts Theorem 3.40.6 (3).

This proves (1). For (2), let $\omega(\xi_m) > 0$ for $m < n$, and suppose $\delta(\xi_m) = 1$ for some $m < n$. The step at $\xi_m$ is divisorial or main. A divisorial step gives no point of multiplicity $2p$, as above. A point step or a curve step gives $\delta(\xi_{m+1}) \le 2\delta(\xi_m) - 1 = 1$ by Proposition 3.38.3, and $\delta(\xi_{m+1}) \ge 1$ by Lemma 3.42.1. So $\delta(\xi_{m+1}) = 1$, and (2) follows by induction. The last claim of (2) is Theorem 4.4.13 of Volume 7. For (3), a step from a point with $\omega = 0$ is not a rise, by Theorem 4.4.13, and a step from a point with $\omega > 0$ has $\delta = 1$ there by (2), so it is not a rise by (1). $\square$

The point case does not use $\nu = 0$. Remark 4.4.2 (6) of Volume 7 gives $\nu = 0$ at every point of multiplicity $2p$ over a center when $\delta > 1$. At $\delta = 1$ it does not apply in general, and the cone argument covers the points with $\nu \ne 0$ too. Theorem 3.42.4 agrees with the data: every rise that the searches of Sections 3.30 to 3.40 found has $\delta \in \{2, 3\}$ [C].

**Lemma 3.42.5 (a trap criterion).** Let $\eta$ be a point of multiplicity $2p$ with $\delta(\eta) - \lfloor \mu_k(\eta) \rfloor \le 1$ for some $k$. Then no branch through $\eta$ whose points are $k$-rational has a rise at $\eta$ or after $\eta$.

Lean: none yet

*Proof.* Put $m = \lfloor \mu_k(\eta) \rfloor$. While some $\mu$ is at least $1$, the rule takes a divisorial step (Definition 4.4.5 (1)). By Lemma 3.42.3 each divisorial step lowers $\delta$ by $1$, lowers only the $\mu$ of its own index, by $1$, and does not raise $\omega$, and the branch goes on at the origin of the chart, a rational point. After $t < m$ such steps $\mu_k \ge \mu_k(\eta) - t \ge 1$, so the next step is divisorial too. So the first $m$ steps from $\eta$ are divisorial, and they are not rises. After them $\delta = \delta(\eta) - m \le 1$. If the branch goes on, the point has multiplicity $2p$, so $\delta = 1$ by Lemma 3.42.1. If $\omega > 0$ there, Theorem 3.42.4 (3) applies. If $\omega = 0$, Theorem 4.4.13 of Volume 7 applies. $\square$

### The face at a point rise

Lemma 3.40.8 (2) left one case open: an integer $\delta' = 2\delta - 1$ with $\mu_j = \theta_j(c) = 0$. The next proposition removes it.

**Proposition 3.42.6 (the face contains the exceptional variable).** Consider the blowup of the point, with a $k$-rational point $\xi'$ and $\nu = 0$, and suppose that $\mu_k > 0$ for some $k \in K$. Then $\theta_j(c) > 0$. Consequently, at every point rise at a $k$-rational point:

1. $\theta_j(c) > 0$, so $\delta(\xi') < 2\delta - 1$;
2. if $\delta(\xi') \in \mathbb Z$, then $\delta(\xi') = 2\delta - 1 - n$ for an integer $n$ with $1 \le n < M$; in particular $\delta(\xi') \le 2\delta - 2$ and $M > 1$.

So the second alternative of Lemma 3.40.8 (2) never occurs. The bound of (2) is attained at $\delta = 2$: Example 3.40.10 has $\delta' = 2$, $n = 1$ and $M = \frac43$. For $\delta \ge 3$ it is not known whether it is attained.

Lean: none yet

*Proof.* Give $\tilde x$ the weight $1$ and the coordinate the weight $\delta$. Since $\varphi_c(1,1,1) = \delta$, each $a_i^{(c)}$ has order at least $i\delta$, and the part of $f$ of weight $2p\delta$ in the coordinate $c$ is
$$\Phi_c(\tilde x, Z) = Z^{2p} + \sum_i \operatorname{in}_{i\delta}(a_i^{(c)})\, Z^{2p-i},$$
where $\operatorname{in}_{i\delta}$ is the part of degree $i\delta$ in $\tilde x$ (zero if $i\delta \notin \mathbb Z$). Since $F(c) \ne \emptyset$, some term with $i \ge 1$ is not zero. Suppose that $\theta_j(c) = 0$. Then no monomial of $F(c)$ contains $\tilde x_j$, so $\Phi_c$ does not contain $\tilde x_j$.

- *The relation with $z$.* We have $c = z + G$, where $G$ is the sum of the lifts. By Lemma 3.40.1 it is a polynomial of order at least $\delta$. Let $G_\delta$ be its part of degree $\delta$, with $G_\delta = 0$ if $\delta \notin \mathbb Z$ or if the order of $G$ is larger. The substitution $z = c - G$ does not lower the weight, since $G$ has weight at least $\delta$, and on the parts of a fixed weight it acts as $z = c - G_\delta$. The same holds for its inverse. The change $x \mapsto \tilde x$ is linear and keeps the degree. So the part of $f$ of weight $2p\delta$ in the coordinate $z$ is
$$\Phi_z(x, Z) = \Phi_c(\tilde x, Z + G_\delta(x)),$$
and $\Phi_z = \operatorname{in}_{(1,1,1), z, \delta} f$ is the initial form of Definition 4.4.1 of Volume 7.
- *Divisibility.* Since $\mu_k > 0$, $x_k$ divides every $a_i^{(z)}$, $i \ge 1$. So $\Phi_z \equiv Z^{2p}$ modulo $x_k$.
- *Restriction.* On $x_k = 0$ we have $\tilde x_k = -\lambda_k x_j$, and $(x_j, x_m) \mapsto (\tilde x_k, \tilde x_m)$ is linear and invertible, with $m$ the third index, since $\lambda_k \ne 0$. Let $g(\tilde x_k, \tilde x_m)$ be $G_\delta$ restricted to $x_k = 0$ and written in these variables. It is homogeneous of degree $\delta$, or zero. Since $\Phi_c$ contains only $\tilde x_k$, $\tilde x_m$ and $Z$, the identity $\Phi_c(\tilde x_k, \tilde x_m, Z + G_\delta) = Z^{2p}$ on $x_k = 0$ becomes, with $W = Z + g$, the identity $\Phi_c(\tilde x_k, \tilde x_m, W) = (W - g(\tilde x_k, \tilde x_m))^{2p}$ in three free variables. Since $\Phi_c$ does not contain $\tilde x_j$, it holds for all $\tilde x$.
- *Contradiction.* So $\Phi_z(x, Z) = (Z + C)^{2p}$ with $C = G_\delta(x) - g(\tilde x_k, \tilde x_m)$, which is a form of degree $\delta$ in $x$, or zero. If $C \ne 0$, the vertex of $z$ for $(1,1,1)$ is solvable, against the preparation of $z$. If $C = 0$, then $\Phi_z = Z^{2p}$, and no $a_i^{(z)}$ has a part of degree $i\delta$, against $\varphi_z(1,1,1) = \delta$. (If $\delta \notin \mathbb Z$, then $G_\delta = g = 0$ and this is the case.)

For the consequences: at a point rise at a rational point, $\nu = 0$ (Theorem 3.40.6), and some $k \in K \cap E$ has $\mu_k > 0$ (Theorem 3.38.4). So $\theta_j(c) > 0$, and (1) follows from $\delta(\xi') \le 2\delta - 1 - \theta_j(c)$. For (2), $\delta \in \mathbb Z$ by Theorem 3.40.6, so $n = 2\delta - 1 - \delta(\xi')$ is an integer, and Lemma 3.40.8 gives $\theta_j(c) \le n < M$. Since $\theta_j(c) > 0$, $n \ge 1$. $\square$

The proof is the cone argument of Theorem 3.42.4 with the weight $\delta$ in place of the weight $1$. Both proofs show the same thing: when the new point leaves a component $V(x_k)$ with $\mu_k > 0$, the initial form at the old point is a power of a linear or a degree-$\delta$ form unless it really depends on the exceptional variable.

### The last rise and the shape of two rises

**Corollary 3.42.7 (a rise that does not raise $\delta$ is the last one).** Let $\xi \to \xi'$ be a point rise at a $k$-rational point with $\delta(\xi') \le \delta(\xi)$. Then no branch through $\xi'$ whose points are $k$-rational has a rise after $\xi'$. This holds in particular when $\delta(\xi) = 2$ and $\delta(\xi') \in \mathbb Z$.

Lean: none yet

*Proof.* By Theorem 3.40.6, $\delta = \delta(\xi)$ is an integer, and by the proof of Proposition 3.40.2, $\mu_j(\xi') \ge \delta - 1$. Since $\delta - 1$ is an integer, $\lfloor \mu_j(\xi') \rfloor \ge \delta - 1$, and $\delta(\xi') - \lfloor \mu_j(\xi') \rfloor \le \delta - (\delta - 1) = 1$. Lemma 3.42.5 at $\xi'$ gives the claim. If $\delta = 2$ and $\delta(\xi') \in \mathbb Z$, then $\delta(\xi') \le 2\delta - 2 = 2$ by Proposition 3.42.6 (2). $\square$

The corollary needs no control of $\delta$ after the rise. Between $\xi'$ and the trap there are only divisorial steps, and in the trap $\delta$ cannot grow. It applies to the rise of Example 3.40.10 ($\delta = \delta' = 2$) and to the rises of research note 110a with $\delta' \in \{\frac43, \frac76\}$ from $\delta = 2$ (Proposition 3.40.14 (2)). These are the jumps $\delta' - \delta = 0$, $-\frac23$ and $-\frac56$. Of the jumps known for a rise, only $\frac13$, $\frac16$ and $\frac15$ (from $\delta = 2$) and $\frac43$ (from $\delta = 3$) are left for a first rise of a branch with two rises.

**Corollary 3.42.8 (the shape of a branch with two rises).** Let a branch whose points are $k$-rational have two rises, and let the first one, $\xi \to \xi'$, be a point rise. Write $\delta = \delta(\xi)$ and $\delta' = \delta(\xi')$.

1. $\delta \ge 2$ is an integer, and $\delta < \delta' < 2\delta - 1$. If $\delta' \in \mathbb Z$, then $\delta \ge 3$ and $\delta' \le 2\delta - 2$.
2. If $\delta = 2$, then $\delta' \in (2, 3) \setminus \mathbb Z$, and the rule takes exactly one divisorial step at $\xi'$, at the index $j$. The branch goes on at a point $\xi''$ with $\delta(\xi'') = \delta' - 1 \in (1, 2) \setminus \mathbb Z$, $\omega(\xi'') = \omega(\xi')$, $E'' = E'$ and $|E''| \le 2$.
3. Before the second rise $\xi_n \to \xi_{n+1}$, the branch reaches the point $\xi_n$ with $\delta(\xi_n) \in \mathbb Z$, $\delta(\xi_n) \ge 2$, and some $k \in K_n \cap E_n$ with $\mu_k(\xi_n) > 0$.

Lean: none yet

*Proof.* (1) By Theorem 3.40.6, $\delta \in \mathbb Z$, and $\delta \ge 1$ by Lemma 3.42.1. Theorem 3.42.4 excludes $\delta = 1$. Corollary 3.42.7 gives $\delta' > \delta$, and Proposition 3.42.6 gives $\delta' < 2\delta - 1$, and $\delta' \le 2\delta - 2$ if $\delta' \in \mathbb Z$. Then $\delta < 2\delta - 2$, so $\delta \ge 3$.

(2) For $\delta = 2$, (1) gives $\delta' \in (2, 3) \setminus \mathbb Z$. Since $\mu_j(\xi') \ge \delta - 1 = 1$, the rule takes a divisorial step at $\xi'$. Each divisorial step lowers $\delta$ by $1$ (Lemma 3.42.3). After two of them $\delta < 1$, and by Lemma 3.42.1 the branch ends, against the second rise. So there is exactly one. If it were at an index $l \ne j$, then $\mu_j$ would still be at least $1$, and a second divisorial step would follow. So it is at $j$, and $j \in E'$. Lemma 3.42.3 gives $\delta(\xi'') = \delta' - 1$, $\omega(\xi'') = \omega(\xi')$ and $E'' = E'$. Since $E' = \{j\} \sqcup E_0$, and $E_0$ misses $j$ and the nonempty set $K \cap E$, $|E'| \le 2$.

(3) A rise needs $\delta \in \mathbb Z$ and some $k \in K \cap E$ with $\mu_k > 0$ (Theorems 3.40.6 and 3.38.4), and $\delta \ne 1$ by Theorem 3.42.4. $\square$

So after a first rise from $\delta = 2$, the branch is at $\delta \in (1, 2)$ and must climb back to an integer $\delta \ge 2$. The climb is short in principle: one point step or curve step gives at most $2\delta - 1$ (Proposition 3.38.3). From $\delta'' = \frac43$ one step gives at most $\frac53$, and two steps give at most $\frac73$. So at least two steps are needed. The next example shows that two steps suffice, and that the climb happens in the known germs.

### The climb back in Example 3.34.10

**Example 3.42.9 (the climb back).** Let $p = 3$, let $E = \{0, 2\}$, and let $f = Q + x_0^3 x_1^7 x_2^3$ be the germ of Example 3.34.10, with
$$Q = (z^3 + x_0 x_1^3 x_2^2)^2 + x_0^7 x_1 x_2^2\, z^4 + x_0^2 x_1^4 x_2^{15}$$
and the new monomial in $a_6$. So $a_2 = x_0^7 x_1 x_2^2$, $a_3 = 2x_0 x_1^3 x_2^2$, $a_6 = x_0^2 x_1^6 x_2^4 + x_0^2 x_1^4 x_2^{15} + x_0^3 x_1^7 x_2^3$, and the other $a_i$ are $0$. The slopes at the root come from three monomials: $a_3$ gives $\delta = \frac63 = 2$ and $\mu_0 = \frac13$, $a_2$ gives $\mu_1 = \frac12$, and the new monomial gives $\mu_2 = \frac36 = \frac12$. So $\omega = 2 - \frac13 - \frac12 = \frac76$.

The search of research note 112a follows one branch of the rule from the root. The table gives the slope data after each step [C].

| depth | step | $\delta$ | $\mu$ | $\omega$ | $E$ |
|---|---|---|---|---|---|
| 0 | root | $2$ | $(\frac13, \frac12, \frac12)$ | $\frac76$ | $\{0, 2\}$ |
| 1 | point, chart of $x_0$, $x_2' = 1$ (the rise) | $\frac73$ | $(1, \frac12, 0)$ | $\frac43$ | $\{0\}$ |
| 2 | divisorial at $x_0$ | $\frac43$ | $(0, \frac12, 0)$ | $\frac43$ | $\{0\}$ |
| 3 | point, origin of the chart of $x_0$ | $\frac32$ | $(\frac13, \frac12, 0)$ | $\frac76$ | $\{0\}$ |
| 4 | point, origin of the chart of $x_2$ | $2$ | $(\frac13, \frac12, \frac12)$ | $\frac76$ | $\{0, 2\}$ |
| 5 | point, origin of the chart of $x_0$ | $\frac83$ | $(1, \frac12, \frac12)$ | $\frac76$ | $\{0, 2\}$ |
| 6 | divisorial at $x_0$ | $\frac53$ | $(0, \frac12, \frac12)$ | $\frac76$ | $\{0, 2\}$ |
| 7 | point, origin of the chart of $x_0$ | $\frac73$ | $(\frac23, \frac12, \frac12)$ | $\frac76$ | $\{0, 2\}$ |
| 8 | point, origin of the chart of $x_2$ | $3$ | $(\frac23, \frac12, \frac43)$ | $1$ | $\{0, 2\}$ |

Each divisorial step on this path has exactly one index with $\mu \ge 1$. At each point step all $\mu_k$ are less than $1$, $\omega > 0$, and no curve is $\omega$-constant [C], so the rule blows up the point. So the path is a branch of the rule for every tie-break. We now check each row against the results of this section and of Sections 3.34, 3.38 and 3.40. Lemma 3.34.7 says that at the origin of the chart of $x_l$, before the preparation, $\mu_l' = \delta - 1$, and the proof of Proposition 3.40.2 says that $\mu_l' \ge \delta - 1$ after it.

*Depth 1, the rise.* Here $j = 0$, $K = \{2\}$, $E_0 = \emptyset$ and $E' = \{0\}$. So $M = \mu_0 + \mu_2 = \frac56 \le 1$ and $\mu_0 > 0$, and Lemma 3.40.8 (1) gives $\delta' \notin \mathbb Z$. The window of Lemma 3.40.8 is $(\frac{13}6, 3 - \theta_0(c)]$, and $\delta' = \frac73$ is in it, with $\theta_0(c) \le \frac23$. The bound $\mu_0' \ge \delta - 1 = 1$ holds with equality, and $\omega' = \frac73 - 1 = \frac43 > \frac76$. Theorem 3.38.4 allows $\omega' \le \frac76 + \mu_2 = \frac53$. Corollary 3.42.7 does not apply, since $\delta' > \delta$, and $\delta' - \lfloor \mu_0' \rfloor = \frac43 > 1$, so Lemma 3.42.5 does not apply either. The rise has the shape of Corollary 3.42.8 (2): $\delta' \in (2, 3) \setminus \mathbb Z$.

*Depth 2, the forced divisorial step.* Only $\mu_0 = 1$ is at least $1$, so the rule takes the divisorial step at $x_0$. Lemma 3.42.3 with $k = 0 \in E$ gives the whole row with no computation: $\delta = \frac73 - 1 = \frac43$, $\mu_0 = 1 - 1 = 0$, $\mu_1 = \frac12$, $\mu_2 = 0$, $E = \{0\}$ and $\omega = \frac43$. This is $\xi''$ of Corollary 3.42.8 (2), with $\delta(\xi'') = \frac43 \in (1, 2)$.

*Depth 3, the first point step.* At the origin of the chart of $x_0$, $K = \emptyset$ and $E' = \{0\}$. Proposition 3.38.3 gives $\delta \le 2 \cdot \frac43 - 1 - \mu_0 = \frac53$, and the computed value is $\frac32$. Lemma 3.34.7 gives $\mu_0 = \frac43 - 1 = \frac13$. So $\omega = \frac32 - \frac13 = \frac76$. Theorem 3.38.4 gives $\omega \le \frac43$ here, as at every chart origin (Corollary 3.38.5 (2)).

*Depth 4, the top of the climb.* At the origin of the chart of $x_2$, $K = \emptyset$ and $E' = \{2\} \sqcup (\{0\} \setminus \{2\}) = \{0, 2\}$. Proposition 3.38.3 gives $\delta \le 2 \cdot \frac32 - 1 - \mu_2 = 2$, and the computed value is $2$: the bound is attained. Lemma 3.34.7 gives $\mu_2 = \frac32 - 1 = \frac12$, and $\mu_0 = \frac13$ and $\mu_1 = \frac12$ do not change [C]. So $\omega = 2 - \frac13 - \frac12 = \frac76$.

The point at depth 4 has the slope data $(2, (\frac13, \frac12, \frac12), \frac76, \{0, 2\})$. These are exactly the slope data of the root, which rises. The climb from $\delta = \frac43$ back to $\delta = 2$ took two point steps, the least number that Proposition 3.38.3 allows. So the branch meets Corollary 3.42.8 (3) three steps after its rise. But no step from the point at depth 4 is a rise [C]: the search of research note 112a prints every rise edge after a first rise on a path, and it finds none in this tree, which is complete apart from one node at the size cap.

*Depths 5 to 8, the chain again.* The next steps are the start of the chain of period 5 of Example 3.34.10, now after the rise. At depth 5 the bound $2 \cdot 2 - 1 - \mu_0 = \frac83$ of Proposition 3.38.3 is attained, Lemma 3.34.7 gives $\mu_0 = 1$, $E' = \{0\} \sqcup \{2\}$, and $\omega = \frac83 - 1 - \frac12 = \frac76$. Then $\mu_0 = 1$ forces the divisorial step at $x_0$, and Lemma 3.42.3 gives the row of depth 6. At depth 7 the bound $2 \cdot \frac53 - 1 - 0 = \frac73$ is attained, and $\mu_0 = \frac53 - 1 = \frac23$. At depth 8 the bound is $2 \cdot \frac73 - 1 - \frac12 = \frac{19}6$, the computed value is $3$, Lemma 3.34.7 gives $\mu_2 = \frac73 - 1 = \frac43$, and $\omega = 3 - \frac23 - \frac43 = 1$. Since $\mu_2 = \frac43$ is the only $\mu$ that is at least $1$, Lemma 3.42.3 also gives the next point: the divisorial step at $x_2 \in E$ goes to $\delta = 2$, $\mu = (\frac23, \frac12, \frac13)$, $\omega = 1$ and $E = \{0, 2\}$. So this branch reaches an integer $\delta = 3$ after its rise, larger than $\delta$ at the rise.

*Why the rise does not repeat.* Depths 1 to 4 are the branch $N \to N_0 \to N_1 \to N_2$ of Section 3.34, "The branch after the rise of Theorem 4.4.8", for this germ. There $\delta(N_1) = \frac32 < \frac53$, so the germ is in case (3) of Proposition 3.34.8: a rise at the point $x_2' = \lambda$ of the chart of $x_0$ over $N_2$ needs every monomial outside the $F$-part to have a shadow with the slope $s_3 > \frac83 - \mu_2(N_2) = \frac{13}6$, and for $Q$ plus one monomial no shadow satisfies this [C]. So the obstruction is the shadows of Lemma 3.34.6: terms of the germ that the slope data do not see.

The same climb happens in the germ of Theorem 4.4.8 of Volume 7 for $p = 3$. Its root has the slope data $(2, (\frac13, \frac12, \frac23), 1, \{0, 2\})$, and its branch $N \to N_0 \to N_1 \to N_2$ has $(\delta, \omega) = (\frac43, \frac43), (\frac32, \frac76), (2, \frac76)$, with $\mu(N_2) = (\frac13, \frac12, \frac12)$ and $E = \{0, 2\}$ (Section 3.34). So $N_2$ there has the slope data of the root of Example 3.34.10, which rises, but $N_2$ itself does not rise: Section 3.34 names the three shadows that block it.

**Remark 3.42.10 (why the slope data stop here).** All the statements of Sections 3.38 and 3.40 and of this section have this form: if the slope data at a point, and at the points of the branch before it, satisfy some condition, then a step at that point is not a rise. Example 3.42.9 limits what such statements can do. The point at depth 4 has the slope data of the root, and the root rises. So a statement that decides from the slope data of a point whether a rise can start there must allow a rise at depth 4. Also the branch from depth 0 to depth 4 meets all the necessary conditions of Corollary 3.42.8. So the slope data alone do not separate the germ of Example 3.34.10, which has no branch with two rises, from a germ with two rises. The proved part of Corollary 3.42.8 is a true necessary condition, but the known rises of the type $\delta' = \frac73$ all satisfy it. So a bound on the number of rises needs an invariant of the germ that is finer than its slope data. Proposition 3.34.8 suggested where to look: in Example 3.34.10 a second rise is blocked by the shadows of the monomials of the germ at the point after the rise. Section 3.44 shows that this block can be removed: a germ that differs from the germ of Example 3.34.10 in two monomials has a branch with two rises (Theorem 3.44.6).

### What the computer shows

**Proposition 3.42.11 (checks by computation).** The following are exact computations over $\mathbb F_3$, with the code of research notes 112 and 112a, over $\mathbb F_3$-rational points only, and in the chart of $x_j$ only at the points with $\lambda_k = 0$ for $k < j$ (the convention of the code of research note 102) [C].

1. *The climb back.* The search of research note 112a runs the rule graph with all tie-breaks, all points of multiplicity $6$ and all $\nu$, breadth first, with a phase on each state: no rise yet, after a rise, and after a rise and a point with $\delta < 2$. It prints every rise edge out of a state after a rise (a second rise on a branch), and every state after a rise and a point with $\delta < 2$ that has an integer $\delta \ge 2$ and $\omega > 0$ (a climb back). A search is complete if it hits no node cap, no time limit and no size cap of $8000$ terms.

| germ | nodes | complete | rise edges | climbs back | first climb (depth, $\delta$, $\omega$, $E$) | largest $\delta$ after the climb starts | second rise |
|---|---|---|---|---|---|---|---|
| Theorem 4.4.8, $p = 3$ | 318 | yes | 2 | 2 | 4, $2$, $\frac76$, $\{0, 2\}$ | $\frac73$ | none |
| $Q$ | 525 | yes | 2 | 3 | 4, $2$, $1$, $\{0, 2\}$ | $\frac52$ | none |
| $Q + x_0^3 x_1^7 x_2^3$ (Example 3.34.10) | 1866 | one node at the size cap | 8 | 5 | 4, $2$, $\frac76$, $\{0, 2\}$ | $3$ | none |
| $Q + x_0^2 x_1^8 x_2^3$ | 1828 | yes | 8 | 7 | 4, $2$, $1$, $\{0, 2\}$ | $\frac52$ | none |
| $Q + x_0^3 x_1^8 x_2^3$ | 2220 | yes | 8 | 10 | 4, $2$, $1$, $\{0, 2\}$ | $\frac52$ | none |
| Example 3.38.8 | 4167 | yes | 4 | 0 | none | $\frac32$ | none |

The column "climbs back" counts the states of the climb, and the column of the largest $\delta$ is over the states after a rise and a point with $\delta < 2$, with $\omega > 0$. The search also ran on 35 random germs of the form $Q$ plus one of the three monomials of Example 3.34.10 plus one random monomial, 17 and 18 for two seeds, 25 seconds for each germ. All 35 searches stopped at the time limit, and 32 of them also hit the size cap at some node, so none is complete. Of the 35, 33 have a rise edge in the part searched, and all 33 climb back: the first climb is at depth 4, to $\delta = 2$ and $E = \{0, 2\}$, with $\omega = 1$ in 26 germs and $\omega = \frac76$ in 7. The largest $\delta$ after the climb starts is $\frac52$ in 23 germs, $3$ in 5, $\frac83$ in 1, $\frac73$ in 1 and $2$ in 3. No second rise was found. The climbs back are a positive finding and do not depend on completeness. As evidence against a second rise these searches are weak.
2. *A family that the rule keeps.* Let $a_i = 0$ for $p \nmid i$, $a_p = 2F$ and $a_{2p} = F^2 + R$, so that $f = (z^p + F)^2 + R$. A translation $c = z + C$ gives $f = (c^p + F - C^p)^2 + R$, and a blowup with $z = x_j z'$ gives $F / x_j^p$ and $R / x_j^{2p}$ in the same form, so the rule acts on the pair $(F, R)$ [P]. The code of research note 112 implements this. It agrees with the full code of research note 102 on the germ of Example 3.40.10 and on 15 random germs of the family. It does not follow the points with $\nu \ne 0$. Such a point needs a constant term in $F/x_j^p$, so its parent has $\delta = 1$, and by Theorem 3.42.4 no rise follows it. In a check of 2763 germs of the family, 349 have a child with $\nu \ne 0$ that the code of note 112 misses, and in all 349 the parent has $\delta = 1$. So the counts of rises below are not affected. A check of 150 germs of the generator of Run 1 found no difference between the two codes, since these germs start at $\delta = 2$.
3. *Run 1 of research note 112.* Germs of the family with $E = \{0, 1, 2\}$, $F$ of order $6$ of the type of Example 3.40.10 plus random terms of degree 7 to 10, and $R$ one random monomial, searched only if the first step is a rise (cap 6000 nodes, 20 seconds for each germ):

| seed | germs with a root rise | complete | incomplete | most rises on a branch |
|---|---|---|---|---|
| 11 | 166 | 132 | 34 | 1 |
| 12 | 213 | 172 | 41 | 1 |
| 21 | 42 | 37 | 5 | 1 |

A variant with $\delta = 3$ allowed (seed 11) gave 36 germs with a root rise, 30 complete, all with at most one rise on a branch. A variant for the points with $|K| = 1$ produced no germ that passes the filters of the generator. Research note 112 inspected 40 of the root rises and reports that each one is $\omega: \frac23 \to 1$ with $\delta = \delta' = 2$, $\mu' = (1, 0, 0)$ and $E' = \{0\}$. For these, Corollary 3.42.7 says that no branch through the root rise has a second rise. It says nothing about the branches of the same tree that do not take the rising edge. The script of this inspection was not kept, so this claim is not reproducible.
4. *Run 2 of research note 112.* Germs $Q$ plus one of the three monomials of Example 3.34.10 plus one random monomial $c\, x^e$ in a random $a_i$, with $|e| \ge 2i$ and $e_k < 30$, with the full search of the code of note 102 (at most 4 rises on a path, cap 20000 nodes, 60 seconds for each germ). For the seeds 1, 2, 3, 5 and 6, 42 germs were searched. The run of seed 4 was stopped by the outer time limit before it printed its summary. No branch with two rises was found. 33 of the 42 trees have at least 2 rise edges, 3 have one and 6 have none, and the rise edges of a tree are on different branches. None of the 42 searches is complete. This run is weak evidence. It does not check that the root rise with $\delta' = \frac73$ survives the random monomial, it records no $\delta'$ and no climb back, and it is a random and incomplete sample of the family whose exact grid is Proposition 3.34.11 (1).
5. *Run 3 of research note 112.* The random germs of research note 98 (seed 7, 300 germs, in two halves), with the full search (cap 3000 nodes, 10 seconds for each germ, at most 6 rises on a path). It flags a rise with $\delta = 1$ (against Theorem 3.42.4), a rise with $\delta' = 2\delta - 1$ (against Proposition 3.42.6) and a rise with $\delta \notin \mathbb Z$ (against Theorem 3.40.6). It does not flag $\delta' > 2\delta - 1$ or an integer $\delta' > 2\delta - 2$, so the check is weaker than these results allow.

| half | searched | complete | trees with a rise | rise edges $(\delta, \delta')$ | flagged |
|---|---|---|---|---|---|
| germs 0 to 149 | 139 | 104 | 3 | $(2, \frac73)$: 6 | 0 |
| germs 150 to 299 | 150 | 120 | 2 | $(2, \frac73)$: 3, $(2, \frac43)$: 2 | 0 |

The first half stopped at its wall limit after 139 germs. All 11 rise edges are point rises from $\delta = 2$, and each tree has at most one rise on each branch. The rises with $\delta' = \frac43$ have the jump $-\frac23$. This jump is already in research note 110a (seed 982, Proposition 3.40.14 (2)), and Run 3 reproduces it. By Corollary 3.42.7 these rises are the last ones on their branches.

Lean: none yet

These searches are bounded, and they use only rational points over $\mathbb F_3$ and one convention for the free coordinates. They check the proved statements, and they show that the climb back is common. They found no second rise. Section 3.44 gives one (Theorem 3.44.6), at the point that the climb reaches.

### Where the conjecture stands

**Remark 3.42.12 (Conjecture 3.34.12 after this section).** The conjecture is false (Theorem 3.44.6). This remark says what this section gives on a second rise. For rational points, a branch with two rises whose first rise is a point rise must have the shape of Corollary 3.42.8: a first rise with $\delta < \delta' < 2\delta - 1$, from $\delta = 2$ with $\delta' \notin \mathbb Z$, or from $\delta \ge 3$; then divisorial steps down to a value of $\delta$ below $\delta(\xi)$; then a climb back to an integer $\delta \ge 2$. The climb back is not the obstruction. It happens three steps after the rise in every known germ with a rise of the type $\delta' = \frac73$ (Example 3.42.9 and Proposition 3.42.11 (1)), and it can reach a point with the slope data of a point that rises. So a second rise must come at a point that a climb reaches. In Example 3.34.10 this is the condition of Proposition 3.34.8 at $N_2$, and its analogues on the other branches, and the shadows of Lemma 3.34.6 block it. Curve rises are not covered by Corollary 3.42.7, but no curve rise is known (Proposition 3.40.14). In the germ of Theorem 3.44.6 the second rise comes at the point that the climb reaches, three steps after the first rise, and a cancellation with a rigid monomial removes the shadow that blocks it in Example 3.34.10 (Proposition 3.44.11 and Remark 3.44.12).

### What is open

1. The question of Remark 3.30.21. Conjecture 3.34.12 is false (Theorem 3.44.6), and the germ of Theorem 3.44.6 has its second rise at the point that the climb reaches, as this section predicts. Find an invariant of the germ, and not of its slope data, that bounds the number of rises on a branch, or find a germ with three rises on a branch (Remark 3.44.15).
2. Extend Corollary 3.42.7 to curve rises. Proposition 3.38.3 gives $\delta(\xi') \le 2\delta - 1 - \mu_j - \mu_m$ there. No curve rise is known. Corollary 3.63.5 does this extension: the conclusion holds for curve rises too.
3. For $\delta \ge 3$: is the bound $\delta' \le 2\delta - 2$ of Proposition 3.42.6 (2) attained? No rise from $\delta = 3$ with an integer $\delta' > 3$ is known.
4. Points that are not rational. Theorem 3.42.4 (1) and Proposition 3.42.6 use $\lambda_k \in k$, and they use Theorems 3.38.4 and 3.40.6, which are proved for rational points. A base change to the residual field, as in the sketch of Remark 3.38.10, should give Theorem 3.42.4 (2) and (3), Proposition 3.42.6 and the corollaries for all closed points [S]. Lemma 3.42.3 already holds for all closed points.
5. The searches follow only $\mathbb F_3$-rational points, and in the chart of $x_j$ only the points with $\lambda_k = 0$ for $k < j$. Other conventions for the free coordinates, and $p \ge 5$, are not searched for the climb back.

### Exercises

1. Check the rows of depths 5 to 8 of Example 3.42.9 with Lemma 3.42.3, Lemma 3.34.7 and Proposition 3.38.3. At which depths is the bound of Proposition 3.38.3 attained?
2. Let $\delta = 3$, $\mu = (0, \frac32, 0)$ and $E = \{0\}$. Find $\omega$, and find the slope data after the divisorial step of Lemma 3.42.3. Which case of Lemma 3.42.3 (3) is it?
3. Let $d = 1$ and $r = 1$. The polynomial $\Psi(u, w) = w + u^2$ has order $1$ at the origin, but it is not homogeneous. Show that it is not of the form $\Phi(1, \lambda + u, \nu + w)$ for a linear form $\Phi$, and explain which step of the proof of Lemma 3.42.2 fails for it.
4. In the point case of the proof of Theorem 3.42.4, take $\nu = 0$. Show that the argument gives $\Phi = z^{2p}$, and explain why this is also a contradiction.
5. In Example 3.40.10, find $\theta_0(c)$, $n$ and $M$, and check the bound $\delta' \le 2\delta - 2$ of Proposition 3.42.6. Then use Corollary 3.42.7 to show that no branch through its rise has a second rise.
6. Let $\delta'' \in (1, 2)$. Show that $m$ point or curve steps from a point with $\delta = \delta''$ give $\delta \le 1 + 2^m (\delta'' - 1)$. How many steps are needed to reach $\delta \ge 2$ from $\delta'' = \frac43$, and from $\delta'' = \frac{13}{12}$?

### Status

The results are new in research note 112, which works on the task V3 of tamnd/singularity#354. Before this section was written, research note 112a checked Lemma 112.0, Theorem 112.1, Lemmas 112.3 and 112.4, Proposition 112.5, Corollaries 112.6 and 112.7 and the three searches of note 112 line by line. These are Lemma 3.42.2, Theorem 3.42.4, Lemmas 3.42.3 and 3.42.5, Proposition 3.42.6, Corollaries 3.42.7 and 3.42.8 and Proposition 3.42.11 (2) to (5). The check found the proofs correct for rational points, with these fixes, which this section applies. (1) Note 112 claimed $\omega' = \omega$ at every divisorial step. This is false at a free index: there $\omega' = \omega - \mu_k$. Lemma 3.42.3 states the correct value. Its statements on $\delta$ and $\mu$ are exact, and each use of the lemma needs only that a divisorial step does not raise $\omega$. (2) Note 112 stated Theorem 112.1 (2) and (3) for all points. The proof uses results for rational points, so Theorem 3.42.4 (2) and (3), Proposition 3.42.6 and Corollaries 3.42.7 and 3.42.8 are stated at rational points only, and open item 4 gives the base change as a sketch. (3) Note 112 said that no branch climbs back after its rise, and it asked for a bound on the climb. This is false. The climb back is in Section 3.34 for the germ of Theorem 4.4.8, and research note 112a found it in $Q$ and in the three germs of Example 3.34.10, three steps after the rise. In Example 3.34.10 the point after the climb has the slope data $(2, (\frac13, \frac12, \frac12), \frac76, \{0, 2\})$ of the point of the rise (Example 3.42.9). So the slope data alone do not separate the known germs from a germ with two rises, and the shadow mechanism of Proposition 3.34.8 is what blocks a second rise in the known cases. The verdict of note 112 is replaced by Remark 3.42.10, its status by Remark 3.42.12, and its open item 1 by open item 1 here. (4) The proof in note 112 that no point with $\nu \ne 0$ over a divisorial center has multiplicity $2p$ was not right as written. Lemma 3.42.3 gives a direct proof, and it first shows that such a point is rational. (5) The equivalence of multiplicity $2p$ and $\delta \ge 1$ is now proved (Lemma 3.42.1). Lemma 3.42.5 and Theorem 3.42.4 (3) cite Theorem 4.4.13 of Volume 7 at the points with $\omega = 0$. The jump $-\frac23$ is from research note 110a, and Run 3 only reproduces it. For Run 1, Corollary 3.42.7 controls only the branches through the root rise. The inspection of 40 root rises in Run 1 is not reproducible. Run 3 does not flag every violation of Proposition 3.42.6. (6) Run 2 is weak evidence: no search is complete, and it repeats Proposition 3.34.11 (1) as a random sample. (7) The code of note 112 does not follow the children with $\nu \ne 0$. This is harmless by Theorem 3.42.4, since such a child needs a parent with $\delta = 1$. This section also makes two small changes to note 112. Lemma 3.42.2 uses a constant translation, which is enough since the order of the strict transform at a point does not depend on the coordinate. In the curve case of Theorem 3.42.4, $\nu = 0$ is used from the start, so the cone is $z^{2p}$ at once. The table of Example 3.42.9 is taken from the output files of research note 112a, and each row was checked here against the proved rules, as the example shows. Sections 3.34 and 3.40 are changed to cite this section. Section 3.44 shows that Conjecture 3.34.12 is false (Theorem 3.44.6), and the introduction, the end of Remark 3.42.10, the text after Proposition 3.42.11, Remark 3.42.12 and the open list are changed to cite it. The map has nodes for Theorems 4.4.7, 4.4.8 and 4.4.13 and Conjecture 4.4.6 of Volume 7 and no nodes yet for the new statements. None of the statements has a Lean proof. An outside expert has not yet read the result.

### Notes and references

The results are in research notes 112 and 112a, which continue Sections 3.30, 3.34, 3.38 and 3.40, Volume 7, Sections 4.4 and 4.5, and research notes 102, 103a, 106, 106a, 110 and 110a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the solvable vertices are those that the preparation removes.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

The cone argument, the trap, the trap criterion and the climb back are elementary. Research note 112 does not know a source for them.
