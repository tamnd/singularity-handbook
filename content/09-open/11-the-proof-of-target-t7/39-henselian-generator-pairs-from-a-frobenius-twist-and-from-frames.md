---
title: Henselian generator pairs from a Frobenius twist and from frames
nodes: []
sources: [Kuh-book, KK09, Ful93, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Henselian generator pairs from a Frobenius twist and from frames

Problem 11.37.9 asks if each Artin-Schreier defect step $F = K(\theta)$, $\wp(\theta) = f$, over a T5 field $K$ with $m = 2$ has a henselian generator pair: an element $y \in K$ and a representative $f'$ of the step with $K \subseteq h(K_0(y, f'))$ (Definition 11.37.1). This section does not answer the question in general. It answers it for each fixed partner $y$ that has a good second generator. Its results are of two kinds.

The first kind works inside $K$. Fix a presentation $K = K_0(y, t)$ with $\lambda = \operatorname{dist}(t, K_0(y)) < \infty$. We expand each element $g$ of $K$ at $t$ as a power series $T(g) = g(t + Z)$ and attach to the coefficient of $Z^i$ the weight $\tau_i(g)$, the value of the coefficient plus $i\lambda$. Proposition 11.39.4 shows that the root count $n_\lambda$ of Theorem 11.37.3 is the largest index of least weight, also for rational representatives, under a mild condition (T0) on the poles. Theorem 11.39.5 is the main tool of this kind. Let $M_2$ be the least weight at an index $i \ge 2$. If $M_2 > \min(\tau_1, 0)$, then the representative $f'$ or its *Frobenius twist* $ct + (f' - ct)^p = f' + \wp(f' - ct)$, for a suitable $c \in K_0$, gives a henselian generator pair with the partner $y$. Proposition 11.39.6 shows that the twist cannot do more: if $M_2 \le \min(\tau_1, 0)$, then no twist passes the test, and the twists of the twists do not either. Corollary 11.39.7 draws three consequences. Each step whose class $f + \wp(K)$ meets $K_0(y)$ for a presentation has a henselian generator pair, so the hypothesis on Problem 3.50.20 in the remarks after Problems 11.34.10 and 11.37.9 can be removed. Each member of the family of Example 11.37.5 with $\nu(\kappa) + p\lambda > 0$ has a henselian generator pair, also the members with $b = 0$. And condition (v) of Problem 11.37.9 implies condition (iii) of Problem 11.34.10.

The second kind works over the henselization. Assume that $t$ is a t-element over $K_0(y)$ (Definition 9.26.2). Then $(h(K_0(y)), h(K), t)$ is a frame in the sense of Definition 9.32.1, and the frame supremum $D$ of the class $f + \wp(h(K))$ decides the question for the partner $y$. Theorem 11.39.10 shows: a henselian generator pair with the partner $y$ exists if and only if the class contains a t-coordinate of $h(K)$ over $h(K_0(y))$, and Chapter 9 decides this through the value of $D$ and its attainment (Proposition 9.32.3, Corollary 9.52.5 and Corollary 9.68.2). Corollary 11.39.11 reads this for the two kinds of defect of Kuhlmann. For an independent step $D$ is $0$ or $\infty$, and for $\lambda \notin \Gamma$ the answer is yes exactly when the class meets $h(K_0(y))$. Example 11.39.12 shows that the answer for a fixed partner can be no: in the steps of Theorems 9.28.23 and 9.28.51 no representative works with the partner $t_1$, and the partner $t_2$ works.

We do not construct a step with no henselian generator pair at all, and we do not prove that every step has one. Problem 11.39.13 states what stays open in its smallest form. We are honest about the value. We do not know a step that satisfies the conditions (i) to (vi) of Problem 11.37.9, so we do not know if the new results reach a step that Sections 11.34 and 11.37 do not reach. The results of this section are about the method. Local uniformization is not known in general for the pairs of $\mathcal{C}(4, k)$. It is known in the complete case [KK09, Theorem 1.5], and the defect steps of this section are not in the complete case over $k(x)$.

### The setting

We keep the setting of Sections 11.34 and 11.37. So $K = k(x, t_1, t_2)$ is a T5 field with $m = 2$, $K_0 = k(x)$, the value group $\Gamma \cong \mathbb{Z}^2$ is a dense subgroup of $\mathbb{R}$, and $F = K(\theta)$ with $\wp(\theta) = f \in K$ is in case 3 (defect) of Proposition 3.50.12. A *representative* is $f' = f + \wp(a)$ with $a \in K$. A *presentation* is a pair $y, t \in K$ with $K = K_0(y, t)$. For a presentation, $y$ and $t$ are algebraically independent over $K_0$, because $K$ has the transcendence degree $2$ over $K_0$, so $K = K_0(y)(t)$ is a rational function field in $t$ over $K_0(y)$. We put $\lambda = \operatorname{dist}(t, K_0(y))$. We use $h(L)$, $\bar\Omega$, $\nu$, $\operatorname{dist}$, $B^{ac}$, the Hasse derivatives $G^{[i]}$ and the root count $n_\lambda(G)$ as in Section 11.37. We write $N = h(K)$, and for a presentation we write $B = h(K_0(y))$. A defect class, the frame supremum $D_B$, polynomial representatives and polynomial maximizers are as in Lemma 9.28.1 and Definition 9.32.1. For a class over $N$ we write $[g]_N = g + \wp(N)$.

The results of Chapter 9 that we cite are stated inside the field $\tilde\Omega$ of Section 9.26, an algebraic closure of the completion $\hat K$ of the T5 field with the data $(x, t_1, t_2)$, and here this field is $K$. They also hold inside $\bar\Omega$. The completion $\hat K$ is henselian, because its valuation has rank one, so by fact (a) of Section 3.45 there is a valued embedding of $N = h(K)$ into $\hat K$ over $K$. The field $\bar\Omega$ is algebraic over $N$, so this embedding extends to an embedding of $\bar\Omega$ into $\tilde\Omega$. The valuation of $\tilde\Omega$ restricted to the image extends the valuation of the henselian field $N$, so by fact (b) the embedding keeps $\nu$. It maps algebraic closures onto algebraic closures and keeps the distances, so it keeps t-elements, t-coordinates, frames and frame suprema.

### The Taylor map of a presentation

**Lemma 11.39.1 (the Taylor map).** Let $K = K_0(y, t)$ be a presentation. For $g = P(t)/Q(t) \in K$ with $P, Q \in K_0(y)[X]$ and $Q \ne 0$ put
$$T(g) = P(t + Z)\,Q(t + Z)^{-1} = \sum_{i \ge 0}D^{[i]}g\,Z^i \in K[[Z]], \qquad \Delta T(g) = T(g) - g.$$

1. $T(g)$ does not depend on the choice of $P$ and $Q$, $D^{[0]}g = g$, and $D^{[i]}P(t) = P^{[i]}(t)$ for a polynomial $P$. The map $T \colon K \to K[[Z]]$ is a homomorphism of rings, it is the identity on $K_0(y)$, $T(t) = t + Z$, and $T(g^p) = T(g)^p$.
2. $\Delta T(g) = 0$ if and only if $g \in K_0(y)$.
3. Let $r = P(t)/Q(t)$ with coprime $P, Q$, and let $G = P - rQ$ be the polynomial of Theorem 11.37.3. Then $G(t + Z) = Q(t + Z)\,\Delta T(r)$ in $K[[Z]]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is elementary. The identity of part 3 was checked by a computer with sympy (see the Status section).

*Proof.* (1) The map $K_0(y)[X] \to K[[Z]]$, $P \mapsto P(t + Z)$, is a homomorphism of rings. The constant term of $Q(t + Z)$ is $Q(t)$, and $Q(t) \ne 0$ for $Q \ne 0$, because $t$ is transcendental over $K_0(y)$. So $Q(t + Z)$ is a unit of $K[[Z]]$. The map $X \mapsto t$ is an isomorphism of $K_0(y)(X)$ onto $K$, so the homomorphism extends in a unique way to $K$, and this extension is $T$. In particular $T(g)$ does not depend on $P$ and $Q$. The constant term of $T(g)$ is $P(t)/Q(t) = g$. The expansion $P(t + Z) = \sum_iP^{[i]}(t)Z^i$ is the definition of the Hasse derivatives. A ring homomorphism keeps $p$-th powers, and $T(b) = b$ for $b \in K_0(y)$, because $b$ is a constant polynomial.

(2) If $g \in K_0(y)$, then $T(g) = g$. Conversely, let $\Delta T(g) = 0$, and write $g = P(t)/Q(t)$. Then $P(t + Z) = g\,Q(t + Z)$, so the polynomial $P - gQ \in K[X]$ vanishes at $t + Z$. The substitution $X \mapsto t + Z$ is injective on $K[X]$, so $P = gQ$ as polynomials, and a nonzero coefficient of $Q$ gives $g \in K_0(y)$.

(3) We have $G(t + Z) = P(t + Z) - rQ(t + Z) = Q(t + Z)\big(T(r) - r\big)$. $\square$

The coefficient $D^{[1]}g$ is the derivative $dg/dt$ of $K = K_0(y)(t)$ over $K_0(y)$, and part 3 at the index $1$ is Proposition 11.37.4, part 1. Parts 1 and 2 give the identity that the twist uses: for $c \in K_0(y)$,
$$\Delta T\big(ct + (g - ct)^p\big) = cZ + \big(\Delta T(g) - cZ\big)^p. \qquad (\mathrm{Tw})$$
Indeed $T(ct) = ct + cZ$, and $T\big((g - ct)^p\big) = T(g - ct)^p = \big(g - ct + \Delta T(g) - cZ\big)^p = (g - ct)^p + (\Delta T(g) - cZ)^p$, because the $p$-th power is additive in characteristic $p$.

**Definition 11.39.2 (weights and the condition (T0)).** Let $\lambda \in \mathbb{R}$.

1. For $A = \sum_ia_iZ^i \in \bar\Omega[[Z]]$ the *weight* at the index $i$ is $w_i(A) = \nu(a_i) + i\lambda$, with $w_i(A) = \infty$ if $a_i = 0$. We write $\mathcal{W}_\lambda$ for the set of the nonzero series $A$ such that for each real number $C$ only finitely many indices $i$ have $w_i(A) \le C$. For $A \in \mathcal{W}_\lambda$ the least weight $m(A) = \min_iw_i(A)$ exists, and $N(A)$ is the largest index $i$ with $w_i(A) = m(A)$, the *dominant index* of $A$.
2. Let $K = K_0(y, t)$ be a presentation with $\lambda < \infty$, and let $g \in K$. The *Taylor weights* of $g$ are $\tau_i(g) = w_i(T(g)) = \nu(D^{[i]}g) + i\lambda$ for $i \ge 1$. If $T(g) \in \mathcal{W}_\lambda$, we put $M_2(g) = \min_{i \ge 2}\tau_i(g)$, with $M_2(g) = \infty$ if $D^{[i]}g = 0$ for each $i \ge 2$.
3. Write $g = P(t)/Q(t)$ with coprime $P, Q \in K_0(y)[X]$. The element $g$ satisfies (T0) if $\nu(t - \beta) < \lambda$ for each root $\beta \in \bar\Omega$ of $Q$.

This statement is not in Lean.

Condition (T0) holds if $g$ is a polynomial in $t$ over $K_0(y)$, because then $Q$ is constant. It holds for each $g \in K$ if $t$ is a t-element over $K_0(y)$: a root $\beta$ of $Q$ is algebraic over $K_0(y)$, and the algebraic point test gives $\nu(t - \beta) < \lambda$. Exercise 3 shows that the weights of $T(g)$ can tend to $-\infty$ if (T0) fails.

**Lemma 11.39.3 (products of weighted series).** Let $A, B \in \mathcal{W}_\lambda$. Then $AB \in \mathcal{W}_\lambda$, $m(AB) = m(A) + m(B)$ and $N(AB) = N(A) + N(B)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is the usual additivity of Newton polygons, and the proof is elementary. It was checked by a computer with sympy on random series (see the Status section).

*Proof.* Write $A = \sum a_iZ^i$ and $B = \sum b_jZ^j$. The coefficient of $Z^n$ in $AB$ is the finite sum $\sum_{i + j = n}a_ib_j$, and the term $a_ib_j$ has the weight $\nu(a_ib_j) + n\lambda = w_i(A) + w_j(B)$. So $w_n(AB) \ge \min_{i + j = n}(w_i(A) + w_j(B)) \ge m(A) + m(B)$.

Let $C$ be a real number. A pair $(i, j)$ with $w_i(A) + w_j(B) \le C$ has $w_i(A) \le C - m(B)$ and $w_j(B) \le C - m(A)$, so there are only finitely many such pairs. For $n$ larger than each $i + j$ of these pairs, each term of the coefficient of $Z^n$ has a weight larger than $C$, so $w_n(AB) > C$. So $AB \in \mathcal{W}_\lambda$, once we know that $AB \ne 0$, and this follows from the next step.

Put $n_A = N(A)$ and $n_B = N(B)$. Let $i + j = n_A + n_B$ with $(i, j) \ne (n_A, n_B)$. Then $i > n_A$ or $j > n_B$, so $w_i(A) > m(A)$ or $w_j(B) > m(B)$, and the term $a_ib_j$ has a weight larger than $m(A) + m(B)$. The term $a_{n_A}b_{n_B}$ has the weight $m(A) + m(B)$. So the coefficient of $Z^{n_A + n_B}$ has the weight $m(A) + m(B)$. Let $n > n_A + n_B$ and $i + j = n$. Then again $i > n_A$ or $j > n_B$, so each term has a weight larger than $m(A) + m(B)$, and so does the coefficient. So $m(AB) = m(A) + m(B)$, and $N(AB) = n_A + n_B$. $\square$

**Proposition 11.39.4 (the root count is a dominant index).** Let $K = K_0(y, t)$ be a presentation with $\lambda < \infty$. Let $r = P(t)/Q(t) \in K \setminus K_0(y)$ with coprime $P, Q \in K_0(y)[X]$, let $G = P - rQ$, and assume that $r$ satisfies (T0).

1. $Q(t + Z)^{-1} \in \mathcal{W}_\lambda$, with the dominant index $0$ and the least weight $-\nu(Q(t))$.
2. $\Delta T(r) \in \mathcal{W}_\lambda$, and $n_\lambda(G) = N(\Delta T(r))$. So the weights $\tau_i(r)$ tend to $\infty$, and $M_2(r)$ exists.
3. In particular, $n_\lambda(G) = 1$ if and only if $\tau_1(r) < \tau_i(r)$ for each $i \ge 2$. Then $K \subseteq h(K_0(y, r))$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.37.3 and Proposition 11.37.4, results of this project. The proof is elementary. The equality of part 2 was checked by a computer with sympy on random examples (see the Status section).

*Proof.* (1) Write $Q = q\prod_s(X - \beta_s)$ with $q \in K_0(y)^\times$ and the roots $\beta_s \in \bar\Omega$, repeated with multiplicity. Each $\beta_s$ is algebraic over $K_0(y)$, so $t \ne \beta_s$, and
$$Q(t + Z) = Q(t)\prod_s\Big(1 + \frac{Z}{t - \beta_s}\Big).$$
Put $\rho_s = \nu(t - \beta_s)$, so $\rho_s < \lambda$ by (T0). The inverse of $1 + Z/(t - \beta_s)$ is $\sum_{k \ge 0}(-1)^k(t - \beta_s)^{-k}Z^k$, with the weights $k(\lambda - \rho_s)$. They tend to $\infty$, the weight at $0$ is $0$, and each other weight is positive. So this inverse lies in $\mathcal{W}_\lambda$ with the dominant index $0$ and the least weight $0$. The constant $Q(t)^{-1}$ has the dominant index $0$ and the least weight $-\nu(Q(t))$. Lemma 11.39.3 gives part 1.

(2) The polynomial $G$ is not $0$ (Theorem 11.37.3, part 1), so $G(t + Z) = \sum_ic_iZ^i$ is a nonzero polynomial in $Z$, and it lies in $\mathcal{W}_\lambda$. Its constant term is $c_0 = 0$. By Proposition 11.37.4, part 2, its dominant index is $n_\lambda(G)$. By Lemma 11.39.1, part 3, $\Delta T(r) = G(t + Z)\,Q(t + Z)^{-1}$. Lemma 11.39.3 and part 1 give $\Delta T(r) \in \mathcal{W}_\lambda$ and $N(\Delta T(r)) = n_\lambda(G) + 0$. The weights of $\Delta T(r)$ at the indices $i \ge 1$ are the numbers $\tau_i(r)$.

(3) The constant term of $\Delta T(r)$ is $0$, so $N(\Delta T(r)) = 1$ means that the index $1$ is the only index of least weight. The last claim is Theorem 11.37.3, part 3. $\square$

For $Q = 1$ the proposition is Proposition 11.37.4, part 2, and then $\Delta T(r) = G(t + Z)$. The point of the proposition is that the test of Theorem 11.37.3 can be read from the Taylor weights of $r$ alone, also when $r$ has poles.

### The Frobenius twist

**Theorem 11.39.5 (the Frobenius twist).** Let $K = K_0(y, t)$ be a presentation with $\lambda < \infty$, and let $f'$ be a representative of the step that satisfies (T0). Write $\tau_i = \tau_i(f')$ and $M_2 = M_2(f')$, so that $\tau_i = M_2 = \infty$ if $f' \in K_0(y)$.

1. If $\tau_1 < M_2$, then $(y, f')$ is a henselian generator pair.
2. If $\tau_1 > 0$ and $M_2 > 0$, then there is $c \in K_0$ with $0 < \nu(c) + \lambda < \min(\tau_1, pM_2)$. For each $c \in K_0(y)$ with these bounds, the element
$$f'' = ct + (f' - ct)^p = f' + \wp(f' - ct)$$
is a representative of the step that satisfies (T0), $\tau_1(f'') = \nu(c) + \lambda < \tau_i(f'')$ for each $i \ge 2$, and $(y, f'')$ is a henselian generator pair.
3. So a henselian generator pair with the partner $y$ exists if $M_2 > \min(\tau_1, 0)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.37.3, a result of this project, through Proposition 11.39.4. It needs no property M. The identity (Tw), the coprimality in the proof, and the conclusion on random examples were checked by a computer with sympy (see the Status section).

*Proof.* (1) Here $\tau_1 < \infty$, so $f' \notin K_0(y)$, and Proposition 11.39.4, part 3, gives $K \subseteq h(K_0(y, f'))$.

(2) The interval of the real numbers $u$ with $0 < u < \min(\tau_1, pM_2)$ is open and not empty. The group $\Gamma = \nu(K_0^\times)$ is dense in $\mathbb{R}$, so it meets the interval shifted by $-\lambda$, and a monomial $c$ in $x_1, x_2$ with this value exists. Fix $c \in K_0(y)$ with the bounds, and put $s = \nu(c) + \lambda$. The element $f' - ct$ lies in $K$, so $f'' = f' + \wp(f' - ct)$ is a representative, and $(f' - ct)^p + ct = f' + (f' - ct)^p - (f' - ct)$ shows the two forms of $f''$. By (Tw),
$$\Delta T(f'') = cZ + \Big(\big(D^{[1]}f' - c\big)Z + \sum_{i \ge 2}D^{[i]}f'\,Z^i\Big)^p = cZ + \big(D^{[1]}f' - c\big)^pZ^p + \sum_{i \ge 2}\big(D^{[i]}f'\big)^pZ^{ip}.$$
The indices $1$, $p$ and $ip$ with $i \ge 2$ are pairwise different, so there is no cancellation, and the weights of $\Delta T(f'')$ are: $s$ at the index $1$; $p\big(\nu(D^{[1]}f' - c) + \lambda\big)$ at the index $p$; $p\tau_i$ at the index $ip$; and $\infty$ at the other indices. We have $\nu(c) + \lambda = s < \tau_1 = \nu(D^{[1]}f') + \lambda$, so $\nu(D^{[1]}f' - c) = \nu(c)$, and the weight at the index $p$ is $ps$. It is larger than $s$, because $s > 0$. The weight at the index $ip$ is at least $pM_2 > s$. So the index $1$ is the only index of least weight, and $\tau_1(f'') = s < \tau_i(f'')$ for $i \ge 2$.

Now write $f' = P(t)/Q(t)$ with coprime $P, Q$. Then $f'' = P''(t)/Q(t)^p$ with $P'' = cXQ^p + (P - cXQ)^p \in K_0(y)[X]$. Let $\beta$ be a root of $Q^p$. Then $Q(\beta) = 0$, so $P''(\beta) = P(\beta)^p \ne 0$, because $P$ and $Q$ are coprime. So $P''$ and $Q^p$ are coprime, the poles of $f''$ are the roots of $Q$, and $f''$ satisfies (T0). The element $f''$ is not in $K_0(y)$, because $\Delta T(f'') \ne 0$ (Lemma 11.39.1, part 2). So Proposition 11.39.4, part 3, applies to $r = f''$, and $(y, f'')$ is a henselian generator pair.

(3) If $\tau_1 < M_2$, part 1 applies. Otherwise $\tau_1 \ge M_2 > \min(\tau_1, 0)$. If $M_2 \le 0$, then $\min(\tau_1, 0) \ge \min(M_2, 0) = M_2$, a contradiction. So $M_2 > 0$ and $\tau_1 \ge M_2 > 0$, and part 2 applies. $\square$

For a representative that is a polynomial in $t$, part 1 is Proposition 11.37.4, part 4 (a), and so a case of Proposition 9.6.10, part 2. Part 2 is new also for polynomials: the representative $f'$ may have $M(f') \ne \{1\}$ in the sense of Section 9.6, and the twist moves it to a representative with the index $1$ alone. The twist does not change the class, so it does not contradict Theorem 9.28.23, part 2, or Theorem 9.28.51, part 1: there $M_2 = \tau_p$ is negative or $0$, and Proposition 11.39.6 below applies.

**Proposition 11.39.6 (where the twist stops).** Let $K = K_0(y, t)$ be a presentation with $\lambda < \infty$, let $f'$ be a representative that satisfies (T0), and assume that $M_2(f') \le \min(\tau_1(f'), 0)$. Let $c \in K_0(y)^\times$, and put $f'' = ct + (f' - ct)^p$.

1. The index $1$ is not the only index of least weight of $\Delta T(f'')$, and $N(\Delta T(f'')) \ge p$. So the test of Theorem 11.37.3 gives no answer for $f''$.
2. $f''$ satisfies (T0) and $M_2(f'') \le \min(\tau_1(f''), 0)$. So no finite chain of twists passes the test.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary. Both parts were checked by a computer with sympy on random examples (see the Status section).

*Proof.* Put $s = \nu(c) + \lambda$ and $M_2 = M_2(f')$. The weights of $\Delta T(f'')$ are as in the proof of Theorem 11.39.5: $s$ at the index $1$, $\omega_p = p\big(\nu(D^{[1]}f' - c) + \lambda\big)$ at the index $p$, $p\tau_i(f')$ at the index $ip$ for $i \ge 2$, and $\infty$ elsewhere. The least weight at the indices $ip$ with $i \ge 2$ is $pM_2$, and $pM_2 \le M_2 \le 0$.

(1) If $s \ge pM_2$, the index $i_0p$, where $i_0 \ge 2$ attains $M_2$, has a weight at most $s$. If $s < pM_2$, then $s < M_2 \le \tau_1(f')$, so $\nu(c) < \nu(D^{[1]}f')$, $\nu(D^{[1]}f' - c) = \nu(c)$ and $\omega_p = ps < s$, because $s < 0$. In both cases an index larger than $1$ has a weight at most $s$, and the only nonzero coefficients of $\Delta T(f'')$ sit at the index $1$ and at multiples of $p$. So $N(\Delta T(f'')) \ge p$. The element $f''$ satisfies (T0), by the second paragraph of the proof of Theorem 11.39.5, which does not use the bounds on $c$. So Proposition 11.39.4, part 2, gives $n_\lambda \ge p$ for $f''$.

(2) We have $\tau_1(f'') = s$ and $M_2(f'') = \min(\omega_p, pM_2)$. If $s \ge pM_2$, then $M_2(f'') \le pM_2 \le \min(s, 0)$. If $s < pM_2$, then $M_2(f'') \le \omega_p = ps < s = \min(s, 0)$. $\square$

So for a fixed presentation and a fixed representative with (T0) the twist decides its own question: the condition $M_2 > \min(\tau_1, 0)$ gives a henselian generator pair, and its negation is kept by all twists. The negation does not show that no pair exists. It only shows that the test and the twist give no answer.

**Corollary 11.39.7 (representatives in $K_0(y)$, the family of Example 11.37.5, and condition (v)).** Let $K = K_0(y, t)$ be a presentation.

1. Let $f'$ be a representative with $f' \in K_0(y)$. Let $c \in K_0(y)^\times$, with $\nu(c) + \lambda > 0$ if $\lambda < \infty$. Then $f'' = f'^p + ct - c^pt^p$ is a representative, and $(y, f'')$ is a henselian generator pair.
2. So each step that fails condition (iii) of Problem 11.34.10 has a henselian generator pair, and given T5-M(2) it has a full good ring of corank $2$. In particular, given T5-M(2), part 2 of Problem 11.31.13 is Problem 11.34.10, with no hypothesis on Problem 3.50.20.
3. Let $\lambda < \infty$, and let $r = c_0 + bt + \kappa t^p$ with $b, c_0, \kappa \in K_0(y)$ and $\kappa \ne 0$ be a representative, as in Example 11.37.5. Put $\tau_1 = \nu(b) + \lambda$ and $\tau_p = \nu(\kappa) + p\lambda$. If $\tau_1 < \tau_p$ or $\tau_p > 0$, then a henselian generator pair with the partner $y$ exists. If $\tau_p \le \min(\tau_1, 0)$, the twists of $r$ give no answer. In particular each member with $b = 0$ and $\nu(\kappa) + p\lambda > 0$ has the henselian generator pair $(y, c't + (r - c't)^p)$ for each $c' \in K_0$ with $0 < \nu(c') + \lambda < p\tau_p$, while $(y, r)$ is not one.
4. Condition (v) of Problem 11.37.9 implies condition (iii) of Problem 11.34.10, and it implies this condition (v'): for each presentation with $\lambda < \infty$ and each representative $f'$ that satisfies (T0), $M_2(f') \le \min(\tau_1(f'), 0)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1, 3 and 4 need no property M. Part 2 is conditional on T5-M(2) for the good ring, through Lemma 11.37.2, part 4, which uses Lemma 11.31.3 with the cited input [Ful93, Section 2.6]. The computations were checked by a computer with sympy (see the Status section).

*Proof.* (1) We have $f'' = ct + (f' - ct)^p = f' + \wp(f' - ct)$, a representative. Here $G = f'^p + cX - c^pX^p - f'' = c(X - t) - c^p(X - t)^p$. This is the polynomial of Example 11.37.5, part 1, with $b = c$ and $\kappa = -c^p$, so $G = (X - t)\big(c - c^p(X - t)^{p - 1}\big)$. Let $\lambda < \infty$. The roots $W \ne t$ of $G$ have $(W - t)^{p - 1} = c^{1 - p}$, so $\nu(W - t) = -\nu(c) < \lambda$, and $n_\lambda(G) = 1$. This is Example 11.37.5, part 2, because $\nu(b) + \lambda < \nu(\kappa) + p\lambda$ reads $\nu(c) + \lambda < p(\nu(c) + \lambda)$. If $\lambda = \infty$, then $G^{[1]}(t) = c \ne 0$, and Proposition 11.37.4, part 3, gives $n_\infty(G) = 1$. In both cases Theorem 11.37.3, part 3, gives the claim.

(2) Condition (iii) fails if some presentation has a representative $f' \in K_0(y)$. Part 1 gives a henselian generator pair, and Lemma 11.37.2, part 4, gives a full good ring of corank $2$ given T5-M(2). The remark after Problem 11.34.10 uses the hypothesis on Problem 3.50.20 only for the steps that fail (iii), and the other cases there need only T5-M(2). Given T5-M(2), Theorem 11.31.12, part 2, makes part 2 of Problem 11.31.13 equivalent to the existence of a full good ring of $F$, and so it is Problem 11.34.10.

(3) The polynomial $r$ in $t$ satisfies (T0). Here $\Delta T(r) = bZ + \kappa Z^p$, so $\tau_1(r) = \tau_1$, $M_2(r) = \tau_p$. If $\tau_1 < \tau_p$, Theorem 11.39.5, part 1, applies. If $\tau_p > 0$ and $\tau_1 \ge \tau_p$, then $\tau_1 > 0$, and part 2 of the theorem applies. If $\tau_p \le \min(\tau_1, 0)$, Proposition 11.39.6 applies. For $b = 0$ we have $\tau_1 = \infty$, so $\min(\tau_1, pM_2) = p\tau_p$, and Example 11.37.5, part 3, shows that $(y, r)$ is not a pair.

(4) If (iii) fails, part 1 gives a representative $f'' \notin K_0(y)$ with $n_\lambda = 1 < p$ for the polynomial $G$ of $f''$, so (v) fails. If (v') fails for a presentation and a representative $f'$, Theorem 11.39.5 gives a representative $f'$ or $f''$, not in $K_0(y)$, with $n_\lambda = 1$, so (v) fails. $\square$

### A worked example

**Example 11.39.8 (a twist with $p = 3$).** Let $p = 3$, let $K = K_0(y, t)$ be a presentation, let $s \in K_0$ with $\sigma = \nu(s) > 0$, and assume $\lambda = \sigma$. Let $c_0 \in K_0(y)$, and let $r = c_0 + s^{-2}t^3$ be a representative. This is the member of Example 11.37.5 with $b = 0$ and $\kappa = s^{-2}$.

1. $(y, r)$ is not a henselian generator pair (Example 11.37.5, part 3).
2. Take $c' = 1$. Then $f'' = t + (r - t)^3 = c_0^3 + t - t^3 + s^{-6}t^9$ is a representative, and $G''(t + Z) = \Delta T(f'') = Z - Z^3 + s^{-6}Z^9$.
3. The weights of $\Delta T(f'')$ are $\sigma$ at the index $1$, $3\sigma$ at the index $3$ and $-6\sigma + 9\sigma = 3\sigma$ at the index $9$. So $n_\lambda(G'') = 1$, and $(y, f'')$ is a henselian generator pair.
4. If instead $\lambda \le 2\sigma/3$, then $\tau_3(r) = -2\sigma + 3\lambda \le 0$, and no twist of $r$ passes the test.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The computation is elementary. It was checked by a computer with sympy for $\sigma = 1$, including the Newton polygon in part 3 and the case $\lambda = 1/2$ of part 4.

*Proof.* (1) This is Example 11.37.5, part 3.

(2) In characteristic $3$, $(r - t)^3 = c_0^3 - t^3 + s^{-6}t^9$, so $f''$ has the given form, and $f'' = r + \wp(r - t)$ is a representative. By Lemma 11.39.1, $T(t^3) = t^3 + Z^3$ and $T(t^9) = t^9 + Z^9$, so $\Delta T(f'') = Z - Z^3 + s^{-6}Z^9$. Here $Q = 1$, so $G''(t + Z) = \Delta T(f'')$.

(3) The weights follow from $\nu(1) = 0$ and $\nu(s^{-6}) = -6\sigma$. The index $1$ is the only index of least weight, so $n_\lambda(G'') = 1$ by Proposition 11.37.4, part 2. We check it with the roots. We have $\Delta T(f'') = Z(1 - Z^2 + s^{-6}Z^8)$. The Newton polygon of $1 - Z^2 + s^{-6}Z^8$ has the points $(0, 0)$, $(2, 0)$ and $(8, -6\sigma)$. The point $(2, 0)$ lies above the segment from $(0, 0)$ to $(8, -6\sigma)$, whose height at $2$ is $-3\sigma/2$. So the polygon is one segment of slope $-3\sigma/4$, and the eight roots $Z$ have the value $3\sigma/4 < \sigma = \lambda$. So the only root of $G''$ in the closed ball of radius $\lambda$ about $t$ is $t$. Theorem 11.37.3, part 3, gives the pair. This agrees with Theorem 11.39.5, part 2: $\tau_1(r) = \infty$, $M_2(r) = \tau_3(r) = -2\sigma + 3\sigma = \sigma > 0$, and $c' = 1$ has $0 < 0 + \sigma < 3\sigma$.

(4) Here $\tau_1(r) = \infty$ and $M_2(r) = \tau_3(r) = -2\sigma + 3\lambda$. If $\lambda \le 2\sigma/3$, then $M_2(r) \le 0 = \min(\tau_1(r), 0)$, and Proposition 11.39.6 applies. $\square$

### Weights over a t-element and the partner criterion

**Lemma 11.39.9 (Taylor weights over a t-element).** Let $K = K_0(y, t)$ be a presentation with $t$ a t-element over $K_0(y)$, and let $g \in K^\times$. Then $\tau_i(g) > \nu(g)$ for each $i \ge 1$. So $\tau_i(g) \ge \operatorname{dist}(g, K_0(y))$ for each $i \ge 1$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is the form for rational functions of Proposition 9.26.18, part 1, and of Lemma 3.53.2, part 3, which are results of this project. Statements of this kind are in [KV] (Remark 3.53.15). The inequality was checked by a computer with sympy on random examples (see the Status section).

*Proof.* Write $g = u\prod_j(t - \alpha_j)^{e_j}$ with $u \in K_0(y)^\times$, pairwise different $\alpha_j \in K_0(y)^{ac}$ and $e_j \in \mathbb{Z}$. Put $\rho_j = \nu(t - \alpha_j)$. The algebraic point test gives $\rho_j < \lambda$. By Lemma 11.39.1, $T(g) = g\prod_j(1 + Z/(t - \alpha_j))^{e_j}$, computed in $\bar\Omega[[Z]]$. Let $\mathcal{S}$ be the set of the series $A = \sum a_iZ^i$ with $a_0 = 1$ and $w_i(A) > 0$ for each $i \ge 1$. It is closed under products: the coefficient of $Z^n$, $n \ge 1$, of a product $AB$ is a finite sum of terms $a_ib_{n - i}$, and the weight of each term is $w_i(A) + w_{n - i}(B)$, a sum of a positive number and a number at least $0$. The series $(1 + Z/(t - \alpha_j))^{\pm1}$ lie in $\mathcal{S}$, because their coefficient of $Z^k$ has the weight $k(\lambda - \rho_j) > 0$. So $T(g)/g \in \mathcal{S}$, that is, $\nu(D^{[i]}g) - \nu(g) + i\lambda > 0$ for $i \ge 1$. For the second claim let $b \in K_0(y)$ with $g \ne b$. Then $D^{[i]}(g - b) = D^{[i]}g$ for $i \ge 1$, so $\tau_i(g) > \nu(g - b)$, and we take the supremum over $b$. $\square$

**Theorem 11.39.10 (the partner criterion).** Let $K = K_0(y, t)$ be a presentation with $t$ a t-element over $K_0(y)$. Put $B = h(K_0(y))$, $N = h(K)$, $\delta = \operatorname{dist}(\theta, N)$ and $D = D_B(f)$, the frame supremum of $[f]_N$.

1. $(B, N, t)$ is a frame, with $\lambda = \operatorname{dist}(t, B) < \infty$.
2. $[f]_N$ is a defect class of $N$, $\delta = \operatorname{dist}(\theta, K) \le 0$, and $D \in [p\delta, 0] \cup \{\infty\}$.
3. The following are equivalent.
   - (a) There is $a \in K$ such that $(y, f + \wp(a))$ is a henselian generator pair.
   - (b) $[f]_N$ contains a t-coordinate of $N$ over $B$.
   - (c) One of these holds: (c1) $D = \infty$, that is, $[f]_N$ meets $B$; (c2) $D = 0$, $D$ is attained, and $\lambda \in \Gamma$; (c3) $D < 0$, $D$ is attained, and some (equivalently, every) polynomial maximizer $F$ satisfies (P-all), that is, $\nu(F^{[j]}(t)) \in p\Gamma$ for each $j \in M(F)$ with $j \ge 2$.
4. Let (c1) hold. Then there are $a \in K$ and $b' \in K_0(y)$ with $\nu(f + \wp(a) - b') > 0$. For each such $a$ the representative $f_1 = f + \wp(a)$ satisfies (T0), $\tau_1(f_1) > 0$ and $M_2(f_1) > 0$, and Theorem 11.39.5, part 2, gives an explicit henselian generator pair $(y, ct + (f_1 - ct)^p)$ with $c \in K_0$.
5. Each presentation $K = K_0(y, t')$ with the same $y$ has $t'$ a t-element over $K_0(y)$. So the conditions of part 3 do not depend on the choice of $t$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The equivalence of (a) and (b) is a short combination of Lemma 9.32.2, part 2, and Theorem 11.37.7. The equivalence of (b) and (c) is Chapter 9 work: Proposition 9.32.3, Corollary 9.52.5 and Corollary 9.68.2 are results of this project from research notes, checked only by internal referee reports on those notes, and no outside expert has read them. Part 4 uses Lemma 11.39.9 and Theorem 11.39.5. The theorem needs no property M.

*Proof.* (1) The field $B$ is henselian and contains $K_0$, so it contains $h(K_0)$ (Lemma 3.52.1, part 1). It lies between $K_0$ and $F^h$, so it is immediate over $K_0$, with the value group $\Gamma$ and the residue field $k$. The same holds for $N$, so $N/B$ is immediate. By fact (M2) of Section 3.55, $K_0(y)$ is dense in $B$, so $\operatorname{dist}(t, B) = \operatorname{dist}(t, K_0(y)) = \lambda$, and $\lambda < \infty$ because $t$ is a t-element. An element $\alpha$ algebraic over $B$ is algebraic over $K_0(y)$, because $B$ is algebraic over $K_0(y)$. So the algebraic point test for $t$ over $K_0(y)$ gives the test over $B$, and $t$ is a t-element over $B$. Last, $K = K_0(y, t) \subseteq B(t) \subseteq N = h(K)$, so $B(t)^h = N$ by Lemma 3.52.1, part 2. So $t$ is a t-coordinate of $N$ over $B$.

(2) By the first paragraph of the proof of Lemma 11.37.2, $h(F) = N(\theta)$ and $[N(\theta) : N] = p$. The extension is immediate, because $h(F)$ is immediate over $K_0$. So $\wp(\theta) = f$ is a defect step over $N$, and Lemma 9.28.2 shows that $[f]_N$ is a defect class. Lemma 9.25.2, part 2, with $L = N$, gives $\delta \le 0$ and $p\delta = \sup_{c \in N}\nu(f - \wp(c))$. The field $K$ is dense in $N$ (fact (M2)), so $\delta = \operatorname{dist}(\theta, K)$: for $c \in N$ take $c' \in K$ with $\nu(c - c') > \nu(\theta - c)$, and then $\nu(\theta - c') \ge \nu(\theta - c)$. For each $e = f - \wp(c) \in [f]_N$ we have $\operatorname{dist}(e, B) \ge \nu(e - 0)$. So $D \ge p\delta$. By Proposition 9.32.3, part 2, $D > 0$ gives $D = \infty$.

(3) (a) gives (b). Let $(y, f')$ be a pair with $f' = f + \wp(a)$. By Lemma 11.37.2, (b), $N = h(K_0(y, f'))$. We have $K_0(y, f') \subseteq B(f') \subseteq N$, so $N = B(f')^h$ by Lemma 3.52.1, part 2. By Lemma 9.32.2, part 2, $f'$ is a t-coordinate of $N$ over $B$, and $f' \in [f]_N$.

(b) gives (a). Let $V \in [f]_N$ be a t-coordinate of $N$ over $B$. Then $K_0(y, V) \subseteq B(V) \subseteq h(K_0(y, V))$, because $B \subseteq h(K_0(y, V))$ by Lemma 3.52.1, part 1. So $N = B(V)^h = h(K_0(y, V)) = h(k(x, V, y))$. Apply Theorem 11.37.7 with $w = V$ and $z = y \in K$. The element $V$ passes the algebraic point test over $B$, and each element algebraic over $k(x, y)$ is algebraic over $B$, so $\Lambda_w = \operatorname{dist}(V, k(x, y)^{ac}) \le \operatorname{dist}(V, B) < \infty$. Theorem 11.37.7, in the case $z \in K$, gives $a \in K$ such that $(y, f + \wp(a))$ is a henselian generator pair.

(b) and (c). By part 2 exactly one of the cases $D = \infty$, $D = 0$ and $D < 0$ holds. Let $D = \infty$. Then (c1) holds, and by Proposition 9.32.3, part 2, $[f]_N$ contains some $b \in B$. Choose $c \in K_0$ with $\nu(c) + \lambda > 0$, and put $P = b^p + cX - c^pX^p \in B[X]$. Then $P(t) = b + \wp(b) - \wp(ct) = b + \wp(b - ct) \in [f]_N$. Its Hasse derivatives are $P^{[1]} = c$, $P^{[p]} = -c^p$ and $P^{[i]} = 0$ for the other $i \ge 1$, because $\binom{p}{i} \equiv 0$ modulo $p$ for $0 < i < p$. So the weights of $P$ in the frame are $\nu(c) + \lambda$ at the index $1$ and $p(\nu(c) + \lambda)$ at the index $p$, and the index $1$ alone has the least weight. By Lemma 9.26.10, part 2 (Lemma 4.5.10 over $B$), $P(t)$ is a t-coordinate of $N$ over $B$, so (b) holds. Let $D = 0$. Then Corollary 9.52.5 says that (b) holds if and only if (c2) holds. Let $D < 0$. The class is a defect class by part 2, and Corollary 9.68.2 says that (b) holds if and only if (c3) holds.

(4) Let $b \in [f]_N \cap B$, and write $b = f + \wp(c_0)$ with $c_0 \in N$. By density choose $a \in K$ with $\nu(a - c_0) > 0$ and $b' \in K_0(y)$ with $\nu(b - b') > 0$. Then $f + \wp(a) - b = \wp(a - c_0)$ has the value $\nu(a - c_0) > 0$, so $\nu(f_1 - b') > 0$ for $f_1 = f + \wp(a)$. The element $f_1$ satisfies (T0), because $t$ is a t-element. If $f_1 = b'$, then $\tau_1(f_1) = M_2(f_1) = \infty$. Otherwise Lemma 11.39.9, applied to $g = f_1 - b'$, gives $\tau_i(f_1) = \tau_i(g) > \nu(g) > 0$ for each $i \ge 1$. In both cases Theorem 11.39.5, part 2, applies.

(5) Let $K = K_0(y, t')$. Then $K_0(y, t') \subseteq B(t') \subseteq N$, so $N = B(t')^h$, and Lemma 9.32.2, part 2, shows that $t'$ is a t-coordinate of $N$ over $B$. So $t'$ is a t-element over $B$, and so over the subfield $K_0(y)$, which is dense in $B$ and has the same algebraic closure. Condition (b) does not mention $t$, so (a), (b) and (c) do not depend on $t$. $\square$

The theorem gives no new information on a presentation where $t$ is not a t-element and $\lambda < \infty$. There $t$ has an algebraic approximation type over $K_0(y)$, the triple $(B, N, t)$ is not a frame, and only Theorem 11.39.5 applies. If $\lambda = \infty$, the step fails condition (ii) of Problem 11.34.10, and Proposition 11.34.7, part 1, gives a pair.

**Corollary 11.39.11 (independent and dependent steps).** Let $K = K_0(y, t)$ be a presentation with $t$ a t-element over $K_0(y)$, and use the notation of Theorem 11.39.10.

1. Let the step be independent over $N$ (Definition 9.25.3), that is, $\delta = 0$. Then $D \in \{0, \infty\}$, and a henselian generator pair with the partner $y$ exists if and only if $[f]_N$ meets $B$, or $D = 0$ is attained and $\lambda \in \Gamma$. If $\lambda \notin \Gamma$, it exists if and only if $[f]_N$ meets $B$, and then part 4 of Theorem 11.39.10 gives it explicitly.
2. Let the step be dependent over $N$, that is, $\delta < 0$. Then $D \in [p\delta, 0] \cup \{\infty\}$, and a henselian generator pair with the partner $y$ exists if and only if (c1), (c2) or (c3) of Theorem 11.39.10 holds.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It follows from Theorem 11.39.10. Definition 9.25.3 is the rank one form of the definition of Kuhlmann, as explained after it.

*Proof.* (1) By Theorem 11.39.10, part 2, $D \ge p\delta = 0$, and $D \le 0$ or $D = \infty$. So $D \in \{0, \infty\}$, the case (c3) cannot occur, and part 3 of the theorem gives the claim. (2) This is part 2 and part 3 of the theorem. $\square$

So for an independent step and a partner $y$ with a t-element $t$ and $\lambda \in \Gamma$, the question is only the attainment of $D = 0$. When the class has a polynomial representative in the last region of the table (III) of Theorem 9.38.18, this is Question 9.52.23 for the frame $(B, N, t)$. When the class meets $B + Bt + Bt^p$, $D = 0$ is attained by Corollary 9.68.10. Other classes are not covered by Question 9.52.23 as stated.

### A partner that fails for every representative

**Example 11.39.12 (the partner matters).** Let $K = k(x, t_1, t_2)$, where $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $t_1$ are as in Theorem 9.28.23, and $t_2 = t_\kappa$ is the element of Lemma 9.28.22, part 2, for the numbers $\lambda_2$ and $\zeta_i$ given below. So $t_2$ is a t-element over $N_1 = h(k(x, t_1))$. The two parts use different elements $t_2$, so different fields $K$.

1. Let $\lambda_2 = 1/p$ and $\zeta_1 = 0$, as in Theorem 9.28.51, part 2, and let $f = t_1 + x_1^{-1}t_2^p$. Then for no $a \in K$ is $(t_1, f + \wp(a))$ a henselian generator pair, while $(t_2, f)$ is one.
2. Let $\lambda_2 = 1/2$ and the $\zeta_i$ be as in Theorem 9.28.23, and let $f = t_1 + \kappa_0t_2^p$ with the $\kappa_0$ of that theorem. Then for no $a \in K$ is $(t_1, f + \wp(a))$ a henselian generator pair, while $(t_2, f)$ is one.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorems 9.28.23 and 9.28.51, results of this project checked by a second reader of the project, and Theorem 11.39.10.

*Proof.* In both parts take $y = t_1$ and $t = t_2$. The element $t_2$ is a t-element over $N_1$ (Lemma 9.28.22), so it is a t-element over the dense subfield $K_0(t_1)$, as in the proof of Theorem 11.39.10, part 5. So Theorem 11.39.10 applies with $B = N_1$, $N = N_2$ and $\lambda = \lambda_2$. In the frame $(N_1, N_2, t_2)$ the polynomial representatives of $[f]_{N_2}$ are the elements of the set $R$ of Definition 9.26.17 (Section 9.32, after Definition 9.32.1), so $D = \mu^*$ by Proposition 9.32.3, part 1.

(1) By Theorem 9.28.51, $\mu^* = 0$, it is attained, and the class does not meet $N_1$. So $D = 0$ is attained, but $\lambda = 1/p \notin \Gamma$. So (c1), (c2) and (c3) fail, and Theorem 11.39.10 gives the claim on $t_1$. The element $f$ has the degree $1$ in $t_1$ over $K_0(t_2)$, so $K = K_0(t_2, f)$, and $(t_2, f)$ is a henselian generator pair (Corollary 11.34.4).

(2) By Theorem 9.28.23, part 3, $D = \mu^* = \nu(\kappa_0) + p/2 < 0$ is attained by $f_0$, with $M(f_0) = \{p\}$ and $\beta_p(f_0) = \nu(\kappa_0) \notin p\Gamma$. So $f_0$ is a polynomial maximizer that fails (P-all), and (c3) fails, because (P-all) for some maximizer is equivalent to (P-all) for every maximizer. Also $D \ne 0, \infty$. Theorem 11.39.10 gives the claim on $t_1$. As in part 1, $K = K_0(t_2, f)$. $\square$

These steps fail condition (i) of Problem 11.34.10, so they are not examples for Problem 11.37.9. They show that the criterion of Theorem 11.39.10 is about a partner and not about the step. They are the negative result that this section can give: a step and a partner $y$ such that no representative in $K$ gives a pair with the partner $y$. We do not know a step for which this holds for every partner.

### The smallest open statement

What stays open after Theorem 11.39.10 is this. Let a step satisfy the conditions (i) to (vi) of Problem 11.37.9. For each presentation $K = K_0(y, t)$ with $t$ a t-element over $K_0(y)$, the class $[f]_N$ does not meet $h(K_0(y))$, so $D \le 0$, and one of these holds: (α) $D$ is not attained; (β) $D = 0$ is attained and $\lambda \notin \Gamma$; (γ) $D < 0$ is attained and the polynomial maximizers fail (P-all). And the presentations where $t$ is not a t-element have $\lambda < \infty$ and an algebraic approximation type, and they satisfy (v').

**Problem 11.39.13 (attainment for a partner, and the partners without a t-element).** Let $K$ be a T5 field with $m = 2$, and let $F = K(\theta)$ with $\wp(\theta) = f$ be in case 3 of Proposition 3.50.12.

1. Let the step be independent over $h(K)$, let $K = K_0(y, t)$ be a presentation with $t$ a t-element over $K_0(y)$ and $\lambda \in \Gamma$, and assume that $f + \wp(h(K))$ does not meet $h(K_0(y))$. Is the frame supremum $D_{h(K_0(y))}(f) = 0$ attained? A positive answer gives a henselian generator pair with the partner $y$ (Corollary 11.39.11, part 1).
2. Assume the conditions (i) to (vi) of Problem 11.37.9. Is there a presentation $K = K_0(y, t)$ with $t$ a t-element over $K_0(y)$?
3. Assume the conditions (i) to (vi) of Problem 11.37.9, and that each presentation with a t-element is in one of the cases (α), (β) and (γ). Find a T5 field $K''$ of $F$ with $F \subseteq h(K'')$, or show that no step satisfies these conditions.

Status: open. This statement is not in Lean.

Part 1 is the question of attainment that this section needs. It contains Question 9.52.23 for the frame $(h(K_0(y)), h(K), t)$, and it asks also about classes that have no polynomial representative in the last region of the table (III). For classes that meet $B + Bt + Bt^p$ with $B = h(K_0(y))$, the answer is yes (Corollary 9.68.10). Part 2 asks if the frames of this section exist for the steps of Problem 11.37.9. Part 3 is what stays of Problem 11.37.9: by Example 11.39.12 the cases (β) and (γ) occur for some partners, and then only a T5 field that is not of the form $K_0(y, \theta')$ for this $y$ can help. Given T5-M(2), each step that fails one of these conditions has a full good ring of corank $2$, by Lemma 11.37.2, part 4.

### What this result gives for Problems 11.34.10 and 11.31.13

For Problem 11.34.10. Given T5-M(2), Corollary 11.39.7, part 2, gives a full good ring of corank $2$ for each step that fails (iii), with no hypothesis on Problem 3.50.20. The same holds for each step that has a presentation and a representative with (T0) and $M_2 > \min(\tau_1, 0)$ (Theorem 11.39.5), and for each step that has a presentation with a t-element in one of the cases (c1), (c2) and (c3) (Theorem 11.39.10). With no hypothesis T5-M(2), each of these steps has a henselian generator pair, and Proposition 11.37.6 gives the good ring when its conditions hold. Problem 11.34.10 stays open.

For Problem 11.31.13, part 2. Given T5-M(2), it is now equivalent to Problem 11.34.10, and the hypothesis on Problem 3.50.20 in the remark after Problem 11.34.10 is not needed (Corollary 11.39.7, part 2). It is solved, given T5-M(2), for the steps of the last paragraph. It stays open.

### Exercises

1. Let $p = 2$, let $K = K_0(y, t)$ be a presentation with $\lambda < \infty$, and let $f' = a + \kappa t^2$ with $a, \kappa \in K_0(y)$ and $\kappa \ne 0$. For $c \in K_0(y)^\times$ put $f'' = ct + (f' - ct)^2$. Show that $\Delta T(f'') = cZ + c^2Z^2 + \kappa^2Z^4$, and that $n_\lambda = 1$ for $f''$ if and only if $0 < \nu(c) + \lambda < 2\tau_2$, with $\tau_2 = \nu(\kappa) + 2\lambda$. Deduce that such $c$ exists if and only if $\tau_2 > 0$.
2. Let $f' \in K_0(y)$ and $c \in K_0(y)^\times$, and put $f'' = ct + (f' - ct)^p$. Show that $\Delta T(f'') = cZ - c^pZ^p$, and that the index $1$ is the only index of least weight if and only if $\nu(c) + \lambda > 0$.
3. Let $u \in \bar\Omega^\times$ with $\rho = \nu(u)$, and let $\lambda \in \mathbb{R}$. Show that the inverse of $u + Z$ in $\bar\Omega[[Z]]$ is $\sum_{i \ge 0}(-1)^iu^{-i - 1}Z^i$, and that its weight at the index $i$ is $-\rho + i(\lambda - \rho)$. Deduce that it lies in $\mathcal{W}_\lambda$ if and only if $\rho < \lambda$, and that its weights tend to $-\infty$ if $\rho > \lambda$. Explain why for $u = t - \beta$, with $\beta$ a root of $Q$, this series is a factor of $Q(t + Z)^{-1}$, and why Proposition 11.39.4 needs (T0).
4. Let $f' = \kappa t^p$ with $\kappa \in K_0(y)^\times$ and $\tau_p = \nu(\kappa) + p\lambda \le 0$. Show by hand that for no $c \in K_0(y)^\times$ is the index $1$ the only index of least weight of $\Delta T(ct + (f' - ct)^p)$. Hint: the weights are $s = \nu(c) + \lambda$, $ps$ and $p\tau_p$.
5. In the setting of Theorem 11.39.10, show directly from Lemma 9.25.2 that $D \ge p\delta$. Deduce that for an independent step the case (c3) never occurs.
6. Let $\lambda = 0$, let $A = 1 + aZ$ and $B = b + Z$ with $\nu(a) = 0$ and $\nu(b) = 1$. Compute $m$ and $N$ of $A$, $B$ and $AB$, and check Lemma 11.39.3.

### What this section does not prove

- It does not solve Problem 11.37.9. It does not show that each step has a henselian generator pair, and it does not give a step that has none. Problem 11.39.13 is open.
- It does not solve Problem 11.34.10 or part 2 of Problem 11.31.13. It removes the hypothesis on Problem 3.50.20 from the reduction of the second problem to the first, given T5-M(2).
- Proposition 11.39.6 does not show that a step with $M_2 \le \min(\tau_1, 0)$ has no henselian generator pair. It shows only that the test of Theorem 11.37.3 fails for all twists.
- Theorem 11.39.10 needs a presentation with a t-element. It says nothing for the presentations where $t$ has an algebraic approximation type over $K_0(y)$ and $\lambda < \infty$.
- It does not decide the attainment of $D$ (Question 9.52.23 and Problem 11.39.13, part 1). For $D < 0$ it uses Corollary 9.68.2 and does not add to it.
- Example 11.39.12 is about a fixed partner. Both steps there have a henselian generator pair with the other partner.
- It does not prove T5-M(2), and it does not treat the immediate purely inseparable steps over a T5 field.
- It does not treat Question 3.59.15.

### Status

- Lemma 11.39.1, Lemma 11.39.3, Proposition 11.39.4, Theorem 11.39.5, Proposition 11.39.6, Corollary 11.39.7, Example 11.39.8, Lemma 11.39.9, Theorem 11.39.10, Corollary 11.39.11 and Example 11.39.12 are results of this project, not in a journal. No outside referee has read these proofs.
- Lemmas 11.39.1, 11.39.3 and 11.39.9, Proposition 11.39.6 and Example 11.39.8 are elementary. Proposition 11.39.4 and Theorem 11.39.5 also use Theorem 11.37.3 and Proposition 11.37.4. Theorem 11.39.5, part 2, for a polynomial representative, changes the representative inside its class, as the proofs of Section 9.26 do, and we do not claim that the idea is deep.
- Theorem 11.39.10 and its consequences use Lemma 9.32.2, Proposition 9.32.3, Corollary 9.52.5 and Corollary 9.68.2. These are results of this project from research notes, not in a journal. They were checked only by internal referee reports on those notes, and no outside expert has read them. The proof of Corollary 9.68.2 uses Proposition 9.32.3, part 4, which is Theorem 9.26.25, part 2, in an arbitrary frame. Theorem 9.26.25 has the status conditional, because its hypothesis (P) can fail. Only the implication is used, and (P-all) is a hypothesis of the case (c3). Theorem 11.39.10 also uses Theorem 11.37.7, Lemma 9.28.2, Lemma 9.25.2 and Lemma 9.26.10. Lemma 9.26.10 rests on the lemmas of Section 4.5, which are results of this project with cited input. Example 11.39.12 uses Theorems 9.28.23 and 9.28.51, which a second reader of the project checked.
- No result of this section needs a property M. The full good rings in Corollary 11.39.7, part 2, and in the section on Problems 11.34.10 and 11.31.13 are conditional on T5-M(2), through Lemma 11.37.2, part 4.
- Problem 11.39.13 is open. Problems 11.37.9, 11.34.10 and 11.31.13 stay open. T5-M(2) is open in the cell 4 of Chapter 9.
- These facts were checked by a computer with sympy: the identity (Tw) and the identity of Lemma 11.39.1, part 3, over $\mathbb{F}_p(t, s)$ with $c = s + 1$, for two polynomial and two rational $f'$ for each $p \in \{2, 3, 5, 7\}$, with the coprimality in the proof of Theorem 11.39.5; Lemma 11.39.3 on random series over $\mathbb{F}_p(s)$ with the $s$-adic valuation, $p \in \{2, 3, 5\}$, 300 trials each; Proposition 11.39.4, Theorem 11.39.5, Proposition 11.39.6 and Lemma 11.39.9 on random elements of $\mathbb{F}_p(s)(X)$ evaluated at an element $t$ of known value, with poles $\beta$ that satisfy (T0), for $p \in \{2, 3, 5\}$, with 40 to 300 trials for each statement and each $p$; Example 11.39.8 with its Newton polygon for $\sigma = 1$; and the computations of the Exercises and of the proof of Theorem 11.39.10, part 3. The check uses truncated series, so it tests the statements and does not prove them. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. M is `Singularity.HasPropertyM`, the data of Target T5 are `Singularity.T5Data`, good rings of corank $1$ are `Singularity.IsGoodRing`, the step from M to local uniformization is `Singularity.hasLocalUniformization_of_hasPropertyM`, and the first claim of Proposition 9.32.3, part 3, is `Singularity.T5FrameSuprema.isLUB_frameSup_of_isFrame`.

### Notes and references

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through the facts (a) and (b) of Section 3.45, the henselization, its universal property and the unique extension of the valuation of a henselian field, in the setting and in Theorem 11.39.10.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Section 2.6, through Lemma 11.31.3 and Lemma 11.37.2, part 4, in Corollary 11.39.7, part 2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: through Theorem 11.37.3, part 1, in Proposition 11.39.4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Advances in Mathematics 221 (2009). Mentioned: Theorem 1.5, the complete case, in the introduction.
- The division of the Artin-Schreier defect extensions into dependent and independent ones is due to Kuhlmann. We use its rank one form, Definition 9.25.3, and the remarks after it give the references.
- Lemma 11.39.3 is the additivity of Newton polygons under products, and Proposition 11.39.4 is the reading of the Newton polygon of $G(t + Z)$ at the slope $\lambda$, as in Proposition 11.37.4. The twist $f' + \wp(f' - ct)$ uses only that the Artin-Schreier class is stable under $\wp(K)$ and that the Taylor map commutes with the Frobenius map.
