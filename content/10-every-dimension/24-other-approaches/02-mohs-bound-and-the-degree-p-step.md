---
title: Moh's bound and the degree p step
nodes: [SG00000013, SG00000015]
sources: [Moh87, Hau08, Hau10, HP19a, HP19b, HSDer, Jac64, Eke87, Sei68, Can04, MP13, Pos23, Pos24]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Moh's bound and the degree $p$ step

The simplest equations in which characteristic $p$ is visible are the purely inseparable ones, $z^q + F(x_1, \dots, x_m)$ with $q = p^e$. Section 1.4 showed that their residual order can increase under a point blowup (Example 1.4.5). This section proves that the increase is bounded: by $p^{e-1}$ in general, and by $0$ when $q$ does not divide the order of $F$. The bound is due to Moh. We prove it in any number $m$ of variables and over any field of characteristic $p$, with no use of $p$-th roots, and we show on two examples that both parts are sharp. We then say what the bound does not give, and survey the work on the degree $p$ step, the study of purely inseparable covers of degree $p$ through vector fields.

Throughout, $k$ is a field of characteristic $p > 0$, $e \ge 1$, $q = p^e$, and $x = (x_1, \dots, x_m)$. For $\beta \in \mathbb N^m$ we write $x^\beta = x_1^{\beta_1} \cdots x_m^{\beta_m}$ and $|\beta| = \beta_1 + \cdots + \beta_m$, and $e_i$ is the $i$-th unit vector. The *support* of $P = \sum_\beta c_\beta x^\beta \in k[x]$ is the set of $\beta$ with $c_\beta \ne 0$, and $\operatorname{ord} P$ is the least $|\beta|$ over the support ($\infty$ for $P = 0$). Since the lowest homogeneous part of a product is the product of the lowest homogeneous parts, $\operatorname{ord}(PQ) = \operatorname{ord} P + \operatorname{ord} Q$.

### The clean part and the residual order

A coordinate change $z \mapsto z + h(x)$ with $h \in k[x]$ replaces $z^q + F$ by $z^q + F + h^q$, and $h^q = \sum_\beta c_\beta^q x^{q\beta}$ has its support in $q\mathbb N^m$. So the part of $F$ supported outside $q\mathbb N^m$ does not depend on such changes. Over a perfect field this part is exactly what the cleaning of Definition 1.4.4 leaves. Over an imperfect field a term $a x^{q\beta}$ with $a \notin k^q$ cannot be removed by any change of $z$, but it becomes a $q$-th power after a purely inseparable extension of $k$. The definition below discards such terms too: it measures $F$ by the part that no change of $z$ removes, even after an extension of $k$.

**Definition 24.2.1 (clean part and residual order).** Let $F \in k[x]$ and $\Delta \subseteq \{1, \dots, m\}$. The *clean part* $C_q(F)$ is the sum of the terms $c_\beta x^\beta$ of $F$ with $\beta \notin q\mathbb N^m$, and $F$ is *$q$-clean* if $C_q(F) = F$. If $C_q(F) \ne 0$, let $r_i$ be the least exponent of $x_i$ in the terms of $C_q(F)$ for $i \in \Delta$, and $r_i = 0$ for $i \notin \Delta$; then $C_q(F) = x^r G$ with $G \in k[x]$, and the *residual order of $F$ along $\Delta$* is
$$d_\Delta(F) = \operatorname{ord} G.$$
If $C_q(F) = 0$, we put $d_\Delta(F) = \infty$.

Node: SG00000013 · Lean: `Singularity.residualOrderAlong`

Here $\Delta$ records the coordinate hyperplanes $V(x_i)$, $i \in \Delta$, that are components of the exceptional divisor of earlier blowups, and the factor $x^r$ is the part of $F$ that is already monomial along them. The residual order does not change if $k$ is replaced by an extension field, since neither the support of $F$ nor the factorization changes. If $k$ is perfect and $q = p$, then $d_\Delta(F)$ is the residual order of Definition 1.4.4 for the divisor $E = V(\prod_{i \in \Delta} x_i)$ (Exercise 24.9.3).

*Example.* Let $q = 2$ and $F = x^2 + xy$. The term $x^2$ has exponent $(2, 0) \in 2\mathbb N^2$, so $C_2(F) = xy$. For $\Delta = \{1, 2\}$ we get $r = (1, 1)$, $G = 1$ and $d_\Delta(F) = 0$: the singularity $z^2 + x^2 + xy$ is, after $z \mapsto z + x$, the equation $z^2 + xy$, which is monomial along the boundary $V(xy)$. For $\Delta = \emptyset$ we get $G = xy$ and $d_\emptyset(F) = 2$. *Non-example.* The order of $F$ is not an invariant of the equation. The series $F_2 = x^2 + x^3 y$ and $F_2 + x^2 = x^3 y$ define the same singularity, related by $z \mapsto z + x$, but their orders are $2$ and $4$. The residual order sees only the common clean part $x^3 y$.

### The point chart

Let $j \in \{1, \dots, m\}$ and $t \in k^m$ with $t_j = 0$. The *point chart* is the $k$-algebra map
$$\pi = \pi_{j, t} : k[x] \to k[x], \qquad \pi(x_j) = x_j, \qquad \pi(x_i) = x_j(x_i + t_i) \ (i \ne j).$$
It is the $x_j$-chart of the blowup of the origin of $\mathbb A^m_k$, written in coordinates centred at the $k$-rational point $t$ of the exceptional divisor $V(x_j)$. In this chart the strict transform of $V(x_i)$, $i \ne j$, is $V(x_i + t_i)$, which passes through the new origin exactly when $t_i = 0$, and the strict transform of $V(x_j)$ does not meet the chart. So the new boundary is
$$\Delta' = \{j\} \cup \{i \in \Delta : i \ne j,\ t_i = 0\}.$$
A monomial $x^\beta$ is sent to $x_j^{|\beta|} \prod_{i \ne j} (x_i + t_i)^{\beta_i}$. Hence if $\operatorname{ord} F \ge q$, then $\pi(F) = x_j^q F'$ for a unique $F' \in k[x]$, and with $z = x_j z'$ we get $\pi(z^q + F) = x_j^q(z'^q + F')$. The equation $z'^q + F'$ is the transform of $z^q + F$ at the point $t$. We do not assume that $F'$ is clean or that $\operatorname{ord} F' \ge q$; the theorem compares residual orders whatever $F'$ is.

### Moh's bound

**Theorem 24.2.2 (Moh's bound).** Let $k$ be a field of characteristic $p$, $q = p^e$ with $e \ge 1$, $F \in k[x_1, \dots, x_m]$ $q$-clean with $\operatorname{ord} F \ge q$, and $\Delta \subseteq \{1, \dots, m\}$. Let $\pi = \pi_{j, t}$ be a point chart, $\pi(F) = x_j^q F'$, $d = d_\Delta(F)$ and $d' = d_{\Delta'}(F')$. Then
$$d' \le d + p^{e-1}.$$
If in addition $q$ does not divide $\operatorname{ord} F$, then $d' \le d$.

Node: SG00000015 · Lean: `Singularity.residualOrderAlong_pointChart_le`

Lean: the bound is `Singularity.residualOrderAlong_pointChart_le`, and the case where $q$ does not divide $\operatorname{ord} F$ is `Singularity.residualOrderAlong_pointChart_le_of_not_dvd`.

*Idea of the proof.* A diagonal operator multiplies each monomial by a weight. We choose one whose weight vanishes on $q\mathbb N^m$, so that it only sees the clean part, and is nonzero on a term of lowest degree of $F$: an Euler operator $\Theta^{(h)}$ when $q \nmid \operatorname{ord} F$, a Hasse derivative $x_i^h D_i^{(h)}$ otherwise, with $h$ a power of $p$ less than $q$. The operator commutes with the chart up to a power of $x_j$ and, in the second case, a factor $(x_i + t_i)^h$. Applied to $F'$ it gives a nonzero element of the clean part of $F'$ whose order is bounded by the order of the transform of a series of order $d$, which is at most $2d$ plus the monomial factors. Comparing orders bounds $d'$. The loss of $h$ in the second case is the factor $(x_i + t_i)^h$, which has order $0$ when $t_i \ne 0$.

*Proof.* If $F = 0$ then $d = \infty$ and there is nothing to prove, so let $F \ne 0$ and put $m_0 = \operatorname{ord} F \ge q$. Since $F$ is clean, $F = C_q(F) = x^r G$ with $r$ supported in $\Delta$ and $\operatorname{ord} G = d$, so $m_0 = |r| + d$.

*Step 1: binomial coefficients.* Let $a, h \in \mathbb N$, and read binomial coefficients in $k$. (i) If $q \mid a$ and $q \nmid h$, then $\binom ah = 0$: in $\mathbb F_p[s]$ we have $(1 + s)^a = (1 + s^q)^{a/q}$, which has no monomial $s^h$. (ii) If $q \nmid a$, write $a = p^v b$ with $p \nmid b$. Then $v < e$, and $\binom a{p^v} = b \ne 0$: indeed $(1 + s)^a = (1 + s^{p^v})^b = 1 + b s^{p^v} + (\text{terms in } s^{2p^v} \text{ and higher})$. (iii) If $h < q$, then $\binom{a + q}h = \binom ah$, because $(1 + s)^{a + q} = (1 + s)^a(1 + s^q)$ and the factor $1 + s^q$ does not change the coefficients of $s^h$ for $h < q$.

*Step 2: diagonal operators.* For a function $w : \mathbb N^m \to k$, let $S_w(\sum_\beta c_\beta x^\beta) = \sum_\beta w(\beta) c_\beta x^\beta$. This is $k$-linear, and the support of $S_w(P)$ is contained in that of $P$. Hence $\operatorname{ord} S_w(P) \ge \operatorname{ord} P$, and if $x^r$ divides $P$ then it divides $S_w(P)$. If $w$ vanishes on $q\mathbb N^m$, then $S_w(P) = S_w(C_q(P))$, and so $S_w(P) \ne 0$ implies $C_q(P) \ne 0$ and $\operatorname{ord} C_q(P) \le \operatorname{ord} S_w(P)$. We use the Hasse derivatives $D_i^{(h)}$, given by $D_i^{(h)} x^\beta = \binom{\beta_i}h x^{\beta - h e_i}$ (zero if $\beta_i < h$) [HSDer], and two kinds of diagonal operators:
$$\Theta^{(h)} x^\beta = \binom{|\beta|}h x^\beta, \qquad \theta_i^{(h)} = x_i^h D_i^{(h)}, \text{ so } \theta_i^{(h)} x^\beta = \binom{\beta_i}h x^\beta.$$
By Step 1 (i), if $q \nmid h$ then both weights vanish on $q\mathbb N^m$.

*Step 3: chain rules.* Let $h \ge 0$ and $P \in k[x]$.

(a) $\theta_j^{(h)}(\pi(P)) = \pi(\Theta^{(h)} P)$. Both sides are linear in $P$, so take $P = x^\beta$. Then $\pi(x^\beta) = x_j^{|\beta|} Q$ with $Q = \prod_{i \ne j}(x_i + t_i)^{\beta_i}$ free of $x_j$, and $\theta_j^{(h)}$ multiplies each term of $x_j^{|\beta|} Q$ by $\binom{|\beta|}h$.

(b) For $i \ne j$: $D_i^{(h)}(\pi(P)) = x_j^h\, \pi(D_i^{(h)} P)$, and hence $\pi(\theta_i^{(h)} P) = (x_i + t_i)^h D_i^{(h)}(\pi(P))$. For the first identity take $P = x^\beta$. The Hasse derivative commutes with translation, $D_i^{(h)}(x_i + t_i)^b = \binom bh (x_i + t_i)^{b - h}$, as one sees by expanding both sides by the binomial theorem; so both sides equal $\binom{\beta_i}h x_j^{|\beta|} (x_i + t_i)^{\beta_i - h} \prod_{l \ne i, j}(x_l + t_l)^{\beta_l}$. The second identity follows by multiplying the first by $\pi(x_i^h) = x_j^h (x_i + t_i)^h$.

(c) If $h < q$, then $\theta_j^{(h)}(x_j^q P) = x_j^q \theta_j^{(h)} P$, by Step 1 (iii). For $i \ne j$ and every $a$, $D_i^{(h)}(x_j^a P) = x_j^a D_i^{(h)} P$, since $D_i^{(h)}$ does not touch $x_j$.

*Step 4: the order of a transform.* Let $H \in k[x]$ be nonzero of order $s$. Then $\pi(H) = x_j^s H_1$ with $H_1 \in k[x]$ and $\operatorname{ord} H_1 \le s$. Indeed, write $H = \sum_{l \ge s} H_l$ with $H_l$ homogeneous of degree $l$ and $H_s \ne 0$. Then $\pi(H_l) = x_j^l \widetilde H_l$, where $\widetilde H_l$ is obtained from $H_l$ by putting $x_j = 1$ and $x_i = x_i + t_i$ for $i \ne j$, so $H_1 = \sum_{l \ge s} x_j^{l - s} \widetilde H_l$. Setting $x_j = 0$ in $H_1$ leaves $\widetilde H_s$, which is nonzero (a homogeneous polynomial is determined by its value at $x_j = 1$, and translation is an automorphism) and has degree at most $s$. So $H_1$ has a term of degree at most $s$. Now let $P = x^r H$ with $r$ supported in $\Delta$. Then
$$\pi(P) = x_j^{|r| + s}\, \prod_{i \ne j} (x_i + t_i)^{r_i}\, H_1,$$
and $\operatorname{ord}(x_i + t_i)^{r_i}$ is $r_i$ if $t_i = 0$ and $0$ otherwise. Let $N' \in \mathbb N^m$ have $N'_i = r_i$ for $i \ne j$ with $t_i = 0$, and $N'_i = 0$ otherwise. By the additivity of the order,
$$\operatorname{ord} \pi(x^r H) \le |r| + |N'| + 2s. \tag{1}$$
In particular $\pi(P) \ne 0$ when $P \ne 0$.

*Step 5: the monomial factor of $F'$.* Apply Step 4 to $G$, with $s = d$: $\pi(F) = x_j^{m_0} \prod_{i \ne j}(x_i + t_i)^{r_i} G_1$. Since $\pi(F) = x_j^q F'$ and $m_0 \ge q$,
$$F' = x^N U G_1, \qquad N = (m_0 - q) e_j + N', \qquad U = \prod_{i \ne j,\ t_i \ne 0} (x_i + t_i)^{r_i},$$
with $U(0) \ne 0$. The vector $N$ is supported in $\Delta'$: $N_i \ne 0$ for $i \ne j$ forces $t_i = 0$ and $r_i > 0$, hence $i \in \Delta$, hence $i \in \Delta'$. Every term of $F'$ is divisible by $x^N$, so every term of $C_q(F')$ is too. So if $C_q(F') \ne 0$ and $C_q(F') = x^{r'} G'$ as in Definition 24.2.1 for $\Delta'$, then $r' \ge N$ componentwise, and
$$d' + |N| \le d' + |r'| = \operatorname{ord} C_q(F'). \tag{2}$$
It remains to show that $C_q(F') \ne 0$ and to bound its order from above.

*Step 6: the case $q \nmid m_0$.* By Step 1 (ii) there is $h = p^v$ with $v < e$ and $\binom{m_0}h \ne 0$. The operator $\Theta^{(h)}$ multiplies the terms of $F$ of degree $m_0$ by $\binom{m_0}h \ne 0$, so $\Theta^{(h)} F \ne 0$ and $\operatorname{ord} \Theta^{(h)} F = m_0$. By Step 2, $x^r$ divides $\Theta^{(h)} F$; write $\Theta^{(h)} F = x^r H$ with $\operatorname{ord} H = m_0 - |r| = d$. By Step 3 (a) and (c),
$$x_j^q\, \theta_j^{(h)} F' = \theta_j^{(h)}(x_j^q F') = \theta_j^{(h)}(\pi(F)) = \pi(\Theta^{(h)} F) = \pi(x^r H),$$
which is nonzero by Step 4. So $\theta_j^{(h)} F' \ne 0$, and by (1)
$$q + \operatorname{ord} \theta_j^{(h)} F' \le |r| + |N'| + 2d = m_0 + d + |N'|.$$
Since $q \nmid h$, the weight of $\theta_j^{(h)}$ vanishes on $q\mathbb N^m$, and Step 2 gives $C_q(F') \ne 0$ and $\operatorname{ord} C_q(F') \le \operatorname{ord} \theta_j^{(h)} F' \le m_0 + d + |N'| - q$. With (2) and $|N| = m_0 - q + |N'|$, this gives $d' \le d$.

*Step 7: the case $q \mid m_0$.* Let $c_\alpha x^\alpha$ be a term of $F$ with $|\alpha| = m_0$. Since $F$ is clean, $\alpha \notin q\mathbb N^m$. There is an index $i \ne j$ with $q \nmid \alpha_i$: otherwise $q$ divides every $\alpha_i$ with $i \ne j$, and since $q \mid |\alpha|$ it divides $\alpha_j$ too, so $\alpha \in q\mathbb N^m$. By Step 1 (ii) there is $h = p^v$ with $v < e$, so $h \le p^{e-1}$, and $\binom{\alpha_i}h \ne 0$. The operator $\theta_i^{(h)}$ keeps the term $c_\alpha x^\alpha$ up to the nonzero factor $\binom{\alpha_i}h$, so $\theta_i^{(h)} F \ne 0$ and $\operatorname{ord} \theta_i^{(h)} F = m_0$; write $\theta_i^{(h)} F = x^r H$ with $\operatorname{ord} H = d$, as in Step 6. By Step 3 (b) and (c),
$$\pi(x^r H) = \pi(\theta_i^{(h)} F) = (x_i + t_i)^h D_i^{(h)}(x_j^q F') = x_j^q (x_i + t_i)^h D_i^{(h)} F',$$
which is nonzero by Step 4. So $D_i^{(h)} F' \ne 0$, and by (1), dropping the nonnegative order of $(x_i + t_i)^h$,
$$q + \operatorname{ord} D_i^{(h)} F' \le m_0 + d + |N'|.$$
Then $\theta_i^{(h)} F' = x_i^h D_i^{(h)} F'$ is nonzero, of order at most $m_0 + d + |N'| - q + h$, and its weight vanishes on $q\mathbb N^m$ because $q \nmid h$. Step 2 gives $C_q(F') \ne 0$ and $\operatorname{ord} C_q(F') \le m_0 + d + |N'| - q + h$, and (2) gives $d' \le d + h \le d + p^{e-1}$. $\square$

The proof uses neither $p$-th roots in $k$ nor the number $m$ of variables, and it never needs $\operatorname{ord} F' \ge q$. It shows a little more than the statement: in Step 7 the order of $(x_i + t_i)^h$ is $h$ when $t_i = 0$, and then the same computation gives $d' \le d$. So an increase is possible only at a point $t$ with $t_i \ne 0$ for every index $i \ne j$ that can be used in Step 7, that is, at a point away from the strict transforms of the corresponding coordinate hyperplanes. This is the second cause of the increase observed in Example 1.4.5.

*What the bound does not say.* The theorem concerns one blowup of a point, at a $k$-rational point $t$ of the exceptional divisor, in the coordinates of the chart, and the residual orders are those of Definition 24.2.1 in these coordinates. It says nothing about blowups of larger centres, about points of the exceptional divisor that are not $k$-rational, or about residual orders maximized over all choices of coordinates. Above all it bounds one step, not a sequence. Moh also stated that the increases do not accumulate along a sequence of point blowups [Moh87]. Hauser and Perlega constructed, [over an algebraically closed field of characteristic $p$, an equation $z^{p^3} + F$ and an infinite sequence of point blowups, each at a point where the order of the transform is still $p^3$, along which the residual order tends to infinity]{.unproved latex-cmd="hbwarn"} [HP19a]. So a bounded increase at each step does not give a bounded invariant, and the residual order does not measure progress under point blowups. Their cycles are avoided by larger centres, and they do not contradict resolution; Hauser and Perlega also characterize the points at which the residual order increases [HP19b].

### Two examples

**Example 24.2.3 (the bound is attained).** Let $p = q = 2$, $F = x^3 y + x y^3$ and $\Delta = \{1, 2\}$: this is Example 1.4.5. The exponents $(3, 1)$ and $(1, 3)$ are not in $2\mathbb N^2$, so $F$ is clean, $F = xy(x^2 + y^2)$, $r = (1, 1)$, $G = x^2 + y^2$, $d = 2$, and $m_0 = 4$ is divisible by $q$. Take $j = 1$ and $t = (0, 1)$. Then $\pi(y) = x(y + 1)$ and, in characteristic $2$,
$$\pi(F) = x^4\big((y + 1) + (y + 1)^3\big) = x^4 (y + 1)\big(1 + (y + 1)^2\big) = x^4 y^2 (y + 1).$$
So $F' = x^2 y^3 + x^2 y^2$ and $C_2(F') = x^2 y^3$. Since $t_2 \ne 0$, the new boundary is $\Delta' = \{1\}$, so $r' = (2, 0)$, $G' = y^3$ and $d' = 3 = d + 1 = d + p^{e-1}$. The bound of Theorem 24.2.2 is attained. (In Example 1.4.5 the same point is $y_1 = 1$, and the coordinate $u = y_1 + 1$ there is the coordinate $y$ here.)

The proof runs through Step 7. A term of lowest degree is $x^\alpha$ with $\alpha = (3, 1)$, and $i = 2$ has $\alpha_2 = 1$ odd, so $h = 1$ and $\theta_2^{(1)} = y\,\partial_y$. It multiplies $x^3 y$ by $1$ and $x y^3$ by $3 = 1$, so $\theta_2^{(1)} F = F$ and $H = G$. Here $N' = 0$ because $t_2 \ne 0$, and $N = (2, 0)$. Every inequality is an equality: $\operatorname{ord} \pi(F) = 6 = |r| + |N'| + 2d$ in (1); $\theta_2^{(1)} F' = 3x^2 y^3 + 2x^2 y^2 = x^2 y^3$ has order $5 = m_0 + d + |N'| - q + h$; and $d' = 5 - |N| = 3$. The loss of $h = 1$ is the factor $(y + 1)^h$ of Step 7, which has order $0$ at this point.

**Example 24.2.4 (no increase when $q \nmid \operatorname{ord} F$).** Let $p = q = 2$, $F = x^2 y + x y^2 = xy(x + y)$ and $\Delta = \{1, 2\}$. The exponents $(2, 1)$ and $(1, 2)$ are not in $2\mathbb N^2$, so $F$ is clean; $r = (1, 1)$, $G = x + y$, $d = 1$, and $m_0 = 3$ is odd. Theorem 24.2.2 gives $d' \le 1$ at every point of every chart. Take $j = 1$ and $t = (0, c)$ with $c \in k$. In characteristic $2$,
$$\pi(F) = x^3\big((y + c) + (y + c)^2\big) = x^3\big(y^2 + y + c^2 + c\big),$$
so $F' = x(y^2 + y + c^2 + c)$, whose exponents $(1, 2)$, $(1, 1)$, $(1, 0)$ are not in $2\mathbb N^2$: $F'$ is clean.

- $c = 1$, the direction of the line $x + y = 0$. Then $F' = xy + xy^2$, $\Delta' = \{1\}$, $r' = (1, 0)$, $G' = y + y^2$ and $d' = 1 = d$.
- $c = 0$, the direction of $V(y)$. Then $F' = xy(1 + y)$, $\Delta' = \{1, 2\}$, $r' = (1, 1)$, $G' = 1 + y$ and $d' = 0$.
- $c \notin \{0, 1\}$. Then $\Delta' = \{1\}$, $r' = (1, 0)$, $G' = y^2 + y + c(c + 1)$ has the nonzero constant term $c(c + 1)$, and $d' = 0$.

The chart $j = 2$ is symmetric. So the residual order never increases, as the theorem says, and it stays equal to $1$ exactly in the direction of the factor $x + y$ of $G$. In the proof, Step 6 applies with $h = 1$, since $\binom 31 = 3 \ne 0$ in $k$, and $\Theta^{(1)}$ is the Euler operator $x\partial_x + y\partial_y$, which multiplies the terms of degree $3$ by $3 = 1$.

The two examples differ only in the degree of $F$ modulo $q$. In Example 24.2.3 the factor $(x + y)^2$ of $G$ is a square, after the blowup the term $x^2 y^2$ of $F'$ is a square and is lost to the cleaning, and the boundary component $V(y)$ that absorbed a factor of $F$ no longer passes through the point. In Example 24.2.4 the Euler operator sees all of $F$, and this cannot happen.

### The degree $p$ step

The equation $z^p = f$ describes a purely inseparable cover of degree $p$, and the study of such covers through vector fields is a second line of attack on resolution in characteristic $p$. Jacobson's Galois theory for purely inseparable extensions of exponent one [puts the intermediate fields of $K/K^p$, for $K$ finitely generated over a perfect field, in bijection with the restricted Lie subalgebras of $\operatorname{Der}(K)$ that are $K$-subspaces]{.unproved latex-cmd="hbwarn"}, that is, the subspaces closed under brackets and under $D \mapsto D^p$ [Jac64]. Ekedahl gave the geometric form of this correspondence: [on a normal variety, purely inseparable finite morphisms of height one correspond to $1$-foliations]{.unproved latex-cmd="hbwarn"}, the saturated subsheaves of the tangent sheaf closed under brackets and $p$-th powers [Eke87]. So a singularity $z^p = f$ can be studied through the vector field that defines the cover, and a resolution of the vector field gives information on the cover. [Resolution of singularities of vector fields is known on surfaces in characteristic zero (Seidenberg [Sei68]), and in dimension $3$ in characteristic zero for codimension one foliations (Cano [Can04]) and, in a weaker form after an almost étale cover, for foliations by curves (McQuillan and Panazzolo [MP13])]{.unproved latex-cmd="hbwarn"}. In characteristic $p$, Posva studied the singularities of quotients by $1$-foliations [Pos23] and showed that [$1$-foliations on surfaces and threefolds can be resolved if the underlying spaces are allowed to be tame regular Deligne-Mumford stacks, and otherwise reduced to a multiplicative type]{.unproved latex-cmd="hbwarn"} [Pos24].

The vector fields of characteristic $p$ behave differently from those of characteristic zero under blowups. For example, in characteristic $2$ the derivation $D = x\partial_y$ of $k[x, y]$ satisfies $D^2 = x^2\partial_y^2$, since $\partial_y x = 0$, and $\partial_y^2 = 2D_y^{(2)} = 0$ in characteristic $2$, so $D^2 = 0$ and $D$ is $p$-closed; Exercise 24.9.6 follows it through a point blowup. The method of this book does not use the degree $p$ step: it never resolves a purely inseparable cover, and inseparability enters it only through the wild cases of the one variable step, where it appears as defect of a valuation (Chapter 16).

The residual order of a purely inseparable equation can increase at a point blowup, by at most $p^{e-1}$ by Theorem 24.2.2, and the two examples show that the bound and its refinement are both attained. But the increases can accumulate along an infinite sequence of point blowups, and no invariant of these equations is known that decreases under the blowups of a resolution in every dimension.
