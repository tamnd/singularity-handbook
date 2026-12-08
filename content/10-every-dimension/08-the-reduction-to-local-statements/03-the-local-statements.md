---
title: The local statements
nodes: [SG0V10080C, SG0V10010H, SG0V10080D, SG0V10080E, SG0V10010J, SG0V10080F, SG0V10080G, SG0V10010K]
sources: [Kap42, HSDer, Mat86, KK05, Abh56]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The local statements

The method needs three facts about one valuation at a time. The first is that a rank one valuation can be monomialized: a finite set of functions becomes a set of monomials in a regular chart through which the valuation passes. The second concerns the valuations at which no derivation separates a direction: there one still wants a family of automorphisms, moving the valuation inside the set of points that cannot be told apart, and the substitute for the exponential of a derivation is an approximate additive flow. The third is that charts can be chosen stable under all the symmetries in play at once. This section states the three facts exactly, as Statements M, F and C. They are inputs of the main theorem. This chapter does not prove them, and nothing in this chapter or in Chapters 9 to 12 uses them except where a result says so in its hypotheses.

From now on $k$ is an F-finite field of characteristic $p > 0$ (Section 3.4). A *function field* over $k$ is a finitely generated field extension $K/k$. For a valuation $v$ of $K$ trivial on $k$ we write $\operatorname{rr}(v)$ for the rational rank of its value group, $\kappa_v$ for its residue field, and we recall Abhyankar's inequality $\operatorname{rr}(v) + \operatorname{trdeg}_k \kappa_v \le \operatorname{trdeg}_k K$ (Section 4.3). The valuation is *Abhyankar* if equality holds. When $v$ has rank one we fix an absolute value $|\cdot| = e^{-v(\cdot)}$, after choosing an embedding of the value group into $\mathbb R$.

### Statement M

The output of monomialization is a regular local ring through which the valuation passes, with coordinates in which the given functions are monomials. We fix the words.

**Definition 8.3.1 (affine model; monomial up to a unit).** Let $K/k$ be a function field and $V$ a valuation ring of $K$ with $k \subseteq V$. An *affine model in $V$* is a finitely generated $k$-subalgebra $A \subseteq V$ with fraction field $K$; its *centre* is the prime $\mathfrak m_V \cap A$. Let $R$ be a regular local ring with fraction field $K$ and regular system of parameters $u_1, \dots, u_N$. An element $\psi \in K^\times$ is a *unit times a Laurent monomial* in $u_1, \dots, u_N$ if $\psi = e\, u_1^{a_1} \cdots u_N^{a_N}$ with $e \in R^\times$ and $a \in \mathbb Z^N$.

Node: SG0V10080C · Lean: `Singularity.IsAffineModel`, `Singularity.T7RamifiedStep.IsUnitMonomial`

Lean: an affine model is `Singularity.IsAffineModel`, over any field extension $K/k$, with the centre `Singularity.valuationCenter` when $A \subseteq V$ and the local ring at the centre `Singularity.centerLocalRing`. A unit times a Laurent monomial is `Singularity.T7RamifiedStep.IsUnitMonomial`, for any commutative ring $R$ with a map to $K$, so in particular for the regular local ring of the definition.

*Example.* In $R = k[x,y]_{(x,y)}$ with the regular system of parameters $x, y$, the element $x^2y^{-1}(1 + x)$ is a unit times a Laurent monomial, since $1 + x$ is a unit of $R$.

*Non-example.* In the same ring, $x + y$ is not a unit times a Laurent monomial in $x, y$: such an element is a unit times $x^ay^b$ with $a, b \ge 0$ if it lies in $R$, by unique factorization, and $x + y$ is a prime element not associate to $x$ or $y$. It is, however, a monomial in the regular system of parameters $x, x + y$. The notion depends on the regular system of parameters, and Statement M lets us choose it.

**Statement M (monomialization of rank one valuations).** For $n \ge 0$, $\mathrm M_n(k)$ is the following assertion. Let $K/k$ be a function field with $\operatorname{trdeg}_k K \le n$, let $V$ be a valuation ring of $K$ of rank one with $k \subseteq V$, let $A \subseteq V$ be an affine model, and let $\Psi \subseteq K^\times$ be finite. Then there are an affine model $B \subseteq V$ with $A \subseteq B$ and a regular system of parameters $x_1, \dots, x_d$ of the local ring $B_{\mathfrak p}$ at the centre $\mathfrak p = \mathfrak m_V \cap B$, such that $B_{\mathfrak p}$ is regular and every $\psi \in \Psi$ is a unit of $B_{\mathfrak p}$ times a Laurent monomial in $x_1, \dots, x_r$, where $r = \operatorname{rr}(V)$ is the rational rank of $V$.

Node: SG0V10010H · Lean: `Singularity.RankOneMonomializationRatRankOver`

This is the form of Statement M given in Section 1.6, and it is the form that Part IV works with. Chapters 8 to 12 use only a weaker consequence: every $\psi \in \Psi$ is a unit of $B_{\mathfrak p}$ times a Laurent monomial in the whole regular system of parameters $x_1, \dots, x_d$. Whenever we apply Statement M in the reduction, this weaker form is all we use, so the reduction theorem of Section 8.5 holds with the weaker statement in place of $\mathrm M_n(k)$.

Statement M covers every rank one valuation, Abhyankar or not, and every F-finite ground field. Statement M with $\Psi$ empty is local uniformization of $V$. Taking $\Psi$ to contain generators of an ideal makes that ideal monomial at the centre of $V$. Chapter 13 states it again and proves it for Abhyankar valuations over perfect fields, and Part IV proves it over perfect fields from three further statements, O, X and T, which it does not prove. Over general F-finite fields it is open. Example 8.3.6 computes it in the simplest Abhyankar case.

### Statement F

Derivations are the infinitesimal symmetries of a function field, and the absolute value of a valuation measures how far they move functions. At most valuations some derivation is unbounded: it moves a function by much more than the function's own size. Part IV uses such a derivation to separate a direction and to monomialize. At the remaining valuations every derivation is bounded, derivations see nothing, and a different object is needed. Recall (Section 3.3) that $\operatorname{Der}(K)$ denotes the derivations of $K$ over its prime field; for a function field over an F-finite field it is a finite dimensional $K$-vector space with the basis dual to a $p$-basis of $K$.

**Definition 8.3.2 (bounded derivation, thick valuation).** Let $K/k$ be a function field and $v$ a nontrivial rank one valuation of $K$, trivial on $k$, with absolute value $|\cdot|$. A derivation $D \in \operatorname{Der}(K)$ is *bounded* if there is $C \ge 0$ with $|Dg| \le C|g|$ for all $g \in K$. The valuation $v$ is *thick* if every $D \in \operatorname{Der}(K)$ is bounded.

Node: SG0V10080D · Lean: `Singularity.IsAbsolutelyThick`

Since $\operatorname{Der}(K)$ has a finite basis, $v$ is thick as soon as the derivations of one basis are bounded.

*Example.* Let $k$ be perfect, $K = k(x)$ and $v = \operatorname{ord}_x$, with $|x| = e^{-1}$. Here $\{x\}$ is a $p$-basis, so every derivation is $h\,\partial_x$ with $h \in K$, and it is enough to bound $\partial_x$. Write $g = x^a u$ with $a \in \mathbb Z$ and $u$ a unit of $k[x]_{(x)}$. The derivative of an element $f/h$ of $k[x]_{(x)}$ is $(f'h - fh')/h^2$, again in $k[x]_{(x)}$, so $\partial_x g = a x^{a-1}u + x^a \partial_x u$ has $|\partial_x g| \le \max(|x|^{a-1}, |x|^a) = e\,|g|$. So $v$ is thick.

*Non-example.* Let $k$ be perfect and $s = \sum_{j \ge 1} x^{j!} \in k[[x]]$, with partial sums $s_N = \sum_{j \le N} x^{j!}$. We show that $s$ is transcendental over $k(x)$. Suppose $F \in k[x][Y]$ is nonzero, of degree $d$ in $Y$, with $F(x, s) = 0$. From $F(x, Y) - F(x, Z) = (Y - Z)H(x, Y, Z)$ we get that $F(x, s_N) = F(x, s_N) - F(x, s)$ is divisible by $s_N - s$ in $k[[x]]$, so $\operatorname{ord}_x F(x, s_N) \ge (N + 1)!$. The $s_N$ are pairwise distinct polynomials, so at most $d$ of them are roots of $F$ (and none if $d = 0$, since then $F(x, s) = F \ne 0$). For the other $N$, $F(x, s_N)$ is a nonzero polynomial of degree at most $\deg_x F + d\cdot N!$, so $(N+1)! \le \deg_x F + d \cdot N!$, that is $N!\,(N + 1 - d) \le \deg_x F$, which fails for large $N$. Hence $x \mapsto x$, $y \mapsto s$ defines an embedding $K = k(x, y) \to k((x))$, and $v = \operatorname{ord}_x$ restricts to a discrete rank one valuation of $K$, trivial on $k$, with residue field $k$; it is not Abhyankar, since $1 + 0 < 2$. The set $\{x, y\}$ is a $p$-basis of $K$, and the dual derivation $\partial_y$ satisfies $\partial_y(y - s_N) = 1$, while $|y - s_N| = |s - s_N| = e^{-(N+1)!}$. So $\partial_y$ is unbounded and $v$ is not thick.

At a thick valuation one wants a symmetry that moves the valuation a little, without changing it, inside the set of valuations that agree with it on everything one can see. In characteristic $0$ the exponential $\exp(tD)$ of a bounded derivation is such a symmetry, an action of a small disc of the additive group. In characteristic $p$ the exponential does not exist. Its replacement is a Hasse-Schmidt map: a ring homomorphism $\theta \colon K \to K[[t]]$, $\theta(g) = \sum_{m \ge 0} \theta_m(g)t^m$, with $\theta_0$ the identity [HSDer]. Its coefficients are additive and satisfy $\theta_m(gh) = \sum_{i + j = m} \theta_i(g)\theta_j(h)$, so $\theta_1$ is a derivation. A Hasse-Schmidt map is not required to fix $k$. Over a perfect $k$ it does so automatically: every $c \in k$ is $d^{p^e}$ for some $d \in k$ and every $e$, and $\theta(c) = \theta(d)^{p^e} \in c + t^{p^e}K[[t]]$, so $\theta_m(c) = 0$ for all $m \ge 1$. The definition below asks that $\theta$ moves every function by less than its size on a disc of radius $\Lambda$, that this radius is sharp, and that $\theta$ is additive up to an error smaller than the functions themselves.

**Definition 8.3.3 (approximate additive flow).** Let $K/k$ be a function field with a nontrivial rank one absolute value $|\cdot|$ trivial on $k$, and let $\Lambda > 0$. A Hasse-Schmidt map $\theta$ of $K$ is an *approximate additive flow of radius $\Lambda$* if:

- (F1) $|\theta_m g|\,\Lambda^m < |g|$ for all $g \in K^\times$ and $m \ge 1$;
- (F2) there is $c_0 < 1$ with $\bigl|\theta_m\theta_l g - \binom{m+l}{l}\theta_{m+l} g\bigr|\,\Lambda^{m+l} \le c_0|g|$ for all $g \in K$ and $m, l \ge 0$;
- (F3) for every $\Lambda_1 > \Lambda$ there are $g \in K^\times$ and $m \ge 1$ with $|\theta_m g|\,\Lambda_1^m \ge |g|$;
- (F4) $|\theta_m g|\,\Lambda^m \to 0$ as $m \to \infty$, for each $g \in K$;
- (F5) there is a $p$-basis $\mathcal B$ of $K$ with $\theta(b) \in K[t]$ for every $b \in \mathcal B$.

Node: SG0V10080E · Lean: `Singularity.IsApproximateAdditiveFlow`

Condition (F1) says that $\theta$ moves every function by less than its size on the closed disc of radius $\Lambda$, so that it does not change the valuation. Condition (F3) says that $\Lambda$ is the largest such radius. Condition (F2) is the group law of the additive group up to an error, and (F5) ties $\theta$ to the algebraic structure of $K$. A Hasse-Schmidt map with $\theta_m\theta_l = \binom{m+l}{l}\theta_{m+l}$ for all $m, l$ is called *iterative*; it satisfies (F2) with $c_0 = 0$.

*Non-examples.* The identity satisfies (F1), (F2), (F4) and (F5) for every $\Lambda$, and fails (F3). The translation $\theta(g) = g(x + t)$ on $K = k(x)$, $k$ perfect, with $v = \operatorname{ord}_x$ and $|x| = e^{-1}$, is iterative, and its coefficients are the Hasse derivatives $D^{(m)}$, with $D^{(m)}x^a = \binom{a}{m}x^{a-m}$ for $a \in \mathbb Z$. For $\Lambda \ge e^{-1}$, (F1) fails at $g = x$, $m = 1$, since $|\theta_1 x|\Lambda = \Lambda \ge |x|$. For $\Lambda < e^{-1}$, (F3) fails: the Hasse derivatives preserve $k[x]_{(x)}$, because $\theta$ maps a unit $h$ of $k[x]_{(x)}$ to $h(x + t)$, a unit of $k[x]_{(x)}[[t]]$; hence $|D^{(m)}g| \le e^m|g|$ for all $g$, by the Leibniz rule applied to $g = x^a u$, and for $\Lambda < \Lambda_1 < e^{-1}$ we get $|\theta_m g|\Lambda_1^m \le (e\Lambda_1)^m|g| < |g|$. So the translation has no radius at all: its natural radius $|x|$ is attained. This is what happens along a coordinate of a monomial chart, and at Abhyankar valuations the exact translations of such coordinates take the place of flows.

*Example.* Let $k$ be perfect, let $\ell_1 < \ell_2 < \cdots$ be the primes different from $p$ and $q_m = 1 - 1/\ell_m$. In the Hahn field $\kappa((t^{\mathbb R}))$ of Section 5.1, with $|t| = e^{-1}$, put $x = t$ and $y = \sum_{m \ge 1} t^{q_m}$, and let $K = k(x, y)$ with the restricted absolute value. The Hasse-Schmidt map with $\theta(x) = x$ and $\theta(y) = y + t$, where $t$ is now the variable of $K[[t]]$ and not the element $x$ of the Hahn field, is an approximate additive flow of radius $e^{-1}$; it is iterative, so (F2) holds with $c_0 = 0$, and (F5) holds with $\mathcal B = \{x, y\}$. Exercise 8.7.7 asks for the proof of (F1), (F3) and (F4), and Chapter 18 gives it in detail. The point is that $y$ is approximated by the elements $\sum_{m \le M} t^{q_m}$, algebraic over $k(x)$, with $|y - \sum_{m \le M} t^{q_m}| = e^{-q_{M+1}}$, and these distances decrease to $e^{-1}$ without reaching it.

**Statement F (approximate additive flows).** For $n \ge 0$, $\mathrm F_n(k)$ is the following assertion. Let $K/k$ be a function field with $\operatorname{trdeg}_k K \le n$ and $v$ a nontrivial rank one valuation of $K$, trivial on $k$, that is thick and not Abhyankar: $\operatorname{rr}(v) + \operatorname{trdeg}_k \kappa_v < \operatorname{trdeg}_k K$. Then there are $\Lambda > 0$ and a Hasse-Schmidt map $\theta$ of $K$ that is an approximate additive flow of radius $\Lambda$ for $|\cdot|_v$.

Node: SG0V10010J · Lean: `Singularity.ApproximateAdditiveFlowOver`

The two hypotheses on $v$ divide the work among the parts of the book. At an Abhyankar valuation no flow is needed: Statement M holds there over a perfect field (Chapter 13), and the coordinates of a monomial chart carry exact translations. At a valuation that is not thick, an unbounded derivation separates a direction, and Part IV uses it directly (Chapter 17); the non-example after Definition 8.3.2 is such a valuation. Statement F is about the remaining valuations, and the example after Definition 8.3.3 is one of them (Section 18.3 shows that it is not Abhyankar, and Example 17.2.6 shows that it is thick, so Statement F applies to it).

### Statement C

The third statement is about charts that are stable under several symmetries at once. It is formulated inside a large Hahn field, in which every valued function field embeds, because there the symmetries become honest automorphisms rather than formal power series. Its statement needs the vocabulary of Chapter 20. We give the definitions here in condensed form, with one example each, and Chapter 20 repeats them with the examples that explain them. Nothing in Chapters 8 to 12 uses more of them than this.

Let $L$ be a function field over $k$ with a rank one absolute value $|\cdot|$ trivial on $k$. We write $\operatorname{rr}(L)$, $\kappa_L$ and $\operatorname{cork}(L) = \operatorname{trdeg}_k L - \operatorname{rr}(L) - \operatorname{trdeg}_k \kappa_L$ for the rational rank, the residue field and the corank. An *affine model* of $L$ is an affine model in the valuation ring of $|\cdot|$ in the sense of Definition 8.3.1, and $R_A$ is its local ring at the centre.

**Definition 8.3.4 (charts).** Let $L$ be as above.

1. A *monomial chart* of $L$ is a tuple $C = (R; z_1, \dots, z_r; y_1, \dots, y_c; w_1, \dots, w_s)$ in which $R = R_A$ for an affine model $A$, $z_i, y_j \in \mathfrak m_R$ and $w_l \in R$, such that (C1) $\mathfrak m_R = (z, y)$; (C2) $|z_1|, \dots, |z_r|$ are multiplicatively independent and $r = \operatorname{rr}(L)$; (C3) the residues $\bar w_l$ are algebraically independent over $k$, $s = \operatorname{trdeg}_k \kappa_L$, and the residue field of $R$ is separable algebraic over $k(\bar w)$; (C4) $r + c + s = \operatorname{trdeg}_k L$. The $z_i$ are the *monomial coordinates*, the $y_j$ the *non-monomial coordinates* and the $w_l$ the *residue coordinates*. Conditions (C2) to (C4) give $c = \operatorname{cork}(L)$.
2. A *monomial* of $C$ is $f = e z^m$ with $e \in R^\times$ and $m \in \mathbb Z^r$. It is *adapted* if $f \in R$ when $|f| \le 1$, and $f/(z_1 \cdots z_r) \in R$ when $|f| < 1$. The chart $C$ has *monomial denominators* over a subring $A' \subseteq L$ if $A' \subseteq R$ and every $f \in R$ has a monomial $b \in A'$ of $C$ with $fb \in A'$.
3. $L$ has *local monomialization* if for every affine model $A$ and every finite $\Psi \subseteq L^\times$ there is a monomial chart with monomial denominators over $A$ in which every $\psi \in \Psi$ is an adapted monomial. A chart $C'$ *dominates* $C$ if $C'$ has monomial denominators over $R$ and every $z_i$ is a monomial of $C'$. The field $L$ is *full* if some monomial chart $C$ has the property that the logarithmic Jacobian determinants of the coordinates of $C$ with respect to those of the charts $C'$ dominating $C$ are bounded away from $0$ in absolute value. Here the logarithmic Jacobian of $C$ with respect to $C'$ is the determinant of the matrix that expresses the logarithmic differentials of the coordinates of $C$ in those of $C'$ (Definition 20.1.6); the logarithmic differentials are taken in $\Omega_{L/k}$, where the differentials of the coordinates of a chart form a basis (Lemma 20.1.3 (c)), so no $p$-basis of $k$ enters. Over a perfect field it has absolute value at most $1$ when $C'$ dominates $C$ (Proposition 20.4.7); the inverse determinant has absolute value at least $1$ for every dominating chart, so the condition on it would be empty.
4. A *regular local chart* of $L$ is a tuple $\sigma = (R; z; y; w)$ as in part 1 with (C1), $z_i \ne 0$, $|z_i| < 1$, $|y_j| < 1$, the residue condition of (C3) without the equality $s = \operatorname{trdeg}_k \kappa_L$, and $r + c + s = \operatorname{trdeg}_k L$. For a coordinate $\xi_l$ of $\sigma$ put $n_l = \xi_l$ if it is a monomial coordinate and $n_l = 1$ otherwise. A *coordinate translation* along $\xi_l$ is the Hasse-Schmidt map $\alpha$ of $L$, in one variable $X$, that fixes $k$ and the other coordinates and sends $\xi_l$ to $\xi_l + n_l X$, together with a number $\operatorname{cap}(\alpha) \in (0, 1)$, its *cap*. It is *norm-nonincreasing at* $s > 0$ if $|\operatorname{coeff}_e \alpha(f)|\, s^e \le |f|$ for all $f \in L$ and $e \ge 0$.

Node: SG0V10080F · Lean: none

Lean: for subfields $L$ of $\hat\Omega$ with its absolute value: (1) `Singularity.Charts.IsMonomialChart`; (2) `Singularity.Charts.IsMonomial`, `Singularity.Charts.IsAdapted` and `Singularity.Charts.HasMonomialDenominators`; (3) `Singularity.Charts.HasLM`, `Singularity.Charts.Chart.Dominates` and `Singularity.Charts.IsFull`, where fullness is asked through $k$-derivations of $L$ dual to the coordinates, so over an imperfect $k$ fewer fields are full; (4) `Singularity.Charts.IsRegularLocalChart`, `Singularity.Charts.IsCoordinateTranslation` and `Singularity.Charts.IsNormNonincreasingAt`. An abstract $L$ reaches this setting through an isometric embedding into $\hat\Omega$ (Theorem 5.2.5(a)), which is not in Lean.

*Example.* For the monomial valuation of E4 on $k(x, y)$, with $|x| = e^{-1}$ and $|y| = e^{-\sqrt 2}$, the tuple $(k[x,y]_{(x,y)}; x, y; ;)$ is a monomial chart: $\sqrt 2$ is irrational, so $|x|, |y|$ are multiplicatively independent, and $r = 2 = \operatorname{trdeg}_k K$. The monomial $x^2y$ is adapted, since it lies in $R$ and $x^2y/(xy) = x \in R$. The translation along $x$ is $\alpha(x) = x(1 + X)$, $\alpha(y) = y$.

*Non-example.* In the same chart the monomial $y^2x^{-2}$ has absolute value $e^{2 - 2\sqrt 2} < 1$ but does not lie in $R$, so it is not adapted. For the valuation of the example after Definition 8.3.3, the tuple $(k[x,y]_{(x,y)}; x, y; ;)$ is not a monomial chart: $|y| = e^{-q_1} = |x|^{q_1}$ with $q_1$ rational, so (C2) fails.

The symmetries live in a Hahn field. Let $\kappa \supseteq k$ be an algebraically closed field whose transcendence degree over $k$ is uncountable and larger than the cardinality of $k$, and let $\hat\Omega = \kappa((t^{\mathbb R}))$ be the Hahn field of Section 5.1, with $|f| = e^{-\min \operatorname{supp} f}$. It is algebraically closed and maximally complete, and every function field over $k$ with a rank one absolute value trivial on $k$ has an isometric $k$-embedding into it (Section 5.2, after Kaplansky [Kap42]).

**Definition 8.3.5 (Gauss tuples, generic flows, stability).** A *subfield* is a field $k \subseteq L \subseteq \hat\Omega$ with the restricted absolute value, and an *isometric automorphism* is an automorphism $g$ of $\hat\Omega$ with $|g(f)| = |f|$ for all $f$.

1. A subfield $K_0$ finitely generated over $k$ has *local monomialization at all embeddings* if $Q(K_0)$ has local monomialization for every $k$-embedding $Q \colon K_0 \to \hat\Omega$, isometric or not.
2. A tuple $a \in \hat\Omega^N$ is a *Gauss tuple of radii* $c \in \mathbb R_{>0}^N$ over a subfield $L$ if $|P(a)| = \max_d |P_d|\,c^d$ for every polynomial $P = \sum_d P_d Y^d \in L[Y_1, \dots, Y_N]$. A Gauss tuple is algebraically independent over $L$.
3. For a subfield $F$, the *henselization* $F^h$ is the set of elements of $\hat\Omega$ separable algebraic over $F$ that are limits of elements of $F$. For a subring $D$ with $|D| \le 1$, a *Hensel root* over $D$ is a root $\vartheta$ of a monic $G \in D[Z]$ with $|G'(\vartheta)| = 1$ and $|\vartheta - \vartheta_0| < 1$ for some $\vartheta_0 \in D$, and $\operatorname{Hens}(D)$ is the smallest subring of $\hat\Omega$ that contains $D$ and is closed under inverses of elements of absolute value $1$ and under Hensel roots. For a monomial chart $C$ and a Gauss tuple $a$ of radius $1$, $H(C, a) = \operatorname{Hens}(R[a])$.
4. An isometric automorphism $g$ is *near the identity on $k$* if there is $\vartheta < 1$ with $|g(c) - c| \le \vartheta$ for all $c \in k$; over a perfect $k$ this forces $g$ to fix $k$. Let $a$ be a Gauss tuple of radius $1$ over $L$. A *generic flow* over $(L, a)$ is an isometric automorphism $g$, near the identity on $k$, with $g(a_i) = a_i$ for all $i$ and $g(L(a)^h) = L(a)^h$. It *has a group law* if there is $c \in L^N$ with $|c_i| \le 1$ such that moving the inclusion of $L$ by $g$ along a generic parameter $a'$ and then along $a''$ is near to moving it along $(a'_i + a''_i + c_i a'_i a''_i)_i$; Section 20.2 gives the precise form. For $L = L_0(T_1, \dots, T_j)$, $g$ is a *torus flow* for $T_i$ over $L_0$ if it fixes $L_0$ and the $T_{i'}$ with $i' \ne i$, and $g(T_i) = T_i(1 + a_l)$ for some $l$.
5. A generic flow $g$ over $(L, a)$ is *stable* at a monomial chart $C$ of $L$ if $g(H(C, a)) = H(C, a)$ and $g(z_i)/z_i \in H(C, a)$ for every monomial coordinate $z_i$.

Node: SG0V10080G · Lean: `Singularity.Charts.IsGenericFlow`

Lean: (1) `Singularity.Charts.HasLMAtAllEmbeddings`; (2) `Singularity.Charts.IsGaussTuple`; (3) `Singularity.Charts.henselization`, `Singularity.Charts.hensClosure` and $H(C, a)$ as `Singularity.Charts.chartHensel`; (4) `Singularity.Charts.IsNearIdentityOn`, `Singularity.Charts.IsGenericFlow`, for a class of allowed automorphisms such as the isometric ones (`Singularity.Charts.IsIsometric`) near the identity on $k$, `Singularity.Charts.HasGroupLaw` and `Singularity.Charts.IsTorusFlow`; (5) `Singularity.Charts.IsStableAt`.

The algebraic independence in part 2 holds because a nonzero polynomial $P$ has some $P_d \ne 0$, so $|P(a)| > 0$.

*Examples.* Let $L = k(x) \subseteq \hat\Omega$ with $x = t$. An element $a \in \kappa$ transcendental over $k$ is a Gauss tuple of radius $1$ over $L$: for $P = \sum_d P_d Y^d$ let $\mu$ be the least valuation of the $P_d$; the coefficient of $t^\mu$ in $P(a)$ is $\sum_{d} \lambda_d a^d$, where $\lambda_d \in k$ is the leading coefficient of $P_d$ if $P_d$ has valuation $\mu$ and $0$ otherwise, and this sum is nonzero because $a$ is transcendental over $k$. The identity of $\hat\Omega$ is a generic flow over $(L, a)$ that has a group law, and it is stable at every chart. Suppose now that $g$ is a torus flow for $x$ over $k$, that is, a generic flow over $(L, a)$ that fixes $k$ and has $g(x) = x(1 + a)$; whether one exists is a question about automorphisms of $\hat\Omega$ that Chapter 20 takes up. Then $g$ is stable at the chart $C = (k[x]_{(x)}; x; ;)$. Indeed, an element of $R = k[x]_{(x)}$ is $P(x)/Q(x)$ with $Q(0) \ne 0$, and $g$ sends it to $P(x(1+a))/Q(x(1+a))$. Both terms lie in $k[x, a] \subseteq R[a]$, and $|Q(x(1+a))| = 1$ because $|x(1 + a)| < 1$, so $g(R) \subseteq H(C, a)$; in addition $g(a) = a$ and $g(x)/x = 1 + a \in R[a]$. The inverse $g^{-1}$ fixes $k$ and $a$ and sends $x$ to $x(1 + a)^{-1}$, with $|1 + a| = 1$, so the same argument gives $g^{-1}(R[a]) \subseteq H(C, a)$. By Lemma 20.2.6, $\operatorname{Hens}$ is monotone, idempotent and compatible with isometric automorphisms, so $g(H(C, a)) = \operatorname{Hens}(g(R[a])) \subseteq H(C, a)$ and likewise for $g^{-1}$, which gives equality.

*Non-examples.* The element $t^{1/2}$ is not a Gauss tuple over $k(t)$, since $P = Y^2 - t$ has $P(t^{1/2}) = 0$ while $\max_d |P_d| = 1$. An isometric automorphism that moves $a$ is not a generic flow over $(L, a)$.

We can now state the third statement. It is long because it quantifies over all the symmetries at once.

**Statement C (stable charts).** For $n \ge 0$, $\mathrm C_n(k)$ is the following assertion. Let

- (H1) $K_0 \subseteq \hat\Omega$ be a subfield finitely generated over $k$ with $\operatorname{trdeg}_k K_0 \le n$ that has local monomialization at all embeddings;
- (H2) $T_1, \dots, T_j \in \hat\Omega$ be algebraically independent over $K_0$, with $K = K_0(T_1, \dots, T_j)$ full;
- (H3) $a \in \hat\Omega^N$, $N \ge 1$, be a Gauss tuple of radius $1$ over $K$;
- (H4) $g_1, \dots, g_q$ be generic flows over $(K, a)$, each with a group law, among them a torus flow for $T_i$ over $K_0$ for every $i \le j$;
- (H5) $\alpha_1, \dots, \alpha_m$ be coordinate translations of regular local charts $\sigma_1, \dots, \sigma_m$ of $K$, with caps;
- (H6) $\gamma > 1$, $A$ an affine model of $K$, and $\Psi \subseteq K^\times$ finite.

Then there are $d \ge 0$, a Gauss tuple $u = (u_1, \dots, u_d)$ over $K(a)$ with radii $c = (c_1, \dots, c_d) \in (0, 1)^d$, a map $\ell \colon \{1, \dots, m\} \to \{1, \dots, d\}$, a monomial chart $C = (R; z; y; w)$ of $K(u)$, and generic flows $g'_1, \dots, g'_q$ and $\theta_1, \dots, \theta_d$ over $(K(u), a)$, such that:

- (1) (model) $C$ has monomial denominators over $A[u]$, and every $\psi \in \Psi$ and every $u_b$ is an adapted monomial of $C$;
- (2) (stability) $g'_t$ agrees with $g_t$ on $K$, fixes every $u_b$, and is stable at $C$; $\theta_b$ is a torus flow for $u_b$ over $K$ and is stable at $C$;
- (3) (translations) for every $l \le m$, with $b = \ell(l)$, $v = u_b$ and $\alpha'$ the extension of $\alpha_l$ to $K(u)$ that fixes $u$:
  - (a) $c_b \le \operatorname{cap}(\alpha_l)$, and $c_b < \gamma s$ for every $s > 0$ at which $\alpha_l$ is not norm-nonincreasing;
  - (b) $v^e \operatorname{coeff}_e \alpha'(f) \in R$ for every $f \in R$ and $e \ge 0$, and $v^e \operatorname{coeff}_e \alpha'(z_i)/z_i \in R$ for every monomial coordinate $z_i$ and $e \ge 0$;
  - (c) if $c_b < \operatorname{cap}(\alpha_l)$, then some $e \ge 1$ gives $|v^e \operatorname{coeff}_e \alpha'(f)| = 1$ for some $f \in R$, or $|v^e \operatorname{coeff}_e \alpha'(z_i)/z_i| = 1$ for some monomial coordinate $z_i$.

Node: SG0V10010K · Lean: `Singularity.StableChartOver`

In words: after adjoining finitely many new variables of small radius, there is a chart on a monomial modification of the given model that is stable under all the given symmetries and under the tori of the new variables, and in which each translation, rescaled by its new variable, is integral and moves the closed point, the residue field or a monomial coordinate, unless the cap cut its radius.

The extension $\alpha'$ in clause (3) exists and is unique. The tuple $u$ is algebraically independent over $K(a)$, hence over $K$, so the ring map $\alpha_l \colon K \to K[[X]] \subseteq K(u)[[X]]$ extends uniquely to a ring map on $K[u]$ that fixes each $u_b$. For a nonzero $h \in K[u]$ the series $\alpha'(h)$ has constant term $h \ne 0$, so it is invertible in $K(u)[[X]]$, and $\alpha'$ extends uniquely to $K(u)$ by $\alpha'(f/h) = \alpha'(f)\alpha'(h)^{-1}$.

Each hypothesis has a reason, and Chapter 21 gives an example for each. The proof that Chapter 21 outlines replaces $K_0$ by its images under embeddings that are not isometric, and so needs local monomialization at all of them; this is (H1), and Statement M provides it (Chapter 20), which is why the results below that use Statement C assume Statement M as well. Fullness (H2) excludes fields at which the dominating charts degenerate without bound. The torus flows in (H4) make $T$ a Gauss tuple over $K_0$, which is how the torus of a frame enters in Chapter 11. The caps in (H5) keep the new radii below $1$, and $\gamma$ in (H6) bounds how much of the radius of a translation is lost. Clause (3c) forbids the trivial choice of a tiny $c_b$ that would make every rescaled coefficient small.

We end the section with the simplest case of Statement M, where the proof is a finite computation.

**Example 8.3.6 (Statement M for E4).** Let $K = k(x,y)$ and $v$ the monomial valuation with $v(x) = 1$ and $v(y) = \sqrt 2$ (E4): $v(\sum c_{ij}x^iy^j) = \min\{i + j\sqrt 2 : c_{ij} \ne 0\}$. It is Abhyankar, with $\operatorname{rr}(v) = 2$. Let $A = k[x,y]$ and $\Psi = \{x + y,\ y^2 - x^3\}$. In $R_0 = k[x,y]_{(x,y)}$ the element $y^2 - x^3$ is irreducible and lies in $\mathfrak m^2$, so it is not a unit times a monomial in any regular system of parameters of $R_0$. We follow the valuation through three toric steps.

1. Since $v(y) > v(x)$, put $y = xy_1$. Then $v(y_1) = \sqrt 2 - 1 \approx 0.414$, and $y^2 - x^3 = x^2(y_1^2 - x)$ with $v(y_1^2) = 2\sqrt 2 - 2 \approx 0.828 < 1 = v(x)$.
2. Since $v(x) > v(y_1)$, put $x = x_2y_1$. Then $v(x_2) = 2 - \sqrt 2 \approx 0.586$, and $y_1^2 - x = y_1(y_1 - x_2)$ with $v(y_1) < v(x_2)$.
3. Put $x_2 = x_3y_1$. Then $v(x_3) = 3 - 2\sqrt 2 \approx 0.172$, and $y_1 - x_2 = y_1(1 - x_3)$.

Let $B = k[x_3, y_1]$, with $y_1 = y/x$ and $x_3 = x_2/y_1 = x/y_1^2 = x^3/y^2$. Then $x = x_3y_1^2$ and $y = x_3y_1^3$, so $A \subseteq B$; the exponent matrix $\begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix}$ has determinant $1$, so $B$ has fraction field $K$. Both $x_3$ and $y_1$ have positive value, so $B \subseteq V$ and the centre of $v$ on $B$ is $(x_3, y_1)$; the local ring $R_3 = k[x_3, y_1]_{(x_3, y_1)}$ is regular with regular system of parameters $x_3, y_1$. In it,
$$
x + y = x_3y_1^2(1 + y_1), \qquad y^2 - x^3 = x_3^2y_1^6(1 - x_3),
$$
and $1 + y_1$, $1 - x_3$ are units. As a check, $v(y^2 - x^3) = \min(2\sqrt 2, 3) = 2\sqrt 2$, and $2(3 - 2\sqrt 2) + 6(\sqrt 2 - 1) = 2\sqrt 2$. So $B$ and $x_3, y_1$ satisfy the conclusion of Statement M for $A$ and $\Psi$. The three steps follow the continued fraction $\sqrt 2 = [1; 2, 2, \dots]$: one step of the first kind because $\lfloor \sqrt 2 \rfloor = 1$, and two of the second because $\lfloor 1/(\sqrt 2 - 1) \rfloor = 2$. Exercise 8.7.5 continues the computation for $y^3 - x^4$.
