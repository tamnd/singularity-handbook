---
title: "The classification of frame suprema and the twisted coordinate"
nodes: []
sources: [Kap42, KV, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The classification of frame suprema and the twisted coordinate

Section 9.32 introduced frames and frame suprema. Its main tool was the inseparable obstruction, Theorem 9.32.19. Take a frame $(B, L, W)$ and a class with a representative $a_0 + a_1W + uW^p$. Let $\vartheta = u^{1/p}$. If the distance $\delta$ from $\vartheta$ to $B$ is finite and not attained, then two numbers $\chi$ and $\xi$ decide whether the frame supremum of the class is attained. This section continues that study in three directions.

The first direction is a full classification. For one frame and one representative of degree at most $p$, we decide every case: $\delta$ infinite, $\delta$ attained, and $\delta$ not attained (Theorems 9.35.3 and 9.35.4). Only one case is left without a conclusion in the frame, the obstruction. When $\delta$ is attained, the obstruction is ramified if the constant term is small (Lemma 9.35.6). So for a defect step with representatives of degree at most $p$ in both standard frames, the only open configuration is an obstruction with $\delta$ not attained in both frames at once (Corollary 9.35.7).

The second direction is the number $\mu_A$ of Section 9.28. We show that $\mu_A = s_A$ for every normalization, which answers Question 9.28.43 (Proposition 9.35.8). Then the case (Res-r) of Proposition 9.28.47 is empty (Proposition 9.35.9), and the odd tie of Section 9.32 reduces to a question on $Y$ alone (Proposition 9.35.11). We also compute, by Hahn series, the class behind Question 9.32.9 (Theorem 9.35.13).

The third direction is the inseparable step of Section 3.60 for every prime $p$. A necessary condition holds for every candidate coordinate with the partner $t_1$ (Theorem 9.35.31). A family of twisted candidates gives a coordinate that keeps $t_1$ in strict case (ii) (Theorems 9.35.33 and 9.35.34), and we give an explicit example for $p = 3$ (Example 9.35.35).

The section has six parts. Part A works in one frame. Part B treats $\mu_A$ and the resonance cases. Part C studies two frames at once and closes the four parameter family of Section 9.32 (Theorem 9.35.18). Part D studies a nine term family of steps in Setting H. Part E treats representatives of degree above $p$. Part F treats the twisted coordinate.

The section proves henselian rationality for the defect steps of one explicit family (Theorem 9.35.18). It does not prove T5-HR in any new cell, and it does not answer the widened question of Definition 9.28.26 in general. It refers to earlier sections only by number.

### Setting

We keep the setting of Sections 9.26, 9.28 and 9.32. The field $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $N_2 = h(k(x, t_1, t_2))$ and $B_2 = h(k(x, t_2))$. All fields lie in $\tilde\Omega$. Unless we say otherwise, they are henselian with the value group $\Gamma$ and the residue field $k$. The group $\Gamma$ is free, and for each $\gamma \in \Gamma$ there is a monomial $x^\gamma \in K_0$ with the value $\gamma$. We write $\wp(u) = u^p - u$, $[a]_B = a + \wp(B)$ and $s([a]_B) = \sup_{c \in B}\nu(a - \wp(c))$. For a polynomial $P$, $P^{[i]}$ is its Hasse derivative of order $i$.

Frames, weights, the numbers $\mu_P$, the sets $M(P)$, the indices $J(P)$, frame suprema $D_B(g)$, polynomial representatives and polynomial maximizers are as in Definition 9.32.1. Recall that $w_i(P) = \nu(P^{[i]}(W)) + i\lambda$ with $\lambda = \operatorname{dist}(W, B)$. There are two standard frames at the second level.

- $\mathcal{F}_2 = (N_1, N_2, t_2)$ with $\lambda_2 = \operatorname{dist}(t_2, N_1)$. It is a frame when (T) of Section 3.60 holds, that is, when $t_2$ is a t-element over $N_1$.
- $\mathcal{F}_1 = (B_2, N_2, t_1)$ with $\lambda_1 = \operatorname{dist}(t_1, B_2) = \operatorname{dist}(t_1, h(K_0))$. It is a frame when the pair $(t_1, t_2)$ is independent over $h(K_0)$ (Definition 9.28.38), by Lemma 9.28.39.

Setting H is the setting of Section 3.60: $t_1, t_2$ lie in the Hahn field $H$, and every field between $K_0$ and $H$ has the value group $\Gamma$ and the residue field $k$.

We use the following facts.

- (HD1) For a polynomial $C$, $(C^p)^{[i]} = 0$ if $p \nmid i$, and $(C^p)^{[pj]} = (C^{[j]})^p$.
- (Lucas) In $k$, $\binom{p^2}{p} = 0$, and $\binom{m}{i} = 0$ if $p \mid m$ and $p \nmid i$.
- (Imm) Let $L | B$ be immediate and $e \in L \setminus B$. Then some $b \in B$ has $\nu(e - b) > \nu(e)$. So $\operatorname{dist}(e, B) > \nu(e)$. In a frame, $\lambda > \nu(W)$.
- (Str) Let $(B, L, W)$ be a frame and $Q \in B[X]$ nonconstant. Then $\nu(Q(W)) < \mu_Q$.
- (Dist) Let $B$ be a field and $y_1, y_2 \in \tilde\Omega$ with $\operatorname{dist}(y_1, B) < \operatorname{dist}(y_2, B)$. Then $\operatorname{dist}(y_1 + y_2, B) = \operatorname{dist}(y_1, B)$. If $\operatorname{dist}(y_1, B)$ is not attained, then $\operatorname{dist}(y_1 + y_2, B)$ is not attained.
- (D-close) Let $B$ be a field and $e, e' \in \tilde\Omega$ with $\nu(e - e') > \operatorname{dist}(e, B)$. Then $\operatorname{dist}(e', B) = \operatorname{dist}(e, B)$. This is in the setting of Section 9.32.
- (Xi) Let $a_1, u \in B$ and $\vartheta = u^{1/p}$, and let $\delta$ and $\lambda$ be real numbers. Then $\nu(\vartheta + a_1) + \lambda \ge p(\delta + \lambda)$ if and only if $\nu(u + a_1^p) \ge p^2\delta + p(p - 1)\lambda$. Indeed, $(\vartheta + a_1)^p = u + a_1^p$, so $\nu(u + a_1^p) = p\nu(\vartheta + a_1)$.

*Proof of (Imm).* Since $L | B$ is immediate, there is $b_0 \in B$ with $\nu(b_0) = \nu(e)$, and there is $c \in B$ whose residue is the residue of $e/b_0$. Then $\nu(e - cb_0) > \nu(e)$. If $\operatorname{dist}(e, B)$ were at most $\nu(e)$, this would be false. In a frame, $W \notin B$, so $\lambda = \operatorname{dist}(W, B) > \nu(W)$. $\square$

*Proof of (Str).* By Proposition 9.26.6, $Q(W)$ is a t-element over $B$ with $\operatorname{dist}(Q(W), B) = \mu_Q$. The algebraic point test (Definition 9.26.2, part 3) at the point $0 \in B$ gives $\nu(Q(W) - 0) < \mu_Q$. $\square$

*Proof of (Dist).* Take $b' \in B$ with $\nu(y_2 - b') > \operatorname{dist}(y_1, B)$. This is possible because $\operatorname{dist}(y_2, B) > \operatorname{dist}(y_1, B)$. For $b \in B$ we have $\nu(y_1 - b) \le \operatorname{dist}(y_1, B) < \nu(y_2 - b')$, so $\nu(y_1 + y_2 - (b + b')) = \nu(y_1 - b)$. As $b$ runs over $B$, so does $b + b'$. So the two sets of values $\{\nu(y_1 + y_2 - b'') : b'' \in B\}$ and $\{\nu(y_1 - b) : b \in B\}$ are equal. They have the same supremum, and it is attained for one set exactly when it is attained for the other. $\square$

The proof of (Dist) uses only that $B$ is a subfield. So $y_1$ and $y_2$ can be any elements of $\tilde\Omega$, and $\vartheta = u^{1/p}$ is allowed.

We now name the numbers of a representative of degree at most $p$. Theorem 9.32.19 used them for $\delta$ not attained. Here we use them in all cases.

**Definition 9.35.1 (the numbers of a representative, obstruction, and two families).**

1. Let $(B, L, W)$ be a frame with $\lambda = \operatorname{dist}(W, B)$, and let $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$. Put $\vartheta = u^{1/p}$, $\delta = \operatorname{dist}(\vartheta, B) \in (-\infty, \infty]$, $\chi = p(\delta + \lambda)$ and $\xi = \nu(\vartheta + a_1) + \lambda$. For $b \in B$ put
$$F_b = a_0 + (a_1 + b)X + (u - b^p)X^p \in B[X].$$
2. The frame is *obstructed* for this representative if $\delta$ is finite, $\chi < 0$ and $\xi \ge \chi$. The obstruction is *attained* if $\delta$ is attained in $B$, and *unattained* otherwise.
3. The representative satisfies (Sm) if the class $[a_0]_L$ contains an element of value greater than $p(\delta + \nu(W))$. For example, (Sm) holds if $\delta$ is finite and $a_0 = 0$.
4. At the second level, assume (T) and let $(t_1, t_2)$ be independent over $h(K_0)$. A class $[g]_{N_2}$ is a *double unattained obstruction* if it has a representative of degree at most $p$ in $\mathcal{F}_1$ and one in $\mathcal{F}_2$, and both frames are obstructed for them with unattained obstructions.
5. The *nine term family* is the set of the elements
$$g = \sum_{i, j \in \{0, 1, p\}}c_{ij}t_1^it_2^j, \qquad c_{ij} \in h(K_0).$$
We write $a = c_{1p}$ and $b = c_{p1}$ for the coefficients of $t_1t_2^p$ and $t_1^pt_2$.

Status: a definition of this project, from the p5, p6 and p7 research notes, checked by the referee reports on them.

The polynomial $F_b$ has the derivatives $F_b^{[1]} = a_1 + b$ and $F_b^{[p]} = u - b^p = (\vartheta - b)^p$, and all its other derivatives of positive order are $0$, because $\binom{p}{i} = 0$ in $k$ for $0 < i < p$. Also $g - F_b(W) = b^pW^p - bW = \wp(bW)$, so $F_b(W) \in [g]_L$. If $\delta$ is finite, then $\vartheta \notin B$, so $\vartheta + a_1 \ne 0$ and $\xi$ is finite. Since $-a_1 \in B$, we have $\nu(\vartheta + a_1) \le \delta$, so
$$\xi \le \delta + \lambda = \chi/p,$$
with equality exactly when $\delta$ is attained at the point $-a_1$. In this notation Theorem 9.32.19 says: in an unattained obstruction, $D_B(g) = \chi$ is not attained, and $[g]_L$ contains no t-coordinate of $L$ over $B$.

### Part A. One frame and one representative of degree at most $p$

At the first level, Theorem 4.4.4 gives each defect class of $N_1$ a representative $f_1(t_1)$ with $M(f_1) = \{1\}$. The proof works because the base $h(K_0)$ is defectless, so the $p$-th roots of its elements have attained distances. In a frame with a base that is not defectless, the $p$-th root $\vartheta$ of the coefficient of $W^p$ can be badly approximated. This part measures how badly, and it decides every representative of degree at most $p$.

The first lemma bounds the approximation of a $p$-th root by the weights of odd index. Here "odd" means "prime to $p$".

**Lemma 9.35.2 (the odd weights bound $p$-th power approximation).** Let $(B, L, W)$ be a frame, let $U \in B[X]$, and let $c \in L$. Put $m = \min\{w_i(U) : i \ge 1, p \nmid i\}$, and assume that $m$ is finite. Then
$$\nu(U(W) - c^p) < m.$$
In particular, let $u = U(W)$ and $\vartheta = u^{1/p}$. Then
$$p\operatorname{dist}(\vartheta, L) = \sup_{c \in L}\nu(u - c^p) \le m.$$

Status: a result of this project from the p5 research notes, checked by the referee report on them.

Lean: `Singularity.T5FrameClassification.val_eval_sub_pow_lt` (tamnd/singularity-lean#1047) gives $\nu(U(W) - c^p) < w_i(U)$ for each $i \ge 1$ with $p \nmid i$ and $w_i(U)$ finite, so the first claim. The second claim is `Singularity.T5FrameClassification.nsmul_le_weight`, and `Singularity.T5FrameClassification.nsmul_val_sub_lt` is the form $p\nu(\vartheta - c) < w_i(U)$. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* By Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B$), there is $C \in B[X]$ with $p\nu(c - C(W)) > m$. Put $Q = U - C^p$. By (HD1), $Q^{[i]} = U^{[i]}$ for $p \nmid i$. So $w_i(Q) = w_i(U)$ for these $i$, and $Q$ is not constant, because some $U^{[i]}(W)$ with $p \nmid i$ is not $0$. By (Str), $\nu(Q(W)) < \mu_Q \le m$. Now
$$U(W) - c^p = Q(W) + (C(W)^p - c^p),$$
and the second term has the value $p\nu(C(W) - c) > m > \nu(Q(W))$. So $\nu(U(W) - c^p) = \nu(Q(W)) < m$. For the last claim, $\nu(u - c^p) = p\nu(\vartheta - c)$, and we take the supremum over $c \in L$. $\square$

The next theorem is the attained twin of Theorem 9.32.19. When $\delta$ is attained, the frame supremum is always attained, but the obstruction still excludes a t-coordinate when $\lambda \in \Gamma$.

**Theorem 9.35.3 (the inseparable obstruction when $\delta$ is attained).** Let $(B, L, W)$ be a frame, and let $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$. Use the numbers of Definition 9.35.1. Assume that $\delta$ is finite and attained, say $\nu(\vartheta - b_0) = \delta$ with $b_0 \in B$, and that $\chi < 0$.

0. $\delta \in \frac1p\Gamma \setminus \Gamma$, and $p\delta \in \Gamma \setminus p\Gamma$.
1. If $\xi < \chi$, then $F_{b_0}(W)$ is a t-coordinate of $L$ over $B$ in $[g]_L$ with the distance $\xi$, and $D_B(g) = \xi$ is attained.
2. If $\xi \ge \chi$, then $D_B(g) = \chi$, it is attained by $F_{b_0}(W)$, and $p \in M(F_{b_0})$. If moreover $\lambda \in \Gamma$, then $[g]_L$ contains no t-coordinate of $L$ over $B$, and no $V$ with $L = B(V)^h$.

So $D_B(g) = \min(\xi, \chi)$, and it is attained. If $\lambda \in \Gamma$, then $[g]_L$ contains a t-coordinate if and only if $\xi < \chi$.

Status: a result of this project from the p5 research notes, checked by the referee report on them. We use the repair on the scope of the t-coordinate exclusion from the report: it needs $\lambda \in \Gamma$.

Lean: `Singularity.T5FrameNormalization.not_value_of_attained`, `Singularity.T5FrameNormalization.frameSup_of_le_of_attained` and `Singularity.T5FrameNormalization.frameSup_eq_min_of_attained` (tamnd/singularity-lean#1003). Part 1 is `Singularity.T5FrameSuprema.frameSup_of_lt` (tamnd/singularity-lean#994), in this form: $D_B(g) = \xi$, it is attained, and $[g]_L$ contains $F_b(W)$ for some $b \in B$ with $M(F_b) = \{1\}$ and $\mu_{F_b} = \xi$. That $F_{b_0}(W)$ is a t-coordinate is not in Lean. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of the structure `IsFrame`. Part 0 has the hypothesis `hres` that the residue field is algebraically closed. The t-coordinate exclusion of part 2 is not in Lean.

*Proof.* (0) Since $\delta$ is finite, $\vartheta \notin B$, and $\nu(\vartheta - b) \le \delta$ for each $b \in B$. Assume that $\delta \in \Gamma$. Take a monomial $m \in K_0$ with $\nu(m) = \delta$. The residue field of $B(\vartheta)$ is algebraic over $k$, so it is $k$. So there is $c \in k$ with $\nu((\vartheta - b_0)/m - c) > 0$. Then $\nu(\vartheta - b_0 - cm) > \delta$, and $b_0 + cm \in B$. This contradicts the definition of $\delta$. So $\delta \notin \Gamma$. Also $p\delta = \nu(u - b_0^p) \in \Gamma$, and $p\delta \notin p\Gamma$ since $\delta \notin \Gamma$.

The normalization. For $b \in B$, the triple $(a_1 + b, u - b^p, \vartheta - b)$ gives the same class, the same $\delta$, $\chi$ and $\xi$, and the polynomial $F_b$. We take $b = b_0$. Then $w_p(F_{b_0}) = p\delta + p\lambda = \chi$.

(1) We have $\nu(\vartheta + a_1) = \xi - \lambda < \chi - \lambda = \delta + (p - 1)(\delta + \lambda) < \delta = \nu(\vartheta - b_0)$, because $\delta + \lambda = \chi/p < 0$. So $\nu(a_1 + b_0) = \nu((\vartheta + a_1) - (\vartheta - b_0)) = \xi - \lambda$, and $w_1(F_{b_0}) = \xi < \chi = w_p(F_{b_0})$. So $M(F_{b_0}) = \{1\}$. By Lemma 9.26.10, part 2, $F_{b_0}(W)$ is a t-coordinate of $L$ over $B$ with the distance $\xi$. Since $\xi < 0$, Proposition 9.32.3, part 3, gives $D_B(g) = \xi$.

(2) After the normalization $b_0 = 0$ we have $\nu(\vartheta) = \delta$. As in (1), $\chi - \lambda < \delta$. So
$$\nu(a_1) \ge \min(\nu(\vartheta + a_1), \nu(\vartheta)) \ge \min(\xi - \lambda, \delta) \ge \chi - \lambda,$$
that is,
$$\text{(N)} \qquad w_1(F_{b_0}) = \nu(a_1) + \lambda \ge \chi.$$

The lower bound. By (N) and $w_p(F_{b_0}) = \chi$, $\mu_{F_{b_0}} = \chi$ and $p \in M(F_{b_0})$. The polynomial $F_{b_0}$ is not constant, because $u \ne 0$. By Proposition 9.26.6, $\operatorname{dist}(F_{b_0}(W), B) = \chi$.

The upper bound. Let $e \in [g]_L$, say $e = g + \wp(c)$ with $c \in L$. Let $\Lambda > 0$, and take $C \in B[X]$ with $\nu(c - C(W)) > \Lambda$ (Lemma 9.26.10, part 1). Put $P = a_0 + a_1X + uX^p + C^p - C$. Then $\nu(e - P(W)) > \Lambda$. Assume that $w_i(P) > \chi$ for every $i \ge 1$. We first show that $w_p(C) > \chi$.

- If $\mu_C \ge 0$, then $w_p(C) \ge 0 > \chi$.
- If $\mu_C < 0$ and $h = J(C) \ge 2$, then by (HD1), $P^{[ph]} = (C^{[h]})^p - C^{[ph]}$, because $ph > p$. The first term has the weight $p\mu_C$, and the second term has a weight at least $\mu_C > p\mu_C$. So $w_{ph}(P) = p\mu_C$, and $p\mu_C > \chi$. Then $w_p(C) \ge \mu_C > \chi/p > \chi$.
- If $\mu_C < 0$ and $J(C) = 1$, then $P^{[1]} = a_1 - C^{[1]}$. So $w_1(P) > \chi$ and (N) give $w_1(C) \ge \chi$, that is, $\mu_C \ge \chi$. Since $M(C) = \{1\}$, $w_p(C) > \mu_C \ge \chi$.

Now $P^{[p]} = u + (C^{[1]})^p - C^{[p]}$ by (HD1). So
$$(\vartheta + C^{[1]}(W))^p = P^{[p]}(W) + C^{[p]}(W)$$
has a weight greater than $\chi$ at the index $p$, that is, $p\nu(\vartheta + C^{[1]}(W)) + p\lambda > \chi$, and $\nu(\vartheta + C^{[1]}(W)) > \delta$. But $C^{[1]}(W) \in L$, and by Lemma 9.32.18 the values $\nu(\vartheta - c')$ with $c' \in L$ are the values $\nu(\vartheta - b)$ with $b \in B$. Their maximum is $\delta$. This is a contradiction. So $w_i(P) \le \chi$ for some $i$. Then $P$ is not constant, and $\mu_P \le \chi < 0 < \Lambda$. By Proposition 9.26.6 and (D-close), $\operatorname{dist}(e, B) = \operatorname{dist}(P(W), B) = \mu_P \le \chi$. So $D_B(g) = \chi$, and $F_{b_0}(W)$ attains it.

No t-coordinate. Let $\lambda \in \Gamma$. By (0), $\chi = p\delta + p\lambda \in \Gamma \setminus p\Gamma$. Assume that $[g]_L$ contains a t-coordinate $W'$. By Proposition 9.32.3, part 3, $\operatorname{dist}(W', B) = D_B(g) = \chi < 0$, and every polynomial maximizer $F$ has $M(F) = \{1\}$, since $\chi \notin p\Gamma$. But $F_{b_0}$ is a polynomial maximizer with $p \in M(F_{b_0})$. This is a contradiction. An element $V$ with $L = B(V)^h$ would be a t-coordinate by Lemma 9.32.2, part 2. $\square$

Theorem 9.28.19 is a case of part 2 in the frame $\mathcal{F}_2$. There $u = \kappa_0$ has the value $\beta \notin p\Gamma$, so $\vartheta = \kappa_0^{1/p}$ has the value $\beta/p \notin \Gamma$, and $\delta = \beta/p$ is attained at $b = 0$. Part 1 of Theorem 9.28.19 ($a_1 = 0$, $M = \{p\}$) is the case $\xi > \chi$, and its part 2 ($M = \{1, p\}$) is the case $\xi = \chi$. So Theorem 9.35.3 is the frame form of Theorem 9.28.19 for representatives of degree $p$ ($w = S - b_1$ in the notation there), with any $\vartheta$ whose distance is attained, in either frame. Its t-coordinate exclusion needs $\lambda \in \Gamma$. In the data of Theorem 9.28.23, $\lambda_2 = 1/2$ is not in $\Gamma$, and there Theorem 9.28.19 says more than Theorem 9.35.3.

The next theorem classifies all cases. It contains Theorem 9.32.19, part 1, and Theorem 9.35.3, part 1, in its case (i).

**Theorem 9.35.4 (classification of a representative of degree at most $p$).** Let $(B, L, W)$ be a frame, and let $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$. Use the numbers of Definition 9.35.1.

0. Let $\delta = \infty$, that is, $\vartheta$ lies in the completion of $B$. If $\vartheta + a_1 \ne 0$, then $[g]_L$ contains a t-coordinate of $L$ over $B$ with the distance $\xi$. If $\vartheta + a_1 = 0$, then $\vartheta = -a_1 \in B$, and $[g]_L$ meets $B$.

Let $\delta$ be finite. Then exactly one of the following holds.

- (i) $\xi < \min(\chi, \chi/p)$. Then there are $b \in B$ with $\nu(\vartheta - b) > \nu(\vartheta + a_1)$ and $p(\nu(\vartheta - b) + \lambda) > \xi$. For each such $b$, $F_b(W)$ is a t-coordinate of $L$ over $B$ in $[g]_L$ with the distance $\xi$.
- (ii) $\chi > 0$ and $\xi = \chi/p$. Then $[g]_L$ contains $a_0 + (u + a_1^p)W^p$, and $[g]_L$ meets $B$.
- (iii) $\chi = 0$ and $\xi = 0$. Then $\delta$ is attained at $-a_1$, and $[g]_L$ contains $a_0 + (cW)^p$ with $c = \vartheta + a_1$ and $\nu(c) = \delta$. Also $D_B(g) \ge 0$.
- (iv) $\chi < 0$ and $\xi \ge \chi$. This is the obstruction of Definition 9.35.1, part 2.

Moreover, if $\chi > 0$ and $\xi > 0$, then $[g]_L$ meets $B$. In case (i) with $\xi > 0$, $[g]_L$ contains a t-coordinate and also meets $B$.

Status: a result of this project from the p5 and p6 research notes, checked by the referee reports on them. We use the remark on part 0 from the report on the p6 notes: if $\vartheta + a_1 = 0$, then $\vartheta \in B$.

Lean: `Singularity.T5FrameNormalization.exists_dominant_of_nonneg` and `Singularity.T5FrameNormalization.meets_of_pos` (tamnd/singularity-lean#1003), and `Singularity.T5FrameSuprema.frameSup_of_lt` (tamnd/singularity-lean#994). The first is case (i) for $\chi \ge 0$ and $\xi < 0$, and the third is case (i) for $\chi < 0$. In these cases Lean gives some $b \in B$ such that $F_b(W)$ lies in $[g]_L$, with $M(F_b) = \{1\}$ and $\mu_{F_b} = \xi$. That $F_b(W)$ is a t-coordinate needs Lemma 9.26.10, part 2, which is not in Lean. The second is the sentence for $\chi > 0$ and $\xi > 0$. It has the hypothesis `hhens` that the elements of positive value lie in $\wp(L)$, which is Lemma 4.2.19. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`. The rest of the theorem is not in Lean.

*Proof.* Let $\delta$ be finite. We showed after Definition 9.35.1 that $\xi \le \chi/p$, with equality exactly when $-a_1$ attains $\delta$.

The cases are exhaustive and disjoint. If $\chi > 0$, then $\chi/p < \chi$, and either $\xi < \chi/p$, which is (i), or $\xi = \chi/p$, which is (ii). If $\chi = 0$, then either $\xi < 0$, which is (i), or $\xi = 0$, which is (iii). If $\chi < 0$, then $\chi < \chi/p$, and either $\xi < \chi$, which is (i), or $\chi \le \xi \le \chi/p$, which is (iv).

(i) In each subcase $\xi < \chi/p$, so $\nu(\vartheta + a_1) < \delta$. Also $\chi > \xi$: if $\chi > 0$, then $\chi > \chi/p > \xi$, and if $\chi \le 0$, then $\xi < \chi$ by the case. The values $\nu(\vartheta - b)$ with $b \in B$ have the supremum $\delta$, and $p(\delta + \lambda) = \chi > \xi$. So some $b \in B$ has $\nu(\vartheta - b) > \nu(\vartheta + a_1)$ and $p(\nu(\vartheta - b) + \lambda) > \xi$. For such $b$, $\nu(a_1 + b) = \nu((\vartheta + a_1) - (\vartheta - b)) = \nu(\vartheta + a_1)$, so $w_1(F_b) = \xi$, and $w_p(F_b) = p\nu(\vartheta - b) + p\lambda > \xi$. All other derivatives of $F_b$ vanish, so $M(F_b) = \{1\}$. Lemma 9.26.10, part 2, is Lemma 4.5.10 over $B$. Its only hypothesis is $\beta_1 + \lambda < \beta_i + i\lambda$ for the indices $i \ge 2$ with a nonzero derivative, and it has no sign condition. So $F_b(W)$ is a t-coordinate with the distance $\mu_{F_b} = \xi$. It lies in $[g]_L$ because $g - F_b(W) = \wp(bW)$.

(ii) Here $-a_1$ attains $\delta$, so $b = -a_1$ is allowed in $F_b$. Since $(-a_1)^p = -a_1^p$ in characteristic $p$ (also for $p = 2$), $F_{-a_1} = a_0 + (u + a_1^p)X^p$. Here $u + a_1^p = (\vartheta + a_1)^p$ has the value $p\delta$. The polynomial $Q = (u + a_1^p)X^p$ is not constant, and its only nonzero derivative of positive order is $Q^{[p]} = u + a_1^p$. So $\mu_Q = p\delta + p\lambda = \chi > 0$, and $\operatorname{dist}(Q(W), B) = \chi > 0$ by Proposition 9.26.6. Take $b' \in B$ with $\nu(Q(W) - b') > 0$. By Lemma 4.2.19, $Q(W) - b' \in \wp(L)$. So $a_0 + b' \in [g]_L \cap B$.

(iii) As in (ii), $[g]_L$ contains $F_{-a_1}(W) = a_0 + (u + a_1^p)W^p = a_0 + (cW)^p$ with $c = \vartheta + a_1$ and $\nu(c) = \delta$. The polynomial $F_{-a_1}$ is not constant, and $\mu_{F_{-a_1}} = \chi = 0$. So $\operatorname{dist}(F_{-a_1}(W), B) = 0$ by Proposition 9.26.6, and $D_B(g) \ge 0$.

(0) If $\vartheta \in B$, then $F_\vartheta = a_0 + (a_1 + \vartheta)X$ is linear. If $a_1 + \vartheta \ne 0$, then $M(F_\vartheta) = \{1\}$ and $w_1(F_\vartheta) = \xi$, so $F_\vartheta(W)$ is a t-coordinate with the distance $\xi$. If $a_1 + \vartheta = 0$, then $g - \wp(\vartheta W) = a_0 \in B$. Let $\vartheta$ lie in the completion of $B$ but not in $B$. Then $\vartheta + a_1 \ne 0$, because $a_1 \in B$. Take $b \in B$ with $\nu(\vartheta - b) > \nu(\vartheta + a_1)$ and $p(\nu(\vartheta - b) + \lambda) > \xi$. As in (i), $F_b(W)$ is a t-coordinate with the distance $\xi$.

The last sentence. Let $\chi > 0$ and $\xi > 0$. Then we are in case (0), (i) or (ii). In case (ii) the class meets $B$. In cases (0) and (i), $[g]_L$ contains a t-coordinate $V$ with $\operatorname{dist}(V, B) = \xi > 0$, or it meets $B$. Take $b' \in B$ with $\nu(V - b') > 0$. By Lemma 4.2.19, $V - b' \in \wp(L)$, so $b' \in [g]_L$. $\square$

So the cases (i) and (ii) cover the boundary of the obstruction except one point. The case $\chi \ge 0$, $\xi \ge 0$ with a zero splits as follows: $\xi = 0 < \chi$ lies in case (i), with a t-coordinate of distance $0$, and only the point $\chi = \xi = 0$ is new. That point is case (iii), and the next lemma shows that it is rare.

**Lemma 9.35.5 (the point $\chi = \xi = 0$).** In case (iii) of Theorem 9.35.4:

1. $\lambda \in \frac1p\Gamma \setminus \Gamma$. So case (iii) is empty when $\lambda \in \Gamma$.
2. $p(\delta + \nu(W))$ is negative and lies in $\Gamma \setminus p\Gamma$.
3. If the class $[a_0]_L$ contains an element of value greater than $p(\delta + \nu(W))$, that is, if (Sm) holds, then $[g]_L$ is a ramified class, and $\wp(\theta) = g$ is not a defect step over $L$.
4. Let $\wp(\theta) = g$ be a defect step over $L$ in case (iii), and put $r = p(\delta + \nu(W))$. Then $[a_0]_L$ is a defect class with supremum at most $r$, or $[a_0]_L$ is ramified with the largest value exactly $r$. If $[a_0]_L$ is a defect class with supremum less than $r$, then $[g]_L$ has the same set of values as $[a_0]_L$.

Status: a result of this project from the p6 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The distance $\delta$ is finite and attained. The proof of Theorem 9.35.3, part 0, uses only this, so $\delta \notin \Gamma$ and $p\delta \in \Gamma$. Then $\chi = 0$ gives $\lambda = -\delta \in \frac1p\Gamma \setminus \Gamma$.

(2) The value $\nu(W)$ lies in $\Gamma$, so $p(\delta + \nu(W)) \in \Gamma \setminus p\Gamma$. By (Imm), $\nu(W) < \lambda$, so $p(\delta + \nu(W)) < p(\delta + \lambda) = \chi = 0$.

(3) Let $a'_0 \in [a_0]_L$ with $\nu(a'_0) > r$. Then $[g]_L$ contains $a'_0 + (cW)^p$, and this element has the value $r$. This value is negative and not in $p\Gamma$. A defect class has all its values in $p\Gamma$ (Lemma 9.28.1, part 3). A trivial class has no element of negative value outside $p\Gamma$ (Lemma 9.28.1, part 4). So $[g]_L$ is ramified.

(4) The first claim is the contrapositive of (3), with Lemma 9.28.1, part 3. A trivial class $[a_0]_L$ contains $0$, so it falls under (3). A ramified class $[a_0]_L$ whose largest value is greater than $r$ falls under (3). If its largest value is less than $r$, then each element of $[g]_L = [a_0]_L + (cW)^p$ has the value of its part in $[a_0]_L$, so $[g]_L$ is ramified. A defect class with supremum greater than $r$ falls under (3). For the last claim, each $e \in [a_0]_L$ has $\nu(e) < r$, so $\nu(e + (cW)^p) = \nu(e)$. $\square$

The argument of part 3 also works for the attained obstruction.

**Lemma 9.35.6 (attained obstructions with a small constant term are ramified).** In Theorem 9.35.3, part 2 ($\delta$ attained, $\chi < 0$, $\xi \ge \chi$), assume (Sm). Then $[g]_L$ contains an element of the value $p\delta + p\nu(W)$. This value is negative and lies in $\Gamma \setminus p\Gamma$. So $[g]_L$ is a ramified class, and $\wp(\theta) = g$ is not a defect step over $L$.

Status: a result of this project from the p5 and p6 research notes, checked by the referee reports on them. The p5 notes assume $\nu(a_0) > p\delta + p\nu(W)$. The form with (Sm) is from the p6 notes, and the report on them checked it.

This statement is not in Lean.

*Proof.* Let $a'_0 \in [a_0]_L$ with $\nu(a'_0) > p\delta + p\nu(W)$, and consider the element $e = a'_0 + (a_1 + b_0)W + (u - b_0^p)W^p$ of $[g]_L$. The last term has the value $p\delta + p\nu(W)$. For the middle term, $\nu(a_1 + b_0) \ge \min(\nu(\vartheta + a_1), \nu(\vartheta - b_0)) \ge \min(\chi - \lambda, \delta)$, with $\chi - \lambda = p\delta + (p - 1)\lambda$. Now

- $p\delta + (p - 1)\lambda + \nu(W) > p\delta + p\nu(W)$, because $\lambda > \nu(W)$ by (Imm);
- $\delta + \nu(W) > p\delta + p\nu(W)$, because $(p - 1)(\delta + \nu(W)) < (p - 1)(\delta + \lambda) < 0$.

So $\nu(e) = p\delta + p\nu(W) < p(\delta + \lambda) = \chi < 0$. This value lies in $\Gamma \setminus p\Gamma$ by Theorem 9.35.3, part 0, because $\nu(W) \in \Gamma$. As in Lemma 9.35.5, part 3, Lemma 9.28.1, parts 3 and 4, show that $[g]_L$ is ramified. $\square$

The steps of Theorem 9.28.23 and Example 9.28.46 are attained obstructions in $\mathcal{F}_2$ with $a_0 = t_1$ of the very negative value $-p\sqrt2$. So (Sm) fails there, and Lemma 9.35.6 does not apply, as it must not: they are defect steps.

We collect the results of this part for a defect step.

**Corollary 9.35.7 (what is left for representatives of degree at most $p$).** Let $\wp(\theta) = g$ be a defect step over $L$, and let $(B, L, W)$ be a frame in which $[g]_L$ has a representative $a_0 + a_1W + uW^p$ with (Sm). Then at least one of the following holds, and (c) excludes (a) and (b).

- (a) $[g]_L$ contains a t-coordinate of $L$ over $B$ (Theorem 9.35.4, case (i)).
- (b) $[g]_L$ meets $B$ (Theorem 9.35.4, case (ii)).
- (c) The frame is obstructed with an unattained obstruction. Then $D_B(g) = \chi$ is not attained, and $[g]_L$ contains no t-coordinate of $L$ over $B$ (Theorem 9.32.19, part 2).

The cases (a) and (b) can hold together: in case (i) of Theorem 9.35.4 with $\xi > 0$, the class contains a t-coordinate and meets $B$. Under (Sm), $\delta$ is finite, so case (0) of Theorem 9.35.4 does not occur.

At the second level, assume (T), Setting H, and that $(t_1, t_2)$ is independent over $h(K_0)$. Apply the first part in $\mathcal{F}_1$ and in $\mathcal{F}_2$. If $[g]_{N_2}$ has representatives of degree at most $p$ with (Sm) in both frames, then (Alt3) holds with the partner $t_1$ or $t_2$, or (Alt1') holds and so (a) of Theorem 9.28.27 holds, or $[g]_{N_2}$ is a double unattained obstruction.

Status: a result of this project from the p6 research notes, checked by the referee report on them. We use the repair of the report: the notes claimed "exactly one" of (a), (b) and (c), and the report showed that (a) and (b) can overlap. We also use its remark that Setting H is needed for the step from (Alt1') to (a).

This statement is not in Lean.

*Proof.* Since (Sm) asks for a value greater than $p(\delta + \nu(W))$, $\delta$ is finite. By Theorem 9.35.4, we are in one of the cases (i) to (iv). Case (i) gives (a), and case (ii) gives (b). In case (iii), Lemma 9.35.5, part 3, makes $[g]_L$ ramified. In case (iv) with an attained obstruction, Lemma 9.35.6 makes $[g]_L$ ramified. Both contradict the defect hypothesis. Case (iv) with an unattained obstruction is (c), by Theorem 9.32.19, part 2.

In (c) no t-coordinate lies in $[g]_L$. Indeed, its distance would be at most $D_B(g) = \chi < 0$, and Proposition 9.32.3, part 3, would make $D_B(g)$ attained. Also $[g]_L$ does not meet $B$, since $D_B(g) = \chi$ is finite (Proposition 9.32.3, part 2). So (c) excludes (a) and (b).

At the second level, (a) in $\mathcal{F}_1$ gives (Alt3) with the partner $t_2$, and (a) in $\mathcal{F}_2$ gives (Alt3) with the partner $t_1$, by Lemma 9.32.2, part 4. Case (b) in $\mathcal{F}_2$ is (Alt1') for the pair $(t_1, t_2)$, and case (b) in $\mathcal{F}_1$ is (Alt1') for the pair $(t_2, t_1)$. In Setting H, Theorem 9.28.27 turns (Alt1') into (a) of that theorem. If neither frame gives (a) or (b), both are in (c). $\square$

So, for representatives of degree at most $p$ with small constant terms, a counterexample to (Alt3) with the standard partners must be a double unattained obstruction. Part C shows that such an obstruction needs a coefficient whose $p$-th root is approximated strictly worse than the bound of Lemma 9.35.2. A step that violates (Sm) in a frame, as the steps of Theorem 9.28.23 do in $\mathcal{F}_2$, is not covered.

### Part B. The number $\mu_A$ and the resonance cases

Proposition 9.28.47 splits a defect step $\wp(\theta) = g = A + Y$ with a first level defect part into three cases: (Res-r), (Res-d) and (Y-dom). The split uses the number $\mu_A$ of a normalization of $[A]_{N_1}$, and Question 9.28.43 asks whether $\mu_A$ depends on the normalization. In this part we show that $\mu_A = s_A$ always. Then (Res-r) is empty, and the remaining cases are statements on the suprema of the two classes.

Setting B. We use the setting of Lemma 9.28.42 and Propositions 9.28.45 and 9.28.47. So $\lambda_1 < \infty$, $[A]_{N_1}$ is a defect class with the supremum $s_A$, and $(c_0, f_1)$ is a normalization: $A - \wp(c_0) = f_1(t_1)$ with $f_1 \in h(K_0)[X]$ and $M(f_1) = \{1\}$, where the weights are taken at $t_1$ with $\lambda_1$, and $\mu_A = w_1(f_1)$. When the pair $(t_1, t_2)$ is independent over $h(K_0)$, we also use Setting B of Section 9.32: $\wp(\theta) = g = A + Y$ is a defect step over $N_2$, (R') fails, $a_0 = f_1(t_1)$, $D_Y = D_{B_2}(Y)$ and $D_g = D_{B_2}(g)$.

**Proposition 9.35.8 ($\mu_A = s_A$).** For each defect class $[A]_{N_1}$ and each normalization, $\mu_A = s_A$. In particular $\mu_A$ does not depend on the normalization. Equivalently, with $\zeta' = \zeta - c_0$ as in Lemma 9.28.42, $\operatorname{dist}(\zeta', N_1) = \operatorname{dist}(\zeta', h(K_0))$.

Status: a result of this project from the p5 research notes, checked by the referee report on them. It answers both parts of Question 9.28.43.

Lean: `Singularity.T5FrameNormalization.isLUB_classValSet` and `Singularity.T5FrameNormalization.minWeight_eq_of_normalizations` (tamnd/singularity-lean#1003). The hypothesis `hpδ` is Lemma 9.28.42, part 1, and the hypothesis `hdef` is Lemma 9.28.1, part 3. The Lean normalization asks only $1 \in M(f_1)$. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* By Lemma 9.28.42, parts 2 and 3, $\mu_A \le s_A$ and $\mu_A \le 0$. A defect class has only negative values (Lemma 9.28.1, part 3), so $s_A \le 0$. If $\mu_A = 0$, then $s_A \le 0 = \mu_A$, and we are done.

Let $\mu_A < 0$. The triple $(h(K_0), N_1, t_1)$ is a frame: $t_1$ is a t-element over $h(K_0)$ with the finite distance $\lambda_1$, and $N_1 = h(K_0(t_1))$ is immediate over $h(K_0)$. Since $M(f_1) = \{1\}$, Lemma 9.26.10, part 2, makes $W' = f_1(t_1)$ a t-coordinate of $N_1$ over $h(K_0)$ with $\operatorname{dist}(W', h(K_0)) = \mu_A < 0$. The element $W'$ lies in $[A]_{N_1}$. By Proposition 9.32.3, part 3, $D_{h(K_0)}(A) = \mu_A$, so each $e \in [A]_{N_1}$ has $\operatorname{dist}(e, h(K_0)) \le \mu_A$. Since $0 \in h(K_0)$, $\nu(e) \le \operatorname{dist}(e, h(K_0)) \le \mu_A$. We take the supremum over $e$ and get $s_A \le \mu_A$. So $s_A = \mu_A$.

For the last sentence, $s_A = p\operatorname{dist}(\zeta', N_1)$ and $\mu_A = p\operatorname{dist}(\zeta', h(K_0))$, by the proof of Lemma 9.28.42, parts 1 and 3. $\square$

Lemma 9.28.42, part 4, is the case $A = t_1$. From now on we write $s_A$ for $\mu_A$.

**Proposition 9.35.9 ((Res-r) never occurs).** In Proposition 9.28.47, let $(t_1, t_2)$ be independent over $h(K_0)$, let $\wp(\theta) = g = A + Y$ be a defect step over $N_2$, and let (R') fail for the normalization. Then each $e \in [Y]_{N_2}$ satisfies
$$\nu(e) < \operatorname{dist}(e, B_2) \le \mu_A.$$
So the case (Res-r) of Proposition 9.28.47 is empty for every $A$ and every normalization. Only (Res-d), with $s_Y = s_A$, and (Y-dom), with $s_Y < s_A$, remain.

Status: a result of this project from the p5 research notes, checked by the referee report on them.

Lean: `Singularity.T5FrameNormalization.val_lt_and_isLUB_le` and `Singularity.T5FrameNormalization.resR_empty` (tamnd/singularity-lean#1003), with `Singularity.T5FrameNormalization.val_lt_of_not_R'`, `Singularity.T5FrameNormalization.not_exists_val_eq` and `Singularity.T5FrameNormalization.isLUB_classValSet_le`. The hypothesis `himm` is (Imm). The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* By Proposition 9.28.47, $[Y]_{N_2}$ does not meet $B_2$. So each $e \in [Y]_{N_2}$ lies in $N_2 \setminus B_2$. The triple $(B_2, N_2, t_1)$ is a frame by Lemma 9.28.39, so $N_2 | B_2$ is immediate, and (Imm) gives $\nu(e) < \operatorname{dist}(e, B_2)$. Since (R') fails, $\operatorname{dist}(e, B_2) \le \mu_A$. In (Res-r) the class $[Y]_{N_2}$ would contain an element $e$ of the largest value $\gamma = \mu_A$. This contradicts $\nu(e) < \mu_A$. $\square$

So Proposition 9.32.5, parts 2 and 3, which describe (Res-r), are vacuous. The odd tie problem does not come from (Res-r). It still comes from case (iii) of Proposition 9.32.6. In (Res-d) we have $D_Y = \mu_A = s_A$: $D_Y \le \mu_A$ because (R') fails, and $D_Y \ge \sup_e\nu(e) = s_Y = \mu_A$. So (Res-d) is never in case (i) of Proposition 9.32.6.

**Corollary 9.35.10 (the open cases with a first level defect part).** In the setting of Proposition 9.35.9, put $D_Y = D_{B_2}(Y)$ and $D_g = D_{B_2}(g)$.

1. (Res-d), that is, $s_Y = s_A$ and so $D_Y = s_A$. Exactly one of the following holds.
   - (Res-d.a) $D_g = s_A$, and it is attained. If $\lambda_1 \in \Gamma$, $s_A < 0$ and $s_A \in p\Gamma$, then (Alt3) holds with the partner $t_2$. If $s_A \notin p\Gamma$, this is the odd tie problem of Proposition 9.32.3, part 5.
   - (Res-d.b) $D_Y = s_A$, and it is not attained. Then $D_g = s_A$ is not attained, and neither $[g]_{N_2}$ nor $[Y]_{N_2}$ contains a $V$ with $N_2 = h(k(x, t_2, V))$.
   - (Res-d.c) $D_g > s_A$.

   The case (Res-d.c) contains every defect step whose class has a supremum greater than $s_A$.
2. (Y-dom), that is, $s_Y < s_A$. Exactly one of the following holds.
   - (i) $D_Y < s_A$. Then (Alt3) with the partner $t_2$ holds for $g$ if and only if it holds for $Y$.
   - (ii) $D_Y = s_A$, and it is not attained. Then the partner $t_2$ is excluded. Under (T), the partner $t_1$ question for $g$ is the same question for $Y$.
   - (iii) $D_Y = s_A$, and it is attained.
3. Case (ii) of (Y-dom) contains defect steps for every $p$ (Theorem 9.35.13).

Status: a result of this project from the p5 research notes, checked by the referee report on them. We use the repairs of the report: (Res-d.a) needs $s_A < 0$ for the partner $t_2$, and (Y-dom), case (ii), needs (T) for the reduction to $Y$ with the partner $t_1$.

This statement is not in Lean.

*Proof.* The trichotomies are Proposition 9.32.6 and Theorem 9.32.7 with $\mu_A = s_A$ (Proposition 9.35.8). Their proofs use $A = t_1$ only through the value $-p$, which we replace by $s_A$. In (Res-d.a), $[g]_{N_2}$ is a defect class with an attained frame supremum $s_A < 0$ in $p\Gamma$, and $\lambda_1 \in \Gamma$. So Proposition 9.32.3, part 5, gives a t-coordinate in $[g]_{N_2}$, and Proposition 9.28.44 gives (Alt3) with the partner $t_2$. Both results need a negative frame supremum, which is why we assume $s_A < 0$. In case (ii) of (Y-dom), the reduction to $Y$ uses the frame $(N_1, N_2, t_2)$, so it needs (T). It is the last paragraph of Proposition 9.32.6.

For the last claim of part 1, let $s([g]_{N_2}) > s_A$. By Lemma 9.28.3, part 3, $[A]_{N_2}$ is a defect class with the supremum $s_A$, so its values lie below $s_A$ and are cofinal in $s_A$. Take $e_0 \in [g]_{N_2}$ with $\nu(e_0) > s_A$. Each element of $[Y]_{N_2}$ has the form $e_0 - a$ with $a \in [A]_{N_2}$, and $\nu(e_0 - a) = \nu(a)$. So $s_Y = s_A$. Now (R') fails as in the proof of Proposition 9.32.8: the element $f_1(t_1)$ is a t-coordinate of $N_2$ over $B_2$ with the distance $s_A$, so Proposition 9.32.3, part 3, gives $\operatorname{dist}(a, B_2) \le s_A$ for $a \in [A]_{N_2}$, and (D-add) of Section 9.32 gives $\operatorname{dist}(e_0 - a, B_2) = \operatorname{dist}(a, B_2)$. Finally $D_g \ge \operatorname{dist}(e_0, B_2) \ge \nu(e_0) > s_A$. Part 3 is Theorem 9.35.13 below. $\square$

At the tie $D_g = s_A$ in case (iii), the first level part is invisible.

**Proposition 9.35.11 (transfer at the tie).** In case (iii) of Proposition 9.32.6 ($D_Y = \mu_A$, attained), assume that $D_g = \mu_A < 0$. Then $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_2$ if and only if $[Y]_{N_2}$ does. If it does, then (Alt3) holds with the partner $t_2$.

Status: a result of this project from the p6 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* First we show: a class with a negative frame supremum $D$ contains a t-coordinate of $N_2$ over $B_2$ if and only if it has a polynomial representative $F$ with $M(F) = \{1\}$, and then $\mu_F = D$. If $M(F) = \{1\}$, then $F(t_1)$ is a t-coordinate by Lemma 9.26.10, part 2. Conversely, let $W'$ be a t-coordinate in the class. By Lemma 9.26.10, part 3 (Lemma 4.5.11 over $B_2$), there is $\varepsilon$ such that each $F \in B_2[X]$ with $\nu(W' - F(t_1)) > \varepsilon$ has $M(F) = \{1\}$ and $\mu_F = \operatorname{dist}(W', B_2)$. By Lemma 9.26.10, part 1, we can take such an $F$ with $\nu(W' - F(t_1)) > \max(\varepsilon, 0)$. Then $W' - F(t_1) \in \wp(N_2)$ by Lemma 4.2.19, so $F$ is a polynomial representative. By Proposition 9.32.3, part 3, $\mu_F = \operatorname{dist}(W', B_2) = D$.

Let $F_Y$ be a polynomial representative of $[Y]_{N_2}$ with $M(F_Y) = \{1\}$ and $\mu_{F_Y} = D_Y = \mu_A$. Put $F = f_1 + F_Y$. Then $F(t_1) = a_0 + F_Y(t_1) \in [g]_{N_2}$. For $i \ge 2$, $w_i(f_1) > \mu_A$ and $w_i(F_Y) > \mu_A$, so $w_i(F) > \mu_A$. Also $w_1(F) \ge \mu_A$. If $F$ is constant, then $F(t_1) \in B_2$ and $D_g = \infty$. If $F$ is not constant and $w_1(F) > \mu_A$, then $\mu_F > \mu_A$, and $\operatorname{dist}(F(t_1), B_2) = \mu_F > \mu_A$ by Proposition 9.26.6, so $D_g > \mu_A$. Both contradict $D_g = \mu_A$. So $w_1(F) = \mu_A$, $M(F) = \{1\}$, and $F(t_1)$ is a t-coordinate.

The converse is the same argument with $F_g - f_1$, where $F_g$ is a polynomial representative of $[g]_{N_2}$ with $M(F_g) = \{1\}$ and $\mu_{F_g} = \mu_A$. It uses that $[Y]_{N_2}$ does not meet $B_2$ (Proposition 9.28.47) and that $D_Y = \mu_A$. A t-coordinate $V$ in $[g]_{N_2}$ gives $N_2 = h(k(x, t_2, V))$, and (Alt3) by Theorem 9.28.27. $\square$

So the odd tie problem for $g$ in case (iii) of Proposition 9.32.6, with $D_g = \mu_A < 0$, is the odd tie problem for $Y$. For $Y$ of degree at most $p$ in $\mathcal{F}_1$, Part A decides it.

**Corollary 9.35.12 (no odd tie for $Y$ of degree at most $p$).** Assume that $[Y]_{N_2}$ has a representative $a'_0 + a'_1t_1 + u't_1^p$ in $\mathcal{F}_1$, with $a'_0, a'_1, u' \in B_2$ and (Sm).

1. If $D_Y$ is attained (case (iii) of Proposition 9.32.6) and $D_g = \mu_A < 0$, then $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_2$, and (Alt3) holds with the partner $t_2$. This holds whether or not $\mu_A \in p\Gamma$, and it needs neither $\lambda_1 \in \Gamma$ nor $s_A \in p\Gamma$.
2. In cases (i) and (ii) of Proposition 9.32.6, either $[Y]_{N_2}$ contains a t-coordinate over $B_2$, or $Y$ is an unattained obstruction in $\mathcal{F}_1$. In the first case $D_Y$ is attained, so we are in case (i), and $[g]_{N_2}$ contains a t-coordinate as well. In the second case the partner $t_2$ is excluded for $g$, and, under (T), the partner $t_1$ question for $g$ is the same question for $Y$ in $\mathcal{F}_2$.

Status: a result of this project from the p6 research notes, checked by the referee report on them. We use the repair of the report on the scope of the conclusion, stated after the proof.

This statement is not in Lean.

*Proof.* By Proposition 9.28.47 and Proposition 9.35.9, $[Y]_{N_2}$ is a defect class that does not meet $B_2$. Apply the first part of Corollary 9.35.7 to $Y$ in $\mathcal{F}_1$. Case (b) is excluded, so (a) or (c) holds. In (c), $D_Y$ is not attained, and this excludes case (iii). So in case (iii) we are in (a), and Proposition 9.35.11 moves the t-coordinate to $[g]_{N_2}$.

For part 2, (a) or (c) holds again. In (a), let $e$ be a t-coordinate in $[Y]_{N_2}$ with $\mu' = \operatorname{dist}(e, B_2)$. If $\mu' > 0$, Lemma 4.2.19 would make $[Y]_{N_2}$ meet $B_2$, which is excluded. If $\mu' = 0$, then $D_Y \le 0$, since otherwise $[Y]_{N_2}$ meets $B_2$ (Proposition 9.32.3, part 2), so $D_Y = 0$ is attained at $e$. If $\mu' < 0$, Proposition 9.32.3, part 3, gives $D_Y = \mu'$, attained. In case (i) of Proposition 9.32.6, $[g]_{N_2}$ contains a t-coordinate if $[Y]_{N_2}$ does. In (c), $[Y]_{N_2}$ contains no t-coordinate over $B_2$. In case (i) of Proposition 9.32.6, $[g]_{N_2}$ then contains none either, and in case (ii) it contains none by that proposition. So the partner $t_2$ is excluded by Lemma 9.32.2, part 4. Under (T), the last paragraph of Proposition 9.32.6 makes the partner $t_1$ question for $g$ the same question for $Y$. $\square$

The scope of this result is limited. For representatives of degree at most $p$ in $\mathcal{F}_1$ whose $\delta$ is attained, the odd tie cannot occur in a defect class with (Sm): Theorem 9.35.3, part 2, and Theorem 9.28.19 give attained frame suprema with $p \in M(F)$ and no t-coordinate, and Lemma 9.35.6 with (Sm) shows that a defect class cannot carry them. Nothing is claimed for representatives of higher degree or with $\delta$ not attained.

We now turn to Question 9.32.9. Its data are those of Proposition 9.32.23: any prime $p$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $\sigma = x_1^{-2}s$ and $t_1 = \wp(\sigma)$ as in Proposition 4.4.5, so $\nu(\sigma) = -\sqrt2$, $\nu(t_1) = -p\sqrt2$ and $\lambda_1 = -p$, not attained. Also $t_2 = t_\kappa$ is as in Lemma 9.28.22 with $\zeta_i \in p\Gamma$, $\zeta_1 = -p$, the limit $0$ and a generic $\kappa \notin X$. So (T) holds, $\lambda_2 = 0$ and $\nu(t_2) = -p$. Put $\tau_1 = t_2^{1/p} \in H$, $c = x_1^{p - 1}$, $\vartheta = c\tau_1$ and $Y = c^pt_2t_1^p = (\vartheta t_1)^p$. Then $\nu(\tau_1) = -1$, $\nu(\vartheta) = p - 2$, and $\operatorname{dist}(\tau_1, B_2) = 0$ is not attained (proof of Proposition 9.32.23). We call these the data (S1). All these elements lie in the Hahn field $H$, and $K_0 \subseteq N_2 \subseteq H$.

In (S1), $\operatorname{dist}(\sigma, N_2) = -1$, and it is not attained. This is Lemma 9.28.14, last sentence, since $t_2$ is a t-element over $N_1$. Equivalently, it is Lemma 9.32.18 in the frame $(N_1, N_2, t_2)$, since $\sigma$ is algebraic over $N_1$.

**Theorem 9.35.13 (the class of $Y$ is a defect class with the supremum $p(p - 1) - p^2\sqrt2$).** Take the data (S1), for any prime $p$.

1. $\operatorname{dist}(\vartheta t_1, N_2) = p - 1 - p\sqrt2$, and it is not attained.
2. $[Y]_{N_2}$ is a defect class, $\wp(X) = Y$ is a defect step over $N_2$, and $s_Y = p(p - 1) - p^2\sqrt2 < -p$.
3. $g = t_1 + Y$ gives a defect step over $N_2$ with $s([g]_{N_2}) = s_Y$.
4. For $A = t_1$ ($s_A = -p$), $g$ is in (Y-dom), case (ii): $s_Y < -p = D_Y$, and $D_Y$ is not attained. The step $\wp(\theta) = g$ is decided by the partner $t_1$.

So the step of Proposition 9.32.23 does not answer Question 9.32.9 in its literal form, since $s_Y < -p$. It shows that case (ii) of (Y-dom) contains defect steps for every $p$.

Status: a result of this project from the p5 research notes, checked by the referee report on them. We use the repair of the citation for $\operatorname{dist}(\sigma, N_2)$ from the report.

This statement is not in Lean.

*Proof.* Write $f = \vartheta t_1$. Then $\nu(f) = p - 2 - p\sqrt2 < 0$, and $Y = f^p = \wp(f) + f$.

(1) Multiplication by a nonzero element of $N_2$ maps $N_2$ onto itself, so $\operatorname{dist}(f, N_2) = \nu(c) + \nu(t_1) + \operatorname{dist}(\tau_1, N_2)$, and attainment is kept. In the frame $(B_2, N_2, t_1)$ the element $\tau_1$ is algebraic over $B_2$, and $\operatorname{dist}(\tau_1, B_2) = 0$ is not attained. By Lemma 9.32.18, $\operatorname{dist}(\tau_1, N_2) = 0$ is not attained. So $\operatorname{dist}(f, N_2) = (p - 1) - p\sqrt2$, not attained.

(2) Write $f = \wp(\rho') + z$ with $\rho' \in H$ and $z \in H_{od}^-$, as in Lemma 9.32.20, part 1. The construction in its proof gives
$$\nu(\rho') \ge \nu(f)/p, \qquad \nu(z) \ge \nu(f).$$
Indeed, it splits $f$ into its negative part, its constant term and its positive part. The constant term is $\wp(a)$ with $a \in k$, of value at least $0$. The positive part is $\wp$ of an element of positive value. A monomial $m$ of value $\gamma < 0$ is $\wp(\sum_{1 \le i \le n}m^{1/p^i}) + m^{1/p^n}$, and the values $\gamma/p^i$ with $i \ge 1$ are at least $\gamma/p$, and $\gamma/p^n \ge \gamma$. Since $\nu(f) < 0$, both bounds follow. Then
$$Y = \wp(f) + f = \wp(\rho) + z, \qquad \rho = f + \rho'.$$
The key inequality is
$$\text{(Q}_p\text{)} \qquad p^2 - 2p + 2 < (p^2 - p)\sqrt2.$$
The difference $(p^2 - p)\sqrt2 - (p^2 - 2p + 2) = (\sqrt2 - 1)p^2 + (2 - \sqrt2)p - 2$ increases with $p \ge 1$, because both coefficients are positive, and its value at $p = 2$ is $2\sqrt2 - 2 > 0$.

(Q$_p$) is equivalent to $p - 1 - p\sqrt2 < (p - 2 - p\sqrt2)/p$: multiply by $p > 0$ and rearrange. So $\operatorname{dist}(f, N_2) < \nu(f)/p \le \nu(\rho') \le \operatorname{dist}(\rho', N_2)$ if $\rho' \ne 0$. By (Dist), $\operatorname{dist}(\rho, N_2) = \operatorname{dist}(f, N_2) = p - 1 - p\sqrt2$, and it is not attained. In particular $\rho \notin N_2$.

The case $z = 0$. Then $Y = \wp(\rho)$. If $Y = \wp(c)$ with $c \in N_2$, then $\rho - c \in \mathbb{F}_p$, and $\rho \in N_2$, which is false. By Lemma 9.32.20, part 2 (a), $\wp(X) = Y$ is a defect step over $N_2$. For $c \in N_2$, $Y - \wp(c) = \wp(\rho - c)$, and $\nu(\rho - c) \le \operatorname{dist}(\rho, N_2) < 0$, so this element has the value $p\nu(\rho - c)$ (Lemma 9.28.1, part 4). So $s_Y = p\operatorname{dist}(\rho, N_2)$.

The case $z \ne 0$. (Q$_p$) is also equivalent to $p(p - 1 - p\sqrt2) < p - 2 - p\sqrt2$. So $p\operatorname{dist}(\rho, N_2) < \nu(f) \le \nu(z)$. Lemma 9.32.20, part 2 (b), gives a defect step with $s_Y = p\operatorname{dist}(\rho, N_2)$.

In both cases $s_Y = p(p - 1 - p\sqrt2) = p(p - 1) - p^2\sqrt2$, and it is not attained. Also $s_Y < -p$, because $p - 1 - p\sqrt2 < -1$, that is, $p < p\sqrt2$.

(3) $g = \wp(\sigma) + \wp(\rho) + z = \wp(\sigma + \rho) + z$. Since $\operatorname{dist}(\sigma, N_2) = -1 > p - 1 - p\sqrt2 = \operatorname{dist}(\rho, N_2)$, (Dist) gives $\operatorname{dist}(\sigma + \rho, N_2) = p - 1 - p\sqrt2$, not attained. The argument of (2) applies with $\sigma + \rho$ in the place of $\rho$ and the same $z$. It gives a defect step with $s([g]_{N_2}) = p(p - 1) - p^2\sqrt2$.

(4) $s_A = -p$ for $A = t_1$ (Lemma 9.28.42, part 4), and $s_Y < -p$. By Proposition 9.32.23, part 2, (R') fails for $Y$, so $g = t_1 + Y$ is in (Y-dom). By Proposition 9.32.23, part 1, $D_Y = -p$ is not attained, which is case (ii). The partner $t_1$ decides the step by Proposition 9.32.23, part 3. $\square$

The same computation works after a shift of $t_1$, and it gives suprema that come arbitrarily close to $-p$.

**Corollary 9.35.14 (a shifted family with suprema that tend to $-p$).** Take the data (S1).

1. Let $\beta \in B_2$, and put $l = \nu(t_1 - \beta)$ and $Y_\beta = c^pt_2(t_1 - \beta)^p$. Then $l < -p$, $[Y_\beta]_{N_2}$ is a defect class with $s(Y_\beta) = p(p - 1 + l) < -p$, and $D_{B_2}(Y_\beta) = -p$ is not attained.
2. For $\beta \in h(K_0)$, the values $l$ are cofinal in $-p$. So $s(Y_\beta)$ comes arbitrarily close to $-p$ and never reaches it. Also $t_1 + Y_\beta$ gives a defect step in (Y-dom), case (ii), for $A = t_1$, and the partner $t_1$ decides it.

Status: a result of this project from the p5 and p6 research notes, checked by the referee reports on them. We use the wording repair for the bound $l < -p$ from the report on the p6 notes.

This statement is not in Lean.

*Proof.* (1) The element $t_1 - \beta$ lies in $N_2 \setminus B_2$, and $\operatorname{dist}(t_1 - \beta, B_2) = \operatorname{dist}(t_1, B_2) = -p$ by Lemma 9.28.39. By (Imm), $l < -p$. This also follows from the non-attainment of $\operatorname{dist}(t_1, B_2) = -p$. Put $f_\beta = \vartheta(t_1 - \beta)$. Then $\nu(f_\beta) = p - 2 + l$, and, as in Theorem 9.35.13, part 1, $\operatorname{dist}(f_\beta, N_2) = p - 1 + l$, not attained. The proof of Theorem 9.35.13, part 2, needs $p - 1 + l < (p - 2 + l)/p$, that is, $(p - 1)l < -(p^2 - 2p + 2)$, that is, $l < -(p - 1 + 1/(p - 1))$. Since $p - 1 + 1/(p - 1) \le p$ for $p \ge 2$, the bound $l < -p$ suffices. The two cases $z = 0$ and $z \ne 0$ then give $s(Y_\beta) = p(p - 1 + l)$, and $p(p - 1 + l) < -p$ because $l < -p$.

In the frame $(B_2, N_2, t_1)$, $Y_\beta - Y = -c^pt_2\beta^p \in B_2$, because $(t_1 - \beta)^p = t_1^p - \beta^p$. So the representative of $Y_\beta$ has the same $u = c^pt_2$ and $a_1 = 0$ as $Y$. Theorem 9.32.19, part 2, gives $D_{B_2}(Y_\beta) = -p$, not attained, as in Proposition 9.32.23, part 1.

(2) The values $\nu(t_1 - \beta)$ with $\beta \in h(K_0)$ have the supremum $\lambda_1 = -p$. For $t_1 + Y_\beta$, $\operatorname{dist}(\sigma, N_2) = -1 > p - 1 + l$, so the argument of Theorem 9.35.13, part 3, applies. Since (R') fails, the step is in (Y-dom), case (ii). For $\beta \in h(K_0)$, the element $t_1 + Y_\beta$ is linear in $t_2$ over $N_1$, with the coefficient $c^p(t_1 - \beta)^p \ne 0$. So Proposition 9.32.4 in the frame $(N_1, N_2, t_2)$ gives (Alt3) with the partner $t_1$, as in Proposition 9.32.23, part 3. $\square$

For $\beta \in B_2 \setminus N_1$ the partner $t_1$ decision does not carry over, because $Y_\beta$ is no longer linear in $t_2$ over $N_1$. Part 1 claims only the value of $s(Y_\beta)$.

Three more facts hold in the same family. First, for each $a_0 \in B_2$, $D_{B_2}(Y + a_0) = -p$ is not attained, and each $e \in [Y + a_0]_{N_2}$ has $\nu(e) < \operatorname{dist}(e, B_2) < -p$. Indeed, adding $a_0$ changes no frame data in $\mathcal{F}_1$, so Proposition 9.32.23, part 1, applies, and (Imm) gives the first inequality. So $s(Y + a_0) \le -p$. Second, by Corollary 9.35.14, the supremum of $s(Y + a_0)$ over the $a_0 \in B_2$ for which $[Y + a_0]_{N_2}$ is a defect class is $-p$. So Question 9.32.9 has a positive answer inside this family if and only if this supremum is attained by some $a_0 \in B_2$. Third, finite $k$-linear combinations of the $Y_\beta$ give nothing new: $\sum_k\mu_k^pc^pt_2(t_1 - \beta_k)^p = c^pt_2(\sum_k\mu_k(t_1 - \beta_k))^p$, which is $\Lambda^pY_{\beta'}$ with $\Lambda = \sum_k\mu_k$ and $\beta' = \sum_k\mu_k\beta_k/\Lambda$ if $\Lambda \ne 0$, and lies in $B_2$ if $\Lambda = 0$.

So Question 9.32.9 stays open in its literal form. It is now one attainment question: is there $a_0 \in B_2$ such that $[Y + a_0]_{N_2}$ is a defect class with $s(Y + a_0) = -p$?

### Part C. Two frames and the four parameter family

By Corollary 9.35.7, a defect step with small constant terms that defeats both standard partners must be a double unattained obstruction. In this part we find a necessary condition for an obstruction in both frames at once, and we use it to close the four parameter family of Section 9.32. Throughout this part, (T) holds and the pair $(t_1, t_2)$ is independent over $h(K_0)$, so $\mathcal{F}_1$ and $\mathcal{F}_2$ are frames.

The setting of Theorem 9.35.15. Let
$$g = e_0 + r_1t_1 + r_2t_2 + ct_1t_2 + at_1t_2^p + bt_1^pt_2 + et_1^pt_2^p,$$
with all coefficients in $N_1 \cap B_2$, for example in $h(K_0)$, and with $a \ne 0$ and $b \ne 0$. In $\mathcal{F}_2$ ($W = t_2$) the element $g$ is a representative of degree $p$ with
$$a_0 = e_0 + r_1t_1, \qquad a_1 = r_2 + ct_1 + bt_1^p, \qquad u = at_1 + et_1^p,$$
all in $N_1$. In $\mathcal{F}_1$ ($W = t_1$) it is a representative of degree $p$ with
$$a'_0 = e_0 + r_2t_2, \qquad a'_1 = r_1 + ct_2 + at_2^p, \qquad u' = bt_2 + et_2^p,$$
all in $B_2$. Let $\delta_2 = \operatorname{dist}(u^{1/p}, N_1)$ and $\delta_1 = \operatorname{dist}(u'^{1/p}, B_2)$, and let $\chi_i$ and $\xi_i$ be the numbers of Definition 9.35.1 in the two frames. Put
$$\gamma_1 = \nu(a) + \lambda_1 - p\delta_2, \qquad \gamma_2 = \nu(b) + \lambda_2 - p\delta_1.$$
The number $\gamma_1$ measures how much worse the $p$-th root of $u = at_1 + et_1^p$ is approximated in $N_1$ than the bound of Lemma 9.35.2.

**Theorem 9.35.15 (the $\gamma$ criterion).** In the setting above:

1. $\gamma_1 \ge 0$ and $\gamma_2 \ge 0$.
2. If $\delta_1$ and $\delta_2$ are finite, $\xi_2 \ge \chi_2$ and $\xi_1 \ge \chi_1$, then $\gamma_1 + \gamma_2 > 0$. This holds whether the obstructions are attained or not, and it does not need $\chi_i < 0$.

Status: a result of this project from the p5 research notes, checked by the referee report on them.

Lean: part 1 is `Singularity.T5FrameClassification.nsmul_dist_le` and `Singularity.T5FrameClassification.gamma_nonneg`, and part 2 is `Singularity.T5FrameClassification.gamma_add_pos` (tamnd/singularity-lean#1047). The step of the proof of part 2 that applies (Str) to $Q$ is `Singularity.T5FrameClassification.val_add_lt`. The Lean statements are for two abstract frames $(B_2, N_2, t_1)$ and $(N_1, N_2, t_2)$. The coefficients $a$ and $b$ lie in $N_1 \cap B_2$, and each other coefficient needs to lie only in $B_2$ or in $N_1$, as its frame asks. In part 2 the numbers $\delta_1$ and $\delta_2$ can be any real numbers. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* (1) In $\mathcal{F}_1$, $u = U(t_1)$ with $U = aX + eX^p \in B_2[X]$. Lemma 9.35.2 in $\mathcal{F}_1$ gives $p\operatorname{dist}(u^{1/p}, N_2) \le w_1(U) = \nu(a) + \lambda_1$. Since $N_1 \subseteq N_2$, $\delta_2 \le \operatorname{dist}(u^{1/p}, N_2)$. So $\gamma_1 \ge 0$. In the same way $u' = U'(t_2)$ with $U' = bX + eX^p \in N_1[X]$, and Lemma 9.35.2 in $\mathcal{F}_2$ gives $p\delta_1 \le \nu(b) + \lambda_2$.

(2) Put $W_2 = u + a_1^p$. Then $W_2 = Q(t_1)$ with
$$Q = r_2^p + aX + (e + c^p)X^p + b^pX^{p^2} \in B_2[X].$$
The polynomial $Q$ is not constant, since $a \ne 0$. In $\mathcal{F}_1$, $Q^{[p^2]} = b^p$, so $w_{p^2}(Q) = p\nu(b) + p^2\lambda_1$, and (Str) gives
$$\nu(W_2) < p\nu(b) + p^2\lambda_1.$$
By (Xi), $\xi_2 \ge \chi_2$ gives $\nu(W_2) \ge p^2\delta_2 + p(p - 1)\lambda_2 = p(\nu(a) + \lambda_1 - \gamma_1) + p(p - 1)\lambda_2$. We divide by $p$:
$$\text{(I)} \qquad \nu(a) + \lambda_1 - \gamma_1 + (p - 1)\lambda_2 < \nu(b) + p\lambda_1.$$
In the same way, $W_1 = u' + a_1'^p = Q'(t_2)$ with $Q' = r_1^p + bX + (e + c^p)X^p + a^pX^{p^2} \in N_1[X]$. (Str) in $\mathcal{F}_2$ gives $\nu(W_1) < p\nu(a) + p^2\lambda_2$, and $\xi_1 \ge \chi_1$ gives
$$\text{(II)} \qquad \nu(b) + \lambda_2 - \gamma_2 + (p - 1)\lambda_1 < \nu(a) + p\lambda_2.$$
We add (I) and (II):
$$\nu(a) + \nu(b) + p(\lambda_1 + \lambda_2) - (\gamma_1 + \gamma_2) < \nu(a) + \nu(b) + p(\lambda_1 + \lambda_2).$$
So $\gamma_1 + \gamma_2 > 0$. $\square$

So a double obstruction needs at least one of the two $p$-th roots to be approximated strictly worse than its odd weight bound. When the coefficients are monomials and the distance is not attained, the bound is reached, and this excludes the double obstruction. A similar comparison of the values of the three monomials of $Q$ at $t_1$ shows: if $r_1 = r_2 = 0$, and $e = 0$ or $\nu(e) + (p - 1)\nu(t_1) \ge \nu(a)$ and $\nu(e) + (p - 1)\nu(t_2) \ge \nu(b)$, then the two frames are never obstructed at the same time. We do not use this. For unattained obstructions and coefficients in $h(K_0)$, Theorem 9.35.21 below gives a stronger statement in Setting H.

The four parameter family. Section 9.32 asks about the family $aBt_2^2 + bc^2t_2t_1^2 + et_1^2t_2^2$ in the data of Example 3.60.37 (the third task of "The next step" of Section 9.32). We call the following the data (S2): $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, and the data of Example 3.60.37 with $\kappa \notin X$. So $v = \sum_ix^{\delta_i}$, $B = v^2$, $t_1 = x_2B$, $t_2 = \sum_i\kappa_ix^{2\eta_i}$ and $\tau = t_2^{1/2}$. Then $\nu(v) = 1 - \sqrt2$, $\nu(B) = 2 - 2\sqrt2$ and $\nu(t_1) = 2 - \sqrt2$. If $\kappa_1 \ne 0$, then $\nu(t_2) = 2 - 2\sqrt2$ and $\nu(\tau) = 1 - \sqrt2$. If $\kappa_1 = 0$, then $\nu(t_2) \ge 14 - 10\sqrt2$, and Theorem 3.60.26 allows this case. In all cases $\operatorname{dist}(v, N_1) = \operatorname{dist}(v, N_2) = (1 - \sqrt2)/2$ and $\operatorname{dist}(\tau, B_2) = \operatorname{dist}(\tau, N_2) = 0$, both not attained (the proof of Theorem 9.32.21, whose argument for these two distances does not use $\kappa_1 \ne 0$), and $\lambda_1 = 1$ and $\lambda_2 = 0$ (Lemma 9.32.11). Since $B = x_2^{-1}t_1$ and $c^2 = x_2^{-4}$, the family is, after a change of the monomial coefficients,
$$g = at_1t_2^2 + bt_1^2t_2 + et_1^2t_2^2,$$
with $a$ and $b$ nonzero monomials of $K_0$ (an element of $k^\times$ times $x^\alpha$), and $e$ a monomial or $0$. This is the setting of Theorem 9.35.15 with $p = 2$ and $e_0 = r_1 = r_2 = c = 0$. In $\mathcal{F}_2$: $a_0 = 0$, $a_1 = bt_1^2$ and $u = at_1 + et_1^2$. In $\mathcal{F}_1$: $a'_0 = 0$, $a'_1 = at_2^2$ and $u' = bt_2 + et_2^2$. A monomial $x^\gamma$ is *even* if $\gamma \in 2\Gamma$, and *odd* otherwise.

**Lemma 9.35.16 (parity).** Let $N$ be $N_1$ or $B_2$, and let $u \in H$. Write $u = u_{ev} + u_{od}$, where $u_{ev}$ has its support in $2\Gamma$ and $u_{od}$ has its support outside $2\Gamma$. Put $N^2 = \{c^2 : c \in N\}$ and $\operatorname{dist}(u_{ev}, N^2) = \sup_{c \in N}\nu(u_{ev} - c^2)$. Then
$$\operatorname{dist}(u^{1/2}, N) = \tfrac12\min(\operatorname{dist}(u_{ev}, N^2), \nu(u_{od})).$$
This distance is attained, except when $\operatorname{dist}(u_{ev}, N^2) \le \nu(u_{od})$ and $\operatorname{dist}(u_{ev}, N^2)$ is not attained. In that case it is not attained. In the data (S2):

- In $\mathcal{F}_2$, $u = at_1 + et_1^2$. If $ax_2$ is even, say $ax_2 = d^2$ with a monomial $d$, then $at_1 = (dv)^2$ is a part of $u_{ev}$, and $\operatorname{dist}((dv)^2, N_1^2) = 2\nu(d) + 2\operatorname{dist}(v, N_1) = \nu(a) + 1$, not attained. If $ax_2$ is odd, $at_1$ is a part of $u_{od}$. If $e$ is even, $et_1^2 = (e^{1/2}t_1)^2 \in N_1^2$. If $e$ is odd, $et_1^2$ is a part of $u_{od}$.
- In $\mathcal{F}_1$, $u' = bt_2 + et_2^2$. If $b$ is even, then $bt_2 = (b^{1/2}\tau)^2$ is a part of $u'_{ev}$, and $\operatorname{dist}(bt_2, B_2^2) = \nu(b) + 2\operatorname{dist}(\tau, B_2) = \nu(b)$, not attained. If $b$ is odd, $bt_2$ is a part of $u'_{od}$. If $e$ is even, $et_2^2 \in B_2^2$. If $e$ is odd, $et_2^2$ is a part of $u'_{od}$.

So $\delta_2$ and $\delta_1$ are finite. If $\delta_2$ is not attained, then $ax_2$ is even and $2\delta_2 = \nu(a) + 1$. If $\delta_1$ is not attained, then $b$ is even and $2\delta_1 = \nu(b)$.

Status: a result of this project from the p5 research notes, checked by the referee report on them. We use the repairs of the report: the values of $\nu(t_2)$ and $\nu(\tau)$ need $\kappa_1 \ne 0$, and the lemma uses only $\operatorname{dist}(\tau, B_2) = 0$, not attained, which holds for every $\kappa \notin X$.

Lean: the formula and the claims on attainment are proved for every $p$ from the open statement `Singularity.T5FrameClassification.ParitySplit` (tamnd/singularity-lean#1047). For $\eta^p = w + o$, `Singularity.T5FrameClassification.nsmul_dist_eq_min` gives $p\operatorname{dist}(\eta, N) = \min(\operatorname{dist}(w, N^p), \nu(o))$, `Singularity.T5FrameClassification.dist_attained_iff` gives the attainment, and `Singularity.T5FrameClassification.nsmul_dist_eq_of_not_attained` gives the case where the distance is not attained. `ParitySplit` says that $\nu(w + o - c^p) = \min(\nu(w - c^p), \nu(o))$ for each $c \in N$. In $H$ this follows from the supports of $u_{ev}$ and $u_{od}$, but the Hahn field $H$ is not in Lean. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`. The claims on the data (S2) are not in Lean.

*Proof.* For $c \in N$, $c^2$ has its support in $2\Gamma$, because the Frobenius map of $H$ squares the coefficients and doubles the exponents. So $\nu(u - c^2) = \min(\nu(u_{ev} - c^2), \nu(u_{od}))$, and $\nu(u - c^2) = 2\nu(u^{1/2} - c)$. We take the supremum over $c$. If $\operatorname{dist}(u_{ev}, N^2) > \nu(u_{od})$, some $c$ gives the value $\nu(u_{od})$, which is the maximum. If $\operatorname{dist}(u_{ev}, N^2) < \nu(u_{od})$, the supremum is $\operatorname{dist}(u_{ev}, N^2)$, and it is attained exactly when this distance is attained. If the two are equal and $\operatorname{dist}(u_{ev}, N^2)$ is not attained, each $c$ gives $\nu(u_{ev} - c^2) < \nu(u_{od})$, and the supremum is not attained. If they are equal and the distance is attained, the supremum is attained.

The data. The exponents of $ax_2x^{2\delta_i}$ have the parity of $ax_2$ for all $i$, and the exponents of $bx^{2\eta_i}$ have the parity of $b$. The elements $v$ and $\tau$ have the distances recalled above, not attained. The elements $d$ and $b^{1/2}$ are monomials of $K_0$, and multiplication by a nonzero element of $N$ maps $N$ onto $N$. In $\mathcal{F}_2$ with $ax_2$ even, $u_{ev} = (dv)^2$, plus $et_1^2$ if $e$ is even, and this second summand lies in $N_1^2$. So $\operatorname{dist}(u_{ev}, N_1^2) = 2\operatorname{dist}(dv, N_1) = \nu(ax_2) + (1 - \sqrt2) = \nu(a) + 1$. The case of $\mathcal{F}_1$ is the same. When the even part lies in $N^2$ or is $0$, $\operatorname{dist}(u_{ev}, N^2)$ is infinite, and the distance is attained at $\nu(u_{od})/2$. In the family $\delta$ is always finite. If $ax_2$ is odd, then $u_{od}$ contains $at_1$, and it is not $0$, because $at_1$ and $et_1^2$ have different degrees in $t_1$. So $\delta_2 \le \nu(u_{od})/2$. If $ax_2$ is even, $\operatorname{dist}(u_{ev}, N_1^2) = \nu(a) + 1$ is finite. The same holds in $\mathcal{F}_1$. $\square$

**Theorem 9.35.17 (no double obstruction for defect steps in the four parameter family).** Take the data (S2), and let $g = at_1t_2^2 + bt_1^2t_2 + et_1^2t_2^2$ with nonzero monomials $a, b \in K_0$ and a monomial or zero $e$. If $\wp(\theta) = g$ is a defect step over $N_2$, then $\mathcal{F}_1$ and $\mathcal{F}_2$ are not both obstructed.

Status: a result of this project from the p5 research notes, checked by the referee report on them. The report notes that the proof uses Lemma 9.35.16 only for parities, so it holds for every $\kappa \notin X$.

This statement is not in Lean. Only the step where $\gamma_1 = \gamma_2 = 0$ excludes the two obstructions at once is in Lean, as `Singularity.T5FrameClassification.not_double_obstruction` (tamnd/singularity-lean#1047). The case of two unattained distances is `Singularity.T5FrameClassification.not_double_unattained` (Theorem 9.35.21).

*Proof.* By Lemma 9.32.11, parts 4 and 5, $\mathcal{F}_1$ and $\mathcal{F}_2$ are frames. Assume that both are obstructed. If $\delta_2$ is attained, Theorem 9.35.3, part 2, applies in $\mathcal{F}_2$ with $a_0 = 0$, so (Sm) holds, and Lemma 9.35.6 makes $[g]_{N_2}$ ramified. Then $g$ is not a defect step. The same holds if $\delta_1$ is attained, since $a'_0 = 0$. So neither is attained. By Lemma 9.35.16, $ax_2$ is even and $2\delta_2 = \nu(a) + 1 = \nu(a) + \lambda_1$, so $\gamma_1 = 0$. Also $b$ is even and $2\delta_1 = \nu(b) = \nu(b) + \lambda_2$, so $\gamma_2 = 0$. This contradicts Theorem 9.35.15, part 2. $\square$

Theorem 9.35.17 alone leaves one configuration undecided, if we decide a frame only by Theorem 9.35.3 and by the cases of Theorem 9.35.4 with $\chi \ne 0$ and $\xi \ne 0$. In that configuration each of $\mathcal{F}_1$ and $\mathcal{F}_2$ is either obstructed or on the boundary ($\chi \ge 0$, $\xi \ge 0$, with $\chi = 0$ or $\xi = 0$), and at least one of them is on the boundary. By Theorem 9.35.17 they are not both obstructed. The full classification of Theorem 9.35.4 decides the boundary: $\xi = 0 < \chi$ is in case (i), and the point $\chi = \xi = 0$ is case (iii).

**Theorem 9.35.18 (no undecided case in the four parameter family).** Take the data (S2), with any $\kappa \notin X$ ($\kappa_1 = 0$ is allowed), and let $g = at_1t_2^2 + bt_1^2t_2 + et_1^2t_2^2$ with nonzero monomials $a, b \in K_0$ and a monomial or zero $e$. If $\wp(\theta) = g$ is a defect step over $N_2$, then $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$: there is $V \in [g]_{N_2}$ with $N_2 = h(k(x, t_1, V))$ or $N_2 = h(k(x, t_2, V))$, or $[g]_{N_2}$ meets $N_1$ or $B_2$. So (a), (b) and (c) of Theorem 9.28.27 hold, and $N_2(\theta)$ is henselian rational in the form (b).

Status: a result of this project from the p6 research notes, checked by the referee report on them. It closes the undecided case of the four parameter family in the corrected form of the report on the p5 notes.

This statement is not in Lean.

*Proof.* In both frames the constant term is $0$, and $\delta$ is finite by Lemma 9.35.16. So (Sm) holds in both frames. The numbers $\lambda_2 = 0$ and $\lambda_1 = 1$ lie in $\Gamma$. By Theorem 9.35.17, the two frames are not both in case (iv) of Theorem 9.35.4. Take a frame that is not in case (iv), with the coordinate $W$ and the partner $z$: $z = t_1$ for $W = t_2$, and $z = t_2$ for $W = t_1$. By Theorem 9.35.4, it is in case (i), (ii) or (iii). Case (iii) is empty by Lemma 9.35.5, part 1, because $\lambda \in \Gamma$.

- Case (i). $[g]_{N_2}$ contains a t-coordinate $V$ of $N_2$ over $h(k(x, z))$. So $N_2 = h(k(x, z))(V)^h = h(k(x, z, V))$, $V \in \mathrm{Gen}(N_2)$ with the partner $z$, and (a) holds.
- Case (ii). $[g]_{N_2}$ meets the base $h(k(x, z))$. This is (Alt1') for the pair $(t'_1, t'_2) = (z, W)$, with $\lambda'_1 = \operatorname{dist}(z, K_0)$ finite: $\operatorname{dist}(t_1, K_0) = \lambda_1 = 1$, and $\operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, N_1) = 0$. The data (S2) lie in Setting H by Theorem 3.60.26, part 2, and Setting H is a property of the tower, so it holds for the exchanged pair. Theorem 9.28.27, item 2, gives (a).

Then (a), (b) and (c) are equivalent by Theorem 9.28.27. $\square$

So every defect step of the four parameter family is decided by a standard partner or by (Alt1'). Theorem 9.32.21 (c) is the instance in which $\mathcal{F}_2$ decides and $\mathcal{F}_1$ is obstructed.

### Part D. The nine term family in Setting H

Theorem 9.35.15 needs a $p$-th root that is approximated strictly worse than the bound of Lemma 9.35.2. In this part we show that in Setting H this never happens for an unattained distance when the coefficients lie in $h(K_0)$. Then no element of the nine term family of Definition 9.35.1 is a double unattained obstruction, and we get a reduction of the general double obstruction to one question on Artin-Schreier relations between polynomials.

Throughout this part, Setting H holds, (T) holds, and the pair $(t_1, t_2)$ is independent over $h(K_0)$. So $\mathcal{F}_1$ and $\mathcal{F}_2$ are frames. Here $h(\cdot)$ is the henselization inside $H$, and $\hat K_0$ is the closure of $K_0$ in $H$. For $y \in H$ we write $y = y_{ev} + y_{od}$ as in Section 3.60: $y_{ev}$ collects the terms of $y$ with exponents in $p\Gamma$, and $y_{od}$ collects the other terms. We put $\nu(0) = \infty$. The number $\operatorname{acc}(y)$ is the least accumulation point of the support of $y$ (Definition 3.54.9).

For a field $N$ with $K_0 \subseteq N \subseteq H$ and $w \in H$ with its support in $p\Gamma$, put
$$D_N(w) = \sup_{c \in N}\nu(w - c^p) \in (-\infty, \infty].$$

**Lemma 9.35.19 (tools in Setting H).** Assume Setting H.

1. Each $y \in H$ that is algebraic over $K_0$ lies in $h(K_0)$. Also $N_1 \cap B_2 = h(K_0)$, $h(K_0) \subseteq \hat K_0$, and $\operatorname{acc}(c) = \infty$ for each $c \in h(K_0)$.
2. Let $N$ be a field with $K_0 \subseteq N \subseteq H$, and let $w \in H$ have its support in $p\Gamma$. If $D_N(w)$ is finite, it is not attained. Also $D_N(w) \ge D_{K_0}(w) \ge \operatorname{acc}(w)$, and $D_N(w_1 + w_2) \ge \min(D_N(w_1), D_N(w_2))$.
3. Let $N$ be as in part 2, let $u \in N$, $\vartheta = u^{1/p}$ and $\delta = \operatorname{dist}(\vartheta, N)$. Then
$$p\delta = \min(D_N(u_{ev}), \nu(u_{od})).$$
The distance $\delta$ is finite and not attained if and only if $D_N(u_{ev}) \le \nu(u_{od})$ and $D_N(u_{ev}) < \infty$. Then $p\delta = D_N(u_{ev})$.
4. (Acc) Let $(t_1, t_2)$ be independent over $h(K_0)$. Then $\lambda_1 = \operatorname{acc}(t_1)$ and $\lambda_2 = \operatorname{acc}(t_2)$, and both are finite.
5. For $y \in H$, $\operatorname{acc}(y_{ev}) \ge \operatorname{acc}(y)$. For $c \in \hat K_0$ and $t \in H$, $(ct^p)_{ev} = c_{ev}t^p$ and $D_{K_0}(c_{ev}) = \infty$.
6. Let $(t_1, t_2)$ be independent over $h(K_0)$, and let $g \in N_2$. Then $g$ can be written as $a'_0 + a'_1t_1 + u't_1^p$ with $a'_0, a'_1, u' \in B_2$ and also as $a_0 + a_1t_2 + ut_2^p$ with $a_0, a_1, u \in N_1$ if and only if $g$ lies in the nine term family. The coefficients $c_{ij}$ of $g$ are then unique.

Status: a result of this project from the p7 research notes, checked by the referee report on them. We use three repairs of the report. In part 6, the linear disjointness comes from freeness and [Lan02, Chapter VIII, Theorem 4.12]. In part 3, the case $u \in N^p$ is treated first. And the summary of parts 2 and 3 says that $D_N$, not $\delta$, is never attained when finite.

This statement is not in Lean.

*Proof.* (1) Let $y \in H$ be algebraic over $K_0$. Then $h(K_0)(y)$ is a finite extension of $h(K_0)$ inside $H$, so it is immediate. By (M1) of Section 3.55, $h(K_0)$ is algebraically maximal, so $y \in h(K_0)$. Let $y \in N_1 \cap B_2$, and assume that $y$ is transcendental over $K_0$. The field $N_1$ is algebraic over $K_0(t_1)$, so it has the transcendence degree $1$ over $K_0$, and $t_1$ is algebraic over $K_0(y)$. In the same way, $t_2$ is algebraic over $K_0(y)$, because $y \in B_2$. Then $K_0(t_1, t_2)$ has the transcendence degree at most $1$ over $K_0$. This is false in Setting H. So $y$ is algebraic over $K_0$, and $y \in h(K_0)$. Conversely $h(K_0) \subseteq N_1 \cap B_2$. By (M2) of Section 3.55, $K_0$ is dense in $h(K_0)$, so $h(K_0) \subseteq \hat K_0$, and Lemma 3.54.10, part 1, gives $\operatorname{acc}(c) = \infty$.

(2) For $c \in N$, $c^p$ has its support in $p\Gamma$, so $w - c^p$ has its support in $p\Gamma$. Let $w - c^p \ne 0$, with the leading term $\alpha x^{p\gamma}$, $\alpha \in k^\times$ and $\gamma \in \Gamma$. Since $k$ is perfect, $m = \alpha^{1/p}x^\gamma$ lies in $K_0 \subseteq N$. Then $(c + m)^p = c^p + m^p$, and $\nu(w - (c + m)^p) > p\gamma = \nu(w - c^p)$. So no $c$ attains a finite supremum. Let $r < \operatorname{acc}(w)$. The support of $w$ below $r$ is finite (the remark after Definition 3.54.9). So the part $w_{<r}$ of $w$ below $r$ is a finite sum of terms $\alpha x^{p\gamma} = (\alpha^{1/p}x^\gamma)^p$, that is, $w_{<r} = c^p$ with $c \in K_0$, and $\nu(w - c^p) \ge r$. So $D_{K_0}(w) \ge \operatorname{acc}(w)$. The inequality $D_N \ge D_{K_0}$ holds because $K_0 \subseteq N$. The last inequality holds because $(c_1 + c_2)^p = c_1^p + c_2^p$.

(3) If $u \in N^p$, then $\vartheta \in N$ and $\delta = \infty$. Also $u_{od} = 0$, and $D_N(u_{ev}) = D_N(u) = \infty$. So the claims hold. Let $u \in N \setminus N^p$, and put $w = u_{ev}^{1/p} \in H$. By Lemma 3.60.5, part 1, for $c \in N$,
$$\nu(\vartheta - c) = \min(\nu(w - c), \nu(u_{od})/p),$$
and $p\nu(w - c) = \nu(u_{ev} - c^p)$. We take the supremum over $c \in N$, and we get the formula. Write $D = D_N(u_{ev})$.

- If $\nu(u_{od}) < D$, some $c$ has $\nu(u_{ev} - c^p) > \nu(u_{od})$, and then $p\nu(\vartheta - c) = \nu(u_{od}) = p\delta$. So $\delta$ is attained.
- If $D \le \nu(u_{od})$ and $D$ is finite, then by part 2 each $c$ has $\nu(u_{ev} - c^p) < D$, so $p\nu(\vartheta - c) < D = p\delta$. So $\delta$ is not attained.
- If $D = \infty$, then $p\delta = \nu(u_{od})$. It is attained or infinite.

(4) By Lemma 9.28.39, part 2, $\lambda_1 = \operatorname{dist}(t_1, B_2) = \operatorname{dist}(t_1, h(K_0))$. By the condition (H) of Definition 9.28.38, $\lambda_2 = \operatorname{dist}(t_2, N_1) = \operatorname{dist}(t_2, h(K_0))$. By (M2), these are the distances to $K_0$, and Lemma 3.54.10, part 2, makes them $\operatorname{acc}(t_1)$ and $\operatorname{acc}(t_2)$. They are finite, because $t_1$ and $t_2$ are t-elements over $h(K_0)$ (Lemma 9.28.39, part 1).

(5) The support of $y_{ev}$ is a subset of the support of $y$, so each accumulation point of the first is one of the second. The support of $t^p$ lies in $p\Gamma$. So the terms of $ct^p$ with exponents in $p\Gamma$ are the terms of $c_{ev}t^p$. Finally, $\operatorname{acc}(c_{ev}) \ge \operatorname{acc}(c) = \infty$ by Lemma 3.54.10, part 1, so $D_{K_0}(c_{ev}) = \infty$ by part 2.

(6) An element of the nine term family has both forms, with the coefficients $\sum_ic_{ij}t_1^i \in N_1$ and $\sum_jc_{ij}t_2^j \in B_2$.

For the converse, we first show that $N_1$ and $B_2$ are linearly disjoint over $h(K_0)$. By part 1, $h(K_0)$ is algebraically closed in $N_1$. The field $N_1$ is separable algebraic over $h(K_0)(t_1)$, which is purely transcendental over $h(K_0)$. So $N_1$ is separable over $h(K_0)$, and $N_1$ is a regular extension of $h(K_0)$. The fields $N_1$ and $B_2$ are free over $h(K_0)$. Indeed, $N_1$ has the transcendence degree $1$ over $h(K_0)$, with the basis $t_1$, and $t_1$ is transcendental over $B_2$, because $B_2$ is algebraic over $K_0(t_2)$ and $t_1$ is transcendental over $K_0(t_2)$. By [Lan02, Chapter VIII, Theorem 4.12], a regular extension and a free extension are linearly disjoint, and no finite generation is assumed there. So $N_1$ and $B_2$ are linearly disjoint over $h(K_0)$.

Now let $a'_0 + a'_1t_1 + u't_1^p = a_0 + a_1t_2 + ut_2^p$ with $a'_0, a'_1, u' \in B_2$ and $a_0, a_1, u \in N_1$. The elements $1, t_1, t_1^p$ are linearly independent over $h(K_0)$, since $t_1$ is transcendental. We extend them to a basis $e_1 = 1$, $e_2 = t_1$, $e_3 = t_1^p$, $e_4, \dots, e_r$ of the $h(K_0)$-span of $1, t_1, t_1^p, a_0, a_1, u$ in $N_1$. Write $a_0 = \sum_k\alpha_ke_k$, $a_1 = \sum_k\beta_ke_k$ and $u = \sum_k\gamma_ke_k$ with $\alpha_k, \beta_k, \gamma_k \in h(K_0)$. The relation is a linear relation among $e_1, \dots, e_r$ with coefficients in $B_2$. For $k \ge 4$, the coefficient of $e_k$ is $-(\alpha_k + \beta_kt_2 + \gamma_kt_2^p)$. By the linear disjointness, all these coefficients are $0$. Since $t_2$ is transcendental over $h(K_0)$, $\alpha_k = \beta_k = \gamma_k = 0$ for $k \ge 4$. So $a_0, a_1, u$ lie in $h(K_0) + h(K_0)t_1 + h(K_0)t_1^p$, and $g = a_0 + a_1t_2 + ut_2^p$ lies in the nine term family. The coefficients are unique, because the monomials $t_1^it_2^j$ are linearly independent over $h(K_0)$. $\square$

By part 1, the coefficient field $N_1 \cap B_2$ of the setting of Theorem 9.35.15 is $h(K_0)$ in Setting H. By part 6, the nine term family is exactly the set of the elements of $N_2$ that have degree at most $p$ in both standard frames at once.

The next theorem says that Lemma 9.35.2 is sharp for an unattained distance.

**Theorem 9.35.20 (the unattained distance equals the odd weight bound).** Let $(t_1, t_2)$ be independent over $h(K_0)$. Let $u = h + at_1 + et_1^p$ with $h, a, e \in h(K_0)$, let $\vartheta = u^{1/p}$, and let $\delta_2 = \operatorname{dist}(\vartheta, N_1)$. If $\delta_2$ is finite and not attained, then $a \ne 0$,
$$p\delta_2 = \nu(a) + \lambda_1,$$
and $\operatorname{dist}(\vartheta, N_2) = \delta_2$. In the same way, let $u' = h' + bt_2 + e't_2^p$ with $h', b, e' \in h(K_0)$, and let $\delta_1 = \operatorname{dist}(u'^{1/p}, B_2)$ be finite and not attained. Then $b \ne 0$ and $p\delta_1 = \nu(b) + \lambda_2$. In the notation of Theorem 9.35.15, $\gamma_1 = 0$ when $\delta_2$ is finite and not attained, and $\gamma_2 = 0$ when $\delta_1$ is finite and not attained.

Status: a result of this project from the p7 research notes, checked by the referee report on them.

Lean: `Singularity.T5FrameClassification.nsmul_dist_eq` (tamnd/singularity-lean#1047) proves the first claim from the open statement `Singularity.T5FrameClassification.OddWeightLowerBound`, the lower bound $\nu(a) + \lambda_1 \le p\delta_2$ that the proof gets from Lemma 9.35.19. It gives $a \ne 0$, $p\delta_2 = \nu(a) + \lambda_1$ and $\operatorname{dist}(\vartheta, N_2) = \delta_2$. The upper bound needs no hypothesis (Lemma 9.35.2). The second claim is the same statement in the frame $\mathcal{F}_2$. `Singularity.T5FrameClassification.oddWeightLowerBound_of_parity` gives the lower bound from `ParitySplit` (Lemma 9.35.16). In Lean the coefficients $h$, $a$ and $e$ can lie in $B_2$. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* The lower bound. By Lemma 9.35.19, part 5, $u_{ev} = h_{ev} + (at_1)_{ev} + e_{ev}t_1^p$. By parts 1 and 5, $D_{K_0}(h_{ev}) = \infty$, so $D_{N_1}(h_{ev}) = \infty$. Also $D_{K_0}(e_{ev}) = \infty$. Take $c_n \in K_0$ with $\nu(e_{ev} - c_n^p) \to \infty$. Then $\nu(e_{ev}t_1^p - (c_nt_1)^p) = \nu(e_{ev} - c_n^p) + p\nu(t_1) \to \infty$, and $c_nt_1 \in N_1$. So $D_{N_1}(e_{ev}t_1^p) = \infty$. By parts 2 and 5,
$$D_{N_1}(u_{ev}) \ge D_{N_1}((at_1)_{ev}) \ge \operatorname{acc}((at_1)_{ev}) \ge \operatorname{acc}(at_1).$$
If $a = 0$, the right side is $\infty$, so $D_{N_1}(u_{ev}) = \infty$, and by part 3, $\delta_2$ is attained or infinite. This is against the hypothesis. So $a \ne 0$. By Lemma 3.54.10, part 3, and part 4 of Lemma 9.35.19, $\operatorname{acc}(at_1) = \nu(a) + \operatorname{acc}(t_1) = \nu(a) + \lambda_1$. By part 3, $p\delta_2 = D_{N_1}(u_{ev}) \ge \nu(a) + \lambda_1$.

The upper bound. In the frame $\mathcal{F}_1$, $u = U(t_1)$ with $U = h + aX + eX^p \in B_2[X]$. The only index $i \ge 1$ with $p \nmid i$ and $U^{[i]} \ne 0$ is $i = 1$, and $U^{[1]} = a$. So the number $m$ of Lemma 9.35.2 is $w_1(U) = \nu(a) + \lambda_1$, and the lemma gives $p\operatorname{dist}(\vartheta, N_2) \le \nu(a) + \lambda_1$. Since $N_1 \subseteq N_2$,
$$\nu(a) + \lambda_1 \le p\delta_2 \le p\operatorname{dist}(\vartheta, N_2) \le \nu(a) + \lambda_1.$$
The second claim is the same proof with $t_1$ and $t_2$ exchanged. It uses $\operatorname{acc}(t_2) = \lambda_2$ and Lemma 9.35.2 in the frame $\mathcal{F}_2$. $\square$

In the data (S2), the proof of Theorem 9.35.17 found $\gamma_1 = \gamma_2 = 0$ for monomial coefficients by a parity count. Theorem 9.35.20 shows that this is a general fact. With coefficients in $h(K_0)$, an unattained distance of the $p$-th root is never strictly worse than the odd weight bound.

**Theorem 9.35.21 (no double unattained obstruction in the nine term family).** Let $(t_1, t_2)$ be independent over $h(K_0)$, and let $g = \sum_{i, j \in \{0, 1, p\}}c_{ij}t_1^it_2^j$ with all $c_{ij} \in h(K_0)$. Then $g$ does not have, in both frames $\mathcal{F}_1$ and $\mathcal{F}_2$ at once, a finite unattained $\delta$ and $\xi \ge \chi$. In particular, no element of the nine term family is a double unattained obstruction. The theorem needs no (Sm), no condition on the signs of $\chi_1$ and $\chi_2$, and no condition on the coefficients.

Status: a result of this project from the p7 research notes, checked by the referee report on them.

Lean: `Singularity.T5FrameClassification.not_double_unattained` (tamnd/singularity-lean#1047) proves it from the lower bounds of Theorem 9.35.20 in the two frames, that is from the open statement `Singularity.T5FrameClassification.OddWeightLowerBound` for $\mathcal{F}_1$ and for $\mathcal{F}_2$. The Lean statement uses the coefficients of Theorem 9.35.15. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* In $\mathcal{F}_2$ ($W = t_2$, base $N_1$), $g = a_0 + a_1t_2 + ut_2^p$ with
$$a_0 = c_{00} + c_{10}t_1 + c_{p0}t_1^p, \quad a_1 = c_{01} + c_{11}t_1 + c_{p1}t_1^p, \quad u = c_{0p} + c_{1p}t_1 + c_{pp}t_1^p.$$
In $\mathcal{F}_1$ ($W = t_1$, base $B_2$), $g = a'_0 + a'_1t_1 + u't_1^p$ with
$$a'_0 = c_{00} + c_{01}t_2 + c_{0p}t_2^p, \quad a'_1 = c_{10} + c_{11}t_2 + c_{1p}t_2^p, \quad u' = c_{p0} + c_{p1}t_2 + c_{pp}t_2^p.$$
Assume that in both frames $\delta$ is finite and not attained and $\xi \ge \chi$. By Theorem 9.35.20 in both frames, $a = c_{1p}$ and $b = c_{p1}$ are not $0$, $p\delta_2 = \nu(a) + \lambda_1$ and $p\delta_1 = \nu(b) + \lambda_2$.

The frame $\mathcal{F}_2$. Put $W_2 = u + a_1^p$. Since the Frobenius map is additive,
$$W_2 = Q(t_1), \qquad Q = (c_{0p} + c_{01}^p) + aX + (c_{pp} + c_{11}^p)X^p + b^pX^{p^2} \in h(K_0)[X] \subseteq B_2[X].$$
The polynomial $Q$ is not constant, since $a \ne 0$, and $Q^{[p^2]} = b^p \ne 0$. By (Str) in $\mathcal{F}_1$,
$$\nu(W_2) < \mu_Q \le w_{p^2}(Q) = p\nu(b) + p^2\lambda_1.$$
By (Xi) in $\mathcal{F}_2$, $\xi_2 \ge \chi_2$ gives $\nu(W_2) \ge p^2\delta_2 + p(p - 1)\lambda_2 = p(\nu(a) + \lambda_1) + p(p - 1)\lambda_2$. We divide by $p$:
$$\text{(I)} \qquad \nu(a) + \lambda_1 + (p - 1)\lambda_2 < \nu(b) + p\lambda_1.$$

The frame $\mathcal{F}_1$. In the same way $W_1 = u' + a_1'^p = Q'(t_2)$ with
$$Q' = (c_{p0} + c_{10}^p) + bX + (c_{pp} + c_{11}^p)X^p + a^pX^{p^2} \in N_1[X].$$
(Str) in $\mathcal{F}_2$ gives $\nu(W_1) < p\nu(a) + p^2\lambda_2$. By (Xi) in $\mathcal{F}_1$ and $p\delta_1 = \nu(b) + \lambda_2$,
$$\text{(II)} \qquad \nu(b) + \lambda_2 + (p - 1)\lambda_1 < \nu(a) + p\lambda_2.$$

We add (I) and (II), and we get $\nu(a) + \nu(b) + p(\lambda_1 + \lambda_2) < \nu(a) + \nu(b) + p(\lambda_1 + \lambda_2)$. This is a contradiction. All the terms are finite, because $a, b \ne 0$ and $\lambda_1, \lambda_2$ are finite. $\square$

Theorem 9.35.21 is Theorem 9.35.15, part 2, with $\gamma_1 = \gamma_2 = 0$ from Theorem 9.35.20, for a larger family that also has the terms $c_{p0}t_1^p$ and $c_{0p}t_2^p$. It contains the unattained part of Theorem 9.35.17 without the restriction to monomials and to the data (S2). It does not exclude attained double obstructions.

**Corollary 9.35.22 (defect steps in the nine term family).** Let $(t_1, t_2)$ be independent over $h(K_0)$, and let $\wp(\theta) = g$ be a defect step over $N_2$ with $g$ in the nine term family. Assume (Sm) for the representative $g$ in each of $\mathcal{F}_1$ and $\mathcal{F}_2$ that is in case (iii) of Theorem 9.35.4 or in an attained obstruction. Then (a), (b) and (c) of Theorem 9.28.27 hold, and $N_2(\theta)$ is henselian rational in the form (b).

Status: a result of this project from the p7 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The element $g$ is a representative of degree at most $p$ in both frames. A frame in case (iii) with (Sm) makes $[g]_{N_2}$ ramified by Lemma 9.35.5, part 3. A frame with an attained obstruction and (Sm) makes $[g]_{N_2}$ ramified by Lemma 9.35.6. A defect step excludes both, by Lemma 9.28.2. So each frame is in case (0), (i) or (ii) of Theorem 9.35.4, or in an unattained obstruction. By Theorem 9.35.21, the two frames do not both have an unattained obstruction. Take a frame in case (0), (i) or (ii), with the coordinate $W$ and the partner $z$: $z = t_1$ if $W = t_2$, and $z = t_2$ if $W = t_1$.

- If $[g]_{N_2}$ contains a t-coordinate $V$ of $N_2$ over $h(k(x, z))$ (case (i), or case (0) with $\vartheta + a_1 \ne 0$), then $N_2 = h(k(x, z, V))$, as in the proof of Theorem 9.35.18. This is (a).
- If $[g]_{N_2}$ meets $h(k(x, z))$ (case (ii), or case (0) with $\vartheta + a_1 = 0$), this is (Alt1') for the pair $(z, W)$, with $\lambda'_1 = \operatorname{dist}(z, K_0)$ finite by Lemma 9.35.19, part 4. Setting H holds for the pair $(z, W)$, since it holds for each pair of generators of $N_2$ (Section 3.60). Theorem 9.28.27, item 2, gives (a).

Then (a), (b) and (c) are equivalent by Theorem 9.28.27. $\square$

Corollary 9.35.22 leaves one case open in the nine term family, the mixed case. In it one frame has an unattained obstruction, and the other frame has an attained obstruction or is in case (iii), without (Sm). Theorem 9.35.15, part 2, does not exclude it. With $\gamma_1 = 0$ from Theorem 9.35.20, it only asks $\gamma_2 > 0$, and in an attained frame $p\delta_1 = \nu(u'_{od})$ can be much smaller than $\nu(b) + \lambda_2$, for example when $c_{p0}$ has a large odd part. A step in the mixed case needs the class $[a'_0]$ to have an element of value at most $p(\delta_1 + \nu(t_1))$ in the attained frame, as in Theorem 9.28.23, where the constant term is $t_1$.

The next proposition shows that an unattained obstruction is a property of the class, and not of the representative.

**Proposition 9.35.23 (an unattained obstruction is a property of the class).** Let $(B, L, W)$ be a frame, and let $g$ and $g'$ be representatives of degree at most $p$ in $W$ of the same class $[g]_L$. If $g$ has an unattained obstruction, then so has $g'$, with the same $\chi = D_B(g)$.

Consequently, let $(t_1, t_2)$ be independent over $h(K_0)$ in Setting H. If $[g]_{N_2}$ contains an element of the nine term family, then $[g]_{N_2}$ is not a double unattained obstruction: for each pair of representatives of degree at most $p$, one in $\mathcal{F}_1$ and one in $\mathcal{F}_2$, at least one of them does not have an unattained obstruction.

Status: a result of this project from the p7 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Theorem 9.32.19, part 2, $D_B(g) = \chi < 0$, it is not attained, and $[g]_L$ contains no t-coordinate of $L$ over $B$. Since $D_B(g)$ is finite, $[g]_L$ does not meet $B$ (Proposition 9.32.3, part 2). These are properties of the class. Now place $g'$ in Theorem 9.35.4.

- Case (0): $[g]_L$ contains a t-coordinate or meets $B$. This is excluded.
- Case (i): $[g]_L$ contains a t-coordinate. This is excluded.
- Case (ii): $[g]_L$ meets $B$. This is excluded.
- Case (iii): $D_B(g) \ge 0 > \chi$. This is excluded.
- An attained obstruction: $D_B(g)$ is attained by Theorem 9.35.3, part 2. This is excluded.

So $g'$ has an unattained obstruction, and its number $\chi'$ is $D_B(g') = D_B(g) = \chi$ by Theorem 9.32.19, part 2.

For the consequence, let $G$ be the element of the nine term family in $[g]_{N_2}$. It is a representative of degree at most $p$ in both frames. By Theorem 9.35.21, $G$ does not have an unattained obstruction in at least one frame $\mathcal{F}_i$. By the first part, no representative of degree at most $p$ of $[g]_{N_2}$ in $\mathcal{F}_i$ has an unattained obstruction. $\square$

The first part also lets us change the coefficients. In a frame with an unattained obstruction, we may change $a_0$, $a_1$ and $u$ by elements of $B$ of large value, without leaving the case. Indeed, the change of $g$ then has a positive value, so it lies in $\wp(L)$ by Lemma 4.2.19, and Proposition 9.35.23 applies. In Setting H, each element of $N_1$ can be approximated by polynomials in $t_1$ over $h(K_0)$, by Lemma 9.26.10, part 1, which is Lemma 4.5.8 over $(h(K_0), N_1, t_1)$. The same holds for $B_2$ and $t_2$. So a double unattained obstruction, if one exists, has two polynomial representatives:

- $P_1 \in h(K_0)[t_1, t_2]$, with all its exponents of $t_1$ in $\{0, 1, p\}$, for the frame $\mathcal{F}_1$;
- $P_2 \in h(K_0)[t_1, t_2]$, with all its exponents of $t_2$ in $\{0, 1, p\}$, for the frame $\mathcal{F}_2$;

and $P_1 - P_2 \in \wp(N_2)$. This remark uses only Lemma 4.2.19, Lemma 9.26.10, part 1, and Proposition 9.35.23.

**Proposition 9.35.24 (the formal two frame reduction).** Let $(t_1, t_2)$ be independent over $h(K_0)$, let $P_1$ and $P_2$ be as in the remark above, and assume that $P_1 - P_2 = \wp(C)$ with $C \in h(K_0)[t_1, t_2]$. Then $[P_1]_{N_2}$ contains an element of the nine term family. So $[P_1]_{N_2}$ is not a double unattained obstruction.

Status: a result of this project from the p7 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The elements $t_1$ and $t_2$ are algebraically independent over $h(K_0)$, so we may compare the coefficients of monomials. Let $C = \sum_{i, j}\gamma_{ij}t_1^it_2^j$. Then
$$\wp(C) = \sum_{i, j}\gamma_{ij}^pt_1^{pi}t_2^{pj} - \sum_{i, j}\gamma_{ij}t_1^it_2^j,$$
and $P_1 - P_2$ has its support in the set $A = (\{0, 1, p\} \times \mathbb{N}) \cup (\mathbb{N} \times \{0, 1, p\})$ of exponent pairs.

We show that each $(i, j)$ in the support of $C$ has $i \le 1$ or $j \le 1$. If not, take $(i, j)$ in the support with $i, j \ge 2$ and $i + j$ as large as possible. The coefficient of $t_1^{pi}t_2^{pj}$ in $\wp(C)$ is $\gamma_{ij}^p - \gamma_{pi, pj}$. The pair $(pi, pj)$ has both entries at least $2$ and a larger sum than $(i, j)$, so it is not in the support of $C$. So the coefficient is $\gamma_{ij}^p \ne 0$. But $pi \ge 2p > p$ and $pj > p$, so $(pi, pj) \notin A$. This is a contradiction.

So $C = C_1 + C_2$, where $C_1 = \alpha(t_2) + t_1\beta(t_2)$ collects the monomials with $i \le 1$, and $C_2 = \gamma(t_1) + t_2\epsilon(t_1)$ collects the monomials with $i \ge 2$, which have $j \le 1$. Put
$$G = P_1 - \wp(C_1) = P_2 + \wp(C_2).$$
The element $\wp(C_1) = \alpha^p + t_1^p\beta^p - \alpha - t_1\beta$ has its exponents of $t_1$ in $\{0, 1, p\}$, and so has $P_1$. So $G$ has its exponents of $t_1$ in $\{0, 1, p\}$. In the same way, $\wp(C_2)$ and $P_2$ have their exponents of $t_2$ in $\{0, 1, p\}$, and so has $G$. So $G$ lies in the nine term family, and $G \in [P_1]_{N_2}$ since $C_1 \in N_2$. Proposition 9.35.23 gives the last claim. $\square$

The general case is open. If we only know that $P_1 - P_2 \in \wp(N_2)$, we can approximate the solution $C \in N_2$ by a polynomial $C'$ over $h(K_0)$, and we get $P_1 - P_2 = \wp(C') + E$ with $E \in h(K_0)[t_1, t_2]$ of a large positive value. The argument of Proposition 9.35.24 needs the monomials of $E$. But $E$ can be a sum of monomials of negative value with a large cancellation: the valuation of $N_2$ is not the Gauss valuation in $t_1$ and $t_2$, and by (Str) each nonconstant polynomial in a t-element has a value below all its weights. A split $E = E_1 + E_2$, with the exponents of $t_1$ in $E_1$ in $\{0, 1, p\}$, the exponents of $t_2$ in $E_2$ in $\{0, 1, p\}$, and both of positive value, would finish the reduction. We do not know how to find it. For representatives of degree at most $p$ in both frames, this is the only gap between Theorem 9.35.21 and the statement that no defect class is a double unattained obstruction.

### Part E. Representatives of degree above $p$

Parts A to D treat representatives of degree at most $p$. In this part we work in one frame $(B, L, W)$ and with a polynomial representative $F \in B[X]$ of any degree, so $F(W) \in [g]_L$. We reduce the degree as far as the weights allow, and we show that case (i) of Theorem 9.35.4 holds in every degree. Put
$$I(F) = \{i \ge 1 : F^{[i]} \ne 0 \text{ and } w_i(F) \le 0\},$$
the set of the indices of nonpositive weight.

**Lemma 9.35.25 (truncation keeps the indices of nonpositive weight).** Let $F \in B[X]$ be nonconstant. There is $b \in B$ such that, with $W' = W - b$ and
$$G = \sum_{i \in \{0\} \cup I(F)}F^{[i]}(b)X^i \in B[X],$$
the following hold.

1. $G(W') \in [F(W)]_L$.
2. $W'$ is a t-coordinate of $L$ over $B$ with $\operatorname{dist}(W', B) = \lambda$. So $(B, L, W')$ is a frame.
3. Let $j \ge 1$, and compute the weights of $G$ at $W'$. If $w_j(F) \le 0$, then $w_j(G) = w_j(F)$. If $w_j(F) > 0$, then $w_j(G) > 0$. So $I(G) = I(F)$, $\deg G = \max I(F)$ when $I(F)$ is not empty, and $\mu_G = \mu_F$ when $\mu_F \le 0$.
4. If $I(F)$ is empty, then $[F(W)]_L$ meets $B$.

Status: a result of this project from the p7 research notes, checked by the referee report on them. We use the repair of the report on the choice of $b$: it cites the algebraic point test, and it writes out the bound $\gamma > \lambda - w_i(F)/i$.

This statement is not in Lean.

*Proof.* Let $Z$ be the finite set of the roots in $\tilde\Omega$ of the nonconstant $F^{[i]}$ with $F^{[i]} \ne 0$ and $i \ge 0$. Each $z \in Z$ is algebraic over $B$. The element $W$ is a t-element over $B$, so it passes the algebraic point test (Definition 9.26.2, part 3), and $\nu(W - z) < \lambda$. With $\alpha = b' \in B$ the test also gives $\nu(W - b') < \lambda$ for each $b' \in B$, so $\lambda$ is not attained. Let $w_+$ be the least positive weight $w_i(F)$ with $i \ge 1$ and $F^{[i]} \ne 0$, or $\infty$ if there is none. The numbers $\nu(W - z)$ with $z \in Z$ and $\lambda - w_+/i$ with $1 \le i \le \deg F$ are finitely many numbers less than $\lambda$. So we can take $b \in B$ such that $\gamma = \nu(W - b)$ satisfies
$$\gamma > \nu(W - z) \text{ for all } z \in Z, \qquad \gamma > \lambda - w_+/i \text{ for } 1 \le i \le \deg F.$$
Then $\gamma < \lambda$.

The values at $b$. Let $F^{[i]} \ne 0$, and write $F^{[i]} = c\prod(X - z)$ with $c \in B$ and the $z$ in $Z$. Then $\nu(b - z) = \nu((b - W) + (W - z)) = \nu(W - z)$, because $\nu(W - b) > \nu(W - z)$. So $\nu(F^{[i]}(b)) = \nu(F^{[i]}(W)) = \beta_i(F)$.

(1) By the Taylor formula, $F(W) = \sum_{i \ge 0}F^{[i]}(b)W'^i$. Take a term with $i \ge 1$ and $i \notin I(F)$, and with $F^{[i]} \ne 0$. Then $w_i(F) > 0$, so $w_i(F) \ge w_+$ and $\gamma > \lambda - w_+/i \ge \lambda - w_i(F)/i$. So the term has the value
$$\beta_i(F) + i\gamma > \beta_i(F) + i\lambda - w_i(F) = 0.$$
So $F(W) - G(W')$ has a positive value, and it lies in $\wp(L)$ by Lemma 4.2.19.

(2) We have $B(W') = B(W)$, so $L = B(W')^h$. For $\alpha$ algebraic over $B$, $\nu(W' - \alpha) = \nu(W - (\alpha + b))$, and $\alpha + b$ is algebraic over $B$. So $W'$ passes the algebraic point test with the same distance $\lambda$, and it is a t-element over $B$ by Lemma 9.6.1.

(3) The Taylor formula for Hasse derivatives gives
$$F^{[j]}(W) = \sum_{i \ge j}\binom{i}{j}F^{[i]}(b)W'^{i - j},$$
and $G^{[j]}(W')$ is the same sum over the $i \ge j$ in $\{0\} \cup I(F)$. The difference $\Delta_j = F^{[j]}(W) - G^{[j]}(W')$ consists of the terms with $i \ge j$ and $i \notin I(F)$. For $i = j$ this term is $F^{[j]}(b)$, of the value $\beta_j(F)$, with the weight $w_j(F) > 0$. For $i > j$ and $F^{[i]} \ne 0$, the value of the term plus $j\lambda$ is at least
$$\beta_i(F) + (i - j)\gamma + j\lambda > \beta_i(F) + i\gamma > 0,$$
because $\gamma < \lambda$ and by the bound in (1). So $\nu(\Delta_j) + j\lambda > 0$. If $w_j(F) \le 0$, then $G^{[j]}(W') = F^{[j]}(W) - \Delta_j$ has the weight $w_j(F)$. If $w_j(F) > 0$, both parts have a positive weight. So $I(G) = I(F)$. For $d = \max I(F)$, the leading coefficient $F^{[d]}(b)$ of $G$ has the finite value $\beta_d(F)$, so $\deg G = d$. The equality of the minima follows.

(4) If $I(F)$ is empty, then $G = F(b) \in B$. $\square$

So in a fixed frame, the degree of the best polynomial representative is at most the largest index of nonpositive weight. In particular, if $w_i(F) > 0$ for every $i > p$, the class has a representative of degree at most $p$ in the coordinate $W - b$ of the same base. If moreover $w_i(F) > 0$ for $1 < i < p$, this representative has the form $a_0 + a_1W' + uW'^p$, and Theorem 9.35.4 applies in the frame $(B, L, W')$. Part D applies only as in (R1a) of Theorem 9.35.29 below.

The next proposition shows that the degree is not the right measure: the indices prime to $p$ never compete with the index $1$.

**Proposition 9.35.26 (indices prime to $p$ never dominate).** Let $F \in B[X]$ be nonconstant of degree $d$.

1. $M(F)$ consists of powers of $p$. If $F^{[k_0]} \ne 0$, $0 < i < k_0$ and $p \nmid \binom{k_0}{i}$, then $w_i(F) < w_{k_0}(F)$. In particular, if $p \nmid d$ and $d > 1$, then $w_1(F) < w_d(F)$.
2. Let $F = cX^d$ with $c \ne 0$, and let $p^e$ be the exact power of $p$ that divides $d$. Then $M(F) = \{p^e\}$. So if $p \nmid d$, then $cW^d$ is a t-coordinate of $L$ over $B$, in every degree $d$.

Status: a result of this project from the p7 research notes, checked by the referee report on them. We add the condition $0 < i$ in part 1, as the report asks.

Lean: part 1 is `Singularity.T5FrameClassification.mem_dominantSet_eq_pow`, `Singularity.T5FrameClassification.weight_lt_weight_add` and `Singularity.T5FrameClassification.weight_one_lt_weight_natDegree`, and the first claim of part 2 is `Singularity.T5FrameClassification.dominantSet_C_mul_X_pow` (tamnd/singularity-lean#1047). The theorem of Lucas enters through `choose_pow_mul_modEq` and `dvd_choose_pow_mul`. The last sentence of part 2, that $cW^d$ is a t-coordinate, needs Lemma 9.26.10, part 2, and is not in Lean. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* (1) This is Proposition 9.26.18, part 2, for the t-element $W$ over $B$. For $p \nmid d$, $\binom{d}{1} = d$ is not $0$ in $k$.

(2) We have $F^{[i]} = \binom{d}{i}cX^{d - i}$. For the $i$ with $\binom{d}{i} \ne 0$ in $k$,
$$w_i(F) = \nu(c) + (d - i)\nu(W) + i\lambda,$$
and this increases strictly with $i$, because $\lambda > \nu(W)$ by (Imm). Write $d = p^ed'$ with $p \nmid d'$. By the theorem of Lucas, for $0 < i < p^e$ some digit of $i$ in base $p$ at a position below $e$ is not $0$, while the digit of $d$ there is $0$, so $\binom{d}{i} = 0$ in $k$. Also $\binom{d}{p^e}$ is the lowest digit of $d'$ modulo $p$, which is not $0$. So the least index with a nonzero derivative is $p^e$, and $M(F) = \{p^e\}$. If $e = 0$, then $M(F) = \{1\}$, and Lemma 9.26.10, part 2, makes $cW^d$ a t-coordinate. $\square$

So a representative of high degree is not an obstruction by itself: $cW^{p + 1}$ is already a t-coordinate. The obstruction of Theorem 9.35.4, case (iv), is a property of the indices $1$ and $p$. The next theorem shows that case (i) of Theorem 9.35.4 holds in every degree, and that the other indices enter through one number.

**Theorem 9.35.27 (case (i) in every degree).** Let $F \in B[X]$ be nonconstant. Put $y = F^{[1]}(W)$ and $U = F^{[p]}(W)$, both in $L$, $\vartheta = U^{1/p}$, $\delta = \operatorname{dist}(\vartheta, B)$, $\chi = p(\delta + \lambda)$, $\xi = \nu(\vartheta + y) + \lambda$, and
$$\rho = \min\{w_i(F) : i \ge 2, i \ne p\},$$
with $\rho = \infty$ if no such $i$ has $F^{[i]} \ne 0$. Assume that
$$\xi < \min(\chi, \chi/p, \rho).$$
Then there are $b \in B$ with $\nu(\vartheta - b) > \nu(\vartheta + y)$ and $p(\nu(\vartheta - b) + \lambda) > \xi$. For each such $b$, the polynomial $F_b = F - b^pX^p + bX$ satisfies $F(W) - F_b(W) = \wp(bW)$ and $M(F_b) = \{1\}$. So $F_b(W)$ is a t-coordinate of $L$ over $B$ in $[F(W)]_L$ with the distance $\xi$. For $F = a_0 + a_1X + uX^p$ this is case (i) of Theorem 9.35.4, with $y = a_1$, $U = u$ and $\rho = \infty$.

Status: a result of this project from the p7 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* We have $(X^p)^{[i]} = \binom{p}{i}X^{p - i}$, which is $0$ for $0 < i < p$ and for $i > p$, and $1$ for $i = p$. Also $X^{[1]} = 1$ and $X^{[i]} = 0$ for $i \ge 2$. So $F_b^{[1]} = F^{[1]} + b$, $F_b^{[p]} = F^{[p]} - b^p$, and $F_b^{[i]} = F^{[i]}$ for the other $i \ge 1$. Also $F(W) - F_b(W) = b^pW^p - bW = \wp(bW)$.

The number $\xi < \chi/p$ means $\nu(\vartheta + y) < \delta$, and $\xi < \chi$ means $p(\delta + \lambda) > \xi$. The values $\nu(\vartheta - b)$ with $b \in B$ have the supremum $\delta$, so the required $b$ exist. For such $b$, $\nu(y + b) = \nu((\vartheta + y) - (\vartheta - b)) = \nu(\vartheta + y)$, so $w_1(F_b) = \xi$. Next, $F_b^{[p]}(W) = U - b^p = (\vartheta - b)^p$, so $w_p(F_b) = p\nu(\vartheta - b) + p\lambda > \xi$. For the other $i \ge 2$, $w_i(F_b) = w_i(F) \ge \rho > \xi$. So $M(F_b) = \{1\}$, and Lemma 9.26.10, part 2, makes $F_b(W)$ a t-coordinate. Its distance is $\mu_{F_b} = \xi$ by Proposition 9.26.6. $\square$

The top index can be lowered when its $p$-th root is well approximated.

**Lemma 9.35.28 (peeling the top index).** Let $F \in B[X]$ have the degree $d$ with $p \mid d$ and the leading coefficient $c_d$, and put
$$\chi_d = p\operatorname{dist}(c_d^{1/p}, B) + d\lambda.$$
For $b' \in B$, the polynomial $F_{new} = F - b'^pX^d + b'X^{d/p}$ satisfies $F(W) - F_{new}(W) = \wp(b'W^{d/p})$, $\deg F_{new} \le d$ and $F_{new}^{[d]} = c_d - b'^p$. If $d = p^s$, then moreover $F_{new}^{[i]} = F^{[i]}$ for each $i \ge 1$ not in $\{d, d/p\}$, and $F_{new}^{[d/p]} = F^{[d/p]} + b'$. If $\chi_d > 0$, then $[F(W)]_L$ meets $B$ or has a polynomial representative of degree less than $d$ in a coordinate $W - b$ with $b \in B$.

Status: a result of this project from the p7 research notes, checked by the referee report on them. We use the correction of the report: the derivatives of order $i \ge 1$ outside $\{d, d/p\}$ do not change.

This statement is not in Lean.

*Proof.* We have $\wp(b'W^{d/p}) = b'^pW^d - b'W^{d/p}$, which gives the first identity. The coefficient of $X^d$ in $F_{new}$ is $c_d - b'^p$, and the $d$-th Hasse derivative of $F_{new}$ is this constant. Let $d = p^s$. Then $\binom{d}{i} = 0$ in $k$ for $0 < i < d$, and $\binom{d/p}{i} = 0$ in $k$ for $0 < i < d/p$. So $(X^d)^{[i]} = 0$ for $1 \le i < d$, and $(X^{d/p})^{[i]}$ is $0$ for $1 \le i < d/p$ and for $i > d/p$, and $1$ for $i = d/p$. This gives the other derivatives.

Let $\chi_d > 0$. Since the supremum of $p\nu(c_d^{1/p} - b')$ over $b' \in B$ is $p\operatorname{dist}(c_d^{1/p}, B)$, there is $b' \in B$ with $p\nu(c_d^{1/p} - b') + d\lambda > 0$. Then $F_{new}^{[d]} = c_d - b'^p = (c_d^{1/p} - b')^p$ has a positive weight $w_d(F_{new})$, or it is $0$. So $I(F_{new}) \subseteq \{1, \dots, d - 1\}$. If $F_{new}$ is constant, the class meets $B$. Otherwise Lemma 9.35.25 gives a representative of degree $\max I(F_{new}) < d$, or the class meets $B$. $\square$

**Theorem 9.35.29 (the reduction in one frame).** Let $[g]_L$ contain $F(W)$ with $F \in B[X]$ nonconstant. Then $[g]_L$ meets $B$, or $[g]_L$ contains $G(W')$, where $W' = W - b$ with $b \in B$, $G \in B[X]$ has its monomials only in the degrees of $\{0\} \cup I(G)$ (weights at $W'$), $d = \deg G = \max I(G) \ge 1$, and one of the following holds.

- (R1a) $d \le p$ and $I(G) \subseteq \{1, p\}$. Then $G = a_0 + a_1X + uX^p$ with $a_0, a_1, u \in B$, and Theorem 9.35.4 and the first part of Proposition 9.35.23 apply in the frame $(B, L, W')$.
- (R1b) $d \le p$, and $I(G)$ contains an index $i$ with $1 < i < p$. This needs $p \ge 3$. Then $w_1(G) < w_i(G) \le 0$ by Proposition 9.35.26, part 1, $G$ does not have the form of Theorem 9.35.4, and only Theorem 9.35.27 applies, with $\rho \le w_i(G)$.
- (R2) $d > p$ and $p \nmid d$. Then $w_1(G) < w_d(G) \le 0$, and $d \notin M(G)$, by Proposition 9.35.26.
- (R3) $d > p$, $p \mid d$, and $\chi_d(G) = p\operatorname{dist}(c_d^{1/p}, B) + d\lambda \le 0$. This is the inseparable obstruction at the top index, the analogue of $\chi \le 0$ in the cases (iii) and (iv) of Theorem 9.35.4.

In each case, if the numbers of Theorem 9.35.27 for $G$ at $W'$ satisfy $\xi < \min(\chi, \chi/p, \rho)$, then $[g]_L$ contains a t-coordinate of $L$ over $B$.

Let $B$ be a standard frame in Setting H, with $(t_1, t_2)$ independent over $h(K_0)$, in case (R1a). Then the element $b$ can be taken in $h(K_0)$, because $\operatorname{dist}(t_1, B_2) = \operatorname{dist}(t_1, h(K_0))$ (Lemma 9.28.39, part 2) and $\operatorname{dist}(t_2, N_1) = \operatorname{dist}(t_2, h(K_0))$ (the condition (H)). Then $(t_1 - b, t_2)$, or $(t_1, t_2 - b)$, is again independent over $h(K_0)$, with the same $N_1$, $B_2$ and $N_2$. Theorem 9.35.21, Corollary 9.35.22 and Proposition 9.35.24 apply only when the class also has such a representative in the other standard frame of this pair, and Theorem 9.35.21 only to elements of the nine term family.

Status: a result of this project from the p7 research notes, checked by the referee report on them. We use the repair of the report on the case of degree at most $p$. The notes had one case (R1), with the claim that the classification of degree at most $p$ and Part D apply to it. The report showed that this is false for $p \ge 3$, because a middle index $1 < i < p$ can survive the truncation, and that Part D needs representatives in both frames. So the case is split into (R1a) and (R1b).

This statement is not in Lean.

*Proof.* Apply Lemma 9.35.25 to $F$. Either the class meets $B$, or we get $G$ with $\deg G = \max I(G)$ and monomials only in the degrees of $\{0\} \cup I(G)$. If $d = \deg G > p$, $p \mid d$ and $\chi_d(G) > 0$, apply Lemma 9.35.28 to $G$ in the frame $(B, L, W')$, and then Lemma 9.35.25 again. The degree drops at each such step, so the process stops. When it stops, the class meets $B$, or $d \le p$, or $d > p$ with $p \nmid d$, or $d > p$ with $p \mid d$ and $\chi_d \le 0$.

Let $d \le p$. Then $I(G) \subseteq \{1, \dots, p\}$. If $I(G) \subseteq \{1, p\}$, the monomials of $G$ lie in the degrees $0$, $1$ and $p$, which is (R1a). Otherwise $I(G)$ contains some $i$ with $1 < i < p$, and $\binom{i}{1} = i$ is not $0$ in $k$. Proposition 9.35.26, part 1, with $k_0 = i$ gives $w_1(G) < w_i(G)$, and $w_i(G) \le 0$ since $i \in I(G)$. This is (R1b). In (R2), Proposition 9.35.26, part 1, gives $w_1(G) < w_d(G)$, and $w_d(G) \le 0$ since $d \in I(G)$. (R3) is the remaining case. The last sentence is Theorem 9.35.27 in the frame $(B, L, W')$, which is a frame by Lemma 9.35.25, part 2.

The paragraph on standard frames. The element $b$ of Lemma 9.35.25 only needs $\nu(W - b)$ close enough to $\lambda$, and by the two equalities of distances it can be taken in $h(K_0)$. For $b \in h(K_0)$ we have $h(K_0)(t_1 - b) = h(K_0)(t_1)$, so $N_1$ does not change, and translation by $b$ keeps the algebraic point test and the distances. The other claims of the paragraph restate the hypotheses of Theorem 9.35.21, Corollary 9.35.22 and Proposition 9.35.24. $\square$

Here is an example of (R1b). Let $p = 3$, $\lambda = 0$ and $\nu(W) = -1$, and let $G = vX + cX^2 + uX^3$ with $\nu(v) = -10$, $\nu(c) = -5$ and $\nu(u) = -4$. The weights are $w_1(G) = \nu(v + 2cW) = -10$, since $\nu(2cW) = -6$, then $w_2(G) = \nu(c) = -5$ (the derivative $G^{[2]} = c + 3uX = c$ in characteristic $3$), and $w_3(G) = \nu(u) = -4$. So $I(G) = \{1, 2, 3\}$, and the index $2$ survives the truncation. Here Theorem 9.35.4 does not apply to $G$, but Theorem 9.35.27 applies with $\rho = -5$.

### Part F. The twisted coordinate

This part returns to the purely inseparable step of Section 3.60. In strict case (ii), Proposition 9.32.15 shows that no untwisted element is a coordinate that keeps $(x, t_1)$, and it leaves the twisted elements open. Here we give a necessary condition for every element and every $p$, and a family of twisted elements that are coordinates. In this part the letters $A$, $B$ and $C$ denote elements of $N_1$, as in Section 3.60, and the only frame is $\mathcal{F}_2$.

The setting of Part F. Assume (T), so $\mathcal{F}_2 = (N_1, N_2, t_2)$ is a frame with $\lambda_2 = \operatorname{dist}(t_2, N_1)$. All weights in this part are taken in $\mathcal{F}_2$. Let
$$a = A + Ct_2 + Bt_2^p, \qquad A, B, C \in N_1, \quad C \ne 0, \quad a \notin N_2^p,$$
let $\theta^p = a$, and let $F' = N_2(\theta)$, of degree $p$ over $N_2$. Put $\beta = B^{1/p}$, $\delta = \operatorname{dist}(\beta, N_1)$ and
$$F_a = A + CX + BX^p \in N_1[X],$$
so that $F_a(t_2) = a = \theta^p$. By Lemma 3.60.25, $a$ is in case (ii) if and only if $\beta \notin N_1$ and $p\delta + (p - 1)\lambda_2 \le \nu(C)$. We say *strict case (ii)* when moreover $p\delta + (p - 1)\lambda_2 < \nu(C)$. In case (ii), $\delta$ is finite, and Lemma 9.32.18 in the frame $\mathcal{F}_2$ gives $\operatorname{dist}(\beta, N_2) = \delta$.

The elements $1, \theta, \dots, \theta^{p - 1}$ form a basis of $F'$ over $N_2$. So each $V \in F' \setminus N_2$ is
$$V = \sum_{j = 0}^{p - 1}v_j\theta^j, \qquad v_j \in N_2,$$
and some $v_j$ with $j \ge 1$ is not $0$. We call $V$ *untwisted* if $v_1 \in N_1$ and $v_j = 0$ for $j \ge 2$, that is, $V = v_0 + d\theta$ with $v_0 \in N_2$ and $d \in N_1 \setminus \{0\}$. Otherwise $V$ is *twisted*. These are the elements of Proposition 9.32.15, and the names follow the remark after its proof.

The coordinates that keep $(x, t_1)$ are found through the $p$-th power. By Lemma 3.60.6, part 4, with $z = (x, t_1)$,
$$F' = h(k(x, t_1, V)) \iff V \notin N_2 \text{ and } N_2 = h(k(x, t_1, V^p)).$$
Lemma 3.60.6 is stated in Setting H, but its part 4 holds for all data of Target T5 by Corollary 9.24.27, part 3. Since $h(k(x, t_1, V^p)) = N_1(V^p)^h$, the right side says that $V^p$ is a t-coordinate of $N_2$ over $N_1$ (Lemma 9.32.2, part 2). For $V = \sum_jv_j\theta^j$ we have $V^p = \sum_jv_j^pa^j$. If $v_j = G_j(t_2)$ with $G_j \in N_1[X]$, then
$$V^p = F(t_2), \qquad F = \sum_{j = 0}^{p - 1}G_j^pF_a^j \in N_1[X].$$
So we need the Hasse derivatives of such polynomials.

**Lemma 9.35.30 (Hasse derivatives of the $p$-th power of a candidate).** Let $1 \le j < p$.

1. $(F_a^j)^{[i]} = \binom{j}{i}C^iF_a^{j - i}$ for $1 \le i < p$, which is $0$ for $i > j$, and $(F_a^j)^{[p]} = jBF_a^{j - 1}$.
2. Let $G_0, \dots, G_{p - 1} \in N_1[X]$ and $F = \sum_{j < p}G_j^pF_a^j$. Then
$$F^{[1]} = C\sum_{j < p}jG_j^pF_a^{j - 1}, \qquad F^{[p]} = \sum_{j < p}\big(jBG_j^pF_a^{j - 1} + (G_j^{[1]})^pF_a^j\big).$$
3. Put
$$V'_G = \sum_{1 \le j < p}jG_j(t_2)\theta^{j - 1}, \qquad U_G = \sum_{j < p}G_j^{[1]}(t_2)\theta^j,$$
both in $F'$. Then $F(t_2) = \big(\sum_jG_j(t_2)\theta^j\big)^p$, $F^{[1]}(t_2) = C(V'_G)^p$ and $F^{[p]}(t_2) = (\beta V'_G + U_G)^p$.

Status: a result of this project from the p6 research notes, checked by the referee report on them.

Lean: part 1 is `Singularity.T5FrameClassification.hasseDeriv_linPoly_pow_of_lt` and `Singularity.T5FrameClassification.hasseDeriv_p_linPoly_pow`, part 2 is `Singularity.T5FrameClassification.hasseDeriv_sum_pow_mul_linPoly`, and part 3 is `Singularity.T5FrameClassification.eval_sum_pow_mul_linPoly` (tamnd/singularity-lean#1047). In Lean $F_a$ is `linPoly p A C B`, and part 3 has $B = \beta^p$ and $F_a(t_2) = \theta^p$ as hypotheses.

*Proof.* The polynomial $F_a$ has $F_a^{[1]} = C$ and $F_a^{[p]} = B$, and $F_a^{[i]} = 0$ for $1 < i < p$ and for $i > p$, because $\binom{p}{i} = 0$ in $k$ for $0 < i < p$ (Lucas). The Leibniz rule for $j$ factors says that $(F_a^j)^{[n]}$ is the sum, over the ordered tuples $(i_1, \dots, i_j)$ with $i_1 + \dots + i_j = n$, of the products $F_a^{[i_1]}\cdots F_a^{[i_j]}$. Only the tuples with entries in $\{0, 1, p\}$ contribute. (1) For $1 \le i < p$ the entries are $0$ and $1$, with exactly $i$ ones. There are $\binom{j}{i}$ such tuples, and each gives $C^iF_a^{j - i}$. For $n = p$, a tuple of $j < p$ entries from $\{0, 1, p\}$ with the sum $p$ cannot have only zeros and ones, because it has fewer than $p$ entries. So it has exactly one entry $p$ and all other entries $0$. There are $j$ such tuples, and each gives $BF_a^{j - 1}$.

(2) By (HD1), $(G^p)^{[n]} = 0$ for $p \nmid n$, and $(G^p)^{[p]} = (G^{[1]})^p$. The Leibniz rule for the two factors $G_j^p$ and $F_a^j$ gives $(G_j^pF_a^j)^{[1]} = G_j^p(F_a^j)^{[1]} = jCG_j^pF_a^{j - 1}$ and
$$(G_j^pF_a^j)^{[p]} = G_j^p(F_a^j)^{[p]} + (G_j^{[1]})^pF_a^j = jBG_j^pF_a^{j - 1} + (G_j^{[1]})^pF_a^j.$$
For $j = 0$ the same formulas hold, with $F_a^0 = 1$. We add over $j$.

(3) At $t_2$ we have $F_a(t_2) = \theta^p$ and $B = \beta^p$. The integer $j$ satisfies $j^p = j$ in $\mathbb{F}_p$, and the map $y \mapsto y^p$ is additive. So
$$F^{[1]}(t_2) = C\sum_jj^pG_j(t_2)^p\theta^{p(j - 1)} = C(V'_G)^p,$$
and in the same way $F^{[p]}(t_2) = \sum_j\big((j\beta G_j(t_2)\theta^{j - 1})^p + (G_j^{[1]}(t_2)\theta^j)^p\big) = (\beta V'_G + U_G)^p$. The formula for $F(t_2)$ is the same computation. $\square$

**Theorem 9.35.31 (a necessary condition for every candidate).** In the setting of Part F, let $V \in F'$ satisfy $F' = h(k(x, t_1, V))$. Then
$$\nu(C) < p\operatorname{dist}(\beta, F') + (p - 1)\lambda_2.$$
In case (ii) this forces $\operatorname{dist}(\beta, F') > \delta$. If $V$ is untwisted, the inequality contradicts case (ii). So in case (ii) no untwisted element $v_0 + d\theta$, with $v_0 \in N_2$ and $d \in N_1 \setminus \{0\}$, keeps $(x, t_1)$. This is Proposition 9.32.15 again. It contains Proposition 3.60.28, which is the case $v_0/d \in N_1 + N_1t_2$, that is, $V/d = \theta - B_0t_2 - D$ with $B_0, D \in N_1$.

Status: a result of this project from the p6 research notes, checked by the referee report on them. For $p = 2$ it is in the p5 research notes. We use the repair of the report on the scope of Proposition 3.60.28: that proposition covers only the elements with $v_0/d \in N_1 + N_1t_2$, and the statement for all untwisted elements comes from the theorem itself.

This statement is not in Lean.

*Proof.* Since $V \notin N_2$, write $V = \sum_jv_j\theta^j$ as above. By the remarks before Lemma 9.35.30, $V^p$ is a t-coordinate of $N_2$ over $N_1$. Lemma 9.26.10, part 3 (Lemma 4.5.11 for the two t-coordinates $t_2$ and $V^p$), gives a number $\varepsilon$ such that each $F \in N_1[X]$ with $\nu(V^p - F(t_2)) > \varepsilon$ has $M(F) = \{1\}$. The number $\varepsilon$ does not depend on $F$.

Let $\Lambda$ be a large real number. By Lemma 9.26.10, part 1, there are $G_j \in N_1[X]$ with $\nu(v_j - G_j(t_2)) > \Lambda$ for $0 \le j < p$. Put $F = \sum_jG_j^pF_a^j$. Then
$$V^p - F(t_2) = \sum_j\big(v_j - G_j(t_2)\big)^pa^j$$
has a value greater than $p\Lambda + \min(0, (p - 1)\nu(a))$. For $\Lambda$ large this is greater than $\varepsilon$, so $M(F) = \{1\}$.

Put $V' = \sum_{1 \le j < p}jv_j\theta^{j - 1}$. Some $v_j$ with $j \ge 1$ is not $0$, the integer $j$ is a unit in $\mathbb{F}_p$, and $1, \theta, \dots, \theta^{p - 2}$ are linearly independent over $N_2$. So $V' \ne 0$. Also
$$V'_G - V' = \sum_{1 \le j < p}j\big(G_j(t_2) - v_j\big)\theta^{j - 1}$$
has a value greater than $\Lambda + \min_j(j - 1)\nu(\theta)$, so $\nu(V'_G) = \nu(V')$ for $\Lambda$ large. By Lemma 9.35.30, part 3,
$$w_1(F) = \nu(C) + p\nu(V') + \lambda_2,$$
$$w_p(F) = p\nu(\beta V'_G + U_G) + p\lambda_2 = p\nu(V') + p\nu\big(\beta + U_G/V'_G\big) + p\lambda_2 \le p\nu(V') + p\operatorname{dist}(\beta, F') + p\lambda_2,$$
because $-U_G/V'_G \in F'$. Since $M(F) = \{1\}$, $w_1(F) < w_p(F)$. This gives the inequality.

In case (ii), $p\delta + (p - 1)\lambda_2 \le \nu(C) < p\operatorname{dist}(\beta, F') + (p - 1)\lambda_2$, so $\operatorname{dist}(\beta, F') > \delta$.

Let $V = v_0 + d\theta$ be untwisted. Take $G_1 = d$, a constant, and $G_j = 0$ for $j \ge 2$. Then $V'_G = d$ and $U_G = G_0^{[1]}(t_2) \in N_2$. So $\nu(\beta + U_G/d) \le \operatorname{dist}(\beta, N_2) = \delta$, and the same comparison of $w_1(F)$ and $w_p(F)$ gives $\nu(C) < p\delta + (p - 1)\lambda_2$. This is the negation of case (ii). The claim on Proposition 3.60.28 holds because $\theta - B_0t_2 - D = (v_0 + d\theta)/d$ with $d = 1$ and $v_0 = -B_0t_2 - D$, and dividing $V$ by $d \in N_1$ does not change $h(k(x, t_1, V))$. $\square$

The proof shows where a twisted element can win. For an untwisted element, $U_G/V'_G$ lies in $N_2$, and $N_2$ approximates $\beta$ only to $\delta$. For a twisted element, $U_G/V'_G$ can lie in $F' \setminus N_2$, and $F'$ can approximate $\beta$ better. For $p = 2$ the only twist is $v_1 \in N_2 \setminus N_1$. For $p > 2$ there is a second twist: an element with $v_j \ne 0$ for some $j \ge 2$ makes $V'_G$ a nonconstant polynomial in $\theta$, so $U_G/V'_G$ can lie in $F' \setminus N_2$ even when all $v_j$ lie in $N_1$. In both cases Theorem 9.35.31 says that the twist must give an approximation of $\beta$ in $F'$ that is strictly better than $\delta$.

The simplest twist multiplies $\theta$ by $t_2 + b$.

**Proposition 9.35.32 (the twisted family $(t_2 + b)\theta + ct_2$).** In the setting of Part F, let $b, c \in N_1$ and $V = (t_2 + b)\theta + ct_2$. Then $V^p = F(t_2)$ with
$$F = (X + b)^pF_a + c^pX^p = Ab^p + Cb^pX + (A + Bb^p + c^p)X^p + CX^{p + 1} + BX^{2p}.$$
The Hasse derivatives of $F$ of positive order that can be nonzero are
$$F^{[1]} = C(X + b)^p, \quad F^{[p]} = A + Bb^p + c^p + CX + 2BX^p, \quad F^{[p + 1]} = C, \quad F^{[2p]} = B,$$
and $F^{[p]}(t_2) = (\theta + (t_2 + b)\beta + c)^p$. Assume that
$$\text{(C1}_p\text{)} \quad \nu(A + Bb^p + c^p + Ct_2 + 2Bt_2^p) + (p - 1)\lambda_2 > \nu(C) + p\nu(t_2 + b),$$
$$\text{(C2}_p\text{)} \quad \nu(B) + (2p - 1)\lambda_2 > \nu(C) + p\nu(t_2 + b).$$
Then $F' = h(k(x, t_1, V))$. So $F'$ is HR with $x$ and $t_1$ kept. For $p = 2$ the term $2Bt_2^p$ is $0$.

Status: a result of this project from the p6 research notes, checked by the referee report on them. The case $p = 2$ is in the p5 research notes. We use the repair of the report on the p5 notes on its relation to Question 9.32.17, stated after the proof.

This statement is not in Lean.

*Proof.* Since $(X + b)^p = X^p + b^p$, the product $(X^p + b^p)(A + CX + BX^p) + c^pX^p$ is the displayed polynomial. Also $V^p = (t_2^p + b^p)a + c^pt_2^p = F(t_2)$.

The derivatives. By Lucas, $\binom{p + 1}{i} \ne 0$ in $k$ only for $i \in \{0, 1, p, p + 1\}$, with the value $1$ there, and $\binom{2p}{i} \ne 0$ only for $i \in \{0, p, 2p\}$, with $\binom{2p}{p} = 2$ in $k$. Also $\binom{p}{i} = 0$ for $0 < i < p$. So $F^{[1]} = Cb^p + CX^p = C(X + b)^p$, $F^{[p]} = (A + Bb^p + c^p) + CX + 2BX^p$, $F^{[p + 1]} = C$, $F^{[2p]} = B$, and the other derivatives of positive order are $0$. For the last identity,
$$(\theta + (t_2 + b)\beta + c)^p = a + (t_2^p + b^p)B + c^p = A + Bb^p + c^p + Ct_2 + 2Bt_2^p.$$

The weights. They are
$$w_1 = \nu(C) + p\nu(t_2 + b) + \lambda_2, \quad w_p = \nu(F^{[p]}(t_2)) + p\lambda_2, \quad w_{p + 1} = \nu(C) + (p + 1)\lambda_2, \quad w_{2p} = \nu(B) + 2p\lambda_2.$$
The element $t_2$ is a t-element over $N_1$, so $\nu(t_2 + b) < \lambda_2$ by the algebraic point test (Definition 9.26.2, part 3) at the point $-b \in N_1$. So $w_1 < w_{p + 1}$. The conditions (C1$_p$) and (C2$_p$) say $w_1 < w_p$ and $w_1 < w_{2p}$. So $M(F) = \{1\}$, and by Lemma 9.26.10, part 2, $V^p = F(t_2)$ is a t-coordinate of $N_2$ over $N_1$. So $N_2 = N_1(V^p)^h = h(k(x, t_1, V^p))$. Also $V \notin N_2$: otherwise $\theta = (V - ct_2)/(t_2 + b) \in N_2$, because $t_2 + b \ne 0$. Lemma 3.60.6, part 4, with $z = (x, t_1)$ gives $F' = h(k(x, t_1, V))$. $\square$

The converse holds for each fixed $V$ of the family. If $F' = h(k(x, t_1, V))$, then $V^p$ is a t-coordinate of $N_2$ over $N_1$, and Lemma 9.26.10, part 3, gives $\varepsilon$ as in the proof of Theorem 9.35.31. Since $\nu(V^p - F(t_2)) = \infty > \varepsilon$, $M(F) = \{1\}$, so $w_1 < w_p$ and $w_1 < w_{2p}$. So $F' = h(k(x, t_1, V))$ if and only if (C1$_p$) and (C2$_p$) hold.

Proposition 9.35.32 gives a positive answer, for every $p$ and for a family of representatives $F$ of degree $2p > p$, to the analogue of Question 9.32.17 in the frame $\mathcal{F}_2$ with the partner $t_1$ and twisted candidates. Question 9.32.17 itself is posed in the frame $(B_2, N_2, s_1)$, for the untwisted candidates $F_a + G^p$ with $G \in B_2[X]$, and Proposition 9.35.32 does not answer it. The twist acts in two ways: the choice of $b$ makes $w_1$ small through $\nu(t_2 + b)$, and the choice of $c$ makes $w_p$ large through a cancellation in $A + Bb^p + c^p$.

**Theorem 9.35.33 (the cancellation case).** In the setting of Part F, assume that
$$A = -(b_0^pB + c_0^p) \quad \text{with } b_0, c_0 \in N_1,$$
and put $V = (t_2 + b_0)\theta + c_0t_2$. Then $F^{[p]}(t_2) = Ct_2 + 2Bt_2^p$ for the polynomial $F$ of Proposition 9.35.32.

1. Let $p = 2$. Then $F' = h(k(x, t_1, V))$ if and only if
$$\text{(C1')} \quad 2\nu(t_2 + b_0) < \nu(t_2) + \lambda_2, \qquad \text{(C2')} \quad 2\nu(t_2 + b_0) + \nu(C) < \nu(B) + 3\lambda_2.$$
Condition (C1') holds when $\nu(t_2 + b_0) = \nu(t_2)$, for example when $\nu(b_0) > \nu(t_2)$.
2. Let $p$ be odd, and let $a$ be in case (ii). Then $\nu(Bt_2^p) < \nu(Ct_2)$, and (C1$_p$) is the condition
$$\text{(C1'')} \quad p\nu(t_2 + b_0) + \nu(C) < \nu(B) + p\nu(t_2) + (p - 1)\lambda_2.$$
Condition (C1'') implies (C2$_p$) and $\nu(b_0) = \nu(t_2 + b_0) < \nu(t_2)$. So $F' = h(k(x, t_1, V))$ if and only if
$$p\nu(b_0) + \nu(C) < \nu(B) + p\nu(t_2) + (p - 1)\lambda_2.$$
3. So, for every $p$, let $a$ be in case (ii) with the cancellation above and with $\nu(b_0)$ small enough, as in parts 1 and 2. Then $V$ is a twisted coordinate of $F'$ that keeps $(x, t_1)$. By Theorem 9.35.31, no untwisted element $v_0 + d\theta$ with $v_0 \in N_2$ and $d \in N_1 \setminus \{0\}$ keeps $(x, t_1)$. Proposition 3.60.28 is the special case $v_0/d \in N_1 + N_1t_2$.

Status: a result of this project from the p6 research notes, checked by the referee report on them. Part 1 is in the p5 research notes. We use three repairs of the report. In the proof of part 2 an inequality of the notes was strict, and it is only non-strict; the conclusion does not change, because (C1'') is strict. The exclusion in part 3 comes from Theorem 9.35.31, and Proposition 3.60.28 covers only a special case. The notes stated part 2 with the words "as far as this family decides", and the report shows that the equivalence holds outright. We state part 1 as an equivalence by the same argument.

This statement is not in Lean.

*Proof.* With $b = b_0$ and $c = c_0$ we have $A + Bb^p + c^p = 0$, so $F^{[p]}(t_2) = Ct_2 + 2Bt_2^p$. By Proposition 9.35.32 and the converse after its proof, $F' = h(k(x, t_1, V))$ if and only if (C1$_p$) and (C2$_p$) hold.

(1) For $p = 2$, $F^{[2]}(t_2) = Ct_2$. So (C1$_2$) reads $\nu(C) + \nu(t_2) + \lambda_2 > \nu(C) + 2\nu(t_2 + b_0)$, which is (C1'), and (C2$_2$) is (C2'). If $\nu(t_2 + b_0) = \nu(t_2)$, then (C1') says $\nu(t_2) < \lambda_2$, which holds by (Imm), since $t_2 \notin N_1$.

(2) We have $\nu(B) = p\nu(\beta) \le p\delta$, because $0 \in N_1$, and $\nu(t_2) < \lambda_2$. So
$$\nu(B) + (p - 1)\nu(t_2) < p\delta + (p - 1)\lambda_2 \le \nu(C),$$
that is, $\nu(Bt_2^p) < \nu(Ct_2)$. Since $2 \ne 0$ in $k$ for $p$ odd, $\nu(Ct_2 + 2Bt_2^p) = \nu(B) + p\nu(t_2)$. So (C1$_p$) is (C1'').

The right side of (C1'') is $\nu(B) - \nu(C) + (p - 1)\lambda_2 + \nu(C) + p\nu(t_2)$, and
$$\nu(B) - \nu(C) + (p - 1)\lambda_2 \le \nu(B) - p\delta \le 0$$
in case (ii). Equality is possible. So the right side of (C1'') is at most $\nu(C) + p\nu(t_2)$. Since (C1'') is strict, it gives $p\nu(t_2 + b_0) < p\nu(t_2)$, that is, $\nu(t_2 + b_0) < \nu(t_2)$. Then $\nu(b_0) = \nu((t_2 + b_0) - t_2) = \nu(t_2 + b_0)$.

Condition (C1'') implies (C2$_p$):
$$w_1 = \nu(C) + p\nu(t_2 + b_0) + \lambda_2 < \nu(B) + p\nu(t_2) + p\lambda_2 < \nu(B) + 2p\lambda_2 = w_{2p}.$$
So $F' = h(k(x, t_1, V))$ if and only if (C1'') holds. If (C1'') holds, then $\nu(b_0) = \nu(t_2 + b_0)$, and the last condition of part 2 holds. Conversely, assume the last condition. Its right side is at most $\nu(C) + p\nu(t_2)$, as above, so $\nu(b_0) < \nu(t_2)$. Then $\nu(t_2 + b_0) = \nu(b_0)$, and (C1'') holds.

(3) The element $V$ is twisted, because $v_1 = t_2 + b_0 \notin N_1$. The rest is parts 1 and 2 and Theorem 9.35.31. $\square$

The mechanism depends on the parity of $p$. For $p = 2$ the cancellation leaves $F^{[2]}(t_2) = Ct_2$, and $\nu(t_2 + b_0) = \nu(t_2)$ is enough for (C1'). For $p$ odd the term $2Bt_2^p$ remains. It dominates $Ct_2$, and its value is small. So the twist must make $w_1$ smaller still, and this needs an element $b_0$ of very negative value.

For $p = 2$ the cancellation is a condition on the choice of $t_2$. With $t'_2 = t_2 + b_0$, which is a t-element over $N_1$ with the same distance $\lambda_2$,
$$a = (c_0^2 + Cb_0) + Ct'_2 + Bt'^2_2.$$

The first example is the data of Section 3.60 for $p = 2$.

**Theorem 9.35.34 (a twisted coordinate in the data of Example 3.60.38).** Take the data (S2) with any $\kappa \notin X$, so (T) holds and $\lambda_2 = 0$. Let
$$a_3 = B^3 + t_2 + Bt_2^2, \qquad \theta_3 = v^3 + \tau + vt_2, \qquad F' = N_2(\theta_3), \qquad V = (t_2 + B)\theta_3.$$
Then $F' = h(k(x, t_1, V))$. The element $a_3$ is in strict case (ii), so by Theorem 9.35.31 no untwisted element keeps $(x, t_1)$. The element $V$ is twisted. This holds for $\kappa_1 = 1$ (Proposition 3.60.41) and for $\kappa_1 \ne 1$ (Example 3.60.38), including $\kappa_1 = 0$.

Status: a result of this project from the p5 research notes, checked by the referee report on them. We use the repair of the report for $\kappa_1 = 0$: the notes gave the values of $\nu(t_2)$ and of the weight $w_2$ only for $\kappa_1 \ne 0$, and the case $\kappa_1 = 0$ is added below. We also use its repairs on the scope of the result and on the status of Question 3.60.42, stated after the proof.

This statement is not in Lean.

*Proof.* Here $A = B^3$, $C = 1$, the coefficient of $t_2^2$ is $B$, and $\beta = v$. Also $\theta_3^2 = v^6 + t_2 + v^2t_2^2 = a_3$. By the data (S2), $\delta = \operatorname{dist}(v, N_1) = (1 - \sqrt2)/2$, so $2\delta + \lambda_2 = 1 - \sqrt2 < 0 = \nu(C)$, and $v \notin N_1$. So $a_3$ is in strict case (ii), and $a_3 \notin N_2^2$ by Theorem 3.60.26, part 3. The cancellation of Theorem 9.35.33 holds with $b_0 = B$ and $c_0 = 0$, since $A = B^3 = b_0^2B$ in characteristic $2$. The polynomial of Proposition 9.35.32 is
$$F = B^5 + B^2X + X^3 + BX^4,$$
and its weights are
$$w_1 = 2\nu(t_2 + B), \quad w_2 = \nu(t_2), \quad w_3 = 0, \quad w_4 = \nu(B) = 2 - 2\sqrt2.$$
By Theorem 9.35.33, part 1, we must show $2\nu(t_2 + B) < \nu(t_2)$ and $2\nu(t_2 + B) < 2 - 2\sqrt2$. The leading term of $B = v^2$ is $x^{(2, -2)}$, of the value $2 - 2\sqrt2$, and the term of $t_2$ at the same exponent is $\kappa_1x^{(2, -2)}$.

- $\kappa_1 = 1$. By Proposition 3.60.41, part 2, $\nu(t_2 + B) = 8 - 6\sqrt2$, so $w_1 = 16 - 12\sqrt2$. Also $\nu(t_2) = 2 - 2\sqrt2$. Now $16 - 12\sqrt2 < 2 - 2\sqrt2$ if and only if $14 < 10\sqrt2$, which holds because $196 < 200$.
- $\kappa_1 \notin \{0, 1\}$. The terms at $x^{(2, -2)}$ have the sum $(\kappa_1 + 1)x^{(2, -2)} \ne 0$, so $\nu(t_2 + B) = 2 - 2\sqrt2$ and $w_1 = 4 - 4\sqrt2$. Also $\nu(t_2) = 2 - 2\sqrt2$, and $4 - 4\sqrt2 < 2 - 2\sqrt2$ because $2 < 2\sqrt2$.
- $\kappa_1 = 0$. Then $\nu(t_2) \ge 14 - 10\sqrt2 > 2 - 2\sqrt2 = \nu(B)$, so $\nu(t_2 + B) = 2 - 2\sqrt2$ and $w_1 = 4 - 4\sqrt2$. This is less than $2 - 2\sqrt2$ and less than $w_2 = \nu(t_2)$.

In each case (C1') and (C2') hold, and $F' = h(k(x, t_1, V))$. The element $V$ is twisted, because $v_1 = t_2 + B \notin N_1$. $\square$

We check the result against Theorem 9.35.31. Here $G_1 = X + B$ and $G_0 = 0$, so $V'_G = t_2 + B$ and $U_G = \theta_3$. Since $\theta_3 + (t_2 + B)v = v^3 + \tau + vt_2 + vt_2 + v^3 = \tau$, we get
$$\beta + U_G/V'_G = \frac{\tau}{t_2 + B}, \qquad \nu\Big(\beta + \frac{U_G}{V'_G}\Big) = \nu(\tau) - \nu(t_2 + B).$$
This is $5\sqrt2 - 7 > 0$ for $\kappa_1 = 1$, $\sqrt2 - 1 > 0$ for $\kappa_1 \notin \{0, 1\}$, and at least $(7 - 5\sqrt2) - (2 - 2\sqrt2) = 5 - 3\sqrt2 > 0$ for $\kappa_1 = 0$. In each case it is greater than $\delta = (1 - \sqrt2)/2$. The factor $t_2 + B$ removes the term $v^3$ of $\theta_3$, and this gives the better approximation of $\beta$ that Theorem 9.35.31 requires.

The twist must be the right one. Let $\kappa_1 \ne 0$, and consider $V = v_0 + t_2\theta_3$ with $v_0 \in N_2$. We show that no such $V$ keeps $(x, t_1)$. Take $G_1 = X$ and $G_0$ with $\nu(v_0 - G_0(t_2))$ large, as in the proof of Theorem 9.35.31. Then $w_1 = 2\nu(t_2) + \nu(C) + \lambda_2 = 4 - 4\sqrt2$, and
$$F^{[2]}(t_2) = \big(G_0^{[1]}(t_2) + \theta_3 + t_2v\big)^2 = \big(G_0^{[1]}(t_2) + v^3 + \tau\big)^2.$$
Since $v^3 = Bv$ with $B \in N_2$, $\operatorname{dist}(v^3, N_2) = \nu(B) + \operatorname{dist}(v, N_2) = (5 - 5\sqrt2)/2$, not attained. Also $\operatorname{dist}(\tau, N_2) = 0$ is larger. By (Dist), $\operatorname{dist}(v^3 + \tau, N_2) = (5 - 5\sqrt2)/2$, not attained. So $w_2 < 5 - 5\sqrt2 < 4 - 4\sqrt2 = w_1$, and $M(F) \ne \{1\}$ for every such $F$. By the first paragraph of the proof of Theorem 9.35.31, $V^2$ is not a t-coordinate of $N_2$ over $N_1$, and $F' \ne h(k(x, t_1, V))$. For $\kappa_1 = 0$ the same argument works, since then $w_1 = 2\nu(t_2) \ge 28 - 20\sqrt2 > 5 - 5\sqrt2$.

The data of Example 3.60.37 itself have $A = 0$ and $C = 1$, so $b_0 = c_0 = 0$ in Theorem 9.35.33, part 1, and $V = t_2\theta$ with $\theta = \tau + vt_2$. Condition (C1') says $\nu(t_2) < 0$, which holds. Condition (C2') says $2\nu(t_2) < 2 - 2\sqrt2$. For $\kappa_1 \ne 0$ it reads $4 - 4\sqrt2 < 2 - 2\sqrt2$, which holds. So $F' = h(k(x, t_1, t_2\theta))$ when $\kappa_1 \ne 0$. For $\kappa_1 = 0$, (C2') fails, and $t_2\theta$ is not a coordinate that keeps $t_1$. There the coordinate $\theta$ keeps $t_2$ (Example 3.60.37, part 6).

Consequences for Section 3.60. The first case of Question 3.60.42 is decided by Theorems 9.32.12 and 9.32.13: $B \notin L$, and $F'$ is HR with a coordinate that keeps $t_2$. Theorem 9.35.34 gives a second proof that $F'$ is HR in this case, now with $(x, t_1)$ kept. For Example 3.60.38 ($\kappa_1 \ne 1$) the handbook already has $F' = h(k(x, \theta_3, t_2))$, and Theorem 9.35.34 adds a coordinate that keeps $t_1$. So the exclusion of Proposition 3.60.28 concerns only untwisted elements. We do not claim that a twisted element keeps $t_1$ in all strict case (ii) data. We know it for the data $a_3$ of Example 3.60.38 and Proposition 3.60.41, for Example 3.60.37 with $\kappa_1 \ne 0$, and for the data of Theorem 9.35.33. The general part of Question 3.60.42 stays open.

The second example is for $p = 3$, where the term $2Bt_2^p$ of Theorem 9.35.33 does not vanish.

**Example 9.35.35 (a strict case (ii) for $p = 3$ with a twisted coordinate that keeps $t_1$).** Let $p = 3$, let $k$ be an algebraic closure of $\mathbb{F}_3$, so $k$ is countable and (K) holds, let $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Let $(p_i, q_i)$ be the pairs $(1, 1)$, $(7, 5)$, $(41, 29), \dots$ with $p_i^2 - 2q_i^2 = -1$. The numbers $e_i = p_i - q_i\sqrt2 = -1/(p_i + q_i\sqrt2)$ are negative and increase strictly to $0$. Put:

- $B = t_1 = \sum_ix_1^{3p_i}x_2^{-3q_i} \in H^3$, so $\nu(B) = 3e_1 = 3 - 3\sqrt2$ and $\operatorname{acc}(B) = 0$, and $N_1 = h(k(x, B))$;
- $C = 1$ and $\lambda_2 = -3$;
- $\zeta_i = (p_i - 1) - q_i\sqrt2$, so $x^{\zeta_i} = x_1^{p_i - 1}x_2^{-q_i}$, and the numbers $3\zeta_i = 3e_i - 3$ increase strictly to $-3$, with $3\zeta_1 = -3\sqrt2$;
- $b_0 = x_1^{-7}$, $c_0 = 0$ and $A = -x_1^{-21}B$;
- for $\kappa \notin X$ (Theorem 3.60.26, part 2), $t_2 = \sum_i\kappa_ix^{3\zeta_i}$ and
$$a = A + t_2 + Bt_2^3 = B(t_2 - x_1^{-7})^3 + t_2, \qquad \theta = \beta(t_2 - x_1^{-7}) + t_2^{1/3}.$$

Then $a$ is in strict case (ii), $F' = N_2(\theta)$ is immediate and not descended, and
$$F' = h(k(x, t_1, (t_2 + x_1^{-7})\theta)).$$
No untwisted element $v_0 + d\theta$ keeps $(x, t_1)$ (Theorem 9.35.31; Proposition 3.60.28 covers the elements with $v_0/d \in N_1 + N_1t_2$).

Status: a result of this project from the p6 research notes, checked by the referee report on them. The report recomputed every value in exact arithmetic in $\mathbb{Q}(\sqrt2)$. We use its repair of the citation in the last sentence and its repair of the remark after the proof.

This statement is not in Lean.

*Proof.* The element $B = (\sum_ix_1^{p_i}x_2^{-q_i})^3$ lies in $H^3$, and its support has the values $3e_i$, which accumulate at $0$. So $B \notin \hat K_0$ by Lemma 3.54.10, part 1. Proposition 3.60.27, part 1, gives $\lambda_1 < \infty$, (S), $B \in (N_1 \cap H^3) \setminus N_1^3$ and $\delta = \operatorname{acc}(B)/3 = 0$. Part 1 of that proposition does not use the elements $A$ and $C$. The element $A = -(x_1^{-7})^3B$ lies in $N_1 \cap H^3$, and $C = 1$. We have $(p - 1)\lambda_2 = -6 < 0 = \nu(C) - p\delta$. The $\zeta_i$ lie in $\Gamma$. So Theorem 3.60.26 applies with these choices. It gives (T), Setting H and strict case (ii) for $\kappa \notin X$, and $F'$ is immediate of degree $3$ and not descended. Strict case (ii) can also be seen directly: $3\delta + 2\lambda_2 = -6 < 0 = \nu(C)$. In characteristic $3$, $a = B(t_2^3 - x_1^{-21}) + t_2 = B(t_2 - x_1^{-7})^3 + t_2$.

The cancellation of Theorem 9.35.33 holds with $b_0 = x_1^{-7}$ and $c_0 = 0$, because $-(b_0^3B + c_0^3) = -x_1^{-21}B = A$. We check the last condition of Theorem 9.35.33, part 2. Since $\nu(t_2) \ge 3\zeta_1 = -3\sqrt2$,
$$\nu(B) + 3\nu(t_2) + 2\lambda_2 \ge (3 - 3\sqrt2) - 9\sqrt2 - 6 = -3 - 12\sqrt2,$$
and $3\nu(b_0) + \nu(C) = -21$. Now $-21 < -3 - 12\sqrt2$ if and only if $12\sqrt2 < 18$, which holds because $288 < 324$. So $F' = h(k(x, t_1, (t_2 + x_1^{-7})\theta))$. Also $\nu(b_0) = -7 < -3\sqrt2 \le \nu(t_2)$, because $49 > 18$, so $\nu(t_2 + b_0) = -7$.

For $\kappa_1 \ne 0$ the weights are
$$w_1 = 0 - 21 - 3 = -24, \quad w_3 = (3 - 12\sqrt2) - 9 = -6 - 12\sqrt2, \quad w_4 = 0 - 12 = -12, \quad w_6 = (3 - 3\sqrt2) - 18 = -15 - 3\sqrt2,$$
since $\nu(Ct_2 + 2Bt_2^3) = \nu(B) + 3\nu(t_2) = 3 - 12\sqrt2$. The weight $w_1$ is the strict minimum. For $\kappa_1 = 0$ the weight $w_3$ is larger, and the other weights do not change. The last sentence of the example is Theorem 9.35.33, part 3. $\square$

In this example the step also keeps $t_2$. By the argument of Proposition 3.60.27, part 2 (that proposition assumes $A \in K_0$, which fails here, since $A = -x_1^{-21}B$), $B = (a - t_2)/(t_2 - x_1^{-7})^3$ lies in $k(x, t_2, a)$. So $N_1 = h(k(x, B))$ is contained in $h(k(x, t_2, a))$, and $N_2 = h(k(x, t_2, a))$. Lemma 3.60.6, part 4, with $z = (x, t_2)$ and $V = \theta$ gives $F' = h(k(x, \theta, t_2))$. So Example 9.35.35 is the case $p = 3$ of what Theorem 9.35.34 does for Example 3.60.38: it adds a coordinate that keeps $(x, t_1)$ in a strict case (ii) where Theorem 9.35.31 excludes all untwisted ones. When $N_1$ is not of the form $h(k(x, B))$, Theorem 9.35.33, part 2, still applies, and then we know no coordinate that keeps $t_2$ in general.

For $p = 2$ we can state an exact criterion for the partner $t_1$. It is a reformulation: it does not say when the polynomials exist.

**Proposition 9.35.36 (an exact criterion for $p = 2$).** In the setting of Part F, let $p = 2$. Then $F' = h(k(x, t_1, V))$ for some $V \in F'$ if and only if there are $G_0, G_1 \in N_1[X]$ with $G_1(t_2) \ne 0$ such that for every $m \ge 1$
$$\text{(E}_m\text{)} \quad 2\nu\big(G_0^{[m]}(t_2) + G_1^{[m]}(t_2)\theta + G_1^{[m - 1]}(t_2)\beta\big) + (2m - 1)\lambda_2 > \nu(C) + 2\nu(G_1(t_2)).$$
In that case $V = G_0(t_2) + G_1(t_2)\theta$ works. Only the $m$ with $2m \le \deg(G_0^2 + G_1^2F_a)$ matter. Condition (E$_1$) is the condition in the proof of Theorem 9.35.31 for $p = 2$. Proposition 9.35.32 for $p = 2$ is the case $G_1 = X + b$ and $G_0 = cX$: there (E$_1$) is (C1$_2$), (E$_2$) is (C2$_2$), and (E$_m$) is empty for $m \ge 3$.

Status: a result of this project from the p6 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $F = G_0^2 + G_1^2F_a$. By (HD1) and the Leibniz rule, with $F_a^{[1]} = C$, $F_a^{[2]} = B$ and $F_a^{[i]} = 0$ for $i \ge 3$,
$$F^{[2m + 1]} = (G_1^{[m]})^2C, \qquad F^{[2m]} = (G_0^{[m]})^2 + (G_1^{[m]})^2F_a + (G_1^{[m - 1]})^2B.$$
At $t_2$, with $F_a(t_2) = \theta^2$ and $B = \beta^2$, $F^{[2m]}(t_2)$ is the square of the element in (E$_m$). So (E$_m$) says $w_{2m}(F) > w_1(F) = \nu(C) + 2\nu(G_1(t_2)) + \lambda_2$.

"If". Put $V = G_0(t_2) + G_1(t_2)\theta$. Then $V^2 = F(t_2)$. For $m \ge 1$, Proposition 9.26.18, part 1, with $g = G_1$ gives $\nu(G_1^{[m]}(t_2)) + m\lambda_2 > \nu(G_1(t_2))$, so $w_{2m + 1}(F) > w_1(F)$. With (E$_m$) for all $m \ge 1$ this gives $M(F) = \{1\}$. So $V^2$ is a t-coordinate of $N_2$ over $N_1$ by Lemma 9.26.10, part 2, and $N_2 = h(k(x, t_1, V^2))$. Also $V \notin N_2$, because $G_1(t_2) \ne 0$ and $\theta \notin N_2$. Lemma 3.60.6, part 4, gives $F' = h(k(x, t_1, V))$.

"Only if". Let $V = v_0 + v_1\theta$ with $v_1 \ne 0$ satisfy $F' = h(k(x, t_1, V))$. Take $G_0$ and $G_1$ as in the proof of Theorem 9.35.31 for a large $\Lambda$. Then $M(F) = \{1\}$ and $\nu(G_1(t_2)) = \nu(v_1) < \infty$, so $G_1(t_2) \ne 0$. For each $m \ge 1$, $w_1(F) < w_{2m}(F)$, which is (E$_m$). $\square$

A criterion in closed form would need the exact value of the approximation problem in $F'$ behind (E$_1$), (E$_2$), and so on, in the two unknowns $G_0$ and $G_1$. We do not know it.

The status of two questions. Question 9.28.53 for $M = N_2$ and $b = a$ asks for a pair $(u', V') \in \mathrm{Gen}^2(N_2)$ with $V' \in N_2^p[a] \setminus N_2^p$. Proposition 9.35.32, Theorem 9.35.33 and Example 9.35.35 give positive instances for every $p$ with $(u', V') = (t_1, V^p)$ and $V$ twisted. Indeed $N_2 = h(k(x, t_1, V^p))$, $V^p \in F'^p = N_2^p[a]$, and $V^p \notin N_2^p$ because $V \notin N_2$. Theorem 9.35.31 gives a necessary condition for every pair of the form $(t_1, V')$: with $V = V'^{1/p}$, Lemma 3.60.6, part 4, gives $F' = h(k(x, t_1, V))$, so $\nu(C) < p\operatorname{dist}(\beta, F') + (p - 1)\lambda_2$. The question with an arbitrary first member $u'$ is open. The general part of Question 3.60.42 is open too. By Theorem 9.35.31, an $F'$ in strict case (ii) with $\operatorname{dist}(\beta, F') \le (\nu(C) - (p - 1)\lambda_2)/p$ has no coordinate that keeps $(x, t_1)$, twisted or not.

### What stays open

1. The double unattained obstruction (Corollary 9.35.7). For representatives of degree at most $p$ with (Sm) in both standard frames, a counterexample to (Alt3) with the standard partners must be of this kind. We do not know whether one exists outside the four parameter family.
2. The mixed case of the nine term family (Corollary 9.35.22): one frame has an unattained obstruction, and the other frame has an attained obstruction or is in case (iii), without (Sm).
3. The steps that violate (Sm) in a frame, such as the steps of Theorem 9.28.23 in $\mathcal{F}_2$.
4. The general two frame reduction. Proposition 9.35.24 needs $P_1 - P_2 = \wp(C)$ with $C$ a polynomial in $t_1$ and $t_2$, and the case $P_1 - P_2 \in \wp(N_2)$ is open.
5. The cases (R1b), (R2) and (R3) of Theorem 9.35.29 when the numbers of Theorem 9.35.27 do not satisfy $\xi < \min(\chi, \chi/p, \rho)$.
6. The cases (Res-d.c) and (Y-dom), case (i), of Corollary 9.35.10, and the odd tie in (Res-d.a) when the class of $Y$ has no representative of degree at most $p$ in $\mathcal{F}_1$.
7. Question 9.32.9 in its literal form. It is now one attainment question (the remark after Corollary 9.35.14).
8. Question 9.32.17 in its own frame $(B_2, N_2, s_1)$. Proposition 9.35.32 answers only an analogue in $\mathcal{F}_2$ with twisted candidates.
9. The general part of Question 3.60.42: does a twisted coordinate keep $t_1$ in every strict case (ii)? Theorem 9.35.31 gives the necessary condition $\nu(C) < p\operatorname{dist}(\beta, F') + (p - 1)\lambda_2$, and Theorem 9.35.33 gives a sufficient condition: the cancellation $A = -(b_0^pB + c_0^p)$, that is, $A \in N_1^p + BN_1^p$, with $\nu(b_0)$ small enough. We know no twisted coordinate when $A \notin N_1^p + BN_1^p$.
10. Question 9.28.53 with an arbitrary first member $u'$.
11. A closed form of the criterion of Proposition 9.35.36 for $p = 2$, and any exact criterion for $p > 2$.

### Exercises

1. Let $p = 3$ and $F = (X + b)^3F_a + c^3X^3$ as in Proposition 9.35.32. Expand $F$ and compute all its Hasse derivatives of positive order. Check that $F^{[3]}(t_2) = (\theta + (t_2 + b)\beta + c)^3$. *Hint:* in characteristic $3$, $\binom{4}{i}$ is $1, 1, 0, 1, 1$ and $\binom{6}{i}$ is $1, 0, 0, 2, 0, 0, 1$ for $i = 0, \dots, 6$.
2. Prove that $\binom{2p}{p} \equiv 2$ and $\binom{p + 1}{p} \equiv 1$ modulo $p$, and that $\binom{2p}{i} \equiv 0$ modulo $p$ for $0 < i < 2p$ with $i \ne p$. *Hint:* write $2p$, $p + 1$ and $i$ in base $p$ and use Lucas's theorem.
3. In Lemma 9.35.30, take $p = 3$ and $j = 2$. Compute $(F_a^2)^{[i]}$ for $i = 1, 2, 3$ directly, by expanding $F_a^2 = (A + CX + BX^3)^2$, and compare with the lemma. *Hint:* $(F_a^2)^{[3]}$ should be $2BF_a$; the coefficient of $X^4$ in $F_a^2$ is $2BC$, and $\binom{4}{3} = 4 = 1$ in $\mathbb{F}_3$.
4. In Theorem 9.35.34, check that $\theta_3 + (t_2 + B)v = \tau$, and that $16 - 12\sqrt2 < 2 - 2\sqrt2$. *Hint:* $B = v^2$ and the characteristic is $2$; the inequality is $14 < 10\sqrt2$, and $196 < 200$.
5. In Example 9.35.35, check that $3\zeta_1 = -3\sqrt2$, that $-21 < -3 - 12\sqrt2$, that $-7 < -3\sqrt2$, and that $w_1 = -24$ is the strict minimum of the weights for $\kappa_1 \ne 0$. *Hint:* $288 < 324$ and $49 > 18$; also $-6 - 12\sqrt2 > -6 - 18 = -24$ and $-15 - 3\sqrt2 > -24$.
6. Let $p = 2$ and assume the cancellation $A = b_0^2B + c_0^2$ of Theorem 9.35.33. Show that $t'_2 = t_2 + b_0$ is a t-element over $N_1$ with $\operatorname{dist}(t'_2, N_1) = \lambda_2$, and that $a = (c_0^2 + Cb_0) + Ct'_2 + Bt'^2_2$. *Hint:* $\nu(t'_2 - c) = \nu(t_2 - (c - b_0))$ for $c \in N_1$, and $Bt_2^2 = Bt'^2_2 + Bb_0^2$ in characteristic $2$.
7. In the example of (R1b) after Theorem 9.35.29, check the three weights $w_1(G) = -10$, $w_2(G) = -5$ and $w_3(G) = -4$. *Hint:* $G^{[1]} = v + 2cX + 3uX^2 = v + 2cX$ in characteristic $3$.
8. In the data of Example 3.60.37 with $\kappa_1 = 0$, show that $t_2\theta$ is not a coordinate of $F'$ that keeps $t_1$, but that $\theta$ is a coordinate that keeps $t_2$. *Hint:* use the converse after Proposition 9.35.32 with $b = c = 0$, the bound $\nu(t_2) \ge 14 - 10\sqrt2$, and Example 3.60.37, part 6.
9. Let $p = 2$, $\lambda = 0$ and $\nu(W) = -1$ in a frame $(B, L, W)$, and let $g = a_1W + uW^2$ with $\delta = \operatorname{dist}(u^{1/2}, B)$ finite. Show that (Sm) holds, and compute $\chi$ and the bound $\xi \le \chi/2$ of Definition 9.35.1. *Hint:* (Sm) holds because $a_0 = 0$; $\chi = 2\delta$, and $\xi = \nu(u^{1/2} + a_1) \le \delta$.

### What this section does not prove

1. It does not prove T5-HR in any new cell. Theorem 9.35.18 proves henselian rationality only for the defect steps of the four parameter family.
2. It does not show that a double unattained obstruction exists, or that none exists. It does not answer the widened question of Definition 9.28.26 in general.
3. It does not decide the mixed case of the nine term family, the steps that violate (Sm), or the cases (R1b), (R2) and (R3) of Theorem 9.35.29 in general.
4. It does not answer Question 9.32.9 in its literal form, and it does not answer Question 9.32.17 in its own frame.
5. It does not answer the general part of Question 3.60.42. It proves that a twisted coordinate keeps $t_1$ only under the cancellation of Theorem 9.35.33, and in the examples of Theorem 9.35.34, Example 3.60.37 with $\kappa_1 \ne 0$, and Example 9.35.35.
6. It does not give a closed form of the criterion of Proposition 9.35.36, and it gives no exact criterion for $p > 2$.

### The next step

Two lines are now the natural continuation. The first is the double unattained obstruction. By Corollary 9.35.7 and Part C it is the only open configuration for representatives of degree at most $p$ with (Sm), and Theorem 9.35.15 gives the condition on the numbers $\gamma_1$ and $\gamma_2$ that it needs. A search for an example, or a proof that it does not exist, should start in the nine term family, where Theorem 9.35.20 computes $\gamma_1$. The second is the twisted coordinate. Theorem 9.35.31 turns the existence of a coordinate that keeps $t_1$ into an approximation problem for $\beta$ in $F'$, and Theorem 9.35.33 solves it when $A$ lies in $N_1^p + BN_1^p$ and $\nu(b_0)$ is small enough. The next case to study is $A \notin N_1^p + BN_1^p$, first for $p = 2$ with Proposition 9.35.36.

### Status

- Lemma 9.35.2, Theorem 9.35.3, Proposition 9.35.8, Proposition 9.35.9, Corollary 9.35.10, Theorem 9.35.13, Theorems 9.35.15 to 9.35.17 and Theorem 9.35.34 come from the p5 research notes. Theorem 9.35.4, Lemma 9.35.6 and Corollary 9.35.14 come from the p5 and p6 research notes. Lemma 9.35.5, Corollary 9.35.7, Proposition 9.35.11, Corollary 9.35.12, Theorem 9.35.18, Lemma 9.35.30, Theorem 9.35.31, Proposition 9.35.32, Theorem 9.35.33, Example 9.35.35 and Proposition 9.35.36 come from the p6 research notes. Lemma 9.35.19 to Theorem 9.35.29 come from the p7 research notes. Definition 9.35.1 collects notions from all three. A referee report checked each set of notes, and the section uses every repair of the reports. The Status line of each statement names the repairs it uses.
- The reports rejected no result of the notes, so no result is dropped. Some proved results of the notes are not stated separately. The cases $p = 2$ of Theorem 9.35.31, Proposition 9.35.32 and Theorem 9.35.33, part 1, are in the p5 notes, and the general statements contain them. A p5 result on double obstructions in a subfamily of the four parameter family is not stated, because Theorem 9.35.17 decides the defect steps of that family. Some facts of the p6 and p7 notes appear only as remarks. The heuristic paragraphs of the notes are not in this section.
- Parts of Theorem 9.35.3, Theorem 9.35.4, Proposition 9.35.8 and Proposition 9.35.9 are in Lean (tamnd/singularity-lean#1003 and #994, the modules T5FrameNormalization and T5FrameSuprema), as their Lean lines say.
- Lemma 9.35.2, Theorem 9.35.15 and Lemma 9.35.30 are in Lean (tamnd/singularity-lean#1047, the module T5FrameClassification). Proposition 9.35.26 is in Lean, except the last sentence of part 2. Lemma 9.35.16 is proved in Lean from the open statement `ParitySplit`, and Theorems 9.35.20 and 9.35.21 from the open statement `OddWeightLowerBound`. One step of Theorem 9.35.17 is in Lean. The fact (Str) of the setting is `Singularity.T5FrameClassification.val_eval_lt_minWeight`. The Lean lines give the details. None of the other statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two themes. The first is that a frame supremum is decided by two numbers, $\chi$ and $\xi$, except at an obstruction, and that the obstruction is a property of the class. This turns the question of Section 9.28 at the second level into a question on two frames at once. The second theme is the purely inseparable step of Section 3.60. The exclusion of Proposition 3.60.28 and Proposition 9.32.15 concerns only untwisted elements, and a twist by a factor $t_2 + b$ can give a coordinate that keeps $t_1$. The proofs of Part F use only the Hasse derivatives of Section 9.26, Lemma 9.26.10 and the algebra of $p$-th powers.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their limits, through Lemma 3.54.6, Lemma 3.54.10 and the partial sums of the Hahn series in Parts B, C and F.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and the algebraic point test for t-elements, through Lemma 9.6.1 and Definition 9.26.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and their embedding into the completion, and Artin-Schreier defect extensions (Lemma 9.28.2).
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Chapter VIII, Theorem 4.12 (a regular extension and a free extension are linearly disjoint), in Lemma 9.35.19.
