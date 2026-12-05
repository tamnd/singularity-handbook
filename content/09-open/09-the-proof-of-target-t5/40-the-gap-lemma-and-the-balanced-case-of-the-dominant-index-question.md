---
title: "The gap lemma and the balanced case of the dominant index question"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The gap lemma and the balanced case of the dominant index question

Section 9.38 left open two configurations at degree at most $p$, $(M\beta)$ and $(D\beta\beta)$, and several cells of the tables of Theorem 9.38.18. In each of them we ask the same question. Does a defect step $\wp(\theta) = g$ over $N_2$ satisfy (Alt3) with some partner? The earlier sections mostly look at one standard frame at a time. This section compares the two standard frames through one number: the supremum $s_g$ of the values of the elements of the class $[g]_{N_2}$.

The main tool is the gap lemma (Theorem 9.40.3). The class supremum $s_g$ is at most each of the two frame suprema $D_{N_1}(g)$ and $D_{B_2}(g)$. If it is strictly smaller than one of them, then (Alt3) holds with a standard partner. So a defect step can fail (Alt3) with both standard partners only in the balanced case (Bal), where the three numbers are equal (Definition 9.40.2). The gap lemma uses only two hypotheses: the pair $(t_1, t_2)$ is independent over $h(K_0)$, and $N_2/K_0$ is immediate. It uses no bound on the degree and no Setting H.

The second tool settles the attained obstruction. Let a representative lie in the region (A4) of Theorem 9.38.18 with $\chi < 0$. Then $D_B = \chi$, the supremum is attained, and the class contains no t-coordinate (Theorem 9.40.8). This holds in every degree and for every $\lambda$. So it removes the hypothesis $\lambda \in \Gamma$ from Theorem 9.35.3, part 2, and the parity condition from Proposition 9.38.8. Two simple facts give this. The distance of a t-coordinate lies in $\lambda + \Gamma$ (Lemma 9.40.5), and this forces the parity condition (Lemma 9.40.6).

The two tools together give the main result of the section. The configuration (M) of Proposition 9.36.6, and so $(M\beta)$, is empty for every prime $p$ (Theorem 9.40.9). In the configuration (D), the mixed part is empty (Proposition 9.40.11). If (Alt3) fails with both standard partners in (D), then the step is balanced, and it lies in one of two small sets (Corollary 9.40.14). The same reduction holds for every cell of the tables that stays open (Proposition 9.40.16). So the single condition (Bal) is now the target, both for a proof and for a counterexample.

The section has six parts. Part A proves two facts on an attained distance. Part B proves the gap lemma. Part C treats the attained obstruction in every degree. Part D treats the configurations (M) and (D). Part E reads the open cells of the tables at the level of a step. Part F compares the results with the Lean statement of the generator step.

The section does not decide (Bal). It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.26, 9.28, 9.32, 9.35, 9.36 and 9.38. The field $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$, the weights $w_i(P) = \beta_i(P) + i\lambda$, the numbers $\mu_P$, the sets $M(P)$, the indices $J(P)$, the frame suprema $D_B(g)$, maximizers and polynomial maximizers are as in Definition 9.32.1. A constant polynomial has $\mu = \infty$, and $w_i(P) = \infty$ when $P^{[i]} = 0$. For a defect step $\wp(\theta) = g$ over $N_2$ and $z \in \{t_1, t_2\}$, (Alt3) *with the partner* $z$ and the field $B_z$ are as in Definition 9.32.1, part 4. So $B_{t_1} = N_1$ and $B_{t_2} = B_2$. By Lemma 9.32.2, part 4, (Alt3) holds with the partner $z$ if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_z$.

We use two standing hypotheses.

- (Ind) The pair $(t_1, t_2)$ is independent over $h(K_0)$ (Definition 9.28.38), and $N_2/K_0$ is immediate.
- (SHI) Setting H holds, and $(t_1, t_2)$ is independent over $h(K_0)$.

In Setting H every field between $K_0$ and $H$ has the value group $\Gamma$ and the residue field $k$, so $N_2/K_0$ is immediate. So (SHI) implies (Ind). Section 9.38 works in (SHI).

Assume (Ind). Then $N_1$, $B_2$ and $N_2$ are henselian, they contain $h(K_0)$, and they have the value group $\Gamma$ and the residue field $k$. So Lemmas 9.28.1 and 9.28.2 apply over each of them. The two standard frames are
$$\mathcal{F}_1 = (B_2, N_2, t_1), \quad \lambda_1 = \operatorname{dist}(t_1, B_2), \qquad \mathcal{F}_2 = (N_1, N_2, t_2), \quad \lambda_2 = \operatorname{dist}(t_2, N_1).$$
For $\mathcal{F}_1$ this is the paragraph before Lemma 9.28.42, which uses Lemma 9.28.39. By Lemma 9.28.39 and the condition (H) of Definition 9.28.38,
$$\lambda_1 = \operatorname{dist}(t_1, h(K_0)), \qquad \lambda_2 = \operatorname{dist}(t_2, h(K_0)),$$
and both are finite. In Setting H this is the fact (Acc) of Section 9.38.

The class supremum. Let $\wp(\theta) = g$ be a defect step over $N_2$. We write $s_g$ for the supremum of $\nu(e)$ over $e \in [g]_{N_2}$. By Lemma 9.28.2, $[g]_{N_2}$ is a defect class. By Lemma 9.28.1, part 3, $s_g \le 0$, the supremum is not attained, and each element of the class has a value in $p\Gamma$ below $s_g$. The class supremum, the two frame suprema and the condition (Alt3) with a given partner depend only on the class. So we may replace $g$ by any element of $[g]_{N_2}$, and $\theta$ by the matching element $\theta - c$ with $c \in N_2$.

For a representative $g = a_0 + a_1W + uW^p$ in a frame we use the numbers $\vartheta = u^{1/p}$, $\delta$, $\chi = p(\delta + \lambda)$ and $\xi = \nu(\vartheta + a_1) + \lambda$ of Definition 9.35.1, the cases of Theorem 9.35.4, the attained and unattained obstructions, the condition (Sm), the number $r = p(\delta + \nu(W))$ and the cases $(\alpha)$ and $(\beta)$ of Definition 9.38.4. For a polynomial $F \in B[X]$ of any degree we use the numbers $y$, $U$, $\vartheta$, $\delta$, $\chi$, $\xi$, $\rho$, the polynomials $F_b = F - b^pX^p + bX$ and the condition $(A_L)$ of Definition 9.36.8, the regions (I) to (V) and (A1) to (A4) of Theorem 9.38.18, and the conclusions (T), (Mb) and (Dom) of Definition 9.38.17. When $\delta$ is attained at $b_0 \in B$ we put $F_0 = F_{b_0}$. The nine term family, the sets $V_1$ and $V_2$, and the configurations (M) and (D) are as in Section 9.36. The parity condition is the condition of Proposition 9.38.8:

- $(\mathrm{Par}_\chi)$ $(1 - pj)\chi \notin p\Gamma$ for every $j \ge 1$.

We use these facts from Section 9.38.

- (HD1) $(C^p)^{[i]} = 0$ if $p \nmid i$, and $(C^p)^{[pj]} = (C^{[j]})^p$.
- (W3) If $\nu(z) > 0$, then $\nu(\wp(z)) = \nu(z)$. If $\nu(z) < 0$, then $\nu(\wp(z)) = p\nu(z)$.
- (Imm) Let $L | B$ be immediate and $e \in L \setminus B$. Then $\operatorname{dist}(e, B) > \nu(e)$. In a frame, $\lambda > \nu(W)$.

We also use one elementary fact on distances.

- (Cl) Let $e, e' \in L$ with $\nu(e - e') > \operatorname{dist}(e', B)$. Then $\operatorname{dist}(e, B) = \operatorname{dist}(e', B)$. Indeed, for each $b \in B$ we have $\nu(e' - b) \le \operatorname{dist}(e', B) < \nu(e - e')$, so $\nu(e - b) = \nu(e' - b)$.

### Part A. An attained distance

The first lemma extends Lemma 9.38.1, part 2, from an element $\vartheta$ with $\vartheta^p \in B$ to any element that is algebraic over $L$. Its second part is the form of $(A_L)$ that holds automatically when the distance is attained.

**Lemma 9.40.1 (an attained distance of an algebraic element).** Let $(B, L, W)$ be a frame, and let $\eta \in \tilde\Omega$ be algebraic over $L$. Assume that $\delta = \operatorname{dist}(\eta, B)$ is finite and attained at some $b_0 \in B$.

1. (E2') $\delta \notin \Gamma$. If moreover $\eta^p \in L$, then $p\delta \in \Gamma \setminus p\Gamma$.
2. $(A_L^{att})$ $\nu(\eta - c) \le \delta$ for every $c \in L$.

Status: a result of this project from the research notes p10, checked by the referee report on them. The report notes that part 1 is slightly more general than Lemma 9.38.1, part 2, where $\vartheta^p \in B$.

Lean: the special case $\eta^p \in B$ of part 1 is Lemma 9.38.1, part 2, which is `Singularity.T5FrameNormalization.not_value_of_attained` (tamnd/singularity-lean#1003). The general statement and part 2 are not in Lean.

*Proof.* (1) The field $L$ is henselian, so $\nu$ has exactly one extension to $L(\eta)$. The extension $L(\eta)/L$ is finite, so the residue field of $L(\eta)$ is finite over $k$. Since $k$ is algebraically closed, this residue field is $k$. Assume that $\delta \in \Gamma$. The field $B$ has the value group $\Gamma$, so there is $m \in B$ with $\nu(m) = \delta$. The element $(\eta - b_0)/m$ has the value $0$, so its residue is some $\bar c \in k^\times$. Let $c \in k^\times$ be this element. Since $k \subseteq K_0 \subseteq B$, we have $c \in B$, and
$$\nu\Big(\frac{\eta - b_0}{m} - c\Big) > 0.$$
So $\nu(\eta - (b_0 + cm)) > \delta$, and $b_0 + cm \in B$. This contradicts the definition of $\delta$. So $\delta \notin \Gamma$.

Now let $\eta^p \in L$. Since $\delta$ is finite, $\eta \ne b_0$. So $(\eta - b_0)^p = \eta^p - b_0^p$ is a nonzero element of $L$, and its value $p\delta$ lies in $\Gamma$. If $p\delta = p\gamma$ with $\gamma \in \Gamma$, then $\delta = \gamma \in \Gamma$, which is false. So $p\delta \notin p\Gamma$.

(2) Let $c \in L$ with $\nu(\eta - c) > \delta$. Since $\nu(\eta - b_0) = \delta < \nu(\eta - c)$,
$$\nu(c - b_0) = \nu\big((c - \eta) + (\eta - b_0)\big) = \delta.$$
So $c - b_0$ is a nonzero element of $L$ with the value $\delta$, and $\delta \in \Gamma$. This contradicts part 1. $\square$

The condition $(A_L)$ of Definition 9.36.8 asks $\nu(\vartheta - c) < \delta$ for every $c \in L$. When $\delta$ is attained at $b_0$, this fails for $c = b_0$. So in the attained case the right condition is $(A_L^{att})$, and part 2 says that it always holds. In the proof of Theorem 9.35.3, part 2, the appeal to Lemma 9.32.18 can be replaced by part 2. Above degree $p$ this replacement is needed, because there $\vartheta$ need not be algebraic over $B$. When $\delta$ is not attained, $(A_L)$ can fail (Example 9.36.10), and the lemma does not apply.

### Part B. The gap lemma

The next definition names the case that the gap lemma leaves open.

**Definition 9.40.2 (the balanced case).** Assume (Ind), and let $\wp(\theta) = g$ be a defect step over $N_2$ with the class supremum $s_g$. The step is *balanced*, or satisfies (Bal), if
$$s_g = D_{N_1}(g) = D_{B_2}(g).$$
Here $D_{N_1}(g)$ is the frame supremum in $\mathcal{F}_2$, and $D_{B_2}(g)$ is the frame supremum in $\mathcal{F}_1$. The condition depends only on the class $[g]_{N_2}$.

Status: a definition of this project from the research notes p10, checked by the referee report on them.

This statement is not in Lean.

In (Bal) both frame suprema are as small as they can be: no element of the class is closer to $N_1$, or to $B_2$, than the class supremum allows.

**Theorem 9.40.3 (the gap lemma).** Assume (Ind): the pair $(t_1, t_2)$ is independent over $h(K_0)$, and $N_2/K_0$ is immediate. Let $\wp(\theta) = g$ be a defect step over $N_2$ with the class supremum $s_g$.

1. $s_g \le D_{N_1}(g)$ and $s_g \le D_{B_2}(g)$.
2. Let $s_g < D_{N_1}(g)$. Then there is $A \in N_1$ such that $[A]_{N_1}$ is a defect class, with the supremum $s_A \le s_g$ and, for a normalization, the number $\mu_A \le s_A$. The class $[g]_{N_2}$ contains $F(t_1)$ with $F \in B_2[X]$, $M'(F) = \{1\}$ and $\mu'_F = \mu_A$. So $F(t_1)$ is a t-coordinate of $N_2$ over $B_2$, (Alt3) holds with the partner $t_2$, and (a), (b) and (c) of Theorem 9.28.27 hold.
3. Let $s_g < D_{B_2}(g)$. Then $[g]_{N_2}$ contains $F(t_2)$ with $F \in N_1[X]$ and $M(F) = \{1\}$ in the frame $\mathcal{F}_2$. So $F(t_2)$ is a t-coordinate of $N_2$ over $N_1$, (Alt3) holds with the partner $t_1$, and (a), (b) and (c) of Theorem 9.28.27 hold.
4. In part 2, if $s_g < 0$, then $\mu_A = s_A = s_g = D_{B_2}(g)$, and $F(t_1)$ attains $D_{B_2}(g)$. In part 3, if $s_g < 0$, then $s_g = D_{N_1}(g)$, and $F(t_2)$ attains it.
5. Let $s_g < 0$. Then $s_g = \min(D_{N_1}(g), D_{B_2}(g))$, and exactly one of the following holds:
   - (Bal) $D_{N_1}(g) = D_{B_2}(g) = s_g$;
   - $D_{B_2}(g) = s_g < D_{N_1}(g)$, and (Alt3) holds with the partner $t_2$;
   - $D_{N_1}(g) = s_g < D_{B_2}(g)$, and (Alt3) holds with the partner $t_1$.
6. If (Alt3) fails with the partner $t_1$ and with the partner $t_2$, then (Bal) holds.

Status: a result of this project from the research notes p10, checked by the referee report on them. We use the repair of the report on the hypotheses: the statement names the standing hypothesis that $N_2/K_0$ is immediate, and the remark after the proof explains why the hypotheses of Proposition 9.28.45, case (b), hold.

This statement is not in Lean.

*Proof.* (1) Let $e \in [g]_{N_2}$ and $B \in \{N_1, B_2\}$. Then $\nu(e) = \nu(e - 0) \le \operatorname{dist}(e, B)$, since $0 \in B$. Take the supremum over $e$.

(2) Since $D_{N_1}(g) > s_g$, some $e \in [g]_{N_2}$ has $\operatorname{dist}(e, N_1) > s_g$. So there is $b \in N_1$ with $\nu(e - b) > s_g$. If $e \in N_1$, take $b = e$. Write $e = g - \wp(c_1)$ with $c_1 \in N_2$, and put $\theta_1 = \theta - c_1$, $A = b$ and $Y = e - b$. Then
$$\wp(\theta_1) = e = A + Y, \qquad A \in N_1, \qquad \nu(Y) > s_g.$$
This is a defect step over $N_2$ with the same class as $g$, since $\theta_1 - \theta \in N_2$.

Step 1: the class $[A]_{N_2}$ has the same values as $[g]_{N_2}$. Let $a = A - \wp(c)$ with $c \in N_2$. Then $a + Y = e - \wp(c)$ lies in $[g]_{N_2}$. So $\nu(a + Y) < s_g < \nu(Y)$, and hence $\nu(a) = \nu(a + Y)$. Conversely, every element $e - \wp(c)$ of $[g]_{N_2}$ is $a + Y$ with $a = A - \wp(c) \in [A]_{N_2}$. So $a \mapsto a + Y$ is a bijection of $[A]_{N_2}$ onto $[g]_{N_2}$, and it keeps the values.

Step 2: $[A]_{N_1}$ is a defect class with $s_A \le s_g$. By Step 1, the values of $[A]_{N_2}$ lie in $p\Gamma$, they are finite, and their supremum $s_g$ is not attained. The class $[A]_{N_1}$ is a subset of $[A]_{N_2}$. If it were trivial, $0$ would lie in $[A]_{N_2}$. If it were ramified, it would contain an element of value outside $p\Gamma$ (Lemma 9.28.1, part 3), and this element would lie in $[A]_{N_2}$. Both are impossible. By Lemma 9.28.1, part 3, over $N_1$, the class $[A]_{N_1}$ is a defect class. Its supremum $s_A$ is a supremum over a subset of $[A]_{N_2}$, so $s_A \le s_g$.

Step 3: the hypothesis of Proposition 9.28.45. Since $\lambda_1 < \infty$, $[A]_{N_1}$ has a normalization $(c_0, f_1)$ with a number $\mu_A$ (the paragraph before Lemma 9.28.42). By Lemma 9.28.42, part 3, $\mu_A \le s_A$. So
$$\mu_A \le s_A \le s_g < \nu(Y).$$
This is case (b) of the list after Proposition 9.28.45, with $e = Y \in [Y]_{N_2}$. So (R') holds. Proposition 9.28.45, applied to the step $\wp(\theta_1) = A + Y$, gives $F \in B_2[X]$ with $F(t_1) \in [A + Y]_{N_2} = [g]_{N_2}$, $M'(F) = \{1\}$ and $\mu'_F = \mu_A$. By Proposition 9.28.44, part 1, $F(t_1)$ is a t-coordinate of $N_2$ over $B_2$ with the distance $\mu_A$. By Proposition 9.28.44, part 2, (Alt3) holds with the partner $t_2$. Theorem 9.28.27 gives (a), (b) and (c).

(3) By Lemma 9.28.39, the pair $(t_2, t_1)$ is independent over $h(K_0)$. The exchange of $t_1$ and $t_2$ exchanges $N_1$ and $B_2$, and it keeps $N_2$, the class and $s_g$. So part 2 for the pair $(t_2, t_1)$ is part 3. The exchanged normalization needs $\operatorname{dist}(t_2, h(K_0)) < \infty$, and this distance is $\lambda_2$. Proposition 9.28.45 for the pair $(t_2, t_1)$ gives $F(t_2)$ with $F \in N_1[X]$ and $M(F) = \{1\}$, as in the proof of Proposition 9.38.5. By Lemma 9.26.10, part 2, in the frame $\mathcal{F}_2$, $F(t_2)$ is a t-coordinate of $N_2$ over $N_1$.

(4) In part 2, $F(t_1)$ is a t-coordinate of $N_2$ over $B_2$ in $[g]_{N_2}$ with the distance $\mu_A \le s_g < 0$. Proposition 9.32.3, part 3, in the frame $\mathcal{F}_1$ gives $D_{B_2}(g) = \mu_A$, and $F(t_1)$ is a maximizer. With part 1,
$$s_g \le D_{B_2}(g) = \mu_A \le s_A \le s_g,$$
so all these numbers are equal. Part 3 is the same after the exchange.

(5) Let $s_g < 0$. If $D_{N_1}(g) > s_g$ and $D_{B_2}(g) > s_g$, then part 2 applies, and part 4 gives $D_{B_2}(g) = s_g$, a contradiction. So one of the two suprema is $s_g$, and by part 1 it is the minimum. The three cases are the three possible positions of the strict inequality, and parts 2 and 3 give the partners.

(6) If (Alt3) fails with the partner $t_2$, part 2 gives $D_{N_1}(g) \le s_g$. If it fails with the partner $t_1$, part 3 gives $D_{B_2}(g) \le s_g$. Part 1 gives the equalities. $\square$

What the proof uses. The proof uses only the independence of $(t_1, t_2)$ over $h(K_0)$ and the immediacy of $N_2/K_0$. It uses no bound on the degree of a representative, no case of Theorem 9.35.4, and no part of Setting H. The immediacy is used in three places. It makes $\mathcal{F}_1$ and $\mathcal{F}_2$ frames. It gives $N_1$ and $N_2$ the value group $\Gamma$ and the residue field $k$, so that Lemma 9.28.1 applies over them. And it gives the normalization of $[A]_{N_1}$, through Proposition 4.5.12 over the monomial base $h(K_0)$. The proof of Proposition 4.5.12 uses a Hahn embedding over that base, but this is internal to the proof and is not a hypothesis on $N_2$. Proposition 9.28.45 itself assumes only independence and a defect step over $N_2$. The equivalence of (a), (b) and (c) in Theorem 9.28.27 holds without Setting H.

Part 4 also gives $\mu_A = s_A$ for the element $A$ of the proof. This agrees with Proposition 9.35.8. Remark 9.49.10 shows that $\mu_A = s_A = s_g$ in part 2 also when $s_g = 0$, for each normalization, and that then $D_{B_2}(g) \in \{0, \infty\}$.

**Remark 9.40.4 (the gap lemma on the examples of the handbook).**

1. Take the data of Theorem 9.28.23, with $g = t_1 + \kappa_0t_2^p$. The pair $(t_1, t_2)$ is independent over $h(K_0)$ (Theorem 9.28.41, part 1, with $n_0 = 1$). By Proposition 9.28.16, $s_g = -p$. In $\mathcal{F}_1$ the element $g$ itself is a t-coordinate of $N_2$ over $B_2$ with the distance $\operatorname{dist}(t_1, B_2) = \lambda_1 = -p$, because $\kappa_0t_2^p \in B_2$. So $D_{B_2}(g) = -p = s_g$ by Proposition 9.32.3, part 3, and part 3 of the gap lemma does not apply. This agrees with Theorem 9.28.19, part 1: no element of the class is $f_1(t_2)$ with $M(f_1) = \{1\}$. On the other hand $\nu(t_2) = 0$, so $\operatorname{dist}(g, N_1) \ge \nu(g - t_1) = \nu(\kappa_0)$, and $\nu(\kappa_0) > -p$ (the proof of Theorem 9.28.23). So $s_g < D_{N_1}(g)$, and part 2 gives the partner $t_2$. This is Theorem 9.28.23, part 4.
2. Take the data of Theorem 9.32.21. In (a), $s_g = 5 - 5\sqrt2 < 1 - \sqrt2 = D_{N_1}(g)$, and (Alt3) holds with the partner $t_2$. In (b), $s_{g'} = 4 - 6\sqrt2 < 2 - 4\sqrt2 = D_{B_2}(g')$, and (Alt3) holds with the partner $t_1$. In (c), $s = 4 - 6\sqrt2 < 2 - 4\sqrt2 = D_{B_2}(g + g')$, and part 4 predicts $D_{N_1}(g + g') = s$, attained. This is what Theorem 9.32.21 (c) states. We do not check (Ind) for the data of Example 3.60.37 here. So item 2 is a check of consistency, not an application.

Status: a check of this project from the research notes p10, checked by the referee report on them. The report recomputed all the numbers with exact arithmetic in $\mathbb{Q}(\sqrt2)$.

This statement is not in Lean.

### Part C. The attained obstruction in every degree

We first show that the distance of a t-coordinate is tied to the distance of the coordinate of the frame.

**Lemma 9.40.5 (distances of t-coordinates).** Let $(B, L, W)$ be a frame with $\lambda = \operatorname{dist}(W, B)$, and let $W'$ be a t-coordinate of $L$ over $B$ with $\mu' = \operatorname{dist}(W', B)$. Then $\mu' - \lambda \in \Gamma$.

Status: a result of this project from the research notes p10, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 9.26.10, part 3, Lemma 4.5.11 holds for the two t-coordinates $W$ and $W'$ of $L$ over $B$. It gives $\varepsilon$ such that every $f \in B[X]$ with $\nu(W' - f(W)) > \varepsilon$ has $M_W(f) = \{1\}$ and $\beta_1(f) + \lambda = \mu'$. Such an $f$ exists by Lemma 4.5.8 over $B$ (Lemma 9.26.10, part 1). Then $\beta_1(f) = \mu' - \lambda$ is finite. So $f^{[1]}(W)$ is a nonzero element of $L$, and its value $\beta_1(f)$ lies in $\Gamma$. $\square$

Next we show that the parity condition is automatic in the situation of an attained obstruction with a t-coordinate.

**Lemma 9.40.6 (the parity condition is automatic).** Let $\delta$ and $\lambda$ be real numbers, and put $\chi = p\delta + p\lambda$. Assume that $p\delta \in \Gamma \setminus p\Gamma$ and $(p - 1)\lambda \in \Gamma$. Then $(\mathrm{Par}_\chi)$ holds.

Status: a result of this project from the research notes p10, checked by the referee report on them. The report checked it independently on random data for $p \le 13$.

This statement is not in Lean.

*Proof.* Suppose that $(1 - pj)\chi \in p\Gamma$ for some $j \ge 1$. Since $(1 - pj)p\delta \in \Gamma$, also
$$(1 - pj)p\lambda = (1 - pj)\chi - (1 - pj)p\delta \in \Gamma.$$
The class of $\lambda$ in $\mathbb{R}/\Gamma$ has a finite order $d$, because $(p - 1)\lambda \in \Gamma$, and $d$ divides $p - 1$. So $p \nmid d$. Since $d$ divides $(1 - pj)p$, it divides $1 - pj$. So $(1 - pj)\lambda \in \Gamma$, and $(1 - pj)p\lambda \in p\Gamma$. Hence
$$(1 - pj)p\delta = (1 - pj)\chi - (1 - pj)p\lambda \in p\Gamma.$$
But $(1 - pj)p\delta = p\delta - p(jp\delta)$, and $jp\delta \in \Gamma$. So $p\delta \in p\Gamma$, a contradiction. $\square$

The hypothesis on $(p - 1)\lambda$ cannot be dropped.

**Example 9.40.7 (the parity condition can fail).** Let $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, let $p$ be any prime, and put
$$\delta = \frac1p, \qquad \lambda = \frac{3p - 1}{p(1 - 2p)}, \qquad \chi = p(\delta + \lambda) = \frac{p}{1 - 2p}.$$
Then $p\delta = 1 \in \Gamma \setminus p\Gamma$, and $(1 - 2p)\chi = p \in p\Gamma$. So $(\mathrm{Par}_\chi)$ fails for $j = 2$. Here
$$(p - 1)\lambda = \frac{(p - 1)(3p - 1)}{p(1 - 2p)}$$
is rational, and it is not an integer, because $p$ divides neither $p - 1$ nor $3p - 1$. Since $\Gamma \cap \mathbb{Q} = \mathbb{Z}$, $(p - 1)\lambda \notin \Gamma$. This example is on numbers only. We do not claim a frame with these values.

Status: a result of this project from the research notes p10, checked by the referee report on them.

This statement is not in Lean.

Now the main result of this part. It treats every degree, and it needs no hypothesis on $\lambda$.

**Theorem 9.40.8 (the attained obstruction in every degree).** Let $(B, L, W)$ be a frame with $\lambda = \operatorname{dist}(W, B)$, and let $F \in B[X]$ be nonconstant, with the numbers of Definition 9.36.8. Assume that $\delta$ is finite and attained at $b_0 \in B$, put $F_0 = F_{b_0}$, and assume the region (A4) of Theorem 9.38.18 with $\chi < 0$:
$$\chi \le w_1(F_0), \qquad \chi \le \rho, \qquad \chi < 0.$$

1. $D_B(F(W)) = \chi$, it is attained by $F_0(W)$, and $p \in M(F_0)$.
2. $[F(W)]_L$ contains no t-coordinate of $L$ over $B$, and no $V$ with $L = B(V)^h$.
3. For $F = a_0 + a_1X + uX^p$, the region (A4) with $\chi < 0$ is the attained obstruction of Definition 9.35.1, part 2. So part 2 is Theorem 9.35.3, part 2, without the hypothesis $\lambda \in \Gamma$, and Proposition 9.38.8 without the hypothesis $(\mathrm{Par}_\chi)$.

The tie $\rho = \chi$ is included.

Status: a result of this project from the research notes p10, checked by the referee report on them. The report checked the three cases of the upper bound, the use of the parity condition in the proof of Proposition 9.32.3, part 3, and the equivalence in part 3.

This statement is not in Lean. For $F$ of degree $p$, the value $D_B = \chi$ in part 1 is Theorem 9.35.3, part 2, whose Lean form is described in Section 9.35.

*Proof.* The normalization. Since $F_0(W) = F(W) - \wp(b_0W)$, $F_0(W) \in [F(W)]_L$. The Hasse derivatives of $X^p$ of the orders $1$ to $p - 1$ vanish, and those of $X$ of the orders $i \ge 2$ vanish. So $F_0^{[i]} = F^{[i]}$ for $i \notin \{1, p\}$, and $F_0^{[p]} = F^{[p]} - b_0^p$. Put $\vartheta_0 = \vartheta - b_0$. Then
$$F_0^{[p]}(W) = U - b_0^p = \vartheta_0^p, \qquad \nu(\vartheta_0) = \delta, \qquad w_p(F_0) = p\delta + p\lambda = \chi,$$
and $w_i(F_0) = w_i(F) \ge \rho$ for $i \notin \{1, p\}$. The element $\vartheta_0$ is algebraic over $L$, $\vartheta_0^p \in L$, and $\operatorname{dist}(\vartheta_0, B) = \delta$ is attained at $0$. By Lemma 9.40.1, $\delta \notin \Gamma$, $p\delta \in \Gamma \setminus p\Gamma$, and
$$\nu(\vartheta_0 - c) \le \delta \quad \text{for every } c \in L. \tag{$*$}$$

(1) The lower bound. The weights of $F_0$ are $w_1(F_0) \ge \chi$, $w_p(F_0) = \chi$, and $w_i(F_0) \ge \rho \ge \chi$ for the other $i$. So $\mu_{F_0} = \chi$ and $p \in M(F_0)$. By Proposition 9.26.6, $\operatorname{dist}(F_0(W), B) = \chi$. So $D_B(F(W)) \ge \chi$.

The upper bound. Let $e = F_0(W) + \wp(c)$ with $c \in L$ be an element of the class, and let $\Lambda > 0$ be a real number. By Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B$), there is $C \in B[X]$ with $\nu(c - C(W)) > \Lambda$. Put $P = F_0 + C^p - C$. Then $e - P(W) = \wp(c - C(W))$, so $\nu(e - P(W)) > \Lambda$ by (W3).

Suppose that $w_i(P) > \chi$ for every $i \ge 1$. We first show that $w_p(C) > \chi$ and $w_1(C) \ge \chi$.

- If $C$ is constant or $\mu_C \ge 0$, then $w_1(C), w_p(C) \ge 0 > \chi$.
- Let $\mu_C < 0$ and $h = J(C) \ge 2$. By (HD1), $P^{[ph]} = F_0^{[ph]} + (C^{[h]})^p - C^{[ph]}$. The middle term has the weight $pw_h(C) = p\mu_C$ at the index $ph$. The last term has the weight $w_{ph}(C) \ge \mu_C > p\mu_C$. Since $ph \ge 2p$, the index $ph$ is not in $\{1, p\}$, so the first term has the weight $w_{ph}(F_0) \ge \rho \ge \chi$. If $p\mu_C < \chi$, the middle term is the unique term of least weight, and $w_{ph}(P) = p\mu_C < \chi$. This is against our assumption. So $p\mu_C \ge \chi$, and $\mu_C \ge \chi/p > \chi$ because $\chi < 0$. Hence $w_1(C), w_p(C) \ge \mu_C > \chi$.
- Let $\mu_C < 0$ and $J(C) = 1$, so $M(C) = \{1\}$. By (HD1), $(C^p)^{[1]} = 0$, so $P^{[1]} = F_0^{[1]} - C^{[1]}$. Hence $w_1(C) \ge \min(w_1(F_0), w_1(P)) \ge \chi$. So $\mu_C = w_1(C) \ge \chi$, and $w_p(C) > \mu_C \ge \chi$.

By (HD1), $P^{[p]} = F_0^{[p]} + (C^{[1]})^p - C^{[p]}$. So
$$\big(\vartheta_0 + C^{[1]}(W)\big)^p = \vartheta_0^p + C^{[1]}(W)^p = P^{[p]}(W) + C^{[p]}(W).$$
Both terms on the right have a value greater than $\chi - p\lambda = p\delta$, because $w_p(P) > \chi$ and $w_p(C) > \chi$. So $\nu(\vartheta_0 + C^{[1]}(W)) > \delta$. But $-C^{[1]}(W) \in L$, and this contradicts $(*)$.

So $w_i(P) \le \chi$ for some $i \ge 1$. Then $P$ is not constant, and $\mu_P \le \chi < 0 < \Lambda$. By Proposition 9.26.6, $\operatorname{dist}(P(W), B) = \mu_P$. Since $\nu(e - P(W)) > \Lambda > \mu_P$, the fact (Cl) gives $\operatorname{dist}(e, B) = \mu_P \le \chi$. So $D_B(F(W)) \le \chi$, and with the lower bound $D_B(F(W)) = \chi$, attained by $F_0(W)$.

(2) Let $W' \in [F(W)]_L$ be a t-coordinate of $L$ over $B$, with $\mu' = \operatorname{dist}(W', B)$. Then $\mu' \le D_B(F(W)) = \chi < 0$, and Proposition 9.32.3, part 3, gives $D_B(F(W)) = \mu'$. So $\mu' = \chi$.

Step 1: the parity condition. By Lemma 9.40.5, $\chi - \lambda \in \Gamma$. Also $\chi - p\lambda = p\delta \in \Gamma$. So $(p - 1)\lambda = (\chi - \lambda) - (\chi - p\lambda) \in \Gamma$. Since $p\delta \in \Gamma \setminus p\Gamma$, Lemma 9.40.6 gives $(\mathrm{Par}_\chi)$.

Step 2: every maximizer is a t-coordinate. This is the second half of the proof of Proposition 9.32.3, part 3, as in Step 3 of the proof of Proposition 9.38.8. That proof uses the hypothesis $\mu' \in \Gamma \setminus p\Gamma$ only once, and $(\mathrm{Par}_\chi)$ replaces it there. It does not use the degree of $F$. Let $e$ be a maximizer. Write $e = W' + \wp(c')$ with $c' \in L$, approximate $c'$ by $C(W')$ with $C \in B[X]$ (Lemma 9.26.10, part 1, in the frame $(B, L, W')$), and put $P = X + C^p - C$. We take the weights of $P$ and $C$ at $W'$, with the distance $\mu'$. Since $e$ is a maximizer, $\mu_P = \mu'$. The case analysis of that proof gives the following.

- The case B of that proof, $\nu(1 - C^{[1]}(W')) > 0$, would give $\mu_P < \mu'$. So $\nu(1 - C^{[1]}(W')) = 0$, and $w_1(P) = \mu'$.
- If $C$ is constant or $\mu_C \ge 0$, then $w_i(P) > \mu'$ for every $i \ge 2$.
- Let $\mu_C < 0$, and put $h = J(C)$. By (HD1), $P^{[ph]}(W') = C^{[h]}(W')^p - C^{[ph]}(W')$, since $ph \ge 2$. The first term has the weight $pw_h(C) = p\mu_C$, and the second has a weight at least $\mu_C > p\mu_C$. If $p\mu_C < \mu'$, then $w_{ph}(P) = p\mu_C < \mu' = \mu_P$, which is impossible. So $p\mu_C \ge \mu'$, and $\mu_C \ge \mu'/p > \mu'$. For $i \ge 2$ with $p \nmid i$, $w_i(P) = w_i(C) \ge \mu_C > \mu'$. For $i = pj$, $P^{[pj]}(W') = C^{[j]}(W')^p - C^{[pj]}(W')$. The first term has the weight $p\beta_j(C) + pj\mu' = pw_j(C) \ge p\mu_C \ge \mu'$, and the second term has a weight at least $\mu_C > \mu'$. So $w_{pj}(P) \ge \mu'$, and equality would force $p\beta_j(C) + pj\mu' = \mu'$, that is, $(1 - pj)\mu' = p\beta_j(C)$. Here $\beta_j(C) \in \Gamma$, so this contradicts $(\mathrm{Par}_\chi)$ with $\mu' = \chi$. So $w_{pj}(P) > \mu'$.

So $M_{W'}(P) = \{1\}$. By Lemma 9.26.10, part 2, in the frame $(B, L, W')$, $P(W')$ is a t-coordinate of $L$ over $B$, and by Lemma 9.26.10, part 4, so is $e$.

Step 3: the contradiction. By part 1, $F_0(W)$ is a maximizer. By Step 2 it is a t-coordinate of $L$ over $B$. Lemma 9.26.10, part 3, gives Lemma 4.5.11 for the two t-coordinates $W$ and $F_0(W)$. Apply it to the exact approximation $f = F_0$, with $\nu(F_0(W) - F_0(W)) = \infty$. It gives $J(F_0) = 1$, so $M(F_0) = \{1\}$. This contradicts $p \in M(F_0)$. An element $V$ with $L = B(V)^h$ would be a t-coordinate by Lemma 9.32.2, part 2.

(3) Let $F = a_0 + a_1X + uX^p$. There are no indices $i \ge 2$ with $i \ne p$ and $F^{[i]} \ne 0$, so $\rho = \infty$, and (A4) with $\chi < 0$ says $w_1(F_0) \ge \chi$. Here $w_1(F_0) = \nu(a_1 + b_0) + \lambda$ and
$$\xi = \nu\big((\vartheta - b_0) + (a_1 + b_0)\big) + \lambda.$$
The value $\nu(\vartheta - b_0) = \delta$ is not in $\Gamma$, while $\nu(a_1 + b_0) \in \Gamma \cup \{\infty\}$. So the two values differ, and $\xi = \min(\delta + \lambda, w_1(F_0))$. Since $\delta + \lambda = \chi/p > \chi$, we get $\xi \ge \chi$ if and only if $w_1(F_0) \ge \chi$. So (A4) with $\chi < 0$ is the attained obstruction. $\square$

For $F$ of degree at most $p$, part 1 is Theorem 9.35.3, part 2, and the paragraph on (A4) in Theorem 9.38.18. The new content is part 1 above degree $p$, and part 2 for every $\lambda$. If $\lambda \notin \mathbb{Q}\Gamma$, Lemma 9.40.5 alone excludes a t-coordinate, since then $\chi - \lambda = p\delta + (p - 1)\lambda \notin \Gamma$. In the upper bound, the step that needed $\rho > \chi$ in Section 9.36 is replaced by the strict minimum at the index $ph$, and this needs only $\rho \ge \chi$.

### Part D. The configurations (M) and (D)

We now apply the two tools to the configurations of Proposition 9.36.6, part 2.

**Theorem 9.40.9 ((M) is empty).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G \in [g]_{N_2}$ be an element of the nine term family (Theorem 9.36.4). Then $G$ is not in the configuration (M) of Proposition 9.36.6, part 2. In particular $G$ is not in the configuration $(M\beta)$ of Definition 9.38.4. This holds for every prime $p$.

Status: a result of this project from the research notes p10, checked by the referee report on them. The report found that the conditions on values of (M) have many solutions as numbers for $p = 2$ and $p = 3$. So the proof must use the structure of the class, and it does so through Theorem 9.40.3.

This statement is not in Lean.

*Proof.* As in the proof of Proposition 9.38.7 we may replace $g$ by $G$. Suppose that $G$ is in (M), with $\mathcal{F}_2$ the frame with the unattained obstruction and $\mathcal{F}_1$ the frame with the attained obstruction.

- In $\mathcal{F}_2$, $G = a_0 + a_1t_2 + ut_2^p$ with $a_0, a_1, u \in N_1$, and $\xi_2 \ge \chi_2$. Theorem 9.32.19, part 2, gives $D_{N_1}(g) = \chi_2$.
- In $\mathcal{F}_1$, the representative $a'_0 + a'_1X + u'X^p$ is in the region (A4) with $\chi_1 < 0$, by Theorem 9.40.8, part 3. Theorem 9.40.8, parts 1 and 2, gives $D_{B_2}(g) = \chi_1$, and $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B_2$.
- By Lemma 9.36.5, part 4, $\chi_1 < \chi_2 < 0$.

So Theorem 9.40.3, part 1, gives
$$s_g \le D_{B_2}(g) = \chi_1 < \chi_2 = D_{N_1}(g).$$
By Theorem 9.40.3, part 2, $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $B_2$. This contradicts the second item. In the exchanged orientation we use Theorem 9.32.19, part 2, in $\mathcal{F}_1$, Theorem 9.40.8 in $\mathcal{F}_2$, and Theorem 9.40.3, part 3, in the same way. $\square$

So the hypotheses of Proposition 9.38.7 and Corollary 9.38.9 are never satisfied, and these statements are vacuous. Item 1 of the list of what stays open in Section 9.38 reduces to $(D\beta\beta)$.

There is a second route to the contradiction, which does not use Theorem 9.40.8, part 2. Theorem 9.40.3, parts 2 and 4, gives a t-coordinate $F(t_1)$ of $N_2$ over $B_2$ with the distance $\mu_A = D_{B_2}(g) = \chi_1$. By Lemma 9.40.5, $\chi_1 - \lambda_1 \in \Gamma$. Since $\chi_1 - p\lambda_1 = p\delta_1 \in \Gamma$, we get $(p - 1)\lambda_1 \in \Gamma$. For $p = 2$ this says $\lambda_1 \in \Gamma$, and then Theorem 9.35.3, part 2, excludes the t-coordinate. For $p \ge 3$, Lemma 9.40.6 gives $(\mathrm{Par}_{\chi_1})$, and Proposition 9.38.8 excludes it. So for $p = 2$ the configuration (M) fails on the value group alone.

Now we turn to (D). It falls into three parts.

**Definition 9.40.10 (the three parts of (D)).** Assume (SHI), and let $G$ be an element of the nine term family in the configuration (D) of Proposition 9.36.6, part 2. So each standard frame is in case (iii) of Theorem 9.35.4 or has an attained obstruction.

- $G$ is in (D-aa) if both frames have an attained obstruction.
- $G$ is in (D-mix) if one frame is in case (iii) and the other has an attained obstruction.
- $G$ is in (D-33) if both frames are in case (iii).

Status: a definition of this project from the research notes p10, checked by the referee report on them.

This statement is not in Lean.

**Proposition 9.40.11 ((D-mix) is empty).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G \in [g]_{N_2}$ be an element of the nine term family. Then $G$ is not in (D-mix).

Status: a result of this project from the research notes p10, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Say that $\mathcal{F}_1$ has an attained obstruction and $\mathcal{F}_2$ is in case (iii). By Theorem 9.40.8, part 1, $D_{B_2}(g) = \chi_1 < 0$. By Theorem 9.35.4, case (iii), $D_{N_1}(g) \ge 0$. This includes $D_{N_1}(g) = \infty$. So
$$s_g \le \chi_1 < 0 \le D_{N_1}(g)$$
by Theorem 9.40.3, part 1, and Theorem 9.40.3, part 2, gives a t-coordinate of $N_2$ over $B_2$ in $[g]_{N_2}$. This contradicts Theorem 9.40.8, part 2, in $\mathcal{F}_1$. In the exchanged case, $s_g \le \chi_2 < 0 \le D_{B_2}(g)$, and Theorem 9.40.3, part 3, gives a t-coordinate over $N_1$, which Theorem 9.40.8, part 2, in $\mathcal{F}_2$ excludes. $\square$

**Proposition 9.40.12 (the shape of (D-aa)).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G \in [g]_{N_2}$ be an element of the nine term family in (D-aa). Then:

1. (Alt3) fails with the partner $t_1$ and with the partner $t_2$.
2. (Bal) holds, and $s_g = \chi_1 = \chi_2 = D_{B_2}(g) = D_{N_1}(g)$. Both frame suprema are attained, by the normalized representatives, while $s_g$ is not attained.
3. $p\delta_k \in \Gamma \setminus p\Gamma$ and $\delta_k \notin \Gamma$ for $k = 1, 2$, and $p(\lambda_1 - \lambda_2) \in \Gamma$.
4. For every $m \in h(K_0)$, the translated frame $(B_2, N_2, t_1 - m)$ has an attained obstruction, and its representative is in case $(\beta)$. The same holds for $(N_1, N_2, t_2 - m)$. In particular both standard frames are in case $(\beta)$.

Status: a result of this project from the research notes p10, checked by the referee report on them. We use the repair of the report on part 4: the proof says why Propositions 9.38.3 and 9.38.5 apply to the coordinate $t_1 - m$.

This statement is not in Lean.

*Proof.* As before we may replace $g$ by $G$.

(1) By Theorem 9.40.8, part 2, in $\mathcal{F}_1$, $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B_2$. In $\mathcal{F}_2$ it contains none over $N_1$. By Lemma 9.32.2, part 4, both partners fail.

(2) By part 1 and Theorem 9.40.3, part 6, (Bal) holds. By Theorem 9.40.8, part 1, $D_{B_2}(g) = \chi_1$ and $D_{N_1}(g) = \chi_2$, both attained. The class supremum $s_g$ is not attained by Lemmas 9.28.1, part 3, and 9.28.2.

(3) By Lemma 9.40.1, part 1, $\delta_k \notin \Gamma$ and $p\delta_k \in \Gamma \setminus p\Gamma$. By part 2, $\chi_1 = \chi_2$. So
$$p\lambda_1 - p\lambda_2 = (\chi_1 - p\delta_1) - (\chi_2 - p\delta_2) = p\delta_2 - p\delta_1 \in \Gamma.$$

(4) Let $m \in h(K_0)$. Then $m \in B_2$, so $t_1 - m$ is a t-coordinate of $N_2$ over $B_2$ with $\operatorname{dist}(t_1 - m, B_2) = \lambda_1$, and $(B_2, N_2, t_1 - m)$ is a frame. In $\mathcal{F}_1$, $g = a'_0 + a'_1t_1 + u't_1^p$, and
$$g = a'_0(m) + a'_1(t_1 - m) + u'(t_1 - m)^p, \qquad a'_0(m) = a'_0 + a'_1m + u'm^p.$$
The numbers $\vartheta$, $\delta$, $\chi$ and $\xi$ depend only on $a'_1$, $u'$ and $\lambda_1$, so they do not change. So the translated frame has an attained obstruction. Since $\wp(\theta) = g$ is a defect step, (Sm) fails there by Lemma 9.35.6. By Proposition 9.38.3, part 3, the translated representative is in case $(\alpha)$ or $(\beta)$.

Propositions 9.38.3 and 9.38.5 are stated for the standard frames, with $W \in \{t_1, t_2\}$. Their proofs use only the base $B_2$, through Proposition 9.38.2, the fact (Imm) and $\nu(W) \in \Gamma$, and, for Proposition 9.38.5, Proposition 9.28.45 for the pair $(t_2, t_1)$ with $Y = R(m) = a'_1(t_1 - m) + u'(t_1 - m)^p$ after the normalization. None of this depends on $W = t_1$ rather than $W = t_1 - m$. So both propositions hold for $W = t_1 - m$. In case $(\alpha)$, Proposition 9.38.5 gives a t-coordinate of $N_2$ over $h(k(x, t_1 - m))$, through Proposition 9.28.45 for the pair $(t_2, t_1)$. Since $m \in h(K_0)$, $h(k(x, t_1 - m)) = N_1$. So (Alt3) holds with the partner $t_1$, against part 1. Hence $(\beta)$ holds. The same argument works for $t_2 - m$ in the frame $(N_1, N_2, t_2 - m)$, with $m \in h(K_0) \subseteq N_1$. $\square$

Part 4 gives a second proof of the inequality $s_g \ge \chi_1$ in part 2, one that does not use the gap lemma. Fix $m \in h(K_0)$, and normalize the translated representative as in Proposition 9.38.3, with $R = a'_1(t_1 - m) + u'(t_1 - m)^p$ after the normalization. By Proposition 9.38.3, part 1, $\nu(R) = r(m) \notin p\Gamma$, where $r(m) = p(\delta_1 + \nu(t_1 - m))$. Case $(\beta)$ gives $e_A \in [a'_0(m)]_{B_2}$ with $\nu(e_A) = r(m)$. The element $e_A + R$ lies in $[g]_{N_2}$, so its value lies in $p\Gamma$ (Lemma 9.28.1, part 3), and it is at least $r(m)$. Since $r(m) \notin p\Gamma$, $\nu(e_A + R) > r(m)$. So $s_g > r(m)$ for every $m \in h(K_0)$. By Lemma 9.28.39, $\lambda_1 = \operatorname{dist}(t_1, B_2) = \operatorname{dist}(t_1, h(K_0))$, which is also the fact (Acc) of Section 9.38. So the supremum of $\nu(t_1 - m)$ over $m \in h(K_0)$ is $\lambda_1$, and the supremum of $r(m)$ is $p(\delta_1 + \lambda_1) = \chi_1$. Hence $s_g \ge \chi_1$. This agrees with part 2, and it gives no contradiction.

We know no contradiction in (D-aa), and no example. The conditions of Proposition 9.40.12 are conditions on values, together with case $(\beta)$ in a family of translated frames. An element of (D-aa) would be a defect step that fails (Alt3) with both standard partners. A positive answer to the widened question there would need a partner $z$ with $h(k(x, z))$ different from $N_1$ and $B_2$. The data of Theorem 9.28.16 and Theorem 9.28.23 do not fit: there $s_g = -p = D_{B_2}(g)$, and the partner $t_2$ exists (Remark 9.40.4).

**Proposition 9.40.13 ((D-33)).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G \in [g]_{N_2}$ be an element of the nine term family in (D-33). Then:

1. $D_{B_2}(g), D_{N_1}(g) \in \{0, \infty\}$, and $s_g = 0$.
2. If $D_{N_1}(g) = \infty$, then (Alt3) holds with the partner $t_2$. If $D_{B_2}(g) = \infty$, then (Alt3) holds with the partner $t_1$.
3. So (Alt3) fails with both standard partners only if $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$. This is (Bal) at the value $0$.

Status: a result of this project from the research notes p10, checked by the referee report on them. The report states the reduction in the form "$s_g < 0$ gives a partner". Theorem 9.40.3, part 5, shows directly that $s_g < 0$ does not occur in (D-33).

This statement is not in Lean.

*Proof.* (1) By Theorem 9.35.4, case (iii), $D_{B_2}(g) \ge 0$ and $D_{N_1}(g) \ge 0$. By Proposition 9.32.3, part 2, both lie in $\{0, \infty\}$. If $s_g < 0$, Theorem 9.40.3, part 5, gives $s_g = \min(D_{N_1}(g), D_{B_2}(g)) \ge 0$, a contradiction. Since $s_g \le 0$, $s_g = 0$.

(2) If $D_{N_1}(g) = \infty$, then $s_g = 0 < D_{N_1}(g)$, and Theorem 9.40.3, part 2, gives the partner $t_2$. The other case is Theorem 9.40.3, part 3.

(3) This follows from parts 1 and 2. $\square$

In case (iii), Lemma 9.35.5 puts $\lambda_k$ in $\frac1p\Gamma \setminus \Gamma$ and gives $r_k = p(\delta_k + \nu(t_k)) < 0$. By part 1, $s_g = 0 > r_k$. So Proposition 9.43.4, part 3, puts both standard frames in case $(\beta)$: the class $[a_0]_B$ is ramified with the largest value $r_k$, and case $(\alpha)$ does not occur in (D-33) (Corollary 9.43.5, part 3). If $D_{B_2}(g) = D_{N_1}(g) = 0$, both standard partners fail (Proposition 9.42.7, part 1), and Corollary 9.43.5, part 2, extends case $(\beta)$ to every frame over $B_2$ or $N_1$ with a representative of the form $a_0 + a_1W + uW^p$.

We collect what is left of (D). The statement uses inclusions, not equalities: a step in $(D\beta\beta)$ may still have a standard partner.

**Corollary 9.40.14 (what is left of (D)).** Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G \in [g]_{N_2}$ be an element of the nine term family.

1. Let $G$ be in (D), and assume that (Alt3) fails with the partner $t_1$ and with the partner $t_2$. Then (Bal) holds, $G$ is in $(D\beta\beta)$, and one of the following holds:
   - $G$ is in (D-aa), and $s_g = \chi_1 = \chi_2$;
   - $G$ is in (D-33), and $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$.
2. So the part of (D) where (Alt3) fails with both standard partners is contained in $(D\beta\beta)$. It is also contained in the union of (D-aa), where (Bal) holds, and the part of (D-33) with $s_g = 0 = D_{B_2}(g) = D_{N_1}(g)$.
3. If (a) of Theorem 9.28.27 fails, then $G$ is in (D-aa), or in (D-33) with $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$.

Status: a result of this project from the research notes p10, checked by the referee report on them. We use the repair of the report: the statements on $(D\beta\beta)$ are inclusions.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.40.3, part 6, (Bal) holds. By Proposition 9.38.10, part 1, case $(\alpha)$ holds in neither frame. Both frames are in case (iii) or have an attained obstruction, and (Sm) fails in both. So Proposition 9.38.3, part 3, puts both frames in case $(\beta)$, and $G$ is in $(D\beta\beta)$. By Proposition 9.40.11, $G$ is not in (D-mix). Proposition 9.40.12, part 2, treats (D-aa), and Proposition 9.40.13, part 3, treats (D-33).

(2) This is part 1.

(3) If (a) fails, then (Alt3) fails with every partner. By Proposition 9.36.6, part 2, $G$ is in (M) or in (D). By Theorem 9.40.9 it is not in (M). Part 1 gives the rest. $\square$

The case of two ramified classes of Remark 9.28.48 also reduces to (Bal).

**Proposition 9.40.15 (two ramified classes).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = D + E$, $D \in N_1$ and $E \in B_2$, where $[D]_{N_1}$ and $[E]_{B_2}$ are both ramified, with the largest values $m_D$ and $m_E$. Then:

1. $m_D = m_E$. Put $m = m_D$. Then $s_g > m$.
2. $D_{N_1}(g) > m$ and $D_{B_2}(g) > m$.
3. (Alt3) holds with the partner $t_2$ if $s_g < D_{N_1}(g)$, and with the partner $t_1$ if $s_g < D_{B_2}(g)$. So the case of two ramified classes that Remark 9.28.48 leaves open matters only in (Bal).

Status: a result of this project from the research notes p10, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Take $e_D \in [D]_{N_1}$ with $\nu(e_D) = m_D$ and $e_E \in [E]_{B_2}$ with $\nu(e_E) = m_E$. Both values are negative and not in $p\Gamma$ (Lemma 9.28.1, part 3). Since $N_1$ and $B_2$ lie in $N_2$, the elements $e_D + e_E$, $e_D + E$ and $D + e_E$ lie in $[g]_{N_2}$. All values of $[g]_{N_2}$ lie in $p\Gamma$. If $m_D < m_E$, then $\nu(e_D + e_E) = m_D \notin p\Gamma$, a contradiction. The case $m_E < m_D$ is the same. So $m_D = m_E = m$. Then $\nu(e_D + e_E) \ge m$, and it lies in $p\Gamma$, so it is not $m$. Hence $\nu(e_D + e_E) > m$, and $s_g > \nu(e_D + e_E) > m$, since $s_g$ is not attained.

(2) The field $h(K_0)$ has the value group $\Gamma$ and the residue field $k$. So there is $c \in h(K_0)$ with $\nu(e_E - c) > m$: take $c$ of the value $m$ such that $e_E/c$ has the residue $1$. Then $D + c \in N_1$, and
$$\nu\big((D + e_E) - (D + c)\big) = \nu(e_E - c) > m.$$
So $\operatorname{dist}(D + e_E, N_1) > m$, and $D_{N_1}(g) > m$. In the same way, $c' \in h(K_0)$ with $\nu(e_D - c') > m$ gives $\operatorname{dist}(e_D + E, B_2) > m$, since $E + c' \in B_2$.

(3) This is Theorem 9.40.3, parts 2 and 3. $\square$

So the separated part of $(D\beta\beta)$ of Remark 9.38.11 and the open case of Remark 9.28.48 both reduce to (Bal). More generally, by Theorem 9.40.3, part 6, every open case at the second level, namely the cases (Res-r), (Res-d) and (Y-dom) of Proposition 9.28.47, the configuration (D), and the region (c) of Theorem 9.36.13, can fail (Alt3) with both standard partners only inside (Bal).

### Part E. The open cells at the level of a step

Theorem 9.38.18 sorts the polynomial representatives of a class in one frame. At the level of a step we can use both frames at once. The next proposition says where the representatives of a step can lie if the step has no standard partner.

**Proposition 9.40.16 (the cells of a step without a standard partner).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$, and assume that (Alt3) fails with the partner $t_1$ and with the partner $t_2$. Then (Bal) holds: $s_g = D_{N_1}(g) = D_{B_2}(g)$. Moreover:

1. In $\mathcal{F}_1$, no element of $[g]_{N_2}$ has a distance to $B_2$ greater than $s_g$, and $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B_2$. The same holds in $\mathcal{F}_2$ with $N_1$ in place of $B_2$.
2. In neither standard frame does a polynomial representative give the conclusion (T) or (Mb) of Definition 9.38.17, or lie in the region (a) of Theorem 9.36.13.
3. So in each standard frame $(B, N_2, W)$, every polynomial representative $F$ of the class lies in a cell of Theorem 9.38.18 or of Theorem 9.36.13 whose conclusion is not (T) or (Mb). That is, one of the following holds:
   - (Dom), including the region (c) of Theorem 9.36.13 and the region (A3);
   - the last region of the table (III), with $D_B = 0$, which needs $s_g = 0$;
   - the region (b) of Theorem 9.36.13, that is, an unattained obstruction under $(A_L)$, with $D_B = \chi = s_g$, or its boundary $\rho = \chi$ where $(A_L)$ fails;
   - the region (A4), where $D_B = \chi = s_g$ if $\chi < 0$ (Theorem 9.40.8), and $D_B = 0 = s_g$ if $\chi = 0$.
4. Assume (SHI), and that $[g]_{N_2}$ meets $V_1$ and $V_2$. Then every element $G$ of the nine term family in the class is in (D-aa), or in (D-33) with $s_g = 0 = D_{B_2}(g) = D_{N_1}(g)$.

Status: a result of this project from the research notes p10, checked by the referee report on them. We use the repair of the report on part 3: the list names the cells of the tables, and (D-aa) and (D-33) appear only in part 4, as configurations of the step and not as cells.

This statement is not in Lean.

*Proof.* The first sentence is Theorem 9.40.3, part 6.

(1) In $\mathcal{F}_1$, $D_{B_2}(g) = s_g$, so no element of the class has a distance greater than $s_g$ to $B_2$. A t-coordinate of $N_2$ over $B_2$ in the class would give the partner $t_2$ by Lemma 9.32.2, part 4. The frame $\mathcal{F}_2$ is the same.

(2) The conclusion (T) and the region (a) give a t-coordinate of $N_2$ over the base in the class, which part 1 excludes. The conclusion (Mb) gives $D_B = \infty$ by Proposition 9.32.3, part 2. But $D_B = s_g \le 0$ by (Bal).

(3) By Theorem 9.38.18, every polynomial representative lies in one of its cells, and the table (IV) is Theorem 9.36.13. Remove the cells of part 2. In the tables (I) to (III), what is left is (Dom) and the last region of (III). In the last region of (III), $D_B \in \{0, \infty\}$, and $\infty$ is (Mb). So $D_B = 0$, and $s_g = D_B = 0$. In the table (IV), what is left is the region (b), with its boundary, and the region (c), which is a case of (Dom). Under $(A_L)$, the region (b) has $D_B = \chi$ by Theorem 9.36.9, so $s_g = \chi$. In the table (V), what is left is (A3), which is (Dom), and (A4). In (A4) with $\chi < 0$, Theorem 9.40.8 gives $D_B = \chi$. In (A4) with $\chi = 0$, $D_B \in \{0, \infty\}$ by Theorem 9.38.18, and $\infty$ is (Mb). So $D_B = 0$.

(4) Place $G$ in Theorem 9.35.4 in each standard frame. In the cases (0), (i) and (ii), the class contains a t-coordinate of $N_2$ over the base, which part 1 excludes, or it meets the base. In the second case $D_B = \infty$ by Proposition 9.32.3, part 2, against $D_B = s_g \le 0$. So each frame is in case (iii) or has an obstruction. The case analysis in the proof of Proposition 9.36.6, part 2, then puts $G$ in (M) or in (D). By Theorem 9.40.9, $G$ is not in (M). By Corollary 9.40.14, part 1, $G$ is in (D-aa), or in (D-33) with $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$. $\square$

Termination of peeling. Peeling with an error (Section 9.38, the list after Proposition 9.38.19) matters for a step only inside (Bal), by part 3. There, if some $F_b$ in (Dom) is a polynomial maximizer, then $D_B = \mu_{F_b} = \rho$ is attained at an index $p^s$ with $s \ge 2$ (Proposition 9.38.19). Otherwise $D_B > \rho$, or $D_B$ is not attained. We know neither a proof nor an example that a step in (Bal) has a representative in (Dom).

The attained obstruction gives a clean statement at the level of a step. It needs only (Ind).

**Proposition 9.40.17 ((A4) in a step).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$ with a polynomial representative $F(t_1)$, $F \in B_2[X]$, in the frame $\mathcal{F}_1$, such that $F$ is in the region (A4) of Theorem 9.38.18 with $\delta_1$ attained and $\chi_1 < 0$. Then $D_{B_2}(g) = \chi_1$, it is attained, (Alt3) fails with the partner $t_2$, and $D_{N_1}(g) = s_g \le \chi_1$. Moreover:

- if $s_g < \chi_1$, then (Alt3) holds with the partner $t_1$;
- otherwise $s_g = \chi_1 = D_{N_1}(g) = D_{B_2}(g)$, which is (Bal).

The same holds with $t_1$ and $t_2$ exchanged.

Status: a result of this project from the research notes p10, checked by the referee report on them. The report notes that the statement needs only independence, and not all of (SHI).

This statement is not in Lean.

*Proof.* Theorem 9.40.8 gives $D_{B_2}(g) = \chi_1$, attained, and no t-coordinate of $N_2$ over $B_2$ in the class. By Lemma 9.32.2, part 4, (Alt3) fails with the partner $t_2$. By Theorem 9.40.3, part 2, $D_{N_1}(g) \le s_g$, and by part 1 of that theorem $D_{N_1}(g) = s_g$. Also $s_g \le D_{B_2}(g) = \chi_1$. If $s_g < \chi_1 = D_{B_2}(g)$, Theorem 9.40.3, part 3, gives the partner $t_1$. Otherwise $s_g = \chi_1$. $\square$

Theorem 9.40.9 is the special case of Proposition 9.40.17 in which $D_{N_1}(g) = \chi_2 > \chi_1$: this is impossible, since $D_{N_1}(g) = s_g \le \chi_1$.

Finally we read two boundary cells at the level of a step.

**Proposition 9.40.18 (two boundaries at the level of a step).** Assume (Ind). Let $\wp(\theta) = g$ be a defect step over $N_2$, let $(B, N_2, W)$ be one of the standard frames, and let $F \in B[X]$ be a polynomial representative of the class.

1. Let $F$ be in the last region of the table (III) of Theorem 9.38.18, or in the region (A4) with $\chi = 0$. Then $D_B(F(W)) \in \{0, \infty\}$. If $s_g < D_B(F(W))$, then (Alt3) holds with the partner $W$. So the cell matters for the step only when $s_g = D_B(F(W)) = 0$.
2. Let $\delta$ be finite and not attained, $\chi < 0$, $\xi \ge \chi$ and $\rho = \chi$. This is the boundary of the region (b) of Theorem 9.36.13. Then $D_B(F(W)) \ge \chi$. If $s_g < D_B(F(W))$, then (Alt3) holds with the partner $W$. So the cell matters for the step only when $s_g = D_B(F(W)) \ge \chi$.

Status: a result of this project from the research notes p10, checked by the referee report on them.

This statement is not in Lean.

*Proof.* In $\mathcal{F}_1$ the base is $B_2$ and $W = t_1$. Theorem 9.40.3, part 3, says that $s_g < D_{B_2}(g)$ gives the partner $t_1 = W$. In $\mathcal{F}_2$ the base is $N_1$ and $W = t_2$, and Theorem 9.40.3, part 2, says that $s_g < D_{N_1}(g)$ gives the partner $t_2 = W$. This proves the second sentence in both parts.

(1) The claim $D_B \in \{0, \infty\}$ is part of Theorem 9.38.18. Since $s_g \le 0$, the cell matters only when $s_g = D_B = 0$.

(2) Let $b \in B$ with $\nu(\vartheta - b)$ close to $\delta$. Then $w_p(F_b) = p(\nu(\vartheta - b) + \lambda)$ is close to $\chi$. Also $w_1(F_b) \ge \min(\xi, \nu(\vartheta - b) + \lambda)$, where $\xi \ge \chi$ and $\nu(\vartheta - b) + \lambda$ is close to $\chi/p > \chi$. The other weights are at least $\rho = \chi$. So $\mu_{F_b}$ is close to $\chi$ from below or equal to $\chi$, and $\operatorname{dist}(F_b(W), B) = \mu_{F_b}$ by Proposition 9.26.6. So $D_B(F(W)) \ge \chi$. $\square$

On the boundary of part 2, the upper bound $D_B \le \chi$ and the exclusion of t-coordinates fail in general when $(A_L)$ fails. Example 9.36.10 has $\rho = \chi$, and its class contains a t-coordinate with the distance $\xi \ge \chi$.

### Part F. The Lean statement

**Remark 9.40.19 (what the generator step still needs).** The Lean proposition `Singularity.T5FrobeniusReduction.GeneratorStepSecondLevel` is unchanged since Remark 9.38.20. Its hypotheses are `IsRationalSecondLevel`, a finite distance for $t_1$, a type of $t_2$ that is not algebraic, and a step $\theta$ with $\theta^p - \theta \in N_2$, $\theta \notin N_2$ and $N_2(\theta)/N_2$ immediate. It has no Setting H, no independence and no bound on the degree. Its conclusion is the form (b) of Theorem 9.28.27 with an arbitrary partner $z$. This section adds the following.

1. Under (Ind), without the Hahn embedding and without a bound on the degree, the conclusion holds for every defect step outside (Bal) (Theorem 9.40.3), that is, whenever $s_g < D_{N_1}(g)$ or $s_g < D_{B_2}(g)$.
2. Under (SHI), for a class with representatives of degree at most $p$ in both standard frames, the conclusion holds except possibly in (D-aa), and in (D-33) with $s_g = 0$ (Corollary 9.40.14, part 3).
3. A step with a representative in the region (A4) with $\chi < 0$ in some standard frame satisfies the conclusion unless it is balanced (Proposition 9.40.17).

The Lean proposition as stated still needs three things. It needs the independence: the dependent case is not treated, because Proposition 9.28.45 needs independence. It needs the balanced case, which no argument covers. And it needs Setting H for the nine term element of Theorem 9.36.4 in the analysis at degree at most $p$. So it is neither proved nor refuted.

A target for Lean that does not depend on the open cells is Theorem 9.40.3, part 2: "$s_g < D_{N_1}(g)$ implies (Alt3) with the partner $t_2$". It needs Lemmas 9.28.1 and 9.28.2, the normalization and Lemma 9.28.42, Propositions 9.28.44 and 9.28.45, and Lemma 9.32.2, part 4. None of these is in Lean now. Lemma 9.28.42 rests on Proposition 4.5.12, whose proof uses a Hahn embedding over the monomial base. A Lean proof needs this embedding or a replacement. The abstract setting of the Lean remarks of Section 9.35, with an `AddValuation` on $\Omega$ with values in `WithTop ℝ`, is a natural home for the statement.

Status: a description of this project from the research notes p10, checked by the referee report on them. The report checked the Lean statement on the current main branch of the Lean repository.

This statement is not in Lean. The Lean proposition it describes is open.

### What stays open

1. The configuration (D-aa) of Definition 9.40.10. A step there is balanced with $s_g = \chi_1 = \chi_2$ (Proposition 9.40.12). We know neither that (D-aa) is empty nor an example. An example would need a partner outside $\{t_1, t_2\}$, or it would be a counterexample to the widened question.
2. The configuration (D-33) with $s_g = 0 = D_{B_2}(g) = D_{N_1}(g)$ (Proposition 9.40.13).
3. The termination of peeling with an error, the condition $(A_L)$ after peeling, and the region (c) of Theorem 9.36.13. By Proposition 9.40.16 they matter for a step only inside (Bal).
4. The boundary $\rho = \chi$ of the region (b) of Theorem 9.36.13 when $(A_L)$ fails, in the balanced case with $s_g = D_B \ge \chi$ (Proposition 9.40.18, part 2).
5. The region (A4) with $\chi = 0$: whether the class can contain a t-coordinate with the distance $0$. This item is now settled: it cannot, in every degree (Theorem 9.42.4).
6. The case without independence. The gap lemma needs Proposition 9.28.45, and so the independence of $(t_1, t_2)$. Theorem 9.45.14 proves it without (H), when $(B_2, N_2, t_1)$ is still a frame, at the loss $\Delta = \operatorname{dist}(t_1, B_2) - \operatorname{dist}(t_1, h(K_0))$ in the threshold.
7. The Lean proposition `GeneratorStepSecondLevel` (Remark 9.40.19).

### Exercises

1. Check the numbers of Example 9.40.7 for $p = 2$ and $p = 3$: compute $\lambda$, $\chi$, $(1 - 2p)\chi$ and $(p - 1)\lambda$. *Hint:* for $p = 2$, $\lambda = -5/6$ and $\chi = -2/3$.
2. Let $\Gamma = \mathbb{Z}$, $p = 3$, $\delta = 1/3$ and $\lambda = 1/2$. Check the hypotheses of Lemma 9.40.6, and check $(\mathrm{Par}_\chi)$ by hand for $j = 1, 2, 3, 4$. *Hint:* $\chi = 5/2$, and $(1 - 3j)\chi$ is either not an integer or an integer prime to $3$.
3. In the proof of Theorem 9.40.3, part 2, the element $Y$ can be $0$. Check that the argument still works in this case, and that Proposition 9.28.45 then applies through its case (a) as well. *Hint:* $\nu(0) = \infty$, and $0 \in B_2$.
4. Show that the bijection $a \mapsto a + Y$ in Step 1 of the proof of Theorem 9.40.3, part 2, keeps values only because $\nu(Y) > s_g$. Give the general inequality $\nu(a + Y) \ge \min(\nu(a), \nu(Y))$ and explain where the strict inequality $\nu(a + Y) < \nu(Y)$ comes from. *Hint:* Lemma 9.28.1, part 3, for the defect class $[g]_{N_2}$.
5. Prove the identity $g = a'_0(m) + a'_1(t_1 - m) + u'(t_1 - m)^p$ of Proposition 9.40.12, part 4, and check that $\chi$ and $\xi$ do not change. *Hint:* $(t_1 - m)^p = t_1^p - m^p$ in characteristic $p$.
6. In Theorem 9.40.8, part 3, show that $\xi = \min(\delta + \lambda, w_1(F_0))$ when $\delta$ is attained at $b_0$, without the assumption $\chi < 0$. Deduce that $\xi \le \chi/p$. *Hint:* Lemma 9.40.1, part 1.
7. In Proposition 9.40.15, show that if $m_D \ne m_E$, then $[g]_{N_2}$ is ramified. *Hint:* the element $e_D + e_E$ has a value outside $p\Gamma$.
8. Let $\wp(\theta) = g$ be a defect step under (Ind) with $s_g < 0$ and $D_{N_1}(g) = \infty$. Show that (Alt3) holds with the partner $t_2$, and that $D_{B_2}(g) = s_g$ is attained. *Hint:* Theorem 9.40.3, parts 2 and 4.

### What this section does not prove

1. It does not prove T5-HR in any new cell beyond the steps outside (Bal). It proves the form (b) of Theorem 9.28.27 for every defect step under (Ind) that is not balanced.
2. It does not decide (Bal). In particular it does not decide (D-aa), or (D-33) with $s_g = 0$.
3. It does not prove that peeling with an error terminates, and it does not decide the region (Dom) when no $F_b$ is a polynomial maximizer.
4. It does not decide the boundary $\rho = \chi$ of the region (b) of Theorem 9.36.13 when $(A_L)$ fails, or the region (A4) with $\chi = 0$. Theorem 9.42.4 settles the region (A4) with $\chi = 0$.
5. It does not treat pairs $(t_1, t_2)$ that are not independent over $h(K_0)$. Section 9.45 gives the gap lemma for such pairs at a loss (Theorem 9.45.14).
6. It does not prove or refute the Lean proposition `GeneratorStepSecondLevel`.

### The next step

The balanced case is now the single target. Two lines continue from here. The first is a proof that a defect step cannot be balanced, or that a balanced step has a partner outside $\{t_1, t_2\}$. The configuration (D-aa) is the test case: a balanced step there has $s_g = \chi_1 = \chi_2$, and it is in case $(\beta)$ in every translated frame. The second line is a search for a counterexample inside (Bal). Such an example must defeat both standard partners. It must therefore have equal class and frame suprema, and if it lies at degree at most $p$ in both frames, it must lie in (D-aa) or in (D-33) at the value $0$.

### Status

- Lemmas 9.40.1, 9.40.5 and 9.40.6, Definitions 9.40.2 and 9.40.10, Theorems 9.40.3, 9.40.8 and 9.40.9, Remarks 9.40.4 and 9.40.19, Example 9.40.7, Propositions 9.40.11, 9.40.12, 9.40.13, 9.40.15, 9.40.16, 9.40.17 and 9.40.18, and Corollary 9.40.14 come from the research notes p10. A referee report checked the notes and found no wrong result. The report reran the checks of the notes and wrote an independent check with exact arithmetic. No proof rests on these checks.
- The section uses every repair of the report: the standing hypothesis of the gap lemma, the reason why Propositions 9.38.3 and 9.38.5 apply in a translated frame, the inclusions for $(D\beta\beta)$, the second proof of $s_g \ge \chi_1$ in (D-aa), the list of cells in Proposition 9.40.16, the wording on (Dom), and the current numbers of Section 9.38.
- The heuristics of the notes are left out: the meaning of (Bal) in terms of Artin-Schreier roots, the guess on where a partner outside $\{t_1, t_2\}$ could come from, and a direct form of the partner in the proof of Theorem 9.40.9. The open questions of the notes appear in What stays open.
- The special case $\eta^p \in B$ of Lemma 9.40.1, part 1, is in Lean as Lemma 9.38.1, part 2. No other statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A defect step over $N_2$ is seen by two frames, and by the class itself. The gap lemma compares the class supremum with the two frame suprema, and it turns a strict gap into a t-coordinate through the construction of Proposition 9.28.45. The second idea is older. An attained distance of a $p$-th root is not in $\Gamma$ (Theorem 9.35.3, part 0), and this, together with Lemma 4.5.11, ties the distance of every t-coordinate to $\lambda + \Gamma$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and the Hahn embedding over a monomial base, through Proposition 4.5.12 and the normalization before Lemma 9.28.42.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Proposition 9.26.6 and Lemma 9.26.10.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base, through Lemmas 9.28.1 and 9.28.2.
