---
title: The known cases
nodes: [SG0V101903, SG0V101904, SG0V101905, SG0V101906, SG0V101907, SG0V101908, SG0V101909]
sources: [EP, Abh56, Coh46, Mat, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The known cases

Four cases of Statement F are known. Two of them are vacuous: in transcendence degree one, and for discrete value groups, no point satisfies the hypotheses. One is a transfer between ground fields: the form over perfect fields in higher dimension gives the form over fields finitely generated over a perfect field. The fourth constructs a flow, at a point with a tame coordinate. It is the source of every flow that the book can write down, and its proof shows the mechanism that a general proof has to reproduce. Between the vacuous cases and the construction we introduce the Frobenius defect, a number that measures how far $K/K^p$ is from being defectless, and prove that it is positive exactly at the points of positive corank. The section ends with the invariants of the corank one point and a table of the possible shapes of a point of Statement F in small dimension.

The conventions of Section 19.1 stay in force: $k$ is F-finite, $K/k$ is a function field with $n = \operatorname{trdeg}_kK$, and $v$ is a valuation of $K$ trivial on $k$ with $s(v) = \operatorname{trdeg}_k\kappa_v$. We write $\operatorname{pdeg}$ for the $p$-degree (Definition 3.2.1); so $[K : K^p] = p^{n + \operatorname{pdeg}k}$ by Theorem 3.2.4(c) and Theorem 3.2.3(c).

### Transcendence degree one and discrete value groups

**Proposition 19.2.1 (transcendence degree one).** $\mathrm F_1(k)$ holds for every F-finite field $k$. More precisely, if $\operatorname{trdeg}_kK \le 1$, no nontrivial valuation of $K$ trivial on $k$ has positive corank.

Node: SG0V101903 · Lean: `Singularity.approximateAdditiveFlowFFiniteInDim_one`

Lean: for every field $k$, F-finite or not, it is `Singularity.approximateAdditiveFlowOver_one`, and the equality $\operatorname{rr}(v) + s(v) = \operatorname{trdeg}_kK$ for nontrivial $v$ is `Singularity.rank_add_trdeg_eq_of_trdeg_le_one`.

*Proof.* If $\operatorname{trdeg}_kK = 0$, the corank is $0 - \operatorname{rr}(v) - s(v) \le 0$. Let $\operatorname{trdeg}_kK = 1$ and $v$ nontrivial. Then $\Gamma_v$ is a nonzero torsion-free group, so $\operatorname{rr}(v) \ge 1$, and Abhyankar's inequality $\operatorname{rr}(v) + s(v) \le 1$ (Theorem 4.3.2) gives $\operatorname{rr}(v) = 1$ and $s(v) = 0$. So $\operatorname{cork}(v) = 0$. In both cases the hypothesis $\operatorname{rr}(v) + s(v) < \operatorname{trdeg}_kK$ of Statement F fails, and $\mathrm F_1(k)$ holds because there is nothing to prove. $\square$

By the equality case of Theorem 4.3.2, the valuations of Proposition 19.2.1 are discrete with residue field finitely generated over $k$. The next proposition shows that discreteness alone already excludes the points of Statement F, as long as the valuation is thick.

**Proposition 19.2.2 (discrete value groups).** Let $v$ be a rank one valuation of $K$, trivial on $k$, with $\Gamma_v \cong \mathbb Z$. If $v$ is thick, then $v$ is Abhyankar. Hence every point to which Statement F applies has a value group that is not cyclic; if in addition $\operatorname{rr}(v) = 1$, then $\Gamma_v$ is isomorphic to a subgroup of $\mathbb Q$ that is not cyclic.

Node: SG0V101904 · Lean: none

*Proof.* Let $\hat K$ be the completion of $K$ and $\hat{\mathcal O}$ its valuation ring. It is a complete discrete valuation ring, a regular local ring of dimension $1$, with residue field $\kappa_v$, and it contains the field $k$. By Cohen's theorem (Theorem 3.5.2(b)), $\hat{\mathcal O} \cong \kappa_v[[\pi]]$ for a uniformizer $\pi$ and a coefficient field, which we identify with $\kappa_v$. So $\hat K = \kappa_v((\pi))$.

We bound $[\hat K : \hat K^p]$ from above. By Theorem 3.2.4(a) and (e), applied to a transcendence basis $z_1, \dots, z_s$ of $\kappa_v/k$, where $s = s(v)$, we have $\operatorname{pdeg}\kappa_v \le \operatorname{pdeg}k(z_1, \dots, z_s) = s + \operatorname{pdeg}k$. Let $\beta_1, \dots, \beta_r$ be a $p$-basis of $\kappa_v$, with $r = \operatorname{pdeg}\kappa_v$. Every $a \in \kappa_v$ is $\sum_Jc_J^p\beta^J$ with $c_J \in \kappa_v$, the sum over $J \in \{0, \dots, p - 1\}^r$. For $f = \sum_ma_m\pi^m \in \hat K$, write each $a_m = \sum_Jc_{m,J}^p\beta^J$ in this way and group the exponents $m$ by their residue $i$ modulo $p$:
$$f = \sum_{0 \le i < p}\ \sum_J\pi^i\beta^J\,h_{i,J}^p, \qquad h_{i,J} = \sum_{m'}c_{pm' + i, J}\,\pi^{m'} \in \hat K.$$
So the $p^{1 + r}$ elements $\pi^i\beta^J$ span $\hat K$ over $\hat K^p$, and $[\hat K : \hat K^p] \le p^{1 + s + \operatorname{pdeg}k}$.

We bound it from below. Let $B$ be a $p$-basis of $K$, so $|B| = n + \operatorname{pdeg}k$. Since $v$ is thick, $B$ is $p$-independent in $\hat K$ (Proposition 18.4.4, (i) implies (iv)), so the $p^{|B|}$ monomials $B^I$ with $0 \le I_b < p$ are linearly independent over $\hat K^p$, and $[\hat K : \hat K^p] \ge p^{n + \operatorname{pdeg}k}$.

Comparing, $n \le 1 + s = \operatorname{rr}(v) + s(v)$, and with Abhyankar's inequality (Theorem 4.3.2) we get equality: $v$ is Abhyankar.

For the second sentence, a point to which Statement F applies is thick and not Abhyankar, so by the first part $\Gamma_v$ is not isomorphic to $\mathbb Z$; being a nonzero subgroup of $\mathbb R$, it is not cyclic. If $\operatorname{rr}(v) = 1$, fix $\gamma \ne 0$ in $\Gamma_v$; every $\gamma' \in \Gamma_v$ is a rational multiple of $\gamma$, and $\gamma' \mapsto \gamma'/\gamma$ is an injective homomorphism $\Gamma_v \to \mathbb Q$. $\square$

*Remark.* Thickness cannot be dropped. The arc valuation of Example 19.1.4(b) has $\Gamma_v = \mathbb Z$ and corank $1$. For it $\hat K = k((x))$, so $[\hat K : \hat K^p] = p$, while $[K : K^p] = p^2$ for $k$ perfect: the $p$-basis $\{x, y\}$ of $K$ becomes $p$-dependent in $\hat K$, as Proposition 18.4.4 predicts for a valuation that is not thick. The proof above shows the general mechanism: completion can only lose $p$-degree, and a discrete valuation has no room to keep more than $1 + s(v) + \operatorname{pdeg}k$ of it.

### The Frobenius defect

The proof of Proposition 19.2.2 compares the $p$-degree of $K$ with the $p$-degree that the value group and the residue field can carry. The comparison makes sense for every valuation, and it gives a second description of the corank.

For a rank one valuation $v$ of $K$ trivial on $k$, the group $\Gamma_v/p\Gamma_v$ is a vector space over $\mathbb F_p$ of dimension at most $\operatorname{rr}(v)$, and $\kappa_v$ is F-finite of $p$-degree at most $s(v) + \operatorname{pdeg}k$. Both facts are proved in Proposition 19.2.4 below, and its proof does not use the definition that follows.

**Definition 19.2.3 (Frobenius numbers).** Let $v$ be a rank one valuation of $K$, trivial on $k$, with value group written additively. Its *Frobenius numbers* are
$$e'(v) = \dim_{\mathbb F_p}\Gamma_v/p\Gamma_v, \qquad s'(v) = \operatorname{pdeg}\kappa_v, \qquad \delta(v) = n + \operatorname{pdeg}k - e'(v) - s'(v).$$
The integer $\delta(v)$ is the *Frobenius defect* of $v$.

Node: SG0V101905 · Lean: `Singularity.frobeniusDefect`

The name is explained by Proposition 19.2.4: $p^{\delta(v)}$ is the defect of the purely inseparable extension $K/K^p$.

*Example.* For the monomial point of E4 (Example 19.1.4(a)) with $k$ perfect, $\Gamma_v = \mathbb Z + \mathbb Z\sqrt2$ and $\Gamma_v/p\Gamma_v \cong (\mathbb Z/p)^2$, so $e' = 2$; $\kappa_v = k$ is perfect, so $s' = 0$; and $\delta = 2 + 0 - 2 - 0 = 0$.

*Non-example.* The number $e'(v)$ is not the rational rank. For a valuation with value group $\mathbb Z[1/p] \subseteq \mathbb R$ we have $p\Gamma_v = \Gamma_v$, so $e'(v) = 0$, while $\operatorname{rr}(v) = 1$. In the same way $\delta(v)$ is not the corank: it can be larger (Exercise 19.5.11), and only the inequality $\delta \ge \operatorname{cork}$ of the next proposition holds in general.

**Proposition 19.2.4 (positive corank is Frobenius defect).** Let $v$ be a rank one valuation of $K$, trivial on $k$.

(a) $e'(v) \le \operatorname{rr}(v)$ and $s'(v) \le s(v) + \operatorname{pdeg}k$.

(b) $v$ has exactly one extension from $K^p$ to $K$, and the defect of $K/K^p$ (Definition 4.4.2) is $d(K/K^p) = p^{\delta(v)}$. In particular $\delta(v) \ge 0$.

(c) $\delta(v) \ge \operatorname{cork}(v)$, and $\operatorname{cork}(v) > 0$ if and only if $\delta(v) > 0$, that is, if and only if $K/K^p$ is not defectless.

Node: SG0V101906 · Lean: `Singularity.defect_frobenius_of_isFunctionField`

Lean: part (a) is `Singularity.frobeniusValueNumber_le` for the value group and `Singularity.pDegree_le_trdeg_add` for the residue field, and part (c) is `Singularity.sub_le_frobeniusDefect` and `Singularity.frobeniusDefect_pos_iff`, without the assumption of rank one. Part (b) is `Singularity.hasUniqueExtension_frobenius` and `Singularity.defect_frobenius_of_isFunctionField`, with `Singularity.frobeniusDefect_nonneg`; the defectless clause of (c) is `Singularity.isDefectlessExtension_frobenius_iff`.

*Proof.* (a) Let $r = \operatorname{rr}(v)$ and let $\gamma_0, \dots, \gamma_r \in \Gamma_v$. They are linearly dependent over $\mathbb Q$, so there are integers $a_i$, not all $0$, with $\sum_ia_i\gamma_i = 0$. Since $\Gamma_v$ is torsion-free, we may divide the relation by the largest power of $p$ that divides all $a_i$, and then some $a_i$ is prime to $p$. Reducing modulo $p$ gives a nontrivial relation among the images of the $\gamma_i$ in $\Gamma_v/p\Gamma_v$. So any $r + 1$ elements of $\Gamma_v/p\Gamma_v$ are dependent, and $e'(v) \le r$. The second inequality was shown in the proof of Proposition 19.2.2: with a transcendence basis $z_1, \dots, z_s$ of $\kappa_v/k$, Theorem 3.2.4(a) and (e) give $\operatorname{pdeg}\kappa_v \le \operatorname{pdeg}k(z_1, \dots, z_s) = s(v) + \operatorname{pdeg}k$.

(b) Let $w$ be the restriction of $v$ to $K^p$, and let $v'$ be any valuation of $K$ extending $w$. For $a \in K$ we have $p\,v'(a) = v'(a^p) = w(a^p) = p\,v(a)$, so $v' = v$. The value group of $w$ is $\{v(a^p)\} = p\Gamma_v$, and the residue field of $w$ is $\{\bar a^p\} = \kappa_v^p$, because the valuation ring of $w$ consists of the $p$-th powers of elements of $\mathcal O_v$. So
$$e(K/K^p) = [\Gamma_v : p\Gamma_v] = p^{e'(v)}, \qquad f(K/K^p) = [\kappa_v : \kappa_v^p] = p^{s'(v)},$$
both finite by (a). By Definition 4.4.2 and $[K : K^p] = p^{n + \operatorname{pdeg}k}$, the defect is $d(K/K^p) = p^{n + \operatorname{pdeg}k - e'(v) - s'(v)} = p^{\delta(v)}$. The fundamental inequality (Theorem 4.4.3) gives $d \ge 1$, so $\delta(v) \ge 0$.

(c) By (a), $\delta(v) \ge n + \operatorname{pdeg}k - \operatorname{rr}(v) - s(v) - \operatorname{pdeg}k = \operatorname{cork}(v)$. So positive corank gives $\delta(v) > 0$. Conversely let $\operatorname{cork}(v) = 0$. By the equality case of Theorem 4.3.2, $\Gamma_v \cong \mathbb Z^{\operatorname{rr}(v)}$ and $\kappa_v$ is finitely generated over $k$. Then $\Gamma_v/p\Gamma_v \cong (\mathbb Z/p)^{\operatorname{rr}(v)}$, so $e'(v) = \operatorname{rr}(v)$, and $\operatorname{pdeg}\kappa_v = s(v) + \operatorname{pdeg}k$ by Theorem 3.2.4(c), so $s'(v) = s(v) + \operatorname{pdeg}k$. Hence $\delta(v) = n - \operatorname{rr}(v) - s(v) = 0$. $\square$

*Remark.* For a thick valuation the defect lives in the completion. By Proposition 18.4.4(v), $[\hat K : \hat K^p] = [K : K^p]$ when $v$ is thick, and $\hat K$ has the same value group and residue field as $K$. So the computation of (b) applies to $\hat K/\hat K^p$ and gives the same defect $p^{\delta(v)}$. At a point of Statement F the complete field $\hat K$ therefore has an inseparable extension, $\hat K/\hat K^p$, that is not defectless. We read this as the reason why flows are only approximate: a translation that is exact on a subfield has to be carried through an extension with defect, and Example 18.5.3 shows, on an extension of Artin-Schreier type, how carrying a translation through an extension can shrink its radius. Section 19.3 returns to this point.

### The dimension shift

The next theorem is the transfer between ground fields announced in Remark 19.1.3. It rests on two facts: derivations, and hence thickness, are defined over the prime field and do not see the ground field, and the axioms (F1) to (F5) do not mention $k$ at all.

**Theorem 19.2.5 (dimension shift).** Let $F$ be a perfect field and $k \supseteq F$ a field finitely generated over $F$, with $r = \operatorname{trdeg}_Fk$. For every $m \ge 0$, if $\mathrm F_{m + r}(F)$ holds, then $\mathrm F_m(k)$ holds. In particular $\mathrm F^{\mathrm{perf}}_{m + r}$ implies $\mathrm F_m(k)$.

Node: SG0V101907 · Lean: `Singularity.ApproximateAdditiveFlowOver.shift`

Lean: `Singularity.ApproximateAdditiveFlowOver.shift`, for any field $F$.

*Proof.* By Theorem 3.2.4(c) and Proposition 3.2.5, $k$ is F-finite with $\operatorname{pdeg}k = r$, so $\mathrm F_m(k)$ makes sense. Let $K/k$ be a function field with $\operatorname{trdeg}_kK \le m$ and $v$ a valuation of $K$ as in Statement F over $k$: nontrivial, of rank one, trivial on $k$, thick, and with $\operatorname{rr}(v) + \operatorname{trdeg}_k\kappa_v < \operatorname{trdeg}_kK$. We check the hypotheses of Statement F over $F$.

The field $K$ is finitely generated over $F$, since $k$ is finitely generated over $F$ and $K$ over $k$, and $\operatorname{trdeg}_FK = \operatorname{trdeg}_kK + r \le m + r$. The valuation $v$ is trivial on $F \subseteq k$, and it is nontrivial and of rank one; these properties and the rational rank $\operatorname{rr}(v)$ do not depend on the ground field. Thickness does not either: Definition 8.3.2 refers to $\operatorname{Der}(K)$, the derivations of $K$ over its prime field, which is the same set whether $K$ is read over $k$ or over $F$. Since $v$ is trivial on $k$, the residue field $\kappa_v$ contains a copy of $k$, and $\operatorname{trdeg}_F\kappa_v = \operatorname{trdeg}_Fk + \operatorname{trdeg}_k\kappa_v = r + s(v)$. Hence
$$\operatorname{rr}(v) + \operatorname{trdeg}_F\kappa_v = \operatorname{rr}(v) + s(v) + r < \operatorname{trdeg}_kK + r = \operatorname{trdeg}_FK,$$
and the corank of $v$ is the same in both readings. So $\mathrm F_{m + r}(F)$ gives $\Lambda > 0$ and a Hasse-Schmidt map $\theta$ of $K$ that is an approximate additive flow of radius $\Lambda$ for $|\cdot|_v$. The conditions (F1) to (F5) of Definition 8.3.3 involve only $K$, its absolute value and its $p$-bases, which are absolute notions; so $\theta$ is an approximate additive flow for $K$ read over $k$, which is the conclusion of $\mathrm F_m(k)$. The last sentence of the theorem follows, since $\mathrm F_{m + r}(F)$ is part of $\mathrm F^{\mathrm{perf}}_{m + r}$. $\square$

The flow obtained in this way fixes $F$ (Theorem 3.3.5(d)) but in general not $k$. This does not matter for Statement F, which does not ask for it.

### The tame coordinate theorem

We now construct flows. The idea is the one behind the corank one point. Suppose that one coordinate $y$ of $K$ stays at a positive distance $\rho$ from everything algebraic over the other coordinates, that this distance is not attained, and that $K$ is close enough to the field generated by $y$ over that algebraic closure. Then translating $y$ moves every function by less than its size on the disc of radius $\rho$, because every function factors into linear factors $y - c$ with $|y - c| > \rho$. We work in the universal field $\hat\Omega = \kappa((t^{\mathbb R}))$ of Definition 5.2.2. It is algebraically closed (Theorem 5.1.6(a)) and complete (Theorem 5.1.5(b)), and every function field over $k$ with a rank one valuation trivial on $k$ has an isometric $k$-embedding into it (Theorem 5.2.5(a)). The letter $t$ denotes the variable of Hasse-Schmidt maps, as fixed in Section 19.1.

For a subfield $M \subseteq \hat\Omega$ we write $\bar M$ for the algebraic closure of $M$ in $\hat\Omega$. For $y \in \hat\Omega$ and a subset $S \subseteq \hat\Omega$ we put $\operatorname{dist}(y, S) = \inf_{c \in S}|y - c|$.

**Theorem 19.2.6 (the tame coordinate theorem).** Let $k$ be an F-finite field with $p$-basis $B_k$, and let $K \subseteq \hat\Omega$ be a function field over $k$, with the restricted absolute value, such that $K/k$ is separable of transcendence degree $n \ge 1$. Let $x_1, \dots, x_{n-1}, y$ be a separating transcendence basis of $K/k$, put $M = k(x_1, \dots, x_{n-1})$, let $C$ be the closure of $\bar M$ in $\hat\Omega$, and let $E$ be the closure of $C(y)$ in $\hat\Omega$. Assume:

(a) $\rho = \operatorname{dist}(y, C) > 0$;

(b) $|y - c| > \rho$ for every $c \in C$, that is, the distance is not attained;

(c) $K \subseteq E$.

Then there is exactly one Hasse-Schmidt map $\theta$ of $K$ with $\theta(b) = b$ for $b \in B_k$, $\theta(x_i) = x_i$ for $i < n$, and $\theta(y) = y + t$. It fixes $k$ pointwise, it is iterative, its first coefficient $\theta_1$ is the derivation $\partial_y$ dual to $y$ for the $p$-basis $B_k \cup \{x_1, \dots, x_{n-1}, y\}$, and it is an approximate additive flow of radius $\rho$.

Node: SG0V101908 · Lean: none

*Idea of the proof.* On $C(y)$ the translation is $f(y) \mapsto f(y + t)$. Since $C$ is algebraically closed, every $f$ is a constant times a product of powers of linear factors $y - c$, and each factor is multiplied by $1 + t/(y - c)$, where $|y - c| > \rho$. This gives the bound (F1) with room to spare, element by element. Continuity carries the bound to the closure $E$, which contains $K$ by (c). The uniqueness of Hasse-Schmidt maps with given values on a $p$-basis identifies the restriction to $K$ with $\theta$, and here separability is used. Finally, an element $\alpha$ algebraic over $M$ with $|y - \alpha|$ close to $\rho$ gives, through its minimal polynomial, an element of $K$ that shows the radius to be sharp.

*Proof.* *Step 0: the map $\theta$.* By Theorem 3.2.4(a), $B_k \cup \{x_1, \dots, x_{n-1}, y\}$ is a $p$-basis of $k(x_1, \dots, x_{n-1}, y)$, and since $K$ is a finite separable extension of this field, it is a $p$-basis of $K$ (Lemma 3.2.6). By Theorem 3.3.5(c) there is exactly one ring homomorphism $\theta \colon K \to K[[t]]$ with constant term the identity and the prescribed values on this $p$-basis. Its first coefficient is a derivation of $K$ (Section 8.3) that vanishes on $B_k$ and on the $x_i$ and maps $y$ to $1$, so $\theta_1 = \partial_y$ by Theorem 3.3.4(a).

*Step 1: the translation on $C(y)$.* The field $C$ is algebraically closed (Theorem 5.3.5(b)). If $y$ were algebraic over $C$ it would lie in $C$, and $\operatorname{dist}(y, C) = 0$ would contradict (a). So $y$ is transcendental over $C$, and there is a unique $C$-algebra homomorphism $\Theta \colon C(y) \to C(y)[[t]]$ with $\Theta(y) = y + t$: it is defined on $C[y]$ by $f(y) \mapsto f(y + t)$, and it extends to $C(y)$ because $f(y + t)$ has constant term $f(y) \ne 0$ for $f \ne 0$ and is therefore a unit of $C(y)[[t]]$. Let $f \in C(y)^\times$ and write $f = a\prod_i(y - c_i)^{r_i}$ with $a \in C^\times$, distinct $c_i \in C$ and $r_i \in \mathbb Z$. Then
$$\Theta(f) = f\prod_i(1 + u_it)^{r_i}, \qquad u_i = (y - c_i)^{-1},$$
and by (b), $\mu_f = \max_i|u_i|$ satisfies $\mu_f < \rho^{-1}$ (with $\mu_f = 0$ if $f \in C$). Each factor $(1 + u_it)^{r_i} = \sum_{j \ge 0}\binom{r_i}{j}u_i^jt^j$ has integer binomial coefficients, so the coefficient of $t^m$ in the product is a sum of integer multiples of monomials of degree $m$ in the $u_i$, and the ultrametric inequality gives
$$|\Theta_mf| \le \mu_f^m\,|f| \quad \text{for all } m \ge 0. \tag{19.2.1}$$
The map $\Theta$ is iterative. Indeed, applying $\Theta$ with variable $s$ to the coefficients of $\Theta(f)$ gives a $C$-algebra homomorphism $C(y) \to C(y)[[s, t]]$ that maps $y$ to $y + s + t$, and so does $f \mapsto \Theta(f)(s + t)$. Two $C$-algebra homomorphisms from $C(y)$ that agree on $y$ are equal, and comparing the coefficients of $s^mt^l$ gives $\Theta_m\Theta_l = \binom{m+l}{l}\Theta_{m+l}$.

*Step 2: extension to $E$.* By (19.2.1), $|\Theta_mf| \le \rho^{-m}|f|$ for all $f \in C(y)$, so each $\Theta_m$ is a bounded additive map, and it extends uniquely to a continuous additive map $\Theta_m \colon E \to E$ with $|\Theta_mg| \le \rho^{-m}|g|$; the limits exist because $\hat\Omega$ is complete, and they lie in $E$ because $E$ is closed. The identities $\Theta_0 = \mathrm{id}$, $\Theta_m(gh) = \sum_{i + j = m}\Theta_i(g)\Theta_j(h)$ and $\Theta_m\Theta_l = \binom{m+l}{l}\Theta_{m+l}$ hold on the dense subfield $C(y)$, and both sides are continuous in $g$ and $h$; so they hold on $E$. Hence $\Theta \colon E \to E[[t]]$ is an iterative Hasse-Schmidt map of $E$, and it fixes $C$ pointwise.

We sharpen the bound. Let $g \in E^\times$ and choose $f \in C(y)$ with $|g - f| < |g|$; then $|f| = |g|$, and for $m \ge 1$,
$$|\Theta_mg|\,\rho^m \le \max\bigl(|\Theta_mf|\,\rho^m,\ |\Theta_m(g - f)|\,\rho^m\bigr) \le \max\bigl((\mu_f\rho)^m|g|,\ |g - f|\bigr). \tag{19.2.2}$$
Both terms are less than $|g|$, since $\mu_f\rho < 1$.

*Step 3: $\Theta$ restricts to $\theta$.* By (c), $K \subseteq E$, so $\Theta$ restricts to a ring homomorphism $\Theta|_K \colon K \to E[[t]]$ with constant term the identity. It takes the same values as $\theta$ on the $p$-basis $\mathcal B = B_k \cup \{x_1, \dots, x_{n-1}, y\}$: the elements of $B_k \subseteq k$ and the $x_i$ lie in $C$ and are fixed, and $\Theta(y) = y + t$. We claim that two ring homomorphisms $\phi, \psi \colon K \to E[[t]]$ with constant term the identity that agree on the finite $p$-basis $\mathcal B$ are equal. Let $e \ge 1$. For $a \in K$ we have $\phi(a) = a + t\,h$ with $h \in E[[t]]$, so $\phi(a^{p^e}) = \phi(a)^{p^e} = a^{p^e} + t^{p^e}h^{p^e}$, and the same holds for $\psi$. So $\phi$ and $\psi$ agree modulo $t^{p^e}$ on $K^{p^e}$ and on $\mathcal B$. By Theorem 3.2.3(c), $K = K^{p^e}(\mathcal B) = K^{p^e}[\mathcal B]$, the last equality because $\mathcal B$ is algebraic over $K^{p^e}$. So the two ring homomorphisms $K \to E[[t]]/(t^{p^e})$ induced by $\phi$ and $\psi$ agree on a set of ring generators, and they are equal. Since $e$ is arbitrary, $\phi = \psi$. Applied to $\Theta|_K$ and $\theta$, this gives $\Theta|_K = \theta$. Since $\Theta$ fixes $C \supseteq k$, $\theta$ fixes $k$ pointwise.

*Step 4: (F1), (F2), (F4) and (F5).* Let $g \in K^\times$ and $m \ge 1$. By Step 3 and (19.2.2), $|\theta_mg|\rho^m < |g|$, which is (F1) at $\Lambda = \rho$. For (F4), let $\varepsilon > 0$ and choose $f \in C(y)$ with $|g - f| < \min(\varepsilon, |g|)$. By (19.2.2), $|\theta_mg|\rho^m \le \max((\mu_f\rho)^m|g|, \varepsilon)$, which is at most $\varepsilon$ for large $m$. So $|\theta_mg|\rho^m \to 0$. The map $\theta$ is iterative because $\Theta$ is, so (F2) holds with $c_0 = 0$. Finally $\theta(b) = b$, $\theta(x_i) = x_i$ and $\theta(y) = y + t$ lie in $K[t]$, which is (F5) for the $p$-basis $\mathcal B$.

*Step 5: (F3).* Let $\Lambda_1 > \rho$. By the definition of $\rho$ there is $c \in C$ with $|y - c| < \Lambda_1$, and since $\bar M$ is dense in $C$ there is $\alpha \in \bar M$ with $|c - \alpha| < \Lambda_1$, hence $|y - \alpha| < \Lambda_1$. Let $P \in M[Y]$ be the minimal polynomial of $\alpha$ over $M$, of degree $d$, and write $P = \prod_{j = 1}^d(Y - \alpha_j)$ over $\bar M$, with each root repeated according to its multiplicity (the roots need not be distinct when $\alpha$ is inseparable over $M$). Put $g = P(y) \in K$; it is not $0$, since $y$ is transcendental over $C$. By Step 1,
$$\theta(g) = \Theta(g) = g\prod_{j = 1}^d(1 + u_jt), \qquad u_j = (y - \alpha_j)^{-1},$$
so $\theta_m(g) = g\,e_m(u_1, \dots, u_d)$, with $e_m$ the $m$-th elementary symmetric polynomial. Let $\mu^* = \max_j|u_j|$; then $\mu^* \ge |y - \alpha|^{-1} > \Lambda_1^{-1}$. Let $S = \{j : |u_j| = \mu^*\}$ and $m = |S| \ge 1$. In $e_m(u) = \sum_{|J| = m}\prod_{j \in J}u_j$, the sum over subsets $J \subseteq \{1, \dots, d\}$, the term $J = S$ has absolute value $(\mu^*)^m$, and every other term contains a factor $u_j$ with $j \notin S$ and has smaller absolute value. By the ultrametric inequality $|e_m(u)| = (\mu^*)^m$, and
$$|\theta_mg|\,\Lambda_1^m = |g|\,(\mu^*\Lambda_1)^m > |g|.$$
This is (F3). Together with Step 4, $\theta$ is an approximate additive flow of radius $\rho$. $\square$

The hypotheses of Theorem 19.2.6 do not mention thickness or the corank. The next remark shows that they force positive corank, and that in transcendence degree two hypothesis (b) is a consequence of (a) and positive corank. We do not know whether they force thickness, and the theorem does not need it.

*Remark (what the hypotheses imply).* We use two facts about $M$ and $C$. First, $\bar M$ has value group $\mathbb Q\Gamma_M$, the divisible hull of $\Gamma_M$, and residue field the algebraic closure of $\kappa_M$ in $\kappa$: it is algebraically closed, so its value group is divisible and its residue field algebraically closed, and by the fundamental inequality (Theorem 4.4.3) every finite subextension has finite ramification index and finite residue degree. Second, $C$ has the same value group and residue field as $\bar M$: for $c \in C^\times$ choose $a \in \bar M$ with $|c - a| < |c|$; then $|c| = |a|$ and $c/a$ has residue $1$.

(i) *Under (a), (b) and (c), $\operatorname{cork}(v) \ge 1$.* Let $c_1 \in C$. By (b) there is $c \in C$ with $|y - c| < |y - c_1|$, and then $y - c_1 = (c - c_1)\bigl(1 + (y - c)/(c - c_1)\bigr)$ with $|(y - c)/(c - c_1)| < 1$. So every linear factor $y - c_1$, and hence every element of $C(y)^\times$, is an element of $C^\times$ times an element of absolute value $1$ and residue $1$. Thus $C(y)$, and its closure $E$, have the value group and residue field of $C$. By (c), $\Gamma_v \subseteq \mathbb Q\Gamma_M$ and $\kappa_v$ is algebraic over $\kappa_M$, so $\operatorname{rr}(v) + s(v) \le \operatorname{rr}(v|_M) + s(v|_M) \le n - 1$ by Theorem 4.3.2 applied to $M$.

(ii) *For $n = 1$, hypothesis (b) never holds.* Here $M = k$, and $C = \bar k$ is contained in the constants $\kappa$ of $\hat\Omega$. As $c$ runs through $\bar k$, $|y - c|$ takes at most two values: if $|y| > 1$ it is always $|y|$; if $|y| \le 1$ and $y_0$ is the constant coefficient of $y$, it is $|y - y_0|$ for $c = y_0$ (if $y_0 \in \bar k$) and $1$ otherwise. So the distance is attained. This agrees with Proposition 19.2.1.

(iii) *If $v|_M$ is Abhyankar, $\rho > 0$ and $\operatorname{cork}(v) \ge 1$, then (b) holds.* This applies whenever $n = 2$, since a valuation of $M = k(x_1)$ trivial on $k$ is Abhyankar by Theorem 4.3.2. Suppose $|y - c| = \rho$ for some $c \in C$. Choose $\alpha \in \bar M$ with $|c - \alpha| < \rho$; then $|y - \alpha| = \rho$. If $\rho \notin |\bar M^\times|$, then $v(y - \alpha)$ is not in $\mathbb Q\Gamma_M$, and the finite extension $L = K(\alpha)$ of $K$ has $\operatorname{rr}(L) \ge \operatorname{rr}(v|_M) + 1$ and $s(L) \ge s(v|_M)$. If $\rho = |d|$ with $d \in \bar M$, the residue $r$ of $(y - \alpha)/d$ is transcendental over $\kappa_{\bar M}$: otherwise $r$ lies in the algebraically closed field $\kappa_{\bar M}$, so $r$ is the residue of some $d' \in \bar M$, and $|y - \alpha - dd'| < \rho$ contradicts the definition of $\rho$. Then $L = K(\alpha, d)$ has $s(L) \ge s(v|_M) + 1$ and $\operatorname{rr}(L) \ge \operatorname{rr}(v|_M)$. In both cases $\operatorname{rr}(L) + s(L) \ge \operatorname{rr}(v|_M) + s(v|_M) + 1 = n$. Since $L/K$ is finite, $\Gamma_L/\Gamma_v$ is finite and $\kappa_L/\kappa_v$ is finite (Theorem 4.4.3), so $\operatorname{rr}(v) + s(v) \ge n$ and $\operatorname{cork}(v) = 0$, against the assumption.

For $n \ge 3$ the restriction of $v$ to $M$ need not be Abhyankar, and (b) is a genuine hypothesis. The hypothesis that $K/k$ is separable cannot be dropped from Step 3: the uniqueness argument needs $\mathcal B$ to be a $p$-basis of $K$, and if $K$ is inseparable over $k(x_1, \dots, x_{n-1}, y)$ the translation of $y$ may not extend to $K$ at all, or may extend in several ways.

### The corank one point

We apply Theorem 19.2.6 to the corank one point and compute its invariants.

**Example 19.2.7 (the corank one point as a tame coordinate).** Let $k$ be F-finite, let $\ell_1 < \ell_2 < \cdots$ be the primes different from $p$, $q_m = 1 - 1/\ell_m$, and in $\hat\Omega$ let $x = t$, $y = \sum_{m \ge 1}x^{q_m}$ and $K = k(x, y)$, as in Example 19.1.4(c). Take $n = 2$, $x_1 = x$ and $M = k(x)$. We check the hypotheses of Theorem 19.2.6.

The proof of Example 17.2.6(1) uses only the fundamental inequality, and it holds for every $k$. It shows that $y$ is transcendental over $k(x)$ and that $|y - \alpha| > e^{-1}$ for $\alpha \in \bar M$, with $\operatorname{dist}(y, \bar M) = e^{-1}$, approached by the partial sums $c_N = \sum_{m \le N}x^{q_m}$ with $|y - c_N| = e^{-q_{N+1}}$. Since $\bar M$ is dense in $C$, $\rho = \operatorname{dist}(y, C) = e^{-1} > 0$, which is (a). The extension $K/k$ is purely transcendental, hence separable. Hypothesis (c) holds because $K \subseteq C(y)$. By Example 17.2.6(2), whose proof also works for every $k$, $\operatorname{cork}(v) = 1$, so (b) follows from part (iii) of the remark above. Theorem 19.2.6 therefore gives: the Hasse-Schmidt map with $\theta(b) = b$ for $b \in B_k$, $\theta(x) = x$, $\theta(y) = y + t$ is an iterative approximate additive flow of radius $e^{-1}$ that fixes $k$. For perfect $k$ this is Example 18.3.9.

It is instructive to compare the proof of (F3) with Example 18.3.9. Take $\alpha = c_N$ in Step 5. We claim that its minimal polynomial over $k(x)$ is
$$G_N(Y) = \prod_\zeta\Bigl(Y - \sum_{m \le N}\zeta_m^{-1}x^{q_m}\Bigr),$$
the product over $\zeta = (\zeta_1, \dots, \zeta_N) \in \mu_{\ell_1} \times \cdots \times \mu_{\ell_N}$, the roots of unity taken in $\bar k \subseteq \kappa$. Let $L_N = \ell_1\cdots\ell_N$. The element $c_N$ lies in $k(x^{1/L_N})$, an extension of $k(x)$ of degree $L_N$ ($Y^{L_N} - x$ is irreducible by Eisenstein's criterion), and the $k(x)$-embeddings of this field into $\hat\Omega$ send $x^{1/L_N}$ to $\omega x^{1/L_N}$ with $\omega \in \mu_{L_N}$. Under such an embedding $x^{q_m}$ goes to $\omega^{L_Nq_m}x^{q_m}$, and $\omega^{L_Nq_m}$ is an $\ell_m$-th root of unity; by the Chinese remainder theorem $\omega \mapsto (\omega^{-L_Nq_m})_m$ is a bijection $\mu_{L_N} \to \prod_m\mu_{\ell_m}$, because $L_Nq_m = (L_N/\ell_m)(\ell_m - 1)$ is prime to $\ell_m$. So $G_N$ is the characteristic polynomial of $c_N$ for $k(x^{1/L_N})/k(x)$. Its $L_N$ roots are pairwise distinct, because the $x^{q_m}$ have distinct exponents and here $\ell_m \ne p$ is used: $\mu_{\ell_m}$ has $\ell_m$ elements. A characteristic polynomial with distinct roots is the minimal polynomial, so $G_N$ has coefficients in $k(x)$, and $g_N = G_N(y) \in K$.

The distances are explicit. For $\zeta = 1$, $|y - c_N| = e^{-q_{N+1}}$. For $\zeta \ne 1$ let $j = j(\zeta)$ be the least index with $\zeta_j \ne 1$; then
$$y - \sum_{m \le N}\zeta_m^{-1}x^{q_m} = \sum_{j \le m \le N}(1 - \zeta_m^{-1})x^{q_m} + \sum_{m > N}x^{q_m}$$
has leading term $(1 - \zeta_j^{-1})x^{q_j}$, with $1 - \zeta_j^{-1} \ne 0$ in $\kappa$, so its absolute value is $e^{-q_{j(\zeta)}} \ge e^{-q_N} > e^{-q_{N+1}}$. So in Step 5 the set $S$ consists of $\zeta = 1$ alone, $m = 1$, and $|\theta_1g_N| = e^{q_{N+1}}|g_N|$, which tends to $e|g_N|$ without reaching it. This is exactly the computation of Example 18.3.9, Step 4: the polynomials $G_N$ written down there are the minimal polynomials that Step 5 uses.

**Example 19.2.8 (the invariants of the corank one point).** Keep the notation of Example 19.2.7, and write value groups additively, $v = -\log|\cdot|$. Let
$$G = \sum_{m \ge 1}\tfrac{1}{\ell_m}\mathbb Z \subseteq \mathbb Q,$$
the group of rationals $a/b$ with $b$ a product of distinct primes different from $p$. We show $\Gamma_v = G$, and then compute the Frobenius numbers.

Lean: for the corank one point in $\kappa((x^{\mathbb R}))$ with $\kappa$ algebraically closed, $\Gamma_v = G$ is `Singularity.CorankOne.values_eq`, with $\Gamma_v \subseteq G$ as `Singularity.CorankOne.order_ev_mem` and $G \subseteq \Gamma_v$ through `Singularity.CorankOne.expo_mem_values`, and $\kappa_v = k$ is `Singularity.CorankOne.leadingCoeff_ev_mem`, which says that every nonzero element of $K$ has its leading coefficient in $k$. The Frobenius number $e'(v) = 1$, that is $G/pG \cong \mathbb F_p$, is `Singularity.CorankOne.frobeniusValueNumber_eq_one`, for the valuation `Singularity.CorankOne.pointValuation`. The residue field $\kappa_v$ is $k$ by `Singularity.CorankOne.bijective_residue_constHom`, so $s'(v) = \operatorname{pdeg}k$, which is `Singularity.CorankOne.pDegree_residueField`, and with $\operatorname{trdeg}_kK = 2$, `Singularity.CorankOne.trdeg_ratFunc_ratFunc`, the Frobenius defect $\delta(v) = 1$ is `Singularity.CorankOne.frobeniusDefect_eq_one`. For $k$ F-finite, the degree $[K : K^p] = p^{2 + \operatorname{pdeg}k}$ is `Singularity.CorankOne.finrank_frobenius_fieldRange_eq`, and the defect $p$ of $K/K^p$ is `Singularity.CorankOne.defect_frobenius_eq`.

*$\Gamma_v \subseteq G$.* Since $G$ is a subgroup of $\mathbb R$, the Hahn field $k((x^G))$ is a field with value group $G$ and residue field $k$ (Theorem 5.1.4). It contains $x$ and $y$, whose exponents $1$ and $q_m$ lie in $G$. So $K \subseteq k((x^G))$, and $\Gamma_v \subseteq G$. The same inclusion shows $\kappa_v = k$.

*$G \subseteq \Gamma_v$.* We show by induction on $N \ge 0$ that $\frac{1}{\ell_1}, \dots, \frac{1}{\ell_N} \in \Gamma_v$; together with $v(x) = 1$ this gives $G \subseteq \Gamma_v$. For $N = 0$ there is nothing to show. Assume the claim for $N$. From the distances computed in Example 19.2.7,
$$v(g_N) = \sum_\zeta v\Bigl(y - \sum_{m \le N}\zeta_m^{-1}x^{q_m}\Bigr) = q_{N+1} + \sum_{\zeta \ne 1}q_{j(\zeta)}.$$
Each $q_{j(\zeta)}$ with $j(\zeta) \le N$ lies in $\mathbb Z + \sum_{m \le N}\frac{1}{\ell_m}\mathbb Z \subseteq \Gamma_v$ by the induction hypothesis, and $v(g_N) \in \Gamma_v$. So $q_{N+1} \in \Gamma_v$, and $\frac{1}{\ell_{N+1}} = 1 - q_{N+1} \in \Gamma_v$.

*The invariants.* So $\Gamma_v = G$, which has rational rank $1$ and is not cyclic, as Proposition 19.2.2 requires; $\kappa_v = k$, so $s(v) = 0$ and $\operatorname{cork}(v) = 2 - 1 - 0 = 1$. For $e'$, consider the homomorphism $G \to \mathbb Z_{(p)}/p\mathbb Z_{(p)} \cong \mathbb F_p$, where $\mathbb Z_{(p)}$ is the ring of rationals with denominator prime to $p$. It is onto, since $1 \in G$. Its kernel is $pG$: if $a/b \in G$ with $b$ prime to $p$ lies in $p\mathbb Z_{(p)}$, then $p$ divides $a$, and $a/b = p\cdot\frac{a/p}{b} \in pG$. So $G/pG \cong \mathbb F_p$ and $e'(v) = 1$. Further $s'(v) = \operatorname{pdeg}k$, and
$$\delta(v) = 2 + \operatorname{pdeg}k - 1 - \operatorname{pdeg}k = 1 = \operatorname{cork}(v).$$
By Proposition 19.2.4, $K/K^p$ is an extension of degree $p^{2 + \operatorname{pdeg}k}$ with defect $p$. For $k$ perfect: $[K : K^p] = p^2$, the value group contributes $e = p$ (the class of $v(x) = 1$ generates $G/pG$), the residue field contributes nothing, and the remaining factor $p$ is defect.

### The shape of the hypotheses in small dimension

The results of this section restrict the possible shapes of a point of Statement F. We record them for $n \le 4$ over a perfect field, as an aid for examples and exercises.

**Proposition 19.2.9 (the shape of the hypotheses in small dimension).** Let $k$ be perfect, let $\operatorname{trdeg}_kK = n \le 4$, and let $v$ be a valuation of $K$ to which Statement F applies. Then $(n, \operatorname{rr}(v), s(v))$ is one of the ten triples of Table 19.2.1, and $\operatorname{cork}(v) \le \delta(v) \le n$. If $\operatorname{rr}(v) = 1$, then $\Gamma_v$ is not cyclic.

Node: SG0V101909 · Lean: none

*Proof.* Since $v$ is nontrivial, $\operatorname{rr}(v) \ge 1$, and Statement F asks $\operatorname{rr}(v) + s(v) \le n - 1$. By Proposition 19.2.1, $n \ge 2$. For $n = 2$ the only triple is $(2, 1, 0)$; for $n = 3$ the pairs $(\operatorname{rr}, s)$ with $\operatorname{rr} \ge 1$ and $\operatorname{rr} + s \le 2$ are $(1, 0)$, $(1, 1)$, $(2, 0)$; for $n = 4$ they are $(1, 0)$, $(1, 1)$, $(1, 2)$, $(2, 0)$, $(2, 1)$, $(3, 0)$. This gives ten triples. Since $\operatorname{pdeg}k = 0$, $\delta(v) = n - e'(v) - s'(v) \le n$, and $\delta(v) \ge \operatorname{cork}(v)$ by Proposition 19.2.4. The last sentence is Proposition 19.2.2. $\square$

Lean: the ten triples and $\operatorname{cork}(v) \le \delta(v) \le n$ are `Singularity.shape_of_rank_add_trdeg_lt`, which does not use thickness. The last sentence is Proposition 19.2.2, which is not in Lean.

**Table 19.2.1 (points of Statement F in dimension at most four, $k$ perfect).** For each allowed triple: the corank, the range of $\delta$ given by Proposition 19.2.9, and an example where one is known.

| $n$ | $\operatorname{rr}$ | $s$ | corank | $\delta$ | example |
|---|---|---|---|---|---|
| 2 | 1 | 0 | 1 | 1 to 2 | Example 19.2.7 ($\delta = 1$ by Example 19.2.8) |
| 3 | 1 | 0 | 2 | 2 to 3 | not constructed in this book |
| 3 | 1 | 1 | 1 | 1 to 3 | Gauss extension of Example 19.2.7 by a residue variable (Exercise 19.5.6) |
| 3 | 2 | 0 | 1 | 1 to 3 | Gauss extension of Example 19.2.7 by a variable of irrational value (Exercise 19.5.6) |
| 4 | 1 | 0 | 3 | 3 to 4 | not constructed in this book |
| 4 | 1 | 1 | 2 | 2 to 4 | not constructed in this book |
| 4 | 1 | 2 | 1 | 1 to 4 | two residue variables over Example 19.2.7 (Exercise 19.5.6) |
| 4 | 2 | 0 | 2 | 2 to 4 | not constructed in this book |
| 4 | 2 | 1 | 1 | 1 to 4 | one residue variable and one of irrational value (Exercise 19.5.6) |
| 4 | 3 | 0 | 1 | 1 to 4 | two variables of rationally independent irrational values (Exercise 19.5.6) |

The rows of corank $1$ are all obtained from the corank one point by adding variables, and the flow of Example 19.2.7 extends to them by fixing the new variables (Exercise 19.5.6). For the rows of corank at least $2$ the book knows no example; constructing one amounts to finding a function field with two independent coordinates that are tame in the sense of Theorem 19.2.6 at the same time. The ranges for $\delta$ are only what the general bounds give, and we do not know which values occur.

We have shown that flows exist when one coordinate can be translated exactly inside the closure of $C(y)$, at a positive distance from $C$ that is not attained. Statement F asks for flows at every thick point of positive corank, and in general neither condition need hold: a coordinate at positive distance may not exist, and $K$ need not lie in the closure of $C(y)$. Section 19.3 describes this obstacle.
