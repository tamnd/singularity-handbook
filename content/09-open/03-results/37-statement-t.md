---
title: The statement (T) for surface valuations
nodes: [SG000000BR, SG0000003E, SG0000003F]
sources: [Gir83, Spi90, Pos24, CJS20, Mat, Cos87]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The statement (T) for surface valuations

This section reports the thirty-seventh research result. It is from the track FP (tamnd/singularity#320), and it is the task U1 of the second review of the road, research note 104 (tamnd/singularity#351). It works on Problem 3.33.14, the statement (T) in dimension 2. Section 3.33 proved (T) for the irrational valuations and for the exceptional curve valuations, and it left (T) open for the infinitely singular valuations, which carry the value group $\mathbb{Z}[1/p]$. This section proves (T) for every valuation of rank one in (H2), irrational and infinitely singular alike (Theorem 3.37.21). The valuations of rank 2 in (H2) are the exceptional curve valuations, and Theorem 3.33.15(3) already gives (T) for them. So (T) holds for every valuation of (H2), Problem 3.33.14 has a positive answer, and (D) holds for each instance of $\mathrm{PILU}_4$ that satisfies (H2) (Corollary 3.37.22). The section does not solve Problem 3.31.21: the instances whose implicit locus has dimension 3 or 4 stay open.

The proof has three steps. First, (T) is a statement on the residual ideal $J$ of $\Theta$, and $J$ is the singular ideal of the foliation $\ker dG$ for the boundary. Second, once the foliation is regular or multiplicative at one center, $J$ becomes $(1)$ after more point blowups. Third, the normal form theorem of Giraud for functions on regular surfaces of characteristic $p$ [Gir83] gives such a center. The proof of Giraud's key lemma has a false intermediate formula, and this section gives a corrected proof of the step that uses it (Counterexample 3.37.17 and Lemma 3.37.18).

The results come from research note 105 and from its check, research note 105a. The check read the proof of Giraud line by line, found the false formula, and found two serious gaps in note 105: the main theorem needs rank one, and the standard fact (S2') that note 105 used for the exceptional curves is not proved there. This section applies the twelve fixes of the check (see the Status).

We keep the conventions of Sections 3.31 and 3.33. So $k$ is algebraically closed of characteristic $p$. Let $\hat\mu$ be a valuation of $\operatorname{Frac} k[[x_1, x_2]]$ as in Definition 3.33.13: it has residue field $k$, it is centered at the maximal ideal, and it is not composite with a formal curve. A valuation with residue field $k$ is not divisorial, because a divisorial valuation has a residue field of transcendence degree 1.

### Motivation

Theorem 3.33.15(2) says that (T) for $G = \psi(a)$ gives (D) for the instance. In Section 3.33 the obstacle to (T) was the residual ideal: at a free point the boundary has one element, and a point blowup at a center that is not a stratum of $E$ changes $\Theta$ by a factor. The literature on surfaces that the referee of note 100 checked does not give (T) (Section 3.33, the part on surfaces). The new idea of note 104 is to look at the foliation $\mathcal{F} = \ker dG$. The ideal $\Theta_E(G)$ is $h \cdot J$, where $h$ is the greatest common divisor of the two coefficients and $J$ is the ideal of the coefficients of the log generator of $\mathcal{F}$. The factor $h$ is easy: the center of a valuation of rank one leaves every curve, so $h$ becomes a monomial. The ideal $J$ is the real problem, and it is a problem on foliations.

In characteristic 0 a foliation on a surface has finitely many invariant curves through a reduced singular point, and a valuation that is not a curve valuation leaves them. Note 104 sketched the proof in this way. In characteristic $p$ this fails. The derivation $\partial_y$ has the invariant curves $x - c y^p = 0$ for every $c \in k$ (Example 3.37.12). So the proof must not count invariant curves. The proof below uses only the boundary $E_n$: for large $n$ all its components are exceptional curves created after the foliation became regular or multiplicative, and the type of each such curve is known.

A reader needs Sections 3.31 and 3.33 from Definition 3.33.13 on.

### The setting

Let $R_0 = k[[x_1, x_2]]$, and let $R_0 \subset R_1 \subset \dots$ be the local rings at the centers $\xi_n$ of $\hat\mu$ of the successive point blowups of $\operatorname{Spec} R_0$. Each $\xi_n$ is a closed point with residue field $k$. Indeed, by properness $\hat\mu$ has a center on each blowup, and this center lies over the closed point. If it were the generic point of an exceptional curve, then $\mathcal{O}_{\hat\mu}$ would dominate a discrete valuation ring with the same fraction field, and $\hat\mu$ would be divisorial. Let $\widehat{B_n}$ be the completion of $R_n$. It is a ring $k[[u_1, u_2]]$. The point blowups $B_n$ of $B_0 = k[x_1, x_2]_{(x)}$ along $\hat\mu$, as in Section 3.33, have the same completions, because the blowup of $\operatorname{Spec} R_0$ at the closed point is the base change of the blowup of $\operatorname{Spec} B_0$ and the two closed fibres are the same line. For the same reason the blowup of $\operatorname{Spec} \widehat{B_n}$ at its closed point has the completion $\widehat{B_{n+1}}$ at the next center, so the chart formulas below can be computed in formal coordinates. We call this fact (Compl).

Let $P_n$ be the exceptional curve of the blowup of $\xi_{n-1}$. Let $E_0 = \emptyset$, and let $E_n$ be $P_n$ together with the strict transforms of the components of $E_{n-1}$ that pass through $\xi_n$. By induction, $E_n$ is the set of all exceptional curves over $R_0$ that pass through $\xi_n$. It has one or two components for $n \ge 1$, they are smooth, and they cross normally.

(Der) Let $R = k[[u_1, u_2]]$. Since $k$ is perfect, $R$ is free over $R^p = k[[u_1^p, u_2^p]]$ with the basis $u_1^i u_2^j$, $0 \le i, j < p$. So $\Omega_{R/\mathbb{F}_p} = \Omega_{R/R^p}$ is free with the basis $du_1, du_2$ (the equality holds because $d(r^p) = p r^{p-1} dr = 0$), every derivation of $R$ kills $R^p$ and is determined by its values on $u_1, u_2$, and $\ker d = R^p$. If $G \in R_0$ has $dG \ne 0$, then $dG \ne 0$ in each $\widehat{B_n}$, because the Jacobian determinant of $x \mapsto u$ is a nonzero monomial.

**Definition 3.37.1 (the residual ideal).** Let $R = k[[u_1, u_2]]$, let $E \subseteq \{1, 2\}$, and let $G \in R$ with $dG \ne 0$. Put $\omega_i = du_i / u_i$ for $i \in E$ and $\omega_i = du_i$ for $i \notin E$, and write $dG = A\, \omega_1 + B\, \omega_2$. Then $\Theta = \Theta_{u,E}(G) = (A, B)$, $h = \gcd(A, B)$, and the *residual ideal* is $J = \Theta / h = (a, b)$ with $A = h a$ and $B = h b$. Let $\delta_1, \delta_2$ be the basis of $T_R(-\log E)$ dual to $\omega_1, \omega_2$, so $A = \delta_1 G$ and $B = \delta_2 G$. On $\widehat{B_n}$ with $E = E_n$ we write $\Theta_n$, $h_n$ and $J_n$. The statement *(T) at step $n$* is: $J_n = (1)$ and $h_n$ is a unit times a monomial in the components of $E_n$. Equivalently, $\Theta_n = (u^g)$ with $\operatorname{supp} g \subseteq E_n$.

Lean: none yet

The ideal $\Theta$ depends only on $R$, $E$ and $G$, since $\omega_1, \omega_2$ is a basis of the module of log differentials. This is the ideal $\Theta_{u,E}(G)$ of Section 3.33, because $\delta_i = u_i \partial_i$ for $i \in E$ and $\delta_i = \partial_i$ otherwise. Since $R$ is factorial, $J$ is $(1)$ or primary to the maximal ideal. (T) on $\widehat{B_n}$ is the same as (T) in the algebraic coordinates of $B_n$ adapted to $E_n$, since $\Theta_E(G)$ does not depend on the adapted system of parameters. This is the form that Theorem 3.33.15(2) uses.

### Leaving a branch

The first standard fact is that the center of a valuation of rank one leaves every curve. Note 105 used it in the form (S2'): every nonzero element of $\widehat{B_m}$ becomes a unit times a monomial in the exceptional parameters. Its reason went through $k[[x_1, x_2]]$, and the check of note 105a showed that this reason fails for the components of $E_m$: they map to the maximal ideal of $k[[x_1, x_2]]$. The next lemma is the corrected statement (S2''). It covers all curves, exceptional or not, and it needs rank one.

**Lemma 3.37.2 (leaving a branch).** Let $\hat\mu$ have rank one, residue field $k$, and center at the maximal ideal, and let $m \ge 0$.

1. For each nonzero $g \in R_m$ there is $N \ge m$ such that for $n \ge N$ the center $\xi_n$ is not on the strict transform of $V(g)$, and $g$ is, in $R_n$, a unit times a monomial in the curves through $\xi_n$ that are exceptional for $\operatorname{Spec} R_n \to \operatorname{Spec} R_m$.
2. Each height one prime $\gamma$ of $\widehat{B_m}$ contains a nonzero element of $R_m$.
3. For each nonzero $f \in \widehat{B_m}$ there is $N \ge m$ such that for $n \ge N$, $f$ is, in $\widehat{B_n}$, a unit times a monomial in the curves through $\xi_n$ that are exceptional for $\widehat{B_m} \to \widehat{B_n}$. All these curves are components of $E_n$.

Lean: none yet

*Proof.* (1) We may assume that $g$ is not a unit. Write $g \circ \pi_{n,m} = (\text{monomial in the exceptional curves through } \xi_n) \cdot g_n$, where $g_n \in R_n$ is the strict transform. If $\xi_n$ is not on $V(g_n)$, then $g_n$ is a unit, and the same holds at every later center, since the later centers lie over $\xi_n$. Suppose that $\xi_n \in V(g_n)$ for all $n$. The rings $R_n$ are excellent, being essentially of finite type over $R_0$. By the resolution of curves on excellent regular surfaces by point blowups [S], the multiplicity of $g_n$ at $\xi_n$ is $1$ for $n \ge n_0$, so $V(g_n)$ is smooth at $\xi_n$. A smooth curve has one point on the exceptional curve of the blowup of a point on it, and it meets the exceptional curve transversally there. So $\xi_{n_0 + 1}$ is this point. Put $z = g_{n_0 + 1}$ and let $s \in R_{n_0 + 1}$ be an equation of $P_{n_0 + 1}$. Then $(z, s)$ is a regular system of parameters at $\xi_{n_0 + 1}$. The strict transform of $V(z)$ meets $P_{n_0 + 2}$ at the point of the chart $z = s z'$, $s = s$ with $z' = 0$, and in this chart $P_{n_0 + 2} = \{s = 0\}$ with the same function $s$. So $(z', s)$ is again a regular system of parameters at $\xi_{n_0 + 2}$, of the same form. By induction $z / s^j$ lies in the maximal ideal of $R_{n_0 + 1 + j}$ for all $j \ge 0$, so
$$\hat\mu(z) - j\, \hat\mu(s) > 0 \quad \text{for all } j.$$
Here $\hat\mu(s) > 0$, because $s$ lies in the maximal ideal of $R_{n_0 + 1}$, which $\hat\mu$ dominates. The values lie in $\mathbb{R}$ since $\hat\mu$ has rank one, so this is false for large $j$. This contradiction proves (1).

(2) Let $\pi \in R_m$ be the generator of $\mathfrak{m}_{R_0} R_m$. It is a monomial in the components of $E_m$ (Section 3.33, after the fact (S2)). If $\gamma$ contains $\pi$, it contains the equation of one component of $E_m$, which lies in $R_m$. Otherwise $\pi \notin \gamma$. The ring $M = \widehat{B_m} / \gamma$ is a complete local domain of dimension 1, and $(x_1, x_2) M = \pi M$ is primary to its maximal ideal. So $M$ is separated for the $(x_1, x_2)$-adic topology, and $M / (x_1, x_2) M$ is finite over $k$. By the complete form of the lemma of Nakayama [Mat, Theorem 8.4], $M$ is a finite module over $R_0$. So the kernel $q$ of $R_0 \to M$ has $\dim R_0 / q = \dim M = 1$, and $q$ is a nonzero element of $\gamma \cap R_0 \subseteq \gamma \cap R_m$.

(3) Write $f = v \prod_i \gamma_i^{e_i}$ in the factorial ring $\widehat{B_m}$, with $v$ a unit and $\gamma_i$ prime. By (2) choose $g_i \in \gamma_i \cap R_m$, $g_i \ne 0$, so $\gamma_i$ divides $g_i$ in $\widehat{B_m}$. By (1) and (Compl), for large $n$, $g_i$ is a unit times a monomial in the equations of the exceptional curves through $\xi_n$, in $R_n$ and so in $\widehat{B_n}$. These equations are regular parameters, so they are prime in $\widehat{B_n}$. In a factorial ring a divisor of a unit times a monomial in primes is again a unit times a monomial in these primes. So the pullback of $\gamma_i$ has this form, and so has $f$. The exceptional curves through $\xi_n$ are components of $E_n$ by the description of $E_n$ above. $\square$

The detour through $R_m$ in (3) is needed because $\hat\mu$ is a valuation of $\operatorname{Frac} R_0$, not of the larger field $\operatorname{Frac} \widehat{B_m}$. Part (1) for $m = 0$ is the fact (S2) of Section 3.33. Applied to the equations of the components of $E_m$, part (1) says that the center eventually leaves every curve of $E_m$. This is the form that Proposition 3.37.13 needs.

**Example 3.37.3 (a valuation that does not leave an exceptional curve).** Let $\hat\mu$ be the monomial valuation with $\hat\mu(x) = (1, 0)$ and $\hat\mu(y) = (1, 1)$ in $\mathbb{Z}^2$ with the lexicographic order. It has rank 2, and it is composite with the order along the first exceptional curve. In the chart $x = s$, $y = s t$ we get $\hat\mu(s) = (1, 0)$ and $\hat\mu(t) = (0, 1)$, so the center is the origin of this chart, and $P_1 = \{s = 0\}$. In the chart $s = s' t$ we get $\hat\mu(s') = (1, -1) > 0$, so the next center is again the origin, the corner of $P_2 = \{t = 0\}$ and the strict transform $\{s' = 0\}$ of $P_1$. By induction $\hat\mu(s / t^j) = (1, -j) > 0$ for all $j$, and the centers stay on the strict transform of $P_1$ for ever, at corner points. This is the inequality of the proof of Lemma 3.37.2(1), and it holds here because $(1, 0)$ is infinitely larger than $(0, 1)$.

Lean: none yet

So Lemma 3.37.2 fails for the exceptional curve valuations, and the proof of Proposition 3.37.13 below does not apply to them. They are the rank 2 members of (H2), and Theorem 3.33.15(3) treats them by toric charts.

### The residual ideal under a point blowup

**Lemma 3.37.4 (persistence of $J = (1)$).** Let $R \to R'$ be the blowup of the closed point of $R = k[[u_1, u_2]]$, completed at a point of the exceptional curve $s = 0$, and let $E'$ be the exceptional curve together with the strict transforms of the components of $E$ through the new point. If $J = (1)$, then $J' = (1)$ and $h' = (h \circ \pi)\, s^e$ up to a unit, with $e \in \{0, 1\}$.

Lean: none yet

*Proof.* Write $A = h a$ and $B = h b$ with $(a, b) = (1)$, so $a$ or $b$ is a unit. If $a$ is not a unit, then $a \circ \pi \in s R'$, because $\mathfrak{m} R' = s R'$. Up to the symmetry of the two parameters, the new point is in the chart $u_1 = s$, $u_2 = s (t + \lambda)$ with $\lambda \in k$, or it is the point $t = 0$ of the chart $u_2 = s$, $u_1 = s t$.

*Case $E = \{1, 2\}$, chart $u_1 = s$, $u_2 = s(t + \lambda)$.* Here $du_1 / u_1 = ds / s$ and $du_2 / u_2 = ds / s + dt / (t + \lambda)$. If $\lambda = 0$, then $E' = \{s, t\}$ and $dG = (A + B)\, ds / s + B\, dt / t$. If $\lambda \ne 0$, then $E' = \{s\}$ and $dG = (A + B)\, ds / s + B (t + \lambda)^{-1} dt$, where $t + \lambda$ is a unit. In both cases $\Theta' = (A + B, B) = \Theta R'$, so $J' = J R' = (1)$ and $e = 0$. The other chart is symmetric.

*Case $E = \{1\}$, chart $u_1 = s$, $u_2 = s(t + \lambda)$.* The strict transform of $u_1 = 0$ does not meet this chart, so $E' = \{s\}$. Here $du_1 / u_1 = ds / s$ and $du_2 = s (t + \lambda)\, ds / s + s\, dt$, so $dG = (A + s (t + \lambda) B)\, ds / s + s B\, dt$ and $\Theta' = h\, (a + s (t + \lambda) b,\ s b)$. If $a$ is a unit, the first generator is a unit, $\Theta' = (h)$ and $e = 0$. If not, then $b$ is a unit and $a \circ \pi = s a_1$, so $\Theta' = h s\, (a_1 + (t + \lambda) b,\ b) = (h s)$ and $e = 1$.

*Case $E = \{1\}$, chart $u_2 = s$, $u_1 = s t$, point $t = 0$.* Here $t = 0$ is the strict transform of $u_1 = 0$, so $E' = \{s, t\}$. Since $du_1 / u_1 = ds / s + dt / t$ and $du_2 = s\, ds / s$, we get $dG = (A + s B)\, ds / s + A\, dt / t$ and $\Theta' = (A, s B) = h\, (a, s b)$. If $a$ is a unit, $e = 0$. If not, $b$ is a unit and $\Theta' = h s\, (a_1, b) = (h s)$, so $e = 1$. The case $E = \{2\}$ is symmetric.

*Case $E = \emptyset$, chart $u_1 = s$, $u_2 = s(t + \lambda)$.* Here $E' = \{s\}$, $du_1 = s\, ds / s$ and $du_2 = s(t + \lambda)\, ds / s + s\, dt$. So $dG = s (A + (t + \lambda) B)\, ds / s + s B\, dt$ and $\Theta' = s\, (A + (t + \lambda) B,\ B) = s\, \Theta R'$. So $J' = (1)$ and $e = 1$. The other chart is the same.

In each case $\Theta'$ is generated by $(h \circ \pi) s^e$ times a unit. $\square$

The program `blowT.py` of note 105 uses exactly these substitutions for the log form.

**Lemma 3.37.5 ($J = (1)$ is enough).** Let $\hat\mu$ have rank one. If $J_m = (1)$ for some $m$, then there is $N \ge m$ such that (T) holds at each step $n \ge N$.

Lean: none yet

*Proof.* By Lemma 3.37.4 and induction, for $n \ge m$ we have $J_n = (1)$ and, up to a unit, $h_n = (h_m \circ \pi_{n,m}) \prod_{m < j \le n} s_j^{e_j}$, where $s_j$ is the equation of $P_j$ at $\xi_j$, pulled back to $\widehat{B_n}$. By Lemma 3.37.2(3) applied to $h_m \in \widehat{B_m}$, there is $N$ such that for $n \ge N$, $h_m \circ \pi_{n,m}$ is a unit times a monomial in components of $E_n$. Each $s_j$ is the equation of an exceptional curve, and its total transform is a sum of exceptional curves, so its pullback is a unit times a monomial in the exceptional curves through $\xi_n$, which are the components of $E_n$. So $h_n$ is a unit times a monomial in $E_n$, and (T) holds at step $n$. $\square$

So (T) along $\hat\mu$ is equivalent to $J_m = (1)$ for some $m$. The rest of the section is about $J$.

### The foliation of G

Let $R = k[[u_1, u_2]]$, $K = \operatorname{Frac} R$, and $dG \ne 0$. The derivations $D$ of $K$ with $D G = 0$ form a $K$-line, because $[K : K^p] = p^2$ and $G \notin K^p$. Let $D = c_1 \partial_1 + c_2 \partial_2$ be a generator of this line with $c_1, c_2 \in R$ coprime. It is unique up to a unit, and we call it the *saturated generator*. The foliation is $\mathcal{F} = R D$.

**Lemma 3.37.6 ($p$-closed).** $D^p = f D$ with $f \in R$.

Lean: none yet

*Proof.* In characteristic $p$ the power $D^p$ of a derivation is a derivation, and $D^p(G) = 0$. So $D^p = f D$ with $f \in K$. The coefficients of $D^p$ lie in $R$ and $c_1, c_2$ are coprime, so $f \in R$. $\square$

**Lemma 3.37.7 (the log generator).** The vector field $v = b\, \delta_1 - a\, \delta_2$ generates the $R$-module $K D \cap T_R(-\log E)$. So $J = (a, b)$ is the ideal of the coefficients of the log generator of $\mathcal{F}$ in the basis $\delta_1, \delta_2$, and $J = (1)$ if and only if this generator does not vanish at the closed point.

Lean: none yet

*Proof.* $v(G) = b A - a B = h (b a - a b) = 0$, so $v \in K D \cap T_R(-\log E)$. Its coefficients $b, -a$ are coprime. An element $\varphi v$ with $\varphi \in K$ has coefficients in $R$ if and only if $\varphi \in R$, since $R$ is factorial and the coefficients of $v$ are coprime. $\square$

We say that $\mathcal{F}$ is *log regular for $E$* when $J = (1)$.

**Definition 3.37.8 (regular, multiplicative and invariant).** Let $D$ be the saturated generator.

1. $\mathcal{F}$ is *regular* at the closed point if $D$ does not vanish there, that is, $c_1$ or $c_2$ is a unit.
2. $\mathcal{F}$ is *multiplicative* if in some regular system of parameters $(x, y)$ of $R$ a generator of $\mathcal{F}$ is $\alpha x \partial_x + \beta y \partial_y$ with $\alpha, \beta \in \mathbb{F}_p^\times$. It is *radial* if also $\alpha = \beta$.
3. A smooth curve $z = 0$ through the closed point is *invariant* if $z$ divides $D(z)$, and *transverse* if $D(z)$ is a unit.

Lean: none yet

These notions do not depend on the generator or on the equation: $D(w z) = D(w) z + w D(z)$ for a unit $w$. An invariant curve is not transverse, since $z$ lies in the maximal ideal.

**Lemma 3.37.9 (regular normal form).** If $\mathcal{F}$ is regular, there are regular parameters $(x', y)$ with $\mathcal{F} = R\, \partial_y$. Here $y$ can be any parameter with $D(y)$ a unit.

Lean: none yet

*Proof.* Choose $y$ with $D(y)$ a unit, which is possible since $D$ does not vanish, and complete it to regular parameters $(x, y)$. Put $D' = D(y)^{-1} D$, so $D'(y) = 1$. The coefficients of $D'$ are coprime, so $D'^p = f' D'$ with $f' \in R$ as in Lemma 3.37.6. Apply both sides to $y$: $D'^p(y) = D'^{p-1}(1) = 0$ and $f' D'(y) = f'$. So $f' = 0$ and $D'^p = 0$. Put
$$x' = \sum_{i=0}^{p-1} \frac{(-y)^i}{i!}\, D'^i(x).$$
Since $D'\bigl((-y)^i / i!\bigr) = -(-y)^{i-1} / (i-1)!$ for $i \ge 1$, the two sums in $D'(x')$ cancel except for one term:
$$D'(x') = -\sum_{i=1}^{p-1} \frac{(-y)^{i-1}}{(i-1)!} D'^i(x) + \sum_{j=1}^{p} \frac{(-y)^{j-1}}{(j-1)!} D'^j(x) = \frac{(-y)^{p-1}}{(p-1)!} D'^p(x) = 0.$$
Also $x' \equiv x$ modulo $y$, so $(x', y)$ are regular parameters. By (Der), $D'$ is determined by $D'(x') = 0$ and $D'(y) = 1$, so $D' = \partial_y$ in the coordinates $(x', y)$. $\square$

**Lemma 3.37.10 (criteria for $J = (1)$).** Let $E$ consist of one or two smooth components through the closed point that cross normally.

1. At a regular point with $E = \{z\}$: $J = (1)$ if and only if $z$ is invariant or transverse.
2. At a regular point with $E = \{z_1, z_2\}$: the two components are not both invariant, and $J = (1)$ if and only if exactly one of them is invariant.
3. At a multiplicative point: $J = (1)$ if and only if every component of $E$ is invariant.

Lean: none yet

*Proof.* Complete the components of $E$ to regular parameters $(z_1, z_2)$, with $\delta_i = z_i \partial_{z_i}$ for the components of $E$ and $\delta_i = \partial_{z_i}$ otherwise. Then $D = D(z_1) \partial_{z_1} + D(z_2) \partial_{z_2}$, and the two coefficients are coprime. For an invariant component write $D(z_i) = z_i e_i$.

Let $g$ be the product of the components of $E$ that are not invariant. Then $g D$ is the log generator. Indeed, its log coefficients are $g D(z_i) / z_i$ for $z_i \in E$ and $g D(z_j)$ for $z_j \notin E$, and they lie in $R$. They are coprime. A prime $q$ that divides all of them is either a component $z_i$ that divides $g$, and then the coefficient of $\delta_i$ shows that $z_i$ divides $D(z_i)$, so $z_i$ is invariant, which is false; or $q$ is prime to $g$, and then $q$ divides $D(z_1)$ and $D(z_2)$, which is false. By Lemma 3.37.7, $J$ is the ideal of the log coefficients of $g D$.

(1) Take $z = z_1$. If $z$ is invariant, $D(z_1) \in \mathfrak{m}$, so $D(z_2)$ is a unit, and the log coefficients are $(e_1, D(z_2))$. So $J = (1)$. If $z$ is not invariant, the log coefficients are $(D(z_1), z_1 D(z_2))$, the second lies in $\mathfrak{m}$, and $J = (1)$ if and only if $D(z_1)$ is a unit.

(2) If both components are invariant, $D(z_1)$ and $D(z_2)$ lie in $\mathfrak{m}$, and $D$ vanishes at the closed point, which is false. If exactly $z_1$ is invariant, $D(z_2)$ is a unit, the log coefficients are $(z_2 e_1, D(z_2))$, and $J = (1)$. If neither is invariant, the log coefficients are $(z_2 D(z_1), z_1 D(z_2))$, both in $\mathfrak{m}$, and $J \ne (1)$.

(3) First we show that $D(z) / z$ is a unit for each invariant smooth curve $z = 0$. Let $D_0 = \alpha x \partial_x + \beta y \partial_y$ be a generator as in Definition 3.37.8, with $D = w D_0$ for a unit $w$, and let $D_0(z) = e z$. Write $z = \ell + q$ with $\ell \ne 0$ linear and $q \in \mathfrak{m}^2$. The derivation $D_0$ maps $\mathfrak{m}^2$ into itself and acts on $\mathfrak{m} / \mathfrak{m}^2$ by the invertible diagonal map $L$ with the eigenvalues $\alpha$ and $\beta$. Modulo $\mathfrak{m}^2$ the equation $D_0(z) = e z$ gives $L(\ell) = e(0) \ell$. So $e(0) \in \{\alpha, \beta\}$ is not $0$, and $D(z) / z = w e$ is a unit. Now, if every component of $E$ is invariant, then $g = 1$ and the log coefficient $D(z_1) / z_1$ of the component $z_1 \in E$ is a unit, so $J = (1)$. If some component $z_i \in E$ is not invariant, then $g \in \mathfrak{m}$, and every log coefficient lies in $\mathfrak{m}$: for an invariant $z_j \in E$ it is $g e_j$, for a component $z_j \in E$ that is not invariant it is $(g / z_j) D(z_j)$ with $D(z_j) \in \mathfrak{m}$, since $D$ vanishes at the point, and for $z_j \notin E$ it is $g D(z_j)$. So $J \ne (1)$. $\square$

**Lemma 3.37.11 (blowup of regular and multiplicative points).** Let $R \to R'$ be the blowup of the closed point, completed at a point of the exceptional curve $P = \{s = 0\}$, and let $D'$ be the saturated generator on $R'$.

1. (R) Let $\mathcal{F} = R\, \partial_y$ in the coordinates $(x, y)$. In the chart $x = s$, $y = s (t + \lambda)$ the point is regular with $D' = \partial_t$. At the point $t = 0$ of the chart $y = s$, $x = s t$ the point is multiplicative with $D' = s \partial_s - t \partial_t$, and it is radial if and only if $p = 2$. At each point $P$ is invariant.
2. (M) Let $\mathcal{F}$ be generated by $\alpha x \partial_x + \beta y \partial_y$. If $\alpha \ne \beta$, the point $t = 0$ of the chart $x = s$, $y = s t$ is multiplicative with the eigenvalues $(\alpha, \beta - \alpha)$, the point of the other chart is multiplicative with $(\alpha - \beta, \beta)$ in $(t, s)$, the other points are regular, and $P$ is invariant at each point. If $\alpha = \beta$, then $D' = \partial_s$ at each point of $P$, so each point of $P$ is regular and $P$ is transverse there. We then call $P$ *dicritical*.
3. (Tr) Let $\mathcal{F}$ be regular at the closed point and let $C$ be a smooth curve through it, transverse to $\mathcal{F}$. Then the strict transform $C'$ meets $P$ at one point, this point is regular, and $C'$ is transverse there.
4. (Inv) Let $C$ be a smooth invariant curve through the closed point. Then its strict transform $C'$ is invariant at its point on $P$.

Lean: none yet

*Proof.* We first show that $D'$ is a unit times $s^c D$ for some $c \in \mathbb{Z}$. Take the chart $x = s$, $y = s t'$ with $t' = t + \lambda$, and write $c_1 = D(x)$ and $c_2 = D(y)$. Then $D(s) = c_1$ and $D(t) = (c_2 - t' c_1) / s$. So $s^2 D$ maps the ring $R[y/x]$ into itself, and it extends to its localization and completion $R'$, where it kills $G$. Its coefficients in the basis $\partial_s, \partial_t$ are $s^2 c_1$ and $s (c_2 - t' c_1)$, and their greatest common divisor divides $s^2 \gcd(c_1, c_2 - t' c_1) = s^2 \gcd(c_1, c_2)$, computed in $R'$. Let $q \ne (s)$ be a height one prime of $R'$ that contains $c_1$ and $c_2$. If $q \cap R$ is the maximal ideal, then $s = x \in q$ and $q = (s)$, which is false. Otherwise $q \cap R$ is a prime that contains the ideal $(c_1, c_2)$, which is $(1)$ or primary to the maximal ideal, because $c_1$ and $c_2$ are coprime in the factorial ring $R$ of dimension 2. This is also false. So $\gcd(c_1, c_2)$ is a power of $s$ in $R'$, and $D' = (\text{unit})\, s^c D$. The other chart is the same.

(R) In the chart $x = s$, $y = s(t + \lambda)$: $D(s) = 0$ and $D(t) = 1 / s$, so $D' = \partial_t$, a regular point, and $D'(s) = 0$, so $P$ is invariant. In the chart $y = s$, $x = s t$: $D(s) = 1$ and $D(t) = -t / s$, so $D' = s \partial_s - t \partial_t$, a multiplicative point with the eigenvalues $(1, -1)$, radial if and only if $1 = -1$ in $\mathbb{F}_p$. Here $D'(s) = s$, so $P$ is invariant.

(M) In the chart $x = s$, $y = s t$: $D(s) = \alpha s$ and $D(t) = (\beta - \alpha) t$. If $\alpha \ne \beta$, these coefficients are coprime, so $D' = \alpha s \partial_s + (\beta - \alpha) t \partial_t$. At $t = 0$ this is multiplicative. At $t = \lambda \ne 0$, put $t = t'' + \lambda$; then $D'(t'') = (\beta - \alpha)(t'' + \lambda)$ is a unit, so the point is regular. In both cases $s$ divides $D'(s)$. The other chart is symmetric. If $\alpha = \beta$, then $D = \alpha s \partial_s$ in both charts, so $D' = \partial_s$ and $D'(s) = 1$.

(Tr) By Lemma 3.37.9 with $y$ an equation of $C$, $\mathcal{F} = R\, \partial_y$ with $C = \{y = 0\}$. The strict transform of $C$ meets $P$ only at the point $t = 0$ of the chart $x = s$, $y = s t$, where $C' = \{t = 0\}$ and $D' = \partial_t$ by (R). So the point is regular and $D'(t) = 1$ is a unit.

(Inv) Let $C = \{z = 0\}$ with $D(z) = e z$, $e \in R$, and let $z \circ \pi = s^d z'$, where $z'$ is the equation of $C'$. By the first paragraph, $D' = w s^c D$ with $w$ a unit. Apply $D'$ to $z \circ \pi = s^d z'$ and divide by $s^d z'$:
$$\frac{D'(z')}{z'} = w s^c e - d\, \frac{D'(s)}{s}.$$
The right side lies in $R'[1/s]$, and the left side lies in $R'[1/z']$. Since $R'$ is factorial and $s$, $z'$ are primes that are not associate, $R'[1/s] \cap R'[1/z'] = R'$. So $z'$ divides $D'(z')$. $\square$

So if the closed point is regular or multiplicative, every point of $P$ is regular or multiplicative, and $P$ is invariant, except when the point is radial, and then $P$ is dicritical.

**Example 3.37.12 (the invariant curves of $\partial_y$).** Let $G = x$ in $R = k[[x, y]]$. Then $\mathcal{F} = R\, \partial_y$, and $\partial_y$ kills each element of $k[[x, y^p]]$. So for each $c \in k$ the smooth curve $C_c = \{x - c y^p = 0\}$ is invariant. These curves are the zero sets of $G - (c^{1/p} y)^p$, and $d(G - \varphi^p) = dG$ for each $\varphi$. In characteristic 0 the only invariant curve of $\partial_y$ through the origin is $x = 0$. In characteristic $p$ there are infinitely many, all tangent to $x = 0$ to the order $p$.

Blow up the origin. In the chart $y = s$, $x = s t$, Lemma 3.37.11(R) gives the multiplicative point $D' = s \partial_s - t \partial_t$ at $t = 0$, and the strict transform of $C_c$ is $t - c s^{p-1} = 0$. It is invariant, as Lemma 3.37.11(Inv) says:
$$(s \partial_s - t \partial_t)(t - c s^{p-1}) = -t + c (1 - p) s^{p-1} = -(t - c s^{p-1}).$$
Here $D'(z)/z = -1$ is one of the two eigenvalues, as in the proof of Lemma 3.37.10(3). So also the multiplicative point $s \partial_s - t \partial_t$ has infinitely many smooth invariant curves through it, while in characteristic 0 it has only $s = 0$ and $t = 0$. A valuation can follow such a curve for many steps, and there is no finite list of special curves that it must leave. This is why the sketch of note 104, which counted the invariant curves, does not work, and why Proposition 3.37.13 looks only at the components of $E_n$.

Lean: none yet

### From a regular or multiplicative center to log regularity

**Proposition 3.37.13 (log regularity).** Let $\hat\mu$ have rank one, and assume that $\mathcal{F}$ is regular or multiplicative at the center of $\widehat{B_m}$. Then $J_n = (1)$ for all large $n$. So (T) holds along $\hat\mu$ by Lemma 3.37.5.

Lean: none yet

*Proof.* By Lemma 3.37.11 and induction, each center $\xi_n$ with $n \ge m$ is regular or multiplicative. For $j > m$ the curve $P_j$ is invariant or dicritical, since $\xi_{j-1}$ is regular or multiplicative. By Lemma 3.37.11(Inv) and induction, an invariant $P_j$ is invariant at each later center on its strict transform. If $P_j$ is dicritical and $\xi_n$ lies on its strict transform, then $\xi_n$ is regular and $P_j$ is transverse at $\xi_n$. For $n = j$ this is Lemma 3.37.11(M). For the step from $n$ to $n + 1$: $\xi_n$ lies on the strict transform too, since it is the image of $\xi_{n+1}$, and Lemma 3.37.11(Tr) says that the only point of the strict transform on $P_{n+1}$ is regular and transverse.

The components of $E_n$ are the exceptional curves through $\xi_n$. Those created at a step at most $m$ are strict transforms of components of $E_m$. By Lemma 3.37.2(1) applied to the equations of the components of $E_m$, there is $N \ge m$ such that for $n \ge N$ the center $\xi_n$ is on none of their strict transforms. Fix $n \ge N$ with $n > m$. Then each component of $E_n$ is the strict transform of some $P_j$ with $m < j \le n$, and there are one or two of them.

If $\xi_n$ is multiplicative, no dicritical curve passes through it, by the first paragraph. So every component of $E_n$ is invariant, and $J_n = (1)$ by Lemma 3.37.10(3).

If $\xi_n$ is regular and $E_n$ has one component, it is invariant, or it is dicritical and then transverse. So $J_n = (1)$ by Lemma 3.37.10(1).

If $\xi_n$ is regular and $E_n$ has the two components $P_i$ and $P_j$ with $i < j$, they are not both invariant, by Lemma 3.37.10(2). They are not both dicritical. Indeed, if $P_j$ is dicritical, then $\xi_{j-1}$ is radial. But $\xi_{j-1}$ is the image of $\xi_n$, and it lies on the strict transform of $P_i$, also when $i = j - 1$. If $P_i$ were dicritical, then $\xi_{j-1}$ would be regular by the first paragraph, and not radial. So exactly one of them is invariant, the other is dicritical and so transverse, and $J_n = (1)$ by Lemma 3.37.10(2). $\square$

### The normal form of Giraud

It remains to find one center where $\mathcal{F}$ is regular or multiplicative. This is the content of the normal form theorem of Giraud [Gir83]. We state what we use, and we follow the check of note 105a, which read the paper in the original.

Let $X$ be a regular scheme of dimension 2 in characteristic $p$ with $\Omega_X$ of finite rank, and let $f \in \mathcal{O}(X)$ not be a $p$-th power. Giraud defines $E(f)$ as the reduced locus where $df \in \mathfrak{m} \Omega$, that is, where all coefficients of $df$ vanish. Condition (*) at a point says that $E(f)$ is a divisor with normal crossings there. Under (*), $J(X, f, E(f))$ is the ideal of the coefficients of $df$ in the log differentials along $E(f)$. It is the product $\mathcal{B} \cdot H$ of an invertible ideal $\mathcal{B}$, the greatest common divisor, and the *residual ideal* $H$, of finite colength. Let $c(\xi)$ be the length of $\mathcal{O}_\xi / H_\xi$ and $m(\xi)$ the order of $H_\xi$. Condition (**) at $\xi$ says that (*) holds and that $J(X, f, E(f))$ is the ideal of a divisor with normal crossings.

Under (*), the support of $\mathcal{B}$ lies in $E(f)$: a prime that divides all log coefficients divides all ordinary coefficients, so its curve lies in $E(f)$. So $\mathcal{B}$ is a monomial in the components of $E(f)$, and (**) holds at $\xi$ if and only if $c(\xi) = 0$. A point of $E(f)$ is a *crossing point* if it lies on two components of $E(f)$. If $c(\xi) > 0$, then $df$ vanishes at $\xi$, so $\xi \in E(f)$. Giraud's invariants are taken with respect to his own boundary $E(f)$, not with respect to the boundary $E_n$ of the blowups along $\hat\mu$. So $c$ is like a Milnor number of note 104, but it is not the same: Lemma 3.37.16 below consists of inequalities with weights, and it is not the formula of characteristic 0 that note 104 expected.

**Theorem 3.37.14 (Giraud, [Gir83, Theorem 2.4]).** Let $X$ be a regular scheme of characteristic $p > 0$ and dimension 2 with $\Omega_X$ of finite rank, and let $f \in \mathcal{O}(X)$ not be a $p$-th power. Then there is a composite $u \colon X' \to X$ of blowups of closed points such that $f \circ u$ satisfies (**) at every point of $X'$.

Lean: none yet

**Proposition 3.37.15 (Giraud, [Gir83, Proposition 1.5]).** Condition (**) holds near $\xi$ if and only if near $\xi$ one can write $f = g^p + x^a w$ with: (a) $x_1, \dots, x_r$ part of a regular system of parameters at $\xi$; (b) $a(i) \ge 2$ for all $i$; (c) either (c-1) $a \not\equiv 0$ modulo $p$ and $w$ is a unit, or (c-2) $x_1, \dots, x_r, w$ are differentially free, that is, $dx_1, \dots, dx_r, dw$ are linearly independent in $\Omega \otimes k(\xi)$.

Lean: none yet

**Lemma 3.37.16 (Giraud, [Gir83, Lemma 2.3]).** Assume (*), let $\xi$ be a closed point with $c = c(\xi)$ and $m = m(\xi)$, and let $\xi'$ run over the points above $\xi$ on the blowup of $\xi$, with $c' = c(\xi')$.

1. If $\xi$ is a crossing point, then $\sum_{\xi'} (k(\xi') : k(\xi))\, c' \le c - m(m+1)/2$.
2. If $\xi$ is not a crossing point, then $c' \le c - m(m-1)/2$ for each $\xi'$.
3. If $\xi$ is not a crossing point and $c' = c > 0$, then $m = 1$, and $\xi'$ is the crossing point of the exceptional curve with the strict transform of the component of $E(f)$ through $\xi$.

Lean: none yet

Statement (3) is for $\omega = df$; Giraud proves (1) and (2) for more general forms. The hypotheses hold for us. The scheme $X = \operatorname{Spec} k[[x_1, x_2]]$ is regular of dimension 2, and $\Omega_{X / \mathbb{F}_p} = \Omega_{R/R^p}$ is free of rank 2 by (Der). Giraud notes that the hypothesis is stable under blowups and completion. So Theorem 3.37.14 applies to $f = G$ itself, with no algebraization of the formal power series $G$.

Giraud's proof of Lemma 3.37.16 is in his Sections 2.5 and 2.6. The check of note 105a found the following error there.

**Counterexample 3.37.17 (formulas (6) and (7) of Giraud's 2.6).** In 2.6 Giraud writes $f = \sum f_{i,j,b}^p x^i y^j u^b$, where $u$ is a $p$-basis of the residue field and $0 \le i, j < p$. He puts $r = \inf \operatorname{ord}_M f_{i,j,b}$ over $(i, j, b) \ne 0$, lets $Q$ be the set of indices where $r$ is reached, and puts $s = \inf\{i + j : (i, j, b) \in Q\}$. He claims
$$(6) \quad pr + s = \operatorname{ord}_M (f - f_{0,0,0}^p) = \operatorname{ord}_M (x f'_x, y f'_y, f'_h),$$
by way of (7): $f = f_{0,0,0}^p + g + g'$ with $g' \in M^{pr + s + 1}$. Formulas (6) and (7) are false. Let $p = 5$ and $f = x^4 y^4 + x^5 y$, over a perfect residue field, so there is no $u$. Then $f_{4,4} = 1$ and $f_{0,1} = x$, so $r = 0$, $Q = \{(4, 4)\}$, $s = 8$ and $pr + s = 8$. But $\operatorname{ord}_M f = 6$. Also $x f'_x = 4 x^4 y^4$ and $y f'_y = 4 x^4 y^4 + x^5 y$, so $\operatorname{ord}_M (x f'_x, y f'_y) = 6$.

Lean: none yet

The reason is that a coefficient of order $r + 1$ with a small $i + j$ can beat a coefficient of order $r$ with a large $i + j$, because $i + j$ can be as large as $2p - 2$, which is more than $p$. The correct quantity is
$$\rho = \min_{(i,j,b) \ne 0} \bigl(p \operatorname{ord}_M f_{i,j,b} + i + j\bigr),$$
and with $\rho$ in place of $pr + s$ the rest of Giraud's 2.6 goes through. In the example, $\rho = \min(8, 5 + 1) = 6$. The lemma of Giraud is true. Note 105 read this proof only in outline and did not see the error. The next lemma is a complete proof of the step that uses (6) and (7), for a perfect residue field, which is our case.

**Lemma 3.37.18 (the step of Lemma 3.37.16(3), corrected).** Let $K$ be a perfect field, $R = K[[x, y]]$ with the maximal ideal $M$, and $f \in R$.

1. Write $f = \sum_{0 \le i, j < p} f_{ij}^p x^i y^j$. Then $\operatorname{ord}_M (x f'_x) = \min_{i \ne 0} (p \operatorname{ord} f_{ij} + i + j)$, with the initial form $\sum_T i\, (\operatorname{in} f_{ij})^p X^i Y^j$, where $T$ is the set of minimizers. The same holds for $y f'_y$ with $j$ in place of $i$. So $\operatorname{ord}_M (f - f_{00}^p) = \operatorname{ord}_M (x f'_x, y f'_y) = \rho$.
2. Assume that $df = x^a (A\, dx / x + B\, dy)$ with $a \ge 1$, $\gcd(A, B) = 1$ and $\operatorname{ord} A = 1 \le \operatorname{ord} B$, and that $E(f) = \{x = 0\}$ near the closed point. Then $A \equiv c x$ modulo $M^2$ with $c \ne 0$. After the blowup of the closed point, the residual ideal is $(1)$ at each point of the exceptional curve except the point $z = 0$ of the chart $x = y z$, which is the crossing point.

Lean: none yet

*Proof.* (1) Since $K = K^p$, we have $R = \bigoplus_{i,j<p} R^p x^i y^j$ and $\operatorname{gr}_M R = K[X, Y] = \bigoplus_{i,j<p} K[X^p, Y^p] X^i Y^j$. The initial form of $f_{ij}^p x^i y^j$ is $(\operatorname{in} f_{ij})^p X^i Y^j$, of degree $p \operatorname{ord} f_{ij} + i + j$, and these initial forms lie in distinct summands. So the initial forms of least degree do not cancel, and the order of a sum $\sum_{(i,j)} g_{ij}^p x^i y^j$ is the least order of its terms. Since $d(f_{ij}^p) = 0$, we have $x f'_x = \sum i\, f_{ij}^p x^i y^j$ and $y f'_y = \sum j\, f_{ij}^p x^i y^j$, and $i$ is $0$ in $K$ only for $i = 0$. This gives the formulas.

(2) Here $x f'_x = x^a A$ has order $a + 1$, so by (1) its initial form is $\Phi = X^a \operatorname{in}(A) = X^a (c X + d Y)$ with $(c, d) \ne 0$. Each monomial of $\Phi$ comes from a summand $(i, j)$, and its exponent of $Y$ is congruent to $j$ modulo $p$. If $d \ne 0$, the monomial $X^a Y$ comes from a summand with $j = 1$, so $(i, 1) \in T$ for some $i \ne 0$, that is, $p \operatorname{ord} f_{i1} + i + 1 = a + 1$. By (1) for $y f'_y$, the term of index $(i, 1)$ gives $\operatorname{ord}(y f'_y) \le a + 1$. But $f'_y = x^a B$ with $\operatorname{ord} B \ge 1$, so $\operatorname{ord}(y f'_y) \ge a + 2$. This is a contradiction, so $d = 0$ and $c \ne 0$.

In the chart $x = y z$ we have $dx / x = dy / y + dz / z$, so
$$df = y^a z^a \bigl((A + y B)\, dy / y + A\, dz / z\bigr).$$
Write $A \circ \pi = y A_1$ and $B \circ \pi = y B_1$. The terms of degree $e \ge 2$ of $A$ give elements of $y^{e} R'$, so $A_1 \equiv c z$ modulo $y$, and also $A_1 + y B_1 \equiv c z$ modulo $y$. A height one prime $q \ne (y)$ of $R'$ that contains $A_1$ and $B_1$ would contract to a height one prime of $R$ that contains $A$ and $B$, by the argument of the proof of Lemma 3.37.11. So $\gcd(A_1, B_1)$ is a power of $y$, and it is $1$ since $y$ does not divide $A_1$. So the residual ideal is $H' = (A_1 + y B_1, A_1)$ near the points of this chart where $E(f) = \{y = 0\}$ or $\{y z = 0\}$. At a point $z = \lambda \ne 0$, $A_1$ is a unit, so $H' = (1)$. In the chart $y = x w$ at $w = 0$, $df = x^a \bigl((A + x w B)\, dx / x + x B\, dw\bigr)$ and $A \circ \pi = x (c + x(\dots))$, so the coefficient $(A + x w B)/x$ is a unit and $H' = (1)$. So only the point $z = 0$ of the chart $x = y z$ can have $c' > 0$. $\square$

In Giraud's proof of Lemma 3.37.16(3), the situation of (2) is his case (B) of 2.5 with $m = 1$. If $c' = c > 0$, then $\xi'$ is a zero of $H'$, so by (2) it is the crossing point. The check of note 105a read the other steps of Giraud's 2.5 and 2.6 line by line and found them correct.

Giraud deduces Theorem 3.37.14 from Lemma 3.37.16. Part (2) of the lemma bounds each $c'$ separately and not their sum, so the deduction needs a well founded order, which Giraud leaves implicit. We give it.

**Proposition 3.37.19 (Theorem 3.37.14 from Lemma 3.37.16).** Let $X$ and $f$ be as in Theorem 3.37.14, with $X$ noetherian. Blow up the points where (*) fails until (*) holds, and then blow up repeatedly the set of points where (**) fails. This process stops, and at the end (**) holds at every point.

Lean: none yet

*Proof.* The locus $E(f)$ is closed, and by the embedded resolution of curves on excellent regular surfaces by point blowups [S] finitely many point blowups make it a divisor with normal crossings. An isolated point of $E(f)$ becomes a curve after its blowup, since $df$ then lies in $s \Omega$ along the exceptional curve. If (*) holds and $\xi \in E(f)$ is blown up, then $df$ vanishes along the exceptional curve, for the same reason, and away from it the blowup is an isomorphism. So the new $E(f)$ is the exceptional curve together with the strict transform of $E(f)$, and (*) still holds.

Under (*), let $S = \{\xi : c(\xi) > 0\}$, the set of points where (**) fails. The residual ideal defines no curve, so $S$ is a closed set of dimension 0 in a noetherian scheme, hence finite. To each $\xi \in S$ attach the pair $(c(\xi), \varepsilon(\xi))$, with $\varepsilon = 0$ at a crossing point and $\varepsilon = 1$ otherwise, and order the pairs lexicographically. This order is well founded, so the multiset order on finite multisets of pairs is well founded (Dershowitz-Manna). Now blow up $S$. Outside $S$ nothing changes, and the points above $S$ are the only new points of the new set $S'$. Let $\xi \in S$. Since $c(\xi) > 0$, $H_\xi \ne (1)$ and $m(\xi) \ge 1$. If $\xi$ is a crossing point, Lemma 3.37.16(1) gives $c' \le c - 1$ for each $\xi'$ above it. If $\xi$ is not a crossing point, Lemma 3.37.16(2) gives $c' \le c$ for each $\xi'$, and by Lemma 3.37.16(3) equality holds only at the crossing point, whose pair is $(c, 0) < (c, 1)$. So each pair of $S$ is replaced by finitely many smaller pairs, and the multiset decreases. After finitely many steps $S$ is empty. $\square$

### A regular or multiplicative center

**Proposition 3.37.20 (a regular or multiplicative center).** For each $\hat\mu$ as in (H2) and each $G \in k[[x_1, x_2]]$ with $dG \ne 0$ there is $m$ such that $\mathcal{F} = \ker dG$ is regular or multiplicative at the center of $\widehat{B_m}$.

Lean: none yet

*Proof.* Apply Theorem 3.37.14 to $G$ on $X = \operatorname{Spec} k[[x_1, x_2]]$, and write $u$ as $X' = X_M \to \dots \to X_0 = X$, where $X_j \to X_{j-1}$ blows up a finite set $S_j$ of closed points. Let $\xi'_j$ be the center of $\hat\mu$ on $X_j$, a closed point with residue field $k$ (see the setting). If $\xi'_{j-1} \in S_j$, the local ring at $\xi'_j$ is the point blowup of the local ring at $\xi'_{j-1}$ along $\hat\mu$. If not, $X_j \to X_{j-1}$ is an isomorphism near $\xi'_j$. So the local ring of $X'$ at $\xi' = \xi'_M$ is $R_m$, where $m$ is the number of $j$ with $\xi'_{j-1} \in S_j$, and its completion is $\widehat{B_m}$. No factorization theorem is needed.

At $\xi'$ condition (**) holds, and Proposition 3.37.15 gives $G = g^p + x^a w$ in $R_m$. Passing to $\widehat{B_m} = k[[y_1, y_2]]$ keeps the properties (a) to (c): parts of regular systems of parameters, units and linear independence in $\Omega \otimes k$ do not change. Now $dG = d(x^a w)$. The map $\mathfrak{m} / \mathfrak{m}^2 \to \Omega \otimes k$, $z \mapsto dz$, is an isomorphism, since $d(\mathfrak{m}^2) \subseteq \mathfrak{m} \Omega$ and both sides have dimension 2. So differentially free elements of $\mathfrak{m}$ are part of a regular system of parameters. In dimension 2 we have $r \le 2$, and in case (c-2) $r \le 1$, since three elements are not differentially free in rank 2. In case (c-1), $r = 0$ cannot occur, since then $a$ is empty and $a \equiv 0$. For a form $P\, dy_1 + Q\, dy_2$ with $P, Q$ coprime, the saturated generator of its kernel is $Q \partial_1 - P \partial_2$, which is regular when $P$ or $Q$ is a unit. We go through the cases.

1. (c-1), $r = 1$: $d(x^a w) = x^{a-1}(a w\, dx + x\, dw)$ with $p \nmid a$ and $w$ a unit. The coefficient of $dx$ in $a w\, dx + x\, dw$ is $a w + x \partial_x w$, a unit. So $\mathcal{F}$ is regular.
2. (c-1), $r = 2$, say $p \nmid a_1$. If $p \mid a_2$, then $x_2^{a_2}$ is a $p$-th power and $dG = x_2^{a_2} x_1^{a_1 - 1} (a_1 w\, dx_1 + x_1\, dw)$, so $\mathcal{F}$ is regular as in case 1. If $p \nmid a_1 a_2$, replace $x_1$ by $x_1 w^{1/a_1}$. The root exists by the lemma of Hensel, since $k$ is algebraically closed and $p \nmid a_1$. Then $G = g^p + x_1^{a_1} x_2^{a_2}$ and $dG = x_1^{a_1 - 1} x_2^{a_2 - 1} (a_1 x_2\, dx_1 + a_2 x_1\, dx_2)$, so $\mathcal{F}$ is generated by $a_2 x_1 \partial_1 - a_1 x_2 \partial_2$. This is multiplicative, with the eigenvalues $a_2$ and $-a_1$ in $\mathbb{F}_p^\times$.
3. (c-2), $r = 0$: $dG = dw$, which does not vanish at the point. So $\mathcal{F}$ is regular.
4. (c-2), $r = 1$, $p \mid a$: $dG = x^a\, dw$, and $\mathcal{F} = \ker dw$ is regular.
5. (c-2), $r = 1$, $p \nmid a$, $w$ a unit: the form $a w\, dx + x\, dw$ does not vanish, so $\mathcal{F}$ is regular.
6. (c-2), $r = 1$, $p \nmid a$, $w(\xi') = 0$: then $(x, w)$ is a regular system of parameters, the saturated form is $a w\, dx + x\, dw$, and $\mathcal{F}$ is generated by $x \partial_x - a w \partial_w$. This is multiplicative, with the eigenvalues $1$ and $-a$ in $\mathbb{F}_p^\times$. $\square$

The proof uses only the conclusion (**) at the center and Proposition 3.37.15, and it reads off the type of $\mathcal{F}$, which does not involve any boundary. The boundary $E_n$ enters only through Lemma 3.37.10 and Proposition 3.37.13. Proposition 3.37.20 does not use the type of $\hat\mu$, and a nilpotent point of $\mathcal{F}$ needs no separate treatment: it is a point where (**) fails, and Theorem 3.37.14 removes it.

### The theorem

**Theorem 3.37.21 ((T) for valuations of rank one).** Let $\hat\mu$ be a valuation of $\operatorname{Frac} k[[x_1, x_2]]$ of rank one, with residue field $k$ and centered at the maximal ideal, and let $G \in k[[x_1, x_2]]$ with $dG \ne 0$. Then there is $N$ such that for every $n \ge N$, $\Theta_{u, E_n}(G) = (u^g)$ with $\operatorname{supp} g \subseteq E_n$ on $\widehat{B_n}$.

Lean: none yet

*Proof.* A valuation of rank one is not composite with a formal curve, so $\hat\mu$ is as in (H2). Proposition 3.37.20 gives $m$ such that $\mathcal{F}$ is regular or multiplicative at the center of $\widehat{B_m}$. Proposition 3.37.13 gives $J_n = (1)$ for large $n$, and Lemma 3.37.5 gives (T) for all larger $n$. $\square$

The proof uses that the residue field is $k$, so that all centers are closed points with residue field $k$, and that $\hat\mu$ has rank one, through Lemma 3.37.2. It uses nothing about the value group. So it covers the irrational valuations, for which Theorem 3.33.15(3) gave another proof, and the infinitely singular ones, with value groups such as $\mathbb{Z}[1/p]$, which Section 3.33 left open.

**Corollary 3.37.22 ((T) and (D) under (H2)).** Problem 3.33.14 has a positive answer: (T) holds for each $\hat\mu$ as in (H2) and each $G$ with $dG \ne 0$. So (D) holds for each instance of $\mathrm{PILU}_4$ that satisfies (H2).

Lean: none yet

*Proof.* By the classification of valuations on $k[[x_1, x_2]]$ [Spi90], a valuation in (H2) has rank one, or it has rank 2 and is an exceptional curve valuation (Section 3.33, after Definition 3.33.13). Theorem 3.37.21 treats the first case, and Theorem 3.33.15(3), with the fix 8 of note 103, the second. Then Theorem 3.33.15(1) gives (D) when $\psi(a)$ is a $p$-th power, and Theorem 3.33.15(2) gives (D) otherwise. $\square$

So, by Proposition 3.29.22, $\mathrm{PILU}_4$ holds for these instances. For the value group $\mathbb{Z}[1/p]$ the open part of Problem 3.31.21 is now the implicit locus of dimension 3 or 4. Note 105 also gives a second route, which is not needed: Theorem 3.31.2(2) in dimension 2 gives the normal form $G - c^p = u y^\alpha$ with $\alpha \not\equiv 0$ once $\Theta$ is monomial with full support, so one could try to prove Proposition 3.37.20 from Lemma 3.37.16 and Theorem 3.31.2 directly. This would repeat the proof of Giraud.

### Computations

**Proposition 3.37.23 (checks by computation).** The following are exact computations over $\mathbb{F}_p$ [C]. The programs of note 105 are in `lab105/`, in plain Python with the fixed seeds 1, 2 and 3.

1. The program `blowT.py` keeps the log form $(A, B)$ of $dG$ as power series over $\mathbb{F}_p$, truncated at the total degree $P$. It applies the chart rules of Lemma 3.37.4 and divides by the power $s^k$ of the exceptional parameter that it sees. At each step it checks that no variable of $E$ divides both coefficients, and this never failed, as Lemma 3.37.4 predicts. Under this check, (T) at a step is equivalent to $A(0) \ne 0$ or $B(0) \ne 0$. In 72 random walks of 40 steps at $P = 150$, with free, mixed and corner centers, (T) holds by step 3 and stays true to step 40.
2. The program `treeT.py` explores, level by level, all $\mathbb{F}_p$-rational centers below the centers where (T) fails, to depth 14 at $P = 90$. The examples, with nilpotent or zero linear part, are $y^2 + x^3$ ($p = 5, 7$), $y^2 + x^4$ ($p = 3$), $y^2 + x^5$ ($p = 5$), $y^3 + x^2 y^2 + x^5$, $y^3 + x^3 y + x^4 y^2 + x^8$, $y^3 + x^4 y + x^2 y^2$, $x y^2$ ($p = 3$), $x^3 + y^3 + x^2 y^2$, $y^2 + x^2 y + x^7$ ($p = 2$) and $y^5 + x^3 y^2 + x^7$ ($p = 5$). For $y^2 + x^3$ the tree of bad centers is finite of depth 2, for $y^2 + x^4$ of depth 1, and for $x^3 + y^3 + x^2 y^2$ of depth 0. For the other seven examples it is finite apart from one infinite branch, or two for $y^3 + x^4 y + x^2 y^2$. Each infinite branch repeats the chart $x = s$, $y = s t$ at $t = 0$, so it follows the smooth curve $y = 0$, which is not in $E$, and the program `curvechk.py` confirms at depth 14 that $y$ divides $A$ and $B$. So these branches follow a curve in $h$. They are not valuations of the fraction field, and they agree with Lemmas 3.37.2 and 3.37.5. For example, for $y^2 + x^5$ with $p = 5$ we have $dG = 2 y\, dy$ and $h = y$.
3. Along the finite bad paths the type of the linear part of the log vector field goes from nilpotent or zero to a semisimple linear part or to a regular point within three steps, as Proposition 3.37.20 predicts.

Lean: none yet

Two corrections of note 105a apply to these computations. First, the program drops the terms of total degree at least $P$. A term $x^i y^j$ with $i + j < P$ goes to $s^{i+j} t^{m}$, and it is dropped when $i + j + m \ge P$. So a term of $s$-order less than $P$ can be lost, and the computed $k$ can be larger than the true $s$-adic order, when $\lambda = 0$ or in the chart of the second variable. Note 105 said that the precision drops to $P - k$ with $k < P$ checked, and this misses the effect. It did not happen in the reported runs: note 105a ran the walks again at $P = 300$ and the trees at $P = 160$, and apart from the precision column the outputs are the same as at $P = 150$ and $P = 90$. Second, item 3 holds only for the finite bad paths. The program classifies the linear part of the log field $B \delta_x - A \delta_y$ before the division by $h$, and on the infinite branches $h$ contains $y$. There the type stays zero to depth 14, for example for $y^2 + x^5$ with $p = 5$. Note 105 stated item 3 for all bad paths. The check of note 105a reproduced all the outputs. The computations follow only the $\mathbb{F}_p$-rational centers, to depth 14, for eleven examples. They test the statements; they do not prove them.

### What this section does not prove

1. (D) when the implicit locus has dimension 3 or 4, for example the family Q2 of Proposition 3.33.17. Problem 3.31.21 is open there.
2. The case of a perfect field $k$ that is not algebraically closed. The only step that uses more than perfect is the root $w^{1/a_1}$ in case 2 of the proof of Proposition 3.37.20. It needs another argument there, or a base change.
3. A form of (T) in dimension 3. It would need a form of Lemmas 3.37.4 and 3.37.5 in dimension 3, with the results of Cossart, Jannsen and Saito [CJS20] for $h$, a form of Proposition 3.37.13 for regular and multiplicative points of a foliation of corank one, and a form of Proposition 3.37.20. Posva proves a resolution of 1-foliations on threefolds from a 3-dimensional form of Giraud's theorem due to Cossart [Pos24, Theorem 5.1.1], [Cos87]. But his statement is for varieties, his centers are not points, and his singularities in dimension 3 are not isolated. Note 105 did not study this [Q].
4. Problem 3.31.21 in the other open cases of Section 3.33: rank 2 with a coarsening that is not divisorial, and the rational rank 2 cases of Problem 3.33.19.

### Exercises

1. Let $p = 3$, $E = \{1, 2\}$ and $G = x y^2 + x^4$. Compute $A$, $B$, $h$ and $J$, and show that $J \ne (1)$.
2. Let $D = \partial_y$ and $p \ge 3$, with $G = x$. For $E = \{x - y^p\}$, $\{x - y\}$ and $\{x - y^2\}$, decide whether $z$ is invariant or transverse, compute $\Theta_E(G)$ in the coordinates $(z, y)$, and check Lemma 3.37.10(1).
3. Let $p = 3$ and $D = x \partial_x + 2 y \partial_y$. Blow up the origin, and show that the point $t = 0$ of the chart $x = s$, $y = s t$ is radial. Blow it up, and show that the new exceptional curve is dicritical.
4. Let $p = 3$ and $G = x^2 y$. Show that (**) holds at the origin in case (c-1) with $r = 2$, and that the point is radial. Blow it up, and show that at the point $t = 0$ of the chart $x = s$, $y = s t$ we have $\Theta_{\{s\}}(G) = (s^3)$, so that (T) holds there.
5. Show that $\rho \le pr + s$ in Counterexample 3.37.17, with equality when $p \in \{2, 3\}$. Then find $\rho$ and $pr + s$ for $p = 7$ and $f = x^6 y^6 + x^7 y$.
6. In Example 3.37.3, compute the values of the parameters at the first four centers, and check that the centers are corner points on the strict transform of $P_1$.
7. Prove (Der): show that $k[[u_1, u_2]]$ is free over $k[[u_1^p, u_2^p]]$ with the basis $u_1^i u_2^j$, $0 \le i, j < p$, and deduce that $\ker d = R^p$.

### Status

The results come from research note 105 and from its check, research note 105a. Lemmas 3.37.2, 3.37.4 to 3.37.7, 3.37.9 to 3.37.11 and 3.37.18, Propositions 3.37.13, 3.37.19 and 3.37.20, Theorem 3.37.21 and Corollary 3.37.22 are proved here. They use cited results: Giraud's Theorem 3.37.14, Proposition 3.37.15 and Lemma 3.37.16 [Gir83], with the corrected step of Lemma 3.37.18; the resolution of curves on excellent regular surfaces by point blowups [S]; the complete lemma of Nakayama [Mat]; the classification of valuations on $k[[x_1, x_2]]$ [Spi90]; and Theorem 3.33.15. This section applies the twelve fixes of note 105a. (1) Theorem 3.37.21 is stated for rank one, and Corollary 3.37.22 cites Theorem 3.33.15(3), with the fix 8 of note 103, for the rank 2 members of (H2). Example 3.37.3 shows that the rank 2 valuations do not leave an exceptional curve. (2) The fact (S2') of note 105 is replaced by Lemma 3.37.2, which covers the exceptional curves and needs rank one. Note 105a proved it in $\widehat{B_m}$ directly. Since $\hat\mu$ is a valuation of $\operatorname{Frac} k[[x_1, x_2]]$ and not of $\operatorname{Frac} \widehat{B_m}$, this section proves it on the local rings $R_m$ and passes to $\widehat{B_m}$ by part (2), which uses the complete lemma of Nakayama. (3) Formulas (6) and (7) of Giraud's 2.6 are false (Counterexample 3.37.17), and Lemma 3.37.18 gives the corrected proof of the step of Lemma 3.37.16(3) for a perfect residue field. The proof of Lemma 3.37.18(2) also checks the point of the second chart, which note 105a did not write out. (4) Giraud's invariant $c$ is taken for his boundary $E(df)$, so it is only an analogue of the Milnor number of note 104, and the section says so. (5) Proposition 3.37.19 gives the well founded order for the deduction of Theorem 3.37.14 from Lemma 3.37.16. (6) The hypotheses of Giraud are checked for $\operatorname{Spec} k[[x_1, x_2]]$, and the passage to the completion is stated. (7) Case (c-1) with $r = 0$ does not occur. (8) The proof of (Inv) shows that $D'$ is a unit times $s^c D$. (9) The proof of Lemma 3.37.10(3) treats the invariant and the other components of $E$ separately, and allows a unit multiple of the generator. Lemma 3.37.10(3) also assumes that $E$ is not empty, which the application satisfies. (10) The text after Proposition 3.37.23 corrects the description of the precision of `blowT.py`. (11) Item 3 of Proposition 3.37.23 holds only for the finite bad paths. (12) The proof of Giraud's Lemma 2.3 has now been read line by line, with the correction of item 3, so Proposition 3.37.20 is proved from the cited results and not from an outline. The finite bad trees have depth at most 2, as note 105a found. The map has nodes for the log-Jacobian ideal, for $\rho$ and for $\mathrm{PILU}_4$, which this section uses, and no nodes yet for its new statements. None of the statements has a Lean proof. An outside expert has not yet read the result.

### Notes and references

The results are in research notes 105 and 105a, which continue notes 100, 103, 103a and 104 and Sections 3.31 and 3.33. We list the items that this section uses.

- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983), 109-124. Definition 1.2, Proposition 1.5, Lemma 2.3 and Theorem 2.4 are Theorem 3.37.14, Proposition 3.37.15 and Lemma 3.37.16 here. Note 105a read the paper in the scanned original on Numdam, with the proof of Lemma 2.3 line by line. This paper is not yet in the map.
- [Pos24] Q. Posva, Resolution of 1-foliation singularities on surfaces and threefolds, arXiv:2405.05735v2. Theorem 4.0.1 resolves 1-foliations of rank one on normal surfaces over an algebraically closed field to at worst multiplicative singularities, and its proof starts from Giraud's theorem. It is stated for varieties and for the ordinary saturation, not the log one, so it does not apply as stated to a formal $G$, and this section uses Giraud directly. Theorem 5.1.1 treats foliations of corank one on threefolds.
- [Cos87] V. Cossart, the thesis, with the form of Giraud's theorem in dimension 3 that Posva uses [U].
- [Spi90] M. Spivakovsky, Valuations in function fields of surfaces, Amer. J. Math. 112 (1990). The classification of valuations on $k[[x_1, x_2]]$, used in Corollary 3.37.22.
- [Mat] H. Matsumura, Commutative ring theory. Theorem 8.4, the complete form of the lemma of Nakayama, in Lemma 3.37.2(2).
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv:0905.2191. Background for the resolution of curves on excellent regular surfaces, and for the dimension 3 remark.
- M. Hirokado, Singularities of multiplicative $p$-closed vector fields and global 1-forms of Zariski surfaces, J. Math. Kyoto Univ. 39 (1999), 455-468: quotients by multiplicative vector fields are toric. A. N. Rudakov and I. R. Shafarevich, Inseparable morphisms of algebraic surfaces, Math. USSR Izv. 10 (1976), 1205-1237: the basic theory of $p$-closed vector fields on surfaces. Both are background, and they are not yet in the map.

The criteria of Lemma 3.37.10 and the blowup formulas of Lemma 3.37.11 are elementary. Research note 105 does not know a source for them in this log form.
