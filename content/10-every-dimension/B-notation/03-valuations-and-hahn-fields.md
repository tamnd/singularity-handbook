---
title: Valuations and Hahn fields
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Valuations and Hahn fields

The notation of Chapters 4 and 5. Valuations are written additively in Chapter 4. From Chapter 5 on a rank one valuation $v$ is mostly written multiplicatively as the absolute value $\lvert a\rvert = e^{-v(a)}$, and both forms are used.

### Valuations

| Symbol | Meaning | Defined in |
|---|---|---|
| $\mathcal O$, $\Gamma$, $v$ | a valuation ring of $K$, its value group $K^\times/\mathcal O^\times$ and its valuation $K \to \Gamma \cup \{\infty\}$ | Definition 4.1.1 |
| $\mathcal O_v$, $\mathfrak m_v$, $\Gamma_v$ | the valuation ring of $v$, its maximal ideal and the value group | Definition 4.1.1 |
| $\operatorname{rk}v$ | the rank, the number of proper convex subgroups of $\Gamma_v$ | Definition 4.1.2 |
| $\operatorname{rr}(v)$ | the rational rank $\dim_{\mathbb Q}(\Gamma_v \otimes \mathbb Q)$ | Definition 4.1.2 |
| $\kappa_v$ | the residue field $\mathcal O_v/\mathfrak m_v$ | Definition 4.1.3 |
| $s(v)$ | the residue transcendence degree $\operatorname{trdeg}_k\kappa_v$ | Definition 4.1.3 |
| $\operatorname{cork}(v)$ | the corank $\operatorname{trdeg}_kK - \operatorname{rr}(v) - s(v)$ | Definition 4.3.1 |
| $e(w/v)$, $f(w/v)$ | the ramification index $(\Gamma_w : \Gamma_v)$ and the inertia degree $[\kappa_w : \kappa_v]$; also $e(L/K)$, $f(L/K)$ | Definition 4.4.1 |
| $d(L/K)$ | the defect | Definition 4.4.2 |
| $K^s$ | a separable closure of $K$ | Definition 4.5.1 |
| $(K^h, v^h)$ | the henselization of $(K, v)$ | Definition 4.5.1 |
| $G^Z$, $G^T$, $G^V$ | the decomposition, inertia and ramification groups | Definitions 4.5.1 and 4.5.2 |
| $K^Z$, $K^T$, $K^V$ | the decomposition, inertia and ramification fields | Definition 4.5.2 |
| $(a_\rho)_{\rho < \lambda}$, $\gamma_\rho$ | a pseudo-Cauchy sequence and its values $\gamma_\rho = v(a_{\rho+1} - a_\rho)$ | Definition 4.6.1 |
| $\tilde\Gamma$ | the divisible hull $\Gamma_v \otimes \mathbb Q$ | Section 4.7 |
| $\delta = (\Lambda^L, \Lambda^R)$ | a cut of $\tilde\Gamma$, with lower set $\Lambda^L$ and upper set $\Lambda^R$ | Section 4.7 |
| $\beta^-$, $H^-$, $\delta + \beta$ | the cut just below $\beta \in \tilde\Gamma$, the cut just below a convex subgroup $H$, and a translated cut | Section 4.7 |
| $w(a - K)$ | the set of values $w(a - c)$, $c \in K$ | Definition 4.7.1 |
| $\operatorname{dist}(a, K)$ | the distance of $a$ from $K$, a cut of $\tilde\Gamma$ | Definition 4.7.1 |

### Hahn fields and non-archimedean analysis

| Symbol | Meaning | Defined in |
|---|---|---|
| $\kappa((t^\Gamma))$ | the Hahn field of formal sums with well ordered support | Definition 5.1.1 |
| $\operatorname{supp}a$, $v(a)$ | the support of $a$ and its least element | Definition 5.1.1 |
| $\operatorname{lc}(a)$, $\operatorname{lt}(a)$ | the leading coefficient $a_{v(a)}$ and the leading term $\operatorname{lc}(a)t^{v(a)}$ | Definition 5.1.2 |
| hypothesis A | $\Gamma_v$ is $p$-divisible and every equation $X^{p^n} + b_{n-1}X^{p^{n-1}} + \dots + b_0X + b = 0$ over $\kappa_v$ has a root in $\kappa_v$ | Definition 5.2.1 |
| $\hat\Omega$ | the universal field $\kappa((t^{\mathbb R}))$, with $\lvert f\rvert = e^{-\min\operatorname{supp}f}$ | Definitions 5.2.2 and 20.2.1 |
| $c^d$ | $c_1^{d_1}\cdots c_N^{d_N}$ for $c \in \mathbb R_{>0}^N$ and $d \in \mathbb N^N$ | Definitions 5.2.3 and 20.2.3 |
| Gauss tuple | a tuple $a$ with $\lvert P(a)\rvert = \max_d\lvert P_d\rvert c^d$ for all polynomials $P$ over $L$ | Definitions 5.2.3 and 20.2.3 |
| $\operatorname{dist}(U, E)$ | $\inf_{c \in E}\lvert U - c\rvert$ | Section 5.3; again Section 13.1 |
| $M^{\mathrm{perf}}$, $\bar M$ | the perfect closure and the algebraic closure of a subfield $M$ in $\hat\Omega$ | Section 5.3 |
| $\operatorname{NP}(f)$ | the Newton polygon, the lower boundary of the convex hull of the points $(i, v(a_i))$ | Definition 5.3.1 |
| $\lVert f\rVert_r$, $\lVert f\rVert$ | the Gauss norm $\max_i\lvert a_i\rvert r^i$, and $\lVert f\rVert_1$ | Definition 5.3.1 |
| $I_r(f)$, $i_r(f)$ | the largest and the smallest index at which the Gauss norm is attained | Definition 5.3.1 |
| $D(a, r)$, $D^-(a, r)$ | the closed and the open disc of centre $a$ and radius $r$ | Definition 5.3.2 |
| $\operatorname{kr}_K(\alpha)$ | the Krasner radius, the least distance from $\alpha$ to another conjugate over $K$ | Section 5.3 |
| $K\{\tau\}$, $\tau$ | the ring of $p$-polynomials under composition, and $\tau = T^p$ in it | Definition 5.4.1 |
| $\wp_c$ | $\wp_c(T) = T^p - c^{p-1}T = c^p\wp(T/c)$ | Section 5.4 |
| $\rho_S(r)$ | the radius function $\max_i\lvert a_i\rvert r^{p^i}$ of an additive power series | Definition 5.4.3 |
