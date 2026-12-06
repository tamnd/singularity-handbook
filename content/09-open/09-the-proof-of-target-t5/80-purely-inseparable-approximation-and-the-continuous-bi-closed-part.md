---
title: "Purely inseparable approximation and the continuous bi-closed part"
nodes: []
sources: [KT18, Te, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Purely inseparable approximation and the continuous bi-closed part

Section 9.73 named the statement (CT$_{bi}$): no field of (O1-bi, cont) has a henselian presentation that is not bi-closed. It also named the CT fields, the fields of the data of T5-R with $\tau = 1$, full $p$-degree and data that are not bi-closed. Every known failure of the exchange property has a derivation that is not continuous, and no known field lies in (O1-bi, cont). This section looks for a mechanism that makes a derivation continuous while the closures stay small, and it tests that mechanism on an explicit field.

The mechanism is purely inseparable approximation. If $t_1$ is a limit of elements whose $p^n$-th powers lie in $L_{t_2}$, then no element of $\hat F$ outside $L_{t_2}$ is separable over $L_{t_2}$. So the separable elements cannot be dense. When $\delta(F) = 1$, $\partial_1$ is then continuous (Corollary 9.103.17, part 1). When $\delta(F) = 2$ it need not be (Section 9.104). Such fields are never in the Krasner class.

We prove six main facts.

1. Let $L$ be a complete subfield of $\mathbb{M}$, and let $P(L)$ be the closure of $L^{1/p^\infty}$. Then $P(L)$ meets the separable closure of $L$ only in $L$ (Lemma 9.80.3).
2. A derivation of $B(t)$ over $B$ is bounded with the constant $C$ if and only if $\nu(f(t)) - \nu(f'(t)) \le C$ for all polynomials $f$ over $B$ with $f'(t) \ne 0$ (Lemma 9.80.4). This boundedness test needs no hypothesis on $B$ beyond $K_0 \subseteq B$. A corollary bounds forward approximations of $t_2$ by polynomials in $t_1$ when $\partial_1$ is continuous (Corollary 9.80.5).
3. If $t_1 \in P(L_{t_2})$ and $t_1$ is transcendental over $L_{t_2}$, then $F$ is not in (O1-K), elementarily (Proposition 9.80.6). The claim of Proposition 9.80.6 that $\partial_1$ is then continuous is false in general (Section 9.104), and true when $\delta(F) = 1$. Whether a pair with this property in both directions exists is open (Proposition 9.80.7, part 1, and Question 9.80.18, part 2). A pair with it in one direction and $t_2 \notin \operatorname{cl}(t_1)$ would be a CT field, and so it would refute (CT) (Proposition 9.80.7, part 2). Since (CT) holds, no such pair exists (Corollary 9.93.9, part 2, and Corollary 9.93.11, part 2).
4. Purely inseparable approximants of low degree force bi-closedness (Lemma 9.80.8). A datum of Theorem 9.4.6 whose base contains $K_0$ up to algebraic elements is an exchange failure inside $F$ (Proposition 9.80.9). Frobenius roots of $F$ give no new case (Proposition 9.80.10).
5. We build a field $F_\pi$ in which $t_2$ is a limit of purely inseparable elements over $L_{t_1}$. It is always bi-closed (Proposition 9.80.12). But $\partial_1$ is unbounded on $F_\pi$ for every $p$, so $F_\pi$ never has full $p$-degree (Theorem 9.80.13). We give a criterion for its data to be data of T5-R (Proposition 9.80.14). For $p \ge 3$ the separable elements over $L_{t_2}$ are dense, and $t_1$ is Krasner approximable (Proposition 9.80.15).
6. If $F_\pi$ is a field of the data of T5-R with both generators transcendental over the closure of the other, it lies in the Krasner class $\mathcal K_i$ for the order $(t_1, t_2)$ when $p \ge 3$, and never for the order $(t_2, t_1)$. If it lies in (O), it is a bi-closed test field for the statement (N2-K) of Section 9.69 in one order only (Corollary 9.80.16).

The section proves no case of M. It does not decide (CT$_{bi}$), and it gives no member of (O1-bi, cont). Section 9.93 later shows that (O1-bi, cont) is empty and that (CT$_{bi}$) holds vacuously (Corollary 9.93.9, parts 2 and 3). The field $F_\pi$ is a dead end for (O1-bi, cont), and Lemma 9.80.4 shows why: on a design of this kind the forward relations carry a linear term, and the linear term makes $\partial_1$ unbounded.

### Setting

We use the setting and the notation of Section 9.73. So $(x, t_1, t_2)$ are data of T5-R (Definition 9.1.4), $K_0 = k(x)$, $E = K_0(t_1)$ and $F = K_0(t_1, t_2)$, with $\lambda_2 = \operatorname{dist}(t_2, E) < \infty$. The field $k$ is algebraically closed. We fix a big field $\mathbb{M}$ (Section 9.8). It is complete and algebraically closed, so it is perfect. For a set $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ in $\mathbb{M}$, and for $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$ (Definition 9.8.1). We put
$$L = L_{t_2}, \qquad L' = L_{t_1}, \qquad U = K_0(t_2) = k(x, t_2), \qquad U' = K_0(t_1).$$
The derivation $\partial_1$ of $F$ is the derivation over $U$ with $\partial_1t_1 = 1$, and $\partial_2$ is the derivation over $U'$ with $\partial_2t_2 = 1$ (Section 9.11). A derivation is continuous if and only if it is bounded (Lemma 9.11.2, part 1). The set $S_L$ is the set of elements of $\hat F$ that are separable algebraic over $L$, and $\kappa_L(a)$ is the separability constant of Section 9.11. The word *Krasner approximable* and the classes (O), (O1), (O1-K), (O1-W), (O1-W, disc), (O1-bi, cont) and (O1-bi, disc) are those of Sections 9.11, 9.13 and 9.73. A *CT field* and the statements (CT), (CT$_h$) and (CT$_{bi}$) are those of Definition 9.73.1. The Krasner class $\mathcal K_i$ and the statement (N2-K) are those of Definition 9.69.1, and (EX-O) is that of Definition 9.71.1.

A complete field of rank one is henselian, so its valuation has a unique extension to each algebraic extension. We use this fact, as in Lemma 9.11.1, without further comment.

We do not use (TERM) in this section.

### Part A. The perfect closure of a complete field

We first describe the closed field generated by the $p$-power roots of a complete field. Its elements are the limits of purely inseparable elements.

**Definition 9.80.1 (the closed perfect hull).** Let $L_0 \subseteq \mathbb{M}$ be a complete subfield. Put $L_0^{1/p^\infty} = \bigcup_{n \ge 0}L_0^{1/p^n}$, the perfect hull of $L_0$ in $\mathbb{M}$. Let $P(L_0)$ be the closure of $L_0^{1/p^\infty}$ in $\mathbb{M}$. We call $P(L_0)$ the *closed perfect hull* of $L_0$.

Status: a definition of this project from the ctbi research notes, checked by the referee report on them.

This statement is not in Lean.

The Frobenius map $y \mapsto y^p$ multiplies values by $p$. So for $b, c \in \mathbb{M}$ and $n \ge 0$,
$$\nu\big(b - c^{1/p^n}\big) = \frac{\nu\big(b^{p^n} - c\big)}{p^n}.$$
This identity is the source of every fact in this part.

**Lemma 9.80.2 (first facts on the closed perfect hull).** Let $L_0 \subseteq \mathbb{M}$ be a complete subfield.

1. $P(L_0)$ is a closed and perfect subfield of $\mathbb{M}$, and $L_0 \subseteq P(L_0)$.
2. For each $u \in \mathbb{M}$, $P(L_u) \subseteq \operatorname{cl}(u)$.
3. $P(L_{t_2})$ lies in the closure of the field $K^* = (U^r)^{1/p^\infty}$ of Section 9.16.

Status: a result of this project from the ctbi research notes, checked by the referee report on them. The proof is elementary.

This statement is not in Lean.

*Proof.* (1) The set $L_0^{1/p^\infty}$ is a union of a chain of fields, so it is a field. The closure of a subfield of $\mathbb{M}$ is a subfield, so $P(L_0)$ is a closed field. It contains $L_0$. Let $b \in P(L_0)$, and choose $c_k \in L_0^{1/p^\infty}$ with $\nu(b - c_k) \to \infty$. Since $\mathbb{M}$ is perfect, $b^{1/p}$ exists in $\mathbb{M}$, and $\nu(b^{1/p} - c_k^{1/p}) = \nu(b - c_k)/p \to \infty$. Each $c_k^{1/p}$ lies in $L_0^{1/p^\infty}$, so $b^{1/p} \in P(L_0)$. Hence $P(L_0)$ is perfect.

(2) Let $b \in L_u^{1/p^n}$. Then $b^{p^n} \in L_u$, so there are $c_k \in K_0(u)$ with $\nu(b^{p^n} - c_k) \to \infty$. By the identity above, $\nu(b - c_k^{1/p^n}) \to \infty$, and $c_k^{1/p^n} \in K_0(u)^{ac}$. So $b \in \operatorname{cl}(u)$. Hence $L_u^{1/p^\infty} \subseteq \operatorname{cl}(u)$. The field $\operatorname{cl}(u)$ is closed (Lemma 9.8.2, part 1), so it contains $P(L_u)$.

(3) The proof of part 2 with $U = K_0(t_2)$ in place of $K_0(u)$ shows that $L^{1/p^\infty}$ lies in the closure of $U^{1/p^\infty}$. Since $U \subseteq U^r$, we have $U^{1/p^\infty} \subseteq K^*$. So $P(L)$ lies in the closure of $K^*$. $\square$

The next lemma is the key fact. Purely inseparable approximation is invisible to the Galois group of a complete field.

**Lemma 9.80.3 (the closed perfect hull meets the separable closure in the field).** Let $L_0 \subseteq \mathbb{M}$ be a complete subfield, and let $L_0^{sep}$ be the separable closure of $L_0$ in $\mathbb{M}$. Then $P(L_0) \cap L_0^{sep} = L_0$. Also:

1. If $a \in P(L_0)$ is algebraic over $L_0$, then $a^{p^n} \in L_0$ for some $n \ge 0$.
2. Let $L_0^r$ be the ramification field of $L_0$ in $\mathbb{M}$. Then the closure of $(L_0^r)^{1/p^\infty}$ meets $L_0^{sep}$ in $L_0^r$.

Status: a result of this project from the ctbi research notes, checked by the referee report on them. The proof is elementary.

This statement is not in Lean.

*Proof.* Let $a \in P(L_0)$ be separable algebraic over $L_0$. Choose $b_n \in L_0^{1/p^\infty}$ with $\nu(a - b_n) \to \infty$. Let $\sigma$ be an automorphism of $L_0^{ac}$ over $L_0$. The field $L_0$ is henselian, so $\nu \circ \sigma$ is an extension of $\nu|_{L_0}$ to $L_0^{ac}$, and by uniqueness $\nu \circ \sigma = \nu$. So $\sigma$ is an isometry. Each $b_n$ is purely inseparable over $L_0$, so it has only one conjugate, and $\sigma(b_n) = b_n$. Hence
$$\nu(\sigma(a) - b_n) = \nu(\sigma(a) - \sigma(b_n)) = \nu(a - b_n) \to \infty,$$
and $\sigma(a) = \lim b_n = a$. So $a$ is fixed by every automorphism of $L_0^{ac}$ over $L_0$. A separable element with this property lies in $L_0$. The inclusion $L_0 \subseteq P(L_0) \cap L_0^{sep}$ is clear.

(1) Some power $a^{p^n}$ is separable over $L_0$. It lies in $P(L_0)$, because $P(L_0)$ is a field. By the main claim, $a^{p^n} \in L_0$.

(2) The field $L_0^r$ is algebraic over the henselian field $L_0$, so it is henselian. Repeat the proof with the automorphisms of $L_0^{ac}$ over $L_0^r$. They are isometries, and they fix $(L_0^r)^{1/p^\infty}$ pointwise. $\square$

### Part B. The boundedness test

Section 9.13 tests the continuity of $\partial_1$ with the logarithmic derivative $f'(t_1)/f(t_1)$ of separable polynomials over $L$ (Proposition 9.13.7). That test needs $t_1$ transcendental over $L$. The test below works over any field between $K_0$ and $\mathbb{M}$, with all polynomials. It is the form we use on explicit fields.

**Lemma 9.80.4 (the boundedness test).** Let $B \subseteq \mathbb{M}$ be a subfield with $K_0 \subseteq B$, let $t \in \mathbb{M}$ be transcendental over $B$, and let $D$ be the derivation of $B(t)$ over $B$ with $Dt = 1$. Let $C$ be a real number.

1. $D$ is bounded with the constant $C$ if and only if
$$\nu(f(t)) - \nu(f'(t)) \le C \quad \text{for each } f \in B[Y] \text{ with } f'(t) \ne 0.$$
2. Assume the data of T5-R, and let $t_1$ be transcendental over $L$. Then $\partial_1$ is bounded with the constant $C$ if and only if the condition of part 1 holds for $B = U$ and $t = t_1$, and if and only if it holds for $B = L$ and $t = t_1$.

Status: a result of this project, from the referee report on the ctbi research notes. The proof is elementary. It is the computation in the proof of Lemma 9.11.12, part 2, and Lemma 9.11.12, part 2, is the case where $f$ is the minimal polynomial of an element separable over $L$.

Lean: part 1 is `Singularity.T5PurelyInseparableApproximation.isBoundedWith_iff` (tamnd/singularity-lean#1160). The Lean form uses multiplicative values, with a constant $\gamma$ in place of $e^C$, and it asks that $t$ generates $B(t)$ over $B$ as a field. Of part 2, Lean has only the step from the condition over $L$ to the condition over $U$ (`Singularity.T5PurelyInseparableApproximation.boundedness_condition_of_tower`). The step from a bounded $\partial_1$ to the condition over $L$ needs Lemma 9.11.2, part 2, and it is not in Lean.

*Proof.* (1) For $f \in B[Y]$ we have $D(f(t)) = f'(t)$, because $D$ kills the coefficients of $f$. Let $D$ be bounded with the constant $C$, and let $f'(t) \ne 0$. Then $f$ is not constant, so $f(t) \ne 0$, since $t$ is transcendental over $B$. Lemma 9.11.2, part 1, applied to $y = f(t)$ gives $\nu(f'(t)) \ge \nu(f(t)) - C$.

Conversely, let the condition hold. If $f'(t) = 0$, the inequality $\nu(f'(t)) \ge \nu(f(t)) - C$ holds trivially. So it holds for every $f \in B[Y]$. Let $y \in B(t)$ be nonzero, and write $y = f(t)/g(t)$ with $f, g \in B[Y]$ nonzero. The quotient rule gives
$$Dy = \frac{f'(t)}{g(t)} - \frac{f(t)g'(t)}{g(t)^2}.$$
The first term has the value $\nu(f'(t)) - \nu(g(t)) \ge \nu(f(t)) - C - \nu(g(t)) = \nu(y) - C$. The second term has the value $\nu(f(t)) + \nu(g'(t)) - 2\nu(g(t)) \ge \nu(f(t)) + \nu(g(t)) - C - 2\nu(g(t)) = \nu(y) - C$. So $\nu(Dy) \ge \nu(y) - C$. For $y = 0$ there is nothing to prove.

(2) The field $F = U(t_1)$, and $\partial_1$ is the derivation $D$ of part 1 for $B = U$ and $t = t_1$. So the first equivalence is part 1. Let $\partial_1$ be bounded with the constant $C$. By Lemma 9.11.2, part 2, it extends to a derivation $D'$ of $\hat F$, bounded with the constant $C$. It kills $U$ and is continuous, so it kills $L$. Its restriction to $L(t_1)$ is the derivation of $L(t_1)$ over $L$ with $t_1 \mapsto 1$, and it is bounded with the constant $C$. Part 1 for $B = L$ gives the condition over $L$. Conversely, the condition over $L$ contains the condition over $U$, since $U[Y] \subseteq L[Y]$. $\square$

The test has a direct use on designs where $t_2$ is approximated by elements whose $p$-power is a polynomial in $t_1$.

**Corollary 9.80.5 (forward relations and continuity).** Assume the data of T5-R, and let $\partial_1$ be bounded with the constant $C$. Let $a \in \mathbb{M}$, $e \ge 0$ and $r \in K_0[T]$ with $a^{p^e} = r(t_1)$. Then
$$p^e\,\nu(t_2 - a) \le \nu(r'(t_1)) + C.$$

Status: a result of this project, from the referee report on the ctbi research notes. The proof is elementary.

Lean: `Singularity.T5PurelyInseparableApproximation.valuation_derivative_le_of_isBoundedWith` (tamnd/singularity-lean#1160), in multiplicative values, for $a$ in the field of the derivation. The case of an element $a \in \mathbb{M}$ outside this field is not in Lean.

*Proof.* Put $y = t_2^{p^e} - r(t_1)$. It lies in $F$, and it is not $0$, because $t_2$ is transcendental over $E = K_0(t_1)$. Also $y = t_2^{p^e} - a^{p^e} = (t_2 - a)^{p^e}$, so $\nu(y) = p^e\nu(t_2 - a)$. The derivation $\partial_1$ kills $t_2^{p^e}$ and the coefficients of $r$, so $\partial_1y = -r'(t_1)$. Lemma 9.11.2, part 1, gives $\nu(r'(t_1)) \ge \nu(y) - C$. $\square$

So if $\partial_1$ is continuous, a forward relation can approximate $t_2$ well only if $r'(t_1)$ is small. In particular a relation with a nonzero linear term of small value, and with the other exponents divisible by $p$, gives a bound on $\nu(t_2 - a)$. Part E shows that the natural purely inseparable design has exactly such relations.

Reverse relations behave in the opposite way. If $t_1^{p^e}$ is close to $R(t_2)$ with $R \in K_0[T]$, then $\partial_1(t_1^{p^e} - R(t_2)) = 0$, and Corollary 9.80.5 gives no bound. This is the case of the next part.

### Part C. Continuity from purely inseparable approximation

**Proposition 9.80.6 (purely inseparable approximation and continuity).** Assume the data of T5-R, and let $t_1 \in P(L)$ be transcendental over $L$.

1. $\hat F \subseteq P(L)$, $S_L = L$, and $S_L$ is not dense in $\hat F$.
2. For each $a \in \mathbb{M}$ that is separable algebraic over $L$ with $a \notin L$, we have $\nu(t_1 - a) \le \kappa_L(a)$. So $t_1$ is not Krasner approximable over $L$. The field $F$ is not in $\mathcal K_i$, and not in (O1-K), in the order $(t_1, t_2)$.
3. $\partial_1$ is continuous, that is, $t_1 \notin \hat F^p(x, t_2)$. This is false in general, and true when $\delta(F) = 1$ (see the correction below).

Status: a result of this project from the ctbi research notes, checked by the referee report on them. Parts 1 and 2 are elementary. Part 3 is false in general (see the correction). When $\delta(F) = 1$, part 3 holds with no outside input (Corollary 9.103.17, part 1).

*Correction.* Part 3 is false. Section 9.104 gives a counterexample: the field $F_\pi$ of Setting 9.80.11 with $q_n = p$, with the data $(x, t_2, t_1)$ and $L' = L_{t_1}$ in place of $L$. Here $t_2 \in P(L')$ (Proposition 9.80.12, part 1), $t_2$ is transcendental over $L'$, and $d/dt_2$ is not continuous. The proof of part 3 fails at its use of Theorem 9.15.17, part 5, in the direction "not continuous implies $S_L$ dense". This direction rests on the forward direction of [KT18, Lemma 2.4(b)], which Section 9.104 refutes in characteristic $p$. By Corollary 9.103.17, part 1, each counterexample has $\delta(F) = 2$, and indeed $\delta(F_\pi) = 2$. Parts 1 and 2 are not affected.

This statement is not in Lean.

*Proof.* (1) The field $P(L)$ is closed (Lemma 9.80.2, part 1). It contains $L$, so it contains $x$ and $t_2$, and it contains $t_1$. So it contains $F$ and its closure $\hat F$. An element of $S_L$ lies in $\hat F \subseteq P(L)$ and is separable over $L$, so it lies in $L$ by Lemma 9.80.3. Also $L \subseteq \hat F$, so $L \subseteq S_L$. Hence $S_L = L$. If $L$ were dense in $\hat F$, then $t_1$ would lie in the closure of $L$, which is $L$. This contradicts the transcendence of $t_1$ over $L$.

(2) Let $a$ be separable algebraic over $L$, with $a \notin L$ and $\nu(t_1 - a) > \kappa_L(a)$. Lemma 9.11.1 (Krasner absorption), with $N = \hat F$, gives $a \in \hat F$. So $a \in S_L = L$, against $a \notin L$. This proves the inequality. Now let $a_n$ be separable over $L$ with $\nu(t_1 - a_n) > \kappa_L(a_n)$. By the inequality, $a_n \in L$, so $\nu(t_1 - a_n) \le \operatorname{dist}(t_1, L)$. This distance is finite, because $t_1$ does not lie in the closed field $L$. So $\nu(t_1 - a_n)$ does not tend to infinity, and $t_1$ is not Krasner approximable over $L$. By Definition 9.69.1, part 1, $F \notin \mathcal K_i$. A field of (O1-K) has $t_1$ Krasner approximable over $L$ (Theorem 9.11.17), so $F$ is not in (O1-K). Proposition 9.11.14, part 1, with part 1 above gives a second proof.

(3) When $\delta(F) = 1$, part 3 is Corollary 9.103.17, part 1. The earlier argument follows. It is not valid in general, because it uses the direction of Theorem 9.15.17, part 5, that Section 9.104 refutes (see the correction). The data are in the T5 setting of Section 9.15, because $t_1$ is transcendental over $L$. By part 1, $S_L$ is not dense in $\hat F$. Theorem 9.15.17, part 5, says that $\partial_1$ is not continuous if and only if $S_L$ is dense, where the direction "not continuous implies dense" rests on the forward direction of [KT18, Lemma 2.4(b)]. So $\partial_1$ is continuous. Lemma 9.11.11, part 1, restates this as $t_1 \notin \hat F^p(x, t_2)$. $\square$

On (O1) the same conclusion follows from the handbook by a longer chain. By Lemma 9.80.2, part 3, $t_1$ lies in the closure of $K^*$. Theorem 9.17.12, part 4, then gives $A(U) = N(U)$, and Corollary 9.15.18, part 1, read backwards, gives continuity when $\delta(F) = 1$ (Corollary 9.16.4, part 2). When $\delta(F) = 2$ this direction of Corollary 9.15.18, part 1, is open on (O). Proposition 9.80.6 needs no hypothesis (O), it gives $S_L = L$ exactly, and its exclusion of (O1-K) is elementary. Proposition 9.73.2, parts 5 and 6, lists these properties as consequences of membership in (O1-bi, cont). Proposition 9.80.6 gives a mechanism that produces them.

**Proposition 9.80.7 (two consequences).** Assume the data of T5-R.

1. Let $t_1 \in P(L)$ be transcendental over $L$, and let $t_2 \in P(L')$ be transcendental over $L'$. Then $(x, t_2, t_1)$ are also data of T5-R. The data are bi-closed, $\tau(F) = 1$, condition (C) fails, and $[\hat F : \hat F^p] = p^{m+2}$. So $F$ gives a positive answer to the third part of Question 9.11.21. The field $F$ is not in $\mathcal K_i$ in either order. If $F$ lies in (O), then $F$ lies in (O1-bi, cont), and not in (O1-K) in either order. The claims from "condition (C) fails" up to the positive answer to Question 9.11.21, and the claim that $F$ lies in (O1-bi, cont), are open (see the status line).
2. Let $t_1 \in P(L)$ be transcendental over $L$, and let $t_2 \notin \operatorname{cl}(t_1)$. Then $F$ is a CT field. So the existence of such a pair would refute (CT).

Status: a result of this project from the ctbi research notes, checked by the referee report on them, with the repair R4 of the report: the proof that the swapped data are data of T5-R. Part 1 is open. Its claims up to $\tau(F) = 1$, and the claims that $F$ is not in $\mathcal K_i$ and not in (O1-K) in either order, are elementary. The other claims used Proposition 9.80.6, part 3, in both orders, and that part is false in general (Section 9.104). Under the hypotheses of part 1, $\tau(F) = 1$, so $\partial_1$ and $\partial_2$ are not both continuous (Theorem 9.93.7), and Corollary 9.103.17, part 1, in the order where the derivation is not continuous gives $\delta(F) = 2$. This value does not depend on the order (Proposition 9.101.9, part 3). Since $\tau(F) = 1$, the full $p$-degree claim contradicts Theorem 9.93.2. So part 1 holds if and only if no data satisfy its hypotheses, which is Question 9.80.18, part 2. Part 2 needs no outside input. Its hypotheses give $F \subseteq \operatorname{cl}(t_2)$, $F \not\subseteq \operatorname{cl}(t_1)$ and $\tau(F) = 1$, so $\delta(F) = 1$ (Remark 9.103.12), and Corollary 9.103.17, part 1, gives the continuity of $\partial_1$. No pair with the hypotheses of part 2 exists (Corollary 9.93.11, part 2).

This statement is not in Lean.

*Proof.* (1) First, $(x, t_2, t_1)$ are data of T5-R. The extension $F/K_0$ is immediate, because $E/K_0$ and $F/E$ are immediate. So the intermediate field $K_0(t_2)$ is immediate over $K_0$, and $F$ is immediate over $K_0(t_2)$, since all three fields have the value group $\Gamma$ and the residue field $k$. The elements $t_1, t_2$ are algebraically independent over $K_0$. Finally, $\operatorname{dist}(t_1, K_0(t_2)) = \operatorname{dist}(t_1, L)$, because $K_0(t_2)$ is dense in $L$, and this is finite, because $t_1$ does not lie in the closed field $L$. The other items of Definition 9.1.1 are symmetric in $t_1$ and $t_2$. We cannot use Theorem 9.11.10 here, because $F$ is not assumed to lie in (O).

By Lemma 9.80.2, part 2, $t_1 \in P(L) \subseteq \operatorname{cl}(t_2)$, so $F \subseteq \operatorname{cl}(t_2)$. In the same way $F \subseteq \operatorname{cl}(t_1)$. So the data are bi-closed and $\tau(F) \le 1$. By Proposition 9.8.6, $\tau(F) \ne 0$, so $\tau(F) = 1$. Proposition 9.80.6, part 3, gives that $\partial_1$ is continuous. The same proposition for the data $(x, t_2, t_1)$ gives that $\partial_2$ is continuous. These two steps are not valid, because Proposition 9.80.6, part 3, is false in general (see the status line). Lemma 9.11.11, part 2, gives $[\hat F : \hat F^p] = p^{m+2}$, and Lemma 9.11.11, part 3, gives that (C) fails. Proposition 9.80.6, part 2, in both orders shows that $F$ is in $\mathcal K_i$ in neither order. If $F$ lies in (O), Proposition 9.73.2, (b) implies (a), puts $F$ in (O1-bi, cont), and the same part 2 excludes (O1-K) in both orders.

(2) As in part 1, $F \subseteq \operatorname{cl}(t_2)$ and $\tau(F) = 1$. Since $t_2 \notin \operatorname{cl}(t_1)$, we have $F \not\subseteq \operatorname{cl}(t_1)$. So $\delta(F) = 1$ by Remark 9.103.12, and Corollary 9.103.17, part 1, gives that $\partial_1$ is continuous. Theorem 9.12.2, part 1, gives that $\partial_2$ is continuous. Lemma 9.11.11, part 2, gives full $p$-degree. The data are not bi-closed. So $F$ is a CT field (Definition 9.73.1, part 1), and (CT) fails (Definition 9.73.1, part 2). Remark 9.103.12 also shows that $\partial_1$ is not continuous, so no such pair exists. $\square$

Part 2 is the one-derivation form of (CT) after Definition 9.73.1, with a mechanism for the continuity of $\partial_1$. Compare the field $F_{ex}$ of Theorem 9.71.8. There $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$, but $t_1$ is recovered from $U$ by separable roots of additive polynomials (Step 8 of the proof of Theorem 9.71.8). These roots make $S_L$ dense and $\partial_1$ not continuous. Part 2 says: if the reverse approximation of $t_1$ from $L$ could be made purely inseparable, with the forward non-closure kept, the field would be a CT field.

The next lemma shows what such a reverse approximation must look like. Its approximants must have a large degree.

**Lemma 9.80.8 (the reverse degree bound).** Let $u, v \in \mathbb{M}$. For $n \ge 1$ let $y_n \in \mathbb{M}$, $e_n \ge 0$ and $r_n \in K_0[T]$ of degree $D_n \ge 1$ with leading coefficient $c_n$, and let $y_n^{p^{e_n}} = r_n(u)$. Then
$$\frac{p^{e_n}\nu(v - y_n) - \nu(c_n)}{D_n} \le \operatorname{dist}\big(u, K_0(v)^{ac}\big)$$
for each $n$. So if the left side has the supremum $\infty$ over $n$, then $u \in \operatorname{cl}(v)$. If $u \notin \operatorname{cl}(v)$, the left side is bounded above, for every such family.

Status: a result of this project from the ctbi research notes, checked by the referee report on them, with the repair R10 of the report: the form with the supremum and the contrapositive bound. The proof is elementary.

This statement is not in Lean.

*Proof.* Put $g_n(T) = r_n(T) - v^{p^{e_n}}$. It lies in $K_0(v)[T]$, it has degree $D_n$ and the leading coefficient $c_n$, because $D_n \ge 1$. Also
$$g_n(u) = y_n^{p^{e_n}} - v^{p^{e_n}} = (y_n - v)^{p^{e_n}}.$$
Factor $g_n = c_n\prod_{i=1}^{D_n}(T - \xi_i)$ with $\xi_i \in K_0(v)^{ac} \subseteq \mathbb{M}$. Then
$$p^{e_n}\nu(v - y_n) = \nu(c_n) + \sum_{i=1}^{D_n}\nu(u - \xi_i).$$
So some root $\xi_i$ has $\nu(u - \xi_i) \ge (p^{e_n}\nu(v - y_n) - \nu(c_n))/D_n$. This value is at most $\operatorname{dist}(u, K_0(v)^{ac})$. By Lemma 9.8.2, part 3, the distance is $\infty$ exactly when $u \in \operatorname{cl}(v)$. $\square$

Apply the lemma with $(u, v) = (t_2, t_1)$ to a family of approximants $y_n$ of $t_1$ with $y_n^{p^{e_n}} = r_n(t_2)$. If the degrees $D_n$ grow more slowly than $p^{e_n}\nu(t_1 - y_n) - \nu(c_n)$, then $t_2 \in \operatorname{cl}(t_1)$, and the data are bi-closed. So a field as in Proposition 9.80.7, part 2, needs reverse approximants whose degrees grow at least as fast as $p^{e_n}\nu(t_1 - y_n)$, up to the correction $\nu(c_n)$. Whether this can be arranged with $t_1 \in P(L)$ is open.

### Part D. Data of Theorem 9.4.6 and Frobenius roots

This part treats two routes to (CT$_{bi}$) that Section 9.73 leaves open. The first asks whether full $p$-degree and bi-closedness force a datum of Theorem 9.4.6. The second asks whether Frobenius roots of $F$ help Temkin's theorem (Proposition 9.73.9).

Recall from Proposition 9.69.7 that a datum $(B, \eta)$ of Theorem 9.4.6 is *oblique* if $K_0 \not\subseteq B^{ac}$. We call it *non-oblique* otherwise.

**Proposition 9.80.9 (a non-oblique datum is an exchange failure).** Assume the data of T5-R with $\tau(F) = 1$, and let $i \in \{1, 2\}$ have $F \subseteq \operatorname{cl}(t_i)$. Let $(B, \eta)$ be a non-oblique datum of Theorem 9.4.6 for $F$: $k \subseteq B \subseteq F$, $\eta \in F^h$, $F \subseteq h(B(\eta))$, M($B(\eta)$), $\operatorname{dist}(\eta, B^{ac}) < \infty$, and $K_0 \subseteq B^{ac}$. Then:

1. $\eta$ is transcendental over $B$, $\operatorname{trdeg}_kB = m + 1$, and there is $b \in B$ with $B^{ac} = K_0(b)^{ac}$.
2. $F \not\subseteq \operatorname{cl}(b)$, and $\eta \notin \operatorname{cl}(b)$.
3. If $b \notin \operatorname{cl}(\emptyset)$, then the exchange property fails at $(b, t_i)$ inside $F$: $b \in \operatorname{cl}(t_i) \setminus \operatorname{cl}(\emptyset)$ and $t_i \notin \operatorname{cl}(b)$.
4. If $b \in \operatorname{cl}(\emptyset)$, then $F \subseteq \operatorname{cl}(\eta)$.

Status: a result of this project from the ctbi research notes, checked by the referee report on them, with the repair R7 of the report: the last sentence of part 3 of the notes is removed, and the statement is placed next to Proposition 9.69.7, part 2. The notes assume $K_0 \subseteq B$. The proof is the same under $K_0 \subseteq B^{ac}$. The proof is elementary.

This statement is not in Lean.

*Proof.* (1) If $\eta$ were algebraic over $B$, then $\eta \in B^{ac}$ and $\operatorname{dist}(\eta, B^{ac}) = \infty$. So $\eta$ is transcendental over $B$. The field $F$ is algebraic over $B(\eta)$, and $B(\eta) \subseteq F^h$, which is algebraic over $F$. So $\operatorname{trdeg}_kB + 1 = \operatorname{trdeg}_kF = m + 2$. Since $K_0 \subseteq B^{ac}$, the field $K_0(B)$ is algebraic over $B$, so $\operatorname{trdeg}_kK_0(B) = m + 1 > m = \operatorname{trdeg}_kK_0$. So some $b \in B$ is transcendental over $K_0$. Then $K_0(B)$ is algebraic over $K_0(b)$, and $B^{ac} = K_0(B)^{ac} = K_0(b)^{ac}$.

(2) By part 1, $\operatorname{cl}(b)$ is the closure of $B^{ac}$. Since $\operatorname{dist}(\eta, B^{ac}) < \infty$, $\eta \notin \operatorname{cl}(b)$. Suppose $F \subseteq \operatorname{cl}(b)$. The field $\operatorname{cl}(b)$ is algebraically closed (Lemma 9.8.2, part 1), so it contains $F^h$, which is algebraic over $F$. So it contains $\eta$, a contradiction.

(3) We have $b \in F \subseteq \operatorname{cl}(t_i)$. If $t_i \in \operatorname{cl}(b)$, then $\operatorname{cl}(t_i) \subseteq \operatorname{cl}(b)$ (Lemma 9.8.2, part 1), so $F \subseteq \operatorname{cl}(b)$, against part 2. With $b \notin \operatorname{cl}(\emptyset)$ this is the failure of exchange at $(b, t_i)$.

(4) If $b \in \operatorname{cl}(\emptyset)$, then $b \in \operatorname{cl}(\eta)$. The field $F$ is algebraic over $B(\eta)$, and $B$ is algebraic over $K_0(b)$, so $F \subseteq K_0(b, \eta)^{ac} \subseteq \operatorname{cl}(b, \eta)$. By Lemma 9.8.2, part 1, $\operatorname{cl}(b, \eta) = \operatorname{cl}(\eta)$. $\square$

A field of (O) has no datum of Theorem 9.4.6 at all (Definition 9.10.15, condition 3). So Proposition 9.80.9 is used in the other direction. A route that supposes $F$ in (O1-bi, cont) and tries to produce a datum, in order to contradict condition 3, must produce one of three things: an oblique datum, a non-oblique datum with $b \in \operatorname{cl}(\emptyset)$, or an exchange failure inside $F$. The last one would refute (EX-O) at $F$. On a cl-rigid field only oblique data occur (Proposition 9.69.7, part 2), and the proof of that part contains the argument of parts 1 and 2 above. Proposition 9.80.9 is the companion statement for fields that need not be cl-rigid. On $F_{ex}$ every datum has a base that is not closed (Theorem 9.83.19, part 1), in accord with part 2.

**Proposition 9.80.10 (Frobenius roots give no new case).** Let $F$ be a field of the data of T5-R, and let $n \ge 0$. Put $F' = F^{1/p^n}$, with the data $(x^{1/p^n}, t_1^{1/p^n}, t_2^{1/p^n})$ over $K'_0 = k(x^{1/p^n})$, and with the valuation $\nu' = p^n\nu$. Then $F'$ is a field of the data of T5-R. It lies in the same cell as $F$, and it lies in each of the classes (O), (O1), (O1-K), (O1-W), (O1-bi, cont), (O1-bi, disc) and $\mathcal K_i$ if and only if $F$ does. Also M($F'$) holds if and only if M($F$) holds.

Status: a result of this project from the ctbi research notes, checked by the referee report on them, with the repair R11 of the report: the list of the transported notions. The proof is elementary. The transfer of M is the one in the proof of Proposition 9.73.9.

This statement is not in Lean.

*Proof.* The map $\varphi : y \mapsto y^{p^n}$ is an automorphism of the perfect field $\mathbb{M}$. It is semilinear over the automorphism $c \mapsto c^{p^n}$ of the perfect field $k$, and $\nu(\varphi(y)) = p^n\nu(y)$. So $\varphi$ is an isometry from $(\mathbb{M}, \nu')$ onto $(\mathbb{M}, \nu)$, where $\nu' = p^n\nu$ is equivalent to $\nu$. It maps $F'$ onto $F$, $K'_0$ onto $K_0$, and the data of $F'$ to the data of $F$. We list what it carries over.

- Values, value groups and residue fields: the value group of $F'$ for $\nu'$ is $\Gamma$, the residue field is $k$, and the values of $x^{1/p^n}$ for $\nu'$ are those of $x$ for $\nu$. So the conditions of Definition 9.1.1 hold for $F'$, and the distances of $F'$ for $\nu'$ are those of $F$ for $\nu$. In particular $\lambda_2(F') = \lambda_2(F) < \infty$.
- Completions, closures and the operator $\operatorname{cl}$: $\varphi$ is a homeomorphism, and it maps algebraic closures to algebraic closures. So it maps $\hat{F'}$ to $\hat F$, $L_{u}$ (formed over $K'_0$) to $L_{\varphi(u)}$, and $\operatorname{cl}(S)$ to $\operatorname{cl}(\varphi(S))$. Hence $\tau$ and bi-closedness are kept.
- Henselizations, separable and purely inseparable closures, conjugates and the constants $\kappa$: $\varphi$ is a field isomorphism, so it keeps all of them, and $\kappa$ is scaled by $p^n$. So Krasner approximability and the sets $S_L$, $A(U)$ and $N(U)$ are kept.
- $p$-degrees and derivations: $\varphi$ maps $\hat{F'}^p$ to $\hat F^p$. If $\partial'_1$ is the derivation of $F'$ over $k(x^{1/p^n}, t_2^{1/p^n})$ with $\partial'_1t_1^{1/p^n} = 1$, then $\varphi \circ \partial'_1 \circ \varphi^{-1}$ is a derivation of $F$ over $U$ that sends $t_1$ to $1$, so it is $\partial_1$. The values of $\partial'_1y$ and $y$ are scaled by the same factor, so $\partial'_1$ is bounded if and only if $\partial_1$ is. The same holds for $\partial_2$.
- Good pairs, condition (C), Setting S, the cells, and data of Theorem 9.4.6: each is defined by fields, closures, distances, henselizations and M of subfields. A datum $(B, \eta)$ of $F'$ goes to the datum $(\varphi(B), \varphi(\eta))$ of $F$, and conversely.
- M: $\varphi$ maps the valuation ring of $F'$ onto that of $F$. A $k$-model of $F'$ goes, after the twist by the automorphism $c \mapsto c^{p^n}$ of $k$, to a $k$-model of $F$, and regular and $k$-smooth centers go to regular and $k$-smooth centers, as in the proof of Proposition 9.73.9.

Each class in the statement is defined by these notions, so it is kept. $\square$

So a Frobenius root of $F$ is no new test case. Temkin's inseparable local uniformization (Volume 5, Theorem 4.1.1) produces fields $F \subsetneq L_1 \subsetneq F^{1/p^n}$ when $F$ has no regular center (Proposition 9.73.9). The paragraph after Proposition 9.73.9 then needs a descent along the purely inseparable step from $G = L_1^{p^n}$ to $F$, and $G$ is not dense in $F$ (Lemma 9.73.4, part 2). The completion $\hat G$ has full $p$-degree, because $\hat F$ is finite over $\hat G$ and the $p$-degree does not change under finite extensions (Lemma 9.8.18). So the alteration lands in a field of the same kind, and not in cell 3.

### Part E. The model $F_\pi$

We now test the mechanism of Part C on an explicit field. The field $F_{ex}$ of Section 9.71 approximates $t_2$ by a separable tower over $E$. Here we replace the separable tower by a purely inseparable one. The result is always bi-closed, so it can only be a candidate for (O1-bi, cont). We show that it fails for every $p$.

In this part the letters $q_n$, $Q_n$, $\theta_n$, $\mu_n$, $m_n$, $s_j$, $a_n$ and $\rho_n$ have the meanings of Setting 9.80.11 below. They are not those of Setting 9.71.6.

**Setting 9.80.11 (the field $F_\pi$).** Keep the first paragraph of Setting 9.71.6: $m \ge 2$, $k$ is algebraically closed of characteristic $p$, $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$ with $\gamma_1, \dots, \gamma_m$ linearly independent over $\mathbb{Q}$, $H = k((t^\Gamma))$, $\mathbb{M} = k((t^{\mathbb{Q}\Gamma}))$, $x_i = t^{\gamma_i}$ and $K_0 = k(x)$. Each monomial $t^\gamma$ with $\gamma \in \Gamma$ lies in $K_0$, and $\Gamma$ is dense in $\mathbb{R}$, because $m \ge 2$. Choose the following.

- (a) Powers $q_n \ge p$ of $p$ for $n \ge 1$. Put $Q_0 = 1$ and $Q_n = q_1 \cdots q_n$. So $Q_n/Q_j \ge p^{n-j}$ for $j \le n$.
- (b) Elements $\beta_i \in Q_{i-1}\Gamma$ for $i \ge 1$, strictly increasing, with $\beta_1 > 0$ and a real limit $\zeta$.
- (c) $t_1 = \sum_{i \ge 1}t^{\beta_i}$ and $d_j = \sum_{i \le j}t^{\beta_i} \in K_0$ for $j \ge 0$.
- (d) $s_j = \sum_{i > j}t^{\beta_i/Q_j}$ for $j \ge 1$.
- (e) Elements $\theta_n \in \Gamma$ with $\theta_n \ge 0$ for $n \ge 1$. Put $\mu_0 = 0$, $\mu_n = \theta_1 + \dots + \theta_n$ and $m_n = t^{\mu_n} \in K_0$.
- (f) $\rho_j = \mu_{j-1} + \beta_{j+1}/Q_j$ for $j \ge 1$. We assume that $(\rho_j)$ is strictly increasing and that $\mu_n \to \infty$.
- (g) $a_0 = 0$, $a_n = \sum_{j=1}^nm_{j-1}s_j$ and $t_2 = \sum_{j \ge 1}m_{j-1}s_j$.
- (h) $F_\pi = K_0(t_1, t_2)$, with the restriction of $\nu$.

We also put
$$r_n(T) = \sum_{j=1}^nm_{j-1}^{Q_n}(T - d_j)^{Q_n/Q_j}, \qquad w_n = t_2^{Q_n} - r_n(t_1), \qquad V_n = Q_n\Big(\theta_n + \frac{\beta_{n+2}}{Q_{n+1}}\Big),$$
and, for $n \ge 2$,
$$\omega_n = \max_{1 \le j < n}\frac{Q_n(\mu_{n-1} - \mu_{j-1})}{Q_n/Q_j - 1},$$
with $\omega_1 = -\infty$.

Status: a construction of this project from the ctbi research notes, checked by the referee report on them. The element $w_n$ is the element $W_n$ of the report.

Lean: the polynomial $r_n$ is `Singularity.T5PurelyInseparableApproximation.relationPoly` (tamnd/singularity-lean#1160). The construction of $F_\pi$ in the Hahn field is not in Lean. The Lean theorems take the relations and the values of $F_\pi$ as hypotheses.

The setting is consistent. Since $\beta_i \in Q_{i-1}\Gamma \subseteq Q_j\Gamma$ for $i > j$, each exponent $\beta_i/Q_j$ lies in $\Gamma$, so $s_j \in H$. The Frobenius map of $H$ acts on exponents and coefficients, and all coefficients are $1$, so
$$s_j^{Q_j} = \sum_{i > j}t^{\beta_i} = t_1 - d_j, \qquad \nu(s_j) = \frac{\beta_{j+1}}{Q_j}.$$
Since $0 < \beta_{j+1}/Q_j < \zeta$ and $\mu_{j-1} \to \infty$, we get $\rho_j \to \infty$. The term $m_{j-1}s_j$ has the value $\rho_j$ and the leading coefficient $1$. The values $\rho_j$ strictly increase to $\infty$, so each bounded set of exponents meets the supports of only finitely many terms. So the sum $t_2$ exists in $H$, and
$$\nu(t_2 - a_n) = \rho_{n+1}.$$
By Lemma 9.5.47, $t_1$ is transcendental over $K_0$, $K_0(t_1)/K_0$ is immediate, $\nu(t_1 - d_j) = \beta_{j+1}$, and $\operatorname{dist}(t_1, K_0) = \zeta$.

*Example.* Admissible choices exist for every $p$. Take $q_n = p$ for all $n$, so $Q_n = p^n$. Choose $\beta_i \in p^{i-1}\Gamma$ with $\max(\beta_{i-1}, 1 - 1/i) < \beta_i < 1$, which is possible because $p^{i-1}\Gamma$ is dense. Then $\beta_i$ increases to $\zeta = 1$. Choose $\theta_n \in \Gamma$ with $\theta_n > 1$. Then $\mu_n \ge n$, and
$$\rho_{j+1} - \rho_j = \theta_j + \frac{\beta_{j+2}}{Q_{j+1}} - \frac{\beta_{j+1}}{Q_j} > \theta_j - 1 > 0.$$

The first fact is that $F_\pi$ is bi-closed, whatever the choices.

**Proposition 9.80.12 ($F_\pi$ is bi-closed).** Keep Setting 9.80.11.

1. $t_2 \in P(L')$, so $t_2 \in \operatorname{cl}(t_1)$.
2. For each $n \ge 1$, $a_n^{Q_n} = r_n(t_1)$, and $w_n = (t_2 - a_n)^{Q_n}$, so $\nu(w_n) = Q_n\rho_{n+1}$. The polynomial $r_n$ lies in $K_0[T]$, it is monic of degree $Q_n/Q_1$, and $r_n = \Lambda_n - c_n$ with $c_n \in K_0$ and the additive polynomial
$$\Lambda_n(T) = \sum_{j=1}^nm_{j-1}^{Q_n}T^{Q_n/Q_j}.$$
Its derivative is the constant $r_n' = m_{n-1}^{Q_n} \ne 0$.
3. $t_1 \in \operatorname{cl}(t_2)$. So $F_\pi \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. When $(x, t_1, t_2)$ are data of T5-R, they are bi-closed, $\tau(F_\pi) = 1$, and $F_\pi$ is not a CT field.

Status: a result of this project from the ctbi research notes, checked by the referee report on them. The proof is elementary.

Lean: part 2 is in Lean for any choice of the data: `Singularity.T5PurelyInseparableApproximation.pow_sum_eq_aeval` ($a_n^{Q_n} = r_n(t_1)$), `Singularity.T5PurelyInseparableApproximation.sub_aeval_relationPoly_eq` ($w_n = (t_2 - a_n)^{Q_n}$), `Singularity.T5PurelyInseparableApproximation.relationPoly_eq` ($r_n = \Lambda_n - c_n$), `Singularity.T5PurelyInseparableApproximation.derivative_relationPoly_eq` (the derivative is a constant) and `Singularity.T5PurelyInseparableApproximation.monic_relationPoly` ($r_n$ is monic of degree $Q_n/Q_1$). The form for $F_\pi$ is `Singularity.T5PurelyInseparableApproximation.pow_eq_aeval_of_relations` and `Singularity.T5PurelyInseparableApproximation.derivative_relationPoly_of_strictMono` (tamnd/singularity-lean#1160). These theorems take the relations $s_j^{Q_j} = t_1 - d_j$ as hypotheses. The value $\nu(w_n)$, and parts 1 and 3, are not in Lean.

*Proof.* (1) We have $s_j^{Q_j} = t_1 - d_j \in K_0(t_1)$, so $s_j \in L'^{1/p^\infty}$, and $a_n \in L'^{1/p^\infty}$. Since $\nu(t_2 - a_n) = \rho_{n+1} \to \infty$, $t_2 \in P(L')$. Lemma 9.80.2, part 2, gives $t_2 \in \operatorname{cl}(t_1)$.

(2) Raising to the power $Q_n$ is additive, and $Q_n/Q_j$ is a power of $p$. So
$$a_n^{Q_n} = \sum_{j=1}^nm_{j-1}^{Q_n}s_j^{Q_n} = \sum_{j=1}^nm_{j-1}^{Q_n}(t_1 - d_j)^{Q_n/Q_j} = r_n(t_1).$$
Then $w_n = t_2^{Q_n} - a_n^{Q_n} = (t_2 - a_n)^{Q_n}$. Also $(T - d_j)^{Q_n/Q_j} = T^{Q_n/Q_j} - d_j^{Q_n/Q_j}$, which gives $r_n = \Lambda_n - c_n$ with $c_n = \sum_jm_{j-1}^{Q_n}d_j^{Q_n/Q_j}$. The term with $j = 1$ has the largest degree $Q_n/Q_1$ and the coefficient $m_0^{Q_n} = 1$. For $j < n$ the exponent $Q_n/Q_j$ is a positive power of $p$, so the derivative of $T^{Q_n/Q_j}$ is $0$. The term with $j = n$ is $m_{n-1}^{Q_n}T$.

(3) Apply Lemma 9.80.8 with $u = t_1$, $v = t_2$, $y_n = a_n$, $p^{e_n} = Q_n$, $r_n$ of part 2, $D_n = Q_n/Q_1$ and $c_n = 1$. The left side of the lemma is
$$\frac{Q_n\rho_{n+1}}{Q_n/Q_1} = Q_1\rho_{n+1} \to \infty.$$
So $t_1 \in \operatorname{cl}(t_2)$. With part 1 this gives $F_\pi \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, so $\tau(F_\pi) \le 1$, and Proposition 9.8.6 gives $\tau(F_\pi) = 1$. A CT field has data that are not bi-closed. $\square$

So $F_\pi$ could only be a member of (O1-bi, cont), never a CT field. The next theorem rules this out. The derivative $r_n' = m_{n-1}^{Q_n}$ is exactly the linear term that Corollary 9.80.5 warns about.

**Theorem 9.80.13 ($\partial_1$ is unbounded on $F_\pi$).** Keep Setting 9.80.11, with any $p$ and any admissible choices.

1. $V_n > Q_n\theta_n \ge p^n\theta_n$, and $\sup_nV_n = \infty$.
2. Assume that $t_1$ and $t_2$ are algebraically independent over $K_0$, and let $\partial_1$ be the derivation of $F_\pi$ over $K_0(t_2)$ with $\partial_1t_1 = 1$. Then $w_n \in F_\pi$, $\partial_1w_n = -m_{n-1}^{Q_n}$, and
$$\nu(\partial_1w_n) - \nu(w_n) = -V_n.$$
So $\partial_1$ is not bounded, and it is not continuous.
3. Under the hypothesis of part 2, $t_1$ lies in the closure of $F_\pi^p(x)$, which is $\hat F_\pi^p(x)$. So $t_1 \in \hat F_\pi^p(x) \subseteq \hat F_\pi^p(x, t_2)$.
4. If $(x, t_1, t_2)$ are data of T5-R, then $[\hat F_\pi : \hat F_\pi^p] \le p^{m+1}$. So $F_\pi$ never has full $p$-degree, and it never lies in (O1-bi, cont).

Status: a result of this project, from the referee report on the ctbi research notes (Proposition N of the report). It replaces the claim of the notes that the full $p$-degree of $F_\pi$ is open for $p = 2$. Part 1 is from the notes. The proof is elementary.

Lean: part 1 is `Singularity.T5PurelyInseparableApproximation.lt_mul_add` and `Singularity.T5PurelyInseparableApproximation.exists_lt_mul_add` (tamnd/singularity-lean#1160). Part 2 is `Singularity.T5PurelyInseparableApproximation.map_sub_aeval_relationPoly` ($\partial_1w_n = -m_{n-1}^{Q_n}$), `Singularity.T5PurelyInseparableApproximation.not_isBoundedWith` and `Singularity.T5PurelyInseparableApproximation.not_isBoundedWith_of_relations` ($\partial_1$ is not bounded) (tamnd/singularity-lean#1160). The Lean form of part 2 takes the relations $s_j^{Q_j} = t_1 - d_j$, the values of the $m_j$ and the values $\nu(t_2 - a_n) = \rho_{n+1}$ as hypotheses, since the construction of $F_\pi$ is not in Lean. The claim that $\partial_1$ is not continuous is not stated separately. Of part 3, the identity of the proof is `Singularity.T5PurelyInseparableApproximation.add_div_eq_of_relations`. The claim of part 3 on the closure, and part 4, are not in Lean.

*Proof.* (1) Since $\beta_{n+2} > 0$ and $Q_n \ge p^n$, we have $V_n > Q_n\theta_n \ge p^n\theta_n$. If $V_n \le C$ for all $n$, then $\theta_n \le Cp^{-n}$, and $\mu_n \le C\sum_{i \ge 1}p^{-i}$ stays bounded. This contradicts $\mu_n \to \infty$.

(2) The element $w_n = t_2^{Q_n} - r_n(t_1)$ is a polynomial in $t_1$ and $t_2$ over $K_0$, so it lies in $F_\pi$. It is not $0$, by the algebraic independence. The derivation $\partial_1$ kills $K_0$ and $t_2$, so $\partial_1w_n = -r_n'(t_1) = -m_{n-1}^{Q_n}$ by Proposition 9.80.12, part 2. Hence $\nu(\partial_1w_n) = Q_n\mu_{n-1}$. Also $\nu(w_n) = Q_n\rho_{n+1} = Q_n(\mu_n + \beta_{n+2}/Q_{n+1})$. So
$$\nu(\partial_1w_n) - \nu(w_n) = -Q_n\Big(\theta_n + \frac{\beta_{n+2}}{Q_{n+1}}\Big) = -V_n.$$
If $\partial_1$ were bounded with a constant $C$, then $V_n \le C$ for all $n$, against part 1. Lemma 9.11.2, part 1, shows that $\partial_1$ is not continuous.

(3) Divide $w_n = t_2^{Q_n} - \sum_{j < n}m_{j-1}^{Q_n}(t_1 - d_j)^{Q_n/Q_j} - m_{n-1}^{Q_n}(t_1 - d_n)$ by $m_{n-1}^{Q_n}$. This gives
$$t_1 + \frac{w_n}{m_{n-1}^{Q_n}} = \frac{t_2^{Q_n} - \sum_{j < n}m_{j-1}^{Q_n}(t_1 - d_j)^{Q_n/Q_j}}{m_{n-1}^{Q_n}} + d_n.$$
The exponents $Q_n$ and $Q_n/Q_j$ with $j < n$ are positive powers of $p$, so $t_2^{Q_n}$ and $(t_1 - d_j)^{Q_n/Q_j}$ lie in $F_\pi^p$. The elements $m_{j-1}$ and $d_n$ lie in $K_0 \subseteq F_\pi^p(x)$, since $k$ is perfect. So the right side lies in $F_\pi^p(x)$. The left side differs from $t_1$ by an element of the value $V_n$. By part 1 there are $n$ with $V_n$ as large as we like. So $t_1$ lies in the closure of $F_\pi^p(x)$. The Frobenius map is a homeomorphism of $\mathbb{M}$ onto itself, so the closure of $F_\pi^p$ is $\hat F_\pi^p$, which is complete. The field $\hat F_\pi^p(x)$ is a finite extension of it, because $x_i^p \in \hat F_\pi^p$. So it is complete and closed in $\mathbb{M}$, and it is the closure of $F_\pi^p(x)$.

(4) By part 2 and Lemma 9.11.11, part 2, $[\hat F_\pi : \hat F_\pi^p] < p^{m+2}$. The $p$-degree is a power of $p$, so it is at most $p^{m+1}$. A field of (O1-bi, cont) has full $p$-degree (Proposition 9.73.2, (b)). $\square$

Part 3 also gives a second proof of part 2, through Lemma 9.11.11, part 1, when the data are data of T5-R. The constant $V_n$ is the gap between the forward approximation $a_n$ of $t_2$ and the size of the linear term of $r_n$. It is unbounded because $\mu_n$ must tend to infinity, and $\mu_n$ is what makes the radius $\rho_n$ tend to infinity. So the defect is built into the design.

Next we give a criterion for $F_\pi$ to be a field of the data of T5-R.

**Proposition 9.80.14 (the transcendence criterion).** Keep Setting 9.80.11.

1. $t_2$ is algebraic over $L'$ if and only if $t_2^{p^e} \in L'$ for some $e \ge 0$.
2. If $t_1 \notin L'^p(x)$, then $t_2$ is transcendental over $L'$. Then $t_1$ and $t_2$ are algebraically independent over $K_0$, and $(x, t_1, t_2)$ are data of T5-R for $F_\pi$.
3. $L' = L'^p(x, t_1)$. So $t_1 \notin L'^p(x)$ holds if and only if $[L' : L'^p] = p^{m+1}$.

Status: a result of this project from the ctbi research notes, checked by the referee report on them. Part 3 uses Lemma 9.8.19 and the argument of Proposition 9.8.20. The proof is elementary. Part 4 of the notes is left out, because its hypothesis never holds (Theorem 9.80.13).

This statement is not in Lean.

*Proof.* (1) By Proposition 9.80.12, part 1, $t_2 \in P(L')$. If $t_2$ is algebraic over $L'$, Lemma 9.80.3, part 1, gives $t_2^{p^e} \in L'$ for some $e$. The converse is clear.

(2) Suppose that $t_2$ is algebraic over $L'$, and choose $e$ with $t_2^{p^e} \in L'$, by part 1. Let $n \ge e + 1$. Then $Q_n \ge p^n \ge p^{e+1}$, and $t_2^{Q_n} = (t_2^{p^e})^{Q_n/p^e}$ lies in $L'^p$, since $Q_n/p^e$ is a positive power of $p$. As in the proof of Theorem 9.80.13, part 3,
$$t_1 + \frac{w_n}{m_{n-1}^{Q_n}} = \frac{t_2^{Q_n} - \sum_{j < n}m_{j-1}^{Q_n}(t_1 - d_j)^{Q_n/Q_j}}{m_{n-1}^{Q_n}} + d_n.$$
Now $t_1 - d_j \in L'$, so $(t_1 - d_j)^{Q_n/Q_j} \in L'^p$ for $j < n$, and the right side lies in $L'^p(x)$. The left side differs from $t_1$ by an element of the value $V_n$. By Theorem 9.80.13, part 1, there are $n \ge e + 1$ with $V_n$ as large as we like. So $t_1$ lies in the closure of $L'^p(x)$. The field $L'^p$ is complete, since Frobenius multiplies values by $p$, and $L'^p(x)$ is finite over it, so it is closed. Hence $t_1 \in L'^p(x)$, against the hypothesis. So $t_2$ is transcendental over $L'$, and so over $K_0(t_1)$. With Lemma 9.5.47 this gives the algebraic independence.

We check Definition 9.1.1. The field $F_\pi$ lies in $H$, which has the value group $\Gamma$ and the residue field $k$, so $F_\pi$ is immediate over $K_0$, and so over $E = K_0(t_1)$. By Lemma 9.5.47, $t_1$ is transcendental over $K_0$ and $E/K_0$ is immediate. The values of $x$ are linearly independent over $\mathbb{Q}$. Finally $\lambda_2 = \operatorname{dist}(t_2, E) \le \operatorname{dist}(t_2, L')$, and this is finite, because $t_2$ does not lie in the closed field $L'$.

(3) The field $L'^p(x, t_1)$ is finite over the complete field $L'^p$, so it is closed. It contains $K_0(t_1)$, since $k = k^p$. So it contains $L'$, and $L' = L'^p(x, t_1)$. The field $L'$ is a valued extension of $K_0$ with the value group $\Gamma$, so $x$ is $p$-independent in $L'$ (Lemma 9.8.19), and $[L'^p(x) : L'^p] = p^m$. So $[L' : L'^p]$ is $p^m$ if $t_1 \in L'^p(x)$, and $p^{m+1}$ otherwise. $\square$

The hypothesis of part 2 is about the one-generator field $L' = L_{t_1}$ alone, with $t_1 = \sum_it^{\beta_i}$. Whether it holds is open. Section 9.104 treats the case $q_n = p$.

For $p \ge 3$ the same coset argument as in Step 8 of the proof of Theorem 9.71.8 gives more: the separable elements over $L$ are dense in $\hat F_\pi$. This is a second proof of Theorem 9.80.13, part 2, for $p \ge 3$, and it places $F_\pi$ in the Krasner class.

**Proposition 9.80.15 (separable density for $p \ge 3$).** Keep Setting 9.80.11.

1. Let $n \ge 1$ with $V_n > \omega_n$. Then there is $\xi_n \in \hat F_\pi$, separable algebraic over $U$, with $\nu(t_1 - \xi_n) = V_n$ and $\kappa_U(\xi_n) \le \omega_n$. So $\xi_n \in S_L$.
2. Let the set of $n$ with $V_n > \omega_n$ be infinite, and let $V_n$ be unbounded on it. Then $S_L$ is dense in $\hat F_\pi$. If $t_1$ is transcendental over $L$, then $t_1$ is Krasner approximable over $L$.
3. If $p \ge 3$, the hypothesis of part 2 holds for all admissible choices.

Status: a result of this project from the ctbi research notes, checked by the referee report on them, with the repair R3 of the report: the derivation claim of part 2 of the notes rests on Lemma 9.11.2, part 2, and density, and not on Theorem 9.15.17. Here we leave that claim to Theorem 9.80.13. The proof is elementary. For $p = 2$ the growth estimate of part 3 fails, and the notes record numerical checks in which the test of part 1 fails at every $n$; this does not matter for the $p$-degree, by Theorem 9.80.13.

This statement is not in Lean.

*Proof.* (1) Put $g(T) = r_n(T) - t_2^{Q_n} \in U[T]$. For $\xi \in \mathbb{M}$, $r_n(\xi) - r_n(t_1) = \Lambda_n(\xi - t_1)$, because $\Lambda_n$ is additive. Since $r_n(t_1) = a_n^{Q_n}$, $\xi$ is a root of $g$ if and only if $\Lambda_n(\xi - t_1) = t_2^{Q_n} - a_n^{Q_n} = w_n$. The derivative $g' = m_{n-1}^{Q_n}$ is a nonzero constant, so $g$ has no multiple root, and it is separable. Its roots form a coset $\xi + W$, where $W$ is the group of roots of $\Lambda_n$.

*Kernel bound.* Let $\kappa \in W$ be nonzero. Put $e_j = Q_n/Q_j$, so $e_n = 1$ and $e_j \ge p$ for $j < n$. Then $m_{n-1}^{Q_n}\kappa = -\sum_{j < n}m_{j-1}^{Q_n}\kappa^{e_j}$. So some $j < n$ has $Q_n\mu_{n-1} + \nu(\kappa) \ge Q_n\mu_{j-1} + e_j\nu(\kappa)$, that is,
$$\nu(\kappa) \le \frac{Q_n(\mu_{n-1} - \mu_{j-1})}{e_j - 1} \le \omega_n.$$
For $n = 1$ we have $\Lambda_1 = T$ and $W = 0$.

*The small root.* Put $\kappa^0 = w_n/m_{n-1}^{Q_n}$. Then $\nu(\kappa^0) = Q_n\rho_{n+1} - Q_n\mu_{n-1} = V_n$. A root $\kappa$ of $\Lambda_n(\kappa) = w_n$ is a fixed point of
$$\phi(\kappa) = \kappa^0 - \sum_{j < n}c_j\kappa^{e_j}, \qquad c_j = \Big(\frac{m_{j-1}}{m_{n-1}}\Big)^{Q_n}, \quad \nu(c_j) = -Q_n(\mu_{n-1} - \mu_{j-1}).$$
Put $\varepsilon = \min_{j < n}\big((e_j - 1)V_n - Q_n(\mu_{n-1} - \mu_{j-1})\big)$, with $\varepsilon = \infty$ for $n = 1$. Since $V_n > \omega_n$, we have $\varepsilon > 0$. For $\delta \in \mathbb{M}$ with $\nu(\delta) \ge V_n$ and $j < n$,
$$\nu(c_j\delta^{e_j}) - \nu(\delta) = (e_j - 1)\nu(\delta) - Q_n(\mu_{n-1} - \mu_{j-1}) \ge \varepsilon.$$
Let $\mathcal B = \{\kappa : \nu(\kappa - \kappa^0) > V_n\}$. Each $\kappa \in \mathcal B$ has $\nu(\kappa) = V_n$, so $\nu(\phi(\kappa) - \kappa^0) \ge V_n + \varepsilon$, and $\phi(\mathcal B) \subseteq \mathcal B$. Each map $\kappa \mapsto \kappa^{e_j}$ is additive, so $\phi(\kappa) - \phi(\kappa') = -\sum_{j < n}c_j(\kappa - \kappa')^{e_j}$, and $\nu(\phi(\kappa) - \phi(\kappa')) \ge \nu(\kappa - \kappa') + \varepsilon$ for $\kappa, \kappa' \in \mathcal B$. The ball $\mathcal B$ is closed in the complete field $\mathbb{M}$. So the sequence $\phi^k(\kappa^0)$ converges to a fixed point $\kappa^* \in \mathcal B$, and $\nu(\kappa^*) = V_n$.

Put $\xi_n = t_1 + \kappa^*$. Then $g(\xi_n) = 0$ and $\nu(t_1 - \xi_n) = V_n$. The $U$-conjugates of $\xi_n$ are roots of $g$, so they are $\xi_n + \kappa$ with $\kappa \in W$, and those different from $\xi_n$ have the distance $\nu(\kappa) \le \omega_n$ from $\xi_n$. So $\kappa_U(\xi_n) \le \omega_n < V_n = \nu(t_1 - \xi_n)$. Lemma 9.11.1, with $N = \hat F_\pi$ and the field $U$, gives $\xi_n \in \hat F_\pi$. It is separable over $U \subseteq L$, so $\xi_n \in S_L$.

(2) The set $S_L$ is a field that contains $L$, so it contains $x$ and $t_2$. By part 1, $t_1$ lies in its closure. So the closure of $S_L$ is a closed field that contains $F_\pi$, and it is $\hat F_\pi$. Now let $t_1$ be transcendental over $L$. Then $t_1 \notin L$, and $\operatorname{dist}(t_1, L) < \infty$. For the $n$ of the hypothesis with $V_n > \operatorname{dist}(t_1, L)$, the element $\xi_n$ does not lie in $L$. Its $L$-conjugates are among its $U$-conjugates, so $\kappa_L(\xi_n) \le \kappa_U(\xi_n) \le \omega_n < \nu(t_1 - \xi_n)$. Along these $n$, $\nu(t_1 - \xi_n) = V_n$ is unbounded. This is Krasner approximability.

(3) Let $p \ge 3$, and suppose that the hypothesis of part 2 fails. Then there is $C \ge 0$ with $V_n \le \max(\omega_n, C)$ for all $n \ge 1$. Put $\Phi_1 = 0$ and, for $n \ge 2$,
$$\Phi_n = \max_{1 \le j < n}\frac{\theta_j + \dots + \theta_{n-1}}{p^{n-j} - 1}.$$
Since $\mu_{n-1} - \mu_{j-1} = \theta_j + \dots + \theta_{n-1} \ge 0$ and $Q_n/Q_j - 1 \ge p^{n-j} - 1$, we get $\omega_n/Q_n \le \Phi_n$. Also $C/Q_n \le Cp^{-n}$. Since $V_n/Q_n > \theta_n$, this gives
$$\theta_n < \Phi_n + Cp^{-n} \quad \text{for all } n \ge 1.$$
Put $\Psi_n = \max_{i \le n}2^i\theta_i$. For $n \ge 2$ and $1 \le j < n$, with $k = n - j$,
$$\theta_j + \dots + \theta_{n-1} \le \Psi_{n-1}\sum_{i=j}^{n-1}2^{-i} = \Psi_{n-1}2^{1-n}(2^k - 1).$$
Now $p^k - 1 = (p - 1)\sum_{i < k}p^i \ge (p - 1)(2^k - 1)$, so $(2^k - 1)/(p^k - 1) \le 1/(p - 1) \le 1/2$. Hence $\Phi_n \le \Psi_{n-1}2^{-n}$, and $2^n\theta_n < \Psi_{n-1} + C(2/p)^n$. So $\Psi_n \le \Psi_{n-1} + C(2/p)^n$, and
$$\Psi_n \le \Psi_1 + C\sum_{i \ge 1}(2/p)^i =: \Psi^* < \infty,$$
because $p \ge 3$. Then $\theta_n \le \Psi^*2^{-n}$ and $\mu_n \le \Psi^*$ for all $n$. This contradicts $\mu_n \to \infty$. $\square$

For $p = 2$ the bound $(2^k - 1)/(p^k - 1) \le 1/2$ fails, since the quotient is $1$. Computer checks with $q_n = 2$ found choices with $V_n \le \omega_n$ for all $n$ tested, so the test of part 1 can fail. We do not prove this, and no result rests on it. It does not decide the density of $S_L$ for $p = 2$. For the $p$-degree it does not matter: Theorem 9.80.13 covers every $p$.

We now place $F_\pi$ among the classes of the handbook.

**Corollary 9.80.16 (the place of $F_\pi$).** Keep Setting 9.80.11, let $(x, t_1, t_2)$ be data of T5-R, and let $t_1$ be transcendental over $L$ and $t_2$ transcendental over $L'$.

1. The data are bi-closed, $\tau(F_\pi) = 1$, (C) fails, and $\partial_1$ is not continuous.
2. $(x, t_2, t_1)$ are also data of T5-R. In the order $(t_2, t_1)$, $S_{L'} = L'$ is not dense in $\hat F_\pi$, $t_2$ is not Krasner approximable over $L'$, and $F_\pi$ is not in $\mathcal K_i$ and not in (O1-K).
3. (Corrected.) When $q_n = p$ for all $n$, $\partial_2$ is not continuous, and $[\hat F_\pi : \hat F_\pi^p] = p^m$ (Section 9.104).
4. If $p \ge 3$, then $F_\pi \in \mathcal K_i$ in the order $(t_1, t_2)$.
5. Let $F_\pi$ lie in (O). Then $F_\pi$ lies in (O1-bi, disc) in the order $(t_1, t_2)$. For $p = 2$ it lies in (O1-K) or in (O1-W, disc). For $p \ge 3$ it lies in (O1-K) $\cap$ (O1-bi), the class of (N2-K), FIN fails at $U$, and $t_1$ does not lie in the closure of $K^*$.
6. If $F_\pi$ is cl-rigid in the sense of Proposition 9.69.7, then it lies in cell 4, and for $p \ge 3$ it lies in (O1-K) if and only if it has no oblique datum of Theorem 9.4.6.

Status: a result of this project, from the referee report on the ctbi research notes, with the repairs R1 and R9 of the report. Part 3 is corrected (see the correction). All other parts are elementary, given the cited sections. For $p = 2$ we do not claim that FIN fails at $U$. Corollary 9.15.18, part 1, gives this only when $\delta(F) = 1$ (Corollary 9.16.4, part 2), and $\delta(F_\pi) = 2$ when $q_n = p$ (Section 9.104).

*Correction.* Part 3 first said that $\partial_2$ is continuous and $[\hat F_\pi : \hat F_\pi^p] = p^{m+1}$. Both claims are false when $q_n = p$ for all $n$: Section 9.104 shows that $\partial_2$ is not continuous and $[\hat F_\pi : \hat F_\pi^p] = p^m$, so $\delta(F_\pi) = 2$. The old proof applied Proposition 9.80.6, part 3, to the data $(x, t_2, t_1)$, and that part is false in general. This field is the counterexample to it. For other choices of the $q_n$ we do not claim part 3 in either form.

This statement is not in Lean.

*Proof.* (1) Bi-closedness and $\tau = 1$ are Proposition 9.80.12, part 3. We have $\lambda_1 = \zeta < \infty$ (Lemma 9.5.47), and $t_1$, $t_2$ are transcendental over $L$ and over $L'$, so (C) fails by Theorem 9.11.3, part 2. Theorem 9.80.13, part 2, gives that $\partial_1$ is not continuous.

(2) The swapped data are data of T5-R by the argument of the proof of Proposition 9.80.7, part 1. By Proposition 9.80.12, part 1, $t_2 \in P(L')$, and $t_2$ is transcendental over $L'$. Proposition 9.80.6, parts 1 and 2, for the data $(x, t_2, t_1)$ give the claims.

(3) The corrected part 3 is proved in Section 9.104. The old proof follows. It is not valid, because its first step uses Proposition 9.80.6, part 3, which is false in general. Proposition 9.80.6, part 3, for the data $(x, t_2, t_1)$ gives that $\partial_2$ is continuous, so $t_2 \notin \hat F_\pi^p(x, t_1)$ (Lemma 9.11.11, part 1). By Theorem 9.11.3, part 1, $\hat F_\pi = \hat F_\pi^p(x, t_1, t_2)$, and by Theorem 9.80.13, part 3, $t_1 \in \hat F_\pi^p(x)$. So $\hat F_\pi = \hat F_\pi^p(x, t_2)$ and $t_2 \notin \hat F_\pi^p(x)$. By Lemma 9.8.19, $[\hat F_\pi^p(x) : \hat F_\pi^p] = p^m$. Hence $[\hat F_\pi : \hat F_\pi^p] = p^{m+1}$.

(4) By Proposition 9.80.15, parts 2 and 3, $t_1$ is Krasner approximable over $L$, and $t_1$ is transcendental over $L$. This is Definition 9.69.1, part 1.

(5) We have $\tau(F_\pi) = 1$ and $F_\pi \subseteq \operatorname{cl}(t_2)$, so $F_\pi$ lies in (O1) in the normalisation of Theorem 9.11.17, in the order $(t_1, t_2)$. With part 1 it lies in (O1-bi, disc). By Theorem 9.11.17 it lies in (O1-K) or in (O1-W), and in the second case $\partial_1$ is not continuous, so it lies in (O1-W, disc). Let $p \ge 3$. By part 4, $F_\pi \in \mathcal K_i$. A field of $\mathcal K_i$ lies in (O1-K) if and only if it lies in cell 4 and has no datum of Theorem 9.4.6 (the remark after Definition 9.69.1), and a field of (O) has both properties (Definition 9.10.15). So $F_\pi \in$ (O1-K), and it is bi-closed. Theorem 9.58.6, under its condition (i), gives $[A(U) : N(U)] = \infty$, so FIN fails at $U$. So $A(U) \ne N(U)$, and Theorem 9.17.12, part 4, gives $t_1 \notin \widehat{K^*}$.

(6) Condition (C) fails by part 1, so Proposition 9.69.7, part 1, puts $F_\pi$ in cell 4. For $p \ge 3$, part 4 and Proposition 9.69.7, part 3, give the rest. $\square$

For $p \ge 3$ one hypothesis of the corollary is automatic. If $(x, t_1, t_2)$ are data of T5-R and $t_1$ is transcendental over $L$, then $F_\pi \in \mathcal K_i$ by Proposition 9.80.15, parts 2 and 3, and Theorem 9.58.6, under its condition (i), gives that $t_2$ is transcendental over $L'$.

So $F_\pi$, if it lies in (O), is a test field for (N2-K) in one order only. The field of Theorem 9.58.7, if it lies in (O), lies in (O1-K) for both orders (the remarks after Proposition 9.69.7). The field $F_\pi$ is the first candidate that is one-sided. Its first tests are those of Proposition 9.69.7: cl-rigidity, and $F_\pi \cap \hat K_0 = K_0$. It is not a candidate for (O1-bi, cont), by Theorem 9.80.13.

### Part F. The routes and the open question

**Remark 9.80.17 (the status of four routes to (CT$_{bi}$)).**

1. Route (a): from full $p$-degree and continuity to a datum of Theorem 9.4.6. The invariants that this route can use are the same for all henselian presentations of $F^h$ (Lemma 9.73.5, parts 1 and 3) and do not change across the closure operator (Proposition 9.71.4). By Proposition 9.80.9, a non-oblique datum with $b \notin \operatorname{cl}(\emptyset)$ is an exchange failure inside $F$, and these invariants do not see such a failure. So we regard the route as closed in its non-oblique form. This is a heuristic, not a theorem. Two branches stay open: oblique data, which are the only data on cl-rigid fields (Proposition 9.69.7, part 2), and non-oblique data with $b \in \operatorname{cl}(\emptyset)$, where $F \subseteq \operatorname{cl}(\eta)$ (Proposition 9.80.9, part 4).
2. Route (b): the Frobenius case of Temkin's theorem (Proposition 9.73.9, relative to Volume 5, Theorem 4.1.1 [Tem13]). Frobenius roots of $F$ give no new case (Proposition 9.80.10). The route stops at the descent along a purely inseparable step that is not dense, as in the paragraph after Proposition 9.73.9. The completion of the lower field has full $p$-degree again. We regard the route as blocked at this step. This is a heuristic.
3. Route (c): symmetric additive designs. The field $F_\pi$ is dead for every $p$, by the elementary Theorem 9.80.13. For a design with $t_1 \in P(L)$ and $t_2 \in P(L')$, Corollary 9.80.5 is a necessary condition: the forward relations of $t_2$ over $t_1$ must not carry a linear term of small value. One way to avoid it would be forward relations that land in $L'^p(x)$ and not in $K_0[t_1]$. This is a heuristic. A design for Proposition 9.80.7, part 2, with approximants of low degree is excluded by Lemma 9.80.8.
4. Route (d): relations among the open statements. By Theorem 9.73.11, parts 2 and 1, (EX-O) implies (CT$_h$), and (CT$_h$) implies (CT$_{bi}$). Let $F$ lie in (O1-bi, cont), and let $(a, b)$ be a henselian presentation of $F^h$ that is not bi-closed. Then $K = K_0(a, b)$ is a CT field (Lemma 9.73.5, part 5). If M($K$) holds, $F$ is in case (ii) of Remark 9.73.10, item 6, and M($F$) becomes Question 3.59.15 for one finite step. This has the shape of Question 9.74.6, which Corollary 9.77.3, part 1, answers in the negative at each of its instances. Instances exist only if kind (K2) is not empty (Question 9.77.12), and Question 9.74.6 has no instance on a field of (O) with $\tau = 1$ (Remark 9.74.7, item 5). So the relation is one of shape only. Also, by Proposition 9.69.10, part 2, a presentation with $a, b \in F$ that is not bi-closed has no M. So in case (ii) with M($K$), the pair $\{a, b\}$ does not lie in $F$.

Status: a remark of this project from the ctbi research notes, checked by the referee report on them, with the repairs R6, R7 and R8 of the report. The parts called heuristic are heuristic. The citations in item 4 are from the report.

This statement is not in Lean.

**Question 9.80.18 ((CT$_{bi}$) and the mutual pair).**

1. Does (CT$_{bi}$) hold?
2. Is there a field of the data of T5-R with $t_1 \in P(L_{t_2})$ transcendental over $L_{t_2}$ and $t_2 \in P(L_{t_1})$ transcendental over $L_{t_1}$? As first proved, Proposition 9.80.7, part 1, said that such a field would answer the third part of Question 9.11.21 in the positive. That proof used Proposition 9.80.6, part 3, which is false in general.
3. Is there a field of the data of T5-R with $t_1 \in P(L_{t_2})$ transcendental over $L_{t_2}$ and $t_2 \notin \operatorname{cl}(t_1)$? Such a field would refute (CT) (Proposition 9.80.7, part 2).

Status: parts 1 and 3 are answered in Section 9.93. Part 1 has the answer yes, vacuously (Corollary 9.93.9, part 2). Part 3 has the answer no, with no outside input (Corollary 9.93.11, part 2, and Proposition 9.80.7, part 2). Part 2 is open. At $\delta(F) = 1$ it has the answer no (Corollary 9.93.11, part 1). For $p \ge 3$, $F_\pi$ is not an example: $S_L$ is dense in $\hat F_\pi$ (Proposition 9.80.15, parts 2 and 3), so $t_1 \notin P(L)$ by Proposition 9.80.6, part 1. For $p = 2$, $F_\pi$ is a candidate: when $q_n = p$, $t_2 \in P(L_{t_1})$ is transcendental over $L_{t_1}$ (Section 9.104), and whether $t_1 \in P(L_{t_2})$ is open. Status note: for $p = 2$, $F_\pi$ is not an example either. $S_L$ is dense in $\hat F_\pi$ for every admissible choice (Corollary 9.107.55, part 1), so $t_1 \notin P(L)$ by Proposition 9.80.6, part 1. Part 2 stays open at $\delta(F) = 2$. A question of this project from the ctbi research notes, checked by the referee report on them. Corollary 9.80.5 is a necessary condition for part 2, and Lemma 9.80.8 is one for part 3.

This statement is not in Lean.

### What stays open

1. Question 9.80.18: (CT$_{bi}$), the mutual pair of Proposition 9.80.7, part 1, and the pair of Proposition 9.80.7, part 2. Section 9.93 answers part 1 and part 3 (Corollaries 9.93.9 and 9.93.11). Part 2 stays open at $\delta(F) = 2$.
2. For $F_\pi$: whether $t_1 \notin L_{t_1}^p(x)$, that is, whether $[L_{t_1} : L_{t_1}^p] = p^{m+1}$ (Proposition 9.80.14, part 3). A yes makes $F_\pi$ a field of the data of T5-R. For $q_n = p$, Section 9.104 shows that $F_\pi$ is a field of the data of T5-R.
3. For $F_\pi$: whether $t_1$ is transcendental over $L_{t_2}$, which Corollary 9.80.16 assumes. Section 9.104 shows that this holds when $q_n = p$.
4. For $F_\pi$: whether it is cl-rigid, whether $F_\pi \cap \hat K_0 = K_0$, and whether it lies in (O). If it lies in (O) and $p \ge 3$, it is a one-sided test field for (N2-K).
5. For $F_\pi$ with $p = 2$: whether $S_{L_{t_2}}$ is dense. Status note: it is dense for every admissible choice (Corollary 9.107.55, part 1), so this item is closed. The discontinuity of $\partial_1$ does not give it: Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that would give it, and $\delta(F_\pi) = 2$ when $q_n = p$.
6. The two branches of route (a) in Remark 9.80.17, item 1.
7. Question 9.81.15: a first coordinate with condition (i) of Section 9.59 on (O1-bi). Such a first coordinate breaks exchange inside $F^h$ (Proposition 9.81.11).

### Exercises

1. Let $L_0 \subseteq \mathbb{M}$ be complete. Show that $P(L_0) \cap L_0^{ac} = L_0^{1/p^\infty}$, and that $P(P(L_0)) = P(L_0)$. *Hint:* Lemma 9.80.3, part 1, and Lemma 9.80.2, part 1.
2. Derive Lemma 9.11.12, part 2, from Lemma 9.80.4. *Hint:* take $f$ the minimal polynomial of $a$ over $L$, and use $f'(t_1)/f(t_1) = \sum_\sigma 1/(t_1 - \sigma a)$.
3. In Setting 9.80.11 with $q_n = p$, write out $r_2$ and check that $a_2^{p^2} = r_2(t_1)$ and $r_2' = m_1^{p^2}$. Compute $\nu(w_2)$ and $V_2$. *Hint:* $r_2(T) = (T - d_1)^p + m_1^{p^2}(T - d_2)$.
4. Show that the choices in the Example after Setting 9.80.11 satisfy the conditions (a) to (f). *Hint:* $\beta_{j+1}/Q_j < 1$.
5. Let $u \in \operatorname{cl}(v)$ and $u \notin K_0(v)^{ac}$. Show that Lemma 9.80.8 gives no bound on the degrees $D_n$ of any family as in the lemma. Then explain why a CT field in the sense of Proposition 9.80.7, part 2, needs $D_n$ to grow at least like $p^{e_n}\nu(t_1 - y_n) - \nu(c_n)$. *Hint:* apply the lemma with $(u, v) = (t_2, t_1)$ and $\operatorname{dist}(t_2, K_0(t_1)^{ac}) < \infty$.
6. Show that for $p = 2$ the quotient $(2^k - 1)/(p^k - 1)$ is $1$, and explain why the proof of Proposition 9.80.15, part 3, stops there, while Theorem 9.80.13 does not. *Hint:* Theorem 9.80.13 uses only $V_n \ge p^n\theta_n$.
7. Let $F$ be as in Proposition 9.80.6. Show directly, without Theorem 9.15.17, that $\partial_1$ kills no element of $\hat F \setminus L$ that is separable over $L$. *Hint:* there is none, by part 1.

### What this section does not prove

1. It does not prove (CT$_{bi}$), (CT$_h$), (CT) or (N2-cont), and it does not refute them. Section 9.93 proves (CT), and the other three hold vacuously.
2. It does not construct a member of (O1-bi, cont), and it does not show that this class is empty. Section 9.93 shows that it is empty.
3. It does not construct a mutual pair or a pair as in Proposition 9.80.7, part 2. No pair as in Proposition 9.80.7, part 2, exists (Corollary 9.93.11, part 2). Whether a mutual pair exists is open (Question 9.80.18, part 2).
4. It does not show that $F_\pi$ is a field of the data of T5-R, and it does not decide whether $F_\pi$ lies in (O). Section 9.104 shows the first when $q_n = p$.
5. It proves no case of M.
6. It does not formalize the construction of $F_\pi$. The Lean forms of Proposition 9.80.12, part 2, and Theorem 9.80.13, part 2, take the relations and the values of $F_\pi$ as hypotheses. Most other statements of this section are not in Lean.

### The next step

The mechanism of Part C works, and the obstruction is on the forward side. The next step is a design with $t_2 \in P(L_{t_1})$ whose forward relations avoid a linear term of small value, as Corollary 9.80.5 requires, and with $t_1 \in P(L_{t_2})$ as well. Whether such a design with both generators transcendental exists is open (Question 9.80.18, part 2). At $\delta(F) = 1$ none exists (Corollary 9.93.11, part 1). Section 9.104 refutes the step of the earlier argument against it, which used Proposition 9.80.6, part 3. A parallel step is to test $F_\pi$ for $p \ge 3$ as a field of (N2-K): decide the transcendence condition of Proposition 9.80.14, part 2, and the tests of Proposition 9.69.7.

### Status

- Definition 9.80.1, Lemmas 9.80.2, 9.80.3 and 9.80.8, Propositions 9.80.6, 9.80.7, 9.80.9, 9.80.10, 9.80.12, 9.80.14 and 9.80.15, Setting 9.80.11, Remark 9.80.17 and Question 9.80.18 are results of this project from the ctbi research notes, checked by the referee report on them. Lemma 9.80.4, Corollary 9.80.5, Theorem 9.80.13, parts 2 to 4, and Corollary 9.80.16 are from the referee report.
- The section applies the repairs R1 to R11 of the report. Repairs R12 and R13 concern a remark on (TERM) and a script, and they need no text here.
- No statement of this section rests on [KT18, Lemma 2.4]. Proposition 9.80.6, part 3, is false in general and true when $\delta(F) = 1$ (correction after the statement). Corollary 9.80.16, part 3, is corrected, for $q_n = p$ (correction after the statement). Proposition 9.80.7, part 1, is open, and part 2 needs no outside input. The paragraph after Proposition 9.80.6 is valid when $\delta(F) = 1$. All other statements are elementary or rest on cited sections.
- Proposition 9.80.7, part 2, is conditional: no pair with its hypotheses exists (Corollary 9.93.11, part 2).
- Left out: the claim of the notes that full $p$-degree of $F_\pi$ is open for $p = 2$ and that $F_\pi$ for $p = 2$ is a candidate member of (O1-bi, cont), which the report showed to be wrong (Theorem 9.80.13); part 4 of the transcendence criterion of the notes, whose hypothesis never holds; the last sentence of the notes' statement on data of Theorem 9.4.6, which is vacuous since fields of (O) have no datum; and the numerical checks by computer, on which no proof rests.
- No result of this section uses (TERM).
- In Lean (tamnd/singularity-lean#1160): Lemma 9.80.4, part 1; one direction of Lemma 9.80.4, part 2; Corollary 9.80.5, for $a$ in the field; Proposition 9.80.12, part 2; Theorem 9.80.13, parts 1 and 2; and the identity of the proof of Theorem 9.80.13, part 3. The Lean line of each statement gives the details. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. Over a complete field, purely inseparable approximation is invisible to the Galois group (Lemma 9.80.3), so it makes the separable elements sparse. The derivation is then continuous when $\delta(F) = 1$ (Corollary 9.103.17, part 1), but not always when $\delta(F) = 2$ (Section 9.104). The difficulty moves to the other generator. In the natural symmetric design the relations that approximate $t_2$ carry a linear term in $t_1$, and the boundedness test (Lemma 9.80.4) turns that term into an unbounded derivation.

- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Earlier versions used Lemma 2.4, through Theorem 9.15.17, part 5, and Corollary 9.15.18, part 1, in Propositions 9.80.6 and 9.80.7 and Corollary 9.80.16. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true). No statement of this section now rests on [KT18].
- [Te] M. Temkin, Topological transcendence degree, J. Algebra 568 (2021), arXiv 1610.09162. Used: the closure operator and its exchange property, as context for CT fields. No result of [Te] is used in a proof in this section.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 1.3.2, through Volume 5, Theorem 4.1.1 and Proposition 9.73.9, in route (b) of Remark 9.80.17 and the paragraph after Proposition 9.80.10. No proof in this section uses it.
