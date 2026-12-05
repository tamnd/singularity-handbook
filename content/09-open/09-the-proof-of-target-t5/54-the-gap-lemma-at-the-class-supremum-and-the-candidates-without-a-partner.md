---
title: "The gap lemma at the class supremum and the candidates without a partner"
nodes: []
sources: [Kap42, KV, Kuh-book, Kuh19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The gap lemma at the class supremum and the candidates without a partner

Sections 9.42, 9.43 and 9.45 study the defect steps over $N_2$ in two configurations: (D-aa), and (D-33) at $s_g = 0$. In both, the standard partners $t_1$ and $t_2$ fail. So a partner, if one exists, lies outside $\{t_1, t_2\}$. The tools of Section 9.43 reach only the candidates with an independent standard complement (Corollary 9.43.9 and Proposition 9.43.14). For the other candidates Section 9.45 proved a gap lemma without the condition (H), at a loss $\Delta$ in the threshold (Theorem 9.45.14). It also bounded the frame supremum over the base of such a candidate by an interval of length $\Delta$ (Corollary 9.45.15). This section sharpens both results, and it decides some cases that the earlier sections left open.

The first result removes the loss, at a price. Let $(z, w)$ generate $N_2$, and let $(E_w, N_2, z)$ be a frame. If $D_{E_z}(g) > s_g$, then $w$ is a partner or $D_{E_w}(g) > s_g$ (Theorem 9.54.1). The proof is the proof of Theorem 9.45.14 with one new case split. We compare $\operatorname{dist}(Y, E_w)$, and not $\nu(Y)$, with the weight $\mu + \Delta$ of the normalized polynomial. With both standard frames and no standard partner, the two standard frame suprema exceed $s_g$ together or not at all (Corollary 9.54.2). In (D-aa) and in (D-33) at $0$, the frame supremum over the base of every t-coordinate $W$ of $N_2$ over $B_2$ or over $N_1$ is exactly $s_g$, and a partner $W$ with a frame over its base must pass a coset test (Corollary 9.54.3).

The second part starts with a fact on distances. Under (Ind), an element of $N_1$ has the same distance to $B_2$ as to $h(K_0)$, and an element of $B_2$ has the same distance to $N_1$ as to $h(K_0)$ (Lemma 9.54.4). For the translated coordinates $W_v = t_1 - v$ with $v \in B_2$ we get $\operatorname{dist}(W_v, h(K_0)) = \min(d, \lambda_1)$ with $d = \operatorname{dist}(v, h(K_0))$, and $t_2$ is an independent complement of $W_v$ exactly when $d \ge \lambda_1$ (Proposition 9.54.5). This decides the case $d = \lambda_1$, which Sections 9.43 and 9.45 left open. If $N_2 = h(N_1(v))$, then $W_v$ always has an independent standard complement (Proposition 9.54.6). So in (D-33) at $0$ no such $W_v$ is a partner, and in (D-aa) such a $W_v$ must pass a coset test. Proposition 9.54.8 proves Proposition 9.42.16 on separated representatives under weaker hypotheses. Lemma 9.54.9 states item 7 of Remark 9.43.19 in a form that does not depend on a choice of pair. Remark 9.54.10 follows the route through Kuhlmann's theorem on henselian rationality over a tame base, and shows where it stops.

The section has two parts. Part A proves the gap lemma at the threshold $s_g$ and two corollaries. They strengthen Part D of Section 9.45. Part B treats the translated coordinates, the separated representatives, the generators inside the previous field of the chain, and the route through Kuhlmann's theorem.

The section does not decide (D-aa) or (D-33) at $0$. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.40, 9.42, 9.43 and 9.45. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, and the value group $\Gamma$ of $K_0$ is free of rank $m$. We put $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$, $N_2 = h(k(x, t_1, t_2))$, and $E_z = h(k(x, z))$ for $z \in N_2$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. Frames, weights, dominant sets and frame suprema are those of Definition 9.32.1. For a defect step $\wp(\theta) = g$ over $N_2$, $s_g$ is the supremum of the values of $[g]_{N_2}$. By Lemma 9.28.1, part 3, $s_g \le 0$, it is not attained, and the values of the class lie in $p\Gamma$.

Frame suprema without a frame. For a henselian field $E \subseteq N_2$ and $g \in N_2$ we write
$$D_E(g) = \sup_{e \in [g]_{N_2}}\operatorname{dist}(e, E),$$
by the formula of Definition 9.32.1, part 3. The formula makes sense also when no frame over $E$ is known, as in Part D of Section 9.45. Since $0 \in E$, we have $\nu(e) \le \operatorname{dist}(e, E)$ for each $e$ in the class. So $D_E(g) \ge s_g$ always. If the class meets $E$, then $D_E(g) = \infty$.

Hypotheses. The hypothesis (Imm) says that $N_2/K_0$ is immediate. The hypotheses (Ind) and (SHI) are those of Section 9.40: (Ind) is (Imm) together with the independence of $(t_1, t_2)$ over $h(K_0)$ (Definition 9.28.38), and (SHI) implies (Ind). Under (Ind) we put $\lambda_k = \operatorname{dist}(t_k, h(K_0))$, and the standard frames are $\mathcal{F}_1 = (B_2, N_2, t_1)$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$. Lemma 9.28.39 gives $\operatorname{dist}(t_1, B_2) = \lambda_1$ and $\operatorname{dist}(t_2, N_1) = \lambda_2$. The configurations (D-aa) and (D-33) carry the hypotheses of Propositions 9.40.12 and 9.40.13. "(D-33) at $0$" means the hypotheses of Proposition 9.42.7: (D-33) with $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$, as in Part E of Section 9.43. Both configurations contain (SHI), so (Ind) and (Imm) hold in them. In both, neither $t_1$ nor $t_2$ is a partner, and $D_{N_1}(g) = D_{B_2}(g) = s_g$ (Proposition 9.40.12, parts 1 and 2, and Proposition 9.42.7, part 1).

Partners and complements. These are as in the Setting of Section 9.43. An element $z \in N_2$ is a *partner* of the step if there is $\theta'$ with $\theta' - \theta \in N_2$ and $N_2(\theta) = h(k(x, \theta', z))$. A *complement* of $z$ is an element $w \in N_2$ with $N_2 = h(k(x, z, w))$. It is *independent* if the pair $(z, w)$ is independent over $h(K_0)$. By Lemma 9.28.39 this does not depend on the order of the pair. If (Imm) holds and $(E_z, N_2, W)$ is a frame, then $z$ is a partner if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_z$ (Lemma 9.43.1). The distance coset $\mathcal{C}(E)$ of a frame $(E, N_2, W)$ is that of Definition 9.43.2.

Normalizations. Let $z$ be a coordinate of $E_z$ over $h(K_0)$ with $d_z = \operatorname{dist}(z, h(K_0)) < \infty$. For $f \in h(K_0)[X]$ the weights over $h(K_0)$ at $z$ are $w_i(f) = \beta_i(f) + id_z$ with $\beta_i(f) = \nu(f^{[i]}(z))$. A *normalization* of a defect class $[A]_{E_z}$ is a pair $(c_0, f)$ with $c_0 \in E_z$, $f \in h(K_0)[X]$, $A - \wp(c_0) = f(z)$ and $M(f) = \{1\}$. This is the normalization of the paragraph before Lemma 9.28.42, read for $z$ and $E_z$ as in the proof of Theorem 9.45.14, part 2. Its number is $\mu = w_1(f)$.

Two facts. We use them often.

- (F1) This is Lemma 9.38.1, part 1. If $L/B$ is immediate and $e \in L \setminus B$, then $\operatorname{dist}(e, B)$ is not attained, and $\operatorname{dist}(e, B) > \nu(e)$. So $\nu(e - b) < \operatorname{dist}(e, B)$ for each $b \in B$.
- (F2) The sup-min identity. For families $(f_i)$ and $(h_j)$ in $\mathbb{R} \cup \{\infty\}$,
$$\sup_{i, j}\min(f_i, h_j) = \min\big(\sup_i f_i, \sup_j h_j\big).$$

*Proof of (F2).* The left side is at most the right side, since $\min(f_i, h_j) \le f_i$ and $\min(f_i, h_j) \le h_j$. Conversely, let $c$ be a real number below the right side. Choose $i$ with $f_i > c$ and $j$ with $h_j > c$. Then $\min(f_i, h_j) > c$. So the left side is at least the right side. $\square$

A consequence of (F2): for a field $E$ and elements $a$, $b$,
$$\operatorname{dist}(a + b, E) \ge \min\big(\operatorname{dist}(a, E), \operatorname{dist}(b, E)\big).$$
Indeed $\nu(a + b - c_1 - c_2) \ge \min(\nu(a - c_1), \nu(b - c_2))$ for $c_1, c_2 \in E$, and $c_1 + c_2$ runs through $E$.

### Part A. The gap lemma at the threshold $s_g$

Theorem 9.45.14, part 2, needs $D_{E_z}(g) > s_g + \Delta_z$. The loss $\Delta_z$ comes from one place in the proof: Step 5 needs every weight of an approximating polynomial $F_Y$ above $\mu + \Delta_z$, and the proof bounds these weights by $\nu(Y)$. The bound that the proof really needs is $\operatorname{dist}(Y, E_w) > \mu + \Delta_z$. When this bound fails, the element $Y$ is close to nothing in $E_w$, and the class itself is then far from $E_w$ in the sense that its frame supremum over $E_w$ is large. That is the second alternative.

**Theorem 9.54.1 (the gap lemma at the threshold $s_g$).** Assume (Imm). Let $z, w \in N_2$ with $N_2 = h(k(x, z, w))$, and assume that $(E_w, N_2, z)$ is a frame. Put $d_z = \operatorname{dist}(z, h(K_0))$ and $\Delta_z = \operatorname{dist}(z, E_w) - d_z$, as in Theorem 9.45.14, part 2. Let $\wp(\theta) = g$ be a defect step over $N_2$ with $D_{E_z}(g) > s_g$. Take $e \in [g]_{N_2}$ and $b \in E_z$ with $\nu(e - b) > s_g$. Put $Y = e - b$, and take a normalization $(c_0, f)$ of $[b]_{E_z}$ with the number $\mu = w_1(f)$.

1. $[b]_{E_z}$ is a defect class, and $\mu \le s_g$.
2. If $\operatorname{dist}(Y, E_w) > \mu + \Delta_z$, then $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_w$ with the distance $\mu + \Delta_z$, and $w$ is a partner. This holds in particular when $\mu + \Delta_z \le s_g$, and when $\nu(Y) > s_g + \Delta_z$.
3. If $\operatorname{dist}(Y, E_w) \le \mu + \Delta_z$, then $D_{E_w}(g) \ge \operatorname{dist}(Y, E_w) > s_g$.

So $w$ is a partner, or $D_{E_w}(g) > s_g$. We make no claim that $\mu$ is independent of the choice of $e$, $b$ and the normalization.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean. We use the form that the report proposed: the split on $\operatorname{dist}(Y, E_w)$ in the place of the split on $\mu + \Delta_z$ of the notes, so that the theorem contains Theorem 9.45.14, part 2.

*Proof.* The inputs. As in Theorem 9.45.14, part 0, read for $z$ and $E_w$ in the proof of part 2 of that theorem, $d_z \le \operatorname{dist}(z, E_w) < \infty$. So $0 \le \Delta_z < \infty$, and $z$ is a coordinate of $E_z$ over $h(K_0)$. By (Imm), $E_z$ and $E_w$ are henselian with the value group $\Gamma$ and the residue field $k$ (the Setting of Section 9.43). The elements $e$ and $b$ exist: some $e$ in the class has $\operatorname{dist}(e, E_z) > s_g$, and then some $b \in E_z$ has $\nu(e - b) > s_g$. Write $e = g - \wp(c_1)$ with $c_1 \in N_2$.

(1) We have $e = b + Y$ with $b \in E_z$ and $\nu(Y) > s_g$. Steps 1 and 2 of the proof of Theorem 9.40.3, part 2, use only $\nu(Y) > s_g$, (Imm) and Lemma 9.28.1 over the first level field and over $N_2$ (the proof of Theorem 9.45.14, part 1). Read with $E_z$ in the place of $N_1$ and $A = b$, they show that $[b]_{E_z}$ is a defect class with a supremum $s_b \le s_g$. Proposition 4.5.12 with the base $h(K_0)$, the coordinate $z$ and $L = E_z$ gives a normalization, so the choice of $(c_0, f)$ is possible. The proof of Lemma 9.28.42, parts 2 and 3, works for $z$ and $E_z$ (the proof of Theorem 9.45.14, part 2). It gives $\mu \le s_b \le s_g$.

The weights over $E_w$. The number $\beta_i(f) = \nu(f^{[i]}(z))$ does not depend on the base. In the frame $(E_w, N_2, z)$ the weights of $f$, read as an element of $E_w[X]$, are
$$w'_i(f) = \beta_i(f) + i\operatorname{dist}(z, E_w) = w_i(f) + i\Delta_z.$$
As in Step 4 of the proof of Theorem 9.45.14, $M(f) = \{1\}$ and $\Delta_z \ge 0$ give $M'(f) = \{1\}$ and $\mu'_f = \mu + \Delta_z$. In particular $f$ is not constant. Proposition 9.26.6 over $E_w$ gives
$$\operatorname{dist}(f(z), E_w) = \mu + \Delta_z.$$
The element of the class. Since $c_0 \in E_z \subseteq N_2$,
$$e - \wp(c_0) = \big(b - \wp(c_0)\big) + Y = f(z) + Y$$
lies in $[g]_{N_2}$.

(2) Let $\operatorname{dist}(Y, E_w) > \mu + \Delta_z$. Fix a real number $\Lambda > \max(0, \mu + \Delta_z)$. Lemma 9.26.10, part 1, in the frame $(E_w, N_2, z)$ gives $F_Y \in E_w[X]$ with $\nu(Y - F_Y(z)) > \Lambda$. By the consequence of (F2),
$$\operatorname{dist}(F_Y(z), E_w) \ge \min\big(\operatorname{dist}(Y, E_w), \operatorname{dist}(F_Y(z) - Y, E_w)\big) \ge \min\big(\operatorname{dist}(Y, E_w), \Lambda\big) > \mu + \Delta_z.$$
If $F_Y$ is not constant, Proposition 9.26.6 over $E_w$ gives $\mu'_{F_Y} > \mu + \Delta_z$, so $w'_i(F_Y) > \mu + \Delta_z$ for each $i \ge 1$. If $F_Y$ is constant, each $w'_i(F_Y)$ is $\infty$. Put $F = f + F_Y \in E_w[X]$. At the index $1$ the two summands have different weights, so $w'_1(F) = \mu + \Delta_z$. At an index $i \ge 2$, $w'_i(F) \ge \min(w'_i(f), w'_i(F_Y)) > \mu + \Delta_z$. So $F$ is not constant, $M'(F) = \{1\}$ and $\mu'_F = \mu + \Delta_z$. Now
$$g - \wp(c_1) - \wp(c_0) = F(z) + \big(Y - F_Y(z)\big).$$
The last term has a positive value, so it lies in $\wp(N_2)$ by Lemma 4.2.19. So $F(z) \in [g]_{N_2}$. By Lemma 9.26.10, part 2, $F(z)$ is a t-coordinate of $N_2$ over $E_w$, and its distance is $\mu'_F = \mu + \Delta_z$ by Proposition 9.26.6. Since $E_w = h(k(x, w))$, Lemma 9.43.1 in the frame $(E_w, N_2, z)$ shows that $w$ is a partner.

The two special cases. If $\mu + \Delta_z \le s_g$, then $\operatorname{dist}(Y, E_w) \ge \nu(Y) > s_g \ge \mu + \Delta_z$. If $\nu(Y) > s_g + \Delta_z$, then $\operatorname{dist}(Y, E_w) \ge \nu(Y) > s_g + \Delta_z \ge \mu + \Delta_z$ by part 1.

(3) Let $\operatorname{dist}(Y, E_w) \le \mu + \Delta_z = \operatorname{dist}(f(z), E_w)$. By the consequence of (F2),
$$\operatorname{dist}(f(z) + Y, E_w) \ge \min\big(\operatorname{dist}(f(z), E_w), \operatorname{dist}(Y, E_w)\big) = \operatorname{dist}(Y, E_w) \ge \nu(Y) > s_g.$$
Since $f(z) + Y$ lies in the class, $D_{E_w}(g) \ge \operatorname{dist}(Y, E_w) > s_g$. $\square$

The theorem contains Theorem 9.45.14, part 2. Under the hypothesis $D_{E_z}(g) > s_g + \Delta_z$ of that theorem we may choose $e$ and $b$ with $\nu(e - b) > s_g + \Delta_z$, and part 2 applies. The remark after the proof of Theorem 9.45.14 stays true for that proof. The new step is the split on $\operatorname{dist}(Y, E_w)$.

If $\Delta_z = 0$, then $\mu + \Delta_z = \mu \le s_g$, so only part 2 occurs, and $w$ is a partner. This is the case of an independent pair $(z, w)$, by Lemma 9.28.39, part 2. For $(z, w) = (t_1, t_2)$ under (Ind) it is Theorem 9.40.3, part 2, and for other independent pairs it is the gap lemma for a pair of the Setting of Section 9.43.

For the standard pair the theorem says nothing in (D-aa) or in (D-33) at $0$, because there $D_{N_1}(g) = D_{B_2}(g) = s_g$. Its use there is for other pairs (Corollary 9.54.3). In Example 9.45.16, with $(z, w) = (t_1, t'_2)$ and a loss $\Delta_{t_1} \ge p$, the theorem lowers the threshold from $s_g + \Delta_{t_1}$ to $s_g$, at the price of the alternative $D_{B'_2}(g) > s_g$. It still needs the frame $(B'_2, N_2, t_1)$, which Lemma 9.56.1 checks, with $\Delta_{t_1} = p + 1/2$.

**Corollary 9.54.2 (two frames and no standard partner).** Assume (Imm). Assume that $(B_2, N_2, t_1)$ and $(N_1, N_2, t_2)$ are frames, and that neither $t_1$ nor $t_2$ is a partner. Let $\wp(\theta) = g$ be a defect step over $N_2$. Then
$$D_{N_1}(g) > s_g \iff D_{B_2}(g) > s_g.$$
So either $D_{N_1}(g) = D_{B_2}(g) = s_g$, or both frame suprema are larger than $s_g$. Under (Ind) the second case does not occur.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean.

*Proof.* Let $D_{N_1}(g) > s_g$. Apply Theorem 9.54.1 with $(z, w) = (t_1, t_2)$. Then $E_z = N_1$, $E_w = B_2$, and the frame is $(B_2, N_2, t_1)$. Since $t_2$ is not a partner, $D_{B_2}(g) > s_g$. The converse is the same with $(z, w) = (t_2, t_1)$ and the frame $(N_1, N_2, t_2)$. Both frame suprema are at least $s_g$, by the Setting. This gives the dichotomy. Under (Ind), $D_{N_1}(g) > s_g$ would give the partner $t_2$ by Theorem 9.40.3, part 2. So the first case holds, which is also Theorem 9.40.3, part 6. $\square$

The second case, $D_{N_1}(g) > s_g$ and $D_{B_2}(g) > s_g$ with no standard partner, occurs for a generating pair that is not independent (Theorem 9.56.2 and Corollary 9.56.3, part 2). In that case Theorem 9.54.1 puts every choice of $e$, $b$ and normalization into part 3, on both sides. So $\mu + \Delta_z \ge \operatorname{dist}(Y, E_w) > s_g$ for every such choice, with $z = t_1$ and with $z = t_2$.

The main use of the theorem is for the dependent candidates of Section 9.43. In (D-aa) and in (D-33) at $0$, both alternatives of Theorem 9.54.1 fail for a pair $(W, t_2)$, and this pins the frame supremum over $E_W$.

**Corollary 9.54.3 (the dependent candidates: the frame supremum and a coset test).** Assume (D-aa), or (D-33) at $0$. Let $W$ be a t-coordinate of $N_2$ over $B_2$. The number $D_{E_W}(g)$ is read by the formula of the Setting, without a frame.

1. $D_{E_W}(g) = s_g$, and $[g]_{N_2}$ does not meet $E_W$.
2. The following are equivalent: $(E_W, N_2, t_2)$ is a frame; $(E_W, N_2, V)$ is a frame for some $V$; $t_2$ is a t-element over $E_W$. Assume that they hold and that $W$ is a partner. Then $s_g$ is attained by a t-coordinate of $N_2$ over $E_W$ in the class, $\mathcal{C}(E_W) = \operatorname{dist}(t_2, E_W) + \Gamma$, and
$$s_g - \operatorname{dist}(t_2, E_W) \in \Gamma.$$
3. In (D-aa) the condition of part 2 reads $\operatorname{dist}(t_2, E_W) - p\lambda_2 \in \Gamma$. If $(W, t_2)$ is independent, it reads $(p - 1)\lambda_2 \in \Gamma$, which is Corollary 9.43.9, part 1.
4. In (D-33) at $0$ the condition of part 2 reads $\operatorname{dist}(t_2, E_W) \in \Gamma$, and then $\operatorname{dist}(t_2, E_W) > \lambda_2$.

The same holds for a t-coordinate $W$ of $N_2$ over $N_1$, with $t_1$, $\lambda_1$ and $(W, t_1)$ in the place of $t_2$, $\lambda_2$ and $(W, t_2)$. In particular $D_{E_{W_v}}(g) = s_g$ for $W_v = t_1 - v$ and every $v \in B_2$.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean. We use two repairs of the report: the frame over $E_W$ and the t-element property of $t_2$ over $E_W$ are one condition, not two; and part 4 cites the fact $\lambda_2 \notin \Gamma$ from Part E of Section 9.43.

*Proof.* (1) Since $W$ is a t-coordinate of $N_2$ over $B_2$, Lemma 3.52.1, part 1, gives $N_2 = B_2(W)^h = h(k(x, t_2, W))$, as in the proof of Corollary 9.45.15. So $(W, t_2)$ generates $N_2$, and $(E_{t_2}, N_2, W) = (B_2, N_2, W)$ is a frame. (Imm) holds. Suppose that $D_{E_W}(g) > s_g$. Theorem 9.54.1 with $(z, w) = (W, t_2)$ shows that $t_2$ is a partner or that $D_{B_2}(g) > s_g$. Both are excluded by the Setting. So $D_{E_W}(g) \le s_g$, and the reverse inequality holds by the Setting. If the class met $E_W$, then $D_{E_W}(g)$ would be $\infty$.

(2) By (Imm), $E_W$ is henselian, contains $h(K_0)$, and has the value group $\Gamma$ and the residue field $k$, and $N_2/E_W$ is immediate. By part 1, $N_2 = h(k(x, W, t_2)) = h(E_W(t_2))$. So, by Definition 9.32.1, part 1, $(E_W, N_2, t_2)$ is a frame if and only if $t_2$ is a t-element over $E_W$. If $(E_W, N_2, V)$ is a frame for some $V$, then Lemma 9.32.2, part 3, in this frame, with $E_W = h(k(x, W))$, shows that $t_2$ is a t-coordinate of $N_2$ over $E_W$. This proves the equivalence.

Now let $W$ be a partner, and let $(E_W, N_2, t_2)$ be a frame. Proposition 9.43.8 applies. Its first alternative, that the class meets $E_W$, is excluded by part 1. So $D_{E_W}(g)$ is finite, lies in $\mathcal{C}(E_W)$, and is attained by a t-coordinate of $N_2$ over $E_W$ in the class. By part 1, $D_{E_W}(g) = s_g$. By Definition 9.43.2 and Lemma 9.40.5, $\mathcal{C}(E_W) = \operatorname{dist}(t_2, E_W) + \Gamma$. So $s_g - \operatorname{dist}(t_2, E_W) \in \Gamma$.

(3) In (D-aa), Proposition 9.40.12, parts 2 and 3, gives $s_g = p\delta_2 + p\lambda_2$ with $p\delta_2 \in \Gamma$ (Part C of Section 9.43). So $s_g - \operatorname{dist}(t_2, E_W) \in \Gamma$ if and only if $\operatorname{dist}(t_2, E_W) - p\lambda_2 \in \Gamma$. If $(W, t_2)$ is independent, the condition (H) of Definition 9.28.38, with Lemma 9.28.39, gives $\operatorname{dist}(t_2, E_W) = \operatorname{dist}(t_2, h(K_0)) = \lambda_2$, and the condition becomes $(p - 1)\lambda_2 \in \Gamma$.

(4) Here $s_g = 0$, so the condition reads $\operatorname{dist}(t_2, E_W) \in \Gamma$. By the introduction of Part E of Section 9.43 (Proposition 9.42.7, part 4), $\lambda_2 \in \frac1p\Gamma \setminus \Gamma$. Since $h(K_0) \subseteq E_W$, $\operatorname{dist}(t_2, E_W) \ge \lambda_2$, and the two numbers differ, so the inequality is strict.

Over $N_1$ the proof is the same, with $(z, w) = (W, t_1)$, the frame $(N_1, N_2, W)$, and $s_g = p\delta_1 + p\lambda_1$ in (D-aa). For the last claim, $W_v$ is a t-coordinate of $N_2$ over $B_2$ by Lemma 9.42.10, part 1. $\square$

The corollary sharpens Corollary 9.45.15 from $s_g \le D_{E_W}(g) \le s_g + \Delta_W$ to $D_{E_W}(g) = s_g$, and it extends it to (D-33) at $0$. In part 4, Proposition 9.43.15, part 1, also gives $\mathcal{C}(E_W) = \Gamma$, that is, $\operatorname{dist}(t_2, E_W) \in \Gamma$. The new content of part 4 is the strict inequality and the exclusion of the first alternative of Proposition 9.43.15, part 1. The test of part 2 is necessary for a partner, not sufficient. Item 4 of What stays open in Section 9.43 asked for a gap lemma without (H). The coset test is a consequence of Theorem 9.54.1, not the gap lemma that the item asked for. The frame over $E_W$ stays a hypothesis: Lemma 9.43.1 needs it to turn "partner" into "t-coordinate in the class".

### Part B. Translated coordinates, separated representatives and generators

The first lemma says that under (Ind) the field $B_2$ approximates an element of $N_1$ no better than $h(K_0)$ does. The proof of Proposition 9.28.45, case (c), contains the special case of an element $b(t_1)$ with $b \in h(K_0)[X]$: there $\operatorname{dist}(b(t_1), B_2) = \mu'_b = \mu_b = \operatorname{dist}(b(t_1), h(K_0))$, because the weights over the two bases are the same. The lemma closes this computation under density.

**Lemma 9.54.4 (distances across the independent pair).** Assume (Ind). For every $a \in N_1$,
$$\operatorname{dist}(a, B_2) = \operatorname{dist}(a, h(K_0)).$$
For every $a \in B_2$, $\operatorname{dist}(a, N_1) = \operatorname{dist}(a, h(K_0))$.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean. We use the repair of the report: the citation of the proof of Proposition 9.28.45, case (c), for the special case of a polynomial.

*Proof.* Let $a \in N_1$, and put $\delta_a = \operatorname{dist}(a, h(K_0))$. Since $h(K_0) \subseteq B_2$, $\operatorname{dist}(a, B_2) \ge \delta_a$. If $\delta_a = \infty$, we are done. Let $\delta_a < \infty$.

The triple $(h(K_0), N_1, t_1)$ is a frame. Indeed $h(K_0)$ is henselian with the value group $\Gamma$ and the residue field $k$, $N_1/h(K_0)$ is immediate by (Imm), $t_1$ is a t-element over $h(K_0)$ by Definition 9.28.38, and $N_1 = h(h(K_0)(t_1))$. Lemma 9.26.10, part 1, gives $P \in h(K_0)[X]$ with $\nu(a - P(t_1)) > \delta_a$. The polynomial $P$ is not constant: a constant $c \in h(K_0)$ with $\nu(a - c) > \delta_a$ contradicts the definition of $\delta_a$.

For $c \in h(K_0)$ we have $\nu(a - c) \le \delta_a < \nu(a - P(t_1))$. So $\nu(P(t_1) - c) = \nu(a - c)$ by the strict triangle inequality, and $\operatorname{dist}(P(t_1), h(K_0)) = \delta_a$. By Proposition 9.26.6 over $h(K_0)$, $\mu_P = \delta_a$, where the weights are $w_i(P) = \nu(P^{[i]}(t_1)) + i\lambda_1$.

In the frame $\mathcal{F}_1 = (B_2, N_2, t_1)$ we have $\operatorname{dist}(t_1, B_2) = \lambda_1$ (Lemma 9.28.39, part 2). The numbers $\nu(P^{[i]}(t_1))$ do not depend on the base. So the weights of $P$ over $B_2$ are the same as over $h(K_0)$, and Proposition 9.26.6 over $B_2$ shows that $P(t_1)$ is a t-element over $B_2$ with $\operatorname{dist}(P(t_1), B_2) = \delta_a$. A t-element over $B_2$ is transcendental over $B_2$, so $P(t_1) \notin B_2$. Since $N_2/B_2$ is immediate, (F1) gives $\nu(P(t_1) - b) < \delta_a$ for every $b \in B_2$. Since $\nu(a - P(t_1)) > \delta_a$, we get $\nu(a - b) = \nu(P(t_1) - b) < \delta_a$ for every $b \in B_2$. So $\operatorname{dist}(a, B_2) \le \delta_a$.

The second claim is the same with $t_2$, $B_2$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$ in the place of $t_1$, $N_1$ and $\mathcal{F}_1$. The frame is now $(h(K_0), B_2, t_2)$, since $t_2$ is a t-element over $h(K_0)$ by Lemma 9.28.39, part 1. We use $\operatorname{dist}(t_2, N_1) = \lambda_2$. $\square$

For $a = t_1$ the lemma is the condition (H). For $a = ct_1 + d$ with $c, d \in h(K_0)$ and $c \ne 0$, both sides equal $\nu(c) + \lambda_1$, as in the computation for $ct_2$ in Remark 9.43.10.

The translated coordinates $W_v = t_1 - v$ with $v \in B_2$ are the first candidates of Section 9.42. By Lemma 9.42.10, part 1, each $W_v$ is a t-coordinate of $N_2$ over $B_2$ with $\operatorname{dist}(W_v, B_2) = \lambda_1$. Their distance to $h(K_0)$ decides whether $t_2$ is an independent complement. Lemma 9.42.10, part 3, and Corollary 9.43.9, part 3, computed it for $\operatorname{dist}(v, h(K_0)) \ne \lambda_1$. The next proposition covers every $v$.

**Proposition 9.54.5 (the translates $t_1 - v$).** Assume (Ind). Let $v \in B_2$, put $W_v = t_1 - v$, and put $d = \operatorname{dist}(v, h(K_0)) \in \mathbb{R} \cup \{\infty\}$.

1. $\operatorname{dist}(W_v, h(K_0)) = \min(d, \lambda_1)$.
2. The pair $(t_2, W_v)$ is independent over $h(K_0)$ if and only if $d \ge \lambda_1$. So $t_2$ is an independent complement of $W_v$ if and only if $d \ge \lambda_1$.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean.

*Proof.* (1) Let $d < \lambda_1$. This is the second bullet of Corollary 9.43.9, part 3. Its proof uses only $\operatorname{dist}(t_1, h(K_0)) = \lambda_1$, and we repeat it. Choose $a'' \in h(K_0)$ with $\nu(t_1 - a'') > d$. For each $a \in h(K_0)$,
$$W_v - a = (t_1 - a'') - \big(v - (a'' - a)\big),$$
and $\nu(v - (a'' - a)) \le d < \nu(t_1 - a'')$. By the strict triangle inequality, $\nu(W_v - a) = \nu(v - (a'' - a))$. As $a$ runs over $h(K_0)$, so does $a'' - a$. So $\operatorname{dist}(W_v, h(K_0)) = d$.

Let $d \ge \lambda_1$, with $d = \infty$ allowed. For $a', a'' \in h(K_0)$,
$$W_v - (a'' - a') = (t_1 - a'') - (v - a'),$$
so $\nu(W_v - (a'' - a')) \ge \min(\nu(t_1 - a''), \nu(v - a'))$. Each $a'' - a'$ lies in $h(K_0)$. By (F2),
$$\operatorname{dist}(W_v, h(K_0)) \ge \sup_{a', a''}\min\big(\nu(t_1 - a''), \nu(v - a')\big) = \min(\lambda_1, d) = \lambda_1.$$
Also $\operatorname{dist}(W_v, h(K_0)) \le \operatorname{dist}(W_v, B_2) = \lambda_1$ by Lemma 9.42.10, part 1. So $\operatorname{dist}(W_v, h(K_0)) = \lambda_1 = \min(d, \lambda_1)$.

(2) We check Definition 9.28.38 for $(t_2, W_v)$. The element $t_2$ is a t-element over $h(K_0)$ by Lemma 9.28.39, part 1, and $W_v$ is a t-element over $h(h(K_0)(t_2)) = B_2$ by Lemma 9.42.10, part 1. So the pair is independent if and only if (H) holds: $\operatorname{dist}(W_v, h(K_0)) = \operatorname{dist}(W_v, B_2) = \lambda_1$. By part 1 this means $\min(d, \lambda_1) = \lambda_1$, that is, $d \ge \lambda_1$. Since $N_2 = h(B_2(W_v)) = h(k(x, t_2, W_v))$ by Lemma 9.42.10, part 1, $t_2$ is a complement of $W_v$, and Lemma 9.28.39 makes the order of the pair irrelevant. $\square$

The proof of the case $d \ge \lambda_1$ uses no strict triangle inequality. So it covers $d = \lambda_1$, and it does not meet the sign issue of Exercise 3 of Section 9.42. The proposition extends Lemma 9.42.10, part 3, and Corollary 9.43.9, part 3, to $d = \lambda_1$. A $v \in B_2$ with $\nu(t_1 - v) > \lambda_1$ would give $\operatorname{dist}(W_v, h(K_0)) \ge \nu(W_v) > \lambda_1$, against the upper bound. No such $v$ exists, since $\operatorname{dist}(t_1, B_2) = \lambda_1$ is not attained by (F1).

The other standard complement is $t_1$. It is a complement of $W_v$ only for some $v$, and the next proposition says for which.

**Proposition 9.54.6 (the translates $W_v$ with $N_2 = h(N_1(v))$).** Assume (Ind). Let $v \in B_2$, put $W_v = t_1 - v$ and $d = \operatorname{dist}(v, h(K_0))$, and assume that $N_2 = h(N_1(v))$. This holds for example when $B_2 = h(k(x, v))$, and so for every linear twist $v = ct_2 + d'$ with $c, d' \in h(K_0)$ and $c \ne 0$.

1. $t_1$ is a complement of $W_v$, and $W_v$ is a t-coordinate of $N_2$ over $N_1$ with $\operatorname{dist}(W_v, N_1) = d$. In particular $d < \infty$.
2. $\operatorname{dist}(W_v, h(K_0)) = \min(d, \lambda_1)$.
3. $t_1$ is an independent complement of $W_v$ if and only if $d \le \lambda_1$. $t_2$ is an independent complement of $W_v$ if and only if $d \ge \lambda_1$. So $W_v$ always has an independent standard complement.
4. In (D-33) at $0$, $W_v$ is not a partner.
5. In (D-aa), if $W_v$ is a partner, then $(p - 1)\lambda_1 \in \Gamma$ when $d \le \lambda_1$, and $(p - 1)\lambda_2 \in \Gamma$ when $d \ge \lambda_1$.

The statement on $t_2$ in part 3 holds for every $v \in B_2$, without the hypothesis $N_2 = h(N_1(v))$: it is Proposition 9.54.5, part 2. So the conclusion of part 4 holds for every $v \in B_2$ with $d \ge \lambda_1$, and the conclusion of part 5 for such $v$ reads $(p - 1)\lambda_2 \in \Gamma$.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean. We use the repair of the report: the statement on $t_2$ in part 3 needs no hypothesis on $v$, and $d < \infty$ under the hypothesis.

*Proof.* (1) Since $N_1 = h(k(x, t_1))$, the fields $h(k(x, t_1, W_v))$, $h(k(x, t_1, v))$ and $h(N_1(v))$ are equal. By hypothesis they equal $N_2$. So $t_1$ is a complement of $W_v$. By Lemma 9.32.2, part 3, in the frame $\mathcal{F}_2 = (N_1, N_2, t_2)$, with $N_1 = h(k(x, t_1))$, $W_v$ is a t-coordinate of $N_2$ over $N_1$. Since $t_1 \in N_1$, $\operatorname{dist}(W_v, N_1) = \operatorname{dist}(v, N_1)$, and this is $d$ by Lemma 9.54.4, since $v \in B_2$. A t-element has a finite distance (Definition 9.26.2), so $d < \infty$.

For the examples: if $B_2 = h(k(x, v))$, the henselian field $h(N_1(v))$ contains $N_1$ and $k(x, v)$, so it contains $B_2$, and hence it contains $N_2$. For a twist, $h(k(x, v))$ contains $h(K_0)$, hence $c$ and $d'$, hence $t_2 = (v - d')/c$. So $h(k(x, v)) = B_2$.

(2) This is Proposition 9.54.5, part 1.

(3) The pair $(t_1, W_v)$ has the first two properties of Definition 9.28.38: $t_1$ is a t-element over $h(K_0)$ by (Ind), and $W_v$ is a t-element over $h(h(K_0)(t_1)) = N_1$ by part 1. So it is independent if and only if (H) holds: $\operatorname{dist}(W_v, h(K_0)) = \operatorname{dist}(W_v, N_1)$. By parts 1 and 2 this reads $\min(d, \lambda_1) = d$, that is, $d \le \lambda_1$. The statement on $t_2$ is Proposition 9.54.5, part 2. Every real $d$ satisfies $d \le \lambda_1$ or $d \ge \lambda_1$.

(4) Both configurations contain (SHI), so (Ind) holds. Proposition 9.43.14, parts 1 and 2, applies with the independent complement from part 3.

(5) Corollary 9.43.9, parts 1 and 2, applies with the independent complement from part 3. $\square$

A consequence. The candidates $W_v$ of Remark 9.43.10 that no tool reaches are now only those with $d < \lambda_1$ and $h(N_1(v)) \ne N_2$. For such $v$, $t_1$ is not a complement of $W_v$, since a complement $t_1$ would give $N_2 = h(k(x, t_1, W_v)) = h(N_1(v))$. By Corollary 9.54.3 their frame suprema are $s_g$. Whether they are partners is open. The proposition extends Proposition 9.43.14, part 3, from $d > \lambda_1$ to $d \ge \lambda_1$ and to every $v$ with $N_2 = h(N_1(v))$, and it says exactly when the $t_1$ of Remark 9.43.10 is an independent complement.

Under the hypothesis of Proposition 9.54.6 the number $d$ is not arbitrary. It is the distance of the t-coordinate $W_v$ over $N_1$, so Lemma 9.40.5 in $\mathcal{F}_2$ gives $d - \lambda_2 \in \Gamma$. The next example uses this.

**Example 9.54.7 (the independent complements on numbers).** Take the numbers of Example 9.43.11: $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $p\delta_1 = 1$, $p\delta_2 = \sqrt2$ and $\lambda_k = s_g/2 - \delta_k$. Then $\lambda_1 - \lambda_2 = (\sqrt2 - 1)/2 \notin \Gamma$. Let $v \in B_2$ with $N_2 = h(N_1(v))$, and put $d = \operatorname{dist}(v, h(K_0))$. Then $d \in \lambda_2 + \Gamma$, so $d \ne \lambda_1$, and exactly one of $t_1$ and $t_2$ is an independent complement of $W_v$ (Proposition 9.54.6, part 3).

1. Let $s_g = -10$, so $\lambda_1 = -11/2$ and $\lambda_2 = -5 - \sqrt2/2$. For $d = \lambda_2 - 3$ the independent complement is $t_1$, and for $d = \lambda_2 + 3$ it is $t_2$. Neither $\lambda_1$ nor $\lambda_2$ lies in $\Gamma$. So, by Proposition 9.54.6, part 5, a step in (D-aa) with these values has no partner $W_v$ with $N_2 = h(N_1(v))$, and no partner $W_v$ with $d \ge \lambda_1$.
2. Let $s_g = -9$, so $\lambda_1 = -5 \in \Gamma$ and $\lambda_2 = -9/2 - \sqrt2/2 \notin \Gamma$. Here a $W_v$ with $N_2 = h(N_1(v))$ and $d < \lambda_1$ passes the test of part 5, and a $W_v$ with $d > \lambda_1$ fails it.

Status: an example written for this section. It checks only the arithmetic of the values in Proposition 9.54.6. It does not give a step in (D-aa). The p14 research notes printed a table for $d = -8, -11/2, -3$ at $s_g = -10$; these values of $d$ do not lie in $\lambda_2 + \Gamma$, so we use other values. Not in Lean.

We turn to separated representatives. Proposition 9.42.16 treats a step $g = D + E$ with $D \in N_1$ and $E \in B_2$ under (SHI) and with no partner at all. Its proof uses only the two standard partners. So it holds under weaker hypotheses. We write the shifts with the opposite sign: $S$ here is $-c$ there.

**Proposition 9.54.8 (separated representatives without a standard partner).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$ in which neither $t_1$ nor $t_2$ is a partner, and let $g = D + E$ with $D \in N_1$ and $E \in B_2$. For $S \in N_1 \cap B_2$ put $D_S = D - S$ and $E_S = E + S$, so that $g = D_S + E_S$.

1. For every $S$, the classes $[D_S]_{N_1}$ and $[E_S]_{B_2}$ are ramified, with a common largest value $m(S) < s_g$.
2. The number $m^* = \sup_S m(S)$ satisfies $m^* \le s_g$, and the supremum is not attained.

The proposition contains Proposition 9.42.16, because (SHI) implies (Ind), and a step with no partner at all has no standard partner.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean. We use the repair of the report: the notes did not cite Proposition 9.42.16, and the report showed that the result is a generalization of it, with shifts in $N_1 \cap B_2$ and a shorter proof of part 2.

*Proof.* (1) Fix $S$. By Lemma 9.28.1, part 3, over $N_1$, the class $[D_S]_{N_1}$ is trivial, ramified or a defect class.

- Let it be trivial. Then $D_S \in \wp(N_1)$, so $E_S \in [g]_{N_2} \cap B_2$, and $D_{B_2}(g) = \infty > s_g$. Theorem 9.40.3, part 3, makes $t_1$ a partner. This is excluded.
- Let it be a defect class. Proposition 9.28.45 with $A = D_S$ and $Y = E_S \in B_2$ is in case (a) of its list. So $t_2$ is a partner. This is excluded.

The class $[E_S]_{B_2}$ is treated in the same way. If it is trivial, then $D_S \in [g]_{N_2} \cap N_1$, so $D_{N_1}(g) = \infty > s_g$, and Theorem 9.40.3, part 2, gives the partner $t_2$. If it is a defect class, Proposition 9.28.45 for the pair $(t_2, t_1)$, which is independent by Lemma 9.28.39, with $A = E_S$ and $Y = D_S \in N_1$ in case (a), gives the partner $t_1$. So both classes are ramified, and Proposition 9.40.15, part 1, gives a common largest value $m(S) < s_g$.

(2) By part 1, $m^* \le s_g$. Fix $S$, and take $e_D \in [D_S]_{N_1}$ with $\nu(e_D) = m(S)$. The field $N_1$ is immediate over $h(K_0)$ by (Imm). So there is $c \in h(K_0)$ with $\nu(c) = m(S)$ and the same leading residue as $e_D$, that is, $\nu(e_D - c) > m(S)$. This is the step of the proof of Proposition 9.40.15, part 2, and of the monomial $q$ in Proposition 9.42.16. Put $S' = S + c$. Then $S' \in N_1 \cap B_2$, and $e_D - c \in [D_S - c]_{N_1} = [D_{S'}]_{N_1}$. By part 1 this class is ramified, so it is not trivial, and $e_D - c \ne 0$. Its largest value is $m(S')$, so $m(S') \ge \nu(e_D - c) > m(S)$. So no $S$ attains $m^*$. $\square$

The proposition applies to steps under (Ind) that are not under (SHI), and to steps that may have partners outside $\{t_1, t_2\}$. That is what is new over Proposition 9.42.16. The open question stays the one of the paragraph after Proposition 9.42.16: whether $m^* = s_g$, that is, whether a separated step without a standard partner needs an infinite peeling with $m$ strictly increasing up to $s_g$.

The last two results look at the chain of Proposition 9.6.7 and at the route through Kuhlmann's theorem. Remark 9.43.19, item 7, says that no tool produces a pair of $L_{i + 1}$ in which both generators are new. "Both generators new" depends on the pair: Remark 9.45.3, part 2, gives a pair of new generators of a field that also has a pair with the old generator $z$. The next lemma gives a form that depends only on the fields.

Let $L_i \subseteq L_{i + 1} = L_i(\theta_i)$, with $\wp(\theta_i) = g_i \in L_i$, be a step of the chain of Proposition 9.6.7. A *partner* of the step is an element $z \in L_i$ with $L_{i + 1} = h(k(y, \theta', z))$ for some $\theta'$ with $\theta' - \theta_i \in L_i$. The set $\mathrm{Gen}_y(L_{i + 1})$ is that of Definition 9.28.26, part 1. We also allow the step $N_2 \subseteq N_2(\theta)$ over $N_2$. There we read $k(x)$ in the place of $k(y)$, and $\mathrm{Gen}(N_2(\theta))$ is the set of the $w \in N_2(\theta)$ with $N_2(\theta) = h(k(x, w, w'))$ for some $w' \in N_2(\theta)$.

**Lemma 9.54.9 (generators of $L_{i + 1}$ inside $L_i$).** Let $L_i \subseteq L_{i + 1}$ be a step as above.

1. If $z \in L_i$ is a partner, then $z \in \mathrm{Gen}_y(L_{i + 1}) \cap L_i$.
2. If $\mathrm{Gen}_y(L_{i + 1}) \cap L_i = \emptyset$, then the step has no partner, and both generators of every generating pair of $L_{i + 1}$ lie outside $L_i$.
3. The set $\mathrm{Gen}_y(L_{i + 1}) \cap L_i$ can be strictly larger than the set of partners. In each of the three steps of Example 9.45.6 over $N_2$, the old generator $z$, which is $t_1$ in (a) and $t_2$ in (b) and (c), lies in $\mathrm{Gen}(N_2(\theta)) \cap N_2$ and is not a partner.

Status: a result of this project from the p14 research notes, checked by the referee report on them. Not in Lean.

*Proof.* (1) A partner gives $L_{i + 1} = h(k(y, \theta', z))$, so $z \in \mathrm{Gen}_y(L_{i + 1})$, with the element $\theta'$ as the second generator.

(2) The first claim is the contrapositive of part 1. If $L_{i + 1} = h(k(y, s_1, s_2))$, then $s_1$ and $s_2$ lie in $\mathrm{Gen}_y(L_{i + 1})$ by definition, so neither lies in $L_i$.

(3) In each of the three steps, Example 9.45.6 gives a representative in the unattained obstruction in the frame $(E_z, N_2, W)$, with $z = t_1$ in (a) and $z = t_2$ in (b) and (c). By Proposition 9.45.5, case 3, $N_2(\theta) = h(k(x, z, s))$ for the twisted generator $s$, so $z \in \mathrm{Gen}(N_2(\theta)) \cap N_2$, and $z$ is not a partner. Theorem 9.32.21, (a), (b) and (c), says the same: (Alt3) fails with the partner $z$. $\square$

So a step with no partner is of one of two kinds.

- (i) Some $z \in L_i$ generates $L_{i + 1}$ together with another element, without being a partner. Twisted pairs are of this kind. By Theorem 9.45.7 and Corollary 9.45.9 they never give the clause (t) of (LD) with the first generator $z$.
- (ii) $\mathrm{Gen}_y(L_{i + 1}) \cap L_i = \emptyset$. This is item 7 of Remark 9.43.19 in a form that does not depend on a pair.

Whether steps of kind (ii) occur, and whether (LD) can hold at such a step, is open. A proof would need a descent statement: an intermediate henselian field $N$ with $[L' : N] = p$ inside $L' = h(E(s))$ is of the form $h(E(V))$ for one element $V$. This descent is a problem of the same kind as Question 9.28.53 and Question 3.60.42.

The last remark tests a route to T5-HR for $L_s$ that avoids (LD): Kuhlmann's theorem on henselian rationality. We recall it from Section 2.6. A tame field and a separably tame field are those of Definition 2.6.1. A tame field is separably tame, since its separable algebraic extensions are algebraic extensions. A separably tame field with a nontrivial valuation has a $p$-divisible value group (the remark after Definition 2.6.1). Theorem 2.6.6, part 1, is Kuhlmann's theorem [Kuh19, Theorem 1.2]: an immediate function field of transcendence degree $1$ over a tame field is henselian rational (Definition 2.6.2).

Let $L$ be as in Definition 9.1.5, and let $L_s$ be as in Lemma 9.6.6. By Lemma 9.6.6, part 1, $L_s$ is a finite separable extension of $N_2$, so $L_s = N_2(\alpha)$ for a primitive element $\alpha$. Put $M = k(x, t_1, t_2, \alpha)$. Then $L_s = h(M)$, because $h(M)$ is henselian and contains $N_2$ and $\alpha$. The field $M$ has the transcendence degree $2$ over $K_0$. For $u \in L_s$ we put $E_u = h(k(x, u))$ inside $L_s$, and $\mathrm{Gen}_x(L_s)$ is the set of the $u \in L_s$ with $L_s = h(k(x, u, V))$ for some $V \in L_s$.

**Remark 9.54.10 (the route through Kuhlmann's theorem).**

1. (K0) No field $E$ with $K_0 \subseteq E \subseteq L_s$ is tame or separably tame.
2. (K1) Let $u \in M$ be transcendental over $K_0$. Let $E_u^{ac}$ be an algebraic closure of $E_u$ in $\tilde\Omega$, with the unique extension of $\nu$, and put $F' = E_u^{ac}(t_1, t_2, \alpha)$. Then there is $T \in F'$ with $F' \subseteq h(E_u^{ac}(T))$. In particular $L_s \subseteq h(E_u^{ac}(T))$.
3. (K2) Item 2 holds for $u = t_1^p$. But $t_1^p \notin \mathrm{Gen}_x(L_s)$: there is no $V \in L_s$ with $L_s = h(k(x, t_1^p, V))$.

Status: a remark of this project from the p14 research notes, checked by the referee report on them. Not in Lean. Items 1 and 3 are proved here. Item 2 rests on Kuhlmann's Theorem 1.2 [Kuh19], which is Theorem 2.6.6, part 1, a cited result that the handbook does not prove. We use the repairs of the report: item 1 uses that $\Gamma$ is free of finite rank, which is part of the setting, and item 2 gives $T$ in $F'$.

*Proof.* (1) By Lemma 9.6.6, $L_s \subseteq L$, and $L/N_2$ is immediate by Definition 9.1.5. By (Imm), $N_2/K_0$ is immediate. So every $E$ with $K_0 \subseteq E \subseteq L_s$ has the value group $\Gamma$. The group $\Gamma$ is free of finite rank $m \ge 1$, so it is not $p$-divisible. A tame or separably tame field with a nontrivial valuation has a $p$-divisible value group. So $E$ is neither.

(2) The field $E_u^{ac}$ is algebraically closed. So it is henselian, and it has no proper algebraic extension, so every algebraic extension of it is tame. Hence $E_u^{ac}$ is a tame field. The field $M$ has the transcendence degree $2$ over $K_0$, and $u$ is transcendental over $K_0$. So $F'$ is a function field of transcendence degree $1$ over $E_u^{ac}$. The value group of $E_u^{ac}$ is the divisible hull $\mathbb{Q}\Gamma$ of $\Gamma$, and its residue field is $k$. The field $F'$ lies in an algebraic closure of $L_s$, whose value group is $\mathbb{Q}\Gamma$ and whose residue field is $k$. So $F'/E_u^{ac}$ is immediate. By Theorem 2.6.6, part 1, there is a transcendence basis $\{T\}$ of $F'/E_u^{ac}$ with $T \in F'$ and $F' \subseteq h(E_u^{ac}(T))$. Finally $M \subseteq F'$, and $h(E_u^{ac}(T))$ is henselian, so $L_s = h(M) \subseteq h(E_u^{ac}(T))$.

(3) The element $t_1^p$ lies in $M$ and is transcendental over $K_0$, so item 2 applies. The element $t_1$ lies in $L_s$. It is not in $E_u$ for $u = t_1^p$: the field $E_u$ is separable algebraic over $k(x, t_1^p)$, and $t_1$ is purely inseparable of degree $p$ over $k(x, t_1^p)$. Suppose that $L_s = h(k(x, u, V))$ with $V \in L_s$. The field $L_s$ has the transcendence degree $2$ over $k(x)$, and $E_u$ is algebraic over $k(x, u)$. So $V$ is transcendental over $E_u$, and $L_s = h(E_u(V))$. The element $t_1$ is algebraic over $E_u(V)$. It is separable over $E_u(V)$, because a henselization is a separable algebraic extension. It is also purely inseparable over $E_u$, hence over $E_u(V)$. So $t_1 \in E_u(V)$. The field $E_u$ is relatively algebraically closed in the purely transcendental extension $E_u(V)$, and $t_1$ is algebraic over $E_u$. So $t_1 \in E_u$, a contradiction. This is the proof of Lemma 9.43.13 with $L_s$ in the place of $N_2$. $\square$

What the remark shows. Item 3 shows that the Kuhlmann step carries no information about which $u$ generate $L_s$: it succeeds for $u = t_1^p$, which does not generate. So all the content of T5-HR for $L_s$ lies in the descent from $E_u^{ac}$ back to $E_u$.

The rest of this paragraph is a heuristic, not a result. The descent from $E_u^{ac}$ to $E_u$ contains tame steps, wild ramified Artin-Schreier steps (they exist because $\Gamma \ne p\Gamma$), defect steps and purely inseparable steps. By item 1, no subfield of $L_s$ that contains $K_0$ is tame or separably tame. So a Kuhlmann step must leave $L_s$, and the descent back to $L_s$ is the open problem. It is a problem of the same kind as Question 9.28.53 and Questions 3.60.42 and 3.60.43.

### What stays open

1. The questions (Q-aa) and (Q-33), and whether steps in (D-aa) and in (D-33) at $0$ exist (Questions 9.43.12 and 9.43.17, Propositions 9.40.12 and 9.42.7).
2. The translates $W_v$ with $\operatorname{dist}(v, h(K_0)) < \lambda_1$ and $h(N_1(v)) \ne N_2$ (Proposition 9.54.6). More generally, the t-coordinates $W$ of $N_2$ over $B_2$ or over $N_1$ with a frame over $E_W$ that pass the coset test of Corollary 9.54.3, part 2.
3. Whether $t_2$ is a t-element over $E_W$ for a t-coordinate $W$ of $N_2$ over $B_2$, that is, whether $E_W$ carries a frame (Corollary 9.54.3, part 2). The same over $N_1$ with $t_1$.
4. Whether $m^* = s_g$ in Proposition 9.54.8 (the paragraph after Proposition 9.42.16).
5. Whether the doubly gapped case of Corollary 9.54.2 occurs for a generating pair that is not independent. Answered: it occurs (Corollary 9.56.3).
6. Whether steps of kind (ii), with $\mathrm{Gen}_y(L_{i + 1}) \cap L_i = \emptyset$, occur, and whether (LD) can hold at such a step (Lemma 9.54.9).
7. A descent statement of this form: if $L_s \subseteq h(E^{ac}(T))$, then $L_s = h(E(V))$ for some $V$, under a condition on $E$ that frames can check (Remark 9.54.10). We know no candidate condition.

### Exercises

1. Prove the consequence of (F2): $\operatorname{dist}(a + b, E) \ge \min(\operatorname{dist}(a, E), \operatorname{dist}(b, E))$. Show by an example in $k((t))$ with $E = k(t)$ that the inequality can be strict. *Hint:* take $b = -a$ with $a \notin E$.
2. In Lemma 9.54.4, let $a = ct_1 + d$ with $c, d \in h(K_0)$ and $c \ne 0$. Compute both sides directly. *Hint:* the map $b \mapsto cb + d$ is a bijection of $B_2$ and of $h(K_0)$; use $\operatorname{dist}(t_1, B_2) = \lambda_1$.
3. In the proof of Theorem 9.54.1, show that $\nu(Y) > s_g + \Delta_z$ puts the data into part 2. Then show that $\Delta_z = 0$ excludes part 3. *Hint:* part 1 gives $\mu \le s_g$, and $\operatorname{dist}(Y, E_w) \ge \nu(Y)$.
4. Prove the equivalence in Corollary 9.54.3, part 2, in detail. *Hint:* Definition 9.32.1, part 1, for the frame $(E_W, N_2, t_2)$, and Lemma 9.32.2, part 3, for a frame $(E_W, N_2, V)$.
5. Explain why the proof of Proposition 9.54.5 for $d \ge \lambda_1$ needs no strict triangle inequality, and compare it with Exercise 3 of Section 9.42. Why does the same argument give only $\operatorname{dist}(W_v, h(K_0)) \ge d$ when $d < \lambda_1$? *Hint:* (F2) gives only a lower bound; for $d < \lambda_1$ the upper bound needs a fixed $a''$.
6. Under the hypothesis of Proposition 9.54.6, show that $d - \lambda_2 \in \Gamma$. In Example 9.43.11, deduce that no $v \in B_2$ with $N_2 = h(N_1(v))$ has $d = \lambda_1$. *Hint:* Lemma 9.40.5 in $\mathcal{F}_2$; $2(\lambda_1 - \lambda_2) = \sqrt2 - 1$.
7. Derive Proposition 9.42.16 from Proposition 9.54.8. Write $c = -S$, and check that $[D + c]_{N_1} = [D_S]_{N_1}$ and $[E - c]_{B_2} = [E_S]_{B_2}$. *Hint:* (SHI) implies (Ind), and a step with no partner has no standard partner.
8. In Lemma 9.54.9, part 3, write down the twisted generator $s$ and the generating pair for the step (a) of Example 9.45.6. *Hint:* $s = \theta/t_2$ and $N_2(\theta) = h(k(x, t_1, s))$.
9. Show that $t_1 \notin h(k(x, t_1^p))$, and that $t_1^p$ is transcendental over $K_0$. *Hint:* a henselization is separable algebraic, and $X^p - t_1^p$ is irreducible over $k(x, t_1^p)$.
10. Show that a henselian field whose value group is $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ has an Artin-Schreier extension of ramification index $p$. *Hint:* take $c$ with $\nu(c) < 0$ and $\nu(c) \notin p\Gamma$, and compute the value of a root of $X^p - X - c$.

### What this section does not prove

1. It does not decide (D-aa) or (D-33) at $0$, and it gives no example of either.
2. It does not find a partner outside $\{t_1, t_2\}$. It excludes the translates $W_v$ with an independent standard complement in (D-33) at $0$, and in (D-aa) when the coset test fails. For the other t-coordinates over $B_2$ or $N_1$ it gives only a coset test, under a frame hypothesis.
3. It does not prove that $E_W$ carries a frame for a t-coordinate $W$ over $B_2$. So it does not decide the translates $W_v$ with $\operatorname{dist}(v, h(K_0)) < \lambda_1$ and $h(N_1(v)) \ne N_2$.
4. It does not exclude the doubly gapped case of Corollary 9.54.2 for a pair that is not independent. Corollary 9.56.3 shows that it occurs.
5. It does not prove $m^* = s_g$ in Proposition 9.54.8, and it does not show that separated steps without a standard partner fail to exist.
6. It does not prove T5-HR for $L_s$ through Kuhlmann's theorem. Remark 9.54.10 shows that this route stops at a descent problem.

### The next step

The proved part is this. The gap lemma holds at the threshold $s_g$ for every generating pair with a frame, at the price of a gap over the other base (Theorem 9.54.1). In (D-aa) and in (D-33) at $0$, every t-coordinate over a standard base has the frame supremum $s_g$ over its own base (Corollary 9.54.3). The translates $W_v$ with $\operatorname{dist}(v, h(K_0)) \ge \lambda_1$, or with $N_2 = h(N_1(v))$, have an independent standard complement (Propositions 9.54.5 and 9.54.6). So in (D-33) at $0$ they are not partners, and in (D-aa) they must pass a coset test.

So the remaining candidates over the standard bases are the translates with $\operatorname{dist}(v, h(K_0)) < \lambda_1$ and $h(N_1(v)) \ne N_2$, and the other t-coordinates that are dependent with both standard complements. For each of them the first task is to decide whether $t_2$, or $t_1$, is a t-element over $E_W$. If it is, Corollary 9.54.3 gives a test on numbers. If it is not, Lemma 9.43.1 is not available, and a new tool is needed.

The rest of this paragraph states expectations, not results. We expect that the t-element question over $E_W$ needs a comparison of the approximation types of $t_2$ over $h(K_0)$ and over $E_W$, in the style of Lemma 9.54.4. Lemma 9.54.4 works because $\mathcal{F}_1$ and $(h(K_0), N_1, t_1)$ have the same weights. For a dependent $W$ the weights over $E_W$ shift, as in Theorem 9.45.14, and we see no way to control the shift with the present tools.

### Status

- Theorem 9.54.1, Corollaries 9.54.2 and 9.54.3, Lemma 9.54.4, Propositions 9.54.5, 9.54.6 and 9.54.8, Lemma 9.54.9 and Remark 9.54.10 come from the p14 research notes. A referee report checked the notes. It found every proved result of the notes correct. It found two summary claims wrong as stated, one missing attribution to Proposition 9.42.16, two heuristic sentences inaccurate, and one citation slip. Example 9.54.7 was written for this section. The notes and the report ran checks of the arithmetic by computer. No proof rests on these checks.
- The section uses every repair of the report that concerns its content: the summary of the conditions on a step without a partner, in the corrected form ("not a partner", which follows when the coset test fails and is open when it passes), in What stays open; the statement on $t_2$ without a hypothesis on $v$, and $d < \infty$, in Proposition 9.54.6; the form of Theorem 9.54.1 with the split on $\operatorname{dist}(Y, E_w)$, which contains Theorem 9.45.14, part 2; the merged frame question and the reading of $D_{E_W}$ without a frame in Corollary 9.54.3; the citation of $\lambda_2 \notin \Gamma$ from Part E of Section 9.43, and the overlap with Proposition 9.43.15, in Corollary 9.54.3, part 4; Proposition 9.54.8 as a generalization of Proposition 9.42.16, with shifts in $N_1 \cap B_2$ and without Lemma 9.54.4 in part 2; the remark that the coset test is a consequence of Theorem 9.54.1 and not the gap lemma that item 4 of What stays open in Section 9.43 asked for; the citation of the proof of Proposition 9.28.45, case (c), in Lemma 9.54.4; $T \in F'$ and the status of Kuhlmann's theorem in Remark 9.54.10; the corrected heuristic after Remark 9.54.10; and "answered in part" for item 3 of What stays open in Section 9.45.
- The report proposed the numbers 9.45.17 to 9.45.19 for the results of Part A and a new Section 9.47 for Part B. Those numbers are not available, so all the results are in this section.
- Left out: the two summary bullets of the notes on a step without a partner, as written, which state a sufficient condition as a necessary one; the two heuristic bullets of the notes on the Kuhlmann route, as written, which omit the wild ramified steps and claim more than K0 gives; the heuristic Hahn picture after Proposition 9.54.8, which repeats the paragraph after Proposition 9.42.16; the claim of the notes that Proposition 9.54.8 is new; the sentence of the notes on Abhyankar's inequality in Remark 9.54.10, which is not needed; the draft claim on the number $s_A$, which the notes dropped themselves; the table of the notes for Example 9.54.7, whose values of $d$ lie outside $\lambda_2 + \Gamma$; and the comments of the notes on the proof tree of T5.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has three ideas. The first is a better case split in the gap lemma: the proof of Theorem 9.45.14 needs a bound on $\operatorname{dist}(Y, E_w)$, not on $\nu(Y)$, and when that bound fails the sup-min identity turns the same element into a large frame supremum over the other base. The second is that under (Ind) the two first level fields see each other only through $h(K_0)$: the weights of a polynomial in $t_1$ over $h(K_0)$ and over $B_2$ are the same, and density does the rest. This decides the translated coordinates at the value $\lambda_1$ and says when they have an independent standard complement. The third is a negative observation on Kuhlmann's theorem: it applies over an algebraic closure, but it cannot tell a generator from a non-generator, so the descent is the whole problem.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and the Hahn embedding over a monomial base, through Proposition 4.5.12 in the normalization of Theorem 9.54.1.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Lemma 9.26.10, Lemma 9.28.39 and Lemma 9.32.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base, through Lemma 9.28.1, in Theorem 9.54.1 and Proposition 9.54.8.
- [Kuh19] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), 927-958, arXiv 1701.05508. Used: Theorem 1.2, through Theorem 2.6.6, part 1, in Remark 9.54.10, item 2, as a cited result; and the facts on tame and separably tame fields recalled after Definition 2.6.1, in Remark 9.54.10, item 1.
