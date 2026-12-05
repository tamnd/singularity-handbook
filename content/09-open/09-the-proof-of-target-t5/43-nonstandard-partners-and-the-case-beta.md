---
title: "Nonstandard partners and the case $(\\beta)$"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Nonstandard partners and the case $(\beta)$

Section 9.42 left two configurations inside the balanced case: (D-aa), and (D-33) at $s_g = 0$. In both, the two standard partners $t_1$ and $t_2$ fail. So the widened question, the form (b) of Theorem 9.28.27, can hold there only through a partner $z$ outside $\{t_1, t_2\}$. Section 9.42 named the candidates: the translated coordinates $t_1 - v$ with $v \in B_2$. Such a $z$ is a partner if the representative in its frame is in case $(\alpha)$ (Proposition 9.42.9). This section tests these candidates and others.

The first result closes the route through case $(\alpha)$. In any frame, for a representative of a defect step in case (iii) or with an attained obstruction, the split between $(\alpha)$ and $(\beta)$ is decided by one comparison: $(\beta)$ holds if and only if $s_g > r$ (Proposition 9.43.4). Since $r < \chi \le D_B(g)$, case $(\alpha)$ forces $s_g < D_B(g)$. In (D-aa) and in (D-33) at $0$ the frame suprema over $B_2$ and $N_1$ are equal to $s_g$, so every such frame over $B_2$ or $N_1$ is in case $(\beta)$ (Corollary 9.43.5). This includes every coordinate $t_1 - v$.

The second tool is a coset test for a partner $z$ outside $\{t_1, t_2\}$. Let $z$ have a complement $w$ in $N_2$ such that the pair $(z, w)$ is independent. If $w$ is not a partner and $z$ is, then the frame supremum over $h(k(x, z))$ is $s_g$, it is attained, and $s_g - \operatorname{dist}(w, h(K_0)) \in \Gamma$ (Proposition 9.43.7). With $w = t_k$ this gives conditions on numbers. In (D-aa) a partner with the independent complement $t_k$ needs $(p - 1)\lambda_k \in \Gamma$ (Corollary 9.43.9). In (D-33) at $0$ no partner has an independent complement $t_1$ or $t_2$ (Proposition 9.43.14).

We also show that a generator of $N_2$ is never a $p$-th power (Lemma 9.43.13), and that the coset conditions of Section 9.42 inside (Bal) hold for every candidate with an independent standard complement (Proposition 9.43.18). The last part compares the widened question with the hypothesis that the descent of Section 9.26 really uses (Remark 9.43.19).

The section has seven parts. Part A proves the split by $s_g$. Part B proves the coset test. Part C applies it to (D-aa). Part D treats generators that are $p$-th powers. Part E applies the test to (D-33) at $0$. Part F treats the coset conditions inside (Bal). Part G is the remark on Target statement 9.28.34.

The section does not decide (D-aa) or (D-33) at $0$. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.40 and 9.42. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. Frames, distances, weights, frame suprema and maximizers are as in Definition 9.32.1. The numbers $\vartheta$, $\delta$, $\chi$, $\xi$, the cases of Theorem 9.35.4, the attained obstruction and the condition (Sm) are those of Section 9.35. For a defect step $\wp(\theta) = g$ over $N_2$, $s_g$ is the supremum of the values of $[g]_{N_2}$. By Lemma 9.28.1, part 3, $s_g \le 0$, it is not attained, and each element of the class has a value in $p\Gamma$ below $s_g$.

The standing hypotheses (Ind) and (SHI) are those of Section 9.40. Under (Ind) the standard frames are $\mathcal{F}_1 = (B_2, N_2, t_1)$ with $\lambda_1$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$ with $\lambda_2$, and $\lambda_k = \operatorname{dist}(t_k, h(K_0))$ (the Setting of Section 9.40). The configurations (D-aa) and (D-33) carry the hypotheses of Propositions 9.40.12 and 9.40.13: (SHI), a defect step over $N_2$ whose class meets $V_1$ and $V_2$, and an element of the nine term family in the class in (D-aa) or in (D-33). A representative *of degree $p$ form* in a frame $(B, N_2, W)$ is an element $a_0 + a_1W + uW^p$ of the class with $a_0, a_1, u \in B$.

We use the fact of Lemma 9.38.1, part 1: if $L/B$ is immediate and $e \in L \setminus B$, then $\operatorname{dist}(e, B) > \nu(e)$. In a frame $(B, L, W)$ this gives $\lambda > \nu(W)$.

The fields $E_z$. For $z \in N_2$ we put $E_z = h(k(x, z))$, inside $N_2$. So $E_{t_1} = N_1$ and $E_{t_2} = B_2$. If $N_2/K_0$ is immediate, then $E_z$ is henselian, contains $h(K_0)$, and has the value group $\Gamma$ and the residue field $k$. So $(E_z, N_2, W)$ is a frame as soon as $W$ is a t-coordinate of $N_2$ over $E_z$.

Partners and complements. Let $\wp(\theta) = g$ be a defect step over $N_2$. An element $z \in N_2$ is a *partner* if there is $\theta'$ with $\theta' - \theta \in N_2$ and $N_2(\theta) = h(k(x, \theta', z))$. This is the meaning of Theorem 9.28.27, (b), as in Section 9.42. For $z \in \{t_1, t_2\}$ it is (Alt3) with the partner $z$ (Definition 9.32.1, part 4). This is not the partner of a generator in Definition 9.28.26, part 1. For that notion we use another word. A *complement* of $z$ is an element $w \in N_2$ with $N_2 = h(k(x, z, w))$. In the words of Definition 9.28.26, part 1, $w$ is a partner of the generator $z$. The complement is *independent* if the pair $(z, w)$ is independent over $h(K_0)$ (Definition 9.28.38). By Lemma 9.28.39 this does not depend on the order of the pair. For a complement $w$ we put $d_w = \operatorname{dist}(w, h(K_0))$. So $d_{t_1} = \lambda_1$ and $d_{t_2} = \lambda_2$ under (Ind).

If $(z, w)$ is independent over $h(K_0)$ and $N_2/K_0$ is immediate, then $(E_z, N_2, w)$ and $(E_w, N_2, z)$ are frames. Indeed $w$ is a t-element over $h(h(K_0)(z)) = E_z$, and $N_2 = h(E_z(w))$. Lemma 9.28.39, part 2, gives the same for $z$ over $E_w$. Also $z$ is a t-element over $h(K_0)$, so $\operatorname{dist}(z, h(K_0)) < \infty$ (Definition 9.26.2).

The gap lemma for a pair. Theorem 9.40.3 holds for every pair $(z, w)$ that is independent over $h(K_0)$ and generates $N_2$, with $E_z$ and $E_w$ in the place of $N_1$ and $B_2$, when $N_2/K_0$ is immediate. Its proof uses only the independence of the pair, the immediacy of $N_2/K_0$, a defect step over $N_2$, and the generation of $N_2$ by the pair (Theorem 9.40.3, What the proof uses, and the proof of Proposition 9.42.24). The normalization in its Step 3 needs $\operatorname{dist}(z, h(K_0)) < \infty$, which holds. We use only one output: if $s_g < D_{E_z}(g)$, then $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_w$.

The field $k(x)^{\mathrm{alg}}$ is the algebraic closure of $k(x)$ in $\tilde\Omega$. The set $\mathrm{Gen}(N_2)$ is that of Definition 9.28.26, part 1.

### Part A. The case $(\beta)$ in every frame over a standard base

We first extend Lemma 9.32.2, part 4, from $z \in \{t_1, t_2\}$ to every $z$ with a frame over $E_z$.

**Lemma 9.43.1 (a partner and a t-coordinate over $E_z$).** Assume that $N_2/K_0$ is immediate, and let $\wp(\theta) = g$ be a defect step over $N_2$. Let $z \in N_2$, and assume that $(E_z, N_2, W)$ is a frame for some $W$. Then $z$ is a partner if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_z$.

Status: a result of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The proof of Lemma 9.32.2, part 4, uses $z$ only through Lemma 9.32.2, part 3, in the frame over $h(k(x, z))$. Here that frame is $(E_z, N_2, W)$, and $E_z = h(k(x, z))$ by definition. So part 3 applies, and the proof works word for word. We give it.

Let $z$ be a partner: $N_2(\theta) = h(k(x, \theta', z))$ with $\theta' - \theta \in N_2$. Put $V = \wp(\theta')$. Then $V - g = \wp(\theta' - \theta)$, so $V \in [g]_{N_2}$. The field $M' = h(k(x, z, V))$ lies in $N_2$. The field $M'(\theta')$ is a finite extension of a henselian field, so it is henselian. It contains $x$, $z$ and $\theta'$, so it contains $N_2(\theta)$. Hence $[N_2(\theta) : M'] \le p$. Since $[N_2(\theta) : N_2] = p$, we get $M' = N_2$. By Lemma 9.32.2, part 3, in the frame $(E_z, N_2, W)$, $V$ is a t-coordinate of $N_2$ over $E_z$.

Conversely, let $V \in [g]_{N_2}$ be a t-coordinate of $N_2$ over $E_z$, and write $g - V = \wp(c)$ with $c \in N_2$. Put $\theta' = \theta - c$. Then $\wp(\theta') = V$, and $N_2 = h(k(x, z, V))$ by Lemma 9.32.2, part 3. The field $h(k(x, z, \theta'))$ contains $V$, so it contains $N_2$ and $\theta'$. Hence it contains $N_2(\theta') = N_2(\theta)$. The reverse inclusion is clear. $\square$

The frame hypothesis is used. Without a frame over $E_z$, Lemma 9.32.2, part 3, is not available, and the element $\wp(\theta')$ of a partner $z$ need not be a t-element over $E_z$.

Lemma 9.40.5 gives a number that does not depend on the coordinate of a frame.

**Definition 9.43.2 (the distance coset).** Let $(E, N_2, W)$ be a frame. The *distance coset* of $E$ is
$$\mathcal{C}(E) = \operatorname{dist}(W, E) + \Gamma \in \mathbb{R}/\Gamma.$$

Status: a definition of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

By Lemma 9.40.5, $\operatorname{dist}(W', E) - \operatorname{dist}(W, E) \in \Gamma$ for any two t-coordinates $W, W'$ of $N_2$ over $E$. So $\mathcal{C}(E)$ depends only on $E$. Under (Ind), $\mathcal{C}(B_2) = \lambda_1 + \Gamma$ and $\mathcal{C}(N_1) = \lambda_2 + \Gamma$. Proposition 9.42.1 says: if $[g]_{N_2}$ contains a t-coordinate over $E$ and $D_E(g) < \infty$, then $D_E(g) \in \mathcal{C}(E)$.

The cases $(\alpha)$ and $(\beta)$ were defined in Definition 9.38.4, part 1, for the standard frames. The proof of Proposition 9.40.12, part 4, and Section 9.42 already used them for other coordinates over $B_2$. We now define them in any frame.

**Definition 9.43.3 (the cases $(\alpha)$ and $(\beta)$ in any frame).** Assume that $N_2/K_0$ is immediate. Let $(B, N_2, W)$ be a frame, and let $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$ be in case (iii) of Theorem 9.35.4 or have an attained obstruction. Normalize it as in Proposition 9.38.3, and put $R = a_1W + uW^p$ and $r = \nu(R)$. The representative is in case $(\alpha)$ if $[a_0]_B$ is a defect class with a supremum at most $r$. It is in case $(\beta)$ if $[a_0]_B$ is ramified with the largest value exactly $r$.

Status: a definition of this project from the research notes p12, checked by the referee report on them. We use the repair of the report: the note used the cases in any frame without a definition, and the report gives this definition with the reasons below.

This statement is not in Lean.

For the standard frames under (SHI) this is Definition 9.38.4, part 1. Two facts of Section 9.38 hold in any frame, with the same proofs.

- The normalization of Proposition 9.38.3 and its part 1: $r \in \Gamma \setminus p\Gamma$ and $r < \chi \le 0$. The proof uses only Lemma 9.38.1, part 2, which needs no henselian hypothesis, Lemma 9.38.1, part 1, for the immediate extension $N_2/B$, and $\nu(W) \in \Gamma$.
- Proposition 9.38.2: for $a \in B$, the classes $[a]_B$ and $[a]_{N_2}$ have the same set of values. The proof uses only Lemma 9.32.18 in the frame $(B, N_2, W)$, the fact (W3), and Lemma 9.28.1 over the henselian fields $B$ and $N_2$, which have the value group $\Gamma$ and the residue field $k$.

**Proposition 9.43.4 (the split is decided by $s_g$ against $r$).** Assume that $N_2/K_0$ is immediate, and let $\wp(\theta) = g$ be a defect step over $N_2$ with the class supremum $s_g$. Let $(B, N_2, W)$ be a frame. Let $g = a_0 + R$ with $a_0 \in B$ and $R \in N_2$, where $r = \nu(R) < 0$ and $r \notin p\Gamma$.

1. The set of values of $[a_0]_{N_2}$ is $\{\min(\nu(e), r) : e \in [g]_{N_2}\}$.
2. If $s_g > r$, then $[a_0]_{N_2}$ is ramified with the largest value $r$. If $s_g \le r$, then $[a_0]_{N_2}$ is a defect class with the same values as $[g]_{N_2}$ and the supremum $s_g$.
3. The same holds for $[a_0]_B$. So a representative as in Definition 9.43.3 is in case $(\beta)$ if and only if $s_g > r$, and in case $(\alpha)$ if and only if $s_g \le r$.
4. For a representative as in Definition 9.43.3, $r < \chi \le D_B(g)$. So case $(\alpha)$ gives $s_g \le r < D_B(g)$. In particular, if $D_B(g) = s_g$, the representative is in case $(\beta)$.

Status: a result of this project from the research notes p12, checked by the referee report on them. We use the repair of the report: part 3 rests on Definition 9.43.3 and on the two facts after it.

This statement is not in Lean.

*Proof.* (1) The map $c \mapsto (g - \wp(c)) - R = a_0 - \wp(c)$ is a bijection from $[g]_{N_2}$ onto $[a_0]_{N_2}$. By Lemma 9.28.2, $[g]_{N_2}$ is a defect class. So each of its elements $e$ has $\nu(e) < s_g \le 0$ and $\nu(e) \in p\Gamma$ (Lemma 9.28.1, part 3). Since $r \notin p\Gamma$, $\nu(e) \ne r$, and $\nu(e - R) = \min(\nu(e), r)$.

(2) Let $s_g > r$. Since $s_g$ is a supremum, some $e$ has $\nu(e) > r$. So the value $r$ occurs, and by part 1 every value is at most $r$. The class does not contain $0$, since $\infty$ does not occur. Its supremum $r$ is attained, negative, and not in $p\Gamma$. By Lemma 9.28.1, part 3, over $N_2$, the class is ramified with the largest value $r$.

Let $s_g \le r$. Then $\nu(e) < s_g \le r$ for every $e$, so $\min(\nu(e), r) = \nu(e)$, and the two sets of values are equal. Their supremum $s_g$ is not attained, and $\infty$ does not occur. By Lemma 9.28.1, part 3, the class is a defect class.

(3) By the second fact after Definition 9.43.3, $[a_0]_B$ and $[a_0]_{N_2}$ have the same values, so they are of the same kind, with the same supremum or largest value. After the normalization, $R = a_1W + uW^p$ has $\nu(R) = r$ with $r \in \Gamma \setminus p\Gamma$ and $r < 0$, by the first fact. So parts 1 and 2 apply. If $s_g > r$, $[a_0]_B$ is ramified with the largest value $r$, which is $(\beta)$. If $s_g \le r$, it is a defect class with the supremum $s_g \le r$, which is $(\alpha)$. The two cases exclude each other.

(4) The first fact gives $r < \chi$. For an attained obstruction, $\xi \ge \chi$ and Theorem 9.35.3, part 2, gives $D_B(g) = \chi$ (Theorem 9.40.8, part 1, is the same in every degree). In case (iii), $\chi = 0$ and $D_B(g) \ge 0$ by Theorem 9.35.4, case (iii). In both cases $\chi \le D_B(g)$. If $(\alpha)$ holds, part 3 gives $s_g \le r < \chi \le D_B(g)$. $\square$

The case $s_g = r$ belongs to $(\alpha)$, as the statement says. We do not exclude it in general. Parts 1 and 2 also show that $[a_0]_{N_2}$ never has an element of value greater than $r$. So (Sm) fails for every such representative of a defect step, in any frame. This is Lemma 9.35.5, part 3, and Lemma 9.35.6 in another form.

**Corollary 9.43.5 (case $(\beta)$ in (D-aa) and in (D-33)).**

1. In (D-aa), let $W$ be a t-coordinate of $N_2$ over $B_2$ or over $N_1$, and let $g'$ be a representative of degree $p$ form in the frame of $W$. Then $g'$ is in case $(\beta)$. This covers every $W_v = t_1 - v$ with $v \in B_2$, and every $t_2 - c$ with $c \in N_1$.
2. In (D-33) with $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$, the same holds.
3. In every step in (D-33), both standard frames are in case $(\beta)$.
4. So Proposition 9.38.5, and its reading for other coordinates in Proposition 9.42.9 and Corollary 9.42.11, gives no partner in these configurations: case $(\alpha)$ does not occur there.

Status: a result of this project from the research notes p12, checked by the referee report on them. We use the repair of the report on the definition of the cases in any frame (Definition 9.43.3). Part 3 is a remark of the report.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.42.8, $g'$ is an attained obstruction with $\chi(g') = s_g$. By Proposition 9.43.4, part 4, $r < \chi(g') = s_g$, and part 3 gives $(\beta)$. For $v \in B_2$, Lemma 9.42.10, parts 1 and 2, shows that $W_v$ is a t-coordinate of $N_2$ over $B_2$, and that the representative $a_0 + a_1t_1 + ut_1^p$ of $\mathcal{F}_1$ becomes $a_0(v) + a_1W_v + uW_v^p$, which is of degree $p$ form. For $c \in N_1$, Lemma 9.26.7, part 2, shows that $t_2 - c$ is a t-element over $N_1$, and $h(N_1(t_2 - c)) = N_2$. The representative of $\mathcal{F}_2$ becomes $(a_0 + a_1c + uc^p) + a_1(t_2 - c) + u(t_2 - c)^p$, since $(t_2 - c + c)^p = (t_2 - c)^p + c^p$.

(2) By Proposition 9.42.7, part 4, $g'$ is in case (iii), so $\chi(g') = 0$. By Proposition 9.43.4, part 4, $r < 0 = s_g$, and part 3 gives $(\beta)$.

(3) By Definition 9.40.10, both standard frames are in case (iii). By Proposition 9.40.13, part 1, $s_g = 0$. By Proposition 9.38.3, part 1, $r_k < 0 = s_g$ in $\mathcal{F}_k$, and Proposition 9.43.4, part 3, gives $(\beta)$.

(4) Proposition 9.38.5 needs case $(\alpha)$, and so do Proposition 9.42.9 and Corollary 9.42.11 for a partner. $\square$

For the coordinates $W_v$ there is a direct check. After the normalization in $\mathcal{F}_1$, $\nu(u) = p\delta_1$, and Lemma 9.42.10, part 2, gives $r(v) = p(\delta_1 + \nu(t_1 - v))$. Since $t_1 - v \in N_2 \setminus B_2$, Lemma 9.38.1, part 1, gives $\nu(t_1 - v) < \operatorname{dist}(t_1 - v, B_2) = \lambda_1$. So
$$r(v) < p(\delta_1 + \lambda_1) = \chi_1 = s_g$$
in (D-aa), by Proposition 9.40.12, part 2. This is the inequality of Proposition 9.43.4.

Part 1 extends Proposition 9.40.12, part 4, from the translates $t_k - m$ with $m \in h(K_0)$ to every t-coordinate over $B_2$ or $N_1$. Part 2 answers the question of Section 9.42 whether case $(\alpha)$ can be reached by a choice of $v$: it cannot.

**Remark 9.43.6 (what case $(\alpha)$ can give over a standard base).** Assume (Ind), and let $B \in \{B_2, N_1\}$. Let a representative as in Definition 9.43.3 in a frame $(B, N_2, W)$ be in case $(\alpha)$. By Proposition 9.43.4, part 4, $s_g < D_B(g)$. Then Theorem 9.40.3 gives a standard partner directly, with no complement: part 3 of that theorem for $B = B_2$, and part 2 for $B = N_1$. For $B = B_2$ the partner is $t_1$, not $W$. So Proposition 9.38.5 adds nothing to the widened question beyond the gap lemma. In (Bal), $D_B(g) = s_g$ for both standard bases. So in (Bal) every frame over $B_2$ or $N_1$ whose representative of degree $p$ form is in case (iii) or has an attained obstruction is in case $(\beta)$, by Proposition 9.43.4, part 4. The two conditions are needed: the cases $(\alpha)$ and $(\beta)$ are defined only for such representatives, and (Bal) says nothing about the frame suprema over other bases.

Status: a remark of this project from the research notes p12, checked by the referee report on them. We use the repair of the report: the remark is stated for the bases $B_2$ and $N_1$ and for representatives in case (iii) or with an attained obstruction.

This statement is not in Lean.

### Part B. The coset test for a partner with an independent complement

The coset test of Proposition 9.42.1 applies to a frame over $E_z$ for any $z$ with an independent complement. With the gap lemma for the pair it gives the following.

**Proposition 9.43.7 (the coset test for a partner outside $\{t_1, t_2\}$).** Assume that $N_2/K_0$ is immediate, and let $\wp(\theta) = g$ be a defect step over $N_2$ with the class supremum $s_g$. Let $z, w \in N_2$ with $N_2 = h(k(x, z, w))$ and $(z, w)$ independent over $h(K_0)$.

1. If $s_g < D_{E_z}(g)$, then $w$ is a partner.
2. If $w$ is not a partner, then $D_{E_z}(g) = s_g$.
3. Suppose that $w$ is not a partner and that $z$ is a partner. Then $D_{E_z}(g) = s_g \le 0$, it is attained by a t-coordinate of $N_2$ over $E_z$ in the class, and $s_g - d_w \in \Gamma$.

Status: a result of this project from the research notes p12, checked by the referee report on them. We use the repair of the report: part 3 names the hypothesis that $w$ is not a partner, and its proof cites the condition (H) of Definition 9.28.38.

This statement is not in Lean.

*Proof.* By the Setting, $(E_z, N_2, w)$ and $(E_w, N_2, z)$ are frames.

(1) By the gap lemma for the pair $(z, w)$ (the Setting), $s_g < D_{E_z}(g)$ gives a t-coordinate of $N_2$ over $E_w$ in $[g]_{N_2}$. By Lemma 9.43.1 in the frame $(E_w, N_2, z)$, $w$ is a partner.

(2) By part 1, $D_{E_z}(g) \le s_g$. For each $e \in [g]_{N_2}$, $\nu(e) = \nu(e - 0) \le \operatorname{dist}(e, E_z)$, since $0 \in E_z$. So $s_g \le D_{E_z}(g)$, as in Theorem 9.40.3, part 1.

(3) By Lemma 9.43.1 in the frame $(E_z, N_2, w)$, the class contains a t-coordinate $V$ of $N_2$ over $E_z$. By part 2, $D_{E_z}(g) = s_g$, which is finite. Proposition 9.42.1 in the frame $(E_z, N_2, w)$ gives $D_{E_z}(g) = \operatorname{dist}(V, E_z) \le 0$, attained by $V$, and $s_g - \operatorname{dist}(w, E_z) \in \Gamma$. By the condition (H) of Definition 9.28.38 for the pair $(z, w)$, $\operatorname{dist}(w, E_z) = \operatorname{dist}(w, h(K_0)) = d_w$. $\square$

Part 3 says $\mathcal{C}(E_z) = d_w + \Gamma = s_g + \Gamma$. The test is necessary, not sufficient. For $z = t_1$ and $w = t_2$ it is Corollary 9.42.2, part 2.

Without an independent complement we have a weaker statement.

**Proposition 9.43.8 (a partner with a frame).** Assume that $N_2/K_0$ is immediate, and let $\wp(\theta) = g$ be a defect step over $N_2$. Let $z \in N_2$ be a partner, and assume that $(E_z, N_2, W)$ is a frame for some $W$. Then one of the following holds:

- $[g]_{N_2}$ meets $E_z$, and $D_{E_z}(g) = \infty$;
- $D_{E_z}(g)$ is finite, it lies in $[s_g, 0]$ and in $\mathcal{C}(E_z)$, and it is attained by a t-coordinate of $N_2$ over $E_z$ in the class.

Status: a result of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 9.43.1 the class contains a t-coordinate $V$ of $N_2$ over $E_z$. If $D_{E_z}(g) = \infty$, the class meets $E_z$ by Proposition 9.32.3, part 2. Otherwise Proposition 9.42.1 gives $D_{E_z}(g) = \operatorname{dist}(V, E_z) \le 0$, attained by $V$, and $D_{E_z}(g) - \operatorname{dist}(W, E_z) \in \Gamma$, that is, $D_{E_z}(g) \in \mathcal{C}(E_z)$. Also $D_{E_z}(g) \ge s_g$, as in the proof of Proposition 9.43.7, part 2. $\square$

### Part C. Candidates in (D-aa)

In (D-aa), Proposition 9.40.12, parts 2 and 3, gives $s_g = \chi_k = p\delta_k + p\lambda_k$ with $p\delta_k \in \Gamma \setminus p\Gamma$, for $k = 1, 2$. So
$$s_g - \lambda_k = p\delta_k + (p - 1)\lambda_k,$$
and $s_g - \lambda_k \in \Gamma$ if and only if $(p - 1)\lambda_k \in \Gamma$. Both standard partners fail (Proposition 9.40.12, part 1).

**Corollary 9.43.9 (candidates in (D-aa)).** Assume (D-aa).

1. Let $z \in N_2$ have the independent complement $t_2$. If $z$ is a partner, then $(p - 1)\lambda_2 \in \Gamma$. Also $D_{E_z}(g) = s_g$, attained by a t-coordinate of $N_2$ over $E_z$ in the class.
2. Let $z \in N_2$ have the independent complement $t_1$. If $z$ is a partner, then $(p - 1)\lambda_1 \in \Gamma$.
3. Let $v \in B_2$ and $W_v = t_1 - v$.
   - If $\operatorname{dist}(v, h(K_0)) > \lambda_1$, then $t_2$ is an independent complement of $W_v$, and part 1 applies to $z = W_v$.
   - If $d = \operatorname{dist}(v, h(K_0)) < \lambda_1$, then $\operatorname{dist}(W_v, h(K_0)) = d < \lambda_1 = \operatorname{dist}(W_v, B_2)$. So (H) fails, and neither $(t_2, W_v)$ nor $(W_v, t_2)$ is independent over $h(K_0)$.
4. $\lambda_1 \in \mathbb{Q}\Gamma$ if and only if $\lambda_2 \in \mathbb{Q}\Gamma$. If $\lambda_1 \notin \mathbb{Q}\Gamma$, then $(p - 1)\lambda_k \notin \Gamma$ for $k = 1, 2$, and no partner has $t_1$ or $t_2$ as an independent complement.

Here $\mathbb{Q}\Gamma$ is the set of the rational multiples of elements of $\Gamma$ in $\mathbb{R}$.

Status: a result of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The complement $t_2$ is not a partner, and $d_{t_2} = \lambda_2$. Proposition 9.43.7, part 3, with $w = t_2$ gives $s_g - \lambda_2 \in \Gamma$ and the rest of the claim. The display above gives $(p - 1)\lambda_2 \in \Gamma$.

(2) The same with $w = t_1$ and $d_{t_1} = \lambda_1$. The pair $(z, t_1)$ is independent by Lemma 9.28.39.

(3) First bullet. By Lemma 9.42.10, parts 1 and 3, $W_v$ is a t-coordinate of $N_2$ over $B_2$ and $(t_2, W_v)$ is independent. Since $N_2 = h(B_2(W_v)) = h(k(x, t_2, W_v))$, $t_2$ is an independent complement of $W_v$.

Second bullet. Since $\operatorname{dist}(t_1, h(K_0)) = \lambda_1 > d$, we can choose $a'' \in h(K_0)$ with $\nu(t_1 - a'') > d$. We choose it once. For each $a \in h(K_0)$,
$$W_v - a = (t_1 - a'') - \big(v - (a'' - a)\big),$$
and $\nu(v - (a'' - a)) \le d < \nu(t_1 - a'')$. By the strict triangle inequality, $\nu(W_v - a) = \nu(v - (a'' - a))$. As $a$ runs over $h(K_0)$, so does $a'' - a$. So $\operatorname{dist}(W_v, h(K_0)) = \operatorname{dist}(v, h(K_0)) = d$. Since $v \in B_2$, $\operatorname{dist}(W_v, B_2) = \operatorname{dist}(t_1, B_2) = \lambda_1$. So (H) fails for $(t_2, W_v)$. If $(W_v, t_2)$ were independent, Lemma 9.28.39 would make $(t_2, W_v)$ independent.

(4) By Proposition 9.40.12, part 3, $p(\lambda_1 - \lambda_2) \in \Gamma$, so $\lambda_1 - \lambda_2 \in \mathbb{Q}\Gamma$. If $\lambda_1 \notin \mathbb{Q}\Gamma$, then $\lambda_2 \notin \mathbb{Q}\Gamma$, and no nonzero integer multiple of $\lambda_k$ lies in $\Gamma$. Parts 1 and 2 give the last claim. $\square$

The case $\operatorname{dist}(v, h(K_0)) = \lambda_1$ is not decided. Proposition 9.54.5 decides it: then $t_2$ is an independent complement of $W_v$.

**Remark 9.43.10 (which candidates remain in (D-aa)).** In (D-aa), the candidates that no tool of this section reaches are the $z$ with no independent complement among $t_1$ and $t_2$. If $(p - 1)\lambda_2 \in \Gamma$, the candidates with the independent complement $t_2$ also remain, for example the $W_v$ with $\operatorname{dist}(v, h(K_0)) > \lambda_1$. If $(p - 1)\lambda_1 \in \Gamma$, the candidates with the independent complement $t_1$ remain. Examples are the linear twists $W = t_1 - ct_2 - d$, with $c, d \in h(K_0)$, $c \ne 0$ and $\nu(c) + \lambda_2 < \lambda_1$, which Corollary 9.43.9, part 2, covers. The $W_v$ with $\operatorname{dist}(v, h(K_0)) < \lambda_1$ are dependent with $t_2$ (Corollary 9.43.9, part 3), and no tool reaches them unless $t_1$ is an independent complement, as for the twists. The case $\operatorname{dist}(v, h(K_0)) = \lambda_1$ is not decided. Proposition 9.54.5 decides this case, and Proposition 9.54.6 shows that every $W_v$ with $h(N_1(v)) = N_2$ has an independent standard complement.

We check the facts on the twists. Put $v = ct_2 + d \in B_2$, so $W = W_v$. The map $b \mapsto cb + d$ is a bijection of $N_1$ and of $h(K_0)$. So $\operatorname{dist}(v, h(K_0)) = \nu(c) + \lambda_2$ and $\operatorname{dist}(W, N_1) = \operatorname{dist}(ct_2, N_1) = \nu(c) + \lambda_2$. Since $\nu(c) + \lambda_2 < \lambda_1$, the second bullet of Corollary 9.43.9, part 3, gives $\operatorname{dist}(W, h(K_0)) = \nu(c) + \lambda_2 = \operatorname{dist}(W, N_1)$. So (H) holds for $(t_1, W)$. The element $W$ is a t-element over $N_1$ by Lemma 9.32.2, part 1, in $\mathcal{F}_2$, and $N_2 = h(k(x, t_1, W))$, since $t_2 = (t_1 - d - W)/c$. The element $t_1$ is a t-element over $h(K_0)$ by Lemma 9.28.39, part 2. So $(t_1, W)$ is independent, and $t_1$ is an independent complement of $W$.

More generally, let $z \in N_2$ with $N_2 = h(k(x, t_1, z))$. By Lemma 9.32.2, part 3, in $\mathcal{F}_2$, such a $z$ is a t-coordinate of $N_2$ over $N_1$, and the pair $(t_1, z)$ is independent if and only if (H) holds: $\operatorname{dist}(z, h(K_0)) = \operatorname{dist}(z, N_1)$. When it holds, Corollary 9.43.9, part 2, applies.

The test is necessary, not sufficient. The element $z = t_1$ has the independent complement $t_2$. Part 1 of the corollary passes for it when $(p - 1)\lambda_2 \in \Gamma$, and still $t_1$ is not a partner (Proposition 9.40.12, part 1).

Status: a remark of this project from the research notes p12, checked by the referee report on them. We use the repair of the report: the note mixed the candidates with the complement $t_2$ and those with the complement $t_1$, and the report gives the list above, with the proof that $(t_1, W)$ is independent.

This statement is not in Lean.

The value conditions alone allow every combination. Here is an example on numbers only. No step in (D-aa) is known.

**Example 9.43.11 (value data for the test in (D-aa)).** Let $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $p = 2$. Take $p\delta_1 = 1$ and $p\delta_2 = \sqrt2$. Both lie in $\Gamma \setminus 2\Gamma$. Put $\lambda_k = s_g/2 - \delta_k$, so that $\chi_1 = \chi_2 = s_g$, as Proposition 9.40.12, part 2, requires. Then $2(\lambda_1 - \lambda_2) = \sqrt2 - 1 \in \Gamma$.

1. Let $s_g = -10$. Then $\lambda_1 = -11/2$ and $\lambda_2 = -5 - \sqrt2/2$. Neither lies in $\Gamma$, so $(p - 1)\lambda_k = \lambda_k \notin \Gamma$, and Corollary 9.43.9 excludes every partner with an independent complement $t_1$ or $t_2$.
2. Let $s_g = -9$. Then $\lambda_1 = -5 \in \Gamma$ and $\lambda_2 = -9/2 - \sqrt2/2 \notin \Gamma$. Only the candidates with the independent complement $t_1$ pass the test.
3. Let $s_g = -\pi$. Then $\lambda_1 = -\pi/2 - 1/2 \notin \mathbb{Q}\Gamma$, and Corollary 9.43.9, part 4, applies.

Status: an example written for this section. It checks only the arithmetic of the values in Corollary 9.43.9. It does not give a step in (D-aa).

This statement is not in Lean.

What is left in (D-aa) is a question.

**Question 9.43.12 ((Q-aa)).** Is there a step in (D-aa) with a partner $z \in N_2$, that is, with $\theta'$ and $z$ such that $\theta' - \theta \in N_2$ and $N_2(\theta) = h(k(x, \theta', z))$? By Corollary 9.43.9, such a $z$ cannot have $t_k$ as an independent complement unless $(p - 1)\lambda_k \in \Gamma$. Does a step in (D-aa) exist at all?

Status: an open question of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

### Part D. Generators that are $p$-th powers

The set $\mathrm{Gen}(N_2)$ is not all of $N_2$. Here is one reason.

**Lemma 9.43.13 (an inseparable element outside $E_w$).** Let $w \in N_2 \setminus k(x)^{\mathrm{alg}}$. Assume that some $a \in N_2 \setminus E_w$ is purely inseparable over $E_w$. Then $w \notin \mathrm{Gen}(N_2)$. In particular $\mathrm{Gen}(N_2)$ does not meet $N_2^p$.

Status: a result of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Suppose that $N_2 = h(k(x, w, z))$ for some $z \in N_2$. The field $N_2$ has the transcendence degree $2$ over $k(x)$, and $E_w$ is algebraic over $k(x, w)$. So $z$ is transcendental over $E_w$, and $N_2 = h(E_w(z))$. The element $a$ is algebraic over $E_w(z)$, and it is separable over $E_w(z)$, because a henselization is a separable algebraic extension. It is also purely inseparable over $E_w$, hence over $E_w(z)$. So $a \in E_w(z)$. The field $E_w$ is relatively algebraically closed in the purely transcendental extension $E_w(z)$, and $a$ is algebraic over $E_w$. So $a \in E_w$, a contradiction.

For the last claim, let $w = c^p$ with $c \in N_2$. If $c$ is algebraic over $k(x)$, so is $w$, and $w \notin \mathrm{Gen}(N_2)$ because $N_2 = h(k(x, w, z))$ needs the transcendence degree $2$. Let $c$ be transcendental over $k(x)$. Then $c \notin k(x, w) = k(x)(c^p)$, since $[k(x)(c) : k(x)(c^p)] = p$. The field $E_w$ is separable algebraic over $k(x, w)$, and $c$ is purely inseparable over $k(x, w)$. So $c \notin E_w$. Since $c^p = w \in E_w$, the element $a = c$ satisfies the hypothesis. $\square$

The lemma says nothing about (D-aa) by itself. It shows that the widened question is not empty in a trivial way.

### Part E. Candidates in (D-33) at the value $0$

Throughout this part we assume the hypotheses of Proposition 9.42.7: (D-33) with $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$. By Proposition 9.42.7, part 1, both standard partners fail. By Proposition 9.42.7, part 4, applied to $W = t_1$ over $B_2$ and to $W = t_2$ over $N_1$, $\lambda_k \in \frac1p\Gamma \setminus \Gamma$ for $k = 1, 2$. By Corollary 9.43.5, part 2, every frame over $B_2$ or $N_1$ with a representative of degree $p$ form is in case (iii) and in case $(\beta)$.

**Proposition 9.43.14 (no partner with an independent standard complement).** Let $z \in N_2$.

1. If $t_2$ is an independent complement of $z$, then $z$ is not a partner.
2. If $t_1$ is an independent complement of $z$, then $z$ is not a partner.
3. In particular, no $W_v = t_1 - v$ with $v \in B_2$ and $\operatorname{dist}(v, h(K_0)) > \lambda_1$ is a partner. No t-coordinate $z$ of $N_2$ over $N_1$ with $(t_1, z)$ independent over $h(K_0)$ is a partner. This includes the independent twists of Remark 9.43.10.

Status: a result of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1), (2) The complement $t_k$ is not a partner, and $d_{t_k} = \lambda_k$. If $z$ were a partner, Proposition 9.43.7, part 3, with $w = t_k$ would give $0 - \lambda_k \in \Gamma$. But $\lambda_k \notin \Gamma$.

(3) For $W_v$, Lemma 9.42.10, part 3, and the first bullet of Corollary 9.43.9, part 3, show that $t_2$ is an independent complement. That argument does not use (D-aa). A t-coordinate $z$ of $N_2$ over $N_1$ satisfies $N_2 = h(k(x, t_1, z))$ by Lemma 9.32.2, part 3, in $\mathcal{F}_2$. So $t_1$ is a complement, and it is independent by hypothesis. $\square$

Here the test is stronger than in (D-aa). It needs no condition on $p$ or on the values. Proposition 9.54.6 extends part 3 to $\operatorname{dist}(v, h(K_0)) \ge \lambda_1$ and to every $W_v$ with $h(N_1(v)) = N_2$.

**Proposition 9.43.15 (the shape of a partner in (D-33) at $0$).** Let $z \in N_2$ be a partner, and let $(E_z, N_2, w)$ be a frame.

1. Either $[g]_{N_2}$ meets $E_z$, or $D_{E_z}(g) = 0$, it is attained by a t-coordinate $V$ of $N_2$ over $E_z$ in the class with $\operatorname{dist}(V, E_z) = 0$, and $\mathcal{C}(E_z) = \Gamma$.
2. If $w$ is an independent complement of $z$ and $w$ is not a partner, then the class does not meet $E_z$, and $d_w \in \Gamma$.
3. $\mathcal{C}(B_2) \ne \Gamma$ and $\mathcal{C}(N_1) \ne \Gamma$. So $E_z$ is neither $B_2$ nor $N_1$.

Status: a result of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) We have $D_{E_z}(g) \ge s_g = 0$. By Proposition 9.32.3, part 2, $D_{E_z}(g) \in \{0, \infty\}$, and $\infty$ means that the class meets $E_z$. If $D_{E_z}(g) = 0$, Proposition 9.43.8 gives a t-coordinate $V$ in the class with $\operatorname{dist}(V, E_z) = 0$, and $0 \in \mathcal{C}(E_z)$. So $\mathcal{C}(E_z) = \Gamma$.

(2) By Proposition 9.43.7, part 2, $D_{E_z}(g) = s_g = 0$ is finite, so the class does not meet $E_z$ (Proposition 9.32.3, part 2). By Proposition 9.43.7, part 3, $0 - d_w \in \Gamma$.

(3) $\mathcal{C}(B_2) = \lambda_1 + \Gamma$ and $\mathcal{C}(N_1) = \lambda_2 + \Gamma$, and $\lambda_k \notin \Gamma$. If $E_z = B_2$, the class does not meet $B_2$, because $D_{B_2}(g) = 0$, and $\mathcal{C}(B_2) \ne \Gamma$. So neither alternative of part 1 holds. The case $E_z = N_1$ is the same. This is Proposition 9.42.7, part 1, again. $\square$

**Remark 9.43.16 (a class that meets $E_z$).** Assume Setting H. Let $z \in N_2$ with $\operatorname{dist}(z, K_0) < \infty$ and some complement $w$, and assume that $[g]_{N_2}$ meets $E_z$. Then (Alt1') of Definition 9.28.26, part 2, holds for the pair $(z, w)$, because $E_z$ is the field $N'_1$ of that pair, with $\lambda'_1 = \operatorname{dist}(z, K_0) < \infty$. Theorem 9.28.27, item 2, gives (a), so the step has a partner. So in (D-33) at $0$, and in (D-aa), the widened question holds as soon as the class meets the field $E_z$ of a generator $z$ of finite distance. By Proposition 9.43.7, part 2, and Proposition 9.32.3, part 2, this never happens for a $z$ with an independent complement that is not a partner.

Status: a remark of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

What is left in (D-33) at $0$ is a question.

**Question 9.43.17 ((Q-33)).** Under the hypotheses of this part, is there $z \in \mathrm{Gen}(N_2)$ with the following property: either $[g]_{N_2}$ meets $E_z$, or $(E_z, N_2, W)$ is a frame for some $W$, every t-coordinate of $N_2$ over $E_z$ has its distance in $\Gamma$, and the class contains one of the distance $0$? By Proposition 9.43.15, part 1, a partner $z$ with a frame over $E_z$ has this property. By Proposition 9.43.14, such a partner has neither $t_1$ nor $t_2$ as an independent complement. Does a step in (D-33) with $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$ exist at all?

Status: an open question of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

### Part F. The coset conditions inside the balanced case

Section 9.42 found coset conditions for the standard partner $z$ with $B_z = B$ inside (Bal): Proposition 9.42.19, part 2, and Remark 9.42.20. They extend to every candidate with an independent standard complement. Throughout this part we assume (Ind), a balanced defect step $\wp(\theta) = g$ over $N_2$, and that both standard partners fail. This is the case that matters (Theorem 9.40.3, part 6, and Proposition 9.40.16). We write $\mathcal{F}_k$ for the standard frame with the coordinate $t_k$, and $B$ for its base.

**Proposition 9.43.18 (the coset conditions for a candidate with an independent complement).** Let $z \in N_2$ have the independent complement $t_k$, and let $z$ be a partner. Then $s_g - \lambda_k \in \Gamma$. Hence:

1. if a polynomial representative $F_b$ in $\mathcal{F}_k$ is in (Dom) and is a polynomial maximizer with $\mu_{F_b} = w_{p^s}(F_b)$ for an index $p^s$ with $s \ge 2$, then $(p^s - 1)\lambda_k \in \Gamma$;
2. if $\mathcal{F}_k$ has a polynomial representative in the region (A4) of Theorem 9.38.18 with $\delta$ attained and $\chi < 0$, then $(p - 1)\lambda_k \in \Gamma$;
3. if $\mathcal{F}_k$ has a polynomial representative on the boundary $\rho = \chi$ of the region (b) of Theorem 9.36.13 with $s_g = D_B(g) = \chi$, then $p\delta + (p - 1)\lambda_k \in \Gamma$;
4. if $\mathcal{F}_k$ has a polynomial representative in the region (b) of Theorem 9.36.13 under $(A_L)$, then $p\delta + (p - 1)\lambda_k \in \Gamma$.

Status: a result of this project from the research notes p12, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The complement $t_k$ is not a partner, and $d_{t_k} = \lambda_k$. Proposition 9.43.7, part 3, with $w = t_k$ gives $s_g - \lambda_k \in \Gamma$. By (Bal), $s_g = D_B(g)$.

(1) Here $s_g = D_B(g) = \mu_{F_b} = w_{p^s}(F_b) = \beta_{p^s}(F_b) + p^s\lambda_k$. The number $\beta_{p^s}(F_b)$ is the value of a nonzero element of $N_2$, so it lies in $\Gamma$. So $s_g - \lambda_k = \beta_{p^s}(F_b) + (p^s - 1)\lambda_k$, and $(p^s - 1)\lambda_k \in \Gamma$.

(2) Theorem 9.40.8, part 1, gives $D_B(g) = \chi$, so $s_g = \chi = p\delta + p\lambda_k$ (as in Proposition 9.40.17). The distance $\delta$ is attained, and $\vartheta^p = F^{[p]}(t_k) \in N_2$, so Lemma 9.40.1, part 1, gives $p\delta \in \Gamma$. So $s_g - \lambda_k = p\delta + (p - 1)\lambda_k$, and $(p - 1)\lambda_k \in \Gamma$.

(3) Here $s_g = \chi = p\delta + p\lambda_k$, so $s_g - \lambda_k = p\delta + (p - 1)\lambda_k \in \Gamma$.

(4) By Theorem 9.36.9, $D_B(g) = \chi$, and (Bal) gives $s_g = \chi$. Part 3 gives the rest. $\square$

The standard partner $t_j$, $j \ne k$, is the case $z = t_j$: its independent complement is $t_k$. So parts 1 and 3 are the conditions of Proposition 9.42.19, part 2, and Remark 9.42.20, now for every candidate with an independent complement $t_k$, in the same coset. This is a strengthening, not a new obstruction. When $\delta$ is not attained, $p\delta$ need not lie in $\Gamma$, and the condition of parts 3 and 4 is not a condition on $\lambda_k$ alone.

Peeling. By Proposition 9.43.7, part 3, and Proposition 9.32.3, part 1, a partner $z$ with an independent complement $w$ that is not a partner needs $D_{E_z}(g) = s_g$ attained by a polynomial representative in the frame $(E_z, N_2, w)$. So the question of termination of peeling is not special to the standard frames: every candidate frame must reach a polynomial maximizer at the value $s_g$. Nothing is proved here on termination itself. Proposition 9.43.4 does not extend above degree $p$. Its proof uses the form $g = a_0 + R$ with one term $R$ of a value outside $p\Gamma$, and peeling at an index $p^s$ with $s \ge 2$ does not give this form.

### Part G. The widened question and Target statement 9.28.34

The widened question asks for a partner at each step of the chain of Proposition 9.6.7. The descent of Section 9.26 needs less at the last step. This part says exactly how much less, and why that is not an easier target.

**Remark 9.43.19 (the lifted descent hypothesis).** Let $L$ be as in Definition 9.1.5, let $L_s$ be as in Lemma 9.6.6, and let $L_0 \subseteq \dots \subseteq L_n = L_s(y)$ be the chain of Proposition 9.6.7 with $n \ge 1$. The *lifted descent hypothesis* is:

- (LD) there are $s_1, s_2 \in L_s(y)$ with $L_s(y) = h(k(y, s_1, s_2))$ such that:
  - (G) $\sigma(h(k(y, s_1))) = h(k(y, s_1))$ for each $\sigma \in \mathrm{Gal}(L_s(y)/L_s)$;
  - (D) $\operatorname{dist}(s_1, h(k(y))) < \infty$;
  - (t) $s_2$ is a t-element over $h(k(y, s_1))$.

We record what is known.

1. (LD) gives T5-HR for $L_s$. Corollary 9.26.14 for the field $L_s$, as in the proof of Proposition 9.28.32, gives $u, V \in L_s$ with $L_s = h(k(x, u, V))$. This is not new: it is Corollary 9.26.14 read with Remark 9.26.16, where the statement is called the tame descent statement.
2. T5-HR for $L$ needs more. It also needs Target statement 9.28.34, part 3, for the purely inseparable part $L/L_s$. This is the separate problem of Section 3.60 (Questions 3.60.42 and 3.60.43), which Proposition 9.28.52 reduces to Question 9.28.53. So (LD) together with part 3 of Target statement 9.28.34 gives T5-HR for $L$, through Corollary 9.26.14.
3. Parts 1 and 2 of Target statement 9.28.34 imply (LD) with $(s_1, s_2) = (z, \theta')$. Indeed Lemma 9.28.31 gives $L_s(y) = h(k(y, \theta', z))$, part 1 gives (G) and (D) for $z$, and part 2 gives (t) for $\theta'$. The reverse implication is not shown. The widened question alone gives the pair $(z, \theta')$ at the last step, but not (G), (D) and (t).
4. Up to the type conditions (D) and (t), (LD) is the same as T5-HR for $L_s$. Conversely to item 1, let $L_s = h(k(x, u, V))$ with $\operatorname{dist}(u, h(k(y))) < \infty$ and $V$ a t-element over $h(k(y, u))$. Then Lemma 9.26.12 gives $L_s(y) = h(k(y, u, V))$, and (G) holds for $u \in L_s$ by Exercise 7 of Section 9.26 with $b = 0$. So (LD) holds with $(s_1, s_2) = (u, V)$.
5. Only the last field enters. The proof of Corollary 9.26.14 uses only $L_s(y)$ and the pair. A condition that each $L_{i + 1}$ is henselian rational over $k(y)$ is not used. Such a condition is needed only to continue Theorem 9.28.27 along the chain (Lemma 9.28.31), that is, for the widened question itself.
6. (LD) is a restatement, not an easier target. The handbook has two mechanisms that produce a generating pair of $L_{i + 1}$ from data on $L_i$: Theorem 9.28.27, (a) $\Rightarrow$ (b), through Lemma 9.28.31, and Theorem 9.28.49, used in Corollary 9.28.50. Both produce pairs of the form (b): one generator in $\theta + L_i$ and one in $L_i$. Theorem 9.28.49 also needs an independent pair of $L_i$ and more. By Theorem 9.49.9 the further hypothesis (R*) holds at each step that is not balanced for the pair. Sections 9.42 and 9.43 close exactly this known route at the steps in (D-aa), and at the steps in (D-33) with $s_g = 0$, that have no partner. They exclude the standard partners, and the partners with an independent standard complement, which include the pairs these mechanisms produce from the standard pair $(t_1, t_2)$. Section 9.45 gives a third mechanism, the twisted generator of Lemma 9.45.1. Its pair keeps the generator $z$, and it is not of the form (b) when $z$ is not a partner (Proposition 9.45.5). By Theorem 9.45.7 it never gives the clause (t) with $s_1 = z$.
7. No tool of the handbook produces a pair of $L_{i + 1}$ in which both generators are new. Remark 9.26.16 says this for the tame descent statement. So (LD) avoids the obstructions of Sections 9.42 and 9.43 only because no tool reaches it. The one-step form of (LD), that $L_{i + 1}$ is henselian rational over $k(y)$ whenever $L_i$ is, is the original problem of the chain, not a reduction of it. Its only hypothesis on $L_i$ is weaker than the hypotheses of Theorem 9.28.49.

So the widened question is a sufficient condition that the only known constructive route uses, and (LD) is a restatement of T5-HR for $L_s$ in the lifted form that the descent consumes. Neither replaces the other by an easier statement.

Status: a remark of this project from the research notes p12, checked by the referee report on them. We use the repairs of the report: the direction of the implication between Target statement 9.28.34 and (LD) in item 3, the statement of (LD) by its last field alone and the remark on the unused condition in item 5, part 3 of Target statement 9.28.34 in item 2, the converse in item 4, and the comparison with the two mechanisms in items 6 and 7.

This statement is not in Lean.

### What stays open

1. Whether a step in (D-aa) exists (Proposition 9.40.12, Question 9.43.12).
2. The question (Q-aa) for the candidates that are dependent with $t_1$ and with $t_2$, and for the candidates with the independent complement $t_k$ in the coset case $(p - 1)\lambda_k \in \Gamma$ (Question 9.43.12, Corollary 9.43.9, Remark 9.43.10). Propositions 9.54.5 and 9.54.6 give an independent standard complement to more of the $W_v$.
3. The question (Q-33), and whether (D-33) with $s_g = D_{B_2}(g) = D_{N_1}(g) = 0$ occurs (Question 9.43.17).
4. A gap lemma without the condition (H). It is needed for the dependent candidates, for example the $W_v$ with $\operatorname{dist}(v, h(K_0)) < \lambda_1$ (Corollary 9.43.9, part 3). The case $\operatorname{dist}(v, h(K_0)) = \lambda_1$ is also open. Theorem 9.45.14 gives a gap lemma without (H) at the loss $\Delta = \operatorname{dist}(t_1, B_2) - \operatorname{dist}(t_1, h(K_0))$, and Corollary 9.45.15 bounds the frame supremum over $E_{W_v}$ for these candidates. It does not decide them. Theorem 9.54.1 removes the loss at the price of an alternative, Corollary 9.54.3 gives $D_{E_W}(g) = s_g$ and a coset test, and Proposition 9.54.5 decides the case $\lambda_1$.
5. The termination of peeling with an error inside (Bal), for the standard frames and for every candidate frame (Proposition 9.42.17, Part F). Proposition 9.52.2 reduces it to attainment, and Proposition 9.52.19 shows what attainment decides (Questions 9.52.20 and 9.52.21).
6. The boundary $\rho = \chi$ in (Bal): whether $s_g = D_B(g) = \chi$ with $(A_L)$ failing occurs (Remark 9.42.20, Proposition 9.43.18, part 3). Examples 9.52.10 and 9.52.11 and Remark 9.52.12 show that the numbers do not decide it in a frame (Question 9.52.22).
7. Pairs of $L_{i + 1}$ in which both generators are new (Remark 9.43.19, items 6 and 7). The twisted pairs of Section 9.45 keep one old generator, so they do not touch this item. Lemma 9.54.9 states this item in a form that does not depend on a pair.

### Exercises

1. Show that $\mathcal{C}(E)$ of Definition 9.43.2 is well defined, and that $\mathcal{C}(B_2) = \lambda_1 + \Gamma$ under (Ind). *Hint:* Lemma 9.40.5 for two t-coordinates, and $t_1$ is a t-coordinate of $N_2$ over $B_2$.
2. Let $p = 3$ and $\Gamma = \mathbb{Z}[\frac12]$. Let the values of $[g]_{N_2}$ be the numbers $-6 - 3 \cdot 2^{-n}$ with $n \ge 1$, so that $s_g = -6$ is not attained. Check that these values lie in $3\Gamma$, that $r = -4$ and $r = -7$ lie in $\Gamma \setminus 3\Gamma$, and find the set of values of $[a_0]_{N_2}$ in Proposition 9.43.4, part 1, for each of the two numbers $r$. Which one gives case $(\alpha)$? *Hint:* $-4/3 \notin \Gamma$; for $r = -4$ the minimum keeps every value, and for $r = -7$ it gives the largest value $-7$.
3. In Example 9.43.11, find all $s_g \in \Gamma$ with $s_g < 0$ such that both tests of Corollary 9.43.9 pass. *Hint:* for $p = 2$ the tests are $\lambda_1 \in \Gamma$ and $\lambda_2 \in \Gamma$, that is, $s_g \in 1 + 2\Gamma$ and $s_g \in \sqrt2 + 2\Gamma$.
4. Show that the twist $W = t_1 - ct_2 - d$ of Remark 9.43.10 equals $W_v$ with $v = ct_2 + d$, and that $\operatorname{dist}(v, h(K_0)) = \nu(c) + \lambda_2$. *Hint:* $a \mapsto ca + d$ is a bijection of $h(K_0)$, and $\operatorname{dist}(t_2, h(K_0)) = \lambda_2$.
5. In the second bullet of Corollary 9.43.9, part 3, explain why $a''$ is chosen once and not for each $a$. *Hint:* the proof uses that $a \mapsto a'' - a$ is a bijection of $h(K_0)$.
6. Show that an element $w \in N_2$ that is algebraic over $k(x)$ is not in $\mathrm{Gen}(N_2)$, and that $N_2^p \cap \mathrm{Gen}(N_2)$ is empty. *Hint:* the transcendence degree of $N_2$ over $k(x)$ is $2$; then Lemma 9.43.13.
7. Show that the case $s_g = r$ of Proposition 9.43.4 is case $(\alpha)$, and that it gives $D_B(g) > s_g$. *Hint:* parts 2 and 4.
8. In Proposition 9.43.18, part 2, let $p = 3$ and $\Gamma = \mathbb{Z}$. Give a number $\lambda \notin \Gamma$ with $(p - 1)\lambda \in \Gamma$, and show that no $\lambda \in \frac13\mathbb{Z} \setminus \mathbb{Z}$ works. *Hint:* $\lambda = 1/2$; and $2 \cdot \frac{m}{3} \in \mathbb{Z}$ forces $3 \mid m$.

### What this section does not prove

1. It does not decide (D-aa) or (D-33) at $s_g = 0$. It gives no example of either.
2. It does not find a partner outside $\{t_1, t_2\}$, and it does not exclude one. It excludes only the partners with an independent standard complement, in (D-33) at $0$ always and in (D-aa) when $(p - 1)\lambda_k \notin \Gamma$.
3. It does not prove a gap lemma without (H), and it says nothing about the candidates that are dependent with $t_1$ and with $t_2$. Section 9.45 proves a gap lemma without (H) at a loss (Theorem 9.45.14), and it bounds, but does not decide, these candidates (Corollary 9.45.15). Theorem 9.54.1 and Corollary 9.54.3 give the gap lemma at the threshold $s_g$ and the frame supremum $s_g$ for these candidates.
4. It does not prove that peeling with an error ends, and it does not decide the boundary $\rho = \chi$ in (Bal).
5. It does not show that the widened question can be replaced by an easier statement. Remark 9.43.19 shows only that (LD) is T5-HR for $L_s$ in a lifted form.

### The next step

The proved part is this. The route through case $(\alpha)$ is closed in (D-aa) and in (D-33) at $0$ (Corollary 9.43.5). A partner outside $\{t_1, t_2\}$ must come from a generator that is dependent with $t_1$ and with $t_2$, or, in (D-aa), from a coset coincidence $(p - 1)\lambda_k \in \Gamma$.

A partner $z$ with an independent complement $w$ that is not a partner has $\mathcal{C}(E_z) = s_g + \Gamma$ (Proposition 9.43.7, part 3). In (D-aa) this is $p\lambda_1 + \Gamma$, the coset of the weight of $X^p$. We know no construction of such a base inside $N_2$. The first guess, $h(k(x, t_1^p))$, is not $E_z$ for any $z \in \mathrm{Gen}(N_2)$. For such a $z$, $t_1$ lies in $N_2 \setminus E_z$ and is purely inseparable over $E_z$, so Lemma 9.43.13 applies to $z$.

The rest of this paragraph states expectations, not results. We expect that a counterexample to the widened question in its present form, if one exists, has three parts. It takes data with $\lambda_1 \notin \mathbb{Q}\Gamma$, so that Corollary 9.43.9, part 4, removes every candidate with an independent standard complement. It builds a step in (D-aa): a defect class in Setting H whose values have the supremum $\chi_1 = \chi_2$, not attained, in case $(\beta)$ in both standard frames. And it shows that every $z$ with a frame over $E_z$ and a finite $D_{E_z}(g)$ has $D_{E_z}(g) \notin \mathcal{C}(E_z)$, and that the class meets no $E_z$. We expect the second part to be as hard as the termination of the class values, and the third part to need a classification of the generating pairs of $N_2$ up to dependence, through a gap lemma without (H). We see no route to either with the present tools.

### Status

- Lemma 9.43.1, Definitions 9.43.2 and 9.43.3, Proposition 9.43.4, Corollary 9.43.5, Remark 9.43.6, Propositions 9.43.7 and 9.43.8, Corollary 9.43.9, Remark 9.43.10, Question 9.43.12, Lemma 9.43.13, Propositions 9.43.14 and 9.43.15, Remark 9.43.16, Question 9.43.17, Proposition 9.43.18 and Remark 9.43.19 come from the research notes p12. A referee report checked the notes. It found every proved result of Sections 1 to 3 of the notes correct, three of them after repairs, and it found the main claim of the part on the lifted descent wrong in its direction. Example 9.43.11 was written for this section. The notes and the report ran checks of the value arithmetic by computer. No proof rests on these checks.
- The section uses every repair of the report: the definition of the cases $(\alpha)$ and $(\beta)$ in any frame, the qualifications of Remark 9.43.6, the hypothesis that $w$ is not a partner in Proposition 9.43.7, part 3, and the citation of (H), the list of the remaining candidates in Remark 9.43.10, the citation of Lemma 9.43.13 for the field $h(k(x, t_1^p))$ in The next step, and the repairs of the part on the lifted descent in Remark 9.43.19.
- Left out: the claim of the notes that parts 1 and 2 of Target statement 9.28.34 follow from (LD), which the report found to be stated in the wrong direction; the claim that the proof of T5 needs only (LD), without part 3 of Target statement 9.28.34; the condition of (LD) on the intermediate fields of the chain, which is not used; the remark that no obstruction touches (LD), offered as evidence that (LD) is easier; and the one-step form of (LD) offered as a reduction. The heuristic plan of the notes for a counterexample appears only in The next step, as an expectation.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. In any frame the cases $(\alpha)$ and $(\beta)$ are decided by comparing the class supremum $s_g$ with one number $r$, and $r$ lies below the frame supremum. So inside the balanced case every frame over a standard base is in case $(\beta)$, and the route of Section 9.42 to a partner outside $\{t_1, t_2\}$ is closed. And the coset test of Section 9.42 works over the field $h(k(x, z))$ of any candidate $z$ with an independent complement, which gives conditions on numbers for such partners. The last part separates the widened question from the hypothesis that the descent of Section 9.26 uses, without claiming that either is easier.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and the Hahn embedding over a monomial base, through Proposition 4.5.12 in the gap lemma for a pair.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Lemma 9.26.7, Lemma 9.28.39 and Lemma 9.32.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base, through Lemmas 9.28.1 and 9.28.2.
