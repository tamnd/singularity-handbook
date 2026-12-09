---
title: Valuations and valued fields
nodes: [SG0V10A408, SG0V10A40E]
sources: [ZS2, Abh56, KK05, Cut20, EP, Ser79, Kap42, Kru32, Kuh10, Kuh10b, NS14]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Valuations and valued fields

Notation is that of Chapter 4: $(K, v)$ is a valued field with valuation ring $\mathcal O_v$, value group $\Gamma_v$ and residue field $\kappa_v$, and $e$ and $f$ are the ramification index and residue degree of an extension. The section starts with the Zariski-Riemann space, continues with the extension theory of valuations and Kaplansky's theory of immediate extensions, and ends with the theorems of Kuhlmann and of Novacoski and Spivakovsky.

**A.4.1 (the Zariski-Riemann space as a limit).** Let $K/k$ be a function field. The proper models of $K/k$, ordered by domination, form a directed system, and sending a valuation to its family of centres is a homeomorphism from $\operatorname{ZR}(K/k)$ onto the inverse limit $\varprojlim_X X$ of the underlying topological spaces.

*Reference:* [ZS2, Chapter VI, Section 17]. The text sketches the proof. *Used in:* Proposition 4.2.5; Section 4.2.

**A.4.2 (Tychonoff's theorem).** A product of compact topological spaces is compact.

*Reference:* a result of point-set topology, among the prerequisites. *Used in:* Theorem 4.2.6 and Lemma 7.4.2; Sections 2.2, 4.2 and 7.4.

**A.4.3 (the equality case of Abhyankar's inequality).** Let $(R, \mathfrak m)$ be a Noetherian local domain and $v$ a valuation of its fraction field that dominates $R$. If $\operatorname{rr}(v) + \operatorname{trdeg}_{R/\mathfrak m}\kappa_v = \dim R$, then $\Gamma_v \cong \mathbb Z^{\operatorname{rr}(v)}$ and $\kappa_v$ is finitely generated over $R/\mathfrak m$.

Lean: proved, as `Singularity.Monomialization.abhyankarLocalEquality`, which proves the statement `Singularity.Monomialization.AbhyankarLocalEquality` (Theorem 4.3.2).

*Reference:* [Abh56, Theorem 1]. The inequality itself is proved in the text. *Used in:* Theorem 4.3.2; Sections 4.3 and 13.4.

**A.4.4 (local uniformization of Abhyankar valuations).** Let $K/k$ be a finitely generated field extension and $v$ an Abhyankar valuation of $K$, trivial on $k$, such that $\kappa_v/k$ is separable. For every finite set $Z \subseteq \mathcal O_v$ there is a model $X$ of $K/k$ such that the centre $x$ of $v$ on $X$ is a regular point and $Z \subseteq \mathcal O_{X,x}$.

Lean: proved, as Theorem 4.3.3, `Singularity.localUniformization_abhyankar_holds`.

*Reference:* [KK05, Theorem 1.1]. Cutkosky removes the separability hypothesis [Cut20, Theorem 1.3]; Sections 4.3, 17.6 and 24.6 mention this and do not use it. *Used in:* Theorem 4.3.3; Sections 1.5, 1.6, 2.3, 4.3, 13.4, 17.6 and 24.6.

**A.4.5 (the fundamental inequality).** Let $(K, v)$ be a valued field and $L/K$ a finite extension. Then $v$ has finitely many extensions $w_1, \dots, w_g$ to $L$, and $\sum_{i=1}^g e(w_i/v)f(w_i/v) \le [L : K]$. Equality holds if $v$ is discrete of rank one and the integral closure of $\mathcal O_v$ in $L$ is a finite $\mathcal O_v$-module, which is the case when $v$ is discrete of rank one and $L/K$ is separable.

*Reference:* [EP, Theorem 3.3.4]; for the case of equality, [Ser79, Chapter I, Section 4, Propositions 8 and 10]. *Used in:* Theorem 4.4.3; Sections 4.4, 4.7, 5.1, 5.2, 15.1, 17.1, 17.2, 17.6, 18.3, 19.1, 19.2, 19.3 and 22.3.

**A.4.6 (complete discretely valued fields).** Let $K$ be complete for a discrete valuation $v$ and $L/K$ a finite separable extension. Then $v$ has exactly one extension to $L$, and $L$ is complete and discretely valued.

*Reference:* [Ser79, Chapter II, Section 2, Proposition 3]. *Used in:* Section 4.4.

**A.4.7 (extension of valuations).** Every valuation of a field $K$ extends to every field extension of $K$.

*Reference:* [EP, Theorem 3.1.2]. *Used in:* Section 13.3.

**A.4.8 (the conjugation theorem).** Let $L/K$ be a normal algebraic extension and $v$ a valuation of $K$. Any two extensions of $v$ to $L$ are conjugate: if $w$ and $w'$ extend $v$, there is $\sigma \in \operatorname{Aut}(L/K)$ with $w' = w \circ \sigma$.

Node: SG0V10A408 · Lean: `Singularity.Charts.exists_algEquiv_eq_comap`

Lean: `Singularity.Charts.exists_algEquiv_eq_comap`, through the separable closure of $K$ in $L$: the Galois case is transitivity of the Galois group on the primes of the integral closure over the centre (`Singularity.Charts.Conjugation.exists_eq_comap_of_isGalois`), and over the purely inseparable top a valuation has only one extension (`Singularity.Charts.Conjugation.eq_of_comap_eq_of_isPurelyInseparable`).

*Reference:* [EP, Theorem 3.2.15]. *Used in:* Sections 5.2, 13.3 and 20.2.

**A.4.9 (Hensel's lemma).** A valued field $(K, v)$ is henselian, that is, $v$ has exactly one extension to every algebraic extension of $K$, if and only if $\mathcal O_v$ satisfies Hensel's lemma: for every monic $F \in \mathcal O_v[T]$ and every simple root $\alpha \in \kappa_v$ of the reduction $\bar F$ there is $a \in \mathcal O_v$ with $F(a) = 0$ and residue $\alpha$.

*Reference:* [EP, Theorem 4.1.3]. *Used in:* Definition 4.5.1; Sections 4.5, 4.7, 5.4, 13.3, 13.4, 16.1, 19.3 and 20.2.

**A.4.10 (complete fields of rank one).** A field that is complete for a valuation of rank one, or equivalently for a nontrivial non-archimedean absolute value, satisfies Hensel's lemma, and so is henselian.

*Reference:* [EP, Theorem 1.3.1]. *Used in:* Section 19.3.

**A.4.11 (henselization).** Every valued field $(K, v)$ has a henselization $(K^h, v^h)$: it is henselian, $K^h/K$ is separable algebraic and immediate, and for every henselian extension $(F, u)$ of $(K, v)$ there is exactly one $K$-embedding $K^h \to F$ under which $u$ restricts to $v^h$.

*Reference:* [EP, Section 5.2]. *Used in:* Definition 4.5.1 and Proposition 14.1.4, item (H11); Section 4.5, and henselizations throughout Chapters 4, 13 to 17 and 20. The facts (H1) to (H10) of Proposition 13.3.2 and Proposition 14.1.4 are proved in the text from it.

**A.4.12 (ramification theory).** Let $(K, v)$ be henselian with residue characteristic exponent $p$, $L/K$ a finite Galois extension with group $G$, $w$ the extension of $v$ to $L$, and $G^T \supseteq G^V$ the inertia and ramification groups with fixed fields $K^T \subseteq K^V$.

(a) $G^T$ is normal in $G$, $\kappa_w/\kappa_v$ is normal, and $G/G^T \cong \operatorname{Aut}(\kappa_w/\kappa_v)$.

(b) $G^V$ is normal in $G$ and is the unique Sylow $p$-subgroup of $G^T$, and $G^T/G^V \cong \operatorname{Hom}(\Gamma_w/\Gamma_v, \kappa_w^\times)$, an abelian group of order prime to $p$.

(c) $K^T/K$ is unramified, with residue field the separable closure $\kappa_v^{\mathrm{sep}}$ of $\kappa_v$ in $\kappa_w$ and value group $\Gamma_v$.

(d) $K^V/K^T$ has residue field $\kappa_v^{\mathrm{sep}}$, its value group $\Gamma_{K^V}$ satisfies that $\Gamma_{K^V}/\Gamma_v$ is the prime to $p$ part of $\Gamma_w/\Gamma_v$, and $[K^V : K^T] = (\Gamma_{K^V} : \Gamma_v)$.

(e) $[L : K^V] = \lvert G^V\rvert$ is a power of $p$, $\Gamma_w/\Gamma_{K^V}$ is a $p$-group, and $\kappa_w/\kappa_v^{\mathrm{sep}}$ is purely inseparable.

*Reference:* [EP, Theorems 5.2.7, 5.2.9 and 5.3.3]. *Used in:* Theorem 4.5.3 and Proposition 14.1.4, item (H11); Sections 4.5, 14.1 and 19.3.

**A.4.13 (pseudo-Cauchy sequences of algebraic type).** Let $(a_\rho)$ be a pseudo-Cauchy sequence of algebraic type in $(K, v)$ without a limit in $K$, let $q \in K[T]$ have least degree among the polynomials with $v(q(a_\rho))$ eventually strictly increasing, and let $a$ be a root of $q$ in an algebraic closure of $K$. Then $v$ extends to a valuation $w$ of $K(a)$ such that $(K(a), w)/(K, v)$ is immediate and $a$ is a limit of $(a_\rho)$.

*Reference:* [Kap42, Theorem 3]. Parts (a) to (c) of Theorem 4.6.4, which come from [Kap42, Theorems 1 and 2] and [Kap42, Lemmas 5 and 8], are proved in the text, and so is Corollary 4.6.5, attributed to [Kap42, Theorem 4], apart from A.4.14. *Used in:* Theorem 4.6.4(d); Section 4.6, and through Corollary 4.6.5 wherever maximal immediate extensions occur.

**A.4.14 (Krull's bound for immediate extensions).** For every valued field $(K, v)$ there is a cardinal $\Theta$ such that every immediate extension of $(K, v)$ has cardinality at most $\Theta$.

Node: SG0V10A40E · Lean: `Singularity.Monomialization.exists_forall_isImmediate_mk_le`

Lean: proved, in a stronger form, with one cardinal for every valuation on $K$: an element of an immediate extension $L$ is determined by its transfinite sequence of leading approximations (`Singularity.Monomialization.krullSeq`, from `Singularity.Monomialization.leadApprox` and `Singularity.Monomialization.krullRep`), which gives an injection of $L$ into the functions from a well order of cardinality the successor of $\lvert K\rvert + 1$ to $K \cup \{\infty\}$ (`Singularity.Monomialization.krullSeq_injective`).

*Reference:* [Kru32]. *Used in:* Corollary 4.6.5(c), the existence of maximal immediate extensions; Section 4.6, and through it Sections 5.1, 5.2, 13.1, 14.1 and 20.2.

**A.4.15 (Kaplansky's uniqueness theorem).** Let $(E, v)$ be a valued field of characteristic $p$ that satisfies hypothesis A (Definition 5.2.1): $\Gamma_v$ is $p$-divisible, and every equation $X^{p^n} + b_{n-1}X^{p^{n-1}} + \cdots + b_0X + b = 0$ with coefficients in $\kappa_v$ has a root in $\kappa_v$. Then any two maximal immediate extensions of $E$ are isomorphic over $E$ as valued fields, and every immediate extension of $E$ embeds over $E$, as a valued field, into every maximal immediate extension of $E$.

Lean: the first statement is stated as `Singularity.Monomialization.KaplanskyUniqueness` and proved as `Singularity.Monomialization.kaplanskyUniqueness`, by Zorn's lemma. Claims 1 to 3 of the proof below are proved: Claim 1 is `Singularity.Monomialization.exists_eventually_dominant_hasseDeriv`, Claim 2 is `Singularity.Kaplansky.IsPseudoCauchy.valuation_aeval_eq_evalVal` with `Singularity.Monomialization.valuation_aeval_sub_aeval_lt`, Claim 3(a) is `Singularity.Monomialization.exists_dominant_pow` and Claim 3(b) is `Singularity.Monomialization.exists_valuation_aeval_lt`. The second is proved from it and A.4.14, which Lean proves, as `Singularity.Monomialization.exists_algHom_of_isImmediate`, through Corollary 4.6.5(c).

*Reference:* [Kap42, Theorem 5]. *Used in:* Theorem 5.2.4; Sections 4.6, 5.2 and 20.2.

*Proof.* The proof uses only Section 4.6 (Definitions 4.6.1 to 4.6.3, Theorem 4.6.4 and Corollary 4.6.5) and Definition 5.2.1. Steps 1 to 4 at the end prove the first statement, and Step 5 derives the second. We use part (d) of Theorem 4.6.4 only through Claim 2 below, which we prove, so A.4.13 is not needed either. Notation is additive, as in Section 4.6: $\gamma_\rho = v(a_{\rho+1} - a_\rho)$, a limit $b$ has $w(b - a_\rho) = \gamma_\rho$ for all large $\rho$, and facts (i), (ii) and (iii) after Definition 4.6.1 are used freely. The Hasse derivatives $q_{[i]}$ are those of Section 4.6. We use two identities for them: the Taylor formula $f(b + y) = \sum_i f_{[i]}(b)y^i$, and the composition rule $(f_{[a]})_{[c]} = \binom{a + c}{a}f_{[a + c]}$.

*The idea.* The two maximal immediate extensions $M_1$ and $M_2$ are matched piece by piece, and Zorn's lemma gives a largest matched pair of subfields $K_1 \cong K_2$. If $K_1 \ne M_1$, an element of $M_1 \setminus K_1$ is a limit of a pseudo-Cauchy sequence in $K_1$ with no limit in $K_1$. For a sequence of transcendental type, Theorem 4.6.4(c) extends the matching to one more element. For a sequence of algebraic type with minimal polynomial $q$ (Theorem 4.6.4(d)), we need a root of $q$ in $M_1$, and one of the transported polynomial in $M_2$, that is a limit of the sequence. This is where hypothesis A enters. Starting from any limit $b$, we improve $b$ by a correction $y$ so small that $b + y$ is still a limit, and so that $q(b + y)$ is smaller than $q(b)$. In the Taylor expansion of $q$ around $b$, only terms whose index is a power of $p$ can dominate (Claim 4). Hypothesis A then makes the leading part of $q(b + y)$ an additive equation over the residue field, of the form in Definition 5.2.1, and it has a root. Transfinite repetition inside the maximal field reaches a root of $q$ (Claim 5).

Throughout Claims 1 to 5, $(K, v)$ is a valued field of characteristic $p$, $(a_\rho)_{\rho < \lambda}$ is a pseudo-Cauchy sequence in $K$, and $(L, w)$ is an extension of $(K, v)$.

*Claim 1 (the dominant term).* Let $f \in K[T]$ have degree at least $1$, and suppose that for each $i \ge 1$ with $f_{[i]} \ne 0$ the value $v(f_{[i]}(a_\rho))$ is eventually constant, equal to $\beta_i$. Let $S = \{i \ge 1 : f_{[i]} \ne 0\}$. There are $\rho_0 < \lambda$ and $h \in S$ such that for all $\rho \ge \rho_0$ we have $v(f_{[i]}(a_\rho)) = \beta_i$ for $i \in S$, and
$$\beta_h + h\gamma_\rho < \beta_i + i\gamma_\rho \qquad \text{for all } i \in S,\ i \ne h.$$
For such $\rho$ put $E_\rho = \beta_h + h\gamma_\rho$. Then $(E_\rho)_{\rho \ge \rho_0}$ is strictly increasing, and every $b \in L$ with $w(b - a_\rho) = \gamma_\rho$ satisfies $w(f(b) - f(a_\rho)) = E_\rho$.

*Proof of the claim.* The set $S$ is finite and contains $\deg f$. For $i \ne j$ in $S$ the element $(\beta_i - \beta_j) + (i - j)\gamma_\rho$ of $\Gamma_v$ is strictly monotone in $\rho$, because $(\gamma_\rho)$ is strictly increasing and $\Gamma_v$ is torsion free. So it is zero for at most one $\rho$, and from some index on its sign does not change. Take $\rho_0$ beyond these finitely many indices and beyond the indices from which the values $v(f_{[i]}(a_\rho))$, $i \in S$, are constant. Then for $\rho \ge \rho_0$ the terms $\beta_i + i\gamma_\rho$, $i \in S$, are pairwise distinct and their order does not depend on $\rho$. Let $h$ be the index of the smallest. Since $h \ge 1$, $E_\rho$ is strictly increasing. Finally, $f(b) - f(a_\rho) = \sum_{i \in S}f_{[i]}(a_\rho)(b - a_\rho)^i$, and the $i$-th term has value $\beta_i + i\gamma_\rho$. The smallest value is attained only by the term of index $h$, so the sum has value $E_\rho$. $\square$

From now on the sequence $(a_\rho)$ is of algebraic type and has no limit in $K$. Let $q \in K[T]$ be monic of least degree $d$ among the polynomials for which $v(q(a_\rho))$ is eventually strictly increasing. By Theorem 4.6.4(b) and the choice of $q$, every nonzero $g \in K[T]$ with $\deg g < d$ has an eventually constant value $v(g(a_\rho))$, which we call $c_g$. In particular Claim 1 applies to $q$ and to every such $g$ of positive degree, since all their Hasse derivatives of order at least $1$ have degree less than $d$. Let $S_q = \{i \ge 1 : q_{[i]} \ne 0\}$ and $\beta_i = c_{q_{[i]}}$ for $i \in S_q$. Note that $d \in S_q$ and $\beta_d = 0$. Let $Z$ be the set of limits of $(a_\rho)$ in $L$.

*Claim 2 (polynomials of smaller degree).* Let $g \in K[T]$ be nonzero with $\deg g < d$. For all $b, b' \in Z$ we have $w(g(b)) = c_g$ and $w(g(b) - g(b')) > c_g$. In particular $w(q_{[i]}(b)) = \beta_i$ for $b \in Z$ and $i \in S_q$. If also $\deg g \ge 1$ and $E^g_\rho$ is the sequence of Claim 1 for $g$, then $E^g_\rho > c_g$ for all large $\rho$.

*Proof of the claim.* If $g$ is constant, then $g(b) - g(b') = 0$ and both statements are clear. Otherwise apply Claim 1 to $g$. For $\rho_0 \le \rho < \sigma$ fact (i) gives $v(a_\sigma - a_\rho) = \gamma_\rho$, so $v(g(a_\sigma) - g(a_\rho)) = E^g_\rho$. For $\rho$ so large that $v(g(a_\rho)) = v(g(a_\sigma)) = c_g$ this gives $E^g_\rho \ge c_g$. Since $E^g$ is strictly increasing, $E^g_\rho > c_g$ for all large $\rho$. Now let $b \in Z$. By fact (ii), $w(b - a_\rho) = \gamma_\rho$ for every $\rho$, so $w(g(b) - g(a_\rho)) = E^g_\rho > c_g = v(g(a_\rho))$ for $\rho$ large, and therefore $w(g(b)) = c_g$. For $b, b' \in Z$, $g(b) - g(b') = (g(b) - g(a_\rho)) - (g(b') - g(a_\rho))$ has value at least $E^g_\rho > c_g$. $\square$

As a consequence, for $b \in Z$ the valuation $w$ on $K(b)$ is determined when $b$ is a root of $q$. Then $q$ is irreducible (Theorem 4.6.4, the remark after it), every element of $K(b)$ is $g(b)$ for a unique $g$ with $\deg g < d$, and $w(g(b)) = c_g$ by Claim 2. This is the uniqueness half of Theorem 4.6.4(d).

*Claim 3 (the dominant index of $q$).* Let $h$, $\rho_0$ and $E_\rho$ be as in Claim 1 for $f = q$.

(a) $h$ is a power of $p$.

(b) If $b \in Z$ and $q(b) \ne 0$, then $w(q(b)) > E_\rho$ for every $\rho \ge \rho_0$.

*Proof of the claim.* (a) Suppose not, and write $h = p^em$ with $m > 1$ and $p \nmid m$. Let $g = q_{[p^e]}$. By the composition rule, $g_{[h - p^e]} = \binom{h}{p^e}q_{[h]}$, and $\binom{h}{p^e} \equiv m \not\equiv 0 \pmod p$ by Lucas' theorem. So $g_{[h - p^e]} \ne 0$, hence $g \ne 0$ and $p^e \in S_q$. Also $\deg g \le d - p^e < d$ and $\deg g \ge h - p^e \ge 1$. The nonzero integer $\binom{h}{p^e}$ has value $0$, so the eventual value of $v(g_{[h - p^e]}(a_\rho))$ is $\beta_h$. By Claim 1 for $g$, $E^g_\rho$ is the smallest of the values of the terms of $g$, so $E^g_\rho \le \beta_h + (h - p^e)\gamma_\rho$. By Claim 2, $E^g_\rho > c_g = \beta_{p^e}$ for large $\rho$. Together, $\beta_{p^e} + p^e\gamma_\rho < \beta_h + h\gamma_\rho$ for large $\rho$, which contradicts the choice of $h$ in Claim 1, since $p^e \in S_q$ and $p^e \ne h$.

(b) Suppose $w(q(b)) \le E_{\rho_1}$ for some $\rho_1 \ge \rho_0$. For $\sigma > \rho_1$, Claim 1 with $w(b - a_\sigma) = \gamma_\sigma$ gives $w(q(b) - q(a_\sigma)) = E_\sigma > E_{\rho_1} \ge w(q(b))$, so $v(q(a_\sigma)) = w(q(b))$. Then $v(q(a_\sigma))$ is eventually constant, which contradicts the choice of $q$. $\square$

*Claim 4 (one step; the estimate within the breadth).* Assume that $(L, w)$ satisfies hypothesis A. Let $b \in Z$ with $q(b) \ne 0$, and put $\delta = w(q(b))$. Let $P = \{k \ge 0 : p^k \in S_q\}$, which is not empty by Claim 3(a). For $k \in P$ let $\varepsilon_k \in \Gamma_w$ be the element with $p^k\varepsilon_k = \delta - \beta_{p^k}$. It exists because $\Gamma_w$ is $p$-divisible, and it is unique because $\Gamma_w$ is torsion free. Let $\varepsilon = \max_{k \in P}\varepsilon_k$. Then:

(i) $\varepsilon > \gamma_\rho$ for every $\rho$.

(ii) $\beta_i + i\varepsilon \ge \delta$ for every $i \in S_q$. Equality holds only if $i$ is a power of $p$, and it does hold for $i = p^k$ whenever $\varepsilon_k = \varepsilon$.

(iii) For every $u \in L$ with $w(u) \ge \varepsilon$, $b + u \in Z$ and $w(q(b + u) - q(b)) \ge \delta$.

(iv) There is $y \in L$ with $w(y) = \varepsilon$ and $w(q(b + y)) > \delta$. By (iii), $b + y \in Z$.

Note that $\varepsilon$ depends only on $\delta$, and that it is a strictly increasing function $\varepsilon(\delta)$ of $\delta$.

*Proof of the claim.* (i) Let $\rho \ge \rho_0$. By Claim 3, $h = p^k$ with $k \in P$, and $\beta_h + h\gamma_\rho = E_\rho < \delta$. So $h\gamma_\rho < \delta - \beta_h = h\varepsilon_k$, hence $\gamma_\rho < \varepsilon_k \le \varepsilon$. For $\rho < \rho_0$ we have $\gamma_\rho < \gamma_{\rho_0}$.

(ii) For $i = p^k$ with $k \in P$ we have $\beta_i + i\varepsilon \ge \beta_i + i\varepsilon_k = \delta$, with equality exactly when $\varepsilon_k = \varepsilon$. Now let $i \in S_q$ not be a power of $p$, and write $i = p^em$ with $m > 1$ and $p \nmid m$. We show $\beta_i + i\varepsilon > \delta$. This is the delicate estimate.

As in the proof of Claim 3(a), $g = q_{[p^e]}$ is nonzero with $\deg g < d$, $p^e \in S_q$, $c_g = \beta_{p^e}$, and $g_{[i - p^e]} = \binom{i}{p^e}q_{[i]}$ with $\binom{i}{p^e}$ of value $0$. Choose $c \in L$ with $w(c) = \varepsilon$. For $t \in \mathcal O_w$ the element $ct$ has value at least $\varepsilon$, which exceeds every $\gamma_\rho$ by (i). So $b + ct \in Z$ by fact (iii), and Claim 2 gives
$$w\bigl(g(b + ct) - g(b)\bigr) > \beta_{p^e}. \tag{1}$$
By the Taylor formula, $g(b + ct) - g(b) = G(t)$ with $G(T) = \sum_{j \ge 1}e_jT^j$ and $e_j = g_{[j]}(b)c^j \in L$. Let $\mu = \min_jw(e_j)$, attained at $j_1$. By Claim 2, the coefficient of index $j_0 = i - p^e$ has value $w(e_{j_0}) = \beta_i + (i - p^e)\varepsilon$, so $\mu \le \beta_i + (i - p^e)\varepsilon$.

We claim that $w(G(t)) = \mu$ for some $t \in \mathcal O_w$. The residue field $\kappa_w$ is infinite. Indeed, by hypothesis A with $n = 1$, every equation $X^p - X + b = 0$ has a root, so $x \mapsto x^p - x$ maps $\kappa_w$ onto itself. It also sends $0$ and $1$ to $0$, which is impossible for a map of a finite set onto itself. The polynomial $G/e_{j_1}$ has coefficients in $\mathcal O_w$, and its reduction $\bar G \in \kappa_w[T]$ is nonzero, since its coefficient of index $j_1$ is $1$. So $\bar G$ has finitely many roots. Choose $\bar t \in \kappa_w$ that is not a root, and lift it to $t \in \mathcal O_w$. Then the residue of $G(t)/e_{j_1}$ is $\bar G(\bar t) \ne 0$, so $w(G(t)) = w(e_{j_1}) = \mu$.

With (1) this gives $\beta_{p^e} < \mu \le \beta_i + (i - p^e)\varepsilon$, so $\beta_i + i\varepsilon > \beta_{p^e} + p^e\varepsilon$. Since $e \in P$, $p^e\varepsilon \ge p^e\varepsilon_e = \delta - \beta_{p^e}$. So $\beta_i + i\varepsilon > \delta$.

(iii) By (i) and fact (iii), $b + u \in Z$. By the Taylor formula, $q(b + u) - q(b) = \sum_{i \in S_q}q_{[i]}(b)u^i$. By Claim 2 and (ii), the $i$-th term has value $\beta_i + iw(u) \ge \beta_i + i\varepsilon \ge \delta$.

(iv) Let $I = \{i \in S_q : \beta_i + i\varepsilon = \delta\}$. By (ii), $I$ is not empty and consists of powers of $p$. Let $p^n$ be its largest element. Choose $c \in L$ with $w(c) = \varepsilon$, and put $\Lambda = q_{[p^n]}(b)c^{p^n}$, of value $\delta$. For $u \in \mathcal O_w$, the Taylor formula gives
$$\frac{q(b + cu)}{\Lambda} = b_* + \sum_{p^k \in I}b_ku^{p^k} + R(u),$$
where $b_* = q(b)/\Lambda$, $b_k = q_{[p^k]}(b)c^{p^k}/\Lambda$, and $R(u) = \sum_{i \in S_q \setminus I}\bigl(q_{[i]}(b)c^i/\Lambda\bigr)u^i$. By Claim 2, $b_*$ and the $b_k$ have value $0$, and $b_n = 1$. By (ii), every coefficient of $R$ has positive value, so $w(R(u)) > 0$. Pass to residues. If $n = 0$, the residue equation is $\bar u + \bar b_* = 0$, with the root $\bar u = -\bar b_*$. If $n \ge 1$, it is
$$\bar u^{p^n} + \sum_{k < n}\bar b'_k\bar u^{p^k} + \bar b_* = 0,$$
with $\bar b'_k = \bar b_k$ when $p^k \in I$ and $\bar b'_k = 0$ otherwise. By hypothesis A it has a root $\bar u \in \kappa_w$. Lift $\bar u$ to $u \in \mathcal O_w$. Then $q(b + cu)/\Lambda$ has residue $0$, that is, $w(q(b + cu)) > \delta$. Since $\bar b_* \ne 0$, we have $\bar u \ne 0$, so $w(u) = 0$. Put $y = cu$. $\square$

*Claim 5 (a root in a maximal field).* Assume that $(L, w)$ is maximal and satisfies hypothesis A. Then $q$ has a root in $L$ that is a limit of $(a_\rho)$.

*Proof of the claim.* By Corollary 4.6.5(a), $Z$ is not empty. For $b \in Z$ write $\delta(b) = w(q(b))$, with $\delta(b) = \infty$ when $q(b) = 0$. Call a subset $C \subseteq Z$ *good* if $\delta$ is injective on $C$ and, for $b, b' \in C$ with $\delta(b) < \delta(b')$, we have $w(b' - b) = \varepsilon(\delta(b))$, with $\varepsilon$ as in Claim 4. These conditions concern pairs of elements, so the union of a chain of good sets is good. By Zorn's lemma there is a maximal good set $C$. We order $C$ by $\delta$; this is a total order.

The set $C$ is not empty, because $\{b\}$ is good for any $b \in Z$.

Suppose $C$ has a largest element $b$ with $q(b) \ne 0$. Claim 4(iv) gives $b' = b + y \in Z$ with $w(b' - b) = \varepsilon(\delta(b))$ and $\delta(b') > \delta(b)$. For $b'' \in C$ with $b'' \ne b$ we have $\delta(b'') < \delta(b)$, so $\varepsilon(\delta(b'')) < \varepsilon(\delta(b))$. Hence $w(b' - b'') = w\bigl((b' - b) + (b - b'')\bigr) = \varepsilon(\delta(b''))$. So $C \cup \{b'\}$ is good and strictly larger than $C$, a contradiction.

Suppose $C$ has no largest element. Take a well-ordered cofinal subset $(b_\xi)_{\xi < \mu}$ of $C$ without a largest element (Section 4.6), and write $\delta_\xi = \delta(b_\xi)$ and $\varepsilon_\xi = \varepsilon(\delta_\xi)$. For $\xi < \eta < \zeta$ we have $w(b_\eta - b_\xi) = \varepsilon_\xi < \varepsilon_\eta = w(b_\zeta - b_\eta)$. So $(b_\xi)$ is pseudo-Cauchy in $L$, and since $L$ is maximal it has a limit $b^* \in L$ (Corollary 4.6.5(a)). By fact (ii), $w(b^* - b_\xi) = \varepsilon_\xi$ for every $\xi$. This exceeds every $\gamma_\rho$ by Claim 4(i), so $b^* \in Z$ by fact (iii). By Claim 4(iii), applied to $b_{\xi + 1}$ and $u = b^* - b_{\xi + 1}$, we get $\delta(b^*) \ge \delta_{\xi + 1} > \delta_\xi$ for every $\xi$. So $\delta(b^*) > \delta(b)$ for every $b \in C$, by cofinality. For $b \in C$ choose $\eta$ with $\delta_\eta > \delta(b)$. Then $w(b^* - b) = w\bigl((b^* - b_\eta) + (b_\eta - b)\bigr) = \varepsilon(\delta(b))$, since $w(b^* - b_\eta) = \varepsilon_\eta > \varepsilon(\delta(b)) = w(b_\eta - b)$. So $C \cup \{b^*\}$ is good and strictly larger than $C$, a contradiction.

So $C$ has a largest element $b$, and $q(b) = 0$. $\square$

Now we prove A.4.15 from the claims.

*Step 1: hypothesis A along immediate extensions.* Hypothesis A is a condition on the value group and on the residue field alone. If $(F, u)/(E, v)$ is immediate, then $\Gamma_v \to \Gamma_u$ and $\kappa_v \to \kappa_u$ are isomorphisms, so $(F, u)$ satisfies hypothesis A. The same holds for every intermediate field of an immediate extension, since its value group and residue field lie between those of $E$ and $F$. It also holds for a field isomorphic, as a valued field, to one that satisfies hypothesis A.

*Step 2: matched subfields.* Let $(M_1, w_1)$ and $(M_2, w_2)$ be maximal immediate extensions of $(E, v)$. Consider the triples $(K_1, K_2, \sigma)$, where $E \subseteq K_j \subseteq M_j$ are intermediate fields and $\sigma : K_1 \to K_2$ is an isomorphism over $E$ with $w_2 \circ \sigma = w_1$ on $K_1$, that is, $\sigma$ carries $\mathcal O_{w_1} \cap K_1$ onto $\mathcal O_{w_2} \cap K_2$. Order them by extension. The union of a chain is again such a triple, and $(E, E, \mathrm{id})$ is one. By Zorn's lemma there is a maximal triple $(K_1, K_2, \sigma)$.

*Step 3: $K_1 = M_1$.* Suppose not, and choose $x \in M_1 \setminus K_1$. The extension $M_1/K_1$ is immediate, since $\Gamma_v \subseteq \Gamma_{K_1} \subseteq \Gamma_{w_1} = \Gamma_v$ and similarly for the residue fields. By Theorem 4.6.4(a), $x$ is a limit of a pseudo-Cauchy sequence $(a_\rho)$ in $K_1$ without a limit in $K_1$. Since $\sigma$ preserves values, $(\sigma(a_\rho))$ is pseudo-Cauchy in $K_2$ without a limit in $K_2$, with the same $\gamma_\rho$, and for $f \in K_1[T]$ we have $v(f(a_\rho)) = v(f^\sigma(\sigma(a_\rho)))$, where $f^\sigma$ applies $\sigma$ to the coefficients. So the two sequences have the same type, and $q$ is a polynomial of least degree for $(a_\rho)$ exactly when $q^\sigma$ is one for $(\sigma(a_\rho))$.

If $(a_\rho)$ is of transcendental type, then $(\sigma(a_\rho))$ has a limit $x_2 \in M_2$ by Corollary 4.6.5(a). By Theorem 4.6.4(c), $T \mapsto x$ and $T \mapsto x_2$ are isomorphisms of valued fields $K_1(T) \to K_1(x)$ and $K_2(T) \to K_2(x_2)$. The isomorphism $K_1(T) \to K_2(T)$ induced by $\sigma$ carries the valuation of Theorem 4.6.4(c) for $(a_\rho)$ to a valuation that extends the valuation of $K_2$ and for which $T$ is a limit of $(\sigma(a_\rho))$, so by the uniqueness in Theorem 4.6.4(c) it carries it to the valuation for $(\sigma(a_\rho))$. Composing, $\sigma$ extends to an isomorphism of valued fields $K_1(x) \to K_2(x_2)$. This contradicts the maximality of the triple.

If $(a_\rho)$ is of algebraic type, let $q$ be monic of least degree for it. The fields $M_1$ and $M_2$ are maximal and satisfy hypothesis A by Step 1. By Claim 5, $q$ has a root $x_1 \in M_1$ that is a limit of $(a_\rho)$, and $q^\sigma$ has a root $x_2 \in M_2$ that is a limit of $(\sigma(a_\rho))$. The polynomial $q$ is irreducible of degree $d \ge 2$, since a root in $K_1$ would be a limit in $K_1$ by Claim 2. So $\sigma$ extends to a field isomorphism $K_1(x_1) \to K_2(x_2)$ with $x_1 \mapsto x_2$, which sends $g(x_1)$ to $g^\sigma(x_2)$ for $\deg g < d$. By Claim 2, $w_1(g(x_1)) = c_g = c_{g^\sigma} = w_2(g^\sigma(x_2))$, so this is an isomorphism of valued fields. This again contradicts maximality. Hence $K_1 = M_1$.

*Step 4: $K_2 = M_2$.* The field $K_2 = \sigma(M_1)$ is isomorphic to $M_1$ as a valued field, so it is maximal. The extension $M_2/K_2$ is immediate, as in Step 3. So $K_2 = M_2$, and $\sigma$ is an isomorphism of valued fields $M_1 \to M_2$ over $E$.

*Step 5: the embedding.* Let $(F, u)$ be an immediate extension of $(E, v)$ and $(M, w)$ a maximal immediate extension of $(E, v)$. By Corollary 4.6.5(c), $(F, u)$ has a maximal immediate extension $(M', w')$. It is immediate over $E$, so by Steps 2 to 4 it is isomorphic to $(M, w)$ over $E$. Restricting the isomorphism to $F$ gives the embedding. $\square$

*Remarks.* (1) Hypothesis A is used three times in Claim 4: the $p$-divisibility of the value group in the definition of $\varepsilon$, the equations with $n = 1$ in (ii), to make the residue field infinite, and the residue equations in (iv). (2) The estimate (ii) is what makes the residue equation additive: the indices that are not powers of $p$ lie strictly above $\delta$ at the radius $\varepsilon$. Its proof compares $q_{[i]}$ with $q_{[p^e]}$ by the composition rule and uses that $q_{[p^e]}$, of smaller degree, varies only by smaller amounts among the limits (Claim 2).

**A.4.16 (Artin-Schreier defect extensions).** Let $(K, v)$ be a henselian field of characteristic $p$, with the unique extension $w$ of $v$ to an algebraic closure, and let $\operatorname{dist}$ be the distance of Section 4.7.

(a) If $K(\vartheta)/K$ is an Artin-Schreier defect extension, then $w(\vartheta - c) < 0$ for every $c \in K$, and $w(\vartheta - K)$ has no largest element.

(b) For such an extension, with $\delta = \operatorname{dist}(\vartheta, K)$, the following are equivalent: the extension is dependent; $p\delta \ne \delta$; there is $\eta$ with $\eta^p \in K$ such that $K(\eta)/K$ is immediate of degree $p$ and $w(\vartheta - \eta) > \delta$.

(c) Let $K(\eta)/K$ be immediate and purely inseparable of degree $p$, $\varepsilon = \operatorname{dist}(\eta, K)$, and $b \in K^\times$ with $(p - 1)v(b) + w(\eta) > p\varepsilon$. If $\vartheta$ is a root of $T^p - T - (\eta/b)^p$, then $K(\vartheta)/K$ is a dependent Artin-Schreier defect extension, $w(\vartheta) = w(\eta) - v(b)$, $\operatorname{dist}(\vartheta, K) = \varepsilon - v(b)$, and $w(\vartheta - \eta/b) > \operatorname{dist}(\vartheta, K)$.

*Reference:* [Kuh10b, Corollary 2.30 and Propositions 4.2 and 4.3]. Example 4.7.7 follows [Kuh10b, Example 4.19], the tower in Section 16.1 is that of the same example, and the notion of a dependent extension used in Section 16.2 is that of [Kuh10b, Section 4]. *Used in:* Theorem 4.7.3; Section 4.7.

**A.4.17 (the generalized stability theorem).** Let $F$ be a defectless valued field and $K/F$ a finitely generated extension, with an absolute value extending that of $F$, without transcendence defect:
$$\operatorname{trdeg}_FK = \dim_{\mathbb Q}\bigl((|K^\times|/|F^\times|) \otimes \mathbb Q\bigr) + \operatorname{trdeg}_{\kappa_F}\kappa_K.$$
Then $K$ is defectless.

Lean: stated as `Singularity.Monomialization.GeneralizedStability`, which is not proved. No result of the book or of Lean uses it: the case that the book needs is Theorem 13.4.3, which is proved.

*Reference:* [Kuh10, Theorem 1.1]. *Used in:* no proof; it is quoted in the remark after Theorem 13.4.3 and in Sections 2.3 and 16.1.

**A.4.18 (reduction to rank one).** Let $k$ be a field and $n \ge 0$. If every valuation ring of rank one over $k$ of every function field over $k$ of transcendence degree at most $n$ has local uniformization, then so does every valuation ring over $k$ of every such function field. The same holds with local uniformization replaced by local uniformization with monomial data, in the hypothesis and in the conclusion.

*Reference:* [NS14, Theorems 1.1 and 1.2]. The text sketches the proof, following [NS14, Corollaries 2.14 and 2.17 and Sections 3.1 and 3.2], with local blowups as in [NS14, Definitions 2.8 and 2.20]. These numbers are those of the first arXiv version, arXiv:1204.4751v1; the published version numbers the two corollaries differently. *Used in:* Theorem 13.5.2; Sections 1.5, 13.5, 17.5, 22.2, 24.6 and 24.7.
