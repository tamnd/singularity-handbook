---
title: Two rises on one branch
nodes: [SG0000009K, SG0000009M, SG0000009R, SG0000009T, SG000000CX]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Two rises on one branch

This section reports the forty-fourth research result. It is from the track M2 (tamnd/singularity#287), and it works on the task V3 of tamnd/singularity#354. The target is Conjecture 3.34.12: along each branch of Rule 61.9', there is at most one $(1,1,1)$ rise of the residual slope $\omega$. The section shows that the conjecture is false. Theorem 3.44.6 gives a germ for $p = 3$ over $\mathbb F_3$ with $E = \{0, 2\}$, and a branch of the rule through $\mathbb F_3$-rational points of multiplicity $6$ with two $(1,1,1)$ rises. Along the branch, $\omega$ takes the values $\frac{13}{10}, \frac43, \frac43, \frac{19}{15}, \frac{16}{15}, \frac76$. The proof is by hand.

The section also explains why the earlier germs have only one rise. A rise at a point blowup is controlled by the restriction of the equation to the plane of the step. We call this restriction the *shadow* of the step (Definition 3.44.3). The shadow gives a proved necessary condition for a rise (Corollary 3.44.5). A rise uses up the shadow on its own plane, but the climb back of Example 3.42.9 restores it on a new plane, which is a cusp in the coordinates of the first rise (Proposition 3.44.10). In Example 3.34.10 one monomial blocks the second rise with a gap of exactly $0$ (Proposition 3.44.11). In the germ of Theorem 3.44.6 a rigid monomial of $a_5$ removes this block by a cancellation, and the second rise happens.

The results come from research note 113 and from its referee check, research note 113a. The check confirmed the counterexample by hand and with a second program, written from the definitions. It gave an elementary proof of the vertex criterion, a proof that the branch does not depend on the free coordinates, and a proof that both rises are $(1,1,1)$ rises for each choice of the prepared coordinate. This section applies all the fixes of the check (see the Status).

### Motivation

Sections 3.38, 3.40 and 3.42 proved necessary conditions for a rise. A rise at a rational point needs a component of the boundary that the new point leaves (Theorem 3.38.4), an integer $\delta$ before the step and a lift of order exactly $\delta$ (Theorem 3.40.6). A branch with two rises must have the shape of Corollary 3.42.8. Example 3.42.9 showed that the shape is possible: three steps after the rise of Example 3.34.10, the branch reaches a point $N_2$ with the same slope data $(\delta, \mu, \omega, E)$ as the point of the rise. But no step from $N_2$ rises. So the slope data do not see what blocks the second rise (Remark 3.42.10).

The natural plan was to name the block, to make it an invariant, and to prove that a rise uses it up and that the later steps do not restore it. This section carries out the first part of the plan and shows that the second part fails. The block is a monomial of the shadow at $N_2$ with exactly the slope of the threshold. A small change of the germ removes it, and then the point $N_2$ rises. So no invariant of this kind proves Conjecture 3.34.12, and the question of Remark 3.30.21 on a bound for the number of rises stays open.

### Setting

We keep the setting of Sections 3.34, 3.40 and 3.42. So $p$ is an odd prime, $k$ is a perfect field of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and $f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}$ with $a_i \in R$, $\operatorname{ord} a_i \ge i$ and $a_0 = 1$, with a boundary $E \subseteq \{0, 1, 2\}$. The seven weights, $\delta(w)$, $\delta$, $\mu_k$, $\omega$, the solvable vertices and the simultaneously prepared coordinates are as in Definition 4.4.1 of Volume 7. For $c \in R$ the coefficients of $f(z + c)$ are
$$a_i^{(c)} = \sum_{r = 0}^{i} \binom{2p - i + r}{r} a_{i - r}\, c^r,$$
and $\delta_{z + c}(w) = \min_i v_w(a_i^{(c)}) / i$, as in Definition 4.4.1. Since $f(z + c)$, as a polynomial in $z$, is $f$ written in the coordinate $z - c$, the coefficients of $f$ in a coordinate $Z = z + C$ are the $a_i^{(-C)}$. Rule 61.9' is Definition 4.4.5 of Volume 7. A rise and a $(1,1,1)$ rise are as in Definition 3.30.16. A *branch* is a sequence of the rule from the first point, for any tie-break and any choice of points of multiplicity $2p$ over the centers.

For a point step at a $k$-rational point we use the notation of Section 3.40: the chart of $x_j$, the point $x_k / x_j = \lambda_k$ and $z / x_j = \nu$, the set $K = \{k \ne j : \lambda_k \ne 0\}$, the coordinates $y_j = x_j$ and $y_k = x_k / x_j - \lambda_k$ for $k \ne j$, the coefficients $b_i = a_i / y_j^i$ of the strict transform in $z' = z / y_j$, the boundary $E' = \{j\} \sqcup E_0$ with $E_0 = E \setminus (K \cup \{j\})$, and $M = [j \in E]\, \mu_j + \sum_{k \in K \cap E} \mu_k$.

For the example we take $p = 3$ and $k = \mathbb F_3$, with $a_1 = a_4 = 0$. Then $a_1^{(c)} = a_4^{(c)} = 0$ for every $c$, since $\binom61$, $\binom31$, $\binom42$ and $\binom64$ are divisible by $3$ and $\binom53 = 10 \equiv 1$ multiplies $a_1$. The other binomial coefficients mod $3$ give
$$a_2^{(c)} = a_2, \quad a_3^{(c)} = a_3 + a_2 c + 2c^3, \quad a_5^{(c)} = a_5 + a_2 c^3, \quad a_6^{(c)} = a_6 + a_5 c + a_3 c^3 + a_2 c^4 + c^6. \tag{T}$$
A triple such as $(7, 7, 0)$ is the monomial $y_0^7 y_1^7$ in the coordinates of the point in question. In the formulas for the monomial maps, $(a, b, c)$ is a general triple, and the letter $c$ is not a translation there.

### The vertex criterion

The proof of Theorem 3.44.6 computes $\delta(w)$ at six points. Volume 7 gets $\delta(w)$ from the vertex criterion of Remark 4.4.2 (1), which is part of the theory of the characteristic polyhedron [Hir67] and is used there without proof. For monomial weights the criterion has a short proof, which we give now. So the theorem does not depend on [Hir67].

**Lemma 3.44.1 (the vertex criterion for a monomial weight).** Let $S = k[[y_1, \dots, y_n]]$, let $g = z^{2p} + \sum_i b_i z^{2p - i}$ with $b_i \in S$ and $g \ne z^{2p}$, let $w \in \mathbb Z_{\ge 0}^n$, and let $v_w$ be the monomial valuation of $w$. Put $t = \min_i v_w(b_i)/i$ and
$$P(Z) = Z^{2p} + \sum_{v_w(b_i) = it} \operatorname{in}_w(b_i)\, Z^{2p - i}.$$
Let $c \in S$ and $s = v_w(c)$, and let $b_i^{(c)}$ be the coefficients of $g(z + c)$.

1. If $s < t$, then $\min_i v_w(b_i^{(c)})/i = s$, and the part of level $s$ of $g(z + c)$ is $(Z + \operatorname{in}_w c)^{2p}$.
2. If $s > t$, then $\min_i v_w(b_i^{(c)})/i = t$, and the part of level $t$ is $P(Z)$ again.
3. If $s = t$, then $\min_i v_w(b_i^{(c)})/i \ge t$, and the part of level $t$ is $P(Z + \operatorname{in}_w c)$.
4. If there is no form $C$ with $P(Z) = (Z + C)^{2p}$, then $\min_i v_w(b_i^{(c)})/i \le t$ for every $c \in S$, so the supremum over $c$ is $t$, reached at $c = 0$. If $P(Z) = (Z + C)^{2p}$ with $C \ne 0$, then the translation by $c = -C$ gives $\min_i v_w(b_i^{(c)})/i > t$.

In characteristic $p$, $(Z + C)^{2p} = Z^{2p} + 2C^p Z^p + C^{2p}$. So $P$ is not of this form if (i) $t \notin \mathbb Z$, or (ii) some $b_i$ with $p \nmid i$ (a *rigid* coefficient) has $v_w(b_i) = it$, or (iii) $\frac12 \operatorname{in}_w(b_p)$ is not a $p$-th power. A series over $k$ is a $p$-th power if and only if every exponent of every one of its monomials is divisible by $p$. [P]

Lean: none yet

*Proof.* The term $\binom{2p - i + r}{r} b_{i - r} c^r$ of $b_i^{(c)}$ has value at least $(i - r)t + rs$, since $v_w$ is a valuation. (1) If $s < t$, this is at least $is$, with equality only for $r = i$, where the term is $\binom{2p}{i} c^i$. So the part of level $is$ of $b_i^{(c)}$ is $\binom{2p}{i} (\operatorname{in}_w c)^i$, and the part of level $s$ of $g(z + c)$ is $\sum_i \binom{2p}{i} (\operatorname{in}_w c)^i Z^{2p - i} = (Z + \operatorname{in}_w c)^{2p}$. Its constant term $(\operatorname{in}_w c)^{2p}$ is not zero, so the minimum is $s$. (2) If $s > t$, each term with $r \ge 1$ has value larger than $it$. So $b_i^{(c)}$ and $b_i$ have the same part of level $it$, and the minimum is $t$. (3) If $s = t$, each term has value at least $it$, and the part of level $it$ of $b_i^{(c)}$ is $\sum_r \binom{2p - i + r}{r} \operatorname{in}(b_{i - r})(\operatorname{in}_w c)^r$, where $\operatorname{in}(b_{i-r})$ means $0$ if $v_w(b_{i - r}) > (i - r)t$. This is the coefficient of $Z^{2p - i}$ in $P(Z + \operatorname{in}_w c)$. (4) By (1) and (2) only the case $s = t$ needs an argument. There the minimum is $t$ unless $P(Z + \operatorname{in}_w c) = Z^{2p}$, that is, unless $P(Z) = (Z - \operatorname{in}_w c)^{2p}$. This is excluded by the hypothesis. If $P = (Z + C)^{2p}$ and $c = -C$, then $s = t$ and the part of level $t$ is $P(Z - C) = Z^{2p}$, so every $b_i^{(c)}$ has value larger than $it$. For the last claims, a nonzero form of weight $w$ has an integer weight, a $(Z + C)^{2p}$ has no term $Z^{2p - i}$ with $p \nmid i$, and its coefficient of $Z^p$ is $2C^p$. Over a perfect field, $\big(\sum_\beta h_\beta y^\beta\big)^p = \sum_\beta h_\beta^p y^{p\beta}$, and every element of $k$ is a $p$-th power. $\square$

The lemma is for one weight at a time, and it uses only that $v_w$ is a monomial valuation. So it applies to each of the seven weights of Definition 4.4.1, in three variables, and to the weight $(1, 1)$ in two variables. Over $\mathbb F_3$ the reasons (i), (ii) and (iii) are easy to check by hand, and the proof of Theorem 3.44.6 uses only them.

**Corollary 3.44.2 (prepared coordinates).** In the setting of Volume 7, Definition 4.4.1:

1. If no vertex of $z$ for the seven weights is solvable, then $z$ is simultaneously prepared, and $\delta(w) = \delta_z(w)$ for each weight.
2. If $z$ and $z + c$ are both simultaneously prepared, then $v_w(c) \ge \delta(w)$ for each of the seven weights. In particular $x_k \mid c$ for each $k$ with $\mu_k > 0$. [P]

Lean: none yet

*Proof.* (1) is Lemma 3.44.1 (4) for each weight. (2) The coefficients of $f$ in the coordinate $z + c$ are the $a_i^{(-c)}$. If $v_w(c) < \delta(w) = \delta_z(w)$, then Lemma 3.44.1 (1) gives the slope $v_w(c) < \delta(w)$ for $z + c$, so $z + c$ is not prepared for $w$. For $w = e_k$ the value $v_{e_k}(c)$ is an integer at least $\mu_k > 0$, so it is at least $1$. $\square$

### The shadow of a step

**Definition 3.44.3 (the shadow).** Let $\xi \to \xi'$ be the blowup of a point of multiplicity $2p$, with a $k$-rational point $\xi'$ of multiplicity $2p$, $\nu = 0$ and $K \ne \emptyset$.

1. The *shadow plane* at $\xi'$ is $V(y_K)$. It is the strict transform of the linear space $L = V(x_k - \lambda_k x_j : k \in K)$ through $\xi$, and it is the plane of Lemma 3.34.6.
2. The *shadow germ* is $g = z'^{2p} + \sum_i \bar b_i z'^{2p - i}$ with $\bar b_i = b_i|_{y_K = 0} \in k[[y_l : l \notin K]]$. By Lemma 3.34.6 the monomials of $\bar b_i$ are the shadows of the monomials of $a_i$.
3. The *shadow slope* $\sigma$ is the supremum of $\min_i \operatorname{ord}(\bar b_i^{(c)})/i$ over all $c$ in the maximal ideal of $k[[y_l : l \notin K]]$.
4. The *threshold* is $\tau = \omega(\xi) + \sum_{l \in E'} \mu_l(\xi')$, and the *point threshold* is $\tau_{\mathrm{pt}} = 2\delta - 1 - M$.
5. The step *passes the shadow test* if $\sigma > \tau$. The *gap* of the step is $\sigma - \tau$.

Since $\omega(\xi') = \delta(\xi') - \sum_{l \in E'} \mu_l(\xi')$, the step is a rise if and only if $\delta(\xi') > \tau$, and then $\omega(\xi') - \omega(\xi) = \delta(\xi') - \tau$. By Lemma 3.44.1 for the weight $(1, \dots, 1)$ in the variables $y_l$, $l \notin K$, the slope $\sigma$ is computed by the translations by solving forms, until the vertex is not solvable.

**Proposition 3.44.4 (the shadow bounds the new slope).** Let $\xi \to \xi'$ be as in Definition 3.44.3, and let $\delta' = \delta(\xi')$.

1. $\delta' \le \sigma$. [P]
2. Let $m$ run over the indices not in $K \cup \{j\}$. Give $L$ the coordinates $x_j$ and $x_m$, and the weight $w_L$ with $w_L(x_j) = 1$ and $w_L(x_m) = 2$. Let $\varphi_{f|L}(w_L)$ be the supremum of $\min_i v_{w_L}\big((a_i|_L)^{(h)}\big)/i$ over all $h$ in the maximal ideal of $k[[x_j, x_m]]$. Then $\sigma + 1 = \varphi_{f|L}(w_L)$. [P]

Lean: none yet

*Proof.* (1) Let $\rho$ be the restriction $h \mapsto h|_{y_K = 0}$. It is a ring homomorphism, it maps each monomial with no $y_K$ to itself and the others to $0$, so $\operatorname{ord} \rho(h) \ge \operatorname{ord} h$. The $b_i^{(c)}$ are polynomials with integer coefficients in the $b_i$ and $c$, so $\rho(b_i^{(c)}) = \bar b_i^{(\rho(c))}$. Hence, for each $c$ in the maximal ideal,
$$\delta_{z' + c}(1,1,1) = \min_i \frac{\operatorname{ord} b_i^{(c)}}{i} \le \min_i \frac{\operatorname{ord} \bar b_i^{(\rho(c))}}{i} \le \sigma,$$
and $\delta'$ is the supremum of the left side over $c$.

(2) Let $\theta$ be the substitution $x_j \mapsto y_j$, $x_m \mapsto y_j y_m$. By Lemma 3.34.6, $\bar b_i = \theta(a_i|_L)/y_j^i$. The map $\theta$ sends $x_j^a x_m^b$ to $y_j^{a + b} y_m^b$. It is injective on monomials, and the monomial $\theta(x_j^a x_m^b)/y_j^i$ has the order $a + 2b - i = v_{w_L}(x_j^a x_m^b) - i$. So $\operatorname{ord}(\theta(q)/y_j^i) = v_{w_L}(q) - i$ for every $q \in k[[x_j, x_m]]$. For $h$ in the maximal ideal, put $c_h = \theta(h)/y_j$. The binomial formula gives $\theta\big((a_i|_L)^{(h)}\big)/y_j^i = \bar b_i^{(c_h)}$. So the slope of $g$ at $c_h$ is the $w_L$-slope of $f|_L$ at $h$, minus $1$.

If $c_h$ is in the maximal ideal, this gives a value at most $\sigma$. If $c_h$ is a unit, then $\bar b_{2p}^{(c_h)}$ has the constant term $c_h(0)^{2p} \ne 0$, because $\operatorname{ord} \bar b_i \ge \operatorname{ord} b_i \ge i$. So the slope at $c_h$ is $0 \le \sigma$. Hence $\varphi_{f|L}(w_L) \le \sigma + 1$.

For the other inequality, call a monomial $y_j^s y_m^b$ *liftable for the index $i$* if $s + i - b \ge 0$. A series $c$ is of the form $c_h$ if and only if all its monomials are liftable for the index $1$. All monomials of $\bar b_i$ are liftable for $i$, since $x_j^a x_m^b$ gives $s + i - b = a$. A product of a monomial liftable for $i - r$ and $r$ monomials liftable for $1$ is liftable for $i$, because the numbers $s + i - b$ add. So if $c$ is liftable for $1$, then each $\bar b_i^{(c)}$ is liftable for $i$. Now prepare $g$ with Lemma 3.44.1 for the weight $(1, 1)$: put $c_0 = 0$, and while the vertex at $c_n$ is solvable with the form $C_n$, put $c_{n+1} = c_n - C_n$. Here $C_n^p = \frac12 \operatorname{in}(\bar b_p^{(c_n)})$, so each monomial of $C_n$ is $y^{\beta/p}$ for a monomial $y^\beta$ of $\bar b_p^{(c_n)}$, and $(s + p - b)/p \ge 0$ shows that it is liftable for $1$. So every $c_n$ is of the form $c_{h_n}$. The slopes $t_n$ at $c_n$ go up strictly (Lemma 3.44.1 (4)), and they lie in $\frac1B \mathbb Z$ with $B = \operatorname{lcm}(1, \dots, 2p)$. If the process stops at $c_n$, Lemma 3.44.1 (4) gives $\sigma = t_n = \min_i v_{w_L}((a_i|_L)^{(h_n)})/i - 1 \le \varphi_{f|L}(w_L) - 1$. If it does not stop, then $t_n \to \infty$, and $\varphi_{f|L}(w_L) = \infty$. $\square$

So the shadow test is a condition on $f$ restricted to $L$ at $\xi$: the step passes if and only if $\varphi_{f|L}(w_L) > \tau + 1$. Research note 113 proved the inequality $\sigma \le \varphi_{f|L}(w_L) - 1$ with the theory of [Hir67] in two variables. The proof above uses Lemma 3.44.1 in its place. Theorem 3.44.6 does not use (2).

**Corollary 3.44.5 (the shadow test is necessary).** In the setting of Definition 3.44.3:

1. $\tau \ge \tau_{\mathrm{pt}}$.
2. If the step is a rise, then $\sigma \ge \delta(\xi') > \tau \ge \tau_{\mathrm{pt}}$. So every rise passes the shadow test. [P]

Lean: none yet

*Proof.* (1) Let $z$ be simultaneously prepared at $\xi$. A monomial $x^\alpha$ of $a_i$ goes to $\prod_{k \in K} (\lambda_k + y_k)^{\alpha_k}\, y_j^{|\alpha| - i} \prod_{l \notin K \cup \{j\}} y_l^{\alpha_l}$ in $b_i$. Since $|\alpha| \ge i\delta$ and $\alpha_l \ge i \mu_l$, the coordinate $z'$ has $\delta_{z'}(e_j) \ge \delta - 1$ and $\delta_{z'}(e_l) \ge \mu_l$ for $l \notin K \cup \{j\}$. A $\mu$ is a supremum over coordinates, so $\mu_j(\xi') \ge \delta - 1$ and $\mu_l(\xi') \ge \mu_l$ for $l \in E_0$. Hence
$$\tau \ge \omega + (\delta - 1) + \sum_{l \in E_0} \mu_l = 2\delta - 1 - \sum_{k \in E \setminus E_0} \mu_k = 2\delta - 1 - M,$$
since $E \setminus E_0 = E \cap (K \cup \{j\})$. (2) A rise means $\delta(\xi') > \tau$, and Proposition 3.44.4 (1) gives $\sigma \ge \delta(\xi')$. $\square$

### A branch with two rises

**Theorem 3.44.6 (two rises on one branch).** Let $p = 3$, $k = \mathbb F_3$, $E = \{0, 2\}$, $F = x_0 x_1^3 x_2^2$, and
$$W = (z^3 + F)^2 + x_0^7 x_1 x_2^2\, z^4 + x_0 x_1^6 x_2^4\, z + x_0^3 x_1^7 x_2^3 .$$
So $a_2 = x_0^7 x_1 x_2^2$, $a_3 = 2F$, $a_5 = P := x_0 x_1^6 x_2^4$, $a_6 = F^2 + G_1$ with $G_1 = x_0^3 x_1^7 x_2^3$, and $a_1 = a_4 = 0$. Let $\lambda' \in \mathbb F_3^*$. Consider the points:

- $\xi_0$, the origin;
- $N$, the point $x_1' = 0$, $x_2' = 1$, $z' = 0$ of the chart of $x_0$ over the blowup of $\xi_0$;
- $N_0$, the origin of the chart $z = y_0 z'$ over the blowup of $V(z, y_0)$ at $N$;
- $N_1$, the origin of the chart of $y_0$ over the blowup of $N_0$;
- $N_2$, the origin of the chart of $y_2$ over the blowup of $N_1$;
- $N_3$, the point $y_1' = 0$, $y_2' = \lambda'$, $z' = 0$ of the chart of $y_0$ over the blowup of $N_2$.

Then $\xi_0 \to N \to N_0 \to N_1 \to N_2 \to N_3$ is a branch of Rule 61.9' through $\mathbb F_3$-rational points of multiplicity $6$, with these slope data:

| point | step to the point | $E$ | $\delta$ | $(\mu_0, \mu_1, \mu_2)$ | $\omega$ | center of the rule |
|---|---|---|---|---|---|---|
| $\xi_0$ | | $\{0, 2\}$ | $2$ | $(\frac15, \frac12, \frac12)$ | $\frac{13}{10}$ | the point |
| $N$ | point, chart of $x_0$, $K = \{2\}$ | $\{0\}$ | $\frac73$ | $(1, \frac12, 0)$ | $\frac43$ | $V(z, y_0)$ |
| $N_0$ | divisorial, $V(z, y_0)$ | $\{0\}$ | $\frac43$ | $(0, \frac12, 0)$ | $\frac43$ | the point |
| $N_1$ | point, origin of the chart of $y_0$ | $\{0\}$ | $\frac85$ | $(\frac13, \frac12, 0)$ | $\frac{19}{15}$ | the point |
| $N_2$ | point, origin of the chart of $y_2$ | $\{0, 2\}$ | $2$ | $(\frac13, \frac12, \frac35)$ | $\frac{16}{15}$ | the point |
| $N_3$ | point, chart of $y_0$, $K = \{2\}$ | $\{0\}$ | $\frac{13}6$ | $(1, \frac12, 0)$ | $\frac76$ | $V(z, y_0)$ |

At each point of the branch before $N_3$ the rule has exactly one center, so the branch exists for each tie-break. The steps $\xi_0 \to N$ and $N_2 \to N_3$ are $(1,1,1)$ rises. So Conjecture 3.34.12 is false for $p = 3$. [P]

Lean: none yet

$W$ is the germ $Q_1 = Q + G_1$ of Example 3.34.10 with the monomial $G = x_0^2 x_1^4 x_2^{15}$ of $Q$ removed and the monomial $P z$ added. The root point matters: at the point $x_2' = 2$ in place of $x_2' = 1$, the first step still rises, but a computation shows that the branch has no second rise (Remark 3.44.9).

*Proof.* At each point we give the coefficients in one coordinate and the values $\delta_z(w)$ for the seven weights, each with a reason (i), (ii) or (iii) of Lemma 3.44.1. By Corollary 3.44.2 (1) the coordinate is then simultaneously prepared, and the values are the $\delta(w)$. A point has multiplicity $6$ if and only if $\delta \ge 1$ (Lemma 3.42.1). The ones of the chart coordinates are adapted to $E$ at each point: the boundary is always a union of coordinate hyperplanes, as each step below shows. So the branch is a sequence of Rule 61.9' as in Definition 4.4.5. Proposition 3.44.7 shows that the same branch is a sequence of the rule for every choice of the free coordinates. For a center of the main step we use the values $\omega(\eta_S)$ of Definition 4.4.5: a surface $V(z, x_k)$ has $\omega(\eta) = 0$ for $k \in E$ and $\omega(\eta) = \mu_k$ for a free $k$, and a curve $V(z, x_S)$ has $\omega(\eta_S) = \delta(\mathbb 1_S) - \sum_{k \in E \cap S} \mu_k$. If no surface and no curve is $\omega$-constant, the main step takes the point, which is always permissible.

*The point $\xi_0$.* The monomials are $(7,1,2)$ in $a_2$, $(1,3,2)$ in $a_3$, $(1,6,4)$ in $a_5$, and $(2,6,4)$ and $(3,7,3)$ in $a_6$. The orders are $10, 6, 11, 12, 13$, so $\operatorname{ord} a_i \ge i$.

- $(1,1,1)$: $t = 2$, reached by $a_3$ and by $F^2$ in $a_6$. The rigid $a_2$ and $a_5$ give $5$ and $\frac{11}5$. Here $\frac12 \operatorname{in}(a_3) = F$ has the exponent $1$, so it is not a cube (iii). So $\delta = 2$.
- $e_0$: $t = \frac15$ by $P$ (i). $e_1$: $t = \frac12$ by $a_2$ (i, ii). $e_2$: $t = \frac12$ by $G_1$ (i); the other terms give $1$, $\frac23$, $\frac45$ and $\frac23$. So $\mu = (\frac15, \frac12, \frac12)$.
- $\mathbb 1_{01}$: $t = \frac43$ by $a_3$ and $F^2$ (i); $P$ gives $\frac75$ and $G_1$ gives $\frac53$. $\mathbb 1_{02}$: $t = 1$, reached by $a_3$, by $a_5$ and by both terms of $a_6$; the rigid $a_5$ reaches it (ii). $\mathbb 1_{12}$: $t = \frac32$ by $a_2$ (i).

So $\omega(\xi_0) = 2 - \frac15 - \frac12 = \frac{13}{10}$. No $\mu$ is at least $1$, so the rule takes a main step. The surfaces have $\omega(\eta) \le \frac12$. The curves have $\omega(\eta_{01}) = \frac43 - \frac15 = \frac{17}{15}$, $\omega(\eta_{02}) = 1 - \frac15 - \frac12 = \frac3{10}$ and $\omega(\eta_{12}) = \frac32 - \frac12 = 1$. None of them is $\frac{13}{10}$, so the rule blows up the point.

*The step to $N$.* In the chart of $x_0$ at $x_1' = 0$, $x_2' = 1$ put $x_1 = y_0 y_1$, $x_2 = y_0 u$ with $u = 1 + y_2$, and $z = y_0 z_1$. Then $j = 0$ and $K = \{2\}$. The strict transform of $V(x_2)$ is $V(u)$, which does not pass through $N$, so $E(N) = \{0\}$. With $b_i = a_i / y_0^i$,
$$b_2 = y_0^8 y_1 u^2, \quad b_3 = 2 y_0^3 y_1^3 u^2, \quad b_5 = y_0^6 y_1^6 u^4, \quad b_6 = y_0^6 y_1^6 u^4 + y_0^7 y_1^7 u^3 .$$
For $(1,1,1)$ the slope of $z_1$ is $2$, reached by $b_3$ and the first term of $b_6$, and $b_2$, $b_5$ give $\frac92$ and $\frac{12}5$. The part of level $2$ is $Z^6 + 2 y_0^3 y_1^3 Z^3 + y_0^6 y_1^6 = (Z + y_0 y_1)^6$. So the vertex of $z_1$ for $(1,1,1)$ is solvable. Take the coordinate $Z = z_1 + y_0 y_1$, that is, (T) with $c = -y_0 y_1$. Then $2c^3 = -2y_0^3 y_1^3$, $c^4 = y_0^4 y_1^4$ and $c^6 = y_0^6 y_1^6$, and (T) gives
$$a_2 = y_0^8 y_1 u^2, \quad a_3 = 2F_N - y_0^9 y_1^2 u^2, \quad a_5 = y_0^6 y_1^6 u^4 - y_0^{11} y_1^4 u^2,$$
$$a_6 = F_N^2 + y_0^{12} y_1^5 u^2 + y_0^7 y_1^7 u^3 - y_0^7 y_1^7 u^4 = F_N^2 + y_0^{12} y_1^5 u^2 - y_0^7 y_1^7 y_2 u^3,$$
with $F_N = y_0^3 y_1^3 (u^2 - 1) = y_0^3 y_1^3 (2 y_2 + y_2^2)$. Here $F_N^2 = y_0^6 y_1^6 (u^4 + u^2 + 1)$ collects $b_6$'s first term, $c^3 b_3$ and $c^6$. The term $-y_0^7 y_1^7 u^4$ is $c\, b_5$. It cancels the monomial $(7, 7, 0)$ of the image $y_0^7 y_1^7 u^3$ of $G_1$. This cancellation is the key point of the example.

- $(1,1,1)$: $t = \frac73$ by $(3,3,1)$ in $a_3$ and $(6,6,2)$ in $a_6$ (i). The other terms give $\frac92$, $\frac{11}3$, $\frac{12}5$, $3$, $\frac{17}6$ and $\frac52$. So $\delta(N) = \frac73$.
- $e_0$: $t = 1$ by $a_3$ and $F_N^2$; $a_5$ gives $\frac65$, $a_2$ gives $4$, and the other terms of $a_6$ give at least $\frac76$. Here $\frac12 \operatorname{in}_{e_0}(a_3) = F_N$ has the $y_2$-exponents $1$ and $2$, so it is not a cube (iii). So $\mu_0(N) = 1$. $e_1$: $t = \frac12$ by $a_2$ (i, ii). $e_2$: $t = 0$ by $a_2$ (ii).
- $\mathbb 1_{01}$: $t = 2$ by $a_3$ and $F_N^2$, and $F_N$ is not a cube (iii). $\mathbb 1_{02}$: $t = \frac65$ by $a_5$ (i, ii). $\mathbb 1_{12}$: $t = \frac12$ by $a_2$ (i, ii).

So $\omega(N) = \frac73 - 1 = \frac43 > \frac{13}{10}$, and the step $\xi_0 \to N$ is a rise. Since the vertex of $z_1$ for $(1,1,1)$ is solvable, it is a $(1,1,1)$ rise. At $N$ we have $\mu_0 = 1$ with $0 \in E$, so the rule takes the divisorial step at $V(Z, y_0)$.

*The step to $N_0$.* By Lemma 3.42.3 the only point of multiplicity $6$ over $N$ is the origin of the chart $Z = y_0 z'$, the coordinate $z'$ is simultaneously prepared there, $\delta'(w) = \delta(w) - w_0$ for the seven weights, $E(N_0) = \{0\}$ and $\omega(N_0) = \omega(N) = \frac43$. So the seven values at $N_0$ are $\delta = \frac43$, $\mu = (0, \frac12, 0)$, $\delta(\mathbb 1_{01}) = 1$, $\delta(\mathbb 1_{02}) = \frac65 - 1 = \frac15$ and $\delta(\mathbb 1_{12}) = \frac12$. The coefficients are $a_i / y_0^i$:
$$a_2 = y_0^6 y_1 u^2, \quad a_3 = y_1^3 y_2 + 2 y_1^3 y_2^2 - y_0^6 y_1^2 u^2, \quad a_5 = y_0 y_1^6 u^4 - y_0^6 y_1^4 u^2,$$
$$a_6 = y_1^6 (2 y_2 + y_2^2)^2 + y_0^6 y_1^5 u^2 - y_0 y_1^7 y_2 u^3 .$$
The value $\frac15$ of $\mathbb 1_{02}$ is reached by the monomial $(1, 6, 0)$ of $a_5$ (i). No $\mu$ is at least $1$. The surfaces have $\omega(\eta) \le \frac12$, and the curves have $\omega(\eta_{01}) = 1 - 0 = 1$, $\omega(\eta_{02}) = \frac15$ and $\omega(\eta_{12}) = \frac12$. None is $\frac43$, so the rule blows up the point.

*The step to $N_1$.* At the origin of the chart of $y_0$ put $y_1 \mapsto y_0 y_1$, $y_2 \mapsto y_0 y_2$, $z \mapsto y_0 z$, so that $u$ becomes $U = 1 + y_0 y_2$ and $E(N_1) = \{0\}$. A monomial $(a, b, c)$ of $a_i$ goes to $(a + b + c - i, b, c)$. Since $(2 + y_0 y_2)^2 = 1 + y_0 y_2 + y_0^2 y_2^2$,
$$a_2 = y_0^5 y_1 U^2, \quad a_3 = y_0 y_1^3 y_2 + 2 y_0^2 y_1^3 y_2^2 + 2 y_0^5 y_1^2 U^2, \quad a_5 = y_0^2 y_1^6 U^4 - y_0^5 y_1^4 U^2,$$
$$a_6 = y_0^2 y_1^6 y_2^2 (1 + y_0 y_2 + y_0^2 y_2^2) + y_0^5 y_1^5 U^2 - y_0^3 y_1^7 y_2 U^3 .$$

- $(1,1,1)$: $t = \frac85$ by $(2,6,0)$ in $a_5$ (i, ii). The other terms give $3$, $\frac53$, $\frac73$, $\frac73$, $\frac95$, $\frac53$, $\frac53$ and $\frac{11}6$. So $\delta(N_1) = \frac85$.
- $e_0$: $t = \frac13$ by $a_3$ and $a_6$ (i); $a_5$ gives $\frac25$. $e_1$: $t = \frac12$ by $a_2$ (i, ii). $e_2$: $t = 0$ by $a_2$ (ii).
- $\mathbb 1_{01}$: $t = \frac43$ by $a_3$ and $a_6$ (i). $\mathbb 1_{02}$: $t = \frac25$ by $a_5$ (i, ii). $\mathbb 1_{12}$: $t = \frac12$ by $a_2$ (i, ii).

So $\omega(N_1) = \frac85 - \frac13 = \frac{19}{15}$. No $\mu$ is at least $1$, the surfaces have $\omega(\eta) \le \frac12$, and the curves have $\omega(\eta_{01}) = \frac43 - \frac13 = 1$, $\omega(\eta_{02}) = \frac25 - \frac13 = \frac1{15}$ and $\omega(\eta_{12}) = \frac12$. So the rule blows up the point.

*The step to $N_2$.* At the origin of the chart of $y_2$ put $y_0 \mapsto y_2 y_0$, $y_1 \mapsto y_2 y_1$, $z \mapsto y_2 z$. A monomial $(a, b, c)$ of $a_i$ goes to $(a, b, a + b + c - i)$, and $U$ becomes $V = 1 + y_0 y_2^2$. The strict transform of $V(y_0)$ passes through the origin, so $E(N_2) = \{0, 2\}$. Then
$$a_2 = y_0^5 y_1 y_2^4 V^2, \quad a_3 = y_0 y_1^3 y_2^2 + 2 y_0^2 y_1^3 y_2^4 + 2 y_0^5 y_1^2 y_2^4 V^2, \quad a_5 = y_0^2 y_1^6 y_2^3 V^4 - y_0^5 y_1^4 y_2^4 V^2,$$
$$a_6 = y_0^2 y_1^6 y_2^4 (1 + y_0 y_2^2 + y_0^2 y_2^4) + y_0^5 y_1^5 y_2^4 V^2 - y_0^3 y_1^7 y_2^5 V^3 .$$

- $(1,1,1)$: $t = 2$ by $(1,3,2)$ in $a_3$ and $(2,6,4)$ in $a_6$. The rigid $a_2$ and $a_5$ give $5$, $\frac{11}5$ and $\frac{13}5$. Here $\frac12 \operatorname{in}(a_3) = 2 y_0 y_1^3 y_2^2$ is not a cube (iii). So $\delta(N_2) = 2$.
- $e_0$: $t = \frac13$ by $a_3$ and $a_6$ (i). $e_1$: $t = \frac12$ by $a_2$ (i, ii). $e_2$: $t = \frac35$ by $(2,6,3)$ in $a_5$ (i, ii); the other coefficients give $2$, $\frac23$ and $\frac23$.
- $\mathbb 1_{01}$: $t = \frac43$ by $a_3$ and $a_6$ (i). $\mathbb 1_{02}$: $t = 1$, reached by $a_3$, by $(2,6,3)$ in $a_5$ and by $(2,6,4)$ in $a_6$; the rigid $a_5$ reaches it (ii). $\mathbb 1_{12}$: $t = \frac32$ by $(5,5,4)$ in $a_6$ (i); $a_2$ gives $\frac52$, $a_3$ gives $\frac53$, $a_5$ gives $\frac85$ by $(5,4,4)$, and the other terms of $a_6$ give $\frac53$ and $2$.

So $\mu(N_2) = (\frac13, \frac12, \frac35)$ and $\omega(N_2) = 2 - \frac13 - \frac35 = \frac{16}{15}$. No $\mu$ is at least $1$, the free surface has $\omega(\eta) = \frac12$, and the curves have $\omega(\eta_{01}) = \frac43 - \frac13 = 1$, $\omega(\eta_{02}) = 1 - \frac13 - \frac35 = \frac1{15}$ and $\omega(\eta_{12}) = \frac32 - \frac35 = \frac9{10}$. None is $\frac{16}{15}$, so the rule blows up the point.

*The step to $N_3$.* In the chart of $y_0$ at $y_1' = 0$, $y_2' = \lambda'$ put $y_1 = y_0 w_1$, $y_2 = y_0 v$ with $v = \lambda' + w_2$, and $z = y_0 z'$. Then $j = 0$ and $K = \{2\}$. A monomial $(a, b, c)$ of $a_i$ goes to $y_0^{a + b + c - i} w_1^b v^c$, and $V$ becomes $U_3 = 1 + y_0^3 v^2$. The strict transform of $V(y_2)$ is $V(v)$, which does not pass through $N_3$, so $E(N_3) = \{0\}$. Then
$$b_2 = y_0^8 w_1 v^4 U_3^2, \quad b_3 = y_0^3 w_1^3 v^2 + 2 y_0^6 w_1^3 v^4 + 2 y_0^8 w_1^2 v^4 U_3^2, \quad b_5 = y_0^6 w_1^6 v^3 U_3^4 - y_0^8 w_1^4 v^4 U_3^2,$$
$$b_6 = y_0^6 w_1^6 v^4 (1 + y_0^3 v^2 + y_0^6 v^4) + y_0^8 w_1^5 v^4 U_3^2 - y_0^9 w_1^7 v^5 U_3^3 .$$
For $(1,1,1)$ the slope of $z'$ is $2$, reached by $b_3$ and the first term of $b_6$, and $b_2$, $b_5$ give $\frac92$ and $\frac{12}5$. Since $\lambda'^2 = 1$, the part of level $2$ is $Z^6 + y_0^3 w_1^3 Z^3 + y_0^6 w_1^6 = (Z + 2 y_0 w_1)^6$, because $2 (2 y_0 w_1)^3 = y_0^3 w_1^3$. So the vertex of $z'$ for $(1,1,1)$ is solvable. Take the coordinate $Z = z' + 2 y_0 w_1$, that is, (T) with $c = y_0 w_1$. Then (T) gives
$$a_3^{(c)} = y_0^3 w_1^3 (v^2 - 1) + 2 y_0^6 w_1^3 v^4 + 2 y_0^8 w_1^2 v^4 U_3^2 + y_0^9 w_1^2 v^4 U_3^2, \qquad a_5^{(c)} = b_5 + y_0^{11} w_1^4 v^4 U_3^2,$$
$$a_6^{(c)} = y_0^6 w_1^6 (v^2 - 1)^2 + y_0^9 w_1^6 v^4 (v^2 - 1) + y_0^{12} w_1^6 v^8 + y_0^8 w_1^5 v^4 U_3^2 + R_6,$$
where $R_6 = - y_0^9 w_1^7 v^5 U_3^3 + y_0^7 w_1^7 v^3 U_3^4 - y_0^9 w_1^5 v^4 U_3^2 + 2 y_0^{11} w_1^5 v^4 U_3^2 + y_0^{12} w_1^5 v^4 U_3^2$ collects $c\, b_5$, the rest of $c^3 b_3$ and $c^4 b_2$. Here the terms with $w_1^6$ come from $b_6$, from $c^3 b_3$ and from $c^6$, and $v^4 + v^2 + 1 = (v^2 - 1)^2$. Also $v^2 - 1 = 2\lambda' w_2 + w_2^2$ has a term $w_2$ with a nonzero coefficient.

- $(1,1,1)$: $a_2^{(c)} = b_2$ gives $\frac92$. $a_3^{(c)}$ has the order $7$, by $2\lambda' y_0^3 w_1^3 w_2$, so it gives $\frac73$. $a_5^{(c)}$ has the order $12$ and gives $\frac{12}5$. In $a_6^{(c)}$ the first term has the order $14$, the second and third at least $16$, the terms of $R_6$ at least $14$, and the monomial $y_0^8 w_1^5$ has the order $13$. It is the only monomial of order $13$. So $t = \frac{13}6$ (i), and $\delta(N_3) = \frac{13}6$.
- $e_0$: $t = 1$ by $a_3^{(c)}$ and the first term of $a_6^{(c)}$; $a_5^{(c)}$ gives $\frac65$, $a_2^{(c)}$ gives $4$, and the other terms of $a_6^{(c)}$ give at least $\frac76$. Here $\frac12 \operatorname{in}_{e_0}(a_3^{(c)}) = 2 y_0^3 w_1^3 (v^2 - 1)$ has the $w_2$-exponent $1$, so it is not a cube (iii). So $\mu_0(N_3) = 1$.
- The other weights: $e_1$ gives $\frac12$ and $\mathbb 1_{12}$ gives $\frac12$ by $b_2$ (i, ii), $e_2$ gives $0$ by $b_2$ (ii), $\mathbb 1_{01}$ gives $2$ by $a_3^{(c)}$ and $a_6^{(c)}$ (iii), and $\mathbb 1_{02}$ gives $\frac76$ by $y_0^7 w_1^7 v^3 U_3^4$ (i).

So $\omega(N_3) = \frac{13}6 - 1 = \frac76 > \frac{16}{15}$, and the step $N_2 \to N_3$ is a rise. Since the vertex of $z'$ for $(1,1,1)$ is solvable, it is a $(1,1,1)$ rise. At each point before $N_3$ exactly one center is $\omega$-constant, or exactly one divisorial center is chosen, so no tie-break is used. $\square$

### The centers and the coordinates

The proof of Theorem 3.44.6 uses the chart coordinates. Definition 4.4.5 allows any base coordinates adapted to $E$, so this is enough for the refutation. But the centers of the rule depend on the free coordinates, and a rise of Definition 3.30.16 depends on the prepared coordinate. The next two propositions show that the branch and both rises are the same for every such choice.

**Proposition 3.44.7 (the free coordinates and the tie-breaks).** Fix one of the points of Theorem 3.44.6. For every choice of base coordinates adapted to $E$ and of a simultaneously prepared coordinate, the rule takes the same center: the point at $\xi_0$, $N_0$, $N_1$ and $N_2$, and the surface $V(z, y_0)$ at $N$ and $N_3$. So the branch of Theorem 3.44.6 is a sequence of Rule 61.9' for each choice of the free coordinates at each point and for each tie-break. [P]

Lean: none yet

*Proof.* A change of base coordinates adapted to $E$ does not change $R$, $f$ or $z$. It keeps each $x_k$, $k \in E$, up to a unit. So it keeps the order and the orders along $V(x_k)$, $k \in E$, and hence $\delta$, the $\mu_k$ for $k \in E$ and $\omega$. Only the free surfaces and the curves change. Every new coordinate is $z + c$, and $a_2^{(c)} = a_2$ by (T). Below, $C$ is a curve, $v_C$ is the order along it, which is a valuation, and $\delta(\mathbb 1_C) = \sup_c \min_i v_C(a_i^{(c)})/i$. The values $\min_i v_C(a_i^{(c)})/i$ lie in $\frac1{60} \mathbb Z$, so a supremum that is at least a given value is reached by some $c$.

*Free surfaces.* At $\xi_0$, $N_0$, $N_1$ and $N_2$, $a_2$ is a unit times a monomial with the exponent $1$ at $x_1$ or $y_1$ and with no other free variable. A free coordinate $\varphi$ is part of a regular system of parameters with the coordinates of $E$. So $v_\varphi$ is $0$ on these coordinates and at most $1$ on $x_1$ or $y_1$. Hence $v_\varphi(a_2) \le 1$, and $\mu_\varphi \le \frac12$. So no divisorial step takes a free index, and a free surface has $\omega(\eta) \le \frac12$, which is less than $\omega$ at these four points. A surface $V(z, x_k)$ with $k \in E$ has $\omega(\eta) = 0 < \omega$. So no surface is $\omega$-constant.

*At $\xi_0$*, with $E = \{0, 2\}$ and the free $x_1$. The curve $V(x_0, x_2)$ does not depend on the free coordinate. A new coordinate curve with $0 \in S$ is $C = V(x_0, x_1 - g(x_2))$ with $g \in x_2 k[[x_2]]$, by the Weierstrass preparation. If $g \ne 0$, then $v_C(x_0) = 1$ and $v_C(x_1) = v_C(x_2) = 0$. So $v_C(a_5) = 1$, and $v_C(a_2 c^3) \ge 7$, so $v_C(a_5^{(c)}) = 1$ for each $c$, and $\delta(\mathbb 1_C) \le \frac15$. Then $\omega(\eta_C) \le \frac15 - \frac15 = 0$. A new curve with $2 \in S$ is $C = V(x_2, x_1 - g(x_0))$. If $g \ne 0$, then $v_C(a_2) = 2$, so $\delta(\mathbb 1_C) \le 1$ and $\omega(\eta_C) \le 1 - \frac12 = \frac12$. Neither is $\frac{13}{10}$.

*At $N_0$*, with $E = \{0\}$, $\omega = \frac43$ and $\mu_0 = 0$. A curve $C$ that is not in $V(y_0)$ has $v_C(y_0) = 0$, so $v_C(a_2) = v_C(y_1) \le 1$, $\delta(\mathbb 1_C) \le \frac12$ and $\omega(\eta_C) \le \frac12$. A curve $C = V(y_0, \psi)$ has $\omega(\eta_C) = \delta(\mathbb 1_C)$. Suppose that $\delta(\mathbb 1_C) \ge \frac43$. Then $v_C(a_3^{(c)}) \ge 4$ for some $c$. Modulo $y_0$, (T) gives $a_3^{(c)} \equiv y_1^3 y_2 + 2 y_1^3 y_2^2 + 2 \bar c^3 =: \bar R$ in $k[[y_1, y_2]]$, and $\bar R \in (\bar\psi)^4$. Then $\partial \bar R / \partial y_2 = y_1^3 (1 + y_2)$ lies in $(\bar\psi)^3$, since the derivative of $\bar c^3$ is $0$ in characteristic $3$. The element $\bar\psi$ is prime, so $\bar\psi$ is $y_1$ times a unit, and $C = V(y_0, y_1)$. But $\delta(\mathbb 1_{01}) = 1 < \frac43$. So no curve is $\omega$-constant.

*At $N_1$*, with $E = \{0\}$, $\omega = \frac{19}{15}$ and $\mu_0 = \frac13$. A curve not in $V(y_0)$ has $\omega(\eta_C) \le \frac12$ as above. A curve $C = V(y_0, \psi)$ is $\omega$-constant only if $\delta(\mathbb 1_C) = \frac85$, and this needs $v_C(a_5^{(c)}) \ge 8$ for some $c$. By (T), $a_5^{(c)} = y_0^2 (y_1^6 U^4 + y_0^3 X)$ for some $X$. Since $v_C(y_0) = 1$, this gives $y_1^6 \in (\bar\psi)^6$ modulo $y_0$, so $C = V(y_0, y_1)$, with $\delta(\mathbb 1_{01}) = \frac43 \ne \frac85$.

*At $N_2$*, with $E = \{0, 2\}$ and the free $y_1$. The curve $V(y_0, y_2)$ does not change. For $C = V(y_0, y_1 - g(y_2))$ with $g \ne 0$, the term $y_0^2 y_1^6 y_2^3 V^4$ of $a_5$ has $v_C = 2$, and the other terms of $a_5^{(c)}$ have $v_C \ge 5$. So $\delta(\mathbb 1_C) \le \frac25$ and $\omega(\eta_C) \le \frac25 - \frac13 = \frac1{15}$. For $C = V(y_2, y_1 - g(y_0))$ with $g \ne 0$, the same term has $v_C = 3$ and the others have $v_C \ge 4$. So $\delta(\mathbb 1_C) \le \frac35$ and $\omega(\eta_C) \le 0$. Neither is $\frac{16}{15}$.

*At $N$ and $N_3$.* The value $\mu_0 = 1$ does not depend on the coordinates, and $0 \in E$, so Definition 4.4.5 (1) takes $V(z, y_0)$ first. If $z$ and $z + c$ are simultaneously prepared, then $y_0 \mid c$ by Corollary 3.44.2 (2), so $V(z, y_0) = V(z + c, y_0)$.

At the other four points no $\mu$ is at least $1$ and $\omega > 0$, so the rule takes a main step. No surface and no curve is $\omega$-constant, so the center is the point. The points of the branch are points of the exceptional divisors, and they do not depend on the coordinates. $\square$

A second program checked this proposition on a sample. At each point it applied $318$ changes of one free coordinate and $936$ changes of two, by polynomials of degree at most $3$, prepared the coordinate again and applied the rule. No center and no value of $\omega$ changed [C].

**Proposition 3.44.8 (every prepared coordinate).** Let $\tilde z$ be a simultaneously prepared coordinate at $\xi_0$, and let $\tilde z_1 = \tilde z / x_0$ be its transform. Then $N$ is the point $\tilde z_1 = 0$ of the chart, and the vertex of $\tilde z_1$ for $(1,1,1)$ is solvable. The same holds for a simultaneously prepared coordinate at $N_2$ and the step to $N_3$. So both rises of Theorem 3.44.6 are $(1,1,1)$ rises for each choice of the prepared coordinate. [P]

Lean: none yet

*Proof.* Write $\tilde z = z + c$. By Corollary 3.44.2 (2), $\operatorname{ord} c \ge 2$, and $\mu_0 = \frac15 > 0$ and $\mu_2 = \frac12 > 0$ give $x_0 x_2 \mid c$. Write $c = x_0 x_2 d$. In the chart, $c / x_0 = y_0 u\, d(y_0, y_0 y_1, y_0 u)$, and a monomial $x^\beta$ of $d$ gives $y_0^{1 + |\beta|} y_1^{\beta_1} u^{1 + \beta_2}$. So $y_0$ divides $c' = c / x_0$, the point $\tilde z_1 = z_1 + c' = 0$ is $N$, and the coefficients of $f$ in $\tilde z_1$ are those of $z_1$ translated by $-c'$. The part of order $1$ of $c'$ is $d(0)\, y_0$. If $d(0) = 0$, the part of order $2$ is $\kappa y_0^2$ for some $\kappa \in \mathbb F_3$, because it comes from the monomials $x_0$ and $x_2$ of $d$. Let $s'$ be the order of $c'$, and recall that the vertex of $z_1$ has the slope $2$ and the part $(Z + y_0 y_1)^6$. If $s' = 1$, Lemma 3.44.1 (1) gives the part $(Z - d(0) y_0)^6$ of level $1$, which is solvable. If $s' = 2$, Lemma 3.44.1 (3) gives the part $(Z + y_0 y_1 - \kappa y_0^2)^6$ with $\kappa \ne 0$, which is solvable, since $y_0 y_1 - \kappa y_0^2 \ne 0$. If $s' > 2$, Lemma 3.44.1 (2) keeps the part $(Z + y_0 y_1)^6$. At $N_2$ the same argument works: $\mu_0 = \frac13$ and $\mu_2 = \frac35$ give $y_0 y_2 \mid c$, $c / y_0 = y_0 v\, d(y_0, y_0 w_1, y_0 v)$, its part of order $2$ is a multiple of $y_0^2$ when $d(0) = 0$, and the root $2 y_0 w_1$ is not a multiple of $y_0^2$. $\square$

**Remark 3.44.9 (the root point $x_2' = 2$).** At $\xi_0$ the chart of $x_0$ has the second rational point $x_1' = 0$, $x_2' = \lambda$ with $\lambda = 2$. At this point $u = \lambda + y_2$, and the solving form is again $y_0 y_1$, since $\lambda^2 = 1$. After the translation, the monomial $(7, 7, 0)$ of $a_6$ has the coefficient $\lambda^3 - \lambda^4 = \lambda^3 (1 - \lambda)$: the term $\lambda^3$ is the image of $G_1$, and $-\lambda^4$ is $c\, b_5$. So the cancellation of Theorem 3.44.6 happens only for $\lambda = 1$. For $\lambda = 2$ the same computation as in the proof gives $\delta = \frac73$ (the monomial $(7,7,0)$ also has the slope $\frac73$), $\mu_0 = 1$ and $\omega = \frac43$, so the first step is again a $(1,1,1)$ rise [P]. On that branch the second program gives $\delta(N_1) = \frac32$, $\omega(N_2) = \frac76$, and gap $0$ at the step from $N_2$, which does not rise [C]. With $2P$ in place of $P$ the coefficient is $\lambda^3 (1 - 2\lambda)$, and with $2G_1$ in place of $G_1$ it is $\lambda^3 (2 - \lambda)$. Both are $0$ at $\lambda = 2$ [P], and for these germs the two rises occur at $\lambda = 2$ [C].

### What the shadow shows

**Proposition 3.44.10 (the shadow of the two rises).** Let $f = W$, $\lambda = 1$ and $\lambda' \in \mathbb F_3^*$.

1. At the step $\xi_0 \to N$: $\sigma = \frac{12}5$, reached by the image $y_0^6 y_1^6$ of $P$, $\delta' = \frac73$ and $\tau = \tau_{\mathrm{pt}} = \frac{23}{10}$. So the gap is $\frac1{10}$, and $\omega(N) - \omega(\xi_0) = \delta' - \tau = \frac1{30}$.
2. At the step $N_2 \to N_3$: $\sigma = \delta' = \frac{13}6$, reached only by $y_0^8 w_1^5$, and $\tau = \tau_{\mathrm{pt}} = \frac{31}{15}$. So the gap is $\frac1{10} = \omega(N_3) - \omega(N_2)$. The monomial $y_0^8 w_1^5$ is the image of $(12, 5, 0)$ at $N$, that is, of the term $c^4 b_2$ of the first translation.
3. At $N$, after the translation, the $F$-part is $F_N = y_0^3 y_1^3 (2 y_2 + y_2^2)$. It lies in the ideal $(y_2)$ of the shadow plane of the first rise, so it has no shadow there.
4. In the coordinates of $N$, the shadow plane of the step $N_2 \to N_3$ is the cusp $y_2^2 = \lambda' y_0^3$. On this plane the $F$-part comes back: the part of level $2$ of $f$ at $N_2$, restricted to the plane, is a sixth power $(Z + 2 t_0 t_1)^6$, with a solving form of order $2 = \delta(N_2)$. [P]

Lean: none yet

*Proof.* (1) Restrict the coefficients of $z_1$ at $N$ to $y_2 = 0$, so that $u = 1$, and translate by $c = -y_0 y_1$ with (T). This gives $\bar a_2 = y_0^8 y_1$, $\bar a_3 = -y_0^9 y_1^2$, $\bar a_5 = y_0^6 y_1^6 - y_0^{11} y_1^4$ and $\bar a_6 = y_0^{12} y_1^5$, with the slopes $\frac92$, $\frac{11}3$, $\frac{12}5$ and $\frac{17}6$. The least slope $\frac{12}5$ is not an integer (i), so Lemma 3.44.1 in two variables gives $\sigma = \frac{12}5$. Theorem 3.44.6 gives $\delta' = \frac73$, $\tau = \frac{13}{10} + \mu_0(N) = \frac{23}{10}$, and $M = \mu_0 + \mu_2 = \frac7{10}$ gives $\tau_{\mathrm{pt}} = 3 - \frac7{10} = \frac{23}{10}$.

(2) Restrict the coefficients $a_i^{(c)}$ at $N_3$ of the proof of Theorem 3.44.6 to $w_2 = 0$, so that $v = \lambda'$ and $v^2 - 1 = 0$. The terms with the factor $v^2 - 1$ vanish. What is left has the slopes $\frac92$ for $a_2$, $3$ for $a_3$ (order $9$), $\frac{12}5$ for $a_5$, and $\frac{13}6$ for $a_6$, by $y_0^8 w_1^5$ alone, since $y_0^{12} w_1^6$ and the terms of $R_6$ have the order at least $14$. So $\sigma = \frac{13}6$ (i). Here $\tau = \frac{16}{15} + \mu_0(N_3) = \frac{31}{15}$, and $M = \frac13 + \frac35 = \frac{14}{15}$ gives $\tau_{\mathrm{pt}} = 3 - \frac{14}{15} = \frac{31}{15}$. The monomial $(12, 5, 0)$ goes to $(6, 5, 0)$ at $N_0$, $(5, 5, 0)$ at $N_1$, $(5, 5, 4)$ at $N_2$ and $y_0^8 w_1^5$ at $N_3$, by the monomial maps of the proof.

(3) is the formula for $F_N$ in the proof of Theorem 3.44.6.

(4) We use new letters at each point. At $N_1$ the coordinates $s_0, s_1, s_2$ satisfy $y_0 = s_0$, $y_1 = s_0 s_1$, $y_2 = s_0 s_2$. At $N_2$ the coordinates $t_0, t_1, t_2$ satisfy $s_0 = t_0 t_2$, $s_1 = t_1 t_2$, $s_2 = t_2$. So $y_0 = t_0 t_2$, $y_1 = t_0 t_1 t_2^2$ and $y_2 = t_0 t_2^2$. The shadow plane of the next step is $t_2 = \lambda' t_0$. On it $y_0 = \lambda' t_0^2$ and $y_2 = \lambda'^2 t_0^3$, so $y_2^2 = \lambda'^4 t_0^6 = \lambda' y_0^3$. The monomials $(3, 3, 1)$ and $(3, 3, 2)$ of $a_3$ at $N$, with the coefficients $1$ and $2$, go to $(0,3,1)$ and $(0,3,2)$ at $N_0$, to $(1,3,1)$ and $(2,3,2)$ at $N_1$, and to $(1,3,2)$ and $(2,3,4)$ at $N_2$. So the leading monomial $t_0 t_1^3 t_2^2$ of $a_3$ at $N_2$ has the coefficient $1 = 2 \cdot 2$, where one factor $2$ is the factor of $a_3 = 2F$. On the plane it becomes $\lambda'^2 t_0^3 t_1^3 = t_0^3 t_1^3$, and the leading monomial $t_0^2 t_1^6 t_2^4$ of $a_6$ becomes $t_0^6 t_1^6$. So the restricted part of level $2$ is $Z^6 + t_0^3 t_1^3 Z^3 + t_0^6 t_1^6 = (Z + 2 t_0 t_1)^6$. $\square$

So a rise uses up the $F$-part only on its own plane. Two chart origins, $N_0 \to N_1 \to N_2$, map a cusp at $N$ to a plane at $N_2$, and the $F$-part comes back on that plane. An invariant that records the plane of the rise does not see the cusp. This is the first place where the plan of the Motivation fails. The second place is the threshold, which the next proposition treats.

**Proposition 3.44.11 (the two roles of $G_1$ in Example 3.34.10).** Let $f = Q_1 = Q + G_1$, the germ of Example 3.34.10, with $\lambda = 1$, and take the points of the same charts as in Theorem 3.44.6.

1. At $N$ the image of $G_1$ is $y_0^7 y_1^7 u^3$, with the shadow $(7,7,0)$. At $N_1$ it gives $(2, 7, 0)$ in $a_6$, with the slope $\frac32$. So $\delta(N_1) = \frac32$, $\mu_2(N_2) = \frac12$, $\omega(N_2) = \frac76$, and the candidate step $N_2 \to N_3$ has $\tau_{\mathrm{pt}} = \frac{13}6$. [P]
2. At $N_2$ the image of $G_1$ is $(2, 7, 3)$, and over $N_2$ it has the shadow $y_0^6 w_1^7$, with the slope $\frac{13}6 = \tau_{\mathrm{pt}}$. [P]
3. The step $N_2 \to N_3$ has $\sigma = \delta' = \tau = \frac{13}6$, so the gap is $0$, $\omega(N_3) = \frac76 = \omega(N_2)$, and the step is not a rise, for $\lambda' = 1$ and $\lambda' = 2$. [C]

Lean: none yet

*Proof.* (1) For $Q_1$, $a_5 = 0$ and $a_6 = F^2 + G + G_1$ with $G = x_0^2 x_1^4 x_2^{15}$. At $N$ the solving form is $y_0 y_1$ as in the proof of Theorem 3.44.6, and (T) with $c = -y_0 y_1$ gives
$$a_2 = y_0^8 y_1 u^2, \quad a_3 = 2F_N - y_0^9 y_1^2 u^2, \quad a_5 = -y_0^{11} y_1^4 u^2, \quad a_6 = F_N^2 + y_0^{12} y_1^5 u^2 + y_0^7 y_1^7 u^3 + y_0^{15} y_1^4 u^{15}.$$
Here no term $c\, b_5$ cancels $(7,7,0)$. A monomial $(a, b, c)$ of $a_i$ at $N$ has the slope $s_1 = (a + 2b + 2c - 2i)/i$ at $N_1$ (Section 3.34). The leading monomials give: $(8,1,0)$ in $a_2$, $s_1 = 3$; $(3,3,1)$ and $(3,3,2)$ in $a_3$, $\frac53$ and $\frac73$; $(9,2,0)$ in $a_3$, $\frac73$; $(11,4,0)$ in $a_5$, $\frac95$; $(6,6,2)$ in $a_6$, $\frac53$; $(12,5,0)$, $\frac53$; $(7,7,0)$, $\frac32$; and $(15,4,0)$, the image of $G$, $\frac{11}6$, at the point $(7,4,0)$ of $N_1$. The terms with a higher power of $y_2$ have larger slopes. The monomial maps $N \to N_0 \to N_1$ are injective, so $(2,7,0)$ is the only monomial of slope $\frac32$ at $N_1$, and $\frac32 \notin \mathbb Z$ (i). So $\delta(N_1) = \frac32$. At $N_2$ Lemma 3.34.7 gives the slope $\delta(N_1) - 1 = \frac12$ for $e_2$, which is not an integer (i), so $\mu_2(N_2) = \frac12$. The image $(2,7,3)$ of $G_1$ at $N_2$ lies on the face of slope $2$ for $(1,1,1)$, but $\frac12 \operatorname{in}(a_3) = 2 y_0 y_1^3 y_2^2$ is still not a cube, so $\delta(N_2) = 2$ (iii). The weight $e_0$ gives $\frac13$ by $a_3$ (i). So $\omega(N_2) = 2 - \frac13 - \frac12 = \frac76$, and $\tau_{\mathrm{pt}} = 3 - \frac13 - \frac12 = \frac{13}6$.

(2) The monomial $(2,7,0)$ at $N_1$ goes to $(2,7,3)$ at $N_2$. Over $N_2$ a monomial $(a, b, c)$ of $a_i$ goes to $y_0^{a + b + c - i} w_1^b v^c$, so its shadow is $y_0^{a + b + c - i} w_1^b$. For $(2,7,3)$ and $i = 6$ this is $y_0^6 w_1^7$, with the slope $\frac{13}6$.

(3) is a computation of research note 113, confirmed by the second program of research note 113a. $\square$

**Remark 3.44.12 (what the monomial $P$ does).** In $Q_1$ the term that lowers $\delta(N_1)$, and so gives the threshold, and the term that blocks the rise over $N_2$ are the same monomial $G_1$. In $W$ the monomial $P$ separates the two roles. At $\xi_0$ it lowers $\mu_0$ from $\frac13$ to $\frac15$. At $N$ its cross term $c\, b_5$ cancels the shadow $(7,7,0)$ of $G_1$ (Theorem 3.44.6). What is left of $G_1$ is $-y_0^7 y_1^7 y_2 u^3$, with the image $y_0^9 w_1^7$ of slope $\frac83$ over $N_2$. At $N_1$ and $N_2$ the image of $P$, $(2,6,0)$ and then $(2,6,3)$ in $a_5$, takes over the first role of $G_1$: it gives $\delta(N_1) = \frac85$ and $\mu_2(N_2) = \frac35$, and so the threshold $\tau = \frac{31}{15}$. Its own shadow over $N_2$ is $y_0^6 w_1^6$, of slope $\frac{12}5 > \frac{31}{15}$. In the terms of Proposition 3.34.8 (1), the image of $P$ has $s_1 + s_3 = \frac85 + \frac{12}5 = 4 > \frac{11}3$, while $G_1$ in $Q_1$ has $s_1 + s_3 = \frac32 + \frac{13}6 = \frac{11}3$, with equality. All this is [P] by the proofs above.

$G_1$ is still needed at $\xi_0$. Without $G_1$ the weight $e_2$ has $t = \frac23$, by $a_3$ and $F^2$ (i), so $\mu = (\frac15, \frac12, \frac23)$ and $\omega(\xi_0) = 2 - \frac15 - \frac23 = \frac{17}{15}$. The curve $V(z, x_0, x_1)$ has $\delta(\mathbb 1_{01}) = \frac43$ (i) and $\omega(\eta_{01}) = \frac43 - \frac15 = \frac{17}{15}$, so it is $\omega$-constant. It is permissible, because each $a_i$ lies in $(x_0, x_1)^i$, so $f$ has the multiplicity $6$ along it. The other curves have $\omega(\eta_{02}) = \frac2{15}$ and $\omega(\eta_{12}) = \frac56$, and no $\mu$ is at least $1$. So in the given coordinates the rule takes the curve $V(z, x_0, x_1)$ at $\xi_0$, and the branch of Theorem 3.44.6 does not start [P].

**Remark 3.44.13 (agreement with the proved results).** Theorem 3.44.6 agrees with all the proved results of Sections 3.34 to 3.42.

- Theorem 3.40.6: before both rises $\delta = 2 \in \mathbb Z$, and the lifts of the two solving forms to the point before the step, $x_0 \cdot y_0 y_1 = x_0 x_1$ and $y_0 \cdot 2 y_0 w_1 = 2 y_0 y_1$, have the order exactly $2$.
- Corollary 3.40.7: $\delta(N_3) = \frac{13}6 \notin \mathbb Z$, so no step from $N_3$ rises. A third rise on this branch needs a later climb back to an integer $\delta$.
- Theorem 3.38.4: the first rise is $\frac1{30} \le \mu_2(\xi_0) = \frac12$, and the second rise is $\frac1{10} \le \mu_2(N_2) = \frac35$. Both have $K \cap E = \{2\}$.
- Corollary 3.42.8: the first rise goes from $\delta = 2$ to $\delta' = \frac73 \in (2, 3)$, one divisorial step follows at $j = 0$, the branch goes down to $\delta = \frac43$ and climbs back to $\delta = 2$ at $N_2$, with $2 \in K \cap E$ and $\mu_2 > 0$. So the branch has exactly the shape that Corollary 3.42.8 allows.
- Proposition 3.34.8: $\mu_2(N_2) = \delta(N_1) - 1$ holds, with $\frac35 = \frac85 - 1$. Here $\delta(N_1) = \frac85 < \frac53$, so $W$ is in case (3). But $W$ is not $Q$ plus one monomial: it differs from $Q$ by $-G$, $+Pz$ and $+G_1$. So the computation of Proposition 3.34.8 (3) does not cover $W$, and it stays correct.
- Remark 3.42.10: the slope data do not separate a germ with two rises from the known germs. Theorem 3.44.6 is such a germ. The point $N_2$ of $W$ and the point $N_2$ of $Q_1$ both have $\delta = 2$ and $E = \{0, 2\}$, but only the first rises.

### What the computer shows

**Proposition 3.44.14 (checks by computation).** The following are exact computations over $\mathbb F_3$ [C]. The rule trees are searched with all tie-breaks, all $\mathbb F_3$-rational points of multiplicity $6$ and all $\nu$, with the germs counted up to the scaling of Lemma 3.34.1, and, in the chart of $x_j$, only at the points with $\lambda_k = 0$ for $k < j$ (the convention of Proposition 3.42.11). Each node carries a phase: no rise yet on its path, one rise, or two or more. A search is complete if it stops at no node limit, no time limit and no size limit. Items 1 to 3 come from one program, the one of research note 113. Items 4 and 5 were computed again by the second program of research note 113a, written from the definitions.

1. *The trees of the germs with two rises.* The complete tree of $W$ has 2103 nodes. It has 8 rise edges in phase 0, 2 in phase 1, and no rise among the 4 edges tested in phase 2. The two second rises are the steps $N_2 \to N_3$ of Theorem 3.44.6 with $\lambda' = 1$ and $\lambda' = 2$, both at depth 4. So no branch of $W$ has three rises. The germ $Q_1 + P z$ has the same branch: its complete tree has 2620 nodes, 10 rise edges in phase 0, 2 in phase 1 and none in phase 2. The germ $Q_1 + 2 x_0^{12} x_1^6 x_2^{16} z + 2 x_0^2 x_1^5 x_2^2 z^2$ gives the same result, with 2356 nodes.
2. *The shadow test on the known rises.* The test is applied to every edge with $K \cap E \ne \emptyset$ and $\nu = 0$:

| germ | complete | nodes | tested, phase 0 | pass, phase 0 | rises, phase 0 | tested, phase 1 | pass, phase 1 |
|---|---|---|---|---|---|---|---|
| Example 3.40.10 | yes | 26 | 10 | 7 | 1 | 0 | 0 |
| Theorem 4.4.8, $p = 3$ | yes | 318 | 130 | 2 | 2 | 12 | 0 |
| Theorem 4.4.7, $p = 3$ | yes | 157 | 60 | 2 | 2 | 0 | 0 |
| $Q$ | yes | 525 | 164 | 2 | 2 | 12 | 0 |
| $Q + x_0^3 x_1^7 x_2^3$ (Example 3.34.10) | one node at the size limit | 1866 | 438 | 8 | 8 | 40 | 0 |
| $Q + x_0^2 x_1^8 x_2^3$ | yes | 1828 | 436 | 8 | 8 | 28 | 0 |
| $Q + x_0^3 x_1^8 x_2^3$ | yes | 2220 | 438 | 8 | 8 | 40 | 0 |
| Example 3.38.8 | yes | 4167 | 1302 | 4 | 4 | 8 | 0 |

No edge has $\delta' > \sigma$, and no rise fails the test, as Proposition 3.44.4 and Corollary 3.44.5 say. For seven of the germs the edges that pass in phase 0 are exactly the rises. For Example 3.40.10 seven edges pass and one rises, so the test is not sufficient for a rise. In every run the count with $\tau_{\mathrm{pt}}$ in place of $\tau$ is the same.

3. *Perturbations of $Q_1$.* Random monomials $c\, x^\alpha z^{6 - i}$ with $1 \le i \le 6$, $\alpha \in [0, 24]^3$, $|\alpha| \ge 2i$ and $c \in \{1, 2\}$ are added to $Q_1$, one or two at a time, and the branch of Theorem 3.44.6 is evaluated for $\lambda, \lambda' \in \{1, 2\}$, for 560 seconds per seed:

| seed | monomials added | valid branches | gap $0$ | gap $< 0$ | gap $\frac1{10}$, second rise |
|---|---|---|---|---|---|
| 1 | 1 | 23827 | 23643 | 184 | 0 |
| 2 | 1 | 24179 | 23987 | 191 | 1 |
| 3 | 2 | 15090 | 14831 | 258 | 1 |
| 4 | 2 | 15079 | 14809 | 270 | 0 |

The second rise of seed 2 is the germ $Q_1 + P z$. The one of seed 3 is the germ of item 1. No perturbation gives a gap other than $\frac1{10}$, $0$ or a negative value.

4. *The branch, computed again.* The second program follows the branch of Theorem 3.44.6 in two ways: with the coefficients $b_i = a_i / y_j^i$, and with $f$ as one polynomial in $x_0, x_1, x_2, z$, with direct substitution and division by $y_j^6$. The two computations agree with each other and with the proof at every step, for all four pairs $(\lambda, \lambda') \in \{1, 2\}^2$. At each of the six points, 2166 translations by sums of one to three monomials of degree at most $6$ do not raise any $\delta_z(w)$. The shadow data agree with Proposition 3.44.10.
5. *Parts of $W$.* The second program confirms Remark 3.44.9 and Proposition 3.44.11 (3), the branch of $Q_1 + P z$, and these cases: without $G_1$ the rule takes the curve $V(z, x_0, x_1)$ at $\xi_0$; without $P$ the branch reaches $N_2$ with $\omega = \frac76$ and the gap $0$; with $2P$ the two rises occur at the root point $\lambda = 2$. The program of research note 113 also reports that without $a_2$ the root center is the surface $V(z, x_1)$, and that without $a_3$ or without $F^2$ there is no first rise. These last cases were not computed again.

Lean: none yet

Item 1 is the only evidence that no branch of $W$ has three rises. It comes from one program and one convention for the free coordinates, so it is a computation of research note 113 and not a checked one.

### Where the question stands

**Remark 3.44.15 (Remark 3.30.21 after this section).** Conjecture 3.34.12 is false for $p = 3$ (Theorem 3.44.6). The weaker question of Remark 3.30.21 stays open [O]: is the number of $(1,1,1)$ rises on a branch bounded by a function of $\delta(\xi_0)$ and $|E(\xi_0)|$? In the complete trees of Proposition 3.44.14 (1) a branch has at most two rises [C]. A third rise on the branch of Theorem 3.44.6 needs a climb back from $\delta(N_3) = \frac{13}6$ to an integer $\delta$ (Corollary 3.40.7) and then the construction of the theorem again. The shadow test is a proved necessary condition for a rise at a rational point (Corollary 3.44.5), but it is not sufficient (Proposition 3.44.14 (2)), and it is not an invariant that each rise uses up (Proposition 3.44.10 (4) and Theorem 3.44.6). So a bound on the number of rises needs a new idea. The result does not touch Conjecture 4.4.6 of Volume 7: a branch with two rises can still be finite, and the termination needs a bound on the rises together with the finiteness of the runs between them (item 3 of the open list of Volume 7, Section 4.5). For $p \ge 5$ no germ with two rises is known [O]. The construction uses $p = 3$ in the exponents of $P$ and in the slopes.

### What is open

1. The question of Remark 3.30.21: a bound on the number of $(1,1,1)$ rises on a branch by a function of $\delta(\xi_0)$ and $|E(\xi_0)|$, or a germ with an unbounded number. Theorem 3.44.6 gives two rises. Find a germ with three, for example by the construction of Theorem 3.44.6 at a point after a climb back from $N_3$, or find an invariant that bounds the number.
2. A germ with two rises for $p \ge 5$. Section 3.61 gives one for $p = 5$ (Proposition 3.61.1).
3. Whether the shadow test is sufficient for a rise when the restricted face is removed by a translation of order $\delta$. Example 3.40.10 shows that it is not sufficient in general.
4. An independent computation of the complete tree of $W$, so that "no branch of $W$ has three rises" becomes a checked computation. Also the same tree for other conventions for the free coordinates, and for points that are not rational over $\mathbb F_3$.
5. Curve rises. No curve rise is known, and the shadow of Definition 3.44.3 is defined here only for point steps.

### Exercises

1. Check the formulas (T) from the binomial coefficients $\binom{6 - i + r}{r}$ modulo $3$.
2. At $\xi_0$, compute $\delta_z(w)$ for the seven weights, and check the reasons (i), (ii) and (iii) of the proof of Theorem 3.44.6.
3. In Remark 3.44.9, compute the coefficient of $(7,7,0)$ at $N$ for $\lambda = 2$ and for the germs with $2P$ and with $2G_1$.
4. For $\lambda = 2$, show that the step $\xi_0 \to N$ has $\sigma = \delta' = \frac73$ and the gap $\frac1{30}$.
5. Check the cusp $y_2^2 = \lambda' y_0^3$ of Proposition 3.44.10 (4) from the composite map $N \to N_2$.
6. Let $c = x_0 x_2 (x_0 - x_2)$ at $\xi_0$. Find the order of $c / x_0$ at $N$, and the part of level $2$ of $f$ in the coordinate $z_1 + c / x_0$. Explain why the proof of Proposition 3.44.8 needs the order $s'$ of $c / x_0$ and not only the orders of the monomials of $d$.
7. Compute the seven values $\delta_z(w)$ at $N_0$ directly from the coefficients of the proof of Theorem 3.44.6, and compare them with the values that Lemma 3.42.3 gives.

### Status

The results are new in research note 113, which works on the task V3 of tamnd/singularity#354. Before this section was written, research note 113a checked Theorem 113.8, Proposition 113.2, Corollary 113.3, Propositions 113.6 and 113.7, Remark 113.9 and part of Proposition 113.13 of note 113 by hand and with a second program, written from the definitions. These are Theorem 3.44.6, Proposition 3.44.4, Corollary 3.44.5, Propositions 3.44.10 and 3.44.11, Remarks 3.44.9 and 3.44.12 and Proposition 3.44.14 (5). The check found Theorem 113.8 correct, with these fixes, which this section applies. (1) Note 113 said that a point center does not depend on the free coordinates. This is not a proof, because the rule takes the point only when no curve is $\omega$-constant, and the curves depend on the free coordinates. The proof of Theorem 3.44.6 now says that the chart coordinates are adapted to $E$, which is enough for Definition 4.4.5, and Proposition 3.44.7 gives the proof that the branch does not depend on the free coordinates. The proof of Proposition 3.44.7 uses only $\omega$-values, so it does not need the criterion of Remark 4.4.2 (4) for permissible centers. (2) Note 113 used the vertex criterion of Remark 4.4.2 (1) without proof. Lemma 3.44.1 gives an elementary proof for monomial weights, so Theorem 3.44.6 does not depend on [Hir67]. The same lemma in two variables replaces the use of [Hir67] in the proof of Proposition 3.44.4 (2). (3) Definition 3.30.16 uses the transform of the prepared coordinate, which is not unique. Proposition 3.44.8 shows that both rises are $(1,1,1)$ rises for each choice. (4) The slope of $\mathbb 1_{02}$ at $N_0$ is $\frac15$, not $\frac13$. The proof of Theorem 3.44.6 gets it from Lemma 3.42.3. (5) At $\xi_0$ and $N_2$ the slope $1$ of $\mathbb 1_{02}$ is reached by $a_3$, $a_5$ and $a_6$, not by $a_5$ alone. The reason (ii) stays correct. (6) The proof of Proposition 3.44.11 (1) names the monomial $G$ of $Q_1$, with the image $(7,4,0)$ and the slope $\frac{11}6$ at $N_1$. (7) The proof of Proposition 3.44.10 (4) uses a new letter for the coordinates at each point. The check lists exactly these seven fixes. This section also corrects two small points of note 113 that the check did not list: the slopes of the other terms for $\mathbb 1_{12}$ at $N_2$, and the bound $\omega(\eta_C) \le \frac12$ for the curves $V(x_2, x_1 - g(x_0))$ at $\xi_0$. Following the list of what the handbook needs in note 113a, Theorem 3.44.6 is stated for $p = 3$, $k = \mathbb F_3$, $E = \{0, 2\}$, $\lambda = 1$ and $\lambda' \in \{1, 2\}$, and Remark 3.44.9 says that the root point $\lambda = 2$ gives only one rise. The check did not compute Lemmas 113.4 and 113.5, Propositions 113.10, 113.11, 113.12 and 113.14 or the complete trees. The two lemmas are not used here and are omitted. The propositions are Proposition 3.44.14 (1) to (3), marked [C], and the claim that no branch of $W$ has three rises is a claim of note 113 only. Sections 3.30, 3.34, 3.38, 3.40 and 3.42 are changed to cite this section. The map has nodes for Theorems 4.4.7, 4.4.8 and 4.4.13 and Conjecture 4.4.6 of Volume 7 and no nodes yet for the new statements. None of the statements has a Lean proof. An outside expert has not yet read the result.

### Notes and references

The results are in research notes 113 and 113a, which continue Sections 3.30, 3.34, 3.38, 3.40 and 3.42, Volume 7, Sections 4.4 and 4.5, and research notes 102, 110, 110a, 112 and 112a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the solvable vertices are those that the preparation removes.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes. Lemma 3.44.1 is the case of one monomial weight, with an elementary proof.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

The germ $W$ and the shadow are new. Research note 113 does not know a source for them.
