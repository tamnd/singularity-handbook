---
title: Defect in characteristic p
nodes: [SG0V10040Y, SG0V10040Z, SG0V100410, SG0V100411, SG0V100412]
sources: [Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Defect in characteristic $p$

Over a henselian field of characteristic $p$, every cyclic extension of degree $p$ is an Artin-Schreier extension (Theorem 3.6.2(b)), and if it has defect it is immediate. Such extensions come in two kinds. The distinction is measured by how well the base approximates an Artin-Schreier generator, recorded as a cut in the divisible hull of the value group, the distance. Independent defect is the kind that occurs over perfect fields, and E3 is an example. Dependent defect is produced from a purely inseparable defect extension, and it disappears when the base is replaced by its perfect hull. Chapter 16 meets both kinds in the wild case of the one variable step (Definition 16.1.1). This section defines cuts and the distance, proves the classification, shows that perfect henselian fields have only independent defect, computes E3 completely, and gives a dependent example.

### Cuts and the distance

In E3 the values $w(\vartheta - c)$, $c \in L^h$, are negative and come arbitrarily close to $0$. For a valuation of rank one we can say that their supremum is $0$ and is not attained. For a general value group a bounded set need not have a supremum, and we record instead the initial segment that the values fill.

Let $\Gamma_v$ be the value group of $(K, v)$ and $\tilde\Gamma = \Gamma_v \otimes \mathbb Q$ its divisible hull, an ordered abelian group containing $\Gamma_v$ in which every element has a positive multiple in $\Gamma_v$. A *cut* of $\tilde\Gamma$ is a pair $\delta = (\Lambda^L, \Lambda^R)$ of complementary subsets of $\tilde\Gamma$ such that $\Lambda^L$ is an initial segment: if $\gamma \in \Lambda^L$ and $\gamma' < \gamma$ then $\gamma' \in \Lambda^L$. Either set may be empty; the cut with $\Lambda^R = \emptyset$ is written $\infty$. Cuts are ordered by inclusion of their lower sets. For $\gamma \in \tilde\Gamma$ and a cut $\delta$ we write $\gamma < \delta$ if $\gamma \in \Lambda^L$ and $\gamma > \delta$ if $\gamma \in \Lambda^R$. For $\beta \in \tilde\Gamma$, the cut $\beta^-$ has lower set $\{\gamma : \gamma < \beta\}$; the cut $\delta + \beta$ has lower set $\Lambda^L + \beta$; and the cut $p\delta$ has lower set $p\Lambda^L = \{p\gamma : \gamma \in \Lambda^L\}$, an initial segment because $\gamma \mapsto p\gamma$ is an order automorphism of the divisible group $\tilde\Gamma$. For a convex subgroup $H$ of $\tilde\Gamma$, the cut $H^-$ has lower set $\{\gamma : \gamma < h \text{ for all } h \in H\}$. So $\{0\}^- = 0^-$.

If $(L, w)/(K, v)$ is algebraic, then $\Gamma_w/\Gamma_v$ is a torsion group, since every element of $L$ lies in a finite extension $L'$ of $K$, and $e(w|_{L'}/v) \le [L' : K]$ by Theorem 4.4.3. So $\Gamma_w$ embeds in $\tilde\Gamma$, compatibly with the order.

**Definition 4.7.1 (distance).** Let $(L, w)/(K, v)$ be an algebraic extension and $a \in L \setminus K$. The *distance* $\operatorname{dist}(a, K)$ is the cut of $\tilde\Gamma$ whose lower set is the smallest initial segment of $\tilde\Gamma$ containing $w(a - K)$:
$$\Lambda^L = \{\gamma \in \tilde\Gamma : \gamma \le w(a - c) \text{ for some } c \in K\}.$$
So $w(a - c) < \operatorname{dist}(a, K)$ for every $c \in K$, and $\operatorname{dist}(a, K)$ is the least cut with this property.

Node: SG0V10040Y · Lean: `Singularity.Monomialization.distanceCut`

Lean: `Singularity.Monomialization.distanceCut`, a cut recorded by its lower set in $\tilde\Gamma$, with `Singularity.Monomialization.distanceCut_le`. The two rules below are `Singularity.Monomialization.distanceCut_sub_algebraMap` and `Singularity.Monomialization.distanceCut_algebraMap_mul`.

Two rules follow from $K - c = K$ and $bK = K$: $\operatorname{dist}(a - c, K) = \operatorname{dist}(a, K)$ for $c \in K$, and $\operatorname{dist}(ba, K) = \operatorname{dist}(a, K) + v(b)$ for $b \in K^\times$, since $w(ba - bc) = v(b) + w(a - c)$. The statement $\operatorname{dist}(a, K) = 0^-$ means that every $w(a - c)$ is negative and that every negative element of $\tilde\Gamma$ lies below some $w(a - c)$; for a valuation of rank one it says that $\sup_cw(a - c) = 0$ and that the supremum is not attained. Chapters 5 and 16 use this multiplicative form, $\operatorname{dist} = \inf_c\lvert a - c\rvert$, for valuations of rank one.

*Example.* For E3, $\operatorname{dist}(\vartheta, L^h) = 0^-$ (Proposition 4.7.5(b)). For E3', $\operatorname{dist}(\eta, K^h) = \infty$: by Example 4.4.6, $w(\eta - \psi_N) = (N + 1)!$ with $\psi_N \in K$, so every element of $\tilde\Gamma = \mathbb Q$ lies below some $w(\eta - c)$. This is the distance of an element of the completion.

*Non-example.* If $a \in K$, then $w(a - a) = \infty$ is not an element of $\tilde\Gamma$, and the definition does not apply; the distance is only used for $a \notin K$. The distance is also not an element of $\tilde\Gamma$ in general: $0^-$ is not $0$, and the cut $0^-$ differs from the cut with lower set $\{\gamma : \gamma \le 0\}$, which is the distance of an element whose best approximation has value $0$.

### Artin-Schreier defect extensions

Let $(K, v)$ be henselian of characteristic $p$ and $K(\vartheta)/K$ an Artin-Schreier extension of degree $p$. Since $p = d\,e\,f$, either the extension is defectless or $d = p$ and $e = f = 1$. In the second case Corollary 4.4.8 is not available, and the set $w(\vartheta - K)$ has no largest element by Theorem 4.6.4(a). Its distance is the invariant that separates the two kinds.

**Definition 4.7.2 (Artin-Schreier defect extension; dependent and independent).** Let $(K, v)$ be a henselian field of characteristic $p$. An *Artin-Schreier defect extension* of $K$ is an extension $K(\vartheta)/K$ of degree $p$ with $\vartheta^p - \vartheta \in K$ and $d(K(\vartheta)/K) = p$, that is, $e = f = 1$. It is *independent* if $\operatorname{dist}(\vartheta, K) = H^-$ for some convex subgroup $H$ of $\tilde\Gamma$, and *dependent* otherwise.

Node: SG0V10040Z · Lean: `Singularity.Monomialization.IsIndependentDefectExtension`

Lean: `Singularity.Monomialization.IsArtinSchreierDefectExtension`, with immediate in place of defect $p$, which is the same here, and `Singularity.Monomialization.IsIndependentDefectExtension` and `Singularity.Monomialization.IsDependentDefectExtension`. That the definition does not depend on the generator is in Lean: another generator is $i\vartheta + c$, `Singularity.Monomialization.IsArtinSchreierDefectExtension.exists_eq_mul_add`, with the same distance, `Singularity.Monomialization.IsArtinSchreierDefectExtension.distanceCut_eq_of_adjoin_eq`, so it gives an independent or dependent extension exactly when $\vartheta$ does, `Singularity.Monomialization.IsArtinSchreierDefectExtension.isIndependentDefectExtension_iff_of_adjoin_eq` and `Singularity.Monomialization.IsArtinSchreierDefectExtension.isDependentDefectExtension_iff_of_adjoin_eq`.

The definition does not depend on the generator. By Theorem 3.6.2(a), $K(\vartheta)/K$ is cyclic, generated by $\sigma \colon \vartheta \mapsto \vartheta + 1$. If $K(\vartheta') = K(\vartheta)$ with $\vartheta'^p - \vartheta' \in K$, then $\sigma\vartheta'$ is a root of the same Artin-Schreier polynomial as $\vartheta'$, so $\sigma\vartheta' = \vartheta' + i$ with $i \in \mathbb F_p$, and $i \ne 0$ since $\vartheta' \notin K$. Then $\vartheta' - i\vartheta$ is fixed by $\sigma$, so $\vartheta' = i\vartheta + c$ with $c \in K$, and $w(\vartheta' - K) = w(i(\vartheta - K)) = w(\vartheta - K)$.

If $v$ has rank one, the convex subgroups of $\tilde\Gamma$ are $\{0\}$ and $\tilde\Gamma$, as for $\Gamma_v$. The cut $\tilde\Gamma^-$ has empty lower set and is not a distance. So an Artin-Schreier defect extension is independent if and only if its distance is $0^-$, which is Definition 16.1.1.

*Example.* E3: the extension $L^h(\vartheta)/L^h$ is an independent Artin-Schreier defect extension (Proposition 4.7.5).

*Non-example.* Over $k((x))$, the extension generated by $\vartheta^p - \vartheta = x^{-1}$ is an Artin-Schreier extension of degree $p$ with $e = p$ (Example 4.5.6), so it has no defect. The extension $K^h(\eta)/K^h$ of E3' has defect $p$, but it is purely inseparable, not an Artin-Schreier extension.

### Kuhlmann's classification

For the classification we fix an algebraic closure $\overline K$ of $K$; since $K$ is henselian, $v$ has a unique extension to $\overline K$, which we call $w$.

**Theorem 4.7.3 (Kuhlmann [Kuh10b, Corollary 2.30 and Propositions 4.2 and 4.3]).** Let $(K, v)$ be a henselian field of characteristic $p$.

(a) Let $K(\vartheta)/K$ be an Artin-Schreier defect extension. Then $w(\vartheta - c) < 0$ for every $c \in K$, and $w(\vartheta - K)$ has no largest element. In particular $\operatorname{dist}(\vartheta, K) \le 0^-$.

(b) Let $K(\vartheta)/K$ be an Artin-Schreier defect extension and $\delta = \operatorname{dist}(\vartheta, K)$. The following are equivalent: (i) the extension is dependent; (ii) $p\delta \ne \delta$; (iii) there is $\eta \in \overline K$ with $\eta^p \in K$ such that $K(\eta)/K$ is immediate of degree $p$ and $w(\vartheta - \eta) > \delta$.

(c) Let $K(\eta)/K$ be an immediate purely inseparable extension of degree $p$, let $\varepsilon = \operatorname{dist}(\eta, K)$, and let $b \in K^\times$ with $(p - 1)v(b) + w(\eta) > p\varepsilon$. Let $\vartheta \in \overline K$ be a root of $T^p - T - (\eta/b)^p$. Then $K(\vartheta)/K$ is a dependent Artin-Schreier defect extension, $w(\vartheta) = w(\eta) - v(b)$, $\operatorname{dist}(\vartheta, K) = \varepsilon - v(b)$, and $w(\vartheta - \eta/b) > \operatorname{dist}(\vartheta, K)$.

Node: SG0V100410 · Lean: `Singularity.Monomialization.IsArtinSchreierDefectExtension.tfae`, `Singularity.Monomialization.isDependentDefectExtension_of_pow_mem`

Lean: part (a), `Singularity.Monomialization.IsArtinSchreierDefectExtension.hullVal_sub_neg`, `Singularity.Monomialization.IsArtinSchreierDefectExtension.exists_hullVal_sub_lt` and `Singularity.Monomialization.IsArtinSchreierDefectExtension.distanceCut_le_Iio`. Part (b), for $w$ on an algebraically closed field containing $K$, is `Singularity.Monomialization.IsArtinSchreierDefectExtension.tfae`, with the lemma on $H^-$ as `Singularity.Monomialization.cutNSMul_eq_iff`. Part (c), with the main theorem of ramification theory (Theorem 4.5.3) as a hypothesis, is `Singularity.Monomialization.isDependentDefectExtension_of_pow_mem`.

Condition (iii) says that $\vartheta$ is closer to the purely inseparable element $\eta$ than to any element of $K$; this is how dependence is defined in [Kuh10b], and (b) shows that it agrees with Definition 4.7.2. Part (c) produces a dependent extension from every immediate purely inseparable extension of degree $p$ whose distance is not $\infty$: an element $b$ as in (c) exists exactly when the upper set of $\varepsilon$ is nonempty, because $(p - 1)\Gamma_v$ is cofinal in $\tilde\Gamma$.

*Idea of the proof.* (a) If $\vartheta$ were approximated to value $\ge 0$, Hensel's lemma or the residue field would split the Artin-Schreier polynomial. (b) The identity $\vartheta - (\eta^p - \vartheta^p + \vartheta) = (\vartheta - \eta)^p$ relates the values $w(\vartheta - K)$ to the value $w(\vartheta - \eta)$ at the scale $p$. So an element $\eta$ as in (iii) exists exactly when the lower set of $\delta$ is not stable under division by $p$, and a cut $\delta \le 0^-$ satisfies $p\delta = \delta$ exactly when it is of the form $H^-$. (c) After scaling by $b$, the same identity shows that $\vartheta$ and $\eta/b$ have the same approximations from $K$.

*Proof.* (a) Let $c \in K$ and $\vartheta' = \vartheta - c$, so that $\vartheta'^p - \vartheta' = \vartheta^p - \vartheta - (c^p - c) \in K$. If $w(\vartheta') > 0$, then $\vartheta'^p - \vartheta'$ has positive value, and $T^p - T - (\vartheta'^p - \vartheta') \in \mathcal O_v[T]$ reduces to $T^p - T$, which has the simple root $0$. By Hensel's lemma (Definition 4.5.1) it has a root in $K$. Its roots are the $\vartheta' + i$, $i \in \mathbb F_p$, so $\vartheta \in K$, which is false. If $w(\vartheta') = 0$, then since $\kappa_w = \kappa_v$ there is $d \in \mathcal O_v$ with the same residue as $\vartheta'$, so $w(\vartheta - (c + d)) > 0$, which the first case excludes. So $w(\vartheta - c) < 0$. The extension is immediate, so $w(\vartheta - K)$ has no largest element by Theorem 4.6.4(a). The lower set $N$ of $\delta = \operatorname{dist}(\vartheta, K)$ is the smallest initial segment containing a set of negative elements, so it consists of negative elements: $\delta \le 0^-$. It is nonempty, since it contains $w(\vartheta)$.

(b) Let $N$ be the lower set of $\delta$, a nonempty set of negative elements by (a). For $\gamma \in N$ we have $p\gamma < \gamma$, so $pN \subseteq N$.

(i) $\Leftrightarrow$ (ii). We show that $pN = N$ if and only if $N$ is the lower set of $H^-$ for a convex subgroup $H$. Put $H = \tilde\Gamma \setminus (N \cup -N)$. Since $N$ is an initial segment of negative elements, $-N$ is a final segment of positive elements, and $H$ is the convex set between them; it contains $0$ and is stable under $\gamma \mapsto -\gamma$. An element below every element of $H$ lies in $N$, and every element of $N$ lies below every element of $H$, so $N$ is the lower set of the cut $H^-$, and $\delta = H'^-$ for a convex subgroup $H'$ can only hold with $H' = H$. Suppose $pN = N$ and let $h_1, h_2 \in H$. If they have opposite signs, $h_1 + h_2$ lies between them and is in $H$. If $0 \le h_1 \le h_2$, then $0 \le h_1 + h_2 \le ph_2$; if $ph_2$ were not in $H$ it would lie in $-N = -pN$, so $-ph_2 = pn$ with $n \in N$, and $-h_2 = n \in N$, contradicting $h_2 \in H$. So $ph_2 \in H$, and $h_1 + h_2 \in H$ by convexity. The case $h_2 \le h_1 \le 0$ follows by symmetry. So $H$ is a subgroup. Conversely, let $H$ be a convex subgroup with $N$ the lower set of $H^-$. A convex subgroup of a divisible group is divisible: if $p\gamma \in H$, then $\gamma$ lies between $0$ and $p\gamma$, so $\gamma \in H$. For $\gamma < 0$ we get: $\gamma \in N$ if and only if $\gamma \notin H$ if and only if $p\gamma \notin H$ if and only if $p\gamma \in N$. So $pN = N$.

(iii) $\Rightarrow$ (ii). Let $\eta$ be as in (iii) and $\beta = w(\vartheta - \eta) \in \tilde\Gamma$. With $a = \vartheta^p - \vartheta$ and $c_0 = \eta^p - a \in K$,
$$(\vartheta - \eta)^p = \vartheta^p - \eta^p = \vartheta - c_0,$$
so $p\beta = w(\vartheta - c_0) \in N$. But $\beta \notin N$, since $\beta > \delta$. If $p\beta$ were in $pN$, then $\beta \in N$. So $p\beta \in N \setminus pN$, and $pN \ne N$.

(ii) $\Rightarrow$ (iii). Suppose $pN \ne N$ and choose $\gamma \in N \setminus pN$. By the definition of $N$ there is $c \in K$ with $w(\vartheta - c) \ge \gamma$, and then $w(\vartheta - c) \in N \setminus pN$, because $pN$ is an initial segment. Let $\eta \in \overline K$ with $\eta^p = a + c$. Then $(\vartheta - \eta)^p = \vartheta - c$, so $w(\vartheta - \eta) = w(\vartheta - c)/p$, which is not in $N$: $w(\vartheta - \eta) > \delta$. For every $c' \in K$ we have $w(\vartheta - c') < \delta < w(\vartheta - \eta)$, hence
$$w(\eta - c') = w(\vartheta - c'). \tag{$*$}$$
In particular $\eta \notin K$, so $\eta^p = a + c \notin K^p$ and $[K(\eta) : K] = p$ by Proposition 3.1.4(b), and $w(\eta - K) = w(\vartheta - K)$ has no largest element. If $K(\eta)/K$ were not immediate, then $ef > 1$, and since $d$ is a power of $p$ (Theorem 4.4.4) and $def = p$, we would have $d = 1$; Corollary 4.4.8 would then give a largest element of $w(\eta - K)$. So $K(\eta)/K$ is immediate.

(c) Put $\zeta = \eta/b$, so $K(\zeta) = K(\eta)$, $\zeta^p \in K$, and $\vartheta^p - \vartheta = \zeta^p$. By the rules after Definition 4.7.1, $\varepsilon' = \operatorname{dist}(\zeta, K) = \varepsilon - v(b)$; let $N'$ be its lower set. The hypothesis reads $w(\zeta) + pv(b) > p\varepsilon$, that is, $w(\zeta) > p\varepsilon - pv(b) = p\varepsilon'$, so $w(\zeta) \notin pN'$. On the other hand $w(\zeta) = w(\zeta - 0) \in N'$. If $w(\zeta) \ge 0$, then $w(\zeta)/p \le w(\zeta)$ would lie in $N'$ and $w(\zeta)$ in $pN'$. So $w(\zeta) < 0$.

If $w(\vartheta) \ge 0$, then $w(\vartheta^p - \vartheta) \ge 0 > pw(\zeta)$, which is false. So $w(\vartheta) < 0$, $w(\vartheta^p) < w(\vartheta)$, and $pw(\vartheta) = w(\zeta^p) = pw(\zeta)$: $w(\vartheta) = w(\zeta) = w(\eta) - v(b)$. Next, $(\vartheta - \zeta)^p = \vartheta^p - \zeta^p = \vartheta$, so $w(\vartheta - \zeta) = w(\zeta)/p$, which is not in $N'$ because $w(\zeta) \notin pN'$. Hence $w(\vartheta - \zeta) > \varepsilon'$, and for every $c \in K$, $w(\zeta - c) < \varepsilon' < w(\vartheta - \zeta)$ gives $w(\vartheta - c) = w(\zeta - c)$. So $w(\vartheta - K) = w(\zeta - K)$, $\operatorname{dist}(\vartheta, K) = \varepsilon' = \varepsilon - v(b)$, and $w(\vartheta - \zeta) > \operatorname{dist}(\vartheta, K)$.

In particular $\vartheta \notin K$, so $[K(\vartheta) : K] = p$ by Theorem 3.6.2(a). The set $w(\vartheta - K) = w(\zeta - K)$ has no largest element, by Theorem 4.6.4(a) applied to the immediate extension $K(\zeta)/K$. As at the end of the proof of (b), Theorem 4.4.4 and Corollary 4.4.8 show that $K(\vartheta)/K$ is immediate. So it is an Artin-Schreier defect extension, and it is dependent by (b), with the element $\zeta$ in (iii). $\square$

### Perfect fields

Over a perfect field there is no purely inseparable extension, so (iii) of Theorem 4.7.3(b) never holds.

**Proposition 4.7.4 (perfect fields have only independent defect).** Let $(K, v)$ be a henselian perfect field of characteristic $p$. Then every Artin-Schreier defect extension of $K$ is independent. If $v$ has rank one, its distance is $0^-$.

Node: SG0V100411 · Lean: `Singularity.Monomialization.IsArtinSchreierDefectExtension.isIndependentDefectExtension_of_perfectRing`, `Singularity.Monomialization.IsArtinSchreierDefectExtension.distanceCut_eq_Iio_of_perfectRing`

Lean: the first statement is `Singularity.Monomialization.IsArtinSchreierDefectExtension.isIndependentDefectExtension_of_perfectRing`, with $\eta \in K$ as `Singularity.Monomialization.mem_range_of_pow_mem`, and the distance $0^-$ in rank one is `Singularity.Monomialization.IsArtinSchreierDefectExtension.distanceCut_eq_Iio_of_perfectRing`.

*Proof.* If $\eta \in \overline K$ and $\eta^p \in K$, then $\eta^p = c^p$ for some $c \in K$ since $K$ is perfect, and $\eta = c \in K$. So condition (iii) of Theorem 4.7.3(b) never holds, and every Artin-Schreier defect extension is independent. If $v$ has rank one, an independent extension has distance $0^-$, as noted after Definition 4.7.2. $\square$

Exercise 4.9.14 asks for a second proof that uses only part (a) of Theorem 4.7.3. Its idea: $\operatorname{dist}(\vartheta^p, K) = \operatorname{dist}(\vartheta, K)$ because $\vartheta^p - c = \vartheta - (c - \vartheta^p + \vartheta)$, while $w(\vartheta^p - K) = w(\vartheta^p - K^p) = p\,w(\vartheta - K)$ because $K = K^p$, so the distance $\delta$ satisfies $p\delta = \delta$.

### E3 in full

We now compute everything about E3. The proof of the defect uses the contrapositive of Corollary 4.4.8: the values $w(\vartheta - c)$ approach $0$ and never reach it, so no best approximation exists, and the extension cannot be defectless.

**Proposition 4.7.5 (E3 in full).** Let $k$ be a perfect field of characteristic $p$, $L = \bigcup_mk(x^{1/p^m})$ the perfect hull of $k(x)$ with the unique extension $v$ of the $x$-adic valuation, $L^h$ its henselization, $\vartheta$ a root of $T^p - T - x^{-1}$ in an algebraic closure of $L^h$, and $w$ the unique extension of the valuation of $L^h$ to $L^h(\vartheta)$. Let $a_m = \sum_{i=1}^mx^{-1/p^i}$ and $\vartheta_m = \vartheta - a_m$.

(a) $\vartheta_m^p - \vartheta_m = x^{-1/p^m}$ and $w(\vartheta_m) = -1/p^{m+1}$. For $c \in k(x^{1/p^m})$, $w(\vartheta - c) \le -1/p^{m+1}$.

(b) $w(\vartheta - c) < 0$ for every $c \in L^h$, and $\operatorname{dist}(\vartheta, L^h) = 0^-$.

(c) $[L^h(\vartheta) : L^h] = p$, $e = f = 1$ and $d = p$.

(d) The extension $L^h(\vartheta)/L^h$ is an independent Artin-Schreier defect extension.

Node: SG0V100412 · Lean: `Singularity.Monomialization.exists_e3`

Lean: (a) to (d) are proved from the hypotheses `Singularity.Monomialization.IsE3Datum`, the facts about $L$, $L^h$ and the completion of $L$ that the proof below uses: (a) is `Singularity.Monomialization.IsE3Datum.hullVal_sub_le`, with `Singularity.Monomialization.IsE3Datum.sub_partialSum_pow_sub` and `Singularity.Monomialization.IsE3Datum.hullVal_sub_partialSum`, (b) is `Singularity.Monomialization.IsE3Datum.hullVal_sub_neg` and `Singularity.Monomialization.IsE3Datum.distanceCut_eq`, (c) is `Singularity.Monomialization.IsE3Datum.isArtinSchreierDefectExtension` and (d) is `Singularity.Monomialization.IsE3Datum.isIndependentDefectExtension`, the last two through Theorem 4.4.4, from the parts of Theorem 4.5.3 stated as the named input `Singularity.Monomialization.RamificationTheory`, which is not proved. The fields of the book satisfy these hypotheses: for $w$ trivial on $k$ with archimedean values and $w(x) > 0$ on an algebraically closed field, $L$ is `Singularity.Monomialization.e3Union`, $L^h$ is its henselization `Singularity.Monomialization.e3Hens`, and the hypotheses hold by `Singularity.Monomialization.isE3Datum`, with the density of $L$ in $L^h$ in place of the completion. Then (b) to (d) are `Singularity.Monomialization.e3_distanceCut_eq`, `Singularity.Monomialization.e3_isArtinSchreierDefectExtension` and `Singularity.Monomialization.e3_isIndependentDefectExtension`. The extension of the $x$-adic valuation to the algebraic closure of $k(x)$ is `Singularity.Monomialization.exists_e3Valuation`, and `Singularity.Monomialization.exists_e3` gives (a) to (d) for it. The proof does not use that $k$ is perfect.

*Proof.* (a) The equation and the value were computed in Example 4.6.6. Let $c \in k(x^{1/p^m})$. Then $c - a_m \in k(x^{1/p^m})$, so $v(c - a_m) \in \frac1{p^m}\mathbb Z \cup \{\infty\}$, which does not contain $-1/p^{m+1}$. So the two terms of $\vartheta - c = \vartheta_m - (c - a_m)$ have different values, and $w(\vartheta - c) = \min\bigl(-1/p^{m+1}, v(c - a_m)\bigr) \le -1/p^{m+1}$.

(b) As in Example 4.6.6, $L^h$ embeds into the completion of $L$, so for $c \in L^h$ there is $c' \in L$ with $v(c - c') > 0$. Let $c' \in k(x^{1/p^m})$. By (a), $w(\vartheta - c') < 0 < v(c - c')$, so $w(\vartheta - c) = w(\vartheta - c') < 0$. So every value $w(\vartheta - c)$ is negative, while $w(\vartheta - a_m) = -1/p^{m+1}$ comes arbitrarily close to $0$. Since $\tilde\Gamma = \mathbb Q$, the lower set of the distance is $\{\gamma \in \mathbb Q : \gamma < 0\}$, and the distance is $0^-$.

(c) By (b), $\vartheta \notin L^h$, so $T^p - T - x^{-1}$ is irreducible over $L^h$ by Theorem 3.6.2(a), and the degree is $p$. By Theorem 4.4.4, $d$ is a power of $p$, and $d\,e\,f = p$. If $e = p$, then $p\Gamma_w \subseteq \Gamma_v$, so $\Gamma_w \subseteq \frac1p\mathbb Z[1/p] = \mathbb Z[1/p] = \Gamma_v$ and $e = 1$, a contradiction; so $e = 1$. If $f = p$, then $d = 1$, and Corollary 4.4.8 gives a largest element of $w(\vartheta - L^h)$; by (b) these values are negative with supremum $0$, so there is none. So $f = 1$ and $d = p$.

(d) By (c), $L^h(\vartheta)/L^h$ is an Artin-Schreier defect extension, and by (b) its distance is $0^- = \{0\}^-$. It is also a case of Proposition 4.7.4: $L^h$ is perfect, being a separable algebraic extension of the perfect field $L$. $\square$

In the Hahn field $k((x^{\mathbb Q}))$ of Chapter 5 the roots can be written down: by Example 5.1.7 they are $\sum_{i \ge 1}x^{-1/p^i} + j$ with $j \in \mathbb F_p$, because the $p$-th power of a Hahn series $\sum_\gamma c_\gamma x^\gamma$ is $\sum_\gamma c_\gamma^px^{p\gamma}$. The partial sums of this series are the $a_m$ of the proposition, and its support accumulates at $0$ from below, which is the distance $0^-$ seen from the Hahn field.

### The finite levels and dependent defect

**Example 4.7.6 (the contrast at finite level).** Let $K_m = k(x^{1/p^m})^h$, a henselian discretely valued field with value group $\frac1{p^m}\mathbb Z$ and residue field $k$. Over $K_m$ the extension $K_m(\vartheta) = K_m(\vartheta_m)$ is generated by $\vartheta_m^p - \vartheta_m = x^{-1/p^m}$, and $x^{-1/p^m}$ has value $-1$ for the normalized valuation of $K_m$, an integer prime to $p$. By Proposition 3.6.4(a), $[K_m(\vartheta) : K_m] = p$, $e = p$ and $f = 1$: there is no defect. The value $w(\vartheta_m) = -1/p^{m+1}$ is the new element of the value group.

Draw the values $w(\vartheta_0), w(\vartheta_1), w(\vartheta_2), \dots$, that is $-\frac1p, -\frac1{p^2}, -\frac1{p^3}, \dots$, on a line, together with the value groups $\mathbb Z \subset \frac1p\mathbb Z \subset \frac1{p^2}\mathbb Z \subset \cdots$ of $K_0 \subset K_1 \subset K_2 \subset \cdots$. At level $m$ the value $-1/p^{m+1}$ lies outside $\frac1{p^m}\mathbb Z$ and makes the extension ramified. The purely inseparable step $K_{m+1} = K_m(x^{1/p^{m+1}})$ puts this value into the base; over $K_{m+1}$ the generator changes to $\vartheta_{m+1}$, whose value $-1/p^{m+2}$ is again outside the value group. Each finite level uses up one step of ramification. In the union all the values $-1/p^{m+1}$ lie in $\mathbb Z[1/p]$, no ramification is left, the residue field does not grow, and the degree $p$ becomes defect. The defect of E3 appears only in the limit.

**Example 4.7.7 (E3', and a dependent example [Kuh10b, Example 4.19]).** In E3' (Example 4.4.6), the immediate purely inseparable extension $K^h(\eta)/K^h$ has $\operatorname{dist}(\eta, K^h) = \infty$, because $\eta$ lies in the completion. No $b$ satisfies the hypothesis of Theorem 4.7.3(c), and indeed $K^h$, a henselian field with value group $\mathbb Z$, has no Artin-Schreier defect extension at all (Exercise 4.9.15). So the purely inseparable defect of E3' produces no dependent Artin-Schreier defect over the same field. By Exercise 4.9.15 again, a dependent example of rank one needs a value group that is not discrete, and Theorem 4.7.3(c) needs an immediate purely inseparable extension whose generator is not in the completion. Here is one.

Let $k$ be algebraically closed of characteristic $p$, let $v$ be the $t$-adic valuation of $k(t)$, and fix an extension $w$ of $v$ to an algebraic closure. Put $a_0 = -t^{-1}$, and for $i \ge 1$ let $a_i$ be a root of $T^p - T + a_{i-1}$, so $a_i^p - a_i = -a_{i-1}$. Since $a_{i-1} = a_i - a_i^p$, the fields $k(a_i) = k(t, a_1, \dots, a_i)$ increase. By induction, $k(a_{i-1})$ has value group $\frac1{p^{i-1}}\mathbb Z$ and residue field $k$, and $w(a_{i-1}) = -1/p^{i-1}$, which is $-1$ in the normalized valuation; Proposition 3.6.4(a) then gives $w(a_i) = -1/p^i$, value group $\frac1{p^i}\mathbb Z$ and residue field $k$ for $k(a_i)$. So $K = \bigcup_ik(a_i)$ has value group $\mathbb Z[1/p]$ and residue field $k$. Let $\eta \in \overline K$ with $\eta^p = t^{-1} = -a_0$, and put $c_i = a_1 + \dots + a_{i-1} \in k(a_{i-1})$. Since $a_j^p = a_j - a_{j-1}$, the sum telescopes:
$$(\eta - c_i)^p = -a_0 - \sum_{j=1}^{i-1}(a_j - a_{j-1}) = -a_{i-1}, \qquad w(\eta - c_i) = -\frac1{p^i}.$$
For $c \in k(a_{i-1})$ the value $w(c - c_i)$ lies in $\frac1{p^{i-1}}\mathbb Z \cup \{\infty\}$, so $w(\eta - c) \le -1/p^i$, exactly as in Proposition 4.7.5(a). Passing to $K^h$ through the completion as in Proposition 4.7.5(b) gives $\operatorname{dist}(\eta, K^h) = 0^-$. In particular $\eta \notin K^h$, so $[K^h(\eta) : K^h] = p$, and the extension is immediate: $e = 1$ because $\mathbb Z[1/p]$ is $p$-divisible, and $f = 1$ because $k$ is algebraically closed.

Take $b = t$. Then $(p - 1)v(t) + w(\eta) = p - 1 - \frac1p > 0$, so it lies above $p \cdot 0^- = 0^-$. Theorem 4.7.3(c) applies: a root $\vartheta$ of
$$T^p - T - (\eta/t)^p = T^p - T - t^{-p-1}$$
generates a dependent Artin-Schreier defect extension of $K^h$, with $w(\vartheta) = -1 - \frac1p$ and $\operatorname{dist}(\vartheta, K^h) = 0^- - 1 = (-1)^-$. The defect generator is approximated from $K^h$ only up to values below $-1$, and the purely inseparable element $\eta/t$ is closer to it than every element of $K^h$.
