---
title: Examples and checks
nodes: []
sources: [KK09, KK05, Kap42, Kuh10, Ful93, Har, CP08, CP09, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Examples and checks

This section tests the proof of Theorem 4.1.2 on explicit fields. Examples 4.7.1 and 4.7.2 follow each step of the proof on two fields of transcendence degree 3. Example 4.7.3 tests the choice of the component in Proposition 4.6.2. Remark 4.7.4 compares the proof with a recent preprint of Dutta and Ghosh on henselian rationality. Remark 4.7.5 lists the input of the proof for $n = 3$, where local uniformization is known. Example 4.7.6 follows the second route of Section 4.6 on Example 4.7.1 and computes a good ring. Example 4.7.7 is a defect step for each prime $p$ in which the proof of Theorem 4.4.4 is in Case 2. The section ends with a list of what is not checked.

### Two examples

In this subsection $p = 2$, $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt 2$. So $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$, $K = k(x_1, x_2)$, and $H = k((x^\Gamma))$ is the field of Hahn series of Section 3.54. Let $(p_r, q_r)_{r \ge 1} = (3, 2), (17, 12), (99, 70), \dots$ be the solutions of $p_r^2 - 2q_r^2 = 1$ with $p_r, q_r > 0$. They satisfy $p_{r+1} = 3p_r + 4q_r$ and $q_{r+1} = 2p_r + 3q_r$. The number $p_r$ is odd, $q_r$ is even, and $q_r\sqrt 2 - p_r = -1/(q_r\sqrt 2 + p_r)$ is negative and increases to $0$.

A short program with exact arithmetic in $\mathbb{Q} + \mathbb{Q}\sqrt 2$ recomputed each value below, and it checked each identity in characteristic 2 below as an identity of polynomials over $\mathbb{F}_4$. The claims $F^h \ne N$ and $[F^h : N] = 4$ are proved by hand.

**Example 4.7.1 (a step with $n_0 = 1$).** Let $\sigma = \sum_{r \ge 1}x_1^{-(p_r + 1)/2}x_2^{q_r/2} \in H$. The exponents $(q_r\sqrt 2 - p_r - 1)/2$ are $\sqrt 2 - 2$, $6\sqrt 2 - 9$, $35\sqrt 2 - 50$, and so on. They increase strictly to $-1/2$. So the support of $\sigma$ is well ordered, $\mathrm{acc}(\sigma) = -1/2$, and by Lemma 3.54.10, parts 1 and 2, $\sigma \notin \hat K$ and $\mathrm{dist}(\sigma, K) = -1/2$. By Lemma 3.54.6, part 4, $\sigma$ is transcendental over $K$. Also $\nu(\sigma) = \sqrt 2 - 2$.

Put $t = \sigma^2 + \sigma$. By Lemma 3.54.10, parts 4 and 5, $\mathrm{acc}(t) = \min(-1, -1/2) = -1$. So $t \notin \hat K$, and $\lambda = \mathrm{dist}(t, K) = -1$. Put $F = k(x, \sigma)$, with the valuation of $H$. Then $[F : k(x, t)] = 2$, and $F | k(x, t)$ is separable, because the derivative of $X^2 + X - t$ is $1$. The field $H$ has the value group $\Gamma$ and the residue field $k$, so $F | K$ is immediate. So the hypotheses of Theorem 4.1.2 hold, and $\operatorname{trdeg}_kF = 3$.

$F^h \ne N$. Assume that $\sigma \in N = K(t)^h$. Lemma 4.5.8, for the base $K^h$ and the coordinate $t$, gives $f \in K^h[X]$ with $\delta_0 = \sigma - f(t)$ and $\nu(\delta_0) > 0$. Then $\mathrm{dist}(f(t), K^h) = \mathrm{dist}(\sigma, K^h) = -1/2$, and Volume 9, Lemma 4.5.7, part 2, gives $-1/2 \le \beta_1(f) + \lambda$, so $\beta_1(f) \ge 1/2$. Let $h = X + f^2 + f$. From $\sigma^2 + \sigma = t$ we get $h(t) = \delta_0^2 + \delta_0$, which has the value $\nu(\delta_0) > 0$. In characteristic 2 the first Hasse derivative of $f^2$ is $0$, so $h^{[1]} = 1 + f^{[1]}$ and $\beta_1(h) = 0$. Volume 9, Lemma 4.5.7, part 2, gives $\mathrm{dist}(h(t), K^h) \le \beta_1(h) + \lambda = -1$. But $\nu(h(t) - 0) > 0$, a contradiction. So $[F^h : N] = 2$, and $F^h = N(\sigma)$ is a defect step with $\wp(\sigma) = t$.

Step 1. Take the generator $\theta'' = \sigma + \beta t$ with $\beta = x_1^{-1}x_2$, so $\nu(\beta) = \sqrt 2 - 1$. Then $\wp(\theta'') = g(t)$ with $g = (1 + \beta)X + \beta^2X^2$. Here $\beta_1(g) + \lambda = -1$ and $\beta_2(g) + 2\lambda = 2\sqrt 2 - 4 < -1$, so $J_t(g) = 2$. Theorem 4.4.4 asks for $c$ and $f_1$ with $J(f_1) = 1$. The element $c = \beta t$ gives $g(t) - \wp(c) = t$, so $f_1 = X$ and $\theta'' - c = \sigma$. So the new coordinate is $\sigma$, and $F^h = K^h(\sigma)^h$. The element $\theta''$ itself is not a coordinate of $F^h$. Indeed $\theta'' = P(\sigma)$ with $P = \beta X^2 + (1 + \beta)X$. Over the coordinate $\sigma$ with the distance $-1/2$, $\beta_1(P) - 1/2 = -1/2$ and $\beta_2(P) - 1 = \sqrt 2 - 2 < -1/2$, so $J_\sigma(P) = 2$. If $\theta''$ were a coordinate, Lemma 4.5.11 for $f = P$, with $\nu(\theta'' - P(\sigma)) = \infty$, would give $J_\sigma(P) = 1$. By Volume 9, Lemma 4.5.7, part 2, $\mathrm{dist}(\theta'', K^h) = \sqrt 2 - 2$, and $K^h(\theta'')^h$ is a proper subfield of $F^h$.

Step 2. $F^h | N$ is Galois with the group $\mathbb{Z}/2$, and the roots are $\sigma$ and $\sigma + 1$. So $n_0 = 1$, $y = x$, $K' = K^h$, and the chain of Proposition 4.5.14 is the single step above.

Step 3. The group $G$ is trivial, $a = 0$, and $V = \sigma$, with $\mathrm{dist}(V, K) = -1/2$.

Step 4. $\lambda_V = -1/2$ and $\nu(V) = \sqrt 2 - 2$. The bound of Proposition 4.6.4, part 3, is $C_0 = -1/2$, $C_1 = 1 - 1/2 - (\sqrt 2 - 2) = 5/2 - \sqrt 2$ and $C_2 = \sqrt 2 - 1/2 - (\sqrt 2 - 2) = 3/2$. Here $V \in F$ and $F = k(x, V)$. So paragraph (5) of the proof of Proposition 4.6.4 holds with $(x', t') = (x, V)$, and the density step is not needed. The field $E' = F = k(x, V)$ is in Setting RF, $E' | k(x)$ is immediate, and Theorem 3.47.2, part 3, gives M($F$) in case (b) at level 0, with a bounded plateau.

The computation by hand of the first route stops at Theorem 3.47.2. Example 4.7.6 computes a good ring for this field by the second route.

This statement is not in Lean.

**Example 4.7.2 (a step with $n_0 = 3$).** Let $\varphi = \sum_{r \ge 1}x_1^{-(p_r + 1)}x_2^{q_r} \in H$. The exponents $q_r\sqrt 2 - p_r - 1$ are $2\sqrt 2 - 4$, $12\sqrt 2 - 18$, and so on. They increase strictly to $-1$. So $\mathrm{acc}(\varphi) = -1 = \mathrm{dist}(\varphi, K)$, $\varphi$ is transcendental over $K$, and $\nu(\varphi) = 2\sqrt 2 - 4$. Put $Q = x_1X^4 + X$ and $t = Q(\varphi) = x_1\varphi^4 + \varphi$. By Lemma 3.54.10, $\mathrm{acc}(t) = \min(1 - 4, -1) = -3$, so $\lambda = -3$. Over the coordinate $\varphi$, $Q^{[1]} = 1$, $Q^{[2]} = Q^{[3]} = 0$ and $Q^{[4]} = x_1$, so $\beta_1(Q) - 1 = -1$ and $\beta_4(Q) - 4 = -3$, and $J_\varphi(Q) = 4$. Put $F = k(x, \varphi)$. Then $[F : k(x, t)] = 4$, $F | k(x, t)$ is separable, because the derivative of $Q - t$ is $1$, and $F | K$ is immediate. So the hypotheses of Theorem 4.1.2 hold.

$[F^h : N] = 4$. First, $\varphi \notin N$. The argument is the one of Example 4.7.1, with $h = x_1f^4 + f + X$. Lemma 4.5.8 gives $f$ with $\delta_0 = \varphi - f(t)$ and $\nu(\delta_0) > 0$. Then $\mathrm{dist}(f(t), K^h) = -1$, so $\beta_1(f) \ge 2$. The element $h(t) = x_1\delta_0^4 + \delta_0$ has the value $\nu(\delta_0) > 0$. But $h^{[1]} = 1 + f^{[1]}$ gives $\beta_1(h) = 0$ and $\mathrm{dist}(h(t), K^h) \le -3$, a contradiction. Second, the roots of $Q(X) - t$ are $\varphi + r$ with $x_1r^4 = r$, that is, $r \in \mathbb{F}_4z$ with $z^3 = x_1^{-1}$. Here $\nu(z) = -1/3 \notin \Gamma$. Let $d$ be the degree of the minimal polynomial of $\varphi$ over $N$. Its roots are $\varphi + r$ for $r$ in a set $R \subseteq \mathbb{F}_4z$ with $0 \in R$ and $|R| = d$. The sum of the roots, $d\varphi + \sum_{r \in R}r$, lies in $N$. If $d = 2$, the sum is $\zeta_1z$ with $\zeta_1 \in \mathbb{F}_4^\times$. If $d = 3$, the sum is $\varphi + (\zeta_1 + \zeta_2)z$ with $\zeta_1 \ne \zeta_2$ in $\mathbb{F}_4^\times$, so $\zeta_1 + \zeta_2 \ne 0$. In both cases $\varphi \in F^h$ and $N \subseteq F^h$ give $\zeta z \in F^h$ for some $\zeta \ne 0$. This is false, because $\nu(z) \notin \Gamma_F$. So $d = 4$.

Step 2. The Galois closure of $F^h | N$ is $M_1 = N(\varphi, z)$, of degree 12 over $N$. Indeed $[N(z) : N] = 3$, because $\nu(z)$ has the order 3 modulo $\Gamma$. The group $\mathrm{Gal}(M_1 | N(z))$ consists of the translations $\varphi \mapsto \varphi + r$ with $r \in \mathbb{F}_4z$, and it is a Klein four group. The quotient $\mathbb{Z}/3$ acts on it through $z \mapsto \omega z$, where $\omega \in \mathbb{F}_4$ has the order 3, with no fixed point. So $\mathrm{Gal}(M_1 | N) \cong A_4$. The tame part is $N(z)$, $n_0 = 3$, $y_i^3 = x_i$, and $z = y_1^{-1}$. The extension $F^h | N$ is not Galois, because the stabilizer of $\varphi$ has the order 3 and is not normal in $A_4$. Over $L_0 = N(y)$, with $[L_0 : N] = 9$, the field $F^h(y) = L_0(\varphi)$ has the degree 4, and it is Galois with the Klein four group. The chain has two steps.

First step. The element $\theta = y_1\varphi + y_1^2\varphi^2$ has $\wp(\theta) = y_1t$. So the right side is $f(t)$ with $f = y_1X$ and $J = 1$, and Theorem 4.4.4 holds with $c = 0$. The new coordinate is $W_1 = \theta$, and $t = y_1^{-1}(\theta^2 + \theta)$, so $L_1 = L_0(\theta) = K'(\theta)^h$. We compute $\delta = \mathrm{dist}(\theta, K')$. Volume 9, Lemma 4.5.7, part 2, for $f = X^2 + X$ and the coordinate $\theta$, gives $\mathrm{dist}(y_1t, K') = \min(\delta, 2\delta)$. Lemmas 4.5.5, part 2, and 4.5.1 give $\mathrm{dist}(y_1t, K') = \nu(y_1) + \mathrm{dist}(t, K) = 1/3 - 3 = -8/3$. So $\delta < 0$, the minimum is $2\delta$, and $\delta = -4/3$. A direct check agrees: $\mathrm{dist}(y_1\varphi, K') = 1/3 - 1 = -2/3$ and $\mathrm{dist}(y_1^2\varphi^2, K') = 2/3 - 2 = -4/3 < -2/3$, so $\mathrm{dist}(\theta, K') = -4/3$.

Second step. The element $\theta_2 = \omega y_1\varphi + \omega^2y_1^2\varphi^2$ has $\wp(\theta_2) = \omega y_1t = \omega(\theta^2 + \theta)$. So the right side is $f(\theta)$ with $f = \omega X^2 + \omega X$. Over the coordinate $\theta$, $\beta_1(f) + \delta = -4/3$ and $\beta_2(f) + 2\delta = -8/3$, so $J_\theta(f) = 2$. For Theorem 4.4.4, the element $c = \omega^2\theta$ gives $\omega(\theta^2 + \theta) - \wp(c) = (\omega + \omega^2)\theta = \theta$. So $f_1 = X$, and the new coordinate is $W_2 = \theta_2 - c = y_1\varphi$, with $\mathrm{dist}(W_2, K') = 1/3 - 1 = -2/3$. Also $L_2 = L_1(\theta_2) = F^h(y) = K'(y_1\varphi)^h$.

Step 3. Let $T = y_1\varphi$ and $\lambda' = -2/3$. For $\sigma \in G$ we have $\sigma(T) = \chi_{(1,0)}(\sigma)T$, where $(1, 0)$ is the class of $\nu(y_1)$ in $A$. So in Step 1 of the proof of Proposition 4.6.2 we can take $P_\sigma = \chi_{(1,0)}(\sigma)X$, with $\nu(\sigma T - P_\sigma(T)) = \infty$. The average $P_{(a)}$ is $X$ for $a = (1, 0)$ and $0$ for each other $a$. So $a = (1, 0)$, $T_a = T$ and $V = y_1^{-1}T = \varphi$. Proposition 4.6.2 gives $\mathrm{dist}(V, K) = \lambda' - \nu(y_1) = -2/3 - 1/3 = -1$, which agrees with $\mathrm{acc}(\varphi)$.

Step 4. $\lambda_V = -1$ and $\nu(V) = 2\sqrt 2 - 4$. The bound is $C_0 = -1$, $C_1 = 1 - 1 - (2\sqrt 2 - 4) = 4 - 2\sqrt 2$ and $C_2 = \sqrt 2 - 1 - (2\sqrt 2 - 4) = 3 - \sqrt 2$. Here $V \in F$ and $F = k(x, V)$, so $(x', t') = (x, V)$, and Theorem 3.47.2, part 3, gives M($F$) in case (b) at level 0, with a bounded plateau.

The computation by hand stops at Theorem 3.47.2, as in Example 4.7.1. The fields $L_1$ and $L_2$ were found through the identities above, and not through a full description of $\mathrm{Gal}(L_2 | L_1)$. This is not needed, because $y_1\varphi \in L_2$ gives $L_2 = L_0(\varphi)$.

This statement is not in Lean.

In both examples $V$ lies in $F$. We know no computed example with $V \in F^h \setminus F$, where the density step of paragraph (5) of the proof of Proposition 4.6.4 is needed. This is the case in which the last paragraph of Remark 4.6.5 is needed, because the perturbed element $t'$ can then have a finite or an infinite distance to $k(x')$.

None of Examples 4.7.1 to 4.7.3 tests Case 2 ($\mu' = 0$) of Theorem 4.4.4. In each of them the defect step is an Artin-Schreier step whose representative with the dominant index 1 is found directly, by one explicit element $c$, and Proposition 4.5.12 reads off the new coordinate from it. Example 4.7.7 tests Case 2.

### A test of the tame descent

**Example 4.7.3 (the component can differ from the linear one).** Keep the data of Example 4.7.2. So $G = \mu_3^2$, and $W = y_1\varphi$ is a coordinate of $M = F^h(y)$ over $K'$ with $\mathrm{dist}(W, K') = -2/3$ and $\nu(W) = 2\sqrt 2 - 11/3$. Proposition 4.6.2 starts from the coordinate $T$ that Proposition 4.5.14 gives. We replace $W$ by two other coordinates $T$ of $M$, and we check the output of Proposition 4.6.2.

Test 1. Let $T = W + y_2^2W^2 = y_1\varphi + y_1^2y_2^2\varphi^2$ and $P = X + y_2^2X^2$. Then $\beta_1(P) - 2/3 = -2/3$ and $\beta_2(P) - 4/3 = 2\sqrt 2/3 - 4/3 > -2/3$. Lemma 4.5.10 says that $T$ is a coordinate with $\lambda' = -2/3$. The components of $T$ are $T_{(1,0)} = y_1\varphi$ and $T_{(2,2)} = (y_1y_2\varphi)^2$. The second one is not a coordinate: it is a square, so $M$ is purely inseparable over $K'(T_{(2,2)})^h$ and not equal to it. Indeed, $y_2W \in M$ and $(y_2W)^2 = T_{(2,2)}$. The element $y_2W$ does not lie in $K'(T_{(2,2)})^h$, because it is purely inseparable of degree 2 over $K'(T_{(2,2)})$ and a henselization is a separable extension. So Proposition 4.6.2 must choose $a = (1, 0)$, and then $V = \varphi$ with $\mathrm{dist}(V, K) = -1$. This is consistent.

Test 2. Let $T = W + cW^3$ with $c = y_1^2y_2^2$, so $T = y_1\varphi + y_1^5y_2^2\varphi^3$. Here $W^3 = x_1\varphi^3$ is fixed by $G$, so $cW^3$ has the class $(2, 2)$. We have $\nu(c) = (2 + 2\sqrt 2)/3$ and $\nu(cW^2) = (14\sqrt 2 - 20)/3 < 0$, because $392 < 400$. Let $P = X + cX^3$. In characteristic 2, $P^{[1]} = 1 + cX^2$, $P^{[2]} = cX$ and $P^{[3]} = c$. So $\beta_1(P) - 2/3 = (14\sqrt 2 - 22)/3 \approx -0.734$, $\beta_2(P) - 4/3 \approx -0.562$ and $\beta_3(P) - 2 \approx -0.391$. Lemma 4.5.10 says that $T$ is a coordinate with $\lambda' = (14\sqrt 2 - 22)/3$. The components of $T$ are $T_{(1,0)} = W$ and $T_{(2,2)} = cW^3$. The component $T_{(1,0)}$ is a coordinate, but its distance is $-2/3 \ne \lambda'$. So Proposition 4.6.2 cannot choose $a = (1, 0)$, and it must choose $a = (2, 2)$. Then $V = y^{-(2,2)}T_{(2,2)} = x_1\varphi^3$.

We check this choice directly. Over the coordinate $\varphi$ of $F^h$ over $K^h$, with the distance $-1$, the polynomial $X^3$ has $\beta_1 - 1 = 4\sqrt 2 - 9$, $\beta_2 - 2 = 2\sqrt 2 - 6$ and $\beta_3 - 3 = -3$. So $J_\varphi(X^3) = 1$, Lemma 4.5.10 says that $\varphi^3$ is a coordinate, and $F^h = K^h(x_1\varphi^3)^h$ with $\mathrm{dist}(x_1\varphi^3, K) = 1 + 4\sqrt 2 - 9 = 4\sqrt 2 - 8$. Proposition 4.6.2 gives $\mathrm{dist}(V, K) = \lambda' - \nu(y^{(2,2)}) = (14\sqrt 2 - 22)/3 - (2 + 2\sqrt 2)/3 = 4\sqrt 2 - 8$. The two numbers agree.

So the component that Proposition 4.6.2 chooses can differ from the linear one, and $V$ depends on $T$ and not only on $F^h$. The proof handles this, because Step 2 of the proof chooses $a$ by the condition $\beta_1(P_{(a)}) = 0$.

This statement is not in Lean.

### A comparison with Dutta and Ghosh

**Remark 4.7.4 (the preprint of Dutta and Ghosh).** A. Dutta and R. Ghosh, "Relative approximation degrees and the henselian rationality problem over perfect fields", arXiv 2609.03451, study henselian rationality over perfect fields. We compared their example and their main theorems with Theorem 4.1.2 and Proposition 4.6.2, in the arXiv text.

(1) Their example. Section 7 of the preprint (Theorems 1.5 and 7.4) takes the base $K = (\mathbb{F}_p(t)^h)^{1/p^\infty}$ with $p$ odd. This base is perfect and henselian of rank one, with the value group $\mathbb{Z}[1/p]$. It is not algebraically maximal: the element $a = \sum_kt^{-1/p^k}$ has $a^p - a = 1/t$ and gives an immediate extension. Over this base they give an element $X$ of finite distance, a polynomial $f$ of degree $p + 1$ with the relative approximation degree $p$, and the bound $p$ for each $f - g^p + g$ with $g \in K[X]$. They show that the field is still henselian rational. The key step of their example is that the values of a pseudo Cauchy sequence $Q(z_n)$ increase strictly. This needs a pseudo Cauchy sequence of algebraic type, with the polynomial $Q = X^p - X - 1/t$.

(2) Why the example is outside the hypotheses here. Over $K^h = k(x)^h$, each pseudo Cauchy sequence with no limit is of transcendental type, by Volume 5, Corollary 4.5.6. Also $\Gamma \cong \mathbb{Z}^m$ gives $\bigcap_np^n\Gamma = 0$, so an equation $a^p - a = cx^{-e}$ over $K^h$ gives a ramified extension of degree $p$ and not an immediate one. So the example cannot occur over a henselian monomial base. The finite distance is not what excludes it.

(3) The dictionary. For a pseudo Cauchy sequence of transcendental type and a finite distance, their relative approximation degree of $f$ is the dominant index $J(f)$ of Section 4.5, and their value $\beta_K$ is $\beta_J$. Their Theorem 1.3 states the same. Their case (30) is $\lambda_g > 0$, and their case (31) is $\lambda_g \le 0$. A defect step has $\lambda_g \le 0$. Their Theorem 1.4 with $J(f_1) = 1$ gives $K^h(t)^h = K^h(f_1(t))^h$. This agrees with the use of $J(f_1) = 1$ in Proposition 4.5.12, and with [KV, Theorem 9.1] for the transcendental type.

(4) The other results of the preprint assume a perfect base. The base $K^h$ is not perfect, because $\nu(x_1)/p \notin \Gamma$. Some of their results also need the base to be equal to its ramification field, and this fails for $K^h$. Their two open descent problems go from the implicit constant field to $K$ in their Type I, and from the ramification field to a henselian perfect base. Neither of them is the tame descent of Proposition 4.6.2. That descent goes over a base that is not perfect and is algebraically maximal, through a finite Kummer extension that does not lie in $F^h$.

(5) A related example of F.-V. Kuhlmann. The paper F.-V. Kuhlmann, "Elementary properties of power series fields over finite fields", J. Symbolic Logic 66 (2001), gives a field that is not henselian rational over a defectless base that is not perfect. In that example the residue field is not perfect for one valuation, and the rank is two for the other. So it is outside the hypotheses of Theorem 4.1.2. The analogue of the sentence (25) of that paper holds over $K^h$, with the $p$-basis $x^e$. Theorem 4.1.2 would imply that $K^h$ is existentially closed in such a field $F$, by Lemma 26 of that paper. This gives a test of Theorem 4.1.2, which we have not carried out.

Not checked: the proofs in Sections 3 to 5 and 8 of the preprint; Theorem 7.4 beyond its formula (33) and the values $vQ(z_n)$, which were recomputed only for $p = 3$, $5$ and $7$; whether $t$ there can be of Type II; and Lemma 26 of the paper of 2001.

This statement is not in Lean.

### The test bed of dimension three

**Remark 4.7.5 (the case $n = 3$).** Let $n = 3$, so $m = 2$. Then Theorem 4.1.1 is a statement on the cell $(2, 1)$ with $\mathbb{Z}^2$ of the test bed of Section 2.7. Local uniformization there is a theorem of Cossart and Piltant [CP08, CP09] (Volume 3, Theorem 4.1.5). The test asks whether the proof of this chapter uses that theorem, directly or through its input. We list each input of the proof for $n = 3$.

1. Theorem 4.4.4, with its quoted input as in item 1 of the input list of Section 4.1: F.-V. Kuhlmann, "The defect", Theorems 2.3 and 5.1; [Kuh10, Theorem 1.1]; [Kap42, Theorem 3]; the theorem of Krull that a Hahn field is henselian (Theorem 4.2.7); and the standard facts on henselizations, Hensel's lemma, Krasner's lemma, the fundamental inequality and the theorem of Lucas. None of them uses the theorem of Cossart and Piltant.
2. Theorem 3.47.2, part 3, with Sections 3.45 and 3.46, and its cited input [Kuh10, Theorem 1.1], the chains of MacLane and Vaquié, Section 7 of the paper of Nart and Novacoski, [Ful93, Section 2.6] and [Har, Chapter I, Theorem 1.8A]. It does not use the theorem of Cossart and Piltant. The second proof of case (b) at level 0, Theorem 3.58.7 with Remark 3.58.10, uses [KK09, Lemma 3.9] and [Kap42], and not the theorem of Cossart and Piltant.
3. Section 3.50: Definition 3.50.1 and Proposition 3.50.7. It does not use the theorem of Cossart and Piltant.
4. Section 3.52: Lemmas 3.52.1, 3.52.4, 3.52.11 and 3.52.12, and Theorems 3.52.6 and 3.52.13. They do not use the theorem of Cossart and Piltant.
5. Section 3.54: Lemmas 3.54.1, 3.54.2, 3.54.6 and 3.54.10. They do not use the theorem of Cossart and Piltant.
6. Section 3.55: Propositions 3.55.3 and 3.55.7 and Corollary 3.55.8. They do not use the theorem of Cossart and Piltant.
7. Volume 5: Corollary 4.5.6 with [Kap42, Theorem 3], [Kuh10, Theorem 1.1] and Lemma 4.5.5; Lemma 4.5.7; Lemma 4.7.1; and Lemma 4.10.1 (Krasner's lemma). They do not use the theorem of Cossart and Piltant.
8. The standard facts (St2) to (St6) of Section 4.5, and Lemma 4.5.16, which proves (St1). They do not use the theorem of Cossart and Piltant.
9. The known case of an infinite distance, [KK09, Theorem 1.5], which is quoted for comparison. It does not use the theorem of Cossart and Piltant.
10. The second route of Section 4.6 (Remark 4.6.17): Lemmas 4.6.10 to 4.6.14, Theorem 4.6.15 and Proposition 4.6.16, with Lemma 4.5.18 or Lemma 4.5.9, Lemmas 3.45.6 and 3.45.8, Proposition 3.45.10, Lemma 3.50.6, Volume 5, Lemmas 2.1.2 and 2.1.4, and [Mat, Theorem 20.3]. They do not use the theorem of Cossart and Piltant, and they do not use Theorem 3.47.2.

So the proof does not use the theorem of Cossart and Piltant. For $n = 3$ the proof is an independent argument for one cell of the test bed, and its result is consistent with Volume 3, Theorem 4.1.5. The search covered the text of the sections and the volumes listed above. For the proof of Theorem 4.4.4 in Sections 4.2 to 4.4, it covered the text of these sections and the list of its quoted input, Theorems 4.2.5 to 4.2.11.

This statement is not in Lean.

### A chart for the second route

**Example 4.7.6 (a good ring for Example 4.7.1).** Keep the data of Example 4.7.1: $p = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$, $V = \sigma$, $t = \sigma^2 + \sigma$ and $F = k(x, \sigma)$. We follow the second route of Section 4.6 (Theorem 4.6.15) for the set $\Sigma = \{\sigma, t\}$. Here $V \in F$, so we can take $V_0 = V = \sigma$. Then $E = k(x, \sigma) = F$, $[F : E] = 1$, and Lemma 4.6.14 is trivial, with $H = T$ and $R = S$. The work is in Proposition 4.6.13, for the base $B = K^h$ and the coordinate $W = \sigma$ with $\delta = -1/2$.

The polynomials. We have $\sigma = P_\sigma(\sigma)$ with $P_\sigma = X$, and $t = P_t(\sigma)$ with $P_t = X^2 + X$. In characteristic 2, $P_t^{[1]} = 1$ and $P_t^{[2]} = 1$. So $\beta_1(P_\sigma) = \beta_1(P_t) = \beta_2(P_t) = 0$. Also $\nu(\sigma) = \sqrt 2 - 2 \approx -0.586$ and $\nu(t) = 2\sqrt 2 - 4 \approx -1.172$.

The point $c$ (Lemma 4.6.12). Let $c = x_1^{-2}x_2$, the first term of $\sigma$. Then $\gamma = \nu(\sigma - c) = 6\sqrt 2 - 9 \approx -0.515$, the value of the second term, and $\gamma < -1/2$. We check the conclusion of Lemma 4.6.12 directly. $\nu(c) = \sqrt 2 - 2 = \nu(\sigma)$. $\nu(c^2 + c) = 2\sqrt 2 - 4 = \nu(t)$. For $P_\sigma$: $\beta_1 + \gamma \approx -0.515 > \nu(\sigma)$. For $P_t$: $\beta_1 + \gamma \approx -0.515$ and $\beta_2 + 2\gamma = 12\sqrt 2 - 18 \approx -1.029$, and both are larger than $\nu(t)$.

The variable $w$. Let $b = x_1^{-9}x_2^6$, the second term of $\sigma$, so $\nu(b) = \gamma$. The residue of $(\sigma - c)/b$ is $c_0 = 1$. Put $w = (\sigma - c)/b - 1$. Its value is the value of the third term of $\sigma$ minus $\nu(b)$: $\nu(w) = (35\sqrt 2 - 50) - (6\sqrt 2 - 9) = 29\sqrt 2 - 41 \approx 0.0122 > 0$. Then $\sigma = c + b(1 + w)$.

The factors. $c_{P_\sigma,1} = b/c = x_1^{-7}x_2^5$, with the value $5\sqrt 2 - 7 \approx 0.0711$. $c_{P_t,1} = b/(c^2 + c)$, with the value $4\sqrt 2 - 5 \approx 0.657$. $c_{P_t,2} = b^2/(c^2 + c)$, with the value $10\sqrt 2 - 14 \approx 0.142$. Also $r_\sigma = c$ and $r_t = c^2 + c = c^2(1 + c^{-1})$, with $c^{-1} = x_1^2x_2^{-1}$ of the value $2 - \sqrt 2 \approx 0.586$.

The chart (Lemma 4.6.10). Put $u_1 = x_1^{-7}x_2^5$ and $u_2 = x_1^3x_2^{-2}$. The matrix of exponents has the determinant $(-7)(-2) - 5 \cdot 3 = -1$, so $u_1, u_2$ is a basis of the group of the Laurent monomials. The values are $\nu(u_1) = 5\sqrt 2 - 7 \approx 0.0711$ and $\nu(u_2) = 3 - 2\sqrt 2 \approx 0.172$, and both are positive. Then $x_1 = u_1^2u_2^5$, $x_2 = u_1^3u_2^7$, $c = u_1^{-1}u_2^{-3}$, $c^{-1} = u_1u_2^3$ and $b = u_2^{-3}$. The factors are $c_{P_\sigma,1} = u_1$, $c_{P_t,1} = u_1^2u_2^3(1 + u_1u_2^3)^{-1}$ and $c_{P_t,2} = u_1^2(1 + u_1u_2^3)^{-1}$. They lie in the maximal ideal of $k[u]_{(u)}$, as Proposition 4.6.13, Step 4, asks.

The ring. Let $S = k[u_1, u_2, w]_{(u_1, u_2, w)}$. In $S$,
$$\sigma = u_1^{-1}u_2^{-3}(1 + u_1 + u_1w), \qquad t = u_1^{-2}u_2^{-6}\big((1 + u_1 + u_1w)^2 + u_1u_2^3(1 + u_1 + u_1w)\big).$$
The factors $1 + u_1 + u_1w$ and $(1 + u_1 + u_1w)^2 + u_1u_2^3(1 + u_1 + u_1w)$ lie in $1 + \mathfrak{m}_S$, so they are units of $S$. So $\sigma$ and $t$ are monomials of the state $(S, \{u_1, u_2\})$, and $\sigma/t = u_1u_2^3 \cdot (\text{a unit of } S) \in S$. So $\Sigma$ is totally ordered by divisibility in $S$. The elements $u_1, u_2, w$ are algebraically independent over $k$, $k(u_1, u_2, w) = k(x, \sigma) = F$, and $u_1, u_2, w$ have positive values. So $S$ is a good ring of $F$ with the parameters $(u_1, u_2, w)$, as in Proposition 4.6.13, part 2.

So for Example 4.7.1 the second route gives an explicit good ring in which $\sigma$ and $t$ are monomials, without Theorem 3.47.2. The element $w$ is not a Laurent monomial in $u$: its leading term is $x_1^{-41}x_2^{29} = u_1^5u_2^{-2}$. This does not matter, because $w$ is a new parameter. We recomputed the values above in floating point and checked the exponent vectors by hand. The identities for $\sigma$ and $t$ follow from $\sigma = c + b(1 + w)$ and $t = \sigma^2 + \sigma$.

This statement is not in Lean.

### An example of Case 2

**Example 4.7.7 (a defect step in Case 2 of Theorem 4.4.4).** Let $p$ be any prime. Let $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt 2$, so that $K = k(x_1, x_2)$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$ and $H = k((x^\Gamma))$ are the data of Section 4.2. Let $(p_r, q_r)_{r \ge 1}$ be the solutions of $p_r^2 - 2q_r^2 = 1$ of the start of this section. Put
$$\psi = \sum_{r \ge 1}x_1^{-p_r}x_2^{q_r} \in H, \qquad t = \wp(\psi) = \psi^p - \psi, \qquad F = k(x_1, x_2, \psi).$$
Then:

1. $(K, t)$ is admissible with $\lambda = \mathrm{dist}(t, K) = 0$, and $\wp(\theta) = t$ with $\theta = \psi$ is a defect step over $N = K(t)^h$.
2. $F$ satisfies the hypotheses of Theorem 4.1.2 with $m = 2$, and so of Theorem 4.1.1 with $n = 3$.
3. The element $\theta' = \psi + t$ has $\wp(\theta') = t^p$. For the defect step $\wp(\theta') = t^p$, the proof of Theorem 4.4.4 can start with $f = S^p$. Then $E = 1$, $\mu' = 0$, and the proof is in Case 2. The polynomial $f^0$ has $M(f^0) = \{1\}$, so the proof ends without Sub-cases 2a and 2b.

*Proof.* (1) The exponents $q_r\sqrt 2 - p_r = -1/(q_r\sqrt 2 + p_r)$ are $2\sqrt 2 - 3$, $12\sqrt 2 - 17$, $70\sqrt 2 - 99$, and so on. They increase strictly to $0$. So the support of $\psi$ is well ordered, $\psi \in H$, $\nu(\psi) = 2\sqrt 2 - 3$ and $\mathrm{acc}(\psi) = 0$. By Lemma 4.2.15 (2), $\mathrm{dist}(\psi, K) = 0$, and the supremum is not attained. So $(K, \psi)$ is admissible, and $\psi$ is transcendental over $K^h$ (Corollary 4.2.24). Put $h = X^p - X$. By Lemma 4.2.13 (1), $h^{[1]} = -1$, $h^{[p]} = 1$, and $h^{[j]} = 0$ for $1 < j < p$ and for $j > p$. So $\beta_1(h) = \beta_p(h) = 0$ over $(K, \psi)$, and Lemma 4.2.26 gives $\mathrm{dist}(t, K) = \min(0, p \cdot 0) = 0$, with a supremum that is not attained. So $t \in H$ is a coordinate as in Section 4.2, with $\lambda = 0$, and $t$ is transcendental over $K^h$ (Corollary 4.2.24). Since $\nu(\psi) < 0$, Lemma 4.2.21 (2) gives $\nu(t) = p\nu(\psi)$. For the sequence of Section 4.2 we can take $a_r = \wp(b_r)$ with $b_r = \sum_{1 \le i \le r}x_1^{-p_i}x_2^{q_i}$ for $r \ge 0$. Then $t - a_r = \wp(\psi - b_r)$, and $\nu(\psi - b_r) = q_{r + 1}\sqrt 2 - p_{r + 1} < 0$. So Lemma 4.2.21 (2) gives $\gamma_r = p(q_{r + 1}\sqrt 2 - p_{r + 1})$, and this increases strictly to $0$.

We show that $\psi \notin N$. Assume that $\psi \in N$. Lemma 4.2.29 for $(K, t)$ gives $f \in K[X]$ with $\nu(\psi - f(t)) > 0$. Then $\mathrm{dist}(f(t) - \psi, K) > 0 = \mathrm{dist}(\psi, K)$, so Lemma 4.2.15 (4) gives $\mathrm{dist}(f(t), K) = 0$. So $f$ is not constant. Let $J = J(f)$, computed at $t$. Since $\lambda = 0$, Lemma 4.2.26 gives $\min_j\beta_j(f) = 0$, with $\beta_J(f) = 0$ and $\beta_j(f) > 0$ for each $j > J$. Put $h_1 = f^p - f - X \in K[X]$. Then $h_1(t) = \wp(f(t)) - \wp(\psi) = \wp(z)$ with $z = f(t) - \psi$. Since $\nu(z) > 0$, $\nu(z^p) > \nu(z)$, so $\nu(h_1(t)) = \nu(z) > 0$. The polynomial $h_1$ has the degree $p\deg f$, so it is not constant. Since $0 \in K$, $\mathrm{dist}(h_1(t), K) \ge \nu(h_1(t)) > 0$, and Lemma 4.2.26 gives $\beta_j(h_1) > 0$ for each $j \ge 1$. We compute $h_1^{[pJ]}$. For a monomial $cX^i$ of $f$, Lemma 4.2.13 (2) gives $(c^pX^{pi})^{[pJ]} = c^p\binom iJX^{p(i - J)} = \big((cX^i)^{[J]}\big)^p$. So $(f^p)^{[pJ]} = (f^{[J]})^p$. Since $pJ \ge 2$, $X^{[pJ]} = 0$. So $h_1^{[pJ]} = (f^{[J]})^p - f^{[pJ]}$. At $t$, the first term has the value $p\beta_J(f) = 0$, and the second term has the value $\beta_{pJ}(f) > 0$, because $pJ > J$. So $\beta_{pJ}(h_1) = 0$. This is a contradiction. So $\psi \notin N$.

By Lemma 4.2.21 (1), $X^p - X - t$ is irreducible over $N$, and $[N(\psi) : N] = p$. The field $N(\psi)$ lies in $H$, so it has the value group $\Gamma$ and the residue field $k$, and it is immediate over $N$. So $\wp(\psi) = t$ is a defect step over $N$ (Definition 4.2.4).

(2) The field $F$ lies in $H$, and it contains $x_1$ and $x_2$. So its value group is $\Gamma \cong \mathbb{Z}^2$, its residue field is $k$, and $F | K$ is immediate. The rank is one, because $\Gamma \subset \mathbb{R}$. The element $\psi$ is transcendental over $K$, so $\operatorname{trdeg}_kF = 3$. We have $t \in F$ and $F = k(x, t)(\psi)$. The polynomial $X^p - X - t$ is irreducible over $N$, so it is irreducible over $k(x, t) \subseteq N$, and $[F : k(x, t)] = p$. The extension is separable, because the derivative of $X^p - X - t$ is $-1$. The element $t$ is transcendental over $K^h$, $K^h(t) \subseteq H$ is immediate over $K^h$, and $\mathrm{dist}(t, K^h) = \mathrm{dist}(t, K) = 0$ by Lemma 4.2.15 (5). So the hypotheses of Theorem 4.1.2 hold. The hypotheses of Theorem 4.1.1 hold with $n = 3$.

(3) We have $\wp(\psi + t) = t + \wp(t) = t^p$. So $t^p = t - \wp(-t)$ is a representative of the step of part 1, and $N(\theta') = N(\psi)$. The proof of Theorem 4.4.4 for $\wp(\theta') = t^p$ starts with a polynomial $f \in K[S]$ with $\nu(t^p - f(t)) > 0$. The polynomial $f = S^p$ has $\nu(t^p - f(t)) = \infty$, so the proof can take it, with $c_1 = 0$. Then $D = p$ and $E = 1$. By Lemma 4.2.13 (1), $d_0 = a_r^p$, $d_p = 1$ and $d_j = 0$ for $0 < j < p$ (Definition 4.3.8). So $c_r = S - a_r$, $b_1 = d_1 + d_p^{1/p} = 1$, $b_{j'} = 0$ for $1 < j' < p$, and $f^{(r)} = a_r^p + (S - a_r)$. This agrees with Lemma 4.3.9 (1): $S^p - \wp(S - a_r) = a_r^p + S - a_r$. Next, $G_1 = (f^{[1]})^p + f^{[p]} = 1$ and $G_{j'} = 0$ for $1 < j' < p$. So $\tilde\beta_1 = 0$, each $r$ is good, $j_* = 1$ and $v_1 = \gamma_r$ (Definition 4.3.10). Corollary 4.3.11 (3) gives $\mu' = v_1 + \lambda - \gamma_r = 0$. A direct check agrees: $f^{(r)}(t) = t + \wp(a_r)$ with $\wp(a_r) \in K$, so $\mu' = \mathrm{dist}(t, K_E) = 0$ by Corollary 4.3.2 (1). So the proof is in Case 2. Also $T = \theta' - c_r(t) = \psi + a_r$, and Lemma 4.3.1 (2) gives $\mathrm{dist}(T, K_E) = \mathrm{dist}(\psi, K) = 0 = \mu'/p$, as Corollary 4.3.12 says.

The coefficients of $c_r$ lie in $K$, so $c_r$ has the degree $0$ in the grading of Lemma 4.3.5. So $c^0 = c_r$, $c^a = 0$ for $a \ne 0$, and $f^0 = f - \wp(c^0) = f^{(r)} = S + \wp(a_r)$. Its only nonzero Hasse derivative of positive order is $f^{0[1]} = 1$. So $\beta_1(f^0) = 0$, $\lambda_{f^0(t)} = 0$ and $M(f^0) = \{1\}$. In Case 2 the proof chooses a representative $f_1$ with $\lambda_{f_1(t)} = 0$ and the least $J(f_1)$. The polynomial $f^0$ has $J = 1$, so the least $J$ is $1$, and the proof does not enter Sub-cases 2a and 2b. With $f_1 = f^0$ and $c = c_r(t) = t - a_r$, we get $t^p - \wp(c) = f_1(t)$, $\theta' - c = \psi + a_r$, and $F^h = K(\psi + a_r)^h = K(\psi)^h$. $\square$

The case of the proof depends on the polynomial $f$ of its first step. For the representative $t$ of the same step, the polynomial $f = S$ has $E = 0$, and the proof stops before the cases. The same representative $t$ can also give Case 2. Let $s$ be an integer with $s > p^2(3 - 2\sqrt 2)$, and let $f = S + x_1^sS^p$. Then $\nu(t - f(t)) = s + p\nu(t) = s + p^2(2\sqrt 2 - 3) > 0$, so the proof can start with this $f$. Here $D = p$, $E = 1$, $d_1 = 1$, $d_p = x_1^s$, $b_1 = 1 + x_1^{s/p}$ and $G_1 = 1 + x_1^s$. Since $s > 0$, $\tilde\beta_1 = 0$, and $\mu' = 0$ again. In this case $f^0$ has $\beta_1(f^0) = 0$ and $\beta_p(f^0) \ge s > 0$, so again $M(f^0) = \{1\}$.

The representative $S^p$ of $t^p$ is also a test of the shift of Sub-case 2a, on a representative that is not of the least $J$. It has $\lambda_{f(t)} = \mathrm{dist}(t^p, K) = 0$ by Lemma 4.2.26, $M(S^p) = \{p\}$, $J = p$ and $\beta_p = 0 \in p\Gamma$. The term of least value of $(S^p)^{[p]}(t) = 1$ is $1$, so $b = 1$, and the shift gives $f_2 = S^p - \wp(S) = S$, with $J(f_2) = 1 < p$. This is what the proof of Sub-case 2a says. No example tests Sub-case 2b (Remark 4.4.13). Here $\lambda = 0 \in \Gamma$, so Sub-case 2b cannot occur for any representative of this step.

This statement is not in Lean.

### What is not checked

- Example 4.7.6 computes a good ring for Example 4.7.1 by the second route. No example computes a state or a good ring by the first route, and no example computes one for Example 4.7.2. In Examples 4.7.1 and 4.7.2 the computation of the first route stops at Theorem 3.47.2, part 3.
- No example tests Lemma 4.6.14 with $F \ne E$, or Lemma 4.5.18 with $V_0 \ne V$. In Example 4.7.6, $V \in F$, so $V_0 = V$ and $E = F$.
- No computed example has $V \in F^h \setminus F$. So the density step of paragraph (5) of the proof of Proposition 4.6.4 has no worked example.
- Example 4.7.7 tests Case 2 of Theorem 4.4.4, and the shift of Sub-case 2a on a representative that is not of the least $J$. No example tests Sub-case 2b. No defect step reaches Sub-cases 2a and 2b with a representative of the least $J$ (Remark 4.4.13).
- No example has $m \ge 3$ or a chain with more than two steps. Example 4.7.7 holds for each prime $p$, but it does not follow the steps of Sections 4.5 and 4.6.
- In both examples the plateau of Theorem 3.47.2 is bounded, so no example tests the case that [KK09] covers.
- The claims $F^h \ne N$ and $[F^h : N] = 4$ in the examples are proved by hand, and no computer check covers them. The computer check covers the identities in characteristic 2 and the values only.
- The proofs of the preprint of Dutta and Ghosh, as listed at the end of Remark 4.7.4.
- The proof of Theorem 3.47.2 and its cited input [Kuh10, Theorem 1.1], the chains of MacLane and Vaquié and the paper of Nart and Novacoski, and [Kap42, Theorem 3]. The project compared [Kuh10, Theorem 1.1] with the source text, and [Kap42, Theorem 3] only through secondary sources.
- The standard fact (St2) of Section 4.5. No proof of it was read in the project, and the section numbers in the textbooks were not compared. The fact (St1) is Lemma 4.5.16.

### What this section does not prove

- Local uniformization in characteristic $p$ in dimension 4 or more is open in general. This section does not prove it.
- The chapter treats one class of valuations: rank one, residue field $k$, and a value group $\mathbb{Z}^m$ of rational rank $m = \operatorname{trdeg}_kF - 1$.
- Local uniformization does not give resolution of singularities (Section 2.9). Nothing here is about resolution.
- The examples are tests. They do not prove any statement of the chapter, and they do not replace a reading of the proof.
- Remark 4.7.4 does not prove or disprove a result of the preprint of Dutta and Ghosh. It only shows that their example is outside the hypotheses here.

### Status

- Examples 4.7.1 to 4.7.3 are computations of this project. The numbers and the identities in characteristic 2 were recomputed with exact arithmetic.
- Example 4.7.6 is a computation of this project. Its values were recomputed in floating point, and its exponent vectors and identities were checked by hand.
- Example 4.7.7 is a result of this project, with the cited input of Section 4.2. Its author checked its proof line by line. No second reader has checked it yet. It is not in a journal.
- Remark 4.7.4 is a comparison by this project with the arXiv text of the preprint. Remark 4.7.5 is a search of the input of the proof.
- Reading status: each step of the proof was read line by line by two readers of the project who did not write it; they found no false step; they found missing lines, and these lines are in this text; the text as one whole then had a new line by line check by two readers of the project, each on one half of the chapter; they found no false step; they found hypotheses that did not agree with their use, missing lines and one statement with too little credit to Kuhlmann and Vlahu, and these repairs are in this text; an outside expert has not read the proof; it is not in a journal. Until an outside reading, the reader must treat Theorem 4.1.1 as a claim with a written proof and not as an accepted theorem.
- The last step of the case of a finite distance uses Theorem 3.47.2, part 3, for $E' = k(x', t')$ in case (b) at level 0, with a bounded plateau when $V \in F$, as in Examples 4.7.1 and 4.7.2. This case is not covered by [KK09, Theorem 1.5]. Theorem 3.58.7 gives a second proof of the property M in this case (Remark 3.58.10), and [KK09, Lemma 3.9] treats the step in another language. So the first route depends on Theorem 3.47.2, and through it on Sections 3.45 and 3.46. These sections had one line by line check inside the project, with no gap found, and no outside reading. The second route of Section 4.6 (Remark 4.6.17) does not use Theorem 3.47.2. Its author checked it line by line, and a second reader of the project checked most of it line by line (Remark 4.6.17). It has had fewer readings than the first route, and an outside expert has not read it.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The examples use the solutions of $p_r^2 - 2q_r^2 = 1$ to get Hahn series with an accumulation point in $\mathbb{Q}$. Examples 3.54.20 to 3.54.22 use the convergents of $\sqrt 2$ in the same way.

- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Volume 3, Theorem 4.1.5. Used only as the test bed of Remark 4.7.5. The proof does not use it.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. As [CP08].
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Theorem 1.5 is the known case of an infinite distance. Lemma 3.9 is used in Theorem 3.58.7.
- [Ful93] W. Fulton, Introduction to Toric Varieties, and [Har] R. Hartshorne, Algebraic Geometry. Used inside the proof of Theorem 3.47.2. [Ful93] is also used through Lemma 3.50.2 in Lemma 3.50.6.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Theorem 20.3 is used in Lemma 4.6.14, and so in item 10 of Remark 4.7.5.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Theorem 1.1 is the Abhyankar case. Not used in the proof.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used through Volume 5, Corollary 4.5.6, and in Theorem 4.2.6. Remark 4.2.42 and the second proofs of Lemmas 4.5.3 and 4.5.6 avoid it in these places.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used through Volume 5, Corollary 4.5.6, and through Theorem 3.47.2.
- A. Dutta and R. Ghosh, Relative approximation degrees and the henselian rationality problem over perfect fields, arXiv 2609.03451. Compared in Remark 4.7.4. Not used in the proof.
- F.-V. Kuhlmann, Elementary properties of power series fields over finite fields, J. Symbolic Logic 66 (2001). Compared in Remark 4.7.4. Not used in the proof.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Theorem 9.1 is compared in Remark 4.7.4. Not used in the proof.
