---
title: "Dependent and independent defects in the FIN chain, and the second level grading"
nodes: []
sources: [Kuh10b, Kuh18, Kap42, Ax70, KT18, Du22, Kuh10, EP, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dependent and independent defects in the FIN chain, and the second level grading

Section 9.23 ends with a question about the FIN chain of Section 9.19. Over the perfect field $K^*$ every Artin-Schreier defect extension is independent in the sense of Kuhlmann [Kuh10b], so the classification says nothing there. The open point is one level lower, over the absolute ramification field $U^r$, before the perfect hull is taken: is the Artin-Schreier step at which the gap appears dependent or independent? This section makes the question precise and proves what can be proved about it. It also records two further pieces of work: what can be said about statement (b) of Corollary 9.19.6 through second generators and approximation types, and how the second level grading AFG_2 relates to FIN.

Part A proves the following. In rank one, Kuhlmann's criterion says that an immediate Artin-Schreier extension is independent exactly when its distance is $0$ (Definition 9.25.3). Over a perfect base every such extension is independent (Proposition 9.25.5), a dependent one has an immediate purely inseparable partner (Proposition 9.25.6), and the conjugate gap $\operatorname{dist}(b, L) - \kappa_L(b)$ is the same for all elements $b$ of the step (Proposition 9.25.7). The chain of Proposition 9.17.13 comes down from $K^*$ to a chain of immediate Artin-Schreier steps inside $A(U) \cdot U^r$, and the step at which the distance to $t_1$ first jumps obeys an exact affine law $\operatorname{dist}(t_1^q, L') = q\delta^* + d'$ for large $q = p^l$. Its type is the sign of $d'$ (Theorem 9.25.11). In the field $F_*$ the gap step on side 1 is dependent, and $\varepsilon_l(E^h) = 2^{l+1} + 1$ exactly (Example 9.25.14). A derivation test gives dependence (Lemmas 9.25.15 and 9.25.16), and in the simplest shape $t_2 = \wp(V)$ both types occur, decided by $\operatorname{dist}(V, K_0)$ (Proposition 9.25.17 and Example 9.25.18). On the fields of statement (b) the dichotomy is empty (Proposition 9.25.19).

Part B concerns statement (b). The admissible second generators of Corollary 9.19.4 are described (Lemma 9.25.20). The transcendental branch of that corollary forces $A(E) = N(E)$ (Corollary 9.25.23), and an Artin-Schreier shift turns algebraic type into transcendental type only through a dependent defect (Proposition 9.25.24, with an instance in $F_*$, Example 9.25.25). Question 9.25.26 asks whether the approximation type is an invariant of the henselian field, and Remark 9.25.27 records why Corollary 9.4.12 nearly answers it. Part C gives an embedding criterion for the Hahn field $H$ of Section 9.23 through algebraic approximants (Proposition 9.25.29 and Theorem 9.25.30). Part D shows that "AFG_2 gives FIN" is equivalent to a negative answer to an open question on one immediate transcendental extension (Theorem 9.25.42), and that under AFG_2 a failure of FIN has a rigid shape (Theorem 9.25.39).

The section does not decide the type of the gap step on (O2), it does not prove statement (a) or statement (b) of Corollary 9.19.6, and it does not prove or refute that AFG_2 gives FIN. A chain-free formulation of the type of the gap step is open.

The tools are Kuhlmann's classification of Artin-Schreier defect extensions, Kaplansky's theory of pseudo Cauchy sequences, Hasse derivatives and Taylor expansions, derivations with a Hasse bound, the Galois theory of finite $p$-groups, and $p$-bases. Each statement that uses a result from outside the handbook says so.

### Setting

We keep the Setting of Section 9.18: the data of T5-R, the big field $\mathbb{M}$, the fields $K_0 = k(x)$, $E = K_0(t_1)$ and $U = K_0(t_2)$, the henselizations inside $F^h$, and the numbers $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$ and $\delta^* = \operatorname{dist}(t_1, K^*)$ with $K^* = K^*_U$. We keep from Section 9.19 the fields $N(B) = h(B)$ and $A(B) = B^{ac} \cap F^h$, the field $A_{F'}(B) = B^{ac} \cap F'^h$ for a second field $F'$, the two sides of the data, the finite N with the numbers $\delta^*_N = \operatorname{dist}(t_1, N \cdot K^*)$ and $\operatorname{gap}(N) = \delta^{ac} - \delta^*_N$, and FIN. We write $N_0 = N(U) = U^h$ and $A = A(U)$. Let $U^r$ be the absolute ramification field of $U^h$, as in Section 9.16, so that $K^* = (U^r)^{1/p^\infty}$. We write $U^{sep}$ for the separable closure of $U$ in $\mathbb{M}$.

Distances are suprema, $\operatorname{dist}(y, L) = \sup\nu(y - L)$. For $y$ separable algebraic over a henselian field $L$ with $y \notin L$, $\kappa_L(y)$ is the largest value $\nu(\sigma y - y)$ over the conjugates $\sigma y \ne y$, as in Section 9.11. We write
$$\wp(X) = X^p - X.$$
For $p = 2$ this is the map $\varphi(X) = X^2 + X$ of Sections 9.20 to 9.23. An *Artin-Schreier extension* of degree $p$ of $L$ is $L(\theta)$ with $\wp(\theta) = a \in L$ and $\theta \notin L$. Its *distance* is $d = \operatorname{dist}(\theta, L)$. By Lemma 9.25.2 it does not depend on the generator $\theta$.

For a finite N and $l \ge 0$ we use the numbers of Proposition 9.19.13,
$$D(N, l) = p^{-l}\operatorname{dist}(t_1^{p^l}, N), \qquad \varepsilon_l(N) = p^l\delta^{ac} - \operatorname{dist}(t_1^{p^l}, N),$$
with the same definitions for every datum of T5-R with $\delta^{ac} < \infty$, not only on (O2). On side 1 we use $\varepsilon_l(B) = 2^l\operatorname{dist}(t_2, E^{ac}) - \operatorname{dist}(t_2^{2^l}, B)$ as in Example 9.19.14.

Fact C of Section 9.16 says: if $B(y)/B$ is immediate and $y \notin B$, then $\nu(y - B)$ has no largest element. Pseudo Cauchy sequences (pCs), their limits, and the facts (K0) to (K5) of Kaplansky are as in the Setting of Part A of Section 9.23. Approximation types are as in Definition 3.58.2.

We use these results of other sections by number.

- Definition 3.58.2, Lemmas 3.58.4 and 3.58.5, and Proposition 3.23.20.
- Lemma 9.1.2, the paragraphs of Section 9.1 on cells and good pairs, and Definition 9.1.4.
- Lemma 9.4.2, Theorem 9.4.10 and Corollary 9.4.12.
- Propositions 9.5.5 and 9.5.11.
- Lemma 9.6.1 and Question 9.7.4.
- Definition 9.8.1, Lemma 9.8.14 and Theorem 9.8.15.
- Definition 9.10.15.
- Lemmas 9.11.2, 9.11.8, 9.11.11 and 9.11.12, and Theorem 9.11.10.
- Corollary 9.12.3.
- Corollaries 9.15.18 and 9.16.4, Theorems 9.16.2 and 9.16.8, Lemma 9.16.9, and Propositions 9.16.10, 9.16.17 and 9.16.24.
- Lemmas 9.17.1 and 9.17.3, Theorems 9.17.10 and 9.17.12, Propositions 9.17.13 and 9.17.18, and Remarks 9.17.14 and 9.17.19.
- Lemma 9.18.6, Corollary 9.18.11, Remark 9.18.12 and Question 9.18.21.
- Remark 9.19.1, Propositions 9.19.3, 9.19.5, 9.19.10, 9.19.11 and 9.19.13, Corollaries 9.19.4 and 9.19.6, Example 9.19.14, Lemma 9.19.15 and Remark 9.19.16.
- Theorem 9.23.1, Corollary 9.23.5, Propositions 9.23.8 and 9.23.10, and Question 9.23.11.

### Part A. The question and the exact form of statement (b)

Corollary 9.19.6 reduces M on (O2) to two statements, (a) FIN at both bases for each field of (O2), and (b) no field of (O2) has $A(E) = N(E)$ and $A(U) = N(U)$ at once. Part A concerns (a), through the steps of the FIN chain. Part B concerns (b). We first state (b) in the form in which we use it.

**Remark 9.25.1 (the exact form of statement (b)).** By Remark 9.19.1, a field of cell 4 with $\tau(F) = 2$ lies in (O2) exactly when M fails for it. So statement (b) says: M holds for each datum of T5-R in cell 4 with $\tau(F) = 2$ that has no gap on either side, that is, with $A(E) = N(E)$ and $A(U) = N(U)$. By Corollary 9.19.4, M holds for such a field as soon as there is $V \in F^h$, transcendental over $K_0$, with $t_2 \in h(K_0(V))$, such that $V$ has transcendental type over $E$, or such that $F_V = K_0(t_1, V)$ is generated by a good pair. Lemma 9.25.20 shows that for a field of (b) these elements $V$ are exactly the elements of $U^h$ that are transcendental over $K_0$ and have $h(K_0(V)) = U^h$.

Status: a remark.

### Part A. Kuhlmann's criterion in rank one

**Lemma 9.25.2 (the distance of an Artin-Schreier step).** Let $L$ be a henselian valued field of rank one with residue field $k$, and let $L(\theta)/L$ be an Artin-Schreier extension of degree $p$, with $\wp(\theta) = a \in L$.

1. For each $c \in L$, $\nu(\theta - c) < 0$ and $\nu(a - \wp(c)) = p\,\nu(\theta - c)$.
2. The distance $d = \operatorname{dist}(\theta, L)$ satisfies $d \le 0$ and $d = p^{-1}\sup_{c \in L}\nu(a - \wp(c))$.
3. $d$ depends only on the extension $L(\theta)/L$, not on the Artin-Schreier generator.
4. If $L(\theta)/L$ is immediate, the supremum $d$ is not attained.

Status: standard. We give the proof.

This statement is not in Lean.

*Proof.* (1) Let $c \in L$ and $\theta' = \theta - c$. Then $\wp(\theta') = a' = a - \wp(c) \in L$. If $\nu(\theta') \ge 0$, then $\nu(a') \ge 0$, the reduction of $X^p - X - a'$ is separable and splits into distinct linear factors over the algebraically closed field $k$, and Hensel's lemma puts all its roots in $L$. Then $\theta \in L$, which is false. So $\nu(\theta') < 0$, and $\nu(a') = \nu(\theta'^p - \theta') = p\,\nu(\theta')$.

(2) This follows from part 1.

(3) Let $L(\theta) = L(\theta')$ with $\wp(\theta') \in L$, and let $\sigma$ generate the Galois group, with $\sigma\theta = \theta + 1$. Then $\wp(\sigma\theta' - \theta') = 0$, so $\sigma\theta' - \theta' = j \in \mathbb{F}_p^\times$. The element $\theta' - j\theta$ is fixed by $\sigma$, so $\theta' = j\theta + c$ with $c \in L$. Since $j$ is a unit of the prime field, $\nu(\theta' - c') = \nu(\theta - j^{-1}(c' - c))$ for $c' \in L$, and the distances agree.

(4) This is Fact C. $\square$

**Definition 9.25.3 (dependent and independent Artin-Schreier defects).** Let $L$ be a henselian valued field of rank one with residue field $k$, and let $L(\theta)/L$ be an immediate Artin-Schreier extension of degree $p$, with distance $d = \operatorname{dist}(\theta, L)$. By Lemma 9.25.2, $d \le 0$ and the supremum is not attained. We call the extension *independent* if $d = 0$, and *dependent* if $d < 0$.

Kuhlmann defines dependence in [Kuh10b, Section 4, (4.1) and (4.2)]: the extension $L(\theta)/L$ is dependent if there is an immediate purely inseparable extension $L(\eta)/L$ of degree $p$ with $\eta$ close to $\theta$ in the sense of (4.1), and independent otherwise. The distance does not depend on the generator [Kuh10b, Lemma 4.1], and it is at most $0^-$ [Kuh10b, Corollary 2.30]. By [Kuh10b, Proposition 4.2] the extension is independent if and only if its distance, as a cut, is idempotent. In rank one the only idempotent cut of this kind is $0^-$ [Kuh10b, Lemma 2.14], that is, the supremum $0$ not attained. So Definition 9.25.3 is the rank one form of Kuhlmann's definition, and it agrees with the fact (AS) of Section 9.23. Proposition 9.25.6 proves directly the direction "dependent in our sense gives a partner" that we use.

**Lemma 9.25.4 (Frobenius levels of an Artin-Schreier step).** In the situation of Lemma 9.25.2, let $q = p^l$.

1. $\theta^q - \theta = a + a^p + \cdots + a^{q/p} \in L$.
2. $\operatorname{dist}(\theta, L^{1/q}) = q^{-1}\operatorname{dist}(\theta, L)$.
3. $L^{1/q}(\theta)/L^{1/q}$ is an Artin-Schreier extension of degree $p$ with the same constant $a$. It is the image of $L(\theta)/L$ under $y \mapsto y^{1/q}$. So it is immediate if and only if $L(\theta)/L$ is, and then it has the same type.
4. So $L(\theta)/L$ is independent if and only if $\operatorname{dist}(\theta, L^{1/p}) = \operatorname{dist}(\theta, L)$, and it is dependent if and only if the numbers $\operatorname{dist}(\theta, L^{1/p^l}) = p^{-l}d$ increase strictly with $l$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\theta^p = \theta + a$, and induction on $l$.

(2) For $c \in L^{1/q}$, $\nu(\theta - c) = q^{-1}\nu(\theta^q - c^q)$, and $c^q$ runs over $L$. So $\operatorname{dist}(\theta, L^{1/q}) = q^{-1}\operatorname{dist}(\theta^q, L)$. By part 1, $\theta^q - \theta \in L$, so $\operatorname{dist}(\theta^q, L) = \operatorname{dist}(\theta, L)$.

(3) The element $\theta$ is separable over $L$ and not in $L$, so it is not in $L^{1/q}$. Since $L(\theta)/L$ is separable, $L(\theta)^{1/q} = L(\theta) \cdot L^{1/q} = L^{1/q}(\theta)$. The map $y \mapsto y^{1/q}$ is a field isomorphism $L(\theta) \to L(\theta)^{1/q}$ that multiplies values by $q^{-1}$. It carries $L$ onto $L^{1/q}$ and $\theta$ to $\theta^{1/q}$, which generates the same extension. So immediacy is preserved, and the distance is multiplied by $q^{-1}$, which keeps its sign.

(4) This follows from part 2 and $d \le 0$. $\square$

**Proposition 9.25.5 (every step over a perfect base is independent).** Let $K'$ be a henselian perfect valued field of rank one with residue field $k$. Then every immediate Artin-Schreier extension of $K'$ of degree $p$ is independent. In particular each step of a chain of Galois extensions of degree $p$ over a perfect tame base, for example the chains in the proofs of Propositions 9.17.13 and 9.19.12, is an independent defect extension.

Status: standard. It is the rank one case of the statement after [Kuh10b, Proposition 4.2], with [Kuh10b, Proposition 4.2] for the form by distances. Remark 9.17.14 uses it. We give the proof.

This statement is not in Lean.

*Proof.* Since $K'^{1/p} = K'$, Lemma 9.25.4, part 2, gives $d = d/p$. The distance is finite, because $d \ge \nu(\theta)$. So $d = 0$. The steps over a perfect tame base are immediate by Lemma 9.17.1, part 1, and they are Artin-Schreier extensions by Lemma 9.17.1, part 3. $\square$

So Kuhlmann's classification has content only below the perfect level, over $U^r$ and its finite separable extensions. The chains of Sections 9.17 to 9.19 live over $K^*$. Theorem 9.25.11 brings them down to $U^r$.

### Part A. Distances inside an Artin-Schreier step

**Proposition 9.25.6 (a dependent step has an inseparable partner).** Let $L$ be a henselian field of rank one with residue field $k$, such that each polynomial of degree less than $p$ over $L$ splits into linear factors over $L$. Let $L(\theta)/L$ be an immediate Artin-Schreier extension of degree $p$, with $\wp(\theta) = a$, that is dependent: $d = \operatorname{dist}(\theta, L) < 0$. Then there are $c \in L$ and $\eta \in L^{1/p} \setminus L$ such that:

1. $\nu(\theta - c - \eta) > d$;
2. $\operatorname{dist}(\eta, L) = d$, and the supremum is not attained;
3. $L(\eta)/L$ is an immediate purely inseparable extension of degree $p$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The construction is that of the proof of [Kuh10b, Proposition 4.2], made explicit. The proof in this section has not had an outside reading. Parts 1 and 2 do not use the splitting hypothesis, and Lemma 9.76.7 proves part 3 without it.

This statement is not in Lean.

*Proof.* Since $d < 0$, we have $pd < d$, so there is $c \in L$ with $e = \nu(\theta - c) > pd$. Put $a_c = a - \wp(c) = \wp(\theta - c)$ and $\eta = a_c^{1/p} \in L^{1/p}$. Then $(\theta - c - \eta)^p = (\theta - c)^p - a_c = \theta - c$, so $\nu(\theta - c - \eta) = e/p > d$. This is part 1.

Let $c' \in L$. Then $\theta - c - c' = (\theta - c - \eta) + (\eta - c')$. If $\nu(\eta - c') > d$, then $\nu(\theta - c - c') > d$, which is impossible, since $\operatorname{dist}(\theta, L) = d$ is not attained (Lemma 9.25.2, part 4). If $\nu(\theta - c - c') < e/p$, then $\nu(\eta - c') = \nu(\theta - c - c')$, and these values come arbitrarily close to $d$. So $\operatorname{dist}(\eta, L) = d$, the supremum is not attained, and $\eta \notin L$. This is part 2.

For part 3 choose $c_n \in L$ with $\nu(\eta - c_n)$ strictly increasing to $d$. Then $(c_n)$ is a pCs in $L$ with the limit $\eta$ and with no limit in $L$, by part 2. It is of algebraic type, since $\nu(c_n^p - a_c) = p\,\nu(c_n - \eta)$ increases. Let $g$ be a polynomial over $L$ of least degree such that $\nu(g(c_n))$ is eventually increasing. If $\deg g < p$, then $g = \lambda\prod_i(X - r_i)$ with $r_i \in L$, and each $\nu(c_n - r_i)$ is eventually constant by (K0), because $r_i$ is not a limit. This is false. So $X^p - a_c$ has the least degree, and (K4) gives an immediate extension of $L$ generated by a root of $X^p - a_c$. That root is $\eta$, and the valuation on the purely inseparable extension $L(\eta)$ is unique. So $L(\eta)/L$ is immediate of degree $p$. $\square$

**Proposition 9.25.7 (the conjugate gap does not depend on the element).** Let $L$ be a henselian field of rank one with residue field $k$, such that each polynomial of degree less than $p$ over $L$ splits into linear factors over $L$. Let $L(\theta)/L$ be an immediate Artin-Schreier extension of degree $p$, with distance $d$, and let $b \in L(\theta) \setminus L$.

1. The value $\nu(\sigma b - b)$ is the same for all $\sigma \ne 1$ in $\operatorname{Gal}(L(\theta)/L)$. So it is $\kappa_L(b)$, and $\kappa_L(b) = \nu(f'(\theta))$ when $b = f(\theta)$ with $\deg f < p$.
2. $\operatorname{dist}(b, L) = \kappa_L(b) + d$.
3. The supremum $\operatorname{dist}(b, L)$ is not attained.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof adapts the proof of Lemma 9.17.3. For $d = 0$ it gives that lemma again under weaker hypotheses. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Write $b = f(\theta)$ with $f \in L[X]$ and $1 \le \deg f \le p - 1$, and let $f^{[i]}$ be the Hasse derivatives, so that $f(X) = \sum_if^{[i]}(Y)(X - Y)^i$. Put $\beta_i = \nu(f^{[i]}(\theta))$ for $1 \le i \le p - 1$. These may be infinite, but $\beta_1$ is finite, because $f^{[1]} = f' \ne 0$ has degree less than $\deg f < p$ and $\theta$ has degree $p$.

Claim A. Let $g \in L[X]$ have degree less than $p$. Then $\nu(g(c)) = \nu(g(\theta))$ for each $c \in L$ with $\nu(\theta - c)$ large enough. Indeed $g = \lambda\prod_i(X - r_i)$ with $r_i \in L$, and $\nu(\theta - r_i) < d$ for each $i$ by Lemma 9.25.2, part 4. If $\nu(\theta - c) > \max_i\nu(\theta - r_i)$, then $\nu(c - r_i) = \nu(\theta - r_i)$ for each $i$.

Choose $c_n \in L$ with $\gamma_n = \nu(\theta - c_n)$ strictly increasing to $d$. Then $\gamma_n < 0$. By Claim A applied to the $f^{[i]}$, for large $n$ the coefficients $a_{n,i} = f^{[i]}(c_n)$ have $\nu(a_{n,i}) = \beta_i$. Put $\tau_n = \theta - c_n$. Then $b = f(c_n) + \sum_{i \ge 1}a_{n,i}\tau_n^i$.

Two lines $\beta_i + i\gamma$ and $\beta_{i'} + i'\gamma$ with $i \ne i'$ meet at most once. So for large $n$ the numbers $\phi_i(n) = \beta_i + i\gamma_n$, for $1 \le i \le p - 1$ with $\beta_i$ finite, are pairwise distinct. Let $i_0$ be the index of the least one. It is eventually constant.

The value of $b - f(c_n)$ is $\phi_{i_0}(n)$, and it increases strictly with $n$. So $\operatorname{dist}(b, L) \ge \beta_{i_0} + i_0d$. Let $c \in L$ with $\nu(b - c) \ge \beta_{i_0} + i_0d$. Then $\nu(b - c) > \nu(b - f(c_n))$ for each $n$, so $\nu(f(c_n) - c) = \nu(b - f(c_n))$ increases strictly. But $g = f - c$ has degree less than $p$, so by Claim A, $\nu(g(c_n)) = \nu(g(\theta)) = \nu(b - c)$ for large $n$, a constant. This is false. So $\operatorname{dist}(b, L) = \beta_{i_0} + i_0d$, and it is not attained. This is part 3.

The value of $\sigma b - b$. Let $\sigma\theta = \theta + j$ with $j \in \mathbb{F}_p^\times$. Then $\sigma b - b = \sum_{i \ge 1}a_{n,i}((\tau_n + j)^i - \tau_n^i)$. For $1 \le i \le p - 1$, the term $(\tau_n + j)^i - \tau_n^i$ is $ij\tau_n^{i-1}$ plus terms $\binom{i}{k}j^k\tau_n^{i-k}$ with $k \ge 2$, whose values $(i - k)\gamma_n$ are larger than $(i - 1)\gamma_n$, because $\gamma_n < 0$. Since $1 \le i < p$, the coefficient $ij$ is a unit. So the $i$-th summand has the value $\psi_i(n) = \beta_i + (i - 1)\gamma_n = \phi_i(n) - \gamma_n$. For large $n$ these values are pairwise distinct, with the least one at the same index $i_0$. So $\nu(\sigma b - b) = \beta_{i_0} + (i_0 - 1)\gamma_n$. The left side does not depend on $n$, while $\gamma_n$ increases strictly. So $i_0 = 1$, $\nu(\sigma b - b) = \beta_1$ for each $\sigma \ne 1$, and $\operatorname{dist}(b, L) = \beta_1 + d$. This proves parts 1 and 2. $\square$

**Corollary 9.25.8 (independence against the perfect hull).** In the situation of Proposition 9.25.7, assume that $K' = L^{1/p^\infty}$ is a perfect tame base. This holds, for example, when $L$ is finite over $U^r$ inside $U^{sep}$, and then $K' = L \cdot K^*$ is finite over $K^*$. Then for each $b \in L(\theta) \setminus L$,
$$\operatorname{dist}(b, L) = \operatorname{dist}(b, K') + \operatorname{dist}(\theta, L), \qquad \kappa_L(b) = \kappa_{K'}(b) = \operatorname{dist}(b, K').$$
So $L(\theta)/L$ is independent if and only if $\operatorname{dist}(b, L) = \operatorname{dist}(b, K')$ for one, or equivalently for each, $b \in L(\theta) \setminus L$. It is dependent if and only if $\operatorname{dist}(b, L) < \operatorname{dist}(b, K')$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it after a repair, which we apply: the direction "independent gives equal distances" is [Kuh10b, Proposition 4.4 and (4.8)], and we cite it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The extension $L(\theta)/L$ is separable and $K'/L$ is purely inseparable. So $b \notin K'$, and restriction identifies $\operatorname{Gal}(K'(\theta)/K')$ with $\operatorname{Gal}(L(\theta)/L)$. So $b$ has the same conjugates over $L$ and over $K'$. The extension $K'(\theta) = K'(b)$ of $K'$ is Galois of degree $p$, and Lemma 9.17.3 gives $\nu(\sigma b - b) = \operatorname{dist}(b, K')$ for $\sigma \ne 1$. So $\kappa_L(b) = \kappa_{K'}(b) = \operatorname{dist}(b, K')$, and Proposition 9.25.7, part 2, gives the displayed formula. The last two sentences follow, since $d \le 0$ with $d = 0$ exactly in the independent case.

For $L$ finite over $U^r$ inside $U^{sep}$, we have $L^{1/q} = L \cdot (U^r)^{1/q}$ for each $q = p^l$, because $L/U^r$ is separable. So $K' = L \cdot K^*$, which is finite over $K^*$, and a finite extension of a perfect tame base is a perfect tame base (Lemma 9.17.1, part 2). $\square$

### Part A. The FIN chain over $U^r$ and the sign of $d'$

**Lemma 9.25.9 (the setting over $U^r$).** Let $F$ be data of T5-R, and put $A = A(U)$.

1. $A$ is separable algebraic over $U$. So $A \subseteq U^{sep}$ and $A \cdot U^r \subseteq U^{sep}$.
2. Let $W$ be a henselian field with $K_0^h \subseteq W \subseteq \mathbb{M}$, with value group $\Gamma$ and residue field $k$. Then $W \cdot K_0^r$ is the union of the fields $W_n = W(x_1^{1/n}, \dots, x_m^{1/n})$ over the $n$ prime to $p$, and it has value group $\mathbb{Z}_{(p)}\Gamma$ and residue field $k$. In particular $A \cdot U^r$ is an immediate extension of $U^r$. The same holds after the Frobenius scaling $y \mapsto y^{1/q}$: $(A \cdot U^r)^{1/q}$ is immediate over $(U^r)^{1/q}$.
3. $A \cdot U^r = U^r$ if and only if $A = N_0$, that is, if and only if there is no gap at $U$.
4. Each finite extension $L$ of $U^r$ inside $U^{sep}$ is reached from $U^r$ by a chain of Galois extensions of degree $p$, and each of them is an Artin-Schreier extension.
5. Let $L$ be finite over $U^r$ inside $U^{sep}$, and let $q$ be a power of $p$. Then $L$ and $L^{1/q}$ are henselian, and each polynomial of degree less than $p$ over $L$ or over $L^{1/q}$ splits into linear factors.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $F = U(t_1)$ with $t_1$ transcendental over $U$, so $F/U$ is purely transcendental, hence separable. The henselization $F^h$ is separable algebraic over $F$. So each element of $A$ is separable over $U$.

(2) We have $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$. The field $W_n$ has degree at most $n^m$ over $W$, and its value group contains $n^{-1}\Gamma$, whose index over $\Gamma$ is $n^m$. So the degree is $n^m$, the value group is $n^{-1}\Gamma$, the residue field is $k$, and the monomials $x^{\alpha/n}$ with $0 \le \alpha_i < n$ form a valuation basis. The union $W'$ of the $W_n$ is tame over $W$, with value group $\mathbb{Z}_{(p)}\Gamma$ and residue field $k$. The absolute ramification field $W^r$ is tame over $W'$, and it has the value group $\mathbb{Z}_{(p)}\Gamma$ and the residue field $k$, since $k$ is algebraically closed. So $W^r/W'$ is tame and immediate, hence trivial. For $W = K_0^h$ this gives $K_0^r = \bigcup_nK_0^h(x^{1/n})$, as in Lemma 9.23.2, part 2, and then $W \cdot K_0^r = \bigcup_nW_n$. For $W = F^h$, which is immediate over $K_0$, this gives that $F^h \cdot K_0^r$ has value group $\mathbb{Z}_{(p)}\Gamma$ and residue field $k$. It contains $A \cdot U^r$, and $U^r = U^h \cdot K_0^r$ has the same value group and residue field. So $A \cdot U^r/U^r$ is immediate. Compare Corollary 9.23.4, part 2. The map $y \mapsto y^{1/q}$ is a field isomorphism that multiplies values by $q^{-1}$, so it carries immediate extensions to immediate extensions.

(3) If $A = N_0$, then $A \cdot U^r = U^r$. Conversely let $A \subseteq U^r$, and let $N$ be a finite subextension of $A/N_0$. Then $N/N_0$ is tame, since it lies in $U^r$, and immediate, since it lies in $F^h$. So its degree is $1$, and $A = N_0$. The last clause is Theorem 9.17.12, part 3.

(4) The absolute Galois group of $U^r$ is a pro-$p$ group (Lemma 9.17.1 and the proof of Proposition 9.18.4). So the normal closure of $L/U^r$ has a $p$-group $G$ as its Galois group. In a finite $p$-group each subgroup $H$ has a chain $H = H_n < H_{n-1} < \cdots < H_0 = G$ with $H_{i+1}$ normal of index $p$ in $H_i$: if $H \ne G$, the normalizer of $H$ is strictly larger than $H$, and the nontrivial $p$-group $N_G(H)/H$ has a subgroup of order $p$. The fixed fields give the chain. A Galois extension of degree $p$ in characteristic $p$ is an Artin-Schreier extension.

(5) $L$ is algebraic over the henselian field $U^h$, so it is henselian, and $L^{1/q}$ is purely inseparable over $L$, so it is henselian too. Both have pro-$p$ absolute Galois groups: an open subgroup of a pro-$p$ group, and its image under restriction along a purely inseparable extension. An irreducible polynomial over such a field is either separable, of degree the index of an open subgroup, which is a power of $p$, or inseparable, of degree divisible by $p$. So an irreducible polynomial of degree less than $p$ has degree $1$. $\square$

**Remark 9.25.10 (immediate purely inseparable steps over $U^r$ exist).** The field $U = k(x_1, \dots, x_m, t_2)$ has $[U^{1/p}:U] = p^{m+1}$, and $U^r/U$ is separable algebraic, so $[(U^r)^{1/p}:U^r] = p^{m+1}$. The index of the value groups is $[p^{-1}\mathbb{Z}_{(p)}\Gamma:\mathbb{Z}_{(p)}\Gamma] = p^m$, and the residue degree is $1$. So $(U^r)^{1/p}/U^r$ has defect exactly $p$, and immediate purely inseparable extensions of $U^r$ of degree $p$ exist. So the partner of Proposition 9.25.6 for $L = U^r$ does not contradict anything known.

Status: a remark.

**Theorem 9.25.11 (the gap step over $U^r$).** Let $F$ be data of T5-R with $\delta^{ac} < \infty$ and with a gap at $U$, that is, $\delta^* < \delta^{ac}$. For example, $F$ may lie in (O2) with $A(U) \ne N(U)$.

1. (The chain over $U^r$.) Let $N'$ and $b$ be as in Proposition 9.17.13. Then the chain of the proof of that proposition, cut off at $K^*(a)$ for an element $a$ of $A \cdot K^*$ close to $t_1$, comes down to a chain $U^r = L_0 \subset L_1 \subset \cdots \subset L_n \subseteq A \cdot U^r$ of Galois extensions of degree $p$, with $L_{i+1} = L_i(\theta_{i+1})$ and $\wp(\theta_{i+1}) \in L_i$. There are an index $s < n$ and an element $b \in L_{s+1}^{1/p^\infty} \setminus L_s^{1/p^\infty}$ with $\operatorname{dist}(t_1, L_s^{1/p^\infty}) = \delta^*$ and $\nu(t_1 - b) > \delta^*$. Each step $L_{i+1}/L_i$ is an immediate Artin-Schreier extension, so Definition 9.25.3 applies to it. We call $L_s \subset L_{s+1}$ the *gap step* of the chain, and we write $L' = L_s$, $\theta = \theta_{s+1}$ and $d' = \operatorname{dist}(\theta, L')$.
2. (The Frobenius levels.) Put $D_l = \operatorname{dist}(t_1, L'^{1/p^l}) = p^{-l}\operatorname{dist}(t_1^{p^l}, L')$. There is $l_0$ such that for each $l \ge l_0$
$$D_l = \delta^* + p^{-l}d', \qquad\text{that is,}\qquad \operatorname{dist}(t_1^q, L') = q\delta^* + d' \text{ for } q = p^l.$$
Also, $D_l \le \delta^*$ for each $l$.
3. (The dichotomy.) The gap step is independent if and only if $D_l = \delta^*$ for some $l \ge l_0$, if and only if $\operatorname{dist}(t_1^q, L') = q\delta^*$ for each large $q$. It is dependent if and only if $D_l < \delta^*$ for each $l$, and then $\delta^* - D_l = |d'|p^{-l}$ for $l \ge l_0$.
4. (The first step.) If $s = 0$, that is, if the gap is seen at the first step of the chain, then $L' = U^r$ and $\operatorname{dist}(t_1^q, U) = q\delta^* + d'$ for each $q = p^l$ with $l \ge l_0$. More generally, if $L' = N \cdot U^r$ for a finite N, then $\operatorname{dist}(t_1^q, N) = q\delta^* + d'$, $\operatorname{gap}(N) = \delta^{ac} - \delta^*$, and
$$\varepsilon_l(N) = p^l\operatorname{gap}(N) - d' \qquad\text{for } l \ge l_0.$$

Status: a result of this project. It no longer needs [Ax70]: Step 1 of the proof uses Theorem 9.17.10 and Theorem 9.17.12, part 1, which now have proofs that do not use [Ax70], and no other step uses [Ax70]. It comes from the round 19 research notes, and the referee report on them checked it, after a repair, which we apply: Step 1 cites Theorems 9.17.10 and 9.17.12, part 1, which hold for all data of T5-R, and not the parts of Corollary 9.18.11 that are stated on (O2) under FIN, and the perfect hull is proved in place. The chain is the chain of Proposition 9.17.13 brought down to $U^r$. It is not the chain of Proposition 9.19.11. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $I = A \cdot K^*$.

Step 0 ($I$ is the perfect hull of $A \cdot U^r$). Let $M$ be a separable algebraic extension of a field $L$ of characteristic $p$, and let $q$ be a power of $p$. Then $M = L \cdot M^q$: each finite subextension $L(y)/L$ is separable, so $L(y) = L(y^q)$. Taking $q$-th roots gives $M^{1/q} = L^{1/q} \cdot M$. For $L = U^r$ and $M = A \cdot U^r$, which is separable over $U^r$ by Lemma 9.25.9, part 1, we get $(A \cdot U^r)^{1/q} = A \cdot (U^r)^{1/q}$, and the union over $q$ is $A \cdot K^* = I$. So $I$ is the perfect hull of $A \cdot U^r$, as in Corollary 9.18.11, part 3. By Lemma 9.25.9, part 2, $I$ is immediate over $K^*$.

Step 1 (an element of $I$ close to $t_1$). By Theorem 9.17.10, $I = \operatorname{IC}(K^*(t_1)/K^*)$, and by Theorem 9.17.12, part 1, $\operatorname{dist}(t_1, I) = \delta^{ac}$. Neither uses [Ax70]. Since $\delta^{ac} > \delta^*$, there is $a \in I$ with $\nu(t_1 - a) > \delta^*$. This is also the last sentence of Corollary 9.18.11, since $A^{1/p^l} \subseteq I$.

Step 2 (a chain inside $K^*(a)$). The extension $K^*(a)/K^*$ is finite and separable, since $K^*$ is perfect. The absolute Galois group of $K^*$ is that of $U^r$, a pro-$p$ group, so the normal closure of $K^*(a)/K^*$ has a $p$-group as its Galois group. The argument of Lemma 9.25.9, part 4, gives $K^* = F_0 \subset F_1 \subset \cdots \subset F_n = K^*(a)$ with each $F_{i+1}/F_i$ Galois of degree $p$. All $F_i$ lie in $I$. This is the chain of the proof of Proposition 9.17.13, except that it ends at $K^*(a)$ and not at the normal closure. This keeps it inside $I$. Since $\operatorname{dist}(t_1, F_n) \ge \nu(t_1 - a) > \delta^* = \operatorname{dist}(t_1, F_0)$, there is a least $s$ with $\operatorname{dist}(t_1, F_{s+1}) > \delta^*$, and then $\operatorname{dist}(t_1, F_s) = \delta^*$. Choose $b \in F_{s+1}$ with $\nu(t_1 - b) > \delta^*$. Then $b \notin F_s$, and $F_{s+1} = F_s(b)$.

Step 3 (descent to $U^r$). Restriction identifies the absolute Galois group of $K^*$ with that of $U^r$. The maps $L \mapsto L \cdot K^* = L^{1/p^\infty}$ and $F' \mapsto F' \cap U^{sep}$ are inverse bijections between the separable algebraic extensions of $U^r$ inside $U^{sep}$ and the separable algebraic extensions of $K^*$ inside $U^{sep} \cdot K^*$. They preserve degrees and Galois groups. Put $L_i = F_i \cap U^{sep}$. Then $L_{i+1}/L_i$ is Galois of degree $p$, so $L_{i+1} = L_i(\theta_{i+1})$ is an Artin-Schreier extension. An element of $L_i$ lies in $I$, so by Step 0 it is purely inseparable over $A \cdot U^r$. It is also separable over $U^r$, so it lies in $A \cdot U^r$. So $L_i \subseteq A \cdot U^r$. By Lemma 9.25.9, parts 2 and 5, each $L_{i+1}/L_i$ is immediate, and the $L_i$ satisfy the splitting hypothesis of Propositions 9.25.6 and 9.25.7. This proves part 1, with $L_s^{1/p^\infty} = F_s$. We write $N' = F_s$.

Step 4 ($t_1$ and $b$ are interchangeable over $N'$). The field $N'$ is a perfect tame base, and $N'(b)/N'$ is Galois of degree $p$ and immediate, since it lies in $I$. For $c \in N'$ with $\nu(t_1 - c)$ close to $\delta^*$ we have $\nu(b - c) = \nu(t_1 - c)$, because $\nu(t_1 - c) \le \delta^* < \nu(t_1 - b)$. So $\operatorname{dist}(b, N') \ge \delta^*$. If $\nu(b - c) > \delta^*$ for some $c \in N'$, then $\nu(t_1 - c) > \delta^*$, which contradicts $\operatorname{dist}(t_1, N') = \delta^*$. So $\operatorname{dist}(b, N') = \delta^*$, and by Lemma 9.25.2, part 4, it is not attained. Hence $\nu(b - c) < \delta^* < \nu(t_1 - b)$ and $\nu(t_1 - c) = \nu(b - c)$ for each $c \in N'$. So $\operatorname{dist}(t_1, X) = \operatorname{dist}(b, X)$ for each subfield $X$ of $N'$. Also $\kappa_{N'}(b) = \operatorname{dist}(b, N') = \delta^*$ by Lemma 9.17.3. In particular $D_l \le \operatorname{dist}(t_1, N') = \delta^*$.

Step 5 (the levels). We have $F_{s+1} = \bigcup_lL_{s+1}^{1/p^l}$, and $L_{s+1}^{1/p^l} = L_{s+1} \cdot L'^{1/p^l} = L'^{1/p^l}(\theta)$, by Step 0, since $L_{s+1}/L'$ is separable. Choose $l_0$ with $b \in L'^{1/p^{l_0}}(\theta)$. For $l \ge l_0$ put $L^*_l = L'^{1/p^l}$. Then $b \in L^*_l(\theta) \setminus L^*_l$. The extension $L^*_l(\theta)/L^*_l$ is immediate by Lemma 9.25.9, part 2, after scaling, and it has the type of $L'(\theta)/L'$ by Lemma 9.25.4, part 3. The field $L^*_l$ has the splitting property by Lemma 9.25.9, part 5. Proposition 9.25.7 over $L^*_l$ and Lemma 9.25.4, part 2, give
$$\operatorname{dist}(b, L^*_l) = \kappa_{L^*_l}(b) + \operatorname{dist}(\theta, L^*_l) = \kappa_{L^*_l}(b) + p^{-l}d'.$$
The conjugates of $b$ over $L^*_l$ and over $N'$ are the same, so $\kappa_{L^*_l}(b) = \kappa_{N'}(b) = \delta^*$. By Step 4, $D_l = \operatorname{dist}(b, L^*_l) = \delta^* + p^{-l}d'$. The identity $D_l = p^{-l}\operatorname{dist}(t_1^{p^l}, L')$ is the Frobenius scaling $c \mapsto c^{p^l}$ from $L'^{1/p^l}$ onto $L'$. This proves part 2. Part 3 follows, since $d' \le 0$, with $d' = 0$ exactly in the independent case.

Step 6 (part 4). Let $s = 0$, so $L' = U^r$. Lemma 9.18.6, with $K' = U^h \subseteq U^r \subseteq (U^h)^r$ and with $U^h(t_1^q)/U^h$ immediate since $t_1^q \in F^h$, gives $\operatorname{dist}(t_1^q, U^r) = \operatorname{dist}(t_1^q, U^h)$. This equals $\operatorname{dist}(t_1^q, U)$, since $U$ is dense in $U^h$. If $L' = N \cdot U^r$ for a finite N, the same lemma with $K' = N$, and with $N \cdot U^r \subseteq N^r$, gives $\operatorname{dist}(t_1^q, L') = \operatorname{dist}(t_1^q, N)$. Also $N \cdot K^* = (N \cdot U^r)^{1/p^\infty} = N'$ by Step 0, so $\delta^*_N = \operatorname{dist}(t_1, N') = \delta^*$ and $\operatorname{gap}(N) = \delta^{ac} - \delta^*$. Then $\varepsilon_l(N) = p^l(\delta^{ac} - D(N, l)) = p^l(\delta^{ac} - \delta^* - p^{-l}d') = p^l\operatorname{gap}(N) - d'$. $\square$

When $s = 0$, the gap step is the first step $U^r \subset U^r(\theta_1)$ of the chain. This is the precise form of "the first Artin-Schreier step of the FIN chain over $U^r$" of Section 9.23.

**Remark 9.25.12 (on Theorem 9.25.11).**

1. By part 3, the type of the gap step is a property of the pair $(L', t_1)$: it is the second order term of the Frobenius levels of $t_1$ over $L'$. Different chains may give different fields $L'$, and we have not shown that the type does not depend on the chain. So "the type of the gap step" is not yet a property of $F$ alone, and a chain-free formulation is open. When $s = 0$ for one chain, the statement "$\operatorname{dist}(t_1^q, U) - q\delta^*$ is eventually constant, equal to $0$" in the independent case, or "equal to $d' < 0$" in the dependent case, involves no choice.
2. The last paragraph of Remark 9.18.12 says that the research notes called the gap a dependent defect in the sense of [Kuh10b] as an analogy only, and that the condition of [Kuh10b] had not been checked for the step over $N''$. Theorem 9.25.11 replaces the analogy by a test for the chain of Proposition 9.17.13: below the perfect level the condition can be checked, and it is the sign of the constant term $d'$ in the affine law $q \mapsto \operatorname{dist}(t_1^q, L')$. We do not edit Remark 9.18.12 in this section.
3. Remark 9.18.12, part 2, says that a proof of $\delta^* = \delta^{ac}$ would need a uniform estimate $q^{-1}\operatorname{dist}(t_1^q, U) \ge \delta^{ac} - C/q$. Let $s = 0$, or more generally $L' = N \cdot U^r$ for a finite N. Then Theorem 9.25.11, part 4, gives for large $q$ the exact form $q^{-1}\operatorname{dist}(t_1^q, N) = \delta^{ac} - \operatorname{gap}(N) - |d'|/q$. So a term $C/q$ exists and equals $|d'|/q$, and the obstruction is the constant term $\operatorname{gap}(N)$, which no choice of $C$ absorbs. This agrees with Proposition 9.19.13, $p^{-l}\varepsilon_l \to \operatorname{gap}(N)$, and sharpens it to an exact formula for large $l$.

Status: a remark.

**Corollary 9.25.13 (a first step generated by an element of $A$).** Let $F$ be data of T5-R, and let $y \in A$ with $[N_0(y):N_0] = p$. Then $U^r(y)/U^r$ is an immediate Artin-Schreier extension of degree $p$. Let $d = \operatorname{dist}(\theta, U^r)$ for an Artin-Schreier generator $\theta$ of it, and let $\kappa = \kappa_{U^r}(y)$. Then for each $q = p^l$ with $l \ge 0$,
$$\operatorname{dist}(y^q, U) = q\kappa + d.$$
In particular the step is independent if and only if $\operatorname{dist}(y, U) = \kappa_{U^r}(y)$, and it is dependent if and only if $\operatorname{dist}(y, U) < \kappa_{U^r}(y)$, with the difference $|d|$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it, after a repair, which we apply: the proof says why $U^r(y)/U^r$ has degree $p$. The corollary assumes that $y$ is given. We do not know that such an element exists whenever $A \ne N_0$, since the Galois closure of a finite subextension of $A/N_0$ over $N_0$ can have a tame part. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The extension $U^r/N_0$ is Galois, since $U^r$ is the absolute ramification field of $N_0$. So $U^r$ and $N_0(y)$ are linearly disjoint over $N_0(y) \cap U^r$. This intersection is tame over $N_0$, since it lies in $U^r$, and immediate, since it lies in $F^h$, so it equals $N_0$. Hence $[U^r(y):U^r] = [N_0(y):N_0] = p$. A subgroup of index $p$ in a pro-$p$ group is normal, so $U^r(y)/U^r$ is Galois, hence an Artin-Schreier extension. It is immediate by Lemma 9.25.9, part 2. For $q = p^l$ we have $y \in (U^r)^{1/q}(\theta) \setminus (U^r)^{1/q}$. The conjugates of $y$ are the same over $U^r$ and over $(U^r)^{1/q}$, so Proposition 9.25.7 and Lemma 9.25.4 give $\operatorname{dist}(y, (U^r)^{1/q}) = \kappa + d/q$. Scaling by $q$ gives $\operatorname{dist}(y^q, U^r) = q\kappa + d$, and $\operatorname{dist}(y^q, U^r) = \operatorname{dist}(y^q, U)$ by Lemma 9.18.6 and density, as in Step 6 of the proof of Theorem 9.25.11. $\square$

### Part A. The example $F_*$

**Example 9.25.14 (the gap of $F_*$ on side 1 is a dependent step).** Let $p = 2$ and $F = F_*$, and work on side 1, with the base $E = K_0(t_1)$ and the element $t_2$. Let $E^r$ be the absolute ramification field of $E^h$, and $K^*_E = (E^r)^{1/2^\infty}$. By Proposition 9.17.18, part 1, $\vartheta' \in A(E) \setminus E^h$, with $t_1 = \vartheta'^2 + \vartheta'$, $t_2 = \vartheta' + z$, $\nu(z) = 1 + s_1 > 0$, $\operatorname{dist}(t_2, K^*_E) = 0$ and $\operatorname{dist}(t_2, E^{ac}) = 2$. By the proof of Theorem 9.8.15, $\nu(\vartheta' - c) < -1$ for each $c \in E^h$, and $\operatorname{dist}(\vartheta', E^h) = -1$, not attained.

1. The extension $E^r(\vartheta')/E^r$ is an immediate Artin-Schreier extension of degree $2$ with $d' = \operatorname{dist}(\vartheta', E^r) = \operatorname{dist}(\vartheta', E^h) = -1$. So it is dependent. Over $K^*_E$ the step $K^*_E \subset K^*_E(\vartheta')$ carries the gap: $\operatorname{dist}(t_2, K^*_E) = 0$, and $\nu(t_2 - \vartheta') = \nu(z) > 0$.
2. $\operatorname{dist}(t_2^{2^l}, E^h) = -1$ for each $l \ge 0$. Hence $\varepsilon_l(E^h) = 2^{l+1} + 1$ for each $l \ge 0$. This sharpens the inequality $\varepsilon_l(E^h) \ge 2^{l+1}$ of Example 9.19.14 to an equality. It has the shape of the affine law of Theorem 9.25.11, part 4, with $\delta^* = 0$ and $d' = -1$, valid here from $l = 0$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it, after a repair, which we apply: this is a direct computation on side 1, and not an application of Theorem 9.25.11 at the base $E$, since by Proposition 9.17.18 the data with $t_1$ and $t_2$ exchanged have not been checked for $F_*$. The field $F_*$ lies in cell 3, not in (O2) (Corollary 9.18.2). Its gap comes from a root of condition H2 on side 1 (Remark 9.17.19), and by Theorem 9.11.10, part 4, there is no such root on (O2). So this example says nothing about the type of the gap step on (O2). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The element $\vartheta'$ lies in $A(E) \subseteq F^h$, so $E^h(\vartheta')/E^h$ is immediate, and Lemma 9.18.6 with $K' = E^h$ gives $\operatorname{dist}(\vartheta', E^r) = \operatorname{dist}(\vartheta', E^h) = -1$. The intersection $E^h(\vartheta') \cap E^r$ is tame and immediate over $E^h$, so it is $E^h$, and $\vartheta' \notin E^r$. The extension $E^r(\vartheta')/E^r$ is an Artin-Schreier extension of degree $2$, since $\vartheta'^2 + \vartheta' = t_1$. It is immediate by the argument of Lemma 9.25.9, part 2, with $W = F^h$. The distance is $-1 < 0$, so it is dependent. Proposition 9.25.7 is consistent with this: $\kappa_{E^r}(\vartheta') = \nu(1) = 0$, and $\operatorname{dist}(\vartheta', E^r) = 0 + d'$. The claims on $K^*_E$ are Proposition 9.17.18, part 1, and $\nu(t_2 - \vartheta') = \nu(z)$.

(2) By induction from the Artin-Schreier equation, $\vartheta'^{2^l} = \vartheta' + \sum_{i < l}t_1^{2^i}$, and the sum lies in $E$. So $\operatorname{dist}(\vartheta'^{2^l}, E^h) = \operatorname{dist}(\vartheta', E^h) = -1$. Also $t_2^{2^l} = \vartheta'^{2^l} + z^{2^l}$ with $\nu(z^{2^l}) > 0 > -1$, so $\operatorname{dist}(t_2^{2^l}, E^h) = -1$. With the definition of Example 9.19.14, $\varepsilon_l(E^h) = 2^l \cdot 2 - (-1) = 2^{l+1} + 1$. $\square$

The field $F_*$ is the only field of the handbook with a computed gap, and its gap step is dependent. Proposition 9.23.8, part 3, gives another dependent Artin-Schreier defect, over $L' = h(K_0(c))$, which is not the gap step of a datum. Corollary 9.23.4, part 4, gives an independent one at the perfect level.

### Part A. A derivation test and a model

**Lemma 9.25.15 (a derivation test for dependence).** Let $L$ be a valued field of rank one, let $D$ be a derivation of $L$, and let $\beta$ be a real number with $\nu(Dy) \ge \nu(y) + \beta$ for each $y \in L$. Let $a \in L$ with $\nu(a) < 0$, and let $\theta$ be a root of $X^p - X - a$ in a valued extension, so that $\nu(\theta) = \nu(a)/p$. If
$$\nu(Da) < \nu(a)/p + \beta,$$
then $\nu(\theta - c) \le (\nu(Da) - \beta)/p$ for each $c \in L$. In particular $\operatorname{dist}(\theta, L) \le (\nu(Da) - \beta)/p < \nu(a)/p^2 < 0$. So if $L$ is henselian and $L(\theta)/L$ is an immediate Artin-Schreier extension of degree $p$, it is dependent.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $c \in L$, $e = \nu(\theta - c)$ and $r = a - c^p + c = (\theta - c)^p - (\theta - c) \in L$. Since $D(c^p) = 0$, we have $Da = Dr - Dc$. Note that $\nu(Da) \ge \nu(a) + \beta = p\nu(\theta) + \beta$, so $(\nu(Da) - \beta)/p \ge \nu(\theta)$. If $\nu(c) < \nu(\theta)$, then $e = \nu(c) < \nu(\theta) \le (\nu(Da) - \beta)/p$. Let $\nu(c) \ge \nu(\theta)$. Then $\nu(Dc) \ge \nu(\theta) + \beta > \nu(Da)$, by the hypothesis. Suppose that $e > (\nu(Da) - \beta)/p$. If $e < 0$, then $\nu(r) = pe$ and $\nu(Dr) \ge pe + \beta > \nu(Da)$. If $e \ge 0$, then $\nu(r) \ge 0$ and $\nu(Dr) \ge \beta > \nu(\theta) + \beta > \nu(Da)$. In both cases $\nu(Da) = \nu(Dr - Dc) > \nu(Da)$, which is false. The last inequality of the statement is $(\nu(Da) - \beta)/p < \nu(a)/p^2$, which is the hypothesis divided by $p$. $\square$

**Lemma 9.25.16 (the $t_2$-derivation on $U^r$).** Let $\Lambda_2 = \operatorname{dist}(t_2, K_0^{ac}) < \infty$, and let $D_2 = d/dt_2$ on $U = K_0(t_2)$, zero on $K_0$. Then $D_2$ extends uniquely to a derivation of $U^r$, and $\nu(D_2y) \ge \nu(y) - \Lambda_2$ for each $y \in U^r$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* On $U$ the bound is Lemma 9.4.2 with $B = K_0$, $\eta = t_2$ and $l = 1$. It makes $D_2$ Lipschitz, so $D_2$ extends by continuity to a derivation of the completion of $U$ with the same bound. The field $U^h$ lies in that completion, since the valuation has rank one. The restriction to $U^h$ is a derivation that extends $D_2$, hence the only one, since $U^h/U$ is separable algebraic. By Lemma 9.25.9, part 2, with $W = U^h$, each $y \in U^r$ lies in some $W_n = U^h(x^{1/n})$ with $p \nmid n$. The monomials $x^{\alpha/n}$ with $0 \le \alpha_i < n$ form a valuation basis of $W_n/U^h$, and their values are distinct modulo $\Gamma$. They are separable algebraic over $K_0$, on which $D_2$ vanishes, so the unique extension of $D_2$ kills them. Write $y = \sum_\alpha y_\alpha x^{\alpha/n}$ with $y_\alpha \in U^h$. Then $D_2y = \sum_\alpha D_2(y_\alpha)x^{\alpha/n}$, and
$$\nu(D_2y) \ge \min_\alpha(\nu(y_\alpha) - \Lambda_2 + \nu(x^{\alpha/n})) = \nu(y) - \Lambda_2. \qquad \square$$

So Lemma 9.25.15 applies on $L = U^r$ with $D = D_2$ and $\beta = -\Lambda_2$: an immediate Artin-Schreier extension $U^r(\theta)/U^r$ with constant $a$ and $\nu(a) < 0$ is dependent as soon as $\nu(D_2a) < \nu(a)/p - \Lambda_2$. We do not have the bound on the finite extensions $L'$ of $U^r$ inside $A \cdot U^r$ that occur as bases of later gap steps. There the Hasse bound would need the extension of the bound through an immediate algebraic extension, which is not automatic.

**Proposition 9.25.17 (a model in which both types occur).** Let $V \in \mathbb{M}$ be transcendental over $K_0$, with $K_0(V)/K_0$ immediate, $\delta_V = \operatorname{dist}(V, K_0) \le 0$, and $V$ of transcendental type over $K_0$, hence over $K_0^h$ by Lemma 3.58.5. Put $t_2 = \wp(V) = V^p - V$ and $U = K_0(t_2)$. Then:

1. $U^h(V)/U^h$ and $U^r(V)/U^r$ are immediate Artin-Schreier extensions of degree $p$, and $h(K_0(V)) = U^h(V)$.
2. $\operatorname{dist}(V, U^r) = \operatorname{dist}(V, U) = \delta_V$.
3. So the extension $U^r(V)/U^r$ is dependent if $\delta_V < 0$, and independent if $\delta_V = 0$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. Part 2 for $U$ is also a case of Proposition 3.23.20, with $E = K_0$, $\vartheta = V$ and $\varphi = \wp$. Example 9.25.18 shows that elements $V$ of both kinds exist for $p = 2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Choose a pCs $(c_n)$ in $K_0$ with the limit $V$ and with $\gamma_n = \nu(V - c_n)$ increasing to $\delta_V \le 0$. It is of transcendental type over $K_0^h$ by Lemma 3.58.5, part 3, and $V + 1$ is also a limit, since $\gamma_n < 0$. By [Kap42, Theorem 2] the $K_0$-isomorphism $K_0(V) \to K_0(V + 1)$ is valued. It fixes $t_2 = \wp(V)$, so it is a valued automorphism of order $p$ of $K_0(V)/U$. Since $[K_0(V):U] = p$, the whole Galois group lies in the decomposition group. So $V \notin U^h$ and $[U^h(V):U^h] = p$. The field $U^h(V)$ is henselian and contains $K_0(V)$, and $h(K_0(V))$ contains $t_2$ and $V$. So $h(K_0(V)) = U^h(V)$, and it is immediate over $K_0$. Lemma 9.25.9, part 2, with $W = U^h(V)$, shows that $U^r(V) = U^h(V) \cdot K_0^r$ is immediate over $U^r$. The intersection $U^r \cap U^h(V)$ is tame and immediate over $U^h$, so it is $U^h$, and $[U^r(V):U^r] = p$.

(2) By Lemma 9.18.6 and density, $\operatorname{dist}(V, U^r) = \operatorname{dist}(V, U^h) = \operatorname{dist}(V, U)$, and this is at least $\operatorname{dist}(V, K_0) = \delta_V$. If $\delta_V = 0$, Lemma 9.25.2 gives $\operatorname{dist}(V, U^r) \le 0$, so it is $0$. Let $\delta_V < 0$. First, $\Lambda_2 = \operatorname{dist}(t_2, K_0^{ac}) = p\delta_V$. Indeed, $\nu(t_2 - \wp(c_n)) = \nu(\wp(V - c_n)) = p\gamma_n$ gives $\Lambda_2 \ge p\delta_V$. Suppose that $\nu(t_2 - \beta) > p\delta_V$ for some $\beta \in K_0^{ac}$, and let $\theta_\beta \in K_0^{ac}$ with $\wp(\theta_\beta) = \beta$. The roots of $\wp(X) = t_2 - \beta$ are the elements $V - \theta_\beta - j$ with $j \in \mathbb{F}_p$. If $\nu(t_2 - \beta) < 0$, they all have the value $\nu(t_2 - \beta)/p > \delta_V$. If $\nu(t_2 - \beta) \ge 0$, they all have the value at least $0 > \delta_V$. Either way some $\beta' \in K_0^{ac}$ has $\nu(V - \beta') > \delta_V$, which contradicts Lemma 9.6.1, part 1. Now choose $n$ with $\gamma = \gamma_n \in (p\delta_V, \delta_V)$, and put $\theta = V - c_n$ and $a = t_2 - \wp(c_n) \in U$. Then $\nu(a) = p\gamma < 0$ and $D_2a = 1$. Lemma 9.25.16 gives the bound with $\beta = -p\delta_V$, and $\nu(D_2a) = 0 < \gamma - p\delta_V = \nu(a)/p + \beta$. Lemma 9.25.15 gives $\operatorname{dist}(V, U^r) = \operatorname{dist}(\theta, U^r) \le (0 + p\delta_V)/p = \delta_V$.

(3) This is part 2 with Definition 9.25.3. $\square$

The model is not inside (O2). It concerns one Artin-Schreier step of the shape $A(U) = U^h(V)$ produced by FIN (Proposition 9.19.3), in the simplest case $t_2 = \wp(V)$. Its point is that the type of the step is decided by $\delta_V = \Lambda_2/p$, a distance attached to the second generator, and not by the shape of the FIN chain. The blindness of Remark 9.19.16(d), which says that invariants of the pair $(F^h, t_1)$ are constant along the chain of Proposition 9.19.11, does not apply to this test, since the test uses the derivation $D_2$ and the number $\Lambda_2$, which belong to $t_2$.

**Example 9.25.18 (both types occur for $p = 2$).** Let $p = 2$ and $m = 2$, and let $\vartheta'$ and $u_1$ be the elements of $H$ of Section 9.8, with $\nu(u_1) = 1$.

1. $V = \vartheta'$ satisfies the hypotheses of Proposition 9.25.17 with $\delta_V = -1$. So $U^r(\vartheta')/U^r$, with $t_2 = \wp(\vartheta')$, is dependent. Here $t_2$ is the element $t_1$ of $F_*$, and $d' = -1$, in agreement with Example 9.25.14.
2. $V = u_1\vartheta'$ satisfies the hypotheses of Proposition 9.25.17 with $\delta_V = 0$. So $U^r(V)/U^r$, with $t_2 = \wp(u_1\vartheta')$, is independent.

So independent Artin-Schreier defects over a field $U^r$ already occur below the perfect level, and they are obtained from a dependent one by a monomial rescaling.

Status: a result of this project. It comes from the referee report on the round 19 research notes, which supplies these elements. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.8.14, part 4, $\nu(\vartheta' - c) < -1$ for each $c \in K_0$, and $(c'_N)$ is a pCs in $K_0$ of transcendental type with the limit $\vartheta'$ and with $\nu(\vartheta' - c'_N) = s_{N+1} - 2$ increasing to $-1 = \operatorname{dist}(\vartheta', K_0)$. So $\vartheta'$ is transcendental over $K_0$, $K_0(\vartheta')/K_0$ is immediate (Lemma 3.58.4, part 3), and $\vartheta'$ has transcendental type over $K_0$ (Lemma 3.58.4, part 1). The element $\wp(\vartheta') = \vartheta'^2 + \vartheta'$ is $t_1$ of $F_*$. The distance $d' = -1$ is the distance of Example 9.25.14, part 1, now over the base $K_0(t_1)$ in the role of $U$.

(2) The element $u_1$ lies in $K_0$ and has $\nu(u_1) = 1$, so multiplication by $u_1$ is a bijection $K_0 \to K_0$ that adds $1$ to each value. So $\nu(u_1\vartheta' - u_1c) = \nu(\vartheta' - c) + 1$ for $c \in K_0$, and $\operatorname{dist}(u_1\vartheta', K_0) = 0$, not attained. The sequence $(u_1c'_N)$ is a pCs in $K_0$ with the limit $u_1\vartheta'$. It is of transcendental type: for $f \in K_0[X]$, $f(u_1X) = g(X)$ with $g \in K_0[X]$, and $\nu(g(c'_N))$ is eventually constant. Lemma 3.58.4, parts 1 and 3, gives the transcendental type and the immediacy of $K_0(u_1\vartheta')/K_0$. $\square$

### Part A. What each answer gives

**Proposition 9.25.19 (what the two answers give).** Let $F$ lie in (O2).

1. (Statement (b).) If $F$ has no gap at $U$, then $A \cdot U^r = U^r$, and there is no Artin-Schreier extension of $U^r$ inside $A \cdot U^r$ (Lemma 9.25.9, part 3). The same holds on side 1, with $E$ in the place of $U$. So on the fields of statement (b) the dichotomy is empty, and neither answer says anything about (b) directly.
2. (An independent gap step.) Suppose that $F$ has a gap at $U$ and that the gap step of Theorem 9.25.11 is independent. Let $q_0 = p^{l_0}$. Then $b' = b^{q_0}$ lies in $L_{s+1} \subseteq A \cdot U^r$, and
$$\operatorname{dist}(t_1^{q_0}, L') = q_0\delta^* = \kappa_{L'}(b') < \nu(t_1^{q_0} - b').$$
So at the finite Frobenius level $q_0$, the field $F' = K_0(t_1^{q_0}, t_2)$ shows a Krasner-tight approximation of $t_1^{q_0}$ by an element separable algebraic over $U^r$, over the base $L'$, which is not perfect. Also $A_{F'}(U) = A(U)$.
3. (A dependent gap step.) Suppose that $F$ has a gap at $U$ and that the gap step is dependent. Then $\operatorname{dist}(t_1^q, L') = q\delta^* - |d'| < q\delta^*$ for each large $q$, so no finite Frobenius level over $L'$ reaches $\delta^*$. And $L'$ has an immediate purely inseparable extension $L'(\eta)$ of degree $p$ with $\operatorname{dist}(\eta, L') = d'$ and $\nu(\theta - c - \eta) > d'$ for some $c \in L'$ (Proposition 9.25.6).

Status: a result of this project. Parts 2 and 3 use Theorem 9.25.11, which no longer needs [Ax70], so the proposition does not use [Ax70]. It comes from the round 19 research notes, and the referee report on them checked it. The referee report notes that part 1 holds on side 1 as well. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.25.9, part 3. On side 1 the same argument applies with $E$, $A(E)$ and $E^r$, since Lemma 9.25.9 uses only that $F$ is purely transcendental over the base and that $F^h$ is immediate over $K_0$.

(2) In Step 5 of the proof of Theorem 9.25.11, $b \in L'^{1/q_0}(\theta)$. So $b^{q_0} \in L'(\theta^{q_0}) = L'(\theta) = L_{s+1}$, by Lemma 9.25.4, part 1. The conjugates of $b'$ over $L'$ are the $q_0$-th powers of those of $b$, so $\kappa_{L'}(b') = q_0\kappa_{N'}(b) = q_0\delta^*$. Theorem 9.25.11, part 3, gives $\operatorname{dist}(t_1^{q_0}, L') = q_0D_{l_0} = q_0\delta^*$, and $\nu(t_1^{q_0} - b') = q_0\nu(t_1 - b) > q_0\delta^*$. For the last claim, $F'^h \subseteq F^h$ and $F^h/F'^h$ is purely inseparable. An element of $A(U)$ is separable over $U \subseteq F'^h$ and purely inseparable over $F'^h$, so it lies in $F'^h$. Hence $A(U) \subseteq A_{F'}(U) \subseteq A(U)$.

(3) This is Theorem 9.25.11, part 3, with Proposition 9.25.6, whose hypothesis holds by Lemma 9.25.9, part 5. $\square$

### Part B. Second generators and the approximation type

By Proposition 9.25.19, part 1, the Artin-Schreier dichotomy of Part A is empty on the fields of statement (b). This part records what can be said about (b) itself, in the form of Remark 9.25.1, and where dependent defects enter.

**Lemma 9.25.20 (the admissible second generators).** Let $F$ be data of T5-R with $\tau(F) = 2$, and let $V \in F^h$ be transcendental over $K_0$ with $t_2 \in h(K_0(V))$.

1. $V \in A(U)$, $V$ is transcendental over $E$, and $F^h = h(E(V))$.
2. If $A(U) = N(U)$, then $h(K_0(V)) = U^h$. Conversely, each $V \in U^h$ that is transcendental over $K_0$ and has $h(K_0(V)) = U^h$ satisfies $t_2 \in h(K_0(V))$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The element $t_2$ is algebraic over $K_0(V)$, and both are transcendental over $K_0$. So $V$ is algebraic over $U$, and $V \in U^{ac} \cap F^h = A(U)$. The identity $F^h = h(E(V))$ is part of Proposition 9.19.3, part 1. Its proof uses only that $V \in F^h$ is transcendental over $K_0$ with $t_2 \in h(K_0(V))$, as the proof of Corollary 9.19.4 notes. Since $F^h$ has transcendence degree $1$ over $E$ and is algebraic over $E(V)$, $V$ is transcendental over $E$.

(2) $V \in A(U) = U^h$, so $h(K_0(V)) \subseteq U^h$. Also $U \subseteq h(K_0(V))$, so $U^h \subseteq h(K_0(V))$. The converse is clear. $\square$

So for a field of (b), Corollary 9.19.4 asks for an element $V \in U^h$ with $h(K_0(V)) = U^h = h(K_0(t_2))$ that has transcendental type over $E$, or that gives a good pair, while $t_2$ itself has algebraic type over $E$ on cell 4.

**Lemma 9.25.21 (a test for transcendental type).** Let $K$ be a valued field of rank one, let $z$ be an element of a valued extension, and let $(z_n)$ be a pCs in $K$ with the limit $z$ and with $\gamma_n = \nu(z - z_n)$ increasing to $\lambda = \operatorname{dist}(z, K) < \infty$. Then $(z_n)$ is of transcendental type over $K$ if and only if $\nu(z - \beta) < \lambda$ for each $\beta \in K^{ac}$.

Status: standard. It is Lemma 9.6.1, parts 1 and 2, in the language of pseudo Cauchy sequences. We give the proof.

This statement is not in Lean.

*Proof.* By (K0), an element $w$ is either a limit of $(z_n)$, or $\nu(z_n - w)$ is eventually constant. Let $\beta \in K^{ac}$ with $\nu(z - \beta) \ge \lambda$. Then $\nu(\beta - z_n) = \gamma_n$, so $\beta$ is a limit. Let $f$ be its minimal polynomial over $K$, and factor it over $K^{ac}$. Each linear factor $X - \beta'$ gives an eventually constant or an eventually increasing value at $z_n$, and the factor $X - \beta$ gives $\gamma_n$. So $\nu(f(z_n))$ is eventually increasing, and the type is algebraic. Conversely, let $\nu(f(z_n))$ be eventually increasing for some $f \in K[X]$. Then some root $\beta$ of $f$ is a limit, and $\nu(z - \beta) \ge \min(\gamma_n, \nu(z_n - \beta)) = \gamma_n$ for each $n$. So $\nu(z - \beta) \ge \lambda$. $\square$

**Proposition 9.25.22 (transcendental type over a henselian base).** Let $K \subseteq \mathbb{M}$ be henselian of rank one, and let $z \in \mathbb{M}$ be a limit of a pCs $(z_n)$ in $K$ of transcendental type over $K$, with $\nu(z - z_n)$ increasing to $\lambda = \operatorname{dist}(z, K) < \infty$. Then:

1. for each algebraic extension $K'$ of $K$, $(z_n)$ is of transcendental type over $K'$, and $\operatorname{dist}(z, K') = \lambda$;
2. $h(K(z)) \cap K^{ac} = K$.

Status: standard in substance. Part 1 is Lemma 9.6.1, part 3, and part 2 is Theorem 9.4.10, part A4. The round 19 research notes give a direct proof, which the referee report on them checked. We give the proof by reference.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.25.21, $\nu(z - \beta) < \lambda$ for each $\beta \in K^{ac}$. So $\operatorname{dist}(z, K') = \lambda$, and Lemma 9.25.21 over $K'$, with $K'^{ac} = K^{ac}$, gives the transcendental type over $K'$. This is Lemma 9.6.1, part 3.

(2) Apply Theorem 9.4.10 with the henselian field $\mathbb{M}$, $B = K$ and $\eta = z$. The element $z$ is transcendental over $K$ by (K3), it is of transcendental type over $K$, and it is not dense, since $\lambda < \infty$. Here $H_0 = h_{\mathbb{M}}(K) = K$, since $K$ is henselian, and part A4 says that $K$ is relatively algebraically closed in $h(K(z))$. $\square$

**Corollary 9.25.23 (the transcendental branch of Corollary 9.19.4 needs no gap on side 1).** Let $F$ be data of T5-R in cell 4 with $\tau(F) = 2$, and let $V \in F^h$ be transcendental over $K_0$, with $t_2 \in h(K_0(V))$ and of transcendental type over $E$. Then $A(E) = N(E)$. Consequently, if $F$ lies in cell 4, has $\tau(F) = 2$ and has a gap on side 1, the first branch of Corollary 9.19.4 is not available for any $V$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it, after a repair, which we apply: the notes stated the last sentence on (O2), where it is empty, since no branch of Corollary 9.19.4 holds on (O2) (Remark 9.19.1). We state it for cell 4 with $\tau(F) = 2$. Remark 9.25.27 records a stronger statement, not yet refereed. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By the proof of Corollary 9.19.4, which uses Proposition 9.19.3, part 2, and Lemma 9.11.8, $\operatorname{dist}(V, E) \le \operatorname{dist}(V, E^{ac}) < \infty$. By Lemma 9.25.20, part 1, $V$ is transcendental over $E$, so $V \notin E^h$. By Lemma 3.58.4, part 2, and Lemma 3.58.5, parts 1 and 3, there is a pCs in $E$ with the limit $V$, with values increasing to $\operatorname{dist}(V, E) = \operatorname{dist}(V, E^h)$, and of transcendental type over $E^h$. Proposition 9.25.22 with $K = E^h$ gives $h(E^h(V)) \cap E^{ac} = E^h$. By Lemma 9.25.20, part 1, $h(E^h(V)) = h(E(V)) = F^h$. So $A(E) = F^h \cap E^{ac} = E^h = N(E)$. $\square$

**Proposition 9.25.24 (an Artin-Schreier shift that changes the type needs a dependent defect).** Let $K \subseteq \mathbb{M}$ be henselian of rank one with residue field $k$, and let $K(b)/K$ be an immediate Artin-Schreier extension of degree $p$, with $\wp(b) = a \in K$ and $d = \operatorname{dist}(b, K)$. Let $w \in \mathbb{M}$ be a limit of a pCs $(w_n)$ in $K$ that is of transcendental type over $K(b)$, with $\nu(w - w_n)$ increasing to $\delta_w = \operatorname{dist}(w, K)$, and assume that
$$d < \nu(w) \qquad\text{and}\qquad \delta_w \le 0.$$
Put $z = b + w$ and $V = \wp(z) = a + \wp(w)$. Then:

1. $z$ is transcendental over $K$, $\operatorname{dist}(z, K) = d$, and $z$ has algebraic type over $K$, with the algebraic limit $b$: $\nu(z - b) = \nu(w) > d$.
2. $V$ has transcendental type over $K$, through the pCs $(a + \wp(w_n))$, and $\operatorname{dist}(V, K) = p\delta_w$.
3. $z \notin h(K(V))$ and $b \notin h(K(z))$.
4. The hypotheses force $d < 0$, that is, $K(b)/K$ is dependent. If $K(b)/K$ is independent, no such $w$ exists.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. Example 9.25.25 shows that an element $w$ exists for $p = 2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) For $c \in K$, $\nu(b - c) < d < \nu(w)$ by Lemma 9.25.2, part 4, so $\nu(z - c) = \nu(b - c)$. Hence $\operatorname{dist}(z, K) = d$, not attained, and the pCs in $K$ with the limit $z$ and values increasing to $d$ are those of $b$. They have the limit $b \in K^{ac}$, so Lemma 9.25.21 gives the algebraic type. The element $w$ is transcendental over $K(b)$ by (K3), so $z$ is transcendental over $K$.

(2) Since $\nu(w - w_n) < \delta_w \le 0$, we have $\nu(V - a - \wp(w_n)) = \nu(\wp(w - w_n)) = p\nu(w - w_n)$, which increases to $p\delta_w$. If $g \in K[X]$ had $\nu(g(a + \wp(w_n)))$ eventually increasing, then $G(X) = g(a + X^p - X) \in K[X]$ would have $\nu(G(w_n))$ eventually increasing, against the transcendental type. If $\nu(V - c) > p\delta_w$ for some $c \in K$, then $c$ would be a limit of this pCs, and $g = X - c$ would give the same contradiction. So $\operatorname{dist}(V, K) = p\delta_w$, and the pCs $(a + \wp(w_n))$ is of transcendental type with values cofinal in $\nu(V - K)$. By Lemma 3.58.4, part 1, $V$ has transcendental type over $K$.

(3) Let $\sigma$ be the automorphism of $K(b)/K$ with $\sigma b = b + 1$. It is valued, since $K$ is henselian. We extend it to $K(b, w)$ in two ways, by $w \mapsto w$ and by $w \mapsto w - 1$. The element $w - 1$ is also a limit of $(w_n)$, since $\nu(w - w_n) < 0$. For $g \in K(b)[X]$ and a limit $w'$ of $(w_n)$, (K3) says that $\nu(g(w'))$ is the eventual value of $\nu(g(w_n))$. Since $w_n \in K$, $\nu((\sigma g)(w_n)) = \nu(\sigma(g(w_n))) = \nu(g(w_n))$. So both extensions are valued. The first maps $z \mapsto z + 1$ and fixes $V$. It restricts to a generator of $\operatorname{Gal}(K(z)/K(V))$, a group of order $p$. So the whole group lies in the decomposition group, and $z \notin h(K(V))$. The second fixes $z$ and maps $b \mapsto b + 1$. The field $K$ is relatively algebraically closed in the purely transcendental extension $K(z)$, so $X^p - X - a$ stays irreducible over $K(z)$, and $\operatorname{Gal}(K(z, b)/K(z))$ is generated by this valued automorphism. So $b \notin h(K(z))$.

(4) $\nu(w) \le \operatorname{dist}(w, K) = \delta_w \le 0$, since $0 \in K$. So $d < \nu(w) \le 0$. $\square$

**Example 9.25.25 (an element $w$ for $p = 2$).** Let $F = F_*$, $K = E^h$ with $E = K_0(t_1)$, $b = \vartheta'$, and $w = u_1^{-2}z$, with $w_N = u_1^{-2}z_N \in K_0$. Then the hypotheses of Proposition 9.25.24 hold, with $d = -1$, $\nu(w) = s_1 - 1 = 1 - \sqrt2 > -1$ and $\delta_w = 0$.

Status: a result of this project. It comes from the referee report on the round 19 research notes, which supplies this element. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The extension $K(b)/K = E^h(\vartheta')/E^h$ is an immediate Artin-Schreier extension of degree $2$, since $\vartheta' \in A(E) \setminus E^h$ and $\wp(\vartheta') = t_1$, and $d = -1$ by Example 9.25.14. Put $B = K_0(\vartheta')$. Then $h(B) = E^h(\vartheta')$: the field $h(B)$ contains $t_1 = \wp(\vartheta')$, hence $E^h$ and $\vartheta'$, and $E^h(\vartheta')$ is henselian and contains $B$. By Lemma 9.8.14, part 3, $(z_N)$ is a pCs in $K_0 \subseteq B$ of transcendental type over $B$ with the limit $z$, $\nu(z - z_N) = 1 + s_{N+1}$ increases to $2$, and $\operatorname{dist}(z, B) = 2$. Since $u_1 \in K_0$ has $\nu(u_1) = 1$, multiplication by $u_1^{-2}$ shows that $(w_N)$ is a pCs in $K_0$ of transcendental type over $B$ with the limit $w$, that $\nu(w - w_N) = s_{N+1} - 1$ increases to $0$, and that $\operatorname{dist}(w, B) = 0$. By Lemma 3.58.5, parts 1 and 3, $(w_N)$ is of transcendental type over $h(B) = K(b)$, and $\operatorname{dist}(w, h(B)) = 0$. So $0 \le \operatorname{dist}(w, E^h) \le \operatorname{dist}(w, h(B)) = 0$, where the first inequality comes from $w_N \in K_0$. So $\delta_w = 0$ and $\nu(w - w_N)$ increases to $\delta_w$. Finally $\nu(w) = \nu(z) - 2 = s_1 - 1 = 1 - \sqrt2 > -1 = d$, since $s_1 = 2 - \sqrt2$. $\square$

In this example $V = \wp(\vartheta' + w)$ has transcendental type over $E^h$, while $\vartheta' + w$ has algebraic type over $E^h$. By part 3 of Proposition 9.25.24 the field $h(E^h(V))$ is strictly smaller than $h(E^h(\vartheta' + w))$. So the shift changes the type only on a proper henselian subfield. This is why the relevant question is the following one.

**Question 9.25.26 (is the approximation type an invariant of the henselian field?).** Let $K \subseteq \mathbb{M}$ be henselian of rank one, and let $z, V$ be transcendental over $K$, not dense over $K$, with $h(K(z)) = h(K(V))$. If $z$ has algebraic type over $K$, must $V$ have algebraic type over $K$?

Status: open only in the case where $\nu(V - K)$ might have a largest element and $h(K(V))/K$ is not immediate. The answer is yes when $K(z)/K$ is immediate, or when $K$ contains a subfield $K_1$ with $h(K(z))/K_1$ immediate, by Corollary 9.4.12, parts 2 and 3, as the paragraph below explains.

By Corollary 9.4.12, part 2, $V$ is then neither dense nor of transcendental type over $K$. By Definition 3.58.2, $V$ has algebraic type unless $\nu(V - K)$ has a largest element. By Corollary 9.4.12, part 3, this last case cannot occur when $K(z)/K$ is immediate, or when $K$ contains a subfield $K_1$ with $h(K(z))/K_1$ immediate. So Question 9.25.26 is open only in the case where $\nu(V - K)$ might have a largest element and $h(K(V))/K$ is not immediate. As the paragraph after Corollary 9.4.12 notes, the handbook has no example of this case. In the data of Target T5 the field $F^h$ is immediate over $K_0$, so the case does not occur for $K$ between $K_0$ and $F^h$. For $K = E^h$ and $z = t_2$ on cell 4 with $\tau(F) = 2$, a negative answer realized by an element $V \in U^h$ with $h(K_0(V)) = U^h$ would give M by Corollary 9.19.4, and Corollary 9.4.12, part 3, excludes this (Remark 9.25.27, part 1).

**Remark 9.25.27 (second generators in Target T5).** We record conclusions of the research notes on Question 9.25.26. No referee report has checked them yet.

1. Let $w \in F^h$ be transcendental over $E$ with $h(E(w)) = F^h$. Then $w$ has the type of $t_2$ over $E$, and the same type over $E^h$, by Corollary 9.4.12 with the immediacy of $F^h/K_0$ and Lemma 3.58.5. By Lemma 9.25.20 this applies to each admissible second generator $V$. So on cell 4, or whenever $(t_1, t_2)$ is not a good pair, every admissible $V$ has algebraic type over $E$ and over $E^h$.
2. Hence the first branch of Corollary 9.19.4 holds for some $V$ if and only if it holds for $V = t_2$, that is, if and only if $(t_1, t_2)$ is a good pair, which is the case of cell 2. On cell 4 this branch is empty, whether or not $A(E) = N(E)$. This is stronger than Corollary 9.25.23.
3. Let $F$ lie in cell 4 with $\tau(F) = 2$, and let $(u, v)$ be a pair in $F^h$ with $u$ transcendental over $K_0$, $v$ transcendental over $K_0(u)$ and $h(K_0(u, v)) = F^h$. If $h(K_0(u)) = E^h$ or $h(K_0(u)) = U^h$, then $(u, v)$ is not good. So the good pair branch of Corollary 9.19.4 needs a first coordinate $u$ whose henselization is neither $E^h$ nor $U^h$.
4. The type depends on the base. In the regimes (b0) and (b1) of the Test 2 family of Section 9.20, the element $t_2$ has algebraic type over $E$, and it is dense or of transcendental type over $B = K_0(\theta^\circ)$, with $[B:E] = 2$.
5. In $F_*$, the element $z$ has transcendental type over $E$ with distance $2$, and $h(E(z))$ has index $2$ in $F_*^h$. The element $w$ of Example 9.25.25 checks out.

By part 1, Lemma 9.25.21 and Proposition 9.25.22 add nothing to Lemma 9.6.1 and Theorem 9.4.10, part A4, beyond the language of pseudo Cauchy sequences.

Status: a remark. It is not yet refereed.

### Part C. An embedding criterion for $H$

In this part we use the fields of Section 9.23: $H = k((t^\Gamma)) \subseteq \mathbb{M}_\Gamma = k((t^{\mathbb{Q}\Gamma}))$, with the monomial embedding $x_i \mapsto t^{\gamma_i}$ of $K_0$. The field $\mathbb{M}_\Gamma$ is algebraically closed by the theorem of Kaplansky, as in the proof of Theorem 9.23.1: it is maximal, its value group is divisible, and its residue field is algebraically closed. By Theorem 9.23.1 and Corollary 9.23.5 we may place $(F^h)^{ac}$ inside $\mathbb{M}_\Gamma$ over $K_0$, and compute all distances there.

**Lemma 9.25.28 (the distance to $H$).** For $y \in \mathbb{M}_\Gamma$ the set $\nu(y - H)$ has a largest element,
$$d_H(y) = \min(\operatorname{supp}(y) \setminus \Gamma),$$
with $d_H(y) = \infty$ if $y \in H$. It is attained at $\pi_\Gamma(y)$, the part of $y$ supported in $\Gamma$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The set $\operatorname{supp}(y) \cap \Gamma$ is well ordered, so $\pi_\Gamma(y) \in H$, and $y - \pi_\Gamma(y)$ has the support $\operatorname{supp}(y) \setminus \Gamma$. For $h \in H$, $y - h$ has the same coefficients as $y$ at each exponent outside $\Gamma$, so $\nu(y - h) \le \min(\operatorname{supp}(y) \setminus \Gamma)$. $\square$

**Proposition 9.25.29 (a realization criterion).** Let $L \subseteq \mathbb{M}_\Gamma$ be henselian and immediate over $K_0$, let $j : L \to H$ be a valued $K_0$-embedding, and let $z \in \mathbb{M}_\Gamma$ be transcendental over $L$, with $L(z)/L$ immediate and $\delta = \operatorname{dist}(z, L^{ac}) < \infty$. Then $L^{ac} \subseteq \mathbb{M}_\Gamma$, and $L^{ac}(z)/L^{ac}$ is immediate, since its value group lies in $\mathbb{Q}\Gamma$ and its residue field is $k$. So by Fact C the supremum $\delta$ is not attained. Choose $\beta_n \in L^{ac}$ with $\gamma_n = \nu(z - \beta_n)$ strictly increasing to $\delta$. Fix an extension $\tilde j : L^{ac} \to \mathbb{M}_\Gamma$ of $j$, which is valued since $L$ is henselian, and put $j_\sigma = \tilde j \circ \sigma$ for $\sigma \in \operatorname{Aut}(L^{ac}/L)$. The following are equivalent.

1. $j$ extends to a valued embedding $L(z) \to H$, or equivalently $h(L(z)) \to H$.
2. There is $\sigma$ with $d_H(j_\sigma\beta_n) \ge \gamma_n$ for each $n$.
3. For each $n$ there is $\sigma$ with $d_H(j_\sigma\beta_n) \ge \gamma_n$.
4. For each $n$ there is $h \in H$ with $\nu(P_n^j(h)) \ge \sum_i\min(\gamma_n, \nu(\beta_n - \beta_{n,i}))$. Here $P_n$ is the minimal polynomial of $\beta_n$ over $L$, the $\beta_{n,i}$ are its roots, listed with multiplicity, and $P_n^j = j(P_n)$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it, after a repair, which we apply: the statement says that $\mathbb{M}_\Gamma$ is algebraically closed, so that $L^{ac} \subseteq \mathbb{M}_\Gamma$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (2 implies 1) Put $B_n = \{h \in H : \nu(h - j_\sigma\beta_n) \ge \gamma_n\}$. It is nonempty by Lemma 9.25.28. Since $\nu(\beta_{n+1} - \beta_n) = \gamma_n$, we have $B_{n+1} \subseteq B_n$. The field $H$ is maximal (K5), hence spherically complete, so some $h$ lies in every $B_n$. Let $\alpha \in L^{ac}$. Then $\nu(z - \alpha) < \delta$, so there is $n$ with $\nu(z - \alpha) < \gamma_n$. Then $\nu(\beta_n - \alpha) = \nu(z - \alpha) < \gamma_n \le \nu(h - j_\sigma\beta_n)$, so $\nu(h - j_\sigma\alpha) = \nu(j_\sigma\beta_n - j_\sigma\alpha) = \nu(z - \alpha)$. For $f = \lambda\prod_i(X - \alpha_i) \in L[X]$ this gives $\nu(j(f)(h)) = \nu(f(z))$, since $j(f) = j(\lambda)\prod_i(X - j_\sigma\alpha_i)$. So $z \mapsto h$ defines a valued embedding of $L(z)$ into $H$ that extends $j$. It extends to $h(L(z))$, since $H$ is henselian.

(1 implies 2) A valued extension $J : L(z) \to H$ extends to $h(L(z)) \to H$, and then to a valued embedding of the algebraic closure of $h(L(z))$ into $\mathbb{M}_\Gamma$. Its restriction to $L^{ac}$ extends $j$, so it is $j_\sigma$ for some $\sigma$. Then $\nu(J(z) - j_\sigma\beta_n) = \gamma_n$ with $J(z) \in H$.

(2 is equivalent to 3) Let $S_n$ be the set of $\sigma$ with $d_H(j_\sigma\beta_n) \ge \gamma_n$. It depends only on the restriction of $\sigma$ to $L(\beta_n)$, so it is open and closed in the profinite group $\operatorname{Aut}(L^{ac}/L)$. The sets decrease, by $\nu(\beta_{n+1} - \beta_n) = \gamma_n$, as in the first step. By compactness they have a common point if each of them is nonempty.

(3 is equivalent to 4) If $d_H(j_\sigma\beta_n) \ge \gamma_n$, take $h \in H$ with $\nu(h - j_\sigma\beta_n) \ge \gamma_n$. Then $\nu(h - \tilde j\beta_{n,i}) \ge \min(\gamma_n, \nu(\beta_n - \beta_{n,i}))$ after renumbering the roots, and the sum gives part 4. Conversely, given $h$, let $i_0$ maximize $\mu = \nu(h - \tilde j\beta_{n,i})$, and put $c_i = \nu(\beta_{n,i_0} - \beta_{n,i})$. Then $\nu(h - \tilde j\beta_{n,i}) = \min(\mu, c_i)$ for each $i$: it is at least this minimum, it is at most $\mu$, and it equals $c_i$ if $c_i < \mu$. The multiset of the $c_i$ is that of the $\nu(\beta_n - \beta_{n,i})$, since conjugation over the henselian field $L$ is valued. The function $s \mapsto \sum_i\min(s, c_i)$ is strictly increasing, since $c_{i_0} = \infty$. So part 4 gives $\mu \ge \gamma_n$, and a $\sigma$ with $\sigma\beta_n = \beta_{n,i_0}$ has $d_H(j_\sigma\beta_n) \ge \mu \ge \gamma_n$. $\square$

**Theorem 9.25.30 (the embedding test).** Let $F$ be data of T5-R with $\tau(F) = 2$, placed in $\mathbb{M}_\Gamma$ as above. Let $Y$ be the set of $y \in H$ with $\nu(y - c) = \nu(t_1 - c)$ for each $c \in K_0$. For $y \in Y$ let $j_y : E^h \to H$ be the valued $K_0$-embedding with $t_1 \mapsto y$. Then $F^h$ has a valued $K_0$-embedding into $H$ if and only if, for some $y \in Y$, the equivalent conditions of Proposition 9.25.29 hold for $L = E^h$, $z = t_2$ and $j = j_y$.

Status: a result of this project. It comes from the round 19 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* A valued $K_0$-embedding of $E$ into $H$ sends $t_1$ into $Y$. Conversely let $y \in Y$. If $\operatorname{dist}(t_1, K_0) = \infty$, then $Y$ has one point, since $H$ is complete, and $j_y$ is the continuous extension of the embedding of $K_0$. Otherwise a pCs in $K_0$ with the limit $t_1$ and values increasing to $\operatorname{dist}(t_1, K_0) = \operatorname{dist}(t_1, K_0^h)$ is of transcendental type. Indeed, $K_0^h$ is algebraically maximal by (D), so a pCs of algebraic type would have a limit $c \in K_0^h$ by (K4), with $\nu(t_1 - c) \ge \operatorname{dist}(t_1, K_0^h)$, which Fact C forbids. Then $y$ is a limit of the same pCs, and (K3) gives the valued isomorphism $K_0(t_1) \to K_0(y)$. It extends uniquely to $E^h \to H$, since $H$ is henselian. So the valued $K_0$-embeddings of $E^h$ into $H$ are exactly the $j_y$. The field $F^h = h(E^h(t_2))$ embeds if and only if some $j_y$ extends to $E^h(t_2)$. Here $t_2$ is transcendental over $E^h$, $E^h(t_2)/E^h$ is immediate since $F^h$ is immediate over $K_0$, and $\operatorname{dist}(t_2, E^{ac}) < \infty$ by Lemma 9.11.8 with $B = E$ and $\eta = t_2$: since $\tau(F) = 2$, $F \not\subseteq \operatorname{cl}(t_1)$. So Proposition 9.25.29 applies. $\square$

Theorem 9.25.30 turns Question 9.23.11, part 1, into a test with two existential choices, $y \in Y$ and $\sigma$, and each level $n$ is a finite polynomial condition, by part 4 of Proposition 9.25.29. It does not decide the question.

**Remark 9.25.31 (a criterion proposed in an earlier referee report).** A referee report on earlier research notes proposed the criterion: $F^h$ embeds into $H$ over $K_0$ if and only if some $K_0$-embedding of $h(U)$ into $H$ sends the pCs of algebraic type that defines $t_1$ over $h(U)$ to a pCs with a limit in $H$. Read with "some embedding", this is empty. The field $h(U)$ always embeds into $H$ over $K_0$, by Proposition 9.23.10, part 1, or by the argument of Theorem 9.25.30 applied to $t_2$. And $H$ is maximal, so every pCs in $H$ has a limit in $H$. So the right side always holds, and the criterion would assert that $F^h$ always embeds, which is Question 9.23.11, part 1, itself. Read with a fixed embedding, the condition is not sufficient. In Proposition 9.23.8, parts 3 and 4, the pCs $(b_N)$ of $z$ over $L'$ has a limit in $H$, but the inclusion $L' \subseteq H$ does not extend to $L'(z)$. Proposition 9.23.8 concerns a field of cell 3, so it refutes the fixed embedding reading as a general criterion, but it does not show a failure on cell 4. Proposition 9.25.29 is the repair: the condition must be put on algebraic approximants $\beta_n \in L^{ac}$, through $d_H(j_\sigma\beta_n) \ge \gamma_n$ for one $\sigma$, and not on a pCs in $L$. Theorem 9.25.30 uses the side $(E^h, t_2)$. The side $(U^h, t_1)$ works in the same way, with the roles exchanged.

Status: a remark.

### Part D. The second level grading and FIN

In this part we use the Setting of Section 9.16: $L = L_{t_2} = \hat U$ is the closure of $U$ in $\hat F$, $S_L$ is the set of elements of $\hat F$ that are separable algebraic over $L$, and $\Lambda = \hat S_L$ is its closure in $\hat F$. We write $\partial_1 = d/dt_1$ for the derivation of $F$ over $k(x, t_2)$ with $t_1 \mapsto 1$, and $\partial_2$ for the derivation of $F$ over $k(x, t_1)$ with $t_2 \mapsto 1$. Bounded with a constant $C$ is meant as in Lemma 9.11.2, part 1.

**Definition 9.25.32 (AFG_2, and the implications (I) and (I_U)).** A datum $F$ of T5-R satisfies *AFG_2* if both $\partial_1$ and $\partial_2$ are continuous. By Lemma 9.11.11, part 2, this holds if and only if $[\hat F:\hat F^p] = p^{m+2}$. For a datum $F$ of T5-R we write:

- (I) for $F$: if $F$ satisfies AFG_2, then FIN holds for $F$ at $U$ and at $E$;
- (I_U) for $F$: if $F$ satisfies AFG_2, then FIN holds for $F$ at $U$.

Section 9.24 studies AFG_2 itself, the second level approximate Frobenius grading, and we use only the derivation form above. Let $\delta(F) = m + 2 - \log_p[\hat F:\hat F^p]$ be the deficit of Definition 9.78.1. The converse of (I) is known on the fields of (O) with $\delta(F) \le 1$: for such $F$, FIN at both bases gives AFG_2. If $\delta(F) = 0$, then AFG_2 holds by Lemma 9.11.11, part 2. If $\delta(F) = 1$, then a derivation is not continuous (Lemma 9.11.11, part 2), and Corollary 9.15.18, parts 1 and 2, which hold at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1), show that FIN fails at a base. On the fields of (O) with $\delta(F) = 2$ the converse of (I) is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof through Corollary 9.15.18, part 3, used. Corollary 9.15.18 is stated for (O) only.

**Lemma 9.25.33 (AFG_2 depends only on the completion).** Let $F$ and $F'$ be data of T5-R with the same $x$ and with $\hat F = \hat F'$ inside $\mathbb{M}$. Then $F$ satisfies AFG_2 if and only if $F'$ does. AFG_2 is also unchanged by the swap of $t_1$ and $t_2$.

Status: a result of this project. It comes from the research notes on AFG_2, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.11.11, part 2, AFG_2 for $F$ is the condition $[\hat F:\hat F^p] = p^{m+2}$, which depends only on the field $\hat F$ and on $m$. The swap exchanges $\partial_1$ and $\partial_2$, and the condition that both are continuous is symmetric. $\square$

This is the blindness of Remark 9.19.16(d) in the form needed here.

**Lemma 9.25.34 (the swap keeps T5-R under continuity).** Let $F$ be data of T5-R, and let $\partial_1$ be bounded with the constant $C$. Then $(x, t_2, t_1)$ are data of T5-R for the same field $F$. Their number $\lambda'_2 = \sup\nu(t_1 - K_0(t_2))$ is at most $C$, and their base of side 2 is $k(x, t_1) = E$.

Status: a result of this project. It comes from the research notes on AFG_2, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We check Definition 9.1.1. The element $t_2$ is transcendental over $K_0$, since $F$ has transcendence degree $2$ over $K_0$. The field $E' = K_0(t_2)$ lies between $K_0$ and $F$, so it is immediate over $K_0$ (Lemma 9.1.2, part 4). The element $t_1$ is transcendental over $E'$, again by the transcendence degree, and $F = E'(t_1)$. The field $F$ is immediate over $K_0$ (Lemma 9.1.2, part 2), hence over $E'$. For T5-R we need $\lambda'_2 < \infty$. Let $c \in K_0(t_2)$. Then $\partial_1(t_1 - c) = 1$, and the bound gives $0 = \nu(1) \ge \nu(t_1 - c) - C$, that is, $\nu(t_1 - c) \le C$. So $\lambda'_2 \le C$. Side 2 of the swapped data has the base $k(x, t_1)$. $\square$

**Corollary 9.25.35 (one base suffices, for the whole class).** (I_U) holds for every $F$ in the class of data of T5-R if and only if (I) holds for every $F$ in the class of data of T5-R.

Status: a result of this project. It comes from the research notes on AFG_2, and the referee report on them checked it, after a repair, which we apply: the equivalence is one of classes, and we say "for every $F$ in the class" on both sides. For a single datum $F$, the equivalence of FIN at $U$ and FIN at $E$ under AFG_2 is not proved, and no example is known that separates them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (I) for $F$ gives (I_U) for $F$. Assume (I_U) for every datum of T5-R, and let $F$ be data of T5-R with AFG_2. Then $\partial_1$ is bounded (Lemma 9.11.2, part 1). By Lemma 9.25.34 the swapped data are data of T5-R. They satisfy AFG_2 by Lemma 9.25.33, and their base of side 2 is $E$. The field $F^h$ does not change, so their fields $A(E)$ and $N(E)$ are those of $F$. By (I_U) for the swapped data, FIN holds at $E$. $\square$

So it is enough to study FIN at $U$.

**Proposition 9.25.36 (what FIN at $U$ depends on).** Let $F$ be data of T5-R.

1. $[A(U):N(U)] = [S_L:L]$. So FIN at $U$ depends only on the pair $(\hat F, L)$, and $L$ depends only on $U$ and the valuation. It also depends only on the pair $(F^h, U)$.
2. Let $V \in A(U)$ be transcendental over $K_0$. Then FIN holds at $U$ if and only if it holds at $K_0(V)$.
3. Let $F$ lie in (O2), and let FIN fail at $U$. Each member $F_j$ of the chain of Proposition 9.19.11 has $\hat F_j = \hat F$, and FIN fails for $F_j$ at its base $K_0(V_j)$.
4. Let $F$ lie in (O2), and let FIN hold at $E$ and at $U$. The field $F_{W,V}$ of Corollary 9.19.6 has $F_{W,V}^h = F^h$, and FIN holds at both of its bases.

Status: a result of this project. Part 3 uses Proposition 9.19.11, which no longer needs [Ax70], so the proposition does not use [Ax70]. It comes from the research notes on AFG_2, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.16.2, part 3, which needs no outside input. The field $S_L$ is defined from $\hat F$ and $L$, and $A(U) = U^{ac} \cap F^h$ and $N(U) = h(U) \subseteq F^h$ are defined from $F^h$ and $U$.

(2) This is Proposition 9.19.5, part 2.

(3) By Proposition 9.19.11, $\hat F$ does not change along the chain, and $A_{F_j}(K_0(V_j)) = A(U)$. Each $N_j = h(K_0(V_j))$ is finite over $U^h$, while $A(U) = \bigcup_jN_j$ is infinite over $U^h$, since the chain increases strictly. So $[A(U):N_j] = \infty$.

(4) Corollary 9.19.6, part 2, gives $A = N$ on both sides of $F_{W,V}$, so FIN holds there. Since $F_{W,V}^h = F^h$, the completion is $\hat F$ as well. $\square$

**Lemma 9.25.37 (the blindness route).** Suppose that there are data $F$ and $F'$ of T5-R with the same $x$ and $\hat F = \hat F'$, such that $F$ satisfies AFG_2, FIN holds for $F$ at its base $U$, and FIN fails for $F'$ at its base $U'= k(x, t'_2)$. Then (I) fails for $F'$.

Status: a result of this project. It comes from the research notes on AFG_2, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.25.33, $F'$ satisfies AFG_2, and FIN fails at its base of side 2. $\square$

By Proposition 9.25.36, FIN is constant along the chain of Proposition 9.19.11, under Corollary 9.19.6 and under a change of generator. So no result of the handbook gives two data as in Lemma 9.25.37. Such a pair needs a datum where FIN fails, and none is known.

**Proposition 9.25.38 (the known way to make FIN fail destroys AFG_2).** Let $u$, $U = k(x, u)$ and $t$ be as in Proposition 9.16.24, part 3, so that (IT') holds for $N(U)$ and $F' = k(x, u, t) \subseteq \operatorname{cl}(u)$. Then the derivation $d/dt$ of $F'$ over $U$ is not continuous. So $F'$ does not satisfy AFG_2, in either order of $(u, t)$. More generally, let $F'' = k(x, u, t)$, where $t$ is transcendental over $U = k(x, u)$. If $t$ lies in the closure in $\mathbb{M}$ of the set of elements of $\widehat{F''}$ that are separable algebraic over $L_u$, in particular if $t \in L_u$, then $d/dt$ over $U$ is not continuous.

Status: a result of this project. It comes from the research notes on AFG_2, and the referee report on them checked it. The general claim and the second sentence were corrected after the referee report on the o1w research notes: the earlier general claim, with the hypothesis $t \in \operatorname{cl}(U)$, was false (Example 9.55.1), and the earlier second sentence said that both derivations are not continuous, which has no proof. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The first claim is part of Proposition 9.16.24, part 3. One discontinuous derivation is enough to make AFG_2 fail (Definition 9.25.32). For the general claim, suppose that $D = d/dt$ is continuous on $F''$. Then it is bounded (Lemma 9.11.2, part 1), and it extends to a continuous derivation $D$ of $\widehat{F''}$ (Lemma 9.11.2, part 2). It vanishes on $U$, hence by continuity on the closure $L_u$ of $U$ in $\widehat{F''}$. Let $s \in \widehat{F''}$ be separable algebraic over $L_u$, with minimal polynomial $P$ over $L_u$. Then $0 = D(P(s)) = P'(s)D(s)$ and $P'(s) \ne 0$, so $D(s) = 0$. By continuity $D$ vanishes on the closure of these elements, which contains $t$. But $D(t) = 1$. The first claim is also a case of the general claim, because $S_{L_u}$ is dense in $\widehat{F'}$ (Proposition 9.16.24, part 3). $\square$

The hypothesis $t \in \operatorname{cl}(U)$ is not enough. For the data of Example 9.34.7, $t_2$ is algebraic over $L_{t_1}$, so $t_2 \in \operatorname{cl}(t_1)$, and $\partial_2$ is continuous, because $t_2 \notin \hat F^p(x, t_1)$ (Proposition 9.8.21, part 2, Proposition 9.8.22, part 1, and Lemma 9.11.11, part 1; Example 9.55.1).

So a datum where (I) fails must come from a new mechanism. Its element $t_1$ has $\operatorname{dist}(t_1, S_L) \le C$, by Lemma 9.11.12, part 2, and Proposition 9.16.10, part 1, while the construction of Proposition 9.5.11 pushes $t$ into $\operatorname{cl}(u)$ through Krasner approximants with $\nu(t - a_n) \to \infty$.

**Theorem 9.25.39 (the closure of $S_L$ under AFG_2).** Let $F$ be data of T5-R with AFG_2, and let $C$ be a constant for $\partial_1$. Then:

1. $(x, t_1, t_2)$ is a $p$-basis of $\hat F$.
2. $L = L^p(x, t_2)$, $S_L = S_L^p(x, t_2)$ and $\Lambda = \Lambda^p(x, t_2)$.
3. $\Lambda \cap \hat F^p = \Lambda^p$. So each $w \in \hat F$ with $w^p \in \Lambda$ lies in $\Lambda$.
4. $\Lambda$ is relatively algebraically closed in $\hat F$, $(x, t_2)$ is a $p$-basis of $\Lambda$, and $\hat F/\Lambda$ is separable: $\Lambda$ and $\hat F^p$ are linearly disjoint over $\Lambda^p$.
5. $\Lambda \cap F^h = A(U)$.
6. $t_1$ is transcendental over $\Lambda$, and $\operatorname{dist}(t_1, \Lambda) \le C$.

Status: a result of this project. It comes from the research notes on AFG_2, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Since $k$ is perfect, $F = F^p(x, t_1, t_2)$. The field $\hat F^p$ is complete, since Frobenius is a bijection $\hat F \to \hat F^p$ with $\nu(y^p) = p\nu(y)$. The field $\hat F^p(x, t_1, t_2)$ is a finite extension of $\hat F^p$, so it is complete, hence closed in $\hat F$. It contains the dense subfield $F$, so $\hat F = \hat F^p(x, t_1, t_2)$. The $p$-degree is $m + 2$ by Lemma 9.11.11, part 2, so these $m + 2$ generators form a $p$-basis.

(2) Since $k$ is perfect, $U = U^p(x, t_2)$. As in part 1, $L^p(x, t_2)$ is complete and contains $U$, so it contains $L$. The other inclusion is clear, so $L = L^p(x, t_2)$. Let $s \in S_L$, and put $M = L(s)$, which is finite and separable over $L$. Then $M/M^pL$ is separable and purely inseparable, so $M = M^pL$. Hence $s \in S_L^pL = S_L^pL^p(x, t_2) = S_L^p(x, t_2)$, since $L \subseteq S_L$. The other inclusion is clear. Finally $\Lambda^p(x, t_2)$ is complete as in part 1, and it contains $S_L$, so it contains $\Lambda$. The other inclusion is clear.

(3) Let $z = w^p \in \Lambda \cap \hat F^p$. By part 2, $z = \sum_{a, l}c_{a,l}^px^at_2^l$ with $c_{a,l} \in \Lambda$ and $0 \le a_i, l \le p - 1$. Then $\sum_{a,l}c_{a,l}^px^at_2^l - w^p \cdot 1 = 0$ is a linear relation over $\hat F^p$ among distinct monomials in the $p$-basis of part 1. So $c_{a,l} = 0$ for $(a, l) \ne (0, 0)$, and $w^p = c_{0,0}^p$. Frobenius is injective, so $w = c_{0,0} \in \Lambda$.

(4) Let $y \in \hat F$ be algebraic over $\Lambda$. Some $y^{p^e}$ is separable algebraic over $\Lambda$, so it lies in $\Lambda$ by Lemma 9.16.9. Part 3, applied $e$ times, gives $y \in \Lambda$. By part 2, $(x, t_2)$ $p$-generates $\Lambda$ over $\Lambda^p$. It is $p$-independent in $\Lambda$, since by part 1 it is $p$-independent over $\hat F^p \supseteq \Lambda^p$. The monomials $x^at_2^l$ form a $\Lambda^p$-basis of $\Lambda$, and they stay independent over $\hat F^p$, which is the linear disjointness.

(5) $A(U) \subseteq S_L \subseteq \Lambda$ by Theorem 9.16.2, part 2, and $A(U) \subseteq F^h$. Conversely, let $y \in \Lambda \cap F^h$, and suppose that $y$ is transcendental over $U$. The field $F^h$ has transcendence degree $2$ over $K_0$, so $t_1$ is algebraic over $U(y) \subseteq \Lambda$. By part 4, $t_1 \in \Lambda$. But the continuous extension $D$ of $\partial_1$ vanishes on $\Lambda$ (Proposition 9.16.10, part 1), while $D(t_1) = 1$. This is a contradiction. So $y$ is algebraic over $U$, and $y \in U^{ac} \cap F^h = A(U)$.

(6) $t_1 \notin \Lambda$ by the derivation argument of part 5, so $t_1$ is transcendental over $\Lambda$ by part 4. The bound is Proposition 9.16.10, part 1. $\square$

**Remark 9.25.40 (the shape of a failure of FIN under AFG_2).** Part 5 of Theorem 9.25.39 removes, under AFG_2, the case left open by Proposition 9.16.10, part 3: that $\Lambda \cap F^h$ contains an element $y$ transcendental over $U$ with $t_1$ inseparable over $U(y)$. On (O2), part 5 is Lemma 9.19.15. The proof here uses the $p$-basis instead of $\delta^{ac} < \infty$, so it holds also on the AFG_2 part of (O1-W) and its mirror, and for data with AFG_2 outside (O). Combine this with Theorem 9.16.8, which is relative to [Du22]. If (I) fails for $F$, then $\Lambda$ is a closed subfield of $\hat F$ with these properties: it is transcendental over $L$ and relatively algebraically closed in $\hat F$, with the $p$-basis $(x, t_2)$; it contains $S_L$ as a dense subset; it lies in the subfield $M_0 = \hat F^p \cdot L$ with $[\hat F:M_0] = p$ (Proposition 9.16.10, part 2); it meets $F^h$ only in $A(U)$; and $t_1$ lies within distance $C$ of it. None of these properties contradicts another. In particular $\Lambda = \Lambda^p(x, t_2)$ and $M_0 = \hat F^p(x, t_2)$ have the same shape, so the $p$-structure gives no contradiction. This matches Remark 9.19.16(c).

Status: a remark. The referee report on the research notes on AFG_2 asked for the wording "subfield $M_0$ with $[\hat F:M_0] = p$", which we use.

**Question 9.25.41 (one immediate transcendental extension).** Let $u \in \mathbb{M}$ be transcendental over $K_0$ with $K_0(u)/K_0$ immediate, and put $U = k(x, u)$. Is there $t \in \mathbb{M}$, transcendental over $U$, with the following four properties?

1. $U(t)/U$ is immediate.
2. $[\operatorname{IC}(U(t)/U):h(U)] = \infty$, where $\operatorname{IC}(U(t)/U) = U^{ac} \cap h(U(t))$.
3. The derivation $d/dt$ of $U(t)$ over $U$ is continuous.
4. The derivation $d/du$ of $U(t)$ over $K_0(t)$ is continuous.

Status: open.

By Proposition 9.16.24, part 1, a positive answer for $u$ needs (IT') for $h(U)$. The hypothesis $\operatorname{dist}(u, K_0) < \infty$ of that proposition holds by property 4, as the proof of Theorem 9.25.42 shows. By Proposition 9.25.38, such an element $t$ is not in the closure of the elements of the completion of $U(t)$ that are separable algebraic over $L_u$; in particular $t \notin L_u$.

**Theorem 9.25.42 (the reduction of (I)).**

1. (I) holds for every datum of T5-R if and only if Question 9.25.41 has a negative answer for every $u$.
2. (I) holds for every $F$ in (O) if and only if FIN holds at both bases for every $F$ in (O2), and for every $F$ that, possibly after the swap, lies in (O1-W) with $\partial_1$ and $\partial_2$ continuous.
3. (I) holds for every $F$ in (O2) if and only if FIN holds at $E$ and at $U$ for every $F$ in (O2), if and only if FIN holds at $U$ for every $F$ in (O2). This is Question 9.18.21, part 1, and the statement (FIN-rigid) of Remark 9.19.16.
4. Assume that no field of (O) has $\delta(F) = 2$. Then FIN holds at both bases for every $F$ in (O) if and only if AFG_2 holds for every $F$ in (O) and (I) holds for every $F$ in (O). Without this assumption part 4 is open (Section 9.104).

Status: a result of this project. Part 4 needs no outside input. Its old form had no assumption on $\delta$, and it was relative to [KT18, Lemma 2.4] through Corollary 9.15.18, part 3. Corollary 9.15.18 holds at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). At $\delta = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that its proof used. The last form in part 3 rests on Proposition 9.19.10, which no longer needs [Ax70], so it does not use [Ax70]. It comes from the research notes on AFG_2, and the referee report on them checked it, after a repair, which we apply: part 3 is an equivalence of classes, and we say "for every $F$ in (O2)" on both sides. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Suppose that (I) fails for some datum. By Corollary 9.25.35, (I_U) fails for some datum $F$ with AFG_2. Put $u = t_2$ and $t = t_1$. Then $U = k(x, t_2)$, and $K_0(u)/K_0$ and $U(t) = F$ are immediate (Lemma 9.1.2, parts 2 and 4). Also $h(U(t)) = F^h$, so $\operatorname{IC}(U(t)/U) = A(U)$, and property 2 is the failure of FIN. Properties 3 and 4 are AFG_2. So the answer to Question 9.25.41 for this $u$ is positive. Conversely, let $u$ and $t$ answer Question 9.25.41 positively. Put $t_1 = t$, $t_2 = u$ and $F = K_0(t, u)$. The extension $F/K_0$ is immediate, since $F/U$ and $U/K_0$ are, so $E = K_0(t)$ is immediate over $K_0$ and $F$ is immediate over $E$. The element $t$ is transcendental over $K_0$, and $u$ is transcendental over $E$, since $F$ has transcendence degree $2$ over $K_0$. Let $C_2$ be a constant for $d/du$, by property 4 and Lemma 9.11.2, part 1. For $c \in E$ we get $\nu(u - c) \le C_2$ as in the proof of Lemma 9.25.34, so $\lambda_2 \le C_2 < \infty$. This gives data of T5-R with the base $U = k(x, t_2)$, with $\partial_1 = d/dt$ and $\partial_2 = d/du$ continuous, and with $[A(U):N(U)] = \infty$. So (I) fails for $F$. The same estimate with $c \in K_0$ gives $\operatorname{dist}(u, K_0) \le C_2$.

(2) Let $F$ lie in (O) with AFG_2. Then $[\hat F:\hat F^p] = p^{m+2}$ (Lemma 9.11.11, part 2), and by Corollary 9.12.3, part 4, $F$ lies in (O2), or after the swap in (O1-W) with both derivations continuous. Conversely, the fields of (O2) satisfy AFG_2 by Corollary 9.12.3, part 1, and the second class satisfies it by definition. So (I) on (O) is FIN at both bases on the union of these classes.

(3) The fields of (O2) satisfy AFG_2 (Corollary 9.12.3, part 1), so (I) for every $F$ in (O2) is FIN at both bases for every $F$ in (O2). By Theorem 9.11.10, part 3, as used in the proof of Corollary 9.19.6, the swapped data $(x, t_2, t_1)$ of a field of (O2) lie in (O2). Their base of side 2 is $E$, and $F^h$ does not change. So FIN at $U$ for every $F$ in (O2) gives FIN at $E$ for every $F$ in (O2). The identification with (FIN-rigid) is the last paragraph of Remark 9.19.16, which rests on Proposition 9.19.10.

(4) Let FIN hold at both bases for every $F$ in (O). By the assumption, each $F$ in (O) has $\delta(F) \le 1$. So AFG_2 holds for $F$, by the argument after Definition 9.25.32, and (I) holds on (O) trivially. The converse is clear. $\square$

**Remark 9.25.43 (Question 9.25.41 is not easier than (IT')).** Question 9.25.41 concerns one immediate transcendental extension $U(t)/U$ of a valued function field $U$ of rank one, together with two continuity conditions. Let $\operatorname{dist}(u, K_0) < \infty$. By Proposition 9.16.24, part 2, (IT') for $h(U)$ gives an element $t$ with properties 1 and 2. By part 1 of that proposition, an element $t$ with properties 1 and 2 for which $K_0(t, u)$, with the data $(x, t, u)$, are data of T5-R gives (IT') for $h(U)$. So a positive answer to Question 9.25.41 for some $u$ would prove (IT') for $h(k(x, u))$. This is open: no infinite chain of this kind is known for a field $h(k(x, u))$ with value group $\mathbb{Z}^m$, and only one step of such a chain is known (Propositions 9.5.5, part 2, and 9.16.17, and Question 9.7.4, part 2, which asks for one step). A negative answer for every $u$ would follow from the absence of (IT') for every $h(k(x, u))$, but it asks for less, since it may use properties 3 and 4. So Question 9.25.41 is a precise open question, but it is not an easier form of the questions of Section 9.16.

Status: a remark.

What each answer means for (O2). A proof of (I) for every $F$ in (O2), which by Theorem 9.25.42, part 3, is Question 9.18.21, part 1, would prove statement (a) of Corollary 9.19.6. Then M on (O2), that is, the emptiness of (O2) (Remark 9.19.1), would reduce to statement (b) of Corollary 9.19.6. On (O2) the hypothesis AFG_2 adds nothing, since it holds there automatically (Corollary 9.12.3, part 1). A refutation of (I) inside (O2) would give a field of (O2), and by Remark 9.19.1 M fails there, so T5-R would be false at that field. A refutation inside the AFG_2 part of (O1-W) or its mirror would show that this part of (O) is not empty. Since Remark 9.19.1 is only available for cell 4 with $\tau(F) = 2$, we do not claim that T5-R would then fail. A refutation outside (O) would give (IT') for some $h(k(x, u))$ by Proposition 9.16.24, part 1, through a mechanism other than that of Proposition 9.5.11, by Proposition 9.25.38. It would say nothing about (O2). On (O2), the new content of Part D is Theorem 9.25.39, which recovers Lemma 9.19.15 by a different proof and adds that $\Lambda$ is relatively algebraically closed in $\hat F$ with the $p$-basis $(x, t_2)$ and that $\hat F/\Lambda$ is separable.

### What stays open

Several questions stay open. We do not know the type of the gap step of Theorem 9.25.11 on (O2), and we have no formulation of it that does not pass through the chain of Proposition 9.19.11. Lemmas 9.25.15 and 9.25.16 give a bound for $D_2$ on $U^r$, but not on the field $L'$ of the gap step, so the derivation test does not apply there. Statements (a) and (b) of Corollary 9.19.6 are open. So are Question 9.23.11 on embeddings into $H$, the implication (I) (Theorem 9.25.42 and Question 9.25.41), and Question 9.25.26 in the one case that Corollary 9.4.12 leaves, in which $\nu(V - K)$ might have a largest element and $h(K(V))/K$ is not immediate. This case does not occur inside the data of Target T5.

### Exercises

1. In Lemma 9.25.4, show that $\theta^{p^2} - \theta = a + a^p$. *Hint:* apply $y \mapsto y^p$ to $\theta^p = \theta + a$.
2. Let $L(\theta)/L$ be an Artin-Schreier extension with $\wp(\theta) = a$, let $c \in L$ and $j \in \mathbb{F}_p^\times$. Show that $\wp(j\theta + c) = ja + \wp(c)$, and conclude that $j\theta + c$ is again an Artin-Schreier generator with the same distance. *Hint:* $j^p = j$, and $\wp$ is additive.
3. Let $m = 1$ and $U = k(x_1, t_2)$. Show that $U^{1/p} = U(x_1^{1/p}, t_2^{1/p})$ and $[U^{1/p}:U] = p^2$, and compare with Remark 9.25.10. *Hint:* $k$ is perfect, and $\{x_1, t_2\}$ is a separating transcendence basis of $U/k$.
4. Let $M/L$ be a finite separable extension of fields of characteristic $p$. Show that $M = M^pL$. *Hint:* $M/M^pL$ is separable and purely inseparable.
5. Let $D$ be a derivation of a valued field $F$ with $\nu(Dy) \ge \nu(y) - C$ for each $y \in F$, and let $t \in F$ with $Dt = 1$. Show that $\nu(t - c) \le C$ for each $c$ in the kernel of $D$. *Hint:* $D(t - c) = 1$.
6. Let $D$ be a derivation of a complete valued field $\hat F$ with $\nu(Dy) \ge \nu(y) - C$, and let $D$ vanish on a subfield $L$. Show that $D$ vanishes on the closure of $L$. *Hint:* $\nu(Dy) = \nu(D(y - c)) \ge \nu(y - c) - C$ for $c \in L$.
7. In Theorem 9.25.39, deduce from part 1 alone that $(x, t_2)$ is $p$-independent in $\Lambda$. *Hint:* a relation over $\Lambda^p$ is a relation over $\hat F^p$.

### What this section does not prove

- It does not decide whether the gap step of Theorem 9.25.11 is dependent or independent on (O2), and it gives no chain-free formulation of this question.
- It does not prove statement (a) or statement (b) of Corollary 9.19.6, so it does not prove M on (O2).
- It does not decide Question 9.23.11. Theorem 9.25.30 is a criterion, not an answer.
- It does not decide Question 9.25.26 in the case where $\nu(V - K)$ might have a largest element and $h(K(V))/K$ is not immediate, and the parts of Remark 9.25.27 are not refereed.
- It does not prove or refute the implication (I), and it does not answer Question 9.25.41. For a single datum it does not prove that FIN at $U$ and FIN at $E$ agree under AFG_2.
- It does not prove (IT') for any field $h(k(x, u))$ with value group $\mathbb{Z}^m$.

### The next step

The question of Section 9.23 now has an exact form. On (O2) with a gap at $U$, the gap step over $U^r$ is independent or dependent according to the sign of $d'$ in Theorem 9.25.11, and the two answers give the different pictures of Proposition 9.25.19. The model of Proposition 9.25.17 shows that both answers occur for one Artin-Schreier step over $U^h$, and Example 9.25.14 shows a dependent gap on side 1 of $F_*$. The next target is a bound $\nu(D_2y) \ge \nu(y) - C'$ on the field $L'$ of the gap step, or on $A \cdot U^r$, for a field of (O2). With such a bound, Lemma 9.25.15 would show that the gap step is dependent whenever its inequality on $\nu(Da)$ holds. On the side of statement (b), Remark 9.25.27 suggests that the first branch of Corollary 9.19.4 is empty on cell 4. So the good pair branch, with a first coordinate whose henselization is neither $E^h$ nor $U^h$, is the one to study.

### Status

- Lemma 9.25.2, Proposition 9.25.5 and Lemma 9.25.21 are standard. Proposition 9.25.22 is standard in substance. We give the proofs.
- All other lemmas, propositions, corollaries, theorems and examples of this section are results of this project. They come from the round 19 research notes and from the research notes on AFG_2, and the referee reports on these notes checked them, with the repairs stated in their status lines. Examples 9.25.18 and 9.25.25 come from the referee report on the round 19 research notes. Their proofs in this section have not had an outside reading.
- No statement of this section uses [Ax70]. Theorem 9.25.11, Remark 9.25.12, Proposition 9.25.19, parts 2 and 3, Proposition 9.25.36, part 3, and the last form in Theorem 9.25.42, part 3, were relative to [Ax70, p. 417] through Theorems 9.17.10 and 9.17.12 and Propositions 9.19.10 and 9.19.11, which now have proofs without [Ax70]. Theorem 9.25.42, part 4, and the converse of (I) on (O) after Definition 9.25.32 were relative to [KT18, Lemma 2.4]. They now hold where $\delta \le 1$, with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). At $\delta = 2$ they are open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that their old proofs used. Remark 9.25.40 uses Theorem 9.16.8, which is relative to [Du22, Theorem 6.2].
- Remark 9.25.27 is not refereed.
- Questions 9.25.26 and 9.25.41 are open.
- This section does not edit Remark 9.18.12, Remark 9.19.16 or Remark 9.23.14.
- No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

Part A applies Kuhlmann's classification of Artin-Schreier defect extensions [Kuh10b], with the corrections of [Kuh18], to the steps of the FIN chain of Section 9.19. In rank one, the dependent and independent defects are told apart by the distance (Definition 9.25.3 and Lemma 9.25.4). The new points are the exact affine law for the gap step over $U^r$ (Theorem 9.25.11), the dependent gap of $F_*$ on side 1 (Example 9.25.14), and the model of Proposition 9.25.17, in which both types occur. The model overlaps Proposition 3.23.20. Part B uses Kaplansky's pseudo Cauchy sequences [Kap42]. Lemma 9.25.21 and Proposition 9.25.22 restate Lemma 9.6.1 and Theorem 9.4.10, part A4, in that language, and Corollary 9.4.12 answers Question 9.25.26 outside one corner. Part C uses the Hahn field $H$ of Section 9.23, with the defectlessness of $K_0^h$ [Kuh10, Theorem 1.1] through Proposition 9.23.10, and the tame extensions and absolute ramification fields of [EP] and [Kuh-book]. Part D studies the second level grading AFG_2 of Section 9.24 through its derivation form, Lemma 9.11.11. It uses $p$-bases of complete fields, Corollary 9.15.18 at $\delta = 1$ through Section 9.103, and the Baire form of FIN of Theorem 9.16.8, which rests on [Du22].

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used the Theorem on p. 417 through Theorems 9.17.10 and 9.17.12 and Propositions 9.19.10 and 9.19.11, in Theorem 9.25.11, Remark 9.25.12, Proposition 9.25.19, Proposition 9.25.36, part 3, and Theorem 9.25.42, part 3. These results now have proofs without it.
- [Du22] A. Dutta, On the implicit constant fields and key polynomials for valuation algebraic extensions, J. Commut. Algebra 14 (2022), arXiv 2111.14344. Used: Theorem 6.2, through Theorem 9.16.8, in Remark 9.25.40.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Section 5.2, tame extensions and the absolute ramification field, for the field $U^r$ in Part A.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their types, through the facts (K0) to (K5) of Section 9.23, in Part B and Part C.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used. Earlier versions used Lemma 2.4, through Corollaries 9.15.18 and 9.16.4, after Definition 9.25.32 and in Theorem 9.25.42, part 4. These statements now hold where $\delta \le 1$ through Section 9.103, and they are open at $\delta = 2$. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Proposition 9.23.10, in Part C.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: dependent and independent defects (Section 4, (4.1) and (4.2)), Lemma 4.1, Proposition 4.2 and the statement after it, Lemma 2.14 and Corollary 2.30, in Definition 9.25.3, Proposition 9.25.5 and Proposition 9.25.6.
- [Kuh18] F.-V. Kuhlmann, Correction and notes to the paper "A classification of Artin-Schreier defect extensions and characterizations of defectless fields", Illinois J. Math. 63 (2019), 463-468, arXiv 1812.01836. Used: to confirm that the facts of [Kuh10b] used here are not affected.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the defect, the fundamental equality, tame extensions and the absolute ramification field.
