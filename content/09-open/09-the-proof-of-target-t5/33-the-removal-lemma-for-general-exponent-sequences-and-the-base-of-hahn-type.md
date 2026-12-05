---
title: "The removal lemma for general exponent sequences and the base of Hahn type"
nodes: []
sources: [Kap42, EP, Kuh-book, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The removal lemma for general exponent sequences and the base of Hahn type

Section 9.31 proves that the base of the Test 2 family is algebraically maximal (Corollary 9.31.7). That base is $h(K_0(Y))$ with $Y = \sum_nu^{-\lambda^n}$, in characteristic $2$ and in rank $2$. Example 9.31.12 shows that the result fails for the sequence $\lambda^{2n}$, and Remark 9.31.13 asks what another exponent sequence needs. This section answers that question for a series $Y = \sum_nc_nu^{-\delta_n}$ with a general sequence $\delta_n$ that decreases to $0$ in a group $\Gamma_0$ of rank $r \ge 2$, general coefficients $c_n$, and a general prime $p$.

The answer has two halves, as in Sections 9.21 to 9.31. The Artin-Schreier half is the removal lemma $\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. We prove it in every degree and for every $p$ under three hypotheses on the sequence (Theorem 9.33.18). The first hypothesis, (H1'), says that no short sum of recurring classes modulo $p\Gamma_0$ is $0$. The second, (H2), says that at least two classes recur. The third, (SEP), is a cluster property of the additive relations among the $\delta_n$. We prove (SEP) for every geometric sequence $\kappa\beta^n$ with $1/\beta$ a Pisot or Salem unit (Lemma 9.33.5). The inseparable half asks that no field $L_\Delta$ has an immediate purely inseparable extension. For $p = 2$ we prove it under (H0) and (H2) alone, in every rank (Theorem 9.33.29). For every $p$ we prove it for elements of $Y$-degree at most $1$ (Theorem 9.33.28), and for roots inside $H_\Delta$ under a transcendence hypothesis (T) (Proposition 9.33.32). So for $p = 2$ the base is algebraically maximal under (H0), (H2) and (SEP), for all coefficients $c_n$ (Theorem 9.33.36). This contains Corollary 9.31.7 and gives new examples, such as $(2 - \sqrt3)^n$ in $\mathbb{Z} + \mathbb{Z}\sqrt3$. The hypothesis (H2) is necessary for every $p$ (Proposition 9.33.30). This is the general form of Example 9.31.12.

The last two parts turn to Target T5. Part F extends the criterion of Proposition 9.20.24 to every base $K_0(\eta)$ and every $p$ (Proposition 9.33.40). It follows that regime (A) is empty over the bases of Theorem 9.33.36, and that it is not empty over the bases with one recurring class, with explicit members (Corollary 9.33.41 and Proposition 9.33.42). Part G proves, for $p = 2$, the analogue of Theorems 9.20.15 and 9.20.17 for every datum built on a series $Y$ of this shape. The new step is a valued automorphism $Y \mapsto Y + 1$ (Lemma 9.33.47). So every datum of Hahn type outside regime (A) lies in cell 3 and has M (Corollary 9.33.53). With Theorem 9.33.36, no datum over a base with (H0), (H2) and (SEP) lies in (O2) (Corollary 9.33.54).

The section does not decide the inseparable half for $p \ge 3$ in general (Remark 9.33.34). It does not decide whether a member of regime (A) over a base with one recurring class gives a field of cell 4. It gives no field of (O2), and Target T5 stays open.

The tools are the reduction loop of Section 9.23 and the deeper level of Section 9.31, base $p$ expansions of exponents, norms of algebraic units, $p$-bases and derivations, Kaplansky's theorems on pseudo Cauchy sequences, and the perturbation method of Section 9.20.

### Setting

Let $p$ be a prime and $k$ an algebraically closed field of characteristic $p$. Let $\Gamma_0$ be a subgroup of $\mathbb{R}$ that is free of rank $r \ge 2$, with a basis $g_1, \dots, g_r$ of positive elements. Put $G = \mathbb{Q}\Gamma_0$, $H = k((u^{\Gamma_0}))$, $\mathbb{M} = k((u^G))$ and $K_0 = k(u^{g_1}, \dots, u^{g_r})$. The field $\mathbb{M}$ is algebraically closed, because it is maximally complete with divisible value group and algebraically closed residue field [Kap42]. The field $H$ is henselian and maximally complete. For a subfield $L$ of $\mathbb{M}$, $h(L)$ is its henselization in $\mathbb{M}$ and $L^{ac}$ is its algebraic closure in $\mathbb{M}$. We write $\varphi(X) = X^p - X$. In characteristic $p$ the map $\varphi$ is additive.

The series. Let $(\delta_n)_{n \ge 1}$ be a sequence in $\Gamma_0$ that decreases strictly to $0$, and let $c_n \in k^\times$. Put
$$Y = \sum_{n \ge 1}c_nu^{-\delta_n}, \qquad Y_{\le M} = \sum_{n \le M}c_nu^{-\delta_n}, \qquad \Psi_M = Y - Y_{\le M} = \sum_{n > M}c_nu^{-\delta_n},$$
$B = K_0(Y)$ and $L = h(B) \subseteq H$. Then $\nu(\Psi_M) = -\delta_{M+1}$. The base of the Test 2 family is the case $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $g_1 = 1$, $g_2 = \sqrt2$, $\delta_n = \lambda^n$ with $\lambda = \sqrt2 - 1$, and $c_n = 1$. Then $Y = u_1^{-1}w$ and $B = k(u_1, u_2, w)$, as in Section 9.31.

Admissible groups. A subgroup $\Delta$ of $G$ is *admissible* if $\Gamma_0 \subseteq \Delta$ and $[\Delta : \Gamma_0]$ is finite and prime to $p$. For $p = 2$ these are the groups of odd index of Sections 9.21 to 9.31. We put $H_\Delta = k((u^\Delta))$, $K_\Delta = k(u^g : g \in \Delta)$, $B_\Delta = K_\Delta(Y)$ and $L_\Delta = h(B_\Delta) \subseteq H_\Delta$. Each field between $K_\Delta$ and $H_\Delta$ has value group $\Delta$ and residue field $k$, so it is immediate over $K_\Delta$.

Classes. For $g \in \Gamma_0$, $[g]$ is its class in $\Gamma_0/p\Gamma_0 \cong \mathbb{F}_p^r$. For $\tau \in \{0, \dots, p - 1\}^r$ put $g_\tau = \sum_j\tau_jg_j$. These are the *box representatives*: every class contains exactly one of them. We write $g_\rho$ for the box representative of a class $\rho$. Let $R$ be the set of classes that contain $\delta_n$ for infinitely many $n$. We call them the *recurring classes*.

Normalization. If we remove finitely many terms from $Y$, then $Y$ changes by an element of $K_0$, and $B$ and $L$ do not change. So we may assume that every $\delta_n$ lies in a class of $R$. We make this assumption from now on. The hypotheses below survive this normalization. (H0), (H1), (H1') and (H2) depend only on $R$, which does not change. (T) does not change, because $Y_\psi$ changes by an element of $K_0$. (SEP) passes to every subsequence $(\delta_{n_j})$ with the same constant $G_0(s, D, \mathcal E)$: a relation among the $\delta_{n_j}$ is a relation among the $\delta_n$, and $n_{j'} - n_j \ge j' - j$ for $j' > j$, so a gap greater than $G_0$ in the new indices is a gap greater than $G_0$ in the old ones. So a sequence that satisfies (H0), (H1'), (H2) and (SEP), for instance $\kappa\beta^n$ as in Lemma 9.33.5, still satisfies them after the normalization.

The class series. For $\rho \in R$ put
$$Y_\rho = \sum_{[\delta_n] = \rho}c_nu^{-\delta_n}, \qquad W_\rho = \sum_{[\delta_n] = \rho}c_n^{1/p}u^{(g_\rho - \delta_n)/p}.$$
Since $\delta_n$ and $g_\rho$ lie in the same class, $(g_\rho - \delta_n)/p \in \Gamma_0$, so $W_\rho \in H$ and $Y_\rho = u^{-g_\rho}W_\rho^p$. The exponents $(g_\rho - \delta_n)/p$ increase strictly to $g_\rho/p$. By the normalization,
$$Y = \sum_{\rho \in R}Y_\rho, \qquad Y^{1/p} = \sum_{\rho \in R}u^{-g_\rho/p}W_\rho \quad \text{in } \mathbb{M}. \tag{33.1}$$

Words. A valued field $F$ is *algebraically maximal* if it has no proper immediate algebraic extension. An *Artin-Schreier extension* of $F$ is an extension $F(y)/F$ with $\varphi(y) \in F$ and $y \notin F$. For a field $F$, $\mathcal O_F$ is its valuation ring. For $y \in \mathbb{M}$ and a subfield $F$, $\operatorname{dist}(y, F)$ is the supremum of $\nu(y - F)$. For $c \in H_\Delta$, $c_-$ is the sum of the terms of $c$ with negative exponents, and $\mathcal F_\Delta$ is the set of finite sums of terms $au^g$ with $a \in k$, $g \in \Delta$ and $g < 0$. For $c \in K_\Delta[X]$, $c^{[j]}$ is the $j$-th Hasse derivative over $K_\Delta$, defined by $c(X + Z) = \sum_jc^{[j]}(X)Z^j$.

### The hypotheses

We use these conditions on the sequence $(\delta_n)$ and on the coefficients.

- (H0) $0 \notin R$. After the normalization this says that no $\delta_n$ lies in $p\Gamma_0$.
- (H1) There is a homomorphism $\chi : \Gamma_0 \to \mathbb{F}_p$ with $\chi(\rho) = 1$ for every $\rho \in R$.
- (H1') For $1 \le N \le p - 1$, no sum of $N$ elements of $R$, with repetition allowed, is $0$ in $\Gamma_0/p\Gamma_0$.
- (H2) $|R| \ge 2$.
- (SEP) For all integers $s, D \ge 1$ and every finite set $\mathcal E$ of real numbers there is a number $G_0 = G_0(s, D, \mathcal E)$ with this property. Let $1 \le x_1 \le x_2 \le \cdots \le x_s$ be integers, let $c_1, \dots, c_s$ be integers with $|c_t| \le D$, let $\omega \in \mathcal E$, and assume $\sum_tc_t\delta_{x_t} = \omega$. Then for every $q < s$ with $x_{q+1} - x_q > G_0$ we have $\sum_{t \le q}c_t\delta_{x_t} = \omega$ and $\sum_{t > q}c_t\delta_{x_t} = 0$.
- (T) There is $\psi \in \operatorname{Hom}(\Gamma_0, \mathbb{F}_p)$ such that $Y_\psi = \sum_n\psi(\delta_n)c_nu^{-\delta_n}$ is transcendental over $B$. Here $\psi(\delta_n)$ is read in the prime field $\mathbb{F}_p \subseteq k$.
- (AI) The series $Y_\rho$, $\rho \in R$, are algebraically independent over $K_0$.

These conditions are related. (H1) implies (H1'): $\chi$ of a sum of $N$ elements of $R$ is $N$, which is not $0$ in $\mathbb{F}_p$ for $1 \le N \le p - 1$. (H1') with $N = 1$ is (H0). For $p = 2$, (H1') is the same as (H0). (AI) and (H2) imply (T) (Lemma 9.33.7). The condition (SEP) concerns the additive relations of the sequence, and it allows repeated indices. The conditions (H0), (H1), (H1') and (H2) see only the classes.

The sequence $\delta_n = \lambda^{2n} = (3 - 2\sqrt2)^n$ with $p = 2$ shows the role of (H2). All its terms lie in the class $[1]$ modulo $2\Gamma_0$ (Exercise 7 of Section 9.31), so $R = \{[1]\}$. It satisfies (H0), (H1) with $\chi$ the first coordinate, (H1'), and (SEP) by Lemma 9.33.5, since $3 + 2\sqrt2$ is a Pisot unit. It fails (H2), and Example 9.31.12 shows that its base is not algebraically maximal.

We use these results of other sections by number.

- Lemma 3.45.6, Lemma 3.57.1, Lemmas 3.58.3, 3.58.4 and 3.58.5, Proposition 3.58.12 and Corollary 3.59.11.
- Theorem 4.2.9 (Krasner's lemma).
- Lemma 9.2.2, Lemma 9.6.1, Lemma 9.9.1 and Definition 9.10.15.
- Definition 9.20.1, Lemmas 9.20.2, 9.20.3, 9.20.4 and 9.20.14, Proposition 9.20.12, Corollary 9.20.13, Theorems 9.20.15 and 9.20.17, Corollary 9.20.18, Propositions 9.20.23 and 9.20.24, and Remark 9.20.26.
- Lemmas 9.21.1, 9.21.3, 9.21.5, 9.21.6 and 9.21.8, Theorem 9.21.9, Propositions 9.21.11 to 9.21.14 and Theorem 9.21.16.
- Proposition 9.22.7, Lemmas 9.22.8, 9.22.10 and 9.22.11, Definition 9.22.12, Lemmas 9.22.13 and 9.22.14.
- Lemmas 9.23.15 to 9.23.18, Proposition 9.23.20, Lemma 9.23.22 and Corollary 9.23.23.
- Lemma 9.31.1, Theorem 9.31.2, Corollary 9.31.3, Lemma 9.31.5, Theorem 9.31.6, Corollaries 9.31.7 and 9.31.8, Example 9.31.12 and Remark 9.31.13.

### Part A. The arithmetic of the sequence

The proofs of Sections 9.21 to 9.31 use the special sequence $\lambda^n$ at a few places: a parity of $\lambda^n$ modulo $2\Gamma_0$, a $2$-adic lemma, and a norm estimate in $\mathbb{Z}[\sqrt2]$. This part replaces each of them by a statement about a general sequence. The admissible groups come first.

**Lemma 9.33.1 (admissible groups).** Let $\Delta$ be admissible, and put $m = [\Delta : \Gamma_0]$.

1. $\Delta$ is free of rank $r$, $\Delta \cap \frac1p\Gamma_0 = \Gamma_0$, and $p\Delta \cap \Gamma_0 = p\Gamma_0$.
2. The $p^r$ numbers $g_\sigma/p$, $\sigma \in \{0, \dots, p - 1\}^r$, lie in $p^r$ different cosets of $\Delta$ in $\mathbb{R}$.
3. A nonzero element of $\Delta$ lies in $p^j\Delta$ for only finitely many $j$.
4. Assume (H0). Then no $\delta_n$ lies in $p\Delta$, and $p^j\delta_n = \delta_{n'}$ with $j \ge 0$ forces $j = 0$ and $n' = n$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. Parts 1 to 3 are Lemma 9.21.5 with $2$ replaced by $p$.

This statement is not in Lean.

*Proof.* (1) We have $m\Delta \subseteq \Gamma_0$, so $\Gamma_0 \subseteq \Delta \subseteq \frac1m\Gamma_0$, and $\Delta$ is free of rank $r$. Let $x \in \Delta$ with $px \in \Gamma_0$. Also $mx \in \Gamma_0$. Choose integers $a, b$ with $ap + bm = 1$. Then $x = a(px) + b(mx) \in \Gamma_0$. This gives the first equality. For the second, let $g = px$ with $x \in \Delta$ and $g \in \Gamma_0$. Then $x \in \Gamma_0$ by the first equality, so $g \in p\Gamma_0$.

(2) Let $\sigma \ne \sigma'$. Then $g_\sigma - g_{\sigma'} \notin p\Gamma_0$, because the box representatives lie in different classes. So $(g_\sigma - g_{\sigma'})/p$ lies in $\frac1p\Gamma_0$ and not in $\Gamma_0$. By part 1 it does not lie in $\Delta$.

(3) $\Delta$ is free of finite rank. In coordinates, a vector that is divisible by $p^j$ for infinitely many $j$ is $0$.

(4) By the normalization and (H0), $\delta_n \notin p\Gamma_0 = p\Delta \cap \Gamma_0$. If $p^j\delta_n = \delta_{n'}$ with $j \ge 1$, then $\delta_{n'} \in p\Gamma_0$, which is excluded. So $j = 0$, and $n' = n$ because the sequence is strictly decreasing. $\square$

The next lemma is the finiteness lemma of Section 9.23 for a general sequence. For $m' \ge 1$ let $\Sigma_{m'}$ be the set of sums $\delta_{n_1} + \cdots + \delta_{n_{m'}}$, with repetition allowed, and let $\Sigma_{m'}^{\le M}$ be the subset of sums with all $n_l \le M$.

**Lemma 9.33.2 (finiteness).**

1. Every nonempty subset of $\Sigma_{m'}$ has a largest element. In particular $\Sigma_{m'}$ contains no strictly increasing sequence.
2. For fixed $v \in \mathbb{R}$ and $m' \ge 1$, only finitely many $M$ have $v + \delta_M \in \Sigma_{m'}^{\le M-1}$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. It is Lemma 9.23.15, parts 1 and 2, with $\lambda^n$ replaced by $\delta_n$. Lemma 9.23.15, part 3, is replaced by Lemma 9.33.1, part 4, and Lemma 9.33.3.

This statement is not in Lean.

*Proof.* (1) Let $(s_j)$ be a strictly increasing sequence in $\Sigma_{m'}$, with $s_j = \delta_{n_1(j)} + \cdots + \delta_{n_{m'}(j)}$. Pass to a subsequence along which each $n_l(j)$ is constant or tends to infinity. If all are constant, the sequence is constant, which is false. Otherwise $s_j$ tends to the sum $C$ of the constant terms, and $s_j > C$ for every $j$. A strictly increasing sequence with $s_j > C$ cannot tend to $C$. This is a contradiction. Now let $S \subseteq \Sigma_{m'}$ be nonempty. It is bounded by $m'\delta_1$. If its supremum were not attained, $S$ would contain a strictly increasing sequence.

(2) Assume that $v + \delta_{M_j} \in \Sigma_{m'}^{\le M_j - 1}$ for infinitely many $M_j$. Write $v + \delta_{M_j} = \sum_l\delta_{n_l(j)}$ with $n_l(j) \le M_j - 1$, and pass to a subsequence as in part 1. Let $C$ be the sum of the constant terms. Letting $j \to \infty$ gives $v = C$. If no $n_l(j)$ tends to infinity, then $v + \delta_{M_j} = C = v$, which is false. So some $n_l(j)$ tends to infinity, and $\delta_{n_l(j)} \ge \delta_{M_j - 1} > \delta_{M_j}$. Then $v + \delta_{M_j} \ge C + \delta_{M_j - 1} > v + \delta_{M_j}$, a contradiction. $\square$

The weight lemma replaces the $2$-adic Lemma 9.22.11. It says that a relation between multiples of the $\delta_n$ by powers of $p$ cannot be lighter than its left side.

**Lemma 9.33.3 (the weight lemma).** Assume (H1'). Let $a \ge 0$ and $n \ge 1$, and let $(b_t, m_t)$, $t = 1, \dots, T$ with $T \ge 1$, be pairs of integers with $b_t \ge 0$ and $m_t \ge 1$. Assume that each level $b$ occurs for at most $p - 1$ indices $t$. If
$$p^a\delta_n = \sum_{t=1}^Tp^{b_t}\delta_{m_t},$$
then $\min_tb_t \ge a$ and $\sum_tp^{b_t} \ge p^a$, with equality if and only if $T = 1$, $b_1 = a$ and $m_1 = n$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ and $\delta_n = \lambda^n$ it is Lemma 9.22.11.

This statement is not in Lean.

*Proof.* Let $b_0 = \min_tb_t$, and let $N_0$ be the number of $t$ with $b_t = b_0$. So $1 \le N_0 \le p - 1$. Assume $b_0 < a$. Divide the relation by $p^{b_0}$, which is allowed since $\Gamma_0$ is torsion free:
$$\sum_{b_t = b_0}\delta_{m_t} = p^{a - b_0}\delta_n - \sum_{b_t > b_0}p^{b_t - b_0}\delta_{m_t} \in p\Gamma_0.$$
By the normalization each $\delta_{m_t}$ lies in a class of $R$. So a sum of $N_0$ elements of $R$ is $0$, against (H1'). Assume $b_0 > a$. Then $\delta_n = p^{b_0 - a}\sum_tp^{b_t - b_0}\delta_{m_t}$ lies in $p\Gamma_0$, against (H0), which is (H1') with $N = 1$. So $b_0 = a$. Then every $b_t \ge a$, and $\sum_tp^{b_t} \ge Tp^a \ge p^a$, with equality if and only if $T = 1$ and $b_1 = a$. In that case $\delta_{m_1} = \delta_n$ and $m_1 = n$. $\square$

**Example 9.33.4 (the weight lemma fails without (H1')).** Let $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\delta_n = \lambda^n$. Then
$$3\lambda = \lambda + \lambda^5 + 3\lambda^2 + 3\lambda^5 + 9\lambda^4.$$
Here $a = 1$, and the least level on the right is $0 < a$. So the conclusion of Lemma 9.33.3 fails. The classes of $\lambda$ and $\lambda^5$ modulo $3\Gamma_0$ are $(2, 1)$ and $(1, 2)$ in the basis $1, \sqrt2$. Their sum is $0$, so (H1') fails.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. A computer search in the notes finds $43$ such violations for this sequence with levels at most $2$ and indices at most $12$; one of the referee reports confirms the count.

This statement is not in Lean.

*Proof.* With $\lambda^2 = 1 - 2\lambda$ one finds $\lambda^4 = 17 - 12\sqrt2$ and $\lambda^5 = 29\sqrt2 - 41$, and both sides equal $3\sqrt2 - 3$ (Exercise 3). Since $\lambda = -1 + \sqrt2$ and $\lambda^5 = -41 + 29\sqrt2$, the classes modulo $3$ are $(2, 1)$ and $(1, 2)$. $\square$

The next lemma proves (SEP) for geometric sequences. For $\beta = \lambda$ it is Lemma 9.22.10, without the factor $d^2$: that factor bounds a denominator that cannot occur, because a relation forces its right side into $\kappa\mathbb{Z}[\beta]$.

**Lemma 9.33.5 ((SEP) for Pisot and Salem units).** Let $\beta$ be a real algebraic unit of degree $e$ with $0 < \beta < 1$ whose other conjugates all have absolute value at least $1$, and put $F = \mathbb{Q}(\beta)$. Let $\kappa > 0$ be real. Then $\delta_n = \kappa\beta^n$ satisfies (SEP) with
$$G_0 = \frac{\log\big(sD(sD + C_{\mathcal E})^{e-1}\big)}{\log(1/\beta)}, \qquad C_{\mathcal E} = \max\{|\sigma(\epsilon)| : \sigma \ne \mathrm{id}, \ \epsilon \in \mathbb{Z}[\beta], \ \kappa\epsilon \in \mathcal E\},$$
where $\sigma$ runs over the embeddings $F \to \mathbb{C}$ other than the identity, and $C_{\mathcal E} = 0$ if the set is empty. Cut the sorted indices of a relation at every gap greater than $G_0$. Then the lowest block has the sum $\omega$, every other block has the sum $0$, and every block has span at most $(s - 1)G_0$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $e = 2$, $\kappa = 1$ and $\beta = \lambda$ it is Lemma 9.22.10, there with an extra factor $d^2$ that is not needed.

This statement is not in Lean.

*Proof.* Let $\sum_tc_t\kappa\beta^{x_t} = \omega$ with the data of (SEP). Then $\epsilon = \omega/\kappa = \sum_tc_t\beta^{x_t}$ lies in $\mathbb{Z}[\beta]$, because the $x_t$ are nonnegative. So relations exist only for $\omega \in \kappa\mathbb{Z}[\beta]$, and $C_{\mathcal E}$ bounds $|\sigma(\epsilon)|$ for them. Fix $q$ with $x_{q+1} - x_q > G_0$, and put
$$P = \sum_{t \le q}c_t\beta^{x_t} - \epsilon, \qquad Q = \sum_{t > q}c_t\beta^{x_t}.$$
Then $P = -Q$, and $P$ is an algebraic integer of $F$. Assume $P \ne 0$. Then $|N_{F/\mathbb{Q}}(P)| \ge 1$. For $\sigma \ne \mathrm{id}$ we have $|\sigma(\beta)| \ge 1$ and $x_t \le x_q$ for $t \le q$, so
$$|\sigma(P)| \le sD|\sigma(\beta)|^{x_q} + C_{\mathcal E} \le (sD + C_{\mathcal E})|\sigma(\beta)|^{x_q}.$$
Also $|P| = |Q| \le sD\beta^{x_{q+1}}$. Since $\beta$ is a unit, $\prod_{\sigma \ne \mathrm{id}}|\sigma(\beta)| = 1/\beta$. Multiplying,
$$1 \le |N_{F/\mathbb{Q}}(P)| \le sD\beta^{x_{q+1}}(sD + C_{\mathcal E})^{e-1}\beta^{-x_q}.$$
This says $x_{q+1} - x_q \le G_0$, against the choice of $q$. So $P = 0 = Q$. For the blocks, apply this at the cuts one after the other, from the top. Each step removes the top block, which has the sum $0$, and leaves a relation with the same $\omega$ and fewer terms. Within a block every gap is at most $G_0$, and there are at most $s - 1$ gaps. $\square$

The hypothesis forces $F = \mathbb{Q}(\beta)$: an embedding $\sigma \ne \mathrm{id}$ that fixes $\beta$ would have $|\sigma(\beta)| = \beta < 1$. The units $\sqrt2 - 1$, $3 - 2\sqrt2$, $2 - \sqrt3$, $7 - 4\sqrt3$ and $577 - 408\sqrt2$ all have a conjugate greater than $1$. So (SEP) holds for $\kappa\beta^n$ in each case.

**Lemma 9.33.6 (the pseudo Cauchy sequence of $Y$).** Let $\Delta$ be admissible.

1. $(Y_{\le M})$ is a pCs in $K_\Delta$ with the limit $Y$ and $\nu(Y - Y_{\le M}) = -\delta_{M+1}$. It has no limit in $h(K_\Delta)$, and it is of transcendental type over $K_\Delta$ and over $h(K_\Delta)$. So $Y$ is transcendental over $K_\Delta$, $B$ is purely transcendental of degree $r + 1$ over $k$, and $\{u^{g_1}, \dots, u^{g_r}, Y\}$ is a $p$-basis of $B$ and of every separable algebraic extension of $B$, in particular of $L_\Delta$.
2. Let $P \in K_\Delta[X]$ be nonzero, and put $b_0 = \nu(P(Y))$. Then $\nu(P(Y_{\le M}) - P(Y)) > b_0$ for all large $M$.
3. $K_\Delta[Y]$ is dense in $B_\Delta$: for every $c \in B_\Delta$ and every real $R_0$ there is $P \in K_\Delta[Y]$ with $\nu(c - P) > R_0$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. Parts 1 and 2 are the proof of Lemma 9.23.18 with $\lambda^{M+1}$ replaced by $\delta_{M+1}$ and rank $2$ by rank $r$. Part 3 has a different proof from that of Lemma 9.31.5.

Lean: part 3 is `Singularity.T5RegimeANonempty.exists_polyRing_approx` (tamnd/singularity-lean#1046), for every subgroup of $\mathbb{R}$ in place of $\Delta$ that contains the support of $Y$. In Lean the exponents are real numbers, and the fields are subfields of `HahnSeries ℝ k`. Parts 1 and 2 are not in Lean.

*Proof.* (1) The values $-\delta_{M+1}$ increase strictly to $0$, so $(Y_{\le M})$ is a pCs with the limit $Y$. Let $b \in h(K_\Delta)$ be a limit. Then $\nu(Y - b) \ge 0$, so $b_- = Y$, and $b$ has infinitely many support points in $(-\delta_1, 0)$, because the $c_n$ are nonzero. This contradicts Lemma 9.23.16, part 2. Its proof works for every admissible $\Delta$, because $\Delta$ has a basis of positive elements: take any basis and change the signs of the negative members. The valuation of $K_\Delta$ is Abhyankar: its rational rank $r$ is the transcendence degree of $K_\Delta$ over $k$. So $h(K_\Delta)$ is defectless [Kuh10, Theorem 1.1], hence algebraically maximal. A pCs of algebraic type over $h(K_\Delta)$ without a limit there would give a proper immediate algebraic extension [Kap42, Theorem 3]. So the pCs is of transcendental type over $h(K_\Delta)$, and over $K_\Delta$. Its limit $Y$ is transcendental over $h(K_\Delta)$ (Lemma 3.58.3, part 3). The extensions $K_\Delta/K_0$ and $L_\Delta/B$ are separable algebraic: $K_\Delta$ is generated by roots of polynomials $X^m - u^{mg}$ with $m$ prime to $p$, and henselizations are separable. So the $p$-basis $\{u^{g_j}, Y\}$ of the rational function field $B$ is a $p$-basis of $L_\Delta$ [EP].

(2) Taylor's formula gives $P(Y_{\le M}) - P(Y) = \sum_{j \ge 1}P^{[j]}(Y)(-\Psi_M)^j$, and the $j$-th term has the value $b_j - j\delta_{M+1}$ with $b_j = \nu(P^{[j]}(Y))$. By Kaplansky's lemma [Kap42] there is an index $h \ge 1$ such that for large $M$ the value $b_h - h\delta_{M+1}$ is smaller than all the others. Then $\nu(P(Y_{\le M}) - P(Y)) = b_h - h\delta_{M+1}$, which increases strictly with $M$. By part 1, $\nu(P(Y_{\le M}))$ is eventually constant, equal to $b_0$. If $b_h - h\delta_{M+1} < b_0$ for infinitely many $M$, then $\nu(P(Y_{\le M})) = b_h - h\delta_{M+1}$ would not be eventually constant. Since the values increase strictly, they are greater than $b_0$ for all large $M$.

(3) Let $c = A/Q$ with $A, Q \in K_\Delta[Y]$ and $Q \ne 0$. By part 2 choose $M$ with $\nu(Q(Y_{\le M}) - Q(Y)) > \nu(Q(Y))$. Then $q = Q(Y_{\le M}) \in K_\Delta^\times$ and $\nu(q) = \nu(Q(Y))$. Put $\varrho = 1 - Q(Y)/q \in K_\Delta[Y]$. Then $\nu(\varrho) > 0$ and
$$\frac1{Q(Y)} = q^{-1}\sum_{t \ge 0}\varrho^t.$$
The truncation at $t < N$ is a polynomial in $Y$ with an error of value $N\nu(\varrho) - \nu(q)$, which tends to infinity. Multiply by $A$. $\square$

**Lemma 9.33.7 ((AI) gives (T)).** Assume (H2) and (AI). Then (T) holds.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them.

This statement is not in Lean.

*Proof.* Take $\rho_1 \ne \rho_2$ in $R$, and $\psi \in \operatorname{Hom}(\Gamma_0, \mathbb{F}_p) = \operatorname{Hom}(\mathbb{F}_p^r, \mathbb{F}_p)$ with $\psi(\rho_1) \ne \psi(\rho_2)$. A linear form separates two distinct vectors, so such $\psi$ exists. By the normalization $Y = \sum_\rho Y_\rho$ and $Y_\psi = \sum_\rho\psi(\rho)Y_\rho$. The coefficient vectors $(1)_\rho$ and $(\psi(\rho))_\rho$ are not proportional. So $Y$ and $Y_\psi$ are two linearly independent linear forms in the algebraically independent elements $Y_\rho$. Complete them to a basis of the span. This is an invertible linear change of variables, so $Y$ and $Y_\psi$ are algebraically independent over $K_0$, and $Y_\psi$ is transcendental over $K_0(Y) = B$. $\square$

For $\delta_n = \lambda^n$, (AI) is Theorem 9.22.3. For other sequences (AI) and (T) are open. They are transcendence statements of the same kind as Theorem 9.22.3.

### Part B. The removal lemma in every degree and for every $p$

This part proves the Artin-Schreier half. The plan is that of Sections 9.22, 9.23 and 9.31: a test for membership in $\varphi(H_\Delta)$, expansions in powers of the tails $\Psi_M$, a reduction loop with three end cases, a generic point lemma for one end case, and a deeper level for the other. Each binary digit of those sections becomes a base $p$ digit. Throughout this part $\Delta$ is admissible.

The test. For $c \in H_\Delta$ and $h \in \Delta$, let $c_h$ be the coefficient of $c$ at $h$. For $g \in \Delta$ with $g < 0$ and $g \notin p\Delta$ put
$$S_g(c) = \sum_{j \ge 0}(c_{p^jg})^{1/p^j}.$$
The sum is finite, because $p^jg$ tends to $-\infty$ and the support of $c$ is well ordered.

**Lemma 9.33.8 (the test and finite negative parts).**

1. Let $c \in H_\Delta$. Then $c \in \varphi(H_\Delta)$ if and only if $S_g(c) = 0$ for every $g \in \Delta$ with $g < 0$ and $g \notin p\Delta$.
2. Each $S_g$ is additive and vanishes on $\varphi(H_\Delta)$. Also $\mathcal F_\Delta \cap \bigcap_g\ker S_g = \varphi(\mathcal F_\Delta)$.
3. $\varphi(\mathcal O_{L_\Delta}) = \mathcal O_{L_\Delta}$, and $\varphi(L_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.
4. If $c \in B_\Delta$, $c_- \in \mathcal F_\Delta$ and $c \in \varphi(H_\Delta)$, then $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ these are Lemma 9.23.17, parts 1 and 2, Lemma 9.22.8 and Proposition 9.22.7, parts 3 and 4.

This statement is not in Lean.

*Proof.* (1) Write $c = c_- + c_0 + c_+$, with $c_0$ the constant term and $c_+$ the part with positive exponents. Put
$$y_- = \sum_{j \ge 1}c_-^{1/p^j}, \qquad y_+ = -\sum_{j \ge 0}c_+^{p^j},$$
and let $y_0 \in k$ be a root of $X^p - X = c_0$. These sums are Hahn series in $\mathbb{M}$. The proof of Lemma 9.21.1 shows this for $p = 2$, and it uses only that $c_-^{1/p^j}$ has the support $\operatorname{supp}(c_-)/p^j$ and $c_+^{p^j}$ the support $p^j\operatorname{supp}(c_+)$. Then $\varphi(y_-) = \sum_{j \ge 0}c_-^{1/p^j} - \sum_{j \ge 1}c_-^{1/p^j} = c_-$ and, in the same way, $\varphi(y_+) = c_+$. So $y = y_- + y_0 + y_+$ is a root of $\varphi(X) = c$, and the roots are $y + i$ with $i \in \mathbb{F}_p$. Since $y_0 + y_+ \in H_\Delta$, $c \in \varphi(H_\Delta)$ if and only if $\operatorname{supp}(y_-) \subseteq \Delta$. A point $x$ of $\operatorname{supp}(y_-)$ outside $\Delta$ has the form $g_0/p^a$ with $a \ge 1$, $g_0 \in \Delta$ and $g_0 \notin p\Delta$: take $a$ least with $p^ax \in \Delta$ and put $g_0 = p^ax$. The coefficient of $y_-$ at $g_0/p^a$ is
$$\sum_{j \ge a}(c_{p^{j-a}g_0})^{1/p^j} = S_{g_0}(c)^{1/p^a}.$$
Also $g_0 < 0$, since $y_-$ has only negative exponents. So $\operatorname{supp}(y_-) \subseteq \Delta$ if and only if every $S_{g_0}(c)$ is $0$.

(2) Additivity is clear. Let $x \in H_\Delta$ and $g \notin p\Delta$. The coefficient of $x^p$ at $g$ is $0$, and at $p^jg$ with $j \ge 1$ it is $(x_{p^{j-1}g})^p$. So $S_g(x^p) = S_g(x)$ and $S_g(\varphi(x)) = 0$. For $a \in k$ and $g < 0$ in $\Delta$ we have $\varphi(a^{1/p}u^g) = au^{pg} - a^{1/p}u^g$. So $au^{pg} \equiv a^{1/p}u^g$ modulo $\varphi(\mathcal F_\Delta)$. Every $g < 0$ in $\Delta$ is $p^jg_0$ with $g_0 \notin p\Delta$ (Lemma 9.33.1, part 3). By induction on $j$, every $f \in \mathcal F_\Delta$ is congruent to $\sum_{g_0}S_{g_0}(f)u^{g_0}$ modulo $\varphi(\mathcal F_\Delta)$. If all $S_{g_0}(f)$ vanish, this is $0$.

(3) Let $o \in \mathcal O_{L_\Delta}$. The residue polynomial $X^p - X - \bar o$ has $p$ simple roots in $k$, so Hensel's lemma gives a root in $\mathcal O_{L_\Delta}$. So $\varphi(B_\Delta) + \mathcal O_{B_\Delta} \subseteq \varphi(L_\Delta) \cap B_\Delta$. Conversely, let $x \in L_\Delta$ with $\varphi(x) \in B_\Delta$. The field $L_\Delta$ lies in the closure of $B_\Delta$ (Lemma 3.57.1), so there is $b \in B_\Delta$ with $\nu(x - b) > 0$. Then $\varphi(x) - \varphi(b) = \varphi(x - b)$ lies in $B_\Delta$ and has a positive value.

(4) For $g < 0$ we have $S_g(c) = S_g(c_-)$. By parts 1 and 2, $c_- = \varphi(f)$ with $f \in \mathcal F_\Delta \subseteq K_\Delta$. Then $c - \varphi(f) = c - c_-$ has a value at least $0$. $\square$

Expansions. Let $c \in H_\Delta$. An *expansion* of $c$ at the level $M$ is a triple $(M, (c_k)_{k \ge 0}, \mu)$ with the three properties of Definition 9.22.12, where $\lambda^{M+1}$ is replaced by $\delta_{M+1}$ and $\Gamma$ by $\Delta$. So $c = \sum_kc_k\Psi_M^k$ with $c_k \in H_\Delta$, and $\mu > \delta_{M+1}$. The pairs $(k, h)$, the function $\Phi(k, h) = h - \mu k$, its minimum $\Phi_{\min}$ and the minimizers are as there. A pair $(k, h)$ has *even type* if $p$ divides $k$ and $h \in p\Delta$, and *odd type* otherwise. For $c \in K_\Delta[Y]$ of degree $d$ the *first expansion* at the level $M$ has $c_k = c^{[k]}(Y_{\le M})$. It comes from Taylor's formula at $Y = Y_{\le M} + \Psi_M$.

Tuples. Write $k = \sum_bk_bp^b$ in base $p$, with $0 \le k_b \le p - 1$. In characteristic $p$ we have $\Psi_M^{p^b} = \sum_{m > M}c_m^{p^b}u^{-p^b\delta_m}$. So
$$\Psi_M^k = \prod_b\big(\Psi_M^{p^b}\big)^{k_b} = \sum\prod_{b, t}c_{m_{b,t}}^{p^b}\cdot u^{-\sum_bp^b\sum_t\delta_{m_{b,t}}},$$
where the sum runs over the ordered tuples $(m_{b,t})$, $1 \le t \le k_b$, with all $m_{b,t} > M$. We call $b$ the *level* of the coordinate $(b, t)$ and $p^b$ its *weight*. The weights of a tuple add up to $k$. The exponent $s = \sum_bp^b\sum_t\delta_{m_{b,t}}$ of a tuple satisfies $0 < s \le k\delta_{M+1}$.

**Lemma 9.33.9 (supports of expansions).**

1. Let $k \ge 1$ and $h > (k - 1)\delta_{M+1}$, with $h > 0$ if $k = 1$. Then $(u^h\Psi_M^k)_-$ has a finite support. Every real $x$ is the exponent of only finitely many tuples of $\Psi_M^k$.
2. Let $(M, (c_k), \mu)$ satisfy properties 1 and 2 of Definition 9.22.12. The family of the terms $a\prod c_{m_{b,t}}^{p^b}u^{h - s}$, with $au^h$ a term of $c_k$ and $(m_{b,t})$ a tuple of $\Psi_M^k$ with exponent $s$, is summable in $H_\Delta$. A term from the pair $(k, h)$ has an exponent at least $\Phi(k, h) + (\mu - \delta_{M+1})k$. So a pair contributes to a negative exponent only if $\Phi(k, h) < 0$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. It is Lemma 9.22.13 and Lemma 9.23.17, part 3, with base $p$ levels in place of binary digits.

This statement is not in Lean.

*Proof.* The proofs of Lemma 9.22.13 and Lemma 9.23.17, part 3, work word for word. Their only use of the binary digits is this. Take infinitely many tuples and pass to a subsequence along which each coordinate is constant or tends to infinity. If some coordinate tends to infinity, the constant coordinates have a total weight at most $k - 1$. This holds for base $p$ levels in the same way, since the weights of all coordinates add up to $k$. The bound in part 2 follows from $s \le k\delta_{M+1}$. $\square$

**Lemma 9.33.10 (the test at $-\delta_n$).** Assume (H0). Let $f \in \mathcal F_\Delta$ and $\alpha \in k^\times$. Then $S_{-\delta_n}(\alpha\Psi_M + f) = \alpha c_n$ for all large $n$. So no $c \in H_\Delta$ with $c_- = \alpha\Psi_M + f$ lies in $\varphi(H_\Delta)$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. It replaces Lemma 9.23.17, part 4, whose proof uses a parity property of $\lambda^n$.

This statement is not in Lean.

*Proof.* By Lemma 9.33.1, part 4, $-\delta_n \notin p\Delta$, so $S_{-\delta_n}$ is defined. The exponents of $\Psi_M$ are $-\delta_m$ with $m > M$. By Lemma 9.33.1, part 4, $p^j\delta_n = \delta_m$ forces $j = 0$ and $m = n$. A point $x$ of the finite set $\operatorname{supp}(f)$ has the form $-p^j\delta_n$ for only finitely many pairs $(j, n)$: $j$ is bounded since $x \ne 0$ lies in $p^j\Delta$ for only finitely many $j$ (Lemma 9.33.1, part 3), and $n$ is determined by $j$. So for all $n > M$ outside a finite set, the coefficient at $-\delta_n$ is $\alpha c_n$, and the coefficient at $-p^j\delta_n$ with $j \ge 1$ is $0$. Lemma 9.33.8, part 1, gives the second claim. $\square$

The reduction loop. Fix $M \ge 1$ and $\mu > \delta_{M+1}$, and start from an expansion of $c$. While some minimizer $(k, h_0)$ has even type and $\Phi_{\min} < -\mu$, take one. Let $a \in k^\times$ be the coefficient of $c_k$ at $h_0$. Put $q = a^{1/p}u^{h_0/p}$. This is a monomial of $K_\Delta$, because $h_0 \in p\Delta$. Subtract
$$\varphi(q\Psi_M^{k/p}) = au^{h_0}\Psi_M^k - q\Psi_M^{k/p}.$$
This deletes the term $au^{h_0}$ of $c_k$ and adds $q$ to $c_{k/p}$. We call this the *push* from $k$ to $k/p$. It changes the pair $(k/p, h_0/p)$, whose level is $\Phi(k, h_0)/p > \Phi(k, h_0)$, since $\Phi(k, h_0) < 0$. Nothing else changes. Two facts follow.

- (L1) The current expansion differs from $c$ by an element of $\varphi(B_\Delta)$.
- (L2) Steps are made only at minimizers of even type, and only while $\Phi_{\min} < -\mu$.

**Proposition 9.33.11 (the loop).** Assume (H0). Let $c \in K_\Delta[Y]$. The loop stops. At the end exactly one of the following holds.

- (a) There is no pair, or $\Phi_{\min} \ge -\mu$. Then $c_- = \alpha\Psi_M + f$ with $f \in \mathcal F_\Delta$ and $\alpha$ the coefficient of $c_1$ at $0$. If $\alpha \ne 0$, then $c \notin \varphi(H_\Delta)$. If $\alpha = 0$, then $c \in \varphi(H_\Delta)$ implies $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.
- (b) All minimizers have odd type, $\Phi_{\min} < -\mu$, and some minimizer $(i, h_0)$ has $h_0 < 0$.
- (c) All minimizers have odd type, $\Phi_{\min} < -\mu$, and every minimizer $(i, h_0)$ has $0 \le h_0 < (i - 1)\mu$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ and $\delta_n = \lambda^n$ it is Proposition 9.23.20. In case (b) the conclusion $c \notin \varphi(H_\Delta)$ needs Lemma 9.33.12 and its hypotheses.

This statement is not in Lean.

*Proof.* The proof of Proposition 9.23.20 applies with these changes. Termination: a step removes one pair at the level $m_0 = \Phi_{\min}$ and changes only the pair $(k/p, h_0/p)$, at the level $m_0/p > m_0$. A pair at a level below $-\mu$ is a pair of the first expansion, or it comes from one by dividing both entries by $p$, at most $\log_pd$ times. So the levels below $-\mu$ form a finite set, and the loop stops. The Observation of that proof does not change: a pair $(j, h) \ne (1, 0)$ with $h \le (j - 1)\delta_{M+1}$ has $\Phi(j, h) < -\mu$. In case (a), Lemma 9.33.9, part 1, gives a finite negative part for every pair other than $(1, 0)$, and Lemma 9.23.16 gives one for $c_0$ (its proof works in rank $r$). Then Lemma 9.33.10 and Lemma 9.33.8, part 4, give the two conclusions. If the loop stops and (a) fails, then no minimizer has even type, and $h_0 - i\mu < -\mu$ gives $h_0 < (i - 1)\mu$. So (b) or (c) holds. $\square$

The generic point lemma handles case (b). Its proof is that of Lemma 9.22.14. The parity of $\lambda^n$ there is replaced by a choice between two recurring classes, and the $2$-adic lemma by the weight lemma.

**Lemma 9.33.12 (the generic point lemma).** Assume (H1'), (H2) and (SEP). Let $(M, (c_k), \mu)$ be an expansion of $c \in H_\Delta$, and let $P = (i, h_0)$ be a minimizer with $h_0 < 0$, of odd type, with coefficient $\alpha \ne 0$. Write $i = \sum_li_lp^{a_l}$ in base $p$, where the $a_l$ are the levels with a nonzero digit $i_l$, so $1 \le i_l \le p - 1$. Then there is an integer $R$ with this property. Let $n_{l,s}$, $1 \le s \le i_l$, be pairwise distinct indices, all at least $R$, with pairwise differences at least $R$. If $p \nmid i$, choose the class of one of them as in the proof. Then the point
$$g' = h_0 - \sum_lp^{a_l}\sum_{s \le i_l}\delta_{n_{l,s}}$$
is negative and not in $p\Delta$, and
$$S_{g'}(c) = \alpha\prod_l(i_l)!\prod_{l,s}c_{n_{l,s}}^{p^{a_l}} \ne 0.$$
In particular $c \notin \varphi(H_\Delta)$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ and $\delta_n = \lambda^n$ it is Lemma 9.22.14.

This statement is not in Lean.

*Proof.* The class of $g'$. If $p \mid i$, then all $a_l \ge 1$, so $g' \equiv h_0$ modulo $p\Delta$. And $h_0 \notin p\Delta$, because $P$ has odd type and $p \mid i$. If $p \nmid i$, there is a level $a_0 = 0$ with a digit $i_0 \ge 1$, and $g' \equiv h_0 - \sum_{s \le i_0}\delta_{n_{0,s}}$ modulo $p\Delta$. By (H2) take $\rho_1 \ne \rho_2$ in $R$. Both classes contain arbitrarily large indices, so we may take $n_{0,1}$ in the class $\rho_1$ or in the class $\rho_2$ and still meet the spacing conditions. The two choices change the class of $g'$ by $g_{\rho_1} - g_{\rho_2}$, which is not in $p\Delta$ by Lemma 9.33.1, part 1. So for one of the two choices $g' \notin p\Delta$. Also $g' < h_0 < 0$.

The range of $j$. Put $m_0 = \min(\Phi_{\min}, \min\operatorname{supp}(c_0))$. By Lemma 9.33.9, part 2, every term of $c$ has an exponent at least $m_0$. There is a largest $J \ge 0$ with $p^Jh_0 \ge m_0$. For $j > J$ the coefficient of $c$ at $p^jg'$ is $0$. So $S_{g'}(c) = \sum_{j \le J}(c_{p^jg'})^{1/p^j}$.

The candidates. A term at the exponent $p^jg'$ comes from a pair $(i', h)$ and a tuple $(m_{b,t})$ of $\Psi_M^{i'}$ with
$$p^jg' = h - \sum_bp^b\sum_{t \le i'_b}\delta_{m_{b,t}}. \tag{33.2}$$
If $i' \ge 1$, then $\Phi(i', h) < 0$ by Lemma 9.33.9, part 2. If $i' = 0$, then $h$ is one of the finitely many points of $c_0$ below $0$. Neither finite set depends on $j$ or on the indices $n_{l,s}$. Put $\omega = h - p^jh_0$. Then (33.2) reads
$$\sum_bp^b\sum_t\delta_{m_{b,t}} - \sum_lp^{a_l+j}\sum_s\delta_{n_{l,s}} = \omega. \tag{33.3}$$

The constants. Over the finitely many candidates and all $j \le J$, let $s$ be the largest number of terms in (33.3), $D$ the largest absolute value of a coefficient, and $\mathcal E$ the finite set of the values $\omega$. Let $G_0 = G_0(s, D, \mathcal E)$ be the constant of (SEP). Choose $R > sG_0 + M + 1$ so large that $sD\delta_{R - sG_0} < |\omega|$ for every nonzero $\omega \in \mathcal E$. This is possible because $\delta_n$ tends to $0$.

The blocks. Sort the indices of (33.3) and cut at every gap greater than $G_0$. By (SEP) the lowest block has the sum $\omega$ and every other block has the sum $0$. A block has a span at most $(s - 1)G_0 < R$, so it contains at most one index $n_{l,s}$. A block with the sum $0$ has terms of both signs, because all $\delta_m$ are positive. So it contains exactly one $n_{l,s}$. If the lowest block contains an $n_{l,s}$, then all its indices are at least $R - sG_0$, so $|\omega| \le sD\delta_{R - sG_0}$, and $\omega = 0$. Let $J'$ be the set of coordinates $(b, t)$ in blocks without an index $n_{l,s}$, and put $\sigma = \sum_{(b,t) \in J'}p^b$. If $\omega = 0$, then $J'$ is empty, since every block has the sum $0$ and so contains an $n_{l,s}$. Otherwise $J'$ is the lowest block, and $\omega = \sum_{J'}p^b\delta_{m_{b,t}} \le \sigma\delta_{M+1}$. For each $(l, s)$ the block of $n_{l,s}$ gives
$$p^{a_l+j}\delta_{n_{l,s}} = \sum_{(b,t) \text{ in the block}}p^b\delta_{m_{b,t}},$$
with at most $i'_b \le p - 1$ coordinates on each level $b$. Lemma 9.33.3 with $a = a_l + j$ says that the block has a weight at least $p^{a_l+j}$, with equality if and only if the block is the single coordinate at the level $a_l + j$ with $m = n_{l,s}$. Summing over the blocks gives $i' \ge p^ji + \sigma$. So
$$\Phi(i', h) = p^jh_0 + \omega - \mu i' \le p^jh_0 + \sigma\delta_{M+1} - \mu(p^ji + \sigma) = p^j\Phi(P) - \sigma(\mu - \delta_{M+1}) \le p^j\Phi(P),$$
with equality if and only if $\sigma = 0$, $\omega = 0$, $i' = p^ji$ and every block is a single coordinate at the matching level and index.

The case $j = 0$. Since $P$ is a minimizer, equality holds. So $(i', h) = (i, h_0)$, and the tuple is a rearrangement of the distinct indices $n_{l,1}, \dots, n_{l,i_l}$ inside each level $a_l$. There are $\prod_l(i_l)!$ such ordered tuples. Each contributes $\alpha\prod c_{n_{l,s}}^{p^{a_l}}$. Since $1 \le i_l \le p - 1$, the integer $(i_l)!$ is not $0$ in $k$.

The case $j \ge 1$. Here $p^j\Phi(P) < \Phi(P) \le \Phi(i', h)$, because $\Phi(P) < h_0 < 0$. This contradicts the inequality, so $c_{p^jg'} = 0$.

So $S_{g'}(c)$ is the displayed nonzero element, and Lemma 9.33.8, part 1, gives $c \notin \varphi(H_\Delta)$. $\square$

For $p = 2$ every digit $i_l$ is $1$, and each tuple occurs once, as in Lemma 9.22.14. For $p \ge 3$ a digit can be $2$ or more, and the factor $(i_l)!$ counts the rearrangements.

**Example 9.33.13 (one class breaks the method).** Let $p = 2$, $\delta_n = \lambda^{2n}$ and $c = u^{-\delta_1}\Psi_3$. At the level $M = 3$ the expansion has the single pair $P = (1, -\delta_1)$, of odd type. Every $\delta_n$ lies in the class $[1]$, so every point $-\delta_1 - \delta_n$ lies in $2\Gamma_0$. So no generic point of Lemma 9.33.12 lies outside $2\Gamma_0$. Still $c \notin \varphi(H)$: at the point $g = (-\delta_1 - \delta_n)/2$, which is not in $2\Gamma_0$, we get $S_g(c) = 1$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. One of the referee reports also checks the claims for $n = 4$ to $11$ with exact arithmetic.

This statement is not in Lean.

*Proof.* Write $\delta_n = \lambda^{2n}$ and $\lambda^2 = 3 - 2\sqrt2$. In $\mathbb{Z}[\sqrt2]$ we have $\lambda^2 \equiv 3 + 2\sqrt2$ and $(3 + 2\sqrt2)^2 = 17 + 12\sqrt2 \equiv 1$ modulo $4$. So $\delta_n \equiv 3 + 2\sqrt2$ modulo $4\Gamma_0$ for odd $n$ and $\delta_n \equiv 1$ for even $n$. In particular every $\delta_n$ lies in the class $[1]$ modulo $2\Gamma_0$, and $-\delta_1 - \delta_n \in 2\Gamma_0$. Also $\delta_1 + \delta_n \equiv 2$ modulo $4\Gamma_0$ for odd $n$ and $\equiv 2\sqrt2$ for even $n$. So $g = (-\delta_1 - \delta_n)/2$ lies in $\Gamma_0$ and not in $2\Gamma_0$. The exponents of $c$ are the points $-\delta_1 - \delta_m$ with $m > 3$, each with the coefficient $1$. Let $n > 3$. The point $g$ is not an exponent of $c$: $-\delta_1 - \delta_m = g$ would give $\delta_n = \delta_1 + 2\delta_m > \delta_1$. The point $2g$ is the exponent with $m = n$. For $j \ge 2$ the point $2^jg$ is below $-2\delta_1$, which is below every exponent of $c$. So $S_g(c) = 1^{1/2} = 1$, and $c \notin \varphi(H)$ by Lemma 9.33.8, part 1. $\square$

So for a base with one recurring class the method itself breaks, and not only its conclusion.

Case (c). The next lemma says where case (c) can occur.

**Lemma 9.33.14 (positive points).** Let $c \in K_\Delta[Y]$ have degree $d$.

1. There is $\varepsilon = \varepsilon(c) \in (0, 1]$ such that, for every $M$ and every $k' \ge 1$, every positive support point of $c^{[k']}(Y_{\le M})$ is at least $\varepsilon$.
2. If $(d - 1)\mu < \varepsilon$, then every step of the loop is made at a pair $(i, h_0)$ with $h_0 \le 0$, every push changes a coefficient at $h_0/p \le 0$, and at the end every positive point of every $c_{k'}$ is a point of $c^{[k']}(Y_{\le M})$ with the same coefficient.
3. Call $M$ *large for $c$* if $2(d - 1)\delta_{M+1} < \varepsilon$. Assume (H0). For $M$ large for $c$ and $\mu \in (\delta_{M+1}, 2\delta_{M+1})$, case (c) of Proposition 9.33.11 can occur only at a minimizer $(i, 0)$ with $p \nmid i$ and $2 \le i \le d$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ it is Lemma 9.23.22 and Corollary 9.23.23. Parts 1 and 2 use no hypothesis, and part 3 uses (H0) only through Proposition 9.33.11.

This statement is not in Lean.

*Proof.* (1) As in Lemma 9.23.22, write $c = \sum_jr_jY^j$. Then $c^{[k']}(Y_{\le M}) = \sum_{j \ge k'}\binom j{k'}r_jY_{\le M}^{j-k'}$, and the support of $r_jY_{\le M}^{m'}$ lies in $\operatorname{supp}(r_j) - \Sigma_{m'}$. A point $v - s$ in $(0, 1)$ needs $v < 1 + d\delta_1$. These $v$ form a finite set $V_0$ (Lemma 9.23.16, part 1). For $v \in V_0$ and $m' \le d$, the set $\{s \in \Sigma_{m'} : s < v\}$, if it is not empty, has a largest element (Lemma 9.33.2, part 1). Let $\varepsilon$ be the minimum of $1$ and the finitely many gaps $v - s$.

(2) This is the induction of Lemma 9.23.22, with $h_0/2$ replaced by $h_0/p$.

(3) A minimizer $(i, h_0)$ of case (c) has $0 \le h_0 < (i - 1)\mu < 2(d - 1)\delta_{M+1} < \varepsilon$. By part 2, $h_0$ is not a positive point, so $h_0 = 0$. If $p \mid i$, then $(i, 0)$ has even type, since $0 \in p\Delta$. Case (c) excludes this. If $i = 1$, then $\Phi(1, 0) = -\mu$, which is not below $-\mu$. So $p \nmid i$ and $2 \le i \le d$. $\square$

For $p = 2$ this says that $i$ is odd and $i \ge 3$. For $p \ge 3$ the index $i = 2$ is possible, and it occurs.

**Example 9.33.15 (case (c) at the index $2$).** Let $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt3$, $\delta_n = (7 - 4\sqrt3)^n$, $c_n = 1$ and $c = \Psi_1^2$. The first expansion at the level $1$ has the single pair $(2, 0)$. It has odd type, because $3 \nmid 2$, so the loop makes no step and ends in case (c). At the deeper level $2$, the index $1$ receives the pair $(1, -\delta_2)$ with the coefficient $2$, as Theorem 9.33.17 predicts. The generic points $g' = -\delta_2 - \delta_{n_1}$ are not in $3\Gamma_0$. The only tuple of $c$ with the exponent $g'$ is the product of the terms at $\delta_2$ and $\delta_{n_1}$, counted twice, and no tuple has the exponent $3g'$ or $9g'$. So $S_{g'}(c) = 2 \ne 0$ in $\mathbb{F}_3$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. The notes and one of the referee reports check $S_{g'}(c) = 2$ for $n_1 = 6$ to $11$ with exact arithmetic.

This statement is not in Lean.

*Proof.* We have $\Psi_1 = u^{-\delta_2} + \Psi_2$, so $c = \Psi_2^2 + 2u^{-\delta_2}\Psi_2 + u^{-2\delta_2}$. This is the first expansion at the level $2$, and $(1, -\delta_2)$ is a pair with the coefficient $2$. The classes of $\delta_n$ modulo $3\Gamma_0$ are $(1, 0)$, $(1, 1)$ and $(1, 2)$ in the basis $1, \sqrt3$ (Exercise 5), so the sum of two of them has the first coordinate $2$, and $g' \notin 3\Gamma_0$. The exponents of $c$ are the points $-\delta_m - \delta_{m'}$ with $m, m' \ge 2$. Let $n_1 \ge 3$ and $g' = -\delta_2 - \delta_{n_1}$. If $\delta_m + \delta_{m'} = \delta_2 + \delta_{n_1}$ with $m \le m'$, then $m = 2$: otherwise $\delta_m + \delta_{m'} \le 2\delta_3 < \delta_2$, since $7 - 4\sqrt3 < 1/2$. Then $m' = n_1$. So the ordered pairs $(2, n_1)$ and $(n_1, 2)$ are the only ones, and the coefficient of $c$ at $g'$ is $2$. The points $3g'$ and $9g'$ lie below $-2\delta_2$, which is the least exponent of $c$. $\square$

The deeper level handles case (c). It needs a finiteness lemma.

**Lemma 9.33.16 (finitely many coincidences).** Let $M \ge 1$, $\mu > \delta_{M+1}$ and $l \ge 2$. Let $A$ be a set of reals $h \ge (l - 1)\mu$ with finitely many elements below each bound. Write $l = \sum_bl_bp^b$ in base $p$. Then the set of $n > M$ for which there are $h \in A$ and indices $m_{b,t} > M$, $1 \le t \le l_b$, with
$$h + \delta_n = \sum_bp^b\sum_{t \le l_b}\delta_{m_{b,t}} \tag{33.4}$$
is finite.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ and $\delta_n = \lambda^n$ it is Lemma 9.31.1.

This statement is not in Lean.

*Proof.* The right side is at most $l\delta_{M+1}$, so $h < l\delta_{M+1}$, and only finitely many $h$ occur. Fix $h$, and assume that (33.4) holds for $n_1 < n_2 < \cdots$. Pass to a subsequence along which each coordinate $m_{b,t}$ is constant or tends to infinity. Let $C$ be the set of constant coordinates. If every coordinate is constant, the right side is constant while the left side decreases strictly. So some coordinate tends to infinity, and the weights $p^b$ of the coordinates in $C$ add up to at most $l - 1$. In the limit,
$$h = \sum_{(b,t) \in C}p^b\delta_{m_{b,t}} \le (l - 1)\delta_{M+1} < (l - 1)\mu \le h,$$
a contradiction. If $C$ is empty, the limit gives $h = 0 < (l - 1)\mu \le h$, again a contradiction. $\square$

**Theorem 9.33.17 (the deeper level).** Assume (H1'), (H2) and (SEP).

1. Let $M \ge 1$, $\mu > \delta_{M+1}$, and $c' = \sum_{k=0}^dc'_k\Psi_M^k$ with $c'_k \in K_\Delta$. Let $2 \le i \le d$ with $p \nmid i$. Assume that the coefficient $a$ of $c'_i$ at $0$ is not $0$, and that
$$h \ge (k - i)\mu \quad \text{for every pair } (k, h). \tag{F-a}$$
Then there is $n_* > M$ with this property. For every $M' \ge n_*$ with $2d\delta_{M'+1} < \delta_{n_*}$ and every $\mu' \in (\delta_{M'+1}, 2\delta_{M'+1})$, the loop for $c'(Y)$ at the level $M'$ keeps the pair $T = (i - 1, -\delta_{n_*})$, of odd type, with the coefficient $iac_{n_*} \ne 0$, and it ends in case (b). So $c'(Y) \notin \varphi(H_\Delta)$.
2. Let $c \in K_\Delta[Y]$ have degree $d \ge 1$, let $M$ be large for $c$, and let $\mu \in (\delta_{M+1}, 2\delta_{M+1})$. If the loop at the level $M$ ends in case (c), its final expansion $c'$ satisfies the hypotheses of part 1, $c - c' \in \varphi(B_\Delta)$, and $c \notin \varphi(H_\Delta)$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ and $\delta_n = \lambda^n$ it is Theorem 9.31.2.

This statement is not in Lean.

*Proof.* Part 2 from part 1. By Lemma 9.33.14, part 3, the minimizer of case (c) is $(i, 0)$ with $p \nmid i$ and $2 \le i \le d$. All minimizers have the level $-i\mu$, which is the minimum. So every pair has $h - k\mu \ge -i\mu$, which is (F-a). By (L1), $c - c' \in \varphi(B_\Delta)$. So part 1 applies, and $c \notin \varphi(H_\Delta)$.

Part 1. The element $c'(Y) = \sum_kc'_k(Y - Y_{\le M})^k$ is a polynomial in $Y$ over $K_\Delta$.

Step 1 (the deeper expansion). For $M' > M$ put $D = \sum_{n=M+1}^{M'}c_nu^{-\delta_n} \in K_\Delta$. Then $\Psi_M = \Psi_{M'} + D$ and
$$c' = \sum_jc''_j\Psi_{M'}^j, \qquad c''_j = \sum_{l \ge 0}\binom{j + l}jc'_{j+l}D^l.$$
This is the first expansion of $c'(Y)$ at the level $M'$. In characteristic $p$, $D^l = \prod_b(D^{p^b})^{l_b}$ with $D^{p^b} = \sum_{m=M+1}^{M'}c_m^{p^b}u^{-p^b\delta_m}$. So every point of $c''_j$ has the form $h - s$ with $h \in \operatorname{supp}(c'_{j+l})$, where $s = 0$ if $l = 0$, and $s = \sum_bp^b\sum_{t \le l_b}\delta_{m_{b,t}}$ with $M < m_{b,t} \le M'$ and $0 < s \le l\delta_{M+1}$ if $l \ge 1$. Binomial and multinomial coefficients that vanish in $k$ only remove points.

Step 2 (the indices above $i$ are inert). Let $j > i$. A point $h - s$ of $c''_j$ has $h \ge (j + l - i)\mu$ by (F-a), so $h - s \ge (j - i)\mu + l(\mu - \delta_{M+1}) \ge \mu > \delta_{M+1}$. If $d\mu' < \delta_{M+1}$, every such pair has $\Phi' > \delta_{M+1} - d\mu' > 0$. As in the proof of Theorem 9.31.2, a push into an index $j' > i$ comes from a step at $pj' > i$. By induction no step is ever made above $i$ (L2). No step is made at $i$, because $p \nmid i$ and so $(i, h)$ never has even type. So every step is made at an index $k \le i - 1$ divisible by $p$, and it pushes into $k/p \le (i - 1)/p < i - 1$, because $i \ge 2$. So no push enters the index $i - 1$, and $c''_{i-1}$ only loses terms of even type.

Step 3 (the target). For $M < n \le M'$ consider the coefficient of $c''_{i-1}$ at $-\delta_n$.

- $l = 0$. The element $c'_{i-1} \in K_\Delta$ has finitely many points below $0$. Let $E_0$ be the finite set of $n$ with $-\delta_n$ among them.
- $l = 1$. The factor $\binom i{i-1} = i$ is not $0$ in $k$. The term is $ic'_iD$, with the points $h - \delta_m$, $h \in \operatorname{supp}(c'_i)$, and $h \ge 0$ by (F-a). The point $h = 0$ gives $m = n$, and it contributes exactly $iac_n$, since $D$ contains each $u^{-\delta_m}$ once, with the coefficient $c_m$. A point $h > 0$ needs $h = \delta_m - \delta_n < \delta_{M+1}$. There are finitely many such $h$ (Lemma 9.23.16), for each $h$ finitely many $m$ (since $\delta_m > h$), and $m$ and $h$ determine $n$. Let $E_1$ be this finite set of $n$.
- $l \ge 2$. Here $h + \delta_n = \sum_bp^b\sum_t\delta_{m_{b,t}}$ with $h \in \operatorname{supp}(c'_{i-1+l})$, and $h \ge (l - 1)\mu$ by (F-a). Lemma 9.33.16 gives a finite set $E_l$.

The union $E = E_0 \cup \cdots \cup E_d$ does not depend on $M'$. Let $n_*$ be the least integer greater than $M$ outside $E$. For $M' \ge n_*$ the coefficient of $c''_{i-1}$ at $-\delta_{n_*}$ is $iac_{n_*} \ne 0$. And $-\delta_{n_*} \notin p\Delta$ by Lemma 9.33.1, part 4, since (H1') contains (H0). So $T$ has odd type.

Step 4 (case (b)). Let $2d\delta_{M'+1} < \delta_{n_*}$ and $\mu' \in (\delta_{M'+1}, 2\delta_{M'+1})$. Then $d\mu' < \delta_{n_*} \le \delta_{M+1}$, so Step 2 applies. The pair $T$ survives the loop at the level $M'$, because nothing is pushed into $i - 1$ and $T$ has odd type. And
$$\Phi'_{\min} \le \Phi'(T) = -\delta_{n_*} - (i - 1)\mu' < -\delta_{n_*} < -d\mu' \le -\mu'.$$
So case (a) fails. Case (c) would give $\Phi'_{\min} \ge -d\mu'$, because its minimizers have $h_0 \ge 0$ and an index at most $d$. This is false. So the loop at the level $M'$ ends in case (b). Lemma 9.33.12 at its minimizer gives a point $g'$ with $S_{g'} \ne 0$ for the final expansion. The final expansion and $c'(Y)$ differ by an element of $\varphi(B_\Delta)$, so $S_{g'}(c'(Y)) \ne 0$. $\square$

**Theorem 9.33.18 (the removal lemma).** Assume (H1'), (H2) and (SEP). For every admissible $\Delta$,
$$\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta} \subseteq \varphi(L_\Delta).$$

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$, $\delta_n = \lambda^n$ and $c_n = 1$ it is Corollary 9.31.3 and Theorem 9.31.6.

This statement is not in Lean.

*Proof.* The inclusion $\supseteq$ and the last inclusion are Lemma 9.33.8, parts 2 and 3. Let $c \in K_\Delta[Y]$ with $c \in \varphi(H_\Delta)$. If $c$ has degree $0$, then $c_- \in \mathcal F_\Delta$ by Lemma 9.23.16, and Lemma 9.33.8, part 4, applies. Let $c$ have degree $d \ge 1$. Take $M$ large for $c$ and $\mu \in (\delta_{M+1}, 2\delta_{M+1})$, and run the loop. In case (b), $c \notin \varphi(H_\Delta)$ by Lemma 9.33.12. In case (c), $c \notin \varphi(H_\Delta)$ by Theorem 9.33.17, part 2. In case (a) with $\alpha \ne 0$, $c \notin \varphi(H_\Delta)$ by Proposition 9.33.11. So case (a) with $\alpha = 0$ holds, and $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.

Now let $c \in B_\Delta \cap \varphi(H_\Delta)$ be arbitrary. By Lemma 9.33.6, part 3, there is $P \in K_\Delta[Y]$ with $\nu(c - P) > 0$. Then $c - P \in \mathcal O_{B_\Delta}$. By Hensel's lemma in $H_\Delta$, as in Lemma 9.33.8, part 3, $c - P \in \varphi(\mathcal O_{H_\Delta})$. So $P \in \varphi(H_\Delta)$, hence $P \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$, and so is $c$. $\square$

**Remark 9.33.19 (where Sections 9.21 to 9.31 use $p = 2$ or $\lambda^n$).** The chain of Sections 9.21, 9.22, 9.23 and 9.31 uses $p = 2$ or the sequence $\lambda^n$ at the places of this table. Each place has a replacement in this section.

| Place | Use of $p = 2$ or $\lambda^n$ | Replacement |
|---|---|---|
| Lemma 9.21.1 | $1/2^j$, no sign in $y_+$ | Lemma 9.33.8, part 1 |
| Lemma 9.21.5 | odd index | Lemma 9.33.1 |
| Lemma 9.21.6 | accumulation point $1$ of $w$ | accumulation point $0$ of $Y$, and $g_\rho/p$ for $W_\rho$ |
| Proposition 9.21.11 | defect a power of $2$, $n$ odd | Proposition 9.33.21 |
| Proposition 9.21.12 | subgroups of a $2$-group | Proposition 9.33.22 |
| Proposition 9.21.13 | $c_1^{1/2} = y_1 + y_1^{1/2}$ | Proposition 9.33.23 |
| Proposition 9.22.7, part 3 | $X^2 + X$ | Lemma 9.33.8, part 3 |
| Lemma 9.22.10 | norm in $\mathbb{Z}[\sqrt2]$, factor $d^2$ | Lemma 9.33.5 and (SEP) |
| Lemma 9.22.11 | $2$-adic lemma | Lemma 9.33.3 under (H1') |
| Lemma 9.22.13 | binary digits | Lemma 9.33.9 |
| Lemma 9.22.14 | parity of $\lambda^n$, each tuple once | Lemma 9.33.12 |
| Lemma 9.23.15, part 3 | $\lambda^M \notin 2\Gamma_0$ | Lemma 9.33.1, part 4 |
| Lemma 9.23.17, parts 3 and 4 | binary digits, parity | Lemmas 9.33.9 and 9.33.10 |
| Lemma 9.23.18 | $\lambda^{M+1}$ | Lemma 9.33.6 |
| Proposition 9.23.20 | halving, $\log_2d$ | Proposition 9.33.11 |
| Lemma 9.23.22 and Corollary 9.23.23 | $h_0/2$, $i$ odd and $i \ge 3$ | Lemma 9.33.14 |
| Lemma 9.31.1 | binary digits | Lemma 9.33.16 |
| Theorem 9.31.2 | $i \ge 3$, $\binom i{i-1}$ odd | Theorem 9.33.17 |
| Theorem 9.31.6 | explicit series in $o^{2^j}$ | Theorem 9.33.18 |
| Theorem 9.21.16 and Proposition 9.22.7 | equivalences for $p = 2$ | Theorem 9.33.24 |

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. The table is that of the first referee report, which checks each replacement.

This statement is not in Lean.

### Part C. From the removal lemma to the field $L$

Section 9.21 passes from the removal lemma to algebraic maximality through Propositions 9.21.11 to 9.21.14 and Proposition 9.22.7. That chain is written for $p = 2$. Here is the chain for every $p$. One link, Proposition 9.33.23, needs the inseparable half. So for $p \ge 3$ the Artin-Schreier half alone gives a weaker conclusion (Corollary 9.33.25) and a criterion (Theorem 9.33.24).

All algebraic extensions of $L$ in this part are taken inside $\mathbb{M}$, as in the proof of Lemma 9.33.8. The field $\mathbb{M}$ is algebraically closed, and $H_\Delta \subseteq \mathbb{M}$ for every admissible $\Delta$. The field $L$ is henselian, so the valuation of $\mathbb{M}$ restricts to the unique extension of the valuation of $L$ to each algebraic extension.

**Lemma 9.33.20 (immediacy in prime degree).** Let $F$ be a valued field, and let $F(x)/F$ be an extension of prime degree $p$ inside a valued field that extends $F$. The extension may be separable or purely inseparable. Then $F(x)/F$ is immediate if and only if $\nu(x - F)$ has no largest element.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. It is standard. Lemma 9.21.3 is the case $p = 2$.

This statement is not in Lean.

*Proof.* If $F(x)/F$ is immediate, then $\nu(x - F)$ has no largest element by Lemma 9.2.2, part 1. Assume that $F(x)/F$ is not immediate. Let $e$ be the ramification index and $f$ the residue degree. By the fundamental inequality $ef \le p$, and $e > 1$ or $f > 1$, so $e = p$ or $f = p$. If $e = p$, take $b \in F(x)$ whose value generates the value group of $F(x)$ modulo $\nu(F^\times)$. Then the values $\nu(b^i)$, $0 \le i < p$, lie in different cosets. If $f = p$, take $b$ of value $0$ whose residue generates the residue extension. Then $1, \bar b, \dots, \bar b^{p-1}$ are linearly independent over the residue field of $F$. In both cases $1, b, \dots, b^{p-1}$ is a basis of $F(x)/F$, and $\nu(\sum_ia_ib^i) = \min_i\nu(a_ib^i)$ for $a_i \in F$. Write $x = \sum_ia_ib^i$. For $d \in F$,
$$\nu(x - d) = \min\big(\nu(a_0 - d), \min_{i \ge 1}\nu(a_ib^i)\big) \le \min_{i \ge 1}\nu(a_ib^i),$$
with equality at $d = a_0$. So $\nu(x - F)$ has a largest element. $\square$

**Proposition 9.33.21 (degree prime to $p$).** Let $L''$ be a finite extension of $L$ of degree prime to $p$, inside the algebraic closure of $L$ in $\mathbb{M}$, and put $\Delta = \nu(L''^\times)$. Then $[\Delta : \Gamma_0] = [L'' : L]$, $\Delta$ is admissible, and $L'' = L(u^g : g \in \Delta) = L_\Delta$. The extension $L_\Delta/L$ is Galois, and its group consists of the restrictions to $L_\Delta$ of the maps
$$\sigma_\chi\Big(\sum_ga_gu^g\Big) = \sum_g\chi(g + \Gamma_0)a_gu^g \quad \text{on } H_\Delta,$$
for $\chi \in \operatorname{Hom}(\Delta/\Gamma_0, k^\times)$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them, with the repair of the first report on the algebraic closure. For $p = 2$ it is Proposition 9.21.11.

This statement is not in Lean.

*Proof.* The proof of Proposition 9.21.11 applies with "odd" replaced by "prime to $p$". The defect of $L''/L$ divides the degree and is a power of $p$, so it is $1$. The residue degree is $1$, because $k$ is algebraically closed. So $e = [L'' : L] = n$ is prime to $p$, and $\Delta$ is admissible. For $g \in \Delta$ we have $ng \in \Gamma_0$. Take $b \in L''$ with $\nu(b) = g$. Then $b^n = u^{ng}(1 + \eta)\epsilon$ with $\epsilon \in k^\times$ and $\nu(\eta) > 0$, $\eta \in L''$. The polynomial $X^n - (1 + \eta)$ has the simple residue root $1$, since $n$ is prime to $p$. By Hensel's lemma it has a root $\xi \in L''$, and then $u^g = \zeta b\xi^{-1}\epsilon^{-1/n}$ for an $n$-th root of unity $\zeta \in k$. So $u^g \in L''$, and $L_\Delta \subseteq L''$. Both fields have the degree $n$ over $L$: $[L_\Delta : L] \ge e(L_\Delta/L) = n$. So $L'' = L_\Delta$. The maps $\sigma_\chi$ are automorphisms of $H_\Delta$ that fix $H$ pointwise, and so they fix $L$. They map $L_\Delta = L(u^\Delta)$ onto itself, because $\sigma_\chi(u^g) = \chi(g + \Gamma_0)u^g$. There are $n = |\operatorname{Hom}(\Delta/\Gamma_0, k^\times)|$ of them, and they are distinct on the monomials $u^g$. So $L_\Delta/L$ is Galois, and they form its group. $\square$

**Proposition 9.33.22 (reduction to Artin-Schreier steps).** Assume that $L$ has a proper immediate separable algebraic extension $F$. Then for some admissible $\Delta$ the field $L_\Delta$ has an immediate Artin-Schreier extension contained in $FL_\Delta$. More precisely, we may take $F$ finite over $L$. Let $N$ be the normal closure of $F/L$, $S$ a Sylow $p$-subgroup of $\operatorname{Gal}(N/L)$ and $L'' = N^S$. Then $L'' = L_\Delta$, and there is a tower $L_\Delta = F_0 < F_1 < \cdots < F_t = FL_\Delta$ with $t \ge 1$, where each $F_{s+1}/F_s$ is an immediate Artin-Schreier extension.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them, with the repair of the first report on the defect count. For $p = 2$ it is Proposition 9.21.12.

This statement is not in Lean.

*Proof.* Replacing $F$ by $L(x)$ for some $x \in F$ outside $L$, we may assume that $F/L$ is finite. A subextension of an immediate extension is immediate. The degree $[L'' : L] = [\operatorname{Gal}(N/L) : S]$ is prime to $p$. So $L'' = L_\Delta$ by Proposition 9.33.21, and $L_\Delta/L$ is Galois. The degree $[FL_\Delta : F]$ is at most $[L_\Delta : L]$, which is prime to $p$. So $FL_\Delta/F$ has defect $1$. All fields here are henselian, so defects are multiplicative in towers. Also $d(F/L) = [F : L]$, because $F/L$ is immediate. Hence
$$d(FL_\Delta/L_\Delta) = d(FL_\Delta/L_\Delta)d(L_\Delta/L) = d(FL_\Delta/L) = d(FL_\Delta/F)d(F/L) = [F : L].$$
Since $d(FL_\Delta/L_\Delta) \le [FL_\Delta : L_\Delta] \le [F : L]$, equality holds throughout. So $FL_\Delta/L_\Delta$ is immediate of degree $[F : L] > 1$. The group $\operatorname{Gal}(N/FL_\Delta)$ is a proper subgroup of the $p$-group $S$. In a finite $p$-group every subgroup is subnormal with quotients of order $p$. So there is a chain $S = S_0 > S_1 > \cdots > S_t = \operatorname{Gal}(N/FL_\Delta)$, with $S_{s+1}$ normal of index $p$ in $S_s$. The fixed fields give the tower. Each step is Galois of degree $p$ in characteristic $p$, so it is generated by a root of $X^p - X - c$ by the Artin-Schreier theorem. Each step is a subextension of the immediate extension $FL_\Delta/L_\Delta$, so it is immediate. $\square$

**Proposition 9.33.23 (independence and roots in $H_\Delta$).** Let $\Delta$ be admissible, and assume that $L_\Delta$ has no immediate purely inseparable extension of degree $p$. Let $L_\Delta(y)/L_\Delta$ be an immediate Artin-Schreier extension with $\varphi(y) = c$. Then $\operatorname{dist}(y, L_\Delta) = 0$, and $y$ and its conjugates $y + i$ lie in $H_\Delta$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ it is Propositions 9.21.13 and 9.21.14.

This statement is not in Lean.

*Proof.* Write $F = L_\Delta$. (i) We show $\nu(y - d) < 0$ for every $d \in F$. Assume $\nu(y - d) \ge 0$. Subtract a constant $r \in k$ to get $o = y - d - r$ with $\nu(o) > 0$. Then $\varphi(o) = c - \varphi(d + r) \in F$ has a positive value. By Hensel's lemma the unique root of $X^p - X - \varphi(o)$ of positive value lies in $F$. That root is $o$, so $y \in F$, a contradiction. So $\delta := \operatorname{dist}(y, F) \le 0$. Since $F(y)/F$ is immediate, $\nu(y - F)$ has no largest element.

(ii) Assume $\delta < 0$. Then $p\delta < \delta$, so there is $d \in F$ with $\gamma := \nu(y - d) \in (p\delta, \delta)$. Put $y_1 = y - d$, $c_1 = \varphi(y_1) \in F$ and $\eta = c_1^{1/p}$. Then $\eta = y_1 - y_1^{1/p}$, because $(y_1 - y_1^{1/p})^p = y_1^p - y_1$. Also $\nu(y_1^{1/p}) = \gamma/p > \delta$. For $e \in F$ we have $\nu(y_1 - e) < \delta < \nu(y_1^{1/p})$, so $\nu(\eta - e) = \nu(y_1 - e)$. Thus $\nu(\eta - F) = \nu(y_1 - F)$ has no largest element. So $\eta \notin F$, $F(\eta)/F$ is purely inseparable of degree $p$, and it is immediate by Lemma 9.33.20. This is excluded, so $\delta = 0$.

(iii) Take the root $y = y_- + y_0 + y_+$ of Lemma 9.33.8, part 1. The part $y_0 + y_+$ lies in $H_\Delta$. Assume that $\operatorname{supp}(y_-) \not\subseteq \Delta$, and let $\epsilon < 0$ be its least point outside $\Delta$. Since $\delta = 0 > \epsilon$, there is $e \in F$ with $\nu(y - e) > \epsilon$. The coefficient of $e$ at $\epsilon$ is $0$, and that of $y$ is that of $y_-$, which is not $0$. So $\nu(y - e) \le \epsilon$, a contradiction. $\square$

**Theorem 9.33.24 (the criterion).** Assume the removal lemma $\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$ for every admissible $\Delta$. By Theorem 9.33.18 this holds under (H1'), (H2) and (SEP). If no $L_\Delta$ has an immediate purely inseparable extension of degree $p$, then the following hold.

1. $L$ is algebraically maximal.
2. $L$ is relatively algebraically closed in $H$, and every element of $H$ that is algebraic over $B$ lies in the closure of $B$.
3. No $L_\Delta$ has an immediate Artin-Schreier extension.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ it is the direction "6 implies 1" of Proposition 9.22.7 together with Theorem 9.21.16.

This statement is not in Lean.

*Proof.* (3) Let $L_\Delta(y)$ be an immediate Artin-Schreier extension. By Proposition 9.33.23, $y \in H_\Delta$. Put $c = \varphi(y) \in L_\Delta \cap \varphi(H_\Delta)$. Since $L_\Delta$ lies in the closure of $B_\Delta$, there is $b \in B_\Delta$ with $\nu(c - b) > 0$. Then $c - b \in \mathcal O_{L_\Delta} \subseteq \varphi(\mathcal O_{H_\Delta})$, so $b \in \varphi(H_\Delta) \cap B_\Delta$. By the removal lemma and Lemma 9.33.8, part 3, $b \in \varphi(L_\Delta)$. Also $c - b \in \varphi(\mathcal O_{L_\Delta})$ by Lemma 9.33.8, part 3. So $c \in \varphi(L_\Delta)$, and a root of $\varphi(X) = c$ lies in $L_\Delta$. The roots are $y + i$ with $i \in \mathbb{F}_p$, so $y \in L_\Delta$, a contradiction.

(1) Let $F/L$ be a proper immediate algebraic extension, and let $F_s$ be the separable closure of $L$ in $F$. If $F_s = L$, then $F/L$ is purely inseparable, proper and immediate. Take $y \in F$ outside $L$, and $r$ least with $y^{p^r} \in L$. Then $x = y^{p^{r-1}}$ gives an extension $L(x)/L$ of degree $p$, which is immediate as a subextension of $F/L$. This is excluded for $\Delta = \Gamma_0$. So $F_s/L$ is proper, immediate and separable. By Proposition 9.33.22 some $L_\Delta$ has an immediate Artin-Schreier extension, against part 3.

(2) Let $b \in H$ be algebraic over $B$. Then $L(b) \subseteq H$ has the value group $\Gamma_0$ and the residue field $k$, so $L(b)/L$ is immediate and algebraic. By part 1, $b \in L$. And $L$ lies in the closure of $B$ (Lemma 3.57.1). $\square$

**Corollary 9.33.25 (the Artin-Schreier half alone).** Assume the removal lemma for every admissible $\Delta$, for instance under (H1'), (H2) and (SEP). Then $L$ is relatively separably algebraically closed in $H$: every $y \in H$ that is separable algebraic over $L$ lies in $L$. Equivalently, no proper immediate separable algebraic extension of $L$ embeds into $H$ over $L$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them, with the repairs of the first report on the algebraic closure and on the end of the proof.

This statement is not in Lean.

*Proof.* Let $y \in H$ be separable algebraic over $L$, and put $F = L(y) \subseteq H$. Then $F/L$ is immediate. Assume $F \ne L$. Proposition 9.33.22 gives $\Delta$ and a tower $L_\Delta = F_0 < F_1 < \cdots < F_t = FL_\Delta$ of immediate Artin-Schreier steps with $t \ge 1$. Now $FL_\Delta = L_\Delta(y) \subseteq H_\Delta$, because $L_\Delta = L(u^\Delta) \subseteq H_\Delta$ and $y \in H$. So $F_1 = L_\Delta(y_0)$ with $y_0 \in F_1 \subseteq H_\Delta$ and $\varphi(y_0) \in L_\Delta$. Proposition 9.33.23 is not needed here. The argument of part 3 of Theorem 9.33.24 shows that $\varphi(y_0) \in \varphi(L_\Delta)$, so $y_0 \in L_\Delta$, against $F_1 \ne F_0$. This contradicts $t \ge 1$. So $F = L$, and $y$ is in $L$. For the equivalent form: an immediate separable algebraic extension that embeds into $H$ over $L$ is generated by elements of $H$ that are separable over $L$. $\square$

**Remark 9.33.26 (only the approximation type matters).** Let $Y' \in H$ satisfy $\nu(Y' - Y_{\le M}) = -\delta_{M+1}$ for every $M$. By Lemma 9.33.6, part 1, $(Y_{\le M})$ is a pseudo Cauchy sequence of transcendental type over $K_0$ with the limits $Y$ and $Y'$. By Kaplansky's Theorem 2 [Kap42] there is a valued $K_0$-isomorphism $K_0(Y) \to K_0(Y')$ that sends $Y$ to $Y'$, and it extends to the henselizations. So the intrinsic properties of $L$, such as algebraic maximality, its immediate extensions and their defects, depend only on the sequences $(\delta_n)$ and $(c_n)$, and not on the choice of the limit. Statements about the embedding into $H$, such as Corollary 9.33.25, are about the chosen limit $Y$. This is the general form of the valued isomorphism of Section 9.30.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. It is standard.

This statement is not in Lean.

### Part D. The inseparable half

This part asks when $L_\Delta$ has an immediate purely inseparable extension. The tool is the $p$-basis of $L_\Delta$ and the coset decomposition of $p$-th roots. Let $\Delta$ be admissible. By Lemma 9.33.6, part 1, $\{u^{g_1}, \dots, u^{g_r}, Y\}$ is a $p$-basis of $L_\Delta$. So every $c \in L_\Delta$ has a unique expansion
$$c = \sum_{\tau \in \{0, \dots, p-1\}^r}\sum_{l=0}^{p-1}a_{\tau,l}^pu^{g_\tau}Y^l, \qquad a_{\tau,l} \in L_\Delta, \tag{33.5}$$
and $c \in L_\Delta^p$ if and only if $c = a_{0,0}^p$. The largest $l$ with some $a_{\tau,l} \ne 0$ is the *$Y$-degree* of $c$. For $p = 2$ every $c$ has a $Y$-degree at most $1$. Put $x = c^{1/p} \in \mathbb{M}$. By (33.1),
$$x = \sum_{\tau,l}a_{\tau,l}u^{g_\tau/p}\Big(\sum_{\rho \in R}u^{-g_\rho/p}W_\rho\Big)^l. \tag{33.6}$$
Every term lies in some $u^{g_\sigma/p}H_\Delta$. By Lemma 9.33.1, part 2, $x = \sum_\sigma u^{g_\sigma/p}x_\sigma$ with unique $x_\sigma \in H_\Delta$, where $\sigma$ runs over $\Gamma_0/p\Gamma_0$. For $d \in L_\Delta$ the summands of $x - d$ lie in the different cosets $g_\sigma/p + \Delta$, so
$$\nu(x - d) = \min\big(\nu(x_0 - d), m\big), \qquad m = \min_{\sigma \ne 0}\big(g_\sigma/p + \nu(x_\sigma)\big), \tag{33.7}$$
and $m$, if it is finite, is not in $\Delta$.

**Lemma 9.33.27 (the class series).** Assume (H0). Let $\rho \in R$. Then $\operatorname{dist}(W_\rho, L_\Delta) = g_\rho/p$. This value is not in $\Delta$, and it is not attained. For $t \in L_\Delta^\times$ and $e \in \Gamma_0$, $\operatorname{dist}(tu^eW_\rho, L_\Delta) = \nu(t) + e + g_\rho/p$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. For $p = 2$ and $\delta_n = \lambda^n$ it is Proposition 9.21.7, part 3.

This statement is not in Lean.

*Proof.* The partial sums of $W_\rho$ lie in $K_0$, and their errors have the values $(g_\rho - \delta_n)/p$, which increase to $g_\rho/p$. So the distance is at least $g_\rho/p$. Since $\rho \ne 0$ by (H0), $g_\rho \notin p\Gamma_0$. So $g_\rho/p \notin \Gamma_0$, and $g_\rho/p \notin \Delta$ by Lemma 9.33.1, part 1. Assume $\nu(W_\rho - d) \ge g_\rho/p$ for some $d \in L_\Delta$. The value of $W_\rho - d$ lies in $\Delta$ or is infinite, so $\nu(W_\rho - d) > g_\rho/p$. Then $d$ agrees with $W_\rho$ below $g_\rho/p$, and $g_\rho/p$ is an accumulation point of $\operatorname{supp}(d)$. Now we use Lemma 9.21.6. Its proof uses only that the support of the generator of the base is well ordered with all its accumulation points in the group. Here $\operatorname{supp}(Y)$ has the single accumulation point $0$. So the proof applies to $B_\Delta = K_\Delta(Y)$ for every rank $r$ and every admissible $\Delta$: every accumulation point of the support of an element of $L_\Delta$ lies in $\Delta$. This is a contradiction. The last claim follows from Lemma 9.21.8, part 2. $\square$

**Theorem 9.33.28 ($Y$-degree at most $1$).** Assume (H0) and (H2). Let $\Delta$ be admissible, and let $c \in L_\Delta \setminus L_\Delta^p$ have a $Y$-degree at most $1$. Then there is $d \in L_\Delta$ with $\nu(c^{1/p} - d) \notin \Delta$. So $L_\Delta(c^{1/p})/L_\Delta$ is ramified and not immediate.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them.

This statement is not in Lean.

*Proof.* Write $a_\tau = a_{\tau,0}$ and $n_\tau = a_{\tau,1}$, and let $x = c^{1/p}$. For $\sigma, \rho$ in $\Gamma_0/p\Gamma_0$ put $e(\sigma + \rho, \rho) = (g_{\sigma+\rho} - g_\rho - g_\sigma)/p \in \Gamma_0$. By (33.6),
$$x_\sigma = a_\sigma + \sum_{\rho \in R}n_{\sigma+\rho}u^{e(\sigma+\rho, \rho)}W_\rho.$$
Put $N_\tau = \nu(n_\tau) + g_\tau/p$, with $N_\tau = \infty$ if $n_\tau = 0$. By Lemma 9.33.27 the term of $\rho$ has the distance $N_{\sigma+\rho} - g_\sigma/p$ to $L_\Delta$, if $n_{\sigma+\rho} \ne 0$. This distance lies in the coset $(g_{\sigma+\rho} - g_\sigma)/p + \Delta$. For fixed $\sigma$ these cosets are pairwise different for different $\rho$, and none of them is $\Delta$, since $\sigma + \rho \ne \sigma$ (Lemma 9.33.1, part 2, and $\rho \ne 0$ by (H0)). By Lemma 9.21.8, parts 1 and 2, and induction on the number of nonzero terms,
$$\operatorname{dist}(x_\sigma, L_\Delta) = E_\sigma - g_\sigma/p, \qquad E_\sigma = \min_{\rho \in R}N_{\sigma+\rho},$$
whenever $E_\sigma$ is finite, and this number is not in $\Delta$.

Case 1: some $n_\tau \ne 0$. Let $\tau^*$ minimize $N_\tau$. By (H2) there is $\rho \in R$ with $\rho \ne \tau^*$. Put $\sigma = \tau^* - \rho \ne 0$. Then $E_\sigma \le N_{\tau^*}$ is finite. By Lemma 9.21.8, part 3, $x_\sigma \ne 0$ and $\nu(x_\sigma) < E_\sigma - g_\sigma/p$. So $m \le g_\sigma/p + \nu(x_\sigma) < E_\sigma \le N_{\tau^*}$. On the other hand every term of $x_0 - a_0$ has a distance at least $N_{\tau^*}$, so $\operatorname{dist}(x_0, L_\Delta) \ge N_{\tau^*} > m$. Choose $d \in L_\Delta$ with $\nu(x_0 - d) > m$. By (33.7), $\nu(x - d) = m$, which is not in $\Delta$.

Case 2: all $n_\tau = 0$. Then $x = \sum_\tau a_\tau u^{g_\tau/p}$, $x_0 = a_0$, and $\nu(x - a_0) = m$. If $m = \infty$, then $x = a_0$ and $c \in L_\Delta^p$, which is excluded. So $m$ is finite and not in $\Delta$.

In both cases the value group of $L_\Delta(x)$ contains $m \notin \Delta$. $\square$

**Theorem 9.33.29 (no immediate purely inseparable extension for $p = 2$).** Let $p = 2$, and assume (H0) and (H2). Then for every admissible $\Delta$ and every $c \in L_\Delta \setminus L_\Delta^2$ there is $d \in L_\Delta$ with $\nu(c^{1/2} - d) \notin \Delta$. So no $L_\Delta$ has a proper immediate purely inseparable algebraic extension.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. No (H1), (SEP) or (T) is needed. For $\delta_n = \lambda^n$ and $r = 2$ it is Theorem 9.21.9.

This statement is not in Lean.

*Proof.* For $p = 2$ every $c$ has a $Y$-degree at most $1$, so Theorem 9.33.28 gives the first claim. Let $F/L_\Delta$ be a proper purely inseparable algebraic extension. Take $y \in F$ outside $L_\Delta$, and $r$ least with $y^{2^r} \in L_\Delta$. Then $x = y^{2^{r-1}} \in F$, and $c = x^2 \in L_\Delta \setminus L_\Delta^2$. By the first claim the value group of $F$ contains a value not in $\Delta$. So $F/L_\Delta$ is not immediate. $\square$

This reduction is simpler than Step 5 of the proof of Theorem 9.21.9. With Lemma 9.33.27 it gives a second proof of Theorem 9.21.9 and of Lemma 9.21.6 for every series $Y$ with (H0) and (H2), in every rank.

**Proposition 9.33.30 ((H2) is necessary).** Assume $R = \{\rho_0\}$ has one element. Here $\rho_0 = 0$ is allowed. Put $Z = W_{\rho_0}$. Then $Z \in H$, $Z^p = u^{g_{\rho_0}}Y$, and $Z \notin L_\Delta$ for every admissible $\Delta$. So $L_\Delta(Z)/L_\Delta$ is an immediate purely inseparable extension of degree $p$, and $L$ is not algebraically maximal. If $\rho_0 \ne 0$, then $Z$ is not in the completion of $L$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. Only the normalization is used.

Lean: only parts of the case $\rho_0 = 0$ are in Lean (tamnd/singularity-lean#1046). `Singularity.T5RegimeANonempty.rootSeries_pow` gives $Z^p = Y$, with the coefficients of $Y$ written as $c_n = a_n^p$. `Singularity.T5RegimeANonempty.irreducible_and_finrank_of_pow_mem` gives that $X^p - Y$ is irreducible over every subfield $L'$ that contains $Y$ and not $Z$, and that $[L'(Z) : L'] = p$. The claim $Z \notin L_\Delta$, the immediacy of $L_\Delta(Z)/L_\Delta$ and the case $\rho_0 \ne 0$ are not in Lean.

*Proof.* By the normalization $Y = Y_{\rho_0} = u^{-g_{\rho_0}}W_{\rho_0}^p$, so $Z^p = u^{g_{\rho_0}}Y$. The element $u^{g_{\rho_0}}Y$ is a monomial of the $p$-basis of $L_\Delta$ different from $1$: $g_{\rho_0} = \sum_j\tau_jg_j$ with $\tau \in \{0, \dots, p - 1\}^r$, times $Y^1$. So it is not in $L_\Delta^p$, and $Z \notin L_\Delta$. The field $L_\Delta(Z)$ lies in $H_\Delta$, so it has the value group $\Delta$ and the residue field $k$. So it is immediate over $L_\Delta$. If $\rho_0 \ne 0$, then $\operatorname{supp}(Z)$ has the accumulation point $g_{\rho_0}/p$, which is not in $\Gamma_0$. Every element of the completion of $L$ has all accumulation points of its support in $\Gamma_0$, by Lemma 9.21.6 in the general form of the proof of Lemma 9.33.27. $\square$

**Example 9.33.31 (one recurring class).** (1) Let $p = 2$ and $\delta_n = \lambda^{2n}$. Then $R = \{[1]\}$, $g_{\rho_0} = 1$, and $Z = \sum_nu^{(1 - \lambda^{2n})/2}$ is the element $P'$ of Example 9.31.12. Its support accumulates at $\frac12$. The exponents $(1 - \lambda^{2n})/2$ are $-1 + \sqrt2$, $-8 + 6\sqrt2$, $-49 + 35\sqrt2$, $-288 + 204\sqrt2$ for $n = 1$ to $4$.

(2) Let $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\delta_n = \lambda^{8n} = (577 - 408\sqrt2)^n$. Then $\lambda^8 \equiv 1$ modulo $3\Gamma_0$, so every $\delta_n$ lies in the class $[1]$, and $R = \{[1]\}$. So $Z = \sum_nu^{(1 - \lambda^{8n})/3}$ satisfies $Z^3 = u_1Y$, and $L_\Delta(Z)/L_\Delta$ is an immediate purely inseparable extension of degree $3$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them.

This statement is not in Lean.

The defect $L_\Delta(Z)/L_\Delta$ of Proposition 9.33.30 is purely inseparable. It also produces a separable defect. Over $L = h(B)$, an Artin-Schreier root $\theta$ with $\varphi(\theta) = t^pu^{g_{\rho_0}}Y$, for a monomial $t$ of low enough value, gives a proper immediate Artin-Schreier extension $L(\theta)/L$ (Theorem 9.44.2 and Corollary 9.44.3). For the two sequences of Example 9.33.31 it is $\theta^2 - \theta = u^{-1}Y$ and $\theta^3 - \theta = u^{-2}Y$ (Example 9.44.4). So the defect of $L$ over a one-class base does not come from $L(Z)$ alone.

**Proposition 9.33.32 (roots inside $H_\Delta$).** Assume (T). Let $\Delta$ be admissible. If $x \in H_\Delta$ and $x^p \in L_\Delta$, then $x \in L_\Delta$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them.

This statement is not in Lean.

*Proof.* Let $c = x^p$, and assume $c \notin L_\Delta^p$. Let $\psi$ be as in (T). Put $m = [\Delta : \Gamma_0]$. Since $m$ is prime to $p$, it is invertible in $\mathbb{F}_p$, and $\psi(z) = m^{-1}\psi(mz)$ extends $\psi$ to an additive map $\Delta \to \mathbb{F}_p$. Define
$$\vartheta\Big(\sum_ga_gu^g\Big) = \sum_g\psi(g)a_gu^g \quad \text{on } H_\Delta.$$
Since $\psi(g' + g'') = \psi(g') + \psi(g'')$, the product formula for Hahn series shows that $\vartheta$ is a $k$-linear derivation of $H_\Delta$. It kills every series with support in $p\Delta$. In particular $\vartheta(c) = 0$, because $\operatorname{supp}(c) = p\operatorname{supp}(x)$.

Let $d_1, \dots, d_r, d_Y$ be the derivations of $L_\Delta$ dual to the $p$-basis $\{u^{g_1}, \dots, u^{g_r}, Y\}$. They exist on the rational function field $B$ and extend uniquely to the separable algebraic extension $L_\Delta$. Consider the two derivations $L_\Delta \to H_\Delta$
$$\vartheta|_{L_\Delta} \quad \text{and} \quad \vartheta' = \sum_j\psi(g_j)u^{g_j}d_j - Y_\psi d_Y.$$
They agree on $k$ (both are $0$), on each $u^{g_j}$ (both give $\psi(g_j)u^{g_j}$), and on $Y$, since $\vartheta(Y) = \sum_n\psi(-\delta_n)c_nu^{-\delta_n} = -Y_\psi$. So they agree on $B$. By the uniqueness of extensions of derivations along separable algebraic extensions, they agree on $L_\Delta$. The argument so far used no property of $\psi$. So for every $\psi' \in \operatorname{Hom}(\Gamma_0, \mathbb{F}_p)$,
$$\sum_j\psi'(g_j)u^{g_j}d_j(c) = Y_{\psi'}d_Y(c).$$
If $d_Y(c) = 0$, take for $\psi'$ the dual basis of $(g_j)$. Then $d_j(c) = 0$ for all $j$. For a field with a finite $p$-basis, the $p$-th powers are the common kernel of the dual derivations. So $c \in L_\Delta^p$, which is excluded. So $d_Y(c) \ne 0$, and
$$Y_\psi = \frac{\sum_j\psi(g_j)u^{g_j}d_j(c)}{d_Y(c)} \in L_\Delta.$$
Then $Y_\psi$ is algebraic over $B$, against (T). $\square$

**Corollary 9.33.33 (relative algebraic closedness).** Assume (H1'), (H2), (SEP) and (T). Then $L$ is relatively algebraically closed in $H$: $H \cap B^{ac} = L$. In particular every $b \in H$ that is algebraic over $B$ lies in the closure of $B$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. Section 9.41 removes the hypothesis (T) (Corollary 9.41.5, part 3).

This statement is not in Lean.

*Proof.* Let $y \in H$ be algebraic over $L$, and let $L_s$ be the separable closure of $L$ in $L(y)$. Then $L_s \subseteq H$ is separable over $L$, so $L_s = L$ by Corollary 9.33.25 and Theorem 9.33.18. So $y$ is purely inseparable over $L$. Let $r$ be least with $y^{p^r} \in L$. If $r \ge 1$, put $x = y^{p^{r-1}} \in H$. Then $x^p \in L$, and Proposition 9.33.32 with $\Delta = \Gamma_0$ gives $x \in L$, against the choice of $r$. So $r = 0$ and $y \in L$. The last claim follows from Lemma 3.57.1. $\square$

**Remark 9.33.34 (Case B is open).** Let $p \ge 3$, and let $F = L_\Delta(x)$ be an immediate purely inseparable extension of degree $p$, with $x^p = c$. Under (T), Proposition 9.33.32 says that $x \notin H_\Delta$: some component $x_\sigma$ with $\sigma \ne 0$ in (33.7) is not $0$. Immediacy then forces $\operatorname{dist}(x_0, L_\Delta) \le m$, since otherwise (33.7) gives a value outside $\Delta$. Theorem 9.33.28 shows that this cannot happen when $c$ has a $Y$-degree at most $1$, and Theorem 9.33.29 is this case for $p = 2$. For a $Y$-degree $l \ge 2$ the components $x_\sigma$ contain the products $W_{\rho_1}\cdots W_{\rho_l}$ from the powers of $Y^{1/p}$ in (33.6), shifted into the coset of $(g_\tau - g_{\rho_1} - \cdots - g_{\rho_l})/p$. Two things break. First, Lemma 9.33.27 does not give the distance of a product $W_\rho W_{\rho'}$ to $L_\Delta$: its support has the accumulation points $g_\rho/p + (g_{\rho'} - \delta_n)/p$ for all $n$, and it is not clear that the first of them is the distance. Second, terms with different $l$ can land in the same coset, $\sigma = \tau - \rho = \tau' - \rho_1 - \rho_2$, with the same distance. So a coset argument does not exclude cancellations between them. We call this *Case B*: $p \ge 3$, $c$ of $Y$-degree at least $2$, and $x \notin H_\Delta$. It is open. Such an $F$ would be an immediate extension of $L_\Delta$ that does not embed into $H_\Delta$ over $L_\Delta$. Kaplansky's uniqueness of maximal immediate extensions does not exclude it, because its hypothesis fails: $\Delta$ is not $p$-divisible.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. The case it describes was open here. Section 9.41 settles it under (H0) and (H2), for every prime (Theorem 9.41.4).

This statement is not in Lean.

**Remark 9.33.35 (the class $0$ recurs).** Assume $0 \in R$ and $|R| \ge 2$. Then $Y_0 = W_0^p$ with $W_0 = \sum_{[\delta_n] = 0}c_n^{1/p}u^{-\delta_n/p} \in H$. If $Y_0$ is algebraic over $L$ and not in $L$, then $L(Y_0)/L$ is a proper immediate algebraic extension. If $Y_0$ is in $L$ but not in $L^p$, then $L(W_0)/L$ is one, and it is purely inseparable. If $Y_0$ is transcendental over $L$, as (AI) would predict, $W_0$ gives nothing. Under (T), Proposition 9.33.32 excludes the middle case, and Theorem 9.41.13 excludes it when $|R| \ge 3$. Section 9.57 decides which case occurs in several cases. The first case occurs for the bases of Theorem 9.57.7, part 5, for example Example 9.57.8. The third case occurs under the condition (GEN) on the coefficients (Corollary 9.57.6). The middle case is open only for $R = \{0, \rho_1\}$ with $D(W_0) > 0$, and there the inseparable half fails (Proposition 9.57.3). Lemma 9.33.10 needs (H0), and the Artin-Schreier half fails for some bases (Theorem 9.57.7). Under (GEN) it holds (Theorem 9.57.2).

Status: a result of this project from the second referee report on the round 26 research notes. It replaces a paragraph of the notes that the report rejects.

This statement is not in Lean.

### Part E. The main theorems and the examples

The two halves combine. For $p = 2$ they give algebraic maximality. For $p \ge 3$ they give the Artin-Schreier half and reduce the rest to Case B.

**Theorem 9.33.36 (algebraic maximality for $p = 2$).** Let $p = 2$, and let $(\delta_n)$ satisfy (H0), (H2) and (SEP). Let $c_n \in k^\times$ be arbitrary, and put $Y = \sum_nc_nu^{-\delta_n}$. Then $Y$ is transcendental over $K_0$, and $L = h(K_0(Y))$ is algebraically maximal. Moreover $L$ is relatively algebraically closed in $H$, and every element of $H$ that is algebraic over $K_0(Y)$ lies in the closure of $K_0(Y)$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them.

This statement is not in Lean.

*Proof.* $Y$ is transcendental by Lemma 9.33.6, part 1. For $p = 2$, (H1') is (H0). So Theorem 9.33.18 gives the removal lemma for every admissible $\Delta$. By Theorem 9.33.29 no $L_\Delta$ has a proper immediate purely inseparable extension. Theorem 9.33.24 gives the rest. $\square$

Three remarks. (1) For $r = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\delta_n = \lambda^n$ and $c_n = 1$ this is Corollary 9.31.7, with a second proof of the inseparable half: Theorem 9.33.29 replaces Theorem 9.21.9, and both rest on Lemma 9.21.8. (2) The coefficients $c_n$ enter the proofs only through $c_n \ne 0$. So the theorem holds for all $(c_n)$ at once. (3) The hypotheses concern the sequence only. (H0) and (H2) concern its classes modulo $2\Gamma_0$, and (SEP) concerns its additive relations.

**Theorem 9.33.37 (general $p$).** Let $p$ be a prime, let $(\delta_n)$ satisfy (H1'), (H2) and (SEP), and let $c_n \in k^\times$ be arbitrary.

1. For every admissible $\Delta$, $\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.
2. $L$ is relatively separably algebraically closed in $H$, and $L$ has no immediate Artin-Schreier extension inside $H$.
3. If (T) also holds, then $L$ is relatively algebraically closed in $H$.
4. $L$ is algebraically maximal if no $L_\Delta$ has a proper immediate purely inseparable extension. If such an extension $L_\Delta(x)$ exists, then every generator $x$ with $x^p$ in $L_\Delta$ has $c = x^p$ of $Y$-degree at least $2$ (Theorem 9.33.28), and, under (T), $x$ is not in $H_\Delta$ (Proposition 9.33.32).
5. If $|R| = 1$, then $L$ is not algebraically maximal. This holds for every $p$ and needs none of the hypotheses.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them, with the wording of the first report for item 4. The remaining case of item 4 is Case B of Remark 9.33.34. Section 9.41 settles it (Theorem 9.41.4), so $L$ is algebraically maximal, and item 3 holds without (T) (Corollary 9.41.5, part 3).

This statement is not in Lean.

*Proof.* Item 1 is Theorem 9.33.18. Item 2 is Corollary 9.33.25. Item 3 is Corollary 9.33.33. Item 4 is Theorem 9.33.24 together with Theorem 9.33.28 and Proposition 9.33.32, since a subextension of an immediate extension is immediate. Item 5 is Proposition 9.33.30. $\square$

**Example 9.33.38 (eight sequences).** In each example $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt d$ with the basis $g_1 = 1$, $g_2 = \sqrt d$, and $\delta_n = \beta^n$ with $\beta \in (0, 1)$ a quadratic unit. So $1/\beta$ is a Pisot unit, and (SEP) holds by Lemma 9.33.5. Classes are written in coordinates with respect to $1, \sqrt d$. "Maximal" means algebraically maximal.

| Example | $\beta$ | $p$ | $R$ | Result |
|---|---|---|---|---|
| E1 | $\sqrt2 - 1$ | $2$ | $(1,0)$, $(1,1)$ | all hypotheses hold; maximal; the Test 2 base |
| E2 | $3 - 2\sqrt2$ | $2$ | $(1,0)$ | (H2) fails; not maximal |
| E3 | $2 - \sqrt3$ | $2$ | $(1,0)$, $(0,1)$ | (H1) with $\chi = (1,1)$; maximal; new |
| E4 | $2 - \sqrt3$ | $3$ | the six classes with a nonzero first coordinate | (H1') fails: $(1,0) + (2,0) = 0$ |
| E5 | $7 - 4\sqrt3$ | $3$ | $(1,0)$, $(1,1)$, $(1,2)$ | (H1) with $\chi$ the first coordinate; maximal (Corollary 9.41.5); (T) not known |
| E6 | $\sqrt2 - 1$ | $3$ | the eight nonzero classes | (H1') fails: $(0,1) + (0,2) = 0$ |
| E7 | $3 - 2\sqrt2$ | $3$ | $(0,1)$, $(0,2)$, $(1,0)$, $(2,0)$ | (H1') fails |
| E8 | $577 - 408\sqrt2$ | $3$ | $(1,0)$ | (H2) fails; not maximal |

The units have the norms $-1$, $1$, $1$, $1$, $1$ in the order $\sqrt2 - 1$, $3 - 2\sqrt2$, $2 - \sqrt3$, $7 - 4\sqrt3$, $577 - 408\sqrt2$. For E1 and E3, Theorem 9.33.36 applies. For E2 and E8, Proposition 9.33.30 applies. For E5, items 1, 2 and 4 of Theorem 9.33.37 apply. For E4, E6 and E7 the theorems of this section give nothing. For E6 the weight lemma itself fails (Example 9.33.4). Section 9.41 shows that E5 is maximal (Corollary 9.41.5, part 3), and that E4, E6 and E7 have the inseparable half (Corollary 9.41.5, part 1, and Proposition 9.41.14). Section 9.44 proves the removal lemma for E4, E6 and E7 in $Y$-degree at most $4$ (Theorem 9.44.16 and Proposition 9.44.17), and it shows that the weight inequality of Lemma 9.33.3 fails for them in higher weights (Proposition 9.44.18).

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. Both the notes and the referee reports compute the classes with exact arithmetic.

This statement is not in Lean.

*Proof.* Each class sequence is periodic, because $\beta$ is a unit and $(\mathbb{Z}[\sqrt d]/p)^\times$ is finite. So $R$ is the set of classes of $\beta^n$ over one period. For E3, $\beta = 2 - \sqrt3 \equiv \sqrt3$ and $\beta^2 = 7 - 4\sqrt3 \equiv 1$ modulo $2$, so the classes alternate between $(0,1)$ and $(1,0)$ (Exercise 1). For E5, $\beta = 7 - 4\sqrt3 \equiv 1 + 2\sqrt3$ modulo $3$, and the powers of $1 + 2\sqrt3$ modulo $3$ are $1 + 2\sqrt3$, $1 + \sqrt3$, $1$, with period $3$. For E2, $3 - 2\sqrt2 \equiv 1$ modulo $2$. For E8, $577 - 408\sqrt2 \equiv 1$ modulo $3$. The other cases are similar finite computations. (H1) for E3: $\chi(a, b) = a + b$ is $1$ on both classes. (H1) for E5: the first coordinate is $1$ on all three classes. The witnesses for E4, E6 and E7 are sums of two recurring classes that are $0$. $\square$

The example $\lambda^{2n}$ (E2) satisfies (H0), (H1), (H1') and (SEP), and it fails exactly (H2). Every theorem of this section whose conclusion fails for E2 assumes (H2). Theorem 9.33.18 need not fail for E2, and we do not claim that it fails. What fails for E2 is the method, by Example 9.33.13. Theorem 9.33.28 uses (H2) at one place, the choice of $\rho \ne \tau^*$. For E2 and $c = u_1Y$ the only nonzero component is $x_0 = Z$, and $x \in H$.

### Part F. Regime (A) for a general base

Section 9.20 reduces the Test 2 family to one question: is regime (A) empty? Proposition 9.20.24 answers it by a property of the henselization $h(B)$. That proof never uses the special element $\vartheta^\circ$, and it never uses $p = 2$. This part states the criterion for every base of the form $K_0(\eta)$ and every $p$, and applies it to the bases of this section.

**Definition 9.33.39 (regime (A) for a base).** Let $\eta \in H$ be transcendental over $K_0$, and put $B_\eta = K_0(\eta)$. We say that *regime (A) for $B_\eta$ is not empty* if some $z \in H$ with $\nu(z) > 0$, transcendental over $B_\eta$, is of algebraic type over $B_\eta$ and not dense over $B_\eta$. Such an element $z$ is a *member* of regime (A) for $B_\eta$.

Status: a definition of this project from the round 26 research notes. It is Definition 9.20.1 with $B_\eta$ in place of $K_0(\vartheta^\circ)$.

This statement is not in Lean.

For $\eta = \vartheta^\circ$ this is regime (A) of Definition 9.20.1. For $\eta = Y$ we have $B_Y = B$.

**Proposition 9.33.40 (the criterion for every base and every $p$).** Let $k$ be an algebraically closed field of characteristic $p$, let $\eta \in H$ be transcendental over $K_0$, and put $B_\eta = K_0(\eta)$. These statements are equivalent.

1. Regime (A) for $B_\eta$ is not empty.
2. There is $\beta \in B_\eta^{ac}$ such that $\nu(\beta - h(B_\eta))$ is bounded above and has no largest element.
3. $h(B_\eta)$ has a proper immediate algebraic extension in $\mathbb{M}$ that is not contained in the completion of $h(B_\eta)$.

In particular regime (A) for $B_\eta$ is empty if $h(B_\eta)$ is algebraically maximal. It is not empty if $h(B_\eta)$ has a proper immediate separable algebraic extension, and it is not empty if $h(B_\eta)$ has a proper immediate purely inseparable extension that is not contained in its completion.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them, with the notation repair of the second report for the element $x$.

This statement is not in Lean.

*Proof.* We follow the proofs of Propositions 9.20.23 and 9.20.24 and check each input. Lemma 9.20.2, part 6, holds for every field $L$ with $K_0 \subseteq L \subseteq H$: its proof uses only that $K_0$ contains a monomial $u^g$ of each value $g \in \Gamma_0$, and the same holds for an algebraically closed field between $K_+ = k_+(u^{g_1}, \dots, u^{g_r})$ and $\mathbb{M}_+$. Lemma 3.57.1, Lemmas 3.58.3 to 3.58.5, Lemma 9.6.1 and Lemma 9.2.2, part 1, are stated for any valued field of rank one, or for any algebraically closed one, and none of them uses the characteristic.

(1) implies (2). Let $z$ be a member, and put $\Lambda = \operatorname{dist}(z, B_\eta) < \infty$. By Lemma 9.20.2, part 6, the supremum is not attained, and $\Lambda > \nu(z - 0) = \nu(z)$. The type of $z$ is not transcendental, so Lemma 9.6.1, part 2, gives $b \in B_\eta^{ac}$ with $\nu(z - b) \ge \Lambda$. By Lemma 3.57.1, $h(B_\eta) \subseteq H$ lies in the closure of $B_\eta$, so $\operatorname{dist}(z, h(B_\eta)) = \Lambda$. Since $z \notin h(B_\eta)$, Lemma 9.20.2, part 6, with $L = h(B_\eta)$ shows that this supremum is not attained. So for $c \in h(B_\eta)$ we have $\nu(z - c) < \Lambda \le \nu(z - b)$, and hence $\nu(b - c) = \nu(z - c)$. So $\beta = b$ satisfies (2), with the bound $\Lambda$.

(2) implies (3). Let $\Lambda$ be the supremum of $\nu(\beta - h(B_\eta))$, and choose $c_n \in h(B_\eta)$ with values $\gamma_n = \nu(\beta - c_n)$ that increase strictly to $\Lambda$. Then $(c_n)$ is a pCs with the limit $\beta$ and with no limit in $h(B_\eta)$: a limit $c$ would have $\nu(\beta - c) \ge \Lambda$, a largest element. It is of algebraic type over $h(B_\eta)$, since otherwise Lemma 3.58.3, part 3, would make $\beta$ transcendental. Theorem 3 of [Kap42] gives an immediate algebraic extension $h(B_\eta)(\beta')$ with $\beta'$ a limit of $(c_n)$. The field $h(B_\eta)$ is henselian, so every embedding of this extension into the algebraically closed field $\mathbb{M}$ preserves the valuation, and we may take $\beta' \in \mathbb{M}$. If $\beta'$ were in the completion, some $c \in h(B_\eta)$ would have $\nu(\beta' - c) > \Lambda$, and $c$ would be a limit of $(c_n)$.

(3) implies (2). Take $\beta$ in the extension and not in the completion. The extension $h(B_\eta)(\beta)/h(B_\eta)$ is immediate, so $\nu(\beta - h(B_\eta))$ has no largest element (Lemma 9.2.2, part 1). It is bounded above, because $\beta$ is not in the completion.

(2) implies (1). Step 1. Take $(c_n)$ and $\Lambda$ as above. By Lemma 3.57.1 choose $c'_n \in B_\eta$ with $\nu(c_n - c'_n) > \gamma_{n+1}$. Then $(c'_n)$ is a pCs in $B_\eta$ with the same values and the same limits, so it has no limit in $h(B_\eta)$. By Lemma 3.58.5, part 3, it is of algebraic type over $B_\eta$.

Step 2. The element $0$ is not a limit, so $\nu(c'_n)$ is eventually equal to some $\varepsilon$, and every limit has the value $\varepsilon$. Choose a monomial $\mu \in K_0$ with $\nu(\mu) > -\varepsilon$. The pCs $(\mu c'_n)$ in $B_\eta$ has values that increase to $\Lambda' = \nu(\mu) + \Lambda$, its limits have the value $\nu(\mu) + \varepsilon > 0$, none of them lies in $B_\eta$, and it is of algebraic type over $B_\eta$.

Step 3. The field $H$ is maximally complete [Kap42], so $(\mu c'_n)$ has a limit $z' \in H$. Choose an integer $N$ with $Ng_1 > \Lambda'$ and an element $x \in u^{Ng_1}k[[u^{g_1}]]$ that is transcendental over $B_\eta(z')$. Such an $x$ exists by the paragraph after this proof. Put $z = z' + x$. Then $\nu(z - z') \ge Ng_1 > \Lambda'$, so $z$ is a limit. If $z$ were algebraic over $B_\eta$, then $x$ would be algebraic over $B_\eta(z')$.

Step 4. So $z \in H$ is transcendental over $B_\eta$, and $\nu(z) = \nu(\mu) + \varepsilon > 0$. An element $c \in B_\eta$ with $\nu(z - c) \ge \Lambda'$ would be a limit in $B_\eta$. So the values $\nu(\mu) + \gamma_n$ are cofinal in $\nu(z - B_\eta)$, $\operatorname{dist}(z, B_\eta) = \Lambda' < \infty$, and $z$ is not dense. If the type of $z$ were transcendental, Lemma 3.58.4, part 2, would make the cofinal pCs $(\mu c'_n)$ of transcendental type. So the type is not transcendental. Since $B_\eta(z) \subseteq H$ is immediate over $B_\eta$, it is algebraic.

For the last two sentences: if $h(B_\eta)$ is algebraically maximal, then (3) fails. A henselian field of rank one is separably closed in its completion [Kuh-book], so a proper immediate separable algebraic extension gives (3). A proper immediate purely inseparable extension that is not in the completion gives (3) directly. $\square$

The element $x$ of Step 3 exists. The argument is the one after Proposition 9.20.24, with $\overline{\mathbb{F}}_p$ in place of $\overline{\mathbb{F}}_2$ and $u^{g_1}$ in place of $u_1$. The field $\overline{\mathbb{F}}_p((t))$ is uncountable, and a field of finite transcendence degree over the countable field $\overline{\mathbb{F}}_p$ is countable. So for each $m$ there are $f_1, \dots, f_m \in \overline{\mathbb{F}}_p((t))$ that are algebraically independent over $\overline{\mathbb{F}}_p$, and the coefficient argument there shows that they stay independent over $k$. So $k((t))$ has infinite transcendence degree over $k$. The field $k((u^{g_1}))$ lies in $H$, and it is generated over $k(u^{g_1})$ by $u^{Ng_1}k[[u^{g_1}]]$. The field $B_\eta(z')$ has finite transcendence degree over $k$. So some $x \in u^{Ng_1}k[[u^{g_1}]]$ is transcendental over $B_\eta(z')$.

The proof that (3) implies (1) never uses separability. Proposition 9.20.24 names only the separable case in its last sentence. That sentence is a sufficient condition, and purely inseparable immediate extensions outside the completion count as well. This is what the next corollary uses.

**Corollary 9.33.41 (where regime (A) is empty, and where it is not).**

1. Let $p = 2$, and let $(\delta_n)$ satisfy (H0), (H2) and (SEP). Then regime (A) for $B = K_0(Y)$ is empty.
2. Let $p$ be any prime, and let $R = \{\rho_0\}$ with $\rho_0 \ne 0$. Put $Z = W_{\rho_0}$, so that $Z^p = u^{g_{\rho_0}}Y$. Let $\mu \in K_0$ be a monomial with $\nu(\mu Z) > 0$, put $\Lambda' = \nu(\mu) + g_{\rho_0}/p$, and let $x \in u^{Ng_1}k[[u^{g_1}]]$ with $Ng_1 > \Lambda'$ be transcendental over $B(Z)$. Then $z = \mu Z + x$ is a member of regime (A) for $B$, with $\operatorname{dist}(z, B) = \Lambda'$.

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. Part 2 has the direct proof of the second referee report.

This statement is not in Lean. The distance statements of part 2 are in Lean only for $\rho_0 = 0$, in the form of Proposition 9.33.42 (see there).

*Proof.* (1) By Theorem 9.33.36, $L = h(B)$ is algebraically maximal. Proposition 9.33.40 gives the claim.

(2) Such an $x$ exists by the paragraph after Proposition 9.33.40, since $B(Z)$ has finite transcendence degree over $k$. The partial sums $s_n$ of $\mu Z$ lie in $K_0$, and
$$\nu(\mu Z - s_n) = \nu(\mu) + \frac{g_{\rho_0} - \delta_{n+1}}p,$$
which increases strictly to $\Lambda'$. Since $\rho_0 \ne 0$, $g_{\rho_0} \notin p\Gamma_0$, so $\Lambda' \notin \Gamma_0$. Let $c \in h(B)$ with $\nu(\mu Z - c) \ge \Lambda'$. The value of $\mu Z - c \in H$ lies in $\Gamma_0$ or is infinite, so $\nu(\mu Z - c) > \Lambda'$. Then $c$ agrees with $\mu Z$ below $\Lambda'$, and $\Lambda'$ is an accumulation point of $\operatorname{supp}(c)$. This contradicts Lemma 9.21.6 in the general form of the proof of Lemma 9.33.27. So $\operatorname{dist}(\mu Z, h(B)) = \Lambda'$, and it is not attained. Now $\nu(x) \ge Ng_1 > \Lambda'$, so $\nu(z - c) = \nu(\mu Z - c)$ for every $c \in B$. So $\operatorname{dist}(z, B) = \Lambda'$, $z$ is not dense, and $\nu(z) = \nu(\mu Z) > 0$. The elements $z$ and $\mu Z$ have the same approximation type over $B$. The element $\mu Z$ is algebraic over $B$, since $(\mu Z)^p = \mu^pu^{g_{\rho_0}}Y \in B$. If its type were transcendental, Lemma 3.58.4, parts 2 and 3, would make $\mu Z$ transcendental over $B$. So the type of $z$ is not transcendental. Since $B(z) \subseteq H$ is immediate over $B$, the type is algebraic. Finally, $z$ is transcendental over $B$: otherwise $x = z - \mu Z$ would be algebraic over $B(Z)$. $\square$

Part 2 is the route of Proposition 9.33.40 made explicit: by Proposition 9.33.30, $L(Z)/L$ is a proper immediate purely inseparable extension, and $Z$ is not in the completion of $L$. It applies to $\delta_n = \lambda^{2n}$ with $p = 2$ and to $\delta_n = \lambda^{8n}$ with $p = 3$ (Example 9.33.31).

For $\delta_n = \lambda^{2n}$ and $p = 2$ one can take $\mu = 1$. Then $Z = P'$ of Example 9.31.12, $\nu(P') = (1 - \lambda^2)/2 = \sqrt2 - 1 > 0$, and $\Lambda' = \frac12$. The pair $(Y', z)$ with $Y' = \sum_nu^{-\lambda^{2n}}$ is then a datum of Hahn type in the sense of Definition 9.33.45 below, and its field $F = K_0(\varphi(Y'), Y' + z)$ gives data of T5-R that lie neither in cell 1 nor in cell 2, by Lemma 9.33.47. With $\mu = u_1$ instead, the values $\nu(u_1Z - s_n) = 1 + (1 - \lambda^{2(n+1)})/2$ for $n = 1, 2, 3, 4$ are
$$-7 + 6\sqrt2, \quad -48 + 35\sqrt2, \quad -287 + 204\sqrt2, \quad -1680 + 1189\sqrt2,$$
and they increase to $\Lambda' = \frac32$, which is not in $\mathbb{Z} + \mathbb{Z}\sqrt2$ (Exercise 6).

The class $0$ is excluded in part 2. If $R = \{0\}$, then $Z = W_0 = \sum_nc_n^{1/p}u^{-\delta_n/p}$ lies in $H$, and $L(Z)/L$ is immediate by Proposition 9.33.30. The question is whether $Z$ lies in the completion of $L$. The next proposition answers it when the sequence has a finite depth in the powers of $p$.

**Proposition 9.33.42 (one recurring class $0$, finite $p$-depth).** Let $R = \{0\}$. Let $a \ge 1$ be the largest integer such that all but finitely many $\delta_n$ lie in $p^a\Gamma_0$, and assume that $a$ is finite: infinitely many $\delta_n$ are not in $p^{a+1}\Gamma_0$. Put $Z = Y^{1/p} = \sum_nc_n^{1/p}u^{-\delta_n/p} \in H$. Then $Z$ is not in the completion of $L$. So $L(Z)/L$ is a proper immediate purely inseparable extension that is not in the completion, and regime (A) for $B$ is not empty. Its members include the elements $z = \mu Z + x$ of Corollary 9.33.41, part 2, now with $\Lambda' = \nu(\mu) \in \Gamma_0$.

Status: a result of this project from the second referee report on the round 26 research notes. It replaces a case that the notes leave open.

Lean: the claim that $Z$ is not in the completion of $L$ is a case of Corollary 9.37.17. `Singularity.T5HenselInClosure.corollary_9_37_17'` (tamnd/singularity-lean#1051) proves it with no open hypothesis, for $\Gamma_0$ with a finite basis. It applies `Singularity.T5RegimeANonempty.corollary_9_37_17` (tamnd/singularity-lean#1046) to `Singularity.T5HenselInClosure.henselizationInClosure`, which proves the statement `Singularity.T5RegimeANonempty.HenselizationInClosure` (Lemma 3.57.1, part 1). The Lean proof uses Theorem 9.37.16 and not the finite depth. `Singularity.T5RegimeANonempty.not_isInClosure_baseField` proves that $Z$ is not in the completion of $B$, with no open hypothesis. The last paragraph of the proof is `Singularity.T5RegimeANonempty.orderTop_mul_sub_lt`. For $z = \mu Z + x$ with $\nu(x) > \nu(\mu)$, `Singularity.T5RegimeANonempty.regimeA_members` gives $\operatorname{dist}(z, L) = \nu(\mu)$, not attained, from the claim above. The immediacy of $L(Z)/L$ and the claim that $z$ is a member of regime (A) are not in Lean.

*Proof.* By the normalization every $\delta_n$ lies in $p\Gamma_0$, so $Z \in H$. Suppose that some element of the completion of $L$ has a distance greater than $0$ from $Z$. The completion of $L$ is the closure of $B$ (Lemma 3.57.1), and $K_0[Y]$ is dense in $B$ (Lemma 9.33.6, part 3). So there is $P = \sum_{j \le d}a_jY^j$ with $a_j \in K_0$ and $\nu(Z - P) > 0$. Then $P$ has the nonzero coefficient $c_n^{1/p}$ at $-\delta_n/p$ for every $n$.

Let $N'$ be the infinite set of $n$ with $\delta_n \notin p^{a+1}\Gamma_0$. For $n \in N'$ the point $-\delta_n/p$ lies in the support of some $a_jY^j$. So
$$-\frac{\delta_n}p = h - (\delta_{m_1} + \cdots + \delta_{m_j})$$
with $h \in \operatorname{supp}(a_j)$ and indices $m_i = m_i(n)$. Then $h < j\delta_1 \le d\delta_1$. An element of $K_0$ has only finitely many support points below each bound, so only finitely many pairs $(j, h)$ occur, and one pair $(j, h)$ serves an infinite subset $N''$ of $N'$. Pass to a further infinite subset on which each $m_i(n)$ is constant or tends to infinity, and let $T$ be the set of $i$ with $m_i(n) \to \infty$. Letting $n \to \infty$ gives $h = C$, where $C$ is the sum of the constant terms $\delta_{m_i}$. Hence
$$\frac{\delta_n}p = \sum_{i \in T}\delta_{m_i(n)}.$$
The set $T$ is not empty, since $\delta_n \ne 0$. For large $n$ every $\delta_{m_i(n)}$ with $i \in T$ lies in $p^a\Gamma_0$, so $\delta_n \in p^{a+1}\Gamma_0$. This contradicts $n \in N'$. So no element of $L$ has a distance greater than $0$ from $Z$.

For the members, the partial sums of $\mu Z$ have the values $\nu(\mu) - \delta_{n+1}/p$, which increase to $\nu(\mu)$. Let $c \in h(B)$ be a limit of them. Then $\nu(Z - c/\mu) \ge 0$. Subtract the residue of $Z - c/\mu$, which lies in $k \subseteq L$. This gives an element of $L$ with a distance greater than $0$ from $Z$, which was excluded. So the partial sums have no limit in $h(B)$, and $\operatorname{dist}(\mu Z, h(B)) = \nu(\mu)$ is not attained. The rest is the proof of Corollary 9.33.41, part 2. $\square$

In the limit step, $-\delta_n/p \to 0$ and every $\delta_{m_i(n)}$ with $i \in T$ tends to $0$, so the equation becomes $0 = h - C$.

**Example 9.33.43 (the square of the Test 2 series).** Let $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\delta_n = 2\lambda^n$. Write $\lambda^n = A_n + B_n\sqrt2$. Then $A_n$ is odd for every $n$, so $\lambda^n \notin 2\Gamma_0$, and $\delta_n \in 2\Gamma_0 \setminus 4\Gamma_0$. So $R = \{0\}$ and $a = 1$. Here $Y = \sum_nu^{-2\lambda^n} = (\sum_nu^{-\lambda^n})^2$ is the square of the series of the Test 2 base, and $Z = \sum_nu^{-\lambda^n}$. By Proposition 9.33.42, $h(K_0(Z^2))$ is not algebraically maximal, and regime (A) for $K_0(Z^2)$ is not empty.

Status: a result of this project from the second referee report on the round 26 research notes.

This statement is not in Lean.

*Proof.* $A_1 = -1$, and $A_{n+1} = -A_n + 2B_n$, $B_{n+1} = A_n - B_n$, from $\lambda^{n+1} = (\sqrt2 - 1)(A_n + B_n\sqrt2)$. So $A_{n+1} \equiv A_n$ modulo $2$, and every $A_n$ is odd. In characteristic $2$ the square of a series is the series of the squares of its terms. $\square$

If every $\delta_n$ lies in $p^a\Gamma_0$ for every $a$, up to finitely many $n$, the depth is infinite. That case stays open.

**Remark 9.33.44 (Remark 9.31.13 sharpened).** This sharpens the last two sentences of Remark 9.31.13. That remark contrasts the inseparable defect of the bases of Example 9.31.12 with regime (A) of the Test 2 family, which is empty (Corollary 9.31.8). That contrast stands. But if regime (A) is defined for the base $K_0(Y')$ itself, as in Definition 9.33.39, then by Proposition 9.33.40 and Corollary 9.33.41, part 2, the inseparable defect produces members of regime (A) for that base. The two phenomena differ at the level of the extension, which is purely inseparable rather than Artin-Schreier. They do not differ at the level of regime (A).

Status: a result of this project from the round 26 research notes, in the wording of the second referee report on them. The notes said that this corrects Remark 9.31.13. The report shows that the sentence of Remark 9.31.13 is true, and that the note sharpens it.

This statement is not in Lean.

### Part G. Data of Hahn type and cell 3

Section 9.20 proves that a datum of Test 2 type outside regime (A) lies in cell 3 (Corollary 9.20.18). Remark 9.20.16 says that the method should work for other elements in place of $\vartheta^\circ$, and leaves this as a heuristic. This part proves it for $p = 2$ and for every series $Y = \sum_nc_nu^{-\delta_n}$ of this section. No hypothesis on the classes of the $\delta_n$ is needed. The proofs follow Section 9.20 step by step, with the bound $-1$ replaced by $0$. The only new idea is in Lemma 9.33.47. The proof of Lemma 9.20.3 goes through Proposition 3.58.12, part 3, which is special to $\vartheta$. Here a valued automorphism $Y \mapsto Y + 1$ replaces it.

In this part $p = 2$, and $k$ is an algebraically closed field of characteristic $2$. The sequence $(\delta_n)$ and the coefficients $c_n \in k^\times$ are arbitrary, as in the Setting. For an algebraically closed field $k_+ \supseteq k$ we put $\mathbb{M}_+ = k_+((u^G))$ and $K_+ = k_+(u^{g_1}, \dots, u^{g_r})$.

**Definition 9.33.45 (a datum of Hahn type).** A *datum of Hahn type* is a pair $(Y, z)$ with $Y$ as in the Setting and $z \in H$ such that $\nu(z) > 0$ and $z$ is transcendental over $B = K_0(Y)$. For a datum we put
$$t_1 = \varphi(Y), \quad E = K_0(t_1), \quad t_2 = Y + z, \quad U = K_0(t_2), \quad F = K_0(t_1, t_2), \quad \zeta = \varphi(z).$$
The regimes (b0), (b1) and (A) of $z$ over $B$ are as in Definition 9.20.1.

Status: a definition of this project from the round 26 research notes, in the form of the second referee report on them.

This statement is not in Lean.

As in Section 9.20, $\zeta = \varphi(t_2) + t_1 \in F$. For the Test 2 base, $Y = u_1^{-1}w$, and $K_0(Y) = K_0(w)$. A datum of Test 2 type has $\vartheta^\circ$ in place of $Y$. So the two families overlap, but neither contains the other.

**Lemma 9.33.46 (basic facts for $Y$).** Let $(Y, z)$ be a datum of Hahn type, and let $k_+ \supseteq k$ be algebraically closed.

1. $(Y_{\le M})$ is a pCs in $K_+$ of transcendental type over $K_+$. Its values $-\delta_{M+1}$ increase to $0$.
2. Let $\eta_1 \in \mathbb{M}_+$ with $\nu(\eta_1 - Y_{\le M}) = -\delta_{M+1}$ for every $M$. Then $\nu(\eta_1 - c) < 0$ for each $c \in K_+^{ac}$, and $\operatorname{dist}(\eta_1, K_+) = \operatorname{dist}(\eta_1, K_+^{ac}) = 0$.
3. $t_1$ is transcendental over $K_0$, and $\lambda_1 = \operatorname{dist}(t_1, K_0) = 0$.
4. $(x, t_1, t_2)$ with $x = (u^{g_1}, \dots, u^{g_r})$ are data of Target T5 with $m = r$.
5. $Y \in F^h$. So $F^h = h(B(z))$.
6. Lemma 9.20.2, part 6, holds as stated, with $K_+$ in place of $k_+(u_1, u_2)$.

Status: a result of this project from the second referee report on the round 26 research notes. It is Lemma 9.20.2 for $Y$.

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.33.6, part 1, with $k_+$ in place of $k$. The coefficients $c_n$ lie in $k \subseteq k_+$, and that lemma needs only that the field of constants is algebraically closed. It has no hypothesis on the classes.

(2) The element $\eta_1$ is a limit of the pCs of part 1. By Lemma 3.58.4, part 1, the values $-\delta_{M+1}$ are cofinal in $\nu(\eta_1 - K_+)$, and the type of $\eta_1$ over $K_+$ is transcendental. So $\operatorname{dist}(\eta_1, K_+) = 0$, not attained. Lemma 9.6.1, parts 1 and 3, in the algebraically closed field $\mathbb{M}_+$ gives the claims over $K_+^{ac}$.

(3) For $a \in \mathbb{M}$ with $\nu(a) < 0$ we have $\nu(\varphi(a)) = 2\nu(a)$. So $\varphi(Y) - \varphi(Y_{\le M}) = \varphi(Y - Y_{\le M})$ has the value $-2\delta_{M+1}$, which increases to $0$. As in the proof of Lemma 9.20.2, part 3, the sequence $(\varphi(Y_{\le M}))$ is a pCs in $K_0$ of transcendental type with the limit $t_1$. Lemma 3.58.3, part 3, and Lemma 3.58.4, part 1, give the claims.

(4) The $g_j$ are linearly independent over $\mathbb{Q}$, because they form a basis of a free subgroup of $\mathbb{R}$. The fields $E$ and $F$ lie in $H$, so they are immediate over $K_0$. If $t_2$ were algebraic over $E$, then $z = t_2 - Y$ would be algebraic over $E(Y) = B$, which is false. So the conditions of Definition 9.1.1 hold, with $m = r$.

(5) The polynomial $X^2 + X + t_1 \in E[X]$ is separable with the roots $Y$ and $Y + 1$. We have $\nu(t_2 - Y) = \nu(z) > 0 = \nu(Y - (Y + 1))$. Krasner's lemma (Theorem 4.2.9) in the henselian field $F^h$ gives $Y \in F^h$. Then $z \in F^h$, and $F \subseteq B(z) \subseteq F^h$.

(6) The proof of Lemma 9.20.2, part 6, uses only that $K_0$ contains a monomial of each value in $\Gamma_0$, and that an algebraically closed field over $K_+$ contains $u^\gamma$ for each $\gamma \in G$. $\square$

**Lemma 9.33.47 (the automorphism $Y \mapsto Y + 1$).** Let $(Y, z)$ be a datum of Hahn type.

1. There is a valued $K_0$-automorphism $s$ of $B$ with $s(Y) = Y + 1$. It fixes $E$ pointwise.
2. $\nu(Y - c) < 0$ for each $c \in E$.
3. The approximation type of $t_2$ over $E$ is algebraic, and $\lambda_2 = \operatorname{dist}(t_2, E) = 0$. So $(x, t_1, t_2)$ are data of T5-R, and $F$ lies neither in cell 1 nor in cell 2.

Status: a result of this project from the second referee report on the round 26 research notes. It is Lemma 9.20.3 for $Y$, with a new proof.

This statement is not in Lean.

*Proof.* (1) Since $\nu(1) = 0 > -\delta_{M+1}$, we have $\nu(Y + 1 - Y_{\le M}) = -\delta_{M+1}$. So $Y + 1$ is a second limit of the pCs of Lemma 9.33.46, part 1. By Lemma 3.58.3, part 3, $\nu(f(Y)) = \nu(f(Y + 1))$ for every nonzero $f \in K_0[X]$, since both are the eventual value of $\nu(f(Y_{\le M}))$. So the $K_0$-automorphism $s$ of $B = K_0(Y) = K_0(Y + 1)$ with $s(Y) = Y + 1$ preserves the valuation. It fixes $t_1 = Y^2 + Y = (Y + 1)^2 + (Y + 1)$, so it fixes $E$ pointwise.

(2) Let $c \in E$ with $\nu(Y - c) > 0$. Then $Y + 1 - c = 1 + (Y - c)$ has the value $0$. But $Y + 1 - c = s(Y - c)$, so its value is $\nu(Y - c) > 0$. This is a contradiction. Now let $c \in E$ with $\nu(Y - c) = 0$, and let $r \in k^\times$ be the residue of $Y - c$. Then $c + r \in E$ and $\nu(Y - (c + r)) > 0$, which was just excluded. So $\nu(Y - c) < 0$ for every $c \in E$.

(3) For $c \in E$ we have $t_2 - c = (Y - c) + z$ with $\nu(Y - c) < 0 < \nu(z)$, so $\nu(t_2 - c) = \nu(Y - c) < 0$. For $c = Y_{\le M}$ this is $-\delta_{M+1}$, so $\lambda_2 = 0$. Put $g = X^2 + X + t_1 \in E[X]$. For $c \in E$, additivity gives $g(c) = \varphi(c) + \varphi(Y) = \varphi(c - Y)$, so $\nu(g(c)) = 2\nu(t_2 - c)$. Let $(c_n)$ be a pCs in $E$ with the limit $t_2$ and cofinal values. Then $\nu(g(c_n))$ increases strictly, so the pCs is not of transcendental type. By Lemma 3.58.4, part 2, the type of $t_2$ over $E$ is not transcendental. The extension $F/E$ is immediate (part 4 of Lemma 9.33.46), so the type is algebraic. Since $\lambda_1 = \lambda_2 = 0$ are finite, these are data of T5-R. The field $F$ is not in cell 1, since $\lambda_1 < \infty$, and not in cell 2, since the type is not transcendental. $\square$

**Lemma 9.33.48 (the contraction lemma with threshold $0$).** Let $K$ be a field with $K_0 \subseteq K \subseteq \mathbb{M}_+$ and $\nu(Y - a) < 0$ for each $a \in K^{ac}$. Let $R \in K(X)$ be nonzero, and let $\Delta \in \mathbb{M}_+$ with $\nu(\Delta) \ge 0$. Then $R(Y)$ and $R(Y + \Delta)$ are defined and nonzero, and
$$\nu(R(Y + \Delta) - R(Y)) > \nu(R(Y)) + \nu(\Delta).$$
The hypothesis holds for $K = K_0$ and for $K = K_+$.

Status: a result of this project from the second referee report on the round 26 research notes. It is Lemma 9.20.4 for $Y$.

This statement is not in Lean.

*Proof.* Write $R = c\prod_j(X - a_j)^{m_j}$ with $c \in K^\times$, distinct $a_j \in K^{ac}$ and $m_j \in \mathbb{Z}$. Put $\varepsilon_j = \Delta/(Y - a_j)$. Since $\nu(Y - a_j) < 0$, $\nu(\varepsilon_j) > \nu(\Delta) \ge 0$. So $Y + \Delta - a_j = (Y - a_j)(1 + \varepsilon_j) \ne 0$, and $R(Y + \Delta)/R(Y) = \prod_j(1 + \varepsilon_j)^{m_j} = 1 + \varepsilon$ with $\nu(\varepsilon) \ge \min_j\nu(\varepsilon_j) > \nu(\Delta)$, as in the proof of Lemma 9.20.4. The hypothesis holds for $K_0$ and $K_+$ by Lemma 9.33.46, part 2, with $\eta_1 = Y$. $\square$

**Proposition 9.33.49 (the distance to $U$ is at least the distance to $B$).** Let $(Y, z)$ be a datum of Hahn type. Let $w \in B$ with $\nu(z - w) > \nu(z)$. Write $w = R(Y)$ with $R \in K_0(X)$, and put $Y_0 = 0$ and $Y_{j+1} = R(t_2 - Y_j)$. Then $Y_j \in U$ is defined, and
$$\nu(z - Y_j) \ge \min\big(\nu(z - w), (j + 1)\nu(z)\big).$$
So $\operatorname{dist}(z, U) \ge \operatorname{dist}(z, B)$.

Status: a result of this project from the second referee report on the round 26 research notes. It is Proposition 9.20.12 for $Y$.

This statement is not in Lean.

*Proof.* Put $\gamma = \nu(z - w)$ and $\epsilon_j = z - Y_j$. Then $\nu(w) = \nu(z)$. We use induction on $j$. For $j = 0$, $\epsilon_0 = z$. Assume the claim for $j$. Then $\nu(\epsilon_j) \ge \nu(z) > 0$, and $t_2 - Y_j = Y + \epsilon_j$. Lemma 9.33.48 with $K = K_0$ and $\Delta = \epsilon_j$ shows that $Y_{j+1} = R(Y + \epsilon_j) \in U$ is defined, with $\nu(R(Y + \epsilon_j) - R(Y)) > \nu(z) + \nu(\epsilon_j)$. Since
$$\epsilon_{j+1} = (z - w) - \big(R(Y + \epsilon_j) - R(Y)\big),$$
we get $\nu(\epsilon_{j+1}) \ge \min(\gamma, \nu(z) + \nu(\epsilon_j)) \ge \min(\gamma, (j + 2)\nu(z))$. Since $\nu(z) > 0$, the bound reaches $\gamma$ for large $j$. If no $w \in B$ has $\nu(z - w) > \nu(z)$, then $\operatorname{dist}(z, B) = \nu(z - 0)$ with $0 \in U$. $\square$

**Corollary 9.33.50 (regime (b0)).** Let $(Y, z)$ be a datum of Hahn type with $z$ dense over $B$. Then $z$ and $t_1$ lie in the closure of $U$, $(t_2, t_1)$ is a good pair with $t_1$ dense over $U$, $F$ lies in cell 3, and M($F$) holds.

Status: a result of this project from the second referee report on the round 26 research notes. It is Corollary 9.20.13 for $Y$, without the claim on $\tau$, since Proposition 9.20.7 has not been checked for $Y$.

This statement is not in Lean.

*Proof.* Proposition 9.33.49 gives $\operatorname{dist}(z, U) = \infty$. The closure of $U$ is a field, so it contains $\zeta$ and $t_1 = \varphi(t_2) + \zeta$. The element $t_1$ is transcendental over $U$, since $F$ has transcendence degree $2$ over $K_0$. So $(t_2, t_1)$ is good and generates $F$. By Lemma 9.33.47, part 3, the type of $t_2$ over $E$ is algebraic, so $F$ lies in cell 3. Corollary 3.59.11 is stated for every $m \ge 1$. With $m = r$ and $(y_1, y_2) = (t_2, t_1)$ it gives M($F$). $\square$

**Theorem 9.33.51 (the distance to $U^{ac}$ is at most the distance to $B$).** Let $(Y, z)$ be a datum of Hahn type with $z$ of transcendental type over $B$ and $\Lambda_0 = \operatorname{dist}(z, B) < \infty$. Let $k_+$ be the algebraic closure of $k(\alpha_n : n \ge 1)$ with $\alpha_n$ algebraically independent over $k$, and put $U_+ = K_+(t_2)$. Then $\nu(z - a) < \Lambda_0$ for each $a \in U_+^{ac}$, in particular for each $a \in U^{ac}$.

Status: a result of this project from the second referee report on the round 26 research notes. It is Theorem 9.20.15 for $Y$.

This statement is not in Lean.

*Proof.* We follow Steps 0 to 6 of the proof of Theorem 9.20.15.

Step 0. By Lemma 9.33.46, part 6, $\Lambda_0$ is not attained in $B$, and $\Lambda_0 > \nu(z) > 0$. Lemma 3.58.4, part 2, gives a pCs $(w_\rho)$ in $B$ with the limit $z$ and cofinal values $\gamma'_\rho = \nu(z - w_\rho) > \nu(z)$. Write $w_\rho = R_\rho(Y)$ with $R_\rho \in K_0(X)$, and put $B_+ = K_+(Y) = k_+B$. Lemma 9.20.14 is stated for every subfield $L \supseteq K_0$ of $\mathbb{M}$, and its proof does not use the rank. It uses neither the value group nor $p$, only that the elements of $L$ have their coefficients in $k$ (see Step 0 of the proof of Theorem 9.39.4). With $L = B$ it shows that $(w_\rho)$ is of transcendental type over $B_+$ with values cofinal in $\nu(z - B_+)$, and $\operatorname{dist}(z, B_+) = \Lambda_0$.

Step 1. Fix $J \ge 1$. The group $\Gamma_0$ has rank at least $2$, so it is dense in $\mathbb{R}$. Choose $\ell_1 < \ell_2 < \cdots$ in $\Gamma_0$ with $\Lambda_0 < \ell_n < \Lambda_0 + 1/J$, and put
$$\Delta = \sum_{n \ge 1}\alpha_nu^{\ell_n}, \qquad Y_1 = Y + \Delta, \qquad z_1 = z + \Delta.$$
Then $\nu(\Delta) = \ell_1 > \Lambda_0 > 0$, and $Y_1 + z_1 = t_2 + 2\Delta = t_2$, because $p = 2$.

Step 2. Since $\nu(\Delta) > 0 > -\delta_{M+1}$, $Y_1$ is a limit of $(Y_{\le M})$. By Lemma 9.33.46, part 1, over $K_+$, and Lemma 3.58.3, part 3, there is a valued isomorphism $\sigma_0 : B_+ \to K_+(Y_1)$ over $K_+$ with $\sigma_0(Y) = Y_1$.

Step 3. Lemma 9.33.48 with $K = K_+$ gives
$$\nu(R_\rho(Y_1) - R_\rho(Y)) > \nu(w_\rho) + \nu(\Delta) = \nu(z) + \ell_1 > \Lambda_0.$$
So $\nu(z_1 - \sigma_0(w_\rho)) = \gamma'_\rho$, as in Step 3 of Theorem 9.20.15, and $z_1$ is a limit of the pCs $(\sigma_0(w_\rho))$ of transcendental type over $K_+(Y_1)$. Lemma 3.58.3, part 3, extends $\sigma_0$ to a valued isomorphism $\sigma : B_+(z) \to K_+(Y_1, z_1)$ with $\sigma(z) = z_1$. Then $\sigma(t_2) = Y_1 + z_1 = t_2$, so $\sigma$ is the identity on $U_+$.

Step 4. As in Step 4 of Theorem 9.20.15, $\sigma$ extends to a valued isomorphism of the algebraic closures that maps $U_+^{ac}$ onto itself.

Step 5. The element $z$ lies in $H$, so its coefficients lie in $k$. The coefficient of $z_1$ at $\ell_n$ is $z_{\ell_n} + \alpha_n$, and these elements are algebraically independent over $k$. The coefficients of $t_2 = Y + z$ lie in $k$, because the $c_n$ do. So the field $k_S$ of Section 9.9 for $S = \{t_2\}$ lies in $k$. Lemma 9.9.1, parts 1 to 3, does not use the rank: its proof uses only that $K_0$ is generated by monomials with the coefficient $1$, and Kaplansky's theorem for $\mathbb{M}_{k'}$. With the constants $k_+$ it gives $\nu(z_1 - a') < \Lambda_0 + 1/J$ for each $a' \in U_+^{ac}$.

Step 6. For $a \in U_+^{ac}$ we get $\nu(z - a) = \nu(z_1 - \sigma(a)) < \Lambda_0 + 1/J$. So $\nu(z - a) \le \Lambda_0$. Equality is excluded by Lemma 9.33.46, part 6, for the algebraically closed field $U_+^{ac}$. $\square$

**Theorem 9.33.52 (regime (b1) lies in cell 3).** Let $(Y, z)$ be a datum of Hahn type with $z$ of transcendental type over $B$ and not dense, and put $\Lambda_0 = \operatorname{dist}(z, B)$.

1. $\operatorname{dist}(z, U) = \operatorname{dist}(z, U^{ac}) = \Lambda_0$, the supremum is not attained in $U^{ac}$, and $z$ is of transcendental type over $U$.
2. $\operatorname{dist}(t_1, U) = \operatorname{dist}(t_1, U^{ac}) = \Lambda_0$, and $t_1$ is of transcendental type over $U$ and not dense.
3. The pair $(t_2, t_1)$ is a good pair of transcendental type that generates $F$. So $F$ lies in cell 3, M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project from the second referee report on the round 26 research notes. It is Theorem 9.20.17, parts 1 to 3, for $Y$. Part 4 of Theorem 9.20.17 needs Lemma 9.8.2 and Proposition 9.20.7, which have not been checked for $Y$, and we do not state it.

This statement is not in Lean.

*Proof.* (1) Proposition 9.33.49 and Theorem 9.33.51 give both distances and show that the supremum is not attained in $U^{ac}$. Lemma 9.6.1, part 2, gives the transcendental type.

(2) Since $t_1 = \varphi(t_2) + \zeta$ with $\varphi(t_2) \in U$, it suffices to treat $\zeta$. For $a \in \mathbb{M}$ with $\nu(z - a) > 0$, $\zeta - \varphi(a) = (z - a)(z - a + 1)$ has the value $\nu(z - a)$. So $\operatorname{dist}(\zeta, U) \ge \Lambda_0$. Let $b \in U^{ac}$ with $\nu(\zeta - b) > 0$, and let $a \in U^{ac}$ with $\varphi(a) = b$. The two factors of $(z - a)(z - a + 1) = \zeta - b$ differ by $1$, so exactly one of $a$ and $a + 1$, call it $a'$, has $\nu(z - a') > 0$. Then $\nu(\zeta - b) = \nu(z - a') < \Lambda_0$ by part 1. If $\nu(\zeta - b) \le 0$, then $\nu(\zeta - b) < \Lambda_0$ directly. Lemma 9.6.1, part 2, gives the transcendental type.

(3) The element $t_1$ is transcendental over $U$, and $(t_2, t_1)$ is good by part 2. By Lemma 9.33.47, part 3, the type of $t_2$ over $E$ is algebraic. So $F$ lies in cell 3. Corollary 3.59.11 with $m = r$ and $(y_1, y_2) = (t_2, t_1)$ gives M($F$), and Lemma 3.45.6 gives local uniformization. $\square$

**Corollary 9.33.53 (data of Hahn type outside regime (A)).** Let $(Y, z)$ be a datum of Hahn type in characteristic $2$ with $z$ not of algebraic type over $B$. Then $F$ lies in cell 3 with the good pair $(t_2, t_1)$, and M($F$) holds. So $F$ can lie in cell 4 only if $z$ is in regime (A) for $B$.

Status: a result of this project from the second referee report on the round 26 research notes. It is Corollary 9.20.18, cases (b0) and (b1), for $Y$. It needs no hypothesis on the classes of the $\delta_n$. This statement is for $p = 2$. Corollary 9.39.8, part 1, proves it for every prime $p$.

This statement is not in Lean.

*Proof.* The extension $B(z)/B$ lies in $H$, so it is immediate, and $\nu(z - B)$ has no largest element (Lemma 9.2.2, part 1). So $z$ is dense, or of transcendental type and not dense, or of algebraic type. The first case is Corollary 9.33.50 and the second is Theorem 9.33.52, part 3. By Lemma 9.33.47, part 3, the type of $t_2$ over $E$ is algebraic, so $F$ lies in cell 3 or in cell 4 (Proposition 9.20.5, part 4). The last claim follows. $\square$

The corollary covers the bases with one recurring class and the bases of Proposition 9.33.42. For them every datum outside regime (A) lies in cell 3 and has M. Every datum of Hahn type, including one in regime (A), gives data of T5-R outside cells 1 and 2 (Lemma 9.33.47).

**Corollary 9.33.54 (no field of (O2) over the bases of Theorem 9.33.36).** Let $p = 2$, and let $(\delta_n)$ satisfy (H0), (H2) and (SEP). Then the field $F$ of every datum $(Y, z)$ of Hahn type lies in cell 3, M($F$) holds, and $F$ is not in (O2).

Status: a result of this project from the round 26 research notes, checked by two referee reports on them. The notes assumed the analogue of Section 9.20 for $Y$ as a heuristic. The second report proves it (Corollary 9.33.53), and the corollary holds without that assumption. Corollary 9.41.5, part 5, proves it for every $p$, with (H1') in place of (H0).

This statement is not in Lean.

*Proof.* By Corollary 9.33.41, part 1, $z$ is not in regime (A) for $B$. Corollary 9.33.53 gives cell 3 and M($F$). A field of (O) lies in cell 4 (Definition 9.10.15), and by Remark 9.19.1 a field of (O2) does not have M. So $F$ is not in (O2), as in the proof of Corollary 9.31.8, part 2. $\square$

**Remark 9.33.55 (every $p$).** Remark 9.20.16 names three places where the characteristic enters: Step 1 of Theorem 9.20.15, the facts of Lemma 9.20.2, and the transfer from $z$ to $t_1$. For $\varphi = X^p - X$ and a datum of Hahn type built on $Y$, none of them looks like an obstacle. Lemma 9.33.47 works for every $p$, because $Y \mapsto Y + 1$ fixes $Y^p - Y$. Step 1 works with $z_1 = z - \Delta$, since then $Y_1 + z_1 = t_2$ in every characteristic, and the coefficients $z_{\ell_n} - \alpha_n$ are still algebraically independent over $k$. Lemmas 9.33.46 and 9.33.48, Proposition 9.33.49 and the other steps of Theorem 9.33.51 have no step that uses $p = 2$. The transfer works because
$$\zeta - \varphi(a) = \prod_{i \in \mathbb{F}_p}(z - a - i),$$
and at most one factor has a positive value. So we expect Theorem 9.33.52 and Corollary 9.33.53 for every $p$. For $p \ge 3$ regime (A) is still open over the bases with (H1'), (H2) and (SEP), because Case B is open (Remark 9.33.34).

Status: a heuristic from the second referee report on the round 26 research notes. The report checks each step once and does not claim a proof for $p \ge 3$. Section 9.39 turns it into a theorem: Theorem 9.39.6 and Corollary 9.39.8, part 1, prove Theorem 9.33.52 and Corollary 9.33.53 for every prime $p$. Section 9.41 settles Case B, so regime (A) is empty over the bases with (H1'), (H2) and (SEP) for every $p$ (Corollary 9.41.5, part 4).

This statement is not in Lean.

**Remark 9.33.56 (the candidates for (O2) of Hahn type).** Among the fields built on one approximation type over $K_0$ of the form $Y = \sum_nc_nu^{-\delta_n}$, and for $p = 2$, the results of this section give this picture.

- Every datum of Hahn type outside regime (A) for $B$ lies in cell 3 and has M (Corollary 9.33.53), whatever the classes of the $\delta_n$ are. Every datum of Hahn type gives data of T5-R outside cells 1 and 2 (Lemma 9.33.47).
- Over the bases with (H0), (H2) and (SEP), for example every geometric sequence with (H0) and (H2), regime (A) is empty, so no datum lies in (O2) (Corollary 9.33.54).
- Over the bases with one recurring class $\rho_0 \ne 0$, such as $\lambda^{2n}$, and over the bases with $R = \{0\}$ of finite $p$-depth, such as $2\lambda^n$, regime (A) for $B$ is not empty, with explicit members $z = \mu Z + x$ (Corollary 9.33.41, part 2, and Proposition 9.33.42). These members have $\tau(F) = 1$ and M (Theorem 9.10.9 and Theorem 9.34.4). When $k$ has infinite transcendence degree over $\mathbb{F}_p$, regime (A) also has members with $\tau(F) = 2$, and they have M too (Theorem 9.34.8 and Corollary 9.34.11). Section 9.34 adds the bases with $R = \{0\}$ and the condition (NR), such as $(6 - 4\sqrt2)^n$, of infinite depth (Theorem 9.34.19 and Example 9.34.21), and Section 9.37 shows that (NR) holds for every base with $R = \{0\}$ (Corollary 9.37.17). Whether the fields of these members lie in cell 4 is open (Remark 9.20.26). Over every one-class base, $h(B)$ has a proper immediate separable extension (Corollary 9.44.3), and Theorem 9.44.6 gives members whose centers lie in $F^h$, with $\tau(F^\sharp) \le 1$.
- Over the bases with $0 \in R$ and $|R| \ge 2$, and the bases without (SEP), regime (A) is open in general. Under the condition (GEN) on the coefficients it is empty (Corollary 9.57.5), and for the bases of Theorem 9.57.7 it is not empty. The bases with $R = \{0\}$ of infinite $p$-depth are decided: Theorem 9.34.19 treats them under the condition (NR), and Theorem 9.37.16 shows that (NR) always holds.

For $p = 2$ the condition (H1') is (H0), so the bases that fail (H1') are the bases with $0 \in R$, and they need no separate entry. For $p \ge 3$ the base side is covered by Theorem 9.33.37 up to Case B and (T), and Part G is proved for every $p$ in Section 9.39 (Corollary 9.39.8). Section 9.41 settles Case B, and Corollary 9.41.5 gives the picture of the second item for every $p$, with (H1') in place of (H0).

Status: a result of this project from the round 26 research notes, in the form of the second referee report on them. It collects the results above and proves nothing new.

This statement is not in Lean.

### What stays open

1. Case B (Remark 9.33.34): for $p \ge 3$, an immediate purely inseparable extension $L_\Delta(x)$ with $x^p$ of $Y$-degree at least $2$ and $x \notin H_\Delta$. This is the only gap in the algebraic maximality of $L$ for $p \ge 3$ under (H1'), (H2) and (SEP). Section 9.41 settles it under (H0) and (H2), for every prime (Theorem 9.41.4 and Corollary 9.41.5).
2. The transcendence hypotheses (T) and (AI) for sequences other than $\lambda^n$, for example for E5 of Example 9.33.38.
3. The bases with $0 \in R$ and $|R| \ge 2$ (Remark 9.33.35), and the sequences without (SEP). Section 9.57 decides them under the condition (GEN) on the coefficients (Corollary 9.57.5), and it shows that the Artin-Schreier half fails for some bases with $0 \in R$ (Theorem 9.57.7). The bases with $R = \{0\}$ of infinite $p$-depth are decided by Theorem 9.34.19 and Corollary 9.37.17.
4. The sequences that fail (H1'), such as E4, E6 and E7 of Example 9.33.38. For E6 the weight lemma itself fails (Example 9.33.4). Section 9.41 proves the inseparable half for E4, E6 and E7 (Corollary 9.41.5, part 1), and it reduces the Artin-Schreier half to one condition (Proposition 9.41.14). Section 9.44 proves the removal lemma for them in $Y$-degree at most $4$ (Proposition 9.44.17), and it shows that the weight inequality fails in higher weights (Proposition 9.44.18). Section 9.57 proves the removal lemma for them under the condition (GEN) on the coefficients (Theorem 9.57.2), and for the indices $i \in \{1, 2, 4, 5, 8\}$ with any coefficients (Corollary 9.57.12).
5. The cell 4 question for the members of regime (A) over the bases with one recurring class and over the bases of Proposition 9.33.42: does the field of such a member lie in cell 4? The known members have M (Section 9.34), so only the cell stays open. Remark 9.20.26 describes what is expected, and the pairs $(t_1, t_2)$, $(t_2, t_1)$ and $(\zeta, t_2)$ are the first candidates for a good pair. Corollary 9.61.4 answers the question for the members of Corollary 9.33.41, Proposition 9.33.42, Theorem 9.39.21, part 4, and Theorem 9.41.16: their fields lie in cell 3, with the good pair $(\zeta, t_2)$. It stays open for the members that Proposition 9.33.40 gives without an explicit form.
6. Part G for $p \ge 3$ (Remark 9.33.55). Section 9.39 proves it (Corollary 9.39.8, part 1).
7. FIN, statement (b) of Corollary 9.19.6, and M on (O2). Target T5.

### Exercises

1. Show that the classes of $(2 - \sqrt3)^n$ modulo $2\Gamma_0$, with $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt3$, alternate between $(0, 1)$ and $(1, 0)$, and that $\chi(a, b) = a + b$ satisfies (H1). *Hint:* $(2 - \sqrt3)^2 = 7 - 4\sqrt3$.
2. For E1 of Example 9.33.38, with $s = 3$, $D = 2$, $\kappa = 1$ and $\mathcal E = \{0, 1, 2, 1 + \beta\}$, show that $C_{\mathcal E} = 2$ in Lemma 9.33.5 and that $G_0 = \log48/\log(1 + \sqrt2) \approx 4.39$. *Hint:* the conjugate of $\beta = \sqrt2 - 1$ is $-1 - \sqrt2$, so $|\sigma(1 + \beta)| = \sqrt2$, and $1/\beta = 1 + \sqrt2$.
3. Check the identity of Example 9.33.4. *Hint:* with $\lambda^2 = 1 - 2\lambda$ one finds $\lambda^4 = 17 - 12\sqrt2$ and $\lambda^5 = 29\sqrt2 - 41$, and both sides equal $3\sqrt2 - 3$.
4. Let $g \in \Delta$ with $g < 0$ and $g \notin p\Delta$, and let $x \in H_\Delta$. Show that $S_g(x^p) = S_g(x)$, and deduce that $S_g(\varphi(x)) = 0$. *Hint:* the coefficient of $x^p$ at $p^jg$ is $(x_{p^{j-1}g})^p$ for $j \ge 1$, and it is $0$ at $g$; the map $S_g$ is additive, because $a \mapsto a^{1/p^j}$ is additive on $k$.
5. Show that the classes of $(7 - 4\sqrt3)^n$ modulo $3\Gamma_0$, with $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt3$, are $(1, 2)$, $(1, 1)$ and $(1, 0)$, with period $3$. *Hint:* $7 - 4\sqrt3 \equiv 1 + 2\sqrt3$ modulo $3$, and $(1 + 2\sqrt3)^2 = 13 + 4\sqrt3$.
6. For $\delta_n = \lambda^{2n}$, $p = 2$ and $\mu = u_1$, compute the values $1 + (1 - \lambda^{2(n+1)})/2$ for $n = 1$ to $4$ after Corollary 9.33.41, and show that they increase to $\frac32$. *Hint:* use the exponents of Example 9.33.31, part 1, and $\lambda^{10} = 3363 - 2378\sqrt2$.
7. Let $p$ be any prime and $a, z \in \mathbb{M}$. Show that $\varphi(z) - \varphi(a) = \prod_{i \in \mathbb{F}_p}(z - a - i)$, and that at most one factor has a positive value. *Hint:* $X^p - X = \prod_{i \in \mathbb{F}_p}(X - i)$, and two factors differ by a nonzero element of $\mathbb{F}_p$, of value $0$.
8. Let $p$ be any prime. Show that $Y \mapsto Y + 1$ defines a valued $K_0$-automorphism of $B$ that fixes $Y^p - Y$, and that $\nu(Y - c) < 0$ for each $c \in K_0(Y^p - Y)$. *Hint:* follow the proof of Lemma 9.33.47.
9. Let $p = 2$ and $\delta_n = 4\lambda^n$. Show that $R = \{0\}$ and that the $2$-depth of Proposition 9.33.42 is $a = 2$. *Hint:* Example 9.33.43.

### What this section does not prove

1. It does not prove the inseparable half for $p \ge 3$ in general. Case B is open, and (T) is known only for $\lambda^n$. Section 9.41 proves the inseparable half under (H0) and (H2) (Theorem 9.41.4).
2. It does not prove that the method of Part B fails for a base with one recurring class. Example 9.33.13 shows that the generic point lemma has no generic point there. The conclusion fails for other reasons (Proposition 9.33.30).
3. It does not decide the cell of the field of a member of regime (A). It does not prove part 4 of Theorem 9.20.17, or the claim $\tau(F) = 1$ of Corollary 9.20.13, for data of Hahn type.
4. It does not prove Part G for $p \ge 3$. Section 9.39 does.
5. It gives no field of cell 4 and no field of (O2). It does not prove FIN, statement (b) of Corollary 9.19.6, or M on (O2). Target T5 stays open.
6. The computer checks of the examples prove nothing beyond the elements computed, and none of the proofs depends on them.

### The next step

For $p = 2$ the route to (O2) through one approximation type over $K_0$ of the form $\sum_nc_nu^{-\delta_n}$ is now closed over every base with (H0), (H2) and (SEP). It is open in two directions. The first is the cell 4 question for the explicit members $z = \mu Z + x$ of regime (A) over the bases with one recurring class, such as $\lambda^{2n}$, and over the bases of Proposition 9.33.42, such as $2\lambda^n$. These are the first known members of regime (A), so they are the first fields on which Remark 9.20.26 can be tested. The second direction is the bases where regime (A) is undecided: $R = \{0\}$ of infinite depth, $0 \in R$ with $|R| \ge 2$, and sequences without (SEP). For $p \ge 3$ the next step on the base side is Case B. Section 9.41 settles it (Theorem 9.41.4). In parallel, the chain of results behind Theorems 9.33.18 and 9.33.36 needs an outside reading.

### Status

- Lemmas 9.33.1 to 9.33.3 and 9.33.5 to 9.33.7, Examples 9.33.4, 9.33.13, 9.33.15, 9.33.31 and 9.33.38, Lemmas 9.33.8 to 9.33.10, Proposition 9.33.11, Lemmas 9.33.12, 9.33.14 and 9.33.16, Theorems 9.33.17 and 9.33.18, Remark 9.33.19, Lemma 9.33.20, Propositions 9.33.21 to 9.33.23, Theorem 9.33.24, Corollary 9.33.25, Remark 9.33.26, Lemma 9.33.27, Theorems 9.33.28 and 9.33.29, Proposition 9.33.30, Proposition 9.33.32, Corollary 9.33.33, Remark 9.33.34, Theorems 9.33.36 and 9.33.37, Definition 9.33.39, Proposition 9.33.40, Corollary 9.33.41, Remark 9.33.44, Corollary 9.33.54 and Remark 9.33.56 are results of this project from the round 26 research notes, checked by two referee reports on them. We apply all repairs of both reports.
- Remark 9.33.35, Proposition 9.33.42, Example 9.33.43, Definition 9.33.45, Lemmas 9.33.46 to 9.33.48, Proposition 9.33.49, Corollary 9.33.50, Theorems 9.33.51 and 9.33.52 and Corollary 9.33.53 come from the second referee report on the round 26 research notes. Remark 9.33.55 is a heuristic from the same report, and it is not yet refereed. Section 9.39 proves the statement it expects.
- The notes treat the analogue of Section 9.20 for $Y$ as a heuristic, and they assume it in their form of Corollary 9.33.54. Part G proves it for $p = 2$, and we drop the assumption. The notes leave the case $R = \{0\}$ open; Proposition 9.33.42 decides it for finite depth. A paragraph of the notes on the case $0 \in R$ is wrong, and Remark 9.33.35 replaces it. The notes say that their remark corrects Remark 9.31.13; Remark 9.33.44 says that it sharpens it.
- The chain of Part B rests on Sections 9.21 to 9.23 and 9.31. The project's referees checked those results, and they have had no outside reading.
- Part 3 of Lemma 9.33.6 and parts of Propositions 9.33.30 and 9.33.42 are in Lean (tamnd/singularity-lean#1046), as their Lean lines say. The main claim of Proposition 9.33.42 is proved in Lean with no open hypothesis, as `corollary_9_37_17'` (tamnd/singularity-lean#1051). The exponent sequences and the recurring classes of the Setting are `IsExponentSeq`, `IsRecurring` and `RecurringEqZero` in `Singularity.T5ConditionNR` (tamnd/singularity-lean#1032). None of the other statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section separates what the proofs of Sections 9.21 to 9.31 need from what the sequence $\lambda^n$ happens to give. Three properties of the sequence remain: a condition on short sums of recurring classes, at least two recurring classes, and a cluster property of additive relations. The last is a statement about units in number fields, and the norm argument of Lemma 9.33.5 proves it for Pisot and Salem units. The inseparable half for $p = 2$ is a coset count in the decomposition of a square root along the $2$-basis, and (H2) is exactly what that count needs. On the side of Target T5 the main point is that the automorphism $Y \mapsto Y + 1$ of the base replaces the special facts about $\vartheta$ that Section 9.20 used. So the method of Section 9.20 depends on the approximation type of the base only through regime (A), and regime (A) is a property of the henselization of the base.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the algebraic closedness of $\mathbb{M}$ in the Setting; Theorem 2 (the isomorphism type of a limit of a pCs of transcendental type) in Remark 9.33.26; Theorem 3 (a pCs of algebraic type without a limit gives a proper immediate algebraic extension) in Lemma 9.33.6 and Proposition 9.33.40; Kaplansky's lemma in Lemma 9.33.6; the maximal completeness of $H$ in Proposition 9.33.40; the uniqueness of maximal immediate extensions, and its hypothesis, in Remark 9.33.34.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations are separable algebraic, and a $p$-basis of a field is a $p$-basis of each separable algebraic extension, in Lemma 9.33.6.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a henselian field of rank one is separably closed in its completion, in Proposition 9.33.40.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1 (the generalized stability theorem), in Lemma 9.33.6, part 1, for the defectlessness of $h(K_\Delta)$.
