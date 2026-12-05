---
title: "Nine-term elements in degree at most $p$ and the dominant index above degree $p$"
nodes: []
sources: [Kap42, KV, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Nine-term elements in degree at most $p$ and the dominant index above degree $p$

Section 9.35 studied defect steps over $N_2$ through two frames at once, $\mathcal{F}_1 = (B_2, N_2, t_1)$ and $\mathcal{F}_2 = (N_1, N_2, t_2)$. In Setting H, with an independent pair $(t_1, t_2)$, it showed that no element of the nine term family is a double unattained obstruction (Theorem 9.35.21). It left two gaps for classes with a representative of degree at most $p$ in each frame. The first gap is the general two frame reduction: Proposition 9.35.24 needs a polynomial solution $C$ of $P_1 - P_2 = \wp(C)$, and the paragraph after it calls the general case open. The second gap is the mixed case after Corollary 9.35.22. Section 9.35 also left the cases (R1b), (R2) and (R3) of Theorem 9.35.29 for representatives of higher degree.

This section closes the first gap. Each class with a representative of degree at most $p$ in both standard frames contains an element of the nine term family (Theorem 9.36.4). So no class is a double unattained obstruction in Setting H with independence (Corollary 9.36.7). The tools are a shift lemma in two variables (Lemma 9.36.2) and an exact formula for the distance of the $p$-th root of a polynomial in one t-element (Proposition 9.36.3). For the second gap we compare the two thresholds $\chi_1$ and $\chi_2$ (Lemma 9.36.5). Then only two configurations remain at degree at most $p$, called (M) and (D) (Proposition 9.36.6).

Above degree $p$, the proof of Theorem 9.32.19 uses Lemma 9.32.18 once. We find the right replacement, the condition $(A_L)$ of Definition 9.36.8. Under $(A_L)$ the obstruction theorem holds in every degree (Theorem 9.36.9). Without $(A_L)$ it can fail (Example 9.36.10), and in Setting H $(A_L)$ holds in a useful case (Proposition 9.36.11). For $\delta$ finite and not attained and $\chi < 0$, every representative falls in one of three regions (Theorem 9.36.13): a t-coordinate, an unattained obstruction, or a dominant index $p^s$ with $s \ge 2$. This settles the case (R1b) of Theorem 9.35.29 when $\delta$ is finite, not attained, and $\chi < 0$ (Corollary 9.36.14).

The section has six parts. Part A gives the tools: centers and $p$-th roots. Part B proves the main theorem for degree at most $p$ in both frames. Part C treats the mixed case. Part D works above degree $p$ in one frame. Part E proves the trichotomy. Part F compares the results with the Lean statement of the generator step.

The section does not prove T5-HR in any new cell. It proves the generator form (b) of Theorem 9.28.27 for the defect steps of degree at most $p$ in both standard frames in Setting H with independence, outside the configurations (M) and (D). It refers to earlier sections only by number.

### Setting

We keep the setting of Sections 9.26, 9.28, 9.32 and 9.35. The field $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $N_2 = h(k(x, t_1, t_2))$ and $B_2 = h(k(x, t_2))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$, the weights $w_i(P) = \nu(P^{[i]}(W)) + i\lambda$, the numbers $\mu_P$, the sets $M(P)$, the indices $J(P)$ and the frame suprema $D_B(g)$ are as in Definition 9.32.1. A constant polynomial has $\mu = \infty$.

Setting H is the setting of Section 3.60: $t_1, t_2$ lie in the Hahn field $H = k((x^\Gamma))$, and every field between $K_0$ and $H$ has the value group $\Gamma$ and the residue field $k$. For each $\gamma \in \Gamma$ there is a monomial $x^\gamma \in K_0$ with the value $\gamma$. As in Part D of Section 9.35, $h(\cdot)$ is the henselization inside $H$, $\hat K_0$ is the closure of $K_0$ in $H$, and for $y \in H$ we write $y = y_{ev} + y_{od}$, where $y_{ev}$ collects the terms of $y$ with exponents in $p\Gamma$. The number $\operatorname{acc}(y)$ is the least accumulation point of the support of $y$ (Definition 3.54.9). For a field $N$ with $K_0 \subseteq N \subseteq H$ and $w \in H$ with its support in $p\Gamma$, $D_N(w) = \sup_{c \in N}\nu(w - c^p)$.

Throughout Parts A to C, Setting H holds and the pair $(t_1, t_2)$ is independent over $h(K_0)$ (Definition 9.28.38). Then $t_2$ is a t-element over $N_1$, so (T) holds, and $\mathcal{F}_1$ and $\mathcal{F}_2$ are frames (Setting of Section 9.35). We put $\lambda_1 = \operatorname{dist}(t_1, B_2)$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$. The elements $t_1$ and $t_2$ are algebraically independent over $h(K_0)$, because $t_1$ is a t-element over $h(K_0)$ and $t_2$ is transcendental over $N_1$.

For a frame $(B, L, W)$ and $g = a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$ we use the numbers of Definition 9.35.1: $\vartheta = u^{1/p}$, $\delta = \operatorname{dist}(\vartheta, B)$, $\chi = p(\delta + \lambda)$, $\xi = \nu(\vartheta + a_1) + \lambda$ and $F_b = a_0 + (a_1 + b)X + (u - b^p)X^p$. We use the cases (0), (i), (ii), (iii) and (iv) of Theorem 9.35.4, the attained and unattained obstructions, the condition (Sm), the double unattained obstruction and the nine term family of Definition 9.35.1. In case (iv) the obstruction is attained or unattained as $\delta$ is attained in $B$ or not.

We use the following facts.

- (HD1) For a polynomial $C$, $(C^p)^{[i]} = 0$ if $p \nmid i$, and $(C^p)^{[pj]} = (C^{[j]})^p$.
- (HD2) For a polynomial $P$ and $a, b \ge 0$, $(P^{[a]})^{[b]} = \binom{a + b}{a}P^{[a + b]}$. It is enough to check this on $X^n$, where it is the identity $\binom{n}{a}\binom{n - a}{b} = \binom{a + b}{a}\binom{n}{a + b}$ (Exercise 5).
- (Lucas) Write $m = \sum_lm_lp^l$ and $i = \sum_li_lp^l$ in base $p$. Then $\binom{m}{i} \equiv \prod_l\binom{m_l}{i_l}$ modulo $p$. For example, $\binom{p^s}{i} = 0$ in $k$ for $0 < i < p^s$.
- (W3) Let $u \in \tilde\Omega$. If $\nu(u) > 0$, then $\nu(\wp(u)) = \nu(u)$. If $\nu(u) < 0$, then $\nu(\wp(u)) = p\nu(u)$.
- (Imm) In a frame, $\lambda > \nu(W)$ (Setting of Section 9.35).
- (Str) Let $(B, L, W)$ be a frame and $Q \in B[X]$ nonconstant. Then $\nu(Q(W)) < \mu_Q$ (Setting of Section 9.35).
- (Str') Let $W$ be a t-element over a field $B$ with $\lambda = \operatorname{dist}(W, B)$, let $g \in B[X]$ be nonzero, and let $j \ge 1$. Then $\nu(g^{[j]}(W)) + j\lambda > \nu(g(W))$. This is Proposition 9.26.18, part 1.
- (D-close) Let $B$ be a field and $e, e' \in \tilde\Omega$ with $\nu(e - e') > \operatorname{dist}(e, B)$. Then $\operatorname{dist}(e', B) = \operatorname{dist}(e, B)$.
- (Xi) Let $a_1, u \in B$ and $\vartheta = u^{1/p}$, and let $\delta$ and $\lambda$ be real numbers. Then $\nu(\vartheta + a_1) + \lambda \ge p(\delta + \lambda)$ if and only if $\nu(u + a_1^p) \ge p^2\delta + p(p - 1)\lambda$ (Setting of Section 9.35).
- (Acc) $\lambda_1 = \operatorname{dist}(t_1, h(K_0)) = \operatorname{acc}(t_1)$ and $\lambda_2 = \operatorname{dist}(t_2, h(K_0)) = \operatorname{acc}(t_2)$, and both are finite. This is Lemma 9.35.19, part 4. By the algebraic point test (Definition 9.26.2, part 3), $\nu(t_k - b) < \lambda_k$ for each $b \in h(K_0)$, so these suprema are not attained.

We also use the tools of Lemma 9.35.19: elements of $h(K_0)$ lie in $\hat K_0$ and have $\operatorname{acc} = \infty$ (part 1); $D_N(w) \ge D_{K_0}(w) \ge \operatorname{acc}(w)$ and $D_N(w_1 + w_2) \ge \min(D_N(w_1), D_N(w_2))$ (part 2); and, for $c \in \hat K_0$ and $t \in H$, $(ct^p)_{ev} = c_{ev}t^p$, $\operatorname{acc}(y_{ev}) \ge \operatorname{acc}(y)$ and $D_{K_0}(c_{ev}) = \infty$ (part 5). The last fact is new here.

- (Pow) Let $t \in H \setminus \hat K_0$, and let $j \ge 1$ with $p \nmid j$. Then $\operatorname{acc}(t^j) = \operatorname{acc}(t) + (j - 1)\nu(t)$.

*Proof of (Pow).* Since $t \notin \hat K_0$, $t \ne 0$. Let $m_0 = \alpha x^{\nu(t)}$ be the leading term of $t$, with $\alpha \in k^\times$, so $m_0 \in K_0$. Put $\sigma = t/m_0 - 1$. Then $\sigma \notin \hat K_0$, so $\sigma \ne 0$, $\nu(\sigma) > 0$, and $\operatorname{acc}(\sigma)$ is finite by Lemma 3.54.10, part 1. By parts 6 and 3 of that lemma, $\operatorname{acc}(\sigma) = \operatorname{acc}(t/m_0) = \operatorname{acc}(t) - \nu(t)$.

First let $l \ge 2$. We show $\operatorname{acc}(\sigma^l) \ge \operatorname{acc}(\sigma) + (l - 1)\nu(\sigma)$. The support of $\sigma^l$ lies in the set of the sums $s_1 + \dots + s_l$ with all $s_i \in \operatorname{supp}\sigma$, and each $s_i \ge \nu(\sigma)$. Let $c < \operatorname{acc}(\sigma) + (l - 1)\nu(\sigma)$. A sum with $s_1 + \dots + s_l \le c$ has $s_i \le c - (l - 1)\nu(\sigma) < \operatorname{acc}(\sigma)$ for each $i$. By the remark after Definition 3.54.9, only finitely many support points of $\sigma$ satisfy this. So $\operatorname{supp}(\sigma^l) \cap (-\infty, c]$ is finite. Each $\beta < \operatorname{acc}(\sigma) + (l - 1)\nu(\sigma)$ lies below such a $c$, so $\beta$ is not an accumulation point.

Now
$$t^j = m_0^j(1 + \sigma)^j = m_0^j\Big(1 + j\sigma + \sum_{l = 2}^j\binom{j}{l}\sigma^l\Big).$$
Since $p \nmid j$, $j$ is a nonzero element of $k$, and $\operatorname{acc}(j\sigma) = \operatorname{acc}(\sigma)$ by Lemma 3.54.10, part 3. The sum over $l \ge 2$ has an accumulation point at least $\min_l\operatorname{acc}(\sigma^l) > \operatorname{acc}(\sigma)$, by parts 3 and 5. So by part 5 with unequal accumulation points, and by part 6, $\operatorname{acc}((1 + \sigma)^j) = \operatorname{acc}(\sigma)$. By part 3, $\operatorname{acc}(t^j) = j\nu(t) + \operatorname{acc}(t) - \nu(t)$. $\square$

Exercise 7 shows that (Pow) fails when $p \mid j$.

### Part A. Centers and $p$-th roots

Section 9.35 approximated elements of $N_2$ by polynomials in $t_1$ and $t_2$ over $h(K_0)$. The difficulty was the error term. A polynomial can have a large value although all its monomials have small values, because the valuation of $N_2$ is not the Gauss valuation in $t_1$ and $t_2$. In this part we move the origin to a point $(b_1, b_2) \in h(K_0)^2$ close to $(t_1, t_2)$. At such a center, each Taylor term of a polynomial of positive value has a positive value. We also compute the distance of the $p$-th root of a polynomial in one t-element.

**Definition 9.36.1 (polynomials in two variables and centers).**

1. Put $\mathrm{Pol} = h(K_0)[t_1, t_2]$. Since $t_1$ and $t_2$ are algebraically independent over $h(K_0)$, evaluation at $(t_1, t_2)$ is an isomorphism $h(K_0)[X, Y] \to \mathrm{Pol}$, and each element of $\mathrm{Pol}$ has unique coefficients $c_{ij} \in h(K_0)$ in the monomials $t_1^it_2^j$. The *support* of the element is the set of the pairs $(i, j)$ with $c_{ij} \ne 0$.
2. Put $\mathcal{A}_1 = \{(i, j) \in \mathbb{N}^2 : i \in \{0, 1, p\}\}$, $\mathcal{A}_2 = \{(i, j) \in \mathbb{N}^2 : j \in \{0, 1, p\}\}$ and $\mathcal{A} = \mathcal{A}_1 \cup \mathcal{A}_2$. For a set $\mathcal{B} \subseteq \mathbb{N}^2$, $\mathrm{Pol}_{\mathcal{B}}$ is the set of the elements of $\mathrm{Pol}$ with support in $\mathcal{B}$. So $\mathrm{Pol}_{\mathcal{A}_1} \cap \mathrm{Pol}_{\mathcal{A}_2}$ is the nine term family of Definition 9.35.1, part 5.
3. Put $V_1 = B_2 + B_2t_1 + B_2t_1^p$ and $V_2 = N_1 + N_1t_2 + N_1t_2^p$. A class $[g]_{N_2}$ meets $V_1$ if and only if it has a representative of degree at most $p$ in $\mathcal{F}_1$, and it meets $V_2$ if and only if it has a representative of degree at most $p$ in $\mathcal{F}_2$.
4. A *center* is a pair $(b_1, b_2) \in h(K_0)^2$. We put $s_k = t_k - b_k$ and $\gamma_k = \nu(s_k)$ for $k = 1, 2$. For $f \in h(K_0)[X, Y]$ the Hasse derivatives $f^{[i, j]}$ are defined by
$$f(X + S, Y + T) = \sum_{i, j \ge 0}f^{[i, j]}(X, Y)S^iT^j.$$
The *Taylor form* of $f$ at the center is $f(t_1, t_2) = \sum_{i, j}f^{[i, j]}(b_1, b_2)s_1^is_2^j$. The *term value* of the index $(i, j)$ is $\nu(f^{[i, j]}(b_1, b_2)) + i\gamma_1 + j\gamma_2$. We say that $f$ is *termwise positive* at the center if each nonzero term of its Taylor form has a positive term value.
5. For $f \in h(K_0)[X, Y]$ and $(i, j) \in \mathbb{N}^2$ put $\omega_{ij}(f) = \nu(f^{[i, j]}(t_1, t_2)) + i\lambda_1 + j\lambda_2$, the *two variable weights* of $f$.

Status: a definition of this project from the p8 research notes, checked by the referee report on them.

By Lemma 9.35.19, part 6, $V_1 \cap V_2$ is the nine term family. We do not need this below. The Hasse derivatives in $X$ and in $Y$ commute, and $f^{[i, j]}$ is the derivative of order $i$ in $X$ of $f^{[0, j]}$. Indeed, $f(X + S, Y + T) = \sum_jf^{[0, j]}(X + S, Y)T^j$, and we expand each $f^{[0, j]}(X + S, Y)$ in $S$.

The sets $\mathrm{Pol}_{\mathcal{A}_1}$, $\mathrm{Pol}_{\mathcal{A}_2}$ and $\mathrm{Pol}_{\mathcal{A}}$ do not depend on the center. Fix a center. The elements $s_1, s_2$ are algebraically independent over $h(K_0)$, and $\mathrm{Pol} = h(K_0)[s_1, s_2]$, so we can also take supports in the variables $s_1, s_2$. The $h(K_0)[t_2]$-span of $1, t_1, t_1^p$ is the $h(K_0)[t_2]$-span of $1, s_1, s_1^p$, because $t_1 = s_1 + b_1$ and $t_1^p = s_1^p + b_1^p$. Also $h(K_0)[t_2] = h(K_0)[s_2]$. So $\mathrm{Pol}_{\mathcal{A}_1}$ is the same set in both pairs of variables. The same holds for $\mathrm{Pol}_{\mathcal{A}_2}$, and so for $\mathrm{Pol}_{\mathcal{A}} = \mathrm{Pol}_{\mathcal{A}_1} + \mathrm{Pol}_{\mathcal{A}_2}$ and for the nine term family. Exercise 2 shows that the exponents $\{0, 1, p\}$ matter here. Also, the coefficient of $s_1^is_2^j$ in $f(t_1, t_2)$ is $f^{[i, j]}(b_1, b_2)$, and its term has the value $\nu(f^{[i, j]}(b_1, b_2)) + i\gamma_1 + j\gamma_2$, the term value.

The next lemma has three parts. Part 2 is (Str) in two variables. Part 1 chooses centers that keep the values of finitely many polynomials. Part 3 combines them.

**Lemma 9.36.2 (centers in $h(K_0)^2$).**

1. (Shift.) Let $\mathcal{S}$ be a finite set of nonzero polynomials in $h(K_0)[X, Y]$, and let $\epsilon > 0$. There is $\epsilon_2 \in (0, \epsilon]$, and for each $b_2 \in h(K_0)$ with $\nu(t_2 - b_2) > \lambda_2 - \epsilon_2$ there is $\epsilon_1(b_2) \in (0, \epsilon]$, with the following property. For each $b_1 \in h(K_0)$ with $\nu(t_1 - b_1) > \lambda_1 - \epsilon_1(b_2)$,
   - $\nu(f(b_1, b_2)) = \nu(f(t_1, t_2))$ for every $f \in \mathcal{S}$, and
   - $\lambda_k - \epsilon < \nu(t_k - b_k) < \lambda_k$ for $k = 1, 2$.

   Such $b_2$ and $b_1$ exist.
2. (Str2.) Let $f \in h(K_0)[X, Y]$ be nonzero, and let $(i, j) \ne (0, 0)$ with $f^{[i, j]} \ne 0$. Then $\omega_{ij}(f) > \nu(f(t_1, t_2))$.
3. (Adapted centers.) Let $E \in h(K_0)[X, Y]$ be nonzero with $\nu(E(t_1, t_2)) > 0$. There is a center at which $E$ is termwise positive and $\nu(E^{[i, j]}(b_1, b_2)) = \nu(E^{[i, j]}(t_1, t_2))$ for each $(i, j)$ with $E^{[i, j]} \ne 0$.

The same holds with $t_1$ and $t_2$ exchanged.

Status: a result of this project from the p8 research notes, checked by the referee report on them. We use the repair of the report in part 1: $\epsilon_2$ and $\epsilon_1(b_2)$ lie in $(0, \epsilon]$.

This statement is not in Lean.

*Proof.* Write $t = (t_1, t_2)$. Since $t_1, t_2$ are algebraically independent over $h(K_0)$, $f \ne 0$ gives $f(t) \ne 0$. All the values below are finite.

(2) Step A. Let $j \ge 1$. The polynomial $f(t_1, Y) \in N_1[Y]$ is not $0$, and its Hasse derivative of order $j$ is $f^{[0, j]}(t_1, Y)$. By (Str') for the t-element $t_2$ over $N_1$,
$$\nu(f(t)) < \nu(f^{[0, j]}(t)) + j\lambda_2.$$
Step B. Let $i \ge 1$ and $f^{[0, j]} \ne 0$. Put $Q(X) = f^{[0, j]}(X, t_2) \in B_2[X]$. It is not $0$, since $t_2$ is transcendental over $h(K_0)$, and its Hasse derivative of order $i$ is $f^{[i, j]}(X, t_2)$. By Lemma 9.28.39, part 2, $t_1$ is a t-element over $B_2$ with the distance $\lambda_1$. So (Str') gives
$$\nu(f^{[0, j]}(t)) < \nu(f^{[i, j]}(t)) + i\lambda_1.$$
Now let $(i, j) \ne (0, 0)$ with $f^{[i, j]} \ne 0$. Then $f^{[0, j]} \ne 0$, because $f^{[i, j]}$ is a derivative of it. If $i = 0$, Step A is the claim. If $j = 0$, Step B with $j = 0$ is the claim. If $i, j \ge 1$, Steps A and B give $\nu(f(t)) < \nu(f^{[0, j]}(t)) + j\lambda_2 < \omega_{ij}(f)$.

(1) The choice of $b_2$. Let $f \in \mathcal{S}$ and $b_2 \in h(K_0)$. The Taylor formula in $Y$ gives
$$f(t_1, b_2) = f(t) + \sum_{j \ge 1}f^{[0, j]}(t)(b_2 - t_2)^j,$$
and the term $j$ has the value $\nu(f^{[0, j]}(t)) + j\nu(t_2 - b_2)$. By Step A, $\nu(f^{[0, j]}(t)) + j\lambda_2 > \nu(f(t))$ for each $j \ge 1$ with $f^{[0, j]} \ne 0$. There are finitely many pairs $(f, j)$. So there is $\epsilon_2 \in (0, \epsilon]$ with $\nu(f^{[0, j]}(t)) + j(\lambda_2 - \epsilon_2) > \nu(f(t))$ for all of them. If $\nu(t_2 - b_2) > \lambda_2 - \epsilon_2$, then each term with $j \ge 1$ has a value greater than $\nu(f(t))$, and $\nu(f(t_1, b_2)) = \nu(f(t))$. By (Acc), $\lambda_2 = \operatorname{dist}(t_2, h(K_0))$, and the supremum is not attained. So there are $b_2 \in h(K_0)$ with $\lambda_2 - \epsilon_2 < \nu(t_2 - b_2) < \lambda_2$.

The choice of $b_1$. Fix such a $b_2$. For $f \in \mathcal{S}$ put $g_f(X) = f(X, b_2) \in h(K_0)[X] \subseteq B_2[X]$. Then $g_f(t_1) = f(t_1, b_2)$ has the finite value $\nu(f(t))$, so $g_f \ne 0$. The Taylor formula in $X$ gives
$$g_f(b_1) = g_f(t_1) + \sum_{i \ge 1}g_f^{[i]}(t_1)(b_1 - t_1)^i.$$
By (Str') for $t_1$ over $B_2$, $\nu(g_f^{[i]}(t_1)) + i\lambda_1 > \nu(g_f(t_1))$ for each $i \ge 1$ with $g_f^{[i]} \ne 0$. As before, there is $\epsilon_1(b_2) \in (0, \epsilon]$ such that $\nu(t_1 - b_1) > \lambda_1 - \epsilon_1(b_2)$ gives $\nu(f(b_1, b_2)) = \nu(g_f(t_1)) = \nu(f(t))$ for every $f \in \mathcal{S}$. By (Acc), $\lambda_1 = \operatorname{dist}(t_1, h(K_0))$ is not attained, so such $b_1 \in h(K_0)$ exist, and $\nu(t_1 - b_1) < \lambda_1$.

(3) Let $\mathcal{S}$ be the set of the nonzero $E^{[i, j]}$, with $E = E^{[0, 0]}$, and put $\Omega_0 = \nu(E(t)) > 0$. By (2), $\omega_{ij}(E) > \Omega_0$ for each $(i, j) \ne (0, 0)$ in the finite set of indices with $E^{[i, j]} \ne 0$. So there is $\epsilon > 0$ with $\omega_{ij}(E) - (i + j)\epsilon > \Omega_0$ for all of them. Take a center as in (1) for $\mathcal{S}$ and $\epsilon$. Then $\nu(E^{[i, j]}(b_1, b_2)) = \nu(E^{[i, j]}(t))$. The term $(0, 0)$ has the value $\Omega_0 > 0$. For $(i, j) \ne (0, 0)$ the term value is
$$\nu(E^{[i, j]}(t)) + i\gamma_1 + j\gamma_2 > \omega_{ij}(E) - (i + j)\epsilon > \Omega_0 > 0,$$
since $\gamma_k > \lambda_k - \epsilon$.

The last sentence holds because the pair $(t_2, t_1)$ is independent over $h(K_0)$ (Lemma 9.28.39), and the proof uses only (Acc) and (Str') for both elements. $\square$

The next proposition computes the distance of a $p$-th root. Theorem 9.35.20 is its case $\Phi = h + aX + eX^p$. The new point is that the bound of Lemma 9.35.2 is reached for every polynomial over $h(K_0)$.

**Proposition 9.36.3 ($p$-th roots of polynomials over $h(K_0)$).**

0. Let $N$ be a field with $K_0 \subseteq N \subseteq H$, let $u \in H$, and let $\vartheta = u^{1/p} \in \tilde\Omega$. For each $c \in H$,
$$p\nu(\vartheta - c) = \min(\nu(u_{ev} - c^p), \nu(u_{od})).$$
So $p\operatorname{dist}(\vartheta, N) = \min(D_N(u_{ev}), \nu(u_{od}))$. If $D_N(u_{ev})$ is finite, the distance is attained in $N$ if and only if $\nu(u_{od}) < D_N(u_{ev})$. If $D_N(u_{ev}) = \infty$, for example if $u \in h(K_0)$, the distance is attained or infinite.
1. Let $\Phi \in h(K_0)[X]$ and $u = \Phi(t_1)$. Take the weights $w_i(\Phi)$ in the frame $\mathcal{F}_1$. Put $m(\Phi) = \min\{w_i(\Phi) : i \ge 1, p \nmid i\}$, with $m(\Phi) = \infty$ if $\Phi^{[i]} = 0$ for all these $i$. Then $D_{N_1}(u_{ev}) \ge m(\Phi)$ and $D_{K_0}(u_{ev}) \ge \mu_\Phi$.
2. In part 1,
$$p\operatorname{dist}(\vartheta, N_1) = p\operatorname{dist}(\vartheta, N_2) = \min(m(\Phi), \nu(u_{od})).$$
If $m(\Phi)$ is finite and $m(\Phi) \le \nu(u_{od})$, then $p\nu(\vartheta - c) < m(\Phi)$ for every $c \in N_2$, so the distance is not attained in $N_2$. If $\nu(u_{od}) < m(\Phi)$, it is attained in $N_1$.
3. In part 1, assume that $1 \in M(\Phi)$. Then
$$p\operatorname{dist}(\vartheta, K_0) = p\operatorname{dist}(\vartheta, h(K_0)) = p\operatorname{dist}(\vartheta, B_2) = p\operatorname{dist}(\vartheta, N_2) = \min(w_1(\Phi), \nu(u_{od})).$$
If $\operatorname{dist}(\vartheta, B_2)$ is not attained in $B_2$, then it is not attained in $N_2$: $\nu(\vartheta - c) < \operatorname{dist}(\vartheta, B_2)$ for every $c \in N_2$.
4. Let $\Phi = \varphi_0 + \varphi_1X + \varphi_pX^p$ with $\varphi_0, \varphi_1, \varphi_p \in h(K_0)$, and assume that $\nu(u_{od}) < m(\Phi)$. Then $\operatorname{dist}(\vartheta, N_1)$ is attained at an element of $K_0 + K_0t_1$.
5. The same statements hold with $t_1$, $N_1$ and $\mathcal{F}_1$ replaced by $t_2$, $B_2$ and $\mathcal{F}_2$, and with $B_2$ in part 3 replaced by $N_1$.

Status: a result of this project from the p8 research notes, checked by the referee report on them. We use the remark of the report on part 0: when $D_N(u_{ev}) = \infty$, the distance is attained or infinite.

This statement is not in Lean.

*Proof.* (0) We have $(\vartheta - c)^p = u - c^p = (u_{ev} - c^p) + u_{od}$. The first summand has its support in $p\Gamma$, so its value lies in $p\Gamma \cup \{\infty\}$. The second has its support outside $p\Gamma$, so its value is not in $p\Gamma$, or it is $0$. If both are nonzero, their values differ. So $p\nu(\vartheta - c) = \min(\nu(u_{ev} - c^p), \nu(u_{od}))$. We take the supremum over $c \in N$ and get the formula for the distance. Write $D = D_N(u_{ev})$.

- If $\nu(u_{od}) < D$, some $c \in N$ has $\nu(u_{ev} - c^p) > \nu(u_{od})$. Then $p\nu(\vartheta - c) = \nu(u_{od})$, the largest possible value, and the distance is attained or infinite.
- If $D \le \nu(u_{od})$ and $D$ is finite, then by Lemma 9.35.19, part 2, each $c \in N$ has $\nu(u_{ev} - c^p) < D$. So $p\nu(\vartheta - c) < D = p\operatorname{dist}(\vartheta, N)$, and the distance is not attained.

If $u \in h(K_0)$, then $D_{K_0}(u_{ev}) = \infty$ by Lemma 9.35.19, part 5, so $D = \infty$.

(1) Let $\mathcal{S}$ be the set of the nonzero $\Phi^{[i]}$, read as polynomials in $X$ alone. Let $\epsilon > 0$. By Lemma 9.36.2, part 1, there is $b_1 \in h(K_0)$ with $\lambda_1 - \epsilon < \gamma < \lambda_1$, where $s = t_1 - b_1$ and $\gamma = \nu(s)$, and with $\nu(\Phi^{[i]}(b_1)) = \nu(\Phi^{[i]}(t_1))$ for every $i$ with $\Phi^{[i]} \ne 0$. By the Taylor formula, $u = \sum_ic_is^i$ with $c_i = \Phi^{[i]}(b_1) \in h(K_0)$. The map $y \mapsto y_{ev}$ is additive, so by Lemma 9.35.19, part 2, $D_N(u_{ev}) \ge \min_iD_N((c_is^i)_{ev})$ for $N = K_0$ and $N = N_1$. We bound each term with $c_i \ne 0$.

- The term $i = 0$. Here $c_0 \in h(K_0)$, so $D_{K_0}((c_0)_{ev}) = \infty$ by Lemma 9.35.19, part 5.
- The terms $i \ge 1$. Write $i = p^ej$ with $p \nmid j$. Since $b_1 \in h(K_0) \subseteq \hat K_0$, $\operatorname{acc}(s) = \operatorname{acc}(t_1) = \lambda_1$ by Lemma 3.54.10, part 6, and (Acc). So $s \notin \hat K_0$. By (Pow), $\operatorname{acc}(s^j) = \lambda_1 + (j - 1)\gamma$. By Lemma 3.54.10, part 4, $\operatorname{acc}(s^i) = p^e(\lambda_1 + (j - 1)\gamma) = i\gamma + p^e(\lambda_1 - \gamma)$. By part 3 of that lemma and Lemma 9.35.19, parts 2 and 5,
$$D_{K_0}((c_is^i)_{ev}) \ge \operatorname{acc}(c_is^i) = \nu(c_i) + i\gamma + p^e(\lambda_1 - \gamma) \ge \nu(\Phi^{[i]}(t_1)) + i\gamma = w_i(\Phi) - i(\lambda_1 - \gamma).$$
- The terms with $p \mid i$, over $N_1$. Here $s^i = (s^{i/p})^p$, so $(c_is^i)_{ev} = (c_i)_{ev}s^i$ by Lemma 9.35.19, part 5. By the same part there are $d_n \in K_0$ with $\nu((c_i)_{ev} - d_n^p) \to \infty$. The elements $d_ns^{i/p}$ lie in $N_1$, and $\nu((c_i)_{ev}s^i - (d_ns^{i/p})^p) = \nu((c_i)_{ev} - d_n^p) + i\gamma \to \infty$. So $D_{N_1}((c_is^i)_{ev}) = \infty$.

So $D_{K_0}(u_{ev}) \ge \min_{i \ge 1}(w_i(\Phi) - i(\lambda_1 - \gamma))$, and $D_{N_1}(u_{ev})$ is at least the same minimum over the $i$ with $p \nmid i$. Here $\lambda_1 - \gamma < \epsilon$, and $i$ is at most the degree of $\Phi$. The left sides do not depend on $\epsilon$. We let $\epsilon \to 0$ and get $D_{K_0}(u_{ev}) \ge \mu_\Phi$ and $D_{N_1}(u_{ev}) \ge m(\Phi)$.

(2) The lower bound. By (0) and (1), $p\operatorname{dist}(\vartheta, N_1) = \min(D_{N_1}(u_{ev}), \nu(u_{od})) \ge \min(m(\Phi), \nu(u_{od}))$. The upper bound. Let $c \in N_2$. By (0), $p\nu(\vartheta - c) \le \nu(u_{od})$. If $m(\Phi)$ is finite, Lemma 9.35.2 in the frame $\mathcal{F}_1$, with $U = \Phi \in B_2[X]$, gives $p\nu(\vartheta - c) = \nu(u - c^p) < m(\Phi)$. So $p\operatorname{dist}(\vartheta, N_2) \le \min(m(\Phi), \nu(u_{od}))$. Since $N_1 \subseteq N_2$, the two distances are equal to $\min(m(\Phi), \nu(u_{od}))$. If $m(\Phi) \le \nu(u_{od})$ and $m(\Phi)$ is finite, the strict bound $p\nu(\vartheta - c) < m(\Phi)$ shows that the distance is not attained in $N_2$. If $\nu(u_{od}) < m(\Phi) \le D_{N_1}(u_{ev})$, it is attained in $N_1$ by (0).

(3) Since $1 \in M(\Phi)$, $\Phi$ is not constant and $m(\Phi) = \mu_\Phi = w_1(\Phi)$ is finite. By (0), (1) and (2),
$$\min(\mu_\Phi, \nu(u_{od})) \le p\operatorname{dist}(\vartheta, K_0) \le p\operatorname{dist}(\vartheta, h(K_0)) \le p\operatorname{dist}(\vartheta, B_2) \le p\operatorname{dist}(\vartheta, N_2) \le \min(m(\Phi), \nu(u_{od})),$$
and the two ends are equal. For the attainment there are two cases. If $\nu(u_{od}) < w_1(\Phi) \le D_{K_0}(u_{ev})$, the distance is attained in $K_0 \subseteq B_2$ by (0). Otherwise $w_1(\Phi) \le \nu(u_{od})$, and by (2) the distance is not attained in $N_2$. So if it is not attained in $B_2$, we are in the second case.

(4) We have $u_{ev} = (\varphi_0)_{ev} + (\varphi_1t_1)_{ev} + (\varphi_p)_{ev}t_1^p$ by Lemma 9.35.19, part 5. The number $\nu(u_{od})$ is finite, since it is less than $m(\Phi)$. Choose $r$ with $\nu(u_{od}) < r < m(\Phi)$. We approximate each summand by a $p$-th power with an error of value greater than $r$.

- By Lemma 9.35.19, part 5, there is $d_0 \in K_0$ with $\nu((\varphi_0)_{ev} - d_0^p) > r$, and there is $d_p \in K_0$ with $\nu((\varphi_p)_{ev} - d_p^p) > r - p\nu(t_1)$. Then $\nu((\varphi_p)_{ev}t_1^p - (d_pt_1)^p) > r$.
- If $\varphi_1 = 0$, put $e = 0$. Otherwise $m(\Phi) = w_1(\Phi) = \nu(\varphi_1) + \lambda_1$. By Lemma 9.35.19, parts 2 and 5, Lemma 3.54.10, part 3, and (Acc), $D_{K_0}((\varphi_1t_1)_{ev}) \ge \operatorname{acc}(\varphi_1t_1) = \nu(\varphi_1) + \lambda_1 > r$. So there is $e \in K_0$ with $\nu((\varphi_1t_1)_{ev} - e^p) > r$.

Put $c = d_0 + e + d_pt_1 \in K_0 + K_0t_1$. Then $\nu(u_{ev} - c^p) > r > \nu(u_{od})$. By (0), $p\nu(\vartheta - c) = \nu(u_{od})$, and this is the largest value of $p\nu(\vartheta - c')$ for $c' \in N_1$.

(5) The pair $(t_2, t_1)$ is independent over $h(K_0)$ by Lemma 9.28.39. The proofs use only (Acc), (Str'), Lemma 9.35.2 in the frames $\mathcal{F}_1$ and $\mathcal{F}_2$, and Lemma 9.36.2, which all hold with $t_1$ and $t_2$ exchanged. $\square$

Part 3 is the case that matters above degree $p$ (Proposition 9.36.11). It says that the $p$-th root is approximated from $N_2$ no better than from $B_2$ when the index $1$ dominates.

### Part B. Degree at most $p$ in both frames

We now close the first gap of Section 9.35. Let a class have a representative of degree at most $p$ in each standard frame. Proposition 9.35.24 found an element of the nine term family in the class when the difference of two polynomial representatives is $\wp(C)$ with a polynomial $C$. In general $C$ is only an element of $N_2$. We approximate $C$ by a polynomial and control the error with Lemma 9.36.2.

**Theorem 9.36.4 (degree at most $p$ in both frames gives a nine term element).** Let $g \in N_2$, and assume that $[g]_{N_2}$ meets $V_1$ and $V_2$. Then $[g]_{N_2}$ contains an element
$$G = \sum_{i, j \in \{0, 1, p\}}c_{ij}t_1^it_2^j, \qquad c_{ij} \in h(K_0),$$
of the nine term family. No hypothesis on the cases of Theorem 9.35.4, on (Sm), or on the solution $C$ of $P_1 - P_2 = \wp(C)$ is needed.

Status: a result of this project from the p8 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Step 1 (polynomial representatives). Let $g' = A'_0 + A'_1t_1 + U't_1^p \in [g]_{N_2}$ with $A'_0, A'_1, U' \in B_2$. The element $t_2$ is a t-coordinate of $B_2$ over $h(K_0)$ (Lemma 9.28.39, part 1), and $B_2$ is immediate over $h(K_0)$ in Setting H. By Lemma 9.26.10, part 1 (Lemma 4.5.8 over $(h(K_0), B_2, t_2)$), there are $a'_0, a'_1, a'_p \in h(K_0)[t_2]$ with
$$\nu(A'_0 - a'_0) > 0, \qquad \nu(A'_1 - a'_1) > -\nu(t_1), \qquad \nu(U' - a'_p) > -p\nu(t_1).$$
Put $P_1 = a'_0 + a'_1t_1 + a'_pt_1^p \in \mathrm{Pol}_{\mathcal{A}_1}$. Then $\nu(g' - P_1) > 0$. By Lemma 4.2.19, $g' - P_1 \in \wp(N_2)$, so $P_1 \in [g]_{N_2}$. In the same way, over $(h(K_0), N_1, t_1)$, we get $P_2 \in \mathrm{Pol}_{\mathcal{A}_2} \cap [g]_{N_2}$.

Step 2 (a polynomial solution up to a positive error). Put $R = P_1 - P_2$. Then $R \in \wp(N_2)$, say $R = \wp(C)$ with $C \in N_2$. By Lemma 9.26.10, part 1, over $\mathcal{F}_2$, there is $f = \sum_jf_jY^j \in N_1[Y]$ with $\nu(C - f(t_2)) > 0$. By the same lemma over $(h(K_0), N_1, t_1)$, each $f_j$ has a polynomial $\varphi_j \in h(K_0)[t_1]$ with $\nu(f_j - \varphi_j) > -j\nu(t_2)$. Put $C_{pol} = \sum_j\varphi_jt_2^j \in \mathrm{Pol}$. Then $\nu(C - C_{pol}) > 0$. Put
$$E = R - \wp(C_{pol}) = \wp(C - C_{pol}).$$
Then $E \in \mathrm{Pol}$, and by (W3) either $E = 0$ or $\nu(E) = \nu(C - C_{pol}) > 0$.

Step 3 (a center). If $E \ne 0$, choose a center $(b_1, b_2)$ at which $E$ is termwise positive (Lemma 9.36.2, part 3). If $E = 0$, take any center. From now on we write all elements of $\mathrm{Pol}$ in the variables $s_1 = t_1 - b_1$ and $s_2 = t_2 - b_2$, with coefficients in $h(K_0)$. By the remark after Definition 9.36.1, the sets $\mathrm{Pol}_{\mathcal{A}_1}$, $\mathrm{Pol}_{\mathcal{A}_2}$ and $\mathrm{Pol}_{\mathcal{A}}$ are the same in these variables. Write
$$C_{pol} = \sum_{i, j}c_{ij}s_1^is_2^j, \qquad E = \sum_{i, j}e_{ij}s_1^is_2^j.$$
The term of the index $(i, j)$ of an element has the value $\nu(\text{coefficient}) + i\gamma_1 + j\gamma_2$, and all the nonzero terms of $E$ have positive values. Note that $R \in \mathrm{Pol}_{\mathcal{A}}$, since $P_1 \in \mathrm{Pol}_{\mathcal{A}_1}$ and $P_2 \in \mathrm{Pol}_{\mathcal{A}_2}$.

Step 4 (the chain). We claim that each term $c_{ij}s_1^is_2^j$ of $C_{pol}$ with $i \ge 2$ and $j \ge 2$ has a positive value. Assume that $(i, j)$ with $i, j \ge 2$ has $c_{ij} \ne 0$ and the term value $v \le 0$. Since $pi, pj \ge 2p > p$, the pair $(pi, pj)$ is not in $\mathcal{A}$. So its coefficient in $R = \wp(C_{pol}) + E$ is $0$. In
$$\wp(C_{pol}) = \sum_{i', j'}c_{i'j'}^ps_1^{pi'}s_2^{pj'} - \sum_{i', j'}c_{i'j'}s_1^{i'}s_2^{j'}$$
the coefficient of $s_1^{pi}s_2^{pj}$ is $c_{ij}^p - c_{pi, pj}$, because $(pi', pj') = (pi, pj)$ forces $(i', j') = (i, j)$. So
$$c_{pi, pj} = c_{ij}^p + e_{pi, pj}.$$
The term $c_{ij}^ps_1^{pi}s_2^{pj}$ has the value $pv \le 0$, and the term $e_{pi, pj}s_1^{pi}s_2^{pj}$ is $0$ or has a positive value. So $c_{pi, pj} \ne 0$, and its term value is $pv \le 0$. Also $pi, pj \ge 2$. By induction, $c_{p^ni, p^nj} \ne 0$ for every $n \ge 0$. This is impossible, because $C_{pol}$ has a finite support. This proves the claim.

Step 5 (the split). Write $C_{pol} = C_1 + C_2 + C_{pos}$, where $C_1$ is the sum of the terms with $i \le 1$, $C_2$ is the sum of the terms with $i \ge 2$ and $j \le 1$, and $C_{pos}$ is the sum of the terms with $i, j \ge 2$.

- The $s_1$-exponents of $C_1$ lie in $\{0, 1\}$, and those of $C_1^p$ lie in $\{0, p\}$. So $\wp(C_1) \in \mathrm{Pol}_{\mathcal{A}_1}$.
- In the same way, $\wp(C_2) \in \mathrm{Pol}_{\mathcal{A}_2}$.
- All terms of $C_{pos}$ have positive values, by Step 4.

Put $E'' = \wp(C_{pos}) + E$. Then $E'' = R - \wp(C_1) - \wp(C_2) \in \mathrm{Pol}_{\mathcal{A}}$. Each nonzero term of $E''$ has a positive value. Indeed, the terms of $\wp(C_{pos})$ are $c^ps_1^{pi}s_2^{pj}$ and $-cs_1^is_2^j$ for the terms $cs_1^is_2^j$ of $C_{pos}$, with the values $pv$ and $v$, where $v > 0$; the terms of $E$ are positive; and the coefficient of a monomial in a sum is a sum of coefficients, so its term has a value at least the minimum of theirs. Let $E''_1$ be the sum of the terms of $E''$ with $i \in \{0, 1, p\}$, and put $E''_2 = E'' - E''_1$. The terms of $E''_2$ have $i \notin \{0, 1, p\}$, so $j \in \{0, 1, p\}$, because $E'' \in \mathrm{Pol}_{\mathcal{A}}$. So $E''_1 \in \mathrm{Pol}_{\mathcal{A}_1}$ and $E''_2 \in \mathrm{Pol}_{\mathcal{A}_2}$. Both are finite sums of terms of positive value, so $\nu(E''_1) > 0$ and $\nu(E''_2) > 0$, and both lie in $\wp(N_2)$ by Lemma 4.2.19.

Step 6 (the nine term element). Put $G = P_1 - \wp(C_1) - E''_1$. Then
$$P_2 + \wp(C_2) + E''_2 = (P_1 - R) + \wp(C_2) + (E'' - E''_1) = P_1 - \wp(C_1) - E''_1 = G.$$
The first expression for $G$ shows that $G \in \mathrm{Pol}_{\mathcal{A}_1}$, and the second shows that $G \in \mathrm{Pol}_{\mathcal{A}_2}$. So $G$ lies in the nine term family, and its coefficients $c_{ij}$ in $t_1$ and $t_2$ lie in $h(K_0)$. Finally $G - P_1 = -\wp(C_1) - E''_1 \in \wp(N_2)$, because $C_1 \in N_2$. So $G \in [P_1]_{N_2} = [g]_{N_2}$. $\square$

The proof uses only the inequality "the value of a sum is at least the minimum of the values". It never uses an equality of Gauss type. At a center close to $(t_1, t_2)$, (Str2) makes the Taylor terms of $E$ larger than $E$ itself, so the cancellation in $E$ that blocked Section 9.35 disappears. The chain of Step 4 needs only the indices $(pi, pj)$ outside $\mathcal{A}$, whose coefficients are $p$-th powers of small value. So the gap stated after Proposition 9.35.24 is closed.

### Part C. The mixed case

By Theorem 9.36.4, the mixed case of Section 9.35 is a question on a nine term element $G$. We use the two forms of $G$ from the proof of Theorem 9.35.21:

- in $\mathcal{F}_2$, $G = a_0 + a_1t_2 + ut_2^p$ with $a_0 = c_{00} + c_{10}t_1 + c_{p0}t_1^p$, $a_1 = c_{01} + c_{11}t_1 + c_{p1}t_1^p$ and $u = c_{0p} + at_1 + c_{pp}t_1^p$;
- in $\mathcal{F}_1$, $G = a'_0 + a'_1t_1 + u't_1^p$ with $a'_0 = c_{00} + c_{01}t_2 + c_{0p}t_2^p$, $a'_1 = c_{10} + c_{11}t_2 + c_{1p}t_2^p$ and $u' = c_{p0} + bt_2 + c_{pp}t_2^p$;

with $a = c_{1p}$ and $b = c_{p1}$. In $\mathcal{F}_2$ we write $\vartheta_2 = u^{1/p}$, $\delta_2 = \operatorname{dist}(\vartheta_2, N_1)$, $\chi_2 = p(\delta_2 + \lambda_2)$ and $\xi_2 = \nu(\vartheta_2 + a_1) + \lambda_2$. In $\mathcal{F}_1$ we write $\vartheta_1 = u'^{1/p}$, $\delta_1 = \operatorname{dist}(\vartheta_1, B_2)$, $\chi_1 = p(\delta_1 + \lambda_1)$ and $\xi_1 = \nu(\vartheta_1 + a'_1) + \lambda_1$.

The next lemma compares the thresholds of the two frames. It reproves Theorem 9.35.21 in two lines.

**Lemma 9.36.5 (comparison of the two thresholds).** Let $G$ be an element of the nine term family.

1. Assume that $\delta_2$ is finite and not attained in $N_1$, and that $\delta_1$ is finite with $\xi_1 \ge \chi_1$. Then $a \ne 0$ and $\chi_1 < \chi_2$. In the same way, if $\delta_1$ is finite and not attained in $B_2$, and $\delta_2$ is finite with $\xi_2 \ge \chi_2$, then $b \ne 0$ and $\chi_2 < \chi_1$.
2. The two frames do not both have a finite unattained $\delta$ with $\xi \ge \chi$. This is Theorem 9.35.21.
3. If $\delta_2$ is finite and not attained and $\mathcal{F}_1$ is in case (iii) of Theorem 9.35.4, then $\chi_2 > 0$, $\mathcal{F}_2$ is in case (i), and $[G]_{N_2}$ contains a t-coordinate of $N_2$ over $N_1$. The same holds with the two frames exchanged.
4. If $\mathcal{F}_2$ has an unattained obstruction and $\mathcal{F}_1$ has an attained obstruction, then $\chi_1 < \chi_2 < 0$.

Status: a result of this project from the p8 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.35.20, $a \ne 0$ and $p\delta_2 = \nu(a) + \lambda_1$. Put $W_1 = u' + a_1'^p$. Since the Frobenius map is additive,
$$W_1 = Q'(t_2), \qquad Q' = (c_{p0} + c_{10}^p) + bX + (c_{pp} + c_{11}^p)X^p + a^pX^{p^2} \in N_1[X].$$
The polynomial $Q'$ is not constant, because $Q'^{[p^2]} = a^p \ne 0$. By (Str) in $\mathcal{F}_2$,
$$\nu(W_1) < \mu_{Q'} \le w_{p^2}(Q') = p\nu(a) + p^2\lambda_2.$$
By (Xi) in $\mathcal{F}_1$, $\xi_1 \ge \chi_1$ gives $\nu(W_1) \ge p^2\delta_1 + p(p - 1)\lambda_1$. So
$$p^2\delta_1 + p(p - 1)\lambda_1 < p\nu(a) + p^2\lambda_2 = p(p\delta_2 - \lambda_1) + p^2\lambda_2.$$
We add $p\lambda_1$ to both sides and divide by $p^2$. We get $\delta_1 + \lambda_1 < \delta_2 + \lambda_2$, that is, $\chi_1 < \chi_2$. The second claim is the same proof with $Q = (c_{0p} + c_{01}^p) + aX + (c_{pp} + c_{11}^p)X^p + b^pX^{p^2} \in B_2[X]$, (Str) in $\mathcal{F}_1$ and (Xi) in $\mathcal{F}_2$.

(2) If both frames had a finite unattained $\delta$ with $\xi \ge \chi$, part 1 would give $\chi_1 < \chi_2$ and $\chi_2 < \chi_1$.

(3) In case (iii), $\chi_1 = \xi_1 = 0$ and $\delta_1$ is finite. Part 1 gives $0 = \chi_1 < \chi_2$. Since $\delta_2$ is not attained and $-a_1 \in N_1$, $\nu(\vartheta_2 + a_1) < \delta_2$, so $\xi_2 < \chi_2/p = \min(\chi_2, \chi_2/p)$. This is case (i) of Theorem 9.35.4 in $\mathcal{F}_2$, and it gives the t-coordinate.

(4) An obstruction has $\chi < 0$ and $\xi \ge \chi$. Part 1 gives $\chi_1 < \chi_2$, and $\chi_2 < 0$. $\square$

The attained frame of a nine term element can be normalized inside the nine term family. Then exactly two configurations remain.

**Proposition 9.36.6 (the attained frame of a nine term element, and what is left).** Let $G$ be an element of the nine term family.

1. In $\mathcal{F}_1$, $p\delta_1 = \min(m', \nu(u'_{od}))$, where $m' = \nu(b) + \lambda_2$, and $m' = \infty$ if $b = 0$. If $\delta_1$ is finite, it is attained in $B_2$ if and only if $\nu(u'_{od}) < m'$, and then it is attained at some $b_0 \in K_0 + K_0t_2$. In that case $G_0 = G - \wp(b_0t_1)$ is again an element of the nine term family in $[G]_{N_2}$, with the same $\delta_1$, $\chi_1$ and $\xi_1$. Its coefficient $u'_0 = u' - b_0^p$ in $\mathcal{F}_1$ has $\nu(u'_0) = p\delta_1$, and $\delta_1$ is attained at $0$. The same holds in $\mathcal{F}_2$, with $m = \nu(a) + \lambda_1$ and $K_0 + K_0t_1$.
2. Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G$ be an element of the nine term family in $[g]_{N_2}$ (Theorem 9.36.4). Then one of the following holds.
   - (a), (b) and (c) of Theorem 9.28.27 hold.
   - (M) Up to the exchange of $t_1$ and $t_2$: $\mathcal{F}_2$ has an unattained obstruction, $\mathcal{F}_1$ has an attained obstruction, $\chi_1 < \chi_2 < 0$, and (Sm) fails for $G$ in $\mathcal{F}_1$.
   - (D) Each frame is in case (iii) of Theorem 9.35.4 or has an attained obstruction, and (Sm) fails for $G$ in both frames.
3. So (a), (b) and (c) of Theorem 9.28.27 hold whenever $G$ is not in the configuration (M) or (D). This needs no (Sm) in a frame in case (iii) when the other frame has an unattained $\delta$.

Status: a result of this project from the p8 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) We have $u' = \Phi'(t_2)$ with $\Phi' = c_{p0} + bX + c_{pp}X^p \in h(K_0)[X]$. Its derivatives of positive order are $\Phi'^{[1]} = b$ and $\Phi'^{[p]} = c_{pp}$, because $\binom{p}{i} = 0$ in $k$ for $0 < i < p$. So $m(\Phi') = \nu(b) + \lambda_2 = m'$ in the weights of $\mathcal{F}_2$. Proposition 9.36.3, part 2 in the form of part 5, gives $p\operatorname{dist}(\vartheta_1, B_2) = \min(m', \nu(u'_{od}))$. If $m' \le \nu(u'_{od})$ and $m'$ is finite, the distance is not attained in $N_2$, so not in $B_2$. If $\nu(u'_{od}) < m'$, Proposition 9.36.3, part 4 in the form of part 5, gives $b_0 \in K_0 + K_0t_2$ that attains it. Write $b_0 = \beta_0 + \beta_1t_2$. Then
$$\wp(b_0t_1) = \beta_0^pt_1^p + \beta_1^pt_1^pt_2^p - \beta_0t_1 - \beta_1t_1t_2,$$
and this element lies in the nine term family. So $G_0$ lies in it too, and $G_0 \in [G]_{N_2}$. In $\mathcal{F}_1$ the change from $G$ to $G_0$ replaces $(a'_1, u', \vartheta_1)$ by $(a'_1 + b_0, u' - b_0^p, \vartheta_1 - b_0)$. It keeps $\delta_1$, since $\vartheta_1 - b_0 - B_2 = \vartheta_1 - B_2$, and it keeps $\xi_1$, since $(\vartheta_1 - b_0) + (a'_1 + b_0) = \vartheta_1 + a'_1$. Finally $\nu(u'_0) = p\nu(\vartheta_1 - b_0) = p\delta_1$. The frame $\mathcal{F}_2$ is the same with $\Phi = c_{0p} + aX + c_{pp}X^p$.

(2) Since $\wp(\theta) = g$ is a defect step, $[g]_{N_2}$ is a defect class by Lemma 9.28.2, so it is not ramified. Place $G$ in Theorem 9.35.4 in each frame. If one frame is in case (iii) with (Sm), or has an attained obstruction with (Sm), then $[g]_{N_2}$ is ramified by Lemma 9.35.5, part 3, or Lemma 9.35.6. This is excluded. If some frame is in case (0), (i) or (ii), then (a) of Theorem 9.28.27 holds, as in the proof of Corollary 9.35.22: a t-coordinate of $N_2$ over the base of the partner gives (a) by Lemma 9.32.2, parts 3 and 4, and a class that meets the base gives (Alt1') and then (a) by Theorem 9.28.27, item 2. Then (a), (b) and (c) are equivalent by Theorem 9.28.27. Otherwise each frame is in case (iii) or has an obstruction.

- Both obstructions unattained: excluded by Lemma 9.36.5, part 2.
- One obstruction unattained, and the other frame in case (iii): excluded by Lemma 9.36.5, part 3, since the first frame would be in case (i).
- One obstruction unattained and the other attained: (Sm) fails in the attained frame, and $\chi_1 < \chi_2 < 0$ by Lemma 9.36.5, part 4, after we name the frames so that $\mathcal{F}_2$ is unattained. This is (M).
- Each frame in case (iii) or with an attained obstruction: (Sm) fails in both. This is (D).

(3) This restates (2). $\square$

In the configuration (M), after the normalization of part 1, the element $G$ satisfies the following conditions.

- $a \ne 0$ and $p\delta_2 = \nu(a) + \lambda_1 \le \nu(u_{od})$.
- $\chi_2 = \nu(a) + \lambda_1 + p\lambda_2 < 0$ and $\xi_2 \ge \chi_2$.
- $\nu(u') = p\delta_1 = \nu(u'_{od}) < \nu(b) + \lambda_2$.
- $\chi_1 < \chi_2$ and $\xi_1 \ge \chi_1$.
- (Sm) fails in $\mathcal{F}_1$: each element of $[a'_0]_{N_2}$, with $a'_0 = c_{00} + c_{01}t_2 + c_{0p}t_2^p$, has a value at most $p(\delta_1 + \nu(t_1))$, and this number is less than $\chi_1$ by (Imm).

These conditions are consistent as conditions on values, so value arithmetic alone cannot exclude (M). We know no argument that excludes (M), and no example. The following is a heuristic, not a proof. One can place $a'_0$ itself in Theorem 9.35.4 in the frame $\mathcal{F}_2$. Its coefficient of $t_2^p$ is $c_{0p} \in h(K_0)$, so $D_{N_1}((c_{0p})_{ev}) = \infty$ by Lemma 9.35.19, part 5, and by Proposition 9.36.3, part 0, its $\delta$ is attained or infinite. This should bound the values in $[a'_0]_{N_2}$ from below, and turn the failure of (Sm) into a condition on $c_{00}$, $c_{01}$ and $c_{0p}$.

We collect the consequences for defect steps.

**Corollary 9.36.7 (no double unattained obstruction in Setting H).**

1. No class $[g]_{N_2}$ is a double unattained obstruction.
2. Let $\wp(\theta) = g$ be a defect step over $N_2$ such that $[g]_{N_2}$ meets $V_1$ and $V_2$, and let $G$ be an element of the nine term family in $[g]_{N_2}$. Assume (Sm) for $G$ in each standard frame in which $G$ is in case (iii) of Theorem 9.35.4 or has an attained obstruction. Then (a), (b) and (c) of Theorem 9.28.27 hold for $N_2(\theta)$.
3. Part 2 holds under the weaker hypothesis that $G$ is not in the configuration (M) or (D) of Proposition 9.36.6.

Status: a result of this project from the p8 research notes, checked by the referee report on them. The report notes that part 1 is proved only in Setting H with an independent pair.

This statement is not in Lean.

*Proof.* (1) A double unattained obstruction has representatives of degree at most $p$ in both standard frames, so its class meets $V_1$ and $V_2$. By Theorem 9.36.4 the class contains an element of the nine term family. By Proposition 9.35.23 it is not a double unattained obstruction. Proposition 9.35.23 rests on Theorem 9.35.21, which Lemma 9.36.5, part 2, reproves.

(2) Write $G = g - \wp(c)$ with $c \in N_2$, and put $\theta' = \theta - c$. Then $\wp(\theta') = G$, $N_2(\theta') = N_2(\theta)$, and $\wp(\theta') = G$ is a defect step over $N_2$. Corollary 9.35.22 applies to $G$ and gives (a), (b) and (c). They are properties of the class $[g]_{N_2} = [G]_{N_2}$.

(3) This is Proposition 9.36.6, part 3. $\square$

So, in Setting H with independence, the only defect steps of degree at most $p$ in both standard frames for which (Alt3) is open are those in the configurations (M) and (D).

### Part D. Above degree $p$

In this part $(B, L, W)$ is any frame, and $F \in B[X]$ is a polynomial representative of any degree. Theorem 9.32.19 decides the representatives $a_0 + a_1W + uW^p$ with $\delta$ finite and not attained. Its proof uses Lemma 9.32.18 once, to know that $\nu(\vartheta + c) < \delta$ for $c \in L$. Above degree $p$, the coefficient $U = F^{[p]}(W)$ lies in $L$ and not in $B$, and $\vartheta = U^{1/p}$ need not be algebraic over $B$. We isolate the property that the proof needs.

**Definition 9.36.8 (the numbers of a representative of any degree, and $(A_L)$).** Let $(B, L, W)$ be a frame and $F \in B[X]$ nonconstant. Put $y = F^{[1]}(W)$ and $U = F^{[p]}(W)$, both in $L$, $\vartheta = U^{1/p}$, $\delta = \operatorname{dist}(\vartheta, B)$, $\chi = p(\delta + \lambda)$, $\xi = \nu(\vartheta + y) + \lambda$, and
$$\rho = \min\{w_i(F) : i \ge 2, i \ne p\},$$
with $\rho = \infty$ if $F^{[i]} = 0$ for all these $i$. For $b \in B$ put $F_b = F - b^pX^p + bX$. We say that $\vartheta$ satisfies $(A_L)$ if
$$\nu(\vartheta - c) < \delta \quad \text{for every } c \in L.$$

Status: a definition of this project from the p8 research notes, checked by the referee report on them.

These are the numbers of Theorem 9.35.27. For $F = a_0 + a_1X + uX^p$ they are the numbers of Definition 9.35.1, with $\rho = \infty$. By the proof of Theorem 9.35.27, $F(W) - F_b(W) = \wp(bW)$, $F_b^{[1]} = F^{[1]} + b$, $F_b^{[p]} = F^{[p]} - b^p$, and $F_b^{[i]} = F^{[i]}$ for the other $i \ge 1$. So $F_b$ has the numbers $\vartheta - b$ and $y + b$ in the place of $\vartheta$ and $y$, and the same $\delta$, $\chi$, $\xi$ and $\rho$. Also $(A_L)$ holds for $\vartheta - b$ if and only if it holds for $\vartheta$, since $\vartheta - b - c = \vartheta - (b + c)$.

Two remarks. First, if $\delta$ is finite and $(A_L)$ holds, then $\nu(\vartheta + y) < \delta$, since $-y \in L$. So $\xi < \chi/p$. Second, by (HD1),
$$(\vartheta + y)^p = U + y^p = Q(W), \qquad Q = F^{[p]} + (F^{[1]})^p \in B[X].$$
If $Q$ is not constant, (Str) gives $p\nu(\vartheta + y) < \mu_Q$. This identity bounds $\xi$ from above in Example 9.36.12 and Corollary 9.36.14.

For degree at most $p$, $U = u \in B$, $\vartheta$ is algebraic over $B$, and $(A_L)$ holds by Lemma 9.32.18 when $\delta$ is finite and not attained. The next theorem shows that $(A_L)$ and the bound $\rho \ge \chi$ are all that Theorem 9.32.19, part 2, needs.

**Theorem 9.36.9 (the unattained obstruction in every degree).** Let $(B, L, W)$ be a frame, and let $F \in B[X]$ be nonconstant with the numbers of Definition 9.36.8. Assume that $\delta$ is finite and not attained in $B$, that $\chi < 0$, $\xi \ge \chi$ and $\rho \ge \chi$, and that $\vartheta$ satisfies $(A_L)$. Then:

1. $\operatorname{dist}(e, B) < \chi$ for every $e \in [F(W)]_L$;
2. $D_B(F(W)) = \chi$, and it is not attained;
3. $[F(W)]_L$ contains no t-coordinate of $L$ over $B$, and no $V$ with $L = B(V)^h$.

Status: a result of this project from the p8 research notes, checked by the referee report on them. We use the repair of the report on the last step: the comparison goes through Proposition 9.32.3, part 3.

This statement is not in Lean.

*Proof.* The normalization. We have $\chi - \lambda = \delta + (p - 1)(\delta + \lambda) < \delta$, because $\delta + \lambda = \chi/p < 0$. So there is $b \in B$ with $\nu(\vartheta - b) > \chi - \lambda$. We replace $F$ by $F_b$. This keeps the class, the numbers and $(A_L)$. Now $\nu(\vartheta) > \chi - \lambda$, and so
$$\nu(y) \ge \min(\nu(\vartheta + y), \nu(\vartheta)) \ge \min(\xi - \lambda, \chi - \lambda) = \chi - \lambda,$$
that is,
$$\text{(N)} \qquad w_1(F) = \nu(y) + \lambda \ge \chi.$$

The upper bound. Let $e = F(W) + \wp(c)$ with $c \in L$, and let $\Lambda > 0$. By Lemma 9.26.10, part 1, there is $C \in B[X]$ with $\nu(c - C(W)) > \Lambda$. Put $P = F + C^p - C \in B[X]$. Then $\nu(e - P(W)) > \Lambda$. Assume that $w_i(P) \ge \chi$ for every $i \ge 1$. We first show that $w_p(C) \ge \chi$.

- If $C$ is constant or $\mu_C \ge 0$, then $w_p(C) \ge 0 > \chi$.
- Let $\mu_C < 0$ and $h = J(C) \ge 2$. By (HD1), $P^{[ph]} = F^{[ph]} + (C^{[h]})^p - C^{[ph]}$. At the index $ph$, the middle term has the weight $pw_h(C) = p\mu_C$, and the last term has a weight at least $\mu_C > p\mu_C$. Since $ph \ge 2p$, $ph \ne p$, so $w_{ph}(F) \ge \rho \ge \chi$. If $p\mu_C < \chi$, these three facts give $w_{ph}(P) = p\mu_C < \chi$, against the assumption. So $p\mu_C \ge \chi$, and $w_p(C) \ge \mu_C \ge \chi/p > \chi$.
- Let $\mu_C < 0$ and $J(C) = 1$. By (HD1), $P^{[1]} = F^{[1]} - C^{[1]}$. So $w_1(P) \ge \chi$ and (N) give $w_1(C) \ge \chi$. Since $1 \in M(C)$, $\mu_C = w_1(C) \ge \chi$, and $w_p(C) \ge \chi$.

By (HD1), $P^{[p]} = F^{[p]} + (C^{[1]})^p - C^{[p]}$. So
$$(\vartheta + C^{[1]}(W))^p = U + C^{[1]}(W)^p = P^{[p]}(W) + C^{[p]}(W),$$
and both summands on the right have a weight at least $\chi$ at the index $p$. So $p\nu(\vartheta + C^{[1]}(W)) + p\lambda \ge \chi$, that is, $\nu(\vartheta + C^{[1]}(W)) \ge \delta$. This contradicts $(A_L)$ for $c = -C^{[1]}(W) \in L$. So $w_i(P) < \chi$ for some $i$. Then $P$ is not constant and $\mu_P < \chi$. By Proposition 9.26.6, $\operatorname{dist}(P(W), B) = \mu_P$. Since $\nu(e - P(W)) > \Lambda > 0 > \mu_P$, (D-close) gives $\operatorname{dist}(e, B) = \mu_P < \chi$. This proves part 1.

The lower bound. Take $b_n \in B$ such that $\nu(\vartheta - b_n)$ increases to $\delta$ and $\nu(\vartheta - b_n) > \chi - \lambda$. Then:

- $w_1(F_{b_n}) = \nu(y + b_n) + \lambda \ge \min(\xi, \nu(\vartheta - b_n) + \lambda) \ge \chi$;
- $F_{b_n}^{[p]}(W) = U - b_n^p = (\vartheta - b_n)^p$, so $w_p(F_{b_n}) = p(\nu(\vartheta - b_n) + \lambda)$, which is less than $\chi$ and tends to $\chi$;
- the other weights of $F_{b_n}$ are weights of $F$, and they are at least $\rho \ge \chi$.

So $\mu_{F_{b_n}} = w_p(F_{b_n})$, and $\operatorname{dist}(F_{b_n}(W), B) = w_p(F_{b_n})$ by Proposition 9.26.6. These elements lie in $[F(W)]_L$, and their distances tend to $\chi$. With part 1, $D_B(F(W)) = \chi$, and it is not attained. This proves part 2.

(3) Let $W'$ be a t-coordinate of $L$ over $B$ in the class. By part 1, $\operatorname{dist}(W', B) < \chi < 0$. Proposition 9.32.3, part 3, then gives $D_B(F(W)) = \operatorname{dist}(W', B) < \chi$, against part 2. An element $V$ with $L = B(V)^h$ is a t-coordinate by Lemma 9.32.2, part 2. $\square$

For $F = a_0 + a_1X + uX^p$ we have $\rho = \infty$, and Theorem 9.36.9 is Theorem 9.32.19, part 2. The next example shows that $(A_L)$ cannot be dropped.

**Example 9.36.10 ($(A_L)$ can fail, and then the conclusion fails).** Let $p \ge 3$, and let $(B, L, W)$ be a frame with $\lambda < 0$ and $\nu(W) \ge (2p - 1)\lambda$. Let $F = X^{2p}$. Then:

1. $y = 0$, $U = 2W^p$, and $\vartheta = 2W$, which lies in $L$;
2. $\delta = \lambda$ is finite and not attained, $\chi = 2p\lambda < 0$, $\xi = \nu(W) + \lambda \ge \chi$, and $\rho = w_{2p}(F) = \chi$;
3. $(A_L)$ fails;
4. $[F(W)]_L$ contains the t-coordinate $W^2$ of $L$ over $B$, with the distance $\xi$, and $D_B(F(W)) = \xi$ is attained.

Such frames exist. For $\gamma \in \Gamma$, $(B, L, x^\gamma W)$ is a frame with the distance $\lambda + \gamma$ and $\nu(x^\gamma W) = \nu(W) + \gamma$, and both conditions hold when $\gamma \le \min(-\lambda - 1, (\nu(W) - (2p - 1)\lambda)/(2p - 2))$.

Status: a result of this project from the p8 research notes, checked by the referee report on them. The report verified it independently.

This statement is not in Lean.

*Proof.* Write $2p$ in base $p$: its digits are $2$ and $0$, since $p \ge 3$. By (Lucas), $\binom{2p}{i} \ne 0$ in $k$ only for $i \in \{0, p, 2p\}$, and $\binom{2p}{p} = \binom{2}{1} = 2$. So $F^{[1]} = 0$, $F^{[p]} = 2X^p$ and $F^{[2p]} = 1$, and all the other derivatives of positive order are $0$.

(1) So $y = 0$ and $U = 2W^p$. Since $2 \in \mathbb{F}_p$, $2^p = 2$, and $(2W)^p = 2W^p$. So $\vartheta = 2W \in L$.

(2) Since $2$ is a unit of $B$, $\operatorname{dist}(2W, B) = \operatorname{dist}(W, B) = \lambda$, and this supremum is not attained, because $W \notin B$ passes the algebraic point test. So $\chi = 2p\lambda < 0$, and $\xi = \nu(2W) + \lambda = \nu(W) + \lambda \ge (2p - 1)\lambda + \lambda = \chi$. The only index $i \ge 2$ with $i \ne p$ and $F^{[i]} \ne 0$ is $2p$, so $\rho = w_{2p}(F) = 2p\lambda = \chi$.

(3) The element $c = 2W \in L$ has $\nu(\vartheta - c) = \infty \ge \delta$.

(4) We have $W^{2p} - W^2 = \wp(W^2)$, so $W^2 \in [F(W)]_L$. For $X^2$, $(X^2)^{[1]} = 2X$ and $(X^2)^{[2]} = 1$, so $w_1(X^2) = \nu(W) + \lambda$ and $w_2(X^2) = 2\lambda$. By (Imm), $\nu(W) < \lambda$, so $w_1(X^2) < w_2(X^2)$ and $M(X^2) = \{1\}$. By Lemma 9.26.10, part 2, $W^2$ is a t-coordinate of $L$ over $B$ with the distance $\xi$. Since $\xi < 2\lambda < 0$, Proposition 9.32.3, part 3, gives $D_B(F(W)) = \xi$, attained at $W^2$.

The rescaling. The element $x^\gamma$ lies in $K_0 \subseteq B$, so $B(x^\gamma W) = B(W)$, and $\nu(x^\gamma W - b) = \gamma + \nu(W - x^{-\gamma}b)$ for $b \in B$. So $x^\gamma W$ is a t-coordinate of $L$ over $B$ with the distance $\lambda + \gamma$. The conditions are $\lambda + \gamma < 0$ and $\nu(W) + \gamma \ge (2p - 1)(\lambda + \gamma)$. The second is $(2p - 2)\gamma \le \nu(W) - (2p - 1)\lambda$. Both hold for the stated $\gamma$, and such $\gamma \in \Gamma$ exist since $\Gamma$ is not bounded below. $\square$

So the hypothesis $(A_L)$ of Theorem 9.36.9 cannot be dropped, and Lemma 9.32.18 fails for $\vartheta = U^{1/p}$ with $U \in L$. The example is peelable: Lemma 9.35.28 with $d = 2p$, $c_d = 1$ and $b' = 1$ gives $F_{new} = X^2$, and $X^2$ is in the case (R1b) of Theorem 9.35.29, since $2 \in I(X^2)$ and $1 < 2 < p$. So the example does not refute a statement about fully peeled representatives. It shows that the numbers of Definition 9.36.8 are not invariants of the class when an index divisible by $p$, other than $p$, has a coefficient whose $p$-th root is close to $B$. For $p = 2$ the analogue $F = X^6$ has $\rho < \chi$ (Exercise 4), and we know no example.

In Setting H, $(A_L)$ holds when the index $1$ dominates the polynomial $F^{[p]}$.

**Proposition 9.36.11 ($(A_L)$ in Setting H).** Assume Setting H with $(t_1, t_2)$ independent over $h(K_0)$, and take the frame $\mathcal{F}_1 = (B_2, N_2, t_1)$. Let $F \in B_2[X]$ be such that $F^{[p]}$ has its coefficients in $h(K_0)$ and $1 \in M(F^{[p]})$. Let $\delta = \operatorname{dist}(\vartheta, B_2)$ be finite and not attained. Then $\vartheta$ satisfies $(A_{N_2})$: $\nu(\vartheta - c) < \delta$ for every $c \in N_2$. The same holds in $\mathcal{F}_2 = (N_1, N_2, t_2)$ for $F \in N_1[X]$ with $F^{[p]} \in h(K_0)[X]$ and $1 \in M(F^{[p]})$. So Theorem 9.36.9 applies to such $F$ as soon as $\chi < 0$, $\xi \ge \chi$ and $\rho \ge \chi$.

Status: a result of this project from the p8 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Put $\Phi = F^{[p]} \in h(K_0)[X]$. Then $U = \Phi(t_1)$, and $1 \in M(\Phi)$ makes $\Phi$ nonconstant. By Proposition 9.36.3, part 3, a distance that is not attained in $B_2$ is not attained in $N_2$, and it equals $\operatorname{dist}(\vartheta, N_2)$. So $\nu(\vartheta - c) < \delta$ for $c \in N_2$. The frame $\mathcal{F}_2$ is part 5 of Proposition 9.36.3. $\square$

The next example shows how these results decide a family of representatives of degree $p + 1$. It falls in the case (R2) of Theorem 9.35.29.

**Example 9.36.12 (a family of degree $p + 1$ with a t-coordinate).** In the frame $\mathcal{F}_1$, let $F = a_0 + a_1X + uX^p + cX^{p + 1}$ with $a_0, a_1 \in B_2$, $u, c \in h(K_0)$ and $c \ne 0$. Then:

1. $F^{[p]} = u + cX$, so $M(F^{[p]}) = \{1\}$; $F^{[1]} = a_1 + cX^p$, so $y = a_1 + ct_1^p$; and $\rho = w_{p + 1}(F) = \nu(c) + (p + 1)\lambda_1$;
2. $p\delta = \min(\nu(c) + \lambda_1, \nu((u + ct_1)_{od}))$, and $\delta$ is not attained if and only if $\nu(c) + \lambda_1 \le \nu((u + ct_1)_{od})$; then $\chi = \rho$;
3. $\xi < \rho$, and $\chi \le \rho$;
4. if $\delta$ is finite and not attained, then $\xi < \chi$ and $\xi < \chi/p$, and $[F(t_1)]_{N_2}$ contains a t-coordinate $F_b(t_1)$ of $N_2$ over $B_2$ with the distance $\xi$, for suitable $b \in B_2$. If $\wp(\theta) = F(t_1)$ is a defect step, then (Alt3) holds with the partner $t_2$.

The inequalities $\xi < \rho$ and $\chi \le \rho$ of part 3 hold in any frame $(B, L, W)$ for $F = a_0 + a_1X + uX^p + cX^{p + 1}$ with $a_0, a_1, u, c \in B$ and $c \ne 0$.

Status: a result of this project from the referee report on the p8 research notes. It replaces an example of the notes, whose configuration ($\delta$ not attained and $\xi \ge \chi$) never occurs. We use the repair of the report on the citation: the distance over $B_2$ comes from Proposition 9.36.3, part 3.

This statement is not in Lean.

*Proof.* (1) We have $(X^{p + 1})^{[i]} = \binom{p + 1}{i}X^{p + 1 - i}$. By (Lucas), $p + 1$ has the digits $1$ and $1$, so $\binom{p + 1}{i} = 0$ in $k$ for $2 \le i \le p - 1$, and $\binom{p + 1}{1} = \binom{p + 1}{p} = \binom{p + 1}{p + 1} = 1$ in $k$. So $F^{[1]} = a_1 + cX^p$, $F^{[p]} = u + cX$, $F^{[p + 1]} = c$, and $F^{[i]} = 0$ for the other $i \ge 2$. The only positive index of $F^{[p]}$ with a nonzero derivative is $1$, so $M(F^{[p]}) = \{1\}$, and $\rho = w_{p + 1}(F) = \nu(c) + (p + 1)\lambda_1$.

(2) This is Proposition 9.36.3, part 3, with $\Phi = u + cX$, $w_1(\Phi) = \nu(c) + \lambda_1$ and $U = u + ct_1$. Its proof shows that the distance is attained in $K_0$ if $\nu(U_{od}) < w_1(\Phi)$ and is not attained in $N_2$ otherwise. If it is not attained, $p\delta = \nu(c) + \lambda_1$, and $\chi = p\delta + p\lambda_1 = \rho$.

(3) We work in any frame. By (HD1) and part 1, $Q = F^{[p]} + (F^{[1]})^p = (u + a_1^p) + cX + c^pX^{p^2}$. By (Lucas), $\binom{p^2}{i} = 0$ in $k$ for $0 < i < p^2$. So the derivatives of $Q$ of positive order are $Q^{[1]} = c$, $Q^{[p^2]} = c^p$ and $0$. The polynomial $Q$ is not constant, so (Str) gives
$$p\nu(\vartheta + y) = \nu(Q(W)) < \mu_Q \le w_{p^2}(Q) = p\nu(c) + p^2\lambda.$$
So $\xi = \nu(\vartheta + y) + \lambda < \nu(c) + (p + 1)\lambda = \rho$. For $\chi \le \rho$, let $b \in B$. The polynomial $F_b^{[p]} = (u - b^p) + cX$ is not constant, so (Str) gives $p\nu(\vartheta - b) = \nu(F_b^{[p]}(W)) < w_1(F_b^{[p]}) = \nu(c) + \lambda$. So $p(\nu(\vartheta - b) + \lambda) < \nu(c) + (p + 1)\lambda = \rho$. The supremum over $b \in B$ gives $\chi \le \rho$.

(4) By parts 2 and 3, $\xi < \rho = \chi$. By Proposition 9.36.11, $(A_{N_2})$ holds, so $\xi < \chi/p$ by the first remark after Definition 9.36.8. So $\xi < \min(\chi, \chi/p, \rho)$, and Theorem 9.35.27 gives $b \in B_2$ such that $F_b(t_1)$ is a t-coordinate of $N_2$ over $B_2$ in $[F(t_1)]_{N_2}$ with the distance $\xi$. Lemma 9.32.2, part 4, gives (Alt3) with the partner $t_2$. $\square$

The representative $F$ cannot be truncated by Lemma 9.35.25 when $\rho < 0$, because then $w_{p + 1}(F) \le 0$, and it cannot be peeled by Lemma 9.35.28, because $p \nmid p + 1$. Still its class has a t-coordinate whenever $\delta$ is finite and not attained.

### Part E. The trichotomy

For $\delta$ finite and not attained and $\chi < 0$ we now have three tools: Theorem 9.35.27 for a t-coordinate, Theorem 9.36.9 for an obstruction, and Proposition 9.26.18 for the dominant index. The next theorem shows that they cover every case.

**Theorem 9.36.13 (trichotomy for $\delta$ finite, not attained, and $\chi < 0$).** Let $(B, L, W)$ be a frame, and let $F \in B[X]$ be nonconstant with the numbers of Definition 9.36.8. Let $\delta$ be finite and not attained in $B$, and let $\chi < 0$. Then exactly one of the following holds.

- (a) $\xi < \chi$ and $\xi < \rho$. Then for each $b \in B$ with $\nu(\vartheta - b)$ close enough to $\delta$, $M(F_b) = \{1\}$, and $F_b(W)$ is a t-coordinate of $L$ over $B$ in $[F(W)]_L$ with the distance $\xi$.
- (b) $\xi \ge \chi$ and $\rho \ge \chi$. Under $(A_L)$, $[F(W)]_L$ is an unattained obstruction: $D_B(F(W)) = \chi$ is not attained, and the class contains no t-coordinate of $L$ over $B$.
- (c) $\rho < \chi$ and $\rho \le \xi$. Then for each $b \in B$ with $\nu(\vartheta - b)$ close enough to $\delta$, $\mu_{F_b} = \rho$, and $M(F_b)$ contains an index $p^s$ with $s \ge 2$.

Status: a result of this project from the p8 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The three regions are disjoint and cover all cases. If $\xi < \chi$, then either $\xi < \rho$, which is (a), or $\rho \le \xi < \chi$, which is (c). If $\xi \ge \chi$, then either $\rho \ge \chi$, which is (b), or $\rho < \chi \le \xi$, which is (c). The region (a) has $\xi < \chi$, the region (b) has $\xi \ge \chi$ and $\rho \ge \chi$, and the region (c) has $\rho < \chi$, so no two of them meet.

(a) Since $\chi < 0$, $\min(\chi, \chi/p) = \chi$. So $\xi < \min(\chi, \chi/p, \rho)$, and Theorem 9.35.27 applies. Its proof shows that every $b$ with $\nu(\vartheta - b) > \nu(\vartheta + y)$ and $p(\nu(\vartheta - b) + \lambda) > \xi$ works.

(b) This is Theorem 9.36.9.

(c) Let $b \in B$. Then $w_p(F_b) = p(\nu(\vartheta - b) + \lambda)$, and this tends to $\chi > \rho$ as $\nu(\vartheta - b)$ tends to $\delta$. Also
$$w_1(F_b) = \nu(y + b) + \lambda \ge \min(\xi, \nu(\vartheta - b) + \lambda),$$
and $\nu(\vartheta - b) + \lambda$ tends to $\chi/p > \chi > \rho$, while $\xi \ge \rho$. So for $b$ close enough, $w_1(F_b) \ge \rho$ and $w_p(F_b) > \rho$. The other weights of $F_b$ are weights of $F$. They are at least $\rho$, and $\rho$ is finite, since $\rho < \chi$, so some index $i \ge 2$ with $i \ne p$ has $w_i(F_b) = \rho$. So $\mu_{F_b} = \rho$, and $i \in M(F_b)$. By Proposition 9.26.18, part 2, every element of $M(F_b)$ is a power of $p$. Since $i \ge 2$ and $i \ne p$, $i = p^s$ with $s \ge 2$. $\square$

In region (c), $M(F_b)$ may also contain $1$, when $\xi = \rho$. This agrees with Proposition 9.26.18. So, for $\delta$ finite and not attained and $\chi < 0$, the reduction to the dominant indices $1$ and $p$ is complete up to two points: the condition $(A_L)$, which holds by Proposition 9.36.11 in Setting H for $F^{[p]}$ over $h(K_0)$ with $1 \in M(F^{[p]})$ and fails in general for representatives that are not peeled (Example 9.36.10); and the region (c), a dominant Frobenius index $p^s$ with $s \ge 2$, which is the second level form of the peeling (P2) of Theorem 9.26.25.

For representatives of degree at most $p$ with middle indices, the region (c) is empty, and $(A_L)$ is automatic.

**Corollary 9.36.14 (the case (R1b) with $\delta$ finite, not attained, and $\chi < 0$).** Let $(B, L, W)$ be a frame, and let $G \in B[X]$ have the degree $d \le p$, possibly with middle indices $1 < i < p$ with $G^{[i]} \ne 0$, as in the case (R1b) of Theorem 9.35.29. Let $\delta$ be finite and not attained in $B$, and let $\chi < 0$. Then exactly one of the following holds.

- $\xi < \chi$. Then $[G(W)]_L$ contains a t-coordinate of $L$ over $B$ with the distance $\xi$.
- $\xi \ge \chi$. Then $[G(W)]_L$ is an unattained obstruction: $D_B(G(W)) = \chi$ is not attained, and the class contains no t-coordinate of $L$ over $B$.

Moreover $\xi < \rho$. If $G$ has no middle index, then $\rho = \infty$, and the corollary is Theorem 9.32.19.

Status: a result of this project from the p8 research notes, checked by the referee report on them. The inequality $\xi < \rho$ is a remark of the report.

This statement is not in Lean.

*Proof.* If $d < p$, then $G^{[p]} = 0$, so $U = 0$, $\vartheta = 0 \in B$ and $\delta = \infty$. So $d = p$, and $G^{[p]}$ is the leading coefficient $u$ of $G$, a constant. Then $U = u \in B$, $\vartheta$ is algebraic over $B$, and Lemma 9.32.18 gives $(A_L)$, since $\delta$ is not attained. For each $b \in B$, $G_b$ has the degree $p$, so $G_b^{[p^s]} = 0$ for $s \ge 2$. So no $b$ has an index $p^s$ with $s \ge 2$ in $M(G_b)$, and the region (c) of Theorem 9.36.13 is empty. If $\xi < \chi$, we are in region (a). If $\xi \ge \chi$, we are in region (b), and $(A_L)$ holds. Theorem 9.36.13 gives the two cases.

For $\xi < \rho$, let $1 < i < p$ with $G^{[i]} \ne 0$. By (HD2), $(G^{[1]})^{[i - 1]} = \binom{i}{1}G^{[i]} = iG^{[i]}$, and $i \ne 0$ in $k$. Put $Q = G^{[p]} + (G^{[1]})^p = u + (G^{[1]})^p$. By (HD1), $Q^{[p(i - 1)]} = ((G^{[1]})^{[i - 1]})^p = (iG^{[i]})^p \ne 0$. So $Q$ is not constant, and
$$w_{p(i - 1)}(Q) = p\nu(G^{[i]}(W)) + p(i - 1)\lambda = p(w_i(G) - \lambda).$$
By the second remark after Definition 9.36.8, $p\nu(\vartheta + y) < \mu_Q \le p(w_i(G) - \lambda)$, so $\xi < w_i(G)$. The minimum over the middle indices $i$ gives $\xi < \rho$, since the only indices $i \ge 2$ with $i \ne p$ and $G^{[i]} \ne 0$ are the middle ones. Without a middle index, $\rho = \infty$, and the statement is Theorem 9.32.19. $\square$

So in the second case $\rho > \xi \ge \chi$. The corollary settles the case (R1b) of Theorem 9.35.29 when $\delta$ is finite and not attained and $\chi < 0$. It does not show that the second case occurs in the presence of a middle index. The case (R1b) stays open when $\chi \ge 0$, when $\delta$ is attained, and when $\delta$ is infinite, except for case (i) of Theorem 9.35.27.

### Part F. The Lean statement

The Lean library states the generator step at the second level as an open proposition. We compare it with what this section and Section 9.35 prove.

**Remark 9.36.15 (which form of the generator step is proved).** The Lean proposition `Singularity.T5FrobeniusReduction.GeneratorStepSecondLevel` quantifies over all data with an algebraically closed field $k$ of characteristic $p$, a valuation of rank one with `IsRationalSecondLevel`, the hypothesis `HasFiniteDistance` for $t_1$ over $k(x)$, the hypothesis that $t_2$ is not of algebraic approximation type over $k(x, t_1)$, and a step $\theta$ with $\theta^p - \theta \in N_2$, $\theta \notin N_2$ and $N_2(\theta)/N_2$ immediate. It asks for $\theta'$ with $\theta' - \theta \in N_2$ and $z \in N_2$ such that $N_2(\theta)$ is the henselization of $k(x, z, \theta')$. This is the form (b) of Theorem 9.28.27 for one Artin-Schreier step.

The results of Sections 9.35 and 9.36 prove its conclusion under the following restrictions.

- (i) Setting H holds.
- (ii) The pair $(t_1, t_2)$ is independent over $h(K_0)$. This implies the two Lean hypotheses on $t_1$ and $t_2$. Indeed $\operatorname{dist}(t_1, k(x)) \le \lambda_1 < \infty$, and $t_2$ is a t-element over $N_1$, so over $k(x, t_1)$ it is of transcendental type by Proposition 9.26.5. But it is stronger: the condition (H) is not a Lean hypothesis.
- (iii) The class $[\theta^p - \theta]_{N_2}$ meets $V_1$ and $V_2$.
- (iv) The element $G$ of the nine term family in the class (Theorem 9.36.4) is not in the configuration (M) or (D) of Proposition 9.36.6.

If case (0) with $\xi$ finite, or case (i), of Theorem 9.35.4 occurs in the frame with the coordinate $t_2$, then $z = t_1$, and $\theta'$ comes from the t-coordinate. In the frame with the coordinate $t_1$, $z = t_2$. In case (ii), and in case (0) when the class meets the base, $z$ and $\theta'$ come from Theorem 9.28.27, item 2.

The results above degree $p$ are statements about one frame. Theorem 9.36.9 and Example 9.36.10 add no steps. Corollary 9.36.14, first case, and Example 9.36.12 add the steps whose class has, in a standard frame, a representative in (R1b) with $\delta$ finite, not attained, $\chi < 0$ and $\xi < \chi$, or a representative $a_0 + a_1X + uX^p + cX^{p + 1}$ as in Example 9.36.12 with $\delta$ finite and not attained. There the class contains a t-coordinate of $N_2$ over the base of the partner, so the conclusion holds with $z$ the partner (Lemma 9.32.2, parts 3 and 4).

So the Lean proposition is neither proved nor refuted. Setting H and the condition (H) are not among its hypotheses, the classes with no representative of degree at most $p$ in some standard frame are not covered, and the configurations (M) and (D) are open.

Status: a description of this project from the p8 research notes, checked by the referee report on them. We use the wording repairs of the report: case (0) is split, and the results above degree $p$ add the steps of Corollary 9.36.14 and Example 9.36.12.

This statement is not in Lean. The Lean proposition it describes is open.

### What stays open

1. The configurations (M) and (D) of Proposition 9.36.6: the mixed case, with one unattained and one attained obstruction and (Sm) failing in the attained frame, and the failure of (Sm) in two frames that are in case (iii) or have attained obstructions. The heuristic after Proposition 9.36.6 suggests a start.
2. The condition $(A_L)$ in general: for $F^{[p]}$ with coefficients in $B_2$ or $N_1$ outside $h(K_0)$, or with $1 \notin M(F^{[p]})$. We expect that $(A_L)$ holds after each index divisible by $p$ whose coefficient has a well approximable $p$-th root has been peeled, but this is a heuristic. Example 9.36.10 is the model of what peeling removes.
3. The region (c) of Theorem 9.36.13: a dominant index $p^s$ with $s \ge 2$.
4. Above degree $p$ and in the case (R1b): the cases $\chi \ge 0$, $\delta$ attained and $\delta$ infinite, except case (i) of Theorem 9.35.27, and the analogues of the cases (ii), (iii) and the attained obstruction of Theorem 9.35.4.
5. The case (R3) of Theorem 9.35.29, and the case (R2) outside Example 9.36.12 and Theorem 9.36.13.
6. Classes with no representative of degree at most $p$ in some standard frame. Theorem 9.36.4 needs both frames, and the results above degree $p$ concern one frame.
7. Whether a defect class has representatives in every generating pair that all fall in the region (b) of Theorem 9.36.13, or all in the region (c).
8. Data outside Setting H, and pairs without the condition (H). The Lean proposition of Remark 9.36.15 quantifies over these.

### Exercises

1. Show that $\binom{p + 1}{i} \equiv 0$ modulo $p$ for $2 \le i \le p - 1$, and compute all Hasse derivatives of $cX^{p + 1}$. *Hint:* $\binom{p + 1}{i} = \binom{p}{i} + \binom{p}{i - 1}$, and $p$ divides $\binom{p}{l}$ for $0 < l < p$.
2. Let $p \ne 2$, let $b \in h(K_0)$ with $b \ne 0$, and let $s = t_1 - b$. Show that the $h(K_0)$-span of $1$ and $t_1^2$ is not the $h(K_0)$-span of $1$ and $s^2$. Explain why the remark after Definition 9.36.1 needs the exponents $\{0, 1, p\}$. *Hint:* $t_1^2 = s^2 + 2bs + b^2$, and $2b \ne 0$.
3. Let $\beta \in h(K_0)$ with $\beta \ne 0$, and $i, j \ge 0$. Show that $\wp(\beta t_1^it_2^j)$ lies in the nine term family if and only if $i \le 1$ and $j \le 1$. Deduce that $\wp(b_0t_1)$ lies in the nine term family for $b_0 \in h(K_0) + h(K_0)t_2$. *Hint:* the support of $\wp(\beta t_1^it_2^j)$ is $\{(pi, pj), (i, j)\}$, and $pi \in \{0, 1, p\}$ only for $i \le 1$.
4. Let $p = 2$ and $F = X^6$ in a frame with $\lambda < 0$. Show that $F^{[1]} = F^{[3]} = F^{[5]} = 0$, $F^{[2]} = X^4$, $F^{[4]} = X^2$ and $F^{[6]} = 1$. Show that $\delta = 2\lambda$, $\chi = 6\lambda$, and $\rho \le w_4(F) < \chi$. *Hint:* $6 = 110$ in base $2$; $\operatorname{dist}(W^2, B) = \mu_{X^2} = 2\lambda$ by Proposition 9.26.6, since $(X^2)^{[1]} = 0$; and $w_4(F) = 2\nu(W) + 4\lambda$ with $\nu(W) < \lambda$.
5. Prove (HD2), $(P^{[a]})^{[b]} = \binom{a + b}{a}P^{[a + b]}$, and deduce $(G^{[1]})^{[i - 1]} = iG^{[i]}$. *Hint:* for $P = X^n$ both sides count the ways to choose first $a$ and then $b$ of $n$ factors, that is, $\binom{n}{a}\binom{n - a}{b} = \binom{n}{a + b}\binom{a + b}{a}$.
6. Show directly that for real numbers $\chi < 0$, $\xi$ and $\rho$ (with $\rho = \infty$ allowed) exactly one of the regions (a), (b) and (c) of Theorem 9.36.13 holds. *Hint:* split by $\xi < \chi$ or $\xi \ge \chi$, then by $\rho$.
7. Let $t \in H \setminus \hat K_0$. Show that $\operatorname{acc}(t^p) > \operatorname{acc}(t) + (p - 1)\nu(t)$. So (Pow) fails for $j = p$. *Hint:* Lemma 3.54.10, parts 2 and 4: $\operatorname{acc}(t^p) = p\operatorname{acc}(t)$ and $\nu(t) < \operatorname{acc}(t)$.
8. In Lemma 9.36.5, part 1, check that $p^2\delta_1 + p(p - 1)\lambda_1 < p(p\delta_2 - \lambda_1) + p^2\lambda_2$ is equivalent to $\chi_1 < \chi_2$. Then check that Theorem 9.35.21 is the conjunction of the two halves of part 1. *Hint:* add $p\lambda_1$ to both sides and divide by $p^2$.

### What this section does not prove

1. It does not prove T5-HR in any new cell. It proves the form (b) of Theorem 9.28.27 for the defect steps of degree at most $p$ in both standard frames in Setting H with independence, outside the configurations (M) and (D), and for the steps of Corollary 9.36.14 and Example 9.36.12.
2. It does not decide the configurations (M) and (D). It does not show that they occur, or that they do not.
3. It does not prove $(A_L)$ in general, and it does not treat the region (c) of Theorem 9.36.13.
4. It does not treat $\chi \ge 0$, attained $\delta$ or infinite $\delta$ above degree $p$, except through Theorem 9.35.27, and it does not decide the case (R3) of Theorem 9.35.29.
5. It does not exclude a double unattained obstruction outside Setting H or without the condition (H).
6. It does not prove or refute the Lean proposition `GeneratorStepSecondLevel`.

### The next step

Two lines continue this section. The first is the configuration (M). After the normalization of Proposition 9.36.6, part 1, it is a list of conditions on the nine coefficients $c_{ij} \in h(K_0)$ together with the failure of (Sm) in $\mathcal{F}_1$. A proof that it is empty should start from the class of $a'_0 = c_{00} + c_{01}t_2 + c_{0p}t_2^p$ in the frame $\mathcal{F}_2$, as the heuristic after Proposition 9.36.6 suggests. The second line is the condition $(A_L)$ after peeling. Example 9.36.10 shows that it fails for representatives that can be peeled, and Proposition 9.36.11 proves it when $F^{[p]}$ is over $h(K_0)$ with a dominant index $1$. A proof for peeled representatives, together with a treatment of the region (c) of Theorem 9.36.13 by the peeling of Theorem 9.26.25, would reduce every representative with $\delta$ finite, not attained and $\chi < 0$ to the indices $1$ and $p$.

### Status

- Definitions 9.36.1 and 9.36.8, Lemma 9.36.2, Proposition 9.36.3, Theorem 9.36.4, Lemma 9.36.5, Proposition 9.36.6, Corollary 9.36.7, Theorem 9.36.9, Example 9.36.10, Proposition 9.36.11, Theorem 9.36.13, Corollary 9.36.14 and Remark 9.36.15 come from the p8 research notes. A referee report checked the notes, and the section uses every repair of the report. The Status line of each statement names the repairs it uses.
- The report rejected one item of the notes: an example after the statement that is now Proposition 9.36.11. It claimed an unattained obstruction of degree $p + 1$, but its configuration never occurs. The section replaces it by Example 9.36.12, which is the positive statement of the report. The fact (Pow) of the Setting is a fact of the p7 notes, checked by the report on them, and we give its proof here. The remark on the inequality $\xi < \rho$ in Corollary 9.36.14 comes from the report. The heuristic paragraphs of the notes appear only as heuristics, after Proposition 9.36.6 and in What stays open.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two themes. The first is that the valuation of $N_2$ is not a Gauss valuation in $t_1$ and $t_2$, but becomes one for each fixed polynomial after a shift of the origin to a good center in $h(K_0)^2$. This is the content of Lemma 9.36.2, and it turns the formal argument of Proposition 9.35.24 into a proof of Theorem 9.36.4. The second theme is the approximation of $p$-th roots. For representatives of degree at most $p$ the $p$-th root is algebraic over the base, and Lemma 9.32.18 controls it. Above degree $p$ the right condition is $(A_L)$, which can fail. In Setting H it is computed through the least accumulation points of Hahn series.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their limits, through Lemma 3.54.10 and the accumulation points of Hahn series in (Pow) and Proposition 9.36.3.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and the algebraic point test for t-elements, through Definition 9.26.2, Proposition 9.26.5 and Proposition 9.26.6.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and their embedding into the completion, Artin-Schreier defect extensions (Lemma 9.28.2), and the Artin-Schreier roots of elements of positive value (Lemma 4.2.19).
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter VIII, Theorem 4.12 (a regular extension and a free extension are linearly disjoint), through Lemma 9.35.19, part 6, which identifies $V_1 \cap V_2$ with the nine term family.
