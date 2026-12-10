---
title: The local hypotheses and the proof of the induction step
nodes: [SG0V10110Q, SG0V10110R, SG0V10110S, SG0V10110T, SG0V10110V, SG0V10110W, SG0V10110X, SG0V10110Y]
sources: [Ber90]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The local hypotheses and the proof of the induction step

It remains to discuss the hypotheses P4 to P8 for the patching system of a frame $A$. Hypotheses P4 and P8 concern one level fibre. At the fibre of a valuative point they are clauses (R2) and (R1) of property (R) at that point, and Proposition 11.4.1 proves this. At the other fibres the support of the point is a proper subvariety, and one expects to obtain P4 and P8 from the closure frame of that subvariety. Hypotheses P5 and P7 extend models across a new variable; the expected source is global property (R) of a round frame, built from a new flow at its critical radius, and in codimension zero the toroidal structure. Hypothesis P6 thickens control near points with many independent values, and the expected source is global property (R) of closure frames again. We define the three constructions (Definitions 11.4.3, 11.4.5 and 11.4.8), state the open parts as Questions 11.4.2, 11.4.6, 11.4.7 and 11.4.9, and end with the proof of Theorem 11.2.4.

### P4 and P8 at valuative fibres

**Proposition 11.4.1 (P4 and P8 at valuative fibres).** Let $A$ be a link frame over an F-finite field $k$, and let $w \in \mathcal L(A) = L_\emptyset$ be a valuative point at which $A$ has property (R) (Definition 8.4.1). Then P4 and P8 hold at $w$ for $\mathcal G(A)$: their conclusions hold for this $w$ and all choices of the other data.

Node: SG0V10110Q · Lean: `Singularity.LinkFrame.FrameSystem.localBoxAt_of_hasPropertyRAt`, `Singularity.LinkFrame.FrameSystem.chartsNearFibreAt_of_hasPropertyRAt`

Lean: P4 is `Singularity.LinkFrame.FrameSystem.localBoxAt_of_hasPropertyRAt`, from (R2) alone, and P8 is `Singularity.LinkFrame.FrameSystem.chartsNearFibreAt_of_hasPropertyRAt`. Both hold at every point of $L_\emptyset$ at which $A$ has property (R).

*Proof.* P8. Let $\lambda \in \Phi_\emptyset$, say $\lambda = q\log|J|$ with $q > 0$ and $J$ stable. Clause (R1) gives a stable ideal $I$ and an open set $N \supseteq \operatorname{Fib}(w)$ with $I \rhd_{w'} J$ for all $w' \in N$. By Proposition 11.3.2(1), $N \subseteq \mathrm{Vis}_I(\lambda)$, and since $N$ is open, $\operatorname{Fib}(w) \subseteq N \subseteq \mathrm{Vis}^\circ_I(\lambda)$. The level fibre of $w$ in the sense of Definition 10.1.7 is the level fibre of Definition 11.1.6, because $\Phi_\emptyset$ consists of the positive multiples of the functions $\log|J|$. So P8 holds with $s = I$.

P4. Let $i \in \mathbb N$, $\Xi \in M_i$, $\lambda = q\log|J| \in \Phi_\emptyset$, $Q \subseteq (-1, 0)^{[i]}$ compact and nonempty, and $B$ a box, and assume that every $z \in L_i$ with $p(z) \in \operatorname{Fib}(w)$ and $(\ell_l(z))_{l < i} \in Q$ lies in $\mathrm{Vis}^\circ_\Xi(p^*\lambda)$, the interior being taken in $L_i$. By Proposition 11.3.2(2), $p^*\lambda = q\log|J\mathcal O_{X_{[i]}}|$, so by Proposition 11.3.2(1) the set $\mathrm{Vis}_\Xi(p^*\lambda)$ is the set of points of $L_i$ at which $\Xi$ controls $J$. The variables $0, \dots, i - 1$ are cube variables, with bound $1$ (Definition 10.1.1), so $\ell_l = \log|(t_l) + \pi|$ and $L_i = \{z \in \mathcal L(A_{[i]}) : \ell_l(z) = \log|t_l|_z \text{ for all } l < i\}$. The set
$$
O = \{z \in \mathcal L(A_{[i]}) : \ell_l(z) > -1 \text{ for all } l < i\}
$$
is open in $\mathcal L(A_{[i]})$ by continuity of the $\ell_l$, and it is contained in $L_i$, since $|(t_l) + \pi|_z > e^{-1} = |\pi|_z$ forces $|t_l|_z = |(t_l) + \pi|_z > e^{-1}$. A subset of $O$ is therefore open in $L_i$ if and only if it is open in $\mathcal L(A_{[i]})$. Let $z \in \mathcal L(A_{[i]})$ lie over $\operatorname{Fib}(w)$ with $(\ell_l(z)) \in Q$. Then $z \in O \subseteq L_i$, so by assumption $z$ has an open neighbourhood $V$ in $L_i$ contained in $\mathrm{Vis}_\Xi(p^*\lambda)$; the set $V \cap O$ is open in $\mathcal L(A_{[i]})$, contains $z$, and consists of points of $L_i$ at which $\Xi$ controls $J$. So $z$ lies in the interior, taken in $\mathcal L(A_{[i]})$, of the set of points of $L_i$ at which $\Xi$ controls $J$, which is the hypothesis of (R2). Apply (R2) with this $Q$, with $P = \prod_{l < i}[lo_l, hi_l]$, which is allowed because $-1 < lo_l < hi_l < 0$, and with $\Xi$ and $J$. It gives a finite set $U$ of new variables, values $b \in \prod_{u \in U}(-N_u, 0)$ and a stable ideal $W$ of $A_{[i] \cup U}$.

P4 asks for auxiliary variables. The cube frame $A_{[i] \cup U}$ depends on the variables in $U$ only through their bounds (Definition 11.1.7). Choose for each $u \in U$ an auxiliary variable $u' = (j_u, N_u - 1)$, which has bound $N_u$, with the $j_u$ distinct; the renaming $t_u \mapsto t_{u'}$ is an isomorphism of cube frames $A_{[i] \cup U} \cong A_{[i] \cup U'}$ over $A_{[i]}$, and it respects stable ideals, the cubes, the coordinates, control and the relation $\rho$. So we may assume that $U$ consists of auxiliary variables, and we put $c = b$. Let $z \in L_{[i] \cup U}$ with $p(z) \in \operatorname{Fib}(w)$, $\ell_u(z) = c_u$ for $u \in U$ and $\ell_l(z) \in [lo_l, hi_l]$ for $l < i$. Then $z$ is a point of $\mathcal L(A_{[i] \cup U})$ over $\operatorname{Fib}(w)$ with $\ell_U(z) = b$ and $(\ell_l(z)) \in P$, so $W \rhd_z J\mathcal O_{X_{[i] \cup U}}$ by (R2). By Proposition 11.3.2(2), $p^*\lambda = q\log|J\mathcal O_{X_{[i] \cup U}}|$, and by Proposition 11.3.2(1), $z \in \mathrm{Vis}_W(p^*\lambda)$. If also $(\ell_l(z)) \in Q$, then (R2) gives $\rho(\Xi', W; z)$ with $\Xi' = \Xi\mathcal O_{X_{[i] \cup U}} = \Xi|_{[i] \cup U}$. This is the conclusion of P4. $\square$

The proof is a translation, and the work lies in the formulation of Definition 8.4.1, which was made to match P4 and P8. Two details needed attention: the interior in P4 is taken in the cube $L_i$, and the interior in (R2) in the whole link of $A_{[i]}$, which agree on the region $\ell > -1$ where $Q$ lives; and the variables produced by (R2) are renamed into auxiliary variables.

*Example.* Let $A$ be the trivial frame of $(\mathbb A^2, (x))$ and $w$ the monomial point with $|x|_w = |y|_w = e^{-1}$, and $J = (x, y)$. By Lemma 8.4.5, $\operatorname{Fib}(w) = \{w\}$. On $\operatorname{Bl}_{(x, y)}\mathbb A^2$ the boundary is the snc divisor $V(x'y)$ in the chart $x = x'y$ and $V(x)$ in the chart $y = xy'$, and $J$ pulls back to $(y)$ and $(x)$, which are boundary sections (the non-example after Definition 11.1.9). So $(x, y)$ controls $J$ at every point of the link, and P8 at $w$ holds for $\lambda = \log|J|$ with $s = (x, y)$. The unit ideal does not work: $\mathcal O \rhd_w J$ fails (Example 9.5.2).

### Non-valuative fibres

**Question 11.4.2 (P4 and P8 at non-valuative fibres).** Let $A$ be a link frame over an F-finite field $k$ such that every member of $\mathcal B_{\mathrm{cl}}(A)$ has property (R) at every valuative point of its link and has global property (R). Do P4 and P8 hold for $\mathcal G(A)$ at every point of $\mathcal L(A)$ that is not valuative?

Node: SG0V10110R · Lean: `Singularity.LinkFrame.FrameSystem.NonValuative`

This is part (d) of Statement P. Let $w$ be a non-valuative point with centre $x$ and support point $\xi$. Then $\xi$ is not the generic point of $X$, and $\xi \notin V(\pi)$, because $|\pi|_w = e^{-1} > 0$. Property (R) at $w$ is not defined, so Proposition 11.4.1 does not apply. The expected argument passes to the closure $Y = \overline{\{\xi\}}$. If $Y$ is $T$-stable, the closure frame $Z$ of $A$ along $Y$ (Definition 11.4.8) has $n(Z) \le n(A)$ and $n(Z) + j(Z) < n(A) + j(A)$ by Proposition 11.2.3(2), and $w$ induces a valuative point $\bar w$ of the link of $Z$, after the rescaling that makes $|\pi_Z|_{\bar w} = e^{-1}$. If also $m(Z) \le m(A)$, then $Z \in \mathcal B_{\mathrm{cl}}(A)$, and property (R) of $Z$ at $\bar w$ gives models on $Z$. A model $I_Z$ on $Z$ is to be lifted to $A$ as $I + I_Y^N$, where $I$ is a stable ideal of $A$ whose restriction to $Y$ is $I_Z$ and $I_Y$ is the ideal of $Y$, and one would show that the lift controls $J$ near $\operatorname{Fib}(w)$. None of these steps is proved in general: the lift need not be stable, its control has not been compared with control on $Z$, $m(Z) \le m(A)$ is open, and if $Y$ is not $T$-stable its $T$-stable closure may be all of $X$.

*Example.* Let $A$ be the trivial frame of $(\mathbb A^2, (x))$ and $w$ the point with $|f|_w = e^{-\operatorname{ord}_x f(x, 0)}$, centred at the origin, with kernel $(y)$ and support the generic point of $Y = V(y)$. Then $\operatorname{Fib}(w) = \{w\}$ (Lemma 8.4.5). The closure frame along $Y$ is the trivial frame of $(\mathbb A^1, (x))$, with $\mu = (1, 0, 0) <_{\mathrm{lex}} (2, 1, 0)$, and $w$ induces its unique link point $|x| = e^{-1}$. Take $J = (x, y)$. The unit ideal does not control $J$ at $w$: its centre is the origin, the log Taylor map sends $y$ to $y + Y$, and $|\mathrm{Tc}(J)|_w = 1 > e^{-1} = |J|_w$. On $Z$ the unit ideal controls $J\mathcal O_Y = (x)$, a boundary section. Its lift $\mathcal O_X \cdot x + I_Y = (x, y)$ controls $J$ at $w$: on $\operatorname{Bl}_{(x, y)}\mathbb A^2$, the centre of $w$ lies in the chart $y = xy_1$, because $|y/x|_w = 0$, and is the point $x = y_1 = 0$; the ring $k[x, y_1]$ is log regular for $(x)$ there, and $J$ pulls back to $(x)$, a boundary section. So in this example the lifted model works, and P8 holds at $w$ for this $J$.

The example also shows that a shortcut suggested by E6 fails. In E6 every level fibre contains valuative points, and one could hope to transfer P4 and P8 from a valuative point of the fibre to the whole fibre. For a frame with the trivial torus and the empty chain the level fibre of $w$ is $\{w\}$ (Lemma 8.4.5), so a non-valuative point is alone in its fibre and the closure frame cannot be avoided.

### The critical radius

The round frames of Definition 11.4.5 adjoin a new flow at a radius at which a given ideal still does not see it. The largest such radius is read off from the expansion of the ideal along the flow.

**Definition 11.4.3 (critical radius).** Let $A = (X, \pi, c)$ be a link frame, $\theta$ a Hasse-Schmidt map of $K$ and $\Lambda > 0$ such that $(\theta, \Lambda)$ satisfies (C1) and (C2) of Definition 11.1.4. Let $J$ be a stable ideal of $A$ and $z \in \mathcal L(A)$ with centre $x$. For $0 < \rho \le \Lambda$ put
$$
N_{J,z}(\rho) = \sup\bigl\{|\theta_d(f)|_z\,\rho^d : f \in J_x,\ d \ge 0\bigr\}.
$$
The *critical radius* of $J$ at $z$ is $\rho_J(z) = \max\{\rho \in (0, \Lambda] : N_{J,z}(\rho) = |J|_z\}$.

Node: SG0V10110S · Lean: `Singularity.LinkFrame.criticalRadius`, `Singularity.LinkFrame.isStable_snocFlow_iff_le_criticalRadius`

Lean: the critical radius is `Singularity.LinkFrame.criticalRadius`, with $N_{J,z}(\rho) = |J|_z$ as `Singularity.LinkFrame.FlowBounded`. The interval $(0, \rho_J(z)]$ is `Singularity.LinkFrame.flowBounded_iff_le_criticalRadius`, the bound $\rho_J(z) \ge \Lambda|J|_z$ is `Singularity.LinkFrame.mul_idealNorm_le_criticalRadius`, the longer chain is `Singularity.LinkFrame.snocFlow`, and the answers below to the two questions about the longer chain are `Singularity.LinkFrame.isChainExtension_iff` and `Singularity.LinkFrame.isStable_snocFlow_iff_le_criticalRadius`.

We check that the maximum exists and collect the properties used below. The term $d = 0$ gives $N_{J,z}(\rho) \ge \sup_f|f|_z = |J|_z$ (Proposition 7.1.6), and $|J|_z > 0$ because $J$ contains a power of $\pi$. For $d \ge 1$, (C2) gives $|\theta_d(f)|_z\rho^d \le |\theta_d(f)|_z\Lambda^d \le 1$, so $N_{J,z} \le 1$. Hence $N_{J,z}(\rho) = |J|_z$ if and only if $|\theta_d(f)|_z\rho^d \le |J|_z$ for all $f \in J_x$ and $d \ge 1$, and the set of such $\rho$ is
$$
(0, \Lambda] \cap \bigcap_{f, d \ge 1}\bigl(0, (|J|_z/|\theta_d(f)|_z)^{1/d}\bigr],
$$
an interval $(0, \rho_J(z)]$, closed on the right. Since $|\theta_d(f)|_z \le \Lambda^{-d}$ and $|J|_z \le 1$, each bound is at least $\Lambda|J|_z^{1/d} \ge \Lambda|J|_z$, so $\rho_J(z) \ge \Lambda|J|_z > 0$.

The supremum may be computed on generators. If $g_1, \dots, g_r$ generate $J_x$ and $f = \sum_ka_kg_k$ with $a_k \in \mathcal O_{X,x}$, then $\theta_d(f) = \sum_k\sum_{a + b = d}\theta_a(a_k)\theta_b(g_k)$, and $|\theta_a(a_k)|_z\rho^a \le 1$ by (C2); so
$$
N_{J,z}(\rho) = \max_k\sup_{b \ge 0}|\theta_b(g_k)|_z\,\rho^b .
$$
For $\rho \le \rho_1 < \Lambda$ the terms with $(\rho_1/\Lambda)^b < |J|_z$ never exceed $|J|_z$, so only finitely many $b$ matter, and $\log N_{J,z}$ is, on $(0, \rho_1]$, the maximum of finitely many affine functions $\log|\theta_b(g_k)|_z + b\log\rho$ of $\log\rho$: it is convex, nondecreasing and piecewise linear with integer slopes. Its graph is the Newton polygon of the expansion of $J$ along $\theta$ at $z$, and $\log\rho_J(z)$ is the end of its first, horizontal, segment. The number $N_{J,z}(\rho)$ is the norm of $J$ at the point obtained from $z$ by moving the centre along $\theta$ by a generic amount of size $\rho$; we do not need this interpretation.

The definition answers two questions about the longer chain. Let $0 < \rho \le \Lambda$. Conditions (C1) and (C2) for $(\theta, \rho)$ follow from those for $(\theta, \Lambda)$. Condition (C3) for $(\theta, \rho)$ says $|\theta_m(g)|_z\rho^m \le |\pi|_z$ for $g \in \pi_x$ and $m \ge 1$, that is $N_{\pi,z}(\rho) = |\pi|_z$. So *appending $(\theta, \rho)$ to $c$ gives a chain if and only if $\rho \le \rho_\pi(z)$ for every $z \in \mathcal L(A)$*. In that case, by the same reading of the definition, *a stable ideal $J$ of $A$ is stable for the longer chain if and only if $\rho \le \rho_J(z)$ for every $z \in \mathcal L(A)$*.

**Example 11.4.4 (a critical radius).** Let $A$ be the trivial frame of $(\mathbb A^2, (x))$, $\theta$ the translation $\theta(f)(x, y) = f(x, y + \varepsilon)$ and $\Lambda = 1$, which satisfy (C1) to (C3) (the example after Definition 11.1.4); and let $J = (y^2 - x^3, x^4)$, a stable ideal of $A$. The expansions of the generators are
$$
\theta(y^2 - x^3) = (y^2 - x^3) + 2y\,\varepsilon + \varepsilon^2, \qquad \theta(x^4) = x^4 .
$$
Let $w_s$ be the monomial point with $|x| = e^{-1}$ and $|y| = s$, $0 \le s \le 1$. Then $|y^2 - x^3|_{w_s} = \max(s^2, e^{-3})$ and $|J|_{w_s} = \max(s^2, e^{-3}, e^{-4}) = \max(s^2, e^{-3})$. By the formula on generators,
$$
N_{J,w_s}(\rho) = \max\bigl(s^2, e^{-3}, |2|s\rho, \rho^2\bigr) = \max\bigl(s^2, e^{-3}, \rho^2\bigr),
$$
since $s\rho \le \max(s, \rho)^2$. So $\rho_J(w_s) = \max(s, e^{-3/2})$, in every characteristic. In the coordinates $(\log\rho, \log N)$ the Newton polygon has two segments, of slopes $0$ and $2$, meeting at $\log\rho = \max(\log s, -3/2)$. At points of the skeleton below $|y| = e^{-3/2}$ the break is at $-3/2$: a disc of radius $\rho > e^{-3/2}$ around such a point contains points where $|y^2 - x^3| = \rho^2$.

Points off the skeleton have smaller critical radii. Let $w_C$ be the point $|f|_{w_C} = e^{-\operatorname{ord}_\tau f(\tau^2, \tau^3)/2}$, centred at the origin, with kernel $(y^2 - x^3)$, $|x| = e^{-1}$ and $|y| = e^{-3/2}$. Then $|J|_{w_C} = |x^4| = e^{-4}$ and
$$
N_{J,w_C}(\rho) = \max\bigl(e^{-4}, |2|e^{-3/2}\rho, \rho^2\bigr).
$$
If $p \ne 2$ the polygon has slopes $0$, $1$ and $2$, with breaks at $\log\rho = -5/2$ and $-3/2$, and $\rho_J(w_C) = e^{-5/2}$; if $p = 2$ the middle segment is missing and $\rho_J(w_C) = e^{-2}$. These are the minima over the link. Indeed every link point has $|J| \ge |x^4| = e^{-4}$. If $p = 2$ the only condition is $\rho^2 \le |J|$, which holds everywhere for $\rho \le e^{-2}$. If $p \ne 2$ and $\rho \le e^{-5/2}$, then $\rho^2 \le e^{-5} \le |J|$, and $|y|\rho \le |J|$: if $|y| \le e^{-3/2}$, then $|y|\rho \le e^{-4}$; if $|y| > e^{-3/2}$, then $|y^2| > |x^3|$, so $|J| \ge |y^2 - x^3| = |y|^2 > |y|e^{-3/2} \ge |y|\rho$. Hence $J$ is stable for the chain $(\theta, \rho)$ if and only if $\rho \le e^{-5/2}$ when $p \ne 2$, and $\rho \le e^{-2}$ when $p = 2$.

**Figure 11.4.1 (the Newton polygon of Example 11.4.4).** Axes $\log\rho \in [-3, 0]$ horizontally and $\log N$ vertically. Solid: the polygon at $w_s$ for $s \le e^{-3/2}$, horizontal at height $-3$ up to $\log\rho = -3/2$, then of slope $2$, reaching $0$ at $\log\rho = 0$. Dashed: the polygon at $w_C$ for $p \ne 2$, horizontal at height $-4$ up to $-5/2$, of slope $1$ up to $-3/2$, then of slope $2$; dotted, its variant for $p = 2$, horizontal up to $-2$ and then of slope $2$. The critical radii are marked on the horizontal axis.

### Round frames

**Definition 11.4.5 (round frame).** Let $A = (X, \pi, c)$ be a link frame, $\theta$ a Hasse-Schmidt map of $K$ and $\Lambda > 0$ such that appending $(\theta, \Lambda)$ to $c$ gives a chain, and let $\chi$ be the character of $\theta$ in (C1). For $0 < r \le \Lambda$ the *round frame* $A(\theta, r)$ is the following frame on $X' = X \times \mathbb A^1$, where $\mathbb A^1$ has the coordinate $t$:

- the torus is $T \times \mathbb G_m$, with $\mathbb G_m$ acting on $t$ with weight one and trivially on $X$;
- the boundary ideal is $\pi\mathcal O_{X'}$;
- the chain consists of the extensions $\theta'_i$ of the flows of $c$ with $\theta'_i(t) = t$, with the radii $\Lambda_i$, followed by the flow $\phi$ with $\phi(t) = t$ and $\phi(g) = \theta(g)|_{\varepsilon \mapsto t\varepsilon}$ for $g \in K$, that is $\phi_m(g) = t^m\theta_m(g)$, with radius $r$.

Node: SG0V10110T · Lean: `Singularity.LinkFrame.roundFrame`, `Singularity.LinkFrame.isStable_roundFrame_of_le_criticalRadius`

Lean: the round frame is `Singularity.LinkFrame.roundFrame`, on $X \times \mathbb A^1$ written as the cube frame of one variable, with the flow $\phi$ as `Singularity.LinkFrame.roundFlow`. The stability of $J\mathcal O_{X'}$ when $r \le \rho_J(z_0)$ everywhere, in the paragraph after the check below, is `Singularity.LinkFrame.isStable_roundFrame_of_le_criticalRadius`.

We check that $A(\theta, r)$ is a link frame. The graded pair is that of the cube frame $A_{\{v\}}$ for one variable, so it is a graded pair with invertible boundary (Definition 11.1.7), and by Proposition 11.2.3(1), $n(A(\theta, r)) = n(A)$ and $j(A(\theta, r)) = j(A) + 1$. The flows $\theta'_i$ are those of $A_{\{v\}}$, and (C1) to (C3) hold for them by the argument after Definition 11.1.7, which does not use the later flows. The map $\phi$ is the composite of the extension of $\theta$ to $K[t]$ fixing $t$ with the substitution $\varepsilon \mapsto t\varepsilon$, a ring homomorphism $K[t] \to K[t][[\varepsilon]]$ that sends a nonzero $h$ to a series with constant term $h$; so it extends to $K(t)$, as in Definition 11.1.7. Condition (C1): for $g \in K_\ell$, $\phi_m(gt^a) = \theta_m(g)t^{a + m} \in K_{\ell + m\chi}t^{a + m}$, so $\phi$ has character $(\chi, 1)$. For (C2) and (C3) let $z$ be a link point of $A(\theta, r)$ with centre $x'$ over $x \in X$, and $z_0$ the restriction of $z$ to $\mathcal O_{X,x}$, a point of $\mathcal L(A)$. For $P = \sum_ap_at^a$ with $p_a \in \mathcal O_{X,x}$,
$$
|\phi_m(P)|_z\,r^m = \Bigl|\sum_a\theta_m(p_a)t^{a + m}\Bigr|_z\,r^m \le \max_a|\theta_m(p_a)|_{z_0}\Lambda^m\Bigl(\frac{r}{\Lambda}\Bigr)^m \le 1,
$$
by (C2) for $(\theta, \Lambda)$ and $|t|_z \le 1$. The passage to quotients $P/h$ with $h$ a unit at $x'$ is the argument for (11.1.1), word for word, and gives (C2). For (C3), let $g_0$ generate $\pi_x$; then $|\phi_a(g_0)|_z r^a \le |\theta_a(g_0)|_{z_0}\Lambda^a \le e^{-1}$ for $a \ge 1$ by (C3) for $(\theta, \Lambda)$, and the Leibniz formula with (C2) finishes the proof as after Definition 11.1.7.

At a link point $z$ with $|t|_z = s$ the new flow satisfies $|\phi_m(g)|_z r^m = |\theta_m(g)|_z(sr)^m$ for $g \in K$: with radius $r$ it acts on functions on $X$ as $\theta$ with radius $sr$. So the coordinate $t$ records the radius, and its norm is a new coordinate on the link, with its own $\mathbb G_m$. The points with $|t|_z = 1$ carry the radius $r$ itself, and the points with $|t|_z < 1$ carry the smaller radii. If $J$ is a stable ideal of $A$ with $r \le \rho_J(z_0)$ for every $z_0 \in \mathcal L(A)$, then $J\mathcal O_{X'}$ is stable for $A(\theta, r)$: it is homogeneous and contains a power of $\pi$, the flows $\theta'_i$ are handled as in Proposition 11.3.2(2), and for $g \in J_x$ and $a \ge 1$, $|\phi_a(g)|_z r^a \le |\theta_a(g)|_{z_0}r^a \le |J|_{z_0}$, after which the Leibniz formula and (C2) give the bound for $J\mathcal O_{X'}$. So the round frame at a radius $r$ below the critical radii of $J$ carries the translates of $J$ by all amounts of size less than $r$ as one stable ideal.

**Question 11.4.6 (P5 and P7 from round frames).** Let $A$ be a link frame over an F-finite field with $m(A) \ge 1$ that has property (R) at every valuative point of $\mathcal L(A)$, and assume that every member of $\mathcal B_{\mathrm{rd}}(A)$ has global property (R). Does $\mathcal G(A)$ satisfy P5 and P7?

Node: SG0V10110V · Lean: `Singularity.LinkFrame.FrameSystem.Round`

This is part (e) of Statement P. The expected proof has five steps. (1) At a valuative point $z$ with $\operatorname{cod}_c(z) \ge 1$, clause (R3) gives a flow $\theta$ and a radius $\Lambda$ such that appending $(\theta, \Lambda)$ to the chain gives a chain and the orbit rank of the centre rises. (2) Expand the models at hand along $\theta$ and take a radius $r$ below their critical radii (Definition 11.4.3), so that they are stable for the round frame $A(\theta, r)$, or for the round frame of the cube frame $A_S$ when the data live on $L_S$. (3) Global property (R) of the round frame gives one model that controls the given ideals uniformly in the radius coordinate $t$, and its extension clause keeps the old model where $|t|$ is close to $1$. (4) For P5, read the result as the model called $X$ in P5 (not the variety $X$), on $S \cup \{v\}$ with $\ell_v = \log|t_v|$: clause (ii) of P5 is the extension clause near $\ell_v \ge -1$, clause (iii) is the relation $\rho(t, W; z)$ at the radii of the band $[l_0, l_1]$, and clause (i) is control of $\lambda_t$. (5) For P7, run the construction for the family $s_0, \dots, s_n$ at once, using the extension clause to keep $t_l \sim t_0$ on $\{\psi \le a'\}$.

Two of these steps are open. Step 3 needs the round frame, or some other frame that does the same work, to be a member of $\mathcal B_{\mathrm{rd}}(A)$, that is to have codimension less than $m(A)$; the example after Proposition 11.2.3 shows that the round frame $A(\theta, r)$ itself does not, even in the simplest case. Step 4 compares two different chains: the round frame has the flow $\phi$, while the cube frame $A_{S \cup \{v\}}$ of P5 has the translation $\tau_v$ of the coordinate with radius $e^{-N_v}$, and a model produced on one is not known to be stable for the other.

*Remark.* Adding $t$ to the boundary does not repair the count. In the example after Proposition 11.2.3, take the boundary $(xt)$ on $X' = \mathbb A^3$. At $q = (0, b, 0)$ the boundary characters are generated by $x$ and $t$, so $b(q) = 2$ and $\operatorname{cod}_c(q) = 3 - 0 - 2 = 1$. But at a closed point $q'' = (a, b, 0)$ with $a \ne 0$ the boundary near $q''$ is the smooth divisor $V(t)$, the point is fixed by the torus and invariant under $\phi$, because $\phi_1(y - b) = t$ and $\phi_m(y - b) = 0$ for $m \ge 2$, and $\operatorname{cod}_c(q'') = 3 - 0 - 1 = 2$. So the invariant is again $(2, 2, 1)$.

**Question 11.4.7 (codimension zero).** Let $A$ be a link frame over an F-finite field with $m(A) = 0$ that has property (R) at every valuative point of $\mathcal L(A)$. Does $\mathcal G(A)$ satisfy P5 and P7?

Node: SG0V10110W · Lean: `Singularity.LinkFrame.FrameSystem.CodimZero`

Lean: the question is the hypothesis `Singularity.LinkFrame.FrameSystem.CodimZero`, which is not proved. That $m(A) = 0$ means $\operatorname{cod}_c(z) = 0$ at every point of $V(\pi)$ is `Singularity.LinkFrame.m_eq_zero_iff`, and the bound $\operatorname{trdeg}_kK \le \omega_c(z)$ there, which is the form of the next paragraph, is `Singularity.LinkFrame.trdeg_le_orbitRank_of_m_eq_zero`.

This is part (f) of Statement P. When $m(A) = 0$, every point $z \in V(\pi)$ has $\dim\mathcal O_{X,z} \le o_c(z) + b(z)$: the torus, the flows and the boundary characters account for all directions at $z$. The expected statement is that every stable ideal controlled by a stable $s$ near a fibre becomes, after a stable log refinement of $s$, the integral closure of an ideal generated by boundary sections near the centre. Then the models needed by P5 and P7 come from the toric calculus of Sections 6.4 and 6.5: subdivisions of fans, which can be chosen compatibly in families. For E6 this holds in the strongest form, since every stable ideal of every cube frame is monomial, and P5 and P7 hold (the example in Section 11.3). For the frame of $(\mathbb A^2, (x))$ with the translation of $y$ of radius $\Lambda \le e^{-1}$, which also has $m = 0$ (Section 11.1), the ideal $(x, y)$ is stable and is not generated by boundary sections at the origin; after the blowup of $(x, y)$, itself a stable ideal, it pulls back to $(x)$ or $(y)$, both boundary sections. In general neither the existence of a stable refinement nor the toric description of the controlled ideals is known; the first is the question, left open in Section 11.1, whether the refinements of Chapter 9 are stable.

### Closure frames

**Definition 11.4.8 (closure frame).** Let $A = (X, \pi, c)$ be a link frame and $Y \subsetneq X$ a $T$-stable integral closed subset that meets $V(\pi)$, with normalization $\nu : \tilde Y \to Y$. A *closure frame* of $A$ along $Y$ is a link frame $Z = (\tilde Y, \pi_Z, c_Z)$ of the following form.

- The torus $T$ acts on $\tilde Y$ through its action on $Y$; the action need not be faithful, and $n(Z)$ and $j(Z)$ are computed from the function field $k(Y)$ as in Proposition 11.2.3(2).
- $\pi_Z$ is a $T$-stable invertible ideal on $\tilde Y$ such that $\tilde Y \smallsetminus V(\pi_Z)$ is regular, and, if $Y \not\subseteq V(\pi)$, such that $V(\pi_Z) \supseteq \nu^{-1}V(\pi)$.
- The flows of $c_Z$ are induced by flows $\theta_i$ of $c$ that preserve the local rings $\mathcal O_{X,y}$ for $y \in Y$ and leave $Y$ invariant in the sense of Section 11.1, with radii at most $\Lambda_i$.

Node: SG0V10110X · Lean: `Singularity.LinkFrame.ClosureFrame`, `Singularity.LinkFrame.ClosureFrame.n_add_j_lt`

A flow $\theta_i$ as in the third clause maps $I_{Y,y}$ into $I_{Y,y}[[\varepsilon]]$ and $\mathcal O_{X,y}$ into $\mathcal O_{X,y}[[\varepsilon]]$, so it induces a Hasse-Schmidt map of $\mathcal O_{Y,y}$ and of $k(Y) = k(\tilde Y)$; the radii have to be chosen so that (C2) and (C3) hold on $\tilde Y$, which is a condition because $\mathcal O_{\tilde Y}$ is larger than $\mathcal O_Y$. The empty chain is always allowed. If $Y \not\subseteq V(\pi)$ and $\tilde Y \smallsetminus \nu^{-1}V(\pi)$ is regular, the natural choice is $\pi_Z = \pi\mathcal O_{\tilde Y}$, which is invertible since $\pi$ is and $Y \not\subseteq V(\pi)$. If $Y \subseteq V(\pi)$, the ideal $\pi\mathcal O_{\tilde Y}$ is zero, and the boundary of $Z$ has to be chosen: a natural candidate is the ideal of the traces on $\tilde Y$ of the components of $V(\pi)$ that do not contain $Y$, together with the singular locus, but the definition does not fix it. By Proposition 11.2.3(2), every closure frame has $n(Z) \le n(A)$ and $n(Z) + j(Z) = \dim Y < n(A) + j(A)$, so $Z \in \mathcal B_{\mathrm{cl}}(A)$ if and only if $m(Z) \le m(A)$. Whether some closure frame along $Y$ satisfies this is open.

Lean: a closure frame is `Singularity.LinkFrame.ClosureFrame`, and $n(Z) + j(Z) < n(A) + j(A)$ is `Singularity.LinkFrame.ClosureFrame.n_add_j_lt`, and $n(Z) \le n(A)$ is `Singularity.LinkFrame.ClosureFrame.n_le`.

*Examples.* Let $A$ be the trivial frame of $(\mathbb A^2, (x))$, with $\mu(A) = (2, 1, 0)$. Along $Y = V(y)$, which is not contained in $V(\pi)$, the natural choice gives the trivial frame of $(\mathbb A^1, (x))$, with $\mu = (1, 0, 0)$. Along $Y = V(x) \subseteq V(\pi)$ no other component of $V(\pi)$ meets $Y$ and $Y$ is regular, so the candidate above is $\pi_Z = \mathcal O$, and the link of the resulting frame is empty. The choice $\pi_Z = (y)$ gives instead the trivial frame of $(\mathbb A^1, (y))$ of Example 11.2.5, with $\mu = (1, 0, 0)$. The choice matters for what the closure frame can control.

**Question 11.4.9 (P6 from closure frames).** Let $A$ be a link frame over an F-finite field such that every member of $\mathcal B_{\mathrm{cl}}(A)$ has global property (R). Does $\mathcal G(A)$ satisfy P6?

Node: SG0V10110Y · Lean: `Singularity.LinkFrame.FrameSystem.Closure`

This is part (g) of Statement P. One step of the expected proof can be carried out. Let $Z \in M_S$, $\psi \in \Phi_S$ and $C \subseteq \mathrm{Vis}_Z(\psi)$ be as in P6, and $z \in C$, with support point $\xi$ and centre $x'$ on $X_S$. As in the proof of Proposition 11.3.3, applied to $A_S$, the values at $z$ of log functions lie in $\mathbb Q\Gamma_z$, where $\Gamma_z$ is the value group of the valuation that $z$ induces on $\kappa(\xi)$. By the hypothesis of P6, $\operatorname{rr}(\Gamma_z) \ge |S| + 1$. This valuation dominates the local ring $R = \mathcal O_{\overline{\{\xi\}}, x'}$, so Theorem 4.3.2 gives
$$
|S| + 1 \le \operatorname{rr}(\Gamma_z) \le \dim R \le \dim\mathcal O_{X_S,x'} = \dim X_S - \dim\overline{\{x'\}} ,
$$
and since $\dim X_S = n(A) + j(A) + |S|$, the centre satisfies $\dim\overline{\{x'\}} \le n(A) + j(A) - 1$. Its image in $X$ is therefore not dense: the centre of $z$ lies over a proper closed subset of $X$. The expected proof continues: let $Y$ be the $T$-stable closure of the image of the centre, take a closure frame $Z_Y$ along $Y$, use global property (R) of $Z_Y$ to obtain a model on $Y$ that controls $\psi$ on a neighbourhood of the image of $C$, and lift it to $A$ as in Question 11.4.2 to obtain $Z'$ with $C \subseteq \mathrm{Vis}^\circ_{Z'}(\psi)$, matched with $Z$ on $\mathrm{Vis}_Z(\psi)$ by the extension clause of global property (R). The open problems are those of Question 11.4.2, the condition $m(Z_Y) \le m(A)$, and one more: the $T$-stable closure of a proper closed subset can be all of $X$, so the count above does not yet produce a proper $T$-stable $Y$.

### The proof of Theorem 11.2.4

*Proof of Theorem 11.2.4.* Let $\mathcal F$ be the class of link frames $A$ over $k$ with $n(A) \le n$, and $P(A)$ the statement that $A$ has global property (R). By Lemma 11.2.1 it suffices to prove the induction step. Let $A \in \mathcal F$, and assume that every $B \in \mathcal F$ with $\mu(B) <_{\mathrm{lex}} \mu(A)$ has global property (R).

The members of $\mathcal B_{\mathrm{rd}}(A)$ and $\mathcal B_{\mathrm{cl}}(A)$ have effective dimension at most $n(A) \le n$, so they lie in $\mathcal F$, and they satisfy $\mu(B) <_{\mathrm{lex}} \mu(A)$ by Proposition 11.2.3(3). Hence they have global property (R). By the hypothesis of the theorem, every member of $\mathcal F$, in particular $A$ and every member of $\mathcal B_{\mathrm{cl}}(A)$, has property (R) at every valuative point of its link.

We check the hypotheses of Proposition 11.3.6 for $A$, using Statement $\mathrm P_n(k)$, which applies because $n(A) \le n$. By part (a) of Statement P and Proposition 11.3.2(4), $\mathcal G(A)$ is a patching system. P1 and P2 are parts (b) and (c). P3 holds with $D = \max(1, n(A) + j(A))$ by Proposition 11.3.3. P4 and P8 hold at every valuative point of $\mathcal L(A)$ by Proposition 11.4.1, and at every other point by part (d), whose hypotheses on $\mathcal B_{\mathrm{cl}}(A)$ were established above; together they hold at every point of $L_\emptyset$, which is P4 and P8. If $m(A) \ge 1$, then P5 and P7 hold by part (e), whose hypotheses hold by the previous paragraph; if $m(A) = 0$, they hold by part (f). P6 holds by part (g). So $\mathcal G(A)$ is a patching system satisfying P1 to P8 with this $D$, and Proposition 11.3.6 shows that $A$ has global property (R). This is the induction step, and Lemma 11.2.1 gives global property (R) for every member of $\mathcal F$. $\square$

The proof uses the induction hypothesis only through the classes $\mathcal B_{\mathrm{rd}}(A)$ and $\mathcal B_{\mathrm{cl}}(A)$, and the hypothesis of the theorem only at valuative points. Everything that a frame must do beyond what Sections 11.3 and 11.4 prove is in Statement P.

**Example 11.4.10 (E6 and the cusp frame).** For E6, $m = 0$, and P1 to P8 hold directly (the example in Section 11.3). The induction step for E6 uses no other frame, and Theorem 10.2.1 gives global property (R), which the example after Definition 11.1.9 proved by hand.

Now let $A$ be the trivial frame of $(\mathbb A^2, (y^2 - x^3))$, the cusp $C = V(y^2 - x^3)$ as the boundary. It is a boundary pair, since $\mathbb A^2$ is regular, and $n = 2$, $j = 0$. With the trivial torus and the empty chain every closed set is invariant, so $o_c(z) = 0$ and $\operatorname{cod}_c(z) = \dim\mathcal O_{X,z} - b(z)$. At every closed point of $C$, including the origin, the only prime divisor of $\operatorname{Spec}\mathcal O_{X,z}$ in $V(\pi)$ is $C$, so $b = 1$ and $\operatorname{cod}_c = 2 - 1 = 1$; at the generic point of $C$, $\operatorname{cod}_c = 1 - 1 = 0$. So $m(A) = 1$ and $\mu(A) = (2, 1, 0)$. The codimension is positive at the smooth points of $C$ as well as at the origin, as for $(\mathbb A^2, (x))$ in Section 11.1.

The candidate new flow is the translation $\theta$ of $y$, which satisfies (C1) and (C2) with $\Lambda = 1$. By the discussion after Definition 11.4.3, it can be appended with radius $\rho$ exactly when $\rho \le \rho_\pi(z)$ for all link points $z$, and
$$
N_{\pi,z}(\rho) = \max\bigl(e^{-1}, |2y|_z\rho, \rho^2\bigr).
$$
At a point centred at a closed point $(a^2, a^3)$ with $a \ne 0$ we have $|y|_z = 1$, so $\rho_\pi(z) = e^{-1}$ if $p \ne 2$; at every point $|y|_z \le 1$. So the translation of $y$ can be appended with radius $\rho$ exactly when $\rho \le e^{-1}$ if $p \ne 2$, and $\rho \le e^{-1/2}$ if $p = 2$, where only the term $\rho^2$ remains. The monomial points centred at the origin are the points with $|x| = e^{-c}$, $|y| = e^{-d}$ and $\min(2d, 3c) = 1$; they form two segments meeting at the corner $w_0$, the monomial point with $c = 1/3$ and $d = 1/2$, and $\rho_\pi(w_0) = e^{-1/2}$ in every characteristic, since there $|2y|\rho \le e^{-1}$ and $\rho^2 \le e^{-1}$ both allow $\rho = e^{-1/2}$.

Closure frames appear at two places. The non-valuative points of $\mathcal L(A)$ are supported off $C$, for instance the point with kernel $(x)$, centred at the origin, with $|y| = e^{-1/2}$; along $Y = V(x)$ the closure frame with $\pi_Z = (y)$, the reduced trace of $C$, is the trivial frame of $(\mathbb A^1, (y))$, with $\mu = (1, 0, 0)$. For P6 the strata are inside $C$: the normalization of $C$ is $\mathbb A^1 \to C$, $\tau \mapsto (\tau^2, \tau^3)$, and the boundary of the closure frame has to be chosen, for instance $(\tau)$, the preimage of the singular point; with it the closure frame is the trivial frame of $(\mathbb A^1, (\tau))$, again with $\mu = (1, 0, 0)$.

**Figure 11.4.2 (the cusp frame).** The real picture of $C = V(y^2 - x^3)$ in the plane. The origin is marked "$\operatorname{cod} = 1$; round frame of the translation of $y$; radius $e^{-1/2}$ at the corner $w_0$". A smooth point of $C$ is marked "$\operatorname{cod} = 1$; radius $e^{-1}$ for $p \ne 2$". The curve itself is labelled "$\operatorname{cod} = 0$ at the generic point; closure frame $(\mathbb A^1, (\tau))$ through the normalization". The vertical line $x = 0$ is drawn dashed and labelled "support of a non-valuative point; closure frame $(\mathbb A^1, (y))$".

Global property (R) for every frame has been reduced to property (R) at points and Statement P. Chapter 12 uses one instance of the conclusion, the absolute form (Corollary 11.1.12) for the trivial frame of a pair, and from it deduces the one blowup theorem.
