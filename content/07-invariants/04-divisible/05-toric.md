---
title: Toric branches with positive residual slope
nodes: [SG000000BE, SG000000BF, SG000000BG, SG000000BH, SG000000CP, SG000000CQ, SG000000CR, SG000000CS, SG000000CT, SG000000CV, SG000000CW, SG000000CX]
sources: [Hir67, CP19, Spi83]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Toric branches with positive residual slope

Section 4.4 proves that Rule 61.9' terminates at the points with $\omega = 0$ (Theorem 4.4.13). The case $\omega > 0$ is open (Conjecture 4.4.6). The natural plan for that case is a lexicographic invariant: first $\omega$, and then a secondary quantity that drops on each run where $\omega$ stays the same. On the period-5 runs of Proposition 4.4.14 such a quantity exists. It is the gap $\frac{e-2}5$, but it is hidden in the exponents, and the proof in Section 4.4 does not explain where it comes from. This section finds the general form of this quantity in a model case, and it shows where the plan stops.

The model case is the *toric model*. It is the part of the rule where the boundary is full, $E = \{0, 1, 2\}$, each new point is the origin of its chart, and the coordinate $z$ stays prepared. Then the rule acts on a finite set of points of $\mathbb Q^3$ by fixed affine maps. The main result is that $\omega$ never goes up in the toric model, and that each run with $\omega$ constant is finite (Theorem 4.5.9). So each toric branch is finite. Let $\ell$ be the length of the longest continuation with $\omega$ constant. Then the pair $(\omega, \ell)$ drops at each step (Corollary 4.5.10). The proof has stages, and each stage has its own explicit quantity that drops. For the family of Proposition 4.4.14, the quantity of the last stage is the hidden gap (Proposition 4.5.11). The second half of the section removes two of the conditions. Theorem 4.5.21 allows each boundary $E$ at chart origins, and Theorem 4.5.28 adds the generic steps to points that are not chart origins (Definition 4.5.22). For the germs with $a_p = 0$ or $a_{2p} = 0$ the coordinate $z$ stays prepared at each point (Lemma 4.5.16), so $\omega$ never goes up (Corollary 4.5.18), and each branch on which no vertex cancels is finite (Corollary 4.5.29).

The plan stops in three places. First, no lexicographic pair that starts with $\omega$ can drop at each step of the rule, because $\omega$ goes up at the steps of Theorems 4.4.7 and 4.4.8 (Proposition 4.5.14). Second, outside the model a step can need a new preparation of $z$, and then $\omega$ can be larger than the value that the model gives (Proposition 4.5.30). The computer finds such a step on germ $63$, and no quantity of this section drops there (Example 4.5.32). Third, monomials can cancel at a point that is not a chart origin, and the model then says nothing.

### The toric model

We keep the setting of Section 4.4. So $p$ is an odd prime, $k$ is a perfect field of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and $f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}$ with $\operatorname{ord} a_i \ge i$. Let $B = \operatorname{lcm}(1, \dots, 2p)$. Up to Example 4.5.15 the boundary is $E = \{0, 1, 2\}$. From Definition 4.5.20 on, $E$ can be any subset. Then all base coordinates are adapted to $E$, each $x_k$ is fixed up to a unit, and the coordinate center $V(z, x_S)$ depends only on $S$. For a nonempty $S \subseteq \{0, 1, 2\}$ we write $\delta_S = \delta(\mathbb 1_S)$. So $\delta_{\{k\}} = \mu_k$ and $\delta_{\{0,1,2\}} = \delta$.

For $u \in \mathbb Q^3$ we write $|u| = u_0 + u_1 + u_2$ and $u_S = \sum_{k \in S} u_k$. For a finite set $U \subset \mathbb Q^3_{\ge 0}$ we put
$$\delta_S(U) = \min_{u \in U} u_S, \qquad \mu_k(U) = \delta_{\{k\}}(U), \qquad \delta(U) = \delta_{\{0,1,2\}}(U), \qquad \omega(U) = \delta(U) - \sum_{k=0}^2 \mu_k(U).$$
For a coordinate $z$ let $U(f, z)$ be the set of the points $\alpha / i$, where $1 \le i \le 2p$ and $x^\alpha$ is a monomial of $a_i$. Since $v_{\mathbb 1_S}(a_i) = \min \alpha_S$ over the monomials $x^\alpha$ of $a_i$, we have $\delta_z(\mathbb 1_S) = \delta_S(U(f, z))$. So if $z$ is simultaneously prepared, then $\delta_S = \delta_S(U(f, z))$ for each $S$, and the invariants of the point are the invariants of the set $U(f, z)$.

**Definition 4.5.1 (the toric model and the toric branches).** Let $U \subset \mathbb Q^3_{\ge 0}$ be finite. A *step* of $U$ has a center $S \subseteq \{0, 1, 2\}$ and a chart $j \in S$, as follows.

1. *Divisorial step.* If $\mu_k(U) \ge 1$ for some $k$, then $S = \{k\} = \{j\}$, with $k$ chosen as in Definition 4.4.5 (1).
2. *Main step.* If $\mu_k(U) < 1$ for all $k$ and $\omega(U) > 0$, then $S$ is a curve $\{k, l\}$ with $\delta_S(U) \ge 1$ and $\delta_S(U) - \mu_k(U) - \mu_l(U) = \omega(U)$, if such a curve exists, and $S = \{0, 1, 2\}$ if no such curve exists. Any $j \in S$ is allowed.

The step replaces each $u \in U$ by the point $u'$ with
$$u'_j = u_S - 1, \qquad u'_k = u_k \quad (k \ne j).$$
The step is *allowed* if the new set $U'$ has $\delta(U') \ge 1$. A *run* of the toric model is a sequence $U_0, U_1, \dots$ in which $U_{n+1}$ comes from $U_n$ by an allowed step. A run stops at $U_n$ if $\omega(U_n) = 0$ or if no step of $U_n$ is allowed.

A *toric branch* of Rule 61.9' is a sequence $\xi_0, \xi_1, \dots$ of the rule (Definition 4.4.5), for any choice among tied centers, with $E = \{0, 1, 2\}$ at $\xi_0$, such that the following holds. If $V(z_n, x_S)$ is the center at $\xi_n$, then $\xi_{n+1}$ is the origin of the chart of some $x_j$ with $j \in S$, and the coordinate $z_{n+1} = z_n / x_j$ is simultaneously prepared at $\xi_{n+1}$. Here $z_0$ is a simultaneously prepared coordinate at $\xi_0$.

At the origin of a chart the boundary is again $\{0, 1, 2\}$: it consists of the exceptional divisor $V(x_j)$, the strict transforms $V(x'_k)$ for $k \in S \setminus \{j\}$, and the $V(x_l)$ for $l \notin S$, and all of them pass through the origin. The moves of the toric model are the moves of the polyhedra game of Hironaka. In that game, Rule 61.9' is one fixed strategy for the player who chooses $S$. Spivakovsky proved that this player has a winning strategy [Spi83]. That result does not say that a given strategy wins, so it does not apply here.

**Lemma 4.5.2 (rigid germs follow the toric model).**

1. Along a toric branch, the sets $U_n = U(f_n, z_n)$ form a run of the toric model. The invariants $\delta$, $\mu_k$, $\delta_S$ and $\omega$ at $\xi_n$ are those of $U_n$, the center of the rule at $\xi_n$ is the center of a step of $U_n$, and $U_{n+1}$ is the image of $U_n$ under that step.
2. If $a_p = 0$ or $a_{2p} = 0$, and $E = \{0, 1, 2\}$, then each sequence of the rule in which each point is the origin of a chart is a toric branch.

*Proof.* (1) Let $V(z, x_S)$ be the center at $\xi_n$ and $j \in S$. At the origin of the chart of $x_j$ the substitution is $x_k = x_j x'_k$ for $k \in S \setminus \{j\}$ and $z = x_j z'$, and $a'_i = a_i / x_j^i$ by Remark 4.4.2 (6). So a monomial $x^\alpha$ of $a_i$ becomes the monomial $x^{\alpha'}$ with
$$\alpha'_j = \alpha_S - i, \qquad \alpha'_k = \alpha_k \quad (k \ne j).$$
Divided by $i$, this is the map of Definition 4.5.1. For a fixed $i$ the map $\alpha \mapsto \alpha'$ is injective. So two monomials of $a_i$ never go to the same monomial, there is no cancellation, and the support of $a'_i$ is the image of the support of $a_i$. Hence $U_{n+1}$ is the image of $U_n$.

Since $z_n$ is simultaneously prepared, the invariants at $\xi_n$ are those of $U_n$, as shown before Definition 4.5.1. The center of Definition 4.4.5 depends only on these invariants. Indeed, the divisorial step depends on the $\mu_k$, and the monomial step is taken when $\omega = 0$. For the main step, $V(z, x_S)$ is permissible if and only if $\delta_S \ge 1$ (Remark 4.4.2 (4)), and since $E$ is full, $\omega(\eta_S) = \delta_S - \sum_{k \in S} \mu_k$. A surface $V(z, x_k)$ is permissible only if $\mu_k \ge 1$, and then the rule takes the divisorial step. So the main step blows up a permissible curve with $\omega(\eta_S) = \omega$ if there is one, since the rule takes the center of largest dimension, and the point otherwise. These are the centers of Definition 4.5.1. Finally, $\xi_{n+1}$ has multiplicity $2p$ if and only if $\operatorname{ord} a'_i \ge i$ for each $i$, that is, if and only if $|u| \ge 1$ for each $u \in U_{n+1}$, that is, $\delta(U_{n+1}) \ge 1$. So the step is allowed.

(2) Let $w$ be one of the seven weights, and suppose that the vertex of $z_n$ for $w$ is solvable with the form $C$. By the properties of a solvable vertex in Section 4.4, $\operatorname{in}_w a_p = 2C^p$ and $\operatorname{in}_w a_{2p} = C^{2p}$, and both are nonzero. This is false, since $a_p = 0$ or $a_{2p} = 0$. So no vertex of $z_n$ is solvable, and $\delta(w) = \delta_{z_n}(w)$ by Remark 4.4.2 (1). The point $\xi_{n+1}$ is the point $z_{n+1} = 0$ of the chart origin. No translation $z_{n+1} - \nu$ with $\nu \ne 0$ is necessary, because each point of multiplicity $2p$ over the center lies on $z_n / x_j = 0$ (Lemma 4.5.16 (1) below). So the coefficients at $\xi_{n+1}$ are the $a'_i = a_i / x_j^i$, and the same coefficient $a_p$ or $a_{2p}$ is $0$ there. By induction $z_n$ is simultaneously prepared at each point, and the sequence is a toric branch. $\square$

A germ with $a_{2p} = 0$ has the factor $z$, so $V(f)$ contains the component $V(z)$. It is reduced if $a_{2p-1} \ne 0$ and $f / z$ is reduced, as in Example 4.5.13 below. So the case of interest is $a_p = 0$. Lemma 4.5.16 below proves (2) at each point of the rule, not only at chart origins.

### The normalised polyhedron and one step

Each point of $U(f, z)$ has the form $\alpha / i$ with $i \le 2p$, so it lies in $\frac1B \mathbb Z^3$. The maps of Definition 4.5.1 keep $\frac1B \mathbb Z^3$. So along a run all points lie in $\frac1B \mathbb Z^3$, and so do $\delta$, $\mu_k$, $\delta_S$ and $\omega$.

**Definition 4.5.3 (normalised points and the bottom face).** Let $U$ be as in Definition 4.5.1 and $\mu = (\mu_0, \mu_1, \mu_2)$, with $\mu_k = \mu_k(U)$. The *normalised points* are the points $v = u - \mu$ with $u \in U$, and $V$ is the set of them. So $V \subset \mathbb Q^3_{\ge 0}$, $\min_{v \in V} v_k = 0$ for each $k$, and $\omega = \min_{v \in V} |v|$. Let $N$ be the convex hull of $V$ plus $\mathbb R^3_{\ge 0}$. The *bottom face* is
$$\mathcal F = N \cap \{|v| = \omega\}.$$
For $S \subseteq \{0, 1, 2\}$ put $\omega_S = \min_{v \in V} v_S$.

So $\delta_S = \omega_S + \sum_{k \in S} \mu_k$, and a curve $S$ has $\omega(\eta_S) = \omega$ if and only if $\omega_S = \omega$. The face $\mathcal F$ is a polytope, since $N \subset \mathbb R^3_{\ge 0}$, and its vertices are points of $V$. The point $\mu$ lies in $N + \mu$ if and only if $0 \in N$, that is, if and only if $\omega = 0$. So $\omega = 0$ means that the polyhedron is the orthant $\mu + \mathbb R^3_{\ge 0}$, as in Theorem 4.4.13.

A map $T \colon \mathbb R^3 \to \mathbb R^3$ is *monotone* if each coordinate of $T(v)$ is an affine function of $v$ with nonnegative coefficients. A monotone map sends the convex hull of a set to the convex hull of its image, and it sends $x + \mathbb R^3_{\ge 0}$ into $T(x) + \mathbb R^3_{\ge 0}$.

**Lemma 4.5.4 (one step).** Let $U'$ come from $U$ by a main step with center $S$ and chart $j \in S$. Then $\omega_S = \omega$: for a curve by Definition 4.5.1 (2), and for the point because $\omega_{\{0,1,2\}} = \omega$.

1. The new normalised points are $V' = T(V)$, where $T(v)_j = v_S - \omega$ and $T(v)_k = v_k$ for $k \ne j$. The map $T$ is monotone. The new boundary slopes are $\mu'_j = \delta_S - 1$ and $\mu'_k = \mu_k$ for $k \ne j$. A divisorial step at $k$ does not change $V$, and it lowers $\mu_k$ and $\delta$ by $1$. So it does not change $\omega$ and $\mathcal F$.
2. The new residual slope is $\omega' = \min_{v \in V}(|v| + v_{S \setminus \{j\}}) - \omega$. So $\omega' \le \omega$, with equality if and only if $|v| + v_{S \setminus \{j\}} \ge 2\omega$ for each $v \in V$.
3. If $\omega' = \omega$, then each point of $\mathcal F$ has its support in $S \setminus \{j\}$, the map $T$ fixes each point of $\mathcal F$, and $\mathcal F \subseteq \mathcal F'$. If $S = \{j, l\}$ is a curve, then $\mathcal F = \{\omega e_l\}$.
4. Along a run on which $\omega$ is constant, $\mathcal F' \ne \mathcal F$ happens at most $\frac12(B\omega + 1)(B\omega + 2)$ times.

*Proof.* (1) For $u \in U$ with $v = u - \mu$ we have $u'_j = u_S - 1 = v_S + \sum_{k \in S} \mu_k - 1$. The minimum over $U$ is $\omega_S + \sum_{k \in S} \mu_k - 1 = \delta_S - 1$. So $\mu'_j = \delta_S - 1$ and $v'_j = u'_j - \mu'_j = v_S - \omega_S = v_S - \omega$. The other coordinates do not change. A divisorial step at $k$ has $S = \{k\}$, so it replaces $u_k$ by $u_k - 1$ for each $u$. So $\mu_k$ and $\delta$ drop by $1$, and $V$ does not change.

(2) We have $|T(v)| = |v| - v_j + v_S - \omega = |v| + v_{S \setminus \{j\}} - \omega$, and $\omega' = \min_{v \in V} |T(v)|$. Take $v \in V$ with $|v| = \omega$. Since $v \ge 0$, we have $v_{S \setminus \{j\}} \le |v| = \omega$, so $|T(v)| \le \omega$. This gives $\omega' \le \omega$, and the condition for equality.

(3) The function $v \mapsto |v| + v_{S \setminus \{j\}}$ is linear with nonnegative coefficients. So if it is at least $2\omega$ on $V$, it is at least $2\omega$ on $N$. For $v \in \mathcal F$ this reads $v_{S \setminus \{j\}} \ge \omega = |v|$. Since $v \ge 0$, the support of $v$ is in $S \setminus \{j\}$. Then $v_j = 0$ and $v_S = |v| = \omega$, so $T(v)_j = 0 = v_j$ and $T(v) = v$. Since $T$ is affine and monotone, $T(N) \subseteq N'$, where $N'$ is the convex hull of $V'$ plus $\mathbb R^3_{\ge 0}$. So $\mathcal F = T(\mathcal F) \subseteq N' \cap \{|v| = \omega'\} = \mathcal F'$. If $S = \{j, l\}$, a point $v \ge 0$ with support in $\{l\}$ and $|v| = \omega$ is $\omega e_l$.

(4) Let $\Lambda$ be the set of the points of $\frac1B \mathbb Z^3_{\ge 0}$ with $|v| = \omega$. It has $\frac12(B\omega + 1)(B\omega + 2)$ elements. The vertices of $\mathcal F$ lie in $\Lambda$. By (1) and (3), $\mathcal F$ does not get smaller along the run. If $\mathcal F' \ne \mathcal F$, then $\mathcal F'$ has a vertex outside $\mathcal F$, so $\mathcal F' \cap \Lambda$ is strictly larger than $\mathcal F \cap \Lambda$. Since $\mathcal F \cap \Lambda$ is not empty, this happens at most $|\Lambda| - 1$ times. $\square$

So along a run on which $\omega$ is constant, $\mathcal F$ is constant after finitely many steps. There are two cases: $\mathcal F$ is the vertex $\omega e_b$ on an axis, or it is not.

### The bottom face is not an axis vertex

**Proposition 4.5.5 (the face is not an axis vertex).** Let $U_0, U_1, \dots$ be a run of the toric model on which $\omega$ and $\mathcal F$ are constant. If $\mathcal F \ne \{\omega e_b\}$ for each $b$, then the run is finite.

*Proof.* Each divisorial step lowers $\delta$ by $1$, and $\delta \ge 1$ along the run. So it is enough to bound the number of main steps. By Lemma 4.5.4 (3), a curve step that keeps $\omega$ needs $\mathcal F = \{\omega e_l\}$. So each main step of the run is a point blowup, in a chart $j$ with $\mathcal F \subseteq \{v_j = 0\}$. If $\mathcal F \subseteq \{v_j = 0\}$ for no $j$, the run has no main step. If $\mathcal F \subseteq \{v_j = 0\} \cap \{v_{j'} = 0\}$ with $j \ne j'$, then $\mathcal F = \{\omega e_b\}$ for the third index $b$, which is excluded. So $j$ is unique. Let $a$ and $c$ be the other two indices.

Follow each point $g \in V_0$ through the run, and put
$$\kappa(g) = g_a + g_c - \omega.$$
A point step in the chart $j$ gives $T(g)_j = |g| - \omega$, $T(g)_a = g_a$ and $T(g)_c = g_c$. So $\kappa(g)$ does not change, and $|T(g)| = |g| + \kappa(g)$. Divisorial steps change nothing.

*Case 1: $\kappa(g) < 0$ for some $g$.* Then each point step lowers $|g|$ by $|\kappa(g)|$. But $|g| \ge \omega$ along the run. So there are at most $(|g| - \omega) / |\kappa(g)|$ point steps.

*Case 2: $\kappa(g) \ge 0$ for each $g$.* Let $T = \{a, c\}$. Then $\omega_T = \omega + \min_g \kappa(g) \ge \omega$. A vertex $v$ of $\mathcal F$ is a point of $V$ with $v_j = 0$ and $|v| = \omega$, so $v_a + v_c = \omega$. Hence $\omega_T = \omega$, and the curve $T$ has $\omega(\eta_T) = \omega$. If $\delta_T = \omega + \mu_a + \mu_c \ge 1$, the curve $T$ is a candidate of Definition 4.5.1 (2). Then the main step is a curve step, and it lowers $\omega$ by Lemma 4.5.4 (3), so this is the last step of the run. If $\omega + \mu_a + \mu_c < 1$, a point step in the chart $j$ gives $\mu'_j = \delta - 1$ by Lemma 4.5.4 (1), and so
$$\delta' = \omega + \mu_a + \mu_c + \mu'_j = \delta - (1 - \omega - \mu_a - \mu_c).$$
The number $1 - \omega - \mu_a - \mu_c$ is positive and lies in $\frac1B \mathbb Z$, so $\delta$ drops by at least $\frac1B$. Point steps in the chart $j$ do not change $\mu_a$ and $\mu_c$, and divisorial steps do not raise them. So $\omega + \mu_a + \mu_c < 1$ stays true, and each point step lowers $\delta$ by at least $\frac1B$. Since $\delta \ge 1$, the run is finite. $\square$

### The bottom face is an axis vertex: the projection to the plane

Now let $\mathcal F = \{A\}$ with $A = \omega e_b$, and let $a$ and $c$ be the other two indices. By Lemma 4.5.4 (3), a main step that keeps $\omega$ is one of the following.

- $P_a$ and $P_c$: the point blowup in the chart of $x_a$ or $x_c$.
- $C_a$ and $C_c$: the curve $\{a, b\}$ in the chart of $x_a$, or the curve $\{c, b\}$ in the chart of $x_c$.

A step in the chart of $x_b$ lowers $\omega$, since the support $\{b\}$ of $A$ is not contained in $S \setminus \{b\}$. The curve $\{a, c\}$ is never a candidate, since $\omega_{\{a,c\}} \le A_a + A_c = 0 < \omega$.

Let $g \in V$ with $g \ne A$ and $g_b \ge \omega$. Then $g \ge A$ in each coordinate. Each step of the list above is monotone and fixes $A$, so the image of $g$ is again at least the image of $A$ in each coordinate. Each invariant of the model is a minimum of a linear function with nonnegative coefficients. So we can omit these points. The other points have
$$w(g) = \omega - g_b > 0.$$
There is at least one of them: some point of $V$ has $g_b = 0 < \omega$, since $\min_V v_b = 0$. For these points put
$$q(g) = (s, t) = \Big(\frac{g_a}{w(g)}, \frac{g_c}{w(g)}\Big).$$
Let $Q$ be the convex hull of the points $q(g)$ plus $\mathbb R^2_{\ge 0}$. Put $m_s = \min_Q s$, $m_t = \min_Q t$, $h = \min_Q(s + t)$ and $\omega_2 = h - m_s - m_t \ge 0$. These minima are reached at the points $q(g)$.

**Lemma 4.5.6 (the projection).** Let $\mathcal F = \{\omega e_b\}$.

1. The steps $P_a$, $P_c$, $C_a$ and $C_c$ do not change $w(g)$, and they act on $q$ by
$$P_a \colon s \mapsto s + t - 1, \qquad P_c \colon t \mapsto s + t - 1, \qquad C_a \colon s \mapsto s - 1, \qquad C_c \colon t \mapsto t - 1,$$
with the other coordinate fixed. Divisorial steps do not change $q$.
2. $Q \subset \{s + t > 1\}$. After one of the four steps, $\omega' = \omega$ if and only if the new set $Q'$ lies in $\{s + t \ge 1\}$, and then $\mathcal F' = \mathcal F$ if and only if $Q' \subset \{s + t > 1\}$.
3. Put $\beta = \mu_b + \omega$. The step $C_a$ is a candidate of Definition 4.5.1 (2) if and only if $m_s \ge 1$ and $\mu_a + \beta \ge 1$, and the same holds for $C_c$ with $m_t$ and $\mu_c$. If $C_a$ or $C_c$ is a candidate, then the main step is a curve step.
4. $q(g) \in \frac1L \mathbb Z^2$, with $L = \operatorname{lcm}(1, \dots, B\omega)$.

*Proof.* (1) For $P_a$ we get $g'_a = |g| - \omega = g_a + g_c - w(g)$, and for $C_a$ we get $g'_a = g_a + g_b - \omega = g_a - w(g)$. In both cases $g_b$ and $g_c$ do not change, so $w(g)$ does not change. Divide by $w(g)$. The steps in the chart of $x_c$ are the same with $a$ and $c$ exchanged.

(2) We have $|g| - \omega = g_a + g_c - w(g) = w(g)(s + t - 1)$. So $|g| > \omega$ if and only if $s + t > 1$. Since $\mathcal F = \{A\}$, each point $g \ne A$ of $V$ has $|g| > \omega$, and so $Q \subset \{s + t > 1\}$. After the step, $\omega' = \min |g'|$, where $A$ and the omitted points do not matter. The face $\mathcal F'$ contains a point $g' \ne A$ exactly when $|g'| = \omega$. A half plane contains $Q'$ if and only if it contains the points $q(g')$.

(3) For a point $g$ with $w(g) > 0$ we have $g_a + g_b = \omega + w(g)(s - 1)$. The point $A$ gives $A_a + A_b = \omega$, and the omitted points give at least $\omega$. So $\omega_{\{a,b\}} = \omega$ if and only if $s \ge 1$ at each $q(g)$, that is, $m_s \ge 1$. Also $\delta_{\{a,b\}} = \omega + \mu_a + \mu_b = \mu_a + \beta$. The rule takes a curve when there is a candidate curve.

(4) We have $w(g) \in \frac1B \mathbb Z$ and $0 < w(g) \le \omega$, so $w(g) = n / B$ with $1 \le n \le B\omega$. Then $g_a / w(g) = B g_a / n \in \frac1n \mathbb Z$, since $B g_a$ is an integer. $\square$

The moves of Lemma 4.5.6 are again moves of a polyhedra game, now in the plane. Put $Q^\circ = Q - (m_s, m_t)$ and $q^\circ = q - (m_s, m_t)$. Then $\min_{Q^\circ} (s + t) = \omega_2$, so $\omega_2$ is the residual slope of the planar game. The moves $C_a$, $C_c$ and the divisorial steps only translate $Q$, so they do not change $Q^\circ$. The move $P_a$ gives $m'_s = h - 1$ and $m'_t = m_t$, so it acts on $q^\circ$ by $s^\circ \mapsto s^\circ + t^\circ - \omega_2$. This is the map $T$ of Lemma 4.5.4 (1) in the plane.

**Proposition 4.5.7 (the stage $\omega_2 > 0$).** Along a run of the toric model on which $\omega$ is constant and $\mathcal F = \{\omega e_b\}$, the planar residual slope $\omega_2$ never goes up, and only finitely many steps of the run have $\omega_2 > 0$.

*Proof.* Only $P_a$ and $P_c$ change $Q^\circ$. Consider $P_a$. The new set $Q'$ is the convex hull of the new points plus $\mathbb R^2_{\ge 0}$, so $h' = \min_q(s + 2t) - 1$ over the points $q = q(g)$. Hence
$$\omega'_2 = h' - m'_s - m'_t = \min_q(s + 2t) - h - m_t = \min_q(s^\circ + 2t^\circ) - \omega_2.$$
Take $q$ with $s^\circ + t^\circ = \omega_2$. Then $s^\circ + 2t^\circ \le 2\omega_2$, because $s^\circ \ge 0$. So $\omega'_2 \le \omega_2$. The same holds for $P_c$.

Now suppose that $\omega_2 > 0$ is constant on a part of the run. Let $\mathcal F_2 = Q^\circ \cap \{s + t = \omega_2\}$ be the planar bottom face. If $P_a$ keeps $\omega_2$, then $s^\circ + 2t^\circ \ge 2\omega_2$ on $Q^\circ$, and on $\mathcal F_2$ this gives $t^\circ \ge \omega_2$, so $\mathcal F_2 = \{(0, \omega_2)\}$. The point $(0, \omega_2)$ is fixed by the planar map of $P_a$, so it stays in $\mathcal F_2$, as in Lemma 4.5.4 (3). A move $P_c$ that keeps $\omega_2$ needs $\mathcal F_2 = \{(\omega_2, 0)\}$, and this set does not contain $(0, \omega_2)$. So after the first $P$ move of this part of the run, all $P$ moves are of the same kind, say $P_a$.

Let $g$ be a point with $t(g) = m_t$. The moves $P_a$ and $C_a$ change neither $t(g)$ nor $m_t$, and $C_c$ lowers both by $1$. So $t(g) = m_t$ stays true. At each move $P_a$,
$$s'(g) - m'_s = s(g) + m_t - 1 - (h - 1) = (s(g) - m_s) - \omega_2,$$
and the moves $C_a$ and $C_c$ do not change $s(g) - m_s$. Since $s(g) - m_s \ge 0$, there are at most $(s(g) - m_s) / \omega_2$ moves $P_a$ in this part of the run. Between two $P$ moves, each $C$ move lowers $m_s$ or $m_t$ by $1$, and by Lemma 4.5.6 (3) it needs this value to be at least $1$. So there are at most $m_s + m_t$ moves $C$ between two $P$ moves. Between two main steps there are finitely many divisorial steps, since each lowers $\delta$ by $1$. So this part of the run is finite. The values of $\omega_2$ lie in $\frac1L \mathbb Z_{\ge 0}$ by Lemma 4.5.6 (4), and they never go up. So $\omega_2$ takes only finitely many positive values, and the stage $\omega_2 > 0$ is finite. $\square$

### The orthant regime

Let $\omega_2 = 0$. Take a point $q$ with $s + t = h$. Since $s \ge m_s$, $t \ge m_t$ and $h = m_s + m_t$, we get $q = (m_s, m_t)$. So $Q = c + \mathbb R^2_{\ge 0}$ with $c = (c_a, c_c) = (m_s, m_t)$, and this stays true, since $\omega_2$ does not go up. We call this the *orthant regime*. Put $h = c_a + c_c$, so $h > 1$, and $\sigma = \mu_a + \mu_c$. At each main step $\mu_a, \mu_c, \mu_b < 1$, since otherwise the rule takes a divisorial step. The steps of the list do not change $\mu_b$, so $\beta = \mu_b + \omega$ is constant, and $\delta = \sigma + \beta$. By Lemmas 4.5.4 and 4.5.6, the run is the following system.

- $C_k$, for $k \in \{a, c\}$, is a candidate if and only if $c_k \ge 1$ and $\mu_k + \beta \ge 1$. It gives $\mu_k \mapsto \mu_k + \beta - 1$ and $c_k \mapsto c_k - 1$.
- $P_k$ is taken only if no $C$ move is a candidate. It gives $\mu_k \mapsto \sigma + \beta - 1$ and $c_k \mapsto h - 1$.
- After each main step in the chart $k$, divisorial steps lower $\mu_k$ by $1$ until $\mu_k < 1$. So $\mu_k$ is reduced modulo $1$. There can be more than one such step, since $\beta$ can be larger than $2$. They do not change $c$.
- The run continues while $h > 1$ and $\delta = \sigma + \beta \ge 1$.

**Proposition 4.5.8 (the orthant regime is finite).** A run of the toric model on which $\omega$ is constant, $\mathcal F = \{\omega e_b\}$ and $\omega_2 = 0$ is finite.

*Proof.* Put $\varepsilon = 1 - \beta$ and $H = \max(c_a, c_c)$. A state is *doubly stuck* if $c_a, c_c \ge 1$ and $\mu_a, \mu_c < \varepsilon$. This needs $\beta < 1$.

*Step 1: a doubly stuck state reaches the end of the run within $B$ steps.* In a doubly stuck state no $C$ move is a candidate, so the move is $P_a$ or $P_c$, say $P_a$. The new value $\mu'_a = \sigma + \beta - 1 = \sigma - \varepsilon$ is less than $\varepsilon \le 1$, since $\sigma < 2\varepsilon$. So no divisorial step follows, and $\mu'_a < \varepsilon$. The new $c'_a = c_a + c_c - 1 \ge 1$. So the new state is again doubly stuck. The new $\sigma' = \sigma - \varepsilon + \mu_c$ is less than $\sigma$ by $\varepsilon - \mu_c > 0$, and this difference lies in $\frac1B \mathbb Z$, so it is at least $\frac1B$. Along the run $\delta \ge 1$, that is, $\sigma \ge \varepsilon$. Since $\sigma < 2\varepsilon \le \varepsilon + 1$, there are fewer than $B$ such moves.

*Step 2: outside the doubly stuck states, $H$ does not go up.* A move $C_k$ lowers $c_k$. Let $P_a$ be the move. If $c_c < 1$, then $c'_a = c_a + c_c - 1 < c_a$. Let $c_c \ge 1$. Then $C_c$ is not a candidate, so $\mu_c + \beta < 1$, that is, $\mu_c < \varepsilon$. If also $c_a \ge 1$, then $C_a$ is not a candidate either, so $\mu_a < \varepsilon$, and the state is doubly stuck. So $c_a < 1$ and $c'_a = c_a + c_c - 1 < c_c \le H$. The move $P_c$ is the same with $a$ and $c$ exchanged.

*Step 3: $H$ stays constant only for finitely many steps.* Suppose first that $c_a < c_c = H$ on a part of the run where $H$ is constant and no state is doubly stuck. A move $C_c$ lowers $H$. A move $P_c$ gives $c'_c = c_a + c_c - 1$. Here $c_a < 1$: if $c_a \ge 1$, then $c_c > 1$, and $P_c$ is taken only if both $C$ moves are blocked, so the state is doubly stuck. So $c'_c < c_c$, and $P_c$ lowers $H$ too. So only $C_a$, $P_a$ and divisorial steps occur, and $c_c$ and $\mu_c$ do not change. There are three cases.

- If $c_c \ge 1$ and $\mu_c \ge \varepsilon$, then $C_c$ is a candidate, so each main step is a curve step. It is not $C_c$, so it is $C_a$, and it lowers $c_a$ by $1$. Since $c_a \ge 0$, this happens finitely often.
- If $c_c \ge 1$ and $\mu_c < \varepsilon$, then $\varepsilon > 0$. A move $P_a$ gives $\mu'_a = \mu_a + \mu_c - \varepsilon < \mu_a$, with no divisorial step since $\mu'_a < 1$. A move $C_a$ needs $\mu_a + \beta \ge 1$ and gives $\mu'_a = \mu_a - \varepsilon < \mu_a$, again with no divisorial step. So $\mu_a \in \frac1B \mathbb Z_{\ge 0}$ drops at each main step, and this happens finitely often.
- If $c_c < 1$, then $c_a < 1$, no $C$ move is a candidate, and $P_a$ lowers $c_a$ by $1 - c_c \ge \frac1L$. Since $c_a \ge 0$, this happens finitely often.

Also $c_a$ never reaches $H$ again, since $c'_a = c_a + c_c - 1 < c_c$ after $P_a$ and $C_a$ lowers $c_a$. If $c_a = c_c = H$, a step that does not start at a doubly stuck state is a move $C_k$, or a move $P_k$ with $H < 1$, since for $H \ge 1$ a move $P_k$ needs both $C$ moves to be blocked. In both cases the two coordinates become different, and $H$ does not change. Then the first case applies.

*Conclusion.* Since $h > 1$, we have $H > \frac12$, and $H \in \frac1L \mathbb Z$ by Lemma 4.5.6 (4). By Step 2, $H$ does not go up until the run reaches a doubly stuck state, and by Step 3 it drops after finitely many steps. So it drops only finitely often, and after finitely many steps the run reaches a doubly stuck state or ends. By Step 1 it then ends within $B$ steps. Between two main steps there are finitely many divisorial steps. $\square$

If $\beta \ge 1$, there are no doubly stuck states, and the proof gives more. A move $C_k$ lowers $h$ by $1$. If $P_a$ is taken, then $C_c$ is not a candidate, and since $\mu_c + \beta \ge 1$ this means $c_c < 1$. So $P_a$ lowers $h$ by $1 - c_c \ge \frac1L$. So each main step lowers $h$ by at least $\frac1L$, and the orthant regime has at most $L(h - 1)$ main steps. This is the case of the family of Proposition 4.4.14, where $\beta = \frac53$.

### Termination along toric branches

**Theorem 4.5.9 (toric branches are finite).** In the toric model, $\omega$ never goes up, and each run on which $\omega$ is constant is finite. So each toric branch of Rule 61.9' is finite. It reaches a point with $\omega = 0$, after which Theorem 4.4.13 applies, or it reaches a center over which no chart origin has multiplicity $2p$. In particular, for each germ with $a_p = 0$ or $a_{2p} = 0$ and $E = \{0, 1, 2\}$, each sequence of the rule through chart origins is finite.

Node: SG000000BE

*Proof.* By Lemma 4.5.4 (2), a main step does not raise $\omega$, and by Lemma 4.5.4 (1) a divisorial step does not change it. Since $\omega \in \frac1B \mathbb Z_{\ge 0}$, it drops only finitely often. So it is enough to show that each run on which $\omega$ is constant is finite.

Take such a run. By Lemma 4.5.4 (4), the face $\mathcal F$ changes only finitely often, so the run is a union of finitely many parts on which $\mathcal F$ is constant. Take such a part. If $\mathcal F$ is not an axis vertex, it is finite by Proposition 4.5.5. If $\mathcal F = \{\omega e_b\}$, its steps with $\omega_2 > 0$ are finitely many by Proposition 4.5.7, and the rest of it is in the orthant regime and is finite by Proposition 4.5.8. So the run is finite.

By Lemma 4.5.2 (1), a toric branch is a run of the toric model. So it reaches $\omega = 0$, or a set $U_n$ with no allowed step, that is, a center over which no chart origin has multiplicity $2p$. In the first case Theorem 4.4.13 bounds the rest of the sequence, for each choice of points. The last claim follows from Lemma 4.5.2 (2). $\square$

**Corollary 4.5.10 (a lexicographic invariant on toric branches).** For a state $U$ of the toric model with $\omega(U) > 0$, let $\ell(U)$ be the supremum of the lengths of the runs from $U$ on which $\omega$ stays equal to $\omega(U)$, over all choices of centers and charts. Then $\ell(U) < \infty$. At each step $U \to U'$ of a run with $\omega(U) > 0$, either $\omega(U') < \omega(U)$, or $\omega(U') = \omega(U)$ and $\ell(U') < \ell(U)$. So the pair $(\omega, \ell)$ decreases strictly in the lexicographic order along each toric branch until $\omega = 0$. Hence Conjecture 4.4.6 holds for the toric branches, for each choice among tied centers. In particular it holds for the sequences through chart origins of each germ with $a_p = 0$ or $a_{2p} = 0$ and $E = \{0, 1, 2\}$.

Node: SG000000BF

*Proof.* A state has finitely many successors, since there are finitely many centers and charts. The runs from $U$ on which $\omega$ is constant form a rooted tree in which each vertex has finitely many children. By Theorem 4.5.9 this tree has no infinite branch, so it is finite by the lemma of König, and $\ell(U)$ is its height. If a step $U \to U'$ keeps $\omega$, each run from $U'$ on which $\omega$ is constant gives a run from $U$ that is one step longer. So $\ell(U) \ge \ell(U') + 1$. $\square$

The function $\ell$ is computable, but it is defined by the search itself. The useful content is the list of the quantities in the proofs, stage by stage: the number of points of $\Lambda$ in the bottom face $\mathcal F$, then $\omega_2$, then $s(g) - m_s$ and $m_s + m_t$, then the larger coordinate $H$ of the corner, then $\mu_a$ or $c_a$, and $\delta$ for the divisorial steps and for the doubly stuck phase. Together they give an explicit lexicographic invariant for each stage.

### The hidden quantity of Section 4.4

**Proposition 4.5.11 (the hidden quantity).** Let $p = 3$, $E = \{0, 1, 2\}$ and $f_{e,g}$ as in Proposition 4.4.14, with $e \ge 3$.

1. The normalised points are $A = (0, 0, \frac{22}{15})$ from $a_3$ and $F^2$, $(\frac75, \frac{3e-5}{15}, 0)$ from $a_5$, and $(\frac76, \frac{g-2}6, \frac45)$ from $a_6$. So $\mathcal F = \{A\}$, with $b = 2$, and the projection sends the last two points to
$$\Big(\frac{21}{22}, \frac{3e - 5}{22}\Big) \qquad \text{and} \qquad \Big(\frac74, \frac{g - 2}4\Big).$$
2. If $11g \ge 6e + 12$, the second point lies in the orthant of the first. Then $Q$ is the orthant at $c = (\frac{21}{22}, \frac{3e-5}{22})$, $\beta = \frac53$, and
$$h - 1 = \frac{3(e - 2)}{22}.$$
3. Along the period of Proposition 4.4.14, each point blowup lowers $h$ by exactly $\frac1{22}$, and the divisorial steps do not change $h$. So $h$ drops by $\frac3{22}$ in each period, as $e \mapsto e - 1$ needs. The gap $\frac{e-2}5$ of Section 4.4 is $\omega(h - 1)$, and the run ends when $h$ reaches $1$, that is, at $e = 2$.

Node: SG000000BH

*Proof.* (1) By Proposition 4.4.14 (1), $\mu = (0, \frac13, \frac15)$ and $\omega = \frac{22}{15}$. The monomial $2x_1x_2^5$ of $a_3$ gives $u = (0, \frac13, \frac53)$, and the monomial $x_1^2x_2^{10}$ of $a_6$ gives the same point. So $v = u - \mu = (0, 0, \frac{22}{15}) = \omega e_2$. The monomial $x_0^7x_1^ex_2$ of $a_5$ gives $u = (\frac75, \frac e5, \frac15)$ and $v = (\frac75, \frac{3e-5}{15}, 0)$. The monomial $x_0^7x_1^gx_2^6$ of $a_6$ gives $u = (\frac76, \frac g6, 1)$ and $v = (\frac76, \frac{g-2}6, \frac45)$. The second point has $|v| = \frac{3e + 16}{15} > \frac{22}{15}$, since $e > 2$, and the third has $|v| = \frac{5g + 49}{30} > \frac{22}{15}$. So $\mathcal F = \{A\}$. The second point has $w = \frac{22}{15}$, and the third has $w = \frac{22}{15} - \frac45 = \frac23$. Divide $(v_0, v_1)$ by $w$.

(2) The condition $\frac{3e-5}{22} \le \frac{g-2}4$ is $11g \ge 6e + 12$, and $\frac{21}{22} < \frac74$. So $Q = c + \mathbb R^2_{\ge 0}$. Then $h = \frac{21}{22} + \frac{3e - 5}{22} = \frac{3e + 16}{22}$, and $\beta = \mu_2 + \omega = \frac15 + \frac{22}{15} = \frac53$.

(3) The point blowups of the period are in the chart of $x_1$, so they are moves $P_c$ with $a = 0$ and $c = 1$. By Lemma 4.5.6 (1), $P_c$ sends $c_1$ to $c_0 + c_1 - 1 = c_1 - \frac1{22}$, and $c_0 = \frac{21}{22}$ does not change, since the period has no step in the chart of $x_0$. By Lemma 4.5.6 (1), divisorial steps do not change $q$. The period has three point blowups, so $h$ drops by $\frac3{22}$, and $\frac{3(e-3)}{22}$ is the value for $e - 1$. The point of $a_6$ goes from $t$ to $t + \frac34$ at each move, so from $\frac{g-2}4$ to $\frac{g+7}4$ in a period, as $g \mapsto g + 9$ needs. Finally $\omega(h - 1) = \frac{22}{15} \cdot \frac{3(e-2)}{22} = \frac{e - 2}5$. At $e = 2$ we have $h = 1$, so by Lemma 4.5.6 (2) the run with $\mathcal F$ constant ends there. $\square$

The proposition explains part (3) of Proposition 4.4.14 in the terms of this section. Since $\beta \ge 1$, the move $C_1$, which blows up the curve $V(z, x_1, x_2)$, is a candidate if and only if $c_1 \ge 1$, that is, $e \ge 9$. So for $3 \le e \le 8$ no curve is a candidate, and the rule blows up the point. The move $C_0$ is never a candidate, since $c_0 = \frac{21}{22} < 1$.

**Example 4.5.12 (germ 57).** Germ $57$ is $f_{9,5}$ (Example 4.4.15). Here $11g = 55 < 6e + 12 = 66$, so the condition of Proposition 4.5.11 (2) fails. The two projected points are $(\frac{21}{22}, 1)$ and $(\frac74, \frac34)$. So $m_s = \frac{21}{22}$, $m_t = \frac34$, $h = \frac{43}{22}$, and
$$\omega_2 = \frac{43}{22} - \frac{21}{22} - \frac34 = \frac14.$$
So the branch starts in the stage $\omega_2 > 0$ of Proposition 4.5.7. Since $m_t = \frac34 < 1$, the move $C_1$ is not a candidate. This agrees with Example 4.4.15, where the value of the curve $V(z, x_1, x_2)$ is $\omega_{\{1,2\}} = \frac{g-2}6 + \frac45 = \frac{13}{10} < \frac{22}{15}$. The first point blowup in the chart of $x_1$ sends the two points to $(\frac{21}{22}, \frac{21}{22})$ and $(\frac74, \frac32)$. Then $m_s = m_t = \frac{21}{22}$ and $h = \frac{21}{11}$, so $\omega_2 = 0$, and the branch is in the orthant regime after one step. After the first period the points are $(\frac{21}{22}, \frac{19}{22})$ and $(\frac74, 3)$, which are the points of $f_{8,14}$, and $h = \frac{20}{11}$. Along the next period $h$ takes the values $\frac{20}{11}, \frac{39}{22}, \frac{19}{11}$ at the point blowups. In the toric model, with all choices of centers and charts, the computer finds $\ell(f_{9,5}) = 41$ and $\ell(f_{8,14}) = 30 = 5(8 - 2)$ [C]. The value $41$ is the branch of Example 4.4.15 that keeps $\omega = \frac{22}{15}$ up to depth $41$.

**Example 4.5.13 (a germ with $a_p = a_{2p} = 0$).** Let $p = 3$, $E = \{0, 1, 2\}$ and
$$f = z^6 + x_0^4 z^5 + x_2^2 z^4 + x_0^5x_1^5x_2^5 z.$$
So $a_1 = x_0^4$, $a_2 = x_2^2$, $a_5 = x_0^5x_1^5x_2^5$, and $a_3 = a_6 = 0$. By Lemma 4.5.2 (2), each sequence of the rule through chart origins is a toric branch. The germ is reduced. Indeed $f = zg$ with $g = z^5 + x_0^4z^4 + x_2^2z^3 + x_0^5x_1^5x_2^5$, and $z$ does not divide $g$. Modulo $3$, $\partial g / \partial z = z^3(2z + x_0^4)$. A common factor of $g$ and $\partial g / \partial z$ would divide $2z + x_0^4$, but $g(x_0^4) = 2x_0^{20} + x_0^{12}x_2^2 + x_0^5x_1^5x_2^5 \ne 0$ in characteristic $3$. So $g$ has no square factor.

The points are $U = \{(4, 0, 0), (0, 0, 1), (1, 1, 1)\}$, and $(1, 1, 1) \ge (0, 0, 1)$, so the last point does not matter. So $\mu = (0, 0, 0)$, $\delta = 1$ and $\omega = 1$. The bottom face is $\mathcal F = \{e_2\}$, so $b = 2$, $a = 0$ and $c = 1$. The point $(4, 0, 0)$ has $w = 1$ and $q = (4, 0)$. So $Q$ is the orthant at $c = (4, 0)$, $\omega_2 = 0$, $h = 4$ and $\beta = \mu_2 + \omega = 1$.

The curve $\{0, 2\}$ has $\delta_{\{0,2\}} = \min(4, 1) = 1$ and $\omega_{\{0,2\}} = 1 = \omega$, and the other two curves have $\delta_S = 0$. So the rule blows up the curve $V(z, x_0, x_2)$. This is the move $C_0$, which is a candidate since $c_0 = 4 \ge 1$ and $\mu_0 + \beta = 1$. In the chart of $x_2$ the point $(0, 0, 1)$ goes to $(0, 0, 0)$, so the origin has multiplicity less than $6$. In the chart of $x_0$ the coefficient $a_1$ becomes $x_0^3$, and $a_2$ and $a_5$ do not change. At the other points over the center in this chart, $x'_2 = \lambda \ne 0$, the coefficient $a'_2 = x_2'^2$ is a unit, so the multiplicity is less than $6$. So the sequence is unique, and it is
$$a_1 = x_0^4 \to x_0^3 \to x_0^2 \to x_0, \qquad c = (4, 0) \to (3, 0) \to (2, 0) \to (1, 0),$$
with $\omega = 1$ and $h = 4, 3, 2, 1$ at the four points. At the last point $h = 1$, so the face $\mathcal F$ grows to the segment from $e_0$ to $e_2$, as in Lemma 4.5.6 (2). Now $\mathcal F$ is not an axis vertex, and in the notation of Proposition 4.5.5 we have $j = 1$ and $\kappa = 0$ at both points. The curve $\{0, 2\}$ is a candidate, since $\delta_{\{0,2\}} = 1$, so the rule blows it up again. In the chart of $x_0$, $a_1 = x_0$ becomes the unit $1$, and in the chart of $x_2$, $a_2$ becomes a unit. So no point of multiplicity $6$ lies over this center, and the sequence ends. The values of $\ell$ at the four points are $3, 2, 1, 0$.

### No lexicographic pair for the rule

**Proposition 4.5.14 (no lexicographic pair that starts with $\omega$).** For each odd prime $p$ there is no function $s$ of the point, with values in a totally ordered set, such that $(\omega, s)$ decreases strictly in the lexicographic order at each step of Rule 61.9' from a point of multiplicity $2p$ to a point of multiplicity $2p$ over the chosen center.

Node: SG000000BG

*Proof.* By Theorem 4.4.8 there is a point $\xi$ at which the rule blows up the point, for each choice of base coordinates and each tie-break, and a point $\xi'$ of multiplicity $2p$ over it with $\omega(\xi) = 1$ and $\omega(\xi') = \frac{p+1}p > 1$. At this step $(\omega, s)$ goes up in the lexicographic order, for each value of $s(\xi)$ and $s(\xi')$. $\square$

Theorem 4.4.7 gives a second family, with $\omega$ from $\frac{p+3}{2(p+1)}$ to $\frac{p+2}{2p}$. The proposition needs only one step at which $\omega$ goes up, so it is a remark on these two theorems more than a new result. In both families the new point is not the origin of its chart, and $z$ must be prepared again there. This agrees with Theorem 4.5.9, where $\omega$ never goes up, and with Proposition 4.5.30 below, by which a rise needs a new preparation. So a proof of Conjecture 4.4.6 for $\omega > 0$ must bound the rises of $\omega$, or use an invariant in which $\omega$ is not the first entry. On the toric branches the pair of Corollary 4.5.10 works.

The second limit is that the maps of the toric model describe only chart origins. At a point with $x'_k = \lambda_k \ne 0$, the substitution $x_k = x_j(\lambda_k + y_k)$ mixes the monomials, $E$ loses the component $V(x_k)$, and $\omega = \delta - \sum_{k \in E} \mu_k$ has fewer terms. If no monomials cancel, the step is again an affine map of the normalised points (Lemma 4.5.23).

**Example 4.5.15 (a step that keeps $\omega$ away from a chart origin).** The search of research note 72 on germ $57$ has the following step at depth $28$ of a cut branch [C]. At the point, $E = \{0, 1, 2\}$, $\delta = \frac75$ and $\mu = (0, \frac23, \frac35)$, so $\omega = \frac75 - \frac23 - \frac35 = \frac2{15}$. The rule blows up the point. In the chart of $x_0$, at the two points with $(x'_1, x'_2) = (0, 1)$ and $(0, 2)$, the new values are $E = \{0, 1\}$, $\delta = \frac65$ and $\mu = (\frac25, \frac23, 0)$. So $\omega = \frac65 - \frac25 - \frac23 = \frac2{15}$, and the step keeps $\omega$. The new point is not a chart origin, and the boundary has lost $V(x_2)$. So the polyhedron does not move by the maps of Definition 4.5.1. But it moves by the generic map of Lemma 4.5.23 below, and Example 4.5.25 shows that the quantities $\mathcal F$, $h$ and $H$ of the orthant regime are defined at this step and do not go up.

### Rigid germs at each point

Lemma 4.5.2 (2) is a statement about chart origins. Its argument works at each point over the center, and one of the two conditions is sufficient.

**Lemma 4.5.16 (rigid germs stay prepared at each point).** Suppose that $a_p = 0$ or $a_{2p} = 0$, and let $E$ be any boundary. Let $\xi_0, \xi_1, \dots$ be a sequence of the rule, for any choice among tied centers and any choice of points. Let $z_0$ be simultaneously prepared at $\xi_0$, and let $z_{n+1} = z_n / x_j$ in the chart of $x_j$ that contains $\xi_{n+1}$.

1. Each point of multiplicity $2p$ over the center at $\xi_n$ lies on $z_n / x_j = 0$. So no translation $z_n / x_j - \nu$ with $\nu \ne 0$ occurs.
2. If $a_p = 0$ at $\xi_0$, then the coefficient $a_p$ of the strict transform $f_n$ in the coordinate $z_n$ is $0$ for each $n$. The same holds for $a_{2p}$.
3. At each $\xi_n$ the vertex of $z_n$ is not solvable for any weight. So $z_n$ is simultaneously prepared, and the rule never changes $z$.

Node: SG000000CP

*Proof.* We use induction on $n$. At $\xi_0$, (2) is the hypothesis. Suppose that (2) holds at $\xi_n$, and write $z = z_n$, $f = f_n$.

(3) at $\xi_n$. Let $w$ be a weight, and suppose that the vertex of $z$ for $w$ is solvable with the form $C \ne 0$. By the properties of a solvable vertex in Section 4.4, $\operatorname{in}_w a_p = 2C^p$ and $\operatorname{in}_w a_{2p} = C^{2p}$. Both are nonzero, since $p$ is odd. This is false, because $a_p = 0$ or $a_{2p} = 0$. So no vertex of $z$ is solvable, and $\delta(w) = \delta_z(w)$ for the seven weights by Remark 4.4.2 (1).

(1) at $\xi_n$. Let $V(z, x_S)$ be the center and $j \in S$. The center is permissible, so $a_i \in (x_S)^i$ for each $i$. In the chart of $x_j$ put $x_k = x_j x'_k$ for $k \in S \setminus \{j\}$ and $z = x_j z'$. Then $f = x_j^{2p} f'$ with
$$f' = z'^{2p} + \sum_{i=1}^{2p} a'_i z'^{2p-i}, \qquad a'_i = \sigma^*(a_i) / x_j^i,$$
where $\sigma^*$ is the substitution. Let $\xi'$ be a point of multiplicity $2p$ of $V(f')$ over $\xi_n$. Let $\eta$ be its image in the blown up base, $\kappa$ the residue field of $\eta$, and $\nu \in \kappa$ the value of $z'$ at $\xi'$. Reduce the coefficients of $f'$ modulo the maximal ideal of $\eta$. This gives a monic polynomial $\bar f' \in \kappa[z']$ of degree $2p$. It vanishes to order at least $2p$ at $\nu$, because $f'$ has order $2p$ at $\xi'$. So $\bar f' = (z' - \nu)^{2p}$. Its coefficient of $z'^p$ is $\binom{2p}{p}(-\nu)^p$, and its constant term is $\nu^{2p}$. By the theorem of Lucas, $\binom{2p}{p} \equiv \binom21\binom00 = 2 \pmod p$, which is not $0$. If $a_p = 0$, then $a'_p = 0$, so $2(-\nu)^p = 0$ and $\nu = 0$. If $a_{2p} = 0$, then $a'_{2p} = 0$, so $\nu^{2p} = 0$ and $\nu = 0$.

(2) at $\xi_{n+1}$. By (1), $z_{n+1} = z'$, and the coefficients of $f_{n+1}$ in $z_{n+1}$ are the $a'_i$. If $a_p = 0$, then $a'_p = \sigma^*(0) / x_j^p = 0$, and the same holds for $a_{2p}$. This completes the induction. $\square$

Remark 4.4.2 (6) gives (1) when $\delta > 1$ or $\mu_k > 0$ for some $k \in E$. The lemma needs no such condition. As noted after Lemma 4.5.2, the case of interest is $a_p = 0$, because a germ with $a_{2p} = 0$ has the factor $z$. To go from the lemma to the behaviour of $\omega$ we need two facts from research note 61.

**Remark 4.5.17 (two facts from research note 61).** Let $z$ be simultaneously prepared at $\xi$, with $\omega(\xi) > 0$. Let $V(z, x_S)$ be the center of a divisorial step or of a main step of the rule, and let $\xi'$ be a point of multiplicity $2p$ in the chart of $x_j$ over it, at which $z' = z / x_j$ vanishes. Let $E'$ be the new boundary. Write $\delta_{z'}$ and $\mu_k(z') = \delta_{z'}(e_k)$ for the values at the coordinate $z'$ at $\xi'$, and put $\omega_{z'}(\xi') = \delta_{z'} - \sum_{k \in E'} \mu_k(z')$.

1. $\omega_{z'}(\xi') \le \omega(\xi)$. This is Proposition 61.11 of research note 61. It uses that $\omega$ is constant along the center: for a curve this is the condition $\omega(\eta_S) = \omega$ of the main step.
2. If the vertex of $z'$ for the weight $(1, 1, 1)$ is not solvable, then $\omega(\xi') \le \omega_{z'}(\xi') \le \omega(\xi)$. This is Corollary 61.12 of note 61. It follows from (1): by Remark 4.4.2 (1), $\delta(\xi') = \delta_{z'}$, and $\mu'_k \ge \mu_k(z')$ for each $k$, since $\mu'_k$ is a supremum over the coordinates. Subtract.

**Corollary 4.5.18 ($\omega$ never goes up on rigid germs).** Suppose that $a_p = 0$ or $a_{2p} = 0$. Then $\omega(\xi_{n+1}) \le \omega(\xi_n)$ at each step of each sequence of the rule, for any choice among tied centers and any choice of points.

Node: SG000000CQ

*Proof.* If $\omega(\xi_n) = 0$, then $\omega(\xi_{n+1}) = 0$ by Theorem 4.4.13. Otherwise the rule takes a divisorial step or a main step. By Lemma 4.5.16 (1), $z_n / x_j$ vanishes at $\xi_{n+1}$, and by Lemma 4.5.16 (3) at $\xi_{n+1}$, its vertex for $(1, 1, 1)$ is not solvable. So Remark 4.5.17 (2) applies. $\square$

So the rises of $\omega$ in Theorems 4.4.7 and 4.4.8 need $a_p \ne 0$ and $a_{2p} \ne 0$. In both, the new point is not a chart origin and $z$ must be prepared again. The next example shows that a new preparation can be necessary also at a chart origin when $a_p \ne 0$ and $a_{2p} \ne 0$. So the condition in the definition of a toric branch that $z$ stays prepared is a real condition.

**Example 4.5.19 (a new preparation at a chart origin).** Let $p = 3$, $E = \{0, 1, 2\}$ and
$$a_1 = 2x_0x_1^2, \qquad a_3 = 2x_0^3x_1^3x_2^3, \qquad a_4 = x_0^8x_2^9, \qquad a_6 = x_0^6x_1^6x_2^6 + x_0^4x_1^4x_2^{13},$$
with $a_2 = a_5 = 0$. The points are $(1, 2, 0)$ from $a_1$, $(1, 1, 1)$ from $a_3$ and $a_6$, $(2, 0, \frac94)$ from $a_4$ and $(\frac23, \frac23, \frac{13}6)$ from $a_6$. So $\delta_z = 3$, $\mu = (\frac23, 0, 0)$ and $\omega = \frac73$. The coordinate $z$ is simultaneously prepared: for $(1,1,1)$, $e_1$, $e_2$, $(1,0,1)$ and $(0,1,1)$ a rigid coefficient reaches the slope, for $e_0$ the slope $\frac23$ is not an integer, and for $(1,1,0)$ the slope is $\frac43$, also not an integer. The values of the curves are $\omega(\eta_{01}) = \frac43 - \frac23$, $\omega(\eta_{02}) = 1 - \frac23$ and $\omega(\eta_{12}) = 2$, all less than $\omega$. So the rule blows up the point. At the origin of the chart of $x_0$, with $x_1, x_2$ for the new coordinates,
$$a'_1 = 2x_0^2x_1^2, \qquad a'_3 = 2x_0^6x_1^3x_2^3, \qquad a'_4 = x_0^{13}x_2^9, \qquad a'_6 = x_0^{12}x_1^6x_2^6 + x_0^{15}x_1^4x_2^{13}.$$
For the weight $(1, 1, 0)$ the slopes are $4$, $3$, $\frac{13}4$, $3$ and $\frac{19}6$. The least value $3$ is an integer, only $a'_3$ and $a'_6$ reach it, and with $C = x_0^2x_1x_2$ we have $\operatorname{in} a'_3 = 2C^3$ and $\operatorname{in} a'_6 = C^6$. So this vertex is solvable, and $z'$ is not simultaneously prepared. In terms of $\xi$, the weight $(1, 1, 0)$ at the new point comes from the weight $(1, 2, 1)$ at $\xi$, and the vertex of $z$ for $(1, 2, 1)$ is solvable with $C = x_0x_1x_2$. So $z$ was prepared for the seven weights, but not for this one. The value $\omega(\xi') = 2$ is the same for $z'$ and for the new coordinate, since the vertices of $z'$ for $(1, 1, 1)$ and the $e_k$ are not solvable. But the value $\delta(1, 1, 0)$ at $\xi'$ is larger than the value $3$ that $U(f', z')$ gives, so the set $U(f', z')$ does not give the value of the curve $V(z', x_0, x_1)$, and the next step need not be a step of the toric model.

### Any boundary at chart origins

**Definition 4.5.20 (the toric model with a boundary).** A *state* is a pair $(U, E)$, where $U \subset \mathbb Q^3_{\ge 0}$ is finite and $E \subseteq \{0, 1, 2\}$. Put $\delta_S(U)$, $\mu_k(U)$ and $\delta(U)$ as before Definition 4.5.1, and
$$\omega(U, E) = \delta(U) - \sum_{k \in E} \mu_k(U), \qquad \omega_S(U, E) = \delta_S(U) - \sum_{k \in S \cap E} \mu_k(U).$$
A step of $(U, E)$ is one of the following.

1. *Divisorial step.* If $\mu_k(U) \ge 1$ for some $k$, in $E$ or not, then $S = \{k\} = \{j\}$, with $k$ chosen as in Definition 4.4.5 (1).
2. *Main step.* If $\mu_k(U) < 1$ for all $k$ and $\omega(U, E) > 0$, then $S$ is a curve $\{k, l\}$ with $\delta_S(U) \ge 1$ and $\omega_S(U, E) = \omega(U, E)$, if such a curve exists, and $S = \{0, 1, 2\}$ otherwise. Any $j \in S$ is allowed.

The step replaces each $u \in U$ by $u'$ with $u'_j = u_S - 1$ and $u'_k = u_k$ for $k \ne j$, and $E$ by $E \cup \{j\}$. It is *allowed* if $\delta(U') \ge 1$, and runs are as in Definition 4.5.1. The *normalised points* of $(U, E)$ are the points $v$ with $v_k = u_k - \mu_k(U)$ for $k \in E$ and $v_k = u_k$ for $k \notin E$. The sets $V$ and $N$, the face $\mathcal F$ and the numbers $\omega_S = \min_{v \in V} v_S$ are as in Definition 4.5.3, with these $v$. A *toric branch with boundary* $E$ is a sequence of the rule through chart origins, in the coordinates of the charts, such that the coordinate $z_{n+1} = z_n / x_j$ is simultaneously prepared at each $\xi_{n+1}$.

For $E = \{0, 1, 2\}$ this is Definition 4.5.1. In general $v \ge 0$ and $\min_{v \in V} v_k = 0$ for $k \in E$, but for a free $k$ the minimum of $v_k$ is $\mu_k(U)$, which can be positive. We have $|v| = |u| - \sum_{k \in E} \mu_k$ and $v_S = u_S - \sum_{k \in S \cap E} \mu_k$, so $\omega(U, E) = \min_{v \in V} |v|$ and $\omega_S(U, E) = \omega_S$. At the origin of the chart of $x_j$ the new boundary is $E \cup \{j\}$: the exceptional divisor and the strict transforms of the components of $E$ pass through the origin, and the coordinate hyperplanes $V(x'_k)$ with $k \notin E$ are not components of the boundary. The proof of Lemma 4.5.2 (1) applies with no change, because Remark 4.4.2 (4) holds for any base coordinates adapted to $E$ and $\omega(\eta_S) = \omega_S(U, E)$. So a toric branch with boundary $E$ gives a run of the toric model with a boundary. In the orthant regime we write $\tilde\mu_k = \mu_k$ for $k \in E$ and $\tilde\mu_k = 0$ for $k \notin E$, and we put $\beta = \omega + \tilde\mu_b$ and $\sigma = \tilde\mu_a + \tilde\mu_c$.

**Theorem 4.5.21 (any boundary at chart origins).** In the toric model with a boundary, for each $E$, $\omega$ never goes up, and each run on which $\omega$ is constant is finite. So each toric branch with boundary $E$ is finite. It reaches a point with $\omega = 0$, after which Theorem 4.4.13 applies, or a center over which no chart origin has multiplicity $2p$.

Node: SG000000CR

*Proof.* We go through the proof of Theorem 4.5.9 and check each step.

*One step.* Let the main step have center $S$ and chart $j$. Then $\omega_S = \omega$. For $u \in U$ we have $u'_j = u_S - 1 = v_S + \sum_{k \in S \cap E} \mu_k - 1$, with minimum $\delta_S - 1$. So $\mu'_j = \delta_S - 1$, and since $j \in E \cup \{j\}$,
$$v'_j = u'_j - \mu'_j = v_S - \omega_S = v_S - \omega.$$
This holds whether $j$ was in $E$ or not. For $k \ne j$ the coordinate $u_k$, the minimum $\mu_k$ and the membership of $k$ in $E$ do not change, so $v'_k = v_k$. So $V' = T(V)$ with the map $T$ of Lemma 4.5.4 (1). A divisorial step at $k \in E$ does not change $V$ and lowers $\delta$ and $\mu_k$ by $1$. A divisorial step at $k \notin E$ puts $k$ into $E$ with $\mu'_k = \mu_k - 1$, so
$$\omega' = (\delta - 1) - \sum_{l \in E} \mu_l - (\mu_k - 1) = \omega - \mu_k \le \omega - 1,$$
and it ends each run on which $\omega$ is constant. The proofs of Lemma 4.5.4 (2), (3) and (4) use only that $v \ge 0$, that $T$ is monotone and that $V \subset \frac1B \mathbb Z^3$. So they hold here.

*The face is not an axis vertex.* In the proof of Proposition 4.5.5, $j$ is unique as before, and the invariance of $\kappa(g)$ and Case 1 do not change. In Case 2 put $\sigma_T = \sum_{k \in T \cap E} \mu_k$. Then $\delta_T = \omega_T + \sigma_T = \omega + \sigma_T$. If $\omega + \sigma_T \ge 1$, the curve $T$ is a candidate and the next main step lowers $\omega$. Otherwise a point step in the chart $j$ gives $\mu'_j = \delta - 1$ with $j \in E'$, so $\delta' = \omega + \sigma_T + \mu'_j = \delta - (1 - \omega - \sigma_T)$. Point steps in the chart $j$ do not change $\sigma_T$, and divisorial steps at $k \in E$ do not raise it. So $\delta$ drops by at least $\frac1B$ at each point step, and the run is finite.

*The face is an axis vertex.* Let $\mathcal F = \{\omega e_b\}$. First suppose that some point $g \in V$ has $w(g) = \omega - g_b > 0$. This holds if $b \in E$, since then $\min_V v_b = 0$. Lemma 4.5.6 holds with one change in (3): $\delta_{\{a,b\}} = \omega_{\{a,b\}} + \tilde\mu_a + \tilde\mu_b$, so $C_a$ is a candidate if and only if $m_s \ge 1$ and $\tilde\mu_a + \beta \ge 1$. Proposition 4.5.7 uses only the set $Q$, so it holds. In the orthant regime, $\delta = \omega + \sum_{k \in E} \mu_k = \sigma + \beta$, a move $C_k$ gives $\mu'_k = \delta_{\{k,b\}} - 1 = \tilde\mu_k + \beta - 1$ and a move $P_k$ gives $\mu'_k = \delta - 1 = \sigma + \beta - 1$, and after each of them $k \in E$. So the system before Proposition 4.5.8 holds with $\tilde\mu$ for $\mu$. A free coordinate $k \in \{a, c\}$ has $\tilde\mu_k = 0$ until the first main step in the chart of $x_k$, and then it is in $E$. The index $b$ is never the chart, so $\tilde\mu_b$ and $\beta$ do not change after the first main step. Proposition 4.5.8 uses only the system, so it holds.

Now suppose that $w(g) \le 0$ for each $g \in V$. Then $b \notin E$, each point of $V$ is at least $A = \omega e_b$ in each coordinate, and $N = A + \mathbb R^3_{\ge 0}$. The main steps that keep $\omega$ are $P_a$, $P_c$, $C_a$ and $C_c$, as before. They are monotone and fix $A$, so this case stays true along the run. Here $\beta = \omega$ and $\mu_b(U) = \min_V v_b \ge \omega$. If $\omega \ge 1$, then $\mu_b(U) \ge 1$, so the rule takes divisorial steps before the next main step. Those at indices of $E$ do not change $\omega$ and $\mu_b$, and the one at the free index $b$ lowers $\omega$ by $\mu_b \ge 1$. So the run ends. Let $\omega < 1$. Each curve $\{k, b\}$ has $\omega_{\{k,b\}} = \omega$, so $C_k$ is a candidate if and only if $\tilde\mu_k + \beta \ge 1$. A move $C_a$ gives $\delta' = \delta - (1 - \beta)$. A move $P_a$ is taken only if $C_c$ is not a candidate, that is, $\tilde\mu_c + \beta < 1$, and it gives $\delta' = \delta - (1 - \beta - \tilde\mu_c)$. The same holds with $a$ and $c$ exchanged. So each main step lowers $\delta$ by a positive element of $\frac1B \mathbb Z$, each divisorial step lowers it by $1$, and the run is finite.

*Conclusion.* As in the proof of Theorem 4.5.9, $\omega$ does not go up, $\mathcal F$ changes only finitely often along a run with $\omega$ constant, and each part with $\mathcal F$ constant is finite. A toric branch with boundary $E$ is a run of the model, so it reaches $\omega = 0$ or a set with no allowed step. $\square$

### Steps away from chart origins

Now let the new point be a rational point with some $\lambda_k \ne 0$. Let $z$ be simultaneously prepared at $\xi$, let $V(z, x_S)$ be the center of a main step of the rule, and let $j \in S$. Let $\xi'$ be the point of the chart of $x_j$ with $x'_k = \lambda_k \in k$ for $k \in S \setminus \{j\}$, at which $z' = z / x_j$ vanishes, and put $K = \{k : \lambda_k \ne 0\}$. We assume $K \ne \emptyset$. The coordinates of the chart at $\xi'$ are $x_j$, the $y_k = x'_k - \lambda_k$ for $k \in K$, the $x'_k$ for $k \in S \setminus (K \cup \{j\})$ and the $x_l$ for $l \notin S$. The new boundary is
$$E' = \{j\} \cup (E \setminus K),$$
since the strict transform of $V(x_k)$ passes through $\xi'$ if and only if $\lambda_k = 0$, and the strict transform of $V(x_j)$ does not meet the chart of $x_j$. A monomial $x^\alpha$ of $a_i$, divided by $x_j^i$, becomes
$$x_j^{\alpha_S - i} \prod_{k \in K} (\lambda_k + y_k)^{\alpha_k} \prod_{k \in S \setminus (K \cup \{j\})} x_k'^{\alpha_k} \prod_{l \notin S} x_l^{\alpha_l}.$$
Its lowest term is the term with $y_k^0$ for each $k \in K$, and it has the coefficient $\prod_{k \in K} \lambda_k^{\alpha_k} \ne 0$. Each other term is larger in each coordinate. Divide the exponents by $i$. For $u \in \mathbb Q^3$ put
$$\pi(u)_j = u_S - 1, \qquad \pi(u)_k = 0 \quad (k \in K), \qquad \pi(u)_l = u_l \quad (l \notin K \cup \{j\}).$$
So all points of the new germ lie in $\pi(U) + \mathbb R^3_{\ge 0}$. Several monomials of one $a_i$ can have the same lowest term, and then their coefficients can cancel.

**Definition 4.5.22 (generic steps).** The step from $\xi$ to $\xi'$ is *generic* if the following two conditions hold.

- (G1) For each vertex $P$ of $\pi(U) + \mathbb R^3_{\ge 0}$ and each $i$ such that $a_i$ has a monomial $x^\alpha$ with $\pi(\alpha / i) = P$, the sum of the coefficients of the lowest terms of these monomials is not $0$.
- (G2) The coordinate $z'$ is simultaneously prepared at $\xi'$.

The pair $(\pi(U), E')$ is the *model image* of $(U, E)$.

Under (G1) the convex hull of the points of $U(f', z')$ plus $\mathbb R^3_{\ge 0}$ is the convex hull of $\pi(U) + \mathbb R^3_{\ge 0}$. It is contained in it, and it contains each of its vertices. The values $\delta_{z'}(w)$ are minima of linear functions with nonnegative coefficients over this polyhedron, so they are the invariants of the set $\pi(U)$. Under (G2) they are the invariants of the point $\xi'$.

**Lemma 4.5.23 (the generic step).** In this setting, let $v$ be the normalised points of $(U, E)$, $\omega = \omega(U, E)$ and $\mathcal F$ the bottom face. Let
$$T_N(v)_j = v_S - \omega, \qquad T_N(v)_k = 0 \quad (k \in K), \qquad T_N(v)_l = v_l \quad (l \notin K \cup \{j\}).$$
Then the normalised points of $(\pi(U), E')$ are the points $T_N(v)$, and
$$\omega'' = \omega(\pi(U), E') = \min_{v \in V} \big(|v| + v_{S \setminus (K \cup \{j\})}\big) - \omega \;\le\; \omega' = \min_{v \in V} \big(|v| + v_{S \setminus \{j\}}\big) - \omega \;\le\; \omega,$$
where $\omega'$ is the value at the origin of the chart of $x_j$. If the step is generic, then $\omega(\xi') = \omega''$. Also, the following hold.

1. If $K = S \setminus \{j\}$, then $\omega'' = 0$.
2. Let $S = \{j, k, l\}$ and $K = \{k\}$. For the points $g \in V$ with $w(g) = \omega - g_l > 0$ put $(s, t) = (g_j, g_k) / w(g)$, and let $h$ be the least value of $s + t$ on these points, with $h = +\infty$ if there is no such point. Then $\omega'' = \omega$ if and only if $\mathcal F = \{\omega e_l\}$ and $h \ge 2$. In this case the bottom face of $(\pi(U), E')$ is $\{\omega e_l\}$ if $h > 2$, and it contains a point other than $\omega e_l$ if $h = 2$.
3. In the case of (2) with $\omega'' = \omega$ and $2 < h < \infty$, the new projected polyhedron in the coordinates $(s, t) = (v_j, v_k) / w$ is $(h - 1, 0) + \mathbb R^2_{\ge 0}$. So its planar residual slope is $0$, and the coordinate $k$ is free with $u_k = 0$ at each point of $\pi(U)$.

Node: SG000000CS

*Proof.* The new slopes are $\mu''_j = \min_u (u_S - 1) = \delta_S - 1$, $\mu''_k = 0$ for $k \in K$, and $\mu''_l = \mu_l$ for $l \notin K \cup \{j\}$. Also $j \in E'$, each $k \in K$ is free in $E'$, and for $l \notin K \cup \{j\}$ we have $l \in E'$ if and only if $l \in E$. Since $\omega_S = \omega$ for the center, $u_S - \delta_S = v_S - \omega_S = v_S - \omega$. So the normalised image of $u$ has the coordinates $v_S - \omega$ at $j$, $0$ at $k \in K$ and $v_l$ at the other $l$. This is $T_N(v)$. Then
$$|T_N(v)| = v_S - \omega + \sum_{l \notin K \cup \{j\}} v_l = |v| + v_{S \setminus (K \cup \{j\})} - \omega,$$
since $\sum_{l \notin K \cup \{j\}} v_l = v_{S^c} + v_{S \setminus (K \cup \{j\})}$. This gives the formula for $\omega''$, and $\omega'' \le \omega'$ because $v \ge 0$. The bound $\omega' \le \omega$ is Lemma 4.5.4 (2), in the form of the proof of Theorem 4.5.21. If the step is generic, the invariants of $\xi'$ are those of $\pi(U)$, as shown after Definition 4.5.22.

(1) Here $S \setminus (K \cup \{j\})$ is empty, so $\omega'' = \min |v| - \omega = 0$.

(2) Now $\omega'' = \min_{v \in V}(|v| + v_l) - \omega$, and the minimum over $V$ of a linear function with nonnegative coefficients is its minimum over $N$. A point $v \in \mathcal F$ has $|v| = \omega$ and $v_l \le \omega$, so $|v| + v_l \le 2\omega$, with equality only for $v = \omega e_l$. So if $\mathcal F \ne \{\omega e_l\}$, then $\omega'' < \omega$. Let $\mathcal F = \{\omega e_l\}$. A point $g$ with $w(g) \le 0$ has $|g| + g_l \ge 2g_l \ge 2\omega$, with equality only for $g = \omega e_l$. A point $g$ with $w(g) > 0$ has
$$|g| + g_l - 2\omega = g_j + g_k - 2w(g) = w(g)(s + t - 2).$$
So $\omega'' = \omega$ if and only if $s + t \ge 2$ at each such point, that is, $h \ge 2$. The map $T_N$ is monotone, so it sends $N$ into the polyhedron $N''$ of the new normalised points, and it fixes $\omega e_l$. The new bottom face consists of the points of $N''$ with $|v| = \omega$. Its vertices are points $T_N(g)$ with $|g| + g_l = 2\omega$, that is, $g = \omega e_l$ or $s + t = 2$. So it is $\{\omega e_l\}$ if $h > 2$, and it contains another point if $h = 2$.

(3) The map $T_N$ keeps $v_l$, so it keeps $w$. For a point with $w > 0$ it gives
$$s' = \frac{g_j + g_k + g_l - \omega}{w} = \frac{g_j + g_k - w}{w} = s + t - 1, \qquad t' = 0.$$
The points with $w \le 0$ are at least $\omega e_l$ in each coordinate, and so are their images. So the new projected polyhedron is the convex hull of the points $(s + t - 1, 0)$ plus $\mathbb R^2_{\ge 0}$, which is $(h - 1, 0) + \mathbb R^2_{\ge 0}$. Its least value of $s + t$ is $h - 1$, which is the sum of the least values of $s$ and of $t$. $\square$

**Corollary 4.5.24 (the generic steps that keep $\omega$).** A generic step to a point with $K \ne \emptyset$ keeps $\omega$ only if the center is the closed point, $K = \{k\}$ has one element, and the bottom face is the vertex $\omega e_l$ for the third index $l$, with $h \ge 2$. Each other generic step to a point with $K \ne \emptyset$ lowers $\omega$. A generic step over a curve with $\lambda \ne 0$, or over the point with two nonzero $\lambda_k$, reaches $\omega = 0$, after which Theorem 4.4.13 applies.

Node: SG000000CT

*Proof.* A divisorial center has $S = \{j\}$, so all its points have $K = \emptyset$. For a curve $S = \{j, k\}$ with $K \ne \emptyset$ we have $K = \{k\} = S \setminus \{j\}$, and for the point with two nonzero $\lambda_k$ we have $K = S \setminus \{j\}$. In these cases $\omega'' = 0 < \omega$ by Lemma 4.5.23 (1). The remaining case is the point with one nonzero $\lambda_k$, and there Lemma 4.5.23 (2) applies. $\square$

**Example 4.5.25 (the step of germ 57 is generic).** We continue Example 4.5.15. At the point the germ has
$$a_3 = 2x_0x_1^2x_2^2, \qquad a_5 = x_1^4x_2^3, \qquad a_6 = x_0^2x_1^4x_2^4 + x_0^{1170}x_1^{541}x_2^{414},$$
and $a_1 = a_2 = a_4 = 0$ [C]. The points are $(\frac13, \frac23, \frac23)$ from $a_3$ and from the first monomial of $a_6$, and $(0, \frac45, \frac35)$ from $a_5$. The last monomial of $a_6$ is far above them. So $\delta_z = \frac75$, $\mu = (0, \frac23, \frac35)$ and $\omega = \frac2{15}$. The coordinate $z$ is simultaneously prepared: for $(1,1,1)$, $e_1$, $e_2$, $(1,1,0)$, $(1,0,1)$ and $(0,1,1)$ the slopes are $\frac75$, $\frac23$, $\frac35$, $\frac45$, $\frac35$ and $\frac43$, which are not integers, and for $e_0$ the rigid $a_5$ reaches the slope $0$. The normalised points are $(\frac13, 0, \frac1{15})$ and $(0, \frac2{15}, 0)$, so $\mathcal F = \{\omega e_1\}$. The curve $\{1, 2\}$ has $\delta_{\{1,2\}} = \frac43$ and value $\frac43 - \frac23 - \frac35 = \frac1{15} < \omega$, and the other two curves have $\delta_S < 1$. So the rule blows up the point. The projection from $\omega e_1$ sends $(\frac13, 0, \frac1{15})$, with $w = \frac2{15}$, to $(s, t) = (\frac52, \frac12)$ in the coordinates $(v_0, v_2) / w$. So $Q$ is the orthant at $c = (\frac52, \frac12)$, $h = 3$, $\omega_2 = 0$, and $\beta = \mu_1 + \omega = \frac45$.

Take the point $\lambda = (\lambda_1, \lambda_2) = (0, \lambda_2)$ with $\lambda_2 \ne 0$ in the chart of $x_0$. So $j = 0$, $K = \{2\}$ and $l = 1$. With $x_1 = x_0x'_1$, $x_2 = x_0(\lambda_2 + y)$ and $z = x_0z'$,
$$a'_3 = 2x_0^2x_1'^2(\lambda_2 + y)^2, \qquad a'_5 = x_0^2x_1'^4(\lambda_2 + y)^3, \qquad a'_6 = x_0^4x_1'^4(\lambda_2 + y)^4 + \dots .$$
Each coefficient has one monomial near the polyhedron, so (G1) holds. The points are $(\frac23, \frac23, 0)$ and $(\frac25, \frac45, 0)$. The slopes of $z'$ for $(1,1,1)$, $e_0$, $e_1$, $(1,1,0)$, $(1,0,1)$ and $(0,1,1)$ are $\frac65$, $\frac25$, $\frac23$, $\frac65$, $\frac25$ and $\frac23$, which are not integers, and for $e_2$ the rigid $a'_5$ has a term with $y^0$ and reaches the slope $0$. So (G2) holds, and the step is generic. Lemma 4.5.23 (2) and (3) apply with $h = 3 > 2$. Indeed, $T_N$ fixes $(0, \frac2{15}, 0)$ and sends $(\frac13, 0, \frac1{15})$ to $(\frac4{15}, 0, 0)$. The new state has $E' = \{0, 1\}$, $\mu'' = (\frac25, \frac23, 0)$, $\delta = \frac65$ and $\omega = \frac65 - \frac25 - \frac23 = \frac2{15}$, as the computer found. The bottom face is again $\{\omega e_1\}$, and the new projected polyhedron is $(2, 0) + \mathbb R^2_{\ge 0}$.

In the notation of the orthant regime, with $a = 0$ and $c = 2$, the step is the move $N_0$ of Lemma 4.5.27 below. The corner goes from $(\frac52, \frac12)$ to $(2, 0)$, so $H$ drops from $\frac52$ to $2$, and $\tilde\mu_0$ goes to $\sigma + \beta - 1 = \frac35 + \frac45 - 1 = \frac25$. At the new state the curve $\{0, 1\}$ is a candidate, since $c_0 = 2 \ge 1$ and $\tilde\mu_0 + \beta = \frac65 \ge 1$, so the rule takes the move $C_0$. Its only point of multiplicity $6$ is the origin of the chart of $x_0$, with the points $(\frac13, \frac23, 0)$ and $(\frac15, \frac45, 0)$, $\delta = 1$ and $\omega = \frac2{15}$. Over the next center, the curve $V(z, x_0, x_1)$ again, each chart origin has a point $u$ with $|u| < 1$. The computer confirms that the branch ends there [C].

### The extended model

**Definition 4.5.26 (the extended model).** The *extended model* acts on the states $(U, E)$ of Definition 4.5.20. Its moves are the steps of Definition 4.5.20 and, for each center $S$ of a main step, each chart $j \in S$ and each nonempty $K \subseteq S \setminus \{j\}$, the *generic move* $(U, E) \mapsto (\pi(U), \{j\} \cup (E \setminus K))$, with $\pi$ as before Definition 4.5.22. A move is allowed if the new set has $\delta \ge 1$. Runs are as in Definition 4.5.1.

**Lemma 4.5.27 (the moves $N_k$).** Consider the orthant regime: $\mathcal F = \{\omega e_b\}$, some point has $w > 0$, $\omega_2 = 0$, $Q = c + \mathbb R^2_{\ge 0}$ and $h = c_a + c_c > 1$. For $k \in \{a, c\}$ let $\bar k$ be the other index. The generic moves that keep $\omega$ are the moves $N_k$: the point blowup in the chart of $x_k$ with $K = \{\bar k\}$. They keep $\omega$ if and only if $h \ge 2$, and the face $\mathcal F$ grows if $h = 2$. A move $N_k$ is a move of the rule only if no curve is a candidate. If $h > 2$, then $N_k$ acts by
$$c_k \mapsto h - 1, \qquad c_{\bar k} \mapsto 0, \qquad \tilde\mu_k \mapsto \sigma + \beta - 1, \qquad \tilde\mu_{\bar k} \mapsto 0,$$
followed by divisorial steps that lower $\tilde\mu_k$ by $1$ until $\tilde\mu_k < 1$. The index $\bar k$ becomes free, and $\beta$ does not change.

*Proof.* By Corollary 4.5.24 a generic move that keeps $\omega$ is a point blowup with $K$ of one element and $\mathcal F = \{\omega e_l\}$ for the third index $l$. Here $\mathcal F = \{\omega e_b\}$, so $l = b$, and the chart and $K$ are $k$ and $\bar k$. By Lemma 4.5.23 (2) the move keeps $\omega$ if and only if $h \ge 2$, and $\mathcal F$ grows if $h = 2$. By Lemma 4.5.23 (3), for $h > 2$ the new corner is $(h - 1, 0)$ in the coordinates $(v_k, v_{\bar k}) / w$. The new slope is $\mu''_k = \delta_S - 1 = \delta - 1 = \sigma + \beta - 1$, and $k \in E'$. Divisorial steps at $k$ lower $\mu''_k$ by $1$ and change nothing else. The index $\bar k$ is free in $E'$, with $u_{\bar k} = 0$ at each point. The index $b$ is neither the chart nor in $K$, so $\mu_b$ and the membership of $b$ in $E$ do not change. The rule blows up the point only if no curve is a candidate. $\square$

**Theorem 4.5.28 (the extended model terminates).** In the extended model, for each $E$, $\omega$ never goes up and each run on which $\omega$ is constant is finite. So each run of the extended model is finite.

Node: SG000000CV

*Proof.* The steps of Definition 4.5.20 do not raise $\omega$ by Theorem 4.5.21, and the generic moves do not raise it by Lemma 4.5.23. Since $\omega \in \frac1B \mathbb Z_{\ge 0}$, it drops only finitely often. Take a run on which $\omega$ is constant.

*The bottom face.* By Corollary 4.5.24 a generic move that keeps $\omega$ has $\mathcal F = \{\omega e_l\}$. The map $T_N$ is monotone and fixes $\omega e_l$, so $\mathcal F \subseteq \mathcal F''$. With Lemma 4.5.4 (3) this shows that $\mathcal F$ never gets smaller along the run. The maps $T$ and $T_N$ keep $\frac1B \mathbb Z^3$, so the count of Lemma 4.5.4 (4) applies, and $\mathcal F$ changes only finitely often. Take a part of the run on which $\mathcal F$ is constant.

*The face is not an axis vertex.* Then no generic move keeps $\omega$, by Corollary 4.5.24, and the part is finite by the proof of Theorem 4.5.21.

*The face is an axis vertex, with no point of $w > 0$.* As in the proof of Theorem 4.5.21, $b \notin E$, $\beta = \omega < 1$ if there is a main step, and each step of Definition 4.5.20 in this part lowers $\delta$. A generic move $N_k$ fixes $A = \omega e_b$ and is monotone, so the case stays true. It gives $\tilde\mu''_k = \delta - 1$ and $\tilde\mu''_{\bar k} = 0$, so $\delta'' = \beta + \delta - 1 = \delta - (1 - \beta) < \delta$. So $\delta$ drops at each step, and the part is finite.

*The stage $\omega_2 > 0$.* A generic move that keeps $\omega$ and $\mathcal F$ has $h > 2$, and by Lemma 4.5.23 (3) it gives $\omega_2 = 0$. So it ends this stage. The other moves are those of Proposition 4.5.7, so $\omega_2$ does not go up and the stage is finite.

*The orthant regime.* Put $\varepsilon = 1 - \beta$ and $H = \max(c_a, c_c)$, and call a state *low* if $\tilde\mu_a < \varepsilon$ and $\tilde\mu_c < \varepsilon$. A low state has $\varepsilon > 0$, and the doubly stuck states of Proposition 4.5.8 are low.

Step 1: from a low state the run ends within $B$ main steps. In a low state no $C_k$ is a candidate, since $\tilde\mu_k + \beta < 1$. So the move is $P_k$ or $N_k$. It gives $\tilde\mu'_k = \sigma + \beta - 1 = \sigma - \varepsilon$. Since the current state has $\delta = \sigma + \beta \ge 1$, we have $\sigma - \varepsilon \ge 0$, and $\sigma - \varepsilon < \tilde\mu_k < \varepsilon \le 1$, because $\tilde\mu_{\bar k} < \varepsilon$. So no divisorial step follows, and $\tilde\mu'_k < \varepsilon$. The move $P_k$ does not change $\tilde\mu_{\bar k}$, and $N_k$ makes it $0$. So the new state is low. The value of $\sigma$ drops by $\varepsilon - \tilde\mu_{\bar k}$ under $P_k$ and by $\varepsilon$ under $N_k$. These are positive elements of $\frac1B \mathbb Z$, so they are at least $\frac1B$. At the first low state $\sigma < 2\varepsilon$, and along the run $\sigma \ge \varepsilon$. So the total drop is less than $\varepsilon \le 1$, and there are fewer than $B$ main steps.

Step 2: outside low states, the moves $C$ and $P$ do not raise $H$, and the moves $N$ lower it. For $C$ and $P$ this is Step 2 of the proof of Proposition 4.5.8, since a doubly stuck state is low. Consider $N_k$. It gives $H'' = h - 1$. If $\min(c_a, c_c) < 1$, then $h - 1 < \max(c_a, c_c) = H$. If $c_a, c_c \ge 1$, then the rule takes the point only if both $C$ moves are blocked, that is, $\tilde\mu_a + \beta < 1$ and $\tilde\mu_c + \beta < 1$. Then the state is low.

Step 3: $H$ stays constant only for finitely many steps outside low states. While $H$ is constant and the state is not low, no move $N$ occurs, by Step 2. So the argument of Step 3 of the proof of Proposition 4.5.8 applies with no change.

The map $T_N$ keeps $w$, so the corner stays in $\frac1L \mathbb Z^2$ as in Lemma 4.5.6 (4). Since $h > 1$, we have $H > \frac12$. By Steps 2 and 3, $H$ drops after finitely many steps and does not go up until the run reaches a low state. So after finitely many steps the run reaches a low state or ends, and by Step 1 it then ends within $B$ main steps. Between two main steps there are finitely many divisorial steps, and a divisorial step at a free coordinate lowers $\omega$. $\square$

**Corollary 4.5.29 (rigid germs on branches without cancellation).** Suppose that $a_p = 0$ or $a_{2p} = 0$. Let $\xi_0, \xi_1, \dots$ be a sequence of the rule through rational points of multiplicity $2p$, in the coordinates of the charts, for any choice among tied centers, such that (G1) holds at each step to a point that is not a chart origin. Then the sequence is finite. So Conjecture 4.4.6 holds for these sequences.

Node: SG000000CW

*Proof.* By Lemma 4.5.16 the coordinate $z$ needs no translation and stays simultaneously prepared at each point. So (G2) holds at each step. At a chart origin the map of exponents is injective for each $i$, as in the proof of Lemma 4.5.2 (1), so no monomials cancel and the new set of points is the image of the old one. At the other points (G1) holds by hypothesis, and the new polyhedron is that of $\pi(U)$. Since $z$ is prepared, the invariants at each point are those of the pair $(U_n, E_n)$, and the center of the rule is the center of a step of Definition 4.5.20. So the pairs $(U_n, E_n)$ form a run of the extended model, which is finite by Theorem 4.5.28. If the run stops at $\omega = 0$, Theorem 4.4.13 bounds the rest of the sequence. $\square$

The corollary needs the coordinates of the charts, because the strong form of Conjecture 4.4.6 allows other base coordinates adapted to $E$, and the center of the rule can depend on the free coordinates. It also needs rational points, since Lemma 4.5.23 uses the values $\lambda_k \in k$.

### Where the extended model can fail

Two events take a branch of the rule out of the extended model: a vertex cancels, so that (G1) fails, or the coordinate $z'$ must be prepared again, so that (G2) fails. The next result says what the second event needs.

**Proposition 4.5.30 (a rise needs a solvable vertex of the generic image).** In the setting of Definition 4.5.22, let (G1) hold, and let $\omega''$ be as in Lemma 4.5.23, so that $\omega'' \le \omega(\xi)$. If the vertex of $z'$ for the weight $(1, 1, 1)$ is not solvable at $\xi'$, then $\omega(\xi') \le \omega''$. So if $\omega(\xi') > \omega''$, then this vertex is solvable. In that case the slope $\delta''$ of $\pi(U)$ is an integer, each point $u$ of $\pi(U)$ with $|u| = \delta''$ comes from $a'_p$ or $a'_{2p}$, and
$$\operatorname{in} a'_{2p} = \big(\tfrac12 \operatorname{in} a'_p\big)^2.$$

Node: SG000000CX

*Proof.* By (G1) the values $\delta_{z'}(w)$ at $\xi'$ are the invariants of $\pi(U)$, as shown after Definition 4.5.22. So $\delta_{z'} - \sum_{k \in E'} \delta_{z'}(e_k) = \omega''$. If the vertex for $(1, 1, 1)$ is not solvable, then $\delta(\xi') = \delta_{z'}$ by Remark 4.4.2 (1), and $\mu_k(\xi') \ge \delta_{z'}(e_k)$ for each $k$, since $\mu_k(\xi')$ is a supremum. So $\omega(\xi') \le \omega''$. The bound $\omega'' \le \omega(\xi)$ is Lemma 4.5.23. If the vertex is solvable with the form $C$, then by the properties of a solvable vertex in Section 4.4, $\delta''$ is an integer, no rigid coefficient reaches the slope, $\operatorname{in} a'_p = 2C^p$ and $\operatorname{in} a'_{2p} = C^{2p}$. $\square$

**Corollary 4.5.31 (curves and two nonzero values).** At a point over a curve with $\lambda \ne 0$, or over the closed point with two nonzero $\lambda_k$, let (G1) hold. Then $\omega(\xi') = 0$, or $\delta''$ is an integer and the vertex of $z'$ for $(1, 1, 1)$ is solvable.

Node: SG000000CX

*Proof.* Here $K = S \setminus \{j\}$, so $\omega'' = 0$ by Lemma 4.5.23 (1). If the vertex is not solvable, then $0 \le \omega(\xi') \le \omega'' = 0$ by Proposition 4.5.30. $\square$

So the open case is the steps at which a vertex cancels and the steps at which the generic image has a solvable vertex for $(1, 1, 1)$. The rises of Theorems 4.4.7 and 4.4.8 are of the second kind, and so is the step of the next example.

**Example 4.5.32 (germ 63).** The search of research note 72 on germ $63$ has the following step at depth $23$ [C]. At the point $E = \{0, 1, 2\}$, $\delta = 2$ and $\mu = (\frac13, \frac12, \frac12)$, so $\omega = \frac23$. The normalised generators are $(0, 0, \frac23)$, $(0, \frac16, \frac12)$ and $(\frac53, \frac12, 0)$. So $\mathcal F$ is the segment from $(0, 0, \frac23)$ to $(0, \frac16, \frac12)$, which is not an axis vertex. The rule blows up the point, and the new point lies in the chart of $x_0$ with $\lambda = (\lambda_1, 0)$, $\lambda_1 \ne 0$. So $j = 0$, $K = \{1\}$ and $l = 2$. By Corollary 4.5.24 the generic image has a smaller $\omega$. Indeed $T_N(v) = (|v| - \omega, 0, v_2)$ sends the generators to $(0, 0, \frac23)$, $(0, 0, \frac12)$ and $(\frac32, 0, 0)$. With $\mu'' = (\delta - 1, 0, \mu_2) = (1, 0, \frac12)$ and $E' = \{0, 2\}$, the vertices of the model image are $(1, 0, 1)$ and $(\frac52, 0, \frac12)$, so
$$\delta'' = 2, \qquad \omega'' = 2 - 1 - \tfrac12 = \tfrac12 < \tfrac23.$$
The computer finds that no vertex cancels, so (G1) holds [C]. But (G2) fails. The slope $\delta'' = 2$ is an integer, the point $(1, 0, 1)$ comes only from $a'_3$ and $a'_6$, and the vertex for $(1, 1, 1)$ is solvable with $C = x_0x_2$. This is the case of Proposition 4.5.30. After the translation by $C$ the points of the polyhedron are
$$(1, 0, \tfrac76), \quad (1, \tfrac13, 1), \quad (\tfrac32, 0, \tfrac56), \quad (\tfrac85, 0, \tfrac45), \quad (2, 0, \tfrac23), \quad (\tfrac52, 0, \tfrac12),$$
with $\delta = \frac{13}6$, $\mu = (1, 0, \frac12)$ and $\omega = \frac{13}6 - 1 - \frac12 = \frac23$ [C]. So $\omega(\xi') = \omega(\xi) > \omega''$. The new normalised points are $(0, 0, \frac23)$, $(0, \frac13, \frac12)$, $(\frac12, 0, \frac13)$, $(\frac35, 0, \frac3{10})$, $(1, 0, \frac16)$ and $(\frac32, 0, 0)$. Only the first has $|v| = \frac23$, so the new bottom face is the vertex $\omega e_2$, and the projection from it gives the points $(0, 2)$, $(\frac32, 0)$, $(\frac{18}{11}, 0)$, $(2, 0)$ and $(\frac94, 0)$.

At the old point the new preparation has the following meaning. In the coordinates $(x_0, x_1 - \lambda_1x_0, x_2)$ the coordinate $z$ is prepared for the seven weights, but its vertex for the weight $(1, 2, 2)$ is solvable with $C = x_0x_2$ [C]. This weight is the pull back of the weight $(1, 1, 1)$ at the new point, and the translation $z \mapsto z - x_0x_2$ gives the translation by $C$ at the new point. So the rise from $\omega''$ comes from a weight that is not one of the seven, in base coordinates that are not the given ones.

No quantity of this section drops at this step. The face $\mathcal F$ gets smaller, from a segment to a vertex, and $\delta$ goes up from $2$ to $\frac{13}6$. What drops is the generic value, from $\frac23$ to $\omega'' = \frac12$, and the new preparation undoes this drop. The computer follows the subtree after this step to its end: $133$ nodes, $44$ leaves with $\omega = 0$, $16$ leaves where the multiplicity drops, a longest run with $\omega$ constant of $5$ steps, and $2$ more new preparations, none of which raises $\omega$ [C].

### What the computer shows

The results of this subsection are exact computations with rational numbers, unless the text says that a truncation is used. They are evidence, not proofs, and they carry the tag [C] of the research notes. They come from research note 81 and from its referee report, research note 86, which reproduces them with independent code. They use the cut nodes of research note 72 (see Section 4.4).

*The model and the family.* In the toric model, the longest runs with $\omega = \frac{22}{15}$ from $f_{e,g}$ have the lengths of research note 72: $41$ for $(e, g) = (9, 5)$, $5$ for $(3, 10)$, $30$ for $(8, 200)$, $0$ for $(9, 200)$, $15$ for $(12, 200)$, $30$ for $(15, 200)$, $20$ for $(20, 200)$, $25$ for $(21, 200)$, $35$ for $(23, 200)$, $5$ for $(24, 200)$, $10$ for $(25, 200)$, $35$ for $(30, 200)$, $5$ for $(31, 200)$, $10$ for $(32, 200)$ and $15$ for $(40, 200)$. The extended model of Definition 4.5.26 gives the same lengths.

*The cut nodes.* Of the $81$ cut nodes of Section 4.4 with $\omega > 0$, $53$ have $E = \{0, 1, 2\}$. For each of the $81$, the model of Definition 4.5.20 built from the stored germ gives the recorded values of $\omega$ and $\delta$. Of the $53$, $17$ have a face $\mathcal F$ that is not an axis vertex, and $36$ have $\mathcal F = \{\omega e_b\}$ with $\omega_2 = 0$, with $\beta$ between $\frac13$ and $\frac53$. The computer followed all centers and charts from the $53$ nodes in the toric model. This gave $2084$ nodes, which are $566$ distinct states, since tied centers often give the same subtree. There are $1027$ steps that keep $\omega$. All branches end, and the longest run with $\omega$ constant has $8$ steps. No step raises $\omega$, each step that keeps $\omega$ has $\mathcal F \subseteq \mathcal F'$, and $\omega_2$ never goes up. In the orthant regime, $h$ drops at each of the $105$ main steps with $\beta \ge 1$, and there are $613$ main steps with $\beta < 1$. With all $81$ nodes and the model of Definition 4.5.20 the counts are $2148$ nodes, $593$ distinct states, $1045$ steps that keep $\omega$, a longest run of $8$ and $107$ drops of $h$. With the generic moves of the extended model they are $2721$ nodes, $706$ distinct states, $1114$ steps that keep $\omega$ and $110$ drops of $h$. There are $8$ generic steps that keep $\omega$, all of the type of Lemma 4.5.23 (2).

*The histories.* The stored histories of the $81$ cut nodes have $2430$ steps. The computer replays each history on the germ and compares $\delta$, $\mu$ and $\omega$ with the stored values at each step. They agree at all $2430$ steps. The table gives the type of each step. No vertex cancels at any of them.

| Step | $\omega$ drops | $\omega$ constant | $\omega$ goes up |
|---|---|---|---|
| chart origin, no new preparation | $276$ | $2108$ | $0$ |
| $K \ne \emptyset$, generic, no new preparation | $24$ | $2$ | $0$ |
| $K \ne \emptyset$, generic image, then a new preparation | $2$ | $18$ | $0$ |

The $2$ generic steps that keep $\omega$ are the steps of germ $57$ in Examples 4.5.15 and 4.5.25. The $18$ steps with a new preparation are records of the step of germ $63$ in Example 4.5.32.

*The subtrees at the germ level.* The computer follows the full rule tree from the end of each of the $81$ records, at all $\mathbb F_3$-points and for all tied centers. Without truncation, $75$ subtrees finish, and $6$ subtrees of germ $57$ reach the limit on the number of terms, because their exponents are near $2000$. With the truncation of each $a_i$ above total degree $T = 20$, all $81$ finish, with $2023$ nodes, $915$ leaves with $\omega = 0$, $319$ leaves where the multiplicity drops at each point, and a longest run with $\omega$ constant of $6$ steps. The $6$ large subtrees were then computed exactly. Those of records $41$, $45$ and $78$ have $11$, $91$ and $112$ nodes, with longest runs $1$, $5$ and $3$. Those of records $52$, $163$ and $164$ have $329$, $3$ and $3$ nodes, with longest runs $3$, $1$ and $1$, and record $52$ has $10$ new preparations. So all $81$ subtrees of research note 72 are finite at the germ level, with no rise of $\omega$, and this does not depend on the truncation. In these trees, $1330$ steps at chart origins need no new preparation, and $598$ other steps have $18$ new preparations. Each of them lowers $\omega$ or keeps it: $\frac13 \to \frac15$, $\frac13 \to \frac16$, $\frac{22}{15} \to \frac13$ and $\frac{22}{15} \to \frac16$. So all $38$ new preparations of the histories and the subtrees satisfy $\omega(\xi') \le \omega(\xi)$. The subtree of germ $57$ with $\omega = \frac8{15}$ of Section 4.4 has $446$ nodes, $268$ resolved leaves and $11$ revisits.

*Rigid germs.* On $150$ random prepared germs with $a_6 = 0$ and $150$ with $a_3 = 0$, for $p = 3$, the branches through chart origins to depth $6$ have $3723$ and $4416$ steps. No translation is necessary, and the polyhedron of the germ is always the image of the model, as Lemma 4.5.16 says. On $200$ control germs near $(z + C)^6$ with $a_3 \ne 0$ and $a_6 \ne 0$, $10$ of $5367$ steps at chart origins need a new preparation, as in Example 4.5.19. The same germs with $a_6$ or $a_3$ set to $0$ need none, in $4956$ and $5614$ steps. The full rule trees of $60$ random germs with $a_3 = 0$ and $60$ with $a_6 = 0$, with the truncation $T = 20$, have $18889$ and $20241$ steps to depth $25$, and $37161$ and $10196$ steps to depth $60$ with other seeds. There is no translation and no rise of $\omega$, as Corollary 4.5.18 says. But vertices cancel at $69$, $87$, $74$ and $88$ steps of the four runs. One germ with $a_3 = 0$ has leaves at depth $60$ on paths with no cancellation, and all its branches end before depth $300$.

*A warning on truncation.* With $T = 20$, germ $52$ of the run with $a_6 = 0$ has a run of $293$ steps with $\omega$ constant and $267$ cancellations. The exact computation agrees with the truncated one for $80$ steps. It has $12$ cancellations, at steps $6$ to $22$, and from step $7$ to step $79$ it keeps $\omega = \frac13$, $\delta = 1$, $\mu = (\frac23, 0, 0)$ and $E = \{0, 1\}$. At step $80$ the exact value is $\delta = \frac23$, so the multiplicity drops and the branch ends. The truncation removed the terms that give this drop, and the truncated tree continues past a leaf of the true tree. So truncated searches can show long runs that do not exist, and their results on long paths are not evidence.

*The orthant system.* The computer enumerated all states of the system of Proposition 4.5.8 with $\mu_k \in \frac1M \mathbb Z \cap [0, 1)$, $c_k \in \frac1M \mathbb Z \cap [0, 4]$ and $\beta \in \frac1M \mathbb Z \cap (0, 3)$. For $M = 6$ there are $471014$ transitions, and for $M = 12$ there are $15120568$. There is no step outside a doubly stuck state that raises $H$, no doubly stuck state with a successor that is not doubly stuck, and no doubly stuck step where $\sigma$ does not drop. There is no cycle for $M = 6, 12, 20$. The system with the moves $N_k$ of Lemma 4.5.27, with $\mu, \beta \in \frac1{M_1} \mathbb Z$ and $c \in \frac1{M_2} \mathbb Z \cap [0, 3]$, has $192141$, $1117190$ and $421740$ states for $(M_1, M_2) = (6, 6)$, $(12, 5)$ and $(5, 12)$. In each case Steps 1 and 2 of the proof of Theorem 4.5.28 hold at each state, there is no cycle, and the longest paths have $21$, $24$ and $38$ steps.

*Random polyhedra.* A search on $300$ random sets $U$ (seed $1$) found no cycle. The longest run with $\omega$ constant had $151$ steps.

### What is open

1. Conjecture 4.4.6 for $\omega > 0$ on general branches. No counterexample is known.
2. A bound on the number of rises of $\omega$ under the rule, or a quantity that drops at the steps of the type of Example 4.5.32, where the generic value drops and a new preparation undoes the drop. By Proposition 4.5.30 a rise needs such a new preparation. Volume 9, Section 3.30, shows that the quantity $h$ is not defined at the rises of Theorems 4.4.7 and 4.4.8 (Proposition 3.30.17), reports computed trees in which each branch has at most one rise, and states the question as Remark 3.30.21.
3. Cancellation of vertices at points that are not chart origins, that is, the condition (G1). It never occurs in the $81$ trees of research note 72, but it occurs on random germs. The exact branch of germ $52$ has $12$ cancellations and a run of about $73$ steps with $\omega$ constant, and Corollary 4.5.29 does not bound such runs. Do the branches with cancellations terminate when $a_p = 0$?
4. After a generic step to a point that is not a chart origin, is $\omega(\xi') \le \omega(\xi)$ also when $z'$ must be prepared again, apart from the families of Theorems 4.4.7 and 4.4.8? The $38$ cases in the computer satisfy it. The biased search of Volume 9, Proposition 3.30.20, finds rises outside the two families, with a new preparation at a point that is not a chart origin [C].
5. Points that are not rational. All the searches follow only $\mathbb F_3$-rational points, and Lemma 4.5.23 needs $\lambda_k \in k$. Over a point that is not rational, the coordinate $x'_k - \lambda_k$ becomes an irreducible polynomial in several of the $x'_k$.
6. An explicit bound for $\ell$ in terms of the state $U$. The proof of Theorem 4.5.9 shows that $\ell(U)$ is finite, through the size of $\Lambda$ and the bounds of Propositions 4.5.5, 4.5.7 and 4.5.8. Some of these bounds depend on the points of $U$, for example through $H = \max(c_a, c_c)$ in the proof of Proposition 4.5.8, and not only on $p$ and $\delta$. For the toric model with the boundary $\{0, 2\}$, no bound in terms of $p$ and $\delta$ alone exists. Let $p = 3$ and $N \ge 5$, and let $U_N$ be the set of the four points $(\frac{N+1}2, \frac12, 1)$, $(1, 1, \frac23)$, $(\frac76, \frac76, \frac12)$ and $(\frac65, \frac65, \frac45)$. It is the set $U(f, z)$ at the point $\xi_1$ of Proposition 4.4.16, and $\delta(U_N) = \frac83$ for all $N$. By Remark 4.4.17 (1), the state $(U_N, \{0, 2\})$ has a run of $5N - 6$ steps on which $\omega = \frac76$. For $E = \{0, 1, 2\}$, the computer finds $\ell(U_N) = 5N - 6$, with $\omega(U_N) = \frac23$, for $N = 5, 6, 7, 8, 9, 11$ [C]. So with the boundary $\{0, 2\}$ a bound must use more of $U$ than $p$ and $\delta$, and the computations suggest the same for $E = \{0, 1, 2\}$. The values that the computer finds elsewhere are $41$ on germ $57$, $8$ on the cut nodes and $151$ on random sets.

### Exercises

1. Prove the statement of Lemma 4.5.4 (1) on divisorial steps, and show that a divisorial step can be followed by another divisorial step at the same index.
2. Show that the number of points of $\frac1B \mathbb Z^3_{\ge 0}$ with $|v| = \omega$ is $\frac12(B\omega + 1)(B\omega + 2)$.
3. Let $\mathcal F = \{\omega e_b\}$. Show that each main step in the chart of $x_b$ lowers $\omega$, and that the curve $\{a, c\}$ is never a candidate.
4. In the system of Proposition 4.5.8, let $\beta = \frac12$, $\mu_a = \mu_c = \frac13$ and $c = (1, 1)$. Show that the state is doubly stuck, and that each run from it has exactly two point steps, where the second one gives $\delta < 1$.
5. For $f_{9,200}$, show that the corner is $c = (\frac{21}{22}, 1)$ and that the rule blows up the curve $V(z, x_1, x_2)$. Show that $\omega$ drops at each chart origin over it, so $\ell(f_{9,200}) = 0$.
6. In Example 4.5.13, replace $a_1 = x_0^4$ by $x_0^n$ with $n \ge 1$. Find $\ell$ at the first point as a function of $n$.
7. In the orthant regime with $\beta \ge 1$, show that the number of main steps is at most $L(h - 1)$. Compare this bound with the number of main steps in Example 4.5.13.
8. Give an example in the toric model where a main step gives $\mu_k \ge 2$, so that two divisorial steps follow.
9. In Example 4.5.25, compute the points after the move $C_0$ and check that $\delta = 1$ and $\omega = \frac2{15}$. Then show that over the curve $V(z, x_0, x_1)$ each chart origin has a point $u$ with $|u| < 1$.
10. In Lemma 4.5.23 (2), give an example with $h = 2$, and find the new bottom face.
11. (Open.) Find a quantity that drops at the step of Example 4.5.32 and along each run of the extended model on which $\omega$ is constant.

### Notes and references

The toric model, Theorem 4.5.9, Corollary 4.5.10, Proposition 4.5.11 and Proposition 4.5.14 are from research note 81, which answers the question of a secondary invariant of research note 72 for the toric branches. Research note 86 is the referee report on note 81. It finds that all proofs of note 81 are correct, with small fixes: the proof of Lemma 4.5.2 (2) needs the statement that no translation of $z$ occurs, the hypothesis $a_p = 0$ or $a_{2p} = 0$ is sufficient, $\mu_k$ is reduced modulo $1$ in the orthant system, and two counts of the computer are corrected. Note 86 also proves the results from Lemma 4.5.16 to Corollary 4.5.31, and it gives Examples 4.5.19, 4.5.25 and 4.5.32 and the germ-level computations. Rule 61.9' and the residual slope are from research note 61, and Remark 4.5.17 is Proposition 61.11 and Corollary 61.12 of that note. Theorems 4.4.7 and 4.4.8 are from research notes 65 and 66, and Proposition 4.4.14 and the cut nodes are from research note 72. The loop of Proposition 4.4.16 is from research note 114, and research note 114a proves it by hand and observes that it is a toric branch with boundary $\{0, 2\}$. Note 114a also found that an earlier version of item 6 of the open list was wrong: it said that the proof gives a bound for $\ell$ in terms of $p$ and $\delta$, but the bounds of the proof depend on the state, and with the boundary $\{0, 2\}$ the states $U_N$ of item 6 have $\delta = \frac83$ and runs of every length $5N - 6$. The values $\ell(U_N)$ for $E = \{0, 1, 2\}$ are computations of note 114a.

The slopes are those of the characteristic polyhedron of Hironaka [Hir67], computed at a prepared coordinate. The moves of Definition 4.5.1 are the moves of the polyhedra game of Hironaka, which Spivakovsky solved [Spi83]. For $m = p$ the analogous invariant $\epsilon$ of Cossart and Piltant [CP19, Definition 2.25] is $p$ times the residual slope. Section 4.4 compares the rises of $\omega$ with the conditions of [CP19, Theorem 3.13] for the rises of $\epsilon$.

The nodes of this section are SG000000BE (Theorem 4.5.9, with Lemma 4.5.2), SG000000BF (Corollary 4.5.10), SG000000BH (Proposition 4.5.11), SG000000BG (Proposition 4.5.14), SG000000CP (Lemma 4.5.16), SG000000CQ (Corollary 4.5.18), SG000000CR (Theorem 4.5.21), SG000000CS (Lemma 4.5.23), SG000000CT (Corollary 4.5.24), SG000000CV (Theorem 4.5.28), SG000000CW (Corollary 4.5.29) and SG000000CX (Proposition 4.5.30 and Corollary 4.5.31). None of them is in Lean.
