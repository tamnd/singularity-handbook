---
title: The descent by perturbation of one coordinate
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The descent by perturbation of one coordinate

This section proves a descent inside the henselization. Question 3.59.15 asks: if $F \subseteq F' \subseteq F^h$ with $F'/F$ finite and M($F'$) holds, does M($F$) hold? We answer it in a family of cases. Let $B$ be a subfield of $F$ and $\eta \in F^h$ with $F \subseteq h(B(\eta))$. If M($B(\eta)$) holds and $\eta$ has a finite distance to the algebraic closure of $B$, then M($F$) holds (Theorem 9.4.6). The tool is the perturbation theorem of Section 3.52 in one variable over the base field $B$. We move $\eta$ to an element $\eta'$ of $F$ that is close to $\eta$. The Taylor map in the direction $\eta$ gives a valued isomorphism $B(\eta) \to B(\eta')$ (Lemma 9.4.3), and the relative form of Theorem 3.52.6 gives $h(B(\eta')) = h(B(\eta))$ (Lemma 9.4.4). So M passes to $B(\eta')$, and it goes up to $F$ by Lemma 3.45.8. Two corollaries follow (Corollaries 9.4.8 and 9.4.9). The second half of the section shows that the henselization keeps the transcendental type (Theorem 9.4.10). This answers the question that the research notes call Q$^h$. It also shows where Theorem 9.4.6 is new: over a base $B$ with M($B$), only when $\eta$ is not of transcendental type over $B$ (Propositions 9.4.13 and 9.4.14). The last part treats the exchange pairs of the Lean plan of Target T5 (Definition 9.4.19). A pair $(u, v)$ with $u \in F$ and $v \in F^h$ replaces the transcendence basis $(x, t_1, t_2)$ by $(x, u, v)$ (Lemma 9.4.20). The field $k(x, u, v)$ has M (Corollaries 9.4.21 and 9.4.22, which the plan calls P' and P''), and then M($F$) follows from Lemma 3.45.8 or from Theorem 9.4.6 (Corollary 9.4.23). These steps are proved in Lean.

### Setting

The general statements of this section (Lemmas 9.4.1 to 9.4.5, Lemma 9.4.7 and Theorem 9.4.10) concern valued fields of rank one, and they need no other data. In the other statements $(F, \nu)$ is a valued function field over $k$ of rank one. As in Section 9.1 we take its completion $\hat F$, the henselization $F^h$ inside $\hat F$, and an algebraic closure $\tilde\Omega$ of $\hat F$ with the unique extension of $\nu$. For a subfield $A$ of $F^h$ we write $h(A)$ for the henselization of $A$ inside $F^h$ (Section 3.52, before Lemma 3.52.1). By Lemma 3.52.1, parts 0 and 1, and Lemma 3.57.1, part 3, it is also the henselization of $A$ inside each henselian subfield of $\tilde\Omega$ that contains $A$. For a subfield $L$ of $\tilde\Omega$ we write $L^{ac}$ for the algebraic closure of $L$ in $\tilde\Omega$, and $L^{sep}$ for its separable closure. For $L \subseteq \hat F$ we write $\bar L$ for the closure of $L$ in $\hat F$. A subfield of $F^h$ that contains $k$ and is finitely generated over $k$ is a valued function field over $k$ with the restriction of $\nu$. Each subfield of $F$ that contains $k$ is finitely generated over $k$, because $F$ is.

For a valued field $(L, \nu)$ of rank one and an element $y$ of a valued field extension we put $\operatorname{dist}(y, L) = \sup_{c \in L}\nu(y - c) \in \mathbb{R} \cup \{\infty\}$. Let $y$ be transcendental over $L$. We say that $y$ is *dense* over $L$ if $\operatorname{dist}(y, L) = \infty$, that is, if $y$ lies in the closure of $L$. A dense element has a transcendental approximation type (Remark 3.58.8). So "of transcendental type" includes the dense case, and we write "not dense" to exclude it. If $\nu(y - L)$ has no largest element, then the approximation type of $y$ over $L$ is transcendental or algebraic (Definition 3.58.2). If $\nu(y - L)$ has a largest element, then $y$ has neither type. We call this the *fourth case*. It does not occur if $L(y)/L$ is immediate. Indeed, let $\nu(y - c)$ be the largest element of $\nu(y - L)$, with $c \in L$. Take $b \in L$ with $\nu(b) = \nu(y - c)$, and take $a \in L$ whose residue is the residue of $(y - c)/b$. Then $\nu(y - c - ab) > \nu(y - c)$, a contradiction. In the data of Target T5 the field $\hat F$ is immediate over $K_0$. So the fourth case does not occur if $K_0 \subseteq L$ and $y \in \hat F$. Then the three cases "dense", "of transcendental type and not dense" and "of algebraic type" are exclusive, and they cover each $y \in \hat F$ that is transcendental over $L$.

*The Taylor map in one variable.* Let $B$ be a field, and let $\eta$ be transcendental over $B$. Let $G = A/C \in B(X)$ with $C \ne 0$. The polynomial $C(\eta + Z) \in B[\eta][Z]$ has the constant term $C(\eta) \ne 0$, so it is a unit of $B(\eta)[[Z]]$. The map
$$T \colon B(\eta) \to B(\eta)[[Z]], \qquad G(\eta) \mapsto A(\eta + Z)C(\eta + Z)^{-1},$$
is a ring homomorphism over $B$. We write $T(y) = \sum_{l \ge 0}\partial^{[l]}(y)Z^l$. The maps $\partial^{[l]}$ are the Hasse derivatives in the direction $\eta$ over $B$. They are $B$-linear, $\partial^{[0]}$ is the identity, and $D = \partial^{[1]}$ is the $B$-derivation of $B(\eta)$ with $D(\eta) = 1$. This is the Taylor map of Section 3.52 with $n = 0$, $\zeta_0 = \eta$, and the field $B$ in the place of $k$. The valuation may be nontrivial on $B$ (Remark 3.52.15).

### The Taylor map and the valued isomorphism

**Lemma 9.4.1 (the transcendental type controls the algebraic approximations).** Let $(L, \nu)$ be a valued field of rank one, and let $y$ be an element of a valued field extension $(L', \nu)$ of $L$, of transcendental type over $L$. Let $\lambda = \operatorname{dist}(y, L)$. Let $\bar\nu$ be an extension of $\nu$ to an algebraic closure of $L'$, and let $L^{ac}$ be the algebraic closure of $L$ in it. Then $\bar\nu(y - a) < \lambda$ for each $a \in L^{ac}$. So $\operatorname{dist}(y, L^{ac}) = \lambda$, and the supremum over $L^{ac}$ is not attained.

Status: elementary. We give the proof, and we do not claim that it is new. Section 9.6 states it again with its converse (Lemma 9.6.1).

This statement is not in Lean.

*Proof.* If $\lambda = \infty$, then $y$ is transcendental over $L$ (Lemma 3.58.4, part 3), so $y \ne a$ and $\bar\nu(y - a) < \infty$. Now let $\lambda < \infty$. By Lemma 3.58.4, part 2, there is a pCs $(c_n)$ in $L$ with the limit $y$ such that $\gamma_n = \nu(y - c_n)$ is strictly increasing and cofinal in $\nu(y - L)$. So $\gamma_n < \lambda$ and $\gamma_n \to \lambda$. Assume that $a \in L^{ac}$ and $\bar\nu(y - a) \ge \lambda$. Let $f \in L[X]$ be the minimal polynomial of $a$, and write $f = \prod_{j = 1}^N(X - a_j)$ with $a_1 = a$ and with multiplicity. Let $J$ be the set of the $j$ with $\bar\nu(y - a_j) \ge \lambda$. Then $1 \in J$. For $j \in J$ we have $\gamma_n < \lambda \le \bar\nu(y - a_j)$, so $\bar\nu(c_n - a_j) = \gamma_n$. For $j \notin J$ we have $\gamma_n > \bar\nu(y - a_j)$ for large $n$, and then $\bar\nu(c_n - a_j) = \bar\nu(y - a_j)$. So for large $n$
$$\nu(f(c_n)) = |J|\gamma_n + \sum_{j \notin J}\bar\nu(y - a_j),$$
and this increases strictly, because $|J| \ge 1$. But the approximation type of $y$ fixes the value of $f$: there is $\beta \in \nu(y - L)$ such that $\nu(f(c))$ is the same for all $c \in L$ with $\nu(y - c) \ge \beta$. For large $n$ the element $c_n$ is such a $c$. This is a contradiction. So $\bar\nu(y - a) < \lambda$ for each $a \in L^{ac}$. The inequality $\operatorname{dist}(y, L^{ac}) \ge \lambda$ holds because $L \subseteq L^{ac}$. $\square$

The research plan of the target states the weak inequality $\bar\nu(y - a) \le \lambda$. The strict form holds, and it needs no extra hypothesis.

**Lemma 9.4.2 (the Hasse bound in one direction).** Let $B$ be a field, let $\eta$ be transcendental over $B$, and let $\nu$ be a valuation of $B(\eta)$ with real values. Let $\bar\nu$ be an extension of $\nu$ to $B^{ac}(\eta)$, and assume that
$$\Lambda = \sup_{a \in B^{ac}}\bar\nu(\eta - a) < \infty.$$
Then $\nu(\partial^{[l]}(y)) \ge \nu(y) - l\Lambda$ for each $y \in B(\eta)$ and each $l \ge 0$.

Status: a result of this project; the proof in this section has not had an outside reading. It is the case $n = 0$ of Lemma 3.52.9, with the field $B$ in the place of $k$.

Lean: the case of one generator of `Singularity.T3DistanceBound.isAnalyticBound_of_distance` (tamnd/singularity-lean#889), with the subfield $B$ in the place of $k$ and $\zeta = (\eta)$, with no named hypothesis. Lean takes $\eta$ in an algebraically closed field $\Omega$ with a valuation of real values that extends $\bar\nu$, and $B^{ac}$ as the algebraic closure of $B$ in $\Omega$. For each $c \in \Omega$ with $\nu(c) \ge \Lambda$ it gives $\nu(\partial^{[l]}(y)) \ge \nu(y) - l\nu(c)$ for each $y \in B(\eta)$ and each $l$, in the form `Singularity.T3QuotedInputs.IsAnalyticBound`. If $\nu$ is not trivial, the value group of $\Omega$ is divisible and so dense in $\mathbb{R}$, and these values $\nu(c)$ come as close to $\Lambda$ as we want. This gives the bound with $\Lambda$. If $\nu$ is trivial, the bound is trivial.

*Proof.* For $S = \sum_ls_lZ^l \in B^{ac}(\eta)[[Z]]$ put $\|S\| = \inf_l(\bar\nu(s_l) + l\Lambda) \in \mathbb{R} \cup \{\pm\infty\}$. The coefficient of $Z^l$ in $SS'$ is $\sum_{i \le l}s_is'_{l - i}$, and each term has the value at least $\|S\| - i\Lambda + \|S'\| - (l - i)\Lambda$. So $\|SS'\| \ge \|S\| + \|S'\|$. Let $A \in B[X]$ be nonzero, and write $A = c\prod_{i = 1}^N(X - a_i)$ with $a_i \in B^{ac}$. Then
$$A(\eta + Z) = A(\eta)\prod_{i = 1}^N(1 + u_iZ), \qquad u_i = (\eta - a_i)^{-1}.$$
We have $\bar\nu(u_i) = -\bar\nu(\eta - a_i) \ge -\Lambda$. The coefficient of $Z^l$ in the product is $A(\eta)e_l(u_1, \dots, u_N)$, where $e_l$ is the elementary symmetric polynomial of degree $l$. Each monomial of $e_l$ has the value at least $-l\Lambda$. So $T(A(\eta)) = A(\eta)(1 + U_A)$ with $U_A \in Z\,B^{ac}(\eta)[[Z]]$ and $\|U_A\| \ge 0$. Let $C \in B[X]$ be nonzero. Then $T(C(\eta))^{-1} = C(\eta)^{-1}\sum_{j \ge 0}(-U_C)^j$. The sum converges for the $Z$-adic topology, because $U_C$ has no constant term, and each coefficient is a finite sum. Each term has $\|(-U_C)^j\| \ge 0$, so the sum $S_C$ has $\|S_C\| \ge 0$. For $y = A(\eta)/C(\eta)$ we get $T(y) = y(1 + U_A)S_C$, so $\|T(y)\| \ge \nu(y)$. This says $\nu(\partial^{[l]}(y)) + l\Lambda \ge \nu(y)$ for each $l$. $\square$

**Lemma 9.4.3 (a perturbation is a valued isomorphism).** In the situation of Lemma 9.4.2, let $\eta'$ be an element of a valued field extension of $(B(\eta), \nu)$ with $\nu(\eta' - \eta) > \Lambda$, and put $\varepsilon = \nu(\eta' - \eta) - \Lambda > 0$. Then:

1. $\eta'$ is transcendental over $B$.
2. The $B$-isomorphism $\varphi \colon B(\eta) \to B(\eta')$ with $\varphi(\eta) = \eta'$ keeps $\nu$.
3. $\nu(\varphi(y) - y) \ge \nu(y) + \varepsilon$ for each $y \in B(\eta)$.

Status: a result of this project; the proof in this section has not had an outside reading. Part 1 is Lemma 3.52.5, part 3, with $n = 0$ and the field $B$ in the place of $k$.

This statement is not in Lean.

*Proof.* Put $z = \eta' - \eta$. Let $G \in B[X]$ be nonzero. The Taylor formula for polynomials gives $G(\eta') = G(\eta) + \sum_{l \ge 1}\partial^{[l]}(G(\eta))z^l$, a finite sum. By Lemma 9.4.2 the term of index $l$ has the value at least $\nu(G(\eta)) - l\Lambda + l\nu(z) = \nu(G(\eta)) + l\varepsilon$. So $\nu(G(\eta') - G(\eta)) \ge \nu(G(\eta)) + \varepsilon$. In particular $G(\eta') \ne 0$ and $\nu(G(\eta')) = \nu(G(\eta))$. This gives part 1, and part 2 on $B[\eta]$, hence on $B(\eta)$. For part 3, let $y = A(\eta)/C(\eta)$. Then
$$\varphi(y) - y = \frac{(A(\eta') - A(\eta))C(\eta) - A(\eta)(C(\eta') - C(\eta))}{C(\eta)C(\eta')}.$$
The numerator has the value at least $\nu(A(\eta)) + \nu(C(\eta)) + \varepsilon$, and the denominator has the value $2\nu(C(\eta))$. So $\nu(\varphi(y) - y) \ge \nu(y) + \varepsilon$. $\square$

### The relative perturbation

**Lemma 9.4.4 (the relative perturbation).** Let $(H, \nu)$ be a henselian valued field of rank one. Let $B \subseteq H$ be a subfield, and let $\eta \in H$ be transcendental over $B$, such that $\nu$ is nontrivial on $B(\eta)$. Let $\Lambda = \operatorname{dist}(\eta, B^{ac}) < \infty$, computed with the unique extension of $\nu$ to an algebraic closure of $H$. Put $L = h_H(B(\eta))$, and let $\eta' \in L$ with $\nu(\eta' - \eta) > \Lambda$. Then $h_H(B(\eta')) = L$.

Status: a result of this project; the proof in this section has not had an outside reading. It is Theorem 3.52.6 with $n = 0$, the field $B$ in the place of $k$, $\zeta_0 = \eta$ and the bound $C_0 = \Lambda$ of Lemmas 3.52.9 and 3.52.10. Remark 3.52.15 states this case. The proof below replaces the Newton iteration of Step 1 of Theorem 3.52.6 by a linear iteration. The hypothesis $\eta' \in L$ is needed (Example 9.4.16).

Lean: `Singularity.T5Perturb.RelativePerturbation`, proved with no hypothesis by `Singularity.T5PerturbSeparable.relativePerturbation_holds` (tamnd/singularity-lean#678, box E5). The Lean form takes the henselizations inside an algebraically closed field with an archimedean value group, and it replaces $\Lambda$ by the value of an element $y \ne 0$ with $\nu(\eta - a) \ge \nu(y)$ for each $a$ algebraic over $B$. The Lean proof of Step 2 does not use the derivation $D$ on $L$. It uses the bound of Lemma 9.4.2 for one derivative on polynomials, the Krasner step for $\eta'^p$ over $B(\eta^p)$ and a count of degrees over $B(\eta^p, \eta'^p)$ (the named statement `Singularity.T5Perturb.PerturbationSeparable`, proved by `Singularity.T5PerturbSeparable.perturbationSeparable_holds`).

*Proof.* Put $M = h_H(B(\eta'))$ and $\varepsilon = \nu(\eta' - \eta) - \Lambda > 0$.

Step 0: $M \subseteq L$. We have $B(\eta') \subseteq L$, because $\eta' \in L$, and $L$ is henselian. Lemma 3.52.1, part 1, gives $M \subseteq L$.

Step 1: $M$ is dense in $L$. By Lemma 9.4.3 the map $\varphi \colon B(\eta) \to B(\eta') \subseteq M$ is an embedding that keeps $\nu$. The field $L$ is a henselization of $B(\eta)$, and $M$ is henselian. By fact (a) of Section 3.45, $\varphi$ extends to an embedding $\psi \colon L \to M$ that keeps $\nu$. We show that $\nu(\psi(y) - y) \ge \nu(y) + \varepsilon$ for each $y \in L$. For $y \in B(\eta)$ this is Lemma 9.4.3, part 3. Let $y \in L$ be nonzero. The field $B(\eta)$ has rank one, so it is dense in $L$ (Theorem 4.2.11, part 3). Take $c \in B(\eta)$ with $\nu(y - c) > \nu(y) + \varepsilon$. Then $\nu(c) = \nu(y)$, and
$$\psi(y) - y = \big(\psi(y - c) - (y - c)\big) + (\psi(c) - c).$$
The first bracket has the value at least $\nu(y - c)$, because $\psi$ keeps $\nu$. The second bracket has the value at least $\nu(c) + \varepsilon$. So $\nu(\psi(y) - y) \ge \nu(y) + \varepsilon$. Now let $y \in L$. Put $e_0 = y$ and $e_{j + 1} = e_j - \psi(e_j) \in L$. Then $\nu(e_{j + 1}) \ge \nu(e_j) + \varepsilon$, so $\nu(e_n) \ge \nu(y) + n\varepsilon$. Put $s_n = \sum_{j < n}e_j$. Then $\psi(s_n) = \sum_{j < n}(e_j - e_{j + 1}) = y - e_n$. So $\psi(s_n) \in M$ and $\nu(y - \psi(s_n)) \to \infty$. Thus $M$ is dense in $L$.

Step 2: $\eta$ is separable algebraic over $K' = B(\eta')$. The element $\eta'$ lies in $L$, which is algebraic over $B(\eta)$, and $\eta'$ is transcendental over $B$. So $B(\eta, \eta')$ has the transcendence degree one over $B$, and $\eta$ is algebraic over $K'$. Put $L_0 = B(\eta, \eta')$. It is finite over $K'$. The extension $L/B(\eta)$ is separable algebraic, so $D$ has exactly one extension to a derivation of $L$, which we also call $D$. By Lemma 9.4.2, $\nu(D(y)) \ge \nu(y) - \Lambda$ on $B(\eta)$. So $D$ is uniformly continuous on $B(\eta)$, and it has a continuous extension $\hat D$ to the completion of $B(\eta)$, with the same bound. This extension is a derivation. In rank one the field $L$ lies in this completion, because $B(\eta)$ is dense in $L$. Two derivations of $L$ with values in the completion that agree on $B(\eta)$ are equal, because $L/B(\eta)$ is separable algebraic. So $\hat D = D$ on $L$, and $\nu(D(y)) \ge \nu(y) - \Lambda$ for each $y \in L$. This is Lemma 3.52.4 with $n = 0$ and the field $B$ in the place of $k$. Put $z = \eta' - \eta \in L$. Then $D(\eta') = 1 + D(z)$ and $\nu(D(z)) \ge \nu(z) - \Lambda > 0$. So $D(\eta') \ne 0$.

Assume that $L_0/K'$ is not separable. Let $F''$ be the separable closure of $K'$ in $L_0$. Then $L_0/F''$ is purely inseparable of degree greater than one. Let $F_1$ be a maximal proper subfield of $L_0$ that contains $F''$, and let $a \in L_0 \setminus F_1$. Then $L_0 = F_1(a)$. The field $F_1(a^p)$ has a smaller degree over $F_1$ than $F_1(a)$, so $F_1(a^p) = F_1$ and $a^p \in F_1$. The derivation $d/dX$ of $F_1[X]$ kills $X^p - a^p$. So it gives a derivation $\delta$ of $L_0$ with $\delta(F_1) = 0$ and $\delta(a) = 1$. Thus $\delta$ is a nonzero $K'$-derivation of $L_0$, and $\delta(\eta') = 0$. The restriction of $\delta$ to $B(\eta)$ is a $B$-derivation, so it is $\delta(\eta)D$ there. The extension $L_0/B(\eta)$ is separable algebraic, so two derivations $L_0 \to L$ that agree on $B(\eta)$ are equal. Hence $\delta = \delta(\eta)D$ on $L_0$. As $\delta \ne 0$, we get $\delta(\eta) \ne 0$. Then $0 = \delta(\eta') = \delta(\eta)D(\eta') \ne 0$, a contradiction. So $L_0/K'$ is separable, and $\eta$ is separable algebraic over $K'$, hence over $M$.

Step 3: Krasner. The field $M$ has rank one and is dense in $L$, by Step 1. So it is dense in $M(\eta) \subseteq L$. The extension $M(\eta)/M$ is finite and separable, by Step 2. Lemma 3.45.11 gives an embedding of $M(\eta)$ in $M^h = M$ over $M$. An $M$-linear injection of $M(\eta)$ into $M$ forces $[M(\eta) : M] = 1$. So $\eta \in M$, $B(\eta) \subseteq M$, and $L \subseteq M$ by Lemma 3.52.1, part 1. With Step 0, $M = L$. $\square$

The hypothesis $\Lambda < \infty$ is used in Step 2, and Remark 3.52.7 shows that it cannot be dropped. It also implies that $\eta$ is transcendental over $B$. If $\nu$ is trivial on $B(\eta)$, then $L = B(\eta)$, and $\nu(\eta' - \eta) > \Lambda \ge 0$ forces $\eta' = \eta$ (Exercise 2). So the hypothesis "nontrivial" only removes a trivial case.

**Lemma 9.4.5 (M is invariant under valued isomorphisms).** Let $\varphi \colon (L, \nu) \to (L', \nu')$ be a $k$-isomorphism of valued function fields over $k$ with $\nu' \circ \varphi = \nu$. If M($L$) holds, then M($L'$) holds.

Status: elementary. We give the proof, and we do not claim that it is new. It is the remark after Definition 3.45.3.

Lean: `Singularity.T5Perturb.hasPropertyM_of_algEquiv` (tamnd/singularity-lean#746, box E6), for a $k$-isomorphism that maps the valuation ring onto the valuation ring.

*Proof.* The map $\varphi$ sends the valuation ring of $L$ onto that of $L'$, and the maximal ideal onto the maximal ideal. It sends a local ring $C_{\mathfrak q}$, with $C$ a finitely generated $k$-algebra, to $\varphi(C)_{\varphi(\mathfrak q)}$, which is again essentially of finite type over $k$. Regularity, regular systems of parameters, the fraction field and the domination by the valuation are kept. So $\varphi$ sends states to states (Definition 3.45.2, part 2), units to units, monomials to monomials (part 3), divisibility in a ring $A$ to divisibility in $\varphi(A)$ (part 4), and later states to later states (part 5). Let a state $(A'_0, D'_0)$ of $L'$ and a finite set $\Sigma' \subseteq L'^\times$ be given. Apply M($L$) to $(\varphi^{-1}(A'_0), \varphi^{-1}(D'_0))$ and $\varphi^{-1}(\Sigma')$, and apply $\varphi$ to the result. A state of $L'$ exists, because a state of $L$ exists. $\square$

### The descent

**Theorem 9.4.6 (descent by perturbation of one coordinate).** Let $(F, \nu)$ be a valued function field over $k$ of rank one. Let $B$ be a field with $k \subseteq B \subseteq F$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. Assume that M($B(\eta)$) holds and that $\Lambda = \operatorname{dist}(\eta, B^{ac}) < \infty$. Then M($F$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Lemma 3.45.8, Lemma 3.45.11 and Theorem 4.2.11. The research notes call it Theorem P.

Lean: `Singularity.T5Perturb.DescentByPerturbation`, proved with no hypothesis by `Singularity.T5PerturbSeparable.descentByPerturbation_holds` (tamnd/singularity-lean#678, box E7). The form `Singularity.T5Assembly.DescentByPerturbation p` that the assembly of Target T5 uses is proved by `Singularity.T5PerturbSeparable.assembly_descentByPerturbation_holds`.

*Proof.* Step 1. The element $\eta$ is transcendental over $B$, because $\Lambda < \infty$. The field $B(\eta) \subseteq F^h$ is finitely generated over $k$, so it is a valued function field. The value group of $h(B(\eta))$ is that of $B(\eta)$, and it contains the value group of $F$, which is not zero. So $\nu$ is nontrivial on $B(\eta)$, and $B(\eta)$ has rank one.

Step 2. The field $F$ has rank one, so it is dense in $F^h$ (Theorem 4.2.11, part 3). By Lemma 3.45.5, part 4, there is $\eta' \in F$ with $\nu(\eta' - \eta) > \Lambda$.

Step 3. Put $L = h(B(\eta))$. Then $\eta' \in F \subseteq L$. Lemma 9.4.4 with $H = F^h$ gives $h(B(\eta')) = L \supseteq F$.

Step 4. Put $K = B(\eta')$. Then $k \subseteq K \subseteq F$, so $K$ is a valued function field. By Lemma 9.4.3, $\varphi \colon B(\eta) \to K$ is a $k$-isomorphism that keeps $\nu$. By Lemma 9.4.5, M($K$) holds.

Step 5. The field $F$ lies in $h(K)$, which is a henselization of $K$. So $F$ is algebraic over $K$. It is finitely generated over $k$, hence over $K$. So $F/K$ is finite, and $F \subseteq K^h$ with the restricted valuation. Lemma 3.45.8 gives M($F$). $\square$

The hypothesis $B \subseteq F$ is needed. Without it, $K = B(\eta')$ does not lie in $F$, and the last step is again the descent of Question 3.59.15. So Theorem 9.4.6 answers Question 3.59.15 in the family of cases where $F' = B(\eta)$ for a subfield $B$ of $F$ and $\operatorname{dist}(\eta, B^{ac}) < \infty$.

### Two corollaries

**Lemma 9.4.7 (rational functions keep the transcendental type).** Let $(L, \nu)$ be a valued field of rank one, let $\eta$ be of transcendental type over $L$, and let $R = A/C \in L(X) \setminus L$ with $A, C \in L[X]$. Then $w = R(\eta)$ is of transcendental type over $L$. If $\eta$ is dense over $L$, then $w$ is dense over $L$.

Status: a result of this project; the proof in this section has not had an outside reading. For $\eta$ not dense it is a form of [KV, Corollary 8.3].

Lean: the case where $\eta$ is not dense, in the form of sequences, for a valuation of any rank (tamnd/singularity-lean#3063). Let $\eta$ be a limit of a pCs $(c_n)$ in $L$ of transcendental type, and let $A, C \in L[X]$ with $C \ne 0$ and $A$ not a constant multiple of $C$. Then `Singularity.IsTranscendentalPseudoLimit.exists_isTranscendentalPseudoLimit_div` gives a tail of $(R(c_n))$ that is a pCs in $L$ of transcendental type with the limit $R(\eta)$. The dominant index $i_*$ of the proof is `Singularity.IsTranscendentalPseudoLimit.exists_valuation_eval_eq_mul_pow`. `Singularity.IsTranscendentalPseudoLimit.exists_isTranscendentalPseudoLimit_of_mem_adjoin` gives the same for an element of $L(\eta) \setminus L$, and `Singularity.IsTranscendentalPseudoLimit.exists_isTranscendentalPseudoLimit_of_mem_sup` gives it for an element of the compositum of $B$ and $k(\eta)$ that is not in $B$, the form that part A3 of Theorem 9.4.10 uses. The dense case and the statement on the approximation type are not in Lean.

*Proof.* The element $\eta$ is transcendental over $L$ (Lemma 3.58.4, part 3), so $C(\eta) \ne 0$, and $w$ is transcendental over $L$, because $R \notin L$. Dense case: $R$ is continuous at $\eta$, so $w$ lies in the closure of $L$, and Remark 3.58.8 applies.

Not dense case. Take a pCs $(c_n)$ in $L$ with the limit $\eta$ and $\gamma_n = \nu(\eta - c_n)$ cofinal in $\nu(\eta - L)$ (Lemma 3.58.4, part 2). So $\gamma_n$ increases strictly to $\lambda = \operatorname{dist}(\eta, L) < \infty$. By the transcendental type, $\nu(C(c_n))$ is eventually constant, so $C(c_n) \ne 0$ for large $n$. Put $N(X) = A(X)C(\eta) - C(X)A(\eta) \in L(\eta)[X]$. Then $N \ne 0$, because $R$ is not constant, and $N(\eta) = 0$. Also
$$R(c_n) - w = \frac{N(c_n)}{C(c_n)C(\eta)}.$$
Write $N(c_n) = \sum_{i \ge 1}D_i(c_n - \eta)^i$ with $D_i = N^{[i]}(\eta)$, the Hasse derivatives of $N$ at $\eta$, not all zero. The functions $\gamma \mapsto \nu(D_i) + i\gamma$ for $D_i \ne 0$ have distinct slopes. So they cross at finitely many points, and for $\gamma < \lambda$ close to $\lambda$ the minimum is attained at exactly one index $i_* \ge 1$. So $\nu(N(c_n)) = \nu(D_{i_*}) + i_*\gamma_n$ for large $n$, and $\nu(R(c_n) - w)$ increases strictly for large $n$. Thus a tail of $(R(c_n))$ is a pCs in $L$ with the limit $w$. This pCs is of transcendental type. Indeed, let $f \in L[X]$ be nonzero of degree $e$. Then $f(R) = P_f/C^e$ with $P_f \in L[X]$, and $P_f \ne 0$, because $R$ is transcendental over $L$. So $\nu(f(R(c_n))) = \nu(P_f(c_n)) - e\nu(C(c_n))$, and this is eventually constant. Lemma 3.58.4, part 1, gives that the approximation type of $w$ over $L$ is transcendental. $\square$

**Corollary 9.4.8 (the descent of transcendental type).** 

1. Let $(F, \nu)$ be a valued function field over $k$ of rank one, and let $k \subseteq B \subseteq F$ with M($B$). Let $\eta \in F^h$ be of transcendental type over $B$ and not dense, with $F \subseteq h(B(\eta))$. Then M($F$) holds.
2. Assume the data of Target T5, and put $B = k(x, t_2)$. Let $\eta \in F^h$ with $F \subseteq h(B(\eta))$, and let $\eta$ be dense or of transcendental type over $B$. Then M($F$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorems 3.47.2 and 3.58.7 and Corollary 3.59.11. The research notes call it Corollary P'. The Lean plan of Target T5 uses this name for another statement, Corollary 9.4.21. Proposition 9.4.13 shows that part 2 gives nothing beyond Corollary 3.59.11, and Proposition 9.4.14 shows that part 1 also follows from Proposition 3.59.25.

Lean: part 2 is `Singularity.T5SettingS.hasPropertyM_of_isGoodOver_baseIn` (tamnd/singularity-lean#898, box G6 of the Lean plan of Target T5), in the data of Target T5-R with $B = k(x, t_2)$. Part 1 is not in Lean in this form.

*Proof.* (1) The field $B(\eta) \subseteq F^h$ is a valued function field of rank one. By Lemma 3.58.4, part 2, $\eta$ is a limit of a pCs in $B$ of transcendental type. Theorem 3.58.7, applied in $B(\eta)$, gives M($B(\eta)$). By Lemma 9.4.1, $\operatorname{dist}(\eta, B^{ac}) = \operatorname{dist}(\eta, B) < \infty$, because $\eta$ is not dense. Theorem 9.4.6 gives M($F$).

(2) The field $B$ is in Setting RF with $u = x$ and $y = t_2$, as in Proposition 9.3.2 with $t_2$ in the place of $t_1$. So M($B$) holds by Theorem 3.47.2, part 3. If $\eta$ is not dense, part 1 applies. Let $\eta$ be dense over $B$. The closure $\bar B$ is complete and henselian, and $\bar B$ is the closure of $B(\eta)$ (Lemma 3.57.1, parts 1 and 2). So $h(B(\eta)) \subseteq \bar B$, and $t_1 \in F \subseteq \bar B$. The element $t_1$ is transcendental over $k(x, t_2)$, by the transcendence degree. Corollary 3.59.11 with $(y_1, y_2) = (t_2, t_1)$ gives M($F$). $\square$

The research plan of the target proves the dense case of part 2 with Target T4. This is not needed: Corollary 3.59.11 with the pair $(t_2, t_1)$ suffices.

**Corollary 9.4.9 (the descent from the field of condition H2).** Assume the data of Target T5 and Setting S in its main case: $E = k(x, t_1)$, $t = t_2$, and $g = P(X) - t_1$ with a monic $P \in k(x)[X]$, so that Theorem 3.59.14, part 4, applies. Assume that $g$ is separable, that the Krasner condition (K) of Theorem 3.59.14 holds, and that $z = t - \eta$ is dense or of transcendental type over $k(x, \eta)$. Put $B = k(x, t)$. If $\operatorname{dist}(\eta, B^{ac}) < \infty$, then M($F$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 3.59.14. The research notes call it Corollary P''. The Lean plan of Target T5 uses this name for another statement, Corollary 9.4.22.

Lean: `Singularity.T5SettingS.hasPropertyM_of_krasner_mainCase` (tamnd/singularity-lean#898, box G6 of the Lean plan of Target T5). The Lean form asks $t_1 \in k(x, \eta)$ in place of $g = P(X) - t_1$, and it does not ask that $\eta$ is transcendental over $B$, because the finite distance gives it.

*Proof.* Theorem 3.59.14, part 1, gives $\eta \in F^h$. Part 4 gives $E(\eta) = k(x, \eta)$ and M($E(\eta)$). If $z$ is not dense over $E(\eta)$, then $z$ is a limit of a pCs in $E(\eta)$ of transcendental type (Lemma 3.58.4, part 2). So part 2 gives M($F'$) with $F' = E(\eta)(t) = k(x, \eta, t) = B(\eta)$. Then $F \subseteq F' \subseteq F^h$, so $h(B(\eta)) = h(F') = F^h \supseteq F$ (Lemma 3.52.1, part 2). Theorem 9.4.6 with this $B \subseteq F$ gives M($F$). $\square$

The element $\eta$ is transcendental over $B$, because $k(x, t, \eta)$ contains $t_1 = P(\eta)$ and so has the transcendence degree $m + 2$. Also $\operatorname{dist}(\eta, B^{ac}) = \operatorname{dist}(z, B^{ac})$, because $t \in B$ (Exercise 4). Corollary 9.4.9 adds a new case only when $\eta$ is of algebraic type over $B$. Indeed, $B$ contains $K_0$ and $\eta \in F^h$, so the fourth case does not occur. If $\eta$ is dense over $B$, then $\operatorname{dist}(\eta, B^{ac}) = \infty$ and Corollary 9.4.9 does not apply, but Corollary 9.4.8, part 2, does. If $\eta$ is of transcendental type and not dense, then Corollary 9.4.8, part 2, applies.

### The henselization keeps the transcendental type

**Theorem 9.4.10 (the henselization keeps the type).** Let $(H, \nu)$ be a henselian valued field of rank one, with completion $\hat H$. Let $B \subseteq H$ be a subfield, and let $\eta \in H$ be transcendental over $B$ and of transcendental type over $B$. Put $H_0 = h_H(B)$ and $L = h_H(B(\eta))$, and let $\hat B$ be the closure of $B$ in $\hat H$.

A. Assume that $\eta$ is not dense over $B$. Then:

1. $\eta$ is transcendental over $\hat B$.
2. $L \cap \hat B = H_0$.
3. Each $w \in L \setminus H_0$ is transcendental over $B$, has $\operatorname{dist}(w, B) < \infty$, and is of transcendental type over $B$ and not dense.
4. $H_0$ is relatively algebraically closed in $L$.

B. Assume that $\eta$ is dense over $B$. Then $L \subseteq \hat B$, each $w \in L$ that is transcendental over $B$ is dense over $B$, and $H_0$ is relatively algebraically closed in $L$.

So in both cases each $w \in L \setminus H_0$ is transcendental over $B$ and of transcendental type over $B$, and it is dense if and only if $\eta$ is dense.

Status: a result of this project; the proof in this section has not had an outside reading. Part A3 for $w$ transcendental over $B$ is [KV, Lemmas 10.2 and 10.6, with Corollary 8.3], applied with $K = B$. The hypothesis of [KV, (10.1)] that $B(\eta)/B$ is immediate holds automatically, because the type of $\eta$ is transcendental ([KV, Theorem 6.1], Lemma 3.58.4, part 3). New here are Step 0, parts A1, A2 and A4, and part B. The research notes call this statement Q$^h$.

This statement is not in Lean. Parts of its proof are in Lean. Step 0 is `Singularity.T5HenselAlgebraic.mem_henselization_of_isValuationLimit` (tamnd/singularity-lean#3062), with $B$ and $\eta$ in an algebraically closed field $\Omega$ with a valuation ring of any rank, and the henselizations taken in $\Omega$: an element of $h(B(\eta))$ that is algebraic over $B$ and a limit of elements of $B$ lies in $h(B)$. The separability in Step 0 is `Singularity.T5HenselAlgebraic.isSeparable_of_isAlgebraic`, Exercise 5 is `Singularity.T5HenselAlgebraic.mem_of_isAlgebraic_of_mem_adjoin`, and the step by Krasner's lemma is `Singularity.mem_henselizationOver_of_isValuationLimit`. Lemma 9.4.7 is in Lean in the form of sequences for $\eta$ not dense (see its Lean line). Parts A1 to A4 and B are not in Lean. In particular the Lean form of part A4, the named statement `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, is not proved in Lean.

*Proof.* The valuation is nontrivial on $B$, because there is a pCs in $B$ whose values increase strictly (Lemma 3.58.4, part 2, or Remark 3.58.8). By Theorem 4.2.11, part 3, a field of rank one is dense in its henselization. So $B$ is dense in $H_0$, $B(\eta)$ is dense in $L$, and $H_0 \subseteq \hat B$.

Step 0: the algebraic elements of $L$. Let $w \in L$ be algebraic over $B$, with minimal polynomial $m_B$ over $B$ and minimal polynomial $f$ over $B(\eta)$. Then $f$ divides $m_B$, so the coefficients of $f$ are algebraic over $B$. They lie in $B(\eta)$, and $B$ is algebraically closed in $B(\eta)$, because $\eta$ is transcendental over $B$ (Exercise 5). So $f \in B[X]$, and $f = m_B$, because $m_B$ is irreducible over $B$. The extension $L/B(\eta)$ is separable algebraic, so $f$ is separable. Thus $w$ is separable over $B$, hence over $H_0$. Assume in addition that $w \in \hat B$. The closure of $H_0$ in $\hat H$ is $\hat B$. So there is $c \in H_0$ with $\nu(w - c) > \bar\nu(w - w')$ for each of the finitely many conjugates $w' \ne w$ of $w$ over $H_0$. Here $\bar\nu$ is the unique extension of $\nu$ to an algebraic closure of $H$. Krasner's lemma (fact (c) of Section 3.45) over the henselian field $H_0$ gives $H_0(w) \subseteq H_0(c) = H_0$. So $w \in H_0$.

A1. Let $\lambda = \operatorname{dist}(\eta, B)$. As $\eta$ is not dense, $\lambda < \infty$. Assume that a monic $f = X^n + \sum_{l < n}b_lX^l \in \hat B[X]$ has $f(\eta) = 0$. Choose monic $f_j = X^n + \sum_{l < n}b_{l,j}X^l \in B[X]$ with $\nu(b_{l,j} - b_l) \to \infty$ for each $l$. Then $f_j(\eta) = \sum_{l < n}(b_{l,j} - b_l)\eta^l$, so $\nu(f_j(\eta)) \to \infty$. Write $f_j = \prod_{i = 1}^n(X - a_{i,j})$ with $a_{i,j} \in B^{ac}$. Lemma 9.4.1 gives $\bar\nu(\eta - a_{i,j}) < \lambda$, so $\nu(f_j(\eta)) < n\lambda$ for every $j$. This is a contradiction. So $\eta$ is transcendental over $\hat B$.

A2. We have $H_0 \subseteq L \cap \hat B$. Let $w \in L \cap \hat B$. If $w$ is transcendental over $B$, then $B(\eta, w)$ has the transcendence degree one over $B$, because $L$ is algebraic over $B(\eta)$. So $\eta$ is algebraic over $B(w) \subseteq \hat B$, against A1. So $w$ is algebraic over $B$, and Step 0 gives $w \in H_0$.

A3. Let $w \in L \setminus H_0$. By A2, $w \notin \hat B$, so $\delta = \operatorname{dist}(w, B) < \infty$. As $B(\eta)$ is dense in $L$, choose $y \in B(\eta)$ with $\nu(w - y) > \delta$. For each $c \in B$ we have $\nu(w - c) \le \delta < \nu(w - y)$, so $\nu(y - c) = \nu(w - c)$. In particular $y \notin B$. Write $y = R(\eta)$ with $R \in B(X) \setminus B$. By Lemma 9.4.7, $y$ is of transcendental type over $B$, and $\operatorname{dist}(y, B) = \delta < \infty$, so $y$ is not dense. The approximation type over $B$ depends only on the function $c \mapsto \nu(\cdot - c)$ on $B$ (Definition 3.58.2), and this function is the same for $w$ and for $y$. So $w$ is of transcendental type over $B$ and not dense, and $w$ is transcendental over $B$ by Lemma 3.58.4, part 3.

A4. Let $w \in L$ be algebraic over $H_0$. Then $w$ is algebraic over $B$, so by A3 it does not lie in $L \setminus H_0$. So $w \in H_0$.

B. The closure $\hat B$ is complete, hence henselian (Lemma 3.57.1, part 1), and it contains $B(\eta)$. So it contains $L$ (Lemma 3.52.1, part 1, and Lemma 3.57.1, part 3). An element $w \in L$ that is transcendental over $B$ lies in $\hat B$, so it is dense over $B$, and it is of transcendental type by Remark 3.58.8. An element $w \in L$ that is algebraic over $H_0$ is algebraic over $B$ and lies in $\hat B$, so Step 0 gives $w \in H_0$. $\square$

**Corollary 9.4.11 (the completion).** In Theorem 9.4.10, case A, each element of the closure of $B(\eta)$ in $\hat H$ lies in $\hat B$, or it is transcendental over $B$, of transcendental type over $B$ and not dense.

Status: a result of this project; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $w$ lie in the closure of $B(\eta)$ and not in $\hat B$. Then $\delta = \operatorname{dist}(w, B) < \infty$, and $B(\eta)$ is dense in its closure. The proof of part A3 applies word for word. $\square$

**Corollary 9.4.12 (the type and the henselization).** Let $H$ and $B$ be as in Theorem 9.4.10, and let $\eta, w \in H$ be transcendental over $B$ with $h_H(B(\eta)) = h_H(B(w))$.

1. If $\eta$ is dense over $B$, then so is $w$. If $\eta$ is of transcendental type over $B$ and not dense, then so is $w$.
2. If $\eta$ is of algebraic type over $B$, then $w$ is neither dense nor of transcendental type over $B$.
3. Assume in addition that $B(\eta)/B$ is immediate, or that $B$ contains a subfield $K$ with $H/K$ immediate. If $\eta$ is of algebraic type over $B$, then so is $w$.

In the data of Target T5, part 3 applies with $H = F^h$ to each base $B$ with $K_0 \subseteq B \subseteq F^h$.

Status: a result of this project; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $L = h_H(B(\eta)) = h_H(B(w))$. (1) The element $w$ lies in $L$ and is transcendental over $B$, so $w \notin h_H(B)$. Theorem 9.4.10 puts $w$ in the case of $\eta$. (2) If $w$ were dense or of transcendental type, part 1 with $\eta$ and $w$ exchanged would make $\eta$ dense or of transcendental type. (3) The field $L$ is immediate over $B$. In the first case this holds because $L/B(\eta)$ is immediate (fact (a) of Section 3.45). In the second case the value group and the residue field of $L$ lie in those of $H$, which are those of $K$, which lie in those of $B$. So $B(w)/B$ is immediate, and the fourth case of the Setting does not occur for $w$. By part 2, $w$ is not dense and not of transcendental type. So $w$ is of algebraic type. $\square$

Without the hypothesis of part 3 we know only part 2. When $\eta$ is of algebraic type, the extension $B(\eta)/B$ need not be immediate, and then $\nu(w - B)$ might have a largest element. We have no example of this.

### What Theorem 9.4.6 adds

**Proposition 9.4.13 (Corollary 9.4.8, part 2, gives nothing new).** In the data of Target T5 put $B = k(x, t_2)$. Let $\eta \in F^h$ with $F \subseteq h(B(\eta))$, and let $\eta$ be dense or of transcendental type over $B$. Then $t_1$ is dense or of transcendental type over $B$. So Corollary 3.59.11 with $(y_1, y_2) = (t_2, t_1)$ already gives M($F$).

Status: a result of this project; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $h(B(\eta))$ contains $F$ and lies in $F^h$, so it is $F^h$. The element $\eta$ is transcendental over $B$, by the transcendence degree. The element $t_1$ is transcendental over $B$, so $t_1 \notin h(B)$. Theorem 9.4.10 with $H = F^h$ and $w = t_1$ gives the claim. Corollary 3.59.11 needs $x, t_2, t_1$ algebraically independent and $t_1$ in the closure of $k(x, t_2)$ or a limit of a pCs in $k(x, t_2)$ of transcendental type. The second condition follows from Lemma 3.58.4, part 2, when $t_1$ is not dense. $\square$

So, in the main case, Corollary 9.4.8 is a new proof of known cases and not a new case. If $t_1 \in B(\eta)$, this already follows from Lemma 9.4.7, because then $t_1 = R(\eta)$ with $R \in B(X) \setminus B$.

**Proposition 9.4.14 (the dehenselization).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, let $k \subseteq B \subseteq F$, and let $\eta \in F^h$ be of transcendental type over $B$ and not dense, with $F \subseteq h(B(\eta))$. Let $\lambda = \operatorname{dist}(\eta, B)$. Then $\lambda < \infty$, and there are $\eta' \in F$ with $\nu(\eta' - \eta) > \lambda$. Each such $\eta'$ has the same approximation type over $B$ as $\eta$, and $h(B(\eta')) = h(B(\eta)) \supseteq F$. If M($B$) holds, then M($F$) follows from Proposition 3.59.25 with $L = B$ and $y = \eta'$.

Status: the existence of $\eta'$ is known ([KV, Theorem 11.1], with $K = B$). Its hypotheses hold: $F/B$ is a function field of transcendence degree one, because $F$ is finitely generated over $k$ and lies in $h(B(\eta))$; $F/B$ is immediate, because $h(B(\eta))$ is immediate over $B$ by Lemma 3.58.4, part 3; $\eta$ does not lie in the completion of $B$; and $F^h = h(B(\eta))$. We give a proof through Lemma 9.4.4, and we do not claim this part as a result of the project. The last sentence is a result of this project, with the cited input of Proposition 3.59.25; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.4.1, $\Lambda = \operatorname{dist}(\eta, B^{ac}) = \lambda$, and $\lambda < \infty$ because $\eta$ is not dense. The element $\eta$ is transcendental over $B$, and $\nu$ is nontrivial on $B$ (Lemma 3.58.4, parts 2 and 3). The field $F$ is dense in $F^h$, so there is $\eta' \in F$ with $\nu(\eta' - \eta) > \lambda$ (Lemma 3.45.5, part 4). Lemma 9.4.4 with $H = F^h$ applies, because $\eta' \in F \subseteq h(B(\eta))$. It gives $h(B(\eta')) = h(B(\eta)) \supseteq F$. For $c \in B$ we have $\nu(\eta - c) \le \lambda < \nu(\eta' - \eta)$, so $\nu(\eta' - c) = \nu(\eta - c)$. So $\eta'$ has the approximation type of $\eta$ (Definition 3.58.2), and $\eta'$ is not dense. Now let M($B$) hold. By Lemma 3.58.4, part 2, $\eta'$ is a limit of a pCs in $B$ of transcendental type. The field $h(B(\eta'))$ is a henselization of $B(\eta')$, and it contains $F$. So Proposition 3.59.25 gives M($F$). $\square$

This proof uses Lemma 9.4.4, which is the core of Theorem 9.4.6. It avoids only Lemmas 9.4.3 and 9.4.5. So Proposition 9.4.14 is not a proof "without Theorem 9.4.6" in a strong sense. It shows the following. Over a base $B$ with M($B$), Theorem 9.4.6 is new only when $\eta$ is not of transcendental type over $B$ (for $K_0 \subseteq B$ in the data of Target T5: of algebraic type) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. If $\eta$ is dense, then $\operatorname{dist}(\eta, B^{ac}) = \infty$, and Theorem 9.4.6 does not apply. Without M($B$), Theorem 9.4.6 adds the cases in which only M($B(\eta)$) is known, for example from Theorem 3.59.14, part 2.

**Proposition 9.4.15 (Proposition 3.59.22 is a case of Corollary 3.59.11).** Keep the data of Proposition 3.59.22: the Test 2 data with $z \in H$ transcendental over $K_0(\vartheta)$, $\nu(z) > 0$, $t_2 = \vartheta + z$ and $\zeta = z^2 + z$. If $\vartheta$ is dense or of transcendental type over $K_0(z)$, then $t_2$ is dense or of transcendental type over $K_0(\zeta)$, and Corollary 3.59.11 with $(y_1, y_2) = (\zeta, t_2)$ gives M($F$).

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Proposition 3.59.22, Steps 1 and 2, and Theorem 3.59.14.

This statement is not in Lean.

*Proof.* The roots of $g = X^2 + X + t_1$ are $\vartheta$ and $\vartheta + 1$, and $\nu(z) > 0 = \nu(1)$. So (K) holds, $g$ is separable, and $\vartheta \in F^h$ by Theorem 3.59.14, part 1. Step 2 of the proof of Proposition 3.59.22 gives $z \in h(K_0(\zeta))$, by Krasner. Since $K_0(\zeta) \subseteq K_0(z) \subseteq h(K_0(\zeta))$, Lemma 3.52.1, part 2, gives $h(K_0(z)) = h(K_0(\zeta))$. Then $t_2 = \vartheta + z \in h(K_0(\zeta, \vartheta))$ and $t_1 = \vartheta^2 + \vartheta$, so $F \subseteq h(K_0(\zeta)(\vartheta))$. By Lemma 3.58.5, part 2, the approximation type of $\vartheta$ is transcendental over $K_0(z)$ if and only if it is transcendental over $h(K_0(z)) = h(K_0(\zeta))$, and if and only if it is transcendental over $K_0(\zeta)$. The closures of $K_0(z)$ and of $K_0(\zeta)$ agree, because each field lies in the henselization of the other and a field of rank one is dense in its henselization. So $\vartheta$ is dense or of transcendental type over $K_0(\zeta)$. By Step 1 of the proof of Proposition 3.59.22, $F = k(x, \zeta, t_2)$, with $x, \zeta, t_2$ algebraically independent. So $t_2$ is transcendental over $K_0(\zeta)$, and $\vartheta$ is too, because $t_2$ is algebraic over $K_0(\zeta, \vartheta)$. Theorem 9.4.10 with $H = F^h$, $B = K_0(\zeta)$, $\eta = \vartheta$ and $w = t_2 \notin h(K_0(\zeta))$ gives the claim on $t_2$. Lemma 3.58.4, part 2, turns the transcendental type into a pCs, and Corollary 3.59.11 applies. $\square$

### Examples

**Example 9.4.16 (the hypothesis $\eta' \in L$ in Lemma 9.4.4).** Let $p = 2$, and keep the field $K_0 = k(u_1, u_2) \subseteq H$ and the element $w$ of Test 1 (Proposition 3.58.9). Take $B = K_0$ and $\eta = w$. By Proposition 3.58.9, $w$ is of transcendental type over $K_0$ with $\operatorname{dist}(w, K_0) = 1$, so $\Lambda = 1$ by Lemma 9.4.1. Also $\nu(w) = s_1 = 2 - \sqrt2$. Let $y \in \tilde\Omega$ be the square root of $u_1^2w$, and put $\eta' = w + y$. Then
$$\nu(\eta' - \eta) = \nu(y) = \frac{2 + 2 - \sqrt2}{2} = 2 - \frac{\sqrt2}{2} \approx 1.2929 > 1 = \Lambda.$$
The element $u_1^2w$ has the degree one in $w$, and a square in $K_0(w)$ has an even degree in $w$. So $y$ is purely inseparable of degree $2$ over $K_0(w)$, and $y \notin L = h(K_0(w))$, because $L/K_0(w)$ is separable. So $\eta' \notin L$, and the henselization of $K_0(\eta')$ in $\tilde\Omega$ contains $\eta'$, so it is not $L$. Lemma 9.4.3 still applies: $K_0(w) \to K_0(\eta')$ is a valued isomorphism. Only the conclusion of Lemma 9.4.4 fails. The same construction works in every characteristic $p$ with $(\pi^N\eta)^{1/p}$ for $\pi \in B$ with $\nu(\pi) > 0$ and $N$ large. In Theorem 9.4.6 the element $\eta'$ lies in $F \subseteq L$, so the hypothesis holds there.

Status: a result of this project; the computation is direct. It has the cited input of Proposition 3.58.9.

This statement is not in Lean.

**Example 9.4.17 (the numbers of Lemma 9.4.3 in Test 1).** Keep $B = K_0$, $\eta = w$ and $\Lambda = 1$ as in Example 9.4.16, and put $\eta' = w + u_1^2 \in K_0(w)$. Then $\varepsilon = 2 - 1 = 1$. Let $f = X^2 + \tau_1X + \tau_1\tau_2$ be the polynomial of Test 1. Then $\nu(f(w)) = 10 - 6\sqrt2 \approx 1.5147$ (Proposition 3.58.9). In characteristic 2,
$$f(\eta') - f(w) = u_1^4 + \tau_1u_1^2,$$
with the values $4$ and $s_1 + 2 = 4 - \sqrt2 \approx 2.5858$. So $\nu(f(\eta') - f(w)) = 4 - \sqrt2$. The bound of the proof of Lemma 9.4.3 is $\nu(f(w)) + \varepsilon = 11 - 6\sqrt2 \approx 2.5147$, and indeed $2.5858 \ge 2.5147$. So $\nu(f(\eta')) = \nu(f(w))$.

Status: a direct computation, with the cited input of Proposition 3.58.9.

This statement is not in Lean.

**Example 9.4.18 (the analogue of Theorem 9.4.10 for algebraic type is false).** In Test 2 (Example 9.1.8) take $B = E = k(x, t_1)$ and $\eta = t_2$. The element $t_2$ is of algebraic type over $E$, and $\vartheta \in h(E(t_2)) \setminus h(E)$ is algebraic over $E$. So $h(E)$ is not relatively algebraically closed in $h(E(t_2))$, and parts A3 and A4 of Theorem 9.4.10 fail for this $\eta$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 3.59.14 and Proposition 3.59.4.

This statement is not in Lean.

*Proof.* (K) holds in Test 2: $\nu(z) > 0 = \nu(\vartheta - (\vartheta + 1))$. So $\vartheta \in F^h = h(E(t_2))$ by Theorem 3.59.14, part 1. The element $\vartheta$ is a root of $g = X^2 + X + t_1 \in E[X]$, which is irreducible over $E^h$ by Proposition 3.59.4, part 3. So $\vartheta \notin E^h = h(E)$. $\square$

By Theorem 9.4.10, parts A4 and B, a root of $g$ in $F^h \setminus E^h$ is possible only if $t$ is neither dense nor of transcendental type over $E$. In Setting S the element $t$ is of algebraic type by hypothesis, so this is consistent.

### The property M of an exchange pair

The Lean plan of Target T5 (tamnd/singularity-lean#678) reduces the case of algebraic type with $\lambda_1 < \infty$ to one statement, the second level exchange of Section 9.5. That statement asks for a pair $(u, v)$, with $u \in F$ and $v \in F^h$, that takes the place of $(t_1, t_2)$. This part defines such pairs and shows that each of them gives M($F$). The plan calls the two steps on the field $k(x, u, v)$ Corollaries P' and P''. They are not Corollaries 9.4.8 and 9.4.9, which the research notes give the same names. To keep the two apart, we write "P' of the plan" and "P'' of the plan" for the Lean statements, which are Corollaries 9.4.21 and 9.4.22 below.

In this part we assume the data of Target T5. Let $L$ be a subfield of $\tilde\Omega$, and let $y \in \tilde\Omega$ be transcendental over $L$. We say that $y$ is *good* over $L$ if $y$ is dense or of transcendental type over $L$. This is the word of Sections 9.1 and 9.7.

**Definition 9.4.19 (an exchange pair).** An *exchange pair* is a pair $(u, v)$ with $u \in F$ and $v \in F^h$ such that:

1. $v$ is transcendental over $k(x, u)$;
2. $F \subseteq h(k(x, u, v))$;
3. $v$ is good over $k(x, u)$ (case (a)), or $u - v$ is transcendental over $k(x, v)$ and good over $k(x, v)$ (case (b));
4. if $v \notin F$, then $\operatorname{dist}(v, k(x, u)^{ac}) < \infty$.

Status: a definition of the Lean plan of Target T5 (Section 3.5 of the plan, tamnd/singularity-lean#678).

Lean: `Singularity.T5Assembly.IsExchangePair`. The Lean form takes the henselization of $F$ inside an algebraic closure $\Omega$ of $F$, with a valuation ring of $\Omega$ over the valuation ring of $F$. It writes "good" as `Singularity.IsGoodOver`: the distance is not finite, or the approximation type is transcendental. It asks condition 1, but not the transcendence of $u - v$ in case (b). Lemma 9.4.20 shows that both follow from condition 2.

A pair $(u, v)$ of the statement (SLE) of Theorem 9.5.10 is an exchange pair of case (a). Indeed, $F$ is algebraic over $k(x, u, v)$, so $x, u, v$ are algebraically independent, and this gives condition 1. Conditions 2, 3 and 4 are the conditions of (SLE).

**Lemma 9.4.20 (the exchange of a transcendence basis).** Let $u \in F$ and $v \in F^h$, put $K = k(x, u, v)$, and assume that $F \subseteq h(K)$. Then:

1. $t_1$ and $t_2$ are algebraic over $K$.
2. The elements $x_1, \dots, x_m, u, v$ are algebraically independent over $k$. So they form a transcendence basis of $K$ over $k$, and $\operatorname{trdeg}_kK = m + 2$. In particular $u$ is transcendental over $K_0$, and $v$ is transcendental over $k(x, u)$.
3. The element $v$ is transcendental over $K_0$, the element $u - v$ is transcendental over $k(x, v)$, and $K = k(x, v)(u - v)$.

Status: elementary. We give the proof, and we do not claim that it is new.

Lean: `Singularity.T5ExchangeBase.isAlgebraic_of_mem_henselization` (part 1), `Singularity.T5ExchangeBase.transcendental_of_isAlgebraic` ($u$ is transcendental over $K_0$) and `Singularity.T5ExchangeBase.algebraicIndependent_exchange` (part 2, with condition 1 of Definition 9.4.19 as a hypothesis), tamnd/singularity-lean#823.

*Proof.* (1) The field $h(K)$ is a henselization of $K$, so it is algebraic over $K$ (fact (a) of Section 3.45). It contains $F$, so it contains $t_1$ and $t_2$.

(2) The field $F = k(x, t_1, t_2)$ has the transcendence degree $m + 2$ over $k$ (Lemma 9.1.2, part 3), and it is generated by the $m + 2$ elements $x, t_1, t_2$. So these elements are algebraically independent over $k$. The field $K(t_1, t_2)$ contains them, so $\operatorname{trdeg}_kK(t_1, t_2) \ge m + 2$. By part 1, $K(t_1, t_2)$ is algebraic over $K$, so $\operatorname{trdeg}_kK = \operatorname{trdeg}_kK(t_1, t_2) \ge m + 2$. The $m + 2$ elements $x, u, v$ generate $K$ over $k$, so some of them form a transcendence basis of $K$ over $k$. This basis has at least $m + 2$ elements. So it contains all of $x, u, v$, and these elements are algebraically independent.

(3) By part 2, $x, v, u$ are algebraically independent. So $v$ is transcendental over $K_0$, and $u$ is transcendental over $k(x, v)$. Since $v \in k(x, v)$, we have $k(x, v)(u - v) = k(x, v)(u) = K$, and $u - v$ is transcendental over $k(x, v)$, because $u$ is. $\square$

Part 2 is an exchange in the sense of Steinitz: the transcendence basis $(x, t_1, t_2)$ of $F$ is replaced by $(x, u, v)$, and $F$ stays algebraic over the new field $K$. The Lean proof makes the exchange one element at a time. Assume that $u$ is algebraic over $K_0$. The element $t_1$ is algebraic over $K_0(u, v)$, so it is algebraic over $K_0(v)$. The element $t_1$ is transcendental over $K_0$. So $v$ is algebraic over $K_0(t_1)$: otherwise $v$ and $t_1$ are algebraically independent over $K_0$, and $t_1$ is transcendental over $K_0(v)$. Now $t_2$ is algebraic over $K_0(u, v)$, and $u$ and $v$ are algebraic over $K_0(t_1) = E$. So $t_2$ is algebraic over $E$, against Definition 9.1.1, part 4. Thus $u$ is transcendental over $K_0$, and condition 1 of Definition 9.4.19 then gives part 2.

**Corollary 9.4.21 (the property M of the exchange field; P' of the plan).** Let $(u, v)$ be an exchange pair, and put $K = k(x, u, v) \subseteq F^h$. Then $(K, \nu)$ is a valued function field over $k$ of rank one with $\operatorname{trdeg}_kK = m + 2$, it is immediate over $K_0$, and M($K$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 3.47.2, Proposition 3.45.10 and Theorem 3.58.7.

Lean: `Singularity.T5ExchangeBase.hasPropertyM_baseIn_sup` (tamnd/singularity-lean#823), with the field $k(x, u) \sqcup k(v)$ inside $\Omega$. Steps 2 to 5 below are `Singularity.T5ExchangeBase.hasPropertyM_of_exchange` and `Singularity.T5ExchangeBase.hasPropertyM_of_isGoodOver`. Step 1 uses `Singularity.T5ExchangeBase.isImmediateOver_of_forall_approx` and `Singularity.T5ExchangeBase.ringKrullDim_comap_eq_one`. The Lean statement asks the data of T5-R, but the proof does not use $\lambda_2 < \infty$.

*Proof.* Step 1: the field $K$. The field $K$ is finitely generated over $k$, and $K_0 \subseteq K \subseteq F^h$. The extension $F^h/F$ is immediate (fact (a) of Section 3.45), and $F/K_0$ is immediate (Lemma 9.1.2, part 2). So $F^h$ has the value group $\Gamma$ and the residue field $k$, as $K_0$ has. The value group and the residue field of $K$ lie between those of $K_0$ and $F^h$. So $K/K_0$ is immediate, $K$ has the value group $\Gamma \ne 0$ in $\mathbb{R}$, and $K$ has rank one. The valuation is trivial on $k$. By Lemma 9.4.20, part 2, $\operatorname{trdeg}_kK = m + 2$.

Step 2: the good element. In case (a) put $g = u$ and $h = v$. In case (b) put $g = v$ and $h = u - v$. Put $E' = K_0(g)$. By Lemma 9.4.20, parts 2 and 3, $g$ is transcendental over $K_0$, $h$ is transcendental over $E'$, and $K = E'(h)$. By condition 3 of Definition 9.4.19, $h$ is good over $E'$.

Step 3: M($E'$). We check Definition 3.46.1 for $E' = K_0(g)$, with $u = x$ and $y = g$. The field $k$ is algebraically closed of characteristic $p$, and $m \ge 1$ (Lemma 9.1.3). The element $g$ is transcendental over $K_0$. The field $E'$ lies between $K_0$ and $K$, so it is immediate over $K_0$ by Step 1. So $\nu$ has rank one on $E'$, its residue field is $k$, and the values of $x$ are linearly independent over $\mathbb{Q}$. Thus $E'$ is in Setting RF. Its value group $\Gamma$ is free of rank $m$, which is case (b) of Theorem 3.47.2, part 1. Theorem 3.47.2, part 3, gives M($E'$).

Step 4: $h$ is dense over $E'$. Then $h$ lies in the closure of $E'$ in $\hat F$. This closure is a field (Lemma 3.57.1, part 1), so it contains $E'(h) = K$. So $E'$ is dense in $K$. We apply Proposition 3.45.10 to the valued function field $K$ of rank one (Step 1), the field $E'$, $s = 1$ and $y = h$. It gives M($K$).

Step 5: $h$ is of transcendental type over $E'$ and not dense. By Lemma 3.58.4, part 2, there is a pCs in $E'$ of transcendental type with the limit $h$. We apply Theorem 3.58.7 to the valued function field $K$ of rank one in the place of $F$, the field $E'$ and $t = h$. It gives M($E'(h)$) = M($K$). $\square$

The exchange of Lemma 9.4.20 is needed for Steps 2 and 3. Theorem 3.47.2 gives M($K_0(g)$) only when $g$ is transcendental over $K_0$, and Steps 4 and 5 need $K = K_0(g)(h)$. Condition 3 of Definition 9.4.19 speaks only of the element $h$. In case (a) it says nothing about $u$ over $K_0$, and in case (b) it says nothing about $v$ over $K_0$. These facts come from the condition $F \subseteq h(K)$ and from the transcendence degree of $F$. This is the only place in the proof where the old basis $(x, t_1, t_2)$ is used.

The two kinds of a good element give M for two reasons. If $h$ is dense, the step from $E'$ to $K$ keeps the closure, and M goes up by the completion principle (Proposition 3.45.10). If $h$ is of transcendental type and not dense, each polynomial over $E'$ has a fixed value on a ball around $h$ (Definition 3.58.2), and M goes up by Theorem 3.58.7. By Remark 3.58.8, Theorem 3.58.7 covers the dense case too, so Step 4 is a short cut. The Lean proof takes another route in the dense case. There $E'$ is dense in $K$ and $K/K_0$ is immediate, and these are the data of Target T4 for $(x, g)$ with $s = 2$. So Corollary 8.1.3 (`Singularity.T4Final.propertyMCompleteFirstLevel_holds`) gives M($K$). In the case of transcendental type the Lean proof uses Target T9 (`Singularity.T9Assembly.propertyMPseudoLimitStep_holds`), which is Theorem 3.58.7.

The distance of $h$ to $E'$ and the approximation type of $h$ over $E'$ depend only on the values of the elements of $K$. So they are the same in $K$, in $F^h$ and in $\tilde\Omega$. The Lean proof moves them from $\Omega$ to $K$ with `Singularity.T5ExchangeBase.isGoodOver_of_map`. The proof uses neither condition 4 of Definition 9.4.19 nor $\lambda_1 < \infty$ nor $\lambda_2 < \infty$.

**Corollary 9.4.22 (the exchange field inside $F$; P'' of the plan).** Let $(u, v)$ be an exchange pair with $v \in F$. Then $K = k(x, u, v)$ is a subfield of $F$, and M($K$) holds for $K$ with the restriction of the valuation of $F$.

Status: elementary, given Corollary 9.4.21 and Lemma 9.4.5.

Lean: the named statement `Singularity.T5Assembly.ExchangeBasePropertyM` is Corollaries 9.4.21 and 9.4.22 together. It is proved for each $p$ with no hypothesis by `Singularity.T5ExchangeBase.exchangeBasePropertyM_holds` (tamnd/singularity-lean#823). The Lean statement asks the data of T5-R with $\lambda_1 < \infty$. In Lean, $F$ and $\Omega$ are different fields, and $v = \iota(v_0)$ with $v_0 \in F$, where $\iota \colon F \to \Omega$ is the embedding. The image of $k(x, u, v_0)$ under $\iota$ is $k(x, u)(v)$ (`Singularity.T5Assembly.baseIn_sup_eq_map`), and the transfer of M is `Singularity.T5Perturb.hasPropertyM_of_algEquiv` (Lemma 9.4.5, box E6).

*Proof.* The elements $x, u, v$ lie in $F$, so $K \subseteq F$. The valuation of $F^h$ extends the valuation of $F$, so the two restrictions to $K$ agree. Corollary 9.4.21 gives M($K$). $\square$

In this section $F$ is a subfield of $F^h$, so Corollary 9.4.22 is Corollary 9.4.21 read inside $F$. If one takes $F^h$ as a separate field with an embedding $\iota \colon F \to F^h$ that keeps $\nu$, as the Lean proof does, then $\iota$ gives a $k$-isomorphism from $k(x, u, v_0)$ onto $K$ that keeps $\nu$, and Lemma 9.4.5 moves M from $K$ to $k(x, u, v_0)$. This is the content of P'' of the plan.

**Corollary 9.4.23 (an exchange pair gives M($F$)).** If an exchange pair exists, then M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Lemma 3.45.8, Theorem 9.4.6 and the inputs of Corollary 9.4.21.

Lean: `Singularity.T5Assembly.hasPropertyM_of_isExchangePair`, with its hypotheses proved by `Singularity.T5Descent.t5DescentHypotheses_holds` (tamnd/singularity-lean#823). The Lean statement asks the data of T5-R with $\lambda_1 < \infty$. In the case $v \in F$ it uses `Singularity.T2Assembly.finite_separable_dense_of_le_henselization` and `Singularity.T2Transfer.hasPropertyM_of_denseSubfield`, a form of Lemma 3.45.8 for a finite separable extension with a dense subfield.

*Proof.* Let $(u, v)$ be an exchange pair, and put $K = k(x, u, v)$.

Case $v \in F$. By Corollary 9.4.22, $K \subseteq F$ and M($K$) holds. The field $F$ lies in $h(K)$, which is a henselization of $K$. So $F$ is algebraic over $K$. It is finitely generated over $k$, hence over $K$. So $F/K$ is finite, and $F \subseteq K^h$ with the restricted valuation. Lemma 3.45.8 gives M($F$).

Case $v \notin F$. Put $B = k(x, u)$ and $\eta = v$. Then $k \subseteq B \subseteq F$, $\eta \in F^h$ and $F \subseteq h(B(\eta))$ by condition 2. M($B(\eta)$) = M($K$) holds by Corollary 9.4.21, and $\operatorname{dist}(\eta, B^{ac}) < \infty$ by condition 4. Theorem 9.4.6 gives M($F$).

In both cases Lemma 3.45.6 gives local uniformization. $\square$

So the descent of this section closes each case in which an exchange pair exists. A pair of (SLE) in Theorem 9.5.10 is of case (a), and Theorem 9.5.10 already gives M($F$) for it. Corollary 9.4.23 also covers case (b). Section 9.5 uses Corollary 9.4.23 to show that T5-R follows from the second level exchange alone (Corollary 9.5.26). The second level exchange is open, so Corollary 9.4.23 does not prove T5-R.

### Exercises

1. Show that Lemma 9.4.1 fails for an element of algebraic type. In Test 2, show that $\operatorname{dist}(t_2, E) = -1$, but $\nu(t_2 - \vartheta) = \nu(z) > 0$ with $\vartheta \in E^{ac}$. Hint: Example 9.1.8, part 3, and Proposition 3.58.12, part 2.
2. In Lemma 9.4.4, assume that $\nu$ is trivial on $B(\eta)$. Show that $L = B(\eta)$ and that $\eta' = \eta$. Hint: a field with the trivial valuation is henselian; a nonzero element of $L$ has the value $0$, and $\Lambda \ge 0$.
3. In Lemma 9.4.7, let $L$ have the characteristic $p$, and let $R = X^p$. Show that $N(X) = (X - \eta)^p$, that $i_* = p$, and that $\nu(R(c_n) - w) = p\gamma_n$. Hint: $A = X^p$ and $C = 1$, and the Frobenius map is additive.
4. In Corollary 9.4.9, show that $\operatorname{dist}(\eta, B^{ac}) = \operatorname{dist}(z, B^{ac})$. Hint: $\nu(\eta - a) = \nu(z - (t - a))$, and $a \mapsto t - a$ is a bijection of $B^{ac}$, because $t \in B$.
5. Let $\eta$ be transcendental over a field $B$. Show that $B$ is algebraically closed in $B(\eta)$. Hint: let $a = A(\eta)/C(\eta) \notin B$ with $A, C \in B[X]$. Then $\eta$ is a root of the nonzero polynomial $A(X) - aC(X)$ over $B(a)$. If $a$ were algebraic over $B$, then $\eta$ would be algebraic over $B$. The claim is in Lean as `Singularity.T5HenselAlgebraic.mem_of_isAlgebraic_of_mem_adjoin` (tamnd/singularity-lean#3062).

### What this section does not prove

- It does not answer Question 3.59.15 in general. Theorem 9.4.6 needs $F' = B(\eta)$ with $B \subseteq F$ and $\operatorname{dist}(\eta, B^{ac}) < \infty$.
- It does not treat the gap $\operatorname{dist}(\eta, B) < \operatorname{dist}(\eta, B^{ac}) = \infty$. There Theorem 9.4.6 does not apply. Section 9.5 studies the gap.
- It does not prove part 3 of Corollary 9.4.12 without the hypothesis of immediacy.
- It does not prove M($B(\eta)$) when $\eta$ is of algebraic type over $B$. This input must come from elsewhere, for example from Theorem 3.59.14, part 2.
- It does not prove T5-R in cell 4, and it does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemmas 9.4.1, 9.4.5 and 9.4.20 and Corollary 9.4.22 are elementary. Definition 9.4.19 is a definition of the Lean plan of Target T5. Section 9.6 states Lemma 9.4.1 again with its converse.
- Lemmas 9.4.2, 9.4.3 and 9.4.4 are the case $n = 0$ of Lemma 3.52.9, Lemma 3.52.5 and Theorem 3.52.6 over a base field on which $\nu$ may be nontrivial. They are results of this project, and the proofs in this section have not had an outside reading.
- Theorem 9.4.6, Lemma 9.4.7, Corollaries 9.4.8, 9.4.9, 9.4.11 and 9.4.12, Propositions 9.4.13 and 9.4.15, and Examples 9.4.16 to 9.4.18 are results of this project. Their proofs in this section have not had an outside reading. They rest on cited results of Sections 3.45, 3.47, 3.52, 3.57, 3.58 and 3.59, which are results of this project with a written proof and no outside reading.
- In Theorem 9.4.10, part A3 for $w$ transcendental over $B$ is due to Kuhlmann and Vlahu [KV]. The rest is a result of this project.
- In Proposition 9.4.14, the existence of $\eta'$ is [KV, Theorem 11.1].
- Corollaries 9.4.21 and 9.4.23 are results of this project. Their proofs in this section have not had an outside reading.
- Lemma 9.4.4 and Theorem 9.4.6 are proved in Lean (`Singularity.T5PerturbSeparable.relativePerturbation_holds` and `Singularity.T5PerturbSeparable.descentByPerturbation_holds`, tamnd/singularity-lean#678). Lemma 9.4.5 is proved in Lean (`Singularity.T5Perturb.hasPropertyM_of_algEquiv`, tamnd/singularity-lean#746). Lemma 9.4.2 is the case of one generator of `Singularity.T3DistanceBound.isAnalyticBound_of_distance` (tamnd/singularity-lean#889). Lemma 9.4.20 and Corollaries 9.4.21 and 9.4.22 are proved in Lean for each prime $p$ with no hypothesis (`Singularity.T5ExchangeBase.exchangeBasePropertyM_holds`, tamnd/singularity-lean#823), and Corollary 9.4.23 is proved in Lean in the data of T5-R with $\lambda_1 < \infty$ (`Singularity.T5Assembly.hasPropertyM_of_isExchangePair` with `Singularity.T5Descent.t5DescentHypotheses_holds`, tamnd/singularity-lean#823). Corollary 9.4.8, part 2, and Corollary 9.4.9 are proved in Lean as box G6 (`Singularity.T5SettingS.hasPropertyM_of_isGoodOver_baseIn` and `Singularity.T5SettingS.hasPropertyM_of_krasner_mainCase`, tamnd/singularity-lean#898). Lemma 9.4.7 is in Lean for $\eta$ not dense, in the form of sequences (`Singularity.IsTranscendentalPseudoLimit.exists_isTranscendentalPseudoLimit_div`, tamnd/singularity-lean#3063). Exercise 5 and Step 0 of the proof of Theorem 9.4.10 are in Lean (`Singularity.T5HenselAlgebraic.mem_of_isAlgebraic_of_mem_adjoin` and `Singularity.T5HenselAlgebraic.mem_henselization_of_isValuationLimit`, tamnd/singularity-lean#3062). Theorem 9.4.10 itself, with its part A4, is not proved in Lean. No other statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section comes from two rounds of research notes on Target T5. The first round proved Lemmas 9.4.1 to 9.4.5 (P1 to P5 there), Theorem 9.4.6 (Theorem P), Lemma 9.4.7 (Lemma Q) and Corollaries 9.4.8 and 9.4.9 (P' and P''), and it asked the question Q$^h$. The second round answered Q$^h$ (Theorem 9.4.10) and drew the consequences of Propositions 9.4.13 to 9.4.15. A referee report on the second round corrected the status lines and added the hypothesis of immediacy in Corollary 9.4.12, part 3. The Lean plan of Target T5 (tamnd/singularity-lean#678) uses the names Corollary P' and Corollary P'' for other statements: the property M of the field $k(x, u, v)$ of an exchange pair, inside $F^h$ and inside $F$. These are Corollaries 9.4.21 and 9.4.22. Three statements of the research plan of the target needed a repair: the plan states Lemma 9.4.1 with a weak inequality, it states Lemma 9.4.4 without the hypothesis $\eta' \in L$, and it proves the dense case of Corollary 9.4.8, part 2, with Target T4. Pseudo Cauchy sequences are due to Kaplansky [Kap42]. The relative approximation degree and the dehenselization in transcendence degree one are due to Kuhlmann and Vlahu (F.-V. Kuhlmann and I. Vlahu, cited below as [KV]); Remark 3.52.15 compares Theorem 3.52.6 with their Theorems 10.7 and 11.1. Theorem 9.4.10 extends their Lemmas 10.2 and 10.6 to the algebraic elements of the henselization. The Krasner step, Lemma 3.45.11, is the form of [KK09, Proposition 3.11] that Section 3.45 uses.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their types, through Lemmas 3.58.3 and 3.58.4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: the Krasner step, through Lemma 3.45.11.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 3.47.2, in Corollary 9.4.8.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, through fact (a) of Section 3.45.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Lemmas 10.2 and 10.6, Corollary 8.3 and Theorem 6.1 in Theorem 9.4.10; Theorem 11.1 in Proposition 9.4.14; Corollary 8.3 for comparison in Lemma 9.4.7.
