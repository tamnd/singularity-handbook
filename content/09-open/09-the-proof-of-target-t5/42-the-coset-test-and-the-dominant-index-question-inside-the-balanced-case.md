---
title: "The coset test and the dominant index question inside the balanced case"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The coset test and the dominant index question inside the balanced case

Section 9.40 showed that a defect step $\wp(\theta) = g$ over $N_2$ can fail (Alt3) with both standard partners $t_1$ and $t_2$ only in the balanced case (Bal). There the class supremum $s_g$ equals both frame suprema $D_{N_1}(g)$ and $D_{B_2}(g)$. This section looks inside (Bal). We ask what (Bal) means for the widened question, that is, for the form (b) of Theorem 9.28.27 with some partner $z \in N_2$.

The main new tool is short. Let $(B, L, W)$ be a frame, and let a class $[g]_L$ with a finite frame supremum $D$ contain a t-coordinate $W'$ of $L$ over $B$. Then $W'$ attains $D$, and $D$ lies in the coset $\lambda + \Gamma$ (Proposition 9.42.1). We call this the coset test. In (Bal) it says that a standard partner needs two things: an attained frame supremum, and the value $s_g$ in a fixed coset of $\Gamma$ (Corollary 9.42.2). These are conditions on numbers, so they are easy to check.

The coset test settles one item of the list of Section 9.40. In the region (A4) of Theorem 9.38.18 with $\chi = 0$, the class contains no t-coordinate of the distance $0$, in every degree (Theorem 9.42.4). At the level of a step this cell matters only at $s_g = 0$ (Proposition 9.42.6).

Then we treat the two configurations that Corollary 9.40.14 leaves at degree at most $p$. Both are now known to defeat both standard partners. In (D-33) at $s_g = 0$ this is new (Proposition 9.42.7). In (D-aa) it was known (Proposition 9.40.12), and we show that it is a property of the class: it holds in every frame with a representative of the form $a_0 + a_1W + uW^p$ (Proposition 9.42.8). In each frame of a translated coordinate $t_1 - v$ with an independent pair, the representative is in case $(\beta)$, or $t_1 - v$ is a partner outside $\{t_1, t_2\}$ (Proposition 9.42.9 and Lemma 9.42.10). So the widened question in these two configurations can hold only through a partner outside $\{t_1, t_2\}$.

The last two parts treat the open cells inside (Bal) and the Lean statement of the generator step. A partner inside (Bal) needs a polynomial maximizer (Proposition 9.42.17). Under the hypotheses of the Lean statement, the independence of $(t_1, t_2)$ is exactly the condition (H) (Proposition 9.42.23), and the gap lemma holds for each independent generating pair of $N_2$ (Proposition 9.42.24).

The section has seven parts. Part A proves the coset test. Part B treats the region (A4) with $\chi = 0$. Part C treats (D-33) at the value $0$. Part D treats (D-aa). Part E reads the open cells inside (Bal). Part F compares the results with the Lean statement. Part G says what all this means for the widened question.

The section does not decide (Bal). It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Section 9.40. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$, the weights $w_i$, the numbers $\mu_P$, the sets $M(P)$, the frame suprema $D_B(g)$, maximizers and polynomial maximizers are as in Definition 9.32.1. The numbers $\vartheta$, $\delta$, $\chi$, $\xi$ and $\rho$, the polynomials $F_b$ and the condition $(A_L)$ are those of Definitions 9.35.1 and 9.36.8. The conclusions (T), (Mb) and (Dom) are those of Definition 9.38.17, and the tables (I) to (V) and the regions (A1) to (A4) are those of Theorem 9.38.18.

The standing hypotheses are those of Section 9.40.

- (Ind) The pair $(t_1, t_2)$ is independent over $h(K_0)$ (Definition 9.28.38), and $N_2/K_0$ is immediate.
- (SHI) Setting H holds, and $(t_1, t_2)$ is independent over $h(K_0)$. This implies (Ind).

Under (Ind) the standard frames are $\mathcal{F}_1 = (B_2, N_2, t_1)$ with $\lambda_1 = \operatorname{dist}(t_1, B_2)$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$ with $\lambda_2 = \operatorname{dist}(t_2, N_1)$. For a defect step $\wp(\theta) = g$ over $N_2$, $s_g$ is the supremum of the values of $[g]_{N_2}$. It is at most $0$, and it is not attained.

Partners. For $z \in \{t_1, t_2\}$, (Alt3) *with the partner* $z$ and the field $B_z$ are as in Definition 9.32.1, part 4. So $B_{t_1} = N_1$ and $B_{t_2} = B_2$. By Lemma 9.32.2, part 4, (Alt3) holds with the partner $z$ if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_z$. A *partner in the sense of Theorem 9.28.27* is any $z \in N_2$ with $N_2(\theta) = h(k(x, \theta', z))$ for some $\theta' \in \theta + N_2$.

A warning on names. In a standard frame $(B, N_2, W)$ we often speak of *the partner $z$ with $B_z = B$*. In $\mathcal{F}_1$ this is $t_2$, and in $\mathcal{F}_2$ it is $t_1$. By Lemma 9.32.2, part 4, it means a t-coordinate of $N_2$ over the base $B$ of the frame in the class. Proposition 9.38.5, Proposition 9.40.18 and Proposition 9.42.9 below speak of *the partner $W$*, the coordinate of the frame. It means a t-coordinate of $N_2$ over $h(k(x, W))$, which is not the base of the frame.

### Part A. The coset test

We start in an arbitrary frame. The next result says that a t-coordinate in a class is always a maximizer, as soon as the frame supremum is finite.

**Proposition 9.42.1 (t-coordinates in a class with a finite frame supremum).** Let $(B, L, W)$ be a frame with $\lambda = \operatorname{dist}(W, B)$, let $g \in L$, and let $D = D_B(g) < \infty$. Assume that $[g]_L$ contains a t-coordinate $W'$ of $L$ over $B$, and put $\mu' = \operatorname{dist}(W', B)$. Then:

1. $\mu' = D \le 0$;
2. $D$ is attained, by $W'$;
3. $D - \lambda \in \Gamma$.

Status: a result of this project from the research notes p11, checked by the referee report on them.

Lean: the case $\mu' < 0$ of parts 1 and 2 is in Lean through `Singularity.T5FrameSuprema.isLUB_frameSup_of_isFrame` (tamnd/singularity-lean#994), the first claim of Proposition 9.32.3, part 3. The cases $\mu' \ge 0$ need Proposition 9.32.3, parts 1 and 2, and part 3 needs Lemma 9.40.5. These are not in Lean.

*Proof.* The number $\mu'$ is finite, since $W'$ is a t-element. Since $W' \in [g]_L$, we have $D \ge \operatorname{dist}(W', B) = \mu'$. There are three cases.

- If $\mu' > 0$, then $D > 0$, and Proposition 9.32.3, part 2, gives $D = \infty$. This contradicts $D < \infty$.
- If $\mu' < 0$, then Proposition 9.32.3, part 3, gives $D = \mu'$, and $W'$ is a maximizer.
- If $\mu' = 0$, then $D \ge 0$. Proposition 9.32.3, part 2, excludes $D > 0$, because $D$ is finite. So $D = 0 = \mu'$.

In every case $D = \mu' = \operatorname{dist}(W', B)$, so $W'$ attains $D$. Lemma 9.40.5 gives $\mu' - \lambda \in \Gamma$. $\square$

The case $\mu' = 0$ is not covered by Proposition 9.32.3, part 3, alone, which needs $\mu' < 0$. The proposition shows that the value $D = 0$ behaves like a negative value. A class with $D = 0$ that contains a t-coordinate contains one of the distance $0$, and then $\lambda \in \Gamma$.

The hypothesis $D < \infty$ is needed. In case (i) of Theorem 9.35.4 with $\xi > 0$, the class contains a t-coordinate of the positive distance $\xi$, and it also meets $B$, so $D = \infty$ (Exercise 1).

**Corollary 9.42.2 (the coset test in the balanced case).** Assume (Ind), and let $\wp(\theta) = g$ be a defect step over $N_2$ that satisfies (Bal).

1. If (Alt3) holds with the partner $t_2$, then $D_{B_2}(g) = s_g$ is attained by a t-coordinate of $N_2$ over $B_2$, and $s_g - \lambda_1 \in \Gamma$.
2. If (Alt3) holds with the partner $t_1$, then $D_{N_1}(g) = s_g$ is attained by a t-coordinate of $N_2$ over $N_1$, and $s_g - \lambda_2 \in \Gamma$.
3. So if $s_g$ lies neither in $\lambda_1 + \Gamma$ nor in $\lambda_2 + \Gamma$, or if neither frame supremum is attained, then the step has no standard partner.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* In (Bal), $D_{B_2}(g) = s_g \le 0$, so it is finite. By Lemma 9.32.2, part 4, the partner $t_2$ gives a t-coordinate of $N_2$ over $B_2$ in the class. Proposition 9.42.1 in the frame $\mathcal{F}_1$ gives part 1. Part 2 is the same in the frame $\mathcal{F}_2$. Part 3 follows from parts 1 and 2. $\square$

The corollary uses only Proposition 9.32.3, Lemma 9.32.2, part 4, and Lemma 9.40.5. None of them needs Setting H.

A first check on known data. Take the data of Theorem 9.28.23 with $g = t_1 + \kappa_0t_2^p$. By Remark 9.40.4, part 1, $D_{B_2}(g) = -p$, and $g$ itself is a t-coordinate of $N_2$ over $B_2$. Here $\lambda_1 = \operatorname{dist}(t_1, B_2) = -p$ (Remark 9.40.4, part 1). So $D_{B_2}(g) - \lambda_1 = 0 \in \Gamma$, as Proposition 9.42.1 requires. This step is not balanced, so Corollary 9.42.2 does not apply to it.

The gap lemma turns a strict gap $s_g < D_{N_1}(g)$ into a partner. We record exactly where its proof uses the strict inequality.

**Remark 9.42.3 (where the gap lemma uses a strict inequality).** The proof of Theorem 9.40.3, part 2, writes an element of the class as $A + Y$ with $A \in N_1$ and $\nu(Y) > s_g$. It uses $\nu(Y) > s_g$ to make the map $a \mapsto a + Y$ keep values (Step 1 of that proof). If only $\nu(Y) = s_g$ is known, this step is not available.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repair of the report: the remark keeps only this description of the proof. It makes no claim on whether part 2 of the gap lemma extends to $\nu(Y) = s_g$.

This statement is not in Lean.

### Part B. The region (A4) with $\chi = 0$

Section 9.40 asked whether a class in the region (A4) with $\chi = 0$ can contain a t-coordinate of the distance $0$. The coset test answers no, in every degree. The reason is a clash of cosets: in this region $\lambda$ is not in $\Gamma$, while a t-coordinate of the distance $0$ forces $\lambda \in \Gamma$.

**Theorem 9.42.4 ((A4) with $\chi = 0$ in every degree).** Let $(B, L, W)$ be a frame, and let $F \in B[X]$ be nonconstant with the numbers of Definition 9.36.8. Assume that $\delta$ is finite and attained at $b_0 \in B$, and that $F$ is in the region (A4) of Theorem 9.38.18 with $\chi = 0$. Then:

1. $\delta \notin \Gamma$, $p\delta \in \Gamma \setminus p\Gamma$, and $\lambda = -\delta \in \frac1p\Gamma \setminus \Gamma$.
2. The class $[F(W)]_L$ contains no t-coordinate of $L$ over $B$ whose distance lies in $\Gamma$. In particular it contains none of the distance $0$.
3. $D_B(F(W)) \in \{0, \infty\}$. If $D_B(F(W)) = 0$, it is attained by $F_{b_0}(W)$ (Remark 9.68.7), and the class contains no t-coordinate of $L$ over $B$. If $D_B(F(W)) = \infty$, then (Mb) holds.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Put $U = F^{[p]}(W) \in L$ and $\vartheta = U^{1/p}$. Then $\vartheta$ is algebraic over $L$ and $\vartheta^p \in L$, and $\delta = \operatorname{dist}(\vartheta, B)$ is finite and attained at $b_0$. Lemma 9.40.1, part 1, gives $\delta \notin \Gamma$ and $p\delta \in \Gamma \setminus p\Gamma$. Here $p\delta = \nu(U - b_0^p)$, since $(\vartheta - b_0)^p = U - b_0^p$. Then $\chi = p(\delta + \lambda) = 0$ gives $\lambda = -\delta$. So $p\lambda \in \Gamma$ and $\lambda \notin \Gamma$.

(2) By Lemma 9.40.5, the distance of a t-coordinate of $L$ over $B$ lies in $\lambda + \Gamma$. By part 1, $\lambda \notin \Gamma$, so this coset does not meet $\Gamma$.

(3) By Theorem 9.38.18, table (V), the region (A4) has $D_B(F(W)) \ge \chi = 0$, in every degree. Proposition 9.32.3, part 2, then gives $D_B(F(W)) \in \{0, \infty\}$. Let $D_B(F(W)) = 0$. A t-coordinate in the class would have the distance $0$ by Proposition 9.42.1, and $0 \in \Gamma$. Part 2 excludes this. If $D_B(F(W)) = \infty$, the class meets $B$ by Proposition 9.32.3, part 2, and this is (Mb). $\square$

For $F = a_0 + a_1X + uX^p$, the region (A4) with $\chi = 0$ is case (iii) of Theorem 9.35.4, and part 1 is Lemma 9.35.5, part 1. Theorem 9.42.4 settles item 5 of the list What stays open of Section 9.40.

The same argument gives a necessary condition in a neighbouring cell, where $\delta$ is not attained.

**Remark 9.42.5 (the last region of the table (III)).** Let $F$ be in the last region of the table (III) of Theorem 9.38.18. So $\delta$ is finite and not attained, $\chi = 0$, $\xi \ge 0$, $\rho = 0$, and $D_B(F(W)) \in \{0, \infty\}$. Let $D_B(F(W)) = 0$. If the class contains a t-coordinate of $L$ over $B$, then $\lambda \in \Gamma$, or equivalently $\delta \in \Gamma$.

Status: a result of this project from the research notes p11, checked by the referee report on them. The necessary condition is proved. Whether it is sufficient is open.

This statement is not in Lean.

*Proof.* By Proposition 9.42.1 a t-coordinate in the class has the distance $D = 0$, and $0 - \lambda \in \Gamma$. So $\lambda \in \Gamma$. Since $\chi = p(\delta + \lambda) = 0$, we have $\delta = -\lambda$, so $\lambda \in \Gamma$ if and only if $\delta \in \Gamma$. $\square$

Theorem 9.52.4 and Corollary 9.52.5 show that the condition is also sufficient when $D_B(F(W)) = 0$ is attained. Whether it is attained is Question 9.52.23.

Now we read Theorem 9.42.4 at the level of a step.

**Proposition 9.42.6 ((A4) with $\chi = 0$ in a step).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$ with a polynomial representative $F(t_1)$, $F \in B_2[X]$, such that $F$ is in the region (A4) of Theorem 9.38.18 in the frame $\mathcal{F}_1$, with $\delta_1$ attained and $\chi_1 = 0$.

1. If $D_{B_2}(g) = \infty$, then (Alt3) holds with the partner $t_1$.
2. If $D_{B_2}(g) = 0$, then (Alt3) fails with the partner $t_2$, and $D_{N_1}(g) = s_g$. If moreover $s_g < 0$, then (Alt3) holds with the partner $t_1$.
3. So the cell matters only when $s_g = D_{N_1}(g) = D_{B_2}(g) = 0$. There the partner $t_2$ is impossible. The partner $t_1$ needs a t-coordinate of $N_2$ over $N_1$ of the distance $0$ in the class, and hence $\lambda_2 \in \Gamma$.

The same holds with $t_1$ and $t_2$ exchanged.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) We have $s_g \le 0 < D_{B_2}(g)$, and Theorem 9.40.3, part 3, gives the partner $t_1$.

(2) By Theorem 9.42.4, part 3, the class contains no t-coordinate of $N_2$ over $B_2$. So the partner $t_2$ fails, by Lemma 9.32.2, part 4. Then Theorem 9.40.3, part 2, gives $D_{N_1}(g) \le s_g$, and part 1 of that theorem gives equality. If $s_g < 0 = D_{B_2}(g)$, Theorem 9.40.3, part 3, gives the partner $t_1$.

(3) By parts 1 and 2, the cell matters only when $D_{B_2}(g) = 0$ and $s_g = 0$, and then $D_{N_1}(g) = s_g = 0$. A partner $t_1$ means a t-coordinate of $N_2$ over $N_1$ in the class (Lemma 9.32.2, part 4). By Proposition 9.42.1 in $\mathcal{F}_2$ with $D_{N_1}(g) = 0$, it has the distance $0$, and $0 - \lambda_2 \in \Gamma$. $\square$

So at the level of a step the cell (A4) with $\chi = 0$ leads only to (Bal) at the value $0$, in every degree. This is the same open point as the configuration (D-33) at $s_g = 0$, which we treat next.

### Part C. The configuration (D-33) at the value $0$

By Proposition 9.40.13, every step in (D-33) has $s_g = 0$. Both frame suprema lie in $\{0, \infty\}$, and an infinite one gives a standard partner. What is left is $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$.

**Proposition 9.42.7 ((D-33) at $s_g = 0$).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and whose class contains an element $G$ of the nine term family in (D-33). Assume that $D_{B_2}(g) = D_{N_1}(g) = 0$, so that $s_g = 0$ (Proposition 9.40.13).

1. $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B_2$ and none over $N_1$. So (Alt3) fails with both standard partners.
2. Both frame suprema are attained. In $\mathcal{F}_k$, write the representative as $a_0 + a_1t_k + ut_k^p$. Then the class contains $a_0 + (c_kt_k)^p$ with $c_k = \vartheta_k + a_1$ and $\nu(c_k) = \delta_k = -\lambda_k$, and this element attains the frame supremum $0$.
3. Both standard frames are in case $(\beta)$. In $\mathcal{F}_k$ the class $[a_0]_B$ is ramified with the largest value $r_k = p(\delta_k + \nu(t_k)) < 0$.
4. Let $W$ be any t-coordinate of $N_2$ over $B_2$. Every representative $a'_0 + a'_1W + u'W^p$ of the class with $a'_0, a'_1, u' \in B_2$ is in case (iii) of Theorem 9.35.4 in the frame $(B_2, N_2, W)$. So $\lambda_W = \operatorname{dist}(W, B_2)$ lies in $\frac1p\Gamma \setminus \Gamma$. The same holds over $N_1$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repairs of the report: the statement names the hypothesis that the class meets $V_1$ and $V_2$, and part 4 cites Theorem 9.32.19, part 2, for an unattained obstruction.

This statement is not in Lean.

*Proof.* As in Section 9.40 we may replace $g$ by $G$.

(1) In $\mathcal{F}_1$ the representative is in case (iii) of Theorem 9.35.4. This is the region (A4) with $\chi_1 = 0$ at degree $p$, with $\delta_1$ attained. Since $D_{B_2}(g) = 0$, Theorem 9.42.4, part 3, gives no t-coordinate of $N_2$ over $B_2$ in the class. In the same way there is none over $N_1$. Lemma 9.32.2, part 4, shows that both partners fail.

(2) In case (iii), $\delta_k$ is attained at $-a_1$. Take $b = -a_1$ in Definition 9.35.1. Then $F_{-a_1} = a_0 + (u + a_1^p)X^p$, also for $p = 2$. Put $c_k = \vartheta_k + a_1$, so $c_k^p = u + a_1^p$ and $\nu(c_k) = \delta_k$. The element $F_{-a_1}(t_k) = a_0 + (c_kt_k)^p$ lies in the class. The Hasse derivatives of $X^p$ of the orders $1$ to $p - 1$ vanish, so $M(F_{-a_1}) = \{p\}$ and $\mu_{F_{-a_1}} = p(\delta_k + \lambda_k) = \chi_k = 0$. By Proposition 9.26.6, the distance of $F_{-a_1}(t_k)$ to the base is $0$, which is the frame supremum.

(3) By part 1, both standard partners fail. Corollary 9.40.14, part 1, puts $G$ in $(D\beta\beta)$, so both frames are in case $(\beta)$ of Proposition 9.38.3, part 3. By Lemma 9.35.5, part 2, $r_k < 0$.

(4) Place the representative in Theorem 9.35.4 in the frame $(B_2, N_2, W)$.

- In case (0) and in case (i), the class may contain a t-coordinate of $N_2$ over $B_2$. Part 1 excludes this.
- In case (0) and in case (ii), the class may meet $B_2$. Then $D_{B_2}(g) = \infty$ by Proposition 9.32.3, part 2, against $D_{B_2}(g) = 0$.
- An attained obstruction in case (iv) gives $D_{B_2}(g) = \chi' < 0$ by Theorem 9.40.8, part 1, against $D_{B_2}(g) = 0$.
- An unattained obstruction in case (iv) gives $D_{B_2}(g) = \chi' < 0$ by Theorem 9.32.19, part 2. Corollary 9.36.14 gives the same at degree $p$. This is against $D_{B_2}(g) = 0$.

So the representative is in case (iii), and Lemma 9.35.5, part 1, gives $\lambda_W \in \frac1p\Gamma \setminus \Gamma$. The case of $N_1$ is the same. $\square$

So (D-33) at the value $0$ is a configuration where both standard partners fail, as (D-aa) is. Part 4 makes this a property of the class: no frame over $B_2$ or over $N_1$ with a representative of the form $a_0 + a_1W + uW^p$ escapes case (iii).

### Part D. The configuration (D-aa)

Proposition 9.40.12 shows that a step in (D-aa) is balanced with $s_g = \chi_1 = \chi_2 < 0$, and that both standard partners fail. We now show that (D-aa) is a property of the class, as (D-33) at $0$ is.

**Proposition 9.42.8 ((D-aa) is a property of the class).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and whose class contains an element $G$ of the nine term family in (D-aa). So $s_g = \chi_1 = \chi_2 < 0$ (Proposition 9.40.12). Let $W$ be any t-coordinate of $N_2$ over $B_2$, and let $g' = a_0 + a_1W + uW^p$, with $a_0, a_1, u \in B_2$, lie in $[g]_{N_2}$. Then in the frame $(B_2, N_2, W)$:

1. $g'$ is an attained obstruction, with $\chi(g') = s_g$;
2. (Sm) fails.

The same holds over $N_1$, for every t-coordinate $W$ of $N_2$ over $N_1$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repairs of the report: the statement names the hypothesis that the class meets $V_1$ and $V_2$, it speaks of representatives of the form $a_0 + a_1W + uW^p$ (coefficients in the base, no middle indices) and not of all representatives of degree at most $p$, and the proof cites Theorem 9.32.19, part 2, for an unattained obstruction.

This statement is not in Lean.

*Proof.* The triple $(B_2, N_2, W)$ is a frame, because $N_2 = h(B_2(W))$ and $N_2/B_2$ is immediate. By Proposition 9.40.12, part 1, and Lemma 9.32.2, part 4, the class contains no t-coordinate of $N_2$ over $B_2$. This property does not depend on the frame. Also $D_{B_2}(g) = \chi_1 = s_g < 0$ is attained (Proposition 9.40.12, part 2), and $D_{B_2}(g)$ depends only on $B_2$ and the class. Place $g'$ in Theorem 9.35.4.

- Case (0): the class contains a t-coordinate, or it meets $B_2$. The first is excluded. The second gives $D_{B_2}(g) = \infty$ by Proposition 9.32.3, part 2, which is also excluded.
- Case (i): a t-coordinate, excluded.
- Case (ii): the class meets $B_2$, excluded.
- Case (iii): $D_{B_2}(g) \ge 0$, against $D_{B_2}(g) < 0$.
- Case (iv) with $\delta$ not attained: by Theorem 9.32.19, part 2, $D_{B_2}(g) = \chi(g')$ is not attained. Corollary 9.36.14 gives the same. This is against Proposition 9.40.12, part 2.

So $g'$ is an attained obstruction. Theorem 9.40.8, part 1, gives $D_{B_2}(g) = \chi(g')$, so $\chi(g') = s_g$. Since $\wp(\theta) = g$ is a defect step, Lemma 9.35.6 shows that (Sm) fails. The case of $N_1$ is the same. $\square$

By Proposition 9.38.3, part 3, read for the coordinate $W$, the representative is then in case $(\alpha)$ or in case $(\beta)$. Case $(\alpha)$ gives a partner, as in Proposition 9.38.5. For a general $W$ this partner is $W$ itself, and it lies outside $\{t_1, t_2\}$ when $h(k(x, W))$ is a third field. Corollary 9.43.5, part 1, shows that case $(\alpha)$ does not occur here: every such representative is in case $(\beta)$.

**Proposition 9.42.9 (case $(\beta)$ in an independent frame, or a partner outside $\{t_1, t_2\}$).** Assume the hypotheses of Proposition 9.42.8. Let $W$ be a t-coordinate of $N_2$ over $B_2$ such that the pair $(t_2, W)$ is independent over $h(K_0)$. Then the representative $g'$ of Proposition 9.42.8 in the frame $(B_2, N_2, W)$ is in case $(\beta)$ of Proposition 9.38.3, or $N_2(\theta) = h(k(x, W, \theta'))$ for some $\theta' \in \theta + N_2$. In the second case $z = W$ is a partner in the sense of Theorem 9.28.27. Also $N_2 = h(k(x, t_2, W))$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repairs of the report: the hypothesis on $V_1$ and $V_2$, and the passage from a t-coordinate over $h(k(x, W))$ to a partner through Theorem 9.28.27, (a) $\Rightarrow$ (b), with the three inputs of Proposition 9.28.45 named in the proof.

This statement is not in Lean.

*Proof.* By Proposition 9.42.8 the representative is an attained obstruction, and (Sm) fails. Propositions 9.38.3 and 9.38.5 are stated for the standard frames. Their proofs use only the base $B_2$, through Proposition 9.38.2, the fact (Imm), $\nu(W) \in \Gamma$, and, for Proposition 9.38.5, Proposition 9.28.45 for the pair $(t_2, W)$. This is the reading used in the proof of Proposition 9.40.12, part 4. So Proposition 9.38.3, part 3, holds for $W$, and the representative is in case $(\alpha)$ or $(\beta)$.

Let it be in case $(\alpha)$. We follow the proof of Proposition 9.38.5 with the pair $(t_2, W)$ in the place of $(t_2, t_1)$, and we check its three inputs.

- The pair $(t_2, W)$ is independent over $h(K_0)$, by hypothesis. By Lemma 9.28.39, $(h(k(x, W)), N_2, t_2)$ is a frame.
- $\operatorname{dist}(t_2, h(K_0)) = \lambda_2 < \infty$, by Lemma 9.28.39, part 1, under (Ind). This gives the normalization of the defect class $[a_0]_{B_2}$, with a number $\mu_A$.
- The condition (R') holds. Let $s_A$ be the supremum of $[a_0]_{B_2}$. In case $(\alpha)$, $s_A \le r$, and $\mu_A \le s_A$ (Lemma 9.28.42, part 3). Write $R = a_1W + uW^p$, as in Proposition 9.38.3, with $\nu(R) = r$. The extension $N_2/h(k(x, W))$ is immediate, If $R \notin h(k(x, W))$, Lemma 9.38.1, part 1, gives $\operatorname{dist}(R, h(k(x, W))) > \nu(R) = r \ge s_A \ge \mu_A$, and $e = R$ satisfies (R'). If $R \in h(k(x, W))$, then (R') holds by its case (a).

Proposition 9.28.45 with Proposition 9.28.44, parts 1 and 2, applied to the pair $(t_2, W)$, gives a t-coordinate of $N_2$ over $h(k(x, W))$ in the class. By Lemma 9.32.2, part 3, in the frame $(h(k(x, W)), N_2, t_2)$, this element $e$ satisfies $N_2 = h(k(x, W, e))$, so the class meets $\mathrm{Gen}(N_2)$. Theorem 9.28.27, (a) $\Rightarrow$ (b), gives $\theta' \in \theta + N_2$ with $N_2(\theta) = h(k(x, W, \theta'))$. This implication holds without Setting H (Theorem 9.40.3, What the proof uses). So $z = W$ is a partner in the sense of Theorem 9.28.27.

Finally, $N_2 = h(B_2(W)) = h(k(x, t_2, W))$. $\square$

Which coordinates $W$ qualify? The simplest ones are the translates of $t_1$ by elements of $B_2$.

**Lemma 9.42.10 (the translated coordinates $t_1 - v$).** Assume (Ind). Let $v \in B_2$ and $W_v = t_1 - v$.

1. $W_v$ is a t-coordinate of $N_2$ over $B_2$ with $\operatorname{dist}(W_v, B_2) = \lambda_1$.
2. Let $g = a_0 + a_1t_1 + ut_1^p$ with $a_0, a_1, u \in B_2$. Then $g = a_0(v) + a_1W_v + uW_v^p$ with $a_0(v) = a_0 + a_1v + uv^p$. The numbers $\vartheta$, $\delta$, $\chi$ and $\xi$ are the same in both frames. The number $r$ of Proposition 9.38.3 becomes $r(v) = p(\delta_1 + \nu(t_1 - v))$.
3. If $v \in h(K_0)$, or if $\operatorname{dist}(v, h(K_0)) > \lambda_1$, then $\operatorname{dist}(W_v, h(K_0)) = \lambda_1$, and the pair $(t_2, W_v)$ is independent over $h(K_0)$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repairs of the report: the sign in the proof of part 3, and the citation of Lemma 9.28.39, part 1, for the fact that $t_2$ is a t-element over $h(K_0)$.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.26.7, part 2, $W_v$ is a t-element over $B_2$ with the distance $\lambda_1$. Also $h(B_2(W_v)) = h(B_2(t_1)) = N_2$, since $v \in B_2$.

(2) In characteristic $p$, $(W_v + v)^p = W_v^p + v^p$. So
$$a_0 + a_1t_1 + ut_1^p = (a_0 + a_1v + uv^p) + a_1W_v + uW_v^p.$$
The numbers $\vartheta = u^{1/p}$, $\delta = \operatorname{dist}(\vartheta, B_2)$, $\chi = p(\delta + \lambda_1)$ and $\xi = \nu(\vartheta + a_1) + \lambda_1$ depend only on $a_1$, $u$ and $\lambda_1$, and these do not change. After the normalization of Proposition 9.38.3, $\nu(u) = p\delta_1$, so $r(v) = \nu(uW_v^p) = p(\delta_1 + \nu(t_1 - v))$.

(3) We check the three conditions of Definition 9.28.38 for $(t_2, W_v)$ over $h(K_0)$. First, $t_2$ is a t-element over $h(K_0)$ by Lemma 9.28.39, part 1, under (Ind). Second, $W_v$ is a t-element over $h(h(K_0)(t_2)) = B_2$ by part 1. Third, the condition (H) asks for $\operatorname{dist}(W_v, h(K_0)) = \operatorname{dist}(W_v, B_2) = \lambda_1$. Recall that $\lambda_1 = \operatorname{dist}(t_1, h(K_0))$ (Lemma 9.28.39).

If $v \in h(K_0)$, the map $a \mapsto a + v$ is a bijection of $h(K_0)$, so $\operatorname{dist}(W_v, h(K_0)) = \operatorname{dist}(t_1, h(K_0)) = \lambda_1$.

Let $\operatorname{dist}(v, h(K_0)) > \lambda_1$. Choose $a' \in h(K_0)$ with $\nu(v - a') > \lambda_1$. For each $a \in h(K_0)$ we have $\nu(t_1 - a) < \lambda_1$, because $N_1/h(K_0)$ is immediate and Lemma 9.38.1, part 1, applies. Now
$$W_v + a' - a = (t_1 - a) - (v - a'),$$
and $\nu(v - a') > \lambda_1 > \nu(t_1 - a)$. By the strict triangle inequality, $\nu(W_v + a' - a) = \nu(t_1 - a)$. As $a$ runs over $h(K_0)$, so does $a - a'$. So $\operatorname{dist}(W_v, h(K_0)) = \sup_a \nu(t_1 - a) = \lambda_1$. $\square$

The sign in part 3 matters. The element $W_v - a' - a$ is $(t_1 - a - 2a') - (v - a')$. For $p \ne 2$ its value need not be $\nu(t_1 - a)$ (Exercise 3). Proposition 9.54.5 extends part 3 to $\operatorname{dist}(v, h(K_0)) \ge \lambda_1$, with a proof that avoids this sign issue.

So, in (D-aa), a step with no partner at all needs case $(\beta)$ in the frame of $W_v$ for every $v \in h(K_0)$ (as in Proposition 9.40.12, part 4) and for every $v \in B_2$ with $\operatorname{dist}(v, h(K_0)) > \lambda_1$. When $v \notin h(K_0)$, the field $h(k(x, t_1 - v))$ is in general a third field, different from $N_1$ and $B_2$. Case $(\alpha)$ at such a $v$ would give a partner outside $\{t_1, t_2\}$. In the frame of $W_v$, case $(\beta)$ says that $[a_0 + a_1v + uv^p]_{B_2}$ is ramified with the largest value exactly $p(\delta_1 + \nu(t_1 - v))$. Case $(\alpha)$ cannot be reached by a choice of $v$: by Corollary 9.43.5, part 1, every $W_v$ with $v \in B_2$ is in case $(\beta)$ in (D-aa).

The same holds in (D-33) at the value $0$.

**Corollary 9.42.11 ((D-33) at the value $0$ and the coordinates $t_1 - v$).** Assume the hypotheses of Proposition 9.42.7. Let $v \in B_2$ be as in Lemma 9.42.10, part 3, and let $g = a_0 + a_1t_1 + ut_1^p$ be the representative in $\mathcal{F}_1$. Then in the frame $(B_2, N_2, W_v)$ the representative $a_0(v) + a_1W_v + uW_v^p$ is in case (iii) of Theorem 9.35.4, with $r(v) = p(\delta_1 + \nu(t_1 - v))$. It is in case $(\beta)$, or $W_v$ is a partner in the sense of Theorem 9.28.27.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repairs of the report listed under Proposition 9.42.9 and Lemma 9.42.10.

This statement is not in Lean.

*Proof.* By Lemma 9.42.10, part 2, the translation keeps $\vartheta$, $\delta$, $\chi$ and $\xi$, so the representative stays in case (iii). Since the step is a defect step, Lemma 9.35.5, part 3, shows that (Sm) fails. Proposition 9.38.3, part 3, read for $W_v$, gives case $(\alpha)$ or $(\beta)$. By Lemma 9.42.10, part 3, the pair $(t_2, W_v)$ is independent over $h(K_0)$. In case $(\alpha)$ the proof of Proposition 9.42.9 applies word for word and gives the partner $W_v$. $\square$

So in (D-33) at $0$, too, a step with no partner at all needs case $(\beta)$ at every independent $W_v$. By Corollary 9.43.5, part 2, case $(\beta)$ holds there at every $W_v$, and Proposition 9.43.14 shows that no independent $W_v$ is a partner. Whether such a step exists is open.

Next we explain why simple candidates for (D-aa) fail. Here we use Setting H: $t_1, t_2$ lie in the Hahn field $H = k((x^\Gamma))$, and every element of a field between $K_0$ and $H$ has a support in $\Gamma$.

**Lemma 9.42.12 (supports outside $p\Gamma$).** Assume Setting H. Let $L$ be a henselian field with $K_0 \subseteq L \subseteq H$, and let $G \in L$. Assume that the support of $G$ meets $p\Gamma$ only in $[0, \infty)$. Then $[G]_L$ is trivial or ramified. So it is not a defect class.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The value $\nu(G)$ is the least element of the support of $G$. If $\nu(G) \ge 0$, then $G \in \wp(L)$ by Lemma 9.28.1, part 1. Otherwise $\nu(G) < 0$ lies in the support, so $\nu(G) \notin p\Gamma$. Lemma 9.28.1, parts 2 and 3, shows that the class is ramified with the largest value $\nu(G)$. $\square$

**Corollary 9.42.13 (monomial candidates are not defect classes).** Assume Setting H. For each $i$ let $c_i$ be a monomial of $K_0$ with $\nu(c_i) \notin p\Gamma$, and let $P_i \in H$. Let $G = \sum_i c_iP_i^p + G_+$, where $G_+$ has a support in $[0, \infty)$, and let $G \in N_2$. Then $[G]_{N_2}$ is not a defect class. In particular the elements
$$\sum_j c_jt_1^{pj} + \sum_j d_jt_2^{pj},$$
with $c_j, d_j$ monomials of $K_0$ whose values are not in $p\Gamma$, are not defect classes of $N_2$. Here $t_1, t_2 \in H$ by Setting H.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repair of the report: the statement names the hypotheses on $c_j$, $d_j$, $t_1$ and $t_2$.

This statement is not in Lean.

*Proof.* The field $k$ is perfect. So for $P \in H$ the Frobenius map raises each coefficient to the power $p$ and multiplies each exponent by $p$. Hence the support of $P^p$ is $p$ times the support of $P$, and it lies in $p\Gamma$. So the support of $c_iP_i^p$ lies in $\nu(c_i) + p\Gamma$, which does not meet $p\Gamma$. The support of $G$ therefore meets $p\Gamma$ only inside the support of $G_+$, which lies in $[0, \infty)$. Lemma 9.42.12 applies with $L = N_2$. For the last claim take $P = t_1^j$ or $P = t_2^j$. $\square$

So a defect class needs a cancellation, at every representative, of every term of negative value outside $p\Gamma$. The data of Proposition 9.28.16 and Theorem 9.28.23 do not fit (D-aa): there $g = t_1 + \kappa_0t_2^p$ is linear in $t_1$ over $B_2$, and the partner $t_2$ exists (Remark 9.40.4).

The next tools concern separated steps $g = D + E$ with $D \in N_1$ and $E \in B_2$. We start with a rule for sums of ramified classes. It needs no Setting H.

**Lemma 9.42.14 (the min rule).** Let $L$ be a henselian field with $K_0 \subseteq L$, the value group $\Gamma$ and the residue field $k$. Let $X, Y \in L$. Let $[X]_L$ be ramified with the largest value $x$. Let $[Y]_L$ be trivial, and put $y = \infty$, or ramified with the largest value $y$. If $y \ne x$, then $[X + Y]_L$ is ramified with the largest value $\min(x, y)$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repair of the report: the lemma needs no Setting H.

This statement is not in Lean.

*Proof.* Take $X' \in [X]_L$ with $\nu(X') = x$. Take $Y' \in [Y]_L$ with $\nu(Y') = y$, and $Y' = 0$ if $[Y]_L$ is trivial. Then $X' + Y' \in [X + Y]_L$, and $\nu(X' + Y') = \min(x, y)$, since $x \ne y$. This value is negative and not in $p\Gamma$ (Lemma 9.28.1, part 3). By Lemma 9.28.1, part 2, every element of the class has a value at most $\min(x, y)$. So the supremum is attained, and by Lemma 9.28.1, part 3, the class is ramified with the largest value $\min(x, y)$. $\square$

**Proposition 9.42.15 (the separated case table).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = c_{00} + D + E$, where $c_{00} \in h(K_0)$, $D \in N_1$ and $E \in B_2$. Assume that Corollary 9.28.30 gives no conclusion for either of the splittings $g = D + (c_{00} + E)$ and $g = (c_{00} + D) + E$. Then:

- $[D]_{N_1}$ and $[c_{00} + E]_{B_2}$ are ramified with a common largest value $r_1 < s_g$;
- $[c_{00} + D]_{N_1}$ and $[E]_{B_2}$ are ramified with a common largest value $r_2 < s_g$.

Let $m_0$ be the largest value of $[c_{00}]_{h(K_0)}$, with $m_0 = \infty$ if this class is trivial. Then exactly one of the following holds:

- (a) $r_1 = r_2 < m_0$, which includes $c_{00} = 0$ and a trivial class $[c_{00}]_{h(K_0)}$;
- (b) $m_0 = r_1 < r_2$;
- (c) $m_0 = r_2 < r_1$;
- (d) $m_0 = r_1 = r_2$.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* If one of the four classes were trivial or a defect class, Corollary 9.28.30 would give a conclusion. So all four are ramified. Proposition 9.40.15, part 1, applied to each splitting, gives the common largest values $r_1 < s_g$ and $r_2 < s_g$.

The field $h(K_0)$ is defectless (Theorem 4.2.5, as recalled after Theorem 9.32.19). So by Lemmas 9.28.1, part 3, and 9.28.2, $[c_{00}]_{h(K_0)}$ is trivial or ramified. If it is ramified, take $c'$ in it with $\nu(c') = m_0$. This value is negative and not in $p\Gamma$. By Lemma 9.28.1, parts 2 and 3, over $N_1$ and over $B_2$, the classes $[c_{00}]_{N_1}$ and $[c_{00}]_{B_2}$ are ramified with the largest value $m_0$. If it is trivial, they are trivial.

Apply Lemma 9.42.14 over $N_1$ to $X = D$ and $Y = c_{00}$: if $m_0 \ne r_1$, then $r_2 = \min(m_0, r_1)$. Apply it over $B_2$ to $X = E$ and $Y = c_{00}$: if $m_0 \ne r_2$, then $r_1 = \min(m_0, r_2)$. Now we go through the cases.

- If $m_0 > r_1$, then $r_2 = r_1 < m_0$. This is (a).
- If $m_0 < r_1$, then $r_2 = m_0$. This is (c).
- If $m_0 = r_1$ and $m_0 \ne r_2$, then $r_1 = \min(r_1, r_2)$, so $r_1 < r_2$. This is (b).
- If $m_0 = r_1 = r_2$, this is (d).

The four cases exclude each other by their equalities and inequalities. $\square$

**Proposition 9.42.16 (the splitting supremum is not attained).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = D + E$, $D \in N_1$ and $E \in B_2$. Assume that (a) of Theorem 9.28.27 fails, so the class has no partner at all. Let $S = N_1 \cap B_2$, which contains $h(K_0)$.

1. For every $c \in S$, the classes $[D + c]_{N_1}$ and $[E - c]_{B_2}$ are ramified with a common largest value $m(c) < s_g$.
2. The number $M^* = \sup_{c \in S} m(c)$ satisfies $M^* \le s_g$, and the supremum is not attained.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The splitting $g = (D + c) + (E - c)$ has $D + c \in N_1$ and $E - c \in B_2$. If either class were trivial or a defect class, Corollary 9.28.30 would give (a) of Theorem 9.28.27. So both are ramified, and Proposition 9.40.15, part 1, gives the common largest value $m(c) < s_g$.

(2) By part 1, $M^* \le s_g$. Suppose that some $c \in S$ has $m(c) = M^*$. Take $e \in [D + c]_{N_1}$ with $\nu(e) = m(c) < 0$. The field $N_1$ has the value group $\Gamma$ and the residue field $k$. So there is a monomial $q$ of $K_0$ with $\nu(e - q) > m(c)$. Then $c - q \in S$, because $K_0 \subseteq S$, and $e - q \in [D + c - q]_{N_1}$. So $m(c - q) \ge \nu(e - q) > m(c) = M^*$. This contradicts the definition of $M^*$. $\square$

So a separated step in (D-aa) with no partner at all needs an infinite peeling $c_0, c_0 - q_1, c_0 - q_1 - q_2, \dots$, with $m$ strictly increasing below $s_g$. The sum of the $q_j$ lies only in the completion of $K_0$. If some $c \in S$ had $m(c) \ge s_g$, part 1 would give a contradiction, and (a) of Theorem 9.28.27 would hold. Whether such a $c$ exists is open. An argument would have to use that $S$ is henselian and that the elements of $N_1 \setminus h(K_0)$ have a finite distance to $h(K_0)$. Proposition 9.54.8 proves parts 1 and 2 under (Ind), for every step in which neither $t_1$ nor $t_2$ is a partner.

### Part E. Inside the balanced case

Throughout this part we assume (Ind) and a balanced defect step $\wp(\theta) = g$. By Proposition 9.40.16, part 3, the polynomial representatives in a standard frame $(B, N_2, W)$ lie in these cells: (Dom), including the region (c) and the region (A3); the last region of the table (III) with $D_B = 0$; the region (b) of Theorem 9.36.13 or its boundary $\rho = \chi$; and the region (A4). The question is how a peeling of representatives can end. The answer is: only at a polynomial maximizer.

**Proposition 9.42.17 (where peeling can end in the balanced case).** Let $(B, N_2, W)$ be a standard frame of a balanced step, and put $D = D_B(g) = s_g$.

1. Every polynomial representative $F'$ has $\mu_{F'} \le s_g$. So every peeling, with or without an error, stays at weights at most $s_g$.
2. Assume that (Alt3) holds with the partner $z$ with $B_z = B$, that is, the class contains a t-coordinate of $N_2$ over $B$. Then $D$ is attained, and it is attained by a polynomial representative. So if no polynomial representative has $\mu = s_g$, this partner fails.
3. Let $F'$ be a polynomial maximizer, with the numbers $\vartheta'$, $\delta'$, $\chi'$, $\xi'$ and $\rho'$. Then one of the following holds:
   - $F'$ is in (Dom) at $b = 0$, at an index $p^s$ with $s \ge 2$, and $\rho' = s_g$;
   - $F'$ is in (A4) with $\chi' = s_g$, and the class contains no t-coordinate of $N_2$ over $B$ (Theorem 9.40.8 if $\chi' < 0$, Theorem 9.42.4 if $\chi' = 0$);
   - $F'$ is in (T): some $F'_b$ has $M(F'_b) = \{1\}$, and the class contains a t-coordinate of $N_2$ over $B$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repairs of the report: part 2 names the partner $z$ with $B_z = B$, the third alternative of part 3 is the conclusion (T), and the proof of part 3 is the case argument of the report.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.32.3, part 1, with $D = s_g$.

(2) By Lemma 9.32.2, part 4, the partner $z$ with $B_z = B$ gives a t-coordinate of $N_2$ over $B$ in the class. By Proposition 9.42.1 it attains $D$. By the second sentence of Proposition 9.32.3, part 1, $D$ is then attained by a polynomial representative.

(3) Put $\mu = \mu_{F'} = D = s_g \le 0$. Since $\mu \le w_i(F')$ for each $i$, we have $\mu \le \rho'$. We use the formula $w_p(F') = p(\nu(\vartheta') + \lambda)$, which holds because $(\vartheta')^p = F'^{[p]}(W)$.

(a) Let $\mu = \rho'$. Then $\rho' < \infty$, and (Dom) holds with $b = 0$. The set $M(F')$ contains an index $i \ge 2$ with $i \ne p$. By Proposition 9.26.18, part 2, $i = p^s$ with $s \ge 2$.

(b) Let $\mu < \rho'$. Every index $i \ge 2$ with $i \ne p$ has $w_i(F') \ge \rho' > \mu$, so $M(F') \subseteq \{1, p\}$.

- If $M(F') = \{1\}$, this is (T) with $b = 0$.
- Let $p \in M(F')$ and $\nu(\vartheta') = \delta'$, so that $\delta'$ is attained at $b_0 = 0$. Then $F'_0 = F'$ and $\chi' = p(\delta' + \lambda) = w_p(F') = \mu = s_g \le 0$. Also $w_1(F') \ge \mu = \chi'$ and $\rho' > \chi'$. So $F'$ is in the region (A4) with $\chi' = s_g$. Theorem 9.40.8, part 2, for $\chi' < 0$, and Theorem 9.42.4, part 3, for $\chi' = 0$ (where $D = 0$), show that the class contains no t-coordinate of $N_2$ over $B$.
- Let $p \in M(F')$ and $\nu(\vartheta') < \delta'$. We show (T). First we use that $F'$ is a maximizer. Assume that $1 \notin M(F')$ and $\mu < 0$. Take $b \in B$ with $\nu(\vartheta' - b) > \nu(\vartheta')$, so $\nu(b) = \nu(\vartheta')$. Then $w_p(F'_b) = p(\nu(\vartheta' - b) + \lambda) > \mu$. Also $w_1(F'_b) \ge \min(w_1(F'), \nu(b) + \lambda)$, where $w_1(F') > \mu$ and $\nu(b) + \lambda = \mu/p > \mu$. The other weights do not change. So $\mu_{F'_b} > \mu = D$, against part 1. Hence $1 \in M(F')$ or $\mu = 0$. In both cases we place $F'$ in the tables of Theorem 9.38.18 and remove the cells that cannot hold. Note that $\chi' = p(\delta' + \lambda) > p(\nu(\vartheta') + \lambda) = \mu = D$. The cell (Mb) gives $D = \infty$, which is false. The cell (Dom) gives some $b$ with $\mu_{F'_b} = \rho' > \mu = D$, against part 1. The last region of the table (III) has $\chi' = 0$ and $D \in \{0, \infty\}$, so $D \ge \chi'$, which is false. The region (b) of Theorem 9.36.13 has $D = \chi'$ under $(A_L)$ (Theorem 9.36.13), and $D \ge \chi'$ on its boundary $\rho' = \chi'$ (Proposition 9.40.18, part 2). By Theorem 9.38.18, table (IV), these are all its cases, and both are false. The region (A4) has $D \ge \chi'$, which is false. Every remaining cell of the tables gives (T).

(c) The last region of the table (III) with $D = 0$ contains no polynomial maximizer. There $\delta$ is not attained and $\chi = 0$, so $w_p(F_b) = p(\nu(\vartheta - b) + \lambda) < p(\delta + \lambda) = 0$ for every $b \in B$. So $\mu_{F_b} < 0 = D$ for every $F_b$, and in particular for $F_0 = F$. Applied to $F'$ itself, this shows that $F'$ is not in that region. This agrees with (b). $\square$

So in (Bal), the end of a peeling means a polynomial maximizer, and the partner $z$ with $B_z = B$ can exist only if a peeling ends in this sense. Whether peeling with an error ends is open. The weights increase, they are bounded by $s_g$, and $\Gamma$ is dense, so values alone do not force an end. Proposition 9.52.2 shows that some finite peeling reaches a polynomial maximizer if and only if $D_B(g)$ is attained, and Proposition 9.52.3 treats the unattained case. So the end of a peeling in (Bal) is Question 9.52.20, part 1. Whether the greedy peeling ends is Question 9.52.21.

The third alternative of part 3 cannot be sharpened to $M(F') = \{1\}$. A polynomial maximizer in (T) can have two indices in $M$.

**Example 9.42.18 (a polynomial maximizer with $M = \{1, p\}$).** Take the data of the test case of Proposition 4.4.5 in Section 9.28: $\nu(x_1) = 1$, $t_1 = \wp(\sigma)$, $\lambda_1 = \operatorname{dist}(t_1, h(K_0)) = -p$, in Setting H. Consider the frame $(h(K_0), N_1, t_1)$ and the class $[t_1]_{N_1}$. By Example 9.26.4, part 1, $t_1$ is a t-coordinate of $N_1$ over $h(K_0)$, and by Proposition 9.32.3, part 3, $D = D_{h(K_0)}(t_1) = -p$. Put $b = x_1^{p - 1}$, so that $\nu(b) + \lambda_1 = -1 = D/p$, and
$$F' = X_b = (1 + b)X - b^pX^p, \qquad F'(t_1) = t_1 - \wp(bt_1) \in [t_1]_{N_1}.$$
Then $w_1(F') = \nu(1 + b) - p = -p$ and $w_p(F') = p(p - 1) - p^2 = -p$. So $M(F') = \{1, p\}$ and $\mu_{F'} = -p = D$: $F'$ is a polynomial maximizer with $M(F') \ne \{1\}$. It is in (T), because $F'_{-b} = X$ has $M = \{1\}$. In the numbers of $F'$, $\vartheta' = -b$ (for $p = 2$, $\vartheta' = b$) lies in $h(K_0)$, so $\delta' = \infty > \nu(\vartheta') = p - 1$, and $F'$ is in table (I) with $\xi' = -p < \rho' = \infty$.

Status: a result of this project from the research notes p11, checked by the referee report on them. The report gives this kind of polynomial maximizer as the counterexample to the earlier form of the third alternative. We use its counterexample in the data of Section 9.28.

This statement is not in Lean.

The same happens in general. Let $G$ be a polynomial representative with $M(G) = \{1\}$ and $\mu_G = \mu < 0$, and let $b \in B$ have $\nu(b) + \lambda = \mu/p$. Then $F' = G_b$ has $w_1(F') = \mu$ and $w_p(F') = \mu$, so $M(F') = \{1, p\}$ and $\mu_{F'} = D$. A second case is $\mu = 0 = s_g$ with $p \in M(F')$ and $\delta' > \nu(\vartheta')$. Then $\chi' > 0$, and (T) holds through table (II).

Now we look at (Dom) with a polynomial maximizer. Here the coset test gives a new condition when $\lambda \notin \Gamma$.

**Proposition 9.42.19 ((Dom) with a polynomial maximizer in the balanced case).** Let $(B, N_2, W)$ be a standard frame of a balanced step with $s_g < 0$. Let $F_b$ be in (Dom) and be a polynomial maximizer, with $\mu_{F_b} = \rho = D_B(g) = s_g$ attained at an index $p^s$ with $s \ge 2$. Let $z$ be the partner with $B_z = B$.

1. Let $\lambda \in \Gamma$. If $s_g \in p\Gamma$, then (Alt3) holds with the partner $z$. If $s_g \notin p\Gamma$, it fails.
2. Let $\lambda \notin \Gamma$. If (Alt3) holds with the partner $z$, then $(p^s - 1)\lambda \in \Gamma$. If the tie hypothesis (P) of Proposition 9.32.3, part 4, holds, then (Alt3) holds with the partner $z$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repair of the report on the name of the partner: it is the partner $z$ with $B_z = B$, that is, a t-coordinate of $N_2$ over $B$ in the class.

This statement is not in Lean.

*Proof.* (1) The class is a defect class with $D_B(g) = s_g < 0$. Proposition 9.38.19, parts 2 and 3, with $D_B = \rho = s_g$, says that the class contains a t-coordinate of $N_2$ over $B$ if $s_g \in p\Gamma$, and none if $s_g \notin p\Gamma$. Lemma 9.32.2, part 4, translates this into the partner $z$.

(2) We have $s_g = w_{p^s}(F_b) = \beta_{p^s}(F_b) + p^s\lambda$. Here $\beta_{p^s}(F_b)$ is the value of a nonzero element of $N_2$, so it lies in $\Gamma$. So $s_g \in p^s\lambda + \Gamma$. The partner $z$ gives $s_g \in \lambda + \Gamma$ (Corollary 9.42.2). The difference gives $(p^s - 1)\lambda \in \Gamma$. The last sentence is Proposition 9.38.19, part 1. $\square$

Theorem 9.68.1 sharpens part 2: for $\lambda \notin \Gamma$, (Alt3) holds with the partner $z$ if and only if (P) holds, and then also $s_g - p^s\lambda \in p\Gamma$.

The condition $(p^s - 1)\lambda \in \Gamma$ can hold with $\lambda \notin \Gamma$, for example $\Gamma = \mathbb{Z}$ and $\lambda = 1/(p^s - 1)$. It fails for $\lambda = 1/p$ (Exercise 7).

Region (c) of Theorem 9.36.13 inside (Bal) is open. That region gives $F_b$ with $\mu_{F_b} = \rho$ for $b$ close to $\vartheta$, so $\rho \le D_B = s_g$, and we know only this inequality. If $\rho = s_g$, Proposition 9.42.19 applies. If $\rho < s_g$, no such $F_b$ is a maximizer, and the question is whether the next peeling at $p^s$ reaches $s_g$. This is the open question of termination. The condition $(A_L)$ after peeling is open too: in the attained case it is automatic (Lemma 9.40.1, part 2), and in the unattained case the mechanism of Example 9.36.10 applies. By Theorem 9.38.14, part 2, approximability of the $p$-th root is necessary. A sufficient condition would need termination.

The boundary $\rho = \chi$ of the region (b) gives one more necessary condition.

**Remark 9.42.20 (the boundary $\rho = \chi$ in the balanced case).** Let $(B, N_2, W)$ be a standard frame of a balanced step, let $F$ be a polynomial representative on the boundary $\rho = \chi$ of the region (b) of Theorem 9.36.13, and let $z$ be the partner with $B_z = B$. By Proposition 9.40.18, part 2, $s_g = D_B \ge \chi$. If (Alt3) holds with the partner $z$, then $D_B$ is attained and $s_g - \lambda \in \Gamma$ (Corollary 9.42.2). If moreover $s_g = \chi$, then
$$\chi - \lambda = p\delta + (p - 1)\lambda \in \Gamma.$$
When $p\delta \in \Gamma$, this needs $(p - 1)\lambda \in \Gamma$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repair of the report on the name of the partner. The necessary condition is proved. We do not know whether (Bal) with $s_g = D_B = \chi$ and $(A_L)$ failing occurs.

This statement is not in Lean.

Example 9.36.10 has $\rho = \chi$, and its class contains a t-coordinate with the distance $\xi \ge \chi$. This agrees with the remark, since $D_B > \chi$ is possible there. Examples 9.52.10 and 9.52.11 and Remark 9.52.12 show that the numbers $\delta$, $\chi$, $\xi$, $\rho$ and $(A_L)$ do not decide the boundary in a frame. The question for a step is Question 9.52.22.

### Part F. The Lean statement and independent pairs

The Lean proposition `Singularity.T5FrobeniusReduction.GeneratorStepSecondLevel` is unchanged since Remark 9.40.19. We list its hypotheses in full, because the next results use several of them.

**Remark 9.42.21 (the hypotheses of the generator step).** The proposition `GeneratorStepSecondLevel p` (file `Singularity/Valuation/T5FrobeniusReduction.lean`) has the following hypotheses.

- `p.Prime`.
- Types `k`, `F`, `Ω` in one universe. The field `k` is algebraically closed of characteristic $p$. The field `F` is a `k`-algebra. The field `Ω` is algebraically closed and algebraic over `F`, with the scalar tower $k \subseteq F \subseteq \Omega$.
- `V : ValuationSubring F` and `W : ValuationSubring Ω`, with `W.comap (algebraMap F Ω) = V` (so $W$ extends $V$), `∀ a : k, algebraMap k F a ∈ V` (so the valuation is trivial on $k$), and `ringKrullDim V = 1` (rank one).
- A number `m : ℕ`, which is arbitrary, `x : Fin m → F` and `t₁ t₂ : F`.
- `IsRationalSecondLevel k V x t₁ t₂` (file `TranscendenceDefectTwo.lean`). Its conjuncts are, in order: the values of $x$ are independent; $k(x, t_1)/k(x)$ is immediate; $t_1$ is transcendental over $k(x)$; $F/k(x, t_1)$ is immediate; $t_2$ is transcendental over $k(x, t_1)$; $t_2$ has a finite distance over $k(x, t_1)$; and $F = k(x, t_1, t_2)$.
- `HasFiniteDistance V (adjoin k (range x)) t₁`. Here `HasFiniteDistance` gives a nonzero $y$ with $\nu(t - c) \le \nu(y)$ for each $c$ in the subfield, so it bounds the values $\nu(t - c)$ from above.
- `¬ IsAlgebraicApproximationType V (adjoin k (insert t₁ (range x))) t₂`. Under the immediacy, this says that the approximation type of $t_2$ over $k(x, t_1)$ is transcendental (Definition 3.58.2).
- `θ : Ω` with $\theta^p - \theta \in N_2$, $\theta \notin N_2$, and $N_2(\theta)/N_2$ immediate, where $N_2$ is `henselTwo`, the henselization of the image of $F$ in $\Omega$.

The conclusion is: there are $\theta'$ with $\theta' - \theta \in N_2$ and $z \in N_2$ such that $N_2(\theta)$ is the henselization of $k(x, z, \theta')$ (`IsHenselizationIn`). This is the form (b) of Theorem 9.28.27 with an arbitrary partner $z$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repair of the report: the list names all hypotheses, and we checked it against the Lean source on the current main branch.

This statement is not in Lean. The Lean proposition it describes is open.

**Lemma 9.42.22 (what the Lean hypotheses give).** Assume the hypotheses of Remark 9.42.21. Then:

1. $N_2/K_0$ is immediate.
2. $t_1$ is a t-element over $h(K_0)$, and $\lambda_1^0 = \operatorname{dist}(t_1, h(K_0))$ is finite.
3. $t_2$ is a t-element over $N_1$, and $\lambda_2 = \operatorname{dist}(t_2, N_1)$ is finite.
4. $t_2$ is a t-element over $h(K_0)$, and $\lambda_2^0 = \operatorname{dist}(t_2, h(K_0)) \le \lambda_2$.

Status: a result of this project from the research notes p11, checked by the referee report on them. It reads the negated `IsAlgebraicApproximationType` as the transcendental type of Definition 3.58.2. The report checked this reading against the Lean source.

This statement is not in Lean.

*Proof.* (1) The extensions $k(x, t_1)/K_0$ and $k(x, t_1, t_2)/k(x, t_1)$ are immediate, so $k(x, t_1, t_2)/K_0$ is immediate. In rank one a henselization is immediate, so $N_2/K_0$ is immediate.

(2) The element $t_1$ is transcendental over $K_0$, $N_1/h(K_0)$ is immediate by part 1, and $\operatorname{dist}(t_1, K_0)$ is finite. Distances over $K_0$ and over $h(K_0)$ agree, because $h(K_0)$ lies in the completion of $K_0$ in rank one. So $t_1$ is a coordinate of $N_1$ over $h(K_0)$ in the sense of Section 4.5, and Example 9.26.4, part 1, makes it a t-element.

(3) The approximation type of $t_2$ over $k(x, t_1)$ is transcendental, and its distance is finite. So $t_2$ is a t-element over $k(x, t_1)$. Proposition 9.26.5, part 2, applied to the algebraic extension $N_1$ of $k(x, t_1)$, gives the same distance and the t-element property over $N_1$.

(4) The field $B_2$ lies in $N_2$, so $B_2/h(K_0)$ is immediate by part 1. The element $t_2$ is transcendental over $K_0$, and $\operatorname{dist}(t_2, h(K_0)) \le \operatorname{dist}(t_2, N_1) < \infty$. So $t_2$ is a coordinate of $B_2$ over $h(K_0)$, and Example 9.26.4, part 1, applies. $\square$

So the Lean hypotheses give two of the three conditions of independence. The third one is (H).

**Proposition 9.42.23 (independence is exactly (H)).** Assume the hypotheses of Remark 9.42.21. The following are equivalent:

- (i) the pair $(t_1, t_2)$ is independent over $h(K_0)$;
- (ii) the condition (H): $\lambda_2^0 = \lambda_2$;
- (iii) $t_1$ is a t-element over $B_2$ with $\operatorname{dist}(t_1, B_2) = \lambda_1^0$.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (i) $\Leftrightarrow$ (ii): by Lemma 9.42.22, parts 2 and 3, the first two conditions of Definition 9.28.38 hold, and the third is (H).

(i) $\Rightarrow$ (iii): this is Lemma 9.28.39, part 2.

(iii) $\Rightarrow$ (i): by Lemma 9.42.22, part 4, $t_2$ is a t-element over $h(K_0)$. By (iii), $t_1$ is a t-element over $h(h(K_0)(t_2)) = B_2$, and $\operatorname{dist}(t_1, h(K_0)) = \lambda_1^0 = \operatorname{dist}(t_1, B_2)$. So the pair $(t_2, t_1)$ is independent over $h(K_0)$, and Lemma 9.28.39 gives (i). $\square$

The gap lemma is stated for the pair $(t_1, t_2)$. Its proof works for any independent pair that generates $N_2$.

**Proposition 9.42.24 (change of generating pair).** Assume the hypotheses of Remark 9.42.21. Let $s_1, s_2 \in N_2$ with $N_2 = h(k(x, s_1, s_2))$ and $(s_1, s_2)$ independent over $h(K_0)$. Then Theorem 9.40.3 holds for the step $\theta$ with the frames $(h(k(x, s_2)), N_2, s_1)$ and $(h(k(x, s_1)), N_2, s_2)$, and with the standard partners $s_1$ and $s_2$. So the conclusion of `GeneratorStepSecondLevel` holds for $\theta$ unless $\theta$ is balanced with respect to every independent generating pair of $N_2$.

Status: a result of this project from the research notes p11, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The proof of Theorem 9.40.3 uses only (Ind) for the pair, a defect step over $N_2$, and $N_2 = h(k(x, t_1, t_2))$ (Theorem 9.40.3, What the proof uses). The two frames exist by Lemma 9.28.39. The extension $N_2/K_0$ is immediate by Lemma 9.42.22, part 1. The step $\wp(\theta) = g$ is a defect step over $N_2$. Indeed, $X^p - X - g$ is irreducible over $N_2$ or splits there. Since $\theta \notin N_2$, it is irreducible, so $[N_2(\theta) : N_2] = p$. The extension is immediate, so it is a defect extension, and Lemma 9.28.2 shows that the class is a defect class. A partner $s_k$ gives a t-coordinate in the class over the base that does not contain $s_k$. Lemma 9.32.2, part 3, for that frame and Theorem 9.28.27, (a) $\Rightarrow$ (b), give the Lean conclusion with $z = s_k \in N_2$. Theorem 9.28.27, (a) $\Leftrightarrow$ (b), holds without Setting H. $\square$

The simplest change of pair is a translation of $t_2$ by an element of $N_1$.

**Corollary 9.42.25 (translation by an element of $N_1$).** Assume the hypotheses of Remark 9.42.21, and let $c \in N_1$. Then $(t_1, t_2 - c)$ generates $N_2$, and $\operatorname{dist}(t_2 - c, N_1) = \lambda_2$. The pair $(t_1, t_2 - c)$ is independent over $h(K_0)$ if and only if $\operatorname{dist}(t_2 - c, h(K_0)) = \lambda_2$.

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repair of the report: Proposition 9.42.23 is stated for the element $t_2$ of the Lean data, and $t_2 - c$ need not lie in $F$. So we use the proof of its equivalence (i) $\Leftrightarrow$ (ii), not the statement.

This statement is not in Lean.

*Proof.* The field $h(k(x, t_1, t_2 - c))$ contains $N_1$, hence $c$, hence $t_2$. So it is $N_2$. By Lemma 9.26.7, part 2, $t_2 - c$ is a t-element over $N_1$ with the distance $\lambda_2$. The element $t_1$ is a t-element over $h(K_0)$ by Lemma 9.42.22, part 2. So the first two conditions of Definition 9.28.38 hold for $(t_1, t_2 - c)$, and the third one is $\operatorname{dist}(t_2 - c, h(K_0)) = \operatorname{dist}(t_2 - c, N_1) = \lambda_2$. This is the proof of Proposition 9.42.23, (i) $\Leftrightarrow$ (ii), for $t_2 - c$. $\square$

In Example 9.28.40 the pair $(t_1, t'_2)$ with $t'_2 = t_1 + t_2$ is not independent. The translation by $c = t_1 \in N_1$ gives back the pair $(t_1, t_2)$, which is independent (Remark 9.40.4, part 1). So in that example a translation repairs the independence. We do not know whether every $N_2$ under the Lean hypotheses has an independent generating pair.

**Remark 9.42.26 (what remains for the Lean statement).** The open content of `GeneratorStepSecondLevel` splits as follows.

- (L1) The balanced case for an independent generating pair, in every degree. Its cells are those of Proposition 9.40.16, part 3. Within it, (D-aa) and (D-33) at $s_g = 0$, for representatives of the form $a_0 + a_1W + uW^p$ under (SHI), defeat both standard partners (Propositions 9.40.12, part 1, and 9.42.7, part 1). They need a partner outside $\{t_1, t_2\}$, with the candidates $t_1 - v$ (Proposition 9.42.9), or they would refute the statement. Section 9.43 closes case $(\alpha)$ there (Corollary 9.43.5) and tests the candidates with an independent standard complement (Corollary 9.43.9 and Proposition 9.43.14). Above degree $p$ the cells of termination and (Dom) of Part E remain.
- (L2) The dependent case. Either every $N_2$ under the Lean hypotheses has an independent generating pair, and then Proposition 9.42.24 reduces (L2) to (L1), or a gap lemma without (H) is needed. Both are open.
- (L3) Setting H is not a Lean hypothesis. It is used only in the analysis inside (Bal): Theorem 9.36.4, Propositions 9.38.2 and 9.38.3, Corollary 9.28.30, and Propositions 9.42.7, 9.42.8, 9.42.9, 9.42.15 and 9.42.16, Lemma 9.42.12 and Corollaries 9.42.11 and 9.42.13. It is not used by Theorem 9.40.3, by Proposition 9.42.1, Corollary 9.42.2, Theorem 9.42.4, Proposition 9.42.6, Lemma 9.42.14, Propositions 9.42.17, 9.42.19, 9.42.23 and 9.42.24, Lemma 9.42.22, or by the equivalence of (a), (b) and (c) in Theorem 9.28.27. Lemma 9.42.14 needs only a henselian field $L \supseteq K_0$ with the value group $\Gamma$ and the residue field $k$. So (L1) splits into a part that needs a Hahn embedding, or a replacement, and a part that does not.
- (L4) Formalization. These inputs are not in Lean: Lemmas 9.28.1, 9.28.2, 9.28.39 and 9.28.42, Propositions 9.28.44 and 9.28.45, Lemma 9.32.2, Theorem 9.40.3, Lemma 9.40.5, and Proposition 4.5.12, whose proof uses a Hahn embedding. Proposition 9.32.3 is not in Lean except the first claim of its part 3, $D_B(W') = \mu'$ for a t-coordinate with $\mu' < 0$, which is `Singularity.T5FrameSuprema.isLUB_frameSup_of_isFrame` (tamnd/singularity-lean#994). The special case $\eta^p \in B$ of Lemma 9.40.1, part 1, is in Lean (Lemma 9.38.1, part 2). The implication (a) $\Rightarrow$ (b) of Theorem 9.28.27 is in Lean as `Singularity.T5FrobeniusReduction.isHenselizationIn_sup_of_isHenselizationIn` (tamnd/singularity-lean#967). Proposition 9.42.1 is a short consequence of Proposition 9.32.3 and Lemma 9.40.5. Its case $\mu' < 0$ is already in Lean through #994, and the cases $\mu' \ge 0$ need Proposition 9.32.3, parts 1 and 2, and Lemma 9.40.5.

So `GeneratorStepSecondLevel` is neither proved nor refuted. Its open content is (L1) and (L2).

Status: a result of this project from the research notes p11, checked by the referee report on them. We use the repairs of the report: Lemma 9.42.14 is not in the list of results that use Setting H, and the Lean status of Proposition 9.32.3 is the one above.

This statement is not in Lean. The Lean proposition it describes is open.

### Part G. What this means for the widened question

We now say plainly what the results mean for the widened question, the form (b) of Theorem 9.28.27 with some partner $z \in N_2$.

Before this section, the balanced case at degree at most $p$ had two configurations. In (D-aa) it was known that both standard partners fail. In (D-33) at $s_g = 0$ a t-coordinate of the distance $0$ was not excluded. Now both configurations defeat both standard partners (Propositions 9.40.12 and 9.42.7). In both, the failure is a property of the class: it holds in every frame over $B_2$ or $N_1$ with a representative of the form $a_0 + a_1W + uW^p$ (Propositions 9.42.7, part 4, and 9.42.8).

So in these configurations the widened question can hold only through a partner $z$ outside $\{t_1, t_2\}$, with $h(k(x, z))$ different from $N_1$ and $B_2$. The natural candidates are $z = t_1 - v$ with $v \in B_2$ (Proposition 9.42.9 and Lemma 9.42.10). Such a $z$ is a partner when the representative in its frame is in case $(\alpha)$. Section 9.43 shows that this case does not occur in these configurations (Corollary 9.43.5). If a step lies in one of these configurations and is in case $(\beta)$ for every candidate, we know no partner at all. Such a step, if it exists, would be a counterexample to the widened question in its present form. We know neither such a step nor a proof that it does not exist.

The numbers give no obstruction either way. In (D-aa) the coset test fails for both standard frames, as it must. A partner $t_1 - v$ is not seen by the coset test, because its frame has the base $h(k(x, t_1 - v))$ and not $N_1$ or $B_2$.

### What stays open

1. The configuration (D-aa): whether it is empty, an example, or a partner $t_1 - v$ (Propositions 9.42.8 and 9.42.9, Lemma 9.42.10). Case $(\alpha)$ does not occur there (Corollary 9.43.5), and the partners outside $\{t_1, t_2\}$ are Question 9.43.12. For separated steps, whether some $c \in N_1 \cap B_2$ reaches $m(c) \ge s_g$ (Proposition 9.42.16).
2. The configuration (D-33) at $s_g = 0$: whether it is empty, or whether it has a partner outside $\{t_1, t_2\}$ (Proposition 9.42.7, Corollary 9.42.11). Case $(\alpha)$ does not hold at any $t_1 - v$ (Corollary 9.43.5), and the remaining partners are Question 9.43.17.
3. The termination of peeling with an error, the condition $(A_L)$ after peeling, and the region (c) of Theorem 9.36.13 and (Dom) when $\rho < s_g$ (Proposition 9.42.17).
4. The boundary $\rho = \chi$ in (Bal): whether $s_g = D_B = \chi$ with $(A_L)$ failing occurs (Remark 9.42.20).
5. The last region of the table (III) with $D_B = 0$: whether $\lambda \in \Gamma$ is sufficient for a t-coordinate (Remark 9.42.5). Corollary 9.68.10 answers yes for classes that also meet $B + BW + BW^p$.
6. Whether every $N_2$ under the Lean hypotheses has an independent generating pair, or a gap lemma without (H) (Corollary 9.42.25). Theorem 9.45.14 gives a gap lemma without (H) at the loss $\Delta$, with the hypothesis $D_{N_1}(g) > s_g + \Delta$ in the place of $D_{N_1}(g) > s_g$. It does not settle (L2).
7. The Lean proposition `GeneratorStepSecondLevel` (Remark 9.42.26).

### Exercises

1. Show that Proposition 9.42.1 needs $D < \infty$. *Hint:* the last sentence of Theorem 9.35.4: in case (i) with $\xi > 0$ the class contains a t-coordinate of the distance $\xi > 0$ and also meets $B$.
2. Check the numbers of Example 9.42.18 for $p = 2$ and $p = 3$. Compute $F'$, $w_1(F')$, $w_p(F')$ and $\vartheta'$, and check that $F'_{-b} = X$. *Hint:* for $p = 2$, $-b^2 = b^2$, and $F' = (1 + x_1)X + x_1^2X^2$.
3. In Lemma 9.42.10, part 3, let $\nu(v - a') > \lambda_1$. Show that $W_v - a' - a = (t_1 - a - 2a') - (v - a')$, and explain why its value need not be $\nu(t_1 - a)$ when $p \ne 2$. *Hint:* as $a$ runs over $h(K_0)$, the element $a + 2a'$ also runs over $h(K_0)$, but $\nu(t_1 - a - 2a')$ is a different number for a fixed $a$.
4. Let $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $p = 3$. Find $\delta$ with $3\delta \in \Gamma \setminus 3\Gamma$, put $\lambda = -\delta$, and check that $\lambda + \Gamma$ does not meet $\Gamma$, as in Theorem 9.42.4. *Hint:* $\delta = \sqrt2/3$.
5. Show that the hypothesis $y \ne x$ in Lemma 9.42.14 is needed. *Hint:* take a monomial $c$ with $\nu(c) < 0$ and $\nu(c) \notin p\Gamma$, and $X = c$, $Y = -c$.
6. Check the case table of Proposition 9.42.15 on the triples $(m_0, r_1, r_2) = (\infty, -3, -3)$, $(-3, -3, -2)$, $(-2, -1, -2)$ and $(-3, -3, -3)$. Show that $(-2, -3, -1)$ is not possible. *Hint:* for the last triple, $m_0 > r_1$ forces $r_2 = r_1$.
7. Let $\Gamma = \mathbb{Z}$, $p = 2$ and $s = 2$. Find all $\lambda \in \frac14\mathbb{Z} \cup \frac13\mathbb{Z}$ with $\lambda \notin \mathbb{Z}$ and $3\lambda \in \mathbb{Z}$, as in Proposition 9.42.19, part 2. Show that $\lambda = 1/2$ fails. *Hint:* $3 \cdot \frac12 = \frac32$.
8. In Proposition 9.42.17, part 3, case (c), show directly that a polynomial in the last region of the table (III) has $\mu < 0$. *Hint:* $w_p(F) = p(\nu(\vartheta) + \lambda)$ and $\nu(\vartheta) < \delta = -\lambda$.
9. Show that the support of $P^p$ is $p$ times the support of $P$ for $P \in H = k((x^\Gamma))$. *Hint:* the Frobenius map is additive in characteristic $p$, and $k$ is perfect.

### What this section does not prove

1. It does not decide (Bal). In particular it does not decide (D-aa), or (D-33) at $s_g = 0$.
2. It does not find a partner outside $\{t_1, t_2\}$. It does not show that case $(\alpha)$ holds at some $t_1 - v$. Section 9.43 shows that it does not (Corollary 9.43.5).
3. It does not prove that peeling with an error ends, and it does not decide region (c) or the boundary $\rho = \chi$ in (Bal).
4. It does not decide whether $\lambda \in \Gamma$ suffices in the last region of the table (III). Corollary 9.68.10 answers yes for classes that also meet $B + BW + BW^p$.
5. It does not show that every $N_2$ under the Lean hypotheses has an independent generating pair.
6. It does not prove or refute the Lean proposition `GeneratorStepSecondLevel`.

### The next step

Two lines continue from here. The first is the family of frames of the coordinates $t_1 - v$. A proof that case $(\alpha)$ holds at some $v$ would give a partner outside $\{t_1, t_2\}$ in (D-aa) and in (D-33) at $0$. Section 9.43 shows that case $(\alpha)$ holds at no $v$ (Corollary 9.43.5), so this line is closed. The second line is a search for a step that is in case $(\beta)$ at every $v$. Such a step must be a defect class with a cancellation of all terms of negative value outside $p\Gamma$ (Corollary 9.42.13), and for a separated step it needs a splitting supremum that is not attained (Proposition 9.42.16). For the Lean statement, the next step is the existence of an independent generating pair of $N_2$.

### Status

- Proposition 9.42.1, Corollary 9.42.2, Remark 9.42.3, Theorem 9.42.4, Remark 9.42.5, Propositions 9.42.6 to 9.42.9, Lemma 9.42.10, Corollary 9.42.11, Lemma 9.42.12, Corollary 9.42.13, Lemma 9.42.14, Propositions 9.42.15 to 9.42.17, Example 9.42.18, Proposition 9.42.19, Remarks 9.42.20 and 9.42.21, Lemma 9.42.22, Propositions 9.42.23 and 9.42.24, Corollary 9.42.25 and Remark 9.42.26 come from the research notes p11. A referee report checked the notes. It found no wrong result after its repairs, and one remark with nothing proved. The report reran the checks of the notes and wrote an independent check with exact arithmetic. No proof rests on these checks.
- The section uses every repair of the report: the reduced remark on the gap lemma, the hypothesis on $V_1$ and $V_2$, the form $a_0 + a_1W + uW^p$, the citation of Theorem 9.32.19, part 2, the three inputs of Proposition 9.28.45 for the pair $(t_2, W)$ with Theorem 9.28.27, (a) $\Rightarrow$ (b), the sign in Lemma 9.42.10, the citation of Lemma 9.28.39, part 1, the hypotheses of Corollary 9.42.13, the name of the partner $z$ with $B_z = B$, the conclusion (T) and the case argument in Proposition 9.42.17, the full list of Lean hypotheses, the proof used in Corollary 9.42.25, the list of uses of Setting H, and the Lean status of Proposition 9.32.3.
- Left out: the claim of the notes that the gap lemma is sharp at $\nu(Y) = s_g$, which the report found unproved. The heuristics of the notes are left out too: a reading of (D-aa) through odd parts of Hahn series, an obstruction to translations of $t_2$, a reason why $s_g = 0$ cannot be pushed below $0$, and a search of values by computer.
- The case $\mu' < 0$ of Proposition 9.42.1 is in Lean through Proposition 9.32.3, part 3. No other statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A t-coordinate in a class is a maximizer as soon as the frame supremum is finite, and its distance lies in the coset $\lambda + \Gamma$. In the balanced case this turns the search for a standard partner into a test on numbers. The test closes the region (A4) with $\chi = 0$, and it shows that (D-33) at $0$ defeats both standard partners, as (D-aa) does. The rest of the section reads the two configurations as properties of the class and names the coordinates $t_1 - v$ as the candidates for a partner.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and the Hahn embedding over a monomial base, through Proposition 4.5.12 and the normalization before Lemma 9.28.42.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Proposition 9.26.6 and Lemma 9.26.7.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base, through Lemmas 9.28.1 and 9.28.2, and defectless fields (Theorem 4.2.5).
