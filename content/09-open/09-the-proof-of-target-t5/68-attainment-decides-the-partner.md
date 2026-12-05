---
title: "Attainment decides the partner"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Attainment decides the partner

Section 9.52 reduced the partner question of the balanced case (Bal) to two items. The first is attainment: in a standard frame $(B, N_2, W)$ of a balanced step, is the frame supremum $D_B(g) = s_g$ attained (Question 9.52.20, part 1)? The second is one cell of (Dom): $s_g < 0$, $\lambda \notin \Gamma$, a polynomial maximizer in (Dom) at an index $p^s$ with $s \ge 2$, and the tie hypothesis (P) failing (Question 9.52.20, part 2). Proposition 9.52.19 showed that attainment decides the partner $z$ with $B_z = B$ in every other cell.

This section closes the second item and makes progress on the first. The main tool is a converse of the tie hypothesis. If the class contains a t-coordinate and the frame supremum is negative, then every polynomial maximizer has a value in $p\Gamma$ at every index of its dominant set except the index $1$ (Theorem 9.68.1). The proof compares a maximizer with a representative that has the dominant set $\{1\}$. The difference is an Artin-Schreier term $C^p - C$ plus a small error, and the $p$-th power $C^p$ is the only term that can reach the frame supremum at an index above $1$.

The results are these. At a negative frame supremum, a defect class contains a t-coordinate if and only if the supremum is attained and one polynomial maximizer passes an all-index check (Corollary 9.68.2). So the open cell of (Dom) has no partner $z$ with $B_z = B$ (Corollary 9.68.3), and attainment decides the partner in every cell of Proposition 9.52.19 (Corollary 9.68.4). The same tool gives a new necessary condition for a nonstandard partner in (D-aa) (Corollary 9.68.5).

For a representative of degree at most $p$, the cases of Theorem 9.35.4 decide attainment: a finite frame supremum is attained unless the representative is an unattained obstruction (Proposition 9.68.6). This has three uses. Question 9.56.16 is the attainment question in a candidate frame (Remark 9.68.9). Question 9.52.23 has the answer yes for classes that also meet $B + BW + BW^p$ (Corollary 9.68.10). And in the standard frames, an unattained obstruction in one frame forces a gap in the step, if the class meets both $V_1$ and $V_2$ (Theorem 9.68.12). So a balanced step whose class meets $V_1$ and $V_2$ has both frame suprema attained (Theorem 9.68.13). If the class meets $V_2$, a balanced step fails attainment in $\mathcal{F}_2$ exactly in the no gap configuration of Theorem 9.56.11 (Proposition 9.68.14).

The section does not decide attainment in a standard frame whose class does not meet $B + BW + BW^p$, and it does not exclude the no gap configuration. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.40, 9.42, 9.43, 9.52 and 9.56. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one with the value group $\Gamma$, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$. For $z \in N_2$ we put $E_z = h(k(x, z))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. For a defect step $\wp(\theta) = g$ over $N_2$, $s_g$ is the supremum of the values of $[g]_{N_2}$.

Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$, frame suprema $D_B(g)$, maximizers, polynomial representatives and polynomial maximizers are those of Definition 9.32.1. For $F \in B[X]$ and $i \ge 1$ we write $\beta_i(F) = \nu(F^{[i]}(W))$ and $w_i(F) = \beta_i(F) + i\lambda$, with $w_i(F) = \infty$ if $F^{[i]} = 0$. Here $F^{[i]}$ is the Hasse derivative. The number $\mu_F$ is the least weight, $M(F)$ is the set of the indices $i \ge 1$ with $w_i(F) = \mu_F$, and $J(F)$ is the largest element of $M(F)$. A constant polynomial has $\mu = \infty$. The numbers $\vartheta$, $\delta$, $\chi$ and $\xi$ of a representative $a_0 + a_1W + uW^p$, the obstructions and the nine term family are those of Definition 9.35.1. The cases (0) and (i) to (iv) are those of Theorem 9.35.4. For a polynomial of any degree we use the numbers of Definition 9.36.8, the polynomials $F_b$, and the cells and the tables of Theorem 9.38.18.

The hypothesis (Ind) of Section 9.40 says that $(t_1, t_2)$ is independent over $h(K_0)$ and that $N_2/K_0$ is immediate. The hypothesis (SHI) says that Setting H holds and that $(t_1, t_2)$ is independent over $h(K_0)$. It implies (Ind). Under (Ind) the standard frames are $\mathcal{F}_1 = (B_2, N_2, t_1)$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$, with $\lambda_1 = \operatorname{dist}(t_1, B_2)$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$. The sets $V_1 = B_2 + B_2t_1 + B_2t_1^p$ and $V_2 = N_1 + N_1t_2 + N_1t_2^p$ are those of Definition 9.36.1, part 3. When a statement is about one frame, we index its numbers by the frame: $\delta_1$, $\chi_1$, $\xi_1$ in $\mathcal{F}_1$ and $\delta_2$, $\chi_2$, $\xi_2$ in $\mathcal{F}_2$. The balanced case (Bal) is $s_g = D_{N_1}(g) = D_{B_2}(g)$ (Definition 9.40.2). In a standard frame $(B, N_2, W)$, the partner $z$ with $B_z = B$ is $t_2$ if $B = B_2$ and $t_1$ if $B = N_1$.

We call Question 9.52.20, part 1, asked in one frame, the *attainment question* in that frame. A *candidate frame* is a frame $(E_z, N_2, W)$ of Section 9.43.

Two conditions on polynomial maximizers. Let $(B, L, W)$ be a frame and $g \in L$.

- (P) The tie hypothesis of Proposition 9.32.3, part 4: each polynomial maximizer $F$ with $J(F) > 1$ has $\beta_{J(F)}(F) \in p\Gamma$.
- (P-all) A polynomial maximizer $F$ satisfies (P-all) if $\beta_j(F) \in p\Gamma$ for every $j \in M(F)$ with $j \ge 2$.

If every polynomial maximizer satisfies (P-all), then (P) holds. Theorem 9.68.1 gives the converse in a strong form.

We use these facts.

- (HD1) For a polynomial $C$, $(C^p)^{[i]} = 0$ if $p \nmid i$, and $(C^p)^{[pk]} = (C^{[k]})^p$ (Setting of Section 9.32).
- (W3) If $\nu(u) > 0$, then $\nu(\wp(u)) = \nu(u)$. If $\nu(u) < 0$, then $\nu(\wp(u)) = p\nu(u)$ (Setting of Section 9.32).
- (Str) Let $(B, L, W)$ be a frame and $Q \in B[X]$ nonconstant. Then $\nu(Q(W)) < \mu_Q$ (Setting of Section 9.36).
- (Luc) Let $r \ge 0$. The derivatives of positive order of $X^{p^r}$ vanish except at the index $p^r$, where the derivative is $1$ (Setting of Section 9.52).

In Part C we use the notation of Part B of Section 9.56 in the frame $\mathcal{F}_2$, with $E = N_1$ and $W = t_2$. For $b \in N_1$ we put $\omega_b = \nu(t_2 - b)$, $a_0(b) = a_0 + a_1b + ub^p$, $R_b = a_1(t_2 - b) + u(t_2 - b)^p$ and $\sigma_b = p(\delta_2 + \omega_b)$. Then $a_0 + a_1t_2 + ut_2^p = a_0(b) + R_b$ and $\sigma_b < \chi_2$. Normalizations of a defect class $[A]_{N_1}$, the number $\mu_A$ and the supremum $s_A$ are those of the paragraph before Lemma 9.28.42.

### Part A. The tie hypothesis

Proposition 9.32.3, part 4, says that (P) and attainment give a t-coordinate at a negative frame supremum. We prove the converse. It holds in every frame, for every $\lambda$ and in every degree.

**Theorem 9.68.1 (a t-coordinate forces the tie hypothesis).** Let $(B, L, W)$ be a frame with $\lambda = \operatorname{dist}(W, B)$. Let $g \in L$ with $D = D_B(g) < 0$, and assume that $[g]_L$ contains a t-coordinate $W'$ of $L$ over $B$. Let $F'$ be a polynomial maximizer. Then there is $C \in B[X]$ with the following property. For each $j \in M(F')$ with $j \ge 2$, $p$ divides $j$, and with $j = pk$,
$$\beta_j(F') = p\beta_k(C), \qquad D = p\,w_k(C).$$
In particular $\beta_j(F') \in p\Gamma$ and $D - j\lambda \in p\Gamma$. So every polynomial maximizer satisfies (P-all), and (P) holds.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them. The proof uses no hypothesis on $\lambda$, on the kind of the class or on the degree.

This statement is not in Lean.

*Proof.* The frame axioms of Definition 9.32.1 give the hypotheses of Lemma 9.26.10 for $(B, L, W)$.

Step 0: a representative with the dominant set $\{1\}$. Since $D < \infty$, Proposition 9.42.1, part 1, gives $\operatorname{dist}(W', B) = D$. Lemma 9.26.10, part 3, is Lemma 4.5.11 for the two t-coordinates $W$ and $W'$ over $B$. It gives a number $\varepsilon \ge D$ such that each $f \in B[X]$ with $\nu(W' - f(W)) > \varepsilon$ has $M(f) = \{1\}$ and $\beta_1(f) + \lambda = D$. By Lemma 9.26.10, part 1, there is $F_1 \in B[X]$ with $\nu(W' - F_1(W)) > \max(\varepsilon, 0)$. So $M(F_1) = \{1\}$ and $w_1(F_1) = \mu_{F_1} = D$. Hence $w_i(F_1) > D$ for every $i \ge 2$. The difference $W' - F_1(W)$ has a positive value, so it lies in $\wp(L)$ by Lemma 4.2.19. So $F_1(W) \in [g]_L$.

Step 1: the comparison polynomial. The elements $F'(W)$ and $F_1(W)$ lie in one class, so $F'(W) - F_1(W) = \wp(c)$ with $c \in L$. By Lemma 9.26.10, part 1, there is $C \in B[X]$ with $\kappa = \nu(c - C(W)) > 0$. Put
$$P = F' - F_1 - C^p + C \in B[X].$$
Then $P(W) = \wp(c - C(W))$, and this element has the value $\kappa > 0$ by (W3). If $P$ is not constant, Proposition 9.26.6 gives $\mu_P = \operatorname{dist}(P(W), B) \ge \nu(P(W)) = \kappa > 0$, since $0 \in B$. So $w_i(P) > 0 > D$ for every $i \ge 1$. If $P$ is constant, all its derivatives of positive order vanish, and the same holds.

Step 2: the derivatives. Hasse derivatives are additive. By (HD1), for each $i \ge 1$,
$$F'^{[i]} = F_1^{[i]} - C^{[i]} + P^{[i]} + [p \mid i]\,(C^{[i/p]})^p,$$
where the last term is present only when $p$ divides $i$. At $i = pk$ the last term, evaluated at $W$, has the value $p\beta_k(C)$, so its weight at the index $i$ is $p\beta_k(C) + pk\lambda = p\,w_k(C)$.

Step 3: $w_k(C) \ge D/p$ for every $k \ge 1$. Suppose not. Since $C$ is a polynomial, there is a largest $k_0 \ge 1$ with $w_{k_0}(C) < D/p$. Look at the index $i = pk_0 \ge 2$. We have $w_i(F_1) > D$ by Step 0 and $w_i(P) > D$ by Step 1. Since $i > k_0$, the choice of $k_0$ gives $w_i(C) \ge D/p$, and $D/p > D$ because $D < 0$. The last term has the weight $p\,w_{k_0}(C) < D$. So at the index $i$ the last term has the unique least value of the four terms, and $w_i(F') = p\,w_{k_0}(C) < D = \mu_{F'}$. This contradicts the definition of $\mu_{F'}$.

Step 4: the indices of $M(F')$. Let $j \in M(F')$ with $j \ge 2$, so $w_j(F') = D$. In the formula of Step 2 at the index $j$, the first three terms have weights greater than $D$: $w_j(F_1) > D$, $w_j(P) > D$, and $w_j(C) \ge D/p > D$ by Step 3. If $p \nmid j$, there is no last term, and $w_j(F') > D$, a contradiction. So $j = pk$. The last term has the weight $p\,w_k(C) \ge D$ by Step 3. If this weight were greater than $D$, then $w_j(F') > D$. So $p\,w_k(C) = D$, and the last term is the unique term of least value. Hence $\beta_j(F') = \nu\big((C^{[k]}(W))^p\big) = p\beta_k(C)$. Here $\beta_k(C)$ is the value of a nonzero element of $L$, so it lies in $\Gamma$. So $\beta_j(F') \in p\Gamma$, and $D - j\lambda = \beta_j(F') \in p\Gamma$. With $j = J(F')$ this is (P). $\square$

Three checks. They do not enter any proof.

- Example 9.42.18. There $W = W' = t_1$, $D = -p$, and $F' = (1 + b)X - b^pX^p$ with $M(F') = \{1, p\}$. We have $F'(t_1) - t_1 = \wp(-bt_1)$, so $F_1 = X$ and $C = -bX$ in the proof. Then $w_1(C) = (p - 1) - p = -1 = D/p$, as Step 4 requires, and $\beta_p(F') = p(p - 1) \in p\Gamma$.
- Proposition 9.32.3, part 5. Let $\lambda \in \Gamma$. The index $J(F)$ is a power of $p$ (Proposition 9.26.18, part 2), so $J(F)\lambda \in p\Gamma$ when $J(F) > 1$. Theorem 9.68.1 then gives $D \in p\Gamma$ whenever the class contains a t-coordinate and a polynomial maximizer has $J(F) > 1$. This is the "only if" direction of part 5 there.
- Proposition 9.42.19, part 2. With $j = p^s$, Theorem 9.68.1 gives $s_g - p^s\lambda \in p\Gamma$. The partner gives $s_g - \lambda \in \Gamma$ (Corollary 9.42.2). The difference is $(p^s - 1)\lambda \in \Gamma$, which is the necessary condition of part 2 there. Theorem 9.68.1 gives more.

The first consequence is a criterion at a negative frame supremum. It is the analogue of Corollary 9.52.5, which treats the frame supremum $0$.

**Corollary 9.68.2 (the criterion at a negative frame supremum).** Let $(B, L, W)$ be a frame, and let $[g]_L$ be a defect class of $L$ with $D = D_B(g) < 0$. The following are equivalent.

1. $[g]_L$ contains a t-coordinate of $L$ over $B$.
2. $D$ is attained, and (P) holds.
3. $D$ is attained, and some polynomial maximizer satisfies (P-all).
4. $D$ is attained, and every polynomial maximizer satisfies (P-all).

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them. We use the repair R1 of the report: the check on one maximizer is a check at every index $j \in M(F)$ with $j \ge 2$, and the proof of the direction from 3 to 1 is the top-index peeling.

This statement is not in Lean.

*Proof.* From 1 to 4. By Proposition 9.42.1, part 2, the t-coordinate attains $D$. By Theorem 9.68.1, every polynomial maximizer satisfies (P-all).

From 4 to 2 and from 4 to 3. Since $D$ is attained, there is a polynomial maximizer (Proposition 9.32.3, part 1). A polynomial maximizer that satisfies (P-all) satisfies the condition of (P) at $J(F)$.

From 2 to 1. This is Proposition 9.32.3, part 4.

From 3 to 1. Let $F$ be a polynomial maximizer that satisfies (P-all), so $\mu_F = D$. If $M(F) = \{1\}$, then $F(W)$ is a t-coordinate (Lemma 9.26.10, part 2). Otherwise let $J = J(F) > 1$. By Proposition 9.26.18, part 2, every element of $M(F)$ is a power of $p$. Since $\beta_J(F) \in p\Gamma$, there is $q \in B$ with $\nu(F^{[J]}(W) - q^p) > \beta_J(F)$ (Remark 9.52.6). The top-index peeling gives
$$F_{new} = F - \wp(qX^{J/p}) = F - q^pX^J + qX^{J/p},$$
and $F_{new}(W) = F(W) - \wp(qW^{J/p}) \in [g]_L$. By (Luc), the derivatives of positive order of $F_{new}$ and $F$ agree except at the indices $J$ and $J/p$. At the index $J$, $w_J(F_{new}) > w_J(F) = D$ by the choice of $q$. At the index $J/p$ the added term $q$ has the weight
$$\nu(q) + \tfrac{J}{p}\lambda = \tfrac1p\big(\beta_J(F) + J\lambda\big) = \tfrac{D}{p} > D,$$
since $D < 0$. So if $J/p \in M(F)$, then $\beta_{J/p}(F_{new}) = \beta_{J/p}(F)$, and if $J/p \notin M(F)$, then $w_{J/p}(F_{new}) > D$. So $\beta_i(F_{new}) = \beta_i(F)$ for every $i \in M(F) \setminus \{J\}$, and all other weights of $F_{new}$ are greater than $D$.

The case $M(F) = \{J\}$ cannot occur. Indeed, then every weight of $F_{new}$ is greater than $D$. If $F_{new}$ is not constant, Proposition 9.26.6 gives $\operatorname{dist}(F_{new}(W), B) = \mu_{F_{new}} > D$, against the definition of $D$. If $F_{new}$ is constant, the class meets $B$, and $D = \infty$ by Proposition 9.32.3, part 2. Both contradict $D < 0$.

So $M(F) \setminus \{J\}$ is not empty, $\mu_{F_{new}} = D$, $M(F_{new}) = M(F) \setminus \{J\}$, and $F_{new}$ is again a polynomial maximizer that satisfies (P-all). We repeat. The largest element of $M$ falls at each step, and $M$ never becomes a single index greater than $1$. So after at most $\log_pJ$ steps we reach a polynomial maximizer with $M = \{1\}$. It gives a t-coordinate in the class by Lemma 9.26.10, part 2. $\square$

At $D < 0$, one polynomial maximizer $F$ with $\beta_j(F) \notin p\Gamma$ for some $j \in M(F)$ with $j \ge 2$ certifies that the class contains no t-coordinate of $L$ over $B$. This extends Remark 9.52.6, part 2, from $\lambda \in \Gamma$ to every $\lambda$. The certificate needs $D < 0$, because Theorem 9.68.1 does. At $D = 0$ the criterion is Corollary 9.52.5: a t-coordinate exists if and only if $D$ is attained and $\lambda \in \Gamma$.

**Corollary 9.68.3 (the open cell of (Dom)).** Let $(B, N_2, W)$ be a standard frame of a balanced defect step $\wp(\theta) = g$ with $s_g < 0$, and let $z$ be the partner with $B_z = B$. If some polynomial maximizer $F$ has $\beta_j(F) \notin p\Gamma$ for some $j \in M(F)$ with $j \ge 2$, then $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B$, and (Alt3) fails with the partner $z$. In particular, in the cell of Question 9.52.20, part 2 ($\lambda \notin \Gamma$, a polynomial maximizer in (Dom) at an index $p^s$ with $s \ge 2$, and (P) failing), the class contains no t-coordinate of $N_2$ over $B$. So the answer to Question 9.52.20, part 2, is no.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them. We use the repair R3 of the report: the corollary excludes only the partner $z$ with $B_z = B$ of the frame of the cell.

This statement is not in Lean.

*Proof.* In (Bal), $D_B(g) = s_g < 0$. A t-coordinate in the class would make every polynomial maximizer satisfy (P-all) by Theorem 9.68.1. So there is none, and Lemma 9.32.2, part 4, gives that (Alt3) fails with $z$. If (P) fails, some polynomial maximizer $F$ with $J(F) > 1$ has $\beta_{J(F)}(F) \notin p\Gamma$, and the first part applies. $\square$

So a step in this cell has no partner $z$ with $B_z = B$ in the frame of the cell. Such a step needs the other standard partner or a nonstandard partner (Section 9.43). The other standard partner is not excluded: Theorem 9.40.3, part 5, does not exclude it.

**Corollary 9.68.4 (attainment decides the partner).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$, let $(B, N_2, W)$ be a standard frame, and let $z$ be the partner with $B_z = B$.

1. If $D_B(g) < 0$, then (Alt3) holds with the partner $z$ if and only if $D_B(g)$ is attained and some (equivalently, every) polynomial maximizer $F$ has $\beta_j(F) \in p\Gamma$ for every $j \in M(F)$ with $j \ge 2$.
2. If $D_B(g) = 0$, then (Alt3) holds with the partner $z$ if and only if $D_B(g)$ is attained and $\lambda \in \Gamma$.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them. We use the repair R1 of the report: part 1 asks for a check at every index $j \in M(F)$ with $j \ge 2$, not only at $J(F)$.

This statement is not in Lean.

*Proof.* The class of a defect step is a defect class (Lemma 9.28.2, and Lemma 9.28.1, part 3, over $N_2$). Part 1 is Corollary 9.68.2 with Lemma 9.32.2, part 4. Part 2 is Corollary 9.52.7. $\square$

In (Bal), $D_B(g) = s_g \le 0$. So Proposition 9.52.19 holds with no exceptional cell. The partner question in (Bal) is the attainment question in the standard frame, together with an all-index check on one polynomial maximizer. One maximizer that fails the check at some index excludes the partner.

The same tool applies to the nonstandard partners of Section 9.43.

**Corollary 9.68.5 (a necessary condition for a nonstandard partner in (D-aa)).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ whose class meets $V_1$ and $V_2$, with an element of the nine term family in (D-aa). Let $z \in N_2$ have the independent standard complement $w = t_k$, $k \in \{1, 2\}$, assume that $z$ is a partner, and let $(E_z, N_2, W)$ be a frame. Then (P) holds in this frame: every polynomial maximizer $F \in E_z[X]$ of $[g]_{N_2}$ has $\beta_j(F) \in p\Gamma$ for every $j \in M(F)$ with $j \ge 2$.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* In (D-aa), $t_k$ is not a partner (Proposition 9.40.12, part 1). So Proposition 9.43.7, part 3, gives $D_{E_z}(g) = s_g$, attained by a t-coordinate of $N_2$ over $E_z$ in the class. By Proposition 9.40.12, part 2, $s_g = \chi_1$, and $\chi_1 < 0$ since $\mathcal{F}_1$ has an attained obstruction (Proposition 9.40.12, part 4). The frame supremum $D_{E_z}(g)$ depends on the class and on $E_z$, not on the coordinate $W$. So Theorem 9.68.1 applies in the frame $(E_z, N_2, W)$. $\square$

This adds a condition to the coset test $s_g - d_w \in \Gamma$ of Proposition 9.43.7, part 3. It does not decide Question 9.43.12.

### Part B. Attainment for a representative of degree at most $p$

For a representative of degree at most $p$, the cases of Theorem 9.35.4 decide attainment. The only case without attainment is the unattained obstruction of Theorem 9.32.19, part 2.

**Proposition 9.68.6 (attainment in degree at most $p$).** Let $(B, L, W)$ be a frame, let $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$, and put $D = D_B(g)$. Use the numbers of Definition 9.35.1 and the cases of Theorem 9.35.4.

1. Let the representative be in case (0) with $\vartheta + a_1 \ne 0$, or in case (i). If $D < \infty$, then $D = \xi \le 0$, and $D$ is attained by a t-coordinate of $L$ over $B$ in $[g]_L$.
2. In case (0) with $\vartheta + a_1 = 0$, in case (ii), and in case (i) with $\xi > 0$, $D = \infty$.
3. In case (iii), $D \in \{0, \infty\}$. If $D = 0$, it is attained by $a_0 + (cW)^p$ with $c = \vartheta + a_1$, and $[g]_L$ contains no t-coordinate of $L$ over $B$.
4. For an attained obstruction, $D = \chi < 0$ is attained, and $[g]_L$ contains no t-coordinate of $L$ over $B$.
5. For an unattained obstruction, $D = \chi < 0$ is not attained, and $[g]_L$ contains no t-coordinate of $L$ over $B$.

So:

- (a) if $D < \infty$, then $D$ is attained if and only if the representative is not an unattained obstruction;
- (b) if $D = 0$, then $D$ is attained;
- (c) if $D < \infty$, then $[g]_L$ contains a t-coordinate of $L$ over $B$ if and only if the representative is as in part 1.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them. No part needs a hypothesis on the kind of the class.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.35.4, cases (0) and (i), $[g]_L$ contains a t-coordinate $W'$ with $\operatorname{dist}(W', B) = \xi$. If $\xi < 0$, Proposition 9.32.3, part 3, gives $D = \xi$, attained by $W'$. If $\xi \ge 0$ and $D < \infty$, Proposition 9.42.1 gives $D = \operatorname{dist}(W', B) = \xi \le 0$, attained by $W'$.

(2) In each of these cases the class meets $B$ (Theorem 9.35.4, case (0), case (ii), and its last sentence for case (i) with $\xi > 0$). An element of $B$ has the distance $\infty$ to $B$.

(3) In case (iii), Theorem 9.35.4 gives $\nu(c) = \delta$, which is finite, so $c \ne 0$, and $a_0 + (cW)^p \in [g]_L$. Also $c^p = u + a_1^p \in B$. Put $F_c = a_0 + c^pX^p \in B[X]$. By (Luc), the only nonzero derivative of positive order of $F_c$ is $F_c^{[p]} = c^p$. So $\mu_{F_c} = w_p(F_c) = p\delta + p\lambda = \chi = 0$. By Proposition 9.26.6, $\operatorname{dist}(F_c(W), B) = 0$. So $D \ge 0$, and the value $0$ is reached. By Proposition 9.32.3, part 2, $D > 0$ gives $D = \infty$. So $D \in \{0, \infty\}$, and $D = 0$ is attained by $F_c(W)$. For the last claim, take $b_0 = -a_1$, which attains $\delta$. Then $F_{b_0}^{[1]} = a_1 + b_0 = 0$, so $w_1(F_{b_0}) = \infty$. The representative has degree $p$, so $\rho = \infty$. Hence $\chi = 0 \le \min(w_1(F_{b_0}), \rho)$, which is the region (A4) of Theorem 9.38.18 with $\chi = 0$. Theorem 9.42.4, part 3, gives that the class contains no t-coordinate.

(4) By Theorem 9.40.8, part 3, the attained obstruction is the region (A4) with $\chi < 0$. Parts 1 and 2 of that theorem give the claim.

(5) This is Theorem 9.32.19, part 2.

The consequences follow by inspection. Every finite value of $D$ occurs in part 1, 3, 4 or 5, and only part 5 gives a finite $D$ that is not attained. The value $D = 0$ occurs only in parts 1 and 3. A t-coordinate occurs only in part 1. $\square$

The computation of part 3 works in every degree.

**Remark 9.68.7 ((A4) with $\chi = 0$ is attained).** Let $(B, L, W)$ be a frame, and let $F \in B[X]$ be nonconstant, with $\delta$ finite and attained at $b_0 \in B$, in the region (A4) of Theorem 9.38.18 with $\chi = 0$. Put $F_0 = F_{b_0}$. Then $\mu_{F_0} = 0$, $D_B(F(W)) \in \{0, \infty\}$, and if $D_B(F(W)) = 0$, it is attained by $F_0(W)$. This sharpens Theorem 9.42.4, part 3, and the paragraph on (A4) after Theorem 9.38.18.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The lower bound computation at the start of the proof of Theorem 9.40.8 gives $w_p(F_0) = \chi$, $w_1(F_0) \ge \chi$, and $w_i(F_0) = w_i(F) \ge \rho \ge \chi$ for the other $i$. It does not use $\chi < 0$. So $\mu_{F_0} = \chi = 0$, and $F_0$ is not constant. Also $F_0(W) = F(W) - \wp(b_0W) \in [F(W)]_L$. Proposition 9.26.6 gives $\operatorname{dist}(F_0(W), B) = 0$. With Proposition 9.32.3, part 2, $D_B(F(W)) \in \{0, \infty\}$, and the value $0$ is reached at $F_0(W)$. $\square$

The frame supremum depends on the class and the base, not on the coordinate. So attainment over one base excludes the unattained obstruction in every frame over that base.

**Corollary 9.68.8 (attainment excludes an unattained obstruction).** Let $E \subseteq N_2$ be a subfield, and let $g \in N_2$ with $D_E(g) < \infty$ attained. Then for every $W$ such that $(E, N_2, W)$ is a frame, no representative $a_0 + a_1W + uW^p$ of $[g]_{N_2}$ with $a_0, a_1, u \in E$ is an unattained obstruction.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The number $D_E(g)$ is the supremum of $\operatorname{dist}(e, E)$ over $e \in [g]_{N_2}$, so it does not depend on $W$. An unattained obstruction in a frame $(E, N_2, W)$ would make $D_E(g)$ not attained (Theorem 9.32.19, part 2). $\square$

**Remark 9.68.9 (Question 9.56.16 is the attainment question in a candidate frame).** Assume (SHI), and let $\wp(\theta) = g$ be a step in (D-aa).

1. For $E_z \in \{N_1, B_2\}$, the configuration of Question 9.56.16 does not occur.
2. Let $z \in N_2$ have the independent standard complement $t_k$. A frame $(E_z, N_2, W)$ with a representative of $[g]_{N_2}$ of the form $a_0 + a_1W + uW^p$ in the unattained obstruction exists if and only if there is a frame $(E_z, N_2, W)$ in which the class meets $E_z + E_zW + E_zW^p$, while $D_{E_z}(g) = s_g$ is not attained.

So Question 9.56.16 is the attainment question in a candidate frame of a step in (D-aa) whose class meets $E_z + E_zW + E_zW^p$. A positive answer to the attainment question in all candidate frames would answer Question 9.56.16 negatively.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) In (D-aa), both standard frame suprema are attained (Proposition 9.40.12, part 2). Corollary 9.68.8 ends the proof. (2) In (D-aa), $t_k$ is not a partner (Proposition 9.40.12, part 1). So $D_{E_z}(g) = s_g$ by Proposition 9.43.7, part 2, and $s_g \le 0$ is finite. By Proposition 9.68.6, consequence (a), a representative of degree at most $p$ in a frame over $E_z$ is an unattained obstruction exactly when $D_{E_z}(g)$ is not attained. $\square$

At the frame supremum $0$, Proposition 9.68.6 answers Question 9.52.23 for one kind of class.

**Corollary 9.68.10 (the last region of (III) for classes of degree at most $p$).** Let $(B, L, W)$ be a frame with $\lambda \in \Gamma$, and let $g \in L$ with $D_B(g) = 0$. Assume that $[g]_L$ meets $B + BW + BW^p$. Then $D_B(g)$ is attained, by a t-coordinate of $L$ over $B$. So Question 9.52.23 has the answer yes for the classes that also meet $B + BW + BW^p$.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Take a representative $a_0 + a_1W + uW^p$ in the class. Since $\lambda \in \Gamma$, case (iii) of Theorem 9.35.4 is empty (Lemma 9.35.5, part 1). Since $D_B(g) = 0$, parts 2, 4 and 5 of Proposition 9.68.6 do not apply. So part 1 applies, with $\xi = 0$, and it gives the claim. $\square$

The question as posed asks about a class with a polynomial representative in the last region of the table (III). That region contains no polynomial of degree at most $p$ (Proposition 9.52.9). We do not know whether a class that meets $B + BW + BW^p$ can also have a representative in the last region. So the answer yes may be empty for the question as posed.

### Part C. Attainment in the standard frames

Now let both frames be standard. A representative of degree at most $p$ in one frame bounds the number $\xi$ of the other frame. This is the key to the case of classes that meet both $V_1$ and $V_2$.

**Lemma 9.68.11 (the threshold of the other frame).** Let $(t_1, t_2)$ be independent over $h(K_0)$, and assume that $\mathcal{F}_1$ and $\mathcal{F}_2$ are frames. Let
$$G = \sum_{i, j \in \{0, 1, p\}}c_{ij}t_1^it_2^j, \qquad c_{ij} \in h(K_0),$$
be an element of the nine term family. Write $G = a'_0 + a'_1t_1 + u't_1^p$ in $\mathcal{F}_1$ and $G = a''_0 + a''_1t_2 + u''t_2^p$ in $\mathcal{F}_2$, and put $a = c_{1p}$ and $b = c_{p1}$.

1. If $\delta_2$ is finite and not attained in $N_1$, then $\xi_1 < \chi_2$.
2. If $\delta_1$ is finite and not attained in $B_2$, then $\xi_2 < \chi_1$.

No hypothesis on the other frame is needed.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Collecting the powers of $t_1$ and of $t_2$ gives
$$u' = c_{p0} + bt_2 + c_{pp}t_2^p, \qquad a'_1 = c_{10} + c_{11}t_2 + at_2^p, \qquad u'' = c_{0p} + at_1 + c_{pp}t_1^p.$$
Theorem 9.35.20 applies to $u''$, since $\delta_2$ is finite and not attained. It gives $a \ne 0$ and $p\delta_2 = \nu(a) + \lambda_1$. So
$$\chi_2 = p(\delta_2 + \lambda_2) = \nu(a) + \lambda_1 + p\lambda_2.$$
Put $W_1 = u' + a_1'^p$. The Frobenius map is additive, so, as in the proof of Lemma 9.36.5, part 1,
$$W_1 = Q'(t_2), \qquad Q' = (c_{p0} + c_{10}^p) + bX + (c_{pp} + c_{11}^p)X^p + a^pX^{p^2} \in N_1[X].$$
The polynomial $Q'$ is not constant, because $Q'^{[p^2]} = a^p \ne 0$. By (Str) in $\mathcal{F}_2$,
$$\nu(W_1) < \mu_{Q'} \le w_{p^2}(Q') = p\nu(a) + p^2\lambda_2.$$
With $\vartheta_1 = u'^{1/p}$ we have $W_1 = (\vartheta_1 + a'_1)^p$. So $\nu(\vartheta_1 + a'_1) < \nu(a) + p\lambda_2$, and
$$\xi_1 = \nu(\vartheta_1 + a'_1) + \lambda_1 < \nu(a) + \lambda_1 + p\lambda_2 = \chi_2.$$

(2) This is the same proof with $t_1$ and $t_2$ exchanged. Theorem 9.35.20 gives $b \ne 0$ and $p\delta_1 = \nu(b) + \lambda_2$. Then $W_2 = u'' + a_1''^p = Q(t_1)$ with
$$Q = (c_{0p} + c_{01}^p) + aX + (c_{pp} + c_{11}^p)X^p + b^pX^{p^2} \in B_2[X],$$
and (Str) in $\mathcal{F}_1$ gives $\nu(W_2) < p\nu(b) + p^2\lambda_1$. So $\xi_2 < \nu(b) + \lambda_2 + p\lambda_1 = \chi_1$. $\square$

Lemma 9.36.5, part 1, proves $\chi_1 < \chi_2$ under the extra hypothesis $\xi_1 \ge \chi_1$. Lemma 9.68.11 drops this hypothesis and bounds $\xi_1$ instead. Both come from the same inequality, which is also the core of the proof of Theorem 9.35.21.

**Theorem 9.68.12 (an unattained obstruction in one standard frame gives a gap).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ whose class meets $V_1$ and $V_2$, let $G \in [g]_{N_2}$ be an element of the nine term family (Theorem 9.36.4), and assume that $G$ is an unattained obstruction in $\mathcal{F}_2$. Then:

1. In $\mathcal{F}_1$, $G$ is in case (0) with $\vartheta_1 + a'_1 \ne 0$, or in case (i).
2. $s_g = D_{B_2}(g) = \xi_1 < \chi_2 = D_{N_1}(g)$. The frame supremum $D_{B_2}(g)$ is attained by a t-coordinate of $N_2$ over $B_2$, and $D_{N_1}(g)$ is not attained.
3. (Alt3) holds with the partner $t_2$ and fails with the partner $t_1$. The step is not balanced.
4. In $\mathcal{F}_2$ the representative is in the case (Gap) of Theorem 9.56.11.

The same holds with the two frames exchanged.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Theorem 9.32.19, part 2, $D_{N_1}(g) = \chi_2 < 0$, it is not attained, and the class contains no t-coordinate of $N_2$ over $N_1$. So (Alt3) fails with the partner $t_1$ (Lemma 9.32.2, part 4).

By Lemma 9.68.11, part 1, $\xi_1 < \chi_2 < 0$. We place $G$ in Theorem 9.35.4 in the frame $\mathcal{F}_1$.

- Case (ii) has $\xi_1 = \chi_1/p > 0$, case (iii) has $\xi_1 = 0$, and case (0) with $\vartheta_1 + a'_1 = 0$ has $\xi_1 = \infty$. All three contradict $\xi_1 < 0$.
- An unattained obstruction in $\mathcal{F}_1$ is excluded by Lemma 9.36.5, part 2, which is Theorem 9.35.21.
- Suppose that $\mathcal{F}_1$ has an attained obstruction. By Theorem 9.40.8, parts 1 and 3, $D_{B_2}(g) = \chi_1$, and $\chi_1 \le \xi_1$ by the definition of an obstruction. So $D_{B_2}(g) \le \xi_1 < \chi_2 = D_{N_1}(g)$. By Theorem 9.40.3, part 1, $s_g \le D_{B_2}(g) < D_{N_1}(g)$. Then Theorem 9.40.3, part 2, puts a t-coordinate of $N_2$ over $B_2$ in the class. This contradicts Theorem 9.40.8, part 2.

So part 1 holds. By Theorem 9.35.4, the class contains a t-coordinate of $N_2$ over $B_2$ with the distance $\xi_1 < 0$. Proposition 9.32.3, part 3, gives $D_{B_2}(g) = \xi_1$, attained. Then $s_g \le \xi_1 < \chi_2 = D_{N_1}(g)$. Theorem 9.40.3, part 2, gives the partner $t_2$, and part 4 of that theorem, with $s_g < 0$, gives $s_g = D_{B_2}(g)$. Since $D_{N_1}(g) > s_g$, the step is not balanced. This proves parts 2 and 3. Part 4 holds because $s_g < \chi_2 = D_{N_1}(g)$. The exchanged statement has the same proof with Lemma 9.68.11, part 2. $\square$

The branch of the proof with an attained obstruction in $\mathcal{F}_1$ is the configuration (M) of Proposition 9.36.6. The proof excludes it without the condition that (Sm) fails. So it gives a second proof of Theorem 9.40.9. The class supremum is the number $\xi_1$, which we read off the other frame.

**Theorem 9.68.13 (attainment for classes that meet $V_1$ and $V_2$).** Assume (SHI). Let $\wp(\theta) = g$ be a balanced defect step whose class meets $V_1$ and $V_2$. Then $D_{N_1}(g) = D_{B_2}(g) = s_g$ is attained in both standard frames.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The class is a defect class, so $s_g \le 0$ (Lemma 9.28.1, part 3), and both frame suprema are finite. Let $G$ be an element of the nine term family in the class (Theorem 9.36.4). It has degree at most $p$ in each standard frame. If $D_{N_1}(g)$ were not attained, $G$ would be an unattained obstruction in $\mathcal{F}_2$ by Proposition 9.68.6, consequence (a), and Theorem 9.68.12, part 3, would say that the step is not balanced. The same argument with the frames exchanged works for $D_{B_2}(g)$. $\square$

With Corollary 9.68.4 and Proposition 9.68.6, consequence (c), the partner question for these steps is decided by the cases of Theorem 9.35.4: the partner $z$ with $B_z = B$ exists if and only if the frame is in case (0) with $\vartheta + a_1 \ne 0$ or in case (i). This agrees with Proposition 9.40.16, part 4: a step without a standard partner has its nine term elements in (D-aa) or (D-33), so each standard frame has an attained obstruction or is in case (iii).

If the class meets only one of $V_1$ and $V_2$, the argument above has no second frame to use. In $\mathcal{F}_2$ a balanced step then fails attainment exactly in the no gap configuration of Theorem 9.56.11.

**Proposition 9.68.14 (classes that meet $V_2$).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$ with a representative $a_0 + a_1t_2 + ut_2^p$, where $a_0, a_1, u \in N_1$.

1. The following are equivalent.
   - (a) The step is balanced, and $D_{N_1}(g)$ is not attained.
   - (b) The representative is an unattained obstruction in $\mathcal{F}_2$, in the no gap case of Theorem 9.56.11: $s_g = \chi_2$.
2. Assume (a). Then for every $b \in N_1$, with $A = a_0(b)$ and $Y = R_b$:
   - $[A]_{N_1}$ is a defect class of $N_1$, with the supremum $s_A \le \sigma_b$;
   - for every normalization of $[A]_{N_1}$, the condition (R') of Proposition 9.28.45 fails, and the step $\wp(\theta') = A + Y$ is in the case (Res-d) of Proposition 9.28.47;
   - $\mu_A = s_A = \sigma_b$, and this is the supremum of $[R_b]_{N_2}$.

   In particular Question 9.28.43 has a positive answer for all these classes.
3. Under (SHI), (a) does not occur when the class also meets $V_1$.

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them. We use the repair R2 of the report: the proposition decides attainment only in the frame $\mathcal{F}_2$, in which the class meets $V_2$.

This statement is not in Lean.

*Proof.* (1) From (a) to (b). By (Bal), $D_{N_1}(g) = s_g \le 0$, so it is finite, and it is not attained. By Proposition 9.68.6, consequence (a), the representative is an unattained obstruction. Then $D_{N_1}(g) = \chi_2$ by Theorem 9.32.19, part 2, and (Bal) gives $s_g = \chi_2$. This is the no gap case.

From (b) to (a). By Theorem 9.32.19, part 2, $D_{N_1}(g) = \chi_2 = s_g$, and it is not attained. If $D_{B_2}(g) > s_g$, Theorem 9.40.3, part 3, would put a t-coordinate of $N_2$ over $N_1$ in the class, against Theorem 9.32.19, part 2. So $D_{B_2}(g) = s_g$ by Theorem 9.40.3, part 1, and the step is balanced.

(2) Fix $b \in N_1$. Then $A \in N_1$, $Y \in N_2$, and $A + Y = a_0 + a_1t_2 + ut_2^p$ lies in the class. Choose $\theta'$ with $\theta' - \theta \in N_2$ and $\wp(\theta') = A + Y$. This is the same step.

$[A]_{N_1}$ is a defect class. Under (Ind), $N_1$ is henselian with the value group $\Gamma$ and the residue field $k$, and $N_2$ has the value group $\Gamma$. By Lemma 9.28.1, part 3, over $N_1$, the class $[A]_{N_1}$ is trivial, ramified or a defect class. By Theorem 9.56.11, no gap case, $[A]_{N_2}$ is a defect class with the supremum $\sigma_b$. If $[A]_{N_1}$ were trivial, then $0 \in [A]_{N_2}$, and $[A]_{N_2}$ would be trivial. Let $[A]_{N_1}$ be ramified with the largest value $\gamma$, and take $A' \in [A]_{N_1}$ with $\nu(A') = \gamma$. Then $\gamma < 0$ and $\gamma \notin p\Gamma$. For $c \in N_2$, $\nu(\wp(c))$ lies in $p\Gamma$ or is at least $0$ (Lemma 9.28.1, part 4). So $\nu(\wp(c)) \ne \gamma$, and $\nu(A' - \wp(c)) \le \gamma$ for every $c \in N_2$, with equality at $c = 0$. Then the supremum of $[A]_{N_2}$ would be $\gamma$, and it would be attained. Both cases contradict Theorem 9.56.11. So $[A]_{N_1}$ is a defect class. Since $[A]_{N_1} \subseteq [A]_{N_2}$, $s_A \le \sigma_b$.

(R') fails. Fix a normalization of $[A]_{N_1}$. By Lemma 9.28.42, part 3, and the Setting,
$$\mu_A \le s_A \le \sigma_b < \chi_2 = s_g \le 0.$$
Suppose that (R') holds. Then Proposition 9.28.45 gives $F(t_1) \in [g]_{N_2}$ with $F \in B_2[X]$, $M'(F) = \{1\}$ and $\mu'_F = \mu_A$. This is a t-coordinate of $N_2$ over $B_2$ (Lemma 9.26.10, part 2) with the distance $\mu_A$ (Proposition 9.26.6). Since $\mu_A < 0$, Proposition 9.32.3, part 3, gives $D_{B_2}(g) = \mu_A < s_g$. This contradicts Theorem 9.40.3, part 1.

(Res-d) holds. By Proposition 9.28.47, the class $[Y]_{N_2}$ is in (Res-r), (Res-d) or (Y-dom). By Lemma 9.56.8, $[R_b]_{N_2}$ has the supremum $\sigma_b$, and it is not attained. So the class is not ramified, and (Res-r) is excluded. The case (Y-dom) needs $s_Y = \sigma_b < \mu_A$, against $\mu_A \le \sigma_b$. So (Res-d) holds, and $\mu_A = s_Y = \sigma_b$. With $\mu_A \le s_A \le \sigma_b$, the three numbers are equal.

(3) Let the class also meet $V_1$. By Theorem 9.36.4 it contains an element of the nine term family, and Theorem 9.68.13 shows that a balanced step has $D_{N_1}(g)$ attained. So (a) fails. $\square$

For the frame $\mathcal{F}_1$, part 1 holds with the same proof, with Theorem 9.40.3, part 2, in the place of part 3. Part 2 uses Proposition 9.28.45, which is stated for a first level part $A \in N_1$. A form with $N_1$ and $B_2$ exchanged is not stated in this handbook, so part 2 is proved only for $\mathcal{F}_2$.

A near point gives the gap branch. By Theorem 9.56.10, part 1, a near point $b$ in $\mathcal{F}_2$ gives $s_g = \sigma_b < \chi_2 = D_{N_1}(g)$. So the step is not balanced. The examples of Theorem 9.32.21 are in the gap branch too: the class supremum lies below the frame supremum that is not attained. In part (a) there, $s_g = 5 - 5\sqrt2 < 1 - \sqrt2 = D_{N_1}(g)$. In parts (b) and (c), $s_g = 4 - 6\sqrt2 < 2 - 4\sqrt2 = D_{B_2}(g)$.

So a counterexample to the attainment question in a standard frame whose class meets $B + BW + BW^p$ must be a no gap configuration in that frame, and its class must avoid the other $V$ (Theorem 9.68.12). For a class that meets $V_2$ and not $V_1$, the attainment question in $\mathcal{F}_1$ is open with no reduction: no representative of degree at most $p$ is available there, and none of Theorem 9.68.1, Theorem 9.68.12 or Proposition 9.68.14 bounds it.

**Remark 9.68.15 (the cells for classes that meet $B + BW + BW^p$).** Let $(B, N_2, W)$ be a standard frame of a balanced step with $s_g < 0$, assume that the class meets $B + BW + BW^p$, and let $z$ be the partner with $B_z = B$. Then $z$ exists if and only if the representative is in case (0) with $\vartheta + a_1 \ne 0$, or in case (i), of Theorem 9.35.4. In the other cases:

- in case (0) or (i), a polynomial maximizer in (Dom) at an index $p^s$ forces $(p^s - 1)\lambda \in \Gamma$ (Proposition 9.42.19, part 2) and $s_g - p^s\lambda \in p\Gamma$ (Theorem 9.68.1);
- an attained obstruction gives no partner (Theorem 9.40.8);
- an unattained obstruction gives no partner, and it contradicts (Bal) when the class also meets the other $V$ (Theorem 9.68.12).

Status: a result of this project from the OPEN-A research notes, checked by the referee report on them. Since Theorem 9.68.1 covers every cell, the remark is a description and not a needed step.

This statement is not in Lean.

*Proof.* In (Bal), $D_B(g) = s_g < 0$ is finite. Proposition 9.68.6, consequence (c), and Lemma 9.32.2, part 4, give the first claim. The bullets restate the cited results. $\square$

The last remark explains why we expect the no gap configuration to be empty in a standard frame. It is not a proof.

**Remark 9.68.16 (a heuristic on the no gap configuration).** In the no gap case, Proposition 9.68.14, part 2, asks for a whole family of first level defect classes $[a_0(b)]_{N_1}$. They are indexed by $b \in N_1$, and they depend on $t_2$ only through $b$. Each must be in (Res-d) with $\mu_A = s_A = \sigma_b = p(\delta_2 + \nu(t_2 - b))$, and these numbers increase to $\chi_2$ as $b$ approaches $t_2$. So the family would have to follow the approximation type of $t_2$. But in a standard frame the suprema of first level classes are governed by $t_1$ alone (Lemma 9.28.42 and Theorem 4.4.4). It is hard to see how they could follow $t_2$. So we expect that the no gap case does not occur in a standard frame, and hence that the attainment question has a positive answer in every standard frame $(B, N_2, W)$ whose class meets $B + BW + BW^p$. Example 9.56.15 shows that the value arithmetic alone does not exclude the no gap case.

Status: a heuristic of this project from the OPEN-A research notes, labelled as a heuristic by the referee report on them. We use the repair R2 of the report: the expectation is stated per standard frame, for classes that meet $B + BW + BW^p$. The remark enters no proof.

This statement is not in Lean.

### What stays open

1. The attainment question in a standard frame $(B, N_2, W)$ whose class does not meet $B + BW + BW^p$. This includes (Dom) with $D_B > \rho$, the region (c) of Theorem 9.36.13 with $\rho < s_g$, the boundary $\rho = \chi$ (Question 9.52.22), and the last region of the table (III) (Question 9.52.23).
2. The no gap configuration of Theorem 9.56.11 in a standard frame. It is the only possible failure of attainment in a standard frame whose class meets $B + BW + BW^p$ (Proposition 9.68.14 and Theorem 9.68.12).
3. The attainment question in candidate frames, and so Question 9.56.16 (Remark 9.68.9).
4. Part 2 of Proposition 9.68.14 for the frame $\mathcal{F}_1$. It needs a form of Proposition 9.28.45 with $N_1$ and $B_2$ exchanged.
5. Whether the greedy peeling reaches a maximizer (Question 9.52.21). The partner question does not need it.

### Exercises

1. In Step 3 of the proof of Theorem 9.68.1, the inequality $D/p > D$ is used. Show that it holds exactly when $D < 0$. Then explain why the proof gives nothing at $D = 0$, and compare with Remark 9.52.6, part 3. *Hint:* at $D = 0$ the bound $w_i(C) \ge D/p$ does not give $w_i(C) > D$.
2. Check the first of the three checks after Theorem 9.68.1. Show that $F'(t_1) - t_1 = \wp(-bt_1)$ in Example 9.42.18, compute $w_1(-bX)$, and show that $w_p(F') = p\,w_1(-bX)$. *Hint:* $\nu(b) = p - 1$ and $\lambda_1 = -p$.
3. Let $J = p^r$ with $r \ge 1$ and $q \in B$. Show that the derivatives of positive order of $q^pX^J - qX^{J/p}$ vanish except at the indices $J$ and $J/p$. *Hint:* use (Luc) for $X^J$ and for $X^{J/p}$.
4. In the proof of Corollary 9.68.2 let $M(F) = \{1, p\}$ and $\beta_p(F) \in p\Gamma$. Show that one peeling step gives a t-coordinate. *Hint:* $M(F_{new}) = \{1\}$, and use Lemma 9.26.10, part 2.
5. Show directly that case (iii) of Theorem 9.35.4 forces $\lambda \notin \Gamma$. *Hint:* $\delta$ is attained at $-a_1$, so $p\delta = \nu(u + a_1^p) \in \Gamma$. If $p\delta \in p\Gamma$, use that $k$ is algebraically closed to find $b \in B$ with $\nu(\vartheta - b) > \delta$. Then use $\chi = 0$.
6. Prove consequence (b) of Proposition 9.68.6 from the five parts. *Hint:* list the parts in which $D$ can be $0$.
7. In Lemma 9.68.11, show that $(\vartheta_1 + a'_1)^p = u' + a_1'^p$ and that $u' + a_1'^p = Q'(t_2)$. *Hint:* the Frobenius map is additive, and $t_2^{p^2}$ comes from $(at_2^p)^p$.
8. Check the numbers after Proposition 9.68.14: show that $5 - 5\sqrt2 < 1 - \sqrt2$ and $4 - 6\sqrt2 < 2 - 4\sqrt2$. *Hint:* both reduce to $\sqrt2 > 1$.

### What this section does not prove

1. It does not answer the attainment question in general. It answers it for balanced steps whose class meets $V_1$ and $V_2$ (Theorem 9.68.13), and it reduces it to the no gap configuration in a standard frame whose class meets $B + BW + BW^p$.
2. It does not exclude the no gap configuration of Theorem 9.56.11. Remark 9.68.16 is a heuristic.
3. It does not find a nonstandard partner, or the other standard partner, for a step in the cell of (Dom) with (P) failing. Corollary 9.68.3 excludes only the partner $z$ with $B_z = B$.
4. It does not decide Question 9.43.12. Corollary 9.68.5 is a necessary condition only.
5. It does not decide Question 9.52.23 for classes that do not meet $B + BW + BW^p$, and it does not show that the answer of Corollary 9.68.10 is not empty.
6. No statement of this section is in Lean.

### The next step

The proved part is this. At a negative frame supremum, a t-coordinate in the class forces the all-index tie condition on every polynomial maximizer (Theorem 9.68.1). So attainment, with a check on one maximizer, decides the partner $z$ with $B_z = B$ in every cell of a balanced step (Corollary 9.68.4), and the open cell of (Dom) has no such partner (Corollary 9.68.3). For classes of degree at most $p$, only the unattained obstruction fails attainment (Proposition 9.68.6). In the standard frames, an unattained obstruction in one frame gives a gap when the class meets both $V_1$ and $V_2$ (Theorem 9.68.12), so these balanced steps have both frame suprema attained (Theorem 9.68.13).

So the next step is the no gap configuration in a standard frame. Proposition 9.68.14, part 2, describes it through first level defect classes in (Res-d), and Remark 9.68.16 says why we expect it to be empty. The other next step is attainment in a standard frame whose class has no representative of degree at most $p$.

### Status

- Theorem 9.68.1, Corollaries 9.68.2 to 9.68.5, Proposition 9.68.6, Remark 9.68.7, Corollary 9.68.8, Remark 9.68.9, Corollary 9.68.10, Lemma 9.68.11, Theorems 9.68.12 and 9.68.13, Proposition 9.68.14 and Remarks 9.68.15 and 9.68.16 come from the OPEN-A research notes. A referee report checked the notes. It found every result correct. It found the wording of the check on one maximizer too weak, the scope of the reduction to the no gap configuration too wide, and the claim that the open cell of (Dom) needs a nonstandard partner too strong.
- The section uses the repairs of the report that concern the handbook. R1: the check on one maximizer is at every index $j \in M(F)$ with $j \ge 2$ (Corollaries 9.68.2 and 9.68.4), and the certificate after Corollary 9.68.2 holds at $D < 0$ only. R2: the attainment question is stated per standard frame (Proposition 9.68.14, the paragraph after it, Remark 9.68.16 and What stays open). R3: the open cell of (Dom) has no partner $z$ with $B_z = B$, and it may have the other standard partner (Corollary 9.68.3). R5: the out of date statements of Sections 9.38, 9.42 and 9.52 now point to this section. The repair R4 concerns notes outside the handbook.
- Status notes added to earlier sections: Remark 9.52.6, part 2, Proposition 9.52.19, Question 9.52.20, the paragraphs after Proposition 9.52.19 and Question 9.52.22, the evidence for Question 9.52.23, and the closing lists of Section 9.52; Theorem 9.42.4, part 3, Proposition 9.42.19, part 2, and the closing lists of Section 9.42; the paragraph on (A4) and the closing list of Section 9.38; Question 9.28.43; Question 9.56.16.
- Left out: the script of the notes, which checks Example 9.42.18 and the numbers of Theorem 9.32.21; no proof rests on it. Also left out: the effect of the results on the proof tree of the notes, and the list of out of date statements in the notes, which this section turns into the status notes above.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is that two representatives of one class differ by an Artin-Schreier term $C^p - C$ plus a small error. At a negative frame supremum the $p$-th power $C^p$ is the only part that can reach the supremum at an index above $1$, and its values lie in $p\Gamma$. This turns the tie hypothesis from a sufficient condition into a criterion. The second is that a representative of degree at most $p$ in one standard frame bounds the number $\xi$ of the other frame. So an unattained obstruction in one frame forces a t-coordinate with a smaller distance in the other frame, and with the gap lemma the step is not balanced.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their limits, through Lemma 9.26.10 (Lemmas 4.5.8 and 4.5.11 over a base), in Theorem 9.68.1 and Corollary 9.68.2.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Definition 9.26.2 and Proposition 9.26.6, in Theorem 9.68.1, Proposition 9.68.6 and Remark 9.68.16.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier classes over a henselian base and their kinds, through Lemma 9.28.1, in Corollary 9.68.4, Theorem 9.68.13 and Proposition 9.68.14.
