---
title: "Part G in every characteristic and the Frobenius levels of the class (O2)"
nodes: []
sources: [Ax70, EP, Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Part G in every characteristic and the Frobenius levels of the class (O2)

Part G of Section 9.33 proves, for $p = 2$, that a datum of Hahn type outside regime (A) gives a field in cell 3 with the property M (Corollary 9.33.53). Remark 9.33.55 explains why the same should hold for every prime $p$, but it gives no proof. Section 9.37 reaches M outside regime (A) for every $p$, but only for $\tau = 2$ (Corollary 9.37.9), because its passage from the sharp field to the flat field uses the common coordinate lemma, and that lemma needs $\tau = 2$. This section proves Part G for every prime $p$, for every generalized Hahn datum and for every value of $\tau$ (Theorem 9.39.6). Outside regime (A) the flat field lies in cell 3, with the explicit good pair $(t_2, t_1)$, and both the flat and the sharp field have M.

The proof follows Part G of Section 9.33 step by step. Only two steps used $p = 2$. In the perturbation step of Theorem 9.33.51 the identity $Y_1 + z_1 = t_2$ came from $2\Delta = 0$. We replace $z + \Delta$ by $z - \Delta$, and the identity then holds in every characteristic. In the transfer from $z$ to $t_1$ the factorization $\varphi(z) - \varphi(a) = (z - a)(z - a + 1)$ becomes a product over $\mathbb{F}_p$. A few further steps used $\lambda = 0$ or $z \in H$, and we replace them by the immediacy of $K_0(Y, z)$.

We state the scope plainly. For $p \ge 3$ the section gives Theorem 9.33.52 and Corollary 9.33.53, turns Remark 9.33.55 into a theorem, removes the hypothesis $\tau = 2$ from Corollary 9.37.9, and puts the flat field in cell 3 outside regime (A). It does not advance the class (O2) itself. A field of (O2) has $\tau = 2$, and for $\tau = 2$ Theorem 9.37.7, part 3, already gives M outside regime (A). So the new content of Parts A and B is the case $\tau \le 1$, the cell of the flat field, and the characteristic $p \ge 3$ in Section 9.33.

Parts C and D return to (O2). Part C reads side 1 of the property (G2) of Proposition 9.37.10 through the Frobenius levels $K_0(Y, z^{p^l})$. These are the fields $F'_q$ of Section 9.27 for the swapped data. If M holds at some level of a field of (O2), then the inseparable descent (MS1) of Question 9.27.26 fails at the level $p$ on a field of (O2) (Theorem 9.39.15). Part D treats bases of irrational breadth, where the exponents of $Y$ increase to a limit outside $\Gamma$. For one recurring class and an explicit arithmetic condition (C), regime (A) is not empty (Theorem 9.39.21), and Example 9.39.22 writes down a member.

The section does not prove that (O2) is empty, and it does not find a field of (O2). It does not prove FIN, (G2), or M on (O2).

### Setting

Let $p$ be a prime, and let $k$ be an algebraically closed field of characteristic $p$. We use the Setting of Section 9.37 without change: the data of Target T5 and of T5-R, $K_0 = k(x)$ with the value group $\Gamma$, $\operatorname{dist}(y, L) = \sup\nu(y - L)$, the cells 1 to 4, the classes (O) and (O2), the topological transcendence degree $\tau$ and the closures $\operatorname{cl}(S)$ of Lemma 9.8.2, the Hahn fields $H = k((u^\Gamma)) \subseteq \mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$ with the monomial embedding, the henselization $h(L)$ and the algebraic closure $L^{ac}$ of a subfield $L$ of $\mathbb{M}_\Gamma$, the two sides $N(B) = h(B)$ and $A(B) = B^{ac} \cap F^h$, and the facts (K3), (K4) and (H). We write $\varphi(X) = X^p - X$. An element $y$ is *dense* over a field $L$ if $\operatorname{dist}(y, L) = \infty$.

Let $(Y, z)$ be a generalized Hahn datum (Definition 9.37.1). So $Y = \sum_{n \ge 1}c_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to $\lambda \le 0$, $\nu(z) > 0$, $Y$ and $z$ are algebraically independent over $K_0$, and $K_0(Y, z)$ is immediate over $K_0$. We put $B = K_0(Y)$, $F^\sharp = K_0(Y, z)$, $F^\flat = K_0(\varphi(Y), Y + z)$, and $Y_{\le M} = \sum_{n \le M}c_nu^{e_n} \in K_0$. By Theorem 9.37.5, part 2, $F^\sharp$ and $F^\flat$ have the same henselization, and we write $F^h$ for it. Two facts are used often. First, $Y$ lies in $H$, because its exponents lie in $\Gamma$ and its coefficients lie in $k$. Second, $\Gamma$ is dense in $\mathbb{R}$, because $(e_n)$ is a strictly increasing bounded sequence in $\Gamma$, so $\Gamma$ is not discrete.

The regimes. The field $B(z) = F^\sharp$ is immediate over $B$, and $z \notin B$. So $\nu(z - B)$ has no largest element (Lemma 9.2.2, part 1). Hence $z$ is dense over $B$, or $\operatorname{dist}(z, B)$ is finite and not attained, and then $z$ has an approximation type over $B$, transcendental or algebraic (Definition 3.58.2). So $z$ is in exactly one of three regimes:

- (b0) $z$ is dense over $B$;
- (b1) $z$ has transcendental type over $B$ and is not dense over $B$;
- (A) $z$ has algebraic type over $B$ and is not dense over $B$.

Regime (A) is the regime of Definition 9.37.1.

The flat data. In Parts A and B we write
$$t_1 = \varphi(Y), \qquad t_2 = Y + z, \qquad E = K_0(t_1), \qquad U = K_0(t_2), \qquad \zeta = \varphi(z).$$
So $F^\flat = K_0(t_1, t_2)$, and these are $t_1^\flat$, $t_2^\flat$ and $E^\flat$ of Theorem 9.37.5. The map $\varphi$ is additive in characteristic $p$, so $\varphi(t_2) = t_1 + \zeta$, and $\zeta = \varphi(t_2) - t_1$ lies in $F^\flat$.

Constants. Let $k_+ \supseteq k$ be an algebraically closed field. Put $K_+ = k_+(x)$ with the monomial embedding, $\mathbb{M}_+ = k_+((u^{\mathbb{Q}\Gamma})) \supseteq \mathbb{M}_\Gamma$, $B_+ = K_+(Y)$ and $U_+ = K_+(t_2)$. The field $\mathbb{M}_+$ is maximally complete, with a divisible value group and an algebraically closed residue field, so it is algebraically closed [Kap42]. The value group of $K_+$ is $\Gamma$.

We use these results of other sections by number.

- Lemma 3.45.8, Definitions 3.45.3 and 3.58.2, Lemma 3.57.1, Lemmas 3.58.3 and 3.58.4, and Corollary 3.59.11.
- Definitions 9.1.1 and 9.1.4, Lemma 9.1.2, Lemma 9.2.2, Lemma 9.6.1, Definition 9.8.1, Lemma 9.8.2, Lemma 9.9.1, Theorem 9.11.10 and Question 9.8.26.
- Lemma 9.16.11, Theorem 9.16.18, Lemma 9.17.8, Remark 9.17.11, Theorem 9.17.12, Proposition 9.18.7 and Remark 9.19.1.
- Lemma 9.20.2, Proposition 9.20.5, Lemma 9.20.14, Theorem 9.20.15 and Lemma 9.21.18.
- Lemma 9.27.23, Question 9.27.26 and Corollary 9.29.8.
- Lemma 9.33.6, Remark 9.33.34, Theorem 9.33.36, Definition 9.33.39, Proposition 9.33.40, Corollary 9.33.41, Definition 9.33.45, Lemma 9.33.48, Proposition 9.33.49, Theorems 9.33.51 and 9.33.52, Corollaries 9.33.53 and 9.33.54, and Remark 9.33.55.
- Definition 9.37.1, Theorem 9.37.2, Lemma 9.37.4, Theorem 9.37.5, Theorem 9.37.7, Remark 9.37.8, Corollary 9.37.9, Proposition 9.37.10, Theorem 9.37.12 and Proposition 9.37.13.

### Part A. The distance from $z$ to the second field

The aim of Parts A and B is to show that outside regime (A) the element $t_1$ is well approximated by $U = K_0(t_2)$, and in a transcendental way. The first step, in this part, compares the distance of $z$ to $U$ with its distance to $B$. A cheap iteration gives "at least" (Proposition 9.39.3). The reverse inequality, even against $U^{ac}$, needs a perturbation of $Y$ by a series with generic coefficients (Theorem 9.39.4).

**Lemma 9.39.1 (basic facts, every $p$).** Let $(Y, z)$ be a generalized Hahn datum, and let $k_+ \supseteq k$ be algebraically closed.

1. $(Y_{\le M})$ is a pCs in $K_+$ of transcendental type over $K_+$ with the limit $Y$. Its values $\nu(Y - Y_{\le M}) = e_{M+1}$ increase to $\lambda$.
2. $\nu(Y - c) < \lambda \le 0$ for every $c \in K_+^{ac}$, and $\operatorname{dist}(Y, K_+) = \operatorname{dist}(Y, K_+^{ac}) = \lambda$. In particular $\nu(Y - c) < 0$ for every $c \in K_0^{ac}$ and every $c \in K_+^{ac}$.
3. $(x, t_1, t_2)$ are data of T5-R. The type of $t_2$ over $E$ is algebraic, so $F^\flat$ lies in cell 3 or in cell 4. The element $Y$ lies in $h(F^\flat)$, and $(F^\flat)^h = h(B(z)) = (F^\sharp)^h$. The field $F^\flat$ has transcendence degree $2$ over $K_0$, and $t_1$ is transcendental over $U$.
4. (a) The set $\nu(z - B)$ has no largest element. (b) Let $L$ be an algebraically closed field with $K_+ \subseteq L \subseteq \mathbb{M}_+$, and let $y \in \mathbb{M}_+ \setminus L$. Then $\nu(y - L)$ has no largest element.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, with its citation note for part 1, which we apply. It is Lemma 9.33.46 for every $p$ and every generalized Hahn datum.

This statement is not in Lean.

*Proof.* (1) The Setting of Section 9.37 allows any algebraically closed field of constants, and $\Gamma$ is also the value group of $K_+$. So Theorem 9.37.2, part 3, with $k_+$ in place of $k$, applies to $Y$: its coefficients lie in $k \subseteq k_+$, and its exponents lie in $\Gamma$. It says that $Y$ has transcendental type over $K_+$ and that $\operatorname{dist}(Y, K_+) = \lambda$ is not attained. The partial sums $Y_{\le M}$ lie in $K_0 \subseteq K_+$, and $\nu(Y - Y_{\le M}) = e_{M+1}$, which increases strictly to $\lambda$. So $(Y_{\le M})$ is a pCs with the limit $Y$ whose values are cofinal in $\nu(Y - K_+)$, and by Lemma 3.58.4, part 2, it is of transcendental type.

(2) By part 1, $Y$ has transcendental type over $K_+$ and $\operatorname{dist}(Y, K_+) = \lambda < \infty$. Lemma 9.6.1, parts 1 and 3, in the algebraically closed field $\mathbb{M}_+$, give $\nu(Y - c) < \lambda$ for every $c \in K_+^{ac}$ and $\operatorname{dist}(Y, K_+^{ac}) = \lambda$. Since $K_0^{ac} \subseteq K_+^{ac}$, the last claim follows from $\lambda \le 0$.

(3) By Theorem 9.37.5, part 4, $(x, Y, z)$ are data of Target T5 with $\operatorname{dist}(Y, K_0) = \lambda \le 0$ and $\nu(z) > 0$, and parts 1 and 2 of that theorem apply. Part 1 gives the data of T5-R, the algebraic type, and cells 3 or 4. Part 2 gives $Y \in h(F^\flat)$, $F^\sharp \subseteq h(F^\flat)$ and $[F^\sharp : F^\flat] = p$. So $h(F^\flat) = h(F^\sharp)$, and $F^\sharp = B(z)$. The field $F^\sharp$ has transcendence degree $2$ over $K_0$, since $Y$ and $z$ are algebraically independent, and $F^\sharp$ is finite over $F^\flat$. So $F^\flat$ has transcendence degree $2$. The field $U$ has transcendence degree $1$, so $t_1$ is transcendental over $U$.

(4) (a) This was shown in the Setting. (b) This is the proof of Lemma 9.20.2, part 6, second claim. Suppose $c \in L$ attains a largest value $\Lambda = \nu(y - c)$. Then $\Lambda \ne \infty$, since $y \notin L$, so $\Lambda$ lies in $\mathbb{Q}\Gamma$, the value group of $\mathbb{M}_+$. Take $n \ge 1$ with $n\Lambda \in \Gamma$. The field $L$ is algebraically closed and contains the monomial $u^{n\Lambda}$ of $K_+$, so it contains a root $\mu = u^{\Lambda}$ of $X^n - u^{n\Lambda}$. Let $r \in k_+^\times$ be the residue of $(y - c)/\mu$. Then $c + r\mu \in L$ and $\nu(y - c - r\mu) > \Lambda$. This contradicts the choice of $c$. $\square$

**Lemma 9.39.2 (the contraction lemma, every $p$).** Let $K$ be a field with $K_0 \subseteq K \subseteq \mathbb{M}_+$ such that $\nu(Y - a) < 0$ for every $a \in K^{ac}$. Let $R \in K(X)$ be nonzero, and let $\Delta \in \mathbb{M}_+$ with $\nu(\Delta) \ge 0$. Then $R(Y)$ and $R(Y + \Delta)$ are defined and nonzero, and
$$\nu(R(Y + \Delta) - R(Y)) > \nu(R(Y)) + \nu(\Delta).$$
The hypothesis holds for $K = K_0$ and for $K = K_+$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them. It is Lemma 9.33.48, whose proof uses neither $p$ nor $\lambda$.

This statement is not in Lean.

*Proof.* If $\Delta = 0$ there is nothing to prove. Write $R = c\prod_j(X - a_j)^{m_j}$ with $c \in K^\times$, distinct $a_j \in K^{ac}$ and $m_j \in \mathbb{Z}$. Put $\varepsilon_j = \Delta/(Y - a_j)$. Since $\nu(Y - a_j) < 0$, we get $\nu(\varepsilon_j) > \nu(\Delta) \ge 0$. So $Y - a_j \ne 0$ and $Y + \Delta - a_j = (Y - a_j)(1 + \varepsilon_j) \ne 0$. Hence $R(Y)$ and $R(Y + \Delta)$ are defined and nonzero, and
$$\frac{R(Y + \Delta)}{R(Y)} = \prod_j(1 + \varepsilon_j)^{m_j} = 1 + \varepsilon, \qquad \nu(\varepsilon) \ge \min_j\nu(\varepsilon_j) > \nu(\Delta).$$
Multiply by $R(Y)$. The hypothesis for $K_0$ and $K_+$ is Lemma 9.39.1, part 2. $\square$

**Proposition 9.39.3 (the distance to $U$ is at least the distance to $B$).** Let $(Y, z)$ be a generalized Hahn datum. Let $w \in B$ with $\nu(z - w) > \nu(z)$, and write $w = R(Y)$ with $R \in K_0(X)$. Put $Y_0 = 0$ and $Y_{j+1} = R(t_2 - Y_j)$. Then each $Y_j$ is defined and lies in $U$, and
$$\nu(z - Y_j) \ge \min\big(\nu(z - w), (j + 1)\nu(z)\big).$$
So $\operatorname{dist}(z, U) \ge \operatorname{dist}(z, B)$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them. It is Proposition 9.33.49 for every $p$ and every generalized Hahn datum.

This statement is not in Lean.

*Proof.* Put $\gamma = \nu(z - w)$ and $\epsilon_j = z - Y_j$. Since $\nu(z - w) > \nu(z)$, we have $\nu(w) = \nu(z)$. We use induction on $j$. For $j = 0$, $\epsilon_0 = z$, and the bound holds. Assume the claim for $j$. Then $\nu(\epsilon_j) \ge \min(\gamma, (j + 1)\nu(z)) \ge \nu(z) > 0$, and $t_2 - Y_j = Y + \epsilon_j$. Lemma 9.39.2 with $K = K_0$ and $\Delta = \epsilon_j$ shows that $Y_{j+1} = R(Y + \epsilon_j)$ is defined. It lies in $U$, since $Y_j \in U$ and $R$ has coefficients in $K_0$. The lemma also gives
$$\nu(R(Y + \epsilon_j) - R(Y)) > \nu(w) + \nu(\epsilon_j) = \nu(z) + \nu(\epsilon_j).$$
Since $\epsilon_{j+1} = (z - w) - (R(Y + \epsilon_j) - R(Y))$, we get
$$\nu(\epsilon_{j+1}) \ge \min(\gamma, \nu(z) + \nu(\epsilon_j)) \ge \min(\gamma, (j + 2)\nu(z)).$$
Since $\nu(z) > 0$, the bound is $\gamma$ for large $j$. So $\operatorname{dist}(z, U) \ge \nu(z - w)$ for every $w \in B$ with $\nu(z - w) > \nu(z)$. By Lemma 9.39.1, part 4(a), and since $0 \in B$, these values are cofinal in $\nu(z - B)$. So $\operatorname{dist}(z, U) \ge \operatorname{dist}(z, B)$. $\square$

The reverse inequality is harder, and it is the heart of Part G. The idea of Section 9.20 is to perturb $Y$ by a series $\Delta$ with generic coefficients just above $\operatorname{dist}(z, B)$, and to move $z$ in the opposite direction, so that $t_2$ does not change. A valued isomorphism then carries the problem to an element whose coefficients are generic, and Lemma 9.9.1 bounds its distance to $U_+^{ac}$.

**Theorem 9.39.4 (the distance to $U^{ac}$ is at most the distance to $B$).** Let $(Y, z)$ be a generalized Hahn datum such that $z$ has transcendental type over $B$ and $\Lambda_0 = \operatorname{dist}(z, B) < \infty$. Let $k_+$ be the algebraic closure of $k(\alpha_n : n \ge 1)$, with $\alpha_n$ algebraically independent over $k$. Then $\nu(z - a) < \Lambda_0$ for every $a \in U_+^{ac}$, and in particular for every $a \in U^{ac}$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, which also checks that Lemma 9.20.14 carries over to $\mathbb{M}_+$. It is Theorem 9.33.51 for every $p$ and every generalized Hahn datum.

This statement is not in Lean.

*Proof.* We follow Steps 0 to 6 of the proof of Theorem 9.33.51.

Step 0. By Lemma 9.39.1, part 4(a), $\Lambda_0$ is not attained in $B$. Since $0 \in B$, we get $\Lambda_0 > \nu(z) > 0$. Lemma 3.58.4, part 2, gives a pCs $(w_\rho)$ in $B$ with the limit $z$, of transcendental type over $B$, whose values $\gamma'_\rho = \nu(z - w_\rho)$ are cofinal in $\nu(z - B)$. We may take $\gamma'_\rho > \nu(z)$. Write $w_\rho = R_\rho(Y)$ with $R_\rho \in K_0(X)$. Now apply Lemma 9.20.14 with $L = B$, $L_+ = k_+B = B_+$ and $y = z$. That lemma is stated for $k((u^G))$ and $K_+ = k_+(u_1, u_2)$ of Section 9.20, but its proof uses neither the value group $G$ nor $p$. It uses only that the elements of $L$ have their coefficients in $k$, Lemma 3.58.4, and Lemma 9.6.1, part 3, in an algebraically closed field of rank one. Here $B \subseteq \mathbb{M}_\Gamma$, so every element of $B$ has its coefficients in $k$, and $\mathbb{M}_+$ is algebraically closed. So $(w_\rho)$ is of transcendental type over $B_+$, with values cofinal in $\nu(z - B_+)$, and $\operatorname{dist}(z, B_+) = \Lambda_0$.

Step 1. Fix $J \ge 1$. The group $\Gamma$ is dense in $\mathbb{R}$. Choose $\ell_1 < \ell_2 < \cdots$ in $\Gamma$ with $\Lambda_0 < \ell_n < \Lambda_0 + 1/J$, and let $\Lambda' \le \Lambda_0 + 1/J$ be their limit. Put
$$\Delta = \sum_{n \ge 1}\alpha_nu^{\ell_n} \in \mathbb{M}_+, \qquad Y_1 = Y + \Delta, \qquad z_1 = z - \Delta.$$
Then $\nu(\Delta) = \ell_1 > \Lambda_0 > 0$, and $Y_1 + z_1 = Y + z = t_2$ in every characteristic. Theorem 9.33.51 takes $z_1 = z + \Delta$ and needs $2\Delta = 0$. The minus sign removes this use of $p = 2$.

Step 2. Since $\nu(\Delta) > 0 \ge \lambda > e_{M+1}$, we have $\nu(Y_1 - Y_{\le M}) = \nu((Y - Y_{\le M}) + \Delta) = e_{M+1}$. So $Y_1$ is a limit of the pCs $(Y_{\le M})$, which is of transcendental type over $K_+$ by Lemma 9.39.1, part 1, and has no limit in $K_+$ by Lemma 3.58.4, part 1. By (K3) there is a valued isomorphism $\sigma_0 : B_+ \to K_+(Y_1)$ over $K_+$ with $\sigma_0(Y) = Y_1$.

Step 3. Lemma 9.39.2 with $K = K_+$ gives
$$\nu(R_\rho(Y_1) - R_\rho(Y)) > \nu(w_\rho) + \nu(\Delta) = \nu(z) + \ell_1 > \Lambda_0.$$
Now
$$z_1 - \sigma_0(w_\rho) = z - \Delta - R_\rho(Y_1) = (z - w_\rho) - \Delta - (R_\rho(Y_1) - R_\rho(Y)).$$
The first term has the value $\gamma'_\rho < \Lambda_0$, and the other two have values greater than $\Lambda_0$. So $\nu(z_1 - \sigma_0(w_\rho)) = \gamma'_\rho$, and $z_1$ is a limit of the pCs $(\sigma_0(w_\rho))$. This pCs is the image of $(w_\rho)$ under the valued isomorphism $\sigma_0$, so it is of transcendental type over $K_+(Y_1)$, and by Lemma 3.58.4, part 1, it has no limit there. By (K3), $\sigma_0$ extends to a valued isomorphism
$$\sigma : B_+(z) \to K_+(Y_1, z_1), \qquad \sigma(z) = z_1.$$
Then $\sigma(t_2) = Y_1 + z_1 = t_2$, so $\sigma$ is the identity on $U_+ = K_+(t_2)$.

Step 4. As in Step 4 of the proof of Theorem 9.20.15, extend $\sigma$ to a field isomorphism between the algebraic closures of $B_+(z)$ and $K_+(Y_1, z_1)$ in $\mathbb{M}_+$. Make it valued by composing it with an automorphism of $B_+(z)^{ac}$ over $B_+(z)$. Such an automorphism exists, because two extensions of a valuation to an algebraic closure are conjugate [EP]. The composite still fixes $U_+ \subseteq B_+(z)$ pointwise, so it permutes the roots in $\mathbb{M}_+$ of each polynomial over $U_+$, and it maps $U_+^{ac}$ onto $U_+^{ac}$. We call it $\sigma$ again.

Step 5. The element $z$ lies in $\mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$, so its coefficients lie in $k$. The coefficient of $z_1$ at $\ell_n$ is $z_{\ell_n} - \alpha_n$, and these elements are algebraically independent over $k$, because the $\alpha_n$ are. The coefficients of $t_2 = Y + z$ lie in $k$. So the field $k_S$ of Section 9.9 for $S = \{t_2\}$, read over $\mathbb{F}_p$ inside $k_+$, lies in $k$. Lemma 9.9.1, parts 1 to 3, does not use the rank of the value group: its proof uses only that $K_0$ is generated by monomials with the coefficient $1$, together with [Kap42] for the fields $k'((u^{\mathbb{Q}\Gamma}))$. The proof of part 2 with the constants $k_+$ gives a finite set $A \subseteq k_+$ rather than $A \subseteq k$. This is harmless: part 3 needs only that the algebraic closure of $k_S(A)$ has finite transcendence degree over $k_S$, so at most $|A|$ of the independent coefficients lie in it. Lemma 9.9.1, part 3, applied with the constants $k_+$ to $\theta = z_1$ and the exponents $\ell_n$, gives
$$\nu(z_1 - a') < \Lambda' \le \Lambda_0 + 1/J \quad \text{for every } a' \in U_+^{ac}.$$
In particular $z_1 \notin U_+^{ac}$.

Step 6. Let $a \in U_+^{ac}$. Then $\nu(z - a) = \nu(\sigma(z - a)) = \nu(z_1 - \sigma(a))$, and $\sigma(a) \in U_+^{ac}$. So $\nu(z - a) < \Lambda_0 + 1/J$. This holds for every $J$, so $\nu(z - a) \le \Lambda_0$ for every $a \in U_+^{ac}$. Since $\sigma$ maps $U_+^{ac}$ onto itself and $z$ to $z_1 \notin U_+^{ac}$, also $z \notin U_+^{ac}$. Suppose $\nu(z - a) = \Lambda_0$ for some $a \in U_+^{ac}$. By Lemma 9.39.1, part 4, $\operatorname{dist}(z, U_+) \ge \operatorname{dist}(z, U) \ge \Lambda_0$ by Proposition 9.39.3, and all values on $U_+^{ac}$ are at most $\Lambda_0$, so $\nu(z - a)$ would be a largest element of $\nu(z - U_+^{ac})$. This contradicts Lemma 9.39.1, part 4(b), for the algebraically closed field $U_+^{ac}$. $\square$

### Part B. The transfer to $t_1$ and the cell of the flat field

Part A controls $z$ over $U$. We now move the control from $z$ to $\zeta = \varphi(z)$ and then to $t_1 = \varphi(t_2) - \zeta$. The key identity is
$$X^p - X = \prod_{i \in \mathbb{F}_p}(X - i),$$
which holds because both sides are monic of degree $p$ and vanish on $\mathbb{F}_p$.

**Lemma 9.39.5 (the transfer from $z$ to $t_1$, every $p$).** Let $L$ be a field with $K_0 \subseteq L \subseteq \mathbb{M}_\Gamma$ that contains $t_2$. Let $0 < \Lambda \le \infty$, and assume:

- $\operatorname{dist}(z, L) \ge \Lambda$;
- $\nu(z - a) < \Lambda$ for every $a \in L^{ac}$.

For $\Lambda = \infty$ the second assumption says that $z$ is not in $L^{ac}$. Then the following hold.

1. $\operatorname{dist}(\zeta, L) \ge \Lambda$, and $\nu(\zeta - b) < \Lambda$ for every $b \in L^{ac}$.
2. The same holds for $t_1$ in place of $\zeta$.
3. If $\Lambda < \infty$, then $\operatorname{dist}(t_1, L) = \operatorname{dist}(t_1, L^{ac}) = \Lambda$, and $t_1$ has transcendental type over $L$ and is not dense over $L$. If $\Lambda = \infty$, then $t_1$ is dense over $L$.

The second assumption holds for $L = U$ whenever the first does: for $\Lambda = \infty$ because $z$ is transcendental over $U$, since otherwise $Y = t_2 - z$ would be algebraic over $U$ and $F^\sharp = U(z)$ would have transcendence degree $1$ over $K_0$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, after a repair, which we apply: for $\Lambda = \infty$ the second assumption is that $z \notin L^{ac}$, and it is not empty. Without it, part 1 fails for $L = K_0(t_2, z)$, which contains $\zeta$. The remark on $L = U$ for finite $\Lambda$ is made where it is used.

This statement is not in Lean.

*Proof.* (1) The lower bound. Let $a \in \mathbb{M}_\Gamma$ with $\nu(z - a) > 0$. Then
$$\zeta - \varphi(a) = \varphi(z - a) = \prod_{i \in \mathbb{F}_p}(z - a - i).$$
The factors with $i \ne 0$ have the value $\nu(-i) = 0$, because $\nu(z - a) > 0$. So $\nu(\zeta - \varphi(a)) = \nu(z - a)$. For $a \in L$ the element $\varphi(a)$ lies in $L$. Since $\operatorname{dist}(z, L) \ge \Lambda > 0$, the values $\nu(z - a)$ with $a \in L$ and $\nu(z - a) > 0$ come arbitrarily close to $\operatorname{dist}(z, L)$. So $\operatorname{dist}(\zeta, L) \ge \operatorname{dist}(z, L) \ge \Lambda$.

The upper bound. Let $b \in L^{ac}$. If $\nu(\zeta - b) \le 0$, then $\nu(\zeta - b) < \Lambda$. Assume $\nu(\zeta - b) > 0$. Let $a \in L^{ac}$ with $\varphi(a) = b$; it exists because $L^{ac}$ is algebraically closed. Then
$$\zeta - b = \varphi(z - a) = \prod_{i \in \mathbb{F}_p}(z - a - i).$$
Two different factors differ by a nonzero element of $\mathbb{F}_p$, which has the value $0$. So at most one factor has a positive value: if two had, their difference would have a positive value too. The product has a positive value, so exactly one factor $z - a'$, with $a' = a + i_0 \in L^{ac}$, has a positive value, and the other factors have the value $0$. Hence $\nu(\zeta - b) = \nu(z - a') < \Lambda$ by the second assumption. For $\Lambda = \infty$ this says $\zeta \ne b$.

(2) We have $t_1 = \varphi(t_2) - \zeta$, and $\varphi(t_2) \in L$. A translation by an element of $L$ and a change of sign keep the distances to $L$ and the values $\nu(\,\cdot\, - b)$ over $b \in L^{ac}$.

(3) Let $\Lambda < \infty$. By part 2, $\operatorname{dist}(t_1, L) \ge \Lambda > \nu(t_1 - b)$ for every $b \in L^{ac}$. Since $L \subseteq L^{ac}$, this gives $\operatorname{dist}(t_1, L) = \operatorname{dist}(t_1, L^{ac}) = \Lambda$, not attained in $L^{ac}$. Lemma 9.6.1, part 2, gives the transcendental type, and the finite distance means that $t_1$ is not dense over $L$. If $\Lambda = \infty$, part 2 gives $\operatorname{dist}(t_1, L) = \infty$. $\square$

**Theorem 9.39.6 (generalized Hahn data outside regime (A), every $p$, every $\tau$).** Let $p$ be any prime, and let $(Y, z)$ be a generalized Hahn datum, with any value of $\tau$, such that $z$ is not in regime (A) for $B$.

1. (b0) Let $z$ be dense over $B$. Then $\operatorname{dist}(z, U) = \infty$, and $z$ and $t_1$ lie in the completion of $U$. The pair $(t_2, t_1)$ is a good pair that generates $F^\flat$, with $t_1$ dense over $U$. So $F^\flat$ lies in cell 3, and M($F^\flat$) holds.
2. (b1) Let $z$ have transcendental type over $B$ and not be dense, and put $\Lambda_0 = \operatorname{dist}(z, B)$. Then:
   - $\operatorname{dist}(z, U) = \operatorname{dist}(z, U^{ac}) = \Lambda_0$, the supremum is not attained in $U^{ac}$, and $z$ has transcendental type over $U$;
   - $\operatorname{dist}(t_1, U) = \operatorname{dist}(t_1, U^{ac}) = \Lambda_0$, and $t_1$ has transcendental type over $U$ and is not dense over $U$;
   - $(t_2, t_1)$ is a good pair of transcendental type that generates $F^\flat$, so $F^\flat$ lies in cell 3, and M($F^\flat$) holds.
3. In both cases M($F^\sharp$) holds.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, after a repair of the transfer lemma (Lemma 9.39.5) at $\Lambda = \infty$, which we apply. It uses no hypothesis on $p$ or $\tau$.

This statement is not in Lean.

*Proof.* We first recall what is needed for cell 3 and for M. By Lemma 9.39.1, part 3, $(x, t_1, t_2)$ are data of T5-R, the type of $t_2$ over $E$ is algebraic, and $t_1$ is transcendental over $U = k(x, t_2)$. By Proposition 9.20.5, part 4, $F^\flat$ then lies in exactly one of cells 3 and 4, and it lies in cell 3 if a good pair generates it. A pair $(t_2, t_1)$ with $t_1$ transcendental over $k(x, t_2)$ is good if $t_1$ lies in the closure of $k(x, t_2)$ or is a limit of a pCs in $k(x, t_2)$ of transcendental type (Section 9.1). For such a pair, Corollary 3.59.11, which holds for every $m \ge 1$, applies to $F^\flat = k(x, t_2, t_1)$ with $(y_1, y_2) = (t_2, t_1)$: the field has rank one and residue field $k$ (it is immediate over $K_0$), the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$ (Definition 9.1.1), and $x, t_2, t_1$ are algebraically independent over $k$. So it gives M($F^\flat$).

(1) Proposition 9.39.3 gives $\operatorname{dist}(z, U) \ge \operatorname{dist}(z, B) = \infty$. The element $z$ is not in $U^{ac}$ (see the remark after Lemma 9.39.5). Lemma 9.39.5 with $L = U$ and $\Lambda = \infty$ gives that $t_1$ is dense over $U$, that is, $t_1$ lies in the completion of $U$. So $(t_2, t_1)$ is good, and it generates $F^\flat = K_0(t_1, t_2)$. The first paragraph gives cell 3 and M($F^\flat$).

(2) By Proposition 9.39.3, $\operatorname{dist}(z, U) \ge \Lambda_0$. By Theorem 9.39.4, $\nu(z - a) < \Lambda_0$ for every $a \in U^{ac}$. So $\operatorname{dist}(z, U) = \operatorname{dist}(z, U^{ac}) = \Lambda_0$, not attained in $U^{ac}$, and Lemma 9.6.1, part 2, gives the transcendental type of $z$ over $U$. Lemma 9.39.5 with $L = U$ and $\Lambda = \Lambda_0$, which is positive by Step 0 of the proof of Theorem 9.39.4, gives the claims on $t_1$. By Lemma 3.58.4, part 2, $t_1$ is then a limit of a pCs in $U$ of transcendental type. So $(t_2, t_1)$ is a good pair of transcendental type, and the first paragraph gives cell 3 and M($F^\flat$).

(3) M($F^\flat$) implies M($F^\sharp$) by Theorem 9.37.5, part 3. This implication holds for every $\tau$. $\square$

The next result says that over a base with an algebraically maximal henselization, regime (A) is empty. So Theorem 9.39.6 covers every datum over such a base. It is Proposition 9.33.40, directions (1) to (3), read in $\mathbb{M}_\Gamma$ for an element $z$ that need not lie in $H$.

**Proposition 9.39.7 (only regime (A) matters, every $p$, every $\tau$).** Let $p$ be any prime, and let $B = K_0(Y)$ be the base of a generalized Hahn datum. If $h(B)$ is algebraically maximal, then no generalized Hahn datum $(Y, z)$ is in regime (A) for $B$. So every generalized Hahn datum $(Y, z)$ with this $Y$, with any value of $\tau$, has $F^\flat$ in cell 3, M($F^\flat$) and M($F^\sharp$).

Status: a result of this project from the round 29 research notes, checked by the referee report on them. It needs no hypothesis on $p$ or $\tau$.

This statement is not in Lean.

*Proof.* Suppose that $(Y, z)$ is a generalized Hahn datum in regime (A) for $B$. Put $\Lambda = \operatorname{dist}(z, B)$. It is finite, since $z$ is not dense, and it is not attained, by Lemma 9.39.1, part 4(a). The type of $z$ over $B$ is not transcendental. So by Lemma 9.6.1, part 2, in $\mathbb{M}_\Gamma$, there is $b \in B^{ac}$ with $\nu(z - b) \ge \Lambda$. This step replaces Lemma 9.20.2, part 6, which needs $z \in H$.

By Lemma 3.57.1, $h(B)$ lies in the completion of $B$, so $\operatorname{dist}(z, h(B)) = \Lambda$. The field $h(B)(z)$ lies in $F^h$, which is immediate over $K_0$, so $h(B)(z)$ is immediate over $h(B)$. Also $z \notin h(B)$, since $z$ is transcendental over $B$. By Lemma 9.2.2, part 1, $\nu(z - h(B))$ has no largest element. So $\nu(z - c) < \Lambda \le \nu(z - b)$ for every $c \in h(B)$, and hence $\nu(b - c) = \nu(z - c)$.

Choose $c_n \in h(B)$ such that $\nu(z - c_n)$ increases strictly to $\Lambda$. Then $(c_n)$ is a pCs in $h(B)$ with the limits $z$ and $b$. It has no limit $c$ in $h(B)$, since such a $c$ would have $\nu(z - c) \ge \Lambda$. If it were of transcendental type over $h(B)$, then its limit $b$ would be transcendental over $h(B)$ (Lemma 3.58.4, part 3), but $b$ is algebraic over $B$. So it is of algebraic type, and (K4) gives a proper immediate algebraic extension of $h(B)$. This contradicts algebraic maximality. So regime (A) for $B$ is empty, and Theorem 9.39.6 applies to every generalized Hahn datum $(Y, z)$. $\square$

**Corollary 9.39.8 (Part G for every $p$).**

1. Theorem 9.33.52 and Corollary 9.33.53 hold for every prime $p$. That is, let $(Y, z)$ be a datum of Hahn type (Definition 9.33.45) in any characteristic, with $z$ not of algebraic type over $B$. Then its field $F$ lies in cell 3 with the good pair $(t_2, t_1)$, and M($F$) holds. In regime (b1) the distances and types of Theorem 9.33.52, parts 1 and 2, hold.
2. Corollary 9.37.9 holds without the hypothesis $\tau = 2$, and for generalized Hahn data. For every $p$ and every generalized Hahn datum not in regime (A), with any $\tau$, M($F^\flat$) and M($F^\sharp$) hold, and $F^\flat$ lies in cell 3.
3. Let $B$ be the base of a generalized Hahn datum with $h(B)$ algebraically maximal. For example, let $p = 2$ and let $B = K_0(Y)$ for a sequence with (H0), (H2) and (SEP) (Theorem 9.33.36). Then every generalized Hahn datum $(Y, z)$ has M($F^\flat$) and M($F^\sharp$), and neither $F^\flat$ nor $F^\sharp$ lies in (O2).

Status: a result of this project from the round 29 research notes, checked by the referee report on them. Part 1 is the statement that Remark 9.33.55 expected. Part 3 rests on Proposition 9.39.7.

This statement is not in Lean.

*Proof.* (1) A datum of Hahn type is a generalized Hahn datum with $\lambda = 0$ and $z \in H$, with $e_n = -\delta_n$, and its field $F$ is the flat field $F^\flat$ (the text after Definition 9.37.1). The element $z$ is not of algebraic type over $B$ exactly when it is in regime (b0) or (b1). Apply Theorem 9.39.6, parts 1 and 2.

(2) This is Theorem 9.39.6, parts 1 to 3.

(3) Proposition 9.39.7 gives M($F^\flat$) and M($F^\sharp$). A field with M is not in (O2), by Remark 9.19.1. $\square$

For $p \ge 3$ the bases of Theorem 9.33.37, with (H1'), (H2) and (SEP), are not yet known to have $h(B)$ algebraically maximal. The only missing piece is Case B (Remark 9.33.34). Once Case B is settled, part 3 applies to them, and Corollary 9.33.54 holds for $p \ge 3$. Before this section, the other half of that statement, cell 3 and M outside regime (A), was also missing for $p \ge 3$. Section 9.41 settles Case B for every prime (Theorem 9.41.4), so part 3 applies to these bases, and Corollary 9.33.54 holds for every $p$ (Corollary 9.41.5).

Theorem 9.39.6 for $\tau = 2$ and the field $F^\sharp$ adds nothing to Theorem 9.37.7, part 3, which already puts $F^\sharp$ in cell 2 with M when $\tau = 2$ and the datum is not in regime (A). Every field of (O2) has $\tau = 2$. So Theorem 9.39.6 gives no new information on (O2). Its new content is the case $\tau \le 1$, the cell 3 statement for the flat field $F^\flat$ with an explicit good pair, and Corollary 9.33.53 for $p \ge 3$. The two cell statements do not conflict: $F^\sharp$ and $F^\flat$ are different fields with different data.

**Remark 9.39.9 (what changed from Section 9.33).** The proofs of Parts A and B are those of Part G of Section 9.33, with four changes.

- In Step 1 of Theorem 9.39.4, $z_1 = z - \Delta$ replaces $z + \Delta$, so that $Y_1 + z_1 = t_2$ in every characteristic.
- In the transfer to $t_1$ (Lemma 9.39.5), the product over $\mathbb{F}_p$ replaces the product $(z - a)(z - a + 1)$.
- The threshold $0$ for the exponents is replaced by $\lambda \le 0$. The contraction lemma needs only $\nu(Y - a) < 0$, and $\lambda \le 0$ gives it.
- Non-attainment in Lemma 9.39.1, part 4(a), now uses the immediacy of $K_0(Y, z)$; the coefficients in $k$ in Step 5 of Theorem 9.39.4 come from $z \in \mathbb{M}_\Gamma$.

Every other step is the text of Section 9.33. The automorphism $Y \mapsto Y + 1$ for every $p$ and every $\lambda \le 0$ was already in Theorem 9.37.5, part 1.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, after a wording repair of the fourth item, which we apply.

This statement is not in Lean.

The same argument says something in regime (A) as well. There $F^\flat$ lies in cell 3 or in cell 4 (Lemma 9.39.1, part 3), and the transfer lemma reduces the question to the type of $z$ over $U$.

**Remark 9.39.10 (the cell of the flat field in any regime).** Let $(Y, z)$ be a generalized Hahn datum, in any regime and with any $\tau$. If $z$ is dense over $U = K_0(Y + z)$, or has transcendental type over $U$, then $(t_2, t_1)$ is a good pair, $F^\flat$ lies in cell 3, and M($F^\flat$) holds. So if $F^\flat$ lies in cell 4, then $z$ has algebraic type over $U$. For the fields of Proposition 9.37.13 with $\tau(F^\sharp) = 2$ the cell of $F^\flat$ is open here. Those fields have M, so a cell 4 answer would answer Question 9.8.26, and by this remark the answer is cell 3 whenever $z$ has transcendental type over $K_0(Y + z)$. Neither Section 9.37 nor this section computes that type. Section 9.61 puts the members listed in Corollaries 9.61.4 and 9.61.12 in cell 3, through the pair $(\zeta, t_2)$, and it shows that an algebraic type of $z$ over $U$ does not force cell 4 (Remark 9.61.9).

Status: a result of this project from the round 29 research notes, checked by the referee report on them, after the repair of Lemma 9.39.5 at $\Lambda = \infty$, which we apply. The cell of $F^\flat$ for the fields of Proposition 9.37.13 is open in general; Section 9.61 decides it for the members listed in Corollaries 9.61.4 and 9.61.12.

This statement is not in Lean.

*Proof.* The field $U(z) = K_0(Y + z, z) = F^\sharp$ is immediate over $U$, and $z \notin U$. So $\nu(z - U)$ has no largest element (Lemma 9.2.2, part 1), and $z$ is dense over $U$, or of transcendental type over $U$, or of algebraic type over $U$. Put $\Lambda = \operatorname{dist}(z, U)$. Since $0 \in U$, $\Lambda \ge \nu(z) > 0$. If $z$ has transcendental type over $U$, then $\Lambda < \infty$, and Lemma 9.6.1, part 1, gives $\nu(z - a) < \Lambda$ for every $a \in U^{ac}$. If $z$ is dense over $U$, then $\Lambda = \infty$, and $z \notin U^{ac}$ by the remark after Lemma 9.39.5. In both cases Lemma 9.39.5 applies with $L = U$. It makes $t_1$ dense over $U$ or of transcendental type over $U$, and $t_1$ is transcendental over $U$ (Lemma 9.39.1, part 3). So $(t_2, t_1)$ is a good pair, and the first paragraph of the proof of Theorem 9.39.6 gives cell 3 and M($F^\flat$). Cells 3 and 4 exclude each other (Proposition 9.20.5, part 4), so a flat field in cell 4 forces the algebraic type of $z$ over $U$. $\square$

### Part C. Frobenius levels on (O2)

We now turn to the fields of (O2). By Proposition 9.37.10, under FIN, (O2) is not empty only if some generalized Hahn datum with $F^\sharp$ in (O2) has the property (G2): $A(B) = h(B)$ and $A(K_0(z)) = h(K_0(z))$. This part studies side 1 of (G2) through the Frobenius levels $K_0(Y, z^{p^l})$. For the swapped data these levels are the fields $F'_q$ of Section 9.27, and Question 9.27.26 (MS1) asks whether M descends from $F'_q$ to $F$. The main result, Theorem 9.39.15, says that M at some level of a field of (O2) produces a field of (O2) on which (MS1) fails at the level $p$. Section 9.41 shows that side 1 of (G2) concerns only the separable immediate extensions of $h(B)$ (Proposition 9.41.11).

**Lemma 9.39.11 (the swapped data).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$.

1. $z \notin \operatorname{cl}(Y)$ and $Y \notin \operatorname{cl}(z)$. So $\operatorname{dist}(z, B^{ac}) < \infty$ and $\operatorname{dist}(Y, K_0(z)^{ac}) < \infty$.
2. Both $D = (x, Y, z)$ and $D' = (x, z, Y)$ are data of T5-R with the field $F^\sharp$.
3. Whether $F^\sharp$ lies in (O2) does not depend on the choice of $D$ or $D'$. More generally, whether a field lies in (O2) is a property of the valued field.

Status: a result of this project from the round 29 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) By Definition 9.8.1, $\tau(F^\sharp) = 2$ means that $F^\sharp$ is not contained in $\operatorname{cl}(\emptyset)$ or in $\operatorname{cl}(v)$ for any single element $v$. The closure $\operatorname{cl}(Y)$ is a field that contains $K_0(Y)$ (Lemma 9.8.2, part 1). If $z$ were in it, then $F^\sharp = K_0(Y, z) \subseteq \operatorname{cl}(Y)$. So $z \notin \operatorname{cl}(Y)$, and in the same way $Y \notin \operatorname{cl}(z)$. Lemma 9.8.2, part 3, gives the two finite distances.

(2) By Theorem 9.37.5, part 4, $D$ are data of Target T5, and $\lambda_2 = \operatorname{dist}(z, B) \le \operatorname{dist}(z, B^{ac}) < \infty$. For $D'$, the element $z$ is transcendental over $K_0$, the field $K_0(z) \subseteq F^\sharp$ is immediate over $K_0$, $Y$ is transcendental over $K_0(z)$, $F^\sharp = K_0(z)(Y)$ is immediate over $K_0(z)$, and $\lambda_2 = \operatorname{dist}(Y, K_0(z)) < \infty$ by part 1. So both are data of T5-R (Definitions 9.1.1 and 9.1.4).

(3) Theorem 9.11.10, part 3, says that the swap of $t_1$ and $t_2$ keeps cell 4, (O) and $\tau$. By the last clause of Lemma 9.37.4, (O2) is the class of the fields of data of T5-R with $\tau = 2$ for which M fails, and M is a property of the valued function field (Definition 3.45.3). $\square$

For the data $D'$ we have $t'_1 = z$, $t'_2 = Y$, $E' = K_0(z)$ and $U' = K_0(t'_2) = B$. We use this notation.

- $\delta^{ac}_1 = \operatorname{dist}(z, B^{ac})$. This is $\delta^{ac}$ of Section 9.17 for $D'$.
- $K^*_B = (B^r)^{1/p^\infty}$, where $B^r$ is the absolute ramification field of $h(B)$. This is $K^*$ of Section 9.16 for $D'$.
- $\delta^*_1 = \operatorname{dist}(z, K^*_B)$.
- $d_l = p^{-l}\operatorname{dist}(z^{p^l}, B)$ for $l \ge 0$.
- $F_l = K_0(Y, z^{p^l})$ for $l \ge 0$, so $F_0 = F^\sharp$.

With $D$ in place of $D'$ we put $\delta^{ac}_2 = \operatorname{dist}(Y, K_0(z)^{ac})$ and $d'_l = p^{-l}\operatorname{dist}(Y^{p^l}, K_0(z))$. The two sides of (G2) are side 2 for each order of the data: $A(B) = h(B)$ is the statement $A(U') = N(U')$ for $D'$, and $A(K_0(z)) = h(K_0(z))$ is the statement $A(U) = N(U)$ for $D$. For $q = p^l$ the field $F_l$ is the field $F'_q = K_0(t_1'^q, t'_2)$ of Section 9.27 for the data $D'$. We call $l$ a *transcendental level* if $z^{p^l}$ has transcendental type over $B$.

**Proposition 9.39.12 (side 1 of (G2) in Frobenius form).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$.

1. The sequence $(d_l)$ is nondecreasing, and $\lim_ld_l = \sup_ld_l = \delta^*_1 \le \delta^{ac}_1 < \infty$.
2. Let $q = p^l$. If $z^q$ has algebraic type over $B$, then $d_l < \delta^{ac}_1$. If $z^q$ has transcendental type over $B$, then $d_l = \delta^{ac}_1$.
3. If $l$ is a transcendental level, then so is every $l' \ge l$. So the transcendental levels are either none or a final segment of $\mathbb{N}$.
4. Each of the following implies $A(B) = h(B)$: some level is transcendental; $\delta^*_1 = \delta^{ac}_1$. Conversely, $A(B) = h(B)$ implies $\delta^*_1 = \delta^{ac}_1$, by Theorem 9.17.12, part 3.
5. $\delta^*_1 = \sup_{c \in K^*_B}\operatorname{dist}(z - c, B)$.
6. Let $c \in B^{ac}$. Then $\operatorname{dist}(z - c, B) \le \delta^{ac}_1$, with equality if and only if $z - c$ has transcendental type over $B$. If some $c \in K^*_B$ has $z - c$ of transcendental type over $B$, then $A(B) = h(B)$, without [Ax70]. If also $z$ has algebraic type over $B$, then this $c$ does not lie in $F^h$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them. The converse in part 4 uses Theorem 9.17.12, part 3. It was relative to [Ax70] through that part, and it no longer needs [Ax70], since that part now has a proof without [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Proposition 9.18.7, part 2, for $D'$ says that $(d_l)$ is nondecreasing, with limit and supremum $\delta^*_1$. The field $K^*_B$ is algebraic over $B$, so $K^*_B \subseteq B^{ac}$ and $\delta^*_1 \le \delta^{ac}_1$. Finally $\delta^{ac}_1 < \infty$ by Lemma 9.39.11, part 1.

(2) Put $s = z^q$. By part 1, $\operatorname{dist}(s, B) = qd_l \le q\delta^{ac}_1 < \infty$, so $s \notin B$. The field $B(s) \subseteq F^\sharp$ is immediate over $B$, so $\nu(s - B)$ has no largest element (Lemma 9.2.2, part 1). Let the type of $s$ over $B$ be algebraic. By Lemma 9.16.11, part 1, there is $a \in B^{ac}$ with $\nu(s - a) \ge \operatorname{dist}(s, B) = qd_l$. The field $\mathbb{M}_\Gamma$ is perfect, so $a' = a^{1/q}$ lies in $B^{ac}$, and $\nu(z - a') = q^{-1}\nu(s - a) \ge d_l$. Lemma 9.17.8, part 1, for $D'$ gives $\nu(z - a') < \delta^{ac}_1$. So $d_l < \delta^{ac}_1$. Now let the type of $s$ over $B$ be transcendental. Lemma 9.6.1, part 3, gives $\operatorname{dist}(s, B^{ac}) = \operatorname{dist}(s, B)$. Proposition 9.18.7, part 3, for $D'$ gives $q^{-1}\operatorname{dist}(s, B^{ac}) = \delta^{ac}_1$. So $d_l = \delta^{ac}_1$.

(3) Let $l' \ge l$. By parts 1 and 2, $\delta^{ac}_1 = d_l \le d_{l'} \le \delta^{ac}_1$, so $d_{l'} = \delta^{ac}_1$. By part 2 the type of $z^{p^{l'}}$ over $B$ is not algebraic. It is not dense either, since its distance $p^{l'}\delta^{ac}_1$ is finite. The extension $B(z^{p^{l'}})/B$ is immediate, so $z^{p^{l'}}$ has a type over $B$, and this type is transcendental.

(4) If some level is transcendental, then parts 1 and 3 give $\delta^*_1 = \lim_ld_l = \delta^{ac}_1$. If $\delta^*_1 = \delta^{ac}_1$, then Theorem 9.16.18, part 4, for $D'$ gives $A(B) = h(B)$. This is the elementary direction (Remark 9.17.11). The converse is the direction from $A(U) = N(U)$ to $\delta^* = \delta^{ac}$ of Theorem 9.17.12, part 3, for $D'$.

(5) Let $c \in K^*_B$ and $b \in B$. Then $c + b \in K^*_B$, so $\nu(z - c - b) \le \delta^*_1$ and $\operatorname{dist}(z - c, B) \le \delta^*_1$. Conversely, $0 \in B$ gives $\operatorname{dist}(z - c, B) \ge \nu(z - c)$, and the supremum of $\nu(z - c)$ over $c \in K^*_B$ is $\delta^*_1$.

(6) The bound. Let $b \in B$. Then $c + b \in B^{ac}$, so Lemma 9.17.8, part 1, gives $\nu(z - c - b) < \delta^{ac}_1$. So $\operatorname{dist}(z - c, B) \le \delta^{ac}_1$. Translation by $c$ maps $B^{ac}$ onto itself, so also $\operatorname{dist}(z - c, B^{ac}) = \delta^{ac}_1$.

The equality. The distance is finite, so $z - c$ is not dense over $B$. There are three cases.

- The set $\nu(z - c - B)$ has a largest element $\nu(z - (c + b_0))$. Then $\operatorname{dist}(z - c, B) = \nu(z - (c + b_0)) < \delta^{ac}_1$, and $z - c$ has no type over $B$.
- The set has no largest element, and the type is transcendental. Then Lemma 9.6.1, part 3, gives $\operatorname{dist}(z - c, B) = \operatorname{dist}(z - c, B^{ac}) = \delta^{ac}_1$.
- The set has no largest element, and the type is algebraic. Lemma 9.16.11, part 1, gives $a \in B^{ac}$ with $\nu(z - c - a) \ge \operatorname{dist}(z - c, B)$. Since $c + a \in B^{ac}$, Lemma 9.17.8, part 1, gives $\nu(z - c - a) < \delta^{ac}_1$. So $\operatorname{dist}(z - c, B) < \delta^{ac}_1$.

So equality holds exactly in the second case.

The consequences. Let $c \in K^*_B$ with $z - c$ of transcendental type over $B$. By the equality and part 5, $\delta^{ac}_1 = \operatorname{dist}(z - c, B) \le \delta^*_1 \le \delta^{ac}_1$. So $\delta^*_1 = \delta^{ac}_1$, and part 4 gives $A(B) = h(B)$ by the elementary direction. Now let $z$ also have algebraic type over $B$, and suppose $c \in F^h$. Then $c \in B^{ac} \cap F^h = A(B) = h(B)$. For $b \in B$ we have $c + b \in h(B)$, so $\operatorname{dist}(z, h(B)) \ge \operatorname{dist}(z - c, B) = \delta^{ac}_1$. By Lemma 3.57.1, $h(B)$ lies in the completion of $B$, so $\operatorname{dist}(z, B) = \operatorname{dist}(z, h(B))$. This gives
$$\delta^{ac}_1 \le \operatorname{dist}(z, B) \le \operatorname{dist}(z, B^{ac}) = \delta^{ac}_1.$$
So $\operatorname{dist}(z, B) = \operatorname{dist}(z, B^{ac}) = \delta^{ac}_1$, and by Lemma 9.17.8, part 1, this supremum is not attained in $B^{ac}$. Lemma 9.6.1, part 2, then makes the type of $z$ over $B$ transcendental, against the hypothesis. $\square$

Part 6 applies to the regime (A) members of the shape that Section 9.34 studies.

**Example 9.39.13 (when part 6 applies).** Let $Z \in H$ with $Z^p = a_0Y + a_1$, where $a_0 \in K_0^\times$, $a_1 \in K_0$ and $Z \notin B$. This is the situation over the bases with one recurring class of Section 9.34. The element $Z$ is purely inseparable over $B$, so $Z \in B^{1/p} \subseteq K^*_B$. Let $z = \mu Z + w$ with $\mu \in K_0^\times$, and assume that $w$ has transcendental type over $B$ and that $\tau(F^\sharp) = 2$. Then $c = \mu Z$ lies in $K^*_B$ and $z - c = w$, so Proposition 9.39.12, part 6, gives $A(B) = h(B)$. The members of regime (A) built in Section 9.34 have this form with $w$ of transcendental type over $K_0$. Part 6 applies to them only when $w$ also has transcendental type over $B$. This is a condition on $w$ alone.

Status: a result of this project from the round 29 research notes, checked by the referee report on them.

This statement is not in Lean.

**Lemma 9.39.14 (the levels keep (G2)).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$, and let $l \ge 0$.

1. $(Y, z^{p^l})$ is a generalized Hahn datum with the sharp field $F_l$. Also, $F_l^h \subseteq F^h$ and $\tau(F_l) = 2$.
2. If $F^\sharp$ has (G2), then $F_l$ has (G2), with $A$ and $N$ computed inside $F_l^h$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) We have $\nu(z^{p^l}) = p^l\nu(z) > 0$. The element $z$ is algebraic over $F_l = K_0(Y, z^{p^l})$, so $Y$ and $z^{p^l}$ are algebraically independent over $K_0$. Since $F_l \subseteq F^\sharp$, the field $F_l$ is immediate over $K_0$, and $F_l^h \subseteq F^h$. For $\tau$, suppose $F_l \subseteq \operatorname{cl}(v)$ for some $v \in \mathbb{M}_\Gamma$, or $F_l \subseteq \operatorname{cl}(\emptyset)$. The closure is an algebraically closed field (Lemma 9.8.2, part 1), and $z$ is algebraic over $F_l$. So $z$ lies in the closure, and so does $F^\sharp$. This contradicts $\tau(F^\sharp) = 2$. So $\tau(F_l) = 2$.

(2) Side 1. $B^{ac} \cap F_l^h \subseteq B^{ac} \cap F^h = A(B) = h(B)$.

Side 2. Put $C = K_0(z)$, $z_l = z^{p^l}$ and $C_l = K_0(z_l)$. Let $c \in C_l^{ac} \cap F_l^h$. First, $c$ is purely inseparable over $h(C_l)$. Indeed, $c$ lies in $C^{ac} \cap F^h = A(C)$, which is $h(C)$ by (G2) for $F^\sharp$. The extension $C/C_l$ is finite and purely inseparable. The henselization of an algebraic extension is its compositum with the henselization of the base [EP], so $h(C) = C \cdot h(C_l) = h(C_l)(z)$ inside $\mathbb{M}_\Gamma$, and this field is purely inseparable over $h(C_l)$. Second, $c$ is separable over $h(C_l)$. Indeed, $c \in F_l^h$, and henselizations are separable algebraic [EP], so $c$ is separable algebraic over $F_l = C_l(Y)$. The field $F_l$ is purely transcendental over $C_l$, so $C_l$ is algebraically closed in $F_l$, and the minimal polynomial of $c$ over $C_l$ stays irreducible over $F_l$. So it is the minimal polynomial of $c$ over $F_l$, which is separable. Hence $c$ is separable over $C_l$, and so over $h(C_l)$. An element that is both separable and purely inseparable over $h(C_l)$ lies in $h(C_l)$. So $A(C_l) = h(C_l)$ inside $F_l^h$. $\square$

**Theorem 9.39.15 (level reduction).** Let $(Y, z)$ be a generalized Hahn datum with $F^\sharp$ in (O2). By Theorem 9.37.7, part 1, every field of (O2) is valued isomorphic over $K_0$ to such a field. Assume that M($F_l$) holds for some $l \ge 1$, and let $j \ge 1$ be the least index with M($F_j$).

1. $F_{j-1}$ lies in (O2), and M($F_j$) holds, where $F_j = K_0((z^{p^{j-1}})^p, Y)$. So, with the data $(x, z^{p^{j-1}}, Y)$, the field $F_{j-1}$ is a field of (O2) on which (MS1) of Question 9.27.26 at the level $q = p$ has a negative answer. By Corollary 9.29.8, part 1, this says that for each $\lambda$ with $(\star)$, M($E_\sigma$) does not imply M($F_{j-1}$), where $F_{j-1}^h/h(E_\sigma)$ is a dependent Artin-Schreier defect extension.
2. If $F^\sharp$ has (G2), then $F_{j-1}$ has (G2).
3. The same holds with the roles of $Y$ and $z$ exchanged, that is, with the levels $K_0(Y^{p^l}, z)$.

The hypothesis M($F_l$) holds, for example, when $l$ is a transcendental level: then Lemma 9.27.23 for the data $D'$, with $V = t'_2 = Y$, gives M($F'_q$) = M($F_l$) for $q = p^l$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.39.14, part 1, $F_{j-1}$ is the sharp field of a generalized Hahn datum with $\tau = 2$. By Lemma 9.39.11 it is a field of data of T5-R in both orders. M($F_{j-1}$) fails: if $j - 1 \ge 1$ by the minimality of $j$, and if $j = 1$ because $F_0 = F^\sharp$ lies in (O2) and fields of (O2) do not have M (Remark 9.19.1). So $F_{j-1}$ lies in (O2), by the description of (O2) in Lemma 9.37.4. Fields of (O) lie in cell 4 (Definition 9.10.15), and by Lemma 9.39.11, part 3, this holds for the data $(x, z^{p^{j-1}}, Y)$. These data have $\tau = 2$, so they satisfy the hypotheses of Question 9.27.26. For them $F'_p = K_0((z^{p^{j-1}})^p, Y) = F_j$, and M($F_j$) holds. So (MS1) at $q = p$ has a negative answer for these data. Since $\tau(F_{j-1}) = 2$, the field $F_{j-1}$ is not contained in $\operatorname{cl}(Y)$, so Corollary 9.29.8, part 1, applies and gives the translation.

For the example after the statement: let $z^{p^l}$ have transcendental type over $B$. The field $F^\sharp$ lies in (O2) for the data $D'$ as well (Lemma 9.39.11, part 3). Lemma 9.27.23 for $D'$ with $V = Y$ says that if $t_1'^q = z^q$ has transcendental type over $K_0(Y) = B$, then M($F'_q$) holds, and $F'_q = F_l$.

(2) This is Lemma 9.39.14, part 2.

(3) The pair $(Y^{p^l}, z)$ is a generalized Hahn datum, with the exponents $p^le_n$ increasing to $p^l\lambda \le 0$, and its sharp field $K_0(Y^{p^l}, z)$ is a subfield of $F^\sharp$ over which $Y$ is algebraic. So the proofs of Lemma 9.39.14 and of part 1 work with $D$ in place of $D'$. $\square$

**Corollary 9.39.16 (under a positive answer to (MS1)).** Assume that (MS1) at the level $p$ has a positive answer for every field of (O2), in both orders of its generators. Let $(Y, z)$ be a generalized Hahn datum with $F^\sharp$ in (O2).

1. M($K_0(Y, z^q)$) and M($K_0(Y^q, z)$) fail for every $q = p^l$.
2. For every $l$, $z^{p^l}$ has algebraic type over $B$ and $d_l < \delta^{ac}_1$, and $Y^{p^l}$ has algebraic type over $K_0(z)$ and $d'_l < \delta^{ac}_2$.
3. Assume that $F^\sharp$ has (G2). Then:
   - $(d_l)$ is nondecreasing and converges to $\delta^{ac}_1$ from below without attaining it, and the same holds for $(d'_l)$ and $\delta^{ac}_2$;
   - every $b \in B^{ac}$ with $\nu(z^q - b) \ge \operatorname{dist}(z^q, B)$ lies outside $F^h$, and so does $b^{1/q}$, for every $q = p^l$;
   - if $c \in K^*_B$ and $z - c$ has transcendental type over $B$, then $c \notin F^h$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, after a repair, which we apply: part 3 proves that $(d_l)$ converges to $\delta^{ac}_1$ from below without attaining it, not that it increases strictly. Part 3, first claim, uses the converse in Proposition 9.39.12, part 4, which no longer needs [Ax70], so the corollary does not use [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Suppose M($K_0(Y, z^q)$) for some $q = p^l$ with $l \ge 1$. Then Theorem 9.39.15 gives a field of (O2) on which (MS1) at the level $p$ has a negative answer, which is excluded. For $q = 1$, M($F^\sharp$) fails because $F^\sharp$ lies in (O2) (Remark 9.19.1). The other order is the same, by Theorem 9.39.15, part 3.

(2) Suppose that $z^{p^l}$ has transcendental type over $B$. Then Lemma 9.27.23 gives M($F_l$) (for $l = 0$, $F_0 = F^\sharp$), against part 1. The element $z^{p^l}$ is not dense over $B$, since $d_l \le \delta^{ac}_1 < \infty$, and $B(z^{p^l})/B$ is immediate. So the type of $z^{p^l}$ over $B$ is algebraic, and Proposition 9.39.12, part 2, gives $d_l < \delta^{ac}_1$. The other order is the same. This part does not use [Ax70].

(3) First claim. (G2) gives $A(B) = h(B)$. The converse in Proposition 9.39.12, part 4, gives $\delta^*_1 = \delta^{ac}_1$. Part 1 of that proposition gives that $(d_l)$ is nondecreasing with the limit $\delta^*_1 = \delta^{ac}_1$, and part 2 above gives $d_l < \delta^{ac}_1$ for every $l$. The other side is the same.

Second claim. Let $b \in B^{ac}$ with $\nu(z^q - b) \ge \operatorname{dist}(z^q, B)$, and suppose $b \in F^h$. Then $b \in A(B) = h(B)$. Since $h(B)$ lies in the completion of $B$, $\operatorname{dist}(z^q, h(B)) = \operatorname{dist}(z^q, B)$, so $b$ attains the supremum of $\nu(z^q - h(B))$. But $h(B)(z^q) \subseteq F^h$ is immediate over $h(B)$, and $z^q \notin h(B)$, so by Lemma 9.2.2, part 1, this set has no largest element. This is a contradiction. If $b^{1/q}$ lay in $F^h$, then $b^{1/q} \in A(B) = h(B)$, so $b \in h(B) \subseteq F^h$, which was just excluded. This claim does not use [Ax70].

Third claim. By part 2, $z$ has algebraic type over $B$. Proposition 9.39.12, part 6, gives the claim, without [Ax70]. $\square$

The next two results give M or a reduction for members of regime (A) that are not covered by condition (b) of Theorem 9.37.12. The first allows more centers $b$ than the Moebius images of $Y$ in that theorem.

**Theorem 9.39.17 (the exchange with a henselian generator).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$. Let $z = b + w$ with $b \in \mathbb{M}_\Gamma$, let $q = p^e$ with $e \ge 0$, and put $\gamma = b^q$. Assume:

- (H$_\gamma$) $\gamma \in h(B)$, $\gamma$ is transcendental over $K_0$, and $Y \in h(K_0(\gamma))$.

Put $F' = K_0(z, w^q)$ and $\Lambda^* = \operatorname{dist}(b, K_0)$.

1. $w^q = z^q - \gamma$ lies in $F^h$, $z$ and $w^q$ are algebraically independent over $K_0$, and $F'^h = F^h$.
2. $(x, w^q, z)$ and $(x, z, w^q)$ are data of T5-R, and $\tau(F') = 2$. M($F^\sharp$) holds if and only if M($F'$) holds.
3. M($F^\sharp$) holds if $z$ has transcendental type over $K_0(w^q)$, or if $w^q$ has transcendental type over $K_0(z)$.
4. Assume (a) $\nu(w) \ge \Lambda^*$, and (b) $\nu(b - a) < \Lambda^*$ for every $a \in K_0(w)^{ac}$. Then $\Lambda^* < \infty$, $z$ has transcendental type over $K_0(w^q)$ with $\operatorname{dist}(z, K_0(w^q)) = \Lambda^*$, and M($F^\sharp$) holds.

A sufficient condition for $Y \in h(K_0(\gamma))$, when $\gamma \in h(B)$ is transcendental over $K_0$, is that $Y$ is separable algebraic over $K_0(\gamma)$ and lies in the completion of $K_0(\gamma)$. Theorem 9.37.12 is the case $\gamma = \beta(Y)$ with $\beta$ a Moebius transformation over $K_0$, where $K_0(\gamma) = B$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, with the cited input of [Kuh-book] for the sufficient condition. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) In characteristic $p$, $w^q = (z - b)^q = z^q - \gamma$. Since $\gamma \in h(B) \subseteq F^h$, also $w^q \in F^h$. Suppose that $w^q$ is algebraic over $K_0(z)$. Then $\gamma = z^q - w^q$ is algebraic over $K_0(z)$. The field $h(K_0(\gamma))$ is algebraic over $K_0(\gamma)$, so $Y$ would be algebraic over $K_0(z)$, against Definition 9.37.1, part 3. So $z$ and $w^q$ are algebraically independent over $K_0$. The elements $z$ and $w^q$ lie in $F^h$, so $F' \subseteq F^h$. Conversely, $\gamma = z^q - w^q \in F'$, so $Y \in h(K_0(\gamma)) \subseteq h(F')$, and $z \in F'$. So $F^\sharp \subseteq h(F')$. By (H), henselizations inside $\mathbb{M}_\Gamma$ are unique, so $F^h = h(F^\sharp) \subseteq h(F') \subseteq F^h$.

(2) $F' \subseteq F^h$, so $F'$ is immediate over $K_0$ (Lemma 9.1.2), of transcendence degree $2$. Suppose that $w^q \in \operatorname{cl}(z)$. Then $\gamma = z^q - w^q \in \operatorname{cl}(z)$. By Lemma 3.57.1, $h(K_0(\gamma))$ lies in the completion of $K_0(\gamma)$. The field $\operatorname{cl}(z)$ is complete and contains $K_0(\gamma)$ (Lemma 9.8.2, part 1), so it contains $h(K_0(\gamma))$ and hence $Y$. Then $F^\sharp \subseteq \operatorname{cl}(z)$, against $\tau(F^\sharp) = 2$. So $\operatorname{dist}(w^q, K_0(z)) < \infty$ (Lemma 9.8.2, part 3), and $(x, z, w^q)$ are data of T5-R. In the same way, $z \in \operatorname{cl}(w^q)$ would give $\gamma \in \operatorname{cl}(w^q)$, then $Y \in \operatorname{cl}(w^q)$ and $F^\sharp \subseteq \operatorname{cl}(w^q)$, which is excluded. So $(x, w^q, z)$ are data of T5-R too. Lemma 9.37.4 with $s = z$, $F = K_0(z, Y)$ and $F' = K_0(z, w^q)$, which have the same henselization by part 1, gives $\tau(F') = 2$ and M($F^\sharp$) if and only if M($F'$).

(3) Let $z$ have transcendental type over $K_0(w^q)$. By Lemma 3.58.4, part 2, $z$ is a limit of a pCs in $K_0(w^q) = k(x, w^q)$ of transcendental type. Corollary 3.59.11 with $(y_1, y_2) = (w^q, z)$ gives M($F'$): the field $F'$ has rank one and residue field $k$, and $x, w^q, z$ are algebraically independent over $k$. Part 2 then gives M($F^\sharp$). The other case is the same with the pair $(z, w^q)$.

(4) This is the proof of Theorem 9.37.12, part 3, which does not use the form of $b^q$. If $\Lambda^* = \infty$, then (a) gives $w = 0$, so $z = b$ and $z^q = \gamma$ is algebraic over $B$, against Definition 9.37.1. So $\Lambda^* < \infty$. Next, $K_0(w^q)^{ac} = K_0(w)^{ac}$. Let $a$ lie in this field. Then $a - w$ lies in it too, and (b) gives $\nu(z - a) = \nu(b - (a - w)) < \Lambda^*$. By (b) for $a \in K_0$, the supremum $\Lambda^*$ of $\nu(b - K_0)$ is not attained, so there are $c_n \in K_0$ with $\nu(b - c_n)$ increasing strictly to $\Lambda^*$. By (a), $\nu(z - c_n) = \nu(b - c_n)$. So $\operatorname{dist}(z, K_0(w^q)) = \Lambda^*$, and it is not attained in $K_0(w^q)^{ac}$. Lemma 9.6.1, part 2, gives the transcendental type, and part 3 gives M($F^\sharp$).

The sufficient condition. A henselian field of rank one is separably algebraically closed in its completion [Kuh-book]. By Lemma 3.57.1, $h(K_0(\gamma))$ has the same completion as $K_0(\gamma)$. So an element of that completion that is separable algebraic over $K_0(\gamma)$ lies in $h(K_0(\gamma))$. $\square$

Theorem 9.37.12 needs $K_0(b^q) = B$, up to a Moebius transformation. Theorem 9.39.17 allows any $b^q \in h(B)$ that generates $h(B)$ over $K_0$ as a henselian field. In particular it covers centers $b$ with $K_0(b^q)$ strictly smaller than $B$, as long as $Y \in h(K_0(b^q))$. It does not cover centers that are separable over $B$ and not in $h(B)$, such as Artin-Schreier roots. Theorem 9.44.8 extends it to generators $\gamma = b^q$ that lie in $F^h$, and so covers the Artin-Schreier roots $\theta$ of Theorem 9.44.2 (Corollary 9.44.9).

**Proposition 9.39.18 (a transcendental level of the remainder).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$. Let $z = b + w$ with $b^q = \beta(Y)$, where $\beta$ is a Moebius transformation over $K_0$ and $q = p^e$ with $e \ge 1$. This is the setting of Theorem 9.37.12, without conditions (a) and (b).

1. $z^q = \beta(Y) + w^q$, and $F_e = K_0(Y, z^q) = K_0(Y, w^q)$. The type of $z^q$ over $B$ is the type of $w^q$ over $B$.
2. If $w^q$ has transcendental type over $B$, then M($F^\sharp$) holds, or $F^\sharp$ lies in (O2) and Theorem 9.39.15 gives a field of (O2) on which (MS1) at the level $p$ has a negative answer.
3. Write $w = \sum_n\alpha_nu^{\ell_n} + w'$, where the $\ell_n \in \Gamma$ increase to a real number $\Lambda_w$, the $\alpha_n \in k$ are algebraically independent over the field $k_S$ of Section 9.9 for $S = \{Y\}$, and $\nu(w') > \Lambda_w$. Then $w^q$ has transcendental type over $B$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, after a repair, which we apply: part 3 needs only $\nu(w') > \Lambda_w$, and not that the coefficients of $w'$ lie in $k_S$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) In characteristic $p$, $z^q = b^q + w^q = \beta(Y) + w^q$, and $\beta(Y) \in B$. So $K_0(Y, z^q) = K_0(Y, w^q)$. Translation by $\beta(Y)$ maps $B$ onto itself, so it keeps distances and types over $B$.

(2) If $F^\sharp$ is not in (O2), then M($F^\sharp$) holds, by the description of (O2) in Lemma 9.37.4, since $F^\sharp$ is a field of data of T5-R with $\tau = 2$ (Lemma 9.39.11). If $F^\sharp$ lies in (O2), then $z^q$ has transcendental type over $B$ by part 1, so $e$ is a transcendental level, and Theorem 9.39.15 applies with $l = e$.

(3) The $q$-th powers $\alpha_n^q$ are algebraically independent over $k_S$. We have $w^q = \sum_n\alpha_n^qu^{q\ell_n} + w'^q$ with $\nu(w'^q) > q\Lambda_w$. So the coefficient of $w^q$ at $q\ell_n$ is $\alpha_n^q$. Lemma 9.9.1, part 3, which does not use the rank of the value group (see Step 5 of the proof of Theorem 9.39.4), gives $\nu(w^q - a) < q\Lambda_w$ for every $a \in K_0(Y)^{ac} = B^{ac}$. The partial sums $s_N = \sum_{n \le N}\alpha_n^qu^{q\ell_n}$ lie in $K_0$, because $\alpha_n \in k$ and $q\ell_n \in \Gamma$, and $\nu(w^q - s_N) = q\ell_{N+1}$, which increases to $q\Lambda_w$. This gives
$$q\Lambda_w \le \operatorname{dist}(w^q, B) \le \operatorname{dist}(w^q, B^{ac}) \le q\Lambda_w,$$
and the supremum is not attained in $B^{ac}$. Lemma 9.6.1, part 2, gives the transcendental type. $\square$

Proposition 9.39.18 does not prove M. It moves the case to (MS1) at the level $p$. Compare Corollary 9.64.5: if the coefficients of $z$ below $\operatorname{dist}(z, B)$ have infinite transcendence degree over $k_Y$, then M($F^\sharp$) holds, with no decomposition of $z$ and no use of (MS1).

### Part D. Bases of irrational breadth

Remark 9.37.8 calls a base $K_0(Y)$ of *irrational breadth* if the limit $\lambda$ of the exponents of $Y$ is not in $\Gamma$. Theorem 9.37.7, part 1, shows that such bases occur for every field of (O2) with $\lambda_1 \notin \Gamma$, and the base theory of Section 9.33 does not reach them. This part extends two tools of Section 9.33 to every $\lambda$, a density lemma and a support lemma, and uses them to show that regime (A) is not empty over a base with one recurring class, under an arithmetic condition (C).

In this part $Y = \sum_{n \ge 1}c_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $\lambda$, with no bound on $\lambda$. Put $B = K_0(Y)$ and $L = h(B)$. Since $Y \in H$ and $H$ is henselian, $L \subseteq H$. The classes are the classes of $\Gamma/p\Gamma$, and a class is *recurring* if it contains $e_n$ for infinitely many $n$. By Theorem 9.37.2, part 3, $Y$ is transcendental over $K_0$, and $(Y_{\le M})$ is a pCs in $K_0$ of transcendental type with the limit $Y$ and with $\nu(Y - Y_{\le M}) = e_{M+1}$. For $f \in H$, $\operatorname{supp}(f)$ is its support, a well-ordered subset of $\Gamma$. An *accumulation point* of a set $S$ of real numbers is the limit of a sequence of pairwise distinct elements of $S$.

**Lemma 9.39.19 (density for every $\lambda$).**

1. Let $P \in K_0[X]$ be nonzero, and put $b_0 = \nu(P(Y))$. Then $\nu(P(Y_{\le M}) - P(Y)) > b_0$ for all large $M$.
2. $K_0[Y]$ is dense in $B$: for every $c \in B$ and every real $R_0$ there is $P \in K_0[X]$ with $\nu(c - P(Y)) > R_0$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) If $\deg P = 0$ there is nothing to prove. Let $d = \deg P \ge 1$, and let $P^{[j]}$ be the Hasse derivatives of $P$. Put $\Psi_M = Y - Y_{\le M}$, so $\nu(\Psi_M) = e_{M+1}$. Taylor's formula gives
$$P(Y_{\le M}) - P(Y) = \sum_{j=1}^dP^{[j]}(Y)(-\Psi_M)^j.$$
Let $J$ be the set of $j \in \{1, \dots, d\}$ with $P^{[j]}(Y) \ne 0$. It contains $d$, since $P^{[d]}$ is the leading coefficient. For $j \in J$ put $b_j = \nu(P^{[j]}(Y))$. The $j$-th term has the value $b_j + je_{M+1}$. For $j \ne j'$ in $J$ the affine functions $e \mapsto b_j + je$ and $e \mapsto b_{j'} + j'e$ have different slopes, so they agree at exactly one real number. Let $e^*$ be the largest of these finitely many crossing points that are smaller than $\lambda$, and put $e^* = -\infty$ if there is none. On the interval $(e^*, \lambda)$ no two of the functions agree, so their order is constant there, and one index $h \in J$ gives the smallest function. For large $M$, $e_{M+1}$ lies in $(e^*, \lambda)$, and then
$$\nu(P(Y_{\le M}) - P(Y)) = b_h + he_{M+1},$$
which increases strictly with $M$. The pCs $(Y_{\le M})$ has transcendental type and the limit $Y$, so $\nu(P(Y_{\le M}))$ is eventually equal to $\nu(P(Y)) = b_0$ (Lemma 3.58.3, part 3, as in the proof of Lemma 9.33.6, part 2). Suppose that $b_h + he_{M+1} < b_0$ for infinitely many $M$. For those $M$, $\nu(P(Y_{\le M})) = b_h + he_{M+1}$, which increases strictly, so $\nu(P(Y_{\le M}))$ is not eventually constant. This is a contradiction. The strictly increasing value $b_h + he_{M+1}$ equals $b_0$ for at most one $M$. So $b_h + he_{M+1} > b_0$ for all large $M$.

(2) This is the proof of Lemma 9.33.6, part 3. Let $c = A/Q$ with $A, Q \in K_0[Y]$ and $Q \ne 0$. By part 1 choose $M$ with $\nu(Q(Y_{\le M}) - Q(Y)) > \nu(Q(Y))$, and put $q_0 = Q(Y_{\le M})$. It lies in $K_0$, and $\nu(q_0) = \nu(Q(Y)) < \infty$, so $q_0 \ne 0$. Put $\rho = 1 - Q(Y)/q_0$. It lies in $K_0[Y]$, and $\nu(\rho) > 0$. Then
$$\frac1{Q(Y)} = q_0^{-1}\sum_{t \ge 0}\rho^t.$$
The truncation at $t < N$ is a polynomial in $Y$, with an error of value $N\nu(\rho) - \nu(q_0)$, which tends to infinity. Multiply by $A$. $\square$

**Lemma 9.39.20 (accumulation points of supports).** Let $P \in K_0[X]$ have degree $d \ge 0$. Every accumulation point of $\operatorname{supp}(P(Y))$ lies in the union of the sets $\Gamma + j\lambda$ for $1 \le j \le d$. In particular $\operatorname{supp}(P(Y))$ has no accumulation point if $d = 0$.

Status: a result of this project from the round 29 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Write $P = \sum_{i=0}^da_iX^i$ with $a_i \in K_0 \subseteq H$. The support of a product in $H$ lies in the sum of the supports. So $\operatorname{supp}(P(Y))$ lies in the union over $i$ of the sets
$$S_i = \{a + s_1 + \cdots + s_i : a \in \operatorname{supp}(a_i),\ s_1, \dots, s_i \in \operatorname{supp}(Y)\}.$$
An accumulation point of a finite union is an accumulation point of one of the sets. For $i = 0$, $S_0 = \operatorname{supp}(a_0)$ has no accumulation point (Lemma 9.21.18). Let $i \ge 1$, and let $\xi$ be the limit of pairwise distinct points
$$\sigma^{(m)} = a^{(m)} + e_{n_1^{(m)}} + \cdots + e_{n_i^{(m)}}$$
of $S_i$. All summands are bounded below, by $\min\operatorname{supp}(a_i)$ and by $e_1$. The sums converge, so they are bounded above, and hence every summand is bounded above too. For instance $a^{(m)} \le \xi + 1 - ie_1$ for large $m$. By Lemma 9.21.18, $a_i$ has only finitely many support points below this bound. So after passing to a subsequence, $a^{(m)} = a$ is constant. Then go through the slots $s = 1, \dots, i$ in turn. For each slot, pass to a subsequence along which $n_s^{(m)}$ is constant or tends to infinity. In the second case $e_{n_s^{(m)}}$ tends to $\lambda$. After these finitely many steps,
$$\xi = a + (\text{the sum of the constant terms } e_n) + j\lambda,$$
where $j$ is the number of slots with $n_s^{(m)} \to \infty$. If $j = 0$, the subsequence would be constant, against the choice of pairwise distinct points. So $1 \le j \le i \le d$, and since $a$ and the $e_n$ lie in $\Gamma$, $\xi \in \Gamma + j\lambda$. $\square$

One recurring class. Let all but finitely many $e_n$ lie in one class $g + p\Gamma$ with $g \in \Gamma$. Subtracting the finitely many other terms, which form an element of $K_0$, does not change $B$. So we assume that $e_n = g + pf_n$ with $f_n \in \Gamma$ for every $n > n_0$. Put
$$Z = \sum_{n > n_0}c_n^{1/p}u^{f_n} \in H, \qquad \lambda' = \frac{\lambda - g}p.$$
Then $f_n$ increases strictly to $\lambda'$, $Y - Y_{\le n_0} = u^gZ^p$, and $Z^p = u^{-g}(Y - Y_{\le n_0}) \in B$. For $\lambda = 0$ this is the element $W_{\rho_0}$ of Section 9.33 for the class $\rho_0 = g + p\Gamma$. Section 9.33 writes $Z^p = u^{g_{\rho_0}}Y$ with the exponents $-\delta_n$; the two sign conventions describe the same element. Consider the condition

- (C) for every integer $j \ge 1$, $(1 - jp)\lambda \notin g + p\Gamma$.

The bound $\lambda \le 0$ of Definition 9.37.1 is a normalization that keeps $B$ and (C). Replace $Y$ by $u^{-g'}Y$ with $g' \in \Gamma$ and $g' \ge \lambda$. This keeps $B$, and it sends $(\lambda, g)$ to $(\lambda - g', g - g')$. Since $jpg' \in p\Gamma$, the element $(1 - jp)(\lambda - g') = (1 - jp)\lambda - g' + jpg'$ lies in $(g - g') + p\Gamma$ exactly when $(1 - jp)\lambda$ lies in $g + p\Gamma$.

**Theorem 9.39.21 (regime (A) for one recurring class).** Assume one recurring class, with the notation above, and assume (C).

1. $\operatorname{dist}(Z, B) = \lambda'$, and the supremum is not attained. So $Z$ is not in the completion of $B$, and $Z \notin L$.
2. $L(Z)/L$ is a purely inseparable immediate extension of degree $p$, and it is not contained in the completion of $L$. So $L$ is not algebraically maximal.
3. Regime (A) for $B$ (Definition 9.33.39, with $\eta = Y$) is not empty.
4. Let $\lambda \le 0$. Let $\mu$ be a monomial of $K_0$ with $\nu(\mu) + f_{n_0+1} > 0$. Let $\gamma \in \Gamma$ be positive, let $N$ be an integer with $N\gamma > \nu(\mu) + \lambda'$, and let $x' \in u^{N\gamma}k[[u^\gamma]]$ be transcendental over $B(Z)$. Then $z = \mu Z + x'$ is a member of regime (A) for $B$ with $\operatorname{dist}(z, B) = \nu(\mu) + \lambda'$, and $(Y, z)$ is a generalized Hahn datum in regime (A).
5. Let $\lambda \le 0$. Every generalized Hahn datum $(Y, z)$ with $z = \mu Z + w$ and $\mu \in K_0^\times$ has $K_0(Y, z) = K_0(z, w^p)$. If it satisfies conditions (a) and (b) of Theorem 9.37.12 for $b = \mu Z$, then M($F^\sharp$) holds.

(C) holds in each of these cases, where $N$ denotes the order of $\lambda$ in $\mathbb{Q}\Gamma/\Gamma$ when $\lambda \in \mathbb{Q}\Gamma$:

- (i) $\lambda \notin \mathbb{Q}\Gamma$;
- (ii) $\lambda \in \mathbb{Q}\Gamma$ and $p$ divides $N$;
- (iii) $\lambda \in \mathbb{Q}\Gamma$, $p$ does not divide $N$, and $g \notin (1 - j_0p)\lambda + p\Gamma$, where $j_0 \ge 1$ is any integer with $j_0p \equiv 1 \pmod N$.

In case (iii) the class of $(1 - j_0p)\lambda$ modulo $p\Gamma$ does not depend on the choice of $j_0$. So (C) fails exactly in the case (iii'): $p$ does not divide $N$, and $g$ lies in the class of $(1 - j_0p)\lambda$. For $\lambda = 0$ we have $N = 1$, and the exceptional class is $p\Gamma$. So for $\lambda = 0$ condition (C) says $g \notin p\Gamma$, and the theorem recovers the nonemptiness of regime (A) of Corollary 9.33.41, part 2.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, after two wording repairs, which we apply: parts 4 and 5 need $\lambda \le 0$, which the normalization above reaches without changing $B$ or (C), and part 4 uses a positive element $\gamma$ of $\Gamma$ in place of $\gamma_1$, which may be negative. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The partial sums of $Z$ lie in $K_0$, because their coefficients lie in $k$ and their exponents lie in $\Gamma$. Their distances to $Z$ are the $f_n$, which increase to $\lambda'$. So $\operatorname{dist}(Z, B) \ge \lambda'$. Suppose that $c \in B$ has $\nu(Z - c) \ge \lambda'$. By Lemma 9.39.19, part 2, choose $P \in K_0[X]$ with $\nu(c - P(Y)) > \lambda'$. Then $\nu(Z - P(Y)) \ge \lambda'$, so $Z$ and $P(Y)$ have the same coefficient at every exponent smaller than $\lambda'$. The support of $Z$ is $\{f_n : n > n_0\}$, which lies below $\lambda'$ and accumulates at $\lambda'$. So $\lambda'$ is an accumulation point of $\operatorname{supp}(P(Y))$. By Lemma 9.39.20, $\deg P \ge 1$ and $\lambda' \in \Gamma + j\lambda$ for some $j \ge 1$. Then $\lambda - g = p\lambda' \in p\Gamma + jp\lambda$, that is, $(1 - jp)\lambda \in g + p\Gamma$. This contradicts (C). So $\nu(Z - c) < \lambda'$ for every $c \in B$, and $\operatorname{dist}(Z, B) = \lambda'$ is not attained. A finite distance means that $Z$ is not in the completion of $B$. The field $L$ lies in that completion (Lemma 3.57.1), so $Z \notin L$.

(2) $Z^p \in B \subseteq L$ and $Z \notin L$, so $X^p - Z^p$ is irreducible over $L$, and $L(Z)/L$ is purely inseparable of degree $p$. The field $L(Z)$ lies in $H$, and every field between $K_0$ and $H$ has the value group $\Gamma$ and the residue field $k$, so $L(Z)/L$ is immediate. The completions of $L$ and $B$ agree, so by part 1, $Z$ is not in the completion of $L$. A proper immediate algebraic extension shows that $L$ is not algebraically maximal.

(3) The element $Y$ lies in $H$ and is transcendental over $K_0$. Proposition 9.33.40 with $\eta = Y$, direction (3) to (1), applies to the purely inseparable immediate extension $L(Z)$, which is not in the completion of $L$, by the last sentence of that proposition.

(4) We check the member directly. The element $x'$ exists by the paragraph after Proposition 9.33.40, with $u^\gamma$ in place of $u^{g_1}$, since $B(Z)$ has finite transcendence degree over $k$. The element $z$ is transcendental over $B$, since otherwise $x' = z - \mu Z$ would be algebraic over $B(Z)$. Its value is $\nu(z) = \nu(\mu) + f_{n_0+1} > 0$, because $\nu(x') \ge N\gamma > \nu(\mu) + \lambda' > \nu(\mu) + f_{n_0+1}$. By part 1, $\nu(\mu Z - c) < \nu(\mu) + \lambda'$ for every $c \in B$, with values that come arbitrarily close to $\nu(\mu) + \lambda'$. Since $\nu(x') > \nu(\mu) + \lambda'$, we get $\nu(z - c) = \nu(\mu Z - c)$ for every $c \in B$. So $\operatorname{dist}(z, B) = \nu(\mu) + \lambda' < \infty$, it is not attained, and $z$ is not dense over $B$. The partial sums $c'_n$ of $\mu Z$ form a pCs in $K_0$ with the limits $\mu Z$ and $z$ and with values cofinal in $\nu(z - B)$. If $z$ had transcendental type over $B$, this pCs would be of transcendental type by Lemma 3.58.4, part 2, and its limit $\mu Z$ would be transcendental over $B$ by Lemma 3.58.4, part 3. But $(\mu Z)^p \in B$. The field $B(z) \subseteq H$ is immediate over $B$, so the type of $z$ over $B$ is algebraic. So $z$ is a member of regime (A) for $B$. Finally $K_0(Y, z) \subseteq H$ is immediate over $K_0$, $Y$ and $z$ are algebraically independent over $K_0$, $\nu(z) > 0$ and $\lambda \le 0$. So $(Y, z)$ is a generalized Hahn datum, and it is in regime (A).

(5) The element $b = \mu Z$ lies in $B^{ac}$, and $b^p = \mu^pu^{-g}(Y - Y_{\le n_0}) = \beta(Y)$, where $\beta(X) = \mu^pu^{-g}X - \mu^pu^{-g}Y_{\le n_0}$ is an affine map over $K_0$ with a nonzero leading coefficient, so a Moebius transformation. Theorem 9.37.12, parts 1 to 3, with $q = p$ gives both claims. That theorem has no hypothesis on $\tau$.

The case list. Fix $j \ge 1$. (i) If $\lambda \notin \mathbb{Q}\Gamma$, then $(1 - jp)\lambda \notin \mathbb{Q}\Gamma$, since $1 - jp \ne 0$. So it is not in $g + p\Gamma$. (ii) The element $(1 - jp)\lambda$ lies in $\Gamma$ if and only if $N$ divides $1 - jp$. Since $p$ divides $N$ and $p$ does not divide $1 - jp$, this never happens. So $(1 - jp)\lambda \notin \Gamma$, and it is not in $g + p\Gamma$. (iii) If $N$ does not divide $1 - jp$, the argument of (ii) applies. If $N$ divides $1 - jp$, then $j = j_0 + tN$ for some integer $t$, because the solutions of $jp \equiv 1 \pmod N$ form one class modulo $N$. Then
$$(1 - jp)\lambda = (1 - j_0p)\lambda - tp(N\lambda),$$
and $N\lambda \in \Gamma$. So the class of $(1 - jp)\lambda$ modulo $p\Gamma$ is the class of $(1 - j_0p)\lambda$, and $g$ does not lie in it. The same computation shows that this class does not depend on $j_0$, and that (C) fails in case (iii'). For $\lambda = 0$, $N = 1$ and the class is that of $0$. $\square$

Section 9.41 proves the theorem in the exceptional case (iii') as well (Theorem 9.41.16). Several recurring classes with irrational breadth are not treated here. For them the natural candidates $W_\rho$ are $p$-th roots of partial series of $Y$, and it is not known whether they are algebraic over $B$.

We close with an explicit member of regime (A) over a base of irrational breadth.

**Example 9.39.22 (a member of regime (A) with $\lambda = -\frac12$).** Let $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $x_1 = u$ and $x_2 = u^{\sqrt2}$, so $K_0 = k(u, u^{\sqrt2})$. Put $\delta = 17 - 12\sqrt2 = (\sqrt2 - 1)^4$, so $0 < \delta < 1$. Write $(17 + 12\sqrt2)^n = A_n + B_n\sqrt2$ with integers $A_n, B_n$. Then $\delta^n = A_n - B_n\sqrt2$, because $\delta$ is the conjugate of $17 + 12\sqrt2$. Since $17 + 12\sqrt2 \equiv 1$ modulo $4\mathbb{Z}[\sqrt2]$, we get $A_n \equiv 1$ and $B_n \equiv 0$ modulo $4$. Put
$$e_n = -\frac{1 + \delta^n}2 = -\frac{1 + A_n}2 + \frac{B_n}2\sqrt2, \qquad Y = \sum_{n \ge 1}u^{e_n}.$$

1. The number $(1 + A_n)/2$ is an odd integer and $B_n/2$ is an even integer. So $e_n \in \Gamma$, and $e_n \in 1 + 2\Gamma$. All $e_n$ lie in the one class $g + 2\Gamma$ with $g = 1$, and $n_0 = 0$. The first terms are $e_1 = -9 + 6\sqrt2$ and $e_2 = -289 + 204\sqrt2$.
2. The sequence $(e_n)$ increases strictly to $\lambda = -\frac12$, which is not in $\Gamma$. So $B = K_0(Y)$ has irrational breadth, and $\lambda \le 0$.
3. The order of $\lambda$ in $\mathbb{Q}\Gamma/\Gamma$ is $N = 2$, and $p = 2$ divides $N$. So this is case (ii), and (C) holds. Directly: $(1 - 2j)\lambda = j - \frac12 \notin \Gamma$.
4. $f_n = (e_n - 1)/2 = -(3 + \delta^n)/4$ lies in $\Gamma$ and increases strictly to $\lambda' = -\frac34$, and $Z = \sum_nu^{f_n}$ satisfies $Z^2 = u^{-1}Y$. By Theorem 9.39.21, parts 1 and 2, $\operatorname{dist}(Z, B) = -\frac34$ is not attained, and $h(B)$ is not algebraically maximal.
5. Take $\mu = u$. Then $\nu(\mu) + f_1 = 1 + (-5 + 3\sqrt2) = -4 + 3\sqrt2 > 0$. Take $\gamma = 1$ and $N = 1$, so $N\gamma = 1 > \nu(\mu) + \lambda' = \frac14$, and let $x' \in uk[[u]]$ be transcendental over $B(Z)$. By Theorem 9.39.21, part 4, $z = uZ + x'$ is a member of regime (A) for $B$ with $\operatorname{dist}(z, B) = \frac14$, and $(Y, z)$ is a generalized Hahn datum in regime (A), with $\nu(z) = -4 + 3\sqrt2$.
6. For the decomposition $z = uZ + x'$ of Theorem 9.37.12, $\Lambda^* = \operatorname{dist}(uZ, K_0) = \frac14$: the partial sums of $uZ$ lie in $K_0$ with values $1 + f_{n+1}$ that increase to $\frac14$, and $\operatorname{dist}(uZ, K_0) \le \operatorname{dist}(uZ, B) = 1 + \lambda' = \frac14$. Condition (a) holds, since $\nu(x') \ge 1$. We do not check condition (b), and we do not compute $\tau(F^\sharp)$. Corollary 9.51.12 shows that $\tau(F^\sharp) = 1$ and that M holds.

Status: a result of this project from the round 29 research notes, checked by the referee report on them, for Theorem 9.39.21, which the example applies. The example itself is new in this section. Its claims follow from that theorem and from the arithmetic above, and no referee has checked it.

This statement is not in Lean.

The base of Example 9.39.22 is not covered by Section 9.33, whose exponents increase to $0$, nor by the results on bases with $\lambda \in \Gamma$. By Theorem 9.37.7, part 1, a field of (O2) with $\lambda_1 \notin \Gamma$ always leads to such bases.

### What stays open

1. The property (G2) of Proposition 9.37.10: does some generalized Hahn datum with $F^\sharp$ in (O2) have (G2)? Part C reduces side 1 to the Frobenius levels and to (MS1), but it does not decide (G2).
2. Case B for $p \ge 3$ (Remark 9.33.34). It is now the only missing piece of Corollary 9.33.54 for $p \ge 3$. Section 9.41 settles it under (H0) and (H2) (Theorem 9.41.4), and Corollary 9.33.54 then holds for every $p$ (Corollary 9.41.5).
3. The bases with $0 \in R$ and $|R| \ge 2$ (Remark 9.33.35). Proposition 9.39.7 reduces them to regime (A), but neither the divisibility argument of Theorem 9.37.16 nor the support argument of Theorem 9.39.21 applies, because $Y_0$ is a partial sum of $Y$ and not a function of $Y$. Section 9.41 proves the inseparable half for $|R| \ge 3$, and for $|R| = 2$ under a hypothesis on $W_0$ (Theorem 9.41.13). This hypothesis is necessary (Proposition 9.57.3), and it holds under the condition (GEN) on the coefficients (Proposition 9.57.4). Under (GEN), $L$ is algebraically maximal (Corollary 9.57.5), and Theorem 9.57.7 gives bases with $0 \in R$ where it is not.
4. The bases with $R = \{0\}$ without (NR). By Theorem 9.37.16, (NR) holds for every base with $R = \{0\}$ in the Setting of Section 9.33, so this case is empty there (Remark 9.41.15). This section adds nothing to it.
5. The bases without (SEP). Under (H0) and (H2) Section 9.41 proves the inseparable half, and it reduces the Artin-Schreier half to one condition (Proposition 9.41.14). Under the condition (GEN) on the coefficients the condition holds, and $L$ is algebraically maximal (Theorem 9.57.2 and Corollary 9.57.5).
6. The cell of $F^\flat$ in regime (A). By Remark 9.39.10, cell 4 forces $z$ to have algebraic type over $K_0(Y + z)$. For the fields of Proposition 9.37.13 with $\tau(F^\sharp) = 2$ the cell is open, and a cell 4 answer would answer Question 9.8.26. Section 9.61 puts the members listed in Corollaries 9.61.4 and 9.61.12 in cell 3; the open case is described in Corollary 9.61.15.
7. Bases of irrational breadth with several recurring classes. Their algebraic maximality and their regime (A) are open. Section 9.41 settles the exceptional case (iii') of Theorem 9.39.21 (Theorem 9.41.16). Section 9.57 computes the distances of the series $W_\rho$ (Proposition 9.57.14) and proves the inseparable half in $Y$-degree at most $1$ when $\lambda \notin \mathbb{Q}\Gamma$ (Theorem 9.57.15).
8. (MS1) of Question 9.27.26 at the level $p$ on (O2). By Theorem 9.39.15 a negative answer on (O2) follows from M at one Frobenius level of a field of (O2).
9. FIN at both bases on (O2), and statement (b) of Corollary 9.19.6.
10. M on (O2), and Target T5.

### Exercises

1. In Example 9.39.22, show that $A_n \equiv 1$ and $B_n \equiv 0$ modulo $4$, and that $e_n \in 1 + 2\Gamma$. *Hint:* $17 + 12\sqrt2 = 1 + 4(4 + 3\sqrt2)$, and $(1 + 4\alpha)^n \equiv 1$ modulo $4\mathbb{Z}[\sqrt2]$.
2. In Example 9.39.22, show directly that $-\frac34 \notin \Gamma \cup (\Gamma + \frac12)$. Use Lemma 9.39.20 to conclude that $\operatorname{dist}(Z, B) = -\frac34$ without the case list for (C). *Hint:* $\Gamma + j\lambda$ is $\Gamma$ for even $j$ and $\Gamma + \frac12$ for odd $j$, and $a + b\sqrt2 \in \mathbb{Q}$ forces $b = 0$.
3. Let $L = K_0(t_2, z)$. Show that $\zeta \in L$, so that the upper bound of Lemma 9.39.5, part 1, fails for $\Lambda = \infty$ without the assumption $z \notin L^{ac}$. *Hint:* $\zeta = \varphi(z)$.
4. Let $p = 3$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\lambda = -\frac12$. Show that $N = 2$, that $j_0 = 1$ is allowed in case (iii), and that (C) fails exactly for $g \in 1 + 3\Gamma$. *Hint:* $(1 - 3j)\lambda = (3j - 1)/2$, which lies in $\Gamma$ only for odd $j$, and then it is congruent to $1$ modulo $3$.
5. Let $(Y, z)$ be a generalized Hahn datum and $l \ge 0$. Show that $(Y, z^{p^l})$ and $(Y^{p^l}, z)$ are generalized Hahn data. *Hint:* $z$ is algebraic over $K_0(Y, z^{p^l})$, and the exponents of $Y^{p^l}$ are $p^le_n$.
6. Let $a \in \mathbb{M}_\Gamma$ with $\nu(a) > 0$. Show that $\nu(\varphi(a)) = \nu(a)$, and that $\nu(\varphi(a)) = p\nu(a)$ if $\nu(a) < 0$. *Hint:* $\varphi(a) = a(a^{p-1} - 1)$.
7. In Theorem 9.39.21, part 1, explain why $\deg P \ge 1$. *Hint:* a constant $P$ gives an element of $K_0$, whose support has no accumulation point (Lemma 9.21.18).

### What this section does not prove

1. It does not prove that (O2) is empty, and it does not find a field of (O2). Theorem 9.39.6 adds nothing for fields with $\tau = 2$ beyond Theorem 9.37.7, part 3, and every field of (O2) has $\tau = 2$.
2. It does not prove (G2) or its negation for any field of (O2), and it does not prove FIN or statement (b) of Corollary 9.19.6.
3. It does not answer (MS1). Theorem 9.39.15 and Corollary 9.39.16 are conditional on M at a level or on a positive answer to (MS1).
4. It does not settle Case B, so it does not prove Corollary 9.33.54 for $p \ge 3$. Section 9.41 does both (Theorem 9.41.4 and Corollary 9.41.5).
5. It does not decide the cell of $F^\flat$ in regime (A), and it does not answer Question 9.8.26.
6. It does not treat the exceptional case (iii') or several recurring classes for bases of irrational breadth, and it does not prove M for the member of Example 9.39.22. Corollary 9.51.12 proves M and $\tau = 1$ for it. Section 9.41 treats the case (iii') (Theorem 9.41.16).

### The next step

The base side and the field side now separate cleanly. On the field side, outside regime (A) everything is known in every characteristic, so the work is in regime (A). Three steps are in order. First, decide the type of $z$ over $K_0(Y + z)$ for the fields of Proposition 9.37.13. By Remark 9.39.10 a transcendental type puts $F^\flat$ in cell 3. Second, test (MS1) at the level $p$ on the members of regime (A) of Section 9.34 and of Example 9.39.22, in the form of Theorem 9.39.15: is some Frobenius level transcendental? Third, on the base side, attack Case B for $p \ge 3$, which by Corollary 9.39.8, part 3, is all that stands between the bases of Theorem 9.33.37 and the absence of (O2) over them. Section 9.41 takes this third step (Theorem 9.41.4 and Corollary 9.41.5).

### Status

- Lemmas 9.39.1 and 9.39.2, Proposition 9.39.3, Theorem 9.39.4, Lemma 9.39.5, Theorem 9.39.6, Proposition 9.39.7, Corollary 9.39.8, Remarks 9.39.9 and 9.39.10, Lemma 9.39.11, Proposition 9.39.12, Example 9.39.13, Lemma 9.39.14, Theorem 9.39.15, Corollary 9.39.16, Theorem 9.39.17, Proposition 9.39.18, Lemmas 9.39.19 and 9.39.20 and Theorem 9.39.21 are results of this project from the round 29 research notes, checked by the referee report on them. We apply all of its repairs: the transfer lemma at $\Lambda = \infty$, the wording of Remark 9.39.9, the convergence wording and the [Ax70] marking in Corollary 9.39.16, the superfluous hypothesis in Proposition 9.39.18, and the normalization and the positive exponent in Theorem 9.39.21.
- Example 9.39.22 is new in this section. It applies Theorem 9.39.21 and has not been checked by a referee.
- No statement of this section uses [Ax70]. Proposition 9.39.12, part 4 (the converse), and Corollary 9.39.16, part 3 (first claim), were relative to [Ax70] through Theorem 9.17.12, part 3, which now has a proof without [Ax70].
- The notes include a script that checks the identity $X^p - X = \prod_{i \in \mathbb{F}_p}(X - i)$ for small $p$, and the referee report a script that checks the case list for (C) on random cases. Both facts are proved in the text, and no proof rests on a script.
- The notes contain heuristic and open remarks on the exceptional case (iii'), on a summary of the members of regime (A) where condition (b) fails, and on separable centers. This section does not state them as results. Section 9.41 settles the case (iii') (Theorem 9.41.16).
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section shows that Part G of Section 9.33 never needed $p = 2$. Two places used it: the identity $Y_1 + z_1 = t_2$ in the perturbation step, and the factorization of $\varphi(z) - \varphi(a)$ in the transfer to $t_1$. A change of sign and the factorization of $X^p - X$ over $\mathbb{F}_p$ remove both. The rest of the argument uses only that the exponents of $Y$ stay below $0$ and that $K_0(Y, z)$ is immediate. So outside regime (A) the flat field of every generalized Hahn datum lies in cell 3 and has M, in every characteristic. For the class (O2) itself this is not new, since $\tau = 2$ there and Section 9.37 had already treated that case. The Frobenius levels of Part C put the remaining question on side 1 of (G2) next to the inseparable descent (MS1) of Section 9.27. The support argument of Part D is a version of the accumulation point method of Sections 9.21 and 9.33 for exponents with an irrational limit. A referee of the project checked the notes and asked for the repairs that are in this text.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used it through Theorem 9.17.12, part 3, in the converse of Proposition 9.39.12, part 4, and in Corollary 9.39.16, part 3, first claim. That theorem now has a proof without it.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the conjugacy of extensions of a valuation to an algebraic closure, in Step 4 of Theorem 9.39.4; the henselization of an algebraic extension is its compositum with the henselization of the base, and henselizations are separable algebraic, in Lemma 9.39.14.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the facts (K3) and (K4) on pseudo Cauchy sequences, in Theorem 9.39.4 and Proposition 9.39.7; the algebraic closedness of $\mathbb{M}_+$ and of the fields $k'((u^{\mathbb{Q}\Gamma}))$, in Theorem 9.39.4.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a henselian field of rank one is separably algebraically closed in its completion, in Theorem 9.39.17.
