---
title: "Changing the base"
nodes: [SG00000010]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Changing the base

Section 6.5 gave steps with the perfection word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ in dimension 3. This section gives such a step in dimension 4, for a pair of the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$ (Proposition 6.6.6), and it asks what happens when the base of the step changes. The pair is $F = k(u, v, w, t)$, where $u$ and $v$ are monomials, $w$ is the $p$-th power of a series $\eta$ whose support accumulates at $\sqrt3$, and $t$ is a twisted sum of roots of $\eta$. The base $E = k(u, v, w)$ gives the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$. The plan of target G6 proposed the base $E' = k(u, v, t)$, with the generator $w$, as the test case for the statement G6.1(c'') of Remark 6.4.5. Theorem 6.6.10 settles this test case negatively. For all data with $(p + 1)g_1 \ne pg_2$, the step $(E', w)$ has degree $p$ and the letter $\mathrm{D}$ at level $0$. Its distance is $a_1 = \min((p + 1)g_1, pg_2) + \sqrt3/p$, a number outside $\mathbb{Q}\Gamma$, and an explicit element $c$ of $E'^{1/p}$ approximates $w$ better than $E'$ does. Corollary 6.6.12 extends this to every generator of $F$ over $E'$. So $(E', w)$ is not a witness of the class $\mathcal{D}_3$ of Volume 9, Definition 14.9.3. The main tools are a lemma on the supports of Hahn series (Lemma 6.6.3) and a Taylor isometry (Lemma 6.6.7). Example 6.6.11 computes $c$ for $p = 2$. Whether the pair lies in $\mathcal{D}_3$ through some other witness is open (Problem 6.6.19). Section 6.8 treats the excluded case $(p + 1)g_1 = pg_2$: there the level $0$ has the letter $\mathrm{H}$, and the step is again not a witness.

### Setting

We keep the Setting of Sections 6.1 and 6.3, with $m = 4$ and $k = \bar{\mathbb{F}}_p$. We use the setting of Volume 9, Section 4.2, with two variables $x_1 = u$ and $x_2 = v$ and the values $\nu(u) = 1$ and $\nu(v) = \sqrt2$. So $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, the Hahn field is $H = k((x^\Gamma))$ with the valuation $\nu$ given by the least exponent, and each monomial $x^\gamma$ with $\gamma \in \Gamma$ is a Laurent monomial in $u$ and $v$. Put $L = k(u, v)$, the monomial base $K$ of Volume 9, Definition 4.2.1. Let $\Omega$ be an algebraic closure of $H$, with the unique extension of $\nu$, as in Volume 9, Section 4.2. For $j \ge 0$ the Hahn field $H_j = k((x^{p^{-j}\Gamma}))$ is $H^{1/p^j}$, since $k$ is perfect, and we take it inside $\Omega$. For a field $F \subseteq \Omega$ we take for $\Omega_F$ the algebraic closure of $F$ in $\Omega$. Put $\alpha = \sqrt3$. Since $\sqrt3 \notin \mathbb{Q}(\sqrt2)$, $\alpha \notin \mathbb{Q}\Gamma$.

For a well ordered set $S \subseteq \mathbb{R}$, a real number $a$ is an *accumulation point* of $S$ if each interval $(a - \delta, a)$ with $\delta > 0$ contains infinitely many points of $S$. As in Volume 9, Definition 4.2.2, each accumulation point of $S$ is the limit of a strictly increasing sequence in $S$, and $\operatorname{acc}(y)$ is the least accumulation point of $\operatorname{supp}(y)$. For a subgroup $A \subseteq \mathbb{R}$ with $p^{-j}\Gamma \subseteq A$ let $H_{j,A}$ be the set of the $y \in H_j$ such that each accumulation point of $\operatorname{supp}(y)$ lies in $A$.

The field $k(u, v)$ and each finitely generated extension of it in $H$ are countable, so their algebraic closures in $H$ are countable, while $u^Nk[[u]]$ is uncountable for each $N \ge 1$. So, as in Section 6.5, for each finitely generated subfield $L_1 \subseteq H$ and each $N \ge 1$ there is $\psi \in u^Nk[[u]]$ that is transcendental over $L_1$.

### The data

**Definition 6.6.1 (admissible data).** *Admissible data* are:

1. a strictly increasing sequence $(\gamma_n)_{n \ge 0}$ of positive real numbers with $\gamma_n \in p^n\Gamma$ and $\lim_n\gamma_n = \alpha$;
2. a sequence $(g_j)_{j \ge 0}$ in $\Gamma$ with $g_0 = 0$ and $g_{j+1} - g_j \in (\alpha p^{-j}, 2\alpha p^{-j})$ for each $j$; we put $g_\infty = \lim_jg_j$;
3. a real number $\beta > g_\infty + 1$ outside the $\mathbb{Q}$-span of $1$, $\sqrt2$, $\alpha$ and $g_\infty$, and a strictly increasing sequence $(b_n)$ in $1 + p\Gamma$ with $b_0 > g_\infty$ and $\lim_nb_n = \beta$;
4. an integer $N > g_\infty$ and an element $\psi \in u^Nk[[u]]$ that is transcendental over $k(u, v, w, s, \zeta)$, with $w$, $s$ and $\zeta$ as below.

For admissible data put

$$\eta = \sum_{n \ge 0}x^{\gamma_n}, \quad w = \eta^p, \quad \xi_j = \sum_{n \ge j}x^{\gamma_n/p^j}, \quad \eta_j = x^{g_j}\xi_j, \quad s = \sum_{j \ge 0}\eta_j, \quad \zeta = \sum_{n \ge 0}x^{b_n},$$

$$t = s + \zeta + \psi, \qquad E = L(w) = k(u, v, w), \qquad F = E(t) = k(u, v, w, t).$$

We also put $\tau = t - \eta$, $E' = L(t) = k(u, v, t)$, and

$$d_j = pg_{j+1} - g_j, \qquad e_j = pg_{j+1} + \gamma_jp^{-j}, \qquad c_* = \min((p + 1)g_1, pg_2), \qquad a_1 = c_* + \alpha/p.$$

Status: a definition. The sequences of parts 1 to 3 exist, since $p^n\Gamma$ and $1 + p\Gamma$ are dense in $\mathbb{R}$. The element $\psi$ of part 4 exists by the Setting. The data are those of the plan of target G6. The condition on $\beta$ is the choice of the plan for the claim that the pair is not in the complete case (Proposition 6.6.6).

Lean: not in Lean.

For $n \ge j$ the exponent $\gamma_n/p^j$ lies in $p^{n-j}\Gamma \subseteq \Gamma$. So $\xi_j$ and $\eta_j$ lie in $H$, and $\eta_0 = \xi_0 = \eta$. Also $d_0 = pg_1$ and $e_0 = pg_1 + \gamma_0$, and $d_j$, $e_j$, $c_*$ lie in $\Gamma$.

**Lemma 6.6.2 (elementary facts).** Let the data be admissible.

- (F1) $\alpha < g_1 < 2\alpha$. For $j' > j$ we have $g_{j'} - g_j > \alpha p^{-j}$, and $g_\infty - g_j > \alpha p^{-j}\cdot p/(p - 1)$.
- (F2) The support of $\eta_j$ lies in the interval $I_j = [g_j + \gamma_jp^{-j}, g_j + \alpha p^{-j})$, and $\nu(\eta_j) = g_j + \gamma_jp^{-j}$. The intervals $I_j$ are disjoint, and each point of $I_j$ is smaller than each point of $I_{j+1}$. The sum $s$ lies in $H$, $\nu(\zeta) = b_0 > g_\infty$, $\nu(\psi) \ge N > g_\infty$, and $\nu(\tau) = \nu(\eta_1) = g_1 + \gamma_1/p > \alpha$.
- (F3) Each accumulation point of $\operatorname{supp}(\tau)$ lies in the set $\{g_j + \alpha p^{-j} : j \ge 1\} \cup \{g_\infty, \beta\}$. So each of them is at least $g_1 + \alpha/p$.
- (F4) $\eta_{j+1}^p = x^{d_j}\eta_j - x^{e_j}$ for $j \ge 0$. In particular $\eta_1^p = x^{pg_1}\eta - x^{e_0}$.
- (F5) $a_1 \notin \Gamma + \mathbb{Z}\alpha$ and $a_1 \notin \mathbb{Q}\Gamma$. For each $j \ge 0$, $\alpha p^{-j} \notin p^{-j}\Gamma + \mathbb{Z}\alpha p^{1-j}$.

Status: proved here. Elementary.

Lean: not in Lean.

*Proof.* (F1) $g_1 = g_1 - g_0 \in (\alpha, 2\alpha)$. For $j' > j$, $g_{j'} - g_j = \sum_{i=j}^{j'-1}(g_{i+1} - g_i) > \alpha p^{-j}$, and $g_\infty - g_j > \sum_{i \ge j}\alpha p^{-i} = \alpha p^{-j}\cdot p/(p - 1)$.

(F2) The support of $\eta_j$ is $\{g_j + \gamma_np^{-j} : n \ge j\}$, and $\gamma_j \le \gamma_n < \alpha$. By (F1), $g_j + \alpha p^{-j} < g_{j+1} \le \min I_{j+1}$. So the intervals are disjoint and ordered as stated. A strictly decreasing sequence in $\bigcup_j\operatorname{supp}(\eta_j)$ starts in some $I_{j_1}$ and then stays in the finite union of the well ordered sets $\operatorname{supp}(\eta_j)$ with $j \le j_1$, so it is finite. So $\operatorname{supp}(s)$ is well ordered, and $s \in H$. The claims on $\zeta$ and $\psi$ are clear, and $\psi \ne 0$. All points of $\operatorname{supp}(\zeta)$ and $\operatorname{supp}(\psi)$ are above $g_\infty > \max I_1$, so $\nu(\tau) = \nu(\eta_1) = g_1 + \gamma_1/p$, which is larger than $\alpha$ since $g_1 > \alpha$ and $\gamma_1 > 0$.

(F3) The support of $\eta_j$ has the single accumulation point $g_j + \alpha p^{-j}$. By (F2) the supports of the $\eta_j$ with $j \ge 1$ lie in the ordered disjoint intervals $I_j$ below $g_\infty$, so each accumulation point of their union lies in some closed interval $\bar I_j$, where it is the one of $\operatorname{supp}(\eta_j)$, or it is $g_\infty$. The support of $\zeta$ has the single accumulation point $\beta$, and $\operatorname{supp}(\psi) \subseteq \mathbb{Z}$ has none. Since $\operatorname{supp}(\tau)$ lies in the union of these supports, each of its accumulation points is in the set. By (F1), $g_j \ge g_2 > g_1 + \alpha/p$ for $j \ge 2$, and $g_\infty > g_2$ and $\beta > g_\infty$.

(F4) $\eta_{j+1}^p = x^{pg_{j+1}}\sum_{n \ge j+1}x^{\gamma_n/p^j}$, since Frobenius is additive and continuous on $H$ and fixes the coefficient $1$. Also $x^{d_j}\eta_j = x^{pg_{j+1}}\sum_{n \ge j}x^{\gamma_n/p^j}$. The difference is the term $n = j$, which is $x^{e_j}$. For $j = 0$ we have $g_0 = 0$ and $\eta_0 = \eta$.

(F5) We have $c_* \in \Gamma$. If $\alpha/p = \gamma + m\alpha$ with $\gamma \in \Gamma$ and $m \in \mathbb{Z}$, then $(1/p - m)\alpha = \gamma \in \mathbb{Q}(\sqrt2)$ with $1/p - m \ne 0$, so $\sqrt3 \in \mathbb{Q}(\sqrt2)$, which is false. The claim $a_1 \notin \mathbb{Q}\Gamma$ is the same argument with $\gamma \in \mathbb{Q}\Gamma$ and $m = 0$. If $\alpha p^{-j} = \gamma + m\alpha p^{1-j}$ with $\gamma \in p^{-j}\Gamma$, then $\alpha p^{-j}(1 - mp) = \gamma$ with $1 - mp \ne 0$, and the same contradiction follows. $\square$

### Supports of Hahn series

**Lemma 6.6.3 (the support lemma).** Let $j \ge 0$ and let $A \subseteq \mathbb{R}$ be a subgroup with $p^{-j}\Gamma \subseteq A$.

1. Let $S_1, \dots, S_r \subseteq \mathbb{R}$ be well ordered. Then $S_1 + \dots + S_r$ is well ordered. Each accumulation point $a$ of it is a sum $a = a_1 + \dots + a_r$, where each $a_i$ lies in $S_i$ or is an accumulation point of $S_i$, $a_i \ge \min S_i$, and at least one $a_i$ is an accumulation point of $S_i$. Each accumulation point of $S_1 \cup \dots \cup S_r$ is an accumulation point of some $S_i$.
2. $H_{j,A}$ is a subfield of $H_j$, and it is closed in $H_j$ for the valuation topology.
3. Let $Z \subseteq H_{j,A}$. Then the field $k(Z)$, its closure in $\Omega$ and its henselization in $\Omega$ lie in $H_{j,A}$.
4. Let $y \in H_j$, and let $a \notin A$ be an accumulation point of $\operatorname{supp}(y)$. Then $\nu(y - c) < a$ for each $c \in H_{j,A}$.
5. Let $y, z \in H_j$, and let $a$ be an accumulation point of $\operatorname{supp}(y)$ that is not an accumulation point of $\operatorname{supp}(z)$. Then $a$ is an accumulation point of $\operatorname{supp}(y + z)$.
6. Let $S \subseteq \mathbb{R}$ be well ordered, and let $b \in \mathbb{R}$ be such that each accumulation point of $S$ is larger than $b$. Then $S \cap (-\infty, b]$ is finite.

Status: proved here, given Volume 9, Lemma 4.2.17 and Theorem 4.2.11, part 3. Part 6 is Volume 9, Lemma 4.2.15, part 1, in another form. The lemma is the support lemma of the plan of target G6.

Lean: not in Lean.

*Proof.* We use one fact: each sequence $(x_n)$ in a well ordered set has a nondecreasing subsequence. Indeed, colour a pair $n < n'$ by whether $x_n \le x_{n'}$. By the infinite Ramsey theorem there is an infinite set of indices on which all pairs have one colour, and the colour "$x_n > x_{n'}$" would give a strictly decreasing sequence.

(1) Let $(s^{(n)})$ be a strictly decreasing sequence in $S_1 + \dots + S_r$, with $s^{(n)} = \sum_is_i^{(n)}$ and $s_i^{(n)} \in S_i$. Passing $r$ times to a subsequence, we may assume that each sequence $(s_i^{(n)})_n$ is nondecreasing. Then $(s^{(n)})$ is nondecreasing, which is false. So the sum is well ordered. Now let $a$ be an accumulation point of the sum, and let $(s^{(n)})$ be a strictly increasing sequence in the sum with the limit $a$. As before we may assume that each $(s_i^{(n)})_n$ is nondecreasing. Each of them is bounded above by $a - \sum_{l \ne i}\min S_l$, so it has a limit $a_i \ge s_i^{(1)} \ge \min S_i$, and $\sum_ia_i = a$. If $(s_i^{(n)})_n$ is eventually constant, then $a_i \in S_i$. Otherwise it takes infinitely many values, and $a_i$ is an accumulation point of $S_i$. Not all of the sequences are eventually constant, since their sum is strictly increasing. For the union, a strictly increasing sequence in $S_1 \cup \dots \cup S_r$ has a subsequence in one $S_i$.

(2) The set $H_{j,A}$ contains $k$. Since $\operatorname{supp}(y \pm z) \subseteq \operatorname{supp}(y) \cup \operatorname{supp}(z)$, and an accumulation point of a subset is one of the set, part 1 shows that $H_{j,A}$ is closed under addition and subtraction. Since $\operatorname{supp}(yz) \subseteq \operatorname{supp}(y) + \operatorname{supp}(z)$, part 1 shows that each accumulation point of $\operatorname{supp}(yz)$ is a sum $a_1 + a_2$ of points of $p^{-j}\Gamma \subseteq A$ or accumulation points in $A$, so it lies in $A$. Let $y \in H_{j,A}$ be nonzero, with the least term $c_0x^g$. Then $y = c_0x^g(1 - \varepsilon)$ with $\varepsilon = 1 - y/(c_0x^g) \in H_{j,A}$ and $\nu(\varepsilon) > 0$, and $y^{-1} = c_0^{-1}x^{-g}\sum_{n \ge 0}\varepsilon^n$ in $H_j$. The support of $\varepsilon^n$ lies in $[n\nu(\varepsilon), \infty)$. Let $a$ be an accumulation point of $\operatorname{supp}(\sum_n\varepsilon^n)$, and let $b > a$. Below $b$ this support lies in the union of the supports of the finitely many $\varepsilon^n$ with $n \le b/\nu(\varepsilon)$. So $a$ is an accumulation point of one of them, by part 1, and it lies in $A$. So $y^{-1} \in H_{j,A}$. For the closedness, let $y_n \in H_{j,A}$ converge to $y \in H_j$, and let $a$ be an accumulation point of $\operatorname{supp}(y)$. Choose $n$ with $\nu(y - y_n) > a$. Then $y$ and $y_n$ have the same coefficients below $a$, so $a$ is an accumulation point of $\operatorname{supp}(y_n)$, and $a \in A$.

(3) By part 2, $k(Z) \subseteq H_{j,A}$. The field $H_j$ is complete by Volume 9, Lemma 4.2.17 (in the form for $H_j$ and the group $p^{-j}\Gamma$). So it is closed in $\Omega$: a limit in $\Omega$ of a sequence in $H_j$ is the limit of a Cauchy sequence of $H_j$, and this limit lies in $H_j$. So the closure of $k(Z)$ in $\Omega$ lies in $H_j$, and by part 2 it lies in $H_{j,A}$. By Volume 9, Theorem 4.2.11, part 3, the henselization of $k(Z)$ lies in the completion of $k(Z)$. So each element of the henselization in $\Omega$ is the limit of a sequence in $k(Z)$, and it lies in the closure of $k(Z)$ in $\Omega$.

(4) Let $c \in H_{j,A}$ with $\nu(y - c) \ge a$. Then $y$ and $c$ have the same coefficients on $(-\infty, a)$. The point $a$ is the limit of a strictly increasing sequence in $\operatorname{supp}(y)$, whose points lie below $a$, so it is an accumulation point of $\operatorname{supp}(c)$. Then $a \in A$, which is false.

(5) There is $\delta > 0$ such that $\operatorname{supp}(z) \cap (a - \delta, a)$ is finite. On $(a - \delta, a)$ the coefficients of $y + z$ and of $y$ agree except at finitely many points. So for each $\delta' \in (0, \delta)$ infinitely many points of $\operatorname{supp}(y) \cap (a - \delta', a)$ lie in $\operatorname{supp}(y + z)$.

(6) An infinite subset of $S \cap (-\infty, b]$ contains a sequence of distinct points, which has a nondecreasing subsequence, so a strictly increasing one. Its limit is an accumulation point of $S$ that is at most $b$. $\square$

### A stacking lemma

**Lemma 6.6.4 (stacking).** Let $(E_0, t_0)$ be a step of a pair $(F_0, \nu) \in \mathcal{C}(m, k)$, with the levels $E_{0,j} = E_0^{1/p^j}$, $K_{0,j} = h(E_{0,j})$ and the distances $\lambda_j$ of the Setting of Section 6.3. Let $j \ge 0$, and assume $t_0 = s' + \eta' + R$ with $s' \in E_{0,j}$, $\eta' \in E_{0,j+1}$ and $R \in \Omega_{F_0}$, such that $\Lambda = \sup\nu(\eta' - E_{0,j})$ is finite and not attained, and $\nu(R) > \Lambda$. Then:

1. $\lambda_j = \Lambda$, and $\nu(t_0 - e) = \nu(\eta' - (e - s'))$ for each $e \in E_{0,j}$.
2. The level $j$ of the step has degree $p$ and the letter $\mathrm{D}$. The element $\eta^* = s' + \eta'$ is a limit at level $j$, $(\eta^*)^p \in E_{0,j}$, $\eta^* \notin K_{0,j}$, and $\lambda_{j+1} > \lambda_j$.

Status: proved here, given Lemmas 6.1.2 and 6.3.1. It is the stacking lemma of the plan of target G6.

Lean: not in Lean.

*Proof.* (1) Let $e \in E_{0,j}$. Then $t_0 - e = (\eta' - (e - s')) + R$, and $e - s' \in E_{0,j}$. Since $\Lambda$ is not attained, $\nu(\eta' - (e - s')) < \Lambda < \nu(R)$, so $\nu(t_0 - e) = \nu(\eta' - (e - s'))$. As $e$ runs through $E_{0,j}$, so does $e - s'$. So $\nu(t_0 - E_{0,j}) = \nu(\eta' - E_{0,j})$, and $\lambda_j = \Lambda$.

(2) By Lemma 6.3.1, part 4, $(E_{0,j}, t_0)$ is a step of $(F_0E_{0,j}, \nu)$ with the distance $\lambda_j < \infty$, and $\Omega_{F_0E_{0,j}} = \Omega_{F_0}$. The element $\eta^*$ lies in $E_{0,j+1}$, so it is algebraic over $E_{0,j}$ and $(\eta^*)^p \in E_{0,j+1}^p = E_{0,j}$. Also $\nu(t_0 - \eta^*) = \nu(R) > \lambda_j$. By Lemma 6.1.2, part 4, the approximation type at level $j$ is algebraic. By Lemma 6.1.2, part 3, $\eta^*$ is a limit, and the least degree $d$ satisfies $d \le [K_{0,j}(\eta^*) : K_{0,j}] \le p$. By Lemma 6.1.2, part 2, $d = p^e$ with $e \ge 1$, so $d = p$ and $[K_{0,j}(\eta^*) : K_{0,j}] = p$. So $\eta^* \notin K_{0,j}$, the level has degree $p$, and the limit $\eta^*$ with $(\eta^*)^p \in K_{0,j}$ gives the letter $\mathrm{D}$. Finally $\lambda_{j+1} \ge \nu(t_0 - \eta^*) > \lambda_j$, since $\eta^* \in E_{0,j+1}$. $\square$

### The pair and the base E

**Lemma 6.6.5 (the element $\eta$).** $\operatorname{dist}(\eta, L) = \alpha$, and the supremum is not attained. Let $A_L$ be the algebraic closure of $L$ in $\Omega$. Then $\nu(\eta - b) < \alpha$ for each $b \in A_L$. In particular $\eta$ and $w = \eta^p$ are transcendental over $L$.

Status: proved here, given Volume 9, Lemma 4.2.15, part 2, and Proposition 4.2.41, part 1.

Lean: not in Lean.

*Proof.* The support of $\eta$ is $\{\gamma_n\}$, with the single accumulation point $\alpha$, so $\operatorname{acc}(\eta) = \alpha$. By Volume 9, Lemma 4.2.15, part 2, $\operatorname{dist}(\eta, L) = \alpha$, not attained. So $(L, \eta)$ is an admissible pair in the sense of Volume 9, Definition 4.2.3, and Volume 9, Proposition 4.2.41, part 1, gives $\nu(\eta - b) < \alpha$ for each $b \in A_L$. If $\eta$ were algebraic over $L$, then $b = \eta$ would give $\nu(\eta - b) = \infty$. So $\eta$ is transcendental over $L$, and so is $w$. $\square$

**Proposition 6.6.6 (the pair and the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$).** Let the data be admissible.

1. $(F, \nu) \in \mathcal{C}(4, k)$, with $\Gamma_F = \Gamma \cong \mathbb{Z}^2$, so the pair lies in the cell $(2, 2)$, and $(E, t)$ is a step of $(F, \nu)$.
2. For each $j \ge 0$, the distance of the level $j$ is $\lambda_j = g_j + \alpha p^{-j}$, the supremum is not attained, and $\lambda_j \notin \mathbb{Q}\Gamma$. The level $j$ has degree $p$ and the letter $\mathrm{D}$, with the limit $\sum_{i \le j}\eta_i \in E_{j+1}$.
3. The perfection word of $(E, t)$ is $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, and $\lambda_j$ increases strictly to $g_\infty$.

Status: proved here, given Lemmas 6.1.2 and 6.3.1 and Volume 9, Lemmas 4.2.15 and 4.2.17, Proposition 4.2.41 and Theorem 4.2.11. It is a theorem of the plan of target G6. The plan also states that the pair is not in the complete case, so that it lies in the part $\mathrm{Z}(2, 2)$ of Section 4.1; the marker $\zeta$ and the choice of $\beta$ serve this claim. That claim is a claim of the plan, not checked here.

Lean: not in Lean.

*Proof.* (1) The valuation of $F$ is the restriction of $\nu$ on $H$. The residue field of $H$ is $k$, so the residue field of $F$ is $k$. The group $\Gamma_F$ lies in $\Gamma$ and contains $\nu(u) = 1$ and $\nu(v) = \sqrt2$, so $\Gamma_F = \Gamma \cong \mathbb{Z}^2$, of rational rank 2. Distinct Laurent monomials in $u, v$ have distinct values, so $u$ and $v$ are algebraically independent over $k$. By Lemma 6.6.5, $w$ is transcendental over $L$. If $t$ were algebraic over $E$, then $\psi = t - s - \zeta$ would be algebraic over $k(u, v, w, s, \zeta)$, against the choice of $\psi$. So $\operatorname{trdeg}_kF = 4$, $\operatorname{trdeg}_kE = 3$, and $(F, \nu) \in \mathcal{C}(4, k)$, in the cell $(2, 2)$. The field $E$ contains $u$ and $v$, so $\Gamma_E = \Gamma$, and $F = E(t) \subseteq h(E(t))$. So $(E, t)$ is a step.

(2) Fix $j \ge 0$. The field $E_j = E^{1/p^j}$ is $k(u^{1/p^j}, v^{1/p^j}, w^{1/p^j})$, since $k$ is perfect. The elements $u^{1/p^j}$ and $v^{1/p^j}$ are monomials of $H_j$, and $w^{1/p^j} = \sum_nx^{\gamma_np^{1-j}}$ lies in $H_j$, since $\gamma_np^{1-j} \in p^{n+1-j}\Gamma \subseteq p^{-j}\Gamma$. Its support has the single accumulation point $\alpha p^{1-j}$. Put $A_j = p^{-j}\Gamma + \mathbb{Z}\alpha p^{1-j}$. By Lemma 6.6.3, part 3, $E_j$ and $K_j = h(E_j)$ lie in $H_{j,A_j}$.

Put $\eta' = \eta_j$. Its support has the single accumulation point $\Lambda = g_j + \alpha p^{-j}$, and $\Lambda \notin A_j$ by (F5), since $g_j \in \Gamma \subseteq A_j$. By Lemma 6.6.3, part 4, $\nu(\eta_j - e) < \Lambda$ for each $e \in E_j$. The truncations $c_M = \sum_{j \le n < M}x^{g_j + \gamma_n/p^j}$ have exponents in $\Gamma$, so they lie in $L \subseteq E_j$, and $\nu(\eta_j - c_M) = g_j + \gamma_M/p^j$ tends to $\Lambda$. So $\sup\nu(\eta_j - E_j) = \Lambda$, and it is not attained. Next, $\xi_j^{p^{j+1}} = \sum_{n \ge j}x^{p\gamma_n} = w - \sum_{n < j}x^{p\gamma_n} \in E$, so $\xi_j \in E_{j+1}$, and $\eta_j = x^{g_j}\xi_j \in E_{j+1}$. Put $s' = \sum_{i < j}\eta_i$, which lies in $E_j$ because $\eta_i \in E_{i+1} \subseteq E_j$ for $i < j$, and $R = \sum_{i > j}\eta_i + \zeta + \psi$. Then $t = s' + \eta_j + R$, and by (F2) $\nu(R) = \nu(\eta_{j+1}) > g_{j+1} > g_j + \alpha p^{-j} = \Lambda$. Lemma 6.6.4 gives $\lambda_j = \Lambda$, the degree $p$, the letter $\mathrm{D}$ and the limit $s' + \eta_j$. Since $\alpha \notin \mathbb{Q}\Gamma$ and $g_j \in \Gamma$, $\lambda_j \notin \mathbb{Q}\Gamma$.

(3) The word follows from part 2. By (F1), $g_{j+1} + \alpha p^{-j-1} > g_j + \alpha p^{-j}$, and $\lambda_j \to g_\infty$. $\square$

### The Taylor isometry

For $y \in L(X)$ we define the Hasse derivatives $D_ky \in L(X)$ by $y(X + T) = \sum_{k \ge 0}(D_ky)(X)\,T^k$ in $L(X)[[T]]$. The substitution $X \mapsto X + T$ is a ring map $L[X] \to L(X)[[T]]$ that sends each nonzero $g$ to a unit, since the constant term of $g(X + T)$ is $g(X)$. So it extends to $L(X)$. From $y(X + T)\,g(X + T) = f(X + T)$ for $y = f/g$ we get the Leibniz rule $D_kf = \sum_{i + l = k}D_iy\,D_lg$. For a polynomial $f$, $D_kf = 0$ for $k > \deg f$. By Lemma 6.6.5, evaluation at $\eta$ is an isomorphism $L(X) \to L(\eta)$, and we write $D_ky$ also for the element $(D_ky)(\eta)$ of $L(\eta)$.

**Lemma 6.6.7 (the Taylor isometry).** Let $\tau' \in \Omega$ with $\nu(\tau') > \alpha$, and put $t' = \eta + \tau'$. Let $y \in L(\eta)$ be nonzero, and for $K \ge 0$ put $S_K = \sum_{k=0}^K(D_ky)\,\tau'^k$.

1. $\nu(D_ky) > \nu(y) - k\alpha$ for each $k \ge 1$.
2. For each nonzero $g \in L[X]$, $g(t') \ne 0$. So $y(t') = f(t')/g(t')$ is defined for $y = f(\eta)/g(\eta)$, and $\nu(y(t') - S_K) > \nu(y) + (K + 1)(\nu(\tau') - \alpha)$ for each $K \ge 0$.
3. $\nu(y(t') - y) > \nu(y)$, so $\nu(y(t')) = \nu(y)$.
4. $t'$ is transcendental over $L$, and $\Phi : L(\eta) \to L(t')$, $y \mapsto y(t')$, is an isomorphism of valued fields over $L$.

Status: proved here, given Lemma 6.6.5. It is the Taylor isometry of the plan of target G6, with finite sums in the place of a convergent series, so that it holds for each $\tau' \in \Omega$.

Lean: not in Lean.

*Proof.* (1) The field $\Omega$ is algebraically closed, so $y = c\prod_i(X - b_i)^{m_i}$ in $A_L(X)$, evaluated at $\eta$, with $c \in L^\times$, distinct $b_i \in A_L$ and $m_i \in \mathbb{Z}$. In $A_L(X)[[T]]$ we have $y(X + T) = y(X)\prod_i(1 + T/(X - b_i))^{m_i}$, with the binomial series for $m_i < 0$. So $D_ky = y\,Q_k$, where $Q_k$ is a $\mathbb{Z}$-linear combination of finitely many products of exactly $k$ factors of the form $(X - b_i)^{-1}$. The element $\eta$ is transcendental over $A_L$, so we may evaluate at $\eta$. By Lemma 6.6.5 each factor has the value $-\nu(\eta - b_i) > -\alpha$ at $\eta$. So each product has a value larger than $-k\alpha$, and so has $Q_k(\eta)$, as a finite sum. This gives part 1.

(2) Let $f \in L[X]$ be nonzero. The finite Taylor formula $f(\eta + \tau') = \sum_{k \le \deg f}(D_kf)\tau'^k$ gives $f(t') - \sum_{k \le K}(D_kf)\tau'^k = \sum_{K < k \le \deg f}(D_kf)\tau'^k$. By part 1 each term has a value larger than $\nu(f) + k(\nu(\tau') - \alpha) \ge \nu(f) + (K + 1)(\nu(\tau') - \alpha)$. For $K = 0$ this gives $\nu(f(t') - f(\eta)) > \nu(f(\eta))$, so $f(t') \ne 0$ and $\nu(f(t')) = \nu(f(\eta))$. Now let $y = f/g$, evaluated at $\eta$, and put $N_1 = \max(\deg f, K + \deg g)$. By the Leibniz rule,

$$f(t') - g(t')\,S_K = \sum_{k=0}^{N_1}\tau'^k\Big(D_kf - \sum_{i + l = k,\ i \le K}D_iy\,D_lg\Big) = \sum_{k=0}^{N_1}\tau'^k\sum_{i + l = k,\ i > K}D_iy\,D_lg.$$

By part 1, applied to $y$ and to $g$, each term $\tau'^kD_iy\,D_lg$ with $i > K$ has a value larger than $\nu(y) + \nu(g) + k(\nu(\tau') - \alpha) \ge \nu(y) + \nu(g) + (K + 1)(\nu(\tau') - \alpha)$. Divide by $g(t')$, which has the value $\nu(g(\eta))$.

(3) Part 2 with $K = 0$, since $S_0 = y$ and $\nu(\tau') - \alpha > 0$.

(4) By part 2, $f(t') \ne 0$ for each nonzero $f \in L[X]$, so $t'$ is transcendental over $L$. So $\Phi$ is the $L$-isomorphism with $\eta \mapsto t'$, and it keeps $\nu$ by part 3. $\square$

**Remark 6.6.8 (the algebraic closure is needed).** Part 1 of Lemma 6.6.7 uses that all roots $b_i$ lie in $\Omega$, where Lemma 6.6.5 controls them. A review in the plan of target G6 found that a form of the lemma in which $\Omega$ is any field is false. Here is a counterexample of the same kind in characteristic $p$, for $p$ odd. Let $n \in \mathbb{F}_p$ be a non-square, $a \in \mathbb{F}_{p^2}$ with $a^2 = n$, and let $\Omega_0 = \mathbb{F}_p(\eta_0) \subseteq \mathbb{F}_{p^2}((y))$ with $\eta_0 = a + y$ and the $y$-adic valuation. The base $\mathbb{F}_p$ has the trivial valuation, and take $\alpha_0 = 1/2$. The element $\eta_0$ is transcendental over $\mathbb{F}_p$, and $\mathbb{F}_p$ is algebraically closed in $\Omega_0$. For $b \in \mathbb{F}_p$ we have $\nu(\eta_0 - b) = 0 < \alpha_0$, since $a \notin \mathbb{F}_p$. Put $\tau_0 = -(\eta_0^2 - n)/(2\eta_0) \in \Omega_0$. Since $\eta_0^2 - n = 2ay + y^2$, $\nu(\tau_0) = 1 > \alpha_0$. For $f = X^2 - n$ we get $\nu(f(\eta_0)) = 1$, while $\eta_0 + \tau_0 = (\eta_0^2 + n)/(2\eta_0)$ and $f(\eta_0 + \tau_0) = (\eta_0^2 - n)^2/(4\eta_0^2) = \tau_0^2$ has the value $2$. So part 3 fails. The roots $\pm a$ of $f$ lie outside $\Omega_0$, and $\nu(\eta_0 - a) = 1 > \alpha_0$.

**Corollary 6.6.9 (the base $E'$).** Apply Lemma 6.6.7 with $\tau' = \tau$, which is allowed by (F2). Then $t' = t$ and $\Phi(L(\eta)) = E'$.

1. $t$ is transcendental over $L$, $w$ is transcendental over $E'$, $F = E'(w)$, and $(E', w)$ is a step of $(F, \nu)$.
2. Put $Y = \tau^p - \eta_1^p - x^{pg_1}\tau$. Then $Y = \sum_{j \ge 2}\eta_j^p + \zeta^p + \psi^p - x^{pg_1}\big(\sum_{j \ge 1}\eta_j + \zeta + \psi\big)$, and $\{w - c : c \in E'\} = \{-(Y + \Phi(z)) : z \in L(\eta)\}$. So $\lambda'_0 := \sup\nu(w - E') = \sup_{z \in L(\eta)}\nu(Y + \Phi(z))$.

Status: proved here, given Lemma 6.6.7 and Proposition 6.6.6.

Lean: not in Lean.

*Proof.* (1) The first claim is Lemma 6.6.7, part 4. The field $F = k(u, v, w, t)$ has transcendence degree 4 by Proposition 6.6.6, and $E' = L(t)$ has 3, so $w$ is transcendental over $E'$, and $F = E'(w) \subseteq h(E'(w))$. The field $E'$ contains $u$ and $v$, so $\Gamma_{E'} = \Gamma$.

(2) Frobenius is additive and continuous on $H$, so $\tau^p = \sum_{j \ge 1}\eta_j^p + \zeta^p + \psi^p$, which gives the formula for $Y$. We have $w = \eta^p \in L(\eta)$ and $\Phi(w) = t^p = (\eta + \tau)^p = w + \tau^p$. Each $c \in E'$ is $\Phi(z_0)$ for exactly one $z_0 \in L(\eta)$, and $w - c = \Phi(w - z_0) - \tau^p$. By (F4), $\eta_1^p = x^{pg_1}\eta - x^{e_0}$ lies in $L(\eta)$, and $\Phi(\eta_1^p) = x^{pg_1}t - x^{e_0} = \eta_1^p + x^{pg_1}\tau$. Put $z = z_0 - w + \eta_1^p$. Then $\Phi(z) = \Phi(z_0 - w) + \eta_1^p + x^{pg_1}\tau$, so $-(Y + \Phi(z)) = \Phi(w - z_0) - \tau^p = w - c$. As $z_0$ runs through $L(\eta)$, so does $z$. $\square$

### The base k(u, v, t)

**Theorem 6.6.10 (the test case).** Let the data be admissible with $(p + 1)g_1 \ne pg_2$. Let $E'_j = E'^{1/p^j}$ and $\lambda'_j = \sup\nu(w - E'_j)$ be the levels and distances of the step $(E', w)$ of $(F, \nu)$.

1. $\lambda'_0 = a_1 = \min((p + 1)g_1, pg_2) + \sqrt3/p$. The supremum is not attained, and $a_1 \notin \mathbb{Q}\Gamma$.
2. The level $0$ of $(E', w)$ has degree $p$ and the letter $\mathrm{D}$, and $\lambda'_1 > \lambda'_0$. More precisely, put $\epsilon = -1$ if $(p + 1)g_1 < pg_2$ and $\epsilon = 1$ if $pg_2 < (p + 1)g_1$. There is $\ell^\circ \in k[u^{\pm1}, v^{\pm1}]$, a finite truncation defined in the proof, such that
$$c = t^p - x^{pg_1}t + x^{e_0} - \ell^\circ - \epsilon\,x^{c_*}\big(t^{1/p} - x^{\gamma_0/p}\big)$$
lies in $E'_1 = k(u^{1/p}, v^{1/p}, t^{1/p})$ and satisfies $\nu(w - c) > a_1$.
3. $w$ is not in the closure of $E'$, and $w$ is not a limit of a pCs in $E'$ of transcendental type. So $(E', w)$ is not a witness of $\mathcal{D}_3$ (Volume 9, Definition 14.9.3).

Status: proved here, given Lemmas 6.6.3, 6.6.4 and 6.6.7, Corollary 6.6.9 and Volume 9, Lemma 3.58.4. It holds for all admissible data with $(p + 1)g_1 \ne pg_2$, with no generic choice. It is a theorem of the plan of target G6, checked by a review in the plan. The inequality $p\beta > pg_1 + g_\infty$ in Step 1 and the use of $\gamma_1 < \gamma_2$ are fixes of that review. The hypothesis $(p + 1)g_1 \ne pg_2$ is needed for parts 1 and 2, and part 3 holds without it (Remark 6.8.9).

Lean: not in Lean.

*Proof.* Step 1: the accumulation points of $Y$. Split $Y$ into five pieces:

- $Y_1 = -x^{pg_1}\eta_1 = -\sum_{n \ge 1}x^{(p+1)g_1 + \gamma_n/p}$, with the single accumulation point $(p + 1)g_1 + \alpha/p$ and the least exponent $(p + 1)g_1 + \gamma_1/p$;
- $Y_2 = \eta_2^p = \sum_{n \ge 2}x^{pg_2 + \gamma_n/p}$, with the single accumulation point $pg_2 + \alpha/p$ and the least exponent $pg_2 + \gamma_2/p$;
- $Y_3 = \sum_{j \ge 3}\eta_j^p$, whose accumulation points lie in $\{pg_j + \alpha p^{1-j} : j \ge 3\} \cup \{pg_\infty\}$, by (F2) multiplied by $p$, and whose exponents are larger than $pg_3$;
- $Y_4 = -x^{pg_1}\sum_{j \ge 2}\eta_j$, whose accumulation points lie in $\{pg_1 + g_j + \alpha p^{-j} : j \ge 2\} \cup \{pg_1 + g_\infty\}$, and whose exponents are larger than $pg_1 + g_2$;
- $Y_5 = \zeta^p + \psi^p - x^{pg_1}(\zeta + \psi)$, whose accumulation points lie in $\{p\beta, pg_1 + \beta\}$, and whose exponents are larger than $pg_1 + g_\infty$.

All supports lie in $\Gamma$: the exponents of $\eta_j^p$ are $pg_j + \gamma_np^{1-j}$ with $n \ge j$, and $\gamma_np^{1-j} \in p^{n-j+1}\Gamma$. By (F1), $p(g_3 - g_2) > \alpha/p$ and $g_2 - g_1 > \alpha/p$. So $pg_j + \alpha p^{1-j} > pg_3 > pg_2 + \alpha/p$ for $j \ge 3$, and $pg_\infty > pg_3$. Also $pg_1 + g_j + \alpha p^{-j} > pg_1 + g_2 > (p + 1)g_1 + \alpha/p$ for $j \ge 2$, and $pg_1 + g_\infty > pg_1 + g_2$. Clearly $pg_1 + \beta > pg_1 + g_\infty$. For $p\beta$, by (F1) $(p - 1)(g_\infty - g_1) > \alpha$ and $g_1 < 2\alpha$, so

$$p\beta - pg_1 - g_\infty > p(g_\infty + 1) - pg_1 - g_\infty = (p - 1)(g_\infty - g_1) - g_1 + p > \alpha - 2\alpha + p = p - \alpha > 0.$$

So each accumulation point of $Y_3$ is larger than $pg_2 + \alpha/p$, and each accumulation point of $Y_4$ and $Y_5$ is larger than $(p + 1)g_1 + \alpha/p$. All of them are larger than $a_1$. Since $(p + 1)g_1 \ne pg_2$, exactly one of $Y_1$ and $Y_2$ has the accumulation point $a_1$, and the other has the accumulation point $\max((p + 1)g_1, pg_2) + \alpha/p > a_1$. By Lemma 6.6.3, parts 1 and 5, we get:

- (i) $a_1$ is an accumulation point of $\operatorname{supp}(Y)$;
- (ii) each other accumulation point of $\operatorname{supp}(Y)$ is larger than $a_1$;
- (iii) $\nu(Y) \ge c_* + \gamma_1/p$, since the least exponents of $Y_1$ and $Y_2$ are $(p + 1)g_1 + \gamma_1/p$ and $pg_2 + \gamma_2/p > pg_2 + \gamma_1/p$, by $\gamma_1 < \gamma_2$, and the exponents of $Y_3$, $Y_4$, $Y_5$ are larger than $a_1 > c_* + \gamma_1/p$;
- (iv) $\nu(Y) < a_1$, by (i).

Step 2: the lower bound. Let $b < a_1$. By (ii) and Lemma 6.6.3, part 6, $\operatorname{supp}(Y) \cap (-\infty, b]$ is finite. Let $\ell_b \in k[u^{\pm1}, v^{\pm1}] \subseteq L$ be minus the sum of the terms of $Y$ with these exponents. Then $\Phi(\ell_b) = \ell_b$ and $\nu(Y + \ell_b) > b$. By Corollary 6.6.9, part 2, $\lambda'_0 \ge a_1$.

Step 3: the upper bound. Let $z \in L(\eta)$. We show $\nu(Y + \Phi(z)) < a_1$. For $z = 0$ this is (iv). If $\nu(z) < \nu(Y)$, then $\nu(\Phi(z)) = \nu(z)$ by Lemma 6.6.7, part 3, and $\nu(Y + \Phi(z)) = \nu(z) < a_1$. So let $\nu(z) \ge \nu(Y) \ge c_* + \gamma_1/p$. We claim that $a_1$ is not an accumulation point of $\operatorname{supp}(\Phi(z))$. Given the claim, (i) and Lemma 6.6.3, part 5, show that $a_1$ is an accumulation point of $\operatorname{supp}(Y + \Phi(z))$, so this support has points below $a_1$, and $\nu(Y + \Phi(z)) < a_1$.

Proof of the claim. Choose $K \ge 0$ with $\nu(z) + (K + 1)(\nu(\tau) - \alpha) > a_1 + 1$. By Lemma 6.6.7, part 2, $\Phi(z)$ and $S_K = \sum_{k \le K}f_k\tau^k$, with $f_k = D_kz$, have the same coefficients below $a_1 + 1$. So it is enough that $a_1$ is not an accumulation point of $\operatorname{supp}(S_K)$. By Lemma 6.6.3, part 1, such a point would be an accumulation point of $\operatorname{supp}(f_k\tau^k)$ for some $k \le K$ with $f_k \ne 0$. The field $L(\eta)$ is generated over $k$ by $u$, $v$ and $\eta$, and the support of $\eta$ has the single accumulation point $\alpha$. By Lemma 6.6.3, part 3, $L(\eta) \subseteq H_{0,\Gamma + \mathbb{Z}\alpha}$. For $k = 0$ the accumulation points of $\operatorname{supp}(f_0)$ lie in $\Gamma + \mathbb{Z}\alpha$, and $a_1 \notin \Gamma + \mathbb{Z}\alpha$ by (F5). Let $k \ge 1$, and let $a$ be an accumulation point of $\operatorname{supp}(f_k\tau^k) \subseteq \operatorname{supp}(f_k) + \operatorname{supp}(\tau) + \dots + \operatorname{supp}(\tau)$. By Lemma 6.6.3, part 1, $a = s^* + t_1^* + \dots + t_k^*$, where $s^*$ lies in $\operatorname{supp}(f_k)$ or is an accumulation point of it, each $t_i^*$ lies in $\operatorname{supp}(\tau)$ or is an accumulation point of it, at least one of them is an accumulation point, $s^* \ge \nu(f_k)$ and $t_i^* \ge \nu(\tau)$.

- Case (a): some $t_i^*$ is an accumulation point of $\operatorname{supp}(\tau)$. Then $t_i^* \ge g_1 + \alpha/p$ by (F3), the other $t_l^*$ are at least $\nu(\tau) > \alpha$ by (F2), and $s^* \ge \nu(f_k) > \nu(z) - k\alpha$ by Lemma 6.6.7, part 1. So
$$a > \nu(z) - k\alpha + (k - 1)\alpha + g_1 + \alpha/p \ge c_* + \gamma_1/p - \alpha + g_1 + \alpha/p = a_1 + \gamma_1/p + (g_1 - \alpha) > a_1,$$
by (F1).
- Case (b): each $t_i^*$ is a point of $\operatorname{supp}(\tau) \subseteq \Gamma$. Then $s^*$ is an accumulation point of $\operatorname{supp}(f_k)$, so $s^* \in \Gamma + \mathbb{Z}\alpha$, and $a \in \Gamma + \mathbb{Z}\alpha$. By (F5), $a \ne a_1$.

This proves the claim. With Steps 2 and 3, $\lambda'_0 = a_1$, and the supremum is not attained. By (F5), $a_1 \notin \mathbb{Q}\Gamma$. This is part 1.

Step 4: the level $1$. Put $Y^\circ = Y - \epsilon x^{c_*}\xi_1$. If $(p + 1)g_1 < pg_2$, then $\epsilon x^{c_*}\xi_1 = -x^{pg_1}\eta_1 = Y_1$, so $Y^\circ = Y_2 + Y_3 + Y_4 + Y_5$. If $pg_2 < (p + 1)g_1$, then $x^{c_*}\xi_1 = \sum_{n \ge 1}x^{pg_2 + \gamma_n/p} = Y_2 + x^{pg_2 + \gamma_1/p}$, so $Y^\circ = Y_1 + Y_3 + Y_4 + Y_5 - x^{pg_2 + \gamma_1/p}$. In both cases $\operatorname{supp}(Y^\circ) \subseteq \Gamma$, and by Step 1 each accumulation point of $\operatorname{supp}(Y^\circ)$ is at least

$$a_2 = \min\big(\max((p + 1)g_1, pg_2) + \alpha/p,\ pg_3 + \alpha/p^2,\ pg_1 + g_2 + \alpha/p^2\big).$$

Indeed, by (F1) the numbers $pg_j + \alpha p^{1-j}$ for $j \ge 3$ and $pg_1 + g_j + \alpha p^{-j}$ for $j \ge 2$ increase with $j$ (for example $p(g_{j+1} - g_j) > \alpha p^{1-j} > \alpha p^{1-j} - \alpha p^{-j}$), the limit $pg_\infty$ is larger than each $pg_j + \alpha p^{1-j}$, the limit $pg_1 + g_\infty$ is larger than each $pg_1 + g_j + \alpha p^{-j}$, and the points of $Y_5$ are larger than $pg_1 + g_\infty$ (Step 1). Only this comparison within each family is used: across the two families the limits are not ordered in general (Remark 6.9.3). By Step 1, $a_2 > a_1$. Also $c_* + \nu(\tau)/p = c_* + g_1/p + \gamma_1/p^2 > c_* + \alpha/p = a_1$, since $g_1 > \alpha$. Choose $a'$ with $a_1 < a' < a_2$ and $a' \le c_* + \nu(\tau)/p$. By Lemma 6.6.3, part 6, $\operatorname{supp}(Y^\circ) \cap (-\infty, a')$ is finite. Let $\ell^\circ \in k[u^{\pm1}, v^{\pm1}]$ be the sum of the terms of $Y^\circ$ with these exponents, so $\nu(Y^\circ - \ell^\circ) \ge a'$.

We have $w = (t - \tau)^p = t^p - \tau^p$, and by (F4) $\eta_1^p + x^{pg_1}\tau = x^{pg_1}t - x^{e_0}$. So

$$w = t^p - x^{pg_1}t + x^{e_0} - Y.$$

Also $t^{1/p} = \eta^{1/p} + \tau^{1/p}$ and $\eta^{1/p} = x^{\gamma_0/p} + \xi_1$. With $c$ as in part 2,

$$w - c = -Y + \ell^\circ + \epsilon x^{c_*}(\xi_1 + \tau^{1/p}) = -(Y^\circ - \ell^\circ) + \epsilon x^{c_*}\tau^{1/p},$$

which has a value at least $\min(a', c_* + \nu(\tau)/p) = a' > a_1$. Since $k$ is perfect, $E'_1 = k(u^{1/p}, v^{1/p}, t^{1/p})$. Since $c_*$, $pg_1$ and $e_0$ lie in $\Gamma$ and $x^{\gamma_0/p}$ is a Laurent monomial in $u^{1/p}$ and $v^{1/p}$, $c \in E'_1$.

Step 5: the letter. Apply Lemma 6.6.4 to the step $(E', w)$ of $(F, \nu)$ (Corollary 6.6.9, part 1) with $j = 0$, $s' = 0$, $\eta' = c \in E'_1$ and $R = w - c$. For $r \in E'$ we have $\nu(w - r) < a_1 < \nu(R)$ by part 1, so $\nu(c - r) = \nu((w - r) - R) = \nu(w - r)$. So $\sup\nu(c - E') = a_1$ is finite and not attained, and $\nu(R) > a_1$. Lemma 6.6.4 gives the degree $p$, the letter $\mathrm{D}$ at level $0$ and $\lambda'_1 > \lambda'_0$. This is part 2.

Step 6: part 3. Since $\lambda'_0 < \infty$, $w$ is not in the closure of $E'$. Let $(c_n)$ be a pCs in $E'$ of transcendental type with the limit $w$. By Volume 9, Lemma 3.58.4, part 1, the approximation type of $w$ over $E'$ is transcendental. By part 2 and Definition 6.1.3 it is algebraic. This is a contradiction. So neither alternative of Volume 9, Definition 14.9.3, part 1, holds for $(E', w)$. $\square$

**Example 6.6.11 (the element $c$ for $p = 2$).** Let $p = 2$. Take $\gamma_0 = 1$, $\gamma_1 = 4 - 2\sqrt2 \in 2\Gamma$, and $\gamma_2 \in 4\Gamma$ with $\gamma_1 < \gamma_2 < \sqrt3$; then $\gamma_1 \approx 1.172$ lies in $(\gamma_0, \sqrt3)$. Take $g_1 = 1 + \sqrt2$, $g_2 = 2 + \sqrt2$ and $g_3 = 3\sqrt2$. These are admissible: $g_1 \approx 2.414 \in (\sqrt3, 2\sqrt3)$, $g_2 - g_1 = 1 \in (\sqrt3/2, \sqrt3)$ and $g_3 - g_2 = 2\sqrt2 - 2 \approx 0.828 \in (\sqrt3/4, \sqrt3/2)$. The other data are any admissible continuation. Then:

- $(p + 1)g_1 = 3 + 3\sqrt2 \approx 7.243$ and $pg_2 = 4 + 2\sqrt2 \approx 6.828$, so $c_* = 4 + 2\sqrt2$, $\epsilon = 1$ and $a_1 = 4 + 2\sqrt2 + \sqrt3/2 \approx 7.695$.
- $\nu(\tau) = g_1 + \gamma_1/2 = 3$, and $a_2 = 3 + 3\sqrt2 + \sqrt3/2 \approx 8.109$, since $pg_3 + \sqrt3/4 \approx 8.918$ and $pg_1 + g_2 + \sqrt3/4 \approx 8.676$. We take $a' = 5 + 2\sqrt2 \approx 7.828$, which satisfies $a_1 < a' < a_2$ and $a' \le c_* + 3/2$.
- $Y^\circ = Y_1 + Y_3 + Y_4 + Y_5 - x^{6 + \sqrt2}$, since $pg_2 + \gamma_1/2 = 6 + \sqrt2 \approx 7.414$. The least exponent of $Y_1$ is $3 + 3\sqrt2 + \gamma_1/2 = 5 + 2\sqrt2 = a'$, which is not below $a'$. The exponents of $Y_3$ are larger than $pg_3 = 6\sqrt2 \approx 8.485$, and those of $Y_4$ and $Y_5$ are larger than $pg_1 + g_2 = 4 + 3\sqrt2 \approx 8.243$. So $\ell^\circ = -x^{6 + \sqrt2} = -u^6v$.

With $x^{pg_1} = u^2v^2$, $x^{e_0} = x^{3 + 2\sqrt2} = u^3v^2$, $x^{c_*} = u^4v^2$ and $x^{\gamma_0/2} = u^{1/2}$ we get

$$c = t^2 - u^2v^2t + u^3v^2 + u^6v - u^4v^2\big(t^{1/2} - u^{1/2}\big) \in k(u^{1/2}, v^{1/2}, t^{1/2}).$$

Here $w - c = -(Y_1 + Y_3 + Y_4 + Y_5) + x^{c_*}\tau^{1/2}$. Its least term is the least term of $-Y_1$, with exponent $5 + 2\sqrt2$, since $\nu(x^{c_*}\tau^{1/2}) = 11/2 + 2\sqrt2$. So $\nu(w - c) = 5 + 2\sqrt2 > a_1$. For comparison, $\nu(Y) = 4 + 2\sqrt2 + \gamma_2/2$ lies in $(6 + \sqrt2, a_1)$, so it is the least exponent of $Y_2$.

Status: proved here, as a case of Theorem 6.6.10. The value $g_3$ is fixed so that $\ell^\circ$ is a single monomial.

Lean: not in Lean.

**Corollary 6.6.12 (all generators over $E'$).** Let the data be as in Theorem 6.6.10, and let $w' \in F$ with $F = E'(w')$. Then $(E', w')$ is a step of $(F, \nu)$, its level $0$ has degree $p$ and the letter $\mathrm{D}$, and its distances satisfy $\lambda'_1(w') > \lambda'_0(w')$. So no generator of $F$ over $E' = k(u, v, t)$ gives a witness of $\mathcal{D}_3$.

Status: proved here, given Theorem 6.6.10, Lemma 6.1.2 and Theorem 6.3.2, part 1. It covers only generators, that is, elements $t'$ with $F = E'(t')$. A witness of $\mathcal{D}_3$ only needs $F \subseteq h(E'(t'))$, so the corollary does not exclude witnesses $(E', t')$ with $t' \in h(F)$ and $E'(t') \ne F$. The proofs of the affine step, the inversion step and the degree are written out as a review in the plan of target G6 asked.

Lean: not in Lean.

*Proof.* The field $E'(w)$ is a rational function field over $E'$. If $E'(w') = E'(w)$, then $w' = r(w)$ with $r \in E'(X)$ of degree $[E'(w) : E'(w')] = 1$, so $w' = \varphi(w)$ with $\varphi(X) = (aX + b)/(cX + d)$, $a, b, c, d \in E'$ and $ad - bc \ne 0$. The pair $(E', w')$ is a step, as $(E', w)$ is. For $y \in F$ and $j \ge 0$ write $\lambda_j(y) = \sup\nu(y - E'_j)$.

Affine step. For $a \ne 0$ and $b \in E'$ and $e \in E'_j$, $\nu(ay + b - e) = \nu(a) + \nu(y - (e - b)/a)$, and $e \mapsto (e - b)/a$ is a bijection of $E'_j$. So $\lambda_j(ay + b) = \lambda_j(y) + \nu(a)$.

Inversion step. Let $y \in F$ be transcendental over $E'$. The field $E'_j$ has the value group $p^{-j}\Gamma \supseteq \Gamma$ and the residue field $k$, so there is $e_0 \in E'_j$ with $\nu(e_0) = \nu(y)$, and there is $\kappa \in k$ with $\nu(y - \kappa e_0) > \nu(y)$. So $\lambda_j(y) > \nu(y)$. For $e \in E'_j$ with $\nu(y - e) > \nu(y)$ we have $\nu(e) = \nu(y)$ and $\nu(1/y - 1/e) = \nu(y - e) - 2\nu(y)$. In the same way, each $e' \in E'_j$ with $\nu(1/y - e') > \nu(1/y)$ is nonzero, and $e = 1/e'$ satisfies $\nu(y - e) > \nu(y)$. So $e \mapsto 1/e$ is a bijection between these two sets, and $\lambda_j(1/y) = \lambda_j(y) - 2\nu(y)$.

The distances. If $c = 0$, then $\lambda_j(w') = \lambda_j(w) + \nu(a/d)$. If $c \ne 0$, then
$$w' = \frac{a}{c} - \frac{ad - bc}{c}\cdot\frac{1}{cw + d},$$
and the two steps give $\lambda_j(w') = \lambda_j(w) + \nu(c) - 2\nu(cw + d) + \nu((ad - bc)/c)$. In both cases $\lambda_j(w') - \lambda_j(w)$ does not depend on $j$. So $\lambda'_1(w') - \lambda'_0(w') = \lambda'_1(w) - \lambda'_0(w) > 0$, by Theorem 6.6.10, and $\lambda'_0(w') < \infty$.

The degree. Put $\lambda = \lambda_0(w)$ and $\lambda' = \lambda_0(w')$. Let $y \in \Omega_F$ be algebraic over $E'$ with $\nu(w - y) \ge \lambda$. Then $\nu(\varphi(w) - \varphi(y)) \ge \lambda'$. For an affine map this is clear. For the inversion $y_0 = cw + d$, $z_0 = cy + d$: we have $\nu(y_0 - z_0) \ge \lambda_0(y_0) > \nu(y_0)$, so $\nu(z_0) = \nu(y_0)$ and $\nu(1/y_0 - 1/z_0) = \nu(y_0 - z_0) - 2\nu(y_0) \ge \lambda_0(1/y_0)$. The same holds for $\varphi^{-1}$. Since $h(E')(\varphi(y)) = h(E')(y)$, the map $y \mapsto \varphi(y)$ is a bijection between the algebraic elements $y$ with $\nu(w - y) \ge \lambda$ and the algebraic elements $y'$ with $\nu(w' - y') \ge \lambda'$, and it keeps the degree over $h(E')$. By Lemma 6.1.2, parts 3 and 4, the approximation type of $w'$ over $E'$ is algebraic with the least degree $p$, as for $w$. So the level $0$ of $(E', w')$ has degree $p$, and Theorem 6.3.2, part 1, gives the letter $\mathrm{D}$. Step 6 of the proof of Theorem 6.6.10 then applies to $w'$. $\square$

**Remark 6.6.13 (the defect moves).** The step $(E, t)$ has the distance $\lambda_0 = \sqrt3$, the accumulation point of $\operatorname{supp}(\eta)$. The step $(E', w)$ has the distance $a_1 \in \Gamma + \sqrt3/p$, which comes from the accumulation point $\sqrt3/p$ of $\operatorname{supp}(\xi_1)$. So the change of base moves the defect, and it does not remove it. The proof shows why: $E' = \Phi(L(\eta))$, and the elements of $L(\eta)$ carry accumulation points only in $\Gamma + \mathbb{Z}\sqrt3$, while the Taylor terms that use the accumulation points of $\tau$ lie above $a_1$. This makes precise the remark of the plan of target G6 that a linear expression in $t$ cannot match the twisted sum $s$.

**Remark 6.6.14 (the excluded case).** Let $(p + 1)g_1 = pg_2$. Then $g_2 - g_1 = g_1/p$, and admissibility gives $g_1/p \in (\alpha/p, 2\alpha/p)$, so only $g_1 \in (\alpha, 2\alpha)$. A review in the plan of target G6 states that here $g_1/p \in (\alpha, 2\alpha)$, so $g_1 > p\alpha$; this is an error, since the condition of Definition 6.6.1 at $j = 1$ is $g_2 - g_1 \in (\alpha/p, 2\alpha/p)$. In this case $Y_1 + Y_2 = -x^{pg_2 + \gamma_1/p}$, so the accumulation point $a_1$ cancels, and $\nu(Y) = (p + 1)g_1 + \gamma_1/p$. The next candidate for $\lambda'_0$ is $T = \min(pg_3, pg_1 + g_2) + \alpha/p^2$. The bound of Step 3, case (a), as it is written, now gives only
$$a - T > (1 - 1/p)(g_1 - \alpha) + \gamma_1/p - \alpha/p^2,$$
since $T \le pg_1 + g_2 + \alpha/p^2 = (p + 1)g_1 + g_1/p + \alpha/p^2$. The right side need not be positive. For example, let $p = 2$, $g_1 = 2$ and $g_2 = 3$, which satisfy $(p + 1)g_1 = pg_2$ and the admissibility conditions, and let $g_3 \in \Gamma$ with $7/2 < g_3 < 3 + \sqrt3/2$, so that $T = 7 + \sqrt3/4$. The right side is $1 - 3\sqrt3/4 + \gamma_1/2$, which is negative when $\gamma_1 < 3\sqrt3/2 - 2 \approx 0.598$, and such $\gamma_1 \in 2\Gamma$ exist. So the bound of Step 3, as it is written, does not reach $T$.

A small change of Step 3 removes this condition and gives $\lambda'_0$ for all admissible data. Say that the block $j \ge 1$ cancels if $pg_{j+1} = pg_1 + g_j$. Then $\eta_{j+1}^p - x^{pg_1}\eta_j = -x^{pg_1 + g_j + \gamma_j/p^j}$ is one monomial, and the block $1$ cancels exactly in the excluded case. Let $J$ be the least $j \ge 1$ such that the block $j$ does not cancel, and put $a_J = \min(pg_{J+1}, pg_1 + g_J) + \alpha/p^J$. This $J$ exists: if the blocks $1, \dots, J - 1$ cancel, then $g_J = g_1(1 + p + \dots + p^{J-1})/p^{J-1}$, and since $g_J \in \Gamma \cong \mathbb{Z}^2$ and $1 + p + \dots + p^{J-1}$ is prime to $p$, we get $g_1 \in p^{J-1}\Gamma$, which bounds $J$ because $g_1 \ne 0$. For $J = 1$ we have $a_J = a_1$, and for $J = 2$ we have $a_J = T$. Then $\lambda'_0 = a_J$, the supremum is not attained, and $a_J \notin \mathbb{Q}\Gamma$.

Here is the proof. As in Step 1, the accumulation points of $\operatorname{supp}(\eta_{j+1}^p)$ and $\operatorname{supp}(x^{pg_1}\eta_j)$ are $pg_{j+1} + \alpha p^{-j}$ and $pg_1 + g_j + \alpha p^{-j}$. Both increase with $j$ by (F1), the limit of each family is larger than the points of that family, and the accumulation points of $Y_5$ are larger than $pg_1 + g_\infty$ (Lemma 6.9.2, part 2). The blocks $j < J$ are monomials, and the two accumulation points of the block $J$ differ. So, by Lemma 6.6.3, parts 1, 5 and 6, $a_J$ is an accumulation point of $\operatorname{supp}(Y)$, and each other accumulation point of $\operatorname{supp}(Y)$ is larger than $a_J$. Also $a_J \in \Gamma + \alpha p^{-J}$, so $a_J \notin \Gamma + \mathbb{Z}\alpha$ and $a_J \notin \mathbb{Q}\Gamma$ by the argument of (F5). Step 2 with $a_J$ in the place of $a_1$ gives $\lambda'_0 \ge a_J$. For the upper bound, put $\delta = g_1 - \alpha + \alpha/p$, which is positive by (F1). Fix $b$ with $a_J - \delta < b < a_J$, and let $\ell_b$ be as in Step 2. For $z \in L(\eta)$ put $Y' = Y + \ell_b$ and $z' = z - \ell_b$. Then $Y + \Phi(z) = Y' + \Phi(z')$, the point $a_J$ is an accumulation point of $\operatorname{supp}(Y')$, and $b < \nu(Y') < a_J$. If $z' = 0$ or $\nu(z') < \nu(Y')$, then $\nu(Y + \Phi(z)) < a_J$ as in Step 3. In the other case $\nu(z') > b$, and the proof of the claim of Step 3 applies to $z'$ and $a_J$: in case (a) we get $a > \nu(z') + \delta > b + \delta > a_J$, and in case (b) and for $k = 0$ we get $a \in \Gamma + \mathbb{Z}\alpha$. So $a_J$ is not an accumulation point of $\operatorname{supp}(\Phi(z'))$, and $\nu(Y + \Phi(z)) < a_J$ as in Step 3. The difference with Step 3 is that $\nu(z')$ is compared with $\nu(Y')$, which is close to $a_J$, and not with $\nu(Y)$. In the example above $J = 2$ and $\lambda'_0 = 7 + \sqrt3/4$.

So the margin is not the obstruction in the excluded case. The level $1$ approximation of Step 4 is the problem: the point $a_J$ comes from $\xi_J$, while the element $c$ of Step 4 uses $t^{1/p}$, which gives only the accumulation points of $\xi_1$. Problem 6.6.17 asked for the letter of the level $0$ and for part 3 of Theorem 6.6.10 for these data. Section 6.8 solves it: the distances stay at $a_J$ up to the level $J - 1$ and jump at the level $J$, so the word begins with $\mathrm{H}^{J-1}\mathrm{D}$, and $(E', w)$ is not a witness of $\mathcal{D}_3$ (Theorem 6.8.7). The refined bound is in an addendum to the plan of target G6, with an exact check of the example on a computer.

**Remark 6.6.15 (other bases, not checked).** The plan of target G6 gives a heuristic for the levels $j \ge 1$ of $(E', w)$. At the level $j$ one uses $L_j = L^{1/p^j}$, the field $L_j(\eta^{1/p^j})$ and $\Phi_j(z) = z(t^{1/p^j})$. Lemma 6.6.7 holds there with $\alpha p^{-j}$ in the place of $\alpha$, by the automorphism $z \mapsto z^{1/p^j}$ of $\Omega$. The field $L_j(\eta^{1/p^j})$ contains $\eta_1, \dots, \eta_j$, and $\Phi_j(\eta_i) = \eta_i + x^{g_i}\tau^{1/p^i}$ for $1 \le i \le j$. The new low accumulation points lie in $p^{-j}\Gamma + \alpha p^{-j-1}$. This suggests that $\lambda'_j \in p^{-j}\Gamma + \alpha p^{-j-1}$ and that the word of $(E', w)$ is $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$. It is not proved: at the level $j \ge 1$ the term $-x^{pg_1}\tau$ has accumulation points that $L_j(\eta^{1/p^j})$ can produce, and the margin of Step 3 has to be redone. A further base is $E'' = k(u, v, Y)$. By (i) and (ii) of Step 1, $\operatorname{acc}(Y) = a_1$, so $(L, Y)$ is an admissible pair (Volume 9, Lemma 4.2.15, part 2), and $Y$ is transcendental over $L$ by Volume 9, Proposition 4.2.41, part 1. By the identity $w = t^p - x^{pg_1}t + x^{e_0} - Y$ of Step 4, $F = E''(t)$, and $(E'', t)$ is a step of $(F, \nu)$. Its letters are not computed. The bases $L(w - r(t))$ with $r \in L(t)$ are also open. Section 6.9 shows that the heuristic for $(E', w)$ is false in general, also when $(p + 1)g_1 \ne pg_2$: for the data of Example 6.9.13 the level $1$ has the letter $\mathrm{H}$, and $\lambda'_1 \notin p^{-1}\Gamma + \alpha p^{-2}$.

### Open problems

**Problem 6.6.16 (the higher levels of $(E', w)$).** For admissible data with $(p + 1)g_1 \ne pg_2$, compute $\lambda'_j$ for $j \ge 1$. Is $\lambda'_j \in p^{-j}\Gamma + \sqrt3p^{-j-1}$, and is the perfection word of $(E', w)$ equal to $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$? Problem 6.8.14 asks the same question after the first jump for all admissible data.

Status: answered in the negative in Section 6.9. For the data of Example 6.9.13, which satisfy $(p + 1)g_1 \ne pg_2$, the word begins with $\mathrm{D}\,\mathrm{H}\,\mathrm{D}$ and $\lambda'_1 \notin p^{-1}\Gamma + \sqrt3p^{-2}$. For data with $(p + 1)g_1 \ne pg_2$, $P_1 \ne A_2$ and the inequalities (C1) and (C2) of Section 6.9, the expected answer holds at the levels $0$ to $2$: Theorems 6.9.9 and 6.9.10 give $\lambda'_1 = \min(P_1, A^*_2)$ and $\lambda'_2 = \Pi_1$, and the word begins with $\mathrm{D}\,\mathrm{D}\,\mathrm{D}$. The other levels stay open (Problem 6.9.17).

**Problem 6.6.17 (the excluded case).** Let the data be admissible with $(p + 1)g_1 = pg_2$, so that Remark 6.6.14 gives $\lambda'_0 = a_J$. Compute the letter of the level $0$ of $(E', w)$, and decide whether $(E', w)$ is a witness of $\mathcal{D}_3$.

Status: solved in Section 6.8. By Theorem 6.8.7 the letter of the level $0$ is $\mathrm{H}$, with a degree $p^{b_0}$ and $2 \le b_0 \le J$, the perfection word begins with $\mathrm{H}^{J-1}\mathrm{D}$, and $(E', w)$ is not a witness of $\mathcal{D}_3$. By Corollary 6.8.8 the same holds for each generator of $F$ over $E'$.

**Problem 6.6.18 (other bases).** Compute the perfection word of the step $(E'', t)$ of Remark 6.6.15, and more generally of the steps $(L(w - r(t)), t)$ with $r \in L(t)$ and $\operatorname{trdeg}_kL(w - r(t)) = 3$.

**Problem 6.6.19 (the class of the pair).** Decide whether the pair $(F, \nu)$ of Proposition 6.6.6 lies in the class $\mathcal{D}_3$ of Volume 9, Definition 14.9.3, or in the class $\mathcal{T}_5$ of Volume 9, Definition 14.9.5. If it lies in neither, and if it lies in $\mathrm{Z}(2, 2)$ as the plan claims, then it is a pair of the class K3.c of Volume 9, Definition 14.9.8, part 3, for which no pair is known.

### Exercises

1. Check (F4) for $j = 1$ by a direct computation of $\eta_2^p$ and $x^{d_1}\eta_1$.
2. Show that $(p + 1)g_1 = pg_2$ forces $g_1 \in p\Gamma$. Conclude that the hypothesis of Theorem 6.6.10 holds when $g_1 \notin p\Gamma$, and that for each $g_1$ it excludes at most one $g_2$.
3. Let $c_M = \sum_{n < M}x^{\gamma_n}$. Show that $\tau' = c_M - \eta$ has $\nu(\tau') < \alpha$ and that the conclusion of Lemma 6.6.7, part 4, fails for it.
4. In Remark 6.6.8, show that $\mathbb{F}_p$ is algebraically closed in $\mathbb{F}_p(\eta_0)$, and check the identity $f(\eta_0 + \tau_0) = \tau_0^2$.
5. In Example 6.6.11, show that the least exponent of $Y_3$ is larger than $8.48$ and the least exponent of $Y_4$ is larger than $8.24$.
6. Show that the support of $\zeta + \psi$ has the single accumulation point $\beta$.

### What this section does not prove

- It does not compute the levels $j \ge 1$ of $(E', w)$ or the steps over the bases of Remark 6.6.15 (Problems 6.6.16 and 6.6.18). Section 6.9 computes the levels $1$ and $2$ for many data. The letter of the level $0$ in the excluded case $(p + 1)g_1 = pg_2$ is computed in Section 6.8.
- It does not decide whether the pair of Proposition 6.6.6 lies in $\mathcal{D}_3$. Theorem 6.6.10 and Corollary 6.6.12 exclude only the base $E'$ with a generator of $F$ (Problem 6.6.19).
- It does not prove that the pair is outside the complete case, so its place in $\mathrm{Z}(2, 2)$ is a claim of the plan.
- It does not prove the claim of the plan that, for all but countably many choices of the data, the approximation type of $t$ over $K_\infty$ is transcendental (Remark 6.4.5). This edition does not include it.
- It proves no new case of local uniformization.

### Status

- Lemmas 6.6.2 to 6.6.4 are proved here; Lemma 6.6.3 uses Volume 9, Lemma 4.2.17 and Theorem 4.2.11, part 3.
- Lemma 6.6.5 is proved here, given Volume 9, Lemma 4.2.15 and Proposition 4.2.41.
- Proposition 6.6.6 is proved here. That the pair lies in $\mathrm{Z}(2, 2)$ is a claim of the plan, not checked here.
- Lemma 6.6.7 and Corollary 6.6.9 are proved here. Remark 6.6.8 is an elementary computation.
- Theorem 6.6.10, Example 6.6.11 and Corollary 6.6.12 are proved here, for all admissible data with $(p + 1)g_1 \ne pg_2$.
- Remark 6.6.14 is proved here. In the excluded case it gives $\lambda'_0$; Section 6.8 gives the letter of the level $0$. Remark 6.6.15 records a heuristic of the plan, not checked here. Remark 6.8.13 shows that the heuristic fails in the excluded case, and Example 6.9.13 shows that it fails also for some data with $(p + 1)g_1 \ne pg_2$.
- Problem 6.6.17 is solved in Section 6.8 (Theorem 6.8.7 and Corollary 6.8.8). Problem 6.6.16 has a negative answer by Example 6.9.13, and the higher levels stay open (Problem 6.9.17). Problems 6.6.18 and 6.6.19 are open.

### Notes and references

- The pair of Proposition 6.6.6, the Taylor isometry and Theorem 6.6.10 are from the plan of target G6. A review in the plan checked them line by line, and its fixes are in this text: the inequality $p\beta > pg_1 + g_\infty$, the cited proofs of the steps of Corollary 6.6.12, its scope, the residue field hypothesis of Proposition 6.7.1, and the algebraic closure in Lemma 6.6.7 (Remark 6.6.8). The review gives a wrong reason in the excluded case, corrected in Remark 6.6.14. The refined bound of Remark 6.6.14 is from an addendum to the plan. Project note 52 of the plan and its referee report 52a found that the limits of the two families are not ordered across the families (Remark 6.9.3), and the wording of Step 4 and of Remark 6.6.14 now uses only the comparison within each family.
- The other inputs are sections of this handbook: Volume 9, Definitions 4.2.1 to 4.2.3, 14.9.3, 14.9.5 and 14.9.8, Lemmas 3.58.4, 4.2.15 and 4.2.17, Proposition 4.2.41 and Theorem 4.2.11; Section 4.1 and Sections 6.1, 6.3 and 6.5 of this volume.
