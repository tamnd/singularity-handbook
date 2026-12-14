---
title: Local monomialization
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Local monomialization

The notation of Chapters 13 to 17. Here $k$ is perfect, except in Section 17.6, valuations have rank one and are written as absolute values $\lvert\cdot\rvert$ trivial on $k$, and $\nu = -\log\lvert\cdot\rvert$ is the additive form (Sections 13.1 and 16.1). The letter $q$ always stands for a power $p^j$.

### Charts and monomialization

| Symbol | Meaning | Defined in |
|---|---|---|
| $\Omega$ | the big field $\kappa((t^{\mathbb R}))$, with $\kappa \supseteq k$ algebraically closed of infinite transcendence degree over $k$ | Section 13.1 |
| $\mathcal O_K$, $\mathfrak m_K$, $\kappa_K$, $\lvert K^\times\rvert$ | the valuation ring, its maximal ideal, the residue field and the value group of a valued field | Section 13.1 |
| valued function field | a finitely generated field over $k$ with a real absolute value trivial on $k$ | Section 13.1 |
| $F^h$, $\hat F$ | the henselization of a subfield $F$ inside $\Omega$, and its closure in $\Omega$ | Sections 13.1, 13.3 and 14.1 |
| $\operatorname{dist}(z, F)$ | $\inf_{c \in F}\lvert z - c\rvert$ | Sections 13.1 and 17.1 |
| $D(z, \rho)$, $D^-(z, \rho)$ | the closed and the open disc in $\Omega$ | Section 13.1 |
| $a \ge 0$, $a > 0$ | for $a \in \mathbb Z^r$: all $a_i \ge 0$, and all $a_i \ge 1$ | Section 13.1 |
| function field in $\Omega$ | a subfield of $\Omega$ finitely generated over $k$ on which $\lvert\cdot\rvert$ is nontrivial | Definition 13.1.1 |
| $\operatorname{rr}(K)$, $s(K)$, $\operatorname{cork}(K)$ | the rational rank, the residue transcendence degree and the corank of a valued function field | Definition 13.1.1 |
| $B$, $\mathfrak p_B$, $R_B$ | an affine model of $K$, its centre $\{b : \lvert b\rvert < 1\}$, and the local ring at the centre | Definition 13.1.3 |
| $C = (R; x; y; W)$ | a monomial chart, with monomial coordinates $x_i$, corank coordinates $y_j$ and residue coordinates $W_l$ | Definitions 8.3.4 and 13.1.4 |
| (C1) to (C4) | the four conditions on a monomial chart | Definition 13.1.4 |
| $R_C$ | the local ring of the chart $C$ | Definition 13.1.4 |
| $x^a$, $ex^a$ | $x_1^{a_1}\cdots x_r^{a_r}$, and a monomial of $C$, with $e \in R_C^\times$ and $a \in \mathbb Z^r$ | Definition 13.1.5 and Section 13.2 |
| adapted monomial | a monomial that lies in $R_C$ when its value is at most $1$, and in $x_1\cdots x_rR_C$ when its value is less than $1$ | Definition 13.1.5 |
| full monomial | $x_1\cdots x_r$ | Definition 13.1.5 |
| monomial denominators over $A$ | $A \subseteq R_C$, and every $f \in R_C$ has a monomial $b \in A$ with $fb \in A$ | Definition 13.1.6 |
| LM, $\mathrm{LM}_d(\Omega)$ | local monomialization of $K$; LM for every function field in $\Omega$ of transcendence degree $d$ | Definition 13.1.7 |
| $(U, x)^a$ | $U^{a_0}x_1^{a_1}\cdots x_r^{a_r}$ for $a \in \mathbb Z^{1 + r}$ | Section 13.2 |
| Hensel root over $A$ | the root of a monic $G \in A[X]$ near $\theta_0$ given by Newton iteration, when $\lvert G(\theta_0)\rvert < \lvert G'(\theta_0)\rvert^2$ | Definition 13.3.1 |
| unit Hensel datum | a polynomial $H$ with $\lvert H(0)\rvert < 1$ and $\lvert H'(0)\rvert = 1$, with its root in $D^-(0, 1)$ | Definition 13.3.1 |
| $d_1, \dots, d_n$ | the log-dual derivations of a chart, $d_i(z_j) = 0$ for $j \ne i$ and $d_i(z_i) = z_i$ or $1$ | Lemma 13.3.6 |
| Abhyankar valuation | an absolute value with $\operatorname{rr}(K) + s(K) = \operatorname{trdeg}_kK$ | Definition 13.4.1 |
| $w$, $v = w \circ \bar v$ | the rank one coarsening of a valuation $v$ of higher rank, and $v$ as composed of $w$ and a valuation $\bar v$ of $\kappa_w$ | Section 13.5 |

### The induction on transcendence degree

| Symbol | Meaning | Defined in |
|---|---|---|
| $\lVert g\rVert$ | $\max_i\lvert g_i\rvert$ for a polynomial $g = \sum_ig_iY^i$ over $\Omega$ | Section 14.1 |
| tower $k \subset l \subset L$ | function fields in $\Omega$ with $\operatorname{trdeg}_kL = \operatorname{trdeg}_kl + 1$; it lies over $K$ if $L^h = K^h$ | Definition 14.1.5 |
| $(l, T)$ | a terminal pair for $K$: $l(T)^h = K^h$, with the same rational rank and residue transcendence degree, and $\operatorname{trdeg}_kl + 1 = \operatorname{trdeg}_kK$ | Definition 14.2.1 |
| $(l, U)$ | a one variable state, or state | Definition 14.3.1 |
| $\delta$ | the distance $\operatorname{dist}(U, l)$ of a state | Definition 14.3.1 |
| $\mathrm{OV}_d$ | the one variable property | Definition 14.3.2 |
| $\mathrm T_n$, Statement T | terminal pairs under bounded derivations | Statement 17.2.9 |

### The one variable step

| Symbol | Meaning | Defined in |
|---|---|---|
| $B_l(U)$ | the disc of a state, the $z$ with $\lvert U - z\rvert < \lvert U - c\rvert$ for every $c \in l$ | Definition 15.1.1 |
| $\operatorname{pot}(l, U, \psi)$ | the potential, the number of zeros of $\psi$ in $B_l(U)$ | Definition 15.1.2 |
| $\operatorname{rds}(l, \psi)$ | the root degree sum $\sum_\tau[l^h(\tau) : l^h]$ over the zeros of $\psi$ | Definition 15.1.2 |
| $\mu(l, U, \psi)$ | the measure, ordered lexicographically in $\mathbb N^2$ | Definition 15.1.2 |
| resolving chart | a chart of $l(U)$ with monomial denominators over $A[U]$ in which $\Psi$ and $\psi(U)$ are monomials | Definition 15.2.1 |
| small integral, small chart | $h$ has coefficients of value at most $1$ and $\lvert h(U)\rvert < 1$; $h(U)$ is a multiple of the full monomial | Definition 15.2.2 |
| $\mathrm{RC}(l, U, \psi)$ | the existence of small resolving charts | Definition 15.2.2 |
| open disc witness | a monic polynomial over $E$ with all roots in $D^-(U, \operatorname{dist}(U, E))$ | Definition 15.3.1 |
| level $j$ approximant | an $a \in E$ with $\lvert U^q - a\rvert < \rho^q$, $q = p^j$ | Definition 15.3.2 |
| minimal power approximation | a pair $(a, j)$ with $j$ least | Definition 15.3.3 |
| $f^{[i]}$ | the Hasse derivatives of a polynomial, $f(a + X) = \sum_if^{[i]}(a)X^i$ | Section 15.4 |
| isolated simple root | a simple root at distance at least $\rho$ from the other roots | Definition 15.4.1 |
| $(a, j)$, (K1) to (K4) | a Krasner pair for a state, and its four conditions | Definition 15.4.2 |
| (T), (W-out), (W-in) | the tame case and the two wild cases of a Krasner pair | Definition 15.4.3 |
| independent, dependent defect | $\sup\nu(\vartheta - F) = 0$, and $\sup\nu(\vartheta - F) < 0$, for an Artin-Schreier defect extension | Definition 16.1.1 |
| $m(\psi, a, r)$ | the MacLane degree, read off from the $q$-adic expansion $\sum_kP_k(X^q - a)^k$ | Definition 16.3.1 |
| thickness constant | a constant $C$ with $\lvert\sum_\alpha c_\alpha^px^\alpha\rvert \ge C\max_\alpha\lvert c_\alpha^px^\alpha\rvert$ | Definition 16.4.1 |
| outside data | the exchange exponents, the new coordinate $x'$, the dominant indices $N_0$, the residual polynomial $\bar\psi'$ and the exchanged field $l'_0$ | Definition 16.5.3 |
| Statement O, Statement X | the outside step and the inside step | Statements 16.5.6 and 16.6.4 |
| $T$, $\tilde a$, $\sigma$ | the normalized inside state at $(c, b)$ | Definition 16.6.1 |
| $l'_i$, $\Phi_i$, $w_0$ | the exchanged field, the exchange polynomial and the exchange point in direction $i$ | Definition 16.6.2 |

### Derivations

| Symbol | Meaning | Defined in |
|---|---|---|
| bounded derivations | every $D \in \operatorname{Der}_k(L)$ has $\lvert Dg\rvert \le B\lvert g\rvert$ for some $B$ | Definition 17.1.1 |
| $M_i$, $C_i$, $\varrho_i$ | $k(t_j : j \ne i)$, its algebraic closure in $\Omega$, and the coordinate distance $\operatorname{dist}(t_i, C_i)$ | Definition 17.1.3 |
| absolutely thick | every absolute derivation of $K$ is bounded | Definition 17.6.1 |
