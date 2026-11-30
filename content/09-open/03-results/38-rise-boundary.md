---
title: A rise of the residual slope needs a boundary component
nodes: [SG0000009K, SG0000009M, SG0000009R, SG0000009T, SG000000CR]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A rise of the residual slope needs a boundary component

This section reports the thirty-eighth research result. It is from the track M2 (tamnd/singularity#287), and it works on the task U5 of research note 104 (tamnd/singularity#351). The question is the one of Remark 3.34.13: can the residual slope $\omega$ of Volume 7, Section 4.4, go up under Rule 61.9' at a point $\xi'$ in the chart of $x_j$ that lies on the strict transform of each component $V(x_k)$ of the boundary with $k \ne j$? The answer is no. A step raises $\omega$ by at most $\sum_{k \in K \cap E} \mu_k$, where $K$ is the set of indices of the center at which the new point is off the coordinate hyperplane (Theorem 3.38.4). So a rise needs $K \cap E \ne \emptyset$ (Corollary 3.38.5), and this settles the question of Remark 3.34.13 and item 2 of the open list of Section 3.34. The bound is sharp (Example 3.38.8). The main tool is a lifting lemma: each solving translation at the new point comes from a translation at the old point that lowers no slope (Lemma 3.38.2). The section also shows that the hypothesis "$\omega$-constant" on a curve center cannot be dropped (Example 3.38.9), and it explains why the bound does not prove Conjecture 3.34.12 (Remark 3.38.12). Section 3.44 later shows that this conjecture is false.

The results come from research note 106 and from its referee check, research note 106a. The check found the proofs correct and found two serious faults in the note: its section of computations was empty, and it said that the bound is never reached. This section applies all twelve fixes of the check (see the Status).

### Motivation

Theorems 4.4.7 and 4.4.8 of Volume 7 show that $\omega$ can go up under Rule 61.9'. In both theorems the rise happens at a point $x_2' = \lambda \ne 0$ in the chart of $x_0$ after the blowup of the closed point, and $2 \in E$. So the new point is off the strict transform of the component $V(x_2)$ of the boundary. Section 3.34 found the same thing in every rise that its searches met: in the chart of $x_j$, the new point is off the strict transform of a component $V(x_k)$ of the boundary with $k \ne j$. Remark 3.34.13 asked whether this is a theorem. If it is, then a proof of termination must only pay for the components of $E$ that the branch leaves.

The obstruction to a direct proof is the new preparation at $\xi'$. By Proposition 4.5.30 of Volume 7, a rise needs a solvable vertex at $\xi'$, so the coordinate $z' = z / x_j$ is not prepared, and the translations at $\xi'$ can cancel monomials. Research note 104 feared that such a cancellation could raise $\delta$ without a loss of a component. Lemma 3.38.2 shows that it cannot. Each translation at $\xi'$ is the image of a translation at $\xi$ whose monomials are $p$-th roots of monomials of $a_p$. So the translation does not leave the Newton polyhedron of the old coordinate, for any weight. Then a superadditivity argument bounds $\delta(\xi')$ by $2\delta - 1 - \mu_j$ (Proposition 3.38.3), and the bound for $\omega$ follows by subtraction.

### Setting

We keep the setting of Volume 7, Section 4.4. So $p$ is odd, $k$ is perfect of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and
$$f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}, \qquad \operatorname{ord} a_i \ge i,$$
with a boundary $E \subseteq \{0, 1, 2\}$. We assume that $f$ is not a unit times $(z - \varphi)^{2p}$. This holds if $f$ is reduced, and then it holds for the strict transform too. The slopes $\delta$, $\mu_k$, $\delta_S$ and $\omega = \delta - \sum_{k \in E} \mu_k$ are those of Definition 4.4.1, and the facts of Remark 4.4.2 are used as there.

For a coordinate $c = z + h$ with $h \in \mathfrak m_R$, write $a_i^{(c)}$ for the coefficients of $f$ in $c$, with $a_0^{(c)} = 1$. Since $z = c - h$, Taylor's formula gives
$$a_i^{(z + h)} = \sum_{i' = 0}^{i} \binom{2p - i'}{i - i'} a_{i'}\, (-h)^{i - i'}. \tag{38.1}$$
For each vector $v \in \mathbb R_{\ge 0}^3$, not only for the seven weights of Definition 4.4.1, put $v(x^\alpha) = v \cdot \alpha$, extend $v$ to power series by the minimum over the support (with $v(0) = \infty$), and put
$$\varphi_c(v) = \min_{1 \le i \le 2p} \frac{v(a_i^{(c)})}{i}.$$
For the seven weights, $\varphi_c(v)$ is the value $\delta_c(v)$ of Definition 4.4.1. Each $v \mapsto v(a)$ is a minimum of linear functions of $v$, so $\varphi_c$ is a minimum of linear functions. Hence $\varphi_c(tv) = t \varphi_c(v)$ for $t \ge 0$, and $\varphi_c$ is *superadditive*:
$$\varphi_c(v_1) + \varphi_c(v_2) \le \varphi_c(v_1 + v_2). \tag{38.2}$$
Since the exponents are $\ge 0$, $\varphi_c$ is also monotone: $v \le w$ entrywise gives $\varphi_c(v) \le \varphi_c(w)$.

The valuations $v_{(1,1,1)} = \operatorname{ord}$, $v_{e_k}$ and $v_{\mathbb 1_S}$ are the monomial valuations of the prime ideals $\mathfrak m$, $(x_k)$ and $(x_S)$. So for a fixed $c$ the value $\varphi_c(v)$ at one of these weights depends only on the prime, and not on the choice of base coordinates that keep the prime. Let $z$ be simultaneously prepared (Remark 4.4.2 (2)). Then $\varphi_z(1,1,1) = \delta$, $\varphi_z(e_k) = \mu_k$ and $\varphi_z(\mathbb 1_S) = \delta_S$.

**The step.** Let $\omega(\xi) > 0$. Then Rule 61.9' (Definition 4.4.5) takes a divisorial step or a main step, and its center is $V(z, x_S)$, with $z$ the simultaneously prepared coordinate of the definition. The center is the closed point ($S = \{0, 1, 2\}$), a curve ($|S| = 2$), which is $\omega$-constant since the step is a main step, or a surface ($|S| = 1$) in a divisorial step, with $\mu_S \ge 1$. At $\omega = 0$ the rule takes monomial steps, and Theorem 4.4.13 of Volume 7 shows that $\omega$ stays $0$. Fix $j \in S$, and let $\xi'$ be a $k$-rational point of multiplicity $2p$ in the chart of $x_j$, at $x_k' = x_k / x_j = \lambda_k$ for $k \in S \setminus \{j\}$ and $z' = z / x_j = \nu$. Put
$$K = \{k \in S \setminus \{j\} : \lambda_k \ne 0\}, \qquad E' = \{j\} \cup (E \setminus K).$$
The strict transform of $V(x_k)$, $k \ne j$, passes through $\xi'$ if and only if $k \notin K$, so $E'$ is the new boundary. Here $V(x_j)$ at $\xi'$ is the exceptional divisor of the step.

**The reduction to the origin of the chart.** Put $\tilde x_k = x_k - \lambda_k x_j$ for $k \in K$, and $\tilde x_k = x_k$ for the other $k$. This is a linear change of the regular system of parameters. In the coordinates $\tilde x$ the point $\xi'$ is the origin of the chart of $\tilde x_j = x_j$, apart from the value $\nu$ of $z'$. The change keeps the primes $\mathfrak m$, $(x_j)$, $(x_k)$ for $k \notin K$, and $(x_S)$, since $(x_j, x_k - \lambda_k x_j) = (x_j, x_k)$. It also keeps the ideal $(z, x_S)$ of the center, so the chart does not change. So $\delta$, $\mu_j$, the $\mu_k$ with $k \notin K$, and $\delta_S$ have the same values in the coordinates $\tilde x$, and $z$ still gives these values. The coordinates $\tilde x$ need not be adapted to $E$ when $K \cap E \ne \emptyset$, but the proofs below use only the weights of the primes above. From now on we write $x$ for $\tilde x$. Local coordinates at $\xi'$ are $y_j = x_j$, $y_k = x_k / x_j$ for $k \in S \setminus \{j\}$, and $y_l = x_l$ for $l \notin S$. They are adapted to $E'$: $V(y_j)$ is the exceptional divisor, and $V(y_k)$ for $k \notin K \cup \{j\}$ is the strict transform of $V(x_k)$.

The chart sends a monomial $x^\alpha$ to $y^{\alpha^\flat}$, with
$$\alpha^\flat_j = \sum_{k \in S} \alpha_k, \qquad \alpha^\flat_k = \alpha_k \quad (k \ne j). \tag{38.3}$$
The map $\alpha \mapsto \alpha^\flat$ is injective, with inverse $\alpha_j = \alpha^\flat_j - \sum_{k \in S \setminus \{j\}} \alpha^\flat_k$.

### The lifting lemma

**Lemma 3.38.1 (transform of a coordinate).** Let $c = z + h$ be a coordinate at $\xi$ such that $h / x_j$ is a power series in $y$, and put $c' = c / x_j$. Then the coefficients of the strict transform $f' = x_j^{-2p} f$ in $c'$ are
$$b_i^{(c')} = x_j^{-i}\, a_i^{(c)}, \qquad \operatorname{supp} b_i^{(c')} = \{\alpha^\flat - i e_j : \alpha \in \operatorname{supp} a_i^{(c)}\}.$$
In particular, for each $v \in \mathbb R_{\ge 0}^3$,
$$\varphi_{c'}(v) = \varphi_c(v^\sharp) - v_j, \qquad v^\sharp = v_j \mathbb 1_S + \sum_{k \ne j} v_k e_k, \tag{38.4}$$
where $\varphi_{c'}$ is computed at $\xi'$ from the $b_i^{(c')}$ in the coordinates $y$.

Lean: none yet

*Proof.* We have $f = c^{2p} + \sum_i a_i^{(c)} c^{2p-i}$ and $c = x_j c'$, so $x_j^{-2p} f = c'^{2p} + \sum_i x_j^{-i} a_i^{(c)} c'^{2p-i}$. The coefficients of a monic polynomial in $c'$ are unique, so $b_i^{(c')} = x_j^{-i} a_i^{(c)}$. The chart sends $x^\alpha$ to $y^{\alpha^\flat}$, and distinct monomials go to distinct monomials by the injectivity of (38.3). So no terms cancel, and the support is as stated. For (38.4),
$$v \cdot (\alpha^\flat - i e_j) = v_j \sum_{k \in S} \alpha_k + \sum_{k \ne j} v_k \alpha_k - i v_j = v^\sharp \cdot \alpha - i v_j.$$
Divide by $i$ and take the minimum over $i$ and over the support. $\square$

We use these values of $v^\sharp$. For $v = (1,1,1)$: $v^\sharp = 2 \cdot (1,1,1) - e_j$ for the point, $v^\sharp = (1,1,1) + e_l$ for the curve $S = \{j, l\}$, and $v^\sharp = (1,1,1)$ for a surface. For $v = e_j$: $v^\sharp = \mathbb 1_S$. For $v = e_k$ with $k \ne j$: $v^\sharp = e_k$.

**Lemma 3.38.2 (solving forms lift).** Let $c$ and $c' = c / x_j$ be as in Lemma 3.38.1. Suppose that the vertex of $c'$ for the weight $(1,1,1)$ at $\xi'$ is solvable, with the form $C$. Put $H = x_j\, C$, written in $x$ by $y_j = x_j$ and $y_k = x_k / x_j$. Then:

1. Each monomial of $H$ is $x^{\alpha / p}$ for some $\alpha \in \operatorname{supp} a_p^{(c)}$. In particular $H$ is a polynomial in $\mathfrak m_R$.
2. For each $v \in \mathbb R_{\ge 0}^3$, $v(H) \ge \varphi_c(v)$ and $\varphi_{c + H}(v) \ge \varphi_c(v)$.
3. $(c + H) / x_j = c' + C$.

Lean: none yet

*Proof.* (1) The vertex is solvable, so $\operatorname{in}_{(1,1,1)} b_p^{(c')} = 2 C^p$, since $(c' + C)^{2p} = (c'^p + C^p)^2$ in characteristic $p$. Write $C = \sum_\beta c_\beta y^\beta$. The field $k$ is perfect of characteristic $p$, so $C^p = \sum_\beta c_\beta^p y^{p\beta}$, with distinct monomials and nonzero coefficients. Since $2 \ne 0$ in $k$, each $y^{p\beta}$ with $c_\beta \ne 0$ is in the support of $b_p^{(c')}$. By Lemma 3.38.1, $p\beta = \alpha^\flat - p e_j$ for some $\alpha \in \operatorname{supp} a_p^{(c)}$. In $x$, the monomial $x_j y^\beta$ of $H$ is $x^g$ with $g_k = \beta_k$ for $k \ne j$ and $g_j = 1 + \beta_j - \sum_{k \in S \setminus \{j\}} \beta_k$. By (38.3), $p g_k = \alpha_k$ for $k \ne j$, and
$$p g_j = p + (\alpha^\flat_j - p) - \sum_{k \in S \setminus \{j\}} \alpha_k = \alpha_j.$$
So $g = \alpha / p$. Its entries are integers for $k \ne j$, $g_j$ is an integer, and $g_j = \alpha_j / p \ge 0$. Since $|\alpha| \ge p$, $|g| \ge 1$, and $H \in \mathfrak m_R$.

(2) For a monomial $x^{\alpha/p}$ of $H$, $v \cdot \alpha / p \ge v(a_p^{(c)}) / p \ge \varphi_c(v)$. By (38.1) with $c$ in place of $z$, each term of $a_i^{(c + H)}$ is a multiple of $a_{i'}^{(c)} H^{i - i'}$, and its $v$-value is at least $i' \varphi_c(v) + (i - i') \varphi_c(v) = i \varphi_c(v)$.

(3) $H / x_j = C$. $\square$

So the polyhedron of $c + H$ lies in the polyhedron of $c$ for all weights at once. Lemma 3.38.2 is the full form of the shadow lemma 3.34.6: the shadow lemma describes the part of $b_i$ on $y_K = 0$, and Lemma 3.38.2 says that each $(1,1,1)$ translation at $\xi'$ comes from a translation at $\xi$ that lowers no slope of $c$. This is all that the proofs below need. At $\xi'$ only $\delta(\xi')$ needs an upper bound. The $\mu_k(\xi')$ enter $\omega(\xi')$ with a minus sign, and their values at $z'$ bound them from below. The same proof lifts a solving form for another weight, but the lifted translation then need not have bounded degree, and we do not need it. The argument is also the one of Step 4 of the proof of Theorem 4.4.13 of Volume 7, for the divisorial step, here done for all charts.

### The slope at the new point

**Proposition 3.38.3 (the slope at the new point).** In the setting above, put $c_0 = z - \nu x_j$, so that $c_0' = c_0 / x_j = z' - \nu$ vanishes at $\xi'$. There is a polynomial $G \in \mathfrak m_R$ such that $c = c_0 + G$ and $c' = c / x_j$ satisfy:

1. $\delta(\xi') = \varphi_{c'}(1,1,1) = \varphi_c((1,1,1)^\sharp) - 1$;
2. $\varphi_c(v) \ge \varphi_{c_0}(v)$ for each $v \in \mathbb R_{\ge 0}^3$, and $\varphi_c(1,1,1) \le \delta$.

Hence:

- for the point, $\delta(\xi') \le 2\delta - 1 - \varphi_{c_0}(e_j)$;
- for a curve $S = \{j, l\}$ with third index $m$, $\delta(\xi') \le 2\delta - 1 - \varphi_{c_0}(e_j) - \varphi_{c_0}(e_m)$;
- for a surface, $\delta(\xi') \le \delta - 1$.

If $\nu = 0$, then $c_0 = z$ and $\varphi_{c_0}(e_k) = \mu_k$ for each $k \notin K$. So the bounds are $\delta(\xi') \le 2\delta - 1 - \mu_j$ for the point and $\delta(\xi') \le 2\delta - 1 - \mu_j - \mu_m$ for a curve.

Lean: none yet

*Proof.* Start with $c_0$. If the $(1,1,1)$ vertex of $c_n'$ at $\xi'$ is solvable, with the form $C_n$, put $c_{n+1} = c_n + x_j C_n$. By Lemma 3.38.2, $x_j C_n$ is a polynomial in $\mathfrak m_R$, $c_{n+1}' = c_n' + C_n$, and $\varphi_{c_{n+1}} \ge \varphi_{c_n}$ on $\mathbb R_{\ge 0}^3$. By the vertex criterion (Remark 4.4.2 (1)) at $\xi'$, $\varphi_{c_{n+1}'}(1,1,1) > \varphi_{c_n'}(1,1,1)$. These numbers lie in $\frac1B \mathbb Z$, with $B = \operatorname{lcm}(1, \dots, 2p)$ (Remark 4.4.3), and they are bounded. Indeed, by (38.4), monotonicity and $(1,1,1)^\sharp \le 2 \cdot (1,1,1)$,
$$\varphi_{c_n'}(1,1,1) = \varphi_{c_n}((1,1,1)^\sharp) - 1 \le 2 \varphi_{c_n}(1,1,1) - 1 \le 2\delta - 1,$$
where $\varphi_{c_n}(1,1,1) \le \delta$ since $\delta$ is the supremum over the coordinates. So the process stops at some $c_N$ whose vertex is not solvable. Then $\delta(\xi') = \varphi_{c_N'}(1,1,1)$ by Remark 4.4.2 (1), since the coordinates $y$ are adapted to $E'$. Put $G = c_N - c_0$. This gives (1) and (2).

For the bounds, write $\varphi = \varphi_c$. For the point, $(1,1,1)^\sharp + e_j = 2 \cdot (1,1,1)$. So by (38.2), homogeneity and (2),
$$\varphi((1,1,1)^\sharp) \le 2\varphi(1,1,1) - \varphi(e_j) \le 2\delta - \varphi_{c_0}(e_j).$$
For the curve, $(1,1,1)^\sharp + e_j + e_m = (1,1,1) + e_l + e_j + e_m = 2 \cdot (1,1,1)$, and in the same way $\varphi((1,1,1)^\sharp) \le 2\delta - \varphi_{c_0}(e_j) - \varphi_{c_0}(e_m)$. For a surface, $(1,1,1)^\sharp = (1,1,1)$ and $\varphi(1,1,1) \le \delta$. Subtract $1$ by (1). If $\nu = 0$, then $c_0 = z$, and $\varphi_z(e_k) = \mu_k$ for $k \notin K$ by the reduction. $\square$

The bound for the point is reached on many edges of the rule graphs (Proposition 3.38.11), and at a rise in Example 3.38.8. At the rise of Theorem 4.4.8 for $p = 3$ it is not reached: there $\delta = 2$ and $\mu_0 = \frac13$, so the bound is $\frac83$, and $\delta(\xi') = \frac73$.

### The bound for the residual slope

**Theorem 3.38.4 (a rise needs a boundary component).** Let $\xi$ be a point of multiplicity $2p$ with $\omega(\xi) > 0$. Choose base coordinates adapted to $E$ and a simultaneously prepared $z$, and let Rule 61.9', with any tie-break, blow up the center $V(z, x_S)$. Let $\xi'$ be a $k$-rational point of multiplicity $2p$ over $\xi$ in the chart of $x_j$, with $K$ and $E'$ as above. Then
$$\omega(\xi') \le \omega(\xi) + \sum_{k \in K \cap E} \mu_k - [j \notin E]\, \mu_j,$$
where $[j \notin E]$ is $1$ if $j \notin E$ and $0$ if $j \in E$. For the blowup of the closed point the bound holds at each point $\xi$ of multiplicity $2p$ with $\omega(\xi) > 0$, whatever center the rule takes there. For a curve the proof uses only that the curve is $\omega$-constant, and not the tie-break.

Lean: none yet

*Proof.* First let $\nu = 0$. At $\xi'$ the boundary is $E'$, so
$$\omega(\xi') = \delta(\xi') - \mu_j(\xi') - \sum_{k \in E' \setminus \{j\}} \mu_k(\xi').$$
The $\mu$ at $\xi'$ are suprema over the coordinates, so they are at least the values at $z'$. By (38.4) with $v = e_j$ and with $v = e_k$,
$$\mu_j(\xi') \ge \varphi_z(\mathbb 1_S) - 1 = \delta_S - 1, \qquad \mu_k(\xi') \ge \varphi_z(e_k) = \mu_k \quad (k \in E' \setminus \{j\} = E \setminus (K \cup \{j\})),$$
with $\delta_S = \delta$ for the point. Here $V(y_k)$ at $\xi'$ is the strict transform of $V(x_k)$, so these are the $\mu$ of the components of $E'$.

*The point.* By Proposition 3.38.3,
$$\omega(\xi') \le (2\delta - 1 - \mu_j) - (\delta - 1) - \sum_{k \in E \setminus (K \cup \{j\})} \mu_k = \delta - \mu_j - \sum_{k \in E \setminus (K \cup \{j\})} \mu_k.$$
If $j \in E$, the right side is $\delta - \sum_{k \in E \setminus K} \mu_k = \omega + \sum_{k \in K \cap E} \mu_k$. If $j \notin E$, it is $\omega + \sum_{k \in K \cap E} \mu_k - \mu_j$.

*A curve* $S = \{j, l\}$ *with third index* $m$. First, $\delta_S = \delta - \mu_m$. Indeed, for a monomial $x^\alpha$ of $a_i^{(z)}$, $|\alpha| = (\alpha_j + \alpha_l) + \alpha_m \ge i \delta_S + i \mu_m$, so $\delta \ge \delta_S + \mu_m$. The curve is $\omega$-constant, that is, $\delta_S - \sum_{k \in S \cap E} \mu_k = \delta - \sum_{k \in E} \mu_k$, so $\delta - \delta_S = [m \in E]\, \mu_m$. If $m \in E$, this is the claim. If $m \notin E$, then $\delta = \delta_S \le \delta - \mu_m$, so $\mu_m = 0$, and again $\delta_S = \delta - \mu_m$. Now Proposition 3.38.3 gives
$$\omega(\xi') \le (2\delta - 1 - \mu_j - \mu_m) - (\delta - \mu_m - 1) - \sum_{k \in E \setminus (K \cup \{j\})} \mu_k = \delta - \mu_j - \sum_{k \in E \setminus (K \cup \{j\})} \mu_k.$$
This is the expression of the point, and the same two cases finish the proof.

*A surface* $S = \{j\}$. Here $K = \emptyset$ and $E' = E \cup \{j\}$. We have $\mu_j(\xi') \ge \mu_j - 1$ and $\delta(\xi') \le \delta - 1$, so $\omega(\xi') \le \delta - \mu_j - \sum_{k \in E \setminus \{j\}} \mu_k$. This is $\omega$ if $j \in E$, and $\omega - \mu_j$ if $j \notin E$.

Now let $\nu \ne 0$. By Remark 4.4.2 (6), applied to the simultaneously prepared $z$ in the original coordinates, the points of multiplicity $2p$ lie on $z' = 0$ unless $\delta = 1$ and $\mu_k = 0$ for each $k \in E$. So $\delta = 1$ and $\omega = 1$, and we must show $\omega(\xi') \le 1 - [j \notin E]\, \mu_j$. A surface does not occur: by Proposition 3.38.3, $\delta(\xi') \le \delta - 1 = 0$, but $\xi'$ has multiplicity $2p$. For the point and a curve, the term $-\nu x_j$ of $c_0$ has $e_j$-value $1 \ge \mu_j$, since $\mu_j \le \delta = 1$. So in (38.1) each term $a_{i'} (\nu x_j)^{i - i'}$ has $e_j$-value at least $i' \mu_j + (i - i') \ge i \mu_j$, and $\varphi_{c_0}(e_j) \ge \mu_j$. Proposition 3.38.3 gives $\delta(\xi') \le 2 - 1 - \mu_j = 1 - \mu_j$, where for a curve we drop the term $-\varphi_{c_0}(e_m) \le 0$. If $j \in E$, then $\mu_j = 0$. So
$$\omega(\xi') \le \delta(\xi') \le 1 - \mu_j = \omega - [j \notin E]\, \mu_j. \qquad \square$$

The proof uses only the kind of the center: the closed point, an $\omega$-constant curve, or a surface with $\mu_S \ge 1$, each of the form $V(z, x_S)$ with $z$ simultaneously prepared. It does not use the reason why the rule chose the center among tied ones. So the bound holds for each tie-break and for each choice of base coordinates adapted to $E$.

**Corollary 3.38.5 (consequences).** In the setting of Theorem 3.38.4:

1. If $K \cap E = \emptyset$, then $\omega(\xi') \le \omega(\xi)$, and $\omega(\xi') \le \omega(\xi) - \mu_j$ if also $j \notin E$. So a rise needs $K \cap E \ne \emptyset$, for each kind of step and each $\nu$. More precisely, a rise needs an index $k \in E \cap S$, $k \ne j$, with $\mu_k > 0$, such that $\xi'$ is not on the strict transform of $V(x_k)$.
2. At the origin of a chart ($K = \emptyset$), $\omega$ does not go up, also when the new point needs a new preparation. This is the first half of Theorem 4.5.21 of Volume 7 (no increase), for the full germ and without the toric model. It says nothing about the second half, the finiteness of the runs on which $\omega$ is constant.
3. A rise is at most $\sum_{k \in K \cap E} \mu_k < |K \cap E|$, and this bound is reached (Example 3.38.8). If $j \notin E$, a rise needs $\sum_{k \in K \cap E} \mu_k > \mu_j$.
4. If $E = \emptyset$ at $\xi$, then $\omega(\xi') \le \omega(\xi) - \mu_j$ at each point $\xi'$ of multiplicity $2p$ over the center. If $E = \{e\}$, a rise needs $e \in K$, so $\xi'$ is off the strict transform of $V(x_e)$.

Lean: none yet

*Proof.* (1), (2) and (4) are the case $K \cap E = \emptyset$ of Theorem 3.38.4. In (1) the sum $\sum_{k \in K \cap E} \mu_k$ must be positive at a rise, so some $k \in K \cap E$ has $\mu_k > 0$. For (3), a main step has $\mu_k < 1$ for each $k$, since Definition 4.4.5 (1) takes a divisorial step when some $\mu_k \ge 1$, and a divisorial step has $K = \emptyset$. $\square$

The slogan "the boundary loses a component" needs care. When $j \in E$, the component $V(x_j)$ always leaves, since its strict transform misses the chart of $x_j$, and the exceptional divisor with the same index replaces it. This happens also at chart origins, where $\omega$ never goes up. The component that a rise must leave is a $V(x_k)$ with $k \in E \cap S$ and $k \ne j$, as in (1).

**Remark 3.38.6 (relation to Lemma 3.34.5 and to Remark 4.5.17).** For the point, the proof of Theorem 3.38.4 gives
$$\omega(\xi') \le \delta(\xi') - (\delta - 1) - \sum_{l \in E' \setminus \{j\}} \mu_l,$$
with no hypothesis, since the $\mu$ at $\xi'$ are at least their values at $z'$. Lemma 3.34.5 is the case of equality, under its hypothesis $\mu_j' = \delta - 1$ and $\mu_l' = \mu_l$. Research note 104 observed that, with $K \cap E = \emptyset$, a rise in this inequality needs $\delta(\xi') > 2\delta - 1 - [j \in E]\, \mu_j$. Proposition 3.38.3 excludes this, with room $[j \notin E]\, \mu_j$. A cancellation between the shadows of Lemma 3.34.6 and the translation cannot raise $\delta$ above $2\delta - 1 - \mu_j$, because each translation at $\xi'$ comes from a translation at $\xi$ that keeps $\mu_j$ (Lemma 3.38.2 (2)). Remark 4.5.17 of Volume 7 bounds the value $\omega_{z'}(\xi')$ at the coordinate $z'$, before the new preparation, and Proposition 4.5.30 shows that a rise needs a new preparation. Theorem 3.38.4 bounds the true value $\omega(\xi')$, after the new preparation.

### Examples

**Example 3.38.7 (Theorems 4.4.7 and 4.4.8).** In Theorem 4.4.8 of Volume 7, $E = \{0, 2\}$, $\delta = 2$, $\mu = (\frac1p, \frac12, \frac{p-1}p)$, and the rise is at $x_1' = 0$, $x_2' = \lambda \ne 0$ in the chart of $x_0$. So $j = 0$, $K = \{2\}$, and the bound of Theorem 3.38.4 is $\omega + \mu_2 = 1 + \frac{p-1}p$. The theorem gives $\omega(\xi') = \frac{p+1}p$, so the gap between the bound and the rise is $\frac{p-2}p$, that is $\frac13$ for $p = 3$ and $\frac35$ for $p = 5$. In Theorem 4.4.7, $E = \{0, 1, 2\}$, $\mu = (\frac1{p+1}, \frac12, \frac{p-1}{p+1})$, $\omega = \frac{p+3}{2(p+1)}$, the rise is at the same kind of point, and $\omega(\xi') = \frac{p+2}{2p}$. The bound is $\omega + \mu_2 = \frac{3p+1}{2(p+1)}$, and the gap is $\frac{p^2 - p - 1}{p(p+1)}$, that is $\frac5{12}$ for $p = 3$ and $\frac{19}{30}$ for $p = 5$.

The germ of Theorem 4.4.8 for $p = 3$ also shows how the bound works. Keep the germ and change only the boundary. The new point has $\delta(\xi') = \frac73$ and $\mu(\xi') = (1, \frac12, 0)$ for each $E$ [C], and the rule takes the point for each of the four sets $E$ below [C]:

| $E$ | $\omega(\xi)$ | $E'$ | $\omega(\xi')$ | bound of Theorem 3.38.4 |
|---|---|---|---|---|
| $\{0\}$ | $\frac53$ | $\{0\}$ | $\frac43$ | $\frac53$ |
| $\{0, 1\}$ | $\frac76$ | $\{0, 1\}$ | $\frac56$ | $\frac76$ |
| $\{0, 2\}$ | $1$ | $\{0\}$ | $\frac43$ | $1 + \mu_2 = \frac53$ |
| $\{0, 1, 2\}$ | $\frac12$ | $\{0, 1\}$ | $\frac56$ | $\frac12 + \mu_2 = \frac76$ |

The number $\omega(\xi')$ does not see whether $2 \in E$, because $V(x_2)$ does not pass through $\xi'$. The step is a rise exactly when $2 \in E$, since then $\omega(\xi)$ is smaller by $\mu_2$. So in this example the rise is the loss of the component $V(x_2)$ and nothing else. This is the general picture of Theorem 3.38.4: the new point does not know the components of $E$ that it leaves, but the old $\omega$ paid for them.

**Example 3.38.8 (the bound is attained).** Let $p = 3$, let $k$ be any perfect field of characteristic $3$, let $E = \{0, 1, 2\}$, and let
$$f = z^6 + 2x_0^2 x_1 x_2^3\, z^3 + x_0^5 x_1 x_2^4\, z^2 + x_0^4 x_1^2 x_2^6 + x_0^{16} x_1^7 x_2^4.$$
This germ is the node at depth 6 of germ 18 of the seed 981 of research note 98, on the branch "divisorial step at $x_1$; point, chart of $x_2$; divisorial step at $x_2$; point, chart of $x_1$; divisorial step at $x_1$; point, chart of $x_0$" from the root. Here $a_3 = 2x_0^2 x_1 x_2^3$, $a_4 = x_0^5 x_1 x_2^4$, $a_6 = x_0^4 x_1^2 x_2^6 + x_0^{16} x_1^7 x_2^4$, and the other $a_i$ are $0$. In characteristic $3$, $\partial f / \partial z = 2 a_4 z$. A monic factor $g$ with $g^2 \mid f$ divides $\partial f / \partial z$, so $g = z$, but $z$ does not divide $f$. So $f$ is reduced.

*The invariants at* $\xi$. For each of the seven weights the least value of $v(a_i)/i$ comes from $a_3$, or from $a_3$ and the first monomial of $a_6$, or from a single monomial:

| weight | $a_3$ | $a_4$ | $a_6$, first | $a_6$, second | value |
|---|---|---|---|---|---|
| $(1,1,1)$ | $2$ | $\frac52$ | $2$ | $\frac92$ | $\delta = 2$ |
| $e_0$ | $\frac23$ | $\frac54$ | $\frac23$ | $\frac83$ | $\mu_0 = \frac23$ |
| $e_1$ | $\frac13$ | $\frac14$ | $\frac13$ | $\frac76$ | $\mu_1 = \frac14$ |
| $e_2$ | $1$ | $1$ | $1$ | $\frac23$ | $\mu_2 = \frac23$ |
| $\mathbb 1_{01}$ | $1$ | $\frac32$ | $1$ | $\frac{23}6$ | $\delta_{01} = 1$ |
| $\mathbb 1_{02}$ | $\frac53$ | $\frac94$ | $\frac53$ | $\frac{10}3$ | $\delta_{02} = \frac53$ |
| $\mathbb 1_{12}$ | $\frac43$ | $\frac54$ | $\frac43$ | $\frac{11}6$ | $\delta_{12} = \frac54$ |

The values $\frac23$, $\frac14$, $\frac53$ and $\frac54$ are not integers, so these vertices are not solvable. At the weights $(1,1,1)$ and $\mathbb 1_{01}$ the initial part is $(z^3 + x_0^2 x_1 x_2^3)^2$, and it is the $6$-th power of a linear form in $z$ only if $x_0^2 x_1 x_2^3$ is a cube, which it is not. So $z$ is simultaneously prepared (Remark 4.4.2 (1)). Then $\omega = 2 - \frac23 - \frac14 - \frac23 = \frac5{12}$. No $\mu_k$ is $\ge 1$, so the rule takes a main step. The three curves have $\omega(\eta_{01}) = 1 - \frac23 - \frac14 = \frac1{12}$, $\omega(\eta_{02}) = \frac53 - \frac43 = \frac13$ and $\omega(\eta_{12}) = \frac54 - \frac14 - \frac23 = \frac13$. None is $\frac5{12}$, so no curve is $\omega$-constant, and the rule blows up the point, for each tie-break.

*The new point.* Take the chart of $x_0$ at $x_1' = \lambda \ne 0$, $x_2' = 0$, $z' = 0$, with coordinates $y_0 = x_0$, $y_1 = x_1 / x_0 - \lambda$, $y_2 = x_2 / x_0$. So $j = 0$, $K = \{1\}$ and $E' = \{0, 2\}$. Write $x_0$ for $y_0$. The transform has
$$b_3 = 2x_0^3 (\lambda + y_1) y_2^3, \qquad b_4 = x_0^6 (\lambda + y_1) y_2^4, \qquad b_6 = x_0^6 (\lambda + y_1)^2 y_2^6 + x_0^{21} (\lambda + y_1)^7 y_2^4.$$
The $(1,1,1)$ vertex has value $2$, from $b_3$ and the first term of $b_6$, with the initial part $(z'^3 + \lambda x_0^3 y_2^3)^2 = (z' + \rho x_0 y_2)^6$, where $\rho \in k$ is the cube root of $\lambda$. So it is solvable, with $C = \rho x_0 y_2$. Put $Z = z' + C$. In characteristic $3$, $(Z - C)^6 = Z^6 - 2C^3 Z^3 + C^6$, $(Z - C)^3 = Z^3 - C^3$ and $(Z - C)^2 = Z^2 - 2CZ + C^2$, so the coefficients in $Z$ are $b_1 = b_2 = 0$ and
$$b_3^{(Z)} = 2x_0^3 y_1 y_2^3, \qquad b_4^{(Z)} = x_0^6 (\lambda + y_1) y_2^4, \qquad b_5^{(Z)} = -2\rho x_0^7 (\lambda + y_1) y_2^5,$$
$$b_6^{(Z)} = x_0^6 y_1^2 y_2^6 + \rho^2 x_0^8 (\lambda + y_1) y_2^6 + x_0^{21} (\lambda + y_1)^7 y_2^4.$$
For the constant term, $\lambda^2 - 2\lambda(\lambda + y_1) + (\lambda + y_1)^2 = y_1^2$. The $(1,1,1)$ values are $\frac73$ ($b_3$), $\frac52$ ($b_4$), $\frac{12}5$ ($b_5$) and $\frac73$ ($b_6$). The value $\frac73$ is not an integer, so the vertex is not solvable, and $\delta(\xi') = \frac73$. This is the bound $2\delta - 1 - \mu_0 = 4 - 1 - \frac23$ of Proposition 3.38.3.

For $e_0$ the values are $1$, $\frac32$, $\frac75$ and $1$, and the initial part is $(Z^3 + x_0^3 y_1 y_2^3)^2$. It is a $6$-th power of a linear form in $Z$ only if $y_1 y_2^3$ is a cube, which it is not. So $\mu_0(\xi') = 1$. For $e_2$ the values are $1$, $1$, $1$ and $\frac23$, the last one from the term $x_0^{21} (\lambda + y_1)^7 y_2^4$ of $b_6$. Since $\frac23$ is not an integer, $\mu_2(\xi') = \frac23$. So
$$\omega(\xi') = \frac73 - 1 - \frac23 = \frac23 = \frac5{12} + \frac14 = \omega(\xi) + \mu_1.$$
Both Proposition 3.38.3 and Theorem 3.38.4 hold with equality, at a rise that needs a new preparation. So Corollary 3.38.5 (3) cannot be improved in general. This is the rise $\frac5{12} \to \frac23$ at depth 6 in the table of rises of research note 102. The same germ has a second rise at depth 10, $\frac5{12} \to \frac12$, with $\delta(\xi') = \frac{13}6$, and there the gap is $\frac16$. Over $\mathbb F_3$ the computation of research note 106a finds the first rise for $\lambda = 1$ and $\lambda = 2$ [C].

**Example 3.38.9 (the $\omega$-constant condition is needed).** Let $p = 3$, $E = \emptyset$, and
$$f = z^6 + 2(x_0 x_1 x_2^6 + x_0 x_2^7)\, z^5 + (x_0^3 x_1^6 x_2^9 + x_0^5 x_1^2 x_2^3)\, z^4 + 2x_0^5 x_1^3 x_2^4\, z^3 + x_0^{10} x_1^6 x_2^8.$$
By (38.1), $a_1^{(z + h)} = a_1 - 2p\, h = a_1$, so $a_1$ does not depend on the coordinate (this is Theorem 4.1.3 of Volume 7). The orders of $a_1, a_2, a_3, a_6$ are $8, 10, 12, 24$, so $\delta = 4$, from $a_3$ and $a_6$. The initial part is $(z^3 + x_0^5 x_1^3 x_2^4)^2$, and $x_0^5 x_1^3 x_2^4$ is not a cube, so the vertex is not solvable. In the same way $\mu_0 = 1$ (from $a_1$, so it cannot change), $\mu_1 = 0$ (from $a_1$), $\mu_2 = \frac43$, $\delta_{01} = 1$ (from $a_1$), $\delta_{02} = 3$ (not solvable for the same reason) and $\delta_{12} = \frac73$, and $z$ is simultaneously prepared. The curve $V(z, x_0, x_1)$ is permissible, since $\delta_{01} = 1$, but it is not $\omega$-constant: $\omega(\eta_{01}) = 1 \ne 4 = \omega$. Since $\mu_0 = 1$, the rule takes a divisorial step here, so the example does not contradict Theorem 3.38.4.

Blow up the curve anyway, and take the origin of the chart of $x_1$, so $j = 1$, $K = \emptyset$, $\nu = 0$ and $E' = \{1\}$. A monomial $x^\alpha$ of $a_i$ becomes $x^{(\alpha_0, \alpha_0 + \alpha_1 - i, \alpha_2)}$ in the new coordinates, so
$$b_1 = 2(x_0 x_1 x_2^6 + x_0 x_2^7), \quad b_2 = x_0^3 x_1^7 x_2^9 + x_0^5 x_1^5 x_2^3, \quad b_3 = 2x_0^5 x_1^5 x_2^4, \quad b_6 = x_0^{10} x_1^{10} x_2^8.$$
The $(1,1,1)$ values are $8$, $\frac{13}2$, $\frac{14}3$ and $\frac{14}3$, and $\frac{14}3$ is not an integer, so $\delta(\xi') = \frac{14}3$. The term $x_0 x_2^7$ of $b_1$ gives $\mu_1(\xi') = 0$, and $b_1$ does not change under a translation. So $\omega(\xi') = \frac{14}3 > 4 = \omega(\xi)$, with $K \cap E = \emptyset$. So Theorem 3.38.4 is false for an arbitrary permissible curve. For such a curve the proof of Theorem 3.38.4 gives the bound with the extra term $\delta - \mu_m - \delta_S \ge 0$, and here this bound is $4 + (4 - \frac43 - 1) = \frac{17}3 \ge \frac{14}3$. The extra term cannot be dropped.

### Points that are not rational

**Remark 3.38.10 (points that are not rational, a sketch).** Theorem 3.38.4 is proved for $k$-rational points $\xi'$. This remark is a sketch of the extension to all closed points, and it is not a full proof. Let $\xi'$ be a closed point of multiplicity $2p$ over the center with residue field $k'$. Then $k'$ is a finite extension of $k$, and it is separable since $k$ is perfect. Base change by $k'$ gives $R \otimes_k k' = k'[[x]]$, and the blowup commutes with this flat base change. Over $k'$ the point $\xi'$ splits into conjugate $k'$-rational points $\xi''$, and the base change is étale at them, so $\widehat{\mathcal O}_{\xi''} \cong \widehat{\mathcal O}_{\xi'}$, where the right side is a $k'$-algebra by a coefficient field as in Step 3 of the proof of Theorem 4.4.13 of Volume 7. Two facts are needed. First, the invariants at $\xi$ do not change under $k \to k'$. A vertex whose initial form has coefficients in $k$ is solvable over $k'$ if and only if it is solvable over $k$, since $C^p$ with coefficients in $k$ forces the coefficients of $C$ to lie in $k$, as $k$ is perfect. So the same translations prepare $z$ over $k$ and over $k'$, and the rule takes the same center, since it depends only on the values and the supports. Second, the invariants at $\xi'$ over $k$ are those at $\xi''$ over $k'$, by the isomorphism of the completed local rings, which keeps the exceptional divisor and the strict transforms of the components of $E$. Given the two facts, Theorem 3.38.4 at $\xi''$ over $k'$ gives it at $\xi'$, with $K$ the set of the indices $l$ with $\lambda_l \ne 0$ in $k'$. The two facts are not written out here in full, and they are item 2 of the open list.

### What the computer shows

**Proposition 3.38.11 (checks by computation).** The following are exact computations over $\mathbb F_3$ or $\mathbb F_5$, with the code of research notes 106 and 106a [C].

1. The code walks the graph of Rule 61.9' breadth first, with all tie-breaks, all charts, all rational $\lambda$ and all shifts $\nu$ that keep the multiplicity $2p$. On each edge it checks the bound of Theorem 3.38.4, the three bounds of Proposition 3.38.3, the identity $\delta_S = \delta - \mu_m$ for each $\omega$-constant curve, and $K \cap E \ne \emptyset$ at each rise. There is no violation:

| germs | edges | rises | gaps of the rises | violations |
|---|---|---|---|---|
| Theorems 4.4.7 and 4.4.8, $p = 3$ | 9218 | 8 | $\frac13$: 4, $\frac5{12}$: 4 | 0 |
| Theorems 4.4.7 and 4.4.8, $p = 5$ | 22148 | 16 | $\frac35$: 8, $\frac{19}{30}$: 8 | 0 |
| seed 981, germs 18 to 19, all $E$ | 8784 | 32 | $0$: 16, $\frac16$: 16 | 0 |
| seed 982, germ 119, all $E$ | 1328 | 8 | $\frac16$: 8 | 0 |
| seed 982, 371 germs | 67096 | 4 | | 0 |

In the first run the bound $\delta(\xi') = 2\delta - 1 - \mu_j$ of Proposition 3.38.3 holds with equality on 560 of the 9218 edges. In the third run the 16 rises with gap $0$ are the rise of Example 3.38.8, for two values of $\lambda$ and eight starting boundaries. The searches over the 1200 germs of research note 98 found no rise with $K \cap E = \emptyset$, but each of their files has 6 to 13 incomplete runs.

2. A second program does not use the rule. At each node it takes every permissible coordinate center: the point, each curve $V(z, x_S)$ with $\delta_S \ge 1$, and each surface $V(z, x_k)$ with $\mu_k \ge 1$. It takes every chart, every rational $\lambda$ and every $\nu$ that keeps the multiplicity $2p$, and it walks breadth first to a depth $D$. The random germs have factors $(x_k - \lambda x_j)^m$ in the coefficients, to provoke cancellation at the new point. On each edge it checks the bounds of Proposition 3.38.3 and Theorem 3.38.4 for the point and the surfaces, and for the curves the bound of Proposition 3.38.3, the inequality $\delta - \mu_m - \delta_S \ge 0$, the bound of Theorem 3.38.4 plus $\delta - \mu_m - \delta_S$, and the identity $\delta_S = \delta - \mu_m$ on the $\omega$-constant curves. There is no violation:

| $p$ | seed | germs | depth | point edges | curve edges | surface edges | point rises | sharp point rises | curve rises with $K \cap E = \emptyset$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 11 | 40 | 3 | 67704 | 47640 | 5376 | 296 | 20 | 1044 |
| 3 | 12 | 40 | 3 | 68067 | 47404 | 5530 | 608 | 12 | 820 |
| 5 | 21 | 4 | 2 | 4112 | 1824 | 136 | 8 | 0 | 72 |
| 3 | 31 | 30 | 2 | 28132 | 20472 | 2296 | 128 | 8 | 416 |
| 3 | 41 | 60 | 3 | 131720 | 96288 | 12356 | 2060 | 56 | 1582 |

In total there are 539057 edges, with 3100 point rises, 96 of them with equality in Theorem 3.38.4, and no violation. Each point rise has $K \cap E \ne \emptyset$, at every node and not only where the rule takes the point. No surface step gives a rise. About 113900 of the about 213600 curve edges are on $\omega$-constant curves, and the identity $\delta_S = \delta - \mu_m$ holds on all of them. All 3934 curve rises with $K \cap E = \emptyset$ are on curves that are not $\omega$-constant, as in Example 3.38.9.

Lean: none yet

The code computes $\delta$ and $\mu$ by a preparation over the seven weights. So the computed numbers are values at one coordinate, and they are the suprema only when the preparation is complete. The computed values are lower bounds. A low value of $\mu_k(\xi')$ makes the computed $\omega(\xi')$ too high, and a low value of $\delta(\xi)$ makes the computed bound too low, so a failure of the preparation could create a false violation as well as hide a real one. A failure at $\xi$ can also change the center that the code takes. No violation was found. So the computations are a check of the proofs and not a replacement for them.

### Why the conjecture does not follow

**Remark 3.38.12 (the number of rises).** Theorem 3.38.4 does not bound the number of rises, and Conjecture 3.34.12, the bound $1$, is false (Theorem 3.44.6). Each rise leaves a component $D$ of $E$ with $\mu_D > 0$, and the rise is at most the sum of these $\mu_D$. A divisor that leaves the boundary never comes back. Indeed, if $\xi'$ is not on the strict transform $D'$ of $D$, then $D'$ is closed and misses a neighbourhood of $\xi'$, and all points over $\xi'$ map into this neighbourhood, so they are not on the later strict transforms of $D'$. But each step adds its exceptional divisor to the boundary, so there is always a new component that a later step can leave. The index can also come back: the exceptional divisor of a later blowup in the chart of $x_k$ is again called $V(x_k)$, so the set $K \cap E$ of a later step can contain the same index with a new divisor. So the theorem bounds the size of each rise, but not the number of rises. To bound the number, one needs that the component that a second rise must leave has a small $\mu$, or a quantity that pays for the growth of $E$. A natural candidate is $\omega$ plus the part of $\sum_{k \in E} \mu_k$ that a later step can still lose, but there is no proof that it does not go up. The branch of Theorem 3.44.6 shows the index coming back. Its first rise leaves the component $V(x_2)$ of the boundary at the first point. Its second rise leaves the exceptional divisor of the blowup of $N_1$, which is again called $V(y_2)$ (Remark 3.44.13).

### What is open

1. The question of Remark 3.30.21: a bound on the number of rises along a branch. Conjecture 3.34.12 proposed the bound $1$, and it is false (Theorem 3.44.6). By Remark 3.38.12 this needs a quantity for the exceptional divisors that the steps add to $E$.
2. Points that are not rational. A full proof of the two facts of Remark 3.38.10. The searches of research notes 98, 102, 106 and 106a use only rational points over $\mathbb F_p$. Proposition 3.61.10 proves the two facts, and Corollary 3.61.11 extends the one-step results to all closed points.
3. The runs on which $\omega$ is constant. Theorem 3.38.4 gives no information on their length, so the second half of Theorem 4.5.21 of Volume 7 is still known only in the toric model, and items 2 and 3 of the open list of Volume 7, Section 4.4, stay open.
4. The cases of equality. Example 3.38.8 is a point blowup with $j \in E$. Whether the bound of Theorem 3.38.4 is reached at a rise after the blowup of an $\omega$-constant curve, or at a point blowup with $j \notin E$, was not checked.
5. The same checks for $p \ge 7$.

### Exercises

1. Show that $\varphi_c$ is superadditive, homogeneous and monotone on $\mathbb R_{\ge 0}^3$. Find $f$ and $c$ with $\varphi_c(e_0) + \varphi_c(e_1) < \varphi_c(e_0 + e_1)$.
2. In Example 3.38.8, write $a_3$ in the coordinates $\tilde x_1 = x_1 - \lambda x_0$ of the reduction, and check that $H = x_0 C = \rho x_0 x_2$ is $x^{\alpha/3}$ for a monomial $x^\alpha$ of $a_3$, as Lemma 3.38.2 (1) says.
3. Check the gaps $\frac{p-2}p$ and $\frac{p^2 - p - 1}{p(p+1)}$ of Example 3.38.7 from the values of Theorems 4.4.7 and 4.4.8 of Volume 7. For which $p$ is the gap of Theorem 4.4.8 smaller than the gap of Theorem 4.4.7?
4. In Example 3.38.9, take the origin of the chart of $x_0$ instead. Show that $\delta(\xi') = 4$ and $\mu_0(\xi') = 0$, so $\omega(\xi') = 4$. Compare with the bound $\omega - \mu_0 = 3$ of Theorem 3.38.4 and with the bound plus $\delta - \mu_2 - \delta_{01}$.
5. In Example 3.38.9, show that $\delta_{01} \ne \delta - \mu_2$. Which step of the proof of Theorem 3.38.4 fails?
6. Let $E = \{e\}$. Use Corollary 3.38.5 to show that no rise occurs in the chart of $x_e$, and that a rise after the blowup of the point needs $\mu_e > \mu_j$ when $j \ne e$.

### Status

The results are new in research note 106, which works on the task U5 of research note 104 (tamnd/singularity#351). Before this section was written, research note 106a checked Lemmas 106.1 and 106.2, Proposition 106.3, Theorem 106.4 and Corollary 106.5 line by line, for the point, the $\omega$-constant curve, the divisorial step and the shift $\nu$, and found them correct. It reran the checks of the note and ran an independent stress test (Proposition 3.38.11). This section applies its twelve fixes. (1) The section of computations of note 106 was empty. Proposition 3.38.11 gives the computed results, from the referee reruns and the stress test. (2) Note 106 said that the bound is never reached by a rise. It is reached (Example 3.38.8), and Proposition 3.38.3 and Corollary 3.38.5 (3) are sharp. (3) Provenance: an old copy of the code on the server checked a weaker bound, without the term $-[j \notin E]\, \mu_j$, and two output files came from it, and two other files were empty. Proposition 3.38.11 cites only files made with the current code and the referee reruns. The counter of the edges on which the bound of Theorem 3.38.4 holds with equality counts all such edges, not only rises, and it is not cited as a count of sharp rises. (4) The title and the slogan are made precise after Corollary 3.38.5. (5) Corollary 3.38.5 (2) gives only the first half of Theorem 4.5.21 of Volume 7, and Corollary 3.38.5 (4) is stated for one step. (6) The signs: formula (38.1) has $(-h)$, and $c_0 = z - \nu x_j$. No value changes. (7) The sentence on a failure of the preparation is corrected after Proposition 3.38.11: such a failure could also create a false violation. (8) The sentence after Lemma 3.38.2 says only that each $(1,1,1)$ translation lifts, which is all that the proofs need. (9) Remark 3.38.10 gives the extension to all closed points as a sketch. (10) Remark 3.38.12 says that the index of a component can come back as a new exceptional divisor. (11) The setting says that the centers are $V(z, x_S)$ with $z$ simultaneously prepared, and Example 3.38.9 shows that the $\omega$-constant condition is needed. (12) The cross references: "Theorem 66.3" and "Theorem 65.1" of the notes are Theorems 4.4.8 and 4.4.7 of Volume 7, and Lemma 3.34.5 is the case of equality in Remark 3.38.6. The checks of the first and the third row of the first table of Proposition 3.38.11 were run again for this section and gave the same counts. The hand computations of Examples 3.38.8 and 3.38.9 were checked again for this section. Section 3.34 is changed to cite this section. Section 3.44 shows that Conjecture 3.34.12 is false (Theorem 3.44.6), and the introduction, Remark 3.38.12 and the open list are changed to cite it. The map has nodes for Theorems 4.4.7, 4.4.8 and 4.4.13, Conjecture 4.4.6 and Theorem 4.5.21 of Volume 7, which this section uses, and no nodes yet for its new statements. None of the statements has a Lean proof. An outside expert has not yet read the result.

### Notes and references

The results are in research notes 106 and 106a, which continue Section 3.34, Volume 7, Sections 4.4 and 4.5, and research notes 61, 86, 98, 102 and 104. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the solvable vertices are those that the preparation removes.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

The lifting lemma and the superadditivity argument are elementary. Research note 106 does not know a source for them.
