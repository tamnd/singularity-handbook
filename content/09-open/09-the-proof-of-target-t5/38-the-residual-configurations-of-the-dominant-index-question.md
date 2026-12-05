---
title: "The residual configurations of the dominant index question"
nodes: []
sources: [Kap42, KV, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The residual configurations of the dominant index question

Section 9.36 reduced the widened question at degree at most $p$ to two configurations. Let $\wp(\theta) = g$ be a defect step over $N_2$ whose class has a representative of degree at most $p$ in both standard frames. In Setting H with an independent pair, the class contains an element $G$ of the nine term family, and (a), (b) and (c) of Theorem 9.28.27 hold unless $G$ is in the configuration (M) or (D) of Proposition 9.36.6. In both configurations the condition (Sm) fails in a frame that is in case (iii) of Theorem 9.35.4 or has an attained obstruction. Above degree $p$, Section 9.36 found the condition $(A_L)$ of Definition 9.36.8, proved the trichotomy of Theorem 9.36.13, and left open the condition $(A_L)$ and the dominant index $p^s$ with $s \ge 2$.

This section cuts these open sets down. It has three results of different kinds.

First, the failure of (Sm) splits into two cases (Proposition 9.38.3). In case $(\alpha)$ the constant term has a defect class with a small supremum. In case $(\beta)$ the constant term has a ramified class whose largest value is exactly the number $r = p(\delta + \nu(W))$. Case $(\alpha)$ always gives (Alt3), with the coordinate of the frame as the partner (Proposition 9.38.5). So (M) reduces to a configuration $(M\beta)$ and (D) reduces to a configuration $(D\beta\beta)$ (Propositions 9.38.7 and 9.38.10). In $(M\beta)$, under a parity condition that holds for example when $\lambda_1 \in \Gamma$, neither $t_1$ nor $t_2$ is a partner (Corollary 9.38.9). A positive answer there needs a partner outside the two standard ones.

Second, the condition $(A_L)$ holds in a large range. It can fail only on a boundary where $\rho = \chi = w_{p + p^s}(F)$ for an index $p^s$ that dominates $F^{[p]}$ (Theorem 9.38.14 and Corollary 9.38.15). An example shows how one peeling step with an error removes a failure of $(A_L)$ even when no coefficient is a $p$-th power (Example 9.38.16).

Third, we extend the trichotomy of Theorem 9.36.13 to $\delta$ infinite, to $\chi \ge 0$ and to $\delta$ attained, in every degree (Theorem 9.38.18). Every region is decided except the Frobenius dominant one, one boundary point at $\chi = 0$ and the attained obstruction above degree $p$. In the Frobenius dominant region we decide the case of an attained supremum under the tie hypothesis (Proposition 9.38.19).

The section has four parts. Part A treats the configurations (M) and (D). Part B treats the condition $(A_L)$. Part C gives the tables of regions. Part D compares the results with the Lean statement of the generator step.

The section does not prove T5-HR in any new cell, and it does not decide $(M\beta)$ or $(D\beta\beta)$. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.26, 9.28, 9.32, 9.35 and 9.36. The field $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $N_2 = h(k(x, t_1, t_2))$ and $B_2 = h(k(x, t_2))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$, the weights $w_i(P) = \nu(P^{[i]}(W)) + i\lambda$, the numbers $\beta_i(P) = \nu(P^{[i]}(W))$, $\mu_P$, the sets $M(P)$, the indices $J(P)$ and the frame suprema $D_B(g)$ are as in Definition 9.32.1. A constant polynomial has $\mu = \infty$. A *maximizer* is an element $e$ of the class with $\operatorname{dist}(e, B) = D_B(g)$, and a *polynomial maximizer* is a polynomial representative $F$ with $\mu_F = D_B(g)$.

Setting H is the setting of Section 3.60. Every field between $K_0$ and the Hahn field $H = k((x^\Gamma))$ has the value group $\Gamma$ and the residue field $k$, and $K_0$ contains a monomial $x^\gamma$ of the value $\gamma$ for each $\gamma \in \Gamma$. In Setting H the fields $B_2$, $N_1$ and $N_2$ are henselian, so Lemmas 9.28.1 and 9.28.2 apply over each of them. When the pair $(t_1, t_2)$ is independent over $h(K_0)$ (Definition 9.28.38), the two standard frames are $\mathcal{F}_1 = (B_2, N_2, t_1)$ with $\lambda_1 = \operatorname{dist}(t_1, B_2)$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$ with $\lambda_2 = \operatorname{dist}(t_2, N_1)$. For $\mathcal{F}_1$ this needs Lemma 9.28.39.

For a representative $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$ we use the numbers $\vartheta = u^{1/p}$, $\delta$, $\chi = p(\delta + \lambda)$ and $\xi = \nu(\vartheta + a_1) + \lambda$ of Definition 9.35.1, the cases (0), (i), (ii), (iii) and (iv) of Theorem 9.35.4, the attained and unattained obstructions, and the condition (Sm). We put
$$r = p(\delta + \nu(W)).$$
So (Sm) says that $[a_0]_L$ contains an element of value greater than $r$. For a polynomial $F \in B[X]$ of any degree we use the numbers $y$, $U$, $\vartheta$, $\delta$, $\chi$, $\xi$, $\rho$, the polynomials $F_b$ and the condition $(A_L)$ of Definition 9.36.8.

For the nine term family we use the notation of Part C of Section 9.36. An element $G = \sum_{i, j \in \{0, 1, p\}}c_{ij}t_1^it_2^j$ with $c_{ij} \in h(K_0)$ has, in $\mathcal{F}_2$, the coefficients $a_0 = c_{00} + c_{10}t_1 + c_{p0}t_1^p$, $a_1 = c_{01} + c_{11}t_1 + c_{p1}t_1^p$ and $u = c_{0p} + at_1 + c_{pp}t_1^p$ in $N_1$, and, in $\mathcal{F}_1$, the coefficients $a'_0 = c_{00} + c_{01}t_2 + c_{0p}t_2^p$, $a'_1 = c_{10} + c_{11}t_2 + c_{1p}t_2^p$ and $u' = c_{p0} + bt_2 + c_{pp}t_2^p$ in $B_2$, with $a = c_{1p}$ and $b = c_{p1}$. The numbers of $\mathcal{F}_k$ carry the index $k$.

We use these facts from the Settings of Sections 9.35 and 9.36.

- (HD1) $(C^p)^{[i]} = 0$ if $p \nmid i$, and $(C^p)^{[pj]} = (C^{[j]})^p$.
- (HD2) $(P^{[a]})^{[b]} = \binom{a + b}{a}P^{[a + b]}$.
- (Lucas) $\binom{m}{i} \equiv \prod_l\binom{m_l}{i_l}$ modulo $p$, where $m_l$ and $i_l$ are the digits of $m$ and $i$ in base $p$.
- (W3) If $\nu(z) > 0$, then $\nu(\wp(z)) = \nu(z)$. If $\nu(z) < 0$, then $\nu(\wp(z)) = p\nu(z)$.
- (Imm) Let $L | B$ be immediate and $e \in L \setminus B$. Then some $b \in B$ has $\nu(e - b) > \nu(e)$, so $\operatorname{dist}(e, B) > \nu(e)$. In a frame, $\lambda > \nu(W)$.
- (Str) In a frame, $\nu(Q(W)) < \mu_Q$ for each nonconstant $Q \in B[X]$.
- (Acc) $\lambda_1$ and $\lambda_2$ are finite, and $\lambda_k = \operatorname{dist}(t_k, h(K_0))$ (Lemma 9.35.19, part 4).

### Part A. The configurations (M) and (D)

We start with three elementary facts. The first two are (Imm) and Theorem 9.35.3, part 0, in the form in which we use them.

**Lemma 9.38.1 (three elementary facts).**

1. Let $L | B$ be immediate, and let $e \in L \setminus B$. For each $b \in B$ there is $b' \in B$ with $\nu(e - b') > \nu(e - b)$. So $\operatorname{dist}(e, B)$ is not attained in $B$, and $\operatorname{dist}(e, B) > \nu(e)$.
2. Let $B$ be a field with $K_0 \subseteq B$, the value group $\Gamma$ and the residue field $k$. Let $\vartheta^p \in B$, and let $\delta = \operatorname{dist}(\vartheta, B)$ be finite and attained at $b_0 \in B$. Then $\delta \notin \Gamma$, and $p\delta \in \Gamma \setminus p\Gamma$. No henselian hypothesis is needed.
3. For $s \ge 2$, $\binom{p + p^s}{p} \equiv 1$ modulo $p$. For $s = 1$ and $p \ge 3$, $\binom{2p}{p} \equiv 2$ modulo $p$. For $p = 2$, $\binom{4}{2} \equiv 0$ modulo $2$.

Status: a result of this project from the research notes p9, checked by the referee report on them. The report notes that part 2 does not use the henselian hypothesis.

Lean: part 2 is `Singularity.T5FrameNormalization.not_value_of_attained` (tamnd/singularity-lean#1003), stated in the frame setting of Theorem 9.35.3 and with the hypothesis `hres` that the residue field is algebraically closed. Parts 1 and 3 are not in Lean.

*Proof.* (1) The element $e - b$ lies in $L \setminus B$. By (Imm) there is $b'' \in B$ with $\nu(e - b - b'') > \nu(e - b)$. Put $b' = b + b''$. So no $b \in B$ attains the supremum of $\nu(e - b)$. With $b = 0$ we get $\operatorname{dist}(e, B) > \nu(e)$.

(2) Since $\delta$ is finite, $\vartheta \ne b_0$, and $(\vartheta - b_0)^p = \vartheta^p - b_0^p$ is a nonzero element of $B$ of value $p\delta$. So $p\delta \in \Gamma$. Assume that $\delta \in \Gamma$, and take $m \in B$ with $\nu(m) = \delta$. The residue of $(\vartheta^p - b_0^p)/m^p$ lies in $k^\times$. Since $k$ is perfect, it is $c^p$ for some $c \in k^\times$. Then
$$\nu\big((\vartheta - b_0 - cm)^p\big) = \nu(\vartheta^p - b_0^p - c^pm^p) > p\delta.$$
So $\nu(\vartheta - (b_0 + cm)) > \delta$, and $b_0 + cm \in B$. This contradicts the definition of $\delta$. So $\delta \notin \Gamma$. If $p\delta = p\gamma$ with $\gamma \in \Gamma$, then $\delta = \gamma$, which is false. So $p\delta \notin p\Gamma$.

(3) For $s \ge 2$, the number $p + p^s$ has the digit $1$ at the positions $1$ and $s$, and $p$ has the digit $1$ at the position $1$. By (Lucas), $\binom{p + p^s}{p} \equiv \binom{1}{1}\binom{1}{0} = 1$. For $s = 1$ and $p \ge 3$, $2p$ has the digit $2$ at the position $1$, so $\binom{2p}{p} \equiv \binom{2}{1} = 2$. For $p = 2$, $\binom{4}{2} = 6$. $\square$

So the coefficient $\binom{p + p^s}{p}$ is a unit of $k$ except when $p = 2$ and $s = 1$.

The next proposition moves classes between a standard base and $N_2$.

**Proposition 9.38.2 (class transfer to $N_2$).** In Setting H, let $(B, N_2, W)$ be a standard frame with $B \in \{B_2, N_1\}$ (for $B = B_2$ this needs $(t_1, t_2)$ independent over $h(K_0)$). Let $a \in B$. Then $[a]_B$ and $[a]_{N_2}$ have the same set of values of their elements. So they are of the same kind (Lemma 9.28.1, part 3), with the same supremum, and with the same largest value if they are ramified.

Status: a result of this project from the research notes p9, checked by the referee report on them. We use the repair of the report: the scope of the frame for $B = B_2$, and the explicit value set of a trivial class.

This statement is not in Lean.

*Proof.* Let $\Theta \in \tilde\Omega$ be a root of $\wp(X) = a$.

The trivial case. If $[a]_B$ is trivial, so is $[a]_{N_2}$, and both value sets equal
$$\{p\gamma : \gamma \in \Gamma, \gamma < 0\} \cup \Gamma_{\ge 0} \cup \{\infty\}.$$
Indeed, over $B$ and over $N_2$, an element of value $\ge 0$ lies in $\wp$ of the base by Lemma 9.28.1, part 1, and $\nu(\wp(z)) = p\nu(z)$ when $\nu(z) < 0$ by (W3).

The nontrivial case. Let $[a]_B$ be nontrivial. For $b \in B$ with $\nu(\Theta - b) \ge 0$, the element $\wp(\Theta - b) = a - \wp(b)$ has value $\ge 0$. By Lemma 9.28.1, part 1, it lies in $\wp(B)$, and the class would be trivial. So $\nu(\Theta - b) < 0$ for every $b \in B$. Hence $\Theta \notin B$, and $\operatorname{dist}(\Theta, B) \le 0$ is finite. The element $\Theta$ is algebraic over $B$. Lemma 9.32.18 in the frame $(B, N_2, W)$ gives $\Theta \notin N_2$ and
$$\{\nu(\Theta - c) : c \in N_2\} = \{\nu(\Theta - b) : b \in B\}.$$
All these values are negative. The elements of $[a]_{N_2}$ are the elements $a - \wp(c) = \wp(\Theta - c)$ with $c \in N_2$, and by (W3) their values are the numbers $p\nu(\Theta - c)$. In the same way the values of $[a]_B$ are the numbers $p\nu(\Theta - b)$ with $b \in B$. These two sets are equal.

The kind. Lemma 9.28.1, part 3, holds over $B$ and over $N_2$, which have the same value group. It reads the kind off the set of values: trivial if $\infty$ occurs, ramified if the supremum is attained, and a defect class otherwise. $\square$

This extends Lemma 9.28.3, part 3, to the base $B_2$, and to ramified and trivial classes.

Now we split the failure of (Sm).

**Proposition 9.38.3 (the split when (Sm) fails).** In Setting H, let $(B, N_2, W)$ be a standard frame with $B \in \{B_2, N_1\}$ (with $(t_1, t_2)$ independent over $h(K_0)$ when $B = B_2$). Let $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$ be in case (iii) of Theorem 9.35.4 or have an attained obstruction. Normalize the representative as follows.

- For an attained obstruction, $\delta$ is attained at some $b_0 \in B$. Replace $(a_1, u)$ by $(a_1 + b_0, u - b_0^p)$. Then $\nu(u) = p\delta$.
- In case (iii), $\delta$ is attained at $b_0 = -a_1$. Replace $(a_1, u)$ by $(0, u + a_1^p)$, since $(-a_1)^p = -a_1^p$. Then $a_1 = 0$, and $\nu(u) = p\delta$ because $u + a_1^p = (\vartheta + a_1)^p$.

The constant term $a_0$ does not change. Put $R = a_1W + uW^p$, so that $g = a_0 + R$. Then:

1. $\nu(R) = r$, $r \in \Gamma \setminus p\Gamma$, and $r < \chi \le 0$.
2. $[R]_{N_2}$ is ramified with the largest value $r$.
3. Assume that $\wp(\theta) = g$ is a defect step over $N_2$. Then (Sm) fails if and only if exactly one of the following holds:
   - $(\alpha)$ $[a_0]_B$ is a defect class with a supremum $s \le r$;
   - $(\beta)$ $[a_0]_B$ is ramified with the largest value exactly $r$.
4. In $(\beta)$, every $e_A \in [a_0]_{N_2}$ with $\nu(e_A) = r$ satisfies $\nu(e_A + uW^p) > r$.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The normalization replaces $g$ by $g - \wp(b_0W)$, which lies in the same class. It changes $\vartheta$ to $\vartheta - b_0$ and $a_1$ to $a_1 + b_0$, so it keeps $\delta$, $\chi$ and $\xi$. After it, $\vartheta = u^{1/p}$ has $\nu(\vartheta) = \delta$.

(1) In both cases $\delta$ is finite and attained. By Lemma 9.38.1, part 2, $p\delta \in \Gamma \setminus p\Gamma$. For an attained obstruction $\chi < 0$. In case (iii) $\chi = 0$. We have
$$\nu(uW^p) = p\delta + p\nu(W) = r.$$
Since $\nu(W) \in \Gamma$, $r \in \Gamma \setminus p\Gamma$. Also $r - \chi = p(\nu(W) - \lambda) < 0$ by (Imm), so $r < \chi \le 0$.

Now we bound the linear term. In case (iii), $a_1 = 0$. For an attained obstruction, $\xi = \nu(\vartheta + a_1) + \lambda \ge \chi$, and
$$\chi - \lambda = \delta + (p - 1)(\delta + \lambda) < \delta,$$
because $\delta + \lambda = \chi/p < 0$. So
$$\nu(a_1) \ge \min(\nu(\vartheta + a_1), \nu(\vartheta)) \ge \min(\chi - \lambda, \delta) = \chi - \lambda,$$
and
$$\nu(a_1W) - r \ge (\chi - \lambda + \nu(W)) - (\chi - p\lambda + p\nu(W)) = (p - 1)(\lambda - \nu(W)) > 0.$$
In both cases $\nu(a_1W) > r$, so $\nu(R) = r$.

(2) We have $\nu(R) = r < 0$ and $r \notin p\Gamma$. By Lemma 9.28.1, part 2, over $N_2$, every element of $[R]_{N_2}$ has value at most $r$. So $R$ attains the supremum, and the class is ramified by Lemma 9.28.1, part 3.

(3) By definition, (Sm) says that $[a_0]_{N_2}$ has an element of value greater than $r$. By Proposition 9.38.2, this is a statement on the values of $[a_0]_B$. We go through the kinds of $[a_0]_B$.

- Trivial: the class contains $0$, so (Sm) holds.
- Ramified with the largest value $m$: (Sm) holds if and only if $m > r$.
- A defect class with the supremum $s$, not attained: (Sm) holds if and only if $s > r$.

So (Sm) fails if and only if $(\alpha)$ holds or $[a_0]_B$ is ramified with $m \le r$. Suppose that $m < r$. By Proposition 9.38.2, $[a_0]_{N_2}$ contains an element $e$ with $\nu(e) = m$. Then $e + R \in [g]_{N_2}$, and $\nu(e + R) = m$, since $m < r = \nu(R)$. Here $m < 0$ and $m \notin p\Gamma$ (Lemma 9.28.1, part 3). By Lemma 9.28.1, part 3, $[g]_{N_2}$ is then not a defect class. This contradicts Lemma 9.28.2, since $\wp(\theta) = g$ is a defect step. So $m = r$, which is $(\beta)$. The cases $(\alpha)$ and $(\beta)$ exclude each other, since a class has only one kind.

(4) The element $e_A + R$ lies in $[g]_{N_2}$, which is a defect class. So its value lies in $p\Gamma$ (Lemma 9.28.1, part 3). Both $e_A$ and $R$ have the value $r \notin p\Gamma$, so $\nu(e_A + R) > r$. Since $\nu(a_1W) > r$ by part 1, $\nu(e_A + uW^p) > r$. $\square$

In case (iii), parts 3 and 4 are Lemma 9.35.5, part 4. The new content is the attained obstruction, the equivalence in part 3, and part 4.

**Definition 9.38.4 (the cases $(\alpha)$ and $(\beta)$, and the configurations $(M\beta)$ and $(D\beta\beta)$).** Work in Setting H with $(t_1, t_2)$ independent over $h(K_0)$.

1. Let $g = a_0 + a_1W + uW^p$ be a representative in a standard frame $(B, N_2, W)$ as in Proposition 9.38.3. It is in case $(\alpha)$ or $(\beta)$ if the condition $(\alpha)$ or $(\beta)$ of Proposition 9.38.3, part 3, holds for its constant term $a_0$. These conditions depend only on $a_0$ and $r$, so not on the normalization.
2. An element $G$ of the nine term family is in the configuration $(M\beta)$ if it is in the configuration (M) of Proposition 9.36.6, with $\mathcal{F}_2$ the unattained frame and $\mathcal{F}_1$ the attained frame, and its representative in $\mathcal{F}_1$ is in case $(\beta)$. That is, $[a'_0]_{B_2}$ is ramified with the largest value exactly $r_1 = p(\delta_1 + \nu(t_1))$, where $a'_0 = c_{00} + c_{01}t_2 + c_{0p}t_2^p$. The same holds with $t_1$ and $t_2$ exchanged.
3. An element $G$ of the nine term family is in the configuration $(D\beta\beta)$ if it is in the configuration (D) of Proposition 9.36.6, and its representatives in both standard frames are in case $(\beta)$. That is, $[a'_0]_{B_2}$ is ramified with the largest value $r_1$, and $[a_0]_{N_1}$ is ramified with the largest value $r_2 = p(\delta_2 + \nu(t_2))$.

Status: a definition of this project from the research notes p9, checked by the referee report on them.

The normalization of Proposition 9.36.6, part 1, at $b_0 \in K_0 + K_0t_2$ keeps $G$ in the nine term family and keeps $a'_0$, so we may assume it in $(M\beta)$.

Case $(\alpha)$ is the good case.

**Proposition 9.38.5 ($(\alpha)$ gives (Alt3) with the partner $W$).** In Setting H with $(t_1, t_2)$ independent over $h(K_0)$, let $\wp(\theta) = g$ be a defect step over $N_2$. Let $g = a_0 + R$ be a normalized representative in a standard frame $(B, N_2, W)$ as in Proposition 9.38.3, in case $(\alpha)$. Then (Alt3) holds with the partner $W$: $N_2(\theta) = h(k(x, \theta', W))$ for some $\theta'$ with $\theta' - \theta \in N_2$. So (a), (b) and (c) of Theorem 9.28.27 hold.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Proposition 9.38.2, $[a_0]_B$ is a defect class with the supremum $s_A \le r$, the same as the supremum of $[a_0]_{N_2}$.

The case $B = N_1$, so $W = t_2$. Fix a normalization of $[a_0]_{N_1}$ with its number $\mu_A$. By Lemma 9.28.42, part 3, $\mu_A \le s_A$, and $\lambda_1 < \infty$ by (Acc). (By Proposition 9.35.8, in fact $\mu_A = s_A$.) We apply Proposition 9.28.45 with $A = a_0 \in N_1$ and $Y = R \in N_2$, and we check (R') with $e = R$.

- If $R \in B_2$, then $\operatorname{dist}(R, B_2) = \infty > \mu_A$.
- Otherwise, Lemma 9.38.1, part 1, for the immediate extension $N_2 | B_2$ gives $\operatorname{dist}(R, B_2) > \nu(R) = r \ge s_A \ge \mu_A$.

So (R') holds. Proposition 9.28.45 gives $F(t_1) \in [g]_{N_2}$ with $F \in B_2[X]$ and $M'(F) = \{1\}$, and (Alt3) with the partner $t_2 = W$.

The case $B = B_2$, so $W = t_1$. The pair $(t_2, t_1)$ is independent over $h(K_0)$ by Lemma 9.28.39. We apply Proposition 9.28.45 to this pair, with $A = a_0 \in B_2$, the defect class $[A]_{B_2}$, and $Y = R$. Now (R') asks for $e \in [R]_{N_2}$ with $\operatorname{dist}(e, N_1) > \mu_A$. The same argument with $N_1$ in the place of $B_2$ gives this for $e = R$. The conclusion is $F(t_2) \in [g]_{N_2}$ with $F \in N_1[X]$ and $M(F) = \{1\}$, and (Alt3) with the partner $t_1 = W$.

In both cases Theorem 9.28.27 gives (a), (b) and (c). $\square$

The same argument strengthens the case (b) of Proposition 9.28.45.

**Remark 9.38.6 (a weak form of (R') suffices).** In Proposition 9.28.45, the condition (R') holds as soon as some $e \in [Y]_{N_2}$ has $\nu(e) \ge \mu_A$, not only $\nu(e) > \mu_A$. Indeed, if $e \in B_2$, the case (a) applies. Otherwise $\operatorname{dist}(e, B_2) > \nu(e) \ge \mu_A$ by Lemma 9.38.1, part 1. This is the argument of the proof of Proposition 9.35.9.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

Now we apply the split to (M).

**Proposition 9.38.7 ((M) reduces to $(M\beta)$).** Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G \in [g]_{N_2}$ be an element of the nine term family in the configuration (M) of Proposition 9.36.6, with $\mathcal{F}_1$ the attained frame and $\mathcal{F}_2$ the unattained frame. Then case $(\alpha)$ does not occur in $\mathcal{F}_1$. So $G$ is in the configuration $(M\beta)$.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Normalize $G$ in $\mathcal{F}_1$ by Proposition 9.36.6, part 1. Write $G = g - \wp(c)$ with $c \in N_2$, so that $\wp(\theta - c) = G$ is a defect step over $N_2$ with the same class. Suppose that $(\alpha)$ holds in $\mathcal{F}_1$. By Proposition 9.38.5, (Alt3) holds with the partner $t_1$. By Lemma 9.32.2, part 4, with $z = t_1$, $B_z = N_1$ and the frame $\mathcal{F}_2$, the class $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $N_1$. But $\mathcal{F}_2$ has an unattained obstruction: $\delta_2$ is finite and not attained, $\chi_2 < 0$ and $\xi_2 \ge \chi_2$. Theorem 9.32.19, part 2, says that $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $N_1$. This is a contradiction. Since (Sm) fails in $\mathcal{F}_1$, Proposition 9.38.3, part 3, gives $(\beta)$. $\square$

In the attained frame, the base gives no partner under a parity condition.

**Proposition 9.38.8 (no partner from the base under a parity condition).** Let $(B, L, W)$ be a frame, and let $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$ have an attained obstruction, normalized at $b_0$ as in Proposition 9.38.3. Assume the parity condition

- $(\mathrm{Par}_\chi)$ $(1 - pj)\chi \notin p\Gamma$ for every $j \ge 1$.

Then $[g]_L$ contains no t-coordinate of $L$ over $B$. At the second level, in Setting H with $(t_1, t_2)$ independent over $h(K_0)$ and for a defect step $\wp(\theta) = g$ over $N_2$, (Alt3) fails with the partner given by the base: with the partner $t_2$ in $\mathcal{F}_1$, and with the partner $t_1$ in $\mathcal{F}_2$.

Status: a result of this project from the research notes p9, checked by the referee report on them. As the report notes, for $\lambda \in \Gamma$ the statement is Theorem 9.35.3, part 2.

This statement is not in Lean.

*Proof.* Let $F_0 = a_0 + a_1X + uX^p$ be the normalized representative.

Step 1. By Theorem 9.35.3, part 2, $D_B(g) = \chi$, it is attained by $F_0(W)$, and $p \in M(F_0)$. So $\mu_{F_0} = \chi$, and $F_0$ is a polynomial maximizer.

Step 2. Suppose that $W' \in [g]_L$ is a t-coordinate of $L$ over $B$, with $\mu' = \operatorname{dist}(W', B)$. Then $\mu' \le D_B(g) = \chi < 0$. Proposition 9.32.3, part 3, gives $D_B(g) = \mu'$. So $\mu' = \chi$.

Step 3. We follow the second half of the proof of Proposition 9.32.3, part 3. There the hypothesis $\mu' \in \Gamma \setminus p\Gamma$ is used only once, at the indices $pj$, to exclude $(1 - pj)\mu' = p\beta_j(C) \in p\Gamma$. With $\mu' = \chi$, the condition $(\mathrm{Par}_\chi)$ excludes exactly this. In detail, let $e \in [g]_L$ be a maximizer, write $e = W' + \wp(c)$ with $c \in L$, approximate $c$ by $C(W')$ with $C \in B[X]$, and put $P = X + C^p - C$. Then $\mu_P = \mu'$, with the weights taken at $W'$. The case analysis of that proof gives:

- Case B, $\nu(1 - C^{[1]}(W')) > 0$, would give $\mu_P < \mu'$, so it does not occur;
- $\nu(1 - C^{[1]}(W')) = 0$, so $w_1(P) = \mu'$;
- for $p \nmid i$ with $i \ge 2$, $w_i(P) \ge \mu_C > \mu'$;
- at $i = pj$, a weight equal to $\mu'$ would force $(1 - pj)\mu' = p\beta_j(C) \in p\Gamma$, against $(\mathrm{Par}_\chi)$.

So $M_{W'}(P) = \{1\}$, and every maximizer is a t-coordinate of $L$ over $B$ (Lemma 9.26.10, parts 2 and 4).

Step 4. In particular $F_0(W)$ is a t-coordinate. Lemma 9.26.10, part 3 (Lemma 4.5.11 for the two t-coordinates $W$ and $F_0(W)$), applied to the exact approximation $F_0$, gives $J(F_0) = 1$, so $M(F_0) = \{1\}$. This contradicts $p \in M(F_0)$.

Step 5. The second level statement follows from Lemma 9.32.2, part 4. In $\mathcal{F}_1$ the base is $B_2 = h(k(x, t_2))$, which belongs to the partner $t_2$. In $\mathcal{F}_2$ the base is $N_1$, which belongs to the partner $t_1$. $\square$

When does $(\mathrm{Par}_\chi)$ hold? By Lemma 9.38.1, part 2, $p\delta = \nu(u) \in \Gamma \setminus p\Gamma$.

- If $\lambda \in \Gamma$, then $\chi = p\delta + p\lambda \in \Gamma \setminus p\Gamma$. Since $(1 - pj)\chi = \chi - p(j\chi)$, also $(1 - pj)\chi \notin p\Gamma$. So $(\mathrm{Par}_\chi)$ holds, and the proposition is Theorem 9.35.3, part 2.
- If $\lambda \notin \mathbb{Q}\Gamma$, then $(1 - pj)\chi = (1 - pj)p\delta + (1 - pj)p\lambda$ is not in $\mathbb{Q}\Gamma$, since $1 - pj \ne 0$. So it is not in $p\Gamma$.

So $(\mathrm{Par}_\chi)$ can fail only when $\lambda \in \mathbb{Q}\Gamma \setminus \Gamma$ and $(1 - pj)(\delta + \lambda) \in \Gamma$ for some $j \ge 1$. The new content of the proposition is the case $\lambda \notin \mathbb{Q}\Gamma$ and the case $\lambda \in \mathbb{Q}\Gamma \setminus \Gamma$ under $(\mathrm{Par}_\chi)$. Exercise 4 shows that the exceptional values exist as numbers.

**Corollary 9.38.9 ($(M\beta)$ has no standard partner).** In the setting of Proposition 9.38.7, let $G$ be in the configuration $(M\beta)$, and assume $(\mathrm{Par}_{\chi_1})$ in the attained frame $\mathcal{F}_1$. Then $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $N_1$ and none over $B_2$. So (Alt3) fails with the partner $t_1$ and with the partner $t_2$.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Over $N_1$ this is Theorem 9.32.19, part 2, in the unattained frame $\mathcal{F}_2$. Over $B_2$ this is Proposition 9.38.8 in $\mathcal{F}_1$. The last sentence is Lemma 9.32.2, part 4. $\square$

So a positive answer to the widened question in $(M\beta)$ needs an element of $[g]_{N_2} \cap \mathrm{Gen}(N_2)$ with a partner $z$ (Definition 9.28.26) such that $h(k(x, z))$ is neither $N_1$ nor $B_2$. Indeed, a partner $z$ with $h(k(x, z)) = N_1$ would make the element a t-coordinate of $N_2$ over $N_1$ by Lemma 9.32.2, part 3, and the same holds for $B_2$. Theorem 9.28.27 allows such partners. The parity condition is needed only in the attained frame.

Conversely, in Setting H with $(t_1, t_2)$ independent over $h(K_0)$, a counterexample to the widened question whose class has representatives of degree at most $p$ in both standard frames can only be in $(M\beta)$ or $(D\beta\beta)$ (Proposition 9.36.6, part 2, Proposition 9.38.7 and Proposition 9.38.10).

Now we treat (D).

**Proposition 9.38.10 ((D) reduces to $(D\beta\beta)$).** Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G \in [g]_{N_2}$ be an element of the nine term family in the configuration (D) of Proposition 9.36.6.

1. If $(\alpha)$ holds in $\mathcal{F}_1$ or in $\mathcal{F}_2$, then (a), (b) and (c) of Theorem 9.28.27 hold. Case $(\alpha)$ in $\mathcal{F}_1$ gives the partner $t_1$, and case $(\alpha)$ in $\mathcal{F}_2$ gives the partner $t_2$.
2. Let a standard frame $(B, N_2, W)$ be in case (iii) of Theorem 9.35.4. Then $D_B(g) \in \{0, \infty\}$, and if $D_B(g) = \infty$, then (a), (b) and (c) of Theorem 9.28.27 hold.
3. So if (a) fails, $G$ is in the configuration $(D\beta\beta)$, and each standard frame in case (iii) has $D_B(g) = 0$.

Status: a result of this project from the research notes p9, checked by the referee report on them. As the report notes, the claim $D_B(g) = 0$ is meant after the case $D_B(g) = \infty$ is removed.

This statement is not in Lean.

*Proof.* As in the proof of Proposition 9.38.7, we may replace $g$ by $G$.

(1) This is Proposition 9.38.5 in each frame.

(2) By Theorem 9.35.4, case (iii), $D_B(g) \ge 0$. By Proposition 9.32.3, part 2, $D_B(g) > 0$ implies $D_B(g) = \infty$, and then $[g]_{N_2}$ meets $B$. Say $g$ is congruent to $b \in B$.

- If $B = N_1$, this is (Alt1') for the pair $(t_1, t_2)$, with $\operatorname{dist}(t_1, K_0) \le \lambda_1 < \infty$ by (Acc).
- If $B = B_2$, this is (Alt1') for the pair $(t_2, t_1)$, which is independent by Lemma 9.28.39, with $\operatorname{dist}(t_2, K_0) \le \lambda_2 < \infty$.

Theorem 9.28.27, item 2, in Setting H gives (a).

(3) If (a) fails, parts 1 and 2 exclude $(\alpha)$ in both frames and $D_B(g) = \infty$ in each frame in case (iii). By Proposition 9.38.3, part 3, both frames are in $(\beta)$. $\square$

What is left of (M) and (D) is a set of conditions on values. We record them, and we record what the separated elements of the family give.

**Remark 9.38.11 (necessary conditions, and the separated elements).** Let a standard frame be in case $(\beta)$, with the normalized representative $g = a_0 + a_1W + uW^p$. Take $e_A \in B$ with $\nu(e_A) = r$ in $[a_0]_B$ (Proposition 9.38.2). Then:

- $[g]_{N_2}$ contains $e_A + R$;
- $\nu(e_A + uW^p) > r$ (Proposition 9.38.3, part 4);
- every value of $[g]_{N_2}$ lies in $p\Gamma$ and is below its supremum $s_g$;
- $s_g \le D_B(g) = \chi$ when the frame has an attained obstruction, since $\nu(e) < \operatorname{dist}(e, B)$ for $e \in [g]_{N_2}$ by Lemma 9.38.1, part 1.

In $(M\beta)$ we have, in addition, $s_g \le \chi_1 < \chi_2 = D_{N_1}(g)$, and $D_{N_1}(g)$ is not attained (Theorem 9.32.19, part 2). These are conditions on values. We know neither a contradiction nor an example. This is open.

The separated elements. Let $G$ have $c_{ij} = 0$ for all $i, j \ge 1$. Then $G = D + E$ with $D = c_{10}t_1 + c_{p0}t_1^p \in N_1$ and $E = c_{00} + c_{01}t_2 + c_{0p}t_2^p \in B_2$.

- The separated part of $(M\beta)$ is empty. In (M), with $\mathcal{F}_2$ the unattained frame, Lemma 9.36.5, part 1, gives $a = c_{1p} \ne 0$, and in the exchanged orientation it gives $b = c_{p1} \ne 0$. Directly: if $a = c_{pp} = 0$, then $u = c_{0p} \in h(K_0)$, and $\delta_2$ is attained or infinite by Proposition 9.36.3, part 0, so $\mathcal{F}_2$ has no unattained obstruction.
- In the separated part of $(D\beta\beta)$, $(\beta)$ in $\mathcal{F}_1$ is a condition on $[a'_0]_{B_2} = [E]_{B_2}$, and $(\beta)$ in $\mathcal{F}_2$ is a condition on $[c_{00} + D]_{N_1}$. Corollary 9.28.30 applies to $g = (c_{00} + D) + (E - c_{00})$ and to $g = D + E$. It gives (a) unless both classes of one of these two splittings are ramified. So the separated part of $(D\beta\beta)$ that Corollary 9.28.30 does not cover lies inside the case of two ramified classes of Remark 9.28.48, at the values $r_1$ and $r_2$.

As a heuristic, not a proof, we expect $(D\beta\beta)$ to be the second level form of the case of two ramified classes of Remark 9.28.48. We have no proof that the mixed terms $c_{ij}$ with $i, j \ge 1$ can be removed.

Status: a description of this project from the research notes p9, checked by the referee report on them. We add the observation of the report that the separated part of $(M\beta)$ is empty. The first and the last paragraph state open questions and a heuristic.

This statement is not in Lean.

### Part B. The condition $(A_L)$

In this part $(B, L, W)$ is any frame, $F \in B[X]$ is nonconstant, and we use the numbers of Definition 9.36.8. We put $\Phi = F^{[p]}$, so that $U = \Phi(W)$, and
$$m_{od} = \min\{w_i(\Phi) : i \ge 1, p \nmid i\},$$
with $m_{od} = \infty$ if $\Phi^{[i]} = 0$ for all these $i$. We assume that $\delta$ is finite. Example 9.36.10 shows that $(A_L)$ can fail. We now locate exactly where.

**Proposition 9.38.12 (the odd bound).**

1. For every $c \in L$, $p\nu(\vartheta - c) = \nu(U - c^p) < m_{od}$ when $m_{od}$ is finite. So $p\delta \le m_{od}$.
2. If $p\delta = m_{od}$, then $\delta$ is not attained in $B$, and $(A_L)$ holds.

Status: a result of this project from the research notes p9, checked by the referee report on them. Part 1 is Lemma 9.35.2 for the polynomial $\Phi$.

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.35.2 with $\Phi$ in the place of $U$. Since $(\vartheta - c)^p = U - c^p$, the value $p\nu(\vartheta - c)$ is $\nu(U - c^p)$. Taking $c \in B$ gives $p\delta \le m_{od}$.

(2) Now $m_{od} = p\delta$ is finite. By part 1, $p\nu(\vartheta - c) < m_{od} = p\delta$ for every $c \in L$. For $c \in B$ this says that $\delta$ is not attained. For $c \in L$ it is $(A_L)$. $\square$

**Proposition 9.38.13 ($(A_L)$ below the least weight of $\Phi$).** Let $\delta$ be finite and not attained in $B$. If $\Phi$ is constant, or if $p\delta < \mu_\Phi$, then $(A_L)$ holds.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* If $\Phi$ is constant, then $U \in B$, and $\vartheta$ is algebraic over $B$. Lemma 9.32.18 gives $(A_L)$.

Otherwise $\operatorname{dist}(U, B) = \mu_\Phi$ by Proposition 9.26.6. Since $p\delta < \mu_\Phi$, there is $u \in B$ with $\nu(U - u) > p\delta$. Put $\vartheta' = u^{1/p}$. Then $\nu(\vartheta - \vartheta') = \nu(U - u)/p > \delta$. For $b \in B$ we have $\nu(\vartheta - b) < \delta < \nu(\vartheta - \vartheta')$, so $\nu(\vartheta' - b) = \nu(\vartheta - b)$. Hence $\operatorname{dist}(\vartheta', B) = \delta$, and it is not attained. The element $\vartheta'$ is algebraic over $B$, so Lemma 9.32.18 gives $\nu(\vartheta' - c) < \delta$ for every $c \in L$. If some $c \in L$ had $\nu(\vartheta - c) \ge \delta$, then
$$\nu(\vartheta' - c) \ge \min(\nu(\vartheta' - \vartheta), \nu(\vartheta - c)) \ge \delta,$$
a contradiction. $\square$

The two propositions leave a thin set.

**Theorem 9.38.14 (where $(A_L)$ can fail).** Let $\delta$ be finite and not attained in $B$, and assume that $(A_L)$ fails. Then:

1. $\mu_\Phi \le p\delta < m_{od}$. So $M(\Phi) \subseteq \{p^s : s \ge 1\}$, and for $p = 2$, $M(\Phi) \subseteq \{p^s : s \ge 2\}$.
2. There is $C \in B[X]$ such that $\Phi - C^p$ is constant or $\mu_{\Phi - C^p} > p\delta$. So for every $j \ge 1$,
$$\nu\big(\Phi^{[pj]}(W) - C^{[j]}(W)^p\big) > p\delta - pj\lambda.$$
In particular $\beta_{p^s}(\Phi) \in p\Gamma$ for every $p^s \in M(\Phi)$.
3. For every $p^s \in M(\Phi)$, $w_{p + p^s}(F) = \mu_\Phi + p\lambda$. So
$$\rho \le w_{p + p^s}(F) = \mu_\Phi + p\lambda \le \chi.$$

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.38.13, $\Phi$ is not constant and $\mu_\Phi \le p\delta$. By Proposition 9.38.12, $p\delta \le m_{od}$, and equality would give $(A_L)$. So $p\delta < m_{od}$. Every index $i$ with $p \nmid i$ has $w_i(\Phi) \ge m_{od} > \mu_\Phi$, so it is not in $M(\Phi)$. By Proposition 9.26.18, part 2, every element of $M(\Phi)$ is a power of $p$, and $1 = p^0$ is excluded. For $p = 2$, (HD2) gives $\Phi^{[2]} = (F^{[2]})^{[2]} = \binom{4}{2}F^{[4]} = 0$, so $2 \notin M(\Phi)$.

(2) Take $c \in L$ with $\nu(\vartheta - c) \ge \delta$. By Lemma 9.26.10, part 1, there is $C \in B[X]$ with $\nu(c - C(W)) > \delta$. Then $\nu(\vartheta - C(W)) \ge \delta$, and
$$(\Phi - C^p)(W) = U - C(W)^p = (\vartheta - C(W))^p$$
has value at least $p\delta$. If $\Phi - C^p$ is not constant, (Str) gives $\mu_{\Phi - C^p} > \nu((\Phi - C^p)(W)) \ge p\delta$. By (HD1), $(\Phi - C^p)^{[pj]} = \Phi^{[pj]} - (C^{[j]})^p$, and its weight is greater than $p\delta$. This is the displayed inequality. If $\Phi - C^p$ is constant, the left side is $\infty$.

Let $p^s \in M(\Phi)$, and take $j = p^{s - 1}$. Then
$$\beta_{p^s}(\Phi) = \mu_\Phi - p^s\lambda \le p\delta - p^s\lambda,$$
and the difference $\Phi^{[p^s]}(W) - C^{[j]}(W)^p$ has a larger value. So $\beta_{p^s}(\Phi) = p\nu(C^{[j]}(W))$, which lies in $p\Gamma$, because $L$ has the value group $\Gamma$.

(3) By (HD2), $\Phi^{[p^s]} = (F^{[p]})^{[p^s]} = \binom{p + p^s}{p}F^{[p + p^s]}$. By part 1, $s \ge 2$ when $p = 2$. So by Lemma 9.38.1, part 3, the coefficient is a unit of $k$. Hence $w_{p^s}(\Phi) = \nu(F^{[p + p^s]}(W)) + p^s\lambda = w_{p + p^s}(F) - p\lambda$. Since $p^s \in M(\Phi)$, $w_{p + p^s}(F) = \mu_\Phi + p\lambda$. The index $p + p^s$ is at least $2$ and is not $p$, so $\rho \le w_{p + p^s}(F)$. Finally $\mu_\Phi \le p\delta$ gives $\mu_\Phi + p\lambda \le p\delta + p\lambda = \chi$. $\square$

**Corollary 9.38.15 (the range of $(A_L)$).** Let $\delta$ be finite and not attained in $B$.

1. If $\rho > \chi$, then $(A_L)$ holds. So the hypothesis $(A_L)$ of Theorem 9.36.9 can be dropped when $\rho > \chi$.
2. In the region (b) of Theorem 9.36.13 ($\chi < 0$, $\xi \ge \chi$ and $\rho \ge \chi$), $(A_L)$ can fail only on the boundary where some $p^s \in M(\Phi)$ has $\rho = \chi = w_{p + p^s}(F)$, $\mu_\Phi = p\delta$ and $\beta_{p^s}(\Phi) \in p\Gamma$.
3. If some $p^s \in M(\Phi)$ has $\beta_{p^s}(\Phi) \notin p\Gamma$, then $(A_L)$ holds.
4. If $1 \in M(\Phi)$, then $(A_L)$ holds, in any frame.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) and (3) are the contrapositives of Theorem 9.38.14, parts 3 and 2. For (2), if $(A_L)$ fails, Theorem 9.38.14 gives $p^s \in M(\Phi)$ with $\rho \le w_{p + p^s}(F) \le \chi \le \rho$. So all three are equal, and $\mu_\Phi + p\lambda = \chi$ gives $\mu_\Phi = p\delta$. Part 2 of the theorem gives $\beta_{p^s}(\Phi) \in p\Gamma$. (4) is the contrapositive of Theorem 9.38.14, part 1. $\square$

Part 4 contains Proposition 9.36.11, which needs Setting H and coefficients of $\Phi$ in $h(K_0)$. Recall also the first remark after Definition 9.36.8: if $(A_L)$ holds, then $\xi < \chi/p$.

The next example is Example 9.36.10 with a small change of the top coefficient. The change removes every exact $p$-th power from the coefficients. The failure of $(A_L)$ stays, and one peeling step with an error still removes it.

**Example 9.38.16 (peeling with an error removes a failure of $(A_L)$).** Let $p \ge 3$, assume Setting H with $(t_1, t_2)$ independent over $h(K_0)$, and work in $\mathcal{F}_1 = (B_2, N_2, t_1)$. Assume that $\lambda_1 < 0$ and $\nu(t_1) \ge (2p - 1)\lambda_1$. Let $a \in K_0$ be a monomial with $\nu(a) \notin p\Gamma$ and with $\nu(a)$ greater than each of the numbers
$$0, \quad p(\lambda_1 - \nu(t_1)), \quad (p - 1)(-\nu(t_1) - \lambda_1), \quad \nu(t_1) - (2p - 1)\lambda_1, \quad -2p\lambda_1.$$
Put $F = (1 + a)X^{2p}$. Then:

1. $\delta = \lambda_1$, and it is not attained. $(A_L)$ fails at $c = 2t_1 \in N_2$.
2. $\chi = \rho = 2p\lambda_1 < 0$, and $\xi = \nu(t_1) + \lambda_1 \ge \chi$. So $F$ lies in the region (b) of Theorem 9.36.13, on the boundary $\rho = \chi$ of Corollary 9.38.15, part 2, with $s = 1$.
3. $[F(t_1)]_{N_2}$ contains $G(t_1)$ with $G = X^2 + aX^{2p}$ and $M(G) = \{1\}$. So it contains a t-coordinate of $N_2$ over $B_2$ with the distance $\xi$.
4. The coefficient $1 + a$ is not a $p$-th power in $B_2$. So no exact $p$-th power can be peeled. Peeling with an error, as in Lemma 9.35.28 with $d = 2p$ and $b' = 1$, subtracts $\wp(t_1^2)$, leaves $aX^{2p}$, and reaches $M = \{1\}$. Here $\chi_d = \nu(a) + 2p\lambda_1 > 0$, so this is inside Lemma 9.35.28.

The hypotheses can be met. For $\gamma \in \Gamma$, the pair $(x^\gamma t_1, t_2)$ is independent over $h(K_0)$ with the same fields $N_1$, $B_2$ and $N_2$, and it has $\lambda_1 + \gamma$ and $\nu(t_1) + \gamma$ in the place of $\lambda_1$ and $\nu(t_1)$. So both conditions on $t_1$ hold for $\gamma$ small enough, as in Example 9.36.10. The values of the variables $x$ are independent, so $\Gamma$ is a nonzero free abelian group of finite rank and $\Gamma \ne p\Gamma$, and $\gamma_0 + p\gamma'$ with $\gamma_0 \notin p\Gamma$ and $\gamma' \in \Gamma$ large gives a value of $a$ as required.

Status: a result of this project from the research notes p9, checked by the referee report on them. We use the repair of the report on its framing: the example confirms the peeling of Lemma 9.35.28, which allows an error, and the heuristic of Section 9.36 on coefficients with a well approximable $p$-th root.

This statement is not in Lean.

*Proof.* The derivatives. By (Lucas), $\binom{2p}{i} \ne 0$ in $k$ only for $i \in \{0, p, 2p\}$, and $\binom{2p}{p} = 2$. So $F^{[1]} = 0$, $F^{[p]} = 2(1 + a)X^p$, $F^{[2p]} = 1 + a$, and the other derivatives of positive order are $0$. So $y = 0$, $\Phi = 2(1 + a)X^p$, $M(\Phi) = \{p\}$ and $\beta_p(\Phi) = \nu(2(1 + a)) = 0$, since $\nu(a) > 0$.

(1) We have $U = 2(1 + a)t_1^p$. Since $2^p = 2$ in $\mathbb{F}_p$ and $(1 + a)^{1/p} = 1 + a^{1/p}$,
$$\vartheta = 2t_1 + z, \qquad z = 2a^{1/p}t_1.$$
Here $\nu(z) = \nu(a)/p + \nu(t_1) > \lambda_1$, since $\nu(a) > p(\lambda_1 - \nu(t_1))$. For $b \in B_2$ we have $\nu(2t_1 - b) < \lambda_1$, because $\operatorname{dist}(2t_1, B_2) = \lambda_1$ is not attained (Lemma 9.38.1, part 1). So $\nu(\vartheta - b) = \nu(2t_1 - b)$. Hence $\delta = \lambda_1$, and it is not attained. Finally $\nu(\vartheta - 2t_1) = \nu(z) > \delta$, so $(A_L)$ fails at $c = 2t_1$.

(2) We have $\chi = p(\delta + \lambda_1) = 2p\lambda_1 < 0$. Since $y = 0$ and $\nu(z) > \nu(t_1)$ (because $\nu(a) > 0$), $\xi = \nu(\vartheta) + \lambda_1 = \nu(t_1) + \lambda_1$, and $\nu(t_1) \ge (2p - 1)\lambda_1$ gives $\xi \ge \chi$. The only index $i \ge 2$ with $i \ne p$ and $F^{[i]} \ne 0$ is $2p$, so $\rho = w_{2p}(F) = \nu(1 + a) + 2p\lambda_1 = \chi$. Also $\mu_\Phi = w_p(\Phi) = p\lambda_1 = p\delta$, and $\beta_p(\Phi) = 0 \in p\Gamma$, as Corollary 9.38.15, part 2, requires.

(3) We have $F(t_1) - G(t_1) = t_1^{2p} - t_1^2 = \wp(t_1^2)$. The nonzero derivatives of $G$ of positive order are $G^{[1]} = 2X$, $G^{[2]} = 1$, $G^{[p]} = 2aX^p$ and $G^{[2p]} = a$. Their weights are
$$w_1 = \nu(t_1) + \lambda_1, \quad w_2 = 2\lambda_1, \quad w_p = \nu(a) + p\nu(t_1) + p\lambda_1, \quad w_{2p} = \nu(a) + 2p\lambda_1.$$
By (Imm), $w_2 > w_1$. The bounds $\nu(a) > (p - 1)(-\nu(t_1) - \lambda_1)$ and $\nu(a) > \nu(t_1) - (2p - 1)\lambda_1$ give $w_p > w_1$ and $w_{2p} > w_1$. So $M(G) = \{1\}$. By Lemma 9.26.10, part 2, and Proposition 9.26.6, $G(t_1)$ is a t-coordinate of $N_2$ over $B_2$ with the distance $w_1 = \xi$.

(4) The element $a^{1/p}$ is a monomial with the exponent $\nu(a)/p \notin \Gamma$. So for every $h \in H$, the series $1 + a^{1/p} - h$ keeps the term with this exponent, and $\nu(1 + a^{1/p} - h) \le \nu(a)/p$, with equality at $h = 1$. If $1 + a = c^p$ with $c \in B_2 \subseteq H$, then $c = 1 + a^{1/p}$, which is not in $H$. So $1 + a$ is not a $p$-th power in $B_2$. Since $1 \in B_2 \subseteq H$, the same estimate gives $\operatorname{dist}((1 + a)^{1/p}, B_2) = \nu(a)/p$. Lemma 9.35.28 with $d = 2p$, $c_d = 1 + a$ and $b' = 1$ gives $F_{new} = F - X^{2p} + X^2 = G$ and $\chi_d = \nu(a) + 2p\lambda_1 > 0$. $\square$

With $a = 0$ this is Example 9.36.10 in the frame $\mathcal{F}_1$. The term $a$ removes every exact $p$-th power from the coefficients and changes nothing else. So the failure of $(A_L)$ is caused by the root $(2(1 + a))^{1/p}t_1$ of the term of $\Phi$, which is close to the element $2t_1$ of $L$. It is not caused by exact $p$-th powers. The example is consistent with Proposition 9.35.26, part 2, since $M((1 + a)X^{2p}) = \{p\}$. It confirms the peeling of Lemma 9.35.28, and the heuristic in item 2 of What stays open of Section 9.36: $(A_L)$ should hold after each index whose coefficient has a well approximable $p$-th root has been peeled. Theorem 9.38.14, part 2, makes the needed precision exact. As a heuristic, not a proof, we expect $(A_L)$ to hold after every such dominant index has been peeled with an error. Theorem 9.38.14, part 2, proves that approximability is necessary. Sufficiency needs the termination of the peeling, which is also the open point of Proposition 9.38.19.

### Part C. The tables of regions

In this part $(B, L, W)$ is any frame, and $F \in B[X]$ is nonconstant of any degree, with the numbers of Definition 9.36.8. Recall from the remark after Definition 9.36.8 that, for $b \in B$, $F(W) - F_b(W) = \wp(bW)$, and that only the derivatives at $1$ and $p$ change:
$$w_1(F_b) = \nu(y + b) + \lambda \ge \min(\xi, \nu(\vartheta - b) + \lambda), \qquad w_p(F_b) = p(\nu(\vartheta - b) + \lambda),$$
and $w_i(F_b) = w_i(F)$ for $i \notin \{1, p\}$. The inequality holds because $y + b = (\vartheta + y) - (\vartheta - b)$.

**Definition 9.38.17 (three kinds of conclusion).** For $F$ as above we say:

- (T) holds if $M(F_b) = \{1\}$ for some $b \in B$. Then $F_b(W)$ is a t-coordinate of $L$ over $B$ in $[F(W)]_L$ (Lemma 9.26.10, part 2).
- (Mb) holds if $[F(W)]_L$ meets $B$.
- (Dom) holds if some $b \in B$ has $\mu_{F_b} = \rho < \infty$. Then $M(F_b)$ contains an index $i \ge 2$ with $i \ne p$, and $i = p^s$ with $s \ge 2$ by Proposition 9.26.18, part 2.

Status: a definition of this project from the research notes p9, checked by the referee report on them.

The case (Mb) is reached through the following fact. If $\mu_{F_b} > 0$ or $F_b$ is constant, then $\operatorname{dist}(F_b(W), B) > 0$ by Proposition 9.26.6, so $D_B(F(W)) > 0$, and Proposition 9.32.3, part 2, shows that the class meets $B$.

**Theorem 9.38.18 (the tables).** Each of the following tables covers all cases.

(I) $\delta = \infty$.

- $\xi < \rho$ gives (T), with the distance $\xi$.
- $\min(\xi, \rho) > 0$ gives (Mb).
- $\rho \le \min(\xi, 0)$ gives (Dom), for each $b$ with $\nu(\vartheta - b)$ large enough.

(II) $\delta$ finite and not attained, $\chi > 0$.

- $\xi < \min(\chi/p, \rho)$ gives (T).
- $\min(\xi, \rho) > 0$ gives (Mb).
- $\rho \le \min(\xi, 0)$ gives (Dom), for each $b$ with $\nu(\vartheta - b)$ close enough to $\delta$.

(III) $\delta$ finite and not attained, $\chi = 0$.

- $\xi < \min(0, \rho)$ gives (T).
- $\rho < 0$ and $\rho \le \xi$ give (Dom), for each $b$ with $\nu(\vartheta - b)$ close enough to $\delta$.
- $\xi \ge 0$ and $\rho \ge 0$ force $\rho = 0$. Then $(A_L)$ fails, some $p^s \in M(\Phi)$ has $w_{p + p^s}(F) = 0$, $\mu_\Phi = p\delta$, and $D_B(F(W)) \in \{0, \infty\}$. If $D_B(F(W)) = \infty$, (Mb) holds. The case $D_B(F(W)) = 0$ is open.

(IV) $\delta$ finite and not attained, $\chi < 0$. This is Theorem 9.36.13. By Corollary 9.38.15, part 2, $(A_L)$ holds in its region (b) except on the boundary $\rho = \chi$ described there.

(V) $\delta$ finite and attained at $b_0 \in B$. Put $F_0 = F_{b_0}$ and $w_1^0 = w_1(F_0)$. Then $w_p(F_0) = \chi$.

- (A1) $w_1^0 < \min(\chi, \rho)$ gives (T) with $b = b_0$.
- (A2) $\min(w_1^0, \chi, \rho) > 0$ gives (Mb).
- (A3) $\rho < \chi$, $\rho \le w_1^0$ and $\rho \le 0$ give (Dom) with $b = b_0$.
- (A4) $\chi \le \min(w_1^0, \rho)$ and $\chi \le 0$. This is the attained obstruction: $\mu_{F_0} = \chi$, $p \in M(F_0)$, and $D_B(F(W)) \ge \chi$.

On (A4) we know the following. For $F = a_0 + a_1X + uX^p$, (A4) with $\chi < 0$ is an attained obstruction of Definition 9.35.1, and $D_B = \chi$ is attained by $F_0$ (Theorem 9.35.3, part 2). (A4) with $\chi = 0$ is case (iii) of Theorem 9.35.4, and $D_B \in \{0, \infty\}$ (Theorem 9.35.4, case (iii), and Proposition 9.32.3, part 2); $D_B = \infty$ is a case of (Mb). For degree at most $p$ with middle indices (the case (R1b) of Theorem 9.35.29) and $\chi < 0$, the upper bound part of the proof of Theorem 9.35.3, part 2, applies unchanged, because it uses only the indices $1$, $p$ and $ph > p$, and $F^{[ph]} = 0$. So $D_B = \chi$ there as well. Above degree $p$ with $\chi < 0$, the upper bound $D_B \le \chi$ is open. With $\chi = 0$, $D_B \in \{0, \infty\}$ in every degree. If $D_B = 0$, it is attained by $F_0(W)$ (Remark 9.68.7).

Status: a result of this project from the research notes p9, checked by the referee report on them. We use the repair of the report on the paragraph on (A4): the case $\chi = 0$ gives only $D_B \in \{0, \infty\}$, and the case (R1b) needs the extension of the upper bound of Theorem 9.35.3, part 2.

This statement is not in Lean.

*Proof.* The regions of (T). They follow from Theorem 9.35.27, which needs $\xi < \min(\chi, \chi/p, \rho)$ and applies for every $\delta$. In (I), $\chi = \infty$. In (II), $\chi/p < \chi$. In (III), $\min(\chi, \chi/p) = 0$. In (A1), take $b = b_0$: $w_1(F_0) < w_p(F_0) = \chi$ and $w_1(F_0) < \rho \le w_i(F_0)$ for $i \notin \{1, p\}$, so $M(F_0) = \{1\}$.

The regions of (Mb). Assume $\min(\xi, \rho) > 0$. In (I), take $b$ with $\nu(\vartheta - b) + \lambda > 0$, which exists since $\delta = \infty$. In (II), take $b$ with $\nu(\vartheta - b) + \lambda > 0$, which exists since the supremum of these numbers is $\chi/p > 0$. Then $w_p(F_b) > 0$, $w_1(F_b) \ge \min(\xi, \nu(\vartheta - b) + \lambda) > 0$, and the other weights are at least $\rho > 0$. So $\mu_{F_b} > 0$ or $F_b$ is constant, and the fact before the theorem gives (Mb). In (A2), $F_0$ already has $\mu_{F_0} > 0$ or is constant.

The regions of (Dom). Here $\rho$ is finite, $\rho \le \xi$ and $\rho \le 0$, and in (III) $\rho < 0$. Let $b$ be close to $\vartheta$ in the sense stated. Then $w_p(F_b) > \rho$, because $w_p(F_b)$ tends to $\chi$ and $\chi > \rho$, or $\chi = \infty$. Also $w_1(F_b) \ge \min(\xi, \nu(\vartheta - b) + \lambda) \ge \rho$, because $\nu(\vartheta - b) + \lambda$ tends to $\chi/p > \rho$, or to $\infty$. So $\mu_{F_b} = \rho$. In (A3) the same holds for $F_0$, since $w_p(F_0) = \chi > \rho$.

Coverage of (I) and (II). If $\rho > 0$, then either $\xi > 0$, which is (Mb), or $\xi \le 0$. In the second case $\xi < \rho$, and in (II) also $\xi \le 0 < \chi/p$, which is (T). If $\rho \le 0$, then either $\xi < \rho$, which is (T) (in (II) because $\rho \le 0 < \chi/p$), or $\xi \ge \rho$, which is (Dom).

Coverage of (III). If (T) fails, then $\xi \ge \min(0, \rho)$. If (Dom) fails, then $\rho \ge 0$ or $\rho > \xi$. If $\rho > \xi$, then $\xi \ge \min(0, \rho)$ forces $\min(0, \rho) = 0$, so $\rho \ge 0$. In both cases $\rho \ge 0$ and $\xi \ge \min(0, \rho) = 0$.

The last region of (III). Here $\xi \ge 0 = \chi/p$. If $(A_L)$ held, the first remark after Definition 9.36.8 would give $\xi < \chi/p$. So $(A_L)$ fails. By Corollary 9.38.15, part 1, $\rho \le \chi = 0$, so $\rho = 0$. Theorem 9.38.14, part 3, gives $p^s \in M(\Phi)$ with $0 = \rho \le w_{p + p^s}(F) = \mu_\Phi + p\lambda \le \chi = 0$. So $w_{p + p^s}(F) = 0$ and $\mu_\Phi = p\delta$. For every $b \in B$, $w_p(F_b) < 0$, since $\delta$ is not attained, and $w_p(F_b)$ tends to $0$. Also $w_1(F_b) \ge \min(\xi, \nu(\vartheta - b) + \lambda)$, where $\xi \ge 0$ and $\nu(\vartheta - b) + \lambda$ tends to $0$, and the other weights are at least $\rho = 0$. So the supremum of $\mu_{F_b}$ over $b \in B$ is at least $0$, and $D_B(F(W)) \ge 0$ by Proposition 9.32.3, part 1. By Proposition 9.32.3, part 2, $D_B(F(W)) \in \{0, \infty\}$, and $\infty$ means (Mb).

(IV) is Theorem 9.36.13 and Corollary 9.38.15, part 2.

Coverage of (V). Put $m = \min(w_1^0, \chi, \rho)$. If $m > 0$, this is (A2). If $w_1^0 < \min(\chi, \rho)$, this is (A1). Otherwise $m = \min(\chi, \rho) \le 0$ and $w_1^0 \ge m$. Then $\rho < \chi$ gives (A3), and $\chi \le \rho$ gives (A4).

The claims on (A4). By (A4), $w_1(F_0) \ge \chi$, $w_p(F_0) = \chi$ and $w_i(F_0) \ge \rho \ge \chi$ for the other $i$. So $\mu_{F_0} = \chi$ and $p \in M(F_0)$, and $D_B \ge \mu_{F_0}$ by Proposition 9.32.3, part 1. For $F = a_0 + a_1X + uX^p$ with $\chi < 0$, we have $\xi = \nu((\vartheta - b_0) + (a_1 + b_0)) + \lambda \ge \min(\chi/p, w_1^0) \ge \chi$, so this is an attained obstruction, and Theorem 9.35.3, part 2, applies. For $\chi = 0$ the same estimate gives $\xi \ge 0$, and $\xi \le \chi/p = 0$ since $\nu(\vartheta + a_1) \le \delta$ for $-a_1 \in B$. So $\xi = \chi = 0$, which is case (iii). The proof of the upper bound in Theorem 9.35.3, part 2, uses the bound (N), $w_p(F_{b_0}) = \chi$, the index $1$, the index $p$ and the indices $ph > p$ of $P = F_0 + C^p - C$. When $\deg F \le p$, the middle indices $1 < i < p$ of $F_0$ have $w_i(F_0) \ge \rho \ge \chi$, and $F_0^{[ph]} = 0$ for $ph > p$, so the same steps run. $\square$

So the cases that are not decided are the following. In (I) to (III): the region (Dom), and the last region of (III) with $D_B = 0$. In (IV): the region (c) of Theorem 9.36.13, and the boundary $\rho = \chi$ of its region (b), where $(A_L)$ can fail. The rest of region (b) is the unattained obstruction, a negative result in that frame. In (V): the region (A3), which is (Dom), and (A4) above degree $p$. Outside (A4), every case that is not decided is Frobenius dominant: either an index $p^s$ with $s \ge 2$ attains $\mu_{F_b}$, or the index $p + p^s$ of $F$ attains $\rho$ while $p^s$ dominates $\Phi$.

In the Frobenius dominant region, an attained supremum is decided by the tie hypothesis of Proposition 9.32.3, part 4.

**Proposition 9.38.19 (the region (Dom) with an attained supremum).** Let $[F(W)]_L$ be a defect class with $D_B(F(W)) < 0$. Assume that (Dom) holds with some $F_b$ that is a polynomial maximizer, that is, $\mu_{F_b} = \rho = D_B(F(W))$.

1. If the tie hypothesis (P) of Proposition 9.32.3, part 4, holds, then $[F(W)]_L$ contains a t-coordinate of $L$ over $B$. Here (P) says that each polynomial maximizer $F'$ with $J(F') > 1$ has $\beta_{J(F')}(F') \in p\Gamma$.
2. If $\lambda \in \Gamma$ and $\rho \in p\Gamma$, then (P) holds, so the class contains a t-coordinate.
3. If $\lambda \in \Gamma$ and $\rho \notin p\Gamma$, then the class contains no t-coordinate of $L$ over $B$.

Status: a result of this project from the research notes p9, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The supremum is attained by $F_b$, so this is Proposition 9.32.3, part 4.

(2) and (3) We use Proposition 9.32.3, part 5, with $D = \rho$, which is attained. Each $J > 1$ in the set $M$ of a polynomial maximizer is a power $p^s$ with $s \ge 1$ (Proposition 9.26.18, part 2). So $\beta_J = D - p^s\lambda$ lies in $p\Gamma$ if and only if $D$ does. If $\rho \in p\Gamma$, part 5 gives a t-coordinate. If $\rho \notin p\Gamma$, part 5 says that the class contains a t-coordinate if and only if every polynomial maximizer has $M = \{1\}$. The maximizer $F_b$ has $p^s \in M(F_b)$ with $s \ge 2$, so there is none. $\square$

What is open in the region (Dom) is the following.

- $D_B > \rho$: then no $F_b$ is a maximizer. The peeling of Proposition 9.26.23, used in the proof of Proposition 9.32.3, part 4, raises the weight at $p^s$ by subtracting $\wp(dW^{p^{s - 1}})$, whenever $\beta_{p^s} \in p\Gamma$. We do not know whether it reaches the supremum after finitely many steps.
- $D_B$ not attained: this needs an infinite peeling sequence. It is the second level analogue of the case (Res-d.b) of Corollary 9.35.10. As a heuristic, not a proof, we expect it to occur exactly through an element $\vartheta$ with $\vartheta^p \in B$ whose distance to $B$ is not attained, as in Theorem 9.32.19.
- $\rho \notin p\Gamma$ with $\lambda \in \Gamma$: by Proposition 9.38.19, part 3, this frame gives no t-coordinate. The question moves to the other frame or to partners outside the standard ones, as in Corollary 9.38.9.

### Part D. The Lean statement

**Remark 9.38.20 (what the generator step still needs).** The Lean proposition `Singularity.T5FrobeniusReduction.GeneratorStepSecondLevel` is unchanged since Remark 9.36.15. Its conclusion is the form (b) of Theorem 9.28.27 with an arbitrary partner $z \in N_2$. So every result of Sections 9.35, 9.36 and this section that gives (a) gives the Lean conclusion, once the Lean objects are identified with $N_2$ and the step. Beyond the Lean hypotheses, these results need the following.

1. Setting H. This contains the embedding of $N_2$ into $H = k((x^\Gamma))$, and the accumulation facts (Acc) that come with it. The Lean hypotheses contain `IsValueIndependent` for $x$, but not the embedding, and our results do not derive it.
2. The independence of $(t_1, t_2)$ over $h(K_0)$ with the condition (H) of Definition 9.28.38. It implies the Lean hypotheses on $t_1$ and $t_2$ (Remark 9.36.15), but the condition (H) is not a Lean hypothesis. It is used for the frame $\mathcal{F}_1$, for Proposition 9.28.45 in Proposition 9.38.5, and for Theorem 9.36.4.
3. A restriction on the class $[g]_{N_2}$, one of the following.
   - (i) The class meets $V_1$ and $V_2$, and the element of the nine term family is not in $(M\beta)$ and not in $(D\beta\beta)$ (Propositions 9.38.7 and 9.38.10). In Section 9.36 this read "not in (M) and not in (D)".
   - (ii) In some standard frame, a representative in a region (T) or (Mb) of Theorem 9.38.18, or in the region (a) of Theorem 9.36.13. This includes Corollary 9.36.14, first case, Example 9.36.12, and the regions (I), (II), (III), (A1) and (A2) of Theorem 9.38.18, in every degree. (T) gives (b) with $z$ the partner by Lemma 9.32.2, part 4. (Mb) gives (a) by Theorem 9.28.27, item 2, which needs Setting H.
   - (iii) A standard frame in (Dom) that satisfies the hypotheses of Proposition 9.38.19, part 1 or part 2.
4. One step only. The Lean statement is a statement on one step, so this costs nothing.

The Lean proposition quantifies over all data that satisfy its hypotheses, without Setting H, without the condition (H) and without a condition on the class. So it is neither proved nor refuted. No negative result of this section is a counterexample: Corollary 9.38.9 excludes only the two standard partners, and Definition 9.28.26 allows any partner.

Status: a description of this project from the research notes p9, checked by the referee report on them. The report checked the Lean statement on the current main branch of the Lean repository.

This statement is not in Lean. The Lean proposition it describes is open.

### What stays open

1. The configurations $(M\beta)$ and $(D\beta\beta)$ of Definition 9.38.4. They are the only obstructions left at degree at most $p$ in Setting H with independence. They need a partner outside $\{t_1, t_2\}$ or a counterexample to the widened question. The separated part of $(M\beta)$ is empty, and the separated part of $(D\beta\beta)$ lies inside the case of two ramified classes of Remark 9.28.48 (Remark 9.38.11). Section 9.40 settles $(M\beta)$: it is empty for every $p$ (Theorem 9.40.9). It reduces $(D\beta\beta)$, in the case where both standard partners fail, to (D-aa) and to (D-33) with $s_g = 0$ (Corollary 9.40.14), and the case of two ramified classes to the balanced case (Proposition 9.40.15).
2. The termination of peeling in the region (Dom), and the case of a supremum $D_B$ that is not attained (the list after Proposition 9.38.19). For a defect step without a standard partner this matters only in the balanced case (Proposition 9.40.16).
3. The last region of the table (III) of Theorem 9.38.18, with $D_B = 0$. At the level of a defect step, Section 9.40 reduces it to the case $s_g = D_B = 0$ (Proposition 9.40.18, part 1).
4. The boundary $\rho = \chi$ of the region (b) of Theorem 9.36.13, where $(A_L)$ can fail (Corollary 9.38.15, part 2). At the level of a defect step, Section 9.40 reduces it to the balanced case with $s_g = D_B \ge \chi$ (Proposition 9.40.18, part 2).
5. The attained obstruction (A4) of Theorem 9.38.18 above degree $p$ with $\chi < 0$: whether $D_B = \chi$. Section 9.40 settles it: $D_B = \chi$, and the class contains no t-coordinate, in every degree and for every $\lambda$ (Theorem 9.40.8).
6. The hypotheses of Remark 9.38.20: Setting H with the embedding into $H$, and the independence with the condition (H).

### Exercises

1. Compute $\binom{p + p^s}{p}$ modulo $p$ for $p = 2, 3, 5$ and $s = 1, 2, 3$, and compare with Lemma 9.38.1, part 3. *Hint:* write $p + p^s$ in base $p$ and use (Lucas).
2. Let $B$ be as in Lemma 9.28.1. Show that the set of values of the elements of $\wp(B)$ is $\{p\gamma : \gamma \in \Gamma, \gamma < 0\} \cup \Gamma_{\ge 0} \cup \{\infty\}$. *Hint:* Lemma 9.28.1, part 1, and (W3).
3. In Proposition 9.38.3, part 1, check the identity $(\chi - \lambda + \nu(W)) - (\chi - p\lambda + p\nu(W)) = (p - 1)(\lambda - \nu(W))$, and the inequality $\chi - \lambda < \delta$ for $\chi < 0$. *Hint:* $\chi - p\lambda = p\delta$.
4. Let $\Gamma = \mathbb{Z}$, $p = 2$, $\delta = 1/2$ and $\lambda = -5/6$. Show that $\delta \in \frac12\Gamma \setminus \Gamma$, $\lambda \in \mathbb{Q}\Gamma \setminus \Gamma$, $\chi = -2/3$, that $(1 - 2j)\chi \notin 2\Gamma$ for $j = 1$, and that $(1 - 2j)\chi \in 2\Gamma$ for $j = 2$. So these numbers violate $(\mathrm{Par}_\chi)$. *Hint:* $(1 - 4)(-2/3) = 2$. The exercise is on numbers only: we do not claim a frame with these values.
5. Check by hand that the table (V) of Theorem 9.38.18 covers all cases, for real numbers $w_1^0$, $\chi$ and $\rho$ with $\rho = \infty$ allowed. *Hint:* split by the sign of $m = \min(w_1^0, \chi, \rho)$, and then by which of the three numbers attains $m$.
6. In Example 9.38.16, compute all Hasse derivatives of $G = X^2 + aX^{2p}$, and check that $M(G) = \{1\}$ under the stated bounds on $\nu(a)$. *Hint:* $\binom{2}{i} = 0$ for $i \ge 3$, and $\binom{2p}{i} \ne 0$ in $k$ only for $i \in \{0, p, 2p\}$.
7. Let $p = 2$ and $\Phi = F^{[2]}$. Show that $\Phi^{[2]} = 0$ for every $F$. Deduce that $2 \notin M(\Phi)$. *Hint:* (HD2) and $\binom{4}{2} = 6$.
8. Show directly from Theorem 9.38.14, part 1, that $1 \in M(F^{[p]})$ implies $(A_L)$ when $\delta$ is finite and not attained. Explain why this contains Proposition 9.36.11. *Hint:* $1$ is not a power $p^s$ with $s \ge 1$.

### What this section does not prove

1. It does not prove T5-HR in any new cell. It proves the form (b) of Theorem 9.28.27 for more defect steps: those in case $(\alpha)$ in some standard frame, and those with a representative in a region (T) or (Mb) of Theorem 9.38.18.
2. It does not decide $(M\beta)$ or $(D\beta\beta)$. It does not show that they occur, or that they do not.
3. It does not prove $(A_L)$ on the boundary of Corollary 9.38.15, part 2, and it does not prove that peeling with an error terminates.
4. It does not decide the region (Dom) when the supremum is not attained by some $F_b$, or when the tie hypothesis fails. When the tie hypothesis fails at $D_B < 0$, Theorem 9.68.1 shows that the class contains no t-coordinate.
5. It does not decide (A4) above degree $p$ with $\chi < 0$, or the last region of (III) with $D_B = 0$. Section 9.68 decides the last region of (III) at $D_B = 0$ for classes that also meet $B + BW + BW^p$ (Corollary 9.68.10).
6. It does not prove or refute the Lean proposition `GeneratorStepSecondLevel`.

### The next step

Two lines continue this section. The first is the configuration $(M\beta)$. Under the parity condition the standard frames give no partner, so a proof must find a partner $z$ outside $\{t_1, t_2\}$, or the configuration gives a counterexample to the widened question. The necessary conditions of Remark 9.38.11 are the start for either. The second line is the region (Dom) and the boundary of $(A_L)$. Both are Frobenius dominant: an index $p^s$ with $s \ge 2$ carries the least weight. A termination argument for the peeling with an error of Lemma 9.35.28 and Proposition 9.26.23 would decide both, and it would leave only the attained obstruction (A4) above degree $p$.

### Status

- Lemma 9.38.1, Propositions 9.38.2, 9.38.3, 9.38.5, 9.38.7, 9.38.8, 9.38.10, 9.38.12, 9.38.13 and 9.38.19, Definitions 9.38.4 and 9.38.17, Remarks 9.38.6, 9.38.11 and 9.38.20, Corollaries 9.38.9 and 9.38.15, Theorems 9.38.14 and 9.38.18, and Example 9.38.16 come from the research notes p9. A referee report checked the notes and found no wrong result. The section uses every repair of the report: the scope and the trivial case of Proposition 9.38.2, the scope of the converse after Corollary 9.38.9, the empty separated part of $(M\beta)$ in Remark 9.38.11, the framing of Example 9.38.16, and the paragraph on (A4) in Theorem 9.38.18. The other repairs of the report concern the sources and the summaries of the notes, and the section cites the current numbers of Sections 9.35 and 9.36 in their place.
- The open questions and heuristics of the notes appear only as open questions and heuristics: in Remark 9.38.11, after Example 9.38.16, after Proposition 9.38.19, and in What stays open.
- Lemma 9.38.1, part 2, is in Lean as part of Theorem 9.35.3, part 0. No other statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two themes. The first is the comparison of an Artin-Schreier class over a standard base with the class of the same element over $N_2$. Since a root of $\wp(X) = a$ is algebraic over the base, Lemma 9.32.18 makes the two classes have the same values, and the failure of (Sm) becomes a statement on one class over the base. The second theme is the approximation of $p$-th roots above degree $p$. Lemma 9.35.2 and the identities of Hasse derivatives locate the failures of $(A_L)$ at the Frobenius indices $p + p^s$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their limits, through Lemma 3.54.10 and the accumulation points of Hahn series behind (Acc) and Proposition 9.36.3.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and the algebraic point test for t-elements, through Proposition 9.26.6, Proposition 9.26.18 and Lemma 9.32.18.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base (Lemmas 9.28.1 and 9.28.2), and the Artin-Schreier roots of elements of positive value (Lemma 4.2.19).
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter VIII, Theorem 4.12 (a regular extension and a free extension are linearly disjoint), through Lemma 9.35.19, part 6, which identifies the elements of the nine term family.
