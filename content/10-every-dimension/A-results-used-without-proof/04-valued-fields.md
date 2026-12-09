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

*Reference:* [Abh56, Theorem 1]. The inequality itself is proved in the text. *Used in:* Theorem 4.3.2; Sections 4.3 and 13.4.

**A.4.4 (local uniformization of Abhyankar valuations).** Let $K/k$ be a finitely generated field extension and $v$ an Abhyankar valuation of $K$, trivial on $k$, such that $\kappa_v/k$ is separable. For every finite set $Z \subseteq \mathcal O_v$ there is a model $X$ of $K/k$ such that the centre $x$ of $v$ on $X$ is a regular point and $Z \subseteq \mathcal O_{X,x}$.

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

Lean: the first statement is the named input `Singularity.Monomialization.KaplanskyUniqueness`, which Lean does not prove. The second is proved from it and A.4.14, which Lean proves, as `Singularity.Monomialization.KaplanskyUniqueness.exists_algHom`, through Corollary 4.6.5(c).

*Reference:* [Kap42, Theorem 5]. *Used in:* Theorem 5.2.4; Sections 4.6, 5.2 and 20.2.

**A.4.16 (Artin-Schreier defect extensions).** Let $(K, v)$ be a henselian field of characteristic $p$, with the unique extension $w$ of $v$ to an algebraic closure, and let $\operatorname{dist}$ be the distance of Section 4.7.

(a) If $K(\vartheta)/K$ is an Artin-Schreier defect extension, then $w(\vartheta - c) < 0$ for every $c \in K$, and $w(\vartheta - K)$ has no largest element.

(b) For such an extension, with $\delta = \operatorname{dist}(\vartheta, K)$, the following are equivalent: the extension is dependent; $p\delta \ne \delta$; there is $\eta$ with $\eta^p \in K$ such that $K(\eta)/K$ is immediate of degree $p$ and $w(\vartheta - \eta) > \delta$.

(c) Let $K(\eta)/K$ be immediate and purely inseparable of degree $p$, $\varepsilon = \operatorname{dist}(\eta, K)$, and $b \in K^\times$ with $(p - 1)v(b) + w(\eta) > p\varepsilon$. If $\vartheta$ is a root of $T^p - T - (\eta/b)^p$, then $K(\vartheta)/K$ is a dependent Artin-Schreier defect extension, $w(\vartheta) = w(\eta) - v(b)$, $\operatorname{dist}(\vartheta, K) = \varepsilon - v(b)$, and $w(\vartheta - \eta/b) > \operatorname{dist}(\vartheta, K)$.

*Reference:* [Kuh10b, Corollary 2.30 and Propositions 4.2 and 4.3]. Example 4.7.7 follows [Kuh10b, Example 4.19], the tower in Section 16.1 is that of the same example, and the notion of a dependent extension used in Section 16.2 is that of [Kuh10b, Section 4]. *Used in:* Theorem 4.7.3; Section 4.7.

**A.4.17 (the generalized stability theorem).** Let $F$ be a defectless valued field and $K/F$ a finitely generated extension, with an absolute value extending that of $F$, without transcendence defect:
$$\operatorname{trdeg}_FK = \dim_{\mathbb Q}\bigl((|K^\times|/|F^\times|) \otimes \mathbb Q\bigr) + \operatorname{trdeg}_{\kappa_F}\kappa_K.$$
Then $K$ is defectless.

*Reference:* [Kuh10, Theorem 1.1]. *Used in:* Theorem 13.4.3; Sections 2.3, 13.4, 16.1, 18.4, 24.6 and 25.1.

**A.4.18 (reduction to rank one).** Let $k$ be a field and $n \ge 0$. If every valuation ring of rank one over $k$ of every function field over $k$ of transcendence degree at most $n$ has local uniformization, then so does every valuation ring over $k$ of every such function field. The same holds with local uniformization replaced by local uniformization with monomial data, in the hypothesis and in the conclusion.

*Reference:* [NS14, Theorems 1.1 and 1.2]. The text sketches the proof, following [NS14, Corollaries 2.14 and 2.17 and Sections 3.1 and 3.2], with local blowups as in [NS14, Definitions 2.8 and 2.20]. These numbers are those of the first arXiv version, arXiv:1204.4751v1; the published version numbers the two corollaries differently. *Used in:* Theorem 13.5.2; Sections 1.5, 13.5, 17.5, 22.2, 24.6 and 24.7.
