---
title: "The excluded case"
nodes: [SG00000010]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## The excluded case

Theorem 6.6.10 computes the level $0$ of the step $(E', w)$ over the base $E' = k(u, v, t)$ for all admissible data with $(p + 1)g_1 \ne pg_2$. The hypothesis is there for a reason. If $(p + 1)g_1 = pg_2$, the two series of $Y$ that carry the accumulation point $a_1$ cancel, the distance $\lambda'_0$ moves up, and the element $c$ of Step 4 no longer approximates $w$. Remark 6.6.14 found the new distance $\lambda'_0 = a_J$ for all data, but it left open the letter of the level $0$ and the question whether $(E', w)$ is a witness of $\mathcal{D}_3$ (Problem 6.6.17). This section answers both questions. The answer has a new feature: the letter of the level $0$ is $\mathrm{H}$. So the excluded case gives the first explicit steps of letter $\mathrm{H}$ in this chapter.

The section has two parts. The first part is a general lemma on steps (Lemma 6.8.1). If the distance of the perfection tower stays constant for $r$ levels and then jumps, the last of these levels has the letter $\mathrm{D}$ and the levels before it have the letter $\mathrm{H}$. A consequence is a rule for perfection words: after $\mathrm{H}$ comes $\mathrm{H}$, $\mathrm{D}$ or $\mathrm{I}$ (Corollary 6.8.2). The second part computes the distances of $(E', w)$ up to the first jump. Let $J \ge 1$ be the first block of $Y$ that does not cancel (Definition 6.8.3). Theorem 6.8.7 shows $\lambda'_0 = \dots = \lambda'_{J-1} = a_J < \lambda'_J$, with an explicit element $c_J$ of $E'^{1/p^J}$. So the word of $(E', w)$ begins with $\mathrm{H}^{J-1}\mathrm{D}$, and $(E', w)$ is not a witness of $\mathcal{D}_3$. Corollary 6.8.8 extends this to every generator of $F$ over $E'$. This solves Problem 6.6.17. Theorem 6.6.10 stays true as stated. Only its extension to the excluded case fails (Remark 6.8.9). Every $J \ge 1$ occurs (Proposition 6.8.10), and Example 6.8.11 gives the case $J = 2$, $p = 2$ with exact values.

### Setting

We keep the Setting and the data of Section 6.6: $k = \bar{\mathbb{F}}_p$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $H = k((x^\Gamma))$, $H_i = H^{1/p^i} = k((x^{p^{-i}\Gamma}))$, the algebraic closure $\Omega$ of $H$, $L = k(u, v)$ and $\alpha = \sqrt3$. The data are admissible in the sense of Definition 6.6.1, with no condition on $g_1$ and $g_2$, and $\eta$, $w = \eta^p$, $\xi_j$, $\eta_j$, $s$, $\zeta$, $t$, $\tau = t - \eta$, $E' = L(t)$, $F = E'(w)$ and $e_0 = pg_1 + \gamma_0$ are as there. We use the facts (F1) to (F5) of Lemma 6.6.2, the support lemma 6.6.3, the Taylor isometry 6.6.7 with its map $\Phi : L(\eta) \to E'$ for $\tau' = \tau$, and Corollary 6.6.9. Put

$$q = t^p - x^{pg_1}t + x^{e_0}, \qquad Y = \tau^p - \eta_1^p - x^{pg_1}\tau.$$

Step 4 of the proof of Theorem 6.6.10 gives $w = q - Y$, and Step 1 gives $\operatorname{supp}(Y) \subseteq \Gamma$. These two facts do not use the hypothesis $(p + 1)g_1 \ne pg_2$. For $i \ge 0$ the levels and the distances of the step $(E', w)$ of $(F, \nu)$ are $E'_i = E'^{1/p^i}$ and $\lambda'_i = \sup\nu(w - E'_i)$. We write $\ell'_i$ for the letter of the level $i$ and $d'_i$ for its degree when the approximation type there is algebraic. The degrees $d_j$ of a general step in Lemma 6.8.1 are the least degrees of Lemma 6.1.2; they have nothing to do with the numbers $d_j = pg_{j+1} - g_j$ of Definition 6.6.1, which this section does not use.

### Constant distances, then a jump

In this subsection $(E, t)$ is any step of a pair $(F, \nu) \in \mathcal{C}(m, k)$, with the levels $E_j$, $K_j = h(E_j)$, the distances $\lambda_j$, the letters $\ell_j$ and the degrees $d_j$ of Section 6.3. By Lemma 6.3.1, part 4, each $(E_j, t)$ is a step of $(FE_j, \nu)$, and $\Omega_{FE_j} = \Omega_F$, so Lemma 6.1.2 applies at each level.

Theorem 6.3.2 says what happens after a letter $\mathrm{D}$ or $\mathrm{I}$, and it says nothing on the letter $\mathrm{H}$. The next lemma reads the letters off the distances. It is the tool that turns a computation of distances into a statement on letters.

**Lemma 6.8.1 (constant distances, then a jump).** Let $j \ge 0$ and $r \ge 1$, and assume $\lambda_j = \lambda_{j+1} = \dots = \lambda_{j+r-1} < \lambda_{j+r}$, where the last value may be $\infty$.

1. For $0 \le i \le r - 1$ the approximation type at the level $j + i$ is algebraic, and $d_{j+i} = p^{b_i}$ with $1 \le b_i \le r - i$.
2. $\ell_{j+r-1} = \mathrm{D}$ and $d_{j+r-1} = p$.
3. For $0 \le i \le r - 2$, $\ell_{j+i} = \mathrm{H}$, so $b_i \ge 2$.
4. $d_j \ge d_{j+1} \ge \dots \ge d_{j+r-1}$. So $b_{r-2} = 2$ when $r \ge 2$, and $d_j = p^2$ when $r = 2$.

Status: proved here, given Lemmas 6.1.2 and 6.3.1 and Theorem 6.3.2. It holds for each step of each pair of $\mathcal{C}(m, k)$, for each $m \ge 2$.

Lean: not in Lean.

*Proof.* Put $\lambda = \lambda_j$. Then $\lambda < \infty$, and since $\lambda_{j+r} > \lambda$ there is $e \in E_{j+r}$ with $\nu(t - e) > \lambda$.

(1) Let $0 \le i \le r - 1$. Then $e^{p^{r-i}} \in E_{j+i}$, so $e$ is algebraic over $E_{j+i}$ and $[K_{j+i}(e) : K_{j+i}] \le p^{r-i}$. Also $\nu(t - e) > \lambda = \lambda_{j+i}$. By Lemma 6.1.2, part 4, the type at the level $j + i$ is algebraic. By Lemma 6.1.2, part 3, $e$ is a limit there and $d_{j+i} \le [K_{j+i}(e) : K_{j+i}] \le p^{r-i}$. By Lemma 6.1.2, part 2, $d_{j+i} = p^{b_i}$ with $b_i \ge 1$.

(2) By part 1, $d_{j+r-1} = p$. The type is algebraic and $\lambda < \infty$, so $\ell_{j+r-1} \in \{\mathrm{D}, \mathrm{I}\}$ by Definition 6.1.3. Since $\lambda_{j+r} > \lambda_{j+r-1}$, Theorem 6.3.2, part 1, gives $\ell_{j+r-1} = \mathrm{D}$.

(3) Let $0 \le i \le r - 2$. The type is algebraic and $\lambda_{j+i} < \infty$, so $\ell_{j+i} \in \{\mathrm{H}, \mathrm{D}, \mathrm{I}\}$. Assume $d_{j+i} = p$. Then $\ell_{j+i} \in \{\mathrm{D}, \mathrm{I}\}$, and since $\lambda_{j+i+1} = \lambda_{j+i}$, Theorem 6.3.2, part 1, gives $\ell_{j+i} = \mathrm{I}$. By Theorem 6.3.2, part 2, $\lambda_{j+r} = \lambda_{j+i}$, which is false. So $d_{j+i} \ge p^2$, and $\ell_{j+i} = \mathrm{H}$.

(4) Let $0 \le i \le r - 2$. By Lemma 6.1.2, part 3, there is $y \in \Omega_F$, algebraic over $K_{j+i}$, with $\nu(t - y) \ge \lambda$ and $[K_{j+i}(y) : K_{j+i}] = d_{j+i}$. Since $\lambda_{j+i+1} = \lambda$, the element $y$ is a limit at the level $j + i + 1$ too. Both $K_{j+i}$ and $K_{j+i+1}$ are henselizations inside $\Omega_F$ for the fixed extension of $\nu$, so $K_{j+i} \subseteq K_{j+i+1}$. So $d_{j+i+1} \le [K_{j+i+1}(y) : K_{j+i+1}] \le [K_{j+i}(y) : K_{j+i}] = d_{j+i}$. For $r \ge 2$, parts 1 and 3 give $2 \le b_{r-2} \le r - (r - 2) = 2$. $\square$

For $r = 1$ the lemma is the forward direction of Theorem 6.3.2, part 1, together with the degree $p$.

**Corollary 6.8.2 (the grammar of the perfection word).** Let $\ell_j = \mathrm{H}$. Then $\lambda_{j+1} = \lambda_j$, the approximation type at the level $j + 1$ is algebraic with $d_{j+1} \le d_j$, and $\ell_{j+1} \in \{\mathrm{H}, \mathrm{D}, \mathrm{I}\}$. So a letter $\mathrm{X}$ or $\mathrm{C}$ never comes directly after $\mathrm{H}$, and by Theorem 6.3.2, parts 2 to 4, it never comes after $\mathrm{I}$. In a perfection word, the first letter $\mathrm{X}$ or $\mathrm{C}$, if there is one, is at the level $0$ or comes directly after a letter $\mathrm{D}$.

Status: proved here, given Lemma 6.8.1, Lemma 6.1.2 and Theorem 6.3.2.

Lean: not in Lean.

*Proof.* The sequence $(\lambda_j)$ is nondecreasing. If $\lambda_{j+1} > \lambda_j$, Lemma 6.8.1 with $r = 1$ gives $\ell_j = \mathrm{D}$, which is false. So $\lambda_{j+1} = \lambda_j$, and $\lambda_j < \infty$ since $\ell_j \ne \mathrm{C}$. A limit $y$ of degree $d_j$ at the level $j$ is a limit at the level $j + 1$. So the type there is algebraic by Lemma 6.1.2, part 4, and $d_{j+1} \le d_j$ as in the proof of Lemma 6.8.1, part 4. An algebraic type with a finite distance has the letter $\mathrm{H}$, $\mathrm{D}$ or $\mathrm{I}$. For the last claim, let $\ell_j \in \{\mathrm{X}, \mathrm{C}\}$ with $j \ge 1$ be the first such letter. Then $\ell_{j-1} \notin \{\mathrm{X}, \mathrm{C}\}$, $\ell_{j-1} \ne \mathrm{H}$ by the first part, and $\ell_{j-1} \ne \mathrm{I}$ by Theorem 6.3.2, part 2. So $\ell_{j-1} = \mathrm{D}$. $\square$

The corollary fills part of the gap that Section 6.3 leaves on the letter $\mathrm{H}$: it says what can come after $\mathrm{H}$. It does not say what can come after $\mathrm{D}$. Whether $\mathrm{H}$ can follow $\mathrm{D}$ is Gap 4 of the plan of target G6 (Problem 6.8.16). Section 6.9 shows that it can, at finite levels (Theorem 6.9.14).

### The blocks and the index J

Corollary 6.6.9 writes $Y$ as a sum of series. We group them in pairs.

**Definition 6.8.3 (the blocks).** For $l \ge 1$ put $Q_l = \eta_{l+1}^p - x^{pg_1}\eta_l$,

$$A_l = pg_{l+1} + \alpha/p^l, \qquad B_l = pg_1 + g_l + \alpha/p^l,$$

and $Y_5 = \zeta^p + \psi^p - x^{pg_1}(\zeta + \psi)$. The block $l$ *cancels* if $pg_{l+1} = pg_1 + g_l$. Let $J \ge 1$ be the least $l$ such that the block $l$ does not cancel (it exists by Lemma 6.8.4, part 1), and put

$$a_J = \min(A_J, B_J), \qquad N_J = \min\big(\max(A_J, B_J), A_{J+1}, B_{J+1}\big), \qquad V_J = a_J + (\nu(\tau) - \alpha)/p^J.$$

We are in *case B* if $B_J < A_J$, and in *case A* if $A_J < B_J$. Put $\theta_J = pg_1 + g_J$ in case B and $\theta_J = pg_{J+1}$ in case A. Then $a_J = \theta_J + \alpha/p^J$ and $V_J = \theta_J + \nu(\tau)/p^J$.

Status: a definition. The number $a_J$ is the one of Remark 6.6.14. For $J = 1$, $N_1$ is the number $a_2$ of Step 4 of the proof of Theorem 6.6.10. We write $N_J$ to avoid a clash with $a_J$ for $J = 2$.

Lean: not in Lean.

The supports of $\eta_j^p$ and $x^{pg_1}\eta_j$ lie in the ordered disjoint intervals $pI_j$ and $pg_1 + I_j$ of (F2), so the family of these series is summable, and

$$Y = \sum_{l \ge 1}Q_l + Y_5$$

by Corollary 6.6.9, part 2. The support of $\eta_{l+1}^p$ has the single accumulation point $A_l$, and the support of $x^{pg_1}\eta_l$ has the single accumulation point $B_l$. The block $l$ cancels if and only if $A_l = B_l$. Then $Q_l = -x^{pg_{l+1} + \gamma_l/p^l}$ is one monomial, by the computation of (F4). The block $1$ cancels if and only if $(p + 1)g_1 = pg_2$. So $J = 1$ is the case of Theorem 6.6.10, with $a_1$ as in Definition 6.6.1, and the excluded case is the case $J \ge 2$.

For $g \ne 0$ in $\Gamma$ let $v_p(g)$ be the largest $e \ge 0$ with $g \in p^e\Gamma$. It exists since $\Gamma \cong \mathbb{Z}^2$.

**Lemma 6.8.4 (the accumulation points of $Y$).**

1. $J$ exists, and $J \le 1 + v_p(g_1)$.
2. The numbers $A_l$ and $B_l$ increase strictly with $l$. Also $pg_\infty > A_l$ and $pg_1 + g_\infty > B_l$ for each $l$, and the accumulation points $p\beta$ and $pg_1 + \beta$ of $\operatorname{supp}(Y_5)$ are larger than $pg_1 + g_\infty$.
3. $a_J$ is an accumulation point of $\operatorname{supp}(Y)$, each other accumulation point of $\operatorname{supp}(Y)$ is at least $N_J$, and $N_J > a_J$.
4. $\lambda'_0 = a_J$, the supremum is not attained, and $a_J \notin \mathbb{Q}\Gamma$.

Status: proved here. Part 4 is Remark 6.6.14. Parts 1 and 3 are written out in more detail than in that remark.

Lean: not in Lean.

*Proof.* (1) Assume that the blocks $1, \dots, J - 1$ cancel. Then $g_{l+1} = g_1 + g_l/p$ for $1 \le l < J$, so $g_J = g_1(1 + p^{-1} + \dots + p^{1-J})$ and $p^{J-1}g_J = g_1(p^J - 1)/(p - 1)$. The integer $(p^J - 1)/(p - 1)$ is prime to $p$. Compare coordinates in $\Gamma = \mathbb{Z} \oplus \mathbb{Z}\sqrt2$: each coordinate of $g_1$ times this integer is divisible by $p^{J-1}$, so $g_1 \in p^{J-1}\Gamma$, and $J - 1 \le v_p(g_1)$. Since $g_1 > 0$, $v_p(g_1)$ is finite. So the blocks $1, \dots, 1 + v_p(g_1)$ do not all cancel.

(2) By (F1), $A_{l+1} - A_l = p(g_{l+2} - g_{l+1}) + \alpha/p^{l+1} - \alpha/p^l > \alpha/p^{l+1} > 0$ and $B_{l+1} - B_l = (g_{l+1} - g_l) - \alpha/p^l + \alpha/p^{l+1} > \alpha/p^{l+1} > 0$. Also by (F1), $pg_\infty - pg_{l+1} > \alpha p^{-l}\cdot p/(p - 1) > \alpha/p^l$ and $g_\infty - g_l > \alpha p^{-l}\cdot p/(p - 1) > \alpha/p^l$. Step 1 of the proof of Theorem 6.6.10 gives $p\beta > pg_1 + g_\infty$, and $pg_1 + \beta > pg_1 + g_\infty$ is clear.

(3) The blocks $l < J$ are monomials, so they have no accumulation points. The series $\eta_{J+1}^p$ and $x^{pg_1}\eta_J$ have the different accumulation points $A_J$ and $B_J$. As in Step 1 of the proof of Theorem 6.6.10, each accumulation point of $\operatorname{supp}(\sum_{l > J}Q_l)$ is one of $A_l$, $B_l$ with $l > J$, or $pg_\infty$, or $pg_1 + g_\infty$. By part 2 all these points, the point $\max(A_J, B_J)$ and the accumulation points of $\operatorname{supp}(Y_5)$ are at least $N_J$, and $N_J > a_J$, since $A_{J+1} > A_J \ge a_J$ and $B_{J+1} > B_J \ge a_J$. By Lemma 6.6.3, parts 1 and 5, $a_J$ is an accumulation point of $\operatorname{supp}(Y)$, and by Lemma 6.6.3, part 1, there are no others below $N_J$.

(4) This is Remark 6.6.14. It also follows from Theorem 6.8.7, part 1, with $i = 0$, whose proof uses only parts 1 to 3. $\square$

### The levels of the base

To compute $\lambda'_i$ for $i \ge 1$ we move the Taylor isometry up the tower. Let $\sigma_i : \Omega \to \Omega$, $y \mapsto y^{1/p^i}$. It is a field automorphism, $\nu(\sigma_i(y)) = \nu(y)/p^i$, and $\sigma_i(H) = H_i$. Put

$$L_i = \sigma_i(L) = k(u^{1/p^i}, v^{1/p^i}), \qquad M_i = \sigma_i(L(\eta)) = L_i(\eta^{1/p^i}), \qquad \tau_i = \sigma_i(\tau) = \tau^{1/p^i},$$

and $\Phi_i = \sigma_i \circ \Phi \circ \sigma_i^{-1} : M_i \to \sigma_i(E') = E'_i$. Then $\Phi_i$ is an isomorphism of valued fields over $L_i$ with $\Phi_i(\eta^{1/p^i}) = t^{1/p^i}$, and $E'_i = L_i(t^{1/p^i})$. Put $G_i = p^{-i}\Gamma + \mathbb{Z}\alpha/p^i$, a subgroup of $\mathbb{R}$ that contains $p^{-i}\Gamma$.

**Lemma 6.8.5 (the Taylor isometry at the level $i$).** Let $i \ge 0$.

1. For $y \in M_i$ and $k \ge 0$ put $D^{(i)}_ky = \sigma_i(D_k\sigma_i^{-1}(y)) \in M_i$. For $y \ne 0$: $\nu(D^{(i)}_ky) > \nu(y) - k\alpha/p^i$ for $k \ge 1$, $\nu\big(\Phi_i(y) - \sum_{k \le K}(D^{(i)}_ky)\tau_i^k\big) > \nu(y) + (K + 1)(\nu(\tau) - \alpha)/p^i$ for each $K \ge 0$, and $\nu(\Phi_i(y)) = \nu(y)$.
2. $M_i \subseteq H_{i,G_i}$ and $E'_i \subseteq H_i$.
3. $\operatorname{supp}(\tau_i) \subseteq p^{-i}\Gamma$, $\nu(\tau_i) = \nu(\tau)/p^i > \alpha/p^i$, and each accumulation point of $\operatorname{supp}(\tau_i)$ is at least $(g_1 + \alpha/p)/p^i$.
4. For $1 \le l \le i$, $\xi_l \in M_i$ and $\Phi_i(\xi_l) = \xi_l + \tau^{1/p^l} = t^{1/p^l} - \sum_{n < l}x^{\gamma_n/p^l}$. Also $\xi_{i+1}^p \in M_i$ and $\Phi_i(\xi_{i+1}^p) = \xi_{i+1}^p + \tau_i = t^{1/p^i} - \sum_{n \le i}x^{\gamma_n/p^i}$.
5. $L(\eta) \subseteq M_i$, and $\Phi_i$ restricts to $\Phi$ on $L(\eta)$.

Status: proved here, given Lemmas 6.6.2, 6.6.3 and 6.6.7. It makes precise the heuristic of Remark 6.6.15 at the level $i$.

Lean: not in Lean.

*Proof.* (1) Apply $\sigma_i$ to Lemma 6.6.7, parts 1 to 3, for the element $\sigma_i^{-1}(y)$ of $L(\eta)$. The map $\sigma_i$ divides all values by $p^i$ and maps $D_k\sigma_i^{-1}(y)\,\tau^k$ to $D^{(i)}_ky\,\tau_i^k$.

(2) The field $M_i$ is generated over $k$ by the monomials $u^{1/p^i}$, $v^{1/p^i}$ and by $\eta^{1/p^i} = \sum_nx^{\gamma_n/p^i}$, whose exponents lie in $p^{n-i}\Gamma \subseteq p^{-i}\Gamma$ and whose support has the single accumulation point $\alpha/p^i \in G_i$. Lemma 6.6.3, part 3, gives $M_i \subseteq H_{i,G_i}$. Also $E'_i = \sigma_i(E') \subseteq \sigma_i(H) = H_i$.

(3) Apply $\sigma_i$ to $\operatorname{supp}(\tau) \subseteq \Gamma$, to (F2) and to (F3).

(4) $\eta^{1/p^l} = (\eta^{1/p^i})^{p^{i-l}} \in M_i$. For $n < l$, $\gamma_n/p^l \in p^{n-l}\Gamma \subseteq p^{-i}\Gamma$, so $x^{\gamma_n/p^l}$ is a Laurent monomial in $u^{1/p^i}$ and $v^{1/p^i}$. So $\xi_l = \eta^{1/p^l} - \sum_{n < l}x^{\gamma_n/p^l} \in M_i$, and $\Phi_i(\eta^{1/p^l}) = (t^{1/p^i})^{p^{i-l}} = t^{1/p^l} = \eta^{1/p^l} + \tau^{1/p^l}$. In the same way $\xi_{i+1}^p = \eta^{1/p^i} - \sum_{n \le i}x^{\gamma_n/p^i}$, since Frobenius is additive and continuous on $H_{i+1}$.

(5) $L \subseteq L_i$ and $\eta = (\eta^{1/p^i})^{p^i}$, so $L(\eta) \subseteq M_i$. The map $\Phi_i$ fixes $L$ and maps $\eta$ to $t$, so it agrees with $\Phi$ on $L(\eta)$. $\square$

**Lemma 6.8.6 (the distances at the level $i$).** For each $i \ge 0$, $\{w - c : c \in E'_i\} = \{-(Y + \Phi_i(z)) : z \in M_i\}$. So $\lambda'_i = \sup_{z \in M_i}\nu(Y + \Phi_i(z))$. More precisely, for $z \in M_i$ the element $c = q + \Phi_i(z)$ lies in $E'_i$ and $w - c = -(Y + \Phi_i(z))$.

Status: proved here, given Lemma 6.8.5 and Step 4 of the proof of Theorem 6.6.10. For $i = 0$ it is Corollary 6.6.9, part 2.

Lean: not in Lean.

*Proof.* We have $w = q - Y$. Put $q_0 = \eta^p - x^{pg_1}\eta + x^{e_0} \in L(\eta)$. Then $q = \Phi(q_0) = \Phi_i(q_0)$ by Lemma 6.8.5, part 5, so $q \in E'_i$. For $z \in M_i$ and $c = q + \Phi_i(z)$ we get $w - c = -(Y + \Phi_i(z))$. Each $c \in E'_i$ is $\Phi_i(z_0)$ for exactly one $z_0 \in M_i$, and then $c = q + \Phi_i(z_0 - q_0)$. As $z_0$ runs through $M_i$, so does $z_0 - q_0$. $\square$

### The theorem

The proof of the next theorem runs the argument of Theorem 6.6.10 at each level $i$. Up to the level $J - 1$ the point $a_J$ lies outside the group $G_i$ of the accumulation points of $M_i$, so no element of $E'_i$ can reach it, and the distance stays at $a_J$. At the level $J$ the series $\xi_J$ or $\xi_{J+1}^p$ enters $M_J$, it carries $a_J$, and it cancels the accumulation point $a_J$ of $Y$.

**Theorem 6.8.7 (the base $k(u, v, t)$ for all data).** Let the data be admissible, with no condition on $g_1$ and $g_2$, and let $J$, $a_J$, $N_J$, $V_J$ and $\theta_J$ be as in Definition 6.8.3.

1. For $0 \le i \le J - 1$, $\lambda'_i = a_J$, and $\nu(w - c) < a_J$ for each $c \in E'_i$.
2. $\lambda'_J \ge \min(V_J, N_J) > a_J$. Explicitly, fix $a'$ with $a_J < a' \le V_J$ and $a' < N_J$, and put
$$c_J = q + x^{pg_1 + g_J}\Big(t^{1/p^J} - \sum_{n < J}x^{\gamma_n/p^J}\Big) - \ell^\circ \quad \text{in case B},$$
$$c_J = q - x^{pg_{J+1}}\Big(t^{1/p^J} - \sum_{n \le J}x^{\gamma_n/p^J}\Big) - \ell^\circ \quad \text{in case A},$$
where $\ell^\circ = \ell^\circ(a') \in k[u^{\pm1}, v^{\pm1}]$ is the sum of the terms of the series $Y^\circ$ of the proof with exponents below $a'$. Then $c_J \in E'_J = k(u^{1/p^J}, v^{1/p^J}, t^{1/p^J})$ and $\nu(w - c_J) \ge a'$.
3. The perfection word of $(E', w)$ begins with $\mathrm{H}^{J-1}\mathrm{D}$: $\ell'_i = \mathrm{H}$ for $i \le J - 2$, and $\ell'_{J-1} = \mathrm{D}$ with $d'_{J-1} = p$. For $i \le J - 2$ the degrees are $d'_i = p^{b_i}$ with $2 \le b_i \le J - i$, they do not increase with $i$, and $b_{J-2} = 2$. For $J = 2$, $d'_0 = p^2$.
4. $w$ is not in the closure of $E'$, and $w$ is not a limit of a pCs in $E'$ of transcendental type. So $(E', w)$ is not a witness of $\mathcal{D}_3$ (Volume 9, Definition 14.9.3).

In the excluded case $(p + 1)g_1 = pg_2$ we have $J \ge 2$. So the level $0$ of $(E', w)$ has the letter $\mathrm{H}$ and the degree $p^{b_0}$ with $2 \le b_0 \le J$, and $\lambda'_1 = \lambda'_0$.

Status: proved here, for all admissible data and each $J \ge 1$, given Lemmas 6.6.3, 6.8.1, 6.8.4, 6.8.5 and 6.8.6, Step 6 of the proof of Theorem 6.6.10 and Volume 9, Lemma 3.58.4. It is Theorem 4.1 of project note 50 of the plan of target G6, checked by its referee report (project note 50a). For $J = 1$, parts 2 to 4 give Theorem 6.6.10 again. The element $c_1$ is the element $c$ of Theorem 6.6.10, up to the convention for $\ell^\circ$: in case A, Theorem 6.6.10 puts the monomial $x^{pg_2 + \gamma_1/p}$ into $\ell^\circ$, and here it sits in the bracket.

Lean: not in Lean.

*Proof of part 1.* Fix $i \le J - 1$. Since $E' \subseteq E'_i$, Lemma 6.8.4, part 4, gives $\lambda'_i \ge a_J$. For the upper bound we show $\nu(Y + \Phi_i(z)) < a_J$ for each $z \in M_i$. Lemma 6.8.6 then gives $\nu(w - c) < a_J$ for each $c \in E'_i$.

First, $a_J \notin G_i$. We have $a_J = \theta_J + \alpha/p^J$ with $\theta_J \in \Gamma$. Let $a_J = \gamma + m\alpha/p^i$ with $\gamma \in p^{-i}\Gamma$ and $m \in \mathbb{Z}$. Then $\alpha(1 - mp^{J-i})/p^J = \gamma - \theta_J \in \mathbb{Q}(\sqrt2)$. Since $J - i \ge 1$, $1 - mp^{J-i} \ne 0$. So $\sqrt3 \in \mathbb{Q}(\sqrt2)$, which is false.

Put $\delta_i = (g_1 - \alpha + \alpha/p)/p^i$. It is positive, since $g_1 > \alpha$ by (F1). Fix $b$ with $a_J - \delta_i < b < a_J$. By Lemma 6.8.4, part 3, and Lemma 6.6.3, part 6, the set $\operatorname{supp}(Y) \cap (-\infty, b]$ is finite. Let $\ell_b$ be minus the sum of the terms of $Y$ with these exponents. The exponents lie in $\Gamma$, so $\ell_b \in k[u^{\pm1}, v^{\pm1}] \subseteq L$ and $\Phi_i(\ell_b) = \ell_b$. Let $z \in M_i$, and put $Y' = Y + \ell_b$ and $z' = z - \ell_b$. Then $Y + \Phi_i(z) = Y' + \Phi_i(z')$ and $\nu(Y') > b$. Only finitely many terms changed, so $a_J$ is an accumulation point of $\operatorname{supp}(Y')$, and $\nu(Y') < a_J$.

If $z' = 0$, the value is $\nu(Y') < a_J$. If $\nu(z') < \nu(Y')$, then $\nu(\Phi_i(z')) = \nu(z')$ by Lemma 6.8.5, part 1, and the value is $\nu(z') < a_J$. Now let $\nu(z') \ge \nu(Y') > b$. We claim that $a_J$ is not an accumulation point of $\operatorname{supp}(\Phi_i(z'))$. Given the claim, Lemma 6.6.3, part 5, in $H_i$ shows that $a_J$ is an accumulation point of $\operatorname{supp}(Y' + \Phi_i(z'))$. So this support has points below $a_J$, and $\nu(Y + \Phi_i(z)) < a_J$.

Proof of the claim. Choose $K \ge 0$ with $\nu(z') + (K + 1)(\nu(\tau) - \alpha)/p^i > a_J + 1$. By Lemma 6.8.5, part 1, $\Phi_i(z')$ and $S_K = \sum_{k \le K}f_k\tau_i^k$, with $f_k = D^{(i)}_kz' \in M_i$, have the same coefficients below $a_J + 1$. So it is enough that $a_J$ is not an accumulation point of $\operatorname{supp}(S_K)$. By Lemma 6.6.3, part 1, such a point would be an accumulation point of $\operatorname{supp}(f_k\tau_i^k)$ for some $k \le K$ with $f_k \ne 0$. For $k = 0$ the accumulation points of $\operatorname{supp}(f_0)$ lie in $G_i$ by Lemma 6.8.5, part 2, and $a_J \notin G_i$. Let $k \ge 1$, and let $a$ be an accumulation point of $\operatorname{supp}(f_k\tau_i^k)$. By Lemma 6.6.3, part 1, $a = s^* + t_1^* + \dots + t_k^*$, where $s^*$ lies in $\operatorname{supp}(f_k)$ or is an accumulation point of it, each $t_r^*$ lies in $\operatorname{supp}(\tau_i)$ or is an accumulation point of it, at least one of them is an accumulation point, $s^* \ge \nu(f_k)$ and $t_r^* \ge \nu(\tau_i)$.

- Case (a): some $t_r^*$ is an accumulation point of $\operatorname{supp}(\tau_i)$. Then $t_r^* \ge (g_1 + \alpha/p)/p^i$ by Lemma 6.8.5, part 3, the other $k - 1$ points are larger than $\alpha/p^i$, and $s^* \ge \nu(f_k) > \nu(z') - k\alpha/p^i$ by Lemma 6.8.5, part 1. So
$$a > \nu(z') - k\alpha/p^i + (k - 1)\alpha/p^i + (g_1 + \alpha/p)/p^i = \nu(z') + \delta_i > b + \delta_i > a_J.$$
- Case (b): each $t_r^*$ is a point of $\operatorname{supp}(\tau_i) \subseteq p^{-i}\Gamma$. Then $s^*$ is an accumulation point of $\operatorname{supp}(f_k)$, so $s^* \in G_i$ by Lemma 6.8.5, part 2, and $a \in G_i$. So $a \ne a_J$.

This proves the claim and part 1. For $i = 0$ the argument is the proof in Remark 6.6.14.

*Proof of part 2.* Case B. Put $z_J = x^{pg_1 + g_J}\xi_J = x^{pg_1}\eta_J$. By Lemma 6.8.5, part 4, with $l = i = J$, $z_J \in M_J$ and $\Phi_J(z_J) = z_J + x^{\theta_J}\tau^{1/p^J}$. Put $Y^\circ = Y + z_J$. In the sum of the blocks this replaces $Q_J$ by $\eta_{J+1}^p$:
$$Y^\circ = \sum_{l < J}Q_l + \eta_{J+1}^p + \sum_{l > J}Q_l + Y_5.$$
Case A. Put $z_J = -x^{pg_{J+1}}\xi_{J+1}^p = -\eta_{J+1}^p$. By Lemma 6.8.5, part 4, with $i = J$, $z_J \in M_J$ and $\Phi_J(z_J) = z_J - x^{\theta_J}\tau^{1/p^J}$. Put $Y^\circ = Y + z_J$. This replaces $Q_J$ by $-x^{pg_1}\eta_J$.

In both cases the correction term $x^{\theta_J}\tau^{1/p^J}$ has the value $\theta_J + \nu(\tau)/p^J = V_J$, and $V_J > a_J$ since $\nu(\tau) > \alpha$ by (F2). Also $\operatorname{supp}(Y^\circ) \subseteq \Gamma$: the exponents of $z_J$ are $pg_1 + g_J + \gamma_n/p^J$ with $n \ge J$, or $pg_{J+1} + \gamma_n/p^J$ with $n \ge J + 1$, and $\gamma_n/p^J \in p^{n-J}\Gamma \subseteq \Gamma$. The blocks $l < J$ are monomials, and the block $J$ is now one series with the single accumulation point $\max(A_J, B_J)$. So, as in the proof of Lemma 6.8.4, part 3, each accumulation point of $\operatorname{supp}(Y^\circ)$ is at least $N_J$, and $N_J > a_J$. So a number $a'$ as in part 2 exists: take $a' = V_J$ if $V_J < N_J$, and $a' = (a_J + N_J)/2$ otherwise. By Lemma 6.6.3, part 6, $\operatorname{supp}(Y^\circ) \cap (-\infty, a')$ is finite. Let $\ell^\circ$ be the sum of the terms of $Y^\circ$ with these exponents. Then $\ell^\circ \in k[u^{\pm1}, v^{\pm1}] \subseteq L$, and $\nu(Y^\circ - \ell^\circ) \ge a'$.

Put $z = z_J - \ell^\circ \in M_J$. Since $\Phi_J(\ell^\circ) = \ell^\circ$,
$$Y + \Phi_J(z) = (Y^\circ - \ell^\circ) \pm x^{\theta_J}\tau^{1/p^J},$$
with the sign $+$ in case B and $-$ in case A. Its value is at least $\min(a', V_J) = a'$. By Lemma 6.8.6, $c_J = q + \Phi_J(z) = q + \Phi_J(z_J) - \ell^\circ$ lies in $E'_J$ and $w - c_J = -(Y + \Phi_J(z))$, so $\nu(w - c_J) \ge a'$. Lemma 6.8.5, part 4, gives the brackets in the formulas for $\Phi_J(z_J)$. Since $k$ is perfect, $E'_J = k(u^{1/p^J}, v^{1/p^J}, t^{1/p^J})$. The numbers $pg_1$, $e_0$, $pg_1 + g_J$ and $pg_{J+1}$ lie in $\Gamma$, and $\gamma_n/p^J \in p^{-J}\Gamma$, so the explicit formula for $c_J$ is an element of $E'_J$. If $V_J < N_J$, the choice $a' = V_J$ gives $\lambda'_J \ge V_J$. If $V_J \ge N_J$, each $a' < N_J$ close to $N_J$ is allowed, so $\lambda'_J \ge N_J$. In both cases $\lambda'_J \ge \min(V_J, N_J)$.

*Proof of part 3.* By parts 1 and 2, $\lambda'_0 = \dots = \lambda'_{J-1} = a_J < \lambda'_J$. Apply Lemma 6.8.1 with $j = 0$ and $r = J$ to the step $(E', w)$ of $(F, \nu)$ (Corollary 6.6.9, part 1).

*Proof of part 4.* Since $\lambda'_0 = a_J < \infty$, $w$ is not in the closure of $E'$. By part 3 the approximation type of $w$ over $E'$ is algebraic. Let $(c_n)$ be a pCs in $E'$ of transcendental type with the limit $w$. By Volume 9, Lemma 3.58.4, part 1, the approximation type of $w$ over $E'$ is transcendental, which is a contradiction. This is Step 6 of the proof of Theorem 6.6.10. $\square$

**Corollary 6.8.8 (all generators over $E'$, all data).** Let the data be admissible, with no condition on $g_1$ and $g_2$, and let $w' \in F$ with $F = E'(w')$. Then $(E', w')$ is a step of $(F, \nu)$, and its distances satisfy $\lambda'_0(w') = \dots = \lambda'_{J-1}(w') < \lambda'_J(w')$. Its perfection word begins with $\mathrm{H}^{J-1}\mathrm{D}$, with the degrees of Theorem 6.8.7, part 3. So no generator of $F$ over $E' = k(u, v, t)$ gives a witness of $\mathcal{D}_3$. In the excluded case the level $0$ of $(E', w')$ has the letter $\mathrm{H}$.

Status: proved here, given Theorem 6.8.7, Lemma 6.8.1 and the proof of Corollary 6.6.12. It solves Problem 6.6.17. As Corollary 6.6.12, it covers only generators: it does not exclude witnesses $(E', t')$ with $t' \in h(F)$ and $E'(t') \ne F$.

Lean: not in Lean.

*Proof.* The proof of Corollary 6.6.12 writes $w' = \varphi(w)$ with a Möbius map $\varphi$ over $E'$. Its affine step and its inversion step show that $\lambda'_j(w') - \lambda'_j(w)$ is a finite number $\kappa$ that does not depend on $j$. These steps do not use the hypothesis $(p + 1)g_1 \ne pg_2$, and they hold with the value $\infty$, with $\infty + \kappa = \infty$. So the pattern of distances of Theorem 6.8.7, parts 1 and 2, holds for $w'$. Lemma 6.8.1 with $j = 0$ and $r = J$ gives the word, the degrees and the algebraic type at the level $0$. Then $\lambda'_0(w') < \infty$, and Step 6 of the proof of Theorem 6.6.10 applies to $w'$. $\square$

**Remark 6.8.9 (Theorem 6.6.10 and the excluded case).** Theorem 6.6.10 has the hypothesis $(p + 1)g_1 \ne pg_2$, and with this hypothesis it is true. Here is what happens to its three parts if one drops the hypothesis, that is, for data with $J \ge 2$.

- Part 1 fails. In the excluded case $a_1 = (p + 1)g_1 + \alpha/p$, and $a_J > a_1$: by (F1), $B_J - a_1 \ge (g_2 - g_1) - \alpha/p + \alpha/p^J > 0$ and $A_J - a_1 \ge p(g_3 - g_2) - \alpha/p + \alpha/p^J > 0$, since $g_2 - g_1 > \alpha/p$ and $p(g_3 - g_2) > \alpha/p$. The correct value is $\lambda'_0 = a_J$ (Lemma 6.8.4, part 4).
- Part 2 fails. The level $0$ has the letter $\mathrm{H}$ and a degree at least $p^2$, and $\lambda'_1 = \lambda'_0$ (Theorem 6.8.7, part 3). The weak claim "some $c$ with $c^p \in E'$ has $\nu(w - c) > a_1$" stays true, since already $\lambda'_0 = a_J > a_1$. The correct form of part 2 is Theorem 6.8.7, parts 2 and 3: the first jump is at the level $J$, the letter $\mathrm{D}$ is at the level $J - 1$, and $c_J$ is explicit.
- Part 3 extends: $(E', w)$ is not a witness of $\mathcal{D}_3$ (Theorem 6.8.7, part 4), and by Corollary 6.8.8 no generator gives a witness.

Status: proved here, given Theorem 6.8.7. This is Section 5.2 of project note 50, in the form corrected by its referee report: the word "false" there applies only to the extension of parts 1 and 2 of Theorem 6.6.10 to the excluded case, and never to the theorem with its hypothesis.

Lean: not in Lean.

### Every J occurs, and an example

**Proposition 6.8.10 (every $J$ occurs).** Let $p$ be a prime and $J \ge 1$. There are admissible data whose first block that does not cancel is the block $J$.

Status: proved here, given Definition 6.6.1.

Lean: not in Lean.

*Proof.* The group $p^{J-1}\Gamma$ is dense in $\mathbb{R}$, so there is $g_1 \in p^{J-1}\Gamma \cap (\alpha, 2\alpha)$. For $1 \le l < J$ put $g_{l+1} = g_1 + g_l/p$, so that the blocks $1, \dots, J - 1$ cancel. Then $g_2 - g_1 = g_1/p$, and $g_{l+1} - g_l = (g_l - g_{l-1})/p$ for $2 \le l < J$, so $g_{l+1} - g_l = g_1/p^l \in (\alpha/p^l, 2\alpha/p^l)$. Also $g_l = g_1(p^l - 1)/((p - 1)p^{l-1})$ for $l \le J$, which lies in $\Gamma$, since $g_1/p^{l-1} \in \Gamma$ and $(p^l - 1)/(p - 1)$ is an integer. Choose $g_{J+1} \in \Gamma \cap (g_J + \alpha/p^J, g_J + 2\alpha/p^J)$ with $pg_{J+1} \ne pg_1 + g_J$: this is an open interval minus one point, and $\Gamma$ is dense. Choose the $g_j$ for $j > J + 1$ in the same way, in the intervals of Definition 6.6.1. The other data $\gamma_n$, $\beta$, $b_n$, $N$ and $\psi$ exist for each choice of the sequence $(g_j)$, by the status of Definition 6.6.1. $\square$

For $J = 2$, $p = 2$ and $g_1 = 2$ the construction gives $g_2 = 3$. These are the data of the example in Remark 6.6.14, which we now complete.

**Example 6.8.11 (the case $J = 2$, $p = 2$).** Let $p = 2$ and take

$$g_1 = 2, \quad g_2 = 3, \quad g_3 = 5 - \sqrt2, \quad g_4 = 1 + 2\sqrt2, \qquad \gamma_0 = 3 - 2\sqrt2, \quad \gamma_1 = 6 - 4\sqrt2, \quad \gamma_2 = 4\sqrt2 - 4,$$

with any admissible continuation of the data. Then:

1. The data are admissible so far: $g_1 \in (\sqrt3, 2\sqrt3)$, $g_2 - g_1 = 1 \in (\sqrt3/2, \sqrt3)$, $g_3 - g_2 = 2 - \sqrt2 \approx 0.586 \in (\sqrt3/4, \sqrt3/2)$ and $g_4 - g_3 = 3\sqrt2 - 4 \approx 0.243 \in (\sqrt3/8, \sqrt3/4)$. Also $\gamma_0 \approx 0.172$, $\gamma_1 \approx 0.343$ and $\gamma_2 \approx 1.657$ increase, stay below $\sqrt3$, and $\gamma_1 \in 2\Gamma$, $\gamma_2 \in 4\Gamma$.
2. The block $1$ cancels, since $2g_2 = 6 = 2g_1 + g_1$. The block $2$ does not cancel, since $2g_3 = 10 - 2\sqrt2 \ne 7 = 2g_1 + g_2$. So $J = 2$, and $Q_1 = -x^{9 - 2\sqrt2}$.
3. $a_1 = 6 + \sqrt3/2 \approx 6.866$, $B_2 = 7 + \sqrt3/4 \approx 7.433013$ and $A_2 = 10 - 2\sqrt2 + \sqrt3/4 \approx 7.604586$. So we are in case B, $a_2 = 7 + \sqrt3/4$ and $\theta_2 = 7$. Also $A_3 = 2g_4 + \sqrt3/8 \approx 7.874$ and $B_3 = 4 + g_3 + \sqrt3/8 \approx 7.803$, so $N_2 = A_2$.
4. $\nu(\tau) = g_1 + \gamma_1/2 = 5 - 2\sqrt2$, so $V_2 = 7 + (5 - 2\sqrt2)/4 = 33/4 - \sqrt2/2 \approx 7.542893 < N_2$, and $\delta_0 = 2 - \sqrt3/2$. We take $a' = V_2$.
5. $Y^\circ = Q_1 + \eta_3^2 + \sum_{l \ge 3}Q_l + Y_5$. The exponents of $\eta_3^2$ are $2g_3 + \gamma_n/4$ with $n \ge 3$, so they are larger than $2g_3 + \gamma_2/4 = 9 - \sqrt2 \approx 7.5858$. The exponents of $Q_l$ with $l \ge 3$ are larger than $\min(2g_4, 4 + g_3) = 9 - \sqrt2$. The exponents of $Y_5$ are larger than $\min(2g_\infty, 4 + g_\infty)$, which is larger than $2g_4 \approx 7.657$. So $\ell^\circ = Q_1$.

With $x^{2g_1} = u^4$, $x^{e_0} = x^{7 - 2\sqrt2} = u^7v^{-2}$, $x^{\theta_2} = u^7$, $x^{\gamma_0/4} = u^{3/4}v^{-1/2}$, $x^{\gamma_1/4} = u^{3/2}v^{-1}$ and $-\ell^\circ = u^9v^{-2}$, and since signs do not matter in characteristic $2$,

$$c_2 = t^2 + u^4t + u^7v^{-2} + u^7\big(t^{1/4} + u^{3/4}v^{-1/2} + u^{3/2}v^{-1}\big) + u^9v^{-2} \in k(u^{1/4}, v^{1/4}, t^{1/4}),$$

and $\nu(w - c_2) = V_2 = 33/4 - \sqrt2/2$ for each admissible continuation. So $\lambda'_0 = \lambda'_1 = 7 + \sqrt3/4 < V_2 \le \lambda'_2$, and the perfection word of $(E', w)$ begins with $\mathrm{H}\,\mathrm{D}$, with $d'_0 = 4$ and $d'_1 = 2$.

Status: proved here, as a case of Theorem 6.8.7. The exact value $\nu(w - c_2) = V_2$ is proved below for each admissible continuation. Computed checks: the script `n50check.py` of project note 50 (Section 8), run on server1 with exact arithmetic in $\mathbb{Q}(\sqrt2)$, and the independent script `~/ref50/r50check.py` of the referee report 50a (Section 12) on server1, with 99 exact checks, all passed.

Lean: not in Lean.

*Proof of the exact value.* By the proof of Theorem 6.8.7, part 2, $w - c_2 = -(Y^\circ - \ell^\circ) - x^7\tau^{1/4}$. The least term of $\tau$ is $x^{\nu(\tau)}$, with the coefficient $1$, so the least term of $x^7\tau^{1/4}$ is one term at $V_2$, and its other terms are higher. By part 5, each term of $Y^\circ - \ell^\circ$ lies above $9 - \sqrt2 > V_2$. So $\nu(w - c_2) = V_2$. (Also $V_2 \notin \Gamma$, while $\operatorname{supp}(Y^\circ) \subseteq \Gamma$, so no cancellation at $V_2$ is possible in any case.) $\square$

At the level $0$, the element $c_0 = q - Q_1 \in E'$ gives $w - c_0 = -(\sum_{l \ge 2}Q_l + Y_5)$. Its least term comes from $x^4\eta_2$, with the exponent $4 + g_2 + \gamma_2/4 = 6 + \sqrt2 \approx 7.414214$. This value lies between $a_1$ and $a_2$, as Theorem 6.8.7, part 1, and Remark 6.8.9 predict. The correction term $x^7\tau^{1/4}$ has the accumulation point $7 + (g_1 + \sqrt3/2)/4 = 15/2 + \sqrt3/8 \approx 7.716506$, which lies above $N_2$.

**Remark 6.8.12 (two more cases and the computer checks).** Project note 50 gives two more explicit cases, with the same method of proof.

- $J = 3$, $p = 2$: $g_1 = 8 - 4\sqrt2$, $g_2 = 12 - 6\sqrt2$, $g_3 = 14 - 7\sqrt2$, $g_4 = 13 - 6\sqrt2$, and $\gamma_0 = 1$, $\gamma_1 = 4 - 2\sqrt2$, $\gamma_2 = 4\sqrt2 - 4$, $\gamma_3 = -177352 + 125408\sqrt2 \approx 1.694430$. Then $a_3 = B_3 = 30 - 15\sqrt2 + \sqrt3/8 \approx 9.003303$, case B, $V_3 = 125/4 - (125/8)\sqrt2 \approx 9.152913$, $\ell^\circ = Q_1 + Q_2 = x^{26 - 13\sqrt2} + x^{27 - 13\sqrt2}$, and
$$c_3 = t^2 + x^{16 - 8\sqrt2}t + x^{17 - 8\sqrt2} + x^{30 - 15\sqrt2}\big(t^{1/8} + x^{1/8} + x^{(2 - \sqrt2)/4} + x^{(\sqrt2 - 1)/2}\big) + x^{26 - 13\sqrt2} + x^{27 - 13\sqrt2}$$
has $\nu(w - c_3) = V_3$. The word begins with $\mathrm{H}\,\mathrm{H}\,\mathrm{D}$, with $d'_1 = 4$ and $d'_0 \in \{4, 8\}$.
- $J = 2$, $p = 3$: $g_1 = 6 - 3\sqrt2$, $g_2 = 8 - 4\sqrt2$, $g_3 = 79 - 54\sqrt2$, and $\gamma_0 = 1$, $\gamma_1 = 3\sqrt2 - 3$, $\gamma_2 = 27 - 18\sqrt2$. Then $a_2 = B_2 = 26 - 13\sqrt2 + \sqrt3/9 \approx 7.807674$, case B, $N_2 = B_3 \approx 7.968696$, $V_2 = 239/9 - (119/9)\sqrt2 \approx 7.856510$, $\ell^\circ = Q_1 = -x^{23 - 11\sqrt2}$, and
$$c_2 = t^3 - x^{18 - 9\sqrt2}t + x^{19 - 9\sqrt2} + x^{26 - 13\sqrt2}\big(t^{1/9} - x^{1/9} - x^{(\sqrt2 - 1)/3}\big) + x^{23 - 11\sqrt2}$$
has $\nu(w - c_2) = V_2$. The word begins with $\mathrm{H}\,\mathrm{D}$, with $d'_0 = 9$.

In both cases $V_J < N_J$, and the proof of the exact value is the one of Example 6.8.11, with the bounds of project note 50, Section 5.4. The two scripts named in Example 6.8.11 check all three cases. The script `n50check.py` computes with exponents in $\mathbb{Q}(\sqrt2)$ as exact fractions, with an exact sign test for numbers $a + b\sqrt2 + c\sqrt3$, and with coefficients in $\mathbb{F}_p$. It checks the admissibility of the listed data, $J$, $A_J$, $B_J$, $a_J > a_1$, $\delta_i > 0$, $V_J > a_J$, the choice of $a'$, $\ell^\circ$, $\nu(w - c_J)$, and the identities $w - c_J = -(Y^\circ - \ell^\circ) \mp x^{\theta_J}\tau^{1/p^J}$ and $w = q - Y$ term by term on truncated series. It omits $\zeta$ and $\psi$, whose contributions lie above $V_J$ by (F2). It was run in a scratch folder on server1 that was deleted afterwards. The referee script `~/ref50/r50check.py` stays on server1, with its output `~/ref50/r50check.out`. It was written without the first script, uses several truncations, four continuations of the data, three terms of $\zeta$ and the stand-in $u^N + u^{N+1}$ for $\psi$, and it compares the printed formulas for $c_J$ term by term. A finite computation cannot see accumulation points, so these checks confirm the algebra of Theorem 6.8.7, part 2, and they do not replace its proof.

Status: computed, and proved here for the formulas and for the values $\nu(w - c_J) = V_J$. The level $0$ value $\nu(w - (q - Q_1 - Q_2)) = -22139 + 15661\sqrt2$ for $J = 3$, $p = 2$, given in project note 50, depends on $\gamma_3$, and it is computed only for the stated $\gamma_3$.

Lean: not in Lean.

### What the method does not reach

**Remark 6.8.13 (the heuristic of Remark 6.6.15, the letter H and the levels after the jump).** (1) The heuristic of Remark 6.6.15 predicts $\lambda'_j \in p^{-j}\Gamma + \alpha p^{-j-1}$ and the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$. Problem 6.6.16 asks this only for $(p + 1)g_1 \ne pg_2$, so there is no contradiction with Section 6.6. Example 6.9.13 shows that the heuristic fails also for some data with $(p + 1)g_1 \ne pg_2$. In the excluded case the heuristic fails: the word begins with $\mathrm{H}$, $\lambda'_0 = a_J \notin \Gamma + \alpha/p$ for $J \ge 2$, and $\lambda'_1 = a_J \notin p^{-1}\Gamma + \alpha/p^2$ for $J \ge 3$. In both claims the coefficient of $\alpha$ differs, and $\sqrt3 \notin \mathbb{Q}(\sqrt2)$.

(2) Theorem 6.8.7 gives explicit steps with the letter $\mathrm{H}$ at the levels $0, \dots, J - 2$, and each of these levels is followed by $\mathrm{H}$ or $\mathrm{D}$, as Corollary 6.8.2 demands. Gap 4 of the plan of target G6 asks whether $\mathrm{H}$ can follow $\mathrm{D}$. At the levels $0$ to $J - 1$ of these steps $\mathrm{H}$ comes before $\mathrm{D}$. Section 6.9 computes later levels: for the data of Example 6.8.11 the levels $2$ and $3$ have the letters $\mathrm{D}$ and $\mathrm{H}$, and this answers Problem 6.8.16 (Example 6.9.11 and Theorem 6.9.14).

(3) The method of the proof works up to the first jump and stops there. At the level $J$ the point $a_J$ lies in $G_J$, and elements of $M_J$ reach it; this is how $c_J$ is built. The next accumulation points of $Y^\circ$ can lie in $G_j$ for some $j \ge J$, so case (b) of the claim in the proof of part 1 no longer excludes them. This is the obstruction that Remark 6.6.15 names for the term $-x^{pg_1}\tau$. The points of $Y^\circ$ are not the only candidates. The correction term $x^{\theta_J}\tau^{1/p^J}$ of $w - c_J$ has the accumulation point $\theta_J + (g_1 + \alpha/p)/p^J \in \Gamma + \alpha p^{-J-1}$, by (F2) and (F3). This point lies below $N_J$ in the two cases of Remark 6.8.12 (about $9.187943 < N_3 \approx 9.245944$ for $J = 3$, $p = 2$, and about $7.874636 < N_2 \approx 7.968696$ for $J = 2$, $p = 3$), and above $N_2$ in Example 6.8.11. It lies in $p^{-J}\Gamma + \alpha p^{-J-1}$, the form that the heuristic of Remark 6.6.15 predicts for $\lambda'_J$. Section 6.9 goes past this obstruction: Theorem 6.9.9 gives $\lambda'_J = \min(P_J, A_{J+1})$ outside a resonant case, where $P_J$ is this point, so $\lambda'_J = P_J$ in the two cases of Remark 6.8.12 and in Example 6.8.11.

Status: part 1 is proved here, elementary given Theorem 6.8.7. Part 2 is a comment. Part 3 proves the location of the accumulation point and describes an obstruction to the method.

Lean: not in Lean.

### Open problems

**Problem 6.8.14 (the levels after the jump).** For all admissible data, compute $\lambda'_j$ for $j \ge J$, in particular $\lambda'_J$, and decide whether the perfection word of $(E', w)$ lies in $\{\mathrm{H}, \mathrm{D}\}^\omega$. For $J = 1$ this is Problem 6.6.16. If some letter of the word is $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$, then $(E', w)$ is a step of $(F, \nu)$ itself of the kind that the property (A) of Definition 6.7.4 asks for.

Status: partly solved in Section 6.9. Theorem 6.9.9 computes $\lambda'_J$ for all admissible data outside a resonant case, and Theorem 6.9.10 computes the levels $J + 1$ to $2J$ under the inequalities (C1) and (C2). The rest is Problem 6.9.17.

**Problem 6.8.15 (the degrees at the low levels).** For $J \ge 3$, compute the degrees $d'_i$ of $(E', w)$ for $i \le J - 3$. For example, for $J = 3$, is $d'_0 = p^2$ or $d'_0 = p^3$? Problem 6.9.19 asks the same question at the level $J + 1$.

**Problem 6.8.16 (Gap 4).** Is there a step $(E, t)$ of a pair of $\mathcal{C}(m, k)$ and a level $j$ with $\ell_j = \mathrm{D}$ and $\ell_{j+1} = \mathrm{H}$? This is Gap 4 of the plan of target G6.

Status: solved at finite levels in Section 6.9, with a positive answer for $m = 4$ (Theorem 6.9.14). The step of Example 6.9.13 has degree $p$ and the letters $\mathrm{D}$, $\mathrm{H}$ at the levels $0$ and $1$, and the step of Example 6.8.11 has the letters $\mathrm{D}$, $\mathrm{H}$ at the levels $2$ and $3$ (Example 6.9.11). The variant at the top of the tower, the letter $\mathrm{H}$ at infinity after the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, stays open (Problem 6.7.13 and Remark 6.9.15).

### Exercises

1. In Example 6.8.11, show that $\nu(w - c_0) = 6 + \sqrt2$ for $c_0 = q - Q_1$, and that $\nu(Y) = 9 - 2\sqrt2$.
2. Show that $a_J \notin G_i$ for $i < J$ and that $a_J \in G_J$.
3. Use Corollary 6.8.2 to show: if a perfection word contains the letter $\mathrm{H}$ at the level $j$ and the letter $\mathrm{X}$ at a later level, then some level between them has the letter $\mathrm{D}$.
4. In the proof of Proposition 6.8.10, show that the data with $J = 3$, $p = 2$ and $g_1 = 8 - 4\sqrt2$ give $g_2 = 12 - 6\sqrt2$ and $g_3 = 14 - 7\sqrt2$, as in Remark 6.8.12.
5. Let $J = 1$. Show that $N_1$ is the number $a_2$ of Step 4 of the proof of Theorem 6.6.10, and that Theorem 6.8.7, part 2, gives Theorem 6.6.10, part 2.
6. In case A, check that $Y + z_J$ replaces the block $Q_J$ by $-x^{pg_1}\eta_J$, and compute the value of the correction term.

### What this section does not prove

- It does not compute $\lambda'_j$ for $j \ge J$, the exact value of $\lambda'_J$, or the rest of the perfection word of $(E', w)$ (Problem 6.8.14). Section 6.9 computes the levels $J$ to $2J$ for many data.
- It does not compute the degrees $d'_i$ for $i \le J - 3$ (Problem 6.8.15).
- It does not decide Gap 4 of the plan, whether $\mathrm{H}$ can follow $\mathrm{D}$ (Problem 6.8.16). Section 6.9 decides it at finite levels (Theorem 6.9.14).
- It excludes only generators of $F$ over $E'$. A step $(E', t')$ with $t' \in h(F)$ and $E'(t') \ne F$ is not treated.
- It does not decide whether the pair of Proposition 6.6.6 lies in $\mathcal{D}_3$ (Problem 6.6.19), and it proves or refutes none of the forms (A), (B) and (0) of G6.1(c'') (Definition 6.7.4).
- It proves no new case of local uniformization.

### Status

- Lemma 6.8.1 and Corollary 6.8.2 are proved here, for each step of each pair of $\mathcal{C}(m, k)$.
- Lemma 6.8.4 is proved here; part 4 is Remark 6.6.14. Lemmas 6.8.5 and 6.8.6 are proved here, given Lemmas 6.6.3 and 6.6.7 and Step 4 of the proof of Theorem 6.6.10.
- Theorem 6.8.7 is proved here, for all admissible data and each $J \ge 1$. Corollary 6.8.8 is proved here, for generators only. Together they solve Problem 6.6.17.
- Remark 6.8.9 is proved here: Theorem 6.6.10 is true as stated, the extension of its parts 1 and 2 to the excluded case is false, and the extension of its part 3 is true.
- Proposition 6.8.10 is proved here.
- Example 6.8.11 is proved here, with the exact value $\nu(w - c_2) = V_2$, and computed by the scripts `n50check.py` (project note 50) and `~/ref50/r50check.py` (referee report 50a) on server1. Remark 6.8.12 is proved here for its formulas and values and computed by the same scripts; one level $0$ value there is computed only.
- Remark 6.8.13, part 1, is proved here. Parts 2 and 3 are comments.
- Problem 6.8.14 is partly solved in Section 6.9 (Theorems 6.9.9 and 6.9.10). Problem 6.8.15 is open. Problem 6.8.16 is solved at finite levels in Section 6.9 (Theorem 6.9.14); the letter $\mathrm{H}$ at infinity after the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ stays open (Problem 6.7.13).

### Notes and references

- The section follows project note 50 of the plan of target G6, revised after its referee report (project note 50a), which checked the note line by line and applied seven fixes: the scope of the word "false" in Remark 6.8.9, the word "first" in Corollary 6.8.2, the bound $\lambda'_J \ge \min(V_J, N_J)$, the proof of the exact values in Example 6.8.11 and Remark 6.8.12, the role of $\zeta$ and $\psi$ in $c_J$, the accumulation point of the correction term in Remark 6.8.13, and the dependence of $\ell^\circ$ on $a'$.
- The value $\lambda'_0 = a_J$ and the index $J$ are from an addendum to the plan, used in Remark 6.6.14. Gap 4 is from the plan of target G6. Section 6.9 continues this section, from project note 52 of the plan and its referee report 52a.
- The other inputs are sections of this handbook: Volume 9, Definition 14.9.3 and Lemma 3.58.4; Sections 6.1, 6.3, 6.6 and 6.7 of this volume.
