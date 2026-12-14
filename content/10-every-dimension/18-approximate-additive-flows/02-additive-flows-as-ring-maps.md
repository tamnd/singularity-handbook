---
title: Additive flows as ring maps K to K[[t]]
nodes: [SG0V101801, SG0V101802, SG0V101803, SG0V101804, SG0V101805, SG0V101806]
sources: [HSDer, Mat, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Additive flows as ring maps $K \to K[[t]]$

This section sets up the algebra of the objects that replace $\exp(tD)$. A Hasse-Schmidt map is a ring homomorphism $K \to K[[t]]$ with constant term the identity; it is iterative when it satisfies the group law of the additive group exactly. The main source of examples is the Taylor map along a $p$-basis, and the main structural fact is that a ring map $K \to K[[t_1, \dots, t_r]]$ with constant term the identity is determined, freely, by the images of a $p$-basis. Two consequences shape the rest of the book. Ring maps fix every perfect subfield, so over a perfect ground field they are automatically $k$-linear. Over an imperfect F-finite ground field they can move $k$, and Examples 18.2.7 and 18.2.8 show that they must be allowed to.

Throughout the section $K$ is a field of characteristic $p$; no absolute value is used until Example 18.2.7. For a ring map $\theta : K \to K[[t]]$ and further variables $s = (s_1, \dots, s_q)$ we extend $\theta$ coefficientwise to $K[[s]] \to K[[s, t]]$, $\sum_Ih_Is^I \mapsto \sum_I\theta(h_I)s^I$. This is again a ring homomorphism, because the coefficient of $s^I$ in a product is a finite sum of products of coefficients. When several copies of $\theta$ occur we write $\theta^{(t)}$ for $\theta$ with the variable called $t$, and $\theta^{(s + t)}$ for $\theta^{(t)}$ followed by the substitution $t \mapsto s + t$.

### Hasse-Schmidt maps

Example 18.1.1 showed that the substitution $g \mapsto g(x + t)$ is a ring homomorphism $k(x) \to k(x)[[t]]$ whose coefficients carry more information than the derivation $d/dx$. The definition abstracts this.

**Definition 18.2.1 (Hasse-Schmidt map).** A *Hasse-Schmidt map* of $K$ is a ring homomorphism $\theta : K \to K[[t]]$, written $\theta(g) = \sum_{m \ge 0}\theta_m(g)t^m$, with $\theta_0 = \mathrm{id}_K$. Its *coefficients* $\theta_m : K \to K$ are additive and satisfy
$$\theta_m(gh) = \sum_{i + j = m}\theta_i(g)\theta_j(h) \qquad (g, h \in K,\ m \ge 0).$$
For variables $t_1, \dots, t_r$, a ring homomorphism $\theta : K \to K[[t_1, \dots, t_r]]$ whose constant term is the identity is a *Hasse-Schmidt map in $r$ variables*.

Node: SG0V101801 · Lean: `Singularity.HasseSchmidtMap`

Lean: the one variable form `Singularity.HasseSchmidtMap`, with the Leibniz formula `Singularity.HasseSchmidtMap.coeff_mul`.

The coefficient $\theta_1$ is a derivation of $K$: the formula for $m = 1$ is the Leibniz rule. So a Hasse-Schmidt map is a derivation together with a coherent choice of higher terms, coherent in the sense that the whole series is multiplicative. Since the constant term of $\theta(g)$ is $g$, the map $\theta$ is injective, and $\theta(g)$ is a unit of $K[[t]]$ for $g \ne 0$. A Hasse-Schmidt map in $r$ variables gives one in one variable by any substitution $t_i \mapsto c_it$ with $c_i \in K$.

*Example.* For any field $k$, the map $\tau(g) = g(x + t)$ of Example 18.1.1 is a Hasse-Schmidt map of $k(x)$, with $\tau_1 = d/dx$ and $\tau_m = D^{(m)}$. The identity, $\theta(g) = g$, is a Hasse-Schmidt map; its coefficients $\theta_m$, $m \ge 1$, are $0$.

*Non-example.* Let $D$ be a nonzero derivation of $K$. The map $g \mapsto g + tD(g)$ is additive and has constant term the identity, but it is not multiplicative: the coefficient of $t^2$ in $(g + tDg)(h + tDh)$ is $Dg\cdot Dh$, while the image of $gh$ has no term in $t^2$. For $g = h$ with $Dg \ne 0$ the difference is $(Dg)^2 \ne 0$. Every derivation is the first coefficient of some Hasse-Schmidt map (by Theorem 18.2.4 below, take $\theta(b) = b + D(b)t$ on a $p$-basis), but of many, and the higher coefficients are extra data.

The additive group acts on itself by translation, and the translation by $s + t$ is the translation by $t$ followed by the translation by $s$. The exactly additive Hasse-Schmidt maps are those that satisfy this law.

**Definition 18.2.2 (iterative).** A Hasse-Schmidt map $\theta$ is *iterative* if
$$\theta_m \circ \theta_l = \binom{m + l}{l}\theta_{m+l} \qquad \text{for all } m, l \ge 0.$$
Equivalently, $\theta^{(s)} \circ \theta^{(t)} = \theta^{(s + t)}$ as maps $K \to K[[s, t]]$, where $\theta^{(s)}$ is applied coefficientwise to $\theta^{(t)}(g)$: $\theta$ is a coaction of the additive formal group.

Node: SG0V101802 · Lean: `Singularity.HasseSchmidtMap.IsIterative`

Lean: the equivalent form is `Singularity.HasseSchmidtMap.isIterative_iff`.

The equivalence is a comparison of coefficients. For $g \in K$,
$$\theta^{(s)}\bigl(\theta^{(t)}(g)\bigr) = \sum_l\theta^{(s)}(\theta_lg)\,t^l = \sum_{m, l}\theta_m\theta_l(g)\,s^mt^l, \qquad \theta^{(s+t)}(g) = \sum_n\theta_n(g)(s + t)^n = \sum_{m, l}\binom{m + l}{l}\theta_{m+l}(g)\,s^mt^l.$$
Since $\binom{m+l}{l}$ is symmetric in $m$ and $l$, an iterative map has commuting coefficients, $\theta_m\theta_l = \theta_l\theta_m$. It also satisfies $\theta_1^p = p!\,\theta_p = 0$, so not every derivation is the first coefficient of an iterative map: on $k(x)$ the derivation $D = x\,d/dx$ has $D(x^j) = jx^j$, hence $D^p = D \ne 0$. In characteristic $0$ the condition forces $\theta_m = \theta_1^m/m!$, that is $\theta = \exp(t\theta_1)$; in characteristic $p$ it forces only $\theta_m = \prod_e\theta_{p^e}^{m_e}/m_e!$ for $m = \sum_em_ep^e$ in base $p$, by the argument of Example 18.1.1, and the $\theta_{p^e}$ are new data.

*Example.* The translation $\tau$ on $k(x)$ is iterative; this is the identity $D^{(l)}D^{(m)} = \binom{m+l}{m}D^{(m+l)}$ of Example 18.1.1, proved in Corollary 18.2.6.

*Non-examples.* Let $k$ be perfect and $K = k(x)$. By Theorem 18.2.4 below there is a Hasse-Schmidt map $\theta$ of $K$ with $\theta(x) = x(1 + t)$. Then
$$\theta^{(s)}\theta^{(t)}(x) = \theta^{(s)}(x)(1 + t) = x(1 + s)(1 + t) \ne x(1 + s + t) = \theta^{(s+t)}(x).$$
This $\theta$ is a coaction of the multiplicative group, the formal analogue of the torus action $x \mapsto \lambda x$; it is a Hasse-Schmidt map but not an additive one. For a second example let $p$ be odd and let $\theta(x) = x + t^2$. Then $\theta^{(s)}\theta^{(t)}(x) = x + s^2 + t^2$, while $\theta^{(s+t)}(x) = x + s^2 + 2st + t^2$; the two differ by $2st \ne 0$. For $p = 2$ the same formula gives an iterative map, the Frobenius twist of $\tau$ (Lemma 18.3.8).

### Ring maps and perfect subfields

A ring homomorphism into $K[[t]]$ with constant term the identity cannot move a $p^e$-th power by much: $\theta(d^{p^e}) = \theta(d)^{p^e}$, and $\theta(d) - d$ is divisible by $t$. An element that is a $p^e$-th power for every $e$ cannot move at all.

**Lemma 18.2.3 (ring maps fix perfect subfields).** Let $F \subseteq K$ be a perfect subfield and $\theta$ a Hasse-Schmidt map of $K$, in any number of variables. Then $\theta(c) = c$ for every $c \in F$. In particular a Hasse-Schmidt map of a field $K$ containing a perfect field $k$ is $k$-linear.

Node: SG0V101803 · Lean: `Singularity.map_eq_C_of_perfectRing`

Lean: the one variable forms are `Singularity.HasseSchmidtMap.map_perfect` and `Singularity.HasseSchmidtMap.map_smul_of_perfectRing`.

*Proof.* Let $\theta$ have variables $t_1, \dots, t_r$, and let $\mathfrak m = (t_1, \dots, t_r)$. Let $c \in F$ and $e \ge 0$. Since $F$ is perfect, $c = d^{p^e}$ for some $d \in F$. Write $\theta(d) = d + \mu$ with $\mu \in \mathfrak m$. Since the $p^e$-th power map is a ring homomorphism in characteristic $p$,
$$\theta(c) = \theta(d)^{p^e} = d^{p^e} + \mu^{p^e} \in c + \mathfrak m^{p^e}.$$
So every coefficient of $\theta(c) - c$ of total degree less than $p^e$ vanishes. As $e$ is arbitrary, $\theta(c) = c$. For $c \in k$ and $g \in K$ we get $\theta(cg) = \theta(c)\theta(g) = c\,\theta(g)$. $\square$

The lemma applies to the largest perfect subfield $\bigcap_eK^{p^e}$ of $K$; for a function field over a perfect field $k$ this is the algebraic closure of $k$ in $K$. Over $\mathbb F_p(s)$ the lemma says nothing about $s$, and Example 18.2.7 below moves $s$.

### Maps along a $p$-basis

Recall (Definition 3.2.1) that a $p$-basis of $K$ is a subset $B$ such that the monomials $B^I = \prod_bb^{I_b}$ with $0 \le I_b < p$ form a basis of $K$ over $K^p$; by Theorem 3.2.3(c) the monomials with $0 \le I_b < p^e$ then form a basis of $K$ over $K^{p^e}$ for every $e \ge 1$. The next theorem says that a $p$-basis is a set of free generators for ring maps into power series rings over $K$. It extends Theorem 3.3.5(c), which treats finite $p$-bases; the proof given here is direct.

**Theorem 18.2.4 (Hasse-Schmidt maps along a $p$-basis).** Let $B$ be a $p$-basis of $K$, let $A = K[[X_1, \dots, X_r]]$ with maximal ideal $\mathfrak m = (X_1, \dots, X_r)$, and for each $b \in B$ let $P_b \in A$ have constant term $b$. There is exactly one ring homomorphism $\phi : K \to A$ with $\phi(g) \equiv g \bmod \mathfrak m$ for all $g \in K$ and $\phi(b) = P_b$ for all $b \in B$.

Node: SG0V101804 · Lean: `Singularity.IsPBasisSet.existsUnique_ringHom_mvPowerSeries`

Lean: for a $p$-basis of any cardinality. The bijectivity of the relative Frobenius that starts the proof is `Singularity.IsPBasisSet.bijective_relativeFrobenius`. For a finite $p$-basis the theorem is also `Singularity.IsRingPBasis.existsUnique_ringHom_mvPowerSeries`.

*Idea of the proof.* Modulo $\mathfrak m^{p^e}$ every admissible map is the identity on $K^{p^e}$, and over $K^{p^e}$ the field $K$ is a truncated polynomial ring in $B$. So modulo $\mathfrak m^{p^e}$ the map exists and is unique for each $e$, and the maps for different $e$ fit together.

*Proof.* Fix $e \ge 1$ and put $A_e = A/\mathfrak m^{p^e}$. Let $\phi : K \to A_e$ be any ring homomorphism with $\phi(g) \equiv g \bmod \mathfrak m$ for all $g$. For $a \in K$ write $\phi(a) = a + \mu$ with $\mu \in \mathfrak m/\mathfrak m^{p^e}$; then $\phi(a^{p^e}) = a^{p^e} + \mu^{p^e} = a^{p^e}$ in $A_e$. So $\phi$ is the identity on $K^{p^e}$ (that is, it is the inclusion of $K^{p^e} \subseteq K$ into $A_e$ as constants). Since $K$ is spanned over $K^{p^e}$ by the monomials $B^I$, $\phi$ is determined by the values $\phi(b)$, $b \in B$. This proves uniqueness modulo $\mathfrak m^{p^e}$.

For existence, consider the polynomial ring $K^{p^e}[Y_b : b \in B]$ and the $K^{p^e}$-algebra map $\pi$ to $K$ with $Y_b \mapsto b$. It is surjective and kills $Y_b^{p^e} - b^{p^e}$. The quotient by the ideal $J$ generated by these elements is spanned over $K^{p^e}$ by the images of the $Y^I$ with $0 \le I_b < p^e$, and their images in $K$ are linearly independent (Theorem 3.2.3(c)). So $\pi$ induces an isomorphism $K^{p^e}[Y_b]/J \cong K$. Define a ring map $K^{p^e}[Y_b] \to A_e$ by the inclusion on $K^{p^e}$ and $Y_b \mapsto P_b$. It kills $J$, because
$$P_b^{p^e} - b^{p^e} = (P_b - b)^{p^e} \in \mathfrak m^{p^e}.$$
So it induces a ring map $\phi_e : K \to A_e$ with $\phi_e(b) = P_b \bmod \mathfrak m^{p^e}$. If $g = \sum_Ia_IB^I$ with $a_I \in K^{p^e}$, then $\phi_e(g) = \sum_Ia_IP^I \equiv \sum_Ia_IB^I = g \bmod \mathfrak m$, since $P_b \equiv b$. So $\phi_e$ is admissible.

The reduction of $\phi_{e+1}$ modulo $\mathfrak m^{p^e}$ is an admissible map with the values $P_b \bmod \mathfrak m^{p^e}$ on $B$, so it equals $\phi_e$ by uniqueness. Since $A$ is complete and the ideals $\mathfrak m^{p^e}$ are cofinal among the powers of $\mathfrak m$, $A = \varprojlim_eA_e$, and the compatible maps $\phi_e$ define a ring map $\phi : K \to A$ with the required properties. Any other such map reduces to $\phi_e$ modulo $\mathfrak m^{p^e}$ for every $e$, hence equals $\phi$. $\square$

The proof uses only that $B$ is a $p$-basis: no ground field, no separability and no finiteness enter. For $r = 1$ the theorem says that a Hasse-Schmidt map of $K$ is the same thing as a family $(\theta(b))_{b \in B}$ of series with $\theta(b) \in b + tK[[t]]$, chosen freely. For example, over a perfect field $k$ the set $\{x\}$ is a $p$-basis of $k(x)$ (Proposition 3.2.5), so the Hasse-Schmidt maps of $k(x)$ correspond to the series $\theta(x) \in x + tk(x)[[t]]$; for instance $\theta(x) = x(1 + t)$ and $\theta(x) = x + t^2$ above.

**Definition 18.2.5 (Taylor map, Hasse derivatives, translations).** Let $B$ be a finite $p$-basis of $K$. The *Taylor map* $T_B : K \to K[[X_b : b \in B]]$ is the map of Theorem 18.2.4 with $P_b = b + X_b$, and its coefficients $D_B^{(I)}$, $I \in \mathbb N^B$, defined by $T_B(g) = \sum_ID_B^{(I)}(g)X^I$, are the *Hasse derivatives* along $B$. For $b \in B$ and $\lambda \in K$, the *translation along $b$ with step $\lambda$* is the Hasse-Schmidt map $\theta_{b, \lambda}$ of $K$ with $\theta_{b,\lambda}(b) = b + \lambda t$ and $\theta_{b, \lambda}(b') = b'$ for $b' \in B$, $b' \ne b$.

Node: SG0V101805 · Lean: none

The Taylor map and the Hasse derivatives are those of Definition 3.3.2. The translation is obtained from the Taylor map by the substitution $X_b \mapsto \lambda t$, $X_{b'} \mapsto 0$ for $b' \ne b$, since the composite is a ring map with constant term the identity and the right values on $B$. Writing $e_b$ for the unit multi-index at $b$, this gives the explicit formula
$$\theta_{b,\lambda}(g) = \sum_{m \ge 0}\lambda^mD_B^{(me_b)}(g)\,t^m.$$

*Example.* Let $k$ be perfect, $K = k(x)$ and $B = \{x\}$. Then $T_B = \tau$, $g \mapsto g(x + X)$, by the uniqueness in Theorem 18.2.4, and the Hasse derivatives are the $D^{(m)}$ of Example 18.1.1. The translation $\theta_{x,\lambda}$ is $g \mapsto g(x + \lambda t)$ when $\lambda \in k$; for $\lambda = x$ it is the multiplicative map $x \mapsto x(1 + t)$.

*Non-example.* The Taylor map needs a $p$-basis; a transcendence basis is not enough. The set $\{x^p\}$ is a transcendence basis of $k(x)$ but not a $p$-basis, and there is no ring map $\phi : k(x) \to k(x)[[X]]$ with constant term the identity and $\phi(x^p) = x^p + X$: writing $\phi(x) = x + \mu$, we get $\phi(x^p) = x^p + \mu^p \in x^p + X^pk(x)[[X]]$.

**Corollary 18.2.6 (exact group law).** Let $B$ be a finite $p$-basis of $K$.

(a) $T_B^{(Y)} \circ T_B^{(X)} = T_B^{(X + Y)}$ as maps $K \to K[[X, Y]]$, where $T_B^{(Y)}$ is applied coefficientwise. Equivalently, $D_B^{(J)}D_B^{(I)} = \binom{I + J}{I}D_B^{(I + J)}$ for all $I, J \in \mathbb N^B$, with $\binom{I + J}{I} = \prod_b\binom{I_b + J_b}{I_b}$.

(b) If $b \in B$ and $\lambda \in K$ satisfy $\theta_{b,\lambda}(\lambda) = \lambda$, then $\theta_{b,\lambda}$ is iterative.

(c) The coefficient of $X_b$ in $T_B$ is the derivation $\partial_b$, and $(\partial_b)_{b \in B}$ is the basis of $\operatorname{Der}(K)$ dual to $B$.

Node: SG0V101806 · Lean: in parts, below

Lean: (a) is `Singularity.IsRingPBasis.taylor_comp`, in the binomial form `Singularity.IsRingPBasis.coeff_taylor_coeff_taylor`, (b) is `Singularity.HasseSchmidtMap.isIterative_of_isRingPBasis`, and (c) is `Singularity.IsRingPBasis.coeff_single_taylor_eq_derivationBasis`. The basis of the derivations of $K$ is `Singularity.IsRingPBasis.derivationBasis`, the dual of the basis $(db)$ of the differentials, `Singularity.IsRingPBasis.kaehlerBasis`; its member at $b$ is $\partial_b$ by `Singularity.IsRingPBasis.derivationBasis_apply`, and it is dual to $B$ by `Singularity.IsRingPBasis.derivationBasis_repr`.

*Proof.* (a) Both sides are ring maps $K \to K[[X, Y]]$ with constant term the identity: the left side is $T_B$ followed by the coefficientwise extension of $T_B$, the right side is $T_B$ followed by the substitution $X \mapsto X + Y$. Both send $b \in B$ to $b + X_b + Y_b$, the left side because $T_B^{(Y)}(b + X_b) = b + Y_b + X_b$. By the uniqueness in Theorem 18.2.4, with $2|B|$ variables, they are equal. The coefficient of $X^IY^J$ is $D_B^{(J)}D_B^{(I)}(g)$ on the left and $\binom{I + J}{I}D_B^{(I+J)}(g)$ on the right. This is Theorem 3.3.5(b).

(b) Write $\theta = \theta_{b,\lambda}$. Both $\theta^{(s)} \circ \theta^{(t)}$ and $\theta^{(s+t)}$ are ring maps $K \to K[[s, t]]$ with constant term the identity. On $b' \in B \smallsetminus \{b\}$ both give $b'$. On $b$,
$$\theta^{(s)}\bigl(\theta^{(t)}(b)\bigr) = \theta^{(s)}(b + \lambda t) = b + \lambda s + \theta^{(s)}(\lambda)\,t = b + \lambda(s + t) = \theta^{(s+t)}(b),$$
using $\theta(\lambda) = \lambda$. By Theorem 18.2.4 with $r = 2$ the two maps are equal.

(c) This is Theorem 3.3.5(a) together with Theorem 3.3.4: reducing $T_B$ modulo the square of the maximal ideal shows that the coefficient of $X_b$ is a derivation that takes the value $1$ on $b$ and $0$ on the other elements of $B$. $\square$

The hypothesis in (b) holds, for instance, when $\lambda$ lies in the subfield generated by a perfect subfield $F$ and $B \smallsetminus \{b\}$, since $\theta_{b,\lambda}$ fixes $F$ (Lemma 18.2.3) and $B \smallsetminus \{b\}$; it is needed, since $\theta_{x,x}$ on $k(x)$ is the multiplicative map of the non-example after Definition 18.2.2. Part (a) is the exact group law that approximate flows will satisfy only up to an error. In characteristic $0$ the analogous statement is the formula $\exp(sD)\exp(tD) = \exp((s + t)D)$, and the operators $D_B^{(I)}$ replace $\prod_b\partial_b^{I_b}/I_b!$.

### The ground field moves

Over a perfect ground field Lemma 18.2.3 makes all Hasse-Schmidt maps $k$-linear. Over an F-finite field this fails, and the next two examples show that it must fail. The first computes a Taylor map that moves $k$; the second shows that even the completion of a local ring cannot be described without moving $k$.

**Example 18.2.7 (the ground moves).** Let $k = \mathbb F_p(s)$ and $K = k(x)$. By Theorem 3.2.4(a), $B = \{s, x\}$ is a $p$-basis of $K$. Write $X_s, X_x$ for the variables of $T_B$. Since $T_B$ is a ring map with $T_B(s) = s + X_s$ and $T_B(x) = x + X_x$,
$$T_B(s^px + x^{p+1}) = (s^p + X_s^p)(x + X_x) + (x^p + X_x^p)(x + X_x)$$
$$= (s^px + x^{p+1}) + (s^p + x^p)X_x + xX_s^p + xX_x^p + X_s^pX_x + X_x^{p+1}.$$
The expansion is exact; it has no terms of total degree above $p + 1$. So for $g = s^px + x^{p+1}$ the nonzero Hasse derivatives are
$$D_B^{(0,1)}g = s^p + x^p, \quad D_B^{(p,0)}g = x, \quad D_B^{(0,p)}g = x, \quad D_B^{(p,1)}g = 1, \quad D_B^{(0,p+1)}g = 1,$$
besides $D_B^{(0,0)}g = g$, where $(i, j)$ is the exponent of $X_s^iX_x^j$. The first is $\partial_xg$, as Corollary 18.2.6(c) predicts. The derivation $\partial_s$ kills $g$, since $g$ involves $s$ only through $s^p$; the Hasse derivative $D_B^{(p,0)}$ does not. The group law of Corollary 18.2.6(a) can be checked by hand. For instance $D_B^{(0,1)}D_B^{(0,p)}g = D_B^{(0,1)}(x) = 1$, and $\binom{p+1}{1}D_B^{(0,p+1)}g = (p + 1)\cdot 1 = 1$; also $D_B^{(0,1)}D_B^{(p,0)}g = 1 = \binom{(p,1)}{(0,1)}D_B^{(p,1)}g$; and $D_B^{(0,1)}D_B^{(0,1)}g = D_B^{(0,1)}(s^p + x^p) = 0 = 2D_B^{(0,2)}g$, both sides vanishing for $p = 2$ because of the factor $2$ and for $p > 2$ because $D_B^{(0,2)}g = 0$.

Now let $\theta = \theta_{s,1}$ be the translation along $s$ with step $1$: $\theta(s) = s + t$ and $\theta(x) = x$. It is iterative by Corollary 18.2.6(b), since $\theta(1) = 1$, and it is not $k$-linear: $\theta(s\cdot 1) = s + t \ne s\,\theta(1)$. On $k[x]$ it acts on coefficients, $\theta(\sum_jc_j(s)x^j) = \sum_jc_j(s + t)x^j$, where $c_j(s + t) \in k[[t]]$ is the Taylor expansion of Example 3.3.10. Give $K$ the valuation $v = \operatorname{ord}_x$, with $|x| = e^{-1}$. If $h \in k[x]$ is not divisible by $x$, then $\theta(h)$ has coefficients in $k[x]$ and constant term $h$, so it is a unit of $k[x]_{(x)}[[t]]$. Hence $\theta$ maps the valuation ring $k[x]_{(x)}$ into $k[x]_{(x)}[[t]]$, and for $g = x^au$ with $u$ a unit of $k[x]_{(x)}$ we get $\theta_m(g) = x^a\theta_m(u)$ and $|\theta_mg| \le |g|$ for all $m$. On the other hand $|\theta_1s| = 1 = |s|$. In the language of Section 18.3, the radius of $\theta$ is $1$ and it is attained at $g = s$, $m = 1$. By Lemma 18.2.3 no Hasse-Schmidt map of a function field over a perfect field moves the constants; here the constants move by a step of size $1$.

Lean: $\theta_{s,1}$ is iterative by `Singularity.GroundShift.groundTranslation_isIterative` and not $k$-linear by `Singularity.GroundShift.groundTranslation_coeff_one_s`, and for $g = s^px + x^{p+1}$ the coefficient $\theta_p g = D_B^{(p,0)}g = x$ is `Singularity.GroundShift.groundTranslation_coeff_p_g`. The radius $1$ is `Singularity.GroundShift.radius_groundTranslation`, and since it is attained at $g = s$, $\theta_{s,1}$ is not an approximate flow, `Singularity.GroundShift.not_isApproximateFlow`. The full Taylor expansion of $g$ along $B$ is not in Lean.

**Example 18.2.8 (no coefficient field contains $k$).** Let $k = \mathbb F_p(s)$, $\pi = y^p - s \in k[y]$ and $R = k[y]_{(\pi)}$. By Proposition 3.5.4, $R$ is a discrete valuation ring with uniformizer $\pi$ and residue field $\kappa = k(\bar y)$, where $\bar y^p = s$, and no coefficient field of $\hat R$ contains $k$. The reason is short. Suppose a coefficient field $L$ of $\hat R$ contains $k$. The residue map is an isomorphism $L \to \kappa$ that is the identity on $k$, so the element $w \in L$ with residue $\bar y$ satisfies: $w^p \in L$ and $s \in L$ have the same residue $\bar y^p = s$, hence $w^p = s$. Then $s = y^p - \pi$ gives $(y - w)^p = y^p - w^p = \pi$, so $p\cdot\operatorname{ord}(y - w) = \operatorname{ord}(\pi) = 1$, which is impossible. So every isomorphism $\hat R \cong \kappa[[\pi]]$ moves $k$. Example 3.5.5 shows in a simpler ring how a choice of coefficient field moves the constants. This is why, over an F-finite ground field, the charts and flows of this book are ring maps that are only close to the identity on $k$, not $k$-algebra maps (Chapter 20).

Lean: `Singularity.Algebra.not_forall_mem_coefficientField_groundCompletion` (Proposition 3.5.4).

**Figure 18.2.1 (the additive and the multiplicative law).** Two triangles side by side. In each, $K$ maps to $K[[t]]$ by $\theta^{(t)}$, then $K[[t]]$ maps to $K[[s, t]]$ by $\theta^{(s)}$ applied coefficientwise, and the third side is $\theta^{(s+t)} : K \to K[[s, t]]$. In the left triangle $\theta = \tau$ on $k(x)$, and $x$ goes to $x + t$, then to $x + s + t$, which is also its image under the third side: the triangle commutes. In the right triangle $\theta(x) = x(1 + t)$, and $x$ goes to $x(1 + t)$, then to $x(1 + s)(1 + t)$, while the third side gives $x(1 + s + t)$; the triangle does not commute, and the difference $xst$ is written on the gap.

The section has produced the exact objects: Hasse-Schmidt maps, the Taylor map along a $p$-basis and its exact group law, and the translations. They are determined by the images of a $p$-basis, which can be chosen freely, and over an imperfect ground field they move the constants. What they lack is any relation with the valuation. Section 18.3 measures Hasse-Schmidt maps by the valuation and relaxes the group law.
