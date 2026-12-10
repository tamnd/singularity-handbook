---
title: Immediate extensions
nodes: [SG0V10040R, SG0V10040S, SG0V10040T, SG0V10040V, SG0V10040W, SG0V10040X]
sources: [Kap42, Kru32]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Immediate extensions

Let $(K, v)$ be henselian and $L/K$ an extension of prime degree $p$ with defect. Then $p = d\,e\,f$ with $d > 1$, so $d = p$ and $e = f = 1$: the extension is immediate. No value and no residue of an element of $L$ tells it apart from $K$. What does tell it apart is the way the elements of $K$ approximate an element of $L$. Kaplansky's pseudo-Cauchy sequences organize these approximations. Every element of an immediate extension is a limit of a pseudo-Cauchy sequence of the base that has no limit in the base, and conversely a pseudo-Cauchy sequence without a limit produces an immediate extension, transcendental or algebraic according to its type. This section develops that theory, characterizes the fields without proper immediate extensions, and computes the pseudo-Cauchy sequence of E3.

Throughout, $(K, v)$ is a valued field. For an element $a$ of an extension $(L, w)$ of $(K, v)$ we write $w(a - K) = \{w(a - c) : c \in K\}$.

### Pseudo-Cauchy sequences

In E3 the elements $a_m = \sum_{i=1}^mx^{-1/p^i}$ of the perfect hull $L$ of $k(x)$ approximate a root $\vartheta$ of $T^p - T - x^{-1}$ better and better: we compute below that $w(\vartheta - a_m) = -1/p^{m+1}$. The values increase, but they stay below $0$, so the $a_m$ do not converge to anything for the valuation topology. What survives is that each step $a_{m+1} - a_m$ is smaller than the previous one. The following definition keeps exactly this. It allows transfinite sequences, because a value group of rank at least $2$ can contain an increasing family that no sequence indexed by $\mathbb N$ exhausts.

**Definition 4.6.1 (pseudo-Cauchy sequence, limit).** Let $\lambda$ be a limit ordinal. A *pseudo-Cauchy sequence* in $(K, v)$ is a family $(a_\rho)_{\rho < \lambda}$ of elements of $K$ such that
$$v(a_\sigma - a_\rho) < v(a_\tau - a_\sigma) \qquad \text{for all } \rho < \sigma < \tau < \lambda.$$
We put $\gamma_\rho = v(a_{\rho + 1} - a_\rho)$. An element $a$ of an extension $(L, w)$ of $(K, v)$ is a *limit* of $(a_\rho)$ if $w(a - a_\rho) = \gamma_\rho$ for all large $\rho$, that is, for all $\rho$ with $\rho_0 \le \rho < \lambda$ for some $\rho_0 < \lambda$.

Node: SG0V10040R · Lean: `Singularity.Monomialization.IsPseudoCauchy`

Lean: `Singularity.Monomialization.IsPseudoCauchy` and `Singularity.Monomialization.IsPseudoLimit`.

Three facts are used constantly. (i) For $\rho < \sigma$ we have $v(a_\sigma - a_\rho) = \gamma_\rho$. This is the definition if $\sigma = \rho + 1$; otherwise $a_\sigma - a_\rho = (a_\sigma - a_{\rho + 1}) + (a_{\rho + 1} - a_\rho)$, and the first term has value larger than $\gamma_\rho$ by the defining inequality for $\rho < \rho + 1 < \sigma$. Applying the defining inequality to $\rho < \sigma < \sigma + 1$ then gives $\gamma_\rho < \gamma_\sigma$. So $(\gamma_\rho)$ is strictly increasing, it has no largest element, and the $a_\rho$ are pairwise distinct. (ii) If $a$ is a limit, then $w(a - a_\rho) = \gamma_\rho$ for every $\rho < \lambda$: for $\rho < \rho_0$ write $a - a_\rho = (a - a_{\rho_0}) + (a_{\rho_0} - a_\rho)$, a sum of two terms of values $\gamma_{\rho_0} > \gamma_\rho$. (iii) If $a$ is a limit and $b \in L$, then $b$ is a limit if and only if $w(a - b) > \gamma_\rho$ for all $\rho$. If $w(a - b) > \gamma_\rho$ for all $\rho$, then $b - a_\rho = (b - a) + (a - a_\rho)$ has value $\gamma_\rho$. Conversely, if $b$ is a limit, then $w(a - b) \ge \min\bigl(w(a - a_{\rho + 1}), w(b - a_{\rho + 1})\bigr) = \gamma_{\rho + 1} > \gamma_\rho$ for every $\rho$.

By (iii), limits are far from unique: if $\beta \in \Gamma_w$ exceeds every $\gamma_\rho$, a limit can be moved by any element of value $\beta$. So in a given extension $(L, w)$ a limit is unique exactly when the $\gamma_\rho$ are cofinal in $\Gamma_w$, as for Cauchy sequences of a valuation of rank one with $\gamma_\rho \to \infty$.

*Example.* The sequence $(a_m)_{m < \omega}$ above, with $a_0 = 0$, is pseudo-Cauchy in $L$ with the $x$-adic valuation. For $\rho < \sigma$ the element $a_\sigma - a_\rho = \sum_{\rho < i \le \sigma}x^{-1/p^i}$ is a sum of terms of distinct values, the least of which is $-1/p^{\rho + 1}$, so $v(a_\sigma - a_\rho) = -1/p^{\rho + 1}$, and this increases with $\rho$. So $\gamma_m = -1/p^{m+1}$, an increasing sequence of negative numbers with limit $0$. In the same way, the partial sums $\varphi_N = \sum_{i \le N}x^{i!}$ of the series $\varphi$ of Example 4.3.4 form a pseudo-Cauchy sequence in $k(x)$ with $\gamma_N = (N + 1)!$, and $\varphi \in k((x))$ is a limit. Every sequence $(a_n)_{n < \omega}$ for which $v(a_{n+1} - a_n)$ is strictly increasing is pseudo-Cauchy, by the computation just made.

*Non-example.* The sequence $a_n = n$ in $\mathbb Q$ with the $p$-adic valuation is not pseudo-Cauchy: $v(a_{n+1} - a_n) = v(1) = 0$ for every $n$. A Cauchy sequence need not be pseudo-Cauchy either: in $\mathbb Q$ with the $p$-adic valuation the sequence $0, p, 0, p^2, 0, p^3, \dots$ tends to $0$, but its consecutive differences have the values $1, 1, 2, 2, 3, 3, \dots$, which do not increase strictly.

### Algebraic and transcendental type

How does $v(q(a_\rho))$ behave for a polynomial $q$? The answer uses the *Hasse derivatives* $q_{[i]} \in K[T]$ of $q \in K[T]$, defined by the identity
$$q(T + H) = \sum_{i = 0}^nq_{[i]}(T)H^i \qquad \text{in } K[T, H],\ n = \deg q.$$
So $q_{[0]} = q$, and $q_{[n]}$ is the leading coefficient of $q$, a nonzero constant. In characteristic $0$, $q_{[i]} = q^{(i)}/i!$; in characteristic $p$ the $q_{[i]}$ replace the derivatives of order $i \ge p$, which vanish. If $b$ is a limit of $(a_\rho)$ in an extension, then
$$q(a_\rho) = \sum_{i=0}^nq_{[i]}(b)(a_\rho - b)^i,$$
and the $i$-th term has value $w(q_{[i]}(b)) + i\gamma_\rho$. The term of index $0$ does not depend on $\rho$, and the other terms grow with $\rho$ at different speeds. One of them wins, and this gives two kinds of behaviour.

**Definition 4.6.2 (algebraic and transcendental type).** A pseudo-Cauchy sequence $(a_\rho)_{\rho < \lambda}$ in $K$ is of *algebraic type* if there is $q \in K[T]$ such that $v(q(a_\rho))$ is eventually strictly increasing, that is, strictly increasing on $\{\rho : \rho_0 \le \rho < \lambda\}$ for some $\rho_0 < \lambda$. It is of *transcendental type* if for every nonzero $q \in K[T]$ the value $v(q(a_\rho))$ is eventually constant.

Node: SG0V10040S · Lean: `Singularity.Monomialization.IsAlgebraicType`

Lean: `Singularity.Monomialization.IsAlgebraicType` and `Singularity.Monomialization.IsTranscendentalType`.

By Theorem 4.6.4(b) below, every pseudo-Cauchy sequence is of exactly one of the two types.

*Example.* Let $(a_m)$ be the E3 sequence and $q = T^p - T - x^{-1}$. Example 4.6.6 shows that $q(a_m) = -x^{-1/p^m}$ for $m \ge 1$, of value $-1/p^m$, strictly increasing. So $(a_m)$ is of algebraic type. More simply, a pseudo-Cauchy sequence with a limit $c \in K$ is of algebraic type, with $q = T - c$: $v(a_\rho - c) = \gamma_\rho$ increases strictly.

*Non-example.* The partial sums $\varphi_N$ of $\varphi = \sum_{i \ge 1}x^{i!}$ form a pseudo-Cauchy sequence of transcendental type in $k(x)$ with the $x$-adic valuation. Let $q \in k(x)[T]$ be nonzero. By Example 4.3.4, $\varphi$ is transcendental over $k(x)$, so $q(\varphi) \ne 0$. In $k((x))$ we have $q(\varphi_N) - q(\varphi) = \sum_{i \ge 1}q_{[i]}(\varphi)(\varphi_N - \varphi)^i$, and $\operatorname{ord}_x(\varphi_N - \varphi) = (N + 1)!$. So $\operatorname{ord}_x\bigl(q(\varphi_N) - q(\varphi)\bigr) \ge M + (N + 1)!$, where $M$ is the least order of the nonzero $q_{[i]}(\varphi)$. For large $N$ this exceeds $\operatorname{ord}_xq(\varphi)$, and then $v(q(\varphi_N)) = \operatorname{ord}_xq(\varphi)$ does not depend on $N$.

### Maximal fields

A field over which every pseudo-Cauchy sequence has a limit leaves no room for an immediate extension. We give the two notions of maximality a name and then show in Corollary 4.6.5 that they are detected by pseudo-Cauchy sequences.

**Definition 4.6.3 (maximal, algebraically maximal).** A valued field $(K, v)$ is *maximal*, or *maximally complete*, if it has no proper immediate extension: every immediate extension $(L, w)/(K, v)$ has $L = K$. It is *algebraically maximal* if it has no proper immediate algebraic extension.

Node: SG0V10040T · Lean: `Singularity.Monomialization.IsMaximallyComplete`

Lean: `Singularity.Monomialization.IsMaximallyComplete` and `Singularity.Monomialization.IsAlgebraicallyMaximal`.

*Example.* The field $k((x))$ with the $x$-adic valuation is maximal. Let $(a_\rho)_{\rho < \lambda}$ be pseudo-Cauchy in it. The $\gamma_\rho$ form a strictly increasing family of integers, so $\gamma_n \ge \gamma_0 + n$, and $\lambda = \omega$: an index $\omega$ would need $\gamma_\omega > \gamma_n$ for every $n$. So $\gamma_n \to \infty$, the sequence is Cauchy, and it converges to some $a \in k((x))$. For $m > n$ we have $v(a_m - a_n) = \gamma_n$ and $v(a - a_m) > \gamma_n$ for $m$ large, so $v(a - a_n) = \gamma_n$, and $a$ is a limit. By Corollary 4.6.5(a) below, $k((x))$ is maximal. Chapter 5 proves that every Hahn field is maximal (Theorem 5.1.5), by the same coefficientwise construction of a limit.

*Non-example.* The henselization $k(x)^h$ of $k(x)$ with the $x$-adic valuation is not maximal. It embeds into the henselian field $k((x))$ by the universal property of Definition 4.5.1, and $k((x))/k(x)^h$ is immediate, since both fields have value group $\mathbb Z$ and residue field $k$. It is proper, since $k(x)^h$ is algebraic over $k(x)$ while $\varphi = \sum_{i \ge 1}x^{i!}$ is not (Example 4.3.4). The henselization $L^h$ of the perfect hull in E3 is not even algebraically maximal: $L^h(\vartheta)/L^h$ is immediate of degree $p$ (Proposition 4.7.5 in the next section).

### Kaplansky's theorems

**Theorem 4.6.4 (Kaplansky [Kap42, Theorems 1, 2 and 3 and Lemmas 5 and 8]).** Let $(K, v)$ be a valued field.

(a) Let $(L, w)/(K, v)$ be immediate and $a \in L \setminus K$. Then $w(a - K)$ has no largest element, and $a$ is a limit of a pseudo-Cauchy sequence in $K$ that has no limit in $K$.

(b) Let $(a_\rho)$ be pseudo-Cauchy in $K$ and $q \in K[T]$ nonzero. Then $v(q(a_\rho))$ is either eventually constant or eventually strictly increasing.

(c) Let $(a_\rho)$ be of transcendental type. There is a unique valuation $w$ of the rational function field $K(T)$ extending $v$ for which $T$ is a limit of $(a_\rho)$. For nonzero $q \in K[T]$, $w(q)$ is the eventual value of $v(q(a_\rho))$, and $(K(T), w)/(K, v)$ is immediate. If $b$ is a limit of $(a_\rho)$ in any extension $(M, u)$ of $(K, v)$, then $b$ is transcendental over $K$ and $T \mapsto b$ is an isomorphism of valued fields $(K(T), w) \to (K(b), u)$ over $K$.

(d) Let $(a_\rho)$ be of algebraic type without a limit in $K$, let $q \in K[T]$ have least degree among the polynomials for which $v(q(a_\rho))$ is eventually strictly increasing, and let $a$ be a root of $q$ in an algebraic closure of $K$. Then $v$ extends to a valuation $w$ of $K(a)$ such that $(K(a), w)/(K, v)$ is immediate and $a$ is a limit of $(a_\rho)$.

Node: SG0V10040V · Lean: `Singularity.Monomialization.exists_isPseudoCauchy_isPseudoLimit`, `Singularity.Monomialization.exists_ratFunc_isPseudoLimit`

Lean: parts (a), (b) and (d) are `Singularity.Monomialization.exists_isPseudoCauchy_isPseudoLimit`, `Singularity.Monomialization.IsPseudoCauchy.eventually_eq_or_strictAntiOn` and `Singularity.Monomialization.exists_isPseudoLimit_root`, with `Singularity.Monomialization.exists_valuation_sub_lt` for the first statement of (a). Part (c) is `Singularity.Monomialization.exists_ratFunc_isPseudoLimit` for the existence of $w$ and the eventual values, `Singularity.Monomialization.eq_of_isPseudoLimit_X` for the uniqueness, `Singularity.Monomialization.transcendental_of_isPseudoLimit` for the transcendence of $b$, and `Singularity.Monomialization.exists_algHom_ratFunc_isPseudoLimit`, with `Singularity.Monomialization.exists_valuation_aeval_eq_of_isPseudoLimit`, for the isomorphism $(K(T), w) \to (K(b), u)$.

We prove (a), (b) and (c); part (d) is cited from [Kap42, Theorem 3]. The polynomial $q$ in (d) is irreducible: if $q = q_1q_2$ with factors of smaller degree, then $v(q_1(a_\rho))$ and $v(q_2(a_\rho))$ are eventually constant by (b) and the choice of $q$, and so is their sum $v(q(a_\rho))$.

*Idea of the proof.* For (a), immediacy lets us correct any approximation $c$ of $a$ by an element of $K$ with the same value and the same leading residue, so the approximations improve without end; a cofinal well-ordered choice of them is the sequence. For (b) and (c), expand $q(a_\rho)$ around a limit by Hasse derivatives: one term of the expansion dominates eventually, and the sequence is of algebraic type exactly when this term is not the constant term. A limit is not always available in $K$, and we produce one in an ultrapower of $K$.

*Proof.* (a) Suppose $w(a - c_0)$ is the largest element of $w(a - K)$. Since $a \notin K$, $a - c_0 \ne 0$, and since $\Gamma_w = \Gamma_v$ there is $d \in K$ with $v(d) = w(a - c_0)$. The element $(a - c_0)/d$ has value $0$, and since $\kappa_w = \kappa_v$ its residue is the residue of some $u \in \mathcal O_v$. Then $w\bigl((a - c_0)/d - u\bigr) > 0$, so $w\bigl(a - (c_0 + ud)\bigr) > w(a - c_0)$ with $c_0 + ud \in K$, a contradiction.

Every totally ordered set $S$ without a largest element has a well-ordered cofinal subset without a largest element: well-order $S$ as $(s_\xi)_{\xi < \mu}$ and keep $s_\xi$ if it is larger than every $s_\eta$ kept for $\eta < \xi$. An element that is not kept lies below a kept one, so the kept elements are cofinal; they increase with $\xi$, so they are well ordered; and they have no largest element since $S$ has none. Apply this to $S = w(a - K)$, and write the subset as $(\gamma_\rho)_{\rho < \lambda}$, strictly increasing, with $\lambda$ a limit ordinal. Choose $c_\rho \in K$ with $w(a - c_\rho) = \gamma_\rho$. For $\rho < \sigma$, $c_\sigma - c_\rho = (a - c_\rho) - (a - c_\sigma)$ has value $\gamma_\rho$. So for $\rho < \sigma < \tau$, $v(c_\sigma - c_\rho) = \gamma_\rho < \gamma_\sigma = v(c_\tau - c_\sigma)$: the family $(c_\rho)$ is pseudo-Cauchy, its $\gamma_\rho$ are the chosen values, and $a$ is a limit. If $b \in K$ were a limit, then $w(a - b) > \gamma_\rho$ for all $\rho$ by fact (iii) after Definition 4.6.1, while $w(a - b) \in S$ lies below some $\gamma_\rho$ by cofinality.

(b) Step 1: one term dominates. Let $(M, u)$ be an extension of $(K, v)$ in which $(a_\rho)$ has a limit $b$. We claim: there are an index $h$ with $q_{[h]}(b) \ne 0$ and $\rho_0 < \lambda$ such that for all $\rho \ge \rho_0$
$$u(q(a_\rho)) = u(q_{[h]}(b)) + h\gamma_\rho \quad\text{and}\quad u\bigl(q(a_\rho) - q_{[h]}(b)(a_\rho - b)^h\bigr) > u(q(a_\rho)),$$
and $h \ge 1$ if $q(b) = 0$. Let $I$ be the set of $i$ with $q_{[i]}(b) \ne 0$; it contains $\deg q$. Put $\beta_i = u(q_{[i]}(b))$ for $i \in I$. By fact (ii), $u(a_\rho - b) = \gamma_\rho$ for all $\rho$, so the terms of the expansion of $q(a_\rho)$ around $b$ have values $\beta_i + i\gamma_\rho$, $i \in I$. For $i \ne j$ in $I$, the difference $(\beta_i + i\gamma_\rho) - (\beta_j + j\gamma_\rho) = (\beta_i - \beta_j) + (i - j)\gamma_\rho$ is strictly monotone in $\rho$, because $(\gamma_\rho)$ is strictly increasing and $\Gamma_u$ is torsion free. So it vanishes for at most one $\rho$, and its sign is constant from some $\rho_{ij}$ on. Let $\rho_0$ be the largest of the finitely many $\rho_{ij}$. For $\rho \ge \rho_0$ the values $\beta_i + i\gamma_\rho$ are pairwise distinct and their order does not depend on $\rho$; let $h$ be the index of the least one. The claim follows from the strict triangle inequality, and $0 \notin I$ if $q(b) = 0$.

Step 2: a limit in an ultrapower. The family of final segments $\{\rho : \sigma \le \rho < \lambda\}$ of $\lambda$ is closed under finite intersections and consists of nonempty sets, so it is contained in an ultrafilter $\mathcal U$ on $\lambda$. Let $K^* = K^\lambda/\mathcal U$ be the ring of families $(x_\rho)_{\rho < \lambda}$ modulo equality on a set in $\mathcal U$; it is a field, since a family that is nonzero on a set in $\mathcal U$ can be inverted there. Let $\Gamma^* = \Gamma_v^\lambda/\mathcal U$, ordered by $[(g_\rho)] \le [(g'_\rho)]$ if $g_\rho \le g'_\rho$ on a set in $\mathcal U$; since $\mathcal U$ is an ultrafilter this is a total order, and $\Gamma^*$ is an ordered abelian group containing $\Gamma_v$ as the constant families. For a nonzero class $[(x_\rho)]$ put $v^*([(x_\rho)]) = [(v(x_\rho))]$, where $v(x_\rho)$ is replaced by $0$ on the indices with $x_\rho = 0$, a set not in $\mathcal U$. The axioms of a valuation hold for $v^*$ because they hold for $v$ at each index, and $v^*$ restricts to $v$ on the constant families, which form a copy of $K$. Let $a^* = [(a_\rho)_\rho]$. For each $\sigma$, $v(a_\rho - a_\sigma) = \gamma_\sigma$ for all $\rho > \sigma$, a final segment, so $v^*(a^* - a_\sigma) = \gamma_\sigma$, and $a^*$ is a limit of $(a_\rho)$ in $(K^*, v^*)$.

Step 3. Apply Step 1 with $M = K^*$ and $b = a^*$. For $\rho \ge \rho_0$, $v(q(a_\rho)) = \beta_h + h\gamma_\rho$, which is constant if $h = 0$ and strictly increasing if $h \ge 1$. This proves (b).

(c) For nonzero $q \in K[T]$, the value $v(q(a_\rho))$ is eventually constant, and the constant is not $\infty$, because the $a_\rho$ are pairwise distinct and $q$ has finitely many roots. Let $w(q) \in \Gamma_v$ be this constant. Evaluating at $a_\rho$ for large $\rho$ gives $w(qr) = w(q) + w(r)$ and $w(q + r) \ge \min(w(q), w(r))$ when $q + r \ne 0$, and $w(c) = v(c)$ for $c \in K^\times$. Hence $w(q/r) = w(q) - w(r)$ is a well defined valuation of $K(T)$ extending $v$, with value group $\Gamma_v$. For each $\sigma$, $w(T - a_\sigma)$ is the eventual value of $v(a_\rho - a_\sigma)$, which is $\gamma_\sigma$; so $T$ is a limit.

Let $(M, u)$ be an extension of $(K, v)$ in which $(a_\rho)$ has a limit $b$, and let $q \ne 0$. Step 1 gives $h$ with $v(q(a_\rho)) = u(q_{[h]}(b)) + h\gamma_\rho$ for large $\rho$. If $h \ge 1$, this is strictly increasing, which is impossible for a sequence of transcendental type. So $h = 0$, and in particular $q(b) \ne 0$. Hence $b$ is transcendental over $K$, $u(q(b)) = w(q)$, and $u\bigl(q(a_\rho) - q(b)\bigr) > u(q(b))$ for large $\rho$, that is, $q(b)/q(a_\rho)$ has residue $1$. The first two statements show that $T \mapsto b$ is an isomorphism of valued fields $(K(T), w) \to (K(b), u)$; taking $M = K(T)$ with another valuation for which $T$ is a limit gives the uniqueness of $w$.

It remains to see that $\kappa_w = \kappa_v$. Let $f = q/r \in K(T)$ with $w(f) = 0$. Apply the last statement with $M = K(T)$ and $b = T$: for large $\rho$ both $q(T)/q(a_\rho)$ and $r(T)/r(a_\rho)$ have residue $1$. So $f$ has the same residue as $q(a_\rho)/r(a_\rho)$, an element of $K$ of value $0$, and the residue of $f$ lies in $\kappa_v$. $\square$

Part (a) says that the elements of an immediate extension are invisible to values and residues but visible to approximation: the set $w(a - K)$ has no largest element. Corollary 4.4.8 says the opposite for defectless extensions. Section 4.7 plays the two statements against each other.

**Corollary 4.6.5 (maximal fields [Kap42, Theorem 4], [Kru32]).** Let $(K, v)$ be a valued field.

(a) $(K, v)$ is maximal if and only if every pseudo-Cauchy sequence in $K$ has a limit in $K$.

(b) $(K, v)$ is algebraically maximal if and only if every pseudo-Cauchy sequence of algebraic type in $K$ has a limit in $K$.

(c) $(K, v)$ has a maximal immediate extension: an immediate extension $(M, u)$ that is maximal.

Node: SG0V10040W · Lean: `Singularity.Monomialization.exists_isMaximalImmediateExtension`

Lean: parts (a) and (b) are `Singularity.Monomialization.isMaximallyComplete_iff` and `Singularity.Monomialization.isAlgebraicallyMaximal_iff`, and part (c) is `Singularity.Monomialization.exists_isMaximalImmediateExtension`, with Krull's bound (Appendix A.4.14) proved as `Singularity.Monomialization.exists_forall_isImmediate_mk_le`, so the corollary is proved with no named input.

*Proof.* (a) If $(L, w)/(K, v)$ is a proper immediate extension, Theorem 4.6.4(a) applied to some $a \in L \setminus K$ gives a pseudo-Cauchy sequence in $K$ without a limit in $K$. Conversely, let $(a_\rho)$ be pseudo-Cauchy in $K$ without a limit in $K$. If it is of transcendental type, Theorem 4.6.4(c) gives the proper immediate extension $K(T)$. If it is of algebraic type, Theorem 4.6.4(d) gives an immediate extension $K(a)$ in which $a$ is a limit; then $a \notin K$, so the extension is proper.

(b) Let $(L, w)/(K, v)$ be a proper immediate algebraic extension and $a \in L \setminus K$. By Theorem 4.6.4(a), $a$ is a limit of a pseudo-Cauchy sequence $(a_\rho)$ in $K$ without a limit in $K$. Let $q$ be the minimal polynomial of $a$ over $K$. Step 1 of the proof of Theorem 4.6.4(b), with $M = L$ and $b = a$, gives an index $h \ge 1$, since $q(a) = 0$, and $v(q(a_\rho)) = w(q_{[h]}(a)) + h\gamma_\rho$ for large $\rho$, which increases strictly. So $(a_\rho)$ is of algebraic type and has no limit in $K$. Conversely, a sequence of algebraic type without a limit in $K$ gives, by Theorem 4.6.4(d), a proper immediate algebraic extension.

(c) By [Kru32] there is a cardinal $\Theta$, depending on $(K, v)$, such that every immediate extension of $(K, v)$ has cardinality at most $\Theta$. Fix a set $X \supseteq K$ with $\lvert X \setminus K\rvert > \Theta$, and let $\mathcal E$ be the set of immediate extensions $(L, w)$ of $(K, v)$ whose underlying set is a subset of $X$ and whose field operations extend those of $K$, ordered by being a valued subfield. Every chain in $\mathcal E$ has its union as an upper bound, and the union is again immediate over $K$, since every element of its value group and residue field already occurs at some member of the chain. By Zorn's lemma $\mathcal E$ has a maximal element $(M, u)$. If $(M', u')$ were a proper immediate extension of $(M, u)$, it would be immediate over $(K, v)$, hence of cardinality at most $\Theta$, while $\lvert X \setminus M\rvert = \lvert X \setminus K\rvert > \Theta$ because $\lvert M\rvert \le \Theta$; we could then transport $M'$ onto a subset of $X$ containing $M$, along a bijection that is the identity on $M$, and obtain a member of $\mathcal E$ strictly above $(M, u)$. So $(M, u)$ is maximal. $\square$

A maximal immediate extension need not be unique up to isomorphism. Kaplansky's hypothesis A (Definition 5.2.1 in Chapter 5) on the value group and the residue field gives uniqueness (Theorem 5.2.4), and [without it uniqueness can fail]{.unproved latex-cmd="hbwarn"}; the Notes say more. Hypothesis A asks that every additive equation $X^{p^n} + b_{n-1}X^{p^{n-1}} + \dots + b_0X + b = 0$ over the residue field have a root there. For E3 with $k = \mathbb F_p$ it fails already for $X^p - X - 1$.

### The sequence of E3

**Example 4.6.6 (E3, the sequence).** Let $k$ be a perfect field of characteristic $p$, $L = \bigcup_mk(x^{1/p^m})$ the perfect hull of $k(x)$ with the unique extension $v$ of the $x$-adic valuation, so that $\Gamma_v = \mathbb Z[1/p]$ and $\kappa_v = k$, and $L^h$ its henselization. Put $a_0 = 0$ and $a_m = \sum_{i=1}^mx^{-1/p^i}$. By the example after Definition 4.6.1, $(a_m)_{m < \omega}$ is pseudo-Cauchy with $\gamma_m = -1/p^{m+1}$.

*Algebraic type.* Let $q = T^p - T - x^{-1}$. For $m \ge 1$, $a_m^p = \sum_{i=1}^mx^{-1/p^{i-1}} = x^{-1} + a_{m-1}$, so
$$q(a_m) = a_{m-1} - a_m = -x^{-1/p^m},$$
of value $-1/p^m$, which increases strictly with $m$.

*No limit in $L$.* Let $c \in L$, say $c \in k(x^{1/p^n})$, and let $m \ge n$. Then $c - a_m \in k(x^{1/p^m})$, whose value group is $\frac1{p^m}\mathbb Z$, while a limit would have $v(c - a_m) = -1/p^{m+1} \notin \frac1{p^m}\mathbb Z$.

*No limit in $L^h$.* The valuation of $L$ has rank one, so the completion $\hat L$ is henselian (Section 4.5), and by the universal property of the henselization $L^h$ embeds into $\hat L$ over $L$, compatibly with the valuations. Let $c \in L^h$ and choose $c' \in L$ with $v(c - c') > 0$. If $c$ were a limit, then so would be $c'$, by fact (iii) after Definition 4.6.1, since $v(c - c') > 0 > \gamma_m$ for all $m$; this contradicts the previous paragraph.

*A limit outside.* Let $\vartheta$ be a root of $q$ in an algebraic closure of $L^h$, and $w$ the unique extension of the valuation of $L^h$ to $L^h(\vartheta)$. Put $\vartheta_m = \vartheta - a_m$. Then
$$\vartheta_m^p - \vartheta_m = \vartheta^p - \vartheta - (a_m^p - a_m) = x^{-1} - (x^{-1} + a_{m-1} - a_m) = x^{-1/p^m}$$
for $m \ge 1$, and also for $m = 0$. If $w(\vartheta_m) \ge 0$, the left side would have value $\ge 0 > -1/p^m$. So $w(\vartheta_m) < 0$, hence $w(\vartheta_m^p) = pw(\vartheta_m) < w(\vartheta_m)$, and $pw(\vartheta_m) = -1/p^m$. Thus $w(\vartheta - a_m) = -1/p^{m+1} = \gamma_m$ for every $m$, and $\vartheta$ is a limit of $(a_m)$, and so is each of the roots $\vartheta + j$, $j \in \mathbb F_p$.

So $(a_m)$ is of algebraic type over $L^h$ without a limit in $L^h$. The polynomial $q$ has the least possible degree $p$ (Exercise 4.9.13), so Theorem 4.6.4(d) predicts an immediate extension of $L^h$ of degree $p$ generated by a root of $q$. Proposition 4.7.5 proves this directly: $L^h(\vartheta)/L^h$ has degree $p$ and $e = f = 1$.

### Henselian and defectless fields

The two notions of this section sit between the henselian fields and the defectless ones.

**Proposition 4.6.7 (algebraic maximality).** (a) Every algebraically maximal field is henselian. (b) Every henselian defectless field is algebraically maximal.

Node: SG0V10040X · Lean: `Singularity.Monomialization.IsAlgebraicallyMaximal.isHenselian`, `Singularity.Monomialization.IsDefectless.isAlgebraicallyMaximal`

Lean: (a) is `Singularity.Monomialization.IsAlgebraicallyMaximal.isHenselian`, with no named input: the immediate henselian algebraic extension of Definition 4.5.1 is `Singularity.Monomialization.exists_isImmediate_isHenselian`, built from the henselization inside an algebraic closure (`Singularity.henselizationOver`). (b) is `Singularity.Monomialization.IsDefectless.isAlgebraicallyMaximal`, for every defectless field, henselian or not.

*Proof.* (a) Let $(K, v)$ be algebraically maximal. By Definition 4.5.1, $K^h/K$ is algebraic and immediate, so $K^h = K$, and $K$ is henselian.

(b) Let $(K, v)$ be henselian and defectless, and let $(L, w)/(K, v)$ be immediate and algebraic. For $a \in L$ the extension $K(a)/K$ is finite, and it is immediate, since $\Gamma_v \subseteq \Gamma_{K(a)} \subseteq \Gamma_w = \Gamma_v$ and likewise for residue fields. Since $K$ is defectless, $[K(a) : K] = d\,e\,f = 1$. So $a \in K$, and $L = K$. $\square$

By Ostrowski's lemma (Theorem 4.4.4) every henselian field whose residue field has characteristic $0$ is defectless, so it is algebraically maximal. In characteristic $p$, the field $L^h$ of E3 is henselian and, by Proposition 4.7.5, not algebraically maximal; by (b) it is not defectless, which is also what Proposition 4.7.5 shows directly.
