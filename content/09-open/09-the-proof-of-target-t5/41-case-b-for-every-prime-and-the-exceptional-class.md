---
title: "Case B for every prime and the exceptional class"
nodes: []
sources: [EP, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Case B for every prime and the exceptional class

Section 9.33 studies the base $B = K_0(Y)$ of a series $Y = \sum_nc_nu^{-\delta_n}$ and asks whether its henselization $L$ is algebraically maximal. The answer has two halves. The Artin-Schreier half is the removal lemma (Theorem 9.33.18). The inseparable half asks whether some $L_\Delta$ has a proper immediate purely inseparable extension. For $p = 2$ Section 9.33 settles it (Theorem 9.33.29). For $p \ge 3$ it settles only the elements $c$ of $Y$-degree at most $1$ (Theorem 9.33.28). The rest is Case B (Remark 9.33.34). Section 9.34 shows why the direct attack fails: the $p$-th root of $c$ contains products of class series, and terms from different powers of $Y^{1/p}$ can meet in one coset with equal distances (Remark 9.34.17).

This section closes Case B for every prime under (H0) and (H2) (Theorem 9.41.4). The idea is to avoid the products. We write $c^{1/p} = F(Z)$, where $Z = Y^{1/p}$ and $F$ is a polynomial over a field $L'_\Delta$ that contains $L_\Delta$, and we expand $F$ around a partial sum of $Z$. Only the linear term of this expansion carries the class series, and its coefficient is a single element of $L'_\Delta$. The higher terms are small, because the values of the Hasse derivatives of $F$ at $Z$ increase strictly (Lemma 9.41.3). This chain comes from one fact: $Z$ is far from every element of degree less than $p$ over $L'_\Delta$ (Lemma 9.41.2). As a consequence, under (H1'), (H2) and (SEP) the field $L$ is algebraically maximal for every $p$, regime (A) for $B$ is empty, and no field of (O2) has this base (Corollary 9.41.5).

The other parts use the same tools. Part C answers the Artin-Schreier test that Section 9.37 proposes as its next step. Over a base with one recurring class, the extension given by a root of $X^p - X - su^{-\gamma}W - f$ is not a proper immediate extension, under an arithmetic condition (D2) that holds for the examples E2 and E8 (Theorem 9.41.9). Part D shows that the field $A(B)$ of Proposition 9.37.10 is separable over $B$ (Proposition 9.41.11). So side 1 of the property (G2) concerns only the separable immediate extensions of $h(B)$. Part E treats bases where the class $0$ recurs and bases without the removal lemma. Part F settles the exceptional class (iii') of Theorem 9.39.21 by a tame change of the value group (Theorem 9.41.16).

The section has six parts. Part A collects facts on distances. Part B proves Case B for every prime. Part C proves that the Artin-Schreier test is negative. Part D proves the separability of $A(B)$. Part E treats the other bases. Part F treats the exceptional class. It refers to earlier sections only by number.

### Setting

We use the Setting of Section 9.33. The prime $p$ is arbitrary, and $k$ is an algebraically closed field of characteristic $p$. The group $\Gamma_0 \subseteq \mathbb{R}$ is free of rank $r \ge 2$, with a basis $g_1, \dots, g_r$ of positive elements. We put $K_0 = k(u^{g_1}, \dots, u^{g_r})$, $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^{\mathbb{Q}\Gamma_0}))$. The field $\mathbb{M}$ is algebraically closed [Kap42]. We write $\varphi(X) = X^p - X$. The sequence $(\delta_n)$ in $\Gamma_0$ decreases strictly to $0$, the $c_n$ lie in $k^\times$, $Y = \sum_nc_nu^{-\delta_n}$, $B = K_0(Y)$ and $L = h(B)$, the henselization in $\mathbb{M}$.

A subgroup $\Delta$ of $\mathbb{Q}\Gamma_0$ is admissible if it contains $\Gamma_0$ with a finite index prime to $p$. For such $\Delta$ we put $H_\Delta = k((u^\Delta))$, $K_\Delta = k(u^h : h \in \Delta)$, $B_\Delta = K_\Delta(Y)$ and $L_\Delta = h(B_\Delta) \subseteq H_\Delta$. We write $[g]$ for the class of $g$ in $\Gamma_0/p\Gamma_0$. For $\tau \in \{0, \dots, p - 1\}^r$ we put $g_\tau = \sum_j\tau_jg_j$, the box representative of its class, and we identify $\tau$ with its class. So $g_0 = 0$. The set $R$ is the set of recurring classes, and after the normalization of Section 9.33 every $\delta_n$ lies in a class of $R$. For $\rho \in R$ we put
$$Y_\rho = \sum_{[\delta_n] = \rho}c_nu^{-\delta_n}, \qquad W_\rho = \sum_{[\delta_n] = \rho}c_n^{1/p}u^{(g_\rho - \delta_n)/p} \in H,$$
and $Z = Y^{1/p} \in \mathbb{M}$. Then
$$Z = \sum_{\rho \in R}u^{-g_\rho/p}W_\rho. \tag{33.1}$$
The hypotheses (H0), (H1), (H1'), (H2), (SEP) and (T) are those of Section 9.33. In short, (H0) says $0 \notin R$, (H2) says $|R| \ge 2$, and (H1') says that no sum of $N$ elements of $R$ is $0$ for $1 \le N \le p - 1$. For $N = 1$ this is (H0), so (H1') implies (H0).

Every $c \in L_\Delta$ has the expansion (33.5) of Section 9.33,
$$c = \sum_{\tau}\sum_{l=0}^{p-1}a_{\tau,l}^pu^{g_\tau}Y^l, \qquad a_{\tau,l} \in L_\Delta,$$
and its $Y$-degree is the largest $l$ with some $a_{\tau,l} \ne 0$. For $x = c^{1/p}$ we use the decomposition $x = \sum_\sigma u^{g_\sigma/p}x_\sigma$ with $x_\sigma \in H_\Delta$, and the formula (33.7): for $d \in L_\Delta$,
$$\nu(x - d) = \min\big(\nu(x_0 - d), m\big), \qquad m = \min_{\sigma \ne 0}\big(g_\sigma/p + \nu(x_\sigma)\big),$$
where $m$, if it is finite, is not in $\Delta$.

New notation. Fix an admissible $\Delta$.

- $D(f) = \operatorname{dist}(f, L_\Delta) = \sup_{d \in L_\Delta}\nu(f - d)$ for $f \in \mathbb{M}$. We say that $D(f)$ is attained if $\nu(f - d) = D(f)$ for some $d \in L_\Delta$.
- $\Delta' = \Delta + \frac1p\Gamma_0$ and $H'_\Delta = k((u^{\Delta'}))$.
- $L'_\Delta = L_\Delta(u^{g_1/p}, \dots, u^{g_r/p})$.
- $e(\tau, \rho) = (g_\tau - g_\rho - g_{\tau-\rho})/p$ for classes $\tau$ and $\rho$. It lies in $\Gamma_0$, because $g_\tau - g_\rho - g_{\tau-\rho}$ lies in $p\Gamma_0$.

We use two standard facts on henselian fields, as in the proofs of Propositions 9.33.21 and 9.33.22.

- (Defect) Let $K'/K$ be a finite extension of a henselian field. Then $[K' : K] = efd$, where $e$ is the ramification index, $f$ the residue degree, and the defect $d$ is a power of $p$ [EP]. Inside $\mathbb{M}$ every residue field is $k$, so $f = 1$.
- (Henselization) If $K \subseteq F \subseteq \mathbb{M}$ and $F$ is henselian, then $h(K) \subseteq F$.

We use these results of other sections by number.

- Lemma 9.21.8 (distances of sums) and Lemma 9.34.14 (a sum with one far term).
- Lemma 9.33.1 (admissible groups), Lemma 9.33.6, part 1 (the $p$-basis), Lemma 9.33.8, part 3, Theorem 9.33.18 (the removal lemma), Propositions 9.33.22 and 9.33.23, Theorem 9.33.24 (the criterion), Lemma 9.33.27 (the class series), Theorems 9.33.28 and 9.33.29, Propositions 9.33.30 and 9.33.32, Corollary 9.33.33, Remarks 9.33.34 and 9.33.35, Theorem 9.33.37, Example 9.33.38, Proposition 9.33.40 and Corollary 9.33.41.
- Remark 9.34.17 (what remains of Case B).
- Definition 9.37.1 (generalized Hahn data), Proposition 9.37.10 (the property (G2)), Remark 9.37.11, Theorem 9.37.12, Theorem 9.37.16 and Corollary 9.37.17.
- Proposition 9.39.7, Corollary 9.39.8, Remark 9.39.10, Proposition 9.39.12, Lemma 9.39.14, Theorem 9.39.15, Lemma 9.39.20 and Theorem 9.39.21.
- Lemma 3.57.1, Lemma 3.58.4 and Remark 9.19.1.

### Part A. Facts on distances

The proofs below compare distances to $L_\Delta$ of many small pieces. This part collects the facts that make the comparison work. Most of them are in Section 9.33 already. Part 7 removes the hypothesis (H0) from Lemma 9.33.27, and Part E needs this.

**Lemma 9.41.1 (facts on distances).** Let $\Delta$ be admissible.

1. $\Delta \cap \frac1p\Gamma_0 = \Gamma_0$ and $p\Delta \cap \Gamma_0 = p\Gamma_0$. The numbers $g_\sigma/p$, for $\sigma \in \Gamma_0/p\Gamma_0$, lie in pairwise different cosets of $\Delta$, and $g_\sigma/p \in \Delta$ only for $\sigma = 0$.
2. Every $f \in H'_\Delta$ has a unique decomposition $f = \sum_\sigma u^{g_\sigma/p}f_\sigma$ with $f_\sigma \in H_\Delta$, and $\nu(f) = \min_\sigma(g_\sigma/p + \nu(f_\sigma))$.
3. $L'_\Delta = \bigoplus_\sigma u^{g_\sigma/p}L_\Delta$ is a direct sum. It is a subfield of $H'_\Delta$ of degree $p^r$ over $L_\Delta$, and it is henselian. For $b \in L'_\Delta$ the components $b_\sigma$ of part 2 lie in $L_\Delta$.
4. Let $f \in H_\Delta$ have $D(f)$ finite. Then $D(f)$ is not attained, and $\nu(f) < D(f)$. In particular $f \notin L_\Delta$.
5. For $t \in L_\Delta^\times$ and $s \in L_\Delta$, $D(tf + s) = \nu(t) + D(f)$, and $D(tf + s)$ is attained if and only if $D(f)$ is attained. Also $D(a + b) \ge \min(D(a), D(b))$ for all $a, b \in \mathbb{M}$.
6. If $D(a)$ is finite and not attained and $D(b) > D(a)$, then $D(a + b) = D(a)$, and it is not attained.
7. Let $\rho \in R$ with $\rho \ne 0$. Then $D(W_\rho) = g_\rho/p$, and it is not attained. For $t \in L_\Delta^\times$ and $e \in \Gamma_0$, $D(tu^eW_\rho) = \nu(t) + e + g_\rho/p$, and it is not attained. The same holds when $W_\rho$ is replaced by $W_\rho$ minus a finite partial sum of $W_\rho$.
8. If $0 \in R$, then $W_0 \in H$ and $D(W_0) \ge 0$.

Status: a result of this project from the research notes of round 30, checked by the referee report on them. Part 6 is Lemma 9.34.14, and part 7 is Lemma 9.33.27 without (H0).

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.33.1, parts 1 and 2, which do not use (H0). If $g_\sigma/p \in \Delta$, then $g_\sigma/p \in \Delta \cap \frac1p\Gamma_0 = \Gamma_0$, so $g_\sigma \in p\Gamma_0$ and $\sigma = 0$.

(2) The group $\frac1p\Gamma_0$ is the union of the cosets $g_\sigma/p + \Gamma_0$. So $\Delta'$ is the union of the cosets $g_\sigma/p + \Delta$, and these are disjoint by part 1. Split the support of $f$ by these cosets. Each piece is well ordered, and after the shift by $-g_\sigma/p$ it lies in $\Delta$. So $f_\sigma \in H_\Delta$. The values of the nonzero summands $u^{g_\sigma/p}f_\sigma$ lie in different cosets of $\Delta$, so they are pairwise different, and the value of the sum is the least of them.

(3) Each $u^{g_j/p}$ has the $p$-th power $u^{g_j} \in L_\Delta$. So $L'_\Delta$ is spanned over $L_\Delta$ by the monomials $u^{g_\tau/p}$ with $\tau \in \{0, \dots, p - 1\}^r$. These are linearly independent over $L_\Delta$: a combination with some nonzero coefficient has the value of its least summand by part 2, so it is not $0$. Both $L_\Delta \subseteq H_\Delta$ and the $u^{g_j/p}$ lie in the field $H'_\Delta$, so $L'_\Delta \subseteq H'_\Delta$. A finite extension of a henselian field is henselian. The claim on components is the uniqueness in part 2.

(4) Suppose that $\nu(f - d) = D(f)$ for some $d \in L_\Delta$. Then $f - d \in H_\Delta$ is not $0$, and its leading monomial is $\alpha u^{D(f)}$ with $\alpha \in k^\times$ and $D(f) \in \Delta$. This monomial lies in $K_\Delta \subseteq L_\Delta$, and $\nu(f - d - \alpha u^{D(f)}) > D(f)$. This is a contradiction. So $D(f)$ is not attained. Since $0 \in L_\Delta$, $\nu(f) \le D(f)$, and the inequality is strict.

(5) The map $d \mapsto (d - s)/t$ is a bijection of $L_\Delta$, and $\nu(tf + s - d) = \nu(t) + \nu(f - (d - s)/t)$. For the inequality, $\nu(a + b - d - d') \ge \min(\nu(a - d), \nu(b - d'))$ for $d, d' \in L_\Delta$.

(6) This is Lemma 9.34.14 with $F' = L_\Delta$.

(7) The proof of Lemma 9.33.27 uses (H0) only to know that $\rho \ne 0$. That lemma gives $D(W_\rho) = g_\rho/p$, not attained, and the formula for $tu^eW_\rho$. Part 5 with $tu^e \in L_\Delta^\times$ shows that this distance is not attained either. A finite partial sum of $W_\rho$ lies in $K_0 \subseteq L_\Delta$, so part 5 with $t = 1$ shows that removing it changes nothing.

(8) Here $g_0 = 0$, and $W_0 = \sum_{[\delta_n] = 0}c_n^{1/p}u^{-\delta_n/p}$ with $-\delta_n/p \in \Gamma_0$. So $W_0 \in H$. Its partial sums lie in $K_0$, and their errors have the values $-\delta_n/p$ for later $n$ in the class $0$. These values tend to $0$. So $D(W_0) \ge 0$. $\square$

### Part B. Case B for every prime

We now attack Case B. Let $c \in L_\Delta$ have $Y$-degree $l$ with $1 \le l \le p - 1$. Taking $p$-th roots in (33.5) gives $x = c^{1/p}$ as a polynomial of degree $l$ in $Z$ with coefficients in $L'_\Delta$. Remark 9.33.34 expands the powers $Z^{l'}$ by (33.1), and this produces the products of class series that Section 9.34 could not control. Here we keep the polynomial $F$ and expand it around a partial sum $Z_M$ of $Z$. The first lemma says that $Z$ is far from every element of small degree over $L'_\Delta$. The second turns this into a strict chain of values of Hasse derivatives.

**Lemma 9.41.2 ($Z$ is far from elements of low degree).** Let $\Delta$ be admissible, and assume that $R$ contains some $\rho \ne 0$. Let $\theta \in \mathbb{M}$ be algebraic over $L'_\Delta$ of degree less than $p$. Then $\nu(Z - \theta) < 0$. In particular $Z \notin L'_\Delta$, and $[L'_\Delta(Z) : L'_\Delta] = p$.

Status: a result of this project from the research notes of round 30, checked by the referee report on them.

This statement is not in Lean.

The hypothesis holds under (H0), since $R$ is not empty. It also holds when $0 \in R$ and $|R| \ge 2$.

*Proof.* Step 1: the field $L'_\Delta(\theta)$. Put $d = [L'_\Delta(\theta) : L'_\Delta]$. Then $d < p$, so $d$ is prime to $p$. The field $L'_\Delta$ is henselian by Lemma 9.41.1, part 3. By (Defect) the defect of $L'_\Delta(\theta)/L'_\Delta$ is a power of $p$ that divides $d$, so it is $1$, and the residue degree is $1$. So the ramification index is $d$: the value group $\Delta''$ of $L'_\Delta(\theta)$ contains $\Delta'$ with index $d$.

Step 2: monomials. Let $h \in \Delta''$, and let $n$ be the order of $h + \Delta'$ in $\Delta''/\Delta'$. Then $n$ divides $d$, so $n$ is prime to $p$. Since $nh \in \Delta' = \Delta + \frac1p\Gamma_0$, the monomial $u^{nh}$ lies in $L'_\Delta$. Take $a \in L'_\Delta(\theta)$ with $\nu(a) = h$. Then $a^n = \varepsilon u^{nh}(1 + \eta)$ with $\varepsilon \in k^\times$, $\eta \in L'_\Delta(\theta)$ and $\nu(\eta) > 0$. The polynomial $X^n - (1 + \eta)$ has the simple residue root $1$, because $n$ is prime to $p$. The field $L'_\Delta(\theta)$ is henselian, so by Hensel's lemma it contains a root $\xi$. Then $(a/(u^h\xi\varepsilon^{1/n}))^n = 1$, so $a = \zeta u^h\xi\varepsilon^{1/n}$ for an $n$-th root of unity $\zeta \in k$. Hence $u^h \in L'_\Delta(\theta)$. So $L'_\Delta(u^{\Delta''}) \subseteq L'_\Delta(\theta)$. The left side has a ramification index at least $|\Delta''/\Delta'| = d$ over $L'_\Delta$, and the right side has degree $d$. So the two fields are equal.

Step 3: an admissible group. The group $\Delta''/\Gamma_0$ is finite. Since $\Delta \cap \frac1p\Gamma_0 = \Gamma_0$ (Lemma 9.41.1, part 1), $|\Delta'/\Gamma_0| = [\Delta : \Gamma_0]p^r$, so $|\Delta''/\Gamma_0| = d[\Delta : \Gamma_0]p^r$. Since $d$ and $[\Delta : \Gamma_0]$ are prime to $p$, the Sylow $p$-subgroup of $\Delta''/\Gamma_0$ has order $p^r$. It contains $\frac1p\Gamma_0/\Gamma_0$, which has order $p^r$, so the two are equal. Let $\Delta_2/\Gamma_0$ be the subgroup of the elements of order prime to $p$. A finite abelian group is the direct sum of its $p$-part and its part prime to $p$. So $\Delta'' = \Delta_2 + \frac1p\Gamma_0$, and $\Delta_2$ is admissible. Also $\Delta \subseteq \Delta_2$, because $[\Delta : \Gamma_0]$ is prime to $p$.

Step 4: $L'_\Delta(\theta) = L'_{\Delta_2}$. By Step 2, $L'_\Delta(\theta) = L_\Delta(u^{\Delta_2})(u^{g_1/p}, \dots, u^{g_r/p})$. The field $L_\Delta(u^{\Delta_2})$ is finite over $L_\Delta$, so it is henselian. It contains $B_{\Delta_2} = K_{\Delta_2}(Y)$, so it contains $L_{\Delta_2}$ by (Henselization). Conversely $L_\Delta \subseteq L_{\Delta_2}$ and $u^{\Delta_2} \subseteq K_{\Delta_2}$. So $L_\Delta(u^{\Delta_2}) = L_{\Delta_2}$, and $L'_\Delta(\theta) = L'_{\Delta_2}$. By Lemma 9.41.1, part 3, for $\Delta_2$, we have $\theta = \sum_\sigma u^{g_\sigma/p}\theta_\sigma$ with $\theta_\sigma \in L_{\Delta_2}$.

Step 5: the value. For $\rho \in R$ put $e_\rho = (-g_\rho - g_{-\rho})/p$. It lies in $\Gamma_0$, because $g_\rho + g_{-\rho} \in p\Gamma_0$. By (33.1),
$$Z = \sum_{\rho \in R}u^{g_{-\rho}/p}\big(u^{e_\rho}W_\rho\big).$$
The map $\rho \mapsto -\rho$ is injective. So the component of $Z$ at $\sigma = -\rho$ is $Z_{-\rho} = u^{e_\rho}W_\rho$, which lies in $H$, and the component at a $\sigma$ with $-\sigma \notin R$ is $0$. Fix $\rho \in R$ with $\rho \ne 0$. By Lemma 9.41.1, part 2, for $\Delta_2$,
$$\nu(Z - \theta) \le \frac{g_{-\rho}}p + \nu\big(u^{e_\rho}W_\rho - \theta_{-\rho}\big).$$
By Lemma 9.41.1, part 7, for $\Delta_2$, the distance of $u^{e_\rho}W_\rho$ to $L_{\Delta_2}$ is $e_\rho + g_\rho/p$, and it is not attained. Since $\theta_{-\rho} \in L_{\Delta_2}$,
$$\nu(Z - \theta) < \frac{g_{-\rho}}p + e_\rho + \frac{g_\rho}p = 0.$$
For the last claim: if $Z \in L'_\Delta$, then $\theta = Z$ has degree $1 < p$, and $\nu(Z - Z) = \infty$ is not negative. So $Z \notin L'_\Delta$. Its $p$-th power $Y$ lies in $L'_\Delta$, and a polynomial $X^p - a$ with no root in a field of characteristic $p$ is irreducible over it. So the degree is $p$. $\square$

For a polynomial $G$ over a field we write $G^{[i]}$ for its $i$-th Hasse derivative, defined by $G(X + T) = \sum_iG^{[i]}(X)T^i$. So $G^{[i]}(X) = \sum_{j \ge i}\binom jiA_jX^{j-i}$ for $G = \sum_jA_jX^j$.

**Lemma 9.41.3 (the chain of Hasse derivatives).** Let $\Delta$ be admissible, and assume that $R$ contains some $\rho \ne 0$. Let $c \in L_\Delta$ have $Y$-degree $l \ge 1$, and put
$$F(X) = \sum_{l'=0}^{l}A_{l'}X^{l'}, \qquad A_{l'} = \sum_\tau a_{\tau,l'}u^{g_\tau/p} \in L'_\Delta.$$
Then $x = c^{1/p} = F(Z)$, $A_l \ne 0$, and $F$ has degree $l$. For $0 \le i \le l$ put $\kappa_i = \nu(F^{[i]}(Z))$. Every $\kappa_i$ is finite, and
$$\kappa_0 < \kappa_1 < \cdots < \kappa_l.$$

Status: a result of this project from the research notes of round 30, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Taking $p$-th roots in (33.5) gives $x = \sum_{\tau,l'}a_{\tau,l'}u^{g_\tau/p}Z^{l'} = F(Z)$. The coefficient $A_l$ is not $0$, because some $a_{\tau,l}$ is not $0$ and the $u^{g_\tau/p}$ are linearly independent over $L_\Delta$ (Lemma 9.41.1, part 3).

The polynomial $F^{[i]}$ has degree $l - i$ and the leading coefficient $\binom liA_l$. This coefficient is not $0$, because $l \le p - 1$ and so $\binom li$ is prime to $p$. By Lemma 9.41.2, $Z$ has degree $p$ over $L'_\Delta$, and $F^{[i]}$ is a nonzero polynomial over $L'_\Delta$ of degree less than $p$. So $F^{[i]}(Z) \ne 0$, and $\kappa_i$ is finite.

Let $0 \le i < l$, and put $G = F^{[i]}$. Its ordinary derivative is $G' = (i + 1)F^{[i+1]}$, by the identity $\binom ji(j - i) = (i + 1)\binom j{i+1}$. Here $1 \le i + 1 \le p - 1$, so $i + 1$ is a unit in $\mathbb{F}_p$, and $\nu(G'(Z)) = \kappa_{i+1}$. Factor $G = C\prod_{j=1}^{l-i}(X - \theta_j)$ in $\mathbb{M}[X]$. Each $\theta_j$ is a root of a nonzero polynomial of degree $l - i < p$ over $L'_\Delta$, so it has degree less than $p$ over $L'_\Delta$, and $\nu(Z - \theta_j) < 0$ by Lemma 9.41.2. Also $Z \ne \theta_j$, since $G(Z) \ne 0$. Then
$$\frac{G'(Z)}{G(Z)} = \sum_{j=1}^{l-i}\frac1{Z - \theta_j},$$
and each summand has the value $-\nu(Z - \theta_j) > 0$. So $\nu(G'(Z)) - \nu(G(Z)) > 0$, that is, $\kappa_{i+1} > \kappa_i$. $\square$

**Theorem 9.41.4 (the inseparable half for every prime).** Assume (H0) and (H2). Let $p$ be any prime, let $\Delta$ be admissible, and let $c \in L_\Delta \setminus L_\Delta^p$. Then there is $d \in L_\Delta$ with $\nu(c^{1/p} - d) \notin \Delta$. So $L_\Delta(c^{1/p})/L_\Delta$ is ramified and not immediate.

Status: a result of this project from the research notes of round 30, checked by the referee report on them, after two wording repairs, which we apply: in Step 2 the element $w_M$ lies in $k((u^{\frac1p\Gamma_0})) \subseteq H'_\Delta$, and the remark after the proof says where (H0) is used. It settles Case B of Remark 9.33.34.

Lean: `Singularity.T5CaseBProof.caseBEveryPrimeStatement`, in the archive of the Lean library (`Archive/Singularity/Valuation/T5CaseBProof.lean`), with no named hypothesis, for every prime $p$ and every admissible $\Delta$, with Hahn series over $\mathbb{R}$ in place of $\mathbb{M}$ (tamnd/singularity-lean#1122). The proof gets the chain of Lemma 9.41.3 by induction on the degree, so it does not use Lemma 9.41.2.

*Proof.* Let $x = c^{1/p}$, and let $l$ be the $Y$-degree of $c$. If $l = 0$, this is Case 2 of the proof of Theorem 9.33.28. Let $l \ge 1$, and let $F$, $A_{l'}$ and $\kappa_i$ be as in Lemma 9.41.3. By (H0), Lemmas 9.41.2 and 9.41.3 apply.

Step 1: partial sums. For $M \ge 1$ put
$$Z_M = \sum_{n \le M}c_n^{1/p}u^{-\delta_n/p}, \qquad w_M = Z - Z_M = \sum_{n > M}c_n^{1/p}u^{-\delta_n/p}.$$
The monomials $u^{-\delta_n/p}$ lie in $L'_\Delta$, so $Z_M \in L'_\Delta$. Put $\gamma_M = \nu(w_M) = -\delta_{M+1}/p$. Then $\gamma_M < 0$, and $\gamma_M$ tends to $0$. Grouping the terms of $w_M$ by classes gives
$$w_M = \sum_{\rho \in R}u^{-g_\rho/p}T_\rho, \qquad T_\rho = \sum_{n > M,\ [\delta_n] = \rho}c_n^{1/p}u^{(g_\rho - \delta_n)/p}.$$
Each $T_\rho$ is $W_\rho$ minus a finite partial sum, and $T_\rho \ne 0$ because $\rho$ recurs. By (H0) every $\rho \in R$ is not $0$. So Lemma 9.41.1, part 7, gives $D(tu^eT_\rho) = \nu(t) + e + g_\rho/p$, not attained, for $t \in L_\Delta^\times$ and $e \in \Gamma_0$.

Step 2: the Taylor expansion. Put $b_i = F^{[i]}(Z_M) \in L'_\Delta$. Then
$$x = F(Z_M + w_M) = \sum_{i=0}^{l}b_iw_M^i.$$
We choose $M$ large. By Taylor's formula for $F^{[i]}$, with $(F^{[i]})^{[j]} = \binom{i+j}iF^{[i+j]}$,
$$b_i = F^{[i]}(Z - w_M) = \sum_{j \ge 0}\binom{i+j}iF^{[i+j]}(Z)(-w_M)^j.$$
The summands with $j \ge 1$ have values at least $\kappa_{i+j} + j\gamma_M$. By Lemma 9.41.3, $\kappa_{i+j} > \kappa_i$, and $\gamma_M$ tends to $0$. There are finitely many pairs $(i, j)$. So for $M$ large every such value is greater than $\kappa_i$, and $\nu(b_i) = \kappa_i$ for all $i$. Enlarging $M$, we may also assume that $\kappa_i + i\gamma_M > \kappa_1$ for $2 \le i \le l$. Fix such an $M$, and put
$$\mathrm{Rem} = \sum_{i=2}^{l}b_iw_M^i, \qquad \text{so that} \qquad x = b_0 + b_1w_M + \mathrm{Rem} \quad \text{and} \quad \nu(\mathrm{Rem}) > \kappa_1.$$
All terms lie in $H'_\Delta$, because $L'_\Delta \subseteq H'_\Delta$ and $w_M$ lies in $k((u^{\frac1p\Gamma_0})) \subseteq H'_\Delta$.

Step 3: components. Write $b_1 = \sum_\tau u^{g_\tau/p}b_{1,\tau}$ with $b_{1,\tau} \in L_\Delta$ (Lemma 9.41.1, part 3). Put $N_\tau = \nu(b_{1,\tau}) + g_\tau/p$, with $N_\tau = \infty$ if $b_{1,\tau} = 0$. The finite $N_\tau$ lie in different cosets of $\Delta$, so they are pairwise different, and their minimum is $\nu(b_1) = \kappa_1$ (Lemma 9.41.1, part 2). Let $\tau^*$ be the unique index with $N_{\tau^*} = \kappa_1$. Then
$$b_1w_M = \sum_{\tau,\rho}u^{(g_\tau - g_\rho)/p}b_{1,\tau}T_\rho, \qquad \frac{g_\tau - g_\rho}p = \frac{g_{\tau-\rho}}p + e(\tau, \rho).$$
So the component of $b_1w_M$ at $\sigma$ is
$$(b_1w_M)_\sigma = \sum_{\rho \in R}u^{e(\sigma+\rho,\rho)}b_{1,\sigma+\rho}T_\rho.$$
By Step 1, the term of $\rho$, if $b_{1,\sigma+\rho} \ne 0$, has
$$D = \nu(b_{1,\sigma+\rho}) + e(\sigma + \rho, \rho) + \frac{g_\rho}p = N_{\sigma+\rho} - \frac{g_\sigma}p,$$
and this distance is not attained.

Step 4: a component with a small distance. By (H2) there is $\rho_1 \in R$ with $\rho_1 \ne \tau^*$. Put $\sigma_1 = \tau^* - \rho_1$, so $\sigma_1 \ne 0$. In $(b_1w_M)_{\sigma_1}$ the term of $\rho_1$ has $D = N_{\tau^*} - g_{\sigma_1}/p = \kappa_1 - g_{\sigma_1}/p$, not attained. Every other term, with $\rho \ne \rho_1$, has $\sigma_1 + \rho \ne \tau^*$, so its distance $N_{\sigma_1+\rho} - g_{\sigma_1}/p$ is greater than $\kappa_1 - g_{\sigma_1}/p$. By Lemma 9.41.1, part 2, the component $\mathrm{Rem}_{\sigma_1}$ has a value at least $\nu(\mathrm{Rem}) - g_{\sigma_1}/p > \kappa_1 - g_{\sigma_1}/p$, so its distance is greater than $\kappa_1 - g_{\sigma_1}/p$, since $0 \in L_\Delta$. The component $(b_0)_{\sigma_1}$ lies in $L_\Delta$. By Lemma 9.41.1, parts 5 and 6,
$$D(x_{\sigma_1}) = \kappa_1 - \frac{g_{\sigma_1}}p, \quad \text{not attained}.$$
So $x_{\sigma_1} \notin L_\Delta$, and $\nu(x_{\sigma_1}) < D(x_{\sigma_1})$ by Lemma 9.41.1, part 4. Hence
$$m \le \frac{g_{\sigma_1}}p + \nu(x_{\sigma_1}) < \kappa_1.$$

Step 5: the component $0$. In $(b_1w_M)_0$ the term of $\rho$ has the distance $N_\rho \ge \kappa_1$. The component $\mathrm{Rem}_0$ has a value greater than $\kappa_1$, and $(b_0)_0$ lies in $L_\Delta$. So $D(x_0) \ge \kappa_1 > m$ by Lemma 9.41.1, part 5. Choose $d \in L_\Delta$ with $\nu(x_0 - d) > m$. By (33.7), $\nu(x - d) = m$. This $m$ is finite, and it is not in $\Delta$, because it lies in the coset $g_\sigma/p + \Delta$ of some $\sigma \ne 0$.

The last claim: the value group of $L_\Delta(x)$ contains $m$, which is not in $\Delta$. $\square$

Four remarks on the proof. First, for $l = 1$ we have $\mathrm{Rem} = 0$ and $b_1 = A_1$, and the proof is the proof of Case 1 of Theorem 9.33.28. Second, the proof never computes the distance of a product $W_\rho W_{\rho'}$, and it does not use Theorem 9.34.15. Third, the ties of Remark 9.34.17 are terms from $Y^1$ and from $Y^2$ with equal distances in one coset. In the expansion around $Z_M$ they do not arise. The part of the products $W_\rho W_{\rho'}$ that reaches the class series goes into $b_1w_M$, where every coefficient $b_{1,\tau}$ is an element of $L_\Delta$ with an exact value. The rest goes into $\mathrm{Rem}$, which is smaller than everything that matters. Fourth, (H2) enters only in Step 4. (H0) enters through Lemma 9.41.1, part 7, and Step 3, and it also makes Lemmas 9.41.2 and 9.41.3 applicable, which need some $\rho \ne 0$ in $R$.

**Corollary 9.41.5 (consequences of Case B).**

1. Assume (H0) and (H2), and let $\Delta$ be admissible. Then $L_\Delta$ has no proper immediate purely inseparable algebraic extension.
2. Proposition 9.33.32 holds with (H0) and (H2) in place of (T): if (H0) and (H2) hold, $\Delta$ is admissible, $x \in H_\Delta$ and $x^p \in L_\Delta$, then $x \in L_\Delta$.
3. Let $(\delta_n)$ satisfy (H1'), (H2) and (SEP), with any $p$ and any $c_n \in k^\times$. Then $Y$ is transcendental over $K_0$, and:
   - $L$ is algebraically maximal;
   - $L$ is relatively algebraically closed in $H$, and every element of $H$ that is algebraic over $B$ lies in the closure of $B$;
   - no $L_\Delta$ has an immediate Artin-Schreier extension.

   So item 4 of Theorem 9.33.37 holds without condition, and item 3 of that theorem and Corollary 9.33.33 hold without (T). The example E5 of Example 9.33.38 ($p = 3$, $\delta_n = (7 - 4\sqrt3)^n$) is algebraically maximal.
4. Under the hypotheses of part 3, regime (A) for $B$ is empty, for every $p$.
5. Under the hypotheses of part 3, every generalized Hahn datum $(Y, z)$ with this $Y$, with any $\tau$, has M($F^\flat$) and M($F^\sharp$), $F^\flat$ lies in cell 3, and neither $F^\flat$ nor $F^\sharp$ lies in (O2). Every datum of Hahn type with this $Y$ lies in cell 3 with the good pair $(t_2, t_1)$ and has M. This is Corollary 9.33.54 for every $p$, with (H1') in place of (H0).

Status: a result of this project from the research notes of round 30, checked by the referee report on them, after a wording repair, which we apply: part 2 replaces the hypothesis (T) of Proposition 9.33.32 by (H0) and (H2). It does not strengthen that proposition, which needs neither (H0) nor (H2), and Proposition 9.33.32 stays as it is. Example 9.76.5 uses part 3 for the sharp data of a generalized Hahn datum, where it reduces (SEP) of Definition 9.24.17 to (DEG-p).

Lean: parts 1 and 2 are proved under (H0) and (H2), with no named hypothesis, in the archive of the Lean library (`Archive/Singularity/Valuation/T5CaseBProof.lean`, tamnd/singularity-lean#2975). Part 2 is `Singularity.T5CaseBProof.mem_of_pow_mem_LD`. Part 1 is `Singularity.T5CaseBProof.exists_orderTop_not_mem_LD`, in the form of the proof: if $y \notin L_\Delta$ and $y^{p^s} \in L_\Delta$, then $L_\Delta(y)$ has an element whose value is not in $\Delta$. Both apply Theorem 9.41.4 (`Singularity.T5CaseBProof.caseBEveryPrimeStatement`). Parts 3 to 5 are not in Lean.

*Proof.* (1) Let $F/L_\Delta$ be a proper immediate purely inseparable extension. Take $y \in F \setminus L_\Delta$, and let $s$ be least with $y^{p^s} \in L_\Delta$. Then $s \ge 1$, $x = y^{p^{s-1}} \in F$, and $c = x^p$ lies in $L_\Delta \setminus L_\Delta^p$: if $c = a^p$ with $a \in L_\Delta$, then $x = a$, against the choice of $s$. By Theorem 9.41.4 the value group of $L_\Delta(x) \subseteq F$ contains a value outside $\Delta$. This contradicts immediacy. This is the proof of Theorem 9.33.29, with Theorem 9.41.4 in place of Theorem 9.33.28.

(2) Let $c = x^p$. If $c = a^p$ with $a \in L_\Delta$, then $x = a$. Otherwise Theorem 9.41.4 gives $d \in L_\Delta$ with $\nu(x - d) \notin \Delta$. But $x - d \in H_\Delta$, so its value lies in $\Delta$ or is infinite. This is a contradiction.

(3) $Y$ is transcendental over $K_0$ by Lemma 9.33.6, part 1. (H1') implies (H0). By Theorem 9.33.18 the removal lemma holds for every admissible $\Delta$. By part 1 no $L_\Delta$ has an immediate purely inseparable extension of degree $p$. Theorem 9.33.24, parts 1 to 3, gives the three claims. The proof of Corollary 9.33.33 uses (T) only through Proposition 9.33.32 at $\Delta = \Gamma_0$, and part 2 replaces that step. The example E5 satisfies (H1) with the first coordinate as $\chi$, hence (H1'), and also (H2) and (SEP) (Example 9.33.38).

(4) By part 3, $h(B) = L$ is algebraically maximal. By Proposition 9.33.40, regime (A) for $B$ is then empty.

(5) The pair $(Y, z)$ is a generalized Hahn datum with $e_n = -\delta_n$ and $\lambda = 0$. Since $h(B)$ is algebraically maximal by part 3, Proposition 9.39.7 gives cell 3 for $F^\flat$, M($F^\flat$) and M($F^\sharp$), for every $\tau$. A field with M is not in (O2) (Remark 9.19.1). A datum of Hahn type is a generalized Hahn datum with $\lambda = 0$ and $z \in H$, and its field is $F^\flat$. By part 4, $z$ is not in regime (A), so it lies in regime (b0) or (b1), and Corollary 9.39.8, part 1, gives cell 3 with the good pair $(t_2, t_1)$ and M. For $p = 2$, (H1') is (H0), so this is Corollary 9.33.54. $\square$

Section 9.48 carries parts 1 and 3 to the second level through the canonical series of Section 9.37. With $\lambda_1 \in \Gamma$, (H0) and (H2) for the series of $t_1$ make $N_1$ p.i.-maximal, so no purely inseparable step of $N_2$ is descended for $(t_1, t_2)$ (Corollary 9.48.3). With (H1'), (H2) and (SEP) for the series of a first coordinate $s_1$, the pair $(s_1, s_2)$ is a henselian good pair (Corollary 9.48.10).

So under (H1'), (H2) and (SEP) the base side of Section 9.33 is complete for every prime. Theorem 9.34.15 stays true, but no result depends on it any more.

**Example 9.41.6 (E5 with $p = 3$).** Let $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt3$ with the basis $1, \sqrt3$, $\delta_n = (7 - 4\sqrt3)^n$, $c_n = 1$ and $\Delta = \Gamma_0$. Write $(a, b)$ for $a + b\sqrt3$. The classes of $\delta_1, \delta_2, \delta_3$ are $(1, 2)$, $(1, 1)$, $(1, 0)$, with period $3$, so $R = \{(1,0), (1,1), (1,2)\}$, and (H0), (H1') and (H2) hold (Example 9.33.38). Take $c = uY + u^2Y^2$. Its $Y$-degree is $2$, so it is in Case B. In (33.5) the term $uY$ has $\tau = (1, 0)$ and $l = 1$, and the term $u^2Y^2$ has $\tau = (2, 0)$ and $l = 2$. So $x = c^{1/3} = F(Z)$ with
$$F(X) = u^{1/3}X + u^{2/3}X^2, \qquad \nu(Z) = -\frac{\delta_1}3 = \frac{-7 + 4\sqrt3}3.$$

1. $\kappa_2 = \nu(u^{2/3}) = \frac23$.
2. $F'(Z) = u^{1/3} + 2u^{2/3}Z$. The two terms have the values $\frac13$ and $\frac23 + \nu(Z) = \frac{-5 + 4\sqrt3}3 \approx 0.643$. So $\kappa_1 = \frac13$.
3. $F(Z) = u^{1/3}Z(1 + u^{1/3}Z)$, and $\nu(u^{1/3}Z) = \frac{-6 + 4\sqrt3}3 \approx 0.309$ is positive. So $\kappa_0 = \frac{-6 + 4\sqrt3}3$.

So $\kappa_0 < \kappa_1 < \kappa_2$, as Lemma 9.41.3 says. The roots of $F$ are $0$ and $-u^{-1/3}$, and the summands $1/(Z - \theta_j)$ of the proof of Lemma 9.41.3 for $i = 0$ have the values $-\nu(Z) \approx 0.024$ and $\frac13$, both positive. For large $M$, $b_1 = u^{1/3} + 2u^{2/3}Z_M$. The term $u^{(2 - \delta_n)/3}$ of $2u^{2/3}Z_M$ lies in the coset of $(2, 0) - [\delta_n]$. This gives
$$N_{(1,0)} = \frac13, \qquad N_{(1,1)} = \frac{2 - \delta_1}3 = \frac{-5 + 4\sqrt3}3 \approx 0.643, \qquad N_{(1,2)} = \frac{2 - \delta_2}3 \approx 0.665,$$
and $\tau^* = (1, 0)$. Take $\rho_1 = (1, 2)$, which gives $\sigma_1 = (0, 1)$. Then $D(x_{(0,1)}) = \frac13 - \frac{\sqrt3}3$, not attained, $m < \frac13$ and $D(x_0) \ge \frac13$. So $\nu(x - d) = m \notin \Gamma_0$ for a suitable $d \in L$, and $L(x)/L$ is ramified.

Status: a result of this project from the research notes of round 30, checked by the referee report on them, which recomputed the values with exact arithmetic. No proof rests on that computation.

This statement is not in Lean.

The coset $\sigma = (0, 1)$ is the coset of Remark 9.34.17. There it is reached by $(\tau, \rho) = ((1,0), (1,2))$ from $Y^1$ and by $(\tau', \rho_1, \rho_2) = ((2,0), (1,0), (1,2))$ from $Y^2$. This $c$ has terms of both kinds. In the proof of Theorem 9.41.4 the $Y^2$ term reaches that coset in two ways. It enters $b_1 = F'(Z_M)$ as the summand $2u^{2/3}Z_M$, which is an element of $L'_\Delta$. It also enters $\mathrm{Rem} = u^{2/3}w_M^2$, of value $\frac23 + 2\gamma_M > \kappa_1$. So no comparison of distances of products is needed.

### Part C. The Artin-Schreier test

Let $R = \{\rho_0\}$ have one element. Then $L$ has the immediate purely inseparable extension $L(W)$ with $W = W_{\rho_0}$ (Proposition 9.33.30). The question of Section 9.34 asks whether every element of $B^{ac}$ at a finite and not attained distance from $h(B)$ comes from $W$. "The next step" of Section 9.37 proposes a test: take a root of $X^2 - X - u^{-\gamma}W$, with $2\gamma > 1$ and $\nu(u^{-\gamma}W) \in 2\Gamma_0$, for $\delta_n = \lambda^{2n}$, and ask whether it gives an immediate extension of $L(W)$. Section 9.37 writes $Z$ for the element we call $W$ here. We answer the test in the negative for every $p$, under an arithmetic condition. The tool is an old one: an Artin-Schreier root whose equation has a leading value outside $p\Delta$ is ramified.

**Lemma 9.41.7 (Artin-Schreier roots with a value outside $p\Delta$).**

1. Let $K \subseteq \mathbb{M}$ be a field with the value group $\Delta_K$. Let $a, c \in K$ with $v = \nu(a - \varphi(c)) < 0$ and $v \notin p\Delta_K$, and let $\theta \in \mathbb{M}$ be a root of $X^p - X - a$. Then:
   - $\nu(\theta - c) = v/p$, which is not in $\Delta_K$;
   - $[K(\theta) : K] = p$, and $K(\theta)/K$ has ramification index $p$, so it is not immediate;
   - $\operatorname{dist}(\theta, K) = v/p$, and it is attained at $c$.

   The value $v/p$ lies in the value group of every subfield of $\mathbb{M}$ that contains $\theta$ and $c$.
2. (Finite cleaning.) Let $a \in H$, and let $b \le 0$ be a real number such that $\operatorname{supp}(a) \cap (-\infty, b)$ is finite. Then there is $c \in K_0$, a finite sum of monomials $\alpha u^{h'}$ with $\alpha \in k$ and $h' \in \Gamma_0$ negative, such that $a' = a - \varphi(c)$ satisfies one of these:
   - $\nu(a') \ge b$;
   - $\nu(a') < b$ and $\nu(a') \notin p\Gamma_0$.

   Also, put $P_0 = \{h/p^j : h \in \operatorname{supp}(a) \cap (-\infty, b),\ j \ge 1,\ h/p^j \in \Gamma_0\}$. Then $a'$ and $a$ have the same coefficient at every exponent outside $(\operatorname{supp}(a) \cap (-\infty, b)) \cup P_0$.

Status: a result of this project from the research notes of round 30, checked by the referee report on them, after a repair, which we apply: part 2 allows $b \le 0$, and the set $P_0$ contains only the numbers $h/p^j$ that lie in $\Gamma_0$, so that it is finite.

This statement is not in Lean.

*Proof.* (1) Put $\theta' = \theta - c$. Then $\varphi(\theta') = a - \varphi(c)$, of value $v < 0$. If $\nu(\theta') \ge 0$, then $\nu(\varphi(\theta')) \ge 0$, which is false. So $\nu(\theta') < 0$. Then $\nu(\theta'^p) = p\nu(\theta') < \nu(\theta')$, and $v = p\nu(\theta')$. So $\nu(\theta - c) = v/p$. It is not in $\Delta_K$, because $v \notin p\Delta_K$. So $\theta \notin K$. An Artin-Schreier polynomial with no root in $K$ is irreducible over $K$ (Exercise 3 of Section 9.37), so the degree is $p$. The value group of $K(\theta)$ contains $v/p$, whose class modulo $\Delta_K$ has order $p$, since $v \in \Delta_K$. So the ramification index is $p$. For $d \in K$ the value $\nu(c - d)$ lies in $\Delta_K$ or is infinite, so it differs from $v/p$, and $\nu(\theta - d) = \min(v/p, \nu(c - d)) \le v/p$, with equality at $d = c$. The last sentence holds because $\theta - c$ lies in every such subfield.

(2) Put $a_0 = a$. As long as the least exponent $h$ of $a_j$ satisfies $h < b$ and $h \in p\Gamma_0$, define $a_{j+1}$ as follows. Let $\beta$ be the coefficient of $a_j$ at $h$, let $\alpha = \beta^{1/p} \in k$, and put
$$a_{j+1} = a_j - \varphi(\alpha u^{h/p}) = a_j - \beta u^h + \alpha u^{h/p}.$$
This removes the term at $h$ and adds a term at $h/p$. Here $h/p \in \Gamma_0$, and $h < h/p < 0$, because $h < b \le 0$. All other exponents of $a_j$ are greater than $h$. So the least exponent of $a_{j+1}$ is greater than that of $a_j$.

Put $P = (\operatorname{supp}(a) \cap (-\infty, b)) \cup P_0$. The set $P_0$ is finite, because $\operatorname{supp}(a) \cap (-\infty, b)$ is finite and each nonzero $h \in \Gamma_0$ lies in $p^j\Gamma_0$ for only finitely many $j$ (Lemma 9.33.1, part 3, with $\Delta = \Gamma_0$). So $P$ is finite. By induction on $j$, every exponent of $a_j$ below $b$ lies in $P$, and $a_j$ differs from $a$ only at exponents in $P$. Indeed, the new exponent $h/p$ of $a_{j+1}$ comes from an exponent $h < b$ of $a_j$ in $P$. If $h \in \operatorname{supp}(a)$, then $h/p \in P_0$. If $h = h_0/p^i \in P_0$, then $h/p = h_0/p^{i+1}$ lies in $\Gamma_0$, so it lies in $P_0$. The least exponents of $a_0, a_1, \dots$ increase strictly and lie in the finite set $P$ as long as they are less than $b$. So the process stops after at most $|P|$ steps. When it stops, $a_j = 0$, or the least exponent of $a_j$ is at least $b$, or it is less than $b$ and not in $p\Gamma_0$. Put $c = \sum\alpha u^{h/p}$ over the steps. Each $h/p$ is a negative element of $\Gamma_0$, so $c \in K_0$. $\square$

In rank $2$ the next lemma is Lemma 9.21.18. We need it in every rank $r$.

**Lemma 9.41.8 (supports in $K_0$ in every rank).** Every $f \in K_0$ has only finitely many support points below any real bound.

Status: a result of this project from the research notes of round 30, checked by the referee report on them. It is elementary.

This statement is not in Lean.

*Proof.* Let $f \ne 0$. Write $f = P/Q$ with $P, Q \in k[u^{\pm g_1}, \dots, u^{\pm g_r}]$, and $Q = \beta u^q(1 - \epsilon)$, where $\beta u^q$ is the leading monomial of $Q$ and $\epsilon$ is a finite sum of monomials with positive exponents. Then $1/(1 - \epsilon) = \sum_j\epsilon^j$. Its support lies in the additive monoid generated by the finitely many exponents of $\epsilon$. These are positive reals with a least element $e_{\min} > 0$. A sum of these generators below a bound $t$ has at most $t/e_{\min}$ terms, so the monoid has only finitely many elements below $t$. The element $f = \beta^{-1}u^{-q}P\sum_j\epsilon^j$ is a finite sum of shifted copies of this series. $\square$

The setting of the test. Let $R = \{\rho_0\}$, and put $g = g_{\rho_0}$ and $W = W_{\rho_0}$. By Proposition 9.33.30, $W \in H$, $W^p = u^gY$, and $L(W)/L$ is an immediate purely inseparable extension of degree $p$. Let $s \in k^\times$, $\gamma \in \Gamma_0$ and $f \in K_0$, and put
$$a = su^{-\gamma}W + f \in B(W) \subseteq L(W).$$
Let $\theta \in \mathbb{M}$ be a root of $X^p - X - a$. Put
$$\varepsilon_n = -\gamma + \frac{g - \delta_n}p, \qquad \varepsilon_\infty = \frac gp - \gamma.$$
Then $u^{-\gamma}W = \sum_nc_n^{1/p}u^{\varepsilon_n}$, and the $\varepsilon_n$ increase strictly to $\varepsilon_\infty$. If $\rho_0 \ne 0$, then $g/p \notin \Gamma_0$, so $\varepsilon_\infty \notin \Gamma_0$, and in particular $\varepsilon_\infty \ne 0$. Consider the condition

- (D2) for $\gamma$: infinitely many $\delta_n$ lie outside $g - p\gamma + p^2\Gamma_0$.

**Theorem 9.41.9 (the Artin-Schreier test is negative).** In this setting:

1. Let $\varepsilon_\infty < 0$, and assume (D2) for $\gamma$. Then there is $c \in K_0$ such that $v = \nu(a - \varphi(c))$ is negative and lies in $\Gamma_0 \setminus p\Gamma_0$. Hence:
   - $\nu(\theta - c) = v/p$, which lies in $\frac1p\Gamma_0 \setminus \Gamma_0$, and so in no admissible $\Delta$;
   - for every field $K \subseteq \mathbb{M}$ that contains $K_0$ and $a$ and whose value group lies in an admissible $\Delta$, the extension $K(\theta)/K$ has degree $p$ and is ramified. Examples are $K = L(W)$, $K = L_\Delta(W)$ and $K = L(W)(z)$ for $z \in H$;
   - $\theta$ lies in no immediate extension of $K_0$ inside $\mathbb{M}$, and in particular in no field $F^h$ of a generalized Hahn datum;
   - $\operatorname{dist}(\theta, L) = v/p$, and it is attained at $c$.
2. Let $\varepsilon_\infty > 0$. Then for every henselian field $K \subseteq \mathbb{M}$ that contains $K_0$ and $a$ and whose value group lies in an admissible $\Delta$, either $\theta \in K$, or $K(\theta)/K$ is ramified of degree $p$. In particular $L(W)(\theta)/L(W)$ is not a proper immediate extension.
3. (D2) holds for every $\gamma \in \Gamma_0$ if and only if at least two classes of $\Gamma_0/p^2\Gamma_0$ contain infinitely many $\delta_n$. If only one class recurs modulo $p^2\Gamma_0$, then (D2) fails for every $\gamma$ in one coset of $p\Gamma_0$, and that coset contains elements $\gamma$ with $\varepsilon_\infty < 0$.
4. Let $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\delta_n = \lambda^{2n}$ with $\lambda = \sqrt2 - 1$, and any $c_n \in k^\times$ (the example E2). Then $R = \{[1]\}$, $g = 1$, and (D2) holds for every $\gamma$. So for every $\gamma \in \Gamma_0$, every $s \in k^\times$ and every $f \in K_0$, the extension $L(W)(\theta)/L(W)$ is not a proper immediate extension. When $2\gamma > 1$ it is ramified of degree $2$, with an element $c$ as in part 1. This answers the test of "The next step" of Section 9.37 in the negative.

Status: a result of this project from the research notes of round 30, checked by the referee report on them, after a repair, which we apply: part 2 uses the cleaning of Lemma 9.41.7, part 2, with $b = 0$, which the repaired form of that lemma allows.

This statement is not in Lean.

*Proof.* (1) The support of $a$ lies in $\{\varepsilon_n : n \ge 1\} \cup \operatorname{supp}(f)$. Since $\varepsilon_\infty < 0$, we have $p\varepsilon_\infty < \varepsilon_\infty$. Choose $\eta > 0$ with $p\varepsilon_\infty < \varepsilon_\infty - \eta$. The set
$$S = \big(\{\varepsilon_n : n \ge 1\} \cup \operatorname{supp}(f)\big) \cap (-\infty, \varepsilon_\infty - \eta]$$
is finite: only finitely many $\varepsilon_n$ are at most $\varepsilon_\infty - \eta$, and $\operatorname{supp}(f)$ has only finitely many points below any bound (Lemma 9.41.8). The set $E_S = \{y/p^j : y \in S,\ j \ge 1\} \cap (-\infty, \varepsilon_\infty)$ is finite, because for each $y < 0$ the numbers $y/p^j$ increase to $0 > \varepsilon_\infty$. We have
$$\varepsilon_N \in p\Gamma_0 \iff \frac{g - \delta_N}p - \gamma \in p\Gamma_0 \iff \delta_N \in g - p\gamma + p^2\Gamma_0.$$
By (D2), infinitely many $N$ have $\varepsilon_N \notin p\Gamma_0$. The $\varepsilon_n$ are pairwise different, so we can choose such an $N$ with three more properties. First, $\varepsilon_N \notin \operatorname{supp}(f)$. This excludes finitely many $N$, because $\varepsilon_N < \varepsilon_\infty$ and $\operatorname{supp}(f)$ has finitely many points below $\varepsilon_\infty$. Second, $p\varepsilon_N < \varepsilon_\infty - \eta$, which holds for all large $N$. Third, $\varepsilon_N \notin E_S$, which excludes finitely many $N$.

Apply Lemma 9.41.7, part 2, with $b = \varepsilon_N$. The set $\operatorname{supp}(a) \cap (-\infty, \varepsilon_N)$ is finite, since it lies in $\{\varepsilon_n : n < N\} \cup (\operatorname{supp}(f) \cap (-\infty, \varepsilon_\infty))$. We get $c \in K_0$ and $a' = a - \varphi(c)$. If $\nu(a') < \varepsilon_N$, then $\nu(a')$ is negative and not in $p\Gamma_0$, and we are done. Otherwise $\nu(a') \ge \varepsilon_N$. By the last clause of that lemma, the coefficient at $\varepsilon_N$ changes only if $\varepsilon_N = h/p^j$ with $j \ge 1$ and $h \in \operatorname{supp}(a)$, $h < \varepsilon_N$. Then $h = p^j\varepsilon_N \le p\varepsilon_N < \varepsilon_\infty - \eta$, so $h \in S$ and $\varepsilon_N \in E_S$, which we excluded. So the coefficient of $a'$ at $\varepsilon_N$ is that of $a$, namely $sc_N^{1/p} \ne 0$. Hence $\nu(a') = \varepsilon_N$, which is negative and not in $p\Gamma_0$.

Let $\Delta$ be admissible. Then $v \in \Gamma_0 \setminus p\Gamma_0$, so $v \notin p\Delta$, because $p\Delta \cap \Gamma_0 = p\Gamma_0$ (Lemma 9.41.1, part 1). So $v \notin p\Delta_K$ for every group $\Delta_K \subseteq \Delta$ that contains $v$, and Lemma 9.41.7, part 1, gives the first two items. The value $v/p$ is not in $\Gamma_0$, and it lies in no admissible $\Delta$, since $\Delta \cap \frac1p\Gamma_0 = \Gamma_0$. The fields named in the second item lie in $H$ or in $H_\Delta$, so their value groups lie in $\Delta$. For the third item: an immediate extension of $K_0$ has the value group $\Gamma_0$, it contains $c$, and $v/p \notin \Gamma_0$. The field $F^h$ of a generalized Hahn datum is immediate over $K_0$. For the fourth item: $L \subseteq H$, so for $d \in L$ the value $\nu(c - d)$ lies in $\Gamma_0$ or is infinite, and $\nu(\theta - d) = \min(v/p, \nu(c - d)) \le v/p$, with equality at $d = c$.

(2) Only finitely many $\varepsilon_n$ are negative, since they increase to $\varepsilon_\infty > 0$, and $f$ has only finitely many negative support points (Lemma 9.41.8). So $\operatorname{supp}(a) \cap (-\infty, 0)$ is finite. Apply Lemma 9.41.7, part 2, with $b = 0$, and let $a' = a - \varphi(c)$. If $\nu(a')$ is negative and not in $p\Gamma_0$, then Lemma 9.41.7, part 1, gives a ramified extension of degree $p$, as in part 1. Otherwise $\nu(a') \ge 0$. The reduction of $X^p - X - a'$ is $X^p - X - \bar r$ with $\bar r \in k$, and it has $p$ simple roots in $k$. The field $K$ is henselian and contains $a'$, so by Hensel's lemma $X^p - X - a'$ has a root $\theta_1 \in K$. The roots of $X^p - X - a$ are $c + \theta_1 + i$ with $i \in \mathbb{F}_p$, so they lie in $K$. The field $L(W)$ is henselian, being finite over $L$.

(3) (D2) fails for $\gamma$ if and only if all but finitely many $\delta_n$ lie in the single class $g - p\gamma + p^2\Gamma_0$. If two classes recur modulo $p^2\Gamma_0$, this never happens. Suppose that only one class $C$ recurs modulo $p^2\Gamma_0$. By the normalization every $\delta_n$ lies in $g + p\Gamma_0$. So $C = g + p\gamma_0 + p^2\Gamma_0$ for some $\gamma_0 \in \Gamma_0$. For $\gamma \in -\gamma_0 + p\Gamma_0$ we get $g - p\gamma + p^2\Gamma_0 = C$, so (D2) fails. This coset is not bounded above, so it contains elements $\gamma > g/p$, that is, with $\varepsilon_\infty < 0$.

(4) $R = \{[1]\}$ and $g = 1$ are in Example 9.33.31, part 1. The group $\Gamma_0 = \mathbb{Z}[\sqrt2]$ is a ring, and $\lambda^4 = 17 - 12\sqrt2 = 1 + 4(4 - 3\sqrt2)$. So $\delta_{n+2} - \delta_n = (\lambda^4 - 1)\delta_n$ lies in $4\Gamma_0$, and the classes modulo $4\Gamma_0$ have period at most $2$. The numbers $\delta_1 = 3 - 2\sqrt2$ and $\delta_2 = 17 - 12\sqrt2$ differ by $14 - 10\sqrt2$, which is not in $4\Gamma_0$. So the two classes $(3, 2)$ and $(1, 0)$ recur modulo $4\Gamma_0$, and part 3 gives (D2) for every $\gamma$. Since $\frac12 \notin \Gamma_0$, every $\gamma$ has $2\gamma > 1$ or $2\gamma < 1$. In the first case $\varepsilon_\infty = \frac12 - \gamma < 0$ and part 1 applies. In the second case part 2 applies, with $K = L(W)$. $\square$

**Example 9.41.10 (explicit instances).** Take E2 as in Theorem 9.41.9, part 4, with $c_n = 1$, $s = 1$ and $f = 0$. Then $\varepsilon_n = -\gamma + (1 - \lambda^{2n})/2$. We use $\lambda^2 = 3 - 2\sqrt2$, $\lambda^4 = 17 - 12\sqrt2$, $\lambda^6 = 99 - 70\sqrt2$ and $\lambda^8 = 577 - 408\sqrt2$.

1. Let $\gamma = 1 + \sqrt2$. Then $\varepsilon_1 = -2$, which lies in $2\Gamma_0$, $\varepsilon_2 = -9 + 5\sqrt2$ and $\varepsilon_\infty = -\frac12 - \sqrt2$. Here $\varepsilon_2 < -1$, since $50 < 64$. Take $c = u^{-1}$. Then $\varphi(u^{-1}) = u^{-2} - u^{-1}$, and the term $u^{\varepsilon_1} = u^{-2}$ of $a$ cancels. What remains is $u^{-1}$ and the terms $u^{\varepsilon_n}$ with $n \ge 2$. Since $\varepsilon_2 < \varepsilon_3 < \cdots < \varepsilon_\infty < -1$, the least exponent is $\varepsilon_2$. Its coordinates are odd, so $v = -9 + 5\sqrt2 \notin 2\Gamma_0$, and $\nu(\theta - u^{-1}) = (-9 + 5\sqrt2)/2$.
2. Let $\gamma = 11\sqrt2 - 15$. Then $2\gamma > 1$, since $22\sqrt2 > 31$, that is $968 > 961$. The first exponents are
$$\varepsilon_1 = 14 - 10\sqrt2, \quad \varepsilon_2 = 7 - 5\sqrt2 = \frac{\varepsilon_1}2, \quad \varepsilon_3 = -34 + 24\sqrt2, \quad \varepsilon_4 = -273 + 193\sqrt2,$$
and $\varepsilon_\infty = \frac{31}2 - 11\sqrt2 \approx -0.0563$. Here $\varepsilon_3 < \varepsilon_4$, since $239^2 = 57121 < 57122 = 2 \cdot 169^2$, and $\varepsilon_4 < \varepsilon_3/2$, since $2 \cdot 181^2 = 65522 < 65536 = 256^2$. Subtracting $\varphi(u^{\varepsilon_2}) = u^{\varepsilon_1} - u^{\varepsilon_2}$ removes $u^{\varepsilon_1}$ and turns $u^{\varepsilon_2}$ into $2u^{\varepsilon_2} = 0$. The least exponent is then $\varepsilon_3$, which lies in $2\Gamma_0$. Subtracting $\varphi(u^{\varepsilon_3/2}) = u^{\varepsilon_3} - u^{\varepsilon_3/2}$ removes it and adds $u^{\varepsilon_3/2}$. The exponents left are $\varepsilon_4 < \varepsilon_5 < \cdots$ and $\varepsilon_3/2 > \varepsilon_4$. So with $c = u^{7 - 5\sqrt2} + u^{-17 + 12\sqrt2}$ the element $a - \varphi(c)$ has the leading exponent $v = \varepsilon_4 = -273 + 193\sqrt2$, whose coordinates are odd. So $v \notin 2\Gamma_0$.
3. Let $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\delta_n = \beta^n$ with $\beta = 577 - 408\sqrt2$ (the example E8). Then $R = \{(1,0)\}$ and $g = 1$. Modulo $9$ we have $\beta \equiv 1 + 6\sqrt2$, $\beta^2 \equiv 1 + 3\sqrt2$ and $\beta^3 \equiv 1$. So the classes modulo $9\Gamma_0$ cycle through $(1, 6)$, $(1, 3)$, $(1, 0)$, and (D2) holds for every $\gamma$ by Theorem 9.41.9, part 3. Since $\frac13 \notin \Gamma_0$, part 1 or part 2 of that theorem applies to every $\gamma$.

Status: a result of this project from the research notes of round 30, checked by the referee report on them, which checked the cleaning of the second instance over $\mathbb{F}_2$ with exact exponents. No proof rests on that check.

This statement is not in Lean.

What Theorem 9.41.9 decides, and what it does not. The roots $\theta$ are not candidates for a negative answer to the question of Section 9.34. That question needs $b \in B^{ac}$ with $\operatorname{dist}(b, h(B))$ finite and not attained, and by part 1 the distance of $\theta$ to $L$ is attained. The roots are not centers of members of regime (A) inside $F^h$ either. By part 1 they lie in no $F^h$. Independently, $L(\theta)$ contains $W = u^\gamma(\theta^p - \theta - f)/s$, which is purely inseparable over $L$ and not in $L$. So $\theta$ is not separable over $L$, and Proposition 9.41.11, part 4, below excludes it from $A(B)$. Two cases stay open: elements $a$ of $L(W)$ that are not of the form $su^{-\gamma}W + f$, and one-class bases whose classes stabilize modulo $p^j\Gamma_0$ for every $j$. For the second kind (D2) fails for some $\gamma$, and the cleaning can go on without end. E2 and E8 are not of this kind. For $s = 1$, $f = 0$ and $\gamma$ large enough, the sum of such a root and $u^{-\gamma}W$ is a candidate, and it answers the question with no (Example 9.44.4 and Corollary 9.44.5).

### Part D. Separability and side 1 of (G2)

Proposition 9.37.10 reduces statement (b) of Corollary 9.19.6 to the property (G2) of generalized Hahn data. Side 1 of (G2) says $A(B) = h(B)$, where $A(B) = B^{ac} \cap F^h$ is computed inside the henselization $F^h$ of the sharp field $F^\sharp = K_0(Y, z)$. This part shows that $A(B)$ is separable over $B$. So an immediate extension of $h(B)$ that contains an element purely inseparable over $h(B)$, such as $L(W)$ over a one-class base, does not meet $A(B)$ outside $h(B)$. This part does not decide whether $h(B)$ has a proper immediate separable algebraic extension.

**Proposition 9.41.11 (side 1 of (G2) is a separable question).** Let $(Y, z)$ be a generalized Hahn datum, with any $\tau$. Compute $A$ inside $F^h$, the henselization of $F^\sharp = K_0(Y, z)$ in $\mathbb{M}_\Gamma$.

1. Every element of $A(B) = B^{ac} \cap F^h$ is separable algebraic over $B$.
2. For $b \in A(B)$, the field $h(B)(b) \subseteq F^h$ is a separable algebraic immediate extension of $h(B)$.
3. So if $h(B)$ has no proper immediate separable algebraic extension in $\mathbb{M}_\Gamma$, then $A(B) = h(B)$, which is side 1 of (G2). The same holds with $K_0(z)$ in place of $B$, for side 2.
4. No $b \in B^{ac}$ such that $h(B)(b)$ contains an element that is purely inseparable over $h(B)$ and not in $h(B)$ lies in $F^h$. This covers the centers $\mu Z + c$ of Remark 9.37.11 with $Z \notin h(B)$, and the roots $\theta$ of Theorem 9.41.9.

Status: a result of this project from the research notes of round 30, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The field $F^h$ is separable algebraic over $F^\sharp$ [EP]. Let $b \in A(B)$, and let $P$ be its minimal polynomial over $B$. The element $z$ is transcendental over $B$, because $Y$ and $z$ are algebraically independent over $K_0$. A monic factor $Q$ of $P$ in $B(z)[X]$ has coefficients that are polynomials in the roots of $P$, so they are algebraic over $B$. The field $B$ is algebraically closed in the rational function field $B(z)$, so $Q \in B[X]$. So $P$ stays irreducible over $B(z)$, and it is the minimal polynomial of $b$ over $B(z) = F^\sharp$. This polynomial is separable, because $b$ is separable over $F^\sharp$. So $b$ is separable over $B$.

(2) $B \subseteq F^\sharp \subseteq F^h$, and $F^h$ is henselian, so $h(B) \subseteq F^h$, and $h(B)(b) \subseteq F^h$. The field $F^\sharp$ is immediate over $K_0$ by Definition 9.37.1, and a henselization is immediate, so $F^h$ is immediate over $K_0$. So the value group and the residue field of $h(B)(b)$ are those of $K_0$, which are those of $h(B)$. Separability is part 1.

(3) By part 2 and the hypothesis, $b \in h(B)$ for every $b \in A(B)$. Also $h(B) \subseteq A(B)$. For $K_0(z)$, exchange the roles of $Y$ and $z$: $Y$ is transcendental over $K_0(z)$, and $K_0(z)(Y) = F^\sharp$.

(4) If $b \in F^h$, then $b \in A(B)$, so $h(B)(b)$ is separable over $h(B)$ by part 1. A separable algebraic extension contains no element that is purely inseparable over the base field and not in it. For a center $b = \mu Z + c$ with $c \in h(B)$, the field $h(B)(b)$ contains $Z = (b - c)/\mu$. For a root $\theta$, the field $h(B)(\theta) = L(\theta)$ contains $W$, as shown after Example 9.41.10. $\square$

**Remark 9.41.12 (what this means for (G2)).**

1. The inseparable immediate extensions of $h(B)$ never meet $A(B)$ outside $h(B)$ (Proposition 9.41.11, part 4). So for side 1 of (G2) only the separable immediate extensions of $h(B)$ matter. For the one-class bases $h(B)$ is not algebraically maximal (Proposition 9.33.30). The extension $L(W)$ is purely inseparable over $L$, so it does not meet $A(B)$ outside $h(B)$. This section does not decide whether $h(B)$ also has a proper immediate separable algebraic extension over these bases. Corollary 9.44.3 shows that it does: an Artin-Schreier root $\theta$ over $h(B)$ with $\varphi(\theta) = t^pW^p$. For the members of regime (A) of Theorem 9.44.6, $\theta$ lies in $F^h$, so side 1 of (G2) fails for them.
2. Proposition 9.41.11 applies at every Frobenius level $(Y, z^{p^l})$ of Section 9.39 (Proposition 9.39.12, Lemma 9.39.14, Theorem 9.39.15 and Exercise 5 of Section 9.39). The level changes $z$ and not $B$, and by Lemma 9.39.14, part 1, each level is again a generalized Hahn datum.

Status: a result of this project from the research notes of round 30, checked by the referee report on them. Whether $h(B)$ has a proper immediate separable algebraic extension over a one-class base was open here. Corollary 9.44.3 shows that it has one.

This statement is not in Lean.

The proof of Proposition 9.41.11, part 1, works for every field $B$ and every element $z$ transcendental over $B$. Proposition 9.48.1 states this general form and applies it to the data of Target T5.

### Part E. Other bases

Theorem 9.41.4 needs (H0) and (H2). This part asks what remains when the class $0$ recurs, and what remains without the removal lemma. When $0 \in R$, the decomposition (33.1) has the term $W_0$ with the coefficient $1$, and Lemma 9.41.1, part 7, says nothing about it. We only know $D(W_0) \ge 0$. Three or more classes give enough room to avoid this term. With two classes we need the exact value $D(W_0) = 0$ as a hypothesis.

**Theorem 9.41.13 (the inseparable half when $0 \in R$).** Let $0 \in R$, and let $\Delta$ be admissible. Assume one of these:

- (a) $|R| \ge 3$;
- (b) $R = \{0, \rho_1\}$, and $D(W_0) = \operatorname{dist}(W_0, L_\Delta) = 0$.

Then for every $c \in L_\Delta \setminus L_\Delta^p$ there is $d \in L_\Delta$ with $\nu(c^{1/p} - d) \notin \Delta$. Hence, at this $\Delta$:

1. $L_\Delta$ has no proper immediate purely inseparable algebraic extension;
2. if $x \in H_\Delta$ and $x^p \in L_\Delta$, then $x \in L_\Delta$.

If (a) holds, or if (b) holds at $\Delta = \Gamma_0$, then also:

3. the middle case of Remark 9.33.35 does not occur: if $Y_0 \in L$, then $Y_0 \in L^p$.

Status: a result of this project from the research notes of round 30, checked by the referee report on them. In case (b) the hypothesis $D(W_0) = 0$ is a hypothesis at each $\Delta$. It holds at every admissible $\Delta$ for the bases $\varphi(Y)$ with $Y$ a one-class series and $\rho_0 \ne 0$ (Lemma 9.63.1), under the condition (GEN) on the coefficients (Proposition 9.57.4), and for the bases of Theorem 9.57.7, part 5. When $D(W_0) > 0$ the conclusion fails (Proposition 9.57.3), and whether such a base exists is open.

This statement is not in Lean.

*Proof.* Let $x = c^{1/p}$, and let $l$ be the $Y$-degree of $c$. If $l = 0$, then $c = \sum_\tau a_{\tau,0}^pu^{g_\tau}$ and $x = \sum_\tau a_{\tau,0}u^{g_\tau/p}$. Since $c \notin L_\Delta^p$, some $a_{\tau,0}$ with $\tau \ne 0$ is not $0$. So $x_\sigma = a_{\sigma,0} \in L_\Delta$ for every $\sigma$, and $m = \min_{\sigma \ne 0}(g_\sigma/p + \nu(a_{\sigma,0}))$ is finite. Take $d = a_{0,0}$. By (33.7), $\nu(x - d) = m \notin \Delta$. This is Case 2 of the proof of Theorem 9.33.28, and it does not use (H0).

Let $l \ge 1$. The set $R$ contains an element other than $0$, so Lemmas 9.41.2 and 9.41.3 apply. We follow the proof of Theorem 9.41.4 and list the changes.

Step 1. The decomposition of $w_M$ now has the term $T_0$, which is $W_0$ minus a finite partial sum, with the coefficient $u^{-g_0/p} = 1$. The partial sum lies in $K_0$. So $D(T_0) = D(W_0) \ge 0$ (Lemma 9.41.1, parts 5 and 8). For $\rho \ne 0$ in $R$ nothing changes.

Step 2 does not change.

Step 3. In $(b_1w_M)_\sigma$ the term of $\rho = 0$ is $u^{e(\sigma,0)}b_{1,\sigma}T_0 = b_{1,\sigma}T_0$, since $e(\sigma, 0) = 0$. If $b_{1,\sigma} \ne 0$, then by Lemma 9.41.1, part 5,
$$D(b_{1,\sigma}T_0) = \nu(b_{1,\sigma}) + D(W_0) \ge N_\sigma - \frac{g_\sigma}p.$$
If $D(W_0) = \infty$, this term has no effect on any distance. The terms of $\rho \ne 0$ are as in Theorem 9.41.4: their distance is $N_{\sigma+\rho} - g_\sigma/p$, and it is not attained.

Step 4, in case (a), or in case (b) with $\tau^* \ne \rho_1$. Choose $\rho_1 \in R$ with $\rho_1 \ne 0$ and $\rho_1 \ne \tau^*$. Such a $\rho_1$ exists in case (a), since $|R \setminus \{0, \tau^*\}| \ge 1$, and in case (b) by assumption. Put $\sigma_1 = \tau^* - \rho_1$. Then $\sigma_1 \ne 0$, and $\sigma_1 \ne \tau^*$ because $\rho_1 \ne 0$. In $(b_1w_M)_{\sigma_1}$:

- the term of $\rho_1$ has $D = \kappa_1 - g_{\sigma_1}/p$, not attained;
- the term of $\rho = 0$ has $D \ge N_{\sigma_1} - g_{\sigma_1}/p > \kappa_1 - g_{\sigma_1}/p$, because $\sigma_1 \ne \tau^*$;
- the other terms have $D = N_{\sigma_1+\rho} - g_{\sigma_1}/p > \kappa_1 - g_{\sigma_1}/p$, because $\sigma_1 + \rho \ne \tau^*$.

The rest of Step 4 does not change: $D(x_{\sigma_1}) = \kappa_1 - g_{\sigma_1}/p$, not attained, and $m < \kappa_1$.

Step 4, in case (b) with $\tau^* = \rho_1$. Take $\sigma_1 = \tau^* = \rho_1$, which is not $0$. Since $R = \{0, \rho_1\}$, the component $(b_1w_M)_{\rho_1}$ has two terms.

- The term of $\rho = 0$ is $b_{1,\rho_1}T_0$, with $D = \nu(b_{1,\rho_1}) + D(W_0) = N_{\rho_1} - g_{\rho_1}/p = \kappa_1 - g_{\rho_1}/p$. Since $D(W_0) = 0$ is finite and $W_0 \in H \subseteq H_\Delta$, Lemma 9.41.1, part 4, shows that $D(W_0)$ is not attained. Then $D(b_{1,\rho_1}T_0)$ is not attained, by Lemma 9.41.1, part 5, because $T_0$ differs from $W_0$ by an element of $K_0$.
- The term of $\rho_1$ is $u^{e(2\rho_1,\rho_1)}b_{1,2\rho_1}T_{\rho_1}$, with $D = N_{2\rho_1} - g_{\rho_1}/p$ if $b_{1,2\rho_1} \ne 0$. Here $2\rho_1 \ne \rho_1 = \tau^*$, because $\rho_1 \ne 0$. So $N_{2\rho_1} > \kappa_1$, and this distance is greater than $\kappa_1 - g_{\rho_1}/p$.

The components $\mathrm{Rem}_{\rho_1}$ and $(b_0)_{\rho_1}$ are treated as in Theorem 9.41.4. So $D(x_{\rho_1}) = \kappa_1 - g_{\rho_1}/p$, not attained, and again $m < \kappa_1$.

Step 5. In $(b_1w_M)_0$ the term of $\rho \ne 0$ has the distance $N_\rho \ge \kappa_1$. The term of $\rho = 0$ is $b_{1,0}T_0$, with $D \ge N_0 \ge \kappa_1$ by Step 3. So $D(x_0) \ge \kappa_1 > m$, and the end of the proof of Theorem 9.41.4 gives $d$.

Parts 1 and 2 follow as in Corollary 9.41.5, parts 1 and 2. For part 3, the element $W_0$ lies in $H$, and $W_0^p = Y_0$, since $g_0 = 0$. If $Y_0 \in L$, then part 2 at $\Delta = \Gamma_0$ gives $W_0 \in L$, so $Y_0 \in L^p$. $\square$

Case (a) needs no (H2), since it holds there automatically. In case (b) with $\tau^* = \rho_1$ and $D(W_0) > 0$, including $W_0 \in L_\Delta$, the term $b_{1,\rho_1}T_0$ no longer controls the component $\rho_1$. If $W_0 \in L$, then $L$ contains $Y_0$ and $Y - Y_0 = Y_{\rho_1}$, and the base looks like a one-class base with an extra element. Proposition 9.57.3 shows that the conclusion fails in this case. The Artin-Schreier half is not covered by Theorem 9.33.18 when $0 \in R$: the removal lemma there needs (H1'), which implies (H0), and Lemma 9.33.10 needs (H0). It holds under the condition (GEN) on the coefficients (Theorem 9.57.2), and it fails for the bases of Theorems 9.57.7 and 9.63.2.

The next result separates the two halves. Once the inseparable half is known, the Artin-Schreier half reduces to one condition on $\varphi$, with no removal lemma.

**Proposition 9.41.14 (the criterion without the removal lemma).** Assume that no $L_\Delta$ has a proper immediate purely inseparable extension. This holds under (H0) and (H2) by Corollary 9.41.5, part 1, and at each $\Delta$ where Theorem 9.41.13 applies.

1. Every immediate Artin-Schreier extension $L_\Delta(y)/L_\Delta$ has $\operatorname{dist}(y, L_\Delta) = 0$, and $y \in H_\Delta$.
2. If $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ for every admissible $\Delta$, then $L$ is algebraically maximal, $L$ is relatively algebraically closed in $H$, and every element of $H$ that is algebraic over $B$ lies in the closure of $B$.
3. The condition of part 2 at $\Delta$ follows from the removal lemma $\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$ at the same $\Delta$.
4. If $L$ is algebraically maximal, then $\varphi(H) \cap L = \varphi(L)$, which is the condition of part 2 at $\Delta = \Gamma_0$. More generally, $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ for every admissible $\Delta$ (Corollary 9.70.5).

Status: a result of this project from the research notes of round 30, checked by the referee report on them, after a wording repair. The condition of part 2 at every admissible $\Delta$ is sufficient. It is also necessary at every admissible $\Delta$: if $L$ is algebraically maximal, then every $L_\Delta$ is algebraically maximal (Corollary 9.70.5), and part 4 holds with $L_\Delta$ and $H_\Delta$ in place of $L$ and $H$.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.33.23. Its hypothesis is that $L_\Delta$ has no immediate purely inseparable extension of degree $p$. Its proof uses Lemma 9.33.8, part 1, and Lemma 9.33.20, and neither of them uses (H0), (H1'), (H2) or (SEP).

(2) Let $L_\Delta(y)/L_\Delta$ be an immediate Artin-Schreier extension. By part 1, $y \in H_\Delta$. So $c = \varphi(y)$ lies in $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$, and some root of $X^p - X - c$ lies in $L_\Delta$. The roots are $y + i$ with $i \in \mathbb{F}_p$, so $y \in L_\Delta$. This is a contradiction. So no $L_\Delta$ has an immediate Artin-Schreier extension, which is part 3 of Theorem 9.33.24 under our hypothesis. The proofs of parts 1 and 2 of that theorem use only its part 3, Proposition 9.33.22 and the absence of immediate purely inseparable extensions of degree $p$. None of them uses the removal lemma directly. So they give the claims.

(3) Let $c \in \varphi(H_\Delta) \cap L_\Delta$. This is the first half of the proof of Theorem 9.33.24, part 3. The field $L_\Delta$ lies in the closure of $B_\Delta$, so there is $b \in B_\Delta$ with $\nu(c - b) > 0$. Then $c - b$ lies in $\mathcal O_{L_\Delta} = \varphi(\mathcal O_{L_\Delta})$ (Lemma 9.33.8, part 3). Since $\mathcal O_{L_\Delta} \subseteq \mathcal O_{H_\Delta}$, the element $b = c - (c - b)$ lies in $\varphi(H_\Delta) \cap B_\Delta$. By the removal lemma, $b \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$, which lies in $\varphi(L_\Delta)$ by Lemma 9.33.8, part 3. So $c \in \varphi(L_\Delta)$.

(4) Let $y \in H$ with $\varphi(y) \in L$. Then $L(y) \subseteq H$ is algebraic over $L$ and immediate. By algebraic maximality, $y \in L$. $\square$

Applications.

- The examples E4, E6 and E7 of Example 9.33.38 ($p = 3$) satisfy (H0) and (H2), since $0 \notin R$ and $|R| \ge 4$. So by Corollary 9.41.5, part 1, no $L_\Delta$ has a proper immediate purely inseparable extension. Before this section the theorems of Section 9.33 gave nothing for them. Their Artin-Schreier half, that is the algebraic maximality of $L$, is open for special coefficients, and it holds under the condition (GEN) on the coefficients (Theorem 9.57.2 and Corollary 9.57.5): they fail (H1'), and for E6 the weight lemma fails (Example 9.33.4). By Proposition 9.41.14, it follows from the condition of part 2 at every admissible $\Delta$, and it implies that condition at every admissible $\Delta$ (Corollary 9.70.5).
- Sequences with (H0) and (H2) and without (SEP) are in the same position. The inseparable half holds by Corollary 9.41.5, part 1. The Artin-Schreier half is open for special coefficients, and it holds under (GEN) (Theorem 9.57.2). By Proposition 9.41.14, it follows from the condition of part 2 at every admissible $\Delta$, and it implies that condition at every admissible $\Delta$ (Corollary 9.70.5).
- For bases with $0 \in R$ and $|R| \ge 3$ the inseparable half holds by Theorem 9.41.13, case (a), and Proposition 9.41.14 applies. The Artin-Schreier half holds under the condition (GEN) on the coefficients (Theorem 9.57.2 and Corollary 9.57.5), and it fails for some bases (Theorem 9.57.7).
- For the bases $S = \varphi(Y)$ with $Y$ a one-class series and $\rho_0 \ne 0$, case (b) of Theorem 9.41.13 holds at every admissible $\Delta$ (Lemma 9.63.1), so the inseparable half holds. The Artin-Schreier half fails at $\Delta = \Gamma_0$: $S \in \varphi(H) \cap L \setminus \varphi(L)$, so $L$ is not algebraically maximal (Theorem 9.63.2).

**Remark 9.41.15 (the class $0$ alone).** No base with $R = \{0\}$ fails (NR). By Theorem 9.37.16, (NR) holds for every base with $R = \{0\}$ in the Setting of Section 9.33. For these bases Corollary 9.37.17 gives a nonempty regime (A) with explicit members, and $h(B)$ is not algebraically maximal. Part F uses these bases through a tame change of the value group.

Status: a result of this project from the research notes of round 30, checked by the referee report on them.

This statement is not in Lean.

### Part F. The exceptional class

Theorem 9.39.21 treats a base of irrational breadth with one recurring class under an arithmetic condition (C), and (C) fails exactly in the exceptional case (iii'). In that case the limit $\lambda$ of the exponents has an order $N$ prime to $p$ modulo $\Gamma$. We adjoin $\lambda$ to the value group. The new group $\Delta = \Gamma + \mathbb{Z}\lambda$ is admissible, and over $\Delta$ the base becomes a base of Section 9.33 whose only recurring class is $0$. There Corollary 9.37.17 gives the exact distance. Since $B \subseteq L_\Delta$, the distance comes back to $B$ for free.

We use the notation of Part D of Section 9.39, except that we write $W$ for the element called $Z$ there. As in Section 9.39, $\Gamma$ is free of finite rank $r \ge 2$, and $K_0$ is the field $k(u^h : h \in \Gamma)$. So $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to $\lambda$, $B = K_0(Y)$ and $L = h(B)$. One class recurs, and $e_n = g + pf_n$ with $f_n \in \Gamma$ for $n > n_0$. We put
$$W = \sum_{n > n_0}c_n^{1/p}u^{f_n} \in H, \qquad \lambda' = \frac{\lambda - g}p.$$
Case (iii') says: $\lambda \in \mathbb{Q}\Gamma$, its order $N$ in $\mathbb{Q}\Gamma/\Gamma$ is prime to $p$, and $g \in (1 - j_0p)\lambda + p\Gamma$, where $j_0 \ge 1$ is an integer with $j_0p \equiv 1 \pmod N$.

**Theorem 9.41.16 (the exceptional class).** Theorem 9.39.21 holds in case (iii'). So all five parts of Theorem 9.39.21 hold for every base with one recurring class, with or without (C), and with parts 4 and 5 under $\lambda \le 0$ as stated there. In particular, in case (iii'):

- $\operatorname{dist}(W, B) = \lambda'$, and it is not attained;
- $L(W)/L$ is an immediate purely inseparable extension of degree $p$, not contained in the completion of $L$, so $L$ is not algebraically maximal;
- regime (A) for $B$ is not empty, with the members $z = \mu W + x'$ of Theorem 9.39.21, part 4.

Status: a result of this project from the research notes of round 30, checked by the referee report on them, after a citation repair, which we apply: Step 2 cites the bound $\nu(Z - c) \le 0$ of Corollary 9.37.17, which that corollary now states.

This statement is not in Lean.

*Proof.* Put $\Delta = \Gamma + \mathbb{Z}\lambda$. The group $\Delta/\Gamma$ is cyclic, generated by $\lambda + \Gamma$, of order $N$, and $N$ is prime to $p$. So $\Delta$ is admissible over $\Gamma$. It is a finitely generated torsion-free subgroup of $\mathbb{R}$, so it is free, and it has rank $r$ because $N\Delta \subseteq \Gamma$. Fix a basis of $\Delta$. Adding a large multiple of a positive basis element to each of the others gives a basis of positive elements. So $\Delta$, $K_\Delta = k(u^h : h \in \Delta)$ and $H_\Delta = k((u^\Delta))$ satisfy the Setting of Section 9.33, with $\Delta$ in place of $\Gamma_0$.

Step 1: the base over $\Delta$. Put
$$Y' = u^{-\lambda}(Y - Y_{\le n_0}) = \sum_{n > n_0}c_nu^{e_n - \lambda}, \qquad \delta'_n = \lambda - e_n \quad (n > n_0).$$
The $\delta'_n$ lie in $\Delta$ and decrease strictly to $0$. Since $u^{-\lambda}$ and $Y_{\le n_0}$ lie in $K_\Delta$, we have $K_\Delta(Y') = K_\Delta(Y) = B_\Delta$. By (iii'), $g = (1 - j_0p)\lambda + pt$ for some $t \in \Gamma$. So
$$\mu_0 = \frac{g - \lambda}p = -j_0\lambda + t \in \Delta, \qquad e_n - \lambda = (g - \lambda) + pf_n = p(\mu_0 + f_n) \in p\Delta.$$
So over $\Delta$ the series $Y'$ has the single recurring class $0$, and it is normalized: every $\delta'_n$ lies in $p\Delta$.

Step 2: the distance over $\Delta$. Put $Z' = Y'^{1/p} = \sum_{n > n_0}c_n^{1/p}u^{\mu_0 + f_n}$, an element of $H_\Delta$. Theorem 9.37.16 and Corollary 9.37.17 apply over $\Delta$, with $K_\Delta$, $Y'$ and $L_\Delta = h(B_\Delta)$ in place of $K_0$, $Y$ and $L$. Their proofs use only that $\Delta$ is free of finite rank. Corollary 9.37.17 states that $\nu(Z' - c) \le 0$ for every $c$ in the completion of $L_\Delta$, so that $\operatorname{dist}(Z', L_\Delta) = 0$, and that this distance is not attained.

Step 3: back to $W$. We have $W = u^{-\mu_0}Z'$, and $u^{-\mu_0} \in K_\Delta$. So $\operatorname{dist}(W, L_\Delta) = -\mu_0 + 0 = \lambda'$ by Lemma 9.21.8, part 2, and it is not attained, because $d \mapsto u^{\mu_0}d$ is a bijection of $L_\Delta$. Since $B \subseteq B_\Delta$, (Henselization) gives $L \subseteq L_\Delta$, so
$$\operatorname{dist}(W, B) \le \operatorname{dist}(W, L_\Delta) = \lambda'.$$
The partial sums of $W$ lie in $K_0 \subseteq B$, and their distances to $W$ are the $f_n$, which increase to $\lambda'$. So $\operatorname{dist}(W, B) = \lambda'$. If some $c \in B$ had $\nu(W - c) \ge \lambda'$, then $c$ would lie in $L_\Delta$ and attain the distance there, a contradiction. So the distance is not attained. This is Theorem 9.39.21, part 1.

Step 4: the other parts. In the proof of Theorem 9.39.21, only part 1 uses (C), through Lemma 9.39.20. Parts 2 to 5 use part 1, the facts $W^p \in B$ and $W \in H$, and these results: part 2 uses Lemma 3.57.1, part 3 uses Proposition 9.33.40, part 4 uses Lemma 3.58.4, and part 5 uses Theorem 9.37.12. None of them uses (C). So they hold as stated. $\square$

For $\lambda \in \Gamma$ we have $N = 1$ and $\Delta = \Gamma$. Then $\mu_0 \in \Gamma$, $Y'$ generates $B$ itself, and Steps 1 to 3 work directly over $\Gamma$.

A small instance shows the arithmetic. Let $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\lambda = -\frac13$. Then $N = 3$ is prime to $2$, and $j_0 = 2$ satisfies $j_0p = 4 \equiv 1 \pmod 3$. So $(1 - j_0p)\lambda = (-3)(-\frac13) = 1$, and case (iii') is the class $g \in 1 + 2\Gamma$. Take $g = 1$ and $e_n = 1 + 2f_n$, with $f_n \in \Gamma$ increasing strictly to $\lambda' = -\frac23$. Then $t = 0$, $\mu_0 = \frac23$, which lies in $\Delta = \Gamma + \mathbb{Z}\frac13$, and $e_n - \lambda = 2(\frac23 + f_n) \in 2\Delta$. So condition (C) fails for this base, and Theorem 9.41.16 still gives $\operatorname{dist}(W, B) = -\frac23$, not attained.

### What stays open

1. The property (G2) of Proposition 9.37.10, on either side, for the members of regime (A), and the existence of a member of regime (A) in (O2). By Proposition 9.41.11, side 1 concerns only the separable immediate extensions of $h(B)$.
2. Whether $h(B)$ has a proper immediate separable algebraic extension over a base with one recurring class. Corollary 9.44.3 answers this: it has one. The removal lemma (Theorem 9.33.18) needs (H2). The route of Theorem 9.33.24 through Proposition 9.33.23 is blocked, because $L$ has the immediate purely inseparable extension $L(W)$.
3. The question of Section 9.34. Theorem 9.41.9 shows that the natural Artin-Schreier companions of $W$ do not answer it. Corollary 9.44.5 answers it: the answer is no.
4. The cell of $F^\flat$ in regime (A). Regime (A) is empty over every base with (H1'), (H2) and (SEP) (Corollary 9.41.5, part 4). So the question concerns the bases with one recurring class, where the members $\mu W + x'$ exist (Theorems 9.39.21 and 9.41.16), the bases with $R = \{0\}$ (Corollary 9.37.17), and the bases with $0 \in R$ and $|R| \ge 2$ or without (H1') or (SEP), where regime (A) is not decided in general. Under the condition (GEN) on the coefficients it is empty over the bases with $|R| \ge 2$ (Corollary 9.57.5), and it is not empty over the bases of Theorem 9.57.7. By Remark 9.39.10, cell 4 needs the algebraic type of $z$ over $U = K_0(Y + z)$. For the known members $\mu W + x'$ this type is not known. Proposition 9.44.12 shows that it is not transcendental. The first test case is still $z = \mu W + x'$ over E2. Section 9.61 settles the question for the members $\mu W + x'$ of Theorems 9.39.21 and 9.41.16: the type of $z$ over $U$ is algebraic (Corollary 9.61.8), and $F^\flat$ lies in cell 3 (Corollary 9.61.4). It stays open for the other bases in this list.
5. The Artin-Schreier half for the bases with $0 \in R$, and for the bases without (H1') or without (SEP), for example E4, E6 and E7. Proposition 9.41.14 reduces it to the condition $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$, and the condition is also necessary (Corollary 9.70.5). For E4, E6 and E7 the removal lemma holds in $Y$-degree at most $4$ (Proposition 9.44.17). Under the condition (GEN) on the coefficients the condition holds (Theorem 9.57.2), for E4, E6 and E7 the indices $i \in \{1, 2, 4, 5, 8\}$ are settled for every choice of coefficients (Corollary 9.57.12), and for the bases of Theorem 9.57.7 the condition fails.
6. Whether a base with $R = \{0, \rho_1\}$ and $D(W_0) > 0$ exists. In this case the conclusion of Theorem 9.41.13 fails (Proposition 9.57.3). The hypothesis $D(W_0) = 0$ holds under the condition (GEN) on the coefficients (Proposition 9.57.4) and for the bases of Theorem 9.57.7, part 5. Section 9.63 checks it for the bases $\varphi(Y)$ with $Y$ a one-class series and $\rho_0 \ne 0$ (Lemma 9.63.1).
7. One-class bases whose classes stabilize modulo every $p^j\Gamma_0$, where (D2) fails for some $\gamma$, and elements of $L(W)$ that are not of the form $su^{-\gamma}W + f$.
8. Bases of irrational breadth with several recurring classes. Section 9.57 computes the distances of the series $W_\rho$ (Proposition 9.57.14) and proves the inseparable half in $Y$-degree at most $1$ when $\lambda \notin \mathbb{Q}\Gamma$ (Theorem 9.57.15).
9. FIN at both bases on (O2), statement (b) of Corollary 9.19.6, M on (O2), and Target T5.

### Exercises

1. Prove the identity $\binom ji(j - i) = (i + 1)\binom j{i+1}$ used in Lemma 9.41.3, and show that $\binom li$ is prime to $p$ for $0 \le i \le l \le p - 1$. *Hint:* both sides of the identity equal $j!/(i!(j - i - 1)!)$; for the second claim, $l!$ is prime to $p$.
2. In Step 3 of the proof of Lemma 9.41.2, show that $|\Delta'/\Gamma_0| = [\Delta : \Gamma_0]p^r$. *Hint:* $|(\Delta + \Gamma')/\Gamma_0| = |\Delta/\Gamma_0| \cdot |\Gamma'/\Gamma_0| / |(\Delta \cap \Gamma')/\Gamma_0|$ for $\Gamma' = \frac1p\Gamma_0$.
3. In Example 9.41.6, check the values $\kappa_0$, $\kappa_1$, $\kappa_2$ and the three numbers $N_\tau$. Show that $N_{(1,2)} > N_{(1,1)}$. *Hint:* $\delta_2 = 97 - 56\sqrt3 < \delta_1 = 7 - 4\sqrt3$.
4. Let $h \in \Gamma_0$ be negative. Show that $\{h/p^j : j \ge 1\} \cap (-\infty, 0)$ is infinite, but that only finitely many $h/p^j$ lie in $\Gamma_0$. Explain why the repaired set $P_0$ of Lemma 9.41.7 is needed for $b = 0$. *Hint:* Lemma 9.33.1, part 3.
5. In the first instance of Example 9.41.10, check $\varepsilon_1 = -2$ and $\varepsilon_2 = -9 + 5\sqrt2$, and show that $\varepsilon_n < -1$ for every $n \ge 2$. *Hint:* $\varepsilon_n < \varepsilon_\infty = -\frac12 - \sqrt2$.
6. Check the classes of E8 modulo $9\Gamma_0$ in Example 9.41.10. *Hint:* $577 = 9 \cdot 64 + 1$ and $408 = 9 \cdot 45 + 3$, so $\beta \equiv 1 + 6\sqrt2$.
7. In Theorem 9.41.13, case (b) with $\tau^* = \rho_1$, explain why the proof fails when $D(W_0) > 0$. *Hint:* the term $b_{1,\rho_1}T_0$ then has a distance greater than $\kappa_1 - g_{\rho_1}/p$, and no other term reaches $\kappa_1 - g_{\rho_1}/p$.
8. Show that a field $B$ is algebraically closed in the rational function field $B(z)$, as used in Proposition 9.41.11, part 1. *Hint:* if $q \in B(z) \setminus B$, then $z$ is algebraic over $B(q)$, so $q$ is transcendental over $B$.
9. In the instance after Theorem 9.41.16, take $g = 3$ in place of $g = 1$. Find $t$ and $\mu_0$, and check that $\mu_0 \in \Delta$. *Hint:* $3 = 1 + 2 \cdot 1$, so $t = 1$ and $\mu_0 = \frac53$.

### What this section does not prove

1. It does not prove that (O2) is empty, and it does not find a field of (O2). Target T5 stays open.
2. It does not decide (G2) on either side for any member of regime (A), and it does not decide whether $h(B)$ is separably algebraically maximal over a one-class base. Section 9.44 decides both questions (Corollary 9.44.3 and Theorem 9.44.6).
3. It does not prove the Artin-Schreier half for the bases with $0 \in R$, or for the bases without (H1') or without (SEP), such as E4, E6 and E7. Section 9.57 proves it under the condition (GEN) on the coefficients (Theorem 9.57.2).
4. It does not treat case (b) of Theorem 9.41.13 with $D(W_0) > 0$, and it does not check the hypothesis $D(W_0) = 0$ for any base. Section 9.63 checks $D(W_0) = 0$ for the bases $\varphi(Y)$ with $Y$ a one-class series and $\rho_0 \ne 0$ (Lemma 9.63.1). Section 9.57 shows that the conclusion fails when $D(W_0) > 0$ (Proposition 9.57.3), and it checks $D(W_0) = 0$ under (GEN) and for the bases of Theorem 9.57.7, part 5 (Proposition 9.57.4).
5. It does not answer the question of Section 9.34. It does not treat elements of $L(W)$ outside the form $su^{-\gamma}W + f$, or one-class bases whose classes stabilize modulo every $p^j\Gamma_0$.
6. It does not treat bases of irrational breadth with several recurring classes, and it does not decide the cell of $F^\flat$ in regime (A).

### The next step

On the base side, the bases with (H1'), (H2) and (SEP) are now complete for every prime, and over the one-class bases the distance of $W$ and the members $\mu W + x'$ of regime (A) are known for every $\lambda$. What remains is regime (A) itself. Three steps are in order. First, decide whether $h(B)$ has a proper immediate separable algebraic extension over a one-class base, for example E2. By Proposition 9.41.11 a negative answer gives side 1 of (G2) for every datum over that base. Section 9.44 answers this question: $h(B)$ has such an extension (Corollary 9.44.3). Second, decide the condition $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ of Proposition 9.41.14 for E4, E6 and E7. Third, compute the type of $z = \mu W + x'$ over $K_0(Y + z)$ over E2, which decides the cell of $F^\flat$ by Remark 9.39.10.

### Status

- Lemmas 9.41.1, 9.41.2, 9.41.3, 9.41.7 and 9.41.8, Theorems 9.41.4, 9.41.9, 9.41.13 and 9.41.16, Corollary 9.41.5, Examples 9.41.6 and 9.41.10, Propositions 9.41.11 and 9.41.14, and Remarks 9.41.12 and 9.41.15 are results of this project from the research notes of round 30. The referee report on those notes checked them and found no wrong result.
- The section applies every repair of the report: the field of $w_M$ in Step 2 of Theorem 9.41.4, the use of (H0) in the remark after that proof, the finite set $P_0$ and the bound $b \le 0$ in Lemma 9.41.7, the wording on necessity in the applications of Proposition 9.41.14, the new sentence of Corollary 9.37.17 cited in Theorem 9.41.16, and the wording of Corollary 9.41.5, part 2.
- Hypothesis (b) of Theorem 9.41.13, $D(W_0) = 0$, stays explicit, as the report asks. Lemma 9.63.1 checks it for the bases $\varphi(Y)$ with $Y$ a one-class series and $\rho_0 \ne 0$.
- The notes include scripts that recompute the values of Example 9.41.6 and the instances of Example 9.41.10, and the report reran them with exact arithmetic. No proof rests on them.
- The heuristic remarks of the notes on side 2 of (G2) and on where a cell 4 type could come from are left out. The open questions of the notes appear in What stays open.
- None of the statements of this section is in Lean. The bound $\nu(Z - c) \le 0$ that Theorem 9.41.16 takes from Corollary 9.37.17 is the first conjunct of the Lean statement `corollary_9_37_17'`.
- No outside expert has read this section.

### Notes and references

The section has one idea, used twice. A $p$-th root of an element of $L_\Delta$ is a polynomial in $Z = Y^{1/p}$ of degree less than $p$ over the tame extension $L'_\Delta$, and $Z$ is far from everything of degree less than $p$ over that field. This turns the values of the Hasse derivatives into a strict chain, so a Taylor expansion around a partial sum of $Z$ isolates the linear term, and the coset argument of Theorem 9.33.28 applies to it. The second use is a tame change of the value group in Part F, which turns the exceptional class into the class $0$ of Section 9.37. The Artin-Schreier test of Part C is the classical fact that a leading value outside $p\Delta$ forces ramification.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the defect formula for finite extensions of henselian fields, in Lemma 9.41.2, and the fact that a henselization is separable algebraic, in Proposition 9.41.11.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the algebraic closedness of $\mathbb{M}$.
