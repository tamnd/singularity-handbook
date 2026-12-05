---
title: "Polynomial and pole candidates for a defect over the Test 2 base"
nodes: []
sources: [Kap42, Kuh10, Kuh10b, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Polynomial and pole candidates for a defect over the Test 2 base

Section 9.21 reduces Question 9.20.33 to Question 9.21.28: is $L = h(k(u_1, u_2, w))$ relatively algebraically closed in the Hahn field $H = k((u^{\Gamma_0}))$? This section continues that work. It writes the question as a statement about the elements of $B = k(u_1, u_2, w)$ alone, and it tests the natural candidates in $B$: polynomials in $w$ and poles in $w$. It does not decide the question.

We prove these main facts. First, the subseries of $w$ along the residue classes modulo $N$ are algebraically independent over $k(u_1, u_2)$ for every $N$ (Theorem 9.22.3). This gives an independent proof of Theorem 9.21.26, which is the case $N = 2$. Second, every series $\sum_nu^{-\delta_n}$ with $\delta_n \in \Gamma_0$ decreasing to $0$ gives an independent Artin-Schreier defect over the field that its Artin-Schreier image generates (Proposition 9.22.5). So the shape of the negative part of $w$ can carry a defect. Third, $L$ is algebraically maximal if and only if $\varphi(H_\Gamma) \cap B_\Gamma = \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$ for each group $\Gamma$ of odd index (Proposition 9.22.7). Fourth, with $Y = u_1^{-1}w$ and the tails $\Psi_M$ of $Y$, a generic point lemma for expansions $c = \sum_kc_{[k]}\Psi_M^k$ (Lemma 9.22.14) decides all chains $r_0 + \sum_a\rho_aY^{2^ak'}$, so all monomials and all quadratics in $Y$ (Theorem 9.22.17 and Corollary 9.22.18), all nondegenerate polynomials (Proposition 9.22.20), and all pole chains $r + \sum_sa_s/(Y + b)^{2^se'}$ (Theorem 9.22.23). None of them gives a defect. Fifth, every element of $B$ has such expansions (Proposition 9.22.25), and a reduction loop leaves one case open, the window case (Theorem 9.22.27 and Proposition 9.22.28).

The section ends with the difference structure that the automorphism $\psi$ puts on the space of defects, with a conjecture for all polynomials in $Y$, with a question that would close the window for polynomials, and with a remark on the place of this question in the proof of Target T5.

The tools are Hahn series and the Frobenius map, the root formula of Lemmas 9.21.1 and 9.21.2, the additive Ostrowski lemma 9.21.25, Kaplansky's lemma in the form of Lemma 3.58.3, a norm estimate in $\mathbb{Z}[\sqrt2]$, a $2$-adic estimate of binary weights, and Lucas's theorem on binomial coefficients modulo $2$. Each statement that uses a result from outside the handbook says so.

### Setting

We keep the setting of Section 9.21. So $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, $k$ is an algebraically closed field of characteristic $2$, $H = k((u^{\Gamma_0}))$, $\mathbb{M} = k((u^G))$, $u_1 = u^1$, $u_2 = u^{\sqrt2}$ and $K_0 = k(u_1, u_2)$. We keep $\lambda = \sqrt2 - 1$, $w = \sum_{n \ge 1}u^{1 - \lambda^n}$, $B = K_0(w)$ and $L = h(B)$, and $\varphi(X) = X^2 + X$. The automorphism $\psi$ of $H$ maps $u^g$ to $u^{\lambda g}$ (Remark 9.21.22). For $c \in H_\Gamma$, $c_e$ is the coefficient of $u^e$, $c_-$ is the sum of the terms with negative exponents, and $S_g(c)$ is the sum of Lemma 9.21.2, for $g \in \Gamma$ with $g < 0$ and $g \notin 2\Gamma$. It depends only on $c_-$.

As in Section 9.21 we put, for $n \in \mathbb{Z}$,
$$e_n = u^{-\lambda^n} \in K_0, \qquad Y = u_1^{-1}w = \sum_{n \ge 1}e_n, \qquad Y_{\le N} = \sum_{n = 1}^Ne_n, \qquad \Psi_N = Y - Y_{\le N} = \sum_{n > N}e_n.$$
So $\nu(e_n) = -\lambda^n$, $\nu(\Psi_N) = -\lambda^{N+1}$, $Y_{\le 0} = 0$, and $B = K_0(Y) = K_0(\Psi_N)$ for every $N \ge 0$. Since $\psi(e_n) = e_{n+1}$, we have $\psi(Y) = Y + e_1$ and $\psi^N(Y) = \Psi_N$ in characteristic $2$. We write $\sigma_N = \psi^N$.

Groups of odd index. As in Section 9.21, $\Gamma$ is a subgroup of $G$ with $\Gamma_0 \subseteq \Gamma$ and $d = [\Gamma : \Gamma_0]$ finite and odd, and $H_\Gamma$, $K_\Gamma$, $B_\Gamma = K_\Gamma(w) = K_\Gamma(Y)$ and $L_\Gamma = h(B_\Gamma)$ are as there. Then $d\Gamma \subseteq \Gamma_0$, so $\Gamma \subseteq \frac1d\Gamma_0$, and $2\Gamma \cap \Gamma_0 = 2\Gamma_0$ (Lemma 9.21.5, part 1). In particular $\Gamma/2\Gamma$ has the four classes of $0$, $1$, $\sqrt2$ and $1 + \sqrt2$. We call the three classes other than $2\Gamma$ the odd classes. We write $\mathcal F_\Gamma$ for the set of finite sums of terms $au^g$ with $a \in k$, $g \in \Gamma$ and $g < 0$, and we put
$$D_\Gamma = (\varphi(H_\Gamma) \cap B_\Gamma)/(\varphi(B_\Gamma) + \mathcal O_{B_\Gamma}),$$
where $\mathcal O_F$ is the valuation ring of $F$.

The powers of $\lambda$ modulo $2$. Write $\lambda^n = A_n + B_n\sqrt2$. By the setting of Section 9.21, $A_n$ is odd and $B_n \equiv n \pmod 2$. So
$$\lambda^n \equiv 1 + n\sqrt2 \pmod{2\Gamma_0}.$$
In particular $\lambda^n \notin 2\Gamma$, and $\lambda^n$ and $\lambda^{n+1}$ lie in two classes modulo $2\Gamma$ that differ by the class of $\sqrt2$. The relation $\lambda^2 = 1 - 2\lambda$ gives $\lambda^n = \lambda^{n+2} + 2\lambda^{n+1}$ (Remark 9.21.21).

We use these facts.

- (F1) The element $w$ is transcendental over $K_0$, and each field between $K_\Gamma$ and $H_\Gamma$ has value group $\Gamma$ and residue field $k$ (Lemma 9.20.2 and the setting of Section 9.21).
- (F2) The field $H_\Gamma$ is henselian, $L_\Gamma \subseteq H_\Gamma$, and $L_\Gamma$ lies in the closure of $B_\Gamma$ (Lemma 3.57.1, parts 1 and 3).
- (F3) Each element of $K_\Gamma$, of the closure of $K_\Gamma$ and of $h(K_\Gamma)$ has only finitely many support points below each real bound. For $K_\Gamma$ this is the proof of Lemma 9.21.18 with a basis $g_1, g_2$ of $\Gamma$ in place of $1, \sqrt2$. An element of the closure agrees below each bound with an element of $K_\Gamma$, and $h(K_\Gamma)$ lies in the closure.
- (F4) The sequence $(Y_{\le N})_{N \ge 1}$ is a pCs in $K_\Gamma$ with the limit $Y$ and $\gamma_N = \nu(Y - Y_{\le N}) = -\lambda^{N+1}$. It has no limit in $h(K_\Gamma)$, and it is of transcendental type over $h(K_\Gamma)$, so over $K_\Gamma$. Indeed, a limit $b \in h(K_\Gamma)$ would give $\nu(Y - b) \ge 0$, so $b_- = Y$ would have infinitely many support points below $0$, against (F3). The valuation of $K_\Gamma$ is the monomial valuation with the values $g_1, g_2$, which are linearly independent over $\mathbb{Q}$, so Volume 5, Corollary 4.5.6, shows that a pCs in $h(K_\Gamma)$ with no limit there is of transcendental type, as in the proof of Proposition 3.58.9, part 2.

Convention. Every result of this section holds for every $\Gamma$ of odd index, with the same proof. The proofs use only (F1) to (F4), the fact that $\lambda^n \in \Gamma_0$, and the identity $2\Gamma \cap \Gamma_0 = 2\Gamma_0$. Where a statement names only $K_0$, $B$ or $L$, it holds in the same way for $K_\Gamma$, $B_\Gamma$ and $L_\Gamma$, with $u^{g_1}$ and $u^{g_2}$ in place of $u_1$ and $u_2$.

We use these results of other sections by number.

- Lemma 3.57.1, Lemma 3.58.3, Proposition 3.58.9, Proposition 3.23.20, and Volume 5, Corollary 4.5.6.
- Remark 9.19.1, Corollary 9.19.6 and Remark 9.19.16.
- Lemma 9.20.2, Remark 9.20.26 and Question 9.20.33.
- Lemmas 9.21.1, 9.21.2, 9.21.5, 9.21.17, 9.21.18, 9.21.24 and 9.21.25, Proposition 9.21.14, Theorem 9.21.16, Remarks 9.21.21 and 9.21.22, Theorem 9.21.26, Question 9.21.28, and Exercise 9 of Section 9.21.

### Subseries along residue classes

Fix $N \ge 1$. For $r = 1, \dots, N$ put
$$Z_r = \sum_{n \ge 1,\ n \equiv r \ (N)}e_n.$$
Then $Y = Z_1 + \cdots + Z_N$, and in characteristic $2$
$$\sigma_N(Z_r) = Z_r + e_r, \qquad \sigma_N^{-1}(Z_r) = Z_r + e_{r-N},$$
with $e_r, e_{r-N} \in K_0$. For $N = 2$ the series $Z_2$ and $Z_1$ are the series $Y_1 = u_1^{-1}W_e$ and $Y_2 = u_1^{-1}W_o$ of Section 9.21.

**Lemma 9.22.1 (the fixed field of a power of $\psi$).** For every $m \ge 1$ the fixed field of $\psi^m$ in $H$, and in $H_\Gamma$, is $k$.

Status: elementary. It comes from the round 17 research notes. For $m \le 2$ it is Lemma 9.21.24.

This statement is not in Lean.

*Proof.* Let $x = \sum_ga_gu^g$ with $\psi^m(x) = x$. Comparing coefficients gives $a_{\lambda^mg} = a_g$ for each $g$. If $a_g \ne 0$ for some $g > 0$, the points $\lambda^{mt}g$ with $t \ge 1$ lie in $\operatorname{supp}(x)$ and form a strictly decreasing sequence. If $g < 0$, the points $\lambda^{-mt}g$ do the same. Both contradict the well-ordering of the support. So $\operatorname{supp}(x) \subseteq \{0\}$ and $x \in k$. $\square$

**Lemma 9.22.2 (additive solutions of the difference equation).** Let $1 \le m \le N$, and assume that $Z_1, \dots, Z_m$ are algebraically independent over $K_0$. Put $F_m = K_0(Z_1, \dots, Z_m)$. If $Z \in F_m$ satisfies $\sigma_N(Z) - Z = a$ with $a \in K_0$, then
$$Z = b_0 + \sum_{r = 1}^mA_r(Z_r)$$
with $b_0 \in K_0$ and additive polynomials $A_1, \dots, A_m \in k[X]$, some of which may be zero.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The coefficient of $X^\beta$ in the proof is a sum over $\alpha \ge \beta$, with the term $\alpha = \beta$ included. The research notes sum over $\alpha > \beta$, and this is the repair that the referee report asks for. The conclusion does not change. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Write $X = (X_1, \dots, X_m)$ and $\mathbf Z = (Z_1, \dots, Z_m)$. Since the $Z_r$ are algebraically independent, $F_m$ is isomorphic to $K_0(X)$, and $Z = P(\mathbf Z)/Q(\mathbf Z)$ with unique coprime $P, Q \in K_0[X]$ such that the leading coefficient of $Q$ is $1$ for a fixed graded monomial order. Let $\tilde\sigma$ be the ring automorphism of $K_0[X]$ that acts by $\sigma_N$ on the coefficients and maps $X_r$ to $X_r + e_r$. It keeps the leading monomials for a graded order, so the leading coefficient of $\tilde\sigma(Q)$ is $1$. Since $\sigma_N(Z_r) = Z_r + e_r$, we get $\sigma_N(Z) = \tilde\sigma(P)(\mathbf Z)/\tilde\sigma(Q)(\mathbf Z)$. Also $\sigma_N(Z) = Z + a = (P + aQ)(\mathbf Z)/Q(\mathbf Z)$. Both quotients are in lowest terms, so by uniqueness $\tilde\sigma(Q) = Q$ and $\tilde\sigma(P) = P + aQ$.

Put $\tilde Q(X) = Q(X + \mathbf Z) \in H[X]$, and let $\tilde Q^\sigma$ be the polynomial obtained by applying $\sigma_N$ to the coefficients. Then $\tilde Q^\sigma(X) = \tilde\sigma(Q)(X + \mathbf Z) = \tilde Q(X)$. So the coefficients of $\tilde Q$ lie in $k$ by Lemma 9.22.1. If $Q$ is not constant, then $\tilde Q$ is a nonconstant polynomial over the algebraically closed field $k$, so it has a zero $\kappa \in k^m$. Then $Q(X + \kappa)$ is a nonzero polynomial over $K_0$ that vanishes at $\mathbf Z$, against the independence. So $Q = 1$, and $\tilde\sigma(P) = P + a$.

Put $\tilde P(X) = P(X + \mathbf Z)$. Then $\tilde P^\sigma = \tilde P + a$, so the coefficients of $\tilde P$ at the nonconstant monomials are fixed by $\sigma_N$ and lie in $k$. So $\tilde P = A + z_0$ with $A = \sum_\alpha a_\alpha X^\alpha \in k[X]$, $A(0) = 0$ and $z_0 = \tilde P(0) = P(\mathbf Z) = Z$. In characteristic $2$ this gives
$$P(X) - P(0) = A(X + \mathbf Z) - A(\mathbf Z) \in K_0[X].$$
For $\beta \ne 0$ the coefficient of $X^\beta$ on the right is
$$\sum_{\alpha \ge \beta}a_\alpha\binom\alpha\beta\mathbf Z^{\alpha - \beta},$$
where $\alpha \ge \beta$ is meant componentwise and $\binom\alpha\beta = \prod_r\binom{\alpha_r}{\beta_r}$. This is an element of $k[\mathbf Z]$ that lies in $K_0$. Since $\mathbf Z$ is algebraically independent over $K_0$ and distinct $\alpha$ give distinct $\alpha - \beta$, the element is constant, so $a_\alpha\binom\alpha\beta = 0$ in $k$ for each $\alpha > \beta$. Let $a_\alpha \ne 0$. If $\alpha$ has two nonzero components, take for $\beta$ the vector that agrees with $\alpha$ in one nonzero component and is $0$ elsewhere. Then $0 \ne \beta < \alpha$ and $\binom\alpha\beta = 1$, which is impossible. So $\alpha = \alpha_r\epsilon_r$ for a unit vector $\epsilon_r$. If $\alpha_r$ is not a power of $2$, let $2^t$ be the largest power of $2$ below $\alpha_r$, and take $\beta = 2^t\epsilon_r$. Then $\binom{\alpha_r}{2^t}$ is odd by Lucas's theorem, which is impossible. So $A = \sum_rA_r(X_r)$ with additive $A_r \in k[X]$. Finally, at $X = \mathbf Z$ the displayed identity gives $Z - P(0) = A(2\mathbf Z) - A(\mathbf Z) = A(\mathbf Z)$ in characteristic $2$, so $Z = P(0) + \sum_rA_r(Z_r)$ with $b_0 = P(0) \in K_0$. $\square$

**Theorem 9.22.3 (subseries along residue classes are algebraically independent).** Let $k$ be an algebraically closed field of characteristic $2$ and $N \ge 1$. Then $Z_1, \dots, Z_N$ are algebraically independent over $K_0$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The research notes proved the case $N = 2$ before they read the proof of Theorem 9.21.26 in the round 16 referee report, so this is the independent check of Theorem 9.21.26 that the round 16 report asks for. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We show by induction on $m = 0, 1, \dots, N$ that $Z_1, \dots, Z_m$ are algebraically independent over $K_0$. The case $m = 0$ is empty. Let $m \ge 1$, put $F_{m-1} = K_0(Z_1, \dots, Z_{m-1})$, and assume that $Z_m$ is algebraic over $F_{m-1}$. The field $F_{m-1}$ is stable under $\sigma_N$ and $\sigma_N^{-1}$, because $\sigma_N(K_0) = K_0$ (Remark 9.21.22) and by the formulas for $\sigma_N^{\pm1}(Z_r)$. The fixed field of $\sigma_N$ is $k$ (Lemma 9.22.1). Lemma 9.21.25 with $\rho = \sigma_N$, $F = F_{m-1}$, $y = Z_m$ and $\rho(y) - y = e_m$ gives a monic additive polynomial $A = \sum_jc_jX^{2^j} \in k[X]$ with $Z := A(Z_m) \in F_{m-1}$. Let $2^J$ be its degree, so $c_J = 1$. Since $A$ is additive with coefficients in $k$, $\sigma_N(Z) - Z = A(e_m) \in K_0$. If $m = 1$, then $Z \in K_0$. If $m \ge 2$, Lemma 9.22.2 gives $Z = b_0 + \sum_{r < m}A_r(Z_r)$. In both cases
$$A(Z_m) + \sum_{r < m}A_r(Z_r) = b_0 \in K_0,$$
with $A_r = 0$ if $m = 1$. By the Frobenius rule for Hahn series, $A_r(Z_r) = \sum_jc_{r,j}\sum_{n \equiv r}u^{-2^j\lambda^n}$ for $A_r = \sum_jc_{r,j}X^{2^j}$, and the same holds for $A(Z_m)$. The map $(j, n) \mapsto 2^j\lambda^n$ is injective (Exercise 9 of Section 9.21), so no two of these terms have the same exponent. So the coefficient of the left side at $-2^J\lambda^n$ is $c_J = 1$ for each $n \ge 1$ with $n \equiv m \pmod N$. These are infinitely many support points in $(-2^J, 0)$, against Lemma 9.21.18. So $Z_m$ is transcendental over $F_{m-1}$. $\square$

**Remark 9.22.4 (subseries of $w$).**

1. For $N = 1$, Theorem 9.22.3 says that $Y$, so $w$, is transcendental over $K_0$, which is (F1). For $N = 2$ it is Theorem 9.21.26.
2. Let $R \subseteq \{1, \dots, N\}$ be nonempty and different from $\{1, \dots, N\}$. The linear forms $\sum_{r \in R}X_r$ and $X_1 + \cdots + X_N$ over $\mathbb{F}_2$ are linearly independent, so they extend to a basis of the linear forms, and Theorem 9.22.3 shows that $\sum_{r \in R}Z_r$ and $Y$ are algebraically independent over $K_0$. So $\sum_{r \in R}Z_r$ is transcendental over $B = K_0(Y)$.
3. In particular, a subseries of $w$ along an arithmetic progression of difference $N \ge 2$ is transcendental over $B$. It differs from $u_1Z_r$ for one $r$ by finitely many terms in $K_0$. For difference $1$ the subseries is a tail $u_1\Psi_n$ of $w$, and it lies in $B$. So no subseries of $w$ along a progression of difference at least $2$ can serve as the element $b$ of Theorem 9.21.16, item 5.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. Part 3 holds for progressions of difference at least $2$, and not for difference $1$. This is the wording repair that the referee report asks for. The proof in this section has not had an outside reading.

This statement is not in Lean.

### An independent defect of the same shape

The negative part of $Y$ is a series $\sum_nu^{-\delta_n}$ with exponents that increase to $0$. The next proposition shows that this shape does carry an independent defect, over a smaller field.

**Proposition 9.22.5 (independent defects of the same shape).** Let $\delta_n \in \Gamma_0$ with $\delta_n > 0$, strictly decreasing to $0$, and put $y_* = \sum_{n \ge 1}u^{-\delta_n} \in H$ and $E = K_0(\varphi(y_*))$. Then $y_*$ is transcendental over $K_0$, $\operatorname{dist}(y_*, K_0) = 0$, and $h(E)(y_*)/h(E)$ is an immediate Artin-Schreier extension of degree $2$ with defect $2$ and with $\operatorname{dist}(y_*, h(E)) = 0$. So it is an independent Artin-Schreier defect extension. This holds for $y_* = Y$, with $\delta_n = \lambda^n$, and for $\delta_n = \lambda^{2^n}$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it, with each hypothesis of Proposition 3.23.20. It replaces the heuristic of the round 16 research notes that Section 9.21 does not include. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The partial sums $d_n = \sum_{i \le n}u^{-\delta_i}$ lie in $K_0$, and $\nu(y_* - d_n) = -\delta_{n+1}$, which increases to $0$. For $m > n$ also $\nu(d_m - d_n) = -\delta_{n+1}$, so $(d_n)$ is a pCs with the limit $y_*$. Let $z$ be in the closure of $K_0$. By (F3), $z_-$ has finite support, while $y_* = (y_*)_-$ has infinite support. If $\nu(y_* - z) \ge 0$, then $(y_*)_- = z_-$, which is false. So $\nu(y_* - z) < 0$, and $\operatorname{dist}(y_*, K_0) = 0$. A limit $z \in h(K_0)$ of $(d_n)$ would give $\nu(y_* - z) \ge -\delta_{n+1}$ for all $n$, so $\nu(y_* - z) \ge 0$. Since $h(K_0)$ lies in the closure of $K_0$, this is impossible.

(2) By Volume 5, Corollary 4.5.6, as in (F4), the pCs $(d_n)$ is of transcendental type over $h(K_0)$, so over $K_0$. By Lemma 3.58.3, part 3, $y_*$ is transcendental over $K_0$.

(3) Apply Proposition 3.23.20 with the base $K_0$, the element $\vartheta = y_*$, $\varphi = X^2 - X$ and $\delta = 0$. Its hypotheses hold: $K_0$ has rank $1$, $y_*$ lies in $H$, which is immediate over $K_0$ by (F1), $y_*$ is transcendental, and $(d_n)$ is a cofinal pCs of transcendental type with $\delta = \operatorname{dist}(y_*, K_0) = 0$. So $\nu(y_* - c) < 0$ for each $c \in E$, and $\operatorname{dist}(y_*, E) = 0$. Since $E$ has rank $1$, $h(E)$ lies in the closure of $E$. If $\nu(y_* - b) \ge 0$ for some $b \in h(E)$, choose $c \in E$ with $\nu(b - c) > 0$. Then $\nu(y_* - c) \ge 0$, which is false. So $\nu(y_* - b) < 0$ for each $b \in h(E)$, $y_* \notin h(E)$, and $\operatorname{dist}(y_*, h(E)) = 0$. The element $y_*$ is a root of $X^2 + X - \varphi(y_*)$, so $[h(E)(y_*) : h(E)] = 2$. The extension lies in $H$, so it is immediate by (F1), and since $h(E)$ is henselian its defect is $2$. Its distance is $0$, so it is independent, in the sense of Proposition 9.21.13. $\square$

**Remark 9.22.6 (why this says nothing about $L$ yet).** For $y_* = Y$ the element $Y$ lies in $L$, so $\varphi(Y)$ gives nothing over $L$. A defect over $L$ needs an element $c \in L$ that is not in $\varphi(L)$ but lies in $\varphi(H)$. The next part describes these elements.

Status: elementary. It comes from the round 17 research notes.

This statement is not in Lean.

### The target as a statement about $B$

**Proposition 9.22.7 (reduction to $B$).** Let $\Gamma$ be of odd index.

1. $(L_\Gamma)_- = (B_\Gamma)_-$, where $F_-$ is the set of the negative parts of the elements of $F$, and $(K_\Gamma)_- = \mathcal F_\Gamma$.
2. $(x^2)_- = (x_-)^2$ and $\varphi(x)_- = \varphi(x_-)$ for each $x \in H_\Gamma$.
3. $\varphi(\mathcal O_{L_\Gamma}) = \mathcal O_{L_\Gamma}$, and $\varphi(L_\Gamma) \cap B_\Gamma = \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$.
4. For $c \in H_\Gamma$: $c \in \varphi(H_\Gamma)$ if and only if $S_g(c) = 0$ for each $g \in \Gamma$ with $g < 0$ and $g \notin 2\Gamma$.
5. $L_\Gamma$ has an immediate Artin-Schreier extension if and only if there is $c \in B_\Gamma \cap \varphi(H_\Gamma)$ with $c \notin \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$, that is, if and only if $D_\Gamma \ne 0$.
6. $L$ is algebraically maximal if and only if, for every $\Gamma$ of odd index,
$$\varphi(H_\Gamma) \cap B_\Gamma = \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}.$$

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked each part. The proof in this section has not had an outside reading.

This statement is not in Lean. Only a case of part 4 is in Lean, in `Singularity.T5TestTwoRemoval` (tamnd/singularity-lean#1028): `Singularity.T5TestTwoRemoval.not_mem_phi_HD_of_ray` says that if $g < 0$, $g \notin 2\Gamma$, $c$ has a nonzero coefficient at $g$ and the coefficient $0$ at each $2^jg$ with $j \ge 1$, then $c \notin \varphi(H_\Gamma)$. This is the direction "only if" in the case where $S_g(c)$ has one nonzero term, which is the case that Lemmas 9.22.14 and 9.22.15 use. Its steps are `coeff_two_pow_mul_of_ray` (the coefficients of $y$ along the ray $2^jg$), `coeff_eq_zero_of_ray` and `coeff_phi_eq_zero_of_ray`. The right side of part 6, for one $\Gamma$ and for every $\Gamma$ of odd index, is stated in Lean as `Singularity.T5TestTwoHahn.RemovalLemma` and `Singularity.T5TestTwoHahn.RemovalLemmaAllOdd` (tamnd/singularity-lean#1016). `Singularity.T5TestTwoReduction.removalLemmaStatement` (tamnd/singularity-lean#1057) proves the right side for every algebraically closed $k$ of characteristic $2$ (Theorem 9.31.6). The equivalence of part 6 is not in Lean. In Lean the exponents are real numbers, and $H_\Gamma$ is the subfield of `HahnSeries ℝ k` of the series with support in $\Gamma$.

*Proof.* (1) Let $x \in L_\Gamma$. By (F2) there is $b \in B_\Gamma$ with $\nu(x - b) > 0$, and then $x_- = b_-$. Since $B_\Gamma \subseteq L_\Gamma$, this proves the first claim. By (F3) each $x \in K_\Gamma$ has finitely many support points below $0$, so $x_- \in \mathcal F_\Gamma$. Conversely each element of $\mathcal F_\Gamma$ lies in $K_\Gamma$ and is its own negative part.

(2) The support of $x^2$ is $2\operatorname{supp}(x)$, so squaring keeps the sign of each exponent. The map $x \mapsto x_-$ is additive.

(3) Let $c \in \mathcal O_{L_\Gamma}$. The residue polynomial of $X^2 + X - c$ has two simple roots in $k$, so Hensel's lemma gives a root in $L_\Gamma$, and this root lies in $\mathcal O_{L_\Gamma}$. So $\varphi(\mathcal O_{L_\Gamma}) = \mathcal O_{L_\Gamma}$. Next, $\varphi(B_\Gamma) \subseteq \varphi(L_\Gamma)$ and $\mathcal O_{B_\Gamma} \subseteq \varphi(\mathcal O_{L_\Gamma})$, so $\varphi(B_\Gamma) + \mathcal O_{B_\Gamma} \subseteq \varphi(L_\Gamma) \cap B_\Gamma$. Conversely let $x \in L_\Gamma$ with $\varphi(x) \in B_\Gamma$. Choose $b \in B_\Gamma$ with $o = x - b$ of positive value. Then $\varphi(x) - \varphi(b) = o^2 + o$ lies in $B_\Gamma$ and has positive value.

(4) The roots of $\varphi(X) = c$ in $\mathbb{M}$ are $y$ and $y + 1$ of Lemma 9.21.1, so $c \in \varphi(H_\Gamma)$ if and only if $y \in H_\Gamma$. Lemma 9.21.2, part 2, gives the claim.

(5) Let $c \in B_\Gamma \cap \varphi(H_\Gamma)$ with $c \notin \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$, and let $y \in H_\Gamma$ with $\varphi(y) = c$. By part 3, $c \notin \varphi(L_\Gamma)$, so $y \notin L_\Gamma$. The extension $L_\Gamma(y)/L_\Gamma$ lies in $H_\Gamma$, so it is immediate by (F1). Conversely, let $L_\Gamma(y)/L_\Gamma$ be an immediate Artin-Schreier extension. By Proposition 9.21.14 we may take $y \in H_\Gamma$. Put $c = \varphi(y) \in L_\Gamma$, and write $c = b + o$ with $b \in B_\Gamma$ and $o \in \mathcal O_{L_\Gamma}$, by (F2). Since $H_\Gamma$ is henselian with residue field $k$, $o \in \varphi(\mathcal O_{H_\Gamma})$, so $b \in \varphi(H_\Gamma)$. If $b \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$, then $c \in \varphi(L_\Gamma) + \mathcal O_{L_\Gamma} = \varphi(L_\Gamma)$ by part 3. The roots of $\varphi(X) = c$ are then in $L_\Gamma$, and $y \in L_\Gamma$, which is false.

(6) By Theorem 9.21.16, items 1 and 3, $L$ is algebraically maximal if and only if no $L_\Gamma$ has an immediate Artin-Schreier extension. By part 5 this holds if and only if $\varphi(H_\Gamma) \cap B_\Gamma \subseteq \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$ for each $\Gamma$. The other inclusion always holds, because $\mathcal O_{H_\Gamma} = \varphi(\mathcal O_{H_\Gamma})$. $\square$

**Lemma 9.22.8 (finite negative parts).** Call $f \in \mathcal F_\Gamma$ an element of $\ker S$ if $S_g(f) = 0$ for each $g \in \Gamma$ with $g < 0$ and $g \notin 2\Gamma$. Then $\mathcal F_\Gamma \cap \ker S = \varphi(\mathcal F_\Gamma)$. Consequently, if $c \in B_\Gamma$, $c_-$ has finite support and $c \in \varphi(H_\Gamma)$, then $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The inclusion $\varphi(\mathcal F_\Gamma) \subseteq \ker S$, which the research notes use without proof, is proved here as in the referee report. The proof in this section has not had an outside reading.

This statement is not in Lean. Only the consequence and its key step are in Lean, in `Singularity.T5TestTwoRemoval` (tamnd/singularity-lean#1028). The consequence is `Singularity.T5TestTwoRemoval.mem_phi_BD_add_valRing_of_finite`, for $\Gamma$ of odd index. Its key step is `Singularity.T5TestTwoRemoval.finite_negSupport_of_phi`: if $y \in H_\Gamma$ and $\varphi(y)$ has only finitely many support points below $0$, then so has $y$. The Lean proof uses the ray criterion and Lemma 9.21.5, part 3, in place of the identity $\mathcal F_\Gamma \cap \ker S = \varphi(\mathcal F_\Gamma)$, which is not in Lean.

*Proof.* Let $x \in H_\Gamma$ and $g \notin 2\Gamma$. The coefficient of $x^2$ at $g$ is $0$, and its coefficient at $2^ig$ with $i \ge 1$ is $(x_{2^{i-1}g})^2$. So $S_g(x^2) = \sum_{i \ge 1}(x_{2^{i-1}g})^{2/2^i} = S_g(x)$. Since $S_g$ is additive, $S_g(\varphi(x)) = 0$. This gives $\varphi(\mathcal F_\Gamma) \subseteq \ker S$.

Each negative $g \in \Gamma$ is uniquely $2^jg_0$ with $j \ge 0$ and $g_0 \in \Gamma \setminus 2\Gamma$, by Lemma 9.21.5, part 3. Since $\varphi(a^{1/2}u^g) = au^{2g} + a^{1/2}u^g$, we have $au^{2g} \equiv a^{1/2}u^g$ modulo $\varphi(\mathcal F_\Gamma)$ for $g < 0$, and by induction $au^{2^jg_0} \equiv a^{1/2^j}u^{g_0}$. So each $f \in \mathcal F_\Gamma$ satisfies $f \equiv \sum_{g_0}S_{g_0}(f)u^{g_0}$ modulo $\varphi(\mathcal F_\Gamma)$, and $f \in \varphi(\mathcal F_\Gamma)$ if $f \in \ker S$.

For the consequence, $S_g(c) = S_g(c_-)$, so $c_- \in \mathcal F_\Gamma \cap \ker S$ by Proposition 9.22.7, part 4. So $c_- = \varphi(f)$ with $f \in \mathcal F_\Gamma \subseteq K_\Gamma$. Then $c - \varphi(f) = c - c_-$ lies in $B_\Gamma$ and has value at least $0$. $\square$

**Remark 9.22.9 (the defect space).** The group $D_\Gamma$ is a vector space over $\mathbb{F}_2$. By Proposition 9.22.7, part 5, it is $0$ if and only if $L_\Gamma$ has no immediate Artin-Schreier extension. It is not clear that $D_\Gamma$ is a vector space over $k$, because $\varphi$ is not $k$-linear (Exercise 7). Lemma 9.21.17 is the case of Lemma 9.22.8 in which $c$ has finite negative support.

Status: elementary. It comes from the round 17 research notes, and the referee report on them adds the remark on $k$.

This statement is not in Lean.

### Clusters of powers of $\lambda$ and binary weight

For $x = a + b\sqrt2$ with $a, b \in \mathbb{Q}$ we write $x' = a - b\sqrt2$ for the conjugate. Then $(\lambda^n)' = (-1 - \sqrt2)^n$, so $|(\lambda^n)'| = \lambda^{-n}$. The norm $N(x) = xx'$ is multiplicative, and $|N(x)| \ge 1$ for each nonzero $x \in \mathbb{Z}[\sqrt2]$.

**Lemma 9.22.10 (cluster lemma).** Let $s, D, d \ge 1$ be integers, let $\Delta$ be a finite subset of $\frac1d\mathbb{Z}[\sqrt2]$, put $C_\Delta = \max_{\delta \in \Delta}|\delta'|$, and put
$$G_0 = \frac{\log\big(d^2s2^D(s2^D + C_\Delta)\big)}{\log(1/\lambda)}.$$
Let $x_1 \le x_2 \le \cdots \le x_s$ be integers with $x_1 \ge 0$, let $c_1, \dots, c_s$ be integers with $|c_t| \le 2^D$, and let $\delta \in \Delta$ with $\sum_{t = 1}^sc_t\lambda^{x_t} = \delta$.

1. If $1 \le q < s$ and $x_{q+1} - x_q > G_0$, then $\sum_{t \le q}c_t\lambda^{x_t} = \delta$ and $\sum_{t > q}c_t\lambda^{x_t} = 0$.
2. Cut the sequence $x_1, \dots, x_s$ at each $q$ with $x_{q+1} - x_q > G_0$. This divides the indices into blocks of consecutive indices. Then the sum of $c_t\lambda^{x_t}$ over the lowest block, the block that contains $t = 1$, is $\delta$, and the sum over each other block is $0$. Each block has span $x_{\max} - x_{\min}$ at most $(s - 1)G_0$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The research notes state part 1 only. Part 2, the application at each cut, and the hypothesis $x_1 \ge 0$ are the repairs that the referee report asks for. The proof in this section has not had an outside reading.

Lean: part 1 is `Singularity.T5TestTwoHahn.cluster_lemma` (tamnd/singularity-lean#1016), and its norm argument is `Singularity.T5TestTwoHahn.cluster_core`. Part 2 is `Singularity.T5TestTwoHahn.cluster_block_sum` (the sums over the blocks) and `Singularity.T5TestTwoHahn.cluster_block_span_le` (the span of a block). In Lean $\delta$ lies in $\mathbb{Z}[\sqrt2]$, which is the case $d = 1$, and the bound is `Singularity.T5TestTwoHahn.clusterBound`, which is $G_0$ without the factor $d^2$. The remark after the proof says why this factor is not needed. The Lean indices run from $0$ to $s - 1$.

*Proof.* (1) Put $P = \sum_{t \le q}c_t\lambda^{x_t} - \delta$ and $Q = \sum_{t > q}c_t\lambda^{x_t}$. Then $P = -Q$ and $dP \in \mathbb{Z}[\sqrt2]$. Assume $P \ne 0$. Then $|dP| \cdot |dP'| \ge 1$. Since $0 \le x_t \le x_q$ for $t \le q$, we have $\lambda^{-x_t} \le \lambda^{-x_q}$ and $1 \le \lambda^{-x_q}$, so
$$|P'| \le s2^D\lambda^{-x_q} + C_\Delta \le (s2^D + C_\Delta)\lambda^{-x_q}.$$
Also $|P| = |Q| \le s2^D\lambda^{x_{q+1}}$. So $1 \le d^2s2^D(s2^D + C_\Delta)\lambda^{x_{q+1} - x_q}$, that is, $x_{q+1} - x_q \le G_0$. This is against the hypothesis, so $P = 0$, and then $Q = 0$.

(2) Let $q_1 < \cdots < q_r$ be the cuts. Part 1 at $q_1$ shows that the lowest block has sum $\delta$. Part 1 at $q_l$ and at $q_{l+1}$ shows that the sums over the indices $t \le q_l$ and $t \le q_{l+1}$ are both $\delta$, so the block between the two cuts has sum $0$. Part 1 at $q_r$ shows that the last block has sum $0$. If there is no cut, the single block has sum $\delta$. Inside a block each gap is at most $G_0$, and there are at most $s - 1$ gaps. $\square$

The factor $d^2$ in $G_0$ is not needed. Lemma 9.33.5 proves the same statement for every real algebraic unit whose other conjugates have absolute value at least $1$, and for $\beta = \lambda$ its bound has no factor $d^2$. The reason is that a relation forces its right side into $\mathbb{Z}[\lambda]$, so no denominator can occur.

**Lemma 9.22.11 (2-adic lemma).** Let $a \ge 0$ and $n$ be integers, let $I$ be a nonempty finite set of integers $b \ge 0$, and let $m_b \in \mathbb{Z}$ for $b \in I$, with
$$2^a\lambda^n = \sum_{b \in I}2^b\lambda^{m_b}.$$
Then $\min I \ge a$ and $\sum_{b \in I}2^b \ge 2^a$, with equality if and only if $I = \{a\}$ and $m_a = n$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

Lean: `Singularity.T5TestTwoExponents.two_adic_lemma` (tamnd/singularity-lean#1012).

*Proof.* Let $b_0 = \min I$ and assume $b_0 < a$. Division by $2^{b_0}$ gives
$$\lambda^{m_{b_0}} = 2^{a - b_0}\lambda^n - \sum_{b \in I,\ b > b_0}2^{b - b_0}\lambda^{m_b} \in 2\mathbb{Z}[\sqrt2].$$
The left side is a unit of $\mathbb{Z}[\sqrt2]$, and $2$ is not a unit, so this is impossible. So each $b \in I$ is at least $a$, and $\sum_{b \in I}2^b \ge 2^a$. The elements of $I$ are distinct, so equality holds only if $I = \{a\}$, and then $\lambda^{m_a} = \lambda^n$ gives $m_a = n$. $\square$

The identity $\lambda^n = \lambda^{n+2} + 2\lambda^{n+1}$ of Remark 9.21.21 is the case $a = 0$ and $I = \{0, 1\}$. There the binary weight $\sum_{b \in I}2^b$ is $3$, which is larger than $1$. So a coincidence of this kind between exponents of powers of $Y$ always raises the binary weight. This is the mechanism of the next part.

### Expansions in $\Psi_M$

Let $k \ge 1$ have the binary digits $a_1 < \cdots < a_p$, so $k = \sum_l2^{a_l}$. In characteristic $2$ we have $\Psi_M^{2^a} = \sum_{m > M}u^{-2^a\lambda^m}$, so
$$\Psi_M^k = \prod_{l = 1}^p\Psi_M^{2^{a_l}} = \sum_{m_1, \dots, m_p > M}u^{-(2^{a_1}\lambda^{m_1} + \cdots + 2^{a_p}\lambda^{m_p})},$$
where the coefficient at each exponent is the number of tuples with this exponent, taken modulo $2$. We call the tuple $(m_l)$ a *tuple of* $\Psi_M^k$.

**Definition 9.22.12 (admissible expansion).** Let $c \in H_\Gamma$. An *admissible expansion* of $c$ is a triple $(M, (c_{[k]})_{k \ge 0}, \mu)$ with these properties.

1. $M \ge 0$ is an integer, each $c_{[k]}$ is an element of $H_\Gamma$ with only finitely many support points below each real bound, and $\mu > \lambda^{M+1}$ is real.
2. For each real $C$, the set of pairs $(k, h)$ with $k \ge 1$, $h \in \operatorname{supp}(c_{[k]})$ and $\Phi(k, h) := h - \mu k < C$ is finite.
3. $c = \sum_{k \ge 0}c_{[k]}\Psi_M^k$. The sum exists by Lemma 9.22.13, part 2.

We write $\mathcal P(c)$ for the set of pairs $(k, h)$ with $k \ge 1$ and $h \in \operatorname{supp}(c_{[k]})$. It depends on the expansion. A pair $(k, h)$ is of *odd type* if $k$ is odd or $h \notin 2\Gamma$, and of *even type* otherwise. If $\mathcal P(c)$ is not empty, then $\Phi$ has a minimum on $\mathcal P(c)$, by property 2. We write $\Phi_{\min}$ for this minimum, and $\Phi_{\min} = \infty$ if $\mathcal P(c)$ is empty. A pair at which $\Phi$ takes the value $\Phi_{\min}$ is a *minimizer*.

Status: a definition of this project. It comes from the round 17 research notes, with the remarks of the referee report on summability.

This statement is not in Lean.

**Lemma 9.22.13 (supports of the expansion).** Let $M \ge 0$.

1. Let $k \ge 1$ and $h \in \mathbb{R}$ with $h > (k - 1)\lambda^{M+1}$, and with $h > 0$ if $k = 1$. Then $(u^h\Psi_M^k)_-$ has finite support. For each $x \in \mathbb{R}$ only finitely many tuples of $\Psi_M^k$ have the exponent $x$.
2. Let $(M, (c_{[k]}), \mu)$ satisfy properties 1 and 2 of Definition 9.22.12. Then the family of the terms $au^{h - \sum_l2^{a_l}\lambda^{m_l}}$, with $k \ge 0$, $au^h$ a term of $c_{[k]}$ and $(m_l)$ a tuple of $\Psi_M^k$, is summable in $H_\Gamma$. A term from the pair $(k, h)$ with $k \ge 1$ has an exponent $x$ with
$$x \ge \Phi(k, h) + (\mu - \lambda^{M+1})k.$$
In particular a pair $(k, h)$ with $k \ge 1$ contributes to a negative exponent only if $\Phi(k, h) < -(\mu - \lambda^{M+1})k < 0$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it and completed the argument for the second claim of part 1. The proof in this section has not had an outside reading.

This statement is not in Lean. Only the first claim of part 1 is in Lean, in `Singularity.T5TestTwoExponents` (tamnd/singularity-lean#1012), in the form that only finitely many tuples $(m_l)$ of $\Psi_M^k$ have $\sum_l2^{a_l}\lambda^{m_l} > h$. This is `Singularity.T5TestTwoExponents.finite_tuples_of_lt_sum_two_pow`, and `Singularity.T5TestTwoExponents.finite_tuples_of_lt_weightedSum` is the form with any weights $w_l \ge 1$ in place of $2^{a_l}$. The key step is `Singularity.T5TestTwoExponents.exists_bound_of_lt_weightedSum`.

*Proof.* (1) A tuple gives a negative exponent only if $\sum_l2^{a_l}\lambda^{m_l} > h$. Assume that infinitely many distinct tuples do so. Each coordinate is an integer larger than $M$, so we may pass to a subsequence along which each coordinate is either constant or tends to $\infty$. Let $U$ be the set of the coordinates that tend to $\infty$. It is nonempty, since the tuples are distinct. In the limit, $\sum_{l \notin U}2^{a_l}\lambda^{m_l} \ge h$. If $U$ contains all coordinates, this says $0 \ge h$, which is false. Otherwise the left side is at most $\lambda^{M+1}(k - \sum_{l \in U}2^{a_l}) \le (k - 1)\lambda^{M+1} < h$, which is false too. For the second claim, assume that infinitely many tuples have the exponent $x$, and take $U$ as before. Along the subsequence the sum over $U$ is a positive number that tends to $0$, while it equals $-x$ minus the constant sum over the other coordinates. This is impossible.

(2) Each tuple satisfies $\sum_l2^{a_l}\lambda^{m_l} \le k\lambda^{M+1}$, which gives the bound for $x$. Fix a real $C$. A term with exponent below $C$ comes from $k = 0$ and a support point of $c_{[0]}$ below $C$, or from a pair with $\Phi(k, h) < C$. There are finitely many of both kinds. Each $u^h\Psi_M^k$ has well-ordered support, and by part 1 each exponent receives finitely many terms from one pair. So the exponents below $C$ form a well-ordered set, and each of them receives finitely many terms. Since $C$ is arbitrary, the family is summable. The last claim follows from the bound, since $\mu > \lambda^{M+1}$. $\square$

**Lemma 9.22.14 (generic point lemma).** Let $(M, (c_{[k]}), \mu)$ be an admissible expansion of $c \in H_\Gamma$, and let $P = (i, h_0)$ be a minimizer of $\Phi$ on $\mathcal P(c)$. Assume that $h_0 < 0$ and that $P$ is of odd type. Let $\alpha \ne 0$ be the coefficient of $c_{[i]}$ at $h_0$, and let $a_1 < \cdots < a_p$ be the binary digits of $i$. Then there is an integer $R$ with this property. For each tuple $n_1 < \cdots < n_p$ of integers with $n_1 \ge R$ and $n_{l+1} - n_l \ge R$, and, if $i$ is odd, with $n_1$ of the parity that makes the point below not lie in $2\Gamma$, the point
$$g' = h_0 - \sum_{l = 1}^p2^{a_l}\lambda^{n_l}$$
is negative, does not lie in $2\Gamma$, and satisfies $S_{g'}(c) = \alpha$. In particular $c \notin \varphi(H_\Gamma)$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked each step. The candidates with $i' = 0$ in the proof are the points of $\operatorname{supp}(c_{[0]})$ below $0$. The research notes place them in an interval that need not contain them, and this is the wording repair that the referee report asks for. The bound $J$ in the proof is defined here without the assumption $c \ne 0$. The proof in this section has not had an outside reading.

This statement is not in Lean. Only its last sentence is in Lean, for a finite form of the expansion, as `Singularity.T5TestTwoGeneric.not_mem_phi_of_minimizer` (tamnd/singularity-lean#1057). In Lean $c = \sum_{t \le d}E_t\Psi_M^t$, where each $E_t$ is a finite sum of terms $u^h$ with $h \in \Gamma$, and $\mu > \lambda^{M+1}$. The pair $(i, h_0)$ minimizes $h - t\mu$ over the pairs $(t, h)$ with $t \ge 1$, $h_0 < 0$, and $i$ is odd or $h_0 \notin 2\Gamma$. The proof builds one point $g'$ of this kind with the block lemma `Singularity.T5TestTwoBlock.exists_block_bound`. The claims on $g'$ for each tuple and the equality $S_{g'}(c) = \alpha$ are not in Lean. In Lean the exponents are real numbers, and $\Gamma$ is a subgroup of $\mathbb{R}$ of odd index.

*Proof.* Parity. By the setting, $\lambda^n \equiv 1 + n\sqrt2 \pmod{2\Gamma_0}$, and $2\Gamma_0 \subseteq 2\Gamma$. If $i$ is even, then each $a_l \ge 1$, each $2^{a_l}\lambda^{n_l}$ lies in $2\Gamma$, and $g' \equiv h_0 \pmod{2\Gamma}$. Since $P$ is of odd type and $i$ is even, $h_0 \notin 2\Gamma$. If $i$ is odd, then $a_1 = 0$ and $g' \equiv h_0 - 1 - n_1\sqrt2 \pmod{2\Gamma}$. The two parities of $n_1$ give two classes that differ by the class of $\sqrt2$, which is not $0$ because $2\Gamma \cap \Gamma_0 = 2\Gamma_0$. So one of the two classes is not $0$. In both cases $g' \notin 2\Gamma$, and $g' < h_0 < 0$.

Range of $j$. Put $m_0 = \min(\Phi_{\min}, \min\operatorname{supp}(c_{[0]}))$, where the second minimum is $\infty$ if $c_{[0]} = 0$. By Lemma 9.22.13, part 2, every term of the summable family of $c$ has an exponent at least $m_0$. Since $h_0 > \Phi(P) \ge m_0$ and $2^jh_0 \to -\infty$, there is a largest $J \ge 0$ with $2^Jh_0 \ge m_0$. For $j > J$ we get $2^jg' < 2^jh_0 < m_0$, so the coefficient of $c$ at $2^jg'$ is $0$. Hence
$$S_{g'}(c) = \sum_{j = 0}^J(c_{2^jg'})^{1/2^j}.$$

Candidates. A term of the family of $c$ with the exponent $2^jg'$, for $0 \le j \le J$, comes from a pair $(i', h)$ with $h \in \operatorname{supp}(c_{[i']})$ and a tuple $(m_b)_{b \in \operatorname{bin}(i')}$ of $\Psi_M^{i'}$ with
$$2^jg' = h - \sum_{b \in \operatorname{bin}(i')}2^b\lambda^{m_b},$$
where $\operatorname{bin}(i')$ is the set of binary digits of $i'$, empty if $i' = 0$. We call $(i', h)$ a candidate. If $i' \ge 1$, then $\Phi(i', h) < 0$ by Lemma 9.22.13, part 2, since $2^jg' < 0$. So these candidates lie in the finite set of pairs with $\Phi < 0$. If $i' = 0$, then $h = 2^jg' < 0$ is one of the finitely many points of $\operatorname{supp}(c_{[0]})$ below $0$. Neither set depends on $j$ or on the tuple $(n_l)$.

Constants. Let $s$ be the largest number of terms, and $2^D$ the largest coefficient in absolute value, in the relations
$$\sum_{b \in \operatorname{bin}(i')}2^b\lambda^{m_b} - \sum_{l = 1}^p2^{a_l + j}\lambda^{n_l} = \delta, \qquad \delta := h - 2^jh_0, \tag{4.1}$$
for the candidates $(i', h)$ and $0 \le j \le J$. Let $\Delta$ be the finite set of all these $\delta$. It lies in $\Gamma \subseteq \frac1d\mathbb{Z}[\sqrt2]$. Let $G_0$ be the constant of Lemma 9.22.10 for $s$, $D$, $d$ and $\Delta$. Choose $R > sG_0 + M + 1$ so large that $s2^D\lambda^{R - sG_0} < |\delta|$ for each nonzero $\delta \in \Delta$.

Blocks. Fix $j \le J$ and a term as above, so that (4.1) holds. All exponents in (4.1) are at least $0$, since $m_b > M \ge 0$ and $n_l \ge R$. Cut the sorted exponents as in Lemma 9.22.10, part 2. Each block has span at most $(s - 1)G_0 < R$, so it contains at most one of the $n_l$. A block with sum $0$ has terms of both signs, so it contains exactly one $n_l$. If the lowest block contains some $n_l$, all its exponents are at least $R - sG_0$, so $|\delta| \le s2^D\lambda^{R - sG_0}$ and $\delta = 0$. So if $\delta \ne 0$, the lowest block contains no $n_l$ and each other block contains exactly one. If $\delta = 0$, each block has sum $0$ and contains exactly one $n_l$. Let $J'$ be the set of the digits $b$ whose $m_b$ lies in a block without an $n_l$, and put $\sigma = \sum_{b \in J'}2^b$. Then $J' = \emptyset$ if $\delta = 0$, and otherwise
$$\delta = \sum_{b \in J'}2^b\lambda^{m_b} \le \lambda^{M+1}\sigma.$$
For each $l$, the block of $n_l$ gives $2^{a_l + j}\lambda^{n_l} = \sum_{b \in I_l}2^b\lambda^{m_b}$ with a nonempty set $I_l$, and $\operatorname{bin}(i')$ is the disjoint union of $J'$ and the sets $I_l$. In particular $i' \ge 1$, so the case $i' = 0$ does not occur. By Lemma 9.22.11, $\sum_{b \in I_l}2^b \ge 2^{a_l + j}$, so $i' \ge 2^ji + \sigma$, with equality only if $I_l = \{a_l + j\}$ and $m_{a_l + j} = n_l$ for each $l$. So
$$\Phi(i', h) = 2^jh_0 + \delta - \mu i' \le 2^jh_0 + \lambda^{M+1}\sigma - \mu(2^ji + \sigma) = 2^j\Phi(P) - \sigma(\mu - \lambda^{M+1}) \le 2^j\Phi(P).$$
Equality forces $\sigma = 0$, so $\delta = 0$, $h = 2^jh_0$, $i' = 2^ji$, and $m_{a_l + j} = n_l$ for each $l$. We call this the trivial term.

The case $j = 0$. Since $P$ is a minimizer, $\Phi(i', h) \ge \Phi(P)$. So equality holds, and the only term at $g'$ is the trivial term, with $(i', h) = (i, h_0)$ and $m_{a_l} = n_l$. It occurs once, so $c_{g'} = \alpha$.

The case $j \ge 1$. Since $h_0 < 0$, $\Phi(P) < 0$, so $2^j\Phi(P) < \Phi(P) \le \Phi(i', h)$. This contradicts the inequality above. So no term has the exponent $2^jg'$, and $c_{2^jg'} = 0$.

Hence $S_{g'}(c) = \alpha \ne 0$, and $c \notin \varphi(H_\Gamma)$ by Proposition 9.22.7, part 4. The proof uses only that $P$ is a minimizer, so ties between several minimizers do no harm. $\square$

**Lemma 9.22.15 (two cases with no generic point).** Let $(M, (c_{[k]}), \mu)$ be an admissible expansion of $c \in H_\Gamma$.

1. Assume that each pair $(j, h) \in \mathcal P(c)$ satisfies $h > (j - 1)\lambda^{M+1}$, and $h > 0$ if $j = 1$. Then $c_-$ has finite support. If also $c \in B_\Gamma \cap \varphi(H_\Gamma)$, then $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$.
2. Assume that each pair $(j, h) \in \mathcal P(c)$ other than $(1, 0)$ satisfies $h > (j - 1)\lambda^{M+1}$, and $h > 0$ if $j = 1$. Let $\alpha$ be the coefficient of $c_{[1]}$ at $0$. Then $c_- = \alpha\Psi_M + f$ with $f \in \mathcal F_\Gamma$. If $\alpha \ne 0$, then $S_{-\lambda^n}(c) = \alpha$ for all large $n$, and $c \notin \varphi(H_\Gamma)$. If $\alpha = 0$ and $c \in B_\Gamma \cap \varphi(H_\Gamma)$, then $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The research notes state part 1 for a single $c_{[j]}$. The form for infinitely many $j$, which uses admissibility, is the repair that the referee report asks for in Theorem 17.27 of the notes. The proof in this section has not had an outside reading.

This statement is not in Lean. Only the conclusions are in Lean, for $c = \alpha\Psi_M + f + o$ with $f$ a finite sum of terms of $H_\Gamma$ and $\nu(o) \ge 0$, in `Singularity.T5TestTwoRemoval` (tamnd/singularity-lean#1028). `Singularity.T5TestTwoRemoval.not_mem_phi_HD_of_psi` proves that $c \notin \varphi(H_\Gamma)$ if $\alpha \ne 0$, for $\Gamma$ of odd index. `Singularity.T5TestTwoRemoval.mem_phi_BD_add_valRing_of_psi` proves that $c \in B_\Gamma \cap \varphi(H_\Gamma)$ gives $\alpha = 0$ and $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$. The step that uses Lemma 9.22.11 is `Singularity.T5TestTwoRemoval.neg_two_pow_mul_not_mem_psiSupp`. The tail $\Psi_M$ is `Singularity.T5TestTwoRemoval.Psi`. The claims that $c_-$ has this form, from the admissible expansion, are not in Lean.

*Proof.* (1) By Lemma 9.22.13, part 2, a pair contributes to a negative exponent only if $\Phi(j, h) < 0$. By admissibility there are finitely many such pairs, and each of them gives finitely many negative exponents by Lemma 9.22.13, part 1. The part $(c_{[0]})_-$ is finite, since $c_{[0]}$ has finitely many support points below $0$. So $c_-$ is finite. The second claim is Lemma 9.22.8.

(2) Write $c_{[1]} = \alpha + c'$, where $c'$ has no term at $0$. Then $c = \alpha\Psi_M + c''$, and the expansion of $c''$ has the pairs of $c$ other than $(1, 0)$. Part 1 applies to $c''$, so $f = c''_-$ lies in $\mathcal F_\Gamma$, and $c_- = \alpha\Psi_M + f$. Let $\alpha \ne 0$. By the setting, $-\lambda^n \notin 2\Gamma$. The exponents of $\Psi_M$ are the $-\lambda^m$ with $m > M$, and $2^j\lambda^n = \lambda^m$ forces $j = 0$ and $m = n$ by Lemma 9.22.11. If $-2^j\lambda^n = f_0$ for a point $f_0$ of $\operatorname{supp}(f)$, then $df_0 = -2^jd\lambda^n$ in $\mathbb{Z}[\sqrt2]$, so $2^j$ divides $df_0 \ne 0$, because $\lambda$ is a unit. This bounds $j$ by the largest power of $2$ that divides some $df_0$. For each of these finitely many $j$, the number $-2^j\lambda^n$ tends to $0$, so it misses the finite set $\operatorname{supp}(f)$ of negative numbers once $n$ is large. So for large $n$ the coefficient of $c$ at $-\lambda^n$ is $\alpha$, and the coefficients at $-2^j\lambda^n$ with $j \ge 1$ are $0$. So $S_{-\lambda^n}(c) = \alpha$, and $c \notin \varphi(H_\Gamma)$ by Proposition 9.22.7, part 4. If $\alpha = 0$, part 1 applies to $c$. $\square$

### Polynomials in $Y$

Let $g_1, g_2$ be a basis of $\Gamma$. Then $K_\Gamma = k(u^{g_1}, u^{g_2})$ and $[K_\Gamma : K_\Gamma^2] = 4$, with the basis $1, u^{g_1}, u^{g_2}, u^{g_1 + g_2}$, since $k$ is perfect. So
$$K_\Gamma = K_\Gamma^2 \oplus V, \qquad V = u^{g_1}K_\Gamma^2 + u^{g_2}K_\Gamma^2 + u^{g_1 + g_2}K_\Gamma^2.$$
For $\Gamma = \Gamma_0$ we take $g_1 = 1$ and $g_2 = \sqrt2$. The elements of $K_\Gamma^2$ have support in $2\Gamma$, and the three other summands have support in the three odd classes. So each nonzero element of $V$ has its value in an odd class. For $q \in K_\Gamma$ and $k \ge 1$,
$$q^2Y^{2k} = \varphi(qY^k) + qY^k, \quad\text{so}\quad q^2Y^{2k} \equiv qY^k \pmod{\varphi(B_\Gamma)}.$$
For an odd $k' \ge 1$ we call the $K_\Gamma$-span of $1, Y^{k'}, Y^{2k'}, Y^{4k'}, \dots$ the $k'$-*chain*. The $1$-chain contains each quadratic $r_0 + r_1Y + r_2Y^2$.

**Lemma 9.22.16 (normal form).** Each $c \in K_\Gamma[Y]$ is congruent modulo $\varphi(K_\Gamma[Y])$ to a polynomial $r_0 + \sum_{k \ge 1}r_kY^k$ with $r_k \in V$ for each even $k$. If $c$ lies in the $k'$-chain, so does this polynomial.

Status: elementary. It comes from the round 17 research notes, and the referee report on them checked it.

This statement is not in Lean.

*Proof.* We use induction on the largest even $k$ with $r_k \notin V$. Write $r_k = q^2 + v$ with $q \in K_\Gamma$ and $v \in V$, and replace $q^2Y^k$ by $qY^{k/2}$. This changes only the coefficients of $Y^k$ and $Y^{k/2}$, and $k/2 < k$, so the largest even index with a coefficient outside $V$ decreases. If $k = 2^ak'$, then $k/2 = 2^{a-1}k'$ lies in the same chain. $\square$

For $M \ge 0$ and $c = \sum_kr_kY^k \in K_\Gamma[Y]$, Taylor's formula with $Y = Y_{\le M} + \Psi_M$ gives
$$c = \sum_jc_{[j]}\Psi_M^j, \qquad c_{[j]} = c^{[j]}(Y_{\le M}) = \sum_k\binom kjr_kY_{\le M}^{k - j} \in K_\Gamma,$$
where $c^{[j]}$ is the $j$-th Hasse derivative of $c(X)$. The leading term of $Y_{\le M}$ is $e_1 = u^{-\lambda}$ with the coefficient $1$, so every support point of $Y_{\le M}^n$ is at least $-n\lambda$, and the leading term of $Y_{\le M}^n$ is $u^{-n\lambda}$. By Lucas's theorem, $\binom kj$ is odd if and only if each binary digit of $j$ is a binary digit of $k$.

**Theorem 9.22.17 (chains).** Let $\Gamma$ be of odd index, let $k' \ge 1$ be odd, and let $c$ lie in the $k'$-chain over $K_\Gamma$. If $c \in \varphi(H_\Gamma)$, then $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$, so $c \in \varphi(L_\Gamma)$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The case $\omega < 0$ of the proof needs $M \ge 1$, so that $\mu < 2\lambda^{M+1} \le 2\lambda^2 < \lambda$. The research notes do not say this, and this is the repair that the referee report asks for. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.22.16 we may assume $c = r_0 + \sum_{a = 0}^A\rho_aY^{2^ak'}$ with $r_0, \rho_0 \in K_\Gamma$ and $\rho_a \in V$ for $a \ge 1$. If all $\rho_a$ are $0$, then $c \in K_\Gamma$, so $c_-$ is finite by (F3), and Lemma 9.22.8 applies. Otherwise put, for each $a$ with $\rho_a \ne 0$,
$$\omega_a = \nu(\rho_a) - 2^a(k' - 1)\lambda,$$
and let $\omega = \min_a\omega_a$. For $a \ge 1$, $\nu(\rho_a)$ lies in an odd class and $2^a(k' - 1)\lambda \in 2\Gamma_0$, so $\omega_a$ lies in an odd class, and $\omega_a \ne 0$.

Expansion. Fix $M \ge 1$. Then $c_{[j]} = \sum_a\binom{2^ak'}j\rho_aY_{\le M}^{2^ak' - j}$ for $j \ge 1$, and $c_{[0]} = c(Y_{\le M})$. All $c_{[j]}$ lie in $K_\Gamma$, so they have finitely many support points below each bound by (F3), and only finitely many $c_{[j]}$ are nonzero. So $(M, (c_{[j]}), \mu)$ is admissible for every $\mu > \lambda^{M+1}$. The digits of $2^ak'$ are all at least $a$, so the summand $a$ contributes to $c_{[j]}$ only if $j \ge 2^a$, and $\binom{2^ak'}{2^a}$ is odd. Each support point $h$ of the summand $a$ of $c_{[j]}$ satisfies
$$h \ge \nu(\rho_a) - (2^ak' - j)\lambda = \omega_a + (j - 2^a)\lambda. \tag{6.1}$$
At $j = 2^a$ the summand $a$ has the point $h = \omega_a$ with the coefficient $\operatorname{lc}(\rho_a)$, the leading coefficient of $\rho_a$.

Case $\omega < 0$. Choose $M \ge 1$ with $2^{A+1}\lambda^{M+1} < |\omega|$, and $\mu \in (\lambda^{M+1}, 2\lambda^{M+1})$. Then $\mu < 2\lambda^2 < \lambda$. By (6.1), a pair $(j, h)$ whose point $h$ comes from the summand $a$ satisfies
$$\Phi(j, h) \ge \omega_a - 2^a\mu + (j - 2^a)(\lambda - \mu) \ge \omega_a - 2^a\mu,$$
with equality only at $(j, h) = (2^a, \omega_a)$. Let $a^*$ minimize $\omega_a - 2^a\mu$. At the pair $(2^{a^*}, \omega_{a^*})$, a summand $b$ contributes only if $2^b \le 2^{a^*}$. If $b < a^*$, its points $h$ at $j = 2^{a^*}$ satisfy $\Phi(2^{a^*}, h) \ge \omega_b - 2^b\mu + (2^{a^*} - 2^b)(\lambda - \mu) > \omega_{a^*} - 2^{a^*}\mu$, so $h \ne \omega_{a^*}$. So the coefficient of $c_{[2^{a^*}]}$ at $\omega_{a^*}$ is $\operatorname{lc}(\rho_{a^*}) \ne 0$, and $P = (2^{a^*}, \omega_{a^*})$ is a minimizer of $\Phi$ on $\mathcal P(c)$. Also $\omega_{a^*} \le \omega + 2^{a^*}\mu < \omega + 2^{A+1}\lambda^{M+1} < 0$. If $a^* = 0$, the index $1$ is odd. If $a^* \ge 1$, then $\omega_{a^*}$ lies in an odd class. So $P$ is of odd type, and $c \notin \varphi(H_\Gamma)$ by Lemma 9.22.14.

Case $\omega > 0$. Choose $M \ge 1$ with $2^A\lambda^{M+1} < \omega$. By (6.1), each point $h$ of $c_{[j]}$ with $j \ge 1$ comes from a summand $a$ with $2^a \le j$, and
$$h \ge \omega + (j - 2^a)\lambda > (2^a - 1)\lambda^{M+1} + (j - 2^a)\lambda^{M+1} = (j - 1)\lambda^{M+1},$$
and $h > 0$. Lemma 9.22.15, part 1, gives the claim.

Case $\omega = 0$. Then $\omega = \omega_0$, since $\omega_a \ne 0$ for $a \ge 1$. Put $\omega' = \min_{a \ge 1}\omega_a > 0$, or $\omega' = \infty$ if there is no $a \ge 1$. Choose $M \ge 1$ with $2^A\lambda^{M+1} < \omega'$. Only the summand $0$ contributes to $c_{[1]}$, and $c_{[1]} = k'\rho_0Y_{\le M}^{k'-1} = \rho_0Y_{\le M}^{k'-1}$. Its lowest point is $\omega_0 = 0$, with the coefficient $\alpha = \operatorname{lc}(\rho_0) \ne 0$, and its other points are positive. For $j \ge 2$, the summand $0$ gives $h \ge (j - 1)\lambda > (j - 1)\lambda^{M+1}$, since $M \ge 1$, and the summands $a \ge 1$ give $h > (j - 1)\lambda^{M+1}$ as in the case $\omega > 0$, with $\omega'$ in place of $\omega$. So Lemma 9.22.15, part 2, applies with $\alpha \ne 0$, and $c \notin \varphi(H_\Gamma)$.

So $c \in \varphi(H_\Gamma)$ forces $\omega > 0$, and then $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$. This set lies in $\varphi(L_\Gamma)$ by Proposition 9.22.7, part 3. $\square$

**Corollary 9.22.18 (monomials and quadratics).** Let $\Gamma$ be of odd index.

- (a) For every $r \in K_\Gamma^\times$ and $k \ge 1$: if $rY^k \in \varphi(H_\Gamma)$, then $rY^k \in \varphi(L_\Gamma)$.
- (b) For every $r_0, r_1, r_2 \in K_\Gamma$: if $r_0 + r_1Y + r_2Y^2 \in \varphi(H_\Gamma)$, then it lies in $\varphi(L_\Gamma)$.
- (c) Let $k$ be odd and $r \in K_\Gamma^\times$. If $\nu(r) \le (k - 1)\lambda$, then $rY^k \notin \varphi(H_\Gamma)$. If $\nu(r) > (k - 1)\lambda$, then $(rY^k)_-$ is finite, and $rY^k \in \varphi(H_\Gamma)$ if and only if $rY^k \in \varphi(L_\Gamma)$. Let $v \in V \setminus \{0\}$ and $k = 2^ak'$ with $a \ge 1$ and $k'$ odd. If $\nu(v) < (k - 2^a)\lambda$, then $vY^k \notin \varphi(H_\Gamma)$. Otherwise $\nu(v) > (k - 2^a)\lambda$, since equality is impossible by parity, and $vY^k \in \varphi(H_\Gamma)$ if and only if $vY^k \in \varphi(L_\Gamma)$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it and tested the thresholds of part (c) on the four cases of Example 9.22.19. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Parts (a) and (b) are Theorem 9.22.17, with $k'$ the odd part of $k$ for (a) and $k' = 1$ for (b). Part (c) is the proof of Theorem 9.22.17 with one summand. Then $\omega = \omega_0 = \nu(r) - (k - 1)\lambda$ in the first case and $\omega = \omega_a = \nu(v) - (k - 2^a)\lambda$ in the second. In the first case $\omega \le 0$ gives $rY^k \notin \varphi(H_\Gamma)$, and $\omega > 0$ gives a finite negative part. In the second case $\omega$ lies in an odd class, so $\omega \ne 0$. $\square$

Corollary 9.22.18 covers the field $L$ of Example 9.21.20 for all monomials and all quadratics in $w$, since $Y = u_1^{-1}w$ and $u_1 \in K_0$.

**Example 9.22.19 (four checks of the thresholds).** We compute $c_-$ directly from $Y^2 = \sum_nu^{-2\lambda^n}$ and $Y^3 = Y \cdot Y^2 = \sum_{m, n \ge 1}u^{-\lambda^m - 2\lambda^n}$, and compare with Corollary 9.22.18(c).

1. $c = u^{2\lambda}Y^3$, so $k = 3$ and $\nu(r) = (k - 1)\lambda$. The terms with $n = 1$ have the exponents $-\lambda^m$. The terms with $n \ge 2$ have exponents at least $2\lambda - 2\lambda^2 - \lambda = \lambda^3 > 0$. So $c_- = Y$, and $S_{-\lambda^n}(c) = 1$ for all $n$. So $c \notin \varphi(H)$, as part (c) predicts.
2. $c = u^{2\lambda - \lambda^3}Y^3$, so $\nu(r) \approx 0.757 < 2\lambda \approx 0.828$. The terms with $n = 1$ have the exponents $g'_m = -\lambda^3 - \lambda^m$, and $g'_m \equiv (m + 1)\sqrt2 \pmod{2\Gamma_0}$, so $g'_m \notin 2\Gamma_0$ for even $m$. Let $m$ be large and even. A term with exponent $g'_m$ and indices $(m', n')$ satisfies $\lambda^{m'} + 2\lambda^{n'} = 2\lambda + \lambda^m$. If $n' \ge 2$, then $\lambda^{m'} \ge 2\lambda - 2\lambda^2 > \lambda$, which is impossible. So $n' = 1$ and $m' = m$, and $c_{g'_m} = 1$. At $2g'_m$ we need $\lambda^{m'} + 2\lambda^{n'} = 2\lambda + \lambda^3 + 2\lambda^m$. Again $n' = 1$, and then $\lambda^{m'} = \lambda^3 + 2\lambda^m$. For $m' \ge 3$ the left side is at most $\lambda^3$. For $m' = 2$ we get $\lambda^{m-2} = (2 - \sqrt2)/2 \notin \mathbb{Z}[\sqrt2]$. For $m' = 1$ we get $2\lambda^2 = 2\lambda^m$, so $m = 2$. So for large $m$ there is no term at $2g'_m$. The same kind of check shows that there is no term at $4g'_m$, and $8g'_m < -8\lambda^3 < -\lambda - \lambda^3 = \min\operatorname{supp}(c)$. So $S_{g'_m}(c) = 1$, and $c \notin \varphi(H)$, as predicted. Lemma 9.22.14 gives the same result with the minimizer $(1, -\lambda^3)$.
3. $c = u_1Y^3$, so $\nu(r) = 1 > 2\lambda$. The exponents are $1 - \lambda^m - 2\lambda^n$. The only negative one is $1 - 3\lambda = 4 - 3\sqrt2$, at $m = n = 1$, since $1 - \lambda^2 - 2\lambda = 0$ and $1 - \lambda - 2\lambda^2 > 0$. So $c_-$ is finite, and it lies in the odd class of $\sqrt2$. So $S_{4 - 3\sqrt2}(c) = 1$, and $c$ lies neither in $\varphi(H)$ nor in $\varphi(L)$. This agrees with the equivalence in part (c).
4. $c = u_1^{\mp1}Y^2$ with $u_1^{\mp1} \in V$, so $k = 2$, $a = 1$, and the threshold is $(k - 2^a)\lambda = 0$. For $u_1^{-1}$ the exponents $-1 - 2\lambda^n$ are negative and lie in the odd class of $1$. For $j \ge 1$ the points $2^j(-1 - 2\lambda^n)$ lie in $2\Gamma_0$, where $c$ has no terms. So $S_{-1-2\lambda^n}(c) = 1$, and $c \notin \varphi(H)$. For $u_1$ the exponents $1 - 2\lambda^n$ are positive, so $c \in \mathcal O_B$.

Status: elementary. Parts 1, 3 and 4 and the main step of part 2 come from the referee report on the round 17 research notes. We added the parity condition in part 2 and the check at $4g'_m$.

This statement is not in Lean.

For a polynomial in normal form we use the $2$-adic valuation $a(k) = v_2(k)$. For $c = r_0 + \sum_{k = 1}^nr_kY^k$ in normal form and each $k \ge 1$ with $r_k \ne 0$, put
$$\omega_k = \nu(r_k) - (k - 2^{a(k)})\lambda.$$
By Lucas's theorem, $2^{a(k)}$ is the lowest binary digit of $k$, so $\binom k{2^{a(k)}}$ is odd, and the summand $k$ contributes to $c_{[2^{a(k)}]}$ the lowest point $\omega_k$ with the coefficient $\operatorname{lc}(r_k)$. For each $a$ that occurs as some $a(k)$, let $m_a$ be the least $\omega_k$ with $a(k) = a$, and let $\alpha_a$ be the sum of $\operatorname{lc}(r_k)$ over the $k$ with $a(k) = a$ and $\omega_k = m_a$. We call $c$ *nondegenerate* if $\alpha_a \ne 0$ for each such $a$.

**Proposition 9.22.20 (nondegenerate polynomials).** Let $\Gamma$ be of odd index, and let $c \in K_\Gamma[Y]$ be in normal form and nondegenerate. If $c \in \varphi(H_\Gamma)$, then $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$, so $c \in \varphi(L_\Gamma)$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The coefficient $c_{[2^a]}$ also receives contributions from the $k$ with $a(k) < a$ whose binary digit $a$ is set. The research notes do not treat them, and the argument for them below is the repair that the referee report asks for. The referee report notes that nondegeneracy is needed only for the classes $a$ that attain the minimum of $\omega_k - 2^{a(k)}\mu$. We require it for every class. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* If all $r_k$ with $k \ge 1$ are $0$, Lemma 9.22.8 applies. Otherwise let $\omega = \min_k\omega_k$. The summand $k$ contributes to $c_{[j]}$ only if the digits of $j$ are digits of $k$, so only if $j \ge 2^{a(k)}$. Its points satisfy
$$h \ge \nu(r_k) - (k - j)\lambda = \omega_k + (j - 2^{a(k)})\lambda. \tag{6.2}$$
For even $k$ the normal form gives $r_k \in V$, and $(k - 2^{a(k)})\lambda \in 2\Gamma_0$, so $\omega_k$ lies in an odd class.

Case $\omega < 0$. Choose $M \ge 1$ with $2n\lambda^{M+1} < |\omega|$, and $\mu \in (\lambda^{M+1}, 2\lambda^{M+1})$, so $\mu < \lambda$. By (6.2), a pair $(j, h)$ whose point $h$ comes from the summand $k$ satisfies
$$\Phi(j, h) \ge \omega_k - 2^{a(k)}\mu + (j - 2^{a(k)})(\lambda - \mu) \ge \omega_k - 2^{a(k)}\mu.$$
Let $m^* = \min_k(\omega_k - 2^{a(k)}\mu)$, and let $a$ be a class with $m_a - 2^a\mu = m^*$. Consider the pair $(2^a, m_a)$. The summands $k$ with $a(k) = a$ and $\omega_k = m_a$ contribute the coefficient $\operatorname{lc}(r_k)$ at $m_a$. The summands with $a(k) = a$ and $\omega_k > m_a$ have no point at $m_a$ in $c_{[2^a]}$. The summands with $a(k) > a$ do not contribute to $c_{[2^a]}$. A summand with $a(k) < a$ gives points with $\Phi(2^a, h) \ge \omega_k - 2^{a(k)}\mu + (2^a - 2^{a(k)})(\lambda - \mu) > m^*$, so it has no point at $m_a$. So the coefficient of $c_{[2^a]}$ at $m_a$ is $\alpha_a \ne 0$, and $(2^a, m_a)$ is a minimizer with $\Phi = m^*$. Also $m_a \le \omega + 2^a\mu < \omega + 2n\lambda^{M+1} < 0$, since $2^a \le n$. If $a = 0$ the index $1$ is odd. If $a \ge 1$ then $m_a$ lies in an odd class. Lemma 9.22.14 gives $c \notin \varphi(H_\Gamma)$.

Case $\omega > 0$. Choose $M \ge 1$ with $n\lambda^{M+1} < \omega$. By (6.2), each point $h$ of $c_{[j]}$ with $j \ge 1$ satisfies $h \ge \omega + (j - 2^{a(k)})\lambda$ for some $k$ with $2^{a(k)} \le \min(j, n)$, so $h > (j - 1)\lambda^{M+1}$ and $h > 0$. Lemma 9.22.15, part 1, gives the claim.

Case $\omega = 0$. Only odd $k$ can have $\omega_k = 0$. Let $\omega' > 0$ be the least $\omega_k$ that is not $0$, or $\infty$ if there is none, and choose $M \ge 1$ with $n\lambda^{M+1} < \omega'$. Only odd $k$ contribute to $c_{[1]}$, with $kr_kY_{\le M}^{k-1} = r_kY_{\le M}^{k-1}$. So the coefficient of $c_{[1]}$ at $0$ is $\alpha = \sum_{k \text{ odd},\ \omega_k = 0}\operatorname{lc}(r_k) = \alpha_0$, which is not $0$, and the other points of $c_{[1]}$ are positive. For $j \ge 2$, the odd $k$ with $\omega_k = 0$ give $h \ge (j - 1)\lambda > (j - 1)\lambda^{M+1}$, and the other $k$ give $h > (j - 1)\lambda^{M+1}$ as in the case $\omega > 0$. Lemma 9.22.15, part 2, gives $c \notin \varphi(H_\Gamma)$.

So $c \in \varphi(H_\Gamma)$ forces $\omega > 0$, and then the claim holds. $\square$

**Example 9.22.21 (degenerate and nondegenerate cases).** In each case $M \ge 1$ and $\mu > \lambda^{M+1}$, and the expansion has finitely many terms, so it is admissible.

1. $c = Y^3 + Y$. Here $\omega_3 = -2\lambda$ and $\omega_1 = 0$, both in the class $a = 0$. So $c$ is nondegenerate, the minimizer is $(1, -2\lambda)$, and $c \notin \varphi(H)$.
2. $c = Y^3 + u_1^{-1}Y^2$, with $u_1^{-1} \in V$. Here $\omega_3 = -2\lambda$ in the class $a = 0$, and $\omega_2 = -1$ in the class $a = 1$. So $c$ is nondegenerate, and the minimizer is $(2, -1)$, since $-1 - 2\mu < -2\lambda - \mu$. The point $-1$ lies in an odd class. Directly, at $g' = -1 - 2\lambda^n$ no term of $Y^3$ contributes. Such a term would need $\lambda^m + 2\lambda^{n'} = 1 + 2\lambda^n$. Modulo $2\Gamma_0$ this forces $m$ even. Then $m = 2$ gives $\lambda^{n'} = \lambda + \lambda^n > \lambda$, which is impossible, and $m \ge 4$ gives a left side below $1$. The exponents of $c$ all lie in odd classes, so there are no terms at the points $2^jg'$ with $j \ge 1$.
3. $c = Y^3 + e_1^2Y$. Here $\omega_3 = \omega_1 = -2\lambda$ and $\alpha_0 = 1 + 1 = 0$, so $c$ is degenerate. In fact $c = Y(Y + e_1)^2 = Y\Psi_1^2$. The expansion has $c_{[1]} = Y_{\le M}^2 + e_1^2 = \sum_{n = 2}^Me_n^2$, $c_{[2]} = Y_{\le M}$ and $c_{[3]} = 1$. The least values of $\Phi$ at the indices $1$, $2$ and $3$ are $-2\lambda^2 - \mu$ (if $M \ge 2$), $-\lambda - 2\mu$ and $-3\mu$. Since $\Phi(2, -\lambda) - \Phi(1, -2\lambda^2) = -\lambda^3 - \mu < 0$, and $-\lambda - 2\mu < -3\mu$ for $\mu < \lambda$, the minimizer is $(2, -\lambda)$ for all $M \ge 1$ and $\mu \in (\lambda^{M+1}, \lambda)$. The point $-\lambda = 1 - \sqrt2$ lies in an odd class, so the minimizer is of odd type, and $c \notin \varphi(H)$ by Lemma 9.22.14.
4. $c = Y^3 + e_1^2Y + e_1Y^2$, with $e_1 = u^{1 - \sqrt2} \in V$, so $c$ is in normal form. The term $e_1Y^2$ contributes $\binom21 = 0$ to $c_{[1]}$. So $c_{[1]} = \sum_{n = 2}^Me_n^2$, $c_{[2]} = Y_{\le M} + e_1 = \sum_{n = 2}^Me_n$ and $c_{[3]} = 1$. Let $M \ge 2$ and $\mu \in (\lambda^{M+1}, \lambda^2)$. The least values of $\Phi$ at the indices $1$, $2$ and $3$ are $-2\lambda^2 - \mu$, $-\lambda^2 - 2\mu$ and $-3\mu$. Since $\mu < \lambda^2$, the minimizer is $(1, -2\lambda^2)$. It is of odd type with $h_0 < 0$, so $c \notin \varphi(H)$ by Lemma 9.22.14.

Status: elementary. Parts 1 to 3 come from the round 17 research notes and the referee report on them, and part 4 comes from Section F of that report. The ranges of $M$ and $\mu$ in parts 3 and 4 are worked out here.

This statement is not in Lean.

Part 4 cancels the dominant pair of part 3 as well. The minimizer then moves to another negative pair of odd type. So this $c$ is not an example of the window case of Theorem 9.22.27.

### Poles

**Lemma 9.22.22 (no pole at value $0$).** For every $b \in K_\Gamma$ we have $\nu(Y + b) < 0$.

Status: elementary. It comes from the round 17 research notes, and the referee report on them checked it.

This statement is not in Lean.

*Proof.* If $\nu(Y + b) \ge 0$, then $(-b)_- = Y_- = Y$. By (F3) the left side has finite support, and $Y$ has infinitely many support points. $\square$

Fix $b \in K_\Gamma$ and put $\beta = \nu(Y + b) < 0$. For each $M$ with $\lambda^{M+1} < |\beta|$ put $\pi = Y_{\le M} + b \in K_\Gamma$. Then $Y + b = \pi + \Psi_M$, and $\nu(\pi) = \beta$, because $\nu(\Psi_M) = -\lambda^{M+1} > \beta$. Every support point of $\pi^{-n}$ is at least $n|\beta|$.

**Theorem 9.22.23 (pole chains).** Let $\Gamma$ be of odd index, let $b \in K_\Gamma$, let $e' \ge 1$ be odd, and let
$$c = r + \sum_{s = 0}^S\frac{a_s}{(Y + b)^{2^se'}}$$
with $r, a_0, \dots, a_S \in K_\Gamma$. If $c \in \varphi(H_\Gamma)$, then $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$, so $c \in \varphi(L_\Gamma)$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. In the case $\omega > 0$ the proof uses Lemma 9.22.15, part 1, which rests on admissibility. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Normal form. For $s \ge 1$ write $a_s = q^2 + v$ with $q \in K_\Gamma$ and $v \in V$. Then
$$\frac{q^2}{(Y + b)^{2^se'}} = \varphi\Big(\frac q{(Y + b)^{2^{s-1}e'}}\Big) + \frac q{(Y + b)^{2^{s-1}e'}}.$$
By downward induction on $s$ we may assume $a_s \in V$ for $s \ge 1$. We drop the $s$ with $a_s = 0$. If none is left, then $c = r \in K_\Gamma$, and Lemma 9.22.8 applies.

Expansion. Choose $M$ with $\lambda^{M+1} < |\beta|$. In characteristic $2$,
$$(\pi + \Psi_M)^{-2^se'} = (\pi^{2^s} + \Psi_M^{2^s})^{-e'} = \pi^{-2^se'}\sum_{t \ge 0}\binom{e' + t - 1}t\pi^{-2^st}\Psi_M^{2^st},$$
which converges because $\nu(\Psi_M/\pi) = |\beta| - \lambda^{M+1} > 0$. The coefficient at $t = 1$ is $e'$, which is odd. So $c = \sum_jc_{[j]}\Psi_M^j$, where each $c_{[j]}$ is a finite sum of elements of $K_\Gamma$, and the summand $s$ contributes only to the indices $j = 2^st$. Each point $h$ of the contribution of the summand $s$ to $c_{[j]}$ satisfies
$$h \ge \nu(a_s) + (2^se' + j)|\beta|. \tag{7.1}$$
The contribution of the summand $s$ to $c_{[2^s]}$ has the lowest point $\omega_s = \nu(a_s) + 2^s(e' + 1)|\beta|$, with the coefficient $\operatorname{lc}(a_s)\operatorname{lc}(\pi)^{-2^s(e'+1)} \ne 0$. For $s \ge 1$, $\nu(a_s)$ lies in an odd class and $2^s(e' + 1)|\beta| \in 2\Gamma$, so $\omega_s$ lies in an odd class and $\omega_s \ne 0$. Take $\mu \in (\lambda^{M+1}, |\beta|)$. By (7.1), a pair $(j, h)$ from the summand $s$ has $\Phi(j, h) \ge \nu(a_s) + 2^se'|\beta| + j(|\beta| - \mu)$, which tends to $\infty$ with $j$, uniformly in $s$. With (F3) this shows that the expansion is admissible. Also, with $P_s = (2^s, \omega_s)$ and $\Phi(P_s) = \omega_s - 2^s\mu$,
$$\Phi(j, h) \ge \Phi(P_s) + (j - 2^s)(|\beta| - \mu), \tag{7.2}$$
with equality only at $(j, h) = P_s$. These inequalities have the form of (6.1), with $|\beta|$ in place of $\lambda$. Let $\omega = \min_s\omega_s$.

Case $\omega < 0$. Choose $M$ with $2^{S+1}\lambda^{M+1} < |\omega|$, and $\mu \in (\lambda^{M+1}, \min(|\beta|, 2\lambda^{M+1}))$. Let $s^*$ minimize $\omega_s - 2^s\mu$. The summands $s > s^*$ do not contribute to $c_{[2^{s^*}]}$. A summand $s < s^*$ contributes to $c_{[2^{s^*}]}$ only points with $\Phi \ge \Phi(P_s) + (2^{s^*} - 2^s)(|\beta| - \mu) > \Phi(P_{s^*})$, by (7.2). So the coefficient of $c_{[2^{s^*}]}$ at $\omega_{s^*}$ is $\operatorname{lc}(a_{s^*})\operatorname{lc}(\pi)^{-2^{s^*}(e'+1)} \ne 0$, and $P_{s^*}$ is a minimizer. Also $\omega_{s^*} \le \omega + 2^{s^*}\mu < \omega + 2^{S+1}\lambda^{M+1} < 0$, and $P_{s^*}$ is of odd type: for $s^* = 0$ the index $1$ is odd, and for $s^* \ge 1$ the point $\omega_{s^*}$ lies in an odd class. Lemma 9.22.14 gives $c \notin \varphi(H_\Gamma)$.

Case $\omega > 0$. Choose $M$ with $2^S\lambda^{M+1} < \omega$ and $\lambda^{M+1} < |\beta|$. By (7.1), a pair $(j, h)$ from the summand $s$ has $h \ge \omega_s + (j - 2^s)|\beta| \ge \omega + (j - 2^s)|\beta| > (j - 1)\lambda^{M+1}$, and $h > 0$. Lemma 9.22.15, part 1, gives the claim.

Case $\omega = 0$. Then $\omega = \omega_0$. Put $\omega' = \min_{s \ge 1}\omega_s > 0$, or $\infty$, and choose $M$ with $2^S\lambda^{M+1} < \omega'$ and $\lambda^{M+1} < |\beta|$. Only $s = 0$ and $t = 1$ contribute to $c_{[1]}$, and $c_{[1]} = e'a_0\pi^{-(e'+1)}$ has the lowest point $0$, with the coefficient $\alpha = \operatorname{lc}(a_0)\operatorname{lc}(\pi)^{-(e'+1)} \ne 0$. The pairs from $s = 0$ with $j \ge 2$ have $h \ge (j - 1)|\beta| > (j - 1)\lambda^{M+1}$, and the pairs from $s \ge 1$ have $h > (j - 1)\lambda^{M+1}$ as in the case $\omega > 0$. Lemma 9.22.15, part 2, gives $c \notin \varphi(H_\Gamma)$. $\square$

**Example 9.22.24 (a simple pole).** Let $a \in K_\Gamma^\times$, $b \in K_\Gamma$ and $c = a/(Y + b)$. With $\beta$ and $\pi$ as above,
$$c = \sum_{k \ge 0}a\pi^{-(k+1)}\Psi_M^k, \qquad \nu(c_{[k]}) = \nu(a) + (k + 1)|\beta|.$$
Since $\mu < |\beta|$, the value $\Phi(k, \nu(c_{[k]}))$ increases strictly with $k$, so the unique minimizer is $(1, \nu(a) - 2\beta)$. Hence:

- if $\nu(a) < 2\beta$, then $c \notin \varphi(H_\Gamma)$, by Lemma 9.22.14;
- if $\nu(a) = 2\beta$, then $c_- = \operatorname{lc}(a)\operatorname{lc}(\pi)^{-2}\Psi_M + f$ with $f \in \mathcal F_\Gamma$, and $c \notin \varphi(H_\Gamma)$;
- if $\nu(a) > 2\beta$, then $c_-$ is finite for $M$ large, and $c \in \varphi(H_\Gamma)$ if and only if $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$.

For example, let $b = Y_{\le N}$. Then $Y + b = \Psi_N$, $\beta = -\lambda^{N+1}$, and with $M = N + 1$ we get $\pi = e_{N+1}$. So $a/\Psi_N \in \varphi(H_\Gamma)$ only if $\nu(a) > -2\lambda^{N+1}$, and then $a/\Psi_N \in \varphi(L_\Gamma)$. For $N = 0$ and $a = e_1^2$ we are at the threshold, and directly
$$\frac{e_1^2}Y = \frac{e_1}{1 + \Psi_1/e_1} = e_1 + \Psi_1 + \sum_{k \ge 2}e_1^{1-k}\Psi_1^k.$$
The terms with $k \ge 2$ have exponents at least $(k - 1)\lambda - k\lambda^2 > 0$. So $(e_1^2/Y)_- = e_1 + \Psi_1 = Y$, and $e_1^2/Y \notin \varphi(H)$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it, with the direct computation for $e_1^2/Y$. It answers item 3 of the plan after Question 9.21.28: no simple pole $a/(Y + b)$ with $a, b \in K_\Gamma$ gives an immediate Artin-Schreier extension of $L_\Gamma$.

This statement is not in Lean.

### Arbitrary elements of $B$ and the reduction loop

**Proposition 9.22.25 (expansions exist).** Let $c = P(Y)/Q(Y)$ with $P, Q \in K_\Gamma[X]$ and $Q \ne 0$, and let $c^{[k]} \in K_\Gamma(X)$ be the $k$-th Hasse derivative of $c(X)$. For all large $M$ there is a nonempty interval of numbers $\mu > \lambda^{M+1}$ such that $(M, (c^{[k]}(Y_{\le M}))_k, \mu)$ is an admissible expansion of $c$, with $c^{[k]}(Y_{\le M}) \in K_\Gamma$. For each fixed $k$ with $c^{[k]} \ne 0$ we have $\nu(c^{[k]}(Y_{\le M})) = \nu(c^{[k]}(Y))$ for all large $M$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. The identification $c_{[k]} = c^{[k]}(Y_{\le M})$ is the simplification that the referee report proposes. The research notes prove the inequality $\beta_0 < \beta_j - j\lambda^{M+1}$ of the proof directly. Here we cite Lemma 3.58.3 for it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By (F4), $(Y_{\le M})_M$ is a pCs in $K_\Gamma$ of transcendental type with the limit $Y$ and $\gamma_M = -\lambda^{M+1}$. Put $q_j = Q^{[j]}(Y_{\le M})$, so that $Q(Y) = \sum_jq_j\Psi_M^j$. By Lemma 3.58.3, parts 1 and 4, applied to $f = Q$, there is $M_0$ such that for $M \ge M_0$ each nonzero $Q^{[j]}$ has $\nu(q_j) = \beta_j$, a finite number independent of $M$, and $\beta_0 < \beta_j - j\lambda^{M+1}$ for each $j \ge 1$ with $Q^{[j]} \ne 0$. Fix such an $M$. Then $\min_j(\beta_j - \beta_0)/j > \lambda^{M+1}$, the minimum over these $j$, so we may choose $\mu$ with $\lambda^{M+1} < \mu < \min_j(\beta_j - \beta_0)/j$. Put $\eta = \min_j(\beta_j - \beta_0 - j\mu) > 0$. In characteristic $2$,
$$\frac1{Q(Y)} = \frac1{q_0}\sum_{l \ge 0}\Big(\sum_{j \ge 1}\frac{q_j}{q_0}\Psi_M^j\Big)^l.$$
A product of $l$ factors $(q_{j_1}/q_0)\Psi_M^{j_1}\cdots(q_{j_l}/q_0)\Psi_M^{j_l}$ has the degree $k = j_1 + \cdots + j_l \ge l$ in $\Psi_M$, and its coefficient lies in $K_\Gamma$ and has its support points $h$ above $\sum_s(\beta_{j_s} - \beta_0)$, so $h - \mu k \ge l\eta$. Multiplication by $q_0^{-1}$ and by $P(Y) = \sum_iP^{[i]}(Y_{\le M})\Psi_M^i$, a finite sum, lowers this bound by at most a constant $C_0$. Group the resulting terms by the degree $k$ in $\Psi_M$. Each $c_{[k]}$ is a finite sum, since $l \le k$, so $c_{[k]} \in K_\Gamma$. For a real $C$, a pair $(k, h)$ with $\Phi(k, h) < C$ needs $l\eta - C_0 < C$, so $l$ is bounded, and $k \le \deg P + l\deg Q$ is bounded. Each $c_{[k]}$ has finitely many support points below each bound by (F3). So only finitely many pairs have $\Phi < C$. The family of all products satisfies the same bound, so it is summable as in Lemma 9.22.13, part 2, and the grouping by $k$ is allowed. The same computation in $K_\Gamma[[T]]$ gives the Taylor series $c(Y_{\le M} + T) = \sum_kc^{[k]}(Y_{\le M})T^k$, so $c_{[k]} = c^{[k]}(Y_{\le M})$.

For the last claim write $c^{[k]} = f/g$ with $f, g \in K_\Gamma[X]$ nonzero. By Lemma 3.58.3, parts 3 and 4, $\nu(f(Y_{\le M})) = \nu(f(Y))$ and $\nu(g(Y_{\le M})) = \nu(g(Y))$ for all large $M$. $\square$

**Lemma 9.22.26 (reduction loop).** Let $\theta \le 0$, let $c \in B_\Gamma$, and let $(M, (c_{[k]}), \mu)$ be an admissible expansion of $c$ with all $c_{[k]} \in K_\Gamma$. Run the following loop. While $\Phi_{\min} < \theta$ and some minimizer is of even type, choose such a minimizer $P = (i, h_0)$, let $\alpha$ be the coefficient of $c_{[i]}$ at $h_0$, and replace $c$ by
$$c - \varphi(\alpha^{1/2}u^{h_0/2}\Psi_M^{i/2}),$$
with the expansion in which $c_{[i]}$ loses the term $\alpha u^{h_0}$ and $c_{[i/2]}$ gains the term $\alpha^{1/2}u^{h_0/2}$. Then:

1. at each step the new element is congruent to $c$ modulo $\varphi(B_\Gamma)$, and the new expansion is admissible, with the same $M$ and $\mu$ and coefficients in $K_\Gamma$;
2. the minimum $\Phi_{\min}$ never decreases, and no pair is chosen twice;
3. the loop stops after finitely many steps;
4. at the end, $\Phi_{\min} \ge \theta$, or $\Phi_{\min} < \theta$ and every minimizer is of odd type.

Status: a result of this project. It comes from the round 17 research notes, in the form that the referee report on them asks for. The loop runs while $\Phi_{\min}$ is below a threshold, it imposes no condition on the sign of $h_0$, and its termination proof processes the pairs in the order of $\Phi$. The research notes stop the loop when $h_0 \ge 0$, and their termination argument needs $\Phi(P) < 0$ at each step without saying so. The threshold $\theta$ is a parameter here. Theorem 9.22.27 takes $\theta = 0$, and Proposition 9.22.28 takes $\theta = -\mu$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Even type means that $i$ is even and $h_0 \in 2\Gamma$, so $i/2 \ge 1$ is an integer and $u^{h_0/2} \in K_\Gamma$. With $x = \alpha^{1/2}u^{h_0/2}\Psi_M^{i/2} \in B_\Gamma$ we have $\varphi(x) = \alpha u^{h_0}\Psi_M^i + x$, which gives the new expansion. Only two coefficients change, each by one term, so the new expansion is admissible. The new set of pairs is contained in the old set without $P$, together with $(i/2, h_0/2)$.

(2) and (3). By induction on the steps, each pair that is ever present has the form $(j/2^r, h/2^r)$ for a pair $(j, h)$ of the initial expansion and some $r \ge 0$, and $\Phi(j/2^r, h/2^r) = \Phi(j, h)/2^r$. If this value is below $\theta$, then $\Phi(j, h) < 2^r\theta \le \theta$, since $\theta \le 0$. So the pairs with $\Phi < \theta$ that are ever present come from the finite set $F_0$ of initial pairs with $\Phi < \theta$. They form a finite set, since $j/2^r \ge 1$ bounds $r$. A step removes a minimizer $P$, with $\Phi(P) = \Phi_{\min} < 0$, and creates at most the pair $(i/2, h_0/2)$, with $\Phi = \Phi(P)/2 > \Phi(P)$. So $\Phi_{\min}$ never decreases. Assume that a pair $P$ is chosen at one step and again at a later step. In between it is created again, by a step that chooses $2P$, at a moment when $\Phi_{\min} = \Phi(2P) = 2\Phi(P) < \Phi(P)$. This contradicts the monotonicity of $\Phi_{\min}$. So the chosen pairs are distinct elements of a finite set, and the loop stops.

(4) This is the negation of the condition of the loop. $\square$

**Theorem 9.22.27 (reduction to the window).** Let $\Gamma$ be of odd index, let $c \in B_\Gamma$, take an admissible expansion of $c$ as in Proposition 9.22.25, and run the loop of Lemma 9.22.26 with $\theta = 0$. Let $c'$ be the element at the end, and $\mathcal P(c')$ its set of pairs.

1. If some minimizer of $\Phi$ on $\mathcal P(c')$ is of odd type with $h_0 < 0$, then $c \notin \varphi(H_\Gamma)$.
2. If no pair of $\mathcal P(c')$ other than $(1, 0)$ satisfies $h \le (j - 1)\lambda^{M+1}$, then Lemma 9.22.15, part 2, applies to $c'$. So either $c \notin \varphi(H_\Gamma)$, or $c \in \varphi(H_\Gamma)$ implies $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$.
3. If neither part 1 nor part 2 applies, then $\Phi_{\min} < 0$, every minimizer $(i, h_0)$ is of odd type with $h_0 \ge 0$, and some pair $(j, h) \ne (1, 0)$ lies in the window
$$-\mu i < h \le (j - 1)\lambda^{M+1}.$$
If $\Phi_{\min} \ge 0$, there is no pair in the window.

So a counterexample to the algebraic maximality of $L$ must have, after the loop, a pair in the window for every large $M$ and every admissible $\mu$.

Status: a result of this project. It comes from the round 17 research notes, and the referee report on them checked it. Part 2 uses Lemma 9.22.15, part 1, for infinitely many indices $j$, and this rests on admissibility. This is the repair that the referee report asks for. With the loop in the form of Lemma 9.22.26 the theorem also decides Example 9.22.29, which the form in the research notes leaves in the window. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Since $c' \equiv c \pmod{\varphi(B_\Gamma)}$, we have $c \in \varphi(H_\Gamma)$ if and only if $c' \in \varphi(H_\Gamma)$, and the same for $\varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$. Part 1 is Lemma 9.22.14, and part 2 is Lemma 9.22.15. For part 3, if $\Phi_{\min} \ge 0$, then a pair with $h \le (j - 1)\lambda^{M+1}$ has $\Phi(j, h) \le (j - 1)\lambda^{M+1} - \mu j < 0$, which is impossible. So part 2 applies. Otherwise $\Phi_{\min} < 0$, and by Lemma 9.22.26, part 4, every minimizer is of odd type. Since part 1 does not apply, each minimizer $(i, h_0)$ has $h_0 \ge 0$. Then each pair $(j, h)$ has $h - \mu j \ge h_0 - \mu i \ge -\mu i$, so $h > -\mu i$. Since part 2 does not apply, some pair other than $(1, 0)$ has $h \le (j - 1)\lambda^{M+1}$. $\square$

### A sharper form of the window

The following results come from Section F of the referee report on the round 17 research notes. The report proves them, but no research round has checked them yet. We checked them for this section.

Observation. Let $(M, (c_{[k]}), \mu)$ be an admissible expansion. If $(j, h) \ne (1, 0)$ and $h \le (j - 1)\lambda^{M+1}$, then $\Phi(j, h) < -\mu$. Indeed, for $j \ge 2$ we get $\Phi(j, h) \le (j - 1)\lambda^{M+1} - \mu j < (j - 1)\mu - \mu j = -\mu$. For $j = 1$ we get $h \le 0$ and $h \ne 0$, so $\Phi(1, h) = h - \mu < -\mu$.

**Proposition 9.22.28 (sharpened window).** Let $\Gamma$ be of odd index, let $c \in B_\Gamma$, take an admissible expansion of $c$ with coefficients in $K_\Gamma$, and run the loop of Lemma 9.22.26 with $\theta = -\mu$. At the end exactly one of the following holds.

- (a) $\Phi_{\min} \ge -\mu$. Then no pair other than $(1, 0)$ has $h \le (j - 1)\lambda^{M+1}$, so $c_- \equiv \alpha\Psi_M + f$ after the loop, with $f \in \mathcal F_\Gamma$ and $\alpha$ the coefficient of $c_{[1]}$ at $0$. If $\alpha \ne 0$, then $c \notin \varphi(H_\Gamma)$. If $\alpha = 0$, then $c \in \varphi(H_\Gamma)$ implies $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$.
- (b) $\Phi_{\min} < -\mu$, and some minimizer is of odd type with $h_0 < 0$. Then $c \notin \varphi(H_\Gamma)$.
- (c) $\Phi_{\min} < -\mu$, and every minimizer $(i, h_0)$ is of odd type with $h_0 \ge 0$. Then $0 \le h_0 < (i - 1)\mu$, so $i \ge 2$. If $i$ is even, then $h_0 > 0$ and $h_0$ lies in an odd class.

So a counterexample must end in case (c) for every large $M$ and every admissible $\mu$.

Status: a result of this project. It is Proposition R17 of the referee report on the round 17 research notes (Section F), with the Observation before it. We checked it for this section. It has not had the independent check by a research round that the report asks for. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.22.26, part 4, either $\Phi_{\min} \ge -\mu$, or $\Phi_{\min} < -\mu$ and all minimizers are of odd type. In case (a) the Observation excludes every pair other than $(1, 0)$ with $h \le (j - 1)\lambda^{M+1}$, and Lemma 9.22.15, part 2, gives the claims. Case (b) is Lemma 9.22.14. In case (c), $h_0 - \mu i < -\mu$ gives $h_0 < (i - 1)\mu$. If $i = 1$ this says $h_0 < 0$, which is false. If $i$ is even, odd type means $h_0 \notin 2\Gamma$, so $h_0 \ne 0$. $\square$

**Example 9.22.29 (a degenerate cubic that the loop decides).** Let $c = e_1^{-1}Y^3 + e_1Y$, with $e_1^{-1} = u^\lambda$. Here $\omega_3 = \lambda - 2\lambda = -\lambda$ and $\omega_1 = -\lambda$, both in the class $a = 0$, and $\alpha_0 = 0$. So $c$ is degenerate, and Proposition 9.22.20 does not apply. Let $M \ge 1$. The expansion has
$$c_{[1]} = e_1^{-1}(Y_{\le M}^2 + e_1^2) = \sum_{n = 2}^Mu^{\lambda - 2\lambda^n}, \qquad c_{[2]} = e_1^{-1}Y_{\le M} = \sum_{n = 1}^Mu^{\lambda - \lambda^n}, \qquad c_{[3]} = u^\lambda.$$
The points of $c_{[1]}$ are at least $\lambda - 2\lambda^2 = \lambda^3 > 0$. The pairs are $(1, \lambda - 2\lambda^n)$ for $2 \le n \le M$, $(2, 0)$, $(2, \lambda - \lambda^n)$ for $2 \le n \le M$, and $(3, \lambda)$. For $\mu \in (\lambda^{M+1}, \lambda)$ the unique minimizer is $(2, 0)$, with $\Phi = -2\mu$. It is of even type, with $h_0 = 0$. In the form of the research notes, where the loop stops at $h_0 \ge 0$, the pair $(2, 0)$ lies in the window, and nothing follows.

The loop of Lemma 9.22.26 subtracts $\varphi(\Psi_M)$, since $\alpha = 1$. The new expansion has $c_{[1]} + 1$ and $c_{[2]} - 1$ in place of $c_{[1]}$ and $c_{[2]}$. Its pairs are $(1, 0)$, the pairs $(1, \lambda - 2\lambda^n)$, the pairs $(2, \lambda - \lambda^n)$ with $n \ge 2$, and $(3, \lambda)$. No pair other than $(1, 0)$ has $h \le (j - 1)\lambda^{M+1}$, because $\lambda^3 > 0$, $\lambda - \lambda^2 > \lambda^2 \ge \lambda^{M+1}$ and $\lambda > 2\lambda^2 \ge 2\lambda^{M+1}$. So Lemma 9.22.15, part 2, applies with $\alpha = 1$, and $c \notin \varphi(H)$. This is part 2 of Theorem 9.22.27 with $\theta = 0$. For $\mu < \lambda/2$ the loop with $\theta = -\mu$ makes the same step, and then the minimizer is $(1, 0)$ with $\Phi = -\mu$, which is case (a) of Proposition 9.22.28.

Directly, with $M = 1$, $Y = e_1 + \Psi_1$ gives
$$c = e_1^{-1}(e_1 + \Psi_1)^3 + e_1(e_1 + \Psi_1) = \Psi_1^2 + e_1^{-1}\Psi_1^3 \equiv \Psi_1 + e_1^{-1}\Psi_1^3 \pmod{\varphi(B)}.$$
The exponents of $e_1^{-1}\Psi_1^3$ are $\lambda - \lambda^m - 2\lambda^n$ with $m, n \ge 2$. The only negative one is $\lambda - 3\lambda^2 = \lambda^3 - \lambda^2$, at $m = n = 2$, since $\lambda - 2\lambda^2 - \lambda^3 = 0$. So the negative part is $\Psi_1 + u^{\lambda^3 - \lambda^2}$, and $S_{-\lambda^n} = 1$ for large $n$, as in the proof of Lemma 9.22.15.

Status: elementary. It comes from Section F of the referee report on the round 17 research notes. The ranges of $M$ and $\mu$, and the remark on Theorem 9.22.27, are worked out here.

This statement is not in Lean.

For the next two results, let $c \in K_\Gamma(Y)$, view $c$ as $c(X) \in K_\Gamma(X)$, and write $c^{[k]}$ for its Hasse derivatives. By Proposition 9.22.25, $c_{[k]} = c^{[k]}(Y_{\le M})$, and for each fixed $k$ with $c^{[k]} \ne 0$ we have $\nu(c_{[k]}) = \beta_k := \nu(c^{[k]}(Y))$ once $M$ is large.

**Lemma 9.22.30 (Taylor coefficients of polynomials).** Let $\Gamma$ be of odd index.

- (a) Let $f \in K_\Gamma[X]$ be nonzero, and let $t \ge 1$ with $f^{[t]} \ne 0$. Then $\nu(f(Y)) < \nu(f^{[t]}(Y))$.
- (b) Let $c \in K_\Gamma[X]$, and let $k \ge 1$ be not a power of $2$, with $c^{[k]} \ne 0$. Let $2^b$ be the lowest binary digit of $k$, and $j = k - 2^b \ge 1$. Then $c^{[j]} \ne 0$ and $\beta_j < \beta_k$.
- (c) Let $s \ge 1$. Then $\Psi_M^{2^{s-1}} = Y^{2^{s-1}} + Y_{\le M}^{2^{s-1}}$. So a step of the loop of Lemma 9.22.26 at the index $i = 2^s$, applied to $c \in K_\Gamma[Y]$, replaces $c$ by $c - \varphi(gY^{2^{s-1}}) - \varphi(g')$ with $g, g' \in K_\Gamma$, and the result lies in $K_\Gamma[Y]$. Such a step changes $c^{[k]}$ only for $k \in \{0, 2^{s-1}, 2^s\}$. In particular it never changes $c_{[k]}$ for $k \ge 1$ not a power of $2$.

Status: a result of this project. Parts (a), (b) and (c) are Lemmas R17a, R17b and R17c of the referee report on the round 17 research notes (Section F). We checked them for this section. They have not had the independent check by a research round that the report asks for. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (a) By (F4) the pCs $(Y_{\le M})$ is of transcendental type with the limit $Y$. Let $\beta_i$ be the eventual value of $\nu(f^{[i]}(Y_{\le M}))$. By Lemma 3.58.3, part 3, applied to $f$ and to $f^{[t]}$, $\nu(f(Y)) = \beta_0$ and $\nu(f^{[t]}(Y)) = \beta_t$. By part 4, $\beta_0 < \beta_t + t\gamma_M < \beta_t$ for large $M$, since $\gamma_M < 0$.

(b) For Hasse derivatives, $D^{[2^b]}D^{[j]} = \binom k{2^b}D^{[k]}$. By Lucas's theorem $\binom k{2^b}$ is odd, since the digit $b$ of $k$ is $1$. So $(c^{[j]})^{[2^b]} = c^{[k]} \ne 0$, and part (a) with $f = c^{[j]}$ and $t = 2^b$ gives $\beta_j < \beta_k$.

(c) The first claim holds in characteristic $2$ because $\Psi_M = Y + Y_{\le M}$. The element subtracted at the index $2^s$ is $\varphi(x)$ with $x = gY^{2^{s-1}} + gY_{\le M}^{2^{s-1}}$ and $g = \alpha^{1/2}u^{h_0/2}$, and $\varphi$ is additive. Put $g' = gY_{\le M}^{2^{s-1}} \in K_\Gamma$. Then $\varphi(gY^{2^{s-1}}) = g^2Y^{2^s} + gY^{2^{s-1}}$, and $D^{[k]}(gY^{2^r}) = \binom{2^r}kgY^{2^r - k}$ is $0$ unless $k \in \{0, 2^r\}$. The element $\varphi(g')$ lies in $K_\Gamma$ and changes only $c^{[0]}$. $\square$

**Corollary 9.22.31 (the first step of the loop for polynomials).** Let $\Gamma$ be of odd index, and let $c \in K_\Gamma[Y]$ have degree $n \ge 1$ in $Y$. Let $\kappa$ be the least value of $\beta_k - \beta_{k - 2^b}$ over the $k \le n$ that are not powers of $2$ with $c^{[k]} \ne 0$, where $2^b$ is the lowest binary digit of $k$. Put $\kappa = \infty$ if there is no such $k$. So $\kappa > 0$ by Lemma 9.22.30(b). Let $\beta^+$ be the least positive $\beta_k$ with $k \ge 1$, or $\infty$. Let $M$ be so large that $\nu(c_{[k]}) = \beta_k$ for each $k \le n$ with $c^{[k]} \ne 0$ and that $\lambda^{M+1} < \min(\kappa, \beta^+)/n$, and let $\mu \in (\lambda^{M+1}, \min(\kappa, \beta^+)/n)$.

1. Each minimizer of $\Phi$ on the initial set $\mathcal P(c)$ has an index that is a power of $2$.
2. If the loop of Proposition 9.22.28 makes no step, then it does not end in case (c).
3. As long as every step of the loop is at an index that is a power of $2$, the coefficients $c_{[k]}$ with $k$ not a power of $2$ keep their initial values, and every minimizer has an index with at most two binary digits.

Status: a result of this project. Parts 1 and 2 are the Consequence in Section F of the referee report on the round 17 research notes. We checked them for this section. They have not had the independent check by a research round that the report asks for. Part 3 is added here. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $(i, h)$ be a pair with $i$ not a power of $2$, let $2^b$ be the lowest digit of $i$, and put $j = i - 2^b \ge 1$. Then $h \ge \nu(c_{[i]}) = \beta_i$, and $(j, \beta_j) \in \mathcal P(c)$ by Lemma 9.22.30(b). So
$$\Phi(j, \beta_j) - \Phi(i, h) \le \beta_j - \beta_i + 2^b\mu < -\kappa + n\mu < 0,$$
and $(i, h)$ is not a minimizer.

(2) If the loop makes no step and ends in case (c), take a minimizer $(i, h_0)$. By part 1, $i$ is a power of $2$. A minimizer at the index $i$ sits at the lowest point of $c_{[i]}$, so $h_0 = \beta_i$. Case (c) gives $0 \le \beta_i < (i - 1)\mu < n\mu < \beta^+$, so $\beta_i$ is not positive, and $\beta_i = 0$. For $i = 1$ this contradicts $h_0 < (i - 1)\mu = 0$. For $i = 2^s$ with $s \ge 1$, the pair $(i, 0)$ is of even type, which contradicts case (c).

(3) By Lemma 9.22.30(c), steps at powers of $2$ change no $c_{[k]}$ with $k \ge 1$ not a power of $2$. Let $k$ have at least three binary digits, let $2^b$ be its lowest digit, and $j = k - 2^b$. Then $j$ has at least two digits, so $c_{[k]}$ and $c_{[j]}$ have their initial values, and the computation of part 1 shows that no pair $(k, h)$ is a minimizer. $\square$

So, for polynomials, the window can only come from steps of the loop. By part 3, an index $i$ that is not a power of $2$ can carry a minimizer only if it has two binary digits, $i = 2^t + 2^b$ with $b < t$. Then the pair $(2^t, \beta_{2^t})$, which has the smaller value of $\Phi$, must first have been removed by steps at the index $2^t$. Such steps need pairs of even type at the index $2^t$.

### The difference structure

**Remark 9.22.32 ($\psi$ acts on the defect space).** We have $\psi(K_0) = K_0$, $\psi(B) = B$ and $\psi(L) = L$. The map $\psi$ commutes with $\varphi$ and with $c \mapsto c_-$, maps $\mathcal O_H$ onto $\mathcal O_H$, and satisfies $S_{\lambda g}(\psi(c)) = S_g(c)$. Hence $\psi$ induces an $\mathbb{F}_2$-linear bijection of $D_{\Gamma_0} = (\varphi(H) \cap B)/(\varphi(B) + \mathcal O_B)$.

Indeed, $\psi(u_1) = u_2u_1^{-1}$ and $\psi(u_2) = u_1^2u_2^{-1}$ (Remark 9.21.22), so $\psi(K_0) = K_0$, and $\psi(Y) = Y + e_1$ gives $\psi(B) = B$. Next, $\nu(\psi(x)) = \lambda\nu(x)$, so $\psi$ is an automorphism of the valued field $H$, up to the scaling of the value group by $\lambda > 0$. So $\psi(L)$ is a henselization of $\psi(B) = B$ inside the henselian field $H$, and $\psi(L) = L$ by the uniqueness of henselizations. Multiplication by the unit $\lambda$ permutes the negative elements of $\Gamma_0 \setminus 2\Gamma_0$, and the coefficient of $\psi(c)$ at $\lambda g$ is the coefficient of $c$ at $g$. This gives the formula for $S$. Finally $\psi$ maps $\varphi(H) \cap B$ and $\varphi(B) + \mathcal O_B$ onto themselves.

Status: a result of this project. It comes from the round 17 research notes, where it is Proposition 17.29, and the referee report on them checked it and asks that it appear as a remark. The proof in this section has not had an outside reading.

This statement is not in Lean.

**Remark 9.22.33 (stable extensions and a telescoping formula).** Let $y \in H \setminus L$ with $c = \varphi(y) \in L$.

1. If $\psi^N(L(y)) = L(y)$ for some $N \ge 1$, then $\psi^N(y) = y + b$ with $b \in L$. Indeed, write $\psi^N(y) = x + zy$ with $x, z \in L$. Since $y^2 = y + c$, we get $\varphi(x + zy) = (x^2 + x + z^2c) + (z^2 + z)y$, and this lies in $L$, so $z^2 = z$. If $z = 0$, then $\psi^N(y) \in L$, and $y = \psi^{-N}(\psi^N(y)) \in L$, which is false. So $z = 1$.
2. Lemma 9.21.25 with $F = L$ and $\rho = \psi^N$ gives only the polynomial $\varphi$ in this situation, since the root group of $X^2 + X - c$ is $\{0, 1\}$. So the additive Ostrowski lemma by itself says nothing about Artin-Schreier extensions of $L$. It works for Theorem 9.22.3 because there the difference equation has its right side in $K_0$. Here the right side $b$ lies in $L$.
3. In the situation of part 1, coefficient by coefficient,
$$y_- = \sum_{s \ge 0}\psi^{sN}(b_-),$$
where for $h < 0$ the coefficient of the right side at $h$ is the finite sum $\sum_{s \ge 0}b_{\lambda^{-sN}h}$. Indeed, the coefficient of $\psi^N(y)$ at $g$ is $y_{\lambda^{-N}g}$, so $\psi^N(y) = y + b$ gives $y_{\lambda^{-N}g} = y_g + b_g$. Put $h_t = \lambda^{-tN}h$. Then $y_{h_t} = y_h + \sum_{s < t}b_{h_s}$. For $h < 0$, $h_t \to -\infty$, so $y_{h_t} = 0$ for large $t$, and $b_{h_s} = 0$ for large $s$. In characteristic $2$ this gives the formula. The family $(\psi^{sN}(b_-))_s$ need not be summable in the sense of Hahn series, since its supports accumulate at $0$ from below. The formula holds coefficient by coefficient.
4. If $b_-$ has finite support, then $y_-$ is a finite $k$-linear combination of the series $Z_g^{(N)} = \sum_{s \ge 0}u^{\lambda^{sN}g}$ with $g \in \Gamma_0$ and $g < 0$. For $N = 1$ and $g = -\lambda$ we have $Z_{-\lambda}^{(1)} = Y$. For $N \ge 2$ and $1 \le r \le N$ we have $Z_{-\lambda^r}^{(N)} = Z_r$, the series of Theorem 9.22.3.
5. The hypothesis of part 1 holds in this case. Let the class $[c] \in D_{\Gamma_0}$ generate a finite-dimensional $\mathbb{F}_2[\psi]$-submodule. Then its $\psi$-orbit is finite, so $\psi^N[c] = [c]$ for some $N \ge 1$. So $\psi^N(c) - c \in \varphi(B) + \mathcal O_B \subseteq \varphi(L)$, and $\psi^N(y)$ is a root of $X^2 + X = c + \varphi(l)$ with $l \in L$. So $\psi^N(y)$ is $y + l$ or $y + l + 1$, and $L(y)$ is stable under $\psi^N$. This applies in particular if $D_{\Gamma_0}$ is finite and not $0$.

Status: a result of this project. Parts 1 to 5 come from the round 17 research notes, where parts 1 and 3 are Lemma 17.30 and Proposition 17.31, and the referee report on them checked each part and asks that they appear as remarks. The proof in this section has not had an outside reading.

This statement is not in Lean.

**Remark 9.22.34 (a heuristic on finite orbits).** Suppose that $D_{\Gamma_0}$ contains a nonzero class with a finite $\psi$-orbit, and let $y$ and $b$ be as in Remark 9.22.33. Let $b_1 \in B$ with $(b_1)_- = b_-$, by Proposition 9.22.7, part 1, and put $\Sigma_N = \sum_{s \ge 0}\psi^{sN}$, taken coefficient by coefficient. Then $y_- = \Sigma_N((b_1)_-)$, and the condition $\varphi(y) \in B + \mathcal O_H$ becomes
$$\varphi(\Sigma_N((b_1)_-)) \in (B)_-. \tag{8.1}$$
The heuristic expectation is that (8.1) forces $\Sigma_N((b_1)_-) \in (B)_-$. Then $y_- = b'_-$ for some $b' \in B$, so $y - b' \in \mathcal O_H$, $\varphi(y - b') \in L \cap \mathcal O_H = \mathcal O_L$, and both roots of $X^2 + X = \varphi(y - b')$ lie in $L$ by Hensel's lemma, so $y \in L$, a contradiction. If $(b_1)_-$ has finite support, (8.1) becomes a question about finitely many series $Z_g^{(N)}$: is $\varphi$ of a nontrivial $k$-linear combination of the $Z_g^{(N)}$ ever the negative part of an element of $B$, other than through the relation $Y = Z_1 + \cdots + Z_N$?

Two cautions apply. (i) The hypothesis of a finite orbit is strong. $D_{\Gamma_0}$ is only a vector space over $\mathbb{F}_2$, and nothing so far suggests that it is finite-dimensional if it is not $0$. So even a proof of the finite case would not decide Question 9.21.28. (ii) In the finite case, the series $Z_g^{(N)}$ for $g$ not of the form $-\lambda^r$, for example $g = -1$ or $g = -\sqrt2$, are new. Theorem 9.22.3 does not cover their algebraic relations over $K_0$ and $B$. A theorem for the finite case would first need an extension of Theorem 9.22.3 to a finite family $Z_g^{(N)}$, with $\sigma_N(Z_g^{(N)}) = Z_g^{(N)} - u^g$. Before the support argument of Theorem 9.22.3 one must reduce the finite set of points $g$ to one representative for each class of the relation $g \sim 2^j\lambda^{tN}g$, with $j \ge 0$ and $t \in \mathbb{Z}$. The orbits of $g$ and $\lambda^{tN}g$ agree from some point on, so the two series differ by finitely many terms, and $Z_{2g}^{(N)} = (Z_g^{(N)})^2$ by the Frobenius map.

Status: a heuristic. It is not proved. It comes from the round 17 research notes, where it is Heuristic 17.32, with the cautions of the referee report on them, including the reduction to one representative for each class $g \sim 2^j\lambda^{tN}g$.

This statement is not in Lean.

### The open questions

**Conjecture 9.22.35 (polynomials in $Y$).** For every group $\Gamma$ of odd index and every $c \in K_\Gamma[Y]$: if $c \in \varphi(H_\Gamma)$, then $c \in \varphi(L_\Gamma)$.

Status: proved. Corollary 9.31.3 proves this conjecture, for every $\Gamma$ of odd index and every degree. It comes from the round 17 research notes, where it is Conjecture 17.23, in the form for every $\Gamma$ of odd index that the referee report on them asks for, since Proposition 9.22.7, part 6, needs all $\Gamma$. No counterexample is known. Theorem 9.22.17, Corollary 9.22.18 and Proposition 9.22.20 prove it for chains, monomials, quadratics and nondegenerate polynomials.

This statement is not in Lean. Only the form $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$ of Corollary 9.31.3 is in Lean, as `Singularity.T5TestTwoReduction.removalLemmaPoly` (tamnd/singularity-lean#1057), for $k$ algebraically closed of characteristic $2$. The step from there to $c \in \varphi(L_\Gamma)$, which uses Proposition 9.22.7, part 3, is not in Lean.

**Question 9.22.36 (the removal question).** Let $\Gamma$ be of odd index and $c \in K_\Gamma[Y]$. Is it true that for every large $M$ there is an admissible $\mu$ such that the loop of Proposition 9.22.28, started at the expansion $c_{[k]} = c^{[k]}(Y_{\le M})$, does not end in case (c)?

Status: open in this literal form, and no longer needed. Corollary 9.31.3 proves Conjecture 9.22.35 without it (Remark 9.31.4). It comes from Section F of the referee report on the round 17 research notes, where it is stated as a lemma to prove. A yes for all $c$ and all $\Gamma$ proves Conjecture 9.22.35, because cases (a) and (b) of Proposition 9.22.28 decide whether $c \in \varphi(L_\Gamma)$.

This statement is not in Lean.

By Corollary 9.22.31, case (c) can only come from steps of the loop, and an index with two binary digits $2^t + 2^b$ can carry a minimizer only after the loop has removed the low points of $c_{[2^t]}$. The heuristic reason to expect a yes is the parity of the powers of $\lambda$. The coefficient $c^{[2^t]}(Y_{\le M})$ contains points of the form $v - \lambda^n$ with $n \le M$, where $v$ is a support point of a coefficient of $c$. Since $\lambda^n \equiv 1 + n\sqrt2 \pmod{2\Gamma_0}$, consecutive $n$ give classes that differ by the class of $\sqrt2$, so these points cannot all lie in $2\Gamma$, and only points in $2\Gamma$ can be removed. A fixed element of $K_\Gamma$ cancels only finitely many of them, while their number grows with $M$. The referee report proposes this order of work.

1. Degree $3$. Here $c_{[4]} = 0$, and only steps at the index $2$ matter.
2. Degrees $4$ and $5$. Here steps at the index $4$ can push terms into $c_{[2]}$.
3. Extend Lemma 9.22.30(a) to rational functions $f \in K_\Gamma(X)$. With Proposition 9.22.25 this would carry the method from $K_\Gamma[Y]$ to all of $B_\Gamma$.
4. If the answer is no, the failure gives an explicit polynomial in case (c). Then compute $S_g$ at the points that are not generic, by hand or with an exact computation over $\mathbb{Z}[\sqrt2]$.

The cubic $Y^3 + e_1^2Y + e_1Y^2$, which the research notes propose as the first test, is settled by Example 9.22.21, part 4: it is not a window example. Example 9.22.29 shows that a cancellation of leading terms alone does not lead to case (c).

**Remark 9.22.37 (the place of this question in the proof of Target T5).** This remark records the strategic view of Section G of the referee report on the round 17 research notes.

1. What an answer gives. By Theorem 9.21.16, the question whether $L$ is algebraically maximal is Question 9.20.33 for the Test 2 family. A yes makes every field of Question 3.59.23 in this family lie in cell 3, where M holds. That is a positive theorem, but about one family. A no gives explicit members of regime (A). By the end of Section 9.20 these are only candidates for cell 4: the two further conditions in the paragraph after Remark 9.20.26 must be checked for every presentation, and neither has been checked for any field. Even a field in cell 4 is not automatically in (O2), because (O2) is cell 4 with $\tau = 2$ and with M failing (Remark 9.19.1). So neither answer proves or refutes M on (O2).
2. Progress. The work of the last three research rounds closed one class of candidates each time: linear elements and quadratics with square coefficients, then chains, quadratics, monomials, nondegenerate polynomials and pole chains, and the transcendence of every subseries of $w$ along a progression of difference at least $2$. Question 9.22.36 is the remaining step for polynomials. The referee report sees no sign of a counterexample.
3. Transfer to (O2). The methods of this section live in a fixed Hahn field $H$ over $K_0$ and use the explicit shape of $w$. Remark 9.19.16(b)(3) says: "Over a field that contains $K^*$ the value group is $p$-divisible, so condition (V1) of Theorem 9.13.1 fails. And we cannot assume an embedding of $F^h$ into the Hahn field $H$ over $K_0$, where the results on towers live." The obstacles on (O2) are FIN at both bases, statement (b) of Corollary 9.19.6, which says that no field of (O2) has A(E) = N(E) and A(U) = N(U) at once, and the blindness of exclusion results along the chain (Remark 9.19.16). The work of this section does not touch them, and no direct transfer is known.
4. Recommendation. The referee report recommends that the work on $h(B)$ be limited to at most two more research rounds: one on Question 9.22.36 for polynomials, and one to extend the result to all of $B$. The more lasting result would be a general rigidity theorem: for each $y_* = \sum_nu^{-\delta_n}$ with $\delta_n \in \Gamma_0$ decreasing to $0$ and with exponents that satisfy no relations of the doubling kind beyond those of a unit such as $\lambda$, the field $h(K_0(y_*))$ is relatively algebraically closed in $H$. After that the work should return to (O2) directly. If an embedding of $F^h$ into some Hahn field over $K_0$ can be arranged on (O2), the generic point method becomes a tool for FIN. That embedding question is a concrete link between the two lines of work.

Status: a plan, not a result. It comes from Section G of the referee report on the round 17 research notes.

This statement is not in Lean.

### Exercises

1. Let $N = 3$. Show that $\sigma_3^{-1}(Z_1) = Z_1 + e_{-2}$, and that $\sigma_3(Z_1 + Z_2) = Z_1 + Z_2 + e_1 + e_2$. *Hint:* $\psi^{-1}(e_n) = e_{n-1}$.
2. Show that $S_{-\lambda^n}(Y) = 1$ for each $n \ge 1$, so $Y \notin \varphi(H)$. *Hint:* the support of $Y$ is $\{-\lambda^m : m \ge 1\}$, $-\lambda^n \notin 2\Gamma_0$, and $2^i\lambda^n = \lambda^m$ only for $i = 0$ and $m = n$ (Exercise 9 of Section 9.21).
3. Let $c = Y^2$ and $M \ge 0$. Show that $c = Y_{\le M}^2 + \Psi_M^2$, that the only pair is $(2, 0)$, of even type, and that one step of the loop of Lemma 9.22.26 gives the pair $(1, 0)$ with $\alpha = 1$. Deduce $Y^2 \notin \varphi(H)$, and compare with Exercise 2.
4. Let $c = Y^3$. Show that $\beta_1 = -2\lambda$, $\beta_2 = -\lambda$, $\beta_3 = 0$ and $\kappa = \lambda$ in Corollary 9.22.31. Show that for $\mu \in (\lambda^{M+1}, \lambda/3)$ the unique minimizer is $(1, -2\lambda)$, so the loop of Proposition 9.22.28 makes no step and ends in case (b). Compare with Corollary 9.22.18. *Hint:* $c^{[1]} = X^2$, $c^{[2]} = X$ and $c^{[3]} = 1$ in characteristic $2$.
5. In Example 9.22.24 take $a = e_1^2$, $b = 0$ and $M = 1$. Show that $c_{[k]} = e_1^{1-k}$, that the pairs are $(k, (k - 1)\lambda)$ for $k \ge 1$, and that $(1, 0)$ is the unique minimizer for $\mu \in (\lambda^2, \lambda)$.
6. Let $e' \ge 1$ be odd. Show that $(1 + x)^{-e'} = \sum_{t \ge 0}\binom{e' + t - 1}tx^t$ in $\mathbb{F}_2[[x]]$, and that the coefficient at $t = 1$ is $1$. *Hint:* in characteristic $2$ signs do not matter.
7. Let $a \in k$ with $a \notin \mathbb{F}_2$. Show that $\varphi(Y) \in \varphi(B)$, but $a\varphi(Y) \notin \varphi(H)$. So $\varphi(H) \cap B$ is not closed under multiplication by elements of $k$, because $\varphi$ is not $k$-linear, and it is not clear that $D_\Gamma$ is a vector space over $k$. *Hint:* the coefficients of $aY^2 + aY$ at $-\lambda^n$ and at $-2\lambda^n$ are $a$, and its coefficient at $-4\lambda^n$ is $0$. So $S_{-\lambda^n}(aY^2 + aY) = a + a^{1/2}$.
8. Show that multiplication by $\lambda$ is a bijection of $\Gamma_0$ that maps $2\Gamma_0$ onto $2\Gamma_0$ and keeps the sign of each element. Deduce the formula $S_{\lambda g}(\psi(c)) = S_g(c)$ of Remark 9.22.32. *Hint:* $\lambda$ is a unit of $\mathbb{Z}[\sqrt2]$, with the inverse $\sqrt2 + 1$, and $\lambda > 0$.
9. Let $D^{[a]}$ be the Hasse derivatives on $K[X]$, with $D^{[a]}(X^n) = \binom naX^{n-a}$. Show that $D^{[a]}D^{[b]} = \binom{a+b}aD^{[a+b]}$. Show with Lucas's theorem that $\binom k{2^b}$ is odd if and only if the binary digit $b$ of $k$ is $1$. *Hint:* $\binom n{a+b}\binom{a+b}a = \binom na\binom{n-a}b$.

### What this section does not prove

- It does not decide Question 9.21.28 or Conjecture 9.22.35, for any algebraically closed field $k$ of characteristic $2$. Corollaries 9.31.3, 9.31.7 and 9.31.8 decide them, and Questions 9.20.33 and 3.59.23. The family has no member of regime (A) and no field in cell 4.
- It does not decide the polynomials in $Y$ that end in case (c) of Proposition 9.22.28. Theorem 9.31.2 decides them. Question 9.22.36 is open in its literal form (Remark 9.31.4).
- It does not treat elements of $B$ with denominators other than powers of one linear factor $Y + b$ with $b \in K_\Gamma$. Sums of a polynomial and a pole chain, poles at several points, and irreducible denominators of degree $2$ or more stay open. The round 17 research notes list these cases, and the referee report on them adds that an irreducible quadratic denominator has its roots in $h(K_0)$ or in a ramified quadratic extension of $h(K_0)$, since $h(K_0)$ is defectless [Kuh10]. Lemma 9.22.30, part (a), is not extended to rational functions.
- It does not compare the answer for two algebraically closed fields $k \subseteq k'$.
- It does not prove that $D_{\Gamma_0}$ is finite, or that any class in it has a finite $\psi$-orbit. Remark 9.22.34 is a heuristic, and Theorem 9.22.3 is not extended to the series $Z_g^{(N)}$ with $g$ not of the form $-\lambda^r$.
- It does not transfer any of its results to the open cell (O2).

### Status

- Lemmas 9.22.2, 9.22.8, 9.22.10, 9.22.11 and 9.22.13 to 9.22.16, Theorem 9.22.3, Remark 9.22.4, Propositions 9.22.5, 9.22.7 and 9.22.25, Theorems 9.22.17, 9.22.23 and 9.22.27, Corollary 9.22.18, Proposition 9.22.20, Example 9.22.24, Lemma 9.22.26 and Remarks 9.22.32 and 9.22.33 are results of this project from the round 17 research notes. The referee report on them checked each of them, and this section applies all the repairs that it asks for.
- Lemmas 9.22.1 and 9.22.22, Remarks 9.22.6 and 9.22.9, Definition 9.22.12 and Examples 9.22.19 and 9.22.21 are elementary or definitions.
- Proposition 9.22.28, Example 9.22.29, Lemma 9.22.30 and Corollary 9.22.31, parts 1 and 2, come from Section F of the referee report on the round 17 research notes. We checked them for this section. They have not had the independent check by a research round that the report asks for. Part 3 of Corollary 9.22.31 is added here.
- Remark 9.22.34 is a heuristic. Corollary 9.31.3 proves Conjecture 9.22.35. Question 9.22.36 is open in its literal form, and no longer needed (Remark 9.31.4). Remark 9.22.37 is a plan.
- The repairs of the referee report are applied as follows. Lemma 9.22.2 sums over $\alpha \ge \beta$. Remark 9.22.4 restricts part 3 to progressions of difference at least $2$. The loop of Lemma 9.22.26 runs while $\Phi_{\min}$ is below a threshold, and its termination proof processes the pairs in the order of $\Phi$. Lemma 9.22.10 has part 2, the application at each cut, and the hypothesis $x_1 \ge 0$. In Lemma 9.22.14 the candidates with $i' = 0$ are the points of $\operatorname{supp}(c_0)$ below $0$. Theorem 9.22.17 assumes $M \ge 1$. Proposition 9.22.20 counts the contributions to $c_{[2^a]}$ from the indices $k$ with $a(k) < a$ whose binary digit $a$ is set. Proposition 9.22.25 identifies $c_{[k]}$ with $c^{[k]}(Y_{\le M})$. Part 2 of Theorem 9.22.27 rests on Lemma 9.22.15, part 1, for infinitely many indices, through admissibility. Conjecture 9.22.35 is stated for $K_\Gamma[Y]$ and every $\Gamma$ of odd index. Remark 9.22.34 is a heuristic, with one representative for each class $g \sim 2^j\lambda^{tN}g$. Propositions 17.29 to 17.31 of the research notes appear as Remarks 9.22.32 and 9.22.33. Theorem 9.22.3 now gives the independent check of Theorem 9.21.26.
- Compared with the research notes and the referee report, this section is weaker in these points. Remark 17.22 of the research notes, which says that the loop only recovers the distance $0$, and Remark 17.28, the list of open cases, are not included as statements. Their content is in the list of what this section does not prove. Proposition 16.20 of the round 16 research notes is not carried, since Theorem 9.22.3 makes its hypothesis false. Proposition 9.22.20 asks for nondegeneracy in every class, and part 4 of Example 9.22.21 needs $M \ge 2$ and $\mu < \lambda^2$. The action of $\psi$ in Remark 9.22.32 is stated for $\Gamma_0$ only. The removal lemma of the referee report is a question here, not a lemma. No result of [Kuh19] is used.
- Compared with the research notes and the referee report, this section adds these points. Part 3 of Corollary 9.22.31. Part 3 of Example 9.22.21 for all $M \ge 1$ and all $\mu < \lambda$. The threshold $\theta$ in the loop of Lemma 9.22.26, so that Theorem 9.22.27 and Proposition 9.22.28 use one loop. The observation that Theorem 9.22.27 in this form decides Example 9.22.29, and that case (c) occurs there for $\mu > \lambda/2$, so Question 9.22.36 asks for some admissible $\mu$. The parity condition in part 2 of Example 9.22.19, with the check at $4g'$.
- No outside expert has read this section.
- Lemmas 9.22.10 and 9.22.11 are in Lean (tamnd/singularity-lean#1016 and #1012). Parts of Proposition 9.22.7 and of Lemmas 9.22.8, 9.22.13, 9.22.14 and 9.22.15 are in Lean (tamnd/singularity-lean#1012, #1016, #1028 and #1057). The form $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$ of Conjecture 9.22.35 is in Lean, as Corollary 9.31.3 (tamnd/singularity-lean#1057). The Lean lines give the details. None of the other statements of this section is in Lean.

### Notes and references

The material comes from the round 17 research notes on Target T5 and from the referee report on them. The research notes prove the independence of the subseries modulo $N$, the reduction of algebraic maximality to a statement about $B$, the generic point lemma, and the results on chains, monomials, quadratics, nondegenerate polynomials and pole chains. The referee report checks every step, repairs the loop and several conditions, and adds Proposition R17, Lemmas R17a to R17c and the removal question, which appear here as Proposition 9.22.28, Lemma 9.22.30, Corollary 9.22.31 and Question 9.22.36.

The main idea is a generic point. Expand $c \in B$ in powers of the tail $\Psi_M$ of $Y$. If the pair of lowest weight is of odd type and has a negative exponent, then it produces, for infinitely many $n$, a support point of $c_-$ that no other pair can reach, and the coefficient sum $S_g(c)$ at this point is not $0$. The cluster lemma and the $2$-adic lemma make "no other pair can reach" precise. The reduction loop removes the pairs of even type, and what is left is a narrow window of exponents.

Artin-Schreier defect extensions and their classification into dependent and independent ones are treated in [Kuh10b] and [Kuh-book]. Nart and Novacoski [NN25] give the root formula behind Lemmas 9.21.1 and 9.21.2, which this section uses throughout.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the maximal completeness of the Hahn fields $H_\Gamma$, and the lemma on pseudo-Cauchy sequences of transcendental type, in the form of Lemma 3.58.3, in Propositions 9.22.5 and 9.22.25 and in Lemma 9.22.30.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, for the fact that $h(K_0)$ is defectless, in the list of what this section does not prove.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: the notion of an independent Artin-Schreier defect extension, by content only, in Proposition 9.22.5.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, their uniqueness, and the defect of immediate extensions, in Propositions 9.22.5 and 9.22.7 and Remark 9.22.32.
- [NN25] E. Nart and J. Novacoski, Depth of Artin-Schreier defect towers, arXiv 2503.18827. Used: Lemma 3.13, the roots of Artin-Schreier equations in Hahn fields, through Lemmas 9.21.1 and 9.21.2.
