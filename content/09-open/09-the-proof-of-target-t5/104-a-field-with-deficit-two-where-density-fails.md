---
title: "A field with deficit two where density fails"
nodes: []
sources: [Kuh-book, Kuh10, Kap42, KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A field with deficit two where density fails

Section 9.103 proved Proposition 9.55.7, part 2, at deficit one. It left one case open at deficit two: an exceptional tower of purely inseparable steps over the closure of the algebraic part (Theorem 9.103.19 and Question 9.103.22). This section shows that the tower occurs. The example is the field $F_\pi$ of Section 9.80, with the coordinates in the order $(t_2, t_1)$. The key fact is elementary. Each element $s_j$ of Setting 9.80.11 lies in the completion $\hat F_\pi$. Then $\hat F_\pi$ is the closure of a field $G$ with $G = G^p(x)$, so its $p$-degree is $p^m$ and its deficit is $2$.

The consequences are large, and some of them are negative. The statements (LOC) and (LOC*) are false. Proposition 9.55.7, part 2, is false at deficit two. The direction "not bounded implies dense" of Theorem 9.15.17 is false. The forward direction of [KT18, Lemma 2.4(b)] is false as stated in characteristic $p$, given the construction of this section. On the positive side, (SEP-NG) still holds at $F_\pi$ for $p \ge 3$, and (HR-R) holds at $F_{ex}$ with no outside input.

We prove these things.

- The data of T5-R for every choice (Proposition 9.104.1). For every admissible choice of Setting 9.80.11, $(x, t_1)$ is a $p$-basis of $L_{t_1}$, $t_2$ is transcendental over $L_{t_1}$, and $(x, t_1, t_2)$ are data of T5-R.
- The elements $s_j$ lie in $\hat F_\pi$ (Lemma 9.104.2, Lemma 9.104.4 and Theorem 9.104.6). Under a growth condition (Q), which holds for $q_n = p$, we get $\hat F_\pi = \hat F_\pi^p(x)$, so $[\hat F_\pi : \hat F_\pi^p] = p^m$ and $\delta(F_\pi) = 2$.
- An NG base with $\tau = 1$ and $\delta = 2$ (Theorem 9.104.7). Under (Q), $F_\pi$ is an NG base with $\tau = 1$ in both orders, and both derivations $\partial_1$ and $\partial_2$ are not continuous.
- The exceptional tower (Theorem 9.104.8). In the order $(t_2, t_1)$ the algebraic part is not dense, and Theorem 9.103.19 holds with $F_j = L_{t_1}(s_j)$ when $q_n = p$. So Question 9.103.22 has a positive answer.
- Counterexamples (Theorem 9.104.9 and Remarks 9.104.10 and 9.104.11). The swapped data refute (LOC), (LOC*), Proposition 9.55.7, part 2, at $\delta = 2$, three claims of Theorem 9.15.17, Proposition 9.80.6, part 3, and Corollary 9.80.16, part 3. FIN holds at $K_0(t_1)$ while $d/dt_2$ is not continuous.
- What survives (Part F). For $p \ge 3$, $F_\pi$ lies in the Krasner class, so (SEP-NG) and M hold at $F_\pi$ (Proposition 9.104.12). (HR-R) holds at $F_{ex}$ with no outside input (Corollary 9.104.14). We state the new status of T5 and list the handbook statements that change (Remarks 9.104.16 and 9.104.17).

None of the proofs in Parts A to D uses [KT18], FIN or (LOC).

### Setting

We keep Setting 9.80.11 and its notation. So $m \ge 2$, $k$ is algebraically closed of characteristic $p$, $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, $H = k((t^\Gamma))$, $\mathbb{M} = k((t^{\mathbb{Q}\Gamma}))$, $x_i = t^{\gamma_i}$ and $K_0 = k(x)$. The field $\mathbb{M}$ is a big field in the sense of Section 9.8: it is complete, of rank one, and algebraically closed. The numbers $q_n$, $Q_n$, $\beta_i$, $\zeta$, $\theta_n$, $\mu_n$, $\rho_j$ and $V_n$, the monomials $m_n = t^{\mu_n}$, and the elements $t_1$, $t_2$, $d_j$, $s_j$ and $a_n$ are those of Setting 9.80.11. We call the choices of (a), (b) and (e) of Setting 9.80.11 *admissible* if they satisfy the conditions stated there. We also put
$$s_0 = t_1, \qquad c_j = t^{\beta_{j+1}/Q_j} \quad (j \ge 0), \qquad \varepsilon_n = t_2 - a_n \quad (n \ge 0).$$
Since $\beta_{j+1} \in Q_j\Gamma$, each $c_j$ is a monomial of $K_0$. We have $s_j^{Q_j} = t_1 - d_j$, $\nu(s_j) = \beta_{j+1}/Q_j$ and $\nu(\varepsilon_n) = \rho_{n+1}$ (Setting 9.80.11). As in Section 9.80, $L = L_{t_2}$ and $L' = L_{t_1}$ are the closures of $K_0(t_2)$ and $K_0(t_1)$ in $\mathbb{M}$, $U = K_0(t_2)$ and $U' = K_0(t_1)$. For a complete subfield $L_0$ of $\mathbb{M}$, $P(L_0)$ is the closed perfect hull of Definition 9.80.1. The words *$p$-degree*, *$p$-independent* and *$p$-basis* are those of the Setting of Section 9.103.

Section 9.103 writes $L'$ for the closure of $A(U)$ for data $(x, t_1, t_2)$. In Part D we apply Section 9.103 to the swapped data $(x, t_2, t_1)$. There the closure of the algebraic part is $L_{t_1}$ (Theorem 9.104.8, part 1). So the letter $L'$ means the same field in both sections.

We use these standard facts.

- (P) Let $M/B$ be a finite extension of fields of characteristic $p$ with $[B : B^p]$ finite. Then $[M : M^p] = [B : B^p]$. This is (P) of the Setting of Section 9.102. The proof is short: $[M : B^p] = [M : M^p][M^p : B^p] = [M : B][B : B^p]$, and $[M^p : B^p] = [M : B]$ because the Frobenius map is an isomorphism $M \to M^p$ that maps $B$ onto $B^p$.
- (H) A complete field of rank one is henselian, and a finite extension of it is complete [Kuh-book]. So a finite extension of a complete subfield of $\mathbb{M}$ is closed in $\mathbb{M}$.
- (Fr) Let $L_0 \subseteq \mathbb{M}$ be complete. Then $L_0^p$ is complete (Lemma 9.103.1, part 1). The Frobenius map $y \mapsto y^p$ of $\mathbb{M}$ is a bijection with $\nu(y^p) = p\nu(y)$. So it maps the closure of a set $S$ onto the closure of $S^p$.
- (CS) Let $A$ be a subfield of $\mathbb{M}$ with $A = A^p(b_1, \dots, b_r)$. Then the closure $\bar A$ satisfies $\bar A = \bar A^{\,p}(b_1, \dots, b_r)$ (Lemma 9.103.1, part 2).
- (Irr) Let $B$ be a field of characteristic $p$, let $b \in B \setminus B^p$, and let $j \ge 1$. Then $X^{p^j} - b$ is irreducible over $B$.

*Proof of (Irr).* Let $\beta$ be a root in an algebraic closure. Then $X^{p^j} - b = (X - \beta)^{p^j}$. So a monic factor $g \in B[X]$ of degree $r$ with $1 \le r \le p^j$ equals $(X - \beta)^r$. Write $r = p^er'$ with $p \nmid r'$. Then $g = (X^{p^e} - \beta^{p^e})^{r'}$, and the coefficient of $X^{p^e(r' - 1)}$ in $g$ is $-r'\beta^{p^e}$. It lies in $B$, and $r' \ne 0$ in $B$, so $\beta^{p^e} \in B$. If $e < j$, then $b = (\beta^{p^e})^{p^{j-e}} \in B^p$. This is false. So $e = j$, and $r = p^jr' \le p^j$ gives $r = p^j$. $\square$

We also use that $K_0 = K_0^p(x)$. Indeed $k = k^p$, so $K_0^p(x) = k(x^p)(x) = k(x)$. So each element of $K_0$, in particular each $d_j$ and each $c_j$, lies in $B^p(x)$ for each field $B \supseteq K_0$.

The words HR, NG base and (SEP-NG) are those of Definition 9.99.1. (HR-R) for $F$ is the statement of Definition 9.24.17, part 4. The deficit $\delta$ is that of Definition 9.78.1, part 1. (LOC) is the statement of Section 9.55 before Remark 9.55.8, and (LOC*) is its case in Part F of Section 9.102.

The sources of this section are the deficit-two note of this project and two referee reports of this project on it: one on the construction and one on the consequences. Together we call them this project's referee reports on the deficit-two note. In the status lines we write "the report on the construction" and "the report on the consequences".

### Part A. The data of T5-R for every choice

Section 9.80 proved that $t_2$ is transcendental over $L'$ under the hypothesis $t_1 \notin L'^p(x)$ (Proposition 9.80.14, part 2). Here we show that this hypothesis always holds. The idea is a derivation. The derivation $d/dt_1$ of $K_0(t_1)$ is bounded, because no algebraic element is too close to $t_1$. So it extends to $L'$, and it kills $L'^p(x)$.

**Proposition 9.104.1 (the data of T5-R for every choice).** Keep Setting 9.80.11, with any admissible choices.

1. $\nu(t_1 - a) < \zeta$ for each $a \in \mathbb{M}$ that is algebraic over $K_0$. So $\operatorname{dist}(t_1, K_0^{ac}) = \zeta$.
2. Let $D$ be the derivation of $K_0(t_1)$ over $K_0$ with $Dt_1 = 1$. Then $\nu(Dg) \ge \nu(g) - \zeta$ for each $g \in K_0(t_1)$ with $g \ne 0$.
3. $D$ extends to a continuous derivation of $L'$ that vanishes on $L'^p(x)$. So $t_1 \notin L'^p(x)$, $(x, t_1)$ is a $p$-basis of $L'$, and $[L' : L'^p] = p^{m+1}$.
4. $t_2$ is transcendental over $L'$, and $(x, t_1, t_2)$ are data of T5-R for $F_\pi$. Also $(x, t_2)$ is a $p$-basis of $L$, and $[L : L^p] = p^{m+1}$.

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note, with the repair R1 of the report on the construction, which we apply. The first proof of part 1 uses Lemma 9.5.47 and Lemma 9.6.1, so it rests on Remark 3.58.10 (through Volume 5, Corollary 4.5.6) and Lemma 3.58.4, which are also the inputs of Proposition 9.8.6. The second proof of part 1 avoids this chain and uses [Kuh10, Theorem 1.1] through (D) of Section 9.23. Parts 2 to 4 are elementary, given part 1 and the cited sections.

This statement is not in Lean.

*Proof.* (1) First proof. Apply Lemma 9.5.47 with $\delta_j = \beta_j$, so $g = t_1$ and $d_N = d_N$. Part 1 of that lemma gives $\operatorname{dist}(t_1, K_0) = \zeta$. Part 2 gives that the approximation type of $t_1$ over $K_0$ is transcendental. Now apply Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$, $L = K_0$, $y = t_1$ and $\lambda = \zeta$. It gives $\nu(t_1 - a) < \zeta$ for each $a \in \mathbb{M}$ algebraic over $K_0$. The elements $d_N \in K_0$ have $\nu(t_1 - d_N) = \beta_{N+1} \to \zeta$, so the distance to $K_0^{ac}$ is $\zeta$.

This is the argument of the proof of Proposition 9.8.6. That proposition is stated for an element of $\hat F$ of data of T5-R, which we do not know yet. Its proof uses only that $K_0(y)/K_0$ is immediate, of rank one, with residue field $k$, and $m \ge 2$. Here we used Lemma 9.5.47 directly, so there is no circle.

Second proof. Suppose that $a \in \mathbb{M}$ is algebraic over $K_0$ with $\nu(t_1 - a) \ge \zeta$. The sequence $(d_n)$ is a pseudo Cauchy sequence in $K_0$: $\nu(d_{n+1} - d_n) = \beta_{n+1}$ strictly increases, with limit $\zeta$. The element $t_1$ is a limit of it, since $\nu(t_1 - d_n) = \beta_{n+1}$. So is $a$: $\nu(a - t_1) \ge \zeta > \beta_{n+1}$, so $\nu(a - d_n) = \beta_{n+1}$. Let $K_0^h$ be the henselization of $K_0$ in $\mathbb{M}$. Suppose that $(d_n)$ has no limit in $K_0^h$. If it has transcendental type over $K_0^h$, then each limit is transcendental over $K_0^h$ by (K3) of Section 9.23, but $a$ is algebraic. If it has algebraic type, then (K4) of Section 9.23 gives a proper immediate algebraic extension of $K_0^h$. This contradicts (D) of Section 9.23: $K_0^h$ is algebraically maximal by [Kuh10, Theorem 1.1]. So $(d_n)$ has a limit $c \in K_0^h$. By (K1) of Section 9.23, two limits differ by an element of value at least the breadth $\zeta$, so $\nu(t_1 - c) \ge \zeta$. The henselization lies in the completion (Lemma 3.57.1, part 1), so there is $a' \in K_0$ with $\nu(c - a') > \zeta$. Then $\nu(t_1 - a') \ge \zeta$. This contradicts Lemma 9.5.47, part 1, which gives $\nu(t_1 - d) < \zeta$ for each $d \in K_0$.

(2) The element $t_1$ is transcendental over $K_0$ (Lemma 9.5.47, part 2). So $D$ is well defined, and $D(f(t_1)) = f'(t_1)$ for $f \in K_0[T]$. Let $f \in K_0[T]$ have degree $n \ge 1$. Over the algebraic closure of $K_0$ in $\mathbb{M}$, write $f = c\prod_{i=1}^n(T - \alpha_i)$, with the roots repeated by multiplicity. The product rule gives the identity
$$\frac{f'}{f} = \sum_{i=1}^n\frac{1}{T - \alpha_i}$$
in the field of rational functions. This identity holds in every characteristic, also when $f$ is inseparable. Put $T = t_1$. By part 1, $\nu(t_1 - \alpha_i) < \zeta$ for each $i$. So
$$\nu(f'(t_1)) - \nu(f(t_1)) \ge \min_i\big(-\nu(t_1 - \alpha_i)\big) > -\zeta.$$
If $f$ is constant, then $Df(t_1) = 0$. Now let $g = f(t_1)/h(t_1)$ with $f, h \in K_0[T]$ nonzero, and let $Dg \ne 0$. Then $Dg/g = f'(t_1)/f(t_1) - h'(t_1)/h(t_1)$. Each term on the right is $0$ or has value greater than $-\zeta$. So $\nu(Dg) - \nu(g) \ge -\zeta$.

(3) By part 2 and Lemma 9.11.2, part 1, $D$ is bounded with the constant $\zeta$. By Lemma 9.11.2, part 2, it extends to a continuous derivation $D'$ of the closure $L'$ of $K_0(t_1)$. For $y \in L'$ we have $D'(y^p) = py^{p-1}D'y = 0$, and $D'x_i = Dx_i = 0$. So $D'$ vanishes on the ring $L'^p[x]$. Each $x_i$ is algebraic over $L'^p$, since $x_i^p \in L'^p$, so this ring is the field $L'^p(x)$. But $D't_1 = 1$. So $t_1 \notin L'^p(x)$. By Proposition 9.80.14, part 3, $L' = L'^p(x, t_1)$, and $t_1 \notin L'^p(x)$ gives $[L' : L'^p] = p^{m+1}$. The $p^{m+1}$ monomials in $(x, t_1)$ with exponents less than $p$ span $L'$ over $L'^p$, and their number is the degree. So they are linearly independent, and $(x, t_1)$ is a $p$-basis of $L'$.

(4) By part 3 and Proposition 9.80.14, part 2, $t_2$ is transcendental over $L'$, $t_1$ and $t_2$ are algebraically independent over $K_0$, and $(x, t_1, t_2)$ are data of T5-R. Lemma 9.101.3 then gives the $p$-basis $(x, t_2)$ of $L$ and $[L : L^p] = p^{m+1}$. $\square$

So the hypothesis of Theorem 9.80.13, part 2, holds for every admissible choice, and $\partial_1$ is never continuous on $F_\pi$.

### Part B. The elements $s_j$ lie in the completion

The proof of Theorem 9.80.13, part 3, uses the element $w_n = (t_2 - a_n)^{Q_n}$. Its $Q_1$-th root is still a polynomial in $t_1$ and $t_2$ over $K_0$, up to $s_1$, when $q_n \ge q_1$. This gives elements of $F_\pi$ close to $s_1$. A shift of the indices then gives $s_2, s_3, \dots$.

**Lemma 9.104.2 (an approximation of $s_1$ in $F_\pi$).** Keep Setting 9.80.11, with any admissible choices. Let $n \ge 2$ with $q_n \ge q_1$, and put $e = Q_n/Q_1$. Put
$$y_n = \Big(\frac{t_2}{m_{n-1}}\Big)^e - \sum_{j=1}^{n-1}\Big(\frac{m_{j-1}}{m_{n-1}}\Big)^e(t_1 - d_j)^{Q_n/(Q_1Q_j)} + \sum_{i=2}^nt^{\beta_i/Q_1}.$$
Then $e$ and each exponent $Q_n/(Q_1Q_j)$ with $j < n$ are powers of $p$, $y_n \in K_0[t_1, t_2] \subseteq F_\pi$, and
$$y_n - s_1 = \Big(\frac{\varepsilon_n}{m_{n-1}}\Big)^e, \qquad \nu(y_n - s_1) = \frac{V_n}{Q_1}.$$

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. The report on the construction checked it by hand, and also by exact computation with finite truncations for $q_n = p$ with $p = 2, 3, 5$ and for two choices with $p = 2$ and $q_n \in \{2, 4\}$. The proof is elementary.

This statement is not in Lean.

*Proof.* Each $q_i$ is a power of $p$, so $e = q_2 \cdots q_n$ is a power of $p$. For $1 \le j < n$ we have $Q_n/(Q_1Q_j) = q_{j+1} \cdots q_n/q_1$. The product $q_{j+1} \cdots q_n$ contains the factor $q_n \ge q_1$, so it is at least $q_1$. A quotient of two powers of $p$ that is at least $1$ is a power of $p$. For $i \ge 2$ we have $\beta_i \in Q_{i-1}\Gamma \subseteq q_1\Gamma$, so $\beta_i/Q_1 \in \Gamma$ and $t^{\beta_i/Q_1} \in K_0$. The monomials $m_j$ lie in $K_0$ and are not $0$. So $y_n \in K_0[t_1, t_2]$.

The map $z \mapsto z^e$ is additive, since $e$ is a power of $p$. We have $t_2 = a_n + \varepsilon_n = \sum_{j=1}^nm_{j-1}s_j + \varepsilon_n$. So
$$\Big(\frac{t_2}{m_{n-1}}\Big)^e = \sum_{j=1}^n\Big(\frac{m_{j-1}}{m_{n-1}}\Big)^es_j^e + \Big(\frac{\varepsilon_n}{m_{n-1}}\Big)^e.$$
For $j < n$, $s_j^e = (s_j^{Q_j})^{Q_n/(Q_1Q_j)} = (t_1 - d_j)^{Q_n/(Q_1Q_j)}$. For $j = n$ the coefficient is $1$, and
$$s_n^e = \sum_{i > n}t^{\beta_iQ_n/(Q_1Q_n)} = \sum_{i > n}t^{\beta_i/Q_1} = s_1 - \sum_{i=2}^nt^{\beta_i/Q_1},$$
since $s_1 = \sum_{i \ge 2}t^{\beta_i/Q_1}$. Put these terms into the definition of $y_n$. We get $y_n = s_1 + (\varepsilon_n/m_{n-1})^e$. The value is
$$e\big(\nu(\varepsilon_n) - \mu_{n-1}\big) = \frac{Q_n}{Q_1}\Big(\mu_n + \frac{\beta_{n+2}}{Q_{n+1}} - \mu_{n-1}\Big) = \frac{Q_n}{Q_1}\Big(\theta_n + \frac{\beta_{n+2}}{Q_{n+1}}\Big) = \frac{V_n}{Q_1}. \qquad \square$$

The proof of Theorem 9.80.13, part 3, is the same computation with the exponent $Q_n$ in place of $Q_n/Q_1$. Lemma 9.104.2 is its $Q_1$-th root. The root is legal exactly because $q_n \ge q_1$.

**Remark 9.104.3 (the $p$-th root always lies in $\hat F_\pi$).** Keep Setting 9.80.11, with any admissible choices. Then $(t_1 - d_1)^{1/p} = s_1^{q_1/p}$ lies in $\hat F_\pi$. So $t_1 \in \hat F_\pi^p(x)$ for every choice.

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. The proof is elementary.

This statement is not in Lean.

*Proof.* Repeat the proof of Lemma 9.104.2 with $e = Q_n/p$ for $n \ge 1$. For $j < n$ the exponent $Q_n/(pQ_j)$ is a power of $p$, since $Q_n/Q_j \ge p$. For $i \ge 2$ we have $\beta_i \in q_1\Gamma \subseteq p\Gamma$. The term with $j = n$ is $s_n^{Q_n/p} = \sum_{i > n}t^{\beta_i/p} = (t_1 - d_1)^{1/p} - \sum_{i=2}^nt^{\beta_i/p}$. So we get an element $z_n \in K_0[t_1, t_2]$ with $z_n - (t_1 - d_1)^{1/p} = (\varepsilon_n/m_{n-1})^{Q_n/p}$, of value $V_n/p$. By Theorem 9.80.13, part 1, $\sup_nV_n = \infty$. So a subsequence of $(z_n)$ converges to $(t_1 - d_1)^{1/p}$. Then $t_1 - d_1 \in \hat F_\pi^p$, and $d_1 \in K_0 \subseteq \hat F_\pi^p(x)$. $\square$

This recovers Theorem 9.80.13, part 3, without the derivation.

Now the shift. Removing the first term of $t_1$ and the first term of $t_2$ gives a new admissible choice of the same kind.

**Lemma 9.104.4 (the shift).** Keep Setting 9.80.11, with any admissible choices. Put
$$q'_n = q_{n+1}, \qquad \beta'_i = \frac{\beta_{i+1}}{q_1}, \qquad \theta'_n = \theta_{n+1}.$$

1. These are admissible choices. For them, $Q'_n = Q_{n+1}/q_1$, $t'_1 = s_1$, $s'_j = s_{j+1}$, $\mu'_n = \mu_{n+1} - \mu_1$, $m'_n = m_{n+1}/m_1$, $\rho'_j = \rho_{j+1} - \mu_1$, $t'_2 = (t_2 - s_1)/m_1$ and $V'_n = V_{n+1}/q_1$. The field of the shifted choices is $F' = K_0(s_1, t_2)$.
2. Apply the shift $k$ times, and mark the result with the index $(k)$. Then $q^{(k)}_n = q_{n+k}$, $Q^{(k)}_n = Q_{n+k}/Q_k$, $t^{(k)}_1 = s_k$, $s^{(k)}_j = s_{j+k}$, $m^{(k)}_n = m_{n+k}/m_k$, $t^{(k)}_2 = (t_2 - a_k)/m_k$ and $V^{(k)}_n = V_{n+k}/Q_k$. The field of these choices is $F^{(k)} = K_0(s_k, (t_2 - a_k)/m_k)$.

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. The report on the construction rechecked each formula by hand, and it found that the shifted choices need only the conditions of Setting 9.80.11, not data of T5-R. The proof is elementary.

This statement is not in Lean.

*Proof.* (1) Each $q'_n$ is a power of $p$ with $q'_n \ge p$, and $Q'_n = q_2 \cdots q_{n+1} = Q_{n+1}/q_1$. We have $\beta'_i = \beta_{i+1}/q_1 \in (Q_i/q_1)\Gamma = Q'_{i-1}\Gamma$. The $\beta'_i$ strictly increase, $\beta'_1 = \beta_2/q_1 > 0$, and their limit is $\zeta/q_1$. Each $\theta'_n$ lies in $\Gamma$ and is at least $0$. Next,
$$t'_1 = \sum_{i \ge 1}t^{\beta_{i+1}/q_1} = s_1, \qquad s'_j = \sum_{i > j}t^{\beta'_i/Q'_j} = \sum_{i > j}t^{\beta_{i+1}/Q_{j+1}} = s_{j+1}.$$
Also $\mu'_n = \theta_2 + \dots + \theta_{n+1} = \mu_{n+1} - \mu_1$, so $m'_n = m_{n+1}/m_1$ and $\mu'_n \to \infty$. Then
$$\rho'_j = \mu'_{j-1} + \frac{\beta'_{j+1}}{Q'_j} = \mu_j - \mu_1 + \frac{\beta_{j+2}}{Q_{j+1}} = \rho_{j+1} - \mu_1,$$
so $(\rho'_j)$ strictly increases. So the shifted choices are admissible. Next,
$$t'_2 = \sum_{j \ge 1}m'_{j-1}s'_j = \sum_{j \ge 1}\frac{m_j}{m_1}s_{j+1} = \frac{1}{m_1}\sum_{j \ge 2}m_{j-1}s_j = \frac{t_2 - s_1}{m_1},$$
since $m_0 = 1$. Finally,
$$V'_n = Q'_n\Big(\theta'_n + \frac{\beta'_{n+2}}{Q'_{n+1}}\Big) = \frac{Q_{n+1}}{q_1}\Big(\theta_{n+1} + \frac{\beta_{n+3}/q_1}{Q_{n+2}/q_1}\Big) = \frac{V_{n+1}}{q_1}.$$
The field is $K_0(s_1, (t_2 - s_1)/m_1) = K_0(s_1, t_2)$.

(2) Induction on $k$. For $k = 0$ the claims are the definitions, with $s_0 = t_1$, $Q_0 = 1$, $a_0 = 0$ and $m_0 = 1$. Assume them for $k$, and apply part 1 to the choices with index $(k)$. Then $q^{(k+1)}_n = q^{(k)}_{n+1} = q_{n+k+1}$ and
$$Q^{(k+1)}_n = \frac{Q^{(k)}_{n+1}}{q^{(k)}_1} = \frac{Q_{n+k+1}/Q_k}{q_{k+1}} = \frac{Q_{n+k+1}}{Q_{k+1}}.$$
Also $t^{(k+1)}_1 = s^{(k)}_1 = s_{k+1}$, $s^{(k+1)}_j = s^{(k)}_{j+1} = s_{j+k+1}$, and $m^{(k+1)}_n = m^{(k)}_{n+1}/m^{(k)}_1 = m_{n+k+1}/m_{k+1}$. Next,
$$t^{(k+1)}_2 = \frac{t^{(k)}_2 - s^{(k)}_1}{m^{(k)}_1} = \frac{(t_2 - a_k)/m_k - s_{k+1}}{m_{k+1}/m_k} = \frac{t_2 - a_k - m_ks_{k+1}}{m_{k+1}} = \frac{t_2 - a_{k+1}}{m_{k+1}}.$$
Finally $V^{(k+1)}_n = V^{(k)}_{n+1}/q^{(k)}_1 = V_{n+k+1}/(Q_kq_{k+1}) = V_{n+k+1}/Q_{k+1}$. $\square$

Lemma 9.104.2 for the shifted choices approximates $s_{k+1}$ by elements of $F^{(k)}$. For this we need indices $N$ with $q_N \ge q_{k+1}$ and large $V_N$. This is the following condition.

**Definition 9.104.5 (the growth condition (Q)).** Admissible choices satisfy *(Q)* if, for every $k \ge 0$, the set $\{V_N : N > k + 1,\ q_N \ge q_{k+1}\}$ is not bounded above.

Status: a definition of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note.

This statement is not in Lean.

If $(q_n)$ is nondecreasing, then (Q) holds. Indeed, then every $N > k + 1$ has $q_N \ge q_{k+1}$. By Theorem 9.80.13, part 1, $\sup_nV_n = \infty$. Each $V_n$ is a real number, so removing finitely many indices does not change this. In particular (Q) holds for the Example of Setting 9.80.11, where $q_n = p$ for all $n$. For $q = (p^2, p, p, \dots)$ condition (Q) fails at $k = 0$, since no $N > 1$ has $q_N \ge p^2$. We do not know whether $s_1 \in \hat F_\pi$ for such choices.

**Theorem 9.104.6 (the completion of $F_\pi$ and its deficit).** Keep Setting 9.80.11, and let the choices satisfy (Q).

1. $s_j = s_{j+1}^{q_{j+1}} + c_j$ for each $j \ge 0$.
2. $s_j \in \hat F_\pi$ for each $j \ge 0$.
3. $G_0 = \bigcup_{j \ge 0}K_0(s_j)$ is a field with $G_0 = G_0^p(x)$. Its closure is $\hat F_\pi$, and $\hat F_\pi \subseteq P(L')$.
4. $\hat F_\pi = \hat F_\pi^p(x)$, $x$ is a $p$-basis of $\hat F_\pi$, $[\hat F_\pi : \hat F_\pi^p] = p^m$, and $\delta(F_\pi) = 2$.
5. Fix $(q_n)$ and $(\beta_i)$. Then $\hat F_\pi$ is the same field for all choices of $(\theta_n)$ that give admissible choices with (Q).

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. The proof is elementary, given Proposition 9.104.1. Part 4 uses Lemma 9.8.19. The report on the construction notes that part 3 gives $\hat F_\pi \subseteq P(L')$ without Proposition 9.80.12, part 1.

This statement is not in Lean.

*Proof.* (1) We have $s_{j+1}^{q_{j+1}} = \sum_{i > j+1}t^{\beta_iq_{j+1}/Q_{j+1}} = \sum_{i > j+1}t^{\beta_i/Q_j}$. Adding the term $c_j = t^{\beta_{j+1}/Q_j}$ gives $s_j$. For $j = 0$ this reads $t_1 = s_1^{q_1} + t^{\beta_1}$.

(2) Strong induction on $j$. For $j = 0$, $s_0 = t_1 \in F_\pi$. Let $k \ge 0$, and assume that $s_0, \dots, s_k \in \hat F_\pi$. Then $a_k = \sum_{j \le k}m_{j-1}s_j \in \hat F_\pi$. So $t^{(k)}_1 = s_k$ and $t^{(k)}_2 = (t_2 - a_k)/m_k$ lie in $\hat F_\pi$ (Lemma 9.104.4, part 2). So $F^{(k)} \subseteq \hat F_\pi$. The choices with index $(k)$ are admissible (Lemma 9.104.4). Apply Lemma 9.104.2 to them, with an index $n \ge 2$ such that $q^{(k)}_n \ge q^{(k)}_1$, that is, $q_{n+k} \ge q_{k+1}$. It gives an element of $F^{(k)}$ whose distance to $s^{(k)}_1 = s_{k+1}$ has the value
$$\frac{V^{(k)}_n}{q^{(k)}_1} = \frac{V_{n+k}}{Q_kq_{k+1}} = \frac{V_{n+k}}{Q_{k+1}}.$$
Put $N = n + k$. Then $N > k + 1$ and $q_N \ge q_{k+1}$, and by (Q) these values are not bounded above. So $s_{k+1}$ lies in the closure of $F^{(k)}$, which lies in $\hat F_\pi$.

(3) By part 1, $s_j \in K_0(s_{j+1})$, so $K_0(s_j) \subseteq K_0(s_{j+1})$. An increasing union of fields is a field. Let $j \ge 0$. By part 1, $s_j = s_{j+1}^{q_{j+1}} + c_j$. Here $q_{j+1}$ is a positive power of $p$, so $s_{j+1}^{q_{j+1}} \in G_0^p$, and $c_j \in K_0 = K_0^p(x) \subseteq G_0^p(x)$. So $K_0(s_j) \subseteq G_0^p(x)$, and $G_0 = G_0^p(x)$. By part 2, $G_0 \subseteq \hat F_\pi$. Also $t_1 = s_0 \in G_0$ and $a_n \in G_0$, and $a_n \to t_2$. So $F_\pi$ lies in the closure of $G_0$, and the closure of $G_0$ is $\hat F_\pi$. Finally $s_j^{Q_j} = t_1 - d_j \in L'$, so $G_0 \subseteq L'^{1/p^\infty}$. The field $P(L')$ is closed (Lemma 9.80.2, part 1), so $\hat F_\pi \subseteq P(L')$.

(4) By part 3 and (CS), $\hat F_\pi = \hat F_\pi^p(x)$. The field $\hat F_\pi$ lies in $H$, and it contains $K_0$, so its value group is $\Gamma$. By Lemma 9.8.19, $x$ is $p$-independent in $\hat F_\pi$. So $x$ is a $p$-basis, and $[\hat F_\pi : \hat F_\pi^p] = p^m$. By Proposition 9.104.1, part 4, $\operatorname{trdeg}_kF_\pi = m + 2$. Definition 9.78.1, part 1, gives $\delta(F_\pi) = m + 2 - m = 2$.

(5) By part 3, $\hat F_\pi$ is the closure of $G_0$. The elements $s_j$ depend only on $(q_n)$ and $(\beta_i)$, so $G_0$ does too. $\square$

So $F_\pi$ has the shape that Theorem 9.103.19 and Corollary 9.103.17, part 1, describe in the swapped order as the only possible counterexample to Proposition 9.55.7, part 2. Theorem 9.80.13, part 4, gives only $[\hat F_\pi : \hat F_\pi^p] \le p^{m+1}$, so there is no contradiction with the earlier sections.

### Part C. An NG base with $\tau = 1$ and $\delta = 2$

**Theorem 9.104.7 ($F_\pi$ is an NG base in both orders).** Keep Setting 9.80.11, and let the choices satisfy (Q).

1. $t_1$ is transcendental over $L$.
2. The swapped data $(x, t_2, t_1)$ are data of T5-R.
3. The data are bi-closed, $\tau(F_\pi) = 1$, and (C) fails, in both orders.
4. The closure of $L'(t_2^p)$ and the closure of $L(t_1^p)$ are both $\hat F_\pi$. So $\partial_1$ and $\partial_2$ are both not continuous.
5. $F_\pi$ is an NG base with $\tau = 1$, in both orders of the coordinates.

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note, with the repair R2 of the report on the construction, which we apply. Parts 1, 2 and 4 are elementary, given Theorem 9.104.6. The failure of (C) in part 3 uses Theorem 9.11.3, so it rests on Section 9.10, on Theorem 4.1.2 ([Kuh10]) and on Theorem 3.57.5. Part 5 uses Lemma 9.99.3, part 2, which rests on Theorem 9.94.7, so also on Proposition 9.94.4. No part uses [KT18] or FIN. Part 4 is proved by the direct extension argument that the report suggests, so it does not use Lemma 9.11.11.

This statement is not in Lean.

*Proof.* (1) The field $L$ is the closure of $K_0(t_2)$, so $L \subseteq \hat F_\pi$. Suppose that $t_1$ is algebraic over $L$. Then $L(t_1)$ is a finite extension of $L$. By (H) it is closed in $\mathbb{M}$. It contains $F_\pi = K_0(t_2)(t_1)$, so it contains $\hat F_\pi$. Also $L(t_1) \subseteq \hat F_\pi$. So $\hat F_\pi = L(t_1)$ is finite over $L$. By (P) and Proposition 9.104.1, part 4, $[\hat F_\pi : \hat F_\pi^p] = [L : L^p] = p^{m+1}$. Theorem 9.104.6, part 4, gives $p^m$. This is a contradiction.

(2) This is the argument of the proof of Proposition 9.80.7, part 1. The field $F_\pi$ lies in $H$, which has the value group $\Gamma$ and the residue field $k$. So $F_\pi$ is immediate over each subfield that contains $K_0$. By Proposition 9.104.1, part 4, $t_2$ is transcendental over $K_0$ and $t_1$ is transcendental over $K_0(t_2)$. So $(x, t_2, t_1)$ are data of Target T5 (Definition 9.1.1). By part 1, $t_1 \notin L$, and $L$ is closed, so $\operatorname{dist}(t_1, L) < \infty$. Since $K_0(t_2) \subseteq L$, we get $\operatorname{dist}(t_1, K_0(t_2)) \le \operatorname{dist}(t_1, L) < \infty$. So the swapped data are data of T5-R.

(3) The data $(x, t_1, t_2)$ are data of T5-R (Proposition 9.104.1, part 4). By Proposition 9.80.12, part 3, they are bi-closed and $\tau(F_\pi) = 1$. Bi-closed is symmetric in $t_1$ and $t_2$, and $\tau$ depends only on $F_\pi$ (Definition 9.8.1). If (C) held for one order, then Theorem 9.11.3, part 3, for the data of T5-R in that order would give $[\hat F_\pi : \hat F_\pi^p] = p^{m+1}$. Theorem 9.104.6, part 4, gives $p^m$. So (C) fails in both orders.

(4) By (Fr), $\hat F_\pi^p$ is the closure of $F_\pi^p = k(x^p, t_1^p, t_2^p)$. By Theorem 9.104.6, part 4, $\hat F_\pi = \hat F_\pi^p(x) = \hat F_\pi^p[x]$. So each $y \in \hat F_\pi$ is a finite sum $\sum_\mu b_\mu x^\mu$ with $b_\mu \in \hat F_\pi^p$. Each $b_\mu$ is a limit of elements of $k(x^p, t_1^p, t_2^p)$. So $y$ is a limit of elements of $k(x, t_1^p, t_2^p)$. This field lies in $L'(t_2^p)$ and in $L(t_1^p)$. Both fields lie in $\hat F_\pi$. So both closures are $\hat F_\pi$.

Let $\partial_2$ be bounded. By Lemma 9.11.2, part 2, it extends to a continuous derivation $\partial$ of $\hat F_\pi$. It vanishes on $K_0(t_1)$, so by continuity on $L'$. It vanishes on $t_2^p$. So it vanishes on the ring $L'[t_2^p]$, on its field of fractions $L'(t_2^p)$ by the quotient rule, and by continuity on the closure $\hat F_\pi$. But $\partial t_2 = 1$. So $\partial_2$ is not bounded, and by Lemma 9.11.2, part 1, it is not continuous. The same argument with $L(t_1^p)$ shows that $\partial_1$ is not continuous. Theorem 9.80.13, part 2, gives this for $\partial_1$ too.

(5) By part 3, $\tau(F_\pi) = 1$ and (C) fails in each order. By Lemma 9.99.3, part 2, a field of the data of T5-R with $\tau = 1$ is an NG base if and only if (C) fails. Both orders give data of T5-R (Proposition 9.104.1 and part 2). So $F_\pi$ is an NG base in both orders. One can also see directly that $h(F_\pi)$ has no henselian good pair: (C) fails and $[\hat F_\pi : \hat F_\pi^p] = p^m < p^{m+2}$, so the equivalent form of Theorem 9.94.7 applies. The field $h(F_\pi)$ and $\hat F_\pi$ do not depend on the order. $\square$

### Part D. The exceptional tower

Now we read $F_\pi$ in the order $(t_2, t_1)$. Here $U' = K_0(t_1)$ is the base, and the derivation over it is $\partial_2$. Let $A = A(U')$ be the field of the elements of $h(F_\pi)$ that are algebraic over $U'$ (Section 9.11, before Lemma 9.11.13), and let $S_{L'}$ be the set of elements of $\hat F_\pi$ that are separable algebraic over $L'$.

**Theorem 9.104.8 (the exceptional tower occurs).** Keep Setting 9.80.11, let the choices satisfy (Q), and use the order $(t_2, t_1)$.

1. $A \subseteq L'$, the closure of $A$ is $L'$, and it is not dense in $\hat F_\pi$. Also $S_{L'} = L'$.
2. The swapped data $(x, t_2, t_1)$ satisfy all hypotheses of Theorem 9.103.19: they are data of T5-R, $\partial_2$ is not continuous, $\delta(F_\pi) = 2$, and $A$ is not dense in $\hat F_\pi$. So the conclusions (1) to (4) of Theorem 9.103.19 hold for them.
3. Let $q_n = p$ for all $n$. Put $N = \hat F_\pi$ and $F_j = N \cap L'^{1/p^j}$, as in Part F of Section 9.103. Then $F_j = L'(s_j)$, $(x, s_j)$ is a $p$-basis of $F_j$, $[F_j : L'] = p^j$ and $[F_{j+1} : F_j] = p$ for each $j \ge 0$. The union $\bigcup_jF_j$ contains $G_0$, so it is dense in $\hat F_\pi$.
4. Question 9.103.22 has a positive answer.

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. The proof of part 3 is the self-contained induction of the optional repair R3 of the report on the construction, which we apply. The proof is elementary, given Theorems 9.104.6 and 9.104.7. Part 2 uses Theorem 9.103.19 with the status given there, which needs no outside input.

This statement is not in Lean.

*Proof.* (1) Let $a \in A$. The henselization $h(F_\pi)$ is a separable algebraic extension of $F_\pi$, so $a$ is separable over $F_\pi$. Let $f$ be the minimal polynomial of $a$ over $U'$. The field $U'$ is algebraically closed in $F_\pi = U'(t_2)$, since $t_2$ is transcendental over $U'$. The coefficients of a monic factor of $f$ over $F_\pi$ are polynomials in roots of $f$, so they are algebraic over $U'$, and they lie in $F_\pi$. So they lie in $U'$, and $f$ stays irreducible over $F_\pi$. So $f$ is the minimal polynomial of $a$ over $F_\pi$, and it is separable. So $a$ is separable algebraic over $U'$, so over $L'$. (Theorem 9.16.2, part 1, for the swapped data gives the same.) Now $a \in h(F_\pi) \subseteq \hat F_\pi \subseteq P(L')$ (Lemma 3.57.1, part 1, and Theorem 9.104.6, part 3). By Lemma 9.80.3, $P(L') \cap L'^{sep} = L'$. So $a \in L'$. The same argument shows $S_{L'} \subseteq P(L') \cap L'^{sep} = L'$, and $L' \subseteq S_{L'}$ holds since each element of $L'$ is separable algebraic over $L'$. The field $A$ contains $U' = K_0(t_1)$, whose closure is $L'$. So the closure of $A$ is $L'$. Since $t_2 \notin L'$ (Proposition 9.104.1, part 4), $L' \ne \hat F_\pi$, so $A$ is not dense.

(2) The swapped data are data of T5-R by Theorem 9.104.7, part 2. Their derivation over the base $K_0(t_1)$ is $\partial_2$, and it is not continuous by Theorem 9.104.7, part 4. The deficit depends only on $\hat F_\pi$ and $m$ (Proposition 9.101.9, part 3), so it is $2$ by Theorem 9.104.6, part 4. Part 1 gives the failure of density. For the swapped data, the closure of $A$ is $L'$ by part 1, so the field $L'$ of Section 9.103 is our $L' = L_{t_1}$.

(3) Let $q_n = p$, so $Q_j = p^j$ and $s_j^{p^j} = t_1 - d_j \in L'$. By Theorem 9.104.6, part 2, $s_j \in N$. So $s_j \in F_j$, and $L'(s_j) \subseteq F_j$.

We show by induction on $j$ that $F_j = L'(s_j)$ and that $(x, s_j)$ is a $p$-basis of $F_j$. For $j = 0$, $F_0 = L'$ (Lemma 9.103.18, part 1), $s_0 = t_1$, and $(x, t_1)$ is a $p$-basis of $L'$ (Proposition 9.104.1, part 3). Assume the claim for $j$. Then $c_j \in K_0 \subseteq F_j^p(x)$, so $(x, s_j - c_j)$ is also a $p$-basis of $F_j$. By Theorem 9.104.6, part 1, $s_j - c_j = s_{j+1}^p \in N^p$. So $F_j^p(s_{j+1}^p) \subseteq F_j \cap N^p$, and $[F_j^p(s_{j+1}^p) : F_j^p] = p$, because $s_j - c_j$ is part of a $p$-basis. On the other side, $x$ is $p$-independent in $N$ (Lemma 9.8.19), so the monomials $x^\mu$ with $0 \le \mu_i < p$ are linearly independent over $N^p$, so over $F_j \cap N^p$. So $[F_j : F_j \cap N^p] \ge p^m$. Since $[F_j : F_j^p] = p^{m+1}$, we get $[F_j \cap N^p : F_j^p] \le p$. Hence $F_j \cap N^p = F_j^p(s_{j+1}^p) = (F_j(s_{j+1}))^p$. By Lemma 9.103.18, part 4, $F_j \cap N^p = F_{j+1}^p$. The Frobenius map is injective, so $F_{j+1} = F_j(s_{j+1}) = L'(s_j, s_{j+1}) = L'(s_{j+1})$, since $s_j = s_{j+1}^p + c_j$.

It remains to show that $(x, s_{j+1})$ is a $p$-basis of $F_{j+1}$. The field $F_{j+1}$ is finite over $L'$, so its $p$-degree is $p^{m+1}$ by (P). We have $L' = L'^p(x, t_1)$ and $t_1 = s_{j+1}^{p^{j+1}} + d_{j+1} \in F_{j+1}^p(x)$. So $L' \subseteq F_{j+1}^p(x)$, and $F_{j+1} = L'[s_{j+1}] \subseteq F_{j+1}^p(x)[s_{j+1}]$. So the $p^{m+1}$ monomials in $(x, s_{j+1})$ with exponents less than $p$ span $F_{j+1}$ over $F_{j+1}^p$. Their number is the degree, so they form a basis. This ends the induction.

Now $t_1 - d_j \notin L'^p$, since otherwise $t_1 \in L'^p(x)$, against Proposition 9.104.1, part 3. By (Irr), $X^{p^j} - (t_1 - d_j)$ is irreducible over $L'$, so $[F_j : L'] = [L'(s_j) : L'] = p^j$. So $[F_{j+1} : F_j] = p$. This agrees with Theorem 9.103.19, part 3, which also gives $[F_j : L'] = p^j$ directly. Finally $\bigcup_jF_j \supseteq \bigcup_jK_0(s_j) = G_0$, which is dense in $\hat F_\pi$ by Theorem 9.104.6, part 3.

(4) The swapped data, for any choice with (Q), for example $q_n = p$, are data of T5-R with a derivation that is not continuous, with $\delta = 2$, and with the algebraic part not dense (part 2). This is the first form of Question 9.103.22. $\square$

### Part E. Counterexamples

The swapped data now refute every statement that says "the derivation is not continuous, so the algebraic or the separable part is dense". In each case the failure comes from two facts: $t_2$ lies in the closure of $L'(t_2^p)$ (Theorem 9.104.7, part 4), and $S_{L'} = L' \ne \hat F_\pi$ (Theorem 9.104.8, part 1).

**Theorem 9.104.9 (the swapped data refute six statements).** Keep Setting 9.80.11, and let the choices satisfy (Q).

1. (LOC) fails for the complete field $L'$ and the element $t = t_2$.
2. (LOC*) fails for the data $(x, t_2, t_1)$, that is, with $t_2$ as the first coordinate and $t_1$ as the second coordinate. These data are case 2 of Theorem 9.102.25.
3. Proposition 9.55.7, part 2, fails for the data $(x, t_2, t_1)$. These data are an NG base with $\tau = 1$ and $\delta = 2$.
4. In the local setting of Section 9.15, take $L := L'$ and $t := t_2$. Then $D = d/dt_2$ is not bounded, $\|dt_2\| = 0$, and the set $S$ of elements of $N = \hat F_\pi$ that are separable algebraic over $L'$ is $L'$, which is not dense in $N$. So part 3, the first claim of part 4, and the first claim of part 5 of Theorem 9.15.17 fail.
5. Proposition 9.80.6, part 3, fails for the data $(x, t_2, t_1)$.
6. The first form of Corollary 9.80.16, part 3, fails in both claims. It said that $\partial_2$ is continuous and that $[\hat F_\pi : \hat F_\pi^p] = p^{m+1}$. In fact $\partial_2$ is not continuous, and $[\hat F_\pi : \hat F_\pi^p] = p^m$. The corrected part 3 states this for $q_n = p$.

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. The report on the consequences checked each hypothesis against the text of the handbook. The refutations use only Theorems 9.104.6, 9.104.7 and 9.104.8, and the cited definitions. The NG base claim in part 3 carries the status of Theorem 9.104.7, part 5. The other claims need no outside input beyond Proposition 9.104.1, part 1.

This statement is not in Lean.

*Proof.* (1) The field $L'$ is complete, and it contains $K_0$. The element $t_2$ is transcendental over $L'$ (Proposition 9.104.1, part 4). The closure of $L'(t_2)$ contains $F_\pi$ and lies in $\hat F_\pi$, so it is $\hat F_\pi$. Each element of $\hat F_\pi$ that is separable algebraic over $L'$ lies in $L'$ (Theorem 9.104.8, part 1). So all hypotheses of (LOC) hold. Its conclusion says that $t_2$ is not in the closure of $L'(t_2^p)$. This is false by Theorem 9.104.7, part 4.

(2) The data $(x, t_2, t_1)$ are data of T5-R (Theorem 9.104.7, part 2). The derivation $d/dt_2$ over $K_0(t_1)$ is $\partial_2$, and it is not continuous (Theorem 9.104.7, part 4). By Proposition 9.80.12, part 1, $t_2 \in \operatorname{cl}(t_1)$, so $F_\pi \subseteq \operatorname{cl}(t_1)$. Put $N' = h(F_\pi)$. The closure of $A_{N'}(t_1) = A$ is $L'$ (Theorem 9.104.8, part 1). The element $t_2$ is transcendental over $L'$, and each element of $\hat F_\pi$ separable algebraic over $L'$ lies in $L'$. So all hypotheses of (LOC*) hold. Its conclusion is false by Theorem 9.104.7, part 4. The text before Theorem 9.102.25 shows that the conclusion of (LOC*) never holds, so what fails is the claim that the hypotheses never hold together. Since $A$ is not dense, Theorem 9.102.25 puts these data in its case 2.

(3) For the data $(x, t_2, t_1)$, the derivation over $K_0(t_1)$ is not continuous, and $A(K_0(t_1)) = A$ is not dense (Theorem 9.104.8, part 1). This is the failure of Proposition 9.55.7, part 2. By Theorem 9.104.7, part 5, and Theorem 9.104.6, part 4, the field is an NG base with $\tau = 1$ and $\delta = 2$.

(4) The field $L'$ is complete with a nontrivial valuation, and $t_2$ is transcendental over it. So we are in the local setting. The derivation $D$ of $L'(t_2)$ over $L'$ with $Dt_2 = 1$ is not bounded: if it were bounded, Lemma 9.11.2, part 2, would extend it to a continuous derivation of $N$. This extension vanishes on $L'(t_2^p)$, so on its closure, which contains $t_2$ (Theorem 9.104.7, part 4). This contradicts $Dt_2 = 1$. By Theorem 9.15.17, part 2, which is elementary, $\|dt_2\| = 0$. By Theorem 9.104.8, part 1, $S = S_{L'} = L'$. It is not dense, since $t_2 \notin L'$. So "$D$ not bounded implies $S$ dense" fails. This is part 3 and one direction of the first claim of part 4 of Theorem 9.15.17. In the T5 setting for the data $(x, t_2, t_1)$ we have $N = \hat F_\pi$, the derivation is $\partial_2$, and $S = S_{L'}$. So the first claim of part 5 fails too.

(5) Proposition 9.80.6 for the data $(x, t_2, t_1)$ assumes that $t_2 \in P(L')$ and that $t_2$ is transcendental over $L'$. Both hold (Theorem 9.104.6, part 3, and Proposition 9.104.1, part 4). Part 3 of it then says that $\partial_2$ is continuous. This is false by Theorem 9.104.7, part 4.

(6) Corollary 9.80.16 assumes data of T5-R, $t_1$ transcendental over $L$ and $t_2$ transcendental over $L'$. All hold (Proposition 9.104.1 and Theorem 9.104.7, part 1). Its first form of part 3 said that $\partial_2$ is continuous and that $[\hat F_\pi : \hat F_\pi^p] = p^{m+1}$. Both claims are false by Theorem 9.104.7, part 4, and Theorem 9.104.6, part 4. $\square$

Corollary 9.103.17, part 1, shows that Proposition 9.80.6, part 3, can fail only at $\delta = 2$. This agrees with $\delta(F_\pi) = 2$.

**Remark 9.104.10 (FIN holds where the derivation is not continuous).** Keep Setting 9.80.11, and let the choices satisfy (Q).

1. For the data $(x, t_2, t_1)$, $[A(U') : N(U')] = [S_{L'} : L'] = 1$. So FIN holds at $U' = K_0(t_1)$, while $d/dt_2$ is not continuous. So the implication "not continuous implies FIN fails" of Corollary 9.15.18, part 1, is false for data of T5-R with $\delta = 2$ outside (O).
2. For data of T5-R with $\delta(F) = 1$, the implication of Corollary 9.15.18, part 1, holds with no outside input, and with no hypothesis (O).
3. On (O) the implication is open at $\delta = 2$. Corollary 9.15.18 now assumes $\delta(F) = 1$. If $F_\pi$ lies in (O), then this hypothesis can not be dropped from Corollary 9.15.18, parts 1 and 2, or from Corollary 9.16.4, part 2.

Status: a result of this project, added by the report on the consequences, which is one of this project's referee reports on the deficit-two note. Part 2 is written for this section from Corollary 9.103.11. It needs no outside input beyond the cited statements with their status.

This statement is not in Lean.

*Proof.* (1) Theorem 9.16.2, part 3, applies to the data of T5-R $(x, t_2, t_1)$, with base $U'$ and the field $L'$. It gives $[S_{L'} : L'] = [A(U') : N(U')]$. By Theorem 9.104.8, part 1, the left side is $1$. The derivation $\partial_2$ is not continuous by Theorem 9.104.7, part 4.

(2) Let $\partial_1$ be not continuous and $\delta(F) = 1$. Corollary 9.103.11 gives that $S_L$ is dense in $\hat F$. Theorem 9.15.17, part 4, second claim, which is elementary, gives $[S_L : L] = \infty$. Theorem 9.16.2, part 3, gives $[A(U) : N(U)] = \infty$.

(3) Corollary 9.15.18 assumes (O) and $\delta(F) = 1$, and we do not know whether $F_\pi$ lies in (O). If it does, then $F_\pi$ satisfies every hypothesis of Corollary 9.15.18 except $\delta(F) = 1$, since $\delta(F_\pi) = 2$ (Theorem 9.104.6, part 4). Part 1 gives FIN at $U'$ with $\partial_2$ not continuous. This is against the conclusion of Corollary 9.15.18, part 2, in the order $(t_1, t_2)$, and against its part 1 in the order $(t_2, t_1)$. Corollary 9.16.4, part 2, makes the same claim at $\delta(F) = 1$. $\square$

**Remark 9.104.11 ([KT18, Lemma 2.4] in characteristic $p$).** Section 9.15 quotes [KT18, Lemma 2.4] before Theorem 9.15.17: for a primitive extension $N/L_0$ of complete fields, (a) $\hat\Omega_{N/L_0}$ is generated by $\hat dt$, and (b) $\hat\Omega_{N/L_0} = 0$ if and only if the separable closure of $L_0$ in $N$ is dense in $N$. Keep Setting 9.80.11, and let the choices satisfy (Q). Take $L_0 = L'$, $N = \hat F_\pi$ and $t = t_2$.

1. $N/L'$ is primitive, $\|dy\| = 0$ for every $y \in N$, so $\hat\Omega_{N/L'} = 0$. The separable closure of $L'$ in $N$ is $L'$, and it is not dense. So the forward direction of (b) is false as stated, in characteristic $p$, given the construction of this section.
2. The quote in Section 9.15 matches the published lemma, and the proof of Theorem 9.15.17, part 3, applies it correctly. The error is not in the handbook's use of the lemma.
3. The reverse direction of (b) is elementary and true: if the separable closure of $L_0$ in $N$ is dense, then $\hat\Omega_{N/L_0} = 0$.
4. In the language of [KT18], $\hat F_\pi/L'$ is of type 1: $\hat F_\pi$ lies in the closure of the algebraic closure of $L'$. More precisely $t_2 \in P(L') \setminus L'$. This case in characteristic $p$ is the one that $F_\pi$ refutes.

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note, with the repairs R1 and R2 of the report on the consequences, which we apply. The report on the consequences read the arXiv text of [KT18] and found that the quote has no missing hypothesis. Part 1 needs no outside input beyond Theorems 9.104.7 and 9.104.8. It does not use part (a) of the lemma. Part 3 is elementary. We make no claim about the other results of [KT18].

This statement is not in Lean.

*Proof.* (1) The field $L'(t_2)$ is dense in $N$, so $N/L'$ is primitive. By Theorem 9.104.7, part 4, there are $z_n \in L'(t_2^p)$ with $z_n \to t_2$. Each $z_n$ is a quotient of polynomials in $t_2^p$ with coefficients in $L'$. In $\Omega_{N/L'}$ we have $d(t_2^p) = pt_2^{p-1}dt_2 = 0$ and $db = 0$ for $b \in L'$, so $dz_n = 0$. With the explicit form of the Kähler seminorm in Section 9.15,
$$\|dt_2\| = \|d(t_2 - z_n)\| \le |t_2 - z_n| \to 0.$$
So $\|dt_2\| = 0$. Let $y \in N$, and choose $y_n \in L'(t_2)$ with $y_n \to y$. Then $dy_n = g_n\,dt_2$ with $g_n \in N$, so $\|dy_n\| \le |g_n|\,\|dt_2\| = 0$. So $\|dy\| \le \max(\|dy_n\|, \|d(y - y_n)\|) \le |y - y_n| \to 0$. So $\|dy\| = 0$ for each $y$, and then $\|\sum_ia_i\,dy_i\| \le \max_i|a_i|\,\|dy_i\| = 0$. So the seminorm is $0$ on $\Omega_{N/L'}$, and $\hat\Omega_{N/L'} = 0$. By Theorem 9.104.8, part 1, the separable closure of $L'$ in $N$ is $L'$, and $L' \ne N$.

(2) This is the reading of the report on the consequences. Section 9.15 quotes parts (a) and (b) with the hypotheses of the paper. The proof of Theorem 9.15.17, part 3, applies (a) and then (b) to $N = \hat F$ over $L$, with $L(t_1)$ dense. These are the hypotheses of the lemma.

(3) Let $a \in N$ be separable algebraic over $L_0$, with the minimal polynomial $h$ over $L_0$. Then $0 = d(h(a)) = h'(a)\,da$, since the coefficients of $h$ lie in $L_0$. Since $h'(a) \ne 0$, $da = 0$. For $y \in N$ we get $\|dy\| \le \max(\|da\|, \|d(y - a)\|) \le |y - a|$. If such elements $a$ are dense in $N$, then $\|dy\| = 0$ for each $y$, and $\hat\Omega_{N/L_0} = 0$.

(4) $\hat F_\pi \subseteq P(L')$ by Theorem 9.104.6, part 3, and $P(L')$ lies in the closure of the algebraic closure of $L'$. Also $t_2 \notin L'$. $\square$

Where does the published proof fail? The proof in [KT18] reduces to the case where $t$ lies in the closure of the perfect hull of the base and not in the base. The field $F_\pi$ sits exactly in this case, and the paper treats it briefly. In that case the proof works with an ideal $J$ generated by one element $T$, and it uses $J/J^2 \cong \hat\Omega = 0$ to get $T = aT^2$ with a bounded $a$. A plausible reading, which we do not prove, is this: in characteristic $p$, $\hat\Omega = 0$ gives only that $T$ lies in the closure of $T^2J'$ for the ambient ring $J'$, and not $T = aT^2$. This is a heuristic, and no result of this section uses it.

### Part F. What survives

The refutations of Part E do not refute (SEP-NG). For $p \ge 3$ the field $F_\pi$ lies in the Krasner class in the order $(t_1, t_2)$. So the density holds in that order, and Proposition 9.102.24 applies.

**Proposition 9.104.12 ((SEP-NG) and M at $F_\pi$ for $p \ge 3$).** Keep Setting 9.80.11, let the choices satisfy (Q), and let $p \ge 3$.

1. $t_1$ is Krasner approximable over $L$, and $F_\pi \in \mathcal K_i$ in the order $(t_1, t_2)$. So $F_\pi$ lies in the Krasner class of Section 9.102.
2. (SEP-NG) holds at $F_\pi$: each finite separable immediate extension of $h(F_\pi)$ in $\tilde\Omega$ is HR. Also $A(U)$ is dense in $\hat F_\pi$ in the order $(t_1, t_2)$.
3. M($F_\pi$) holds.
4. So the exceptional tower of Theorem 9.103.19 occurs at $F_\pi$ in the order $(t_2, t_1)$ but not in the order $(t_1, t_2)$.

For $p = 2$ we do not know whether $t_1$ is Krasner approximable over $L$, or whether $A(U)$ is dense in the order $(t_1, t_2)$. Status note: Section 9.107 answers the first question with yes for every admissible choice (Theorem 9.107.54), and the second with yes for each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, part 1).

Status: a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. Part 2 is relative to Proposition 9.102.24, so to Theorem 4.1.2 ([Kuh10]) and to Section 9.10. Part 3 is written for this section from Corollary 9.100.17, part 1, and carries its status. No part uses [KT18] or (LOC*).

This statement is not in Lean.

*Proof.* (1) By Proposition 9.80.15, part 3, the hypothesis of part 2 of that proposition holds for $p \ge 3$. By Theorem 9.104.7, part 1, $t_1$ is transcendental over $L$. So Proposition 9.80.15, part 2, shows that $t_1$ is Krasner approximable over $L$. By Definition 9.78.1, part 7, $F_\pi \in \mathcal K_1 = \mathcal K_i$. This is also Corollary 9.80.16, part 4. By definition, an NG base with $\tau = 1$ with this property lies in the Krasner class.

(2) $F_\pi$ is an NG base with $\tau = 1$ (Theorem 9.104.7, part 5), and it lies in the Krasner class with the order $(t_1, t_2)$. Proposition 9.102.24 gives that $A_{h(F_\pi)}(t_2) = A(U)$ is dense in $\hat F_\pi$ and that (SEP-NG) holds at $F_\pi$.

(3) The data $(x, t_1, t_2)$ are data of T5-R, and $t_1$ is Krasner approximable over $L_{t_2} = L$. Corollary 9.100.17, part 1, gives M($F_\pi$). Corollary 9.100.15 gives the same.

(4) In the order $(t_1, t_2)$ the algebraic part $A(U)$ is dense by part 2, so the hypotheses of Theorem 9.103.19 fail. In the order $(t_2, t_1)$ they hold by Theorem 9.104.8, part 2. $\square$

**Remark 9.104.13 (Question 9.101.10).** Question 9.101.10 asks whether some field of (O1-bi, disc) has $\delta = 2$. It stays open, because we do not know whether $F_\pi$ lies in (O). If $F_\pi$ lies in (O), then Corollary 9.80.16, part 5, puts it in (O1-bi, disc) in the order $(t_1, t_2)$. Its hypotheses hold by Proposition 9.104.1 and Theorem 9.104.7, part 1, and part 5 of it does not depend on part 3. Then Theorem 9.104.6, part 4, gives $\delta(F_\pi) = 2$, and the answer is yes.

Status: a remark of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note.

This statement is not in Lean.

Theorem 9.103.15 proves (HR-R) at each datum of T5-R with $\tau = 1$ and $\delta = 1$. The field $F_{ex}$ of Setting 9.71.6 is such a datum.

**Corollary 9.104.14 ((HR-R) at $F_{ex}$).** Let $F_{ex}$ be the field of Setting 9.71.6 with its data. Then $\delta(F_{ex}) = 1$, $\partial_1$ is not continuous, and (HR-R) holds at $F_{ex}$. So the first part of Question 9.102.34 has the answer yes, without [KT18].

Status: a result of this project, from the report on the consequences, which is one of this project's referee reports on the deficit-two note, as its repairs R3 and R4, which we apply. It is relative to the inputs of Theorem 9.103.15, with the status given there. It does not use [KT18] or (LOC).

This statement is not in Lean.

*Proof.* By Theorem 9.71.8, part 4, the data of $F_{ex}$ are data of T5-R. By part 6 of it, $\tau(F_{ex}) = 1$. By part 3 of it, $t_2 \notin \operatorname{cl}(t_1)$, so $F_{ex} \not\subseteq \operatorname{cl}(t_1)$. Remark 9.103.12 gives that $\partial_1$ is not continuous and $\delta(F_{ex}) = 1$. Theorem 9.103.15 gives (HR-R) at $F_{ex}$: each finite immediate extension of $N_2 = h(F_{ex})$ in $\tilde\Omega$ is HR. The first part of Question 9.102.34 asks this for the finite immediate extensions $L$ of $N_2$ with $\hat L$ inseparable over $\hat F_{ex}$, which are among them. $\square$

**Remark 9.104.15 (two sentences of Section 9.103).** Two claims in the text of Section 9.103 are false, given this section.

1. The last sentence of Question 9.103.22 says: "By Corollary 9.103.20 it is enough to exclude the case where (1) to (4) hold in both orders". For the question as asked, this is false: for $p \ge 3$, $F_\pi$ has the tower in the order $(t_2, t_1)$ only (Proposition 9.104.12, part 4). The sentence stays true for the purpose of (SEP-NG), by Corollary 9.103.20, part 3.
2. Item 1 of "What stays open" in Section 9.103 says that the tower "must occur in both orders and at every presentation as an NG base outside the Krasner class". As a claim of necessity this is false: for $p \ge 3$, $F_\pi$ has the tower in one order, and it lies in the Krasner class.

Status: a remark of this project, from the report on the consequences, which is one of this project's referee reports on the deficit-two note, as its repair R5, which we apply. This section does not change the text of Section 9.103.

This statement is not in Lean.

**Remark 9.104.16 (the status of T5).**

1. T5-R. The critical path does not change. Corollary 9.101.27 and CP2' (Corollary 9.100.17, part 2) use no [KT18]. CP3' stays equivalent to (N1) together with M on R_bi (Corollary 9.101.27, part 4). If $F_\pi$ lies in (O) and $p = 2$, then Corollary 9.80.16, part 5, allows $F_\pi \in$ (O1-W, disc) with bi-closed data. So $F_\pi$ with $p = 2$ is a candidate for the class R_bi of Definition 9.101.1, part 2. We do not decide this. Section 9.105 supersedes this item: under the hypotheses of Corollary 9.105.27, $F_\pi$ with $p = 2$ is not in R_bi, and R_bi has no known member (Corollary 9.105.53). Status note: Section 9.107 removes the hypotheses: for every $p$ and every admissible choice, $F_\pi$ is not in R_bi (Corollary 9.107.56).
2. T5-HR. The reduction of T5-HR to (SEP) and (SEP-NG) in Section 9.99 stands. (SEP-NG)$_{\tau=1}$ is proved at $\delta = 1$ (Corollary 9.103.14) and on the Krasner class (Proposition 9.102.24). It is open at the NG bases with $\tau = 1$ and $\delta = 2$ outside the Krasner class. (HR-R)$_{\tau=1}$ is proved at $\delta = 1$ (Theorem 9.103.15) and is open at $\delta = 2$. The remaining gap is the class of Corollary 9.103.20, part 3: the NG bases with $\tau = 1$ and $\delta = 2$ at which the algebraic part is dense in neither order. For $p = 2$, $F_\pi$ is in this class if the density fails in the order $(t_1, t_2)$. (SEP) and the case $\tau = 2$ do not change. Status note: for each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$, the density holds in the order $(t_1, t_2)$ and (SEP-NG) holds at $F_\pi$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, parts 1 and 3). Status note (Section 9.112): (SEP-NG)$_{\tau=1}$ and (HR-R)$_{\tau=1}$ now hold at every $\delta$ (Theorem 9.112.9 and Corollary 9.112.11). The gap of Corollary 9.103.20, part 3, is closed.
3. Theorem 9.102.17, in its general part, and Corollary 9.102.18 rest on [KT18, Lemma 2.4]. By Remark 9.104.11 they lose this basis. Their claims are true by other proofs at $\delta = 1$ and in the cases listed in Remark 9.104.17, and open otherwise.

Status: a remark of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note.

This statement is not in Lean.

**Remark 9.104.17 (the statements that change).** The table lists the handbook statements that change. The column "True by another proof" lists the cases that still hold, mostly by Section 9.103 at $\delta = 1$ or on Q3 (Definition 9.101.1, part 1). The column "False" lists the statements that the swapped data of $F_\pi$ refute. The column "Open" lists the cases at $\delta = 2$ that no proof covers, mostly because we do not know whether $F_\pi$ lies in (O). This section does not edit those sections. Their statements and status lines already carry corrections that refer to this section.

| Sections | True by another proof | False | Open |
|---|---|---|---|
| 9.15 to 9.17 | Corollary 9.15.18, parts 1 and 2, and Corollary 9.16.4, part 2, at $\delta = 1$ (Remark 9.104.10); Remarks 9.16.21 and 9.16.26, and the claim of Theorem 9.17.16 on (O1-W, disc), at $\delta = 1$ and on Q3; the second claims of Theorem 9.15.17, parts 4 and 5 | Theorem 9.15.17, part 3, the first claim of part 4, and the first claim of part 5 | Corollary 9.15.18, parts 1 to 3, Corollary 9.16.4, part 2, Remarks 9.16.21 and 9.16.26, and Theorem 9.17.16 on bi-closed data with $\delta = 2$; Remarks 9.15.19 and 9.15.20, Question 9.16.27, Remark 9.17.21 and Question 9.17.22 need only new status text |
| 9.55 | Proposition 9.55.7, part 2, at $\delta = 1$ (Corollary 9.103.11); Corollary 9.55.6, part 2; Remark 9.55.8 as an implication | (LOC); Proposition 9.55.7, part 2, at $\delta = 2$ | Proposition 9.55.7, parts 3 and 4, at $\delta = 2$; Corollary 9.55.6, part 3, where it needs Proposition 9.55.7, part 2, on bi-closed data |
| Uses of Corollary 9.15.18 on (O) | Theorem 9.46.5, part 4, on Q3; the results of Section 9.71 (Remark 9.71.5, part 2, removes the dependence; Remarks 9.71.5 and 9.71.18 need only new status text) | none | at $\delta = 2$: Question 9.11.21, Proposition 9.24.11, part 3, Proposition 9.24.13, part 4, Question 9.24.36, Definition 9.25.32, Theorem 9.25.42, part 4, Remark 9.25.43, Theorem 9.46.5, part 4, off Q3, Proposition 9.46.9, Corollary 9.58.10, part 3, Remark 9.58.12, Proposition 9.62.4, part 1 (not needed by Corollary 9.65.7), Proposition 9.62.8, part 5, Theorem 9.62.12, part 4, Proposition 9.62.13, Remark 9.65.12, Remark 9.72.15, item 4, Theorem 9.73.11, parts 5 and 6, Remark 9.73.3, item 1, Remark 9.73.13, Theorem 9.77.7, part 3 (b) and part 4, and Question 9.77.12 |
| 9.80 and 9.93 | Proposition 9.80.6, part 3, at $\delta = 1$ (Corollary 9.103.17, part 1); Proposition 9.80.7, part 2; Question 9.80.18, part 3 (answer no); Corollary 9.93.11, parts 2 and 3, and the first claim of part 5 | Proposition 9.80.6, part 3, at $\delta = 2$; Corollary 9.80.16, part 3 | Proposition 9.80.7, part 1; Question 9.80.18, part 2; Corollary 9.93.11, parts 1, 4 and 6, and the second claim of part 5 |
| 9.101 | Remark 9.101.6, item 2, Corollary 9.101.7, part 2, and Corollary 9.101.20 at $\delta = 1$; Proposition 9.101.8 as stated, Proposition 9.101.21 and Question 9.101.23; Corollary 9.101.27 is not affected | none | Remark 9.101.6, item 2, Corollary 9.101.7, part 2, and Corollary 9.101.20 at $\delta = 2$; Question 9.101.10 (Remark 9.104.13); the remark after Proposition 9.101.8 that it applies to every field of (O1-W, disc) with $\delta = 2$; the part of Proposition 9.101.9 at $\delta = 2$ is not checked here; Example 9.101.31 needs only new status text |
| 9.99 and 9.102 | Theorem 9.102.17 at $\delta = 1$, on (O1-K) and its swaps, on the Krasner class and at $F_{ex}$; Corollary 9.102.18 at $\delta = 1$; Proposition 9.102.24, Theorem 9.102.25 and Corollary 9.102.26; Question 9.102.34, first part (yes, Corollary 9.104.14); Question 9.99.18 at $\delta = 1$ | (LOC*) | Theorem 9.102.17 and Corollary 9.102.18 at $\delta = 2$ outside the Krasner class; Question 9.99.18 at $\delta = 2$; Questions 9.102.33 and 9.102.35 |
| 9.103 | all numbered statements; Question 9.103.22 has the answer yes (Theorem 9.104.8) | the last sentence of Question 9.103.22 and item 1 of "What stays open" (Remark 9.104.15) | none |

Corollary 9.102.27 is vacuous now: its hypothesis (LOC*) is false. Its conclusion is true at $\delta = 1$ and open at $\delta = 2$. Status note (Section 9.112): the conclusion of Corollary 9.102.27 now holds at $\delta = 2$ too, and the entries of the column "Open" in the row of Sections 9.99 and 9.102 on Theorem 9.102.17, Corollary 9.102.18 and Question 9.99.18 are closed (Theorem 9.112.9 and Corollary 9.112.11). Questions 9.102.33 and 9.102.35 stay open, but (SEP-NG) no longer needs them.

Status: a remark of this project, from the list of the report on the consequences, which is one of this project's referee reports on the deficit-two note, as its repair R6, which we apply. The classification of each entry is that of the report.

This statement is not in Lean.

### What stays open

1. (SEP-NG)$_{\tau=1}$ and (HR-R)$_{\tau=1}$ at the NG bases with $\delta = 2$ at which the algebraic part is dense in neither order (Corollary 9.103.20, part 3). For $p = 2$, $F_\pi$ may be such a base. Status note: for each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$, it is not such a base: $A(U)$ is dense in the order $(t_1, t_2)$, and (SEP-NG) holds at $F_\pi$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, parts 1 and 3). For the choices that fail (Q), see item 4. Status note (Section 9.112): closed for every NG base with $\tau = 1$ by Theorem 9.112.9 and Corollary 9.112.11.
2. Whether $t_1$ is Krasner approximable over $L$ at $F_\pi$ for $p = 2$, and whether $A(U)$ is dense in the order $(t_1, t_2)$. Status note: the first question has the answer yes for every admissible choice (Theorem 9.107.54), and then $S_L$ is dense in $\hat F_\pi$ (Corollary 9.107.55, part 1). The second question has the answer yes for each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, part 1).
3. Whether $F_\pi$ lies in (O). A positive answer would answer Question 9.101.10 with yes, and it would refute Corollary 9.15.18, parts 1 and 2, on (O).
4. The choices that fail (Q), for example $q = (p^2, p, p, \dots)$. We do not know whether $s_1 \in \hat F_\pi$ there.
5. The entries in the column "Open" of Remark 9.104.17. Status note (Section 9.112): the entries on Theorem 9.102.17, Corollary 9.102.18 and Question 9.99.18 are closed by Section 9.112.
6. The Lean form of this section.

### Exercises

1. Prove (P) in detail for a simple extension $M = B(a)$ with $a^p \in B$. *Hint:* the Frobenius map is a field isomorphism $M \to M^p$ that maps $B$ onto $B^p$, and compare $[M : B^p]$ in two ways.
2. Let $q_n = p$ for all $n$. Write $y_2$ of Lemma 9.104.2 explicitly, and check $y_2 - s_1 = (\varepsilon_2/m_1)^p$ term by term. *Hint:* here $e = p$, the sum over $j$ has the one term $(t_1 - d_1)$, and $s_2^p = s_1 - t^{\beta_2/p}$.
3. Apply the shift of Lemma 9.104.4 twice, directly from the formulas of part 1, and check that $t^{(2)}_2 = (t_2 - a_2)/m_2$ and $V^{(2)}_n = V_{n+2}/Q_2$. *Hint:* $m^{(1)}_1 = m_2/m_1$ and $q^{(1)}_1 = q_2$.
4. Let $L_0 \subseteq N$ be complete subfields of $\mathbb{M}$, and let $t \in N$ lie in the closure of $L_0(t^p)$. Show that $\|dt\| = 0$ for the Kähler seminorm of $\Omega_{N/L_0}$. *Hint:* the first step of the proof of Remark 9.104.11, part 1.
5. Show that $\hat F_\pi \subseteq P(L')$ holds for every admissible choice, with or without (Q). *Hint:* Proposition 9.80.12, part 1, and Lemma 9.80.2, part 1.
6. Let $q_n = p$. Show directly that $[L'(s_1) : L'] = p$. *Hint:* (Irr) with $b = t_1 - d_1$, and Proposition 9.104.1, part 3.
7. Let $U_0$ be a field, let $t$ be transcendental over $U_0$, and let $a$ be algebraic over $U_0$ and separable over $U_0(t)$. Show that $a$ is separable over $U_0$. *Hint:* $U_0$ is algebraically closed in $U_0(t)$, so the minimal polynomial of $a$ over $U_0$ stays irreducible over $U_0(t)$.
8. Show that $[\hat F_\pi : \hat F_\pi^p] \le p^{m+1}$ for every admissible choice, with or without (Q). *Hint:* $F_\pi = F_\pi^p(x, t_1, t_2)$, so (CS) gives $\hat F_\pi = \hat F_\pi^p(x, t_1, t_2)$; then use Remark 9.104.3 to remove $t_1$.

### What this section does not prove

1. It does not prove (SEP-NG)$_{\tau=1}$ or (HR-R)$_{\tau=1}$ at the NG bases with $\delta = 2$ outside the Krasner class, and it does not refute them. Status note (Section 9.112): Theorem 9.112.9 and Corollary 9.112.11 prove them.
2. It does not decide whether $F_\pi$ lies in (O), and it does not answer Question 9.101.10.
3. It does not decide whether M($F_\pi$) or (SEP-NG) at $F_\pi$ holds for $p = 2$. Status note: for $p = 2$, M($F_\pi$) holds for every admissible choice (Corollary 9.107.55, part 2), and (SEP-NG) holds at $F_\pi$ for each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, part 3).
4. It does not prove a characterization of $\delta(F_\pi) = 2$ for general admissible choices.
5. It does not treat the choices that fail (Q).
6. It does not locate the error in the proof of [KT18, Lemma 2.4]. The paragraph after Remark 9.104.11 is a heuristic.
7. It does not edit the sections whose statements change (Remark 9.104.17). Their corrections refer to this section.
8. It does not formalize any statement in Lean.

### The next step

The most concrete next step is the case $p = 2$. If the algebraic part of $F_\pi$ is dense in the order $(t_1, t_2)$ for $p = 2$, then (SEP-NG) holds at $F_\pi$ by Corollary 9.103.20, part 3. If it is not dense, then $F_\pi$ lies in the class that Corollary 9.103.20, part 3, leaves open, and Theorem 9.103.19 holds in both orders. In that case $F_\pi$ is a test field for (SEP-NG), and the tower $F_j = L'(s_j)$ of Theorem 9.104.8 gives an explicit description of $\hat F_\pi$ over both $L$ and $L'$. A second step is to decide whether $F_\pi$ lies in (O). Status note: Section 9.107 takes the first step for each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$: the algebraic part is dense in the order $(t_1, t_2)$, and (SEP-NG) holds at $F_\pi$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, parts 1 and 3).

### Status

- Proposition 9.104.1, Lemmas 9.104.2 and 9.104.4, Remark 9.104.3, Definition 9.104.5, Theorems 9.104.6, 9.104.7, 9.104.8 and 9.104.9, Remark 9.104.11, Proposition 9.104.12, Remark 9.104.13 and Remark 9.104.16 are a result of this project from the deficit-two note, checked by this project's referee reports on the deficit-two note. The report on the construction found the construction correct, with no gap in the two places that the note flagged: the use of Proposition 9.8.6 before the data of T5-R are known, and the induction along the shift. The report on the consequences found every implication of the refutations valid, given the construction.
- The repairs of the reports, which we apply. On the construction: R1, the status of Proposition 9.104.1 names the inputs of Proposition 9.8.6, and we give the second proof of part 1 through (D) of Section 9.23; R2, the status of Theorem 9.104.7 names Theorem 9.11.3, so Theorem 4.1.2, Theorem 3.57.5 and Section 9.10, and Proposition 9.94.4, and part 4 gives the direct extension argument for the discontinuity of $\partial_2$; R3, the proof of Theorem 9.104.8, part 3, is the self-contained induction. On the consequences: R1, Remark 9.104.11 does not repeat the sentence of Section 9.15 on the method of the proof of [KT18, Lemma 2.4], and it names the case of type 1 in characteristic $p$; R2, Remark 9.104.11 says "false as stated, given the construction", and it adds the true reverse direction; R3 and R4, Corollary 9.104.14; R5, Theorem 9.104.8, part 4, and Remark 9.104.15; R6, Remarks 9.104.10 and 9.104.17.
- Written for this section, not yet refereed separately: the second proof of Proposition 9.104.1, part 1, in the form given here, part 2 of Remark 9.104.10, part 3 of Proposition 9.104.12, the paragraph after Definition 9.104.5, and the exercises. Remark 9.104.10, part 1, Corollary 9.104.14, Remark 9.104.15 and Remark 9.104.17 come from the report on the consequences.
- Left out: a characterization of $\delta(F_\pi) = 2$ for general admissible choices in the note, which the reports did not check separately; the case where (Q) fails, beyond one sentence after Definition 9.104.5; the discussion in the note of the weakest hypothesis under which $s_1 \in \hat F_\pi$; and a consequence for a theorem of another note that assumed $\delta(F_\pi) = 1$, which is vacuous under (Q) and is not a handbook statement.
- Relativity: Lemmas 9.104.2 and 9.104.4, Remark 9.104.3, Definition 9.104.5 and Theorem 9.104.6 need no outside input beyond Proposition 9.104.1, part 1. Proposition 9.104.1 rests on Lemma 9.5.47 and Lemma 9.6.1, or on [Kuh10, Theorem 1.1] through (D) of Section 9.23. Theorem 9.104.7, part 3, rests on Theorem 9.11.3, and part 5 also on Theorem 9.94.7. Theorems 9.104.8 and 9.104.9 and Remark 9.104.11, part 1, use no outside input beyond Theorems 9.104.6 and 9.104.7, except the NG base claim of Theorem 9.104.9, part 3. Proposition 9.104.12 is relative to Proposition 9.102.24, so to Theorem 4.1.2 and Section 9.10, and to Corollary 9.100.17. Corollary 9.104.14 is relative to the inputs of Theorem 9.103.15. No statement of this section uses [KT18], FIN or (LOC) as an input.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. The element $w_n = (t_2 - a_n)^{Q_n}$ of Section 9.80 lies in $F_\pi$ up to a polynomial in $t_1$. When $q_n \ge q_1$, its $Q_1$-th root does too, up to $s_1$. So $s_1 \in \hat F_\pi$, and a shift of the indices gives every $s_j$. The relations $s_j = s_{j+1}^{q_{j+1}} + c_j$ then show that $\hat F_\pi$ is topologically generated over its $p$-th powers by $x$ alone. This puts $F_\pi$ in the exceptional case of Section 9.103, and every statement of the form "not continuous implies dense" fails at the swapped data.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: through (K1), (K3) and (K4) of Section 9.23, in the second proof of Proposition 9.104.1, part 1.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through (D) of Section 9.23, in the second proof of Proposition 9.104.1, part 1; and through Theorem 4.1.2, in Theorem 9.104.7 and Proposition 9.104.12.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a complete field of rank one is henselian, and a finite extension of it is complete, in (H).
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used as an input. Lemma 2.4 of it is the subject of Remark 9.104.11.

Cross-references: Section 3.57 (Lemma 3.57.1, Theorem 3.57.5), Section 3.58 (Lemma 3.58.4, Remark 3.58.10), Section 4.1 (Theorem 4.1.2), Section 9.1 (Definition 9.1.1), Section 9.5 (Lemma 9.5.47), Section 9.6 (Lemma 9.6.1), Section 9.8 (Proposition 9.8.6, Lemma 9.8.19), Section 9.10, Section 9.11 (Lemma 9.11.2, Theorem 9.11.3), Section 9.15 (the local setting, the Kähler seminorm, Theorem 9.15.17, Corollary 9.15.18), Section 9.16 (Theorem 9.16.2, Corollary 9.16.4), Section 9.23 ((K1) to (K4), (D)), Section 9.24 (Definition 9.24.17), Section 9.55 (Proposition 9.55.7, (LOC), Remark 9.55.8), Section 9.71 (Setting 9.71.6, Theorem 9.71.8), Section 9.78 (Definition 9.78.1), Section 9.80 (Definition 9.80.1, Lemmas 9.80.2 and 9.80.3, Propositions 9.80.6, 9.80.7, 9.80.12, 9.80.14 and 9.80.15, Setting 9.80.11, Theorem 9.80.13, Corollary 9.80.16), Section 9.94 (Theorem 9.94.7), Section 9.99 (Definition 9.99.1, Lemma 9.99.3, Question 9.99.18), Section 9.100 (Corollaries 9.100.15 and 9.100.17), Section 9.101 (Definition 9.101.1, Lemma 9.101.3, Proposition 9.101.9, Question 9.101.10, Corollary 9.101.27), Section 9.102 ((LOC*), Proposition 9.102.24, Theorem 9.102.25, Theorem 9.102.17, Corollary 9.102.18, Question 9.102.34), Section 9.103 (Lemma 9.103.1, Corollary 9.103.11, Remark 9.103.12, Corollary 9.103.14, Theorem 9.103.15, Corollary 9.103.17, Lemma 9.103.18, Theorem 9.103.19, Corollary 9.103.20, Question 9.103.22).
