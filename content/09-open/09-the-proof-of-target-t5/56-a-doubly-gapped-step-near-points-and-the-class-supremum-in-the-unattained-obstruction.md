---
title: "A doubly gapped step, near points and the class supremum in the unattained obstruction"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A doubly gapped step, near points and the class supremum in the unattained obstruction

Section 9.54 proved the gap lemma at the threshold $s_g$. Let $(z, w)$ generate $N_2$, and let $(E_w, N_2, z)$ be a frame. If $D_{E_z}(g) > s_g$, then $w$ is a partner or $D_{E_w}(g) > s_g$ (Theorem 9.54.1). For two frames and no standard partner, the two frame suprema exceed $s_g$ together or not at all (Corollary 9.54.2). Under (Ind) the second case does not occur. Section 9.54 left open whether it occurs for a generating pair that is not independent. Section 9.45 left open a related question: whether a gap $0 < D_{N_1}(g) - s_g \le \Delta$ below the loss $\Delta$ of Theorem 9.45.14 still forces a partner.

The first part of this section answers both questions with one example. We take the defect step $g = t_1 + \kappa_0t_2^p$ of Theorem 9.28.23 and the generating pair $(t_1, t_1 + t_2)$ of Example 9.28.40. Both frames of this pair exist (Lemma 9.56.1). Both frame suprema are $\nu(\kappa_0) + p/2$, which is larger than $s_g = -p$, and neither member of the pair is a partner (Theorem 9.56.2). So the doubly gapped case occurs, and the hypothesis (Ind) in Theorem 9.40.3, parts 5 and 6, cannot be dropped (Corollary 9.56.3). The step still has a partner: the independent complement $t_2$ of $t_1$.

The second part studies a class with a representative $a_0 + a_1W + uW^p$ in the unattained obstruction of Definition 9.35.1. Its frame supremum is $\chi$ (Theorem 9.32.19, part 2). We compute its class supremum. We call $b$ in the base a near point if the class of the constant term $a_0 + a_1b + ub^p$ reaches the value $p(\delta + \nu(W - b))$. Every $E$-point of Lemma 9.45.2 is a near point. At a near point the class supremum is exactly $p(\delta + \nu(W - b))$, and this is smaller than $\chi$ (Theorem 9.56.10). Without a near point, either the class supremum is still smaller than $\chi$, or it equals $\chi$ and the constant terms form a family of defect classes that cancel the rest at every level (Theorem 9.56.11).

The third and fourth parts apply this. In the configuration of Proposition 9.45.13 the class supremum equals $\chi$. So no near point exists there, and the twisted pairs of Proposition 9.45.13 do not occur (Corollary 9.56.12). This answers open item 2 of Section 9.45. Corollary 9.45.9 extends from $E'$-points to near points (Corollary 9.56.17). At a step in (D-aa) and over a base with an independent standard complement, only the case without a near point and without a gap is left (Proposition 9.56.19).

The section does not decide (D-aa) or (D-33) at $0$. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.43, 9.45 and 9.54. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, and the value group $\Gamma$ of $K_0$ is free of rank $m$. We put $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$, $N_2 = h(k(x, t_1, t_2))$, and $E_z = h(k(x, z))$ for $z \in N_2$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. For a field $L$ and $a \in L$ the *class supremum* $s([a]_L) \in \mathbb{R} \cup \{\infty\}$ is the supremum of the values of the elements of $[a]_L$. For a defect step $\wp(\theta) = g$ over $N_2$ we write $s_g = s([g]_{N_2})$. Frames, weights and frame suprema are those of Definition 9.32.1. For a henselian field $E \subseteq N_2$ and $g \in N_2$ the number $D_E(g) = \sup_{e \in [g]_{N_2}}\operatorname{dist}(e, E)$ is read by the formula of Definition 9.32.1, part 3, also when no frame over $E$ is known, as in the Setting of Section 9.54. It depends only on $E$ and the class. Since $0 \in E$, $D_E(g) \ge s_g$.

The hypotheses (Imm), (Ind) and (SHI) and the configurations (D-aa) and (D-33) are those of the Setting of Section 9.54. Partners, complements and independent complements are those of the Setting of Section 9.43. If (Imm) holds and $(E_z, N_2, W)$ is a frame, then $z$ is a partner if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_z$ (Lemma 9.43.1). Being a partner depends only on the step and on $z$, not on a choice of generators of $N_2$.

Representatives in the unattained obstruction. Let $(E, N, W)$ be a frame with $\lambda = \operatorname{dist}(W, E)$. A representative of degree $p$ form of a class $[g]_N$ is an element $a_0 + a_1W + uW^p$ of the class with $a_0, a_1, u \in E$. Its numbers are those of Definition 9.35.1, part 1:
$$\vartheta = u^{1/p}, \qquad \delta = \operatorname{dist}(\vartheta, E), \qquad \chi = p(\delta + \lambda), \qquad \psi = \vartheta + a_1, \qquad \xi = \nu(\psi) + \lambda.$$
The representative is in the *unattained obstruction* if $\delta$ is finite and not attained in $E$, $\chi < 0$ and $\xi \ge \chi$ (Definition 9.35.1, part 2). Then $D_E(g) = \chi$, and it is not attained (Theorem 9.32.19, part 2).

Frames over $k(y)$. As before Corollary 9.45.9, a frame over $k(y)$ is a triple $(E', L, W)$ with $E'$ henselian, $h(k(y)) \subseteq E' \subseteq L$, $L$ henselian and immediate over $E'$, and $W$ a t-coordinate of $L$ over $E'$. Here $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$ and $n_0$ prime to $p$. The clause (t) of (LD) is that of Remark 9.43.19.

We use two elementary facts often.

- (F1) This is Lemma 9.38.1, part 1. If $L/B$ is immediate and $e \in L \setminus B$, then $\operatorname{dist}(e, B)$ is not attained, and $\nu(e) < \operatorname{dist}(e, B)$. In a frame $(E, N, W)$ this gives $\nu(W - b) < \lambda$ for every $b \in E$.
- (F2) The value group test. Let $B$ be a field with the value group $\Gamma$, and let $\gamma \in \mathbb{R} \setminus \Gamma$. If $\nu(\vartheta) = \gamma$, then $\nu(\vartheta - b) = \min(\gamma, \nu(b)) \le \gamma$ for every $b \in B$, because $\nu(b) \in \Gamma \cup \{\infty\}$ differs from $\gamma$. So $\operatorname{dist}(\vartheta, B) = \gamma$, and it is attained at $b = 0$.

### Part A. A doubly gapped step

The data. We take the data of Theorem 9.28.23. So $p$ is any prime, $k$ is any algebraically closed field of characteristic $p$, $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. The element $t_1 = \wp(x_1^{-2}s)$ is that of Proposition 4.4.5, with $\lambda_1 = -p$. The element $t_2 = t_\kappa$ is that of Lemma 9.28.22, part 2, with $\lambda_2 = 1/2$ and $\zeta_1 = 0$. So $t_2$ has the properties (E) over $N_1$: it is a t-element over $N_1$ with $\operatorname{dist}(t_2, N_1) = 1/2$, $\nu(t_2) = 0$, and the partial sums $q_r$ of $t_2$ (written $a_r$ in Lemma 9.28.22) lie in $K_0$ with $\nu(t_2 - q_r) = \zeta_{r + 1}$. We put $\kappa_0 = x_1^{1 - p}$ if $p$ is odd and $\kappa_0 = x_1x_2^{-2}$ if $p = 2$, and
$$g = t_1 + \kappa_0t_2^p, \qquad \beta = \nu(\kappa_0), \qquad \mu_0 = \beta + \frac p2.$$
So $\beta = 1 - p$ for odd $p$ and $\beta = 1 - 2\sqrt2$ for $p = 2$. The number $\mu_0$ is the number $\mu^*$ of Theorem 9.28.23, part 3. We put $t'_2 = t_1 + t_2$ and $B'_2 = h(k(x, t'_2))$, as in Example 9.45.16. The fields $k(x, t_1, t_2)$, $k(x, t_1, t'_2)$ and $k(x, t_2, t'_2)$ are equal. So the pairs $(t_1, t_2)$, $(t_1, t'_2)$ and $(t_2, t'_2)$ all generate $N_2$.

The elements $t_1$ and $t_2$ lie in $H = k((x^\Gamma))$, which has the value group $\Gamma$ and the residue field $k$. So $k(x, t_1, t_2)$ has the value group $\Gamma$ and the residue field $k$, and so do its henselization $N_2$ and every field between $K_0$ and $N_2$. In particular $N_2/K_0$ is immediate, which is (Imm). Every henselian field $E$ with $h(K_0) \subseteq E \subseteq N_2$ is a possible base of a frame.

Two facts on $\Gamma$. Since $\sqrt2$ is irrational, $a + b\sqrt2 \in p\Gamma$ with $a, b \in \mathbb{Z}$ holds if and only if $p$ divides $a$ and $b$. So $\beta \notin p\Gamma$: for odd $p$, $p$ does not divide $1 - p$, and for $p = 2$ the coefficient $1$ of $\beta$ is odd. Hence $\beta/p \notin \Gamma$. Also $\mu_0 < 0$: for odd $p$, $\mu_0 = 1 - p/2 < 0$, and for $p = 2$, $\mu_0 = 2 - 2\sqrt2 < 0$.

Example 9.45.16 shows that the loss of Theorem 9.45.14, part 2, for the pair $(t_1, t'_2)$ is at least $p$, but it did not check the frame that the theorem needs. The next lemma checks it and computes the loss exactly.

**Lemma 9.56.1 (the frames of the pair $(t_1, t'_2)$).** In the data above:

1. The pair $(t_2, t'_2)$ is independent over $h(K_0)$.
2. The elements $t_2$ and $t_1$ are t-elements over $B'_2$, with $\operatorname{dist}(t_2, B'_2) = \operatorname{dist}(t_1, B'_2) = 1/2$.
3. The triples $(B'_2, N_2, t_2)$, $(B'_2, N_2, t_1)$, $(N_1, N_2, t_2)$ and $(N_1, N_2, t'_2)$ are frames, all with $\lambda = 1/2$.
4. For the pair $(z, w) = (t_1, t'_2)$ of Theorem 9.45.14, part 2, the loss is $\Delta_{t_1} = \operatorname{dist}(t_1, B'_2) - \operatorname{dist}(t_1, h(K_0)) = p + 1/2$. For $(z, w) = (t'_2, t_1)$ the loss is $\Delta_{t'_2} = \operatorname{dist}(t'_2, N_1) - \operatorname{dist}(t'_2, h(K_0)) = p + 1/2$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* (1) We check Definition 9.28.38 for $(s_1, s_2) = (t_2, t'_2)$ over $A = h(K_0)$. By Theorem 9.28.41, part 1, with $n_0 = 1$, the pair $(t_1, t_2)$ is independent over $h(K_0)$. By Lemma 9.28.39, part 1, $t_2$ is a t-element over $h(K_0)$, and $\operatorname{dist}(t_2, h(K_0)) = \operatorname{dist}(t_2, N_1) = 1/2$. This is the first condition. By Lemma 3.52.1, part 1, $h(h(K_0)(t_2)) = B_2$. Theorem 9.28.41, part 1, also shows that $t_1$ is a t-element over $B_2$ with $\operatorname{dist}(t_1, B_2) = -p$. By Lemma 9.26.7, part 2, with $b = 1$ and $c = t_2 \in B_2$, the element $t'_2 = t_1 + t_2$ is a t-element over $B_2$ with $\operatorname{dist}(t'_2, B_2) = -p$. This is the second condition. Example 9.28.40 gives $\operatorname{dist}(t'_2, h(K_0)) = -p$. So $\operatorname{dist}(t'_2, h(K_0)) = \operatorname{dist}(t'_2, B_2)$, which is the condition (H).

(2) By part 1 and Lemma 9.28.39, part 2, $t_2$ is a t-element over $h(h(K_0)(t'_2)) = B'_2$ with $\operatorname{dist}(t_2, B'_2) = \operatorname{dist}(t_2, h(K_0)) = 1/2$. Now $t_1 = -t_2 + t'_2$ with $t'_2 \in B'_2$. By Lemma 9.26.7, part 2, with $b = -1$ and $c = t'_2$, the element $t_1$ is a t-element over $B'_2$ with the distance $\nu(-1) + 1/2 = 1/2$. Directly: $t_1 - b' = -(t_2 - (t'_2 - b'))$ for $b' \in B'_2$, and $b' \mapsto t'_2 - b'$ is a bijection of $B'_2$, so $\operatorname{dist}(t_1, B'_2) = \operatorname{dist}(t_2, B'_2)$.

(3) The fields $B'_2$ and $N_1$ are henselian, contain $h(K_0)$, and have the value group $\Gamma$ and the residue field $k$. The field $N_2$ is henselian and immediate over both, by the paragraph on the value group above. By Lemma 3.52.1, part 1, $N_2 = B'_2(t_2)^h = B'_2(t_1)^h = N_1(t_2)^h = N_1(t'_2)^h$, since each of these henselizations is a henselian subfield of $N_2$ that contains $k(x, t_1, t_2)$. By part 2, $t_2$ and $t_1$ are t-coordinates of $N_2$ over $B'_2$, with the distance $1/2$. By the properties (E), $t_2$ is a t-element over $N_1$ with the distance $1/2$. By Lemma 9.26.7, part 2, with $b = 1$ and $c = t_1 \in N_1$, so is $t'_2$; Example 9.28.40 states the same. So the four triples are frames (Definition 9.32.1, part 1), all with $\lambda = 1/2$.

(4) By Example 9.28.40, $\operatorname{dist}(t_1, h(K_0)) = -p$ and $\operatorname{dist}(t'_2, h(K_0)) = -p$. By part 2, $\operatorname{dist}(t_1, B'_2) = 1/2$, and by part 3, $\operatorname{dist}(t'_2, N_1) = 1/2$. So both losses are $1/2 + p$. $\square$

The independent pair $(t_2, t'_2)$ makes the distances over $B'_2$ easy. The element $t_1$ is far from $h(K_0)$, but over $B'_2$ it is as close to the base as $t_2$ is, because the base contains $t_1 + t_2$.

**Theorem 9.56.2 (a doubly gapped step).** In the data above:

1. $\wp(\theta) = g$ is a defect step over $N_2$, and $s_g = -p$. It is not attained.
2. $D_{N_1}(g) = \mu_0$, and it is attained by $g$. The class $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $N_1$, and $t_1$ is not a partner.
3. $D_{B'_2}(g) = \mu_0$, and it is attained by $g$. The class $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B'_2$, and $t'_2$ is not a partner.
4. $t_2$ is a partner.
5. The gap at each of the two bases is $D - s_g = \mu_0 + p = \beta + 3p/2$, and
$$0 < \beta + \frac{3p}2 < p + \frac12 = \Delta_{t_1} = \Delta_{t'_2}.$$
For odd $p$ the gap is $1 + p/2$. For $p = 2$ it is $4 - 2\sqrt2$, which is about $1.17$, against $\Delta = 5/2$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* (1) Theorem 9.28.23, part 1, gives the defect step. Proposition 9.28.16 applies with $P = \kappa_0S^p \in N_1[S]$. Indeed $t_2$ is a t-element over $N_1$, and $\nu(P(t_2)) = \beta + p\nu(t_2) = \beta > -p = \lambda_1$, since $1 - p > -p$ and $1 - 2\sqrt2 > -2$. So $s_g = -p$. The field $N_2$ is henselian with $K_0 \subseteq N_2$, the value group $\Gamma$ and the residue field $k$. So the class of a defect step over $N_2$ is a defect class, and its supremum is not attained (Lemma 9.28.1, part 3).

(2) We work in the frame $(N_1, N_2, t_2)$, with $\lambda = 1/2$ (Lemma 9.56.1, part 3). Put $F = t_1 + \kappa_0X^p \in N_1[X]$, so that $F(t_2) = g$. The numbers of Definition 9.36.8 are these. The Hasse derivatives of $X^p$ of the orders $1$ to $p - 1$ vanish. So $F^{[1]} = 0$, $F^{[p]} = \kappa_0$, $\vartheta = \kappa_0^{1/p}$ and $\nu(\vartheta) = \beta/p$. Since $\beta/p \notin \Gamma$, (F2) gives $\delta = \operatorname{dist}(\vartheta, N_1) = \beta/p$, attained at $b_0 = 0$. So $\chi = p(\delta + \lambda) = \beta + p/2 = \mu_0 < 0$. Then $F_0 = F_{b_0} = F$, and $w_1(F_0) = \infty$ because $F^{[1]} = 0$. The weights $w_i(F)$ with $i \ge 2$ and $i \ne p$ are $\infty$, so $\rho = \infty$. So the region (A4) holds with $\chi < 0$:
$$\chi \le w_1(F_0), \qquad \chi \le \rho, \qquad \chi < 0.$$
Theorem 9.40.8, part 1, gives $D_{N_1}(g) = \chi = \mu_0$, attained by $F_0(t_2) = g$. Part 2 of that theorem shows that $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $N_1$. Since $N_1 = E_{t_1}$ and (Imm) holds, Lemma 9.43.1 in the frame $(N_1, N_2, t_2)$ shows that $t_1$ is not a partner. The value $\mu_0$ is also the number $\mu^*$ of Theorem 9.28.23, part 3.

(3) We work in the frame $(B'_2, N_2, t_2)$, with $\lambda = 1/2$ (Lemma 9.56.1, part 3). Put $F' = t'_2 - X + \kappa_0X^p \in B'_2[X]$. Then
$$F'(t_2) = t_1 + t_2 - t_2 + \kappa_0t_2^p = g.$$
Here $F'^{[1]} = -1$ and $F'^{[p]} = \kappa_0$, so $\vartheta$ is as in part 2. The field $B'_2$ has the value group $\Gamma$, so (F2) gives $\delta = \operatorname{dist}(\vartheta, B'_2) = \beta/p$, attained at $b_0 = 0$, and $\chi = \mu_0 < 0$. Then $F'_0 = F'$, $w_1(F'_0) = \nu(-1) + 1/2 = 1/2 > \mu_0$, and $\rho = \infty$. So the region (A4) holds with $\chi < 0$. Theorem 9.40.8, parts 1 and 2, gives $D_{B'_2}(g) = \mu_0$, attained by $g$, and no t-coordinate of $N_2$ over $B'_2$ in the class. Since $B'_2 = E_{t'_2}$, Lemma 9.43.1 in the frame $(B'_2, N_2, t_2)$ shows that $t'_2$ is not a partner.

(4) By Theorem 9.28.23, part 4, $N_2(\theta) = h(k(x, \theta, t_2))$. This is the definition of a partner, with $\theta' = \theta$.

(5) By parts 1 to 3, each gap is $\mu_0 - (-p) = \beta + 3p/2$. For odd $p$ this is $1 - p + 3p/2 = 1 + p/2$. It is positive, and $1 + p/2 < p + 1/2$ because $p > 1$. For $p = 2$ it is $1 - 2\sqrt2 + 3 = 4 - 2\sqrt2$, which lies between $0$ and $5/2$. By Lemma 9.56.1, part 4, $\Delta_{t_1} = \Delta_{t'_2} = p + 1/2$. $\square$

In part 2 the number $\xi = \nu(\vartheta + 0) + \lambda = \beta/p + 1/2 = \chi/p$ is larger than $\chi$, because $\chi < 0$. So the representative $F$ is in the attained obstruction of Definition 9.35.1, part 2, as Theorem 9.40.8, part 3, says. A computation by the coset rule of Proposition 9.32.3, part 5, agrees with the weights used in part 3. This is a cross-check of the weights, not a proof: that rule needs $\lambda \in \Gamma$, and here $\lambda = 1/2 \notin \Gamma$.

**Corollary 9.56.3 (the doubly gapped case occurs).** In the data above:

1. The data $(x, t_1, t'_2)$ are data of Target T5 (Definition 9.1.1), with the same fields $N_1$ and $N_2$. For these data the base $B_2$ of Theorem 9.45.14 is $B'_2$, and $(B'_2, N_2, t_1)$ is a frame. The gap $0 < D_{N_1}(g) - s_g \le \Delta_{t_1}$ holds, and $t'_2$ is not a partner. So a gap below the loss $\Delta$ does not force the second generator of the pair to be a partner, and open item 3 of Section 9.45 has the answer NO.
2. The second case of Corollary 9.54.2 occurs for a generating pair that is not independent. For the data $(x, t_1, t'_2)$ the frames $(B'_2, N_2, t_1)$ and $(N_1, N_2, t'_2)$ exist, neither $t_1$ nor $t'_2$ is a partner, and $D_{N_1}(g) = D_{B'_2}(g) = \mu_0 > s_g$.
3. The hypothesis (Ind) cannot be dropped in Theorem 9.40.3, parts 5 and 6, nor in the last sentence of Corollary 9.54.2. For the data $(x, t_1, t'_2)$, (Alt3) fails with $t_1$ and with $t'_2$, $s_g < 0$, and (Bal) fails.
4. Theorem 9.54.1 on this example. Let $q = q_1$ be the first partial sum of $t_2$, so that $q \in K_0$ and $\nu(t_2 - q) = \zeta_2 \in (0, 1/2)$. For $(z, w) = (t_1, t'_2)$ take $e = g$ and $b = t_1 + \kappa_0q^p \in N_1$. Then $Y = e - b = \kappa_0(t_2 - q)^p$, $\mu = -p$, and $\operatorname{dist}(Y, B'_2) = \mu_0 \le \mu + \Delta_{t_1} = 1/2$. For $(z, w) = (t'_2, t_1)$ take $e = g$ and $b = t'_2 - q + \kappa_0q^p \in B'_2$. Then $Y = -(t_2 - q) + \kappa_0(t_2 - q)^p$, $\mu = -p$, and $\operatorname{dist}(Y, N_1) = \mu_0 \le \mu + \Delta_{t'_2} = 1/2$. So both sides fall into part 3 of Theorem 9.54.1, which gives $D_{B'_2}(g) \ge \mu_0$ and $D_{N_1}(g) \ge \mu_0$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean. We use two repairs of the report: part 4 uses Theorem 9.54.1 in its handbook form, with the split on $\operatorname{dist}(Y, E_w)$, in the place of an earlier form with a split on $\mu + \Delta$; and the corollary cites Corollary 9.54.2 and its open item for the questions that it answers.

*Proof.* (1) The field $F = k(x, t_1, t'_2)$ equals $k(x, t_1, t_2)$. The field $E = K_0(t_1)$ is unchanged. The element $t'_2$ is transcendental over $E$, because $t_2$ is, and $F = E(t'_2)$ is immediate over $E$. So Definition 9.1.1 holds, and $N_1 = h(E)$ and $N_2 = h(F)$ do not change. By Lemma 9.56.1, part 3, $(B'_2, N_2, t_1)$ is a frame. By Theorem 9.56.2, parts 2 and 5, $0 < D_{N_1}(g) - s_g < \Delta_{t_1}$, and by part 3 of that theorem $t'_2$ is not a partner. In the form of Theorem 9.45.14, part 2, with $(z, w) = (t_1, t'_2)$: $D_{E_z}(g) - s_g$ lies in $(0, \Delta_z]$, and $w$ is not a partner.

(2) Corollary 9.54.2, read for the data $(x, t_1, t'_2)$, has $B'_2$ in the place of $B_2$ and $t'_2$ in the place of $t_2$. Its hypotheses hold: (Imm), the two frames (Lemma 9.56.1, part 3), and no partner among $t_1$ and $t'_2$ (Theorem 9.56.2, parts 2 and 3). Being a partner does not depend on the choice of data, since it is defined by $N_2$, $\theta$ and the element alone. By Theorem 9.56.2, parts 1 to 3, $D_{N_1}(g) = D_{B'_2}(g) = \mu_0 > -p = s_g$. So the second case holds. The pair $(t_1, t'_2)$ is not independent over $h(K_0)$: the condition (H) fails for it (Example 9.28.40).

(3) For the data $(x, t_1, t'_2)$, (Alt3) with the partner $z$ means that $z$ is a partner (Definition 9.32.1, part 4). So it fails with $t_1$ and with $t'_2$. By Theorem 9.56.2, $s_g = -p < 0$ and $\min(D_{N_1}(g), D_{B'_2}(g)) = \mu_0 \ne s_g$. So (Bal) fails, and the first claim of Theorem 9.40.3, part 5, fails too. The only hypothesis of Theorem 9.40.3 that fails for these data is the independence of the pair. The last sentence of Corollary 9.54.2 fails for the same reason, by part 2.

(4) First let $(z, w) = (t_1, t'_2)$. Then $E_z = N_1$, $E_w = B'_2$, the frame $(B'_2, N_2, t_1)$ exists, and $D_{N_1}(g) = \mu_0 > s_g$. We have $e - b = \kappa_0(t_2^p - q^p) = \kappa_0(t_2 - q)^p$, with the value $\beta + p\zeta_2 > \beta > -p = s_g$. So $e$ and $b$ are as in Theorem 9.54.1. The element $t_1$ is a coordinate of $N_1$ over $h(K_0)$ with $d_{t_1} = -p$. Put $c_0 = 0$ and $f = X + \kappa_0q^p \in h(K_0)[X]$. Then $b = f(t_1)$, the only weight of $f$ of positive index is $w_1(f) = 0 + d_{t_1} = -p$, and $M(f) = \{1\}$. So $(0, f)$ is a normalization of $[b]_{N_1}$ with $\mu = -p$, and $\mu + \Delta_{t_1} = 1/2$. Next, $Y = G(t_2)$ with $G = \kappa_0X^p - \kappa_0q^p \in B'_2[X]$. In the frame $(B'_2, N_2, t_2)$ the only weight of $G$ of positive index that is finite is $w_p(G) = \beta + p/2 = \mu_0$. So $M(G) = \{p\}$, and Proposition 9.26.6 gives $\operatorname{dist}(Y, B'_2) = \mu_0$. Since $\mu_0 < 0 < 1/2$, part 3 of Theorem 9.54.1 applies, and it gives $D_{B'_2}(g) \ge \operatorname{dist}(Y, B'_2) = \mu_0$.

Now let $(z, w) = (t'_2, t_1)$. Then $E_z = B'_2$, $E_w = N_1$, the frame $(N_1, N_2, t'_2)$ exists, and $D_{B'_2}(g) = \mu_0 > s_g$. Write $g = t'_2 - t_2 + \kappa_0t_2^p$. Then
$$Y = g - b = -(t_2 - q) + \kappa_0(t_2 - q)^p.$$
The two terms have the values $\zeta_2 > 0$ and $\beta + p\zeta_2 < 0$, so $\nu(Y) = \beta + p\zeta_2 > s_g$. The element $t'_2$ is a coordinate of $B'_2$ over $h(K_0)$ with $d_{t'_2} = -p$, and $f = X - q + \kappa_0q^p$ gives a normalization of $[b]_{B'_2}$ with $\mu = -p$. So $\mu + \Delta_{t'_2} = 1/2$. In the frame $(N_1, N_2, t'_2)$ we have $Y = H(t'_2)$ with $H = -(X - t_1 - q) + \kappa_0(X - t_1 - q)^p \in N_1[X]$. Its weights of positive index are $w_1(H) = 1/2$ and $w_p(H) = \mu_0$, and the others are $\infty$. So $M(H) = \{p\}$, and Proposition 9.26.6 gives $\operatorname{dist}(Y, N_1) = \mu_0 \le 1/2$. Part 3 of Theorem 9.54.1 gives $D_{N_1}(g) \ge \mu_0$. $\square$

Part 4 gives a second proof of the lower bounds $D_{B'_2}(g) \ge \mu_0$ and $D_{N_1}(g) \ge \mu_0$. With Theorem 9.40.8 for the upper bounds, it agrees with Theorem 9.56.2. The paragraph after Corollary 9.54.2 says that in the doubly gapped case every choice falls into part 3 on both sides, and this is what we see.

The step of Theorem 9.56.2 has a partner. It is not one of the two generators of the pair $(t_1, t'_2)$, but the element $t_2$ of another generating pair.

**Remark 9.56.4 (what a gap still forces).** Assume (Imm), let $\wp(\theta) = g$ be a defect step over $N_2$, let $z \in N_2$, and assume that $D_{E_z}(g) > s_g$. By Proposition 9.43.7, part 1, every independent complement of $z$ is a partner. So, if no independent complement of $z$ is a partner, then $z$ has no independent complement. In Theorem 9.56.2 the independent complement $t_2$ of $t_1$ is the partner, as this requires. The complement $t'_2$ of $t_1$ is not independent, and it is not a partner. So a partner can sit behind a different generating pair, and a search for a partner must range over the independent complements, not over one fixed pair.

Status: a remark of this project from the gap research notes, checked by the referee report on them. Not in Lean. We use the repair of the report: the notes stated this as a new proposition, and it is Proposition 9.43.7, part 1.

**Question 9.56.5 (a gap without an independent complement).** Is there a defect step over $N_2$, under (Imm), with $D_{E_z}(g) > s_g$ for some $z \in N_2$, such that $z$ has no independent complement and no element of $N_2$ is a partner? By Theorem 9.54.1, such a step needs $D_{E_w}(g) > s_g$ at every complement $w$ of $z$ for which $(E_w, N_2, z)$ is a frame.

Status: an open question of this project from the gap research notes, kept open by the referee report on them.

### Part B. Near points and the class supremum

In Part B we fix a frame $(E, N, W)$ with $\lambda = \operatorname{dist}(W, E)$, and a class $[g]_N$ with a representative $a_0 + a_1W + uW^p$ in the unattained obstruction, with the numbers $\vartheta$, $\delta$, $\chi$, $\psi$ and $\xi$ of the Setting. We put $s_g = s([g]_N)$. The step need not be over $N_2$. Lemmas 9.56.6 to 9.56.8 and Theorem 9.56.10 use only the properties of a frame that hold also for a frame over $k(y)$. We say where this matters.

The first lemma says that a t-coordinate keeps every element of an immediate extension away from an algebraic element whose distance is not attained.

**Lemma 9.56.6 (a t-coordinate and algebraic elements).** Let $E$ be a base of a frame, or of a frame over $k(y)$, and let $L' \supseteq E$ be henselian and immediate over $E$. Let $\alpha$ be algebraic over $E$, with $\delta_\alpha = \operatorname{dist}(\alpha, E)$ finite and not attained in $E$. If $L'$ has a t-coordinate over $E$, then $\nu(\alpha - c) < \delta_\alpha$ for every $c \in L'$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* Let $V$ be a t-coordinate of $L'$ over $E$. Then $(E, L', V)$ is a frame, or a frame over $k(y)$. Assume that some $c \in L'$ has $\nu(\alpha - c) \ge \delta_\alpha$. For $b \in E$ we have $\nu(\alpha - b) < \delta_\alpha \le \nu(\alpha - c)$, because $\delta_\alpha$ is not attained. So $\nu(c - b) = \nu(\alpha - b)$ by the strict triangle inequality, and $\operatorname{dist}(c, E) = \delta_\alpha < \infty$. By Lemma 9.32.2, part 1, $c$ is a t-element over $E$. But $\alpha$ is algebraic over $E$ and $\nu(c - \alpha) \ge \delta_\alpha = \operatorname{dist}(c, E)$. So $c$ fails the algebraic point test (Definition 9.26.2, part 3), and by Lemma 9.6.1, part 1, it is not a t-element. This is a contradiction. $\square$

For $L' = N$ the lemma is the last sentence of Lemma 9.32.18. The point is that $L'$ can be any immediate extension of $E$, for example $N(\theta)$ for a defect step $\wp(\theta) = g$ over $N$. Theorem 9.45.7, parts 2 and 3, is the case $c = \theta'/W$.

**Lemma 9.56.7 (sums of classes).** Let $N$ be a valued field of characteristic $p$, and let $a, r \in N$ with the class suprema $s_a = s([a]_N)$ and $s_r = s([r]_N)$. Then $s([a + r]_N) \ge \min(s_a, s_r)$. If $s_a < s_r$, then $s([a + r]_N) = s_a$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* Let $\gamma < \min(s_a, s_r)$. Choose $c_1, c_2 \in N$ with $\nu(a - \wp(c_1)) > \gamma$ and $\nu(r - \wp(c_2)) > \gamma$. Since $\wp$ is additive, $\nu(a + r - \wp(c_1 + c_2)) > \gamma$. This proves the first claim.

Let $s_a < s_r$, and assume that $\nu(a + r - \wp(c)) > s_a$ for some $c \in N$. Since $s_a < s_r$, there is $c_2 \in N$ with $\nu(r - \wp(c_2)) > s_a$. Then
$$a - \wp(c - c_2) = \big(a + r - \wp(c)\big) - \big(r - \wp(c_2)\big)$$
has a value larger than $s_a$. This contradicts the definition of $s_a$. So $s([a + r]_N) \le s_a$, and the first claim gives equality. $\square$

Notation. For $b \in E$ we put
$$W_b = W - b, \qquad \omega_b = \nu(W_b), \qquad a_0(b) = a_0 + a_1b + ub^p, \qquad R_b = a_1W_b + uW_b^p, \qquad \sigma_b = p(\delta + \omega_b).$$
The element $W$ is a t-element over $E$, so it is transcendental over $E$, and $W_b \ne 0$. As in the proof of Lemma 9.45.2, part 1, expanding $W = W_b + b$ gives
$$a_0 + a_1W + uW^p = a_0(b) + R_b.$$
The element $W_b$ lies in $N \setminus E$ and $\operatorname{dist}(W_b, E) = \lambda$. So (F1) gives $\omega_b < \lambda$, and $\sigma_b < \chi$. Since $\sup_b\omega_b = \operatorname{dist}(W, E) = \lambda$, we have $\sup_b\sigma_b = \chi$. The number $\sigma_b$ is the value that the constant term must reach at $b$ in the next definition.

**Lemma 9.56.8 (the class of the twisted part).** For every $b \in E$ and every $c \in N$, $\nu(R_b - \wp(c)) < \sigma_b$. The class supremum of $[R_b]_N$ is $\sigma_b = p(\delta + \omega_b)$, and it is not attained.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* In $\tilde\Omega$ we have $\wp(\vartheta W_b) = uW_b^p - \vartheta W_b$, so $R_b - \wp(\vartheta W_b) = (a_1 + \vartheta)W_b = \psi W_b$. Since $\wp$ is additive, for $c \in N$
$$R_b - \wp(c) = \wp(\vartheta W_b - c) + \psi W_b.$$
First term. We have $\nu(\vartheta W_b - c) = \omega_b + \nu(\vartheta - c/W_b)$, and $c/W_b \in N$. Since $\delta$ is not attained, Lemma 9.32.18 gives $\nu(\vartheta - c/W_b) < \delta$. So $\nu(\vartheta W_b - c) < \delta + \omega_b < \delta + \lambda = \chi/p < 0$. For an element $y$ of negative value, $\nu(\wp(y)) = \nu(y^p) = p\nu(y)$. Hence $\nu(\wp(\vartheta W_b - c)) = p\nu(\vartheta W_b - c) < \sigma_b$.

Second term. Since $\xi \ge \chi$, we have $\nu(\psi) = \xi - \lambda \ge \chi - \lambda = p\delta + (p - 1)\lambda$. So
$$\nu(\psi W_b) \ge p\delta + (p - 1)\lambda + \omega_b > p\delta + p\omega_b = \sigma_b,$$
because $\lambda > \omega_b$ and $p - 1 \ge 1$.

So the first term has the smaller value, and $\nu(R_b - \wp(c)) = p\nu(\vartheta W_b - c) < \sigma_b$. For $e \in E$ take $c = eW_b \in N$. Then $\nu(R_b - \wp(c)) = p(\omega_b + \nu(\vartheta - e))$. The supremum of these values over $e \in E$ is $p(\omega_b + \delta) = \sigma_b$. $\square$

**Definition 9.56.9 (near points).** A *near point* of the representative $a_0 + a_1W + uW^p$ is an element $b \in E$ such that the class $[a_0(b)]_N$ contains an element of value at least $\sigma_b = p(\delta + \nu(W - b))$.

Status: a definition of this project from the gap research notes, checked by the referee report on them.

Every $E$-point $(b, c)$ of Lemma 9.45.2 gives a near point $b$, since $a_0(b) - \wp(c) = 0$. If $a_0 = 0$, then $b = 0$ is a near point. With "larger than" in the place of "at least" and $b = 0$, the condition is (Sm) of Definition 9.35.1, part 3. So a near point is a weak form of (Sm) after a translation of the coordinate.

**Theorem 9.56.10 (the near point theorem).** Let $b \in E$ be a near point.

1. $s_g = \sigma_b = p(\delta + \nu(W - b))$, and it is not attained. Since $D_E(g) = \chi$, there is a strict gap
$$D_E(g) - s_g = p\big(\lambda - \nu(W - b)\big) > 0.$$
2. Let $\wp(\theta) = g$ be a defect step over $N$, and put $L' = N(\theta)$. Then $L'$ contains an element $s$ with $\nu(s - \vartheta) \ge \delta$. So $L'$ has no t-coordinate over $E$. If $E = E_z$ for some $z \in N$, then no $s_2 \in L'$ with $L' = h(k(x, z, s_2))$ is a t-element over $E_z$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* (1) Choose $c_0 \in N$ such that $a = a_0(b) - \wp(c_0)$ has $\nu(a) \ge \sigma_b$. By the identity before Lemma 9.56.8, $[g]_N = [a_0(b) + R_b]_N = [a + R_b]_N$. So the class consists of the elements $a + R_b - \wp(c)$ with $c \in N$. By Lemma 9.56.8, $\nu(R_b - \wp(c)) < \sigma_b \le \nu(a)$. So $\nu(a + R_b - \wp(c)) = \nu(R_b - \wp(c))$ for every $c$. By Lemma 9.56.8 again, the supremum of these values is $\sigma_b$, and it is not attained. By Theorem 9.32.19, part 2, $D_E(g) = \chi$, and $\chi - \sigma_b = p(\lambda - \omega_b) > 0$ by (F1).

(2) The class contains $a + a_1W_b + uW_b^p$. Choose $\theta' \in \theta + N$ with $\wp(\theta') = a + a_1W_b + uW_b^p$, and put $s = \theta'/W_b \in L'$. Then $s^pW_b^p - sW_b = a + a_1W_b + uW_b^p$. Divide by $W_b$, and put $\eta = s - \vartheta$ and $\psi' = \psi + a/W_b$. Since $s^p - u = \eta^p$, the equation reads
$$W_b^{p - 1}\eta^p - \eta = \psi'.$$
For $a = 0$ and $b = 0$ this is the equation in the proof of Theorem 9.45.7, part 1.

We show $\nu(\psi') \ge p\delta + (p - 1)\omega_b$. As in the proof of Lemma 9.56.8, $\nu(\psi) \ge p\delta + (p - 1)\lambda > p\delta + (p - 1)\omega_b$. Also $\nu(a/W_b) = \nu(a) - \omega_b \ge \sigma_b - \omega_b = p\delta + (p - 1)\omega_b$.

Suppose that $\nu(\eta) < \delta$. Since $\delta + \lambda = \chi/p < 0$ and $\omega_b < \lambda$, we have $\delta < -\lambda < -\omega_b$, so $\nu(\eta) + \omega_b < 0$. The first term of the equation has the value
$$(p - 1)\omega_b + p\nu(\eta) = \nu(\eta) + (p - 1)\big(\omega_b + \nu(\eta)\big) < \nu(\eta).$$
Also $(p - 1)\omega_b + p\nu(\eta) < (p - 1)\omega_b + p\delta \le \nu(\psi')$. So in $W_b^{p - 1}\eta^p - \eta - \psi' = 0$ the first term has a strictly smaller value than the other two. This is impossible. Hence $\nu(s - \vartheta) = \nu(\eta) \ge \delta$.

The extension $L'/N$ is immediate, since it is a defect step, and $N/E$ is immediate. So $L'/E$ is immediate, and $L'$ is henselian as a finite extension of a henselian field. The element $\vartheta$ is algebraic over $E$, and $\delta$ is finite and not attained. If $L'$ had a t-coordinate over $E$, Lemma 9.56.6 with $\alpha = \vartheta$ and $c = s$ would give $\nu(\vartheta - s) < \delta$. So $L'$ has no t-coordinate over $E$. For the last claim, let $L' = h(k(x, z, s_2))$. By Lemma 3.52.1, part 1, $E_z(s_2)^h = L'$. A t-element $s_2$ over $E_z$ would then be a t-coordinate of $L'$ over $E_z$, as in the proof of Theorem 9.45.7, part 3. $\square$

A check against Theorem 9.32.21. In the three steps of Example 9.45.6 the representatives have $a_0 = 0$, so $b = 0$ is a near point, and part 1 predicts $s_g = p(\delta + \nu(W))$. In (a), $p = 2$, $\delta = (1 - \sqrt2)/2$, $\nu(t_2) = 2 - 2\sqrt2$ and $\lambda = 0$. The prediction is $5 - 5\sqrt2$, against $\chi = 1 - \sqrt2$, with the gap $4\sqrt2 - 4$. In (b) and (c), $\delta = -2\sqrt2$, $\nu(t_1) = 2 - \sqrt2$ and $\lambda = 1$. The prediction is $4 - 6\sqrt2$, against $\chi = 2 - 4\sqrt2$, with the gap $2\sqrt2 - 2$. These are exactly the class suprema and the frame suprema of Theorem 9.32.21, which that theorem computes by the Hahn decomposition of Lemma 9.32.20. In (a) the second term of Lemma 9.56.8 is $vt_2$, with the value $3 - 3\sqrt2 > 5 - 5\sqrt2$, as in Example 9.45.8. In each of the three steps the other standard partner exists (Theorem 9.32.21).

All near points lie at one distance from $W$. If $b$ and $b'$ are near points, then $\sigma_b = s_g = \sigma_{b'}$ by part 1, so $\nu(W - b) = \nu(W - b')$.

Over $k(y)$. Part 2 and its proof use the identity before Lemma 9.56.8, the inequality $\omega_b < \lambda$ from Lemma 9.38.1, part 1, and Lemma 9.56.6, through Lemma 9.32.2, part 1, and Lemma 9.6.1. None of them uses the value group of the base. So part 2 holds for a frame over $k(y)$, with $h(k(y, z))$ in the place of $E_z$, in the same way as the remark before Corollary 9.45.9 reads Theorem 9.45.7 over $k(y)$. Lemma 9.56.8 uses Lemma 9.32.18, which also reads over $k(y)$, but part 2 does not need it.

The next theorem sorts every representative in the unattained obstruction into two cases. Here we use that the base has the value group $\Gamma$ and the residue field $k$, as every base of a frame in the sense of Definition 9.32.1 has.

**Theorem 9.56.11 (the gap dichotomy).** Let $(E, N, W)$ be a frame in the sense of Definition 9.32.1, and let $a_0 + a_1W + uW^p$ be a representative of $[g]_N$ in the unattained obstruction. Then exactly one of the following holds.

- (Gap) $s_g < \chi = D_E(g)$.
- (No gap) $s_g = \chi = D_E(g)$. In this case, for every $b \in E$, the class $[a_0(b)]_N$ is a defect class with the supremum $\sigma_b = p(\delta + \nu(W - b))$, and no $b \in E$ is a near point.

Conversely, if for every $b \in E$ the class $[a_0(b)]_N$ has the supremum $\sigma_b$ and $b$ is not a near point, then the no gap case holds.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* For $e \in [g]_N$ we have $\nu(e) \le \operatorname{dist}(e, E)$, since $0 \in E$. So $s_g \le D_E(g) = \chi$ (Theorem 9.32.19, part 2), and exactly one of $s_g < \chi$ and $s_g = \chi$ holds.

Fix $b \in E$, and put $s_0(b) = s([a_0(b)]_N)$. We have $[g]_N = [a_0(b) + R_b]_N$, and $s([R_b]_N) = \sigma_b$ by Lemma 9.56.8. There are three cases.

- $b$ is a near point. Then $s_g = \sigma_b < \chi$ by Theorem 9.56.10, part 1.
- $s_0(b) < \sigma_b$. Then $s_g = s_0(b) < \sigma_b < \chi$ by Lemma 9.56.7.
- $s_0(b) = \sigma_b$, and $b$ is not a near point. Then $s_0(b)$ is not attained, and $s_g \ge \sigma_b$ by Lemma 9.56.7.

The cases cover everything. If $s_0(b) > \sigma_b$, then $[a_0(b)]_N$ contains an element of value larger than $\sigma_b$, and $b$ is a near point.

Let $s_g = \chi$. Then the first two cases are excluded for every $b$, so the third case holds for every $b$. The class $[a_0(b)]_N$ then has the finite supremum $\sigma_b$, and the supremum is not attained. So the class is not trivial and not ramified. The field $N$ is henselian with $K_0 \subseteq N$, the value group $\Gamma$ and the residue field $k$. By Lemma 9.28.1, part 3, over $N$, the class is a defect class. No $b$ is a near point.

Conversely, if the third case holds for every $b$, then $s_g \ge \sup_b\sigma_b = \chi$, so $s_g = \chi$. $\square$

So the gap case holds exactly when some $b$ is a near point or has $s_0(b) < \sigma_b$. In the no gap case two families of classes cancel. As $\nu(W - b)$ increases to $\lambda$, the defect classes $[a_0(b)]_N$ have the suprema $\sigma_b$, which increase to $\chi = s_g$. The classes $[a_0(b)]_N$ and $[R_b]_N$ both have the supremum $\sigma_b < s_g$, and their sum, the class of $g$, has the larger supremum $s_g$. So the two classes cancel at every level.

### Part C. The configuration of Proposition 9.45.13

Proposition 9.45.13 assumes (D-aa), an element $z \in N_2$ with the independent standard complement $t_k$, and a frame $(E_z, N_2, W)$ in which the class has a representative of degree $p$ form in the unattained obstruction, with the numbers $\delta_E$, $\lambda_E$ and $\chi_E$. It concludes $D_{E_z}(g) = s_g = \chi_E$. The observation after it asked whether such twisted pairs occur in (D-aa). By Part B the equality $s_g = \chi_E$ is the no gap case, and the no gap case has no near point.

**Corollary 9.56.12 (Proposition 9.45.13 is the no gap case).**

1. In the configuration of Proposition 9.45.13, the representative is in the no gap case of Theorem 9.56.11. For every $b \in E_z$, $[a_0(b)]_{N_2}$ is a defect class with the supremum $p(\delta_E + \nu(W - b))$, and no $b$ is a near point. In particular $a_0(b) \notin \wp(N_2)$ for every $b$, the representative has no $E_z$-point, and $a_0 \ne 0$.
2. Assume (Imm). Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $z \in N_2$ have an independent complement $w$. Assume that some frame $(E_z, N_2, W)$ carries a representative of $[g]_{N_2}$ of degree $p$ form in the unattained obstruction with a near point. Then $w$ is a partner. This applies to the twisted pairs of Lemma 9.45.1 and Proposition 9.45.5, with $a_0 = 0$ or an $E_z$-point.
3. Assume (D-aa), and let $z$ have the independent standard complement $t_k$, $k \in \{1, 2\}$. Then no degree $p$ representative of $[g]_{N_2}$ in the unattained obstruction, in any frame $(E_z, N_2, W)$, has a near point. In particular case 3 of Proposition 9.45.5 does not occur over $E_z$: the twisted pairs of Proposition 9.45.13 do not exist, and open item 2 of Section 9.45 has the answer NO.

Cases 1 and 2 of Proposition 9.45.5 make $z$ a partner, and their pairs are not new. Part 3 says nothing about them, nor about a nonstandard independent complement.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean. We use the repair of the report on part 3: the notes stated it for all twisted pairs over a base with an independent complement, and the report restricted it to case 3 of Proposition 9.45.5 and to a standard complement.

*Proof.* (1) By Proposition 9.45.13, part 1, $s_g = \chi_E = D_{E_z}(g)$. The frame $(E_z, N_2, W)$ is a frame in the sense of Definition 9.32.1, so Theorem 9.56.11 applies, and this is its no gap case. A defect class is not trivial, so $a_0(b) \notin \wp(N_2)$. An $E_z$-point $(b, c)$ would give $a_0(b) = \wp(c) \in \wp(N_2)$. With $b = 0$, $a_0 \ne 0$.

(2) Theorem 9.56.10, part 1, gives $s_g < \chi = D_{E_z}(g)$. Proposition 9.43.7, part 1, applied to the independent pair $(z, w)$, makes $w$ a partner. An $E_z$-point, or $a_0 = 0$, gives a near point (the remark after Definition 9.56.9).

(3) In (D-aa), (SHI) holds, so (Imm) holds, and $t_k$ is not a partner (Proposition 9.40.12, part 1). A representative with a near point would make $t_k$ a partner by part 2. So it does not exist. Case 3 of Proposition 9.45.5 is a representative in the unattained obstruction with $a_0 = 0$ or with an $E_z$-point, so it has a near point, and it does not occur. $\square$

The next results sharpen the value arithmetic of Proposition 9.45.13. Its part 2 gives $p\delta_E \in \Gamma$.

**Proposition 9.56.13 (the value arithmetic of Proposition 9.45.13).** In the configuration of Proposition 9.45.13, $p\delta_E \in \Gamma \setminus p\Gamma$, and $\delta_E \notin \Gamma$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* By Proposition 9.45.13, part 1, $p(\delta_E + \lambda_E) = \chi_E = \chi_k = p(\delta_k + \lambda_k)$. So $p\delta_E = p\delta_k + p(\lambda_k - \lambda_E)$. By Proposition 9.40.12, part 3, $p\delta_k \in \Gamma \setminus p\Gamma$. By Proposition 9.45.13, part 1, $\lambda_E \in \lambda_k + \Gamma$, so $p(\lambda_k - \lambda_E) \in p\Gamma$. Hence $p\delta_E \in \Gamma \setminus p\Gamma$. If $\delta_E$ were in $\Gamma$, then $p\delta_E$ would be in $p\Gamma$. $\square$

This separates the configuration from Example 9.45.6 (b), where $\delta = -2\sqrt2$ is not attained and $p\delta = -4\sqrt2 \in 2\Gamma$. For an attained distance, Lemma 9.38.1, part 2, gives the same conclusion. The next lemma shows that this is no accident: over a base with the value group $\Gamma$, attainment is decided by the values $\nu(u - b^p)$.

**Lemma 9.56.14 (attainment of the distance of a $p$-th root).** Let $E$ be a henselian field with $K_0 \subseteq E$, the value group $\Gamma$ and the residue field $k$. Let $u \in E$, let $\vartheta = u^{1/p} \notin E$, and let $\delta = \operatorname{dist}(\vartheta, E) < \infty$. Then $\delta$ is attained if and only if some $b \in E$ has $\nu(u - b^p) \notin p\Gamma$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* In characteristic $p$, $u - b^p = (\vartheta - b)^p$, so $\nu(u - b^p) = p\nu(\vartheta - b)$. Let $\gamma = \nu(u - b^p) \notin p\Gamma$. Then $\nu(\vartheta - b) = \gamma/p \notin \Gamma$. By (F2) applied to $\vartheta - b$, $\operatorname{dist}(\vartheta - b, E) = \gamma/p$, attained at $0$. Since $\operatorname{dist}(\vartheta - b, E) = \operatorname{dist}(\vartheta, E)$, $\delta = \gamma/p$ is attained at $b$. Conversely, if $\delta$ is attained at $b_0$, then $p\delta \in \Gamma \setminus p\Gamma$ by Lemma 9.38.1, part 2, and $\nu(u - b_0^p) = p\delta$. $\square$

So in the configuration of Proposition 9.45.13 every value $\nu(u - b^p)$ with $b \in E_z$ lies in $p\Gamma$. These values are $p\nu(\vartheta - b)$, and their supremum is $p\delta_E$, which lies in $\Gamma \setminus p\Gamma$ by Proposition 9.56.13. The next example shows that this arithmetic is possible over a single base.

**Example 9.56.15 (an unattained distance $\delta$ with $p\delta \in \Gamma \setminus p\Gamma$).** Take the data of Part A, except that $\lambda_2 = 1/2$ is replaced by $1/p$. So we take $\zeta_r \in \Gamma$ increasing to $1/p$ with $\zeta_1 = 0$, and Lemma 9.28.22, part 2, gives an element $\vartheta = t_\kappa \in H$ with the properties (E) over $N_1$: $\vartheta$ is a t-element over $N_1$ with $\operatorname{dist}(\vartheta, N_1) = 1/p$, and its partial sums $q_r$ lie in $K_0$ with $\nu(\vartheta - q_r) = \zeta_{r + 1}$. Put $t = \vartheta^p$ and $E = h(k(x, t))$. Then $\delta = \operatorname{dist}(\vartheta, E) = 1/p$, and it is not attained. So $p\delta = 1 \in \Gamma \setminus p\Gamma$, and $\delta \notin \Gamma$.

Status: an example of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* The field $E$ lies in $h(k(x, \vartheta)) \subseteq H$, so it has the value group $\Gamma$ and the residue field $k$. It does not contain $\vartheta$: $E$ is separable algebraic over $k(x, t)$, and $\vartheta$ is purely inseparable of degree $p$ over $k(x, t)$.

The element $\vartheta$ is a t-element over $h(K_0)$ with $\operatorname{dist}(\vartheta, h(K_0)) = 1/p$. The partial sums give the distance at least $1/p$, and $h(K_0) \subseteq N_1$ gives at most $1/p$. Every $\alpha$ algebraic over $h(K_0)$ is algebraic over $N_1$, so $\nu(\vartheta - \alpha) < 1/p$ by Lemma 9.6.1, part 1, over $N_1$. So $\vartheta$ passes the algebraic point test over $h(K_0)$, and it is a t-element there (Lemma 9.6.1, part 2).

The element $t$ is a t-element over $h(K_0)$ with $\operatorname{dist}(t, h(K_0)) = 1$. The elements $q_r^p \in K_0$ give $\nu(t - q_r^p) = p\zeta_{r + 1}$, so the distance is at least $1$. For $a \in h(K_0)$, $\nu(t - a) = p\nu(\vartheta - a^{1/p}) < 1$, because $a^{1/p}$ is algebraic over $h(K_0)$. So the distance is exactly $1$. If $\alpha$ is algebraic over $h(K_0)$, then so is $\alpha^{1/p}$, and $\nu(t - \alpha) = p\nu(\vartheta - \alpha^{1/p}) < 1$. So $t$ passes the algebraic point test. By Lemma 3.52.1, part 1, $E = h(h(K_0)(t))$, and $E/h(K_0)$ is immediate. So $(h(K_0), E, t)$ is a frame with $\lambda = 1$.

Let $b \in E$, and fix a real number $\Lambda > 1/p$. Lemma 9.26.10, part 1, in this frame (the statement of Lemma 4.5.8) gives $R \in h(K_0)[Y]$ with $\nu(b - R(t)) > \Lambda$. Put $G(X) = X - R(X^p) \in h(K_0)[X]$, so that $G(\vartheta) = \vartheta - R(t)$. The Hasse derivative of order $1$ of a polynomial in $X^p$ vanishes, so $G^{[1]} = 1$. In the weights over $h(K_0)$ at the t-element $\vartheta$, the weight of $G$ at the index $1$ is $0 + 1/p$, so $\mu_G \le 1/p$. By Proposition 9.26.6, $G(\vartheta)$ is a t-element over $h(K_0)$ with $\operatorname{dist}(G(\vartheta), h(K_0)) = \mu_G$. The algebraic point test at $\alpha = 0$ gives $\nu(G(\vartheta)) < \mu_G \le 1/p$. So $\nu(\vartheta - R(t)) < 1/p < \Lambda < \nu(R(t) - b)$, and
$$\nu(\vartheta - b) = \nu(\vartheta - R(t)) < \frac1p.$$
Together with $\operatorname{dist}(\vartheta, E) \ge \operatorname{dist}(\vartheta, h(K_0)) = 1/p$, this gives $\delta = 1/p$, not attained. Finally $1 \in \Gamma$, and $1 \notin p\Gamma$ because its coefficient $1$ is not divisible by $p$. $\square$

The example is not a configuration of Proposition 9.45.13. It shows only that Proposition 9.56.13 and Lemma 9.56.14 cannot be refuted by the value arithmetic over one base. The real obstruction is Corollary 9.56.12: it excludes every near point.

Two further constraints on the configuration come from earlier sections. The base $E_z$ is neither $B_2$ nor $N_1$: there the frame suprema are attained (Proposition 9.40.12, part 2, and Corollary 9.45.12), while in the unattained obstruction $D_{E_z}(g)$ is not attained. And $z$ is not a partner, by Theorem 9.32.19, part 2, with Lemma 9.43.1 (or by Proposition 9.43.8).

**Question 9.56.16 (the no gap configuration).** Is there a step in (D-aa), an element $z \in N_2$ with an independent standard complement, and a frame $(E_z, N_2, W)$ with a representative of $[g]_{N_2}$ of degree $p$ form in the unattained obstruction? By Corollary 9.56.12 and Proposition 9.56.13 such a representative is in the no gap case: for every $b \in E_z$, $[a_0(b)]_{N_2}$ is a defect class with the supremum $p(\delta_E + \nu(W - b))$, and $p\delta_E \in \Gamma \setminus p\Gamma$.

Status: an open question of this project from the gap research notes, kept open by the referee report on them. It is tied to the existence of steps in (D-aa) (Question 9.43.12). By Remark 9.68.9 it is the attainment question in a candidate frame of a step in (D-aa), and it is empty for $E_z \in \{N_1, B_2\}$.

### Part D. The clause (t) through other first generators

Corollary 9.45.9 excludes the clause (t) of (LD) through a first generator $s_1$ whose base $E' = h(k(y, s_1))$ carries a representative in the unattained obstruction with $a_0 = 0$ or with an $E'$-point. Open item 5 of Section 9.45 asks about the other bases. Part B gives a wider hypothesis and a general necessary condition.

**Corollary 9.56.17 (Corollary 9.45.9 for near points).** In the setting of Corollary 9.45.9, replace "with $a_0 = 0$ or with an $E'$-point" by "with a near point $b \in E'$". The definition of a near point is read over $k(y)$: $[a_0(b)]_{L_{n - 1}}$ contains an element of value at least $p(\delta + \nu(W - b))$. Then no $s_2$ with $L_n = h(k(y, s_1, s_2))$ satisfies (t). The same holds for every $s'_1$ with $h(k(y, s'_1)) = E'$ in the place of $s_1$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* By the paragraph on $k(y)$ after Theorem 9.56.10, part 2 of that theorem holds for the frame $(E', L_{n - 1}, W)$ over $k(y)$ and the defect step $\wp(\theta_{n - 1}) = g_{n - 1}$. So $L_n$ has no t-coordinate over $E'$. Let $s_2$ satisfy $L_n = h(k(y, s_1, s_2))$. By Lemma 3.52.1, part 1, $E'(s_2)^h = L_n$. The extension $L_n/E'$ is immediate, because $L_{n - 1}/E'$ and $L_n/L_{n - 1}$ are immediate. If $s_2$ were a t-element over $E'$, it would be a t-coordinate of $L_n$ over $E'$. So (t) fails. Only $E'$ enters, so $s_1$ may be replaced by $s'_1$. $\square$

The hypothesis "a near point" is implied by the hypothesis "$a_0 = 0$ or an $E'$-point" of Corollary 9.45.9. So the bases that Corollary 9.45.9 does not exclude shrink to the bases over which no representative in the unattained obstruction has a near point. Every near point that we know is an $E'$-point, or $b = 0$ with $a_0 = 0$. So we do not know whether the new hypothesis is strictly weaker.

**Lemma 9.56.18 (a necessary condition for (t)).** At the last step of the chain of Corollary 9.45.9, let $s_1 \in L_{n - 1}$ and $E' = h(k(y, s_1))$, and assume that $L_n/E'$ is immediate. Suppose that some $s_2$ with $L_n = h(k(y, s_1, s_2))$ satisfies (t). Then every $\alpha$ algebraic over $E'$ with $\operatorname{dist}(\alpha, E')$ finite and not attained satisfies $\nu(\alpha - c) < \operatorname{dist}(\alpha, E')$ for every $c \in L_n$.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean.

*Proof.* By (t), $s_2$ is a t-element over $E'$. By Lemma 3.52.1, part 1, $E'(s_2)^h = L_n$. So $s_2$ is a t-coordinate of $L_n$ over $E'$, and $L_n$ is henselian and immediate over $E'$. Lemma 9.56.6 over $k(y)$ applies. $\square$

The lemma contains Theorem 9.45.7, parts 2 and 3, and Corollary 9.56.17. To exclude (t) through $s_1$, it is enough to find one element of $L_n$ that is too close to one such $\alpha$.

At the level of $k(x)$ the results of Parts B and C sort the bases with a representative in the unattained obstruction.

**Proposition 9.56.19 (what is left of open item 5 of Section 9.45).** Assume (Imm). Let $\wp(\theta) = g$ be a defect step over $N_2$, let $z \in N_2$, and let $(E_z, N_2, W)$ be a frame in which $[g]_{N_2}$ has a representative of degree $p$ form in the unattained obstruction. Then exactly one of the following holds.

1. Some $b \in E_z$ is a near point. Then no $s_2$ with $N_2(\theta) = h(k(x, z, s_2))$ is a t-element over $E_z$ (Theorem 9.56.10, part 2), and every independent complement of $z$ is a partner (Corollary 9.56.12, part 2).
2. No $b \in E_z$ is a near point, and $s_g < \chi$. Then every independent complement of $z$ is a partner (Remark 9.56.4).
3. No $b \in E_z$ is a near point, and $s_g = \chi$. This is the no gap case of Theorem 9.56.11.

In (D-aa), if $z$ has an independent standard complement, only case 3 is possible.

Status: a result of this project from the gap research notes, checked by the referee report on them. Not in Lean. We use the repair of the report: the notes did not state (Imm), and they cited only one of the two results that exclude cases 1 and 2 in (D-aa).

*Proof.* The three cases exclude each other by their conditions. If there is no near point, then either $s_g < \chi$ or $s_g = \chi$ (Theorem 9.56.11). So exactly one case holds. In case 2, $s_g < \chi = D_{E_z}(g)$, and Proposition 9.43.7, part 1, makes every independent complement a partner, as in Remark 9.56.4. The rest of cases 1 and 2 is cited in the statement.

In (D-aa) let $z$ have the independent standard complement $t_k$. Corollary 9.56.12, part 3, excludes case 1. In case 2, Proposition 9.43.7, part 1, makes $t_k$ a partner, and Proposition 9.40.12, part 1, excludes this. So case 3 holds. $\square$

So at a step in (D-aa) without a partner, over the bases with an independent standard complement, neither Corollary 9.45.9 nor Corollary 9.56.17 applies. The twisted mechanism of Section 9.45 does not arise there. Whether (t) holds through such a $z$ is neither excluded nor shown.

**Question 9.56.20 (t-coordinates in the no gap case).** In the no gap case of Theorem 9.56.11, let $\wp(\theta) = g$ be a defect step over $N$. Does $L' = N(\theta)$ have a t-coordinate over $E$?

Status: an open question of this project from the gap research notes, kept open by the referee report on them.

The twisted element does not decide the question. Let $b \in E$ and $a \in [a_0(b)]_N$. In the no gap case $\nu(a) < \sigma_b$. Form $s = \theta'/W_b$ and the equation $W_b^{p - 1}\eta^p - \eta = \psi'$ with $\eta = s - \vartheta$ and $\psi' = \psi + a/W_b$, as in the proof of Theorem 9.56.10, part 2. Now $\nu(a/W_b) = \nu(a) - \omega_b < p\delta + (p - 1)\omega_b < \nu(\psi)$, so $\nu(\psi') = \nu(a) - \omega_b$. In the equation the two smallest values among $(p - 1)\omega_b + p\nu(\eta)$, $\nu(\eta)$ and $\nu(\psi')$ are equal. If the first two are equal, then $\nu(\eta) = -\omega_b$, and $\nu(\psi') \ge \nu(\eta)$ gives $\nu(a) \ge 0$. If the last two are equal and at most the first, then $\nu(\eta) \ge -\omega_b$ and again $\nu(a) \ge 0$. Both contradict $\nu(a) < \sigma_b < 0$. So the first and the last are equal, and
$$\nu(s - \vartheta) = \frac{\nu(a) - p\omega_b}p < \delta.$$
So Lemma 9.56.6 would need another element of $L'$ close to $\vartheta$.

The rest of this paragraph is a heuristic, not a result. Over $N(\vartheta)$ we have $a_1W + uW^p = \wp(\vartheta W) + \psi W$, so the class of $g$ over $N(\vartheta)$ is $[a_0 + \psi W]_{N(\vartheta)}$, a class of degree $1$ in $W$. So the question looks like a gap question over the purely inseparable extension $E(\vartheta)$. We have not made this precise.

**Question 9.56.21 (the other bases).** What can be said about the clause (t) through a first generator whose base carries no representative of degree $p$ form in the unattained obstruction: a representative of another kind, of higher degree, or with an attained frame supremum? And what about the steps over $L_i$ with $i \ge 1$? Corollary 9.45.9 already lists these as not excluded, and nothing in this section touches them.

Status: an open question of this project from the gap research notes, kept open by the referee report on them.

### What stays open

1. Whether a step in (D-aa) exists, and whether such a step has a partner (Question 9.43.12).
2. A gap at an element $z$ without an independent complement, in a step with no partner at all (Question 9.56.5).
3. The no gap configuration over a base with an independent standard complement in (D-aa) (Question 9.56.16).
4. Whether $N(\theta)$ has a t-coordinate over $E$ in the no gap case (Question 9.56.20).
5. The bases without a representative of degree $p$ form in the unattained obstruction, and the steps over $L_i$ with $i \ge 1$ (Question 9.56.21).
6. Whether a near point exists that is not an $E$-point and is not $b = 0$ with $a_0 = 0$.

### Exercises

1. For $p = 3$ and $p = 5$ in Part A, compute $\beta$, $\mu_0$, the gap $\beta + 3p/2$ and $\Delta = p + 1/2$, and check $\beta \notin p\Gamma$. *Hint:* $\beta = 1 - p$; the gaps are $5/2$ and $7/2$.
2. Show directly that $\operatorname{dist}(t_1, B'_2) = \operatorname{dist}(t_2, B'_2)$. *Hint:* $t_1 - b' = -(t_2 - (t'_2 - b'))$, and $b' \mapsto t'_2 - b'$ is a bijection of $B'_2$.
3. Show that the data $(x, t_1, t'_2)$ satisfy Definition 9.1.1, and that they give the same fields $N_1$ and $N_2$ as $(x, t_1, t_2)$. *Hint:* $E = K_0(t_1)$ does not change, and $k(x, t_1, t'_2) = k(x, t_1, t_2)$.
4. In Theorem 9.56.2, part 2, show with Lemma 9.56.14 that $\delta = \beta/p$ is attained. *Hint:* take $b = 0$, so $\nu(u - b^p) = \beta \notin p\Gamma$.
5. In Theorem 9.56.2, part 2, show that $\xi = \chi/p$ and that $\xi > \chi$. *Hint:* $a_1 = 0$, so $\psi = \vartheta$; and $\chi < 0$.
6. Give an example of Lemma 9.56.7 with $s([a + r]_N) > \min(s_a, s_r)$. *Hint:* take $r = -a$ with $[a]_N$ not trivial.
7. Verify the identity $R_b - \wp(c) = \wp(\vartheta W_b - c) + \psi W_b$ of Lemma 9.56.8. *Hint:* $\wp$ is additive, and $\wp(\vartheta W_b) = uW_b^p - \vartheta W_b$.
8. Show that all near points have the same value $\nu(W - b)$, and that the gap at a near point is $p(\lambda - \nu(W - b))$. *Hint:* apply Theorem 9.56.10, part 1, at two near points.
9. Check Theorem 9.56.10, part 1, against Theorem 9.32.21 (b): compute $\sigma_0$, $\chi$ and the gap. *Hint:* Example 9.45.6 (b) gives $\delta = -2\sqrt2$, $\lambda = 1$, and $\nu(t_1) = 2 - \sqrt2$.
10. Work out the three cases of the computation after Question 9.56.20 in detail. *Hint:* the term $W_b^{p - 1}\eta^p$ has a value at most $\nu(\eta)$ if and only if $\nu(\eta) \le -\omega_b$.
11. Write down Example 9.56.15 for $p = 2$. Which values $\nu(u - b^p)$ with $b \in h(K_0)$ occur? *Hint:* $\nu(t - q_r^2) = 2\zeta_{r + 1}$, which lies in $2\Gamma$.

### What this section does not prove

1. It does not decide (D-aa) or (D-33) at $0$, and it gives no example of either.
2. It does not find a partner outside $\{t_1, t_2\}$. The step of Theorem 9.56.2 has the partner $t_2$, so it says nothing on steps without a partner.
3. It does not decide Question 9.56.16. It neither builds nor excludes a representative in the no gap case over a base with an independent standard complement.
4. It does not prove or exclude the clause (t) through a base without a near point (Question 9.56.20).
5. It does not show that the hypothesis of Corollary 9.56.17 is strictly weaker than that of Corollary 9.45.9.
6. It says nothing on the bases without a representative of degree $p$ form in the unattained obstruction, or on the steps over $L_i$ with $i \ge 1$.

### The next step

The proved part is this. A gap below the loss $\Delta$ does not force a partner in the given pair, and the doubly gapped case of Corollary 9.54.2 occurs for a pair that is not independent (Theorem 9.56.2 and Corollary 9.56.3). A gap at $E_z$ still makes every independent complement of $z$ a partner (Remark 9.56.4). In the unattained obstruction a near point fixes the class supremum at $p(\delta + \nu(W - b))$, below the frame supremum $\chi$ (Theorem 9.56.10), and without a near point there is a gap or the no gap case (Theorem 9.56.11). In (D-aa), over a base with an independent standard complement, only the no gap case is left (Corollary 9.56.12 and Proposition 9.56.19).

So at a step in (D-aa) without a partner, the bases with an independent standard complement carry no twisted pair, and the known obstructions to (t) do not apply there. The next task is Question 9.56.20: decide whether $N(\theta)$ has a t-coordinate over $E$ in the no gap case. A first test is to look for an element of $N(\theta)$ closer to $\vartheta$ than the twisted element, as Lemma 9.56.6 needs.

The rest of this paragraph states expectations, not results. We expect that the no gap case needs a description of the defect classes $[a_0(b)]_N$ as $b$ approaches $W$, since they cancel the twisted part at every level. The heuristic after Question 9.56.20 suggests to study the class over $E(\vartheta)$, where it has degree $1$ in $W$. We see no way yet to bring the result back to $E$.

### Status

- Lemma 9.56.1, Theorem 9.56.2, Corollary 9.56.3, Remark 9.56.4, Lemmas 9.56.6 to 9.56.8, Definition 9.56.9, Theorems 9.56.10 and 9.56.11, Corollary 9.56.12, Proposition 9.56.13, Lemma 9.56.14, Example 9.56.15, Corollary 9.56.17, Lemma 9.56.18 and Proposition 9.56.19 come from the gap research notes. Questions 9.56.5, 9.56.16, 9.56.20 and 9.56.21 are the open items of the notes. A referee report checked the notes. It found no result wrong and no result with a gap. It found one result cited through a form of the gap lemma that Section 9.54 replaced, one proposition that is a known result, two statements with wording or a hypothesis to fix, one remark labelled as a proof that is only a cross-check, one overstatement, and stale citations. The notes and the report ran checks of the arithmetic by computer, with exact arithmetic in $\mathbb{Q}(\sqrt2)$. No proof rests on these checks.
- The section uses every repair of the report that concerns its content: the restricted wording of Corollary 9.56.12, part 3, with the sentence on cases 1 and 2 of Proposition 9.45.5 and on nonstandard complements; the hypothesis (Imm) and the two citations in Proposition 9.56.19; part 4 of Corollary 9.56.3 in the form of Theorem 9.54.1 with the split on $\operatorname{dist}(Y, E_w)$, with the mirror pair; the numbers of Section 9.54 in the place of the labels of the notes; Remark 9.56.4 as a remark that points to Proposition 9.43.7, part 1; the cross-check after Theorem 9.56.2 labelled as a cross-check, not a proof; the remark that all near points have the same $\nu(W - b)$; the replacement of "strictly weaker" by "weaker" after Corollary 9.56.17; and the update of the interval for $D_{E_{W_v}}(g)$ in The next step of Section 9.45.
- Left out: the part of the notes on the consequences for the proof plan of T5, which is planning; the claim that the hypothesis of Corollary 9.56.17 is strictly weaker, which the notes did not show; the restatement of the case $\operatorname{dist}(v, h(K_0)) = \lambda_1$, which Proposition 9.54.5 and Corollary 9.54.3 already contain; the second proof of Theorem 9.56.2, part 3, by the coset rule, which is kept only as a one sentence cross-check; and the labels of the proof plan in the notes.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is that a partner can hide behind a generating pair. The pair $(t_1, t_1 + t_2)$ is not independent, and the gap lemma for it gives only a second gap, while the partner is the element $t_2$ of the independent pair. The second is a cancellation in the unattained obstruction. After a translation of the coordinate the representative splits into a constant term and a twisted part. The twisted part has the class supremum $p(\delta + \nu(W - b))$, and the frame supremum $\chi$ is reached only if the constant terms cancel the twisted part at every level.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and the Hahn embedding over a monomial base, through Lemma 9.28.22 in the data of Part A and Example 9.56.15.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Lemma 9.6.1, Lemma 9.26.7, Lemma 9.28.39 and Lemma 9.32.2, in Lemmas 9.56.1 and 9.56.6.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base, through Lemma 9.28.1, in Theorems 9.56.2 and 9.56.11.
