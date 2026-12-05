---
title: "The tame descent and the dominant index question at the second level"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The tame descent and the dominant index question at the second level

Section 9.6 follows the proof of Chapter 4 at the second level, and it stops at two places. The first is the tame descent: Proposition 4.6.2 brings a henselian rational form down from $L_s(y)$ to $L_s$, and its proof uses Lemmas 4.5.6 to 4.5.11 over a henselian monomial base. At the second level the base is $N_1(y)$, and Remark 9.6.8 shows that it is not a henselian monomial base. The second is Question 9.6.11: does each defect step over $N_2$ have a representative of one of the two kinds of Proposition 9.6.10?

This section makes one observation and follows it through. The proofs of Section 4.5 use the monomial base in one way only: they need the bound $\nu(W - r) < \operatorname{dist}(W, B)$ for each element $r$ that is algebraic over the base $B$. By Lemma 9.6.1 this bound is the transcendental approximation type of $W$ over $B$. So we put the type into the hypothesis. We call an element with a finite distance and the transcendental type a *t-element*, and a coordinate that is a t-element a *t-coordinate* (Definition 9.26.2).

With this word the section proves the following. The type of $t_2$ passes between $N_1$ and every algebraic extension of $N_1$, in the form of pseudo Cauchy sequences that a formal proof needs (Proposition 9.26.5). A polynomial in a t-element is a t-element (Proposition 9.26.6), and the type of an Artin-Schreier generator is an exact distance equation (Proposition 9.26.8). The tame descent holds over every henselian base $B$ between $h(K_0)$ and $L$ when $L(y)$ has a t-coordinate over $B(y)$ (Theorem 9.26.11). A Galois invariant Artin-Schreier class descends (Lemma 9.26.15). On Question 9.6.11 we prove that a representative of degree less than $p$ always gives a positive answer (Proposition 9.26.18), that the obstruction (O0) of Question 9.6.18 disappears (Corollary 9.26.20), and that a peeling process answers the question under three hypotheses (Theorem 9.26.25). The main hypothesis splits into two parts (P1) and (P2) (Proposition 9.26.26). Last, we state a form $\mathrm{HR}^t(L)$ of the henselian rational form after a tame base change that gives T5-HR for $L$ with no further descent argument (Proposition 9.26.29).

The section does not prove T5-HR in any new cell. It does not answer Question 9.6.11. Section 9.28 answers it in the negative (Theorem 9.28.23 and Corollary 9.28.25). It refers to Sections 9.24 and 9.25 only by number, and it does not use their results.

### Setting

We keep the setting of Section 9.6: $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $E = K_0(t_1)$, $F = E(t_2)$, $N_1 = h(E)$, $N_2 = h(F)$, $\lambda_1 = \operatorname{dist}(t_1, h(K_0))$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$. The field $\tilde\Omega$ is an algebraic closure of $\hat F$, with the unique extension of $\nu$, and all fields lie in $\tilde\Omega$. We write $\wp(u) = u^p - u$, $\operatorname{dist}(u, B) = \sup\nu(u - B)$, and $f^{[i]}$ for the Hasse derivative of order $i$. A *defect step* over a henselian field $B$ is an immediate extension $B(\theta)/B$ of degree $p$ with $\wp(\theta) \in B$.

Tame roots. Let $n_0 \ge 1$ be prime to $p$, and let $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$. The group $G$, the index set $A$, the characters $\chi_a$ and the monomials $y^a$ are as in Lemma 4.5.4, and for a henselian field $L$ with $h(K_0) \subseteq L$, the value group $\Gamma$ and the residue field $k$, the components $u_a$ of $u \in L(y)$ are as in Lemma 4.6.1, with $L$ in the place of $F^h$. Section 9.6 uses the letter $y$ also for $x^{1/q}$ after Lemma 9.6.12. In this section $y$ always means the tame roots, and we write $x^{1/q}$ for the Frobenius roots. So $N_1^{1/q}$ is the field $h(k(x^{1/q}, t_1^{1/q}))$ of Lemma 9.6.12.

The polynomial variable is $S$ when we evaluate at $t_2$, as in Definition 9.6.16, and $X$ otherwise. For a polynomial $P$ over a field $B$ and an element $W$ with $\delta = \operatorname{dist}(W, B) < \infty$ we put $\beta_i(P) = \nu(P^{[i]}(W))$ for $i \ge 1$, $\mu_P = \min_{i \ge 1}(\beta_i(P) + i\delta)$, $M(P)$ for the set of the indices $i \ge 1$ where the minimum is attained, and $J(P) = \max M(P)$, as in Definition 3.53.4. We name the base and the element each time.

### Why the tame descent fails at the second level

**Remark 9.26.1 (where Proposition 4.6.2 uses the base).** The proof of Proposition 4.6.2 uses Lemmas 4.5.1, 4.5.2, 4.5.4 to 4.5.11, 4.5.18 and 4.6.1. Lemmas 4.5.1 and 4.5.2 hold for every field and every immediate extension. Lemma 4.5.4 needs only a henselian base that contains $h(K_0)$ and has the value group $\Gamma$ and the residue field $k$, as the proof of Proposition 9.6.7 notes. The other lemmas use the henselian monomial base $B = k(z)^h$ in one way. Lemma 4.5.3 gives a pseudo Cauchy sequence $(d_s)$ in $k(z)$ of transcendental type over $B$ with the limit $W$. Then an element $r$ that is algebraic over $B$ cannot satisfy $\nu(W - r) \ge \delta$: it would be a limit of $(d_s)$, and Lemma 3.54.2, part 2, would make it transcendental. The proof of Lemma 4.5.6 uses this bound for the roots of a polynomial, and part (i) of the proof of Lemma 4.5.18 uses the same sequence for the transcendence of $W'$. Lemmas 4.5.7, 4.5.10 and 4.5.11 use the base only through Lemma 4.5.6. At the second level the base $N_1(y)$ loses (B1) and (B2) of Remark 9.6.8, and Lemma 4.5.3 has no proof. But the bound itself is a property of $W$, and Lemma 9.6.1 names it.

This statement is not in Lean.

**Definition 9.26.2 (t-elements and t-coordinates).** Let $B \subseteq \tilde\Omega$ be a subfield, and let $W \in \tilde\Omega$.

1. $W$ is a *t-element* over $B$ if $\operatorname{dist}(W, B) < \infty$ and the approximation type of $W$ over $B$ is transcendental (Definition 3.58.2).
2. Let $B'$ and $L'$ be henselian fields with $B' \subseteq L' \subseteq \tilde\Omega$ and $L'/B'$ immediate. An element $W \in L'$ is a *t-coordinate* of $L'$ over $B'$ if $W$ is a t-element over $B'$ and $L' = B'(W)^h$, the henselization inside $L'$.
3. The *algebraic point test* for $W$ over $B$ is the condition: $\operatorname{dist}(W, B) < \infty$, and $\nu(W - \alpha) < \operatorname{dist}(W, B)$ for each $\alpha \in \tilde\Omega$ that is algebraic over $B$.

By Lemma 9.6.1, parts 1 and 2, $W$ is a t-element over $B$ if and only if it passes the algebraic point test. A t-element is transcendental over $B$: if it were algebraic, the test with $\alpha = W$ would give $\infty < \operatorname{dist}(W, B)$. So a t-coordinate is a coordinate in the sense of Section 4.5 (transcendental, immediate, $L' = B'(W)^h$ and a finite distance), together with the algebraic point test.

The test can be read in any algebraically closed field $\Omega'$ of rank one that contains $B$ and $W$. Lemma 9.6.1 holds in $\Omega'$, and the type depends only on the valued field $B(W)$. So the test in $\Omega'$ and the test in $\tilde\Omega$ give the same answer. When $B$ is henselian, the valuation of $B$ has exactly one extension to its algebraic closure. So the elements $\alpha$ that the test uses form, in each $\Omega'$, a copy of the same valued field $B^{ac}$.

This statement is not in Lean.

The next lemma gives the type in the language of sequences. A formal proof needs this form, because it avoids suprema. Pseudo Cauchy sequences, limits and the transcendental type are as in Lemma 3.54.2.

**Lemma 9.26.3 (the type through sequences).** Let $B \subseteq \tilde\Omega$ be a subfield, and let $W \in \tilde\Omega$.

1. Let $W$ be a t-element over $B$ with $\delta = \operatorname{dist}(W, B)$, and let $c_n \in B$ be such that $\nu(W - c_n)$ increases strictly with the limit $\delta$. Then $(c_n)$ is a pseudo Cauchy sequence of transcendental type, $W$ is a limit of it, and $\rho_n = \nu(W - c_n)$.
2. Let $(c_n)$ be a pseudo Cauchy sequence in $B$ of transcendental type, with a limit $W$, and assume that $\rho_n$ tends to a finite number $\delta$. Then $\operatorname{dist}(W, B) = \delta$, and $W$ is a t-element over $B$.
3. Let $(c_n)$ be a pseudo Cauchy sequence in $B$, and let $\beta \in \tilde\Omega$. Then $\beta$ is a limit of $(c_n)$, or $\nu(c_n - \beta)$ is constant for all large $n$.

Status: elementary. We give the proof, and we do not claim that it is new. Part 3 is the dichotomy of Kaplansky [Kap42].

This statement is not in Lean.

*Proof.* (1) Put $\gamma_n = \nu(W - c_n)$. Since $\gamma_{n+1} > \gamma_n$, $\nu(c_{n+1} - c_n) = \gamma_n$. So $\rho_n = \gamma_n$ is strictly increasing, the sequence is pseudo Cauchy, and $W$ is a limit. Let $h \in B[X]$ be nonzero, and write $h = u\prod_j(X - r_j)$ in $\tilde\Omega[X]$. Each $r_j$ is algebraic over $B$, so $\nu(W - r_j) < \delta$ by the algebraic point test. For large $n$, $\gamma_n$ is larger than each $\nu(W - r_j)$, and then $\nu(c_n - r_j) = \nu(W - r_j)$. So $\nu(h(c_n)) = \nu(u) + \sum_j\nu(W - r_j)$ for all large $n$.

(2) We have $\nu(W - c_n) = \rho_n$, so $\operatorname{dist}(W, B) \ge \delta$. Let $\alpha \in \tilde\Omega$ be algebraic over $B$, and assume that $\nu(W - \alpha) \ge \delta$. Then $\nu(W - c_n) = \rho_n < \delta \le \nu(W - \alpha)$, so $\nu(\alpha - c_n) = \rho_n$ for each $n$, and $\alpha$ is a limit of $(c_n)$. Lemma 3.54.2, part 2, applied in the valued field $B(\alpha)$, says that $\alpha$ is transcendental over $B$. This is false. So $\nu(W - \alpha) < \delta$ for each algebraic $\alpha$. For $\alpha \in B$ this gives $\operatorname{dist}(W, B) \le \delta$. So the distance is $\delta$, and the algebraic point test holds.

(3) Put $s_n = \nu(c_n - \beta)$. Recall $\nu(c_j - c_n) = \rho_n$ for $j > n$. Assume first that $s_{n_1} < \rho_{n_1}$ for some $n_1$. For $n > n_1$, $c_n - \beta = (c_n - c_{n_1}) + (c_{n_1} - \beta)$, and the first term has the value $\rho_{n_1} > s_{n_1}$. So $s_n = s_{n_1}$ for all $n \ge n_1$. Otherwise $s_n \ge \rho_n$ for each $n$. Then $c_n - \beta = (c_n - c_{n+1}) + (c_{n+1} - \beta)$, where the first term has the value $\rho_n$ and the second a value $s_{n+1} \ge \rho_{n+1} > \rho_n$. So $s_n = \rho_n$ for each $n$, and $\beta$ is a limit. $\square$

**Example 9.26.4 (t-coordinates and a coordinate that is not one).**

1. Let $B = k(z)^h$ be a henselian monomial base, and let $W$ be a coordinate of $L$ over $B$ in the sense of Section 4.5, with $\delta = \operatorname{dist}(W, B)$. Lemma 4.5.3 gives a pseudo Cauchy sequence $(d_s)$ in $k(z) \subseteq B$ of transcendental type over $B$, with the limit $W$ and with $\rho_s = \nu(W - d_s)$ increasing to $\delta < \infty$. By Lemma 9.26.3, part 2, $W$ is a t-element over $B$. So over a henselian monomial base every coordinate is a t-coordinate. This includes $t$ over $K_0^h$ and the coordinates over $K' = h(k(y))$ in Chapter 4.
2. Let $t_1$ be the element of Proposition 4.4.5, and let $\theta$ be as in Remark 9.6.8, item (B2), so that $N'_1(\theta)/N'_1$ is a defect step over $N'_1 = N_1(y)$ and $\delta_\theta = \operatorname{dist}(\theta, N'_1)$ is finite. The element $\theta$ is algebraic, so it is not a t-element. Now choose $e \in \mathbb{Z}^m$ with $\nu(x^e) + \nu(t_2) > \delta_\theta$, and put $W = \theta + x^et_2$. The element $t_2$ is transcendental over $N'_1(\theta)$, so $W$ is transcendental over $N'_1$. For $c \in N'_1$ we have $\nu(\theta - c) < \delta_\theta < \nu(W - \theta)$ by Lemma 4.5.2, so $\nu(W - c) = \nu(\theta - c)$ and $\operatorname{dist}(W, N'_1) = \delta_\theta < \infty$. But $\nu(W - \theta) > \delta_\theta$, and $\theta$ is algebraic over $N'_1$. So $W$ is transcendental, it has a finite distance, and it fails the algebraic point test. Over $N'_1$ the type is a real condition.

This statement is not in Lean.

### The type of $t_2$ over $N_1(y)$

Proposition 9.6.7, part 3, says that $t_2$ keeps its type over $N_1(y)$. We prove this again in the form of sequences, we add the converse, and we add the other algebraic extensions of $N_1$ that the rest of the section uses.

**Proposition 9.26.5 (the type over algebraic extensions).** Let $B \subseteq B' \subseteq \tilde\Omega$ be fields with $B'/B$ algebraic, and let $W \in \tilde\Omega$.

1. Let $(c_n)$ be a pseudo Cauchy sequence in $B$ of transcendental type over $B$, with the limit $W$. Then $(c_n)$, read as a sequence in $B'$, is of transcendental type over $B'$.
2. If $W$ is a t-element over $B$, then $\operatorname{dist}(W, B') = \operatorname{dist}(W, B)$, the supremum is not attained, and $W$ is a t-element over $B'$.
3. If $\operatorname{dist}(W, B) = \operatorname{dist}(W, B') < \infty$ and $W$ is a t-element over $B'$, then $W$ is a t-element over $B$.
4. Let $\lambda_2 < \infty$, and let $t_2$ be a t-element over $N_1$. Then $t_2$ is a t-element with the distance $\lambda_2$ over each of the fields $N_1(y)$, $N_1^{1/q}$ for each power $q$ of $p$, $N_1(y)^{1/q}$, and $N_1(\theta')$ for each defect step $N_1(\theta')/N_1$. Conversely, if $t_2$ is a t-element over $N_1(y)$, then $t_2$ is a t-element over $N_1$.

Status: a result of this project. Part 2 is Lemma 9.6.1, part 3. A second reader of the project checked the proof and found no error. No outside expert has read it.

Lean: the equality $\operatorname{dist}(t_2, N_1(y)) = \operatorname{dist}(t_2, N_1) < \infty$ of part 4 is in Lean (Remark 9.26.31). The rest is not in Lean.

*Proof.* (1) Step (i): no element $\alpha \in \tilde\Omega$ that is algebraic over $B$ is a limit of $(c_n)$. Assume that $\alpha$ is one. Let $h \in B[X]$ be the minimal polynomial of $\alpha$, and write $h = \prod_j(X - \alpha_j)$ in $\tilde\Omega[X]$ with $\alpha_1 = \alpha$. By Lemma 9.26.3, part 3, each $\nu(c_n - \alpha_j)$ is constant for large $n$, or $\alpha_j$ is a limit and $\nu(c_n - \alpha_j) = \rho_n$ is strictly increasing. The factor for $\alpha_1$ is of the second kind. So $\nu(h(c_n)) = \sum_j\nu(c_n - \alpha_j)$ is strictly increasing for large $n$. This is against the transcendental type over $B$. Step (ii): so by Lemma 9.26.3, part 3, $\nu(c_n - \alpha)$ is constant for large $n$, for each $\alpha$ that is algebraic over $B$. Step (iii): let $g \in B'[X]$ be nonzero, and write $g = u\prod_i(X - r_i)$ in $\tilde\Omega[X]$. Each $r_i$ is algebraic over $B'$, so over $B$. By step (ii), $\nu(g(c_n)) = \nu(u) + \sum_i\nu(c_n - r_i)$ is constant for large $n$. The sequence is pseudo Cauchy in $B'$ with the same $\rho_n$ and the same limit.

(2) This is Lemma 9.6.1, part 3, with $\Omega' = \tilde\Omega$.

(3) Let $\alpha$ be algebraic over $B$. Then $\alpha$ is algebraic over $B'$, so $\nu(W - \alpha) < \operatorname{dist}(W, B') = \operatorname{dist}(W, B)$ by the algebraic point test over $B'$. The algebraic point test over $B$ holds.

(4) The fields named are algebraic over $N_1$, so part 2 applies. For the converse, Proposition 9.6.7, part 3, gives $\operatorname{dist}(t_2, N_1(y)) = \lambda_2 = \operatorname{dist}(t_2, N_1)$ with no hypothesis on the type, and part 3 applies. $\square$

The converse of part 1 is trivial: a sequence in $B$ of transcendental type over $B'$ is of transcendental type over $B$, because $B[X] \subseteq B'[X]$. Part 1 needs no completion and no supremum, and it does not need the sequence to be without a limit in $B$.

**Proposition 9.26.6 (polynomials in a t-element).** Let $B \subseteq \tilde\Omega$ be a subfield, let $W$ be a t-element over $B$ with $\delta = \operatorname{dist}(W, B)$, and let $P \in B[X]$ be nonconstant. Then $\operatorname{dist}(P(W), B) = \mu_P$, and $P(W)$ is a t-element over $B$.

Status: a result of this project. It contains the second level forms of Lemma 3.53.3, part 2, and of Lemma 4.5.7, part 2. It needs no hypothesis on $J(P)$. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* The element $W$ is transcendental over $B$, so $P^{[i]}(W) \ne 0$ whenever $P^{[i]} \ne 0$. The coefficient of the highest degree $d$ of $P$ is $P^{[d]}$, so $\beta_d(P) < \infty$, and $\mu_P$ is a real number. Write $\beta_i$ for $\beta_i(P)$, and let $J = J(P)$.

Lower bound. Take $c_n \in B$ with $\gamma_n = \nu(W - c_n)$ increasing strictly to $\delta$. By the Taylor formula, $P(c_n) - P(W) = \sum_{i \ge 1}P^{[i]}(W)(c_n - W)^i$, and the term $i$ has the value $\beta_i + i\gamma_n$. For $i \in M(P)$, $\beta_i + i\gamma_n = \mu_P - i(\delta - \gamma_n)$, and this is smallest for $i = J$. For $i \notin M(P)$ with $\beta_i < \infty$, the difference $(\beta_i + i\gamma_n) - (\beta_J + J\gamma_n)$ tends to $\beta_i + i\delta - \mu_P > 0$. So for large $n$ the index $J$ gives the unique least value, and $\nu(P(W) - P(c_n)) = \beta_J + J\gamma_n$. This tends to $\mu_P$, and $P(c_n) \in B$. So $\operatorname{dist}(P(W), B) \ge \mu_P$.

Upper bound and type. Let $\alpha \in \tilde\Omega$ be algebraic over $B$, and assume that $\nu(P(W) - \alpha) \ge \mu_P$. Put $H(Z) = P(W + Z) - \alpha = \sum_{i=0}^dh_iZ^i$, with $h_0 = P(W) - \alpha$ and $h_i = P^{[i]}(W)$ for $i \ge 1$. If $h_0 = 0$, then $W$ is algebraic over $B(\alpha)$, so over $B$, which is false. So $h_0 \ne 0$. Write $H = h_d\prod_{j=1}^d(Z - e_j)$ in $\tilde\Omega[Z]$, with $\nu(e_1) \le \dots \le \nu(e_d)$. Then $\nu(h_0) = \nu(h_d) + \sum_j\nu(e_j)$. Also $h_J = \pm h_d\,s_{d-J}(e_1, \dots, e_d)$, where $s_{d-J}$ is the elementary symmetric function of degree $d - J$. Each term of $s_{d-J}$ is a product of $d - J$ distinct $e_j$, so $\beta_J = \nu(h_J) \ge \nu(h_d) + \sum_{j \le d-J}\nu(e_j)$. Assume that $\nu(e_j) < \delta$ for each $j$. Then
$$\nu(h_0) = \nu(h_d) + \sum_{j \le d-J}\nu(e_j) + \sum_{j > d-J}\nu(e_j) < \beta_J + J\delta = \mu_P,$$
because $J \ge 1$ and each of the last $J$ terms is less than $\delta$. This is against the assumption. So some root $e$ has $\nu(e) \ge \delta$. Then $r = W + e$ is a root of $P(X) - \alpha$, so $r$ is algebraic over $B$, and $\nu(W - r) = \nu(e) \ge \delta$. This is against the algebraic point test for $W$. So $\nu(P(W) - \alpha) < \mu_P$ for each algebraic $\alpha$. For $\alpha \in B$ this gives $\operatorname{dist}(P(W), B) \le \mu_P$. So the distance is $\mu_P$, and the algebraic point test holds for $P(W)$. $\square$

In particular, if $M(P) = \{1\}$, then $P(W)$ is a t-element with the distance $\beta_1(P) + \delta$. This is the type part of the swap, Lemma 4.5.10.

**Lemma 9.26.7 (perturbation and scaling).** Let $B \subseteq \tilde\Omega$ be a subfield, and let $W$ be a t-element over $B$ with $\delta = \operatorname{dist}(W, B)$.

1. If $W'' \in \tilde\Omega$ and $\nu(W'' - W) > \delta$, then $W''$ is a t-element over $B$ with $\operatorname{dist}(W'', B) = \delta$.
2. If $b \in B^\times$ and $c \in B$, then $bW + c$ is a t-element over $B$ with the distance $\nu(b) + \delta$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) Let $\alpha$ be algebraic over $B$. Then $\nu(W - \alpha) < \delta < \nu(W'' - W)$, so $\nu(W'' - \alpha) = \nu(W - \alpha)$. For $\alpha \in B$ this gives $\operatorname{dist}(W'', B) = \delta$, and then the algebraic point test passes from $W$ to $W''$. (2) The map $u \mapsto bu + c$ is a bijection of $B$ onto $B$ and of the set of the elements algebraic over $B$ onto itself, and $\nu((bW + c) - (b\alpha + c)) = \nu(b) + \nu(W - \alpha)$. $\square$

The next proposition decides the type of an Artin-Schreier generator. It is used twice below: for the element $T$ of Definition 9.6.16, and for the new generator after a step of index one.

**Proposition 9.26.8 (the type of an Artin-Schreier generator).** Let $B \subseteq \tilde\Omega$ be a subfield, and let $\theta_0 \in \tilde\Omega$ with $\wp(\theta_0) = w$. Put $\delta = \operatorname{dist}(\theta_0, B)$.

0. Let $B_2$ be a henselian field with $B \subseteq B_2 \subseteq \tilde\Omega$ and the residue field $k$, and assume that $w \in B_2$ and $\theta_0 \notin B_2$. Then $\nu(\theta_0 - c) \le 0$ for each $c \in B_2$. In particular $\delta \le 0$.

In parts 1 to 3, assume that $w$ is a t-element over $B$ with $\mu = \operatorname{dist}(w, B)$, and that $\delta \le 0$.

1. $p\delta \le \mu$.
2. The following are equivalent: (a) $\theta_0$ is a t-element over $B$; (b) $p\delta = \mu$; (c) there is no $b \in B$ with $\nu(w - b) > p\delta$.
3. Let $b \in B$ with $\nu(w - b) > p\delta$, and let $\beta \in \tilde\Omega$ with $\wp(\beta) = b$. Then $\nu(\theta_0 - \beta) \ge \delta$, so $\theta_0$ is not a t-element over $B$. If moreover $\nu(\theta_0 - B)$ has no largest element, then $\beta \notin B$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (0) Let $c \in B_2$ with $\nu(\theta_0 - c) > 0$. Put $u = w - \wp(c) = \wp(\theta_0 - c)$. Then $u \in B_2$, and $\nu(u) = \nu(\theta_0 - c) > 0$, because $(\theta_0 - c)^p$ has the larger value. The polynomial $X^p - X - u$ has the reduction $X^p - X$, which has $p$ simple roots in $k$. By Hensel's lemma in $B_2$ it has a root $e \in B_2$ with the residue $0$, so $\nu(e) > 0$. Its roots are the $e + i$ with $i \in \mathbb{F}_p$, and $\nu(e + i) = 0$ for $i \ne 0$. The element $\theta_0 - c$ is a root with a positive value, so $\theta_0 - c = e$, and $\theta_0 \in B_2$. This is false.

The element $w$ is a t-element, so it is transcendental, and $\theta_0 \ne 0$. So $\delta \ge \nu(\theta_0) > -\infty$, and $\delta$ is a real number.

(1) Let $c \in B$. Then $\nu(\theta_0 - c) \le \delta \le 0$. If $\nu(\theta_0 - c) < 0$, then $\nu(w - \wp(c)) = \nu(\wp(\theta_0 - c)) = p\,\nu(\theta_0 - c)$. If $\nu(\theta_0 - c) = 0$, then $\delta = 0$ and $\nu(w - \wp(c)) \ge 0 = p\delta$. The elements $\wp(c)$ lie in $B$. In both cases the supremum of the values $\nu(w - \wp(c))$ is at least $p\delta$. So $\mu \ge p\delta$.

(2) (b) implies (a). Let $\alpha$ be algebraic over $B$ with $\nu(\theta_0 - \alpha) \ge \delta$. If $\nu(\theta_0 - \alpha) < 0$, then $\nu(w - \wp(\alpha)) = p\,\nu(\theta_0 - \alpha) \ge p\delta = \mu$. If $\nu(\theta_0 - \alpha) \ge 0$, then $\nu(w - \wp(\alpha)) \ge 0 \ge p\delta = \mu$. In both cases $\wp(\alpha)$ is algebraic over $B$, and this is against the algebraic point test for $w$. So $\nu(\theta_0 - \alpha) < \delta$ for each algebraic $\alpha$, and $\theta_0$ is a t-element.

(a) implies (c): this is part 3. (c) implies (b): if $p\delta < \mu$, the definition of $\mu$ gives $b \in B$ with $\nu(w - b) > p\delta$. So (c) gives $p\delta \ge \mu$, and part 1 gives equality.

(3) We have $\wp(\theta_0 - \beta) = w - b$. If $\nu(\theta_0 - \beta) < 0$, then $p\,\nu(\theta_0 - \beta) = \nu(w - b) > p\delta$, so $\nu(\theta_0 - \beta) > \delta$. Otherwise $\nu(\theta_0 - \beta) \ge 0 \ge \delta$. In both cases $\nu(\theta_0 - \beta) \ge \delta$, and $\beta$ is algebraic over $B$. So the algebraic point test fails. If $\nu(\theta_0 - B)$ has no largest element, each of its elements is less than $\delta$, so $\beta \notin B$. $\square$

The last proposition of this part says what happens over a base that has no defect. We use Kaplansky's condition in the form of sequences.

**Proposition 9.26.9 (algebraically maximal bases).** Let $B \subseteq \tilde\Omega$ be a subfield with the property

(AM$^*$) every pseudo Cauchy sequence in $B$ with no limit in $B$ is of transcendental type.

Let $u \in \tilde\Omega$ be such that $\nu(u - B)$ has no largest element and $\operatorname{dist}(u, B) < \infty$. Then $u$ is a t-element over $B$. If $B$ is henselian and satisfies (AM$^*$), then $B$ has no defect step, and each $u \notin B$ in an immediate extension of $B$ inside $\tilde\Omega$ with $\operatorname{dist}(u, B) < \infty$ is a t-element over $B$.

Status: a result of this project. By a theorem of Kaplansky [Kap42], (AM$^*$) is equivalent to the algebraic maximality of $B$. We give no theorem number, and we do not use this equivalence. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Put $\delta = \operatorname{dist}(u, B)$, and take $c_n \in B$ with $\rho_n = \nu(u - c_n)$ increasing strictly to $\delta$. By Lemma 9.26.3, part 1 (whose proof of the pseudo Cauchy property does not use the type), $(c_n)$ is pseudo Cauchy with the limit $u$. Assume that $c \in B$ is a limit. Then $\nu(u - c) \ge \min(\rho_n, \nu(c - c_n)) = \rho_n$ for each $n$, so $\nu(u - c) \ge \delta$, against the absence of a largest element. So $(c_n)$ has no limit in $B$, and by (AM$^*$) it is of transcendental type. By Lemma 9.26.3, part 2, $u$ is a t-element over $B$.

Let $B$ be henselian, and let $B(\theta')/B$ be a defect step. By Lemma 4.5.2, $\nu(\theta' - B)$ has no largest element. The distance is finite: otherwise $\theta'$ lies in the completion of $B$, and a henselian field of rank one is separably closed in its completion, so $\theta' \in B$. (Remark 9.6.8, item (B2), uses the same fact.) By the first part, $\theta'$ is a t-element over $B$. But $\theta'$ is algebraic over $B$, and the test with $\alpha = \theta'$ fails. So there is no defect step. The last claim is the first part together with Lemma 4.5.2. $\square$

Remark 9.6.8 shows that (AM$^*$) fails for $N_1$ when $t_1$ is the element of Proposition 4.4.5. (AM$^*$) can hold for $N_1$ with $\lambda_1 < \infty$. This is the negation of part 2 (NAM) of Question 9.7.4 at $V = t_1$. By Fact (K4) of Section 9.37, an algebraically maximal field satisfies (AM$^*$). So (AM$^*$) holds for the field $h(K_0(w))$ of Corollary 9.31.7, and for $N_1$ of any data with $t_1 = w$, where $\lambda_1 = \operatorname{dist}(w, K_0) < \infty$. Corollary 9.41.5, part 3, gives another such field. So (NAM) has the answer no (Section 9.81).

### The relative tame descent

The tame descent of Chapter 4 now goes through over any henselian base, once the coordinate upstairs is a t-coordinate. We first check the lemmas of Section 4.5.

**Lemma 9.26.10 (Section 4.5 over a base with the type).** Let $B' \subseteq \tilde\Omega$ be henselian, let $L' \supseteq B'$ be henselian and immediate over $B'$, and let $W$ be a t-coordinate of $L'$ over $B'$ with $\delta = \operatorname{dist}(W, B')$.

1. The statements of Lemmas 4.5.6, 4.5.7 and 4.5.8 hold with $(B, L, W)$ replaced by $(B', L', W)$.
2. The statement of Lemma 4.5.10 holds over $B'$, and the element $P(W)$ there is a t-coordinate of $L'$ over $B'$.
3. The statement of Lemma 4.5.11 holds for two t-coordinates $W$ and $W'$ of $L'$ over $B'$.
4. Let $W' \in L'$ with $\nu(W' - W) > \delta$. Then $W'$ is a t-coordinate of $L'$ over $B'$ with $\operatorname{dist}(W', B') = \delta$. This is Lemma 4.5.18 over $B'$.

No hypothesis $m \ge 2$ is used.

Status: a result of this project. The proof is a check of the proofs of Section 4.5. A second reader of the project read the proofs of Lemmas 4.5.1 to 4.5.11 and 4.5.18 again and found no other use of the base. No outside expert has read it.

This statement is not in Lean.

*Proof.* Lemma 4.5.1 (a field is dense in its henselization, in rank one) and Lemma 4.5.2 (no largest approximation in an immediate extension) hold for all fields in $\tilde\Omega$.

(1) Lemma 4.5.6. Let $h \in B'[X]$ be nonzero, and write $h = u\prod_j(X - r_j)$ in $\tilde\Omega[X]$. Each $r_j$ is algebraic over $B'$, so $e_j = \nu(W - r_j) < \delta$ by the algebraic point test. Since $\nu(W - B')$ has no largest element and the supremum $\delta$, there is $\alpha_0 \in \nu(W - B')$ larger than each $e_j$. For $c \in B'$ with $\nu(W - c) \ge \alpha_0$ we have $\nu(c - r_j) = e_j$, so $\nu(h(c)) = \nu(u) + \sum_je_j = \nu(h(W))$, and this is finite because $W$ is transcendental. This is the statement of Lemma 4.5.6. The first level proof gets the bound $e_j < \delta$ from Lemma 4.5.3, and here it is the algebraic point test. Lemma 4.5.7 uses only Lemmas 4.5.2 and 4.5.6, so it holds. Lemma 4.5.8 uses only Lemma 4.5.1 and the immediacy of $L'/B'$, as the proof of Lemma 9.6.9 notes.

(2) The proof of Lemma 4.5.10 uses Krasner's lemma for the henselian field $M' = B'(P(W))^h$, Lemma 4.5.2 and Lemma 4.5.7, part 2, so it holds over $B'$. It gives $L' = B'(P(W))^h$, and $P(W)$ is transcendental over $B'$. The hypothesis says $M_W(P) = \{1\}$, so Proposition 9.26.6 says that $P(W)$ is a t-element with the distance $\beta_1(P) + \delta$. So $P(W)$ is a t-coordinate.

(3) The proof of Lemma 4.5.11 uses Lemmas 4.5.6, 4.5.7 and 4.5.8 for $W$ and for $W'$. In Step 1 it uses Lemma 4.5.7, part 1, for the pair $(W', g)$. So it needs both $W$ and $W'$ to be t-coordinates, and then part 1 applies to both. It also uses part (i) of the proof of Lemma 4.5.9, which is a computation of distances that holds over every base.

(4) Lemma 9.26.7, part 1, says that $W'$ is a t-element over $B'$ with the distance $\delta$. In particular $W'$ is transcendental over $B'$. This replaces part (i) of the proof of Lemma 4.5.18, which used Lemma 4.5.3 and Lemma 3.54.2, part 2. Part (ii) of that proof (the derivation, the bound from Lemmas 4.5.2 and 4.5.7, and the embedding of a henselization into the completion, fact (a) of Section 3.45) does not use the base beyond these lemmas. Part (iii) is field theory. Parts (iv) and (v) use Lemmas 4.5.2, 4.5.6 and 4.5.8, the immediacy of $L'/B'$, and Hensel's lemma and Krasner's lemma in the henselian field $B'(W')^h$. All of these hold over $B'$. So $L' = B'(W')^h$, and $W'$ is a t-coordinate. $\square$

**Theorem 9.26.11 (the tame descent over a henselian base).** Let $B \subseteq \tilde\Omega$ be a henselian field with $h(K_0) \subseteq B$, the value group $\Gamma$ and the residue field $k$. Let $L \subseteq \tilde\Omega$ be a henselian field with $B \subseteq L$ and $L/B$ immediate. Put $B' = B(y)$ and $L' = L(y)$, and let $T \in L'$ be a t-coordinate of $L'$ over $B'$ with $\lambda' = \operatorname{dist}(T, B')$. Then there is $a \in A$ such that $V = y^{-a}T_a$ lies in $L$, $L = B(V)^h$, $V$ is a t-element over $B$, and
$$\operatorname{dist}(V, B) = \operatorname{dist}(V, B') = \lambda' - \nu(y^a).$$

Status: a result of this project. It is the proof of Proposition 4.6.2 with $h(K_0)$ replaced by $B$ and Section 4.5 replaced by Lemma 9.26.10. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Lemma 4.5.4 applies to $B$ and to $L$. So $B'/B$ and $L'/L$ are Galois with the group $G$ of order $n_0^m$, and $B'$ and $L'$ have the value group $\Gamma'$ and the residue field $k$. In particular $L'/B'$ is immediate. Lemma 4.6.1 holds with $F^h$ replaced by $L$: its proof uses only Lemma 4.5.4 for $L$ and an extension of each $\sigma \in \mathrm{Gal}(L'/L)$ to an automorphism of the algebraic closure $L^{ac}$ of $L$ in $\tilde\Omega$ that keeps $\nu$. Such an extension exists and keeps $\nu$, because $L$ is henselian. We write $\sigma$ also for the extension. It maps $B'$ onto $B'$, because it fixes $B$ and maps each $y_i$ to a root of unity times $y_i$. So it maps the elements algebraic over $B'$ onto themselves.

Step 1 (the conjugates). Let $\sigma \in G$. For $\alpha$ algebraic over $B'$, $\nu(\sigma T - \alpha) = \nu(T - \sigma^{-1}\alpha)$, and $\sigma^{-1}\alpha$ is algebraic over $B'$, and it lies in $B'$ if $\alpha$ does. So $\operatorname{dist}(\sigma T, B') = \lambda'$, and $\sigma T$ passes the algebraic point test. By Lemma 3.52.1, part 3, $B'(\sigma T)^h = \sigma(B'(T)^h) = \sigma(L') = L'$. So $\sigma T$ is a t-coordinate of $L'$ over $B'$ with the distance $\lambda'$. Put $P_1 = X$. For $\sigma \ne 1$ let $\varepsilon_\sigma \ge \lambda'$ be the number of Lemma 9.26.10, part 3, for the pair $(T, \sigma T)$, and by Lemma 9.26.10, part 1 (the form of Lemma 4.5.8), choose $P_\sigma \in B'[X]$ with $\nu(\sigma T - P_\sigma(T)) > \varepsilon_\sigma$. Then $M_T(P_\sigma) = \{1\}$ and $\beta_1(P_\sigma) + \lambda' = \lambda'$. So $\beta_1(P_\sigma) = 0$ and $\beta_i(P_\sigma) + i\lambda' > \lambda'$ for $i \ge 2$. This holds also for $P_1$.

Step 2 (averaging). For $a \in A$ put $P_{(a)} = |G|^{-1}\sum_\sigma\chi_a(\sigma)^{-1}P_\sigma \in B'[X]$. This is word for word Step 2 of Proposition 4.6.2: $|G|$ is a unit in $k$, the roots of unity $\chi_a(\sigma)$ have the value $0$, and $\sum_aP_{(a)} = X$ by Lemma 4.5.4. It gives $a$ with $\beta_1(P_{(a)}) = 0$ and $\beta_i(P_{(a)}) + i\lambda' > \lambda'$ for each $i \ge 2$. By Lemma 9.26.10, part 2, $P_{(a)}(T)$ is a t-coordinate of $L'$ over $B'$ with the distance $\lambda'$.

Step 3 (the component). $T_a - P_{(a)}(T) = |G|^{-1}\sum_\sigma\chi_a(\sigma)^{-1}(\sigma T - P_\sigma(T))$. The term for $\sigma = 1$ is $0$, and the other terms have values greater than $\lambda'$. So $\nu(T_a - P_{(a)}(T)) > \lambda'$. By Lemma 9.26.10, part 4, $T_a$ is a t-coordinate of $L'$ over $B'$ with the distance $\lambda'$. By Lemma 4.6.1 for $L$, $V = y^{-a}T_a$ lies in $L$. Since $y^{-a} \in B'$, $B'(V) = B'(T_a)$, so $L' = B'(V)^h$, and by Lemma 9.26.7, part 2, $V$ is a t-element over $B'$ with the distance $\lambda' - \nu(y^a)$.

Step 4 (the field). Put $B_V = B(V)^h \subseteq L$. It contains $h(K_0)$, and it has the value group $\Gamma$ and the residue field $k$, because $B \subseteq B_V \subseteq L$. Lemma 4.5.4 gives $[B_V(y) : B_V] = n_0^m$. The field $B_V(y)$ is henselian and contains $B'(V)$, so it contains $L'$, and it lies in $L'$. So $B_V(y) = L'$, and $[L' : B_V] = n_0^m = [L' : L]$. With $B_V \subseteq L$ this gives $B_V = L$.

Step 5 (the distance and the type). Let $c \in B'$. By Lemma 4.5.4 for $B$, $c = \sum_ay^ac_a$ with $c_a \in B$. Then $V - c = (V - c_0) - \sum_{a \ne 0}y^ac_a$ with $V - c_0 \in L$ and $c_a \in L$, and Lemma 4.5.5, part 1, for $B_1 = L$ gives $\nu(V - c) \le \nu(V - c_0)$. So $\operatorname{dist}(V, B') \le \operatorname{dist}(V, B) \le \operatorname{dist}(V, B')$. Last, let $\alpha$ be algebraic over $B$. Then $\alpha$ is algebraic over $B'$, so $\nu(V - \alpha) < \operatorname{dist}(V, B') = \operatorname{dist}(V, B)$. By the algebraic point test, $V$ is a t-element over $B$. $\square$

So $V$ is a t-coordinate of $L$ over $B$. With $B = h(K_0)$ the theorem is Proposition 4.6.2, by Example 9.26.4, part 1.

**Lemma 9.26.12 (the form of the generators).** Let $L$ be as in Definition 9.1.5, and let $t'_1, t'_2 \in L$. Then $L = h(k(x, t'_1, t'_2))$ if and only if $L(y) = h(k(y, t'_1, t'_2))$. More generally, if $L(y) = h(k(y, s_1, s_2))$ with $s_i = y^{a_i}t'_i$, $a_i \in A$ and $t'_i \in L$, then $L = h(k(x, t'_1, t'_2))$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $L_0 = h(k(x, t'_1, t'_2))$, inside $L$. It contains $h(K_0)$ by Lemma 3.52.1, part 1, and it has the value group $\Gamma$ and the residue field $k$, because $K_0 \subseteq L_0 \subseteq L$. The field $L_0(y)$ is henselian, and it contains $y$ and the $s_i$, so it contains $h(k(y, s_1, s_2)) = L(y)$. So $L_0(y) = L(y)$. Lemma 4.5.4 for $L_0$ and for $L$ gives $[L_0(y) : L_0] = n_0^m = [L(y) : L]$. With $L_0 \subseteq L$ this gives $L_0 = L$. This proves the general claim, and so the direction from $L(y)$ to $L$. Conversely, let $L = h(k(x, t'_1, t'_2))$. The henselization of $k(x, t'_1, t'_2)$ inside $L(y)$ is a henselian subfield of $L$ by Lemma 3.52.1, part 1, so it is $L$. So $h(k(y, t'_1, t'_2))$ contains $L$ and $y$, so it contains $L(y)$, as in Proposition 9.6.7, part 2. $\square$

So the second level tame descent is the problem of finding generators of $L(y)$ over $k(y)$ of the form $y^a$ times an element of $L$.

**Corollary 9.26.13 (the descent that keeps $t_1$).** Let $L$ be as in Definition 9.1.5. Assume that $L(y) = h(k(y, t_1, T))$ for some $T \in L(y)$ that is a t-element over $N_1(y)$. Then there is $V \in L$, a t-element over $N_1$, with $L = h(k(x, t_1, V)) = N_1(V)^h$.

Status: a result of this project, from Theorem 9.26.11. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* By Proposition 9.6.7, part 2, $N_1(y) = h(k(y, t_1))$. The field $N_1(y)(T)^h$ is henselian and contains $k(y, t_1, T)$, so it contains $L(y)$, and the other inclusion holds by Lemma 3.52.1, part 1. So $L(y) = N_1(y)(T)^h$. The field $L$ is immediate over $N_2$, and $N_2$ is immediate over $N_1$. So $L/N_1$ is immediate, and by Lemma 4.5.4 $L(y)/N_1(y)$ is immediate. So $T$ is a t-coordinate of $L(y)$ over $N_1(y)$. Theorem 9.26.11 with $B = N_1$ gives $V \in L$, a t-element over $N_1$, with $L = N_1(V)^h$. The field $h(k(x, t_1, V))$ inside $L$ is henselian and contains $k(x, t_1)$ and $V$, so it contains $N_1(V)^h = L$. $\square$

For $T = t_2$ the hypothesis is Proposition 9.26.5, part 4.

**Corollary 9.26.14 (a stable first generator).** Let $L$ be as in Definition 9.1.5, and let $L(y) = h(k(y, s_1, s_2))$. Put $B'_1 = h(k(y, s_1))$, inside $L(y)$. Assume:

- (G) $\sigma(B'_1) = B'_1$ for each $\sigma \in \mathrm{Gal}(L(y)/L)$;
- $\operatorname{dist}(s_1, h(k(y))) < \infty$;
- $s_2$ is a t-element over $B'_1$.

Then there are $u, V \in L$ with $L = h(k(x, u, V))$.

Status: a result of this project, from Theorem 9.26.11, used twice. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Put $B = B'_1 \cap L$. The henselization $h(B)$ inside $L(y)$ lies in each henselian subfield of $L(y)$ that contains $B$ (Lemma 3.52.1, part 1), so it lies in $B'_1$ and in $L$. So $h(B) = B$, and $B$ is henselian. It contains $x$, because $x_i = y_i^{n_0}$, so it contains $h(K_0)$. It has the value group $\Gamma$ and the residue field $k$, because $K_0 \subseteq B \subseteq L$. Each $\sigma \in G = \mathrm{Gal}(L(y)/L)$ maps $B'_1$ to itself by (G), and the restriction to $B'_1$ is injective, because $y \in B'_1$ and $\sigma$ is determined by its action on $y$. The fixed field of the image in $B'_1$ is $B'_1 \cap L = B$. By Artin's theorem $[B'_1 : B] = n_0^m$. By Lemma 4.5.4 for $B$, $[B(y) : B] = n_0^m$, and $B(y) \subseteq B'_1$. So $B'_1 = B(y)$.

The field $B(y)(s_2)^h$ is henselian and contains $k(y, s_1, s_2)$, so it is $L(y)$. The extension $L(y)/B(y)$ is immediate: both fields have the value group $\Gamma'$ and the residue field $k$. So $s_2$ is a t-coordinate of $L(y)$ over $B(y)$, and Theorem 9.26.11 gives $V \in L$ with $L = B(V)^h$.

Now $B(y) = h(k(y, s_1)) = K'(s_1)^h$ with $K' = h(k(y))$, a henselian monomial base. The field $L(y)$ is algebraic over $F$, so the $m + 2$ elements $y, s_1, s_2$ are algebraically independent, and $s_1$ is transcendental over $K'$. The extension $B(y)/K'$ is immediate, and $\operatorname{dist}(s_1, K') < \infty$. So $s_1$ is a coordinate of $B(y)$ over $K'$, and a t-coordinate by Example 9.26.4, part 1. Theorem 9.26.11 with the base $h(K_0)$ and the field $B$ gives $u \in B$ with $B = h(K_0)(u)^h = h(k(x, u))$. Then $h(k(x, u, V))$ contains $B$ and $V$, so it contains $L$, and it lies in $L$. $\square$

Condition (G) holds when $s_1 = y^bu$ with $b \in A$ and $u \in L$ (Exercise 7). In particular it holds for $s_1 = t_1$.

The condition on the distance of $s_1$ is not needed: Corollary 9.50.8 gives the same conclusion without it, and Theorem 9.50.10 also weakens (G) to a condition (G$^*$).

### The Galois obstruction

Along the chain of Proposition 9.6.7, a step of the first kind over $N_1(y)$ can give a new first generator that is not stable under $G$. The next lemma says when a step of the chain comes down to $L$.

**Lemma 9.26.15 (a $G$-invariant class descends).** Let $L$ be as in Definition 9.1.5, and put $G = \mathrm{Gal}(L(y)/L)$. Let $L_i$ be a field with $N_2(y) \subseteq L_i \subseteq L(y)$ and $\sigma(L_i) = L_i$ for each $\sigma \in G$. Let $L_{i+1} = L_i(\theta_i) \subseteq L(y)$ be a defect step over $L_i$ with $\wp(\theta_i) = g_i \in L_i$, and assume that the class of $g_i$ in $L_i/\wp(L_i)$ is fixed by $G$. Put $B_i = L_i \cap L$.

1. $B_i$ is henselian, and $L_i = B_i(y)$.
2. There are $\tilde g \in B_i$ with $\tilde g - g_i \in \wp(L_i)$, and $\tilde\theta \in L \cap L_{i+1}$ with $\wp(\tilde\theta) = \tilde g$ and $L_{i+1} = L_i(\tilde\theta)$.
3. $L_{i+1} \cap L = B_i(\tilde\theta)$, this is a defect step over $B_i$, and $L_{i+1} = B_i(\tilde\theta)(y)$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* The fields $L_i$ and $L_{i+1}$ are finite over the henselian field $N_2$, so they are henselian.

(1) The proof of Corollary 9.26.14 applies with $L_i$ in the place of $B'_1$: $B_i$ is henselian, it contains $N_2$, so it has the value group $\Gamma$ and the residue field $k$, the restriction of $G$ to $L_i$ is injective because $y \in L_i$, its fixed field is $B_i$, and the degree count with Lemma 4.5.4 for $B_i$ gives $L_i = B_i(y)$.

(2) The number $|G| = n_0^m$ is prime to $p$. Let $N \in \mathbb{F}_p$ be its inverse in $\mathbb{F}_p$. Put $\tilde g = N\sum_{\sigma \in G}\sigma(g_i)$. Each $\tau \in G$ permutes the terms, so $\tilde g$ is fixed by $G$, and it lies in $L_i$ because $L_i$ is stable. So $\tilde g \in B_i$. Since $N|G| = 1$ in $\mathbb{F}_p$,
$$\tilde g - g_i = N\sum_{\sigma \in G}(\sigma(g_i) - g_i).$$
By hypothesis each $\sigma(g_i) - g_i$ lies in $\wp(L_i)$. The set $\wp(L_i)$ is a group under addition, and it is stable under multiplication by $\mathbb{F}_p$, because $\wp(nc) = n\wp(c)$ for $n \in \mathbb{F}_p$. So $\tilde g - g_i = \wp(c)$ for some $c \in L_i$. Put $\tilde\theta = \theta_i + c \in L_{i+1}$. Then $\wp(\tilde\theta) = g_i + \wp(c) = \tilde g$ and $L_i(\tilde\theta) = L_{i+1}$. For $\sigma \in G$, $\wp(\sigma\tilde\theta) = \sigma(\tilde g) = \tilde g$, so $\sigma\tilde\theta = \tilde\theta + i_\sigma$ with $i_\sigma \in \mathbb{F}_p$. Then $\sigma\tau(\tilde\theta) = \sigma(\tilde\theta + i_\tau) = \tilde\theta + i_\sigma + i_\tau$, so $\sigma \mapsto i_\sigma$ is a homomorphism from $G$ to the additive group $\mathbb{F}_p$. The order of $G$ is prime to $p$, so the homomorphism is trivial (Exercise 3). So $\tilde\theta$ is fixed by $G$, and $\tilde\theta \in L$.

(3) The element $\tilde\theta$ is not in $B_i$, because it is not in $L_i$. So $X^p - X - \tilde g$ has no root in $B_i$, it is irreducible over $B_i$, and $[B_i(\tilde\theta) : B_i] = p$. Also $B_i(\tilde\theta) \subseteq L_{i+1} \cap L$. Each $\sigma \in G$ maps $L_{i+1} = L_i(\tilde\theta)$ onto itself, so the argument of part 1 applies to $L_{i+1}$ and gives $[L_{i+1} : L_{i+1} \cap L] = n_0^m$. Since $[L_{i+1} : B_i] = pn_0^m$, we get $[L_{i+1} \cap L : B_i] = p$, and so $L_{i+1} \cap L = B_i(\tilde\theta)$. This field lies between $B_i$ and $L$, so it has the value group $\Gamma$ and the residue field $k$, and the step is immediate. Last, $B_i(\tilde\theta)(y) = L_i(\tilde\theta) = L_{i+1}$. $\square$

**Remark 9.26.16 (the tame descent statement).** For fixed $n_0$ and $y$, the *tame descent statement* for $L$ is: if $L(y)$ is the henselization of $k(y, s_1, s_2)$ for some $s_1, s_2 \in L(y)$, then there are $t'_1, t'_2 \in L$ with $L = h(k(x, t'_1, t'_2))$. Its conclusion does not mention $s_1$ and $s_2$, and it is T5-HR for $L$. So T5-HR for $L$ implies the tame descent statement for $L$ trivially. Theorem 9.26.11 and Corollaries 9.26.13 and 9.26.14 prove the statement when a henselian base $B$ between $h(K_0)$ and $L$ is given and $L(y)$ has a t-coordinate over $B(y)$. Lemma 9.26.15 says which steps of a chain come down to $L$. HEURISTIC: for arbitrary $s_1$ and $s_2$ we see no such base and no such t-coordinate, so in this generality the statement is out of reach of the method of Proposition 4.6.2.

This statement is not in Lean.

### The dominant index question

From here on, let $\lambda_1, \lambda_2 < \infty$, and let $t_2$ be a t-element over $N_1$, as in Definition 9.6.16. All results of this part are over $N_1$. We do not claim them over the fields $L_i$ of the chain of Proposition 9.6.7, because Proposition 9.6.10 is not written over those fields.

**Definition 9.26.17 (representatives and the two kinds).** Let $\wp(\theta) = g$ be a defect step over $N_2$.

1. $R$ is the set of the $f \in N_1[S]$ with $f(t_2) \in g + \wp(N_2)$. By Lemma 9.6.9, $R$ is not empty.
2. For $f \in R$, $\mu_f = \operatorname{dist}(f(t_2), N_1)$. It is $\infty$ for constant $f$. For nonconstant $f$, $\mu_f = \min_{i \ge 1}(\beta_i(f) + i\lambda_2)$ by Proposition 9.26.6, with $\beta_i(f) = \nu(f^{[i]}(t_2))$ as in Section 9.6, and $M(f)$ and $J(f)$ are taken over the base $N_1$ at $W = t_2$.
3. $\mu^* = \sup_{f \in R}\mu_f \in \mathbb{R} \cup \{\infty\}$.
4. The step is of the *first kind* if $R$ contains a constant. It is of the *second kind* if $R$ contains a nonconstant $f_1$ with $M(f_1) = \{1\}$.

This statement is not in Lean.

The condition $M(f_1) = \{1\}$ is exactly the condition $\beta_1(f_1) + \lambda_2 < \beta_i(f_1) + i\lambda_2$ for each $i \ge 2$ with $f_1^{[i]} \ne 0$ of Proposition 9.6.10, part 2. So by Proposition 9.6.10, T5-HR holds for $N_2(\theta)$ for each step of the first or the second kind, and the first half of Question 9.6.11 asks whether each step is of one of the two kinds.

**Proposition 9.26.18 (the dominant index is a power of $p$).** Let $B \subseteq \tilde\Omega$ be a subfield, and let $W$ be a t-element over $B$ with $\lambda = \operatorname{dist}(W, B)$. Write $\beta_i(h) = \nu(h^{[i]}(W))$, and let $S(h)$ be the set of the $i \ge 1$ with $h^{[i]} \ne 0$.

1. For each nonzero $g \in B[S]$ and each $j \ge 1$, $\nu(g^{[j]}(W)) + j\lambda > \nu(g(W))$.
2. Let $h \in B[S]$ be nonconstant, let $k_0 \in S(h)$, and let $0 < i < k_0$ with $p \nmid \binom{k_0}{i}$. Then $i \in S(h)$ and $\beta_i(h) + i\lambda < \beta_{k_0}(h) + k_0\lambda$. Each element of $M(h)$ is a power of $p$.
3. If $h$ is nonconstant and $\deg h < p$, then $M(h) = \{1\}$.

Consequently, let $\wp(\theta) = g$ be a defect step over $N_2$, and let $R$ contain an element $f$ of degree less than $p$. Then the step is of the first kind or of the second kind, and T5-HR holds for $N_2(\theta)$ by Proposition 9.6.10.

Status: known in substance. Parts 1 and 2 are Lemma 3.53.2, part 3, and Theorem 3.53.5 over a general base, with the algebraic point test in the place of Lemma 3.53.2, part 1. Part 3 and the consequence are a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

Lean: parts 1 and 2 over $B = N_1$ with $W = t_2$ are in Lean (Remark 9.26.31). Part 3 and the forms over other bases are not in Lean.

*Proof.* (1) If $g^{[j]} = 0$ there is nothing to prove. The element $W$ is transcendental over $B$, so $g(W) \ne 0$. Write $g = u\prod_{r=1}^d(S - \alpha_r)$ in $\tilde\Omega[S]$. Then $g(W + Z) = u\prod_r((W - \alpha_r) + Z)$, so $g^{[j]}(W)$ is $u$ times the sum, over the sets $I$ of $d - j$ indices, of $\prod_{r \in I}(W - \alpha_r)$. Each $\alpha_r$ is algebraic over $B$, so $\nu(W - \alpha_r) < \lambda$. The term for $I$ has the value
$$\nu(u) + \sum_{r \in I}\nu(W - \alpha_r) = \nu(g(W)) - \sum_{r \notin I}\nu(W - \alpha_r) > \nu(g(W)) - j\lambda,$$
because $j$ indices are outside $I$. There are finitely many terms, so $\nu(g^{[j]}(W)) > \nu(g(W)) - j\lambda$.

(2) The Hasse derivatives satisfy $(h^{[i]})^{[k_0 - i]} = \binom{k_0}{i}h^{[k_0]}$. The right side is not $0$, so $h^{[i]} \ne 0$ and $i \in S(h)$. Part 1 for $g = h^{[i]}$ and $j = k_0 - i$ gives $\nu(\binom{k_0}{i}h^{[k_0]}(W)) + (k_0 - i)\lambda > \beta_i(h)$. The integer $\binom{k_0}{i}$ is prime to $p$, so it has the value $0$, and $\beta_{k_0}(h) + k_0\lambda > \beta_i(h) + i\lambda$. Now let $k_0 \in M(h)$, and write $k_0 = p^ek'$ with $p \nmid k'$. If $k' > 1$, put $i = p^e$. By the theorem of Lucas, $\binom{p^ek'}{p^e} \equiv k' \not\equiv 0$ modulo $p$. So $\beta_i(h) + i\lambda < \beta_{k_0}(h) + k_0\lambda = \mu_h$, against the minimality. So $k' = 1$.

(3) The derivative $h^{[\deg h]}$ is the coefficient of the highest degree, so $S(h)$ is not empty, and the minimum $\mu_h$ over the finite set $S(h)$ is attained. So $M(h)$ is not empty. Its elements are powers of $p$ and at most $\deg h < p$, so $M(h) = \{1\}$.

For the consequence: if $f$ is constant, the step is of the first kind. Otherwise $M(f) = \{1\}$ by part 3 over $B = N_1$, and the step is of the second kind. $\square$

Definition 9.6.16 assumes $e \ge 1$, that is $\deg f \ge p$. The case $e = 0$ is the consequence above. At the first level this case is treated by Lemma 4.2.27 in the setting of Section 4.3.

The next lemma moves a constant representative from $N_1^{1/q}$ down to $N_1$.

**Lemma 9.26.19 (Frobenius lifting of representatives).** Let $L_2 \subseteq \tilde\Omega$ be a field, let $\wp(\theta) = g$ with $g \in L_2$, and let $q = p^e$. Let $c \in \tilde\Omega$ with $c^q \in L_2$, and put $b = \wp(\theta - c)$. Then $c'' = c^q - \sum_{i < e}g^{p^i}$ lies in $L_2$, $(\theta - c)^q = \theta - c''$, and $g - \wp(c'') = b^q$. In particular, if $L_2 = N_2$ and $b^q \in N_1$, then $b^q$ is a constant representative of the step.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* We show $\theta^{p^i} = \theta + \sum_{j < i}g^{p^j}$ by induction on $i$. For $i = 0$ it is clear. If it holds for $i$, then
$$\theta^{p^{i+1}} = \theta^p + \sum_{j < i}g^{p^{j+1}} = \theta + g + \sum_{1 \le j \le i}g^{p^j} = \theta + \sum_{j < i+1}g^{p^j}.$$
So $(\theta - c)^q = \theta^q - c^q = \theta - c''$, and $c'' \in L_2$ because $c^q$ and $g$ lie in $L_2$. Last, $\wp$ is additive and commutes with the Frobenius map, so $g - \wp(c'') = \wp(\theta - c'') = \wp((\theta - c)^q) = \wp(\theta - c)^q = b^q$. $\square$

**Corollary 9.26.20 (the obstruction (O0) is resolved).** Let $g \in N_2$, let $\theta \in \tilde\Omega$ with $\wp(\theta) = g$, and let $q = p^e$. Let $c, b \in \tilde\Omega$ with $c^q \in N_2$, $b^q \in N_1$ and $\nu(\wp(\theta - c) - b) > 0$. Then there is $c'' \in N_2$ with $g - \wp(c'') = b^q$.

In particular, in Definition 9.6.16, if $\mu' > 0$, then the step is of the first kind, and T5-HR holds for $N_2(\theta)$ by Proposition 9.6.10, part 1. So for each index $r$, either (H1) holds or the step is of the first kind. The index $r$ need not be good.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Put $u = \wp(\theta - c) - b$, so $\nu(u) > 0$. By Lemma 9.26.19 with $L_2 = N_2$, $\wp(\theta - c)^q = g - \wp(c_0)$ with $c_0 = c^q - \sum_{i<e}g^{p^i} \in N_2$. So $u^q = g - \wp(c_0) - b^q \in N_2$, and $\nu(u^q) = q\nu(u) > 0$. Lemma 4.2.19 in $N_2$ gives $e' \in N_2$ with $\wp(e') = u^q$. Let $e_1 \in \tilde\Omega$ be the $q$-th root of $e'$. Then $\wp(e_1)^q = \wp(e') = u^q$, and the Frobenius map is injective, so $\wp(e_1) = u$. Put $c_1 = c + e_1$. Then $c_1^q = c^q + e' \in N_2$ and $\wp(\theta - c_1) = \wp(\theta - c) - u = b$. Lemma 9.26.19 with $c_1$ gives $c'' \in N_2$ with $g - \wp(c'') = b^q$.

For the application, let $\mu' > 0$. By the definition of $\mu'$ there is $b \in N_1^{1/q}$ with $\nu(f^{(r)}(t_2) - b) > 0$, so $b^q \in N_1$. Here $f^{(r)}(t_2) = \wp(T) = \wp(\theta - c_r(t_2))$ by Lemma 4.3.9, as Definition 9.6.16 notes. The polynomial $c_r$ has coefficients in $N_1^{1/q}$, so $c_r(t_2)^q \in N_2$. The first part with $c = c_r(t_2)$ gives a constant representative $b^q \in N_1$. $\square$

This also answers a sentence after Corollary 9.6.17, which says that Proposition 9.6.10, part 1, treats constant representatives only in $N_1$, not in $N_1^{1/q}$. A constant representative $b \in N_1^{1/q}$ of a generator $\theta - c$ with $c^q \in N_2$ always gives the constant representative $b^q \in N_1$ of $\theta$, by Lemma 9.26.19.

**Proposition 9.26.21 (the hypothesis (H2) of Corollary 9.6.17).** In Definition 9.6.16, put $w' = f^{(r)}(t_2) = \wp(T)$ and $\delta_T = \operatorname{dist}(T, N_1^{1/q})$. The index $r$ need not be good.

1. $\delta_T \le 0$.
2. If $f^{(r)}$ is constant, the step is of the first kind. Otherwise $w'$ is a t-element over $N_1^{1/q}$ with $\operatorname{dist}(w', N_1^{1/q}) = \mu'$.
3. Let $f^{(r)}$ be nonconstant. Then (H2) holds if and only if $p\delta_T = \mu'$, if and only if there is no $b \in N_1^{1/q}$ with $\nu(\wp(T) - b) > p\delta_T$. So (H2) is equivalent to the conclusion $\operatorname{dist}(T, N_1^{1/q}) = \mu'/p$ of Corollary 9.6.17. If $\mu' > 0$, then (H2) fails.
4. Put $\theta^* = T^q$. Then $\theta^* = \theta - c^*$ with $c^* = c_r(t_2)^q - \sum_{i<e}g^{p^i} \in N_2$, $\wp(\theta^*) = F(t_2)$, where $F \in N_1[S]$ comes from $f^{(r)}$ by raising each coefficient to the power $q$ and replacing $S$ by $S^q$, $\operatorname{dist}(\theta^*, N_1) = q\delta_T$, and $T$ is a t-element over $N_1^{1/q}$ if and only if $\theta^*$ is a t-element over $N_1$.
5. If $N_1$ satisfies (AM$^*$), then (H2) holds.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The field $N_2^{1/q}$ is algebraic over the henselian field $N_2$, so it is henselian, and its residue field is $k$, because $k$ is perfect. It contains $N_1^{1/q}$ and $\wp(T) = g - \wp(c_r(t_2))$. The element $T$ is not in $N_2^{1/q}$: otherwise $\theta = T + c_r(t_2)$ lies in $N_2^{1/q}$, which is purely inseparable over $N_2$, while $\theta$ is separable of degree $p$ over $N_2$. Proposition 9.26.8, part 0, with $B = N_1^{1/q}$, $B_2 = N_2^{1/q}$ and $\theta_0 = T$ gives $\delta_T \le 0$.

(2) If $f^{(r)} = b$ is constant, then $b \in N_1^{1/q}$ and $\wp(\theta - c_r(t_2)) = b$, and Lemma 9.26.19 with $c = c_r(t_2)$ gives the constant representative $b^q \in N_1$. Otherwise, $t_2$ is a t-element over $N_1^{1/q}$ with the distance $\lambda_2$ by Proposition 9.26.5, part 4, and Proposition 9.26.6 over $N_1^{1/q}$ says that $w'$ is a t-element with the distance $\mu_{f^{(r)}} = \mu'$.

(3) The hypothesis (H2) says that $T$ is a t-element over $N_1^{1/q}$, since the distance is finite by part 1 and by $\delta_T \ge \nu(T) > -\infty$. Proposition 9.26.8, part 2, with $B = N_1^{1/q}$, $\theta_0 = T$, $w = w'$ and $\mu = \mu'$ gives the equivalences. If $\mu' > 0$, then $p\delta_T \le 0 < \mu'$.

(4) Lemma 9.26.19 with $L_2 = N_2$ and $c = c_r(t_2)$ gives $\theta^* = (\theta - c_r(t_2))^q = \theta - c^*$ with $c^* \in N_2$. Also $\wp(\theta^*) = \wp(T)^q = f^{(r)}(t_2)^q = F(t_2)$. The map $\varphi(u) = u^q$ is an automorphism of the perfect field $\tilde\Omega$ with $\nu(\varphi(u)) = q\nu(u)$. It maps $N_1^{1/q}$ onto $N_1$, and it maps the set of the elements algebraic over $N_1$ onto itself. Since $\nu(T - \alpha) = \nu(\theta^* - \alpha^q)/q$ for each $\alpha$, the distances and the algebraic point tests correspond.

(5) The element $\theta^*$ lies in $N_2(\theta)$, which is immediate over $N_1$. It is not in $N_1$, since otherwise $\theta \in N_2$. Its distance $q\delta_T$ to $N_1$ is finite. Proposition 9.26.9 says that $\theta^*$ is a t-element over $N_1$, and part 4 gives (H2). $\square$

So Corollary 9.6.17 says that (H1) and (H2) give the distance formula, and part 3 says that the distance formula gives (H2). Hypothesis (H2) is not an extra hypothesis. It is the content of the second level form of Corollary 4.3.12, and by part 4 it is a statement over $N_1$ about one generator $\theta^* = \theta - c^*$ of the original step.

**Proposition 9.26.22 (the type after a step of index one).** In Proposition 9.6.10, part 2, let $t_2$ be a t-element over $N_1$, and put $\delta' = \operatorname{dist}(\theta', N_1)$. Then $N_2(\theta) = N_1(\theta')^h$, $\delta' \le 0$, and the following are equivalent:

- (a) $\theta'$ is a t-coordinate of $N_2(\theta)$ over $N_1$;
- (b) $p\delta' = \beta_1(f_1) + \lambda_2$;
- (c) there is no $b \in N_1$ with $\nu(f_1(t_2) - b) > p\delta'$.

These conditions hold if $N_1$ satisfies (AM$^*$).

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Proposition 9.6.10, part 2, gives $N_2(\theta) = h(k(x, t_1, \theta'))$, and this is $N_1(\theta')^h$ by Lemma 3.52.1, parts 1 and 2. The field $N_2(\theta)$ is henselian and immediate over $N_1$. The element $\theta'$ is not in $N_2$, and $\wp(\theta') = f_1(t_2) \in N_2$. Proposition 9.26.8, part 0, with $B = N_1$, $B_2 = N_2$ and $\theta_0 = \theta'$ gives $\delta' \le 0$. Since $M(f_1) = \{1\}$, Proposition 9.26.6 says that $w = f_1(t_2)$ is a t-element over $N_1$ with the distance $\beta_1(f_1) + \lambda_2$. Proposition 9.26.8, part 2, gives the equivalence of (b), (c) and the statement that $\theta'$ is a t-element, and with $N_2(\theta) = N_1(\theta')^h$ this is (a). Under (AM$^*$), Proposition 9.26.9 applies to $\theta'$. $\square$

At the first level this is automatic: Lemma 4.5.10 and the algebraic maximality of the monomial base give the type. The chain of Proposition 4.5.12 needs it, because the next step must again see a t-coordinate.

### Peeling, and (P) as (P1) plus (P2)

We keep the setting of Definition 9.26.17. Peeling removes the dominant index of a representative by subtracting one Artin-Schreier term. It does not use the Frobenius reduction of Definition 9.6.16.

**Proposition 9.26.23 (the peeling step).** Let $f \in R$ be nonconstant with $\mu = \mu_f < 0$ and $J = J(f) > 1$, and assume that $\beta_J(f) \in p\Gamma$. Then there is $D \in K_0$ with $\nu(f^{[J]}(t_2) - D^p) > \beta_J(f)$. Put
$$f_{new} = f - D^pS^J + DS^{J/p}.$$
Then $f_{new}(t_2) = f(t_2) - \wp(Dt_2^{J/p})$, so $f_{new} \in R$. Moreover:

1. If $M(f) \ne \{J\}$, then $f_{new}$ is nonconstant, $\mu_{f_{new}} = \mu$, and $M(f_{new}) = M(f) \setminus \{J\}$.
2. If $M(f) = \{J\}$, then $\mu_{f_{new}} > \mu$. Here $f_{new}$ may be constant, and then the step is of the first kind.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Write $\beta_J(f) = p\gamma$ with $\gamma \in \Gamma$, and take a monomial $d \in K_0$ with $\nu(d) = \gamma$. The element $f^{[J]}(t_2)/d^p$ of $N_2$ has the value $0$, and its residue is $c_0^p$ for some $c_0 \in k^\times$, because $k$ is algebraically closed. Put $D = c_0d$. Then $\nu(f^{[J]}(t_2) - D^p) > \beta_J(f)$. Since $\wp(Dt_2^{J/p}) = D^pt_2^J - Dt_2^{J/p}$ and $Dt_2^{J/p} \in N_2$, the identity for $f_{new}(t_2)$ holds, and $f_{new} \in R$.

By Proposition 9.26.18, part 2, $J = p^s$ with $s \ge 1$. For $0 < i < J$ the binomial coefficient $\binom{J}{i}$ is divisible by $p$. So $(S^J)^{[i]}$ is $0$ for $0 < i < J$ and for $i > J$, and $(S^J)^{[J]} = 1$. The same holds for $S^{J/p}$ with $J/p$. So for $i \ge 1$: $f_{new}^{[i]} = f^{[i]}$ if $i \notin \{J, J/p\}$, $f_{new}^{[J]} = f^{[J]} - D^p$, and $f_{new}^{[J/p]} = f^{[J/p]} + D$.

We compare the numbers $\beta_i + i\lambda_2$ for $f$ and for $f_{new}$. At the index $J$ the new number is greater than $\beta_J(f) + J\lambda_2 = \mu$. At the index $J/p$ the added term $D$ gives
$$\nu(D) + \frac Jp\lambda_2 = \frac{\beta_J(f) + J\lambda_2}{p} = \frac\mu p > \mu,$$
because $\mu < 0$. If $J/p \in M(f)$, then $\nu(f^{[J/p]}(t_2)) + (J/p)\lambda_2 = \mu < \nu(D) + (J/p)\lambda_2$, so the value at $J/p$ does not change, and $J/p$ stays in $M$. If $J/p \notin M(f)$, both terms give numbers greater than $\mu$, so the new number at $J/p$ is greater than $\mu$. The other indices do not change.

(1) Let $M(f) \ne \{J\}$. The indices of $M(f) \setminus \{J\}$ keep the number $\mu$, and all other indices have numbers greater than $\mu$. So $f_{new}$ is nonconstant, and by Proposition 9.26.6, $\mu_{f_{new}} = \mu$ and $M(f_{new}) = M(f) \setminus \{J\}$.

(2) Let $M(f) = \{J\}$. Then each index has a new number greater than $\mu$. If $f_{new}$ is nonconstant, $\mu_{f_{new}}$ is the least of finitely many of these numbers, so it is greater than $\mu$. If $f_{new}$ is constant, $\mu_{f_{new}} = \infty$. $\square$

**Example 9.26.24 (two peelings).**

1. Assume that $\wp(\theta) = t_2^p$ is a defect step over $N_2$, and let $\lambda_2 < 0$. Then $f = S^p \in R$, with $\beta_p = 0 \in p\Gamma$, $\beta_i = \infty$ for $i \ne p$, $\mu_f = p\lambda_2 < 0$ and $M(f) = \{p\}$. Here $f^{[p]} = 1$, so $D = 1$, and $f_{new} = S^p - S^p + S = S$. So $f_{new}(t_2) = t_2 = t_2^p - \wp(t_2)$, $M(S) = \{1\}$, and $\mu_S = \lambda_2 > p\lambda_2$, as part 2 says. The step is of the second kind, and Proposition 9.6.10, part 2, gives $N_2(\theta) = h(k(x, t_1, \theta - t_2))$. This is Exercise 5 of Section 9.6.
2. Let $\lambda_2 < 0$ with $(p - 1)\lambda_2 \in \Gamma$, take $a \in K_0$ with $\nu(a) = (p - 1)\lambda_2$, and assume that $\wp(\theta) = at_2 + t_2^p$ is a defect step over $N_2$. Then $f = aS + S^p \in R$, with $f^{[1]} = a$ and $f^{[p]} = 1$. The numbers are $\nu(a) + \lambda_2 = p\lambda_2$ at $1$ and $p\lambda_2$ at $p$. So $M(f) = \{1, p\}$, $J = p$ and $\mu_f = p\lambda_2 < 0$. Peeling with $D = 1$ gives $f_{new} = (a + 1)S$. Since $\nu(a) < 0$, $\nu(a + 1) = \nu(a)$, so $\mu_{f_{new}} = \mu_f$ and $M(f_{new}) = \{1\}$, as part 1 says.

This statement is not in Lean.

**Theorem 9.26.25 (Question 9.6.11 under a tie hypothesis).** Let $\wp(\theta) = g$ be a defect step over $N_2$, with $R$ and $\mu^*$ as in Definition 9.26.17.

1. If $\mu^* > 0$, then the step is of the first kind.
2. Assume that $\mu^* < 0$, that $\mu^* = \mu_f$ for some $f \in R$, and the hypothesis (P): for each $f \in R$ with $\mu_f = \mu^*$ and $J(f) > 1$, $\beta_{J(f)}(f) \in p\Gamma$. Then the step is of the second kind.

In both cases T5-HR holds for $N_2(\theta)$ by Proposition 9.6.10.

Status: conditional. The proof is a result of this project, and a second reader of the project checked it and found no error. The hypotheses of part 2 are not proved, and (P) is false in general: Theorems 9.28.19 and 9.28.23 give defect steps where $\mu^* < 0$ is attained and (P1) or (P2) fails. Part 2 stays true as an implication. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Take $f \in R$ with $\mu_f > 0$. If $f$ is constant, we are done. Otherwise there is $b \in N_1$ with $\nu(f(t_2) - b) > 0$. Lemma 4.2.19 in $N_2$, as in the proof of Lemma 9.6.9, gives $c' \in N_2$ with $\wp(c') = f(t_2) - b$. If $f(t_2) = g - \wp(c)$, then $g - \wp(c + c') = b$, and $b$ is a constant representative.

(2) Take $f \in R$ with $\mu_f = \mu^* < 0$. Then $f$ is nonconstant. While $J(f) > 1$ and $M(f) \ne \{J(f)\}$, (P) gives $\beta_{J(f)}(f) \in p\Gamma$, and Proposition 9.26.23, part 1, replaces $f$ by an element of $R$ with the same $\mu_f = \mu^*$ and the set $M(f) \setminus \{J(f)\}$. The set $M(f)$ is finite, so after finitely many steps $J(f) = 1$ or $M(f) = \{J(f)\}$. If $J(f) = 1$, then $M(f) = \{1\}$, and the step is of the second kind. If $M(f) = \{J\}$ with $J > 1$, then (P) and Proposition 9.26.23, part 2, give an element of $R$ with $\mu > \mu^*$. This is impossible. $\square$

The hypothesis (P) mixes two different statements. The next proposition separates them.

**Proposition 9.26.26 ((P) is (P1) and (P2)).** In Theorem 9.26.25, let $\mu^* < 0$, and consider:

- (P1) no $f \in R$ with $\mu_f = \mu^*$ has $1 \notin M(f)$;
- (P2) each $f \in R$ with $\mu_f = \mu^*$, $1 \in M(f)$ and $J(f) > 1$ has $\beta_{J(f)}(f) \in p\Gamma$.

Then (P) holds if and only if (P1) and (P2) hold.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let (P1) and (P2) hold, and let $f \in R$ with $\mu_f = \mu^*$ and $J(f) > 1$. By (P1), $1 \in M(f)$, and by (P2), $\beta_{J(f)}(f) \in p\Gamma$. So (P) holds.

Conversely let (P) hold. Then (P2) holds, because it is a special case. Assume that (P1) fails, and let $f \in R$ with $\mu_f = \mu^*$ and $1 \notin M(f)$. Then $J(f) > 1$. While $M(f) \ne \{J(f)\}$, (P) and Proposition 9.26.23, part 1, give a new element of $R$ with the same $\mu^*$ and the set $M(f) \setminus \{J(f)\}$, and $1$ stays outside the set. After finitely many steps $M(f) = \{J'\}$ with $J' > 1$. Then (P) gives $\beta_{J'}(f) \in p\Gamma$, and Proposition 9.26.23, part 2, gives an element of $R$ with $\mu > \mu^*$. This is impossible. So (P1) holds. $\square$

**Remark 9.26.27 (what (P1) and (P2) contain).** (P2) is the second level form of Theorem 4.4.2 (ties in a defect step: $1 \in M(f)$ and $J(f) > 1$ give $\beta_J \in p\Gamma$). The proof of Theorem 4.4.2 uses Lemma 4.2.27, a base change to a monomial base that contains $\lambda$, the embedding of Lemma 4.2.28 and Lemma 4.4.1. These are first level tools over a monomial base, and we know no form of them over $N_1$.

At the first level the content of (P1) is known in two forms. A representative with $1 \in M(f)$ comes from the Frobenius reduction (Theorem 4.4.4, Case 1, through Corollary 4.3.11, part 3). And the configuration of Example 4.4.8, $M(f) = \{J\}$ with $\beta_J \notin p\Gamma$, is excluded by Lemma X in the block on the irrational case after the proof of Theorem 4.4.4, without Corollary 4.3.11, part 5. Peeling moves the obstructions (O2) and (O4) of Question 9.6.18 into (P1). It does not remove them.

Section 9.28 writes up the following in full, with proofs. We state it here without proofs. A second reader of the project checked the proofs and found no error. No outside expert has read them. The work is in Setting H of Section 3.60: $t_1, t_2$ lie in the Hahn field $H = k((x^\Gamma))$, and an element of $H$ is *odd* if its support lies in $\Gamma \setminus p\Gamma$. Let $t_2$ be a t-element over $N_1$, and say that $f \in R$ is *odd dominant* if $\mu_f < 0$, $1 \notin M(f)$, and $\beta_i(f) \notin p\Gamma$ for each $i \in M(f)$.

- The exact form of (P1). If some $f \in R$ is odd dominant, then for each sequence $a_r \in N_1$ that approximates $t_2$ and each large $r$, the class $f(a_r) + \wp(N_1)$ contains no odd element of $N_1$. So this class is a defect class of $N_1$ (alternative D) or a ramified class of $N_1$ with no odd element (alternative R). The proof uses the algebraic point test, and it does not use $t_2 \in H$. The same proof at the first level shows that no representative of a first level defect step is odd dominant. This generalizes Lemma X from $M(f) = \{J\}$ to arbitrary dominant sets. With peeling at each index of $M(f)$ whose value lies in $p\Gamma$, it shows that at the first level each maximizer has $1$ in its dominant set. At the second level this fails (Theorem 9.28.23). A representative that is not a maximizer can have $1 \notin M(f)$: if $M(f_1) = \{1\}$ and $D \in K_0$ is a monomial with $\nu(D)$ small enough, then $f_1 + D^pS^p - DS$ is a representative with the dominant set $\{p\}$.
- The case $\lambda_1 = \infty$. Each henselian field $B$ with $K_0 \subseteq B \subseteq \hat K_0$ has the property that each class $a + \wp(B)$ contains an odd element of $B$. If $\lambda_1 = \infty$, then $t_1 \in \hat K_0$ by Lemma 3.54.10, parts 1 and 2, so $N_1 \subseteq \hat K_0$. Then no element of $R$ is odd dominant, and (P1) holds for every defect step over $N_2$, with no further hypothesis. In this cell (P2), the case $\mu^* = 0$ and the attainment of $\mu^*$ stay open.
- The test case of Proposition 4.4.5. For $t_1 = \wp(\sigma)$ as in Proposition 4.4.5 with $\lambda_1 < \infty$, the class of $t_1$ is a defect class of $N_1$, so alternative D occurs. When $t_2$ is a t-element over this $N_1$, it gives, for suitable polynomials $P$, defect steps $\wp(\theta) = t_1 + P(t_2)$ over $N_2$ with a representative whose dominant set is $\{p\}$ and whose value at $p$ lies outside $p\Gamma$. If the coefficients of $P$ lie in $h(k(x, t_2))$, then $N_2(\theta) = h(k(x, \theta, t_2))$, so T5-HR holds for $N_2(\theta)$ after the exchange of $t_1$ for $\theta$. More generally, if the class of $g$ contains $ut_1 + v$ with $u \ne 0$ and $u, v \in h(k(x, t_2))$, then $N_2(\theta) = h(k(x, \theta', t_2))$ for a root $\theta'$ of $\wp(X) = ut_1 + v$.

Section 9.28 shows that these steps answer the first half of Question 9.6.11 in the negative. No parity property is needed (Theorem 9.28.19), and for a countable $k$ a t-element $t_2$ with the needed parameters exists (Lemma 9.28.22). Theorem 9.28.23 gives explicit data, and Corollary 9.28.25 shows that the second half fails at the first field of the chain with the coordinate $t_2$. The steps with the coefficients of $P$ in $h(k(x, t_2))$ are henselian rational, so a proof of T5-HR through the dominant index must allow a change of the generators $t_1, t_2$. Section 9.28 studies this change.

At a maximizer $f$ with $M(f) = \{J\}$ and $J > 1$, Proposition 9.26.23, part 2, already forces $\beta_J \notin p\Gamma$. So for such $f$ the hypothesis (P) says that they do not exist. It is a statement of nonexistence, not a statement about values.

Two more gaps remain outside (P). The first is the case $\mu^* = 0$. There peeling at $M(f) = \{J\}$ gives no contradiction, because $\mu/p = \mu = 0$. This is the place of (O3) in this route. The second is attainment: if $\mu^* < 0$ is not attained, Theorem 9.26.25 has no maximizer to start from. Attainment fails in general (Theorem 9.32.21 (a), Corollary 9.32.22): there is a defect step over $N_2$ of neither kind with $\mu^* = 1 - \sqrt2 < 0$ not attained. The question is whether such a step is still decided by another pair, as it is there (the partner $t_2$).

This statement is not in Lean.

### The condition $\mathrm{HR}^t(L)$ and how it gives T5-HR

The tame descent statement of Remark 9.26.16 asks for a descent from an arbitrary presentation of $L(y)$. Theorem 9.26.11 needs more structure. The next definition puts that structure into the hypothesis.

**Definition 9.26.28 (the henselian rational form after a tame base change, with a t-coordinate).** Let $L$ be as in Definition 9.1.5. The condition $\mathrm{HR}^t(L)$ is: there are $n_0 \ge 1$ prime to $p$, $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$, $t'_1 \in L$ and $T \in L(y)$ such that, with $B = h(k(x, t'_1))$ inside $L$, the element $T$ is a t-coordinate of $L(y)$ over $B(y)$.

This statement is not in Lean.

Three points of the definition matter. First, only $t'_1 \in L$ is asked. Then $h(K_0) \subseteq B \subseteq L$ by Lemma 3.52.1, part 1, so $B$ is henselian with the value group $\Gamma$ and the residue field $k$, and $L(y)/B(y)$ is immediate by Lemma 4.5.4. The field $B$ contains $N_1$ when $t'_1 = t_1$, and not in general. Second, no hypothesis on $\lambda_1$ is made. Third, a t-coordinate is a coordinate in the sense of Section 4.5 together with the algebraic point test (Definition 9.26.2). So $\mathrm{HR}^t(L)$ says that $L(y) = B(y)(T)^h$, that $\operatorname{dist}(T, B(y)) < \infty$, and that $\nu(T - \alpha) < \operatorname{dist}(T, B(y))$ for each $\alpha$ algebraic over $B(y)$.

**Proposition 9.26.29 ($\mathrm{HR}^t(L)$ gives T5-HR for $L$).** Let $L$ be as in Definition 9.1.5, and assume $\mathrm{HR}^t(L)$ with the data $n_0$, $y$, $t'_1$ and $T$. Then there is $a \in A$ such that $V = y^{-a}T_a$ lies in $L$, $V$ is a t-element over $B = h(k(x, t'_1))$, and $L = h(k(x, t'_1, V))$.

Status: a result of this project, from Theorem 9.26.11. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* By the points after Definition 9.26.28, $B$ is henselian, $h(K_0) \subseteq B \subseteq L$, $B$ has the value group $\Gamma$ and the residue field $k$, and $L/B$ is immediate, because $L$ has the value group $\Gamma$ and the residue field $k$ too. Theorem 9.26.11 gives $V = y^{-a}T_a \in L$, a t-element over $B$, with $L = B(V)^h$. The field $h(k(x, t'_1, V))$ inside $L$ is henselian, and it contains $k(x, t'_1)$ and $V$. So it contains $B$ and then $B(V)^h = L$. $\square$

So with $\mathrm{HR}^t(L)$ in the hypothesis, the separate tame descent statement is not needed.

**Proposition 9.26.30 (relations).** Let $L$ be as in Definition 9.1.5.

1. If $\mathrm{HR}^t(L)$ holds with the data $n_0$, $y$, $t'_1$ and $T$, then $L(y) = h(k(y, t'_1, T))$. So $L(y)$ is the henselization of $k(y, s_1, s_2)$ for some $s_1, s_2$.
2. If T5-HR holds for $L$, then the tame descent statement of Remark 9.26.16 holds for $L$.
3. Let $L = h(k(x, t'_1, t'_2))$ with $t'_1, t'_2 \in L$, put $B = h(k(x, t'_1))$, and assume that $\operatorname{dist}(t'_2, B) < \infty$ and that $B(y)$ satisfies (AM$^*$) for some $n_0$ and $y$. Then $\mathrm{HR}^t(L)$ holds with $T = t'_2$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The field $B(y)$ is finite over $B$, so it is henselian, and it contains $k(y, t'_1)$. So it contains $h(k(y, t'_1))$. Conversely $h(k(y, t'_1))$ is henselian and contains $k(x, t'_1)$ and $y$, so it contains $B$ and $B(y)$. So $B(y) = h(k(y, t'_1))$, as in Proposition 9.6.7, part 2. Then $L(y) = B(y)(T)^h = h(k(y, t'_1, T))$ by Lemma 3.52.1, part 2.

(2) The conclusion of the tame descent statement is T5-HR for $L$.

(3) As in Lemma 9.26.12, $L(y) = h(k(y, t'_1, t'_2)) = B(y)(t'_2)^h$. The field $L$ is algebraic over $F$, so $x, t'_1, t'_2$ are algebraically independent, and $t'_2$ is transcendental over $B(y)$. By Step 5 of the proof of Theorem 9.26.11 (Lemma 4.5.5, part 1, for $B_1 = L$), $\operatorname{dist}(t'_2, B(y)) = \operatorname{dist}(t'_2, B) < \infty$. The extension $L(y)/B(y)$ is immediate, and $t'_2 \notin B(y)$, so $\nu(t'_2 - B(y))$ has no largest element by Lemma 4.5.2. Proposition 9.26.9 over $B(y)$ says that $t'_2$ is a t-element over $B(y)$. So $t'_2$ is a t-coordinate of $L(y)$ over $B(y)$. $\square$

So $\mathrm{HR}^t(L)$ is T5-HR for $L$ plus a condition on the type. By part 3 it can fail for an $L$ for which T5-HR holds with generators $t'_1, t'_2$ of finite distance only if (AM$^*$) fails for $B(y)$, for each choice of $n_0$ and $y$. This is the situation of Remark 9.6.8, item (B2). Replacing the tame descent statement by $\mathrm{HR}^t(L)$ is sound, but it moves the problem of the type into the hypothesis. It does not remove it.

**Remark 9.26.31 (the Lean side).** This is the only place in the section that names Lean statements. All names are in the namespace `Singularity` of tamnd/singularity-lean.

1. The tame descent statement of Remark 9.26.16 is `T5TameSecondLevel.TameDescentSecondLevel`, the statement of Proposition 9.26.30, part 1, is `T5TameSecondLevel.HenselianRationalAfterBaseChange`, and T5-HR at the second level is `T5Assembly.HenselianRationalSecondLevel`. The theorem `T5TameSecondLevel.henselianRationalSecondLevel_of_tameDescent` derives the third from the first two. By Remark 9.26.16, `HenselianRationalSecondLevel` implies `TameDescentSecondLevel` trivially, so the hypothesis is not stronger than the conclusion.
2. The distance statement of Proposition 9.26.5, part 4, over $N_1(y)$ is `T5TameSecondLevel.le_valuation_sub_second`, `T5TameSecondLevel.isGLB_second` and `T5TameSecondLevel.hasFiniteDistance_second`. The header of the file `T5TameSecondLevel.lean` names the type over $N_1(y)$ as a gap. Proposition 9.26.5, part 1, closes it in the form of `TranscendentalDistance.IsTranscendentalPseudoLimit`.
3. Parts 1 and 2 of Proposition 9.26.18 over $N_1$ are `T5HRPolynomial.endpointWeight_lt`, `T5HRPolynomial.exists_eq_pow_of_isMin` and `T5HRPolynomial.exists_pow_dominant_index`. Their hypothesis is the type of $t_2$ over $k(x, t_1)$. Over $N_1$ it is the same by Lemma 3.58.5, part 3, as `T5HRPolynomial.exists_isTranscendentalPseudoLimit_henselization` shows.
4. The first level Lean proof of Proposition 4.6.2 (`T1ChainTameDescent.tameDescent_of_tameComponent` and `T1ConjugateSwap.tameComponent_of_prime`) works over a henselian monomial base and takes `T1Perturbation.MonomialBaseMaximal` as the input for its forms of Lemmas 4.5.8, 4.5.10 and 4.5.11. A Lean form of Theorem 9.26.11 replaces `MonomialBaseMaximal` by the type hypothesis, as Lemma 9.26.10 says, and it replaces the base $k(z)^h$ by $h(k(x, t'_1))(y)$. This is a port of the whole first level descent.
5. A t-coordinate in Lean is `T2Assembly.IsCoordinateOver` together with the algebraic point test in the multiplicative form: for each $\alpha$ algebraic over $B(y)$ there is $b \in B(y)$ with $v(T - b) < v(T - \alpha)$. A first Lean step is the statement $\mathrm{HR}^t(L)$ and the implication from $\mathrm{HR}^t(L)$ to `HenselianRationalAfterBaseChange` (Proposition 9.26.30, part 1). It needs the analogue of `T5TameSecondLevel.sup_adjoin_eq_henselization_one` with $t'_1$ in the place of $t_1$.

This statement is not in Lean.

### What is open

The section reduces the second level tame descent to the type of one coordinate, and it reduces the first half of Question 9.6.11 to three statements about the set $R$. These are open:

- (P1) and (P2) of Proposition 9.26.26 in the cell $\lambda_1 = \infty$, where (P1) holds (Theorem 9.28.10). In general both fail (Theorem 9.28.19), and Question 9.6.11 has a negative answer (Corollary 9.28.25).
- The case $\mu^* = 0$, the place of (O3).
- The attainment of $\mu^*$ when $\mu^* < 0$. Attainment fails in general (Theorem 9.32.21 (a), Corollary 9.32.22): there is a defect step over $N_2$ of neither kind with $\mu^* = 1 - \sqrt2 < 0$ not attained. The question is whether such a step is still decided by another pair, as it is there (the partner $t_2$).
- The hypothesis (H2) of Corollary 9.6.17 without (AM$^*$). By Proposition 9.26.21 it is a statement over $N_1$ about the single element $\theta^*$. Without (AM$^*$) it fails in general: it fails in the data of Theorem 9.28.23 (Theorem 9.47.7). What stays open is for which steps it holds.
- Whether (AM$^*$) for $N_1$ passes to $N_1(y)$. (AM$^*$) holds for $N_1$ for some $t_1$ with $\lambda_1 < \infty$, by Corollaries 9.31.7 and 9.41.5, part 3, so (NAM) of Question 9.7.4 has the answer no (Section 9.81).
- The tame descent statement of Remark 9.26.16 in general, and which steps of the chain of Proposition 9.6.7 satisfy the hypotheses of Lemma 9.26.15.
- All forms of these results over the fields $L_i$ of the chain. They need Proposition 9.6.10 over $L_i$, which is not written.

Section 9.28 gives a counterexample to Question 9.6.11 (Theorem 9.28.23 and Corollary 9.28.25). Its steps are henselian rational, and Section 9.28 states a widened question that allows a change of the generators (Definition 9.28.26).

### Exercises

1. Let $p = 2$ and $h = S^2$. Show that $M(h) = \{2\}$ at each t-element $W$. So part 3 of Proposition 9.26.18 fails for $\deg h = p$. *Hint:* $h^{[1]} = 2S = 0$.
2. Show that $\mu/p > \mu$ if and only if $\mu < 0$. Explain why Proposition 9.26.23, part 2, gives no contradiction when $\mu = 0$.
3. Let $G$ be a finite group of order prime to $p$. Show that each homomorphism from $G$ to the additive group $\mathbb{F}_p$ is trivial. *Hint:* the image is a subgroup of $\mathbb{F}_p$ whose order divides $|G|$.
4. Let $\wp(\theta) = g$. Show that $\theta^{p^2} = \theta + g + g^p$, and check Lemma 9.26.19 for $q = p^2$ by a direct computation.
5. Let $B_2$ be henselian with the residue field $k$, and let $u \in B_2$ with $\nu(u) > 0$. Show that $X^p - X - u$ has exactly one root $e$ with $\nu(e) > 0$, and that the other roots $e + i$, $i \in \mathbb{F}_p^\times$, have the value $0$. *Hint:* if $\nu(e) < 0$, then $\nu(e^p - e) = p\nu(e) < 0$.
6. In Example 9.26.24, part 2, compute $M(f)$, $J(f)$ and $\mu_f$ again, and check that $f_{new}(t_2) = f(t_2) - \wp(t_2)$.
7. In Corollary 9.26.14, let $s_1 = y^bu$ with $b \in A$ and $u \in L$. Show that condition (G) holds. *Hint:* $\sigma(s_1) = \chi_b(\sigma)s_1$, so $k(y, \sigma(s_1)) = k(y, s_1)$, and use Lemma 3.52.1, part 3.

### What this section does not prove

- It does not prove T5-HR in any new cell.
- It does not answer Question 9.6.11. It answers the first half for steps with $\mu^* > 0$, for steps with a representative of degree less than $p$, and, under (P), for steps where $\mu^* < 0$ is attained. Section 9.28 answers the question in the negative.
- It does not prove (P1), (P2), the case $\mu^* = 0$ or the attainment of $\mu^*$. The attainment of $\mu^*$ fails in general by Corollary 9.32.22.
- It does not prove (H2) of Corollary 9.6.17 without (AM$^*$), and it does not decide for which $t_1$ (AM$^*$) holds for $N_1$. Corollaries 9.31.7 and 9.41.5, part 3, give some $t_1$ for which it holds. Without (AM$^*$), (H2) fails in the data of Theorem 9.28.23 (Theorem 9.47.7).
- It does not prove the tame descent statement of Remark 9.26.16 in general. It proves it only when a t-coordinate over a base $B(y)$ with $B \subseteq L$ is given.
- It proves nothing over the fields $L_i$ of the chain beyond Lemma 9.26.15, and it does not treat the purely inseparable part $L/L_s$ of Lemma 9.6.6.
- It does not prove M for any new field.

### The next step

Section 9.28 shows that (P1) fails in general when $\lambda_1 < \infty$. It decides the three hypotheses of the candidate of Remark 9.26.27 for the $t_1$ of Proposition 4.4.5, and it answers Question 9.6.11 in the negative. The next task is the form of the question that allows a change of the generators (Definition 9.28.26), and the subfamily of Section 3.60 (Example 9.6.19). After (P), the next targets are the attainment of $\mu^*$ and the case $\mu^* = 0$. At the first level the case $\mu' = 0$ is a separate argument (Theorem 4.4.4, Case 2), and we expect the same here.

On the formal side, the order is: Proposition 9.26.5, part 1, in the form of sequences; Proposition 9.26.18, part 3, and its transfer to $N_1(y)$; Lemma 9.26.19 and the first part of Corollary 9.26.20, which does not need Definition 9.6.16; then the condition $\mathrm{HR}^t(L)$ and Proposition 9.26.30, part 1; and last the port of Theorem 9.26.11 (Remark 9.26.31, item 4).

### Status

- Lemmas 9.26.3, 9.26.7 and 9.26.19 are elementary, and we do not claim that they are new. Part 3 of Lemma 9.26.3 is due to Kaplansky.
- Proposition 9.26.18 is known in substance in parts 1 and 2. Its part 3 and its consequence are results of this project.
- Propositions 9.26.5, 9.26.6, 9.26.8, 9.26.9, 9.26.21, 9.26.22, 9.26.23, 9.26.26, 9.26.29 and 9.26.30, Lemmas 9.26.10, 9.26.12 and 9.26.15, Theorem 9.26.11 and Corollaries 9.26.13, 9.26.14 and 9.26.20 are results of this project. A second reader of the project checked their proofs and found no error. Lemma 9.26.10 is a check of the proofs of Section 4.5.
- Theorem 9.26.25 is conditional. Its part 2 rests on (P), on $\mu^* < 0$ and on the attainment of $\mu^*$. Section 9.28 shows that (P) is false in general.
- Remark 9.26.16 contains one HEURISTIC sentence.
- The equivalence of (AM$^*$) with algebraic maximality is cited from [Kap42] without a theorem number, and it is not used.
- The distance statement of Proposition 9.26.5, part 4, and parts 1 and 2 of Proposition 9.26.18 over $N_1$ are in Lean (Remark 9.26.31). None of the other statements is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on Lemma 9.6.1, which turns the transcendental approximation type into the algebraic point test. With this test, each lemma of Section 4.5 that the tame descent uses holds over any henselian base, once the coordinate is a t-coordinate (Lemma 9.26.10). Theorem 9.26.11 is the trace argument of [KV, Lemma 14.4] in the Kummer case, as in Proposition 4.6.2. The theorem [KV, Theorem 14.5] assumes that the base is algebraically maximal. Theorem 9.26.11 assumes instead that one coordinate has the transcendental type, and Proposition 9.26.9 shows that the first hypothesis gives the second. Pseudo Cauchy sequences, the dichotomy of Lemma 9.26.3, part 3, and the two types are due to Kaplansky [Kap42]. Peeling is a direct form of the reduction of the dominant index in Section 4.4. The condition $\mathrm{HR}^t(L)$ is a repaired form of a hypothesis in the Lean development (Remark 9.26.31). A referee of the project checked the notes and asked for the repairs that are in this text: the form of Proposition 9.26.5 with sequences, the split of (P) in Proposition 9.26.26, the self contained form of Corollary 9.26.20, and the form of Definition 9.26.28.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences, their limits, the dichotomy and the two types, through Lemma 3.54.2; the equivalence of (AM$^*$) with algebraic maximality, cited and not used.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Lemma 14.4 and Theorem 14.5, for comparison with Theorem 9.26.11.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, Krasner's lemma and the separable closedness of a henselian field of rank one in its completion.
