---
title: "The étale exchange in a completion and the reduction of cell 4"
nodes: []
sources: [Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The étale exchange in a completion and the reduction of cell 4

Section 9.8 shows that criteria with one element reach a field $F$ only if $F$ lies in $\operatorname{cl}(u)$ for one element $u$. It leaves two cases open: the field $F$ can be algebraic and inseparable over the closure $L_u$ of $K_0(u)$, and it can be transcendental over $L_u$. This section closes the first case. The tool is a derivation $\partial$ of $L_V$ over $K_0$ and a Newton step with it. If an element $\ell$ of $L_V$ has $\partial\ell \ne 0$, then $L_V$ is a finite separable extension of $L_\ell$ (Theorem 9.10.3). We call this the étale exchange. With it we prove that every field between $L_u$ and $\hat F$ that is finite over $L_u$ is again of the form $L_{V'}$ (Proposition 9.10.8). So if $F$ is algebraic over some $L_u$, separable or not, then M($F$) holds (Theorem 9.10.9). This removes the inseparable case of Corollary 9.5.18, of Corollary 9.8.10, part 4, and of Proposition 9.8.22, and it answers Question 9.8.24 in the case that Proposition 9.8.23 needs. Then we sharpen the descent from the field of condition H2 (Theorem 9.10.13). At the end we define a class (O) of fields of cell 4, and we prove that cell 4 is closed if and only if M holds on (O) (Theorem 9.10.16). No statement of this section is in Lean.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and assume $\lambda_2 < \infty$, the hypothesis of T5-R. Then $m \ge 2$ (Theorem 9.2.4). We keep the notation of Section 9.8. So $\mathbb{M}$ is the big field $\mathbb{M}_0$, the completion of an algebraic closure of $\hat F$. For $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ in $\mathbb{M}$, $L_u$ is the closure of $K_0(u)$ in $\mathbb{M}$, and $\tau(F)$ is the invariant of Definition 9.8.1. We use Lemma 9.8.2 on closures, Lemma 9.8.5 ($\tau(F) \le 1$ if and only if $F \subseteq \operatorname{cl}(t_1)$ or $F \subseteq \operatorname{cl}(t_2)$), Proposition 9.8.6 ($\tau(F) \ne 0$) and the $p$-basis results Lemma 9.8.18, Lemma 9.8.19 and Proposition 9.8.20. Recall that a field $L$ of characteristic $p$ is a vector space over its subfield $L^p$, and that a family $(b_1, \dots, b_r)$ of $L$ is $p$-independent if the monomials $b^\alpha$ with $\alpha \in \{0, \dots, p - 1\}^r$ are linearly independent over $L^p$.

For $V \in \mathbb{M}$ we put
$$\Lambda^{ac}(V) = \operatorname{dist}(V, K_0^{ac}) = \sup_{a \in K_0^{ac}}\nu(V - a).$$
By Lemma 9.8.2, part 3, $\Lambda^{ac}(V) < \infty$ if and only if $V \notin \operatorname{cl}(\emptyset)$. Such an element is transcendental over $K_0$. If $V \in \hat F \setminus \operatorname{cl}(\emptyset)$, then $\operatorname{dist}(V, K_0) \le \Lambda^{ac}(V) < \infty$, and Proposition 9.8.6 gives $\Lambda^{ac}(V) = \operatorname{dist}(V, K_0)$, the number $\Lambda(V)$ of Section 3.57. For $V \in \mathbb{M}$ the two numbers can differ (Exercise 5).

We use these results of other sections. Theorem 9.4.6: let $k \subseteq B \subseteq F$ and $\eta \in F^h$ with $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$; then M($F$) holds. We call such a pair $(B, \eta)$ a *datum of Theorem 9.4.6*. Condition (C) at $V$: $V \in \hat F$, $K_0(V)/K_0$ is immediate, and $F$ lies in the closure of $K_0(V)$; then M($F$) holds by Theorem 3.57.5 and Corollary 3.57.6. These are cases (B) and (C) of Theorem 9.5.22 and cases 5 and 6 of Theorem 9.7.2. For $V \in \hat F$ the extension $K_0(V)/K_0$ is always immediate, because $\hat F$ is immediate over $K_0$ (Lemma 9.1.2, part 2). Lemma 9.4.2 bounds the Hasse derivatives on $B(\eta)$, and Lemma 9.4.3 shows that a small perturbation of $\eta$ gives a valued isomorphism. We use them with $B = K_0$ and $\eta = V$. Hensel's lemma in the form we use is Lemma 10.9.3, and Krasner's lemma is Theorem 4.2.9.

A finite extension of a complete field of rank one is complete, and a finite dimensional vector space over such a field is closed in each valued field that contains it [Kuh-book]. We use these two facts without further comment.

### The derivation of a completion

**Lemma 9.10.1 (the derivation $\partial$).** Let $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$, put $\Lambda = \Lambda^{ac}(V)$ and $L = L_V$.

1. There is a unique continuous derivation $\partial$ of $L$ with $\partial(K_0) = 0$ and $\partial V = 1$. On $K_0(V)$ it is the derivative $\partial^{[1]} = d/dV$ of Lemma 9.4.2 with $B = K_0$ and $\eta = V$. For each $y \in L$ we have $\nu(\partial y) \ge \nu(y) - \Lambda$.
2. $L = L^p(x, V)$, $[L : L^p(x)] = p$, and $\ker\partial = L^p(x)$. So for $\ell \in L$: $\ell \notin L^p(x)$ if and only if $\partial\ell \ne 0$.
3. Assume that the value group of $L$ is $\Gamma$. This holds for example if $V \in \hat F$. Then $[L : L^p] = p^{m+1}$, and $(x, V) = (x_1, \dots, x_m, V)$ is a $p$-basis of $L$.

Status: a result of this project, with the cited input of Lemma 9.4.2, Lemma 9.8.19 and the first paragraph of the proof of Proposition 9.8.20. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The element $V$ is transcendental over $K_0$. So $d/dV$ is a derivation of $K_0(V)$ over $K_0$ with $\partial V = 1$. Lemma 9.4.2 with $B = K_0$, $\eta = V$, $l = 1$ and the restriction of $\nu$ to $K_0^{ac}(V)$ gives $\nu(\partial y) \ge \nu(y) - \Lambda$ for $y \in K_0(V)$. Its hypothesis holds, because the supremum in Lemma 9.4.2 is $\Lambda^{ac}(V) < \infty$. So $\nu(\partial a - \partial b) \ge \nu(a - b) - \Lambda$ for $a, b \in K_0(V)$. Hence $\partial$ maps Cauchy sequences to Cauchy sequences, and it extends to a continuous additive map $\partial : L \to L$, because $L$ is complete. The Leibniz rule and the bound pass to the limit, because multiplication is continuous and $\nu(y_n) = \nu(y)$ for large $n$ if $y_n \to y \ne 0$. A continuous derivation that kills $K_0$ and has the value $1$ at $V$ is fixed on $K_0(V)$ by the quotient rule, and then on $L$ by continuity. This gives uniqueness.

(2) The first paragraph of the proof of Proposition 9.8.20 uses only that $L_u$ is the closure of $K_0(u)$, and it works for each $u \in \mathbb{M}$. With $u = V$ it gives $L = L^p(x, V)$. The derivation $\partial$ kills $K_0$, and it kills $p$-th powers, since $\partial(y^p) = py^{p-1}\partial y = 0$. So $L^p(x) \subseteq \ker\partial$. The kernel of a derivation is a subfield, and $V \notin \ker\partial$. Since $L = L^p(x)(V)$ and $V^p \in L^p(x)$, the minimal polynomial of $V$ over $L^p(x)$ divides $(X - V)^p$, so $[L : L^p(x)]$ is $1$ or $p$. It is not $1$, because $V \notin \ker\partial \supseteq L^p(x)$. So $[L : L^p(x)] = p$. The field $\ker\partial$ lies between $L^p(x)$ and $L$ and is not $L$. Since $p$ is prime, $\ker\partial = L^p(x)$.

(3) By Lemma 9.8.19, $x$ is $p$-independent in $L$, so $[L^p(x) : L^p] = p^m$. With part 2 we get $[L : L^p] = p^{m+1}$, and $(x, V)$ is a $p$-basis. If $V \in \hat F$, then $K_0 \subseteq L \subseteq \hat F$, and both $K_0$ and $\hat F$ have the value group $\Gamma$. $\square$

For $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, part 2 gives $u \notin L_u^p(x)$, because $\partial u = 1$. So the first case of Proposition 9.8.21, part 1, does not occur for such $u$, and the test of Proposition 9.8.21, part 2, reads: $F$ is inseparable over $L_u$ if and only if $u \in \hat F^p(x)$.

**Lemma 9.10.2 (perturbation inside a completion).** Let $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$, put $\Lambda = \Lambda^{ac}(V)$, and let $V^* \in L_V$ with $\nu(V^* - V) > \Lambda$. Then $L_{V^*} = L_V$, and $V^* \notin \operatorname{cl}(\emptyset)$.

Status: a result of this project, with the cited input of Lemma 9.4.3. It is the analogue in a completion of Lemma 3.57.4. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $L = L_V$ and $\varepsilon = \nu(V^* - V) - \Lambda > 0$. By Lemma 9.4.3 with $B = K_0$, $\eta = V$ and $\eta' = V^*$, the element $V^*$ is transcendental over $K_0$, the $K_0$-isomorphism $\varphi : K_0(V) \to K_0(V^*)$ with $\varphi(V) = V^*$ keeps $\nu$, and $\nu(\varphi(y) - y) \ge \nu(y) + \varepsilon$ for $y \in K_0(V)$.

Step 1. The isometry $\varphi$ extends to an isometric embedding $\varphi : L \to \mathbb{M}$. Its image is complete, so it is the closure of $K_0(V^*)$, that is $L_{V^*}$. Since $V^* \in L$, we have $L_{V^*} \subseteq L$.

Step 2. Put $D = \varphi - \mathrm{id}$. This is an additive map $L \to L$. The bound $\nu(D(y)) \ge \nu(y) + \varepsilon$ holds on $K_0(V)$, and it holds on $L$ by continuity.

Step 3. Let $w \in L$. Put $y_0 = w$ and $y_{n+1} = w - D(y_n)$. Then $y_{n+1} - y_n = -D(y_n - y_{n-1})$, so $\nu(y_{n+1} - y_n) \ge \nu(y_1 - y_0) + n\varepsilon$. The sequence is Cauchy, and its limit $y \in L$ satisfies $y = w - D(y)$, that is $\varphi(y) = w$. So $\varphi(L) = L$, and $L_{V^*} = L$.

Finally $V \in L_{V^*} \subseteq \operatorname{cl}(V^*)$. If $V^* \in \operatorname{cl}(\emptyset)$, then $\operatorname{cl}(V^*) = \operatorname{cl}(\emptyset)$ by Lemma 9.8.2, part 1, and $V \in \operatorname{cl}(\emptyset)$, which is false. $\square$

### The étale exchange

The idea of the next theorem is Newton's method. Approximate $\ell$ by a rational function $R(V)$ with $R = A/C$ over $K_0$. Then $V$ is an approximate root of $A(Y) - \ell C(Y)$, and we want an exact root $V^*$ near $V$. Newton's method needs a lower bound for the value of the derivative at $V$. Here the derivative is $R'(V)C(V)$ up to a small error, and $R'(V) = \partial R(V)$ is close to $\partial\ell$. So the condition $\partial\ell \ne 0$ fixes the value $\nu(R'(V)) = \nu(\partial\ell)$ for all good approximations $R(V)$, and the method starts.

**Theorem 9.10.3 (the étale exchange).** Let $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$, put $\Lambda = \Lambda^{ac}(V)$ and $L = L_V$, and let $\ell \in L$ with $\ell \notin L^p(x)$, equivalently $\partial\ell \ne 0$ (Lemma 9.10.1, part 2). Then there is $V^* \in L$ with these properties.

1. $\nu(V^* - V) > \Lambda$, and $L_{V^*} = L$.
2. There are $A, C \in K_0[Y]$ with $C(V^*) \ne 0$ and $\ell = A(V^*)/C(V^*)$. In particular $\ell \in K_0(V^*)$. The polynomial $A - \ell C \in K_0(\ell)[Y]$ is not zero, and $V^*$ is a simple root of it.
3. $L = L_\ell(V^*)$, and $L/L_\ell$ is a finite separable extension of degree at most $\max(\deg A, \deg C)$.
4. $\ell \notin \operatorname{cl}(\emptyset)$, and $\operatorname{cl}(\ell) = \operatorname{cl}(V)$.

Status: a result of this project, with the cited input of Lemmas 9.4.2, 9.10.1 and 9.10.2 and Hensel's lemma (Lemma 10.9.3). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 1 (constants). Since $\partial\ell \ne 0$, also $\ell \ne 0$. Put $\beta = \nu(\partial\ell)$ and $c_0 = \nu(\ell) - \beta$. Lemma 9.10.1, part 1, gives $\beta \ge \nu(\ell) - \Lambda$, so $c_0 \le \Lambda$. Choose $\rho \in \Gamma$ with $\rho > 2\Lambda - c_0$, and $\pi \in K_0$ with $\nu(\pi) = \rho$. Then $\rho > \Lambda$, because $2\Lambda - c_0 \ge \Lambda$.

Step 2 (approximation). The field $K_0(V)$ is dense in $L$. Choose coprime $A, C \in K_0[Y]$ such that $\ell' = A(V)/C(V)$ satisfies
$$\nu(\ell' - \ell) > \max(\beta + \rho, \nu(\ell)).$$
Put $R = A/C$ and $s = \nu(\ell' - \ell) - \beta$, so $s > \rho$. Then $\nu(\ell') = \nu(\ell)$. Lemma 9.10.1, part 1, gives $\nu(\partial\ell' - \partial\ell) \ge \nu(\ell' - \ell) - \Lambda > \beta$, so $\nu(\partial\ell') = \beta$. On $K_0(V)$ the derivation is $d/dV$, so $\partial\ell' = R'(V)$, and $\nu(R'(V)) = \beta$.

Step 3 (the polynomial). Put $f(Y) = A(Y) - \ell C(Y) \in L[Y]$, and write $f^{[k]}$ for its Hasse derivatives. Then $f(V) = C(V)(\ell' - \ell)$. From $R'C = A' - RC'$ we get $R'(V)C(V) = A'(V) - \ell'C'(V)$, so
$$f'(V) = R'(V)C(V) + (\ell' - \ell)C'(V).$$
By Lemma 9.4.2, $\nu(C'(V)) \ge \nu(C(V)) - \Lambda$, so the second term has the value at least $\nu(\ell' - \ell) + \nu(C(V)) - \Lambda > \beta + \nu(C(V))$. The first term has the value $\beta + \nu(C(V))$. So $\nu(f'(V)) = \beta + \nu(C(V))$. For $k \ge 2$ we have $f^{[k]}(V) = A^{[k]}(V) - \ell C^{[k]}(V)$. Lemma 9.4.2 gives $\nu(A^{[k]}(V)) \ge \nu(A(V)) - k\Lambda$ and $\nu(C^{[k]}(V)) \ge \nu(C(V)) - k\Lambda$. Since $\nu(A(V)) = \nu(\ell') + \nu(C(V)) = \nu(\ell) + \nu(C(V))$, we get $\nu(f^{[k]}(V)) \ge \nu(\ell) + \nu(C(V)) - k\Lambda$.

Step 4 (normalization). Put $g_k = f^{[k]}(V)/f'(V)$ and
$$H(W) = \frac{f(V + \pi W)}{\pi f'(V)} = g_0\pi^{-1} + W + \sum_{k \ge 2}g_k\pi^{k-1}W^k.$$
The constant term has the value $s - \rho > 0$. For $k \ge 2$, Step 3 gives $\nu(g_k) \ge c_0 - k\Lambda$, so
$$\nu(g_k\pi^{k-1}) \ge (c_0 - \Lambda) + (k - 1)(\rho - \Lambda) \ge c_0 + \rho - 2\Lambda > 0.$$
So $H$ has its coefficients in the valuation ring of $L$, $\nu(H(0)) > 0$ and $H'(0) = 1$.

Step 5 (Hensel). The field $L$ is complete of rank one. Lemma 10.9.3 with $a_0 = 0$ gives a root $w$ of $H$ with $\nu(w) > 0$. Put $V^* = V + \pi w \in L$. Then $f(V^*) = 0$ and $\nu(V^* - V) > \rho > \Lambda$. Lemma 9.10.2 gives $L_{V^*} = L$. This is part 1.

Step 6 (a simple root). We have $H'(W) = f'(V + \pi W)/f'(V)$. All coefficients of $H' - 1$ have positive value and $\nu(w) > 0$, so $\nu(H'(w)) = 0$. Hence $f'(V^*) \ne 0$, and $V^*$ is a simple root of $f$.

Step 7 (part 2). By Lemma 9.4.3, part 2, $\nu(C(V^*)) = \nu(C(V)) < \infty$, so $C(V^*) \ne 0$, and $f(V^*) = 0$ gives $\ell = A(V^*)/C(V^*)$. The coefficients of $f$ lie in $K_0(\ell)$. If $f = 0$, then $C \ne 0$ has a nonzero coefficient $c_j$, the coefficient $a_j$ of $A$ satisfies $a_j = \ell c_j$, and $\ell \in K_0$. Then $\partial\ell = 0$, which is false. So $f \ne 0$, and Step 6 gives part 2.

Step 8 (part 3). The field $L_\ell(V^*)$ is finite over the complete field $L_\ell$, so it is complete. It contains $K_0(V^*)$, so it contains $L_{V^*} = L$. Conversely $\ell, V^* \in L$, so $L_\ell(V^*) \subseteq L$. Hence $L = L_\ell(V^*)$, and $[L : L_\ell] \le \deg f \le \max(\deg A, \deg C)$. The minimal polynomial of $V^*$ over $L_\ell$ divides $f$, and $V^*$ is a simple root of $f$. So $V^*$ is separable over $L_\ell$, and $L/L_\ell$ is separable.

Step 9 (part 4). The field $\operatorname{cl}(\ell)$ is closed and algebraically closed, and it contains $L_\ell$. So it contains $L$, which is algebraic over $L_\ell$. Hence $V \in \operatorname{cl}(\ell)$, and $\operatorname{cl}(V) \subseteq \operatorname{cl}(\ell)$ by Lemma 9.8.2, part 1. Also $\ell \in L \subseteq \operatorname{cl}(V)$, so $\operatorname{cl}(\ell) \subseteq \operatorname{cl}(V)$. If $\ell \in \operatorname{cl}(\emptyset)$, then $V \in \operatorname{cl}(\ell) = \operatorname{cl}(\emptyset)$, which is false. $\square$

The number $\rho$ depends only on $\ell$ and $\Lambda$. The approximation $R$ then only has to be good enough. The proof of separability in Step 8 uses no $p$-basis, so it holds for every $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$.

**Example 9.10.4 (an additive element).** Let $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$ with $\nu(V) > 0$. For example take $V = \pi_2t_2$ with $\pi_2 \in K_0$ of large value; then $L_V = L_{t_2}$. Let $\pi_1 \in K_0$ with $\nu(\pi_1) \ge 0$, and put
$$\ell = \sum_{n \ge 0}\pi_1^nV^{p^n} \in L_V.$$
The series converges, because $n\nu(\pi_1) + p^n\nu(V) \to \infty$.

1. Each term with $n \ge 1$ is a $p$-th power times an element of $K_0$, so $\partial$ kills it, and $\partial\ell = \partial V = 1$. So $\beta = 0$. The values of the terms increase strictly with $n$, so $\nu(\ell) = \nu(V)$ and $c_0 = \nu(V)$.
2. Put $A_N(Y) = \sum_{n \le N}\pi_1^nY^{p^n}$ and $C = 1$. The tail $T_N = \ell - A_N(V)$ has the value $(N + 1)\nu(\pi_1) + p^{N+1}\nu(V)$. For large $N$ this exceeds $\max(\rho, \nu(V))$, so Step 2 of the proof of Theorem 9.10.3 allows $R = A_N$. The polynomial $A_N$ is additive, because $(a + b)^p = a^p + b^p$. So $f(V + \varepsilon) = A_N(V) + A_N(\varepsilon) - \ell = A_N(\varepsilon) - T_N$, and the root of Theorem 9.10.3 is $V^* = V + \varepsilon$ with $A_N(\varepsilon) = T_N$ and $\nu(\varepsilon) = \nu(T_N)$. Here $A_N' = 1$, so the root is simple, and the theorem gives $[L_V : L_\ell] \le p^N$.
3. The bound of part 2 is not sharp, because $L_\ell = L_V$. Put $\Phi(y) = \ell - \sum_{n \ge 1}\pi_1^ny^{p^n}$ on the ball $D = \{y \in L_\ell : \nu(y) \ge \nu(\ell)\}$. For $y, y' \in D$ we have $\nu(\Phi(y)) \ge \nu(\ell)$ and $\nu(\Phi(y) - \Phi(y')) \ge p\,\nu(y - y') \ge \nu(y - y') + (p - 1)\nu(\ell)$. So the iteration $y_{n+1} = \Phi(y_n)$ with $y_0 = \ell$ converges in $L_\ell$ to a fixed point $y$ of $\Phi$ in $D$. The same estimate on the larger ball $\{y \in L_V : \nu(y) \ge \nu(\ell)\}$ shows that $\Phi$ has at most one fixed point there. The element $V$ is a fixed point in this ball, because $\nu(V) = \nu(\ell)$. So $V = y \in L_\ell$, and $L_V = L_\ell$.

For $\pi_1 = 1$ the fixed point is explicit: $V = \ell - \ell^p$ (Exercise 4).

Status: a direct computation from Lemma 9.10.1 and Theorem 9.10.3.

This statement is not in Lean.

**Example 9.10.5 (a $p$-th power).** Let $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$, put $L = L_V$ and $\ell = V^p$. Then $\partial\ell = 0$, and Theorem 9.10.3 does not apply. The space $L^p(x)$ is finite dimensional over the complete field $L^p$, so it is closed. It contains $K_0(V^p)$, so it contains $L_{V^p}$. Since $V \notin L^p(x)$ (Lemma 9.10.1, part 2), we get $V \notin L_{V^p}$. The field $L_{V^p}(V)$ is finite over $L_{V^p}$, so it is complete, and it contains $K_0(V)$. So $L = L_{V^p}(V)$, and $L/L_{V^p}$ is purely inseparable of degree $p$. If $V \in \hat F$, both fields lie between $K_0$ and $\hat F$, so they have the value group $\Gamma$ and the residue field $k$. Then $L/L_{V^p}$ is an immediate extension of degree $p$, that is, a defect extension. So the hypothesis $\partial\ell \ne 0$ of Theorem 9.10.3 cannot be dropped, and its conclusion "separable" fails without it.

Status: elementary, with the cited input of Lemma 9.10.1.

This statement is not in Lean.

**Remark 9.10.6 (perfect fields, the examples of Matignon and Reversat and of Kedlaya and Temkin, and the defect).**

1. Every derivation of a perfect field is zero (Exercise 1). So Theorem 9.10.3 says nothing over a perfect complete field, such as the completion of an algebraic closure of $k((t))$. In such fields the exchange can fail. Temkin recalls an example of Matignon and Reversat [MR84] of a maximal set of topologically algebraically independent elements that does not generate [Te, Remark 5.2.6]. Kedlaya and Temkin [KT] construct endomorphisms of the completion of an algebraic closure of $k((t))$, for a perfect field $k$ of characteristic $p$, that are not surjective. The field $L_V$ of this section is not perfect: by Lemma 9.10.1, part 2, $V \notin L_V^p(x)$. This is the room in which the derivation works. The examples above do not contradict Theorem 9.10.3.
2. Theorem 9.10.3 does not say that $L/L_\ell$ is defectless. A finite separable immediate extension of complete fields of rank one is allowed by the theorem. We do not give an example in which $L/L_\ell$ is separable, immediate and of degree at least $2$, and we do not claim that none exists. Example 9.10.5 gives a purely inseparable immediate extension.

Status: a remark. We did not read the text of [MR84], and we cite it only through [Te, Remark 5.2.6].

This statement is not in Lean.

### Finite extensions of a completion

**Lemma 9.10.7 (a finite separable extension of a completion is a completion).** Let $W \in \hat F \setminus \operatorname{cl}(\emptyset)$, and let $M$ be a field with $L_W \subseteq M \subseteq \hat F$ such that $M/L_W$ is finite and separable. Then $M = L_{V'}$ for some $V' \in M \setminus \operatorname{cl}(\emptyset)$.

Status: a result of this project, with the cited input of Theorem 4.1.2 (through [Kuh10]), Krasner's lemma (Theorem 4.2.9) and Theorem 4.2.11, parts 1 and 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* If $M = L_W$, take $V' = W$. Let $d = [M : L_W] \ge 2$.

Step 1. The field $L_W$ is infinite, so $M = L_W(\xi)$ for a separable $\xi \in M$. Let $Q$ be the minimal polynomial of $\xi$ over $L_W$. Its roots in $\mathbb{M}$ are distinct. Let $\Delta$ be the largest value $\nu(\xi - \xi')$ over the roots $\xi' \ne \xi$ of $Q$.

Step 2. The field $K_0(W)$ is dense in $L_W$. Choose a monic $Q_1 \in K_0(W)[X]$ of degree $d$ whose coefficients are so close to those of $Q$ that $\nu(Q_1(\xi)) > d\Delta$. This is possible, because $Q(\xi) = 0$. Write $Q_1 = \prod_{j \le d}(X - b_j)$ in $\mathbb{M}$. Some $b = b_j$ has $\nu(\xi - b) \ge \nu(Q_1(\xi))/d > \Delta$.

Step 3. The field $L_W(b)$ is finite over $L_W$, so it is complete, hence henselian (Lemma 10.9.3). The conjugates of $\xi$ over $L_W(b)$ are roots of $Q$, and $\xi$ is separable over $L_W(b)$. Theorem 4.2.9 gives $\xi \in L_W(b)$. So $M \subseteq L_W(b)$, and $[L_W(b) : L_W] \le \deg Q_1 = d$. Hence $L_W(b) = M$, $b \in M$, and $Q_1$ is the minimal polynomial of $b$ over $L_W$. Since $M/L_W$ is separable, $Q_1$ is separable, and $b$ is separable over $K_0(W)$.

Step 4. Put $F_2 = K_0(W, b) \subseteq \hat F$. It is finite and separable over $k(x, W)$, and it is immediate over $k(x, W)$, because $\hat F$ is immediate over $K_0$. The element $W$ is transcendental over $K_0$, hence over $K^h = k(x)^h$. The extension $K^h(W)/K^h$ lies in $\hat F$, so it is immediate. The field $K^h$ is algebraic over $K_0$, so $\operatorname{dist}(W, K^h) \le \Lambda^{ac}(W) < \infty$. Also $m \ge 2$. So Theorem 4.1.2, part 1, applies to $t = W$ and the field $F_2$. It gives $V$ in a henselization $F_2^h$ with $F_2^h = k(x, V)^h$.

Step 5. The field $\hat F$ is complete of rank one, hence henselian. By Theorem 4.2.11, part 1, there is a unique valued isomorphism $\psi : F_2^h \to h(F_2)$ over $F_2$ onto the henselization of $F_2$ inside $\hat F$. Put $V' = \psi(V)$. Then $\psi$ maps $k(x, V)$ onto $k(x, V')$ and $F_2^h = k(x, V)^h$ onto $h(F_2)$, so $h(F_2) = h(K_0(V'))$ by the uniqueness in Theorem 4.2.11, part 1.

Step 6. By Theorem 4.2.11, part 3, a field of rank one is dense in its henselization. So $L_{V'}$ is the closure of $h(K_0(V')) = h(F_2)$, which is the closure of $F_2$. Now $F_2 = \bigoplus_{i < d}K_0(W)b^i$ and $M = \bigoplus_{i < d}L_Wb^i$, since $b$ has the degree $d$ over both fields. On the finite dimensional space $M$ over $L_W$ all norms are equivalent, so $F_2$ is dense in $M$. The field $M$ is complete. So the closure of $F_2$ is $M$, and $M = L_{V'}$.

Step 7. If $V' \in \operatorname{cl}(\emptyset)$, then $M = L_{V'} \subseteq \operatorname{cl}(\emptyset)$, against $W \in M \setminus \operatorname{cl}(\emptyset)$. $\square$

**Proposition 9.10.8 (finite extensions of $L_u$).** Let $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and let $M$ be a field with $L_u \subseteq M \subseteq \hat F$ and $[M : L_u] < \infty$. Then:

1. $[M : M^p] = p^{m+1}$, and $M^p(x) \ne M$;
2. each $W \in M \setminus M^p(x)$ satisfies $W \notin \operatorname{cl}(\emptyset)$, and $M$ is a finite separable extension of $L_W$;
3. $M = L_{V'}$ for some $V' \in M \setminus \operatorname{cl}(\emptyset)$.

Status: a result of this project, with the cited input of Lemmas 9.8.18 and 9.8.19 and Lemmas 9.10.1 and 9.10.7 and Theorem 9.10.3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.10.1, part 3, $[L_u : L_u^p] = p^{m+1}$. Lemma 9.8.18 gives $[M : M^p] = p^{m+1}$. By Lemma 9.8.19, $[M^p(x) : M^p] = p^m < p^{m+1}$.

(2) Step 1. Let $M_s$ be the separable closure of $L_u$ in $M$. Lemma 9.10.7 with $W = u$ gives $M_s = L_V$ for some $V \in M_s \setminus \operatorname{cl}(\emptyset)$. The extension $M/L_V$ is finite and purely inseparable, so each $y \in M$ has $y^{p^j} \in L_V$ for some $j \ge 0$.

Step 2. Let $W \in M \setminus M^p(x)$. Let $q_0 = p^j$ be least with $W^{q_0} \in L_V$, and put $\ell = W^{q_0}$. We claim that $\ell \notin L_V^p(x)$. If $q_0 = 1$, then $\ell = W \notin M^p(x) \supseteq L_V^p(x)$. Let $q_0 \ge p$, and assume $\ell = \sum_\alpha c_\alpha^px^\alpha$ with $c_\alpha \in L_V$ and $\alpha \in \{0, \dots, p - 1\}^m$. Also $\ell = (W^{q_0/p})^p \cdot x^0$ with $W^{q_0/p} \in M$. The monomials $x^\alpha$ are linearly independent over $M^p$ (Lemma 9.8.19). Comparing the coefficients at $x^0$ gives $c_0^p = (W^{q_0/p})^p$, so $W^{q_0/p} = c_0 \in L_V$. This contradicts the choice of $q_0$.

Step 3. By Lemma 9.10.1, part 2, $\partial\ell \ne 0$ for the derivation of $L_V$. Theorem 9.10.3 gives that $L_V$ is finite over $L_\ell$. Since $\ell \in K_0(W)$, we have $L_\ell \subseteq L_W \subseteq M$. So $M$ is finite over $L_\ell$, hence over $L_W$.

Step 4. If $W \in \operatorname{cl}(\emptyset)$, then $L_W \subseteq \operatorname{cl}(\emptyset)$, and $M$, which is algebraic over $L_W$, lies in the algebraically closed field $\operatorname{cl}(\emptyset)$. This is false, because $u \in M \setminus \operatorname{cl}(\emptyset)$.

Step 5. By Lemma 9.10.1, part 3, applied to $W \in \hat F$, $(x, W)$ is a $p$-basis of $L_W$. By Lemma 9.8.19, $x$ is $p$-independent in $M$, and $W \notin M^p(x)$. So $(x, W)$ is $p$-independent in $M$. Lemma 9.8.18 gives that $M/L_W$ is separable.

(3) Part 1 gives some $W \in M \setminus M^p(x)$. By part 2, $W \in \hat F \setminus \operatorname{cl}(\emptyset)$ and $M/L_W$ is finite and separable. Lemma 9.10.7 with this $W$ gives part 3. $\square$

### The property M when $F$ is algebraic over a completion

**Theorem 9.10.9 (algebraic over a completion).** Let $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and let $F$ be algebraic over $L_u$, separable or not. Then $\hat F = L_u(F) = L_{V'}$ for some $V' \in \hat F \setminus \operatorname{cl}(\emptyset)$, condition (C) holds at $V'$, and M($F$) holds. The valuation $\nu$ has local uniformization on $F$.

Status: a result of this project, with the cited input of Proposition 9.10.8, Theorem 3.57.5 and Corollary 3.57.6. The step from (C) to M($F$) is case 6 of Theorem 9.7.2 and case (C) of Theorem 9.5.22. What is new is the step from "algebraic over $L_u$" to (C). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $M = L_u(F) = L_u(t_1, t_2)$ is finite over $L_u$, so it is complete. It lies in $\hat F$, because $u \in \hat F$, and it contains $F$. So $M = \hat F$. Proposition 9.10.8, part 3, gives $V' \in \hat F \setminus \operatorname{cl}(\emptyset)$ with $\hat F = L_{V'}$. The extension $K_0(V')/K_0$ is immediate, because $V' \in \hat F$. So $F$ lies in the closure $\bar E_1$ of $E_1 = K_0(V')$, and Theorem 3.57.5 applies with $t_1 := V'$ and $s = 2$. Corollary 3.57.6 gives M($F$) and local uniformization. $\square$

Theorem 9.10.9 holds in Setting G of Section 9.60, with $V \in F$ (Theorem 9.66.1).

**Corollary 9.10.10 (condition (C), the gap and the exchange question).**

1. The following are equivalent: (a) condition (C) holds at some $V \in \hat F$; (b) $\hat F = L_V$ for some $V \in \hat F$; (c) $F$ is separable algebraic over $L_u$ for some $u \in \hat F \setminus \operatorname{cl}(\emptyset)$; (d) $F$ is algebraic over $L_u$ for some $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. If they hold, then M($F$) holds.
2. Let $u$, $B = k(x, u)$ and $\hat N$ be as in Theorem 9.5.16, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. If $\eta$ is algebraic over $\hat N$, separable or not, then M($F$) holds. So the gap of Corollary 9.5.18 stays open only when $\eta$ is transcendental over $\hat N$, that is, in the case that the text after Corollary 9.5.18 calls Type I. The inseparable Type II case is closed.
3. In the inseparable case of Proposition 9.8.22, M($F$) holds.
4. Let $u, \eta \in \hat F \setminus \operatorname{cl}(\emptyset)$ with $\eta$ algebraic over $L_u$, and put $M = L_u(\eta)$. If $\eta \notin M^p(x)$, then $M$ is finite and separable over $L_\eta$. In particular $u$ is algebraic over $L_\eta$. So Question 9.8.24 has the answer yes whenever $\eta \notin L_u(\eta)^p(x)$, and in particular in the inseparable case of Proposition 9.8.22, where the hypothesis of Proposition 9.8.23 holds.

Status: a result of this project, with the cited input of Theorem 9.10.9, Proposition 9.10.8, Proposition 9.8.6 and Lemma 9.8.2. The proof in this section has not had an outside reading. Question 9.8.24 in the case $\eta \in L_u(\eta)^p(x)$ stays open.

This statement is not in Lean.

*Proof.* (1) Let (a) hold at $V$. The closure of $K_0(V)$ is $L_V \subseteq \hat F$, and it contains $F$, so it contains $\hat F$. This gives (b). Let (b) hold. Then $F \subseteq L_V$, so $F$ is separable algebraic over $L_V$. If $V \in \operatorname{cl}(\emptyset)$, then $F \subseteq \operatorname{cl}(\emptyset)$ and $\tau(F) = 0$, against Proposition 9.8.6. This gives (c). Clearly (c) gives (d). Theorem 9.10.9 gives (a) from (d), and M($F$).

(2) The element $u \in F^h \subseteq \hat F$ is transcendental over $K_0$ with $\operatorname{dist}(u, K_0) < \infty$, so $u \notin \operatorname{cl}(\emptyset)$ by Proposition 9.8.6. By Lemma 9.8.2, part 4, $\hat N = L_u$. The field $h(B(\eta))$ is algebraic over $B(\eta) \subseteq L_u(\eta)$, and $\eta$ is algebraic over $L_u$. So $F$ is algebraic over $L_u$, and Theorem 9.10.9 applies.

(3) In Proposition 9.8.22, $\hat F = L_u(\eta)$ with $\eta$ algebraic over $L_u$, so $F$ is algebraic over $L_u$. If $u \in \operatorname{cl}(\emptyset)$, then $L_u \subseteq \operatorname{cl}(\emptyset)$, and $F \subseteq \operatorname{cl}(\emptyset)$ because $\operatorname{cl}(\emptyset)$ is algebraically closed. Then $\tau(F) = 0$, against Proposition 9.8.6. So $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and Theorem 9.10.9 applies. This argument does not use that $\eta$ is inseparable over $L_u$.

(4) The field $M$ is finite over $L_u$ and lies in $\hat F$. Proposition 9.10.8, part 2, with $W = \eta$ gives the first claim. Then $u \in M$ is algebraic over $L_\eta$. In Question 9.8.24 the elements $u, \eta \in F^h$ are transcendental over $K_0$ with finite distances to $K_0$, so they lie outside $\operatorname{cl}(\emptyset)$ by Proposition 9.8.6. In the inseparable case of Proposition 9.8.22, $u \notin \operatorname{cl}(\emptyset)$ by the proof of part 3, $\eta \notin \operatorname{cl}(\emptyset)$ by its part 3 and Proposition 9.8.6, $M = L_u(\eta) = \hat F$, and $\eta \notin \hat F^p(x)$ by its part 1. $\square$

In Setting G, the Type I gap of part 2 at an element of $F$ is described by Proposition 9.66.5.

Corollary 9.65.4 adds more forms to the list of part 1: (C) for any coordinates whose values form a basis of $\Gamma$, a dense subfield of transcendence degree at most $m + 1$, and a field $K_0(z)$ with $z \in F$ that is dense in $F$. Theorem 9.65.2 is the form of Theorem 9.10.3 in several variables.

The results from Lemma 9.10.1 to Proposition 9.10.8, and Proposition 9.8.6, hold with $\hat F$ replaced by the completion $\hat L$ of any field $L$ with $K_0 \subseteq L \subseteq \tilde\Omega$ that is immediate over $K_0$. This also holds when $\lambda_2 = \infty$, as long as $m \ge 2$ (Proposition 9.51.1). The field $\hat L$ can be finite over $L_u$ and not contained in $\hat F$. Theorem 9.51.2 uses this to treat the finite immediate extensions of $N_2$.

### The case $\tau = 1$

**Proposition 9.10.11 ($\tau = 1$).** Let $\lambda_1 < \infty$ and $\tau(F) = 1$, and let $i \in \{1, 2\}$ with $F \subseteq \operatorname{cl}(t_i)$ (Lemma 9.8.5).

1. If $t_{3-i}$ is algebraic over $L_{t_i}$, separable or not, then (C) holds, and M($F$) holds.
2. If (C) fails, then $F$ is algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. In particular $t_{3-i}$ is transcendental over $L_{t_i}$ for each $i$ with $F \subseteq \operatorname{cl}(t_i)$.

Status: a result of this project, with the cited input of Proposition 9.8.6, Theorem 9.10.9 and Corollary 9.10.10. Part 1 extends Proposition 9.8.25, part 2, which needs that $F$ is separable over $L_{t_i}$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Proposition 9.8.6, $t_1, t_2 \notin \operatorname{cl}(\emptyset)$, because $\lambda_1 < \infty$ and $\lambda_2 < \infty$. The field $F = K_0(t_i)(t_{3-i})$ is algebraic over $L_{t_i}$ if and only if $t_{3-i}$ is. So part 1 is Theorem 9.10.9 with $u = t_i$, and part 2 is Corollary 9.10.10, part 1. $\square$

So for $\tau(F) = 1$ the case that this chapter cannot treat is the case where $F \subseteq \operatorname{cl}(t_i)$ and $F$ is algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. We call it *pure Type I*. By Proposition 9.8.20, a field with $\tau(F) = 1$ and $[\hat F : \hat F^p] = p^{m+2}$ is of pure Type I. Pure Type I occurs: the field $F_{ex}$ of Section 9.71 is of pure Type I, and it lies in cell 4 (Proposition 9.79.13, part 4).

### The root of the polynomial of Setting S

In the main case of Setting S (Definition 3.59.1) for the data of T5-R, we have $E = k(x, t_1)$, the generator is $t = t_2$, and $g \in E[X]$ is the monic polynomial of Setting S, with the roots $\eta_1, \dots, \eta_d$ in an algebraic closure $\Omega$ of $F^h$. We take $F^h = h(F) \subseteq \hat F$ and $\Omega$ inside $\mathbb{M}$.

**Lemma 9.10.12 (the roots of $g$).** Assume the main case of Setting S, and let $\eta$ be any root of $g$ in $\Omega$. Put $z = t_2 - \eta$.

1. $\eta$ is transcendental over $K_0$.
2. $t_1$ is algebraic over $K_0(\eta)$, $\eta$ is algebraic over $K_0(t_1)$, and $\operatorname{cl}(\eta) = \operatorname{cl}(t_1)$.
3. $\eta \in \operatorname{cl}(t_2)$ if and only if $t_1 \in \operatorname{cl}(t_2)$, if and only if $F \subseteq \operatorname{cl}(t_2)$.
4. $\eta$ is algebraic over $L_{t_2}$ if and only if $t_1$ is, if and only if $F$ is.
5. If $\tau(F) = 2$, then $\eta \notin \operatorname{cl}(t_2)$, $z \notin \operatorname{cl}(t_1)$, and $\operatorname{dist}(\eta, K_0(t_2)^{ac}) < \infty$.

Status: a result of this project, with the cited input of Lemma 3.59.2, Proposition 3.59.4, part 4, and Proposition 9.8.6. The proof is elementary. For a root $\eta \in F^h$, part 3 contains the first claim of Corollary 9.8.10, part 4. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Proposition 3.59.4, part 4, $\nu(t_2 - \eta) \ge \delta$, and by Lemma 3.59.2, part 1, $\delta = \sup\nu(t_2 - E) = \lambda_2$. Put $\mu = \operatorname{dist}(t_2, K_0)$. Then $\mu \le \lambda_2 = \delta$. By Proposition 9.8.6, $\nu(t_2 - a) < \mu$ for each $a \in K_0^{ac}$. If $\eta \in K_0^{ac}$, then $\nu(t_2 - \eta) < \mu \le \delta$, which is false.

(2) The root $\eta$ of $g \in K_0(t_1)[X]$ is algebraic over $K_0(t_1)$, so $K_0(t_1, \eta)$ has the transcendence degree $1$ over $K_0$. By part 1, $t_1$ is algebraic over $K_0(\eta)$. So $K_0(\eta)^{ac} = K_0(t_1)^{ac}$, and the closures agree.

(3) The field $\operatorname{cl}(t_2)$ is algebraically closed and contains $K_0$. If $\eta \in \operatorname{cl}(t_2)$, then it contains $K_0(\eta)^{ac} \ni t_1$. If $t_1 \in \operatorname{cl}(t_2)$, then $F = K_0(t_1, t_2) \subseteq \operatorname{cl}(t_2)$. If $F \subseteq \operatorname{cl}(t_2)$, then $\eta \in K_0(t_1)^{ac} \subseteq \operatorname{cl}(t_2)$.

(4) This is the same argument with the algebraic closure of $L_{t_2}$ in place of $\operatorname{cl}(t_2)$, and $t_2 \in L_{t_2}$.

(5) If $\eta \in \operatorname{cl}(t_2)$, then $F \subseteq \operatorname{cl}(t_2)$ by part 3, and $\tau(F) \le 1$. If $z \in \operatorname{cl}(t_1) = \operatorname{cl}(\eta)$, then $t_2 = \eta + z \in \operatorname{cl}(t_1)$, so $F \subseteq \operatorname{cl}(t_1)$ and $\tau(F) \le 1$. The distance is finite by Lemma 9.8.2, part 3. $\square$

**Theorem 9.10.13 (the descent from the field of condition H2).** Assume the hypotheses of Proposition 9.5.8: the main case of Setting S, a root $\eta \in F^h$ of $g = P(X) - t_1$, and $z = t_2 - \eta$ dense or of transcendental type over $K_0(\eta)$. Then M($F$) holds, and $\nu$ has local uniformization on $F$, unless all of the following hold:

- $\eta \in \operatorname{cl}(t_2)$, equivalently $F \subseteq \operatorname{cl}(t_2)$, and then $\tau(F) = 1$;
- $\eta$ is transcendental over $L_{t_2}$;
- (C) fails.

Outside this case there is a datum of Theorem 9.4.6 with $B = K_0(t_2)$, or (C) holds.

Status: a result of this project, with the cited input of Proposition 9.5.8, part 1, Theorem 9.4.6, Proposition 9.8.6, Corollary 9.8.10, Lemma 9.10.12 and Theorem 9.10.9. It removes the inseparable case from the case left open by Corollary 9.8.10, part 4. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Case 1: $\eta \notin \operatorname{cl}(t_2)$. Put $B = K_0(t_2) \subseteq F$. Then $t_1 = P(\eta) \in B(\eta)$, so $F \subseteq B(\eta) \subseteq h(B(\eta))$. Proposition 9.5.8, part 1, with $r = t_2 \in F \setminus E$ gives M($K_0(\eta, t_2)$), that is M($B(\eta)$). By Lemma 9.8.2, part 3, $\operatorname{dist}(\eta, B^{ac}) < \infty$. So $(B, \eta)$ is a datum of Theorem 9.4.6, and M($F$) holds. This is Corollary 9.8.10, part 2.

Case 2: $\eta \in \operatorname{cl}(t_2)$ and $\eta$ is algebraic over $L_{t_2}$, separable or not. By Lemma 9.10.12, part 4, $F$ is algebraic over $L_{t_2}$. By Proposition 9.8.6, $t_2 \notin \operatorname{cl}(\emptyset)$. Theorem 9.10.9 gives (C) and M($F$).

Case 3: (C) holds. Then M($F$) holds by Theorem 3.57.5 and Corollary 3.57.6.

In the remaining case, $F \subseteq \operatorname{cl}(t_2)$ by Lemma 9.10.12, part 3, and $\tau(F) = 1$ by Proposition 9.8.6. Local uniformization follows from M($F$) by Lemma 3.45.6. $\square$

The hypotheses of Proposition 9.5.8 can fail in two ways. First, no root of $g$ need lie in $F^h$. If $g$ is separable and the Krasner condition (K) holds, then a root lies in $F^h$ by Theorem 3.59.14, part 1. If $g$ is purely inseparable, for example $g = X^q - b$, then no root lies in $F^h$ (the text after Theorem 3.59.14). Second, let $\eta \in F^h$. Then $z \in F^h$ is transcendental over $K_0(\eta)$, because $t_2$ is transcendental over $K_0(t_1)^{ac} = K_0(\eta)^{ac}$. The extension $K_0(\eta, z)/K_0(\eta)$ lies in $\hat F$, so it is immediate, and $\nu(z - K_0(\eta))$ has no largest element (Lemma 9.2.2, part 1). So $z$ is dense over $K_0(\eta)$, or its approximation type over $K_0(\eta)$ is transcendental or algebraic (Section 3.58). The hypothesis fails only in the algebraic type. If $\tau(F) = 2$, then $z$ is not dense over $K_0(\eta)$, because $z \notin \operatorname{cl}(t_1) = \operatorname{cl}(\eta)$ (Lemma 9.10.12, part 5). We do not know how to treat these cases.

**Example 9.10.14 (the part (Q-a) of Question 3.59.23).** Keep the data before Corollary 9.8.11: $p = 2$, $t_1 = \vartheta^2 + \vartheta$, $z$ transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$ and not in the closure of $K_0(\vartheta)$, and $t_2 = \vartheta + z$. Here $\lambda_2 = -1$ (Example 9.1.8), so these are data of T5-R. Assume (Q-a): $z$ is of transcendental type over $K_0(\vartheta)$, and $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) = \infty$. The element $\vartheta \in F^h$ is a root of $g = X^2 + X - t_1 = P(X) - t_1$ with $P = X^2 + X \in K_0[X]$ (Example 3.59.21, part (b)). So the hypotheses of Proposition 9.5.8 hold with $\eta = \vartheta$. By Corollary 9.8.11, $\vartheta \in \operatorname{cl}(t_2)$ and $\tau(F) = 1$. Theorem 9.10.13 gives: M($F$) holds if $\vartheta$ is algebraic over $L_{t_2}$, separable or not, equivalently if $t_1$ is algebraic over $L_{t_2}$ (Lemma 9.10.12, part 4). Before this section, only the separable case was known (Corollary 9.8.10, part 3). So the open part of (Q-a) is: $\vartheta$ is transcendental over $L_{t_2}$, and (C) fails. That is pure Type I at $t_2$. Without (Q-a), that is with $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) < \infty$, Case 1 of the proof of Theorem 9.10.13 is Proposition 9.5.6.

Status: a result of this project, with the cited input of Corollary 9.8.11, Example 3.59.21 and Theorem 9.10.13. Section 9.20 shows that (Q-a) never holds (Corollary 9.20.20). So this example has no instance, and its open part, pure Type I at $t_2$, does not occur in the data of Question 3.59.23.

This statement is not in Lean.

### The class (O) and the reduction of cell 4

**Definition 9.10.15 (the class (O)).** A field $F$ of the data of T5-R lies in the class (O) if the following hold:

1. $F$ lies in cell 4 (Section 9.1): Setting S in the main case, with no good pair inside $F$;
2. (C) fails;
3. there is no datum of Theorem 9.4.6: no field $B$ with $k \subseteq B \subseteq F$ and no $\eta \in F^h$ with $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$.

Status: a definition of this project. Conditions 2 and 3 are the failure of cases 6 and 5 of Theorem 9.7.2, that is of cases (C) and (B) of Theorem 9.5.22.

This statement is not in Lean.

**Theorem 9.10.16 (the reduction of cell 4).**

1. Each field of cell 4 that is not in (O) has M($F$), and $\nu$ has local uniformization on it. So M holds on all of cell 4 if and only if M holds on (O).
2. No field of (O) satisfies one of the cases 1 to 9 of Theorem 9.7.2 or one of the cases (A) to (F) of Theorem 9.5.22.
3. Each $F$ in (O) has $\lambda_1 < \infty$, $\tau(F) \in \{1, 2\}$ and $t_1, t_2 \notin \operatorname{cl}(\emptyset)$, and $F$ is algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$.
4. Let $F$ be in (O) with $\tau(F) = 1$. Then $F$ is of pure Type I: $t_{3-i}$ is transcendental over $L_{t_i}$ for each $i$ with $F \subseteq \operatorname{cl}(t_i)$.
5. Let $F$ be in (O) with $\tau(F) = 2$, let $B$ be a field with $k \subseteq B \subseteq F$ and $\operatorname{trdeg}(K_0(B)/K_0) \le 1$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. Then $\operatorname{dist}(\eta, B^{ac}) < \infty$, and M($B(\eta)$) does not hold.
6. Let $F$ be in (O), and let $g = P(X) - t_1$ have a root $\eta \in F^h$ such that $z = t_2 - \eta$ is dense or of transcendental type over $K_0(\eta)$. Then $\eta \in \operatorname{cl}(t_2)$, $\eta$ is transcendental over $L_{t_2}$, and $\tau(F) = 1$.

Status: a result of this project, with the cited input of Theorems 9.4.6, 9.5.22 and 9.7.2, Theorems 3.47.2, 3.57.5 and 3.58.7, Lemma 9.6.1, Propositions 9.8.6 and 9.8.8, and Theorems 9.10.9 and 9.10.13. Part 1 is a reduction. It does not prove M on (O). For the fields of Test 2 type of Section 9.20 with $P = X^2 + X$ and $\eta = \vartheta^\circ$, part 6 is vacuous: such a field lies in cell 3 (Corollary 9.20.18), and (O) is part of cell 4. The proof in this section has not had an outside reading. Section 9.94 shows that no field of (O) meets the hypotheses of part 6, so that part is vacuous on (O) (Corollary 9.94.11, part 1).

This statement is not in Lean.

*Proof.* (1) A field of cell 4 outside (O) satisfies (C), and then M($F$) holds by Theorem 3.57.5 and Corollary 3.57.6, or it has a datum of Theorem 9.4.6, and then M($F$) holds by Theorem 9.4.6. Local uniformization follows by Lemma 3.45.6.

(2) Let $F$ be in cell 4. We show that each case puts $F$ outside (O).

- Case 1 of Theorem 9.7.2, $\lambda_1 = \infty$. Then $t_1$ lies in the closure of $K_0$, so $F \subseteq L_{t_2}$, and (C) holds at $t_2 \in F$.
- Cases 2 and 3. A field in cell 4 is in Setting S, so the type of $t_2$ over $E$ is algebraic, and it has no good pair of generators. So these cases do not occur in cell 4.
- Case 4, that is case (A). There are $u, v \in F$ with $F \subseteq h(k(x, u, v))$ and $v$ dense or of transcendental type over $B = k(x, u)$. The element $u$ is transcendental over $K_0$, since $\operatorname{trdeg}_kF = m + 2$. If $v$ is dense over $B$, then $v \in L_u$. The field $L_u$ is complete, hence henselian, and it contains $k(x, u, v)$, so it contains $h(k(x, u, v)) \supseteq F$ by Theorem 4.2.11, part 1. So (C) holds at $u$. If $v$ is not dense, then $\operatorname{dist}(v, B) < \infty$, and the approximation type of $v$ over $B$ is transcendental (Lemma 3.58.4, part 1). Lemma 9.6.1, part 1, gives $\operatorname{dist}(v, B^{ac}) \le \operatorname{dist}(v, B) < \infty$. The field $B$ is in Setting RF, so M($B$) holds by Theorem 3.47.2, part 3, and M($B(v)$) holds by Theorem 3.58.7. So $(B, v)$ is a datum of Theorem 9.4.6.
- Cases 5 and 6, that is cases (B) and (C). These are excluded by conditions 3 and 2 of Definition 9.10.15.
- Cases 7 and 8, that is cases (D) and (E), and case (F). By the text after Theorem 9.5.22, (D) gives (F) and (F) gives (C), and (E) is a special case of (B) and (C).
- Case 9. The data of Proposition 3.59.22 have the good pair of generators $(\zeta, t_2)$ by Proposition 9.4.15, because $F = k(x, \zeta, t_2)$. So they are not in cell 4. The two further cases of Section 9.5 are Propositions 9.5.6 and 9.5.7, and they are cases of (E).

(3) Case 1 of part 2 gives $\lambda_1 < \infty$. Proposition 9.8.6 gives $\tau(F) \in \{1, 2\}$ and $t_1, t_2 \notin \operatorname{cl}(\emptyset)$. The last claim is Corollary 9.10.10, part 1, because (C) fails.

(4) This is Proposition 9.10.11, part 2.

(5) The field $K_0(B)$ has the transcendence degree at most $1$ over $K_0$. So there is $b \in B$ with $K_0(B)^{ac} = K_0(b)^{ac}$, and $\operatorname{cl}(B) = \operatorname{cl}(b)$. Assume that $\operatorname{dist}(\eta, B^{ac}) = \infty$. Since $B^{ac} \subseteq K_0(B)^{ac}$, also $\operatorname{dist}(\eta, K_0(B)^{ac}) = \infty$, and $\eta \in \operatorname{cl}(b)$ by Lemma 9.8.2, part 3. The field $h(B(\eta))$ is algebraic over $B(\eta) \subseteq \operatorname{cl}(b)$, so $F \subseteq \operatorname{cl}(b)$, and $\tau(F) \le 1$. This is false. So the distance is finite. If M($B(\eta)$) held, then $(B, \eta)$ would be a datum of Theorem 9.4.6, against condition 3 of Definition 9.10.15.

(6) By the proof of Theorem 9.10.13, if $\eta \notin \operatorname{cl}(t_2)$, then $(K_0(t_2), \eta)$ is a datum of Theorem 9.4.6, and if $\eta$ is algebraic over $L_{t_2}$, then (C) holds. Both are excluded in (O). So $\eta \in \operatorname{cl}(t_2)$ and $\eta$ is transcendental over $L_{t_2}$. Lemma 9.10.12, part 3, gives $F \subseteq \operatorname{cl}(t_2)$, so $\tau(F) = 1$. $\square$

For $\tau(F) = 2$, condition 2 of Definition 9.10.15 always holds (Proposition 9.8.8, part 2). So a field with $\tau(F) = 2$ in cell 4 lies in (O) exactly when it has no datum of Theorem 9.4.6. By part 5, for a field $B$ of transcendence degree at most $1$ over $K_0$ the distance condition of Theorem 9.4.6 holds with no work, and only M($B(\eta)$) can fail. This is Theorem 9.8.9 in the language of (O). Part 6 shows that for a field of (O) the descent from the field of condition H2 can only reach the class $\tau = 1$.

**Question 9.10.17 (the class (O)).**

1. Is the class (O) empty, for example for $m = 2$? A yes proves T5-R in cell 4, by Theorem 9.10.16, part 1.
2. Does M($F$) hold for each $F$ in (O)? On the part of (O) with $\tau(F) = 2$ the answer is no for each field, by Remark 9.19.1, so there the question is whether this part is empty, that is whether M holds on each field of cell 4 with $\tau(F) = 2$. Corollary 9.46.3 extends this, so the question has two parts.
   - (a) Is the part of (O) with $F \not\subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ empty? M fails on each field of this part (Corollary 9.46.3), and this part contains the part with $\tau(F) = 2$.
   - (b) Does M($F$) hold for each $F$ in (O) with $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$?
3. Is there a field of the data of T5-R, in cell 4 or not, of pure Type I, that is with $\tau(F) = 1$ and $F$ algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$? Does some field of (O) have $\tau(F) = 2$? The second question is a form of Question 9.8.26.
4. Let $u, \eta \in F^h$ be as in Question 9.8.24, with $\eta \in L_u(\eta)^p(x)$. Is $u$ algebraic over $L_\eta$?

Status: open. We know no field in (O). The first question of part 3 has the answer yes: the field $F_{ex}$ of Section 9.71 is of pure Type I, and it lies in cell 4 (Proposition 9.79.13, part 4). Theorem 9.7.2 already contains every case that we can prove in cell 4: by Theorem 9.10.16, part 2, the class (O) is the part of cell 4 outside its cases 5 and 6.

This statement is not in Lean.

A field of pure Type I has no complete field $L_W$ over which $\hat F$ is finite. So Theorem 9.10.3 has no element $\ell$ to work with there, and a proof of M on (O) needs a new idea. In part 4 the element $\eta$ lies in the kernel of the derivation of $L_u(\eta) = L_{V'}$ (Proposition 9.10.8, part 3), so $L_u(\eta)$ is not separable over $L_\eta$ (Exercise 3), and the étale exchange does not apply.

### Exercises

1. Let $L$ be a perfect field of characteristic $p$, and let $D$ be a derivation of $L$. Show that $D = 0$. Hint: each $y \in L$ is $w^p$ for some $w \in L$, and $D(w^p) = pw^{p-1}D(w)$.
2. Let $V \in \mathbb{M} \setminus \operatorname{cl}(\emptyset)$, let $c \in K_0^\times$ and $b \in K_0$, and put $V_1 = cV + b$. Show that $L_{V_1} = L_V$, that $\Lambda^{ac}(V_1) = \nu(c) + \Lambda^{ac}(V)$, and that the derivation $\partial_1$ of Lemma 9.10.1 for $V_1$ is $c^{-1}\partial$. Hint: $\nu(V_1 - a) = \nu(c) + \nu(V - c^{-1}(a - b))$, and use the uniqueness in Lemma 9.10.1, part 1.
3. In the setting of Lemma 9.10.1, let $\ell \in L^p(x)$. Show that $L_\ell \subseteq L^p(x)$, and that $L$ is not separable algebraic over $L_\ell$. Hint: $L^p(x)$ is closed in $L$. If $L$ were separable algebraic over $L_\ell$, then it would be separable algebraic over $L^p(x)$, but $L/L^p(x)$ is purely inseparable of degree $p$.
4. In Example 9.10.4 let $\pi_1 = 1$. Show directly that $\ell - \ell^p = V$, so that $V \in K_0(\ell)$. Hint: $\ell^p = \sum_{n \ge 1}V^{p^n}$, and the $p$-th power map is continuous and additive.
5. Let $V = x_1^{1/p} \in \mathbb{M}$. Show that $\operatorname{dist}(V, K_0) = \nu(x_1)/p$ and $\Lambda^{ac}(V) = \infty$. So the equality $\Lambda^{ac}(V) = \operatorname{dist}(V, K_0)$ of the Setting needs $V \in \hat F$. Hint: $\nu(V) = \nu(x_1)/p \notin \Gamma$, so $\nu(V - c) = \min(\nu(V), \nu(c)) \le \nu(x_1)/p$ for each $c \in K_0$, and $V \in K_0^{ac}$.
6. Let $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and let $M$ be finite over $L_u$ with $M \subseteq \hat F$. Let $W \in M \setminus M^p(x)$. Show that $\operatorname{cl}(W) = \operatorname{cl}(u)$. Hint: Proposition 9.10.8, part 2, and the argument of Step 9 of the proof of Theorem 9.10.3.

### What this section does not prove

- It does not prove T5-R in cell 4. It reduces cell 4 to the class (O) (Theorem 9.10.16), and it does not decide whether (O) is empty or whether M holds on (O) (Question 9.10.17).
- It does not treat pure Type I: $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_i)$, and $F$ algebraic over no $L_u$. It does not decide whether such fields exist.
- It does not decide whether a field with $\tau(F) = 2$ lies in cell 4 (Question 9.8.26) or in (O).
- It does not answer Question 9.8.24 when $\eta \in L_u(\eta)^p(x)$.
- It does not treat the cases where the hypotheses of Proposition 9.5.8 fail: no root of $g$ in $F^h$, or $z$ of algebraic type over $K_0(\eta)$.
- It does not show that $L_V/L_\ell$ in Theorem 9.10.3 is defectless, and it gives no example of a separable immediate extension $L_V/L_\ell$ of degree at least $2$.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Definition 9.10.15 is a definition of this project.
- Lemma 9.10.1, Lemma 9.10.2, Theorem 9.10.3, Lemma 9.10.7, Proposition 9.10.8, Theorem 9.10.9, Corollary 9.10.10, Proposition 9.10.11, Lemma 9.10.12, Theorem 9.10.13 and Theorem 9.10.16 are results of this project. Lemma 9.10.7 and Theorem 9.10.9 rest on Theorem 4.1.2 and Theorem 3.57.5. Theorem 9.10.13 and Theorem 9.10.16 rest on Theorem 9.4.6. They are proved relative to these inputs. The step from (C) to M($F$) in Theorem 9.10.9 is case 6 of Theorem 9.7.2.
- Examples 9.10.4, 9.10.5 and 9.10.14 are computations. Remark 9.10.6 is a remark.
- Question 9.10.17 is open.
- A reading inside the project (research notes, round 5, with a referee report on it) checked the proofs of Lemmas 9.10.1 and 9.10.2, Theorem 9.10.3, Lemma 9.10.7, Proposition 9.10.8, Theorem 9.10.9, Corollary 9.10.10, Proposition 9.10.11, Lemma 9.10.12 and Theorem 9.10.13 in an earlier form, and found no false step. Its repairs are in this text: the claims on the $p$-degree in Lemma 9.10.1, part 3, need the value group $\Gamma$; the proof of separability in Theorem 9.10.3 uses the simple root and no $p$-basis; Proposition 9.8.6 is used for $y \in \hat F$; and the class (O) replaces two larger classes of the research notes. No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The derivation $\partial$, the étale exchange and the class (O) come from the fifth round of research notes on Target T5. The Newton step is the method of Hensel's lemma, applied to the polynomial $A(Y) - \ell C(Y)$ in the variable $Y$ over the complete field $L_V$. Lemma 9.10.2 is the analogue in a completion of Lemma 3.57.4, and its proof is the contraction argument of that lemma. The class (O) of Definition 9.10.15 lies inside the union of the two classes of the research notes, one for $\tau = 1$ and one for $\tau = 2$, and it is smaller: a field with $\tau = 1$ can have a datum of Theorem 9.4.6, and for $\tau = 2$ the subfield $B$ of Theorem 9.4.6 need not be of the form $K_0(b)$.

- [KT] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495; arXiv 1506.00742. Used: as a warning in Remark 9.10.6.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a finite extension of a complete field of rank one is complete, and a finite dimensional subspace is closed.
- [MR84] M. Matignon and M. Reversat, Sous-corps fermés d'un corps valué, J. Algebra 90 (1984), 491-515. Used: through [Te, Remark 5.2.6], in Remark 9.10.6. We did not read the text.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: Remark 5.2.6, in Remark 9.10.6.
