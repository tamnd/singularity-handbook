---
title: "The step criterion for (DEG-p) and its three failure modes"
nodes: []
sources: [ER2]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The step criterion for (DEG-p) and its three failure modes

Section 9.70 proved (AM-tame) (Theorem 9.70.3). So the criterion of Theorem 9.59.22 now rests on one hypothesis, (DEG-p): at each Artin-Schreier step of the tower, the class of the step has a representative of degree $p$ form with a point. Section 9.70 turned (DEG-p) into a statement about partners (Proposition 9.70.9) and into two questions, Questions 9.70.11 and 9.70.12. This section studies (DEG-p) at one step.

The main result is a criterion at one step (Theorem 9.75.2). A defect class with a finite frame supremum contains a t-coordinate if and only if the condition (C-step) holds. The condition says three things: the frame supremum is attained, it lies in the coset of the distance, and, if it is negative, the polynomial maximizers satisfy the tie condition (P-all) of Section 9.68. The condition does not depend on the coordinate. So (DEG-p) at a step is (C-step) at that step. The condition fails in exactly three ways, which we call (F-u), (F-0) and (F-P) (Theorem 9.75.8). The two questions of Section 9.70 are not independent. At a class without a t-coordinate, exactly one of them has a negative answer (Theorem 9.75.3).

The tools are an index arithmetic for polynomial maximizers (Proposition 9.75.4), a coset lemma up the tower (Lemma 9.75.5), the fact that a representative of degree $p$ form forces attainment (Proposition 9.75.7), and the Shadow Lemma (Lemma 9.75.11). The Shadow Lemma extends the balanced representatives of Theorem 9.70.7 from degree $p$ to any degree. With it we show that a class with a balanced representative satisfies every attainment conclusion of the earlier sections. So attainment cannot exclude a balanced representative (Proposition 9.75.16).

Finally, Theorem 9.75.18 reduces (TERM) at the fields of (O) with $\tau = 1$ to one statement, (TERM-1). The same statement for all data of T5-R in cell 4 with $\tau = 1$ is false: it fails at the field $F_{ex}$ of Section 9.79.

The section does not prove (DEG-p) at any step. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.59 and 9.70. Unless we say otherwise, $(F, \nu, x, t_1, t_2)$ are data of T5-R in cell 4 with $\tau(F) = 1$. The value group $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ is free of rank $m$, with the basis $\nu(x_1), \dots, \nu(x_m)$ (Definition 9.1.1, part 2), and $m \ge 1$ (Lemma 9.1.3). We write $\wp(X) = X^p - X$ and $[g]_L = g + \wp(L)$.

The first coordinate and the tower. Let $s_1 \in N_2$ satisfy (FD) and (i), and let $N_2/N'$ be separable, where $N' = E_{s_1}$. Fix a tower $L_0 \subseteq L_1 \subseteq \dots \subseteq L_n$ of Theorem 9.59.22, part 1, with $L_{i + 1} = L_i(\theta_i)$ and $\wp(\theta_i) = g_i$. Here $n_0$ is prime to $p$, $\Gamma' = \frac{1}{n_0}\Gamma$, $B = E_{s_1}(y) = h(k(y, s_1))$, and $L_0 = B(t)^h$ with the element $t$ of Theorem 9.59.22, part 1. By Corollary 9.70.4, part 2, $B$ is algebraically maximal. It has the value group $\Gamma'$ and the residue field $k$. We keep (FD) as a hypothesis. On the fields of (O) we expect it to hold automatically; see What stays open. (DEG-p) at the index $i$ is the condition of Theorem 9.59.22, part 2, at that index.

Frames. Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$, the frame supremum $D_B(g) = \sup_{e \in [g]_L}\operatorname{dist}(e, B)$, maximizers, polynomial representatives and polynomial maximizers are as in Definition 9.32.1. In a frame, the base $B$ is henselian, $L$ is henselian and immediate over $B$, and $W$ is a t-coordinate of $L$ over $B$. Results on arbitrary frames are stated with $\Gamma$ for the value group of the base. For frames over $k(y)$ whose base has the value group $\Gamma'$ and the residue field $k$, we read them with $\Gamma'$ in place of $\Gamma$, as tier (a) of Theorem 9.49.6, part 1, allows. In particular we read them so in the Setting.

Weights. For $P \in B[X]$ and $i \ge 1$ we write $\beta_i(P) = \nu(P^{[i]}(W))$ and $w_i(P) = \beta_i(P) + i\lambda$, with $w_i(P) = \infty$ if $P^{[i]} = 0$. Here $P^{[i]}$ is the Hasse derivative. The number $\mu_P$ is the least weight, with $\mu_P = \infty$ for a constant $P$. The set $M(P)$ consists of the indices $i \ge 1$ with $w_i(P) = \mu_P$, and $J(P)$ is its largest element. We put $S(P) = \{i \ge 1 : P^{[i]} \ne 0\}$ (Proposition 9.26.18) and $I(P) = \{i \ge 1 : P^{[i]} \ne 0, \ w_i(P) \le 0\}$ (Section 9.35, before Lemma 9.35.25). A polynomial maximizer $F$ of $[g]_L$ has $\mu_F = D_B(g)$. The conditions (P) and (P-all) on polynomial maximizers are those of the Setting of Section 9.68.

Other notation. For a class $[g]_L$ we put $s_g = \sup\{\nu(e) : e \in [g]_L\}$. For a frame $(B, L, W)$ we put $V_B = B + BW + BW^p$. A class meets $V_B$ exactly when it has a representative of degree $p$ form in this frame. For a real number $\lambda$ we write $\operatorname{ord}(\lambda) \in \{1, 2, \dots\} \cup \{\infty\}$ for the order of $\lambda + \Gamma$ in $\mathbb{R}/\Gamma$ (with $\Gamma'$ in the Setting). So $\operatorname{ord}(\lambda) = 1$ exactly when $\lambda \in \Gamma$, and $\operatorname{ord}(\lambda) = \infty$ exactly when $\lambda \notin \mathbb{Q}\Gamma$. Representatives of degree $p$ form, their numbers $\vartheta$, $\delta$, $\chi$ and $\xi$, the obstructions, the polynomials $F_b = a_0 + (a_1 + b)X + (u - b^p)X^p$ and the cases (0) and (i) to (iv) are as in Definition 9.35.1 and Theorem 9.35.4. The condition (BAL), the elements $W_b = W - b$ and $a_0(b) = a_0 + a_1b + ub^p$, and the numbers $r_b = p(\delta + \nu(W_b))$ are those of the Setting of Section 9.70. Questions 9.70.11 and 9.70.12 are (Q-deg) and (BAL-excl).

Steps. When $L_i$ has a t-coordinate over $B$, we put $D_i = D_B(g_i)$, and we write $\lambda_i$ for the distance to $B$ of a t-coordinate of $L_i$ over $B$. By Lemma 9.40.5 the coset $\lambda_i + \Gamma'$ does not depend on the t-coordinate. We say that (C-step) holds at step $i$ if $L_i$ has a t-coordinate over $B$ and the condition (C-step) of Theorem 9.75.2 holds for the class $[g_i]_{L_i}$ in a frame $(B, L_i, W)$.

### Part A. The criterion at one step

We first collect the facts that hold at every defect step over an algebraically maximal base.

**Lemma 9.75.1 (basic facts at a defect step).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7, with $B$ algebraically maximal. Let $\wp(\theta) = g$ be a defect step over $L$, and put $D = D_B(g)$.

1. $[g]_L$ is a defect class of $L$, and every element of it has a negative value in $p\Gamma$. The class does not meet $B$, $D \le 0$, and every polynomial representative of $[g]_L$ is nonconstant.
2. Every $e \in [g]_L$ is a t-element over $B$ with $\operatorname{dist}(e, B) \le D$.
3. Let $\theta' \in \theta + L$. Then $\theta'$ is transcendental over $B$. It is a t-element over $B$ with $\operatorname{dist}(\theta', B) \le 0$, and $\operatorname{dist}(\wp(\theta'), B) = p\operatorname{dist}(\theta', B)$.
4. $D = p\sup\{\operatorname{dist}(\theta', B) : \theta' \in \theta + L\}$, and $D$ is attained if and only if this supremum is attained.

Status: a result of this project from the degp research notes, checked by the referee report on them, with the repair R1 of the report. It is stated for any frame with an algebraically maximal base, as the referee report on the cstep research notes asks in its repair R1.

This statement is not in Lean.

*Proof.* (1) The field $L$ is henselian with the value group $\Gamma$ and the residue field $k$. By the converse in Lemma 9.28.2 over $L$, $[g]_L$ is a defect class. By Lemma 9.28.1, part 3, over $L$, each element of the class has a value in $p\Gamma$ below the supremum of the class, which is at most $0$. Since $B$ is algebraically maximal, it is separable-algebraically maximal, and $L$ is henselian and immediate over $B$. So the class does not meet $B$ (Proposition 9.59.17). By Proposition 9.32.3, part 2, $D < \infty$, and then $D \le 0$. A constant polynomial representative would put an element of $B$ in the class.

(2) By the definition of $D$, $\operatorname{dist}(e, B) \le D < \infty$. So Lemma 9.32.2, part 1, applies.

(3) Write $\theta' = \theta + c$ with $c \in L$. Then $\theta' \notin L$, since $[L(\theta) : L] = p$. The field $B(\theta')$ lies in $L(\theta)$, and $L(\theta)/B$ is immediate as a tower of the immediate extensions $L(\theta)/L$ and $L/B$. So $B(\theta')/B$ is immediate. If $\theta'$ were algebraic over $B$, then $B(\theta')/B$ would be an immediate algebraic extension, so $\theta' \in B \subseteq L$ by the algebraic maximality of $B$. This is false, so $\theta'$ is transcendental over $B$. Proposition 9.26.8, part 0, with $B_2 = L$ and $w = \wp(\theta') \in L$, gives $\nu(\theta' - c') \le 0$ for each $c' \in L$. So $\operatorname{dist}(\theta', B) \le 0$. Lemma 9.59.3 then makes $\theta'$ a t-element over $B$. The element $\wp(\theta') = g + \wp(c)$ lies in $[g]_L$, so it is a t-element over $B$ by part 2. Proposition 9.26.8, part 2, from (a) to (b), gives $\operatorname{dist}(\wp(\theta'), B) = p\operatorname{dist}(\theta', B)$.

(4) The map $\theta' \mapsto \wp(\theta')$ from $\theta + L$ to $[g]_L$ is surjective, because $\wp(\theta + c) = g + \wp(c)$. Its fibres are the sets $\theta' + \mathbb{F}_p$. Since $\mathbb{F}_p \subseteq B$, the elements of a fibre have the same distance to $B$. Apply part 3. $\square$

Next we state the criterion. It holds in every frame. It needs no hypothesis on the base.

**Theorem 9.75.2 (the step criterion).** Let $(B, L, W)$ be a frame, and let $[g]_L$ be a defect class of $L$ with $D = D_B(g) < \infty$. Then $[g]_L$ contains a t-coordinate of $L$ over $B$ if and only if the following condition holds.

- (C-step) $D$ is attained, $D - \lambda \in \Gamma$, and, if $D < 0$, every polynomial maximizer satisfies (P-all).

In (C-step), "every polynomial maximizer" can be replaced by "some polynomial maximizer". At $D < 0$, (C-step) is equivalent to "$D$ is attained and (P) holds". At $D = 0$, it is equivalent to "$D$ is attained and $\lambda \in \Gamma$". Whether (C-step) holds does not depend on the coordinate: it holds in the frame $(B, L, W)$ if and only if it holds in every frame $(B, L, W')$.

Status: a result of this project from the degp research notes, checked by the referee report on them, with the label (C-step) of the repair R3 of the report.

This statement is not in Lean.

*Proof.* By Proposition 9.32.3, part 2, $D \le 0$. So $D < 0$ or $D = 0$.

Let $[g]_L$ contain a t-coordinate. Proposition 9.42.1 gives that $D$ is attained and $D - \lambda \in \Gamma$. If $D < 0$, Theorem 9.68.1 gives (P-all) for every polynomial maximizer.

Conversely, let (C-step) hold. If $D < 0$, Corollary 9.68.2, from 4 to 1, gives a t-coordinate in the class. If $D = 0$, then $D - \lambda \in \Gamma$ says $\lambda \in \Gamma$, and Corollary 9.52.5 gives a t-coordinate.

The other forms. At $D < 0$, Corollary 9.68.2 shows that "$D$ attained and some polynomial maximizer satisfies (P-all)", "$D$ attained and (P)" and the existence of a t-coordinate are equivalent. At $D = 0$, Corollary 9.52.5 gives the last form. The statement "$[g]_L$ contains a t-coordinate of $L$ over $B$" does not mention $W$. So (C-step) in one frame $(B, L, W)$ is equivalent to (C-step) in each frame $(B, L, W')$. $\square$

At $D < 0$ the coset condition $D - \lambda \in \Gamma$ follows from the other two parts of (C-step), since they give a t-coordinate, and Proposition 9.42.1, part 3, then gives the coset condition. We keep it in (C-step) because Proposition 9.75.4 and Lemma 9.75.5 use it.

In the Setting, let $L_i$ have a t-coordinate over $B$. By Proposition 9.70.9, part 1, (DEG-p) at the index $i$ holds if and only if $[g_i]_{L_i}$ contains a t-coordinate of $L_i$ over $B$. By Theorem 9.75.2 this is (C-step) at step $i$. It depends only on the extension $L_{i + 1}/L_i$, not on the Artin-Schreier generator. Indeed, if $L_i(\theta') = L_i(\theta_i)$ and $\wp(\theta') \in L_i$, then $\theta' = j\theta_i + c$ with $j \in \mathbb{F}_p^\times$ and $c \in L_i$, so $\wp(\theta') = jg_i + \wp(c)$. Multiplication by $j$ maps $[g_i]_{L_i}$ onto $[jg_i]_{L_i}$, and it maps a t-coordinate $V$ to the t-coordinate $jV$ (Lemma 9.32.2, part 2, and Exercise 2).

Question 9.59.26 in this form. Let $(B, L, W)$ be a frame over $k(y)$ with an algebraically maximal base $B = h(k(y, z))$, and let $\wp(\theta) = g$ be a defect step over $L$. At this step, Question 9.59.26 asks for ($\alpha$) of Proposition 9.70.9, part 1. By Proposition 9.70.9, part 1, and Theorem 9.75.2, this is (C-step) for the class $[g]_L$. So the choice of the coordinate $W'$ in Question 9.59.26 does not matter. The quantifier over $B$, $L$ and the defect step remains.

The next theorem makes the dependence between Questions 9.70.11 and 9.70.12 exact.

**Theorem 9.75.3 (the exact split).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7, with $B$ algebraically maximal, and let $\wp(\theta) = g$ be a defect step over $L$.

1. $[g]_L$ has a representative of degree $p$ form in some frame $(B, L, W')$ if and only if (C-step) holds for $[g]_L$, or $[g]_L$ has a representative of degree $p$ form with (BAL) in some frame $(B, L, W')$.
2. If (C-step) holds for $[g]_L$, then every representative of degree $p$ form of $[g]_L$, in every frame $(B, L, W')$, is in case (0) with $\vartheta + a_1 \ne 0$ or in case (i). None satisfies (BAL).
3. If (C-step) fails for $[g]_L$, then every representative of degree $p$ form of $[g]_L$, in every frame $(B, L, W')$, satisfies (BAL). So, for this class, exactly one of Questions 9.70.11 and 9.70.12 has a negative answer.
4. (C-step) holds for $[g]_L$ if and only if both questions have positive answers for this class. In the Setting, if $L_i$ has a t-coordinate over $B$, then (DEG-p) at the index $i$, (C-step) at step $i$, and positive answers to both questions for $[g_i]_{L_i}$ are equivalent.

Status: a result of this project from the degp research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Theorem 9.70.7, for each representative of degree $p$ form in a frame $(B, L, W')$, exactly one of two things holds. Either $[g]_L$ contains a t-coordinate, and then the representative is in case (0) with $\vartheta + a_1 \ne 0$ or in case (i) (Proposition 9.68.6, consequence (c)). Or the representative satisfies (BAL).

Let (C-step) hold. Then $[g]_L$ contains a t-coordinate $V$ (Theorem 9.75.2). So no representative satisfies (BAL), which is part 2. Also $V = 0 + 1 \cdot V + 0 \cdot V^p$ is a representative of degree $p$ form in the frame $(B, L, V)$. This gives part 1 in this case.

Let (C-step) fail. Then $[g]_L$ contains no t-coordinate, so every representative of degree $p$ form satisfies (BAL). This is the first claim of part 3, and it gives part 1 in this case. If the class has a representative of degree $p$ form, it satisfies (BAL), so Question 9.70.11 has a positive answer and Question 9.70.12 a negative one. If the class has none, Question 9.70.11 has a negative answer, and Question 9.70.12 has a positive answer, vacuously.

Part 4 follows from parts 2 and 3, and from the paragraph after Theorem 9.75.2. $\square$

Neither question alone gives (C-step) at an arbitrary class. A positive answer to Question 9.70.11 excludes only the failure (F-u) of Theorem 9.75.8 (Proposition 9.75.7). A positive answer to Question 9.70.12 gives (C-step) only at classes that have a representative of degree $p$ form.

### Part B. Index arithmetic and the coset up the tower

The criterion has three parts. The coset part interacts with the indices of the polynomial maximizers, because each index of a maximizer fixes the frame supremum modulo $\Gamma$.

**Proposition 9.75.4 (index arithmetic).** Let $(B, L, W)$ be a frame, and let $[g]_L$ be a defect class with $D = D_B(g) < \infty$ attained. Let $F$ be a polynomial maximizer, and put $n = \operatorname{ord}(\lambda)$.

1. For every $j \in M(F)$, $j$ is a power of $p$, and $D - j\lambda = \beta_j(F) \in \Gamma$.
2. If $D - \lambda \in \Gamma$, in particular if $[g]_L$ contains a t-coordinate, then $n$ divides $j - 1$ for every $j \in M(F)$.
3. Let $n = \infty$ or $p \mid n$. Then $[g]_L$ contains a t-coordinate if and only if $D - \lambda \in \Gamma$. In that case every polynomial maximizer has $M = \{1\}$, so (P) holds.
4. Let $\lambda \notin \mathbb{Q}\Gamma$, that is, $n = \infty$.
   - (a) The value $D = 0$ is not attained. So $D < 0$.
   - (b) $M(F) = \{j_D\}$ is a single index. It is the same for all polynomial maximizers, and it is fixed by $D - j_D\lambda \in \Gamma$.
   - (c) $[g]_L$ contains a t-coordinate if and only if $j_D = 1$.
   - (d) If $j_D > 1$, then $\beta_{j_D}(F) \notin p\Gamma$ for every polynomial maximizer $F$.
   - (e) No representative of degree $p$ form in this frame is in case (iii).
   - (f) If a representative of degree $p$ form in this frame is an attained obstruction, then $D \notin \lambda + \Gamma$, and $j_D = p$.
5. If $D = 0$, then $\lambda \in p^{-s}\Gamma$ for some $s \ge 0$. So $n$ is a power of $p$.
6. Let $\lambda \in \Gamma$. If $D < 0$ and $D \in p\Gamma$, then $[g]_L$ contains a t-coordinate. If $D < 0$ and $D \notin p\Gamma$, then $[g]_L$ contains a t-coordinate if and only if some (equivalently, every) polynomial maximizer has $M = \{1\}$ (Proposition 9.32.3, part 5). If $D = 0$, then $[g]_L$ contains a t-coordinate (Corollary 9.52.5).

Status: a result of this project from the degp research notes, checked by the referee report on them, with the repair R4 of the report in part 6.

This statement is not in Lean.

*Proof.* Since $\mu_F = D < \infty$, the polynomial $F$ is nonconstant, and $M(F)$ is not empty.

(1) By Proposition 9.26.18, part 2, $M(F)$ consists of powers of $p$. For $j \in M(F)$, $\beta_j(F)$ is the value of the nonzero element $F^{[j]}(W)$ of $L$, so it lies in $\Gamma$. And $w_j(F) = \beta_j(F) + j\lambda = \mu_F = D$.

(2) By part 1, $(j - 1)\lambda = (D - \lambda) - (D - j\lambda) \in \Gamma$.

(3) If $[g]_L$ contains a t-coordinate, then $D - \lambda \in \Gamma$ by Proposition 9.42.1, part 3. Conversely, let $D - \lambda \in \Gamma$, and let $j = p^s \in M(F)$. By part 2, $(p^s - 1)\lambda \in \Gamma$. If $n = \infty$, this forces $p^s - 1 = 0$. If $p \mid n$ and $s \ge 1$, then $n$ divides $p^s - 1$, which is prime to $p$. This is impossible. So $s = 0$, and $M(F) = \{1\}$. Then $w_1(F) < w_i(F)$ for each $i \ge 2$, and Lemma 9.26.10, part 2, makes $F(W)$ a t-coordinate of $L$ over $B$. It lies in $[g]_L$.

(4) (a) Let $D = 0$ be attained. By Proposition 9.32.3, part 1, there is a polynomial maximizer $F$, and $M(F)$ is not empty. For $j \in M(F)$, part 1 gives $j\lambda = -\beta_j(F) \in \Gamma$. This contradicts $\lambda \notin \mathbb{Q}\Gamma$. By Proposition 9.32.3, part 2, $D \le 0$, so $D < 0$.

(b) If $j \ne j'$ both satisfy $D - j\lambda \in \Gamma$ and $D - j'\lambda \in \Gamma$, then $(j - j')\lambda \in \Gamma$, which is false. With part 1 this gives $M(F) = \{j_D\}$ for every polynomial maximizer.

(c) If $j_D = 1$, then Lemma 9.26.10, part 2, makes $F(W)$ a t-coordinate. If $[g]_L$ contains a t-coordinate, then $D - \lambda \in \Gamma$ (Proposition 9.42.1, part 3), so $j_D = 1$ by part (b).

(d) Let $j_D > 1$, and suppose that $\beta_{j_D}(F) \in p\Gamma$ for some polynomial maximizer $F$. Since $M(F) = \{j_D\}$, the maximizer $F$ satisfies (P-all). By part (a), $D < 0$. Corollary 9.68.2, from 3 to 1, gives a t-coordinate, and then $j_D = 1$ by part (c). This is a contradiction.

(e) Case (iii) forces $\lambda \in \frac1p\Gamma \setminus \Gamma$ (Lemma 9.35.5, part 1).

(f) By Theorem 9.35.3, part 2, $D = \chi = p(\delta + \lambda)$, the polynomial $F_{b_0}$ is a polynomial maximizer, and $p \in M(F_{b_0})$. So $j_D = p$ by part (b). By Theorem 9.35.3, part 0, $p\delta \in \Gamma$, so $D \in p\lambda + \Gamma$. If also $D \in \lambda + \Gamma$, then $(p - 1)\lambda \in \Gamma$, which is false.

(5) As in part 4(a), $j\lambda = -\beta_j(F) \in \Gamma$ for some $j = p^s \in M(F)$.

(6) Proposition 9.32.3, part 5, gives the claims at $D < 0$, since $D$ is attained. At $D = 0$, $D$ is attained by hypothesis, and Corollary 9.52.5 gives a t-coordinate. $\square$

Up the tower, the coset of the distance changes in a fixed way at each step.

**Lemma 9.75.5 (the coset lemma).** In the Setting, let $i \le n$, and assume that (C-step) holds at step $j$ for every $j < i$.

1. Each $L_j$ with $j \le i$ has a t-coordinate over $B$. So (C-step) at step $j$ is defined for $j \le i$.
2. For $j \le i$, the coset $\lambda_j + \Gamma'$ is well defined.
3. $p\lambda_{j + 1} \equiv \lambda_j \pmod{\Gamma'}$ for $j < i$, and $p^i\lambda_i \equiv \lambda_0 \pmod{\Gamma'}$.
4. $\lambda_0 + \Gamma' = \operatorname{dist}(t, B) + \Gamma'$, where $t$ is the element of Theorem 9.59.22, part 1.

Status: a result of this project from the degp research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Theorem 9.59.22, part 1, $t$ is a t-element over $B$, $L_0 = B(t)^h$, and $L_0$ is immediate over $B$. So $(B, L_0, t)$ is a frame, as in the proof of Theorem 9.59.22, part 2, and $t$ is a t-coordinate of $L_0$ over $B$. This gives part 4, once part 2 holds.

Let $j < i$, and let $L_j$ have a t-coordinate over $B$. By (C-step) at step $j$ and Theorem 9.75.2, $[g_j]_{L_j}$ contains a t-coordinate $V_j$ of $L_j$ over $B$. By Proposition 9.42.1, parts 1 and 3, $\operatorname{dist}(V_j, B) = D_j$ and $D_j - \lambda_j \in \Gamma'$. Let $\theta'_j \in \theta_j + L_j$ satisfy $\wp(\theta'_j) = V_j$. The element $V_j = 0 + 1 \cdot V_j + 0 \cdot V_j^p$ is a representative of degree $p$ form in the frame $(B, L_j, V_j)$, with the $B$-point $(0, 0)$. Proposition 9.59.20, parts 2 and 3, gives $L_{j + 1} = B(\theta'_j)^h$, and $(B, L_{j + 1}, \theta'_j)$ is a frame. So $\theta'_j$ is a t-coordinate of $L_{j + 1}$ over $B$. By Lemma 9.75.1, part 3, $D_j = \operatorname{dist}(V_j, B) = p\operatorname{dist}(\theta'_j, B)$. With $\lambda_{j + 1} = \operatorname{dist}(\theta'_j, B)$ we get $p\lambda_{j + 1} = D_j \equiv \lambda_j \pmod{\Gamma'}$. By induction on $j$, this gives part 1 and the first claim of part 3.

Part 2 is Lemma 9.40.5 for the frames $(B, L_j, W)$. For the second claim of part 3, $p^i\lambda_i - \lambda_0 = \sum_{j < i}p^j(p\lambda_{j + 1} - \lambda_j)$, and each term lies in $\Gamma'$. $\square$

**Corollary 9.75.6 (the coset constraints).** Under the hypothesis of Lemma 9.75.5:

1. If $\lambda_0 \notin \mathbb{Q}\Gamma'$, then $\lambda_i \notin \mathbb{Q}\Gamma'$. So Proposition 9.75.4, part 4, applies at step $i$. The value $D_i = 0$ is not attained, case (iii) does not occur in any frame $(B, L_i, W)$, and (C-step) at step $i$ holds if and only if $D_i < 0$ is attained and $j_{D_i} = 1$.
2. If $\lambda_0 \notin \mathbb{Z}[1/p]\Gamma'$, then $\lambda_i \notin \mathbb{Z}[1/p]\Gamma'$. So $D_i = 0$ is not attained (Proposition 9.75.4, part 5), and case (iii) does not occur in any frame $(B, L_i, W)$.
3. Case (iii) in a frame $(B, L_0, W)$ needs $\lambda_0 \in \frac1p\Gamma' \setminus \Gamma'$. Case (iii) in a frame $(B, L_i, W)$ with $i \ge 1$ needs $\lambda_i \in \frac1p\Gamma' \setminus \Gamma'$, and then $\lambda_0 \in \Gamma'$.
4. A t-coordinate in $[g_i]_{L_i}$ at a step with $D_i = 0$ needs $\lambda_i \in \Gamma'$, and so $\lambda_0 \in \Gamma'$.

Status: a result of this project from the degp research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) and (2). If $\lambda_i \in \mathbb{Q}\Gamma'$, then $\lambda_0 \equiv p^i\lambda_i \pmod{\Gamma'}$ lies in $\mathbb{Q}\Gamma'$. If $\lambda_i \in p^{-s}\Gamma'$, then $\lambda_0 \in p^{i - s}\Gamma' + \Gamma' \subseteq \mathbb{Z}[1/p]\Gamma'$. Case (iii) needs $\lambda_i \in \frac1p\Gamma'$ (Lemma 9.35.5, part 1), and $\frac1p\Gamma' \subseteq \mathbb{Z}[1/p]\Gamma'$.

(3) Lemma 9.35.5, part 1, in the frame $(B, L_i, W)$. The distance of $W$ lies in $\lambda_i + \Gamma'$. If $i \ge 1$, then $p\lambda_i \in \Gamma'$, so $p^i\lambda_i \in \Gamma'$, and $\lambda_0 \in \Gamma'$ by Lemma 9.75.5, part 3.

(4) Corollary 9.52.5 gives $\lambda_i \in \Gamma'$, and then $\lambda_0 \equiv p^i\lambda_i \in \Gamma'$. $\square$

### Part C. The three failure modes

A representative of degree $p$ form already decides attainment over an algebraically maximal base.

**Proposition 9.75.7 (a representative of degree $p$ form forces attainment).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7, with $B$ algebraically maximal, and let $\wp(\theta) = g$ be a defect step over $L$. If $[g]_L$ has a representative of degree $p$ form in some frame $(B, L, W')$, then $D_B(g)$ is attained. So, if $D_B(g)$ is not attained, Question 9.70.11 has a negative answer for this class.

Status: a result of this project from the degp research notes, checked by the referee report on them. It uses Remark 9.59.21, part 1, in the form of the repair R11 of the report.

This statement is not in Lean.

*Proof.* The obstruction of Definition 9.35.1 depends only on $\delta$, $\chi$ and $\xi$, which do not involve $a_0$. By Remark 9.59.21, part 1, no representative $a_0 + a_1W' + uW'^p$ with $a_0, a_1, u \in B$ is an unattained obstruction over the algebraically maximal $B$. By Lemma 9.75.1, part 1, $D_B(g) < \infty$. So Proposition 9.68.6, consequence (a), in the frame $(B, L, W')$ shows that $D_B(g)$ is attained. The number $D_B(g)$ does not depend on the frame. $\square$

**Theorem 9.75.8 (the three failure modes).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7, with $B$ algebraically maximal, let $\wp(\theta) = g$ be a defect step over $L$, and put $D = D_B(g)$. Then (C-step) fails for $[g]_L$ if and only if exactly one of the following holds.

- (F-u) $D$ is not attained.
- (F-0) $D = 0$ is attained, and $\lambda \notin \Gamma$. Then $\lambda \in p^{-s}\Gamma \setminus \Gamma$ for some $s \ge 1$ (Proposition 9.75.4, part 5).
- (F-P) $D < 0$ is attained, and some (equivalently, every) polynomial maximizer $F$ has an index $j \in M(F)$ with $j \ge 2$ and $\beta_j(F) \notin p\Gamma$.

The three conditions do not depend on the coordinate $W$. Also:

1. Under (F-u), $[g]_L$ has no representative of degree $p$ form in any frame $(B, L, W')$, so Question 9.70.11 has a negative answer for this class.
2. A representative of degree $p$ form in case (iii), in some frame $(B, L, W')$, satisfies (BAL), and its class is in (F-0).
3. A representative of degree $p$ form that is an attained obstruction, in some frame $(B, L, W')$, satisfies (BAL), and its class is in (F-P). The polynomial $F_{b_0}$ of that frame is a witness, with $j = p$ and $\beta_p(F_{b_0}) = p\delta \notin p\Gamma$.
4. The coset failure "$D$ is attained and $D \notin \lambda + \Gamma$" lies in (F-0) if $D = 0$, and in (F-P) if $D < 0$.

In the Setting, at a step $i$ at which $L_i$ has a t-coordinate over $B$, we say that the step is in (F-u), (F-0) or (F-P) when its class is.

Status: a result of this project from the degp research notes, checked by the referee report on them, with the labels (F-u), (F-0) and (F-P) of the repair R3 of the report.

This statement is not in Lean.

*Proof.* By Lemma 9.75.1, part 1, $D \le 0$. The three conditions are exclusive by their conditions on $D$. If $D$ is not attained, (C-step) fails. Let $D$ be attained. At $D < 0$, Theorem 9.75.2 says that (C-step) fails exactly when no polynomial maximizer satisfies (P-all). By Corollary 9.68.2, from 3 to 4, this is the same as: some polynomial maximizer fails (P-all), or equivalently every polynomial maximizer fails it. This is (F-P). At $D = 0$, (C-step) fails exactly when $\lambda \notin \Gamma$. This is (F-0).

Independence of $W$. The number $D$ and its attainment do not depend on the frame. The coset $\lambda + \Gamma$ is the same for all t-coordinates of $L$ over $B$ (Lemma 9.40.5). At $D < 0$ attained, (F-P) is equivalent to the statement that $[g]_L$ contains no t-coordinate, which does not mention $W$.

(1) This is Proposition 9.75.7.

(2) By the paragraph after Theorem 9.70.7, the representative satisfies (BAL). By Proposition 9.68.6, part 3, and $D < \infty$, $D = 0$ is attained. By Lemma 9.35.5, part 1, the distance of $W'$ lies in $\frac1p\Gamma \setminus \Gamma$, and so does $\lambda$, by Lemma 9.40.5.

(3) By the paragraph after Theorem 9.70.7, the representative satisfies (BAL). By Proposition 9.68.6, part 4, $D = \chi < 0$ is attained, and by Theorem 9.35.3, part 2, $F_{b_0}$ is a polynomial maximizer with $p \in M(F_{b_0})$. Its $p$-th Hasse derivative is the constant $u - b_0^p = (\vartheta - b_0)^p$, of the value $p\delta$. By Theorem 9.35.3, part 0, $p\delta \in \Gamma \setminus p\Gamma$.

(4) A coset failure excludes a t-coordinate (Proposition 9.42.1, part 3). So (C-step) fails, and $D$ decides the case. $\square$

**Corollary 9.75.9 (classes with a representative of degree $p$ form, and sufficient conditions).** In the Setting, let $L_i$ have a t-coordinate over $B$.

1. Let $[g_i]_{L_i}$ meet $V_B$ for some frame $(B, L_i, W)$. Then $D_i$ is attained (Proposition 9.75.7). (DEG-p) holds at the index $i$ if and only if the representative is in case (0) with $\vartheta + a_1 \ne 0$ or in case (i), that is, if and only if it does not satisfy (BAL) (Theorem 9.75.3). If (DEG-p) fails at the index $i$, the step is in (F-0) through case (iii) or in (F-P) through an attained obstruction (Theorem 9.75.8, items 2 and 3).
2. In part 1, if $\lambda_i \in \Gamma'$, case (iii) is empty (Lemma 9.35.5, part 1), so only the attained obstruction remains. Under the hypothesis of Corollary 9.75.6, part 1 or part 2, case (iii) is also excluded.
3. (C-step) holds at step $i$, and so (DEG-p) holds at the index $i$, in each of the following cases.
   - (a) $D_i < 0$ is attained, and one polynomial maximizer satisfies (P-all). This includes a maximizer with $M(F) = \{1\}$, and a maximizer with $\beta_j(F) \in p\Gamma'$ for every $j \in M(F)$ with $j \ge 2$ (Corollary 9.68.2).
   - (b) $D_i$ is attained, $D_i - \lambda_i \in \Gamma'$, and $\operatorname{ord}(\lambda_i) = \infty$ or $p \mid \operatorname{ord}(\lambda_i)$ (Proposition 9.75.4, part 3).
   - (c) $D_i < 0$ is attained, $\lambda_i \notin \mathbb{Q}\Gamma'$, and $j_{D_i} = 1$ (Proposition 9.75.4, part 4).
   - (d) $D_i = 0$ is attained, and $\lambda_i \in \Gamma'$ (Corollary 9.52.5).
   - (e) Some frame $(B, L_i, W)$ gives a representative of degree $p$ form in case (0) with $\vartheta + a_1 \ne 0$ or in case (i) (Proposition 9.68.6, part 1).

Status: a result of this project from the degp research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Part 1 collects the cited results with Theorem 9.75.3 and the paragraph after Theorem 9.75.2. Part 2 is Lemma 9.35.5, part 1, with Corollary 9.75.6. Part 3 is Theorem 9.75.2 with the cited results. In (b), (c) and (d) the coset of the distance of $W$ is $\lambda_i + \Gamma'$ (Lemma 9.40.5). $\square$

**Remark 9.75.10 (the second level form).** Suppose that $L_i$ is framed by a generating pair $(s_1, s_2)$, and read the second level results in tier (d) of Theorem 9.49.6. Then $B = h(k(y, s_1))$ is the base of the standard frame $\mathcal{F}_2 = (B, L_i, s_2)$, so $V_2 = V_B$ for $W = s_2$. Assume (SHI), and that the class of the step meets $V_1$ and $V_2$.

- If the step is balanced, $D$ is attained in both standard frames (Theorem 9.68.13). Over $B$, attainment already follows from Proposition 9.75.7, without (Bal).
- If $s_1$ is a partner of the step, (DEG-p) holds at the step (Proposition 9.70.9, part 1).
- If neither $s_1$ nor $s_2$ is a partner, every element of the nine term family in the class is in (D-aa), or in (D-33) with $s_g = 0$ (Proposition 9.40.16, part 4). The class meets $V_2 = V_B$, so by Theorem 9.75.3 this is the (BAL) branch in $\mathcal{F}_2$.
- If $s_1$ is not a partner but $s_2$ is, the step fails (DEG-p) through a representative with (BAL) in $\mathcal{F}_2$ (Theorem 9.75.3). Section 9.40 does not describe that configuration.

So for steps framed by a generating pair, under (SHI), with the class meeting $V_1$ and $V_2$, the open part of (DEG-p) is (BAL) in $\mathcal{F}_2$. When neither element is a partner, it is (D-aa) or (D-33). Neither configuration has a known example or a known contradiction (Section 9.40, and the paragraph after Theorem 9.68.13). For the pair $(t_1, t_2)$ of data in cell 4 the hypothesis of algebraic maximality fails: neither $E_{t_1}$ nor $E_{t_2}$ is algebraically maximal (Proposition 9.59.8).

Status: a remark of this project from the degp research notes, checked by the referee report on them, in the form of the repair R5 of the report.

This statement is not in Lean.

### Part D. The Shadow Lemma

The failure (F-P) and the balanced representatives come from one mechanism. Let $F$ be a polynomial representative whose top index has a value outside $p\Gamma$. Near $W$, the values $F(b)$ with $b \in B$ lie in ramified classes over $B$, and the largest values of these classes are fixed by the frame. We call these classes the shadows of the step over $B$.

**Lemma 9.75.11 (the Shadow Lemma).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7, with $B$ algebraically maximal, and let $\wp(\theta) = g$ be a defect step over $L$. Let $F$ be a polynomial representative of $[g]_L$ with $J = J(F) \ge 2$ and $\beta_J(F) \notin p\Gamma$, and put $\mu = \mu_F$. Then there is $\gamma_0 < \lambda$ such that, for every $b \in B$ with $\gamma_b = \nu(W - b) > \gamma_0$:

1. $\nu(F(W) - F(b)) = r_b(F) = \beta_J(F) + J\gamma_b$. Also, $r_b(F) < \mu \le 0$, and $r_b(F) \in \Gamma \setminus p\Gamma$.
2. The class $[F(b)]_B$ is ramified, and its largest value is exactly $r_b(F)$.
3. The class $[F(b)]_L$ has the same set of values as $[F(b)]_B$.

Such $b$ exist.

Status: a result of this project from the degp research notes, checked by the referee report on them, with the repair R6 of the report.

This statement is not in Lean.

*Proof.* By Lemma 9.75.1, part 1, $F$ is nonconstant, $D = D_B(g) < \infty$, and every element of $[g]_L$ has a negative value in $p\Gamma$. By Proposition 9.26.18, part 2, $J$ is a power of $p$, so $J \ge p$.

The choice of $\gamma_0$. We need two finite sets of strict inequalities, each true on an interval $(\gamma', \lambda)$.

- For each $i \in S(F)$, put $h = F^{[i]} \ne 0$. Proposition 9.26.18, part 1, gives $\nu(h^{[k]}(W)) + k\lambda > \nu(h(W))$ for every $k \ge 1$ with $h^{[k]} \ne 0$. There are finitely many such $k$. So for $\gamma < \lambda$ close enough to $\lambda$, $\nu(h^{[k]}(W)) + k\gamma > \nu(h(W))$ for all of them.
- For each $i \in S(F)$ with $i > J$, we have $w_i(F) > \mu$, since $J$ is the largest element of $M(F)$. We need $(i - J)(\lambda - \gamma) < w_i(F) - \mu$.

Let $\gamma_0 < \lambda$ be larger than the lower ends of all these intervals. The distance $\lambda$ is the supremum of $\nu(W - B)$, and it is not attained. So there are $b \in B$ with $\gamma_b \in (\gamma_0, \lambda)$.

(1) Fix such a $b$, and put $\varepsilon = \lambda - \gamma_b > 0$. For $i \in S(F)$ and $h = F^{[i]}$, Taylor's formula at $W$ gives $h(b) = \sum_{k \ge 0}h^{[k]}(W)(b - W)^k$. By the first choice, the terms with $k \ge 1$ have values greater than $\nu(h(W))$. So $\nu(F^{[i]}(b)) = \beta_i(F)$. Taylor's formula at $b$ gives
$$F(W) - F(b) = \sum_{i \in S(F)}F^{[i]}(b)(W - b)^i.$$
The $i$-th term has the value $\beta_i(F) + i\gamma_b = w_i(F) - i\varepsilon$.

- For $i \in M(F)$ with $i < J$, this is $\mu - i\varepsilon > \mu - J\varepsilon$.
- For $i \notin M(F)$ with $i < J$, it is $w_i(F) - i\varepsilon > \mu - i\varepsilon > \mu - J\varepsilon$.
- For $i > J$, it is $w_i(F) - i\varepsilon > \mu - J\varepsilon$, by the second choice.

So the term $i = J$ is the only term of the least value, and $\nu(F(W) - F(b)) = \mu - J\varepsilon = \beta_J(F) + J\gamma_b$. Then $r_b(F) < \mu$. By Proposition 9.26.6, $\mu = \operatorname{dist}(F(W), B) \le D$, and $D \le 0$ since $D < \infty$ (Proposition 9.32.3, part 2). The value $\beta_J(F)$ lies in $\Gamma$, since $F^{[J]}(W)$ is a nonzero element of $L$. Since $J = p^s$ with $s \ge 1$ and $\gamma_b \in \Gamma$, we have $J\gamma_b \in p\Gamma$. With $\beta_J(F) \notin p\Gamma$ this gives $r_b(F) \in \Gamma \setminus p\Gamma$.

(2) and (3). Put $R_b = F(W) - F(b)$, so $\nu(R_b) = r_b(F)$, and every element of $[g]_L$ has the form $e + R_b$ with $e \in [F(b)]_L$. Indeed $F(W) + \wp(c) = (F(b) + \wp(c)) + R_b$ for $c \in L$. By Lemma 9.28.1, part 3, the class $[F(b)]_B$ is trivial, ramified or a defect class.

The class is not trivial. Otherwise $F(b) = \wp(c)$ with $c \in B$, and $R_b = F(W) - \wp(c)$ lies in $[g]_L$. Its value $r_b(F)$ is not in $p\Gamma$, which contradicts Lemma 9.75.1, part 1.

The class is not a defect class. By Lemma 9.28.2, a defect class over $B$ gives an immediate extension of $B$ of degree $p$, which contradicts the algebraic maximality of $B$.

Part 3. Let $\wp(\eta) = F(b)$. The elements of $[F(b)]_B$ are the elements $\wp(\eta - c)$ with $c \in B$. If $\nu(\eta - c) \ge 0$ for some $c \in B$, then $\wp(\eta - c) \in B$ has a value at least $0$, and the class is trivial by Lemma 9.28.1, part 1. This is excluded. So $\nu(\eta - c) < 0$ for every $c \in B$, and then $\nu(\wp(\eta - c)) = p\nu(\eta - c)$. Since the class is ramified, it has a largest value $\gamma(b)$. So $\nu(\eta - B)$ has the largest element $\gamma(b)/p$, and $\operatorname{dist}(\eta, B)$ is finite. The element $\eta$ is algebraic over $B$, so Lemma 9.32.18 gives $\{\nu(\eta - c) : c \in L\} = \{\nu(\eta - c) : c \in B\}$. All these values are negative, so the elements $\wp(\eta - c)$ with $c \in L$, which form $[F(b)]_L$, have the values $p\nu(\eta - c)$. The two sets of values agree.

The rest of part 2. By part 3, $[F(b)]_L$ has the largest value $\gamma(b)$, and $\gamma(b) < 0$, $\gamma(b) \notin p\Gamma$. Suppose that $\gamma(b) \ne r_b(F)$. Take $e \in [F(b)]_L$ with $\nu(e) = \gamma(b)$. Then $e + R_b \in [g]_L$ has the value $\min(\gamma(b), r_b(F))$, which is not in $p\Gamma$. This contradicts Lemma 9.75.1, part 1. So $\gamma(b) = r_b(F)$. $\square$

The degree $p$ case. Let $a_0 + a_1W + uW^p$ be an attained obstruction, with $\nu(\vartheta - b_0) = \delta$. For $F = F_{b_0} = a_0 + (a_1 + b_0)X + (u - b_0^p)X^p$ we have $J = p$ and $\beta_p(F) = p\delta \notin p\Gamma$ (Theorem 9.75.8, item 3). Also $F_{b_0}(b) = a_0(b) - \wp(b_0b)$, so $[F_{b_0}(b)]_B = [a_0(b)]_B$, and $r_b(F) = p(\delta + \nu(W - b)) = r_b$. So Lemma 9.75.11 gives item 2 of (BAL). For $F_{b_0}$ the first choice of $\gamma_0$ is empty, because $F^{[1]}$ and $F^{[p]}$ are constants, and there is no index above $J = p$. So the conclusion holds for every $b \in B$. Case (iii) is the same with $F_{-a_1} = a_0 + c^pX^p$, where $c = \vartheta + a_1$ and $F_{-a_1}(b) = a_0(b) + \wp(a_1b)$. So the translate classes of (BAL) in Theorem 9.70.7 are the case $J = p$ of the Shadow Lemma.

**Corollary 9.75.12 (failures with a bad top index are balanced over the base).** In the situation of Lemma 9.75.11:

1. $s_g > r_b(F)$ for every $b \in B$ with $\gamma_b > \gamma_0$. So $s_g \ge \mu_F$.
2. If $F$ is a polynomial maximizer with $J(F) \ge 2$ and $\beta_{J(F)}(F) \notin p\Gamma$, then $s_g = D_B(g)$.
3. If $[g]_L$ is in (F-P), or has a representative of degree $p$ form with (BAL) in some frame $(B, L, W')$, then $s_g = D_B(g)$.

Status: a result of this project from the degp research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The elements of $[g]_L$ have values in $p\Gamma$ (Lemma 9.75.1, part 1), so none has the value $r_b(F)$. The class $[F(b)]_L$ is the set of the elements $e' - R_b$ with $e' \in [g]_L$, and $\nu(e' - R_b) = \min(\nu(e'), r_b(F))$. By Lemma 9.75.11, parts 2 and 3, the largest value of $[F(b)]_L$ is $r_b(F)$. So some $e' \in [g]_L$ has $\nu(e') > r_b(F)$, and $s_g > r_b(F)$. As $\gamma_b$ increases to $\lambda$, $r_b(F) = \mu_F - J(\lambda - \gamma_b)$ increases to $\mu_F$.

(2) Always $s_g \le D_B(g)$, since $\operatorname{dist}(e, B) \ge \nu(e - 0) = \nu(e)$. With part 1 and $\mu_F = D_B(g)$ we get $s_g = D_B(g)$.

(3) Let $[g]_L$ be in (F-P), and take a polynomial maximizer $F$ with $j \in M(F)$, $j \ge 2$ and $\beta_j(F) \notin p\Gamma$. While $\beta_{J(F)}(F) \in p\Gamma$, apply the top-index peeling of the proof of Corollary 9.68.2 (Remark 9.52.6). It uses only $\beta_J \in p\Gamma$ and $D < 0$. It gives a polynomial maximizer with $M$ reduced by $J$ and with the other numbers $\beta_i$, $i \in M$, unchanged. The index $j$ is never removed, since $\beta_j(F) \notin p\Gamma$. The largest index falls at each step. So the process stops at a polynomial maximizer whose top index $J' \ge j \ge 2$ has $\beta_{J'} \notin p\Gamma$. Apply part 2. For (BAL), Theorem 9.75.8, items 2 and 3, and the paragraph after Lemma 9.75.11 give the polynomial maximizer $F_{b_0}$ or $F_{-a_1}$, with the top index $p$ and $\beta_p = p\delta \notin p\Gamma$. Apply part 2. $\square$

**Remark 9.75.13 (an interpretation).** The computation in this remark is proved. Its reading is an interpretation, not a result. In Lemma 9.75.11, let $\wp(\theta_F) = F(W)$ with $\theta_F \in \theta + L$, and let $\wp(\eta_b) = F(b)$. Then $\wp(\theta_F - \eta_b) = R_b$ has the value $r_b(F) < 0$, so $\nu(\theta_F - \eta_b) = r_b(F)/p$. These values increase to $\mu_F/p$ as $b$ approaches $W$.

- When $F$ is a polynomial maximizer, $\theta_F$ is a t-element over $B$ with $\operatorname{dist}(\theta_F, B) = D/p$ (Lemma 9.75.1). It is approximated to within $r_b(F)/p$, which increases to $D/p$, by roots $\eta_b$ of ramified Artin-Schreier extensions of $B$, and never by elements of $B$ beyond $D/p$. So a failing step with a bad top index has its generator at the limit of ramified Artin-Schreier roots over $B$.
- This is the analogue of Proposition 9.68.14, part 2, where the configuration without a gap needs a family of first level defect classes $[a_0(b)]_{N_1}$. Over an algebraically maximal base that family cannot exist. Here the family consists of ramified classes, which exist in abundance (Lemma 9.28.1, part 2). So it gives no contradiction.
- The value arithmetic alone does not exclude (F-P) or (BAL). For any target values $r_b \in \Gamma \setminus p\Gamma$ that increase to $D$, there are elements of $B$ with these values, and each lies in a ramified class (Lemma 9.28.1, part 2). The only further constraint is coherence: $F(b) - F(b')$ must be close to $(F(W) - F(b')) - (F(W) - F(b))$, and this holds for any polynomial.
- So an exclusion of (F-P) must use the arithmetic of the base $B = h(k(y, s_1))$ itself, as Remark 9.68.16 uses Lemma 9.28.42 and the dominant index theorem for $N_1$. No such input over $E_{s_1}(y)$ is known.

Status: a remark of this project from the degp research notes, checked by the referee report on them, which accepts it as labelled: the computation is proved, the reading is heuristic.

This statement is not in Lean.

### Part E. Discrete value groups and the weights

**Remark 9.75.14 (the discrete case is empty).** By Lemma 9.1.3, $m \ge 1$. The group $\Gamma$ is discrete exactly when $m = 1$, because two values that are linearly independent over $\mathbb{Q}$ generate a dense subgroup of $\mathbb{R}$. Let $m = 1$. Then $\Gamma'$ is discrete too. Let $W$ be an element with $W \notin R$ and $R(W)/R$ immediate, over a field $R$ with a value group inside $\Gamma'$. By Lemma 9.2.2, part 2, applied with $\Gamma'$, $\operatorname{dist}(W, R) = \infty$. A t-element has a finite distance, so no element is a t-element over such a field. So there are no frames, the conclusion of Theorem 9.59.22, part 1, that $t$ is a t-element over $E_{s_1}(y)$ cannot hold, and the Setting of Section 9.75 is empty. The case $m = 1$ is settled by Theorem 9.2.4. This agrees with Volume 9, Section 4.2, which says that "the setting has content only for $m \ge 2$".

For $m \ge 2$ the group $\Gamma'$ is free of rank $m$ and dense in $\mathbb{R}$, and Parts A to D are all that is known. The rank enters only through $\mathbb{Q}\Gamma'$ (Proposition 9.75.4, part 4, and Corollary 9.75.6). Nothing in the finite generation of $\Gamma'$ excludes (F-u), (F-0) or (F-P). The relevant group is $\mathbb{R}/\Gamma'$, which is not finitely generated. So the finite generation of $\Gamma'$ gives no finiteness for the cosets $\lambda_i + \Gamma'$.

Status: a remark of this project from the degp research notes, checked by the referee report on them, in the form of the repair R7 of the report.

This statement is not in Lean.

**Proposition 9.75.15 ((Q-deg) in terms of weights).** Let $(B, L, W)$ be a frame, and let $g \in L$. Then $[g]_L$ has a representative of degree $p$ form in some frame $(B, L, W')$ if and only if there are a frame $(B, L, W'')$ and a polynomial representative $F$ in it with $I(F) \subseteq \{1, p\}$.

Status: a result of this project from the degp research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $F$ be a polynomial representative in the frame $(B, L, W'')$ with $I(F) \subseteq \{1, p\}$. If $I(F)$ is empty, $[F(W'')]_L$ meets $B$ (Lemma 9.35.25, part 4), and an element of $B$ is a representative of degree $p$ form. Otherwise Lemma 9.35.25 gives $b \in B$ and the frame $(B, L, W'' - b)$, in which $G = \sum_{i \in \{0\} \cup I(F)}F^{[i]}(b)X^i$ gives a representative $G(W'' - b)$ of the class. The polynomial $G$ has only the indices $0$, $1$ and $p$, so $G(W'' - b)$ is a representative of degree $p$ form. Conversely, for $F = a_0 + a_1X + uX^p$, the rule (Luc) of Section 9.52 gives $F^{[i]} = 0$ for $i \notin \{0, 1, p\}$, so $I(F) \subseteq \{1, p\}$. $\square$

### Part F. Balanced classes

A balanced representative is the failure of Question 9.70.12. Attainment does not exclude it.

**Proposition 9.75.16 (attainment cannot exclude (BAL)).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7, with $B$ algebraically maximal. Let $\wp(\theta) = g$ be a defect step over $L$, and assume that $[g]_L$ has a representative of degree $p$ form with (BAL) in some frame $(B, L, W')$. Put $D = D_B(g)$.

1. $D$ is attained: $D = 0$ in case (iii), and $D = \chi < 0$ for an attained obstruction. $D$ is attained by a polynomial maximizer, and $s_g = D$. So no conclusion of the form "$D$ is attained" or "$s_g = D$" excludes (BAL). The class contains no t-coordinate, and only two tests detect this: the coset test at $D = 0$ (Corollary 9.52.5, with $\lambda \notin \Gamma$ by Lemma 9.35.5, part 1), and the tie test at $D < 0$ (Corollary 9.68.2, with $\beta_p(F_{b_0}) = p\delta \notin p\Gamma$).

In parts 2 to 4, we are in the Setting, the step is the step $i$ of the tower, and (C-step) holds at step $j$ for every $j < i$.

2. A representative with (BAL) at step $i$ in case (iii) needs $\lambda_i \in \frac1p\Gamma' \setminus \Gamma'$. It needs $\lambda_0 \in \frac1p\Gamma' \setminus \Gamma'$ if $i = 0$, and $\lambda_0 \in \Gamma'$ if $i \ge 1$ (Corollary 9.75.6, part 3).
3. If $\lambda_0 \notin \mathbb{Z}[1/p]\Gamma'$, only the attained obstruction is possible, and $D_i \equiv p\lambda_i \pmod{\Gamma'}$. If also $\lambda_0 \notin \mathbb{Q}\Gamma'$, then $D_i \not\equiv \lambda_i \pmod{\Gamma'}$ (Proposition 9.75.4, part 4(f)).
4. In every case $s_{g_i} = D_i$, and for the representative $a_0 + a_1W' + uW'^p$ with (BAL), the classes $[a_0(b)]_B$ are ramified with the largest value $p(\delta + \nu(W' - b))$, for every $b \in B$.

Status: a result of this project from the degp research notes, checked by the referee report on them, with the repairs R8 and R9 of the report.

This statement is not in Lean.

*Proof.* (1) $D < \infty$ by Proposition 9.59.17 and Proposition 9.32.3, part 2. By the paragraph after Theorem 9.70.7, the representative is in case (iii) or is an attained obstruction. Proposition 9.68.6, parts 3 and 4, give the values of $D$ and their attainment. By Proposition 9.32.3, part 1, $D$ is attained by a polynomial maximizer. By Corollary 9.75.12, part 3, $s_g = D$. The class contains no t-coordinate by Theorem 9.70.7. The two tests are Theorem 9.75.8, items 2 and 3.

(2) This is Corollary 9.75.6, part 3.

(3) Case (iii) is excluded by Corollary 9.75.6, part 2. For an attained obstruction, $D_i = \chi = p(\delta + \lambda)$ with $p\delta \in \Gamma'$ (Theorem 9.35.3, parts 0 and 2), so $D_i \equiv p\lambda_i \pmod{\Gamma'}$. If $\lambda_0 \notin \mathbb{Q}\Gamma'$, then $\lambda_i \notin \mathbb{Q}\Gamma'$ (Corollary 9.75.6, part 1), and Proposition 9.75.4, part 4(f), applies.

(4) The first claim is part 1. The second is item 2 of (BAL), and it holds for every $b \in B$ by the paragraph after Lemma 9.75.11. $\square$

So attainment is a necessary condition for (BAL), not an obstruction to it. An argument that only proves attainment, as in Sections 9.52, 9.56 and 9.68, cannot give a positive answer to Question 9.70.12.

A balanced representative becomes a t-coordinate after a ramified purely inseparable base change of degree $p$.

**Proposition 9.75.17 (the base change $B' = B(\vartheta)$).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7, with $B$ algebraically maximal. Let $\wp(\theta) = g$ be a defect step over $L$, and let $a_0 + a_1W + uW^p$ be a representative of $[g]_L$ with (BAL), with $\vartheta = u^{1/p}$. Put $B' = B(\vartheta)$ and $L' = L(\vartheta)$.

1. $B'/B$ is purely inseparable of degree $p$. It is ramified, with the value group $\Gamma + \mathbb{Z}\delta$ and the residue field $k$.
2. $L' = B'(W)^h$, and $L'/B'$ is immediate.
3. $W$ is a t-element over $B'$ with $\operatorname{dist}(W, B') = \lambda$.
4. $V' = a_0 + (a_1 + \vartheta)W$ lies in $[g]_{L'}$. It is a t-element over $B'$ with $B'(V') = B'(W)$ and $\operatorname{dist}(V', B') = \xi$.
5. $L'(\theta)/L'$ is an immediate Artin-Schreier extension of degree $p$.

Status: a result of this project from the degp research notes, checked by the referee report on them, with Proposition 9.26.5, part 2, cited in part 3 as the report asks.

This statement is not in Lean.

*Proof.* (1) By item 1 of (BAL), $\delta$ is finite and attained. So $\vartheta \notin B$, and $B(\vartheta)/B$ is purely inseparable of degree $p$. As in the proof of Theorem 9.70.7, $p\delta \in \Gamma \setminus p\Gamma$, so $\delta \notin \Gamma$, and some $\vartheta - b_0$ with $b_0 \in B$ has the value $\delta$. Hence the value group of $B'$ contains $\Gamma + \mathbb{Z}\delta$, which has index $p$ over $\Gamma$. By the fundamental inequality, the ramification index is $p$, the value group is $\Gamma + \mathbb{Z}\delta$, and the residue field is $k$.

(2) The field $B'(W)^h$ contains $B(W)^h = L$ and $\vartheta$, so it contains $L(\vartheta) = L'$. Conversely, $L'$ is a finite extension of the henselian field $L$, so it is henselian, and it contains $B'(W)$. So $L' = B'(W)^h$. By Lemma 9.32.18, $\vartheta \notin L$, so $[L' : L] = p$, and $\nu(\vartheta - L) = \nu(\vartheta - B)$ has the largest value $\delta \notin \Gamma$. So $L'$ has the value group $\Gamma + \mathbb{Z}\delta$ and the residue field $k$, by the fundamental inequality. These are those of $B'$, so $L'/B'$ is immediate.

(3) $B'/B$ is algebraic, and $W$ is a t-element over $B$. Proposition 9.26.5, part 2, gives the claim.

(4) Since $u = \vartheta^p$, we have $g = a_0 + a_1W + (\vartheta W)^p = a_0 + (a_1 + \vartheta)W + \wp(\vartheta W)$, and $\vartheta W \in L'$. So $V' \in [g]_{L'}$. Since $\vartheta \notin B$, $a_1 + \vartheta \ne 0$, so $B'(V') = B'(W)$. By Proposition 9.26.6 over $B'$, with the polynomial $a_0 + (a_1 + \vartheta)X$ and part 3, $V'$ is a t-element over $B'$ with $\operatorname{dist}(V', B') = \nu(a_1 + \vartheta) + \lambda = \xi$.

(5) $\theta$ is separable of degree $p$ over $L$, and $L'/L$ is purely inseparable. So $[L'(\theta) : L'] = p$. Ramification indices multiply in towers. Over $L$, $e(L'(\theta)/L) = e(L'(\theta)/L(\theta)) \cdot e(L(\theta)/L) \le p \cdot 1$, and $e(L'(\theta)/L) = e(L'(\theta)/L') \cdot e(L'/L) = e(L'(\theta)/L') \cdot p$. So $e(L'(\theta)/L') = 1$. The residue field is $k$ throughout. So $L'(\theta)/L'$ is immediate. $\square$

An interpretation, and the search for an example. The following is a reading of Proposition 9.75.17. It proves nothing.

- Over $B'$, the class $[g]_{L'}$ contains the element $V'$, which behaves as a t-coordinate with the distance $\xi$. Here $\chi \le \xi \le \chi/p$, by item 1 of (BAL) and Exercise 6. But $(B', L', W)$ is not a frame in the sense of Definition 9.32.1, because $B'$ has the value group $\Gamma + \mathbb{Z}\delta \ne \Gamma$.
- So a step with (BAL) acquires a partner after a ramified purely inseparable base change of degree $p$, and the partner does not descend to $B$. The descent fails by Proposition 9.68.6, parts 3 and 4. Read through Lemma 9.75.11, the obstruction to the descent is that every translate class $[a_0(b)]_B$ is ramified with the largest value exactly $r_b$. These classes are the shadows over $B$ of the point $\vartheta \notin B$. An exclusion of (BAL) would have to show that such a family of shadows over $h(k(y, s_1))$ cannot follow the approximation type of $W$.
- Known examples. Attained obstructions of defect steps exist over bases that are not algebraically maximal: Theorem 9.28.23 and Example 9.28.46 (see the paragraph after Lemma 9.35.6). There $a_0 = t_1$ lies in a defect class over $N_1$. This mechanism is impossible over an algebraically maximal base (Corollary 9.70.8, part 3). The second level forms (D-aa) and (D-33) of Remark 9.75.10 have no known example.
- The search space. Hahn bases that are algebraically maximal and could carry an example are the bases E4, E6 and E7 under (GEN) with $|R| \ge 2$ (Corollary 9.57.5, parts 1 and 3), and the bases of Corollary 9.41.5, part 3. The bases E2 and E8 are not usable: they have $|R| = 1$ and are not algebraically maximal (Example 9.33.38 with Proposition 9.33.30). The bases of Theorem 9.57.7 are not usable either, since they are not algebraically maximal (part 3 there).
- An example over such a base $N$ inside the Hahn field $H$ needs an element $W \in H$ that is a t-element over $N$, the field $L = h(N(W)) \subseteq H$, an element $\theta \in H \setminus L$ with $\wp(\theta) \in L$, and a representative $a_0 + a_1W + uW^p$ of $[\wp(\theta)]_L$ with $\delta$ attained, in case (iii) or with an attained obstruction. The extension $L(\theta)/L$ is then immediate, since $H$ has the value group $\Gamma$ and the residue field $k$. By Lemma 9.75.11 and Corollary 9.75.12, such an example has $s_g = D$, and every class $[a_0(b)]_N$ is ramified with the largest value $r_b$. No such construction is known.

### Part G. The route to (TERM) on $\tau = 1$

**Theorem 9.75.18 (the route).** Let the data be data of T5-R in cell 4, with any $\tau(F)$. Assume that there is $s_1 \in N_2$ with the following two properties.

- (FIRST) $s_1$ satisfies (FD) and (i), and $N_2/E_{s_1}$ is separable.
- (TOWER) For some tower of Theorem 9.59.22, part 1, (C-step) holds at every step $i$: $D_B(g_i)$ is attained, $D_B(g_i) - \lambda_i \in \Gamma'$, and, if $D_B(g_i) < 0$, the polynomial maximizers satisfy (P-all).

Then (TERM) holds at $F$.

Status: a result of this project from the degp research notes, checked by the referee report on them, with the labels (FIRST) and (TOWER) of the repair R3 of the report. It is relative to Theorem 2.6.8 [ER2], through Theorems 9.59.22 and 9.70.15.

This statement is not in Lean.

*Proof.* (TOWER) is well posed. By induction, (C-step) at the steps $j < i$ gives a t-coordinate of $L_i$ over $B$ (Lemma 9.75.5, part 1), so (C-step) at step $i$ is defined. By Theorem 9.75.2 and the paragraph after it, (C-step) at step $i$ is (DEG-p) at the index $i$. So (DEG-p) holds for the tower. Theorem 9.70.15 gives (TERM) at $F$. $\square$

The remaining statement. We call (TERM-1) the statement: each field $F$ of (O) with $\tau(F) = 1$ has an $s_1 \in N_2$ with (FIRST) and a tower of Theorem 9.59.22, part 1, with (TOWER). By Theorem 9.75.18, (TERM-1) implies (TERM)$_{(\mathrm O),\tau=1}$ of Definition 9.74.1, part 2. By Theorem 9.75.8, (TOWER) says that no step of the tower is in (F-u), (F-0) or (F-P). By Theorem 9.75.3, at each step this is a positive answer to both Questions 9.70.11 and 9.70.12 for the class of the step, and at a failing step exactly one of the two answers is negative.

The same statement for all data of T5-R in cell 4 with $\tau = 1$ is false. The field $F_{ex}$ has $\tau = 1$ and lies in cell 4 (Corollary 9.79.3), and (TERM) fails at it (Corollary 9.79.5, part 1). So, by Theorem 9.75.18, no $s_1 \in N_2$ of $F_{ex}$ has (FIRST) together with a tower with (TOWER). This is why we state (TERM-1) only on the fields of (O) with $\tau = 1$.

The parts of (TERM-1):

- (FIRST) is Question 9.59.28 together with (FD). On $\tau = 2$, (FD) is automatic (Theorem 9.59.4, part 2). On $\tau = 1$ the handbook does not prove it.
- (AM-tame) is no longer a hypothesis (Theorem 9.70.3).
- (TOWER) is (DEG-p) for one tower. Question 9.59.26 would give it for every tower.

Relation to the other open statements on $\tau = 1$:

1. Exchange. Let $F$ lie in (O) with $\tau(F) = 1$, and let $s_1$ satisfy (FIRST) and (TOWER). Then the exchange property fails in $F^h$ at a henselian good pair $(s_1, s)$, and at $(s_1, t_2)$ or at $(s_1, t_1)$ (Proposition 9.70.16). So (EX-hgp) and (EX-O) (Definition 9.71.1) fail at $F$. Equivalently, at a field of (O) with $\tau = 1$ at which (EX-hgp) holds, every $s_1$ with (FIRST) has a step in (F-u), (F-0) or (F-P), for every tower.
2. (EX-O) together with (TERM) at each field of (O) with $\tau = 1$ implies that (O) has no field with $\tau = 1$ (Corollary 9.66.14, part 2), and (EX-O) together with (TERM)$'$ implies that (O) is empty (Proposition 9.79.9, part 3). Under (TERM) at these fields, (EX-O) is equivalent to this conclusion (the paragraph after Corollary 9.66.14). So this is not an easier route to an empty (O).
3. The unrestricted exchange property is false (Theorem 9.71.8). We do not use it.
4. (TERM) is not M. Theorem 9.75.18 gives a henselian good pair, not M. M on the fields of (O) with $\tau = 1$ is equivalent to (N1) and (N2) (Proposition 9.66.7, part 2, and Theorem 9.46.5, part 2). So (TERM-1) alone gives neither (N1) nor (N2).
5. A positive answer to Question 3.59.15 on $\tau = 1$, together with (TERM) at each field of (O1), gives (N1) and (N2) (Corollary 9.66.15). So (TERM-1) together with that answer gives (N1) and (N2).
6. The kinds (K2) to (K4) of Section 9.74 are not changed by this section.

**Question 9.75.19 ((C-step) along a tower).** In the Setting, does (C-step) hold at every step of some tower of Theorem 9.59.22, part 1? Equivalently, are (F-u), (F-0) and (F-P) empty at the steps of the tower?

Status: open. A question of this project from the degp research notes, checked by the referee report on them. By Theorem 9.75.3 it is equivalent to positive answers to Questions 9.70.11 and 9.70.12 for the classes of the tower. By Theorem 9.75.18, a positive answer, together with (FIRST), gives (TERM) at the field.

This statement is not in Lean.

### What stays open

1. Question 9.75.19. Even Question 9.70.11 alone is open at the steps of the tower, since a class in (F-u) has no representative of degree $p$ form.
2. Question 9.70.12, that is, whether (BAL) occurs over an algebraically maximal base. No example is known. The search space is the Hahn bases of Corollary 9.57.5, parts 1 and 3, and of Corollary 9.41.5, part 3.
3. (TERM-1), and so (TERM)$_{(\mathrm O),\tau=1}$ on this route.
4. Questions 9.59.26, 9.59.27 and 9.59.28. Question 9.59.26 stays a separate open question only on (O1-bi) and on (O2). It is equivalent to (PART$\forall$) (Proposition 9.70.9, part 3), which splits into Questions 9.70.11 and 9.70.12. At each defect step it is (C-step) (Theorem 9.75.2). On (O2) a failure is forced for every first coordinate with (i) (Corollary 9.70.13). On (O1-bi) no failure is forced: Proposition 9.59.9 excludes only first coordinates in $F$. On the part of (O) with $\tau = 1$ that is not bi-closed, we expect that the route to (TERM) needs no Artin-Schreier step, so that Question 9.59.26 does not enter there. This is expected, not proved.
5. (FD) on (O). We expect it to hold automatically wherever the condition (C) of Section 9.10 fails, and so on all of (O). The handbook does not prove this.
6. (N1), (N2), (EX-O), and the kinds (K2) to (K4) of Section 9.74. Status note: Section 9.105 proves (N1) (Corollary 9.105.51, part 4).

### Exercises

1. In Lemma 9.75.1, part 4, show that the fibres of the map $\theta' \mapsto \wp(\theta')$ on $\theta + L$ are the sets $\theta' + \mathbb{F}_p$. *Hint:* $\wp(a) = \wp(b)$ if and only if $\wp(a - b) = 0$, and the roots of $X^p - X$ are the elements of $\mathbb{F}_p$.
2. Let $(B, L, W)$ be a frame, let $V$ be a t-coordinate of $L$ over $B$, and let $j \in \mathbb{F}_p^\times$. Show that $jV$ is a t-coordinate of $L$ over $B$ and that $\wp(j\theta) = j\wp(\theta)$. *Hint:* $B(jV) = B(V)$, Lemma 9.32.2, part 2, and $j^p = j$.
3. Let $n \ge 2$ with $p \mid n$, and let $s \ge 0$ with $n \mid p^s - 1$. Show that $s = 0$. Deduce the step from part 2 to part 3 of Proposition 9.75.4. *Hint:* $p^s - 1$ is prime to $p$ for $s \ge 1$.
4. Show that $F_{b_0}(b) = a_0(b) - \wp(b_0b)$ for $b, b_0 \in B$, and that $F_{-a_1}(b) = a_0(b) + \wp(a_1b)$. *Hint:* expand, and use $(b_0b)^p = b_0^pb^p$.
5. Let $\vartheta^p = u$ and $b_0 \in B$. Show that $u - b_0^p = (\vartheta - b_0)^p$, and deduce $\beta_p(F_{b_0}) = p\nu(\vartheta - b_0)$. *Hint:* the Frobenius map is additive.
6. For a representative of degree $p$ form with finite $\delta$, show that $\xi \le \chi/p$. *Hint:* $-a_1 \in B$, so $\nu(\vartheta + a_1) \le \delta$.
7. Let $R$ be a field whose value group is $\mathbb{Z}\gamma_0$, and let $W \notin R$ with $R(W)/R$ immediate. Show directly that $\nu(W - R)$ has no upper bound. *Hint:* if $\nu(W - b) < \nu(W - b')$, then $\nu(W - b) = \nu(b - b') \in \mathbb{Z}\gamma_0$, and a bounded set of values in $\mathbb{Z}\gamma_0$ has a largest element; compare Lemma 9.2.2, part 1.
8. In Lemma 9.75.5, check that $p^i\lambda_i - \lambda_0 = \sum_{j < i}p^j(p\lambda_{j + 1} - \lambda_j)$. *Hint:* the sum telescopes.

### What this section does not prove

1. It does not prove (TERM) at any field of (O) with $\tau = 1$, and it does not prove (TERM-1).
2. It does not prove M on the fields of (O) with $\tau = 1$, that is, (N1) and (N2).
3. It does not prove (C-step) at any step of any tower of Theorem 9.59.22, and it does not decide Question 9.75.19.
4. It does not answer Question 9.70.12, and it gives no example of (BAL) over an algebraically maximal base.
5. It does not prove (FD) on (O).
6. No statement of this section is in Lean.

### The next step

The proved part is this. At a defect step over an algebraically maximal base, (DEG-p) is one condition, (C-step), which does not depend on the coordinate (Theorem 9.75.2). It fails in exactly three ways: the frame supremum is not attained (F-u), it is $0$ with a distance outside $\Gamma'$ (F-0), or it is negative and a maximizer has an index $j \ge 2$ with $\beta_j \notin p\Gamma'$ (F-P) (Theorem 9.75.8). Questions 9.70.11 and 9.70.12 are not independent (Theorem 9.75.3). A balanced representative forces attainment, so attainment cannot exclude it (Proposition 9.75.16).

So the next step is Question 9.75.19 at the steps over $B = E_{s_1}(y)$. By Remark 9.75.13, an exclusion of (F-P) and of (BAL) must use the arithmetic of the base itself, in the way Remark 9.68.16 uses the dominant index theorem for $N_1$. A first test is the failure (F-u), which Proposition 9.75.7 separates from the other two: one can try to show that a defect class at a tower step has an attained frame supremum. The other inputs of (TERM-1) are Question 9.59.28 and (FD) on $\tau = 1$.

### Status

- Lemma 9.75.1, Theorems 9.75.2 and 9.75.3, Proposition 9.75.4, Lemma 9.75.5, Corollary 9.75.6, Proposition 9.75.7, Theorem 9.75.8, Corollary 9.75.9, Remark 9.75.10, Lemma 9.75.11, Corollary 9.75.12, Remarks 9.75.13 and 9.75.14, Propositions 9.75.15, 9.75.16 and 9.75.17, Theorem 9.75.18 and Question 9.75.19 come from the degp research notes. A referee report checked the notes. It found no wrong result.
- The section uses the repairs R1 to R11 of the report. R1: the proof of Lemma 9.75.1, part 4. R2: the reading of Question 9.59.26 after Theorem 9.75.2. R3: the labels (C-step), (F-u), (F-0), (F-P), (FIRST), (TOWER), (TERM-1) and "the Setting of Section 9.75". R4: Proposition 9.75.4, part 6. R5: Remark 9.75.10. R6: the order of the proof of Lemma 9.75.11 and the case of every $b \in B$ after it. R7: Remark 9.75.14. R8: Proposition 9.75.16, part 1. R9: Proposition 9.75.16, part 3. R10: the paragraph after Theorem 9.75.3. R11: the sentence added to Remark 9.59.21, part 1, used in Proposition 9.75.7.
- Lemma 9.75.1 is stated for any frame with an algebraically maximal base, as the referee report on the cstep research notes asks in its repair R1.
- Theorem 9.75.18 is relative to Theorem 2.6.8 [ER2], through Theorems 9.59.22 and 9.70.15. The failure of (TERM) at $F_{ex}$ is Corollary 9.79.5, part 1, and rests on Corollary 9.79.3. So (TERM-1) is stated only on the fields of (O) with $\tau = 1$.
- The statement that (FD) is expected to hold on (O), and the expected form of the route on the part of (O) that is not bi-closed, come from later research notes. We state them only as expectations in What stays open.
- Status notes added to earlier sections: in Section 9.59, Remark 9.59.21, part 1 (R11), Theorem 9.59.22, Question 9.59.26, What stays open and The next step; in Section 9.70, the paragraph after Theorem 9.70.7, the paragraph after Question 9.70.12, What stays open and The next step.
- Left out: the optional pointers that the report proposes in Sections 9.68, 9.52, 9.35 and 9.40. The results of this section cite those sections, so the pointers add no content.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is that the three parts of (C-step) are the whole content of a t-coordinate in a class: attainment, the coset of the distance and the tie condition. Each part is already decided by an earlier criterion (Proposition 9.42.1, Theorem 9.68.1, Corollaries 9.52.5 and 9.68.2), and the step criterion puts them together. The second is the Shadow Lemma: a polynomial representative with a top index outside $p\Gamma$ casts over the base a family of ramified classes whose largest values are fixed by the frame. Over an algebraically maximal base these classes cannot be defect classes, so they are ramified, and this is the balanced configuration of Section 9.70 in any degree.

- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Theorem 2.6.8, through Theorems 9.59.22 and 9.70.15, in Theorem 9.75.18.
