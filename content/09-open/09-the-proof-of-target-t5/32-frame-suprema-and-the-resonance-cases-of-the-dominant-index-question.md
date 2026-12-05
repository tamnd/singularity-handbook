---
title: "Frame suprema and the resonance cases of the dominant index question"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Frame suprema and the resonance cases of the dominant index question

Section 9.28 widened Question 9.6.11. The widened question asks, for one defect step $\wp(\theta) = g$ over $N_2$, whether the class $[g]_{N_2}$ meets the set $\mathrm{Gen}(N_2)$ of generators (Definition 9.28.26 and Theorem 9.28.27). For the steps $g = A + Y$ with a first level defect part, Proposition 9.28.47 left three open cases: (Res-r), (Res-d) and (Y-dom). Section 9.28 also left two questions on the purely inseparable part: Question 9.28.53, and the first open case of Section 3.60, Question 3.60.42. This section studies all of these with one tool.

The tool is a frame. A frame is a henselian base $B$, an immediate henselian extension $L$, and a t-coordinate $W$ of $L$ over $B$. At the second level there are two frames: the base $N_1$ with the coordinate $t_2$, and the base $h(k(x, t_2))$ with the coordinate $t_1$. In a frame each class of $L$ has a number, its frame supremum: the supremum of the distances to $B$ of the elements of the class. At the first level this number is always attained by a good representative (Theorem 4.4.4). Most of the section asks what happens to this at the second level.

The section has five parts. Part A sets up frames and proves an attainment criterion: a class contains a t-coordinate only if its frame supremum is attained, and the converse holds under a tie hypothesis (Proposition 9.32.3). Part B applies the criterion to the three open cases of Proposition 9.28.47. It decides the line where the frame supremum equals $-p$ for $A = t_1$ (Theorem 9.32.7), and it shows that the rest of (Res-d) is the widened question for the exchanged pair in general (Proposition 9.32.8). Part C decides both halves of the first case of Question 3.60.42: the element $B$ is not in $L$ (Theorem 9.32.12), and the step is henselian rational with a new coordinate (Theorem 9.32.13). Part D finds the reason why attainment fails at the second level. It is an immediate purely inseparable extension of the base (Theorem 9.32.19). It gives explicit defect steps over $N_2$ whose frame supremum is not attained, in each of the two frames (Theorem 9.32.21). One of them is a defect step of neither kind whose number $\mu^*$ is not attained (Corollary 9.32.22). Part E turns Theorem 9.32.19 into a decision procedure for classes of degree at most $p$ (Corollary 9.32.24), and into the criterion of Lemma 3.60.25 in every frame (Proposition 9.32.25).

The section does not prove T5-HR in any new cell, and it does not answer the widened question in general. Every defect step that it examines satisfies (Alt3) with one of the two standard partners. It refers to earlier sections only by number.

### Setting

We keep the setting of Sections 9.26 and 9.28: $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $N_2 = h(k(x, t_1, t_2))$, $\lambda_1 = \operatorname{dist}(t_1, h(K_0))$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$. The field $N_2$ is immediate over $K_0$. All fields lie in $\tilde\Omega$. The group $\Gamma$ is free, and for each $\gamma \in \Gamma$ there is a monomial $x^\gamma \in K_0$ with the value $\gamma$. We write $\wp(u) = u^p - u$, $[a]_B = a + \wp(B)$ for the class of $a$ over a field $B$, and $s([a]_B) = \sup_{c \in B}\nu(a - \wp(c))$ for its supremum. Put $B_2 = h(k(x, t_2))$. For a polynomial $P$, $P^{[i]}$ is its $i$-th Hasse derivative. Setting H, condition (T), the weights, $R$, $\mu^*$ and the two kinds are as in the Setting of Section 9.28.

We use the following facts. The first three are (W2) and (W3) of Section 9.28 and an identity that follows from (W2).

- (HD1) For a polynomial $C$, $(C^p)^{[i]} = 0$ if $p \nmid i$, and $(C^p)^{[pj]} = (C^{[j]})^p$.
- (HD2) Let $P = X + C^p - C$. Then $P^{[1]} = 1 - C^{[1]}$, and $P^{[i]} = (C^p)^{[i]} - C^{[i]}$ for $i \ge 2$. This is (HD1), since $X^{[1]} = 1$ and $X^{[i]} = 0$ for $i \ge 2$.
- (W3) If $\nu(u) > 0$, then $\nu(\wp(u)) = \nu(u)$. If $\nu(u) < 0$, then $\nu(\wp(u)) = p\nu(u)$.
- (D-close) Let $B$ be a field and $e, e' \in \tilde\Omega$ with $\nu(e - e') > \operatorname{dist}(e, B)$. Then $\operatorname{dist}(e', B) = \operatorname{dist}(e, B)$. Indeed, for $b \in B$ we have $\nu(e - b) \le \operatorname{dist}(e, B) < \nu(e - e')$, so $\nu(e' - b) = \nu(e - b)$.
- (D-add) Let $B$ be a field and $y_1, y_2 \in \tilde\Omega$ with $\operatorname{dist}(y_1, B) \ne \operatorname{dist}(y_2, B)$. Then $\operatorname{dist}(y_1 + y_2, B) = \min(\operatorname{dist}(y_1, B), \operatorname{dist}(y_2, B))$.

*Proof of (D-add).* For $b_1, b_2 \in B$ we have $\nu(y_1 + y_2 - b_1 - b_2) \ge \min(\nu(y_1 - b_1), \nu(y_2 - b_2))$. So $\operatorname{dist}(y_1 + y_2, B)$ is at least the minimum. Let $\operatorname{dist}(y_1, B) < \operatorname{dist}(y_2, B)$, and assume that $\operatorname{dist}(y_1 + y_2, B) > \operatorname{dist}(y_1, B)$. Then $y_1 = (y_1 + y_2) - y_2$ gives $\operatorname{dist}(y_1, B) \ge \min(\operatorname{dist}(y_1 + y_2, B), \operatorname{dist}(y_2, B)) > \operatorname{dist}(y_1, B)$, a contradiction. $\square$

### Part A. Frames and the attainment criterion

At the first level, Theorem 4.4.4 gives each defect class of $N_1$ a representative $f_1(t_1)$ with $M(f_1) = \{1\}$. Such a representative is a coordinate, and its distance to the base is the largest distance in the class. At the second level the base is no longer $h(K_0)$, and there are two natural coordinates. We first set up the language that treats both at once.

**Definition 9.32.1 (frames and frame suprema).**

1. A *frame* is a triple $(B, L, W)$. Here $B \subseteq \tilde\Omega$ is a henselian field with $h(K_0) \subseteq B$, the value group $\Gamma$ and the residue field $k$. The field $L \supseteq B$ is henselian and immediate over $B$. The element $W$ is a t-coordinate of $L$ over $B$ (Definition 9.26.2). We put $\lambda = \operatorname{dist}(W, B)$.
2. Let $(B, L, W)$ be a frame and $P \in B[X]$. For $i \ge 1$ put $\beta_i(P) = \nu(P^{[i]}(W))$ and $w_i(P) = \beta_i(P) + i\lambda$, the *weight* of $P$ at the index $i$. If $P$ is nonconstant, $\mu_P = \min_{i \ge 1}w_i(P)$, $M(P)$ is the set of the indices where the minimum is attained, and $J(P) = \max M(P)$. If $P$ is constant, $\mu_P = \infty$. When we need to name the coordinate, we write $M_W(P)$ and $J_W(P)$.
3. Let $g \in L$. The *frame supremum* of the class $[g]_L$ is $D_B(g) = \sup_{e \in [g]_L}\operatorname{dist}(e, B) \in \mathbb{R} \cup \{\infty\}$. A *maximizer* is an $e \in [g]_L$ with $\operatorname{dist}(e, B) = D_B(g)$. A *polynomial representative* is an $F \in B[X]$ with $F(W) \in [g]_L$. A *polynomial maximizer* is a polynomial representative $F$ with $\mu_F = D_B(g)$.
4. At the second level let $\wp(\theta) = g$ be a defect step over $N_2$, and let $z \in \{t_1, t_2\}$. We say that (Alt3) *holds with the partner* $z$ if there is $\theta'$ with $\theta' - \theta \in N_2$ and $N_2(\theta) = h(k(x, \theta', z))$. We put $B_z = h(k(x, z))$. So $B_{t_2} = B_2$ and $B_{t_1} = N_1$.

Status: a definition of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

The two frames at the second level are the following. If the pair $(t_1, t_2)$ is independent over $h(K_0)$ (Definition 9.28.38), then $(B_2, N_2, t_1)$ is a frame with $\lambda = \lambda_1$, by Lemma 9.28.39 and the first paragraph of the part of Section 9.28 on steps with a first level defect part. Its weights are the exchanged weights $w'_i$ of Section 9.28. If $t_2$ is a t-element over $N_1$, for example under (T) in Setting H, then $(N_1, N_2, t_2)$ is a frame with $\lambda = \lambda_2$. Its weights are those of the Setting of Section 9.28, and its set of polynomial representatives of $[g]_{N_2}$ is the set $R$ of Definition 9.26.17. Both fields $B_2$ and $N_1$ lie in $N_2$, so they have the value group $\Gamma$ and the residue field $k$. Part 4 of the definition is (b) of Theorem 9.28.27 with a fixed $z$.

**Lemma 9.32.2 (in a frame every generator is a t-coordinate).** Let $(B, L, W)$ be a frame.

1. Each $V \in L$ with $\operatorname{dist}(V, B) < \infty$ is a t-element over $B$.
2. If $V \in L$ and $L = B(V)^h$, then $\operatorname{dist}(V, B) < \infty$. So $V$ is a t-coordinate of $L$ over $B$.
3. Let $z \in L$ with $B = h(k(x, z))$. Then the elements $V$ with $L = h(k(x, z, V))$ are exactly the t-coordinates of $L$ over $B$.
4. At the second level, let $\wp(\theta) = g$ be a defect step over $N_2$, let $z \in \{t_1, t_2\}$, and let $(B_z, N_2, W)$ be a frame. Then (Alt3) holds with the partner $z$ if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_z$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. We use the repair of part 2 from the report: the argument passes through the completion of $B(V)$.

This statement is not in Lean.

*Proof.* (1) Put $d = \operatorname{dist}(V, B)$. By Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B$), there is $F \in B[X]$ with $\nu(V - F(W)) > d$. The polynomial $F$ is not constant: a constant $b \in B$ would give $\nu(V - b) > d$. By (D-close), $\operatorname{dist}(F(W), B) = d$. By Proposition 9.26.6, $F(W)$ is a t-element over $B$ with the distance $d$, so it passes the algebraic point test. Let $\alpha$ be algebraic over $B$ with $\nu(V - \alpha) \ge d$. Then $\nu(F(W) - \alpha) \ge \min(\nu(F(W) - V), \nu(V - \alpha)) \ge d$. This contradicts the test for $F(W)$. So $V$ passes the algebraic point test, and it is a t-element over $B$ (Lemma 9.6.1, as recalled after Definition 9.26.2).

(2) Assume that $\operatorname{dist}(V, B) = \infty$. Then $B$ is dense in $B(V)$, so the completion $\hat B$ of $B(V)$ is also a completion of $B$. It is a complete field of rank one, so it is henselian (fact (b) of Section 3.45). By fact (a) of Section 3.45, the henselization $L = B(V)^h$ embeds over $B(V)$ into $\hat B$, and the embedding respects the valuations. The same fact is used in the proof of Lemma 9.26.10, part 4. The image of $W$ lies in the completion of $B$, so it has elements of $B$ arbitrarily close to it. Since the embedding is the identity on $B$ and respects $\nu$, $\operatorname{dist}(W, B) = \infty$. This contradicts $\lambda < \infty$. So $\operatorname{dist}(V, B) < \infty$, and $V$ is a t-element by part 1. With $L = B(V)^h$ it is a t-coordinate.

(3) The field $B$ is algebraic over $k(x, z)$, and henselizations are taken in $\tilde\Omega$. So $B(V)^h = h(k(x, z, V))$. Now part 2 and Definition 9.26.2, part 2, give the claim.

(4) Let (Alt3) hold with the partner $z$: $N_2(\theta) = h(k(x, \theta', z))$ with $\theta' - \theta \in N_2$. Put $V = \wp(\theta')$. Then $V - g = \wp(\theta' - \theta) \in \wp(N_2)$, so $V \in [g]_{N_2}$. The field $M' = h(k(x, z, V))$ lies in $N_2$, and $N_2(\theta) = M'(\theta')$ has degree at most $p$ over $M'$. Since $[N_2(\theta) : N_2] = p$, we get $M' = N_2$. By part 3, $V$ is a t-coordinate of $N_2$ over $B_z$. Conversely, let $V \in [g]_{N_2}$ be a t-coordinate, and write $g - V = \wp(c)$ with $c \in N_2$. Put $\theta' = \theta - c$. Then $\wp(\theta') = V$ and $N_2 = h(k(x, z, V))$ by part 3. The field $N_2(\theta') = N_2(\theta)$ is henselian and contains $k(x, z, \theta')$. The field $h(k(x, z, \theta'))$ contains $V = \wp(\theta')$, so it contains $N_2$ and $\theta'$. So $N_2(\theta) = h(k(x, \theta', z))$. $\square$

So in a frame the type condition costs nothing: as soon as one t-coordinate over $h(k(x, z))$ is known, every generator that keeps $z$ is a t-coordinate. Next we compare frame suprema with weights.

**Proposition 9.32.3 (the attainment criterion).** Let $(B, L, W)$ be a frame, let $g \in L$, and put $D = D_B(g)$.

1. $D$ is the supremum of $\mu_F$ over the polynomial representatives $F$ of $[g]_L$. If $D$ is attained, it is attained by some $F(W)$ with $F$ a polynomial representative.
2. If $D > 0$, then $D = \infty$. And $D = \infty$ if and only if $[g]_L$ meets $B$.
3. Let $[g]_L$ contain a t-coordinate $W'$ of $L$ over $B$ with $\mu' = \operatorname{dist}(W', B) < 0$. Then $D = \mu'$, and $W'$ is a maximizer. If moreover $\mu' \in \Gamma \setminus p\Gamma$, then every maximizer is a t-coordinate of $L$ over $B$, and every polynomial maximizer $F$ has $M(F) = \{1\}$.
4. Let $[g]_L$ be a defect class of $L$. Assume that $D < 0$, that $D$ is attained, and the tie hypothesis (P) in this frame: each polynomial maximizer $F$ with $J(F) > 1$ has $\beta_{J(F)}(F) \in p\Gamma$. Then $[g]_L$ contains $F(W)$ with $M(F) = \{1\}$, and $F(W)$ is a t-coordinate of $L$ over $B$.
5. Let $[g]_L$ be a defect class of $L$, let $\lambda \in \Gamma$, and let $D < 0$. If $D \in p\Gamma$, then $[g]_L$ contains a t-coordinate of $L$ over $B$ if and only if $D$ is attained. If $D \notin p\Gamma$, then $[g]_L$ contains a t-coordinate if and only if $D$ is attained and some (equivalently, every) polynomial maximizer has $M(F) = \{1\}$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. We use the two repairs of the report: constant polynomials get $\mu = \infty$ in part 1, and part 5 cites Proposition 9.26.18, part 2. Part 4 is Theorem 9.26.25, part 2, moved to an arbitrary frame. Parts 1 to 3 use no hypothesis on the kind of the class.

This statement is not in Lean. Only the first claim of part 3 is in Lean, as `Singularity.T5FrameSuprema.isLUB_frameSup_of_isFrame` (tamnd/singularity-lean#994): if $(B, L, W')$ is a frame with $\mu' = \operatorname{dist}(W', B) < 0$, then $D_B(W') = \mu'$, and $W'$ attains it. The form for a polynomial is `Singularity.T5FrameNormalization.isLUB_frameSup_of_weight_one` (tamnd/singularity-lean#1003): if $F \in B[X]$ has $w_1(F) = \mu_F < 0$, then $D_B(F(W)) = \mu_F$, and $F(W)$ attains it. The claim for $\mu' \in \Gamma \setminus p\Gamma$ and parts 1, 2, 4 and 5 are not in Lean. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* (1) For a polynomial representative $F$, $\mu_F = \operatorname{dist}(F(W), B)$. For nonconstant $F$ this is Proposition 9.26.6, and for constant $F$ both sides are $\infty$. So the supremum of the $\mu_F$ is at most $D$. Conversely, let $e \in [g]_L$, and take a real number $\Lambda > \max(0, \operatorname{dist}(e, B))$. Lemma 4.5.8 over $B$ (Lemma 9.26.10, part 1) gives $F \in B[X]$ with $\nu(e - F(W)) > \Lambda$. The difference has a positive value, so it lies in $\wp(L)$ by Lemma 4.2.19, and $F(W) \in [g]_L$. By (D-close), $\operatorname{dist}(F(W), B) = \operatorname{dist}(e, B)$, so $\mu_F = \operatorname{dist}(e, B)$. If $e$ is a maximizer, $F$ is a polynomial maximizer.

(2) Let $e \in [g]_L$ with $\operatorname{dist}(e, B) > 0$, and take $b \in B$ with $\nu(e - b) > 0$. Then $e - b \in \wp(L)$ by Lemma 4.2.19, so $b \in [g]_L$ and $D = \infty$. If $D = \infty$, the same argument gives an element of $B$ in the class. Conversely an element $b \in B$ of the class has $\operatorname{dist}(b, B) = \infty$.

(3) The triple $(B, L, W')$ is a frame with the distance $\mu'$. In this proof all weights are taken at $W'$ with $\mu'$. Let $e \in [g]_L$, and write $e = W' + \wp(c)$ with $c \in L$. Take a real number $\Lambda > 0$. By Lemma 9.26.10, part 1, for $W'$ there is $C \in B[X]$ with $\nu(c - C(W')) > \Lambda$. Put $P = X + C^p - C$. Then $e - P(W') = \wp(c - C(W'))$ has a value greater than $\Lambda$ by (W3). The polynomial $P$ is not constant: if $C$ is not constant, $C^p - C$ has the degree $p\deg C \ge 2$. So $\operatorname{dist}(P(W'), B) = \mu_P$ by Proposition 9.26.6.

We show $\mu_P \le \mu'$. If $C$ is constant, then $P^{[1]} = 1$ and $P^{[i]} = 0$ for $i \ge 2$, so $\mu_P = \mu'$. Otherwise let $\mu_C$ be the least weight of $C$ and $h = J(C)$. By (HD2), $w_1(P) = \nu(1 - C^{[1]}(W')) + \mu'$.

- Case A: $\nu(1 - C^{[1]}(W')) \le 0$. Then $w_1(P) \le \mu'$.
- Case B: $\nu(1 - C^{[1]}(W')) > 0$. Then $\nu(C^{[1]}(W')) = 0$, so $w_1(C) = \mu'$ and $\mu_C \le \mu' < 0$. At the index $ph \ge 2$, (HD2) and (HD1) give $P^{[ph]}(W') = C^{[h]}(W')^p - C^{[ph]}(W')$. The first term has the weight $p\,w_h(C) = p\mu_C$. The second has a weight at least $\mu_C > p\mu_C$. So $w_{ph}(P) = p\mu_C \le p\mu' < \mu'$.

In both cases $\mu_P \le \mu'$. Now take $\Lambda > |\mu'|$. Then $\nu(e - P(W')) > \Lambda > \mu' \ge \mu_P$, and (D-close) gives $\operatorname{dist}(e, B) = \mu_P \le \mu'$. So $D \le \mu'$, and $W'$ attains $\mu'$.

Now let $\mu' \in \Gamma \setminus p\Gamma$, and let $e$ be a maximizer. Then $\mu_P = \mu'$ for the polynomials $P$ above. Case B would give $\mu_P < \mu'$, so Case A holds, and $w_1(P) \ge \mu_P = \mu'$ forces $\nu(1 - C^{[1]}(W')) = 0$ and $w_1(P) = \mu'$. We show $w_i(P) > \mu'$ for $i \ge 2$.

- If $C$ is constant, $P^{[i]} = 0$ for $i \ge 2$.
- If $\mu_C \ge 0$, then by (HD1) and (HD2) each $w_i(P)$ with $i \ge 2$ is at least $\min(p\mu_C, \mu_C) \ge 0 > \mu'$.
- If $\mu_C < 0$, then $p\mu_C = w_{ph}(P) \ge \mu'$ as in Case B, so $\mu_C \ge \mu'/p > \mu'$. For $p \nmid i$, $P^{[i]} = -C^{[i]}$ and $w_i(P) \ge \mu_C > \mu'$. For $i = pj$, $P^{[pj]}(W') = C^{[j]}(W')^p - C^{[pj]}(W')$. The second term has a weight at least $\mu_C > \mu'$. The first has the weight $p\beta_j(C) + pj\mu' = p\,w_j(C) \ge p\mu_C \ge \mu'$. If this weight were $\mu'$, then $(1 - pj)\mu' = p\beta_j(C) \in p\Gamma$. The group $\Gamma/p\Gamma$ is a vector space over $\mathbb{F}_p$, and $1 - pj$ is prime to $p$, so $\mu' \in p\Gamma$, a contradiction. So $w_{pj}(P) > \mu'$.

So $M_{W'}(P) = \{1\}$. By Lemma 9.26.10, part 2, in the frame $(B, L, W')$, $P(W')$ is a t-coordinate with the distance $\mu'$. Since $\nu(e - P(W')) > \mu'$, part 4 of the same lemma makes $e$ a t-coordinate. Finally let $F$ be a polynomial maximizer. Then $F(W)$ is a maximizer, hence a t-coordinate. Lemma 9.26.10, part 3 (Lemma 4.5.11 for the two t-coordinates $W$ and $F(W)$), applied to the exact approximation $f = F$, gives $J_W(F) = 1$. So $M(F) = \{1\}$.

(4) The proof of Theorem 9.26.25, part 2, uses the set $R$ of representatives, Proposition 9.26.6, Proposition 9.26.18, part 2, and the peeling step Proposition 9.26.23. The peeling step needs a monomial $d \in K_0$ with a given value in $\Gamma$, so $K_0$ must lie in the base. It needs the residue field $k$, which is algebraically closed, the identity $\wp(DW^{J/p}) = D^pW^J - DW^{J/p}$, and $\mu < 0$. All of these hold in the frame $(B, L, W)$. We replace $R$ by the set of polynomial representatives and $\mu^*$ by $D$, which is attained by a polynomial maximizer (part 1). The proof then runs word for word and gives a polynomial representative $F$ with $M(F) = \{1\}$. By Lemma 9.26.10, part 2, $F(W)$ is a t-coordinate.

(5) Let $F$ be a polynomial maximizer with $J = J(F) > 1$. By Proposition 9.26.18, part 2, $J$ is a power $p^s$ with $s \ge 1$. So $\beta_J(F) = D - J\lambda$ with $J\lambda \in p\Gamma$, and $\beta_J(F) \in p\Gamma$ if and only if $D \in p\Gamma$. If $D \in p\Gamma$, the hypothesis (P) holds, and part 4 gives "if". Let $D \notin p\Gamma$. If a polynomial maximizer $F$ has $M(F) = \{1\}$, then $F(W)$ is a t-coordinate in the class by Lemma 9.26.10, part 2. For "only if" in both cases, let $W'$ be a t-coordinate in the class. Then $\operatorname{dist}(W', B) \le D < 0$, and part 3 gives $D = \operatorname{dist}(W', B)$, so $D$ is attained. Since $\lambda \in \Gamma$ and $D = \mu_F$ for a polynomial maximizer, $D \in \Gamma$. If $D \notin p\Gamma$, part 3 shows that every polynomial maximizer has $M(F) = \{1\}$. $\square$

Part 3 is the key. Its proof is the argument of Case 1 of Theorem 4.4.4 read backwards: adding $\wp$ of a polynomial in $W'$ can only lower the least weight. So a t-coordinate in a class is automatically a maximizer.

**Proposition 9.32.4 (degree less than $p$).** Let $(B, L, W)$ be a frame, and let $g \in L$. If $[g]_L$ has a nonconstant polynomial representative $F$ of degree less than $p$, then $F(W)$ is a t-coordinate of $L$ over $B$. At the second level, let $\wp(\theta) = g$ be a defect step over $N_2$. In the frame $(B_2, N_2, t_1)$ this gives (Alt3) with the partner $t_2$. In the frame $(N_1, N_2, t_2)$ it gives (Alt3) with the partner $t_1$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Proposition 9.26.18, part 3, $M(F) = \{1\}$. Its proof uses only that $W$ is a t-element over $B$. Lemma 9.26.10, part 2, makes $F(W)$ a t-coordinate. Lemma 9.32.2, part 4, gives (Alt3) with the partner. $\square$

So a test of the widened question that is not decided at once has, in both frames, only polynomial representatives of degree at least $p$. This is the transposed form of the consequence of Proposition 9.26.18.

### Part B. The resonance cases of Proposition 9.28.47

Setting B. In this part the pair $(t_1, t_2)$ is independent over $h(K_0)$, and we work in the frame $(B_2, N_2, t_1)$ with $\lambda = \lambda_1$. The weights $w_i$, $\mu_F$ and $M(F)$ are the exchanged weights of Section 9.28. Let $\wp(\theta) = g = A + Y$ be a defect step over $N_2$ as in Proposition 9.28.47: $A \in N_1$, $[A]_{N_1}$ is a defect class with a fixed normalization $(c_0, f_1)$ and its number $\mu_A$, $Y \in N_2$, and (R') fails, that is, $\operatorname{dist}(e, B_2) \le \mu_A$ for each $e \in [Y]_{N_2}$. Put $A_0 = f_1(t_1)$, $D_Y = D_{B_2}(Y)$ and $D_g = D_{B_2}(g)$. Since $g = A_0 + \wp(c_0) + Y$, we have $[g]_{N_2} = A_0 + [Y]_{N_2}$.

The weights of $f_1$ in this frame are the first level weights at $t_1$, because $\operatorname{dist}(t_1, B_2) = \lambda_1 = \operatorname{dist}(t_1, h(K_0))$ (Section 9.28, the exchanged weights). So $M(f_1) = \{1\}$ in this frame, and $A_0$ is a t-coordinate of $N_2$ over $B_2$ with the distance $\mu_A$ (Lemma 9.26.10, part 2, as in Proposition 9.28.44, part 1). Recall also $\mu_A \le 0$ (Lemma 9.28.42, part 2).

We first show that (Res-r) is a tie problem.

**Proposition 9.32.5 ((Res-r) is a tie problem).** In Setting B:

1. If $\mu_A \in p\Gamma$, then (Res-r) does not occur. In particular it does not occur for $A = t_1$ with the normalization $(0, X)$ in the data of Lemma 9.28.14, where $\mu_A = -p$.
2. In (Res-r), let $e_Y \in [Y]_{N_2}$ have the largest value $\gamma = \mu_A$. Then $\operatorname{dist}(e_Y, B_2) = \mu_A$. So $D_Y = \mu_A$ is attained, and $D_g \ge \mu_A$.
3. In (Res-r), let $D_g = \mu_A$ and $\lambda_1 \in \Gamma$. Then (Alt3) holds with the partner $t_2$ if and only if $D_g$ is attained and some (equivalently, every) polynomial maximizer $F$ of $[g]_{N_2}$ has $M(F) = \{1\}$. Equivalently, no polynomial maximizer has $J(F) > 1$. This is the hypothesis (P) of Proposition 9.32.3, part 4, in its odd form: $\beta_J = \mu_A - J\lambda_1 \notin p\Gamma$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. Part 1 is also the first item of Remark 9.28.48.

This statement is not in Lean. Only part 1 is in Lean, through Proposition 9.35.9, which shows that (Res-r) does not occur for every $\mu_A$. Its Lean form is `Singularity.T5FrameNormalization.resR_empty` (tamnd/singularity-lean#1003). In Lean the immediacy of $N_2 | B_2$ is the hypothesis `himm`, which is (Imm) of Section 9.35. Parts 2 and 3 are not in Lean. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* (1) (Res-r) needs $\gamma = \mu_A \notin p\Gamma$ (Proposition 9.28.47). (2) $\operatorname{dist}(e_Y, B_2) \ge \nu(e_Y) = \mu_A$, and $\operatorname{dist}(e_Y, B_2) \le \mu_A$ because (R') fails. Then $\operatorname{dist}(A_0 + e_Y, B_2) \ge \min(\mu_A, \mu_A) = \mu_A$. (3) In (Res-r), $\mu_A = \gamma \notin p\Gamma$, so $\mu_A \ne 0$ and $\mu_A < 0$. The class $[g]_{N_2}$ is a defect class (Lemma 9.28.2). Proposition 9.32.3, part 5, with $D = \mu_A \notin p\Gamma$, and Lemma 9.32.2, part 4, give the claim. $\square$

So (Res-r) is the second level form, in the exchanged frame, of the tie theorem 4.4.2 in its odd form. At the first level this configuration is excluded by Lemma X (Remark 9.26.27). We have no proof at the second level.

**Proposition 9.32.6 (the frame trichotomy).** In Setting B, $D_Y \le \mu_A$, and exactly one of the following holds.

- (i) $D_Y < \mu_A$. Then $\operatorname{dist}(A_0 + e, B_2) = \operatorname{dist}(e, B_2)$ for each $e \in [Y]_{N_2}$, and $D_g = D_Y$. The polynomial representatives of $[g]_{N_2}$ are the $f_1 + F$ with $F$ a polynomial representative of $[Y]_{N_2}$, and $\mu_{f_1 + F} = \mu_F$ and $M(f_1 + F) = M(F)$. So $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_2$ if and only if $[Y]_{N_2}$ does.
- (ii) $D_Y = \mu_A$, and it is not attained. Then $D_g = \mu_A$, and it is not attained. There is no $V \in [g]_{N_2}$ with $N_2 = h(k(x, t_2, V))$, and no such $V \in [Y]_{N_2}$.
- (iii) $D_Y = \mu_A$, and it is attained. Then $D_g \ge \mu_A$, and if $D_g = \mu_A$, then $D_g$ is attained.

In all three cases, if $t_2$ is also a t-element over $N_1$, then $[g]_{N_2}$ and $[Y]_{N_2}$ have the same data in the frame $(N_1, N_2, t_2)$: $\operatorname{dist}(A + e, N_1) = \operatorname{dist}(e, N_1)$ for each $e \in N_2$, and $F \mapsto A + F$ is a bijection from the polynomial representatives of $[Y]_{N_2}$ in $N_1[X]$ onto those of $[g]_{N_2}$ that keeps all weights. So $[g]_{N_2}$ meets $N_1$ if and only if $[Y]_{N_2}$ does, and $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $N_1$ if and only if $[Y]_{N_2}$ does.

Moreover:

- in (Res-d), $s_Y = \mu_A$, so $D_Y \ge \mu_A$, and (Res-d) is never in case (i);
- in (iii) with $D_g = \mu_A < 0$, $\lambda_1 \in \Gamma$ and $\mu_A \in p\Gamma$, (Alt3) holds with the partner $t_2$, and Proposition 9.28.44 applies;
- in (iii) with $D_g = \mu_A < 0$, $\lambda_1 \in \Gamma$ and $\mu_A \notin p\Gamma$, (Alt3) holds with the partner $t_2$ if and only if some polynomial maximizer has $M(F) = \{1\}$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* $D_Y \le \mu_A$ because (R') fails. Let $e \in [Y]_{N_2}$. If $\operatorname{dist}(e, B_2) < \mu_A$, then (D-add) gives $\operatorname{dist}(A_0 + e, B_2) = \operatorname{dist}(e, B_2)$. If $\operatorname{dist}(e, B_2) = \mu_A$, then $\operatorname{dist}(A_0 + e, B_2) \ge \mu_A$.

(i) Each $e$ has $\operatorname{dist}(e, B_2) \le D_Y < \mu_A$. So the first claim holds, and $D_g = D_Y$. If $F$ is a polynomial representative of $[Y]_{N_2}$, then $(f_1 + F)(t_1) \in [g]_{N_2}$. Conversely, if $G$ is a polynomial representative of $[g]_{N_2}$, then $G - f_1$ is one of $[Y]_{N_2}$. For a representative $F$ of $[Y]_{N_2}$, $\mu_F \le D_Y < \mu_A$, while all weights of $f_1$ are at least $\mu_A$. At an index $i$ with $w_i(F) < \mu_A$ the weight of $f_1 + F$ is $w_i(F)$. At the other indices both weights are at least $\mu_A > \mu_F$. So the minima and the sets $M$ agree. A class contains a t-coordinate if and only if it has a polynomial representative $F$ with $M(F) = \{1\}$: one direction is Lemma 9.26.10, part 2. For the other, a close approximant $F(t_1)$ of a t-coordinate lies in the class (Lemma 4.2.19), and it has $M(F) = \{1\}$ (Lemma 9.26.10, part 3).

(ii) Each $e$ has $\operatorname{dist}(e, B_2) < \mu_A$, so $\operatorname{dist}(A_0 + e, B_2) = \operatorname{dist}(e, B_2)$, and $D_g = D_Y = \mu_A$ is not attained. Let $V \in [g]_{N_2}$ with $N_2 = h(k(x, t_2, V))$. By Lemma 9.32.2, part 3, $V$ is a t-coordinate of $N_2$ over $B_2$. Its distance is at most $D_g$, and not equal to $D_g$, so it is less than $D_g \le 0$. Proposition 9.32.3, part 3, then gives $D_g = \operatorname{dist}(V, B_2)$, a contradiction. The same argument works for $[Y]_{N_2}$.

(iii) Take $e_1 \in [Y]_{N_2}$ with $\operatorname{dist}(e_1, B_2) = \mu_A$. Then $\operatorname{dist}(A_0 + e_1, B_2) \ge \mu_A$, so $D_g \ge \mu_A$, and if $D_g = \mu_A$ then $A_0 + e_1$ attains it.

For the frame $(N_1, N_2, t_2)$: $A \in N_1$, so adding $A$ does not change distances to $N_1$, and $A + F$ has the same Hasse derivatives of positive order as $F$. Since $[g]_{N_2} = A + [Y]_{N_2}$, the claims follow, with Lemma 9.26.10, parts 2 and 3, for the t-coordinates as in (i).

The first bullet: $\operatorname{dist}(e, B_2) \ge \nu(e)$, so $D_Y \ge s_Y = \mu_A$. The other two bullets are Proposition 9.32.3, part 5, and Lemma 9.32.2, part 4. In the second bullet part 4 of Proposition 9.32.3 gives $F(t_1) \in [g]_{N_2}$ with $M(F) = \{1\}$, which is the hypothesis of Proposition 9.28.44. $\square$

Now we take the test case of Section 9.28: $A = t_1$ in the data of Lemma 9.28.14. There $\mu_A = \lambda_1 = -p$, and (Res-r) is empty.

**Theorem 9.32.7 ((Res-d) for $A = t_1$).** Take the data of Lemma 9.28.14, let $t_2$ be a t-element over $N_1$ such that $(t_1, t_2)$ is independent over $h(K_0)$ (for example the data of Theorem 9.28.23, by Theorem 9.28.41, part 1), and take $A = t_1$ with the normalization $(0, X)$, so $\mu_A = \lambda_1 = -p$ (Lemma 9.28.42, part 4). Let $\wp(\theta) = g = t_1 + Y$ be a defect step over $N_2$ in (Res-d): $[Y]_{N_2}$ is a defect class with $s_Y = -p$, and (R') fails. Then $D_g \ge -p$, and exactly one of the following holds.

- (Res-d.a) $D_g = -p$, and it is attained. Then $[g]_{N_2}$ contains $F(t_1)$ with $F \in B_2[X]$ and $M(F) = \{1\}$. So Proposition 9.28.44 applies: $N_2(\theta) = h(k(x, t_2, \theta'))$ with $\theta' - \theta \in N_2$, and (Alt3) holds with the partner $t_2$.
- (Res-d.b) $D_g = -p$, and it is not attained. Equivalently, $D_Y = -p$ and it is not attained. Then there is no $V \in [g]_{N_2}$ with $N_2 = h(k(x, t_2, V))$. Whether $[g]_{N_2}$ contains a generator with the partner $t_1$ is the same question for $[Y]_{N_2}$ (Proposition 9.32.6).
- (Res-d.c) $D_g > -p$. Then $[g]_{N_2}$ contains an element $e'$ with $\operatorname{dist}(e', B_2) > -p$, while every $e \in [Y]_{N_2}$ has $\operatorname{dist}(e, B_2) \le -p$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* First $s([g]_{N_2}) \ge -p$. Let $\varepsilon > 0$. Take $e \in [Y]_{N_2}$ with $\nu(e) > -p - \varepsilon$. By Lemma 9.28.14, $[t_1]_{N_2}$ is a defect class with the supremum $-p$, so by Lemma 9.28.1, part 3, its values lie below $-p$ and are cofinal in $-p$. So there is $a \in [t_1]_{N_2}$ with $-p - \varepsilon < \nu(a) < -p$ and $\nu(a) \ne \nu(e)$. Then $a + e \in [g]_{N_2}$ has a value greater than $-p - \varepsilon$. So $D_g \ge s([g]_{N_2}) \ge -p$, because $\operatorname{dist}(y, B_2) \ge \nu(y)$ for each $y$.

By Proposition 9.32.6, (Res-d) is not in case (i). In case (ii), $D_g = -p$ is not attained, and $D_Y = -p$ is not attained. In case (iii), $D_Y = -p$ is attained, $D_g \ge -p$, and $D_g$ is attained if $D_g = -p$. This gives (Res-d.a) or (Res-d.c). Conversely, if $D_g = -p$ is not attained, case (iii) is excluded, so case (ii) holds. This proves the equivalence in (Res-d.b) and the trichotomy. In (Res-d.a), $\lambda_1 = -p \in \Gamma$ and $D_g = -p \in p\Gamma$, and $[g]_{N_2}$ is a defect class (Lemma 9.28.2). So Proposition 9.32.3, part 4, applies: the hypothesis (P) holds by the proof of part 5. It gives $F(t_1) \in [g]_{N_2}$ with $M(F) = \{1\}$. (Res-d.b) is Proposition 9.32.6, case (ii), and its last paragraph. $\square$

The case (Res-d.c) is not a resonance at all.

**Proposition 9.32.8 ((Res-d.c) contains every step with a large supremum).** In the data of Theorem 9.32.7, let $\wp(\theta) = g$ be any defect step over $N_2$ with $s([g]_{N_2}) > -p$, and put $Y = g - t_1$. Then $[Y]_{N_2}$ is a defect class with $s_Y = -p$, (R') fails for $Y$, and $g = t_1 + Y$ is in (Res-d), case (Res-d.c).

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Take $e_0 \in [g]_{N_2}$ with $\nu(e_0) > -p$. Each element of $[Y]_{N_2}$ has the form $e_0 - a$ with $a \in [t_1]_{N_2}$. Since $\nu(a) < -p < \nu(e_0)$, we get $\nu(e_0 - a) = \nu(a)$. So the values of $[Y]_{N_2}$ are those of $[t_1]_{N_2}$: they lie in $p\Gamma$, below $-p$, with the supremum $-p$, which is not attained. Such a class is not trivial and not ramified, so it is a defect class by Lemma 9.28.1, part 3, and $s_Y = -p$. The element $t_1$ is a t-coordinate of $N_2$ over $B_2$ with the distance $-p < 0$. Proposition 9.32.3, part 3, applied to the class $[t_1]_{N_2}$, gives $\operatorname{dist}(a, B_2) \le -p$ for each $a \in [t_1]_{N_2}$. Also $\operatorname{dist}(e_0, B_2) \ge \nu(e_0) > -p$. By (D-add), $\operatorname{dist}(e_0 - a, B_2) = \operatorname{dist}(a, B_2) \le -p$. So (R') fails, the step is in (Res-d), and $D_g \ge \operatorname{dist}(e_0, B_2) > -p$. $\square$

So (Res-d) for $A = t_1$ is not a reduction of the widened question. Its case (Res-d.c) is the widened question for the exchanged pair in general, at a frame supremum $D_g \in (-p, 0]$. A value $D_g > 0$ would give an element of $B_2$ in the class (Proposition 9.32.3, part 2). The real resonance is the line $D_g = -p$, and there the answer is the following. If $D_g$ is attained, (Alt3) holds (Res-d.a). If it is not attained, no generator with the partner $t_2$ exists (Res-d.b), and the partner $t_1$ question is that of $Y$. A test of the widened question that reaches the open part must therefore be in (Res-d.b), or in (Res-d.c) with no polynomial representative $F$ with $M(F) = \{1\}$.

**Question 9.32.9 (the resonance that is not attained).** In the data of Theorem 9.32.7, is there $Y \in N_2$ such that $[Y]_{N_2}$ is a defect class with $s_Y = -p$ and $D_{B_2}(Y) = -p$ is not attained?

Status: a question of this project from the p4 research notes, checked by the referee report on them. It is open.

This statement is not in Lean.

This is the attainment half of Question 9.6.11 in the exchanged frame $(B_2, N_2, t_1)$, at the level $\lambda_1$. At the first level the corresponding statement is the first conclusion of Theorem 4.4.4: over $h(K_0)$ each defect class of $N_1$ has a representative $f_1(t_1)$ with $M(f_1) = \{1\}$, so by Proposition 9.32.3, part 3, its frame supremum is attained. So (Res-d.b) is exactly a failure of the first conclusion of Theorem 4.4.4 over the base $B_2 = h(k(x, t_2))$, which is not a monomial base (Remark 9.6.8). Part D shows that the frame half of the question has a positive answer (Proposition 9.32.23).

A heuristic, not proved. In (Res-d.b), each polynomial representative $F$ of $[g]_{N_2}$ has $\mu_F < -p$ and $M(F) \ne \{1\}$, by Proposition 9.32.3, part 3, and Lemma 9.26.10, part 2. If $\mu_F \in p\Gamma$, peeling (Proposition 9.26.23 in the frame) improves $F$ without reaching $M = \{1\}$, so it raises $\mu_F$. So a class in (Res-d.b) carries an infinite peeling sequence with $\mu$ increasing to $-p$, or representatives with $\mu_F \notin p\Gamma$ and $J(F) > 1$, the transposed odd dominant configurations of Remark 9.26.27. The first is a Hahn series construction in the style of Proposition 4.4.5. The second is excluded at the first level by Lemma X.

The case (Y-dom). By Proposition 9.32.6, (Y-dom) splits into three cases. In case (i), $D_Y < \mu_A$, the class of $g$ behaves exactly as the class of $Y$ in both frames. The first level part $A$ plays no role, and the problem is the widened question for the step $\wp(\theta_Y) = Y$, which has no first level part. In case (ii) the situation is that of (Res-d.b), with $\mu_A$ in the place of $-p$. Theorem 9.32.21 below gives frame suprema that are not attained for defect classes, outside the setting $g = A + Y$. In case (iii) the situation is that of (Res-d.a) and (Res-d.c), with $\mu_A$ in the place of $-p$. When $D_g = \mu_A < 0$ and $\lambda_1 \in \Gamma$, (Alt3) holds if $\mu_A \in p\Gamma$, and otherwise the question is the odd tie problem of Proposition 9.32.5, part 3.

There is one resonance that we can decide in general: the separated one, where $Y$ lies in $B_2$. Theorem 9.28.49 needs the strict inequality $s_E > \mu_A$. The next statement allows equality.

**Proposition 9.32.10 (the separated resonance).** Let $(t_1, t_2)$ be independent over $h(K_0)$, and let $A$, $(c_0, f_1)$, $\mu_A$ and $A_0$ be as in Setting B. Let $E \in B_2$ be such that $[E]_{B_2}$ is a defect class of $B_2$ with the supremum $s_E \ge \mu_A$. Let $\wp(\theta) = g = A + E$ be a defect step over $N_2$, and put $\theta' = \theta - c_0$, so $\wp(\theta') = A_0 + E$. Then $\theta'$ is a t-coordinate of $N_2(\theta)$ over $B_2$, $\operatorname{dist}(\theta', B_2) = \mu_A/p$, and $N_2(\theta) = h(k(x, t_2, \theta'))$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. It covers the case $s_E = \mu_A$, which Theorem 9.28.49 excludes.

This statement is not in Lean.

*Proof.* Upper bound. Let $\alpha$ be algebraic over $B_2$ with $\nu(\theta' - \alpha) \ge \mu_A/p$. Then
$$\wp(\theta' - \alpha) = A_0 - (\wp(\alpha) - E)$$
has a value at least $\min(\mu_A, \mu_A/p) = \mu_A$, since $\mu_A \le 0$. The element $\wp(\alpha) - E$ is algebraic over $B_2$, and $A_0$ is a t-element over $B_2$ with the distance $\mu_A$. This contradicts the algebraic point test for $A_0$. So $\nu(\theta' - \alpha) < \mu_A/p$ for each $\alpha$ algebraic over $B_2$.

Lower bound. Let $\zeta'$ be a root of $\wp(X) = A_0$, and put $\rho = \theta' - \zeta'$. Then $\wp(\rho) = E$. By Lemma 9.28.42, part 1, $\operatorname{dist}(\zeta', h(K_0)) = \mu_A/p$, so there are $c_n \in h(K_0) \subseteq B_2$ with $\nu(\zeta' - c_n)$ increasing to $\mu_A/p$. Since $[E]_{B_2}$ is a defect class with the supremum $s_E$, there are $b_n \in B_2$ such that $v_n = \nu(E - \wp(b_n))$ increases to $s_E$, with $v_n < 0$ (Lemma 9.28.1, part 3). The element $\rho - b_n$ is a root of $\wp(X) = E - \wp(b_n)$. A root $r$ of this polynomial has $\nu(r) < 0$, since otherwise $\nu(\wp(r)) \ge 0$. So $\nu(r) = v_n/p$ by (W3). Hence
$$\nu(\theta' - c_n - b_n) \ge \min(\nu(\zeta' - c_n), v_n/p),$$
and the right side tends to $\min(\mu_A, s_E)/p = \mu_A/p$. So $\operatorname{dist}(\theta', B_2) \ge \mu_A/p$. With the upper bound for $\alpha \in B_2$, $\operatorname{dist}(\theta', B_2) = \mu_A/p$, and $\theta'$ passes the algebraic point test. So it is a t-element over $B_2$.

Generation. Since $A_0$ is a t-coordinate of $N_2$ over $B_2$, $N_2 = h(k(x, t_2, A_0))$. The field $h(k(x, t_2, \theta'))$ contains $\wp(\theta') - E = A_0$, so it contains $N_2$ and $\theta'$, hence $N_2(\theta') = N_2(\theta)$. The other inclusion is clear. So $N_2(\theta) = B_2(\theta')^h$. The field $N_2(\theta)$ is immediate over $N_2$, hence over $B_2$. So $\theta'$ is a t-coordinate. $\square$

If $s_E > \mu_A$, this is a case of Theorem 9.28.49. The new case is $s_E = \mu_A$. When $s_E < \mu_A$, the lower bound gives only $s_E/p$, and the symmetric statement with the partner $t_1$ is the one to use.

### Part C. The first open case of Section 3.60 and Question 9.28.53

Section 3.60 ends with a concrete open case. In the data of Example 3.60.37 with $\kappa_1 = 1$, Proposition 3.60.41 reduces the question whether $F' = N_2(\theta_3)$ is HR to the question whether $B$ lies in $L = h(k(x, t_2, a_3))$. Question 3.60.42 asks both questions. Section 9.28 asks a related question for one inseparable step over any second level field (Question 9.28.53). In this part we put the field $N_2$ of Example 3.60.37 in a frame with the coordinate $B$. Then the question on $B$ becomes a question on one dominant index, and both halves of the first case have a short answer. The same frame gives a criterion for Question 9.28.53.

Notation for this part. As in Section 3.60, the letter $B$ is the coefficient of $t_2^p$ in $a = A + Ct_2 + Bt_2^p$. In the examples $B = v^2$. It is not the base of a frame, and we name frames by their fields: $(B_2, N_2, B)$ is the frame with the base $B_2$ and the coordinate $B$. When we speak of Example 3.60.37, we take $p = 2$ and the data before Lemma 3.60.13: $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $u = x_2v^2$, $B = v^2 = \sum_{i \ge 1}x^{2\delta_i}$, $t_1 = u$, and $t_2 = \sum_i\kappa_ix^{2\eta_i}$ with $\kappa \notin X$. Here $x^{2\delta_1} = x^{2\eta_1} = x_1^2x_2^{-2}$, so $x^{\delta_1} = x_1x_2^{-1} \in K_0$. We put $\tau = \sum_i\kappa_i^{1/2}x^{\eta_i}$, so $\tau^2 = t_2$ (Example 3.60.37, part 6). The fields $N_1$, $N_2$, $B_2$ and $L$ lie in $H$ and contain $K_0$, so they have the value group $\Gamma$ and the residue field $k$ (Setting H of Section 3.60).

**Lemma 9.32.11 (the frames of Example 3.60.37).** Take the data of Example 3.60.37 with $\kappa \notin X$.

1. $B$ is a t-element over $h(K_0)$ with $\operatorname{dist}(B, h(K_0)) = 1 - \sqrt2$, and $N_1 = h(k(x, B))$.
2. The pairs $(B, t_2)$ and $(t_1, t_2)$ are independent over $h(K_0)$.
3. $(B_2, N_2, B)$ is a frame with $\lambda = 1 - \sqrt2$.
4. $(B_2, N_2, t_1)$ is a frame with $\lambda = \lambda_1 = 1$.
5. $(N_1, N_2, t_2)$ is a frame with $\lambda = \lambda_2 = 0$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) By Example 3.60.37, part 1, $B \in H \setminus \hat K_0$ and $\operatorname{acc}(B) = 1 - \sqrt2$. Lemma 3.60.7, part 4, gives condition (C) for $(B, h(K_0))$ with $\lambda = 1 - \sqrt2$. By Definition 3.60.1, part 4, (C) says that $\operatorname{dist}(B, h(K_0)) = 1 - \sqrt2 < \infty$ and $\nu(B - z) < 1 - \sqrt2$ for each $z$ algebraic over $h(K_0)$. This is the algebraic point test, so $B$ is a t-element over $h(K_0)$ (Definition 9.26.2). Since $t_1 = x_2B$ with $x_2 \in K_0$, we have $k(x, t_1) = k(x, B)$ and $N_1 = h(k(x, B))$.

(2) By Theorem 3.60.26, part 2, (T) holds for $\kappa \notin X$, with $\operatorname{dist}(t_2, N_1) = \lambda_2 = 0$. Condition (T) is (C) for $(t_2, N_1)$, so $t_2$ is a t-element over $N_1 = h(h(K_0)(B))$. For (H), the partial sums of $t_2$ lie in $K_0$, and by Example 3.60.37, part 4, the values of the remainders increase to $0$. So $\operatorname{dist}(t_2, h(K_0)) \ge 0 = \operatorname{dist}(t_2, N_1) \ge \operatorname{dist}(t_2, h(K_0))$. So $(B, t_2)$ is independent over $h(K_0)$. The same argument with $\lambda_1 = 1$ (Example 3.60.37, part 1) and $h(h(K_0)(t_1)) = N_1$ gives the pair $(t_1, t_2)$.

(3) By Lemma 9.28.39, part 2, $B$ is a t-element over $h(h(K_0)(t_2)) = B_2$ with $\operatorname{dist}(B, B_2) = 1 - \sqrt2$. Also $B_2(B)^h = h(k(x, B, t_2)) = N_2$, and $N_2$ is immediate over $B_2$, because both have the value group $\Gamma$ and the residue field $k$. So $B$ is a t-coordinate of $N_2$ over $B_2$.

(4) For $b \in B_2$ we have $\nu(t_1 - b) = \sqrt2 + \nu(B - b/x_2)$, and $b/x_2$ runs through $B_2$. The same holds for $b$ algebraic over $B_2$. So $t_1$ passes the algebraic point test over $B_2$ with $\operatorname{dist}(t_1, B_2) = \sqrt2 + (1 - \sqrt2) = 1$, and $B_2(t_1) = B_2(B)$. This is also Lemma 9.28.39, part 2, for the pair $(t_1, t_2)$.

(5) Under (T), $t_2$ is a t-element over $N_1$ with the distance $0$, and $N_1(t_2)^h = N_2$ is immediate over $N_1$. $\square$

**Theorem 9.32.12 (the first half of Question 3.60.42 has a negative answer).** Take the data of Proposition 3.60.41: Example 3.60.37 with $\kappa \notin X$ and $\kappa_1 = 1$, $a_3 = B^3 + t_2 + Bt_2^2$, $\theta_3 = v^3 + \tau + vt_2$, $L = h(k(x, t_2, a_3))$ and $F' = N_2(\theta_3)$. Then $B \notin L$. So $[N_2 : L] = 2$, $\operatorname{dist}(B, L) \le 14 - 10\sqrt2$, and $F' \ne h(k(x, \theta_3, t_2))$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* We work in the frame $(B_2, N_2, B)$ of Lemma 9.32.11, part 3, with $\lambda = 1 - \sqrt2$. We have $a_3 = F(B)$ with
$$F = X^3 + t_2^2X + t_2 \in B_2[X].$$
In characteristic $2$ the Hasse derivatives are $F^{[1]} = 3X^2 + t_2^2 = (X + t_2)^2$, $F^{[2]} = 3X = X$ and $F^{[3]} = 1$. By Proposition 3.60.41, part 2, $\nu(B + t_2) = 8 - 6\sqrt2$, and $\nu(B) = 2 - 2\sqrt2$ by Example 3.60.37, part 1. So the weights are
$$w_1(F) = 2(8 - 6\sqrt2) + (1 - \sqrt2) = 17 - 13\sqrt2, \quad w_2(F) = (2 - 2\sqrt2) + 2(1 - \sqrt2) = 4 - 4\sqrt2, \quad w_3(F) = 3 - 3\sqrt2.$$

Numerically they are about $-1.385$, $-1.657$ and $-1.243$. Exactly, $w_1 - w_2 = 13 - 9\sqrt2 > 0$ because $13^2 = 169 > 162 = 2 \cdot 9^2$, and $w_3 - w_2 = \sqrt2 - 1 > 0$. So $M(F) = \{2\}$ and $J(F) = 2$.

Assume that $B \in L$. Then $L$ contains $k(x, B, t_2)$, and $L$ is henselian, so $L \supseteq N_2$. Since $a_3 \in N_2$, also $L \subseteq N_2$. So $N_2 = L = B_2(a_3)^h$. By Lemma 9.32.2, part 2, $a_3$ is a t-coordinate of $N_2$ over $B_2$. Lemma 9.26.10, part 3 (Lemma 4.5.11 for the two t-coordinates $B$ and $a_3$), gives $\varepsilon$ such that each $f \in B_2[X]$ with $\nu(a_3 - f(B)) > \varepsilon$ has $J_B(f) = 1$. The polynomial $F$ has $\nu(a_3 - F(B)) = \infty$ and $J(F) = 2$. This is a contradiction, so $B \notin L$. By Proposition 3.60.41, part 3, $N_2 = L(B)$ and $[N_2 : L] \in \{1, 2\}$, so $[N_2 : L] = 2$. Part 4 of the same proposition gives $\operatorname{dist}(B, L) \le 14 - 10\sqrt2$ and $F' \ne h(k(x, \theta_3, t_2))$. $\square$

The frame also explains Example 3.60.38. There $\kappa_1 \ne 1$, so the leading terms of $B$ and $t_2$ do not cancel, and $\nu(B + t_2) = \nu(B) = 2 - 2\sqrt2$. Then $w_1(F) = 2(2 - 2\sqrt2) + (1 - \sqrt2) = 5 - 5\sqrt2$, about $-2.071$, which is less than $w_2(F)$ and $w_3(F)$. So $M(F) = \{1\}$, and Lemma 9.26.10, part 2, gives $N_2 = h(k(x, t_2, a_3))$ at once. This agrees with Example 3.60.38, which proves $B \in L$ with Krasner's lemma. The two cases differ exactly in the dominant index.

The coordinate $a_3$ fails, but a small change of it works.

**Theorem 9.32.13 (the second half of Question 3.60.42 has a positive answer).** Take the data of Theorem 9.32.12. Put $c = x^{\delta_1}B = x_1x_2^{-1}B \in N_1$ and $V' = a_3 + c^2$. Then $N_2 = h(k(x, t_2, V'))$ and
$$F' = h(k(x, t_2, \theta_3 + c)).$$

So $F'$ is HR with $x$ kept, and it has the form (a) of Proposition 9.24.28 with $V_1 = t_2$. Also Question 9.28.53 has a positive answer for $M = N_2$ and $b = a_3$: $(t_2, V') \in \mathrm{Gen}^2(N_2)$, and $a_3 = V' + c^2 \in N_2^2[V']$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Since $c^2 = x^{2\delta_1}B^2$, we have $V' = F_c(B)$ with
$$F_c = X^3 + x^{2\delta_1}X^2 + t_2^2X + t_2 \in B_2[X].$$

In characteristic $2$, $F_c^{[1]} = (X + t_2)^2$, $F_c^{[2]} = X + x^{2\delta_1}$ and $F_c^{[3]} = 1$. In $B + x^{2\delta_1} = \sum_{i \ge 2}x^{2\delta_i}$ the leading term has cancelled, so $\nu(B + x^{2\delta_1}) = \nu(x^{2\delta_2}) = 8 - 6\sqrt2$. With $\lambda = 1 - \sqrt2$ the weights are
$$w_1(F_c) = 17 - 13\sqrt2, \quad w_2(F_c) = (8 - 6\sqrt2) + 2(1 - \sqrt2) = 10 - 8\sqrt2, \quad w_3(F_c) = 3 - 3\sqrt2.$$

Numerically they are about $-1.385$, $-1.314$ and $-1.243$. Exactly, $w_2 - w_1 = 5\sqrt2 - 7 > 0$ because $50 > 49$, and $w_3 - w_1 = 10\sqrt2 - 14 > 0$ because $200 > 196$. So $M(F_c) = \{1\}$. Lemma 9.26.10, part 2, in the frame $(B_2, N_2, B)$ of Lemma 9.32.11, part 3, makes $V'$ a t-coordinate of $N_2$ over $B_2$. So $N_2 = B_2(V')^h = h(k(x, t_2, V'))$.

Put $V = \theta_3 + c$. Then $V^2 = a_3 + c^2 = V'$. By Proposition 3.60.41, part 1, and Theorem 3.60.26, part 3, $a_3 \notin N_2^2$, so $\theta_3 \notin N_2$. Since $c \in N_1 \subseteq N_2$, also $V \notin N_2$, and $V \in F'$. Lemma 3.60.6, part 4, with $z = (x, t_2)$ gives $F' = h(k(x, t_2, V))$. This is (a) of Proposition 9.24.28 with $V_1 = t_2$. Finally $N_2 = h(k(x, t_2, V'))$ says $(t_2, V') \in \mathrm{Gen}^2(N_2)$, and $a_3 = c^2 + V'$ in characteristic $2$. The extension $F'/N_2$ is immediate by Proposition 3.60.41, part 1, so we are in the setting of Question 9.28.53. $\square$

Three remarks on the proof.

- The correction $c$ is a peeling step in the sense of Proposition 9.26.23, moved to the inseparable step. Adding $c^2$ adds the square $(x^{\delta_1}X)^2$ to $F$. By (HD1) this changes only the Hasse derivatives of even index. Here it removes the leading monomial $x^{2\delta_1}$ of $F^{[2]}(B) = B$. The index $1$ is untouched, so $w_1$ stays $17 - 13\sqrt2$.
- Proposition 3.60.41, part 5, tested only the elements $c \in K_0 \cup (t_2 + K_0)$. The coordinate that works, $\theta_3 + x_1x_2^{-1}B$, uses an element of $N_1$ outside $K_0$.
- With Theorem 9.32.12, both halves of the first case of Question 3.60.42 are decided. The element $B$ is not in $L$, but $F'$ is HR with another coordinate. So Proposition 3.60.41 is one more HR purely inseparable step of the form (a) of Proposition 9.24.28.

We now turn Theorem 9.32.13 into a criterion. Let $M$ be a field with $N_2 \subseteq M \subseteq \tilde\Omega$ and $[M : N_2] < \infty$, as before Proposition 9.28.52, and recall $\mathrm{Gen}^2(M) = \{(u', V') \in M^2 : M = h(k(x, u', V'))\}$. For $M = N_2$, Proposition 9.28.52 is Proposition 9.24.28: (a') of Proposition 9.28.52 is (b) of Proposition 9.24.28, with $b$ replaced by $V'$ and $s_2$ by $u'$, and (b') is (a). By the last claim of Proposition 9.28.52, Question 9.28.53 has a positive answer for $b$ if and only if some element of $M^p[b] \setminus M^p$ is the second member of a pair in $\mathrm{Gen}^2(M)$.

**Proposition 9.32.14 (a frame criterion for Question 9.28.53).** Let $M$ be as above, let $(u', s) \in \mathrm{Gen}^2(M)$, put $B' = h(k(x, u'))$, and assume that $(B', M, s)$ is a frame, with $\lambda = \operatorname{dist}(s, B')$. For example, take $M = N_2$, $u' = t_2$ and $s = s_1$, where $N_1 = h(k(x, s_1))$ and $(s_1, t_2)$ is independent over $h(K_0)$ (Lemma 9.28.39). Let $b \in M \setminus M^p$. Weights are taken in this frame.

1. Let $V' \in M$. Then $(u', V') \in \mathrm{Gen}^2(M)$ if and only if there is $F \in B'[X]$ with $\nu(V' - F(s)) > w_1(F)$ and $M_s(F) = \{1\}$. In that case there is $\varepsilon$ such that every $F \in B'[X]$ with $\nu(V' - F(s)) > \varepsilon$ has $M_s(F) = \{1\}$. So Question 9.28.53 has a positive answer for $b$ with a pair whose first member is $u'$ if and only if some $V' \in M^p[b] \setminus M^p$ has such an $F$.
2. (A necessary condition for untwisted elements.) Let $d \in B' \setminus \{0\}$ and $E \in M$, and assume that $(u', d^pb + E^p) \in \mathrm{Gen}^2(M)$. Let $\varepsilon$ be as in part 1 for $V' = d^pb + E^p$. Then each $F_b \in B'[X]$ with $p\nu(d) + \nu(b - F_b(s)) > \varepsilon$ has $w_i(F_b) > w_1(F_b)$ for every $i \ge 2$ with $p \nmid i$.
3. (A sufficient condition.) Let $d \in B' \setminus \{0\}$ and $F_b, G \in B'[X]$, and put $F = d^pF_b + G^p$. Assume that $M_s(F) = \{1\}$ and $p\nu(d) + \nu(b - F_b(s)) > w_1(F)$. Then $V' = d^pb + G(s)^p$ lies in $M^p[b] \setminus M^p$, and $(u', V') \in \mathrm{Gen}^2(M)$. In particular, if $F_b$ is nonconstant of degree less than $p$ and $\nu(b - F_b(s)) > w_1(F_b)$, then $(u', b) \in \mathrm{Gen}^2(M)$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Let $(u', V') \in \mathrm{Gen}^2(M)$. By Lemma 9.32.2, part 3, $V'$ is a t-coordinate of $M$ over $B'$, with a finite distance $d'$. Lemma 9.26.10, part 3, for the two t-coordinates $s$ and $V'$, gives $\varepsilon$ such that every $F$ with $\nu(V' - F(s)) > \varepsilon$ has $J_s(F) = 1$, that is $M_s(F) = \{1\}$. By Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B'$), there is $F$ with $\nu(V' - F(s)) > \max(\varepsilon, d')$. By (D-close) and Proposition 9.26.6, $w_1(F) = \mu_F = \operatorname{dist}(F(s), B') = d' < \nu(V' - F(s))$. Conversely, let $F$ be as in the statement. Lemma 9.26.10, part 2, makes $F(s)$ a t-coordinate of $M$ over $B'$ with the distance $w_1(F)$. Since $\nu(V' - F(s)) > w_1(F)$, part 4 of the same lemma makes $V'$ a t-coordinate. So $M = B'(V')^h = h(k(x, u', V'))$. The last sentence follows from the last claim of Proposition 9.28.52.

(2) By Lemma 9.26.10, part 1, there is $G \in B'[X]$ with $p\nu(E - G(s)) > \varepsilon$. Put $F = d^pF_b + G^p$. Then $V' - F(s) = d^p(b - F_b(s)) + (E - G(s))^p$ has a value greater than $\varepsilon$, so $M_s(F) = \{1\}$ by part 1. For $p \nmid i$, (HD1) gives $F^{[i]} = d^pF_b^{[i]}$, so $w_i(F) = p\nu(d) + w_i(F_b)$, also for $i = 1$. Since $M_s(F) = \{1\}$, $w_i(F) > w_1(F)$ for each $i \ge 2$, and the claim follows.

(3) We have $V' - F(s) = d^p(b - F_b(s))$, whose value is greater than $w_1(F)$. Part 1 gives $(u', V') \in \mathrm{Gen}^2(M)$. The element $V'$ lies in $M^p[b]$, and $V' \notin M^p$ because $d^pb \notin M^p$. For the last claim take $d = 1$ and $G = 0$. Then $M(F_b) = \{1\}$ by Proposition 9.26.18, part 3, whose proof uses only that $s$ is a t-element over $B'$. $\square$

For untwisted elements $d^pb + E^p$ with $d \in B'$, part 2 fixes the weights at the indices prime to $p$, and only the indices $pj$ can be changed. So the question becomes a constrained simultaneous approximation: find $d$ and $G \in B'[X]$ with
$$\nu\big(d^pF_b^{[pj]}(s) + G^{[j]}(s)^p\big) + pj\lambda > p\nu(d) + w_1(F_b) \quad \text{for all } j \ge 1.$$

Theorem 9.32.13 is the case $p = 2$, $\deg F_b = 3$, $d = 1$ and $G = x^{\delta_1}X$. Only $j = 1$ matters there, and $G^{[1]} = x^{\delta_1}$. For twisted elements $d^pb + E^p$ with $d \in M \setminus B'$, and for $p > 2$ for elements with higher powers of $b$, the indices prime to $p$ change too, and we have no criterion for them.

The other partner behaves differently in case (ii) of Section 3.60.

**Proposition 9.32.15 (no untwisted coordinate keeps $t_1$ in case (ii)).** Assume (T). Let $a = A + Ct_2 + Bt_2^p$ with $A, B, C \in N_1$ and $C \ne 0$ be in case (ii), with $a \notin N_2^p$. Let $\beta^p = B$, $\delta = \operatorname{dist}(\beta, N_1)$, and $F' = N_2(\theta)$ with $\theta^p = a$. Then for every $d \in N_1 \setminus \{0\}$ and every $e \in N_2$,
$$F' \ne h(k(x, t_1, d\theta + e)).$$

Equivalently, no element of $d^pa + N_2^p$ with $d \in N_1 \setminus \{0\}$ is the second member of a pair $(t_1, V') \in \mathrm{Gen}^2(N_2)$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. It contains Proposition 3.60.28, which is the case $d = 1$ and $e = -B_0t_2 - D$, and its proof does not use [KV].

This statement is not in Lean.

*Proof.* Put $V = d\theta + e$. Then $V \notin N_2$, because $\theta \notin N_2$. By Lemma 3.60.6, part 4, with $z = (x, t_1)$, it suffices to show that $V' = V^p = d^pa + e^p$ does not satisfy $N_2 = h(k(x, t_1, V')) = N_1(V')^h$. Assume that it does. Under (T), $(N_1, N_2, t_2)$ is a frame with $\lambda = \lambda_2$. By Lemma 9.32.2, part 2, $V'$ is a t-coordinate of $N_2$ over $N_1$. Take $\varepsilon$ from Lemma 9.26.10, part 3, for the t-coordinates $t_2$ and $V'$, and take $G \in N_1[X]$ with $p\nu(e - G(t_2)) > \varepsilon$ (Lemma 9.26.10, part 1). Put
$$F = d^p(A + CX + BX^p) + G^p.$$

Then $\nu(V' - F(t_2)) = p\nu(e - G(t_2)) > \varepsilon$, so $M(F) = \{1\}$. By (HD1), $F^{[1]} = d^pC$, so $w_1(F) = p\nu(d) + \nu(C) + \lambda_2$. Also $F^{[p]} = d^pB + (G^{[1]})^p$, so $F^{[p]}(t_2) = (d\beta + G^{[1]}(t_2))^p$.

In case (ii), $\beta \notin N_1$ (Lemma 3.60.25), so $B \in N_1 \setminus N_1^p$. By Lemma 3.60.6, part 2, $B \notin N_2^p$, so $\beta \notin N_2$. Hence $d\beta + G^{[1]}(t_2) \ne 0$. Lemma 3.60.11, applied to $\beta$, which is algebraic over $N_1$ and not in $N_2$, gives
$$\nu(d\beta + G^{[1]}(t_2)) = \nu(d) + \nu\big(\beta + G^{[1]}(t_2)/d\big) \le \nu(d) + \delta.$$

So $w_p(F) \le p\nu(d) + p\delta + p\lambda_2$. By Lemma 3.60.25, $p\delta + (p - 1)\lambda_2 \le \nu(C)$, so $w_p(F) \le p\nu(d) + \nu(C) + \lambda_2 = w_1(F)$. This contradicts $M(F) = \{1\}$. $\square$

So in strict case (ii) under (T), a coordinate of $F'$ that keeps $t_1$ must be twisted. Its $p$-th power is $V^p = \sum_{i < p}v_i^pa^i$ with $v_1 \notin N_1$, or, for $p > 2$, with some $v_i \ne 0$ for an $i \ge 2$. For $p = 2$ this means $V = v_0 + v_1\theta$ with $v_1 \in N_2 \setminus N_1$. Then the derivative of index $p$ involves the Hasse derivatives of a polynomial for $v_1$, and the bound by $\delta$ is lost. We leave this case open.

**Proposition 9.32.16 (Question 9.28.53 and Question 3.60.42).** Let $a \in N_2 \setminus N_2^p$, and let $F' = N_2(a^{1/p})$ be immediate over $N_2$.

1. Question 9.28.53 for $M = N_2$ and $b = a$ has a positive answer if and only if $F'$ has the form (a) of Proposition 9.24.28, that is, $F' = h(k(x, V_1, V))$ with $V_1 \in N_2$ and $V \in F'$. This implies that $F'$ is HR with $x$ kept, which is what the second half of Question 3.60.42 asks. We do not know the converse: HR allows two generators of $F'$ outside $N_2$.
2. In the data of Proposition 3.60.41 both halves of the first case of Question 3.60.42 are decided: $B \notin L$ and $\operatorname{dist}(B, L) \le 14 - 10\sqrt2$ (Theorem 9.32.12), and $F'$ is HR of the form (a) (Theorem 9.32.13).
3. Let (T) hold, let $a$ be in strict case (ii), and let $s_1 \in N_1$ with $N_1 = h(k(x, s_1))$ and $(s_1, t_2)$ independent over $h(K_0)$. For the untwisted candidates the general part of Question 3.60.42 has the following exact form. No element of $d^pa + N_2^p$ with $d \in N_1 \setminus \{0\}$ is the second member of a pair $(t_1, V') \in \mathrm{Gen}^2(N_2)$. An element $V' = d^pa + E^p$ with $d \in B_2 \setminus \{0\}$ and $E \in N_2$ is the second member of a pair $(t_2, V') \in \mathrm{Gen}^2(N_2)$ if and only if some $F \in B_2[X]$ has $\nu(V' - F(s_1)) > w_1(F)$ and $M(F) = \{1\}$ in the frame $(B_2, N_2, s_1)$. So the phrase "no evident coordinate that keeps $(x, t_2)$" of Question 3.60.42 can be made precise as follows: no $V' \in d^pa + N_2^p$ with $d \in B_2 \setminus \{0\}$ has such an approximant $F$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. Parts 1 and 2 are proved. Part 3 is a reformulation, proved as an equivalence from Propositions 9.32.14 and 9.32.15. The general part of Question 3.60.42 stays open.

This statement is not in Lean.

*Proof.* (1) For $M = N_2$ the question asks for (a') of Proposition 9.28.52 with $b = a$. By that proposition, (a') is equivalent to (b'): $F' = h(k(x, u', W))$ with $u' \in N_2$ and $W \in F'$ with $W^p \in N_2$. Each $W \in F'$ has $W^p \in N_2$, because $F' = N_2(a^{1/p})$. So (b') is (a) of Proposition 9.24.28. The field $h(k(x, V_1, V))$ is the henselization of a rational function field over $k$, so (a) implies that $F'$ is HR with $x$ kept.

(2) This is Theorems 9.32.12 and 9.32.13.

(3) The first claim is Proposition 9.32.15. By Lemma 9.28.39, part 2, $s_1$ is a t-element over $B_2$, and $B_2(s_1)^h = h(k(x, s_1, t_2)) = N_2$. So $(B_2, N_2, s_1)$ is a frame, and $(t_2, s_1) \in \mathrm{Gen}^2(N_2)$. The second claim is Proposition 9.32.14, part 1, with $M = N_2$, $u' = t_2$ and $s = s_1$. $\square$

Proposition 3.60.41 shows that a narrower reading of "no evident coordinate", with $V' = a$, or with $V = \theta - D$ and $D \in K_0 + t_2K_0$, is too narrow. There the peeled candidate $a_3 + c^2$ works. The open part is a question on peeling.

**Question 9.32.17 (the peeling question).** In Setting H, assume (T), let $a = A + Ct_2 + Bt_2^p$ be in strict case (ii) with $a \notin N_2^p$, and let $s_1$ be as in Proposition 9.32.16, part 3. Let $\tilde A, \tilde B, \tilde C \in h(K_0)[X]$ be close polynomial approximants of $A$, $B$ and $C$ in the frame $(h(K_0), N_1, s_1)$, and put
$$F_a = \tilde A(X) + t_2\tilde C(X) + t_2^p\tilde B(X) \in B_2[X].$$

Assume (N1): $w_i(F_a) > w_1(F_a)$ in the frame $(B_2, N_2, s_1)$ for every $i \ge 2$ with $p \nmid i$. Is there $G \in B_2[X]$ with $M(F_a + G^p) = \{1\}$?

Status: a question of this project from the p4 research notes, checked by the referee report on them. It is open.

This statement is not in Lean.

By Proposition 9.32.14, part 2, condition (N1) is necessary for an untwisted generator $V' = d^pa + E^p$ with the partner $t_2$, since multiplication by $d^p$ shifts all weights by $p\nu(d)$. By part 3, a positive answer gives the pair $(t_2, a + G(s_1)^p) \in \mathrm{Gen}^2(N_2)$ when $F_a$ is close enough to $a$. If the leading terms of the $F_a^{[pj]}(s_1)$ can be removed one at a time by monomials of $K_0$ times powers of $s_1$, as in Theorem 9.32.13, the question is whether this peeling terminates. Compare the proof of Theorem 9.26.25, which terminates because the frame supremum is attained.

A heuristic, not proved: the peeling terminates when $\operatorname{dist}(F_a^{[pj]}(s_1), N_2^p) > w_1(F_a) - pj\lambda$ for each $j \ge 1$. In Theorem 9.32.13 the condition holds. There $p = 2$, $s_1 = B$, $\lambda = 1 - \sqrt2$, only $j = 1$ matters, and $F^{[2]}(B) = B$. In case (ii), $v = B^{1/2} \notin N_1$ (Lemma 3.60.25), so $v \notin N_2$ by Lemma 3.60.6, part 2. Lemma 3.60.11 and Example 3.60.37, part 2, give $\operatorname{dist}(v, N_2) = \operatorname{dist}(v, N_1) = (1 - \sqrt2)/2$. Since $\nu(B - e^2) = 2\nu(v - e)$, we get $\operatorname{dist}(B, N_2^2) = 1 - \sqrt2$. And $w_1(F) - 2\lambda = 15 - 11\sqrt2$. The difference is $(1 - \sqrt2) - (15 - 11\sqrt2) = 10\sqrt2 - 14 > 0$, because $200 > 196$. Proposition 9.32.26 below shows that the condition is necessary. We do not know whether it always holds, or whether it is sufficient.

### Part D. An inseparable obstruction to attainment

Question 9.32.9 asks whether a frame supremum can fail to be attained for a defect class. At the first level it cannot: Theorem 4.4.4 gives a representative with $M = \{1\}$, and Proposition 9.32.3, part 3, makes it a maximizer. In this part we find the reason why attainment can fail at the second level. The reason is an element $\vartheta$ with $\vartheta^p$ in the base whose distance to the base is finite and not attained. Such elements do not exist over $h(K_0)$, but they exist over $N_1$ and over $B_2$. We first show that such an element keeps its distance in every frame.

**Lemma 9.32.18 (algebraic elements in a frame).** Let $(B, L, W)$ be a frame with $\lambda = \operatorname{dist}(W, B)$, and let $\vartheta \in \tilde\Omega$ be algebraic over $B$ with $\delta = \operatorname{dist}(\vartheta, B) < \infty$. Then $\vartheta \notin L$, and
$$\{\nu(\vartheta - c) : c \in L\} = \{\nu(\vartheta - b) : b \in B\}.$$

In particular $\operatorname{dist}(\vartheta, L) = \delta$. If $\delta$ is not attained in $B$, then $\nu(\vartheta - c) < \delta$ for every $c \in L$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. It is Lemma 3.60.11 in the form of a frame: there the frame is $(N_1, N_2, t_2)$ under (T), and the proof is the proof of Lemma 3.60.11.

Lean: `Singularity.T5FrameSuprema.not_mem_of_isAlgebraic`, `Singularity.T5FrameSuprema.valSet_eq_of_isAlgebraic`, `Singularity.T5FrameSuprema.isLUB_valSet_of_isAlgebraic` and `Singularity.T5FrameSuprema.val_sub_lt_of_isAlgebraic` (tamnd/singularity-lean#994). They are, in this order, $\vartheta \notin L$, the equality of the two sets, $\operatorname{dist}(\vartheta, L) = \delta$ and the last sentence. The key step of the proof is `Singularity.T5FrameSuprema.exists_mem_val_eq`. In Lean $\delta$ is a real number, $\tilde\Omega$ is an algebraically closed field $\Omega$, and $\vartheta$ is algebraic over $B$ if it is a root of a nonzero polynomial with coefficients in $B$. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* If $\vartheta$ were in $L$, then by Lemma 9.32.2, part 1, it would be a t-element over $B$, so it would be transcendental over $B$. So $\vartheta \notin L$. The inclusion $\supseteq$ is clear. Let $c \in L$. By Lemma 9.26.10, part 1, there is $G \in B[X]$ with $\nu(c - G(W)) > \nu(\vartheta - c)$. Then $\nu(\vartheta - G(W)) = \nu(\vartheta - c)$. If $G$ is constant, then $G(W) \in B$, and we are done. Otherwise write
$$G(X) - \vartheta = a\prod_j(X - r_j),$$

where $a \in B$ is the leading coefficient of $G$ and the $r_j$ are algebraic over $B$. Since $W$ is a t-element over $B$, the algebraic point test gives $\nu(W - r_j) < \lambda$ for each $j$. Take $b' \in B$ with $\nu(W - b') > \max_j\nu(W - r_j)$. Then $\nu(b' - r_j) = \nu(W - r_j)$ for each $j$, so $\nu(G(b') - \vartheta) = \nu(G(W) - \vartheta) = \nu(\vartheta - c)$, and $G(b') \in B$. $\square$

Now the main statement. It treats classes with a representative of degree at most $p$ in the coordinate.

**Theorem 9.32.19 (the inseparable obstruction to attainment).** Let $(B, L, W)$ be a frame with $\lambda = \operatorname{dist}(W, B)$. Let $u \in B$, let $\vartheta = u^{1/p}$, and assume that $\delta = \operatorname{dist}(\vartheta, B)$ is finite and not attained in $B$. Put
$$\chi = p(\delta + \lambda),$$

and assume that $\chi < 0$. Let $g = a_0 + a_1W + uW^p$ with $a_0, a_1 \in B$, and put $\xi = \nu(\vartheta + a_1) + \lambda$. This number is finite, because $\vartheta \notin B$.

1. If $\xi < \chi$, then $D_B(g) = \xi$, and it is attained. The class $[g]_L$ contains a t-coordinate of $L$ over $B$ of the form $a_0 + (a_1 + b)W + (u - b^p)W^p$ with $b \in B$.
2. If $\xi \ge \chi$, then $\operatorname{dist}(e, B) < \chi$ for every $e \in [g]_L$, and $D_B(g) = \chi$. So $D_B(g)$ is not attained, $[g]_L$ contains no t-coordinate of $L$ over $B$, and $[g]_L$ contains no $V$ with $L = B(V)^h$.

So in all cases $D_B(g) = \min(\xi, \chi)$, and it is attained if and only if $\xi < \chi$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. No hypothesis on the kind of the class $[g]_L$ is used.

Lean: `Singularity.T5FrameSuprema.frameSup_of_lt` (part 1), `Singularity.T5FrameSuprema.frameSup_of_le` (part 2) and `Singularity.T5FrameSuprema.frameSup_eq_min` (the last sentence) (tamnd/singularity-lean#994). Part 1 in Lean does not need that $\delta$ is not attained. It gives $D_B(g) = \xi$, it is attained, and $[g]_L$ contains $F_b(W)$ for some $b \in B$ with $M(F_b) = \{1\}$ and $\mu_{F_b} = \xi$. That $F_b(W)$ is a t-coordinate needs Lemma 9.26.10, part 2, which is not in Lean. In part 2 the Lean form of the last two claims is that no $V \in [g]_L$ gives a frame $(B, L, V)$. The first remark after the theorem, the twin of Lemma 3.60.25, is `Singularity.T5FrameSuprema.not_isAttained_iff`. The other two remarks are not in Lean. In Lean $\delta$ and $\lambda$ are real numbers, and $g$ is the value at $W$ of `fPoly p A₀ v η` $= A_0 + vX + (\eta X)^p$, with $A_0 = a_0$, $v = a_1$ and $\eta = \vartheta$. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* Normalization. For $b \in B$,
$$g - \wp(bW) = a_0 + (a_1 + b)W + (u - b^p)W^p.$$

So we may replace $(a_1, u, \vartheta)$ by $(a_1 + b, u - b^p, \vartheta - b)$. This does not change $[g]_L$. It does not change $\delta$, because the elements $\vartheta - b - b'$ with $b' \in B$ are the elements $\vartheta - b''$ with $b'' \in B$. It does not change $\vartheta + a_1$, so $\chi$ and $\xi$ stay the same. Write $F_b = a_0 + (a_1 + b)X + (u - b^p)X^p$. The Hasse derivatives of $X^p$ are $(X^p)^{[i]} = \binom{p}{i}X^{p - i}$. They vanish for $0 < i < p$, and $(X^p)^{[p]} = 1$. So $F_b^{[1]} = a_1 + b$ and $F_b^{[p]} = u - b^p = (\vartheta - b)^p$, and all other Hasse derivatives of positive order are $0$. So
$$w_1(F_b) = \nu(a_1 + b) + \lambda, \qquad w_p(F_b) = p\nu(\vartheta - b) + p\lambda,$$

and $a_1 + b = (\vartheta + a_1) - (\vartheta - b)$. We also note two inequalities. First, $\chi - \lambda = p\delta + (p - 1)\lambda = \delta + (p - 1)(\delta + \lambda) < \delta$, because $\delta + \lambda = \chi/p < 0$. Second, $\xi - \lambda = \nu(\vartheta + a_1) < \delta$, because $-a_1 \in B$ and $\delta$ is not attained.

(1) Let $\xi < \chi$. Choose $b \in B$ with $\nu(\vartheta - b) > \max(\xi - \lambda, (\xi - p\lambda)/p)$. This is possible, because both numbers are less than $\delta$: the first by the second inequality above, and the second because $\xi < \chi = p\delta + p\lambda$. Then $\nu(a_1 + b) = \nu(\vartheta + a_1) = \xi - \lambda$, so $w_1(F_b) = \xi$, and $w_p(F_b) > \xi$. So $M(F_b) = \{1\}$ and $\mu_{F_b} = \xi < 0$. By Lemma 9.26.10, part 2, $F_b(W)$ is a t-coordinate of $L$ over $B$ with the distance $\xi$, and $F_b(W) = g - \wp(bW) \in [g]_L$. By Proposition 9.32.3, part 3, whose proof uses no hypothesis on the kind of the class, $D_B(g) = \xi$, and it is attained.

(2) Let $\xi \ge \chi$. Since $\chi - \lambda < \delta$, there is $b \in B$ with $\nu(\vartheta - b) > \chi - \lambda$. We normalize with this $b$. Then $\nu(\vartheta) > \chi - \lambda$, and $\nu(a_1) \ge \min(\nu(\vartheta + a_1), \nu(\vartheta)) \ge \chi - \lambda$, that is,

- (N) $\nu(a_1) + \lambda \ge \chi$.

Upper bound. Let $e \in [g]_L$, write $e = g + \wp(c)$ with $c \in L$, and take a real number $\Lambda > 0$. By Lemma 9.26.10, part 1, there is $C \in B[X]$ with $\nu(c - C(W)) > \Lambda$. Put $P = a_0 + a_1X + uX^p + C^p - C$. Then $e - P(W) = \wp(c - C(W))$ has a value greater than $\Lambda$, by (W3). We claim that $w_i(P) < \chi$ for some $i \ge 1$. Assume the contrary: $w_i(P) \ge \chi$ for all $i \ge 1$. Let $\mu_C$ be the least weight of $C$, with $\mu_C = \infty$ if $C$ is constant. We show $w_p(C) \ge \chi$ in three cases.

- $\mu_C \ge 0$. Then $w_p(C) \ge 0 > \chi$.
- $\mu_C < 0$ and $h = J(C) \ge 2$. Then $ph > p$, so the polynomial $a_0 + a_1X + uX^p$ has no derivative of index $ph$, and by (HD1) $P^{[ph]} = (C^{[h]})^p - C^{[ph]}$. The first term has the weight $p\mu_C$, and the second has a weight at least $\mu_C > p\mu_C$. So $w_{ph}(P) = p\mu_C$. Now $w_{ph}(P) \ge \chi$ gives $\mu_C \ge \chi/p > \chi$, so $w_p(C) \ge \mu_C > \chi$.
- $\mu_C < 0$ and $J(C) = 1$. Then $P^{[1]} = a_1 - C^{[1]}$ by (HD1). From $w_1(P) \ge \chi$ and (N) we get $\nu(C^{[1]}(W)) + \lambda \ge \chi$, that is, $\mu_C = w_1(C) \ge \chi$. So $w_p(C) \ge \chi$.

By (HD1) and the derivatives of $X^p$, $P^{[p]} = u + (C^{[1]})^p - C^{[p]}$. So
$$(\vartheta + C^{[1]}(W))^p = u + C^{[1]}(W)^p = P^{[p]}(W) + C^{[p]}(W).$$

Both terms on the right have a weight at least $\chi$ at the index $p$. So $p\nu(\vartheta + C^{[1]}(W)) + p\lambda \ge \chi$, that is, $\nu(\vartheta + C^{[1]}(W)) \ge \delta$. But $C^{[1]}(W) \in L$, and Lemma 9.32.18 gives $\nu(\vartheta - c') < \delta$ for every $c' \in L$. This contradiction proves the claim. So $P$ is not constant, and $\mu_P < \chi < 0$. By Proposition 9.26.6, $\operatorname{dist}(P(W), B) = \mu_P$. Since $\nu(e - P(W)) > \Lambda > 0 > \mu_P$, (D-close) gives $\operatorname{dist}(e, B) = \mu_P < \chi$.

Lower bound. Take $b_n \in B$ such that $\nu(\vartheta - b_n)$ increases to $\delta$, with $\nu(\vartheta - b_n) > \chi - \lambda$. Then $\nu(a_1 + b_n) \ge \min(\nu(\vartheta + a_1), \nu(\vartheta - b_n)) \ge \chi - \lambda$, so $w_1(F_{b_n}) \ge \chi$. Also $w_p(F_{b_n}) = p\nu(\vartheta - b_n) + p\lambda < \chi$, and it tends to $\chi$. So $\mu_{F_{b_n}} = w_p(F_{b_n})$, and $\operatorname{dist}(F_{b_n}(W), B) = \mu_{F_{b_n}}$ by Proposition 9.26.6. Since $F_{b_n}(W) \in [g]_L$, we get $D_B(g) \ge \chi$.

So $D_B(g) = \chi$, and it is not attained. If $[g]_L$ contained a t-coordinate $W'$ of $L$ over $B$, then $\operatorname{dist}(W', B) < \chi < 0$, and Proposition 9.32.3, part 3, would give $D_B(g) = \operatorname{dist}(W', B) < \chi$. This is false. An element $V$ with $L = B(V)^h$ is a t-coordinate by Lemma 9.32.2, part 2. $\square$

Three remarks.

- The twin of Lemma 3.60.25. For the purely inseparable step $a = A + Ct_2 + Bt_2^p$ over $N_2$, Lemma 3.60.25 says: $a$ is in case (ii) if and only if $\beta \notin N_1$ and $p\delta + (p - 1)\lambda_2 \le \nu(C)$. Theorem 9.32.19 in the frame $(N_1, N_2, t_2)$, with $u = B$, $a_1 = C$ and $\vartheta = \beta$, says the following. If $\delta = \operatorname{dist}(\beta, N_1)$ is finite and not attained and $p(\delta + \lambda_2) < 0$, then the Artin-Schreier class of $A + Ct_2 + Bt_2^p$ has a frame supremum that is not attained if and only if $p\delta + (p - 1)\lambda_2 \le \nu(\beta + C)$. The invariant changes from $C$ to $\beta + C$, because adding $\wp(bt_2)$ changes the coefficient of $t_2$, while adding $(bt_2)^p$ does not.
- Why the first level does not see the obstruction. The theorem needs $\vartheta$ with $\vartheta^p \in B$ and $\operatorname{dist}(\vartheta, B)$ finite and not attained. Over $B = h(K_0)$ there is no such element. The field $h(K_0)$ is defectless (Theorem 4.2.5 and the argument after it), and by Lemma 4.2.40, part 2, every $\alpha \notin h(K_0)$ in a finite extension of $h(K_0)$ has a best approximation in $h(K_0)$. So $\operatorname{dist}(\vartheta, h(K_0))$ is attained. This agrees with Theorem 4.4.4. Over $N_1$ such elements exist: in Theorem 3.60.26, $\delta = \operatorname{dist}(\beta, N_1)$ is finite (part 1), and it is not attained by Lemma 3.60.7, part 0. Over $B_2$ they exist by Theorem 9.32.21 and Proposition 9.32.23 below.
- The proof uses only the frame axioms, Proposition 9.26.6 and Lemma 9.26.10, parts 1 and 2. It is the argument of Proposition 9.32.3, part 3, together with Lemma 9.32.18.

To find defect classes in the case $\xi \ge \chi$, we need a criterion for the kind of a class over a field inside the Hahn field $H$ of Section 3.60. It is the Artin-Schreier form of Lemma 3.60.5. We use two conditions on $\Gamma$ and $K_0$.

- (FD) No nonzero element of $\Gamma$ is divisible in $\Gamma$ by every power of $p$. This holds when $\Gamma$ is finitely generated, for example for $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$.
- (Mon) For each $\gamma \in \Gamma$ the monomial $x^\gamma$ lies in $K_0$. This holds in the data of Example 3.60.37 and of Lemma 9.28.14.

Both conditions hold in the Setting of this section, since $\Gamma$ is free and the monomials $x^\gamma$ lie in $K_0$. We name them to show where they are used.

Let $H_{od}^-$ be the set of the $f \in H$ whose support lies in $\{\gamma \in \Gamma : \gamma < 0, \gamma \notin p\Gamma\}$. It is a $k$-subspace of $H$.

**Lemma 9.32.20 (the Artin-Schreier criterion in $H$).** Assume (FD) and (Mon).

1. $H = \wp(H) \oplus H_{od}^-$ as additive groups.
2. Let $N$ be henselian with $K_0 \subseteq N \subseteq H$, let $g \in N$, and write $g = \wp(\rho) + z$ with $\rho \in H$ and $z \in H_{od}^-$. Let $\theta \in \tilde\Omega$ with $\wp(\theta) = g$.
   - (a) If $z = 0$, then $\theta \in H$. The step $\wp(\theta) = g$ is trivial over $N$ or a defect step over $N$, and it is a defect step if and only if $g \notin \wp(N)$.
   - (b) If $z \ne 0$, then for each $c \in N$ we have $\nu(\theta - c) = \min(\nu(\rho - c), \nu(z)/p)$, and the two numbers are different. If $p\operatorname{dist}(\rho, N) > \nu(z)$, the step is ramified. If $p\operatorname{dist}(\rho, N) \le \nu(z)$, it is a defect step with $s([g]_N) = p\operatorname{dist}(\rho, N)$, and the supremum is not attained.

Status: a result of this project from the p4 research notes, checked by the referee report on them. We use the repair of the citations from the report: the facts on $H$ come from Setting H of Section 3.60, and the defect criterion is Lemmas 9.28.1 and 9.28.2.

This statement is not in Lean. Only some valuation steps are in Lean, in `Singularity.T5FrameSuprema` (tamnd/singularity-lean#994), for an abstract valuation and a subfield $H$ of $\Omega$. `valuation_artinSchreier_of_neg` gives $\nu(\wp(f)) = p\nu(f)$ for $\nu(f) < 0$, and `valuation_artinSchreier_nonneg` gives $\nu(\wp(f)) \ge 0$ for $\nu(f) \ge 0$. `artinSchreier_ne_of_not_isNsmulValue` says that an element $z$ with $\nu(z) < 0$ and $\nu(z) \notin p\nu(H)$ is not in $\wp(H)$. These are the steps for the directness of the sum in part 1. `valuation_add_eq_min` and `valuation_sub_eq_min` give $\nu(x \pm \zeta) = \min(\nu(x), \nu(\zeta))$ for $x \in H$ when $p\nu(\zeta) = \nu(z) \notin p\nu(H)$. This is the step for the formula of part 2 (b). The existence of the decomposition in part 1, part 2 (a) and the kind of the step in part 2 (b) are not in Lean, and the Hahn field $H$ of Setting H is not in Lean.

*Proof.* (1) Existence. Write $f \in H$ as $f = f_- + f_0 + f_+$, with $f_-$ the part with negative support, $f_0 \in k$ the constant term and $f_+$ the part with positive support. Since $k$ is algebraically closed, $f_0 = \wp(a)$ for some $a \in k$. The family $(f_+^{p^i})_{i \ge 0}$ is summable in $H$, because the least element of the support of $f_+^{p^i}$ is $p^i\nu(f_+)$, which tends to $\infty$. So $y = -\sum_{i \ge 0}f_+^{p^i}$ exists, and $\wp(y) = f_+$.

For $f_-$, let $\gamma < 0$ be in its support. By (FD) we can write $\gamma = p^{n(\gamma)}\gamma_0$ with $n(\gamma) \ge 0$ and $\gamma_0 \notin p\Gamma$. For a monomial $m = ax^\gamma$ with $a \in k$, put $m^{1/p^i} = a^{1/p^i}x^{\gamma/p^i}$ for $i \le n(\gamma)$. Since $\wp(m^{1/p^i}) = m^{1/p^{i - 1}} - m^{1/p^i}$, the sum telescopes:
$$m = \wp\Big(\sum_{i = 1}^{n(\gamma)}m^{1/p^i}\Big) + m^{1/p^{n(\gamma)}}.$$

The last term has the exponent $\gamma_0$, which is negative and not in $p\Gamma$. We sum this identity over the monomials of $f_-$. The exponents that occur are the $\gamma/p^j$ with $\gamma$ in the support of $f_-$ and $0 \le j \le n(\gamma)$. They form a well ordered set. Indeed, let $\gamma_m/p^{j_m}$ be a strictly decreasing sequence of them. Let $\gamma_{min}$ be the least element of the support of $f_-$, and $e_1 = \gamma_1/p^{j_1} < 0$. Then $\gamma_{min} \le \gamma_m \le p^{j_m}e_1$, so $p^{j_m} \le \gamma_{min}/e_1$, and the $j_m$ are bounded. On a subsequence with a constant $j$, the $\gamma_m$ decrease strictly in the support of $f_-$, which is impossible. Each exponent $e$ occurs only finitely often: $e = \gamma/p^j$ needs $p^je \ge \gamma_{min}$, so there are finitely many $j$, and $j$ determines $\gamma$. So the sums are summable families. Frobenius and $\wp$ are additive on summable families, so $f_- = \wp(\rho_-) + z$ with $z \in H_{od}^-$. Then $f = \wp(a + y + \rho_-) + z$.

Directness. Let $f \in H$ with $\wp(f) \in H_{od}^-$. By Lemma 9.28.1, part 4, with $B' = H$, $\wp(f)$ has the value $p\nu(f) \in p\Gamma$ if $\nu(f) < 0$, and a value at least $0$ otherwise. A nonzero element of $H_{od}^-$ has a negative value outside $p\Gamma$. So $\wp(f) = 0$.

(2) (a) Here $g = \wp(\rho)$, so $\theta = \rho + i$ with $i \in \mathbb{F}_p$, and $\theta \in H$. If $\theta \in N$, the step is trivial, and $g \in \wp(N)$. Otherwise $[N(\theta) : N] = p$, and $N(\theta) \subseteq H$ has the value group $\Gamma$ and the residue field $k$ (Setting H of Section 3.60). So the step is immediate of degree $p$, a defect step. Since the roots of $\wp(X) = g$ differ by elements of $\mathbb{F}_p$, $\theta \in N$ if and only if $g \in \wp(N)$.

(b) Let $\zeta \in \tilde\Omega$ with $\wp(\zeta) = z$. Then $\wp(\rho + \zeta) = g$, so we may take $\theta = \rho + \zeta$. If $\zeta$ were in $H$, then $z \in \wp(H) \cap H_{od}^-$, so $z = 0$ by part 1. Since $\nu(z) < 0$, (W3) gives $\nu(\zeta) = \nu(z)/p$, and this number is not in $\Gamma$, because $\nu(z) \notin p\Gamma$. For $c \in N$, $\theta - c = (\rho - c) + \zeta$, where $\nu(\rho - c) \in \Gamma \cup \{\infty\}$. The two values are different, so the minimum formula holds.

If some $c \in N$ has $\nu(\rho - c) > \nu(z)/p$, that is, if $p\operatorname{dist}(\rho, N) > \nu(z)$, then $\nu(\theta - c) = \nu(z)/p$ is a value of $N(\theta)$ outside $\Gamma$. So the step is ramified. Otherwise $\nu(\rho - c) \le \nu(z)/p$ for every $c \in N$. The inequality is strict, because the left side lies in $\Gamma \cup \{\infty\}$ and the right side does not. So $\rho \notin N$. The distance $\operatorname{dist}(\rho, N)$ is not attained: if $c \in N$ attained it, the leading monomial $m$ of $\rho - c$ would lie in $K_0 \subseteq N$ by (Mon), and $\nu(\rho - c - m) > \nu(\rho - c)$. So $\nu(\theta - c) = \nu(\rho - c) < 0$ for every $c \in N$. By (W3), $g - \wp(c) = \wp(\theta - c)$ has the value $p\nu(\rho - c)$. So the supremum of the values of $[g]_N$ is $p\operatorname{dist}(\rho, N)$, and it is not attained. The class is not trivial, and it is not ramified, so it is a defect class by Lemma 9.28.1, part 3. Lemma 9.28.2 gives a defect step. $\square$

As in Lemma 3.60.5, the step is decided by a comparison of $p\operatorname{dist}(\rho, N)$ with $\nu(z)$. The part $z$ plays the role of the odd part $y_{od}$ there, and $\rho$ plays the role of $w = y_{ev}^{1/p}$.

Now we find defect classes in both frames of Example 3.60.37 whose frame suprema are not attained.

**Theorem 9.32.21 (defect classes with a frame supremum that is not attained).** Take the data of Example 3.60.37 with $\kappa \notin X$ and $\kappa_1 \ne 0$, and put $c = x_2^{-2}$.

- (a) The step $\wp(\theta) = g$ with $g = Bt_2^2 = (vt_2)^2$ is a defect step over $N_2$, with $s([g]_{N_2}) = 5 - 5\sqrt2$. In the frame $(N_1, N_2, t_2)$, $D_{N_1}(g) = 1 - \sqrt2$, and it is not attained. So no $V \in [g]_{N_2}$ has $N_2 = h(k(x, t_1, V))$, and (Alt3) with the partner $t_1$ fails. (Alt3) holds with the partner $t_2$.
- (b) The step $\wp(\theta') = g'$ with $g' = c^2t_2t_1^2 = (c\tau t_1)^2$ is a defect step over $N_2$, with $s([g']_{N_2}) = 4 - 6\sqrt2$. In the frame $(B_2, N_2, t_1)$, $D_{B_2}(g') = 2 - 4\sqrt2$, and it is not attained. So (Alt3) with the partner $t_2$ fails. (Alt3) holds with the partner $t_1$.
- (c) The step $\wp(\theta'') = g + g'$ is a defect step over $N_2$, with $s([g + g']_{N_2}) = 4 - 6\sqrt2$. In the frame $(B_2, N_2, t_1)$, $D_{B_2}(g + g') = 2 - 4\sqrt2$, and it is not attained, so (Alt3) with the partner $t_2$ fails. In the frame $(N_1, N_2, t_2)$, $D_{N_1}(g + g') = 4 - 6\sqrt2$, and it is attained. The class $[g + g']_{N_2}$ contains a t-coordinate of $N_2$ over $N_1$, and (Alt3) holds with the partner $t_1$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. We use the repairs of the report: the induction for $q_i \equiv 1 \pmod 4$, the citation for $\operatorname{dist}(v, N_1)$, and the wording of the consequences. The exact values were checked by a script with exact arithmetic in $\mathbb{Q}(\sqrt2)$, and the proof does not depend on the script.

This statement is not in Lean.

*Proof.* Preliminaries.

- $q_i \equiv 1 \pmod 4$ for all $i$. This holds for $(p_1, q_1) = (1, 1)$. If $p_i$ is odd and $q_i \equiv 1 \pmod 4$, then $q_{i + 1} = 2p_i + 3q_i \equiv 2 + 3 = 5 \equiv 1 \pmod 4$. So $(1 + q_i)/2$ is odd for all $i$.
- The values of the terms of $v$, $\tau$, $t_1$ and $t_2$ increase strictly with $i$, to the limits $(1 - \sqrt2)/2$, $0$, $1$ and $0$ (the data before Lemma 3.60.13 and Example 3.60.37, part 4). With $\kappa_1 \ne 0$, each series has its least value at $i = 1$. So $\nu(v) = \nu(\tau) = 1 - \sqrt2$, $\nu(t_1) = 2 - \sqrt2$ and $\nu(t_2) = 2 - 2\sqrt2$.
- $\operatorname{dist}(v, N_1) = (1 - \sqrt2)/2$, and it is not attained. Indeed, $v \in H \setminus \hat K_0$ with $\operatorname{acc}(v) = (1 - \sqrt2)/2$. So (C) holds for $(v, h(K_0))$ with this distance (Lemma 3.60.7, part 4). Lemma 3.60.8 with $t = v$ and $N' = h(K_0)$ gives $\nu(v - e) < (1 - \sqrt2)/2$ for each $e \in h(h(K_0)(v^2)) = h(k(x, B)) = N_1$. The partial sums of $v$ lie in $K_0$, so the distance is $(1 - \sqrt2)/2$. By Lemma 9.32.18 in the frame $(N_1, N_2, t_2)$ of Lemma 9.32.11, part 5, $v \notin N_2$, and $\operatorname{dist}(v, N_2) = (1 - \sqrt2)/2$, not attained.
- $\operatorname{dist}(\tau, B_2) = 0$, and it is not attained. Indeed, $\tau \in H \setminus \hat K_0$, because its support has infinitely many points below $0$ (Lemma 3.54.6, part 1), and $\operatorname{acc}(\tau) = 0$. So (C) holds for $(\tau, h(K_0))$ with the distance $0$ (Lemma 3.60.7, part 4), and Lemma 3.60.8 with $t = \tau$ gives $\nu(\tau - e) < 0$ for each $e \in h(h(K_0)(\tau^2)) = B_2$. The partial sums of $\tau$ lie in $K_0$, so the distance is $0$. By Lemma 9.32.18 in the frame $(B_2, N_2, t_1)$ of Lemma 9.32.11, part 4, $\operatorname{dist}(\tau, N_2) = 0$, not attained.

(a) Defect. In characteristic $2$, $y^2 = \wp(y) + y$, so $g = \wp(vt_2) + vt_2$. The support of $vt_2$ lies in the set of the $\delta_i + 2\eta_j$. Their second coordinates $-(1 + q_i)/2 - 2q_j$ are odd, so these exponents are not in $2\Gamma$. They are all negative. So in Lemma 9.32.20 we have $\rho = z = vt_2 \in H_{od}^-$, with $\nu(z) = \nu(v) + \nu(t_2) = 3 - 3\sqrt2$. Since $t_2 \in N_2$, $\operatorname{dist}(vt_2, N_2) = \nu(t_2) + \operatorname{dist}(v, N_2) = (5 - 5\sqrt2)/2$. Then $2\operatorname{dist}(\rho, N_2) = 5 - 5\sqrt2 \le 3 - 3\sqrt2 = \nu(z)$, because $2 \le 2\sqrt2$. By Lemma 9.32.20, part 2 (b), the step is a defect step with $s = 5 - 5\sqrt2$.

Frame. In $(N_1, N_2, t_2)$ we have $g = 0 + 0 \cdot t_2 + Bt_2^2$. So $u = B$, $\vartheta = v$, $\lambda = 0$, $\delta = (1 - \sqrt2)/2$, $\chi = 2\delta = 1 - \sqrt2 < 0$, and $\xi = \nu(v) = 1 - \sqrt2 = \chi$. Theorem 9.32.19, part 2, gives $D_{N_1}(g) = 1 - \sqrt2$, not attained, and no $V \in [g]_{N_2}$ with $N_2 = N_1(V)^h = h(k(x, t_1, V))$. By Lemma 9.32.2, part 4, (Alt3) with the partner $t_1$ fails.

Partner $t_2$. Since $B = x_2^{-1}t_1$, $g = F(t_1)$ with $F = x_2^{-1}t_2^2X \in B_2[X]$, of degree $1 < p$. Proposition 9.32.4 in the frame $(B_2, N_2, t_1)$ gives (Alt3) with the partner $t_2$.

(b) Defect. As in (a), $g' = \wp(c\tau t_1) + c\tau t_1$. The support of $c\tau t_1$ lies in the set of the $(0, -2) + \eta_j + \gamma_i = (1 + p_i + p_j, -2 - q_i - q_j)$. The first coordinates are odd, so these exponents are not in $2\Gamma$. Their values are less than $-2\sqrt2 + 0 + 1 < 0$. So $\rho = z = c\tau t_1 \in H_{od}^-$, with $\nu(z) = -2\sqrt2 + (1 - \sqrt2) + (2 - \sqrt2) = 3 - 4\sqrt2$. Since $ct_1 \in N_2$, $\operatorname{dist}(z, N_2) = \nu(ct_1) + \operatorname{dist}(\tau, N_2) = 2 - 3\sqrt2$. Then $2\operatorname{dist}(z, N_2) = 4 - 6\sqrt2 \le 3 - 4\sqrt2$, because $1 \le 2\sqrt2$. Lemma 9.32.20, part 2 (b), gives a defect step with $s = 4 - 6\sqrt2$.

Frame. In $(B_2, N_2, t_1)$ we have $g' = 0 + 0 \cdot t_1 + (c^2t_2)t_1^2$. So $u = c^2t_2$, $\vartheta = c\tau$, $\delta = \nu(c) + \operatorname{dist}(\tau, B_2) = -2\sqrt2$, not attained, $\lambda = 1$, $\chi = 2(1 - 2\sqrt2) = 2 - 4\sqrt2 < 0$, and $\xi = \nu(c\tau) + 1 = 2 - 3\sqrt2 \ge \chi$. Theorem 9.32.19, part 2, and Lemma 9.32.2, part 4, give the claims on the frame and on the partner $t_2$.

Partner $t_1$. $g' = F(t_2)$ with $F = c^2t_1^2X \in N_1[X]$, of degree $1$. Proposition 9.32.4 in the frame $(N_1, N_2, t_2)$ gives (Alt3) with the partner $t_1$.

(c) Defect. $g + g' = \wp(\rho) + \rho$ with $\rho = vt_2 + c\tau t_1 \in H_{od}^-$, and $\nu(\rho) = \min(3 - 3\sqrt2, 3 - 4\sqrt2) = 3 - 4\sqrt2$. The distances $\operatorname{dist}(vt_2, N_2) = (5 - 5\sqrt2)/2$, about $-1.036$, and $\operatorname{dist}(c\tau t_1, N_2) = 2 - 3\sqrt2$, about $-2.243$, are different. By (D-add), $\operatorname{dist}(\rho, N_2) = 2 - 3\sqrt2$, and $2\operatorname{dist}(\rho, N_2) = 4 - 6\sqrt2 \le \nu(\rho)$. Lemma 9.32.20, part 2 (b), gives a defect step with $s = 4 - 6\sqrt2$.

Frame $(B_2, N_2, t_1)$. Here $g + g' = (x_2^{-1}t_2^2)t_1 + (c^2t_2)t_1^2$. So $a_1 = x_2^{-1}t_2^2$, with the value $4 - 5\sqrt2$, about $-3.071$, and $\vartheta = c\tau$, with the value $1 - 3\sqrt2$, about $-3.243$. So $\nu(\vartheta + a_1) = 1 - 3\sqrt2$, and $\xi = 2 - 3\sqrt2 \ge \chi = 2 - 4\sqrt2$, as in (b). Theorem 9.32.19, part 2, applies.

Frame $(N_1, N_2, t_2)$. Here $g + g' = (c^2t_1^2)t_2 + Bt_2^2$. So $a_1 = c^2t_1^2$, with the value $4 - 6\sqrt2$, and $\vartheta = v$, with the value $1 - \sqrt2$. So $\xi = 4 - 6\sqrt2 < \chi = 1 - \sqrt2$. Theorem 9.32.19, part 1, gives $D_{N_1}(g + g') = 4 - 6\sqrt2$, attained by a t-coordinate $V$ of $N_2$ over $N_1$ in the class. So $N_2 = h(k(x, t_1, V))$, and Lemma 9.32.2, part 4, gives (Alt3) with the partner $t_1$. $\square$

Two consequences.

- The first conclusion of Theorem 4.4.4, that a defect class has a representative with $M = \{1\}$ and so an attained frame supremum, fails at the second level. It fails in each of the two frames for some defect class, in an explicit example and without extra hypotheses. The reason is Theorem 9.32.19: a purely inseparable immediate extension of the base. So no proof of the widened question (Definition 9.28.26) through attainment of the frame supremum in one fixed frame can work.
- In the three examples the other frame works. Example (c) shows that this is not only a matter of linearity. In (c) both variables occur with the exponent $2$, one frame is obstructed, and the other is not.

Part (a) lives in the frame of Definition 9.26.17, so it decides a question left open in Sections 9.26 and 9.28.

**Corollary 9.32.22 (a step of neither kind whose number $\mu^*$ is not attained).** In the data of Theorem 9.32.21, the step $\wp(\theta) = Bt_2^2$ over $N_2$ is a defect step of neither kind (Definition 9.26.17). Its number $\mu^*$ is $1 - \sqrt2 < 0$, and it is not attained: no $f \in R$ has $\mu_f = \mu^*$.

Status: a result of this project from the referee report on the p4 research notes.

This statement is not in Lean.

*Proof.* Under (T), $(N_1, N_2, t_2)$ is a frame (Lemma 9.32.11, part 5), and the set $R$ of Definition 9.26.17 is its set of polynomial representatives in $N_1[S]$. By Proposition 9.32.3, part 1, $\mu^* = D_{N_1}(g)$, and $\mu^*$ is attained by some $f \in R$ if and only if $D_{N_1}(g)$ is attained. By Theorem 9.32.21 (a), $\mu^* = 1 - \sqrt2$, and it is not attained. The step is not of the first kind, since that would give $\mu^* = \infty$ (Proposition 9.28.35). It is not of the second kind: an $f_1 \in R$ with $M(f_1) = \{1\}$ would give a t-coordinate $f_1(t_2)$ in the class (Lemma 9.26.10, part 2), with $\mu_{f_1} \le \mu^* < 0$, and Proposition 9.32.3, part 3, would make $\mu^*$ attained. $\square$

So the answer to the item "the attainment of $\mu^*$ when $\mu^* < 0$" of Remark 9.26.27 and of Remark 9.28.36 is negative. The handbook already has steps of neither kind with $\mu^*$ attained: $\mu^* < 0$ in the families of Theorem 9.28.19 (Remark 9.28.36), and $\mu^* = 0$ in Theorem 9.28.51. Corollary 9.32.22 gives the first one with $\mu^*$ not attained. It is not a counterexample to the widened question of Definition 9.28.26, because (Alt3) holds with the partner $t_2$. Attainment fails in general, and the remaining question is whether such a step is still decided by another pair, as it is here.

Theorem 9.32.21 lives in the data of Example 3.60.37, outside the setting $g = A + Y$ of Part B. The next statement realizes the frame half of Question 9.32.9 in the data of Lemma 9.28.14.

**Proposition 9.32.23 (a frame supremum at $-p$ that is not attained).** Let $p$ be any prime and $k = \bar{\mathbb{F}}_p$. Take the data of Lemma 9.28.14: $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\sigma = x_1^{-2}s$ and $t_1 = \wp(\sigma)$ as in Proposition 4.4.5, so $\lambda_1 = -p$. Choose $\zeta_1 < \zeta_2 < \dots$ in $p\Gamma$ with $\zeta_1 = -p$ and the limit $0$, which is possible because $p\Gamma$ is dense in $\mathbb{R}$. Let $t_2 = t_\kappa = \sum_i\kappa_ix^{\zeta_i}$ with $\kappa \notin X$ as in Lemma 9.28.22, part 1, so that $t_2$ has the properties (E): $\lambda_2 = 0$, $\nu(t_2) = -p$, and $t_2$ is a t-element over $N_1$. Put $c = x_1^{p - 1}$,
$$Y = c^pt_2t_1^p, \qquad g = t_1 + Y.$$

Then $(t_1, t_2)$ is independent over $h(K_0)$, and in the frame $(B_2, N_2, t_1)$:

1. $D_{B_2}(Y) = D_{B_2}(g) = -p$, and neither is attained.
2. Every $e \in [Y]_{N_2}$ has $\nu(e) \le \operatorname{dist}(e, B_2) < -p$. So $s_Y \le -p$, and (R') fails for $Y$ with $\mu_A = -p$.
3. If $\wp(\theta) = g$ is a defect step over $N_2$, then (Alt3) holds for it with the partner $t_1$.
4. If $\wp(\theta) = g$ is a defect step over $N_2$ and $[Y]_{N_2}$ is a defect class with $s_Y = -p$, then $g$ is in (Res-d.b) of Theorem 9.32.7. Then Question 9.32.9 has a positive answer, but the instance is decided by the partner $t_1$.

Status: a result of this project from the p4 research notes, checked by the referee report on them. We use the repairs of the report: the generic choice of $\kappa$, and the hypothesis in part 4 that $g$ is a defect step. Parts 1 to 3 are proved. We do not know whether the hypotheses of part 4 hold.

This statement is not in Lean.

*Proof.* Independence. The argument of the proof of Theorem 9.28.41, part 1, with $n_0 = 1$, applies: $t_1$ is a t-element over $h(K_0)$ with the distance $-p$, $t_2$ is a t-element over $N_1$ with the distance $0$, and the partial sums of $t_2$ lie in $K_0$ and give $\operatorname{dist}(t_2, h(K_0)) \ge 0 = \operatorname{dist}(t_2, N_1) \ge \operatorname{dist}(t_2, h(K_0))$. By Lemma 9.28.39, $(B_2, N_2, t_1)$ is a frame with $\lambda = -p$.

The element $\tau_1 = t_2^{1/p} = \sum_i\kappa_i^{1/p}x^{\zeta_i/p}$ lies in $H$, because $\zeta_i/p \in \Gamma$. Its partial sums lie in $K_0$ by (Mon), and their distances to $\tau_1$ have values increasing to $0$. Its support has infinitely many points below $0$, so $\tau_1 \notin \hat K_0$ (Lemma 3.54.6, part 1). So (C) holds for $(\tau_1, h(K_0))$ with the distance $\operatorname{acc}(\tau_1) = 0$ (Lemma 3.60.7, part 4), and Lemma 3.60.8 gives $\nu(\tau_1 - b) < 0$ for each $b \in h(h(K_0)(t_2)) = B_2$. So $\operatorname{dist}(\tau_1, B_2) = 0$, and it is not attained.

(1) For $Y$: $a_0 = a_1 = 0$, $u = c^pt_2 \in B_2$, $\vartheta = c\tau_1$, $\delta = \nu(c) + 0 = p - 1$, not attained, $\lambda = -p$ and $\chi = p(p - 1 - p) = -p < 0$. Since $\nu(\tau_1) = \zeta_1/p = -1$, $\xi = \nu(c\tau_1) + \lambda = (p - 2) - p = -2 \ge -p$. For $g$: $a_1 = 1$ and $\xi = \nu(\vartheta + 1) - p \ge \min(p - 2, 0) - p = -p = \chi$. Theorem 9.32.19, part 2, gives both claims.

(2) The upper bound in the proof of Theorem 9.32.19, part 2, gives $\operatorname{dist}(e, B_2) < -p$ for $e \in [Y]_{N_2}$. Also $\nu(e) \le \operatorname{dist}(e, B_2)$, because $0 \in B_2$.

(3) $g = F(t_2)$ with $F = t_1 + c^pt_1^pX \in N_1[X]$, of degree $1$. Since $(N_1, N_2, t_2)$ is a frame, Proposition 9.32.4 gives (Alt3) with the partner $t_1$.

(4) Take $A = t_1$ with the normalization $(0, X)$, so $\mu_A = -p$, as in Theorem 9.32.7. Under the hypotheses, $[Y]_{N_2}$ is a defect class with $s_Y = -p$, and (R') fails by part 2. So $g$ is in (Res-d), and $D_g = -p$ is not attained by part 1. This is (Res-d.b). $\square$

What is missing for part 4. By Lemma 9.32.20 we must write $Y = (\vartheta t_1)^p$ in the form $\wp(\rho) + z$. Since $Y = \wp(\vartheta t_1) + \vartheta t_1$, this is the decomposition of $\vartheta t_1 = \vartheta\sigma^p - \vartheta\sigma$. If $\vartheta \in H^p$, which the choice of the $\zeta_i$ can arrange for $p = 2$, then $\vartheta\sigma^p = \wp(\vartheta^{1/p}\sigma) + \vartheta^{1/p}\sigma$, and $Y \equiv (\vartheta^{1/p} - \vartheta)\sigma$ modulo $\wp(H)$. To decide the kind of this class one needs the part in $H_{od}^-$ of this element and the distance of the rest to $N_2$. This depends on the fine structure of $s$. We have not carried this out.

### Part E. A decision procedure for classes of degree at most $p$

Theorem 9.32.19 decides attainment in a frame by one inequality. Lemma 9.32.2, part 4, turns attainment into (Alt3) with a given partner. Together they decide the widened question with a given partner for every class with a representative of degree at most $p$ in the other coordinate. The same method, applied to the purely inseparable step, gives the criterion of Lemma 3.60.25 in every frame and a necessary condition for the peeling question.

**Corollary 9.32.24 ((Alt3) with a given partner for classes of degree at most $p$).** Let $\wp(\theta) = g$ be a defect step over $N_2$, let $z \in \{t_1, t_2\}$, and let $(B_z, N_2, W)$ be a frame with $\lambda = \operatorname{dist}(W, B_z)$. Assume that $[g]_{N_2}$ contains $a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B_z$. Let $\vartheta = u^{1/p}$ and $\delta = \operatorname{dist}(\vartheta, B_z)$.

1. If $\delta$ is finite and not attained, and $\chi = p(\delta + \lambda) < 0$, then (Alt3) holds with the partner $z$ if and only if $\xi = \nu(\vartheta + a_1) + \lambda < \chi$.
2. If $\vartheta \in B_z$ and $a_1 + \vartheta \ne 0$, then (Alt3) holds with the partner $z$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

Lean: `Singularity.T5FrameSuprema.isExchangedGenWith_iff_lt` (part 1) and `Singularity.T5FrameSuprema.isExchangedGenWith_of_mem` (part 2) (tamnd/singularity-lean#994). (Alt3) with the partner $z$ is `Singularity.T5FrameSuprema.IsExchangedGenWith`, and `Singularity.T5FrameSuprema.meetsGenWith_iff_isExchangedGenWith` gives its form with the class $[g]_{N_2}$. In Lean $k(x)$ is an intermediate field $E_0$ in $N_2$. Both parts have the input `hcoord`, which is Lemma 9.26.10, part 2: each $F \in B_z[X]$ with $M(F) = \{1\}$ gives $N_2 = h(E_0(F(W), z))$. Part 1 also has the input `hframe`: each $V$ with $N_2 = h(E_0(V, z))$ gives a frame $(B_z, N_2, V)$. In Lean $B_z$ is a subfield, $\delta$ and $\lambda$ are real numbers, and the valuation $\nu$ of the frame and the valuation ring of the henselizations are not linked. The inputs give the link. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* (1) We may replace $g$ by the element $a_0 + a_1W + uW^p$ of its class: the defect step and (Alt3) with the partner $z$ depend only on the class. By Lemma 9.32.2, part 4, (Alt3) with the partner $z$ holds if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_z$. By Theorem 9.32.19, it does if and only if $\xi < \chi$.

(2) Here $g - \wp(\vartheta W) = a_0 + (a_1 + \vartheta)W$, because $\vartheta^p = u$. This is a representative of degree $1$, and Proposition 9.32.4 applies. $\square$

The examples of Theorem 9.32.21 and Proposition 9.32.23 are all decided by Corollary 9.32.24, together with Lemma 9.32.20 for the kind of the step. We now return to the cases of Part B.

The case (Res-r). Proposition 9.32.5, part 1, shows that (Res-r) is empty for $A = t_1$. For a general $A$ with $\mu_A \notin p\Gamma$, Proposition 9.32.5, part 2, shows that $D_Y = \mu_A$ is attained. So the obstruction of Theorem 9.32.19 never occurs for $[Y]_{N_2}$ in (Res-r). If $[Y]_{N_2}$ contains $a_0 + a_1t_1 + ut_1^p$ as in Theorem 9.32.19, then $D_Y = \min(\xi, \chi)$ is attained, so $\xi < \chi$, and $[Y]_{N_2}$ contains a t-coordinate of $N_2$ over $B_2$ with the distance $\mu_A$. What remains in (Res-r) is the odd tie problem of Proposition 9.32.5, part 3: does a polynomial maximizer $F$ of $[g]_{N_2}$ with $D_g = \mu_A \notin p\Gamma$ have $M(F) = \{1\}$? This is the transposed form of the odd configuration that Lemma X excludes at the first level. We have no new argument for it, and (Res-r) stays open for $\mu_A \notin p\Gamma$.

The case (Y-dom). We use the three cases of Proposition 9.32.6.

- Case (i), $D_Y < \mu_A$, is the widened question for $Y$ alone. Nothing in this section reduces it further. It is open.
- Case (ii), $D_Y = \mu_A$ and not attained, occurs at the level of frames: Proposition 9.32.23 gives it for $A = t_1$ at $-p$. Theorem 9.32.21 gives frame suprema that are not attained for defect classes, outside the setting $g = A + Y$. In case (ii) the partner $t_2$ is excluded for $g$ and for $Y$, and the partner $t_1$ question for $g$ is the same as for $Y$ (Proposition 9.32.6). For classes of degree at most $p$ in $t_2$ over $N_1$, Corollary 9.32.24 decides it. So case (ii) is decided for these classes.
- Case (iii) is as in Proposition 9.32.6 and Proposition 9.32.5, part 3. It is open in general.

Now the purely inseparable step. The tool is again Lemma 9.32.18. It turns the bound of Proposition 9.32.15 into a two sided criterion in any frame.

**Proposition 9.32.25 (Lemma 3.60.25 in any frame).** Take the setting of Proposition 9.32.14: $(u', s) \in \mathrm{Gen}^2(M)$, $B' = h(k(x, u'))$, $(B', M, s)$ is a frame, and $\lambda = \operatorname{dist}(s, B')$. Let $b = a_0 + a_1s + us^p \in M \setminus M^p$ with $a_0, a_1, u \in B'$ and $a_1 \ne 0$. Put $F_b = a_0 + a_1X + uX^p$, $\vartheta = u^{1/p}$ and $\delta = \operatorname{dist}(\vartheta, B') \in (-\infty, \infty]$. The following are equivalent.

- (a) Some untwisted element $d^pb + E^p$, with $d \in B' \setminus \{0\}$ and $E \in M$, is the second member of a pair $(u', V') \in \mathrm{Gen}^2(M)$.
- (b) There is $G \in B'[X]$ with $M_s(F_b + G^p) = \{1\}$.
- (c) $\nu(a_1) < p\delta + (p - 1)\lambda$.

In particular, assume (T), and let $a = A + Ct_2 + Bt_2^p$ with $A, B, C \in N_1$, $C \ne 0$ and $a \notin N_2^p$. Then an untwisted element $d^pa + E^p$, with $d \in N_1 \setminus \{0\}$ and $E \in N_2$, is the second member of a pair $(t_1, V') \in \mathrm{Gen}^2(N_2)$ for some such $d$ and $E$ if and only if $a$ is in case (i) of Lemma 3.60.25.

Status: a result of this project from the p4 research notes, checked by the referee report on them. We use the repair of the report: the last claim assumes $a \notin N_2^p$. The direction from (a) to (c) in the frame $(N_1, N_2, t_2)$ is Proposition 9.32.15. The converse gives the coordinates of case (i) of Section 3.60 by frames, without the input of [KV].

Lean: the equivalence of (a) and (c) is `Singularity.T5FrameSuprema.untwisted_iff_lt`, and the equivalence of (b) and (c) is `Singularity.T5FrameSuprema.dominant_iff_lt` (tamnd/singularity-lean#994), for finite $\delta$. The steps are `Singularity.T5FrameSuprema.exists_dominant_of_lt` ((c) implies (b)), `Singularity.T5FrameSuprema.untwisted_of_dominant` ((b) implies (a)) and `Singularity.T5FrameSuprema.lt_of_untwisted` ((a) implies (c)). `Singularity.T5FrameSuprema.lt_iff_lt_real` is the real form of (c). In Lean, to be the second member of a pair in $\mathrm{Gen}^2(M)$ is an abstract predicate `IsSecond`, with two inputs. The input `hcoord` is Proposition 9.32.14, part 3, with $d = 1$, and the input `happrox` is Proposition 9.32.14, part 1, with Lemma 9.26.10, part 3. The hypothesis `hb` is $b \notin M^p$. The last claim, under (T), is not in Lean. The Lean valuation is an abstract `AddValuation` on $\Omega$ with values in `WithTop ℝ`, and the frame axioms are the fields of `IsFrame`.

*Proof.* (c) implies (b). If $\delta$ is finite, (c) says $(\nu(a_1) + \lambda)/p - \lambda < \delta$. So there is $b' \in B'$ with $p\nu(\vartheta - b') + p\lambda > \nu(a_1) + \lambda$. If $\delta = \infty$, such a $b'$ exists as well. Put $G = -b'X$. Then $F_b + G^p = a_0 + a_1X + (u - b'^p)X^p$. Its Hasse derivative of order $1$ is $a_1$, of order $p$ is $u - b'^p = (\vartheta - b')^p$, and the others of positive order are $0$. So $w_1 = \nu(a_1) + \lambda < p\nu(\vartheta - b') + p\lambda = w_p$, and $M_s(F_b + G^p) = \{1\}$.

(b) implies (a). Put $F = F_b + G^p$. Then $F_b(s) = b$, so $\nu(b - F_b(s)) = \infty > w_1(F)$. Proposition 9.32.14, part 3, with $d = 1$ gives $(u', b + G(s)^p) \in \mathrm{Gen}^2(M)$.

(a) implies (c). If $\delta = \infty$, there is nothing to prove. Let $\delta$ be finite, and let $V' = d^pb + E^p$ be the second member of a pair $(u', V') \in \mathrm{Gen}^2(M)$. Take $\varepsilon$ as in Proposition 9.32.14, part 1, for $V'$, and choose $G \in B'[X]$ with $p\nu(E - G(s)) > \varepsilon$ (Lemma 9.26.10, part 1). Put $F = d^pF_b + G^p$. Then $V' - F(s) = (E - G(s))^p$, so $M_s(F) = \{1\}$ by Proposition 9.32.14, part 1. By (HD1), $F^{[1]} = d^pa_1$, so $w_1(F) = p\nu(d) + \nu(a_1) + \lambda$. Also $F^{[p]} = d^pu + (G^{[1]})^p$, so $F^{[p]}(s) = (d\vartheta + G^{[1]}(s))^p$. The element $\vartheta$ is algebraic over $B'$ with a finite distance, and $G^{[1]}(s)/d \in M$. Lemma 9.32.18 in the frame $(B', M, s)$ gives
$$\nu\big(\vartheta + G^{[1]}(s)/d\big) \le \delta.$$

So $w_p(F) \le p\nu(d) + p\delta + p\lambda$. Since $M_s(F) = \{1\}$, $w_1(F) < w_p(F)$, and this gives (c).

The last claim. Under (T), $(N_1, N_2, t_2)$ is a frame with $\lambda = \lambda_2$ and $B' = N_1 = h(k(x, t_1))$, and $(t_1, t_2) \in \mathrm{Gen}^2(N_2)$. Take $b = a$, $a_1 = C$ and $u = B$, so $\vartheta = \beta$. If $\beta \in N_1$, then $\delta = \infty$ and (c) holds. If $\beta \notin N_1$ and $\delta = \infty$, then the inequality of Lemma 3.60.25 fails, and (c) holds. If $\delta$ is finite, (c) is the negation of $p\delta + (p - 1)\lambda_2 \le \nu(C)$. So (c) is the negation of the criterion for case (ii) in Lemma 3.60.25, that is, $a$ is in case (i). $\square$

For representatives of degree greater than $p$ we only have a necessary condition. It is the condition stated with Question 9.32.17.

**Proposition 9.32.26 (a necessary condition for the peeling question).** Take the setting of Proposition 9.32.14, and let $b \in M \setminus M^p$. Let $F \in B'[X]$, and for $j \ge 1$ put $U_j = F^{[pj]}(s) \in M$.

1. Let $G \in B'[X]$ with $M_s(F + G^p) = \{1\}$. Then for every $j \ge 1$,
$$\text{(NC}_j\text{)} \qquad w_1(F) - pj\lambda < p\operatorname{dist}(U_j^{1/p}, M) = \operatorname{dist}(U_j, M^p).$$
2. Let $d \in B' \setminus \{0\}$ and $E \in M$ with $(u', d^pb + E^p) \in \mathrm{Gen}^2(M)$, and let $\varepsilon$ be as in Proposition 9.32.14, part 1, for $V' = d^pb + E^p$. If $p\nu(d) + \nu(b - F(s)) > \varepsilon$, then (NC$_j$) holds for every $j \ge 1$.

Status: a result of this project from the p4 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* First, for $U \in M$ and $c \in M$, $\nu(U - c^p) = p\nu(U^{1/p} - c)$, and $c^p$ runs over $M^p$ when $c$ runs over $M$. So $p\operatorname{dist}(U^{1/p}, M) = \operatorname{dist}(U, M^p)$.

(2) Choose $G \in B'[X]$ with $p\nu(E - G(s)) > \varepsilon$ (Lemma 9.26.10, part 1), and put $P = d^pF + G^p$. Then $d^pb + E^p - P(s) = d^p(b - F(s)) + (E - G(s))^p$ has a value greater than $\varepsilon$. So $M_s(P) = \{1\}$ by Proposition 9.32.14, part 1. By (HD1), $w_1(P) = p\nu(d) + w_1(F)$ and
$$P^{[pj]}(s) = d^pU_j + G^{[j]}(s)^p = \big(dU_j^{1/p} + G^{[j]}(s)\big)^p.$$

Since $G^{[j]}(s)/d \in M$, $\nu(U_j^{1/p} + G^{[j]}(s)/d) \le \operatorname{dist}(U_j^{1/p}, M)$. So
$$w_{pj}(P) \le p\nu(d) + p\operatorname{dist}(U_j^{1/p}, M) + pj\lambda.$$

Now $M_s(P) = \{1\}$ gives $w_1(P) < w_{pj}(P)$, and (NC$_j$) follows after we subtract $p\nu(d) + pj\lambda$.

(1) This is the same computation with $d = 1$ and $P = F + G^p$. $\square$

What Proposition 9.32.26 gives for Question 9.32.17.

1. The condition stated after Question 9.32.17, $\operatorname{dist}(F_a^{[pj]}(s_1), N_2^p) > w_1(F_a) - pj\lambda$ for each $j \ge 1$, is necessary for a positive answer. This is part 1 with $M = N_2$ and $F = F_a$.
2. For $F_a$ of the form $a_0 + a_1X + uX^p$ it is also sufficient. Then the question is decided by the single inequality (c) of Proposition 9.32.25.
3. In general, sufficiency is a simultaneous approximation problem. The Hasse derivatives $G^{[j]}(s)$ of one $G$ must approximate $-U_j^{1/p}$ for all $j$ at once, and for $j = 1$ the approximation must be by elements of $M$, not of $B'$. In Theorem 9.32.13 only $j = 1$ matters, and $U_1^{1/2} = v$ is approximated inside $B'$ by $x^{\delta_1}$, so one linear $G$ suffices. This is open in general.
4. The obstruction in item 1 is the inseparable twin of Theorem 9.32.19. Peeling by $p$-th powers stops at $\operatorname{dist}(U_j, M^p)$, and it fails when this distance is at most $w_1 - pj\lambda$. In case (ii), in the frame $(N_1, N_2, t_2)$, it always fails, by Propositions 9.32.15 and 9.32.25. In the frame $(B_2, N_2, s_1)$ the condition depends on the data. We know no step of case (ii) in which (NC$_j$) fails for some $j$ in the frame $(B_2, N_2, s_1)$.

So Question 9.28.53, for untwisted candidates with a representative of degree at most $p$, is decided by Proposition 9.32.25. For twisted candidates, with $d \in M \setminus B'$ or with higher powers of $b$ when $p > 2$, we have no criterion. Question 9.28.53 and the general part of Question 3.60.42 stay open.

The state of knowledge. This is a report, not a theorem. No counterexample to the widened question of Definition 9.28.26 is known. Every defect step examined in the handbook satisfies (Alt3) with one of the two standard partners: Theorem 9.28.23, Example 9.28.46, Theorem 9.32.21 (a), (b) and (c), and Proposition 9.32.23, part 3, under its hypothesis. The purely inseparable step of Theorem 9.32.13 has the form (a) of Proposition 9.24.28 with the partner $t_2$. The failures in this section are failures for one partner: Theorem 9.32.21, Proposition 9.32.23, part 1, and Proposition 9.32.15. They are not counterexamples, because the widened question allows any generating pair.

### What stays open

- The widened question of Definition 9.28.26 in general. For the steps $g = A + Y$, the open cases are now: (Res-r) for $\mu_A \notin p\Gamma$, which is the odd tie problem of Proposition 9.32.5, part 3; (Res-d.c), which is the widened question for the exchanged pair; and the cases (i) and (iii) of (Y-dom). Case (ii) of (Y-dom) is open for classes with no representative of degree at most $p$ in $t_2$ over $N_1$.
- Question 9.32.9. The frame half has a positive answer (Proposition 9.32.23, parts 1 and 2). The defect half, that is, the hypotheses of Proposition 9.32.23, part 4, is open.
- A class that is obstructed in both frames at once. No defect class of $N_2$ is known whose frame supremum fails to be attained in $(N_1, N_2, t_2)$ and in $(B_2, N_2, t_1)$.
- Question 9.32.17, and the sufficiency of the conditions (NC$_j$) of Proposition 9.32.26 for representatives of degree greater than $p$.
- Question 9.28.53 and the general part of Question 3.60.42 for twisted candidates.
- Question 9.28.43, which the case split of Part B depends on.
- The tie hypothesis (P) of Proposition 9.32.3, part 4, in the frame $(B_2, N_2, t_1)$, that is, a transposed form of Lemma X.

### Exercises

1. Show that the Hasse derivatives of $X^p$ in characteristic $p$ are $0$ in the orders $1, \dots, p - 1$, and that $(X^p)^{[p]} = 1$. *Hint:* $(X^p)^{[i]} = \binom{p}{i}X^{p - i}$, and $p$ divides $\binom{p}{i}$ for $0 < i < p$.
2. Let $(B, L, W)$ be a frame, and let $g = a_0 + a_1W + uW^p$ with $a_0, a_1 \in B$ and $u \in B^p$. Show that $D_B(g)$ is attained or infinite. *Hint:* with $\vartheta^p = u$, the element $g - \wp(\vartheta W)$ has degree at most $1$ in $W$. Then use Proposition 9.32.3, parts 2 and 3.
3. Show that the hypothesis "algebraic" in Lemma 9.32.18 cannot be dropped. *Hint:* take $\vartheta = W$.
4. Let $p = 2$, and let $f = x_1^{-4}$ with $\nu(x_1) = 1$. Write $f = \wp(\rho) + z$ as in Lemma 9.32.20, part 1, with $z \in H_{od}^-$. *Hint:* $-4 = 2^2 \cdot (-1)$, and $\wp(x_1^{-2} + x_1^{-1}) = x_1^{-4} - x_1^{-1}$.
5. In the data of Theorem 9.32.21, compute $\operatorname{dist}(Bt_2^2, B_2)$ in the frame $(B_2, N_2, t_1)$, and compare $D_{B_2}(Bt_2^2)$ with $s([Bt_2^2]_{N_2})$. *Hint:* $Bt_2^2 = x_2^{-1}t_2^2t_1$, and $\lambda = 1$ in this frame (Lemma 9.32.11, part 4). Use Proposition 9.26.6 and Proposition 9.32.3, part 3.
6. Check the comparisons of values in the proof of Theorem 9.32.21 (c): $4 - 5\sqrt2 > 1 - 3\sqrt2$, $(5 - 5\sqrt2)/2 > 2 - 3\sqrt2$, and $4 - 6\sqrt2 < 1 - \sqrt2$. *Hint:* move the rational parts to one side, and compare squares of positive numbers.
7. Show that condition (c) of Proposition 9.32.25 does not change when $b$ is replaced by $b + (es + e')^p$ with $e, e' \in B'$. *Hint:* $u$ becomes $u + e^p$, so $\vartheta$ becomes $\vartheta + e$, and $\delta$ stays the same.
8. Assume (T), and let $a = A + Ct_2 + Bt_2^p$ be in case (ii). Show directly that (NC$_1$) of Proposition 9.32.26 fails in the frame $(N_1, N_2, t_2)$ for $F = A + CX + BX^p$. *Hint:* $U_1 = B$, so $\operatorname{dist}(U_1^{1/p}, N_2) = \delta$ by Lemma 3.60.11. Then use the inequality of Lemma 3.60.25.
9. In Proposition 9.32.23 with $p = 3$, compute $\delta$, $\chi$ and $\xi$ for $Y$ and for $g$. Check that $\xi \ge \chi$ in both cases. *Hint:* $\nu(c) = 2$, $\nu(\tau_1) = -1$ and $\lambda = -3$.

### What this section does not prove

- It does not prove T5-HR in any new cell. Its new HR step is the purely inseparable step of Theorem 9.32.13.
- It does not answer the widened question of Definition 9.28.26 in general. It decides (Alt3) with a given partner only for classes with a representative of degree at most $p$ in the other coordinate (Corollary 9.32.24).
- It does not decide (Res-r) for $\mu_A \notin p\Gamma$, (Res-d.c), or the cases (i) and (iii) of (Y-dom).
- It does not decide whether the steps of Proposition 9.32.23 are defect steps, so it does not answer Question 9.32.9.
- It does not give a defect class of $N_2$ that is obstructed in both frames, and it does not give a counterexample to the widened question.
- It does not decide Questions 9.28.43, 9.28.53 and 9.32.17, or the general part of Question 3.60.42.
- It does not prove M for any new field.

### The next step

The first task is (Res-r), the odd tie problem of Proposition 9.32.5, part 3. Theorem 9.32.19 shows that the inseparable obstruction cannot occur there, so the only possible failure is a polynomial maximizer $F$ with $\mu_F = \mu_A$ and $J(F) = p^s > 1$. Two steps come first. One is Question 9.28.43, because (Res-r) is defined through $\mu_A$, and a dependence on the normalization would change the case split. The other is a transposed form of Lemma X over the base $B_2$, by the parity argument of Proposition 9.32.3, part 3: there the index $pj$ cannot tie with an odd weight, because $(1 - pj)\mu'$ would lie in $p\Gamma$. The first test case is a class with a representative of degree at most $p^2$ in $t_1$, where the Hasse derivatives can be written out.

The second task is the defect half of Question 9.32.9. It is the decomposition of $Y = (\vartheta t_1)^p$ by Lemma 9.32.20, with $t_1 = \wp(x_1^{-2}s)$ from Proposition 4.4.5. It should be done first for $p = 2$, with the $\zeta_i$ chosen so that $\vartheta \in H^2$. This is a finite bookkeeping problem on Hahn series supports, of the kind of Theorem 9.32.21, and an exact script can check it.

The third task is the search for a class obstructed in both frames. Take $p = 2$, the data of Theorem 9.32.21, and the family $g = aBt_2^2 + bc^2t_2t_1^2 + et_1^2t_2^2$ with monomials $a, b, e \in K_0$. Write $\xi$ and $\chi$ in both frames, and check exactly whether $\xi \ge \chi$ can hold in both at once. Then check the defect condition with Lemma 9.32.20. A positive answer would defeat (Alt3) with both standard partners. It would still not be a counterexample to the widened question, which allows other pairs.

The fourth task is Question 9.28.53 for twisted candidates. For $p = 2$ and the partner $t_1$ these are $V = v_0 + v_1\theta$ with $v_1 \in N_2 \setminus N_1$. The calibration cases are Example 3.60.38 and Proposition 3.60.41, where the answer is known: compute the weights for $v_1 = t_2$ and $v_1 = t_2 + b$ with a monomial $b \in K_0$. After that, the task is to find a strict case (ii) step in which (NC$_j$) fails in the frame $(B_2, N_2, s_1)$.

On the formal side, Lemma 9.32.18 is in Lean, and Theorem 9.32.19 is in Lean except that the element of part 1 is a t-coordinate (tamnd/singularity-lean#994). Corollary 9.32.24 and Proposition 9.32.25 are in Lean with the inputs that their Lean lines name, and some valuation steps of Lemma 9.32.20 are in Lean. These results use only Proposition 9.26.6, Lemma 9.26.10 and Lemma 4.5.8 over a henselian base, and they are short.

### Status

- Definition 9.32.1 is a definition of this project.
- Lemmas 9.32.2, 9.32.11, 9.32.18 and 9.32.20, Propositions 9.32.3 to 9.32.6, 9.32.8, 9.32.10, 9.32.14 to 9.32.16, 9.32.23, 9.32.25 and 9.32.26, Theorems 9.32.7, 9.32.12, 9.32.13, 9.32.19 and 9.32.21, and Corollaries 9.32.22 and 9.32.24 are results of this project. A second reader of the project checked their proofs and found no error after the repairs that are in the text. Corollary 9.32.22 was pointed out by that reader.
- Lemma 9.32.18 is the form of Lemma 3.60.11 in a frame. Lemma 9.32.20 is elementary Artin-Schreier theory in a Hahn field, and we do not claim that it is new.
- Theorems 9.32.12, 9.32.13 and 9.32.21 are unconditional and explicit, for $p = 2$. Proposition 9.32.23 is unconditional in parts 1 to 3, and part 4 is conditional on its hypotheses.
- The exact values in Theorem 9.32.21 were also checked by a script with exact arithmetic in $\mathbb{Q}(\sqrt2)$. The proof does not depend on the script.
- Questions 9.32.9 and 9.32.17 are open.
- Lemma 9.32.18 is in Lean, and Theorem 9.32.19 is in Lean except that the element of part 1 is a t-coordinate (tamnd/singularity-lean#994, the module T5FrameSuprema). Corollary 9.32.24 and Proposition 9.32.25, except its last claim, are in Lean with the inputs that their Lean lines name. Parts of Proposition 9.32.3, Proposition 9.32.5 and Lemma 9.32.20 are in Lean (tamnd/singularity-lean#994 and #1003). The Lean lines give the details. None of the other statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The frame is the setting of Theorem 4.4.4 and of Section 9.26 with the base field as a parameter. The attainment criterion, Proposition 9.32.3, is the argument of Case 1 of Theorem 4.4.4 read backwards. The obstruction of Theorem 9.32.19 is the Artin-Schreier twin of Lemma 3.60.25. Both come from an element $\vartheta$ with $\vartheta^p$ in the base whose distance to the base is finite and not attained, and Lemma 3.60.11, in the form of Lemma 9.32.18, keeps this distance in the frame. At the first level the base $h(K_0)$ is defectless, so such an element does not exist, and this is why Theorem 4.4.4 holds there. A referee of the project checked the section and asked for the repairs that are in it: the completion argument in Lemma 9.32.2, part 2, the constant polynomials in Proposition 9.32.3, part 1, the hypotheses of the remarks after Theorem 9.32.19, the induction for $q_i \equiv 1 \pmod 4$ and the citation for $\operatorname{dist}(v, N_1)$ in Theorem 9.32.21, the wording of its consequences, the generic choice of $\kappa$ and the defect hypothesis in Proposition 9.32.23, and the hypothesis $a \notin N_2^p$ in Proposition 9.32.25. The referee also rejected a heuristic on two simultaneous obstructions, and it is not in this section.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their limits, through Lemma 3.54.6 and the partial sums of the Hahn series $v$, $\tau$ and $\tau_1$.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and the algebraic point test for t-elements, through Lemma 9.6.1. Proposition 9.32.25 gives the coordinates of case (i) of Section 3.60 without this input.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and their embedding into the completion, Artin-Schreier defect extensions (Lemma 9.28.2), and defectless fields (Theorem 4.2.5).
