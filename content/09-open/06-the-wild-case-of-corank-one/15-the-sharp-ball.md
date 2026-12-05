---
title: The sharp ball
nodes: []
sources: [Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The sharp ball

Let $\mathbb{F}$ be a complete field of characteristic $p$ with a valuation of rank one and a finite $p$-basis, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. Put $d(s) = \operatorname{dist}(s, \mathbb{F}^p)$. Section 6.11 moves $s$ by automorphisms of $\mathbb{F}$ inside a ball of radius $C_s$ (Lemma 6.11.9, part 3, and Proposition 6.11.11, part 2). We have $C_s \ge d(s)$ (Lemma 6.11.12, part 1), and Section 6.11 gives no bound for $C_s - d(s)$. This section shows that the radius $d(s)$ is enough for the step by a $p$-th root. If $\nu(r) > d(s)$, then $s + r = \varphi(s) + c^p$ with an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ and an element $c \in \mathbb{F}$, and the fields $\mathbb{F}(s^{1/p})$ and $\mathbb{F}((s + r)^{1/p})$ are isomorphic as valued fields over $k$ (Theorem 6.15.3). The tool is a $p$-basis that starts at $s$ and is almost orthogonal (Lemmas 6.15.1 and 6.15.2). With it the proofs of Lemma 7.4.4, part 2, and Theorem 7.4.5 (Lemma 6.11.4 and Theorem 6.11.5) give an automorphism with a small constant. In a rational complete field of the analytic regime the set $\mathcal{S}$ is then a union of classes of an equivalence relation with the radius $d(s)$ (Corollary 6.15.5). This gives a form of (UP) (Corollary 6.15.6) and two criteria for $s \in \mathcal{S}$ (Corollaries 6.15.7 and 6.15.8). The section also gives the infinitesimal form of the theorem (Proposition 6.15.10), and it states the boundary case $\nu(r) = d(s)$ as an open problem (Problem 6.15.11).

This section does not solve Problem 6.11.13, and it does not prove (UP) for any $m \ge 3$. Theorem 6.15.3 does not say which classes contain an element of $\mathcal{S}$. It gives no orbit statement at the radius $d(s)$: the element $s + r$ is the image of $s$ under an automorphism only up to a $p$-th power. The section does not prove HR($F$) for a field with $d = m + 1$ for which HR($F$) was open, and it does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The setting of this section

We use the notation of Sections 6.11 and 6.12: the facts (F1) to (F5) of Section 6.1, the facts (P1) to (P3) of Section 6.11, the Taylor map and the Hasse derivatives $\partial^{[\alpha]}$ along a finite $p$-basis (Lemma 6.11.3), rational complete fields and rational coordinate systems (Definition 6.11.7), the analytic regime, the set $\mathcal{S}$, the constant $C_s$, the distance $\operatorname{dist}$, positive rational coordinate systems, and the ring $k[[T, X]]$ of Lemma 6.12.3. Lemmas 6.15.1 and 6.15.2 and Proposition 6.15.10 do not use the field $k$. In Theorem 6.15.3 and Remark 6.15.4 the field $k$ is a perfect field, for example the algebraically closed field $k$ of the chapter. From Corollary 6.15.5 on, $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, and $k$ is algebraically closed, as in Section 6.12.

Let $\mathbb{F}$ be a complete field of characteristic $p$ with a valuation $\nu$ of rank one. For $s \in \mathbb{F} \setminus \mathbb{F}^p$ we put
$$d(s) = \operatorname{dist}(s, \mathbb{F}^p) = \sup_{b \in \mathbb{F}}\nu(s - b^p).$$
This number belongs to the element $s$. It is not the number $d(L)$ of a field $L$ of Section 6.11. We say that $d(s)$ is *attained* if $d(s) = \nu(s - b^p)$ for some $b \in \mathbb{F}$. We use four elementary facts.

- (D1) For $s \in \mathbb{F} \setminus \mathbb{F}^p$ the number $d(s)$ is real. Indeed, $d(s) \ge \nu(s - 0^p) = \nu(s) > -\infty$. If $d(s) = \infty$, then $s$ is a limit of $p$-th powers, and $s \in \mathbb{F}^p$, because $\mathbb{F}^p$ is closed in $\mathbb{F}$ by (P1). This is false.
- (D2) For $x, y \in \mathbb{F}$ we have $\operatorname{dist}(-x, \mathbb{F}^p) = \operatorname{dist}(x, \mathbb{F}^p)$ and $\operatorname{dist}(x + y, \mathbb{F}^p) \ge \min(\operatorname{dist}(x, \mathbb{F}^p), \operatorname{dist}(y, \mathbb{F}^p))$. Indeed, $(-b)^p = -b^p$ for each $b$, because $p$ is odd or $-1 = 1$. So $-x - (-b)^p = -(x - b^p)$. For $b, b' \in \mathbb{F}$ we have $x + y - (b + b')^p = (x - b^p) + (y - b'^p)$, so $\operatorname{dist}(x + y, \mathbb{F}^p) \ge \min(\nu(x - b^p), \nu(y - b'^p))$. Take the supremum over $b$ and $b'$.
- (D3) Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $r \in \mathbb{F}$ with $\operatorname{dist}(r, \mathbb{F}^p) > d(s)$. Then $s + r \notin \mathbb{F}^p$ and $d(s + r) = d(s)$. This holds for example if $\nu(r) > d(s)$, or if $r \in \mathbb{F}^p$. Indeed, take $b_1 \in \mathbb{F}$ with $\nu(r - b_1^p) > d(s)$. For each $b \in \mathbb{F}$ we have $s + r - (b + b_1)^p = (s - b^p) + (r - b_1^p)$ and $\nu(s - b^p) \le d(s) < \nu(r - b_1^p)$. So $\nu(s + r - (b + b_1)^p) = \nu(s - b^p)$, and this is a real number. When $b$ runs over $\mathbb{F}$, the element $b + b_1$ runs over $\mathbb{F}$. So $s + r - b'^p \ne 0$ for each $b' \in \mathbb{F}$, and the two suprema are equal.
- (D4) Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $b, c \in \mathbb{F}$ with $c \ne 0$. Then $c^{-p}(s - b^p) \notin \mathbb{F}^p$, and $d(c^{-p}(s - b^p)) = d(s) - p\nu(c)$. Indeed, for $e \in \mathbb{F}$ we have $c^{-p}(s - b^p) - e^p = c^{-p}(s - (b + ce)^p)$, and its value is $\nu(s - (b + ce)^p) - p\nu(c)$. When $e$ runs over $\mathbb{F}$, the element $b + ce$ runs over $\mathbb{F}$.

### Almost orthogonal p-bases

**Lemma 6.15.1 (almost orthogonality of one step).** Let $\mathbb{F}$ be a field of characteristic $p$ with a valuation $\nu$ of rank one. Let $E \subseteq \mathbb{F}$ be a subfield with $\mathbb{F}^p \subseteq E$ that is complete for the restriction of $\nu$. Let $z \in \mathbb{F} \setminus E$, and let $\eta \ge 0$ be a real number with $\nu(z) \ge \operatorname{dist}(z, E) - \eta$. Then for all $a_0, \dots, a_{p-1} \in E$
$$\min_i\nu(a_iz^i) \le \nu\Bigl(\sum_{i < p}a_iz^i\Bigr) \le \min_i\nu(a_iz^i) + (p - 1)\eta.$$

Status: a claim with a written proof. The uniqueness of the extension of the valuation of a complete field of rank one (F1) is quoted. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The checked text quoted the multiplicativity of the Gauss valuation in Step 3. The proof of this fact in Step 3 is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The valuation $\nu$ is not trivial on $\mathbb{F}$, so it is not trivial on $\mathbb{F}^p \subseteq E$. So the restriction of $\nu$ to $E$ has rank one. The field $E$ is complete, so it is closed in $\mathbb{F}$. We have $z \notin E$, so $\operatorname{dist}(z, E)$ is a real number, and $\nu(z) \le \operatorname{dist}(z, E)$ because $0 \in E$. In particular $z \ne 0$.

The left inequality is the ultrametric inequality. Put $f = \sum_ia_iY^i \in E[Y]$. If $f = 0$, both sides are $\infty$. Let $f \ne 0$, and let $n \le p - 1$ be its degree. If $n = 0$, then the three terms are equal. Let $n \ge 1$. Let $\bar E$ be an algebraic closure of $E(z)$. It is an algebraic closure of $E$, because $z^p \in \mathbb{F}^p \subseteq E$. By (F1) the restriction of $\nu$ to $E$ has exactly one extension to each finite extension of $E$ in $\bar E$. These extensions agree on the intersections, so they give exactly one valuation $\bar\nu$ of $\bar E$ that extends $\nu|_E$. The field $E(z)$ is finite over $E$, and $\nu$ is an extension of $\nu|_E$ to it. So $\bar\nu = \nu$ on $E(z)$. Write $f = a_n\prod_{j=1}^n(Y - \rho_j)$ with $\rho_j \in \bar E$.

Step 1: $\bar\nu(z - \rho_j) \le \operatorname{dist}(z, E)$ for each $j$. Put $\rho = \rho_j$. The minimal polynomial $g$ of $\rho$ over $E$ divides $f$, so its degree $e$ is at most $n < p$. An irreducible polynomial over a field of characteristic $p$ that is not separable is a polynomial in $Y^p$, so its degree is at least $p$. So $g$ is separable, and it has $e$ different roots $\rho^{(1)}, \dots, \rho^{(e)}$ in $\bar E$. Their sum is minus the coefficient of $Y^{e-1}$ in $g$, so it lies in $E$. The number $e$ is a unit of the prime field, so $c = e^{-1}\sum_l\rho^{(l)}$ lies in $E$. For each $l$ there is an embedding of $E(\rho)$ in $\bar E$ over $E$ that maps $\rho$ to $\rho^{(l)}$, and it extends to an automorphism $\tau_l$ of $\bar E$ over $E$. We have $\tau_l(z)^p = \tau_l(z^p) = z^p$, because $z^p \in E$. The Frobenius map of $\bar E$ is injective, so $\tau_l(z) = z$. The map $\bar\nu \circ \tau_l$ is a valuation of $\bar E$ that extends $\nu|_E$, so $\bar\nu \circ \tau_l = \bar\nu$ by the uniqueness above. So $\bar\nu(z - \rho^{(l)}) = \bar\nu(\tau_l(z - \rho)) = \bar\nu(z - \rho)$ for each $l$. Now $z - c = e^{-1}\sum_l(z - \rho^{(l)})$, and $e^{-1}$ has the value $0$. So $\nu(z - c) \ge \bar\nu(z - \rho)$. Also $\nu(z - c) \le \operatorname{dist}(z, E)$, because $c \in E$. This proves Step 1.

Step 2: $\bar\nu(z - \rho_j) \le \min(\nu(z), \bar\nu(\rho_j)) + \eta$ for each $j$. If $\bar\nu(\rho_j) \ne \nu(z)$, then $\bar\nu(z - \rho_j) = \min(\nu(z), \bar\nu(\rho_j))$. If $\bar\nu(\rho_j) = \nu(z)$, then Step 1 and the hypothesis give $\bar\nu(z - \rho_j) \le \operatorname{dist}(z, E) \le \nu(z) + \eta = \min(\nu(z), \bar\nu(\rho_j)) + \eta$.

Step 3. Put $\gamma = \nu(z)$. For $h = \sum_ib_iY^i \in \bar E[Y]$ put $w(h) = \min_i(\bar\nu(b_i) + i\gamma)$, with $w(0) = \infty$. We show that $w(gh) = w(g) + w(h)$ for $g, h \in \bar E[Y]$. This is clear if $g = 0$ or $h = 0$. Let $g = \sum_ib_iY^i \ne 0$ and $h = \sum_jc_jY^j \ne 0$. The coefficient of $Y^l$ in $gh$ is $\sum_{i+j=l}b_ic_j$, and each term satisfies $\bar\nu(b_ic_j) + l\gamma \ge w(g) + w(h)$. So $w(gh) \ge w(g) + w(h)$. Let $i_0$ be the least index with $\bar\nu(b_{i_0}) + i_0\gamma = w(g)$, let $j_0$ be the least index with $\bar\nu(c_{j_0}) + j_0\gamma = w(h)$, and put $l = i_0 + j_0$. In the sum for the coefficient of $Y^l$, the term with $i = i_0$ satisfies $\bar\nu(b_{i_0}c_{j_0}) + l\gamma = w(g) + w(h)$. A term with $i < i_0$ has $\bar\nu(b_i) + i\gamma > w(g)$. A term with $i > i_0$ has $j < j_0$ and $\bar\nu(c_j) + j\gamma > w(h)$. So all other terms satisfy $\bar\nu(b_ic_j) + l\gamma > w(g) + w(h)$. So the coefficient of $Y^l$ has the value $w(g) + w(h) - l\gamma$, and $w(gh) \le w(g) + w(h)$.

We have $\nu(a_iz^i) = \nu(a_i) + i\gamma$, so $\min_i\nu(a_iz^i) = w(f)$. By the multiplicativity of $w$,
$$w(f) = \nu(a_n) + \sum_jw(Y - \rho_j) = \nu(a_n) + \sum_j\min(\gamma, \bar\nu(\rho_j)).$$
With Step 2,
$$\nu(f(z)) = \nu(a_n) + \sum_{j=1}^n\bar\nu(z - \rho_j) \le \nu(a_n) + \sum_{j=1}^n\bigl(\min(\gamma, \bar\nu(\rho_j)) + \eta\bigr) = w(f) + n\eta \le \min_i\nu(a_iz^i) + (p - 1)\eta.$$
Here $f(z) = \sum_ia_iz^i$. $\square$

For $n = 1$ the bound is close to the truth. Let $c \in E$ with $\nu(z - c)$ near $\operatorname{dist}(z, E)$, and let $\nu(z) = \operatorname{dist}(z, E) - \eta$. Then $\nu(c) = \nu(z)$, and for $f = Y - c$ the middle term $\nu(z - c)$ is near $\min(\nu(z), \nu(c)) + \eta$.

**Lemma 6.15.2 (an almost orthogonal $p$-basis that starts at $s$).** Let $\mathbb{F}$ be a complete field of characteristic $p$ with a valuation $\nu$ of rank one and with $[\mathbb{F} : \mathbb{F}^p] = p^N$, $N \ge 1$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, let $\eta > 0$ be a real number, and let $b \in \mathbb{F}$ with $\nu(s - b^p) \ge d(s) - \eta$. Then there is a $p$-basis $z = (z_1, \dots, z_N)$ of $\mathbb{F}$ with $z_1 = s - b^p$ such that for all $a_\beta \in \mathbb{F}$, $\beta \in \{0, \dots, p - 1\}^N$,
$$\min_\beta\nu(a_\beta^pz^\beta) \ge \nu\Bigl(\sum_\beta a_\beta^pz^\beta\Bigr) - N(p - 1)\eta.$$

Status: a claim with a written proof. It depends on Lemma 6.15.1 and on (P1) and (F1). It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $\mathbb{F}^p$ is complete by (P1). Put $E_0 = \mathbb{F}^p$ and $z_1 = s - b^p$. We have $z_1 - s \in E_0$, so $\operatorname{dist}(z_1, E_0) = \operatorname{dist}(s, E_0) = d(s)$, and $z_1 \notin E_0$. So $\nu(z_1) \ge \operatorname{dist}(z_1, E_0) - \eta$. Put $E_1 = E_0(z_1)$. We have $z_1^p \in E_0$ and $z_1 \notin E_0$, so $[E_1 : E_0] = p$ by the argument of (P2).

Let $2 \le i \le N$, and assume that $z_1, \dots, z_{i-1}$ are chosen and that $E_{i-1} = \mathbb{F}^p(z_1, \dots, z_{i-1})$ has the degree $p^{i-1}$ over $\mathbb{F}^p$. Then $E_{i-1} \ne \mathbb{F}$, because $i - 1 < N$. The field $E_{i-1}$ is finite over the complete field $\mathbb{F}^p$, so it is complete by (F1), and so it is closed in $\mathbb{F}$. Take $s_i \in \mathbb{F} \setminus E_{i-1}$. Then $\operatorname{dist}(s_i, E_{i-1})$ is a real number: it is at least $\nu(s_i)$, and it is finite because $E_{i-1}$ is closed. So there is $c_i \in E_{i-1}$ with $\nu(s_i - c_i) \ge \operatorname{dist}(s_i, E_{i-1}) - \eta$. Put $z_i = s_i - c_i$. Then $\operatorname{dist}(z_i, E_{i-1}) = \operatorname{dist}(s_i, E_{i-1})$, so $\nu(z_i) \ge \operatorname{dist}(z_i, E_{i-1}) - \eta$. Also $z_i \notin E_{i-1}$ and $z_i^p \in \mathbb{F}^p \subseteq E_{i-1}$. So $E_i = E_{i-1}(z_i)$ has the degree $p$ over $E_{i-1}$, by the argument of (P2), and the degree $p^i$ over $\mathbb{F}^p$.

After $N$ steps $[E_N : \mathbb{F}^p] = p^N = [\mathbb{F} : \mathbb{F}^p]$, so $E_N = \mathbb{F}$. Each $z_i^p$ lies in $\mathbb{F}^p$, so the $p^N$ monomials $z^\beta$ with $\beta \in \{0, \dots, p - 1\}^N$ span $E_N = \mathbb{F}$ over $\mathbb{F}^p$. So they are a basis, and $z$ is a $p$-basis of $\mathbb{F}$. For each $i$ the pair $(E_{i-1}, z_i)$ satisfies the hypotheses of Lemma 6.15.1 with this $\eta$.

Let $g = \sum_\beta a_\beta^pz^\beta$. For $0 \le i \le N$ and $\gamma \in \{0, \dots, p - 1\}^{N-i}$ put $z_{>i}^\gamma = z_{i+1}^{\gamma_1}\cdots z_N^{\gamma_{N-i}}$, and let $B^{(i)}_\gamma$ be the sum of the terms $a_\beta^pz_1^{\beta_1}\cdots z_i^{\beta_i}$ over the $\beta$ with $(\beta_{i+1}, \dots, \beta_N) = \gamma$. Then $B^{(i)}_\gamma \in E_i$ and $g = \sum_\gamma B^{(i)}_\gamma z_{>i}^\gamma$. For $i = N$ there is one empty $\gamma$, and $B^{(N)} = g$. For $i = 0$ we have $\gamma = \beta$ and $B^{(0)}_\beta = a_\beta^p$. We show by descending induction on $i$ that
$$\nu(B^{(i)}_\gamma z_{>i}^\gamma) \ge \nu(g) - (N - i)(p - 1)\eta \quad \text{for each } \gamma.$$
For $i = N$ this is clear. Let $1 \le i \le N$, and assume the claim for $i$. Let $\gamma' \in \{0, \dots, p - 1\}^{N-i+1}$, and write $\gamma' = (j, \gamma)$, where $j$ is the exponent of $z_i$. Then $z_{>i-1}^{\gamma'} = z_i^jz_{>i}^\gamma$ and $B^{(i)}_\gamma = \sum_{j < p}B^{(i-1)}_{(j,\gamma)}z_i^j$ with $B^{(i-1)}_{(j,\gamma)} \in E_{i-1}$. Lemma 6.15.1 for $(E_{i-1}, z_i)$ gives $\nu(B^{(i-1)}_{(j,\gamma)}z_i^j) \ge \nu(B^{(i)}_\gamma) - (p - 1)\eta$. We multiply by $z_{>i}^\gamma$ and use the claim for $i$:
$$\nu(B^{(i-1)}_{\gamma'}z_{>i-1}^{\gamma'}) \ge \nu(B^{(i)}_\gamma z_{>i}^\gamma) - (p - 1)\eta \ge \nu(g) - (N - i + 1)(p - 1)\eta.$$
For $i = 0$ the claim is the inequality of the lemma. $\square$

### The sharp ball

**Theorem 6.15.3 (the sharp ball).** Let $k$ be a perfect field, and let $\mathbb{F} \supseteq k$ be a complete field of characteristic $p$ with a valuation $\nu$ of rank one that is trivial on $k$, such that $[\mathbb{F} : \mathbb{F}^p]$ is finite. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $r \in \mathbb{F}$ with $\nu(r) > d(s)$. Then there are an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ and an element $c \in \mathbb{F}$ with
$$s + r = \varphi(s) + c^p.$$
Also $s + r \notin \mathbb{F}^p$, $d(s + r) = d(s)$, and $\mathbb{F}^p(s + r) = \varphi(\mathbb{F}^p(s))$. The automorphism $\varphi$ extends to an isomorphism of valued fields $\mathbb{F}(s^{1/p}) \to \mathbb{F}((s + r)^{1/p})$ over $k$.

Here $\mathbb{F}(s^{1/p})$ and $\mathbb{F}((s + r)^{1/p})$ lie in an algebraic closure of $\mathbb{F}$, and they have the extensions of $\nu$ of (P2).

Status: a claim with a written proof. It reuses the proofs of Lemma 6.11.4, part 2, and Theorem 6.11.5, now given as Lemma 7.4.4 and Theorem 7.4.5, with another constant, and it depends on Lemma 6.11.3, Lemmas 6.15.1 and 6.15.2, and the facts (P1), (P2) and (F1). It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after two repairs to its proof. The proof given here is the repaired proof. The case $r = 0$ and the list of the properties that the proofs of Section 6.11 use are new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The number $d(s)$ is real by (D1). By (D3), $s + r \notin \mathbb{F}^p$ and $d(s + r) = d(s)$.

The case $r = 0$. Take $\varphi = \mathrm{id}$ and $c = 0$. Then all claims are clear. From now on let $r \ne 0$. Then $\nu(r) - d(s)$ is a positive real number. We have $s \notin \mathbb{F}^p$, so $\mathbb{F} \ne \mathbb{F}^p$, and $[\mathbb{F} : \mathbb{F}^p] = p^N$ with $N \ge 1$, because each step $L \subseteq L(x)$ with $x^p \in L$ has the degree $1$ or $p$. Choose a real number $\eta > 0$ with $Np\eta < \nu(r) - d(s)$. By the definition of $d(s)$ there is $b \in \mathbb{F}$ with $\nu(s - b^p) \ge d(s) - \eta$. Let $z = (z_1, \dots, z_N)$ be the $p$-basis of Lemma 6.15.2 for $s$, $b$ and $\eta$, so $z_1 = s - b^p$. Put $c_0 = N(p - 1)\eta$. Then $c_0 \ge 0$. We have $\nu(z_1) \le d(s)$ by the definition of $d(s)$.

Step 1: the inequality of Lemma 6.11.4, part 1. Number the $p$-basis as in Section 6.11: put $n = N - 1$ and $\zeta_{i-1} = z_i$ for $1 \le i \le N$. Lemma 6.15.2 says: for all $a_\beta \in \mathbb{F}$ with $\beta < p$,
$$\min_\beta\nu(a_\beta^p\zeta^\beta) \ge \nu\Bigl(\sum_{\beta < p}a_\beta^p\zeta^\beta\Bigr) - c_0.$$
This is the inequality of Lemma 6.11.4, part 1, for the $p$-basis $\zeta$ and the constant $c = c_0$.

Step 2: the bound of Lemma 6.11.4, part 2. The field $\mathbb{F}$ has characteristic $p$, it contains the perfect field $k$, and $\zeta$ is a finite $p$-basis. These are the hypotheses of Lemma 6.11.3, so the Taylor map $T$ and the Hasse derivatives $\partial^{[\alpha]}$ along $\zeta$ exist. The proof of Lemma 7.4.3 (Lemma 6.11.3) uses only the definition of a $p$-basis, and in part 4 that $k$ is perfect. We now list what the proof of Lemma 7.4.4, part 2, uses. That proof writes $\kappa$ for the constant $c$ of part 1.

- The formula for $\partial^{[\alpha]}g$ in that proof uses the expansion $g = \sum_{\beta < p}a_\beta^p\zeta^\beta$, which exists because $\zeta$ is a $p$-basis, and Lemma 6.11.3, parts 3 and 5.
- The induction step uses the inequality of part 1 for the $p$-basis $\zeta$ with the constant $c$, applied to the expansion of $g$, and the induction hypothesis for the elements $a_\beta$.
- It uses that the image of a binomial coefficient in $\mathbb{F}$ has the value $0$ or $\infty$, and that $\nu(\zeta^{\beta - \alpha'}) = \nu(\zeta) \cdot \beta - \nu(\zeta) \cdot \alpha'$. For this each $\zeta_i$ must be different from $0$, and this holds for the elements of a $p$-basis. No condition on the signs of the $\nu(\zeta_i)$ is used.
- The identity $c + pD(r - 1) = D(r)$ holds for each real number $c$.
- The last paragraph uses $D(r) = c(p^r - 1)/(p - 1) \le cp^r/(p - 1) \le (cp/(p - 1))|\alpha|$, with $p^{r-1} \le |\alpha|$. Here $c \ge 0$ is used.

The proof uses nothing else. It does not use that $\mathbb{F}$ is complete, it does not use how the constant of part 1 is found (by the equivalence of norms), and it does not use that $\zeta$ is a rational coordinate system. So, with Step 1, the proof of Lemma 7.4.4, part 2, gives: put
$$C_i = \nu(\zeta_i) + \frac{c_0p}{p - 1} = \nu(\zeta_i) + Np\eta \quad (0 \le i \le n).$$
Then $\nu(\partial^{[\alpha]}g) \ge \nu(g) - C \cdot \alpha$ for each $g \in \mathbb{F}$ and each $\alpha \in \mathbb{N}^{n+1}$.

Step 3: the automorphism. We list what the proof of Theorem 7.4.5 (Theorem 6.11.5) uses.

- The bound $\nu(\partial^{[\alpha]}g) \ge \nu(g) - C \cdot \alpha$ of Lemma 6.11.4, part 2, for the family $C$. This is the only place where the constant enters.
- The completeness of $\mathbb{F}$, for the limit of the Cauchy sequence $(S_N(g))$ and for the sum of the series in the proof of the surjectivity.
- Lemma 6.11.3, part 4: each $\partial^{[\alpha]}$ is additive and linear over $k$, the product formula, and $T(\zeta_i) = \zeta_i + Z_i$.
- $\delta \ne 0$, so that $\varepsilon = \min_i(\nu(\delta_i) - C_i)$ is a positive real number.

It does not use that $\mathbb{F}$ is a rational complete field. So the conclusion of Theorem 6.11.5 holds for the $p$-basis $\zeta$, the family $C$ of Step 2 and each $\delta \in \mathbb{F}^{n+1}$ with $\delta \ne 0$ and $\min_i(\nu(\delta_i) - C_i) > 0$. Put $\delta = (r, 0, \dots, 0)$, so $\delta_0 = r$ belongs to $\zeta_0 = z_1$. Then $\delta \ne 0$, $\nu(\delta_i) - C_i = \infty$ for $i \ge 1$, and
$$\nu(\delta_0) - C_0 = \nu(r) - \nu(z_1) - Np\eta \ge \nu(r) - d(s) - Np\eta > 0.$$
So Theorem 6.11.5 in this form gives an automorphism $\varphi = \varphi_\delta$ of the valued field $\mathbb{F}$ over $k$ with $\varphi(z_1) = z_1 + r$ and $\varphi(z_i) = z_i$ for $i \ge 2$.

Step 4: the formula. We have $s = z_1 + b^p$. So
$$\varphi(s) = \varphi(z_1) + \varphi(b)^p = s - b^p + r + \varphi(b)^p.$$
Put $c = b - \varphi(b)$. Then $c^p = b^p - \varphi(b)^p$, and $\varphi(s) + c^p = s + r$.

Step 5: the field $\mathbb{F}^p(s + r)$. The automorphism $\varphi$ maps $\mathbb{F}^p$ onto $\mathbb{F}^p$. So $\varphi(\mathbb{F}^p(s)) = \mathbb{F}^p(\varphi(s))$, and $\varphi(s) \notin \mathbb{F}^p$. We have $s + r = \varphi(s) + c^p$ with $c^p \in \mathbb{F}^p$, so $\mathbb{F}^p(s + r) = \mathbb{F}^p(\varphi(s)) = \varphi(\mathbb{F}^p(s))$.

Step 6: the isomorphism of valued fields. Let $\Omega$ be an algebraic closure of $\mathbb{F}$, and put $\theta = s^{1/p}$ and $\theta' = \varphi(s)^{1/p}$ in $\Omega$. By (P2), $[\mathbb{F}(\theta) : \mathbb{F}] = p$, and $Y^p - s$ is the minimal polynomial of $\theta$ over $\mathbb{F}$. So $\mathbb{F}(\theta) \cong \mathbb{F}[Y]/(Y^p - s)$, and in the same way $\mathbb{F}(\theta') \cong \mathbb{F}[Y]/(Y^p - \varphi(s))$. The ring automorphism of $\mathbb{F}[Y]$ that applies $\varphi$ to the coefficients and fixes $Y$ maps $Y^p - s$ to $Y^p - \varphi(s)$. So it gives an isomorphism of fields $\tilde\varphi \colon \mathbb{F}(\theta) \to \mathbb{F}(\theta')$ that extends $\varphi$ and maps $\theta$ to $\theta'$. It is the identity on $k$. Let $\nu'$ be the valuation of $\mathbb{F}(\theta')$. Then $\nu' \circ \tilde\varphi$ is a valuation of $\mathbb{F}(\theta)$, and on $\mathbb{F}$ it is $\nu \circ \varphi = \nu$. The field $\mathbb{F}$ is complete of rank one, so its valuation has exactly one extension to the finite extension $\mathbb{F}(\theta)$ by (F1). (Also (P2) gives this.) So $\nu' \circ \tilde\varphi$ is the valuation of $\mathbb{F}(\theta)$, and $\tilde\varphi$ is an isomorphism of valued fields over $k$. Next, $(\theta' + c)^p = \varphi(s) + c^p = s + r$. The Frobenius map of $\Omega$ is injective, so $\theta' + c = (s + r)^{1/p}$. We have $c \in \mathbb{F}$, so $\mathbb{F}(\theta') = \mathbb{F}((s + r)^{1/p})$. Both carry the unique extension of $\nu$. So $\tilde\varphi$ is an isomorphism of valued fields $\mathbb{F}(s^{1/p}) \to \mathbb{F}((s + r)^{1/p})$ over $k$ that extends $\varphi$, and $\tilde\varphi(s^{1/p}) = (s + r)^{1/p} - c$.

Step 6 is the last part of the proof of Lemma 7.4.10, part 3 (Lemma 6.11.9). That part uses only (P2), which Section 7.4 calls (R1), and that $\varphi$ is an automorphism of the valued field $\mathbb{F}$ over $k$. The first part of that proof uses Theorem 6.11.5 for the $p$-basis $\zeta^{(j)}$ of Lemma 6.11.9, part 2, with the constant of Lemma 6.11.4, part 1, that the equivalence of norms gives. That constant has no bound in terms of $d(s)$, and the present proof does not use it. Proposition 6.11.11, part 2, is Lemma 6.11.9, part 3, and the present proof does not use it either. $\square$

**Remark 6.15.4 (the radius, the $p$-th power, and the boundary).** Let $k$, $\mathbb{F}$ and $s$ be as in Theorem 6.15.3.

1. The radius $d(s)$ cannot be made smaller. For $b \in \mathbb{F}$ put $r = -(s - b^p)$. Then $s + r = b^p \in \mathbb{F}^p$, so the conclusion $s + r \notin \mathbb{F}^p$ of the theorem fails for $r$. The values $\nu(r) = \nu(s - b^p)$ come as near to $d(s)$ as we want, and $\nu(r) = d(s)$ if $d(s)$ is attained at $b$.
2. The term $c^p$ cannot be left out in general. Let $p \ge 3$, let $\mathbb{F} = k((u))$ with $\nu(u) = 1$, and put $s_0 = u^p + u^{2p+1}$ and $r = u^{2p+2}$. Then no automorphism of the valued field $\mathbb{F}$ over $k$ maps $s_0$ to $s_0 + r$, but Theorem 6.15.3 applies to $s_0$ and $r$.
3. Let $\nu(r) = d(s)$, and assume that $d(s)$ is not attained. Then the proof of Theorem 6.15.3 does not work, and no derivation $D$ of $\mathbb{F}$ with $|D| > 0$ satisfies $D(s) = r$, in the notation of Proposition 6.15.10. We do not know whether $\mathbb{F}((s + r)^{1/p})$ and $\mathbb{F}(s^{1/p})$ are isomorphic as valued fields over $k$ in this case (Problem 6.15.11).

Status: a remark with a written proof of each claim. Parts 1 and 3 and the computation with the theorem in part 2 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof in part 2 that no automorphism of the valued field over $k$ maps $s_0$ to $s_0 + r$ is new in this text and had no check by a second person. The field of part 2 is not a rational complete field of the analytic regime, because $[\mathbb{F} : \mathbb{F}^p] = p$.

This statement is not in Lean.

*Proof.* (1) This is clear.

(2) The field $\mathbb{F} = k((u))$ is complete, its valuation has rank one and is trivial on $k$, and $\mathbb{F}^p = k((u^p))$, because $k$ is perfect. The monomials $1, u, \dots, u^{p-1}$ are a basis of $\mathbb{F}$ over $\mathbb{F}^p$, so $[\mathbb{F} : \mathbb{F}^p] = p$ and $(u)$ is a $p$-basis. An element $b^p$ of $\mathbb{F}^p$ is a series with exponents in $p\mathbb{Z}$ only. So the coefficient of $u^{2p+1}$ in $s_0 - b^p$ is $1$ for each $b$, and $\nu(s_0 - b^p) \le 2p + 1$, with equality for $b = u$. So $s_0 \notin \mathbb{F}^p$, $d(s_0) = 2p + 1$, and $d(s_0)$ is attained. We have $\nu(r) = 2p + 2 > d(s_0)$.

Let $\sigma$ be an automorphism of the valued field $\mathbb{F}$ over $k$ with $\sigma(s_0) = s_0 + r$, and put $v = \sigma(u)$. Then $\nu(v) = \nu(u) = 1$, and $\sigma(s_0) = v^p + v^{2p+1}$, because $\sigma$ is a ring homomorphism. Put $w = v/u$. It has the value $0$, so $w = \sum_{i \ge 0}a_iu^i$ with $a_i \in k$ and $a_0 \ne 0$. The equation $v^p + v^{2p+1} = u^p + u^{2p+1} + u^{2p+2}$, divided by $u^p$, is
$$w^p + u^{p+1}w^{2p+1} = 1 + u^{p+1} + u^{p+2}.$$
We have $w^p = \sum_ia_i^pu^{ip}$, so $w^p$ has terms only at exponents in $p\mathbb{Z}$. Write $w^{2p+1} = \sum_{j \ge 0}c_ju^j$. Then $c_1 = (2p + 1)a_0^{2p}a_1 = a_0^{2p}a_1$. Compare the coefficients of $u^p$. On the left, $w^p$ gives $a_1^p$, and $u^{p+1}w^{2p+1}$ has no term of exponent less than $p + 1$. On the right the coefficient is $0$. So $a_1 = 0$, and $c_1 = 0$. Now compare the coefficients of $u^{p+2}$. We have $p \ge 3$, so $p + 2$ is not in $p\mathbb{Z}$, and $w^p$ gives nothing. The term $u^{p+1}w^{2p+1}$ gives $c_1$. On the right the coefficient is $1$. So $c_1 = 1$, which is false. So $\sigma$ does not exist.

Theorem 6.15.3 applies to $s_0$ and $r$. Its proof with $b = u$ gives $z_1 = s_0 - u^p = u^{2p+1}$, which is a $p$-basis of $\mathbb{F}$ by Lemma 6.15.2 with $N = 1$, and an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ with $\varphi(u^{2p+1}) = u^{2p+1} + u^{2p+2} = u^{2p+1}(1 + u)$. Then $s_0 + r = \varphi(s_0) + c^p$ with $c = u - \varphi(u)$, by Step 4 of the proof. By the first part, $c \ne 0$.

(3) The proof of Theorem 6.15.3 needs $\nu(r) - \nu(z_1) > Np\eta$, where $z_1 = s - b^p$ with $\nu(z_1) \ge d(s) - \eta$. If $\nu(r) = d(s)$, then $\nu(r) - \nu(z_1) \le \eta < Np\eta$, because $Np \ge 2$. Let $D$ be a derivation of $\mathbb{F}$ with $|D| > 0$. By Proposition 6.15.10, part 1, $\nu(D(s)) \ge d(s) + |D| > d(s) = \nu(r)$, so $D(s) \ne r$. $\square$

### The good elements are a union of sharp balls

From now on $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, and $\mathcal{S}$ is the set of Section 6.11. For $s \in \mathbb{F} \setminus \mathbb{F}^p$ we call the set of the elements $s + r$ with $\nu(r) > d(s)$ the *sharp ball* of $s$.

**Corollary 6.15.5 (the good elements are a union of sharp balls).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $r \in \mathbb{F}$ with $\operatorname{dist}(r, \mathbb{F}^p) > d(s)$, for example with $\nu(r) > d(s)$ or with $r \in \mathbb{F}^p$. Then $s + r \notin \mathbb{F}^p$, $d(s + r) = d(s)$, and $s \in \mathcal{S}$ if and only if $s + r \in \mathcal{S}$.

Status: a claim with a written proof. It depends on Theorem 6.15.3 and on Proposition 6.11.11, parts 1 and 3. These two parts do not use Proposition 6.11.11, part 5. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $\mathbb{F}$ is complete, its valuation $\nu$ has rank one and is trivial on $k$, the field $k$ is algebraically closed and so perfect, and $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$ is finite. So Theorem 6.15.3 applies in $\mathbb{F}$. By (D3), $s + r \notin \mathbb{F}^p$ and $d(s + r) = d(s)$. Take $b_1 \in \mathbb{F}$ with $\nu(r - b_1^p) > d(s)$, and put $r_1 = r - b_1^p$. Theorem 6.15.3 for $s$ and $r_1$ gives an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ and $c \in \mathbb{F}$ with $s + r_1 = \varphi(s) + c^p$. So
$$s + r = \varphi(s) + c^p + b_1^p = \varphi(s) + (c + b_1)^p.$$
The element $\varphi(s)$ is not in $\mathbb{F}^p$, because $\varphi$ maps $\mathbb{F}^p$ onto $\mathbb{F}^p$. By Proposition 6.11.11, part 1, $s \in \mathcal{S}$ if and only if $\varphi(s) \in \mathcal{S}$. By Proposition 6.11.11, part 3, with the elements $1$ and $c + b_1$ in place of $c$ and $b$, $\varphi(s) \in \mathcal{S}$ if and only if $\varphi(s) + (c + b_1)^p \in \mathcal{S}$. $\square$

The proof of Proposition 7.4.28, part 1 (Proposition 6.11.11), uses the last part of the proof of Lemma 7.4.10, part 3 (Step 6 of the proof of Theorem 6.15.3), and the fact that an isomorphism of valued fields over $k$ maps a rational coordinate system to a rational coordinate system. The proof of Proposition 7.4.28, part 3, uses only the map $u \mapsto u^{1/p}$ of an algebraic closure and (P2), which Section 7.4 calls (R1). Neither proof uses a $p$-basis or a constant of Lemma 6.11.4.

The classes. For $s, s' \in \mathbb{F} \setminus \mathbb{F}^p$ write $s \approx s'$ if $\operatorname{dist}(s' - s, \mathbb{F}^p) > d(s)$. This is an equivalence relation on $\mathbb{F} \setminus \mathbb{F}^p$, and $\mathcal{S}$ is a union of classes. We prove this. The relation is reflexive, because $\operatorname{dist}(0, \mathbb{F}^p) = \infty > d(s)$ by (D1). Let $s \approx s'$. By (D3) with $r = s' - s$, $d(s') = d(s)$. By (D2), $\operatorname{dist}(s - s', \mathbb{F}^p) = \operatorname{dist}(s' - s, \mathbb{F}^p) > d(s) = d(s')$, so $s' \approx s$. The relation is symmetric. Let $s \approx s'$ and $s' \approx s''$. Then $d(s') = d(s)$ as above. By (D2),
$$\operatorname{dist}(s'' - s, \mathbb{F}^p) \ge \min\bigl(\operatorname{dist}(s'' - s', \mathbb{F}^p), \operatorname{dist}(s' - s, \mathbb{F}^p)\bigr) > \min(d(s'), d(s)) = d(s).$$
So $s \approx s''$, and the relation is transitive. The class of $s$ is the set of the elements $s + b^p + r$ with $b \in \mathbb{F}$ and $\nu(r) > d(s)$, that is, the union of the sharp balls of the elements $s + b^p$. Indeed, let $s' \approx s$, and take $b$ with $\nu(s' - s - b^p) > d(s)$. Then $s' = s + b^p + r$ with $r = s' - s - b^p$. Conversely, for such an element $s'$ we have $\operatorname{dist}(s' - s, \mathbb{F}^p) \ge \nu(r) > d(s)$, and $s' \notin \mathbb{F}^p$ by (D3). By Corollary 6.15.5 each class lies in $\mathcal{S}$ or does not meet $\mathcal{S}$. The proof that $\approx$ is an equivalence relation and this description of the classes are new in this text and had no check by a second person.

Comparison with Section 6.11. Proposition 6.11.11, part 2, says: each $s'$ with $\nu(s' - s) > C_s$ is $\varphi(s)$ for an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$. This is an orbit statement at the radius $C_s$, and $C_s \ge d(s)$ (Lemma 6.11.12, part 1), with no control of $C_s - d(s)$. Corollary 6.15.5 gives the membership in $\mathcal{S}$ at the radius $d(s)$, which is the least possible radius by Remark 6.15.4, part 1, and even for $\operatorname{dist}(s' - s, \mathbb{F}^p) > d(s)$. The gain is for the membership in $\mathcal{S}$ only. Theorem 6.15.3 gives $s' = \varphi(s) + c^p$ and not $s' = \varphi(s)$, so it gives no orbit statement at the radius $d(s)$. Remark 6.15.4, part 2, shows that under the hypotheses of Theorem 6.15.3 the term $c^p$ cannot be left out in general. Its field $k((u))$ is not of the analytic regime. For a rational complete field of the analytic regime we give no example, and we do not know whether the orbit statement of Proposition 6.11.11, part 2, holds there at the radius $d(s)$.

Density. Section 6.12 states the problem as a question on density, after Lemma 6.12.15: for one $s$ it is enough to find $s' \in \mathcal{S}$ with $\nu(s' - s) > C_s$. By Corollary 6.15.5 it is enough to find $s' \in \mathcal{S}$ with $\operatorname{dist}(s' - s, \mathbb{F}^p) > d(s)$. This condition is weaker: if $\nu(s' - s) > C_s$, then $\operatorname{dist}(s' - s, \mathbb{F}^p) \ge \nu(s' - s) > C_s \ge d(s)$.

**Corollary 6.15.6 (a form of (UP)).** Let $G \subseteq \mathcal{S}$ be a set. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and assume that there are $b, c \in \mathbb{F}$ with $c \ne 0$ and $g \in G$ with
$$\nu\bigl(c^{-p}(s - b^p) - g\bigr) > d(s) - p\nu(c).$$
Then $s \in \mathcal{S}$.

Status: a claim with a written proof. It depends on Corollary 6.15.5 and on Proposition 6.11.11, part 3. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Put $s' = c^{-p}(s - b^p)$. By (D4), $s' \notin \mathbb{F}^p$ and $d(s') = d(s) - p\nu(c)$. We have $s = c^ps' + b^p$, so $s \in \mathcal{S}$ if and only if $s' \in \mathcal{S}$, by Proposition 6.11.11, part 3. The element $g$ lies in $\mathcal{S}$, so $g \notin \mathbb{F}^p$. The hypothesis says $\nu(s' - g) > d(s')$. For each $e \in \mathbb{F}$ we have $\nu(s' - e^p) \le d(s') < \nu(g - s')$, so $\nu(g - e^p) = \nu(s' - e^p)$. So $d(g) = d(s')$. Put $r = s' - g$. Then $\nu(r) > d(g)$, and Corollary 6.15.5 for $g$ and $r$ gives $s' = g + r \in \mathcal{S}$. So $s \in \mathcal{S}$. $\square$

So $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ holds if and only if each class of the relation $\approx$ contains an element of $\mathcal{S}$. By Corollary 6.15.6 it is enough that for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there are $b$ and $c \ne 0$ such that the sharp ball of $c^{-p}(s - b^p)$ contains an element that is known to lie in $\mathcal{S}$.

### Two criteria in a rational complete field

Let $\zeta = (T, X)$ be a positive rational coordinate system of $\mathbb{F}$, and let $q_i \in \mathbb{Q}$ be the numbers with $\nu(T) = \sum_iq_i\nu(X_i)$, as before Proposition 6.12.9. For $u \in k[[T, X]]$ we speak of the coefficients of $u$ as in Section 6.12.

**Corollary 6.15.7 (a coordinate of large value).** Let $u \in k[[T, X]]$ with $u \notin \mathbb{F}^p$.

1. If $d(u) < \nu(T)$, then $u \in \mathcal{S}$.
2. If $d(u) < \nu(X_i)$ for an index $i$ with $q_i \ne 0$, then $u \in \mathcal{S}$.

Status: a claim with a written proof. It depends on Corollary 6.15.5 and on Proposition 6.12.9. Proposition 6.12.9 is a claim with a written proof, and it had one line by line check inside the project by a reader of the project who did not write it, with no false step found. The corollary had one line by line check of the same kind, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $\varepsilon$ be the embedding of Lemma 6.12.3 for $\zeta$, and write $u = \varepsilon(f)$. The map $\varepsilon$ is a homomorphism of $k$-algebras with $\varepsilon(Y_0) = T$ and $\varepsilon(Y_i) = X_i$, so $u + T = \varepsilon(f + Y_0)$ and $u + X_i = \varepsilon(f + Y_i)$.

(1) If the coefficient of $T$ in $u$ is not $0$, then $u \in \mathcal{S}$ by Proposition 6.12.9, part 1. Let this coefficient be $0$. Then $u + T \in k[[T, X]]$ has the coefficient $1$ at $T$, so $u + T \in \mathcal{S}$ by Proposition 6.12.9, part 1. We have $\operatorname{dist}(T, \mathbb{F}^p) \ge \nu(T) > d(u)$. Corollary 6.15.5 for $u$ and $r = T$ gives: $u \in \mathcal{S}$ if and only if $u + T \in \mathcal{S}$. So $u \in \mathcal{S}$.

(2) If the coefficient of $X_i$ in $u$ is not $0$, then $u \in \mathcal{S}$ by Proposition 6.12.9, part 2. Let this coefficient be $0$. Then $u + X_i$ has the coefficient $1$ at $X_i$, so $u + X_i \in \mathcal{S}$ by Proposition 6.12.9, part 2, because $q_i \ne 0$. We have $\operatorname{dist}(X_i, \mathbb{F}^p) \ge \nu(X_i) > d(u)$, and Corollary 6.15.5 for $u$ and $r = X_i$ gives $u \in \mathcal{S}$. $\square$

Proposition 6.12.9 asks for a nonzero coefficient. Corollary 6.15.7 asks instead that the distance of $u$ to $\mathbb{F}^p$ is less than the value of a coordinate.

**Corollary 6.15.8 (near the closure of $k(X)$).** Let $\hat K$ be the closure of $k(X_1, \dots, X_m)$ in $\mathbb{F}$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and assume that there are $b, c \in \mathbb{F}$ with $c \ne 0$ and $v \in \hat K$ with $\nu(s - b^p - c^pv) > d(s)$. Then $s \in \mathcal{S}$.

Status: a claim with a written proof. It depends on Corollary 6.15.6 and on Proposition 6.12.10. The statement of Proposition 6.12.10 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found; the shorter form of its proof in Section 6.12 is new in that text and had no check by a second person. The corollary had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* If $v \in \mathbb{F}^p$, then $b^p + c^pv = (b + cv^{1/p})^p$ lies in $\mathbb{F}^p$, and $\nu(s - (b^p + c^pv)) \le d(s)$, which is false. So $v \in \hat K \setminus \mathbb{F}^p$, and $v \in \mathcal{S}$ by Proposition 6.12.10. We have
$$\nu\bigl(c^{-p}(s - b^p) - v\bigr) = \nu(s - b^p - c^pv) - p\nu(c) > d(s) - p\nu(c).$$
Corollary 6.15.6 with $G = \{v\}$ gives $s \in \mathcal{S}$. $\square$

**Remark 6.15.9 (an element outside $\mathcal{S}$).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ with $s \notin \mathcal{S}$. Let $\zeta = (T, X)$ be a positive rational coordinate system, with $q_i$ and $\hat K$ as above, let $b, c \in \mathbb{F}$ with $c \ne 0$, and put $u = c^{-p}(s - b^p)$.

1. $\operatorname{dist}(u, \hat K) \le d(s) - p\nu(c) = d(u)$.
2. If $u \in k[[T, X]]$, then $\nu(T) \le d(u)$, and $\nu(X_i) \le d(u)$ for each $i$ with $q_i \ne 0$.
3. There are $b_l, c_l \in \mathbb{F}$, $c_l \ne 0$, for $l \ge 1$, such that $\nu(s - b_l^p) = p\nu(c_l)$ and these values increase strictly to $d(s)$. The elements $u_l = c_l^{-p}(s - b_l^p)$ have the value $0$, and $d(u_l) = d(s) - p\nu(c_l)$ goes to $0$. So in each positive rational coordinate system $(T, X)$ with $u_l \in k[[T, X]]$ the coordinate $T$ has a value at most $d(u_l)$.

So an element outside $\mathcal{S}$ puts a strong condition on the coordinate systems whose power series ring contains one of the units $u_l$.

Status: a remark with a written proof of each claim. It has the dependences of Corollaries 6.15.7 and 6.15.8. Part 3 also depends on Lemma 6.11.12, part 4, and so on Proposition 6.11.11, part 5, with its dependence on Proposition 3.50.7 and Lemma 3.50.10, and on Theorem 3.47.2 in case (a) when $\Gamma$ is not finitely generated. The claims on $T$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The claim on the $X_i$ with $q_i \ne 0$ is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* By (D4), $u \notin \mathbb{F}^p$ and $d(u) = d(s) - p\nu(c)$. We have $s = c^pu + b^p$, so $u \notin \mathcal{S}$ by Proposition 6.11.11, part 3.

(1) Assume that $\operatorname{dist}(u, \hat K) > d(u)$. Then there is $v \in \hat K$ with $\nu(u - v) > d(u) = d(s) - p\nu(c)$, that is, $\nu(s - b^p - c^pv) > d(s)$. Corollary 6.15.8 gives $s \in \mathcal{S}$, which is false.

(2) This is Corollary 6.15.7 for $u$, because $u \notin \mathcal{S}$.

(3) By Lemma 6.11.12, part 4, each value $\nu(s - b^p)$ lies in $p\Gamma$, and the supremum $d(s)$ is not attained. So there are $b_l$ with $\nu(s - b_l^p)$ strictly increasing with the limit $d(s)$. Each value $\nu(s - b_l^p)$ is $p\nu(c_l)$ for some $c_l \in \mathbb{F}^\times$. Then $\nu(u_l) = 0$, and $d(u_l) = d(s) - p\nu(c_l)$ by (D4), so $d(u_l)$ goes to $0$. The last claim is part 2 for $b_l$ and $c_l$. $\square$

### Derivations and the distance

For an additive map $D \colon \mathbb{F} \to \mathbb{F}$ put $|D| = \inf_{h \ne 0}(\nu(D(h)) - \nu(h))$, a real number or $\pm\infty$. In this part $\mathbb{F}$ is again a complete field as in Lemma 6.15.2.

**Proposition 6.15.10 (derivations and the distance).** Let $\mathbb{F}$ be a complete field of characteristic $p$ with a valuation $\nu$ of rank one and with $[\mathbb{F} : \mathbb{F}^p] = p^N$, $N \ge 1$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$.

1. For each derivation $D$ of $\mathbb{F}$ we have $\nu(D(s)) \ge d(s) + |D|$.
2. Let $r \in \mathbb{F}$ with $\nu(r) > d(s)$, and let $\kappa$ be a real number with $\kappa < \nu(r) - d(s)$. Then there is a derivation $D$ of $\mathbb{F}$ with $D(s) = r$ and $|D| \ge \kappa$.

So $\{D(s) : D \text{ a derivation of } \mathbb{F} \text{ with } |D| > 0\} = \{r \in \mathbb{F} : \nu(r) > d(s)\}$.

Status: a claim with a written proof. It depends on Lemma 6.15.2 and Lemma 6.11.3. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The construction of $D$ through Lemma 6.11.3 and the case $r = 0$ are new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) For $b \in \mathbb{F}$ we have $D(b^p) = pb^{p-1}D(b) = 0$. So $D(s) = D(s - b^p)$, and $s - b^p \ne 0$. So $\nu(D(s)) \ge \nu(s - b^p) + |D|$ for each $b$. Take the supremum over $b$. If $|D| = -\infty$, there is nothing to prove.

(2) If $r = 0$, take $D = 0$. Then $|D| = \infty \ge \kappa$. Let $r \ne 0$. Choose a real number $\eta > 0$ with $(N(p - 1) + 1)\eta \le \nu(r) - d(s) - \kappa$. Take $b \in \mathbb{F}$ with $\nu(s - b^p) \ge d(s) - \eta$, and let $z$ be the $p$-basis of Lemma 6.15.2, with $z_1 = s - b^p$. Let $\partial^{[e_1]}$ be the Hasse derivative along $z$ that belongs to $z_1$ (Lemma 6.11.3, with $\zeta_{i-1} = z_i$; the field $\mathbb{F}_p$ is perfect, so we can take it in the place of $k$ there). By Lemma 6.11.3, part 4, it is additive and linear over $\mathbb{F}^p$, and the product formula for $\alpha = e_1$ says $\partial^{[e_1]}(gh) = \partial^{[e_1]}(g)h + g\partial^{[e_1]}(h)$. So it is a derivation of $\mathbb{F}$ over $\mathbb{F}^p$. Also $\partial^{[e_1]}(z_1) = 1$ and $\partial^{[e_1]}(z_i) = 0$ for $i \ge 2$, because $T(z_i) = z_i + Z_i$. Put $D = r\partial^{[e_1]}$. It is a derivation, $D(z_1) = r$ and $D(z_i) = 0$ for $i \ge 2$. By the product rule $D(z^\beta) = \beta_1z^{\beta - e_1}r$, where the term is $0$ if $\beta_1 = 0$. Let $g = \sum_\beta a_\beta^pz^\beta \ne 0$. Then $D(g) = \sum_\beta\beta_1a_\beta^pz^{\beta - e_1}r$. The image of $\beta_1$ in $\mathbb{F}$ has the value $0$ or $\infty$, and $\nu(z_1) \le d(s)$. With Lemma 6.15.2,
$$\nu(D(g)) \ge \min_\beta\nu(a_\beta^pz^\beta) - \nu(z_1) + \nu(r) \ge \nu(g) - N(p - 1)\eta - d(s) + \nu(r) \ge \nu(g) + \kappa + \eta.$$
So $|D| \ge \kappa$. Finally $D(s) = D(z_1) + D(b^p) = r$.

The last claim. If $|D| > 0$, then $\nu(D(s)) \ge d(s) + |D| > d(s)$ by part 1. Conversely, let $\nu(r) > d(s)$. If $r = 0$, take $D = 0$. Otherwise part 2 with $\kappa = (\nu(r) - d(s))/2 > 0$ gives $D$ with $D(s) = r$ and $|D| > 0$. $\square$

Proposition 6.15.10 is the infinitesimal form of Theorem 6.15.3: the derivations $D$ with $|D| > 0$ move $s$ exactly into its sharp ball. No proof of this section uses it. Remark 6.15.4, part 3, uses part 1 only to describe the boundary case.

### The boundary case

**Problem 6.15.11 (the boundary case).** Let $k$ and $\mathbb{F}$ be as in Theorem 6.15.3. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ be an element for which $d(s)$ is not attained, and let $r \in \mathbb{F}$ with $\nu(r) = d(s)$. Are $\mathbb{F}(s^{1/p})$ and $\mathbb{F}((s + r)^{1/p})$ isomorphic as valued fields over $k$? If $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, is $s \in \mathcal{S}$ if and only if $s + r \in \mathcal{S}$?

Status: open.

This statement is not in Lean.

In this case $s + r \notin \mathbb{F}^p$ and $d(s + r) = d(s)$. Indeed, $d(s)$ is not attained, so $\nu(s - b^p) < d(s) = \nu(r)$ for each $b \in \mathbb{F}$, and so $\nu(s + r - b^p) = \nu(s - b^p)$, a real number. So the question makes sense. If $d(s)$ is attained, Remark 6.15.4, part 1, gives an element $r$ with $\nu(r) = d(s)$ and $s + r \in \mathbb{F}^p$, so the problem asks only about distances that are not attained. By Lemma 6.11.12, part 4, an element of $\mathbb{F} \setminus \mathbb{F}^p$ outside $\mathcal{S}$ has a distance that is not attained, with the dependence of that lemma on Proposition 6.11.11, part 5. These facts are new in this text and had no check by a second person.

### What this section does not prove

- It does not prove (UP) for any $m \ge 3$. Problems 6.12.17 and 6.13.15 stay open. Theorem 7.14.1 solves Problem 6.11.13 by another route.
- It proves nothing on the boundary case $\nu(r) = d(s)$ when $d(s)$ is not attained (Problem 6.15.11).
- Theorem 6.15.3 and Corollary 6.15.5 do not say which classes of the relation $\approx$ contain an element of $\mathcal{S}$.
- It gives no orbit statement at the radius $d(s)$. The example of Remark 6.15.4, part 2, is not a rational complete field of the analytic regime, and the section does not decide whether the orbit statement of Proposition 6.11.11, part 2, holds at the radius $d(s)$ in such a field.
- It does not prove HR($F$) for any field of the Setting with $d = m + 1$ for which HR($F$) was open. It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Lemmas 6.15.1 and 6.15.2, Theorem 6.15.3, Corollaries 6.15.5 to 6.15.8 and Proposition 6.15.10 are claims with a written proof. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. For Theorem 6.15.3 this holds after two repairs to its proof, and the repaired proof is in the text. No outside expert has read them, and they are not in a journal.
- Remarks 6.15.4 and 6.15.9 are remarks with a written proof of each claim, with the status that their status lines give.
- These parts are new in this text and had no check by a second person: the facts (D1) to (D4) in this form, the proof of the multiplicativity of the Gauss valuation in Lemma 6.15.1, the case $r = 0$ and the list of the properties that the proofs of Section 6.11 use in Theorem 6.15.3, the proof in Remark 6.15.4, part 2, that no automorphism maps $s_0$ to $s_0 + r$, the proof that $\approx$ is an equivalence relation and the description of its classes, the claim on the $X_i$ in Remark 6.15.9, the construction of $D$ and the case $r = 0$ in Proposition 6.15.10, and the facts after Problem 6.15.11.
- Theorem 6.15.3 depends on Lemmas 6.11.3, 6.15.1 and 6.15.2, on the proofs of Lemma 7.4.4, part 2, and Theorem 7.4.5, and on (P1), (P2) and (F1). It does not use Lemma 6.11.4, part 1, or the equivalence of norms. Corollary 6.15.5 also depends on Proposition 6.11.11, parts 1 and 3, which do not use Proposition 6.11.11, part 5.
- Corollary 6.15.7 depends on Proposition 6.12.9, which had one line by line check inside the project with no false step found. Corollary 6.15.8 depends on Proposition 6.12.10, whose statement had the same check, and whose shorter proof in Section 6.12 had no check by a second person.
- Remark 6.15.9, part 3, and the comment after Problem 6.15.11 depend on Lemma 6.11.12, part 4, and so on Proposition 6.11.11, part 5, on Proposition 3.50.7 and Lemma 3.50.10, and on Theorem 3.47.2, in case (a) when the value group is not finitely generated. The project knows no literature support for this case.
- The quoted facts are (F1) and the extension of an embedding of a field over $E$ to an automorphism of an algebraic closure of $E$.
- Problem 6.15.11 is open, and so is Problem 6.11.13.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

Lemma 6.15.2 builds a $p$-basis along a chain of complete fields $\mathbb{F}^p = E_0 \subseteq E_1 \subseteq \dots \subseteq E_N = \mathbb{F}$, in the manner of an almost orthogonal basis of a normed space. Its first element is $s - b^p$, and its constant $N(p - 1)\eta$ is as small as we want. This is the only new input to the proofs of Section 6.11 in Theorem 6.15.3. We know no source for Theorem 6.15.3 and Corollary 6.15.5 in this form. This was not checked against the literature in full, and it does not show that they are new. Proposition 6.15.10 can be read as a statement on a seminorm on the module of differentials of $\mathbb{F}$. The project did not search the literature for Proposition 6.15.10, and it does not claim that it is new.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the completeness of a finite extension of a complete field of rank one and the uniqueness of the extension of its valuation, through (F1).
