---
title: "Margins, pencils and the captured root on R_bi"
nodes: []
sources: [EP, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Margins, pencils and the captured root on R_bi

R_bi is the class of the fields of (O) with $\delta = 2$ that are Krasner approximable in neither order (Definition 9.101.1, part 2, and Theorem 9.107.4). Property M on R_bi is the open leaf R-CP3 of Target T5. By Section 9.113, Target T5 with a fixed $m$ is equivalent to M2 together with R-CP3 (Theorem 9.113.5). Section 9.114 left three ways to M on R_bi: a Krasner pair inside the orbit of the de Jonquières moves, a Krasner pair outside this orbit, and one captured root at bounded depth with the descent criterion of Theorem 9.95.18. This section studies the third way in full, and one test case of the first way.

The third way works in a fixed coordinate pair only through a Krasner pair. In a weak order every chain of captured roots stays inside the first level of the Galois tower, so its depth has a bound. Two targets with roots deeper than this bound do not divide one another on the chart, so no state on the chart solves them. The obvious repair is to change the coordinate pair. A scaling of one coordinate moves every bound and every target depth by the same amount, so the bound alone means nothing. The right measure is the margin: the capture bound minus the depth of the deepest root of a target. The sign of the margin does not depend on the coordinate inside a pencil. So, for the route with one captured root, finitely many pencils never suffice. For the first way we study the step $u = ct_2 + h(t_1)$ with $h = eX^2 + fX$ at $p = 2$. For a ratio $f/e$ that is not exceptional, this step gives nothing new. At an exceptional ratio, the question becomes a question about the swapped order of a subfield of index $2$.

We prove these things.

- Scaling (Proposition 9.119.1). If $(a, b)$ is a bi-weak pair and $\lambda \in K_0^\times$, then $(\lambda a, b)$ is a bi-weak pair. The chain bound, the capture bound and every target depth move by $\nu(\lambda)$. So the supremum of the chain bounds over the bi-weak pairs of a field is $\infty$, and the chain bound alone is the wrong invariant.
- The capture bound, the target depth and the margin (Definition 9.119.2 and Lemma 9.119.3). The order is of kind K if and only if the capture bound is $\infty$, and the distance to $L_b$ is never attained.
- Laws in a pencil (Proposition 9.119.4). An affine change of the coordinate keeps the margin. A Möbius change keeps the sign of the margin. So the sign of the margin is an invariant of the pencil. In a moved pencil, the depth of a simple deepest target root changes by an explicit amount (Proposition 9.119.6).
- The captured-root route in a fixed pair (Proposition 9.119.8 to Corollary 9.119.15). One captured root keeps the weak order. Every chain of captured roots lies in the first level $P_0$ (Theorem 9.119.9). Two deep roots that are not conjugate block every state on the chart (Lemma 9.119.12). So in a fixed bi-weak pair no state on the chart of a chain solves a suitable pair of targets (Corollary 9.119.13). The condition (DEEP) holds for every target set in one order if and only if this order is of kind K (Corollary 9.119.14). On the design models every chain lies in $L$ itself (Proposition 9.119.16).
- No finite set of pairs is enough (Theorem 9.119.17). For the route with one captured root, infinitely many pencils are needed unless there is a Krasner pair (Corollary 9.119.18).
- The additive step at $p = 2$ (Lemma 9.119.19 to Remark 9.119.25). A transfer lemma, the stabilizer of $u$, an exact criterion, and a dichotomy: for a ratio that is not exceptional, $t_2$ is Krasner approximable over $L_u$ if and only if $t_1$ is (Theorem 9.119.22). At an exceptional ratio, $F/K_0(t_2, u)$ is an immediate Artin-Schreier extension of degree $2$ (Proposition 9.119.24).
- The derived coefficients at an exceptional ratio always lose one term or have two terms of equal value (Proposition 9.119.26), and a table in $\mathbb{F}_2[[x]]$ shows each case (Example 9.119.27).

No proof here uses SecondLevelExchange, AlgebraicTypeTermination, AlgebraicTypeTerminationCellFour, the degree reduction of Remark 9.86.16, (LOC), (LOC*), [KT18, Lemma 2.4] or any statement that Section 9.104 refutes. No statement of this section claims M on R_bi.

### Setting

We keep the setting of Sections 9.105, 9.107 and 9.114. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$, $K_0 = k(x)$, and $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i) = \nu(K_0^\times)$. The group $\Gamma$ is a nonzero subgroup of $\mathbb{R}$, so it is unbounded above. The field $\mathbb{M}$ is complete and algebraically closed, and it contains everything. The data $(x, t_1, t_2)$ are data of T5-R (Definitions 9.1.1 and 9.1.4), $F = K_0(t_1, t_2)$, $U = K_0(t_2)$ and $L = L_{t_2}$. For $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$. The field $F$ is immediate over $K_0$ (Lemma 9.1.2), so $F$, $\hat F$ and every $L_u$ with $u \in F \setminus K_0$ have the value group $\Gamma$ and the residue field $k$. For a field $B$, $S_B$ is the set of elements of $\hat F$ that are separable algebraic over $B$. We use the conjugate distance $\kappa_B(\alpha)$ of Definition 9.98.3, the distance $\operatorname{dist}(y, B) = \sup\{\nu(y - z) : z \in B\}$, and Krasner approximability in the sense of the Setting of Section 9.101. By Corollary 9.113.6 no field of R_bi has $m = 1$, so $m \ge 2$ on R_bi.

Pairs and orders. A *generating pair* of $F$ is a pair $(a, b)$ with $F = K_0(a, b)$. Let $\delta(F) = 2$. By Lemma 9.114.19, $(x, a, b)$ and $(x, b, a)$ are data of T5-R. The *order* $(a, b)$ means $a$ over $L_b$. We call $K_0(b)$ its *pencil* and $a$ its *coordinate*. Each order has exactly one of the kinds K, WD and N of Definition 9.107.7. A pair is *bi-weak* if neither order is of kind K (Definition 9.114.21). A *Krasner pair* is a generating pair one of whose two orders is of kind K. A Krasner pair gives M($F$) by Proposition 9.101.24, under CP2'. For $F \in$ R_bi the pair $(t_1, t_2)$ is bi-weak.

Captured roots and chains. Let $B \subseteq \mathbb{M}$ be a field and $y \in \mathbb{M}$. A *captured root* of $y$ over $B$ is an element $\alpha$, separable algebraic over $B$, with $\nu(y - \alpha) > \kappa_B(\alpha)$. Its *depth* is $\nu(y - \alpha)$. A *chain of captured roots* of $y$ over $B$ is a finite sequence $\alpha_1, \dots, \alpha_r$ such that each $\alpha_k$ is a captured root of $y$ over $B(\alpha_1, \dots, \alpha_{k-1})$. A chain of length one is one captured root.

Levels and the chain bound. Let $(a, b)$ be a generating pair whose order is in the dense setting of Part C of Section 9.107, read for the data $(x, a, b)$. Then the Galois setting of Section 9.105 holds with $B = L_b$ and $t = a$, with $d(\sigma)$, $H_D$, $M_D$ and $\operatorname{Sp}^*$. Fix a real number $c$, the *cutoff*, and write $\operatorname{Sp}^* \cap (c, \infty) = \{s_1 < s_2 < \cdots\}$. For $D \in (c, s_1]$ no $\sigma$ has $d(\sigma) \in [D, s_1)$, so $H_D = H_{s_1}$. Put $P_0 = M_{s_1}$, and let $P_i$ for $i \ge 1$ be as in Proposition 9.107.27, part 3. So $P_{j-1} = M_{s_j}$ for $j \ge 1$, $P_0 \subseteq P_1 \subseteq \cdots$, and $\bigcup_iP_i = S_{L_b}$. Put $u_i = \operatorname{dist}(a, P_i)$. If the order is of kind WD and $c$ is at least a weak constant of $a$ over $L_b$, then $u_i \le s_i$ for all $i \ge 1$ (Proposition 9.107.27, part 5). The *chain bound* $c_F(a|b)$ is $u_0$ for the cutoff $c = c_w$ when the order is of kind WD, where $c_w$ is a fixed weak constant, and $c_F(a|b) = \operatorname{dist}(a, S_{L_b})$ when the order is of kind N. For the order $(t_1, t_2)$ we write $c_F$.

Part D of Section 9.95. We recall it with $W$ for its base field, since the letter $E$ has another use in Part E. Let $W \subseteq F$ with $F = W(t)$ and $t$ transcendental over $W$. Let $Q \in W[X]$ be monic, irreducible and separable of degree $n \ge 2$, with a root $a$, and $\kappa = \max\nu(a - a_i)$ over the other roots $a_i$. We take $\tilde\Omega$ to be the algebraic closure of $F^h$ in $\mathbb{M}$ and $\bar\nu = \nu$, as in Corollary 9.101.14, part 2. (Cap) asks for $e \in W$ and $d, d_1 \in W^\times$ with $\kappa < \nu(d) < \nu(d_1) < \nu(t - e - a)$. Then $c = a + e$, $u = (t - c)/d_1$, $\ell = d_1/d$, $W' = W(a)$ and $F' = F(a) = W'(u)$. Condition (R) asks for a regular local ring $R$ of $W'$ that contains the needed elements, among them $\ell$ and the coefficients $c_j$ of Lemma 9.95.15. The chart is $B_* = R[u]_{(\mathfrak m_R, u)}$ (Proposition 9.95.16). Under (Cap), (R) and $\ell^N/h \in R$, $(A_1, B_*)$ is an étale pair and $B_*$ is isolated (Theorem 9.95.18). Corollary 9.95.11 then says: a problem of $F$ that a state of $F'$ with ring $B_*$ solves is solved by a state of $F$.

Problems. By the Setting of Section 9.86, a state $(R, D)$ of a field $G \in \operatorname{Ext}(F)$ *solves* a problem $(A_0, D_0, \Sigma)$ of $F$ if $A_0 \subseteq R$, each element of $D_0$ and of $\Sigma$ is a monomial of $(R, D)$, and $\Sigma$ is totally ordered by divisibility in $R$. We call $\Sigma$ the *target set* and its elements *targets*.

### Part A. Scaling and the margin

Corollary 9.101.14, part 2, bounds the depth of a captured root by a weak constant. One may hope to escape this bound by a change of coordinates that makes the bound large. The first result shows that this hope is empty in its literal form: scaling makes the bound as large as we like, but it moves the targets by the same amount.

**Proposition 9.119.1 (scaling).** Let $F \in$ R_bi, let $(a, b)$ be a bi-weak pair of $F$, and let $\lambda \in K_0^\times$.

1. $(\lambda a, b)$ is a bi-weak pair of $F$, and its two orders have the kinds of the orders of $(a, b)$. The order $(b, \lambda a)$ is the order $(b, a)$.
2. The map $\alpha \mapsto \lambda\alpha$ is a bijection from the chains of captured roots of $a$ over $L_b$ to those of $\lambda a$ over $L_b$. It adds $\nu(\lambda)$ to every depth and to every conjugate distance.
3. If the order $(a, b)$ is of kind WD with weak constant $c_w$, then $c_w + \nu(\lambda)$ is a weak constant of $\lambda a$, and with this cutoff the levels $P_i$ of $\lambda a$ are the levels of $a$. In both kinds, $c_F(\lambda a|b) = c_F(a|b) + \nu(\lambda)$.
4. Let $g \in F^\times$, written as a quotient of polynomials in $a$ over $K_0(b)$, and let $\theta$ be a root of one of them. Then $g$, written in $\lambda a$, has the root $\lambda\theta$, and $\nu(\lambda a - \lambda\theta) = \nu(a - \theta) + \nu(\lambda)$.
5. So $\sup c_F(a|b) = \infty$, the supremum over the bi-weak pairs of $F$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repair, which we apply: the weak constant of $\lambda a$ is $c_w + \nu(\lambda)$.

This statement is not in Lean.

*Proof.* (1) $K_0(\lambda a) = K_0(a)$, so $L_{\lambda a} = L_a$, and the order $(b, \lambda a)$ is the order $(b, a)$. The pair $(\lambda a, b)$ generates $F$. The element $\lambda a$ is an affine function of $a$ with a coefficient in $K_0 \subseteq L_b$, and $a$ is transcendental over $L_b$ (Lemma 9.107.6 for the data $(x, a, b)$). So $\lambda a$ is weak over $L_b$ by Lemma 9.101.12. The set $S_{L_b}$ does not change, so the kind WD or N does not change.

(2) The $L_b$-conjugates of $\lambda\alpha$ are the elements $\lambda\alpha'$ for the $L_b$-conjugates $\alpha'$ of $\alpha$, and the fields $L_b(\alpha_1, \dots, \alpha_{k-1})$ do not change. So $\kappa(\lambda\alpha) = \kappa(\alpha) + \nu(\lambda)$ over each of these fields, and $\nu(\lambda a - \lambda\alpha) = \nu(a - \alpha) + \nu(\lambda)$. The inverse map is $\alpha \mapsto \lambda^{-1}\alpha$.

(3) By part 2, no captured root of $\lambda a$ is deeper than $c_w + \nu(\lambda)$. For $\sigma \in G_{L_b}$ we have $\hat\sigma(\lambda a) - \lambda a = \lambda(\hat\sigma a - a)$. So the spectrum of $\lambda a$ is the spectrum of $a$ moved by $\nu(\lambda)$, and the group $H_{D + \nu(\lambda)}$ for $\lambda a$ is the group $H_D$ for $a$. With the cutoff moved by $\nu(\lambda)$ the levels $P_i$ are the same, and $\operatorname{dist}(\lambda a, P_0) = \operatorname{dist}(a, P_0) + \nu(\lambda)$. In kind N, $\operatorname{dist}(\lambda a, S_{L_b}) = \operatorname{dist}(a, S_{L_b}) + \nu(\lambda)$.

(4) A polynomial $G(X)$ with the root $\theta$ gives $G(X/\lambda)$, with the root $\lambda\theta$, and $g$ is the same element of $F$.

(5) $\nu(K_0^\times) = \Gamma$ is unbounded above, and $c_F(a|b)$ is finite for a bi-weak pair (Theorem 9.119.9 below). Apply part 3. $\square$

Every use of the chain bound below is a comparison of the bound with target depths, and part 4 moves the targets with the bound. So the right invariant is a difference.

**Definition 9.119.2 (capture bounds, target depths and margins).** Let $\delta(F) = 2$, let $(a, b)$ be a generating pair of $F$, and let $\Sigma \subseteq F^\times$ be finite.

1. The *capture bound* $\operatorname{cap}(a|b)$ is the supremum of the depths of the captured roots of $a$ over $L_b$. The *chain capture bound* $\operatorname{cap}^{ch}(a|b)$ is the supremum of the depths of the elements of the chains of captured roots of $a$ over $L_b$.
2. Write each $g \in \Sigma$ as a *reduced quotient* $g = N_g(a)/M_g(a)$, with coprime polynomials $N_g, M_g$ over $K_0(b)$. It is unique up to a common factor in $K_0(b)^\times$. The *target depth* $\Delta_\Sigma(a|b)$ is the largest value $\nu(a - \theta)$ over the roots $\theta \in K_0(b)^{ac}$ of all $N_g$ and $M_g$ with $g \in \Sigma$. It is $-\infty$ if there is no root.
3. For $g \in \Sigma$ and $\theta \in K_0(b)^{ac}$, the value $g(\theta)$ is *finite* if $M_g(\theta) \ne 0$. A *blocking pair* of $\Sigma$ consists of $f_1, f_2 \in \Sigma$ and roots $\theta_1$ of $N_{f_1}$ and $\theta_2$ of $N_{f_2}$ such that $f_1(\theta_2)$ and $f_2(\theta_1)$ are finite and nonzero. The *second target depth* $\Delta^{(2)}_\Sigma(a|b)$ is the largest value $\min(\nu(a - \theta_1), \nu(a - \theta_2))$ over the blocking pairs. It is $-\infty$ if there is no blocking pair.
4. The *margin* is $\mu_\Sigma(a|b) = \operatorname{cap}(a|b) - \Delta_\Sigma(a|b)$, and the *chain margin* is $\mu^{ch}_\Sigma(a|b) = \operatorname{cap}^{ch}(a|b) - \Delta_\Sigma(a|b)$, with $\infty - z = \infty$ and $z - (-\infty) = \infty$.

Status: a definition of this project from the cp3cb research notes, checked by the referee report on them, with its repair, which we apply: the target depth uses reduced quotients.

This statement is not in Lean.

By Lemma 9.107.6 for the data $(x, a, b)$, $a$ is transcendental over $L_b$, so every depth is finite. A common factor of $N_g$ and $M_g$ adds roots, so it can only raise $\Delta_\Sigma$. The reduced quotient gives the smallest value. In a blocking pair, $\theta_1$ is not a root of $N_{f_2}$, so $\theta_1$ and $\theta_2$ are not conjugate over $K_0(b)$ when $f_1 = f_2$, and the condition excludes $f_1 = f_2$ in fact.

**Lemma 9.119.3 (first bounds).** Let $\delta(F) = 2$, and let $(a, b)$ be a generating pair of $F$.

1. $\operatorname{dist}(a, L_b) \le \operatorname{cap}(a|b) \le \operatorname{cap}^{ch}(a|b)$. The order $(a, b)$ is of kind K if and only if $\operatorname{cap}(a|b) = \infty$.
2. Let $y \in \hat F \setminus L_b$ and $y_0 \in L_b$. Then there is $y_1 \in K_0$ with $\nu(y - y_0 - y_1) > \nu(y - y_0)$. So the supremum $\operatorname{dist}(y, L_b)$ is not attained. This holds for $y = a$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repair, which we apply: the upper bound for $\operatorname{cap}^{ch}$ is stated separately for the two kinds, in Corollary 9.119.15.

This statement is not in Lean.

*Proof.* (1) An element $z \in L_b$ has $\kappa_{L_b}(z) = -\infty$, and $z \ne a$. So $z$ is a captured root, of depth $\nu(a - z)$. A captured root is a chain of length one. The order is of kind K if and only if $a$ is Krasner approximable over $L_b$, that is, if and only if captured roots of every depth exist.

(2) $\hat F$ and $L_b$ have the value group $\Gamma = \nu(K_0^\times)$ and the residue field $k$. Take $y_2 \in K_0^\times$ with $\nu(y_2) = \nu(y - y_0)$. The residue of $(y - y_0)/y_2$ is some $\zeta \in k^\times$. Put $y_1 = \zeta y_2$. Then $\nu(y - y_0 - y_1) > \nu(y - y_0)$. By Lemma 9.114.19 for the pair $(b, a)$, $a \notin L_b$. $\square$

### Part B. The margin in a pencil

Now we change the coordinate and keep the pencil. Lemma 9.114.17 says that the kind of an order depends only on the pencil. The next result is its quantitative form: the margin keeps its sign.

**Proposition 9.119.4 (the kept pencil).** Let $\delta(F) = 2$, let $(a, b)$ be a generating pair of $F$, and consider the order $(b, a)$, with the pencil $V = K_0(a)$. Let $\Sigma \subseteq F^\times$ be finite.

1. Affine step. Let $b' = cb + g$ with $c \in V^\times$ and $g \in V$. Then $\operatorname{cap}$, $\operatorname{cap}^{ch}$, $\Delta_\Sigma$ and $\Delta^{(2)}_\Sigma$ of $b'$ over the pencil $V$ are those of $b$ plus $\nu(c)$. So $\mu_\Sigma$, $\mu^{ch}_\Sigma$ and $\operatorname{cap}^{ch} - \Delta^{(2)}_\Sigma$ do not change.
2. Möbius step. Let $b' = (\alpha b + \beta)/(\gamma b + \epsilon)$ with $\alpha, \beta, \gamma, \epsilon \in V$, $\gamma \ne 0$ and $\alpha\epsilon - \beta\gamma \ne 0$. Put $\pi = -\epsilon/\gamma$, $p_0 = \nu(b - \pi)$, $\eta = (\alpha\epsilon - \beta\gamma)/\gamma^2$ and $s = \nu(\eta) - 2p_0$. Then $b' = \alpha/\gamma - \eta/(b - \pi)$, and:
   - $p_0 < \operatorname{dist}(b, L_a) \le \operatorname{cap}(b|a)$;
   - $\operatorname{cap}(b'|a) = \operatorname{cap}(b|a) + s$;
   - each root of a target of depth greater than $p_0$ goes to a root of depth larger by exactly $s$; each other root has new depth at most $p_0 + s$; the element $\alpha/\gamma$ is a root of the reduced quotient of a target in $b'$ exactly when the numerator and the denominator of the target in $b$ have different degrees, and then its depth is $p_0 + s$; the root $\pi$ goes to $b' = \infty$ and disappears;
   - so $\mu_\Sigma(b'|a) = \mu_\Sigma(b|a)$ if $\Delta_\Sigma(b|a) > p_0$, and both are positive otherwise. In all cases $\mu_\Sigma(b'|a) > 0$ if and only if $\mu_\Sigma(b|a) > 0$.
3. Let $v \in F$ with $F = V(v)$. Then $v$ is a Möbius image of $b$ over $V$. So the sign of $\mu_\Sigma(v|a)$ does not depend on $v$: it is an invariant of the pencil $V$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repairs, which we apply: the target depth uses reduced quotients, and the fate of the roots $\pi$ and $\alpha/\gamma$ is stated as in part 2. The law for $\operatorname{cap}^{ch}$ under a Möbius step is not claimed (Remark 9.119.5).

This statement is not in Lean.

*Proof.* (1) $c, g \in V \subseteq L_a$. The map $y \mapsto cy + g$ sends the $L_a$-conjugates of $y$ to those of $cy + g$, and it keeps every field $L_a(y_1, \dots, y_k)$. So it sends captured roots and chains of $b$ one to one onto those of $b'$, and it adds $\nu(c)$ to every depth and every conjugate distance, as in the proof of Lemma 9.101.12. A target written in $b$ with a root $\theta \in V^{ac}$ has, written in $b'$, the root $c\theta + g$, and $\nu(b' - c\theta - g) = \nu(c) + \nu(b - \theta)$. The substitution $b = (b' - g)/c$ keeps degrees, keeps reduced quotients reduced, and keeps the conditions of a blocking pair. So all four quantities move by $\nu(c)$.

(2) Since $\gamma b + \epsilon = \gamma(b - \pi)$, the formula for $b'$ is a direct computation. The element $\pi$ lies in $V \subseteq L_a$, so $p_0 < \operatorname{dist}(b, L_a)$ by Lemma 9.119.3, part 2, and $\operatorname{dist}(b, L_a) \le \operatorname{cap}(b|a)$ by part 1 of that lemma. By part 1 of this proposition it is enough to treat $z = b - \pi$, with $\nu(z) = p_0$, and the inversion $w = 1/z$. At the end we apply the affine map $w \mapsto \alpha/\gamma - \eta w$, which adds $\nu(\eta)$.

Captured roots. Let $\beta_0$ be a captured root of $z$ over $L_a$ with $\nu(z - \beta_0) > p_0$. Then $\nu(\beta_0) = p_0$, and $w - 1/\beta_0 = (\beta_0 - z)/(z\beta_0)$ has the value $\nu(z - \beta_0) - 2p_0$. Let $\beta'$ be another $L_a$-conjugate of $\beta_0$. If $\nu(\beta' - \beta_0) > p_0$, then $\nu(\beta') = p_0$ and $\nu(1/\beta_0 - 1/\beta') = \nu(\beta' - \beta_0) - 2p_0 \le \kappa_{L_a}(\beta_0) - 2p_0$. If $\nu(\beta' - \beta_0) \le p_0$, then $\nu(\beta') \ge \nu(\beta' - \beta_0)$, and $\nu(1/\beta_0 - 1/\beta') = \nu(\beta' - \beta_0) - p_0 - \nu(\beta') \le -p_0$. Both bounds are smaller than $\nu(z - \beta_0) - 2p_0$. So $1/\beta_0$ is a captured root of $w$ of depth $\nu(z - \beta_0) - 2p_0 > -p_0 = \nu(w)$. The inversion is its own inverse, and $\nu(w) = -p_0$, so the same computation sends the captured roots of $w$ deeper than $-p_0$ back. This gives a bijection between the captured roots of $z$ deeper than $p_0$ and those of $w$ deeper than $-p_0$, with the depth moved by $-2p_0$. Now $\operatorname{cap}(z|a) \ge \operatorname{dist}(z, L_a) > \nu(z - 0) = p_0$, and in the same way $\operatorname{cap}(w|a) > -p_0$, by Lemma 9.119.3. So both suprema are taken over these roots, and $\operatorname{cap}(w|a) = \operatorname{cap}(z|a) - 2p_0$. With the final affine map, $\operatorname{cap}(b'|a) = \operatorname{cap}(b|a) + s$.

Target roots. A polynomial $\lambda z^j\prod_{\theta \ne 0}(z - \theta)$ of degree $n$ in $z$ becomes $\lambda'w^{-n}\prod_{\theta \ne 0}(w - 1/\theta)$ in $w$. The root $\theta = 0$, that is $b = \pi$, goes to $w = \infty$ and disappears. In a reduced quotient the powers of $w$ combine to $w^{n_2 - n_1}$, where $n_1$ and $n_2$ are the degrees of the numerator and of the denominator. So $w = 0$, that is $b' = \alpha/\gamma$, is a root exactly when $n_1 \ne n_2$, and its new depth is $\nu(b' - \alpha/\gamma) = \nu(\eta) - p_0 = p_0 + s$. The map $\theta \mapsto 1/\theta$ is injective, and $w$ appears on one side only, so reduced quotients stay reduced. For a root $\theta \ne 0$ we have $w - 1/\theta = (\theta - z)/(z\theta)$. If $\nu(z - \theta) > p_0$, then $\nu(\theta) = p_0$ and the new depth is $\nu(z - \theta) - 2p_0$. If $\nu(z - \theta) \le p_0$, then $\nu(\theta) \ge \nu(z - \theta)$ and the new depth is $\nu(z - \theta) - p_0 - \nu(\theta) \le -p_0$. Adding $\nu(\eta)$ gives the third item.

Margin. Put $\Delta = \Delta_\Sigma(b|a)$. If $\Delta > p_0$, the deepest root is deep, so the new target depth is $\Delta + s$, since all other new depths are at most $p_0 + s < \Delta + s$. Then the margin does not change. If $\Delta \le p_0$, then $\mu_\Sigma(b|a) \ge \operatorname{cap}(b|a) - p_0 > 0$. Every new depth is at most $p_0 + s < \operatorname{cap}(b|a) + s = \operatorname{cap}(b'|a)$, so $\mu_\Sigma(b'|a) > 0$.

(3) By Lemma 9.114.19 the triple $(x, v, a)$ is data of T5-R. Since $F = V(b) = V(v)$, we have $v = G(b)$ with $G \in V(X)$ and $[V(b) : V(v)] = 1$. This degree is the larger degree of the numerator and the denominator of $G$ in lowest terms, so $G$ is a Möbius map. This is the argument of Theorem 9.101.13, part 2, and it uses only $F = V(b) = V(v)$. Apply part 1 or part 2. $\square$

The swap $(a, b) \mapsto (b, a)$ exchanges the two orders and their margins, by definition. So in a kept pencil no change of the coordinate changes the sign of the margin.

**Remark 9.119.5 (the chain version).** The chain capture bound obeys the affine law of Proposition 9.119.4, part 1. The proof of part 2 maps a chain to a chain only if all its elements are deeper than $p_0$. A chain whose first elements have depth at most $p_0$ is not covered by that proof, even when its later elements are deep. The Möbius law for $\operatorname{cap}^{ch}$ is open.

Status: a remark of this project from the cp3cb research notes and the referee report on them. The status open is correct. We do not use the law below.

Now we move the pencil. The step $(a, b) \mapsto (a, b')$ with $b' = cb + h(a)$, $c \in K_0^\times$ and $h \in K_0[X]$, changes the pencil of the order $(a, b)$ from $K_0(b)$ to $K_0(b')$. The other order keeps its pencil $K_0(a)$, so Proposition 9.119.4, part 1, applies to it.

**Proposition 9.119.6 (target depths in a moved pencil).** Let $\delta(F) = 2$, let $(a, b)$ be a generating pair, let $c \in K_0^\times$, $h \in K_0[X]$ and $b' = cb + h(a)$. Let $g = P(a, b) \ne 0$ with $P \in K_0[X, Y]$, and put $Q(X, Y') = P(X, (Y' - h(X))/c)$, so that $g = Q(a, b')$.

1. If $P(X, b)$, as a polynomial in $X$ over $K_0(b)$, has a unique deepest root (one root reaches the largest value $\nu(a - \theta)$, and no other root reaches it), and this root is simple, then its depth is $\nu(g) - \nu(P_X(a, b))$.
2. If the same holds for $Q(X, b')$ over $K_0(b')$, then its deepest root has depth $\nu(g) - \nu\big(P_X(a, b) - c^{-1}h'(a)P_Y(a, b)\big)$. So the depth changes by

$$\nu(P_X(a, b)) - \nu\big(P_X(a, b) - c^{-1}h'(a)P_Y(a, b)\big).\tag{9.119.1}$$

At $p = 2$ with $h = eX^2 + fX$ we have $h' = f$, a constant.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $G(X) = \lambda\prod_j(X - \alpha_j)^{m_j}$ with distinct $\alpha_j$. The element $a$ is transcendental over $L_b$ and over $L_{b'}$ (Lemma 9.107.6), so $a \ne \alpha_j$, and

$$\frac{G'(a)}{G(a)} = \sum_j\frac{m_j}{a - \alpha_j}.$$

Each $m_j$ lies in the prime field, so the term $j$ is $0$ or has the value $-\nu(a - \alpha_j)$. Let $\alpha_1$ be the unique deepest root, with $m_1 = 1$. Its term has the value $-\nu(a - \alpha_1)$, and every other nonzero term has a larger value. So $\nu(G'(a)) - \nu(G(a)) = -\nu(a - \alpha_1)$. Apply this to $G = P(X, b)$, where $G(a) = g$ and $G'(a) = P_X(a, b)$. Apply it also to $G = Q(X, b')$, where $G(a) = g$ and, by the chain rule, $G'(a) = Q_X(a, b') = P_X(a, b) - c^{-1}h'(a)P_Y(a, b)$. $\square$

The depth can go down, by cancellation in $P_X - c^{-1}h'P_Y$, or go up. An extreme case is the target $g = b'$. In the pencil $K_0(b)$ it is the polynomial $h(X) + cb$ in $X$, whose roots solve $h(X) = -cb$ (at $p = 2$, $h(X) = cb$), and they can be deep. In the pencil $K_0(b')$ it is a constant, with no root at all. The capture bound $\operatorname{cap}(a|b')$ of the new pencil has no known law. The fields $L_b$ and $L_{b'}$ are different complete fields, and in general neither contains the other. A law for $\operatorname{cap}$ in a moved pencil is open.

### Part C. The captured-root route in a fixed pair

We first say exactly what Part D of Section 9.95 gives. Theorem 9.95.18 makes the chart $B_*$ the upper ring of an étale pair $(A_1, B_*)$, and Corollary 9.95.11 brings a state with ring $B_*$ that solves a problem of $F$ down to a state of $F$ that solves it. So the route needs, for each problem of $F$, a state with ring $B_*$ that solves it. Lemma 9.98.5 gives such a state when the captured root is deeper than every root of the targets. We call this condition (DEEP): for a target set $\Sigma$ in the order $(a, b)$, there are $c$ separable algebraic over $K_0(b)$ and $d, d_1 \in K_0^\times$ with

$$\max(\Delta_\Sigma(a|b), \kappa_{K_0(b)}(c)) < \nu(d) < \nu(d_1) < \nu(a - c).$$

Theorem 9.98.11 adds (R) and the support condition through Proposition 9.98.10. That proposition needs $m = 2$ and the outside Theorems CP and CJS. The support condition for $m \ge 3$ is open (Remark 9.98.17).

**Remark 9.119.7 (blowups of the chart).** Corollary 9.95.11 applies to every upper ring of an étale pair, not only to $B_*$. The proof of Proposition 9.95.9, part 2, works for every nonzero ideal of the lower ring. So every local ring of a blowup of $B_*$ along an ideal of $A_1$, and of an iterate of such blowups, is again the upper ring of an étale pair, and its states descend. A state on such a ring solves a problem only when a state of $F$ on the corresponding blowup of $A_1$ solves it. So these rings give nothing beyond solving the problem on $F$ itself, which is what M($F$) asks. The results below concern the chart $B_*$. They do not claim that no state on such a blowup solves the targets.

Status: a remark of this project from the referee report on the cp3cr research notes. It repairs the scope of the notes, which spoke of the chart $B_*$ only.

The first result says that one captured root changes the field into a field of the same type.

**Proposition 9.119.8 (one captured root keeps the weak order).** Let $F \in$ R_bi. Use Part D of Section 9.95 with $W = U$ and $t = t_1$, and let (Cap) hold. Put $W' = U(a)$ and $F' = F(a)$.

1. $a \in F^h \cap S_L$, $F' = W'(u)$, and the closure of $W'$ is $L(a)$, a finite extension of $L$ inside $S_L$.
2. $u$ is not Krasner approximable over $L(a)$. So the order of $u$ over the closure of $W'$ is weak, as the order of $t_1$ over $L$ is.
3. For $\theta$ algebraic over $U$, put $U_\theta = (\theta - c)/d_1$. Then $\nu(u - U_\theta) = \nu(t_1 - \theta) - \nu(d_1)$.

Status: a result of this project from the cp3cr research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.95.15, part 1, $a \in F^h$. The field $F^h$ lies in $\hat F$, and $a$ is separable algebraic over $U \subseteq L$, so $a \in S_L$. The element $u$ is an affine function of $t_1$ over $W'$, so $F' = W'(t_1) = W'(u)$. The field $L(a)$ is finite over the complete field $L$, so it is complete. The field $U$ is dense in $L$, so $U(a)$ is dense in $L(a)$.

(2) By Proposition 9.114.15 with $T = L$ and $P = L(a)$, $t_1$ is Krasner approximable over $L(a)$ if and only if it is Krasner approximable over $L$. On R_bi it is not (Proposition 9.107.9, part 2). The element $t_1$ is transcendental over $L$ (Lemma 9.107.6), so also over $L(a)$. The coefficients $c$ and $d_1$ lie in $L(a)$. Lemma 9.101.12 over $L(a)$ gives the claim for $u$.

(3) $u - U_\theta = (t_1 - \theta)/d_1$. $\square$

So each deep target $P(t_1)$ becomes $q\,G_P(u)$ with roots $U_\theta$ at the same relative depth (Lemma 9.98.5, part 3), and the new field has the same obstruction as $F$.

**Theorem 9.119.9 (the chain bound).** Let $(a, b)$ be a generating pair whose order is in the dense setting, and let $c$ be a cutoff with $u_j \le s_j$ for all $j \ge 1$. By Proposition 9.107.27, part 5, every weak constant is such a cutoff when the order is of kind WD.

1. Let $i \ge 0$, let $P \subseteq P_i$ be a field that is finite over $L_b$, and let $\alpha$ be a captured root of $a$ over $P$. Then $\alpha \in P_i$, so $\nu(a - \alpha) \le u_i$.
2. Every element of every chain of captured roots of $a$ over $L_b$ lies in $P_0$. So $\operatorname{cap}^{ch}(a|b) \le u_0$.
3. Let $(a, b)$ be a generating pair with $\delta(F) = 2$ whose order is of kind N. Then every element of every chain of captured roots of $a$ over $L_b$ lies in $S_{L_b}$, and $\operatorname{cap}^{ch}(a|b) \le \operatorname{dist}(a, S_{L_b}) < \infty$.

Status: a result of this project from the cp3cr research notes, checked by the referee report on them, with its repair, which we apply: the theorem holds for every cutoff $c$ with $u_j \le s_j$ for all $j \ge 1$, not only for a weak constant.

This statement is not in Lean.

*Proof.* (1) The field $\hat F$ is complete of rank one, so it is henselian [EP], and $P \subseteq S_{L_b} \subseteq \hat F$. By Lemma 9.101.11, $\kappa_{\hat F}(\alpha) \le \kappa_P(\alpha) < \nu(a - \alpha)$. Krasner's lemma (Theorem 4.2.9) in $\hat F$, with $a \in \hat F$, gives $\alpha \in \hat F$. So $\alpha \in S_{L_b} = \bigcup_jP_j$. Suppose that $\alpha \notin P_i$, and let $j > i$ be least with $\alpha \in P_j$. So $j \ge 1$. The field $P_{j-1} = M_{s_j}$ is the fixed field of the open subgroup $H_{s_j}$, and $\alpha \notin P_{j-1}$. So some $\sigma \in H_{s_j}$ moves $\alpha$. It fixes $P_{j-1} \supseteq P_i \supseteq P$, so $\sigma\alpha$ is a $P$-conjugate of $\alpha$. Now

$$\sigma\alpha - \alpha = \hat\sigma(\alpha - a) + (\hat\sigma a - a) + (a - \alpha),$$

and $\hat\sigma$ keeps values. Also $\nu(a - \alpha) \le \operatorname{dist}(a, P_j) = u_j \le s_j \le d(\sigma)$. So all three terms have value at least $\nu(a - \alpha)$, and $\kappa_P(\alpha) \ge \nu(\sigma\alpha - \alpha) \ge \nu(a - \alpha)$. This is false. So $\alpha \in P_i$, and $\nu(a - \alpha) \le \operatorname{dist}(a, P_i) = u_i$.

(2) Let $\alpha_1, \dots, \alpha_r$ be a chain. We show $\alpha_k \in P_0$ by induction on $k$. The field $L_b(\alpha_1, \dots, \alpha_{k-1})$ lies in $P_0$ by induction, and it is finite over $L_b$. Part 1 with $i = 0$ gives $\alpha_k \in P_0$.

(3) By induction as in part 2, with Krasner's lemma in $\hat F$ as in part 1, every $\alpha_k$ lies in $S_{L_b}$. So $\nu(a - \alpha_k) \le \operatorname{dist}(a, S_{L_b})$. If this distance were $\infty$, then $a$ would lie in the closure of $S_{L_b}$, which would then contain the closure of $L_b(a)$. That closure is $\hat F$ (Lemma 9.107.6), so $S_{L_b}$ would be dense in $\hat F$, against the kind N. $\square$

Iterated captured roots are not a mechanism of the handbook. Corollary 9.95.11 brings a state of $F(a)$ down to $F$, and a second application brings a state of $F(a_1, a_2)$ down to a state of $F(a_1)$ on a ring that need not be the first chart. So the descent of Part D of Section 9.95 does not compose along a chain as written. The negative results below do not need the composition: they say that no state on the final chart solves the targets. We therefore define chains and their final charts directly.

**Definition 9.119.10 (a chain of Part D and its final charts).** Let $F \in$ R_bi, and fix the order $(t_1, t_2)$. A *chain of Part D* of length $r \ge 1$ consists of fields $W_0 = U \subseteq W_1 \subseteq \cdots \subseteq W_r$ and elements $u_0 = t_1, u_1, \dots, u_r$ such that, for $k = 1, \dots, r$, Part D of Section 9.95 applies with the base $W_{k-1}$ and $t = u_{k-1}$, with a polynomial $Q_k$ of degree $n_k \ge 1$, a root $a_k$, the conjugate distance $\kappa_k$ (with $\kappa_k = -\infty$ if $n_k = 1$), and elements $e_k, d^{(k)}, d_1^{(k)}$ that satisfy (Cap). Then $c_k = a_k + e_k$, $W_k = W_{k-1}(a_k)$ and $u_k = (u_{k-1} - c_k)/d_1^{(k)}$. A *final chart* of the chain is a ring $R[u_r]_{(\mathfrak m_R, u_r)}$, where $R$ is a local ring of $W_r$ with $\nu \ge 0$ on $R$ and $\nu > 0$ on $\mathfrak m_R$.

Status: a definition of this project from the cp3cr research notes, with the repair of the referee report on them, which we apply: the definition does not claim that the descent composes.

This statement is not in Lean.

The chart $B_*$ of Part D of Section 9.95 for the last step, when (R) holds, is a final chart. Each $u_{k-1}$ is transcendental over $W_{k-1}$, since $W_{k-1}$ is algebraic over $U$ and $u_{k-1}$ is an affine function of $t_1$ over $W_{k-1}$.

**Lemma 9.119.11 (chains of Part D are chains of captured roots).** In Definition 9.119.10, put $C_0 = 0$, $D_0 = 1$, $C_k = C_{k-1} + D_{k-1}c_k$ and $D_k = D_{k-1}d_1^{(k)}$, and put $b_k = C_k$. Then $t_1 = C_k + D_ku_k$ for each $k$. The sequence $b_1, \dots, b_r$ is a chain of captured roots of $t_1$ over $L$, and

$$\nu(D_r) < \nu(t_1 - b_r) \le \operatorname{cap}^{ch}(t_1|t_2) \le c_F.$$

Status: a result of this project from the cp3cr research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The formula $t_1 = C_k + D_ku_k$ follows by induction from $u_{k-1} = c_k + d_1^{(k)}u_k$. The $W_{k-1}$-conjugates of $c_k$ are the elements $a' + e_k$ for the roots $a'$ of $Q_k$, so the $W_{k-1}$-conjugates of $b_k = C_{k-1} + D_{k-1}c_k$ are the elements $C_{k-1} + D_{k-1}(a' + e_k)$. Hence $\kappa_{W_{k-1}}(b_k) = \nu(D_{k-1}) + \kappa_k$. Also $t_1 - b_k = D_{k-1}(u_{k-1} - c_k)$, and (Cap) gives $\nu(u_{k-1} - c_k) > \nu(d_1^{(k)}) > \kappa_k$. So

$$\nu(t_1 - b_k) > \nu(D_{k-1}) + \nu(d_1^{(k)}) = \nu(D_k), \qquad \nu(t_1 - b_k) > \kappa_{W_{k-1}}(b_k).$$

The element $b_k$ is an affine function of $a_k$ over $W_{k-1}$, so $W_k = W_{k-1}(b_k) = U(b_1, \dots, b_k)$. The field $L(b_1, \dots, b_{k-1})$ is finite over $L$, so it is complete, and $U(b_1, \dots, b_{k-1})$ is dense in it. So it is the closure of $W_{k-1}$, and it contains $W_{k-1}$. By Lemma 9.101.11, $\kappa_{L(b_1, \dots, b_{k-1})}(b_k) \le \kappa_{W_{k-1}}(b_k) < \nu(t_1 - b_k)$. So $b_k$ is a captured root of $t_1$ over $L(b_1, \dots, b_{k-1})$, and $b_1, \dots, b_r$ is a chain. The last two inequalities are Definition 9.119.2 and Theorem 9.119.9, parts 2 and 3. $\square$

The next lemma is the heart of the matter. It generalizes Example 9.98.14 from one parameter to every state on the chart.

**Lemma 9.119.12 (two deep roots block a chart).** Let $W \subseteq W'$ be subfields of $\mathbb{M}$ with $W'$ algebraic over $W$, and let $t \in \mathbb{M}$ be transcendental over $W$. Let $R$ be a local ring of $W'$ with $\nu \ge 0$ on $R$ and $\nu > 0$ on $\mathfrak m_R$. Let $c \in W'$ and $D \in W'^\times$ with $\nu(t - c) > \nu(D)$, put $u = (t - c)/D$, and let $B = R[u]_{(\mathfrak m_R, u)}$. Let $f_1, f_2 \in W(t)^\times$, written as reduced quotients over $W$, and let $\theta_1, \theta_2$ be algebraic over $W$ with $\nu(t - \theta_i) > \nu(D)$, such that $\theta_i$ is a root of the numerator of $f_i$, and $f_1(\theta_2)$ and $f_2(\theta_1)$ are finite and nonzero. Then neither $f_1 \mid f_2$ nor $f_2 \mid f_1$ in $B$. So no state with ring $B$ solves a problem whose target set contains $f_1$ and $f_2$.

Status: a result of this project from the cp3cr research notes, checked by the referee report on them, with its repairs, which we apply: "finite" means that the reduced denominator does not vanish, and the last sentence rests on the definition of "solves" in the Setting of Section 9.86.

This statement is not in Lean.

*Proof.* Put $U_i = (\theta_i - c)/D$. Then $\nu(\theta_i - c) \ge \min(\nu(\theta_i - t), \nu(t - c)) > \nu(D)$, so $\nu(U_i) > 0$. The element $u$ is transcendental over $W'$. Let $s \in R[u]$ lie outside $(\mathfrak m_R, u)$. Its constant term is a unit of $R$, of value $0$, and its other terms have positive value at $U_i$. So $s(U_i) \ne 0$. Let $O_i$ be the local ring of $W'[u]$ at the kernel of the map $u \mapsto U_i$. Then $B \subseteq O_i$, and the map $\mathrm{ev}_i : O_i \to \mathbb{M}$ with $u \mapsto U_i$ is a ring map. Write $f_j = N_j(t)/M_j(t)$ in reduced form over $W$, and substitute $t = c + Du$. Since $M_j(\theta_i) \ne 0$ (for $j \ne i$ by hypothesis, and for $j = i$ because $N_i$ and $M_i$ are coprime and $N_i(\theta_i) = 0$), $f_j \in O_i$ and $\mathrm{ev}_i(f_j) = f_j(\theta_i)$. If $f_2/f_1 \in B$, then $f_2 = (f_2/f_1)f_1$ in $O_1$, and $\mathrm{ev}_1$ gives $f_2(\theta_1) = 0$. This is false. The other case is the same with $\mathrm{ev}_2$. A state that solves the problem makes its target set totally ordered by divisibility in its ring (Setting of Section 9.86). $\square$

The parameters of the state play no role. So the lemma also covers states that use $u$ or $u - U_\theta$ as a parameter, which Example 9.98.14 does not cover.

**Corollary 9.119.13 (no state on a chart in a fixed order).** Let $F \in$ R_bi, and fix the order $(t_1, t_2)$. Choose $\theta_1 \in U^{ac}$ with $\nu(t_1 - \theta_1) > c_F$. Choose $y \in K_0^\times$ with $\nu(y) > c_F$ and $\nu(y) > \nu(\theta_1 - \theta')$ for every other root $\theta'$ of the minimal polynomial $P_1$ of $\theta_1$ over $U$. Put $\theta_2 = \theta_1 + y$, with minimal polynomial $P_2$ over $U$. Then $P_1 \ne P_2$, and no state whose ring is a final chart of a chain of Part D in this order solves a problem whose target set contains $\Sigma = \{P_1(t_1), P_2(t_1)\}$.

Status: a result of this project from the cp3cr research notes, checked by the referee report on them, with its repair of scope, which we apply: the statement concerns the final charts, and Remark 9.119.7 treats the blowups along ideals of $A_1$.

This statement is not in Lean.

*Proof.* The element $t_1$ lies in $C_L$ (Proposition 9.107.2 and Proposition 9.105.6, part 1), and $U^{ac}$ is dense in $L^{ac}$ by the continuity of roots. So $\theta_1$ exists. Since $\Gamma$ is unbounded, $y$ exists. The element $\theta_2$ differs from $\theta_1$, and $\nu(\theta_2 - \theta_1) > \nu(\theta' - \theta_1)$ for every other root $\theta'$ of $P_1$, so $\theta_2$ is not a root of $P_1$. Hence $P_1 \ne P_2$, they are coprime, and $P_1(\theta_2) \ne 0 \ne P_2(\theta_1)$. Also $\nu(t_1 - \theta_2) \ge \min(\nu(t_1 - \theta_1), \nu(y)) > c_F$. The targets are polynomials, so they are finite everywhere. By Lemma 9.119.11, a chain of Part D of length $r$ has $\nu(D_r) < \nu(t_1 - b_r) \le c_F < \nu(t_1 - \theta_i)$. Apply Lemma 9.119.12 with $W = U$, $W' = W_r$, $t = t_1$, $c = b_r$, $D = D_r$ and $u = u_r = (t_1 - b_r)/D_r$. $\square$

So Theorem 9.95.18 with Corollary 9.95.11, used in one fixed bi-weak coordinate pair, with one captured root or with any finite chain of them, does not give M($F$). This answers Remark 9.101.15 in the negative for this mechanism. The same proof works for the swapped order $(t_2, t_1)$.

**Corollary 9.119.14 ((DEEP) and kind K).** Let $F \in$ R_bi, and let $(a, b)$ be a generating pair of $F$. Then (DEEP) holds for every finite $\Sigma \subseteq F^\times$ in the order $(a, b)$ if and only if this order is of kind K. One captured root for each $\Sigma$ is enough in this statement.

Status: a result of this project from the cp3cr research notes, checked by the referee report on them, with its repairs, which we apply: the statement is for all $\Sigma$ in one fixed order, it uses one root for each $\Sigma$, and kind K refers to one of the two orders of a pair.

This statement is not in Lean.

*Proof.* Let the order be of kind K. By Lemma 9.98.4 with the field $K_0(b)$, whose closure is $L_b$, CKA($K_0(b), a$) holds. The data $(x, a, b)$ are data of T5-R with $m \ge 2$. So Lemma 9.98.5 gives (DEEP) for each $\Sigma$. Conversely, let (DEEP) hold for every $\Sigma$, and let $D$ be real. The element $a$ lies in $C_{L_b}$ (Corollary 9.114.20 and Proposition 9.105.6, part 1), and $K_0(b)^{ac}$ is dense in $L_b^{ac}$. So there is $\theta \in K_0(b)^{ac}$ with $\nu(a - \theta) \ge D$. Let $P$ be its minimal polynomial over $K_0(b)$ and $\Sigma = \{P(a)\}$. Then $\Delta_\Sigma(a|b) \ge D$, and (DEEP) gives $c$ with $\nu(a - c) > \max(D, \kappa_{K_0(b)}(c))$. So CKA($K_0(b), a$) holds, and the order is of kind K by Lemma 9.98.4. $\square$

So the route in a fixed pair needs a Krasner pair, and a Krasner pair makes the route unnecessary, since it gives M($F$) directly by Proposition 9.101.24 under CP2'. The route also needs (R) and the support condition, which are known only for $m = 2$. Theorem 9.119.9 is needed only to exclude chains, since Corollary 9.101.14, part 2, already bounds single roots.

**Corollary 9.119.15 (the margin and the route).** Let $F \in$ R_bi, let $(a, b)$ be a bi-weak pair, and let $\Sigma \subseteq F^\times$ be finite.

1. $\operatorname{dist}(a, L_b) \le \operatorname{cap}(a|b) \le \operatorname{cap}^{ch}(a|b) \le c_F(a|b) < \infty$.
2. If (DEEP) holds for $\Sigma$ in the order $(a, b)$, then $\mu_\Sigma(a|b) > 0$.
3. If the order $(a, b)$ is $(t_1, t_2)$ and a chain of Part D has $\nu(D_r) > \Delta_\Sigma(t_1|t_2)$, then $\mu^{ch}_\Sigma(t_1|t_2) > 0$.
4. If $\operatorname{cap}^{ch}(t_1|t_2) < \Delta^{(2)}_\Sigma(t_1|t_2)$, then no state whose ring is a final chart of a chain of Part D in the order $(t_1, t_2)$ solves a problem with target set $\Sigma$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repairs, which we apply: the upper bound is $c_F$ in both kinds, the target depth uses reduced quotients, and part 4 concerns the final charts.

This statement is not in Lean.

*Proof.* (1) Lemma 9.119.3, part 1, and Theorem 9.119.9, parts 2 and 3.

(2) (DEEP) gives $c$ with $\nu(a - c) > \nu(d) > \max(\Delta_\Sigma, \kappa_{K_0(b)}(c))$. By Lemma 9.101.11, $\kappa_{L_b}(c) \le \kappa_{K_0(b)}(c)$, so $c$ is a captured root of $a$ over $L_b$, and $\operatorname{cap}(a|b) \ge \nu(a - c) > \Delta_\Sigma$.

(3) By Lemma 9.119.11, $\operatorname{cap}^{ch} \ge \nu(t_1 - b_r) > \nu(D_r) > \Delta_\Sigma$.

(4) Take a blocking pair with $\min(\nu(t_1 - \theta_1), \nu(t_1 - \theta_2)) = \Delta^{(2)}_\Sigma > \operatorname{cap}^{ch}$. By Lemma 9.119.11, $\nu(D_r) < \nu(t_1 - b_r) \le \operatorname{cap}^{ch}$. Apply Lemma 9.119.12. $\square$

The design models of Sections 9.107 and 9.114 show the bound in numbers. There the first level is $L$ itself.

**Proposition 9.119.16 (chains on the design models).** Take an Artin-Schreier design over $L$ with the numbers of Proposition 9.107.65 ($p = 2$) or of Proposition 9.114.13 ($p = 3$).

1. $\operatorname{dist}(t_1, B_N) = N - \frac12$ for $p = 2$, and $\operatorname{dist}(t_1, B_N) = \frac{4N - 1}{5}$ for $p = 3$, for each $N \ge 0$.
2. Assume the dense setting. Then every element of every chain of captured roots of $t_1$ over $L$ lies in $L$, and $\operatorname{cap}(t_1|t_2) = \operatorname{cap}^{ch}(t_1|t_2) = \operatorname{dist}(t_1, L)$, which is $-\frac12$ for $p = 2$ and $-\frac15$ for $p = 3$.
3. So Lemma 9.119.12 applies to every final chart of a chain of Part D and to every target set with a blocking pair whose roots both have depth above $-\frac12$ (or $-\frac15$).

Status: a result of this project from the cp3cr research notes, checked by the referee report on them, with its repairs, which we apply: part 2 uses Theorem 9.119.9 with a cutoff below $w_1$, and part 3 asks for a blocking pair. An exact computation with rational numbers confirmed part 1 for $N < 80$. Weak designs are not known to exist (the seed problem, Question 9.110.28). So the proposition is a statement about any design with these numbers, if one exists.

This statement is not in Lean.

*Proof.* (1) We use Lemma 9.107.41. For $p = 2$, $w_n = n$ and $d_{n,N} = -\frac34(n + 1 - N)$, so $w_n + d_{n,N} = \frac n4 + \frac{3N}4 - \frac34$. This is $N - \frac12$ at $n = N + 1$, and its infimum over $n \ge N + 2$ is $N - \frac14$, at $n = N + 2$. For $p = 3$, $w_n = \frac{4n}5$ and $d_{n,N} = -(1 + \frac23(n - 1 - N))$, so $w_n + d_{n,N}$ grows with slope $\frac45 - \frac23 = \frac2{15}$ in $n$. It is $\frac{4N - 1}5 = \frac{12N - 3}{15}$ at $n = N + 1$, and its infimum over $n \ge N + 2$ is $\frac{12N - 1}{15}$. In both cases the hypothesis of Lemma 9.107.41 holds, and the lemma gives the values.

(2) By Lemma 9.105.31, part 1, $\operatorname{Sp}^* = \{w_n\}$. Take a cutoff $c < w_1$. Then $s_i = w_i$, and by part 2 of that lemma $P_i = B_i$ for $i \ge 1$. For $D \le w_1$ every $\sigma$ has $d(\sigma) \ge D$, so $P_0 = L$. By part 1, $u_j = \operatorname{dist}(t_1, B_j) \le w_j$ for $j \ge 1$: $j - \frac12 \le j$ and $\frac{4j - 1}5 \le \frac{4j}5$. So Theorem 9.119.9, part 2, applies with this cutoff, and every chain element lies in $L$. Hence $\operatorname{cap}^{ch} \le \operatorname{dist}(t_1, L)$, and Lemma 9.119.3, part 1, gives equality everywhere. The values are part 1 with $N = 0$.

(3) By Lemma 9.119.11, $\nu(D_r) < \operatorname{cap}^{ch}$. Apply Lemma 9.119.12. $\square$

### Part D. No finite set of pairs is enough

The obstruction of Part C lives in one pair. One may hope to use a different pair for each target set. A finite set of pairs does not help.

**Theorem 9.119.17 (no finite set of pairs).** Let $F \in$ R_bi, and let $(a_1, b_1), \dots, (a_k, b_k)$ be bi-weak pairs of $F$. Then there is a finite $\Sigma \subseteq F^\times$ with this property: for each $i$, no state whose ring is a final chart of a chain of Part D in the order $(a_i, b_i)$ solves a problem whose target set contains $\Sigma$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repairs, which we apply: the theorem concerns the final charts only, not the blowups of Remark 9.119.7, and it rests on Lemma 9.114.19 and on the definition of "solves" in the Setting of Section 9.86.

This statement is not in Lean.

*Proof.* By Lemma 9.114.19 each order $(a_i, b_i)$ is an order of data of T5-R with $\delta = 2$, and it is weak. So Definition 9.119.10, Lemma 9.119.11 and Corollary 9.119.13 apply to it, with $(a_i, b_i)$ in place of $(t_1, t_2)$: their proofs use only that the order is a weak order of such data. Corollary 9.119.13 gives a set $\Sigma_i = \{P_{i,1}(a_i), P_{i,2}(a_i)\}$. Put $\Sigma = \bigcup_i\Sigma_i$. A problem whose target set contains $\Sigma$ has a target set that contains $\Sigma_i$, and no state with ring a final chart of the order $(a_i, b_i)$ solves it. $\square$

**Corollary 9.119.18 (the route with one root needs infinitely many pencils).** Let $F \in$ R_bi, and let $(a_1, b_1), \dots, (a_k, b_k)$ be bi-weak pairs of $F$. Then there is a finite $\Sigma \subseteq F^\times$ such that, for each $\Sigma' \supseteq \Sigma$, each $i$ and each $v \in F$ with $F = K_0(b_i)(v)$, (DEEP) fails for $\Sigma'$ in the order $(v, b_i)$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, in the restricted form of its repair, which we apply: the statement concerns the route with one captured root. For chains, Theorem 9.119.17 shows that infinitely many pairs are needed, and whether infinitely many pencils are needed is open.

This statement is not in Lean.

*Proof.* Take $\Sigma = \bigcup_i\Sigma_i$ as in the proof of Theorem 9.119.17. The roots $\theta_1, \theta_2$ of the targets in $\Sigma_i$ have depth greater than $c_F(a_i|b_i) \ge \operatorname{cap}(a_i|b_i)$ (Corollary 9.119.15, part 1). So $\Delta_{\Sigma'}(a_i|b_i) \ge \Delta_{\Sigma_i}(a_i|b_i) > \operatorname{cap}(a_i|b_i)$, and $\mu_{\Sigma'}(a_i|b_i) < 0$. By Proposition 9.119.4, part 3, applied to the pencil $K_0(b_i)$, $\mu_{\Sigma'}(v|b_i) \le 0$. By Corollary 9.119.15, part 2, (DEEP) fails. $\square$

So the route with one captured root needs one of two things. Either there is a Krasner pair: then $\operatorname{cap} = \infty$ and $\mu_\Sigma = \infty$ for every $\Sigma$, and the route is not needed. Or there is an infinite family of pencils, with the pencil chosen after $\Sigma$. Scaling gives nothing (Proposition 9.119.1), and two coordinates of one pencil are equally good (Proposition 9.119.4). This leads to the normalized form of the question.

(R-CP3-pencil). For every finite $\Sigma \subseteq F^\times$ there is a pencil $K_0(b) \subseteq F$ with $F = K_0(a, b)$, both orders weak and $\mu_\Sigma(a|b) > 0$, such that (R) and the support condition hold for the corresponding chart.

This statement is open. The literal form "is $\sup c_F$ finite" has the trivial answer $\infty$ (Proposition 9.119.1). The normalized form asks to choose the Lüroth subfield $K_0(b)$ after $\Sigma$. Proposition 9.119.6 shows that a moved pencil can remove a deep root of one target, but no law controls the capture bound in the new pencil. Condition (R) and the support condition are known only for $m = 2$, through CP and CJS.

### Part E. The additive step at $p = 2$

Now we turn to the first way of Section 9.114: a Krasner pair in the orbit. By Proposition 9.114.22, a triangular step $u = ct_2 + h(t_1)$ keeps the kind of the order $(u, t_1)$, so on R_bi only the order $(t_1, u)$, that is $t_1$ over $L_u$, can become of kind K. The first lemma reduces this to $t_2$ over $L_u$, for additive $h$.

**Lemma 9.119.19 (transfer).** Let $\delta(F) = 2$. Let $h(X) = \sum_{j=0}^re_jX^{p^j}$ with $e_j \in K_0$, $e_0 \ne 0$ and $e_r \ne 0$, let $c \in K_0^\times$, put $u = ct_2 + h(t_1)$ and $K = L_u$.

1. If $t_2$ is Krasner approximable over $K$, then $t_1$ is Krasner approximable over $K$.
2. If $r = 0$, the converse holds.

Status: a result of this project from the cp3cr research notes, checked by the referee report on them, with its repair, which we apply: the lemma needs $e_0 = h'(0) \ne 0$, so for $h = eX^2 + fX$ it needs $f \ne 0$.

This statement is not in Lean.

*Proof.* Let $V$ be the set of roots of $h$. It is an $\mathbb{F}_p$-vector space of $p^r$ simple roots, since $h' = e_0 \ne 0$. Put $R_V = \max\{\nu(\rho) : \rho \in V \setminus \{0\}\}$, and $R_V = -\infty$ if $r = 0$. We have $h(z) = e_r\prod_{\rho \in V}(z - \rho)$ and $e_0 = e_r\prod_{\rho \ne 0}(-\rho)$. So, if $\nu(z) > R_V$, then $\nu(h(z)) = \nu(e_0) + \nu(z)$. If $\nu(z - \rho) \le \nu(z) \le R_V$ for all $\rho \in V$, then $\nu(h(z)) \le \nu(e_r) + p^rR_V$.

(1) Let $b$ be a captured root of $t_2$ over $K$, of depth $\gamma'$, and let $\gamma'$ be large. Put $y = u - cb$. The roots of $h(X) = y$ form a coset $a_0 + V$. They are separable over $K(b)$, since $h' \ne 0$. Choose $a$ in the coset with $\nu(t_1 - a)$ largest, and put $z = t_1 - a$. Then $\nu(z - \rho) \le \nu(z)$ for $\rho \in V$, and $h(z) = h(t_1) - y = -c(t_2 - b)$, of value $\gamma' + \nu(c)$. For large $\gamma'$ this value exceeds $\nu(e_r) + p^rR_V$, so $\nu(z) > R_V$ and $\gamma = \nu(t_1 - a) = \gamma' + \nu(c) - \nu(e_0)$. Let $\tau \in G_K$ move $a$, and put $\Delta = \tau a - a$. Then $h(\Delta) = -c(\tau b - b)$, since $u, c \in K$. If $\tau b = b$, then $\Delta \in V \setminus \{0\}$ and $\nu(\Delta) \le R_V < \gamma$. If $\tau b \ne b$, then either $\nu(\Delta) \le R_V < \gamma$, or $\nu(\Delta) = \nu(c) + \nu(\tau b - b) - \nu(e_0) \le \nu(c) + \kappa_K(b) - \nu(e_0) < \gamma$. So $\kappa_K(a) < \gamma$, and $a$ is a captured root of $t_1$ over $K$ of depth $\gamma$. As $\gamma' \to \infty$, $\gamma \to \infty$.

(2) For $r = 0$, $t_2 = (u - e_0t_1)/c$ is an affine function of $t_1$ with coefficients in $K$. By Corollary 9.114.20 the data $(x, t_1, u)$ are data of T5-R, so $t_1$ is transcendental over $K$ (Lemma 9.107.6). Lemma 9.101.12 over $K$ gives the claim. $\square$

**Lemma 9.119.20 (the stabilizer of $u$).** Take an Artin-Schreier design over $L$ at $p = 2$ in the dense setting. Let $h = eX^2 + fX$ with $e \in K_0^\times$ and $f \in K_0$, let $c \in K_0^\times$, put $u = ct_2 + h(t_1)$ and $\rho = f/e$. For $\sigma \in G_L$ put $\varphi(\sigma) = \hat\sigma t_1 - t_1 = \sum_ni_n(\sigma)c_n$. Then $\hat\sigma u = u$ if and only if $h(\varphi(\sigma)) = 0$.

1. If $\rho \ne \sum_{n \in S}c_n$ for every nonempty $S \subseteq \mathbb{N}$, then $\hat\sigma u = u$ if and only if $\sigma$ fixes $S_L$.
2. If $\rho = \sum_{n \in S}c_n$, then $S$ is unique, and $\hat\sigma u = u$ if and only if $(i_n(\sigma))_n$ is $0$ or the indicator $\mathbf 1_S$ of $S$.

We call $\rho$ an *exceptional ratio* in case 2.

Status: a result of this project from the cp3cr research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* $\hat\sigma$ fixes $L$, which contains $t_2$ and $c$, and $h$ is additive. So $\hat\sigma u - u = h(\varphi(\sigma))$. The formula for $\varphi(\sigma)$ is Lemma 9.105.31, part 1. The kernel of $h$ is $\{0, \rho\}$. Two sums $\sum_{n \in S}c_n$ and $\sum_{n \in S'}c_n$ with $S \ne S'$ differ by the sum over the symmetric difference, in characteristic $2$. That sum has the value $w_n$ of its least index $n$, since the $w_n$ are distinct. So distinct sets give distinct sums, and no sum over a nonempty set is $0$. Finally $\varphi(\sigma) = 0$ if and only if $\sigma$ fixes $S_L$ (Lemma 9.114.29). Every sequence $(i_n(\sigma))_n$ occurs, by (AS1) and the text after Definition 9.105.30. $\square$

So for a ratio that is not exceptional, $u$ sees the whole tower $S_L$, and for an exceptional ratio it loses one quadratic layer. This concerns $G_L$. The order $(t_1, u)$ is decided by $G_{L_u}$, which we now study.

Setting of Part E. From now on, $p = 2$ and $\delta(F) = 2$. Let $h(X) = eX^2 + fX$ with $e, f \in K_0^\times$, put $\rho = f/e$, let $c \in K_0^\times$, and put $u = ct_2 + h(t_1)$, $K = L_u$ and $\kappa_0 = \nu(f) - \nu(c)$. Then $h(z) = ez(z + \rho)$, the kernel of $h$ is $\{0, \rho\}$, and $\nu(h(z)) = \nu(e) + \nu(z) + \nu(z + \rho)$. Since $t_2 = (u - h(t_1))/c$, $F = K_0(t_1, u)$. Corollary 9.114.20 gives $\operatorname{cl}(u) = \operatorname{cl}(t_2)$, so $C_K = C_L$ and $t_1, t_2 \in C_K$. So the Galois setting of Section 9.105 holds for $t_1$ over $K$ and for $t_2$ over $K$. For $\sigma \in G_K$ put $\varphi_1(\sigma) = \hat\sigma t_1 - t_1$ and $d^1(\sigma) = \nu(\varphi_1(\sigma))$, and let $H^1_D$ and $M^1_D$ be the groups and fields of Section 9.105 for $t_1$ over $K$. Let $d^2$, $H^2_D$ and $M^2_D$ be the same objects for $t_2$ over $K$. The extension $\hat\sigma$ is unique, so $\widehat{\sigma\eta} = \hat\sigma\hat\eta$, and this gives the cocycle rule $\varphi_1(\sigma\eta) = \varphi_1(\sigma) + \hat\sigma\varphi_1(\eta)$, as in Lemma 9.114.29.

**Proposition 9.119.21 (the exact criterion).** Let $\alpha$ be separable algebraic over $K$ with $\gamma = \nu(t_1 - \alpha) > \max(\kappa_K(\alpha), \nu(\rho))$. Put $b = (u - h(\alpha))/c$.

1. $\nu(t_2 - b) = \gamma + \kappa_0$.
2. $b$ is a captured root of $t_2$ over $K$ if and only if every $K$-conjugate $\alpha' \notin \{\alpha, \alpha + \rho\}$ of $\alpha$ has $\nu(\alpha' - \alpha - \rho) < \gamma$.
3. $t_2$ is Krasner approximable over $K$ if and only if, for arbitrarily large $\gamma$, there is such an $\alpha$ with the property of part 2.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) $t_2 - b = (h(\alpha) - h(t_1))/c = h(t_1 - \alpha)/c$, in characteristic $2$. Since $\nu(t_1 - \alpha) = \gamma > \nu(\rho)$, $\nu(t_1 - \alpha + \rho) = \nu(\rho)$. So $\nu(t_2 - b) = \nu(e) + \gamma + \nu(\rho) - \nu(c) = \gamma + \kappa_0$.

(2) Let $\tau \in G_K$ and $\Delta = \tau\alpha - \alpha$. Then $\tau b - b = h(\Delta)/c$. So $\tau b = b$ if and only if $\Delta \in \{0, \rho\}$, and otherwise $\nu(\tau b - b) = \nu(e) + \nu(\Delta) + \nu(\Delta + \rho) - \nu(c)$. The condition $\nu(\tau b - b) < \gamma + \kappa_0$ reads $\nu(\Delta) + \nu(\Delta + \rho) < \gamma + \nu(\rho)$. Let $\Delta \notin \{0, \rho\}$, so $\nu(\Delta) \le \kappa_K(\alpha) < \gamma$. If $\nu(\Delta) > \nu(\rho)$, the sum is $\nu(\Delta) + \nu(\rho) < \gamma + \nu(\rho)$. If $\nu(\Delta) < \nu(\rho)$, the sum is $2\nu(\Delta) < \gamma + \nu(\rho)$. In both cases also $\nu(\Delta + \rho) \le \nu(\rho) < \gamma$. If $\nu(\Delta) = \nu(\rho)$, the condition reads $\nu(\Delta + \rho) < \gamma$. In characteristic $2$, $\Delta + \rho = \tau\alpha - \alpha - \rho$. So $\kappa_K(b) < \nu(t_2 - b)$ if and only if the condition of part 2 holds.

(3) If the condition holds for arbitrarily large $\gamma$, then part 1 gives captured roots $b \in K(\alpha)$ of depth $\gamma + \kappa_0 \to \infty$. Conversely, let $b$ be a captured root of $t_2$ over $K$ of large depth. The proof of Lemma 9.119.19, part 1, with $e_0 = f$, $V = \{0, \rho\}$ and $R_V = \nu(\rho)$, gives a root $a$ of $h(X) = u - cb$ with $\gamma = \nu(t_1 - a) = \nu(t_2 - b) - \kappa_0$, $\kappa_K(a) < \gamma$ and $\gamma > \nu(\rho)$. Then $b = (u - h(a))/c$, and part 2 with $\alpha = a$ gives the condition. $\square$

For $\sigma \in G_K$ we have $\hat\sigma u = u$, so $\hat\sigma t_2 - t_2 = h(\varphi_1(\sigma))/c$ in characteristic $2$. Hence

$$d^2(\sigma) = \kappa_0 + d^1(\sigma) + \nu(\varphi_1(\sigma) + \rho) - \nu(\rho).\tag{9.119.2}$$

Put $r(\rho) = \sup_{\sigma \in G_K}\nu(\varphi_1(\sigma) + \rho)$ and $X_D = \{\sigma \in G_K : \nu(\varphi_1(\sigma) + \rho) \ge D\}$. Taking $\sigma = 1$ gives $r(\rho) \ge \nu(\rho)$.

**Theorem 9.119.22 (the dichotomy).**

1. For $D > \kappa_0 + \nu(\rho)$ and $D' = D - \kappa_0$, $H^2_D = H^1_{D'} \sqcup X_{D'}$.
2. Either $r(\rho) < \infty$, or there is $\tau \in G_K$ with $\varphi_1(\tau) = \rho$.
3. The case $r(\rho) < \infty$. Then $M^2_D = M^1_{D - \kappa_0}$ for $D > \kappa_0 + r(\rho)$, and $t_2$ is Krasner approximable over $K$ if and only if $t_1$ is.
4. The attained case. There is $\tau \in G_K$ with $\varphi_1(\tau) = \rho$ if and only if some $\sigma \in G_L$ has $\varphi(\sigma) = \rho$. For a design in the dense setting, this holds if and only if $\rho$ is an exceptional ratio. Let such a $\tau$ exist. Then $\hat\tau t_2 = t_2$, $\tau$ normalizes every $H^1_D$, $\tau^2 \in H^1_\infty$, and $\varphi_1(\tau^{-1}) = \rho$. For $D > \kappa_0 + \nu(\rho)$ and $D' = D - \kappa_0$, $X_{D'} = \tau H^1_{D'}$, $H^2_D = H^1_{D'}\langle\tau\rangle$, and $M^2_D = (M^1_{D'})^\tau$, the fixed field of $\tau$ in $M^1_{D'}$, of index $2$.
5. In the attained case, $t_2$ is Krasner approximable over $K$ if and only if, for arbitrarily large $\gamma$, there is $y \in M^1_\gamma$ with $\tau y = y + \rho$ and $\nu(t_1 - y) \ge \gamma$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repair, which we apply: the claims on $H^2_D$ and $M^2_D$ in part 4 are stated for $D > \kappa_0 + \nu(\rho)$.

This statement is not in Lean.

*Proof.* (1) By (9.119.2), $d^2(\sigma) \ge D$ means $d^1(\sigma) + \nu(\varphi_1(\sigma) + \rho) \ge D' + \nu(\rho) > 2\nu(\rho)$. So one of the two values exceeds $\nu(\rho)$, and then the other equals $\nu(\rho)$. So either $d^1(\sigma) \ge D'$ or $\nu(\varphi_1(\sigma) + \rho) \ge D'$, and not both, since $D' > \nu(\rho)$. Conversely each of the two gives $d^2(\sigma) \ge D$.

(2) The cocycle rule gives $\varphi_1(\sigma\eta) + \rho = (\varphi_1(\sigma) + \rho) + \hat\sigma\varphi_1(\eta)$, and $\hat\sigma$ keeps values. So $X_D$ and its complement are unions of left cosets of $H^1_D$, which is open (Lemma 9.105.2, part 1). So each $X_D$ is open and closed in the compact group $G_K$. If $r(\rho) = \infty$, the sets $X_D$ are nonempty and decrease, so their intersection contains some $\tau$, and $\varphi_1(\tau) + \rho = 0$, that is $\varphi_1(\tau) = \rho$.

(3) For $D' > r(\rho)$, $X_{D'} = \emptyset$, so $H^2_D = H^1_{D'}$ and $M^2_D = M^1_{D'}$. If $t_2$ is Krasner approximable over $K$, so is $t_1$ (Lemma 9.119.19). Conversely, let $\alpha$ be a captured root of $t_1$ over $K$ of depth $\gamma > r(\rho) \ge \nu(\rho)$. For $\tau \in G_K$,

$$\tau\alpha - \alpha - \rho = \hat\tau(\alpha - t_1) + (\varphi_1(\tau) + \rho) + (t_1 - \alpha).$$

The outer terms have value $\gamma$, and the middle one has value at most $r(\rho) < \gamma$. So $\nu(\tau\alpha - \alpha - \rho) < \gamma$, and Proposition 9.119.21, parts 2 and 3, applies.

(4) If $\varphi_1(\tau) = \rho$, then $\hat\tau t_2 = t_2 + h(\rho)/c = t_2$. So $\hat\tau$ fixes $K_0(t_2)$ and, being continuous, $L$. It is a continuous automorphism of $C_K = C_L$, so it maps $L^{sep}$ to itself, and its restriction $\sigma \in G_L$ has $\hat\sigma = \hat\tau$ and $\varphi(\sigma) = \rho$. Conversely, if $\sigma \in G_L$ has $\varphi(\sigma) = \rho$, then $\hat\sigma u - u = h(\rho) = 0$, so $\hat\sigma$ fixes $K$, and the same argument gives $\tau$. For a design, $\varphi(\sigma) = \sum_ni_n(\sigma)c_n$, and every sequence $(i_n)$ occurs, so the condition is $\rho = \sum_{n \in S}c_n$ for some $S$, nonempty since $\rho \ne 0$. Now $\rho \in K_0$ is fixed by every $\hat\sigma$. The cocycle rule gives $\varphi_1(\tau^{-1}) = -\hat\tau^{-1}\rho = \rho$, $\varphi_1(\tau^2) = \rho + \hat\tau\rho = 0$, and $\varphi_1(\tau\sigma\tau^{-1}) = \hat\tau\varphi_1(\sigma)$, of value $d^1(\sigma)$. So $\tau$ normalizes each $H^1_D$, and $\tau^2 \in H^1_\infty$. Also $\varphi_1(\tau^{-1}\sigma) = \hat\tau^{-1}(\varphi_1(\sigma) + \rho)$, so $\sigma \in X_{D'}$ if and only if $\tau^{-1}\sigma \in H^1_{D'}$, that is $X_{D'} = \tau H^1_{D'}$. With part 1, $H^2_D = H^1_{D'} \sqcup \tau H^1_{D'} = H^1_{D'}\langle\tau\rangle$, and $\tau \notin H^1_{D'}$ since $d^1(\tau) = \nu(\rho) < D'$. Galois theory gives $M^2_D = (M^1_{D'})^\tau$, of index $2$ in $M^1_{D'}$.

(5) By Lemma 9.105.2, part 3, a captured root of $t_1$ over $K$ of depth $\gamma$ lies in $M^1_\gamma$. Conversely, an element $y \in M^1_\gamma$ with $\nu(t_1 - y) = \gamma' \ge \gamma$ lies in $M^1_{\gamma'}$ (Lemma 9.105.2, part 1), so it is a captured root, by part 3 of that lemma. Let $\alpha \in M^1_\gamma$ with $\nu(t_1 - \alpha) = \gamma > \nu(\rho)$. By the identity in the proof of part 3, $\nu(\sigma\alpha - \alpha - \rho) \ge \gamma$ if and only if $\sigma \in X_\gamma = \tau H^1_\gamma$, and these $\sigma$ act on $\alpha$ as $\tau$ does. So the condition of Proposition 9.119.21, part 2, says that $\tau\alpha \in \{\alpha, \alpha + \rho\}$. The case $\tau\alpha = \alpha$ is impossible, since $\nu(\tau\alpha - \alpha - \rho) \ge \gamma > \nu(\rho)$. Proposition 9.119.21, part 3, gives the claim. $\square$

So for a ratio that is not exceptional the transfer is circular: it asks for exactly the Krasner property of $t_1$ over $L_u$ that it was meant to give. Only an exceptional ratio gives a different condition, and this condition is stronger and equivariant under $\tau$. The next lemma gives a sufficient condition for it.

**Lemma 9.119.23 (projection).** Assume the attained case of Theorem 9.119.22, part 4, with its $\tau$. Let $P$ be a field with $K \subseteq P \subseteq K^{sep}$, finite over $K$ and stable under $\tau$, such that $\tau$ acts on $P$ with order $2$. Let $P^\tau$ be its fixed field, choose $\xi \in P$ with $\tau\xi = \xi + 1$, put $P_\rho = \{y \in P : \tau y = y + \rho\} = \rho\xi + P^\tau$ and $d(P) = \operatorname{dist}(\xi, P^\tau)$. Then $d(P) \le 0$ and

$$\operatorname{dist}(t_1, P) + d(P) \le \operatorname{dist}(t_1, P_\rho) \le \operatorname{dist}(t_1, P).$$

So, if $\operatorname{dist}(t_1, M^1_\gamma) > \gamma - d(M^1_\gamma)$ for arbitrarily large $\gamma$, then $t_2$ is Krasner approximable over $K$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repair, which we apply: the lemma is stated in the attained case.

This statement is not in Lean.

*Proof.* The extension $P/P^\tau$ is separable of degree $2$, so its trace is onto, and some $\xi$ has $\xi + \tau\xi = 1$, that is $\tau\xi = \xi + 1$. Since $\rho \in K_0 \subseteq P^\tau$, $P_\rho = \rho\xi + P^\tau$. The field $P$ is finite over the complete field $K$, so the valuation has one extension to $P$, and $\tau$ keeps values on $P$. For $y \in P^\tau$, $z = \xi - y$ has $\tau z - z = 1$, so $0 \ge \min(\nu(\tau z), \nu(z)) = \nu(z)$. This gives $d(P) \le 0$. The upper bound holds since $P_\rho \subseteq P$. For the lower bound let $a \in P$ and $\delta = \nu(t_1 - a)$. Put $w = \tau a - a - \rho$. Since $\varphi_1(\tau) = \rho$, $w = \hat\tau(a - t_1) + (t_1 - a)$, so $\nu(w) \ge \delta$. Since $\tau^2$ acts trivially on $P$, $\tau w = a - \tau a - \rho = w$ in characteristic $2$, so $w \in P^\tau$. For $y_0 \in P^\tau$ put $z = w(\xi - y_0)$. Then $\tau z - z = w$, so $y = a + z$ has $\tau y - y = \rho$, that is $y \in P_\rho$. Also $\nu(t_1 - y) \ge \min(\delta, \delta + \nu(\xi - y_0)) = \delta + \nu(\xi - y_0)$. The choices of $a$ and $y_0$ are independent, so the lower bound follows. For $\gamma > \nu(\rho)$ the field $P = M^1_\gamma$ is finite over $K$ (Lemma 9.105.2, part 1). It is stable under $\tau$, since $\tau$ normalizes $H^1_\gamma$, and $\tau$ acts on it with order $2$, since $\tau^2 \in H^1_\gamma$ and $\tau \notin H^1_\gamma$. If $\operatorname{dist}(t_1, M^1_\gamma) > \gamma - d(M^1_\gamma)$, the lower bound gives $y \in (M^1_\gamma)_\rho$ with $\nu(t_1 - y) \ge \gamma$. Theorem 9.119.22, part 5, gives the last claim. $\square$

The lemma trades the condition on $\tau$ for a comparison of two numbers over $L_u$: the slack $\operatorname{dist}(t_1, M^1_\gamma) - \gamma$ and the Artin-Schreier conductor $-d(M^1_\gamma)$. Both numbers need the tower over $L_u$.

The last result of this part identifies the question at an exceptional ratio. For a design, the closure of $L(u)$ is a field of index $2$ in $\hat F$.

**Proposition 9.119.24 (the structure at an exceptional ratio).** Take an Artin-Schreier design $t_1 = \sum_nc_n\theta_n$ over $L$ at $p = 2$ in the dense setting, with the data of the Setting of Part E. Let $\rho = \sum_{n \in S}c_n$ be an exceptional ratio, and let $\sigma_S \in G_L$ with $(i_n(\sigma_S))_n = \mathbf 1_S$. Put $E = K_0(t_2, u)$ and $M = \operatorname{cl}(L(u))$, the closure of $L(u)$, which is the closure $\hat E$ of $E$ in $\hat F$.

1. $\hat\sigma_S$ is an involution of $\hat F$ with $\hat\sigma_St_1 = t_1 + \rho$, and $M$ is its fixed field. $[\hat F : M] = 2$ and $\hat F = M(t_1)$.
2. $F/E$ is an immediate Artin-Schreier extension of degree $2$: $s = t_1/\rho$ satisfies $s^2 + s = (u - ct_2)/(e\rho^2)$. It does not split in $\hat E = M$.
3. Every captured root of $t_2$ over $L_u$ lies in $M$. Every $\alpha \in M$ has $\nu(t_1 - \alpha) \le \nu(\rho)$, so $\operatorname{dist}(t_1, M) \le \nu(\rho)$, and no captured root of $t_1$ over $L_u$ of depth greater than $\nu(\rho)$ lies in $M$.
4. Put $c'_n = ec_n(c_n + \rho) = ec_n^2 + fc_n$. Then $u - ct_2 = \sum_nc'_n\theta_n + \ell$ with $\ell \in L$, so $L(u) = L(\sum_nc'_n\theta_n)$ and $M = \operatorname{cl}(L(\sum_nc'_n\theta_n))$. For $S = \{m\}$, $c'_m = 0$.

Status: a result of this project from the cp3cb research notes, checked by the referee report on them, with its repairs, which we apply: the factor $e$ in $c'_n$, and the sharper form $\operatorname{dist}(t_1, M) \le \nu(\rho)$ in part 3.

This statement is not in Lean.

*Proof.* (1) $\hat\sigma_St_1 = t_1 + \varphi(\sigma_S) = t_1 + \rho$, so $\hat\sigma_S$ maps $L(t_1)$ to itself. It is continuous, so it maps $\hat F$, the closure of $L(t_1)$ (Lemma 9.107.6), to itself. Since $\rho \in K_0$, $\hat\sigma_S^2t_1 = t_1 + 2\rho = t_1$, and $\hat\sigma_S$ fixes $L$, so it is an involution of $\hat F$. It fixes $u$ (Lemma 9.119.20), so it fixes $M$. The element $t_1$ is a root of $eX^2 + fX - (u - ct_2)$ over $M$, and $t_1 \notin M$, since $\hat\sigma_S$ moves it. So $[M(t_1) : M] = 2$. The field $M(t_1)$ is finite over the complete field $M$, so it is complete, and it contains $L(t_1)$. So $M(t_1) = \hat F$. The fixed field of the involution contains $M$ and has index $2$, so it is $M$. The closure of $E$ is $M$, because $K_0(t_2)$ is dense in $L$.

(2) $e\rho^2(s^2 + s) = et_1^2 + ft_1 = h(t_1) = u - ct_2$. The fields $K_0(t_2) \subseteq E \subseteq F \subseteq \hat F$ all have the value group $\Gamma$ and the residue field $k$, so $F/E$ is immediate. It has degree $2$ because $t_1 \notin M \supseteq E$. Its two roots $s$ and $s + 1$ lie in $F$. It does not split in $M$ by part 1.

(3) The field $M$ is complete, so it is henselian, and $t_2 \in L \subseteq M$. A captured root $b$ of $t_2$ over $L_u \subseteq M$ has $\nu(t_2 - b) > \kappa_{L_u}(b) \ge \kappa_M(b)$ (Lemma 9.101.11), so $b \in M$ by Krasner's lemma. Let $\alpha \in M$. Then $0 = \hat\sigma_S\alpha - \alpha = \hat\sigma_S(\alpha - t_1) + \rho + (t_1 - \alpha)$. If $\nu(t_1 - \alpha) > \nu(\rho)$, the right side has the value $\nu(\rho)$, which is false.

(4) Lemma 9.114.27 at $p = 2$ with $e_0 = f$ and $e_1 = e$ gives $h(t_1) = \sum_nc'_n\theta_n + \ell$ with $c'_n = fc_n + ec_n^2$ and $\ell \in L$. Since $ct_2$ and $\ell$ lie in $L$, $L(u) = L(\sum_nc'_n\theta_n)$. If $S = \{m\}$, then $\rho = c_m$ and $c'_m = 0$. $\square$

**Remark 9.119.25 (what happens at a ratio that is not exceptional).** In the setting of Proposition 9.119.24, let $\rho = f/e$ be any ratio. If $\rho$ is not exceptional, then $t_1 \in \operatorname{cl}(L(u))$, so the same extension $F/E$ splits in $\hat E$. Indeed, suppose $t_1 \notin M$. Then $\hat F = M(t_1)$ has degree $2$ over $M$, and its nontrivial automorphism $\psi$ over $M$ has $\psi(t_1) = t_1 + \rho$. It is continuous, since $M$ is complete. It fixes $L$ and maps $S_L = \hat F \cap L^{sep}$ to itself, so its restriction to $S_L$ extends to some $\sigma \in G_L$. The maps $\hat\sigma$ and $\psi$ agree on $S_L$, which is dense in $\hat F$, so $\hat\sigma t_1 = t_1 + \rho$ and $\varphi(\sigma) = \rho$. So $\rho$ is exceptional (Theorem 9.119.22, part 4).

Status: a result of this project from the cp3cb research notes, checked by the referee report on them.

This statement is not in Lean.

So, at an exceptional ratio, the question "is $t_2$ Krasner approximable over $L_u$" is a question about the order of $t_2$ over the closure of $K_0(u)$ in the subfield $E = K_0(t_2, u)$ of index $2$ in $F$. It is a question about a swapped order for $E$. No known law controls swapped orders: Proposition 9.107.43 takes their kinds as inputs.

### Part F. The derived coefficients and a table

At an exceptional ratio the coordinate $u$ forgets one quadratic layer. In the coefficients this shows as follows.

**Proposition 9.119.26 (the derived coefficients at an exceptional ratio).** Take an Artin-Schreier design over $L$ at $p = 2$, let $h = eX^2 + fX$ with $e, f \in K_0^\times$, and let $\rho = f/e = \sum_{n \in S}c_n$ be an exceptional ratio. Put $c'_n = ec_n(c_n + \rho)$.

1. $\sum_{n \in S}c'_n = h(\rho) = 0$.
2. If $S = \{m\}$, then $c'_m = 0$, and $c'_n \ne 0$ for $n \ne m$.
3. If $|S| \ge 2$, then $c'_n \ne 0$ for every $n$, and the values $\nu(c'_n)$, $n \in S$, reach their least value at least twice. So the sequence $(\nu(c'_n))_n$ is not strictly increasing, and $\sum_nc'_n\theta_n$ does not satisfy the first condition of (AS3).

Status: a result of this project from the referee report on the cp3cb research notes. The notes found the facts in examples; the referee report proves them for every design.

This statement is not in Lean.

*Proof.* (1) $\sum_{n \in S}c'_n = e\sum_{n \in S}c_n^2 + f\sum_{n \in S}c_n = e\rho^2 + f\rho = h(\rho) = 0$. Here $\sum_{n \in S}c_n^2 = (\sum_{n \in S}c_n)^2$ in characteristic $2$, by continuity when $S$ is infinite.

(2) $c'_m = ec_m(c_m + \rho) = 0$. For $n \ne m$, $c_n \ne 0$, and $c_n + \rho = c_n + c_m \ne 0$, since $w_n \ne w_m$.

(3) If $c_n + \rho = 0$, then the sum of $c_j$ over the symmetric difference of $S$ and $\{n\}$ is $0$. This set is nonempty, since $|S| \ge 2$, and a sum over a nonempty set has the value of its least index. So $c_n + \rho \ne 0$, and $c'_n \ne 0$. The terms $c'_n$, $n \in S$, are nonzero, their values tend to $\infty$, and their sum is $0$ by part 1. If the least value were reached only once, the sum would have this value, not $\infty$. $\square$

A vanishing coefficient is dropped and the rest are renumbered. The other conditions of (AS3) still hold, since $\nu(c'_n\theta_n) = \nu(e) + \nu(c_n\theta_n) + \nu(c_n + \rho)$ and $\nu(c_n + \rho) = \nu(\rho)$ for large $n$.

**Example 9.119.27 (the model in $\mathbb{F}_2[[x]]$).** Take the coefficients $c_n = x^n$ with $\nu(x) = 1$, so $w_n = n$, and $e = c = 1$, $f = \rho$. This is a computation with the coefficients only. It does not claim that a design with these coefficients exists. An exceptional ratio is $\rho = \sum_{n \in S}x^n$ with $S$ nonempty, and $\rho$ must lie in $K_0$. Over $\mathbb{F}_2$ a power series is rational if and only if its coefficients are eventually periodic, so $S$ must be eventually periodic: finite, or for example $S = \mathbb{N}$ with $\rho = x/(1 + x)$. Then $c'_n = x^{2n} + x^n\rho$. Let $m$ be the least element of $S$, and $m'$ the next one if $|S| \ge 2$. For $n \notin S$, $x^n + \rho$ has the value $\min(n, m)$. For $n \in S$ with $n \ne m$, it has the value $m$. For $n = m$, it has the value $m'$. So

$$w'_n = \nu(c'_n) = \begin{cases} n + \min(n, m) & n \notin S, \\ n + m & n \in S, \ n \ne m, \\ m + m' & n = m. \end{cases}$$

In particular $w'_m = w'_{m'} = m + m'$, which is part 3 of Proposition 9.119.26 in the model. The table lists $w'_1, w'_2, \dots$.

| $S$ | $w'_1, w'_2, \dots$ | strict increase |
|---|---|---|
| $\{1\}$ | $c'_1 = 0$; then $3, 4, 5, \dots, 13, \dots$ | holds |
| $\{2\}$ | $2$; $c'_2 = 0$; then $5, 6, 7, \dots$ | holds on $n \ne 2$ |
| $\{1, 2\}$ | $3, 3, 4, 5, \dots$ | fails at $(1, 2)$ |
| $\{1, 3, 4\}$ | $4, 3, 4, 5, \dots$ | fails first at $(1, 2)$; collision at $(1, 3)$ |
| $\mathbb{N}$, $\rho = x/(1 + x)$ | $3, 3, 4, 5, \dots$ | fails at $(1, 2)$ |
| $\rho = 1 + x$, not exceptional | $1, 2, 3, \dots$, that is $w'_n = n$ | holds |

For $\rho = 1 + x$, $c'_n = x^n(1 + x + x^n)$ has the value $n$ exactly, for every $n$. For $S = \mathbb{N}$ the identity $\rho(1 + x) = x$ holds.

Status: an example of this project from the cp3cb research notes, checked by the referee report on them, with its repairs, which we apply: the wording of the row $\{1, 3, 4\}$, the restriction to eventually periodic $S$, and the note on the other conditions of (AS3). An exact computation in $\mathbb{F}_2[[x]]$ with truncation at degree $400$, and an independent one with truncation at degree $1000$, confirm every entry. The formula for $w'_n$ above proves them.

This statement is not in Lean.

The table fixes the derived coefficients over $L$. It does not give the tower over $L_u$, so it does not decide Theorem 9.119.22, part 5.

### What stays open

R-CP3 itself, that is M on R_bi, stays open. This section proves no case of it. So Target T5 is not proved, and the open problem of this volume, $\mathrm{Res}(p, 4)$, is not proved. The section closes one route and sharpens the others. These items stay open.

1. R-CP3. By Proposition 9.101.24 and (F7), a Krasner pair on each field of R_bi would give it. The forms (R-CP3-J) and (R-CP3-gen) of Section 9.114 are unchanged. For $h = eX^2 + fX$ at $p = 2$, a ratio that is not exceptional gives nothing new (Theorem 9.119.22, part 3).
2. (R-CP3-pencil) of Part D. It is the normalized form of the captured-root route. Without a Krasner pair it needs infinitely many pencils for the route with one root (Corollary 9.119.18), and infinitely many pairs for chains (Theorem 9.119.17). It also needs (R) and the support condition, known only for $m = 2$.
3. The Möbius law for $\operatorname{cap}^{ch}$ (Remark 9.119.5). With it, the chain routes would also need infinitely many pencils. A law for $\operatorname{cap}$ in a moved pencil is also open.
4. The swapped-order question for $E = K_0(t_2, u)$. At an exceptional ratio, is $t_2$ Krasner approximable over $L_u$ for some design? By Theorem 9.119.22, part 5, and Proposition 9.119.24, this is a question about the swapped order of the subfield $E$ of index $2$. The converse of Lemma 9.119.19, part 1, for general additive $h$ with $r \ge 1$ is also open.
5. The seed problem, Question 9.110.28. No weak design is known to exist, at any $p$. So Propositions 9.119.16, 9.119.24 and 9.119.26 speak about designs that may not exist.
6. (SD-cap). A descent for the states of $F(a)$ on rings later than $B_*$ whose centres are not extended from $A_1$. Together with M($F(a)$) it would give M($F$) by Proposition 9.86.6. By Proposition 9.119.8, $F(a)$ has the same weak order as $F$, so this would replace M($F$) by a question of the same type.

### Exercises

1. Check the formula $b' = \alpha/\gamma - \eta/(b - \pi)$ of Proposition 9.119.4, part 2, with $\eta = (\alpha\epsilon - \beta\gamma)/\gamma^2$. *Hint:* write $\gamma b + \epsilon = \gamma(b - \pi)$ and compute $\alpha/\gamma - b'$.
2. In Lemma 9.119.12, take $f_1 = t - \theta_1$ and $f_2 = t - \theta_2$ with $\theta_1, \theta_2 \in W$. Show directly that neither divides the other in $B$. *Hint:* $f_2/f_1 = (u - U_2)/(u - U_1)$, and $u - U_1$ lies in the maximal ideal of $B$ but does not divide $u - U_2$.
3. Let $G = (X - \alpha_1)(X - \alpha_2)$ with $\nu(a - \alpha_1) > \nu(a - \alpha_2)$. Show that $\nu(G'(a)) - \nu(G(a)) = -\nu(a - \alpha_1)$. *Hint:* $G'(a)/G(a) = 1/(a - \alpha_1) + 1/(a - \alpha_2)$.
4. In characteristic $2$, prove $\sum_{n \in S}c'_n = h(\rho)$ for a finite $S$ and $h = eX^2 + fX$, with $c'_n = ec_n^2 + fc_n$ and $\rho = \sum_{n \in S}c_n$. *Hint:* $(z + z')^2 = z^2 + z'^2$.
5. In Example 9.119.27, compute $w'_1, \dots, w'_6$ for $S = \{2, 5\}$, and find the collision. *Hint:* $m = 2$, $m' = 5$; the values are $2, 7, 5, 6, 7, 8$.
6. Let $P/P_0$ be a separable extension of degree $2$ in characteristic $2$ with Galois group $\{1, \tau\}$. Show that some $\xi \in P$ has $\tau\xi = \xi + 1$, and that $\{y : \tau y = y + \rho\} = \rho\xi + P_0$ for $\rho \in P_0$. *Hint:* the trace $y \mapsto y + \tau y$ is onto $P_0$.
7. For the numbers of Proposition 9.107.65, check that $\operatorname{dist}(t_1, B_N) = N - \frac12 \le N = w_N$ for $N \ge 1$. *Hint:* use Lemma 9.107.41 and the values of $w_n + d_{n,N}$ at $n = N + 1$ and $n = N + 2$.

### What this section does not prove

1. It does not prove M on R_bi, that is R-CP3. It does not prove Target T5 or $\mathrm{Res}(p, 4)$. It does not decide whether R_bi is empty.
2. It does not prove that an order of kind WD or a weak design exists, at any $p$. Propositions 9.119.16, 9.119.24 and 9.119.26 and Example 9.119.27 are statements about designs that may not exist, or about coefficients only.
3. It does not claim that no state on a blowup of $B_*$ along an ideal of $A_1$ solves the targets of Corollary 9.119.13 (Remark 9.119.7). It does not prove (SD-cap).
4. It does not prove the Möbius law for $\operatorname{cap}^{ch}$, the pencil invariance of the sign of $\mu^{ch}_\Sigma$, or that chain routes need infinitely many pencils.
5. It does not decide whether $t_2$ is Krasner approximable over $L_u$ at an exceptional ratio, and it does not decide (EI-J) for $h = eX^2 + fX$.
6. It does not change the earlier sections, and it does not edit Section 9.5.
7. It does not formalize any statement in Lean.

### The next step

The tests come in this order.

1. Test (R-CP3-pencil) first on the sets of two targets of Corollary 9.119.13. Is there a pencil $K_0(b')$ with $b' = cb + h(a)$ in which both targets have their deepest root below $\operatorname{cap}(t_1|b')$? Proposition 9.119.6 gives the target side. The capture side needs a lower bound for $\operatorname{cap}$ in the new pencil, and Lemma 9.119.3, part 1, reduces it to $\operatorname{dist}(t_1, L_{b'})$.
2. At an exceptional ratio, compute the conductor $d(M^1_\gamma)$ of Lemma 9.119.23 from the derived coefficients of Part F. For the part of $M^1_\gamma$ that lies in $S_L$ this is a question over $L$, not over $L_u$.
3. Prove the Möbius law for $\operatorname{cap}^{ch}$, or show that $\operatorname{cap}^{ch} = \operatorname{cap}$.

### Status

- Lemma 9.119.11, Theorem 9.119.9, Propositions 9.119.8 and 9.119.16, Lemma 9.119.12, Corollaries 9.119.13 and 9.119.14, Definition 9.119.10, and Lemmas 9.119.19 and 9.119.20 are results of this project from the cp3cr research notes, checked by the referee report on them. The report found no false claim and no gap.
- The repairs of the cp3cr referee report, which we apply: the scope of the descent, with the blowups along ideals of $A_1$ (Remark 9.119.7); the definition of "solves" in Section 9.86 in place of a sufficient condition for M; the cutoff variant of Theorem 9.119.9; the chains of Part D do not compose as written, and the negative results concern the final chart (Definition 9.119.10); "finite" in Lemma 9.119.12; (DEEP) for every $\Sigma$ in one fixed order, with one root for each $\Sigma$, and a Krasner pair as a pair with one order of kind K (Corollary 9.119.14); the cutoff below $w_1$ and the blocking pair in Proposition 9.119.16; $f \ne 0$ in Lemma 9.119.19.
- Propositions 9.119.1, 9.119.4, 9.119.6, 9.119.21 and 9.119.24, Definition 9.119.2, Lemma 9.119.3, Remarks 9.119.5 and 9.119.25, Corollaries 9.119.15 and 9.119.18, Theorems 9.119.17 and 9.119.22, Lemma 9.119.23 and Example 9.119.27 are results of this project from the cp3cb research notes, checked by the referee report on them. The report found no false claim and no gap.
- The repairs of the cp3cb referee report, which we apply: the weak constant $c_w + \nu(\lambda)$ in Proposition 9.119.1; reduced quotients in Definition 9.119.2; the bound $c_F$ in both kinds; the fate of the roots $\pi$ and $\alpha/\gamma$ in Proposition 9.119.4; the open status of the Möbius law for $\operatorname{cap}^{ch}$, without the parenthetical of the notes (Remark 9.119.5); the roots of $h(X) = -cb$ in the example after Proposition 9.119.6; Theorem 9.119.17 without the blowups, and Corollary 9.119.18 for the route with one root only; $D > \kappa_0 + \nu(\rho)$ in Theorem 9.119.22, part 4; the attained case in Lemma 9.119.23; the factor $e$ and the bound $\operatorname{dist}(t_1, M) \le \nu(\rho)$ in Proposition 9.119.24; the wording and the range of $S$ in Example 9.119.27.
- From the referee report on the cp3cb notes: Proposition 9.119.26, and the formula for $w'_n$ in Example 9.119.27 in the form that proves the table.
- Written for this section: the motivation of each part, the exercises, and the list in "What stays open", which collects the open items of both reports. The paragraphs of the notes marked heuristic are not used as results.
- Relativity: Corollary 9.119.14 uses Lemma 9.98.5, and the remark after it uses Proposition 9.101.24, relative to CP2'. The route of Part C needs (R) and the support condition, which Proposition 9.98.10 gives only for $m = 2$ through CP and CJS. The other statements need no outside input beyond [EP] and [Kuh-book].
- No proof uses SecondLevelExchange, AlgebraicTypeTermination, AlgebraicTypeTerminationCellFour, Remark 9.86.16, (LOC), (LOC*), [KT18, Lemma 2.4] or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The captured-root route fails in a fixed pair for a simple reason. A weak order bounds the depth of every chain of captured roots by a number of the pair, while the targets can have roots as deep as we like. Scaling shows that this number has no meaning by itself, and the margin is what remains. The sign of the margin is a property of the pencil, so the search for a good pair is a search for good pencils, one for each target set. This is a problem of choosing a projection, as in some proofs of local uniformization, and no law for the capture bound of a new pencil is known. The exceptional ratio at $p = 2$ is the one place in the orbit where a triangular step changes the Galois group in a visible way, and there it produces an Artin-Schreier subfield of index $2$ whose swapped order is again unknown.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a complete field of rank one is henselian, Krasner's lemma, and the uniqueness of the extension of the valuation to a finite extension of a complete field, in Parts C and E.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: finite extensions of complete fields are complete, and immediate extensions, in Parts C and E.

Cross-references: Section 4.2 (Theorem 4.2.9), Section 9.1 (Definitions 9.1.1 and 9.1.4, Lemma 9.1.2), Section 9.86 (the Setting, Proposition 9.86.6), Section 9.95 (Proposition 9.95.9, Corollary 9.95.11, Lemma 9.95.15, Proposition 9.95.16, Theorem 9.95.18), Section 9.98 (Definition 9.98.3, Lemmas 9.98.4 and 9.98.5, Proposition 9.98.10, Theorem 9.98.11, Example 9.98.14, Remark 9.98.17), Section 9.101 (Definition 9.101.1, Lemmas 9.101.11 and 9.101.12, Theorem 9.101.13, Corollary 9.101.14, Remark 9.101.15, Proposition 9.101.24, (F7)), Section 9.105 (Lemma 9.105.2, Proposition 9.105.6, Definition 9.105.30, Lemma 9.105.31), Section 9.107 (Theorem 9.107.4, Lemma 9.107.6, Definition 9.107.7, Propositions 9.107.2, 9.107.9, 9.107.27, 9.107.43 and 9.107.65, Lemma 9.107.41), Section 9.110 (Question 9.110.28), Section 9.113 (Theorem 9.113.5, Corollary 9.113.6), Section 9.114 (Proposition 9.114.13, Proposition 9.114.15, Lemma 9.114.17, Lemma 9.114.19, Corollary 9.114.20, Definition 9.114.21, Proposition 9.114.22, Lemmas 9.114.27 and 9.114.29).
