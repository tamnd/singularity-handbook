---
title: "The Artin-Schreier step over the roots of the base"
nodes: []
sources: [KK05, KK09, Kuh10, Kuh-book, Lan02, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Artin-Schreier step over the roots of the base

Section 4.7 studies the separable step $\theta^p - \theta = f(x)$ over the Abhyankar base of Section 4.5, and it leaves the case of a general polynomial $f$ open (Question 4.7.25). Section 4.8 closes the corresponding case of the purely inseparable step by one change $z' = z - R(x)$, but it says that this change does not work for the separable step. In this section we allow the change $\theta' = \theta - r(x)$ with a polynomial $r$ whose coefficients lie in the field $K_A = K(u_1^{1/q}, \dots, u_m^{1/q})$, where $q$ is a power of $p$. With this change the linear term is dominant for each polynomial $f$ (Theorem 4.9.8). So the step has a henselian generator over $K_A$. It does not have one over $K$ by this proof.

This section proves one case of one step over a larger base. It does not prove the step over $K$, and it does not prove local uniformization in transcendence degree 4 or more. The last part of the section says what it does not prove.

### The idea

Let $\wp(Y) = Y^p - Y$. Take a center $c \in K$ near $x$ and the Taylor expansion $f = f(c) + \sum_{j \ge 1}f_j(c)(X - c)^j$. Write each index $j \ge 1$ as $j = p^an$ with $p \nmid n$. A term $b(X - c)^{p^an}$ with $a \ge 1$ and $b \in K$ can be moved down to the index $n$: if $t_i = b^{1/p^i}$, then
$$\wp\Big(\sum_{i = 1}^at_i(X - c)^{p^{a - i}n}\Big) = b(X - c)^{p^an} - b^{1/p^a}(X - c)^n,$$
because the sum telescopes. So the change $\theta \mapsto \theta - r(x)$ with the sum $r$ of these polynomials replaces $f$ by a polynomial $g = f(c) + \sum_nB_n(X - c)^n$ in which each exponent is prime to $p$. The roots $b^{1/p^i}$ lie in $K_A$ and in general not in $K$.

The coefficient $B_n$ is the $q$-th root of the value at $c$ of a polynomial $\Psi_n \in K[X]$ that does not depend on $c$. So the value of $B_n$ does not change when $c$ moves near $x$, by the stability lemma (Lemma 4.5.9). This gives a level $L_n$ for each index $n$. The identity $\Psi_1^{[q(n - 1)]} = n\Psi_n$ (Lemma 4.9.4) and Lemma 4.5.9 show that $L_1 < L_n$ for each $n \ge 2$. So the linear term of $g$ is dominant, and Proposition 4.7.10 gives a henselian generator. The field $K_A$ is again a field of the setting of Section 4.5, with the variables $u_i^{1/q}$ (Lemma 4.9.1), so the results of Sections 4.5 and 4.7 apply over it.

### The setting

We use the setting of Section 4.7 with no change. So $p$ is a prime number, $k$ is an algebraically closed field of characteristic $p$, $m \ge 1$, $K_0 = k(u_1, \dots, u_m)$, $\nu$ is a valuation of $K_0$ that is trivial on $k$, with values in $\mathbb{R}$, such that $\nu(u_1), \dots, \nu(u_m)$ are positive and linearly independent over $\mathbb{Q}$, $s(d) = \sum_id_i\nu(u_i)$ for $d \in \mathbb{Q}^m$, $\Gamma = s(\mathbb{Z}^m)$, and $K = K_0^h$. As in Section 4.7, the proofs use about $k$ only that it is perfect and that it is the residue field, and we do not state the results for other fields $k$.

Let $F$ be an immediate extension of $K$, let $x \in F$ be transcendental over $K$, and let $\Lambda = \sup\{\nu(x - c) : c \in K\}$. If $\Lambda = \infty$, the step is done by Corollary 4.7.9, so we assume that $\Lambda < \infty$. Let $f \in K[X]$ be not constant, and let $\theta \in F$ with $\wp(\theta) = f(x)$.

Henselizations. Let $F^h$ be a henselization of $F$, and let $\Omega$ be an algebraic closure of $F^h$. Since $F^h$ is henselian, $\nu$ has one extension to $\Omega$, and we call it $\nu$. All the fields below are subfields of $\Omega$ with the restriction of $\nu$. For a subfield $L$ of $\Omega$ we write $L^h$ for the henselization of $L$ in $\Omega$. It is contained in each henselian subfield of $\Omega$ that contains $L$ [Kuh-book]. So $K$ is the henselization of $K_0$ in $\Omega$. Let $E = K(x)^h$. It lies in $F^h$, so it is an immediate extension of $K$. If $\theta \in E$, the step is done with the generator $x$. So we assume that $\theta \notin E$. Since $\wp(\theta) \in E$ and the roots of $Y^p - Y - f(x)$ are the elements $\theta + i$, $i \in \mathbb{F}_p$, no root lies in $E$, and the polynomial is irreducible over $E$ [Lan02, Chapter VI, Section 6]. So $[E(\theta) : E] = p$.

The fundamental inequality. Let $L'/L$ be a finite extension of subfields of $\Omega$. Then $(\Gamma_{L'} : \Gamma_L)[k_{L'} : k_L] \le [L' : L]$, where $\Gamma$ and $k$ with an index are the value group and the residue field [Kuh-book].

Hasse derivatives. Let $R$ be a commutative ring of characteristic $p$. For $h \in R[X]$ we write $h^{[j]}$ for the Hasse derivatives, so that $h(X + T) = \sum_jh^{[j]}(X)T^j$, and $h_j = h^{[j]}$. We use four rules.

- (H1) $(h^{[i]})^{[j]} = \binom{i + j}{i}h^{[i + j]}$. Both sides are the coefficient of $T_1^iT_2^j$ in $h(X + T_1 + T_2)$.
- (H2) $((X - c)^n)^{[k]} = \binom{n}{k}(X - c)^{n - k}$, because $(X + T - c)^n = \sum_k\binom{n}{k}(X - c)^{n - k}T^k$.
- (H3) Let $b \ge 0$. Then $(h^{p^b})^{[i]} = (h^{[i/p^b]})^{p^b}$ if $p^b \mid i$, and $(h^{p^b})^{[i]} = 0$ if $p^b \nmid i$. The reason: in characteristic $p$, $h^{p^b}(X + T) = (\sum_jh^{[j]}(X)T^j)^{p^b} = \sum_j(h^{[j]}(X))^{p^b}T^{p^bj}$.
- (H4) The theorem of Lucas. Let $N_j$ and $M_j$ be the digits of the integers $N, M \ge 0$ in base $p$. Then $\binom{N}{M} \equiv \prod_j\binom{N_j}{M_j} \bmod p$. In particular $\binom{p^an}{p^a} \equiv n \bmod p$ for $a \ge 0$ and $n \ge 1$, because the digits of $p^a$ are $0$ except a $1$ at the position $a$, the digit of $p^an$ at the position $a$ is the last digit $n_0$ of $n$, and $n_0 \equiv n \bmod p$.

The data. Let $D = \deg f$, let $A \ge 0$ be an integer with $p^{A + 1} > D$, and let $q = p^A$. Let
$$K_{0,A} = k(u_1^{1/q}, \dots, u_m^{1/q}), \qquad K_A = K(u_1^{1/q}, \dots, u_m^{1/q}), \qquad E_A = E(u_1^{1/q}, \dots, u_m^{1/q}),$$
as subfields of $\Omega$, and write $u^{e/q} = \prod_iu_i^{e_i/q}$ for $e \in \mathbb{Z}^m$. From now on the letter $n$ denotes an integer $n \ge 1$ with $p \nmid n$. Each integer $j \ge 1$ is $j = p^an$ with one $a \ge 0$ and one such $n$. For $h \in R[X]$ let
$$\Psi_n(h) = \sum_{a = 0}^A(h^{[p^an]})^{p^{A - a}} \in R[X],$$
and let $\Psi_n = \Psi_n(f) \in K[X]$. If $n > D$, then $\Psi_n = 0$. Let $S = \{n : \Psi_n \ne 0\}$, a finite set. For $n \in S$ the element $\Psi_n(x)$ is not zero, because $x$ is transcendental over $K$, and we let
$$\beta_n = \frac{1}{q}\nu(\Psi_n(x)), \qquad L_n = \beta_n + n\Lambda.$$
We call $L_n$ the *level* of the index $n$.

### The base change

**Lemma 4.9.1 (the base change to the roots of the base).**

1. The field $K_A$ is the field $K^{1/q}$ of the $q$-th roots of the elements of $K$ in $\Omega$. The monomials $u^{e/q}$, $e \in \{0, \dots, q - 1\}^m$, are a basis of $K_A$ over $K$. The value group of $K_A$ is $\frac{1}{q}\Gamma$, and its residue field is $k$.
2. The field $K_{0,A}$ with the variables $u_i^{1/q}$ and the restriction of $\nu$ is a field of the setting of Section 4.5. Its value group is $\frac{1}{q}\Gamma$, and its henselization is $K_{0,A}^h = K_A$.
3. $E_A = K_A(x)^h$. The fields $E_A$ and $E_A(\theta)$ have the value group $\frac{1}{q}\Gamma$ and the residue field $k$. So $E_A(\theta)$ is an immediate extension of $K_A$, and $[E_A(\theta) : E_A] = p$. In particular $\theta \notin E_A$.
4. $\sup\{\nu(x - c) : c \in K_A\} = \Lambda$. More precisely, if $c = \sum_eu^{e/q}c_e$ with $c_e \in K$, then $\nu(x - c) \le \nu(x - c_0)$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* We first show that the values $s(e)/q$, $e \in \{0, \dots, q - 1\}^m$, lie in distinct classes of $\frac{1}{q}\Gamma$ modulo $\Gamma$. If $s(e)/q - s(e')/q \in \Gamma$, then $s((e - e')/q) = s(d)$ for some $d \in \mathbb{Z}^m$. The map $s$ is injective on $\mathbb{Q}^m$, so $(e - e')/q \in \mathbb{Z}^m$, and $e = e'$ because each coordinate of $e - e'$ has an absolute value less than $q$. So $(\frac{1}{q}\Gamma : \Gamma) = q^m$.

1. Since $u_i = (u_i^{1/q})^q \in K$, the field $K_A = K[u_1^{1/q}, \dots, u_m^{1/q}]$ is spanned over $K$ by the $q^m$ monomials $u^{e/q}$, $e \in \{0, \dots, q - 1\}^m$. So $[K_A : K] \le q^m$. The value group of $K_A$ contains $\frac{1}{q}\Gamma$, so the fundamental inequality gives $q^m \le (\Gamma_{K_A} : \Gamma)[k_{K_A} : k] \le [K_A : K] \le q^m$. So all these numbers are equal. Thus the monomials are a basis, $\Gamma_{K_A} = \frac{1}{q}\Gamma$, and the residue field is $k$. Next, by Lemma 4.5.2, parts 1 and 2, the monomials $u^e$, $e \in \{0, \dots, p - 1\}^m$, are a basis of $K$ over $K^p$, so $[K : K^p] = p^m$. The map $t \mapsto t^p$ is an isomorphism of $K$ onto $K^p$ that maps $K^{p^i}$ onto $K^{p^{i + 1}}$. So $[K^{p^i} : K^{p^{i + 1}}] = p^m$ for each $i$, and $[K : K^q] = q^m$. The map $t \mapsto t^q$ is an isomorphism of $K^{1/q}$ onto $K$ that maps $K$ onto $K^q$, so $[K^{1/q} : K] = q^m$. We have $K_A \subseteq K^{1/q}$, and both have the degree $q^m$ over $K$. So $K_A = K^{1/q}$.

2. The field $k$ is algebraically closed, and $\nu$ is trivial on $k$. The values $\nu(u_i^{1/q}) = \nu(u_i)/q$ are positive and linearly independent over $\mathbb{Q}$. So $K_{0,A} = k(u_1^{1/q}, \dots, u_m^{1/q})$ is a field of the setting of Section 4.5, with the map $s_A(d) = s(d)/q$ and the value group $s_A(\mathbb{Z}^m) = \frac{1}{q}\Gamma$. The field $K_A$ is a finite extension of the henselian field $K$, so it is henselian, and it contains $K_{0,A}$. So $K_{0,A}^h \subseteq K_A$. Conversely, $K_{0,A}^h$ is henselian and contains $K_0$, so it contains $K = K_0^h$. It also contains the $u_i^{1/q}$. So it contains $K_A$.

3. The field $E_A$ is a finite extension of the henselian field $E$, so it is henselian, and it contains $K_A(x)$. So $K_A(x)^h \subseteq E_A$. Conversely, $K_A(x)^h$ is henselian and contains $K_0$, so it contains $K$. Then it contains $K(x)$, so it contains $E$, and it contains the $u_i^{1/q}$. So $E_A \subseteq K_A(x)^h$. Now let $L$ be $E$ or $E(\theta)$. Both lie in $F^h$, which is an immediate extension of $K$, so $L$ has the value group $\Gamma$ and the residue field $k$. The field $L(u_1^{1/q}, \dots, u_m^{1/q})$ is spanned over $L$ by the $q^m$ monomials $u^{e/q}$, and its value group contains $\frac{1}{q}\Gamma$. As in part 1, the fundamental inequality shows that its degree over $L$ is $q^m$, that its value group is $\frac{1}{q}\Gamma$, and that its residue field is $k$. For $L = E(\theta)$ this field is $E_A(\theta)$. So $E_A$ and $E_A(\theta)$ have the value group $\frac{1}{q}\Gamma$ and the residue field $k$, as $K_A$ has by part 1. Also $[E_A(\theta) : E] = q^m[E(\theta) : E] = q^mp$ and $[E_A : E] = q^m$, so $[E_A(\theta) : E_A] = p$.

4. Let $c = \sum_eu^{e/q}c_e$ with $c_e \in K$, as in part 1. Then $x - c = (x - c_0) - \sum_{e \ne 0}u^{e/q}c_e$. The value of $x - c_0$ lies in $\Gamma$, because $x \notin K$ and $F$ is immediate over $K$. The value of a nonzero summand $u^{e/q}c_e$ lies in $s(e)/q + \Gamma$. These classes are distinct, so the nonzero summands have distinct values, and $\nu(x - c)$ is the least of them. So $\nu(x - c) \le \nu(x - c_0) < \Lambda$. Since $K \subseteq K_A$, the supremum over $K_A$ is $\Lambda$. $\square$

By part 2, the results of Section 4.5 that are stated for $K_0$, $K$, an immediate extension of $K$ and an element of it hold for $K_{0,A}$, $K_A$, the immediate extension $E_A(\theta)$ of $K_A$ (part 3) and the element $x$. The element $x$ is transcendental over $K_A$, because $K_A$ is algebraic over $K$, and by part 4 its supremum over $K_A$ is the same number $\Lambda$. We use this transfer for three statements. Corollary 4.5.6, whose proof uses the generalized stability theorem (Theorem 4.5.4) and Lemma 4.5.5, shows that $K_A$ is henselian, defectless and algebraically maximal. Lemma 4.5.7 shows that $\sup\{\nu(x - c) : c \in K_A\}$ is not a maximum. Lemma 4.5.9 holds for polynomials $h \in K_A[X]$ and centers $c \in K_A$. The proof of Lemma 4.9.1 uses that $\Gamma$ is the free group $\bigoplus_i\mathbb{Z}\nu(u_i)$, through the injectivity of $s$ on $\mathbb{Q}^m$.

### The reduced form

**Lemma 4.9.2 (the reduced form at a center).** Let $c \in K$. For $a \ge 1$, $1 \le i \le a$ and $p^an \le D$ the root $f_{p^an}(c)^{1/p^i}$ lies in $K_A$. Let
$$r_c = \sum_{a = 1}^A\sum_n\sum_{i = 1}^af_{p^an}(c)^{1/p^i}(X - c)^{p^{a - i}n}, \qquad g^c = f - r_c^p + r_c, \qquad \theta_c = \theta - r_c(x),$$
where the sum over $n$ is over the $n$ with $p^an \le D$, and let $B_n(c) = \sum_{a = 0}^Af_{p^an}(c)^{1/p^a} \in K_A$. Then $r_c, g^c \in K_A[X]$, and:

1. $g^c = f(c) + \sum_nB_n(c)(X - c)^n$.
2. $B_n(c)^q = \Psi_n(c)$. So $B_n(c) = 0$ for each $n \notin S$.
3. $\wp(\theta_c) = g^c(x)$, and $K_A(x, \theta) = K_A(x, \theta_c)$.
4. If $f \in K_0[X]$ and $c \in K_0$, then $r_c$ and $g^c$ lie in $K_{0,A}[X]$.
5. Over each commutative ring $R$ of characteristic $p$, the map $h \mapsto \Psi_n(h)$ is additive, and $\Psi_n(r^p - r) = -r^{[qn]}$ for each $r \in R[X]$. So $\Psi_n(h - \wp(r)) = \Psi_n(h)$ if $\deg r < qn$.

Lean: `Singularity.exists_artinSchreier_reducedForm` and `Singularity.exists_artinSchreier_reducedForm_fiberwise` (part 1 over a commutative ring $R$ of characteristic $p$, with a given family of roots $t_{k,i}$, $t_{k,i + 1}^p = t_{k,i}$, as a hypothesis; the second form collects the terms of equal exponent $n$ into one coefficient), `Singularity.artinSchreierCorrector` and `Singularity.artinSchreierCorrector_pow_char_sub` (the telescoping identity of the proof of part 1), `Singularity.artinSchreierInvariant`, `Singularity.artinSchreierInvariant_pow_char_sub_eq_zero` and `Singularity.artinSchreierInvariant_sub_pow_char_sub` (the polynomial $\Psi_n(h)$ and the last sentence of part 5), `Singularity.hasseDeriv_pow_mul_pow_char_pow` and `Singularity.hasseDeriv_pow_char_pow_of_not_dvd` (the rule (H3)). Part 2 is in Lean in this form: `Singularity.eval_artinSchreierInvariant` (the value of $\Psi_n(h)$ at a point) and `Singularity.sum_pow_eq_eval_artinSchreierInvariant` (if $s_a^{p^a} = h_{p^an}(c)$ for each $a \le A$, then $(\sum_{a = 0}^As_a)^q = \Psi_n(h)(c)$). These are polynomial identities with no valuation. The existence of the roots in $K_A$ and parts 3 and 4 are not in Lean.

*Proof.* The roots. We have $f_j \in K[X]$ and $c \in K$, so $f_j(c) \in K$. For $i \le a \le A$ its $p^i$-th root lies in $K^{1/p^i} \subseteq K^{1/q} = K_A$, by Lemma 4.9.1, part 1. So $r_c \in K_A[X]$ and $g^c \in K_A[X]$.

1. Let $Y = X - c$. Fix $a \ge 1$ and $n$, let $b = f_{p^an}(c)$, and let $t_i = b^{1/p^i}$, so that $t_0 = b$ and $t_i^p = t_{i - 1}$. Let $R_{a,n} = \sum_{i = 1}^at_iY^{p^{a - i}n}$. In characteristic $p$ we get
$$R_{a,n}^p - R_{a,n} = \sum_{i = 1}^at_{i - 1}Y^{p^{a - i + 1}n} - \sum_{i = 1}^at_iY^{p^{a - i}n} = t_0Y^{p^an} - t_aY^n,$$
because for $1 \le i \le a - 1$ the term of the first sum for $i + 1$ is the term of the second sum for $i$. The polynomial $r_c$ is the sum of the $R_{a,n}$, and $\wp$ is additive, so $\wp(r_c) = \sum_{a \ge 1}\sum_n(f_{p^an}(c)Y^{p^an} - f_{p^an}(c)^{1/p^a}Y^n)$. Each index $j$ with $1 \le j \le D$ is $p^an$ with $a \le A$, because $p^a \le D < p^{A + 1}$. So the Taylor formula $f = f(c) + \sum_{a \ge 0}\sum_nf_{p^an}(c)Y^{p^an}$ gives
$$g^c = f - \wp(r_c) = f(c) + \sum_nf_n(c)Y^n + \sum_{a = 1}^A\sum_nf_{p^an}(c)^{1/p^a}Y^n = f(c) + \sum_nB_n(c)Y^n.$$

2. The map $t \mapsto t^q$ is additive, and $(f_{p^an}(c)^{1/p^a})^q = f_{p^an}(c)^{p^{A - a}}$. So $B_n(c)^q = \sum_{a = 0}^A(f_{p^an})^{p^{A - a}}(c) = \Psi_n(c)$. If $n \notin S$, then $\Psi_n = 0$, so $B_n(c)^q = 0$ and $B_n(c) = 0$.

3. $\wp(\theta_c) = \wp(\theta) - \wp(r_c(x)) = f(x) - \wp(r_c)(x) = g^c(x)$. Since $r_c(x) \in K_A(x)$, the fields $K_A(x, \theta)$ and $K_A(x, \theta_c)$ are equal.

4. If $f \in K_0[X]$ and $c \in K_0$, then $f_j(c) \in K_0$. The field $k$ is perfect, so $K_0^{1/p^i} = k(u_1^{1/p^i}, \dots, u_m^{1/p^i}) \subseteq K_{0,A}$ for $i \le A$. So the coefficients of $r_c$ and of $g^c$ lie in $K_{0,A}$.

5. The Hasse derivatives and the map $t \mapsto t^{p^b}$ are additive, so $\Psi_n$ is additive. By (H3) with $b = 1$ and $p \nmid n$, we have $(r^p)^{[n]} = 0$ and $(r^p)^{[p^an]} = (r^{[p^{a - 1}n]})^p$ for $a \ge 1$. So
$$\Psi_n(r^p) = \sum_{a = 1}^A(r^{[p^{a - 1}n]})^{p^{A - a + 1}} = \sum_{a = 0}^{A - 1}(r^{[p^an]})^{p^{A - a}} = \Psi_n(r) - r^{[qn]}.$$
So $\Psi_n(\wp(r)) = -r^{[qn]}$, and $\Psi_n(h - \wp(r)) = \Psi_n(h) + r^{[qn]}$. If $\deg r < qn$, then $r^{[qn]} = 0$. $\square$

The reduced form is in the proof of Lemma 4.2 of F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. There the coefficient of an index $j$ prime to $p$ is a sum over $i \ge 0$ of the roots $f_{jp^i}(c)^{1/p^i}$, each with a constant factor, and the coefficients lie in a finite purely inseparable extension of the base. In characteristic $p$ this is the form of $B_n(c)$ for $j = n$. Proposition 4.8 of that paper proves henselian rationality of a Galois extension of degree $p$ of an immediate function field over a separably tame base of rank one. In this section we do the same computation over the explicit field $K_A$. The field $K_A$ is not tame, because its value group $\frac{1}{q}\Gamma$ is not divisible by $p$, but it is algebraically maximal.

The data do not depend on the choice of $A$. Let $A' = A + 1$ and $q' = pq$. Then $\Psi_n$ for $A'$ is $(\Psi_n)^p + f_{p^{A + 1}n}$, and $f_{p^{A + 1}n} = 0$ because $p^{A + 1}n > D$. So $\Psi_n$ for $A'$ is $(\Psi_n)^p$, the set $S$ is the same, and $\frac{1}{q'}\nu((\Psi_n)^p(x)) = \beta_n$. The levels are also invariants of the class of $f$ modulo $\wp(K[X])$. Let $r \in K[X]$, and choose $A$ with $q > \deg r$ and $p^{A + 1} > D$. Then $\deg(f - \wp(r)) < p^{A + 1}$, and $qn > \deg r$ for each $n$, so part 5 gives $\Psi_n(f - \wp(r)) = \Psi_n(f)$. Thus $\theta$ and $\theta - r(x)$ have the same set $S$ and the same levels $L_n$.

**Example 4.9.3 (the reduced form).** Let $u = u_1$ and $\nu(u) = 1$.

1. $f = X^p$. Then $D = p$, $A = 1$ and $q = p$. The only $j \ge 1$ with $f_j \ne 0$ is $j = p$, with $f_p = 1$. So $\Psi_1 = (f_1)^p + f_p = 1$, and $\Psi_n = 0$ for $n \ge 2$. So $S = \{1\}$, $r_c = X - c$, $B_1(c) = 1$, and $g^c = X^p - (X - c)^p + (X - c) = c^p + (X - c)$, which is part 1.
2. $f = X^{p + 1}$. Then $D = p + 1$, $A = 1$ and $q = p$. In base $p$ the number $p + 1$ has the digits $1, 1$. By (H4), $\binom{p + 1}{j} \equiv 0 \bmod p$ for $2 \le j \le p - 1$, and $\binom{p + 1}{1} \equiv \binom{p + 1}{p} \equiv 1$. So $f_1 = X^p$, $f_p = X$, $f_{p + 1} = 1$, and the other $f_j$ with $j \ge 1$ are zero. This gives $\Psi_1 = X^{p^2} + X$, $\Psi_{p + 1} = 1$, $\Psi_n = 0$ for the other $n$, and $S = \{1, p + 1\}$. At a center $c \in K$ we get $r_c = c^{1/p}(X - c)$, $B_1(c) = c^p + c^{1/p}$, $B_{p + 1}(c) = 1$ and
$$g^c = c^{p + 1} + (c^p + c^{1/p})(X - c) + (X - c)^{p + 1}.$$
Part 2 holds: $B_1(c)^p = c^{p^2} + c = \Psi_1(c)$. Part 1 can be checked directly: with $Y = X - c$, $X^{p + 1} = (Y^p + c^p)(Y + c) = Y^{p + 1} + cY^p + c^pY + c^{p + 1}$, and $\wp(r_c) = cY^p - c^{1/p}Y$. For $p = 2$ and $c = u$ both sides of part 1 are $X^3 + uX^2 + u^{1/2}X + u^3 + u^{3/2}$. The left side is $X^3 - (u^{1/2}X + u^{3/2})^2 + u^{1/2}X + u^{3/2} = X^3 + uX^2 + u^{1/2}X + u^3 + u^{3/2}$. The right side is $u^3 + (u^2 + u^{1/2})(X + u) + (X + u)^3$, and in characteristic 2 the terms $u^2X$ cancel and $u^3$ occurs three times, which gives the same polynomial.
3. $f = X^{p^2} + u^{-1}X^p + u^2X$. Then $D = p^2$, $A = 2$ and $q = p^2$. By (H4), $(X^{p^2})^{[j]} = 0$ for $0 < j < p^2$ and $(X^p)^{[j]} = 0$ for $0 < j < p$. So $f_1 = u^2$, $f_p = u^{-1}$, $f_{p^2} = 1$, and the other $f_j$ with $j \ge 1$ are zero. This gives $\Psi_1 = u^{2p^2} + u^{-p} + 1$, $\Psi_n = 0$ for $n \ge 2$, and $S = \{1\}$. At the center $c = 0$, the index $p = p \cdot 1$ gives the summand $u^{-1/p}X$ of $r_0$, and the index $p^2$ gives the summands $X^p$ and $X$. So
$$r_0 = u^{-1/p}X + X^p + X, \qquad g^0 = (u^2 + u^{-1/p} + 1)X.$$
Directly: $\wp(r_0) = u^{-1}X^p + X^{p^2} + X^p - u^{-1/p}X - X^p - X = X^{p^2} + u^{-1}X^p - u^{-1/p}X - X$, and $f - \wp(r_0) = (u^2 + u^{-1/p} + 1)X$. For $p = 2$ this reads $f = X^4 + u^{-1}X^2 + u^2X$, $r_0 = u^{-1/2}X + X^2 + X$ and $g^0 = (u^2 + u^{-1/2} + 1)X$. The coefficient $u^{-1/p}$ does not lie in $K$: the element $u^{-1}$ is not a $p$-th power in $K$, because its value $-1 = s(-1, 0, \dots, 0)$ does not lie in $p\Gamma$. So here the change needs the field $K_A$.

This statement is not in Lean.

### The identity of the invariants

**Lemma 4.9.4 (the derivatives of $\Psi_1$).** Let $R$ be a commutative ring of characteristic $p$, let $h \in R[X]$, let $A \ge 0$ and $q = p^A$. Then for each $n$,
$$\Psi_1(h)^{[q(n - 1)]} = n\Psi_n(h).$$

Status: a result of this project. The proof is new, and it is not yet in a journal.

Lean: `Singularity.hasseDeriv_artinSchreierInvariant_one` (for $n \ge 1$, over a commutative ring of characteristic $p$).

*Proof.* The lemma has no hypothesis on the degree of $h$. Let $0 \le a \le A$ and $b = A - a$. The summand of $\Psi_1(h)$ for $a$ is $(h^{[p^a]})^{p^b}$. The order $q(n - 1) = p^b \cdot p^a(n - 1)$ is divisible by $p^b$, so (H3) gives
$$((h^{[p^a]})^{p^b})^{[q(n - 1)]} = ((h^{[p^a]})^{[p^a(n - 1)]})^{p^b}.$$
By (H1), $(h^{[p^a]})^{[p^a(n - 1)]} = \binom{p^an}{p^a}h^{[p^an]}$, and by (H4), $\binom{p^an}{p^a} \equiv n \bmod p$. The image of $n$ in $\mathbb{F}_p \subseteq R$ satisfies $n^{p^b} = n$. So the summand gives $n(h^{[p^an]})^{p^{A - a}}$. The sum over $a$ is $n\Psi_n(h)$. $\square$

For $f = X^{p + 1}$ (Example 4.9.3, item 2) and $n = p + 1$ we have $q(n - 1) = p^2$, and indeed $(X^{p^2} + X)^{[p^2]} = 1 = (p + 1)\Psi_{p + 1}$.

**Lemma 4.9.5 (a derivative raises the value).** Let $h \in K[X]$, and let $j \ge 1$ with $h^{[j]} \ne 0$. Then $\nu(h^{[j]}(x)) + j\Lambda > \nu(h(x))$.

This statement is not in Lean.

*Proof.* The polynomial $h$ is not constant, because $h^{[j]} \ne 0$ with $j \ge 1$. We follow the proof of Lemma 4.5.10. Lemma 4.5.9 for $h$ gives $\lambda_h < \Lambda$ and a finite set $E_h$. The index $j$ occurs in $m_h$. Choose $c \in K$ with $\rho = \nu(x - c) \ge \lambda_h$ and $\rho \notin E_h$. This is possible because the values $\nu(x - c)$ in $[\lambda_h, \Lambda)$ are infinite in number. Then $\nu(h^{[j]}(x)) + j\rho \ge m_h(\rho) = \nu(h(c) - h(x)) > \nu(h(x))$. Since $\rho < \Lambda$ by Lemma 4.5.7, we get $\nu(h^{[j]}(x)) + j\Lambda > \nu(h(x))$. $\square$

**Corollary 4.9.6 (the index 1 has the least level).** Let $n \in S$ with $n \ge 2$. Then $1 \in S$ and $L_n > L_1$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* By Lemma 4.9.4 for $h = f$, $\Psi_1^{[q(n - 1)]} = n\Psi_n$. Since $p \nmid n$, the element $n$ is a unit of $\mathbb{F}_p$, and $n\Psi_n \ne 0$. So $\Psi_1 \ne 0$ and $1 \in S$. Lemma 4.9.5 for $h = \Psi_1$ and $j = q(n - 1)$ gives $\nu(n\Psi_n(x)) + q(n - 1)\Lambda > \nu(\Psi_1(x))$. Since $\nu(n) = 0$, division by $q$ gives $\beta_n + (n - 1)\Lambda > \beta_1$, that is, $L_n > L_1$. $\square$

### The set of indices is not empty

**Lemma 4.9.7 (the set $S$ is not empty).** $S \ne \emptyset$, and $1 \in S$.

This statement is not in Lean.

*Proof.* Assume that $S = \emptyset$, and let $c \in K$. By Lemma 4.9.2, parts 1 and 2, $B_n(c) = 0$ for each $n$, so $g^c = f(c) \in K$. By part 3, $\wp(\theta_c) = f(c)$, so $\theta_c$ is algebraic over $K_A$. The field $K_A(\theta_c)$ lies in $E_A(\theta)$, which is an immediate extension of $K_A$ by Lemma 4.9.1, part 3. So $K_A(\theta_c)$ is an immediate algebraic extension of $K_A$. By Lemma 4.9.1, part 2, Corollary 4.5.6 holds for $K_{0,A}$: its proof applies the generalized stability theorem of Kuhlmann (Theorem 4.5.4) to $K_{0,A}/k$, and then Lemma 4.5.5. So $K_A = K_{0,A}^h$ is algebraically maximal, and $\theta_c \in K_A$. Then $\theta = \theta_c + r_c(x) \in K_A(x) \subseteq E_A$. This contradicts Lemma 4.9.1, part 3. So $S \ne \emptyset$. If $1 \notin S$, then $S$ contains some $n \ge 2$, and Corollary 4.9.6 gives $1 \in S$. So $1 \in S$ in each case. $\square$

The lemma uses the hypothesis $\theta \notin E$. For example, $f = X^p - X$ has $\Psi_1 = (f_1)^p + f_p = (-1)^p + 1 = 0$ and $S = \emptyset$, and here $\theta - x \in \mathbb{F}_p$, so $\theta \in E$.

### The linear term is dominant over the roots of the base

**Theorem 4.9.8 (the Artin-Schreier step over $K_A$).** Let $\Lambda < \infty$ and $\theta \notin E = K(x)^h$, and let $A$, $q$, $S$ and the levels $L_n$ be as in the setting. The index of the least level is $n_1 = 1$, and its level is
$$L_1 = \Lambda + \frac{1}{q}\nu(\Psi_1(x)).$$
There is $\lambda_0 < \Lambda$ such that for each $c \in K$ with $\nu(x - c) \ge \lambda_0$ these statements hold, with the polynomial $g^c \in K_A[X]$ and the element $\theta_c$ of Lemma 4.9.2:

1. $\nu(g^c_1(x)) + \Lambda = L_1$, and $\nu(g^c_k(x)) + k\Lambda > L_1$ for each $k \ge 2$ with $g^c_k \ne 0$. So the linear term of $g^c$ at $x$ is dominant over $K_A$, in the sense of Lemma 4.5.11 for the base $K_A$.
2. $x \in K_A(\theta_c)^h$, and $E_A(\theta) = K_A(x, \theta)^h = K_A(\theta_c)^h$.
3. If $f \in K_0[X]$, then such a center $c$ exists in $K_0$. For such a $c$ we have $\theta_c \in K_{0,A}(x, \theta)$, $E_A(\theta) = K_{0,A}(\theta_c)^h$ and $K_{0,A}(x, \theta) \subseteq K_{0,A}(\theta_c)^h$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* By Lemma 4.9.7, $1 \in S$, and by Corollary 4.9.6, $L_n > L_1$ for each $n \in S$ with $n \ge 2$. So $n_1 = 1$, and $L_1 = \beta_1 + \Lambda$ is the formula of the statement.

The choice of $\lambda_0$. For each $n \in S$, Lemma 4.5.9, part 1, for $h = \Psi_n \in K[X]$ gives $\lambda_n < \Lambda$ such that $\nu(\Psi_n(c)) = \nu(\Psi_n(x))$ for each $c \in K$ with $\nu(x - c) \ge \lambda_n$. Let $\eta = \min\{L_n - L_1 : n \in S, n \ge 2\}$, and $\eta = 1$ if there is no such $n$. Then $\eta > 0$. Choose $\lambda_0 < \Lambda$ with $\lambda_0 \ge \lambda_n$ for each $n \in S$ and $D(\Lambda - \lambda_0) < \eta$.

1. Let $c \in K$ with $\rho = \nu(x - c) \ge \lambda_0$, and let $\varepsilon = \Lambda - \rho$. By Lemma 4.5.7, $\rho < \Lambda$, so $0 < \varepsilon$ and $D\varepsilon < \eta$. For $n \in S$, Lemma 4.9.2, part 2, gives $\nu(B_n(c)) = \frac{1}{q}\nu(\Psi_n(c)) = \beta_n$, and $B_n(c) = 0$ for $n \notin S$. By Lemma 4.9.2, part 1, and (H2), for each $k \ge 1$,
$$g^c_k = \sum_{n \in S,\ n \ge k}\binom{n}{k}B_n(c)(X - c)^{n - k}.$$
The binomial coefficient is $0$ or a unit, so the summand for $n$ at $x$ is $0$ or has the value
$$\beta_n + (n - k)\rho = L_n - k\Lambda - (n - k)\varepsilon.$$
Let $k = 1$. The summand for $n = 1$ is $B_1(c)$, with the value $L_1 - \Lambda$. A summand for $n \ge 2$ has a value at least $L_n - \Lambda - (n - 1)\varepsilon \ge L_1 + \eta - \Lambda - (D - 1)\varepsilon > L_1 - \Lambda$. So $\nu(g^c_1(x)) = L_1 - \Lambda$. Let $k \ge 2$. Each summand has $n \ge k \ge 2$, so its value is at least $L_n - k\Lambda - (n - k)\varepsilon \ge L_1 + \eta - k\Lambda - D\varepsilon > L_1 - k\Lambda$. So $\nu(g^c_k(x)) + k\Lambda > L_1$ if $g^c_k(x) \ne 0$, and $g^c_k(x) \ne 0$ if $g^c_k \ne 0$, because $x$ is transcendental over $K_A$. Thus the minimum of $\nu(g^c_k(x)) + k\Lambda$ over the $k \ge 1$ with $g^c_k \ne 0$ is attained only at $k = 1$, and the dominant index of $g^c$ over $K_A$ is $1$.

2. Fix $c$ as in part 1. Let $L' = \{k \ge 1 : g^c_k \ne 0\}$ and $\varphi'_k = \nu(g^c_k(x))$ for $k \in L'$. Then $1 \in L'$, and by part 1, $\varphi'_1 + \Lambda < \varphi'_k + k\Lambda$ for each $k \in L'$ with $k \ge 2$. The set $L'$ is finite, so by continuity there is $\kappa > 0$ with $\varphi'_1 + \lambda < \varphi'_k + k\lambda$ for each $\lambda \in (\Lambda - \kappa, \Lambda]$ and each $k \in L'$ with $k \ge 2$. By the transfer after Lemma 4.9.1, Lemma 4.5.9, part 1, holds over $K_A$. For each $k \in L'$ it gives $\lambda'_k < \Lambda$ such that $\nu(g^c_k(c')) = \varphi'_k$ for each $c' \in K_A$ with $\nu(x - c') \ge \lambda'_k$. Choose $c' \in K$ with $\lambda' = \nu(x - c')$, $\lambda' > \Lambda - \kappa$ and $\lambda' \ge \lambda'_k$ for each $k \in L'$. Then $c' \in K_A$, $x \ne c'$, $g^c_1(c') \ne 0$, and for each $k \ge 2$ either $g^c_k = 0$ or
$$\nu(g^c_k(c')) + k\lambda' = \varphi'_k + k\lambda' > \varphi'_1 + \lambda' = \nu(g^c_1(c')) + \lambda'.$$
Now apply Proposition 4.7.10 with $K_1 = K_A$, $F_1 = E_A(\theta)$, the polynomial $g^c \in K_A[X]$, the elements $x$ and $y = \theta_c$ of $F_1$, and the center $c'$. The field $F_1$ is an immediate extension of $K_A$ by Lemma 4.9.1, part 3, and $g^c(x) = \wp(\theta_c) \in K_A(\theta_c)$ by Lemma 4.9.2, part 3. The field $F_1$ is a finite extension of the henselian field $E$, so it is henselian, and $F_1^h = F_1$. Thus the henselizations of Proposition 4.7.10 are the henselizations in $\Omega$, and the proposition gives $x \in K_A(\theta_c)^h$. Then $\theta = \theta_c + r_c(x) \in K_A(\theta_c)^h$, so $K_A(x, \theta) \subseteq K_A(\theta_c)^h$. Since $\theta_c \in K_A(x, \theta)$, we get $K_A(\theta_c)^h = K_A(x, \theta)^h$. Finally $K_A(x, \theta)^h$ contains $K_A(x)^h = E_A$ (Lemma 4.9.1, part 3) and $\theta$, so it contains $E_A(\theta)$. The field $E_A(\theta)$ is henselian and contains $K_A(x, \theta)$, so it contains $K_A(x, \theta)^h$. So $E_A(\theta) = K_A(x, \theta)^h$.

3. Let $f \in K_0[X]$. By Lemma 4.5.8, for each $\lambda < \Lambda$ there is $c \in K_0$ with $\nu(x - c) > \lambda$. Indeed, the set $X \subseteq \mathbb{Z}^m$ of that lemma is infinite and $X \cap \{s \le \lambda\}$ is finite, so there is $e \in X$ with $s(e) > \lambda$, and the truncation $c_e \in K_0$ has $\nu(x - c_e) = s(e)$. Take $c \in K_0$ with $\nu(x - c) \ge \lambda_0$. By Lemma 4.9.2, part 4, $r_c \in K_{0,A}[X]$, so $\theta_c \in K_{0,A}(x, \theta)$. The field $K_{0,A}(\theta_c)^h$ contains $K_{0,A}^h = K_A$ (Lemma 4.9.1, part 2), so it contains $K_A(\theta_c)$ and $K_A(\theta_c)^h$. The other inclusion is clear. So $K_{0,A}(\theta_c)^h = K_A(\theta_c)^h = E_A(\theta)$ by part 2, and this field contains $K_{0,A}(x, \theta)$. $\square$

The level $L_1$ does not depend on the center $c$, and by the remark after Lemma 4.9.2 it does not depend on $A$. The proof does not use the cone lemma (Lemma 4.5.13) or the cone theorems (Theorems 4.5.14 and 4.7.11). It uses that $\Gamma$ is the free group $\bigoplus_i\mathbb{Z}\nu(u_i)$ through Lemma 4.9.1 and through Theorem 4.5.4, which needs a function field without transcendence defect. By part 3, the field $K_{0,A}(x, \theta)$, which is an immediate extension of $K_{0,A}$ of transcendence degree one, is henselian rational over $K_{0,A}$, with the generator $\theta_c$.

**Example 4.9.9 (the levels).** Let $m \ge 2$, $u = u_1$ and $\nu(u) = 1$, and assume the hypotheses of Theorem 4.9.8. By Lemma 4.7.1 the hypothesis $\Lambda < \infty$ needs $m \ge 2$.

1. $f = X^p$. Here $\Psi_1 = 1$, so $L_1 = \Lambda$. Indeed $g^c_1 = 1$ (Example 4.9.3, item 1), and $\nu(g^c_1(x)) + \Lambda = \Lambda$. Here $r_c = X - c$ has its coefficients in $K$, and $x = \wp(\theta_c) + c - c^p \in K(\theta_c)$.
2. $f = X^{p + 1}$. If $\nu(x) \ge 0$, then $\nu(\wp(\theta)) = (p + 1)\nu(x) \ge 0$, and Proposition 4.7.7 with $K_1 = K$, $F_1 = F$ and $r = 0$ gives $\theta \in E$. So this case gives no step, and the hypothesis $\theta \notin E$ gives $\nu(x) < 0$. Then $\nu(x^{p^2}) = p^2\nu(x) < \nu(x)$, so $\nu(\Psi_1(x)) = \nu(x^{p^2} + x) = p^2\nu(x)$ and $L_1 = p\nu(x) + \Lambda$. Also $L_{p + 1} = \frac{1}{p}\nu(1) + (p + 1)\Lambda$, so $L_{p + 1} - L_1 = p(\Lambda - \nu(x)) > 0$, because $\nu(x) = \nu(x - 0) < \Lambda$. This agrees with Corollary 4.9.6. A direct check: by (H2), $g^c_1 = B_1(c) + \binom{p + 1}{1}(X - c)^p = X^p + c^{1/p}$, so $g^c_1(x)^p = x^{p^2} + c$. For $\rho = \nu(x - c) > \nu(x)$ we have $\nu(c) = \nu(x) > p^2\nu(x)$, so $\nu(g^c_1(x)) = p\nu(x)$ and $\nu(g^c_1(x)) + \Lambda = L_1$. The other derivatives are $g^c_p = X - c$, $g^c_{p + 1} = 1$ and $g^c_k = 0$ for $2 \le k \le p - 1$.
3. $f = X^{p^2} + u^{-1}X^p + u^2X$. Here $q = p^2$, and $\Psi_1 = u^{2p^2} + u^{-p} + 1$ has the value $-p$. So $L_1 = \Lambda - 1/p$. By Example 4.9.3, item 3, $g^0 = BX$ with $B = u^2 + u^{-1/p} + 1$, and $\nu(B) = -1/p$. So $\nu(g^0_1(x)) + \Lambda = L_1$, also at the center $0$. Here $x = \wp(\theta_0)/B \in K_A(\theta_0)$ and $K_A(x, \theta) = K_A(\theta_0)$, with $\theta_0 = \theta - u^{-1/p}x - x^p - x$. The coefficient $u^{-1/p}$ of $r_0$ does not lie in $K$.

This statement is not in Lean.

### What this section does not prove

The results above are one case of one step over a larger base. We list what stays open.

- The descent from $K_A$ to $K$. Theorem 4.9.8 gives a generator $\theta_c$ over $K_A$, and the polynomial $r_c$ has its coefficients in $K_A$, in general not in $K$ (Example 4.9.3, item 3). Let $y = \theta_c^q$. Then $y = \theta^q - r_c^q(x)$, and $r_c^q$ has its coefficients in $K_A^q = K$, so $y \in K(x, \theta)$. The map $t \mapsto t^q$ is an automorphism of $\Omega$ that multiplies the values by $q$, so it maps the henselization of a subfield $L$ onto the henselization of $L^q$. It maps $K_A$ onto $K$ and $K_A(\theta_c)^h$ onto $K(y)^h$. So $x^q \in K(y)^h$. The field $K(y)^h(x)$ is a finite extension of a henselian field, so it is henselian. It contains $\theta^q = y + r_c^q(x)$, so it contains $\theta = \theta^q - \sum_{i = 0}^{A - 1}f(x)^{p^i}$, and it contains $E(\theta) = K(x, \theta)^h$. Conversely, $E(\theta)$ is henselian and contains $y$ and $x$, so it contains $K(y)^h(x)$. So $E(\theta) = K(y)^h(x)$, and this is a purely inseparable extension of degree at most $q$ of $K(y)^h$. The element $x^q$ is in general not a rational function of $y$, and $K(y)^h$ is not a base of the form of Section 4.5. So Theorem 4.8.6 does not apply. The section does not treat this descent. It does not give a generator of $E(\theta)$ over $K$, and Question 4.7.25 stays open.
- Henselian rationality over a base that is not tame. Kuhlmann lists henselian rationality of immediate function fields of transcendence degree one over a base that is not tame as an open problem, the problem (HR), in F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135. The field $K$ is not tame. This section proves a case of this problem over $K_A$, not over $K$.
- The same descent in the work of Temkin. Temkin proves local uniformization after a purely inseparable extension of the field, and in [Tem13, Remark 1.3.5] he names the problem of the descent from such an extension. The descent from $K_A$ to $K$ above is of this kind. This section does not solve it.
- A tower of steps, and a mixed tower. Theorem 4.9.8 treats one step over $K(x)$. For a second step over $E_A(\theta)$ the right side is in general not a polynomial in one generator over $K_A$, and the base $K_A$ changes with each step. We do not treat a tower. Section 4.10 treats one purely inseparable step over a field inside $K_0(y)^h$, but not a tower and not the descent above.
- A rational function. Lemma 4.9.2 uses the Taylor expansion of a polynomial. We do not treat $\wp(\theta) = f(x)$ with $f \in K(X)$ a rational function that is not a polynomial.
- A base that is not $k(u)$ with the monomial valuation, and rank more than one. Lemma 4.9.1 uses the basis $u^{e/q}$ and the free value group $\Gamma$, and the transfer uses the results of Section 4.5 for $K_{0,A}$. These proofs do not apply over a base $K(x_1)^h$ with $x_1$ immediate over $K$ and $\Lambda(x_1) < \infty$, and they do not apply to a valuation of rank 2 or more.
- The global problem. The section works along one valuation, for one step. It does not give a regular center of a step of degree $p$ over a general regular model.

Local uniformization in characteristic $p$ in transcendence degree 4 or more is open (Volume 9, Conjecture 2.3.1, for transcendence degree 4). Resolution of singularities in characteristic $p$ in dimension 4 or more is open. This section does not prove either of them. It proves one case of one step over a larger base.

We state the status of the parts of this section in plain words.

- Lemma 4.9.2 is known: the reduced form is in the proof of Lemma 4.2 of Kuhlmann's paper on henselian rationality cited after it. Lemmas 4.9.5 and 4.9.7 and part 5 of Lemma 4.9.2 are elementary. We prove them here in full. The algebra of Lemma 4.9.2 is in Lean.
- Lemma 4.9.1, Lemma 4.9.4, Corollary 4.9.6 and Theorem 4.9.8 are a result of this project. The proofs are new, and they are not yet in a journal. A second reader has checked them. An outside expert has not yet read them.
- The proofs use from Section 4.5 Lemma 4.5.2, Theorem 4.5.4, Lemma 4.5.5, Corollary 4.5.6, Lemmas 4.5.7 to 4.5.10 and the notion of the dominant index of Lemma 4.5.11; from Section 4.7 Lemma 4.7.1, Proposition 4.7.7, Corollary 4.7.9 and Proposition 4.7.10; and they refer to Question 4.7.25 and to Theorem 4.8.6.
- The algebra of Lemma 4.9.2 and Lemma 4.9.4 are in Lean. No other statement of this section is in Lean.

### References and remarks

The theorem of Artin and Schreier is in [Lan02, Chapter VI, Section 6]. Hensel's lemma, the henselization, the fundamental inequality and the uniqueness of the extension of a valuation of a henselian field are in [Kuh-book]. The generalized stability theorem is [Kuh10]. The reduced form and henselian rationality over a separably tame base are from F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508, Lemma 4.2 and Proposition 4.8. The problem (HR) is in F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135. The use of henselian rationality for local uniformization is in [KK09], and local uniformization of Abhyankar valuations is [KK05]. The reduction of local uniformization to steps of degree $p$ and the theorem on local uniformization after a purely inseparable extension are from [Tem13]; see Sections 4.1 to 4.3.
