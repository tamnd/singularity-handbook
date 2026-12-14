---
title: Flows and stable charts
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Flows and stable charts

The notation of Chapters 18 to 21. Here $K/k$ is a function field with a rank one absolute value $\lvert\cdot\rvert$ trivial on $k$, and $n = \operatorname{trdeg}_kK$.

### Flows

| Symbol | Meaning | Defined in |
|---|---|---|
| $\theta$, $\theta_m$ | a Hasse-Schmidt map $K \to K[[t]]$, $\theta(g) = \sum_m\theta_m(g)t^m$ with $\theta_0 = \mathrm{id}$, and its coefficients | Definition 18.2.1 |
| $\theta^{(t)}$, $\theta^{(s + t)}$ | $\theta$ with the variable called $t$, and $\theta^{(t)}$ followed by $t \mapsto s + t$ | Section 18.2 |
| iterative | $\theta_m \circ \theta_l = \binom{m + l}{l}\theta_{m + l}$ for all $m$, $l$ | Definition 18.2.2 |
| $T_B$, $D_B^{(I)}$ | the Taylor map $K \to K[[X_b : b \in B]]$ of a finite $p$-basis $B$, and the Hasse derivatives along $B$ | Definitions 3.3.2 and 18.2.5 |
| $\theta_{b, \lambda}$ | the translation along $b$ with step $\lambda$: $b \mapsto b + \lambda t$, and $b' \mapsto b'$ for the other elements of $B$ | Definition 18.2.5 |
| $\lVert h\rVert_\Lambda$ | the Gauss norm $\sup_m\lvert h_m\rvert\Lambda^m$ of a power series | Definition 18.3.1 |
| $K[[t]]_\Lambda$ | the series with $\lVert h\rVert_\Lambda < \infty$ | Definition 18.3.1 |
| $r(\theta)$ | the radius of a Hasse-Schmidt map, the largest $\Lambda$ with $\lvert\theta_mg\rvert\Lambda^m \le \lvert g\rvert$ for all $g$ and $m$ | Definition 18.3.2 |
| approximate flow, (F1) to (F3) | the axioms of an approximate flow of radius $\Lambda$ | Definition 18.3.4 |
| approximate additive flow, (F4), (F5) | an approximate flow that also satisfies (F4) and (F5) | Definitions 8.3.3 and 18.3.4 |
| bounded derivation, thick | $\lvert Dg\rvert \le C\lvert g\rvert$ for all $g$; every derivation of $K$ is bounded | Definitions 8.3.2 and 18.4.3 |
| $\mathrm F_n(k)$, $\mathrm F_n$ | Statement F over $k$ in transcendence degree at most $n$, and the same for every F-finite $k$ | Sections 8.3 and 19.1 |
| $\mathrm F^{\mathrm{perf}}_n$ | $\mathrm F_n(k)$ for every perfect field $k$ of characteristic $p$ | Definition 19.1.1 |
| $\operatorname{rr}(v)$, $s(v)$, $\operatorname{cork}(v)$ | the rational rank, the residue transcendence degree and the corank $n - \operatorname{rr}(v) - s(v)$ | Section 19.1 |
| $e'(v)$, $s'(v)$ | the Frobenius numbers $\dim_{\mathbb F_p}\Gamma_v/p\Gamma_v$ and $\operatorname{pdeg}\kappa_v$ | Definition 19.2.3 |
| $\delta(v)$ | the Frobenius defect $n + \operatorname{pdeg}k - e'(v) - s'(v)$ | Definition 19.2.3 |
| $\tau^Ia_I^p$ | the components of $g = \sum_I\tau^Ia_I^p$ for a finite $p$-basis $\tau$ | Section 19.3 |
| $c$-near-orthogonal, orthogonal | a $p$-basis with $\lvert\tau^Ia_I^p\rvert \le c\lvert g\rvert$ for all $g$ and $I$; the case $c = 1$ | Section 19.3 |
| overconvergent | an approximate additive flow with $\lVert\theta(g)\rVert_{\Lambda'} < \infty$ on a finitely generated algebra, for some $\Lambda' > \Lambda$ | Section 19.3 |

### Charts at a point of the link

| Symbol | Meaning | Defined in |
|---|---|---|
| $A$, $\mathfrak p_A$, $R_A$ | an affine model of a valued function field $L$, its centre, and the local ring at the centre | Definition 20.1.1 |
| $\mathfrak m_R$, $\kappa(R)$ | the maximal ideal and the residue field of a local ring | Section 20.1 |
| $C = (R; z; y; w)$ | a monomial chart, with monomial coordinates $z_i$, non-monomial coordinates $y_j$ and residue coordinates $w_l$ | Definitions 8.3.4 and 20.1.2 |
| $\xi$, $n_l$ | the list $(z, y, w)$ of all coordinates; $n_l = \xi_l$ for a monomial coordinate and $n_l = 1$ otherwise | Section 20.1 |
| $ez^m$ | a monomial of a chart, with $e \in R^\times$ and $m \in \mathbb Z^r$ | Definition 20.1.4 |
| LM at all embeddings into $\Omega$ | $Q(L_0)$ has local monomialization for every $k$-embedding $Q$, isometric or not | Definitions 8.3.5 and 20.1.5 |
| $C'$ dominates $C$ | $C'$ has monomial denominators over $R_C$ and the monomial coordinates of $C$ are monomials of $C'$ | Definition 20.1.6 |
| $\operatorname{logJac}(C, C')$ | the logarithmic Jacobian of $C$ with respect to $C'$ | Definition 20.1.6 |
| full | some chart $C$ has $\lvert\operatorname{logJac}(C, C')\rvert$ bounded away from $0$ over the charts $C'$ dominating it | Definition 20.1.6 |
| $\sigma = (R; z; y; w)$ | a regular local chart | Definition 20.1.7 |
| coordinate translation $\alpha$ | a Hasse-Schmidt map with $\alpha(\xi_l) = \xi_l + n_lX$ that fixes the other coordinates and $k$ | Definition 20.1.7 |
| $\operatorname{cap}(\alpha)$ | the cap, a number in $(0, 1)$ attached to a coordinate translation | Definition 20.1.7 |
| $\operatorname{coeff}_e\alpha(f)$ | the coefficient of $X^e$ in $\alpha(f)$ | Definition 20.1.7 |
| $r(\alpha)$ | the radius, the supremum of the $\rho$ at which $\alpha$ is norm-nonincreasing | Definitions 18.3.2 and 20.1.7 |
| tight at $\rho$ | norm-nonincreasing at $\rho$, with equality for some $f \ne 0$ and $e \ge 1$ | Definition 20.1.7 |
| $\ell_m$, $q_m$ | the primes $\ell_1 < \ell_2 < \cdots$ different from $p$, and $q_m = 1 - 1/\ell_m$, the exponents of the point $y = \sum_{m \ge 1}t^{q_m}$ of corank one | Examples 18.3.9 and 20.1.10 |
| $P_m$ | the key polynomials of that point: $P_0 = Y$, and for $m \ge 1$ the minimal polynomial of $\sum_{i \le m}t^{q_i}$ over $k(x)$; $\lvert P_m(y)/P'_m(y)\rvert = e^{-q_{m+1}}$ | Example 20.1.10 |

### The model

| Symbol | Meaning | Defined in |
|---|---|---|
| $\hat\Omega$ | the model $\kappa((t^{\mathbb R}))$, with $\kappa$ algebraically closed of large transcendence degree over $k$ | Definition 20.2.1 |
| $\mathcal O$ | the valuation ring $\{f : \lvert f\rvert \le 1\}$ of $\hat\Omega$ | Section 20.2 |
| subfield, isometric automorphism | a field $k \subseteq L \subseteq \hat\Omega$ with the restricted absolute value; an automorphism $g$ with $\lvert g(f)\rvert = \lvert f\rvert$ | Definitions 8.3.5 and 20.2.1 |
| $\lVert P\rVert_c$, $\lVert P\rVert$ | $\max_d\lvert P_d\rvert c^d$, and the case $c = (1, \dots, 1)$ | Definition 20.2.3 |
| Gauss tuple of radii $c$ | a tuple $a$ with $\lvert P(a)\rvert = \lVert P\rVert_c$ for every $P$ over $F$ | Definitions 8.3.5 and 20.2.3 |
| large over $k$ | isometric embeddings of small subfields extend, and Gauss tuples of all radii exist | Definition 20.2.3 |
| $F^h$ | the henselization in $\hat\Omega$, the separable algebraic elements that are limits of elements of $F$ | Definitions 8.3.5 and 20.2.5 |
| Hensel root, Hensel closed | a root $\vartheta$ of a monic $G$ with $\lvert G'(\vartheta)\rvert = 1$ near an element of $D$; a ring closed under inverses of units and Hensel roots | Definition 20.2.5 |
| $\operatorname{Hens}(D)$ | the Hensel closure of a subring $D \subseteq \mathcal O$ | Definition 20.2.5 |
| $H(C, a)$ | $\operatorname{Hens}(R[a])$ for a chart $C$ with local ring $R$ and a Gauss tuple $a$ of radius $1$ | Definition 20.2.5 |
| near the identity on $k$ | $\lvert g(c) - c\rvert \le \vartheta$ on $k$ for some $\vartheta < 1$ | Definitions 8.3.5 and 20.2.7 |
| generic flow over $(L, a)$ | an isometric automorphism near the identity on $k$ that fixes the $a_i$ and preserves $L(a)^h$ | Definitions 8.3.5 and 20.2.7 |
| move, near embeddings | the embedding $j \circ g\vert_L$ along a Gauss tuple $a'$; embeddings with $\lvert Q'(f) - Q(f)\rvert \le \vartheta\lvert f\rvert$ | Definition 20.2.7 |
| $a' *_c a''$ | $(a'_i + a''_i + c_ia'_ia''_i)_i$, the group law with constant $c$ | Definition 20.2.7 |
| torus flow for $T_i$ over $L_0$ | a generic flow fixing $L_0$ and the other $T_{i'}$, with $g(T_i) = T_i(1 + a_l)$ | Definition 20.2.7 |

### Stability and the known cases

| Symbol | Meaning | Defined in |
|---|---|---|
| stable at $C$ | $g(H(C, a)) = H(C, a)$ and $g(z_i)/z_i \in H(C, a)$ for every monomial coordinate $z_i$ | Definitions 8.3.5 and 20.3.1 |
| toric refinement $C' = (R'; z'; y; w')$ | a chart with the same non-monomial coordinates $y$, with $\lvert z'_j\rvert < 1$ and $z_i = \prod_jz'^{M_{ij}}_j$, and with $R'$ the local ring of $R[z']$ at its centre | Definition 20.3.2 |
| $M$, $N$ | the exponent matrix of a toric refinement, in $\mathbb N^{r \times r}$ with $\det M = \pm1$, and $N = M^{-1}$, so that $z'_j = \prod_iz_i^{N_{ji}}$ | Definition 20.3.2 |
| near the identity on $k$, for embeddings | an isometric embedding $\sigma$ of a subfield $F \supseteq k$ with $\lvert\sigma(c) - c\rvert \le \vartheta$ for all $c \in k$, for some $\vartheta < 1$ | Definition 20.3.6 |
| $\alpha'$ | the extension of a coordinate translation $\alpha$ of $K$ to $K(u)$ that fixes the new variables $u$ | Section 8.3, Statement C and Section 20.4 |
| $\beta_u$, rescaled translation | $\beta_u(f) = \alpha'(f)(uX) = \sum_eu^e\operatorname{coeff}_e\alpha'(f)\,X^e$ | Section 20.4 |
| integral, visible | at a chart $C = (R; z; y; w)$: $\beta_u(R) \subseteq R[[X]]$ and $\beta_u(z_i)/z_i \in R[[X]]$; some coefficient of index $e \ge 1$ of some $\beta_u(f)$, $f \in R$, or of some $\beta_u(z_i)/z_i$ has absolute value $1$ | Section 20.4 and clauses (3b), (3c) of Statement C |
| $c_{\max}$ | $\min(\operatorname{cap}(\alpha), \gamma\lvert x\rvert)$, the largest radius that clause (3a) allows for the translation along $y$ at the point of corank one | Worked example 20.4.6 and Example 21.2.3 |
| level $m$ | a radius $c > \lvert x\rvert$ is at level $0$ if $c > \lvert y\rvert$, and at level $m \ge 1$ if $e^{-q_{m+1}} < c < e^{-q_m}$ | Worked example 20.4.6 and Example 21.2.3 |

### Statement C

| Symbol | Meaning | Defined in |
|---|---|---|
| $\mathrm C_n(k)$, $\mathrm C_n$ | Statement C over $k$ in transcendence degree at most $n$, and the same for every F-finite $k$ | Sections 8.3 and 21.1 |
| $d$, $u$, $c$ | the number of new variables, the new variables $u = (u_1, \dots, u_d)$, a Gauss tuple over $K(a)$, and their radii $c \in (0, 1)^d$ | Statement C (Sections 8.3 and 21.1) |
| $\ell$ | the map $\{1, \dots, m\} \to \{1, \dots, d\}$ that assigns a new variable to each translation | Statement C (Sections 8.3 and 21.1) |
| $g'_t$, $\theta_b$ | the flows of the conclusion: $g'_t$ agrees with $g_t$ on $K$ and fixes $u$; $\theta_b$ is a torus flow for $u_b$ over $K$ | Statement C (Sections 8.3 and 21.1) |
| $\mathrm C^{\mathrm{perf}}_n$ | $\mathrm C_n(k)$ for every perfect $k$, with generic flows fixing $k$ | Definition 21.1.1 |
| $\mathcal D$, (H1) to (H6) | a datum of Statement C and its hypotheses | Section 21.1 and Definition 21.1.2 |
| solution | a tuple $(u, c, \ell, C, (g'_t), (\theta_b))$ that satisfies the conclusions (1) to (3) of Statement C | Definition 21.1.2 |
| corank of $\mathcal D$ | $\operatorname{cork}(K_0)$ | Definition 21.1.2 |
| $\rho_m$ | $\lvert x\rvert^{q_m} = e^{-q_m}$ at the point of corank one, so that $\rho_1 = \lvert y\rvert$ and $\rho_{m+1} = \lvert P_m(y)/P'_m(y)\rvert$ | Section 21.2 |
| $Q_b$ | the realization $f \mapsto \sum_e\operatorname{coeff}_e\alpha(f)\,b^e$ of a coordinate translation $\alpha$ at a Gauss element $b$ of radius $\rho < r(\alpha)$, an isometric $k$-embedding | Section 21.3 |
| $\varrho_l$ | the working radius $\min(\operatorname{cap}(\alpha_l), r(\alpha_l))$ of a translation | Section 21.3 |
| push | the replacement of $K_0$, after new Gauss variables $u$ are adjoined, by its image $Q(K_0) \subseteq K(u)$ under a $k$-embedding $Q$ that is not isometric | Section 21.3 |
