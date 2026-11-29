---
title: Toward one rise of the residual slope on a branch
nodes: [SG0000009K, SG0000009M, SG0000009R, SG0000009T, SG000000CX]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Toward one rise of the residual slope on a branch

This section reports the fortieth research result. It is from the track M2 (tamnd/singularity#287), and it works on the task V3 of tamnd/singularity#354. The target is Conjecture 3.34.12: along each sequence of Rule 61.9', the residual slope $\omega$ of Volume 7, Section 4.4, goes up at most once. The conjecture is not proved here, and Section 3.44 shows that it is false (Theorem 3.44.6). The section proves what a rise needs, it gives a germ that removes one proposed route to the conjecture, and it reports the computations.

The main result is Theorem 3.40.6. Let a step of Rule 61.9' raise $\omega$ at a rational point. Then the step is the blowup of the point or of an $\omega$-constant curve, the slope $\delta$ before the step is an integer, and the new preparation at the new point uses a translation of order exactly $\delta$. So a point $\xi$ with $\delta(\xi) \notin \mathbb Z$ has no rise after it (Corollary 3.40.7). After every rise that the earlier searches found, the new slope $\delta'$ is not an integer, and this suggested a route to the conjecture: the next step cannot rise. Example 3.40.10 shows that this route fails. It is a germ for $p = 3$ with a rise $\omega: \frac23 \to 1$ after which $\delta' = 2$. Lemma 3.40.8 explains when $\delta'$ can be an integer. The full search of the rule on this germ has only one rise on each branch, so the germ does not refute Conjecture 3.34.12.

The results come from research note 110 and from its referee check, research note 110a. The check found the proofs correct. It found that one conjecture of the note is false, namely that $\delta'$ is never an integer after a rise, and it gave the germ of Example 3.40.10. It also proved the case of curve steps (Proposition 3.40.5) and the window for $\delta'$ (Lemma 3.40.8). This section applies all twelve fixes of the check (see the Status).

### Motivation

Theorems 4.4.7 and 4.4.8 of Volume 7 show that $\omega$ can go up under Rule 61.9'. So $\omega$ alone does not prove that the rule terminates (Conjecture 4.4.6 of Volume 7). In all the trees that Sections 3.30 and 3.34 computed, each branch has at most one rise. If this is true in general (Conjecture 3.34.12), then a proof of termination can treat the part of each branch after its rise as a branch on which $\omega$ never goes up. Section 3.44 shows that this is false in general (Theorem 3.44.6), so such a proof must bound the number of rises instead.

Section 3.38 bounds the size of a rise. A step raises $\omega$ by at most $\sum_{k \in K \cap E} \mu_k$, the sum of the slopes of the components of the boundary that the new point leaves (Theorem 3.38.4). This does not bound the number of rises, since each step adds an exceptional divisor to the boundary, and a later step can leave it (Remark 3.38.12).

The question of this section is: what else does a rise use up? A rise needs a new preparation at the new point (Proposition 4.5.30 of Volume 7). By Lemma 3.38.2, each translation of the new preparation is the image of a translation at the old point, a polynomial whose monomials are $p$-th roots of monomials of $a_p$. The section looks at the order of these translations. If each one has order larger than $\delta$, then the face of the polyhedron for the weight $(1,1,1)$ does not change, and this face has a large power of $x_j$, which blocks a rise (Theorem 3.40.3). A translation of order $\delta$ is a monomial of integer degree, so a rise needs $\delta \in \mathbb Z$. If $\delta$ were never an integer after a rise, the next step could not rise. Example 3.40.10 shows that $\delta$ can be an integer after a rise, so this argument alone does not exclude two rises in a row.

### Setting

We keep the setting of Section 3.38. So $p$ is odd, $k$ is perfect of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and $f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}$ with $\operatorname{ord} a_i \ge i$, with a boundary $E \subseteq \{0, 1, 2\}$, and $f$ is not a unit times $(z - \varphi)^{2p}$. For a coordinate $c$ and $v \in \mathbb R_{\ge 0}^3$,
$$\varphi_c(v) = \min_{1 \le i \le 2p} \frac{v(a_i^{(c)})}{i},$$
and $\varphi_c$ is superadditive (38.2), homogeneous and monotone. The base coordinates $x$ are adapted to $E$, and $z$ is simultaneously prepared, so $\varphi_z(1,1,1) = \delta$, $\varphi_z(e_k) = \mu_k$ for each $k$, and $\omega = \delta - \sum_{k \in E} \mu_k$.

**The step.** Rule 61.9' blows up $V(z, x_S)$. We look at the chart of $x_j$, $j \in S$, and at a $k$-rational point $\xi'$ of multiplicity $2p$ in it, at $x_k / x_j = \lambda_k$ for $k \in S \setminus \{j\}$ and $z / x_j = \nu$. As in Section 3.38,
$$K = \{k \in S \setminus \{j\} : \lambda_k \ne 0\}, \qquad E' = \{j\} \cup (E \setminus K).$$
For the blowup of the point put $E_0 = E \setminus (K \cup \{j\})$, so that $E' = \{j\} \sqcup E_0$, and
$$M = [j \in E]\, \mu_j + \sum_{k \in K \cap E} \mu_k, \qquad \omega = \delta - M - \sum_{k \in E_0} \mu_k.$$
Here $[j \in E]$ is $1$ if $j \in E$ and $0$ if not. In the coordinates $\tilde x_k = x_k - \lambda_k x_j$ for $k \in K$, $\tilde x_k = x_k$ for the other $k$, the point $\xi'$ is the origin of the chart of $x_j$, apart from the value $\nu$. This change keeps the primes $\mathfrak m$, $(x_j)$ and $(x_k)$ for $k \notin K$. So $\delta$, $\mu_j$ and the $\mu_k$ with $k \notin K$ have the same values in $\tilde x$. For $k \in K$, the symbol $\mu_k$ always means the slope for the original prime $(x_k)$. The local coordinates at $\xi'$ are $y_j = x_j$, $y_k = \tilde x_k / x_j$ for $k \in S \setminus \{j\}$, and $y_l = x_l$ for $l \notin S$.

**The case $\nu \ne 0$.** By the proof of Theorem 3.38.4, $\nu \ne 0$ forces $\delta = 1$, and then $\omega(\xi') \le \omega - [j \notin E]\, \mu_j$. So $\nu \ne 0$ gives no rise, and from now on $\nu = 0$.

**The lifts.** Let $c_0 = z$. If the vertex of $c_n' = c_n / x_j$ for the weight $(1,1,1)$ at $\xi'$ is solvable with the form $C_n$, put $H_n = x_j C_n$ and $c_{n+1} = c_n + H_n$. This is the process of the proof of Proposition 3.38.3. It stops at some $c_N = c$, with $N \ge 0$, and then
$$\delta(\xi') = \varphi_c((1,1,1)^\sharp) - 1.$$
We call $H_0, \dots, H_{N-1}$ the *lifts* of the step. By Lemma 3.38.2, applied in the coordinates $\tilde x$:

- each monomial of $H_n$ is $\tilde x^{\alpha/p}$ for some $\alpha \in \operatorname{supp} a_p^{(c_n)}$, written in $\tilde x$;
- $\varphi_{c_{n+1}} \ge \varphi_{c_n} \ge \varphi_z$ on $\mathbb R_{\ge 0}^3$, with $\varphi$ computed in $\tilde x$;
- $\varphi_c(1,1,1) = \delta$, since $\varphi_c(1,1,1) \ge \varphi_z(1,1,1) = \delta$ and $\delta$ is a supremum.

**The face.** The *$\delta$-face* of $c$ is the set
$$F(c) = \{(i, \alpha) : 1 \le i \le 2p,\ \alpha \in \operatorname{supp} a_i^{(c)},\ |\alpha| = i\delta\},$$
with the support taken in $\tilde x$. It is not empty, since $\varphi_c(1,1,1) = \delta$. For the point put
$$\mathbf w_j = (1,1,1)^\sharp = 2 \cdot (1,1,1) - e_j, \qquad \theta_j(c) = \max\{\alpha_j / i : (i, \alpha) \in F(c)\}.$$
So $\mathbf w_j$ has the weight $1$ at $j$ and the weight $2$ at the two other indices, and $\theta_j(c)$ is the largest normalized exponent of $x_j$ on the face. For a curve $S = \{j, l\}$ put $\eta_l(c) = \min\{\alpha_l / i : (i, \alpha) \in F(c)\}$.

### The order of a lift

**Lemma 3.40.1 (the order of a lift).** Let $y^\beta$ be a monomial of the form $C_n$. Then $x_j y^\beta$, written in $\tilde x$, is a monomial of degree
$$1 + \beta_j + \sum_{k \notin S} \beta_k.$$
So $\operatorname{ord} H_n$ is the least of these degrees over the monomials of $C_n$. It is an integer, and $\operatorname{ord} H_n \ge \delta$. For the point the degree is $1 + \beta_j$. For a curve $S = \{j, l\}$ with third index $m$ it is $1 + \beta_j + \beta_m$.

Lean: none yet

*Proof.* We have $y_j = x_j$, $y_k = \tilde x_k / x_j$ for $k \in S \setminus \{j\}$ and $y_l = \tilde x_l$ for $l \notin S$. So
$$x_j y^\beta = x_j^{1 + \beta_j - \sum_{k \in S \setminus \{j\}} \beta_k} \prod_{k \ne j} \tilde x_k^{\beta_k},$$
and the exponents add up to $1 + \beta_j + \sum_{k \notin S} \beta_k$. The map $\beta \mapsto$ (exponent of $x_j y^\beta$) is injective, so distinct monomials of $C_n$ give distinct monomials of $H_n$, and the order of $H_n$ is the least degree. For the lower bound, Lemma 3.38.2 (2) with $v = (1,1,1)$ gives $\operatorname{ord} H_n = v_{(1,1,1)}(H_n) \ge \varphi_{c_n}(1,1,1) \ge \varphi_z(1,1,1) = \delta$. $\square$

### A sharper bound at a point

**Proposition 3.40.2 (the bound by the face).** Let the step be the blowup of the point, with $\nu = 0$. Then
$$\omega(\xi') \le \varphi_c(\mathbf w_j) - \delta - \sum_{k \in E_0} \mu_k \le \delta - \theta_j(c) - \sum_{k \in E_0} \mu_k.$$
Also $\theta_j(c) \ge \varphi_c(e_j) \ge \mu_j$. In particular, $\omega(\xi') > \omega(\xi)$ implies $\theta_j(c) < M$.

Lean: none yet

*Proof.* The slopes at $\xi'$ are suprema over the coordinates, so $\mu_k(\xi') \ge \varphi_{c'}(e_k)$ for each $k$. By (38.4) with $e_j^\sharp = (1,1,1)$, $\mu_j(\xi') \ge \varphi_c(1,1,1) - 1 = \delta - 1$. For $k \in E_0$ we have $e_k^\sharp = e_k$ and $k \notin K$, so $\mu_k(\xi') \ge \varphi_c(e_k) \ge \varphi_z(e_k) = \mu_k$. Since $E' = \{j\} \sqcup E_0$ and $\delta(\xi') = \varphi_c(\mathbf w_j) - 1$,
$$\omega(\xi') = \delta(\xi') - \mu_j(\xi') - \sum_{k \in E_0} \mu_k(\xi') \le \varphi_c(\mathbf w_j) - 1 - (\delta - 1) - \sum_{k \in E_0} \mu_k.$$
This is the first inequality. For the second, take $(i, \alpha) \in F(c)$ with $\alpha_j / i = \theta_j(c)$. Then $\mathbf w_j \cdot \alpha = 2|\alpha| - \alpha_j = 2i\delta - \alpha_j$, so
$$\varphi_c(\mathbf w_j) \le \frac{\mathbf w_j(a_i^{(c)})}{i} \le 2\delta - \theta_j(c).$$
Each $(i, \alpha) \in F(c)$ has $\alpha_j \ge v_{e_j}(a_i^{(c)}) \ge i \varphi_c(e_j)$, so $\theta_j(c) \ge \varphi_c(e_j) \ge \varphi_z(e_j) = \mu_j$. For the last claim, compare the second bound with $\omega = \delta - M - \sum_{k \in E_0} \mu_k$. $\square$

The second inequality is a direct evaluation of the weight $\mathbf w_j$ at one monomial of the face, and not an application of superadditivity. It is sharper than the superadditivity bound $\varphi_c(\mathbf w_j) \le 2\delta - \varphi_c(e_j)$ of the proof of Proposition 3.38.3, because $\theta_j(c) \ge \varphi_c(e_j)$. With $\theta_j(c) \ge \mu_j$ it gives $\omega(\xi') \le \delta - \mu_j - \sum_{k \in E_0} \mu_k$, which is the case of the point of Theorem 3.38.4. The gain over Theorem 3.38.4 is the excess $\theta_j(c) - \mu_j$ of $x_j$ on the face.

### Integrality at a point step

**Theorem 3.40.3 (integrality at a point step).** Let Rule 61.9', with any tie-break, blow up the closed point $\xi$, and let $\xi'$ be a $k$-rational point of multiplicity $2p$ in the chart of $x_j$, with $\nu = 0$.

1. If $\operatorname{ord} H_n > \delta$ for each lift (for example if $N = 0$), then $\theta_j(c) \ge \mu_j + \sum_{k \in K} \mu_k$, and
$$\omega(\xi') \le \omega(\xi) - [j \notin E]\, \mu_j - \sum_{k \in K \setminus E} \mu_k \le \omega(\xi).$$
2. If $\omega(\xi') > \omega(\xi)$, then:
   - $K \cap E \ne \emptyset$;
   - $\delta(\xi) \in \mathbb Z$;
   - $N \ge 1$, and some lift $H_n$ has order exactly $\delta$, so its form $C_n$ has a monomial $y^\beta$ with $\beta_j = \delta - 1$;
   - let $n$ be the first index with $\operatorname{ord} H_n = \delta$; then $\operatorname{in}_{p\delta} a_p^{(z)}$, written in $\tilde x$, has a monomial $\tilde x^{p\gamma}$ with $|\gamma| = \delta$, and $\tilde x^\gamma$ is a monomial of $H_n$.

Lean: none yet

*Proof.* Write $\operatorname{in}_m g$ for the part of degree $m$ of a series $g$.

*Step 1: if the lifts have order larger than $\delta$, the face does not change.* We show that $\operatorname{in}_{i\delta} a_i^{(c_n)} = \operatorname{in}_{i\delta} a_i^{(z)}$ in $\tilde x$ for each $i$ and each $n$ with $\operatorname{ord} H_{n'} > \delta$ for all $n' < n$. By (38.1) with $c_n$ in place of $z$,
$$a_i^{(c_{n+1})} = a_i^{(c_n)} + \sum_{i' < i} \binom{2p - i'}{i - i'} a_{i'}^{(c_n)} (-H_n)^{i - i'},$$
with $a_0^{(c_n)} = 1$. Since $\varphi_{c_n}(1,1,1) \ge \delta$, $\operatorname{ord} a_{i'}^{(c_n)} \ge i'\delta$. So each extra term has order at least $i'\delta + (i - i') \operatorname{ord} H_n > i\delta$, also for $i' = 0$. Induction on $n$ gives the claim. Under the hypothesis of (1) it holds up to $n = N$, so $F(c) = F(z)$, with both faces in $\tilde x$.

*Step 2: a large power of $x_j$ on the face of $z$.* Since $\varphi_z(1,1,1) = \delta$, there is an $i$ with $P_i = \operatorname{in}_{i\delta} a_i^{(z)} \ne 0$. First take $P_i$ in the original coordinates $x$. It is homogeneous of degree $i\delta$. Each monomial $x^\alpha$ of $a_i^{(z)}$ has $\alpha_k \ge i\mu_k$ for each $k$, since $\varphi_z(e_k) = \mu_k$. So $P_i = \prod_k x_k^{m_k} \cdot Q$ with $m_k = \lceil i\mu_k \rceil$ and $Q$ homogeneous. The change $x_k = \tilde x_k + \lambda_k x_j$ is linear, so it keeps the degree, and in $\tilde x$
$$\operatorname{in}_{i\delta} a_i^{(z)} = x_j^{m_j} \prod_{k \in K} (\tilde x_k + \lambda_k x_j)^{m_k} \prod_{l \notin K \cup \{j\}} \tilde x_l^{m_l} \cdot Q(\tilde x + \lambda x_j).$$
Grade the polynomial ring $k[\tilde x]$ by the total degree in the variables $\tilde x_k$, $k \in K$. In a domain, the lowest piece of a product is the product of the lowest pieces, and it is not $0$. Since $\lambda_k \ne 0$, the lowest piece of $(\tilde x_k + \lambda_k x_j)^{m_k}$ is $\lambda_k^{m_k} x_j^{m_k}$. The factors $\tilde x_l^{m_l}$ have degree $0$ in this grading. So the lowest piece of the product is not $0$, and each of its monomials has $x_j$-exponent at least $m_j + \sum_{k \in K} m_k \ge i(\mu_j + \sum_{k \in K} \mu_k)$. These monomials have degree $i\delta$, so they lie in $F(z)$. Hence $\theta_j(z) \ge \mu_j + \sum_{k \in K} \mu_k$, and by Step 1 the same holds for $\theta_j(c)$.

*Step 3: the bound.* Put Step 2 into Proposition 3.40.2:
$$\omega(\xi') \le \delta - \mu_j - \sum_{k \in K} \mu_k - \sum_{k \in E_0} \mu_k.$$
Split $E = (E \cap \{j\}) \sqcup (E \cap K) \sqcup E_0$. Then $\omega(\xi) = \delta - [j \in E]\mu_j - \sum_{K \cap E} \mu_k - \sum_{E_0} \mu_k$, and the difference is $[j \notin E]\mu_j + \sum_{K \setminus E} \mu_k$. This proves (1).

*Step 4: the properties of a rise.* Let $\omega(\xi') > \omega(\xi)$. Then $K \cap E \ne \emptyset$ by Corollary 3.38.5 (1). By (1), some lift has $\operatorname{ord} H_n \le \delta$, so $N \ge 1$, and $\operatorname{ord} H_n = \delta$ by Lemma 3.40.1. This order is an integer, so $\delta \in \mathbb Z$, and Lemma 3.40.1 gives the monomial $y^\beta$ of $C_n$ with $1 + \beta_j = \delta$. For the last item, let $n$ be the first index with $\operatorname{ord} H_n = \delta$. All the lifts before it have order larger than $\delta$, so Step 1 gives $\operatorname{in}_{p\delta} a_p^{(c_n)} = \operatorname{in}_{p\delta} a_p^{(z)}$ in $\tilde x$. Let $\tilde x^\gamma$ be a monomial of $H_n$ of degree $\delta$. By Lemma 3.38.2 (1), $\gamma = \alpha / p$ with $\alpha \in \operatorname{supp} a_p^{(c_n)}$. Then $|\alpha| = p\delta$, so $\tilde x^\alpha = \tilde x^{p\gamma}$ is a monomial of $\operatorname{in}_{p\delta} a_p^{(c_n)} = \operatorname{in}_{p\delta} a_p^{(z)}$. $\square$

**Remark 3.40.4 (the scope of Theorem 3.40.3).**

1. The proof does not use the hypothesis (G1) of Proposition 4.5.30 of Volume 7. It gives the conclusion of that proposition for every rise at a point blowup: since $N \ge 1$, the vertex of $z' = c_0'$ for $(1,1,1)$ at $\xi'$ is solvable, so the rise is a $(1,1,1)$ rise in the sense of Definition 3.30.16.
2. The argument is about one edge of the rule tree. So it holds for every tie-break among the centers, for every $k$-rational point $\xi'$, that is, for every $\lambda \in (k^*)^K$, and for every boundary $E$.
3. Points that are not rational are not covered. Step 2 uses $\lambda_k \in k$. Remark 3.38.10 sketches the extension of Theorem 3.38.4 to all closed points, but this section does not extend Theorem 3.40.3.
4. For $K = \emptyset$, part (1) is Corollary 3.38.5 (1). The new content is the case $K \cap E \ne \emptyset$. There Theorem 3.38.4 allows the rise $\sum_{k \in K \cap E} \mu_k$, and Theorem 3.40.3 shows that this room can only be used through a lift of order exactly $\delta$.
5. The last item of (2) is a condition on $z$ and $\lambda$ alone: $\operatorname{in}_{p\delta} a_p^{(z)}$, written in $\tilde x$, must contain a $p$-th power of a monomial. This is the congruence of Lemma 3.30.18, read in the coordinates $\tilde x$: the exponent $p\gamma$ has $|p\gamma| \equiv 0$ and each entry $\equiv 0 \pmod p$.

### Curve steps

**Proposition 3.40.5 (curve steps).** Let Rule 61.9' blow up an $\omega$-constant curve $V(z, x_j, x_l)$ at $\xi$, with third index $m$. Let $\xi'$ be a $k$-rational point of multiplicity $2p$ in the chart of $x_j$, at $y_l = \lambda$, with $\nu = 0$. Let $c$ be the end of the lifts, and $F(c)$ the $\delta$-face in $\tilde x$, with $\tilde x_l = x_l - \lambda x_j$. Then:

1. $\omega(\xi') \le \eta_l(c)$.
2. If $\lambda = 0$, then $\omega(\xi') \le \delta - \mu_j - \mu_m - [l \in E]\, \mu_l \le \omega(\xi)$.
3. If $\lambda \ne 0$ and $\operatorname{ord} H_n > \delta$ for each lift, then $\omega(\xi') \le \delta - \mu_0 - \mu_1 - \mu_2 = \omega(\xi) - \sum_{k \notin E} \mu_k$.
4. So a curve step with $\omega(\xi') > \omega(\xi)$ needs $\lambda \ne 0$ and $l \in E$, $\delta \in \mathbb Z$, and a lift of order exactly $\delta$: a form $C_n$ with a monomial $y^\beta$ with $\beta_j + \beta_m = \delta - 1$.

Lean: none yet

*Proof.* *The weights.* The chart is $y_j = x_j$, $y_l = \tilde x_l / x_j$, $y_m = x_m$. By Lemma 3.38.1, $v^\sharp$ has $v_j$ at $j$, $v_j + v_l$ at $l$ and $v_m$ at $m$. So
$$\delta(\xi') = \varphi_c((1,1,1) + e_l) - 1, \qquad \mu_j(\xi') \ge \varphi_c(e_j + e_l) - 1, \qquad \mu_m(\xi') \ge \varphi_c(e_m) \ge \mu_m,$$
and $\mu_l(\xi') \ge \varphi_c(e_l) \ge \mu_l$ when $\lambda = 0$. The proof of Theorem 3.38.4 gives $\varphi_z(e_j + e_l) = \delta_S = \delta - \mu_m$, with $\mu_m = 0$ if $m \notin E$. So $\mu_j(\xi') \ge \delta - \mu_m - 1$.

*Part (1).* For $(i, \alpha) \in F(c)$, $((1,1,1) + e_l) \cdot \alpha = i\delta + \alpha_l$. So $\delta(\xi') \le \delta + \eta_l(c) - 1$. The boundary $E'$ contains $j$, and $m$ if $m \in E$. So
$$\omega(\xi') \le \delta(\xi') - \mu_j(\xi') - [m \in E]\, \mu_m(\xi') \le \delta + \eta_l(c) - 1 - (\delta - \mu_m - 1) - [m \in E]\, \mu_m = \eta_l(c),$$
since $\mu_m - [m \in E]\mu_m = [m \notin E]\mu_m = 0$.

*Part (2).* If $\lambda = 0$, then $l \in E'$ if $l \in E$, so the term $-\mu_l(\xi') \le -\mu_l$ can be kept in (1), and $\omega(\xi') \le \eta_l(c) - [l \in E]\mu_l$. Each $(i, \alpha) \in F(c)$ has $\alpha_j \ge i\varphi_c(e_j) \ge i\mu_j$ and $\alpha_m \ge i\mu_m$, so $\alpha_l = i\delta - \alpha_j - \alpha_m \le i(\delta - \mu_j - \mu_m)$, and $\eta_l(c) \le \delta - \mu_j - \mu_m$. The last inequality of (2) holds because $\omega(\xi) = \delta - [j \in E]\mu_j - [m \in E]\mu_m - [l \in E]\mu_l$.

*Part (3).* Step 1 of the proof of Theorem 3.40.3 applies without change, so $F(c) = F(z)$ in $\tilde x$. Take $i$ with $P_i = \operatorname{in}_{i\delta} a_i^{(z)} \ne 0$, and write $P_i = x_j^{m_j} x_l^{m_l} x_m^{m_m} Q_i$ in $x$, with $m_k = \lceil i\mu_k \rceil$. In $\tilde x$ the first three factors are $x_j^{m_j} (\tilde x_l + \lambda x_j)^{m_l} x_m^{m_m}$, which is not divisible by $\tilde x_l$. Let $r_i$ be the multiplicity of the linear form $x_l - \lambda x_j$ as a factor of $Q_i$. The substitution is an automorphism of $k[x]$ that sends $x_l - \lambda x_j$ to $\tilde x_l$, so $\tilde x_l^{r_i}$ is the highest power of $\tilde x_l$ that divides $P_i(\tilde x)$. Hence the lowest piece of $P_i(\tilde x)$ in the grading by the degree in $\tilde x_l$ is not $0$, and its monomials have $\alpha_l = r_i$ and degree $i\delta$, so they lie in $F(z) = F(c)$. Also
$$r_i \le \deg Q_i = i\delta - \sum_k m_k \le i\Big(\delta - \sum_k \mu_k\Big).$$
So $\eta_l(c) \le r_i / i \le \delta - \mu_0 - \mu_1 - \mu_2$, and (1) gives the claim. No factor $x_j$ is needed in this argument, so it does not matter whether $x_l - \lambda x_j$ divides $Q_i$.

*Part (4).* By (2) and (3), a rise needs $\lambda \ne 0$ and a lift of order at most $\delta$. By Lemma 3.40.1 its order is the integer $1 + \beta_j + \beta_m \ge \delta$, so it equals $\delta$, and $\delta \in \mathbb Z$. Finally $K = \{l\}$, and $l \in E$ by Corollary 3.38.5 (1). $\square$

### Every rise of the rule

**Theorem 3.40.6 (what a rise needs).** Let $\xi \to \xi'$ be a step of Rule 61.9', with any tie-break, from a point $\xi$ of multiplicity $2p$ to a $k$-rational point $\xi'$ of multiplicity $2p$, with $\omega(\xi') > \omega(\xi)$. Then:

1. the step is a main step, and its center is the closed point or an $\omega$-constant curve;
2. $\nu = 0$, and $K \cap E \ne \emptyset$; for a curve $V(z, x_j, x_l)$ this means $K = \{l\}$ with $l \in E$;
3. $\delta(\xi) \in \mathbb Z$, and some lift has order exactly $\delta(\xi)$;
4. the vertex of $z'$ for the weight $(1,1,1)$ at $\xi'$ is solvable, so the step is a $(1,1,1)$ rise (Definition 3.30.16).

Lean: none yet

*Proof.* If $\omega(\xi) = 0$, then $\omega$ stays $0$ along the branch by Theorem 4.4.13 of Volume 7, whatever step the rule takes, so there is no rise. So $\omega(\xi) > 0$, and the step is not a monomial step. A divisorial step has $K = \emptyset$, and Theorem 3.38.4 gives $\omega(\xi') \le \omega(\xi)$. So the step is a main step. In a main step each $\mu_k < 1$, so no surface $V(z, x_k)$ is permissible (Remark 4.4.2 (4)), and the center is the point or an $\omega$-constant curve. This is (1). The case $\nu \ne 0$ gives no rise (the Setting), and $K \cap E \ne \emptyset$ is Corollary 3.38.5 (1). Then (3) is Theorem 3.40.3 (2) for the point and Proposition 3.40.5 (4) for a curve. A lift exists only if $N \ge 1$, that is, only if the vertex of $c_0' = z'$ is solvable. This is (4). $\square$

So the integrality of Theorem 3.40.3 holds for every rise of the rule at a rational point, not only for the point blowups. For the point blowups, (4) was already in Section 3.30 as an observation on the data, and Proposition 4.5.30 of Volume 7 proves it under (G1).

**Corollary 3.40.7 (a slope that is not an integer stops a rise).** Let $\xi$ be a point of multiplicity $2p$ with $\delta(\xi) \notin \mathbb Z$. Then no step of Rule 61.9' from $\xi$ to a $k$-rational point is a rise, whatever the center. In particular, if a rise $\xi \to \xi'$ gives $\delta(\xi') \notin \mathbb Z$, then the next step of the branch is not a rise.

Lean: none yet

*Proof.* This is Theorem 3.40.6 (3) at $\xi$, and at $\xi'$ for the second claim. $\square$

The hypothesis of the second claim can fail: Example 3.40.10 is a rise after which $\delta(\xi') = 2$. Corollary 3.40.7 also says nothing about two rises with steps between them, because a curve step or a divisorial step changes $\delta$.

### The window for the new slope

**Lemma 3.40.8 (the window for $\delta'$).** Let the blowup of the point raise $\omega$ at a $k$-rational point $\xi'$, and write $\delta' = \delta(\xi')$. Then
$$2\delta - 1 - M < \delta' \le 2\delta - 1 - \theta_j(c),$$
and $\delta' > \delta - 1$. The slope $\delta'$ is an integer if and only if the integer $n = 2\delta - 1 - \delta'$ exists with
$$\mu_j \le \theta_j(c) \le n < M,$$
and then $\delta' = 2\delta - 1 - n$. So:

1. if $\mu_j > 0$ and $M \le 1$, then $\delta' \notin \mathbb Z$;
2. if $\delta' \in \mathbb Z$, then either $n \ge 1$ and $M > 1$, or $n = 0$, $\mu_j = \theta_j(c) = 0$ and $\delta' = 2\delta - 1$.

Lean: none yet

*Proof.* The upper bound is the bound $\varphi_c(\mathbf w_j) \le 2\delta - \theta_j(c)$ of the proof of Proposition 3.40.2, with $\delta' = \varphi_c(\mathbf w_j) - 1$. For the lower bound, the same proof gives $\omega(\xi') \le \delta' - (\delta - 1) - \sum_{k \in E_0} \mu_k$, and $\omega(\xi) = \delta - M - \sum_{k \in E_0} \mu_k$. So $\omega(\xi') > \omega(\xi)$ gives $\delta' > 2\delta - 1 - M$. At a rise $\omega(\xi) > 0$ by Theorem 4.4.13 of Volume 7, so $M \le \sum_{k \in E} \mu_k = \delta - \omega(\xi) < \delta$, and $\delta' > \delta - 1$. By Theorem 3.40.3, $\delta \in \mathbb Z$, so $n = 2\delta - 1 - \delta'$ is an integer if and only if $\delta'$ is one. The window gives $\theta_j(c) \le n < M$, and $\theta_j(c) \ge \mu_j$ by Proposition 3.40.2. For (1), $\mu_j > 0$ gives $n \ge \theta_j(c) \ge \mu_j > 0$, so $n \ge 1$, and then $M > n \ge 1$. For (2), if $n = 0$, then $0 \le \mu_j \le \theta_j(c) \le 0$. $\square$

### Examples

**Example 3.40.9 (the known rises).** Lemma 3.40.8 (1) applies to the rises of Sections 3.30, 3.34 and 3.38.

- *Example 3.38.8.* Here $p = 3$, $E = \{0, 1, 2\}$, $\delta = 2$, $\mu = (\frac23, \frac14, \frac23)$, $j = 0$ and $K = \{1\}$. So $M = \mu_0 + \mu_1 = \frac{11}{12} \le 1$ and $\mu_0 > 0$, and $\delta' \notin \mathbb Z$. Indeed $\delta' = \frac73$. The window is $(\frac{25}{12}, 3 - \theta_0(c)]$, and $\theta_0(c) \ge \mu_0 = \frac23$, so $\delta' = \frac73$ is the top of the window and $\theta_0(c) = \frac23$. The only lift is $H = \rho x_0 x_2$, of order $2 = \delta$, from the form $C = \rho x_0 y_2$ with $\beta = (1, 0, 1)$ and $\beta_0 = 1 = \delta - 1$. In $\tilde x_1 = x_1 - \lambda x_0$, the coefficient $a_3 = 2x_0^2 x_1 x_2^3$ contains $2\lambda x_0^3 x_2^3 = 2\rho^3 (x_0 x_2)^3$, the cube of Theorem 3.40.3 (2) with $\gamma = (1, 0, 1)$.
- *Theorem 4.4.8 of Volume 7.* Here $E = \{0, 2\}$, $\mu = (\frac1p, \frac12, \frac{p-1}p)$, $j = 0$ and $K = \{2\}$. So $M = \frac1p + \frac{p-1}p = 1$ and $\mu_0 > 0$, and $\delta' \notin \mathbb Z$, for each odd $p$. For $p = 3$, $\delta' = \frac73$.
- *Theorem 4.4.7 of Volume 7.* Here $E = \{0, 1, 2\}$, $\mu = (\frac1{p+1}, \frac12, \frac{p-1}{p+1})$, $j = 0$ and $K = \{2\}$. So $M = \frac{p}{p+1} < 1$, and $\delta' \notin \mathbb Z$.

So in these rises $\delta'$ is not an integer for a structural reason: only one component is left, and the sum $M$ is at most $1$. An integer $\delta'$ needs a larger $M$, and so at least two components $V(x_k)$, $k \in K \cap E$, or one with a large $\mu_k$. The next example has $K = \{1, 2\}$.

**Example 3.40.10 (an integer slope after a rise).** Let $p = 3$, let $k$ be a perfect field of characteristic $3$, let $E = \{0, 1, 2\}$, and let
$$F = x_0 x_1 x_2^2\, (x_1 x_2 + 2x_1^2 + x_0 x_2 + 2x_0 x_1 + 2x_0^2), \qquad f = (z^3 + F)^2 + 2x_0^7 x_1^{14} x_2^{39}.$$
So $a_3 = 2F$, $a_6 = F^2 + 2x_0^7 x_1^{14} x_2^{39}$, and $a_1 = a_2 = a_4 = a_5 = 0$. The form $F$ has the five monomials
$$x_0 x_1^2 x_2^3, \quad 2x_0 x_1^3 x_2^2, \quad x_0^2 x_1 x_2^3, \quad 2x_0^2 x_1^2 x_2^2, \quad 2x_0^3 x_1 x_2^2,$$
of degree $6$, and none of them is a cube. A direct expansion modulo $3$ gives the identity
$$F = x_0 x_2^2 (x_1 - x_0)^2 (x_2 - x_1) - (x_0 x_2)^3, \tag{40.1}$$
since $(x_1 - x_0)^2 = x_1^2 + x_0 x_1 + x_0^2$ modulo $3$, and the term $x_0^3 x_2^3$ of the product cancels against the cube. The identity shows how the germ works. The first term vanishes to order $3$ along the line $x_1 = x_2 = x_0$, and the second term is a cube.

*The invariants at $\xi$.* Let $c = z + h$ be any coordinate. By (38.1) and $a_1 = a_2 = 0$,
$$a_1^{(c)} = -6h = 0, \qquad a_2^{(c)} = 15h^2 = 0, \qquad a_3^{(c)} = 2F - 20h^3 = 2F + h^3$$
in characteristic $3$. Since $k$ is perfect, $h^3$ is a series in the cubes $x^{3\beta}$. So the five monomials of $F$ are in $a_3^{(c)}$ for every $c$, and $\varphi_c(v) \le v(F)/3$ for every weight $v$. For the coordinate $z$, $v(a_6)/6 = v(F)/3$ for the seven weights, since the monomial $x_0^7 x_1^{14} x_2^{39}$ has larger values. So $z$ reaches the bound for every weight, and it is simultaneously prepared, with
$$\delta = 2, \qquad \mu = (\tfrac13, \tfrac13, \tfrac23), \qquad \delta_{01} = \delta_{02} = \delta_{12} = 1, \qquad \omega = 2 - \tfrac43 = \tfrac23.$$
Here $\delta_{01} = 1$ comes from $x_0 x_1^2 x_2^3$, $\delta_{02} = 1$ from $2x_0 x_1^3 x_2^2$, and $\delta_{12} = 1$ from $2x_0^3 x_1 x_2^2$. The value $a_3$ is not a cube, so $f$ is not a unit times $(z - \varphi)^6$. No $\mu_k$ is $\ge 1$, and $\omega > 0$, so the rule takes a main step. The curves have $\omega(\eta_{01}) = 1 - \frac23 = \frac13$, $\omega(\eta_{02}) = 1 - 1 = 0$ and $\omega(\eta_{12}) = 1 - 1 = 0$. None of them is $\frac23$, so no curve is $\omega$-constant, and the rule blows up the point, for each tie-break.

*The chart.* Take the chart of $x_0$ at $\lambda = (1, 1)$. So $x_1 = x_0(1 + y_1)$, $x_2 = x_0(1 + y_2)$, $z = x_0 z'$, $j = 0$, $K = \{1, 2\}$, $E_0 = \emptyset$ and $E' = \{0\}$. Write $x_0$ for $y_0$. By (40.1), with $x_1 - x_0 = x_0 y_1$ and $x_2 - x_1 = x_0(y_2 - y_1)$,
$$F = x_0^6 \big( y_1^2 (y_2 - y_1)(1 + y_2)^2 - (1 + y_2)^3 \big) = x_0^6 (2 + T),$$
where $(1 + y_2)^3 = 1 + y_2^3$ in characteristic $3$, and
$$T = y_1^2 (y_2 - y_1)(1 + y_2)^2 - y_2^3 = 2y_1^3 + y_1^2 y_2 + 2y_2^3 + 2y_1^2 y_2^2 + y_1^3 y_2 + y_1^2 y_2^3 + 2y_1^3 y_2^2.$$
The polynomial $T$ has no terms of degree $0$, $1$ or $2$. Its part of degree $3$ is $T_3 = 2y_1^3 + y_1^2 y_2 + 2y_2^3$, and $T_3$ is not a cube because of the term $y_1^2 y_2$. The strict transform is
$$f' = x_0^{-6} f = \big(z'^3 + x_0^3 (2 + T)\big)^2 + 2x_0^{54} u, \qquad u = (1 + y_1)^{14} (1 + y_2)^{39},$$
a unit. Its coefficients in $z'$ are $b_3 = 2x_0^3 (2 + T) = x_0^3 + 2x_0^3 T$ and $b_6 = x_0^6 (2 + T)^2 + 2x_0^{54} u$. The point $\xi'$ is at $z' = 0$, so $\nu = 0$.

*The new preparation.* At $z'$, $b_3$ has order $3$ and $b_6$ has order $6$, so the vertex for $(1,1,1)$ has the value $1$, with the initial part
$$z'^6 + x_0^3 z'^3 + x_0^6 = (z'^3 + 2x_0^3)^2 = (z' - x_0)^6.$$
So this vertex is solvable with $C_0 = -x_0$, and the step is a $(1,1,1)$ rise if it is a rise. Put $Z = z' - x_0$. Then $Z^3 = z'^3 - x_0^3 = z'^3 + 2x_0^3$, and
$$f' = (Z^3 + x_0^3 T)^2 + 2x_0^{54} u.$$
The lift is $H_0 = x_0 C_0 = -x_0^2$, of order $2 = \delta$, and $c = z - x_0^2$. This agrees with Lemma 3.40.1: $C_0 = -y_0$ has $\beta_0 = 1 = \delta - 1$. It also agrees with the last item of Theorem 3.40.3 (2): in $\tilde x$, $a_3 = 2F = 2x_0^6 (2 + T(\tilde x / x_0))$ contains $4x_0^6 = x_0^6 = (x_0^2)^3$, so $\gamma = (2, 0, 0)$.

*The invariants at $\xi'$.* In $Z$ the coefficients are $b_3 = 2x_0^3 T$, $b_6 = x_0^6 T^2 + 2x_0^{54} u$, and the other $b_i$ are $0$. The argument at $\xi$ applies again: for each coordinate $Z + h'$, the coefficients $b_1$ and $b_2$ stay $0$, and $b_3$ changes only by the cube $h'^3$. The monomial $x_0^3 y_1^2 y_2$ of $b_3$, with the coefficient $2$, is not a cube, so it is in $b_3$ for every coordinate. It gives $\delta(\xi') \le \frac63 = 2$ and $\mu_0(\xi') \le \frac33 = 1$. The coordinate $Z$ reaches both bounds: $b_3$ has order $6$ and $v_{e_0}(b_3) = 3$, and $b_6$ has order $12$ and $v_{e_0}(b_6) = 6$. So
$$\delta(\xi') = 2, \qquad \mu_0(\xi') = 1, \qquad \omega(\xi') = 2 - 1 = 1 > \tfrac23 = \omega(\xi).$$
The step is a $(1,1,1)$ rise of $\frac13$, and $\delta' = 2$ is an integer. The vertex of $Z$ for $(1,1,1)$ is not solvable, since its initial part is $(Z^3 + x_0^3 T_3)^2$ and $x_0^3 T_3$ is not a cube. So $N = 1$.

*The bounds.* Theorem 3.38.4 gives $\omega(\xi') \le \omega + \mu_1 + \mu_2 = \frac53$. For Proposition 3.40.2, the face of $c$ is all of $a_3^{(c)} = x_0^3 b_3 = 2x_0^6 T(\tilde x / x_0)$, which is homogeneous of degree $6$, together with the terms of degree $12$ of $a_6^{(c)}$. A monomial $y_1^a y_2^b$ of $T$ gives the monomial $x_0^{6 - a - b} \tilde x_1^a \tilde x_2^b$ of $a_3^{(c)}$, and $a + b \ge 3$, so $\theta_0(c) = \frac33 = 1$, reached by $(3, 3, 0)$, $(3, 2, 1)$ and $(3, 0, 3)$. The terms of $a_6^{(c)}$ give the same value. So the bound of Proposition 3.40.2 is $\delta - \theta_0(c) = 1 = \omega(\xi')$, an equality. For Lemma 3.40.8, $M = \mu_0 + \mu_1 + \mu_2 = \frac43 > 1$, the window is $(\frac53, 2]$, and $n = 1$ satisfies $\mu_0 = \frac13 \le \theta_0(c) = 1 \le n < \frac43$. This is the first case of Lemma 3.40.8 (2).

*The next step.* At $\xi'$, $\mu_0(\xi') = 1$, so the rule takes the divisorial step $V(Z, x_0)$. It cannot rise (Theorem 3.38.4). With $Z = x_0 Z_1$, the strict transform is $(Z_1^3 + T)^2 + 2x_0^{48} u$. The same argument gives $\delta = 1$ from the monomial $y_1^2 y_2$ of $2T$, $\mu_0 = 0$ from the same monomial, and $\omega = 1$. The rest of the tree is in Proposition 3.40.14 (5): the full search of the rule is complete, with 26 nodes, and each branch has at most one rise [C].

*How the germ was found.* The form $F$ was chosen so that $F(1, \lambda + t) = c_0 + (\text{terms of degree} \ge p \text{ in } t)$ with $c_0 \ne 0$, and with a part of degree $p$ that is not a $p$-th power. Then the lift removes $c_0 x_0^{2p}$ from $a_p$, and what is left of the face has $x_0$-exponent exactly $p$ in $a_p$, so $\theta_0(c) = 1$ and $\delta' = 2\delta - 1 - 1 = 2$. The search of research note 110a found 600 such pairs $(F, \lambda)$ with $F$ divisible by a monomial of degree 3 to 5 [C].

**Remark 3.40.11 (what a rise uses up).** Research note 110 proposed two quantities that a rise uses up. The first is the set $K \cap E$ of components of the boundary that the new point leaves (Theorem 3.38.4). The strict transforms of these components do not pass through the points over $\xi'$, so they never come back. But the new exceptional divisor $V(x_j)$ is in $E'$, and a later step can leave it. The second quantity was the integrality of $\delta$. Theorem 3.40.6 shows that a rise needs it, and the data of research note 110 suggested that a rise destroys it. Example 3.40.10 shows that a rise need not destroy it. So the correct statement is this. Each rise uses up $K \cap E \ne \emptyset$. It needs $\delta \in \mathbb Z$ and a lift of order exactly $\delta$, which is the $p$-th root of a monomial of $\operatorname{in}_{p\delta} a_p^{(z)}$ in $\tilde x$. It lands in the window $(2\delta - 1 - M, 2\delta - 1 - \theta_j(c)]$ of Lemma 3.40.8. Integrality is not lost in general. The mechanism is the following. The initial forms $\operatorname{in}_{i\delta} a_i^{(z)}$ carry the factors $x_k^{\lceil i\mu_k \rceil}$, $k \in K$. After the change $\tilde x_k = x_k - \lambda_k x_j$, these factors put a power of $x_j$ of size at least $i(\mu_j + \sum_{k \in K} \mu_k)$ on the lowest piece of the face in the variables $\tilde x_K$, and this power blocks a rise. Only a lift of order exactly $\delta$ can change the face.

### Two point steps

Let $\xi \to \xi' \to \xi''$ be two blowups of points. The first is in the chart of $x_j$ at $\lambda$, with $K$, and we use its coordinates $\tilde x$. The second is at $\xi'$, in the chart of $y_{j'}$, at $y_k / y_{j'} = \lambda'_k$ for $k \in K' = \{k \ne j' : \lambda'_k \ne 0\}$.

**Lemma 3.40.12 (straightening).** Let $j' = j$, or let $j' \ne j$ and $j \notin K'$. Put $\hat x_j = \tilde x_j$ and

- if $j' = j$: $\hat x_k = \tilde x_k - \lambda'_k \tilde x_j^2$ for $k \in K'$;
- if $j' \ne j$: $\hat x_k = \tilde x_k - \lambda'_k \tilde x_{j'}$ for $k \in K'$;
- $\hat x_l = \tilde x_l$ for the other indices.

Then:

1. $\hat x$ is a regular system of parameters of $R$;
2. in $\hat x$, the point $\xi'$ is the origin of the chart of $\hat x_j$, and $\xi''$ is the origin of the chart of $j'$ over it, so the composite of the two charts sends each monomial of $\hat x$ to a monomial of the coordinates at $\xi''$;
3. let $c$ be a coordinate at $\xi$ with transforms $c'$ at $\xi'$ and $c''$ at $\xi''$, and let the vertex of $c''$ for $(1,1,1)$ at $\xi''$ be solvable with the form $C$; then the lift $H = x_j y_{j'} C$ of $C$ to $\xi$, written in $\hat x$, is a polynomial whose monomials are $\hat x^{\alpha/p}$ with $\alpha \in \operatorname{supp} a_p^{(c)}$ in $\hat x$, and $\varphi_{c + H} \ge \varphi_c$ in $\hat x$.

Lean: none yet

*Proof.* Let $j' = j$. The chart coordinates at $\xi'$ are $y_j = \tilde x_j$ and $y_k = \tilde x_k / \tilde x_j$. Put $\hat y_k = y_k - \lambda'_k y_j$ for $k \in K'$ and $\hat y_l = y_l$ for the other $l$. This is a linear change at $\xi'$, and in $\hat y$ the point $\xi''$ is the origin of the chart of $\hat y_j = y_j$, since $\hat y_k / y_j = y_k / y_j - \lambda'_k$ vanishes at $\xi''$. Also
$$\hat y_k = \frac{\tilde x_k}{\tilde x_j} - \lambda'_k \tilde x_j = \frac{\tilde x_k - \lambda'_k \tilde x_j^2}{\tilde x_j} = \frac{\hat x_k}{\hat x_j}.$$
So $\hat y$ are the chart coordinates of $\hat x$ in the chart of $\hat x_j = \tilde x_j$, and $\xi'$ is the origin of this chart, since each $\hat y_k$ vanishes at $\xi'$. The change $\tilde x \mapsto \hat x$ is triangular with the identity as linear part, so it is an automorphism of $R$. This gives (1) and (2). Let $j' \ne j$ and $j \notin K'$. Then $\hat y_k = y_k - \lambda'_k y_{j'} = (\tilde x_k - \lambda'_k \tilde x_{j'}) / \tilde x_j = \hat x_k / \hat x_j$ for $k \in K'$, and $\hat x$ comes from $\tilde x$ by an invertible linear change. The same argument applies.

For (3), apply Lemma 3.38.2 (1) twice, in the coordinates $\hat x$ at $\xi$ and $\hat y$ at $\xi'$, where both steps are at chart origins. At $\xi'$, each monomial of $y_{j'} C$ is $\hat y^{\alpha'/p}$ with $\alpha' \in \operatorname{supp} b_p^{(c')}$. By Lemma 3.38.1, $\alpha' = \alpha^\flat - p e_j$ with $\alpha \in \operatorname{supp} a_p^{(c)}$, and the computation of the proof of Lemma 3.38.2 (1) gives $\hat x_j \hat y^{\alpha'/p} = \hat x^{\alpha/p}$. The proof of Lemma 3.38.2 (2) uses only this shape of the monomials of $H$, so it applies to the composite. $\square$

The change $\hat x$ keeps $\mathfrak m$ and $(x_j)$, so $\delta$ and $\mu_j$ have the same values in $\hat x$. For $j' = j$ it also keeps the monomial valuation of the weight $\mathbf w_j = (1, 2, 2)$, with $1$ at $j$, because $\tilde x_k$ and $\tilde x_j^2$ have the same weight $2$. It does not keep the prime $(x_k)$ for $k \in K'$. If $j \in K'$, there is no straightening in $R$. The new coordinate at the index $j$ would have to be the chart variable, an element of $R$, but $y_j - \lambda'_j y_{j'} = \tilde x_j - \lambda'_j \tilde x_{j'} / \tilde x_j$ is not in $R$.

**Proposition 3.40.13 (two point steps in one chart).** Let both steps be blowups of points of Rule 61.9' in the chart of the same index $j$, with $\nu = 0$ at $\xi'$, and let $\delta(\xi') > 1$. Let $c$ be the end of the lifts of the first step. Lift to $\xi$, by Lemma 3.40.12 (3), the solving forms of the process of Proposition 3.38.3 at $\xi''$ that starts from $c'$, and let $\hat c$ be the result. Write $(1, 3, 3)$ and $(1, 2, 2)$ for the weights with $1$ at $j$. Then $c'/y_j$ vanishes at $\xi''$, and
$$\omega(\xi'') \le \varphi_{\hat c}(1, 3, 3) - \varphi_{\hat c}(1, 2, 2) \le \varphi_{\hat c}(1, 2, 2) - \delta \le \min\big(\delta(\xi') + 1 - \delta,\ \delta - \theta_j(\hat c)\big),$$
with $\varphi_{\hat c}$ and $\theta_j(\hat c)$ computed in $\hat x$, and $\delta - \theta_j(\hat c) \le \delta - \mu_j$. If both steps are rises, then $K' \cap E_0 \ne \emptyset$ and $\varphi_{\hat c}(1, 3, 3) - \varphi_{\hat c}(1, 2, 2) > \omega(\xi') > \omega(\xi)$. If the first step is a rise and $\delta \ge 2$, then $\delta(\xi') > 1$ holds.

Lean: none yet

*Proof.* *The point $\xi''$ lies on $c'/y_j = 0$.* Let $\bar z$ be a simultaneously prepared coordinate at $\xi'$. Since $\delta(\xi') > 1$, Remark 4.4.2 (6) puts each point of multiplicity $2p$ over $\xi'$ on $\bar z / y_j = 0$. The coordinate $c'$ is prepared at $\xi'$, since $\varphi_{c'}(1,1,1) = \delta(\xi')$. By Remark 4.4.2 (4), $c' - \bar z$ has order at least $\delta(\xi') > 1$, so at least $2$, and $(c' - \bar z)/y_j$ vanishes at each point over $\xi'$. So $c'/y_j$ vanishes at $\xi''$. Then the process of Proposition 3.38.3 at $\xi'$ can start from $c'$, and its part (1) holds for this start, since its proof uses only the vertex criterion.

*The weights.* By (38.4) for the second step, then for the first step in $\hat x$, the weight $(1,1,1)$ at $\xi''$ goes to $(1, 2, 2)$ at $\xi'$ minus $1$, and $(1, 2, 2)$ goes to $(1, 3, 3)$ at $\xi$ minus $1$. So $\delta(\xi'') = \varphi_{\hat c}(1, 3, 3) - 2$. The weight $e_j$ at $\xi''$ goes to $(1,1,1)$ at $\xi'$ minus $1$, and then to $(1, 2, 2)$ at $\xi$ minus $1$, so $\mu_j(\xi'') \ge \varphi_{\hat c}(1, 2, 2) - 2$. The other components of $E''$ have $\mu \ge 0$. Subtracting gives the first inequality.

*The other bounds.* The lifts lower no slope (Lemma 3.40.12 (3)), so $\varphi_{\hat c}(1,1,1) = \delta$. Since $(1, 3, 3) + (1, 1, 1) = 2 \cdot (1, 2, 2)$, superadditivity and homogeneity give $\varphi_{\hat c}(1, 3, 3) + \delta \le 2\varphi_{\hat c}(1, 2, 2)$, which is the second inequality. Next, $\varphi_{\hat c}(1, 2, 2) - 1 = \varphi_{\hat c'}(1, 1, 1) \le \delta(\xi')$. Finally, the evaluation of the proof of Proposition 3.40.2 at a monomial of the face of $\hat c$ gives $\varphi_{\hat c}(1, 2, 2) \le 2\delta - \theta_j(\hat c)$, and $\theta_j(\hat c) \ge \varphi_{\hat c}(e_j) \ge \varphi_z(e_j) = \mu_j$, since $(\hat x_j) = (x_j)$.

*Two rises.* By Corollary 3.38.5 (1) at $\xi'$, the second rise needs $K' \cap E' \ne \emptyset$. Here $j' = j \notin K'$ and $E' = \{j\} \sqcup E_0$, so $K' \cap E_0 \ne \emptyset$. The last claim is Lemma 3.40.8: $\delta(\xi') > \delta - 1 \ge 1$. $\square$

The bounds of Proposition 3.40.13 do not exclude two rises in a row. The bound $\delta(\xi') + 1 - \delta$ is the same number as the bound of Remark 3.38.6 for $\omega(\xi')$ with $E_0 = \emptyset$, so it gives nothing new. A proof that excludes them needs an upper bound for $\varphi_{\hat c}(1, 3, 3) - \varphi_{\hat c}(1, 2, 2)$ that uses the lift of order $\delta$ of the first rise. In Example 3.40.10 the set $E_0$ is empty, so Proposition 3.40.13 excludes a second rise in the chart of $x_0$ there.

### What the computer shows

**Proposition 3.40.14 (checks by computation).** The following are exact computations over $\mathbb F_3$ or $\mathbb F_5$, with the code of research notes 110 and 110a, over $\mathbb F_p$-rational points only [C].

1. *The stress test of research note 110.* It walks the rule graph breadth first over all centers. On each point edge, for each $\lambda$ and each $\nu$, it computes the orders $1 + \beta_j$ of the lifts (Lemma 3.40.1), and it checks: (a) a rise has $\delta \in \mathbb Z$, and $\delta$ is among the lift orders; (b) if $\delta$ is not among the lift orders, the bound of Theorem 3.40.3 (1) holds. The column "tight" counts the edges where (b) is an equality. There is no violation of (a) or (b). For the named germs the walk stops at depth 40 or at 3000 nodes, and the limit that cuts the walks is the node cap: g981_18 stops at the cap with 3001 nodes, so its row describes a truncated graph. The germs Q are those of Example 3.34.10.

| germ | nodes | point edges | rises | tight |
|---|---|---|---|---|
| Theorem 4.4.8, $p = 3$ | 318 | 266 | 2 | 30 |
| Theorem 4.4.7, $p = 3$ | 157 | 128 | 2 | 26 |
| Theorem 4.4.8, $p = 5$ | 484 | 578 | 4 | 74 |
| Theorem 4.4.7, $p = 5$ | 98 | 104 | 4 | 13 |
| Q | 525 | 344 | 2 | 45 |
| Q $+ x_0^2 x_1^7 x_2^4$ | 791 | 425 | 2 | 52 |
| Q $+ x_0^3 x_1^7 x_2^3$ | 1840 | 661 | 8 | 59 |
| g981_18 (truncated) | 3001 | 122 | 4 | 17 |

The rises of Q $+ x_0^3 x_1^7 x_2^3$ are at the depths 0, 5, 10 and 15, on different branches. The random germs are 400 germs for each seed of the generator of research note 98, with $p = 3$ and depth 12 (the seeds 981 and 983 biased):

| seed | nodes | point edges | rises | tight |
|---|---|---|---|---|
| 981 | 44275 | 23371 | 8 | 3448 |
| 982 | 39379 | 22654 | 20 | 3100 |
| 983 | 43635 | 21560 | 6 | 2997 |

In all, 67585 random and 2628 named point edges were checked, with 34 and 28 rise edges. The bound of Theorem 3.40.3 (1) is an equality on 9545 random and 316 named point edges. The output files of the random runs store only counts. The rerun in item 2 reproduces their node and edge counts exactly, and it confirms that each of the 34 random rises has $\delta = 2$ and the lift orders $\{2\}$.
2. *The rerun of research note 110a.* It runs the same rule graphs (the three seeds, and the 8 named germs at depth 8). On the point edges it checks Proposition 3.40.2, the inequality $\theta_j(c) \ge \mu_j$, and Steps 1 and 2 of the proof of Theorem 3.40.3. On the curve edges it checks parts (1), (3) and (4) of Proposition 3.40.5 and the bound $\eta_l(z) \le \delta - \sum_k \mu_k$ for $\lambda \ne 0$. It records $\delta'$ at each rise.

| run | nodes | point edges | curve edges | point rises | curve rises | integer $\delta'$ | violations |
|---|---|---|---|---|---|---|---|
| seed 981 | 44275 | 23371 | 29612 | 8 | 0 | 0 | 0 |
| seed 982 | 39379 | 22654 | 24600 | 20 | 0 | 0 | 0 |
| seed 983 | 43635 | 21560 | 30100 | 6 | 0 | 0 | 0 |
| named, depth 8 | 941 | 670 | 792 | 24 | 0 | 0 | 0 |

Each rise has $\delta = 2$ and the lift orders $\{2\}$, and no curve step is a rise. The values of $\delta'$ are $\frac73$ (seeds 981 and 982), $\frac{13}6$ (all three seeds), and $\frac43$ and $\frac76$ (seed 982), and $\frac73$, $\frac{11}5$ and $\frac{13}6$ for the named germs; $\frac{13}6$ occurs for g981_18. So $\delta'$ is not always of the form $2 + \frac rp$. The 12 rise edges with $K = \{1, 2\}$ are all in seed 982, in two germs, with $M = \frac{28}{15}$ and $\delta' \in \{\frac43, \frac76\}$, so $\delta' < \delta$ there. The other 22 random rises have $|K| = 1$, $M \le 1$ and $\mu_j > 0$, so Lemma 3.40.8 (1) proves $\delta' \notin \mathbb Z$ for them.
3. *Perturbed germs.* Research note 110a perturbs the named germs at random:

| run | germs | nodes | point edges | curve edges | point rises | integer $\delta'$ | violations |
|---|---|---|---|---|---|---|---|
| $p = 3$, depth 4 | 3000 | 82882 | 106558 | 38259 | 1268 | 0 | 0 |
| $p = 5$, depth 3 | 316 | 9964 | 14145 | 1183 | 296 | 0 | 0 |

The rises that were inspected go from $\delta = 2$ to $\frac73$ for $p = 3$ and to $\frac{11}5$ for $p = 5$, all with $|K| = 1$. This agrees with Lemma 3.40.8: the perturbations lower the $\mu_k$, so they keep $M \le 1$. Together with item 2, 85104 curve edges and 39442 more in these runs were checked, with no curve rise and no violation.
4. *A grid for $p = 5$.* The full search of the rule (all tie-breaks, all $\mathbb F_5$-points, 60 seconds for each germ) on 9 germs of the type of Example 3.34.10, each with one monomial added: 4 germs have a rise and 5 have none. The rises are in the germs with the added exponents $(4, 12, 10)$, $(10, 11, 7)$, $(10, 11, 4)$ and $(11, 10, 7)$. Each rise goes from $\delta = 2$ to $\delta' = \frac{11}5$. No branch has two rises, but no search is complete.
5. *The germ of Example 3.40.10.* The root has one center, the point. Of its 13 point edges, one is a rise, with $\delta' = 2$, $\mu' = (1, 0, 0)$, $E' = \{0\}$, $\omega' = 1$ and the lift order $2$. The full search of the rule is complete, with 26 nodes and a longest path of 9 steps, and each branch has at most one rise.
6. *The forms of Example 3.40.10.* The 600 pairs $(F, \lambda)$ of Example 3.40.10 give 540 distinct forms $F$. For each, the germ $(z^3 + F)^2 + 2x_0^7 x_1^{14} x_2^{39}$ with $E = \{0, 1, 2\}$ was searched with the full rule (cap 3000 nodes, 20 seconds for each germ). No branch has two rises. 24 germs have a rise, each at depth 0, with $\omega: \frac23 \to 1$ and $\delta = \delta' = 2$. 500 searches are complete with no rise, and 16 complete and 8 incomplete searches have one rise. Research note 110a gives no count for the other 16 forms.
7. *Inverse constructions.* Research note 110 built germs whose child at a chosen point is a given germ with a rise, by pulling back each monomial. In the four families tried, no germ has a rise at depth 0. These germs have $\delta \notin \mathbb Z$, so Corollary 3.40.7 explains this.

Lean: none yet

These searches are bounded, and they use only rational points over $\mathbb F_3$ and $\mathbb F_5$. They check the proved statements. They have no branch with two rises, but Conjecture 3.34.12 is false (Theorem 3.44.6), so these searches do not reach the germs with a second rise.

### Where the conjecture stands

**Remark 3.40.15 (Conjecture 3.34.12 after this section).** The conjecture is false (Theorem 3.44.6). This remark says what this section gives on a second rise. Theorem 3.40.6 and Theorem 3.38.4 say that a second rise at a rational point $\xi_n$ of a branch needs three things: $\delta(\xi_n) \in \mathbb Z$; a component $V(x_k)$, $k \in K_n \cap E_n$, with $\mu_k > 0$, that the new point leaves; and a $p$-th power of degree $p\delta(\xi_n)$ in $\operatorname{in}_{p\delta} a_p$, in the coordinates $\tilde x$, that gives a lift of order $\delta(\xi_n)$. A counterexample must restore all three after the first rise. The first rise can keep the first condition (Example 3.40.10). After the first rise the boundary contains the new exceptional divisor, so the second condition can come back too. In Example 3.40.10 the boundary after the rise is $E' = \{0\}$. So a second rise right after it needs $0 \in K'$, which is the case $j \in K'$ outside Lemma 3.40.12, or a curve $V(Z, y_0, y_l)$ with $l = 0$ in Proposition 3.40.5, and the search finds neither. The branch of Theorem 3.44.6 restores the three conditions in another way. Its first rise has $\delta' = \frac73 \notin \mathbb Z$, so the first condition fails right after it, and the branch climbs back to $\delta = 2$ with $2 \in K \cap E$ and a new lift of order $2$ before the second rise (Remark 3.44.13).

### What is open

1. The question of Remark 3.30.21. Conjecture 3.34.12 proposed the bound $1$ on the number of rises, and it is false (Theorem 3.44.6). A bound stays open (Remark 3.44.15).
2. A second rise after a rise with an integer $\delta'$, as in Example 3.40.10. By Remark 3.40.15 it needs the case $j \in K'$ of a second point step, or a curve step with $l = j$.
3. The case $\mu_j = \theta_j(c) = 0$ of Lemma 3.40.8 (2), with $\delta' = 2\delta - 1$. Is it possible at a rise? This is settled: no. At every point rise at a rational point $\theta_j(c) > 0$, so $\delta' < 2\delta - 1$, and an integer $\delta'$ satisfies $\delta' \le 2\delta - 2$ (Proposition 3.42.6).
4. Two point steps when $j \in K'$, where Lemma 3.40.12 does not apply.
5. An upper bound for $\varphi_{\hat c}(1, 3, 3) - \varphi_{\hat c}(1, 2, 2)$ that uses the lift of order $\delta$ of the first rise, to finish Proposition 3.40.13.
6. Rises with curve steps and divisorial steps between them, as in Example 3.34.10. A monovariant must control how these steps can make $\delta$ an integer again. Section 3.42 corrects this item. The steps after a rise do make $\delta$ an integer again: in Example 3.34.10 a branch climbs back, three steps after its rise, to a point with the slope data $(\delta, \mu, \omega, E)$ of the point of the rise (Example 3.42.9). So a monovariant cannot be a function of the slope data alone (Remark 3.42.10).
7. Points that are not rational (Step 2 of the proof of Theorem 3.40.3 uses $\lambda_k \in k$), other choices of the free coordinates, and $p \ge 7$.

### Exercises

1. Check the identity (40.1) modulo $3$, and check that $F(1, 1 + t_1, 1 + t_2) = 2 + T(t_1, t_2)$ with the polynomial $T$ of Example 3.40.10.
2. In the point case, let $x^\alpha$ be a monomial of $a_i^{(c)}$ with the image $y^\beta$ in $b_i^{(c')}$. Show that $|\alpha| = \beta_j + i$ and $\alpha_j / i = \delta - \sum_{k \ne j} \beta_k / i$ when $(i, \alpha) \in F(c)$. Use this to find $\theta_0(c) = \frac23$ in Example 3.38.8 and $\theta_0(c) = 1$ in Example 3.40.10 from the coefficients in $Z$.
3. Show that Lemma 3.40.8 (1) gives $\delta' \notin \mathbb Z$ at the rises of Theorems 4.4.7 and 4.4.8 of Volume 7 for each odd $p$.
4. Let $x_l = \tilde x_l + \lambda x_j$ and $x_m$ be as in Proposition 3.40.5. Show that $x_j y^\beta$ has degree $1 + \beta_j + \beta_m$, and that it is a polynomial when $y^\beta$ is a monomial of a solving form (use Lemma 3.38.2 (1)).
5. Show that the change $\hat x_k = \tilde x_k - \lambda'_k \tilde x_j^2$ keeps the monomial valuation of the weight $(1, 2, 2)$ and does not keep the one of the weight $(1, 3, 3)$.
6. In Example 3.40.10, take the chart of $x_0$ at $\lambda = (1, 0)$. Find $K$, $E'$ and the bound $\omega + \sum_{k \in K \cap E} \mu_k$ of Theorem 3.38.4. Use Lemma 3.40.8 (1) to show that if this step is a rise, then $\delta' \notin \mathbb Z$.

### Status

The results are new in research note 110, which works on the task V3 of tamnd/singularity#354. Before this section was written, research note 110a checked Lemma 110.0, Proposition 110.1, Corollary 110.2, Lemma 110.3 and Proposition 110.4 line by line and found them correct. These are Lemma 3.40.1, Proposition 3.40.2, Theorem 3.40.3, Lemma 3.40.12 and Proposition 3.40.13. This section applies its twelve fixes. (1) Note 110 conjectured that $\delta'$ is never an integer after a rise. This is false: Example 3.40.10 is a rise with $\delta' = 2$, computed by hand here, and the full search on it has only one rise on each branch. The text of note 110 that rested on this conjecture is replaced by Remark 3.40.11. (2) The curve case, which note 110 left open, is proved as Proposition 3.40.5, and with it Theorem 3.40.6 covers every rise of the rule. (3) The claim "the next point step cannot rise" is stated for every kind of step and only under the hypothesis $\delta' \notin \mathbb Z$ (Corollary 3.40.7). (4) The values of $\delta'$ at the rises are those of Proposition 3.40.14 (2); they are not all of the form $2 + \frac rp$, and Lemma 3.40.8 explains when an integer can occur. (5) The grid for $p = 5$ has 4 germs with a rise and 5 without, not the reverse. (6) The rises of Q $+ x_0^3 x_1^7 x_2^3$ are at the depths 0, 5, 10 and 15. (7) Provenance: the random output files store counts only, and the rerun confirms the claims on the rises; g981_18 is truncated at the node cap; the walks are cut by the node cap. (8) Superadditivity gives the upper bound of Proposition 3.40.13, not only lower bounds. (9) The second inequality of Proposition 3.40.2 is a direct evaluation at a monomial of the face. (10) The last item of Theorem 3.40.3 (2) is stated in $\tilde x$ and sharpened to a datum of $z$ and $\lambda$. (11) Proposition 3.40.13 states and proves that $c'/y_j$ vanishes at $\xi''$, under $\delta(\xi') > 1$. (12) Theorem 3.40.3 is stated for rational points, and Remark 3.40.4 (3) says that points that are not rational are not covered. The hand computation of Example 3.40.10 was checked again for this section, and the search of Proposition 3.40.14 (5) was run again and gave the same counts. Section 3.34 is changed to cite this section. Section 3.42 settles open item 3 (Proposition 3.42.6) and corrects open item 6 (Example 3.42.9), and the open list is changed to cite it. Section 3.44 shows that Conjecture 3.34.12 is false (Theorem 3.44.6), and the introduction, the text after Proposition 3.40.14, Remark 3.40.15 and the open list are changed to cite it. The map has nodes for Theorems 4.4.7, 4.4.8 and 4.4.13 and Conjecture 4.4.6 of Volume 7 and for Proposition 4.5.30 of Volume 7, which this section uses, and no nodes yet for its new statements. None of the statements has a Lean proof. An outside expert has not yet read the result.

### Notes and references

The results are in research notes 110 and 110a, which continue Sections 3.30, 3.34 and 3.38, Volume 7, Sections 4.4 and 4.5, and research notes 61, 98, 102, 106 and 106a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the solvable vertices are those that the preparation removes.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

The order of the lifts, the face bound and the straightening are elementary. Research note 110 does not know a source for them.
