---
title: "The Test 2 family and the good pairs of transcendental type"
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Test 2 family and the good pairs of transcendental type

Section 9.18 shows that the field $F_*$ lies in cell 3. Its proof needs a field of constants with many elements that are algebraically independent over $\mathbb{F}_2$, so it does not reach the field of Test 2 over $\overline{\mathbb{F}}_2$. This section treats a family of fields that contains both: the fields of Test 2 type. Such a field is given by two series $\vartheta^\circ$ and $z$, with $t_1 = \vartheta^{\circ2} + \vartheta^\circ$ and $t_2 = \vartheta^\circ + z$. The behaviour of the family depends on the approximation type of $z$ over $B = K_0(\vartheta^\circ)$.

We prove four main facts. First, if $z$ is dense or of transcendental type over $B$, then $(t_2, t_1)$ is a good pair, the field lies in cell 3, and M holds (Theorem 9.20.17 and Corollary 9.20.18). This holds over every algebraically closed field $k$ of characteristic $2$, in particular over $\overline{\mathbb{F}}_2$. The lower bound for the distance of $t_1$ to $U = K_0(t_2)$ comes from a contraction: every rational function over $K_0$ contracts at $\vartheta^\circ$ (Lemma 9.20.4). The upper bound comes from one perturbation that adds the same series to $\vartheta^\circ$ and to $z$, so that $t_2$ does not move (Theorem 9.20.15). Second, as consequences, the part (Q-a) of Question 3.59.23 is empty (Corollary 9.20.20), and the open part of Question 3.59.23 is contained in the case where $z$ has algebraic type over $K_0(\vartheta)$ (Corollary 9.20.19). Third, the condition "$\vartheta$ of algebraic type over $K_0(z)$" depends on the presentation of the field, while the type of $z$ over $B$ does not (Propositions 9.20.9 and 9.20.8). Fourth, the remaining case, which we call regime (A), is not empty if and only if $h(B)$ has an immediate algebraic extension outside its completion (Proposition 9.20.24). We also show that cell 4 depends only on $(k, x, F)$, while the cells 2 and 3 depend on the order of the generators, and we compare the invariant $\tau$ with the topological transcendence degree of Temkin.

The section does not decide whether regime (A) has a member, and it gives no field in cell 4. It ends with the question whether $h(k(u_1, u_2, w))$ has an immediate algebraic extension outside its completion when $k = \overline{\mathbb{F}}_2$ (Question 9.20.33).

The tools are Kaplansky's lemma, Krasner's lemma, the coefficient lemma (Lemma 9.9.1) over a larger field of constants, the Artin-Schreier map $X \mapsto X^2 + X$, Kaplansky's Theorem 3 on immediate algebraic extensions, and the theorems of Temkin on topgebraic bases. Each statement that uses a result from outside the handbook says so.

### Setting

We use the Hahn series of Section 9.9. Let $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $G = \mathbb{Q}\Gamma_0$. Let $k$ be an algebraically closed field of characteristic $2$. We make no other assumption on $k$ unless we say so. Let $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^G))$. Sections 9.8 and 9.18 write $\mathbb{H}$ for the field $\mathbb{M}$. The field $\mathbb{M}$ is complete and algebraically closed, and the field $H$ is henselian and maximally complete [Kap42]. Put $u_1 = u^1$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $x = (u_1, u_2)$ and $m = 2$. For a subfield $L$ of $\mathbb{M}$ we write $L^{ac}$ for its algebraic closure in $\mathbb{M}$. Section 9.9 writes $L^a$ for this field. Henselizations and closures are taken in $\mathbb{M}$, and $h(L)$ is the henselization of $L$. For a set $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ in $\mathbb{M}$ (Definition 9.8.1).

We write $\varphi(X) = X^2 + X$. In characteristic $2$ the map $\varphi$ is additive: $\varphi(a + b) = \varphi(a) + \varphi(b)$.

We keep the data of Test 1 and Test 2 of Section 9.9: $\lambda = \sqrt2 - 1$, $\lambda^n = A_n + B_n\sqrt2$ with $v_n = (A_n, B_n) \in \mathbb{Z}^2$, $\tau_n = u_1u^{-v_n}$ with $\nu(\tau_n) = s_n = 1 - \lambda^n$, $w = \sum_n\tau_n$, $c_N = \sum_{n \le N}\tau_n$, $\vartheta = u_1^{-2}w$ and $c'_N = u_1^{-2}c_N$. We put
$$\gamma_N = s_{N+1} - 2 = -1 - \lambda^{N+1}, \qquad d_N = \varphi(c'_N) \in K_0.$$
The numbers $\gamma_N$ increase to $-1$. The first ones are $\gamma_1 = 2\sqrt2 - 4 \approx -1.1716$, $\gamma_2 = 6 - 5\sqrt2 \approx -1.0711$ and $\gamma_3 = 12\sqrt2 - 18 \approx -1.0294$. Since $v_1 = (-1, 1)$, we have $\tau_1 = u_1^2u_2^{-1}$ and $c'_1 = u_2^{-1}$.

As in Section 9.9, $k_0 = \overline{\mathbb{F}}_2$, and $k_*$ is the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n : n \ge 1)$ with $\sigma_n, r_n$ algebraically independent over $\mathbb{F}_2$. Both fields are countable.

A pair $(u, v)$ of elements of $F$ is good if $v$ is transcendental over $k(x, u)$ and $v$ is dense or of transcendental type over $k(x, u)$ (Section 9.1). We say that a good pair *generates* $F$ if $F = k(x, u, v)$. Cell 3 asks for a good pair that generates $F$. In this section, and in Section 9.1 after this section, cell 4 means: Setting S in the main case, and no good pair that generates $F$.

We use these results of other sections by number.

- Lemma 3.45.6, Lemma 3.57.1, Lemmas 3.58.3, 3.58.4 and 3.58.5, Proposition 3.58.12, Corollary 3.59.11, Question 3.59.15, Example 3.59.18, Example 3.59.21, Proposition 3.59.22 and Question 3.59.23.
- Theorem 4.2.9 (Krasner's lemma).
- Definition 9.1.1, Lemma 9.1.2 and the four cells of Section 9.1.
- Lemma 9.2.2 and Proposition 9.2.3.
- Corollary 9.4.12 and Proposition 9.4.15.
- Propositions 9.5.6, 9.5.19 and Theorem 9.5.20.
- Lemma 9.6.1.
- Question 9.7.7.
- Definition 9.8.1, Lemmas 9.8.2 and 9.8.5, Proposition 9.8.6, Corollaries 9.8.10 and 9.8.11, Lemma 9.8.14, Theorem 9.8.15 and Question 9.8.26.
- Lemma 9.9.1 and Example 9.9.7.
- Example 9.10.14, Definition 9.10.15 and Theorem 9.10.16, part 6.
- Theorem 9.18.1 and Corollary 9.18.2.

### The family

**Definition 9.20.1 (a datum of Test 2 type).** A *datum of Test 2 type* is a pair $(\vartheta^\circ, z)$ of elements of $H$ with these properties.

1. $\nu(\vartheta^\circ - c'_N) = \gamma_N$ for each $N \ge 1$.
2. $\nu(z) > 0$, and $z$ is transcendental over $K_0(\vartheta^\circ)$.

For a datum we put
$$t_1 = \varphi(\vartheta^\circ), \quad E = K_0(t_1), \quad t_2 = \vartheta^\circ + z, \quad U = K_0(t_2), \quad F = E(t_2) = K_0(t_1, t_2), \quad B = K_0(\vartheta^\circ), \quad \zeta = \varphi(z).$$
We say that $z$ is in regime (b0) if $z$ is dense over $B$, in regime (b1) if $z$ is of transcendental type over $B$ and not dense, and in regime (A) if $z$ is of algebraic type over $B$ and not dense. We say that the datum is in regime (a) if $\vartheta^\circ$ is dense or of transcendental type over $K_0(z)$.

Status: a definition of this project. It comes from the round 15 research notes.

This statement is not in Lean.

The literal Test 2 of Section 9.9 is the case $\vartheta^\circ = \vartheta$, by Proposition 3.58.12, part 1. The field $F_*$ of Section 9.8 is the case $\vartheta^\circ = \vartheta'$, with the $z$ of Section 9.8 and $k = k_*$, by Lemma 9.8.14, part 4. The regimes (b0), (b1) and (A) cover all data: $B(z) \subseteq H$ is immediate over $B$, so $\nu(z - B)$ has no largest element (Lemma 9.2.2, part 1), and the type of $z$ over $B$ is dense, or transcendental and not dense, or algebraic. Since $\zeta = \varphi(t_2) + \varphi(\vartheta^\circ) = \varphi(t_2) + t_1$, we have $\zeta \in F$.

**Lemma 9.20.2 (basic facts).** Let $k_+ \supseteq k$ be an algebraically closed field, $\mathbb{M}_+ = k_+((u^G))$ and $K_+ = k_+(u_1, u_2)$. Let $(\vartheta^\circ, z)$ be a datum of Test 2 type.

1. The sequence $(c'_N)$ is a pCs in $K_+$ of transcendental type over $K_+$. Its values $\gamma_N$ increase to $-1$.
2. Let $\vartheta_1 \in \mathbb{M}_+$ with $\nu(\vartheta_1 - c'_N) = \gamma_N$ for each $N$. Then $\nu(\vartheta_1 - c) < -1$ for each $c \in K_+^{ac}$, $\operatorname{dist}(\vartheta_1, K_+) = \operatorname{dist}(\vartheta_1, K_+^{ac}) = -1$, and $\vartheta_1$ is transcendental over $K_+$. In particular this holds for $\vartheta_1 = \vartheta^\circ$ and $k_+ = k$, and $\nu(\vartheta^\circ) = -\sqrt2$.
3. $t_1 - d_N = \varphi(\vartheta^\circ - c'_N)$ has the value $2\gamma_N$. The sequence $(d_N)$ is a pCs in $K_0$ of transcendental type with the limit $t_1$. So $t_1$ is transcendental over $K_0$, $\lambda_1 = \operatorname{dist}(t_1, K_0) = -2$, and $\nu(t_1) = -2\sqrt2$.
4. $(x, t_1, t_2)$ are data of Target T5 with $m = 2$. Every field $L$ with $K_0 \subseteq L \subseteq H$ is immediate over $K_0$.
5. $\vartheta^\circ \in F^h$. So $K_0 \subseteq B \subseteq F^h$ and $F^h = h(B(z))$.
6. Let $L$ be a field with $K_0 \subseteq L \subseteq H$, and let $y \in H \setminus L$. Then $\nu(y - L)$ has no largest element. The same holds for an algebraically closed field $L$ with $K_+ \subseteq L \subseteq \mathbb{M}_+$ and $y \in \mathbb{M}_+ \setminus L$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. Part 1 is Proposition 3.58.12, part 1, for the field $K_+$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The proof of Proposition 3.58.12, part 1, holds for every algebraically closed field of characteristic $2$ (the paragraph "The data of $F_*$" before Lemma 9.8.14 says so). The elements $c'_N$ have the coefficients $0$ and $1$, so they lie in $K_+$, and the proposition applies to $k_+$ in place of $k$. The values are $\nu(c'_{N+1} - c'_N) = \nu(u_1^{-2}\tau_{N+1}) = \gamma_N$.

(2) The element $\vartheta_1$ is a limit of $(c'_N)$. By part 1 and Lemma 3.58.4, part 1, the values $\gamma_N$ are cofinal in $\nu(\vartheta_1 - K_+)$, this set has no largest element, and the type of $\vartheta_1$ over $K_+$ is transcendental. So $\nu(\vartheta_1 - c) < -1$ for each $c \in K_+$, and $\operatorname{dist}(\vartheta_1, K_+) = \sup_N\gamma_N = -1$. Lemma 9.6.1, part 1, in the algebraically closed field $\mathbb{M}_+$ gives $\nu(\vartheta_1 - c) < -1$ for each $c \in K_+^{ac}$, and part 3 gives $\operatorname{dist}(\vartheta_1, K_+^{ac}) = -1$. In particular $\vartheta_1 \notin K_+^{ac}$. Finally $\nu(\vartheta^\circ - c'_1) = \gamma_1 > -\sqrt2 = \nu(c'_1)$, so $\nu(\vartheta^\circ) = -\sqrt2$.

(3) Since $\varphi$ is additive, $t_1 - d_N = \varphi(\vartheta^\circ) - \varphi(c'_N) = \varphi(\vartheta^\circ - c'_N)$. For $a \in \mathbb{M}$ with $\nu(a) < 0$ we have $\nu(\varphi(a)) = \nu(a^2) = 2\nu(a)$. So $\nu(t_1 - d_N) = 2\gamma_N$, which increases to $-2$. Let $f \in K_0[X]$ be nonzero. Then $f \circ \varphi$ is a nonzero polynomial over $K_0$, and $\nu(f(d_N)) = \nu((f \circ \varphi)(c'_N))$ is eventually constant by part 1. So $(d_N)$ is of transcendental type. Lemma 3.58.3, part 3, gives that $t_1$ is transcendental over $K_0$, and Lemma 3.58.4, part 1, gives $\operatorname{dist}(t_1, K_0) = \sup_N2\gamma_N = -2$. The value of $t_1$ is $2\nu(\vartheta^\circ) = -2\sqrt2$.

(4) The values $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$. Every field between $K_0$ and $H$ has the value group $\Gamma_0$ and the residue field $k$, so it is immediate over $K_0$. By part 3, $t_1$ is transcendental over $K_0$. If $t_2$ were algebraic over $E$, then $z = t_2 - \vartheta^\circ$ would be algebraic over $E(\vartheta^\circ) = B$, because $\vartheta^\circ$ is a root of $X^2 + X + t_1 \in E[X]$. This is false. So the four conditions of Definition 9.1.1 hold.

(5) The polynomial $g = X^2 + X + t_1 \in E[X]$ is separable, and its roots are $\vartheta^\circ$ and $\vartheta^\circ + 1$. We have $\nu(t_2 - \vartheta^\circ) = \nu(z) > 0 = \nu(\vartheta^\circ - (\vartheta^\circ + 1))$. Krasner's lemma (Theorem 4.2.9) in the henselian field $F^h$, as in Step 2 of the proof of Proposition 3.59.22, gives $\vartheta^\circ \in F^h$. Then $z = t_2 - \vartheta^\circ \in F^h$, and $F \subseteq B(z) \subseteq F^h$. So $F^h = h(B(z))$.

(6) Let $c \in L$ with $\nu(y - c) = \Lambda$. Then $y - c$ is a nonzero element of $H$, so $\Lambda \in \Gamma_0$, and there is a monomial $\mu = u_1^au_2^b \in K_0$ with $\nu(\mu) = \Lambda$. Let $r \in k^\times$ be the residue of $(y - c)/\mu$. Then $c + r\mu \in L$ and $\nu(y - c - r\mu) > \Lambda$. So $\Lambda$ is not the largest element. For the second claim, $\Lambda \in G$, and $L$ contains $k_+$ and every power $u^\gamma$ with $\gamma \in G$, because these are roots of polynomials $X^n - u_1^au_2^b$ over $K_+$. The same argument applies. $\square$

The next lemma moves the bound of part 2 from $K_0$ to the field $E$.

**Lemma 9.20.3 (two roots over two limits).** Let $\vartheta_1 \in \mathbb{M}$ with $\nu(\vartheta_1 - c'_N) = \gamma_N$ for each $N$.

1. $\varphi(\vartheta_1)$ is transcendental over $K_0$, and $\nu(\vartheta_1 - c) < -1$ for each $c \in K_0(\varphi(\vartheta_1))$.
2. For a datum of Test 2 type, $\nu(\vartheta^\circ - c) < -1$ for each $c \in E$, the approximation type of $t_2$ over $E$ is algebraic, and $\lambda_2 = \operatorname{dist}(t_2, E) = -1$. So $(x, t_1, t_2)$ are data of T5-R, and $F$ lies neither in cell 1 nor in cell 2.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. For $\vartheta_1 = \vartheta$ part 1 is Proposition 3.58.12, part 3, and part 2 is Example 3.59.18. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Step 1. By Lemma 9.20.2, part 3, the sequence $(d_N)$ is a pCs in $K_0$ of transcendental type. Both $\varphi(\vartheta)$ and $\varphi(\vartheta_1)$ are limits of it, because $\nu(\varphi(\vartheta_1) - d_N) = \nu(\varphi(\vartheta_1 - c'_N)) = 2\gamma_N$. By Lemma 3.58.3, part 3, both are transcendental over $K_0$, and $\nu(f(\varphi(\vartheta))) = \nu(f(\varphi(\vartheta_1)))$ for each nonzero $f \in K_0[X]$. So there is a valued isomorphism $\sigma : E_0 \to K_0(\varphi(\vartheta_1))$ over $K_0$ with $E_0 = K_0(\varphi(\vartheta))$ and $\sigma(\varphi(\vartheta)) = \varphi(\vartheta_1)$.

Step 2. Extend $\sigma$ to a field isomorphism $\sigma'$ from $E_0^{ac}$ onto $K_0(\varphi(\vartheta_1))^{ac}$. Then $\nu \circ \sigma'$ and $\nu$ are two valuations of $E_0^{ac}$ that extend the same valuation of $E_0$. They are conjugate [EP, Theorem 3.2.15]: there is an automorphism $\rho$ of $E_0^{ac}$ over $E_0$ with $\nu \circ \sigma' = \nu \circ \rho$. Replace $\sigma'$ by $\sigma' \circ \rho^{-1}$. Then $\sigma'$ is valued, as in Step 3 of the proof of Theorem 9.18.1. The element $\sigma'(\vartheta)$ is a root of $X^2 + X + \varphi(\vartheta_1)$, so $\sigma'(\vartheta) \in \{\vartheta_1, \vartheta_1 + 1\}$.

Step 3. Let $c \in K_0(\varphi(\vartheta_1))$, and write $c = \sigma(c_0)$ with $c_0 \in E_0$. Proposition 3.58.12, part 3, holds for every algebraically closed field of characteristic $2$ (the paragraph before Lemma 9.8.14), and it gives $\nu(\vartheta - c_0) < -1$ and $\nu(\vartheta - (c_0 + 1)) < -1$. If $\sigma'(\vartheta) = \vartheta_1$, then $\nu(\vartheta_1 - c) = \nu(\sigma'(\vartheta - c_0)) = \nu(\vartheta - c_0) < -1$. If $\sigma'(\vartheta) = \vartheta_1 + 1$, then $\nu(\vartheta_1 - c) = \nu(\sigma'(\vartheta - (c_0 + 1))) < -1$.

(2) Part 1 with $\vartheta_1 = \vartheta^\circ$ gives $\nu(\vartheta^\circ - c) < -1$ for $c \in E$. For $c \in E$ we have $t_2 - c = (\vartheta^\circ - c) + z$ with $\nu(\vartheta^\circ - c) < -1 < 0 < \nu(z)$, so $\nu(t_2 - c) = \nu(\vartheta^\circ - c) < -1$. With $c = c'_N$ we get $\nu(t_2 - c'_N) = \gamma_N$, so $\lambda_2 = -1$. Put $g = X^2 + X + t_1$. For $c \in E$, additivity gives $g(c) = \varphi(c) + \varphi(\vartheta^\circ) = \varphi(c - \vartheta^\circ)$, so $\nu(g(c)) = 2\nu(t_2 - c)$. Let $(c_n)$ be a pCs in $E$ with the limit $t_2$ whose values are cofinal in $\nu(t_2 - E)$. Then $\nu(g(c_n))$ is twice the value of $t_2 - c_n$, which increases strictly. So no such pCs is of transcendental type, and by Lemma 3.58.4, part 2, the type of $t_2$ over $E$ is not transcendental. The extension $F/E$ is immediate (Lemma 9.20.2, part 4), so the type is algebraic. Since $\lambda_1 = -2$ and $\lambda_2 = -1$ are finite, these are data of T5-R, and $F$ is not in cell 1. It is not in cell 2, because the type is not transcendental. $\square$

**Lemma 9.20.4 (the contraction lemma).** Let $K$ be a field with $K_0 \subseteq K \subseteq \mathbb{M}_+$, where $\mathbb{M}_+$ is as in Lemma 9.20.2. Assume that $\nu(\vartheta^\circ - a) < -1$ for each $a \in K^{ac}$. Let $R \in K(X)$ be nonzero, and let $\Delta \in \mathbb{M}_+$ with $\nu(\Delta) \ge -1$. Then $R(\vartheta^\circ)$ and $R(\vartheta^\circ + \Delta)$ are defined and nonzero, and
$$\nu(R(\vartheta^\circ + \Delta) - R(\vartheta^\circ)) > \nu(R(\vartheta^\circ)) + \nu(\Delta) + 1.$$
The hypothesis holds for $K = K_0$ and for $K = K_+ = k_+(u_1, u_2)$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. It is the general form of the estimate in the proof of Proposition 3.59.20, part 4. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The hypothesis gives $\vartheta^\circ \notin K^{ac}$. Write $R = c\prod_j(X - a_j)^{m_j}$ with $c \in K^\times$, distinct $a_j \in K^{ac}$ and $m_j \in \mathbb{Z}$. Then $R(\vartheta^\circ) \ne 0$ is defined. Put $\varepsilon_j = \Delta/(\vartheta^\circ - a_j)$. Since $\nu(\vartheta^\circ - a_j) < -1$, we have $\nu(\varepsilon_j) > \nu(\Delta) + 1 \ge 0$. So $\vartheta^\circ + \Delta - a_j = (\vartheta^\circ - a_j)(1 + \varepsilon_j) \ne 0$, and
$$\frac{R(\vartheta^\circ + \Delta)}{R(\vartheta^\circ)} = \prod_j(1 + \varepsilon_j)^{m_j}.$$
For $m_j \ge 0$ the factor $(1 + \varepsilon_j)^{m_j}$ is $1 + \varepsilon'_j$ with $\nu(\varepsilon'_j) \ge \nu(\varepsilon_j)$. For $m_j < 0$ the same holds, because $(1 + \varepsilon_j)^{-1} = 1 - \varepsilon_j + \varepsilon_j^2 - \cdots$. So the finite product is $1 + \varepsilon$ with $\nu(\varepsilon) > \nu(\Delta) + 1$, and $R(\vartheta^\circ + \Delta) - R(\vartheta^\circ) = R(\vartheta^\circ)\varepsilon$. The hypothesis holds for $K_0$ and for $K_+$ by Lemma 9.20.2, part 2. $\square$

The lemma fails over $E$, because $\vartheta^\circ \in E^{ac}$ (Exercise 3). This is why the arguments below use rational functions over $K_0$ and never over $E$.

### Presentations: what depends on the field

The data are $(x, t_1, t_2)$. Different data can give the same field $F$. This part shows which of the conditions above are properties of $F$.

**Proposition 9.20.5 (what the cells depend on).** Fix $k$ and data $(x, t_1, t_2)$ of Target T5.

1. Whether $F$ has a good pair that generates $F$ depends only on $(k, x, F)$.
2. Whether $F$ lies in cell 1 depends only on $(x, t_1)$.
3. Let $f \in F$ with $E(f) = F$. Then the type of $f$ over $E$ equals the type of $t_2$ over $E$: dense, or transcendental and not dense, or algebraic. So whether $F$ lies in cell 2 depends only on $(x, t_1, F)$.
4. Let the type of $t_2$ over $E$ be algebraic. Then $F$ lies in exactly one of the cells 3 and 4. So for fixed $(x, t_1)$, the cell of $F$ is a property of $F$, and not of $t_2$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The referee report adds that cell 4 must be read as "no good pair that generates $F$", as in the Setting. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The definition of a good pair that generates $F$ uses only $k$, $x$ and $F$. (2) Cell 1 is $\lambda_1 = \infty$, and $\lambda_1 = \operatorname{dist}(t_1, K_0)$.

(3) The field $F = E(t_2)$ is a simple transcendental extension of $E$, and $E(f) = F$. So $f = (at_2 + b)/(ct_2 + d)$ with $a, b, c, d \in E$ and $ad - bc \ne 0$, and $f$ is transcendental over $E$. Then $h(E(f)) = h(F) = F^h$. Apply Corollary 9.4.12 with $H = F^h$, the base $E$, $\eta = t_2$ and $w = f$. By its last sentence, its part 3 applies, because $K_0 \subseteq E \subseteq F^h$ and $F^h$ is immediate over $K_0$ (Lemma 9.1.2, part 2, and the henselization is immediate). Part 1 of the corollary carries the dense case and the transcendental case from $t_2$ to $f$ and back. Part 3 carries the algebraic type.

(4) The type is algebraic, so the data are in Setting S in its main case (the text after the table of the four cells in Section 9.1). Cell 3 asks for a good pair that generates $F$, and cell 4 asks for none. So exactly one holds, and by part 1 this depends only on $(k, x, F)$. With parts 2 and 3 the claim follows. $\square$

**Proposition 9.20.6 (cell 4 is the absence of a generating good pair).** Let $(x, t_1, t_2)$ be data of Target T5. Then $F$ lies in cell 4 if and only if no good pair generates $F$. So whether $F$ lies in cell 4 depends only on $(k, x, F)$, and not on the choice of $t_1$ and $t_2$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it, with the reading of cell 4 of the Setting. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* In cell 1 the pair $(t_2, t_1)$ is good (proof of Proposition 9.2.1), and it generates $F$. In cell 2 the pair $(t_1, t_2)$ is good and generates $F$. In cell 3 a good pair generates $F$ by definition. In cell 4 none does, by definition. Conversely, let no good pair generate $F$. Then $F$ is not in cell 1 or in cell 2. So the type of $t_2$ over $E$ is not transcendental. The set $\nu(t_2 - E)$ has no largest element (Lemma 9.2.2, part 1), and a dense element has the transcendental type (Proposition 9.2.3), so the type is algebraic. By Proposition 9.20.5, part 4, $F$ lies in cell 3 or cell 4, and it is not in cell 3. The last claim is Proposition 9.20.5, part 1. $\square$

So cell 4 is a property of $(k, x, F)$. The cells 2 and 3 are not: Proposition 9.20.27 below gives a field in cell 3 that lies in cell 2 after the two generators are exchanged.

**Proposition 9.20.7 ($\tau$ for the family).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type. Then $\tau(F) \ge 1$, and $\tau(F) = 2$ if and only if $\vartheta^\circ \notin \operatorname{cl}(z)$ and $z \notin \operatorname{cl}(\vartheta^\circ)$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.20.2, part 5, $\vartheta^\circ \in F^h \subseteq \operatorname{cl}(F)$, and so $z = t_2 - \vartheta^\circ \in \operatorname{cl}(F)$. Also $F \subseteq K_0(\vartheta^\circ, z) \subseteq \operatorname{cl}(\vartheta^\circ, z)$. Lemma 9.8.5 with $(s_1, s_2) = (\vartheta^\circ, z)$ gives: $\tau(F) \le 1$ if and only if $\vartheta^\circ \in \operatorname{cl}(z)$ or $z \in \operatorname{cl}(\vartheta^\circ)$. If $\tau(F) = 0$, then $\vartheta^\circ \in \operatorname{cl}(F) \subseteq \operatorname{cl}(\emptyset)$, and $\operatorname{dist}(\vartheta^\circ, K_0^{ac}) = \infty$ by Lemma 9.8.2, part 3. This contradicts Lemma 9.20.2, part 2. $\square$

**Proposition 9.20.8 (the type of $z$ over $B$ is a property of $F$).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type, let $f \in F$ with $E(f) = F$, and put $z_f = f - \vartheta^\circ$. Then $B(z_f) = B(z)$, and $z_f$ has the same type over $B$ as $z$: dense, or transcendental and not dense, or algebraic.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* As in the proof of Proposition 9.20.5, part 3, $f = (at_2 + b)/(ct_2 + d)$ with $a, b, c, d \in E \subseteq B$ and $ad - bc \ne 0$. Since $t_2 = \vartheta^\circ + z$ and $\vartheta^\circ \in B$, the element $z_f$ is the image of $z$ under a Möbius map with coefficients in $B$. So $B(z_f) = B(z)$, and $z_f$ is transcendental over $B$. By Lemma 9.20.2, part 5, $h(B(z_f)) = h(B(z)) = F^h$. Corollary 9.4.12 with $H = F^h$ and the base $B$ gives the claim. Its part 3 applies by its last sentence, because $K_0 \subseteq B \subseteq F^h$. $\square$

The condition of regime (a) is different. It depends on the presentation, as the next proposition shows.

**Proposition 9.20.9 (the algebraic type of $\vartheta^\circ$ over $K_0(z)$ can always be produced).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type with $\nu(z) > 2\sqrt2 - 2$. Choose a monomial $\mu = u_1^au_2^b$ with $2\sqrt2 < \nu(\mu) < \nu(z) + 2$, and put
$$t_2^\natural = t_2 + \mu t_1, \qquad z^\natural = t_2^\natural - \vartheta^\circ = z + \mu t_1.$$

1. $(\vartheta^\circ, z^\natural)$ is a datum of Test 2 type with the same $t_1$, $E$ and $F$. In particular $E(t_2^\natural) = F$.
2. Let $e \in \mathbb{M}$ be a root of $\varphi(X) = \mu^{-1}z$. Then $\nu(e) > -1$, and $\vartheta^\circ + e$ is a root of $X^2 + X + t_1 + \mu^{-1}z \in K_0(z^\natural)[X]$.
3. $\nu(\vartheta^\circ - c) < -1$ for each $c \in K_0(z^\natural)$, and $\operatorname{dist}(\vartheta^\circ, K_0(z^\natural)) = -1$.
4. The type of $\vartheta^\circ$ over $K_0(z^\natural)$ is algebraic. So Proposition 9.4.15 does not apply to the data $(x, t_1, t_2^\natural)$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. Part 2 is in the form of the referee report: any root $e$ will do. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The monomial exists, because the interval has positive length and the values of the monomials form the dense group $\Gamma_0$.

(1) $\nu(\mu t_1) = \nu(\mu) - 2\sqrt2 > 0$, so $\nu(z^\natural) > 0$. Since $\mu t_1 \in B$, we have $B(z^\natural) = B(z)$, and $z^\natural$ is transcendental over $B$. The element $t_2^\natural$ is a Möbius image of $t_2$ over $E$, so $E(t_2^\natural) = F$.

(2) Let $c \in \mathbb{M}$, and let $e$ be a root of $\varphi(X) = c$. If $\nu(e) < 0$, then $\nu(c) = 2\nu(e)$. If $\nu(e) \ge 0$, then $\nu(c) \ge 0$. So $\nu(e) = \nu(c)/2$ if $\nu(c) < 0$, and $\nu(e) \ge 0$ if $\nu(c) \ge 0$. Here $\nu(\mu^{-1}z) = \nu(z) - \nu(\mu) > -2$, so $\nu(e) > -1$ in both cases. Additivity gives $\varphi(\vartheta^\circ + e) = t_1 + \mu^{-1}z$. Finally $t_1 + \mu^{-1}z = \mu^{-1}z^\natural \in K_0(z^\natural)$, and $K_0(z^\natural) = K_0(t_1 + \mu^{-1}z)$.

(3) Put $\vartheta_1 = \vartheta^\circ + e$. Since $\nu(e) > -1 > \gamma_N$, we have $\nu(\vartheta_1 - c'_N) = \gamma_N$. Lemma 9.20.3, part 1, gives $\nu(\vartheta_1 - c) < -1$ for each $c \in K_0(\varphi(\vartheta_1)) = K_0(z^\natural)$. Since $\nu(e) > -1$, $\nu(\vartheta^\circ - c) = \nu(\vartheta_1 - c) < -1$. The elements $c'_N \in K_0$ give the values $\gamma_N$, which tend to $-1$.

(4) The distance is finite, so $\vartheta^\circ$ is not dense over $K_0(z^\natural)$. The element $\vartheta^\circ + e$ is algebraic over $K_0(z^\natural)$, and $\nu(\vartheta^\circ - (\vartheta^\circ + e)) = \nu(e) > -1$. By Lemma 9.6.1, part 1, the type is not transcendental. The extension $K_0(z^\natural, \vartheta^\circ)/K_0(z^\natural)$ lies in $H$, so it is immediate, and the type is algebraic. $\square$

**Example 9.20.10 (a field in cell 3 with $\tau = 1$).** Let $k = k_*$, $\vartheta^\circ = \vartheta$, and $z = u_1^3z_0$ with $z_0 = \sum_{n \ge 1}r_nu_1^n$ as in Example 9.9.7.

1. $\nu(z) = 4$, and $z$ is transcendental over $K_0(\vartheta)$, because $z_0$ is (Example 9.9.7, part 1). The partial sums of $z$ lie in $K_0$, so $z$ and $\zeta = \varphi(z)$ lie in the closure of $K_0$. So $t_1 = \varphi(t_2) + \zeta$ lies in the closure of $U$, the pair $(t_2, t_1)$ is good, $F$ lies in cell 3, and $\tau(F) = 1$ ($F \subseteq \operatorname{cl}(t_2)$, and Proposition 9.20.7).
2. Take $\mu = u_1^3$: $2\sqrt2 \approx 2.828 < 3 < \nu(z) + 2 = 6$. Then $z^\natural = u_1^3(z_0 + t_1)$ and $\nu(z^\natural) = 3 - 2\sqrt2 \approx 0.1716$.
3. Here $\mu^{-1}z = z_0$ has the value $1$. The series $e = \sum_{j \ge 0}z_0^{2^j}$ converges, and $\varphi(e) = \sum_{j \ge 1}z_0^{2^j} + \sum_{j \ge 0}z_0^{2^j} = z_0$, with $\nu(e) = 1$.
4. By Proposition 9.20.9, $\vartheta$ has algebraic type over $K_0(z^\natural)$, and $\operatorname{dist}(\vartheta, K_0(z^\natural)) = -1$.

So the condition "$\vartheta$ of algebraic type over $K_0(z)$" holds for a presentation of a field in cell 3 with $\tau = 1$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The numbers are a direct computation.

This statement is not in Lean.

**Example 9.20.11 (the field $F_*$ with $\vartheta'$ of algebraic type).** Take $F_*$ of Section 9.8: $k = k_*$, $\vartheta^\circ = \vartheta'$, and $z = \sum_nr_nu_1\tau_n$ with $\nu(z) = 3 - \sqrt2 \approx 1.5858$. Take $\mu = u_1^3$: $2\sqrt2 \approx 2.828 < 3 < \nu(z) + 2 \approx 3.586$. Then
$$t_2^\natural = t_2 + u_1^3t_1, \qquad z^\natural = z + u_1^3t_1, \qquad \nu(u_1^3t_1) = 3 - 2\sqrt2 \approx 0.1716,$$
and $\nu(z^\natural) = 3 - 2\sqrt2$, because the two values differ. Next $\nu(u_1^{-3}z) = -\sqrt2$, so each root $e$ of $\varphi(X) = u_1^{-3}z$ has $\nu(e) = -\sqrt2/2 \approx -0.7071 > -1$. The value $-\sqrt2/2$ is not in $\Gamma_0$, so $e \in \mathbb{M} \setminus H$. Lemma 9.20.3 allows this. By Proposition 9.20.9, $\vartheta'$ has algebraic type over $K_0(z^\natural)$. Also $\tau(F_*) = 2$ (Theorem 9.8.15, part 2), and $F_*$ lies in cell 3 (Corollary 9.18.2, and Example 9.20.21 below). So $(x, t_1, t_2^\natural)$ is an explicit member of the family with $\tau = 2$, to which Proposition 9.4.15 does not apply, and it lies in cell 3.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The numbers are a direct computation.

This statement is not in Lean.

So the condition "$\vartheta$ has algebraic type over $K_0(z)$" does not select hard fields. By Proposition 9.20.8 the right condition is the type of $z$ over $B$. The next part shows that only regime (A) can give a field outside cell 3.

### The lower bound by contraction

From here to Corollary 9.20.20, $(\vartheta^\circ, z)$ is a datum of Test 2 type over an algebraically closed field $k$ of characteristic $2$, with no further hypothesis on $k$.

**Proposition 9.20.12 (the distance to $U$ is at least the distance to $B$).** Let $w \in B$ with $\nu(z - w) > \nu(z)$. Write $w = R(\vartheta^\circ)$ with $R \in K_0(X)$, and put $Y_0 = 0$ and $Y_{j+1} = R(t_2 - Y_j)$. Then $Y_j$ is defined, $Y_j \in U$, and
$$\nu(z - Y_j) \ge \min\big(\nu(z - w), \nu(z) + j(\nu(z) + 1)\big).$$
So $\operatorname{dist}(z, U) \ge \operatorname{dist}(z, B)$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $\gamma = \nu(z - w)$ and $\delta_j = z - Y_j$. Since $\gamma > \nu(z)$, $\nu(w) = \nu(z)$. We show by induction on $j$ that $Y_j \in U$ is defined and $\nu(\delta_j) \ge \min(\gamma, \nu(z) + j(\nu(z) + 1))$. For $j = 0$, $\delta_0 = z$. Assume the claim for $j$. Then $\nu(\delta_j) \ge \nu(z) > 0 \ge -1$. We have $t_2 - Y_j = \vartheta^\circ + \delta_j$. Lemma 9.20.4 with $K = K_0$ and $\Delta = \delta_j$ shows that $Y_{j+1} = R(\vartheta^\circ + \delta_j)$ is defined, and
$$\nu(R(\vartheta^\circ + \delta_j) - R(\vartheta^\circ)) > \nu(w) + \nu(\delta_j) + 1.$$
The element $Y_{j+1}$ lies in $K_0(t_2)$, because $R \in K_0(X)$ and $Y_j \in U$. Now
$$\delta_{j+1} = (z - w) - \big(R(\vartheta^\circ + \delta_j) - R(\vartheta^\circ)\big),$$
so $\nu(\delta_{j+1}) \ge \min(\gamma, \nu(z) + 1 + \nu(\delta_j)) \ge \min(\gamma, \nu(z) + (j + 1)(\nu(z) + 1))$. Since $\nu(z) + 1 > 1$, the second term exceeds $\gamma$ for large $j$, and then $\nu(z - Y_j) \ge \gamma$. This gives $\operatorname{dist}(z, U) \ge \nu(z - w)$ for each such $w$. If no $w \in B$ has $\nu(z - w) > \nu(z)$, then $\operatorname{dist}(z, B) = \nu(z) = \nu(z - 0)$ with $0 \in U$. $\square$

This contains Proposition 3.59.20, parts 4 and 5, where $z$ is a special series in $u_1^3\vartheta$. Lemma 3.59.12 asks for a contracting family of functions. Lemma 9.20.4 shows that every rational function over $K_0$ contracts at $\vartheta^\circ$, so this hypothesis is automatic in the family. Example 3.59.21, part (a), says that the method of Lemma 3.59.12 fails when $z$ is not in the closure of $K_0(\vartheta)$. The lower bound $\operatorname{dist}(z, U) \ge \operatorname{dist}(z, B)$ survives in all cases.

**Corollary 9.20.13 (regime (b0)).** Let $z$ be dense over $B$. Then $z$ and $t_1$ lie in the closure of $U$, the pair $(t_2, t_1)$ is good with $t_1$ dense over $U$, $F$ lies in cell 3, $\tau(F) = 1$, and M($F$) holds.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Proposition 9.20.12 gives $\operatorname{dist}(z, U) = \infty$. The closure of $U$ is a field, so it contains $\zeta = \varphi(z)$ and $t_1 = \varphi(t_2) + \zeta$. The element $t_1$ is transcendental over $U$, because $F$ has transcendence degree $2$ over $K_0$. So $(t_2, t_1)$ is good, and it generates $F$. By Lemma 9.20.3, part 2, the type of $t_2$ over $E$ is algebraic, so $F$ lies in cell 3. Corollary 3.59.11 with $(y_1, y_2) = (t_2, t_1)$ gives M($F$). Also $F \subseteq \operatorname{cl}(t_2)$, so $\tau(F) \le 1$, and $\tau(F) = 1$ by Proposition 9.20.7. $\square$

### The upper bound by a perturbation that fixes $t_2$

The upper bound needs fresh constants. We add them outside $k$, and we read the result back.

**Lemma 9.20.14 (extension of the constants).** Let $k_+ \supseteq k$ be algebraically closed, $\mathbb{M}_+ = k_+((u^G)) \supseteq \mathbb{M}$, and $K_+ = k_+(u_1, u_2)$. Let $L$ be a subfield of $\mathbb{M}$ with $K_0 \subseteq L$, and let $L_+ = k_+L$ be the compositum in $\mathbb{M}_+$. Let $y \in \mathbb{M}$ be of transcendental type over $L$ with $\Lambda = \operatorname{dist}(y, L) < \infty$, and let $(w_\rho)$ be a pCs in $L$ with the limit $y$ whose values are cofinal in $\nu(y - L)$. Then $\operatorname{dist}(y, L_+) = \Lambda$, $y$ is of transcendental type over $L_+$, and $(w_\rho)$ is of transcendental type over $L_+$ with values cofinal in $\nu(y - L_+)$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $A$ be a transcendence basis of $k_+$ over $k$.

Step 1 (the Gauss property). Let $\alpha_1, \dots, \alpha_r \in A$ be distinct, and let $c_i \in \mathbb{M}$ for finitely many multi-indices $i$, not all $0$. Then $\nu(\sum_ic_i\alpha^i) = \min_i\nu(c_i)$. Indeed, let $\gamma$ be the minimum. At each exponent below $\gamma$ all $c_i$ have the coefficient $0$. At $\gamma$ the coefficient of the sum is $\sum_i(c_i)_\gamma\alpha^i$. This is a nonzero polynomial with coefficients in $k$, evaluated at elements that are algebraically independent over $k$, so it is not $0$.

Step 2. By Lemma 3.58.4, part 2, $(w_\rho)$ is of transcendental type over $L$. Let $f \in L(A)[X]$ be nonzero. It involves finitely many $\alpha_1, \dots, \alpha_r \in A$, and $f = D^{-1}\sum_i\alpha^if_i(X)$ with $D \in L[\alpha_1, \dots, \alpha_r]$ nonzero and $f_i \in L[X]$ not all $0$. Since $f_i(w_\rho) \in L \subseteq \mathbb{M}$, Step 1 gives $\nu(f(w_\rho)) = \min_{f_i \ne 0}\nu(f_i(w_\rho)) - \nu(D)$. Each $\nu(f_i(w_\rho))$ is eventually constant, so $\nu(f(w_\rho))$ is. So $(w_\rho)$ is of transcendental type over $L(A)$. By Lemma 3.58.4, part 1, its values are cofinal in $\nu(y - L(A))$. So $\operatorname{dist}(y, L(A)) = \Lambda$, and the type of $y$ over $L(A)$ is transcendental.

Step 3. The field $k_+$ is algebraic over $k(A)$, so $L_+$ is algebraic over $L(A)$. Lemma 9.6.1, part 3, in the algebraically closed field $\mathbb{M}_+$, gives $\operatorname{dist}(y, L_+) = \Lambda$, the supremum is not attained, and the type over $L_+$ is transcendental. The values of $(w_\rho)$ tend to $\Lambda$, so they are cofinal in $\nu(y - L_+)$, and Lemma 3.58.4, part 2, shows that $(w_\rho)$ is of transcendental type over $L_+$. $\square$

**Theorem 9.20.15 (the distance to $U^{ac}$ is at most the distance to $B$).** Let $z$ be of transcendental type over $B$ with $\Lambda_0 = \operatorname{dist}(z, B) < \infty$. Let $k_+$ be the algebraic closure of $k(\alpha_n : n \ge 1)$, with $\alpha_n$ algebraically independent over $k$, let $\mathbb{M}_+ = k_+((u^G))$, $K_+ = k_+(u_1, u_2)$ and $U_+ = K_+(t_2)$. Then $\nu(z - a) < \Lambda_0$ for each $a \in U_+^{ac}$, in particular for each $a \in U^{ac}$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it line by line. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 0. The supremum $\Lambda_0$ is not attained in $B$ (Lemma 9.20.2, part 6), and $\nu(z - 0) = \nu(z)$, so $\Lambda_0 > \nu(z) > 0$. By Lemma 3.58.4, part 2, there is a pCs $(w_\rho)$ in $B$ with the limit $z$ whose values $\gamma'_\rho = \nu(z - w_\rho)$ are cofinal in $\nu(z - B)$. We may take $\gamma'_\rho > \nu(z)$, so $\nu(w_\rho) = \nu(z)$. Write $w_\rho = R_\rho(\vartheta^\circ)$ with $R_\rho \in K_0(X)$, and put $B_+ = K_+(\vartheta^\circ) = k_+B$. By Lemma 9.20.14 with $L = B$, the pCs $(w_\rho)$ is of transcendental type over $B_+$, its values are cofinal in $\nu(z - B_+)$, and $\operatorname{dist}(z, B_+) = \Lambda_0$.

Step 1 (the perturbation). Fix $J \ge 1$. Choose $\ell_1 < \ell_2 < \cdots$ in $\Gamma_0$ with $\Lambda_0 < \ell_n < \Lambda_0 + 1/J$. This is possible, because $\Gamma_0$ is dense in $\mathbb{R}$. Put
$$\Delta = \sum_{n \ge 1}\alpha_nu^{\ell_n} \in \mathbb{M}_+, \qquad \vartheta_1 = \vartheta^\circ + \Delta, \qquad z_1 = z + \Delta.$$
Then $\nu(\Delta) = \ell_1 > \Lambda_0 > 0$, and $\vartheta_1 + z_1 = t_2 + 2\Delta = t_2$, because $p = 2$. The same series is added to both summands, so $t_2$ does not move.

Step 2 ($\vartheta^\circ$ and $\vartheta_1$). Since $\nu(\Delta) > 0 > \gamma_N$, $\nu(\vartheta_1 - c'_N) = \gamma_N$. By Lemma 9.20.2, part 1, $(c'_N)$ is of transcendental type over $K_+$. By Lemma 3.58.3, part 3, $\nu(f(\vartheta^\circ))$ and $\nu(f(\vartheta_1))$ are both the eventual value of $\nu(f(c'_N))$, for each nonzero $f \in K_+[X]$. So there is a valued isomorphism $\sigma_0 : B_+ \to K_+(\vartheta_1)$ over $K_+$ with $\sigma_0(\vartheta^\circ) = \vartheta_1$.

Step 3 ($z$ and $z_1$). We have $\sigma_0(w_\rho) = R_\rho(\vartheta_1)$. Lemma 9.20.4 with $K = K_+$ gives
$$\nu(R_\rho(\vartheta_1) - R_\rho(\vartheta^\circ)) > \nu(w_\rho) + \nu(\Delta) + 1 = \nu(z) + \ell_1 + 1 > \Lambda_0.$$
In
$$z_1 - \sigma_0(w_\rho) = (z - w_\rho) + \Delta - \big(R_\rho(\vartheta_1) - R_\rho(\vartheta^\circ)\big)$$
the first term has the value $\gamma'_\rho < \Lambda_0$, and the other two have values larger than $\Lambda_0$. So $\nu(z_1 - \sigma_0(w_\rho)) = \gamma'_\rho$. So $z_1$ is a limit of the pCs $(\sigma_0(w_\rho))$ in $K_+(\vartheta_1)$, and this pCs is of transcendental type over $K_+(\vartheta_1)$, because $\sigma_0$ is a valued isomorphism. Lemma 3.58.3, part 3, over $B_+$ for $z$ and over $K_+(\vartheta_1)$ for $z_1$, gives $\nu(f(z)) = \nu(f^{\sigma_0}(z_1))$ for each nonzero $f \in B_+[X]$, where $f^{\sigma_0}$ is $f$ with $\sigma_0$ applied to the coefficients. So $\sigma_0$ extends to a valued isomorphism $\sigma : B_+(z) \to K_+(\vartheta_1, z_1)$ with $\sigma(z) = z_1$. Then $\sigma(t_2) = \vartheta_1 + z_1 = t_2$, so $\sigma$ is the identity on $U_+$.

Step 4 (the algebraic closures). Extend $\sigma$ to a field isomorphism of the algebraic closures in $\mathbb{M}_+$, and make it valued by composing with an automorphism of $B_+(z)^{ac}$ over $B_+(z)$, as in Step 2 of the proof of Lemma 9.20.3. The extension still fixes $U_+ \subseteq B_+(z)$. So it maps $U_+^{ac}$ onto $U_+^{ac}$: it permutes the roots in $\mathbb{M}_+$ of each polynomial over $U_+$.

Step 5 (the coefficient lemma). The coefficients of $z$ lie in $k$, so the coefficient of $z_1$ at $\ell_n$ is $z_{\ell_n} + \alpha_n$ with $z_{\ell_n} \in k$. These elements are algebraically independent over $k$. The coefficients of $t_2$ lie in $k$, so the field $k_S$ of Section 9.9 for $S = \{t_2\}$, computed in $k_+$, lies in $k$. Lemma 9.9.1, part 3, for the field of constants $k_+$, gives $\nu(z_1 - a') < \lim_n\ell_n \le \Lambda_0 + 1/J$ for each $a' \in U_+^{ac}$.

Step 6. Let $a \in U_+^{ac}$. Then $\sigma(a) \in U_+^{ac}$, and
$$\nu(z - a) = \nu(\sigma(z) - \sigma(a)) = \nu(z_1 - \sigma(a)) < \Lambda_0 + 1/J.$$
Since $J$ is arbitrary, $\nu(z - a) \le \Lambda_0$. If $\nu(z - a) = \Lambda_0$ for some $a \in U_+^{ac}$, then Lemma 9.20.2, part 6, for the algebraically closed field $U_+^{ac}$, gives $a' \in U_+^{ac}$ with $\nu(z - a') > \Lambda_0$, a contradiction. So $\nu(z - a) < \Lambda_0$. Finally $U^{ac} \subseteq U_+^{ac}$. $\square$

Theorem 9.18.1 perturbs one series of $F_*$ with fresh coefficients inside $k$. Here both $\vartheta^\circ$ and $z$ move by the same $\Delta$, and the field $U_+$ is fixed pointwise. That is what lets Lemma 9.9.1 act on the base $U$ itself. Lemma 9.20.14 removes the need for fresh constants inside $k$: they are added outside $k$, and the conclusion is read back on $U^{ac} \subseteq U_+^{ac}$.

**Remark 9.20.16 (a heuristic on the scope of the method).** The characteristic enters Theorem 9.20.15 only through Step 1 and through the facts of Lemma 9.20.2 on $\vartheta^\circ$. With $z_1 = z - \Delta$ the identity $\vartheta_1 + z_1 = t_2$ holds in every characteristic, and the coefficients $z_{\ell_n} - \alpha_n$ are still algebraically independent over $k$. This suggests that Theorem 9.20.15 holds for an element $\eta$ in place of $\vartheta^\circ$ that is a limit of a pCs of transcendental type over $K_0$ with coefficients in $k$, satisfies $\nu(\eta - a) < \delta$ for each $a \in K_0^{ac}$, where $\delta$ is the breadth of $\eta$ over $K_0$, and has $\nu(z) > \delta$. In Theorem 9.20.17 below, characteristic $2$ also enters through the Artin-Schreier transfer from $z$ to $t_1$.

Status: proved in characteristic $2$ for $\eta = Y = \sum_nc_nu^{-\delta_n}$ of Hahn type, with the breadth $0$ and coefficients in $k$ (Section 9.33, Part G: Lemmas 9.33.46 to 9.33.48, Proposition 9.33.49 and Theorems 9.33.51 and 9.33.52). It is still a heuristic for a general $\eta$ and for $p \ge 3$. For those cases a proof needs a form of Lemma 9.20.4 and of Proposition 9.20.12 with $-1$ replaced by $\delta$, and a transfer from $z$ to $t_1$ for additive polynomials of degree $p$. For $\eta$ of Hahn type and every $p$, Remark 9.33.55 expects the same proof to work; this is not yet refereed. The referee report on the round 15 research notes asks that the general item be labelled as a heuristic.

This statement is not in Lean.

### The main theorem

**Theorem 9.20.17 (regime (b1) lies in cell 3).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type over an algebraically closed field $k$ of characteristic $2$. Let $z$ be of transcendental type over $B = K_0(\vartheta^\circ)$ and not dense, and put $\Lambda_0 = \operatorname{dist}(z, B)$.

1. $\operatorname{dist}(z, U) = \operatorname{dist}(z, U^{ac}) = \Lambda_0$, the supremum is not attained in $U^{ac}$, and $z$ is of transcendental type over $U$.
2. $\operatorname{dist}(t_1, U) = \operatorname{dist}(t_1, U^{ac}) = \Lambda_0$, and $t_1$ is of transcendental type over $U$ and not dense.
3. The pair $(t_2, t_1)$ is a good pair of transcendental type that generates $F$. So $F$ lies in cell 3, M($F$) holds, and $\nu$ has local uniformization on $F$.
4. $z \notin \operatorname{cl}(t_2)$, $\vartheta^\circ \notin \operatorname{cl}(t_2)$ and $z \notin \operatorname{cl}(\vartheta^\circ)$. So $\tau(F) = 2$ if and only if $\vartheta^\circ \notin \operatorname{cl}(z)$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it in all four parts. It holds for every algebraically closed $k$ of characteristic $2$, in particular for $k = \overline{\mathbb{F}}_2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Proposition 9.20.12 gives $\operatorname{dist}(z, U) \ge \Lambda_0$. Theorem 9.20.15 gives $\nu(z - a) < \Lambda_0$ for each $a \in U^{ac}$. So both distances are $\Lambda_0$, the supremum is not attained in $U^{ac}$, and Lemma 9.6.1, part 2, gives the transcendental type.

(2) The Artin-Schreier transfer. We have $t_1 = \varphi(\vartheta^\circ) = \varphi(t_2) + \varphi(z)$ with $\varphi(t_2) \in U$, so it suffices to treat $\zeta = \varphi(z)$. Let $a \in \mathbb{M}$ with $\nu(z - a) > 0$. Then $\zeta - \varphi(a) = (z - a)(z - a + 1)$ has the value $\nu(z - a)$. Taking $a \in U$ with $\nu(z - a)$ close to $\Lambda_0$ gives $\operatorname{dist}(\zeta, U) \ge \Lambda_0$. Conversely, let $b \in U^{ac}$. If $\nu(\zeta - b) \le 0$, then $\nu(\zeta - b) < \Lambda_0$. Let $\nu(\zeta - b) > 0$, and let $a \in U^{ac}$ with $\varphi(a) = b$. Then $(z - a)(z - a + 1) = \zeta - b$ has a positive value. The two factors differ by $1$, so one of them has a positive value and the other has the value $0$. Let $a' \in \{a, a + 1\} \subseteq U^{ac}$ be the element with $\nu(z - a') > 0$. Then $\nu(\zeta - b) = \nu(z - a') < \Lambda_0$ by part 1. So $\nu(\zeta - b) < \Lambda_0$ for each $b \in U^{ac}$, $\operatorname{dist}(\zeta, U) = \operatorname{dist}(\zeta, U^{ac}) = \Lambda_0$, and Lemma 9.6.1, part 2, gives the transcendental type. The translation by $\varphi(t_2) \in U$ changes none of this, so the claims hold for $t_1$.

(3) The element $t_1$ is transcendental over $U$, because $F$ has transcendence degree $2$ over $K_0$, and $F = k(x, t_2, t_1)$. By part 2 the pair $(t_2, t_1)$ is good. By Lemma 9.20.3, part 2, the type of $t_2$ over $E$ is algebraic. So $F$ lies in cell 3. Corollary 3.59.11 with $(y_1, y_2) = (t_2, t_1)$ gives M($F$), and Lemma 3.45.6 gives local uniformization.

(4) By part 1 and Lemma 9.8.2, part 3, $z \notin \operatorname{cl}(t_2)$. Since $\operatorname{cl}(t_2)$ is a field that contains $t_2$, also $\vartheta^\circ = t_2 - z \notin \operatorname{cl}(t_2)$. By Lemma 9.6.1, part 3, $\operatorname{dist}(z, B^{ac}) = \Lambda_0 < \infty$, so $z \notin \operatorname{cl}(\vartheta^\circ)$. The last claim is Proposition 9.20.7. $\square$

For the field $F_*$, part 1 is Theorem 9.18.1, part 1, and part 2 gives $\delta^{ac} = 2$ in Theorem 9.18.1, part 2 (Example 9.20.21). Theorem 9.20.17 does not give the claims of Theorem 9.18.1 on $\delta^*$ and on $A(U) = N(U)$.

**Corollary 9.20.18 (the family outside regime (A)).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type. Then $F$ lies in cell 3 in each of these cases.

- (a) $\vartheta^\circ$ is dense or of transcendental type over $K_0(z)$. Then the pair $(\zeta, t_2)$ is good and generates $F$.
- (b0) $z$ is dense over $B$. Then $(t_2, t_1)$ is good, with $t_1$ dense over $U$.
- (b1) $z$ is of transcendental type over $B$ and not dense. Then $(t_2, t_1)$ is good, with $t_1$ of transcendental type over $U$.

In particular, if $z$ is not of algebraic type over $B$, then $F$ lies in cell 3 with the good pair $(t_2, t_1)$, and M($F$) holds. This is a property of $(x, t_1, F)$: it does not depend on the choice of $t_2$ with $E(t_2) = F$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (a) For $\vartheta^\circ = \vartheta$ this is Proposition 9.4.15. Its proof, and the proof of Proposition 3.59.22 that it uses, need only that $\nu(\vartheta^\circ - c) < -1$ for $c \in K_0$, that the fields lie in $H$, that $\vartheta^\circ \in F^h$, and that $\nu(z) > 0$. These hold for every datum by Lemma 9.20.2, parts 2, 4 and 5. (b0) is Corollary 9.20.13, and (b1) is Theorem 9.20.17, part 3. If $z$ is not of algebraic type over $B$, then $z$ is in regime (b0) or (b1). The last claim is Proposition 9.20.8. $\square$

**Corollary 9.20.19 (Question 3.59.23).** Keep the data of Question 3.59.23: $k = \overline{\mathbb{F}}_2$, $z \in H$ with $\nu(z) > 0$, transcendental over $K_0(\vartheta)$ and not in the closure of $K_0(\vartheta)$, and $F = E(\vartheta + z)$.

1. If the approximation type of $z$ over $K_0(\vartheta)$ is transcendental, then $F$ lies in cell 3 and M($F$) holds.
2. So the open part of Question 3.59.23 is contained in case (c) of Example 3.59.21: $z$ is of algebraic type over $K_0(\vartheta)$ and not dense. Within it, a member is still settled by Proposition 3.59.22 if, for some $f \in F$ with $E(f) = F$ and $\nu(f - \vartheta) > 0$, $\vartheta$ is dense or of transcendental type over $K_0(f - \vartheta)$.
3. Case (b) of Example 3.59.21 is settled without Question 3.59.15: if $z$ is a limit of a pCs in $K_0(\vartheta)$ of transcendental type, then M($F$) holds.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. Part 2 has the wording of the referee report: the research notes said "exactly case (c)", and this overstates. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Proposition 3.58.12, part 1, $(\vartheta, z)$ is a datum of Test 2 type. (1) The element $z$ is not dense over $B = K_0(\vartheta)$ by hypothesis, so Theorem 9.20.17 applies. (2) The extension $B(z)/B$ is immediate, so $z$ is of transcendental type or of algebraic type over $B$, and part 1 settles the first case. Let $f \in F$ with $E(f) = F$ and $\nu(f - \vartheta) > 0$. By Proposition 9.20.8, $f - \vartheta$ is transcendental over $B$, so $(\vartheta, f - \vartheta)$ is a datum with the same field $F$, and Corollary 9.20.18, case (a), applies to it. (3) By Lemma 3.58.4, part 1, the type of $z$ over $K_0(\vartheta)$ is transcendental, and part 1 applies. $\square$

The proof of part 3 gives M($F$) directly for the field of Example 3.59.21, part (b), with no passage through the field $F' = F(\vartheta)$ of Theorem 3.59.14.

**Corollary 9.20.20 ((Q-a) is empty).** In the data of Question 3.59.23, no $z$ satisfies (Q-a): it is never the case that $z$ is of transcendental type over $K_0(\vartheta)$ and $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) = \operatorname{dist}(\vartheta, K_0(z)^{ac}) = \infty$ (Section 9.5). So the hypotheses of Proposition 9.5.19, of Theorem 9.5.20, of Question 9.7.7 and of Example 9.10.14 are never satisfied, and the open part of (Q-a) named in Example 9.10.14 (pure Type I at $t_2$) does not occur.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it and listed the items of the handbook with empty hypotheses. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Corollary 9.8.11, part 3, (Q-a) holds if and only if $\vartheta \in \operatorname{cl}(t_2)$. If $z$ is of transcendental type over $K_0(\vartheta)$, then Theorem 9.20.17, part 4, gives $\vartheta \notin \operatorname{cl}(t_2)$. So (Q-a) never holds. The four items named assume (Q-a). $\square$

We say what is new here, and what was known. For the data of Question 3.59.23 with $z$ of transcendental type, Corollary 9.8.11, part 3, and Proposition 9.5.6 already gave M($F$) outside (Q-a). For the property M alone, Theorem 9.20.17 adds only (Q-a), which is now empty. Its real additions are the cell, that is the good pair $(t_2, t_1)$, a direct proof, every algebraically closed $k$, and every $\vartheta^\circ$ of Definition 9.20.1. Theorem 9.10.16, part 6, is vacuous for $\eta = \vartheta^\circ$ in this family: a field of the family with $z$ dense or of transcendental type over $K_0(\vartheta^\circ)$ lies in cell 3 by Corollary 9.20.18, while (O) lies in cell 4 by Definition 9.10.15, part 1. This is vacuity, not a contradiction.

### Explicit numbers

**Example 9.20.21 (the field $F_*$ again).** Take $F_*$ of Section 9.8, with $\vartheta^\circ = \vartheta'$, $z = \sum_nr_nu_1\tau_n$ and $z_N = \sum_{n \le N}r_nu_1\tau_n \in K_0$. By Lemma 9.8.14, parts 1 and 3, $z$ is of transcendental type over $K_0(\vartheta')$, with $\Lambda_0 = \operatorname{dist}(z, K_0(\vartheta')) = 2$. The approximants of Step 0 of Theorem 9.20.15 can be taken constant in $\vartheta'$: $w_N = z_N$, with $R_N$ constant. So Proposition 9.20.12 stops at $Y_1 = z_N \in U$. Put $b_N = \varphi(t_2) + \varphi(z_N) \in U$. Then $t_1 - b_N = \varphi(z - z_N)$, and
$$\nu(t_1 - b_N) = \nu(z - z_N) = 1 + s_{N+1} = 2 - \lambda^{N+1}.$$
With $\lambda^2 = 3 - 2\sqrt2$, $\lambda^3 = 5\sqrt2 - 7$, $\lambda^4 = 17 - 12\sqrt2$ and $\lambda^5 = 29\sqrt2 - 41$, the values for $N = 1, 2, 3, 4$ are
$$2\sqrt2 - 1 \approx 1.8284, \quad 9 - 5\sqrt2 \approx 1.9289, \quad 12\sqrt2 - 15 \approx 1.9706, \quad 43 - 29\sqrt2 \approx 1.9878.$$
This is the pCs of Corollary 9.18.2. Theorem 9.20.17 gives $\operatorname{dist}(z, U^{ac}) = \operatorname{dist}(t_1, U^{ac}) = 2$ and the cell 3 verdict again. So it gives a second proof of Theorem 9.18.1, part 1, of the equality $\delta^{ac} = 2$ in its part 2, and of Corollary 9.18.2. The upper bound now comes from Theorem 9.20.15, which does not use the constants $\sigma_n$ and $r_n$ of $k_*$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them recomputed the numbers. The numbers are a direct computation.

This statement is not in Lean.

**Example 9.20.22 (a member of regime (b1) with approximants that are not constant).** Let $k = k_*$ and $\vartheta^\circ = \vartheta$. Put $\rho = \sum_{n \ge 1}r_n\tau_n$, with support $\{s_n\} \subset (0, 1)$ and coefficients $r_n$, $\rho_N = \sum_{n \le N}r_n\tau_n$, and
$$z = u_1^4\vartheta\rho \in H.$$

1. $\nu(u_1^4\vartheta) = 4 - \sqrt2 \approx 2.5858$ and $\nu(\rho) = s_1 = 2 - \sqrt2 \approx 0.5858$, so $\nu(z) = 6 - 2\sqrt2 \approx 3.1716$.
2. Lemma 9.9.1, part 3, with $S = \{\vartheta\}$, $\theta = \rho$ and $e_n = s_n$ gives $\nu(\rho - a) < 1$ for each $a \in B^{ac}$. Here $k_S = \overline{\mathbb{F}}_2$, and the coefficients $r_n$ are algebraically independent over it. For $a \in B^{ac}$ we have $z - a = u_1^4\vartheta(\rho - a/(u_1^4\vartheta))$ with $a/(u_1^4\vartheta) \in B^{ac}$, so $\nu(z - a) < 5 - \sqrt2 \approx 3.5858$. In particular $z$ is transcendental over $B$.
3. The elements $w_N = u_1^4\vartheta\rho_N = R_N(\vartheta) \in B$, with $R_N(Y) = u_1^4\rho_NY$, have $\nu(z - w_N) = 4 - \sqrt2 + s_{N+1}$, which tends to $5 - \sqrt2$. So $\Lambda_0 = \operatorname{dist}(z, B) = 5 - \sqrt2$, and by part 2 and Lemma 9.6.1, part 2, the type of $z$ over $B$ is transcendental. So $(\vartheta, z)$ is a datum in regime (b1), and $R_N$ is not constant.
4. In Proposition 9.20.12, $Y_1 = R_N(t_2) = u_1^4\rho_Nt_2 \in U$, and $z - Y_1 = u_1^4\vartheta(\rho - \rho_N) - u_1^4\rho_Nz$. The first term has the value $4 - \sqrt2 + s_{N+1} < 5 - \sqrt2$. The second has the value $4 + s_1 + \nu(z) = 12 - 3\sqrt2 \approx 7.7574$. So $\nu(z - Y_1) = 4 - \sqrt2 + s_{N+1}$, and one step suffices.
5. Put $b_N = \varphi(t_2) + \varphi(u_1^4\rho_Nt_2) \in U$. Then $\nu(t_1 - b_N) = \nu(z - Y_1) = 5 - \sqrt2 - \lambda^{N+1}$. For $N = 1, 2, 3, 4$ the values are
$$2 + \sqrt2 \approx 3.4142, \quad 12 - 6\sqrt2 \approx 3.5147, \quad 11\sqrt2 - 12 \approx 3.5563, \quad 46 - 30\sqrt2 \approx 3.5736.$$
6. By Theorem 9.20.17, $t_1$ is of transcendental type over $U$ with $\operatorname{dist}(t_1, U) = 5 - \sqrt2$, $(t_2, t_1)$ is a good pair, $F$ lies in cell 3, and M($F$) holds.

This is the analogue over $k_*$ of Example 3.59.21, part (b). It is not a member of Question 3.59.23, where $k = \overline{\mathbb{F}}_2$. Before this section, Example 3.59.21, part (b), gave only M($F'$) for the field $F' = F(\vartheta)$. The value of $\tau(F)$ is not decided here: $z \notin \operatorname{cl}(\vartheta)$ by part 2, and we do not know whether $\vartheta \in \operatorname{cl}(z)$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them recomputed it. The referee report adds that $k = k_*$ here. The upper bound needs Theorem 9.20.15: Lemma 9.9.1 does not apply over $U$ directly, because the $r_n$ occur in $t_2$. The numbers are a direct computation.

This statement is not in Lean.

### Regime (A): what it needs

After Corollary 9.20.18, a datum of Test 2 type can give a field outside cell 3 only if $z$ is in regime (A): $z$ is of algebraic type over $B = K_0(\vartheta^\circ)$ and not dense. This part shows that regime (A) is the same as a defect of the henselian field $h(B)$.

**Proposition 9.20.23 (regime (A) forces a defect over $h(B)$).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type in regime (A), and put $\Lambda = \operatorname{dist}(z, B) < \infty$.

1. $\Lambda > \nu(z)$, and there is $b \in B^{ac}$ with $\nu(z - b) \ge \Lambda$.
2. For each such $b$: $b \notin h(B)$, $\nu(b) = \nu(z)$, and $\nu(b - c) = \nu(z - c) < \Lambda$ for each $c \in h(B)$. So $\nu(b - h(B)) = \nu(z - h(B))$, and this set has no largest element.
3. A pCs $(c_\rho)$ in $B$ with the limit $z$ whose values are cofinal in $\nu(z - B)$ is a pCs in $h(B)$ of algebraic type over $h(B)$, with the limit $b$ and with no limit in $h(B)$. So $h(B)$ is not algebraically maximal: it has a proper immediate algebraic extension [Kap42, Theorem 3].
4. So if $h(K_0(\vartheta^\circ))$ is algebraically maximal, then every datum of Test 2 type with this $\vartheta^\circ$ lies in cell 3, and M($F$) holds. For $\vartheta^\circ = \vartheta$ this field is $h(K_0(w)) = h(k(u_1, u_2, w))$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The supremum $\Lambda$ is not attained in $B$ (Lemma 9.20.2, part 6), and $\nu(z - 0) = \nu(z)$, so $\Lambda > \nu(z)$. The type of $z$ over $B$ is not transcendental, so Lemma 9.6.1, part 2, gives $b \in B^{ac}$ with $\nu(z - b) \ge \Lambda$.

(2) The field $H$ is henselian, so $h(B) \subseteq H$. By Lemma 3.57.1, part 1, $h(B)$ lies in the closure of $B$. So $\operatorname{dist}(z, h(B)) = \Lambda$. Since $z$ is transcendental over $B$, $z \notin h(B)$, and Lemma 9.20.2, part 6, with $L = h(B)$ shows that the supremum is not attained: $\nu(z - c) < \Lambda \le \nu(z - b)$ for $c \in h(B)$. So $\nu(b - c) = \nu(z - c)$. With $c = 0$ we get $\nu(b) = \nu(z)$. If $b \in h(B)$, then $c = b$ gives $\infty = \nu(z - b) < \Lambda$, which is false.

(3) By part 2, $\nu(b - c_\rho) = \nu(z - c_\rho)$, so $(c_\rho)$ is a pCs with the limit $b$. A limit $c \in h(B)$ would have $\nu(z - c) \ge \Lambda$, so there is none. If $(c_\rho)$ were of transcendental type over $h(B)$, then by Lemma 3.58.4, part 1, $z$ would be of transcendental type over $h(B)$, and Lemma 9.6.1, part 1, would give $\nu(z - a) < \Lambda$ for each $a \in h(B)^{ac} = B^{ac}$. This contradicts part 1. So $(c_\rho)$ is of algebraic type over $h(B)$ and has no limit in $h(B)$. Theorem 3 of [Kap42] gives a proper immediate algebraic extension of $h(B)$.

(4) If $h(B)$ is algebraically maximal, then part 3 excludes regime (A), and Corollary 9.20.18 applies. $\square$

The next proposition is the exact criterion. It is the form in Section D of the referee report on the round 15 research notes. It removes a condition $b \in H$ that the research notes needed.

**Proposition 9.20.24 (the criterion for regime (A)).** Let $k$ be an algebraically closed field of characteristic $2$, for example $k = \overline{\mathbb{F}}_2$ or $k = k_*$. Fix $\vartheta^\circ$ as in Definition 9.20.1, part 1, and put $B = K_0(\vartheta^\circ)$. These statements are equivalent.

1. Regime (A) for this $\vartheta^\circ$ is not empty: some $z \in H$ with $\nu(z) > 0$, transcendental over $B$, is of algebraic type over $B$ and not dense.
2. There is $\beta \in B^{ac}$ such that $\nu(\beta - h(B))$ is bounded above and has no largest element.
3. $h(B)$ has a proper immediate algebraic extension in $\mathbb{M}$ that is not contained in the completion of $h(B)$.

In particular regime (A) is empty if $h(B)$ is algebraically maximal, and it is not empty if $h(B)$ has a proper immediate separable algebraic extension, and also if $h(B)$ has a proper immediate purely inseparable extension not contained in its completion. Proposition 9.33.40 extends the criterion to every base $K_0(\eta)$ and every characteristic.

Status: a result of this project. It comes from the referee report on the round 15 research notes, which states it and proves it for countable $k$. The research notes have the weaker form with $b \in H$. The extension to every algebraically closed $k$ comes from the referee report on the round 16 research notes, and the paragraph after the proof gives it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) implies (2). Take $\beta = b$ of Proposition 9.20.23, parts 1 and 2. The set $\nu(\beta - h(B)) = \nu(z - h(B))$ has no largest element, and it is bounded by $\Lambda < \infty$.

(2) implies (3). Let $\Lambda$ be the supremum of $\nu(\beta - h(B))$. Choose $c_n \in h(B)$ such that the values $\gamma_n = \nu(\beta - c_n)$ increase strictly and tend to $\Lambda$. Then $(c_n)$ is a pCs in $h(B)$ with the limit $\beta$. A limit $c \in h(B)$ of $(c_n)$ would have $\nu(\beta - c) \ge \gamma_n$ for each $n$, so $\nu(\beta - c) \ge \Lambda$, and this would be the largest element. So $(c_n)$ has no limit in $h(B)$. It is of algebraic type over $h(B)$: otherwise Lemma 3.58.3, part 3, would make its limit $\beta$ transcendental over $h(B)$. Theorem 3 of [Kap42] gives an immediate algebraic extension $h(B)(\beta')$, with $\beta'$ a limit of $(c_n)$. Since $h(B)$ is henselian, the valuation of $h(B)$ has a unique extension to $h(B)(\beta')$, so each embedding of $h(B)(\beta')$ into $\mathbb{M}$ over $h(B)$ preserves the valuation. So we may take $\beta' \in \mathbb{M}$. If $\beta'$ were in the completion of $h(B)$, there would be $c \in h(B)$ with $\nu(\beta' - c) > \Lambda$, and $c$ would be a limit of $(c_n)$. So $\beta'$ is not in the completion, and $\beta' \notin h(B)$.

(3) implies (2). Take $\beta$ in the extension and not in the completion of $h(B)$. Then $\beta \notin h(B)$, and $h(B)(\beta)/h(B)$ is immediate, so $\nu(\beta - h(B))$ has no largest element (Lemma 9.2.2, part 1). Since $\beta$ is not in the completion, this set is bounded above.

(2) implies (1). Step 1. Let $(c_n)$ and $\Lambda$ be as in the proof that (2) implies (3). By Lemma 3.57.1, $h(B)$ lies in the closure of $B$. Choose $c'_n \in B$ with $\nu(c_n - c'_n) > \gamma_{n+1}$. Then $\nu(\beta - c'_n) = \gamma_n$, so $(c'_n)$ is a pCs in $B$ with the same values, and an element is a limit of $(c'_n)$ if and only if it is a limit of $(c_n)$. So $(c'_n)$ has no limit in $h(B)$, and in particular none in $B$. By Lemma 3.58.5, part 3, $(c'_n)$ is of algebraic type over $B$, because it is of algebraic type as a pCs in $h(B)$.

Step 2. The element $0 \in B$ is not a limit. So $\nu(c'_n)$ is eventually constant, equal to some $\varepsilon$ with $\varepsilon < \gamma_n$ for large $n$, and each limit has the value $\varepsilon$. Choose a monomial $\mu \in K_0$ with $\nu(\mu) > -\varepsilon$. The pCs $(\mu c'_n)$ in $B$ has the values $\nu(\mu) + \gamma_n$, with the supremum $\Lambda' = \nu(\mu) + \Lambda$. Its limits are the elements $\mu y$ with $y$ a limit of $(c'_n)$, so they have the value $\nu(\mu) + \varepsilon > 0$, and none of them lies in $B$. It is of algebraic type over $B$: for $f \in B[X]$ the polynomial $f(\mu X)$ is in $B[X]$.

Step 3. The field $H$ is maximally complete [Kap42], so $(\mu c'_n)$ has a limit $z' \in H$. The limits in $H$ are the elements of the ball $\{y \in H : \nu(y - z') \ge \Lambda'\}$. Choose an integer $N > \Lambda'$ and an element $x \in u_1^Nk[[u_1]]$ that is transcendental over $B(z')$. Such an $x$ exists by the paragraph after this proof. Put $z = z' + x$. Then $\nu(z - z') \ge N > \Lambda'$, so $z$ is a limit. If $z$ were algebraic over $B$, then $x = z - z'$ would be algebraic over $B(z')$. So $z \notin B^{ac}$. For countable $k$ there is also a shorter way: the ball is uncountable, since one can take $e_1 < e_2 < \cdots$ in $\Gamma_0$ with $e_1 \ge \Lambda'$ and the elements $z' + \sum_n\varepsilon_nu^{e_n}$ with $\varepsilon_n \in \{0, 1\}$, while $B^{ac}$ is countable.

Step 4. Then $z \in H$ is transcendental over $B$, and $\nu(z) = \nu(\mu) + \varepsilon > 0$. The values $\nu(\mu) + \gamma_n$ are cofinal in $\nu(z - B)$: an element $c \in B$ with $\nu(z - c) \ge \Lambda'$ would be a limit in $B$. So $\operatorname{dist}(z, B) = \Lambda' < \infty$, and $z$ is not dense. If the type of $z$ over $B$ were transcendental, Lemma 3.58.4, part 2, would make the cofinal pCs $(\mu c'_n)$ of transcendental type. So the type is not transcendental, and since $B(z) \subseteq H$ is immediate over $B$, it is algebraic. This is regime (A).

For the last sentence: if $h(B)$ is algebraically maximal, it has no proper immediate algebraic extension, so (3) fails. Let $L$ be a proper immediate separable algebraic extension, and let $\beta \in L \setminus h(B)$. A henselian field of rank one is separably closed in its completion [Kuh-book]. So $\beta$ is not in the completion, and (3) holds. $\square$

We show that the element $x$ of Step 3 exists for every algebraically closed field $k$ of characteristic $2$. This argument comes from the referee report on the round 16 research notes. It replaces the countability of $k$, which the round 15 version of Step 3 needed. First, the field $k((t))$ of Laurent series has infinite transcendence degree over $k$. The field $\overline{\mathbb{F}}_2((t))$ is uncountable, and a field of finite transcendence degree over the countable field $\overline{\mathbb{F}}_2$ is countable, so for each $m$ there are $f_1, \ldots, f_m \in \overline{\mathbb{F}}_2((t))$ that are algebraically independent over $\overline{\mathbb{F}}_2 \subseteq k$. They stay independent over $k$. Indeed, let $\sum_\alpha c_\alpha f^\alpha = 0$ with $c_\alpha \in k$, and write $c_\alpha = \sum_\beta a_{\alpha\beta}b_\beta$ with $a_{\alpha\beta} \in \overline{\mathbb{F}}_2$ and elements $b_\beta \in k$ that are linearly independent over $\overline{\mathbb{F}}_2$. The coefficient of $t^n$ in $\sum_\beta b_\beta\sum_\alpha a_{\alpha\beta}f^\alpha$ is $\sum_\beta b_\beta g_{\beta n}$ with $g_{\beta n} \in \overline{\mathbb{F}}_2$, so all $g_{\beta n}$ are $0$. Hence $\sum_\alpha a_{\alpha\beta}f^\alpha = 0$ for each $\beta$, so all $a_{\alpha\beta}$ and all $c_\alpha$ are $0$. Second, $k((u_1)) \subseteq H$ is generated over $k(u_1)$ by $u_1^Nk[[u_1]]$, because each Laurent series is $u_1^{-M}$ times a polynomial plus an element of $u_1^Nk[[u_1]]$. The field $B(z')$ has finite transcendence degree over $k$. If each element of $u_1^Nk[[u_1]]$ were algebraic over $B(z')$, then $k((u_1))$ would be algebraic over $B(z')$, which is false. So some $x \in u_1^Nk[[u_1]]$ is transcendental over $B(z')$.

The next example shows how a natural candidate for (2) fails. It replaces the heuristic computation of the research notes, which named the wrong reason.

**Example 9.20.25 (an Artin-Schreier extension of $h(B)$ that is ramified).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type, and let $\beta \in \mathbb{M}$ be a root of $\varphi(X) = c$ with $c = u_1^2t_1 \in B$.

1. $c - \varphi(u_1\vartheta^\circ) = (u_1 + u_1^2)\vartheta^\circ$, and this element has the value $1 - \sqrt2 \approx -0.4142$.
2. $\max\nu(c - \varphi(h(B))) = 1 - \sqrt2$, and the maximum is attained at $a = u_1\vartheta^\circ$.
3. $\max\nu(\beta - h(B)) = (1 - \sqrt2)/2$. This value is not in $\Gamma_0$.
4. So $h(B)(\beta)/h(B)$ has degree $2$, is ramified, and is not immediate. The element $\beta$ gives no instance of Proposition 9.20.24, part 2.

Status: a result of this project. It comes from the referee report on the round 15 research notes, which corrects the heuristic computation of the research notes. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) In characteristic $2$, $\varphi(u_1\vartheta^\circ) = u_1^2\vartheta^{\circ2} + u_1\vartheta^\circ$ and $c = u_1^2\vartheta^{\circ2} + u_1^2\vartheta^\circ$. So $c - \varphi(u_1\vartheta^\circ) = (u_1^2 + u_1)\vartheta^\circ$. Here $\nu(u_1\vartheta^\circ) = 1 - \sqrt2$ and $\nu(u_1^2\vartheta^\circ) = 2 - \sqrt2$, so the value is $1 - \sqrt2$.

(2) Let $a \in h(B)$ and $b = a - u_1\vartheta^\circ \in h(B)$. Then $c - \varphi(a) = (u_1 + u_1^2)\vartheta^\circ - \varphi(b)$. The value group of $h(B) \subseteq H$ is $\Gamma_0$. If $\nu(b) < 0$, then $\nu(\varphi(b)) = 2\nu(b) \in 2\Gamma_0$. If $\nu(b) \ge 0$, then $\nu(\varphi(b)) \ge 0$. In both cases $\nu(\varphi(b)) \ne 1 - \sqrt2$, because $1 - \sqrt2$ is negative and its coefficients $1$ and $-1$ are odd. So $\nu(c - \varphi(a)) = \min(1 - \sqrt2, \nu(\varphi(b))) \le 1 - \sqrt2$, with equality for $b = 0$.

(3) For $a \in h(B)$, $\varphi(\beta - a) = c - \varphi(a)$ has a negative value by part 2. By Exercise 2, $\nu(\beta - a) = \nu(c - \varphi(a))/2 \le (1 - \sqrt2)/2$, with equality for $a = u_1\vartheta^\circ$.

(4) The value $\nu(\beta - u_1\vartheta^\circ)$ is not in the value group $\Gamma_0$ of $h(B)$. So $\beta \notin h(B)$, the value group grows, and the extension is ramified. Its degree is at most $2$, so it is $2$, and it is not immediate. Since $\nu(\beta - h(B))$ has a largest element, part 2 of Proposition 9.20.24 fails for $\beta$. $\square$

Exercise 6 treats $c = u_2^2t_1$. There the root lies in $h(B)$.

Every explicit $z$ in Sections 9.8, 9.9, 3.58 and 3.59 and in this section is a series whose coefficients at an increasing sequence of exponents are algebraically independent over the coefficients of $\vartheta^\circ$, or is built from such a series by a closed form. Lemma 9.9.1, part 3, then puts $z$ in regime (b0) or (b1), and Corollary 9.20.18 puts $F$ in cell 3. A member of regime (A) must imitate an element of $B^{ac}$ up to its distance from $B$. This is why no member of regime (A) is known.

**Remark 9.20.26 (a heuristic on the outcome in regime (A)).** Let $z$ be in regime (A), let $b \in B^{ac}$ with $\nu(z - b) \ge \Lambda$ (Proposition 9.20.23, part 1), and let $P \in K_0[X, Y]$ with $P(\vartheta^\circ, b) = 0$ and $P(\vartheta^\circ, Y) \ne 0$. Then $Q(Y) = P(t_2 - Y, Y)$ lies in $U[Y]$, and $Q(z) = P(\vartheta^\circ, z)$ is small. The contraction of Lemma 9.20.4 suggests that $Q$ has a root close to $z$. Then $z$, and with it $t_1$, would have algebraic type over $U$. The pair $(t_2, t_1)$ would not be good, and the problem would repeat one level up, as Example 3.59.21, part (c), says.

Status: a heuristic. It is not proved. A proof needs an estimate of Newton polygon or Krasner type for $Q$ at $z$, which uses the separability of $b$ over $B$ and a bound on $\nu(\partial Q/\partial Y(z))$. The research notes label it as a heuristic, and the referee report agrees.

This statement is not in Lean.

A member of regime (A) lies in cell 4 only if two more conditions hold. First, no good pair generates $F$ (Proposition 9.20.6). The pairs $(t_1, t_2)$, $(t_2, t_1)$, $(\zeta, t_2)$ and $(\zeta, t_2^\natural)$ for the presentations of Proposition 9.20.9 are the natural first tests. Second, for each $t'_2$ with $E(t'_2) = F$, the element $\vartheta^\circ$ must be of algebraic type over $K_0(t'_2 - \vartheta^\circ)$, since otherwise Corollary 9.20.18, case (a), applies. Proposition 9.20.9 shows this for the presentations $t_2 + \mu t_1$. It is needed for all presentations, and also for presentations with another $t_1$. Neither condition has been checked for any field, because no member of regime (A) is known.

### Which invariants survive a change of the data

The data are $(x, t_1, t_2)$. The property M($F$), the henselization $F^h$ and the completion of $F$ depend only on $F$. The cells depend on $(x, t_1, t_2)$, and $\tau$ is defined with $K_0 = k(x)$. In this part we write $\tau_x(F)$ and $\operatorname{cl}_x(S)$ to show the dependence on $x$. For a finite set $T \subseteq \mathbb{M}$, $\operatorname{cl}_k(T)$ is the closure of $k(T)^{ac}$ in $\mathbb{M}$. So $\operatorname{cl}_x(S) = \operatorname{cl}_k(x \cup S)$.

Proposition 9.20.6 shows that cell 4 depends only on $(k, x, F)$. The cells 2 and 3 do not.

**Proposition 9.20.27 (the exchange of the two generators).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type in regime (b1), for example $F_*$ or the field of Example 9.20.22. Then $(x, t_2, t_1)$ are data of Target T5 for the same field $F$, with
$$\lambda'_1 = \operatorname{dist}(t_2, K_0) = -1, \qquad \lambda'_2 = \operatorname{dist}(t_1, U) = \Lambda_0 < \infty.$$
So these are data of T5-R. They lie in cell 2, while the data $(x, t_1, t_2)$ lie in cell 3 and not in cell 2.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The referee report asks for the sentence $\lambda'_2 < \infty$. It gives $\lambda'_1 = -\sqrt2$, but $-\sqrt2$ is the value of $t_2$, and the distance is $-1$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Since $\nu(z) > 0 > \gamma_N$, $\nu(t_2 - c'_N) = \gamma_N$ for each $N$. Lemma 9.20.2, part 2, with $\vartheta_1 = t_2$ and $k_+ = k$, gives that $t_2$ is transcendental over $K_0$ with $\operatorname{dist}(t_2, K_0) = -1$. The field $F = U(t_1)$ has transcendence degree $2$ over $K_0$, so $t_1$ is transcendental over $U$, and all fields lie in $H$, so they are immediate over $K_0$ (Lemma 9.20.2, part 4). So $(x, t_2, t_1)$ are data of Target T5. By Theorem 9.20.17, part 2, $\lambda'_2 = \Lambda_0 < \infty$ and the type of $t_1$ over $U$ is transcendental. So $\lambda'_1$ and $\lambda'_2$ are finite, and the data lie in cell 2. For $(x, t_1, t_2)$, Theorem 9.20.17, part 3, gives cell 3, and the type of $t_2$ over $E$ is algebraic (Lemma 9.20.3, part 2), so these data are not in cell 2. $\square$

So the split of a field among the cells 1, 2 and 3 is a property of the ordered data. For $F_*$ the exchange puts the field in cell 2, so Theorem 9.3.3 gives a second route to M($F_*$).

**Proposition 9.20.28 (bounds for $\tau$ by an intrinsic number).** Let $\operatorname{ttd}_k(F)$ be the least size of a finite set $T \subseteq \mathbb{M}$ with $F \subseteq \operatorname{cl}_k(T)$.

1. The number $m$ is the same for all data $(x', t'_1, t'_2)$ of Target T5 for the field $F$: it is the rational rank of $\nu(F^\times)$.
2. Each $T$ of least size with $F \subseteq \operatorname{cl}_k(T)$ is topgebraically independent over $k$: no $t \in T$ lies in $\operatorname{cl}_k(T \setminus \{t\})$. Each topgebraic basis of $\operatorname{cl}_k(F)$ over $k$ has $\operatorname{ttd}_k(F)$ elements.
3. The set $x$ is topgebraically independent over $k$: $x_i \notin \operatorname{cl}_k(x_j : j \ne i)$.
4. $m \le \operatorname{ttd}_k(F) \le m + 2$, and $\operatorname{ttd}_k(F) - m \le \tau_x(F) \le 2$ for each datum. If $\operatorname{ttd}_k(F) = m + 2$, then $\tau_x(F) = 2$ for each choice of $x$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it against [Te]. Part 2 has the bound on the size of a basis written out, as the referee report asks. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Section 3 of [Te] does not assume a nontrivial valuation on the ground field, so it applies over the trivially valued field $k$, as in Theorem 9.8.4. In [Te] a set $T$ generates $L$ topgebraically if $L \subseteq \operatorname{cl}(T)$.

(1) By Lemma 9.1.2, part 2, $\nu(F^\times) = \Gamma$ is free of rank $m$.

(2) Let $T$ have the least size. If some $t \in T$ lies in $\operatorname{cl}_k(T \setminus \{t\})$, then $\operatorname{cl}_k(T) = \operatorname{cl}_k(T \setminus \{t\})$, because the closure of an algebraically closed field is complete and algebraically closed (Lemma 9.8.2, part 1, and its proof by [BGR]). This contradicts the choice of $T$. Now let $S \subseteq \operatorname{cl}_k(F)$ be a topgebraic basis of $\operatorname{cl}_k(F)$ over $k$. The set $T$ need not lie in $\operatorname{cl}_k(F)$, so we work inside $L = \operatorname{cl}_k(T)$. The field $L$ is complete and algebraically closed, and it contains $F$, so it contains $\operatorname{cl}_k(F)$ and $S$. In the extension $L/k$ the set $S$ is topgebraically independent and $T$ generates $L$ topgebraically. Theorem 3.2.1 of [Te] gives $|S| \le |T| = \operatorname{ttd}_k(F)$. Conversely $F \subseteq \operatorname{cl}_k(F) \subseteq \operatorname{cl}_k(S)$, so $|S| \ge \operatorname{ttd}_k(F)$. Bases exist when the degree is finite ([Te], Remark 2.1.10(i) and Theorem 3.2.3).

(3) By Lemma 9.1.2, part 1, the value group of $k(x_j : j \ne i)$ is $\sum_{j \ne i}\mathbb{Z}\nu(x_j)$. The value group of its algebraic closure is the divisible hull of this group, and the closure has the same value group. The value $\nu(x_i)$ is not in it, because the values $\nu(x_j)$ are linearly independent over $\mathbb{Q}$.

(4) Let $|S| = \tau_x(F)$ with $F \subseteq \operatorname{cl}_x(S) = \operatorname{cl}_k(x \cup S)$. Then $\operatorname{ttd}_k(F) \le m + \tau_x(F)$. Since $F \subseteq \operatorname{cl}_x(t_1, t_2)$, $\tau_x(F) \le 2$. Let $T$ have the least size, and put $L = \operatorname{cl}_k(T)$. Then $x \subseteq F \subseteq L$, the set $x$ is topgebraically independent by part 3, and $T$ generates $L$. Theorem 3.2.1 of [Te] gives $m \le |T|$. If $\operatorname{ttd}_k(F) = m + 2$, then $\tau_x(F) \ge 2$, so $\tau_x(F) = 2$. $\square$

**Conjecture 9.20.29 ($\tau$ is the topological transcendence degree minus $m$).** For each datum $(x, t_1, t_2)$ of Target T5, $\tau_x(F) = \operatorname{ttd}_k(F) - m$. In other words: if $F \subseteq \operatorname{cl}_k(T)$ with $|T| = m + 1$, then $F \subseteq \operatorname{cl}_k(x \cup \{u\})$ for some $u \in \mathbb{M}$, and if $F \subseteq \operatorname{cl}_k(T)$ with $|T| = m$, then $F \subseteq \operatorname{cl}_k(x)$.

Status: a conjecture. It comes from the round 15 research notes. It is an exchange statement for the topgebraic closure: replace $m$ elements of $T$ by $x$. The exchange property can fail for the topgebraic closure. [Te], Remark 5.2.6, recalls an example of Matignon and Reversat. That remark rests on Theorems 5.2.2 and 5.2.5 of [Te], which assume a ground field with a nontrivial valuation and positive residue characteristic. So it does not apply over the trivially valued field $k$, but it does apply over $\operatorname{cl}_k(x)$, which is the base over which the conjecture asks for the exchange. The conjecture implies $\operatorname{ttd}_k(F) \ge m + 1$ whenever $\tau_x(F) \ge 1$, for example for the Test 2 family (Proposition 9.20.7). This inequality is itself not proved. If the conjecture holds, then $\tau$ is a property of $F$ alone. Corollary 9.65.4 proves an exchange of this shape for plain closures inside $\hat F$ on the data of T5-R: if $F$ lies in the closure of $k(y, V)$ for coordinates $y$ whose values form a basis of $\Gamma$, then (C) holds for $x$. It says nothing about the algebraic closure or about elements outside $\hat F$, so the conjecture stays open (Remark 9.65.6).

This statement is not in Lean.

**Proposition 9.20.30 (coordinates that are equivalent for the closure).** Let $x' = (x'_1, \dots, x'_m)$ be elements of $\mathbb{M}$ such that each $x'_i$ lies in the closure of the field $k(x)$, and each $x_i$ lies in the closure of the field $k(x')$.

1. For each finite $S \subseteq \mathbb{M}$, the closures of $k(x, S)$ and of $k(x', S)$ are the same, and $\operatorname{cl}_x(S) = \operatorname{cl}_{x'}(S)$.
2. Let $u, v \in \mathbb{M}$. Then $\operatorname{dist}(v, k(x, u)) = \operatorname{dist}(v, k(x', u))$. If this distance is finite, then $v$ is of transcendental type over $k(x, u)$ if and only if $v$ is of transcendental type over $k(x', u)$.
3. For each field $F$ as in Target T5, $\tau_x(F) = \tau_{x'}(F)$, where $\tau_{x'}$ is defined by Definition 9.8.1 with $k(x')$ in place of $K_0$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The referee report corrects the citation: the closure of an algebraically closed field is complete and algebraically closed by Lemma 9.8.2, part 1, via [BGR]. Part 2 is stated here with a finite distance. For the dense case only the equality of the distances is claimed, because an element $v$ can be transcendental over $k(x, u)$ and algebraic over $k(x', u)$ (take $v = x'_1$). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The closure of $k(x, S)$ is a field (Lemma 3.57.1, part 1). It contains $x'$ and $S$, so it contains $k(x', S)$ and its closure. By symmetry the two closures are the same. The field $\operatorname{cl}_x(S)$ is complete and algebraically closed (Lemma 9.8.2, part 1), it contains $k(x', S)$, so it contains $k(x', S)^{ac}$ and its closure $\operatorname{cl}_{x'}(S)$. By symmetry the two are equal.

(2) Put $L = k(x, u)$ and $L' = k(x', u)$. By part 1 with $S = \{u\}$, $L$ and $L'$ have the same closure, and so do $L^{ac}$ and $L'^{ac}$. So $\operatorname{dist}(v, L) = \operatorname{dist}(v, L')$ and $\operatorname{dist}(v, L^{ac}) = \operatorname{dist}(v, L'^{ac})$. Let $\Lambda = \operatorname{dist}(v, L) < \infty$, and let the type of $v$ over $L$ be transcendental. By Lemma 9.6.1, part 1, $\nu(v - a) < \Lambda$ for each $a \in L^{ac}$. Let $a' \in L'^{ac}$ with $\nu(v - a') \ge \Lambda$. Choose $a \in L^{ac}$ with $\nu(a - a') \ge \Lambda$. Then $\nu(v - a) \ge \Lambda$, which is false. So $\nu(v - a') < \Lambda = \operatorname{dist}(v, L')$ for each $a' \in L'^{ac}$, and Lemma 9.6.1, part 2, gives the transcendental type over $L'$. By symmetry the converse holds.

(3) By Definition 9.8.1, $\tau_x(F)$ is defined by the conditions $F \subseteq \operatorname{cl}_x(S)$ with $|S| \le 2$. By part 1 these are the same conditions for $x'$. $\square$

**Lemma 9.20.31 (a change of the first coordinate that keeps the closures).** Let $g \in \mathbb{M}$ lie in the closure of $K_0$, with $\nu(g) > 0$. Put $x'_1 = u_1(1 + g)$ and $x'_2 = u_2$. Then $u_1$ lies in the closure of $k(x')$. So Proposition 9.20.30 applies to $x$ and $x'$.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The estimate below uses "$\ge$", as the referee report asks. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $D = \nu(g)$. Write $g = \lim_ng_n$ with $g_n = G_n(u_1) \in K_0$ and $G_n \in k(u_2)(X)$, and take $n$ so large that $\nu(g - g_n) > D$, so $\nu(g_n) = D$. The zeros and poles $a$ of $G_n$ lie in $k(u_2)^{ac}$, whose value group is $\mathbb{Q}\sqrt2$. Since $1 \notin \mathbb{Q}\sqrt2$, $\nu(u_1 - a) = \min(1, \nu(a)) \le 1$. As in the proof of Lemma 9.20.4, for $\nu(\delta) > 1$ each factor $(1 + \delta/(u_1 - a))$ is $1$ plus an element of value at least $\nu(\delta) - 1 > 0$, so
$$\nu(G_n(u_1 + \delta) - G_n(u_1)) \ge D + \nu(\delta) - 1.$$
Put $Y_0 = x'_1$, $Y_{j+1} = x'_1/(1 + G_n(Y_j)) \in k(x')$, and $\delta_j = Y_j - u_1$. Then $\delta_0 = u_1g$ has the value $1 + D$. Since $u_1 = x'_1/(1 + g)$,
$$Y_{j+1} - u_1 = \frac{x'_1\big(g - G_n(Y_j)\big)}{(1 + G_n(Y_j))(1 + g)}, \qquad g - G_n(Y_j) = (g - g_n) + \big(G_n(u_1) - G_n(u_1 + \delta_j)\big).$$
By induction $\nu(\delta_j) \ge \min(1 + \nu(g - g_n), 1 + (j + 1)D) > 1$, so $G_n(Y_j)$ has the value $D > 0$ and $Y_{j+1}$ is defined, and
$$\nu(\delta_{j+1}) \ge \min\big(1 + \nu(g - g_n), D + \nu(\delta_j)\big) \ge \min\big(1 + \nu(g - g_n), 1 + (j + 2)D\big).$$
So $\operatorname{dist}(u_1, k(x')) \ge 1 + \nu(g - g_n)$ for each large $n$, and this tends to $\infty$. Finally $x'_1$ lies in the closure of $K_0$, because $g$ does. $\square$

For an example take the field of Example 9.9.7. There $\zeta = \varphi(z_0)$ lies in the closure of $K_0$, and $\nu(\zeta) = 1$. Put $x'_1 = u_1(1 + \zeta)$ and $x'_2 = u_2$. Since $\zeta = \varphi(t_2) + t_1 \in F$ and $u_1 = x'_1/(1 + \zeta)$, we have $F = k(x', t_1, t_2)$, and $(x', t_1, t_2)$ are data of Target T5 for the same field $F$. By Proposition 9.20.30 and Lemma 9.20.31, $\tau$ and all conditions on closures and on types are the same for $x$ and $x'$. The field $E' = k(x', t_1)$ is not $E$: if $x'_1 \in E$, then $\zeta \in E$ and $\varphi(t_2) = \zeta + t_1 \in E$, so $t_2$ would be algebraic over $E$.

**Proposition 9.20.32 (a change that keeps $E$ and $F$ but not the closures).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type. Put $h = u_2^3t_1$, $x'_1 = u_1(1 + h)$, $x'_2 = u_2$ and $K'_0 = k(x')$.

1. $\nu(h) = 3\sqrt2 - 2\sqrt2 = \sqrt2 > 0$. We have $k(x', t_1) = E$ and $k(x', t_1, t_2) = F$, so $(x', t_1, t_2)$ are data of Target T5 with the same $E$ and $F$. The values of $x'$ generate $\Gamma_0$, and $K'_0 \ne K_0$.
2. $\lambda'_1 = \operatorname{dist}(t_1, K'_0) = -2 = \lambda_1$.
3. The type of $t_2$ over $E$, and so the question of cell 2, the pair $(t_1, t_2)$, and the condition $t_2 \in \operatorname{cl}(t_1)$ are the same for $x$ and $x'$.
4. $x'$ is not equivalent to $x$ in the sense of Proposition 9.20.30: $x'_1$ is not in the closure of $K_0$.

Whether $\tau_{x'}(F) = \tau_x(F)$ is open.

Status: a result of this project. It comes from the round 15 research notes, and the referee report on them checked it. The question whether $t_1 \in \operatorname{cl}_{x'}(t_2)$ is equivalent to $t_1 \in \operatorname{cl}_x(t_2)$ is open. For data of T5-R with (C), condition (C) and the value $\tau = 1$ do not depend on the coordinates (Remark 9.65.5, relative to Theorem 4.1.2 and Section 9.10). When (C) fails, the question stays open. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\nu(u_2^3) = 3\sqrt2$ and $\nu(t_1) = -2\sqrt2$. We have $x'_1 \in E$ and $u_1 = x'_1/(1 + h) \in k(x', t_1)$, so $k(x', t_1) = E$, and then $k(x', t_1, t_2) = F$. The value of $x'_1$ is $1$. If $K'_0 = K_0$, then $h = x'_1/u_1 - 1 \in K_0$ and $t_1 \in K_0$, which is false. The other conditions of Definition 9.1.1 hold as for $x$, because $E$ and $F$ are the same and all fields lie in $H$.

(2) Let $c \in K'_0$ be nonzero, write $c = C(x'_1)$ with $C \in k(u_2)(X)$, and put $c' = C(u_1) \in K_0$. The zeros and poles $a$ of $C$ lie in $k(u_2)^{ac}$, so $\nu(u_1 - a) \le 1$, as in the proof of Lemma 9.20.31. Since $\nu(x'_1 - u_1) = \nu(u_1h) = 1 + \sqrt2$, each quotient $(x'_1 - u_1)/(u_1 - a)$ has a value at least $\sqrt2$, and $\nu(c - c') \ge \nu(c') + \sqrt2$. If $\nu(c) \ne \nu(t_1)$, then $\nu(t_1 - c) \le \nu(t_1) = -2\sqrt2 < -2$. If $\nu(c) = \nu(t_1)$, then $\nu(c') = -2\sqrt2$ and $\nu(c - c') \ge -\sqrt2 > -2$. By Lemma 9.20.2, parts 3 and 6, $\nu(t_1 - c') < -2$, so $\nu(t_1 - c) = \nu(t_1 - c') < -2$. So $\operatorname{dist}(t_1, K'_0) \le -2$. Conversely write $d_N = C_N(u_1)$ with $C_N \in k(u_2)(X)$, and put $c_N = C_N(x'_1) \in K'_0$. Since $\nu(d_N) = -2\sqrt2$, $\nu(c_N - d_N) \ge -\sqrt2$, and $\nu(t_1 - c_N) \ge \min(2\gamma_N, -\sqrt2) = 2\gamma_N$, which tends to $-2$.

(3) These notions involve only $E = k(x', t_1)$, and $\operatorname{cl}_{x'}(t_1)$ is the closure of $E^{ac}$, which is $\operatorname{cl}_x(t_1)$.

(4) If $x'_1$ were in the closure of $K_0$, then so would be $h = x'_1/u_1 - 1$ and $t_1 = u_2^{-3}h$. This contradicts $\lambda_1 = -2 < \infty$. $\square$

The literal change $x'_1 = u_1(1 + t_1)$ also gives data with the same $E$ and $F$. Here $\nu(x'_1) = 1 - 2\sqrt2$, and the values $1 - 2\sqrt2$ and $\sqrt2$ still generate $\Gamma_0$. The proof of part 2 does not apply, because it needs $\nu(h) > 2\sqrt2 - 2$, and we did not compute $\lambda'_1$ for this change. Whether cell 4 is invariant under changes of $x$ is open, even for the changes of Proposition 9.20.30, because the condition $F = k(x, u, v)$ for a generating good pair is not a condition on closures.

### The open question

By Corollary 9.20.18 and Proposition 9.20.24, the Test 2 family with $\vartheta^\circ = \vartheta$ reduces to one question about a henselian field of transcendence degree $3$ over $k$.

**Question 9.20.33 (a defect of $h(k(u_1, u_2, w))$).** Let $k = \overline{\mathbb{F}}_2$ and $B = K_0(\vartheta) = k(u_1, u_2, w)$. Does $h(B)$ have an immediate algebraic extension in $\mathbb{M}$ that is not contained in the completion of $h(B)$? Equivalently: is there $\beta \in B^{ac}$ such that $\nu(\beta - h(B))$ is bounded above and has no largest element?

Status: answered. Corollary 9.31.7 answers this question: the answer is no, since $h(B)$ is algebraically maximal. It is the round 16 target of the referee report on the round 15 research notes. Section 9.21 reduces it to Question 9.21.28: by Theorem 9.21.16, a "no" to Question 9.20.33 is the same as a "yes" to Question 9.21.28, which asks whether $h(B)$ is relatively algebraically closed in $H$. Section 9.31 answers both questions. A "no" means that regime (A) is empty for $\vartheta^\circ = \vartheta$ (Proposition 9.20.24), so every field of Question 3.59.23 lies in cell 3 and has M (Corollary 9.20.18). That answers Question 3.59.23 positively. A "yes" gives, by the proof of Proposition 9.20.24, explicit members $z \in H$ of regime (A). These are the first members of regime (A), and they are candidates for cell 4 with $\tau = 2$.

This statement is not in Lean.

The following plan comes from Section H of the referee report. It is a plan, not a result. First, for $c \in h(B)$ the extension by a root of $\varphi(X) = c$ is immediate if and only if $\nu(c - \varphi(h(B)))$ has no largest element and its supremum is at most $0$. This set depends only on $c$ modulo $\varphi(h(B))$ and modulo elements of positive value, and $B$ is dense in $h(B)$, so it suffices to test $c \in B$. If some $c - \varphi(a)$ has a negative value outside $2\Gamma_0$, the maximum is attained and the extension is ramified, as in Example 9.20.25. Natural classes to test are $c = \mu\vartheta^j$, $c = \mu t_1^j$, and elements built from the odd and even parts of $w$ (Example 3.59.19). Second, a purely inseparable test: decide whether $\sqrt{c}$ for some $c \in B$ is immediate over $h(B)$ and outside its completion. Third, an immediate algebraic extension has degree a power of $2$, and its separable part reduces to Artin-Schreier steps only after a passage to the ramification field, where immediacy must be checked again. A negative answer needs a precise form of this reduction. Fourth, the field $E = K_0(t_1)$ has an Artin-Schreier defect with the root $\vartheta$ and $\operatorname{dist}(\vartheta, E) = -1 < 0$, and $B = E(\vartheta)$ removes it. The question is whether a second, independent defect survives in $h(B)$.

### Exercises

1. Show that $\lambda^6 = 99 - 70\sqrt2$, and that the value $\nu(t_1 - b_5)$ in Example 9.20.21 is $70\sqrt2 - 97 \approx 1.9950$. *Hint:* $\lambda^6 = (\lambda^3)^2 = (5\sqrt2 - 7)^2$.
2. Let $c \in \mathbb{M}$, and let $e$ be a root of $\varphi(X) = c$. Show that $\nu(e) = \nu(c)/2$ if $\nu(c) < 0$, that $\nu(e) \ge 0$ if $\nu(c) \ge 0$, and that the two roots have the values $\nu(c)$ and $0$ if $\nu(c) > 0$. *Hint:* the roots are $e$ and $e + 1$, and $e(e + 1) = c$.
3. Show that $\vartheta^\circ \in E^{ac}$, and that the rational function $R = X^2 + X + t_1 \in E(X)$ violates the conclusion of Lemma 9.20.4 over $K = E$. *Hint:* $R(\vartheta^\circ) = 0$.
4. In Example 9.20.22, compute $\nu(t_1 - b_5)$. *Hint:* the value is $5 - \sqrt2 - \lambda^6 = 69\sqrt2 - 94 \approx 3.5807$.
5. In Proposition 9.20.32, check that $\nu(x'_1 - u_1) = 1 + \sqrt2$, that $\nu(d_N) = -2\sqrt2$, and that $\min(2\gamma_N, -\sqrt2) = 2\gamma_N$ for each $N$. *Hint:* $2\gamma_N < -2 < -\sqrt2$, and $2\gamma_1 = 4\sqrt2 - 8 \approx -2.3431 > -2\sqrt2$.
6. Let $c = u_2^2t_1$. Show that $c - \varphi(u_2\vartheta^\circ) = (u_2 + u_2^2)\vartheta^\circ$ is $1$ plus an element of value $3\sqrt2 - 4 > 0$, and deduce that $\varphi(X) = c$ has a root in $h(B)$. *Hint:* $\nu(\vartheta^\circ - u_2^{-1}) = \gamma_1 = 2\sqrt2 - 4$. The residue polynomial $X^2 + X + 1$ has two simple roots in $\mathbb{F}_4 \subseteq k$, and Hensel's lemma applies in $h(B)$.
7. Show that $u_1 \notin \operatorname{cl}_k(u_2)$. *Hint:* the value group of $\operatorname{cl}_k(u_2)$ is $\mathbb{Q}\sqrt2$.
8. Show that for every $\Lambda \in \mathbb{R}$ and $z' \in H$ the ball $\{y \in H : \nu(y - z') \ge \Lambda\}$ has the cardinality of the continuum or more, and that $B^{ac}$ is countable if $k$ is countable. *Hint:* use sums $z' + \sum_n\varepsilon_nu^{e_n}$ with $\varepsilon_n \in \{0, 1\}$, as in Step 3 of the proof of Proposition 9.20.24.
9. Complete the proof of Lemma 9.20.4 for negative exponents: show that $(1 + \varepsilon)^{-1} = 1 + \varepsilon'$ with $\nu(\varepsilon') = \nu(\varepsilon)$ when $\nu(\varepsilon) > 0$. *Hint:* the series $\sum_{i \ge 1}(-\varepsilon)^i$ converges in $\mathbb{M}$.

### What this section does not prove

- It gives no member of regime (A), and so no field of the family outside cell 3. Section 9.21 reduces Question 9.20.33 to Question 9.21.28, and Corollary 9.31.7 answers it with no. By Corollary 9.31.8, regime (A) is empty.
- It gives no field in cell 4. The heuristic of Remark 9.20.26 suggests that a member of regime (A) repeats the problem one level up, but this is not proved.
- It does not decide $\tau$ for the field of Example 9.20.22, and it does not decide whether $\vartheta^\circ \in \operatorname{cl}(z)$ in regime (b1) in general.
- It does not prove Remark 9.20.16, the extension of Theorem 9.20.15 to other characteristics and other elements $\eta$. Section 9.33, Part G, proves it for $p = 2$ and $\eta$ of Hahn type. It stays open for a general $\eta$ and for $p \ge 3$.
- It does not prove Conjecture 9.20.29, and it does not decide whether $\tau$ or cell 4 is invariant under changes of $x$ (Proposition 9.20.32).
- For $F_*$ it does not give a second proof of the claims of Theorem 9.18.1 on $\delta^*$ and on $A(U) = N(U)$.

### Status

- Definition 9.20.1 is a definition of this project.
- Lemmas 9.20.2, 9.20.3, 9.20.4, 9.20.14 and 9.20.31, Propositions 9.20.5 to 9.20.9, 9.20.12, 9.20.23, 9.20.27, 9.20.28, 9.20.30 and 9.20.32, Theorems 9.20.15 and 9.20.17, Corollaries 9.20.13 and 9.20.18 to 9.20.20, and Examples 9.20.10, 9.20.11, 9.20.21 and 9.20.22 are results of this project from the round 15 research notes. The referee report on them checked each of them, and this section applies all the repairs that it asks for.
- Proposition 9.20.24 and Example 9.20.25 come from the referee report on the round 15 research notes. The proof of Proposition 9.20.24 for every algebraically closed $k$, in place of countable $k$, comes from the referee report on the round 16 research notes.
- Remark 9.20.16 is a heuristic for a general $\eta$ and for $p \ge 3$; Section 9.33, Part G, proves it for $p = 2$ and $\eta$ of Hahn type. Remark 9.20.26 is a heuristic. Conjecture 9.20.29 is a conjecture. Section 9.21 reduces Question 9.20.33 to Question 9.21.28, and Corollary 9.31.7 answers it with no.
- Compared with the research notes, this section is weaker in these points. Remark 9.20.16 is only a heuristic. The heuristic computations of the research notes on Artin-Schreier roots in $H$ are replaced by Example 9.20.25. Proposition 9.20.30, part 2, makes no claim on transcendence in the dense case. The remark of the referee report that purely inseparable immediate extensions inside the completion give only dense $z$ is not included.
- The referee report gives $\lambda'_1 = -\sqrt2$ in Proposition 9.20.27. The correct value is $-1$, by Lemma 9.20.2, part 2. The value $-\sqrt2$ is $\nu(t_2)$.
- Theorem 9.20.17 holds for every algebraically closed field $k$ of characteristic $2$, in particular for $k = \overline{\mathbb{F}}_2$. So, for the Test 2 family, the limitation of Theorem 9.18.1 to fields $k$ with many algebraically independent elements does not hold.
- No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The material comes from the round 15 research notes on Target T5 and from the referee report on them. The research notes reduce the Test 2 family to the type of $z$ over $K_0(\vartheta^\circ)$. The referee report adds the criterion of Proposition 9.20.24, the ramified example of Example 9.20.25, and the plan after Question 9.20.33. It also asks that the condition "$\vartheta$ of algebraic type over $K_0(z)$" of earlier rounds be replaced by "$z$ of algebraic type over $K_0(\vartheta^\circ)$", by Propositions 9.20.8 and 9.20.9.

The two main ideas are short. The first is the contraction property $\nu(\vartheta^\circ - a) < -1$ for all $a \in K_0^{ac}$. It makes every rational function over $K_0$ contract at $\vartheta^\circ$ (Lemma 9.20.4), so approximations of $z$ over $K_0(\vartheta^\circ)$ give approximations over $K_0(t_2)$ (Proposition 9.20.12). The second is the identity $(\vartheta^\circ + \Delta) + (z + \Delta) = t_2$ in characteristic $2$. It lets one perturbation fix $U$ pointwise (Theorem 9.20.15). The idea of a perturbation is the idea of Temkin [Te] behind Theorem 9.8.4, and the coefficient lemma (Lemma 9.9.1) gives the bound for the perturbed element.

The Artin-Schreier map and the theory of defect extensions in characteristic $p$ are treated in [Kuh-book]. Kaplansky's theorems on pseudo Cauchy sequences and maximal fields are in [Kap42].

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: the closure of an algebraically closed field in a complete algebraically closed field is algebraically closed, through Lemma 9.8.2, part 1, in Propositions 9.20.28 and 9.20.30.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15, the conjugacy of the extensions of a valuation to a normal extension, in Lemma 9.20.3 and Theorem 9.20.15.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3 (a pCs of algebraic type without a limit gives a proper immediate algebraic extension) in Propositions 9.20.23 and 9.20.24, and the maximal completeness of $H$ in Proposition 9.20.24.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a henselian field of rank one is separably closed in its completion, in Proposition 9.20.24; the background on Artin-Schreier defect extensions.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: Theorems 3.2.1 and 3.2.3 and Remark 2.1.10(i) in Proposition 9.20.28; Remark 5.2.6, with Theorems 5.2.2 and 5.2.5, in Conjecture 9.20.29.
