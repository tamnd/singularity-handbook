---
title: "The generic removal lemma and algebraic maximality"
nodes: []
sources: [Kap42, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The generic removal lemma and algebraic maximality

Section 9.33 proves the Artin-Schreier half of algebraic maximality, the removal lemma, under three hypotheses on the exponents of the base: (H1'), (H2) and (SEP) (Theorem 9.33.18). Section 9.41 proves the inseparable half under (H0) and (H2), and for some bases with $0 \in R$ (Corollary 9.41.5 and Theorem 9.41.13). Section 9.44 proves the removal lemma for the examples E4, E6 and E7 in $Y$-degree at most $4$, and it shows that the weight inequality behind Lemma 9.33.12 fails for them in higher weights (Theorem 9.44.16 and Proposition 9.44.18). Four cases stay open after these sections. The first is the Artin-Schreier half when $0 \in R$. The second is the Artin-Schreier half for E4, E6 and E7 in high degree. The third is case (b) of Theorem 9.41.13 with $D(W_0) > 0$. The fourth is a base of irrational breadth with several recurring classes.

This section treats all four. The main tool is a hypothesis on the coefficients, not on the exponents. If the coefficients $c_n$ are algebraically independent over $\mathbb{F}_p$, then the removal lemma holds under (H2) alone, at every admissible $\Delta$ (Theorem 9.57.2). The proof is the proof of Section 9.33 with one change. A cancellation at the generic point of Lemma 9.33.12 would need an identity between distinct monomials in the variables $c_n$, and such an identity cannot hold. So the weight inequality, (SEP) and (H0) are not needed. With the inseparable half, this decides algebraic maximality for generic coefficients: $L$ is algebraically maximal if and only if $|R| \ge 2$ (Corollary 9.57.5).

For special coefficients the answer changes. The series $Y = \varphi(A)$ with $A = \sum_ku^{-e_k}$ and $e_k > pe_{k+1}$ is a base of Section 9.33 with $0 \in R$, and $L_\Delta(A)/L_\Delta$ is an immediate Artin-Schreier extension at every $\Delta$ (Theorem 9.57.7). So the Artin-Schreier half fails in general when $0 \in R$. When $R = \{0, \rho_1\}$, the inseparable half holds if and only if $D(W_0) = 0$ (Proposition 9.57.3), and $D(W_0) = 0$ holds for generic coefficients (Proposition 9.57.4).

The section has five parts. Part A proves the generic removal lemma. Part B treats the class $0$ and draws the consequences for algebraic maximality. Part C constructs the bases with an Artin-Schreier defect. Part D refines the block count of Lemma 9.33.12 without (H1') and applies it to E4, E6 and E7 with any coefficients. Part E treats bases of irrational breadth with several recurring classes. The section refers to earlier sections only by number.

### Setting

We use the Setting of Section 9.33. The field $k$ is algebraically closed of characteristic $p$. The group $\Gamma_0 \subseteq \mathbb{R}$ is free of rank $r \ge 2$, with a basis $g_1, \dots, g_r$ of positive elements. We put $K_0 = k(u^{g_1}, \dots, u^{g_r})$, $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^{\mathbb{Q}\Gamma_0}))$, with the valuation $\nu$ given by the least exponent. The field $\mathbb{M}$ is algebraically closed [Kap42]. We write $\varphi(X) = X^p - X$.

The base is
$$Y = \sum_{n \ge 1}c_nu^{-\delta_n}, \qquad Y_{\le M} = \sum_{n \le M}c_nu^{-\delta_n}, \qquad \Psi_M = Y - Y_{\le M},$$
with $c_n \in k^\times$ and $\delta_n \in \Gamma_0$ positive and decreasing strictly to $0$. We put $B = K_0(Y)$ and $L = h(B) \subseteq H$. For an admissible group $\Delta$ we use $H_\Delta$, $K_\Delta$, $B_\Delta$ and $L_\Delta = h(B_\Delta)$ as in Section 9.33. Every field between $K_\Delta$ and $H_\Delta$ has the value group $\Delta$ and the residue field $k$, so it is immediate over $K_\Delta$.

Classes. The classes are the elements of $\Gamma_0/p\Gamma_0$, with the box representatives $g_\rho$ of Section 9.33, and $g_0 = 0$. The set $R$ is the set of recurring classes. We use the normalization of Section 9.33, so every $\delta_n$ lies in a class of $R$. For $\rho \in R$ we use $Y_\rho$ and $W_\rho = \sum_{[\delta_n] = \rho}c_n^{1/p}u^{(g_\rho - \delta_n)/p} \in H$, so that $Y = \sum_\rho Y_\rho$ and $Y_\rho = u^{-g_\rho}W_\rho^p$, as in (33.1). If $0 \in R$, then $W_0 = \sum_{[\delta_n] = 0}c_n^{1/p}u^{-\delta_n/p}$ and $Y_0 = W_0^p$. The hypotheses (H0), (H1'), (H2) and (SEP) are those of Section 9.33.

Distances. For $y \in \mathbb{M}$ and a subfield $F$, $\operatorname{dist}(y, F)$ is the supremum of $\nu(y - F)$. It is *attained* if $\nu(y - F)$ has a largest element. As in Section 9.41 we write $D(f) = \operatorname{dist}(f, L_\Delta)$, and $D_\Delta(f)$ when the group matters. For $c \in H_\Delta$, $c_-$ is the sum of the terms of $c$ with negative exponents, and $\mathcal F_\Delta$ is the set of finite sums of terms $au^g$ with $a \in k$, $g \in \Delta$ and $g < 0$.

The method. We use the test $S_g$ of Lemma 9.33.8, the expansions, pairs, the function $\Phi(k, h) = h - \mu k$, its minimum $\Phi_{\min}$, the minimizers, the even and odd type, the first expansion $c_k = c^{[k]}(Y_{\le M})$, the loop of Proposition 9.33.11 and its properties (L1) and (L2), all as in Part B of Section 9.33. A pair is a $(k, h)$ with $k \ge 1$ and $h$ in the support of $c_k$. A push at a minimizer $(k, h_0)$ of even type with the coefficient $a$ subtracts $\varphi(q\Psi_M^{k/p})$ with $q = a^{1/p}u^{h_0/p}$. The power $\Psi_M^k$ is the sum of the terms $\prod_{(b,t)}c_{m_{b,t}}^{p^b}u^{-s}$ over the *tuples* $(m_{b,t})$ of Lemma 9.33.9: the coordinate $(b, t)$ has the level $b$ and the weight $p^b$, each level carries at most $p - 1$ coordinates, the indices are larger than $M$, and $s = \sum_{(b,t)}p^b\delta_{m_{b,t}}$.

The examples. E4, E6 and E7 are the examples of Example 9.33.38, with $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt d$ and $\delta_n = \beta^n$. For E4, $\beta = 2 - \sqrt3$. For E6, $\beta = \sqrt2 - 1$. For E7, $\beta = 3 - 2\sqrt2$. All three satisfy (H0), (H2) and (SEP), and they fail (H1'). We write $(a, b)$ for the class of $a + b\sqrt d$ modulo $3\Gamma_0$.

Two counts. For an integer $i \ge 1$, let $N(i)$ be the sum of the base-$p$ digits of $i$. Let $s_R$ be the least $N \ge 1$ such that some sum of $N$ elements of $R$, with repetitions allowed, is $0$ in $\Gamma_0/p\Gamma_0$. Since $p\rho = 0$ for every class, $s_R \le p$. The condition (H0) says $s_R \ge 2$, and (H1') says $s_R = p$. For E4, E6 and E7 we have $s_R = 2$.

Relations. We use the relations of Definition 9.44.14. A *relation at the level $a$* is an identity $p^a\delta_n = \sum_tp^{b_t}\delta_{m_t}$ with at most $p - 1$ indices $t$ on each level $b$. Its *weight* is $\sum_tp^{b_t}$, and it is *trivial* if it is the single term $p^a\delta_n$.

### Part A. The generic removal lemma

In Lemma 9.33.12 the main term at the generic point $g'$ is a monomial in the coefficients $c_n$. The other candidates are products of other coefficients, and the weight inequality of Lemma 9.33.3 shows that they do not reach the point $g'$. Without (H1') some candidates do reach $g'$ (Remark 9.57.13). If the $c_n$ are independent variables, the main term is still a monomial that no other candidate produces. So it cannot cancel. This part makes the argument precise.

**Definition 9.57.1 (generic coefficients).** The coefficients of $Y$ satisfy *(GEN)* if the family $(c_n)_{n \ge 1}$ is algebraically independent over $\mathbb{F}_p$.

Status: a definition of this project from the algmax research notes, checked by the referee report on them. Not in Lean.

The condition needs $\operatorname{trdeg}(k/\mathbb{F}_p) = \infty$. Over $k = \overline{\mathbb{F}}_p$ no family satisfies it, and the results of this section that assume (GEN) say nothing there. An example: let $k$ be the algebraic closure of $\mathbb{F}_p(t_1, t_2, \dots)$ with independent variables $t_n$, and put $c_n = t_n$. The condition survives the normalization of Section 9.33, which removes finitely many terms, because a subfamily of an algebraically independent family is algebraically independent. The hypothesis (Gen) of Definition 9.53.16 asks for more: it adds a second family $(\alpha_n)$ to the $c_n$.

**Theorem 9.57.2 (the generic removal lemma).** Assume (H2) and (GEN); in particular $\operatorname{trdeg}(k/\mathbb{F}_p) = \infty$. Then for every admissible $\Delta$
$$\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta} \subseteq \varphi(L_\Delta). \tag{57.1}$$
The theorem assumes none of (H0), (H1') and (SEP). In particular $0 \in R$ is allowed.

Status: a result of this project from the algmax research notes, checked by the referee report on them, after two repairs, which we apply: the statement says that (GEN) needs $\operatorname{trdeg}(k/\mathbb{F}_p) = \infty$, and the proof cites Lemma 9.44.15 for the place where (H1') enters Section 9.33. Not in Lean.

*Proof.* The inclusion $\supseteq$ and the last inclusion follow from Lemma 9.33.8, parts 2 and 3. We prove $\subseteq$ in six steps. Steps 0 to 5 treat $c \in K_\Delta[Y]$ with $c \in \varphi(H_\Delta)$, and Step 6 treats the general case.

Step 0: the coefficient fields. Fix a basis $\gamma_1, \dots, \gamma_r$ of $\Delta$. The coefficients of $c$ as a polynomial in $Y$ are quotients of polynomials in $u^{\pm\gamma_1}, \dots, u^{\pm\gamma_r}$ over $k$. Let $C_0 \subseteq k$ be the finite set of the coefficients of these polynomials. Every element of $K_\Delta$ of this form has all its Hahn coefficients in $\mathbb{F}_p(C_0)$. Indeed, distinct monomials in the $u^{\gamma_j}$ have distinct exponents, so a denominator $Q$ has the form $au^\gamma(1 - \varepsilon)$ with $a \in C_0$, $\nu(\varepsilon) > 0$ and the coefficients of $\varepsilon$ in $\mathbb{F}_p(C_0)$. Then $1/(1 - \varepsilon) = \sum_n\varepsilon^n$, and each coefficient of this sum is a finite sum of products of coefficients of $\varepsilon$. By (GEN), extend $\{c_n\}$ to a transcendence basis $T \sqcup \{c_n\}$ of $k$ over $\mathbb{F}_p$. Each element of $C_0$ is algebraic over $\mathbb{F}_p(S, c_1, \dots, c_{N_0})$ for a finite set $S \subseteq T$ and some $N_0$. For $M \ge N_0$ let $E_M$ be the algebraic closure of $\mathbb{F}_p(S, c_1, \dots, c_M)$ in $k$. It is algebraically closed, so it is perfect. The $c_m$ with $m > M$ are algebraically independent over $E_M$. So $E_M[c_m : m > M]$ is a polynomial ring, and distinct monomials in the $c_m$ with $m > M$ are linearly independent over $E_M$.

Step 1: the loop without (H0). Let $d \ge 1$ be the $Y$-degree of $c$; Step 6 treats $d = 0$. Take $M \ge N_0$ large for $c$ in the sense of Lemma 9.33.14, part 3, and take $\mu \in (\delta_{M+1}, 2\delta_{M+1})$. Run the loop of Proposition 9.33.11 from the first expansion. The proof that the loop stops, and its split into the cases (a), (b) and (c), use no hypothesis on the classes. The hypothesis (H0) enters Proposition 9.33.11 only through Lemma 9.33.10, in the claim of case (a) that $\alpha \ne 0$ gives $c \notin \varphi(H_\Delta)$. Step 4 replaces this claim. Lemma 9.33.14, part 3, uses (H0) only through Proposition 9.33.11. So in case (c) every minimizer is a pair $(i, 0)$ with $p \nmid i$ and $2 \le i \le d$. Let $c' = \sum_kc'_k\Psi_M^k$ be the final expansion. By (L1), $c - c' \in \varphi(B_\Delta)$, so $c' \in \varphi(H_\Delta)$ and $S_g(c) = S_g(c')$ for every $g$ (Lemma 9.33.8, part 2). The first expansion has its Hahn coefficients in $E_M$, since $Y_{\le M}$ involves only $c_1, \dots, c_M$. A push subtracts $\varphi(q\Psi_M^{k/p})$ with $q = a^{1/p}u^{h_0/p}$, and $a^{1/p} \in E_M$ because $E_M$ is perfect. So every Hahn coefficient of every $c'_k$ lies in $E_M$.

Step 2: the coefficients of $c'$ are polynomials. Expand $c'$ as in Lemma 9.33.9, part 2. The terms are $a\prod_{(b,t)}c_{m_{b,t}}^{p^b}u^{h - s}$, where $au^h$ is a term of $c'_k$ and $(m_{b,t})$ is a tuple of $\Psi_M^k$. The family is summable, so each exponent receives only finitely many terms. Since every $m_{b,t}$ is larger than $M$, every Hahn coefficient of $c'$ lies in $E_M[c_m : m > M]$.

Step 3: the target monomial, cases (b) and (c). Let $P = (i, h_0)$ be a minimizer of odd type with the coefficient $\alpha \ne 0$, so $\alpha \in E_M$. In case (b) we take one with $h_0 < 0$. In case (c) we have $h_0 = 0$, $p \nmid i$ and $i \ge 2$ by Step 1. In both cases $\Phi(P) = \Phi_{\min} < -\mu < 0$. Write $i = \sum_li_lp^{a_l}$ in base $p$, where the $a_l$ are the levels with a nonzero digit, so $1 \le i_l \le p - 1$. Choose pairwise distinct indices $n_{l,s} > M$ with $1 \le s \le i_l$, and put
$$g' = h_0 - \sum_lp^{a_l}\sum_{s \le i_l}\delta_{n_{l,s}}.$$
Then $g' < 0$ in both cases. We choose the class of $g'$ as in the proof of Lemma 9.33.12. If $p \mid i$, then every $a_l \ge 1$, so $g' \equiv h_0$ modulo $p\Delta$, and $h_0 \notin p\Delta$ because $P$ has odd type. This subcase does not arise in case (c). If $p \nmid i$, there is a level $a_l = 0$ with a digit $i_0 \ge 1$, and $g' \equiv h_0 - \sum_{s \le i_0}\delta_{n_{0,s}}$ modulo $p\Delta$. By (H2) take $\rho_1 \ne \rho_2$ in $R$. Both classes contain arbitrarily large indices, so we may take $n_{0,1}$ in $\rho_1$ or in $\rho_2$. The two choices change $g'$ by an element of $\Gamma_0 \setminus p\Gamma_0$, which is not in $p\Delta$ by Lemma 9.33.1, part 1. So for one choice $g' \notin p\Delta$, and $S_{g'}$ is defined. No step of this choice uses (H0).

The support of $c'$ is well ordered, so $c'_{p^jg'} = 0$ for all large $j$. Take $J$ with $c'_{p^jg'} = 0$ for $j > J$. Then
$$S_{g'}(c')^{p^J} = \sum_{j=0}^J(c'_{p^jg'})^{p^{J-j}},$$
and by Step 2 this lies in $E_M[c_m : m > M]$. Put $T = \prod_{l,s}c_{n_{l,s}}^{p^{a_l+J}}$. We compute the coefficient of the monomial $T$.

- A term of $c'_{p^jg'}$ comes from a term $au^h$ of some $c'_k$ and, if $k \ge 1$, a tuple $(m_{b,t})$ of $\Psi_M^k$. After the power $p^{J-j}$ it gives $a^{p^{J-j}}\prod c_{m_{b,t}}^{p^{b+J-j}}$.
- The terms with $k = 0$ are constants in $E_M$, and $T$ is not constant. So they do not contribute.
- The monomial is $T$ if and only if every $m_{b,t}$ lies in $\{n_{l,s}\}$ and, for each $(l, s)$, the weights $p^b$ of the coordinates with $m_{b,t} = n_{l,s}$ add up to $p^{a_l+j}$.
- Each level carries at most $p - 1$ coordinates. By the uniqueness of base-$p$ digits, the coordinates with $m_{b,t} = n_{l,s}$ are then a single coordinate on the level $a_l + j$.
- So the tuple has exactly $i_l$ coordinates on the level $a_l + j$, with the indices $n_{l,1}, \dots, n_{l,i_l}$, and nothing else. Then $k = p^ji$, $s = p^j\sum_lp^{a_l}\sum_s\delta_{n_{l,s}}$ and $h = p^jg' + s = p^jh_0$. The term comes from the pair $(p^ji, p^jh_0)$.
- If $j \ge 1$, then $\Phi(p^ji, p^jh_0) = p^j\Phi(P) < \Phi(P) = \Phi_{\min}$, since $\Phi(P) < 0$. So $(p^ji, p^jh_0)$ is not a pair, and the level $j$ gives nothing to $T$.
- If $j = 0$, the pair is $P$, with the coefficient $\alpha$. The tuples are the orderings of the indices inside each level, and there are $\prod_l(i_l)!$ of them.

So the coefficient of $T$ in $S_{g'}(c')^{p^J}$ is $\big(\alpha\prod_l(i_l)!\big)^{p^J}$. It is not $0$, since $\alpha \ne 0$ and $1 \le i_l \le p - 1$. Distinct monomials are linearly independent over $E_M$, so $S_{g'}(c') \ne 0$. By Lemma 9.33.8, part 1, $c' \notin \varphi(H_\Delta)$, which is false. So the cases (b) and (c) do not occur.

Step 4: case (a) with $\alpha \ne 0$. Here $c'_- = \alpha\Psi_M + f$ with $f \in \mathcal F_\Delta$, by Proposition 9.33.11, case (a). This description uses Lemma 9.33.9, part 1, and Lemma 9.23.16, and not (H0). By (H2), $R$ contains a class $\rho \ne 0$. Let $n > M$ lie in $\rho$. Then $\delta_n \in \Gamma_0 \setminus p\Gamma_0$, so $-\delta_n \notin p\Delta$ by Lemma 9.33.1, part 1, and $S_{-\delta_n}$ is defined. The point $-p^j\delta_n$ is an exponent of $\Psi_M$ for at most one index $m$, the one with $\delta_m = p^j\delta_n$. For $j \ge 1$ this index is not $n$, since the sequence decreases strictly. Each of the finitely many points of the support of $f$ has the form $-p^j\delta_n$ for only finitely many pairs $(j, n)$: by Lemma 9.33.1, part 3, only finitely many $j$ occur, and $j$ determines $n$. So for all $n > M$ in $\rho$ outside a finite set,
$$S_{-\delta_n}(c') = \alpha c_n + \sum_{j \ge 1,\ \delta_{m_j} = p^j\delta_n}(\alpha c_{m_j})^{1/p^j},$$
where the sum is finite. Raise this to the power $p^J$, with $J$ the largest $j$ in the sum. The monomial $c_n^{p^J}$ has the coefficient $\alpha^{p^J} \ne 0$, and the other terms are monomials in the variables $c_{m_j}$, which differ from $c_n$. So $S_{-\delta_n}(c') \ne 0$, and $c' \notin \varphi(H_\Delta)$, which is false.

Step 5: case (a) with $\alpha = 0$. Then $c'_- = f \in \mathcal F_\Delta$, and $c' \in B_\Delta \cap \varphi(H_\Delta)$. By Lemma 9.33.8, part 4, $c' \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. By (L1), $c$ lies there too.

Step 6: degree $0$ and general $c$. If $c \in K_\Delta$, then $c_- \in \mathcal F_\Delta$ by Lemma 9.23.16, and Lemma 9.33.8, part 4, applies. Let now $c \in B_\Delta \cap \varphi(H_\Delta)$ be arbitrary. By Lemma 9.33.6, part 3, there is $P \in K_\Delta[Y]$ with $\nu(c - P) > 0$. The residue field $k$ is algebraically closed, so Hensel's lemma in $H_\Delta$ gives $c - P \in \varphi(\mathcal O_{H_\Delta})$. So $P \in \varphi(H_\Delta)$, and Steps 0 to 5 give $P \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. Since $c - P \in \mathcal O_{B_\Delta}$, the element $c$ lies there too. This step is the end of the proof of Theorem 9.33.18, and it uses no hypothesis on the classes. $\square$

Where the hypotheses of Section 9.33 go. By Lemma 9.44.15, (H1') enters the proof of Theorem 9.33.18 in two ways: through (H0), and through the weight inequality of Lemma 9.33.3 in the block step of Lemma 9.33.12. Theorem 9.44.16 keeps (H0) and (SEP) and replaces the weight inequality by (WI$_d$). Theorem 9.57.2 removes all three. Step 4 replaces Lemma 9.33.10, which is the use of (H0). Step 3 replaces the block step, and with it (SEP) and Lemma 9.33.3: under (GEN) the candidates that do not produce the monomial $T$ are invisible, because $T$ is linearly independent of every other monomial over $E_M$. Only the uniqueness of base-$p$ digits remains. The deeper level of Theorem 9.33.17 is not needed in case (c), because the generic point $g'$ with $h_0 = 0$ is already negative. The hypothesis (H2) is used twice: for the class of $g'$ when $p \nmid i$, and for the class $\rho \ne 0$ in Step 4.

### Part B. The class $0$ and algebraic maximality

When $0 \in R$, the series $W_0$ is the $p$-th root of the class-$0$ part of $Y$, and Section 9.41 shows that its distance $D(W_0)$ to $L_\Delta$ controls the inseparable half when $R = \{0, \rho_1\}$ (Theorem 9.41.13, case (b)). This part shows that the condition $D(W_0) = 0$ there is necessary as well as sufficient, and that it holds for generic coefficients. Together with Part A this decides algebraic maximality under (GEN).

**Proposition 9.57.3 (the class $0$ with two classes).**

1. For every $x \in H$ and every admissible $\Delta$, $\operatorname{dist}(x, L_\Delta) = \operatorname{dist}(x, L)$. In particular, if $0 \in R$, then $D_\Delta(W_0)$ does not depend on $\Delta$.
2. Let $R = \{0, \rho_1\}$ and $D(W_0) > 0$, where $D(W_0) = \infty$ is allowed. Then every $L_\Delta$ has an immediate purely inseparable extension $L_\Delta(x)$ of degree $p$ with $\operatorname{dist}(x, L_\Delta) = g_{\rho_1}/p$, not attained. So $L_\Delta(x)$ is not contained in the completion of $L_\Delta$. Regime (A) for $B$ is not empty.
3. Let $R = \{0, \rho_1\}$, and let $\Delta$ be admissible. Then $L_\Delta$ has no proper immediate purely inseparable extension if and only if $D(W_0) = 0$. This condition does not depend on $\Delta$.

Status: a result of this project from the algmax research notes, checked by the referee report on them, after a repair, which we apply: part 2 cites Lemma 9.41.1, part 7, for the distance of $W_{\rho_1}$. Not in Lean.

*Proof.* (1) Since $L \subseteq L_\Delta$, we have $\operatorname{dist}(x, L) \le \operatorname{dist}(x, L_\Delta)$. Let $h_1 = 0, h_2, \dots, h_m$ be representatives of $\Delta/\Gamma_0$. The field $L' = L(u^{h_2}, \dots, u^{h_m})$ is a finite extension of the henselian field $L$, so it is henselian [EP]. It contains $K_\Delta$ and $Y$, so it contains $B_\Delta$ and hence $L_\Delta = h(B_\Delta)$. It lies in $L_\Delta$. So $L_\Delta = L'$. The $L$-span of $u^{h_1}, \dots, u^{h_m}$ is closed under products, since $u^{h_t}u^{h_{t'}} \in u^{h_{t''}}K_0$ for some $t''$. It is a domain of finite dimension over $L$, so it is a field, and it equals $L'$. So every $d \in L_\Delta$ has the form $d = \sum_td_tu^{h_t}$ with $d_t \in L$. Then
$$x - d = (x - d_1) - \sum_{t \ge 2}d_tu^{h_t}.$$
The nonzero summands have values in the pairwise distinct cosets $\Gamma_0, h_2 + \Gamma_0, \dots, h_m + \Gamma_0$, because $x - d_1$ and the $d_t$ lie in $H$. So $\nu(x - d) \le \nu(x - d_1) \le \operatorname{dist}(x, L)$. Hence $\operatorname{dist}(x, L_\Delta) \le \operatorname{dist}(x, L)$.

(2) Write $g_1 = g_{\rho_1}$ and $W_1 = W_{\rho_1}$. By part 1, $D_\Delta(W_0) > 0$, so there is $d \in L_\Delta$ with $\nu(W_0 - d) > 0$. Put $\varepsilon = d - W_0 \in H_\Delta$, so $\nu(\varepsilon) > 0$. By (33.1), $Y = W_0^p + u^{-g_1}W_1^p$. Put $e = u^{g_1}(Y - d^p) \in L_\Delta$. Since $d^p = W_0^p + \varepsilon^p$, we get $e = W_1^p - u^{g_1}\varepsilon^p$. So $x = W_1 - u^{g_1/p}\varepsilon \in \mathbb{M}$ satisfies $x^p = e$. Let $e' \in L_\Delta$. By Lemma 9.41.1, part 7, $D(W_1) = g_1/p$ and it is not attained, so $\nu(W_1 - e') < g_1/p$. Also $\nu(u^{g_1/p}\varepsilon) = g_1/p + \nu(\varepsilon) > g_1/p$. So $\nu(x - e') = \nu(W_1 - e')$ for every $e' \in L_\Delta$, and $\operatorname{dist}(x, L_\Delta) = g_1/p$, not attained. In particular $x \notin L_\Delta$. Since $X^p - e = (X - x)^p$, the polynomial $X^p - e$ is irreducible over $L_\Delta$, and $[L_\Delta(x) : L_\Delta] = p$. The set $\nu(x - L_\Delta)$ has no largest element, so $L_\Delta(x)/L_\Delta$ is immediate by Lemma 9.33.20. The elements of the completion of $L_\Delta$ have the distance $\infty$ to $L_\Delta$, so $x$ is not in the completion. At $\Delta = \Gamma_0$, $L(x)$ is a proper immediate algebraic extension of $L = h(B)$ in $\mathbb{M}$ that is not contained in the completion of $L$. The element $Y \in H$ is transcendental over $K_0$ (Lemma 9.33.6, part 1). So Proposition 9.33.40, (3) implies (1), shows that regime (A) for $B$ is not empty.

(3) If $D(W_0) = 0$, then Theorem 9.41.13, case (b), part 1, applies. Conversely, $D(W_0) \ge 0$ by Lemma 9.41.1, part 8, and if $D(W_0) > 0$, then part 2 gives a proper immediate purely inseparable extension. By part 1 the condition does not depend on $\Delta$. $\square$

So the case of Theorem 9.41.13, case (b), with $D(W_0) > 0$ is no longer open as a question about the conclusion: the conclusion fails there. Whether a base with $R = \{0, \rho_1\}$ and $D(W_0) > 0$ exists is open (What stays open, item 2).

**Proposition 9.57.4 (generic coefficients give $D(W_0) = 0$).** Assume (GEN) and $0 \in R$. Then $D_\Delta(W_0) = 0$ at every admissible $\Delta$, and the distance is not attained. This holds for $R = \{0\}$ too.

Status: a result of this project from the algmax research notes, checked by the referee report on them. Not in Lean.

*Proof.* Suppose that some $d \in L_\Delta$ has $\nu(W_0 - d) > 0$. By Lemma 3.57.1, $L_\Delta$ lies in the closure of $B_\Delta$, so there is $b \in B_\Delta$ with $\nu(d - b) > 0$. By Lemma 9.33.6, part 3, there is $P(Y) \in K_\Delta[Y]$ with $\nu(b - P(Y)) > 0$. Then $\nu(W_0 - P(Y)) > 0$. So $W_0$ and $P(Y)$ have the same Hahn coefficient at every exponent at most $0$. In particular the coefficient of $P(Y)$ at $-\delta_n/p$ is $c_n^{1/p}$ for every $n$ in the class $0$.

Take $S$, $N_0$ as in Step 0 of the proof of Theorem 9.57.2 for the coefficients of $P$, and let $F_1$ be the algebraic closure of $\mathbb{F}_p(S, c_1, \dots, c_{N_0})$ in $k$. Write $P(Y) = \sum_jr_jY^j$ with $r_j \in K_\Delta$. The support of $Y$ is well ordered, so each Hahn coefficient of $P(Y)$ is a finite sum of products of a Hahn coefficient of some $r_j$, which lies in $F_1$, with an integer multiple of a monomial in the $c_m$. So every Hahn coefficient of $P(Y)$ lies in $F_1[c_m : m > N_0]$. Take $n > N_0$ in the class $0$. Then $c_n^{1/p} = f$ for some $f \in F_1[c_m : m > N_0]$, so $c_n = f^p$. Every monomial of $f^p$ has all its exponents divisible by $p$, while $c_n$ is a variable of this polynomial ring. This is a contradiction.

So $\nu(W_0 - d) \le 0$ for every $d \in L_\Delta$, and $D(W_0) \le 0$. By Lemma 9.41.1, part 8, $D(W_0) \ge 0$, so $D(W_0) = 0$. Since $W_0 \in H \subseteq H_\Delta$ and the distance is finite, it is not attained by Lemma 9.41.1, part 4. $\square$

**Corollary 9.57.5 (algebraic maximality for generic coefficients).** Assume (GEN); in particular $\operatorname{trdeg}(k/\mathbb{F}_p) = \infty$.

1. $L$ is algebraically maximal if and only if $|R| \ge 2$. In that case $L$ is relatively algebraically closed in $H$, and every element of $H$ that is algebraic over $B$ lies in the closure of $B$.
2. If $|R| \ge 2$, then regime (A) for $B$ is empty. Every generalized Hahn datum $(Y, z)$ with this $Y$, with any $\tau$, has $F^\flat$ in cell 3, M($F^\flat$) and M($F^\sharp$), so neither field lies in (O2). For every generalized Hahn datum over $B$, $A(B) = h(B)$, which is side 1 of (G2), and FIN holds at $B$.
3. Part 1 applies to E4, E6 and E7, to every base with $0 \in R$ and $|R| \ge 2$, and to every sequence without (SEP) with $|R| \ge 2$, in each case with coefficients that satisfy (GEN).

Status: a result of this project from the algmax research notes, checked by the referee report on them, after two repairs, which we apply: part 3 needs $|R| \ge 2$, and part 1 is proved through Proposition 9.41.14, parts 2 and 3. Not in Lean.

*Proof.* (1) If $|R| = 1$, then $R = \{\rho_0\}$, and $L$ is not algebraically maximal by Proposition 9.33.30, which allows $\rho_0 = 0$. Let $|R| \ge 2$. First, no $L_\Delta$ has a proper immediate purely inseparable extension. If $0 \notin R$, this is Corollary 9.41.5, part 1, since (H0) and (H2) hold. If $0 \in R$ and $|R| \ge 3$, it is Theorem 9.41.13, case (a). If $R = \{0, \rho_1\}$, it is Theorem 9.41.13, case (b), since $D(W_0) = 0$ at every $\Delta$ by Proposition 9.57.4. So Proposition 9.41.14 applies. By Theorem 9.57.2 the removal lemma holds at every admissible $\Delta$. Proposition 9.41.14, part 3, gives $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ at every $\Delta$, and Proposition 9.41.14, part 2, gives the three claims.

(2) The element $Y \in H$ is transcendental over $K_0$ (Lemma 9.33.6, part 1). By part 1 and Proposition 9.33.40, regime (A) for $B$ is empty. The claim on generalized Hahn data is Proposition 9.39.7, and a field with M is not in (O2) by Remark 9.19.1. By part 1, $L = h(B)$ has no proper immediate algebraic extension, so $A(B) = h(B)$ by Proposition 9.41.11, part 3. In particular $L$ has no infinite immediate separable algebraic extension, and FIN holds at $B$ for every datum over $B$ by Theorem 9.53.5.

(3) The examples E4, E6 and E7 have $|R| \ge 4$ (Example 9.33.38). $\square$

Over $k = \overline{\mathbb{F}}_p$ the corollary says nothing, since (GEN) fails. For (H1'), (H2) and (SEP), Corollary 9.41.5, part 3, gives algebraic maximality for all coefficients.

**Corollary 9.57.6 (the third case of Remark 9.33.35).** Assume (GEN), $0 \in R$ and $|R| \ge 2$. Then $Y_0 = W_0^p$ is transcendental over $L$. So the third case of Remark 9.33.35 occurs.

Status: a result of this project from the algmax research notes, checked by the referee report on them. Not in Lean.

*Proof.* Suppose that $Y_0$ is algebraic over $L$. Then $W_0 \in H$ is algebraic over $L$, since $W_0^p = Y_0$. By Corollary 9.57.5, part 1, $L$ is relatively algebraically closed in $H$, so $W_0 \in L$. Then $D(W_0) = \infty$, against Proposition 9.57.4. $\square$

### Part C. With $0 \in R$ the Artin-Schreier half fails

Under (GEN) the class $0$ does no harm. For special coefficients it can. The idea is simple. If $Y = \varphi(A)$ for some $A \in H$, then $A$ gives an Artin-Schreier extension of $L$ inside $H$, and the question is only whether $A$ lies in $L$. The series $\varphi(A)$ always has exponents in $p\Gamma_0$, so $0 \in R$. A valued automorphism shows that $A$ stays far from $L$.

**Theorem 9.57.7 (an Artin-Schreier defect when $0 \in R$).** Let $e_1 > e_2 > \cdots$ be positive elements of $\Gamma_0$ with $e_k > pe_{k+1}$ for every $k$. Put
$$A = \sum_{k \ge 1}u^{-e_k} \in H, \qquad Y = \varphi(A) = \sum_ku^{-pe_k} - \sum_ku^{-e_k}.$$

1. $Y$ is a series of the Setting of Section 9.33. Its exponents $pe_1 > e_1 > pe_2 > e_2 > \cdots$ decrease strictly to $0$, its coefficients are $\pm1$, and $0 \in R$. The other recurring classes are the classes that contain $e_k$ for infinitely many $k$.
2. At every admissible $\Delta$, $\nu(A - d) < 0$ for every $d \in L_\Delta$, and $\operatorname{dist}(A, L_\Delta) = 0$ is not attained. So $A \notin L_\Delta$.
3. $L_\Delta(A)/L_\Delta$ is an immediate Artin-Schreier extension of degree $p$. The removal lemma fails at every $\Delta$: $Y \in \varphi(H_\Delta) \cap B_\Delta$, but $Y \notin \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. So $L$ is not algebraically maximal, and $L$ is not relatively separably algebraically closed in $H$.
4. Regime (A) for $B$ is not empty.
5. Assume that $e_k \notin p\Gamma_0$ for all large $k$. Then $|R| \ge 2$, $W_0 - A \in K_0$, and $D(W_0) = 0$ at every $\Delta$, not attained. The element $Y_0$ is algebraic over $L$ and not in $L$, which is the first case of Remark 9.33.35. No $L_\Delta$ has a proper immediate purely inseparable extension.

Status: a result of this project from the algmax research notes, checked by the referee report on them, after a repair, which we apply: part 5 needs the hypothesis that $e_k \notin p\Gamma_0$ for all large $k$, and the other cases are in Remark 9.57.9. Not in Lean.

*Proof.* (1) From $e_k > pe_{k+1}$ we get $e_{k+1} < e_1/p^k$, so $e_k$ tends to $0$. The exponents interleave as stated, because $pe_k > e_k > pe_{k+1}$. So $pe_k \ne e_j$ for all $k, j$, and no two terms cancel. The terms $u^{-pe_k}$ lie in the class $0$, so the class $0$ recurs. A term $-u^{-e_k}$ lies in the class of $e_k$.

(2) Step (a): an automorphism. The series $A$ has the shape of the Setting, with the coefficients $1$ and the exponents $e_k$. Lemma 9.33.6, part 1, uses no hypothesis on the classes, so it applies to $A$. So the partial sums $A_{\le M}$ form a pCs in $K_\Delta$ of transcendental type with the limit $A$, and $\nu(A - A_{\le M}) = -e_{M+1}$. Since $\nu(1) = 0 > -e_{M+1}$, the element $A + 1$ is a second limit. By Lemma 3.58.3, part 3, $\nu(f(A)) = \nu(f(A + 1))$ for every nonzero $f \in K_\Delta[X]$, since both equal the eventual value of $\nu(f(A_{\le M}))$. So the $K_\Delta$-automorphism $s$ of $K_\Delta(A)$ with $s(A) = A + 1$ preserves $\nu$. This is the argument of Lemma 9.33.47, part 1, which holds for every $p$ (Remark 9.33.55). Since $\varphi(A + 1) = \varphi(A)$, the automorphism $s$ fixes $Y$, so it fixes $B_\Delta = K_\Delta(Y)$ pointwise.

Step (b): elements of $B_\Delta$. Let $c \in B_\Delta$. If $\nu(A - c) > 0$, then $\nu(A + 1 - c) = \nu(s(A - c)) > 0$, and the difference gives $\nu(1) > 0$, which is false. If $\nu(A - c) = 0$, let $r \in k^\times$ be the residue of $A - c$, which exists since the residue field of $H_\Delta$ is $k$. Then $c + r \in B_\Delta$ and $\nu(A - (c + r)) > 0$, which the first case excludes. So $\nu(A - c) < 0$.

Step (c): elements of $L_\Delta$. Let $d \in L_\Delta$. By Lemma 3.57.1, $L_\Delta$ lies in the closure of $B_\Delta$, so there is $c \in B_\Delta$ with $\nu(d - c) > 0$. If $\nu(A - d) \ge 0$, then $\nu(A - c) \ge 0$, against Step (b). So $\nu(A - d) < 0$. The partial sums $A_{\le M} \in K_0$ have $\nu(A - A_{\le M}) = -e_{M+1}$, which tends to $0$. So $\operatorname{dist}(A, L_\Delta) = 0$, not attained.

(3) The element $A \in H_\Delta$ is a root of $X^p - X - Y$. The other roots are $A + i$ with $i \in \mathbb{F}_p$, and none lies in $L_\Delta$ by part 2. So $L_\Delta(A)/L_\Delta$ is an Artin-Schreier extension of degree $p$. It lies in $H_\Delta$, so it is immediate. Now $Y = \varphi(A) \in \varphi(H_\Delta) \cap B_\Delta$. If $Y \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$, then $Y \in \varphi(L_\Delta)$ by Lemma 9.33.8, part 3, so $Y = \varphi(a)$ with $a \in L_\Delta$. Then $A - a \in \mathbb{F}_p$, and $A \in L_\Delta$, which is false. At $\Delta = \Gamma_0$, $L(A)$ is a proper immediate separable algebraic extension of $L$ inside $H$.

(4) The field $h(B) = L$ has the proper immediate separable algebraic extension $L(A)$, and $Y \in H$ is transcendental over $K_0$ by Lemma 9.33.6, part 1. So regime (A) for $B$ is not empty by Proposition 9.33.40.

(5) Only finitely many $e_k$ lie in the class $0$, and $\Gamma_0/p\Gamma_0$ is finite. So some class $\rho \ne 0$ contains $e_k$ for infinitely many $k$, and $|R| \ge 2$. After the normalization, the terms of $Y$ in the class $0$ are the $u^{-pe_k}$, with the coefficient $1$, for all but finitely many $k$, and the finitely many $-u^{-e_k}$ with $e_k \in p\Gamma_0$. So $W_0$ differs from $A = \sum_ku^{-pe_k/p}$ by a finite sum of terms $au^{g}$ with $g \in \Gamma_0$, and $W_0 - A \in K_0$. By Lemma 9.41.1, part 5, $D(W_0) = D(A)$, and by part 2, $D(A) = 0$, not attained. Write $W_0 = A + \kappa$ with $\kappa \in K_0$. Then $Y_0 = W_0^p = A^p + \kappa^p = Y + A + \kappa^p$. This element is algebraic over $L$, since $A$ is a root of $X^p - X - Y$, and it is not in $L$, since $A \notin L$. For the last claim, if $|R| \ge 3$, then Theorem 9.41.13, case (a), part 1, applies. If $|R| = 2$, then $R = \{0, \rho_1\}$ and Theorem 9.41.13, case (b), part 1, applies, since $D(W_0) = 0$ at every $\Delta$. $\square$

**Example 9.57.8 (two bases on E7).** Take E7: $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\beta = 3 - 2\sqrt2$.

1. Let $e_k = \beta^{4k}$. Then $\beta^{-4} = 577 + 408\sqrt2 > 3$, so $e_k > 3e_{k+1}$. We have $\beta^4 = 577 - 408\sqrt2$, with $577 = 3 \cdot 192 + 1$ and $408 = 3 \cdot 136$, so $\beta^4$ lies in the class $(1, 0)$. Since the class of a product depends only on the classes of the factors, every $e_k$ lies in the class $(1, 0)$. No $e_k$ lies in $3\Gamma_0$: $e_k$ is a unit of $\mathbb{Z}[\sqrt2]$, of norm $1$, while an element of $3\Gamma_0$ has a norm divisible by $9$. So $R = \{0, (1, 0)\}$, and Theorem 9.57.7 applies with all its parts. This is a base with $R = \{0, \rho_1\}$ on which $D(W_0) = 0$ is checked. It has a separable defect and no inseparable one. The series $A$ is the E8 series of Example 9.33.38 with coefficients $1$. Section 9.67 calls it $Y_3$ (Question 9.67.16).
2. Let $e_k = \beta^k$. Then $\beta^{-1} = 3 + 2\sqrt2 > 3$. The classes of $\beta, \beta^2, \beta^3, \beta^4$ are $(0, 1)$, $(2, 0)$, $(0, 2)$ and $(1, 0)$, and they repeat with the period $4$. So $R = \{0, (0, 1), (2, 0), (0, 2), (1, 0)\}$ and $|R| = 5$.

Status: a result of this project from the algmax research notes, checked by the referee report on them. The report checks the arithmetic by hand. Not in Lean.

**Remark 9.57.9 (on Theorem 9.57.7).**

1. All $e_k$ in $p\Gamma_0$. If $e_k \in p\Gamma_0$ for all large $k$, for example $e_k = 9\beta^{4k}$ on E7, then $R = \{0\}$ and $Y_0 = Y \in L$ after the normalization. Then part 5 fails as stated, and Remark 9.33.35, which assumes $|R| \ge 2$, does not apply. For $R = \{0\}$, Remark 9.41.15 and Corollary 9.37.17 already give a nonempty regime (A), and Corollary 9.44.3 gives a separable defect. So the new content of Theorem 9.57.7 lies in the bases with $|R| \ge 2$.
2. The mixed case. If infinitely many $e_k$ lie in $p\Gamma_0$ and infinitely many do not, then $W_0$ differs from $A$ by the series $\sum_{e_k \in p\Gamma_0}u^{-e_k/p}$, up to a sign and finitely many terms. Part 2 says nothing about the distance of this series, because the automorphism $s$ does not see it. So whether $D(W_0) = 0$ is open. A test base: $p = 3$, E7, and $e_k = \beta^{4k}$ for odd $k$ and $e_k = 3\beta^{4k}$ for even $k$. Here $e_k > 3e_{k+1}$ for both parities, since $\beta^{-4} > 9$, and $R = \{0, (1, 0)\}$.
3. Where Section 9.33 breaks. Lemma 9.33.10 fails for these bases. If $e_k \notin p\Gamma_0$, the point $-e_k$ receives two contributions in $S_{-e_k}(\Psi_M)$: the coefficient $-1$ at $-e_k$, and the coefficient $1$ at $-pe_k$, with $1^{1/p} = 1$. They cancel.
4. Consistency with (GEN). The coefficients $\pm1$ violate (GEN). More generally, a series $\varphi(\sum_ka_ku^{-e_k})$ has the coefficients $a_k^p$ and $-a_k$, which are algebraically dependent. So (GEN) excludes every series of this shape, and Theorem 9.57.7 shows that some hypothesis on the coefficients is needed in Theorem 9.57.2 when $0 \in R$.
5. No such base satisfies (H0). Let $0 \notin R$, and suppose $Y = \varphi(A)$ with $A = \sum_ha_hu^h \in H$. Only finitely many $\delta_n$ lie in $p\Gamma_0$. So the set $E$ of the negative exponents of $Y$ in $p\Gamma_0$ is finite. For $h < 0$ the coefficient of $Y$ at $ph$ is $a_h^p - a_{ph}$. So $a_{ph} = a_h^p$ whenever $ph \notin E$. Let $h < 0$ lie in the support of $A$. If no $p^jh$ with $j \ge 1$ lies in $E$, then every $p^jh$ lies in the support of $A$, which is impossible, since the support is well ordered and $p^jh$ tends to $-\infty$. So $h = x/p^j$ for some $x \in E$ and $j \ge 1$ with $x \in p^j\Gamma_0$. By Lemma 9.33.1, part 3, only finitely many such pairs $(x, j)$ exist. So $A$ has only finitely many negative exponents, and so does $\varphi(A)$. This contradicts the infinitely many $\delta_n$. So under (H0) the series $Y$ is never in $\varphi(H)$.
6. No transfer to irrational breadth. If the exponents of $A$ increase to $\lambda \ne 0$, then the exponents of $\varphi(A)$ accumulate at $\lambda$ and at $p\lambda$. So $\varphi(A)$ is not a series of Part D of Section 9.39, whose exponents increase to a single limit.

Status: a result of this project from the algmax research notes, checked by the referee report on them, after a repair, which we apply: items 1 and 2 are the cases that part 5 of the theorem does not cover, and item 2 records the test base of the report. Not in Lean.

Section 9.63 treats a related family by another route. Lemma 9.63.1 and Theorem 9.63.2 take a one-class series $Y'$ with a class $\rho_0 \ne 0$ and any coefficients, and the base $S = \varphi(Y')$. They show that $R(S) = \{0, \rho_0\}$, that $D(W_0(S)) = 0$ at every admissible $\Delta$, and that the henselization of $K_0(S)$ has the immediate Artin-Schreier extension generated by $Y'$. When every $e_k$ lies in one class $\rho_0 \ne 0$, the bases of Theorem 9.57.7 are of this form with $Y' = A$, and then the condition $e_k > pe_{k+1}$ is not needed. Theorem 9.57.7 also allows exponents $e_k$ in several classes, and in $p\Gamma_0$, where the series $A$ is not a one-class series.

### Part D. The block count without (H1')

This part returns to the bases with (H0), (H2) and (SEP), and to any coefficients. Lemma 9.33.12 compares each candidate at the point $p^jg'$ with the main term through relations between the $\delta_n$. Under (H1') every such relation has a large weight (Lemma 9.33.3). Without (H1') a relation can be light, and then the candidate is not excluded. We count what the light relations must look like. For E4, E6 and E7 this settles five values of $i$ in every degree.

In this part (H0), (H2) and (SEP) hold, $\Delta$ is admissible, and $(M, (c_k), \mu)$ is an expansion of some $c \in H_\Delta$. Let $P = (i, h_0)$ be a minimizer with $h_0 < 0$, of odd type, with the coefficient $\alpha \ne 0$, and write $i = \sum_li_lp^{a_l}$ in base $p$. Take the indices $n_{l,s}$ and the point $g'$ as in Lemma 9.33.12, with its class choice. Take the candidates $(i', h)$ at the point $p^jg'$, their tuples $(m_{b,t})$, the blocks, the set $J'$, $\sigma$ and $\omega$ as in the proof of that lemma. For each $(l, s)$ the block of $n_{l,s}$ gives the relation at the level $a_l + j$
$$p^{a_l+j}\delta_{n_{l,s}} = \sum_{(b,t) \text{ in the block}}p^b\delta_{m_{b,t}}. \tag{57.2}$$
Let $w_{l,s}$ be its weight. The proof of Lemma 9.33.12 up to the words "Summing over the blocks" uses only (SEP), the choice of the spacing constant and the choice of the class of $g'$. The class choice uses only the odd type of $P$ when $p \mid i$, and (H2) with Lemma 9.33.1, part 1, when $p \nmid i$. So (H1') is not used there, and (H0) is not used either. Hence (57.2) holds, and $i' = \sigma + \sum_{l,s}w_{l,s}$.

**Lemma 9.57.10 (the refined block count).**

1. A candidate at the level $j$ satisfies
$$\sum_{l,s}w_{l,s} \le i - \frac{(p^j - 1)|h_0| + \sigma(\mu - \delta_{M+1})}{\mu}. \tag{57.3}$$
2. If every block is trivial, then $j = 0$, $\sigma = \omega = 0$, and the candidate is the main term $(i', h) = (i, h_0)$. So $S_{g'}(c)$ differs from the main term $\alpha\prod_l(i_l)!\prod_{l,s}c_{n_{l,s}}^{p^{a_l}}$ only through candidates with a nontrivial block.
3. If a candidate with $j = 0$ is not the main term, then some $(l, s)$ has a nontrivial relation (57.2) at a level $a_l \ge 1$ with the weight $w_{l,s} \le p^{a_l}$.
4. Every relation at a level $a \ge 1$ has a weight at least $s_R$. So a candidate with $j \ge 1$ needs
$$(p^j - 1)|h_0| + \sigma(\mu - \delta_{M+1}) \le \mu\big(i - s_RN(i)\big), \tag{57.4}$$
in particular $i > s_RN(i)$. It also needs some $(l, s)$ with a nontrivial relation at the level $a_l + j$ of weight less than $p^{a_l+j}$.

Status: a result of this project from the algmax research notes, checked by the referee report on them, after a wording repair, which we apply: the class choice for $g'$ uses the odd type of $P$ or (H2) with Lemma 9.33.1, part 1, and not (H0); (H0) enters only through $s_R \ge 2$. Not in Lean.

*Proof.* (1) As in the proof of Lemma 9.33.12, $\Phi(i', h) = p^jh_0 + \omega - \mu i'$ and $\omega \le \sigma\delta_{M+1}$. So
$$\Phi(i', h) \le p^jh_0 + \sigma\delta_{M+1} - \mu\Big(\sigma + \sum_{l,s}w_{l,s}\Big).$$
Since $(i', h)$ is a pair, $\Phi(i', h) \ge \Phi(P) = h_0 - \mu i$. Combine the two inequalities and use $h_0 = -|h_0|$. This gives (57.3).

(2) A trivial block for $(l, s)$ is the single coordinate $(a_l + j, n_{l,s})$, of weight $p^{a_l+j}$. If all blocks are trivial, then $\sum w_{l,s} = p^ji$. For $j \ge 1$, (57.3) gives $p^ji \le i - (p^j - 1)|h_0|/\mu < i$, which is impossible. For $j = 0$, (57.3) gives $\sigma(\mu - \delta_{M+1}) \le 0$, so $\sigma = 0$, since $\mu > \delta_{M+1}$. Then $J'$ is empty and $\omega = 0$, so $i' = i$ and $h = h_0$. The tuple is a rearrangement of the $n_{l,s}$ inside each level, as in the case $j = 0$ of Lemma 9.33.12.

(3) Let $j = 0$. Since $i = \sum_{l,s}p^{a_l}$, (57.3) gives $\sum_{l,s}(w_{l,s} - p^{a_l}) \le 0$. Trivial blocks contribute $0$ to this sum. By part 2 a nontrivial block exists. If every nontrivial block had $w_{l,s} > p^{a_l}$, the sum would be positive. So some nontrivial block has $w_{l,s} \le p^{a_l}$. It remains to see that $a_l \ge 1$. A nontrivial relation at the level $0$ has a weight at least $2$. Either it has at least two coordinates, or it is a single coordinate $p^b\delta_m = \delta_n$ with $(b, m) \ne (0, n)$. In the second case $b = 0$ would force $m = n$, since the sequence decreases strictly, so $b \ge 1$ and the weight is $p^b \ge 2$.

(4) Take a relation at a level $a \ge 1$. Let $b_0$ be its least level, with $N_0$ coordinates on it, $1 \le N_0 \le p - 1$. If $b_0 \ge a$, the weight is at least $p^a \ge p \ge s_R$. If $b_0 < a$, divide the relation by $p^{b_0}$. All terms except the $N_0$ terms on the level $b_0$ lie in $p\Gamma_0$, so the sum of these $N_0$ values $\delta_{m_t}$ lies in $p\Gamma_0$. By the normalization each $\delta_{m_t}$ lies in a class of $R$. So $N_0 \ge s_R$, and the weight is at least $N_0p^{b_0} \ge s_R$. Now let $j \ge 1$. There are $N(i)$ blocks, one for each $(l, s)$, and each lies at a level $a_l + j \ge 1$. So $\sum w_{l,s} \ge s_RN(i)$, and (57.3) gives (57.4). Since $(p^j - 1)|h_0| > 0$, (57.4) gives $i > s_RN(i)$. Also (57.3) gives $\sum w_{l,s} < i \le p^ji = \sum_{l,s}p^{a_l+j}$. So some block has $w_{l,s} < p^{a_l+j}$, and it is nontrivial. $\square$

**Lemma 9.57.11 (no light relation at the level $1$ for E4, E6 and E7).** For E4, E6 and E7 there is no nontrivial relation at the level $1$ with a weight at most $3$.

Status: a result of this project from the algmax research notes, checked by the referee report on them. The report checks it by hand. Not in Lean.

*Proof.* Divide the relation by $\delta_n = \beta^n$ and put $k_t = m_t - n$. A coordinate at a level at least $2$ weighs at least $9$, so only the levels $0$ and $1$ occur. Each level carries at most two coordinates. So the weights of the coordinates form one of the patterns $\{3\}$, $\{1\}$ and $\{1, 1\}$.

- $\{3\}$: $3 = 3\beta^k$, so $\beta^k = 1$, $k = 0$ and $m = n$. This is the trivial relation.
- $\{1\}$: $3 = \beta^k$. This is impossible, since $\beta^k$ is a unit and the norm of $3$ is $9$.
- $\{1, 1\}$: $3 = \beta^{k_1} + \beta^{k_2}$. Both terms are positive, so each is less than $3$. For E4, $\beta^{-1} = 2 + \sqrt3 > 3$, and for E7, $\beta^{-1} = 3 + 2\sqrt2 > 3$. So $k_1, k_2 \ge 0$, and the sum is at most $2$. For E6, $\beta^{-1} = 1 + \sqrt2 < 3 < 3 + 2\sqrt2 = \beta^{-2}$, so $k_1, k_2 \ge -1$. If both are at least $0$, the sum is at most $2$. If both are $-1$, the sum is $2 + 2\sqrt2 \ne 3$. If $k_1 = -1 \le k_2$ with $k_2 \ge 0$, then $\beta^{k_2} = 3 - (1 + \sqrt2) = 2 - \sqrt2$, which has the norm $2$ and is not a unit.

So only the trivial relation exists. $\square$

**Corollary 9.57.12 (five values of $i$ for E4, E6 and E7).** For E4, E6 and E7 with any $c_n \in k^\times$, at every admissible $\Delta$, the conclusion of Lemma 9.33.12 holds at every minimizer $P = (i, h_0)$ as in this part with $i \in \{1, 2, 4, 5, 8\}$:
$$S_{g'}(c) = \alpha\prod_l(i_l)!\prod_{l,s}c_{n_{l,s}}^{3^{a_l}} \ne 0.$$
In particular $c \notin \varphi(H_\Delta)$. These five values are exactly the $i \ge 1$ with $i \le 2N(i)$.

Status: a result of this project from the algmax research notes, checked by the referee report on them, after a repair, which we apply: the comparison below cites Theorem 9.44.16 and Proposition 9.44.17. Not in Lean.

*Proof.* The three examples satisfy (H0), (H2) and (SEP), so Lemma 9.57.10 applies. We have $s_R = 2$: (H0) gives $s_R \ge 2$, and (H1') fails, with two classes of sum $0$ (Example 9.33.38). Write $i = \sum_bi_b3^b$ with digits $i_b \in \{0, 1, 2\}$. Then
$$i - 2N(i) = \sum_bi_b(3^b - 2) = -i_0 + i_1 + 7i_2 + 25i_3 + \cdots.$$
If some digit at a level at least $2$ is nonzero, this is at least $-2 + 7 > 0$. Otherwise $i = i_0 + 3i_1$, and the value is $i_1 - i_0$. It is at most $0$ exactly for $(i_0, i_1) \in \{(1, 0), (2, 0), (1, 1), (2, 1), (2, 2)\}$, that is, for $i \in \{1, 2, 4, 5, 8\}$. For these $i$ the right side of (57.4) is at most $0$ and the left side is positive. So by Lemma 9.57.10, part 4, no candidate has $j \ge 1$. The digit levels of these $i$ are at most $1$. By Lemma 9.57.10, part 3, a candidate with $j = 0$ other than the main term needs a nontrivial relation at the level $1$ with a weight at most $3$, which Lemma 9.57.11 excludes. So the only contributions are the main term, with its $\prod_l(i_l)!$ orderings, as in the case $j = 0$ of Lemma 9.33.12. The claim $c \notin \varphi(H_\Delta)$ is Lemma 9.33.8, part 1. $\square$

Theorem 9.44.16 with Proposition 9.44.17 proves the removal lemma for E4, E6 and E7 in $Y$-degree at most $4$. In $Y$-degree at least $5$ the minimizers of case (b) can have any $i$ up to the degree, including the minimizers that Theorem 9.33.17 produces from case (c). Corollary 9.57.12 settles $i \in \{5, 8\}$, and again $i \in \{1, 2, 4\}$, in every degree and for every choice of coefficients. It does not settle $i \in \{3, 6, 7\}$ or $i \ge 9$.

**Remark 9.57.13 (candidates at $j = 0$, and what is left for E4, E6 and E7).**

1. Candidates at $j = 0$ exist. Take E7 and a minimizer $P = (9, h_0)$. The digit of $9$ lies at the level $2$. The relation $9\delta_n = \delta_{n-1} + \delta_{n+1} + 3\delta_n$ of Proposition 9.44.18, part 1, has the weight $5 \le 9$. The pair $(5, h_0)$ has $\Phi(5, h_0) = h_0 - 5\mu > h_0 - 9\mu = \Phi(P)$. So the inequality of Lemma 9.33.12 does not exclude the tuple with $n - 1$ and $n + 1$ on the level $0$ and $n$ on the level $1$ at the point $g'$ itself. Its monomial $c_{n-1}c_{n+1}c_n^3$ may cancel the main term $c_n^9$ when the coefficients are special, for example $c_n = 1$. Under (GEN) it cannot, by Theorem 9.57.2. So the candidates that a refined count must handle do not only come through $p^j$-th roots at $j \ge 1$.
2. The reduction. Let $c \in B_\Delta \cap \varphi(H_\Delta)$ be a counterexample to the removal lemma for E4, E6 or E7. By Step 6 of the proof of Theorem 9.57.2 there is a counterexample in $K_\Delta[Y]$, and by Theorem 9.44.16 and Proposition 9.44.17 its $Y$-degree is at least $5$. At every level $M$ large for it, every minimizer of case (b) at which Lemma 9.33.12 is applied has $i \notin \{1, 2, 4, 5, 8\}$, by Corollary 9.57.12. By Lemmas 9.57.10 and 9.57.11 it also has one of two features. Either a digit level $a_l \ge 2$ of $i$ carries a nontrivial relation of weight at most $3^{a_l}$, so $i \ge 9$. Or for some $j \ge 1$ we have $(3^j - 1)|h_0| \le \mu(i - 2N(i))$, together with a nontrivial relation of weight less than $3^{a_l+j}$ at the level $a_l + j$.
3. The smallest open configuration. For E6 and E7 the smallest instance of the second feature is $i = 3$, $j = 1$ and $|h_0| \le \mu/2$, with the relation of weight $5$ at the level $2$ of Proposition 9.44.18. Here the candidate $(5, 3h_0 + \omega)$ from $9\delta_n = \delta_{n-1} + \delta_{n+1} + 3\delta_n$ could cancel the main term at the point $3g'$. Theorem 9.57.2 excludes this under (GEN). For $c_n = 1$ it is open.

Status: a result of this project from the algmax research notes, checked by the referee report on them. The report confirms item 1 and finds that an earlier heuristic, that extra candidates occur only at $j \ge 1$, is wrong as stated. Not in Lean.

### Part E. Irrational breadth with several classes

Part D of Section 9.39 treats a base of irrational breadth with one recurring class (Theorem 9.39.21). With several classes the series $W_\rho$ are no longer functions of $Y$, and the question becomes whether they are algebraic over $B$. This part shows that each $W_\rho$ keeps a finite distance that is not attained, and it proves the inseparable half in $Y$-degree at most $1$.

In this part we use the Setting of Part D of Section 9.39. So $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $\lambda$, $\Gamma$ is free of rank $r \ge 2$ with a basis $\gamma_1, \dots, \gamma_r$ of positive elements, $B = K_0(Y)$ and $L = h(B) \subseteq H$. The element $Y$ is transcendental over $K_0$ (Theorem 9.37.2, part 3). After the removal of finitely many terms, which changes neither $B$ nor $L$, every $e_n$ lies in a recurring class $\rho \in \Gamma/p\Gamma$, with the box representative $g_\rho$ and $g_0 = 0$. We put
$$W_\rho = \sum_{[e_n] = \rho}c_n^{1/p}u^{(e_n - g_\rho)/p} \in H, \qquad \lambda'_\rho = \frac{\lambda - g_\rho}{p},$$
so that $Y = \sum_\rho u^{g_\rho}W_\rho^p$, and the exponents of $W_\rho$ increase strictly to $\lambda'_\rho$. Admissible groups $\Delta$ and the fields $K_\Delta$, $B_\Delta$, $L_\Delta$ and $H_\Delta$ are as in Section 9.33, with $\Gamma$ in place of $\Gamma_0$. For a class $\rho$ we use the condition

- (C$_\rho$) for every integer $j \ge 1$, $(1 - jp)\lambda \notin g_\rho + p\Gamma$.

With one class this is the condition (C) of Theorem 9.39.21.

**Proposition 9.57.14 (the distances of the $W_\rho$).** Let $\Delta$ be admissible.

1. $K_\Delta[Y]$ is dense in $B_\Delta$. Every accumulation point of the support of $P(Y)$, for $P \in K_\Delta[X]$ of degree $d$, lies in $\bigcup_{1 \le j \le d}(\Delta + j\lambda)$.
2. Let $\rho \in R$ satisfy (C$_\rho$). Then $\operatorname{dist}(W_\rho, B) = \lambda'_\rho$, and the supremum is not attained. So $W_\rho$ is not in the completion of $B$, and $W_\rho \notin L$. If $\lambda \notin \mathbb{Q}\Gamma$, then (C$_\rho$) holds for every $\rho$, and moreover at every admissible $\Delta$, $\operatorname{dist}(W_\rho, L_\Delta) = \lambda'_\rho$, not attained, and $\lambda'_\rho \notin \Delta$.
3. Assume (GEN). Then for every $\rho \in R$, every $\lambda$ and every admissible $\Delta$, $\operatorname{dist}(W_\rho, L_\Delta) = \lambda'_\rho$, not attained.
4. Let $\rho$ satisfy the conclusion of part 2 or part 3 at $\Delta = \Gamma$. If $W_\rho$ is algebraic over $B$, then $L(W_\rho) \subseteq H$ is a proper immediate algebraic extension of $L$ that is not contained in the completion of $L$. So $L$ is not algebraically maximal, and regime (A) for $B$ is not empty. Equivalently, if $L$ is algebraically maximal, then every such $W_\rho$ is transcendental over $B$.

Status: a result of this project from the algmax research notes, checked by the referee report on them, after a repair, which we apply: the claim at every admissible $\Delta$ in part 2 is stated only for $\lambda \notin \mathbb{Q}\Gamma$. Not in Lean.

*Proof.* (1) Let $h_1 = 0, h_2, \dots, h_m$ be representatives of $\Delta/\Gamma$. As in the proof of Proposition 9.57.3, part 1, $B_\Delta = \sum_tBu^{h_t}$ and $K_\Delta = \sum_tK_0u^{h_t}$. Let $c = \sum_tb_tu^{h_t}$ with $b_t \in B$, and let $R_0$ be real. By Lemma 9.39.19, part 2, choose $P_t \in K_0[X]$ with $\nu(b_t - P_t(Y)) > R_0 - h_t$. Then $\sum_tu^{h_t}P_t(Y) \in K_\Delta[Y]$, and its distance to $c$ is larger than $R_0$. The proof of Lemma 9.39.20 uses only two facts on the coefficients of $P$: each has finitely many support points below every bound, and its support lies in the value group. Both hold for the elements of $K_\Delta$: such an element is a finite sum of elements $au^{h_t}$ with $a \in K_0$, Lemma 9.21.18 applies to each $a$, and the support lies in $\Delta$. So that proof gives the second claim, with $\Delta$ in place of $\Gamma$.

(2) The proof is that of Theorem 9.39.21, part 1, which never uses that there is only one class. The partial sums of $W_\rho$ lie in $K_0$, and their distances to $W_\rho$ increase to $\lambda'_\rho$. So $\operatorname{dist}(W_\rho, B) \ge \lambda'_\rho$. Suppose that $c \in B$ has $\nu(W_\rho - c) \ge \lambda'_\rho$. By Lemma 9.39.19, part 2, choose $P$ with $\nu(c - P(Y)) > \lambda'_\rho$. Then $W_\rho$ and $P(Y)$ agree below $\lambda'_\rho$, so the exponents of $W_\rho$ are support points of $P(Y)$, and $\lambda'_\rho$ is an accumulation point of the support of $P(Y)$. By Lemma 9.39.20, $\lambda'_\rho \in \Gamma + j\lambda$ for some $j \ge 1$. Then $\lambda - g_\rho \in p\Gamma + jp\lambda$, so $(1 - jp)\lambda \in g_\rho + p\Gamma$, against (C$_\rho$). So the distance is $\lambda'_\rho$ and not attained. A finite distance puts $W_\rho$ outside the completion of $B$, and $L$ lies in that completion by Lemma 3.57.1, so $W_\rho \notin L$.

If $\lambda \notin \mathbb{Q}\Gamma$, then $(1 - jp)\lambda \in g_\rho + p\Gamma \subseteq \mathbb{Q}\Gamma$ would give $\lambda \in \mathbb{Q}\Gamma$, since $1 - jp \ne 0$. So (C$_\rho$) holds. At an admissible $\Delta$, suppose that $d \in L_\Delta$ has $\nu(W_\rho - d) \ge \lambda'_\rho$. By Lemma 3.57.1 and part 1, there is $P \in K_\Delta[X]$ with $\nu(d - P(Y)) > \lambda'_\rho$. As above, $\lambda'_\rho \in \Delta + j\lambda$ for some $j \ge 1$, so $\lambda(1/p - j) \in \Delta + g_\rho/p \subseteq \mathbb{Q}\Gamma$. Since $1/p - j \ne 0$, this gives $\lambda \in \mathbb{Q}\Gamma$, which is false. Also $\lambda'_\rho \notin \mathbb{Q}\Gamma \supseteq \Delta$.

(3) The partial sums give $\operatorname{dist}(W_\rho, L_\Delta) \ge \lambda'_\rho$. Suppose that $d \in L_\Delta$ has $\nu(W_\rho - d) \ge \lambda'_\rho$. As in part 2, Lemma 3.57.1 and part 1 give $P \in K_\Delta[X]$ with $\nu(W_\rho - P(Y)) \ge \lambda'_\rho$. So the coefficient of $P(Y)$ at $(e_n - g_\rho)/p$, which is less than $\lambda'_\rho$, equals $c_n^{1/p}$ for every $n$ in $\rho$. As in the proof of Proposition 9.57.4, every Hahn coefficient of $P(Y)$ lies in $F_1[c_m : m > N_0]$. Each one is a finite sum, since the support of $Y$ is well ordered, and each exponent is reached by finitely many tuples. Taking $n > N_0$ in $\rho$ gives $c_n = f^p$ with $f \in F_1[c_m : m > N_0]$, the same contradiction.

(4) By hypothesis $W_\rho \notin L$, and the distance is finite. The completions of $B$ and $L$ agree by Lemma 3.57.1, so $W_\rho$ is not in the completion of $L$. The extension $L(W_\rho) \subseteq H$ is immediate, because $H$ has the value group $\Gamma$ and the residue field $k$. If $W_\rho$ is algebraic over $B$, the extension is proper, immediate and algebraic. Since $Y \in H$ is transcendental over $K_0$, Proposition 9.33.40, (3) implies (1), gives the last claim. $\square$

With one class, $W_\rho^p = u^{-g_\rho}(Y - Y_{\le n_0}) \in B$, so $W_\rho$ is algebraic, and part 4 is Theorem 9.39.21, parts 2 and 3. With $|R| \ge 2$, $W_\rho^p = u^{-g_\rho}Y_\rho$, where $Y_\rho$ is a partial sum of $Y$ and is not known to be a function of $Y$. So the algebraicity of $W_\rho$ is the open point.

**Theorem 9.57.15 (the inseparable half in $Y$-degree at most $1$).** Assume $\lambda \notin \mathbb{Q}\Gamma$ and $|R| \ge 2$, where $0 \in R$ is allowed. Let $\Delta$ be admissible. The elements $u^{\gamma_1}, \dots, u^{\gamma_r}, Y$ form a $p$-basis of $L_\Delta$. Let $c \in L_\Delta \setminus L_\Delta^p$ have $Y$-degree at most $1$ in this $p$-basis. Then there is $d \in L_\Delta$ with $\nu(c^{1/p} - d) \notin \Delta$. So $L_\Delta(c^{1/p})/L_\Delta$ is ramified, and it is not immediate.

Status: a result of this project from the algmax research notes, checked by the referee report on them. Not in Lean.

*Proof.* The $p$-basis. The field $B = k(u^{\gamma_1}, \dots, u^{\gamma_r}, Y)$ is purely transcendental over the perfect field $k$, so these generators form a $p$-basis of $B$. The field $L_\Delta$ is separable algebraic over $B$: $K_\Delta/K_0$ is a Kummer extension of degree prime to $p$, and a henselization is separable. So the generators form a $p$-basis of $L_\Delta$, as in Lemma 9.33.6, part 1. For $\tau \in \{0, \dots, p - 1\}^r$ put $g_\tau = \sum_i\tau_i\gamma_i$; these are the box representatives of the classes. The $Y$-degree of $c$ is at most $1$, so
$$c = \sum_\tau(a_\tau^p + b_\tau^pY)u^{g_\tau}, \qquad a_\tau, b_\tau \in L_\Delta.$$

Degree $0$. If all $b_\tau = 0$, then $x = c^{1/p} = \sum_\tau a_\tau u^{g_\tau/p}$, and some $a_\tau$ with $\tau \ne 0$ is not $0$, since $c \notin L_\Delta^p$. Take $d = a_0$. By Lemma 9.33.1, part 2, with $\Gamma$ in place of $\Gamma_0$, the values $g_\tau/p + \nu(a_\tau)$ lie in pairwise distinct cosets of $\Delta$, and none of them lies in $\Delta$ for $\tau \ne 0$. So $\nu(x - d) = \min_{\tau \ne 0}(g_\tau/p + \nu(a_\tau)) \notin \Delta$. This is Case 2 of the proof of Theorem 9.33.28, and it uses no hypothesis on the classes.

Degree $1$: the components. Assume that some $b_\tau \ne 0$. We have $Y^{1/p} = \sum_{\rho \in R}u^{g_\rho/p}W_\rho$. Write $g_\tau + g_\rho = g_\sigma + pe(\tau, \rho)$, where $\sigma$ is the class of $\tau + \rho$ and $e(\tau, \rho) \in \Gamma$. Then
$$x = c^{1/p} = \sum_\sigma u^{g_\sigma/p}x_\sigma, \qquad x_\sigma = a_\sigma + \sum_{\rho \in R}b_{\sigma - \rho}u^{e(\sigma - \rho, \rho)}W_\rho \in H_\Delta.$$

Degree $1$: the distances of the terms. For $b_\tau \ne 0$ put $N_\tau = \nu(b_\tau) + g_\tau/p$. By Proposition 9.57.14, part 2, and Lemma 9.21.8, part 2, the term of $\rho$ in $x_\sigma$, with $\tau = \sigma - \rho$, has the distance
$$D_{\sigma,\rho} = \nu(b_\tau) + e(\tau, \rho) + \lambda'_\rho = N_\tau - \frac{g_\sigma}{p} + \frac{\lambda}{p}$$
to $L_\Delta$, and this distance is not attained. Modulo $\Delta$, $D_{\sigma,\rho} \equiv (g_\tau - g_\sigma + \lambda)/p$. For a fixed $\sigma$ these lie in pairwise distinct cosets as $\tau$ varies, by Lemma 9.33.1, part 2. In particular the $D_{\sigma,\rho}$ for a fixed $\sigma$ are pairwise distinct.

Degree $1$: a sum rule. Let $w_1, \dots, w_s \in H_\Delta$ have the distances $D_1, \dots, D_s$ to $L_\Delta$, none attained, with a unique minimum $D_1$, and let $a \in L_\Delta$. Then $\operatorname{dist}(a + \sum_iw_i, L_\Delta) = D_1$, and it is not attained. Indeed, the distance of $a + \sum_{i \ge 2}w_i$ is at least $\min_{i \ge 2}D_i > D_1$, so Lemma 9.21.8, part 1, gives the value $D_1$. If some $d$ had $\nu(a + \sum_iw_i - d) \ge D_1$, choose $d_i \in L_\Delta$ with $\nu(w_i - d_i) > D_1$ for $i \ge 2$. Then $\nu(w_1 - (d - a - \sum_{i \ge 2}d_i)) \ge D_1$, against the non-attainment for $w_1$. So for each $\sigma$ with some $b_{\sigma - \rho} \ne 0$, $\rho \in R$,
$$\operatorname{dist}(x_\sigma, L_\Delta) = \kappa_\sigma - \frac{g_\sigma}{p} + \frac{\lambda}{p}, \qquad \kappa_\sigma = \min\{N_{\sigma - \rho} : \rho \in R,\ b_{\sigma - \rho} \ne 0\},$$
and it is not attained. In particular $x_\sigma \notin L_\Delta$, and $\nu(x_\sigma) < \kappa_\sigma - g_\sigma/p + \lambda/p$, since $0 \in L_\Delta$.

Degree $1$: the choice of $d$. Let $\tau^*$ minimize $N_\tau$ over the $\tau$ with $b_\tau \ne 0$. The minimizer is unique, since the $N_\tau$ lie in the distinct cosets $g_\tau/p + \Delta$. Put $\kappa = N_{\tau^*}$. Since $|R| \ge 2$ and at most one $\rho$ has $\tau^* + \rho = 0$, we can choose $\rho \in R$ with $\sigma_1 = \tau^* + \rho \ne 0$. Then $\kappa_{\sigma_1} = \kappa$, so $g_{\sigma_1}/p + \nu(x_{\sigma_1}) < \kappa + \lambda/p$. Let
$$m = \min\{g_\sigma/p + \nu(x_\sigma) : \sigma \ne 0,\ x_\sigma \ne 0\}.$$
The values $\nu(x_\sigma)$ lie in $\Delta$, so these numbers lie in distinct cosets of $\Delta$, none equal to $\Delta$. So the minimum is unique, $m \notin \Delta$, and $m < \kappa + \lambda/p$. For the component $x_0$, either no $b_{-\rho}$ is nonzero and $x_0 = a_0 \in L_\Delta$, or $\operatorname{dist}(x_0, L_\Delta) = \kappa_0 + \lambda/p \ge \kappa + \lambda/p > m$. In both cases there is $d \in L_\Delta$ with $\nu(x_0 - d) > m$. Then
$$x - d = (x_0 - d) + \sum_{\sigma \ne 0}u^{g_\sigma/p}x_\sigma$$
has the value $m \notin \Delta$. Since $\Delta$ is the value group of $L_\Delta$, the extension $L_\Delta(x)/L_\Delta$ is ramified. $\square$

The hypothesis $|R| \ge 2$ is needed. With one class, the element $c = u^{-g}(Y - Y_{\le n_0}) = Z^p$ of Theorem 9.39.21 has $Y$-degree $1$, and $L(Z)/L$ is immediate by Theorem 9.39.21, part 2. In the proof, the step that fails is the choice of $\sigma_1$: with one class $\rho$, the class $\tau^* + \rho$ can be $0$.

### What stays open

1. The Artin-Schreier half for E4, E6 and E7 with special coefficients, for example $c_n = 1$: does $\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$ hold at every admissible $\Delta$? By Proposition 9.41.14 and Corollary 9.41.5, part 1, this is the same as $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ at every $\Delta$, up to the direction noted there. Remark 9.57.13 reduces it to two questions: whether the cancellation of the smallest configuration can be realized by some $c \in K_\Delta[Y]$, and whether a minimizer with $|h_0| \le \mu/2$ can occur when $M$ is large and $\mu \in (\delta_{M+1}, 2\delta_{M+1})$.
2. Is there a base with $R = \{0, \rho_1\}$ and $D(W_0) > 0$? By Proposition 9.57.4 it needs special coefficients, and by Proposition 9.57.3 it would have an inseparable defect. One natural attempt fails: if $Y = W^p + W$ with $W$ a series in one class $\rho_1 \ne 0$ whose exponents satisfy $\delta_m > p\delta_{m+1}$, then $W_0 = W$, and the valued automorphism $W \mapsto W + \omega'$ with $\omega'^{p-1} = -1$ gives $D(W_0) = 0$, as in the proof of Theorem 9.57.7, part 2. The mixed base of Remark 9.57.9, item 2, is a test case.
3. Algebraic maximality at irrational breadth with $\lambda \notin \mathbb{Q}\Gamma$ and $|R| \ge 2$. The open parts are the inseparable half in $Y$-degree at least $2$, where the proof of Theorem 9.41.4 is written for $\delta_n \to 0$ under (H0); the Artin-Schreier half, where no analogue of the loop of Proposition 9.33.11 is known for $\lambda \ne 0$; and whether each $W_\rho$ is transcendental over $B$, which is necessary by Proposition 9.57.14, part 4.
4. For the bases of Theorem 9.57.7: the cell of $F^\flat$ for the members of regime (A), and whether $L$ has an infinite immediate separable algebraic extension. Theorem 9.61.13, part 2, puts the members $\mu A + x'$ with $x' \in \hat K_0$ in cell 3; for the members with $\tau = 2$ the cell stays open (Section 9.61, What stays open, item 2). By Theorem 9.53.5 the second question is FIN at $B$ for all data over $B$.
5. Which coefficient families outside (GEN) give an algebraically maximal $L$ when $0 \in R$, or when (H1') or (SEP) fails. Theorem 9.57.7 shows that some do not.

### Exercises

1. Show that (GEN) fails for every family when $k = \overline{\mathbb{F}}_p$, and that it survives the removal of finitely many terms of $Y$. *Hint:* every element of $\overline{\mathbb{F}}_p$ is algebraic over $\mathbb{F}_p$.
2. Show that $s_R \le p$, that (H0) is the same as $s_R \ge 2$, and that (H1') is the same as $s_R = p$. *Hint:* $p\rho = 0$ in $\Gamma_0/p\Gamma_0$.
3. In Step 3 of the proof of Theorem 9.57.2, let $p = 3$ and $i = 5$. Write down the target monomial $T$, and count the tuples that give it at $j = 0$. *Hint:* $5 = 2 + 1 \cdot 3$, so $i_0 = 2$, $i_1 = 1$, and the count is $2! \cdot 1! = 2$.
4. In Theorem 9.57.7, show that $pe_k \ne e_j$ for all $k$ and $j$. *Hint:* for $j \le k - 1$, $e_j \ge e_{k-1} > pe_k$; for $j \ge k$, $e_j \le e_k < pe_k$.
5. For E7, compute $\beta^2$, $\beta^3$ and $\beta^4$, and check the classes in Example 9.57.8, part 2. *Hint:* $\beta^2 = 17 - 12\sqrt2$ and $\beta^3 = 99 - 70\sqrt2$.
6. Show that for $p = 3$ the integers $i \ge 1$ with $i \le 2N(i)$ are $1$, $2$, $4$, $5$ and $8$. *Hint:* use the formula for $i - 2N(i)$ in the proof of Corollary 9.57.12.
7. Show that the automorphism $W \mapsto W + \omega'$ of What stays open, item 2, preserves $\nu$ and fixes $Y = W^p + W$. *Hint:* $\omega'^p + \omega' = \omega'(\omega'^{p-1} + 1)$, and repeat Step (a) of the proof of Theorem 9.57.7, part 2.
8. Explain why the proof of Theorem 9.57.15 fails when $|R| = 1$, and where Theorem 9.39.21 shows that the conclusion fails. *Hint:* with $R = \{\rho\}$ and $\tau^* = -\rho$, every term of $x$ lies in the component $x_0$.

### What this section does not prove

1. It does not prove that (O2) is empty, and it does not find a field of (O2). Target T5 stays open.
2. It does not prove the Artin-Schreier half for E4, E6 and E7 with special coefficients, such as $c_n = 1$. It settles only the five values of $i$ of Corollary 9.57.12 for them.
3. It does not decide whether a base with $R = \{0, \rho_1\}$ and $D(W_0) > 0$ exists, and it does not compute $D(W_0)$ for the mixed bases of Remark 9.57.9.
4. It does not prove algebraic maximality for bases of irrational breadth with several classes. It proves only the inseparable half in $Y$-degree at most $1$, and the distances of the $W_\rho$.
5. It does not decide FIN at the bases of Theorem 9.57.7, or the cell of $F^\flat$ for their members of regime (A).
6. It says nothing for coefficients that are algebraic over $\mathbb{F}_p$, where (GEN) fails.

### The next step

The bases of Theorem 9.57.7 show that the case $\lambda = 0$ of the question on the base cannot be closed by algebraic maximality alone. One needs either that no field of (O2) has such a base, or the cell of $F^\flat$ for their members of regime (A). The coefficients of the base that Theorem 9.37.7 produces from a field of (O2) come from the field, so (GEN) is not automatic there. Three steps are in order. First, decide the smallest open configuration of Remark 9.57.13 for E7 with $c_n = 1$. Second, compute $D(W_0)$ for the mixed base of Remark 9.57.9, item 2. Third, decide whether the $W_\rho$ of Part E are transcendental over $B$ under (GEN).

### Status

- Definition 9.57.1, Theorems 9.57.2, 9.57.7 and 9.57.15, Propositions 9.57.3, 9.57.4 and 9.57.14, Corollaries 9.57.5, 9.57.6 and 9.57.12, Lemmas 9.57.10 and 9.57.11, Example 9.57.8 and Remarks 9.57.9 and 9.57.13 are results of this project from the algmax research notes. The referee report on those notes checked them, and it found one wrong claim in the notes, which this section corrects.
- The section applies every repair of the report: the hypothesis on the $e_k$ in Theorem 9.57.7, part 5, with the other cases in Remark 9.57.9; the condition $|R| \ge 2$ in Corollary 9.57.5, part 3, and the transcendence degree in Theorem 9.57.2 and Corollary 9.57.5; the proof of Corollary 9.57.5, part 1, through Proposition 9.41.14; the citation of Lemma 9.41.1, part 7, in Proposition 9.57.3; the role of (H0) in Lemma 9.57.10; the citations of Lemma 9.44.15, Theorem 9.44.16 and Proposition 9.44.17; and the scope of the claim at every $\Delta$ in Proposition 9.57.14, part 2.
- Left out: the heuristic remarks of the notes (a positive answer to item 3 of What stays open under (GEN), the decidability of the second question of item 1, and the use of the bases of Theorem 9.57.7 as test bases for the cell question), a second attempt on item 2 that the report could not check, and a claim on E4 at the level $2$ that rests only on a script. The notes include a script that recomputes the relations and the classes for E4, E6 and E7. The report checks the same arithmetic by hand, and no proof rests on the script.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea for the generic case and one for the special case. For the generic case, the coefficients of the test $S_{g'}$ are polynomials in the variables $c_n$ over a perfect field, and the main term is a monomial that no other candidate can produce. So the weight inequality, which Section 9.33 needs to keep the other candidates away, is not needed. For the special case, a series $\varphi(A)$ with $A$ far from $L$ is the simplest Artin-Schreier defect. The valued automorphism $A \mapsto A + 1$ of Lemma 9.33.47 keeps $A$ far from $L$, because it fixes $Y$.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: finite extensions of henselian fields are henselian, in Proposition 9.57.3, and the immediacy of henselizations.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the algebraic closedness of $\mathbb{M}$, and Kaplansky's lemma for pseudo Cauchy sequences of transcendental type, through Lemma 3.58.3, in Theorem 9.57.7.
