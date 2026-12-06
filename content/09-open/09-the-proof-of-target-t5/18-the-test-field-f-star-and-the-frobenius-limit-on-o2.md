---
title: "The test field $F_*$ is in cell 3, and the Frobenius limit on (O2)"
nodes: []
sources: [Kap42, Kuh10b, Kuh10c, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The test field $F_*$ is in cell 3, and the Frobenius limit on (O2)

Section 9.17 ends with Question 9.17.22. This section answers its part 2, and it adds to its parts 1 and 3. We prove four main facts. First, the field $F_*$ of Theorem 9.8.15 has no gap at the base $U = k(x, t_2)$: the distances of $t_1$ to $U^{ac}$ and to $K^*$ are both $2$, and $A(U) = N(U)$ (Theorem 9.18.1). As a consequence $t_1$ has transcendental type over $U$, so $(t_2, t_1)$ is a good pair and $F_*$ lies in cell 3 (Corollary 9.18.2). This answers Question 9.8.17. So $F_*$ is not a test field for cell 4. Second, the number $\delta^*$ is a limit of Frobenius distances,
$$\delta^* = \lim_{l \to \infty}p^{-l}\operatorname{dist}(t_1^{p^l}, U),$$
and the sequence is nondecreasing (Proposition 9.18.7). A gap is the statement that this limit stays below $\delta^{ac}$. A gap gives an Artin-Schreier step of degree $p$ over a finite extension of $N(U)$ that is not separable (Proposition 9.18.4). Third, on (O2) the element $t_1$ has algebraic type over each finite extension $N$ of $N(U)$ inside $A(U)$, and $N$ is the henselization of a field $K_0(V)$ (Lemma 9.18.10). If FIN holds at $U$, the type of $t_1$ changes from algebraic to transcendental only in a perfect hull (Corollary 9.18.11). Fourth, a monomial twisted Artin-Schreier tower lies in the closure of $K_0$ as soon as a number $\Lambda_n$ that depends only on the values $\nu(c_m)$ is infinite (Theorem 9.18.17). This covers many towers with $\nu(c_n) \to 0$, but not the towers with summable values.

The section does not prove FIN on any part of (O), it does not prove $\delta^* = \delta^{ac}$ on (O2), and it gives no field where FIN fails. It ends with an updated map of cell 4 and with the question for the next round (Question 9.18.21).

The tools are the coefficient lemma (Lemma 9.8.13) with a perturbation that adds fresh coefficients, Kaplansky's lemma, Krasner's lemma, $p$-bases, and a valuation basis of a tame extension. Each statement that uses a result from outside the handbook says so.

### Setting

We keep the Setting of Section 9.17: the data of Target T5 with $\lambda_2 < \infty$, the data of T5-R, the big field $\mathbb{M}$, the fields $U = k(x, t_2) = K_0(t_2)$, $E = k(x, t_1)$, $N(U) = h(U)$ and $A(U)$, the absolute ramification field $U^r$ of $N(U)$, its perfect hull $K^* = (U^r)^{1/p^\infty}$, the numbers $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$ and $\delta^* = \operatorname{dist}(t_1, K^*)$, the Krasner number $\kappa_K(a)$ and the perfect tame bases. For a field $B$ with $K_0 \subseteq B$ we write $K^*_B$ for the perfect hull of the absolute ramification field of $h(B)$, as in Section 9.17. The letter $q$ always stands for a power of $p$, and for a field $N \subseteq \mathbb{M}$ we write $N^{1/q}$ for the field of the $a \in \mathbb{M}$ with $a^q \in N$. As in Section 9.16, (O2) is the part of (O) with $\tau(F) = 2$, and (O1) is the part with $\tau(F) = 1$. The word FIN means FIN at $U$, that is $[A(U) : N(U)] < \infty$ (Question 9.7.4).

We use these results of other sections by number.

- Theorem 4.1.2 (the henselian rational form), Theorem 4.2.9 (Krasner's lemma) and Theorem 4.2.11 (henselization).
- Lemma 3.45.8, Question 3.45.16 and Theorem 3.47.2, part 3.
- Definition 3.58.2, Lemmas 3.58.3 and 3.58.4, Theorem 3.58.7, Remark 3.58.8, Propositions 3.58.9 and 3.58.12, and Corollary 3.59.11.
- Theorem 9.2.4 and Theorem 9.4.6.
- Propositions 9.5.1 and 9.5.2, part 2.
- Lemmas 9.6.1 and 9.6.3.
- Definition 9.8.1, Lemmas 9.8.13, 9.8.14 and 9.8.18, Theorem 9.8.15, the remarks on $F_*$ after it, and Questions 9.8.17 and 9.8.26.
- Example 9.9.10.
- Definition 9.10.15 and Theorem 9.10.16, parts 1 and 5.
- Condition H2, Theorem 9.11.10 and Example 9.11.16.
- Theorem 9.13.1 and Remark 9.13.4, part 1.
- Theorem 9.16.2, part 1, Corollary 9.16.4, Lemma 9.16.11, Corollary 9.16.12, part 1, Corollary 9.16.16, part 1, Lemma 9.16.23 and Proposition 9.16.24.
- Lemmas 9.17.1 and 9.17.8, Theorems 9.17.10 and 9.17.12, Propositions 9.17.13, 9.17.18 and 9.17.20, Remarks 9.17.14 and 9.17.21, and Question 9.17.22.

### The field $F_*$ at the base $U$

Proposition 9.17.18, part 3, reduces the question $A(U) = N(U)$ for $F_*$ to one equality of distances: $\operatorname{dist}(z, K^*_U) = \operatorname{dist}(z, U^{ac})$. Both distances are at least $2$. The upper bound $\operatorname{dist}(z, U^{ac}) \le 2$ is the hard part. Lemma 9.8.13 bounds the distance of an element to $K_0(S)^{ac}$ when the element has coefficients that are algebraically independent over the coefficients of $S$. It does not apply to $z$ and $S = \{t_2\}$, because the coefficients $r_n$ of $z$ also occur in $t_2 = \vartheta' + z$. The idea is to change $\vartheta'$ and $z$ beyond their distances. The valued field does not change, because it depends only on two pseudo Cauchy sequences of transcendental type. A change with fresh coefficients that cancel in $t_2$ and stay in $z$ makes Lemma 9.8.13 apply.

We keep the data of $F_*$ from Section 9.8: $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, $u_1 = u$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, the numbers $s_n = 1 - (\sqrt2 - 1)^n$, which increase to $1$, and the elements $\tau_n$, $\vartheta$, $y$, $z$, $\vartheta'$, $t_1$, $t_2$, $z_N$ and $c'_N$. Here $k$ is the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n : n \ge 1)$. Example 9.9.10 treats the same field, with $\xi$ for $z$ and $y_*$ for $y$, and Theorem 9.18.1 decides its part 7.

**Theorem 9.18.1 (the field $F_*$ at the base $U$).** Let $F = F_*$, let $U = K_0(t_2)$, and let $K^* = K^*_U$.

1. $\operatorname{dist}(z, U^{ac}) = 2$.
2. $\delta^{ac} = \delta^* = 2$, and each $a \in U^{ac}$ has $\nu(t_1 - a) < 2$.
3. $A(U) = N(U)$.
4. $t_1$ has transcendental type over $K^*$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. The short proof of part 2 that the supremum is not attained is the one of the referee report. The theorem holds for the Hahn data of $F_*$ only. It does not reach the field of Test 2 over $\overline{\mathbb{F}}_2$, where Lemma 9.8.13 says nothing. Section 9.20 removes this limitation for the Test 2 family: Theorems 9.20.15 and 9.20.17 hold over every algebraically closed field $k$ of characteristic $2$, in particular over $\overline{\mathbb{F}}_2$, whenever $z$ is of transcendental type over $K_0(\vartheta^\circ)$ and not dense. For $F_*$ they give a second proof of part 1 and of the equality $\delta^{ac} = 2$ in part 2 (Example 9.20.21). They do not give the claims on $\delta^*$ and on $A(U) = N(U)$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 0 (a larger field of constants). Let $k_+$ be an algebraically closed field that contains $k$ and elements $\alpha_n, \alpha'_n$ for $n \ge 1$ such that the family of all $\sigma_n$, $r_n$, $\alpha_n$, $\alpha'_n$ is algebraically independent over $\mathbb{F}_2$. For example, take for $k_+$ the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n, \alpha_n, \alpha'_n : n \ge 1)$ with new indeterminates $\alpha_n, \alpha'_n$. Put $K_+ = k_+(u_1, u_2)$ and $\mathbb{H}_+ = k_+((u^G))$. The field $\mathbb{H}_+$ contains $\mathbb{H} = k((u^G))$, and it is algebraically closed (Section 9.8). We compute all distances in $\mathbb{H}_+$. This is allowed. The distance $\operatorname{dist}(t_1, U^{ac})$ depends only on the valued field $F$: two extensions of $\nu$ from $F$ to an algebraic closure of $F$ are conjugate over $F$ [Kuh-book], and a conjugation maps the algebraic closure of $U$ onto itself. The same holds for $\operatorname{dist}(z, U^{ac})$, because $z \in F$. Put
$$D = \operatorname{dist}(z, K_0(t_2)^{ac}), \qquad D_+ = \operatorname{dist}(z, K_+(t_2)^{ac}).$$
Since $K_0(t_2)^{ac} \subseteq K_+(t_2)^{ac}$, we have $D \le D_+$.

Step 1 (two pseudo Cauchy sequences over $K_+$). (a) The pCs $(c'_N)$ in $K_+$ is of transcendental type over $K_+$. This is Proposition 3.58.12, part 1, for the field $k_+$. Section 9.8 explains, before Lemma 9.8.14, why Propositions 3.58.9 and 3.58.12 hold for each algebraically closed field of characteristic $2$. (b) Each $b \in K_+(\vartheta')^{ac}$ has $\nu(z - b) < 2$. This is Lemma 9.8.13 for the field $k_+$ in place of $k$, with $S = \{\vartheta'\}$ and $\theta = z$. Its proof uses only that the field of constants is algebraically closed. The coefficients of $\vartheta'$ are $1$ and the $\sigma_n$, and the coefficients $r_n$ of $z$ at the exponents $1 + s_n$, which increase to $2$, are algebraically independent over the algebraic closure of $\mathbb{F}_2(\sigma_n : n \ge 1)$ in $k_+$. (c) The pCs $(z_N)$ in $K_+(\vartheta')$ is of transcendental type over $K_+(\vartheta')$. Let $f \in K_+(\vartheta')[Z]$ be nonzero, and write $f = c\prod_j(Z - b_j)$ with $c \ne 0$ and $b_j \in K_+(\vartheta')^{ac}$. By (b), $\nu(z - b_j) < 2$ for each $j$. Since $\nu(z - z_N) = 1 + s_{N+1}$ tends to $2$, for large $N$ we have $\nu(z_N - b_j) = \nu(z - b_j)$ for each $j$. So $\nu(f(z_N)) = \nu(f(z))$ for large $N$.

Step 2 (a perturbation). Fix an integer $J \ge 1$, and put $\ell_n = 2 + s_n/J$. Then $\ell_n \in G$, and the $\ell_n$ increase strictly to $2 + 1/J$, with $\ell_1 > 2$. Put
$$\Delta_1 = \sum_{n \ge 1}\alpha_nu^{\ell_n}, \qquad \Delta_2 = \sum_{n \ge 1}\alpha'_nu^{\ell_n}, \qquad \vartheta'' = \vartheta' + \Delta_1, \qquad z'' = z + \Delta_2, \qquad t_2'' = \vartheta'' + z''.$$
So $\nu(\Delta_1) = \nu(\Delta_2) = \ell_1 > 2$. We show that there is an isomorphism of valued fields $\psi : K_+(\vartheta'', z'') \to K_+(\vartheta', z)$ over $K_+$ with $\psi(\vartheta'') = \vartheta'$ and $\psi(z'') = z$, so that $\psi(t_2'') = t_2$. (i) We have $\nu(\vartheta'' - c'_N) = \nu(\vartheta' - c'_N) = s_{N+1} - 2$ (Lemma 9.8.14, part 4), because $\nu(\Delta_1) > 2 > s_{N+1} - 2$. So $\vartheta''$ and $\vartheta'$ are limits of the pCs $(c'_N)$, which is of transcendental type over $K_+$ by Step 1(a). By Lemma 3.58.3, part 3, both elements are transcendental over $K_+$, and for each nonzero $f \in K_+[X]$ the values $\nu(f(\vartheta''))$ and $\nu(f(\vartheta'))$ are both the eventual value of $\nu(f(c'_N))$. So $\vartheta'' \mapsto \vartheta'$ gives an isomorphism of valued fields $\psi_0 : K_+(\vartheta'') \to K_+(\vartheta')$ over $K_+$. (ii) The pCs $(z_N)$ is of transcendental type over $K_+(\vartheta'')$. Let $f \in K_+(\vartheta'')[Z]$ be nonzero, and let $\psi_0f$ be the polynomial whose coefficients are the images of the coefficients of $f$. Since $z_N \in K_0 \subseteq K_+$, we have $\psi_0(f(z_N)) = (\psi_0f)(z_N)$, so $\nu(f(z_N)) = \nu((\psi_0f)(z_N))$, and this value is eventually constant by Step 1(c). (iii) We have $\nu(z'' - z_N) = \nu(z - z_N) = 1 + s_{N+1}$, because $\nu(\Delta_2) > 2$. So $z''$ is a limit of $(z_N)$. By Lemma 3.58.3, part 3, over $K_+(\vartheta'')$, the element $z''$ is transcendental over $K_+(\vartheta'')$, and $\nu(f(z''))$ is the eventual value of $\nu(f(z_N))$. By Step 1(c), the same holds for $z$ over $K_+(\vartheta')$. With (ii), $\psi_0$ extends by $z'' \mapsto z$ to the isomorphism $\psi$.

Step 3 (the distance does not change). Let $\tilde\psi$ be an extension of $\psi$ to an isomorphism of fields from the algebraic closure of $K_+(\vartheta'', z'')$ in $\mathbb{H}_+$ onto the algebraic closure of $K_+(\vartheta', z)$ in $\mathbb{H}_+$. Then $\nu \circ \tilde\psi$ is a valuation of the first algebraic closure that extends $\nu$ on $K_+(\vartheta'', z'')$, because $\psi$ preserves values. The extensions of a valuation to an algebraic closure are conjugate [Kuh-book], so $\nu \circ \tilde\psi = \nu \circ \rho$ for an automorphism $\rho$ over $K_+(\vartheta'', z'')$. Put $\psi' = \tilde\psi \circ \rho^{-1}$. Then $\nu(\psi'(a)) = \nu(a)$ for each $a$, $\psi'$ is the identity on $K_+$, $\psi'(z'') = z$ and $\psi'(t_2'') = t_2$. So $\psi'$ maps $K_+(t_2'')^{ac}$ onto $K_+(t_2)^{ac}$, and $\nu(z'' - a) = \nu(z - \psi'(a))$ for each $a \in K_+(t_2'')^{ac}$. Hence
$$D_+ = \operatorname{dist}(z'', K_+(t_2'')^{ac}).$$

Step 4 (Lemma 9.8.13 now applies). The supports of $\vartheta$, $y$, $z$ and $\Delta_1 + \Delta_2$ are the sets $\{s_n - 2\} \subset (-2, -1)$, $\{s_n\} \subset (0, 1)$, $\{1 + s_n\} \subset (1, 2)$ and $\{\ell_n\} \subset (2, 2 + 1/J)$, which are pairwise disjoint. So the coefficients of $t_2'' = \vartheta + y + z + \Delta_1 + \Delta_2$ are $1$, the $\sigma_n$, the $r_n$ and the $\alpha_n + \alpha'_n$. So $k_{\{t_2''\}}$ is the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n, \alpha_n + \alpha'_n : n \ge 1)$ in $k_+$. The family of the $\sigma_n$, $r_n$, $\alpha_n + \alpha'_n$ and $\alpha'_n$ is algebraically independent over $\mathbb{F}_2$: for each finite set of indices it generates the same field as the corresponding $\sigma_n$, $r_n$, $\alpha_n$ and $\alpha'_n$, which has the right transcendence degree. So the $\alpha'_n$ are algebraically independent over $k_{\{t_2''\}}$. The coefficient of $z''$ at $u^{\ell_n}$ is $\alpha'_n$. Lemma 9.8.13 for the field $k_+$, with $S = \{t_2''\}$, $\theta = z''$ and the exponents $\ell_n$ with the limit $2 + 1/J$, gives $\nu(z'' - a) < 2 + 1/J$ for each $a \in K_+(t_2'')^{ac}$. So $D_+ \le 2 + 1/J$.

Step 5 (the conclusion). The number $D_+$ does not depend on $J$, by Step 3. So $D_+ \le 2$. The elements $z_N \in K_0$ have $\nu(z - z_N) \to 2$, so $D \ge 2$. With $D \le D_+$ we get $D = 2$. This is part 1.

(2) By Proposition 9.17.18, part 3, $F_*$ is a field of data of T5-R, and $\operatorname{dist}(t_1, B) = \operatorname{dist}(z, B)$ for $B = K^*$ and for $B = U^{ac}$. So $\delta^{ac} = D = 2$, and $\delta^* = \operatorname{dist}(z, K^*) \ge 2$. Since $K^* \subseteq U^{ac}$, also $\delta^* \le \delta^{ac} = 2$. So $\delta^* = 2$. Let $a \in U^{ac}$, and suppose that $\nu(t_1 - a) \ge 2$. Then $\nu(t_1 - a) = 2$. The element $(t_1 - a)/u_1^2$ has the value $0$, and it lies in the field $U^{ac}(t_1)$, which is algebraic over $F$. The residue field of $F$ is $k$, so the residue field of $U^{ac}(t_1)$ is algebraic over $k$. Since $k$ is algebraically closed, it is $k$, and the residue of $(t_1 - a)/u_1^2$ is the residue of some $c \in k$. Then $\nu(t_1 - (a + cu_1^2)) > 2$, and $a + cu_1^2 \in U^{ac}$. This contradicts $\delta^{ac} = 2$. This is also Lemma 9.17.8, part 1.

(3) This is Theorem 9.17.12, part 3, in the direction "$\delta^* = \delta^{ac}$ gives $A(U) = N(U)$", which uses no hypothesis of (O).

(4) The element $t_1$ is transcendental over $U$, so $t_1 \notin K^*$. By part 2 and $K^* \subseteq U^{ac}$, each $c \in K^*$ has $\nu(t_1 - c) < 2 = \delta^*$, so $\nu(t_1 - K^*)$ has no largest element. We have $K^{*ac} = U^{ac}$, and no $a \in U^{ac}$ has $\nu(t_1 - a) \ge 2$. By Lemma 9.16.11, part 1, the type of $t_1$ over $K^*$ is not algebraic. Since $\nu(t_1 - K^*)$ has no largest element, it is transcendental (Definition 3.58.2). $\square$

For $J = 1$ the perturbation has the exponents $\ell_n = 2 + s_n$, with $\ell_1 = 4 - \sqrt2 \approx 2.586$ and $\ell_2 = 2\sqrt2 \approx 2.828$. Each $J$ gives only the bound $2 + 1/J$. The exact value $2$ comes from the fact that $D_+$ is the same for all $J$.

**Corollary 9.18.2 (the field $F_*$ lies in cell 3).** In $F_*$ put $b_N = t_2^2 + t_2 + z_N^2 + z_N \in U$. Then $(b_N)$ is a pCs in $U$ of transcendental type with the limit $t_1$, and $\nu(t_1 - b_N) = 1 + s_{N+1}$. The element $t_1$ has transcendental type over $U = k(x, t_2)$, and $\operatorname{dist}(t_1, U) = 2$. So $(t_2, t_1)$ is a good pair with $F_* = k(x, t_2, t_1)$, and $F_*$ lies in cell 3. Corollary 3.59.11 gives M($F_*$) again. This answers Question 9.8.17: yes.

Status: a result of this project, relative to Theorem 9.18.1. It comes from the round 13 research notes, and the referee report on them checked it. It is condition H1 of the remarks after Theorem 9.8.15. M($F_*$) was already known (Theorem 9.8.15, part 6), so only the cell of $F_*$ changes. Section 9.20 gives a second proof, with no use of the constants of $k_*$ in the upper bound (Theorem 9.20.17 and Example 9.20.21). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* In characteristic $2$ the map $X \mapsto X^2 + X$ is additive. So $t_2^2 + t_2 = (\vartheta'^2 + \vartheta') + (z^2 + z) = t_1 + z^2 + z$, and
$$t_1 - b_N = (z - z_N)^2 + (z - z_N).$$
Since $\nu(z - z_N) = 1 + s_{N+1} > 0$ (Lemma 9.8.14, part 3), this element has the value $1 + s_{N+1}$. In the same way $b_M - b_N = (z_M - z_N)^2 + (z_M - z_N)$ has the value $1 + s_{N+1}$ for $M > N$. So $(b_N)$ is a pCs in $U$ with the limit $t_1$, and its values increase to $2$. By Theorem 9.18.1, part 2, each $a \in U^{ac}$ has $\nu(t_1 - a) < 2$. So $\operatorname{dist}(t_1, U) = 2$, the values $1 + s_{N+1}$ are cofinal in $\nu(t_1 - U)$, and each element algebraic over $U$ has a value of difference with $t_1$ below $\operatorname{dist}(t_1, U)$. Lemma 9.6.1, part 2, gives the transcendental type of $t_1$ over $U$. By Lemma 3.58.4, parts 2 and 3, the cofinal pCs $(b_N)$ is of transcendental type over $U$, and $t_1$ is transcendental over $U$. So $(t_2, t_1)$ is a good pair in the sense of Section 9.1, with $t_2, t_1 \in F_*$ and $F_* = k(x, t_2, t_1)$. By Theorem 9.8.15, part 1, $F_*$ is in neither cell 1 nor cell 2, so it lies in cell 3. The elements $u_1, u_2, t_2, t_1$ are algebraically independent over $k$, the values $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$, and $F_*$ has rank one and the residue field $k$. So Corollary 3.59.11 with $(y_1, y_2) = (t_2, t_1)$ gives M($F_*$). $\square$

Condition H1 asks that $\zeta = z^2 + z$ have transcendental type over $K_0(t_2)$. We have $\zeta = t_1 - (t_2^2 + t_2)$ with $t_2^2 + t_2 \in K_0(t_2)$, and a translation by an element of the base does not change the type. So Corollary 9.18.2 is condition H1. The other condition of the remarks after Theorem 9.8.15, that $\vartheta'$ have transcendental type over $K_0(z)$, stays open. The proof of Theorem 9.18.1 shows why Section 9.8 could not see condition H1: the coefficients of $z$ also occur in $t_2$.

So $F_*$ is not a test field for cell 4 or for (O). By Example 9.11.16 it was already known that $F_*$ is not in (O). The gap of $F_*$ at the base $E$ (Proposition 9.17.18, part 1) occurs in a field of cell 3. Cell 4 still contains no known field, and Question 9.8.26 stays open.

**Example 9.18.3 (the first approximations of $t_1$ in $F_*$).** We have $s_1 = 2 - \sqrt2$, $s_2 = 2\sqrt2 - 2$ and $s_3 = 1 - (\sqrt2 - 1)^3 = 8 - 5\sqrt2 \approx 0.929$. The element $\tau_1 = u_1u^{-(\sqrt2 - 1)}$ is $u^{2 - \sqrt2} = u_1^2u_2^{-1}$, so $z_1 = r_1u_1^3u_2^{-1}$, with the value $1 + s_1 = 3 - \sqrt2 \approx 1.586$. Then $b_1 = t_2^2 + t_2 + r_1^2u_1^6u_2^{-2} + r_1u_1^3u_2^{-1}$, and
$$\nu(t_1 - b_1) = 1 + s_2 = 2\sqrt2 - 1 \approx 1.828, \qquad \nu(t_1 - b_2) = 1 + s_3 = 9 - 5\sqrt2 \approx 1.929.$$
The values increase to $2$, and by Theorem 9.18.1 no element of $U^{ac}$ reaches the value $2$.

Status: a computation.

### The gap as a Frobenius limit

Now let $F$ be any field of the data of T5-R, and let $U = k(x, t_2)$. Proposition 9.17.13 turns a gap $\delta^* < \delta^{ac}$ into an Artin-Schreier step of degree $p$ over a finite extension $N'$ of $K^*$. The field $N'$ is perfect, so it is far from the separable extensions of $N(U)$ that the exclusions of (O) can see. We first bring the step down to a finite extension of $N(U)$. The price is a purely inseparable step. Then we show that this price is unavoidable: tame extensions do not change distances, so the whole gap comes from the perfect hull, and $\delta^*$ is a limit of distances of the powers $t_1^q$.

We use one fact on separable extensions. Let $L/K$ be a separable algebraic extension of fields of characteristic $p$. Then $L = K \cdot L^p$, so $L = K \cdot L^q$ for each $q$, and $L^{1/q} = L \cdot K^{1/q}$ (Exercise 4).

**Proposition 9.18.4 (the Artin-Schreier step over a finite extension of $N(U)$).** Assume the data of T5-R and $\delta^* < \delta^{ac}$. Let $N'$ and $b$ be as in Proposition 9.17.13, and write $N'(b) = N'(\theta)$ with $\theta^p - \theta = A \in N'$ and $b = \sum_{i < p}b_i\theta^i$ with $b_i \in N'$. Then there are a finite separable extension $U_2'$ of $N(U)$ inside $U^{sep}$ and a power $q$ of $p$ with these properties, where $N'' = U_2'^{1/q}$.

1. $N''$ is a finite extension of $N(U)$, $N'' \subseteq N'$, and $A, b_0, \dots, b_{p-1} \in N''$. Also $\theta \notin N''$, so $N''(\theta)/N''$ is Galois of degree $p$, and $b \in N''(\theta) \setminus N''$.
2. $\kappa_{N''}(b) = \delta^*$, $\operatorname{dist}(t_1, N'') \le \delta^*$, and $\nu(t_1 - b) > \kappa_{N''}(b)$.
3. $b$ and $\theta$ lie in $h(N''(t_1))$, and $h(N''(t_1)) \subseteq N'' \cdot F^h$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. The notes use [Kuh10c, Lemma 2.21] for the Krasner step, and we use Krasner's lemma in its place. Part 2 claims only $\operatorname{dist}(t_1, N'') \le \delta^*$, which is all that we use. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $N'$ is a perfect tame base (Lemma 9.17.1, part 2), and $N'(b)/N'$ is Galois of degree $p$. So Lemma 9.17.1, part 3, gives $\theta$ and $A$, and $1, \theta, \dots, \theta^{p-1}$ is a basis of $N'(\theta)$ over $N'$, which gives the $b_i$.

The field $N'$ is finite over the perfect field $K^*$, so $N' = K^*(c_0)$ for an element $c_0$ that is separable over $K^*$. The minimal polynomial of $c_0$ over $K^*$ has finitely many coefficients, so they lie in $(U^r)^{1/q_0}$ for some $q_0$. Raise them to the power $q_0$. This gives a separable polynomial over $U^r$ with the root $c = c_0^{q_0}$, because the Frobenius map is an isomorphism of fields. So $c$ is separable over $U^r$. The element $c_0$ is separable over $K^*(c)$, and it is purely inseparable over $K^*(c)$, because $c_0^{q_0} = c$. So $c_0 \in K^*(c)$, and $N' = K^*(c)$. The field $U^r(c)$ is separable algebraic over $U^r$, so $(U^r(c))^{1/q} = U^r(c) \cdot (U^r)^{1/q}$ for each $q$, and the union over $q$ gives $(U^r(c))^{1/p^\infty} = K^*(c) = N'$.

So there is one power $q$ of $p$ such that $A^q$ and the $b_i^q$ lie in $U^r(c)$. Each of these $p + 1$ elements is a polynomial in $c$ with coefficients in $U^r$. These finitely many coefficients lie in a finite subextension $T$ of $U^r/N(U)$. Put $U_2' = T(c)$. It is a finite separable extension of $N(U)$, because $T$ is finite and separable over $N(U)$ and $c$ is separable over $U^r$. Put $N'' = U_2'^{1/q}$. Then $A, b_i \in N''$. Each $a \in N''$ has $a^q \in U^r(c)$, so $a \in N'$. Hence $N'' \subseteq N'$.

The field $U = k(x, t_2)$ has the transcendence degree $m + 1$ over the perfect field $k$, so $[U : U^p] = p^{m+1}$, and a $p$-basis $\mathcal{B}$ of $U$ has $m + 1$ elements. Let $L$ be a separable algebraic extension of $U$. Then $L = U \cdot L^p = L^p(\mathcal{B})$. A linear relation over $L^p$ between the monomials of $\mathcal{B}$ involves finitely many elements of $L$, so it holds over $L_0^p$ for a finite subextension $L_0$ of $L/U$. By Lemma 9.8.18, $\mathcal{B}$ is $p$-independent in $L_0$, so there is no such relation. So $\mathcal{B}$ is a $p$-basis of $L$, and $[L : L^p] = p^{m+1}$. This applies to $L = U_2'$, which is separable algebraic over $U$. The Frobenius map $a \mapsto a^q$ is an isomorphism from $N''$ onto $U_2'$ that maps $U_2'$ onto $U_2'^q$. So $[N'' : U_2'] = [U_2' : U_2'^q] = q^{m+1}$, and $N''$ is finite over $N(U)$.

Since $N'(\theta) \ne N'$, we have $\theta \notin N'$, so $\theta \notin N''$. The roots of $X^p - X - A$ are $\theta + i$ with $i \in \mathbb{F}_p$, and none of them lies in $N''$. So $X^p - X - A$ is irreducible over $N''$ [Lan02, Chapter VI, Theorem 6.4], and $N''(\theta)/N''$ is Galois of degree $p$. Its group acts by $\theta \mapsto \theta + i$ and fixes the $b_j$. So the conjugates of $b$ over $N''$ are the elements $\sum_jb_j(\theta + i)^j$ with $i \in \mathbb{F}_p$. These are also the conjugates of $b$ over $N'$. So $\kappa_{N''}(b) = \kappa_{N'}(b) = \delta^*$. Since $N'' \subseteq N'$, we get $\operatorname{dist}(t_1, N'') \le \operatorname{dist}(t_1, N') = \delta^*$, and $\nu(t_1 - b) > \delta^*$ by Proposition 9.17.13. If $b \in N''$, then $\nu(t_1 - b) \le \operatorname{dist}(t_1, N'') \le \delta^*$, a contradiction. So $b \notin N''$. This proves parts 1 and 2.

(3) The field $U_2'$ is algebraic over the henselian field $N(U)$, so it is henselian, and so is its algebraic extension $N''$. Put $H = h(N''(t_1))$. The element $b$ is separable algebraic over $N''$, so over $H$, and its conjugates over $H$ are among its conjugates over $N''$. So $\nu(t_1 - b) > \kappa_{N''}(b) \ge \nu(b - b')$ for each conjugate $b' \ne b$ of $b$ over $H$. Krasner's lemma (Theorem 4.2.9) over $H$ gives $b \in H$. We have $N'' \subsetneq N''(b) \subseteq N''(\theta)$, because $b \notin N''$, and $[N''(\theta) : N'']$ is the prime $p$. So $N''(b) = N''(\theta)$, and $\theta \in H$. The field $N'' \cdot F^h$ is algebraic over the henselian field $F^h$, so it is henselian, and it contains $N''(t_1)$. So it contains $H$. $\square$

So a gap gives one Artin-Schreier step of degree $p$ over the finite extension $N''$ of $N(U)$. The field $N''$ is not separable over $N(U)$ in general, and it need not lie in $F^h$.

**Remark 9.18.5 (the separable level, at the price of $t_1^q$).** The Frobenius map $a \mapsto a^q$ is an isomorphism of fields from $N''(\theta)$ onto $U_2'(\theta^q)$, and it multiplies values by $q$. So $\theta^q$ is a root of $X^p - X - A^q$ with $A^q \in U_2'$, $b^q \in U_2'(\theta^q)$, and
$$\nu(t_1^q - b^q) = q\nu(t_1 - b) > q\delta^* = \kappa_{U_2'}(b^q).$$
So $b^q$ is a strict Krasner approximant of $t_1^q$ over the finite separable extension $U_2'$ of $N(U)$, and $\theta^q \in h(U_2'(t_1^q))$. This is a statement about the field $K_0(t_1^q, t_2)$, not about $F$. The field $F$ is a purely inseparable extension of degree $q$ of $K_0(t_1^q, t_2)$. Lemma 3.45.8 moves M only along finite subextensions of a henselization, which are separable. The step $K_0(t_1^q, t_2) \subset F$ is not dense on (O2) (Proposition 9.27.28), so Question 3.45.16 does not cover it. At full $p$-degree $F$ has no dense subfield over which it is inseparable (Section 9.72). So this form of the step changes the problem.

Status: a remark. It comes from the round 13 research notes, and the referee report on them checked it.

The next lemma says that tame algebraic extensions do not move an element closer. Its proof uses a valuation basis.

**Lemma 9.18.6 (tame invariance).** Let $K'$ be a henselian field of rank one with an algebraically closed residue field, let $y \in \mathbb{M}$ with $K'(y)/K'$ immediate, and let $L$ be a field with $K' \subseteq L \subseteq K'^r$, where $K'^r$ is the absolute ramification field of $K'$.

1. For each $c \in L$ there is $c_0 \in K'$ with $\nu(y - c_0) \ge \nu(y - c)$. So the sets $\nu(y - L)$ and $\nu(y - K')$ have the same upper bounds, $\operatorname{dist}(y, L) = \operatorname{dist}(y, K')$, and if $\nu(y - K')$ has no largest element, then $y \notin L$ and $\nu(y - L)$ has no largest element.
2. $L^{ac} = K'^{ac}$. If $\nu(y - K')$ has no largest element and $\operatorname{dist}(y, K') < \infty$, then $y$ has algebraic type over $L$ if and only if it has algebraic type over $K'$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it after a repair, which we apply: the notes allow any subfield $L$ of $K'^r$, and the lemma needs $K' \subseteq L$. For example, for $L = \mathbb{F}_p$ part 1 gives only $\operatorname{dist}(y, L) \le \operatorname{dist}(y, K')$ (Exercise 3). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The element $c$ lies in a finite subextension $L_0$ of $K'^r/K'$. This extension is tame, and the residue field of $K'$ is algebraically closed. So $L_0/K'$ has no residue extension and no defect, and $[L_0 : K'] = e$ is the index of $\nu K'$ in $\nu L_0$, with $p \nmid e$. Choose $\pi_0 = 1, \pi_1, \dots, \pi_{e-1}$ in $L_0$ whose values lie in the $e$ distinct cosets of $\nu K'$ in $\nu L_0$. For $c_i \in K'$, the nonzero terms $c_i\pi_i$ have values in distinct cosets, so these values are distinct and $\nu(\sum_ic_i\pi_i) = \min_i\nu(c_i\pi_i)$. So the $\pi_i$ are linearly independent over $K'$, and they form a basis of $L_0$. Write $c = \sum_{i < e}c_i\pi_i$ with $c_i \in K'$. The coordinate $c_0$ is an element of $K'$, because $\pi_0 = 1$. Then
$$y - c = (y - c_0) - \sum_{i \ge 1}c_i\pi_i.$$
If $y = c_0$, the claim holds. Otherwise $\nu(y - c_0)$ lies in $\nu K'(y) = \nu K'$, because $K'(y)/K'$ is immediate. Each $\nu(c_i\pi_i)$ with $i \ge 1$ and $c_i \ne 0$ lies outside $\nu K'$, and these values lie in distinct cosets. So all the values on the right side are distinct, and $\nu(y - c) = \min(\nu(y - c_0), \nu(c_i\pi_i) : i \ge 1) \le \nu(y - c_0)$.

Since $K' \subseteq L$, each value $\nu(y - c_0)$ with $c_0 \in K'$ lies in $\nu(y - L)$. With the first claim, the two sets have the same upper bounds, and the distances agree. Let $\nu(y - K')$ have no largest element. If $y \in L$, the first claim with $c = y$ gives $c_0 \in K'$ with $y = c_0$, and then $\nu(y - K')$ has the largest element $\infty$. So $y \notin L$. For $c \in L$, take $c_0$ as in the first claim, and take $c_1 \in K'$ with $\nu(y - c_1) > \nu(y - c_0)$. Then $\nu(y - c_1) > \nu(y - c)$. So $\nu(y - L)$ has no largest element.

(2) The field $L$ is algebraic over $K'$ and contains $K'$, so $L^{ac} = K'^{ac}$. By part 1, Lemma 9.16.11 applies over $L$ and over $K'$. By its part 1, the type over $B$ is algebraic if and only if some $a \in B^{ac}$ has $\nu(y - a) \ge \operatorname{dist}(y, B)$. For $B = L$ and $B = K'$ the fields $B^{ac}$ and the distances agree. $\square$

**Proposition 9.18.7 (the Frobenius formula for $\delta^*$).** Assume the data of T5-R, and let $U = k(x, t_2)$.

1. For each power $q$ of $p$, $\operatorname{dist}(t_1, (U^r)^{1/q}) = q^{-1}\operatorname{dist}(t_1^q, U)$.
2. The sequence $p^{-l}\operatorname{dist}(t_1^{p^l}, U)$ is nondecreasing, and
$$\delta^* = \sup_qq^{-1}\operatorname{dist}(t_1^q, U) = \lim_{l \to \infty}p^{-l}\operatorname{dist}(t_1^{p^l}, U).$$
3. $q^{-1}\operatorname{dist}(t_1^q, U^{ac}) = \delta^{ac}$ for each $q$.
4. $A(U) = N(U)$ if and only if $\lim_lp^{-l}\operatorname{dist}(t_1^{p^l}, U) = \delta^{ac}$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. Parts 1 to 3 use no hypothesis of (O). Part 4 is Theorem 9.17.12, part 3. Its direction "$A(U) = N(U)$ gives the equality" was relative to [Ax70, p. 417]. It no longer needs [Ax70]: Theorem 9.17.12, part 3, now uses the density of Lemma 9.17.8, part 2, which has an elementary proof. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The Frobenius map $a \mapsto a^q$ is a bijection from $(U^r)^{1/q}$ onto $U^r$, and $\nu(t_1^q - a^q) = q\nu(t_1 - a)$. So $\operatorname{dist}(t_1, (U^r)^{1/q}) = q^{-1}\operatorname{dist}(t_1^q, U^r)$. This is Lemma 9.6.3, part 1, applied $l$ times for $q = p^l$. The field $N(U)$ is henselian of rank one with the residue field $k$, and $N(U)(t_1^q) \subseteq F^h$ is immediate over $N(U)$, because $F^h$ and $N(U)$ are immediate over $K_0$. Lemma 9.18.6, part 1, with $K' = N(U)$, $L = U^r$ and $y = t_1^q$ gives $\operatorname{dist}(t_1^q, U^r) = \operatorname{dist}(t_1^q, N(U))$. The valuation has rank one, so $N(U)$ lies in the completion of $U$, and $U$ is dense in $N(U)$. For $c \in N(U)$ take $c' \in U$ with $\nu(c - c') > \nu(t_1^q - c)$. Then $\nu(t_1^q - c') \ge \nu(t_1^q - c)$. So $\operatorname{dist}(t_1^q, N(U)) = \operatorname{dist}(t_1^q, U)$.

(2) The fields $(U^r)^{1/q}$ increase with $q$, and their union is $K^*$. So the numbers of part 1 are nondecreasing along $q = p^l$, and their supremum is $\operatorname{dist}(t_1, K^*) = \delta^*$.

(3) The field $U^{ac}$ is perfect, so $(U^{ac})^{1/q} = U^{ac}$, and the argument of part 1 gives $\operatorname{dist}(t_1, U^{ac}) = q^{-1}\operatorname{dist}(t_1^q, U^{ac})$.

(4) By part 2 the limit is $\delta^*$. Theorem 9.17.12, part 3, says $A(U) = N(U)$ if and only if $\delta^* = \delta^{ac}$. $\square$

Two consequences. First, let $F$ lie in cell 4. Then the first term is below the target: $\operatorname{dist}(t_1, U) < \delta^{ac}$. Indeed, by Theorem 9.11.10, part 1, $\operatorname{dist}(t_1, U) = \lambda'_2 < \infty$, and $\nu(t_1 - U)$ has no largest element, because $N(U)(t_1)/N(U)$ is immediate and $t_1 \notin U$. By Corollary 9.16.12, part 1, $t_1$ has algebraic type over $U$. Lemma 9.16.11, part 1, gives $a \in U^{ac}$ with $\nu(t_1 - a) \ge \operatorname{dist}(t_1, U)$, and Lemma 9.17.8, part 1, gives $\nu(t_1 - a) < \delta^{ac}$. Second, if for some $q$ the element $t_1^q$ has transcendental type over $U$ with $\operatorname{dist}(t_1^q, U) < \infty$, then Lemma 9.6.1, part 3, with $L' = U^{ac}$ gives $\operatorname{dist}(t_1^q, U^{ac}) = \operatorname{dist}(t_1^q, U)$. So the term of index $q$ is already $\delta^{ac}$ by part 3, and $A(U) = N(U)$ by part 4. So a gap means that every power $t_1^q$ has algebraic type over $U$ and that the Frobenius limit stays below $\delta^{ac}$.

**Remark 9.18.8 (Proposition 9.5.2 does not apply in general).** Section 9.17 planned to turn the step of Proposition 9.18.4 into a polynomial of Setting S on side 2 by Proposition 9.5.2, part 2 (Question 9.17.22, strategy, step 2). On side 2 the base is $U$ and the element is $t_1$ (Theorem 9.11.10, part 2). Proposition 9.5.2, part 2, then needs three inputs: the degree $d$ of the algebraic type of $t_1$ over $U$ is $p$; there is a constant $b_1$ in the base $U$ itself such that $X^p - X - b_1$ has no root in $N(U)$; and a generator $t'$ of $F$ over $U$ has $\nu(\wp(t') - b_1) > 0$, which in practice needs an approximant of $t_1$ that is affine in the Artin-Schreier root. Proposition 9.18.4 gives a constant $A$ in $N''$, which is in general not in $U$ and not even in $U^{sep}$. Remark 9.18.5 gives the constant $A^q \in U_2'$, but for $t_1^q$. Neither gives an approximant that is affine in $\theta$, and neither controls $d$. Proposition 9.5.2, part 2, has no form with the constant in a finite extension of $N(U)$: over $U_2'$ it would give a polynomial over $U_2'$, and Setting S is defined over the base of the data. Section 9.5 says after Proposition 9.5.2 that it is not known whether each case with $d = p$ has an element $b_1$. So step 2 of that strategy fails in general.

Status: a remark. It comes from the round 13 research notes, and the referee report on them checked it.

The special case where all inputs are present gives a polynomial of Setting S. We state what we can prove about it.

**Proposition 9.18.9 (the affine case over $N(U)$).** Let $F$ lie in cell 4, and assume $\delta^* < \delta^{ac}$. Assume that in Proposition 9.18.4 we can take $q = 1$ and $U_2' = N(U)$, so that $A, b_0, \dots, b_{p-1} \in N(U)$. Assume also that the degree $d$ of the algebraic type of $t_1$ over $U$ is $p$, and that $b = b_0 + b_1\theta$ with $b_1 \ne 0$ and $\delta^* \ge \nu(b_1)$.

1. $\theta \in A(U) \setminus N(U)$.
2. Let $A' \in U$ with $\nu(A - A') > 0$. There is $e \in N(U)$ with $\nu(e) > 0$ and $e^p - e = A' - A$. The element $\theta' = \theta + e$ lies in $F^h$, it is a root of $g_1 = X^p - X - A'$, and $g_1$ has no root in $N(U)$.
3. There are $b_0', b_1' \in U$ with $b_1' \ne 0$ such that $t_1' = (t_1 - b_0')/b_1'$ has $\nu(t_1' - \theta') > 0$ and $\nu(\wp(t_1') - A') > 0$.
4. $g_1$ is a polynomial of Setting S for the data with $t_1$ and $t_2$ exchanged and the generator $t_1'$, and (K) holds at the root $\theta' \in F^h$. For the generator $t_1$ the corresponding root is $b_1'\theta' + b_0' \in F^h$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. The referee report adds that on (O2) the four hypotheses cannot all hold, because $\theta'$ would be a root of condition H2 on side 2. We do not prove this, and we weaken the statement. A root of condition H2 on side 2 is a root $\eta' \in F^h$ of a polynomial $P(X) - t_2$ of Setting S with a monic $P \in k(x)[X]$ such that $t_1 - \eta'$ is dense or of transcendental type over $K_0(\eta')$. The polynomial $g_1$ has this form only if $A' - t_2 \in k(x)$, and the condition on $t_1 - \eta'$ is not shown. So Theorem 9.11.10, part 4, does not apply, and whether the case of the proposition occurs on (O2) is open. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) With $q = 1$ and $U_2' = N(U)$ we have $N'' = N(U)$. By Proposition 9.18.4, part 3, $\theta \in h(N(U)(t_1)) \subseteq F^h$. The element $\theta$ is algebraic over $U$, and $\theta \notin N(U)$ by Proposition 9.18.4, part 1. So $\theta \in A(U) \setminus N(U)$.

(2) The field $U$ is dense in $N(U)$, so $A'$ exists. The polynomial $X^p - X - (A' - A)$ has the reduction $X^p - X$, which has the simple root $0$. Hensel's lemma in $N(U)$ gives a root $e$ with $\nu(e) > 0$. Then $\theta'^p - \theta' = A + (A' - A) = A'$, and $\theta' \in F^h$. The roots of $g_1$ are $\theta' + i$ with $i \in \mathbb{F}_p$. Since $e + i \in N(U)$ and $\theta \notin N(U)$, none of them lies in $N(U)$.

(3) Put $y = (t_1 - b)/b_1$. By Proposition 9.18.4, part 2, $\nu(y) = \nu(t_1 - b) - \nu(b_1) > \delta^* - \nu(b_1) \ge 0$. So $t_1 = b_0 + b_1(\theta + y)$. Choose $b_0', b_1' \in U$ by density with $\nu(b_1 - b_1') > \nu(b_1) + \max(0, -\nu(\theta))$ and $\nu(b_0 - b_0') > \nu(b_1)$. Then $b_1' \ne 0$, $\nu(b_1') = \nu(b_1)$, and $\nu(b_1/b_1' - 1) > \max(0, -\nu(\theta))$. A direct computation gives
$$t_1' - \theta' = \Big(\frac{b_1}{b_1'} - 1\Big)(\theta + y) + y + \frac{b_0 - b_0'}{b_1'} - e.$$
Here $\nu(\theta + y) \ge \min(\nu(\theta), \nu(y)) \ge \min(\nu(\theta), 0)$, so the first term has a positive value. The other three terms have positive values by the choices. So $\nu(t_1' - \theta') > 0$. Since $\wp$ is additive, $\wp(t_1') - A' = \wp(t_1' - \theta')$. For $w = t_1' - \theta'$ with $\nu(w) > 0$ we have $\nu(w^p - w) = \nu(w) > 0$.

(4) By Theorem 9.11.10, part 2, the data with $t_1$ and $t_2$ exchanged are in Setting S over $U$, with $t_1$ of algebraic type of degree $d = p$. The element $t_1'$ is a generator of $F$ over $U$, so by Proposition 9.5.1 it is again in Setting S over $U$ with $d = p$. By part 2, $g_1$ has no root in $N(U)$, and by part 3, $\nu(\wp(t_1') - A') > 0$. So Proposition 9.5.2, part 2, says that $g_1$ is a polynomial of Setting S for $t_1'$ that satisfies (K) for one of its roots. Its proof shows that this root is the unique root $s$ with $\nu(t_1' - s) > 0$, and this is $\theta'$ by part 3. Proposition 9.5.1 with $\mu(X) = b_1'X + b_0'$ moves this to the generator $t_1$ and the root $b_1'\theta' + b_0'$. $\square$

### Finite extensions of $N(U)$ inside $A(U)$ on (O2)

On (O2) there is no root of condition H2, and the exclusion behind this fact uses data $(B, \eta)$ with $\eta \in F^h$ (Theorem 9.10.16, part 5). We apply the same exclusion to the finite subextensions of $A(U)$. They are henselizations of rational function fields, and over each of them $t_1$ keeps its algebraic type.

**Lemma 9.18.10 (finite subextensions of $A(U)$ on (O2)).** Let $F$ lie in (O2), let $U = k(x, t_2)$, and let $N$ be a field with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$.

1. There is $V \in N$, transcendental over $K_0$, with $N = h(K_0(V))$ and $\operatorname{dist}(V, K_0) < \infty$.
2. $t_1$ has algebraic type over $K_0(V)$ and over $N$, and $\operatorname{dist}(t_1, N) < \delta^{ac}$.

The same holds with $t_1$, $t_2$ and $U$ replaced by $t_2$, $t_1$ and $E$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it after three repairs of wording, which we apply: we use $\operatorname{dist}(t_2, K_0) \le \lambda_2$ in place of an equality, we apply Theorem 3.58.7 to the function field $K_0(V, t_1)$, and we cite Lemma 9.17.8, part 1, for the strict inequality. We pass from $K_0(V)$ to $N$ by density and Lemma 9.16.11, part 1. If FIN fails at $U$, Corollary 9.16.16, part 1, already gives the type over $N$. The lemma is new when FIN holds, and then it applies to $N = A(U)$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.16.2, part 1, $A(U)$ is separable over $N(U)$. So $N = N(U)(a)$ for an element $a$ that is separable algebraic over $U$. Put $F' = U(a)$. It is a finite separable extension of $k(x, t_2)$, and it is immediate over $k(x, t_2)$, because $F' \subseteq F^h$ and $F^h/K_0$ is immediate. The element $t_2$ is transcendental over $K_0^h$, and $K_0^h(t_2) \subseteq F^h$ is immediate over $K_0^h$. Since $K_0$ is dense in $K_0^h$ and $K_0 \subseteq E$, we have $\operatorname{dist}(t_2, K_0^h) = \operatorname{dist}(t_2, K_0) \le \lambda_2$, and $\lambda_2 < \infty$ in the data of T5-R. By Theorem 9.2.4, $m \ge 2$. The field $k$ is algebraically closed, and $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ (Definition 9.1.1). So Theorem 4.1.2, part 1, with $t = t_2$ and the field $F'$, gives $V \in F'^h$, transcendental over $k(x)$, with $F'^h = h(k(x, V))$ and $\operatorname{dist}(V, k(x)) < \infty$. Inside $F^h$ we have $F'^h = N(U)(a) = N$.

(2) The field $N$ contains $t_2$, so $t_2 \in h(K_0(V)) \subseteq h(K_0(t_1, V))$, and $F \subseteq h(E(V))$. So $B = E$ and $\eta = V$ satisfy the hypotheses of Theorem 9.10.16, part 5: $k \subseteq E \subseteq F$, $\operatorname{trdeg}(K_0(E)/K_0) = 1$, $V \in F^h$ and $F \subseteq h(E(V))$. That result says that M($K_0(t_1, V)$) does not hold. The field $K_0(V)$ is in Setting RF: $V$ is transcendental over $K_0$, and $K_0(V) \subseteq F^h$ is immediate over $K_0$, so it has rank one, the value group of $K_0$ and the residue field $k$. So M($K_0(V)$) holds by Theorem 3.47.2, part 3. The element $V$ is algebraic over $U$, and $t_1$ is transcendental over $U^{ac}$, so $t_1$ is transcendental over $K_0(V)$. By the trichotomy of the Setting of Section 9.7, $t_1$ is dense over $K_0(V)$, or of transcendental type over $K_0(V)$, or of algebraic type over $K_0(V)$. In the first two cases Theorem 3.58.7, applied to the valued function field $K_0(V, t_1)$ over $K_0(V)$, with Remark 3.58.8 in the dense case, gives M($K_0(V, t_1)$). This is a contradiction. So $t_1$ has algebraic type over $K_0(V)$.

The valuation has rank one, so $K_0(V)$ is dense in $N = h(K_0(V))$. As in the proof of Proposition 9.18.7, part 1, the sets $\nu(t_1 - K_0(V))$ and $\nu(t_1 - N)$ have the same upper bounds, and each element of the second set is at most an element of the first. The set $\nu(t_1 - K_0(V))$ has no largest element, because $t_1$ has algebraic type over $K_0(V)$, so the second set has none either. By Theorem 9.10.16, part 5, with $B = U$ and $\eta = t_1$, we have $\delta^{ac} < \infty$, so both distances are finite. Also $N^{ac} = K_0(V)^{ac} = U^{ac}$. By Lemma 9.16.11, part 1, over $K_0(V)$ some $a \in U^{ac}$ has $\nu(t_1 - a) \ge \operatorname{dist}(t_1, K_0(V)) = \operatorname{dist}(t_1, N)$, and by the same lemma over $N$, $t_1$ has algebraic type over $N$. By Lemma 9.17.8, part 1, $\nu(t_1 - a) < \delta^{ac}$. So $\operatorname{dist}(t_1, N) < \delta^{ac}$.

The last claim follows from the same proof for the data with $t_1$ and $t_2$ exchanged. These data lie in cell 4, and the class (O) and the invariant $\tau(F)$ do not change under the exchange (Theorem 9.11.10, part 3). $\square$

**Corollary 9.18.11 (where the type changes).** Let $F$ lie in (O2), and let FIN hold at $U = k(x, t_2)$.

1. $t_1$ has algebraic type over $A(U)$. For each field $L$ with $A(U) \subseteq L \subseteq A(U) \cdot U^r$, $t_1$ has algebraic type over $L$, and $\operatorname{dist}(t_1, L) = \operatorname{dist}(t_1, A(U)) < \delta^{ac}$.
2. $\operatorname{dist}(t_1, A(U) \cdot K^*) = \delta^{ac}$, and $t_1$ has transcendental type over $A(U) \cdot K^*$.
3. $A(U) \cdot K^*$ is the perfect hull of $A(U) \cdot U^r$.

For every field of the data of T5-R, with or without FIN, the sequence $p^{-l}\operatorname{dist}(t_1^{p^l}, A(U))$ is nondecreasing, and its limit is $\delta^{ac}$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. Part 2 and the last sentence were relative to [Ax70, p. 417]. They no longer need [Ax70]: part 2 uses Theorem 9.17.10 and Theorem 9.17.12, parts 1 and 2, and the last sentence uses Theorem 9.17.10 and Theorem 9.17.12, part 1, which now have proofs without [Ax70]. The notes say "in any case" for a display that holds with and without FIN; we keep this only for the last sentence, which does not use the form $A(U) = h(K_0(V))$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By FIN, Lemma 9.18.10 applies to $N = A(U)$. It gives the algebraic type of $t_1$ over $A(U)$ and $\operatorname{dist}(t_1, A(U)) < \delta^{ac}$. The field $A(U)$ is relatively algebraically closed in the henselian field $F^h$, so it is henselian. It has rank one and the residue field $k$, and $A(U)(t_1) \subseteq F^h$ is immediate over $A(U)$. For an algebraic extension $L'$ of a henselian field $K$, the compositum of $L'$ with a tame extension of $K$ is tame over $L'$ [Kuh-book]. So $A(U) \cdot U^r$ lies in the absolute ramification field of $A(U)$. Lemma 9.18.6 with $K' = A(U)$ and $y = t_1$ gives the claims for $L$.

(2) By Theorem 9.17.10, $A(U) \cdot K^* = \operatorname{IC}(K^*(t_1)/K^*)$. Theorem 9.17.12, parts 1 and 2, give the distance $\delta^{ac}$ and the transcendental type, since $\delta^{ac} < \infty$ on (O2).

(3) The field $A(U) \cdot U^r$ is separable algebraic over $U^r$. So its $q$-th root field is $A(U) \cdot U^r \cdot (U^r)^{1/q}$, and the union over $q$ is $A(U) \cdot K^*$.

For the last sentence, the field $A(U)$ is henselian of rank one with the residue field $k$ in every case, and $A(U) \cdot U^r$ lies in its absolute ramification field. The proof of Proposition 9.18.7, parts 1 and 2, with $A(U)$ in place of $N(U)$ and $A(U) \cdot U^r$ in place of $U^r$, shows that the sequence is nondecreasing with the supremum $\operatorname{dist}(t_1, A(U) \cdot K^*)$, by the identity of part 3, which uses no FIN. Here the density step is not needed, because we compute the distance to $A(U)$ itself. Theorem 9.17.12, part 1, and Theorem 9.17.10 give $\operatorname{dist}(t_1, A(U) \cdot K^*) = \delta^{ac}$. $\square$

So under FIN the whole change from algebraic to transcendental type happens in the perfect hull of $A(U) \cdot U^r$. No tame or separable data over $A(U)$ see the gap. With Proposition 9.18.7, on (O2) with FIN we have $A(U) = h(K_0(V))$ and
$$A(U) = N(U) \iff \lim_{l \to \infty}p^{-l}\operatorname{dist}(t_1^{p^l}, U) = \delta^{ac}.$$

**Remark 9.18.12 (why the exclusions of (O) do not reach the Frobenius limit).** Section 9.17 planned to compare the step of Proposition 9.18.4 with the exclusion of condition H2 on (O2). Three obstructions stand in the way. They do not have the same weight.

1. Location. The root $\theta$ lies over $N''$, which is not separable over $N(U)$ and in general not inside $F^h$. Theorem 9.4.6 and Theorem 9.10.16, parts 5 and 6, need $B \subseteq F$ and $\eta \in F^h$. This obstruction is real, but it is a symptom. A gap already gives elements of $A(U) \setminus N(U)$ inside $F^h$ (Theorem 9.17.12, part 3), and Lemma 9.18.10 finds no contradiction for them. The only elements of $F^h$ that (O2) excludes outright are the roots of condition H2 (Theorem 9.11.10, part 4). So to move $\theta$ into $F^h$ would gain nothing by itself.
2. The Frobenius level. This is the main obstruction. The exclusions of (O), used at one level $q$, give strict inequalities. For example, if the datum $K_0(t_1^q, t_2)$ lies in cell 4, the first consequence after Proposition 9.18.7, applied to it, gives $\operatorname{dist}(t_1^q, U) < \operatorname{dist}(t_1^q, U^{ac}) = q\delta^{ac}$. By Proposition 9.18.7, $\delta^*$ is the limit of the numbers $q^{-1}\operatorname{dist}(t_1^q, U)$. A strict inequality at each level is compatible with $\delta^* = \delta^{ac}$ and with $\delta^* < \delta^{ac}$. So no exclusion that works one level at a time can prove $\delta^* = \delta^{ac}$. A proof needs an estimate that is uniform in $q$, for example $q^{-1}\operatorname{dist}(t_1^q, U) \ge \delta^{ac} - C/q$ with a constant $C$. Nothing in the handbook gives such an estimate.
3. The purely inseparable step. Put $F' = K_0(t_1^q, t_2)$. Then $F/F'$ is purely inseparable of degree $q$, and it is immediate, because both fields lie between $K_0$ and $F^h$. To use the exclusions of (O) for $F'$ we need $F' \in$ (O). A datum of Theorem 9.4.6 for $F'$ gives M($F'$). It contradicts condition 3 of Definition 9.10.15 for $F$ if M($F'$) gives M($F$), and we know no other argument. So we do not know that $F'$ satisfies condition 3. Lemma 3.45.8 moves M only along separable extensions inside a henselization. The step $F' \subset F$ is not dense on (O2) (Proposition 9.27.28), so Question 3.45.16 does not cover it. At full $p$-degree $F$ has no dense subfield over which it is inseparable (Section 9.72). By Corollary 9.18.11 and Lemma 9.18.6, no tame or separable data over $A(U)$ see the gap. So every proof of $A(U) = N(U)$ for the given generator $t_2$ must use the inseparable side. For M this step can be avoided under FIN (Remark 9.18.13).

The research notes call the gap a dependent defect in the sense of [Kuh10b]. This is an analogy only. We have not checked the condition of [Kuh10b] for the step over $N''$, and Remark 9.17.14 shows that over perfect bases the inequality $\operatorname{dist} < \kappa$ says nothing about dependence.

Status: a remark. It comes from the round 13 research notes, with the weights and the restriction on the words "dependent defect" from the referee report on them.

The last obstruction concerns the fixed generator $t_2$. Under FIN a different generator has no gap at all.

**Remark 9.18.13 (a change of generator under FIN).** Let $F$ lie in (O2), and let FIN hold at $U = k(x, t_2)$. Lemma 9.18.10, part 1, with $N = A(U)$ gives $V \in A(U)$, transcendental over $K_0$, with $A(U) = h(K_0(V))$ and $\operatorname{dist}(V, K_0) < \infty$. Put $F_V = K_0(t_1, V)$. We prove these facts.

1. $F_V^h = F^h$, $\operatorname{cl}(F_V) = \operatorname{cl}(F)$ and $\tau(F_V) = \tau(F) = 2$.
2. $K_0(V)^{ac} = U^{ac}$, and the field $A_{F_V}(K_0(V)) = K_0(V)^{ac} \cap F_V^h$ is $A(U) = h(K_0(V))$. So at the base $K_0(V)$ the analogue of the gap does not occur: the relative algebraic closure of the base in the henselization is the henselization of the base.
3. Theorem 9.4.6 gives M($F_V$) $\Rightarrow$ M($F$) and M($F$) $\Rightarrow$ M($F_V$). Both fail, by Theorem 9.10.16, part 5.
4. Conversely, let $V' \in F^h$ be transcendental over $K_0$ with $t_2 \in h(K_0(V'))$, and put $F_{V'} = K_0(t_1, V')$. If $A_{F_{V'}}(K_0(V')) = h(K_0(V'))$, then FIN holds at $U$.

So FIN at $U$ holds if and only if some change of the generator $t_2$ of this kind removes the gap at the base. We do not prove that $F_V$ meets all clauses of Definition 9.1.1 and of the main case of Setting S, so we do not prove that $F_V$ lies in (O2). Proposition 9.19.3 checks these clauses and shows that $F_V$ lies in (O2). If it does, then Theorem 9.17.12, part 3, gives $\delta^* = \delta^{ac}$ at the base $K_0(V)$ for the data $(x, t_1, V)$.

*Proof.* (1) We have $t_1 \in F$ and $V \in F^h$, so $F_V \subseteq F^h$ and $h(F_V) \subseteq F^h$. Also $t_2 \in A(U) = h(K_0(V)) \subseteq h(F_V)$, so $F \subseteq h(F_V)$ and $F^h \subseteq h(F_V)$. So $F^{ac} = F_V^{ac}$, the two fields have the same closure in $\mathbb{M}$ (Definition 9.8.1), and $\tau$ depends only on this closure.

(2) The element $V$ is algebraic over $U$, and $t_2 \in h(K_0(V))$ is algebraic over $K_0(V)$. So $K_0(V)^{ac} = U^{ac}$. By part 1, $A_{F_V}(K_0(V)) = U^{ac} \cap F^h = A(U)$.

(3) The elements $t_1$ and $V$ are algebraically independent over $K_0$, because $t_1$ is transcendental over $U^{ac}$. By Theorem 9.10.16, part 5, with $B = E$ and $\eta = V$ (as in the proof of Lemma 9.18.10), M($F_V$) does not hold and $\operatorname{dist}(V, E^{ac}) < \infty$. So Theorem 9.4.6 with $B = E \subseteq F$ and $\eta = V$ gives M($F_V$) $\Rightarrow$ M($F$). The same result with $B = E$ and $\eta = t_2$ gives $\operatorname{dist}(t_2, E^{ac}) < \infty$, and M($F$) does not hold. Since $E \subseteq F_V$, $t_2 \in h(F_V)$ and $F_V \subseteq h(E(t_2)) = F^h$, Theorem 9.4.6 for $F_V$ with $B = E$ and $\eta = t_2$ gives M($F$) $\Rightarrow$ M($F_V$).

(4) The element $t_2$ is algebraic over $K_0(V')$, and $V'$ is transcendental over $K_0$, so $V'$ is algebraic over $U$. As in parts 1 and 2, $F_{V'}^h = F^h$ and $A_{F_{V'}}(K_0(V')) = A(U)$. The field $N(U)(V')$ is henselian, and it contains $K_0(V')$. Also $h(K_0(V'))$ contains $t_2$, so it contains $N(U)$ and $V'$. So $h(K_0(V')) = N(U)(V')$, which is finite over $N(U)$. By hypothesis it is $A(U)$. $\square$

Status: a remark with proofs of parts 1 to 4. It comes from the referee report on the round 13 research notes, which states it as a proposition for the next round and checks a sketch of its proof. The clauses of Definition 9.1.1 and of the main case of Setting S for $F_V$ are not checked, so we keep the statement as a remark. Proposition 9.19.3 checks them. The converse needs the hypothesis $t_2 \in h(K_0(V'))$, which we add.

### Twisted towers with values that tend to $0$

We return to the towers of Proposition 9.17.20. By its part 4, a tower with $\mu_n < 0$ for all large $n$ has $\limsup_n\mu_n = 0$, so the values $\nu(c_n)$ of the normalized tower have $\liminf_n\nu(c_n) = 0$. Remark 9.17.21 suggests starting the error estimate of Theorem 9.13.1, part 3, at a level that depends on $n$. We do this here. The start is a level $N$ where the residual $w_N$ is at least $\nu(c_N)$, and such levels always exist.

We keep the Hahn field $H = k((t^\Gamma))$ with $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, the field $K_0 = k(x) \subseteq H$ and the monomials of Section 9.17. Since $\Gamma$ is free of finite rank, $\bigcap_jp^j\Gamma = 0$. Let $n_1$ be an integer, and let $s_n \in H$ and $c_n \in K_0$ for $n \ge n_1$ satisfy
$$s_n = s_{n+1}^p - c_ns_{n+1}, \qquad \nu(s_n) = 0, \qquad \beta_n = \nu(c_n) > 0.$$
This is the normalized form of Proposition 9.17.20, part 3, where $s_n = \theta_n/\rho_n$ and $c_n = \rho_{n+1}^{1-p}$ are monomials. As in Remark 9.17.21, let $a_n \in k^\times$ be the residue of $s_n$, so that $a_n = a_{n+1}^p$, and put $r_n = s_n - a_n$ and $w_n = \nu(r_n) \in \Gamma_{> 0} \cup \{\infty\}$. These $r_n$ have nothing to do with the coefficients $r_n$ of $F_*$. Put $\varphi_m(Y) = Y^p - c_mY$, which is additive, and $\Phi_{n,N} = \varphi_n \circ \cdots \circ \varphi_{N-1}$ for $n \le N$, with $\Phi_{n,n} = \mathrm{id}$. So $s_n = \Phi_{n,N}(s_N)$. Put $f_m(e) = \min(pe, e + \beta_m)$ for $e \in [0, \infty]$, and $F_{n,N} = f_n \circ \cdots \circ f_{N-1}$, with $F_{n,n} = \mathrm{id}$. Each $f_m$ is nondecreasing, and $e \le f_m(e) \le pe$. The functions $F_{n,N}$ depend only on the sequence $(\beta_m)$.

**Lemma 9.18.14 (three identities).**

1. $r_n = r_{n+1}^p - c_nr_{n+1} - c_na_{n+1}$.
2. For each $y \in H$, $\nu(\varphi_m(y)) \ge f_m(\nu(y))$, with equality unless $(p - 1)\nu(y) = \beta_m$. Hence $\nu(\Phi_{n,N}(y)) \ge F_{n,N}(\nu(y))$.
3. $s_n = \Phi_{n,N}(a_N) + \Phi_{n,N}(r_N)$, and $\Phi_{n,N}(a_N) \in K_0$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. Part 1 is the identity of Remark 9.17.21. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Expand $s_n = (a_{n+1} + r_{n+1})^p - c_n(a_{n+1} + r_{n+1})$ and subtract $a_n = a_{n+1}^p$. (2) The two terms $y^p$ and $c_my$ have the values $p\nu(y)$ and $\nu(y) + \beta_m$. They differ unless $(p - 1)\nu(y) = \beta_m$, and then the value of the sum is their minimum. The second claim follows by induction on $N - n$: $\nu(\Phi_{n,N}(y)) \ge f_n(\nu(\Phi_{n+1,N}(y))) \ge f_n(F_{n+1,N}(\nu(y)))$, because $f_n$ is nondecreasing. (3) The map $\Phi_{n,N}$ is additive, and $s_N = a_N + r_N$. The element $\Phi_{n,N}(a_N)$ is a polynomial in $a_N \in k$ with coefficients in the subring generated by $c_n, \dots, c_{N-1}$, so it lies in $K_0$. $\square$

**Lemma 9.18.15 (a step of degree $p$ needs a small next residual).** In the setting of Proposition 9.17.20, part 3, let $\mu_n < 0$ for $n \ge n_1$, and let $s_n$, $c_n$ and $\rho_n$ be as in its proof. Let $n \ge n_1$. If $h(U)(\theta_0, \dots, \theta_{n+1})$ has the degree $p$ over $h(U)(\theta_0, \dots, \theta_n)$, then $w_{n+1} < \beta_n/(p - 1)$. For $p = 2$ this says $w_{n+1} < \beta_n$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. Unlike the other statements of this part, it uses that $c_n$ has a $(p-1)$-th root in $K_0$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $L = h(U)(\theta_0, \dots, \theta_n)$. It is henselian, and it contains $K_0$ and $s_n = \theta_n/\rho_n$. We have $c_n = \rho_{n+1}^{1-p}$ and $\nu(\rho_{n+1}) = \mu_{n+1} = -\beta_n/(p - 1)$. Put $W = \rho_{n+1}r_{n+1}$. Then $\nu(W) = w_{n+1} - \beta_n/(p - 1)$, and by Lemma 9.18.14, part 1,
$$W^p - W = \rho_{n+1}^p(r_{n+1}^p - c_nr_{n+1}) = \rho_{n+1}^p(r_n + c_na_{n+1}),$$
which lies in $L$, because $\rho_{n+1} \in K_0$ and $a_{n+1} \in k$. Suppose that $w_{n+1} \ge \beta_n/(p - 1)$. Then $\nu(W) \ge 0$, so $W^p - W$ has a value at least $0$, and the residue polynomial of $X^p - X - (W^p - W)$ has $p$ simple roots in $k$. Hensel's lemma gives $p$ roots in $L$. These are all the roots $W + i$ with $i \in \mathbb{F}_p$, so $W \in L$. The case $r_{n+1} = 0$ is included. Then $s_{n+1} = a_{n+1} + \rho_{n+1}^{-1}W \in L$ and $\theta_{n+1} = \rho_{n+1}s_{n+1} \in L$, so the degree is $1$. $\square$

**Lemma 9.18.16 (good levels exist).** Call a level $N \ge n_1$ good if $w_N \ge \beta_N$. Let $n \ge n_1$ with $s_n \notin K_0$. Then there are infinitely many good levels $N \ge n$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. It holds for any $c_n \in K_0$ with $\nu(c_n) > 0$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* If $r_N = 0$ for some $N \ge n$, then $s_N = a_N$, and $s_n = \Phi_{n,N}(a_N) \in K_0$ by Lemma 9.18.14, part 3. So all $w_N$ with $N \ge n$ are finite and positive, and they lie in $\Gamma$. In the identity of Lemma 9.18.14, part 1, the three terms have the values $pw_{N+1}$, $\beta_N + w_{N+1}$ and $\beta_N$. The last value is exact, because $a_{N+1} \ne 0$. If $pw_{N+1} \ne \beta_N$, then $w_N = \min(pw_{N+1}, \beta_N)$, because $\beta_N + w_{N+1} > \beta_N$. If $pw_{N+1} = \beta_N$, then $w_N \ge \beta_N$. So $w_N < \beta_N$ forces $w_N = pw_{N+1}$. Suppose that no level $N \ge n_2$ is good, for some $n_2 \ge n$. Then $w_{n_2} = p^jw_{n_2 + j} \in p^j\Gamma$ for each $j \ge 0$. So $w_{n_2} \in \bigcap_jp^j\Gamma = 0$, against $w_{n_2} > 0$. $\square$

So the residuals are small only on runs of divisions by $p$, and each run ends. This is the resonance of Remark 9.17.21, used in the other direction.

**Theorem 9.18.17 (blocking from good levels).** For $n \ge n_1$ put
$$\Lambda_n = \liminf_{N \to \infty}F_{n,N}(\beta_N) \in [0, \infty].$$

1. For $n_1 \le n < n'$ we have $\Lambda_{n'} \le \Lambda_n \le p^{n' - n}\Lambda_{n'}$. So $\Lambda_n = \infty$ for one $n$ if and only if $\Lambda_n = \infty$ for each $n \ge n_1$.
2. If $\Lambda_n = \infty$, then $s_n$ lies in the closure of $K_0$ in $H$.
3. In the setting of Proposition 9.17.20, part 2, let $\mu_n < 0$ for all $n \ge n_1$, and let $s_n$ and $c_n$ be as in the proof of its part 3. Then $\Lambda_n < \infty$ for each $n \ge n_1$.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it. The notes call it "blocking by a deeper start". Part 1 is from the referee report, which shows that the deeper start is no real freedom and asks for the present title. Parts 1 and 2 hold for any $c_n \in K_0$ with $\nu(c_n) > 0$, and the theorem does not use that the steps have degree $p$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) For $N \ge n'$ we have $F_{n,N} = F_{n,n'} \circ F_{n',N}$, and $E \le F_{n,n'}(E) \le p^{n'-n}E$ for each $E \ge 0$. So $F_{n',N}(\beta_N) \le F_{n,N}(\beta_N) \le p^{n'-n}F_{n',N}(\beta_N)$. Take the lower limits.

(2) If $s_n \in K_0$, there is nothing to prove. Otherwise Lemma 9.18.16 gives infinitely many good levels $N > n$. For each of them, Lemma 9.18.14, parts 3 and 2, give
$$\nu(s_n - \Phi_{n,N}(a_N)) = \nu(\Phi_{n,N}(r_N)) \ge F_{n,N}(w_N) \ge F_{n,N}(\beta_N),$$
because $F_{n,N}$ is nondecreasing and $w_N \ge \beta_N$. Here $\Phi_{n,N}(a_N) \in K_0$. Since $\Lambda_n = \infty$, $F_{n,N}(\beta_N) \to \infty$ as $N \to \infty$, in particular along the good levels. So $\operatorname{dist}(s_n, K_0) = \infty$, and $s_n$ lies in the closure of $K_0$ in $H$.

(3) Suppose that $\Lambda_n = \infty$ for some $n \ge n_1$. By part 2, $s_n$ lies in the closure $\bar K_0$ of $K_0$ in $H$, which is a field. Then $\theta_n = \rho_ns_n \in \bar K_0$, and $\theta_m = (\theta_{m+1}^p - \theta_{m+1})/\pi_m$ for $m < n$ gives $u = \theta_0 \in \bar K_0$ by downward induction. This contradicts $\operatorname{dist}(u, K_0) < \infty$. $\square$

So a twisted tower with $\mu_n < 0$ for all large $n$ needs $\Lambda_n < \infty$ for each $n$. The next corollary makes the condition $\Lambda_n = \infty$ explicit.

**Corollary 9.18.18 (blocked sequences).** Let $n_1 \le n < N$, put $V = \max_{n \le m < N}\beta_m$ and $\Sigma = \sum_{m=n}^{N-1}\beta_m$, and let $e > 0$.

1. $F_{n,N}(e) \le e + \Sigma$. If $e \ge V$, then $F_{n,N}(e) = e + \Sigma$. If $e \le V$, then $F_{n,N}(e) \ge e + \Sigma - V(1 + \log_2(V/e))$.
2. $\Lambda_n = \infty$ in each of these cases: (a) $b = \inf_m\beta_m > 0$, and then $F_{n,N}(\beta_N) \ge \beta_N + (N - n)b$; (b) $c/m \le \beta_m \le C/m$ for all large $m$, with constants $0 < c \le C$; (c) $cm^{-a} \le \beta_m \le Cm^{-a}$ for all large $m$, with constants $0 < c \le C$ and $0 < a < 1$.
3. If $\sum_m\beta_m < \infty$, then $\Lambda_n \le \sum_{m \ge n}\beta_m$, and $\Lambda_n \to 0$ as $n \to \infty$.
4. $\Lambda_n \le \liminf_{N \to \infty}p^{N - n}\beta_N$.

In the setting of Proposition 9.17.20 the values $\beta_m = (p - 1)(-\mu_{m+1})$ lie in $(p - 1)\Gamma$. If $\Gamma$ has rank at least $2$, this set is dense in $\mathbb{R}$, so sequences of values as in part 2 exist. Case (a) gives again the conclusion of Theorem 9.13.1, part 3, for the normalized monomial Artin-Schreier towers of Remark 9.13.4, part 1, as in the proof of Proposition 9.17.20, part 3. It does not give the other parts of Theorem 9.13.1, which treat several coefficients, other fields and the existence and uniqueness of towers.

Status: a result of this project. It comes from the round 13 research notes, and the referee report on them checked it after two repairs, which we apply: the case $e \ge V$ is added, and the comparison with Theorem 9.13.1 is restricted to part 3 and to normalized monomial towers. Part 4 is from the referee report. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Put $e_N = e$ and $e_m = f_m(e_{m+1})$ for $m = N - 1, \dots, n$, so that $F_{n,N}(e) = e_n$. The sequence $e_N, e_{N-1}, \dots, e_n$ is nondecreasing. Call the step $m$ adding if $(p - 1)e_{m+1} \ge \beta_m$, and multiplying otherwise. An adding step gives $e_m = e_{m+1} + \beta_m$, and a multiplying step gives $e_m = pe_{m+1} \ge 2e_{m+1}$ and $e_{m+1} < \beta_m/(p - 1) \le V$. Since $f_m(e) \le e + \beta_m$, we get $e_n \le e + \Sigma$. If $e \ge V$, then $(p - 1)e_{m+1} \ge e \ge \beta_m$ for each $m$, so every step adds, and $e_n = e + \Sigma$. Let $e \le V$. Before the $i$-th multiplying step the value is at least $2^{i-1}e$, and it is below $V$. So the number $M$ of multiplying steps satisfies $2^{M-1}e < V$ if $M \ge 1$, and so $M < 1 + \log_2(V/e)$. Then
$$e_n \ge e + \sum_{m\ \text{adding}}\beta_m \ge e + \Sigma - MV \ge e + \Sigma - V(1 + \log_2(V/e)).$$

(2) Take $e = \beta_N$. In case (a), at each step $e_{m+1} \ge \beta_N \ge b$, so $e_m - e_{m+1} = \min((p - 1)e_{m+1}, \beta_m) \ge b$, and $e_n \ge \beta_N + (N - n)b$. This tends to $\infty$. In case (b), by part 1 of Theorem 9.18.17 it is enough to find one $n$ with $\Lambda_n = \infty$. Take $n$ so large that the bounds hold for $m \ge n$ and that $n > C/(c\ln 2)$. Then $\Sigma \ge c\sum_{m=n}^{N-1}1/m \ge c\ln(N/n)$, $V \le C/n$ and $V/\beta_N \le CN/(cn)$. If $\beta_N \ge V$, part 1 gives $F_{n,N}(\beta_N) \ge \Sigma$. Otherwise part 1 gives
$$F_{n,N}(\beta_N) \ge c\ln(N/n) - \frac{C}{n}\Big(1 + \log_2\frac{CN}{cn}\Big) = \Big(c - \frac{C}{n\ln 2}\Big)\ln N - D_n,$$
where $D_n$ does not depend on $N$. Both bounds tend to $\infty$ with $N$. In case (c) take $n$ such that the bounds hold for $m \ge n$. Then $\Sigma \ge c(N^{1-a} - n^{1-a})/(1 - a)$, $V \le Cn^{-a}$ and $V/\beta_N \le (C/c)(N/n)^a$, so the term $V(1 + \log_2(V/\beta_N))$ is $O(\log N)$, while $\Sigma$ grows like $N^{1-a}$.

(3) By part 1, $F_{n,N}(\beta_N) \le \beta_N + \sum_{m=n}^{N-1}\beta_m$, and $\beta_N \to 0$.

(4) Since $f_m(e) \le pe$, we have $F_{n,N}(\beta_N) \le p^{N-n}\beta_N$. $\square$

The constant $n > C/(c\ln 2)$ in case (b) is a device of the proof. By Theorem 9.18.17, part 1, the conclusion holds for each $n \ge n_1$.

**Example 9.18.19 (spikes).** Let $\Gamma$ have rank at least $2$, so that $(p - 1)\Gamma$ is dense in $\mathbb{R}$. Let $S$ be an infinite set of integers $m \ge n_1$ whose complement in $\{m \ge n_1\}$ is also infinite. Choose $\beta_m \in (p - 1)\Gamma$ with $1 \le \beta_m \le 2$ for $m \in S$ and $p^{-2m-1} < \beta_m \le p^{-2m}$ for $m \notin S$. Then $\sum_m\beta_m = \infty$, and $\Lambda_n = 0$ for each $n \ge n_1$. Indeed, for $N \notin S$ we have $p^{N-n}\beta_N \le p^{-N-n}$, so Corollary 9.18.18, part 4, gives $\Lambda_n = 0$. So Theorem 9.18.17 says nothing for these sequences, although they are not summable. The line between the blocked and the open sequences is the growth of $p^N\beta_N$, not the sum of the $\beta_N$.

Status: a computation. The referee report on the round 13 research notes asks for such an example. The proof by Corollary 9.18.18, part 4, is shorter than the sketch of the report.

**Remark 9.18.20 (the open regimes).** By Corollary 9.18.18, part 4, Theorem 9.18.17 blocks a tower only if $p^N\beta_N \to \infty$. So it says nothing for sequences with $\beta_N = O(p^{-N})$, for summable sequences, and for sequences with spikes as in Example 9.18.19. For these sequences we can neither build a tower in $H$ with $u$ outside the closure of $K_0$ and infinitely many steps of degree $p$, nor exclude one. What the lemmas above say about such a tower: a step of degree $p$ needs $w_{n+1} < \beta_n/(p - 1)$ (Lemma 9.18.15); $w_n < \beta_n$ forces $w_n = pw_{n+1}$ (proof of Lemma 9.18.16); and the bound $F_{n,N}(\beta_N)$ in the proof of Theorem 9.18.17 is at most $\beta_N + \sum_{m=n}^{N-1}\beta_m$, which stays bounded in the summable case. So a proof of blocking in these regimes must control $w_N$ at the good levels, or use other approximants. The existence of the next step of a tower inside $H$ is a separate condition at each level, because $H$ is not Artin-Schreier closed. Towers with $\mu_n \ge 0$ for infinitely many $n$, the first case of Proposition 9.17.20, part 4, are not covered at all.

Status: a remark. It comes from the round 13 research notes, and the referee report on them checked it.

### The map of cell 4 and the next target

We update the map of Section 9.17. The conventions are those of Section 9.17. The rows (O1-K) and (O1-W, disc) do not change, and we do not repeat them.

| Class | Derivations | What is new |
|---|---|---|
| (O2) | $\partial_1$ and $\partial_2$ continuous | $\delta^* = \lim_lp^{-l}\operatorname{dist}(t_1^{p^l}, U)$, nondecreasing, and $A(U) = N(U)$ if and only if this limit is $\delta^{ac}$ (Proposition 9.18.7). A gap gives an Artin-Schreier step of degree $p$ over a finite extension $N''$ of $N(U)$ that is not separable (Proposition 9.18.4). $t_1$ has algebraic type over each finite $N$ with $N(U) \subseteq N \subseteq A(U)$, and $N = h(K_0(V))$ (Lemma 9.18.10). With FIN, the type of $t_1$ changes only in the perfect hull of $A(U) \cdot U^r$ (Corollary 9.18.11), and a change of the generator $t_2$ removes the gap at the base (Remark 9.18.13, with unchecked clauses; checked in Proposition 9.19.3). The mechanism of $F_*$ (a cell 3 field) and of Test 2 does not give a gap. FIN is open. |
| (O1-W, cont) | $\partial_1$ continuous | As in Section 9.17. The finiteness of the orbit of $t_1$ under $G_{K^*}$ is still open. |
| Test fields | | $F_*$ lies in cell 3 (Corollary 9.18.2), so it is no test for cell 4. Whether the field of Test 2 lies in cell 4 is open, and Theorem 9.18.1 does not reach it. Question 9.8.26 is open. Section 9.20: the field of Test 2 lies in cell 3 whenever $z$ is not of algebraic type over $K_0(\vartheta)$ (Corollary 9.20.19), over $\overline{\mathbb{F}}_2$ too; the rest is regime (A) (Question 9.20.33). |
| Towers for (IT') | | Monomial twisted towers with $\mu_n < 0$ for all large $n$ need $\Lambda_n < \infty$ (Theorem 9.18.17). This excludes $\inf\beta_n > 0$ and $\beta_n$ of order $n^{-a}$ with $0 < a \le 1$ (Corollary 9.18.18). The cases with $\Lambda_n < \infty$ are open (Remark 9.18.20). Note: Theorem 9.5.48 and Corollary 9.5.49 of Section 9.5 give (IT') for the explicit bases $h(k(x, g_0))$ with the value group $\mathbb{Z}^m$, by towers with the fixed polynomial $X^p - zX$ and monomial constants. These towers are not shown to be towers of the alternating exchange, and their fields are not shown to lie in cell 4 (Remark 9.5.50). |

On (O2) we propose FIN at $U$ as the next target, in place of the equality $\delta^* = \delta^{ac}$ for the given generator $t_2$. By Remark 9.18.12 the equality for a fixed $t_2$ runs into the Frobenius level and the purely inseparable step. By Remark 9.18.13, FIN at $U$ is the statement that some generator has no gap at the base, and it is a question about the separable extension $A(U)/N(U)$ only. FIN is tied to (IT') through Proposition 9.16.24, so the two targets meet. We do not know whether FIN on (O2) leads to a contradiction with Definition 9.10.15.

**Question 9.18.21 (the next target).** Let $U = k(x, t_2)$.

1. Let $F$ lie in (O2). Does FIN hold at $U$? Here $\delta^* = \delta^{ac}$ gives FIN, and FIN holds if and only if some change of generator as in Remark 9.18.13, part 4, removes the gap at the base.
2. Let $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, and let $\beta_n \in \Gamma$ with $0 < \beta_n \le C2^{-n}$. Describe the intersection over $N$ of the sets $\Phi_{0,N}(H)$. Does it contain an element outside the closure of $K_0$ that gives infinitely many steps of degree $p$? By Lemma 9.18.15 such steps need $w_{n+1} < \beta_n$.
3. Does the field of Test 2 over $\overline{\mathbb{F}}_2$ lie in cell 4? Can the method of Theorem 9.18.1 be carried over to it?
4. Let $F$ lie in (O1-W, cont). Is the orbit of $t_1$ under $G_{K^*}$ finite?

Status: open. Section 9.20 answers part 3 for every $z$ that is not of algebraic type over $K_0(\vartheta)$: the field then lies in cell 3 (Corollary 9.20.19), and the method of Theorem 9.18.1 carries over in the form of Theorem 9.20.15. The rest of part 3 is regime (A) of Section 9.20, and Question 9.20.33 is its reduced form.

This statement is not in Lean.

*A strategy for Question 9.18.21.* We state a plan, and we prove none of its steps. It comes from the referee report on the round 13 research notes.

1. Write out the change of generator of Remark 9.18.13. Check that $F_V = K_0(t_1, V)$ meets Definition 9.1.1 and the main case of Setting S, with finite numbers $\lambda_1$ and $\lambda_2$ for the new data. Then check whether Theorem 9.10.16, part 1, puts $F_V$ in (O2). Write also the form with FIN at both bases.
2. Attack part 1 by contradiction. If FIN fails, $A(U)$ is an infinite separable algebraic extension of $N(U)$ (Theorem 9.16.2, part 1). So there is a strictly increasing chain $N_1 \subsetneq N_2 \subsetneq \cdots$ of finite extensions of $N(U)$ inside $A(U)$, and Lemma 9.18.10, part 1, gives $N_j = h(K_0(V_j))$ with $V_j \in F^h$. By Lemma 9.18.10, part 2, the numbers $\gamma_j = \operatorname{dist}(t_1, N_j)$ are below $\delta^{ac}$, and they do not decrease. (a) Decide whether $\sup_j\gamma_j = \delta^{ac}$. If so, $t_1$ has transcendental type over $A(U)$, and one must decide whether this contradicts (O2) through a datum of Theorem 9.4.6 with $B = E$. (b) Translate the chain into an (IT') tower for $N(U)$ by Proposition 9.16.24, part 1, and test it against Theorem 9.18.17.
3. For part 2, use Corollary 9.18.18, part 4: only sequences with $p^N\beta_N \to \infty$ are blocked. Test towers whose error stays in the multiplying regime at every level, and test resonance $pw_{N+1} = \beta_N$ at many levels at once.
4. Do not work on $\delta^* = \delta^{ac}$ for a fixed generator $t_2$, or on the passage of M along $K_0(t_1^q, t_2) \subset F$. By Remark 9.18.12, both are harder than the question they serve.

### Exercises

1. In $F_*$, check $t_1 = t_2^2 + t_2 + z^2 + z$, and compute $\nu(t_1 - b_3) = 1 + s_4 = 12\sqrt2 - 15$. Hint: the map $X \mapsto X^2 + X$ is additive in characteristic $2$, and $(\sqrt2 - 1)^4 = 17 - 12\sqrt2$.
2. In the proof of Theorem 9.18.1, show that $\ell_n = 2 + s_n/J$ lies in $G$, that the $\ell_n$ increase to $2 + 1/J$, and that $\ell_1 > 2$. Where does the proof use $\ell_1 > 2$? Hint: $G = \mathbb{Q}\Gamma_0$; look at Step 2, parts (i) and (iii).
3. Let $K'$ and $y$ be as in Lemma 9.18.6 with $\nu(y) > 0$ and $\operatorname{dist}(y, K') > \nu(y)$. Show that $\operatorname{dist}(y, \mathbb{F}_p) = \nu(y)$. Which step of the proof of Lemma 9.18.6 uses $K' \subseteq L$? Hint: for $c \in \mathbb{F}_p^\times$, $\nu(y - c) = 0$.
4. Let $L/K$ be a separable algebraic extension of fields of characteristic $p$. Show that $L = K \cdot L^p$ and that $L^{1/q} = L \cdot K^{1/q}$ for each power $q$ of $p$. Hint: for finite $L/K$, the extension $L/K(L^p)$ is separable and purely inseparable. For the second claim write $a^q = \sum_ik_il_i^q$ with $k_i \in K$ and $l_i \in L$.
5. Prove Theorem 9.18.17, part 1, in detail, and show that $\Lambda_n = 0$ for one $n$ if and only if $\Lambda_n = 0$ for each $n$. Hint: $e \le f_m(e) \le pe$.
6. Let $\beta_m = \beta > 0$ for each $m$. Show that $F_{n,N}(\beta) = (N - n + 1)\beta$. Hint: every step adds, because $(p - 1)e \ge \beta$ for $e \ge \beta$.
7. In Example 9.18.19, compute $F_{n,N}(\beta_N)$ for $N \notin S$ with $N - 1 \in S$, and compare it with the bound of Corollary 9.18.18, part 1. Hint: the step $N - 1$ multiplies, because $(p - 1)\beta_N < 1 \le \beta_{N-1}$.
8. Let $K$ be a henselian field of characteristic $p$ with an algebraically closed residue field, and let $A \in K$ with $\nu(A) \ge 0$. Show that $X^p - X - A$ has $p$ roots in $K$. Where is this used in Lemma 9.18.15 and in Proposition 9.18.9? Hint: Hensel's lemma for the simple roots of the residue polynomial.
9. In $F_*$, put $E' = K_0(\vartheta')$. Show that $\operatorname{dist}(t_2, E') = \operatorname{dist}(t_2, E'^{ac}) = 2$. Compare with Proposition 9.17.18, part 1, where the base is $E = K_0(t_1)$ and $\operatorname{dist}(t_2, K^*_E) = 0$. Hint: $t_2 - \vartheta' = z$. Use Lemma 9.8.13 with $S = \{\vartheta'\}$ and $\theta = z$, and Lemma 9.8.14, part 3. Example 9.19.7 carries this further.

### What this section does not prove

- It does not prove FIN of Question 9.7.4 at any base on (O), and it gives no field where FIN fails.
- It does not decide whether $\delta^* = \delta^{ac}$ on (O2), that is whether the Frobenius limit of Proposition 9.18.7 reaches $\delta^{ac}$.
- It does not decide whether the case of Proposition 9.18.9 occurs on (O2). The referee report on the round 13 research notes claims that it does not, and we could not verify that claim.
- It does not check that the field $F_V$ of Remark 9.18.13 meets Definition 9.1.1 and the main case of Setting S (Proposition 9.19.3 does this).
- It does not decide whether the field of Test 2 lies in cell 4. Theorem 9.18.1 needs the Hahn data of $F_*$ with fresh coefficients, and Lemma 9.8.13 says nothing over $\overline{\mathbb{F}}_2$. Section 9.20 decides it, with the answer cell 3, whenever $z$ is not of algebraic type over $K_0(\vartheta)$ (Corollary 9.20.19).
- It does not decide whether $\vartheta'$ has transcendental type over $K_0(z)$ in $F_*$.
- It does not prove (IT') for any $h(k(x, u))$ with value group $\mathbb{Z}^m$. It does not exclude twisted towers with $\Lambda_n < \infty$ for each $n$, or with $\mu_n \ge 0$ for infinitely many $n$.
- It does not identify the gap with a dependent defect in the sense of [Kuh10b].
- It does not treat the orbit question on (O1-W, cont).
- It does not prove M on any class of cell 4.
- It does not prove $\mathrm{Res}(p, 4)$, or local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Theorem 9.18.1, Corollary 9.18.2, Propositions 9.18.4 and 9.18.9, Lemmas 9.18.6, 9.18.10 and 9.18.14 to 9.18.16, Theorem 9.18.17 and Corollary 9.18.18 are results of this project with complete proofs. They rest on the statements of other sections that they cite.
- Proposition 9.18.7, part 4, Corollary 9.18.11, part 2, and the last sentence of Corollary 9.18.11 no longer need [Ax70]. They use Theorems 9.17.10 and 9.17.12, which now have proofs without [Ax70]. Proposition 9.18.7, parts 1 to 3, use no hypothesis of (O).
- Examples 9.18.3 and 9.18.19 are computations. Remarks 9.18.5, 9.18.8, 9.18.12, 9.18.13 and 9.18.20 are remarks; Remark 9.18.13 contains proofs of its parts 1 to 4. Question 9.18.21 is open, and the strategy after it is a plan.
- A reading inside the project (research notes, round 13, with a referee report on them) checked the proofs of these statements in an earlier form. This section makes these repairs. Theorem 9.18.1 has the short proof of non-attainment from the report, and its scope is the Hahn data of $F_*$. Corollary 9.18.2 says that it is condition H1 and that M($F_*$) was known. Proposition 9.18.4 uses Krasner's lemma, and it claims only $\operatorname{dist}(t_1, N'') \le \delta^*$. Lemma 9.18.6 needs $K' \subseteq L$, and it treats the case $y = c_0$. Lemma 9.18.10 uses $\operatorname{dist}(t_2, K_0) \le \lambda_2$, applies Theorem 3.58.7 to $K_0(V, t_1)$, and cites Lemma 9.17.8, part 1, for the strict inequality. Corollary 9.18.11 keeps "in any case" only for its last sentence. Theorem 9.18.17 has the title "blocking from good levels" and part 1. Corollary 9.18.18 has the case $e \ge V$ and the restricted comparison with Theorem 9.13.1. Example 9.18.19 gives the spike example. Remark 9.18.12 has the weights of the report, and it uses the words "dependent defect" only as an analogy.
- This section weakens two statements of the referee report. First, the report claims that the hypotheses of Proposition 9.18.9 cannot all hold on (O2), because $\theta'$ would be a root of condition H2 on side 2. A root of condition H2 on side 2 needs a polynomial $P(X) - t_2$ with a monic $P \in k(x)[X]$ and a type condition on $t_1 - \eta'$ over $K_0(\eta')$. Neither is shown for $g_1 = X^p - X - A'$, so we state only the conclusions of Proposition 9.18.9 and leave the question open. Second, the report states the change of generator as a proposition. We keep it as Remark 9.18.13, we prove its parts 1 to 4, we add the hypothesis $t_2 \in h(K_0(V'))$ to the converse, and we leave the clauses of Definition 9.1.1 and Setting S for $F_V$ unchecked. The report's illustration with $F_*$ at the base $K_0(\vartheta')$ appears only as Exercise 9, for the two distances.
- No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The statements of this section come from the thirteenth round of research notes on Target T5 and from the referee report on it. Theorem 9.18.1, Corollary 9.18.2, Proposition 9.18.4, Remark 9.18.5, Lemma 9.18.6, Proposition 9.18.7, Remark 9.18.8, Proposition 9.18.9, Lemma 9.18.10, Corollary 9.18.11, Lemmas 9.18.14 to 9.18.16, Theorem 9.18.17 and Corollary 9.18.18, parts 1 to 3, are from the notes. The repairs listed in the Status, Corollary 9.18.18, part 4, the weights in Remark 9.18.12, Remark 9.18.13 and the strategy after Question 9.18.21 are from the referee report. The proofs here were written for this section. Example 9.18.3, the proof of Example 9.18.19 and the exercises are new.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used the Theorem on p. 417 through Theorems 9.17.10 and 9.17.12, in Proposition 9.18.7, part 4, and Corollary 9.18.11. Section 9.17 now proves both theorems without it.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Lemma 3.58.3, part 3, and Lemma 3.58.4 in Theorem 9.18.1 and Corollary 9.18.2.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010). Used: only as an analogy in Remark 9.18.12. We have not checked its conditions for the step of Proposition 9.18.4.
- [Kuh10c] F.-V. Kuhlmann, Value groups, residue fields and bad places of rational function fields, Trans. Amer. Math. Soc. 356 (2004), arXiv 1003.5685. Used: Lemma 2.21 is the source of the Krasner step in Proposition 9.18.4, and we replace it by Krasner's lemma.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the conjugacy of the extensions of a valuation to an algebraic closure in Theorem 9.18.1, and tame extensions under algebraic base change in Corollary 9.18.11.
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter VI, Theorem 6.4 (Artin-Schreier extensions), in Proposition 9.18.4.
